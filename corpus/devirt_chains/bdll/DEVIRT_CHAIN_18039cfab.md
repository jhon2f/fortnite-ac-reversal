# Devirtualized pseudocode — chain bdll_18039cfab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039cfab` |
| seed | `0xcb93570745b5778d` |
| insns_emulated | `1793` |
| expected_insns | `1732` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b16b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1561 |
| raw mem_writes | 2019 |
| stmts after lifting | 3580 |
| constant-only writes before fold | 2228 |
| constant-only writes after fold  | 2228 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1080 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff460
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5225 ^ v5221)
    t2 = (v5227 * v5221)
    t3 = (v5238 >> 0x3c)
    t4 = (v5247 >> 0x20)
    t5 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
    t6 = (v5256 ^ v5234)
    t7 = (v5272 ^ v5270)
    t8 = (v5276 * v5270)
    t9 = (v5287 >> 0x3c)
   t10 = (v5296 >> 0x20)
   t11 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t12 = (v5263 * v5221)
   t13 = (v5305 ^ v5283)
   t14 = (v5316 * v5270)
   t15 = (v5323 ^ v5312)
   t16 = concat(0x5a27dcd9589934, ((v5346 == 0) ? 0x1 : 0x0))
   t17 = (v5356 ^ v5354)
   t18 = (v5358 * v5354)
   t19 = (v5369 >> 0x3c)
   t20 = (v5378 >> 0x20)
   t21 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t22 = (v5387 ^ v5365)
   t23 = (v5394 * v5354)
   t24 = (v5401 ^ v5312)
   t25 = concat(extract<63:8>(v5331), ((v5420 == 0) ? 0x1 : 0x0))
   t26 = (v5430 ^ v5428)
   t27 = (v5432 * v5428)
   t28 = (v5443 >> 0x3c)
   t29 = (v5452 >> 0x20)
   t30 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t31 = (v5461 ^ v5439)
   t32 = (v5468 * v5428)
   t33 = (v5475 ^ v5312)
   t34 = zext<?>(v5486)
   t35 = concat(extract<63:8>(v5487), (((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)))
   t36 = concat(0x5a27dcd9589934, ((v5504 == 0) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v5487), ((((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)) | ((v5504 == 0) ? 0x1 : 0x0)))
   t38 = zext<?>(v5721)
   t39 = (v6661 * v6641)
   t40 = (v6704 - v6506)
   t41 = (v6752 * v6754)
   t42 = (v6760 - v6506)
   t43 = (v6748 + v6506)
   t44 = (v6762 - v6748)
   t45 = (v6706 - v6748)
   t46 = (v6846 ^ v3003)
   t47 = (v6861 * v6754)
   t48 = (v6867 - v6854)
   t49 = (v6886 + v6854)
   t50 = (v6863 - v6890)
   t51 = (v6756 - v6890)
   t52 = (v6968 - v6961)
   t53 = (v6978 + v6970)
   t54 = concat(extract<63:8>(v6970), 0x26)
   t55 = concat(extract<63:8>(v6970), 0x27)
   t56 = (v7013 + v7019)
   t57 = (v7046 * v7048)
   t58 = (v7146 * v7148)
   t59 = concat(0x0, ((v5346 == 0) ? 0x1 : 0x0))
   t60 = concat(0x0, (((v5346 == 0) ? 0x1 : 0x0) | ((v5504 == 0) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((v5346 == 0) ? 0x1 : 0x0) | ((v5504 == 0) ? 0x1 : 0x0)) | ((v5420 == 0) ? 0x1 : 0x0)))
   t62 = zext<?>(v7518)
   t63 = -(v7519)
   t64 = zext<?>(v8289)
   t65 = zext<?>(v8620)
   t66 = zext<?>(v8681)
   t67 = zext<?>(v8742)
   t68 = zext<?>(v8773)
   t69 = zext<?>(v8894)
   t70 = concat(v8301, v8302, v8303, v8304, v8305, v8306, v8307, v8308)
   t71 = (v9645 ^ v9643)
   t72 = (v9647 * v9643)
   t73 = (v9658 >> 0x3c)
   t74 = (v9667 >> 0x20)
   t75 = (v9669 >> (zext<64>(extract<7:0>(v9660)) & 0x3f))
   t76 = (v9685 ^ v9683)
   t77 = (v9687 * v9683)
   t78 = (v9698 >> 0x3c)
   t79 = (v9707 >> 0x20)
   t80 = (v9709 >> (zext<64>(extract<7:0>(v9700)) & 0x3f))
   t81 = (v9676 ^ v9654)
   t82 = (v9723 * v9643)
   t83 = (v9716 ^ v9694)
   t84 = (v9734 * v9683)
   t85 = (v9730 ^ v9741)
   t86 = (v9752 ^ v9745)
   t87 = (v9763 ^ v9761)
   t88 = (v9765 * v9761)
   t89 = (v9776 >> 0x3c)
   t90 = (v9785 >> 0x20)
   t91 = (v9787 >> (zext<64>(extract<7:0>(v9778)) & 0x3f))
   t92 = (v9794 ^ v9772)
   t93 = (v9801 * v9761)
   t94 = (v9808 ^ v9741)
   t95 = (v9819 ^ v9812)
   t96 = (v9821 | v9754)
   t97 = concat(extract<63:8>(v9694), ((v9867 == 1) ? 0x1 : 0x0))
   t98 = (v9873 ^ v9871)
   t99 = (v9875 * v9871)
  t100 = (v9886 >> 0x3c)
  t101 = (v9895 >> 0x20)
  t102 = (v9897 >> (zext<64>(extract<7:0>(v9888)) & 0x3f))
  t103 = (v9904 ^ v9882)
  t104 = (v9911 * v9871)
  t105 = concat(0x0, (0x1 & ((v9867 == 1) ? 0x1 : 0x0)))
  t106 = (v9918 ^ v9741)
  t107 = concat(0x0, ((v9951 == 1) ? 0x1 : 0x0))
  t108 = (v9600 ^ v9957)
  t109 = (v9959 * v9957)
  t110 = (v9970 >> 0x3c)
  t111 = (v9979 >> 0x20)
  t112 = (v9981 >> (zext<64>(extract<7:0>(v9972)) & 0x3f))
  t113 = zext<?>(v9996)
  t114 = zext<?>(v9999)
  t115 = (v9988 ^ v9966)
  t116 = (v10018 * v9957)
  t117 = (v10025 ^ v9741)
  t118 = (v10055 - v10047)
  t119 = (v10065 + v10057)
  t120 = (v10067 * v10000)
  t121 = (v10085 ^ v10083)
  t122 = (v10087 * v10083)
  t123 = (v10098 >> 0x3c)
  t124 = (v10107 >> 0x20)
  t125 = (v10109 >> (zext<64>(extract<7:0>(v10100)) & 0x3f))
  t126 = (v10081 + v10047)
  t127 = (v10116 ^ v10094)
  t128 = (v10133 * v10083)
  t129 = (v10146 ^ v10144)
  t130 = (v10150 * v10144)
  t131 = (v10161 >> 0x3c)
  t132 = (v10170 >> 0x20)
  t133 = (v10172 >> (zext<64>(extract<7:0>(v10163)) & 0x3f))
  t134 = (v10179 ^ v10157)
  t135 = (v10186 * v10144)
  t136 = (v10193 ^ v10140)
  t137 = (v10204 ^ v10197)
  t138 = (v10215 ^ v10213)
  t139 = (v10217 * v10213)
  t140 = (v10228 >> 0x3c)
  t141 = (v10237 >> 0x20)
  t142 = (v10239 >> (zext<64>(extract<7:0>(v10230)) & 0x3f))
  t143 = (v10246 ^ v10224)
  t144 = (v10253 * v10213)
  t145 = (v10260 ^ v10140)
  t146 = (v10273 ^ v10271)
  t147 = (v10288 * v10271)
  t148 = (v10299 >> 0x3c)
  t149 = (v10308 >> 0x20)
  t150 = (v10310 >> (zext<64>(extract<7:0>(v10301)) & 0x3f))
  t151 = (v10324 ^ v10264)
  t152 = (v10326 | v10206)
  t153 = (v10317 ^ v10295)
  t154 = (v10340 * v10271)
  t155 = (v10347 ^ v10140)
  t156 = (v10358 ^ v10351)
  t157 = (v10378 - v10131)
  t158 = (v10360 | v10333)
  t159 = concat(0x0, ((v10419 == 1) ? 0x1 : 0x0))
  t160 = (v10425 ^ v10423)
  t161 = (v10427 * v10423)
  t162 = (v10438 >> 0x3c)
  t163 = (v10447 >> 0x20)
  t164 = (v10449 >> (zext<64>(extract<7:0>(v10440)) & 0x3f))
  t165 = zext<?>(v10463)
  t166 = (v10456 ^ v10434)
  t167 = (v10482 * v10423)
  t168 = (v10489 ^ v10140)
  t169 = (v10511 - v10131)
  t170 = (v10513 - v10405)
  t171 = (v10555 + v10534)
  t172 = (v10557 * v10464)
  t173 = concat(extract<63:8>(v10464), 0x1)
  t174 = (v10542 + v10565)
  t175 = (v10790 + v10521)
  t176 = (v10800 - v10792)
  t177 = (v11068 - v10131)
  t178 = (v11075 - v10405)
  t179 = (v11083 - v10565)
  t180 = (v11091 - v10823)
  t181 = (v11107 + v11099)
  t182 = (v10792 + v10920)
  t183 = (v11117 + v10823)
  t184 = (v11133 + v11125)
  t185 = (v11227 | v11229)
  t186 = (v11258 | v11231)
  t187 = (v11265 | v11272)
  t188 = (v11219 * v11274)
  t189 = (v10948 - v11315)
  t190 = (v11317 - v11172)
  t191 = (v11333 + v11325)
  t192 = (v11335 * v11274)
  t193 = (v11353 + v11361)
  t194 = (v11388 * v11274)
  t195 = -(v11426)
  t196 = (v11436 + v11426)
  t197 = (v11459 - v11315)
  t198 = (v11461 - v11181)
  t199 = (v11479 + v11477)
  t200 = (v11481 * v11274)
  t201 = (v11503 + v11489)
  t202 = (v11530 + v11532)
  t203 = (v11190 - v11534)
  t204 = (v11552 + v11542)
  t205 = (v11562 + v11550)
  t206 = (v11554 * v11572)
  t207 = (v11564 + v11574)
  t208 = (v11597 + v10493)
  t209 = (v11599 * v11229)
  t210 = (v11623 + v11607)
  t211 = (v11674 * v11272)
  t212 = (v11668 - v11682)
  t213 = (v11694 + v11686)
  t214 = (v11696 * v11572)
  t215 = (v11686 - v11704)
  t216 = (v11718 + v11716)
  t217 = (v11732 + v11682)
  t218 = (v11740 + v11704)
  t219 = (v11748 + v11728)
  t220 = (v11764 + v11756)
  t221 = (v11766 + v11147)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2247)
  t279 = extract<55:48>(v2247)
  t280 = extract<47:40>(v2247)
  t281 = extract<39:32>(v2247)
  t282 = extract<31:24>(v2247)
  t283 = extract<23:16>(v2247)
  t284 = extract<15:8>(v2247)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2805)
  t307 = extract<55:48>(v2805)
  t308 = extract<47:40>(v2805)
  t309 = extract<39:32>(v2805)
  t310 = extract<31:24>(v2805)
  t311 = extract<23:16>(v2805)
  t312 = extract<15:8>(v2805)
  t313 = extract<63:56>(v2818)
  t314 = extract<55:48>(v2818)
  t315 = extract<47:40>(v2818)
  t316 = extract<39:32>(v2818)
  t317 = extract<31:24>(v2818)
  t318 = extract<23:16>(v2818)
  t319 = extract<15:8>(v2818)
  t320 = extract<63:56>(v2844)
  t321 = extract<55:48>(v2844)
  t322 = extract<47:40>(v2844)
  t323 = extract<39:32>(v2844)
  t324 = extract<31:24>(v2844)
  t325 = extract<23:16>(v2844)
  t326 = extract<15:8>(v2844)
  t327 = extract<63:56>(v2857)
  t328 = extract<55:48>(v2857)
  t329 = extract<47:40>(v2857)
  t330 = extract<39:32>(v2857)
  t331 = extract<31:24>(v2857)
  t332 = extract<23:16>(v2857)
  t333 = extract<15:8>(v2857)
  t334 = extract<63:56>(v2923)
  t335 = extract<55:48>(v2923)
  t336 = extract<47:40>(v2923)
  t337 = extract<39:32>(v2923)
  t338 = extract<31:24>(v2923)
  t339 = extract<23:16>(v2923)
  t340 = extract<15:8>(v2923)
  t341 = extract<63:56>(v2936)
  t342 = extract<55:48>(v2936)
  t343 = extract<47:40>(v2936)
  t344 = extract<39:32>(v2936)
  t345 = extract<31:24>(v2936)
  t346 = extract<23:16>(v2936)
  t347 = extract<15:8>(v2936)
  t348 = extract<63:56>(v2951)
  t349 = extract<55:48>(v2951)
  t350 = extract<47:40>(v2951)
  t351 = extract<39:32>(v2951)
  t352 = extract<31:24>(v2951)
  t353 = extract<23:16>(v2951)
  t354 = extract<15:8>(v2951)
  t355 = extract<63:56>(v2964)
  t356 = extract<55:48>(v2964)
  t357 = extract<47:40>(v2964)
  t358 = extract<39:32>(v2964)
  t359 = extract<31:24>(v2964)
  t360 = extract<23:16>(v2964)
  t361 = extract<15:8>(v2964)
  t362 = extract<63:56>(v2990)
  t363 = extract<55:48>(v2990)
  t364 = extract<47:40>(v2990)
  t365 = extract<39:32>(v2990)
  t366 = extract<31:24>(v2990)
  t367 = extract<23:16>(v2990)
  t368 = extract<15:8>(v2990)
  t369 = extract<63:56>(v3003)
  t370 = extract<55:48>(v3003)
  t371 = extract<47:40>(v3003)
  t372 = extract<39:32>(v3003)
  t373 = extract<31:24>(v3003)
  t374 = extract<23:16>(v3003)
  t375 = extract<15:8>(v3003)
  t376 = extract<63:56>(v3042)
  t377 = extract<55:48>(v3042)
  t378 = extract<47:40>(v3042)
  t379 = extract<39:32>(v3042)
  t380 = extract<31:24>(v3042)
  t381 = extract<23:16>(v3042)
  t382 = extract<15:8>(v3042)
  t383 = (v5331 - v5338)
  t384 = ((v5346 == 0) ? 0x1 : 0x0)
  t385 = (v5405 - v5412)
  t386 = ((v5420 == 0) ? 0x1 : 0x0)
  t387 = extract<31:0>(v5422)
  t388 = (v5479 - v5496)
  t389 = ((v5504 == 0) ? 0x1 : 0x0)
  t390 = ((((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)) | ((v5504 == 0) ? 0x1 : 0x0))
  t391 = zext<?>(v5720)
  t392 = extract<63:56>(v6685)
  t393 = extract<55:48>(v6685)
  t394 = extract<47:40>(v6685)
  t395 = extract<39:32>(v6685)
  t396 = extract<31:24>(v6685)
  t397 = extract<23:16>(v6685)
  t398 = extract<15:8>(v6685)
  t399 = extract<63:56>(v6814)
  t400 = extract<55:48>(v6814)
  t401 = extract<47:40>(v6814)
  t402 = extract<39:32>(v6814)
  t403 = extract<31:24>(v6814)
  t404 = extract<23:16>(v6814)
  t405 = extract<15:8>(v6814)
  t406 = extract<63:56>(v6940)
  t407 = extract<55:48>(v6940)
  t408 = extract<47:40>(v6940)
  t409 = extract<39:32>(v6940)
  t410 = extract<31:24>(v6940)
  t411 = extract<23:16>(v6940)
  t412 = extract<15:8>(v6940)
  t413 = extract<63:56>(v7027)
  t414 = extract<55:48>(v7027)
  t415 = extract<47:40>(v7027)
  t416 = extract<39:32>(v7027)
  t417 = extract<31:24>(v7027)
  t418 = extract<23:16>(v7027)
  t419 = extract<15:8>(v7027)
  t420 = extract<63:56>(v7158)
  t421 = extract<55:48>(v7158)
  t422 = extract<47:40>(v7158)
  t423 = extract<39:32>(v7158)
  t424 = extract<31:24>(v7158)
  t425 = extract<23:16>(v7158)
  t426 = extract<15:8>(v7158)
  t427 = extract<31:0>(v7299)
  t428 = extract<63:56>(v7535)
  t429 = extract<55:48>(v7535)
  t430 = extract<47:40>(v7535)
  t431 = extract<39:32>(v7535)
  t432 = extract<31:24>(v7299)
  t433 = extract<23:16>(v7299)
  t434 = extract<15:8>(v7299)
  t435 = concat(v7579, v7580, v7581, v7582, v7583, v7584, v7585, v7586, v7544, v7545, v7546, v7547, v7548, v7549, v7550, v7551)
  t436 = concat(v7167, v7168, v7169, v7170, v7171, v7172, v7173, v7174, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t437 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v7036, v7037, v7038, v7039, v7040, v7041, v7042, v7043)
  t438 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6949, v6950, v6951, v6952, v6953, v6954, v6955, v6956)
  t439 = concat(v6823, v6824, v6825, v6826, v6827, v6828, v6829, v6830, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t440 = concat(v6694, v6695, v6696, v6697, v6698, v6699, v6700, v6701, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t441 = extract<63:56>(v8199)
  t442 = extract<55:48>(v8199)
  t443 = extract<47:40>(v8199)
  t444 = extract<39:32>(v8199)
  t445 = extract<31:24>(v8199)
  t446 = extract<23:16>(v8199)
  t447 = extract<15:8>(v8199)
  t448 = (v9929 - v9936)
  t449 = (0x1 & ((v9867 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v9995)
  t451 = (extract<31:0>(v9955) & v9996)
  t452 = extract<63:56>(v10000)
  t453 = extract<55:48>(v10000)
  t454 = extract<47:40>(v10000)
  t455 = extract<39:32>(v10000)
  t456 = extract<31:24>(v9999)
  t457 = extract<23:16>(v9999)
  t458 = extract<15:8>(v9999)
  t459 = extract<63:56>(v10029)
  t460 = extract<55:48>(v10029)
  t461 = extract<47:40>(v10029)
  t462 = extract<39:32>(v10029)
  t463 = extract<31:24>(v10029)
  t464 = extract<23:16>(v10029)
  t465 = extract<15:8>(v10029)
  t466 = extract<63:56>(v10148)
  t467 = extract<55:48>(v10148)
  t468 = extract<47:40>(v10148)
  t469 = extract<39:32>(v10148)
  t470 = extract<31:24>(v10148)
  t471 = extract<23:16>(v10148)
  t472 = extract<15:8>(v10148)
  t473 = (0x1 & extract<31:0>(v10421))
  t474 = extract<63:56>(v10464)
  t475 = extract<55:48>(v10464)
  t476 = extract<47:40>(v10464)
  t477 = extract<39:32>(v10464)
  t478 = extract<31:24>(v10463)
  t479 = extract<23:16>(v10463)
  t480 = extract<15:8>(v10463)
  t481 = extract<63:56>(v10493)
  t482 = extract<55:48>(v10493)
  t483 = extract<47:40>(v10493)
  t484 = extract<39:32>(v10493)
  t485 = extract<31:24>(v10493)
  t486 = extract<23:16>(v10493)
  t487 = extract<15:8>(v10493)
  t488 = extract<63:56>(v10131)
  t489 = extract<55:48>(v10131)
  t490 = extract<47:40>(v10131)
  t491 = extract<39:32>(v10131)
  t492 = extract<31:24>(v10131)
  t493 = extract<23:16>(v10131)
  t494 = extract<15:8>(v10131)
  t495 = extract<63:56>(v10405)
  t496 = extract<55:48>(v10405)
  t497 = extract<47:40>(v10405)
  t498 = extract<39:32>(v10405)
  t499 = extract<31:24>(v10405)
  t500 = extract<23:16>(v10405)
  t501 = extract<15:8>(v10405)
  t502 = extract<63:56>(v10950)
  t503 = extract<55:48>(v10950)
  t504 = extract<47:40>(v10950)
  t505 = extract<39:32>(v10950)
  t506 = extract<31:24>(v10950)
  t507 = extract<23:16>(v10950)
  t508 = extract<15:8>(v10950)
  t509 = extract<63:56>(v10963)
  t510 = extract<55:48>(v10963)
  t511 = extract<47:40>(v10963)
  t512 = extract<39:32>(v10963)
  t513 = extract<31:24>(v10963)
  t514 = extract<23:16>(v10963)
  t515 = extract<15:8>(v10963)
  t516 = extract<63:56>(v11147)
  t517 = extract<55:48>(v11147)
  t518 = extract<47:40>(v11147)
  t519 = extract<39:32>(v11147)
  t520 = extract<31:24>(v11147)
  t521 = extract<23:16>(v11147)
  t522 = extract<15:8>(v11147)
  t523 = extract<63:56>(v11231)
  t524 = extract<55:48>(v11231)
  t525 = extract<47:40>(v11231)
  t526 = extract<39:32>(v11231)
  t527 = extract<31:24>(v11231)
  t528 = extract<23:16>(v11231)
  t529 = extract<15:8>(v11231)
  t530 = extract<63:56>(v11155)
  t531 = extract<55:48>(v11155)
  t532 = extract<47:40>(v11155)
  t533 = extract<39:32>(v11155)
  t534 = extract<31:24>(v11155)
  t535 = extract<23:16>(v11155)
  t536 = extract<15:8>(v11155)
  t537 = extract<63:56>(v11285)
  t538 = extract<55:48>(v11285)
  t539 = extract<47:40>(v11285)
  t540 = extract<39:32>(v11285)
  t541 = extract<31:24>(v11285)
  t542 = extract<23:16>(v11285)
  t543 = extract<15:8>(v11285)
  t544 = extract<63:56>(v11365)
  t545 = extract<55:48>(v11365)
  t546 = extract<47:40>(v11365)
  t547 = extract<39:32>(v11365)
  t548 = extract<31:24>(v11365)
  t549 = extract<23:16>(v11365)
  t550 = extract<15:8>(v11365)
  t551 = extract<63:56>(v11400)
  t552 = extract<55:48>(v11400)
  t553 = extract<47:40>(v11400)
  t554 = extract<39:32>(v11400)
  t555 = extract<31:24>(v11400)
  t556 = extract<23:16>(v11400)
  t557 = extract<15:8>(v11400)
  t558 = extract<63:56>(v11440)
  t559 = extract<55:48>(v11440)
  t560 = extract<47:40>(v11440)
  t561 = extract<39:32>(v11440)
  t562 = extract<31:24>(v11440)
  t563 = extract<23:16>(v11440)
  t564 = extract<15:8>(v11440)
  t565 = extract<63:56>(v11511)
  t566 = extract<55:48>(v11511)
  t567 = extract<47:40>(v11511)
  t568 = extract<39:32>(v11511)
  t569 = extract<31:24>(v11511)
  t570 = extract<23:16>(v11511)
  t571 = extract<15:8>(v11511)
  t572 = extract<63:56>(v11578)
  t573 = extract<55:48>(v11578)
  t574 = extract<47:40>(v11578)
  t575 = extract<39:32>(v11578)
  t576 = extract<31:24>(v11578)
  t577 = extract<23:16>(v11578)
  t578 = extract<15:8>(v11578)
  t579 = extract<63:56>(v11631)
  t580 = extract<55:48>(v11631)
  t581 = extract<47:40>(v11631)
  t582 = extract<39:32>(v11631)
  t583 = extract<31:24>(v11631)
  t584 = extract<23:16>(v11631)
  t585 = extract<15:8>(v11631)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eb2df2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e96aee: mov rbp, rsp
    rbp = v2770;

    // 0x180e96af8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e96b00: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e96b09: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e96b15: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e96b21: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e96b2d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e96b3c: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180e96b44: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180e96b76: sub rax, r14
    rax = v2907;

    // 0x180e96b79: imul rax, rcx
    rax = v2909;

    // 0x180e96b7d: mov r15, rcx
    r15 = v2905;

    // 0x180e96b80: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e96b8f: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180e96b9e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e96ba6: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180e96bb5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180e96bd3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e96be2: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180e96c0c: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180e96c3d: mov rax, r14
    rax = v2870;

    // 0x180e96c58: or r10, rsi
    r10 = v3092;

    // 0x180e96c5d: mov rsi, r14
    rsi = v2870;

    // 0x180e96c82: or r10, r11
    r10 = v3196;

    // 0x180e96c8c: mov r11, rdi
    r11 = v3210;

    // 0x180e96c92: imul r11, r15
    r11 = v3214;

    // 0x180e96cb2: or r10, r9
    r10 = v3239;

    // 0x180e96cce: or r10, r8
    r10 = v3314;

    // 0x180e96cd1: mov r8, rdi
    r8 = v3210;

    // 0x180e96cd7: imul r8, r15
    r8 = v3330;

    // 0x180e96cf1: mov r9, rax
    r9 = v3379;

    // 0x180e96cf8: or r8, r9
    r8 = v3355;

    // 0x180e96d14: or r8, r9
    r8 = v3434;

    // 0x180e96d17: mov rax, rdi
    rax = v3210;

    // 0x180e96d1d: imul rax, r15
    rax = v3457;

    // 0x180e96d44: mov rdx, rdi
    rdx = v3500;

    // 0x180e96d57: imul rsi, r15
    rsi = v3520;

    // 0x180e96d5b: mov r10, r15
    r10 = v2921;

    // 0x180e96d76: mov r11, r14
    r11 = v2870;

    // 0x180e96d86: mov rax, rdi
    rax = v3500;

    // 0x180e96dc1: add rdx, rsi
    rdx = v3650;

    // 0x180e96de0: mov rdx, rdi
    rdx = v3500;

    // 0x180e96dfa: add r9, rsi
    r9 = v3703;

    // 0x180e96e0e: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e28: add r9, rsi
    r9 = v3763;

    // 0x180e96e3c: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e56: add r9, rsi
    r9 = v3823;

    // 0x180e96e6a: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e84: add r15, rsi
    r15 = v3883;

    // 0x180e96e94: mov rdx, rdi
    rdx = v3500;

    // 0x180e96eae: add r13, rsi
    r13 = v3932;

    // 0x180e96ebe: mov rdx, rdi
    rdx = v3500;

    // 0x180e96ed8: add r14, rsi
    r14 = v3981;

    // 0x180e96eff: add r9, rsi
    r9 = v4028;

    // 0x180e96f39: imul rsi, r10
    rsi = v4073;

    // 0x180e96f58: add r12, rsi
    r12 = v4098;

    // 0x180e96f8c: mov r8, r11
    r8 = v3574;

    // 0x180e96f8f: mov rdi, r11
    rdi = v3574;

    // 0x180e96f92: xor rdi, r10
    rdi = v4187;

    // 0x180e96f99: mov rcx, rdi
    rcx = v4200;

    // 0x180e96fa0: mov r11, rdi
    r11 = v4200;

    // 0x180e96fb4: mov rax, r8
    rax = v4189;

    // 0x180e96fb7: xor rax, rsi
    rax = v4229;

    // 0x180e96fbe: mov rcx, rax
    rcx = v4240;

    // 0x180e96fc5: mov rdx, rax
    rdx = v4240;

    // 0x180e96fe7: mov rdi, r8
    rdi = v4189;

    // 0x180e96fea: xor rdi, rax
    rdi = v4291;

    // 0x180e96ff1: mov rcx, rdi
    rcx = v4302;

    // 0x180e96ff8: mov rsi, rdi
    rsi = v4302;

    // 0x180e97016: mov rdi, r8
    rdi = v4189;

    // 0x180e97020: xor rdi, rax
    rdi = v4349;

    // 0x180e97027: mov rcx, rdi
    rcx = v4371;

    // 0x180e9702e: mov r10, rdi
    r10 = v4371;

    // 0x180e97073: mov rsi, r11
    rsi = v4276;

    // 0x180e970a0: xor r8, rsi
    r8 = v4515;

    // 0x180e970a7: mov rcx, r8
    rcx = v4524;

    // 0x180e970ae: mov r10, r8
    r10 = v4524;

    // 0x180e970db: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3711;

    // 0x180e970f4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3771;

    // 0x180e9710d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3831;

    // 0x180e9716c: mov r8, rcx
    r8 = v4688;

    // 0x180e97179: mov rsi, rax
    rsi = v4686;

    // 0x180e9717c: mov r9, rax
    r9 = v4686;

    // 0x180e9717f: xor rsi, rdx
    rsi = v4692;

    // 0x180e97186: mov rcx, rsi
    rcx = v4705;

    // 0x180e9718d: mov rax, rsi
    rax = v4705;

    // 0x180e971af: mov rdi, r9
    rdi = v4696;

    // 0x180e971b2: xor rdi, rsi
    rdi = v4763;

    // 0x180e971b9: mov rcx, rdi
    rcx = v4774;

    // 0x180e971c0: mov rdx, rdi
    rdx = v4774;

    // 0x180e971e1: mov r10, rcx
    r10 = v4823;

    // 0x180e971f5: mov rsi, r9
    rsi = v4696;

    // 0x180e971f8: xor rsi, rax
    rsi = v4843;

    // 0x180e971ff: mov rcx, rsi
    rcx = v4854;

    // 0x180e97206: mov rdi, rsi
    rdi = v4854;

    // 0x180e97227: mov rsi, rax
    rsi = v4903;

    // 0x180e9723e: mov r13, rbx
    r13 = v2872;

    // 0x180e97245: mov r14, qword ptr [rbp - 0x28]
    r14 = v2921;

    // 0x180e9725a: sub rax, r11
    rax = v4975;

    // 0x180e9725d: imul rax, rcx
    rax = v4977;

    // 0x180e97261: mov rcx, r10
    rcx = v4830;

    // 0x180e97274: mov rdi, r9
    rdi = v4696;

    // 0x180e9727e: xor rdi, rsi
    rdi = v5000;

    // 0x180e97285: mov rcx, rdi
    rcx = v5022;

    // 0x180e9728c: mov r8, rdi
    r8 = v5022;

    // 0x180e9729d: mov rdi, r14
    rdi = v4955;

    // 0x180e972c9: mov r10, rsi
    r10 = v5104;

    // 0x180e972da: mov rdi, r9
    rdi = v4696;

    // 0x180e972dd: xor rdi, rsi
    rdi = v5124;

    // 0x180e972e4: mov rcx, rdi
    rcx = v5135;

    // 0x180e972eb: mov r8, rdi
    r8 = v5135;

    // 0x180e97306: add rax, r11
    rax = v4985;

    // 0x180e97309: mov rcx, r8
    rcx = v5175;

    // 0x180e97326: mov r9, qword ptr [rbp - 0x68]
    r9 = v2805;

    // 0x180e9732a: mov rdi, r9
    rdi = v5223;

    // 0x180e9732d: xor rdi, rdx
    rdi = t1;

    // 0x180e97330: imul rdi, rdx
    rdi = t2;

    // 0x180e97334: mov rcx, rdi
    rcx = v5234;

    // 0x180e97337: shr rcx, 0x3c
    rcx = t3;

    // 0x180e9733b: mov rsi, rdi
    rsi = v5234;

    // 0x180e9733e: shr rsi, 0x20
    rsi = t4;

    // 0x180e97342: shr rsi, cl
    rsi = t5;

    // 0x180e97345: xor rsi, rdi
    rsi = t6;

    // 0x180e97352: mov r8, r9
    r8 = v5223;

    // 0x180e97355: mov r11, r9
    r11 = v5223;

    // 0x180e97358: xor r8, rdi
    r8 = t7;

    // 0x180e9735b: imul r8, rdi
    r8 = t8;

    // 0x180e9735f: mov rcx, r8
    rcx = v5283;

    // 0x180e97362: shr rcx, 0x3c
    rcx = t9;

    // 0x180e97366: mov r9, r8
    r9 = v5283;

    // 0x180e97369: shr r9, 0x20
    r9 = t10;

    // 0x180e9736d: shr r9, cl
    r9 = t11;

    // 0x180e97370: imul rsi, rdx
    rsi = t12;

    // 0x180e97374: xor r9, r8
    r9 = t13;

    // 0x180e97377: imul r9, rdi
    r9 = t14;

    // 0x180e9737f: xor r9, rsi
    r9 = t15;

    // 0x180e9738f: setne bl
    rbx = t16;

    // 0x180e9739f: mov rdi, r11
    rdi = v5274;

    // 0x180e973a2: xor rdi, rdx
    rdi = t17;

    // 0x180e973a5: imul rdi, rdx
    rdi = t18;

    // 0x180e973a9: mov rcx, rdi
    rcx = v5365;

    // 0x180e973ac: shr rcx, 0x3c
    rcx = t19;

    // 0x180e973b0: mov r8, rdi
    r8 = v5365;

    // 0x180e973b3: shr r8, 0x20
    r8 = t20;

    // 0x180e973b7: shr r8, cl
    r8 = t21;

    // 0x180e973ba: xor r8, rdi
    r8 = t22;

    // 0x180e973bd: imul r8, rdx
    r8 = t23;

    // 0x180e973c1: xor r8, rsi
    r8 = t24;

    // 0x180e973d1: setne r9b
    r9 = t25;

    // 0x180e973e3: mov rdi, r11
    rdi = v5274;

    // 0x180e973e6: xor rdi, rdx
    rdi = t26;

    // 0x180e973e9: imul rdi, rdx
    rdi = t27;

    // 0x180e973ed: mov rcx, rdi
    rcx = v5439;

    // 0x180e973f0: shr rcx, 0x3c
    rcx = t28;

    // 0x180e973f4: mov r8, rdi
    r8 = v5439;

    // 0x180e973f7: shr r8, 0x20
    r8 = t29;

    // 0x180e973fb: shr r8, cl
    r8 = t30;

    // 0x180e973fe: xor r8, rdi
    r8 = t31;

    // 0x180e97401: imul r8, rdx
    r8 = t32;

    // 0x180e97405: xor r8, rsi
    r8 = t33;

    // 0x180e97408: mov esi, r9d
    rsi = t34;

    // 0x180e9740b: or sil, bl
    rsi = t35;

    // 0x180e9741b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4438;

    // 0x180e97423: setne bl
    rbx = t36;

    // 0x180e97429: add r14, rax
    r14 = v5193;

    // 0x180e97436: mov rdi, rcx
    rdi = v5508;

    // 0x180e97439: mov r10, rcx
    r10 = v5508;

    // 0x180e9743c: xor rdi, rdx
    rdi = v5524;

    // 0x180e97443: mov rcx, rdi
    rcx = v5537;

    // 0x180e9744a: mov rax, rdi
    rax = v5537;

    // 0x180e97461: mov r9, r10
    r9 = v5528;

    // 0x180e97464: xor r9, r8
    r9 = v5573;

    // 0x180e9746b: mov rcx, r9
    rcx = v5584;

    // 0x180e97472: mov rdi, r9
    rdi = v5584;

    // 0x180e97494: mov r8, r10
    r8 = v5528;

    // 0x180e97497: mov r15, r10
    r15 = v5528;

    // 0x180e9749a: xor r8, rdx
    r8 = v5635;

    // 0x180e974a1: mov rcx, r8
    rcx = v5648;

    // 0x180e974a8: mov r9, r8
    r9 = v5648;

    // 0x180e974d6: or sil, bl
    rsi = t37;

    // 0x180e974d9: movzx edx, sil
    rdx = t38;

    // 0x180e974dd: mov r11, qword ptr [rbp - 0x60]
    r11 = v3622;

    // 0x180e974f9: or rax, rcx
    rax = v5679;

    // 0x180e97509: mov r8, r15
    r8 = v5639;

    // 0x180e97513: xor r8, rsi
    r8 = v5767;

    // 0x180e9751a: mov rcx, r8
    rcx = v5789;

    // 0x180e97521: mov r9, r8
    r9 = v5789;

    // 0x180e9754a: mov rsi, rdx
    rsi = v5860;

    // 0x180e97557: mov r9, r15
    r9 = v5639;

    // 0x180e9755a: xor r9, r8
    r9 = v5864;

    // 0x180e97561: mov rcx, r9
    rcx = v5875;

    // 0x180e97568: mov rdx, r9
    rdx = v5875;

    // 0x180e9758c: mov rax, rdx
    rax = v5935;

    // 0x180e97592: sub rax, r10
    rax = v5955;

    // 0x180e9759f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3055;

    // 0x180e975a3: mov r11, rdx
    r11 = v5973;

    // 0x180e975a6: xor r11, rdi
    r11 = v5971;

    // 0x180e975ad: mov rcx, r11
    rcx = v5984;

    // 0x180e975b4: mov r8, r11
    r8 = v5984;

    // 0x180e975dc: mov rdi, rdx
    rdi = v5973;

    // 0x180e975df: xor rdi, rax
    rdi = v6034;

    // 0x180e975e6: mov rcx, rdi
    rcx = v6045;

    // 0x180e975ed: mov r11, rdi
    r11 = v6045;

    // 0x180e97618: mov r8, rdx
    r8 = v5973;

    // 0x180e9761b: xor r8, rax
    r8 = v6101;

    // 0x180e97622: mov rcx, r8
    rcx = v6112;

    // 0x180e97629: mov rbx, r8
    rbx = v6112;

    // 0x180e97651: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4174;

    // 0x180e9765c: add r8, r14
    r8 = v5516;

    // 0x180e97687: mov r12, rdx
    r12 = v5973;

    // 0x180e9768a: xor r12, rdi
    r12 = v6229;

    // 0x180e97691: mov rcx, r12
    rcx = v6240;

    // 0x180e97698: mov r13, r12
    r13 = v6240;

    // 0x180e976cd: xor rdx, r12
    rdx = v6313;

    // 0x180e976d4: mov rcx, rdx
    rcx = v6322;

    // 0x180e976d7: mov rdi, rdx
    rdi = v6322;

    // 0x180e976f6: mov rcx, rdx
    rcx = v6362;

    // 0x180e976fc: sub rcx, r10
    rcx = v6382;

    // 0x180e976ff: sub rcx, r9
    rcx = v6390;

    // 0x180e97702: sub rcx, rax
    rcx = v6398;

    // 0x180e97715: mov r13, r15
    r13 = v6311;

    // 0x180e9771f: add r8, rax
    r8 = v6435;

    // 0x180e97737: add r8, rdx
    r8 = v6468;

    // 0x180e9773a: mov r11, r8
    r11 = v6476;

    // 0x180e97744: mov rax, qword ptr [rbp - 0xa0]
    rax = v5080;

    // 0x180e97752: mov r9, qword ptr [rbp - 0x68]
    r9 = v2805;

    // 0x180e97756: mov r10, r9
    r10 = v6506;

    // 0x180e97759: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4626;

    // 0x180e97760: sub r10, rdx
    r10 = v6508;

    // 0x180e97763: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6203;

    // 0x180e97767: or r13, rsi
    r13 = v6520;

    // 0x180e9777e: mov rax, qword ptr [rbp - 0x28]
    rax = v5906;

    // 0x180e97782: mov rbx, rax
    rbx = v6561;

    // 0x180e97785: or rbx, qword ptr [rbp - 0x10]
    rbx = v5726;

    // 0x180e97790: mov rdi, rbx
    rdi = v6565;

    // 0x180e97793: or rdi, rcx
    rdi = v6572;

    // 0x180e97796: mov r15, rdi
    r15 = v6587;

    // 0x180e97799: or r15, r13
    r15 = v6522;

    // 0x180e977a0: add r10, rdx
    r10 = v6510;

    // 0x180e977a3: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x180e977b1: mov r10, rax
    r10 = v6561;

    // 0x180e977b4: mov rax, qword ptr [rbp - 0x128]
    rax = v2818;

    // 0x180e977cd: add r11, rax
    r11 = v6641;

    // 0x180e977da: imul r14, rax
    r14 = t39;

    // 0x180e977ec: add r12, r14
    r12 = v6663;

    // 0x180e977f3: add r12, r11
    r12 = v6653;

    // 0x180e977fa: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2844;

    // 0x180e97801: sub rdx, r9
    rdx = t40;

    // 0x180e97804: mov r10, qword ptr [rbp - 0x18]
    r10 = v4957;

    // 0x180e97808: or r10, qword ptr [rbp - 0x70]
    r10 = v6714;

    // 0x180e97810: or r10, qword ptr [rbp - 0x40]
    r10 = v6716;

    // 0x180e97814: or rbx, r10
    rbx = v6734;

    // 0x180e97817: imul rbx, rdx
    rbx = v6706;

    // 0x180e97825: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2857;

    // 0x180e9782c: imul r11, rcx
    r11 = t41;

    // 0x180e97830: mov r14, r11
    r14 = v6756;

    // 0x180e97833: sub r14, r9
    r14 = t42;

    // 0x180e97836: lea r12, [rbx + r9]
    r12 = t43;

    // 0x180e9783a: sub r14, rbx
    r14 = t44;

    // 0x180e9783d: sub rdx, rbx
    rdx = t45;

    // 0x180e97844: add r12, r14
    r12 = v6770;

    // 0x180e97847: sub rdx, r14
    rdx = v6780;

    // 0x180e9784a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6428;

    // 0x180e97852: add rdx, r12
    rdx = v6792;

    // 0x180e97863: mov rax, qword ptr [rbp - 0x58]
    rax = v2872;

    // 0x180e97877: xor r14, qword ptr [rbp - 0x78]
    r14 = t46;

    // 0x180e97885: imul rbx, rcx
    rbx = t47;

    // 0x180e97889: mov r12, rcx
    r12 = v6754;

    // 0x180e9788c: sub r12, r14
    r12 = t48;

    // 0x180e9788f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5726;

    // 0x180e97893: or r10, rcx
    r10 = v6734;

    // 0x180e97896: imul r10, r12
    r10 = v6869;

    // 0x180e9789a: add r10, r14
    r10 = t49;

    // 0x180e9789d: sub rbx, r10
    rbx = t50;

    // 0x180e978a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5906;

    // 0x180e978a8: sub r11, r10
    r11 = t51;

    // 0x180e978ab: add r10, rbx
    r10 = v6890;

    // 0x180e978ae: sub r11, rbx
    r11 = v6912;

    // 0x180e978b5: add r11, r10
    r11 = v6920;

    // 0x180e978cc: mov rax, qword ptr [rbp - 0x140]
    rax = v2923;

    // 0x180e978d3: sub rax, r11
    rax = t52;

    // 0x180e978e0: add r10, rax
    r10 = t53;

    // 0x180e978e3: mov al, byte ptr [rbp - 1]
    rax = t54;

    // 0x180e978e6: or al, byte ptr [rbp - 5]
    rax = t55;

    // 0x180e978ef: or rbx, r9
    rbx = v6999;

    // 0x180e978f2: imul rbx, r10
    rbx = v6980;

    // 0x180e97903: add rbx, r10
    rbx = t56;

    // 0x180e97917: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2936;

    // 0x180e9791e: imul r11, rbx
    r11 = t57;

    // 0x180e97922: mov rax, qword ptr [rbp - 0xd8]
    rax = v4696;

    // 0x180e97929: sub rbx, rax
    rbx = v7048;

    // 0x180e9792c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6572;

    // 0x180e97930: or r14, rcx
    r14 = v6877;

    // 0x180e97937: sub r11, rax
    r11 = v7050;

    // 0x180e9793e: sub r11, r14
    r11 = v7077;

    // 0x180e97941: sub rbx, r14
    rbx = v7056;

    // 0x180e97948: add r12, r11
    r12 = v7103;

    // 0x180e9794b: sub rbx, r11
    rbx = v7095;

    // 0x180e97952: add rbx, r12
    rbx = v7107;

    // 0x180e97966: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2951;

    // 0x180e9796d: imul r11, rbx
    r11 = t58;

    // 0x180e97975: add r11, rbx
    r11 = v7148;

    // 0x180e9797f: mov r11, qword ptr [rbp - 0x158]
    r11 = v2964;

    // 0x180e97986: mov rax, qword ptr [rbp - 0xe8]
    rax = v4592;

    // 0x180e9798d: sub r11, rax
    r11 = v7177;

    // 0x180e97994: sub r10, rax
    r10 = v7019;

    // 0x180e9799b: sub r10, rdi
    r10 = v7193;

    // 0x180e9799e: sub r11, rdi
    r11 = v7181;

    // 0x180e979a6: add r9, r10
    r9 = v7219;

    // 0x180e979a9: sub r11, r10
    r11 = v7211;

    // 0x180e979ac: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6428;

    // 0x180e979b4: add r11, r9
    r11 = v7223;

    // 0x180e979be: mov rax, qword ptr [rbp - 0x160]
    rax = v2977;

    // 0x180e979c5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4656;

    // 0x180e979cc: sub rax, rcx
    rax = v7264;

    // 0x180e979d3: add rax, rcx
    rax = v7266;

    // 0x180e979dd: mov r11, qword ptr [rbp - 0x168]
    r11 = v2990;

    // 0x180e979e4: mov rax, r11
    rax = v7299;

    // 0x180e979e7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4641;

    // 0x180e979ee: sub rax, rcx
    rax = v7301;

    // 0x180e979f5: add rax, rcx
    rax = v7303;

    // 0x180e979ff: mov rax, qword ptr [rbp - 0x78]
    rax = v3003;

    // 0x180e97a03: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4671;

    // 0x180e97a0a: sub rax, rcx
    rax = v7336;

    // 0x180e97a11: add rax, rcx
    rax = v7338;

    // 0x180e97a25: mov r14, qword ptr [rbp - 0x170]
    r14 = v3029;

    // 0x180e97a2c: sub r14, r9
    r14 = v7375;

    // 0x180e97a34: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3016;

    // 0x180e97a3b: sbb rbx, r10
    rbx = v7387;

    // 0x180e97a3e: mov al, byte ptr [rbp - 3]
    rax = t59;

    // 0x180e97a41: or al, byte ptr [rbp - 2]
    rax = t60;

    // 0x180e97a44: or al, byte ptr [rbp - 4]
    rax = t61;

    // 0x180e97a4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4174;

    // 0x180e97a4e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2872;

    // 0x180e97a57: or rax, rcx
    rax = v7424;

    // 0x180e97a5a: or rax, rsi
    rax = v7239;

    // 0x180e97a5d: or rax, qword ptr [rbp - 0x20]
    rax = v6572;

    // 0x180e97a61: or rax, rdx
    rax = v6906;

    // 0x180e97a6b: add rdx, rbx
    rdx = v7461;

    // 0x180e97a6e: add rax, r9
    rax = v7373;

    // 0x180e97a74: mov r13, r8
    r13 = v6615;

    // 0x180e97a85: mov eax, r11d
    rax = t62;

    // 0x180e97a88: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4189;

    // 0x180e97a8f: sub rdx, rax
    rdx = t63;

    // 0x180e97a96: add rdx, rax
    rdx = v7519;

    // 0x180e97aa0: mov rax, qword ptr [rbp - 0x180]
    rax = v3042;

    // 0x180e97aa7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4609;

    // 0x180e97aae: sub rax, rcx
    rax = v7554;

    // 0x180e97ab5: add rax, rcx
    rax = v7556;

    // 0x180e97ac9: add rax, qword ptr [rbp - 0xc8]
    rax = v7589;

    // 0x180e97ad0: imul rax, qword ptr [rbp - 0x18]
    rax = v7591;

    // 0x180e97ad5: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x180e97ad9: mov rcx, r10
    rcx = v7603;

    // 0x180e97af1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5935;

    // 0x180e97afb: sub rsi, rdx
    rsi = v7631;

    // 0x180e97b25: add rax, rdx
    rax = v7599;

    // 0x180e97b2b: mov r8, qword ptr [rbp - 0x120]
    r8 = v4471;

    // 0x180e97b35: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2831;

    // 0x180e97b3c: mov rbx, rsi
    rbx = v7701;

    // 0x180e97b56: mov r12, qword ptr [rbp - 0x40]
    r12 = v4734;

    // 0x180e97b5e: add r11, rsi
    r11 = v7701;

    // 0x180e97b61: mov r10, rsi
    r10 = v7701;

    // 0x180e97b6a: mov r15, qword ptr [rbp - 0x28]
    r15 = v5906;

    // 0x180e97b72: sub r10, r9
    r10 = v7766;

    // 0x180e97b89: sub rcx, rdx
    rcx = v7798;

    // 0x180e97b8c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6203;

    // 0x180e97b94: sub rcx, r9
    rcx = v7806;

    // 0x180e97b97: sub rcx, rsi
    rcx = v7820;

    // 0x180e97ba7: add rax, r9
    rax = v7675;

    // 0x180e97baa: add rax, rsi
    rax = v7846;

    // 0x180e97bba: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6428;

    // 0x180e97bc2: add rcx, rdx
    rcx = v7874;

    // 0x180e97bd9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6716;

    // 0x180e97bdd: imul rax, rdx
    rax = v7899;

    // 0x180e97c05: add rax, rcx
    rax = v7941;

    // 0x180e97c33: add rcx, rax
    rcx = v7988;

    // 0x180e97c55: add rcx, rax
    rcx = v8021;

    // 0x180e97c58: imul rcx, rdx
    rcx = v8023;

    // 0x180e97c78: sub rax, rdx
    rax = v8035;

    // 0x180e97c8c: sub rax, rsi
    rax = v8065;

    // 0x180e97ca0: sub rax, r9
    rax = v8087;

    // 0x180e97cb7: add r11, rdx
    r11 = v8131;

    // 0x180e97cba: add r11, rsi
    r11 = v8139;

    // 0x180e97cbd: add r11, r9
    r11 = v8147;

    // 0x180e97cc0: add r11, r10
    r11 = v8155;

    // 0x180e97cd7: mov r12, r13
    r12 = v7494;

    // 0x180e97ce1: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7953;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7996;

    // 0x180390c4e: mov rsp, r12
    rsp = v8189;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t64;
    zmm0 = t65;
    zmm0 = t66;
    zmm0 = t67;
    zmm0 = t68;
    zmm0 = t69;

    // 0x180390c85: mov r12, rsp
    r12 = v9007;

    // 0x1812cf3c0: mov rbp, rsp
    rbp = v9099;

    // 0x1812cf3da: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v9060;

    // 0x1812cf403: mov r9, rsi
    r9 = v9129;

    // 0x1812cf426: mov r14, rsi
    r14 = v9194;

    // 0x1812cf460: imul rsi, rcx
    rsi = v9169;

    // 0x1812cf464: mov r10, r9
    r10 = v9165;

    // 0x1812cf474: mov r9, rdx
    r9 = v9123;

    // 0x1812cf477: xor r9, r8
    r9 = v9267;

    // 0x1812cf47e: mov rcx, r9
    rcx = v9278;

    // 0x1812cf485: mov rdi, r9
    rdi = v9278;

    // 0x1812cf4a7: mov r8, rdx
    r8 = v9123;

    // 0x1812cf4aa: xor r8, rsi
    r8 = v9337;

    // 0x1812cf4b1: mov rcx, r8
    rcx = v9348;

    // 0x1812cf4b8: mov r9, r8
    r9 = v9348;

    // 0x1812cf4bf: shr r9, cl
    r9 = v9363;

    // 0x1812cf4e3: mov r10, rdx
    r10 = v9123;

    // 0x1812cf4e6: xor r10, r9
    r10 = v9405;

    // 0x1812cf4ed: mov rcx, r10
    rcx = v9416;

    // 0x1812cf4f4: mov rsi, r10
    rsi = v9416;

    // 0x1812cf512: mov r10, rdx
    r10 = v9123;

    // 0x1812cf515: xor r10, r9
    r10 = v9463;

    // 0x1812cf51c: mov rcx, r10
    rcx = v9474;

    // 0x1812cf523: mov r11, r10
    r11 = v9474;

    // 0x1812cf563: xor rdx, r9
    rdx = v9555;

    // 0x1812cf56a: mov rcx, rdx
    rcx = v9564;

    // 0x1812cf571: mov r10, rdx
    r10 = v9564;

    // 0x1812cf57e: mov rsi, qword ptr [r12 + 0x170]
    rsi = t70;

    // 0x1812cf5af: mov r10, rsi
    r10 = v9600;

    // 0x1812cf5b2: xor r10, r9
    r10 = t71;

    // 0x1812cf5b5: imul r10, r9
    r10 = t72;

    // 0x1812cf5b9: mov rcx, r10
    rcx = v9654;

    // 0x1812cf5bc: shr rcx, 0x3c
    rcx = t73;

    // 0x1812cf5c0: mov r8, r10
    r8 = v9654;

    // 0x1812cf5c3: shr r8, 0x20
    r8 = t74;

    // 0x1812cf5c7: shr r8, cl
    r8 = t75;

    // 0x1812cf5d4: mov rbx, rsi
    rbx = v9600;

    // 0x1812cf5d7: xor rbx, r11
    rbx = t76;

    // 0x1812cf5da: imul rbx, r11
    rbx = t77;

    // 0x1812cf5de: mov rcx, rbx
    rcx = v9694;

    // 0x1812cf5e1: shr rcx, 0x3c
    rcx = t78;

    // 0x1812cf5e5: mov rdi, rbx
    rdi = v9694;

    // 0x1812cf5e8: shr rdi, 0x20
    rdi = t79;

    // 0x1812cf5ec: shr rdi, cl
    rdi = t80;

    // 0x1812cf5ef: xor r8, r10
    r8 = t81;

    // 0x1812cf5f2: imul r8, r9
    r8 = t82;

    // 0x1812cf5f6: xor rdi, rbx
    rdi = t83;

    // 0x1812cf5f9: imul rdi, r11
    rdi = t84;

    // 0x1812cf5fd: xor r8, rdi
    r8 = t85;

    // 0x1812cf60a: xor r9, r8
    r9 = t86;

    // 0x1812cf617: mov r10, rsi
    r10 = v9600;

    // 0x1812cf61a: xor r10, r8
    r10 = t87;

    // 0x1812cf61d: imul r10, r8
    r10 = t88;

    // 0x1812cf621: mov rcx, r10
    rcx = v9772;

    // 0x1812cf624: shr rcx, 0x3c
    rcx = t89;

    // 0x1812cf628: mov r11, r10
    r11 = v9772;

    // 0x1812cf62b: shr r11, 0x20
    r11 = t90;

    // 0x1812cf62f: shr r11, cl
    r11 = t91;

    // 0x1812cf632: xor r11, r10
    r11 = t92;

    // 0x1812cf635: imul r11, r8
    r11 = t93;

    // 0x1812cf639: xor r11, rdi
    r11 = t94;

    // 0x1812cf646: xor rcx, r11
    rcx = t95;

    // 0x1812cf660: sub r8, rdx
    r8 = v9848;

    // 0x1812cf663: imul r8, r10
    r8 = v9850;

    // 0x1812cf667: or rcx, r9
    rcx = t96;

    // 0x1812cf66a: sete bl
    rbx = t97;

    // 0x1812cf677: mov r10, rsi
    r10 = v9600;

    // 0x1812cf67a: xor r10, r9
    r10 = t98;

    // 0x1812cf67d: imul r10, r9
    r10 = t99;

    // 0x1812cf681: mov rcx, r10
    rcx = v9882;

    // 0x1812cf684: shr rcx, 0x3c
    rcx = t100;

    // 0x1812cf688: mov r11, r10
    r11 = v9882;

    // 0x1812cf68b: shr r11, 0x20
    r11 = t101;

    // 0x1812cf68f: shr r11, cl
    r11 = t102;

    // 0x1812cf692: xor r11, r10
    r11 = t103;

    // 0x1812cf695: imul r11, r9
    r11 = t104;

    // 0x1812cf699: and al, bl
    rax = t105;

    // 0x1812cf69b: xor r11, rdi
    r11 = t106;

    // 0x1812cf6ae: sete r9b
    r9 = t107;

    // 0x1812cf6b2: mov r10, r9
    r10 = v9953;

    // 0x1812cf6bf: xor rsi, r9
    rsi = t108;

    // 0x1812cf6c2: imul rsi, r9
    rsi = t109;

    // 0x1812cf6c6: mov rcx, rsi
    rcx = v9966;

    // 0x1812cf6c9: shr rcx, 0x3c
    rcx = t110;

    // 0x1812cf6cd: mov r11, rsi
    r11 = v9966;

    // 0x1812cf6d0: shr r11, 0x20
    r11 = t111;

    // 0x1812cf6d4: shr r11, cl
    r11 = t112;

    // 0x1812cf6d7: movzx eax, al
    rax = t113;

    // 0x1812cf6da: and r10d, eax
    r10 = t114;

    // 0x1812cf6e1: xor r11, rsi
    r11 = t115;

    // 0x1812cf6e4: imul r11, r9
    r11 = t116;

    // 0x1812cf6e8: xor r11, rdi
    r11 = t117;

    // 0x1812cf6ef: add r8, rdx
    r8 = v9858;

    // 0x1812cf6f2: mov rax, r11
    rax = v10029;

    // 0x1812cf6f5: sub rax, r8
    rax = t118;

    // 0x1812cf702: add rcx, rax
    rcx = t119;

    // 0x1812cf705: mov rdi, qword ptr [r12 + 0x80]
    rdi = v6940;

    // 0x1812cf70d: imul rcx, r10
    rcx = t120;

    // 0x1812cf711: mov r9, rcx
    r9 = v10077;

    // 0x1812cf71e: mov rsi, rdi
    rsi = v10075;

    // 0x1812cf721: xor rsi, rdx
    rsi = t121;

    // 0x1812cf724: imul rsi, rdx
    rsi = t122;

    // 0x1812cf728: mov rcx, rsi
    rcx = v10094;

    // 0x1812cf72b: shr rcx, 0x3c
    rcx = t123;

    // 0x1812cf72f: mov rax, rsi
    rax = v10094;

    // 0x1812cf732: shr rax, 0x20
    rax = t124;

    // 0x1812cf736: shr rax, cl
    rax = t125;

    // 0x1812cf739: add r9, r8
    r9 = t126;

    // 0x1812cf73c: mov r11, r9
    r11 = v10123;

    // 0x1812cf73f: xor rax, rsi
    rax = t127;

    // 0x1812cf742: imul rax, rdx
    rax = t128;

    // 0x1812cf750: mov rsi, rdi
    rsi = v10075;

    // 0x1812cf753: mov r9, rdi
    r9 = v10075;

    // 0x1812cf756: xor rsi, rdx
    rsi = t129;

    // 0x1812cf759: imul rsi, rdx
    rsi = t130;

    // 0x1812cf75d: mov rcx, rsi
    rcx = v10157;

    // 0x1812cf760: shr rcx, 0x3c
    rcx = t131;

    // 0x1812cf764: mov rdi, rsi
    rdi = v10157;

    // 0x1812cf767: shr rdi, 0x20
    rdi = t132;

    // 0x1812cf76b: shr rdi, cl
    rdi = t133;

    // 0x1812cf76e: xor rdi, rsi
    rdi = t134;

    // 0x1812cf771: imul rdi, rdx
    rdi = t135;

    // 0x1812cf775: xor rdi, rax
    rdi = t136;

    // 0x1812cf782: xor rdx, rdi
    rdx = t137;

    // 0x1812cf78f: mov r8, r9
    r8 = v10148;

    // 0x1812cf792: xor r8, rdi
    r8 = t138;

    // 0x1812cf795: imul r8, rdi
    r8 = t139;

    // 0x1812cf799: mov rcx, r8
    rcx = v10224;

    // 0x1812cf79c: shr rcx, 0x3c
    rcx = t140;

    // 0x1812cf7a0: mov rsi, r8
    rsi = v10224;

    // 0x1812cf7a3: shr rsi, 0x20
    rsi = t141;

    // 0x1812cf7a7: shr rsi, cl
    rsi = t142;

    // 0x1812cf7aa: xor rsi, r8
    rsi = t143;

    // 0x1812cf7ad: imul rsi, rdi
    rsi = t144;

    // 0x1812cf7b1: xor rsi, rax
    rsi = t145;

    // 0x1812cf7be: mov r8, r9
    r8 = v10148;

    // 0x1812cf7c1: mov r10, r9
    r10 = v10148;

    // 0x1812cf7c8: xor r8, rdi
    r8 = t146;

    // 0x1812cf7cb: imul r8, rdi
    r8 = t147;

    // 0x1812cf7cf: mov rcx, r8
    rcx = v10295;

    // 0x1812cf7d2: shr rcx, 0x3c
    rcx = t148;

    // 0x1812cf7d6: mov r9, r8
    r9 = v10295;

    // 0x1812cf7d9: shr r9, 0x20
    r9 = t149;

    // 0x1812cf7dd: shr r9, cl
    r9 = t150;

    // 0x1812cf7ea: xor rcx, rsi
    rcx = t151;

    // 0x1812cf7ed: or rcx, rdx
    rcx = t152;

    // 0x1812cf7f0: xor r9, r8
    r9 = t153;

    // 0x1812cf7f3: imul r9, rdi
    r9 = t154;

    // 0x1812cf7f7: xor r9, rax
    r9 = t155;

    // 0x1812cf804: xor rdx, r9
    rdx = t156;

    // 0x1812cf807: mov r8, r15
    r8 = v9125;

    // 0x1812cf81a: sub rdi, r11
    rdi = t157;

    // 0x1812cf824: imul rdi, rsi
    rdi = v10380;

    // 0x1812cf828: mov rbx, rdi
    rbx = v10401;

    // 0x1812cf82d: or rdx, rcx
    rdx = t158;

    // 0x1812cf830: sete sil
    rsi = t159;

    // 0x1812cf83e: mov rdi, r10
    rdi = v10275;

    // 0x1812cf841: xor rdi, rdx
    rdi = t160;

    // 0x1812cf844: imul rdi, rdx
    rdi = t161;

    // 0x1812cf848: mov rcx, rdi
    rcx = v10434;

    // 0x1812cf84b: shr rcx, 0x3c
    rcx = t162;

    // 0x1812cf84f: mov r9, rdi
    r9 = v10434;

    // 0x1812cf852: shr r9, 0x20
    r9 = t163;

    // 0x1812cf856: shr r9, cl
    r9 = t164;

    // 0x1812cf859: and r14d, esi
    r14 = t165;

    // 0x1812cf860: xor r9, rdi
    r9 = t166;

    // 0x1812cf863: imul r9, rdx
    r9 = t167;

    // 0x1812cf867: xor r9, rax
    r9 = t168;

    // 0x1812cf86e: mov rax, r9
    rax = v10493;

    // 0x1812cf871: sub rax, r11
    rax = t169;

    // 0x1812cf874: mov r15, r11
    r15 = v10131;

    // 0x1812cf87b: sub rax, rbx
    rax = t170;

    // 0x1812cf87e: mov rsi, rbx
    rsi = v10405;

    // 0x1812cf88f: add r13, rax
    r13 = t171;

    // 0x1812cf892: imul r13, r14
    r13 = t172;

    // 0x1812cf8a3: mov r11, r8
    r11 = v10367;

    // 0x1812cf8aa: seta r14b
    r14 = t173;

    // 0x1812cf8c0: mov rdi, r8
    rdi = v10594;

    // 0x1812cf8c3: xor rdi, rax
    rdi = v10596;

    // 0x1812cf8ca: mov rcx, rdi
    rcx = v10607;

    // 0x1812cf8d1: mov rdx, rdi
    rdx = v10607;

    // 0x1812cf8ec: mov r9, r8
    r9 = v10594;

    // 0x1812cf8ef: xor r9, rdi
    r9 = v10647;

    // 0x1812cf8f6: mov rcx, r9
    rcx = v10658;

    // 0x1812cf8fd: mov rax, r9
    rax = v10658;

    // 0x1812cf91b: mov r9, r8
    r9 = v10594;

    // 0x1812cf91e: xor r9, rdi
    r9 = v10705;

    // 0x1812cf925: mov rcx, r9
    rcx = v10716;

    // 0x1812cf92c: mov r10, r9
    r10 = v10716;

    // 0x1812cf960: lea rdx, [rsi + r13]
    rdx = t174;

    // 0x1812cf964: add rdx, r15
    rdx = t175;

    // 0x1812cf971: sub rdi, rdx
    rdi = t176;

    // 0x1812cf97c: imul rdi, r10
    rdi = v10802;

    // 0x1812cf990: mov r10, r8
    r10 = v10594;

    // 0x1812cf993: xor r10, r9
    r10 = v10836;

    // 0x1812cf99a: mov rcx, r10
    rcx = v10847;

    // 0x1812cf9a1: mov r11, r12
    r11 = v9016;

    // 0x1812cf9a4: mov r12, r10
    r12 = v10847;

    // 0x1812cf9cb: mov r15, qword ptr [r11]
    r15 = v9039;

    // 0x1812cf9d2: mov r9, qword ptr [r11 + 0x38]
    r9 = v6685;

    // 0x1812cf9de: mov r12, qword ptr [r11 + 0x78]
    r12 = v6814;

    // 0x1812cf9e2: mov rcx, qword ptr [r11 + 0xa0]
    rcx = v7027;

    // 0x1812cf9ed: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v7158;

    // 0x1812cfa14: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9307;

    // 0x1812cfa34: xor r8, rbx
    r8 = v11019;

    // 0x1812cfa3b: mov rcx, r8
    rcx = v11028;

    // 0x1812cfa42: mov rsi, r8
    rsi = v11028;

    // 0x1812cfa56: sub rsi, qword ptr [rbp - 0x20]
    rsi = t177;

    // 0x1812cfa5a: sub rsi, qword ptr [rbp - 8]
    rsi = t178;

    // 0x1812cfa5e: sub rsi, r13
    rsi = t179;

    // 0x1812cfa61: sub rsi, rdi
    rsi = t180;

    // 0x1812cfa6e: add rax, rsi
    rax = t181;

    // 0x1812cfa71: add rdx, r15
    rdx = t182;

    // 0x1812cfa74: add rdx, rdi
    rdx = t183;

    // 0x1812cfa81: add rcx, rdx
    rcx = t184;

    // 0x1812cfa88: add rcx, rax
    rcx = v11135;

    // 0x1812cfa8b: mov r8, rcx
    r8 = v11147;

    // 0x1812cfa9c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10367;

    // 0x1812cfac7: or rdi, qword ptr [rbp - 0x90]
    rdi = v9229;

    // 0x1812cface: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10995;

    // 0x1812cfad2: sub r9, rbx
    r9 = v10933;

    // 0x1812cfad5: mov r13, qword ptr [rbp - 0x18]
    r13 = v10388;

    // 0x1812cfad9: mov r15, qword ptr [rbp - 0x60]
    r15 = v10464;

    // 0x1812cfadd: or r13, r15
    r13 = t185;

    // 0x1812cfae4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10810;

    // 0x1812cfae8: or rdi, rcx
    rdi = v11249;

    // 0x1812cfaeb: or rdi, r14
    rdi = v11251;

    // 0x1812cfaee: or rdi, r13
    rdi = t186;

    // 0x1812cfaf1: mov r13, qword ptr [rbp - 0x78]
    r13 = v10000;

    // 0x1812cfaf5: or rdi, r13
    rdi = t187;

    // 0x1812cfaf8: imul r9, rdi
    r9 = t188;

    // 0x1812cfafc: add r9, rbx
    r9 = v11281;

    // 0x1812cfb06: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9121;

    // 0x1812cfb0d: sub r12, rbx
    r12 = t189;

    // 0x1812cfb10: sub r12, rax
    r12 = t190;

    // 0x1812cfb1d: add r8, r12
    r8 = t191;

    // 0x1812cfb30: imul r8, rdi
    r8 = t192;

    // 0x1812cfb34: add r9, r8
    r9 = t193;

    // 0x1812cfb3b: mov rax, qword ptr [rbp - 0x68]
    rax = v10148;

    // 0x1812cfb3f: mov r8, qword ptr [rbp - 0x38]
    r8 = v10976;

    // 0x1812cfb43: sub rax, r8
    rax = v11384;

    // 0x1812cfb46: imul rax, rdi
    rax = t194;

    // 0x1812cfb4a: add rax, r8
    rax = v11396;

    // 0x1812cfb54: or r14, rcx
    r14 = v11249;

    // 0x1812cfb57: mov rax, qword ptr [rbp - 0x40]
    rax = v10950;

    // 0x1812cfb5b: sub r10, rax
    r10 = t195;

    // 0x1812cfb5e: imul r10, r14
    r10 = v11428;

    // 0x1812cfb62: add r10, rax
    r10 = t196;

    // 0x1812cfb6c: mov rax, qword ptr [rbp - 0x48]
    rax = v10963;

    // 0x1812cfb70: sub rax, rbx
    rax = t197;

    // 0x1812cfb73: sub rax, rdx
    rax = t198;

    // 0x1812cfb76: mov rcx, rax
    rcx = v11469;

    // 0x1812cfb83: add rax, rcx
    rax = t199;

    // 0x1812cfb86: imul rax, rdi
    rax = t200;

    // 0x1812cfb9a: add rdi, rax
    rdi = t201;

    // 0x1812cfba4: mov rax, qword ptr [rbp - 0x80]
    rax = v10029;

    // 0x1812cfba8: mov r8, qword ptr [rbp - 0x30]
    r8 = v10920;

    // 0x1812cfbac: add rax, r8
    rax = t202;

    // 0x1812cfbaf: sub rsi, rax
    rsi = t203;

    // 0x1812cfbb2: mov rdi, rax
    rdi = v11534;

    // 0x1812cfbbf: add rax, rsi
    rax = t204;

    // 0x1812cfbcc: add rdx, rdi
    rdx = t205;

    // 0x1812cfbcf: mov r9, qword ptr [rbp - 0x18]
    r9 = v11231;

    // 0x1812cfbd3: imul rax, r9
    rax = t206;

    // 0x1812cfbd7: add rdx, rax
    rdx = t207;

    // 0x1812cfbeb: add rax, qword ptr [rbp - 0x70]
    rax = t208;

    // 0x1812cfbef: imul rax, r15
    rax = t209;

    // 0x1812cfbf3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10935;

    // 0x1812cfc07: add rdx, rax
    rdx = t210;

    // 0x1812cfc1b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9830;

    // 0x1812cfc22: imul rax, rdx
    rax = v11650;

    // 0x1812cfc37: imul rdi, rdx
    rdi = v11660;

    // 0x1812cfc48: imul rdx, r13
    rdx = t211;

    // 0x1812cfc4c: sub rdi, rdx
    rdi = t212;

    // 0x1812cfc59: add rsi, rdi
    rsi = t213;

    // 0x1812cfc5c: imul rsi, r9
    rsi = t214;

    // 0x1812cfc60: sub rdi, rsi
    rdi = t215;

    // 0x1812cfc63: mov r8, rdi
    r8 = v11708;

    // 0x1812cfc70: add rdi, r8
    rdi = t216;

    // 0x1812cfc73: imul rdi, r14
    rdi = v11720;

    // 0x1812cfc7a: add rax, rdx
    rax = t217;

    // 0x1812cfc7d: add rax, rsi
    rax = t218;

    // 0x1812cfc80: add rax, rdi
    rax = t219;

    // 0x1812cfc8d: add rdx, rax
    rdx = t220;

    // 0x1812cfc90: add rdx, qword ptr [rbp - 8]
    rdx = t221;

    // 0x1812cfc94: mov r12, r11
    r12 = v10860;

    // 0x1812cfc9e: pop rbp
    rbp = v8199;

    // 0x1803b16a6: mov rsp, r12
    rsp = v11782;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11285;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11365;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11400;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11440;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11511;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = t70;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b16b6: ret
    rsp = 0x7fff001ff460;

    // 0x18039cfb3: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x18039cfb8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t229;
    *(uint8_t*)0x7fff001fee7e = t230;
    *(uint8_t*)0x7fff001fee7d = t231;
    *(uint8_t*)0x7fff001fee7c = t232;
    *(uint8_t*)0x7fff001fee7b = t233;
    *(uint8_t*)0x7fff001fee7a = t234;
    *(uint8_t*)0x7fff001fee79 = t235;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t250;
    *(uint8_t*)0x7fff001feec6 = t251;
    *(uint8_t*)0x7fff001feec5 = t252;
    *(uint8_t*)0x7fff001feec4 = t253;
    *(uint8_t*)0x7fff001feec3 = t254;
    *(uint8_t*)0x7fff001feec2 = t255;
    *(uint8_t*)0x7fff001feec1 = t256;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t257;
    *(uint8_t*)0x7fff001feee6 = t258;
    *(uint8_t*)0x7fff001feee5 = t259;
    *(uint8_t*)0x7fff001feee4 = t260;
    *(uint8_t*)0x7fff001feee3 = t261;
    *(uint8_t*)0x7fff001feee2 = t262;
    *(uint8_t*)0x7fff001feee1 = t263;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t264;
    *(uint8_t*)0x7fff001feefe = t265;
    *(uint8_t*)0x7fff001feefd = t266;
    *(uint8_t*)0x7fff001feefc = t267;
    *(uint8_t*)0x7fff001feefb = t268;
    *(uint8_t*)0x7fff001feefa = t269;
    *(uint8_t*)0x7fff001feef9 = t270;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t271;
    *(uint8_t*)0x7fff001fef0e = t272;
    *(uint8_t*)0x7fff001fef0d = t273;
    *(uint8_t*)0x7fff001fef0c = t274;
    *(uint8_t*)0x7fff001fef0b = t275;
    *(uint8_t*)0x7fff001fef0a = t276;
    *(uint8_t*)0x7fff001fef09 = t277;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t278;
    *(uint8_t*)0x7fff001fef36 = t279;
    *(uint8_t*)0x7fff001fef35 = t280;
    *(uint8_t*)0x7fff001fef34 = t281;
    *(uint8_t*)0x7fff001fef33 = t282;
    *(uint8_t*)0x7fff001fef32 = t283;
    *(uint8_t*)0x7fff001fef31 = t284;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t292;
    *(uint8_t*)0x7fff001fef7e = t293;
    *(uint8_t*)0x7fff001fef7d = t294;
    *(uint8_t*)0x7fff001fef7c = t295;
    *(uint8_t*)0x7fff001fef7b = t296;
    *(uint8_t*)0x7fff001fef7a = t297;
    *(uint8_t*)0x7fff001fef79 = t298;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t299;
    *(uint8_t*)0x7fff001fefbe = t300;
    *(uint8_t*)0x7fff001fefbd = t301;
    *(uint8_t*)0x7fff001fefbc = t302;
    *(uint8_t*)0x7fff001fefbb = t303;
    *(uint8_t*)0x7fff001fefba = t304;
    *(uint8_t*)0x7fff001fefb9 = t305;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18039cfc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eb2e03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eb2e14: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e96aed: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e96afc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180e96b05: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t306;
    *(uint8_t*)0x7fff001fedce = t307;
    *(uint8_t*)0x7fff001fedcd = t308;
    *(uint8_t*)0x7fff001fedcc = t309;
    *(uint8_t*)0x7fff001fedcb = t310;
    *(uint8_t*)0x7fff001fedca = t311;
    *(uint8_t*)0x7fff001fedc9 = t312;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180e96b0e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t313;
    *(uint8_t*)0x7fff001fed0e = t314;
    *(uint8_t*)0x7fff001fed0d = t315;
    *(uint8_t*)0x7fff001fed0c = t316;
    *(uint8_t*)0x7fff001fed0b = t317;
    *(uint8_t*)0x7fff001fed0a = t318;
    *(uint8_t*)0x7fff001fed09 = t319;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x180e96b1a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v2831;

    // 0x180e96b26: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t320;
    *(uint8_t*)0x7fff001fed06 = t321;
    *(uint8_t*)0x7fff001fed05 = t322;
    *(uint8_t*)0x7fff001fed04 = t323;
    *(uint8_t*)0x7fff001fed03 = t324;
    *(uint8_t*)0x7fff001fed02 = t325;
    *(uint8_t*)0x7fff001fed01 = t326;
    *(uint64_t*)0x7fff001fed00 = v2844;

    // 0x180e96b35: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t327;
    *(uint8_t*)0x7fff001fecfe = t328;
    *(uint8_t*)0x7fff001fecfd = t329;
    *(uint8_t*)0x7fff001fecfc = t330;
    *(uint8_t*)0x7fff001fecfb = t331;
    *(uint8_t*)0x7fff001fecfa = t332;
    *(uint8_t*)0x7fff001fecf9 = t333;
    *(uint64_t*)0x7fff001fecf8 = v2857;

    // 0x180e96b56: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2570f13398ee775;

    // 0x180e96b69: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2570f13398ee776;

    // 0x180e96b88: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t334;
    *(uint8_t*)0x7fff001fecf6 = t335;
    *(uint8_t*)0x7fff001fecf5 = t336;
    *(uint8_t*)0x7fff001fecf4 = t337;
    *(uint8_t*)0x7fff001fecf3 = t338;
    *(uint8_t*)0x7fff001fecf2 = t339;
    *(uint8_t*)0x7fff001fecf1 = t340;
    *(uint64_t*)0x7fff001fecf0 = v2923;

    // 0x180e96b97: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t341;
    *(uint8_t*)0x7fff001fecee = t342;
    *(uint8_t*)0x7fff001feced = t343;
    *(uint8_t*)0x7fff001fecec = t344;
    *(uint8_t*)0x7fff001feceb = t345;
    *(uint8_t*)0x7fff001fecea = t346;
    *(uint8_t*)0x7fff001fece9 = t347;
    *(uint64_t*)0x7fff001fece8 = v2936;

    // 0x180e96bae: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t348;
    *(uint8_t*)0x7fff001fece6 = t349;
    *(uint8_t*)0x7fff001fece5 = t350;
    *(uint8_t*)0x7fff001fece4 = t351;
    *(uint8_t*)0x7fff001fece3 = t352;
    *(uint8_t*)0x7fff001fece2 = t353;
    *(uint8_t*)0x7fff001fece1 = t354;
    *(uint64_t*)0x7fff001fece0 = v2951;

    // 0x180e96bbd: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t355;
    *(uint8_t*)0x7fff001fecde = t356;
    *(uint8_t*)0x7fff001fecdd = t357;
    *(uint8_t*)0x7fff001fecdc = t358;
    *(uint8_t*)0x7fff001fecdb = t359;
    *(uint8_t*)0x7fff001fecda = t360;
    *(uint8_t*)0x7fff001fecd9 = t361;
    *(uint64_t*)0x7fff001fecd8 = v2964;

    // 0x180e96bcc: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v2977;

    // 0x180e96bdb: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t362;
    *(uint8_t*)0x7fff001fecce = t363;
    *(uint8_t*)0x7fff001feccd = t364;
    *(uint8_t*)0x7fff001feccc = t365;
    *(uint8_t*)0x7fff001feccb = t366;
    *(uint8_t*)0x7fff001fecca = t367;
    *(uint8_t*)0x7fff001fecc9 = t368;
    *(uint64_t*)0x7fff001fecc8 = v2990;

    // 0x180e96bea: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t369;
    *(uint8_t*)0x7fff001fedbe = t370;
    *(uint8_t*)0x7fff001fedbd = t371;
    *(uint8_t*)0x7fff001fedbc = t372;
    *(uint8_t*)0x7fff001fedbb = t373;
    *(uint8_t*)0x7fff001fedba = t374;
    *(uint8_t*)0x7fff001fedb9 = t375;
    *(uint64_t*)0x7fff001fedb8 = v3003;

    // 0x180e96bf6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3016;

    // 0x180e96c05: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3029;

    // 0x180e96c14: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t376;
    *(uint8_t*)0x7fff001fecb6 = t377;
    *(uint8_t*)0x7fff001fecb5 = t378;
    *(uint8_t*)0x7fff001fecb4 = t379;
    *(uint8_t*)0x7fff001fecb3 = t380;
    *(uint8_t*)0x7fff001fecb2 = t381;
    *(uint8_t*)0x7fff001fecb1 = t382;
    *(uint64_t*)0x7fff001fecb0 = v3042;

    // 0x180e96c23: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3055;

    // 0x180e96c27: mov qword ptr [rax + r14], r14
    *(uint64_t*)0x7fff001feda0 = v2870;

    // 0x180e96c4a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180e96c64: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96c96: mov qword ptr [r11 + r10], r14
    *(uint64_t*)0x7fff001feda0 = v2870;

    // 0x180e96ca1: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180e96cb8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96cdb: mov qword ptr [r8 + r10], r14
    *(uint64_t*)0x7fff001feda0 = v2870;

    // 0x180e96ce8: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96cfe: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96d2f: mov word ptr [rax + r8], dx
    *(uint16_t*)0x7fff001feda0 = 0x1de9;

    // 0x180e96d5e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x180e96d72: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2870;

    // 0x180e96da6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xad0086567c17b6f8;

    // 0x180e96db3: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3622;

    // 0x180e96dfd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3711;

    // 0x180e96e2b: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3771;

    // 0x180e96e59: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3831;

    // 0x180e96f40: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180e96f65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x977478b02700defd;

    // 0x180e96f68: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180e96f78: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x977478b02700defe;

    // 0x180e96f7e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4174;

    // 0x180e97019: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4189;

    // 0x180e97067: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4438;

    // 0x180e97079: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x1e;
    *(uint8_t*)0x7fff001fed16 = 0xd8;
    *(uint8_t*)0x7fff001fed15 = 0x66;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0xa3;
    *(uint8_t*)0x7fff001fed12 = 0xd5;
    *(uint8_t*)0x7fff001fed11 = 0xbc;
    *(uint64_t*)0x7fff001fed10 = v4471;

    // 0x180e970ce: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9daf67ceeb369a15;

    // 0x180e970e3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4592;

    // 0x180e970fc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4609;

    // 0x180e97115: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4626;

    // 0x180e9712a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4641;

    // 0x180e9713f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4656;

    // 0x180e97154: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x180e9719a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4734;

    // 0x180e971e4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0xf3;
    *(uint8_t*)0x7fff001fed85 = 0xfc;
    *(uint8_t*)0x7fff001fed84 = 0x2a;
    *(uint8_t*)0x7fff001fed83 = 0x19;
    *(uint8_t*)0x7fff001fed82 = 0xbb;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4823;

    // 0x180e9722a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x44;
    *(uint8_t*)0x7fff001fed8d = 0xc0;
    *(uint8_t*)0x7fff001fed8c = 0x63;
    *(uint8_t*)0x7fff001fed8b = 0x14;
    *(uint8_t*)0x7fff001fed8a = 0xce;
    *(uint8_t*)0x7fff001fed89 = 0xbc;
    *(uint64_t*)0x7fff001fed88 = v4903;

    // 0x180e97239: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x180e97241: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x5a;
    *(uint8_t*)0x7fff001fedde = 0x27;
    *(uint8_t*)0x7fff001feddd = 0xdc;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0x58;
    *(uint8_t*)0x7fff001fedda = 0x99;
    *(uint8_t*)0x7fff001fedd9 = 0x34;
    *(uint64_t*)0x7fff001fedd8 = v2872;

    // 0x180e9724c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x180e97277: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4696;

    // 0x180e972b3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x3a;
    *(uint8_t*)0x7fff001fed96 = 0x16;
    *(uint8_t*)0x7fff001fed95 = 0xdc;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0xd4;
    *(uint8_t*)0x7fff001fed92 = 0xac;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v5080;

    // 0x180e972cc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5104;

    // 0x180e972ff: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xc1;
    *(uint8_t*)0x7fff001fed1e = 0xa9;
    *(uint8_t*)0x7fff001fed1d = 0xd8;
    *(uint8_t*)0x7fff001fed1c = 0x75;
    *(uint8_t*)0x7fff001fed1b = 0x4e;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0xf7;
    *(uint64_t*)0x7fff001fed18 = v5175;

    // 0x180e9738c: cmp r9, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x180e97392: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t384;
    *(uint8_t*)0x7fff001fee2d = t384;

    // 0x180e973ce: cmp r8, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x180e973d5: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t386;
    *(uint8_t*)0x7fff001fee2c = t386;

    // 0x180e97408: mov esi, r9d
    *(bytes<0>*)<sym> = t387;

    // 0x180e97418: cmp r8, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x180e97426: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t389;
    *(uint8_t*)0x7fff001fee2e = t389;

    // 0x180e974d9: movzx edx, sil
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x180e974e4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5726;

    // 0x180e9750c: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5639;

    // 0x180e97544: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e97577: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5906;

    // 0x180e97585: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x54;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0xb8;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v5935;

    // 0x180e9766f: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6203;

    // 0x180e976bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdd0319d33b077c00;

    // 0x180e976ef: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x65;
    *(uint8_t*)0x7fff001fed9d = 0x82;
    *(uint8_t*)0x7fff001fed9c = 0x77;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v6362;

    // 0x180e97726: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6428;

    // 0x180e9773d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x23;
    *(uint8_t*)0x7fff001fed7e = 0xa3;
    *(uint8_t*)0x7fff001fed7d = 0x7a;
    *(uint8_t*)0x7fff001fed7c = 0xbf;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v6476;

    // 0x180e9778c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6572;

    // 0x180e977aa: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0xa3;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0x78;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v6484;

    // 0x180e977ad: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6607;

    // 0x180e977f6: mov qword ptr [r8 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v6685;

    // 0x180e9780c: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6716;

    // 0x180e97855: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t399;
    *(uint8_t*)0x7fff001feebe = t400;
    *(uint8_t*)0x7fff001feebd = t401;
    *(uint8_t*)0x7fff001feebc = t402;
    *(uint8_t*)0x7fff001feebb = t403;
    *(uint8_t*)0x7fff001feeba = t404;
    *(uint8_t*)0x7fff001feeb9 = t405;
    *(uint64_t*)0x7fff001feeb8 = v6814;

    // 0x180e978b8: mov qword ptr [r8 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t406;
    *(uint8_t*)0x7fff001feec6 = t407;
    *(uint8_t*)0x7fff001feec5 = t408;
    *(uint8_t*)0x7fff001feec4 = t409;
    *(uint8_t*)0x7fff001feec3 = t410;
    *(uint8_t*)0x7fff001feec2 = t411;
    *(uint8_t*)0x7fff001feec1 = t412;
    *(uint64_t*)0x7fff001feec0 = v6940;

    // 0x180e97906: mov qword ptr [r8 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t413;
    *(uint8_t*)0x7fff001feee6 = t414;
    *(uint8_t*)0x7fff001feee5 = t415;
    *(uint8_t*)0x7fff001feee4 = t416;
    *(uint8_t*)0x7fff001feee3 = t417;
    *(uint8_t*)0x7fff001feee2 = t418;
    *(uint8_t*)0x7fff001feee1 = t419;
    *(uint64_t*)0x7fff001feee0 = v7027;

    // 0x180e97955: mov qword ptr [r8 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7127;

    // 0x180e97978: mov qword ptr [r8 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t420;
    *(uint8_t*)0x7fff001fef0e = t421;
    *(uint8_t*)0x7fff001fef0d = t422;
    *(uint8_t*)0x7fff001fef0c = t423;
    *(uint8_t*)0x7fff001fef0b = t424;
    *(uint8_t*)0x7fff001fef0a = t425;
    *(uint8_t*)0x7fff001fef09 = t426;
    *(uint64_t*)0x7fff001fef08 = v7158;

    // 0x180e979b7: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7245;

    // 0x180e979d6: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7280;

    // 0x180e979f8: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7317;

    // 0x180e97a14: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7352;

    // 0x180e97a77: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7478;

    // 0x180e97a7e: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7486;

    // 0x180e97a85: mov eax, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x180e97a99: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t428;
    *(uint8_t*)0x7fff001fefb6 = t429;
    *(uint8_t*)0x7fff001fefb5 = t430;
    *(uint8_t*)0x7fff001fefb4 = t431;
    *(uint8_t*)0x7fff001fefb3 = t432;
    *(uint8_t*)0x7fff001fefb2 = t433;
    *(uint8_t*)0x7fff001fefb1 = t434;
    *(uint64_t*)0x7fff001fefb0 = v7535;

    // 0x180e97ab8: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7570;

    // 0x180e97b48: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0x5e;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0x51;
    *(uint8_t*)0x7fff001fedea = 0xf5;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v7721;

    // 0x180e97bc5: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7878;

    // 0x180e97c08: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7953;

    // 0x180e97c36: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x6d;
    *(uint64_t*)0x7fff001fefe8 = v7996;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8203;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint128_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint8_t*)0x7fff001ff420 = 0x0;
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint128_t*)0x7fff001ff418 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff417 = v7579;
    *(uint8_t*)0x7fff001ff416 = v7580;
    *(uint8_t*)0x7fff001ff415 = v7581;
    *(uint8_t*)0x7fff001ff414 = v7582;
    *(uint8_t*)0x7fff001ff413 = v7583;
    *(uint8_t*)0x7fff001ff412 = v7584;
    *(uint8_t*)0x7fff001ff411 = v7585;
    *(uint8_t*)0x7fff001ff410 = v7586;
    *(uint8_t*)0x7fff001ff40f = v7544;
    *(uint8_t*)0x7fff001ff40e = v7545;
    *(uint8_t*)0x7fff001ff40d = v7546;
    *(uint8_t*)0x7fff001ff40c = v7547;
    *(uint8_t*)0x7fff001ff40b = v7548;
    *(uint8_t*)0x7fff001ff40a = v7549;
    *(uint8_t*)0x7fff001ff409 = v7550;
    *(uint128_t*)0x7fff001ff408 = v8289;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint8_t*)0x7fff001ff400 = 0x0;
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint128_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint8_t*)0x7fff001ff3f0 = 0x0;
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint128_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint8_t*)0x7fff001ff3e0 = 0x0;
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint128_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint8_t*)0x7fff001ff3d0 = 0x0;
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint128_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint8_t*)0x7fff001ff3c0 = 0x0;
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint128_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint8_t*)0x7fff001ff3b0 = 0x0;
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint128_t*)0x7fff001ff3a8 = 0x0;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint8_t*)0x7fff001ff3a0 = 0x0;
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint128_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint8_t*)0x7fff001ff390 = 0x0;
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint128_t*)0x7fff001ff388 = 0x0;
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint8_t*)0x7fff001ff380 = 0x0;
    *(uint8_t*)0x7fff001ff37f = 0x0;
    *(uint8_t*)0x7fff001ff37e = 0x0;
    *(uint8_t*)0x7fff001ff37d = 0x0;
    *(uint8_t*)0x7fff001ff37c = 0x0;
    *(uint8_t*)0x7fff001ff37b = 0x0;
    *(uint8_t*)0x7fff001ff37a = 0x0;
    *(uint8_t*)0x7fff001ff379 = 0x0;
    *(uint128_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t436;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff367 = v7167;
    *(uint8_t*)0x7fff001ff366 = v7168;
    *(uint8_t*)0x7fff001ff365 = v7169;
    *(uint8_t*)0x7fff001ff364 = v7170;
    *(uint8_t*)0x7fff001ff363 = v7171;
    *(uint8_t*)0x7fff001ff362 = v7172;
    *(uint8_t*)0x7fff001ff361 = v7173;
    *(uint8_t*)0x7fff001ff35f = v2401;
    *(uint8_t*)0x7fff001ff35e = v2402;
    *(uint8_t*)0x7fff001ff35d = v2403;
    *(uint8_t*)0x7fff001ff35c = v2404;
    *(uint8_t*)0x7fff001ff35b = v2405;
    *(uint8_t*)0x7fff001ff35a = v2406;
    *(uint8_t*)0x7fff001ff359 = v2407;
    *(uint128_t*)0x7fff001ff358 = v8620;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint8_t*)0x7fff001ff350 = 0x0;
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint128_t*)0x7fff001ff348 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t437;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff347 = v2365;
    *(uint8_t*)0x7fff001ff346 = v2366;
    *(uint8_t*)0x7fff001ff345 = v2367;
    *(uint8_t*)0x7fff001ff344 = v2368;
    *(uint8_t*)0x7fff001ff343 = v2369;
    *(uint8_t*)0x7fff001ff342 = v2370;
    *(uint8_t*)0x7fff001ff341 = v2371;
    *(uint8_t*)0x7fff001ff340 = v2372;
    *(uint8_t*)0x7fff001ff33f = v7036;
    *(uint8_t*)0x7fff001ff33e = v7037;
    *(uint8_t*)0x7fff001ff33d = v7038;
    *(uint8_t*)0x7fff001ff33c = v7039;
    *(uint8_t*)0x7fff001ff33b = v7040;
    *(uint8_t*)0x7fff001ff33a = v7041;
    *(uint8_t*)0x7fff001ff339 = v7042;
    *(uint128_t*)0x7fff001ff338 = v8681;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t438;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff327 = v2316;
    *(uint8_t*)0x7fff001ff326 = v2317;
    *(uint8_t*)0x7fff001ff325 = v2318;
    *(uint8_t*)0x7fff001ff324 = v2319;
    *(uint8_t*)0x7fff001ff323 = v2320;
    *(uint8_t*)0x7fff001ff322 = v2321;
    *(uint8_t*)0x7fff001ff321 = v2322;
    *(uint8_t*)0x7fff001ff320 = v2323;
    *(uint8_t*)0x7fff001ff31f = v6949;
    *(uint8_t*)0x7fff001ff31e = v6950;
    *(uint8_t*)0x7fff001ff31d = v6951;
    *(uint8_t*)0x7fff001ff31c = v6952;
    *(uint8_t*)0x7fff001ff31b = v6953;
    *(uint8_t*)0x7fff001ff31a = v6954;
    *(uint8_t*)0x7fff001ff319 = v6955;
    *(uint128_t*)0x7fff001ff318 = v8742;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t439;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff317 = v6823;
    *(uint8_t*)0x7fff001ff316 = v6824;
    *(uint8_t*)0x7fff001ff315 = v6825;
    *(uint8_t*)0x7fff001ff314 = v6826;
    *(uint8_t*)0x7fff001ff313 = v6827;
    *(uint8_t*)0x7fff001ff312 = v6828;
    *(uint8_t*)0x7fff001ff311 = v6829;
    *(uint8_t*)0x7fff001ff30f = v2275;
    *(uint8_t*)0x7fff001ff30e = v2276;
    *(uint8_t*)0x7fff001ff30d = v2277;
    *(uint8_t*)0x7fff001ff30c = v2278;
    *(uint8_t*)0x7fff001ff30b = v2279;
    *(uint8_t*)0x7fff001ff30a = v2280;
    *(uint8_t*)0x7fff001ff309 = v2281;
    *(uint128_t*)0x7fff001ff308 = v8773;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x1;
    *(uint8_t*)0x7fff001ff2eb = 0x7f;
    *(uint8_t*)0x7fff001ff2ea = 0xff;
    *(uint8_t*)0x7fff001ff2e9 = 0xb6;
    *(uint128_t*)0x7fff001ff2e8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t440;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v6694;
    *(uint8_t*)0x7fff001ff2d6 = v6695;
    *(uint8_t*)0x7fff001ff2d5 = v6696;
    *(uint8_t*)0x7fff001ff2d4 = v6697;
    *(uint8_t*)0x7fff001ff2d3 = v6698;
    *(uint8_t*)0x7fff001ff2d2 = v6699;
    *(uint8_t*)0x7fff001ff2d1 = v6700;
    *(uint8_t*)0x7fff001ff2cf = v2146;
    *(uint8_t*)0x7fff001ff2ce = v2147;
    *(uint8_t*)0x7fff001ff2cd = v2148;
    *(uint8_t*)0x7fff001ff2cc = v2149;
    *(uint8_t*)0x7fff001ff2cb = v2150;
    *(uint8_t*)0x7fff001ff2ca = v2151;
    *(uint8_t*)0x7fff001ff2c9 = v2152;
    *(uint128_t*)0x7fff001ff2c8 = v8894;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x2;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x23a37abf1a78fe16;

    // 0x180c67faf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff298 = v9039;

    // 0x180c67fc0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff438 = v9060;

    // 0x1812cf3bf: push rbp
    *(uint8_t*)0x7fff001ff287 = t441;
    *(uint8_t*)0x7fff001ff286 = t442;
    *(uint8_t*)0x7fff001ff285 = t443;
    *(uint8_t*)0x7fff001ff284 = t444;
    *(uint8_t*)0x7fff001ff283 = t445;
    *(uint8_t*)0x7fff001ff282 = t446;
    *(uint8_t*)0x7fff001ff281 = t447;
    *(uint64_t*)0x7fff001ff280 = v8199;

    // 0x1812cf3f9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x7f;
    *(uint8_t*)0x7fff001ff1ec = 0xff;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x1f;
    *(uint8_t*)0x7fff001ff1e9 = 0xf0;
    *(uint64_t*)0x7fff001ff1e8 = v9121;

    // 0x1812cf41f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x71609afa737a4f9a;

    // 0x1812cf435: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc49bfe64ca7e5ab2;

    // 0x1812cf445: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc49bfe64ca7e5ab1;

    // 0x1812cf451: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint64_t*)0x7fff001ff1f0 = v9229;

    // 0x1812cf492: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001ff270 = v9307;

    // 0x1812cf599: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe0f8e17aaafd16f;

    // 0x1812cf64f: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v9830;

    // 0x1812cf6ab: cmp r11, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x1812cf6d7: movzx eax, al
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1812cf6da: and r10d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1812cf6dd: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001ff20f = t452;
    *(uint8_t*)0x7fff001ff20e = t453;
    *(uint8_t*)0x7fff001ff20d = t454;
    *(uint8_t*)0x7fff001ff20c = t455;
    *(uint8_t*)0x7fff001ff20b = t456;
    *(uint8_t*)0x7fff001ff20a = t457;
    *(uint8_t*)0x7fff001ff209 = t458;
    *(uint64_t*)0x7fff001ff208 = v10000;

    // 0x1812cf6eb: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001ff207 = t459;
    *(uint8_t*)0x7fff001ff206 = t460;
    *(uint8_t*)0x7fff001ff205 = t461;
    *(uint8_t*)0x7fff001ff204 = t462;
    *(uint8_t*)0x7fff001ff203 = t463;
    *(uint8_t*)0x7fff001ff202 = t464;
    *(uint8_t*)0x7fff001ff201 = t465;
    *(uint64_t*)0x7fff001ff200 = v10029;

    // 0x1812cf7c4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001ff21f = t466;
    *(uint8_t*)0x7fff001ff21e = t467;
    *(uint8_t*)0x7fff001ff21d = t468;
    *(uint8_t*)0x7fff001ff21c = t469;
    *(uint8_t*)0x7fff001ff21b = t470;
    *(uint8_t*)0x7fff001ff21a = t471;
    *(uint8_t*)0x7fff001ff219 = t472;
    *(uint64_t*)0x7fff001ff218 = v10148;

    // 0x1812cf820: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001ff268 = v10388;

    // 0x1812cf859: and r14d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1812cf85c: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001ff227 = t474;
    *(uint8_t*)0x7fff001ff226 = t475;
    *(uint8_t*)0x7fff001ff225 = t476;
    *(uint8_t*)0x7fff001ff224 = t477;
    *(uint8_t*)0x7fff001ff223 = t478;
    *(uint8_t*)0x7fff001ff222 = t479;
    *(uint8_t*)0x7fff001ff221 = t480;
    *(uint64_t*)0x7fff001ff220 = v10464;

    // 0x1812cf86a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001ff217 = t481;
    *(uint8_t*)0x7fff001ff216 = t482;
    *(uint8_t*)0x7fff001ff215 = t483;
    *(uint8_t*)0x7fff001ff214 = t484;
    *(uint8_t*)0x7fff001ff213 = t485;
    *(uint8_t*)0x7fff001ff212 = t486;
    *(uint8_t*)0x7fff001ff211 = t487;
    *(uint64_t*)0x7fff001ff210 = v10493;

    // 0x1812cf877: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001ff267 = t488;
    *(uint8_t*)0x7fff001ff266 = t489;
    *(uint8_t*)0x7fff001ff265 = t490;
    *(uint8_t*)0x7fff001ff264 = t491;
    *(uint8_t*)0x7fff001ff263 = t492;
    *(uint8_t*)0x7fff001ff262 = t493;
    *(uint8_t*)0x7fff001ff261 = t494;
    *(uint64_t*)0x7fff001ff260 = v10131;

    // 0x1812cf881: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001ff27f = t495;
    *(uint8_t*)0x7fff001ff27e = t496;
    *(uint8_t*)0x7fff001ff27d = t497;
    *(uint8_t*)0x7fff001ff27c = t498;
    *(uint8_t*)0x7fff001ff27b = t499;
    *(uint8_t*)0x7fff001ff27a = t500;
    *(uint8_t*)0x7fff001ff279 = t501;
    *(uint64_t*)0x7fff001ff278 = v10405;

    // 0x1812cf8a0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x134c30c17dcd786a;

    // 0x1812cf8a6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001ff25f = 0xd1;
    *(uint8_t*)0x7fff001ff25e = 0x5e;
    *(uint8_t*)0x7fff001ff25d = 0x5a;
    *(uint8_t*)0x7fff001ff25c = 0x29;
    *(uint8_t*)0x7fff001ff25b = 0x54;
    *(uint8_t*)0x7fff001ff25a = 0x9b;
    *(uint8_t*)0x7fff001ff259 = 0x1;
    *(uint64_t*)0x7fff001ff258 = v10367;

    // 0x1812cf978: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint64_t*)0x7fff001ff230 = v10810;

    // 0x1812cf9c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x33bca95c8e79e8a5;

    // 0x1812cf9ce: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001ff257 = 0x38;
    *(uint8_t*)0x7fff001ff256 = 0x92;
    *(uint8_t*)0x7fff001ff255 = 0x5e;
    *(uint8_t*)0x7fff001ff254 = 0xb9;
    *(uint8_t*)0x7fff001ff253 = 0xb0;
    *(uint8_t*)0x7fff001ff252 = 0x13;
    *(uint8_t*)0x7fff001ff251 = 0xdf;
    *(uint64_t*)0x7fff001ff250 = v10920;

    // 0x1812cf9da: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x1;
    *(uint8_t*)0x7fff001ff22b = 0x7f;
    *(uint8_t*)0x7fff001ff22a = 0xff;
    *(uint8_t*)0x7fff001ff229 = 0xb6;
    *(uint64_t*)0x7fff001ff228 = v10935;

    // 0x1812cf9e9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff247 = t502;
    *(uint8_t*)0x7fff001ff246 = t503;
    *(uint8_t*)0x7fff001ff245 = t504;
    *(uint8_t*)0x7fff001ff244 = t505;
    *(uint8_t*)0x7fff001ff243 = t506;
    *(uint8_t*)0x7fff001ff242 = t507;
    *(uint8_t*)0x7fff001ff241 = t508;
    *(uint64_t*)0x7fff001ff240 = v10950;

    // 0x1812cf9f4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff23f = t509;
    *(uint8_t*)0x7fff001ff23e = t510;
    *(uint8_t*)0x7fff001ff23d = t511;
    *(uint8_t*)0x7fff001ff23c = t512;
    *(uint8_t*)0x7fff001ff23b = t513;
    *(uint8_t*)0x7fff001ff23a = t514;
    *(uint8_t*)0x7fff001ff239 = t515;
    *(uint64_t*)0x7fff001ff238 = v10963;

    // 0x1812cf9ff: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint64_t*)0x7fff001ff248 = v10976;

    // 0x1812cfa1c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint64_t*)0x7fff001ff270 = v10995;

    // 0x1812cfa8e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001ff27f = t516;
    *(uint8_t*)0x7fff001ff27e = t517;
    *(uint8_t*)0x7fff001ff27d = t518;
    *(uint8_t*)0x7fff001ff27c = t519;
    *(uint8_t*)0x7fff001ff27b = t520;
    *(uint8_t*)0x7fff001ff27a = t521;
    *(uint8_t*)0x7fff001ff279 = t522;
    *(uint64_t*)0x7fff001ff278 = v11147;

    // 0x1812cfae0: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001ff26f = t523;
    *(uint8_t*)0x7fff001ff26e = t524;
    *(uint8_t*)0x7fff001ff26d = t525;
    *(uint8_t*)0x7fff001ff26c = t526;
    *(uint8_t*)0x7fff001ff26b = t527;
    *(uint8_t*)0x7fff001ff26a = t528;
    *(uint8_t*)0x7fff001ff269 = t529;
    *(uint64_t*)0x7fff001ff268 = v11231;

    // 0x1812cfaff: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001ff29f = t530;
    *(uint8_t*)0x7fff001ff29e = t531;
    *(uint8_t*)0x7fff001ff29d = t532;
    *(uint8_t*)0x7fff001ff29c = t533;
    *(uint8_t*)0x7fff001ff29b = t534;
    *(uint8_t*)0x7fff001ff29a = t535;
    *(uint8_t*)0x7fff001ff299 = t536;
    *(uint64_t*)0x7fff001ff298 = v11155;

    // 0x1812cfb02: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001ff2d7 = t537;
    *(uint8_t*)0x7fff001ff2d6 = t538;
    *(uint8_t*)0x7fff001ff2d5 = t539;
    *(uint8_t*)0x7fff001ff2d4 = t540;
    *(uint8_t*)0x7fff001ff2d3 = t541;
    *(uint8_t*)0x7fff001ff2d2 = t542;
    *(uint8_t*)0x7fff001ff2d1 = t543;
    *(uint64_t*)0x7fff001ff2d0 = v11285;

    // 0x1812cfb37: mov qword ptr [r11 + 0x78], r9
    *(uint8_t*)0x7fff001ff317 = t544;
    *(uint8_t*)0x7fff001ff316 = t545;
    *(uint8_t*)0x7fff001ff315 = t546;
    *(uint8_t*)0x7fff001ff314 = t547;
    *(uint8_t*)0x7fff001ff313 = t548;
    *(uint8_t*)0x7fff001ff312 = t549;
    *(uint8_t*)0x7fff001ff311 = t550;
    *(uint64_t*)0x7fff001ff310 = v11365;

    // 0x1812cfb4d: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001ff31f = t551;
    *(uint8_t*)0x7fff001ff31e = t552;
    *(uint8_t*)0x7fff001ff31d = t553;
    *(uint8_t*)0x7fff001ff31c = t554;
    *(uint8_t*)0x7fff001ff31b = t555;
    *(uint8_t*)0x7fff001ff31a = t556;
    *(uint8_t*)0x7fff001ff319 = t557;
    *(uint64_t*)0x7fff001ff318 = v11400;

    // 0x1812cfb65: mov qword ptr [r11 + 0xa0], r10
    *(uint8_t*)0x7fff001ff33f = t558;
    *(uint8_t*)0x7fff001ff33e = t559;
    *(uint8_t*)0x7fff001ff33d = t560;
    *(uint8_t*)0x7fff001ff33c = t561;
    *(uint8_t*)0x7fff001ff33b = t562;
    *(uint8_t*)0x7fff001ff33a = t563;
    *(uint8_t*)0x7fff001ff339 = t564;
    *(uint64_t*)0x7fff001ff338 = v11440;

    // 0x1812cfb9d: mov qword ptr [r11 + 0xc8], rdi
    *(uint8_t*)0x7fff001ff367 = t565;
    *(uint8_t*)0x7fff001ff366 = t566;
    *(uint8_t*)0x7fff001ff365 = t567;
    *(uint8_t*)0x7fff001ff364 = t568;
    *(uint8_t*)0x7fff001ff363 = t569;
    *(uint8_t*)0x7fff001ff362 = t570;
    *(uint8_t*)0x7fff001ff361 = t571;
    *(uint64_t*)0x7fff001ff360 = v11511;

    // 0x1812cfbda: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001ff437 = t572;
    *(uint8_t*)0x7fff001ff436 = t573;
    *(uint8_t*)0x7fff001ff435 = t574;
    *(uint8_t*)0x7fff001ff434 = t575;
    *(uint8_t*)0x7fff001ff433 = t576;
    *(uint8_t*)0x7fff001ff432 = t577;
    *(uint8_t*)0x7fff001ff431 = t578;
    *(uint64_t*)0x7fff001ff430 = v11578;

    // 0x1812cfc0a: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff43f = t579;
    *(uint8_t*)0x7fff001ff43e = t580;
    *(uint8_t*)0x7fff001ff43d = t581;
    *(uint8_t*)0x7fff001ff43c = t582;
    *(uint8_t*)0x7fff001ff43b = t583;
    *(uint8_t*)0x7fff001ff43a = t584;
    *(uint8_t*)0x7fff001ff439 = t585;
    *(uint64_t*)0x7fff001ff438 = v11631;

    // 0x1803b16a9: call 0x180390039
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x1;
    *(uint8_t*)0x7fff001ff293 = 0x80;
    *(uint8_t*)0x7fff001ff292 = 0x3b;
    *(uint8_t*)0x7fff001ff291 = 0x16;
    *(uint64_t*)0x7fff001ff290 = 0x1803b16ae;
```
