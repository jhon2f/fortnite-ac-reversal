# Devirtualized pseudocode — chain driver_140475b37

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475b37` |
| seed | `0x76f96b53be1dfadb` |
| insns_emulated | `3777` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x32098723a2e327bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6407 |
| stmts after lifting | 2299 |
| constant-only writes before fold | 1212 |
| constant-only writes after fold  | 1212 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 645 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x32098723a2e3134f
   rcx = 0x7fff001ff0b0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x32098723a2e327c1
```

## CSE common sub-expressions

```
    t1 = (v3386 - v2829)
    t2 = (v3411 + v3388)
    t3 = (v3426 + v3418)
    t4 = (v3440 - v3436)
    t5 = (v3436 + v2829)
    t6 = (v3456 + v3452)
    t7 = (v3552 - v3436)
    t8 = (v3560 - v3452)
    t9 = (v3460 + v3576)
   t10 = (v3442 - v3452)
   t11 = (v3618 - v3576)
   t12 = (v3850 + v3388)
   t13 = (v3865 + v3857)
   t14 = (v3888 - v3875)
   t15 = (v3904 + v3896)
   t16 = (v3927 - v3875)
   t17 = (v3937 - v3914)
   t18 = (v3953 + v3945)
   t19 = (v3749 + v3875)
   t20 = (v3972 - v3875)
   t21 = (v3980 + v3914)
   t22 = (v3988 - v3914)
   t23 = (v3996 + v4014)
   t24 = (v4004 - v4014)
   t25 = (v4045 + v4037)
   t26 = (v5210 ^ v5206)
   t27 = (v5212 * v5206)
   t28 = (v5223 >> 0x3c)
   t29 = (v5232 >> 0x20)
   t30 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
   t31 = (v5241 ^ v5219)
   t32 = (v5257 ^ v5255)
   t33 = (v5259 * v5255)
   t34 = (v5270 >> 0x3c)
   t35 = (v5279 >> 0x20)
   t36 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t37 = (v5248 * v5206)
   t38 = (v5288 ^ v5266)
   t39 = (v5299 * v5255)
   t40 = (v5295 ^ v5306)
   t41 = (v5319 ^ v5317)
   t42 = (v5321 * v5317)
   t43 = (v5332 >> 0x3c)
   t44 = (v5341 >> 0x20)
   t45 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
   t46 = (v5357 ^ v5310)
   t47 = (v5350 ^ v5328)
   t48 = (v5377 * v5317)
   t49 = (v5384 ^ v5306)
   t50 = (v5395 ^ v5388)
   t51 = (v5419 ^ v5417)
   t52 = (v5421 * v5417)
   t53 = (v5432 >> 0x3c)
   t54 = (v5441 >> 0x20)
   t55 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
   t56 = (v5450 ^ v5428)
   t57 = (v5457 * v5417)
   t58 = (v5464 ^ v5306)
   t59 = (v5475 ^ v5468)
   t60 = (v5539 | v5359)
   t61 = (v5541 | v5484)
   t62 = concat(0x0, ((v5560 == 1) ? 0x1 : 0x0))
   t63 = (v5568 ^ v5566)
   t64 = (v5570 * v5566)
   t65 = (v5581 >> 0x3c)
   t66 = (v5590 >> 0x20)
   t67 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
   t68 = zext<?>(v5606)
   t69 = (v5599 ^ v5577)
   t70 = (v5625 * v5566)
   t71 = (v5632 ^ v5306)
   t72 = (v5662 - v5654)
   t73 = (v5672 + v5664)
   t74 = (v5674 * v5607)
   t75 = (v5682 + v5654)
   t76 = (v5698 ^ v5694)
   t77 = (v5700 * v5694)
   t78 = (v5711 >> 0x3c)
   t79 = (v5720 >> 0x20)
   t80 = (v5722 >> (zext<64>(extract<7:0>(v5713)) & 0x3f))
   t81 = (v5729 ^ v5707)
   t82 = (v5745 ^ v5743)
   t83 = (v5747 * v5743)
   t84 = (v5758 >> 0x3c)
   t85 = (v5767 >> 0x20)
   t86 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
   t87 = (v5736 * v5694)
   t88 = (v5776 ^ v5754)
   t89 = (v5787 * v5743)
   t90 = (v5833 - v5686)
   t91 = (v5783 ^ v5794)
   t92 = concat(0x0, ((v5882 == 1) ? 0x1 : 0x0))
   t93 = (v5890 ^ v5886)
   t94 = (v5892 * v5886)
   t95 = (v5903 >> 0x3c)
   t96 = (v5912 >> 0x20)
   t97 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
   t98 = zext<?>(v5928)
   t99 = (v5921 ^ v5899)
  t100 = (v5936 * v5886)
  t101 = (v5943 ^ v5794)
  t102 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
  t103 = (v5975 ^ v5973)
  t104 = (v5977 * v5973)
  t105 = (v5988 >> 0x3c)
  t106 = (v5997 >> 0x20)
  t107 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t108 = (v6006 ^ v5984)
  t109 = (v6028 * v5973)
  t110 = (v6035 ^ v5794)
  t111 = concat(0x0, ((v6054 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6060)
  t113 = zext<?>(v6068)
  t114 = (v6091 ^ v6089)
  t115 = (v6093 * v6089)
  t116 = (v6104 >> 0x3c)
  t117 = (v6113 >> 0x20)
  t118 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
  t119 = (v6122 ^ v6100)
  t120 = (v6129 * v6089)
  t121 = (v6136 ^ v5794)
  t122 = (v6140 - v5686)
  t123 = (v6147 - v5856)
  t124 = (v6203 + v6155)
  t125 = (v6205 * v6076)
  t126 = (v5856 + v6358)
  t127 = (v6362 + v5686)
  t128 = (v6385 - v6364)
  t129 = (v6364 + v3254)
  t130 = (v6395 + v6416)
  t131 = (v6630 - v5686)
  t132 = (v6632 - v5856)
  t133 = (v6640 - v6358)
  t134 = (v6648 - v6416)
  t135 = (v6664 + v6656)
  t136 = (v6697 - v2792)
  t137 = (v6699 - v6707)
  t138 = (v6719 + v6717)
  t139 = (v6775 * v6721)
  t140 = (v6740 - v6790)
  t141 = (v6802 + v6794)
  t142 = (v6721 - v6790)
  t143 = (v6790 + v3533)
  t144 = (v6812 - v6830)
  t145 = (v6820 + v6830)
  t146 = (v6871 - v6864)
  t147 = (v6881 + v6873)
  t148 = (v6891 * v6883)
  t149 = (v6906 - v6893)
  t150 = (v6922 + v6914)
  t151 = (v6883 - v6893)
  t152 = (v6893 + v6864)
  t153 = (v6932 - v6948)
  t154 = (v6940 + v6948)
  t155 = (v6968 + v6960)
  t156 = (v7001 & v7003)
  t157 = (v7005 + v7005)
  t158 = (v7003 + v7020)
  t159 = (v7022 - v7012)
  t160 = (v6548 - v7003)
  t161 = (v7042 | v5607)
  t162 = (v7034 * v7044)
  t163 = (v7024 & v7066)
  t164 = (v7075 >> 0x23)
  t165 = (v7084 >> 0x22)
  t166 = zext<?>(v7093)
  t167 = zext<?>(v7109)
  t168 = (v7026 & v7066)
  t169 = zext<?>(v7133)
  t170 = zext<?>(v7142)
  t171 = (v7143 << 0x23)
  t172 = (v7151 | v7118)
  t173 = (v7165 - v7003)
  t174 = (v7167 - v7062)
  t175 = (v7183 + v7062)
  t176 = (v7003 + v7187)
  t177 = (v7205 | v6766)
  t178 = -(v7187)
  t179 = (v7230 * v7223)
  t180 = (v7238 + v7195)
  t181 = (v7259 - v7252)
  t182 = (v7269 + v7261)
  t183 = (v7279 * v7271)
  t184 = (v7296 - v7281)
  t185 = (v7312 + v7304)
  t186 = (v7271 - v7281)
  t187 = (v7281 + v7252)
  t188 = (v7322 - v7338)
  t189 = (v7330 + v7338)
  t190 = (v7360 + v7352)
  t191 = (v7518 * v7044)
  t192 = (v7498 + v7520)
  t193 = -(v7524)
  t194 = (v7447 + v7532)
  t195 = (v7532 + v4545)
  t196 = (v7520 + v7566)
  t197 = (v7540 - v7566)
  t198 = (v7556 - v7566)
  t199 = (v7502 + v7570)
  t200 = (v7510 - v7570)
  t201 = (v7578 * v7610)
  t202 = (v7594 + v7612)
  t203 = (v7586 - v7612)
  t204 = (v7602 - v7612)
  t205 = (v7616 + v7640)
  t206 = (v7632 - v7640)
  t207 = (v7672 | v5397)
  t208 = (v7681 - v7683)
  t209 = concat(extract<63:8>(v7524), 0x0)
  t210 = concat(extract<63:8>(v7644), 0x96)
  t211 = (v7674 | v5359)
  t212 = concat(0x7fff001fee, ((v7709 == 0) ? 0x1 : 0x0))
  t213 = concat(0x7fff001fee, (((v7709 == 0) ? 0x1 : 0x0) & 0x96))
  t214 = zext<?>(v7817)
  t215 = (v7818 | v7610)
  t216 = (v7820 | v7809)
  t217 = (v7836 * v7829)
  t218 = (v7838 + v7683)
  t219 = (v7861 - v7863)
  t220 = (v7865 * v7829)
  t221 = (v7873 + v7863)
  t222 = (v7896 - v7158)
  t223 = (v7906 * v7898)
  t224 = (v7912 - v7158)
  t225 = (v7908 + v7158)
  t226 = (v7914 - v7908)
  t227 = (v7898 - v7908)
  t228 = (v7922 + v7942)
  t229 = (v7932 - v7942)
  t230 = (v8023 * v8031)
  t231 = (v8039 - v8033)
  t232 = (v8057 + v8055)
  t233 = (v8067 + v8033)
  t234 = (v8083 + v8075)
  t235 = (v8146 + v5636)
  t236 = (v8148 * v5607)
  t237 = (v8164 + v8156)
  t238 = (v8180 + v8182)
  t239 = (v8184 + 0x22950)
  t240 = (v8225 * v8031)
  t241 = (v7827 | v7564)
  t242 = (v8219 - v8233)
  t243 = (v8252 + v8244)
  t244 = (v8254 * v8237)
  t245 = (v8244 - v8262)
  t246 = (v8274 + v8266)
  t247 = (v8266 - v8284)
  t248 = (v8296 + v8288)
  t249 = (v8310 + v8233)
  t250 = (v8318 + v8262)
  t251 = (v8326 + v8284)
  t252 = (v8342 + v8182)
  t253 = (v8350 + v6678)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v3267)
  t339 = extract<55:48>(v3267)
  t340 = extract<47:40>(v3267)
  t341 = extract<39:32>(v3267)
  t342 = extract<31:24>(v3267)
  t343 = extract<23:16>(v3267)
  t344 = extract<15:8>(v3267)
  t345 = extract<63:56>(v3280)
  t346 = extract<55:48>(v3280)
  t347 = extract<47:40>(v3280)
  t348 = extract<39:32>(v3280)
  t349 = extract<31:24>(v3280)
  t350 = extract<23:16>(v3280)
  t351 = extract<15:8>(v3280)
  t352 = extract<63:56>(v3293)
  t353 = extract<55:48>(v3293)
  t354 = extract<47:40>(v3293)
  t355 = extract<39:32>(v3293)
  t356 = extract<31:24>(v3293)
  t357 = extract<23:16>(v3293)
  t358 = extract<15:8>(v3293)
  t359 = extract<63:56>(v3306)
  t360 = extract<55:48>(v3306)
  t361 = extract<47:40>(v3306)
  t362 = extract<39:32>(v3306)
  t363 = extract<31:24>(v3306)
  t364 = extract<23:16>(v3306)
  t365 = extract<15:8>(v3306)
  t366 = extract<63:56>(v3332)
  t367 = extract<55:48>(v3332)
  t368 = extract<47:40>(v3332)
  t369 = extract<39:32>(v3332)
  t370 = extract<31:24>(v3332)
  t371 = extract<23:16>(v3332)
  t372 = extract<15:8>(v3332)
  t373 = extract<63:56>(v3345)
  t374 = extract<55:48>(v3345)
  t375 = extract<47:40>(v3345)
  t376 = extract<39:32>(v3345)
  t377 = extract<31:24>(v3345)
  t378 = extract<23:16>(v3345)
  t379 = extract<15:8>(v3345)
  t380 = extract<63:56>(v3358)
  t381 = extract<55:48>(v3358)
  t382 = extract<47:40>(v3358)
  t383 = extract<39:32>(v3358)
  t384 = extract<31:24>(v3358)
  t385 = extract<23:16>(v3358)
  t386 = extract<15:8>(v3358)
  t387 = extract<63:56>(v3371)
  t388 = extract<55:48>(v3371)
  t389 = extract<47:40>(v3371)
  t390 = extract<39:32>(v3371)
  t391 = extract<31:24>(v3371)
  t392 = extract<23:16>(v3371)
  t393 = extract<15:8>(v3371)
  t394 = extract<63:56>(v3388)
  t395 = extract<55:48>(v3388)
  t396 = extract<47:40>(v3388)
  t397 = extract<39:32>(v3388)
  t398 = extract<31:24>(v3388)
  t399 = extract<23:16>(v3388)
  t400 = extract<15:8>(v3388)
  t401 = extract<63:56>(v4018)
  t402 = extract<55:48>(v4018)
  t403 = extract<47:40>(v4018)
  t404 = extract<39:32>(v4018)
  t405 = extract<31:24>(v4018)
  t406 = extract<23:16>(v4018)
  t407 = extract<15:8>(v4018)
  t408 = extract<63:56>(v4370)
  t409 = extract<55:48>(v4370)
  t410 = extract<47:40>(v4370)
  t411 = extract<39:32>(v4370)
  t412 = extract<31:24>(v4370)
  t413 = extract<23:16>(v4370)
  t414 = extract<15:8>(v4370)
  t415 = extract<63:56>(v5359)
  t416 = extract<55:48>(v5359)
  t417 = extract<47:40>(v5359)
  t418 = extract<39:32>(v5359)
  t419 = extract<31:24>(v5359)
  t420 = extract<23:16>(v5359)
  t421 = extract<15:8>(v5359)
  t422 = extract<63:56>(v5397)
  t423 = extract<55:48>(v5397)
  t424 = extract<47:40>(v5397)
  t425 = extract<39:32>(v5397)
  t426 = extract<31:24>(v5397)
  t427 = extract<23:16>(v5397)
  t428 = extract<15:8>(v5397)
  t429 = extract<63:56>(v5477)
  t430 = extract<55:48>(v5477)
  t431 = extract<47:40>(v5477)
  t432 = extract<39:32>(v5477)
  t433 = extract<31:24>(v5477)
  t434 = extract<23:16>(v5477)
  t435 = extract<15:8>(v5477)
  t436 = (extract<31:0>(v5564) & 0x1)
  t437 = extract<63:56>(v5607)
  t438 = extract<55:48>(v5607)
  t439 = extract<47:40>(v5607)
  t440 = extract<39:32>(v5607)
  t441 = extract<31:24>(v5606)
  t442 = extract<23:16>(v5606)
  t443 = extract<15:8>(v5606)
  t444 = extract<63:56>(v5636)
  t445 = extract<55:48>(v5636)
  t446 = extract<47:40>(v5636)
  t447 = extract<39:32>(v5636)
  t448 = extract<31:24>(v5636)
  t449 = extract<23:16>(v5636)
  t450 = extract<15:8>(v5636)
  t451 = (v5860 - v5867)
  t452 = (extract<31:0>(v5884) & 0x1)
  t453 = (v5947 - v5954)
  t454 = (v6039 - v6046)
  t455 = (extract<31:0>(v6058) & extract<31:0>(v5971))
  t456 = (v6060 & v5928)
  t457 = extract<63:56>(v6069)
  t458 = extract<55:48>(v6069)
  t459 = extract<47:40>(v6069)
  t460 = extract<39:32>(v6069)
  t461 = extract<31:24>(v6068)
  t462 = extract<23:16>(v6068)
  t463 = extract<15:8>(v6068)
  t464 = extract<63:56>(v6678)
  t465 = extract<55:48>(v6678)
  t466 = extract<47:40>(v6678)
  t467 = extract<39:32>(v6678)
  t468 = extract<31:24>(v6678)
  t469 = extract<23:16>(v6678)
  t470 = extract<15:8>(v6678)
  t471 = extract<63:56>(v6768)
  t472 = extract<55:48>(v6768)
  t473 = extract<47:40>(v6768)
  t474 = extract<39:32>(v6768)
  t475 = extract<63:56>(v6982)
  t476 = extract<55:48>(v6982)
  t477 = extract<47:40>(v6982)
  t478 = extract<39:32>(v6982)
  t479 = extract<31:24>(v6982)
  t480 = extract<23:16>(v6982)
  t481 = extract<15:8>(v6982)
  t482 = extract<63:56>(v7044)
  t483 = extract<55:48>(v7044)
  t484 = extract<47:40>(v7044)
  t485 = extract<39:32>(v7044)
  t486 = extract<31:24>(v7044)
  t487 = extract<23:16>(v7044)
  t488 = extract<15:8>(v7044)
  t489 = (extract<31:0>(v7086) & 0x1d337a73)
  t490 = (v7068 - v7020)
  t491 = (extract<31:0>(v7077) + zext<?>(v7103))
  t492 = (v7068 - v7118)
  t493 = (v7109 - (v7093 + zext<?>(v7127)))
  t494 = (v7133 + 0xe99bd39)
  t495 = extract<63:56>(v7719)
  t496 = extract<55:48>(v7719)
  t497 = extract<47:40>(v7719)
  t498 = extract<39:32>(v7719)
  t499 = extract<31:24>(v7719)
  t500 = extract<23:16>(v7719)
  t501 = extract<15:8>(v7719)
  t502 = extract<63:56>(v6854)
  t503 = extract<55:48>(v6854)
  t504 = extract<47:40>(v6854)
  t505 = extract<39:32>(v6854)
  t506 = extract<31:24>(v6854)
  t507 = extract<23:16>(v6854)
  t508 = extract<15:8>(v6854)
  t509 = extract<63:56>(v7743)
  t510 = extract<55:48>(v7743)
  t511 = extract<47:40>(v7743)
  t512 = extract<39:32>(v7743)
  t513 = extract<31:24>(v7743)
  t514 = extract<23:16>(v7743)
  t515 = extract<15:8>(v7743)
  t516 = extract<63:56>(v7242)
  t517 = extract<55:48>(v7242)
  t518 = extract<47:40>(v7242)
  t519 = extract<39:32>(v7242)
  t520 = extract<31:24>(v7242)
  t521 = extract<23:16>(v7242)
  t522 = extract<15:8>(v7242)
  t523 = extract<63:56>(v7387)
  t524 = extract<55:48>(v7387)
  t525 = extract<47:40>(v7387)
  t526 = extract<39:32>(v7387)
  t527 = extract<31:24>(v7387)
  t528 = extract<23:16>(v7387)
  t529 = extract<15:8>(v7387)
  t530 = extract<63:56>(v7664)
  t531 = extract<55:48>(v7664)
  t532 = extract<47:40>(v7664)
  t533 = extract<39:32>(v7664)
  t534 = extract<31:24>(v7664)
  t535 = extract<23:16>(v7664)
  t536 = extract<15:8>(v7664)
  t537 = (((v7709 == 0) ? 0x1 : 0x0) & 0x96)
  t538 = zext<?>(v7816)
  t539 = extract<63:56>(v7842)
  t540 = extract<55:48>(v7842)
  t541 = extract<47:40>(v7842)
  t542 = extract<39:32>(v7842)
  t543 = extract<31:24>(v7842)
  t544 = extract<23:16>(v7842)
  t545 = extract<15:8>(v7842)
  t546 = extract<63:56>(v7877)
  t547 = extract<55:48>(v7877)
  t548 = extract<47:40>(v7877)
  t549 = extract<39:32>(v7877)
  t550 = extract<31:24>(v7877)
  t551 = extract<23:16>(v7877)
  t552 = extract<15:8>(v7877)
  t553 = extract<63:56>(v7968)
  t554 = extract<55:48>(v7968)
  t555 = extract<47:40>(v7968)
  t556 = extract<39:32>(v7968)
  t557 = extract<31:24>(v7968)
  t558 = extract<23:16>(v7968)
  t559 = extract<15:8>(v7968)
  t560 = extract<63:56>(v8097)
  t561 = extract<55:48>(v8097)
  t562 = extract<47:40>(v8097)
  t563 = extract<39:32>(v8097)
  t564 = extract<31:24>(v8097)
  t565 = extract<23:16>(v8097)
  t566 = extract<15:8>(v8097)
  t567 = extract<63:56>(v8192)
  t568 = extract<55:48>(v8192)
  t569 = extract<47:40>(v8192)
  t570 = extract<39:32>(v8192)
  t571 = extract<31:24>(v8192)
  t572 = extract<23:16>(v8192)
  t573 = extract<15:8>(v8192)
  t574 = extract<7:0>(v8424)
  t575 = (0x2 * extract<7:0>(v8424))
  t576 = (0x3 * extract<7:0>(v8424))
  t577 = (0x4 * extract<7:0>(v8424))
  t578 = (0x5 * extract<7:0>(v8424))
  t579 = (0x6 * extract<7:0>(v8424))
  t580 = (0x7 * extract<7:0>(v8424))
  t581 = (0x8 * extract<7:0>(v8424))
  t582 = (0x9 * extract<7:0>(v8424))
  t583 = (0xa * extract<7:0>(v8424))
  t584 = (0xb * extract<7:0>(v8424))
  t585 = (0xc * extract<7:0>(v8424))
  t586 = (0xd * extract<7:0>(v8424))
  t587 = (0xe * extract<7:0>(v8424))
  t588 = (0xf * extract<7:0>(v8424))
  t589 = (0x10 * extract<7:0>(v8424))
  t590 = (0x11 * extract<7:0>(v8424))
  t591 = (0x12 * extract<7:0>(v8424))
  t592 = (0x13 * extract<7:0>(v8424))
  t593 = (0x14 * extract<7:0>(v8424))
  t594 = (0x15 * extract<7:0>(v8424))
  t595 = (0x16 * extract<7:0>(v8424))
  t596 = (0x17 * extract<7:0>(v8424))
  t597 = (0x18 * extract<7:0>(v8424))
  t598 = (0x19 * extract<7:0>(v8424))
  t599 = (0x1a * extract<7:0>(v8424))
  t600 = (0x1b * extract<7:0>(v8424))
  t601 = (0x1c * extract<7:0>(v8424))
  t602 = (0x1d * extract<7:0>(v8424))
  t603 = (0x1e * extract<7:0>(v8424))
  t604 = (0x1f * extract<7:0>(v8424))
  t605 = (0x20 * extract<7:0>(v8424))
  t606 = (0x21 * extract<7:0>(v8424))
  t607 = (0x22 * extract<7:0>(v8424))
  t608 = (0x23 * extract<7:0>(v8424))
  t609 = (0x24 * extract<7:0>(v8424))
  t610 = (0x25 * extract<7:0>(v8424))
  t611 = (0x26 * extract<7:0>(v8424))
  t612 = (0x27 * extract<7:0>(v8424))
  t613 = (0x28 * extract<7:0>(v8424))
  t614 = (0x29 * extract<7:0>(v8424))
  t615 = (0x2a * extract<7:0>(v8424))
  t616 = (0x2b * extract<7:0>(v8424))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142274f43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141670d46: mov rbp, rsp
    rbp = v2770;

    // 0x141670d50: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141670d5c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141670d6b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141670da7: mov r9, rax
    r9 = v2860;

    // 0x141670daa: mov r10, rax
    r10 = v2860;

    // 0x141670dad: xor r9, rdi
    r9 = v2862;

    // 0x141670db4: mov rcx, r9
    rcx = v2875;

    // 0x141670dbb: mov rax, r9
    rax = v2875;

    // 0x141670dd9: mov rdi, r10
    rdi = v2866;

    // 0x141670ddc: xor rdi, rdx
    rdi = v2923;

    // 0x141670de3: mov rcx, rdi
    rcx = v2934;

    // 0x141670dea: mov r9, rdi
    r9 = v2934;

    // 0x141670dfe: mov r11, r9
    r11 = v2970;

    // 0x141670e18: mov rdi, r10
    rdi = v2866;

    // 0x141670e1f: xor rdi, rax
    rdi = v2992;

    // 0x141670e26: mov rcx, rdi
    rcx = v3014;

    // 0x141670e2d: mov r9, rdi
    r9 = v3014;

    // 0x141670e54: or rcx, rdx
    rcx = v2985;

    // 0x141670e64: mov rdi, r10
    rdi = v2866;

    // 0x141670e67: xor rdi, rdx
    rdi = v3097;

    // 0x141670e6e: mov rcx, rdi
    rcx = v3108;

    // 0x141670e75: mov r9, rdi
    r9 = v3108;

    // 0x141670ea3: imul rsi, r13
    rsi = v2904;

    // 0x141670eca: mov rdx, rcx
    rdx = v3211;

    // 0x141670ed7: mov rax, r11
    rax = v3217;

    // 0x141670ee1: imul rax, rdx
    rax = v3227;

    // 0x141670ee5: mov rsi, rdx
    rsi = v3213;

    // 0x141670eec: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141670ef7: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141670f03: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141670f0c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141670f18: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141670f24: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141670f33: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141670f42: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141670f51: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141670f60: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141670f73: mov rcx, r9
    rcx = v3358;

    // 0x141670f76: sub rcx, rbx
    rcx = t1;

    // 0x141670f87: mov r9, r8
    r9 = v2818;

    // 0x141670f8d: add rax, rcx
    rax = t2;

    // 0x141670f9a: add rdx, rax
    rdx = t3;

    // 0x141670f9d: imul rdx, r13
    rdx = v3428;

    // 0x141670fa1: mov r14, r11
    r14 = v3217;

    // 0x141670fa4: sub r14, rdx
    r14 = t4;

    // 0x141670fa7: mov rcx, r14
    rcx = v3442;

    // 0x141670faa: imul rcx, rsi
    rcx = v3450;

    // 0x141670fae: lea rsi, [rdx + rbx]
    rsi = t5;

    // 0x141670fb2: mov r8, rbx
    r8 = v2829;

    // 0x141670fb5: add rsi, rcx
    rsi = t6;

    // 0x141670ffa: mov r15, qword ptr [rbp - 0x20]
    r15 = v2792;

    // 0x14167100e: sub rbx, rdx
    rbx = t7;

    // 0x141671011: sub rbx, rcx
    rbx = t8;

    // 0x141671014: imul rbx, rdi
    rbx = v3568;

    // 0x14167101c: add rsi, rbx
    rsi = t9;

    // 0x141671031: sub r14, rcx
    r14 = t10;

    // 0x141671034: sub r14, rbx
    r14 = t11;

    // 0x14167104f: imul r14, rax
    r14 = v3626;

    // 0x141671053: mov rbx, rax
    rbx = v3616;

    // 0x14167106b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2831;

    // 0x14167107f: mov r10, r13
    r10 = v3169;

    // 0x141671086: imul rcx, r13
    rcx = v3716;

    // 0x141671097: mov r13, qword ptr [rbp - 0x30]
    r13 = v3213;

    // 0x14167109b: imul r11, r13
    r11 = v3741;

    // 0x1416710b0: mov rcx, r15
    rcx = v3523;

    // 0x1416710ea: imul rax, rbx
    rax = v3798;

    // 0x1416710ff: add rcx, qword ptr [rbp - 0x10]
    rcx = t12;

    // 0x14167110d: add rax, rcx
    rax = t13;

    // 0x141671110: imul rax, r10
    rax = v3867;

    // 0x141671124: sub rdx, rax
    rdx = t14;

    // 0x141671131: add rcx, rdx
    rcx = t15;

    // 0x141671134: imul rcx, r13
    rcx = v3906;

    // 0x141671148: mov rdi, rsi
    rdi = v3704;

    // 0x14167114b: sub rdx, rax
    rdx = t16;

    // 0x14167114e: sub rdx, rcx
    rdx = t17;

    // 0x14167115b: add rsi, rdx
    rsi = t18;

    // 0x14167116e: add r8, rax
    r8 = t19;

    // 0x141671171: sub rdx, rax
    rdx = t20;

    // 0x141671174: add r8, rcx
    r8 = t21;

    // 0x141671177: sub rdx, rcx
    rdx = t22;

    // 0x14167117a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3499;

    // 0x14167117e: imul rsi, rdi
    rsi = v3955;

    // 0x141671182: add r8, rsi
    r8 = t23;

    // 0x141671189: sub rdx, rsi
    rdx = t24;

    // 0x141671196: add rbx, rdx
    rbx = t25;

    // 0x1416711ca: mov r15, r9
    r15 = v3409;

    // 0x1416711da: imul rcx, r13
    rcx = v4085;

    // 0x1416711e1: mov rax, qword ptr [rbp - 0xa0]
    rax = v3319;

    // 0x1416711ee: imul r8, rdi
    r8 = v4136;

    // 0x1416711fa: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x141671201: mov r13, rdi
    r13 = v4158;

    // 0x141671207: mov rax, rdi
    rax = v4158;

    // 0x141671218: mov r11, rcx
    r11 = v4185;

    // 0x14167122d: mov rdx, r12
    rdx = v4209;

    // 0x14167123b: add rdx, r10
    rdx = v4222;

    // 0x14167123e: mov rsi, rdx
    rsi = v4226;

    // 0x141671241: add rdx, r11
    rdx = v4191;

    // 0x14167125e: mov r9, rdx
    r9 = v4236;

    // 0x141671264: add r9, r9
    r9 = v4264;

    // 0x141671267: add rdx, r14
    rdx = v4260;

    // 0x14167126a: mov r14, rdx
    r14 = v4279;

    // 0x14167126d: sub rdx, r9
    rdx = v4279;

    // 0x14167129b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3616;

    // 0x14167129f: imul rbx, r13
    rbx = v4047;

    // 0x1416712b4: mov r9, r11
    r9 = v4253;

    // 0x141671319: imul r9, r13
    r9 = v4563;

    // 0x14167132d: mov r13, qword ptr [rbp - 0x20]
    r13 = v2792;

    // 0x14167133b: mov rax, rdi
    rax = v4596;

    // 0x141671357: imul rcx, rax
    rcx = v4616;

    // 0x141671372: mov rcx, rdi
    rcx = v4596;

    // 0x141671385: imul rdx, rax
    rdx = v4687;

    // 0x1416713a0: mov rcx, rdi
    rcx = v4596;

    // 0x1416713b3: imul rdx, rax
    rdx = v4747;

    // 0x1416713da: imul rcx, rax
    rcx = v4794;

    // 0x1416713f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2866;

    // 0x1416713f9: xor rsi, rax
    rsi = v4833;

    // 0x141671400: mov rcx, rsi
    rcx = v4844;

    // 0x141671407: mov rdx, rsi
    rdx = v4844;

    // 0x14167141c: mov r14, rdx
    r14 = v4884;

    // 0x141671430: mov r13, qword ptr [rbp - 0x88]
    r13 = v2805;

    // 0x141671437: mov rdi, r13
    rdi = v4906;

    // 0x14167143a: xor rdi, rdx
    rdi = v4904;

    // 0x141671441: mov rcx, rdi
    rcx = v4917;

    // 0x141671448: mov rax, rdi
    rax = v4917;

    // 0x14167145f: mov r11, r13
    r11 = v4906;

    // 0x141671462: xor r11, r10
    r11 = v4953;

    // 0x141671469: mov rcx, r11
    rcx = v4964;

    // 0x141671470: mov rdi, r11
    rdi = v4964;

    // 0x141671492: mov r10, r13
    r10 = v4906;

    // 0x141671495: xor r10, rdx
    r10 = v5015;

    // 0x14167149c: mov rcx, r10
    rcx = v5026;

    // 0x1416714a3: mov r11, r10
    r11 = v5026;

    // 0x1416714de: mov r10, r13
    r10 = v4906;

    // 0x1416714e1: xor r10, rdi
    r10 = v5098;

    // 0x1416714e8: mov rcx, r10
    rcx = v5109;

    // 0x1416714ef: mov r11, r10
    r11 = v5109;

    // 0x14167152b: mov r12, rcx
    r12 = v5186;

    // 0x14167153c: mov r14, qword ptr [rbp - 0x98]
    r14 = v3293;

    // 0x141671543: mov rdx, r14
    rdx = v5208;

    // 0x141671546: xor rdx, r10
    rdx = t26;

    // 0x141671549: imul rdx, r10
    rdx = t27;

    // 0x14167154d: mov rcx, rdx
    rcx = v5219;

    // 0x141671550: shr rcx, 0x3c
    rcx = t28;

    // 0x141671554: mov rdi, rdx
    rdi = v5219;

    // 0x141671557: shr rdi, 0x20
    rdi = t29;

    // 0x14167155b: shr rdi, cl
    rdi = t30;

    // 0x14167155e: xor rdi, rdx
    rdi = t31;

    // 0x14167156b: mov rbx, r14
    rbx = v5208;

    // 0x14167156e: xor rbx, r11
    rbx = t32;

    // 0x141671571: imul rbx, r11
    rbx = t33;

    // 0x141671575: mov rcx, rbx
    rcx = v5266;

    // 0x141671578: shr rcx, 0x3c
    rcx = t34;

    // 0x14167157c: mov rdx, rbx
    rdx = v5266;

    // 0x14167157f: shr rdx, 0x20
    rdx = t35;

    // 0x141671583: shr rdx, cl
    rdx = t36;

    // 0x141671586: imul rdi, r10
    rdi = t37;

    // 0x14167158a: xor rdx, rbx
    rdx = t38;

    // 0x14167158d: imul rdx, r11
    rdx = t39;

    // 0x141671591: xor rdi, rdx
    rdi = t40;

    // 0x14167159e: mov r11, r14
    r11 = v5208;

    // 0x1416715a1: xor r11, r10
    r11 = t41;

    // 0x1416715a4: imul r11, r10
    r11 = t42;

    // 0x1416715a8: mov rcx, r11
    rcx = v5328;

    // 0x1416715ab: shr rcx, 0x3c
    rcx = t43;

    // 0x1416715af: mov rbx, r11
    rbx = v5328;

    // 0x1416715b2: shr rbx, 0x20
    rbx = t44;

    // 0x1416715b6: shr rbx, cl
    rbx = t45;

    // 0x1416715c3: xor rax, rdi
    rax = t46;

    // 0x1416715cd: xor rbx, r11
    rbx = t47;

    // 0x1416715d0: imul rbx, r10
    rbx = t48;

    // 0x1416715d4: xor rbx, rdx
    rbx = t49;

    // 0x1416715e1: xor rcx, rbx
    rcx = t50;

    // 0x1416715e4: mov rbx, rcx
    rbx = v5397;

    // 0x1416715f8: mov r10, r14
    r10 = v5208;

    // 0x1416715fb: xor r10, rdi
    r10 = t51;

    // 0x1416715fe: imul r10, rdi
    r10 = t52;

    // 0x141671602: mov rcx, r10
    rcx = v5428;

    // 0x141671605: shr rcx, 0x3c
    rcx = t53;

    // 0x141671609: mov r11, r10
    r11 = v5428;

    // 0x14167160c: shr r11, 0x20
    r11 = t54;

    // 0x141671610: shr r11, cl
    r11 = t55;

    // 0x141671613: xor r11, r10
    r11 = t56;

    // 0x141671616: imul r11, rdi
    r11 = t57;

    // 0x14167161a: xor r11, rdx
    r11 = t58;

    // 0x141671627: xor rcx, r11
    rcx = t59;

    // 0x14167162a: mov r11, rcx
    r11 = v5477;

    // 0x141671634: imul rsi, r12
    rsi = v5167;

    // 0x141671638: mov r12, qword ptr [rbp - 0x30]
    r12 = v3213;

    // 0x141671656: imul r10, rcx
    r10 = v5514;

    // 0x14167165a: mov rcx, rbx
    rcx = v5404;

    // 0x14167165d: or rcx, rax
    rcx = t60;

    // 0x141671662: or rcx, r11
    rcx = t61;

    // 0x141671665: sete dil
    rdi = t62;

    // 0x141671669: mov rbx, rdi
    rbx = v5562;

    // 0x141671676: mov r11, r14
    r11 = v5208;

    // 0x141671679: xor r11, rdi
    r11 = t63;

    // 0x14167167c: imul r11, rdi
    r11 = t64;

    // 0x141671680: mov rcx, r11
    rcx = v5577;

    // 0x141671683: shr rcx, 0x3c
    rcx = t65;

    // 0x141671687: mov r14, r11
    r14 = v5577;

    // 0x14167168a: shr r14, 0x20
    r14 = t66;

    // 0x14167168e: shr r14, cl
    r14 = t67;

    // 0x141671691: and ebx, r12d
    rbx = t68;

    // 0x141671698: xor r14, r11
    r14 = t69;

    // 0x14167169b: imul r14, rdi
    r14 = t70;

    // 0x14167169f: xor r14, rdx
    r14 = t71;

    // 0x1416716ac: mov rax, r14
    rax = v5636;

    // 0x1416716af: sub rax, r10
    rax = t72;

    // 0x1416716bc: add rdi, rax
    rdi = t73;

    // 0x1416716bf: imul rdi, rbx
    rdi = t74;

    // 0x1416716c3: add rdi, r10
    rdi = t75;

    // 0x1416716d0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3358;

    // 0x1416716d7: mov rdx, r14
    rdx = v5696;

    // 0x1416716da: xor rdx, rax
    rdx = t76;

    // 0x1416716dd: imul rdx, rax
    rdx = t77;

    // 0x1416716e1: mov rcx, rdx
    rcx = v5707;

    // 0x1416716e4: shr rcx, 0x3c
    rcx = t78;

    // 0x1416716e8: mov r10, rdx
    r10 = v5707;

    // 0x1416716eb: shr r10, 0x20
    r10 = t79;

    // 0x1416716ef: shr r10, cl
    r10 = t80;

    // 0x1416716f2: xor r10, rdx
    r10 = t81;

    // 0x1416716ff: mov rbx, r14
    rbx = v5696;

    // 0x141671702: xor rbx, r11
    rbx = t82;

    // 0x141671705: imul rbx, r11
    rbx = t83;

    // 0x141671709: mov rcx, rbx
    rcx = v5754;

    // 0x14167170c: shr rcx, 0x3c
    rcx = t84;

    // 0x141671710: mov rdx, rbx
    rdx = v5754;

    // 0x141671713: shr rdx, 0x20
    rdx = t85;

    // 0x141671717: shr rdx, cl
    rdx = t86;

    // 0x14167171a: imul r10, rax
    r10 = t87;

    // 0x14167171e: xor rdx, rbx
    rdx = t88;

    // 0x141671721: imul rdx, r11
    rdx = t89;

    // 0x141671734: mov r15, qword ptr [rbp - 0x18]
    r15 = v3499;

    // 0x141671745: sub rax, rdi
    rax = t90;

    // 0x14167174f: imul rax, rcx
    rax = v5835;

    // 0x141671753: xor r10, rdx
    r10 = t91;

    // 0x141671766: sete r11b
    r11 = t92;

    // 0x141671774: mov rsi, r14
    rsi = v5696;

    // 0x141671777: mov rbx, r14
    rbx = v5696;

    // 0x14167177a: xor rbx, r10
    rbx = t93;

    // 0x14167177d: imul rbx, r10
    rbx = t94;

    // 0x141671781: mov rcx, rbx
    rcx = v5899;

    // 0x141671784: shr rcx, 0x3c
    rcx = t95;

    // 0x141671788: mov r14, rbx
    r14 = v5899;

    // 0x14167178b: shr r14, 0x20
    r14 = t96;

    // 0x14167178f: shr r14, cl
    r14 = t97;

    // 0x141671792: and r11d, r15d
    r11 = t98;

    // 0x141671795: xor r14, rbx
    r14 = t99;

    // 0x141671798: imul r14, r10
    r14 = t100;

    // 0x14167179c: xor r14, rdx
    r14 = t101;

    // 0x1416717ae: sete bl
    rbx = t102;

    // 0x1416717bb: mov r14, rsi
    r14 = v5888;

    // 0x1416717be: xor r14, r10
    r14 = t103;

    // 0x1416717c1: imul r14, r10
    r14 = t104;

    // 0x1416717c5: mov rcx, r14
    rcx = v5984;

    // 0x1416717c8: shr rcx, 0x3c
    rcx = t105;

    // 0x1416717cc: mov r15, r14
    r15 = v5984;

    // 0x1416717cf: shr r15, 0x20
    r15 = t106;

    // 0x1416717d3: shr r15, cl
    r15 = t107;

    // 0x1416717d6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4018;

    // 0x1416717da: mov r12, qword ptr [rbp - 0x38]
    r12 = v4370;

    // 0x1416717e2: xor r15, r14
    r15 = t108;

    // 0x1416717e5: imul r15, r10
    r15 = t109;

    // 0x1416717e9: xor r15, rdx
    r15 = t110;

    // 0x1416717fe: sete cl
    rcx = t111;

    // 0x141671801: and ecx, ebx
    rcx = t112;

    // 0x141671803: and ecx, r11d
    rcx = t113;

    // 0x141671806: mov r15, rcx
    r15 = v6069;

    // 0x141671817: mov r11, rsi
    r11 = v5888;

    // 0x14167181a: xor r11, r9
    r11 = t114;

    // 0x14167181d: imul r11, r9
    r11 = t115;

    // 0x141671821: mov rcx, r11
    rcx = v6100;

    // 0x141671824: shr rcx, 0x3c
    rcx = t116;

    // 0x141671828: mov r10, r11
    r10 = v6100;

    // 0x14167182b: shr r10, 0x20
    r10 = t117;

    // 0x14167182f: shr r10, cl
    r10 = t118;

    // 0x141671832: xor r10, r11
    r10 = t119;

    // 0x141671835: imul r10, r9
    r10 = t120;

    // 0x141671839: xor r10, rdx
    r10 = t121;

    // 0x14167183c: sub r10, rdi
    r10 = t122;

    // 0x14167183f: sub r10, rax
    r10 = t123;

    // 0x14167184c: mov rbx, r13
    rbx = v4906;

    // 0x14167184f: xor rbx, r11
    rbx = v6163;

    // 0x141671856: mov rcx, rbx
    rcx = v6174;

    // 0x14167185d: mov r9, rbx
    r9 = v6174;

    // 0x141671871: add rdx, r10
    rdx = t124;

    // 0x141671885: mov rbx, r13
    rbx = v4906;

    // 0x141671888: xor rbx, r11
    rbx = v6224;

    // 0x14167188f: mov rcx, rbx
    rcx = v6235;

    // 0x141671896: mov r10, rbx
    r10 = v6235;

    // 0x1416718b4: mov rbx, r13
    rbx = v4906;

    // 0x1416718b7: xor rbx, r11
    rbx = v6282;

    // 0x1416718be: mov rcx, rbx
    rcx = v6293;

    // 0x1416718c5: mov r14, rbx
    r14 = v6293;

    // 0x1416718f3: imul rdx, r15
    rdx = t125;

    // 0x1416718f7: lea r11, [rax + rdx]
    r11 = t126;

    // 0x1416718fb: add r11, rdi
    r11 = t127;

    // 0x1416718fe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4102;

    // 0x141671904: mov r14, qword ptr [rbp - 0x48]
    r14 = v3616;

    // 0x141671915: sub r12, r11
    r12 = t128;

    // 0x141671918: add r11, qword ptr [rbp - 0xa8]
    r11 = t129;

    // 0x141671926: imul r12, rsi
    r12 = v6387;

    // 0x14167192a: add r11, r12
    r11 = t130;

    // 0x141671940: mov r14, r13
    r14 = v4906;

    // 0x141671943: xor r14, r10
    r14 = v6444;

    // 0x14167194a: mov rcx, r14
    rcx = v6455;

    // 0x141671951: mov r15, r14
    r15 = v6455;

    // 0x14167197c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4647;

    // 0x141671995: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4707;

    // 0x1416719c9: xor r13, r8
    r13 = v6563;

    // 0x1416719d0: mov rcx, r13
    rcx = v6572;

    // 0x1416719d7: mov rbx, r13
    rbx = v6572;

    // 0x1416719ef: mov rcx, rbx
    rcx = v6612;

    // 0x1416719f2: sub rcx, rdi
    rcx = t131;

    // 0x1416719f5: sub rcx, rax
    rcx = t132;

    // 0x1416719f8: sub rcx, rdx
    rcx = t133;

    // 0x1416719fb: sub rcx, r12
    rcx = t134;

    // 0x141671a08: add rax, rcx
    rax = t135;

    // 0x141671a0f: add rax, r11
    rax = v6420;

    // 0x141671a16: mov rax, qword ptr [rbp - 0x108]
    rax = v3267;

    // 0x141671a1d: sub rax, qword ptr [rbp - 0x20]
    rax = t136;

    // 0x141671a21: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3503;

    // 0x141671a28: sub rax, rdx
    rax = t137;

    // 0x141671a2b: mov rcx, rax
    rcx = v6709;

    // 0x141671a38: add rax, rcx
    rax = t138;

    // 0x141671a45: mov r13, qword ptr [rbp - 0x80]
    r13 = v4102;

    // 0x141671a5b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6069;

    // 0x141671a5f: or rdx, rbx
    rdx = v6766;

    // 0x141671a62: mov r12, rdx
    r12 = v6768;

    // 0x141671a65: mov rdi, rdx
    rdi = v6768;

    // 0x141671a6c: imul r12, rax
    r12 = t139;

    // 0x141671a70: sub rcx, r12
    rcx = t140;

    // 0x141671a7d: add rdx, rcx
    rdx = t141;

    // 0x141671a80: sub rax, r12
    rax = t142;

    // 0x141671a83: add r12, qword ptr [rbp - 0x100]
    r12 = t143;

    // 0x141671a8a: mov r14, qword ptr [rbp - 0x38]
    r14 = v6403;

    // 0x141671a8e: imul rdx, r14
    rdx = v6804;

    // 0x141671a92: sub rax, rdx
    rax = t144;

    // 0x141671a95: add r12, rdx
    r12 = t145;

    // 0x141671a9c: add r12, rax
    r12 = v6842;

    // 0x141671aac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3280;

    // 0x141671ab0: sub rdx, rcx
    rdx = t146;

    // 0x141671abd: add rax, rdx
    rax = t147;

    // 0x141671ac0: mov rdx, rdi
    rdx = v6777;

    // 0x141671ac3: imul rdx, rax
    rdx = t148;

    // 0x141671ad7: sub rdi, rdx
    rdi = t149;

    // 0x141671ae4: add r8, rdi
    r8 = t150;

    // 0x141671ae7: sub rax, rdx
    rax = t151;

    // 0x141671aea: add rdx, rcx
    rdx = t152;

    // 0x141671aed: imul r8, r14
    r8 = v6924;

    // 0x141671af1: sub rax, r8
    rax = t153;

    // 0x141671af4: add rdx, r8
    rdx = t154;

    // 0x141671b01: add rcx, rdx
    rcx = t155;

    // 0x141671b08: add rcx, rax
    rcx = v6970;

    // 0x141671b19: mov r9, qword ptr [rbp - 0x78]
    r9 = v3306;

    // 0x141671b1d: and rcx, r9
    rcx = t156;

    // 0x141671b20: add rcx, rcx
    rcx = t157;

    // 0x141671b2d: lea rax, [r9 + rdx]
    rax = t158;

    // 0x141671b31: mov rdi, rax
    rdi = v7022;

    // 0x141671b34: sub rax, rcx
    rax = t159;

    // 0x141671b37: sub rsi, r9
    rsi = t160;

    // 0x141671b3a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5522;

    // 0x141671b3e: or rcx, qword ptr [rbp - 0x30]
    rcx = t161;

    // 0x141671b46: imul rsi, rcx
    rsi = t162;

    // 0x141671b54: and rdi, rcx
    rdi = t163;

    // 0x141671b57: mov r11, r9
    r11 = v7003;

    // 0x141671b5a: shr r11, 0x23
    r11 = t164;

    // 0x141671b5e: mov r8, r9
    r8 = v7003;

    // 0x141671b61: shr r8, 0x22
    r8 = t165;

    // 0x141671b65: and r8d, 0x1d337a73
    r8 = t166;

    // 0x141671b6f: adc r11d, 0
    r11 = t167;

    // 0x141671b73: and rax, rcx
    rax = t168;

    // 0x141671b79: sbb r11d, r8d
    r11 = t169;

    // 0x141671b7c: add r11d, 0xe99bd39
    r11 = t170;

    // 0x141671b83: shl r11, 0x23
    r11 = t171;

    // 0x141671b87: or r11, rax
    r11 = t172;

    // 0x141671b8a: mov r10, r11
    r10 = v7158;

    // 0x141671b8d: sub r10, r9
    r10 = t173;

    // 0x141671b90: sub r10, rsi
    r10 = t174;

    // 0x141671b93: imul r10, qword ptr [rbp - 0x40]
    r10 = v7175;

    // 0x141671b98: add r10, rsi
    r10 = t175;

    // 0x141671b9b: add r9, r10
    r9 = t176;

    // 0x141671b9e: mov rax, r15
    rax = v6556;

    // 0x141671ba1: or rax, r14
    rax = v6828;

    // 0x141671ba8: or rax, rbx
    rax = t177;

    // 0x141671bab: neg r10
    r10 = t178;

    // 0x141671bae: imul r10, rax
    r10 = t179;

    // 0x141671bb2: add r10, r9
    r10 = t180;

    // 0x141671bc2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3332;

    // 0x141671bc9: sub rdx, rcx
    rdx = t181;

    // 0x141671bd6: add rax, rdx
    rax = t182;

    // 0x141671bd9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6768;

    // 0x141671bdd: imul rdx, rax
    rdx = t183;

    // 0x141671bee: mov r8, r13
    r8 = v6731;

    // 0x141671bf4: sub rsi, rdx
    rsi = t184;

    // 0x141671c01: add rdi, rsi
    rdi = t185;

    // 0x141671c04: sub rax, rdx
    rax = t186;

    // 0x141671c07: add rdx, rcx
    rdx = t187;

    // 0x141671c0a: imul rdi, r14
    rdi = v7314;

    // 0x141671c0e: mov r13, r14
    r13 = v6828;

    // 0x141671c11: sub rax, rdi
    rax = t188;

    // 0x141671c14: add rdx, rdi
    rdx = t189;

    // 0x141671c21: add r14, rdx
    r14 = t190;

    // 0x141671c28: mov rbx, r15
    rbx = v6556;

    // 0x141671c2f: add r14, rax
    r14 = v7362;

    // 0x141671c39: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3765;

    // 0x141671c7e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x141671c93: mov rax, rdx
    rax = v7457;

    // 0x141671ca1: mov rdi, rdx
    rdi = v7457;

    // 0x141671cb2: add rsi, rax
    rsi = v7432;

    // 0x141671cb5: imul rsi, qword ptr [rbp - 0x58]
    rsi = v7490;

    // 0x141671cba: add r9, rsi
    r9 = v7498;

    // 0x141671cc0: mov rdi, rcx
    rdi = v7510;

    // 0x141671cc3: imul rdi, qword ptr [rbp - 0x28]
    rdi = t191;

    // 0x141671cc8: add rsi, rdi
    rsi = t192;

    // 0x141671ccb: sub rax, rsi
    rax = t193;

    // 0x141671cce: sub rdx, rsi
    rdx = t193;

    // 0x141671cd1: add r8, rax
    r8 = t194;

    // 0x141671cd4: add rax, qword ptr [rbp - 0xf0]
    rax = t195;

    // 0x141671cdb: mov r15, qword ptr [rbp - 0x40]
    r15 = v5843;

    // 0x141671cdf: imul r8, r15
    r8 = v7548;

    // 0x141671ce3: add rdi, r8
    rdi = t196;

    // 0x141671ce6: sub rdx, r8
    rdx = t197;

    // 0x141671ce9: sub rax, r8
    rax = t198;

    // 0x141671cec: add r9, rdi
    r9 = t199;

    // 0x141671cef: sub rcx, rdi
    rcx = t200;

    // 0x141671cf2: mov r8, qword ptr [rbp - 0x10]
    r8 = v6069;

    // 0x141671cf6: imul rdx, r8
    rdx = t201;

    // 0x141671cfa: add r9, rdx
    r9 = t202;

    // 0x141671cfd: sub rax, rdx
    rax = t203;

    // 0x141671d00: sub rcx, rdx
    rcx = t204;

    // 0x141671d03: imul rax, r13
    rax = v7624;

    // 0x141671d07: add r9, rax
    r9 = t205;

    // 0x141671d0a: sub rcx, rax
    rcx = t206;

    // 0x141671d11: add rcx, r9
    rcx = v7644;

    // 0x141671d14: mov rax, qword ptr [rbp - 0xc0]
    rax = v5477;

    // 0x141671d1b: or rax, qword ptr [rbp - 0xc8]
    rax = t207;

    // 0x141671d22: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3345;

    // 0x141671d29: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v6516;

    // 0x141671d30: sub rdi, rbx
    rdi = t208;

    // 0x141671d33: mov sil, byte ptr [rbp - 1]
    rsi = t209;

    // 0x141671d37: mov r9b, byte ptr [rbp - 0x50]
    r9 = t210;

    // 0x141671d3b: or r9b, sil
    r9 = t210;

    // 0x141671d3e: or rax, qword ptr [rbp - 0xd0]
    rax = t211;

    // 0x141671d4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4814;

    // 0x141671d5a: mov rax, qword ptr [rbp - 0x118]
    rax = v2673;

    // 0x141671d61: mov r13, qword ptr [rbp - 0x18]
    r13 = v6678;

    // 0x141671d6c: mov r12, qword ptr [rbp - 0x70]
    r12 = v6982;

    // 0x141671d89: mov r12, rax
    r12 = v7717;

    // 0x141671d8c: setne al
    rax = t212;

    // 0x141671d8f: or al, sil
    rax = t212;

    // 0x141671d92: and al, r9b
    rax = t213;

    // 0x141671d95: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7205;

    // 0x141671d9c: movzx eax, al
    rax = t214;

    // 0x141671d9f: or rax, r8
    rax = t215;

    // 0x141671da2: mov r9, r8
    r9 = v7610;

    // 0x141671da5: or rax, rcx
    rax = t216;

    // 0x141671da8: mov rcx, rdi
    rcx = v7685;

    // 0x141671dab: imul rcx, rax
    rcx = t217;

    // 0x141671daf: add rcx, rbx
    rcx = t218;

    // 0x141671dba: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3358;

    // 0x141671dc1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6533;

    // 0x141671dc5: sub rcx, rsi
    rcx = t219;

    // 0x141671dc8: imul rcx, rax
    rcx = t220;

    // 0x141671dcc: add rcx, rsi
    rcx = t221;

    // 0x141671dd7: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3371;

    // 0x141671dde: sub rsi, r11
    rsi = t222;

    // 0x141671de1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6768;

    // 0x141671de5: imul rdi, rsi
    rdi = t223;

    // 0x141671de9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3293;

    // 0x141671df0: sub rcx, r11
    rcx = t224;

    // 0x141671df3: lea rax, [rdi + r11]
    rax = t225;

    // 0x141671df7: sub rcx, rdi
    rcx = t226;

    // 0x141671dfa: sub rsi, rdi
    rsi = t227;

    // 0x141671dfd: mov r14, qword ptr [rbp - 0x38]
    r14 = v6403;

    // 0x141671e01: imul rcx, r14
    rcx = v7924;

    // 0x141671e05: add rax, rcx
    rax = t228;

    // 0x141671e08: sub rsi, rcx
    rsi = t229;

    // 0x141671e0b: mov r11, qword ptr [rbp - 0x60]
    r11 = v6556;

    // 0x141671e13: add rsi, rax
    rsi = v7946;

    // 0x141671e2f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5186;

    // 0x141671e33: imul rax, rdi
    rax = v7989;

    // 0x141671e37: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3254;

    // 0x141671e51: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7044;

    // 0x141671e55: imul rcx, rbx
    rcx = t230;

    // 0x141671e59: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6612;

    // 0x141671e60: sub rdx, rcx
    rdx = t231;

    // 0x141671e63: mov r8, rdx
    r8 = v8047;

    // 0x141671e70: add rdx, r8
    rdx = t232;

    // 0x141671e76: add rax, rcx
    rax = t233;

    // 0x141671e83: add rcx, rax
    rcx = t234;

    // 0x141671e8a: add rcx, rdx
    rcx = v8085;

    // 0x141671ec2: add rax, qword ptr [rbp - 0xd8]
    rax = t235;

    // 0x141671ec9: imul rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x141671ece: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3319;

    // 0x141671ed5: mov rcx, rsi
    rcx = v8003;

    // 0x141671edb: add rcx, rax
    rcx = t237;

    // 0x141671ede: mov rax, rcx
    rax = v8172;

    // 0x141671eeb: add rax, rcx
    rax = t238;

    // 0x141671eee: add rax, 0x22950
    rax = t239;

    // 0x141671f06: imul rax, rdi
    rax = v8211;

    // 0x141671f14: imul rsi, rdi
    rsi = v8217;

    // 0x141671f25: imul rdx, rbx
    rdx = t240;

    // 0x141671f29: or r9, r15
    r9 = t241;

    // 0x141671f2c: sub rsi, rdx
    rsi = t242;

    // 0x141671f39: add rdi, rsi
    rdi = t243;

    // 0x141671f3c: imul rdi, r9
    rdi = t244;

    // 0x141671f40: sub rsi, rdi
    rsi = t245;

    // 0x141671f4d: add r8, rsi
    r8 = t246;

    // 0x141671f50: imul r8, r14
    r8 = v8276;

    // 0x141671f54: sub rsi, r8
    rsi = t247;

    // 0x141671f61: add r9, rsi
    r9 = t248;

    // 0x141671f6b: add rax, rdx
    rax = t249;

    // 0x141671f6e: add rax, rdi
    rax = t250;

    // 0x141671f71: add rax, r8
    rax = t251;

    // 0x141671f74: add rax, r9
    rax = v8334;

    // 0x141671f77: add rax, rcx
    rax = t252;

    // 0x141671f7a: add rax, qword ptr [rbp - 0x18]
    rax = t253;

    // 0x141671f85: pop rbp
    rbp = v2057;

    // 0x1403e38e5: mov rsp, r12
    rsp = v7789;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6854;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7743;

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
    rsi = v7242;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7387;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7664;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7842;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7968;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e38f5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x140475b4e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142274f54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142274f65: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141670d45: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141670d58: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x141670d64: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141670d8a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x141670e1b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x141670e3e: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2981;

    // 0x141670e93: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141670eb1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdb19240da8437d7f;

    // 0x141670eb4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141670ec4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdb19240da8437d80;

    // 0x141670ee8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3213;

    // 0x141670ef0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x5d;
    *(uint8_t*)0x7fff001fed8e = 0x1e;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0x6e;
    *(uint64_t*)0x7fff001fed88 = v3254;

    // 0x141670efc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t338;
    *(uint8_t*)0x7fff001fed2e = t339;
    *(uint8_t*)0x7fff001fed2d = t340;
    *(uint8_t*)0x7fff001fed2c = t341;
    *(uint8_t*)0x7fff001fed2b = t342;
    *(uint8_t*)0x7fff001fed2a = t343;
    *(uint8_t*)0x7fff001fed29 = t344;
    *(uint64_t*)0x7fff001fed28 = v3267;

    // 0x141670f08: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t345;
    *(uint8_t*)0x7fff001fedc6 = t346;
    *(uint8_t*)0x7fff001fedc5 = t347;
    *(uint8_t*)0x7fff001fedc4 = t348;
    *(uint8_t*)0x7fff001fedc3 = t349;
    *(uint8_t*)0x7fff001fedc2 = t350;
    *(uint8_t*)0x7fff001fedc1 = t351;
    *(uint64_t*)0x7fff001fedc0 = v3280;

    // 0x141670f11: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t352;
    *(uint8_t*)0x7fff001fed9e = t353;
    *(uint8_t*)0x7fff001fed9d = t354;
    *(uint8_t*)0x7fff001fed9c = t355;
    *(uint8_t*)0x7fff001fed9b = t356;
    *(uint8_t*)0x7fff001fed9a = t357;
    *(uint8_t*)0x7fff001fed99 = t358;
    *(uint64_t*)0x7fff001fed98 = v3293;

    // 0x141670f20: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t359;
    *(uint8_t*)0x7fff001fedbe = t360;
    *(uint8_t*)0x7fff001fedbd = t361;
    *(uint8_t*)0x7fff001fedbc = t362;
    *(uint8_t*)0x7fff001fedbb = t363;
    *(uint8_t*)0x7fff001fedba = t364;
    *(uint8_t*)0x7fff001fedb9 = t365;
    *(uint64_t*)0x7fff001fedb8 = v3306;

    // 0x141670f2c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3319;

    // 0x141670f3b: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t366;
    *(uint8_t*)0x7fff001fed16 = t367;
    *(uint8_t*)0x7fff001fed15 = t368;
    *(uint8_t*)0x7fff001fed14 = t369;
    *(uint8_t*)0x7fff001fed13 = t370;
    *(uint8_t*)0x7fff001fed12 = t371;
    *(uint8_t*)0x7fff001fed11 = t372;
    *(uint64_t*)0x7fff001fed10 = v3332;

    // 0x141670f4a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t373;
    *(uint8_t*)0x7fff001fed0e = t374;
    *(uint8_t*)0x7fff001fed0d = t375;
    *(uint8_t*)0x7fff001fed0c = t376;
    *(uint8_t*)0x7fff001fed0b = t377;
    *(uint8_t*)0x7fff001fed0a = t378;
    *(uint8_t*)0x7fff001fed09 = t379;
    *(uint64_t*)0x7fff001fed08 = v3345;

    // 0x141670f59: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t380;
    *(uint8_t*)0x7fff001feda6 = t381;
    *(uint8_t*)0x7fff001feda5 = t382;
    *(uint8_t*)0x7fff001feda4 = t383;
    *(uint8_t*)0x7fff001feda3 = t384;
    *(uint8_t*)0x7fff001feda2 = t385;
    *(uint8_t*)0x7fff001feda1 = t386;
    *(uint64_t*)0x7fff001feda0 = v3358;

    // 0x141670f68: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t387;
    *(uint8_t*)0x7fff001fed06 = t388;
    *(uint8_t*)0x7fff001fed05 = t389;
    *(uint8_t*)0x7fff001fed04 = t390;
    *(uint8_t*)0x7fff001fed03 = t391;
    *(uint8_t*)0x7fff001fed02 = t392;
    *(uint8_t*)0x7fff001fed01 = t393;
    *(uint64_t*)0x7fff001fed00 = v3371;

    // 0x141670f79: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v3388;

    // 0x141670fc2: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x907e28a9a66d0899;

    // 0x141670fc5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141670fd5: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x907e28a9a66d089a;

    // 0x141670fe9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x8d;
    *(uint8_t*)0x7fff001fed3e = 0xfc;
    *(uint8_t*)0x7fff001fed3d = 0x4f;
    *(uint8_t*)0x7fff001fed3c = 0x6c;
    *(uint8_t*)0x7fff001fed3b = 0x99;
    *(uint8_t*)0x7fff001fed3a = 0x4;
    *(uint8_t*)0x7fff001fed39 = 0x4f;
    *(uint64_t*)0x7fff001fed38 = v3503;

    // 0x141671004: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x9d;
    *(uint8_t*)0x7fff001fed36 = 0xc1;
    *(uint8_t*)0x7fff001fed35 = 0xe5;
    *(uint8_t*)0x7fff001fed34 = 0x82;
    *(uint8_t*)0x7fff001fed33 = 0xf4;
    *(uint8_t*)0x7fff001fed32 = 0x2d;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint64_t*)0x7fff001fed30 = v3533;

    // 0x141671018: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3499;

    // 0x14167102b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x4e731d829dd2bc68;

    // 0x141671056: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3616;

    // 0x14167105a: mov dword ptr [r14 + rsi], ecx
    *(uint8_t*)0x7fff001fed83 = 0xed;
    *(uint8_t*)0x7fff001fed82 = 0x6d;
    *(uint8_t*)0x7fff001fed81 = 0xb1;
    *(uint8_t*)0x7fff001fed80 = 0xe7;
    *(uint32_t*)0x7fff001fed80 = 0xed6db1e7;

    // 0x141671082: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3169;

    // 0x1416710ee: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3825;

    // 0x141671185: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v4018;

    // 0x1416711a6: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xed;
    *(uint8_t*)0x7fff001fed22 = 0x6d;
    *(uint8_t*)0x7fff001fed21 = 0xb1;
    *(uint64_t*)0x7fff001fed20 = v3765;

    // 0x14167121f: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1416712a3: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t408;
    *(uint8_t*)0x7fff001fedfe = t409;
    *(uint8_t*)0x7fff001fedfd = t410;
    *(uint8_t*)0x7fff001fedfc = t411;
    *(uint8_t*)0x7fff001fedfb = t412;
    *(uint8_t*)0x7fff001fedfa = t413;
    *(uint8_t*)0x7fff001fedf9 = t414;
    *(uint64_t*)0x7fff001fedf8 = v4370;

    // 0x1416712bd: cmp r10, rsi
    *(bytes<0>*)<sym> = v4222;

    // 0x1416712c3: cmp r11, rsi
    *(bytes<0>*)<sym> = v4253;

    // 0x1416712d3: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416712f8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167130f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x32;
    *(uint8_t*)0x7fff001fed46 = 0x9;
    *(uint8_t*)0x7fff001fed45 = 0x87;
    *(uint8_t*)0x7fff001fed44 = 0x23;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0xe3;
    *(uint8_t*)0x7fff001fed41 = 0x13;
    *(uint64_t*)0x7fff001fed40 = v4545;

    // 0x141671361: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4647;

    // 0x14167138f: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4707;

    // 0x1416713e4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xf6;
    *(uint8_t*)0x7fff001fed4e = 0x67;
    *(uint8_t*)0x7fff001fed4d = 0xd4;
    *(uint8_t*)0x7fff001fed4c = 0xbd;
    *(uint8_t*)0x7fff001fed4b = 0x52;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v4814;

    // 0x14167141f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x48;
    *(uint8_t*)0x7fff001fed56 = 0xf3;
    *(uint8_t*)0x7fff001fed55 = 0x84;
    *(uint8_t*)0x7fff001fed54 = 0x87;
    *(uint8_t*)0x7fff001fed53 = 0x30;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0x23;
    *(uint64_t*)0x7fff001fed50 = v4884;

    // 0x14167152e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5186;

    // 0x1416715c6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t415;
    *(uint8_t*)0x7fff001fed66 = t416;
    *(uint8_t*)0x7fff001fed65 = t417;
    *(uint8_t*)0x7fff001fed64 = t418;
    *(uint8_t*)0x7fff001fed63 = t419;
    *(uint8_t*)0x7fff001fed62 = t420;
    *(uint8_t*)0x7fff001fed61 = t421;
    *(uint64_t*)0x7fff001fed60 = v5359;

    // 0x1416715e7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t422;
    *(uint8_t*)0x7fff001fed6e = t423;
    *(uint8_t*)0x7fff001fed6d = t424;
    *(uint8_t*)0x7fff001fed6c = t425;
    *(uint8_t*)0x7fff001fed6b = t426;
    *(uint8_t*)0x7fff001fed6a = t427;
    *(uint8_t*)0x7fff001fed69 = t428;
    *(uint64_t*)0x7fff001fed68 = v5397;

    // 0x14167162d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v5477;

    // 0x141671652: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5522;

    // 0x141671691: and ebx, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x141671694: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v5607;

    // 0x1416716a2: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t444;
    *(uint8_t*)0x7fff001fed5e = t445;
    *(uint8_t*)0x7fff001fed5d = t446;
    *(uint8_t*)0x7fff001fed5c = t447;
    *(uint8_t*)0x7fff001fed5b = t448;
    *(uint8_t*)0x7fff001fed5a = t449;
    *(uint8_t*)0x7fff001fed59 = t450;
    *(uint64_t*)0x7fff001fed58 = v5636;

    // 0x141671725: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xf8;
    *(uint8_t*)0x7fff001fedb6 = 0x54;
    *(uint8_t*)0x7fff001fedb5 = 0xf1;
    *(uint8_t*)0x7fff001fedb4 = 0xf0;
    *(uint8_t*)0x7fff001fedb3 = 0x1b;
    *(uint8_t*)0x7fff001fedb2 = 0xa2;
    *(uint8_t*)0x7fff001fedb1 = 0x4e;
    *(uint64_t*)0x7fff001fedb0 = v4102;

    // 0x14167174b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5843;

    // 0x141671763: cmp r10, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x141671792: and r11d, r15d
    *(bytes<0>*)<sym> = t452;

    // 0x1416717ab: cmp r14, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x1416717de: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x32;
    *(uint8_t*)0x7fff001ff00e = 0x9;
    *(uint8_t*)0x7fff001ff00d = 0x87;
    *(uint8_t*)0x7fff001ff00c = 0x23;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0xe3;
    *(uint8_t*)0x7fff001ff009 = 0x13;
    *(uint64_t*)0x7fff001ff008 = v4575;

    // 0x1416717f6: cmp r15, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x141671801: and ecx, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x141671803: and ecx, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x141671809: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v6069;

    // 0x141671922: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6403;

    // 0x14167196f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x38cc02ac9f523e6d;

    // 0x141671984: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0xb1;
    *(uint64_t*)0x7fff001fed78 = v6516;

    // 0x14167199d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0xed;
    *(uint8_t*)0x7fff001fedea = 0x6d;
    *(uint8_t*)0x7fff001fede9 = 0xb1;
    *(uint64_t*)0x7fff001fede8 = v6533;

    // 0x1416719eb: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xe5;
    *(uint8_t*)0x7fff001fedce = 0xeb;
    *(uint8_t*)0x7fff001fedcd = 0xaa;
    *(uint8_t*)0x7fff001fedcc = 0x61;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0x42;
    *(uint8_t*)0x7fff001fedc9 = 0x5c;
    *(uint64_t*)0x7fff001fedc8 = v6612;

    // 0x141671a12: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t464;
    *(uint8_t*)0x7fff001fee1e = t465;
    *(uint8_t*)0x7fff001fee1d = t466;
    *(uint8_t*)0x7fff001fee1c = t467;
    *(uint8_t*)0x7fff001fee1b = t468;
    *(uint8_t*)0x7fff001fee1a = t469;
    *(uint8_t*)0x7fff001fee19 = t470;
    *(uint64_t*)0x7fff001fee18 = v6678;

    // 0x141671a68: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t471;
    *(uint8_t*)0x7fff001fee16 = t472;
    *(uint8_t*)0x7fff001fee15 = t473;
    *(uint8_t*)0x7fff001fee14 = t474;
    *(uint8_t*)0x7fff001fee13 = t461;
    *(uint8_t*)0x7fff001fee12 = t462;
    *(uint8_t*)0x7fff001fee11 = t463;
    *(uint64_t*)0x7fff001fee10 = v6768;

    // 0x141671b0b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v6982;

    // 0x141671b42: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = v7044;

    // 0x141671b65: and r8d, 0x1d337a73
    *(bytes<0>*)<sym> = t489;

    // 0x141671b6c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t490;

    // 0x141671b6f: adc r11d, 0
    *(bytes<0>*)<sym> = t491;

    // 0x141671b76: cmp rdi, rax
    *(bytes<0>*)<sym> = t492;

    // 0x141671b79: sbb r11d, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x141671b7c: add r11d, 0xe99bd39
    *(bytes<0>*)<sym> = t494;

    // 0x141671ba4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7205;

    // 0x141671c2b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6556;

    // 0x141671d65: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v7719;

    // 0x141671d68: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6854;

    // 0x141671d70: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t509;
    *(uint8_t*)0x7fff001fee76 = t510;
    *(uint8_t*)0x7fff001fee75 = t511;
    *(uint8_t*)0x7fff001fee74 = t512;
    *(uint8_t*)0x7fff001fee73 = t513;
    *(uint8_t*)0x7fff001fee72 = t514;
    *(uint8_t*)0x7fff001fee71 = t515;
    *(uint64_t*)0x7fff001fee70 = v7743;

    // 0x141671d74: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v7242;

    // 0x141671d7b: mov qword ptr [rax + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v7387;

    // 0x141671d82: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v7664;

    // 0x141671d9c: movzx eax, al
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x141671db2: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t539;
    *(uint8_t*)0x7fff001fef96 = t540;
    *(uint8_t*)0x7fff001fef95 = t541;
    *(uint8_t*)0x7fff001fef94 = t542;
    *(uint8_t*)0x7fff001fef93 = t543;
    *(uint8_t*)0x7fff001fef92 = t544;
    *(uint8_t*)0x7fff001fef91 = t545;
    *(uint64_t*)0x7fff001fef90 = v7842;

    // 0x141671dcf: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t546;
    *(uint8_t*)0x7fff001fef9e = t547;
    *(uint8_t*)0x7fff001fef9d = t548;
    *(uint8_t*)0x7fff001fef9c = t549;
    *(uint8_t*)0x7fff001fef9b = t550;
    *(uint8_t*)0x7fff001fef9a = t551;
    *(uint8_t*)0x7fff001fef99 = t552;
    *(uint64_t*)0x7fff001fef98 = v7877;

    // 0x141671e16: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7968;

    // 0x141671e8d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v8097;

    // 0x141671eb0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x76;
    *(uint8_t*)0x7fff001fefe6 = 0xd7;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0xac;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0xab;
    *(uint8_t*)0x7fff001fefe1 = 0x95;
    *(uint64_t*)0x7fff001fefe0 = v8127;

    // 0x141671ef4: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t567;
    *(uint8_t*)0x7fff001fefee = t568;
    *(uint8_t*)0x7fff001fefed = t569;
    *(uint8_t*)0x7fff001fefec = t570;
    *(uint8_t*)0x7fff001fefeb = t571;
    *(uint8_t*)0x7fff001fefea = t572;
    *(uint8_t*)0x7fff001fefe9 = t573;
    *(uint64_t*)0x7fff001fefe8 = v8192;

    // 0x1403e38e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x1403e38ed;

    // 0x1403e38f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1403e38f9;

    // 0x32098723a2e3134f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t574;
    *(uint8_t*)0x32098723a2e3134f = t574;

    // 0x32098723a2e31351: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t575;
    *(uint8_t*)0x32098723a2e3134f = t575;

    // 0x32098723a2e31353: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t576;
    *(uint8_t*)0x32098723a2e3134f = t576;

    // 0x32098723a2e31355: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t577;
    *(uint8_t*)0x32098723a2e3134f = t577;

    // 0x32098723a2e31357: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t578;
    *(uint8_t*)0x32098723a2e3134f = t578;

    // 0x32098723a2e31359: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t579;
    *(uint8_t*)0x32098723a2e3134f = t579;

    // 0x32098723a2e3135b: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t580;
    *(uint8_t*)0x32098723a2e3134f = t580;

    // 0x32098723a2e3135d: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t581;
    *(uint8_t*)0x32098723a2e3134f = t581;

    // 0x32098723a2e3135f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t582;
    *(uint8_t*)0x32098723a2e3134f = t582;

    // 0x32098723a2e31361: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t583;
    *(uint8_t*)0x32098723a2e3134f = t583;

    // 0x32098723a2e31363: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t584;
    *(uint8_t*)0x32098723a2e3134f = t584;

    // 0x32098723a2e31365: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t585;
    *(uint8_t*)0x32098723a2e3134f = t585;

    // 0x32098723a2e31367: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t586;
    *(uint8_t*)0x32098723a2e3134f = t586;

    // 0x32098723a2e31369: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t587;
    *(uint8_t*)0x32098723a2e3134f = t587;

    // 0x32098723a2e3136b: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t588;
    *(uint8_t*)0x32098723a2e3134f = t588;

    // 0x32098723a2e3136d: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t589;
    *(uint8_t*)0x32098723a2e3134f = t589;

    // 0x32098723a2e3136f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t590;
    *(uint8_t*)0x32098723a2e3134f = t590;

    // 0x32098723a2e31371: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t591;
    *(uint8_t*)0x32098723a2e3134f = t591;

    // 0x32098723a2e31373: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t592;
    *(uint8_t*)0x32098723a2e3134f = t592;

    // 0x32098723a2e31375: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t593;
    *(uint8_t*)0x32098723a2e3134f = t593;

    // 0x32098723a2e31377: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t594;
    *(uint8_t*)0x32098723a2e3134f = t594;

    // 0x32098723a2e31379: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t595;
    *(uint8_t*)0x32098723a2e3134f = t595;

    // 0x32098723a2e3137b: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t596;
    *(uint8_t*)0x32098723a2e3134f = t596;

    // 0x32098723a2e3137d: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t597;
    *(uint8_t*)0x32098723a2e3134f = t597;

    // 0x32098723a2e3137f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t598;
    *(uint8_t*)0x32098723a2e3134f = t598;

    // 0x32098723a2e31381: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t599;
    *(uint8_t*)0x32098723a2e3134f = t599;

    // 0x32098723a2e31383: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t600;
    *(uint8_t*)0x32098723a2e3134f = t600;

    // 0x32098723a2e31385: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t601;
    *(uint8_t*)0x32098723a2e3134f = t601;

    // 0x32098723a2e31387: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t602;
    *(uint8_t*)0x32098723a2e3134f = t602;

    // 0x32098723a2e31389: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t603;
    *(uint8_t*)0x32098723a2e3134f = t603;

    // 0x32098723a2e3138b: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t604;
    *(uint8_t*)0x32098723a2e3134f = t604;

    // 0x32098723a2e3138d: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t605;
    *(uint8_t*)0x32098723a2e3134f = t605;

    // 0x32098723a2e3138f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t606;
    *(uint8_t*)0x32098723a2e3134f = t606;

    // 0x32098723a2e31391: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t607;
    *(uint8_t*)0x32098723a2e3134f = t607;

    // 0x32098723a2e31393: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t608;
    *(uint8_t*)0x32098723a2e3134f = t608;

    // 0x32098723a2e31395: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t609;
    *(uint8_t*)0x32098723a2e3134f = t609;

    // 0x32098723a2e31397: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t610;
    *(uint8_t*)0x32098723a2e3134f = t610;

    // 0x32098723a2e31399: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t611;
    *(uint8_t*)0x32098723a2e3134f = t611;

    // 0x32098723a2e3139b: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t612;
    *(uint8_t*)0x32098723a2e3134f = t612;

    // 0x32098723a2e3139d: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t613;
    *(uint8_t*)0x32098723a2e3134f = t613;

    // 0x32098723a2e3139f: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t614;
    *(uint8_t*)0x32098723a2e3134f = t614;

    // 0x32098723a2e313a1: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t615;
    *(uint8_t*)0x32098723a2e3134f = t615;

    // 0x32098723a2e313a3: add byte ptr [rax], al
    *(uint8_t*)0x32098723a2e3134f = t616;
    *(uint8_t*)0x32098723a2e3134f = t616;
```
