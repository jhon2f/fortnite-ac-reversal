# Devirtualized pseudocode — chain bdll_180403814

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403814` |
| seed | `0xa482f980d6d9ebc7` |
| insns_emulated | `3738` |
| expected_insns | `1034` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc9514886d551b41d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1022 |
| raw mem_writes | 6462 |
| stmts after lifting | 2379 |
| constant-only writes before fold | 1172 |
| constant-only writes after fold  | 1172 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x8751f936ad737085
   rcx = 0x0
   rdx = 0x35ca311050a5238f
   r12 = 0x76de59d459baeba8
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc9514886d551b41f
```

## CSE common sub-expressions

```
    t1 = (v2916 - v2867)
    t2 = (v2926 - v2809)
    t3 = (v2936 + v2928)
    t4 = (v2809 + v2867)
    t5 = (v2977 ^ v2247)
    t6 = (v2918 - v3117)
    t7 = (v3132 + v3124)
    t8 = (v3117 + v2867)
    t9 = zext<?>(v3186)
   t10 = zext<?>(v3191)
   t11 = (v3199 >> 0x16)
   t12 = concat(0x0, ((v3217 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3225)
   t14 = (v3228 << 0x16)
   t15 = (v3192 | v3230)
   t16 = (v3244 >> 0x2c)
   t17 = concat(0x0, ((v3265 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3269)
   t19 = zext<?>(v3277)
   t20 = (v3278 << 0x2c)
   t21 = (v3237 & v3293)
   t22 = (v3295 | v3286)
   t23 = (v3309 - v3302)
   t24 = (v3386 >> 0x22)
   t25 = (0x8 + v3055)
   t26 = (v3395 & v3397)
   t27 = zext<?>(v3414)
   t28 = zext<?>(v3417)
   t29 = (v3418 << 0x22)
   t30 = (v3426 | v3399)
   t31 = zext<?>(v3440)
   t32 = zext<?>(v3451)
   t33 = concat(0x0, ((v3468 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3476)
   t35 = (v3485 << 0x16)
   t36 = (v3452 | v3487)
   t37 = concat(0x0, ((v3513 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3517)
   t39 = zext<?>(v3525)
   t40 = (v3526 << 0x2c)
   t41 = (v3494 & v3293)
   t42 = (v3541 - v3433)
   t43 = (v3548 + v3534)
   t44 = (v3570 - v3433)
   t45 = (v3566 + v3433)
   t46 = (v3572 - v3566)
   t47 = (v4233 + v3055)
   t48 = (v4240 - v4250)
   t49 = (v4266 + v4258)
   t50 = (v4597 + v4224)
   t51 = (v4601 + v4611)
   t52 = (v4619 - v4489)
   t53 = (v4637 + v4629)
   t54 = -(v4724)
   t55 = (v4726 & v4734)
   t56 = (v4743 - v4653)
   t57 = (v4745 & v4734)
   t58 = (v4653 >> 0x22)
   t59 = zext<?>(v4794)
   t60 = zext<?>(v4811)
   t61 = zext<?>(v4820)
   t62 = (v4821 << 0x22)
   t63 = (v4829 | v4753)
   t64 = (v4845 ^ v4843)
   t65 = (v4847 * v4843)
   t66 = (v4858 >> 0x3c)
   t67 = (v4867 >> 0x20)
   t68 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t69 = (v4876 ^ v4854)
   t70 = (v4892 ^ v4890)
   t71 = (v4894 * v4890)
   t72 = (v4905 >> 0x3c)
   t73 = (v4914 >> 0x20)
   t74 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t75 = (v4883 * v4843)
   t76 = (v4923 ^ v4901)
   t77 = (v4934 * v4890)
   t78 = (v4930 ^ v4941)
   t79 = (v4954 + v4717)
   t80 = (v4979 ^ v4977)
   t81 = (v4981 * v4977)
   t82 = (v4992 >> 0x3c)
   t83 = (v5001 >> 0x20)
   t84 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t85 = (v5010 ^ v4988)
   t86 = (v5017 * v4977)
   t87 = (v5028 + v4958)
   t88 = (v5024 ^ v4941)
   t89 = (v5045 ^ v5038)
   t90 = concat(0x0, ((v5059 == 1) ? 0x1 : 0x0))
   t91 = (v5076 ^ v5074)
   t92 = (v5078 * v5074)
   t93 = (v5089 >> 0x3c)
   t94 = (v5098 >> 0x20)
   t95 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t96 = zext<?>(v5114)
   t97 = (v5107 ^ v5085)
   t98 = (v5122 * v5074)
   t99 = (v5129 ^ v4941)
  t100 = (v5140 ^ v5133)
  t101 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
  t102 = (v4836 ^ v5169)
  t103 = (v5171 * v5169)
  t104 = (v5182 >> 0x3c)
  t105 = (v5191 >> 0x20)
  t106 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t107 = (v5200 ^ v5178)
  t108 = (v5207 * v5169)
  t109 = (v5214 ^ v4941)
  t110 = (v5225 ^ v5218)
  t111 = concat(0x0, ((v5232 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5249)
  t113 = zext<?>(v5257)
  t114 = (v5282 ^ v5278)
  t115 = (v5284 * v5278)
  t116 = (v5295 >> 0x3c)
  t117 = (v5304 >> 0x20)
  t118 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
  t119 = (v5322 ^ v5320)
  t120 = (v5326 * v5320)
  t121 = (v5337 >> 0x3c)
  t122 = (v5346 >> 0x20)
  t123 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
  t124 = (v5313 ^ v5291)
  t125 = (v5362 * v5278)
  t126 = (v5355 ^ v5333)
  t127 = (v5373 * v5320)
  t128 = (v5369 ^ v5380)
  t129 = (v5391 ^ v5384)
  t130 = (v5402 ^ v5400)
  t131 = (v5404 * v5400)
  t132 = (v5415 >> 0x3c)
  t133 = (v5424 >> 0x20)
  t134 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t135 = (v5433 ^ v5411)
  t136 = (v5440 * v5400)
  t137 = (v5447 ^ v5380)
  t138 = (v5458 ^ v5451)
  t139 = (v5030 * v5265)
  t140 = (v5460 | v5393)
  t141 = concat(0x0, ((v5483 == 1) ? 0x1 : 0x0))
  t142 = (v5500 ^ v5498)
  t143 = (v5502 * v5498)
  t144 = (v5513 >> 0x3c)
  t145 = (v5522 >> 0x20)
  t146 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t147 = (v5531 ^ v5509)
  t148 = (v5538 * v5498)
  t149 = (v5545 ^ v5380)
  t150 = (v5556 ^ v5549)
  t151 = concat(0x0, ((v5563 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5580)
  t153 = (v5603 ^ v5601)
  t154 = (v5605 * v5601)
  t155 = (v5616 >> 0x3c)
  t156 = (v5625 >> 0x20)
  t157 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t158 = (v5634 ^ v5612)
  t159 = (v5641 * v5601)
  t160 = (v5648 ^ v5380)
  t161 = (v5670 - v5467)
  t162 = (v5680 + v5672)
  t163 = (v5682 * v5588)
  t164 = (v5694 + v5467)
  t165 = (v5917 - v5738)
  t166 = (v6108 - v5738)
  t167 = (v6110 - v5927)
  t168 = (v6166 + v6118)
  t169 = (v6180 + v5738)
  t170 = (v6203 - v6195)
  t171 = (v6268 - v5738)
  t172 = (v6270 - v5927)
  t173 = (v6302 + v6294)
  t174 = (v6316 ^ v6312)
  t175 = (v6318 * v6312)
  t176 = (v6329 >> 0x3c)
  t177 = (v6338 >> 0x20)
  t178 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
  t179 = (v6356 ^ v6354)
  t180 = (v6358 * v6354)
  t181 = (v6369 >> 0x3c)
  t182 = (v6378 >> 0x20)
  t183 = (v6380 >> (zext<64>(extract<7:0>(v6371)) & 0x3f))
  t184 = (v6347 ^ v6325)
  t185 = (v6394 * v6312)
  t186 = (v6387 ^ v6365)
  t187 = (v6405 * v6354)
  t188 = (v6401 ^ v6412)
  t189 = (v6423 ^ v6416)
  t190 = (v6434 ^ v6432)
  t191 = (v6436 * v6432)
  t192 = (v6447 >> 0x3c)
  t193 = (v6456 >> 0x20)
  t194 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
  t195 = (v6465 ^ v6443)
  t196 = (v6472 * v6432)
  t197 = (v6479 ^ v6412)
  t198 = (v6490 ^ v6483)
  t199 = (v6501 ^ v6499)
  t200 = (v6503 * v6499)
  t201 = (v6514 >> 0x3c)
  t202 = (v6523 >> 0x20)
  t203 = (v6525 >> (zext<64>(extract<7:0>(v6516)) & 0x3f))
  t204 = (v6492 | v6425)
  t205 = (v6532 ^ v6510)
  t206 = (v6546 * v6499)
  t207 = (v6553 ^ v6412)
  t208 = (v6564 ^ v6557)
  t209 = (v6566 | v6539)
  t210 = concat(0x0, ((v6606 == 1) ? 0x1 : 0x0))
  t211 = (v6623 ^ v6621)
  t212 = (v6625 * v6621)
  t213 = (v6636 >> 0x3c)
  t214 = (v6645 >> 0x20)
  t215 = (v6647 >> (zext<64>(extract<7:0>(v6638)) & 0x3f))
  t216 = (v6654 ^ v6632)
  t217 = (v6661 * v6621)
  t218 = (v6668 ^ v6412)
  t219 = (v6690 - v6193)
  t220 = (v6692 - v5927)
  t221 = (v6732 + v6724)
  t222 = (v6193 + v6742)
  t223 = (v6744 + v6180)
  t224 = (v6768 + v6780)
  t225 = (v6856 * v6858)
  t226 = (v6858 - v6864)
  t227 = (v6860 - v6864)
  t228 = (v6925 * v6927)
  t229 = (v6927 - v6933)
  t230 = (v6929 - v6933)
  t231 = (v7049 | v5478)
  t232 = concat(0x0, ((v7056 == 0) ? 0x1 : 0x0))
  t233 = (v7071 | v5054)
  t234 = (v7085 | v5227)
  t235 = concat(0x0, ((v7099 == 0) ? 0x1 : 0x0))
  t236 = zext<?>(v7149)
  t237 = (v7170 + v4958)
  t238 = (v7188 + v5652)
  t239 = (v7186 * v7210)
  t240 = (v6742 - v7212)
  t241 = (v7190 + v7248)
  t242 = (v7256 * v7264)
  t243 = (v7248 - v7266)
  t244 = (v7208 + v7270)
  t245 = (v7303 * v7210)
  t246 = (v7309 + v7305)
  t247 = (v7311 * v7264)
  t248 = (v7305 - v7319)
  t249 = (v7333 + v7325)
  t250 = (v7325 - v7345)
  t251 = (v7368 + v7360)
  t252 = (v7412 * v7210)
  t253 = (v7485 + v7477)
  t254 = (v7526 * v6864)
  t255 = (v7570 + v7562)
  t256 = (v7611 | v7150)
  t257 = (v7618 * v3055)
  t258 = (v7650 - v3325)
  t259 = (v7660 + v7652)
  t260 = (v7788 + v7270)
  t261 = (v7818 + v7816)
  t262 = (v7270 + v6672)
  t263 = (v7864 + v7856)
  t264 = (v7266 + v7212)
  t265 = (v7906 + v7898)
  t266 = (v7952 + v3016)
  t267 = (v7972 + v7964)
  t268 = (v7986 + v7994)
  t269 = (v7319 + v7954)
  t270 = (v8008 + v7345)
  t271 = (v8056 + v8048)
  t272 = (v8058 + v6790)
  t273 = (v8278 * v8276)
  t274 = (v8284 >> 0x20)
  t275 = (v8293 >> 0x3c)
  t276 = (v8302 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t277 = (v8304 ^ v8280)
  t278 = (v8320 * v8276)
  t279 = (v8327 ^ v8272)
  t280 = (v8286 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t281 = (v8338 ^ v8280)
  t282 = (v8345 * v8276)
  t283 = (v8352 ^ v8272)
  t284 = (v8363 * v8356)
  t285 = (v8369 ^ v8272)
  t286 = (v8371 ^ v8365)
  t287 = (v8385 * v8356)
  t288 = (v8391 ^ v8387)
  t289 = (v8400 * v8331)
  t290 = (v8406 - v8402)
  t291 = (v8416 * v8331)
  t292 = (v8422 - v8418)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2247)
  t350 = extract<55:48>(v2247)
  t351 = extract<47:40>(v2247)
  t352 = extract<39:32>(v2247)
  t353 = extract<31:24>(v2247)
  t354 = extract<23:16>(v2247)
  t355 = extract<15:8>(v2247)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2985)
  t378 = extract<55:48>(v2985)
  t379 = extract<47:40>(v2985)
  t380 = extract<39:32>(v2985)
  t381 = extract<31:24>(v2985)
  t382 = extract<23:16>(v2985)
  t383 = extract<15:8>(v2985)
  t384 = extract<63:56>(v2998)
  t385 = extract<55:48>(v2998)
  t386 = extract<47:40>(v2998)
  t387 = extract<39:32>(v2998)
  t388 = extract<31:24>(v2998)
  t389 = extract<23:16>(v2998)
  t390 = extract<15:8>(v2998)
  t391 = extract<63:56>(v3029)
  t392 = extract<55:48>(v3029)
  t393 = extract<47:40>(v3029)
  t394 = extract<39:32>(v3029)
  t395 = extract<31:24>(v3029)
  t396 = extract<23:16>(v3029)
  t397 = extract<15:8>(v3029)
  t398 = extract<63:56>(v3042)
  t399 = extract<55:48>(v3042)
  t400 = extract<47:40>(v3042)
  t401 = extract<39:32>(v3042)
  t402 = extract<31:24>(v3042)
  t403 = extract<23:16>(v3042)
  t404 = extract<15:8>(v3042)
  t405 = extract<63:56>(v2867)
  t406 = extract<55:48>(v2867)
  t407 = extract<47:40>(v2867)
  t408 = extract<39:32>(v2867)
  t409 = extract<31:24>(v2867)
  t410 = extract<23:16>(v2867)
  t411 = extract<15:8>(v2867)
  t412 = extract<31:0>((0x50 + v3057))
  t413 = (v3186 & 0x3fffff)
  t414 = (v3191 - 0x50)
  t415 = extract<31:0>((v3223 + v3201))
  t416 = (v3225 & 0x3fffff)
  t417 = (extract<31:0>(v3267) & extract<31:0>(v3223))
  t418 = (v3269 + extract<31:0>(v3246))
  t419 = extract<63:56>(v3055)
  t420 = extract<55:48>(v3055)
  t421 = extract<47:40>(v3055)
  t422 = extract<39:32>(v3055)
  t423 = extract<31:24>(v3055)
  t424 = extract<23:16>(v3055)
  t425 = extract<15:8>(v3055)
  t426 = (v3399 - 0x8)
  t427 = extract<31:0>(v3388)
  t428 = (v3414 + zext<?>(v3408))
  t429 = (extract<31:0>(v3057) + 0x58)
  t430 = (v3440 & 0x3fffff)
  t431 = (v3451 - 0x58)
  t432 = (extract<31:0>(v3201) + extract<31:0>(v3474))
  t433 = (v3476 & 0x3fffff)
  t434 = (extract<31:0>(v3515) & extract<31:0>(v3474))
  t435 = (v3517 + extract<31:0>(v3246))
  t436 = extract<63:56>(v4653)
  t437 = extract<55:48>(v4653)
  t438 = extract<47:40>(v4653)
  t439 = extract<39:32>(v4653)
  t440 = extract<31:24>(v4653)
  t441 = extract<23:16>(v4653)
  t442 = extract<15:8>(v4653)
  t443 = (v4753 - v4736)
  t444 = (extract<31:0>(v3388) + zext<?>(v4788))
  t445 = (v4736 - 0x1)
  t446 = ((v4794 + 0xffffffff) + zext<?>(v4805))
  t447 = (v4811 - extract<31:0>(v4779))
  t448 = extract<63:56>(v4958)
  t449 = extract<55:48>(v4958)
  t450 = extract<47:40>(v4958)
  t451 = extract<39:32>(v4958)
  t452 = extract<31:24>(v4958)
  t453 = extract<23:16>(v4958)
  t454 = extract<15:8>(v4958)
  t455 = extract<63:56>(v5054)
  t456 = extract<55:48>(v5054)
  t457 = extract<47:40>(v5054)
  t458 = extract<39:32>(v5054)
  t459 = extract<31:24>(v5054)
  t460 = extract<23:16>(v5054)
  t461 = extract<15:8>(v5054)
  t462 = (extract<31:0>(v5072) & 0x1)
  t463 = extract<63:56>(v5149)
  t464 = extract<55:48>(v5149)
  t465 = extract<47:40>(v5149)
  t466 = extract<39:32>(v5149)
  t467 = extract<31:24>(v5149)
  t468 = extract<23:16>(v5149)
  t469 = extract<15:8>(v5149)
  t470 = extract<63:56>(v5227)
  t471 = extract<55:48>(v5227)
  t472 = extract<47:40>(v5227)
  t473 = extract<39:32>(v5227)
  t474 = extract<31:24>(v5227)
  t475 = extract<23:16>(v5227)
  t476 = extract<15:8>(v5227)
  t477 = (extract<31:0>(v5247) & extract<31:0>(v5167))
  t478 = (v5249 & v5114)
  t479 = extract<63:56>(v5258)
  t480 = extract<55:48>(v5258)
  t481 = extract<47:40>(v5258)
  t482 = extract<39:32>(v5258)
  t483 = extract<31:24>(v5257)
  t484 = extract<23:16>(v5257)
  t485 = extract<15:8>(v5257)
  t486 = extract<63:56>(v5478)
  t487 = extract<55:48>(v5478)
  t488 = extract<47:40>(v5478)
  t489 = extract<39:32>(v5478)
  t490 = extract<31:24>(v5478)
  t491 = extract<23:16>(v5478)
  t492 = extract<15:8>(v5478)
  t493 = extract<63:56>(v5558)
  t494 = extract<55:48>(v5558)
  t495 = extract<47:40>(v5558)
  t496 = extract<39:32>(v5558)
  t497 = extract<31:24>(v5558)
  t498 = extract<23:16>(v5558)
  t499 = extract<15:8>(v5558)
  t500 = (extract<31:0>(v5578) & extract<31:0>(v5496))
  t501 = extract<63:56>(v5581)
  t502 = extract<55:48>(v5581)
  t503 = extract<47:40>(v5581)
  t504 = extract<39:32>(v5581)
  t505 = extract<31:24>(v5580)
  t506 = extract<23:16>(v5580)
  t507 = extract<15:8>(v5580)
  t508 = extract<63:56>(v5652)
  t509 = extract<55:48>(v5652)
  t510 = extract<47:40>(v5652)
  t511 = extract<39:32>(v5652)
  t512 = extract<31:24>(v5652)
  t513 = extract<23:16>(v5652)
  t514 = extract<15:8>(v5652)
  t515 = extract<63:56>(v6180)
  t516 = extract<55:48>(v6180)
  t517 = extract<47:40>(v6180)
  t518 = extract<39:32>(v6180)
  t519 = extract<31:24>(v6180)
  t520 = extract<23:16>(v6180)
  t521 = extract<15:8>(v6180)
  t522 = extract<63:56>(v6672)
  t523 = extract<55:48>(v6672)
  t524 = extract<47:40>(v6672)
  t525 = extract<39:32>(v6672)
  t526 = extract<31:24>(v6672)
  t527 = extract<23:16>(v6672)
  t528 = extract<15:8>(v6672)
  t529 = extract<63:56>(v6790)
  t530 = extract<55:48>(v6790)
  t531 = extract<47:40>(v6790)
  t532 = extract<39:32>(v6790)
  t533 = extract<31:24>(v6790)
  t534 = extract<23:16>(v6790)
  t535 = extract<15:8>(v6790)
  t536 = extract<63:56>(v6798)
  t537 = extract<55:48>(v6798)
  t538 = extract<47:40>(v6798)
  t539 = extract<39:32>(v6798)
  t540 = extract<31:24>(v6798)
  t541 = extract<23:16>(v6798)
  t542 = extract<15:8>(v6798)
  t543 = extract<63:56>(v6917)
  t544 = extract<55:48>(v6917)
  t545 = extract<47:40>(v6917)
  t546 = extract<39:32>(v6917)
  t547 = extract<31:24>(v6917)
  t548 = extract<23:16>(v6917)
  t549 = extract<15:8>(v6917)
  t550 = extract<63:56>(v6975)
  t551 = extract<55:48>(v6975)
  t552 = extract<47:40>(v6975)
  t553 = extract<39:32>(v6975)
  t554 = extract<31:24>(v6975)
  t555 = extract<23:16>(v6975)
  t556 = extract<15:8>(v6975)
  t557 = (extract<31:0>(v7060) & extract<31:0>(v7147))
  t558 = extract<63:56>(v7150)
  t559 = extract<55:48>(v7150)
  t560 = extract<47:40>(v7150)
  t561 = extract<39:32>(v7150)
  t562 = extract<31:24>(v7149)
  t563 = extract<23:16>(v7149)
  t564 = extract<15:8>(v7149)
  t565 = extract<63:56>(v7212)
  t566 = extract<55:48>(v7212)
  t567 = extract<47:40>(v7212)
  t568 = extract<39:32>(v7212)
  t569 = extract<31:24>(v7212)
  t570 = extract<23:16>(v7212)
  t571 = extract<15:8>(v7212)
  t572 = extract<63:56>(v7345)
  t573 = extract<55:48>(v7345)
  t574 = extract<47:40>(v7345)
  t575 = extract<39:32>(v7345)
  t576 = extract<31:24>(v7345)
  t577 = extract<23:16>(v7345)
  t578 = extract<15:8>(v7345)
  t579 = extract<63:56>(v7420)
  t580 = extract<55:48>(v7420)
  t581 = extract<47:40>(v7420)
  t582 = extract<39:32>(v7420)
  t583 = extract<31:24>(v7420)
  t584 = extract<23:16>(v7420)
  t585 = extract<15:8>(v7420)
  t586 = extract<63:56>(v7629)
  t587 = extract<55:48>(v7629)
  t588 = extract<47:40>(v7629)
  t589 = extract<39:32>(v7629)
  t590 = extract<31:24>(v7629)
  t591 = extract<23:16>(v7629)
  t592 = extract<15:8>(v7629)
  t593 = extract<63:56>(v7920)
  t594 = extract<55:48>(v7920)
  t595 = extract<47:40>(v7920)
  t596 = extract<39:32>(v7920)
  t597 = extract<31:24>(v7920)
  t598 = extract<23:16>(v7920)
  t599 = extract<15:8>(v7920)
  t600 = extract<63:56>(v8124)
  t601 = extract<55:48>(v8124)
  t602 = extract<47:40>(v8124)
  t603 = extract<39:32>(v8124)
  t604 = extract<31:24>(v8124)
  t605 = extract<23:16>(v8124)
  t606 = extract<15:8>(v8124)
  t607 = extract<63:56>(v8128)
  t608 = extract<55:48>(v8128)
  t609 = extract<47:40>(v8128)
  t610 = extract<39:32>(v8128)
  t611 = extract<31:24>(v8128)
  t612 = extract<23:16>(v8128)
  t613 = extract<15:8>(v8128)
  t614 = extract<63:56>(v8148)
  t615 = extract<55:48>(v8148)
  t616 = extract<47:40>(v8148)
  t617 = extract<39:32>(v8148)
  t618 = extract<31:24>(v8148)
  t619 = extract<23:16>(v8148)
  t620 = extract<15:8>(v8148)
  t621 = extract<63:56>(v8136)
  t622 = extract<55:48>(v8136)
  t623 = extract<47:40>(v8136)
  t624 = extract<39:32>(v8136)
  t625 = extract<31:24>(v8136)
  t626 = extract<23:16>(v8136)
  t627 = extract<15:8>(v8136)
  t628 = extract<7:0>(v8331)
  t629 = (0x2 * extract<7:0>(v8331))
  t630 = (0x3 * extract<7:0>(v8331))
  t631 = (0x4 * extract<7:0>(v8331))
  t632 = (0x5 * extract<7:0>(v8331))
  t633 = (0x6 * extract<7:0>(v8331))
  t634 = (0x7 * extract<7:0>(v8331))
  t635 = (0x8 * extract<7:0>(v8331))
  t636 = (0x9 * extract<7:0>(v8331))
  t637 = (0xa * extract<7:0>(v8331))
  t638 = (0xb * extract<7:0>(v8331))
  t639 = (0xc * extract<7:0>(v8331))
  t640 = (0xd * extract<7:0>(v8331))
  t641 = (0xe * extract<7:0>(v8331))
  t642 = (0xf * extract<7:0>(v8331))
  t643 = (0x10 * extract<7:0>(v8331))
  t644 = (0x11 * extract<7:0>(v8331))
  t645 = (0x12 * extract<7:0>(v8331))
  t646 = (0x13 * extract<7:0>(v8331))
  t647 = (0x14 * extract<7:0>(v8331))
  t648 = (0x15 * extract<7:0>(v8331))
  t649 = (0x16 * extract<7:0>(v8331))
  t650 = (0x17 * extract<7:0>(v8331))
  t651 = (0x18 * extract<7:0>(v8331))
  t652 = (0x19 * extract<7:0>(v8331))
  t653 = (0x1a * extract<7:0>(v8331))
  t654 = (0x1b * extract<7:0>(v8331))
  t655 = (0x1c * extract<7:0>(v8331))
  t656 = (0x1d * extract<7:0>(v8331))
  t657 = (0x1e * extract<7:0>(v8331))
  t658 = (0x1f * extract<7:0>(v8331))
  t659 = (0x20 * extract<7:0>(v8331))
  t660 = (0x21 * extract<7:0>(v8331))
  t661 = (0x22 * extract<7:0>(v8331))
  t662 = (0x23 * extract<7:0>(v8331))
  t663 = (0x24 * extract<7:0>(v8331))
  t664 = (0x25 * extract<7:0>(v8331))
  t665 = (0x26 * extract<7:0>(v8331))
  t666 = (0x27 * extract<7:0>(v8331))
  t667 = (0x28 * extract<7:0>(v8331))
  t668 = (0x29 * extract<7:0>(v8331))
  t669 = (0x2a * extract<7:0>(v8331))
  t670 = (0x2b * extract<7:0>(v8331))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808ccc3c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18117a1f3: mov rbp, rsp
    rbp = v2770;

    // 0x18117a1fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18117a208: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18117a22f: mov rdi, rdx
    rdi = v2833;

    // 0x18117a248: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18117a269: or rdx, rdi
    rdx = v2835;

    // 0x18117a26c: mov r15, rdi
    r15 = v2835;

    // 0x18117a27a: mov r8, rcx
    r8 = v2914;

    // 0x18117a27d: sub r8, r9
    r8 = t1;

    // 0x18117a280: mov rax, r8
    rax = v2918;

    // 0x18117a283: sub rax, rsi
    rax = t2;

    // 0x18117a290: add rdi, rax
    rdi = t3;

    // 0x18117a297: add rsi, r9
    rsi = t4;

    // 0x18117a29a: add rsi, rdi
    rsi = v2950;

    // 0x18117a2b7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18117a2c0: xor rdi, qword ptr [r12 + 0xf0]
    rdi = t5;

    // 0x18117a2cf: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18117a2db: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18117a2e4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18117a2f0: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x18117a2f8: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18117a300: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18117a30c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18117a326: mov rax, rdx
    rax = v2894;

    // 0x18117a33e: sub r8, rax
    r8 = t6;

    // 0x18117a34b: add rsi, r8
    rsi = t7;

    // 0x18117a359: add rax, r9
    rax = t8;

    // 0x18117a35c: add rax, rsi
    rax = v3157;

    // 0x18117a36d: lea esi, [rdi + 0x50]
    rsi = t9;

    // 0x18117a375: and esi, eax
    rsi = t10;

    // 0x18117a377: mov r8, rdi
    r8 = v3057;

    // 0x18117a37a: shr r8, 0x16
    r8 = t11;

    // 0x18117a383: setb al
    rax = t12;

    // 0x18117a386: lea r11d, [rax + r8]
    r11 = t13;

    // 0x18117a38a: mov r10, r11
    r10 = v3226;

    // 0x18117a38d: shl r10, 0x16
    r10 = t14;

    // 0x18117a391: or rsi, r10
    rsi = t15;

    // 0x18117a394: mov r10, rdi
    r10 = v3057;

    // 0x18117a397: shr r10, 0x2c
    r10 = t16;

    // 0x18117a3a4: sete bl
    rbx = t17;

    // 0x18117a3a7: and ebx, eax
    rbx = t18;

    // 0x18117a3a9: add ebx, r10d
    rbx = t19;

    // 0x18117a3ac: shl rbx, 0x2c
    rbx = t20;

    // 0x18117a3ba: and rsi, r9
    rsi = t21;

    // 0x18117a3bd: or rsi, rbx
    rsi = t22;

    // 0x18117a3c0: mov rax, rcx
    rax = v2914;

    // 0x18117a3c3: sub rax, rsi
    rax = t23;

    // 0x18117a3fa: mov r11, r14
    r11 = v3055;

    // 0x18117a3fd: shr r11, 0x22
    r11 = t24;

    // 0x18117a401: lea rax, [r14 + 8]
    rax = t25;

    // 0x18117a40f: and rax, rdx
    rax = t26;

    // 0x18117a416: mov ebx, r11d
    rbx = t27;

    // 0x18117a419: adc ebx, 0
    rbx = t28;

    // 0x18117a41c: shl rbx, 0x22
    rbx = t29;

    // 0x18117a420: or rbx, rax
    rbx = t30;

    // 0x18117a423: add edi, 0x58
    rdi = t31;

    // 0x18117a42b: and edi, eax
    rdi = t32;

    // 0x18117a432: setb al
    rax = t33;

    // 0x18117a435: add r8d, eax
    r8 = t34;

    // 0x18117a438: mov r14, r8
    r14 = v3477;

    // 0x18117a43b: shl r14, 0x16
    r14 = t35;

    // 0x18117a43f: or rdi, r14
    rdi = t36;

    // 0x18117a44c: sete r14b
    r14 = t37;

    // 0x18117a450: and r14d, eax
    r14 = t38;

    // 0x18117a453: add r14d, r10d
    r14 = t39;

    // 0x18117a456: shl r14, 0x2c
    r14 = t40;

    // 0x18117a45a: and rdi, r9
    rdi = t41;

    // 0x18117a45d: sub rdi, rbx
    rdi = t42;

    // 0x18117a460: add rdi, r14
    rdi = t43;

    // 0x18117a463: mov r9, qword ptr [rbp - 0x10]
    r9 = v2854;

    // 0x18117a467: imul rdi, r9
    rdi = v3556;

    // 0x18117a46b: mov rax, rcx
    rax = v2914;

    // 0x18117a46e: sub rax, rbx
    rax = t44;

    // 0x18117a471: lea r8, [rdi + rbx]
    r8 = t45;

    // 0x18117a475: sub rax, rdi
    rax = t46;

    // 0x18117a480: mov rax, rsi
    rax = v3594;

    // 0x18117a48d: mov rdi, rsi
    rdi = v3594;

    // 0x18117a4a2: or r10, r8
    r10 = v3607;

    // 0x18117a4a8: imul rcx, r9
    rcx = v3655;

    // 0x18117a4d6: mov r15, rcx
    r15 = v3692;

    // 0x18117a4d9: mov rdx, rcx
    rdx = v3692;

    // 0x18117a4dc: xor r15, rax
    r15 = v3711;

    // 0x18117a4e3: mov rcx, r15
    rcx = v3724;

    // 0x18117a4ea: mov r10, r15
    r10 = v3724;

    // 0x18117a4f4: add rbx, rdi
    rbx = v3703;

    // 0x18117a508: mov rdi, rdx
    rdi = v3715;

    // 0x18117a50b: xor rdi, rax
    rdi = v3772;

    // 0x18117a512: mov rcx, rdi
    rcx = v3783;

    // 0x18117a519: mov r15, rdi
    r15 = v3783;

    // 0x18117a544: mov r15, rdx
    r15 = v3715;

    // 0x18117a54b: xor r15, rdi
    r15 = v3839;

    // 0x18117a552: mov rcx, r15
    rcx = v3861;

    // 0x18117a560: mov r12, r15
    r12 = v3861;

    // 0x18117a584: or rcx, rax
    rcx = v3832;

    // 0x18117a599: mov rdi, rdx
    rdi = v3715;

    // 0x18117a59c: xor rdi, rax
    rdi = v3955;

    // 0x18117a5a3: mov rcx, rdi
    rcx = v3966;

    // 0x18117a5aa: mov r12, rdi
    r12 = v3966;

    // 0x18117a5de: imul rbx, rax
    rbx = v3753;

    // 0x18117a5f1: mov rax, rsi
    rax = v3594;

    // 0x18117a60a: mov r9, rax
    r9 = v4115;

    // 0x18117a611: or r14, r9
    r14 = v4071;

    // 0x18117a614: mov r9, rsi
    r9 = v3594;

    // 0x18117a641: add r14, r15
    r14 = v4195;

    // 0x18117a662: add rax, qword ptr [rbp - 0x40]
    rax = t47;

    // 0x18117a666: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3059;

    // 0x18117a66d: sub rax, rcx
    rax = t48;

    // 0x18117a67a: add r12, rax
    r12 = t49;

    // 0x18117a68c: mov rsi, r8
    rsi = v4276;

    // 0x18117a68f: xor rsi, r13
    rsi = v4278;

    // 0x18117a696: mov rcx, rsi
    rcx = v4289;

    // 0x18117a69d: mov r15, rsi
    r15 = v4289;

    // 0x18117a6b1: mov rdx, r8
    rdx = v4276;

    // 0x18117a6b4: xor rdx, rdi
    rdx = v4318;

    // 0x18117a6bb: mov rcx, rdx
    rcx = v4329;

    // 0x18117a6c2: mov rax, rdx
    rax = v4329;

    // 0x18117a6dd: mov rdi, rax
    rdi = v4376;

    // 0x18117a6f7: mov rsi, r8
    rsi = v4276;

    // 0x18117a6fe: xor rsi, rdx
    rsi = v4398;

    // 0x18117a705: mov rcx, rsi
    rcx = v4420;

    // 0x18117a70c: mov r15, rsi
    r15 = v4420;

    // 0x18117a731: mov r13, qword ptr [rbp - 0x10]
    r13 = v2854;

    // 0x18117a735: imul r14, r13
    r14 = v4203;

    // 0x18117a73c: or rcx, rax
    rcx = v4391;

    // 0x18117a74d: xor r8, rax
    r8 = v4509;

    // 0x18117a754: mov rcx, r8
    rcx = v4518;

    // 0x18117a75b: mov rsi, r8
    rsi = v4518;

    // 0x18117a78e: imul r12, rax
    r12 = v4268;

    // 0x18117a792: add r12, r9
    r12 = t50;

    // 0x18117a795: mov rax, qword ptr [rbp - 0x18]
    rax = v3059;

    // 0x18117a79c: add r12, rax
    r12 = t51;

    // 0x18117a7a3: sub r12, r14
    r12 = t52;

    // 0x18117a7b0: add rcx, r12
    rcx = t53;

    // 0x18117a7b3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2835;

    // 0x18117a7bb: mov rsi, qword ptr [rcx + rax]
    rsi = v2867;

    // 0x18117a7d0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3715;

    // 0x18117a7d4: xor rdx, rax
    rdx = v4666;

    // 0x18117a7db: mov rcx, rdx
    rcx = v4677;

    // 0x18117a7e2: mov r9, rdx
    r9 = v4677;

    // 0x18117a7f6: mov rcx, rsi
    rcx = v4653;

    // 0x18117a7f9: neg rcx
    rcx = t54;

    // 0x18117a806: and rcx, rax
    rcx = t55;

    // 0x18117a809: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3055;

    // 0x18117a80d: sub rdx, rsi
    rdx = t56;

    // 0x18117a810: and rdx, rax
    rdx = t57;

    // 0x18117a813: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x18117a822: shr rsi, 0x22
    rsi = t58;

    // 0x18117a829: adc r11d, 0
    r11 = t59;

    // 0x18117a831: adc r11d, -1
    r11 = t60;

    // 0x18117a835: sub r11d, esi
    r11 = t61;

    // 0x18117a838: shl r11, 0x22
    r11 = t62;

    // 0x18117a83c: or r11, rdx
    r11 = t63;

    // 0x18117a849: mov rdx, r11
    rdx = v4836;

    // 0x18117a84c: xor rdx, r8
    rdx = t64;

    // 0x18117a84f: imul rdx, r8
    rdx = t65;

    // 0x18117a853: mov rcx, rdx
    rcx = v4854;

    // 0x18117a856: shr rcx, 0x3c
    rcx = t66;

    // 0x18117a85a: mov r14, rdx
    r14 = v4854;

    // 0x18117a85d: shr r14, 0x20
    r14 = t67;

    // 0x18117a861: shr r14, cl
    r14 = t68;

    // 0x18117a864: xor r14, rdx
    r14 = t69;

    // 0x18117a871: mov r10, r11
    r10 = v4836;

    // 0x18117a874: xor r10, rdx
    r10 = t70;

    // 0x18117a877: imul r10, rdx
    r10 = t71;

    // 0x18117a87b: mov rcx, r10
    rcx = v4901;

    // 0x18117a87e: shr rcx, 0x3c
    rcx = t72;

    // 0x18117a882: mov rsi, r10
    rsi = v4901;

    // 0x18117a885: shr rsi, 0x20
    rsi = t73;

    // 0x18117a889: shr rsi, cl
    rsi = t74;

    // 0x18117a88c: imul r14, r8
    r14 = t75;

    // 0x18117a890: xor rsi, r10
    rsi = t76;

    // 0x18117a893: imul rsi, rdx
    rsi = t77;

    // 0x18117a897: xor r14, rsi
    r14 = t78;

    // 0x18117a89f: add r14, r9
    r14 = t79;

    // 0x18117a8b0: mov rdx, r11
    rdx = v4836;

    // 0x18117a8b3: xor rdx, rax
    rdx = t80;

    // 0x18117a8b6: imul rdx, rax
    rdx = t81;

    // 0x18117a8ba: mov rcx, rdx
    rcx = v4988;

    // 0x18117a8bd: shr rcx, 0x3c
    rcx = t82;

    // 0x18117a8c1: mov r9, rdx
    r9 = v4988;

    // 0x18117a8c4: shr r9, 0x20
    r9 = t83;

    // 0x18117a8c8: shr r9, cl
    r9 = t84;

    // 0x18117a8cb: xor r9, rdx
    r9 = t85;

    // 0x18117a8ce: imul r9, rax
    r9 = t86;

    // 0x18117a8dc: add r8, r14
    r8 = t87;

    // 0x18117a8df: xor r9, rsi
    r9 = t88;

    // 0x18117a8ee: xor rcx, r9
    rcx = t89;

    // 0x18117a8f8: sete al
    rax = t90;

    // 0x18117a905: mov r9, r11
    r9 = v4836;

    // 0x18117a908: xor r9, rdx
    r9 = t91;

    // 0x18117a90b: imul r9, rdx
    r9 = t92;

    // 0x18117a90f: mov rcx, r9
    rcx = v5085;

    // 0x18117a912: shr rcx, 0x3c
    rcx = t93;

    // 0x18117a916: mov r10, r9
    r10 = v5085;

    // 0x18117a919: shr r10, 0x20
    r10 = t94;

    // 0x18117a91d: shr r10, cl
    r10 = t95;

    // 0x18117a920: and eax, dword ptr [rbp - 0x50]
    rax = t96;

    // 0x18117a923: xor r10, r9
    r10 = t97;

    // 0x18117a926: imul r10, rdx
    r10 = t98;

    // 0x18117a92a: xor r10, rsi
    r10 = t99;

    // 0x18117a939: xor rcx, r10
    rcx = t100;

    // 0x18117a943: sete dil
    rdi = t101;

    // 0x18117a951: xor r11, rdx
    r11 = t102;

    // 0x18117a954: imul r11, rdx
    r11 = t103;

    // 0x18117a958: mov rcx, r11
    rcx = v5178;

    // 0x18117a95b: shr rcx, 0x3c
    rcx = t104;

    // 0x18117a95f: mov r9, r11
    r9 = v5178;

    // 0x18117a962: shr r9, 0x20
    r9 = t105;

    // 0x18117a966: shr r9, cl
    r9 = t106;

    // 0x18117a969: xor r9, r11
    r9 = t107;

    // 0x18117a96c: imul r9, rdx
    r9 = t108;

    // 0x18117a970: xor r9, rsi
    r9 = t109;

    // 0x18117a97d: xor rcx, r9
    rcx = t110;

    // 0x18117a98c: sete cl
    rcx = t111;

    // 0x18117a98f: and ecx, edi
    rcx = t112;

    // 0x18117a991: and ecx, eax
    rcx = t113;

    // 0x18117a993: mov r11, rcx
    r11 = v5258;

    // 0x18117a9a4: mov rax, qword ptr [rbp - 0x38]
    rax = v3042;

    // 0x18117a9a8: mov rdi, rax
    rdi = v5280;

    // 0x18117a9ab: xor rdi, rsi
    rdi = t114;

    // 0x18117a9ae: imul rdi, rsi
    rdi = t115;

    // 0x18117a9b2: mov rcx, rdi
    rcx = v5291;

    // 0x18117a9b5: shr rcx, 0x3c
    rcx = t116;

    // 0x18117a9b9: mov rdx, rdi
    rdx = v5291;

    // 0x18117a9bc: shr rdx, 0x20
    rdx = t117;

    // 0x18117a9c0: shr rdx, cl
    rdx = t118;

    // 0x18117a9cd: mov r10, rax
    r10 = v5280;

    // 0x18117a9d0: mov r14, rax
    r14 = v5280;

    // 0x18117a9d3: xor r10, r9
    r10 = t119;

    // 0x18117a9d6: imul r10, r9
    r10 = t120;

    // 0x18117a9da: mov rcx, r10
    rcx = v5333;

    // 0x18117a9dd: shr rcx, 0x3c
    rcx = t121;

    // 0x18117a9e1: mov rax, r10
    rax = v5333;

    // 0x18117a9e4: shr rax, 0x20
    rax = t122;

    // 0x18117a9e8: shr rax, cl
    rax = t123;

    // 0x18117a9eb: xor rdx, rdi
    rdx = t124;

    // 0x18117a9ee: imul rdx, rsi
    rdx = t125;

    // 0x18117a9f2: xor rax, r10
    rax = t126;

    // 0x18117a9f5: imul rax, r9
    rax = t127;

    // 0x18117a9f9: xor rdx, rax
    rdx = t128;

    // 0x18117aa06: xor rsi, rdx
    rsi = t129;

    // 0x18117aa13: mov rdi, r14
    rdi = v5324;

    // 0x18117aa16: xor rdi, rdx
    rdi = t130;

    // 0x18117aa19: imul rdi, rdx
    rdi = t131;

    // 0x18117aa1d: mov rcx, rdi
    rcx = v5411;

    // 0x18117aa20: shr rcx, 0x3c
    rcx = t132;

    // 0x18117aa24: mov r9, rdi
    r9 = v5411;

    // 0x18117aa27: shr r9, 0x20
    r9 = t133;

    // 0x18117aa2b: shr r9, cl
    r9 = t134;

    // 0x18117aa2e: xor r9, rdi
    r9 = t135;

    // 0x18117aa31: imul r9, rdx
    r9 = t136;

    // 0x18117aa35: xor r9, rax
    r9 = t137;

    // 0x18117aa42: xor rcx, r9
    rcx = t138;

    // 0x18117aa45: imul r8, r11
    r8 = t139;

    // 0x18117aa4b: or rcx, rsi
    rcx = t140;

    // 0x18117aa55: sete dl
    rdx = t141;

    // 0x18117aa62: mov rdi, r14
    rdi = v5324;

    // 0x18117aa65: xor rdi, rsi
    rdi = t142;

    // 0x18117aa68: imul rdi, rsi
    rdi = t143;

    // 0x18117aa6c: mov rcx, rdi
    rcx = v5509;

    // 0x18117aa6f: shr rcx, 0x3c
    rcx = t144;

    // 0x18117aa73: mov r9, rdi
    r9 = v5509;

    // 0x18117aa76: shr r9, 0x20
    r9 = t145;

    // 0x18117aa7a: shr r9, cl
    r9 = t146;

    // 0x18117aa7d: xor r9, rdi
    r9 = t147;

    // 0x18117aa80: imul r9, rsi
    r9 = t148;

    // 0x18117aa84: xor r9, rax
    r9 = t149;

    // 0x18117aa91: xor rcx, r9
    rcx = t150;

    // 0x18117aaa0: sete cl
    rcx = t151;

    // 0x18117aaa3: and ecx, edx
    rcx = t152;

    // 0x18117aaa5: mov rdi, rcx
    rdi = v5581;

    // 0x18117aab9: mov rsi, r14
    rsi = v5324;

    // 0x18117aabc: xor rsi, rdx
    rsi = t153;

    // 0x18117aabf: imul rsi, rdx
    rsi = t154;

    // 0x18117aac3: mov rcx, rsi
    rcx = v5612;

    // 0x18117aac6: shr rcx, 0x3c
    rcx = t155;

    // 0x18117aaca: mov r9, rsi
    r9 = v5612;

    // 0x18117aacd: shr r9, 0x20
    r9 = t156;

    // 0x18117aad1: shr r9, cl
    r9 = t157;

    // 0x18117aad4: xor r9, rsi
    r9 = t158;

    // 0x18117aad7: imul r9, rdx
    r9 = t159;

    // 0x18117aadb: xor r9, rax
    r9 = t160;

    // 0x18117aae5: mov rax, r9
    rax = v5652;

    // 0x18117aae8: sub rax, r8
    rax = t161;

    // 0x18117aaf5: add rcx, rax
    rcx = t162;

    // 0x18117aaf8: imul rcx, rdi
    rcx = t163;

    // 0x18117aafc: mov r12, rcx
    r12 = v5690;

    // 0x18117ab09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3072;

    // 0x18117ab0d: mov rsi, rdi
    rsi = v5698;

    // 0x18117ab10: xor rsi, rdx
    rsi = v5696;

    // 0x18117ab17: mov rcx, rsi
    rcx = v5709;

    // 0x18117ab1e: mov rax, rsi
    rax = v5709;

    // 0x18117ab28: add r12, r8
    r12 = t164;

    // 0x18117ab3c: mov rsi, rdi
    rsi = v5698;

    // 0x18117ab3f: xor rsi, rdx
    rsi = v5757;

    // 0x18117ab46: mov rcx, rsi
    rcx = v5768;

    // 0x18117ab4d: mov r8, rsi
    r8 = v5768;

    // 0x18117ab78: mov r8, rdi
    r8 = v5698;

    // 0x18117ab7b: mov r10, rdi
    r10 = v5698;

    // 0x18117ab7e: xor r8, rsi
    r8 = v5824;

    // 0x18117ab85: mov rcx, r8
    rcx = v5837;

    // 0x18117ab8c: mov r9, r8
    r9 = v5837;

    // 0x18117abad: mov r11, r15
    r11 = v4760;

    // 0x18117abb3: mov rsi, r13
    rsi = v4487;

    // 0x18117abca: sub rdi, r12
    rdi = t165;

    // 0x18117abcd: imul rdi, r8
    rdi = v5919;

    // 0x18117abe1: mov r9, r10
    r9 = v5828;

    // 0x18117abe4: mov r14, r10
    r14 = v5828;

    // 0x18117abe7: xor r9, r8
    r9 = v5940;

    // 0x18117abee: mov rcx, r9
    rcx = v5953;

    // 0x18117abf5: mov r10, r9
    r10 = v5953;

    // 0x18117ac1e: mov r10, rdx
    r10 = v6024;

    // 0x18117ac2b: mov r8, r14
    r8 = v5944;

    // 0x18117ac2e: xor r8, rdx
    r8 = v6028;

    // 0x18117ac35: mov rcx, r8
    rcx = v6039;

    // 0x18117ac3c: mov r9, r8
    r9 = v6039;

    // 0x18117ac4d: mov r15, r10
    r15 = v6070;

    // 0x18117ac61: mov rdx, r9
    rdx = v6101;

    // 0x18117ac64: sub rdx, r12
    rdx = t166;

    // 0x18117ac67: sub rdx, rdi
    rdx = t167;

    // 0x18117ac74: mov rax, qword ptr [rbp - 8]
    rax = v4276;

    // 0x18117ac78: xor rax, r10
    rax = v6126;

    // 0x18117ac7f: mov rcx, rax
    rcx = v6137;

    // 0x18117ac86: mov r14, rax
    r14 = v6137;

    // 0x18117ac9a: add rsi, rdx
    rsi = t168;

    // 0x18117aca1: lea rcx, [rdi + rsi]
    rcx = v5927;

    // 0x18117aca9: mov r8, r12
    r8 = v5738;

    // 0x18117acac: add rcx, r12
    rcx = t169;

    // 0x18117acb9: sub r13, rcx
    r13 = t170;

    // 0x18117acdb: mov rcx, r14
    rcx = v6224;

    // 0x18117acde: sub rcx, r12
    rcx = t171;

    // 0x18117ace1: sub rcx, rdi
    rcx = t172;

    // 0x18117ace4: sub rcx, rsi
    rcx = v6278;

    // 0x18117ace7: sub rcx, r13
    rcx = v6286;

    // 0x18117acf4: add r11, rcx
    r11 = t173;

    // 0x18117ad01: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2985;

    // 0x18117ad05: mov r15, rbx
    r15 = v6314;

    // 0x18117ad08: xor r15, r10
    r15 = t174;

    // 0x18117ad0b: imul r15, r10
    r15 = t175;

    // 0x18117ad0f: mov rcx, r15
    rcx = v6325;

    // 0x18117ad12: shr rcx, 0x3c
    rcx = t176;

    // 0x18117ad16: mov r14, r15
    r14 = v6325;

    // 0x18117ad19: shr r14, 0x20
    r14 = t177;

    // 0x18117ad1d: shr r14, cl
    r14 = t178;

    // 0x18117ad2a: mov rdx, rbx
    rdx = v6314;

    // 0x18117ad2d: xor rdx, r12
    rdx = t179;

    // 0x18117ad30: imul rdx, r12
    rdx = t180;

    // 0x18117ad34: mov rcx, rdx
    rcx = v6365;

    // 0x18117ad37: shr rcx, 0x3c
    rcx = t181;

    // 0x18117ad3b: mov rax, rdx
    rax = v6365;

    // 0x18117ad3e: shr rax, 0x20
    rax = t182;

    // 0x18117ad42: shr rax, cl
    rax = t183;

    // 0x18117ad45: xor r14, r15
    r14 = t184;

    // 0x18117ad48: imul r14, r10
    r14 = t185;

    // 0x18117ad4c: xor rax, rdx
    rax = t186;

    // 0x18117ad4f: imul rax, r12
    rax = t187;

    // 0x18117ad53: xor r14, rax
    r14 = t188;

    // 0x18117ad60: xor r10, r14
    r10 = t189;

    // 0x18117ad6d: mov r14, rbx
    r14 = v6314;

    // 0x18117ad70: xor r14, rdx
    r14 = t190;

    // 0x18117ad73: imul r14, rdx
    r14 = t191;

    // 0x18117ad77: mov rcx, r14
    rcx = v6443;

    // 0x18117ad7a: shr rcx, 0x3c
    rcx = t192;

    // 0x18117ad7e: mov r15, r14
    r15 = v6443;

    // 0x18117ad81: shr r15, 0x20
    r15 = t193;

    // 0x18117ad85: shr r15, cl
    r15 = t194;

    // 0x18117ad88: xor r15, r14
    r15 = t195;

    // 0x18117ad8b: imul r15, rdx
    r15 = t196;

    // 0x18117ad8f: xor r15, rax
    r15 = t197;

    // 0x18117ad9c: xor r14, r15
    r14 = t198;

    // 0x18117ada9: mov r15, rbx
    r15 = v6314;

    // 0x18117adac: xor r15, rdx
    r15 = t199;

    // 0x18117adaf: imul r15, rdx
    r15 = t200;

    // 0x18117adb3: mov rcx, r15
    rcx = v6510;

    // 0x18117adb6: shr rcx, 0x3c
    rcx = t201;

    // 0x18117adba: mov r12, r15
    r12 = v6510;

    // 0x18117adbd: shr r12, 0x20
    r12 = t202;

    // 0x18117adc1: shr r12, cl
    r12 = t203;

    // 0x18117adc4: or r14, r10
    r14 = t204;

    // 0x18117adc7: xor r12, r15
    r12 = t205;

    // 0x18117adca: imul r12, rdx
    r12 = t206;

    // 0x18117adce: xor r12, rax
    r12 = t207;

    // 0x18117addb: xor rcx, r12
    rcx = t208;

    // 0x18117adde: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2835;

    // 0x18117ade2: mov r10, qword ptr [rbp - 0x98]
    r10 = v4579;

    // 0x18117adf0: mov r15, r10
    r15 = v6577;

    // 0x18117adfa: or rcx, r14
    rcx = t209;

    // 0x18117ae02: sete cl
    rcx = t210;

    // 0x18117ae07: mov r12, rcx
    r12 = v6612;

    // 0x18117ae14: mov r10, rbx
    r10 = v6314;

    // 0x18117ae17: xor r10, rdx
    r10 = t211;

    // 0x18117ae1a: imul r10, rdx
    r10 = t212;

    // 0x18117ae1e: mov rcx, r10
    rcx = v6632;

    // 0x18117ae21: shr rcx, 0x3c
    rcx = t213;

    // 0x18117ae25: mov r14, r10
    r14 = v6632;

    // 0x18117ae28: shr r14, 0x20
    r14 = t214;

    // 0x18117ae2c: shr r14, cl
    r14 = t215;

    // 0x18117ae2f: xor r14, r10
    r14 = t216;

    // 0x18117ae32: imul r14, rdx
    r14 = t217;

    // 0x18117ae36: xor r14, rax
    r14 = t218;

    // 0x18117ae3d: mov rax, r14
    rax = v6672;

    // 0x18117ae40: sub rax, r8
    rax = t219;

    // 0x18117ae43: sub rax, rdi
    rax = t220;

    // 0x18117ae46: sub rax, rsi
    rax = v6700;

    // 0x18117ae49: sub rax, r13
    rax = v6708;

    // 0x18117ae4c: sub rax, r11
    rax = v6716;

    // 0x18117ae59: add rcx, rax
    rcx = t221;

    // 0x18117ae5c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x18117ae63: add r8, rdi
    r8 = t222;

    // 0x18117ae66: add r8, qword ptr [rbp - 8]
    r8 = t223;

    // 0x18117ae6a: add r8, r13
    r8 = v6752;

    // 0x18117ae6d: add r8, r11
    r8 = v6760;

    // 0x18117ae7e: add r8, rdx
    r8 = t224;

    // 0x18117ae81: add r8, rcx
    r8 = v6782;

    // 0x18117ae84: mov r10, r8
    r10 = v6790;

    // 0x18117ae8b: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x18117ae97: mov r8, qword ptr [rbp - 0x80]
    r8 = v2881;

    // 0x18117ae9b: or r8, qword ptr [rbp - 0x10]
    r8 = v6251;

    // 0x18117ae9f: or r8, rax
    r8 = v6817;

    // 0x18117aea2: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6070;

    // 0x18117aea9: or r8, r14
    r8 = v6840;

    // 0x18117aeac: or r8, r15
    r8 = v6588;

    // 0x18117aeb9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3029;

    // 0x18117aebd: imul rax, rcx
    rax = t225;

    // 0x18117aec1: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4653;

    // 0x18117aec8: sub rcx, r13
    rcx = t226;

    // 0x18117aecf: sub rax, r13
    rax = t227;

    // 0x18117aed2: sub rax, rcx
    rax = v6878;

    // 0x18117aed5: add rcx, r13
    rcx = v6864;

    // 0x18117aee0: add rax, rcx
    rax = v6894;

    // 0x18117aeed: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3042;

    // 0x18117aef1: imul rcx, rdx
    rcx = t228;

    // 0x18117aef5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2998;

    // 0x18117aefc: sub rdx, rsi
    rdx = t229;

    // 0x18117af03: sub rcx, rsi
    rcx = t230;

    // 0x18117af06: add rsi, rdx
    rsi = v6933;

    // 0x18117af09: sub rcx, rdx
    rcx = v6947;

    // 0x18117af10: add rcx, rsi
    rcx = v6955;

    // 0x18117af13: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3594;

    // 0x18117af1a: sub rbx, rdx
    rbx = v6314;

    // 0x18117af1d: or r8, r12
    r8 = v6619;

    // 0x18117af28: add rbx, rdx
    rbx = v6983;

    // 0x18117af2f: mov r12, rdx
    r12 = v6983;

    // 0x18117af34: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5558;

    // 0x18117af3b: or rdx, qword ptr [rbp - 0xc0]
    rdx = t231;

    // 0x18117af42: setne sil
    rsi = t232;

    // 0x18117af46: mov r11, rsi
    r11 = v7058;

    // 0x18117af49: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4015;

    // 0x18117af4d: or rdx, qword ptr [rbp - 0x68]
    rdx = v3935;

    // 0x18117af51: or rdx, qword ptr [rbp - 0xe0]
    rdx = v5149;

    // 0x18117af58: or rdx, qword ptr [rbp - 0xf0]
    rdx = t233;

    // 0x18117af5f: mov rsi, rdx
    rsi = v7078;

    // 0x18117af64: or rsi, qword ptr [rbp - 0xd8]
    rsi = t234;

    // 0x18117af6b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x18117af84: setne dl
    rdx = t235;

    // 0x18117af87: and r11d, edx
    r11 = t236;

    // 0x18117af9b: add rax, qword ptr [rbp - 0x58]
    rax = t237;

    // 0x18117af9f: mov rcx, rax
    rcx = v7178;

    // 0x18117afac: add r15, qword ptr [rbp - 0xc8]
    r15 = t238;

    // 0x18117afc0: mov rdx, rax
    rdx = v7200;

    // 0x18117afc3: mov rax, qword ptr [rbp - 0x50]
    rax = v5258;

    // 0x18117afc7: imul rcx, rax
    rcx = t239;

    // 0x18117afe3: sub rdi, rcx
    rdi = t240;

    // 0x18117afe6: add r15, rdi
    r15 = t241;

    // 0x18117afe9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5581;

    // 0x18117aff0: imul r15, rcx
    r15 = t242;

    // 0x18117aff4: sub rdi, r15
    rdi = t243;

    // 0x18117aff7: add rdx, rdi
    rdx = t244;

    // 0x18117affe: mov r11, rdx
    r11 = v7286;

    // 0x18117b00f: imul rbx, rax
    rbx = t245;

    // 0x18117b01d: add r9, rbx
    r9 = t246;

    // 0x18117b020: imul r9, rcx
    r9 = t247;

    // 0x18117b024: mov rdx, rcx
    rdx = v7264;

    // 0x18117b027: sub rbx, r9
    rbx = t248;

    // 0x18117b034: add rsi, rbx
    rsi = t249;

    // 0x18117b037: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5899;

    // 0x18117b03e: imul rsi, rcx
    rsi = v7335;

    // 0x18117b049: sub rbx, rsi
    rbx = t250;

    // 0x18117b056: add r10, rbx
    r10 = t251;

    // 0x18117b061: or r14, rcx
    r14 = v7343;

    // 0x18117b064: mov r8, qword ptr [rbp - 0x20]
    r8 = v3072;

    // 0x18117b068: sub r8, r12
    r8 = v7400;

    // 0x18117b07c: imul rcx, rax
    rcx = t252;

    // 0x18117b096: sub rcx, rax
    rcx = v7441;

    // 0x18117b0a1: add rsi, rcx
    rsi = v7453;

    // 0x18117b0a4: add rcx, rax
    rcx = v7435;

    // 0x18117b0a7: mov rax, rdi
    rax = v7270;

    // 0x18117b0aa: sub rax, r11
    rax = v7475;

    // 0x18117b0b7: add r11, rax
    r11 = t253;

    // 0x18117b0ba: sub r8, rcx
    r8 = v7402;

    // 0x18117b0c5: add rcx, r12
    rcx = v7040;

    // 0x18117b0d2: imul rdx, r13
    rdx = t254;

    // 0x18117b0d6: mov rax, r13
    rax = v6864;

    // 0x18117b0d9: sub rax, rcx
    rax = v7532;

    // 0x18117b0dc: sub rax, r8
    rax = v7534;

    // 0x18117b0df: mov r8, rax
    r8 = v7542;

    // 0x18117b0e2: mov r13, qword ptr [rbp - 0x10]
    r13 = v6251;

    // 0x18117b0ee: sub rbx, r10
    rbx = v7360;

    // 0x18117b0fb: add r10, rbx
    r10 = t255;

    // 0x18117b106: or r13, qword ptr [rbp - 0x18]
    r13 = v6619;

    // 0x18117b10a: or r13, r14
    r13 = v7393;

    // 0x18117b10d: mov r12, qword ptr [rbp - 0x98]
    r12 = v6577;

    // 0x18117b114: or r13, r12
    r13 = v7602;

    // 0x18117b117: or r13, qword ptr [rbp - 0x28]
    r13 = t256;

    // 0x18117b11b: imul r13, qword ptr [rbp - 0x40]
    r13 = t257;

    // 0x18117b120: add r13, qword ptr [rbp - 0xa0]
    r13 = v7625;

    // 0x18117b127: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2673;

    // 0x18117b135: mov r13, qword ptr [rbp - 0x110]
    r13 = v2867;

    // 0x18117b13c: sub r13, qword ptr [rbp - 0x100]
    r13 = t258;

    // 0x18117b14d: add r14, r13
    r14 = t259;

    // 0x18117b155: add r14, qword ptr [rbp - 0x108]
    r14 = v3345;

    // 0x18117b163: sub rdx, rcx
    rdx = v7528;

    // 0x18117b166: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7503;

    // 0x18117b16a: add rsi, rcx
    rsi = v7701;

    // 0x18117b16d: sub rdx, rcx
    rdx = v7693;

    // 0x18117b170: add rsi, r8
    rsi = v7554;

    // 0x18117b173: sub rdx, r8
    rdx = v7711;

    // 0x18117b176: sub rax, r8
    rax = v7542;

    // 0x18117b17d: add rsi, rdx
    rsi = v7743;

    // 0x18117b180: sub rax, rdx
    rax = v7735;

    // 0x18117b183: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6619;

    // 0x18117b18b: add rax, rsi
    rax = v7747;

    // 0x18117b195: mov rax, qword ptr [rbp - 0x48]
    rax = v6224;

    // 0x18117b199: add rax, rdi
    rax = t260;

    // 0x18117b19c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7286;

    // 0x18117b1a0: sub rax, rsi
    rax = v7790;

    // 0x18117b1a3: sub rax, r11
    rax = v7800;

    // 0x18117b1a6: mov rcx, rax
    rcx = v7808;

    // 0x18117b1b3: add rax, rcx
    rax = t261;

    // 0x18117b1b6: add rdi, qword ptr [rbp - 0x30]
    rdi = t262;

    // 0x18117b1be: sub rdi, rsi
    rdi = v7828;

    // 0x18117b1c1: sub rdi, r11
    rdi = v7840;

    // 0x18117b1c4: sub rdi, rax
    rdi = v7848;

    // 0x18117b1d1: add rcx, rdi
    rcx = t263;

    // 0x18117b1d4: add r15, qword ptr [rbp - 0x80]
    r15 = t264;

    // 0x18117b1d8: add r15, rsi
    r15 = v7874;

    // 0x18117b1db: add r15, r11
    r15 = v7882;

    // 0x18117b1de: add r15, rax
    r15 = v7890;

    // 0x18117b1eb: add rax, r15
    rax = t265;

    // 0x18117b1f2: add rax, rcx
    rax = v7908;

    // 0x18117b1fc: mov rax, qword ptr [rbp - 0x90]
    rax = v7229;

    // 0x18117b20a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7420;

    // 0x18117b20e: add rcx, qword ptr [rbp - 0x118]
    rcx = t266;

    // 0x18117b215: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7580;

    // 0x18117b219: sub rbx, rsi
    rbx = v7562;

    // 0x18117b226: add rax, rbx
    rax = t267;

    // 0x18117b22d: sub rbx, rax
    rbx = v7964;

    // 0x18117b23a: add rbx, rdi
    rbx = t268;

    // 0x18117b241: add r9, rcx
    r9 = t269;

    // 0x18117b244: add r9, qword ptr [rbp - 0x88]
    r9 = t270;

    // 0x18117b24b: add r9, qword ptr [rbp - 0x70]
    r9 = v8016;

    // 0x18117b24f: add r9, rsi
    r9 = v8024;

    // 0x18117b252: add r9, rax
    r9 = v8032;

    // 0x18117b255: add r9, rbx
    r9 = v8040;

    // 0x18117b262: add rax, r9
    rax = t271;

    // 0x18117b265: add rax, qword ptr [rbp - 8]
    rax = t272;

    // 0x18117b269: mov r12, r10
    r12 = v7637;

    // 0x18117b273: pop rbp
    rbp = v2057;

    // 0x1803a534e: mov rsp, r12
    rsp = v8074;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7015;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6917;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6975;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7629;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7674;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7769;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18016f3f9: mov rsi, rdx
    rsi = v8118;

    // 0x18016f3fc: mov rdi, rcx
    rdi = v8116;

    // 0x18016f3ff: movabs r8, 0x94d049bb133111eb
    r8 = 0x94d049bb133111eb;

    // 0x18016f409: mov r9, rdx
    r9 = v8118;

    // 0x18016f40c: imul r9, r8
    r9 = t273;

    // 0x18016f410: mov rdx, r9
    rdx = v8280;

    // 0x18016f413: shr rdx, 0x20
    rdx = t274;

    // 0x18016f417: mov rcx, r9
    rcx = v8280;

    // 0x18016f41a: shr rcx, 0x3c
    rcx = t275;

    // 0x18016f41e: mov rax, rdx
    rax = v8286;

    // 0x18016f421: shr rax, cl
    rax = t276;

    // 0x18016f42e: xor rax, r9
    rax = t277;

    // 0x18016f431: imul rax, r8
    rax = t278;

    // 0x18016f435: xor rax, rsi
    rax = t279;

    // 0x18016f438: shr rdx, cl
    rdx = t280;

    // 0x18016f43b: xor rdx, r9
    rdx = t281;

    // 0x18016f43e: imul rdx, r8
    rdx = t282;

    // 0x18016f442: xor rdx, rsi
    rdx = t283;

    // 0x18016f44f: imul rcx, rdx
    rcx = t284;

    // 0x18016f45d: xor rbx, rsi
    rbx = t285;

    // 0x18016f460: xor rbx, rcx
    rbx = t286;

    // 0x18016f46d: imul rcx, rdx
    rcx = t287;

    // 0x18016f47b: xor r14, rcx
    r14 = t288;

    // 0x18016f488: imul rcx, rax
    rcx = t289;

    // 0x18016f493: sub r15, rcx
    r15 = t290;

    // 0x18016f4a0: imul rcx, rax
    rcx = t291;

    // 0x18016f4ab: sub r12, rcx
    r12 = t292;

    // 0x18016f4ae: mov rcx, qword ptr [rdi + 0x10]
    rcx = v2867;

    // 0x18016f4b2: mov rdx, rsi
    rdx = v8272;

    // 0x18016f4b5: call r15
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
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
    *(uint8_t*)0x7fff001fee7f = t300;
    *(uint8_t*)0x7fff001fee7e = t301;
    *(uint8_t*)0x7fff001fee7d = t302;
    *(uint8_t*)0x7fff001fee7c = t303;
    *(uint8_t*)0x7fff001fee7b = t304;
    *(uint8_t*)0x7fff001fee7a = t305;
    *(uint8_t*)0x7fff001fee79 = t306;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001feebf = t314;
    *(uint8_t*)0x7fff001feebe = t315;
    *(uint8_t*)0x7fff001feebd = t316;
    *(uint8_t*)0x7fff001feebc = t317;
    *(uint8_t*)0x7fff001feebb = t318;
    *(uint8_t*)0x7fff001feeba = t319;
    *(uint8_t*)0x7fff001feeb9 = t320;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t321;
    *(uint8_t*)0x7fff001feec6 = t322;
    *(uint8_t*)0x7fff001feec5 = t323;
    *(uint8_t*)0x7fff001feec4 = t324;
    *(uint8_t*)0x7fff001feec3 = t325;
    *(uint8_t*)0x7fff001feec2 = t326;
    *(uint8_t*)0x7fff001feec1 = t327;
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
    *(uint8_t*)0x7fff001feee7 = t328;
    *(uint8_t*)0x7fff001feee6 = t329;
    *(uint8_t*)0x7fff001feee5 = t330;
    *(uint8_t*)0x7fff001feee4 = t331;
    *(uint8_t*)0x7fff001feee3 = t332;
    *(uint8_t*)0x7fff001feee2 = t333;
    *(uint8_t*)0x7fff001feee1 = t334;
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
    *(uint8_t*)0x7fff001feeff = t335;
    *(uint8_t*)0x7fff001feefe = t336;
    *(uint8_t*)0x7fff001feefd = t337;
    *(uint8_t*)0x7fff001feefc = t338;
    *(uint8_t*)0x7fff001feefb = t339;
    *(uint8_t*)0x7fff001feefa = t340;
    *(uint8_t*)0x7fff001feef9 = t341;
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
    *(uint8_t*)0x7fff001fef0f = t342;
    *(uint8_t*)0x7fff001fef0e = t343;
    *(uint8_t*)0x7fff001fef0d = t344;
    *(uint8_t*)0x7fff001fef0c = t345;
    *(uint8_t*)0x7fff001fef0b = t346;
    *(uint8_t*)0x7fff001fef0a = t347;
    *(uint8_t*)0x7fff001fef09 = t348;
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
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef7f = t363;
    *(uint8_t*)0x7fff001fef7e = t364;
    *(uint8_t*)0x7fff001fef7d = t365;
    *(uint8_t*)0x7fff001fef7c = t366;
    *(uint8_t*)0x7fff001fef7b = t367;
    *(uint8_t*)0x7fff001fef7a = t368;
    *(uint8_t*)0x7fff001fef79 = t369;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t370;
    *(uint8_t*)0x7fff001fefbe = t371;
    *(uint8_t*)0x7fff001fefbd = t372;
    *(uint8_t*)0x7fff001fefbc = t373;
    *(uint8_t*)0x7fff001fefbb = t374;
    *(uint8_t*)0x7fff001fefba = t375;
    *(uint8_t*)0x7fff001fefb9 = t376;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040382b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808ccc4d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808ccc5e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18117a1f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18117a201: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18117a229: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb656b4b19e247fa;

    // 0x18117a23e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1fccea1b364379e4;

    // 0x18117a244: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x18117a25a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1fccea1b364379e3;

    // 0x18117a265: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2881;

    // 0x18117a26f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x18117a2bc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v2985;

    // 0x18117a2c8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t384;
    *(uint8_t*)0x7fff001feda6 = t385;
    *(uint8_t*)0x7fff001feda5 = t386;
    *(uint8_t*)0x7fff001feda4 = t387;
    *(uint8_t*)0x7fff001feda3 = t388;
    *(uint8_t*)0x7fff001feda2 = t389;
    *(uint8_t*)0x7fff001feda1 = t390;
    *(uint64_t*)0x7fff001feda0 = v2998;

    // 0x18117a2d4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3016;

    // 0x18117a2e0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t391;
    *(uint8_t*)0x7fff001fedbe = t392;
    *(uint8_t*)0x7fff001fedbd = t393;
    *(uint8_t*)0x7fff001fedbc = t394;
    *(uint8_t*)0x7fff001fedbb = t395;
    *(uint8_t*)0x7fff001fedba = t396;
    *(uint8_t*)0x7fff001fedb9 = t397;
    *(uint64_t*)0x7fff001fedb8 = v3029;

    // 0x18117a2ec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t398;
    *(uint8_t*)0x7fff001fedfe = t399;
    *(uint8_t*)0x7fff001fedfd = t400;
    *(uint8_t*)0x7fff001fedfc = t401;
    *(uint8_t*)0x7fff001fedfb = t402;
    *(uint8_t*)0x7fff001fedfa = t403;
    *(uint8_t*)0x7fff001fedf9 = t404;
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x18117a308: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3059;

    // 0x18117a314: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3072;

    // 0x18117a322: mov qword ptr [rax + rsi], r9
    *(uint8_t*)0xf = t405;
    *(uint8_t*)0xe = t406;
    *(uint8_t*)0xd = t407;
    *(uint8_t*)0xc = t408;
    *(uint8_t*)0xb = t409;
    *(uint8_t*)0xa = t410;
    *(uint8_t*)0x9 = t411;
    *(uint64_t*)0x8 = v2867;

    // 0x18117a32d: mov qword ptr [rax + r9], r9
    *(uint8_t*)0x7 = t405;
    *(uint8_t*)0x6 = t406;
    *(uint8_t*)0x5 = t407;
    *(uint8_t*)0x4 = t408;
    *(uint8_t*)0x3 = t409;
    *(uint8_t*)0x2 = t410;
    *(uint8_t*)0x1 = t411;
    *(uint64_t*)0x0 = v2867;

    // 0x18117a352: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t405;
    *(uint8_t*)0x7fff001fed26 = t406;
    *(uint8_t*)0x7fff001fed25 = t407;
    *(uint8_t*)0x7fff001fed24 = t408;
    *(uint8_t*)0x7fff001fed23 = t409;
    *(uint8_t*)0x7fff001fed22 = t410;
    *(uint8_t*)0x7fff001fed21 = t411;
    *(uint64_t*)0x7fff001fed20 = v2867;

    // 0x18117a369: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x17 = t405;
    *(uint8_t*)0x16 = t406;
    *(uint8_t*)0x15 = t407;
    *(uint8_t*)0x14 = t408;
    *(uint8_t*)0x13 = t409;
    *(uint8_t*)0x12 = t410;
    *(uint8_t*)0x11 = t411;
    *(uint64_t*)0x10 = v2867;

    // 0x18117a36d: lea esi, [rdi + 0x50]
    *(bytes<0>*)<sym> = t412;

    // 0x18117a375: and esi, eax
    *(bytes<0>*)<sym> = t413;

    // 0x18117a380: cmp esi, 0x50
    *(bytes<0>*)<sym> = t414;

    // 0x18117a386: lea r11d, [rax + r8]
    *(bytes<0>*)<sym> = t415;

    // 0x18117a39d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t416;

    // 0x18117a3a7: and ebx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x18117a3a9: add ebx, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x18117a3d7: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x91;
    *(uint8_t*)0x7fff001fed36 = 0x8c;
    *(uint8_t*)0x7fff001fed35 = 0x30;
    *(uint8_t*)0x7fff001fed34 = 0x7;
    *(uint8_t*)0x7fff001fed33 = 0xe2;
    *(uint8_t*)0x7fff001fed32 = 0x7;
    *(uint8_t*)0x7fff001fed31 = 0xb9;
    *(uint64_t*)0x7fff001fed30 = v3325;

    // 0x18117a3eb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3345;

    // 0x18117a3f2: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v3345;

    // 0x18117a3f6: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v3055;

    // 0x18117a412: cmp rax, 8
    *(bytes<0>*)<sym> = t426;

    // 0x18117a416: mov ebx, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x18117a419: adc ebx, 0
    *(bytes<0>*)<sym> = t428;

    // 0x18117a423: add edi, 0x58
    *(bytes<0>*)<sym> = t429;

    // 0x18117a42b: and edi, eax
    *(bytes<0>*)<sym> = t430;

    // 0x18117a42f: cmp edi, 0x58
    *(bytes<0>*)<sym> = t431;

    // 0x18117a435: add r8d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x18117a445: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t433;

    // 0x18117a450: and r14d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x18117a453: add r14d, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x18117a494: cmp r8, rax
    *(bytes<0>*)<sym> = v3607;

    // 0x18117a4b3: cmp rbx, rax
    *(bytes<0>*)<sym> = v3669;

    // 0x18117a547: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3715;

    // 0x18117a559: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18117a587: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3935;

    // 0x18117a5cb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4015;

    // 0x18117a5da: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4037;

    // 0x18117a5f4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3594;

    // 0x18117a601: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117a61e: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117a64e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x18117a6fa: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4276;

    // 0x18117a720: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4387;

    // 0x18117a779: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117a787: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4579;

    // 0x18117a7bf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t436;
    *(uint8_t*)0x7fff001fed3e = t437;
    *(uint8_t*)0x7fff001fed3d = t438;
    *(uint8_t*)0x7fff001fed3c = t439;
    *(uint8_t*)0x7fff001fed3b = t440;
    *(uint8_t*)0x7fff001fed3a = t441;
    *(uint8_t*)0x7fff001fed39 = t442;
    *(uint64_t*)0x7fff001fed38 = v4653;

    // 0x18117a826: cmp rdx, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x18117a829: adc r11d, 0
    *(bytes<0>*)<sym> = t444;

    // 0x18117a82d: cmp rcx, 1
    *(bytes<0>*)<sym> = t445;

    // 0x18117a831: adc r11d, -1
    *(bytes<0>*)<sym> = t446;

    // 0x18117a835: sub r11d, esi
    *(bytes<0>*)<sym> = t447;

    // 0x18117a8a2: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t448;
    *(uint8_t*)0x7fff001fedde = t449;
    *(uint8_t*)0x7fff001feddd = t450;
    *(uint8_t*)0x7fff001feddc = t451;
    *(uint8_t*)0x7fff001feddb = t452;
    *(uint8_t*)0x7fff001fedda = t453;
    *(uint8_t*)0x7fff001fedd9 = t454;
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x18117a8f1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t455;
    *(uint8_t*)0x7fff001fed46 = t456;
    *(uint8_t*)0x7fff001fed45 = t457;
    *(uint8_t*)0x7fff001fed44 = t458;
    *(uint8_t*)0x7fff001fed43 = t459;
    *(uint8_t*)0x7fff001fed42 = t460;
    *(uint8_t*)0x7fff001fed41 = t461;
    *(uint64_t*)0x7fff001fed40 = v5054;

    // 0x18117a920: and eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t462;

    // 0x18117a93c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v5149;

    // 0x18117a980: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v5227;

    // 0x18117a98f: and ecx, edi
    *(bytes<0>*)<sym> = t477;

    // 0x18117a991: and ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x18117a996: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v5258;

    // 0x18117aa4e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v5478;

    // 0x18117aa94: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v5558;

    // 0x18117aaa3: and ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x18117aaa8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t501;
    *(uint8_t*)0x7fff001fed4e = t502;
    *(uint8_t*)0x7fff001fed4d = t503;
    *(uint8_t*)0x7fff001fed4c = t504;
    *(uint8_t*)0x7fff001fed4b = t505;
    *(uint8_t*)0x7fff001fed4a = t506;
    *(uint8_t*)0x7fff001fed49 = t507;
    *(uint64_t*)0x7fff001fed48 = v5581;

    // 0x18117aade: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t508;
    *(uint8_t*)0x7fff001fed6e = t509;
    *(uint8_t*)0x7fff001fed6d = t510;
    *(uint8_t*)0x7fff001fed6c = t511;
    *(uint8_t*)0x7fff001fed6b = t512;
    *(uint8_t*)0x7fff001fed6a = t513;
    *(uint8_t*)0x7fff001fed69 = t514;
    *(uint64_t*)0x7fff001fed68 = v5652;

    // 0x18117abb9: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5899;

    // 0x18117ac18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd9c6a44d5e25fa06;

    // 0x18117ac50: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6070;

    // 0x18117aca5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t515;
    *(uint8_t*)0x7fff001fee2e = t516;
    *(uint8_t*)0x7fff001fee2d = t517;
    *(uint8_t*)0x7fff001fee2c = t518;
    *(uint8_t*)0x7fff001fee2b = t519;
    *(uint8_t*)0x7fff001fee2a = t520;
    *(uint8_t*)0x7fff001fee29 = t521;
    *(uint64_t*)0x7fff001fee28 = v6180;

    // 0x18117acc7: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0x46;
    *(uint8_t*)0x7fff001feded = 0xc7;
    *(uint8_t*)0x7fff001fedec = 0x1a;
    *(uint8_t*)0x7fff001fedeb = 0x91;
    *(uint8_t*)0x7fff001fedea = 0x31;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v6224;

    // 0x18117acd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6251;

    // 0x18117adf3: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6577;

    // 0x18117ae39: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t522;
    *(uint8_t*)0x7fff001fee06 = t523;
    *(uint8_t*)0x7fff001fee05 = t524;
    *(uint8_t*)0x7fff001fee04 = t525;
    *(uint8_t*)0x7fff001fee03 = t526;
    *(uint8_t*)0x7fff001fee02 = t527;
    *(uint8_t*)0x7fff001fee01 = t528;
    *(uint64_t*)0x7fff001fee00 = v6672;

    // 0x18117ae87: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v6790;

    // 0x18117aed8: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6619;

    // 0x18117af20: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6993;

    // 0x18117af2b: sub qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t419;
    *(uint8_t*)0x7fff001fedf6 = t420;
    *(uint8_t*)0x7fff001fedf5 = t421;
    *(uint8_t*)0x7fff001fedf4 = t422;
    *(uint8_t*)0x7fff001fedf3 = t423;
    *(uint8_t*)0x7fff001fedf2 = t424;
    *(uint8_t*)0x7fff001fedf1 = t425;
    *(uint64_t*)0x7fff001fedf0 = v3055;

    // 0x18117af72: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v6798;

    // 0x18117af75: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7015;

    // 0x18117af79: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t543;
    *(uint8_t*)0x7fff001feebe = t544;
    *(uint8_t*)0x7fff001feebd = t545;
    *(uint8_t*)0x7fff001feebc = t546;
    *(uint8_t*)0x7fff001feebb = t547;
    *(uint8_t*)0x7fff001feeba = t548;
    *(uint8_t*)0x7fff001feeb9 = t549;
    *(uint64_t*)0x7fff001feeb8 = v6917;

    // 0x18117af7d: mov qword ptr [rsi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t550;
    *(uint8_t*)0x7fff001feec6 = t551;
    *(uint8_t*)0x7fff001feec5 = t552;
    *(uint8_t*)0x7fff001feec4 = t553;
    *(uint8_t*)0x7fff001feec3 = t554;
    *(uint8_t*)0x7fff001feec2 = t555;
    *(uint8_t*)0x7fff001feec1 = t556;
    *(uint64_t*)0x7fff001feec0 = v6975;

    // 0x18117af87: and r11d, edx
    *(bytes<0>*)<sym> = t557;

    // 0x18117af8a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t558;
    *(uint8_t*)0x7fff001fee0e = t559;
    *(uint8_t*)0x7fff001fee0d = t560;
    *(uint8_t*)0x7fff001fee0c = t561;
    *(uint8_t*)0x7fff001fee0b = t562;
    *(uint8_t*)0x7fff001fee0a = t563;
    *(uint8_t*)0x7fff001fee09 = t564;
    *(uint64_t*)0x7fff001fee08 = v7150;

    // 0x18117afcb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t565;
    *(uint8_t*)0x7fff001fedb6 = t566;
    *(uint8_t*)0x7fff001fedb5 = t567;
    *(uint8_t*)0x7fff001fedb4 = t568;
    *(uint8_t*)0x7fff001fedb3 = t569;
    *(uint8_t*)0x7fff001fedb2 = t570;
    *(uint8_t*)0x7fff001fedb1 = t571;
    *(uint64_t*)0x7fff001fedb0 = v7212;

    // 0x18117afdc: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x9b;
    *(uint8_t*)0x7fff001feda6 = 0x45;
    *(uint8_t*)0x7fff001feda5 = 0xdc;
    *(uint8_t*)0x7fff001feda4 = 0xaf;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0x5d;
    *(uint8_t*)0x7fff001feda1 = 0x49;
    *(uint64_t*)0x7fff001feda0 = v7229;

    // 0x18117b001: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7286;

    // 0x18117b042: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t572;
    *(uint8_t*)0x7fff001fedae = t573;
    *(uint8_t*)0x7fff001fedad = t574;
    *(uint8_t*)0x7fff001fedac = t575;
    *(uint8_t*)0x7fff001fedab = t576;
    *(uint8_t*)0x7fff001fedaa = t577;
    *(uint8_t*)0x7fff001feda9 = t578;
    *(uint64_t*)0x7fff001feda8 = v7345;

    // 0x18117b05d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7378;

    // 0x18117b080: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t579;
    *(uint8_t*)0x7fff001fedbe = t580;
    *(uint8_t*)0x7fff001fedbd = t581;
    *(uint8_t*)0x7fff001fedbc = t582;
    *(uint8_t*)0x7fff001fedbb = t583;
    *(uint8_t*)0x7fff001fedba = t584;
    *(uint8_t*)0x7fff001fedb9 = t585;
    *(uint64_t*)0x7fff001fedb8 = v7420;

    // 0x18117b0c1: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7503;

    // 0x18117b102: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7580;

    // 0x18117b12e: mov qword ptr [r10 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t586;
    *(uint8_t*)0x7fff001feee6 = t587;
    *(uint8_t*)0x7fff001feee5 = t588;
    *(uint8_t*)0x7fff001feee4 = t589;
    *(uint8_t*)0x7fff001feee3 = t590;
    *(uint8_t*)0x7fff001feee2 = t591;
    *(uint8_t*)0x7fff001feee1 = t592;
    *(uint64_t*)0x7fff001feee0 = v7629;

    // 0x18117b15c: mov qword ptr [r10 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7674;

    // 0x18117b18e: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7769;

    // 0x18117b1f5: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v7920;

    // 0x18117b203: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7939;

    // 0x1803a5351: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5356;

    // 0x1803a535e: call 0x18016f3ea
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5363;

    // 0x18016f3ea: push r15
    *(uint8_t*)0x7fff001feff7 = t600;
    *(uint8_t*)0x7fff001feff6 = t601;
    *(uint8_t*)0x7fff001feff5 = t602;
    *(uint8_t*)0x7fff001feff4 = t603;
    *(uint8_t*)0x7fff001feff3 = t604;
    *(uint8_t*)0x7fff001feff2 = t605;
    *(uint8_t*)0x7fff001feff1 = t606;
    *(uint64_t*)0x7fff001feff0 = v8124;

    // 0x18016f3ec: push r14
    *(uint8_t*)0x7fff001fefef = t607;
    *(uint8_t*)0x7fff001fefee = t608;
    *(uint8_t*)0x7fff001fefed = t609;
    *(uint8_t*)0x7fff001fefec = t610;
    *(uint8_t*)0x7fff001fefeb = t611;
    *(uint8_t*)0x7fff001fefea = t612;
    *(uint8_t*)0x7fff001fefe9 = t613;
    *(uint64_t*)0x7fff001fefe8 = v8128;

    // 0x18016f3ee: push r13
    *(uint8_t*)0x7fff001fefe7 = t614;
    *(uint8_t*)0x7fff001fefe6 = t615;
    *(uint8_t*)0x7fff001fefe5 = t616;
    *(uint8_t*)0x7fff001fefe4 = t617;
    *(uint8_t*)0x7fff001fefe3 = t618;
    *(uint8_t*)0x7fff001fefe2 = t619;
    *(uint8_t*)0x7fff001fefe1 = t620;
    *(uint64_t*)0x7fff001fefe0 = v8148;

    // 0x18016f3f0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8138;

    // 0x18016f3f2: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8144;

    // 0x18016f3f3: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8102;

    // 0x18016f3f4: push rbx
    *(uint8_t*)0x7fff001fefc7 = t621;
    *(uint8_t*)0x7fff001fefc6 = t622;
    *(uint8_t*)0x7fff001fefc5 = t623;
    *(uint8_t*)0x7fff001fefc4 = t624;
    *(uint8_t*)0x7fff001fefc3 = t625;
    *(uint8_t*)0x7fff001fefc2 = t626;
    *(uint8_t*)0x7fff001fefc1 = t627;
    *(uint64_t*)0x7fff001fefc0 = v8136;

    // 0x18016f424: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18016f4b5: call r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x16;
    *(uint8_t*)0x7fff001fef99 = 0xf4;
    *(uint64_t*)0x7fff001fef98 = 0x18016f4b8;

    // 0xc9514886d5519fd9: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t628;
    *(uint8_t*)0x8751f936ad737085 = t628;

    // 0xc9514886d5519fdb: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t629;
    *(uint8_t*)0x8751f936ad737085 = t629;

    // 0xc9514886d5519fdd: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t630;
    *(uint8_t*)0x8751f936ad737085 = t630;

    // 0xc9514886d5519fdf: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t631;
    *(uint8_t*)0x8751f936ad737085 = t631;

    // 0xc9514886d5519fe1: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t632;
    *(uint8_t*)0x8751f936ad737085 = t632;

    // 0xc9514886d5519fe3: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t633;
    *(uint8_t*)0x8751f936ad737085 = t633;

    // 0xc9514886d5519fe5: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t634;
    *(uint8_t*)0x8751f936ad737085 = t634;

    // 0xc9514886d5519fe7: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t635;
    *(uint8_t*)0x8751f936ad737085 = t635;

    // 0xc9514886d5519fe9: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t636;
    *(uint8_t*)0x8751f936ad737085 = t636;

    // 0xc9514886d5519feb: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t637;
    *(uint8_t*)0x8751f936ad737085 = t637;

    // 0xc9514886d5519fed: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t638;
    *(uint8_t*)0x8751f936ad737085 = t638;

    // 0xc9514886d5519fef: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t639;
    *(uint8_t*)0x8751f936ad737085 = t639;

    // 0xc9514886d5519ff1: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t640;
    *(uint8_t*)0x8751f936ad737085 = t640;

    // 0xc9514886d5519ff3: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t641;
    *(uint8_t*)0x8751f936ad737085 = t641;

    // 0xc9514886d5519ff5: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t642;
    *(uint8_t*)0x8751f936ad737085 = t642;

    // 0xc9514886d5519ff7: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t643;
    *(uint8_t*)0x8751f936ad737085 = t643;

    // 0xc9514886d5519ff9: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t644;
    *(uint8_t*)0x8751f936ad737085 = t644;

    // 0xc9514886d5519ffb: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t645;
    *(uint8_t*)0x8751f936ad737085 = t645;

    // 0xc9514886d5519ffd: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t646;
    *(uint8_t*)0x8751f936ad737085 = t646;

    // 0xc9514886d5519fff: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t647;
    *(uint8_t*)0x8751f936ad737085 = t647;

    // 0xc9514886d551a001: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t648;
    *(uint8_t*)0x8751f936ad737085 = t648;

    // 0xc9514886d551a003: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t649;
    *(uint8_t*)0x8751f936ad737085 = t649;

    // 0xc9514886d551a005: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t650;
    *(uint8_t*)0x8751f936ad737085 = t650;

    // 0xc9514886d551a007: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t651;
    *(uint8_t*)0x8751f936ad737085 = t651;

    // 0xc9514886d551a009: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t652;
    *(uint8_t*)0x8751f936ad737085 = t652;

    // 0xc9514886d551a00b: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t653;
    *(uint8_t*)0x8751f936ad737085 = t653;

    // 0xc9514886d551a00d: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t654;
    *(uint8_t*)0x8751f936ad737085 = t654;

    // 0xc9514886d551a00f: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t655;
    *(uint8_t*)0x8751f936ad737085 = t655;

    // 0xc9514886d551a011: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t656;
    *(uint8_t*)0x8751f936ad737085 = t656;

    // 0xc9514886d551a013: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t657;
    *(uint8_t*)0x8751f936ad737085 = t657;

    // 0xc9514886d551a015: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t658;
    *(uint8_t*)0x8751f936ad737085 = t658;

    // 0xc9514886d551a017: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t659;
    *(uint8_t*)0x8751f936ad737085 = t659;

    // 0xc9514886d551a019: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t660;
    *(uint8_t*)0x8751f936ad737085 = t660;

    // 0xc9514886d551a01b: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t661;
    *(uint8_t*)0x8751f936ad737085 = t661;

    // 0xc9514886d551a01d: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t662;
    *(uint8_t*)0x8751f936ad737085 = t662;

    // 0xc9514886d551a01f: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t663;
    *(uint8_t*)0x8751f936ad737085 = t663;

    // 0xc9514886d551a021: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t664;
    *(uint8_t*)0x8751f936ad737085 = t664;

    // 0xc9514886d551a023: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t665;
    *(uint8_t*)0x8751f936ad737085 = t665;

    // 0xc9514886d551a025: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t666;
    *(uint8_t*)0x8751f936ad737085 = t666;

    // 0xc9514886d551a027: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t667;
    *(uint8_t*)0x8751f936ad737085 = t667;

    // 0xc9514886d551a029: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t668;
    *(uint8_t*)0x8751f936ad737085 = t668;

    // 0xc9514886d551a02b: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t669;
    *(uint8_t*)0x8751f936ad737085 = t669;

    // 0xc9514886d551a02d: add byte ptr [rax], al
    *(uint8_t*)0x8751f936ad737085 = t670;
    *(uint8_t*)0x8751f936ad737085 = t670;
```
