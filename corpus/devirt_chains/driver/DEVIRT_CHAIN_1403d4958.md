# Devirtualized pseudocode — chain driver_1403d4958

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d4958` |
| seed | `0x1d3fea9c96100577` |
| insns_emulated | `964` |
| expected_insns | `856` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 1103 |
| stmts after lifting | 1958 |
| constant-only writes before fold | 1038 |
| constant-only writes after fold  | 1038 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3014 ^ v3010)
    t4 = (v3016 * v3010)
    t5 = (v3027 >> 0x3c)
    t6 = (v3036 >> 0x20)
    t7 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
    t8 = (v3045 ^ v3023)
    t9 = (v3061 ^ v3059)
   t10 = (v3063 * v3059)
   t11 = (v3074 >> 0x3c)
   t12 = (v3083 >> 0x20)
   t13 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t14 = (v3052 * v3010)
   t15 = (v3092 ^ v3070)
   t16 = (v3103 * v3059)
   t17 = (v3110 ^ v3099)
   t18 = (v3123 ^ v3121)
   t19 = (v3125 * v3121)
   t20 = (v3136 >> 0x3c)
   t21 = (v3145 >> 0x20)
   t22 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t23 = (v3161 + v3114)
   t24 = (v3154 ^ v3132)
   t25 = (v3171 * v3121)
   t26 = (v3178 ^ v3099)
   t27 = (v3189 ^ v3182)
   t28 = (v3200 ^ v3198)
   t29 = (v3213 * v3198)
   t30 = (v3224 >> 0x3c)
   t31 = (v3233 >> 0x20)
   t32 = (v3235 >> (zext<64>(extract<7:0>(v3226)) & 0x3f))
   t33 = (v3242 ^ v3220)
   t34 = (v3249 * v3198)
   t35 = (v3256 ^ v3099)
   t36 = (v3267 ^ v3260)
   t37 = (v3269 | v3191)
   t38 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t39 = (v3012 ^ v3292)
   t40 = (v3294 * v3292)
   t41 = (v3305 >> 0x3c)
   t42 = (v3314 >> 0x20)
   t43 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t44 = (v3323 ^ v3301)
   t45 = (v3330 * v3292)
   t46 = (v3337 ^ v3099)
   t47 = zext<?>(v3412)
   t48 = concat(0x0, ((v3356 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3458)
   t50 = (v3459 * v3163)
   t51 = (v3439 + v3470)
   t52 = (v4391 ^ v4387)
   t53 = (v4393 * v4387)
   t54 = (v4404 >> 0x3c)
   t55 = (v4413 >> 0x20)
   t56 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t57 = (v4422 ^ v4400)
   t58 = (v4448 * v4387)
   t59 = (v4461 ^ v4459)
   t60 = (v4463 * v4459)
   t61 = (v4474 >> 0x3c)
   t62 = (v4483 >> 0x20)
   t63 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t64 = (v4492 ^ v4470)
   t65 = (v4499 * v4459)
   t66 = (v4506 ^ v4455)
   t67 = (v4517 ^ v4510)
   t68 = (v4541 ^ v4539)
   t69 = (v4543 * v4539)
   t70 = (v4554 >> 0x3c)
   t71 = (v4563 >> 0x20)
   t72 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t73 = (v4572 ^ v4550)
   t74 = (v4579 * v4539)
   t75 = (v4586 ^ v4455)
   t76 = (v4597 ^ v4590)
   t77 = (v4665 - v4667)
   t78 = (v4681 | v4599)
   t79 = concat(extract<63:8>(v4599), ((v4688 == 1) ? 0x1 : 0x0))
   t80 = (v4694 ^ v4692)
   t81 = (v4696 * v4692)
   t82 = (v4707 >> 0x3c)
   t83 = (v4716 >> 0x20)
   t84 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t85 = (v4725 ^ v4703)
   t86 = (v4732 * v4692)
   t87 = concat(0x0, (0x1 & ((v4688 == 1) ? 0x1 : 0x0)))
   t88 = (v4739 ^ v4455)
   t89 = (v4757 ^ v4750)
   t90 = concat(0x0, ((v4771 == 1) ? 0x1 : 0x0))
   t91 = (v4790 ^ v4788)
   t92 = (v4792 * v4788)
   t93 = (v4803 >> 0x3c)
   t94 = (v4812 >> 0x20)
   t95 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t96 = zext<?>(v4829)
   t97 = zext<?>(v4832)
   t98 = (v4821 ^ v4799)
   t99 = (v4851 * v4788)
  t100 = (v4858 ^ v4455)
  t101 = (v4862 - v4667)
  t102 = (v4869 - v4677)
  t103 = (v4885 + v4877)
  t104 = (v4887 * v4833)
  t105 = (v4895 + v4677)
  t106 = (v4899 + v4667)
  t107 = (v5109 - v5107)
  t108 = (v5312 - v4667)
  t109 = (v5327 + v5319)
  t110 = (v5329 - v4899)
  t111 = (v5348 - v5132)
  t112 = (v5107 + v5368)
  t113 = (v5393 ^ v5389)
  t114 = (v5395 * v5389)
  t115 = (v5406 >> 0x3c)
  t116 = (v5415 >> 0x20)
  t117 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t118 = (v5431 - v5381)
  t119 = (v5424 ^ v5402)
  t120 = (v5441 * v5389)
  t121 = (v5454 ^ v5452)
  t122 = (v5456 * v5452)
  t123 = (v5467 >> 0x3c)
  t124 = (v5476 >> 0x20)
  t125 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t126 = (v5485 ^ v5463)
  t127 = (v5492 * v5452)
  t128 = (v5499 ^ v5448)
  t129 = (v5510 ^ v5503)
  t130 = (v5521 ^ v5519)
  t131 = (v5523 * v5519)
  t132 = (v5534 >> 0x3c)
  t133 = (v5543 >> 0x20)
  t134 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t135 = (v5552 ^ v5530)
  t136 = (v5559 * v5519)
  t137 = (v5566 ^ v5448)
  t138 = (v5577 ^ v5570)
  t139 = (v5579 | v5512)
  t140 = concat(extract<63:8>(v5512), ((v5612 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v5512), (((v5612 == 1) ? 0x1 : 0x0) & 0x1))
  t142 = (v5625 ^ v5623)
  t143 = (v5627 * v5623)
  t144 = (v5638 >> 0x3c)
  t145 = (v5647 >> 0x20)
  t146 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t147 = (v5656 ^ v5634)
  t148 = (v5663 * v5623)
  t149 = (v5670 ^ v5448)
  t150 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5701)
  t152 = zext<?>(v5704)
  t153 = (v5714 ^ v5712)
  t154 = (v5716 * v5712)
  t155 = (v5727 >> 0x3c)
  t156 = (v5736 >> 0x20)
  t157 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t158 = (v5745 ^ v5723)
  t159 = (v5752 * v5712)
  t160 = (v5759 ^ v5448)
  t161 = (v5763 - v3466)
  t162 = (v5778 - v4899)
  t163 = (v5780 - v5132)
  t164 = (v4899 + v3530)
  t165 = (v5804 + v5368)
  t166 = (v5796 - v5601)
  t167 = (v5812 + v5601)
  t168 = (v5836 + v5828)
  t169 = (v5820 + v5846)
  t170 = (v5848 * v5705)
  t171 = (v5838 + v5856)
  t172 = (v5883 * v5879)
  t173 = (v5889 * v5881)
  t174 = (v5881 * v5900)
  t175 = (v5906 + v5885)
  t176 = (v5902 + v5916)
  t177 = (v5896 - v5916)
  t178 = (v5885 - v5916)
  t179 = (v5928 * v4833)
  t180 = (v5936 + v5957)
  t181 = (v5950 + v5959)
  t182 = (v5961 - v5944)
  t183 = (v5977 + v5969)
  t184 = (v5987 + v5936)
  t185 = (v6001 + v5959)
  t186 = (v5920 + v5944)
  t187 = (v5991 - v5944)
  t188 = (v6010 - v5944)
  t189 = (v6018 + v6044)
  t190 = (v6026 - v6044)
  t191 = (v6034 - v6044)
  t192 = (v6072 + v6056)
  t193 = (v6096 + v6088)
  t194 = (v6106 + v6133)
  t195 = (v6114 - v6133)
  t196 = (v6153 + v6145)
  t197 = (v6155 * v5705)
  t198 = (v6163 + v6137)
  t199 = (v6177 - v6184)
  t200 = (v6194 + v6186)
  t201 = (v6221 - v6184)
  t202 = (v6215 + v6184)
  t203 = (v6228 - v6215)
  t204 = (v6246 + v6238)
  t205 = (v6256 | v5605)
  t206 = (v6248 * v6258)
  t207 = (v6265 + v6236)
  t208 = (v6277 | v4599)
  t209 = concat(extract<63:8>(v6184), 0x0)
  t210 = concat(extract<63:8>(v6184), 0x1c)
  t211 = concat(extract<63:8>(v6236), 0x0)
  t212 = concat(extract<63:8>(v6236), 0x1c)
  t213 = (v6279 | v4519)
  t214 = concat(extract<63:8>(v6167), ((v6327 == 0) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v6167), (((v6327 == 0) ? 0x1 : 0x0) & 0x1c))
  t216 = zext<?>(v6383)
  t217 = zext<?>(v6395)
  t218 = zext<?>(v6404)
  t219 = zext<?>(v6407)
  t220 = (v6419 * v6408)
  t221 = (v6423 + v6417)
  t222 = (v6446 * v6448)
  t223 = (v6450 * v6408)
  t224 = (v6454 + v6448)
  t225 = (v6536 * v6538)
  t226 = (v6516 + v6540)
  t227 = -(v6544)
  t228 = (v6554 + v2991)
  t229 = (v6540 + v6570)
  t230 = (v6570 + v6544)
  t231 = -(v6582)
  t232 = (v6598 + v6590)
  t233 = (v6520 + v6574)
  t234 = (v6528 - v6574)
  t235 = (v6630 + v6656)
  t236 = (v6646 + v6656)
  t237 = -(v6668)
  t238 = (v6676 * v5705)
  t239 = (v6684 + v6660)
  t240 = (v6711 - v6718)
  t241 = (v6728 + v6720)
  t242 = (v6744 - v6718)
  t243 = (v6738 + v6718)
  t244 = (v6751 - v6738)
  t245 = (v6769 + v6761)
  t246 = (v6771 * v6258)
  t247 = (v6779 + v6759)
  t248 = (v6808 + v6816)
  t249 = (v6836 + v6834)
  t250 = (v6818 * v5705)
  t251 = (v6838 + v6846)
  t252 = (v6538 | v6514)
  t253 = (v6876 * v6869)
  t254 = (v6886 * v6882)
  t255 = (v6898 + v6894)
  t256 = (v6894 - v6908)
  t257 = (v6934 + v6926)
  t258 = (v6926 - v6944)
  t259 = (v6948 * v5705)
  t260 = (v6878 + v2792)
  t261 = (v6960 + v6908)
  t262 = (v6976 + v6944)
  t263 = (v6984 + v6956)
  t264 = (v7000 + v6992)
  t265 = (v7002 + v5860)
  t266 = zext<?>(v7125)
  t267 = (v7126 * v7128)
  t268 = zext<?>(v7134)
  t269 = zext<?>(v7137)
  t270 = concat(extract<63:8>(v7050), 0x0)
  t271 = concat(extract<63:8>(v7050), 0x8)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v3012)
  t357 = extract<55:48>(v3012)
  t358 = extract<47:40>(v3012)
  t359 = extract<39:32>(v3012)
  t360 = extract<31:24>(v3012)
  t361 = extract<23:16>(v3012)
  t362 = extract<15:8>(v3012)
  t363 = (v3341 - v3348)
  t364 = extract<63:56>(v3358)
  t365 = extract<55:48>(v3358)
  t366 = extract<47:40>(v3358)
  t367 = extract<39:32>(v3358)
  t368 = extract<31:24>(v3358)
  t369 = extract<23:16>(v3358)
  t370 = extract<15:8>(v3358)
  t371 = extract<63:56>(v3371)
  t372 = extract<55:48>(v3371)
  t373 = extract<47:40>(v3371)
  t374 = extract<39:32>(v3371)
  t375 = extract<31:24>(v3371)
  t376 = extract<23:16>(v3371)
  t377 = extract<15:8>(v3371)
  t378 = extract<63:56>(v3397)
  t379 = extract<55:48>(v3397)
  t380 = extract<47:40>(v3397)
  t381 = extract<39:32>(v3397)
  t382 = extract<31:24>(v3397)
  t383 = extract<23:16>(v3397)
  t384 = extract<15:8>(v3397)
  t385 = extract<31:0>(v2403)
  t386 = extract<63:56>(v3413)
  t387 = extract<55:48>(v3413)
  t388 = extract<47:40>(v3413)
  t389 = extract<39:32>(v3413)
  t390 = extract<63:56>(v3426)
  t391 = extract<55:48>(v3426)
  t392 = extract<47:40>(v3426)
  t393 = extract<39:32>(v3426)
  t394 = extract<31:24>(v3426)
  t395 = extract<23:16>(v3426)
  t396 = extract<15:8>(v3426)
  t397 = (extract<31:0>(v3456) & extract<31:0>(v3290))
  t398 = extract<63:56>(v3466)
  t399 = extract<55:48>(v3466)
  t400 = extract<47:40>(v3466)
  t401 = extract<39:32>(v3466)
  t402 = extract<31:24>(v3466)
  t403 = extract<23:16>(v3466)
  t404 = extract<15:8>(v3466)
  t405 = extract<63:56>(v3530)
  t406 = extract<55:48>(v3530)
  t407 = extract<47:40>(v3530)
  t408 = extract<39:32>(v3530)
  t409 = extract<31:24>(v3530)
  t410 = extract<23:16>(v3530)
  t411 = extract<15:8>(v3530)
  t412 = extract<63:56>(v4519)
  t413 = extract<55:48>(v4519)
  t414 = extract<47:40>(v4519)
  t415 = extract<39:32>(v4519)
  t416 = extract<31:24>(v4519)
  t417 = extract<23:16>(v4519)
  t418 = extract<15:8>(v4519)
  t419 = extract<63:56>(v4599)
  t420 = extract<55:48>(v4599)
  t421 = extract<47:40>(v4599)
  t422 = extract<39:32>(v4599)
  t423 = extract<31:24>(v4599)
  t424 = extract<23:16>(v4599)
  t425 = extract<15:8>(v4599)
  t426 = extract<63:56>(v4766)
  t427 = extract<55:48>(v4766)
  t428 = extract<47:40>(v4766)
  t429 = extract<39:32>(v4766)
  t430 = extract<31:24>(v4766)
  t431 = extract<23:16>(v4766)
  t432 = extract<15:8>(v4766)
  t433 = (0x1 & ((v4688 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v4828)
  t435 = (extract<31:0>(v4786) & v4829)
  t436 = extract<63:56>(v4833)
  t437 = extract<55:48>(v4833)
  t438 = extract<47:40>(v4833)
  t439 = extract<39:32>(v4833)
  t440 = extract<31:24>(v4832)
  t441 = extract<23:16>(v4832)
  t442 = extract<15:8>(v4832)
  t443 = extract<63:56>(v5329)
  t444 = extract<55:48>(v5329)
  t445 = extract<47:40>(v5329)
  t446 = extract<39:32>(v5329)
  t447 = extract<31:24>(v5329)
  t448 = extract<23:16>(v5329)
  t449 = extract<15:8>(v5329)
  t450 = extract<63:56>(v5368)
  t451 = extract<55:48>(v5368)
  t452 = extract<47:40>(v5368)
  t453 = extract<39:32>(v5368)
  t454 = extract<31:24>(v5368)
  t455 = extract<23:16>(v5368)
  t456 = extract<15:8>(v5368)
  t457 = (v5674 - v5681)
  t458 = (((v5612 == 1) ? 0x1 : 0x0) & 0x1)
  t459 = zext<?>(v5700)
  t460 = (extract<31:0>(v5698) & v5701)
  t461 = extract<63:56>(v5860)
  t462 = extract<55:48>(v5860)
  t463 = extract<47:40>(v5860)
  t464 = extract<39:32>(v5860)
  t465 = extract<31:24>(v5860)
  t466 = extract<23:16>(v5860)
  t467 = extract<15:8>(v5860)
  t468 = extract<63:56>(v6331)
  t469 = extract<55:48>(v6331)
  t470 = extract<47:40>(v6331)
  t471 = extract<39:32>(v6331)
  t472 = extract<31:24>(v6331)
  t473 = extract<23:16>(v6331)
  t474 = extract<15:8>(v6331)
  t475 = extract<63:56>(v6167)
  t476 = extract<55:48>(v6167)
  t477 = extract<47:40>(v6167)
  t478 = extract<39:32>(v6167)
  t479 = extract<31:24>(v6167)
  t480 = extract<23:16>(v6167)
  t481 = extract<15:8>(v6167)
  t482 = extract<63:56>(v6269)
  t483 = extract<55:48>(v6269)
  t484 = extract<47:40>(v6269)
  t485 = extract<39:32>(v6269)
  t486 = extract<31:24>(v6269)
  t487 = extract<23:16>(v6269)
  t488 = extract<15:8>(v6269)
  t489 = (((v6327 == 0) ? 0x1 : 0x0) & 0x1c)
  t490 = zext<?>(v6382)
  t491 = (0x1c & v6383)
  t492 = extract<7:0>(v6395)
  t493 = zext<?>(v6403)
  t494 = (v6404 | v5704)
  t495 = extract<63:56>(v6427)
  t496 = extract<55:48>(v6427)
  t497 = extract<47:40>(v6427)
  t498 = extract<39:32>(v6427)
  t499 = extract<31:24>(v6427)
  t500 = extract<23:16>(v6427)
  t501 = extract<15:8>(v6427)
  t502 = extract<63:56>(v6458)
  t503 = extract<55:48>(v6458)
  t504 = extract<47:40>(v6458)
  t505 = extract<39:32>(v6458)
  t506 = extract<31:24>(v6458)
  t507 = extract<23:16>(v6458)
  t508 = extract<15:8>(v6458)
  t509 = extract<63:56>(v6688)
  t510 = extract<55:48>(v6688)
  t511 = extract<47:40>(v6688)
  t512 = extract<39:32>(v6688)
  t513 = extract<31:24>(v6688)
  t514 = extract<23:16>(v6688)
  t515 = extract<15:8>(v6688)
  t516 = extract<63:56>(v6783)
  t517 = extract<55:48>(v6783)
  t518 = extract<47:40>(v6783)
  t519 = extract<39:32>(v6783)
  t520 = extract<31:24>(v6783)
  t521 = extract<23:16>(v6783)
  t522 = extract<15:8>(v6783)
  t523 = extract<63:56>(v6850)
  t524 = extract<55:48>(v6850)
  t525 = extract<47:40>(v6850)
  t526 = extract<39:32>(v6850)
  t527 = extract<31:24>(v6850)
  t528 = extract<23:16>(v6850)
  t529 = extract<15:8>(v6850)
  t530 = extract<7:0>(v7100)
  t531 = zext<?>(v7124)
  t532 = zext<?>(v7130)
  t533 = concat(v7130, v7130)
  t534 = (v7050 - 0x40)
  t535 = (v7050 - 0x320)
  t536 = extract<63:56>(v7096)
  t537 = extract<55:48>(v7096)
  t538 = extract<47:40>(v7096)
  t539 = extract<39:32>(v7096)
  t540 = extract<31:24>(v7096)
  t541 = extract<23:16>(v7096)
  t542 = extract<15:8>(v7096)
  t543 = extract<63:56>(v7050)
  t544 = extract<55:48>(v7050)
  t545 = extract<47:40>(v7050)
  t546 = extract<39:32>(v7050)
  t547 = extract<31:24>(v7050)
  t548 = extract<23:16>(v7050)
  t549 = extract<15:8>(v7050)
  t550 = extract<63:56>(v7130)
  t551 = extract<55:48>(v7130)
  t552 = extract<47:40>(v7130)
  t553 = extract<39:32>(v7130)
  t554 = extract<31:24>(v7130)
  t555 = extract<23:16>(v7130)
  t556 = extract<15:8>(v7130)
  t557 = extract<63:56>(v7044)
  t558 = extract<55:48>(v7044)
  t559 = extract<47:40>(v7044)
  t560 = extract<39:32>(v7044)
  t561 = extract<31:24>(v7044)
  t562 = extract<23:16>(v7044)
  t563 = extract<15:8>(v7044)
  t564 = extract<63:56>(v7122)
  t565 = extract<55:48>(v7122)
  t566 = extract<47:40>(v7122)
  t567 = extract<39:32>(v7122)
  t568 = extract<31:24>(v7122)
  t569 = extract<23:16>(v7122)
  t570 = extract<15:8>(v7122)
  t571 = extract<63:56>(v7094)
  t572 = extract<55:48>(v7094)
  t573 = extract<47:40>(v7094)
  t574 = extract<39:32>(v7094)
  t575 = extract<31:24>(v7094)
  t576 = extract<23:16>(v7094)
  t577 = extract<15:8>(v7094)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140061929: mov rax, qword ptr [r12]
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
    rbx = t2;

    // 0x1427aa4e2: imul rcx, rax
    rcx = v2827;

    // 0x1427aa4e9: mov r13, rdi
    r13 = v2792;

    // 0x1427aa51e: mov rax, r10
    rax = v2879;

    // 0x1427aa521: mov r9, r10
    r9 = v2879;

    // 0x1427aa524: xor r9, r8
    r9 = t3;

    // 0x1427aa527: imul r9, r8
    r9 = t4;

    // 0x1427aa52b: mov rcx, r9
    rcx = v3023;

    // 0x1427aa52e: shr rcx, 0x3c
    rcx = t5;

    // 0x1427aa532: mov rdi, r9
    rdi = v3023;

    // 0x1427aa535: shr rdi, 0x20
    rdi = t6;

    // 0x1427aa539: shr rdi, cl
    rdi = t7;

    // 0x1427aa53c: xor rdi, r9
    rdi = t8;

    // 0x1427aa549: mov r11, r10
    r11 = v2879;

    // 0x1427aa54c: xor r11, r9
    r11 = t9;

    // 0x1427aa54f: imul r11, r9
    r11 = t10;

    // 0x1427aa553: mov rcx, r11
    rcx = v3070;

    // 0x1427aa556: shr rcx, 0x3c
    rcx = t11;

    // 0x1427aa55a: mov r10, r11
    r10 = v3070;

    // 0x1427aa55d: shr r10, 0x20
    r10 = t12;

    // 0x1427aa561: shr r10, cl
    r10 = t13;

    // 0x1427aa564: imul rdi, r8
    rdi = t14;

    // 0x1427aa568: xor r10, r11
    r10 = t15;

    // 0x1427aa56b: imul r10, r9
    r10 = t16;

    // 0x1427aa56f: xor r10, rdi
    r10 = t17;

    // 0x1427aa57c: mov r11, rax
    r11 = v3012;

    // 0x1427aa57f: xor r11, r8
    r11 = t18;

    // 0x1427aa582: imul r11, r8
    r11 = t19;

    // 0x1427aa586: mov rcx, r11
    rcx = v3132;

    // 0x1427aa589: shr rcx, 0x3c
    rcx = t20;

    // 0x1427aa58d: mov rbx, r11
    rbx = v3132;

    // 0x1427aa590: shr rbx, 0x20
    rbx = t21;

    // 0x1427aa594: shr rbx, cl
    rbx = t22;

    // 0x1427aa5a1: add r9, r10
    r9 = t23;

    // 0x1427aa5a4: xor rbx, r11
    rbx = t24;

    // 0x1427aa5a7: imul rbx, r8
    rbx = t25;

    // 0x1427aa5ab: xor rbx, rdi
    rbx = t26;

    // 0x1427aa5b8: xor r8, rbx
    r8 = t27;

    // 0x1427aa5c5: mov r11, rax
    r11 = v3012;

    // 0x1427aa5cc: xor r11, r10
    r11 = t28;

    // 0x1427aa5cf: imul r11, r10
    r11 = t29;

    // 0x1427aa5d3: mov rcx, r11
    rcx = v3220;

    // 0x1427aa5d6: shr rcx, 0x3c
    rcx = t30;

    // 0x1427aa5da: mov rbx, r11
    rbx = v3220;

    // 0x1427aa5dd: shr rbx, 0x20
    rbx = t31;

    // 0x1427aa5e1: shr rbx, cl
    rbx = t32;

    // 0x1427aa5e4: xor rbx, r11
    rbx = t33;

    // 0x1427aa5e7: imul rbx, r10
    rbx = t34;

    // 0x1427aa5eb: xor rbx, rdi
    rbx = t35;

    // 0x1427aa5f8: xor rcx, rbx
    rcx = t36;

    // 0x1427aa5fe: or rcx, r8
    rcx = t37;

    // 0x1427aa601: sete r10b
    r10 = t38;

    // 0x1427aa60f: xor rax, r8
    rax = t39;

    // 0x1427aa612: imul rax, r8
    rax = t40;

    // 0x1427aa616: mov rcx, rax
    rcx = v3301;

    // 0x1427aa619: shr rcx, 0x3c
    rcx = t41;

    // 0x1427aa61d: mov rbx, rax
    rbx = v3301;

    // 0x1427aa620: shr rbx, 0x20
    rbx = t42;

    // 0x1427aa624: shr rbx, cl
    rbx = t43;

    // 0x1427aa627: xor rbx, rax
    rbx = t44;

    // 0x1427aa62a: imul rbx, r8
    rbx = t45;

    // 0x1427aa62e: xor rbx, rdi
    rbx = t46;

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
    rcx = t47;

    // 0x1427aa68b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1427aa69a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1427aa6b1: sete cl
    rcx = t48;

    // 0x1427aa6b4: and ecx, r10d
    rcx = t49;

    // 0x1427aa6b7: imul rcx, r9
    rcx = t50;

    // 0x1427aa6bb: mov rax, rcx
    rax = v3466;

    // 0x1427aa6df: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3502;

    // 0x1427aa6ea: add rdi, rax
    rdi = t51;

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

    // 0x1427aa7fa: imul r10, qword ptr [rbp - 0x18]
    r10 = v3766;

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

    // 0x1427aa95f: imul rax, qword ptr [rbp - 0x18]
    rax = v4371;

    // 0x1427aa964: mov r8, rax
    r8 = v4381;

    // 0x1427aa971: mov r12, qword ptr [rbp - 0x50]
    r12 = v3012;

    // 0x1427aa975: mov rdi, r12
    rdi = v4389;

    // 0x1427aa978: xor rdi, rsi
    rdi = t52;

    // 0x1427aa97b: imul rdi, rsi
    rdi = t53;

    // 0x1427aa97f: mov rcx, rdi
    rcx = v4400;

    // 0x1427aa982: shr rcx, 0x3c
    rcx = t54;

    // 0x1427aa986: mov rax, rdi
    rax = v4400;

    // 0x1427aa989: shr rax, 0x20
    rax = t55;

    // 0x1427aa98d: shr rax, cl
    rax = t56;

    // 0x1427aa997: xor rax, rdi
    rax = t57;

    // 0x1427aa99a: imul rax, rsi
    rax = t58;

    // 0x1427aa9a8: mov rsi, r12
    rsi = v4389;

    // 0x1427aa9ab: xor rsi, rdx
    rsi = t59;

    // 0x1427aa9ae: imul rsi, rdx
    rsi = t60;

    // 0x1427aa9b2: mov rcx, rsi
    rcx = v4470;

    // 0x1427aa9b5: shr rcx, 0x3c
    rcx = t61;

    // 0x1427aa9b9: mov rdi, rsi
    rdi = v4470;

    // 0x1427aa9bc: shr rdi, 0x20
    rdi = t62;

    // 0x1427aa9c0: shr rdi, cl
    rdi = t63;

    // 0x1427aa9c3: xor rdi, rsi
    rdi = t64;

    // 0x1427aa9c6: imul rdi, rdx
    rdi = t65;

    // 0x1427aa9ca: xor rdi, rax
    rdi = t66;

    // 0x1427aa9d7: xor rcx, rdi
    rcx = t67;

    // 0x1427aa9da: mov r8, rcx
    r8 = v4519;

    // 0x1427aa9ee: mov rsi, r12
    rsi = v4389;

    // 0x1427aa9f1: xor rsi, rdx
    rsi = t68;

    // 0x1427aa9f4: imul rsi, rdx
    rsi = t69;

    // 0x1427aa9f8: mov rcx, rsi
    rcx = v4550;

    // 0x1427aa9fb: shr rcx, 0x3c
    rcx = t70;

    // 0x1427aa9ff: mov rdi, rsi
    rdi = v4550;

    // 0x1427aaa02: shr rdi, 0x20
    rdi = t71;

    // 0x1427aaa06: shr rdi, cl
    rdi = t72;

    // 0x1427aaa09: xor rdi, rsi
    rdi = t73;

    // 0x1427aaa0c: imul rdi, rdx
    rdi = t74;

    // 0x1427aaa10: xor rdi, rax
    rdi = t75;

    // 0x1427aaa1d: xor rdx, rdi
    rdx = t76;

    // 0x1427aaa33: mov r14, r15
    r14 = v2794;

    // 0x1427aaa3a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3597;

    // 0x1427aaa4f: mov r15, qword ptr [rbp - 0x58]
    r15 = v3466;

    // 0x1427aaa53: sub rsi, r15
    rsi = t77;

    // 0x1427aaa56: imul rsi, rcx
    rsi = v4669;

    // 0x1427aaa5a: mov rcx, r8
    rcx = v4526;

    // 0x1427aaa5d: or rcx, rdx
    rcx = t78;

    // 0x1427aaa60: sete dl
    rdx = t79;

    // 0x1427aaa6d: mov r8, r12
    r8 = v4389;

    // 0x1427aaa70: xor r8, rdi
    r8 = t80;

    // 0x1427aaa73: imul r8, rdi
    r8 = t81;

    // 0x1427aaa77: mov rcx, r8
    rcx = v4703;

    // 0x1427aaa7a: shr rcx, 0x3c
    rcx = t82;

    // 0x1427aaa7e: mov r11, r8
    r11 = v4703;

    // 0x1427aaa81: shr r11, 0x20
    r11 = t83;

    // 0x1427aaa85: shr r11, cl
    r11 = t84;

    // 0x1427aaa88: xor r11, r8
    r11 = t85;

    // 0x1427aaa8b: imul r11, rdi
    r11 = t86;

    // 0x1427aaa8f: and r10b, dl
    r10 = t87;

    // 0x1427aaa92: xor r11, rax
    r11 = t88;

    // 0x1427aaaa1: xor rdx, r11
    rdx = t89;

    // 0x1427aaaab: sete cl
    rcx = t90;

    // 0x1427aaaae: mov r11, rcx
    r11 = v4784;

    // 0x1427aaabb: mov rdi, r12
    rdi = v4389;

    // 0x1427aaabe: xor rdi, rdx
    rdi = t91;

    // 0x1427aaac1: imul rdi, rdx
    rdi = t92;

    // 0x1427aaac5: mov rcx, rdi
    rcx = v4799;

    // 0x1427aaac8: shr rcx, 0x3c
    rcx = t93;

    // 0x1427aaacc: mov r8, rdi
    r8 = v4799;

    // 0x1427aaacf: shr r8, 0x20
    r8 = t94;

    // 0x1427aaad3: shr r8, cl
    r8 = t95;

    // 0x1427aaad6: movzx ecx, r10b
    rcx = t96;

    // 0x1427aaada: and r11d, ecx
    r11 = t97;

    // 0x1427aaae1: xor r8, rdi
    r8 = t98;

    // 0x1427aaae4: imul r8, rdx
    r8 = t99;

    // 0x1427aaae8: xor r8, rax
    r8 = t100;

    // 0x1427aaaeb: sub r8, r15
    r8 = t101;

    // 0x1427aaaee: sub r8, rsi
    r8 = t102;

    // 0x1427aaafb: add rdx, r8
    rdx = t103;

    // 0x1427aaafe: imul rdx, r11
    rdx = t104;

    // 0x1427aab02: add rdx, rsi
    rdx = t105;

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
    r10 = t106;

    // 0x1427aabc7: sub r13, r10
    r13 = t107;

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
    r11 = t108;

    // 0x1427aac79: add rbx, r11
    rbx = t109;

    // 0x1427aac80: sub rbx, rdx
    rbx = t110;

    // 0x1427aac83: sub rbx, r13
    rbx = t111;

    // 0x1427aac8a: lea rax, [rbx + r13]
    rax = v5132;

    // 0x1427aac92: add r10, rax
    r10 = t112;

    // 0x1427aac9f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3012;

    // 0x1427aaca3: mov r11, r12
    r11 = v5391;

    // 0x1427aaca6: xor r11, r8
    r11 = t113;

    // 0x1427aaca9: imul r11, r8
    r11 = t114;

    // 0x1427aacad: mov rcx, r11
    rcx = v5402;

    // 0x1427aacb0: shr rcx, 0x3c
    rcx = t115;

    // 0x1427aacb4: mov rax, r11
    rax = v5402;

    // 0x1427aacb7: shr rax, 0x20
    rax = t116;

    // 0x1427aacbb: shr rax, cl
    rax = t117;

    // 0x1427aacc8: sub rsi, r10
    rsi = t118;

    // 0x1427aaccb: xor rax, r11
    rax = t119;

    // 0x1427aacce: imul rax, r8
    rax = t120;

    // 0x1427aacdc: mov r8, r12
    r8 = v5391;

    // 0x1427aacdf: xor r8, rdi
    r8 = t121;

    // 0x1427aace2: imul r8, rdi
    r8 = t122;

    // 0x1427aace6: mov rcx, r8
    rcx = v5463;

    // 0x1427aace9: shr rcx, 0x3c
    rcx = t123;

    // 0x1427aaced: mov r11, r8
    r11 = v5463;

    // 0x1427aacf0: shr r11, 0x20
    r11 = t124;

    // 0x1427aacf4: shr r11, cl
    r11 = t125;

    // 0x1427aacf7: xor r11, r8
    r11 = t126;

    // 0x1427aacfa: imul r11, rdi
    r11 = t127;

    // 0x1427aacfe: xor r11, rax
    r11 = t128;

    // 0x1427aad0b: xor rdi, r11
    rdi = t129;

    // 0x1427aad18: mov r11, r12
    r11 = v5391;

    // 0x1427aad1b: xor r11, r8
    r11 = t130;

    // 0x1427aad1e: imul r11, r8
    r11 = t131;

    // 0x1427aad22: mov rcx, r11
    rcx = v5530;

    // 0x1427aad25: shr rcx, 0x3c
    rcx = t132;

    // 0x1427aad29: mov r15, r11
    r15 = v5530;

    // 0x1427aad2c: shr r15, 0x20
    r15 = t133;

    // 0x1427aad30: shr r15, cl
    r15 = t134;

    // 0x1427aad33: xor r15, r11
    r15 = t135;

    // 0x1427aad36: imul r15, r8
    r15 = t136;

    // 0x1427aad3a: xor r15, rax
    r15 = t137;

    // 0x1427aad47: xor rcx, r15
    rcx = t138;

    // 0x1427aad4a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x1427aad51: mov r9, qword ptr [rbp - 0x18]
    r9 = v2866;

    // 0x1427aad5c: imul rsi, r8
    rsi = v5433;

    // 0x1427aad60: mov r10, r8
    r10 = v5599;

    // 0x1427aad63: or rcx, rdi
    rcx = t139;

    // 0x1427aad66: sete dil
    rdi = t140;

    // 0x1427aad6a: and dil, r9b
    rdi = t141;

    // 0x1427aad77: mov r11, r12
    r11 = v5391;

    // 0x1427aad7a: xor r11, r8
    r11 = t142;

    // 0x1427aad7d: imul r11, r8
    r11 = t143;

    // 0x1427aad81: mov rcx, r11
    rcx = v5634;

    // 0x1427aad84: shr rcx, 0x3c
    rcx = t144;

    // 0x1427aad88: mov r15, r11
    r15 = v5634;

    // 0x1427aad8b: shr r15, 0x20
    r15 = t145;

    // 0x1427aad8f: shr r15, cl
    r15 = t146;

    // 0x1427aad92: xor r15, r11
    r15 = t147;

    // 0x1427aad95: imul r15, r8
    r15 = t148;

    // 0x1427aad99: xor r15, rax
    r15 = t149;

    // 0x1427aadac: sete r9b
    r9 = t150;

    // 0x1427aadb0: movzx ecx, dil
    rcx = t151;

    // 0x1427aadb4: and r9d, ecx
    r9 = t152;

    // 0x1427aadc1: mov r11, r12
    r11 = v5391;

    // 0x1427aadc4: xor r11, r8
    r11 = t153;

    // 0x1427aadc7: imul r11, r8
    r11 = t154;

    // 0x1427aadcb: mov rcx, r11
    rcx = v5723;

    // 0x1427aadce: shr rcx, 0x3c
    rcx = t155;

    // 0x1427aadd2: mov rdi, r11
    rdi = v5723;

    // 0x1427aadd5: shr rdi, 0x20
    rdi = t156;

    // 0x1427aadd9: shr rdi, cl
    rdi = t157;

    // 0x1427aaddc: xor rdi, r11
    rdi = t158;

    // 0x1427aaddf: imul rdi, r8
    rdi = t159;

    // 0x1427aade3: xor rdi, rax
    rdi = t160;

    // 0x1427aade6: sub rdi, qword ptr [rbp - 0x58]
    rdi = t161;

    // 0x1427aadea: mov r8, rdi
    r8 = v5770;

    // 0x1427aaded: sub r8, rdx
    r8 = t162;

    // 0x1427aadf0: sub r8, r13
    r8 = t163;

    // 0x1427aadf3: sub r8, rbx
    r8 = v5788;

    // 0x1427aadf6: add rdx, qword ptr [rbp - 0x78]
    rdx = t164;

    // 0x1427aadfa: add rdx, qword ptr [rbp - 0x30]
    rdx = t165;

    // 0x1427aadfe: sub r8, rsi
    r8 = t166;

    // 0x1427aae01: add rdx, rsi
    rdx = t167;

    // 0x1427aae0e: add rax, rdx
    rax = t168;

    // 0x1427aae1b: add r8, rcx
    r8 = t169;

    // 0x1427aae1e: imul r8, r9
    r8 = t170;

    // 0x1427aae22: add rax, r8
    rax = t171;

    // 0x1427aae33: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3358;

    // 0x1427aae3a: mov rbx, rdx
    rbx = v5881;

    // 0x1427aae3d: imul rbx, r8
    rbx = t172;

    // 0x1427aae44: imul r8, rdx
    r8 = t173;

    // 0x1427aae52: imul rdx, rsi
    rdx = t174;

    // 0x1427aae56: mov rax, qword ptr [rbp - 0xb0]
    rax = v3413;

    // 0x1427aae5d: add rax, rbx
    rax = t175;

    // 0x1427aae60: imul rax, qword ptr [rbp - 0x70]
    rax = v5908;

    // 0x1427aae65: add rdx, rax
    rdx = t176;

    // 0x1427aae68: sub r8, rax
    r8 = t177;

    // 0x1427aae6b: sub rbx, rax
    rbx = t178;

    // 0x1427aae6e: imul r8, qword ptr [rbp - 0x68]
    r8 = t179;

    // 0x1427aae80: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1427aae84: lea r15, [rbx + rax]
    r15 = t180;

    // 0x1427aae88: add r13, r15
    r13 = t181;

    // 0x1427aae8b: sub r13, r8
    r13 = t182;

    // 0x1427aae98: add r11, r13
    r11 = t183;

    // 0x1427aae9f: add rsi, rbx
    rsi = t184;

    // 0x1427aaeaf: mov rcx, r14
    rcx = v5586;

    // 0x1427aaeb2: add rbx, r15
    rbx = t185;

    // 0x1427aaeb5: add rdx, r8
    rdx = t186;

    // 0x1427aaeb8: sub rsi, r8
    rsi = t187;

    // 0x1427aaebb: sub rbx, r8
    rbx = t188;

    // 0x1427aaebe: mov r14, qword ptr [rbp - 0x10]
    r14 = v5119;

    // 0x1427aaec2: imul r11, r14
    r11 = v5979;

    // 0x1427aaec6: add rdx, r11
    rdx = t189;

    // 0x1427aaec9: sub rsi, r11
    rsi = t190;

    // 0x1427aaecc: sub rbx, r11
    rbx = t191;

    // 0x1427aaed9: add r8, rsi
    r8 = t192;

    // 0x1427aaedc: mov r15, qword ptr [rbp - 0x20]
    r15 = v5243;

    // 0x1427aaee4: sub rbx, r8
    rbx = v6064;

    // 0x1427aaef1: add r11, rbx
    r11 = t193;

    // 0x1427aaef4: add rdx, r8
    rdx = v6048;

    // 0x1427aaef7: sub rsi, r8
    rsi = v6056;

    // 0x1427aaefe: imul r11, r10
    r11 = v6098;

    // 0x1427aaf02: add rdx, r11
    rdx = t194;

    // 0x1427aaf05: sub rsi, r11
    rsi = t195;

    // 0x1427aaf12: add rbx, rsi
    rbx = t196;

    // 0x1427aaf15: imul rbx, r9
    rbx = t197;

    // 0x1427aaf19: add rbx, rdx
    rbx = t198;

    // 0x1427aaf29: mov rax, qword ptr [rbp - 0xb8]
    rax = v3371;

    // 0x1427aaf30: sub rdx, rax
    rdx = t199;

    // 0x1427aaf3d: add rsi, rdx
    rsi = t200;

    // 0x1427aaf40: mov r8, r15
    r8 = v6082;

    // 0x1427aaf43: mov r13, r15
    r13 = v6082;

    // 0x1427aaf46: or r8, r14
    r8 = v6042;

    // 0x1427aaf49: imul rsi, r8
    rsi = v6196;

    // 0x1427aaf5a: sub rdx, rax
    rdx = t201;

    // 0x1427aaf5d: lea r11, [rsi + rax]
    r11 = t202;

    // 0x1427aaf61: sub rdx, rsi
    rdx = t203;

    // 0x1427aaf6e: add rsi, rdx
    rsi = t204;

    // 0x1427aaf71: mov rdx, r9
    rdx = v5705;

    // 0x1427aaf74: or rdx, r10
    rdx = t205;

    // 0x1427aaf77: imul rsi, rdx
    rsi = t206;

    // 0x1427aaf7b: add rsi, r11
    rsi = t207;

    // 0x1427aaf7e: mov r14, qword ptr [rbp - 0x88]
    r14 = v4766;

    // 0x1427aaf85: or r14, qword ptr [rbp - 0x90]
    r14 = t208;

    // 0x1427aaf8c: mov al, byte ptr [rbp - 4]
    rax = t209;

    // 0x1427aaf92: or al, cl
    rax = t210;

    // 0x1427aaf94: mov r11b, byte ptr [rbp - 3]
    r11 = t211;

    // 0x1427aaf98: or r11b, cl
    r11 = t212;

    // 0x1427aafa5: or r14, qword ptr [rbp - 0x98]
    r14 = t213;

    // 0x1427aafac: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1427aafb3: mov r10, qword ptr [rbp - 0x18]
    r10 = v5860;

    // 0x1427aafc5: setne bl
    rbx = t214;

    // 0x1427aafc8: or bl, r15b
    rbx = t214;

    // 0x1427aafcb: and bl, cl
    rbx = t215;

    // 0x1427aafcd: movzx esi, bl
    rsi = t216;

    // 0x1427aafd0: or esi, r13d
    rsi = t216;

    // 0x1427aafd6: and ebx, esi
    rbx = t217;

    // 0x1427aafd8: movzx esi, bl
    rsi = t218;

    // 0x1427aafdb: or esi, r9d
    rsi = t219;

    // 0x1427aafe8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3384;

    // 0x1427aaff3: imul r11, rsi
    r11 = t220;

    // 0x1427aaff7: add r11, rax
    r11 = t221;

    // 0x1427ab00c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3397;

    // 0x1427ab013: imul r11, rax
    r11 = t222;

    // 0x1427ab017: imul r11, rsi
    r11 = t223;

    // 0x1427ab01b: add r11, rax
    r11 = t224;

    // 0x1427ab030: mov rax, qword ptr [rbp - 0x60]
    rax = v3410;

    // 0x1427ab042: mov r11, rax
    r11 = v6479;

    // 0x1427ab050: mov rax, qword ptr [rbp - 0x80]
    rax = v4286;

    // 0x1427ab054: add rax, r11
    rax = v6504;

    // 0x1427ab057: mov r14, qword ptr [rbp - 0x70]
    r14 = v4647;

    // 0x1427ab05b: imul rax, r14
    rax = v6506;

    // 0x1427ab05f: add rsi, rax
    rsi = v6516;

    // 0x1427ab065: mov r13, rbx
    r13 = v6528;

    // 0x1427ab068: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4833;

    // 0x1427ab06c: imul r13, rcx
    r13 = t225;

    // 0x1427ab070: add rax, r13
    rax = t226;

    // 0x1427ab073: mov r15, r11
    r15 = v6489;

    // 0x1427ab076: sub r15, rax
    r15 = t227;

    // 0x1427ab079: add r15, qword ptr [rbp - 0xd0]
    r15 = t228;

    // 0x1427ab080: imul r15, qword ptr [rbp - 0x10]
    r15 = v6562;

    // 0x1427ab085: add r13, r15
    r13 = t229;

    // 0x1427ab088: add r15, rax
    r15 = t230;

    // 0x1427ab08b: sub r11, r15
    r11 = t231;

    // 0x1427ab098: add r10, r11
    r10 = t232;

    // 0x1427ab09b: add rsi, r13
    rsi = t233;

    // 0x1427ab09e: sub rbx, r13
    rbx = t234;

    // 0x1427ab0a1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5243;

    // 0x1427ab0a9: add rsi, r10
    rsi = v6608;

    // 0x1427ab0ac: sub rbx, r10
    rbx = v6616;

    // 0x1427ab0af: add r10, r15
    r10 = v6582;

    // 0x1427ab0b2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5605;

    // 0x1427ab0b6: imul rbx, r15
    rbx = v6638;

    // 0x1427ab0ba: add rsi, rbx
    rsi = t235;

    // 0x1427ab0bd: add r10, rbx
    r10 = t236;

    // 0x1427ab0c0: neg r10
    r10 = t237;

    // 0x1427ab0c3: imul r10, r9
    r10 = t238;

    // 0x1427ab0c7: add r10, rsi
    r10 = t239;

    // 0x1427ab0dc: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2794;

    // 0x1427ab0e3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3426;

    // 0x1427ab0ea: sub rsi, rax
    rsi = t240;

    // 0x1427ab0f7: add r10, rsi
    r10 = t241;

    // 0x1427ab0fa: imul r10, r8
    r10 = v6730;

    // 0x1427ab10b: sub rsi, rax
    rsi = t242;

    // 0x1427ab10e: lea r8, [r10 + rax]
    r8 = t243;

    // 0x1427ab112: sub rsi, r10
    rsi = t244;

    // 0x1427ab11f: add r10, rsi
    r10 = t245;

    // 0x1427ab122: imul r10, rdx
    r10 = t246;

    // 0x1427ab126: add r10, r8
    r10 = t247;

    // 0x1427ab131: mov rax, qword ptr [rbp - 0x38]
    rax = v5329;

    // 0x1427ab139: sub rdi, rax
    rdi = v5770;

    // 0x1427ab146: add rdi, rdx
    rdi = t248;

    // 0x1427ab149: add rax, qword ptr [rbp - 0x78]
    rax = v3530;

    // 0x1427ab14d: mov rdx, rax
    rdx = v6826;

    // 0x1427ab15a: add rax, rdx
    rax = t249;

    // 0x1427ab15d: imul rdi, r9
    rdi = t250;

    // 0x1427ab161: add rax, rdi
    rax = t251;

    // 0x1427ab16c: or rcx, r14
    rcx = t252;

    // 0x1427ab179: imul rax, rcx
    rax = t253;

    // 0x1427ab17d: mov rdx, rcx
    rdx = v6869;

    // 0x1427ab191: imul rcx, rdx
    rcx = t254;

    // 0x1427ab19f: add rdx, rcx
    rdx = t255;

    // 0x1427ab1a2: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6900;

    // 0x1427ab1a7: sub rcx, rdx
    rcx = t256;

    // 0x1427ab1aa: mov rsi, rcx
    rsi = v6912;

    // 0x1427ab1b1: sub rcx, rsi
    rcx = v6912;

    // 0x1427ab1be: add rdi, rcx
    rdi = t257;

    // 0x1427ab1c1: imul rdi, r15
    rdi = v6936;

    // 0x1427ab1c5: sub rcx, rdi
    rcx = t258;

    // 0x1427ab1c8: imul rcx, r9
    rcx = t259;

    // 0x1427ab1cc: add rax, qword ptr [rbp - 0x40]
    rax = t260;

    // 0x1427ab1d0: add rax, rdx
    rax = t261;

    // 0x1427ab1d3: add rax, rsi
    rax = v6968;

    // 0x1427ab1d6: add rax, rdi
    rax = t262;

    // 0x1427ab1d9: add rax, rcx
    rax = t263;

    // 0x1427ab1e6: add rdx, rax
    rdx = t264;

    // 0x1427ab1e9: add rdx, qword ptr [rbp - 0x18]
    rdx = t265;

    // 0x1427ab1f4: pop rbp
    rbp = v2057;

    // 0x14042987a: mov rsp, r12
    rsp = v6329;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6167;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6269;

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
    r9 = v6458;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6688;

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
    rdx = v6783;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v7044;

    // 0x14027c203: movzx edx, dl
    rdx = t266;

    // 0x14027c210: imul rdx, r9
    rdx = t267;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t268;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t269;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t270;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t271;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d496f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14006193a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14006194b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427aa437: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427aa486: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x29b1c01cc96b0fab;

    // 0x1427aa489: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1427aa49a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x29b1c01cc96b0fac;

    // 0x1427aa4a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1427aa4ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x72432766573df8b0;

    // 0x1427aa4c1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x1427aa4cf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x72432766573df8af;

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
    *(uint8_t*)0x7fff001fed67 = 0x60;
    *(uint8_t*)0x7fff001fed66 = 0x8a;
    *(uint8_t*)0x7fff001fed65 = 0x9d;
    *(uint8_t*)0x7fff001fed64 = 0x41;
    *(uint8_t*)0x7fff001fed63 = 0x8;
    *(uint8_t*)0x7fff001fed62 = 0x1c;
    *(uint8_t*)0x7fff001fed61 = 0x4e;
    *(uint64_t*)0x7fff001fed60 = v2991;

    // 0x1427aa5c8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t356;
    *(uint8_t*)0x7fff001fede6 = t357;
    *(uint8_t*)0x7fff001fede5 = t358;
    *(uint8_t*)0x7fff001fede4 = t359;
    *(uint8_t*)0x7fff001fede3 = t360;
    *(uint8_t*)0x7fff001fede2 = t361;
    *(uint8_t*)0x7fff001fede1 = t362;
    *(uint64_t*)0x7fff001fede0 = v3012;

    // 0x1427aa63b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x1427aa643: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v3358;

    // 0x1427aa64f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t371;
    *(uint8_t*)0x7fff001fed7e = t372;
    *(uint8_t*)0x7fff001fed7d = t373;
    *(uint8_t*)0x7fff001fed7c = t374;
    *(uint8_t*)0x7fff001fed7b = t375;
    *(uint8_t*)0x7fff001fed7a = t376;
    *(uint8_t*)0x7fff001fed79 = t377;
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
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v3397;

    // 0x1427aa67c: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t385;

    // 0x1427aa684: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t386;
    *(uint8_t*)0x7fff001fed86 = t387;
    *(uint8_t*)0x7fff001fed85 = t388;
    *(uint8_t*)0x7fff001fed84 = t389;
    *(uint8_t*)0x7fff001fed83 = t339;
    *(uint8_t*)0x7fff001fed82 = t340;
    *(uint8_t*)0x7fff001fed81 = t341;
    *(uint64_t*)0x7fff001fed80 = v3413;

    // 0x1427aa693: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t390;
    *(uint8_t*)0x7fff001fed5e = t391;
    *(uint8_t*)0x7fff001fed5d = t392;
    *(uint8_t*)0x7fff001fed5c = t393;
    *(uint8_t*)0x7fff001fed5b = t394;
    *(uint8_t*)0x7fff001fed5a = t395;
    *(uint8_t*)0x7fff001fed59 = t396;
    *(uint64_t*)0x7fff001fed58 = v3426;

    // 0x1427aa6a8: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fed57 = 0x60;
    *(uint8_t*)0x7fff001fed56 = 0x8a;
    *(uint8_t*)0x7fff001fed55 = 0x9d;
    *(uint8_t*)0x7fff001fed54 = 0x41;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0x1c;
    *(uint8_t*)0x7fff001fed51 = 0x4e;
    *(uint64_t*)0x7fff001fed50 = v2991;

    // 0x1427aa6b4: and ecx, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x1427aa6be: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t398;
    *(uint8_t*)0x7fff001fedde = t399;
    *(uint8_t*)0x7fff001feddd = t400;
    *(uint8_t*)0x7fff001feddc = t401;
    *(uint8_t*)0x7fff001feddb = t402;
    *(uint8_t*)0x7fff001fedda = t403;
    *(uint8_t*)0x7fff001fedd9 = t404;
    *(uint64_t*)0x7fff001fedd8 = v3466;

    // 0x1427aa6ed: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t405;
    *(uint8_t*)0x7fff001fedbe = t406;
    *(uint8_t*)0x7fff001fedbd = t407;
    *(uint8_t*)0x7fff001fedbc = t408;
    *(uint8_t*)0x7fff001fedbb = t409;
    *(uint8_t*)0x7fff001fedba = t410;
    *(uint8_t*)0x7fff001fedb9 = t411;
    *(uint64_t*)0x7fff001fedb8 = v3530;

    // 0x1427aa706: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7796e07b49535197;

    // 0x1427aa709: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427aa719: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7796e07b49535198;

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
    *(uint8_t*)0x7fff001fed9f = t412;
    *(uint8_t*)0x7fff001fed9e = t413;
    *(uint8_t*)0x7fff001fed9d = t414;
    *(uint8_t*)0x7fff001fed9c = t415;
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
    *(uint64_t*)0x7fff001fed98 = v4519;

    // 0x1427aaa20: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v4599;

    // 0x1427aaa2d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x1427aaa36: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd4;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xc8;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0x8b;
    *(uint8_t*)0x7fff001fedea = 0xbd;
    *(uint8_t*)0x7fff001fede9 = 0x22;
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
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v4766;

    // 0x1427aaad6: movzx ecx, r10b
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x1427aaada: and r11d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x1427aaadd: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t436;
    *(uint8_t*)0x7fff001fedce = t437;
    *(uint8_t*)0x7fff001fedcd = t438;
    *(uint8_t*)0x7fff001fedcc = t439;
    *(uint8_t*)0x7fff001fedcb = t440;
    *(uint8_t*)0x7fff001fedca = t441;
    *(uint8_t*)0x7fff001fedc9 = t442;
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
    *(uint8_t*)0x7fff001fedff = t443;
    *(uint8_t*)0x7fff001fedfe = t444;
    *(uint8_t*)0x7fff001fedfd = t445;
    *(uint8_t*)0x7fff001fedfc = t446;
    *(uint8_t*)0x7fff001fedfb = t447;
    *(uint8_t*)0x7fff001fedfa = t448;
    *(uint8_t*)0x7fff001fedf9 = t449;
    *(uint64_t*)0x7fff001fedf8 = v5329;

    // 0x1427aac8e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v5368;

    // 0x1427aada9: cmp r15, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x1427aadb0: movzx ecx, dil
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x1427aadb4: and r9d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1427aae25: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v5860;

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
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6331;

    // 0x1427aafbb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v6167;

    // 0x1427aafc0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v6269;

    // 0x1427aafcd: movzx esi, bl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1427aafd6: and ebx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1427aafd8: movzx esi, bl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1427aafdb: or esi, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1427aaffa: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t495;
    *(uint8_t*)0x7fff001feeee = t496;
    *(uint8_t*)0x7fff001feeed = t497;
    *(uint8_t*)0x7fff001feeec = t498;
    *(uint8_t*)0x7fff001feeeb = t499;
    *(uint8_t*)0x7fff001feeea = t500;
    *(uint8_t*)0x7fff001feee9 = t501;
    *(uint64_t*)0x7fff001feee8 = v6427;

    // 0x1427ab01e: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v6458;

    // 0x1427ab0ca: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t509;
    *(uint8_t*)0x7fff001fef36 = t510;
    *(uint8_t*)0x7fff001fef35 = t511;
    *(uint8_t*)0x7fff001fef34 = t512;
    *(uint8_t*)0x7fff001fef33 = t513;
    *(uint8_t*)0x7fff001fef32 = t514;
    *(uint8_t*)0x7fff001fef31 = t515;
    *(uint64_t*)0x7fff001fef30 = v6688;

    // 0x1427ab129: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v6783;

    // 0x1427ab164: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v6850;

    // 0x14042987d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x140429882;

    // 0x14042988a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x14042988e;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t532;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t533;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t534;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t535;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t536;
    *(uint8_t*)0x7fff001feff6 = t537;
    *(uint8_t*)0x7fff001feff5 = t538;
    *(uint8_t*)0x7fff001feff4 = t539;
    *(uint8_t*)0x7fff001feff3 = t540;
    *(uint8_t*)0x7fff001feff2 = t541;
    *(uint8_t*)0x7fff001feff1 = t542;
    *(uint64_t*)0x7fff001feff0 = v7096;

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
    *(uint64_t*)0x7fff001fefe0 = v7128;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v7050;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t550;
    *(uint8_t*)0x7fff001fefd6 = t551;
    *(uint8_t*)0x7fff001fefd5 = t552;
    *(uint8_t*)0x7fff001fefd4 = t553;
    *(uint8_t*)0x7fff001fefd3 = t554;
    *(uint8_t*)0x7fff001fefd2 = t555;
    *(uint8_t*)0x7fff001fefd1 = t556;
    *(uint64_t*)0x7fff001fefd0 = v7130;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t557;
    *(uint8_t*)0x7fff001fefce = t558;
    *(uint8_t*)0x7fff001fefcd = t559;
    *(uint8_t*)0x7fff001fefcc = t560;
    *(uint8_t*)0x7fff001fefcb = t561;
    *(uint8_t*)0x7fff001fefca = t562;
    *(uint8_t*)0x7fff001fefc9 = t563;
    *(uint64_t*)0x7fff001fefc8 = v7044;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t564;
    *(uint8_t*)0x7fff001fefc6 = t565;
    *(uint8_t*)0x7fff001fefc5 = t566;
    *(uint8_t*)0x7fff001fefc4 = t567;
    *(uint8_t*)0x7fff001fefc3 = t568;
    *(uint8_t*)0x7fff001fefc2 = t569;
    *(uint8_t*)0x7fff001fefc1 = t570;
    *(uint64_t*)0x7fff001fefc0 = v7122;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t550;
    *(uint8_t*)0x7fff001fefbe = t551;
    *(uint8_t*)0x7fff001fefbd = t552;
    *(uint8_t*)0x7fff001fefbc = t553;
    *(uint8_t*)0x7fff001fefbb = t554;
    *(uint8_t*)0x7fff001fefba = t555;
    *(uint8_t*)0x7fff001fefb9 = t556;
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint128_t*)0x7fff001fefb0 = v7137;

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
    *(uint8_t*)0x7fff001fef87 = t571;
    *(uint8_t*)0x7fff001fef86 = t572;
    *(uint8_t*)0x7fff001fef85 = t573;
    *(uint8_t*)0x7fff001fef84 = t574;
    *(uint8_t*)0x7fff001fef83 = t575;
    *(uint8_t*)0x7fff001fef82 = t576;
    *(uint8_t*)0x7fff001fef81 = t577;
    *(uint64_t*)0x7fff001fef80 = v7094;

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
