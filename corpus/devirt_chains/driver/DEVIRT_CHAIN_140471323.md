# Devirtualized pseudocode — chain driver_140471323

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471323` |
| seed | `0x8a077547e9802223` |
| insns_emulated | `3758` |
| expected_insns | `1040` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c79` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1064 |
| raw mem_writes | 6248 |
| stmts after lifting | 2196 |
| constant-only writes before fold | 1224 |
| constant-only writes after fold  | 1224 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c7b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3045)
    t2 = zext<?>(v4351)
    t3 = zext<?>(v4360)
    t4 = (v4816 ^ v4812)
    t5 = (v4818 * v4812)
    t6 = (v4829 >> 0x3c)
    t7 = (v4838 >> 0x20)
    t8 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
    t9 = (v4847 ^ v4825)
   t10 = (v4863 ^ v4861)
   t11 = (v4865 * v4861)
   t12 = (v4876 >> 0x3c)
   t13 = (v4885 >> 0x20)
   t14 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t15 = (v4854 * v4812)
   t16 = (v4894 ^ v4872)
   t17 = (v4905 * v4861)
   t18 = (v4918 ^ v4916)
   t19 = (v4920 * v4916)
   t20 = (v4931 >> 0x3c)
   t21 = (v4940 >> 0x20)
   t22 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
   t23 = (v4949 ^ v4927)
   t24 = (v4956 * v4916)
   t25 = (v4963 ^ v4901)
   t26 = (v4974 ^ v4967)
   t27 = (v4985 ^ v4983)
   t28 = (v4987 * v4983)
   t29 = (v4998 >> 0x3c)
   t30 = (v5007 >> 0x20)
   t31 = (v5009 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
   t32 = (v5016 ^ v4994)
   t33 = (v5023 * v4983)
   t34 = (v5030 ^ v4901)
   t35 = (v5041 ^ v5034)
   t36 = (v4912 ^ v4901)
   t37 = (v5068 + v5050)
   t38 = (v5043 | v4976)
   t39 = concat(0x0, ((v5090 == 1) ? 0x1 : 0x0))
   t40 = (v5096 ^ v5094)
   t41 = (v5098 * v5094)
   t42 = (v5109 >> 0x3c)
   t43 = (v5118 >> 0x20)
   t44 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
   t45 = (v5127 ^ v5105)
   t46 = (v5134 * v5094)
   t47 = (v5141 ^ v4901)
   t48 = concat(0x0, ((v5160 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5166)
   t50 = (v5189 ^ v5187)
   t51 = (v5191 * v5187)
   t52 = (v5202 >> 0x3c)
   t53 = (v5211 >> 0x20)
   t54 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
   t55 = (v5220 ^ v5198)
   t56 = (v5236 ^ v5234)
   t57 = (v5238 * v5234)
   t58 = (v5249 >> 0x3c)
   t59 = (v5258 >> 0x20)
   t60 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
   t61 = (v5227 * v5187)
   t62 = (v5267 ^ v5245)
   t63 = (v5278 * v5234)
   t64 = (v5285 ^ v5274)
   t65 = (v5298 ^ v5296)
   t66 = (v5300 * v5296)
   t67 = (v5311 >> 0x3c)
   t68 = (v5320 >> 0x20)
   t69 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t70 = (v5336 ^ v5289)
   t71 = (v5329 ^ v5307)
   t72 = (v5345 * v5296)
   t73 = (v5352 ^ v5274)
   t74 = (v5363 ^ v5356)
   t75 = (v5365 | v5338)
   t76 = (v5381 ^ v5379)
   t77 = (v5383 * v5379)
   t78 = (v5394 >> 0x3c)
   t79 = (v5403 >> 0x20)
   t80 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t81 = (v5412 ^ v5390)
   t82 = (v5419 * v5379)
   t83 = (v5426 ^ v5274)
   t84 = (v5437 ^ v5430)
   t85 = (v5070 * v5174)
   t86 = (v5485 - v5446)
   t87 = (v5439 | v5372)
   t88 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
   t89 = (v5530 ^ v5528)
   t90 = (v5532 * v5528)
   t91 = (v5543 >> 0x3c)
   t92 = (v5552 >> 0x20)
   t93 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t94 = (v5561 ^ v5539)
   t95 = (v5568 * v5528)
   t96 = (v5575 ^ v5274)
   t97 = (v5579 - v5586)
   t98 = (v5602 + v5594)
   t99 = (v5907 - v5658)
  t100 = (v5974 - v5972)
  t101 = -(v5972)
  t102 = (v5976 + 0x91a80)
  t103 = (v6012 + v6004)
  t104 = zext<?>(v6398)
  t105 = zext<?>(v6417)
  t106 = zext<?>(v6434)
  t107 = zext<?>(v6452)
  t108 = (v6462 * v6444)
  t109 = (v6530 - v5658)
  t110 = (v6569 + v6561)
  t111 = (v5658 + v2792)
  t112 = (v6611 + v6603)
  t113 = (v6683 - v6681)
  t114 = (v6685 - v6674)
  t115 = (v6701 + v6693)
  t116 = (v6711 * v6396)
  t117 = (v6674 + v6713)
  t118 = (v6719 - v6728)
  t119 = (v6738 + v6730)
  t120 = (v6703 - v6754)
  t121 = (v6780 - v6728)
  t122 = (v6811 + v6803)
  t123 = (v6823 - v6728)
  t124 = (v6892 + v6884)
  t125 = (v6902 + v6754)
  t126 = (v6962 + v6954)
  t127 = (v7019 - v7012)
  t128 = (v7029 + v7021)
  t129 = (v7039 * v7041)
  t130 = (v7012 + v7043)
  t131 = (v7049 - v7058)
  t132 = (v7074 + v7066)
  t133 = (v7031 - v7088)
  t134 = (v7112 - v7058)
  t135 = (v7143 + v7135)
  t136 = (v7155 - v7058)
  t137 = (v7230 + v7222)
  t138 = (v7294 + v7286)
  t139 = (v7574 - v7331)
  t140 = (v7576 + v7584)
  t141 = (v7594 * v7596)
  t142 = (v7357 - v7598)
  t143 = (v7614 - v7598)
  t144 = (v7387 - v7598)
  t145 = (v7586 - v7632)
  t146 = (v7736 * v7596)
  t147 = (v7738 + v7742)
  t148 = (v7758 + v7750)
  t149 = (v7780 + v7772)
  t150 = (v7794 - v7796)
  t151 = (v7734 * v7812)
  t152 = (v7812 + v7818)
  t153 = (v7796 + v2792)
  t154 = (v7925 + v7917)
  t155 = (v7962 + v7954)
  t156 = (v7976 + v7984)
  t157 = (v7814 + v2844)
  t158 = (v8046 + v6627)
  t159 = (v8062 + v8054)
  t160 = (v8309 * v8307)
  t161 = (v8315 >> 0x20)
  t162 = (v8324 >> 0x3c)
  t163 = (v8317 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t164 = (v8333 ^ v8311)
  t165 = (v8340 * v8307)
  t166 = (v8347 ^ v8301)
  t167 = (v8358 * v8351)
  t168 = (v8364 ^ v8360)
  t169 = (v8366 * v8299)
  t170 = (v8377 * v8351)
  t171 = -(v8379)
  t172 = (v8395 * v8351)
  t173 = -(v8397)
  t174 = (v8413 * v8351)
  t175 = (v8419 ^ v8301)
  t176 = (v8421 ^ v8415)
  t177 = (v8303 * v8351)
  t178 = (v8455 - v8451)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2805)
  t264 = extract<55:48>(v2805)
  t265 = extract<47:40>(v2805)
  t266 = extract<39:32>(v2805)
  t267 = extract<31:24>(v2805)
  t268 = extract<23:16>(v2805)
  t269 = extract<15:8>(v2805)
  t270 = extract<63:56>(v2818)
  t271 = extract<55:48>(v2818)
  t272 = extract<47:40>(v2818)
  t273 = extract<39:32>(v2818)
  t274 = extract<31:24>(v2818)
  t275 = extract<23:16>(v2818)
  t276 = extract<15:8>(v2818)
  t277 = extract<63:56>(v2831)
  t278 = extract<55:48>(v2831)
  t279 = extract<47:40>(v2831)
  t280 = extract<39:32>(v2831)
  t281 = extract<31:24>(v2831)
  t282 = extract<23:16>(v2831)
  t283 = extract<15:8>(v2831)
  t284 = extract<63:56>(v3006)
  t285 = extract<55:48>(v3006)
  t286 = extract<47:40>(v3006)
  t287 = extract<39:32>(v3006)
  t288 = extract<31:24>(v3006)
  t289 = extract<23:16>(v3006)
  t290 = extract<15:8>(v3006)
  t291 = extract<63:56>(v3032)
  t292 = extract<55:48>(v3032)
  t293 = extract<47:40>(v3032)
  t294 = extract<39:32>(v3032)
  t295 = extract<31:24>(v3032)
  t296 = extract<23:16>(v3032)
  t297 = extract<15:8>(v3032)
  t298 = extract<31:0>(v2059)
  t299 = extract<63:56>(v3048)
  t300 = extract<55:48>(v3048)
  t301 = extract<47:40>(v3048)
  t302 = extract<39:32>(v3048)
  t303 = extract<31:24>(v3048)
  t304 = extract<23:16>(v3048)
  t305 = extract<15:8>(v3048)
  t306 = extract<63:56>(v3550)
  t307 = extract<55:48>(v3550)
  t308 = extract<47:40>(v3550)
  t309 = extract<39:32>(v3550)
  t310 = extract<31:24>(v3550)
  t311 = extract<23:16>(v3550)
  t312 = extract<15:8>(v3550)
  t313 = (v3045 - 0xe2a64f17)
  t314 = (v4351 + 0xe293ff97)
  t315 = extract<63:56>(v5050)
  t316 = extract<55:48>(v5050)
  t317 = extract<47:40>(v5050)
  t318 = extract<39:32>(v5050)
  t319 = extract<31:24>(v5050)
  t320 = extract<23:16>(v5050)
  t321 = extract<15:8>(v5050)
  t322 = (v5145 - v5152)
  t323 = (extract<31:0>(v5164) & extract<31:0>(v5092))
  t324 = extract<63:56>(v5167)
  t325 = extract<55:48>(v5167)
  t326 = extract<47:40>(v5167)
  t327 = extract<39:32>(v5167)
  t328 = extract<31:24>(v5166)
  t329 = extract<23:16>(v5166)
  t330 = extract<15:8>(v5166)
  t331 = (0x5d & v5166)
  t332 = (0x5d & v6398)
  t333 = (0x5d & v6417)
  t334 = (v6434 & 0x1)
  t335 = extract<63:56>(v6627)
  t336 = extract<55:48>(v6627)
  t337 = extract<47:40>(v6627)
  t338 = extract<39:32>(v6627)
  t339 = extract<31:24>(v6627)
  t340 = extract<23:16>(v6627)
  t341 = extract<15:8>(v6627)
  t342 = extract<63:56>(v6473)
  t343 = extract<55:48>(v6473)
  t344 = extract<47:40>(v6473)
  t345 = extract<39:32>(v6473)
  t346 = extract<31:24>(v6473)
  t347 = extract<23:16>(v6473)
  t348 = extract<15:8>(v6473)
  t349 = extract<63:56>(v6987)
  t350 = extract<55:48>(v6987)
  t351 = extract<47:40>(v6987)
  t352 = extract<39:32>(v6987)
  t353 = extract<31:24>(v6987)
  t354 = extract<23:16>(v6987)
  t355 = extract<15:8>(v6987)
  t356 = extract<63:56>(v7308)
  t357 = extract<55:48>(v7308)
  t358 = extract<47:40>(v7308)
  t359 = extract<39:32>(v7308)
  t360 = extract<31:24>(v7308)
  t361 = extract<23:16>(v7308)
  t362 = extract<15:8>(v7308)
  t363 = extract<63:56>(v7896)
  t364 = extract<55:48>(v7896)
  t365 = extract<47:40>(v7896)
  t366 = extract<39:32>(v7896)
  t367 = extract<31:24>(v7896)
  t368 = extract<23:16>(v7896)
  t369 = extract<15:8>(v7896)
  t370 = extract<63:56>(v7935)
  t371 = extract<55:48>(v7935)
  t372 = extract<47:40>(v7935)
  t373 = extract<39:32>(v7935)
  t374 = extract<31:24>(v7935)
  t375 = extract<23:16>(v7935)
  t376 = extract<15:8>(v7935)
  t377 = extract<63:56>(v8136)
  t378 = extract<55:48>(v8136)
  t379 = extract<47:40>(v8136)
  t380 = extract<39:32>(v8136)
  t381 = extract<31:24>(v8136)
  t382 = extract<23:16>(v8136)
  t383 = extract<15:8>(v8136)
  t384 = extract<63:56>(v8112)
  t385 = extract<55:48>(v8112)
  t386 = extract<47:40>(v8112)
  t387 = extract<39:32>(v8112)
  t388 = extract<31:24>(v8112)
  t389 = extract<23:16>(v8112)
  t390 = extract<15:8>(v8112)
  t391 = extract<63:56>(v8134)
  t392 = extract<55:48>(v8134)
  t393 = extract<47:40>(v8134)
  t394 = extract<39:32>(v8134)
  t395 = extract<31:24>(v8134)
  t396 = extract<23:16>(v8134)
  t397 = extract<15:8>(v8134)
  t398 = extract<63:56>(v8120)
  t399 = extract<55:48>(v8120)
  t400 = extract<47:40>(v8120)
  t401 = extract<39:32>(v8120)
  t402 = extract<31:24>(v8120)
  t403 = extract<23:16>(v8120)
  t404 = extract<15:8>(v8120)
  t405 = extract<63:56>(v8152)
  t406 = extract<55:48>(v8152)
  t407 = extract<47:40>(v8152)
  t408 = extract<39:32>(v8152)
  t409 = extract<31:24>(v8152)
  t410 = extract<23:16>(v8152)
  t411 = extract<15:8>(v8152)
  t412 = extract<63:56>(v8142)
  t413 = extract<55:48>(v8142)
  t414 = extract<47:40>(v8142)
  t415 = extract<39:32>(v8142)
  t416 = extract<31:24>(v8142)
  t417 = extract<23:16>(v8142)
  t418 = extract<15:8>(v8142)
  t419 = extract<63:56>(v8150)
  t420 = extract<55:48>(v8150)
  t421 = extract<47:40>(v8150)
  t422 = extract<39:32>(v8150)
  t423 = extract<31:24>(v8150)
  t424 = extract<23:16>(v8150)
  t425 = extract<15:8>(v8150)
  t426 = extract<63:56>(v8156)
  t427 = extract<55:48>(v8156)
  t428 = extract<47:40>(v8156)
  t429 = extract<39:32>(v8156)
  t430 = extract<31:24>(v8156)
  t431 = extract<23:16>(v8156)
  t432 = extract<15:8>(v8156)
  t433 = extract<7:0>(v8457)
  t434 = (0x2 * extract<7:0>(v8457))
  t435 = (0x3 * extract<7:0>(v8457))
  t436 = (0x4 * extract<7:0>(v8457))
  t437 = (0x5 * extract<7:0>(v8457))
  t438 = (0x6 * extract<7:0>(v8457))
  t439 = (0x7 * extract<7:0>(v8457))
  t440 = (0x8 * extract<7:0>(v8457))
  t441 = (0x9 * extract<7:0>(v8457))
  t442 = (0xa * extract<7:0>(v8457))
  t443 = (0xb * extract<7:0>(v8457))
  t444 = (0xc * extract<7:0>(v8457))
  t445 = (0xd * extract<7:0>(v8457))
  t446 = (0xe * extract<7:0>(v8457))
  t447 = (0xf * extract<7:0>(v8457))
  t448 = (0x10 * extract<7:0>(v8457))
  t449 = (0x11 * extract<7:0>(v8457))
  t450 = (0x12 * extract<7:0>(v8457))
  t451 = (0x13 * extract<7:0>(v8457))
  t452 = (0x14 * extract<7:0>(v8457))
  t453 = (0x15 * extract<7:0>(v8457))
  t454 = (0x16 * extract<7:0>(v8457))
  t455 = (0x17 * extract<7:0>(v8457))
  t456 = (0x18 * extract<7:0>(v8457))
  t457 = (0x19 * extract<7:0>(v8457))
  t458 = (0x1a * extract<7:0>(v8457))
  t459 = (0x1b * extract<7:0>(v8457))
  t460 = (0x1c * extract<7:0>(v8457))
  t461 = (0x1d * extract<7:0>(v8457))
  t462 = (0x1e * extract<7:0>(v8457))
  t463 = (0x1f * extract<7:0>(v8457))
  t464 = (0x20 * extract<7:0>(v8457))
  t465 = (0x21 * extract<7:0>(v8457))
  t466 = (0x22 * extract<7:0>(v8457))
  t467 = (0x23 * extract<7:0>(v8457))
  t468 = (0x24 * extract<7:0>(v8457))
  t469 = (0x25 * extract<7:0>(v8457))
  t470 = (0x26 * extract<7:0>(v8457))
  t471 = (0x27 * extract<7:0>(v8457))
  t472 = (0x28 * extract<7:0>(v8457))
  t473 = (0x29 * extract<7:0>(v8457))
  t474 = (0x2a * extract<7:0>(v8457))
  t475 = (0x2b * extract<7:0>(v8457))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140115d4c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141008081: mov rbp, rsp
    rbp = v2770;

    // 0x14100808b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141008093: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14100809c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410080a8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410080b4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1410080bc: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x141008140: imul rdi, rdx
    rdi = v2877;

    // 0x141008144: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141008156: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141008165: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141008174: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141008188: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14100820b: mov r15, rdi
    r15 = v3154;

    // 0x141008229: add r11, rsi
    r11 = v3078;

    // 0x141008252: add r15, rbx
    r15 = v3217;

    // 0x141008255: mov r9, r10
    r9 = v2946;

    // 0x14100826c: sub rbx, r15
    rbx = v3282;

    // 0x14100827f: add r11, r15
    r11 = v3308;

    // 0x141008282: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x14100828a: add r11, r14
    r11 = v3316;

    // 0x1410082d6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2977;

    // 0x1410082dd: mov r15, rdi
    r15 = v3400;

    // 0x1410082f8: add r11, rbx
    r11 = v3355;

    // 0x14100830f: add rbx, r12
    rbx = v3461;

    // 0x141008326: sub r14, rbx
    r14 = v3494;

    // 0x141008339: add r11, rbx
    r11 = v3520;

    // 0x141008340: add r11, r15
    r11 = v3528;

    // 0x14100834d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3032;

    // 0x14100838c: mov r14, rdi
    r14 = v3400;

    // 0x1410083a3: add r10, r11
    r10 = v3565;

    // 0x1410083ba: add r11, r15
    r11 = v3650;

    // 0x1410083d1: sub rbx, r11
    rbx = v3683;

    // 0x1410083e4: add r10, r11
    r10 = v3709;

    // 0x1410083eb: add r10, r14
    r10 = v3717;

    // 0x14100840b: mov r14, r8
    r14 = v3739;

    // 0x14100841b: mov rbx, r8
    rbx = v3767;

    // 0x141008459: mov r15, r14
    r15 = v3763;

    // 0x141008477: mov r11, rbx
    r11 = v3775;

    // 0x14100847e: mov rbx, r8
    rbx = v3807;

    // 0x141008481: sub rbx, r11
    rbx = v3883;

    // 0x141008488: sub r14, r11
    r14 = v3858;

    // 0x14100848b: sub r14, rbx
    r14 = v3897;

    // 0x1410084a2: add r11, r8
    r11 = v3915;

    // 0x1410084a5: add r11, rbx
    r11 = v3893;

    // 0x1410084ac: add r11, r14
    r11 = v3950;

    // 0x1410084f4: mov r15, rdi
    r15 = v3400;

    // 0x14100850b: add r10, rbx
    r10 = v3977;

    // 0x141008522: add rbx, r12
    rbx = v4062;

    // 0x141008539: sub r14, rbx
    r14 = v4095;

    // 0x141008549: mov r12, qword ptr [rbp - 0x10]
    r12 = v2977;

    // 0x141008550: add r10, rbx
    r10 = v4123;

    // 0x141008557: add r10, r15
    r10 = v4131;

    // 0x14100859f: mov r14, rdi
    r14 = v3400;

    // 0x1410085b6: add r10, r11
    r10 = v4166;

    // 0x1410085cd: add r11, r15
    r11 = v4251;

    // 0x1410085d4: mov r15, r9
    r15 = v3267;

    // 0x1410085e7: sub rbx, r11
    rbx = v4286;

    // 0x1410085fa: mov r9, r12
    r9 = v4121;

    // 0x1410085fd: add r10, r11
    r10 = v4312;

    // 0x141008604: add r10, r14
    r10 = v4322;

    // 0x14100860f: sub edx, ebx
    rdx = t2;

    // 0x141008611: add edx, 0xe293ff97
    rdx = t3;

    // 0x141008617: mov r11d, edx
    r11 = t3;

    // 0x14100862e: sub edx, r11d
    rdx = t3;

    // 0x14100863b: mov rbx, r15
    rbx = v4275;

    // 0x141008642: sub edx, r14d
    rdx = t3;

    // 0x1410086b1: add r12, rdx
    r12 = v4477;

    // 0x1410086c4: add rdx, r11
    rdx = v4564;

    // 0x1410086db: sub rsi, rdx
    rsi = v4593;

    // 0x1410086ee: add r12, rdx
    r12 = v4619;

    // 0x1410086f1: mov r8, rcx
    r8 = v3324;

    // 0x1410086f8: add r12, rdi
    r12 = v4627;

    // 0x141008729: add rcx, rdx
    rcx = v4651;

    // 0x14100875d: sub rdx, rsi
    rdx = v4737;

    // 0x141008771: add rcx, rsi
    rcx = v4763;

    // 0x141008785: add rdx, rdi
    rdx = v4781;

    // 0x141008796: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x14100879a: mov rdi, r15
    rdi = v4814;

    // 0x14100879d: xor rdi, rdx
    rdi = t4;

    // 0x1410087a0: imul rdi, rdx
    rdi = t5;

    // 0x1410087a4: mov rcx, rdi
    rcx = v4825;

    // 0x1410087a7: shr rcx, 0x3c
    rcx = t6;

    // 0x1410087ab: mov rsi, rdi
    rsi = v4825;

    // 0x1410087ae: shr rsi, 0x20
    rsi = t7;

    // 0x1410087b2: shr rsi, cl
    rsi = t8;

    // 0x1410087b5: xor rsi, rdi
    rsi = t9;

    // 0x1410087c2: mov r10, r15
    r10 = v4814;

    // 0x1410087c5: xor r10, rdi
    r10 = t10;

    // 0x1410087c8: imul r10, rdi
    r10 = t11;

    // 0x1410087cc: mov rcx, r10
    rcx = v4872;

    // 0x1410087cf: shr rcx, 0x3c
    rcx = t12;

    // 0x1410087d3: mov r8, r10
    r8 = v4872;

    // 0x1410087d6: shr r8, 0x20
    r8 = t13;

    // 0x1410087da: shr r8, cl
    r8 = t14;

    // 0x1410087dd: imul rsi, rdx
    rsi = t15;

    // 0x1410087e1: xor r8, r10
    r8 = t16;

    // 0x1410087e4: imul r8, rdi
    r8 = t17;

    // 0x1410087f2: mov rdi, r15
    rdi = v4814;

    // 0x1410087f5: xor rdi, rdx
    rdi = t18;

    // 0x1410087f8: imul rdi, rdx
    rdi = t19;

    // 0x1410087fc: mov rcx, rdi
    rcx = v4927;

    // 0x1410087ff: shr rcx, 0x3c
    rcx = t20;

    // 0x141008803: mov r11, rdi
    r11 = v4927;

    // 0x141008806: shr r11, 0x20
    r11 = t21;

    // 0x14100880a: shr r11, cl
    r11 = t22;

    // 0x14100880d: xor r11, rdi
    r11 = t23;

    // 0x141008810: imul r11, rdx
    r11 = t24;

    // 0x141008814: xor r11, rsi
    r11 = t25;

    // 0x141008821: xor r10, r11
    r10 = t26;

    // 0x14100882e: mov rdi, r15
    rdi = v4814;

    // 0x141008831: xor rdi, rdx
    rdi = t27;

    // 0x141008834: imul rdi, rdx
    rdi = t28;

    // 0x141008838: mov rcx, rdi
    rcx = v4994;

    // 0x14100883b: shr rcx, 0x3c
    rcx = t29;

    // 0x14100883f: mov r11, rdi
    r11 = v4994;

    // 0x141008842: shr r11, 0x20
    r11 = t30;

    // 0x141008846: shr r11, cl
    r11 = t31;

    // 0x141008849: xor r11, rdi
    r11 = t32;

    // 0x14100884c: imul r11, rdx
    r11 = t33;

    // 0x141008850: xor r11, rsi
    r11 = t34;

    // 0x14100885d: xor rcx, r11
    rcx = t35;

    // 0x141008860: xor r8, rsi
    r8 = t36;

    // 0x141008874: add rdx, r8
    rdx = t37;

    // 0x141008879: or rcx, r10
    rcx = t38;

    // 0x14100887c: sete dil
    rdi = t39;

    // 0x14100888a: mov r11, r15
    r11 = v4814;

    // 0x14100888d: xor r11, r10
    r11 = t40;

    // 0x141008890: imul r11, r10
    r11 = t41;

    // 0x141008894: mov rcx, r11
    rcx = v5105;

    // 0x141008897: shr rcx, 0x3c
    rcx = t42;

    // 0x14100889b: mov r14, r11
    r14 = v5105;

    // 0x14100889e: shr r14, 0x20
    r14 = t43;

    // 0x1410088a2: shr r14, cl
    r14 = t44;

    // 0x1410088a5: xor r14, r11
    r14 = t45;

    // 0x1410088a8: imul r14, r10
    r14 = t46;

    // 0x1410088ac: xor r14, rsi
    r14 = t47;

    // 0x1410088c1: sete cl
    rcx = t48;

    // 0x1410088c4: and ecx, edi
    rcx = t49;

    // 0x1410088c6: mov r8, rcx
    r8 = v5167;

    // 0x1410088d7: mov r10, r15
    r10 = v4814;

    // 0x1410088da: xor r10, rdi
    r10 = t50;

    // 0x1410088dd: imul r10, rdi
    r10 = t51;

    // 0x1410088e1: mov rcx, r10
    rcx = v5198;

    // 0x1410088e4: shr rcx, 0x3c
    rcx = t52;

    // 0x1410088e8: mov rsi, r10
    rsi = v5198;

    // 0x1410088eb: shr rsi, 0x20
    rsi = t53;

    // 0x1410088ef: shr rsi, cl
    rsi = t54;

    // 0x1410088f2: xor rsi, r10
    rsi = t55;

    // 0x1410088ff: mov r14, r15
    r14 = v4814;

    // 0x141008902: xor r14, r11
    r14 = t56;

    // 0x141008905: imul r14, r11
    r14 = t57;

    // 0x141008909: mov rcx, r14
    rcx = v5245;

    // 0x14100890c: shr rcx, 0x3c
    rcx = t58;

    // 0x141008910: mov r10, r14
    r10 = v5245;

    // 0x141008913: shr r10, 0x20
    r10 = t59;

    // 0x141008917: shr r10, cl
    r10 = t60;

    // 0x14100891a: imul rsi, rdi
    rsi = t61;

    // 0x14100891e: xor r10, r14
    r10 = t62;

    // 0x141008921: imul r10, r11
    r10 = t63;

    // 0x141008925: xor r10, rsi
    r10 = t64;

    // 0x141008932: mov r11, r15
    r11 = v4814;

    // 0x141008935: xor r11, rdi
    r11 = t65;

    // 0x141008938: imul r11, rdi
    r11 = t66;

    // 0x14100893c: mov rcx, r11
    rcx = v5307;

    // 0x14100893f: shr rcx, 0x3c
    rcx = t67;

    // 0x141008943: mov r14, r11
    r14 = v5307;

    // 0x141008946: shr r14, 0x20
    r14 = t68;

    // 0x14100894a: shr r14, cl
    r14 = t69;

    // 0x141008957: xor rcx, r10
    rcx = t70;

    // 0x14100895a: xor r14, r11
    r14 = t71;

    // 0x14100895d: imul r14, rdi
    r14 = t72;

    // 0x141008961: xor r14, rsi
    r14 = t73;

    // 0x14100896e: xor r10, r14
    r10 = t74;

    // 0x141008971: or r10, rcx
    r10 = t75;

    // 0x14100897e: mov r11, r15
    r11 = v4814;

    // 0x141008981: xor r11, rdi
    r11 = t76;

    // 0x141008984: imul r11, rdi
    r11 = t77;

    // 0x141008988: mov rcx, r11
    rcx = v5390;

    // 0x14100898b: shr rcx, 0x3c
    rcx = t78;

    // 0x14100898f: mov r14, r11
    r14 = v5390;

    // 0x141008992: shr r14, 0x20
    r14 = t79;

    // 0x141008996: shr r14, cl
    r14 = t80;

    // 0x141008999: xor r14, r11
    r14 = t81;

    // 0x14100899c: imul r14, rdi
    r14 = t82;

    // 0x1410089a0: xor r14, rsi
    r14 = t83;

    // 0x1410089ad: xor rcx, r14
    rcx = t84;

    // 0x1410089b0: imul rdx, r8
    rdx = t85;

    // 0x1410089c1: mov r14, rax
    r14 = v2846;

    // 0x1410089d5: sub rdi, rdx
    rdi = t86;

    // 0x1410089dc: or rcx, r10
    rcx = t87;

    // 0x1410089e4: sete al
    rax = t88;

    // 0x1410089f8: mov r8, r15
    r8 = v4814;

    // 0x1410089fb: xor r8, r10
    r8 = t89;

    // 0x1410089fe: imul r8, r10
    r8 = t90;

    // 0x141008a02: mov rcx, r8
    rcx = v5539;

    // 0x141008a05: shr rcx, 0x3c
    rcx = t91;

    // 0x141008a09: mov r11, r8
    r11 = v5539;

    // 0x141008a0c: shr r11, 0x20
    r11 = t92;

    // 0x141008a10: shr r11, cl
    r11 = t93;

    // 0x141008a13: xor r11, r8
    r11 = t94;

    // 0x141008a16: imul r11, r10
    r11 = t95;

    // 0x141008a1a: xor r11, rsi
    r11 = t96;

    // 0x141008a1d: add rdi, rdx
    rdi = v5446;

    // 0x141008a20: sub r11, rdi
    r11 = t97;

    // 0x141008a2d: add r13, r11
    r13 = t98;

    // 0x141008a3e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x141008a42: mov rsi, r8
    rsi = v5618;

    // 0x141008a45: xor rsi, rdx
    rsi = v5616;

    // 0x141008a4c: mov rcx, rsi
    rcx = v5629;

    // 0x141008a53: mov rax, rsi
    rax = v5629;

    // 0x141008a5a: shr rax, cl
    rax = v5644;

    // 0x141008a5d: add r13, rdi
    r13 = v5586;

    // 0x141008a71: mov rsi, r8
    rsi = v5618;

    // 0x141008a74: xor rsi, rdx
    rsi = v5677;

    // 0x141008a7b: mov rcx, rsi
    rcx = v5688;

    // 0x141008a82: mov rdi, rsi
    rdi = v5688;

    // 0x141008aad: mov rdi, r8
    rdi = v5618;

    // 0x141008ab0: xor rdi, rsi
    rdi = v5744;

    // 0x141008ab7: mov rcx, rdi
    rcx = v5755;

    // 0x141008abe: mov r10, rdi
    r10 = v5755;

    // 0x141008ae9: xor r8, rdi
    r8 = v5811;

    // 0x141008af0: mov rcx, r8
    rcx = v5820;

    // 0x141008af7: mov r10, r8
    r10 = v5820;

    // 0x141008b1b: mov rdx, rbx
    rdx = v4424;

    // 0x141008b20: mov r11, r14
    r11 = v5465;

    // 0x141008b34: sub rbx, r13
    rbx = t99;

    // 0x141008b52: mov rcx, rax
    rcx = v5952;

    // 0x141008b59: lea rax, [rbx + r13]
    rax = v5658;

    // 0x141008b67: sub r15, rax
    r15 = t100;

    // 0x141008b6a: neg rax
    rax = t101;

    // 0x141008b6d: add r15, 0x91a80
    r15 = t102;

    // 0x141008b78: sub rax, r15
    rax = v5984;

    // 0x141008b85: add r14, rax
    r14 = t103;

    // 0x141008b92: mov r9, qword ptr [rbp - 0x80]
    r9 = v3340;

    // 0x141008b96: mov rsi, r9
    rsi = v6024;

    // 0x141008b99: xor rsi, r10
    rsi = v6022;

    // 0x141008ba0: mov rcx, rsi
    rcx = v6035;

    // 0x141008ba7: mov rax, rsi
    rax = v6035;

    // 0x141008bbe: mov rsi, r9
    rsi = v6024;

    // 0x141008bc1: xor rsi, rdx
    rsi = v6071;

    // 0x141008bc8: mov rcx, rsi
    rcx = v6082;

    // 0x141008bcf: mov r8, rsi
    r8 = v6082;

    // 0x141008be7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2916;

    // 0x141008c18: mov rsi, r9
    rsi = v6024;

    // 0x141008c1b: xor rsi, rax
    rsi = v6180;

    // 0x141008c22: mov rcx, rsi
    rcx = v6191;

    // 0x141008c29: mov r10, rsi
    r10 = v6191;

    // 0x141008c5b: mov rax, r9
    rax = v6024;

    // 0x141008c5e: xor rax, rsi
    rax = v6264;

    // 0x141008c65: mov rcx, rax
    rcx = v6275;

    // 0x141008c6c: mov r10, rax
    r10 = v6275;

    // 0x141008c80: mov r11, qword ptr [rbp - 0x78]
    r11 = v4793;

    // 0x141008cab: mov rsi, rax
    rsi = v6358;

    // 0x141008cc1: mov r12, qword ptr [rbp - 0x20]
    r12 = v5167;

    // 0x141008cc5: and eax, r12d
    rax = t104;

    // 0x141008cc8: mov r11, qword ptr [rbp - 0x50]
    r11 = v5510;

    // 0x141008ccc: or eax, r11d
    rax = t104;

    // 0x141008cd2: and ecx, eax
    rcx = t105;

    // 0x141008cd4: or ecx, dword ptr [rbp - 0x10]
    rcx = t105;

    // 0x141008cda: and eax, ecx
    rax = t106;

    // 0x141008cdc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x141008ce0: sub rcx, r9
    rcx = v6442;

    // 0x141008ce3: and eax, 1
    rax = t107;

    // 0x141008ce6: mov r10, rsi
    r10 = v6365;

    // 0x141008ce9: or eax, r10d
    rax = t107;

    // 0x141008cec: imul rax, rcx
    rax = t108;

    // 0x141008cf0: add rax, r9
    rax = v6469;

    // 0x141008cfd: xor r9, rsi
    r9 = v6481;

    // 0x141008d04: mov rcx, r9
    rcx = v6490;

    // 0x141008d0b: mov rdi, r9
    rdi = v6490;

    // 0x141008d1f: sub rdi, r13
    rdi = t109;

    // 0x141008d22: sub rdi, rbx
    rdi = v6537;

    // 0x141008d25: sub rdi, r15
    rdi = v6545;

    // 0x141008d28: sub rdi, r14
    rdi = v6553;

    // 0x141008d35: add rdx, rdi
    rdx = t110;

    // 0x141008d38: add r13, qword ptr [rbp - 0x60]
    r13 = t111;

    // 0x141008d3c: add r13, rbx
    r13 = v6579;

    // 0x141008d3f: add r13, r15
    r13 = v6587;

    // 0x141008d42: add r13, r14
    r13 = v6595;

    // 0x141008d4f: add rcx, r13
    rcx = t112;

    // 0x141008d56: mov r13, r10
    r13 = v6460;

    // 0x141008d59: add rcx, rdx
    rcx = v6613;

    // 0x141008d60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141008d75: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5465;

    // 0x141008d7c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2844;

    // 0x141008d80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2818;

    // 0x141008d87: sub rcx, r14
    rcx = t113;

    // 0x141008d8a: sub rcx, rax
    rcx = t114;

    // 0x141008d97: add rdx, rcx
    rdx = t115;

    // 0x141008d9a: mov rdi, rdx
    rdi = v6703;

    // 0x141008d9d: imul rdi, r12
    rdi = t116;

    // 0x141008dae: mov rcx, rsi
    rcx = v6672;

    // 0x141008db1: lea rsi, [rax + rdi]
    rsi = t117;

    // 0x141008db5: sub r8, rsi
    r8 = t118;

    // 0x141008dc2: add r9, r8
    r9 = t119;

    // 0x141008dc5: mov r12, qword ptr [rbp - 0x58]
    r12 = v5467;

    // 0x141008dcd: add rdi, r9
    rdi = v6713;

    // 0x141008dd0: sub rdx, rdi
    rdx = t120;

    // 0x141008dd3: mov r10, rdx
    r10 = v6762;

    // 0x141008dd6: mov r15, r11
    r15 = v6406;

    // 0x141008dea: sub r8, rsi
    r8 = t121;

    // 0x141008ded: sub r8, r9
    r8 = v6787;

    // 0x141008df0: sub r8, r10
    r8 = v6795;

    // 0x141008dfd: add rbx, r8
    rbx = t122;

    // 0x141008e0d: sub r8, rsi
    r8 = t123;

    // 0x141008e10: sub r8, r9
    r8 = v6830;

    // 0x141008e18: sub r8, r10
    r8 = v6838;

    // 0x141008e1f: sub r8, rbx
    r8 = v6850;

    // 0x141008e22: sub rdx, rsi
    rdx = v6762;

    // 0x141008e25: mov r11, qword ptr [rbp - 0x10]
    r11 = v5952;

    // 0x141008e29: mov r9, r11
    r9 = v6876;

    // 0x141008e30: sub r8, r9
    r8 = v6860;

    // 0x141008e3d: add r10, r8
    r10 = t124;

    // 0x141008e43: add rax, rdi
    rax = t125;

    // 0x141008e46: add rax, rsi
    rax = v6910;

    // 0x141008e49: sub rdx, r9
    rdx = v6868;

    // 0x141008e4c: add rax, r9
    rax = v6918;

    // 0x141008e54: sub rdx, r10
    rdx = v6926;

    // 0x141008e57: add rax, r10
    rax = v6934;

    // 0x141008e64: add rsi, rax
    rsi = t126;

    // 0x141008e6f: add rsi, rdx
    rsi = v6964;

    // 0x141008e72: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008e84: mov rdi, rcx
    rdi = v6726;

    // 0x141008e8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3006;

    // 0x141008e91: sub rcx, rdx
    rcx = t127;

    // 0x141008e9e: add rax, rcx
    rax = t128;

    // 0x141008ea1: mov rsi, rax
    rsi = v7031;

    // 0x141008ea4: mov r14, qword ptr [rbp - 0x20]
    r14 = v5167;

    // 0x141008ea8: imul rsi, r14
    rsi = t129;

    // 0x141008eb9: mov rcx, rdi
    rcx = v7010;

    // 0x141008ebc: add rdx, rsi
    rdx = t130;

    // 0x141008ebf: sub r8, rdx
    r8 = t131;

    // 0x141008ecc: add rdi, r8
    rdi = t132;

    // 0x141008ed3: add rsi, rdi
    rsi = v7043;

    // 0x141008ed6: sub rax, rsi
    rax = t133;

    // 0x141008ed9: mov rsi, rax
    rsi = v7096;

    // 0x141008eed: sub r8, rdx
    r8 = t134;

    // 0x141008ef0: sub r8, rdi
    r8 = v7119;

    // 0x141008ef3: sub r8, rsi
    r8 = v7127;

    // 0x141008f00: add r9, r8
    r9 = t135;

    // 0x141008f10: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5917;

    // 0x141008f18: sub r8, rdx
    r8 = t136;

    // 0x141008f1b: sub r8, rdi
    r8 = v7168;

    // 0x141008f1e: sub r8, rsi
    r8 = v7176;

    // 0x141008f21: add rsi, r9
    rsi = v7164;

    // 0x141008f24: sub r8, r9
    r8 = v7184;

    // 0x141008f27: sub rax, rsi
    rax = v7096;

    // 0x141008f2a: mov r9, r11
    r9 = v6876;

    // 0x141008f31: sub r8, r9
    r8 = v7200;

    // 0x141008f3e: add r10, r8
    r10 = t137;

    // 0x141008f41: add rdi, rdx
    rdi = v7058;

    // 0x141008f44: add rdi, rsi
    rdi = v7240;

    // 0x141008f47: sub rax, r9
    rax = v7208;

    // 0x141008f4a: add rdi, r9
    rdi = v7248;

    // 0x141008f4d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6137;

    // 0x141008f55: sub rax, r10
    rax = v7256;

    // 0x141008f58: add rdi, r10
    rdi = v7264;

    // 0x141008f65: add rdx, rdi
    rdx = t138;

    // 0x141008f6c: add rdx, rax
    rdx = v7296;

    // 0x141008f6f: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x141008f7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3019;

    // 0x141008f81: mov r13, qword ptr [rbp - 0x90]
    r13 = v3763;

    // 0x141008f98: mov rdx, r9
    rdx = v7343;

    // 0x141008f9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3767;

    // 0x141008fa6: mov rdi, rcx
    rdi = v7357;

    // 0x141008fa9: sub rdi, rdx
    rdi = v7359;

    // 0x141008fb0: mov r15, r12
    r15 = v6748;

    // 0x141008fb3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3807;

    // 0x141008fba: mov r8, r14
    r8 = v7375;

    // 0x141008fbd: sub r8, rdx
    r8 = v7377;

    // 0x141008fc0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3858;

    // 0x141008fc7: mov rsi, r12
    rsi = v7387;

    // 0x141008fca: sub rsi, rdx
    rsi = v7389;

    // 0x141008fcd: add rdx, rdi
    rdx = v7369;

    // 0x141008fd0: sub r8, rdi
    r8 = v7379;

    // 0x141008fd3: sub rsi, rdi
    rsi = v7391;

    // 0x141008fd6: sub r9, rdx
    r9 = v7343;

    // 0x141008fd9: mov rdi, r9
    rdi = v7423;

    // 0x141008fdc: mov r10, qword ptr [rbp - 0x50]
    r10 = v5510;

    // 0x141008fe4: sub r8, rdi
    r8 = v7407;

    // 0x141008feb: sub rsi, rdi
    rsi = v7415;

    // 0x141008fee: add rdi, r8
    rdi = v7447;

    // 0x141008ff1: sub rsi, r8
    rsi = v7451;

    // 0x141008ff4: sub r9, rdi
    r9 = v7423;

    // 0x141008ff7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3915;

    // 0x141008ffe: add rdx, r8
    rdx = v7483;

    // 0x141009001: add rdx, rdi
    rdx = v7459;

    // 0x141009004: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5952;

    // 0x14100900c: sub rsi, rdi
    rsi = v7467;

    // 0x14100900f: sub r9, rdi
    r9 = v7475;

    // 0x141009012: add rdx, rdi
    rdx = v7503;

    // 0x141009019: sub r9, rsi
    r9 = v7515;

    // 0x14100901c: add rdx, rsi
    rdx = v7531;

    // 0x141009024: add rdx, r9
    rdx = v7551;

    // 0x14100902e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3048;

    // 0x141009035: sub rbx, r13
    rbx = t139;

    // 0x141009042: add rbx, rax
    rbx = t140;

    // 0x141009045: mov rax, rbx
    rax = v7586;

    // 0x141009048: mov r13, qword ptr [rbp - 0x20]
    r13 = v5167;

    // 0x14100904c: imul rax, r13
    rax = t141;

    // 0x141009050: sub rcx, rax
    rcx = t142;

    // 0x141009057: mov rdi, r14
    rdi = v7375;

    // 0x14100905a: sub rdi, rax
    rdi = t143;

    // 0x14100905d: sub r12, rax
    r12 = t144;

    // 0x141009060: lea rsi, [rax + rcx]
    rsi = v7598;

    // 0x141009064: mov rax, rdi
    rax = v7616;

    // 0x141009067: sub rax, rcx
    rax = v7634;

    // 0x14100906a: sub r12, rcx
    r12 = v7624;

    // 0x14100906d: sub rbx, rsi
    rbx = t145;

    // 0x141009070: mov rdx, rbx
    rdx = v7652;

    // 0x141009073: mov r9, r10
    r9 = v7433;

    // 0x14100907a: sub rax, rdx
    rax = v7636;

    // 0x14100907d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5917;

    // 0x141009085: sub r12, rdx
    r12 = v7644;

    // 0x141009088: add rdx, rax
    rdx = v7678;

    // 0x14100908b: sub r12, rax
    r12 = v7682;

    // 0x14100908e: mov rax, r12
    rax = v7698;

    // 0x141009091: mov r11, r8
    r11 = v7483;

    // 0x141009094: add r11, rsi
    r11 = v7632;

    // 0x141009097: sub rbx, rdx
    rbx = v7652;

    // 0x14100909a: add r11, rdx
    r11 = v7710;

    // 0x14100909d: mov rdi, r13
    rdi = v7596;

    // 0x1410090aa: imul r15, r13
    r15 = t146;

    // 0x1410090b8: lea r14, [r15 + rcx]
    r14 = t147;

    // 0x1410090c1: sub r15, r14
    r15 = v7738;

    // 0x1410090ce: add rdx, r15
    rdx = t148;

    // 0x1410090d5: sub r15, rdx
    r15 = v7750;

    // 0x1410090e2: add r8, r15
    r8 = t149;

    // 0x1410090f3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5050;

    // 0x1410090fa: sub r9, rsi
    r9 = t150;

    // 0x1410090fd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5952;

    // 0x14100910f: imul rdi, r10
    rdi = t151;

    // 0x141009113: sub r15, r8
    r15 = v7772;

    // 0x141009116: add r10, r15
    r10 = t152;

    // 0x141009121: sub rax, r12
    rax = v7706;

    // 0x141009124: sub rbx, r12
    rbx = v7718;

    // 0x141009127: add r11, r12
    r11 = v7726;

    // 0x14100912a: mov r13, qword ptr [rbp - 0x28]
    r13 = v6137;

    // 0x141009132: sub rbx, rax
    rbx = v7850;

    // 0x141009135: mov r12, r11
    r12 = v7858;

    // 0x141009138: add r12, rax
    r12 = v7880;

    // 0x14100913b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6625;

    // 0x141009143: add r12, rbx
    r12 = v7882;

    // 0x141009146: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x141009151: add rsi, qword ptr [rbp - 0x60]
    rsi = t153;

    // 0x14100915f: add rbx, rsi
    rbx = t154;

    // 0x141009162: add rbx, r9
    rbx = v7927;

    // 0x14100916c: sub r15, r10
    r15 = v7818;

    // 0x141009179: add r9, r15
    r9 = t155;

    // 0x141009180: sub r15, r9
    r15 = v7954;

    // 0x14100918d: add r15, rax
    r15 = t156;

    // 0x141009194: add rdi, qword ptr [rbp - 0x48]
    rdi = t157;

    // 0x141009198: add rdi, r14
    rdi = v7998;

    // 0x14100919b: add rdi, rdx
    rdi = v8006;

    // 0x14100919e: add rdi, r8
    rdi = v8014;

    // 0x1410091a1: add rdi, r10
    rdi = v8022;

    // 0x1410091a4: add rdi, r9
    rdi = v8030;

    // 0x1410091a7: add rdi, r15
    rdi = v8038;

    // 0x1410091aa: add rdi, qword ptr [rbp - 0x40]
    rdi = t158;

    // 0x1410091b8: add rax, rdi
    rax = t159;

    // 0x1410091bb: mov r12, rcx
    r12 = v7904;

    // 0x1410091c5: pop rbp
    rbp = v2057;

    // 0x1403cd5c5: mov rsp, r12
    rsp = v8072;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6473;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6987;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7308;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7555;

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
    rdx = v7896;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8130;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8106;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8100;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3550;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8301;

    // 0x1401c0827: imul r8, rdx
    r8 = t160;

    // 0x1401c082b: mov r13, r8
    r13 = v8311;

    // 0x1401c082e: shr r13, 0x20
    r13 = t161;

    // 0x1401c0832: mov rcx, r8
    rcx = v8311;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t162;

    // 0x1401c0839: shr r13, cl
    r13 = t163;

    // 0x1401c083c: xor r13, r8
    r13 = t164;

    // 0x1401c083f: imul r13, rdx
    r13 = t165;

    // 0x1401c0843: xor r13, rbx
    r13 = t166;

    // 0x1401c0850: imul rcx, r13
    rcx = t167;

    // 0x1401c085e: xor r14, rcx
    r14 = t168;

    // 0x1401c0861: imul r14, rax
    r14 = t169;

    // 0x1401c086f: imul rax, r13
    rax = t170;

    // 0x1401c087a: neg rax
    rax = t171;

    // 0x1401c088b: imul rax, r13
    rax = t172;

    // 0x1401c0896: neg rax
    rax = t173;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t174;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t175;

    // 0x1401c08b8: xor rbp, rax
    rbp = t176;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8393;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t177;

    // 0x1401c08d0: sub rax, r12
    rax = t178;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8428;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047133a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140115d5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140115d6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141008080: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100808f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa5;
    *(uint8_t*)0x7fff001fedd6 = 0x7f;
    *(uint8_t*)0x7fff001fedd5 = 0xfe;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141008098: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t263;
    *(uint8_t*)0x7fff001fedf6 = t264;
    *(uint8_t*)0x7fff001fedf5 = t265;
    *(uint8_t*)0x7fff001fedf4 = t266;
    *(uint8_t*)0x7fff001fedf3 = t267;
    *(uint8_t*)0x7fff001fedf2 = t268;
    *(uint8_t*)0x7fff001fedf1 = t269;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1410080a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t270;
    *(uint8_t*)0x7fff001fed7e = t271;
    *(uint8_t*)0x7fff001fed7d = t272;
    *(uint8_t*)0x7fff001fed7c = t273;
    *(uint8_t*)0x7fff001fed7b = t274;
    *(uint8_t*)0x7fff001fed7a = t275;
    *(uint8_t*)0x7fff001fed79 = t276;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1410080b0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t277;
    *(uint8_t*)0x7fff001fedc6 = t278;
    *(uint8_t*)0x7fff001fedc5 = t279;
    *(uint8_t*)0x7fff001fedc4 = t280;
    *(uint8_t*)0x7fff001fedc3 = t281;
    *(uint8_t*)0x7fff001fedc2 = t282;
    *(uint8_t*)0x7fff001fedc1 = t283;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1410080f5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7ce4adb1443e85bd;

    // 0x1410080f8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141008108: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x7ce4adb1443e85be;

    // 0x14100810f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141008120: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa0a317ad4bc9e08c;

    // 0x141008131: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa0a317ad4bc9e08b;

    // 0x141008137: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14100814c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2977;

    // 0x14100815e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t284;
    *(uint8_t*)0x7fff001fed76 = t285;
    *(uint8_t*)0x7fff001fed75 = t286;
    *(uint8_t*)0x7fff001fed74 = t287;
    *(uint8_t*)0x7fff001fed73 = t288;
    *(uint8_t*)0x7fff001fed72 = t289;
    *(uint8_t*)0x7fff001fed71 = t290;
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x14100816d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3019;

    // 0x14100817c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t291;
    *(uint8_t*)0x7fff001fee16 = t292;
    *(uint8_t*)0x7fff001fee15 = t293;
    *(uint8_t*)0x7fff001fee14 = t294;
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint64_t*)0x7fff001fee10 = v3032;

    // 0x141008180: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t298;

    // 0x141008190: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x1410081a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x1410081bf: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xf60dd39f163af1e9;

    // 0x1410081c2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410081d3: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xf60dd39f163af1ea;

    // 0x141008211: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x141008248: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14100829b: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3340;

    // 0x1410082e3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x141008351: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001ff03f = t306;
    *(uint8_t*)0x7fff001ff03e = t307;
    *(uint8_t*)0x7fff001ff03d = t308;
    *(uint8_t*)0x7fff001ff03c = t309;
    *(uint8_t*)0x7fff001ff03b = t310;
    *(uint8_t*)0x7fff001ff03a = t311;
    *(uint8_t*)0x7fff001ff039 = t312;
    *(uint64_t*)0x7fff001ff038 = v3550;

    // 0x14100841e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xea;
    *(uint8_t*)0x7fff001fed9e = 0x1e;
    *(uint8_t*)0x7fff001fed9d = 0x33;
    *(uint8_t*)0x7fff001fed9c = 0x53;
    *(uint8_t*)0x7fff001fed9b = 0xdf;
    *(uint8_t*)0x7fff001fed9a = 0x7e;
    *(uint8_t*)0x7fff001fed99 = 0x54;
    *(uint64_t*)0x7fff001fed98 = v3767;

    // 0x141008442: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x60;
    *(uint8_t*)0x7fff001fed96 = 0x41;
    *(uint8_t*)0x7fff001fed95 = 0xd9;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0x11;
    *(uint8_t*)0x7fff001fed91 = 0xe;
    *(uint64_t*)0x7fff001fed90 = v3807;

    // 0x14100845c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x52;
    *(uint8_t*)0x7fff001feda6 = 0xbd;
    *(uint8_t*)0x7fff001feda5 = 0x9d;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0xc;
    *(uint8_t*)0x7fff001feda1 = 0xb2;
    *(uint64_t*)0x7fff001feda0 = v3763;

    // 0x141008470: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xbd;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0xd9;
    *(uint8_t*)0x7fff001fed8b = 0x83;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xac;
    *(uint64_t*)0x7fff001fed88 = v3858;

    // 0x14100849b: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3915;

    // 0x1410084b9: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3954;

    // 0x141008564: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3954;

    // 0x14100860f: sub edx, ebx
    *(bytes<0>*)<sym> = t313;

    // 0x141008611: add edx, 0xe293ff97
    *(bytes<0>*)<sym> = t314;

    // 0x14100865e: mov dword ptr [r11 + r10], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x12;
    *(uint8_t*)0x7fff001ff021 = 0x4f;
    *(uint8_t*)0x7fff001ff020 = 0x80;
    *(uint32_t*)0x7fff001ff020 = 0x124f80;

    // 0x141008788: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v4793;

    // 0x141008863: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t315;
    *(uint8_t*)0x7fff001fedae = t316;
    *(uint8_t*)0x7fff001fedad = t317;
    *(uint8_t*)0x7fff001fedac = t318;
    *(uint8_t*)0x7fff001fedab = t319;
    *(uint8_t*)0x7fff001fedaa = t320;
    *(uint8_t*)0x7fff001feda9 = t321;
    *(uint64_t*)0x7fff001feda8 = v5050;

    // 0x1410088b9: cmp r14, rcx
    *(bytes<0>*)<sym> = t322;

    // 0x1410088c4: and ecx, edi
    *(bytes<0>*)<sym> = t323;

    // 0x1410088c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t324;
    *(uint8_t*)0x7fff001fee16 = t325;
    *(uint8_t*)0x7fff001fee15 = t326;
    *(uint8_t*)0x7fff001fee14 = t327;
    *(uint8_t*)0x7fff001fee13 = t328;
    *(uint8_t*)0x7fff001fee12 = t329;
    *(uint8_t*)0x7fff001fee11 = t330;
    *(uint64_t*)0x7fff001fee10 = v5167;

    // 0x1410089ba: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x5c;

    // 0x1410089c7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5467;

    // 0x1410089ea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5510;

    // 0x141008b23: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x7;
    *(uint8_t*)0x7fff001fedce = 0x94;
    *(uint8_t*)0x7fff001fedcd = 0x84;
    *(uint8_t*)0x7fff001fedcc = 0xfe;
    *(uint8_t*)0x7fff001fedcb = 0xe5;
    *(uint8_t*)0x7fff001fedca = 0xde;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v5465;

    // 0x141008b3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5917;

    // 0x141008b55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5952;

    // 0x141008bf0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6137;

    // 0x141008c07: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x687ace4898e94a85;

    // 0x141008c4b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x674db9eeef05c315;

    // 0x141008c84: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6306;

    // 0x141008c9c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x92d720967abdc823;

    // 0x141008cc5: and eax, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x141008cd2: and ecx, eax
    *(bytes<0>*)<sym> = t332;

    // 0x141008cda: and eax, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x141008ce3: and eax, 1
    *(bytes<0>*)<sym> = t334;

    // 0x141008d5c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t335;
    *(uint8_t*)0x7fff001fedf6 = t336;
    *(uint8_t*)0x7fff001fedf5 = t337;
    *(uint8_t*)0x7fff001fedf4 = t338;
    *(uint8_t*)0x7fff001fedf3 = t339;
    *(uint8_t*)0x7fff001fedf2 = t340;
    *(uint8_t*)0x7fff001fedf1 = t341;
    *(uint64_t*)0x7fff001fedf0 = v6627;

    // 0x141008d64: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t335;
    *(uint8_t*)0x7fff001fee46 = t336;
    *(uint8_t*)0x7fff001fee45 = t337;
    *(uint8_t*)0x7fff001fee44 = t338;
    *(uint8_t*)0x7fff001fee43 = t339;
    *(uint8_t*)0x7fff001fee42 = t340;
    *(uint8_t*)0x7fff001fee41 = t341;
    *(uint64_t*)0x7fff001fee40 = v6627;

    // 0x141008d67: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
    *(uint64_t*)0x7fff001fee48 = v6473;

    // 0x141008e67: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6625;

    // 0x141008e76: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
    *(uint64_t*)0x7fff001fee70 = v6987;

    // 0x141008f73: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v7308;

    // 0x141009027: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7555;

    // 0x14100914a: mov qword ptr [rcx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v7896;

    // 0x141009165: mov qword ptr [rcx + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v7935;

    // 0x1403cd5c8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd5cd;

    // 0x1403cd5d5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd5d9;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t377;
    *(uint8_t*)0x7fff001feff6 = t378;
    *(uint8_t*)0x7fff001feff5 = t379;
    *(uint8_t*)0x7fff001feff4 = t380;
    *(uint8_t*)0x7fff001feff3 = t381;
    *(uint8_t*)0x7fff001feff2 = t382;
    *(uint8_t*)0x7fff001feff1 = t383;
    *(uint64_t*)0x7fff001feff0 = v8136;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t384;
    *(uint8_t*)0x7fff001fefee = t385;
    *(uint8_t*)0x7fff001fefed = t386;
    *(uint8_t*)0x7fff001fefec = t387;
    *(uint8_t*)0x7fff001fefeb = t388;
    *(uint8_t*)0x7fff001fefea = t389;
    *(uint8_t*)0x7fff001fefe9 = t390;
    *(uint64_t*)0x7fff001fefe8 = v8112;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t391;
    *(uint8_t*)0x7fff001fefe6 = t392;
    *(uint8_t*)0x7fff001fefe5 = t393;
    *(uint8_t*)0x7fff001fefe4 = t394;
    *(uint8_t*)0x7fff001fefe3 = t395;
    *(uint8_t*)0x7fff001fefe2 = t396;
    *(uint8_t*)0x7fff001fefe1 = t397;
    *(uint64_t*)0x7fff001fefe0 = v8134;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8110;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t398;
    *(uint8_t*)0x7fff001fefd6 = t399;
    *(uint8_t*)0x7fff001fefd5 = t400;
    *(uint8_t*)0x7fff001fefd4 = t401;
    *(uint8_t*)0x7fff001fefd3 = t402;
    *(uint8_t*)0x7fff001fefd2 = t403;
    *(uint8_t*)0x7fff001fefd1 = t404;
    *(uint64_t*)0x7fff001fefd0 = v8120;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t405;
    *(uint8_t*)0x7fff001fefce = t406;
    *(uint8_t*)0x7fff001fefcd = t407;
    *(uint8_t*)0x7fff001fefcc = t408;
    *(uint8_t*)0x7fff001fefcb = t409;
    *(uint8_t*)0x7fff001fefca = t410;
    *(uint8_t*)0x7fff001fefc9 = t411;
    *(uint64_t*)0x7fff001fefc8 = v8152;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t412;
    *(uint8_t*)0x7fff001fefc6 = t413;
    *(uint8_t*)0x7fff001fefc5 = t414;
    *(uint8_t*)0x7fff001fefc4 = t415;
    *(uint8_t*)0x7fff001fefc3 = t416;
    *(uint8_t*)0x7fff001fefc2 = t417;
    *(uint8_t*)0x7fff001fefc1 = t418;
    *(uint64_t*)0x7fff001fefc0 = v8142;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t419;
    *(uint8_t*)0x7fff001fefbe = t420;
    *(uint8_t*)0x7fff001fefbd = t421;
    *(uint8_t*)0x7fff001fefbc = t422;
    *(uint8_t*)0x7fff001fefbb = t423;
    *(uint8_t*)0x7fff001fefba = t424;
    *(uint8_t*)0x7fff001fefb9 = t425;
    *(uint64_t*)0x7fff001fefb8 = v8150;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t426;
    *(uint8_t*)0x7fff001fef16 = t427;
    *(uint8_t*)0x7fff001fef15 = t428;
    *(uint8_t*)0x7fff001fef14 = t429;
    *(uint8_t*)0x7fff001fef13 = t430;
    *(uint8_t*)0x7fff001fef12 = t431;
    *(uint8_t*)0x7fff001fef11 = t432;
    *(uint64_t*)0x7fff001fef10 = v8156;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t433;
    *(uint8_t*)0xc7ac146427047829 = t433;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t434;
    *(uint8_t*)0xc7ac146427047829 = t434;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t435;
    *(uint8_t*)0xc7ac146427047829 = t435;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t436;
    *(uint8_t*)0xc7ac146427047829 = t436;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t437;
    *(uint8_t*)0xc7ac146427047829 = t437;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t438;
    *(uint8_t*)0xc7ac146427047829 = t438;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t439;
    *(uint8_t*)0xc7ac146427047829 = t439;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t440;
    *(uint8_t*)0xc7ac146427047829 = t440;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t441;
    *(uint8_t*)0xc7ac146427047829 = t441;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t442;
    *(uint8_t*)0xc7ac146427047829 = t442;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t443;
    *(uint8_t*)0xc7ac146427047829 = t443;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t444;
    *(uint8_t*)0xc7ac146427047829 = t444;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t445;
    *(uint8_t*)0xc7ac146427047829 = t445;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t446;
    *(uint8_t*)0xc7ac146427047829 = t446;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t447;
    *(uint8_t*)0xc7ac146427047829 = t447;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t448;
    *(uint8_t*)0xc7ac146427047829 = t448;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t449;
    *(uint8_t*)0xc7ac146427047829 = t449;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t450;
    *(uint8_t*)0xc7ac146427047829 = t450;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t451;
    *(uint8_t*)0xc7ac146427047829 = t451;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t452;
    *(uint8_t*)0xc7ac146427047829 = t452;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t453;
    *(uint8_t*)0xc7ac146427047829 = t453;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t454;
    *(uint8_t*)0xc7ac146427047829 = t454;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t455;
    *(uint8_t*)0xc7ac146427047829 = t455;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t456;
    *(uint8_t*)0xc7ac146427047829 = t456;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t457;
    *(uint8_t*)0xc7ac146427047829 = t457;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t458;
    *(uint8_t*)0xc7ac146427047829 = t458;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t459;
    *(uint8_t*)0xc7ac146427047829 = t459;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t460;
    *(uint8_t*)0xc7ac146427047829 = t460;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t461;
    *(uint8_t*)0xc7ac146427047829 = t461;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t462;
    *(uint8_t*)0xc7ac146427047829 = t462;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t463;
    *(uint8_t*)0xc7ac146427047829 = t463;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t464;
    *(uint8_t*)0xc7ac146427047829 = t464;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t465;
    *(uint8_t*)0xc7ac146427047829 = t465;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t466;
    *(uint8_t*)0xc7ac146427047829 = t466;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t467;
    *(uint8_t*)0xc7ac146427047829 = t467;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t468;
    *(uint8_t*)0xc7ac146427047829 = t468;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t469;
    *(uint8_t*)0xc7ac146427047829 = t469;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t470;
    *(uint8_t*)0xc7ac146427047829 = t470;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t471;
    *(uint8_t*)0xc7ac146427047829 = t471;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t472;
    *(uint8_t*)0xc7ac146427047829 = t472;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t473;
    *(uint8_t*)0xc7ac146427047829 = t473;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t474;
    *(uint8_t*)0xc7ac146427047829 = t474;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t475;
    *(uint8_t*)0xc7ac146427047829 = t475;
```
