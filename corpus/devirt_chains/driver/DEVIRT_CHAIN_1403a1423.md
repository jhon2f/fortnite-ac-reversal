# Devirtualized pseudocode — chain driver_1403a1423

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1423` |
| seed | `0x1f4d87f1cd0dca34` |
| insns_emulated | `3250` |
| expected_insns | `856` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x85af469fdcc17fe5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 821 |
| raw mem_writes | 5639 |
| stmts after lifting | 1880 |
| constant-only writes before fold | 990 |
| constant-only writes after fold  | 990 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 504 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x85af469fdcc16dad
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x85af469fdcc17fe7
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3014 ^ v3010)
    t3 = (v3016 * v3010)
    t4 = (v3027 >> 0x3c)
    t5 = (v3036 >> 0x20)
    t6 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
    t7 = (v3045 ^ v3023)
    t8 = (v3061 ^ v3059)
    t9 = (v3063 * v3059)
   t10 = (v3074 >> 0x3c)
   t11 = (v3083 >> 0x20)
   t12 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t13 = (v3052 * v3010)
   t14 = (v3092 ^ v3070)
   t15 = (v3103 * v3059)
   t16 = (v3110 ^ v3099)
   t17 = (v3123 ^ v3121)
   t18 = (v3125 * v3121)
   t19 = (v3136 >> 0x3c)
   t20 = (v3145 >> 0x20)
   t21 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t22 = (v3161 + v3114)
   t23 = (v3154 ^ v3132)
   t24 = (v3171 * v3121)
   t25 = (v3178 ^ v3099)
   t26 = (v3189 ^ v3182)
   t27 = (v3200 ^ v3198)
   t28 = (v3213 * v3198)
   t29 = (v3224 >> 0x3c)
   t30 = (v3233 >> 0x20)
   t31 = (v3235 >> (zext<64>(extract<7:0>(v3226)) & 0x3f))
   t32 = (v3242 ^ v3220)
   t33 = (v3249 * v3198)
   t34 = (v3256 ^ v3099)
   t35 = (v3267 ^ v3260)
   t36 = (v3269 | v3191)
   t37 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t38 = (v3012 ^ v3292)
   t39 = (v3294 * v3292)
   t40 = (v3305 >> 0x3c)
   t41 = (v3314 >> 0x20)
   t42 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t43 = (v3323 ^ v3301)
   t44 = (v3330 * v3292)
   t45 = (v3337 ^ v3099)
   t46 = zext<?>(v3412)
   t47 = concat(0x0, ((v3356 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3458)
   t49 = (v3459 * v3163)
   t50 = (v3439 + v3470)
   t51 = (v4391 ^ v4387)
   t52 = (v4393 * v4387)
   t53 = (v4404 >> 0x3c)
   t54 = (v4413 >> 0x20)
   t55 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t56 = (v4422 ^ v4400)
   t57 = (v4448 * v4387)
   t58 = (v4461 ^ v4459)
   t59 = (v4463 * v4459)
   t60 = (v4474 >> 0x3c)
   t61 = (v4483 >> 0x20)
   t62 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t63 = (v4492 ^ v4470)
   t64 = (v4499 * v4459)
   t65 = (v4506 ^ v4455)
   t66 = (v4517 ^ v4510)
   t67 = (v4541 ^ v4539)
   t68 = (v4543 * v4539)
   t69 = (v4554 >> 0x3c)
   t70 = (v4563 >> 0x20)
   t71 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t72 = (v4572 ^ v4550)
   t73 = (v4579 * v4539)
   t74 = (v4586 ^ v4455)
   t75 = (v4597 ^ v4590)
   t76 = (v4665 - v4667)
   t77 = (v4681 | v4599)
   t78 = concat(extract<63:8>(v4599), ((v4688 == 1) ? 0x1 : 0x0))
   t79 = (v4694 ^ v4692)
   t80 = (v4696 * v4692)
   t81 = (v4707 >> 0x3c)
   t82 = (v4716 >> 0x20)
   t83 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t84 = (v4725 ^ v4703)
   t85 = (v4732 * v4692)
   t86 = concat(0x0, (0x1 & ((v4688 == 1) ? 0x1 : 0x0)))
   t87 = (v4739 ^ v4455)
   t88 = (v4757 ^ v4750)
   t89 = concat(0x0, ((v4771 == 1) ? 0x1 : 0x0))
   t90 = (v4790 ^ v4788)
   t91 = (v4792 * v4788)
   t92 = (v4803 >> 0x3c)
   t93 = (v4812 >> 0x20)
   t94 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t95 = zext<?>(v4829)
   t96 = zext<?>(v4832)
   t97 = (v4821 ^ v4799)
   t98 = (v4851 * v4788)
   t99 = (v4858 ^ v4455)
  t100 = (v4862 - v4667)
  t101 = (v4869 - v4677)
  t102 = (v4885 + v4877)
  t103 = (v4887 * v4833)
  t104 = (v4895 + v4677)
  t105 = (v4899 + v4667)
  t106 = (v5109 - v5107)
  t107 = (v5312 - v4667)
  t108 = (v5327 + v5319)
  t109 = (v5329 - v4899)
  t110 = (v5393 ^ v5389)
  t111 = (v5395 * v5389)
  t112 = (v5406 >> 0x3c)
  t113 = (v5415 >> 0x20)
  t114 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t115 = (v5431 - v5381)
  t116 = (v5424 ^ v5402)
  t117 = (v5441 * v5389)
  t118 = (v5454 ^ v5452)
  t119 = (v5456 * v5452)
  t120 = (v5467 >> 0x3c)
  t121 = (v5476 >> 0x20)
  t122 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t123 = (v5485 ^ v5463)
  t124 = (v5492 * v5452)
  t125 = (v5499 ^ v5448)
  t126 = (v5510 ^ v5503)
  t127 = (v5521 ^ v5519)
  t128 = (v5523 * v5519)
  t129 = (v5534 >> 0x3c)
  t130 = (v5543 >> 0x20)
  t131 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t132 = (v5552 ^ v5530)
  t133 = (v5559 * v5519)
  t134 = (v5566 ^ v5448)
  t135 = (v5577 ^ v5570)
  t136 = (v5579 | v5512)
  t137 = concat(extract<63:8>(v5512), ((v5612 == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v5512), 0x0)
  t139 = (v5625 ^ v5623)
  t140 = (v5627 * v5623)
  t141 = (v5638 >> 0x3c)
  t142 = (v5647 >> 0x20)
  t143 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t144 = (v5656 ^ v5634)
  t145 = (v5663 * v5623)
  t146 = (v5670 ^ v5448)
  t147 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
  t148 = (v5711 ^ v5709)
  t149 = (v5713 * v5709)
  t150 = (v5724 >> 0x3c)
  t151 = (v5733 >> 0x20)
  t152 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t153 = (v5742 ^ v5720)
  t154 = (v5749 * v5709)
  t155 = (v5756 ^ v5448)
  t156 = (v5760 - v3466)
  t157 = (v5775 - v4899)
  t158 = (v4899 + v3530)
  t159 = (v5833 + v5825)
  t160 = (v5817 + v5843)
  t161 = (v5880 * v5876)
  t162 = (v5886 * v5878)
  t163 = (v5878 * v5897)
  t164 = (v5903 + v5882)
  t165 = (v5899 + v5913)
  t166 = (v5893 - v5913)
  t167 = (v5882 - v5913)
  t168 = (v5925 * v4833)
  t169 = (v5933 + v5954)
  t170 = (v5947 + v5956)
  t171 = (v5958 - v5941)
  t172 = (v5974 + v5966)
  t173 = (v5984 + v5933)
  t174 = (v5998 + v5956)
  t175 = (v5917 + v5941)
  t176 = (v5988 - v5941)
  t177 = (v6007 - v5941)
  t178 = (v6069 + v6053)
  t179 = (v6093 + v6085)
  t180 = (v6150 + v6142)
  t181 = (v6174 - v6181)
  t182 = (v6191 + v6183)
  t183 = (v6218 - v6181)
  t184 = (v6243 + v6235)
  t185 = (v6274 | v4599)
  t186 = concat(extract<63:8>(v6181), 0x1)
  t187 = concat(extract<63:8>(v6181), 0x9b)
  t188 = concat(extract<63:8>(v6233), 0x1)
  t189 = concat(extract<63:8>(v6233), 0x9b)
  t190 = (v6276 | v4519)
  t191 = concat(extract<63:8>(v6164), ((v6324 == 0) ? 0x1 : 0x0))
  t192 = concat(extract<63:8>(v6164), (((v6324 == 0) ? 0x1 : 0x0) & 0x9a))
  t193 = zext<?>(v6380)
  t194 = zext<?>(v6392)
  t195 = zext<?>(v6401)
  t196 = (v6415 * v6404)
  t197 = (v6419 + v6413)
  t198 = (v6442 * v6444)
  t199 = (v6446 * v6404)
  t200 = (v6450 + v6444)
  t201 = (v6532 * v6534)
  t202 = (v6512 + v6536)
  t203 = -(v6540)
  t204 = (v6550 + v2991)
  t205 = -(v6578)
  t206 = (v6594 + v6586)
  t207 = (v6516 + v6570)
  t208 = (v6524 - v6570)
  t209 = -(v6664)
  t210 = (v6707 - v6714)
  t211 = (v6724 + v6716)
  t212 = (v6740 - v6714)
  t213 = (v6765 + v6757)
  t214 = (v6804 + v6812)
  t215 = (v6832 + v6830)
  t216 = (v6534 | v6510)
  t217 = (v6872 * v6865)
  t218 = (v6882 * v6878)
  t219 = (v6894 + v6890)
  t220 = (v6930 + v6922)
  t221 = (v6874 + v2792)
  t222 = (v6996 + v6988)
  t223 = (v6998 + v5857)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v3012)
  t309 = extract<55:48>(v3012)
  t310 = extract<47:40>(v3012)
  t311 = extract<39:32>(v3012)
  t312 = extract<31:24>(v3012)
  t313 = extract<23:16>(v3012)
  t314 = extract<15:8>(v3012)
  t315 = (v3341 - v3348)
  t316 = extract<63:56>(v3358)
  t317 = extract<55:48>(v3358)
  t318 = extract<47:40>(v3358)
  t319 = extract<39:32>(v3358)
  t320 = extract<31:24>(v3358)
  t321 = extract<23:16>(v3358)
  t322 = extract<15:8>(v3358)
  t323 = extract<63:56>(v3371)
  t324 = extract<55:48>(v3371)
  t325 = extract<47:40>(v3371)
  t326 = extract<39:32>(v3371)
  t327 = extract<31:24>(v3371)
  t328 = extract<23:16>(v3371)
  t329 = extract<15:8>(v3371)
  t330 = extract<63:56>(v3397)
  t331 = extract<55:48>(v3397)
  t332 = extract<47:40>(v3397)
  t333 = extract<39:32>(v3397)
  t334 = extract<31:24>(v3397)
  t335 = extract<23:16>(v3397)
  t336 = extract<15:8>(v3397)
  t337 = extract<31:0>(v2403)
  t338 = extract<63:56>(v3413)
  t339 = extract<55:48>(v3413)
  t340 = extract<47:40>(v3413)
  t341 = extract<39:32>(v3413)
  t342 = extract<63:56>(v3426)
  t343 = extract<55:48>(v3426)
  t344 = extract<47:40>(v3426)
  t345 = extract<39:32>(v3426)
  t346 = extract<31:24>(v3426)
  t347 = extract<23:16>(v3426)
  t348 = extract<15:8>(v3426)
  t349 = (extract<31:0>(v3456) & extract<31:0>(v3290))
  t350 = extract<63:56>(v3466)
  t351 = extract<55:48>(v3466)
  t352 = extract<47:40>(v3466)
  t353 = extract<39:32>(v3466)
  t354 = extract<31:24>(v3466)
  t355 = extract<23:16>(v3466)
  t356 = extract<15:8>(v3466)
  t357 = extract<63:56>(v3530)
  t358 = extract<55:48>(v3530)
  t359 = extract<47:40>(v3530)
  t360 = extract<39:32>(v3530)
  t361 = extract<31:24>(v3530)
  t362 = extract<23:16>(v3530)
  t363 = extract<15:8>(v3530)
  t364 = extract<63:56>(v4519)
  t365 = extract<55:48>(v4519)
  t366 = extract<47:40>(v4519)
  t367 = extract<39:32>(v4519)
  t368 = extract<31:24>(v4519)
  t369 = extract<23:16>(v4519)
  t370 = extract<15:8>(v4519)
  t371 = extract<63:56>(v4599)
  t372 = extract<55:48>(v4599)
  t373 = extract<47:40>(v4599)
  t374 = extract<39:32>(v4599)
  t375 = extract<31:24>(v4599)
  t376 = extract<23:16>(v4599)
  t377 = extract<15:8>(v4599)
  t378 = extract<63:56>(v4766)
  t379 = extract<55:48>(v4766)
  t380 = extract<47:40>(v4766)
  t381 = extract<39:32>(v4766)
  t382 = extract<31:24>(v4766)
  t383 = extract<23:16>(v4766)
  t384 = extract<15:8>(v4766)
  t385 = (0x1 & ((v4688 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v4828)
  t387 = (extract<31:0>(v4786) & v4829)
  t388 = extract<63:56>(v4833)
  t389 = extract<55:48>(v4833)
  t390 = extract<47:40>(v4833)
  t391 = extract<39:32>(v4833)
  t392 = extract<31:24>(v4832)
  t393 = extract<23:16>(v4832)
  t394 = extract<15:8>(v4832)
  t395 = extract<63:56>(v5329)
  t396 = extract<55:48>(v5329)
  t397 = extract<47:40>(v5329)
  t398 = extract<39:32>(v5329)
  t399 = extract<31:24>(v5329)
  t400 = extract<23:16>(v5329)
  t401 = extract<15:8>(v5329)
  t402 = (v5674 - v5681)
  t403 = extract<63:56>(v5857)
  t404 = extract<55:48>(v5857)
  t405 = extract<47:40>(v5857)
  t406 = extract<39:32>(v5857)
  t407 = extract<31:24>(v5857)
  t408 = extract<23:16>(v5857)
  t409 = extract<15:8>(v5857)
  t410 = extract<63:56>(v6328)
  t411 = extract<55:48>(v6328)
  t412 = extract<47:40>(v6328)
  t413 = extract<39:32>(v6328)
  t414 = extract<31:24>(v6328)
  t415 = extract<23:16>(v6328)
  t416 = extract<15:8>(v6328)
  t417 = extract<63:56>(v6164)
  t418 = extract<55:48>(v6164)
  t419 = extract<47:40>(v6164)
  t420 = extract<39:32>(v6164)
  t421 = extract<31:24>(v6164)
  t422 = extract<23:16>(v6164)
  t423 = extract<15:8>(v6164)
  t424 = extract<63:56>(v6266)
  t425 = extract<55:48>(v6266)
  t426 = extract<47:40>(v6266)
  t427 = extract<39:32>(v6266)
  t428 = extract<31:24>(v6266)
  t429 = extract<23:16>(v6266)
  t430 = extract<15:8>(v6266)
  t431 = (((v6324 == 0) ? 0x1 : 0x0) & 0x9a)
  t432 = zext<?>(v6379)
  t433 = (0x9b & v6380)
  t434 = extract<7:0>(v6392)
  t435 = zext<?>(v6400)
  t436 = extract<63:56>(v6423)
  t437 = extract<55:48>(v6423)
  t438 = extract<47:40>(v6423)
  t439 = extract<39:32>(v6423)
  t440 = extract<31:24>(v6423)
  t441 = extract<23:16>(v6423)
  t442 = extract<15:8>(v6423)
  t443 = extract<63:56>(v6454)
  t444 = extract<55:48>(v6454)
  t445 = extract<47:40>(v6454)
  t446 = extract<39:32>(v6454)
  t447 = extract<31:24>(v6454)
  t448 = extract<23:16>(v6454)
  t449 = extract<15:8>(v6454)
  t450 = extract<63:56>(v6684)
  t451 = extract<55:48>(v6684)
  t452 = extract<47:40>(v6684)
  t453 = extract<39:32>(v6684)
  t454 = extract<31:24>(v6684)
  t455 = extract<23:16>(v6684)
  t456 = extract<15:8>(v6684)
  t457 = extract<63:56>(v6779)
  t458 = extract<55:48>(v6779)
  t459 = extract<47:40>(v6779)
  t460 = extract<39:32>(v6779)
  t461 = extract<31:24>(v6779)
  t462 = extract<23:16>(v6779)
  t463 = extract<15:8>(v6779)
  t464 = extract<63:56>(v6846)
  t465 = extract<55:48>(v6846)
  t466 = extract<47:40>(v6846)
  t467 = extract<39:32>(v6846)
  t468 = extract<31:24>(v6846)
  t469 = extract<23:16>(v6846)
  t470 = extract<15:8>(v6846)
  t471 = extract<7:0>(v7072)
  t472 = (0x2 * extract<7:0>(v7072))
  t473 = (0x3 * extract<7:0>(v7072))
  t474 = (0x4 * extract<7:0>(v7072))
  t475 = (0x5 * extract<7:0>(v7072))
  t476 = (0x6 * extract<7:0>(v7072))
  t477 = (0x7 * extract<7:0>(v7072))
  t478 = (0x8 * extract<7:0>(v7072))
  t479 = (0x9 * extract<7:0>(v7072))
  t480 = (0xa * extract<7:0>(v7072))
  t481 = (0xb * extract<7:0>(v7072))
  t482 = (0xc * extract<7:0>(v7072))
  t483 = (0xd * extract<7:0>(v7072))
  t484 = (0xe * extract<7:0>(v7072))
  t485 = (0xf * extract<7:0>(v7072))
  t486 = (0x10 * extract<7:0>(v7072))
  t487 = (0x11 * extract<7:0>(v7072))
  t488 = (0x12 * extract<7:0>(v7072))
  t489 = (0x13 * extract<7:0>(v7072))
  t490 = (0x14 * extract<7:0>(v7072))
  t491 = (0x15 * extract<7:0>(v7072))
  t492 = (0x16 * extract<7:0>(v7072))
  t493 = (0x17 * extract<7:0>(v7072))
  t494 = (0x18 * extract<7:0>(v7072))
  t495 = (0x19 * extract<7:0>(v7072))
  t496 = (0x1a * extract<7:0>(v7072))
  t497 = (0x1b * extract<7:0>(v7072))
  t498 = (0x1c * extract<7:0>(v7072))
  t499 = (0x1d * extract<7:0>(v7072))
  t500 = (0x1e * extract<7:0>(v7072))
  t501 = (0x1f * extract<7:0>(v7072))
  t502 = (0x20 * extract<7:0>(v7072))
  t503 = (0x21 * extract<7:0>(v7072))
  t504 = (0x22 * extract<7:0>(v7072))
  t505 = (0x23 * extract<7:0>(v7072))
  t506 = (0x24 * extract<7:0>(v7072))
  t507 = (0x25 * extract<7:0>(v7072))
  t508 = (0x26 * extract<7:0>(v7072))
  t509 = (0x27 * extract<7:0>(v7072))
  t510 = (0x28 * extract<7:0>(v7072))
  t511 = (0x29 * extract<7:0>(v7072))
  t512 = (0x2a * extract<7:0>(v7072))
  t513 = (0x2b * extract<7:0>(v7072))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422e8d79: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427aa438: mov rbp, rsp
    rbp = v2770;

    // 0x1427aa442: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1427aa44a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1427aa469: mov rsi, r14
    rsi = v2807;

    // 0x1427aa4a5: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1427aa4d2: setb bl
    rbx = t1;

    // 0x1427aa4d8: or bl, r8b
    rbx = t1;

    // 0x1427aa4e2: imul rcx, rax
    rcx = v2827;

    // 0x1427aa4e9: mov r13, rdi
    r13 = v2792;

    // 0x1427aa51e: mov rax, r10
    rax = v2879;

    // 0x1427aa521: mov r9, r10
    r9 = v2879;

    // 0x1427aa524: xor r9, r8
    r9 = t2;

    // 0x1427aa527: imul r9, r8
    r9 = t3;

    // 0x1427aa52b: mov rcx, r9
    rcx = v3023;

    // 0x1427aa52e: shr rcx, 0x3c
    rcx = t4;

    // 0x1427aa532: mov rdi, r9
    rdi = v3023;

    // 0x1427aa535: shr rdi, 0x20
    rdi = t5;

    // 0x1427aa539: shr rdi, cl
    rdi = t6;

    // 0x1427aa53c: xor rdi, r9
    rdi = t7;

    // 0x1427aa549: mov r11, r10
    r11 = v2879;

    // 0x1427aa54c: xor r11, r9
    r11 = t8;

    // 0x1427aa54f: imul r11, r9
    r11 = t9;

    // 0x1427aa553: mov rcx, r11
    rcx = v3070;

    // 0x1427aa556: shr rcx, 0x3c
    rcx = t10;

    // 0x1427aa55a: mov r10, r11
    r10 = v3070;

    // 0x1427aa55d: shr r10, 0x20
    r10 = t11;

    // 0x1427aa561: shr r10, cl
    r10 = t12;

    // 0x1427aa564: imul rdi, r8
    rdi = t13;

    // 0x1427aa568: xor r10, r11
    r10 = t14;

    // 0x1427aa56b: imul r10, r9
    r10 = t15;

    // 0x1427aa56f: xor r10, rdi
    r10 = t16;

    // 0x1427aa57c: mov r11, rax
    r11 = v3012;

    // 0x1427aa57f: xor r11, r8
    r11 = t17;

    // 0x1427aa582: imul r11, r8
    r11 = t18;

    // 0x1427aa586: mov rcx, r11
    rcx = v3132;

    // 0x1427aa589: shr rcx, 0x3c
    rcx = t19;

    // 0x1427aa58d: mov rbx, r11
    rbx = v3132;

    // 0x1427aa590: shr rbx, 0x20
    rbx = t20;

    // 0x1427aa594: shr rbx, cl
    rbx = t21;

    // 0x1427aa5a1: add r9, r10
    r9 = t22;

    // 0x1427aa5a4: xor rbx, r11
    rbx = t23;

    // 0x1427aa5a7: imul rbx, r8
    rbx = t24;

    // 0x1427aa5ab: xor rbx, rdi
    rbx = t25;

    // 0x1427aa5b8: xor r8, rbx
    r8 = t26;

    // 0x1427aa5c5: mov r11, rax
    r11 = v3012;

    // 0x1427aa5cc: xor r11, r10
    r11 = t27;

    // 0x1427aa5cf: imul r11, r10
    r11 = t28;

    // 0x1427aa5d3: mov rcx, r11
    rcx = v3220;

    // 0x1427aa5d6: shr rcx, 0x3c
    rcx = t29;

    // 0x1427aa5da: mov rbx, r11
    rbx = v3220;

    // 0x1427aa5dd: shr rbx, 0x20
    rbx = t30;

    // 0x1427aa5e1: shr rbx, cl
    rbx = t31;

    // 0x1427aa5e4: xor rbx, r11
    rbx = t32;

    // 0x1427aa5e7: imul rbx, r10
    rbx = t33;

    // 0x1427aa5eb: xor rbx, rdi
    rbx = t34;

    // 0x1427aa5f8: xor rcx, rbx
    rcx = t35;

    // 0x1427aa5fe: or rcx, r8
    rcx = t36;

    // 0x1427aa601: sete r10b
    r10 = t37;

    // 0x1427aa60f: xor rax, r8
    rax = t38;

    // 0x1427aa612: imul rax, r8
    rax = t39;

    // 0x1427aa616: mov rcx, rax
    rcx = v3301;

    // 0x1427aa619: shr rcx, 0x3c
    rcx = t40;

    // 0x1427aa61d: mov rbx, rax
    rbx = v3301;

    // 0x1427aa620: shr rbx, 0x20
    rbx = t41;

    // 0x1427aa624: shr rbx, cl
    rbx = t42;

    // 0x1427aa627: xor rbx, rax
    rbx = t43;

    // 0x1427aa62a: imul rbx, r8
    rbx = t44;

    // 0x1427aa62e: xor rbx, rdi
    rbx = t45;

    // 0x1427aa63e: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1427aa64a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1427aa656: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1427aa665: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427aa674: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1427aa67c: mov ecx, dword ptr [r12 + 0x150]
    rcx = t46;

    // 0x1427aa68b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1427aa69a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1427aa6b1: sete cl
    rcx = t47;

    // 0x1427aa6b4: and ecx, r10d
    rcx = t48;

    // 0x1427aa6b7: imul rcx, r9
    rcx = t49;

    // 0x1427aa6bb: mov rax, rcx
    rax = v3466;

    // 0x1427aa6df: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3502;

    // 0x1427aa6ea: add rdi, rax
    rdi = t50;

    // 0x1427aa71f: mov rsi, rcx
    rsi = v3597;

    // 0x1427aa726: mov rax, r11
    rax = v3384;

    // 0x1427aa750: imul rcx, rsi
    rcx = v3643;

    // 0x1427aa784: mov rax, rdi
    rax = v3614;

    // 0x1427aa792: add rax, rsi
    rax = v3709;

    // 0x1427aa799: sub rdx, rsi
    rdx = v3717;

    // 0x1427aa7a9: mov r10, rax
    r10 = v3758;

    // 0x1427aa7ac: mov rsi, r8
    rsi = v3410;

    // 0x1427aa7bd: mov rax, rsi
    rax = v3770;

    // 0x1427aa7c3: mov rcx, rax
    rcx = v3781;

    // 0x1427aa7f2: mov rdi, rdx
    rdi = v3832;

    // 0x1427aa803: add rax, rcx
    rax = v3786;

    // 0x1427aa83a: mov r12, rax
    r12 = v3869;

    // 0x1427aa841: mov rsi, rax
    rsi = v3869;

    // 0x1427aa886: mov rdx, rax
    rdx = v3869;

    // 0x1427aa905: mov rdx, rax
    rdx = v4279;

    // 0x1427aa922: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1427aa929: mov rsi, rdx
    rsi = v4286;

    // 0x1427aa943: mov r13, qword ptr [rbp - 0x20]
    r13 = v2898;

    // 0x1427aa94b: sub rdx, rcx
    rdx = v4347;

    // 0x1427aa95b: lea rdx, [rsi + rcx]
    rdx = v4317;

    // 0x1427aa964: mov r8, rax
    r8 = v4381;

    // 0x1427aa971: mov r12, qword ptr [rbp - 0x50]
    r12 = v3012;

    // 0x1427aa975: mov rdi, r12
    rdi = v4389;

    // 0x1427aa978: xor rdi, rsi
    rdi = t51;

    // 0x1427aa97b: imul rdi, rsi
    rdi = t52;

    // 0x1427aa97f: mov rcx, rdi
    rcx = v4400;

    // 0x1427aa982: shr rcx, 0x3c
    rcx = t53;

    // 0x1427aa986: mov rax, rdi
    rax = v4400;

    // 0x1427aa989: shr rax, 0x20
    rax = t54;

    // 0x1427aa98d: shr rax, cl
    rax = t55;

    // 0x1427aa990: add r8, rdx
    r8 = v4379;

    // 0x1427aa997: xor rax, rdi
    rax = t56;

    // 0x1427aa99a: imul rax, rsi
    rax = t57;

    // 0x1427aa9a8: mov rsi, r12
    rsi = v4389;

    // 0x1427aa9ab: xor rsi, rdx
    rsi = t58;

    // 0x1427aa9ae: imul rsi, rdx
    rsi = t59;

    // 0x1427aa9b2: mov rcx, rsi
    rcx = v4470;

    // 0x1427aa9b5: shr rcx, 0x3c
    rcx = t60;

    // 0x1427aa9b9: mov rdi, rsi
    rdi = v4470;

    // 0x1427aa9bc: shr rdi, 0x20
    rdi = t61;

    // 0x1427aa9c0: shr rdi, cl
    rdi = t62;

    // 0x1427aa9c3: xor rdi, rsi
    rdi = t63;

    // 0x1427aa9c6: imul rdi, rdx
    rdi = t64;

    // 0x1427aa9ca: xor rdi, rax
    rdi = t65;

    // 0x1427aa9d7: xor rcx, rdi
    rcx = t66;

    // 0x1427aa9da: mov r8, rcx
    r8 = v4519;

    // 0x1427aa9ee: mov rsi, r12
    rsi = v4389;

    // 0x1427aa9f1: xor rsi, rdx
    rsi = t67;

    // 0x1427aa9f4: imul rsi, rdx
    rsi = t68;

    // 0x1427aa9f8: mov rcx, rsi
    rcx = v4550;

    // 0x1427aa9fb: shr rcx, 0x3c
    rcx = t69;

    // 0x1427aa9ff: mov rdi, rsi
    rdi = v4550;

    // 0x1427aaa02: shr rdi, 0x20
    rdi = t70;

    // 0x1427aaa06: shr rdi, cl
    rdi = t71;

    // 0x1427aaa09: xor rdi, rsi
    rdi = t72;

    // 0x1427aaa0c: imul rdi, rdx
    rdi = t73;

    // 0x1427aaa10: xor rdi, rax
    rdi = t74;

    // 0x1427aaa1d: xor rdx, rdi
    rdx = t75;

    // 0x1427aaa33: mov r14, r15
    r14 = v2794;

    // 0x1427aaa3a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3597;

    // 0x1427aaa4f: mov r15, qword ptr [rbp - 0x58]
    r15 = v3466;

    // 0x1427aaa53: sub rsi, r15
    rsi = t76;

    // 0x1427aaa56: imul rsi, rcx
    rsi = v4669;

    // 0x1427aaa5a: mov rcx, r8
    rcx = v4526;

    // 0x1427aaa5d: or rcx, rdx
    rcx = t77;

    // 0x1427aaa60: sete dl
    rdx = t78;

    // 0x1427aaa6d: mov r8, r12
    r8 = v4389;

    // 0x1427aaa70: xor r8, rdi
    r8 = t79;

    // 0x1427aaa73: imul r8, rdi
    r8 = t80;

    // 0x1427aaa77: mov rcx, r8
    rcx = v4703;

    // 0x1427aaa7a: shr rcx, 0x3c
    rcx = t81;

    // 0x1427aaa7e: mov r11, r8
    r11 = v4703;

    // 0x1427aaa81: shr r11, 0x20
    r11 = t82;

    // 0x1427aaa85: shr r11, cl
    r11 = t83;

    // 0x1427aaa88: xor r11, r8
    r11 = t84;

    // 0x1427aaa8b: imul r11, rdi
    r11 = t85;

    // 0x1427aaa8f: and r10b, dl
    r10 = t86;

    // 0x1427aaa92: xor r11, rax
    r11 = t87;

    // 0x1427aaaa1: xor rdx, r11
    rdx = t88;

    // 0x1427aaaab: sete cl
    rcx = t89;

    // 0x1427aaaae: mov r11, rcx
    r11 = v4784;

    // 0x1427aaabb: mov rdi, r12
    rdi = v4389;

    // 0x1427aaabe: xor rdi, rdx
    rdi = t90;

    // 0x1427aaac1: imul rdi, rdx
    rdi = t91;

    // 0x1427aaac5: mov rcx, rdi
    rcx = v4799;

    // 0x1427aaac8: shr rcx, 0x3c
    rcx = t92;

    // 0x1427aaacc: mov r8, rdi
    r8 = v4799;

    // 0x1427aaacf: shr r8, 0x20
    r8 = t93;

    // 0x1427aaad3: shr r8, cl
    r8 = t94;

    // 0x1427aaad6: movzx ecx, r10b
    rcx = t95;

    // 0x1427aaada: and r11d, ecx
    r11 = t96;

    // 0x1427aaae1: xor r8, rdi
    r8 = t97;

    // 0x1427aaae4: imul r8, rdx
    r8 = t98;

    // 0x1427aaae8: xor r8, rax
    r8 = t99;

    // 0x1427aaaeb: sub r8, r15
    r8 = t100;

    // 0x1427aaaee: sub r8, rsi
    r8 = t101;

    // 0x1427aaafb: add rdx, r8
    rdx = t102;

    // 0x1427aaafe: imul rdx, r11
    rdx = t103;

    // 0x1427aab02: add rdx, rsi
    rdx = t104;

    // 0x1427aab0f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3410;

    // 0x1427aab13: mov rax, r9
    rax = v4909;

    // 0x1427aab16: xor rax, rdi
    rax = v4907;

    // 0x1427aab1d: mov rcx, rax
    rcx = v4920;

    // 0x1427aab24: mov rsi, rax
    rsi = v4920;

    // 0x1427aab2b: shr rsi, cl
    rsi = v4935;

    // 0x1427aab3b: mov r11, r9
    r11 = v4909;

    // 0x1427aab3e: xor r11, r8
    r11 = v4956;

    // 0x1427aab45: mov rcx, r11
    rcx = v4967;

    // 0x1427aab4c: mov rax, r11
    rax = v4967;

    // 0x1427aab6e: mov r8, r9
    r8 = v4909;

    // 0x1427aab71: mov rdi, r9
    rdi = v4909;

    // 0x1427aab74: xor r8, r10
    r8 = v5018;

    // 0x1427aab7b: mov rcx, r8
    rcx = v5031;

    // 0x1427aab82: mov r11, r8
    r11 = v5031;

    // 0x1427aabb3: mov r9, r13
    r9 = v4355;

    // 0x1427aabb9: lea r10, [rdx + r15]
    r10 = t105;

    // 0x1427aabc7: sub r13, r10
    r13 = t106;

    // 0x1427aabe6: mov r8, rdi
    r8 = v5022;

    // 0x1427aabe9: xor r8, rsi
    r8 = v5145;

    // 0x1427aabf0: mov rcx, r8
    rcx = v5156;

    // 0x1427aabf7: mov r11, r8
    r11 = v5156;

    // 0x1427aac01: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3729;

    // 0x1427aac05: mov r12, qword ptr [rbp - 0x30]
    r12 = v3854;

    // 0x1427aac09: mov r14, qword ptr [rbp - 0x28]
    r14 = v4429;

    // 0x1427aac39: mov r9, rsi
    r9 = v5243;

    // 0x1427aac4a: xor rdi, rsi
    rdi = v5263;

    // 0x1427aac51: mov rcx, rdi
    rcx = v5272;

    // 0x1427aac58: mov r11, rdi
    r11 = v5272;

    // 0x1427aac6c: sub r11, r15
    r11 = t107;

    // 0x1427aac79: add rbx, r11
    rbx = t108;

    // 0x1427aac80: sub rbx, rdx
    rbx = t109;

    // 0x1427aac83: sub rbx, r13
    rbx = v5348;

    // 0x1427aac92: add r10, rax
    r10 = v5107;

    // 0x1427aac9f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3012;

    // 0x1427aaca3: mov r11, r12
    r11 = v5391;

    // 0x1427aaca6: xor r11, r8
    r11 = t110;

    // 0x1427aaca9: imul r11, r8
    r11 = t111;

    // 0x1427aacad: mov rcx, r11
    rcx = v5402;

    // 0x1427aacb0: shr rcx, 0x3c
    rcx = t112;

    // 0x1427aacb4: mov rax, r11
    rax = v5402;

    // 0x1427aacb7: shr rax, 0x20
    rax = t113;

    // 0x1427aacbb: shr rax, cl
    rax = t114;

    // 0x1427aacc8: sub rsi, r10
    rsi = t115;

    // 0x1427aaccb: xor rax, r11
    rax = t116;

    // 0x1427aacce: imul rax, r8
    rax = t117;

    // 0x1427aacdc: mov r8, r12
    r8 = v5391;

    // 0x1427aacdf: xor r8, rdi
    r8 = t118;

    // 0x1427aace2: imul r8, rdi
    r8 = t119;

    // 0x1427aace6: mov rcx, r8
    rcx = v5463;

    // 0x1427aace9: shr rcx, 0x3c
    rcx = t120;

    // 0x1427aaced: mov r11, r8
    r11 = v5463;

    // 0x1427aacf0: shr r11, 0x20
    r11 = t121;

    // 0x1427aacf4: shr r11, cl
    r11 = t122;

    // 0x1427aacf7: xor r11, r8
    r11 = t123;

    // 0x1427aacfa: imul r11, rdi
    r11 = t124;

    // 0x1427aacfe: xor r11, rax
    r11 = t125;

    // 0x1427aad0b: xor rdi, r11
    rdi = t126;

    // 0x1427aad18: mov r11, r12
    r11 = v5391;

    // 0x1427aad1b: xor r11, r8
    r11 = t127;

    // 0x1427aad1e: imul r11, r8
    r11 = t128;

    // 0x1427aad22: mov rcx, r11
    rcx = v5530;

    // 0x1427aad25: shr rcx, 0x3c
    rcx = t129;

    // 0x1427aad29: mov r15, r11
    r15 = v5530;

    // 0x1427aad2c: shr r15, 0x20
    r15 = t130;

    // 0x1427aad30: shr r15, cl
    r15 = t131;

    // 0x1427aad33: xor r15, r11
    r15 = t132;

    // 0x1427aad36: imul r15, r8
    r15 = t133;

    // 0x1427aad3a: xor r15, rax
    r15 = t134;

    // 0x1427aad47: xor rcx, r15
    rcx = t135;

    // 0x1427aad4a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x1427aad51: mov r9, qword ptr [rbp - 0x18]
    r9 = v2866;

    // 0x1427aad60: mov r10, r8
    r10 = v5599;

    // 0x1427aad63: or rcx, rdi
    rcx = t136;

    // 0x1427aad66: sete dil
    rdi = t137;

    // 0x1427aad6a: and dil, r9b
    rdi = t138;

    // 0x1427aad77: mov r11, r12
    r11 = v5391;

    // 0x1427aad7a: xor r11, r8
    r11 = t139;

    // 0x1427aad7d: imul r11, r8
    r11 = t140;

    // 0x1427aad81: mov rcx, r11
    rcx = v5634;

    // 0x1427aad84: shr rcx, 0x3c
    rcx = t141;

    // 0x1427aad88: mov r15, r11
    r15 = v5634;

    // 0x1427aad8b: shr r15, 0x20
    r15 = t142;

    // 0x1427aad8f: shr r15, cl
    r15 = t143;

    // 0x1427aad92: xor r15, r11
    r15 = t144;

    // 0x1427aad95: imul r15, r8
    r15 = t145;

    // 0x1427aad99: xor r15, rax
    r15 = t146;

    // 0x1427aadac: sete r9b
    r9 = t147;

    // 0x1427aadc1: mov r11, r12
    r11 = v5391;

    // 0x1427aadc4: xor r11, r8
    r11 = t148;

    // 0x1427aadc7: imul r11, r8
    r11 = t149;

    // 0x1427aadcb: mov rcx, r11
    rcx = v5720;

    // 0x1427aadce: shr rcx, 0x3c
    rcx = t150;

    // 0x1427aadd2: mov rdi, r11
    rdi = v5720;

    // 0x1427aadd5: shr rdi, 0x20
    rdi = t151;

    // 0x1427aadd9: shr rdi, cl
    rdi = t152;

    // 0x1427aaddc: xor rdi, r11
    rdi = t153;

    // 0x1427aaddf: imul rdi, r8
    rdi = t154;

    // 0x1427aade3: xor rdi, rax
    rdi = t155;

    // 0x1427aade6: sub rdi, qword ptr [rbp - 0x58]
    rdi = t156;

    // 0x1427aadea: mov r8, rdi
    r8 = v5767;

    // 0x1427aaded: sub r8, rdx
    r8 = t157;

    // 0x1427aadf0: sub r8, r13
    r8 = v5777;

    // 0x1427aadf3: sub r8, rbx
    r8 = v5785;

    // 0x1427aadf6: add rdx, qword ptr [rbp - 0x78]
    rdx = t158;

    // 0x1427aadfa: add rdx, qword ptr [rbp - 0x30]
    rdx = v5801;

    // 0x1427aadfe: sub r8, rsi
    r8 = v5793;

    // 0x1427aae01: add rdx, rsi
    rdx = v5809;

    // 0x1427aae0e: add rax, rdx
    rax = t159;

    // 0x1427aae1b: add r8, rcx
    r8 = t160;

    // 0x1427aae22: add rax, r8
    rax = v5835;

    // 0x1427aae33: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3358;

    // 0x1427aae3a: mov rbx, rdx
    rbx = v5878;

    // 0x1427aae3d: imul rbx, r8
    rbx = t161;

    // 0x1427aae44: imul r8, rdx
    r8 = t162;

    // 0x1427aae52: imul rdx, rsi
    rdx = t163;

    // 0x1427aae56: mov rax, qword ptr [rbp - 0xb0]
    rax = v3413;

    // 0x1427aae5d: add rax, rbx
    rax = t164;

    // 0x1427aae60: imul rax, qword ptr [rbp - 0x70]
    rax = v5905;

    // 0x1427aae65: add rdx, rax
    rdx = t165;

    // 0x1427aae68: sub r8, rax
    r8 = t166;

    // 0x1427aae6b: sub rbx, rax
    rbx = t167;

    // 0x1427aae6e: imul r8, qword ptr [rbp - 0x68]
    r8 = t168;

    // 0x1427aae80: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1427aae84: lea r15, [rbx + rax]
    r15 = t169;

    // 0x1427aae88: add r13, r15
    r13 = t170;

    // 0x1427aae8b: sub r13, r8
    r13 = t171;

    // 0x1427aae98: add r11, r13
    r11 = t172;

    // 0x1427aae9f: add rsi, rbx
    rsi = t173;

    // 0x1427aaeaf: mov rcx, r14
    rcx = v5586;

    // 0x1427aaeb2: add rbx, r15
    rbx = t174;

    // 0x1427aaeb5: add rdx, r8
    rdx = t175;

    // 0x1427aaeb8: sub rsi, r8
    rsi = t176;

    // 0x1427aaebb: sub rbx, r8
    rbx = t177;

    // 0x1427aaebe: mov r14, qword ptr [rbp - 0x10]
    r14 = v5119;

    // 0x1427aaec6: add rdx, r11
    rdx = v6015;

    // 0x1427aaec9: sub rsi, r11
    rsi = v6023;

    // 0x1427aaecc: sub rbx, r11
    rbx = v6031;

    // 0x1427aaed9: add r8, rsi
    r8 = t178;

    // 0x1427aaedc: mov r15, qword ptr [rbp - 0x20]
    r15 = v5243;

    // 0x1427aaee4: sub rbx, r8
    rbx = v6061;

    // 0x1427aaef1: add r11, rbx
    r11 = t179;

    // 0x1427aaef4: add rdx, r8
    rdx = v6045;

    // 0x1427aaef7: sub rsi, r8
    rsi = v6053;

    // 0x1427aaf02: add rdx, r11
    rdx = v6103;

    // 0x1427aaf05: sub rsi, r11
    rsi = v6111;

    // 0x1427aaf12: add rbx, rsi
    rbx = t180;

    // 0x1427aaf19: add rbx, rdx
    rbx = v6134;

    // 0x1427aaf29: mov rax, qword ptr [rbp - 0xb8]
    rax = v3371;

    // 0x1427aaf30: sub rdx, rax
    rdx = t181;

    // 0x1427aaf3d: add rsi, rdx
    rsi = t182;

    // 0x1427aaf40: mov r8, r15
    r8 = v6079;

    // 0x1427aaf43: mov r13, r15
    r13 = v6079;

    // 0x1427aaf46: or r8, r14
    r8 = v6039;

    // 0x1427aaf5a: sub rdx, rax
    rdx = t183;

    // 0x1427aaf5d: lea r11, [rsi + rax]
    r11 = v6181;

    // 0x1427aaf61: sub rdx, rsi
    rdx = v6225;

    // 0x1427aaf6e: add rsi, rdx
    rsi = t184;

    // 0x1427aaf71: mov rdx, r9
    rdx = v5702;

    // 0x1427aaf74: or rdx, r10
    rdx = v5605;

    // 0x1427aaf7b: add rsi, r11
    rsi = v6233;

    // 0x1427aaf7e: mov r14, qword ptr [rbp - 0x88]
    r14 = v4766;

    // 0x1427aaf85: or r14, qword ptr [rbp - 0x90]
    r14 = t185;

    // 0x1427aaf8c: mov al, byte ptr [rbp - 4]
    rax = t186;

    // 0x1427aaf92: or al, cl
    rax = t187;

    // 0x1427aaf94: mov r11b, byte ptr [rbp - 3]
    r11 = t188;

    // 0x1427aaf98: or r11b, cl
    r11 = t189;

    // 0x1427aafa5: or r14, qword ptr [rbp - 0x98]
    r14 = t190;

    // 0x1427aafac: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1427aafb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v5857;

    // 0x1427aafc5: setne bl
    rbx = t191;

    // 0x1427aafc8: or bl, r15b
    rbx = t191;

    // 0x1427aafcb: and bl, cl
    rbx = t192;

    // 0x1427aafcd: movzx esi, bl
    rsi = t193;

    // 0x1427aafd0: or esi, r13d
    rsi = t193;

    // 0x1427aafd6: and ebx, esi
    rbx = t194;

    // 0x1427aafd8: movzx esi, bl
    rsi = t195;

    // 0x1427aafdb: or esi, r9d
    rsi = t195;

    // 0x1427aafe8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3384;

    // 0x1427aaff3: imul r11, rsi
    r11 = t196;

    // 0x1427aaff7: add r11, rax
    r11 = t197;

    // 0x1427ab00c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3397;

    // 0x1427ab013: imul r11, rax
    r11 = t198;

    // 0x1427ab017: imul r11, rsi
    r11 = t199;

    // 0x1427ab01b: add r11, rax
    r11 = t200;

    // 0x1427ab030: mov rax, qword ptr [rbp - 0x60]
    rax = v3410;

    // 0x1427ab042: mov r11, rax
    r11 = v6475;

    // 0x1427ab050: mov rax, qword ptr [rbp - 0x80]
    rax = v4286;

    // 0x1427ab054: add rax, r11
    rax = v6500;

    // 0x1427ab057: mov r14, qword ptr [rbp - 0x70]
    r14 = v4647;

    // 0x1427ab05b: imul rax, r14
    rax = v6502;

    // 0x1427ab05f: add rsi, rax
    rsi = v6512;

    // 0x1427ab065: mov r13, rbx
    r13 = v6524;

    // 0x1427ab068: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4833;

    // 0x1427ab06c: imul r13, rcx
    r13 = t201;

    // 0x1427ab070: add rax, r13
    rax = t202;

    // 0x1427ab073: mov r15, r11
    r15 = v6485;

    // 0x1427ab076: sub r15, rax
    r15 = t203;

    // 0x1427ab079: add r15, qword ptr [rbp - 0xd0]
    r15 = t204;

    // 0x1427ab085: add r13, r15
    r13 = v6536;

    // 0x1427ab088: add r15, rax
    r15 = v6540;

    // 0x1427ab08b: sub r11, r15
    r11 = t205;

    // 0x1427ab098: add r10, r11
    r10 = t206;

    // 0x1427ab09b: add rsi, r13
    rsi = t207;

    // 0x1427ab09e: sub rbx, r13
    rbx = t208;

    // 0x1427ab0a1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5243;

    // 0x1427ab0a9: add rsi, r10
    rsi = v6604;

    // 0x1427ab0ac: sub rbx, r10
    rbx = v6612;

    // 0x1427ab0af: add r10, r15
    r10 = v6578;

    // 0x1427ab0b2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5605;

    // 0x1427ab0ba: add rsi, rbx
    rsi = v6626;

    // 0x1427ab0bd: add r10, rbx
    r10 = v6642;

    // 0x1427ab0c0: neg r10
    r10 = t209;

    // 0x1427ab0c7: add r10, rsi
    r10 = v6656;

    // 0x1427ab0dc: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x1427ab0e3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3426;

    // 0x1427ab0ea: sub rsi, rax
    rsi = t210;

    // 0x1427ab0f7: add r10, rsi
    r10 = t211;

    // 0x1427ab10b: sub rsi, rax
    rsi = t212;

    // 0x1427ab10e: lea r8, [r10 + rax]
    r8 = v6714;

    // 0x1427ab112: sub rsi, r10
    rsi = v6747;

    // 0x1427ab11f: add r10, rsi
    r10 = t213;

    // 0x1427ab126: add r10, r8
    r10 = v6755;

    // 0x1427ab131: mov rax, qword ptr [rbp - 0x38]
    rax = v5329;

    // 0x1427ab139: sub rdi, rax
    rdi = v5767;

    // 0x1427ab146: add rdi, rdx
    rdi = t214;

    // 0x1427ab149: add rax, qword ptr [rbp - 0x78]
    rax = v3530;

    // 0x1427ab14d: mov rdx, rax
    rdx = v6822;

    // 0x1427ab15a: add rax, rdx
    rax = t215;

    // 0x1427ab161: add rax, rdi
    rax = v6834;

    // 0x1427ab16c: or rcx, r14
    rcx = t216;

    // 0x1427ab179: imul rax, rcx
    rax = t217;

    // 0x1427ab17d: mov rdx, rcx
    rdx = v6865;

    // 0x1427ab191: imul rcx, rdx
    rcx = t218;

    // 0x1427ab19f: add rdx, rcx
    rdx = t219;

    // 0x1427ab1a7: sub rcx, rdx
    rcx = v6890;

    // 0x1427ab1aa: mov rsi, rcx
    rsi = v6908;

    // 0x1427ab1b1: sub rcx, rsi
    rcx = v6908;

    // 0x1427ab1be: add rdi, rcx
    rdi = t220;

    // 0x1427ab1c5: sub rcx, rdi
    rcx = v6922;

    // 0x1427ab1cc: add rax, qword ptr [rbp - 0x40]
    rax = t221;

    // 0x1427ab1d0: add rax, rdx
    rax = v6956;

    // 0x1427ab1d3: add rax, rsi
    rax = v6964;

    // 0x1427ab1d6: add rax, rdi
    rax = v6972;

    // 0x1427ab1d9: add rax, rcx
    rax = v6980;

    // 0x1427ab1e6: add rdx, rax
    rdx = t222;

    // 0x1427ab1e9: add rdx, qword ptr [rbp - 0x18]
    rdx = t223;

    // 0x1427ab1f4: pop rbp
    rbp = v2057;

    // 0x1403fab00: mov rsp, r12
    rsp = v6326;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6164;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6266;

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
    r9 = v6454;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6684;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6779;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fab10: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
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
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x1403a143a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422e8d8a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422e8d9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427aa437: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427aa486: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xb63984f6fe786329;

    // 0x1427aa489: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1427aa49a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xb63984f6fe78632a;

    // 0x1427aa4a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1427aa4ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xfecaec408c4b4c2e;

    // 0x1427aa4c1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x1427aa4cf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xfecaec408c4b4c2d;

    // 0x1427aa4d5: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1427aa4de: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2934;

    // 0x1427aa4ec: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1427aa50d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xcb;
    *(uint8_t*)0x7fff001fed66 = 0xd2;
    *(uint8_t*)0x7fff001fed65 = 0xe2;
    *(uint8_t*)0x7fff001fed64 = 0x2e;
    *(uint8_t*)0x7fff001fed63 = 0xbd;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0x79;
    *(uint64_t*)0x7fff001fed60 = v2991;

    // 0x1427aa5c8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t308;
    *(uint8_t*)0x7fff001fede6 = t309;
    *(uint8_t*)0x7fff001fede5 = t310;
    *(uint8_t*)0x7fff001fede4 = t311;
    *(uint8_t*)0x7fff001fede3 = t312;
    *(uint8_t*)0x7fff001fede2 = t313;
    *(uint8_t*)0x7fff001fede1 = t314;
    *(uint64_t*)0x7fff001fede0 = v3012;

    // 0x1427aa63b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x1427aa643: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t316;
    *(uint8_t*)0x7fff001fed8e = t317;
    *(uint8_t*)0x7fff001fed8d = t318;
    *(uint8_t*)0x7fff001fed8c = t319;
    *(uint8_t*)0x7fff001fed8b = t320;
    *(uint8_t*)0x7fff001fed8a = t321;
    *(uint8_t*)0x7fff001fed89 = t322;
    *(uint64_t*)0x7fff001fed88 = v3358;

    // 0x1427aa64f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t323;
    *(uint8_t*)0x7fff001fed7e = t324;
    *(uint8_t*)0x7fff001fed7d = t325;
    *(uint8_t*)0x7fff001fed7c = t326;
    *(uint8_t*)0x7fff001fed7b = t327;
    *(uint8_t*)0x7fff001fed7a = t328;
    *(uint8_t*)0x7fff001fed79 = t329;
    *(uint64_t*)0x7fff001fed78 = v3371;

    // 0x1427aa65e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3384;

    // 0x1427aa66d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t330;
    *(uint8_t*)0x7fff001fed6e = t331;
    *(uint8_t*)0x7fff001fed6d = t332;
    *(uint8_t*)0x7fff001fed6c = t333;
    *(uint8_t*)0x7fff001fed6b = t334;
    *(uint8_t*)0x7fff001fed6a = t335;
    *(uint8_t*)0x7fff001fed69 = t336;
    *(uint64_t*)0x7fff001fed68 = v3397;

    // 0x1427aa67c: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t337;

    // 0x1427aa684: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t291;
    *(uint8_t*)0x7fff001fed82 = t292;
    *(uint8_t*)0x7fff001fed81 = t293;
    *(uint64_t*)0x7fff001fed80 = v3413;

    // 0x1427aa693: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v3426;

    // 0x1427aa6a8: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0xd2;
    *(uint8_t*)0x7fff001fed55 = 0xe2;
    *(uint8_t*)0x7fff001fed54 = 0x2e;
    *(uint8_t*)0x7fff001fed53 = 0xbd;
    *(uint8_t*)0x7fff001fed52 = 0x4b;
    *(uint8_t*)0x7fff001fed51 = 0x79;
    *(uint64_t*)0x7fff001fed50 = v2991;

    // 0x1427aa6b4: and ecx, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x1427aa6be: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t350;
    *(uint8_t*)0x7fff001fedde = t351;
    *(uint8_t*)0x7fff001feddd = t352;
    *(uint8_t*)0x7fff001feddc = t353;
    *(uint8_t*)0x7fff001feddb = t354;
    *(uint8_t*)0x7fff001fedda = t355;
    *(uint8_t*)0x7fff001fedd9 = t356;
    *(uint64_t*)0x7fff001fedd8 = v3466;

    // 0x1427aa6ed: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t357;
    *(uint8_t*)0x7fff001fedbe = t358;
    *(uint8_t*)0x7fff001fedbd = t359;
    *(uint8_t*)0x7fff001fedbc = t360;
    *(uint8_t*)0x7fff001fedbb = t361;
    *(uint8_t*)0x7fff001fedba = t362;
    *(uint8_t*)0x7fff001fedb9 = t363;
    *(uint64_t*)0x7fff001fedb8 = v3530;

    // 0x1427aa706: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41ea5557e60a515;

    // 0x1427aa709: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427aa719: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41ea5557e60a516;

    // 0x1427aa722: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3597;

    // 0x1427aa795: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3729;

    // 0x1427aa7de: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3410;

    // 0x1427aa7ff: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3854;

    // 0x1427aa833: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1427aa851: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa85b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa89e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa8a6: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa8ba: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa8d6: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427aa92c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x85;
    *(uint8_t*)0x7fff001fedb6 = 0xaf;
    *(uint8_t*)0x7fff001fedb5 = 0x46;
    *(uint8_t*)0x7fff001fedb4 = 0x9f;
    *(uint8_t*)0x7fff001fedb3 = 0xdc;
    *(uint8_t*)0x7fff001fedb2 = 0xc1;
    *(uint8_t*)0x7fff001fedb1 = 0x6d;
    *(uint64_t*)0x7fff001fedb0 = v4286;

    // 0x1427aa993: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4429;

    // 0x1427aa9dd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t364;
    *(uint8_t*)0x7fff001fed9e = t365;
    *(uint8_t*)0x7fff001fed9d = t366;
    *(uint8_t*)0x7fff001fed9c = t367;
    *(uint8_t*)0x7fff001fed9b = t368;
    *(uint8_t*)0x7fff001fed9a = t369;
    *(uint8_t*)0x7fff001fed99 = t370;
    *(uint64_t*)0x7fff001fed98 = v4519;

    // 0x1427aaa20: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v4599;

    // 0x1427aaa2d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9a;

    // 0x1427aaa36: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x61;
    *(uint8_t*)0x7fff001fedee = 0x63;
    *(uint8_t*)0x7fff001feded = 0x8d;
    *(uint8_t*)0x7fff001fedec = 0x84;
    *(uint8_t*)0x7fff001fedeb = 0xc0;
    *(uint8_t*)0x7fff001fedea = 0xca;
    *(uint8_t*)0x7fff001fede9 = 0x75;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1427aaa41: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4647;

    // 0x1427aaaa4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t378;
    *(uint8_t*)0x7fff001fedae = t379;
    *(uint8_t*)0x7fff001fedad = t380;
    *(uint8_t*)0x7fff001fedac = t381;
    *(uint8_t*)0x7fff001fedab = t382;
    *(uint8_t*)0x7fff001fedaa = t383;
    *(uint8_t*)0x7fff001feda9 = t384;
    *(uint64_t*)0x7fff001feda8 = v4766;

    // 0x1427aaad6: movzx ecx, r10b
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x1427aaada: and r11d, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1427aaadd: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v4833;

    // 0x1427aabce: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5119;

    // 0x1427aac0d: mov qword ptr [r12 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x85;
    *(uint8_t*)0x7fff001ff00e = 0xaf;
    *(uint8_t*)0x7fff001ff00d = 0x46;
    *(uint8_t*)0x7fff001ff00c = 0x9f;
    *(uint8_t*)0x7fff001ff00b = 0xdc;
    *(uint8_t*)0x7fff001ff00a = 0xc1;
    *(uint8_t*)0x7fff001ff009 = 0x6d;
    *(uint64_t*)0x7fff001ff008 = v5189;

    // 0x1427aac28: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7774fd6f9c9b1671;

    // 0x1427aac3c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5243;

    // 0x1427aac7c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t395;
    *(uint8_t*)0x7fff001fedfe = t396;
    *(uint8_t*)0x7fff001fedfd = t397;
    *(uint8_t*)0x7fff001fedfc = t398;
    *(uint8_t*)0x7fff001fedfb = t399;
    *(uint8_t*)0x7fff001fedfa = t400;
    *(uint8_t*)0x7fff001fedf9 = t401;
    *(uint64_t*)0x7fff001fedf8 = v5329;

    // 0x1427aac8e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5368;

    // 0x1427aada9: cmp r15, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x1427aae25: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t403;
    *(uint8_t*)0x7fff001fee1e = t404;
    *(uint8_t*)0x7fff001fee1d = t405;
    *(uint8_t*)0x7fff001fee1c = t406;
    *(uint8_t*)0x7fff001fee1b = t407;
    *(uint8_t*)0x7fff001fee1a = t408;
    *(uint8_t*)0x7fff001fee19 = t409;
    *(uint64_t*)0x7fff001fee18 = v5857;

    // 0x1427aaefa: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5605;

    // 0x1427aafb7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t410;
    *(uint8_t*)0x7fff001fee46 = t411;
    *(uint8_t*)0x7fff001fee45 = t412;
    *(uint8_t*)0x7fff001fee44 = t413;
    *(uint8_t*)0x7fff001fee43 = t414;
    *(uint8_t*)0x7fff001fee42 = t415;
    *(uint8_t*)0x7fff001fee41 = t416;
    *(uint64_t*)0x7fff001fee40 = v6328;

    // 0x1427aafbb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
    *(uint64_t*)0x7fff001fee48 = v6164;

    // 0x1427aafc0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
    *(uint64_t*)0x7fff001fee70 = v6266;

    // 0x1427aafcd: movzx esi, bl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1427aafd6: and ebx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x1427aafd8: movzx esi, bl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x1427aaffa: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t436;
    *(uint8_t*)0x7fff001feeee = t437;
    *(uint8_t*)0x7fff001feeed = t438;
    *(uint8_t*)0x7fff001feeec = t439;
    *(uint8_t*)0x7fff001feeeb = t440;
    *(uint8_t*)0x7fff001feeea = t441;
    *(uint8_t*)0x7fff001feee9 = t442;
    *(uint64_t*)0x7fff001feee8 = v6423;

    // 0x1427ab01e: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v6454;

    // 0x1427ab0ca: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t450;
    *(uint8_t*)0x7fff001fef36 = t451;
    *(uint8_t*)0x7fff001fef35 = t452;
    *(uint8_t*)0x7fff001fef34 = t453;
    *(uint8_t*)0x7fff001fef33 = t454;
    *(uint8_t*)0x7fff001fef32 = t455;
    *(uint8_t*)0x7fff001fef31 = t456;
    *(uint64_t*)0x7fff001fef30 = v6684;

    // 0x1427ab129: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v6779;

    // 0x1427ab164: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v6846;

    // 0x1403fab03: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403fab08;

    // 0x1403fab10: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403fab14;

    // 0x85af469fdcc16dad: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t471;
    *(uint8_t*)0x85af469fdcc16dad = t471;

    // 0x85af469fdcc16daf: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t472;
    *(uint8_t*)0x85af469fdcc16dad = t472;

    // 0x85af469fdcc16db1: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t473;
    *(uint8_t*)0x85af469fdcc16dad = t473;

    // 0x85af469fdcc16db3: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t474;
    *(uint8_t*)0x85af469fdcc16dad = t474;

    // 0x85af469fdcc16db5: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t475;
    *(uint8_t*)0x85af469fdcc16dad = t475;

    // 0x85af469fdcc16db7: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t476;
    *(uint8_t*)0x85af469fdcc16dad = t476;

    // 0x85af469fdcc16db9: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t477;
    *(uint8_t*)0x85af469fdcc16dad = t477;

    // 0x85af469fdcc16dbb: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t478;
    *(uint8_t*)0x85af469fdcc16dad = t478;

    // 0x85af469fdcc16dbd: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t479;
    *(uint8_t*)0x85af469fdcc16dad = t479;

    // 0x85af469fdcc16dbf: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t480;
    *(uint8_t*)0x85af469fdcc16dad = t480;

    // 0x85af469fdcc16dc1: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t481;
    *(uint8_t*)0x85af469fdcc16dad = t481;

    // 0x85af469fdcc16dc3: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t482;
    *(uint8_t*)0x85af469fdcc16dad = t482;

    // 0x85af469fdcc16dc5: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t483;
    *(uint8_t*)0x85af469fdcc16dad = t483;

    // 0x85af469fdcc16dc7: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t484;
    *(uint8_t*)0x85af469fdcc16dad = t484;

    // 0x85af469fdcc16dc9: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t485;
    *(uint8_t*)0x85af469fdcc16dad = t485;

    // 0x85af469fdcc16dcb: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t486;
    *(uint8_t*)0x85af469fdcc16dad = t486;

    // 0x85af469fdcc16dcd: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t487;
    *(uint8_t*)0x85af469fdcc16dad = t487;

    // 0x85af469fdcc16dcf: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t488;
    *(uint8_t*)0x85af469fdcc16dad = t488;

    // 0x85af469fdcc16dd1: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t489;
    *(uint8_t*)0x85af469fdcc16dad = t489;

    // 0x85af469fdcc16dd3: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t490;
    *(uint8_t*)0x85af469fdcc16dad = t490;

    // 0x85af469fdcc16dd5: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t491;
    *(uint8_t*)0x85af469fdcc16dad = t491;

    // 0x85af469fdcc16dd7: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t492;
    *(uint8_t*)0x85af469fdcc16dad = t492;

    // 0x85af469fdcc16dd9: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t493;
    *(uint8_t*)0x85af469fdcc16dad = t493;

    // 0x85af469fdcc16ddb: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t494;
    *(uint8_t*)0x85af469fdcc16dad = t494;

    // 0x85af469fdcc16ddd: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t495;
    *(uint8_t*)0x85af469fdcc16dad = t495;

    // 0x85af469fdcc16ddf: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t496;
    *(uint8_t*)0x85af469fdcc16dad = t496;

    // 0x85af469fdcc16de1: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t497;
    *(uint8_t*)0x85af469fdcc16dad = t497;

    // 0x85af469fdcc16de3: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t498;
    *(uint8_t*)0x85af469fdcc16dad = t498;

    // 0x85af469fdcc16de5: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t499;
    *(uint8_t*)0x85af469fdcc16dad = t499;

    // 0x85af469fdcc16de7: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t500;
    *(uint8_t*)0x85af469fdcc16dad = t500;

    // 0x85af469fdcc16de9: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t501;
    *(uint8_t*)0x85af469fdcc16dad = t501;

    // 0x85af469fdcc16deb: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t502;
    *(uint8_t*)0x85af469fdcc16dad = t502;

    // 0x85af469fdcc16ded: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t503;
    *(uint8_t*)0x85af469fdcc16dad = t503;

    // 0x85af469fdcc16def: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t504;
    *(uint8_t*)0x85af469fdcc16dad = t504;

    // 0x85af469fdcc16df1: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t505;
    *(uint8_t*)0x85af469fdcc16dad = t505;

    // 0x85af469fdcc16df3: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t506;
    *(uint8_t*)0x85af469fdcc16dad = t506;

    // 0x85af469fdcc16df5: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t507;
    *(uint8_t*)0x85af469fdcc16dad = t507;

    // 0x85af469fdcc16df7: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t508;
    *(uint8_t*)0x85af469fdcc16dad = t508;

    // 0x85af469fdcc16df9: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t509;
    *(uint8_t*)0x85af469fdcc16dad = t509;

    // 0x85af469fdcc16dfb: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t510;
    *(uint8_t*)0x85af469fdcc16dad = t510;

    // 0x85af469fdcc16dfd: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t511;
    *(uint8_t*)0x85af469fdcc16dad = t511;

    // 0x85af469fdcc16dff: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t512;
    *(uint8_t*)0x85af469fdcc16dad = t512;

    // 0x85af469fdcc16e01: add byte ptr [rax], al
    *(uint8_t*)0x85af469fdcc16dad = t513;
    *(uint8_t*)0x85af469fdcc16dad = t513;
```
