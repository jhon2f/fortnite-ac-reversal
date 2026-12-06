# Devirtualized pseudocode — chain driver_1403c87c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c87c0` |
| seed | `0xed7060d5641919bd` |
| insns_emulated | `4000` |
| expected_insns | `1493` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095d72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1413 |
| raw mem_writes | 6236 |
| stmts after lifting | 7649 |
| constant-only writes before fold | 6570 |
| constant-only writes after fold  | 6570 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 5815 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x1f806f20e5
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095d74
```

## CSE common sub-expressions

```
    t1 = (v3474 + v3170)
    t2 = (v3500 - v3481)
    t3 = (v3209 + v3502)
    t4 = (v4235 - v4237)
    t5 = (v4239 - v4226)
    t6 = (v4255 + v4247)
    t7 = (v4339 - v4237)
    t8 = (v4363 + v4355)
    t9 = (v4280 + v4237)
   t10 = (v4524 >> 0x22)
   t11 = (v4522 + v4533)
   t12 = (v4535 & v4537)
   t13 = zext<?>(v4554)
   t14 = zext<?>(v4557)
   t15 = (v4539 + v4464)
   t16 = (v4558 << 0x22)
   t17 = (v4566 + v4574)
   t18 = (v4581 - v4455)
   t19 = (v4849 + v4851)
   t20 = (v4853 & v4720)
   t21 = zext<?>(v4870)
   t22 = (v4871 << 0x22)
   t23 = (v4879 | v4855)
   t24 = (v5082 - v4886)
   t25 = (v4886 - v5092)
   t26 = (v5204 + v5094)
   t27 = (v5220 ^ v5218)
   t28 = (v5222 * v5218)
   t29 = (v5233 >> 0x3c)
   t30 = (v5242 >> 0x20)
   t31 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t32 = (v5260 ^ v5258)
   t33 = (v5262 * v5258)
   t34 = (v5273 >> 0x3c)
   t35 = (v5282 >> 0x20)
   t36 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
   t37 = (v5251 ^ v5229)
   t38 = (v5298 * v5218)
   t39 = (v5291 ^ v5269)
   t40 = (v5309 * v5258)
   t41 = (v5322 ^ v5320)
   t42 = (v5324 * v5320)
   t43 = (v5335 >> 0x3c)
   t44 = (v5344 >> 0x20)
   t45 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t46 = (v5353 ^ v5331)
   t47 = (v5360 * v5320)
   t48 = (v5367 ^ v5316)
   t49 = (v5380 ^ v5378)
   t50 = (v5382 * v5378)
   t51 = (v5393 >> 0x3c)
   t52 = (v5402 >> 0x20)
   t53 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
   t54 = (v5418 ^ v5371)
   t55 = (v5411 ^ v5389)
   t56 = (v5427 * v5378)
   t57 = (v5434 ^ v5316)
   t58 = (v5445 ^ v5438)
   t59 = (v5305 ^ v5316)
   t60 = (v5513 + v5495)
   t61 = (v5447 | v5420)
   t62 = concat(0x0, ((v5535 == 1) ? 0x1 : 0x0))
   t63 = (v5541 ^ v5539)
   t64 = (v5543 * v5539)
   t65 = (v5554 >> 0x3c)
   t66 = (v5563 >> 0x20)
   t67 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t68 = (v5572 ^ v5550)
   t69 = (v5579 * v5539)
   t70 = (v5586 ^ v5316)
   t71 = concat(0x0, ((v5612 == 1) ? 0x1 : 0x0))
   t72 = (v5618 ^ v5616)
   t73 = (v5620 * v5616)
   t74 = (v5631 >> 0x3c)
   t75 = (v5640 >> 0x20)
   t76 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t77 = zext<?>(v5656)
   t78 = (v5649 ^ v5627)
   t79 = (v5675 * v5616)
   t80 = (v5688 ^ v5686)
   t81 = (v5690 * v5686)
   t82 = (v5701 >> 0x3c)
   t83 = (v5710 >> 0x20)
   t84 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t85 = (v5719 ^ v5697)
   t86 = (v5726 * v5686)
   t87 = (v5682 ^ v5733)
   t88 = (v5744 ^ v5737)
   t89 = (v5755 ^ v5753)
   t90 = (v5757 * v5753)
   t91 = (v5768 >> 0x3c)
   t92 = (v5777 >> 0x20)
   t93 = (v5779 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
   t94 = (v5786 ^ v5764)
   t95 = (v5793 * v5753)
   t96 = (v5800 ^ v5733)
   t97 = (v5813 ^ v5811)
   t98 = (v5815 * v5811)
   t99 = (v5826 >> 0x3c)
  t100 = (v5835 >> 0x20)
  t101 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
  t102 = (v5851 ^ v5804)
  t103 = (v5853 | v5746)
  t104 = (v5844 ^ v5822)
  t105 = (v5867 * v5811)
  t106 = (v5874 ^ v5733)
  t107 = (v5885 ^ v5878)
  t108 = (v5515 * v5657)
  t109 = (v5933 - v5894)
  t110 = (v5887 | v5860)
  t111 = concat(0x0, ((v5952 == 1) ? 0x1 : 0x0))
  t112 = (v5980 ^ v5978)
  t113 = (v5982 * v5978)
  t114 = (v5993 >> 0x3c)
  t115 = (v6002 >> 0x20)
  t116 = (v6004 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
  t117 = (v6011 ^ v5989)
  t118 = (v6018 * v5978)
  t119 = (v6025 ^ v5733)
  t120 = (v6029 - v6036)
  t121 = (v6052 + v6044)
  t122 = (v6092 - v6066)
  t123 = (v6134 - v6132)
  t124 = (v6156 - v6148)
  t125 = (v6170 ^ v6166)
  t126 = (v6172 * v6166)
  t127 = (v6183 >> 0x3c)
  t128 = (v6192 >> 0x20)
  t129 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t130 = (v6210 ^ v6208)
  t131 = (v6214 * v6208)
  t132 = (v6225 >> 0x3c)
  t133 = (v6234 >> 0x20)
  t134 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
  t135 = (v6201 ^ v6179)
  t136 = (v6250 * v6166)
  t137 = (v6243 ^ v6221)
  t138 = (v6261 * v6208)
  t139 = (v6257 ^ v6268)
  t140 = (v6279 ^ v6272)
  t141 = (v6290 ^ v6288)
  t142 = (v6292 * v6288)
  t143 = (v6303 >> 0x3c)
  t144 = (v6312 >> 0x20)
  t145 = (v6314 >> (zext<64>(extract<7:0>(v6305)) & 0x3f))
  t146 = (v6321 ^ v6299)
  t147 = (v6328 * v6288)
  t148 = (v6335 ^ v6268)
  t149 = (v6346 ^ v6339)
  t150 = (v6357 ^ v6355)
  t151 = (v6359 * v6355)
  t152 = (v6370 >> 0x3c)
  t153 = (v6379 >> 0x20)
  t154 = (v6381 >> (zext<64>(extract<7:0>(v6372)) & 0x3f))
  t155 = (v6348 | v6281)
  t156 = (v6388 ^ v6366)
  t157 = (v6402 * v6355)
  t158 = (v6409 ^ v6268)
  t159 = (v6420 ^ v6413)
  t160 = (v6422 | v6395)
  t161 = concat(0x0, ((v6464 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6470)
  t163 = (v6569 - v6066)
  t164 = (v6603 + v6595)
  t165 = (v6066 + v2803)
  t166 = (v6645 + v6637)
  t167 = (v7614 - v7581)
  t168 = (v8008 + v3481)
  t169 = (v8018 * v8020)
  t170 = (v8020 + v8026)
  t171 = (v8022 + v8026)
  t172 = (v8246 * v8237)
  t173 = (v8254 + v7581)
  t174 = (v8237 * v3521)
  t175 = (v8277 + v8010)
  t176 = (v8891 - v8884)
  t177 = (v9210 * v3144)
  t178 = (v9212 - v8909)
  t179 = (v9477 * v9479)
  t180 = concat(extract<63:8>(v9489), 0x0)
  t181 = concat(extract<63:8>(v9489), v3906)
  t182 = (v9737 - v9753)
  t183 = (v9755 + v9746)
  t184 = (v9790 & 0xffffffffffffff00)
  t185 = (v9799 | v9792)
  t186 = (v9810 * v9801)
  t187 = (v9753 * v9808)
  t188 = -(v9822)
  t189 = (v9812 - v9822)
  t190 = (v10038 - v10040)
  t191 = (v10050 - v10040)
  t192 = (v10040 + v10022)
  t193 = (v10213 + v10205)
  t194 = (v10235 + v10227)
  t195 = (v10264 * v10266)
  t196 = (v10272 * v10266)
  t197 = (v10278 + v10274)
  t198 = (v10300 + v10292)
  t199 = (v10322 + v10314)
  t200 = (v10344 + v10336)
  t201 = (v10366 + v10358)
  t202 = (v10268 + v3131)
  t203 = (v10428 + v10420)
  t204 = (v10430 + v9598)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v2990)
  t290 = extract<55:48>(v2990)
  t291 = extract<47:40>(v2990)
  t292 = extract<39:32>(v2990)
  t293 = extract<31:24>(v2990)
  t294 = extract<23:16>(v2990)
  t295 = extract<15:8>(v2990)
  t296 = extract<63:56>(v3079)
  t297 = extract<55:48>(v3079)
  t298 = extract<47:40>(v3079)
  t299 = extract<39:32>(v3079)
  t300 = extract<31:24>(v3079)
  t301 = extract<23:16>(v3079)
  t302 = extract<15:8>(v3079)
  t303 = extract<63:56>(v3105)
  t304 = extract<55:48>(v3105)
  t305 = extract<47:40>(v3105)
  t306 = extract<39:32>(v3105)
  t307 = extract<31:24>(v3105)
  t308 = extract<23:16>(v3105)
  t309 = extract<15:8>(v3105)
  t310 = extract<63:56>(v3144)
  t311 = extract<55:48>(v3144)
  t312 = extract<47:40>(v3144)
  t313 = extract<39:32>(v3144)
  t314 = extract<31:24>(v3144)
  t315 = extract<23:16>(v3144)
  t316 = extract<15:8>(v3144)
  t317 = extract<63:56>(v3157)
  t318 = extract<55:48>(v3157)
  t319 = extract<47:40>(v3157)
  t320 = extract<39:32>(v3157)
  t321 = extract<31:24>(v3157)
  t322 = extract<23:16>(v3157)
  t323 = extract<15:8>(v3157)
  t324 = extract<63:56>(v3170)
  t325 = extract<55:48>(v3170)
  t326 = extract<47:40>(v3170)
  t327 = extract<39:32>(v3170)
  t328 = extract<31:24>(v3170)
  t329 = extract<23:16>(v3170)
  t330 = extract<15:8>(v3170)
  t331 = extract<63:56>(v3183)
  t332 = extract<55:48>(v3183)
  t333 = extract<47:40>(v3183)
  t334 = extract<39:32>(v3183)
  t335 = extract<31:24>(v3183)
  t336 = extract<23:16>(v3183)
  t337 = extract<15:8>(v3183)
  t338 = extract<63:56>(v3196)
  t339 = extract<55:48>(v3196)
  t340 = extract<47:40>(v3196)
  t341 = extract<39:32>(v3196)
  t342 = extract<31:24>(v3196)
  t343 = extract<23:16>(v3196)
  t344 = extract<15:8>(v3196)
  t345 = extract<63:56>(v3481)
  t346 = extract<55:48>(v3481)
  t347 = extract<47:40>(v3481)
  t348 = extract<39:32>(v3481)
  t349 = extract<31:24>(v3481)
  t350 = extract<23:16>(v3481)
  t351 = extract<15:8>(v3481)
  t352 = extract<63:56>(v3502)
  t353 = extract<55:48>(v3502)
  t354 = extract<47:40>(v3502)
  t355 = extract<39:32>(v3502)
  t356 = extract<31:24>(v3502)
  t357 = extract<23:16>(v3502)
  t358 = extract<15:8>(v3502)
  t359 = extract<63:56>(v3521)
  t360 = extract<55:48>(v3521)
  t361 = extract<47:40>(v3521)
  t362 = extract<39:32>(v3521)
  t363 = extract<31:24>(v3521)
  t364 = extract<23:16>(v3521)
  t365 = extract<15:8>(v3521)
  t366 = extract<63:56>(v4395)
  t367 = extract<55:48>(v4395)
  t368 = extract<47:40>(v4395)
  t369 = extract<39:32>(v4395)
  t370 = extract<31:24>(v4395)
  t371 = extract<23:16>(v4395)
  t372 = extract<15:8>(v4395)
  t373 = (v4539 - v4533)
  t374 = extract<31:0>(v4526)
  t375 = (v4554 + zext<?>(v4548))
  t376 = (v4855 - v4849)
  t377 = (extract<31:0>(v4526) + zext<?>(v4864))
  t378 = extract<63:56>(v5495)
  t379 = extract<55:48>(v5495)
  t380 = extract<47:40>(v5495)
  t381 = extract<39:32>(v5495)
  t382 = extract<31:24>(v5495)
  t383 = extract<23:16>(v5495)
  t384 = extract<15:8>(v5495)
  t385 = (v5590 - v5597)
  t386 = (extract<31:0>(v5614) & extract<31:0>(v5537))
  t387 = extract<63:56>(v5657)
  t388 = extract<55:48>(v5657)
  t389 = extract<47:40>(v5657)
  t390 = extract<39:32>(v5657)
  t391 = extract<31:24>(v5656)
  t392 = extract<23:16>(v5656)
  t393 = extract<15:8>(v5656)
  t394 = (extract<31:0>(v6468) | 0x1)
  t395 = extract<63:56>(v6659)
  t396 = extract<55:48>(v6659)
  t397 = extract<47:40>(v6659)
  t398 = extract<39:32>(v6659)
  t399 = extract<31:24>(v6659)
  t400 = extract<23:16>(v6659)
  t401 = extract<15:8>(v6659)
  t402 = extract<63:56>(v8175)
  t403 = extract<55:48>(v8175)
  t404 = extract<47:40>(v8175)
  t405 = extract<39:32>(v8175)
  t406 = extract<31:24>(v8175)
  t407 = extract<23:16>(v8175)
  t408 = extract<15:8>(v8175)
  t409 = extract<63:56>(v8258)
  t410 = extract<55:48>(v8258)
  t411 = extract<47:40>(v8258)
  t412 = extract<39:32>(v8258)
  t413 = extract<31:24>(v8258)
  t414 = extract<23:16>(v8258)
  t415 = extract<15:8>(v8258)
  t416 = extract<63:56>(v8281)
  t417 = extract<55:48>(v8281)
  t418 = extract<47:40>(v8281)
  t419 = extract<39:32>(v8281)
  t420 = extract<31:24>(v8281)
  t421 = extract<23:16>(v8281)
  t422 = extract<15:8>(v8281)
  t423 = extract<63:56>(v9598)
  t424 = extract<55:48>(v9598)
  t425 = extract<47:40>(v9598)
  t426 = extract<39:32>(v9598)
  t427 = extract<31:24>(v9598)
  t428 = extract<23:16>(v9598)
  t429 = extract<15:8>(v9598)
  t430 = extract<63:56>(v9622)
  t431 = extract<55:48>(v9622)
  t432 = extract<47:40>(v9622)
  t433 = extract<39:32>(v9622)
  t434 = extract<31:24>(v9622)
  t435 = extract<23:16>(v9622)
  t436 = extract<15:8>(v9622)
  t437 = extract<63:56>(v9635)
  t438 = extract<55:48>(v9635)
  t439 = extract<47:40>(v9635)
  t440 = extract<39:32>(v9635)
  t441 = extract<31:24>(v9635)
  t442 = extract<23:16>(v9635)
  t443 = extract<15:8>(v9635)
  t444 = extract<63:56>(v9648)
  t445 = extract<55:48>(v9648)
  t446 = extract<47:40>(v9648)
  t447 = extract<39:32>(v9648)
  t448 = extract<31:24>(v9648)
  t449 = extract<23:16>(v9648)
  t450 = extract<15:8>(v9648)
  t451 = extract<63:56>(v9497)
  t452 = extract<55:48>(v9497)
  t453 = extract<47:40>(v9497)
  t454 = extract<39:32>(v9497)
  t455 = extract<31:24>(v9497)
  t456 = extract<23:16>(v9497)
  t457 = extract<15:8>(v9497)
  t458 = extract<63:56>(v9489)
  t459 = extract<55:48>(v9489)
  t460 = extract<47:40>(v9489)
  t461 = extract<39:32>(v9489)
  t462 = extract<31:24>(v9489)
  t463 = extract<23:16>(v9489)
  t464 = extract<15:8>(v9489)
  t465 = extract<63:56>(v9914)
  t466 = extract<55:48>(v9914)
  t467 = extract<47:40>(v9914)
  t468 = extract<39:32>(v9914)
  t469 = extract<31:24>(v9914)
  t470 = extract<23:16>(v9914)
  t471 = extract<15:8>(v9914)
  t472 = extract<63:56>(v10245)
  t473 = extract<55:48>(v10245)
  t474 = extract<47:40>(v10245)
  t475 = extract<39:32>(v10245)
  t476 = extract<31:24>(v10245)
  t477 = extract<23:16>(v10245)
  t478 = extract<15:8>(v10245)
  t479 = extract<63:56>(v10484)
  t480 = extract<55:48>(v10484)
  t481 = extract<47:40>(v10484)
  t482 = extract<39:32>(v10484)
  t483 = extract<31:24>(v10484)
  t484 = extract<23:16>(v10484)
  t485 = extract<15:8>(v10484)
  t486 = extract<63:56>(v10492)
  t487 = extract<55:48>(v10492)
  t488 = extract<47:40>(v10492)
  t489 = extract<39:32>(v10492)
  t490 = extract<31:24>(v10492)
  t491 = extract<23:16>(v10492)
  t492 = extract<15:8>(v10492)
  t493 = extract<63:56>(v10524)
  t494 = extract<55:48>(v10524)
  t495 = extract<47:40>(v10524)
  t496 = extract<39:32>(v10524)
  t497 = extract<31:24>(v10524)
  t498 = extract<23:16>(v10524)
  t499 = extract<15:8>(v10524)
  t500 = extract<63:56>(v10522)
  t501 = extract<55:48>(v10522)
  t502 = extract<47:40>(v10522)
  t503 = extract<39:32>(v10522)
  t504 = extract<31:24>(v10522)
  t505 = extract<23:16>(v10522)
  t506 = extract<15:8>(v10522)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e72dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407c3e70: mov rbp, rsp
    rbp = v2770;

    // 0x1407c3e81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407c3e8c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1407c3ea2: mov rdx, rsi
    rdx = v2816;

    // 0x1407c3ea5: mov r8, rsi
    r8 = v2816;

    // 0x1407c3eb9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1407c3ec9: or rcx, rdx
    rcx = v2831;

    // 0x1407c3ecc: mov rdx, r8
    rdx = v2840;

    // 0x1407c3eec: or rcx, rax
    rcx = v2946;

    // 0x1407c3f05: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407c3f48: imul rsi, rdx
    rsi = v3067;

    // 0x1407c3f4c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407c3f5e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1407c3f6a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1407c3f76: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1407c3f85: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407c3f94: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1407c3fa3: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x1407c3fb2: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1407c3fc1: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1407c3fd0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1407c3fe3: mov rsi, r11
    rsi = v3211;

    // 0x1407c3fe6: xor rsi, r8
    rsi = v3213;

    // 0x1407c3fed: mov rcx, rsi
    rcx = v3224;

    // 0x1407c3ff4: mov rdi, rsi
    rdi = v3224;

    // 0x1407c400b: mov r10, r11
    r10 = v3211;

    // 0x1407c400e: xor r10, r9
    r10 = v3260;

    // 0x1407c4015: mov rcx, r10
    rcx = v3271;

    // 0x1407c401c: mov rsi, r10
    rsi = v3271;

    // 0x1407c403e: mov r9, r11
    r9 = v3211;

    // 0x1407c4041: xor r9, r8
    r9 = v3322;

    // 0x1407c4048: mov rcx, r9
    rcx = v3333;

    // 0x1407c404f: mov r10, r9
    r10 = v3333;

    // 0x1407c408a: mov r9, r11
    r9 = v3211;

    // 0x1407c408d: xor r9, rdi
    r9 = v3405;

    // 0x1407c4094: mov rcx, r9
    rcx = v3416;

    // 0x1407c409b: mov r10, r9
    r10 = v3416;

    // 0x1407c40a2: shr r10, cl
    r10 = v3431;

    // 0x1407c40c9: add rdx, rbx
    rdx = t1;

    // 0x1407c40dd: sub rcx, rdx
    rcx = t2;

    // 0x1407c40e7: add rax, rcx
    rax = t3;

    // 0x1407c411c: mov rax, r11
    rax = v3211;

    // 0x1407c4123: mov r12, r11
    r12 = v3211;

    // 0x1407c412d: mov r14, r11
    r14 = v3211;

    // 0x1407c4159: mov rdx, r14
    rdx = v3600;

    // 0x1407c423a: mov rdx, rax
    rdx = v3968;

    // 0x1407c4244: mov r9, r12
    r9 = v3978;

    // 0x1407c4247: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3131;

    // 0x1407c4254: sub rdi, r8
    rdi = v3992;

    // 0x1407c425a: add rbx, r8
    rbx = v4008;

    // 0x1407c425d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3052;

    // 0x1407c4261: imul rdi, r8
    rdi = v4000;

    // 0x1407c4290: mov rsi, rdx
    rsi = v3976;

    // 0x1407c4293: sub rdi, rcx
    rdi = v4076;

    // 0x1407c4296: imul rdi, r8
    rdi = v4090;

    // 0x1407c429d: add rax, rcx
    rax = v4102;

    // 0x1407c42ee: mov r15, r13
    r15 = v2885;

    // 0x1407c4315: mov rdi, r11
    rdi = v4233;

    // 0x1407c4318: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3170;

    // 0x1407c431f: sub rdi, r13
    rdi = t4;

    // 0x1407c4322: sub rdi, rcx
    rdi = t5;

    // 0x1407c432f: add r8, rdi
    r8 = t6;

    // 0x1407c433a: add rdx, rax
    rdx = v4139;

    // 0x1407c4351: mov rbx, rsi
    rbx = v4088;

    // 0x1407c4358: add rax, r8
    rax = v4298;

    // 0x1407c435b: mov r10, qword ptr [rbp - 0x20]
    r10 = v3020;

    // 0x1407c4363: mov rcx, r12
    rcx = v3978;

    // 0x1407c4369: sub rcx, r13
    rcx = t7;

    // 0x1407c436c: sub rcx, rax
    rcx = v4347;

    // 0x1407c4379: add rdi, rcx
    rdi = t8;

    // 0x1407c437c: add rdx, r13
    rdx = t9;

    // 0x1407c437f: add rdx, rax
    rdx = v4373;

    // 0x1407c4382: mov r13, qword ptr [rbp - 0x28]
    r13 = v2977;

    // 0x1407c438a: add rdx, rdi
    rdx = v4381;

    // 0x1407c43a1: mov rax, r11
    rax = v4233;

    // 0x1407c43a4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3118;

    // 0x1407c43e0: lea r12, [rax + rcx]
    r12 = v4455;

    // 0x1407c43f8: add rdi, r11
    rdi = v4498;

    // 0x1407c43ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3105;

    // 0x1407c4403: mov r8, rdx
    r8 = v4522;

    // 0x1407c4406: shr r8, 0x22
    r8 = t10;

    // 0x1407c440f: lea r11, [rdx + rbx]
    r11 = t11;

    // 0x1407c441d: and r11, rdx
    r11 = t12;

    // 0x1407c4423: mov ebx, r8d
    rbx = t13;

    // 0x1407c4426: adc ebx, 0
    rbx = t14;

    // 0x1407c4429: add r11, r9
    r11 = t15;

    // 0x1407c442c: shl rbx, 0x22
    rbx = t16;

    // 0x1407c4430: add r11, rbx
    r11 = t17;

    // 0x1407c4433: sub r11, rax
    r11 = t18;

    // 0x1407c4436: sub r11, rcx
    r11 = v4589;

    // 0x1407c4439: sub r11, rdi
    r11 = v4597;

    // 0x1407c443f: add r12, rdi
    r12 = v4613;

    // 0x1407c4446: add r12, r11
    r12 = v4621;

    // 0x1407c446a: mov r12, r15
    r12 = v4204;

    // 0x1407c4481: mov r11, qword ptr [rbp - 0x38]
    r11 = v2816;

    // 0x1407c4485: mov rsi, r11
    rsi = v4694;

    // 0x1407c449d: lea r9, [r11 + rdi]
    r9 = v4716;

    // 0x1407c44d1: sub rdi, rcx
    rdi = v4780;

    // 0x1407c44e1: add rax, rcx
    rax = v4772;

    // 0x1407c44f5: mov r15, r13
    r15 = v4389;

    // 0x1407c44f8: add rcx, r9
    rcx = v4816;

    // 0x1407c4507: mov r13, qword ptr [rbp - 0x30]
    r13 = v3105;

    // 0x1407c450b: lea rcx, [rax + r13]
    rcx = t19;

    // 0x1407c450f: and rcx, r10
    rcx = t20;

    // 0x1407c4515: adc r8d, 0
    r8 = t21;

    // 0x1407c4519: shl r8, 0x22
    r8 = t22;

    // 0x1407c451d: or r8, rcx
    r8 = t23;

    // 0x1407c452a: mov rdx, r11
    rdx = v4694;

    // 0x1407c452d: mov r9, r11
    r9 = v4694;

    // 0x1407c4530: xor r9, rdi
    r9 = v4893;

    // 0x1407c4537: mov rcx, r9
    rcx = v4906;

    // 0x1407c453e: mov rax, r9
    rax = v4906;

    // 0x1407c4555: mov rbx, rdx
    rbx = v4895;

    // 0x1407c4558: xor rbx, r11
    rbx = v4942;

    // 0x1407c455f: mov rcx, rbx
    rcx = v4953;

    // 0x1407c4566: mov r9, rbx
    r9 = v4953;

    // 0x1407c4588: mov r11, rdx
    r11 = v4895;

    // 0x1407c458b: mov rsi, rdx
    rsi = v4895;

    // 0x1407c458e: xor r11, rdi
    r11 = v5004;

    // 0x1407c4595: mov rcx, r11
    rcx = v5017;

    // 0x1407c459c: mov rbx, r11
    rbx = v5017;

    // 0x1407c45d1: sub r10, r8
    r10 = t24;

    // 0x1407c45db: sub r8, rdx
    r8 = t25;

    // 0x1407c45e0: or rdi, rcx
    rdi = v5048;

    // 0x1407c45f0: mov r9, rsi
    r9 = v5008;

    // 0x1407c45f3: xor r9, rdi
    r9 = v5118;

    // 0x1407c45fa: mov rcx, r9
    rcx = v5129;

    // 0x1407c4601: mov r11, r9
    r11 = v5129;

    // 0x1407c462a: mov rcx, r10
    rcx = v5084;

    // 0x1407c462d: imul rcx, rdi
    rcx = v5202;

    // 0x1407c4631: add rcx, r8
    rcx = t26;

    // 0x1407c4634: mov rsi, rcx
    rsi = v5208;

    // 0x1407c4641: mov r11, r13
    r11 = v4851;

    // 0x1407c4644: xor r11, r8
    r11 = t27;

    // 0x1407c4647: imul r11, r8
    r11 = t28;

    // 0x1407c464b: mov rcx, r11
    rcx = v5229;

    // 0x1407c464e: shr rcx, 0x3c
    rcx = t29;

    // 0x1407c4652: mov rdx, r11
    rdx = v5229;

    // 0x1407c4655: shr rdx, 0x20
    rdx = t30;

    // 0x1407c4659: shr rdx, cl
    rdx = t31;

    // 0x1407c4666: mov r14, r13
    r14 = v4851;

    // 0x1407c4669: xor r14, rbx
    r14 = t32;

    // 0x1407c466c: imul r14, rbx
    r14 = t33;

    // 0x1407c4670: mov rcx, r14
    rcx = v5269;

    // 0x1407c4673: shr rcx, 0x3c
    rcx = t34;

    // 0x1407c4677: mov r9, r14
    r9 = v5269;

    // 0x1407c467a: shr r9, 0x20
    r9 = t35;

    // 0x1407c467e: shr r9, cl
    r9 = t36;

    // 0x1407c4681: xor rdx, r11
    rdx = t37;

    // 0x1407c4684: imul rdx, r8
    rdx = t38;

    // 0x1407c4688: xor r9, r14
    r9 = t39;

    // 0x1407c468b: imul r9, rbx
    r9 = t40;

    // 0x1407c4699: mov rbx, r13
    rbx = v4851;

    // 0x1407c469c: xor rbx, r11
    rbx = t41;

    // 0x1407c469f: imul rbx, r11
    rbx = t42;

    // 0x1407c46a3: mov rcx, rbx
    rcx = v5331;

    // 0x1407c46a6: shr rcx, 0x3c
    rcx = t43;

    // 0x1407c46aa: mov r8, rbx
    r8 = v5331;

    // 0x1407c46ad: shr r8, 0x20
    r8 = t44;

    // 0x1407c46b1: shr r8, cl
    r8 = t45;

    // 0x1407c46b4: xor r8, rbx
    r8 = t46;

    // 0x1407c46b7: imul r8, r11
    r8 = t47;

    // 0x1407c46bb: xor r8, r9
    r8 = t48;

    // 0x1407c46c8: mov rbx, r13
    rbx = v4851;

    // 0x1407c46cb: xor rbx, r11
    rbx = t49;

    // 0x1407c46ce: imul rbx, r11
    rbx = t50;

    // 0x1407c46d2: mov rcx, rbx
    rcx = v5389;

    // 0x1407c46d5: shr rcx, 0x3c
    rcx = t51;

    // 0x1407c46d9: mov r14, rbx
    r14 = v5389;

    // 0x1407c46dc: shr r14, 0x20
    r14 = t52;

    // 0x1407c46e0: shr r14, cl
    r14 = t53;

    // 0x1407c46ed: xor rcx, r8
    rcx = t54;

    // 0x1407c46f0: xor r14, rbx
    r14 = t55;

    // 0x1407c46f3: imul r14, r11
    r14 = t56;

    // 0x1407c46f7: xor r14, r9
    r14 = t57;

    // 0x1407c4704: xor r11, r14
    r11 = t58;

    // 0x1407c4712: mov r10, r12
    r10 = v4670;

    // 0x1407c472a: xor rdx, r9
    rdx = t59;

    // 0x1407c473e: add r8, rdx
    r8 = t60;

    // 0x1407c4743: or r11, rcx
    r11 = t61;

    // 0x1407c4746: sete bl
    rbx = t62;

    // 0x1407c4753: mov r14, r13
    r14 = v4851;

    // 0x1407c4756: xor r14, r11
    r14 = t63;

    // 0x1407c4759: imul r14, r11
    r14 = t64;

    // 0x1407c475d: mov rcx, r14
    rcx = v5550;

    // 0x1407c4760: shr rcx, 0x3c
    rcx = t65;

    // 0x1407c4764: mov r15, r14
    r15 = v5550;

    // 0x1407c4767: shr r15, 0x20
    r15 = t66;

    // 0x1407c476b: shr r15, cl
    r15 = t67;

    // 0x1407c476e: xor r15, r14
    r15 = t68;

    // 0x1407c4771: imul r15, r11
    r15 = t69;

    // 0x1407c4775: xor r15, r9
    r15 = t70;

    // 0x1407c4787: sete dl
    rdx = t71;

    // 0x1407c4794: mov r11, r13
    r11 = v4851;

    // 0x1407c4797: xor r11, r9
    r11 = t72;

    // 0x1407c479a: imul r11, r9
    r11 = t73;

    // 0x1407c479e: mov rcx, r11
    rcx = v5627;

    // 0x1407c47a1: shr rcx, 0x3c
    rcx = t74;

    // 0x1407c47a5: mov r14, r11
    r14 = v5627;

    // 0x1407c47a8: shr r14, 0x20
    r14 = t75;

    // 0x1407c47ac: shr r14, cl
    r14 = t76;

    // 0x1407c47af: and edx, ebx
    rdx = t77;

    // 0x1407c47b8: xor r14, r11
    r14 = t78;

    // 0x1407c47bb: imul r14, r9
    r14 = t79;

    // 0x1407c47c9: mov rbx, r13
    rbx = v4851;

    // 0x1407c47cc: xor rbx, r11
    rbx = t80;

    // 0x1407c47cf: imul rbx, r11
    rbx = t81;

    // 0x1407c47d3: mov rcx, rbx
    rcx = v5697;

    // 0x1407c47d6: shr rcx, 0x3c
    rcx = t82;

    // 0x1407c47da: mov r9, rbx
    r9 = v5697;

    // 0x1407c47dd: shr r9, 0x20
    r9 = t83;

    // 0x1407c47e1: shr r9, cl
    r9 = t84;

    // 0x1407c47e4: xor r9, rbx
    r9 = t85;

    // 0x1407c47e7: imul r9, r11
    r9 = t86;

    // 0x1407c47eb: xor r14, r9
    r14 = t87;

    // 0x1407c47f8: xor r11, r14
    r11 = t88;

    // 0x1407c4805: mov r15, r13
    r15 = v4851;

    // 0x1407c4808: xor r15, r14
    r15 = t89;

    // 0x1407c480b: imul r15, r14
    r15 = t90;

    // 0x1407c480f: mov rcx, r15
    rcx = v5764;

    // 0x1407c4812: shr rcx, 0x3c
    rcx = t91;

    // 0x1407c4816: mov rbx, r15
    rbx = v5764;

    // 0x1407c4819: shr rbx, 0x20
    rbx = t92;

    // 0x1407c481d: shr rbx, cl
    rbx = t93;

    // 0x1407c4820: xor rbx, r15
    rbx = t94;

    // 0x1407c4823: imul rbx, r14
    rbx = t95;

    // 0x1407c4827: xor rbx, r9
    rbx = t96;

    // 0x1407c4834: mov r15, r13
    r15 = v4851;

    // 0x1407c4837: xor r15, r14
    r15 = t97;

    // 0x1407c483a: imul r15, r14
    r15 = t98;

    // 0x1407c483e: mov rcx, r15
    rcx = v5822;

    // 0x1407c4841: shr rcx, 0x3c
    rcx = t99;

    // 0x1407c4845: mov r12, r15
    r12 = v5822;

    // 0x1407c4848: shr r12, 0x20
    r12 = t100;

    // 0x1407c484c: shr r12, cl
    r12 = t101;

    // 0x1407c4859: xor rcx, rbx
    rcx = t102;

    // 0x1407c485c: or rcx, r11
    rcx = t103;

    // 0x1407c485f: xor r12, r15
    r12 = t104;

    // 0x1407c4862: imul r12, r14
    r12 = t105;

    // 0x1407c4866: xor r12, r9
    r12 = t106;

    // 0x1407c4873: xor rbx, r12
    rbx = t107;

    // 0x1407c4876: imul r8, rdx
    r8 = t108;

    // 0x1407c487a: mov r14, r10
    r14 = v5469;

    // 0x1407c4884: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4193;

    // 0x1407c489b: sub r11, r8
    r11 = t109;

    // 0x1407c48a2: or rbx, rcx
    rbx = t110;

    // 0x1407c48aa: sete cl
    rcx = t111;

    // 0x1407c48af: mov r15, rcx
    r15 = v5958;

    // 0x1407c48c0: mov rdx, r13
    rdx = v4851;

    // 0x1407c48c3: xor rdx, r10
    rdx = t112;

    // 0x1407c48c6: imul rdx, r10
    rdx = t113;

    // 0x1407c48ca: mov rcx, rdx
    rcx = v5989;

    // 0x1407c48cd: shr rcx, 0x3c
    rcx = t114;

    // 0x1407c48d1: mov rbx, rdx
    rbx = v5989;

    // 0x1407c48d4: shr rbx, 0x20
    rbx = t115;

    // 0x1407c48d8: shr rbx, cl
    rbx = t116;

    // 0x1407c48db: xor rbx, rdx
    rbx = t117;

    // 0x1407c48de: imul rbx, r10
    rbx = t118;

    // 0x1407c48e2: xor rbx, r9
    rbx = t119;

    // 0x1407c48e5: add r11, r8
    r11 = v5894;

    // 0x1407c48e8: sub rbx, r11
    rbx = t120;

    // 0x1407c48f5: add rdx, rbx
    rdx = t121;

    // 0x1407c48fc: add rdx, r11
    rdx = v6036;

    // 0x1407c48ff: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3020;

    // 0x1407c4903: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4088;

    // 0x1407c4917: sub r8, rdx
    r8 = t122;

    // 0x1407c492d: lea rcx, [rdx + r8]
    rcx = v6066;

    // 0x1407c493b: sub rsi, rcx
    rsi = t123;

    // 0x1407c4942: add rcx, rsi
    rcx = v6132;

    // 0x1407c494f: sub r10, rcx
    r10 = t124;

    // 0x1407c495c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3183;

    // 0x1407c4963: mov r14, r9
    r14 = v6168;

    // 0x1407c4966: xor r14, r11
    r14 = t125;

    // 0x1407c4969: imul r14, r11
    r14 = t126;

    // 0x1407c496d: mov rcx, r14
    rcx = v6179;

    // 0x1407c4970: shr rcx, 0x3c
    rcx = t127;

    // 0x1407c4974: mov rbx, r14
    rbx = v6179;

    // 0x1407c4977: shr rbx, 0x20
    rbx = t128;

    // 0x1407c497b: shr rbx, cl
    rbx = t129;

    // 0x1407c4988: mov r12, r9
    r12 = v6168;

    // 0x1407c498b: mov r13, r9
    r13 = v6168;

    // 0x1407c498e: xor r12, r15
    r12 = t130;

    // 0x1407c4991: imul r12, r15
    r12 = t131;

    // 0x1407c4995: mov rcx, r12
    rcx = v6221;

    // 0x1407c4998: shr rcx, 0x3c
    rcx = t132;

    // 0x1407c499c: mov r9, r12
    r9 = v6221;

    // 0x1407c499f: shr r9, 0x20
    r9 = t133;

    // 0x1407c49a3: shr r9, cl
    r9 = t134;

    // 0x1407c49a6: xor rbx, r14
    rbx = t135;

    // 0x1407c49a9: imul rbx, r11
    rbx = t136;

    // 0x1407c49ad: xor r9, r12
    r9 = t137;

    // 0x1407c49b0: imul r9, r15
    r9 = t138;

    // 0x1407c49b4: xor rbx, r9
    rbx = t139;

    // 0x1407c49c1: xor r11, rbx
    r11 = t140;

    // 0x1407c49ce: mov r14, r13
    r14 = v6212;

    // 0x1407c49d1: xor r14, rbx
    r14 = t141;

    // 0x1407c49d4: imul r14, rbx
    r14 = t142;

    // 0x1407c49d8: mov rcx, r14
    rcx = v6299;

    // 0x1407c49db: shr rcx, 0x3c
    rcx = t143;

    // 0x1407c49df: mov r15, r14
    r15 = v6299;

    // 0x1407c49e2: shr r15, 0x20
    r15 = t144;

    // 0x1407c49e6: shr r15, cl
    r15 = t145;

    // 0x1407c49e9: xor r15, r14
    r15 = t146;

    // 0x1407c49ec: imul r15, rbx
    r15 = t147;

    // 0x1407c49f0: xor r15, r9
    r15 = t148;

    // 0x1407c49fd: xor rbx, r15
    rbx = t149;

    // 0x1407c4a0a: mov r15, r13
    r15 = v6212;

    // 0x1407c4a0d: xor r15, r14
    r15 = t150;

    // 0x1407c4a10: imul r15, r14
    r15 = t151;

    // 0x1407c4a14: mov rcx, r15
    rcx = v6366;

    // 0x1407c4a17: shr rcx, 0x3c
    rcx = t152;

    // 0x1407c4a1b: mov r12, r15
    r12 = v6366;

    // 0x1407c4a1e: shr r12, 0x20
    r12 = t153;

    // 0x1407c4a22: shr r12, cl
    r12 = t154;

    // 0x1407c4a25: or rbx, r11
    rbx = t155;

    // 0x1407c4a28: xor r12, r15
    r12 = t156;

    // 0x1407c4a2b: imul r12, r14
    r12 = t157;

    // 0x1407c4a2f: xor r12, r9
    r12 = t158;

    // 0x1407c4a3c: xor rcx, r12
    rcx = t159;

    // 0x1407c4a3f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2977;

    // 0x1407c4a46: mov r14, qword ptr [rbp - 0x68]
    r14 = v5469;

    // 0x1407c4a5c: or rcx, rbx
    rcx = t160;

    // 0x1407c4a64: sete cl
    rcx = t161;

    // 0x1407c4a67: or ecx, edi
    rcx = t162;

    // 0x1407c4a6c: mov r15, rcx
    r15 = v6478;

    // 0x1407c4a7d: mov r12, qword ptr [rbp - 0x38]
    r12 = v2816;

    // 0x1407c4a81: mov r9, r12
    r9 = v6500;

    // 0x1407c4a84: xor r9, rdi
    r9 = v6498;

    // 0x1407c4a8b: mov rcx, r9
    rcx = v6511;

    // 0x1407c4a92: mov r11, r9
    r11 = v6511;

    // 0x1407c4aad: mov rax, r11
    rax = v6551;

    // 0x1407c4ab0: sub rax, rdx
    rax = t163;

    // 0x1407c4ab3: sub rax, r8
    rax = v6571;

    // 0x1407c4ab6: sub rax, rsi
    rax = v6579;

    // 0x1407c4ab9: sub rax, r10
    rax = v6587;

    // 0x1407c4ac6: add rcx, rax
    rcx = t164;

    // 0x1407c4ac9: add rdx, qword ptr [rbp - 0xf0]
    rdx = t165;

    // 0x1407c4ad0: add rdx, r8
    rdx = v6613;

    // 0x1407c4ad3: add rdx, rsi
    rdx = v6621;

    // 0x1407c4ad6: add rdx, r10
    rdx = v6629;

    // 0x1407c4ae3: add rax, rdx
    rax = t166;

    // 0x1407c4aea: add rax, rcx
    rax = v6647;

    // 0x1407c4af9: mov r11, r12
    r11 = v6500;

    // 0x1407c4aff: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3092;

    // 0x1407c4b03: mov r8, rdi
    r8 = v6689;

    // 0x1407c4b21: mov rax, r11
    rax = v6682;

    // 0x1407c4b2c: mov r9, r11
    r9 = v6682;

    // 0x1407c4b33: mov r10, r9
    r10 = v6768;

    // 0x1407c4b3a: add r10, rax
    r10 = v6751;

    // 0x1407c4b3d: mov r13, r12
    r13 = v6721;

    // 0x1407c4b44: mov rsi, r13
    rsi = v6791;

    // 0x1407c4b4b: add rsi, r10
    rsi = v6781;

    // 0x1407c4b8a: mov r15, rsi
    r15 = v6804;

    // 0x1407c4b9b: mov rsi, rcx
    rsi = v6913;

    // 0x1407c4b9e: mov r10, r14
    r10 = v6832;

    // 0x1407c4bb7: mov rcx, r14
    rcx = v6832;

    // 0x1407c4bde: mov r15, rsi
    r15 = v6920;

    // 0x1407c4bfd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2816;

    // 0x1407c4c09: mov rax, qword ptr [rbp - 0x40]
    rax = v3092;

    // 0x1407c4c38: mov r8, r14
    r8 = v6832;

    // 0x1407c4c49: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6814;

    // 0x1407c4d0a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4030;

    // 0x1407c4d3a: btr r11, 0x3f
    r11 = v7411;

    // 0x1407c4d3f: or r11, rax
    r11 = v7570;

    // 0x1407c4d52: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4118;

    // 0x1407c4d5e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5958;

    // 0x1407c4d62: or rcx, qword ptr [rbp - 0xd0]
    rcx = v5915;

    // 0x1407c4d69: mov r8, qword ptr [rbp - 0x80]
    r8 = v2990;

    // 0x1407c4d6d: sub r8, r11
    r8 = t167;

    // 0x1407c4d70: mov rax, r8
    rax = v7616;

    // 0x1407c4d77: mov r12, rcx
    r12 = v7607;

    // 0x1407c4d7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5469;

    // 0x1407c4d84: mov rdx, rsi
    rdx = v7486;

    // 0x1407c4d8a: lea rsi, [rax + r11]
    rsi = v7581;

    // 0x1407c4d96: add rax, rdx
    rax = v7668;

    // 0x1407c4d99: sub r8, rax
    r8 = v7616;

    // 0x1407c4da6: mov r14, qword ptr [rbp - 0x38]
    r14 = v2816;

    // 0x1407c4daa: mov r9, r14
    r9 = v7690;

    // 0x1407c4dad: xor r9, rax
    r9 = v7688;

    // 0x1407c4db4: mov rcx, r9
    rcx = v7701;

    // 0x1407c4dbb: mov rdi, r9
    rdi = v7701;

    // 0x1407c4dcf: mov rbx, r14
    rbx = v7690;

    // 0x1407c4dd2: mov r13, r14
    r13 = v7690;

    // 0x1407c4dd5: xor rbx, r10
    rbx = v7730;

    // 0x1407c4ddc: mov rcx, rbx
    rcx = v7743;

    // 0x1407c4de3: mov r14, rbx
    r14 = v7743;

    // 0x1407c4e18: mov rcx, r15
    rcx = v7812;

    // 0x1407c4e28: lea rdi, [r15 + r13]
    rdi = v7812;

    // 0x1407c4e2f: mov r13, qword ptr [rbp - 0x30]
    r13 = v6119;

    // 0x1407c4e37: lea rax, [rsi + rdx]
    rax = v7658;

    // 0x1407c4e3b: add rax, r8
    rax = v7846;

    // 0x1407c4e48: mov r10, qword ptr [rbp - 0x130]
    r10 = v4754;

    // 0x1407c4e56: sub r10, rdx
    r10 = v7864;

    // 0x1407c4e59: sub r10, r8
    r10 = v7872;

    // 0x1407c4e5c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6442;

    // 0x1407c4e67: add rax, r10
    rax = v7848;

    // 0x1407c4e6a: mov rbx, r10
    rbx = v7890;

    // 0x1407c4e85: mov r10, qword ptr [rbp - 0x150]
    r10 = v4395;

    // 0x1407c4ea2: sub r15, rdx
    r15 = v7962;

    // 0x1407c4ea5: sub r15, r8
    r15 = v7970;

    // 0x1407c4ea8: sub r15, rbx
    r15 = v7978;

    // 0x1407c4eab: mov r8, qword ptr [rbp - 0x10]
    r8 = v6478;

    // 0x1407c4eb3: add r15, rax
    r15 = v7894;

    // 0x1407c4ec0: add rax, qword ptr [rbp - 0x88]
    rax = t168;

    // 0x1407c4ed1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3079;

    // 0x1407c4ed5: imul rcx, rdx
    rcx = t169;

    // 0x1407c4ed9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3502;

    // 0x1407c4ee0: add rdx, rsi
    rdx = t170;

    // 0x1407c4ee7: mov rbx, r12
    rbx = v7630;

    // 0x1407c4eee: add rcx, rsi
    rcx = t171;

    // 0x1407c4ef1: add rsi, r10
    rsi = v8026;

    // 0x1407c4ef4: sub rsi, rbx
    rsi = v8061;

    // 0x1407c4ef7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6102;

    // 0x1407c4eff: sub rdx, rbx
    rdx = v8028;

    // 0x1407c4f02: sub rdx, rsi
    rdx = v8083;

    // 0x1407c4f05: sub rcx, rbx
    rcx = v8053;

    // 0x1407c4f08: sub rcx, rsi
    rcx = v8099;

    // 0x1407c4f0b: add rbx, rax
    rbx = v8010;

    // 0x1407c4f0e: add rbx, rsi
    rbx = v8115;

    // 0x1407c4f15: sub rcx, rdx
    rcx = v8107;

    // 0x1407c4f18: add rbx, rdx
    rbx = v8123;

    // 0x1407c4f1b: mov r9, r8
    r9 = v7994;

    // 0x1407c4f1e: or r9, r14
    r9 = v7888;

    // 0x1407c4f29: add rbx, rcx
    rbx = v8143;

    // 0x1407c4f33: mov rcx, rdi
    rcx = v8077;

    // 0x1407c4f36: or rcx, r14
    rcx = v7888;

    // 0x1407c4f40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5657;

    // 0x1407c4f47: or rdx, rcx
    rdx = v8214;

    // 0x1407c4f4a: or rdx, r12
    rdx = v8216;

    // 0x1407c4f4d: or rdx, r8
    rdx = v8223;

    // 0x1407c4f50: or rdx, r13
    rdx = v8230;

    // 0x1407c4f53: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3092;

    // 0x1407c4f5a: imul rcx, rdx
    rcx = t172;

    // 0x1407c4f5e: add rcx, r11
    rcx = t173;

    // 0x1407c4f65: imul rdx, qword ptr [rbp - 0x98]
    rdx = t174;

    // 0x1407c4f6d: add rdx, rax
    rdx = t175;

    // 0x1407c4f81: mov rax, qword ptr [rbp - 0x60]
    rax = v3118;

    // 0x1407c4f8d: add rcx, rax
    rcx = v8302;

    // 0x1407c4f94: mov r14, qword ptr [rbp - 0x108]
    r14 = v6924;

    // 0x1407c4fb4: mov rax, qword ptr [rbp - 0x120]
    rax = v6863;

    // 0x1407c4fbd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6804;

    // 0x1407c4fce: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6960;

    // 0x1407c5010: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6920;

    // 0x1407c5051: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4633;

    // 0x1407c5058: mov r12, qword ptr [rbp - 0x160]
    r12 = v4830;

    // 0x1407c508f: mov rcx, rsi
    rcx = v8638;

    // 0x1407c5096: or rdi, rcx
    rdi = v8613;

    // 0x1407c50b9: mov r9, qword ptr [rbp - 0x28]
    r9 = v8397;

    // 0x1407c50d7: mov r14, qword ptr [rbp - 0x140]
    r14 = v5454;

    // 0x1407c511d: btr rdi, 0x3f
    rdi = v8655;

    // 0x1407c5122: or rdi, rax
    rdi = v8882;

    // 0x1407c5125: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3144;

    // 0x1407c512c: sub rsi, rdi
    rsi = t176;

    // 0x1407c512f: mov rdx, rsi
    rdx = v8893;

    // 0x1407c5132: mov r14, qword ptr [rbp - 0x50]
    r14 = v7630;

    // 0x1407c513a: add rdi, rdx
    rdi = v8884;

    // 0x1407c513d: mov r13, qword ptr [rbp - 0x70]
    r13 = v7486;

    // 0x1407c514c: mov r10, r13
    r10 = v8917;

    // 0x1407c5199: or r13, r8
    r13 = v9025;

    // 0x1407c51ec: mov r8, r13
    r8 = v9039;

    // 0x1407c51f5: add r8, rax
    r8 = v9172;

    // 0x1407c51f8: mov r10, qword ptr [rbp - 0x20]
    r10 = v6102;

    // 0x1407c5200: add rdx, r8
    rdx = v9190;

    // 0x1407c5203: sub rsi, rdx
    rsi = v8893;

    // 0x1407c5210: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t177;

    // 0x1407c5218: sub rdx, rdi
    rdx = t178;

    // 0x1407c521b: lea rax, [rdi + r8]
    rax = v8909;

    // 0x1407c521f: sub rdx, r8
    rdx = v9216;

    // 0x1407c5222: mov r11, qword ptr [rbp - 0x30]
    r11 = v6119;

    // 0x1407c522a: add rax, rsi
    rax = v9224;

    // 0x1407c522d: sub rdx, rsi
    rdx = v9226;

    // 0x1407c5230: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8153;

    // 0x1407c5238: add rdx, rax
    rdx = v9240;

    // 0x1407c5245: mov r9, qword ptr [rbp - 0x68]
    r9 = v5469;

    // 0x1407c524c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2816;

    // 0x1407c5260: mov rsi, r14
    rsi = v8903;

    // 0x1407c5274: mov r14, r9
    r14 = v9272;

    // 0x1407c527a: sub rdi, rsi
    rdi = v9318;

    // 0x1407c528a: sub rcx, rsi
    rcx = v9293;

    // 0x1407c528d: add rsi, rax
    rsi = v9274;

    // 0x1407c5294: sub rcx, r8
    rcx = v9344;

    // 0x1407c5297: add rsi, r8
    rsi = v9352;

    // 0x1407c52a7: mov r9, r11
    r9 = v9234;

    // 0x1407c52aa: or r9, rbx
    r9 = v9256;

    // 0x1407c52b1: add rdi, rcx
    rdi = v9382;

    // 0x1407c52b4: mov r13, qword ptr [rbp - 0x178]
    r13 = v4163;

    // 0x1407c52bb: or r13, qword ptr [rbp - 0x88]
    r13 = v9411;

    // 0x1407c52cd: or r13, rcx
    r13 = v9413;

    // 0x1407c52d0: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3157;

    // 0x1407c52d7: mov r14, qword ptr [rbp - 0x80]
    r14 = v7931;

    // 0x1407c52db: sub rcx, r14
    rcx = v9440;

    // 0x1407c52de: or r13, qword ptr [rbp - 0x18]
    r13 = v9433;

    // 0x1407c52e2: or r13, qword ptr [rbp - 0x10]
    r13 = v9452;

    // 0x1407c52e6: or r13, r11
    r13 = v9459;

    // 0x1407c52e9: imul r13, rcx
    r13 = v9444;

    // 0x1407c52f7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3170;

    // 0x1407c52fe: imul rcx, rsi
    rcx = t179;

    // 0x1407c5306: add rcx, rsi
    rcx = v9479;

    // 0x1407c5309: add r13, r14
    r13 = v9473;

    // 0x1407c5312: mov r10, qword ptr [rbp - 0x188]
    r10 = v3600;

    // 0x1407c532c: mov r11, qword ptr [rbp - 0x180]
    r11 = v3591;

    // 0x1407c535b: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x1407c5362: mov r11, qword ptr [rbp - 0x128]
    r11 = v6659;

    // 0x1407c5372: mov r8, qword ptr [rbp - 0x90]
    r8 = v8175;

    // 0x1407c537e: mov r8, qword ptr [rbp - 0x40]
    r8 = v8258;

    // 0x1407c5387: mov r8, qword ptr [rbp - 0x98]
    r8 = v8281;

    // 0x1407c5393: mov r8, qword ptr [rbp - 0x60]
    r8 = v8312;

    // 0x1407c53bf: setb cl
    rcx = t180;

    // 0x1407c53c2: or cl, bl
    rcx = t180;

    // 0x1407c53c4: add cl, byte ptr [rbp - 0x190]
    rcx = t181;

    // 0x1407c53de: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3183;

    // 0x1407c53e5: sub rsi, r8
    rsi = t182;

    // 0x1407c53e8: add rsi, rcx
    rsi = t183;

    // 0x1407c53eb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5469;

    // 0x1407c53f5: mov rdx, rcx
    rdx = v9780;

    // 0x1407c53f8: mov rcx, r8
    rcx = v9753;

    // 0x1407c53fb: and rcx, 0xffffffffffffff00
    rcx = t184;

    // 0x1407c5405: or rdx, rcx
    rdx = t185;

    // 0x1407c5416: imul rcx, rdx
    rcx = t186;

    // 0x1407c541a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6102;

    // 0x1407c5422: lea rdx, [rsi + r8]
    rdx = v9753;

    // 0x1407c5426: imul r8, rdi
    r8 = t187;

    // 0x1407c542a: mov rdi, r10
    rdi = v9507;

    // 0x1407c542d: sub rdi, rdx
    rdi = t188;

    // 0x1407c5430: mov r10, qword ptr [rbp - 0x30]
    r10 = v6119;

    // 0x1407c5438: sub rcx, rdx
    rcx = t189;

    // 0x1407c543b: add rdx, rdi
    rdx = v9822;

    // 0x1407c543e: sub rcx, rdi
    rcx = v9844;

    // 0x1407c5441: add rdi, rsi
    rdi = v9818;

    // 0x1407c5444: mov rsi, r8
    rsi = v9824;

    // 0x1407c5447: sub rsi, rdi
    rsi = v9876;

    // 0x1407c544a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6442;

    // 0x1407c5455: add rdx, rcx
    rdx = v9852;

    // 0x1407c5458: sub rsi, rcx
    rsi = v9878;

    // 0x1407c545b: mov r13, qword ptr [rbp - 0x10]
    r13 = v6478;

    // 0x1407c5463: add rsi, rdx
    rsi = v9892;

    // 0x1407c546e: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3196;

    // 0x1407c5475: sub rdx, r14
    rdx = v9933;

    // 0x1407c5478: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7630;

    // 0x1407c5480: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7592;

    // 0x1407c5484: sub rsi, r14
    rsi = v9949;

    // 0x1407c548b: sub rsi, rdi
    rsi = v9951;

    // 0x1407c548e: sub rdx, rdi
    rdx = v9935;

    // 0x1407c5495: add rcx, rsi
    rcx = v9977;

    // 0x1407c5498: sub rdx, rsi
    rdx = v9969;

    // 0x1407c549f: add rdx, rcx
    rdx = v9981;

    // 0x1407c54b4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2803;

    // 0x1407c54be: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5915;

    // 0x1407c54d3: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5495;

    // 0x1407c54da: sub rcx, rdi
    rcx = t190;

    // 0x1407c54dd: mov r9, qword ptr [rbp - 0x148]
    r9 = v6551;

    // 0x1407c54e4: sub r9, rdi
    r9 = t191;

    // 0x1407c54e7: add rdi, rdx
    rdi = t192;

    // 0x1407c54ea: sub rdx, rax
    rdx = v10022;

    // 0x1407c54fe: mov r14, r10
    r14 = v9838;

    // 0x1407c5501: add rsi, rax
    rsi = v10034;

    // 0x1407c550e: sub rax, rsi
    rax = v10100;

    // 0x1407c551b: add rdx, rsi
    rdx = v10110;

    // 0x1407c551e: mov r10, qword ptr [rbp - 0x58]
    r10 = v8153;

    // 0x1407c5526: add rdx, rax
    rdx = v10112;

    // 0x1407c5549: add rdx, rax
    rdx = v10151;

    // 0x1407c556c: add rdx, rax
    rdx = v10178;

    // 0x1407c557b: mov rdx, r9
    rdx = v10052;

    // 0x1407c557e: sub rdx, rcx
    rdx = v10203;

    // 0x1407c558b: add rax, rdx
    rax = t193;

    // 0x1407c5592: add rdi, rcx
    rdi = v10060;

    // 0x1407c559f: add rcx, rdi
    rcx = t194;

    // 0x1407c55a2: add rcx, rax
    rcx = v10237;

    // 0x1407c55b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5657;

    // 0x1407c55be: imul rax, rcx
    rax = t195;

    // 0x1407c55cc: imul rdx, rcx
    rdx = t196;

    // 0x1407c55da: add rcx, rdx
    rcx = t197;

    // 0x1407c55e1: sub rdx, rcx
    rdx = v10274;

    // 0x1407c55ee: add rsi, rdx
    rsi = t198;

    // 0x1407c55f6: sub rdx, rsi
    rdx = v10292;

    // 0x1407c5603: add rdi, rdx
    rdi = t199;

    // 0x1407c560a: sub rdx, rdi
    rdx = v10314;

    // 0x1407c5617: add r8, rdx
    r8 = t200;

    // 0x1407c561e: sub rdx, r8
    rdx = v10336;

    // 0x1407c562b: add r9, rdx
    r9 = t201;

    // 0x1407c5632: add rax, qword ptr [rbp - 0xa0]
    rax = t202;

    // 0x1407c5639: add rax, rcx
    rax = v10380;

    // 0x1407c563c: add rax, rsi
    rax = v10388;

    // 0x1407c563f: add rax, rdi
    rax = v10396;

    // 0x1407c5642: add rax, r8
    rax = v10404;

    // 0x1407c5645: add rax, r9
    rax = v10412;

    // 0x1407c5652: add rcx, rax
    rcx = t203;

    // 0x1407c5655: add rcx, r11
    rcx = t204;

    // 0x1407c565f: pop rbp
    rbp = v2057;

    // 0x140495fc3: mov rsp, r12
    rsp = v9596;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8000;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9622;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9635;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9648;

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
    r9 = v9262;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9403;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9497;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9489;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9914;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10001;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v10478;

    // 0x14000b5b6: mov rax, rcx
    rax = v10472;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v10528;

    // 0x14000b5c6: imul r10, r8
    r10 = 0x0;

    // 0x14000b5ca: mov rbx, r10
    rbx = v10614;

    // 0x14000b5d1: mov rcx, r10
    rcx = v10614;

    // 0x14000b5e5: xor rbx, r10
    rbx = v10636;

    // 0x14000b5ec: xor rbx, rdx
    rbx = v10652;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b61a: xor rdi, rdx
    rdi = v10696;

    // 0x14000b61d: xor rdi, rax
    rdi = v10698;

    // 0x14000b620: imul rbx, rcx
    rbx = 0x0;

    // 0x14000b62b: sub rax, rbx
    rax = v10716;

    // 0x14000b62e: mov rcx, rdi
    rcx = v10705;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x1403c87d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e72ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e72ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407c3e6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407c3e7a: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1407c3e85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x19;
    *(uint8_t*)0x7fff001fed46 = 0xf9;
    *(uint8_t*)0x7fff001fed45 = 0x58;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0x92;
    *(uint8_t*)0x7fff001fed42 = 0x81;
    *(uint8_t*)0x7fff001fed41 = 0x10;
    *(uint64_t*)0x7fff001fed40 = v2803;

    // 0x1407c3ea8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2816;

    // 0x1407c3eb4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x68;

    // 0x1407c3ed3: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c3efb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9f83de63dbf32db0;

    // 0x1407c3f01: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2977;

    // 0x1407c3f0a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t289;
    *(uint8_t*)0x7fff001fedb6 = t290;
    *(uint8_t*)0x7fff001fedb5 = t291;
    *(uint8_t*)0x7fff001fedb4 = t292;
    *(uint8_t*)0x7fff001fedb3 = t293;
    *(uint8_t*)0x7fff001fedb2 = t294;
    *(uint8_t*)0x7fff001fedb1 = t295;
    *(uint64_t*)0x7fff001fedb0 = v2990;

    // 0x1407c3f1a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd4460b0446a4e886;

    // 0x1407c3f21: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x1407c3f2f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd4460b0446a4e885;

    // 0x1407c3f3a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3052;

    // 0x1407c3f51: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t296;
    *(uint8_t*)0x7fff001fedde = t297;
    *(uint8_t*)0x7fff001feddd = t298;
    *(uint8_t*)0x7fff001feddc = t299;
    *(uint8_t*)0x7fff001feddb = t300;
    *(uint8_t*)0x7fff001fedda = t301;
    *(uint8_t*)0x7fff001fedd9 = t302;
    *(uint64_t*)0x7fff001fedd8 = v3079;

    // 0x1407c3f5a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3092;

    // 0x1407c3f66: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t303;
    *(uint8_t*)0x7fff001fee06 = t304;
    *(uint8_t*)0x7fff001fee05 = t305;
    *(uint8_t*)0x7fff001fee04 = t306;
    *(uint8_t*)0x7fff001fee03 = t307;
    *(uint8_t*)0x7fff001fee02 = t308;
    *(uint8_t*)0x7fff001fee01 = t309;
    *(uint64_t*)0x7fff001fee00 = v3105;

    // 0x1407c3f72: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3118;

    // 0x1407c3f7e: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3131;

    // 0x1407c3f8d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t310;
    *(uint8_t*)0x7fff001fed4e = t311;
    *(uint8_t*)0x7fff001fed4d = t312;
    *(uint8_t*)0x7fff001fed4c = t313;
    *(uint8_t*)0x7fff001fed4b = t314;
    *(uint8_t*)0x7fff001fed4a = t315;
    *(uint8_t*)0x7fff001fed49 = t316;
    *(uint64_t*)0x7fff001fed48 = v3144;

    // 0x1407c3f9c: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t317;
    *(uint8_t*)0x7fff001fec9e = t318;
    *(uint8_t*)0x7fff001fec9d = t319;
    *(uint8_t*)0x7fff001fec9c = t320;
    *(uint8_t*)0x7fff001fec9b = t321;
    *(uint8_t*)0x7fff001fec9a = t322;
    *(uint8_t*)0x7fff001fec99 = t323;
    *(uint64_t*)0x7fff001fec98 = v3157;

    // 0x1407c3fab: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v3170;

    // 0x1407c3fba: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v3183;

    // 0x1407c3fc9: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t338;
    *(uint8_t*)0x7fff001fec96 = t339;
    *(uint8_t*)0x7fff001fec95 = t340;
    *(uint8_t*)0x7fff001fec94 = t341;
    *(uint8_t*)0x7fff001fec93 = t342;
    *(uint8_t*)0x7fff001fec92 = t343;
    *(uint8_t*)0x7fff001fec91 = t344;
    *(uint64_t*)0x7fff001fec90 = v3196;

    // 0x1407c40cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t345;
    *(uint8_t*)0x7fff001fedae = t346;
    *(uint8_t*)0x7fff001fedad = t347;
    *(uint8_t*)0x7fff001fedac = t348;
    *(uint8_t*)0x7fff001fedab = t349;
    *(uint8_t*)0x7fff001fedaa = t350;
    *(uint8_t*)0x7fff001feda9 = t351;
    *(uint64_t*)0x7fff001feda8 = v3481;

    // 0x1407c40e0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t352;
    *(uint8_t*)0x7fff001feda6 = t353;
    *(uint8_t*)0x7fff001feda5 = t354;
    *(uint8_t*)0x7fff001feda4 = t355;
    *(uint8_t*)0x7fff001feda3 = t356;
    *(uint8_t*)0x7fff001feda2 = t357;
    *(uint8_t*)0x7fff001feda1 = t358;
    *(uint64_t*)0x7fff001feda0 = v3502;

    // 0x1407c40ea: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t359;
    *(uint8_t*)0x7fff001fed9e = t360;
    *(uint8_t*)0x7fff001fed9d = t361;
    *(uint8_t*)0x7fff001fed9c = t362;
    *(uint8_t*)0x7fff001fed9b = t363;
    *(uint8_t*)0x7fff001fed9a = t364;
    *(uint8_t*)0x7fff001fed99 = t365;
    *(uint64_t*)0x7fff001fed98 = v3521;

    // 0x1407c4135: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4143: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3591;

    // 0x1407c415c: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3600;

    // 0x1407c4174: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c418e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4195: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c41a6: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c41d9: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c41e4: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c41fd: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4209: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3890;

    // 0x1407c4268: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4030;

    // 0x1407c42a3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4118;

    // 0x1407c42c0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeeb07cf623ef6be9;

    // 0x1407c42c6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4163;

    // 0x1407c42da: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeeb07cf623ef6bea;

    // 0x1407c4336: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4193;

    // 0x1407c4354: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4088;

    // 0x1407c438d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t366;
    *(uint8_t*)0x7fff001fece6 = t367;
    *(uint8_t*)0x7fff001fece5 = t368;
    *(uint8_t*)0x7fff001fece4 = t369;
    *(uint8_t*)0x7fff001fece3 = t370;
    *(uint8_t*)0x7fff001fece2 = t371;
    *(uint8_t*)0x7fff001fece1 = t372;
    *(uint64_t*)0x7fff001fece0 = v4395;

    // 0x1407c4420: cmp r11, rbx
    *(bytes<0>*)<sym> = t373;

    // 0x1407c4423: mov ebx, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x1407c4426: adc ebx, 0
    *(bytes<0>*)<sym> = t375;

    // 0x1407c4449: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x86;
    *(uint8_t*)0x7fff001fecce = 0xa2;
    *(uint8_t*)0x7fff001feccd = 0x9;
    *(uint8_t*)0x7fff001feccc = 0x47;
    *(uint8_t*)0x7fff001feccb = 0xa6;
    *(uint8_t*)0x7fff001fecca = 0x9a;
    *(uint8_t*)0x7fff001fecc9 = 0x7f;
    *(uint64_t*)0x7fff001fecc8 = v4633;

    // 0x1407c448c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4698;

    // 0x1407c44ae: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c44c0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x65;
    *(uint8_t*)0x7fff001fed06 = 0x5;
    *(uint8_t*)0x7fff001fed05 = 0xfe;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0xaa;
    *(uint8_t*)0x7fff001fed02 = 0x4b;
    *(uint8_t*)0x7fff001fed01 = 0x60;
    *(uint64_t*)0x7fff001fed00 = v4754;

    // 0x1407c44fb: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0xb5;
    *(uint64_t*)0x7fff001fecd0 = v4830;

    // 0x1407c4512: cmp rcx, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1407c4515: adc r8d, 0
    *(bytes<0>*)<sym> = t377;

    // 0x1407c4621: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c470b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5454;

    // 0x1407c4724: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0xac;
    *(uint8_t*)0x7fff001fed7e = 0x2b;
    *(uint8_t*)0x7fff001fed7d = 0x6a;
    *(uint8_t*)0x7fff001fed7c = 0x9b;
    *(uint32_t*)0x7fff001fed7c = 0xac2b6a9b;

    // 0x1407c472d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t378;
    *(uint8_t*)0x7fff001fecc6 = t379;
    *(uint8_t*)0x7fff001fecc5 = t380;
    *(uint8_t*)0x7fff001fecc4 = t381;
    *(uint8_t*)0x7fff001fecc3 = t382;
    *(uint8_t*)0x7fff001fecc2 = t383;
    *(uint8_t*)0x7fff001fecc1 = t384;
    *(uint64_t*)0x7fff001fecc0 = v5495;

    // 0x1407c4784: cmp r15, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x1407c47af: and edx, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x1407c47b1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t387;
    *(uint8_t*)0x7fff001fed5e = t388;
    *(uint8_t*)0x7fff001fed5d = t389;
    *(uint8_t*)0x7fff001fed5c = t390;
    *(uint8_t*)0x7fff001fed5b = t391;
    *(uint8_t*)0x7fff001fed5a = t392;
    *(uint8_t*)0x7fff001fed59 = t393;
    *(uint64_t*)0x7fff001fed58 = v5657;

    // 0x1407c487d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x34;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xf1;
    *(uint8_t*)0x7fff001fedcc = 0x2;
    *(uint8_t*)0x7fff001fedcb = 0x23;
    *(uint8_t*)0x7fff001fedca = 0x6c;
    *(uint8_t*)0x7fff001fedc9 = 0x72;
    *(uint64_t*)0x7fff001fedc8 = v5469;

    // 0x1407c488a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5915;

    // 0x1407c48b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5958;

    // 0x1407c491d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6102;

    // 0x1407c4929: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6119;

    // 0x1407c4a51: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6442;

    // 0x1407c4a67: or ecx, edi
    *(bytes<0>*)<sym> = t394;

    // 0x1407c4a6f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6478;

    // 0x1407c4aa6: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x5a;
    *(uint8_t*)0x7fff001fecee = 0x60;
    *(uint8_t*)0x7fff001feced = 0x9d;
    *(uint8_t*)0x7fff001fecec = 0x88;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0xe9;
    *(uint8_t*)0x7fff001fece9 = 0x4c;
    *(uint64_t*)0x7fff001fece8 = v6551;

    // 0x1407c4aed: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t395;
    *(uint8_t*)0x7fff001fed0e = t396;
    *(uint8_t*)0x7fff001fed0d = t397;
    *(uint8_t*)0x7fff001fed0c = t398;
    *(uint8_t*)0x7fff001fed0b = t399;
    *(uint8_t*)0x7fff001fed0a = t400;
    *(uint8_t*)0x7fff001fed09 = t401;
    *(uint64_t*)0x7fff001fed08 = v6659;

    // 0x1407c4b1e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x1407c4b28: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6751;

    // 0x1407c4b5b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6814;

    // 0x1407c4b81: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6863;

    // 0x1407c4b8d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6804;

    // 0x1407c4ba8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6924;

    // 0x1407c4bb1: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1407c4bbe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6960;

    // 0x1407c4bd4: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0xc;
    *(uint8_t*)0x7fff001fed81 = 0x87;
    *(uint8_t*)0x7fff001fed80 = 0xa2;
    *(uint32_t*)0x7fff001fed80 = 0xc87a2;

    // 0x1407c4bdc: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4be1: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0xc;
    *(uint8_t*)0x7fff001fed21 = 0x87;
    *(uint64_t*)0x7fff001fed20 = v6920;

    // 0x1407c4beb: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1407c4bee: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xc87a2;

    // 0x1407c4c50: cmp qword ptr [rbp - 0x70], rdx
    *(bytes<0>*)<sym> = v6751;

    // 0x1407c4c64: cmp r14, rdx
    *(bytes<0>*)<sym> = v6832;

    // 0x1407c4c78: cmp esi, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = 0x41cbc;

    // 0x1407c4c9a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4cab: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4cf4: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffe07f91;

    // 0x1407c4cfe: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4d12: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7486;

    // 0x1407c4d23: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4d5a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7592;

    // 0x1407c4e71: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4e90: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7931;

    // 0x1407c4ee3: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7630;

    // 0x1407c4f25: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8153;

    // 0x1407c4f2c: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t402;
    *(uint8_t*)0x7fff001feda6 = t403;
    *(uint8_t*)0x7fff001feda5 = t404;
    *(uint8_t*)0x7fff001feda4 = t405;
    *(uint8_t*)0x7fff001feda3 = t406;
    *(uint8_t*)0x7fff001feda2 = t407;
    *(uint8_t*)0x7fff001feda1 = t408;
    *(uint64_t*)0x7fff001feda0 = v8175;

    // 0x1407c4f39: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8196;

    // 0x1407c4f61: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t409;
    *(uint8_t*)0x7fff001fedf6 = t410;
    *(uint8_t*)0x7fff001fedf5 = t411;
    *(uint8_t*)0x7fff001fedf4 = t412;
    *(uint8_t*)0x7fff001fedf3 = t413;
    *(uint8_t*)0x7fff001fedf2 = t414;
    *(uint8_t*)0x7fff001fedf1 = t415;
    *(uint64_t*)0x7fff001fedf0 = v8258;

    // 0x1407c4f70: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t416;
    *(uint8_t*)0x7fff001fed9e = t417;
    *(uint8_t*)0x7fff001fed9d = t418;
    *(uint8_t*)0x7fff001fed9c = t419;
    *(uint8_t*)0x7fff001fed9b = t420;
    *(uint8_t*)0x7fff001fed9a = t421;
    *(uint8_t*)0x7fff001fed99 = t422;
    *(uint64_t*)0x7fff001fed98 = v8281;

    // 0x1407c4f90: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v8312;

    // 0x1407c4faa: cmp dword ptr [rbp - 0xb0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c4fd8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8397;

    // 0x1407c5024: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407c5038: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffffffe0;

    // 0x1407c5041: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xfffffb40;

    // 0x1407c505f: mov qword ptr [rax + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v8566;

    // 0x1407c506a: test ecx, 0x1fffe1
    *(bytes<0>*)<sym> = 0x1ffb40;

    // 0x1407c509b: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c50af: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c50c9: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c50e5: mov dword ptr [r14 + r9], r13d
    *(uint8_t*)0x7fff001fed8b = 0xac;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0x6a;
    *(uint8_t*)0x7fff001fed88 = 0x9b;
    *(uint32_t*)0x7fff001fed88 = 0xac2b6a9b;

    // 0x1407c50f4: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c50fa: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c5109: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c516d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c5175: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1407c51a8: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c51af: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c51c0: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1407c51cb: test ecx, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x1407c5326: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c534a: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c5358: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c5369: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v9598;

    // 0x1407c536d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1f;
    *(uint8_t*)0x7fff001fee4b = 0x80;
    *(uint8_t*)0x7fff001fee4a = 0x6f;
    *(uint8_t*)0x7fff001fee49 = 0x20;
    *(uint64_t*)0x7fff001fee48 = v8000;

    // 0x1407c5379: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v9622;

    // 0x1407c5382: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t437;
    *(uint8_t*)0x7fff001fee8e = t438;
    *(uint8_t*)0x7fff001fee8d = t439;
    *(uint8_t*)0x7fff001fee8c = t440;
    *(uint8_t*)0x7fff001fee8b = t441;
    *(uint8_t*)0x7fff001fee8a = t442;
    *(uint8_t*)0x7fff001fee89 = t443;
    *(uint64_t*)0x7fff001fee88 = v9635;

    // 0x1407c538e: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v9648;

    // 0x1407c5397: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9661;

    // 0x1407c539f: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x3;
    *(uint8_t*)0x7fff001fef2a = 0x8c;
    *(uint8_t*)0x7fff001fef29 = 0x87;
    *(uint64_t*)0x7fff001fef28 = v9262;

    // 0x1407c53a7: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x7e;
    *(uint8_t*)0x7fff001fef36 = 0x1;
    *(uint8_t*)0x7fff001fef35 = 0xbc;
    *(uint8_t*)0x7fff001fef34 = 0x83;
    *(uint8_t*)0x7fff001fef33 = 0x97;
    *(uint8_t*)0x7fff001fef32 = 0x8c;
    *(uint8_t*)0x7fff001fef31 = 0x87;
    *(uint64_t*)0x7fff001fef30 = v9403;

    // 0x1407c53af: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t451;
    *(uint8_t*)0x7fff001fef46 = t452;
    *(uint8_t*)0x7fff001fef45 = t453;
    *(uint8_t*)0x7fff001fef44 = t454;
    *(uint8_t*)0x7fff001fef43 = t455;
    *(uint8_t*)0x7fff001fef42 = t456;
    *(uint8_t*)0x7fff001fef41 = t457;
    *(uint64_t*)0x7fff001fef40 = v9497;

    // 0x1407c53b7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t458;
    *(uint8_t*)0x7fff001fef66 = t459;
    *(uint8_t*)0x7fff001fef65 = t460;
    *(uint8_t*)0x7fff001fef64 = t461;
    *(uint8_t*)0x7fff001fef63 = t462;
    *(uint8_t*)0x7fff001fef62 = t463;
    *(uint8_t*)0x7fff001fef61 = t464;
    *(uint64_t*)0x7fff001fef60 = v9489;

    // 0x1407c5466: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t465;
    *(uint8_t*)0x7fff001fef9e = t466;
    *(uint8_t*)0x7fff001fef9d = t467;
    *(uint8_t*)0x7fff001fef9c = t468;
    *(uint8_t*)0x7fff001fef9b = t469;
    *(uint8_t*)0x7fff001fef9a = t470;
    *(uint8_t*)0x7fff001fef99 = t471;
    *(uint64_t*)0x7fff001fef98 = v9914;

    // 0x1407c54a2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10001;

    // 0x1407c5529: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10126;

    // 0x1407c554c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10153;

    // 0x1407c556f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10180;

    // 0x1407c55a5: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t472;
    *(uint8_t*)0x7fff001feff6 = t473;
    *(uint8_t*)0x7fff001feff5 = t474;
    *(uint8_t*)0x7fff001feff4 = t475;
    *(uint8_t*)0x7fff001feff3 = t476;
    *(uint8_t*)0x7fff001feff2 = t477;
    *(uint8_t*)0x7fff001feff1 = t478;
    *(uint64_t*)0x7fff001feff0 = v10245;

    // 0x140495fc6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140495fcb;

    // 0x140495fd3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140495fd7;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v10484;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v10492;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v10524;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t500;
    *(uint8_t*)0x7fff001fefde = t501;
    *(uint8_t*)0x7fff001fefdd = t502;
    *(uint8_t*)0x7fff001fefdc = t503;
    *(uint8_t*)0x7fff001fefdb = t504;
    *(uint8_t*)0x7fff001fefda = t505;
    *(uint8_t*)0x7fff001fefd9 = t506;
    *(uint64_t*)0x7fff001fefd8 = v10522;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0xffffffffffffffe7 = 0x7e;
    *(uint8_t*)0xffffffffffffffe6 = 0x1;
    *(uint8_t*)0xffffffffffffffe5 = 0xbc;
    *(uint8_t*)0xffffffffffffffe4 = 0x83;
    *(uint8_t*)0xffffffffffffffe3 = 0x97;
    *(uint8_t*)0xffffffffffffffe2 = 0x8c;
    *(uint8_t*)0xffffffffffffffe1 = 0x87;
    *(uint64_t*)0xffffffffffffffe0 = v10670;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084095d72: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = 0x92;
```
