# Devirtualized pseudocode — chain driver_1403abec5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abec5` |
| seed | `0xb8a980b21bcccfef` |
| insns_emulated | `964` |
| expected_insns | `856` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 1099 |
| stmts after lifting | 1954 |
| constant-only writes before fold | 1052 |
| constant-only writes after fold  | 1052 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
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
  t110 = (v5348 - v5132)
  t111 = (v5107 + v5368)
  t112 = (v5393 ^ v5389)
  t113 = (v5395 * v5389)
  t114 = (v5406 >> 0x3c)
  t115 = (v5415 >> 0x20)
  t116 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t117 = (v5431 - v5381)
  t118 = (v5424 ^ v5402)
  t119 = (v5441 * v5389)
  t120 = (v5454 ^ v5452)
  t121 = (v5456 * v5452)
  t122 = (v5467 >> 0x3c)
  t123 = (v5476 >> 0x20)
  t124 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t125 = (v5485 ^ v5463)
  t126 = (v5492 * v5452)
  t127 = (v5499 ^ v5448)
  t128 = (v5510 ^ v5503)
  t129 = (v5521 ^ v5519)
  t130 = (v5523 * v5519)
  t131 = (v5534 >> 0x3c)
  t132 = (v5543 >> 0x20)
  t133 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t134 = (v5552 ^ v5530)
  t135 = (v5559 * v5519)
  t136 = (v5566 ^ v5448)
  t137 = (v5577 ^ v5570)
  t138 = (v5579 | v5512)
  t139 = concat(extract<63:8>(v5512), ((v5612 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v5512), 0x0)
  t141 = (v5625 ^ v5623)
  t142 = (v5627 * v5623)
  t143 = (v5638 >> 0x3c)
  t144 = (v5647 >> 0x20)
  t145 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t146 = (v5656 ^ v5634)
  t147 = (v5663 * v5623)
  t148 = (v5670 ^ v5448)
  t149 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
  t150 = (v5711 ^ v5709)
  t151 = (v5713 * v5709)
  t152 = (v5724 >> 0x3c)
  t153 = (v5733 >> 0x20)
  t154 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t155 = (v5742 ^ v5720)
  t156 = (v5749 * v5709)
  t157 = (v5756 ^ v5448)
  t158 = (v5760 - v3466)
  t159 = (v5775 - v4899)
  t160 = (v5777 - v5132)
  t161 = (v4899 + v3530)
  t162 = (v5801 + v5368)
  t163 = (v5833 + v5825)
  t164 = (v5817 + v5843)
  t165 = (v5880 * v5876)
  t166 = (v5886 * v5878)
  t167 = (v5878 * v5897)
  t168 = (v5903 + v5882)
  t169 = (v5899 + v5913)
  t170 = (v5893 - v5913)
  t171 = (v5882 - v5913)
  t172 = (v5925 * v4833)
  t173 = (v5933 + v5954)
  t174 = (v5947 + v5956)
  t175 = (v5958 - v5941)
  t176 = (v5974 + v5966)
  t177 = (v5984 + v5933)
  t178 = (v5998 + v5956)
  t179 = (v5917 + v5941)
  t180 = (v5988 - v5941)
  t181 = (v6007 - v5941)
  t182 = (v6015 + v6041)
  t183 = (v6023 - v6041)
  t184 = (v6031 - v6041)
  t185 = (v6069 + v6053)
  t186 = (v6093 + v6085)
  t187 = (v6150 + v6142)
  t188 = (v6174 - v6181)
  t189 = (v6191 + v6183)
  t190 = (v6218 - v6181)
  t191 = (v6212 + v6181)
  t192 = (v6225 - v6212)
  t193 = (v6243 + v6235)
  t194 = (v6274 | v4599)
  t195 = concat(extract<63:8>(v6181), 0x1)
  t196 = concat(extract<63:8>(v6181), 0x63)
  t197 = concat(extract<63:8>(v6233), 0x0)
  t198 = concat(extract<63:8>(v6233), 0x62)
  t199 = (v6276 | v4519)
  t200 = concat(extract<63:8>(v6164), ((v6324 == 0) ? 0x1 : 0x0))
  t201 = concat(extract<63:8>(v6164), (((v6324 == 0) ? 0x1 : 0x0) & 0x62))
  t202 = zext<?>(v6380)
  t203 = zext<?>(v6392)
  t204 = zext<?>(v6401)
  t205 = (v6415 * v6404)
  t206 = (v6419 + v6413)
  t207 = (v6442 * v6444)
  t208 = (v6446 * v6404)
  t209 = (v6450 + v6444)
  t210 = (v6532 * v6534)
  t211 = (v6512 + v6536)
  t212 = -(v6540)
  t213 = (v6550 + v2991)
  t214 = (v6536 + v6566)
  t215 = (v6566 + v6540)
  t216 = -(v6578)
  t217 = (v6594 + v6586)
  t218 = (v6516 + v6570)
  t219 = (v6524 - v6570)
  t220 = -(v6664)
  t221 = (v6707 - v6714)
  t222 = (v6724 + v6716)
  t223 = (v6740 - v6714)
  t224 = (v6734 + v6714)
  t225 = (v6747 - v6734)
  t226 = (v6765 + v6757)
  t227 = (v6804 + v6812)
  t228 = (v6832 + v6830)
  t229 = (v6534 | v6510)
  t230 = (v6872 * v6865)
  t231 = (v6882 * v6878)
  t232 = (v6894 + v6890)
  t233 = (v6890 - v6904)
  t234 = (v6930 + v6922)
  t235 = (v6874 + v2792)
  t236 = (v6956 + v6904)
  t237 = (v6996 + v6988)
  t238 = (v6998 + v5857)
  t239 = zext<?>(v7121)
  t240 = (v7122 * v7124)
  t241 = zext<?>(v7130)
  t242 = zext<?>(v7133)
  t243 = concat(extract<63:8>(v7046), 0x0)
  t244 = concat(extract<63:8>(v7046), 0x8)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v3012)
  t330 = extract<55:48>(v3012)
  t331 = extract<47:40>(v3012)
  t332 = extract<39:32>(v3012)
  t333 = extract<31:24>(v3012)
  t334 = extract<23:16>(v3012)
  t335 = extract<15:8>(v3012)
  t336 = (v3341 - v3348)
  t337 = extract<63:56>(v3358)
  t338 = extract<55:48>(v3358)
  t339 = extract<47:40>(v3358)
  t340 = extract<39:32>(v3358)
  t341 = extract<31:24>(v3358)
  t342 = extract<23:16>(v3358)
  t343 = extract<15:8>(v3358)
  t344 = extract<63:56>(v3371)
  t345 = extract<55:48>(v3371)
  t346 = extract<47:40>(v3371)
  t347 = extract<39:32>(v3371)
  t348 = extract<31:24>(v3371)
  t349 = extract<23:16>(v3371)
  t350 = extract<15:8>(v3371)
  t351 = extract<63:56>(v3397)
  t352 = extract<55:48>(v3397)
  t353 = extract<47:40>(v3397)
  t354 = extract<39:32>(v3397)
  t355 = extract<31:24>(v3397)
  t356 = extract<23:16>(v3397)
  t357 = extract<15:8>(v3397)
  t358 = extract<31:0>(v2403)
  t359 = extract<63:56>(v3413)
  t360 = extract<55:48>(v3413)
  t361 = extract<47:40>(v3413)
  t362 = extract<39:32>(v3413)
  t363 = extract<63:56>(v3426)
  t364 = extract<55:48>(v3426)
  t365 = extract<47:40>(v3426)
  t366 = extract<39:32>(v3426)
  t367 = extract<31:24>(v3426)
  t368 = extract<23:16>(v3426)
  t369 = extract<15:8>(v3426)
  t370 = (extract<31:0>(v3456) & extract<31:0>(v3290))
  t371 = extract<63:56>(v3466)
  t372 = extract<55:48>(v3466)
  t373 = extract<47:40>(v3466)
  t374 = extract<39:32>(v3466)
  t375 = extract<31:24>(v3466)
  t376 = extract<23:16>(v3466)
  t377 = extract<15:8>(v3466)
  t378 = extract<63:56>(v3530)
  t379 = extract<55:48>(v3530)
  t380 = extract<47:40>(v3530)
  t381 = extract<39:32>(v3530)
  t382 = extract<31:24>(v3530)
  t383 = extract<23:16>(v3530)
  t384 = extract<15:8>(v3530)
  t385 = extract<63:56>(v4519)
  t386 = extract<55:48>(v4519)
  t387 = extract<47:40>(v4519)
  t388 = extract<39:32>(v4519)
  t389 = extract<31:24>(v4519)
  t390 = extract<23:16>(v4519)
  t391 = extract<15:8>(v4519)
  t392 = extract<63:56>(v4599)
  t393 = extract<55:48>(v4599)
  t394 = extract<47:40>(v4599)
  t395 = extract<39:32>(v4599)
  t396 = extract<31:24>(v4599)
  t397 = extract<23:16>(v4599)
  t398 = extract<15:8>(v4599)
  t399 = extract<63:56>(v4766)
  t400 = extract<55:48>(v4766)
  t401 = extract<47:40>(v4766)
  t402 = extract<39:32>(v4766)
  t403 = extract<31:24>(v4766)
  t404 = extract<23:16>(v4766)
  t405 = extract<15:8>(v4766)
  t406 = (0x1 & ((v4688 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v4828)
  t408 = (extract<31:0>(v4786) & v4829)
  t409 = extract<63:56>(v4833)
  t410 = extract<55:48>(v4833)
  t411 = extract<47:40>(v4833)
  t412 = extract<39:32>(v4833)
  t413 = extract<31:24>(v4832)
  t414 = extract<23:16>(v4832)
  t415 = extract<15:8>(v4832)
  t416 = extract<63:56>(v5329)
  t417 = extract<55:48>(v5329)
  t418 = extract<47:40>(v5329)
  t419 = extract<39:32>(v5329)
  t420 = extract<31:24>(v5329)
  t421 = extract<23:16>(v5329)
  t422 = extract<15:8>(v5329)
  t423 = extract<63:56>(v5368)
  t424 = extract<55:48>(v5368)
  t425 = extract<47:40>(v5368)
  t426 = extract<39:32>(v5368)
  t427 = extract<31:24>(v5368)
  t428 = extract<23:16>(v5368)
  t429 = extract<15:8>(v5368)
  t430 = (v5674 - v5681)
  t431 = extract<63:56>(v5857)
  t432 = extract<55:48>(v5857)
  t433 = extract<47:40>(v5857)
  t434 = extract<39:32>(v5857)
  t435 = extract<31:24>(v5857)
  t436 = extract<23:16>(v5857)
  t437 = extract<15:8>(v5857)
  t438 = extract<63:56>(v6328)
  t439 = extract<55:48>(v6328)
  t440 = extract<47:40>(v6328)
  t441 = extract<39:32>(v6328)
  t442 = extract<31:24>(v6328)
  t443 = extract<23:16>(v6328)
  t444 = extract<15:8>(v6328)
  t445 = extract<63:56>(v6164)
  t446 = extract<55:48>(v6164)
  t447 = extract<47:40>(v6164)
  t448 = extract<39:32>(v6164)
  t449 = extract<31:24>(v6164)
  t450 = extract<23:16>(v6164)
  t451 = extract<15:8>(v6164)
  t452 = extract<63:56>(v6266)
  t453 = extract<55:48>(v6266)
  t454 = extract<47:40>(v6266)
  t455 = extract<39:32>(v6266)
  t456 = extract<31:24>(v6266)
  t457 = extract<23:16>(v6266)
  t458 = extract<15:8>(v6266)
  t459 = (((v6324 == 0) ? 0x1 : 0x0) & 0x62)
  t460 = zext<?>(v6379)
  t461 = (0x63 & v6380)
  t462 = extract<7:0>(v6392)
  t463 = zext<?>(v6400)
  t464 = extract<63:56>(v6423)
  t465 = extract<55:48>(v6423)
  t466 = extract<47:40>(v6423)
  t467 = extract<39:32>(v6423)
  t468 = extract<31:24>(v6423)
  t469 = extract<23:16>(v6423)
  t470 = extract<15:8>(v6423)
  t471 = extract<63:56>(v6454)
  t472 = extract<55:48>(v6454)
  t473 = extract<47:40>(v6454)
  t474 = extract<39:32>(v6454)
  t475 = extract<31:24>(v6454)
  t476 = extract<23:16>(v6454)
  t477 = extract<15:8>(v6454)
  t478 = extract<63:56>(v6684)
  t479 = extract<55:48>(v6684)
  t480 = extract<47:40>(v6684)
  t481 = extract<39:32>(v6684)
  t482 = extract<31:24>(v6684)
  t483 = extract<23:16>(v6684)
  t484 = extract<15:8>(v6684)
  t485 = extract<63:56>(v6779)
  t486 = extract<55:48>(v6779)
  t487 = extract<47:40>(v6779)
  t488 = extract<39:32>(v6779)
  t489 = extract<31:24>(v6779)
  t490 = extract<23:16>(v6779)
  t491 = extract<15:8>(v6779)
  t492 = extract<63:56>(v6846)
  t493 = extract<55:48>(v6846)
  t494 = extract<47:40>(v6846)
  t495 = extract<39:32>(v6846)
  t496 = extract<31:24>(v6846)
  t497 = extract<23:16>(v6846)
  t498 = extract<15:8>(v6846)
  t499 = extract<7:0>(v7096)
  t500 = zext<?>(v7120)
  t501 = zext<?>(v7126)
  t502 = concat(v7126, v7126)
  t503 = (v7046 - 0x40)
  t504 = (v7046 - 0x320)
  t505 = extract<63:56>(v7092)
  t506 = extract<55:48>(v7092)
  t507 = extract<47:40>(v7092)
  t508 = extract<39:32>(v7092)
  t509 = extract<31:24>(v7092)
  t510 = extract<23:16>(v7092)
  t511 = extract<15:8>(v7092)
  t512 = extract<63:56>(v7046)
  t513 = extract<55:48>(v7046)
  t514 = extract<47:40>(v7046)
  t515 = extract<39:32>(v7046)
  t516 = extract<31:24>(v7046)
  t517 = extract<23:16>(v7046)
  t518 = extract<15:8>(v7046)
  t519 = extract<63:56>(v7126)
  t520 = extract<55:48>(v7126)
  t521 = extract<47:40>(v7126)
  t522 = extract<39:32>(v7126)
  t523 = extract<31:24>(v7126)
  t524 = extract<23:16>(v7126)
  t525 = extract<15:8>(v7126)
  t526 = extract<63:56>(v7040)
  t527 = extract<55:48>(v7040)
  t528 = extract<47:40>(v7040)
  t529 = extract<39:32>(v7040)
  t530 = extract<31:24>(v7040)
  t531 = extract<23:16>(v7040)
  t532 = extract<15:8>(v7040)
  t533 = extract<63:56>(v7118)
  t534 = extract<55:48>(v7118)
  t535 = extract<47:40>(v7118)
  t536 = extract<39:32>(v7118)
  t537 = extract<31:24>(v7118)
  t538 = extract<23:16>(v7118)
  t539 = extract<15:8>(v7118)
  t540 = extract<63:56>(v7090)
  t541 = extract<55:48>(v7090)
  t542 = extract<47:40>(v7090)
  t543 = extract<39:32>(v7090)
  t544 = extract<31:24>(v7090)
  t545 = extract<23:16>(v7090)
  t546 = extract<15:8>(v7090)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141da5b74: mov rax, qword ptr [r12]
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

    // 0x1427aa4e9: mov r13, rdi
    r13 = v2792;

    // 0x1427aa4f0: add rdx, rcx
    rdx = v2951;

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

    // 0x1427aa6e7: add r9, rcx
    r9 = v3514;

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

    // 0x1427aa78d: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3682;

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

    // 0x1427aa947: imul rcx, r13
    rcx = v4330;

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

    // 0x1427aabd2: imul r13, r8
    r13 = v5111;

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
    rbx = t110;

    // 0x1427aac8a: lea rax, [rbx + r13]
    rax = v5132;

    // 0x1427aac92: add r10, rax
    r10 = t111;

    // 0x1427aac9f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3012;

    // 0x1427aaca3: mov r11, r12
    r11 = v5391;

    // 0x1427aaca6: xor r11, r8
    r11 = t112;

    // 0x1427aaca9: imul r11, r8
    r11 = t113;

    // 0x1427aacad: mov rcx, r11
    rcx = v5402;

    // 0x1427aacb0: shr rcx, 0x3c
    rcx = t114;

    // 0x1427aacb4: mov rax, r11
    rax = v5402;

    // 0x1427aacb7: shr rax, 0x20
    rax = t115;

    // 0x1427aacbb: shr rax, cl
    rax = t116;

    // 0x1427aacc8: sub rsi, r10
    rsi = t117;

    // 0x1427aaccb: xor rax, r11
    rax = t118;

    // 0x1427aacce: imul rax, r8
    rax = t119;

    // 0x1427aacdc: mov r8, r12
    r8 = v5391;

    // 0x1427aacdf: xor r8, rdi
    r8 = t120;

    // 0x1427aace2: imul r8, rdi
    r8 = t121;

    // 0x1427aace6: mov rcx, r8
    rcx = v5463;

    // 0x1427aace9: shr rcx, 0x3c
    rcx = t122;

    // 0x1427aaced: mov r11, r8
    r11 = v5463;

    // 0x1427aacf0: shr r11, 0x20
    r11 = t123;

    // 0x1427aacf4: shr r11, cl
    r11 = t124;

    // 0x1427aacf7: xor r11, r8
    r11 = t125;

    // 0x1427aacfa: imul r11, rdi
    r11 = t126;

    // 0x1427aacfe: xor r11, rax
    r11 = t127;

    // 0x1427aad0b: xor rdi, r11
    rdi = t128;

    // 0x1427aad18: mov r11, r12
    r11 = v5391;

    // 0x1427aad1b: xor r11, r8
    r11 = t129;

    // 0x1427aad1e: imul r11, r8
    r11 = t130;

    // 0x1427aad22: mov rcx, r11
    rcx = v5530;

    // 0x1427aad25: shr rcx, 0x3c
    rcx = t131;

    // 0x1427aad29: mov r15, r11
    r15 = v5530;

    // 0x1427aad2c: shr r15, 0x20
    r15 = t132;

    // 0x1427aad30: shr r15, cl
    r15 = t133;

    // 0x1427aad33: xor r15, r11
    r15 = t134;

    // 0x1427aad36: imul r15, r8
    r15 = t135;

    // 0x1427aad3a: xor r15, rax
    r15 = t136;

    // 0x1427aad47: xor rcx, r15
    rcx = t137;

    // 0x1427aad4a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x1427aad51: mov r9, qword ptr [rbp - 0x18]
    r9 = v2866;

    // 0x1427aad60: mov r10, r8
    r10 = v5599;

    // 0x1427aad63: or rcx, rdi
    rcx = t138;

    // 0x1427aad66: sete dil
    rdi = t139;

    // 0x1427aad6a: and dil, r9b
    rdi = t140;

    // 0x1427aad77: mov r11, r12
    r11 = v5391;

    // 0x1427aad7a: xor r11, r8
    r11 = t141;

    // 0x1427aad7d: imul r11, r8
    r11 = t142;

    // 0x1427aad81: mov rcx, r11
    rcx = v5634;

    // 0x1427aad84: shr rcx, 0x3c
    rcx = t143;

    // 0x1427aad88: mov r15, r11
    r15 = v5634;

    // 0x1427aad8b: shr r15, 0x20
    r15 = t144;

    // 0x1427aad8f: shr r15, cl
    r15 = t145;

    // 0x1427aad92: xor r15, r11
    r15 = t146;

    // 0x1427aad95: imul r15, r8
    r15 = t147;

    // 0x1427aad99: xor r15, rax
    r15 = t148;

    // 0x1427aadac: sete r9b
    r9 = t149;

    // 0x1427aadc1: mov r11, r12
    r11 = v5391;

    // 0x1427aadc4: xor r11, r8
    r11 = t150;

    // 0x1427aadc7: imul r11, r8
    r11 = t151;

    // 0x1427aadcb: mov rcx, r11
    rcx = v5720;

    // 0x1427aadce: shr rcx, 0x3c
    rcx = t152;

    // 0x1427aadd2: mov rdi, r11
    rdi = v5720;

    // 0x1427aadd5: shr rdi, 0x20
    rdi = t153;

    // 0x1427aadd9: shr rdi, cl
    rdi = t154;

    // 0x1427aaddc: xor rdi, r11
    rdi = t155;

    // 0x1427aaddf: imul rdi, r8
    rdi = t156;

    // 0x1427aade3: xor rdi, rax
    rdi = t157;

    // 0x1427aade6: sub rdi, qword ptr [rbp - 0x58]
    rdi = t158;

    // 0x1427aadea: mov r8, rdi
    r8 = v5767;

    // 0x1427aaded: sub r8, rdx
    r8 = t159;

    // 0x1427aadf0: sub r8, r13
    r8 = t160;

    // 0x1427aadf3: sub r8, rbx
    r8 = v5785;

    // 0x1427aadf6: add rdx, qword ptr [rbp - 0x78]
    rdx = t161;

    // 0x1427aadfa: add rdx, qword ptr [rbp - 0x30]
    rdx = t162;

    // 0x1427aadfe: sub r8, rsi
    r8 = v5793;

    // 0x1427aae01: add rdx, rsi
    rdx = v5809;

    // 0x1427aae0e: add rax, rdx
    rax = t163;

    // 0x1427aae1b: add r8, rcx
    r8 = t164;

    // 0x1427aae22: add rax, r8
    rax = v5835;

    // 0x1427aae33: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3358;

    // 0x1427aae3a: mov rbx, rdx
    rbx = v5878;

    // 0x1427aae3d: imul rbx, r8
    rbx = t165;

    // 0x1427aae44: imul r8, rdx
    r8 = t166;

    // 0x1427aae52: imul rdx, rsi
    rdx = t167;

    // 0x1427aae56: mov rax, qword ptr [rbp - 0xb0]
    rax = v3413;

    // 0x1427aae5d: add rax, rbx
    rax = t168;

    // 0x1427aae60: imul rax, qword ptr [rbp - 0x70]
    rax = v5905;

    // 0x1427aae65: add rdx, rax
    rdx = t169;

    // 0x1427aae68: sub r8, rax
    r8 = t170;

    // 0x1427aae6b: sub rbx, rax
    rbx = t171;

    // 0x1427aae6e: imul r8, qword ptr [rbp - 0x68]
    r8 = t172;

    // 0x1427aae80: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1427aae84: lea r15, [rbx + rax]
    r15 = t173;

    // 0x1427aae88: add r13, r15
    r13 = t174;

    // 0x1427aae8b: sub r13, r8
    r13 = t175;

    // 0x1427aae98: add r11, r13
    r11 = t176;

    // 0x1427aae9f: add rsi, rbx
    rsi = t177;

    // 0x1427aaeaf: mov rcx, r14
    rcx = v5586;

    // 0x1427aaeb2: add rbx, r15
    rbx = t178;

    // 0x1427aaeb5: add rdx, r8
    rdx = t179;

    // 0x1427aaeb8: sub rsi, r8
    rsi = t180;

    // 0x1427aaebb: sub rbx, r8
    rbx = t181;

    // 0x1427aaebe: mov r14, qword ptr [rbp - 0x10]
    r14 = v5119;

    // 0x1427aaec2: imul r11, r14
    r11 = v5976;

    // 0x1427aaec6: add rdx, r11
    rdx = t182;

    // 0x1427aaec9: sub rsi, r11
    rsi = t183;

    // 0x1427aaecc: sub rbx, r11
    rbx = t184;

    // 0x1427aaed9: add r8, rsi
    r8 = t185;

    // 0x1427aaedc: mov r15, qword ptr [rbp - 0x20]
    r15 = v5243;

    // 0x1427aaee4: sub rbx, r8
    rbx = v6061;

    // 0x1427aaef1: add r11, rbx
    r11 = t186;

    // 0x1427aaef4: add rdx, r8
    rdx = v6045;

    // 0x1427aaef7: sub rsi, r8
    rsi = v6053;

    // 0x1427aaf02: add rdx, r11
    rdx = v6103;

    // 0x1427aaf05: sub rsi, r11
    rsi = v6111;

    // 0x1427aaf12: add rbx, rsi
    rbx = t187;

    // 0x1427aaf19: add rbx, rdx
    rbx = v6134;

    // 0x1427aaf29: mov rax, qword ptr [rbp - 0xb8]
    rax = v3371;

    // 0x1427aaf30: sub rdx, rax
    rdx = t188;

    // 0x1427aaf3d: add rsi, rdx
    rsi = t189;

    // 0x1427aaf40: mov r8, r15
    r8 = v6079;

    // 0x1427aaf43: mov r13, r15
    r13 = v6079;

    // 0x1427aaf46: or r8, r14
    r8 = v6039;

    // 0x1427aaf49: imul rsi, r8
    rsi = v6193;

    // 0x1427aaf5a: sub rdx, rax
    rdx = t190;

    // 0x1427aaf5d: lea r11, [rsi + rax]
    r11 = t191;

    // 0x1427aaf61: sub rdx, rsi
    rdx = t192;

    // 0x1427aaf6e: add rsi, rdx
    rsi = t193;

    // 0x1427aaf71: mov rdx, r9
    rdx = v5702;

    // 0x1427aaf74: or rdx, r10
    rdx = v5605;

    // 0x1427aaf7b: add rsi, r11
    rsi = v6233;

    // 0x1427aaf7e: mov r14, qword ptr [rbp - 0x88]
    r14 = v4766;

    // 0x1427aaf85: or r14, qword ptr [rbp - 0x90]
    r14 = t194;

    // 0x1427aaf8c: mov al, byte ptr [rbp - 4]
    rax = t195;

    // 0x1427aaf92: or al, cl
    rax = t196;

    // 0x1427aaf94: mov r11b, byte ptr [rbp - 3]
    r11 = t197;

    // 0x1427aaf98: or r11b, cl
    r11 = t198;

    // 0x1427aafa5: or r14, qword ptr [rbp - 0x98]
    r14 = t199;

    // 0x1427aafac: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1427aafb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v5857;

    // 0x1427aafc5: setne bl
    rbx = t200;

    // 0x1427aafc8: or bl, r15b
    rbx = t200;

    // 0x1427aafcb: and bl, cl
    rbx = t201;

    // 0x1427aafcd: movzx esi, bl
    rsi = t202;

    // 0x1427aafd0: or esi, r13d
    rsi = t202;

    // 0x1427aafd6: and ebx, esi
    rbx = t203;

    // 0x1427aafd8: movzx esi, bl
    rsi = t204;

    // 0x1427aafdb: or esi, r9d
    rsi = t204;

    // 0x1427aafe8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3384;

    // 0x1427aaff3: imul r11, rsi
    r11 = t205;

    // 0x1427aaff7: add r11, rax
    r11 = t206;

    // 0x1427ab00c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3397;

    // 0x1427ab013: imul r11, rax
    r11 = t207;

    // 0x1427ab017: imul r11, rsi
    r11 = t208;

    // 0x1427ab01b: add r11, rax
    r11 = t209;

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
    r13 = t210;

    // 0x1427ab070: add rax, r13
    rax = t211;

    // 0x1427ab073: mov r15, r11
    r15 = v6485;

    // 0x1427ab076: sub r15, rax
    r15 = t212;

    // 0x1427ab079: add r15, qword ptr [rbp - 0xd0]
    r15 = t213;

    // 0x1427ab080: imul r15, qword ptr [rbp - 0x10]
    r15 = v6558;

    // 0x1427ab085: add r13, r15
    r13 = t214;

    // 0x1427ab088: add r15, rax
    r15 = t215;

    // 0x1427ab08b: sub r11, r15
    r11 = t216;

    // 0x1427ab098: add r10, r11
    r10 = t217;

    // 0x1427ab09b: add rsi, r13
    rsi = t218;

    // 0x1427ab09e: sub rbx, r13
    rbx = t219;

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
    r10 = t220;

    // 0x1427ab0c7: add r10, rsi
    r10 = v6656;

    // 0x1427ab0dc: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x1427ab0e3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3426;

    // 0x1427ab0ea: sub rsi, rax
    rsi = t221;

    // 0x1427ab0f7: add r10, rsi
    r10 = t222;

    // 0x1427ab0fa: imul r10, r8
    r10 = v6726;

    // 0x1427ab10b: sub rsi, rax
    rsi = t223;

    // 0x1427ab10e: lea r8, [r10 + rax]
    r8 = t224;

    // 0x1427ab112: sub rsi, r10
    rsi = t225;

    // 0x1427ab11f: add r10, rsi
    r10 = t226;

    // 0x1427ab126: add r10, r8
    r10 = v6755;

    // 0x1427ab131: mov rax, qword ptr [rbp - 0x38]
    rax = v5329;

    // 0x1427ab139: sub rdi, rax
    rdi = v5767;

    // 0x1427ab146: add rdi, rdx
    rdi = t227;

    // 0x1427ab149: add rax, qword ptr [rbp - 0x78]
    rax = v3530;

    // 0x1427ab14d: mov rdx, rax
    rdx = v6822;

    // 0x1427ab15a: add rax, rdx
    rax = t228;

    // 0x1427ab161: add rax, rdi
    rax = v6834;

    // 0x1427ab16c: or rcx, r14
    rcx = t229;

    // 0x1427ab179: imul rax, rcx
    rax = t230;

    // 0x1427ab17d: mov rdx, rcx
    rdx = v6865;

    // 0x1427ab191: imul rcx, rdx
    rcx = t231;

    // 0x1427ab19f: add rdx, rcx
    rdx = t232;

    // 0x1427ab1a2: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6896;

    // 0x1427ab1a7: sub rcx, rdx
    rcx = t233;

    // 0x1427ab1aa: mov rsi, rcx
    rsi = v6908;

    // 0x1427ab1b1: sub rcx, rsi
    rcx = v6908;

    // 0x1427ab1be: add rdi, rcx
    rdi = t234;

    // 0x1427ab1c5: sub rcx, rdi
    rcx = v6922;

    // 0x1427ab1cc: add rax, qword ptr [rbp - 0x40]
    rax = t235;

    // 0x1427ab1d0: add rax, rdx
    rax = t236;

    // 0x1427ab1d3: add rax, rsi
    rax = v6964;

    // 0x1427ab1d6: add rax, rdi
    rax = v6972;

    // 0x1427ab1d9: add rax, rcx
    rax = v6980;

    // 0x1427ab1e6: add rdx, rax
    rdx = t237;

    // 0x1427ab1e9: add rdx, qword ptr [rbp - 0x18]
    rdx = t238;

    // 0x1427ab1f4: pop rbp
    rbp = v2057;

    // 0x1403d4944: mov rsp, r12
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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6779;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v7040;

    // 0x14027c203: movzx edx, dl
    rdx = t239;

    // 0x14027c210: imul rdx, r9
    rdx = t240;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t241;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t242;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t243;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t244;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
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
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403abedc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141da5b85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141da5b96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427aa437: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427aa486: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe80964f0da0ff5f1;

    // 0x1427aa489: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1427aa49a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe80964f0da0ff5f2;

    // 0x1427aa4a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1427aa4ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x309acc3a67e2def6;

    // 0x1427aa4c1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x1427aa4cf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x309acc3a67e2def5;

    // 0x1427aa4d5: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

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
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xa3;
    *(uint8_t*)0x7fff001fed65 = 0x42;
    *(uint8_t*)0x7fff001fed64 = 0x75;
    *(uint8_t*)0x7fff001fed63 = 0x10;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x24;
    *(uint64_t*)0x7fff001fed60 = v2991;

    // 0x1427aa5c8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t329;
    *(uint8_t*)0x7fff001fede6 = t330;
    *(uint8_t*)0x7fff001fede5 = t331;
    *(uint8_t*)0x7fff001fede4 = t332;
    *(uint8_t*)0x7fff001fede3 = t333;
    *(uint8_t*)0x7fff001fede2 = t334;
    *(uint8_t*)0x7fff001fede1 = t335;
    *(uint64_t*)0x7fff001fede0 = v3012;

    // 0x1427aa63b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x1427aa643: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t337;
    *(uint8_t*)0x7fff001fed8e = t338;
    *(uint8_t*)0x7fff001fed8d = t339;
    *(uint8_t*)0x7fff001fed8c = t340;
    *(uint8_t*)0x7fff001fed8b = t341;
    *(uint8_t*)0x7fff001fed8a = t342;
    *(uint8_t*)0x7fff001fed89 = t343;
    *(uint64_t*)0x7fff001fed88 = v3358;

    // 0x1427aa64f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t344;
    *(uint8_t*)0x7fff001fed7e = t345;
    *(uint8_t*)0x7fff001fed7d = t346;
    *(uint8_t*)0x7fff001fed7c = t347;
    *(uint8_t*)0x7fff001fed7b = t348;
    *(uint8_t*)0x7fff001fed7a = t349;
    *(uint8_t*)0x7fff001fed79 = t350;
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
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v3397;

    // 0x1427aa67c: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t358;

    // 0x1427aa684: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t359;
    *(uint8_t*)0x7fff001fed86 = t360;
    *(uint8_t*)0x7fff001fed85 = t361;
    *(uint8_t*)0x7fff001fed84 = t362;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v3413;

    // 0x1427aa693: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t363;
    *(uint8_t*)0x7fff001fed5e = t364;
    *(uint8_t*)0x7fff001fed5d = t365;
    *(uint8_t*)0x7fff001fed5c = t366;
    *(uint8_t*)0x7fff001fed5b = t367;
    *(uint8_t*)0x7fff001fed5a = t368;
    *(uint8_t*)0x7fff001fed59 = t369;
    *(uint64_t*)0x7fff001fed58 = v3426;

    // 0x1427aa6a8: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x140328e37 = 0x9d;
    *(uint8_t*)0x140328e36 = 0xa3;
    *(uint8_t*)0x140328e35 = 0x42;
    *(uint8_t*)0x140328e34 = 0x75;
    *(uint8_t*)0x140328e33 = 0x10;
    *(uint8_t*)0x140328e32 = 0xe3;
    *(uint8_t*)0x140328e31 = 0x24;
    *(uint64_t*)0x140328e30 = v2991;

    // 0x1427aa6b4: and ecx, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x1427aa6be: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t371;
    *(uint8_t*)0x7fff001fedde = t372;
    *(uint8_t*)0x7fff001feddd = t373;
    *(uint8_t*)0x7fff001feddc = t374;
    *(uint8_t*)0x7fff001feddb = t375;
    *(uint8_t*)0x7fff001fedda = t376;
    *(uint8_t*)0x7fff001fedd9 = t377;
    *(uint64_t*)0x7fff001fedd8 = v3466;

    // 0x1427aa6ed: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t378;
    *(uint8_t*)0x7fff001fedbe = t379;
    *(uint8_t*)0x7fff001fedbd = t380;
    *(uint8_t*)0x7fff001fedbc = t381;
    *(uint8_t*)0x7fff001fedbb = t382;
    *(uint8_t*)0x7fff001fedba = t383;
    *(uint8_t*)0x7fff001fedb9 = t384;
    *(uint64_t*)0x7fff001fedb8 = v3530;

    // 0x1427aa706: cmp r15, rax
    *(bytes<0>*)<sym> = 0x35ee854f59f837dd;

    // 0x1427aa709: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427aa719: cmp r15, rax
    *(bytes<0>*)<sym> = 0x35ee854f59f837de;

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

    // 0x1427aa8cb: mov byte ptr [r8 + r9], r14b
    *(uint8_t*)0x14032c838 = 0x0;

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
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v4519;

    // 0x1427aaa20: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v4599;

    // 0x1427aaa2d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x1427aaa36: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x93;
    *(uint8_t*)0x7fff001fedee = 0x33;
    *(uint8_t*)0x7fff001feded = 0x6d;
    *(uint8_t*)0x7fff001fedec = 0x7e;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0x8;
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
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v4766;

    // 0x1427aaad6: movzx ecx, r10b
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x1427aaada: and r11d, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x1427aaadd: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t409;
    *(uint8_t*)0x7fff001fedce = t410;
    *(uint8_t*)0x7fff001fedcd = t411;
    *(uint8_t*)0x7fff001fedcc = t412;
    *(uint8_t*)0x7fff001fedcb = t413;
    *(uint8_t*)0x7fff001fedca = t414;
    *(uint8_t*)0x7fff001fedc9 = t415;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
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
    *(uint8_t*)0x7fff001fedff = t416;
    *(uint8_t*)0x7fff001fedfe = t417;
    *(uint8_t*)0x7fff001fedfd = t418;
    *(uint8_t*)0x7fff001fedfc = t419;
    *(uint8_t*)0x7fff001fedfb = t420;
    *(uint8_t*)0x7fff001fedfa = t421;
    *(uint8_t*)0x7fff001fedf9 = t422;
    *(uint64_t*)0x7fff001fedf8 = v5329;

    // 0x1427aac8e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t423;
    *(uint8_t*)0x7fff001fee06 = t424;
    *(uint8_t*)0x7fff001fee05 = t425;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint8_t*)0x7fff001fee03 = t427;
    *(uint8_t*)0x7fff001fee02 = t428;
    *(uint8_t*)0x7fff001fee01 = t429;
    *(uint64_t*)0x7fff001fee00 = v5368;

    // 0x1427aada9: cmp r15, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1427aae25: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t431;
    *(uint8_t*)0x7fff001fee1e = t432;
    *(uint8_t*)0x7fff001fee1d = t433;
    *(uint8_t*)0x7fff001fee1c = t434;
    *(uint8_t*)0x7fff001fee1b = t435;
    *(uint8_t*)0x7fff001fee1a = t436;
    *(uint8_t*)0x7fff001fee19 = t437;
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
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v6328;

    // 0x1427aafbb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v6164;

    // 0x1427aafc0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v6266;

    // 0x1427aafcd: movzx esi, bl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x1427aafd6: and ebx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1427aafd8: movzx esi, bl
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x1427aaffa: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t464;
    *(uint8_t*)0x7fff001feeee = t465;
    *(uint8_t*)0x7fff001feeed = t466;
    *(uint8_t*)0x7fff001feeec = t467;
    *(uint8_t*)0x7fff001feeeb = t468;
    *(uint8_t*)0x7fff001feeea = t469;
    *(uint8_t*)0x7fff001feee9 = t470;
    *(uint64_t*)0x7fff001feee8 = v6423;

    // 0x1427ab01e: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t471;
    *(uint8_t*)0x7fff001fef2e = t472;
    *(uint8_t*)0x7fff001fef2d = t473;
    *(uint8_t*)0x7fff001fef2c = t474;
    *(uint8_t*)0x7fff001fef2b = t475;
    *(uint8_t*)0x7fff001fef2a = t476;
    *(uint8_t*)0x7fff001fef29 = t477;
    *(uint64_t*)0x7fff001fef28 = v6454;

    // 0x1427ab0ca: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t478;
    *(uint8_t*)0x7fff001fef36 = t479;
    *(uint8_t*)0x7fff001fef35 = t480;
    *(uint8_t*)0x7fff001fef34 = t481;
    *(uint8_t*)0x7fff001fef33 = t482;
    *(uint8_t*)0x7fff001fef32 = t483;
    *(uint8_t*)0x7fff001fef31 = t484;
    *(uint64_t*)0x7fff001fef30 = v6684;

    // 0x1427ab129: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v6779;

    // 0x1427ab164: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t492;
    *(uint8_t*)0x7fff001fefde = t493;
    *(uint8_t*)0x7fff001fefdd = t494;
    *(uint8_t*)0x7fff001fefdc = t495;
    *(uint8_t*)0x7fff001fefdb = t496;
    *(uint8_t*)0x7fff001fefda = t497;
    *(uint8_t*)0x7fff001fefd9 = t498;
    *(uint64_t*)0x7fff001fefd8 = v6846;

    // 0x1403d4947: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403d494c;

    // 0x1403d4954: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4958;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t501;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t502;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t503;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t504;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t505;
    *(uint8_t*)0x7fff001feff6 = t506;
    *(uint8_t*)0x7fff001feff5 = t507;
    *(uint8_t*)0x7fff001feff4 = t508;
    *(uint8_t*)0x7fff001feff3 = t509;
    *(uint8_t*)0x7fff001feff2 = t510;
    *(uint8_t*)0x7fff001feff1 = t511;
    *(uint64_t*)0x7fff001feff0 = v7092;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v7124;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v7046;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t519;
    *(uint8_t*)0x7fff001fefd6 = t520;
    *(uint8_t*)0x7fff001fefd5 = t521;
    *(uint8_t*)0x7fff001fefd4 = t522;
    *(uint8_t*)0x7fff001fefd3 = t523;
    *(uint8_t*)0x7fff001fefd2 = t524;
    *(uint8_t*)0x7fff001fefd1 = t525;
    *(uint64_t*)0x7fff001fefd0 = v7126;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t526;
    *(uint8_t*)0x7fff001fefce = t527;
    *(uint8_t*)0x7fff001fefcd = t528;
    *(uint8_t*)0x7fff001fefcc = t529;
    *(uint8_t*)0x7fff001fefcb = t530;
    *(uint8_t*)0x7fff001fefca = t531;
    *(uint8_t*)0x7fff001fefc9 = t532;
    *(uint64_t*)0x7fff001fefc8 = v7040;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t533;
    *(uint8_t*)0x7fff001fefc6 = t534;
    *(uint8_t*)0x7fff001fefc5 = t535;
    *(uint8_t*)0x7fff001fefc4 = t536;
    *(uint8_t*)0x7fff001fefc3 = t537;
    *(uint8_t*)0x7fff001fefc2 = t538;
    *(uint8_t*)0x7fff001fefc1 = t539;
    *(uint64_t*)0x7fff001fefc0 = v7118;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t519;
    *(uint8_t*)0x7fff001fefbe = t520;
    *(uint8_t*)0x7fff001fefbd = t521;
    *(uint8_t*)0x7fff001fefbc = t522;
    *(uint8_t*)0x7fff001fefbb = t523;
    *(uint8_t*)0x7fff001fefba = t524;
    *(uint8_t*)0x7fff001fefb9 = t525;
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint128_t*)0x7fff001fefb0 = v7133;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t540;
    *(uint8_t*)0x7fff001fef86 = t541;
    *(uint8_t*)0x7fff001fef85 = t542;
    *(uint8_t*)0x7fff001fef84 = t543;
    *(uint8_t*)0x7fff001fef83 = t544;
    *(uint8_t*)0x7fff001fef82 = t545;
    *(uint8_t*)0x7fff001fef81 = t546;
    *(uint64_t*)0x7fff001fef80 = v7090;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
