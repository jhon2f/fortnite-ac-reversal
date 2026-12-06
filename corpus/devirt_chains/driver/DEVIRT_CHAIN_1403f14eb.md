# Devirtualized pseudocode — chain driver_1403f14eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f14eb` |
| seed | `0x4c63617d4b4e2473` |
| insns_emulated | `3735` |
| expected_insns | `1142` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2598e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1108 |
| raw mem_writes | 6371 |
| stmts after lifting | 2575 |
| constant-only writes before fold | 1364 |
| constant-only writes after fold  | 1364 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 753 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25990
```

## CSE common sub-expressions

```
    t1 = (v2975 + v2956)
    t2 = zext<?>(v3286)
    t3 = (v3252 * v3287)
    t4 = (v3278 + v3305)
    t5 = concat(0x0, v3302)
    t6 = zext<?>(v3871)
    t7 = (v3346 * v3872)
    t8 = (v3808 + v3874)
    t9 = (v3932 * v3872)
   t10 = (v3989 + v3997)
   t11 = (v4462 * v3872)
   t12 = (v4474 + v4470)
   t13 = (v4476 + v4498)
   t14 = (v4522 + v4532)
   t15 = (v5256 ^ v5252)
   t16 = (v5258 * v5252)
   t17 = (v5269 >> 0x3c)
   t18 = (v5278 >> 0x20)
   t19 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t20 = (v5287 ^ v5265)
   t21 = (v5303 ^ v5301)
   t22 = (v5305 * v5301)
   t23 = (v5316 >> 0x3c)
   t24 = (v5325 >> 0x20)
   t25 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t26 = (v5294 * v5252)
   t27 = (v5334 ^ v5312)
   t28 = (v5345 * v5301)
   t29 = (v5341 ^ v5352)
   t30 = (v5365 ^ v5363)
   t31 = (v5367 * v5363)
   t32 = (v5378 >> 0x3c)
   t33 = (v5387 >> 0x20)
   t34 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t35 = (v5403 ^ v5356)
   t36 = (v5396 ^ v5374)
   t37 = (v5412 * v5363)
   t38 = (v5419 ^ v5352)
   t39 = (v5430 ^ v5423)
   t40 = (v5432 | v5405)
   t41 = (v5448 ^ v5446)
   t42 = (v5450 * v5446)
   t43 = (v5461 >> 0x3c)
   t44 = (v5470 >> 0x20)
   t45 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t46 = (v5479 ^ v5457)
   t47 = (v5486 * v5446)
   t48 = (v5493 ^ v5352)
   t49 = (v5504 ^ v5497)
   t50 = (v5506 | v5439)
   t51 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5548)
   t53 = (v5571 ^ v5569)
   t54 = (v5573 * v5569)
   t55 = (v5584 >> 0x3c)
   t56 = (v5593 >> 0x20)
   t57 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
   t58 = (v5602 ^ v5580)
   t59 = (v5609 * v5569)
   t60 = (v5616 ^ v5352)
   t61 = (v5646 - v5638)
   t62 = (v5656 + v5648)
   t63 = (v5658 * v5556)
   t64 = (v5666 + v5638)
   t65 = concat(0x0, (0x1 & v3302))
   t66 = (v5972 - v5670)
   t67 = zext<?>(v6016)
   t68 = zext<?>(v6019)
   t69 = (v6049 - v5670)
   t70 = (v6051 - v5995)
   t71 = (v5670 + v3028)
   t72 = (v6067 + v5995)
   t73 = (v6083 + v6075)
   t74 = (v6059 * v6106)
   t75 = (v6085 + v6113)
   t76 = (v6136 * v6138)
   t77 = (v6138 - v6144)
   t78 = (v6146 + v6154)
   t79 = (v6140 + v6178)
   t80 = (v6188 - v6174)
   t81 = (v6146 - v6210)
   t82 = (v6214 - v6206)
   t83 = (v6222 + v6154)
   t84 = (v6259 - v6212)
   t85 = (v6275 + v6210)
   t86 = (v6267 - v6206)
   t87 = (v6277 + v6206)
   t88 = (v6301 * v6303)
   t89 = (v6285 - v6305)
   t90 = (v6230 - v6305)
   t91 = (v6293 + v6305)
   t92 = (v6317 - v6335)
   t93 = (v6325 + v6335)
   t94 = (v6355 + v6347)
   t95 = (v6339 * v6106)
   t96 = (v6357 + v6376)
   t97 = (v6437 * v6439)
   t98 = (v6451 * v6449)
   t99 = (v6453 + v6441)
  t100 = (v6445 * v6435)
  t101 = (v6469 * v6439)
  t102 = (v6475 * v6449)
  t103 = (v6481 * v6439)
  t104 = (v6488 + v3158)
  t105 = (v6471 + v6465)
  t106 = (v6465 - v6508)
  t107 = (v6477 + v6512)
  t108 = (v6492 + v6512)
  t109 = (v6508 + v6457)
  t110 = (v6544 * v6303)
  t111 = (v6528 - v6546)
  t112 = (v6520 - v6546)
  t113 = (v6536 + v6546)
  t114 = (v6558 - v6574)
  t115 = (v6566 + v6574)
  t116 = (v6578 * v6106)
  t117 = (v6586 + v6594)
  t118 = (v6640 * v6647)
  t119 = (v6631 * v6647)
  t120 = (v6670 * v6668)
  t121 = (v6672 + v6649)
  t122 = zext<?>(v6699)
  t123 = zext<?>(v6707)
  t124 = (v6722 * v6647)
  t125 = zext<?>(v6728)
  t126 = zext<?>(v6733)
  t127 = zext<?>(v6741)
  t128 = (v6765 >> 0x19)
  t129 = zext<?>(v6776)
  t130 = zext<?>(v6779)
  t131 = zext<?>(v6787)
  t132 = zext<?>(v6790)
  t133 = concat(0x0, (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6842)
  t135 = zext<?>(v6858)
  t136 = zext<?>(v6867)
  t137 = (v6859 << 0x19)
  t138 = (v6909 >> 0x32)
  t139 = zext<?>(v6918)
  t140 = concat(0x0, (((~(v7014) & ~(v7018)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7063)
  t142 = zext<?>(v7072)
  t143 = concat(0x0, ((v7093 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7097)
  t145 = zext<?>(v7105)
  t146 = zext<?>(v7113)
  t147 = zext<?>(v7124)
  t148 = zext<?>(v7141)
  t149 = (v7150 & v6882)
  t150 = (v7142 << 0x32)
  t151 = (v7152 | v7159)
  t152 = (v7173 * v7175)
  t153 = (v7181 * v7183)
  t154 = (v6724 + v7166)
  t155 = (v7189 + v7177)
  t156 = (v7185 + v7177)
  t157 = (v7219 + v7215)
  t158 = (v7205 - v7215)
  t159 = (v7229 * v7237)
  t160 = (v7239 + v7221)
  t161 = (v7266 * v7268)
  t162 = (v7274 | v5549)
  t163 = (v7276 | v7283)
  t164 = (v7285 * v7268)
  t165 = (v7298 * v7296)
  t166 = (v7300 + v7270)
  t167 = (v7292 * v7264)
  t168 = (v7316 * v7268)
  t169 = (v7318 + v7166)
  t170 = (v7268 * v7296)
  t171 = (v7322 + v7312)
  t172 = (v7330 + v7312)
  t173 = (v7304 + v7350)
  t174 = (v7342 - v7350)
  t175 = (v7362 * v7237)
  t176 = (v7370 + v7354)
  t177 = (v7568 - v7543)
  t178 = (v7708 * v7710)
  t179 = (v7700 + v7710)
  t180 = (v7712 + v7700)
  t181 = (v7722 - v7718)
  t182 = (v7716 - v7718)
  t183 = (v7742 - v7738)
  t184 = (v7872 - v7864)
  t185 = (v7940 - v7938)
  t186 = (v7950 + v7942)
  t187 = (v7952 * v7960)
  t188 = (v7938 + v7962)
  t189 = (v7985 - v7977)
  t190 = (v7781 | v7960)
  t191 = (v8031 | v7283)
  t192 = (v8088 * v7960)
  t193 = (v8078 - v8096)
  t194 = (v8119 + v8111)
  t195 = (v8111 - v8131)
  t196 = (v8143 + v8135)
  t197 = (v8153 * v7960)
  t198 = (v8159 | v8129)
  t199 = (v8038 | v8168)
  t200 = (v8191 * v8168)
  t201 = (v8214 * v8168)
  t202 = (v8145 * v8168)
  t203 = (v8168 | v8161)
  t204 = (v8280 - v8278)
  t205 = (v8290 + v8282)
  t206 = (v8313 - v7718)
  t207 = (v8321 - v8155)
  t208 = (v8329 - v7738)
  t209 = (v7718 + v7450)
  t210 = (v8349 + v7738)
  t211 = (v7750 - v8155)
  t212 = (v8357 + v8155)
  t213 = (v8365 - v8345)
  t214 = (v8373 + v8345)
  t215 = (v8381 * v8397)
  t216 = (v8389 + v8399)
  t217 = concat(extract<63:8>(v8345), 0x45)
  t218 = concat(extract<63:8>(v8345), 0x52)
  t219 = concat(extract<63:8>(v8345), 0x1)
  t220 = zext<?>(v8439)
  t221 = (v8442 & 0xffffffffffffff00)
  t222 = (v8451 | v8444)
  t223 = (v8460 * v8453)
  t224 = (v8462 - v8278)
  t225 = (v8474 * v8397)
  t226 = (v8486 + v8278)
  t227 = (v8513 * v8170)
  t228 = (v8519 + v8515)
  t229 = (v8593 + v7962)
  t230 = (v8611 + v8609)
  t231 = (v8613 + v8216)
  t232 = (v8656 + v8096)
  t233 = (v8664 + v8131)
  t234 = (v8672 + v8231)
  t235 = (v8688 + v8680)
  t236 = (v8690 + v6117)
  t237 = (v8874 * v8872)
  t238 = (v8880 >> 0x20)
  t239 = (v8889 >> 0x3c)
  t240 = (v8882 >> (zext<64>(extract<7:0>(v8891)) & 0x3f))
  t241 = (v8898 ^ v8876)
  t242 = (v8907 * v8872)
  t243 = (v8914 ^ v8868)
  t244 = (v8870 << 0x30)
  t245 = (v8925 | v8764)
  t246 = (v8939 * v8918)
  t247 = -(v8941)
  t248 = (v8957 * v8918)
  t249 = (v8963 ^ v8868)
  t250 = (v8965 ^ v8959)
  t251 = (v8979 * v8918)
  t252 = (v8985 - v8981)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2977)
  t338 = extract<55:48>(v2977)
  t339 = extract<47:40>(v2977)
  t340 = extract<39:32>(v2977)
  t341 = extract<31:24>(v2977)
  t342 = extract<23:16>(v2977)
  t343 = extract<15:8>(v2977)
  t344 = extract<63:56>(v3041)
  t345 = extract<55:48>(v3041)
  t346 = extract<47:40>(v3041)
  t347 = extract<39:32>(v3041)
  t348 = extract<31:24>(v3041)
  t349 = extract<23:16>(v3041)
  t350 = extract<15:8>(v3041)
  t351 = extract<63:56>(v3054)
  t352 = extract<55:48>(v3054)
  t353 = extract<47:40>(v3054)
  t354 = extract<39:32>(v3054)
  t355 = extract<31:24>(v3054)
  t356 = extract<23:16>(v3054)
  t357 = extract<15:8>(v3054)
  t358 = extract<63:56>(v3067)
  t359 = extract<55:48>(v3067)
  t360 = extract<47:40>(v3067)
  t361 = extract<39:32>(v3067)
  t362 = extract<31:24>(v3067)
  t363 = extract<23:16>(v3067)
  t364 = extract<15:8>(v3067)
  t365 = extract<63:56>(v3093)
  t366 = extract<55:48>(v3093)
  t367 = extract<47:40>(v3093)
  t368 = extract<39:32>(v3093)
  t369 = extract<31:24>(v3093)
  t370 = extract<23:16>(v3093)
  t371 = extract<15:8>(v3093)
  t372 = extract<63:56>(v3119)
  t373 = extract<55:48>(v3119)
  t374 = extract<47:40>(v3119)
  t375 = extract<39:32>(v3119)
  t376 = extract<31:24>(v3119)
  t377 = extract<23:16>(v3119)
  t378 = extract<15:8>(v3119)
  t379 = extract<63:56>(v3132)
  t380 = extract<55:48>(v3132)
  t381 = extract<47:40>(v3132)
  t382 = extract<39:32>(v3132)
  t383 = extract<31:24>(v3132)
  t384 = extract<23:16>(v3132)
  t385 = extract<15:8>(v3132)
  t386 = extract<63:56>(v3158)
  t387 = extract<55:48>(v3158)
  t388 = extract<47:40>(v3158)
  t389 = extract<39:32>(v3158)
  t390 = extract<31:24>(v3158)
  t391 = extract<23:16>(v3158)
  t392 = extract<15:8>(v3158)
  t393 = extract<63:56>(v3171)
  t394 = extract<55:48>(v3171)
  t395 = extract<47:40>(v3171)
  t396 = extract<39:32>(v3171)
  t397 = extract<31:24>(v3171)
  t398 = extract<23:16>(v3171)
  t399 = extract<15:8>(v3171)
  t400 = (extract<31:0>(v3132) >> 0x1f)
  t401 = extract<63:56>(v3287)
  t402 = extract<55:48>(v3287)
  t403 = extract<47:40>(v3287)
  t404 = extract<39:32>(v3287)
  t405 = extract<31:24>(v3286)
  t406 = extract<23:16>(v3286)
  t407 = extract<15:8>(v3286)
  t408 = zext<?>(v3302)
  t409 = extract<63:56>(v4536)
  t410 = extract<55:48>(v4536)
  t411 = extract<47:40>(v4536)
  t412 = extract<39:32>(v4536)
  t413 = extract<31:24>(v4536)
  t414 = extract<23:16>(v4536)
  t415 = extract<15:8>(v4536)
  t416 = (extract<31:0>(v5546) & 0x1)
  t417 = extract<63:56>(v5549)
  t418 = extract<55:48>(v5549)
  t419 = extract<47:40>(v5549)
  t420 = extract<39:32>(v5549)
  t421 = extract<31:24>(v5548)
  t422 = extract<23:16>(v5548)
  t423 = extract<15:8>(v5548)
  t424 = extract<63:56>(v5620)
  t425 = extract<55:48>(v5620)
  t426 = extract<47:40>(v5620)
  t427 = extract<39:32>(v5620)
  t428 = extract<31:24>(v5620)
  t429 = extract<23:16>(v5620)
  t430 = extract<15:8>(v5620)
  t431 = (0x1 & v3302)
  t432 = zext<?>(v6015)
  t433 = (v6016 & 0x1)
  t434 = extract<63:56>(v6020)
  t435 = extract<55:48>(v6020)
  t436 = extract<47:40>(v6020)
  t437 = extract<39:32>(v6020)
  t438 = extract<31:24>(v6019)
  t439 = extract<23:16>(v6019)
  t440 = extract<15:8>(v6019)
  t441 = extract<63:56>(v6117)
  t442 = extract<55:48>(v6117)
  t443 = extract<47:40>(v6117)
  t444 = extract<39:32>(v6117)
  t445 = extract<31:24>(v6117)
  t446 = extract<23:16>(v6117)
  t447 = extract<15:8>(v6117)
  t448 = extract<63:56>(v6106)
  t449 = extract<55:48>(v6106)
  t450 = extract<47:40>(v6106)
  t451 = extract<39:32>(v6106)
  t452 = extract<63:56>(v6380)
  t453 = extract<55:48>(v6380)
  t454 = extract<47:40>(v6380)
  t455 = extract<39:32>(v6380)
  t456 = extract<31:24>(v6380)
  t457 = extract<23:16>(v6380)
  t458 = extract<15:8>(v6380)
  t459 = extract<63:56>(v6653)
  t460 = extract<55:48>(v6653)
  t461 = extract<47:40>(v6653)
  t462 = extract<39:32>(v6653)
  t463 = extract<31:24>(v6653)
  t464 = extract<23:16>(v6653)
  t465 = extract<15:8>(v6653)
  t466 = extract<63:56>(v6676)
  t467 = extract<55:48>(v6676)
  t468 = extract<47:40>(v6676)
  t469 = extract<39:32>(v6676)
  t470 = extract<31:24>(v6676)
  t471 = extract<23:16>(v6676)
  t472 = extract<15:8>(v6676)
  t473 = extract<31:0>(v6647)
  t474 = (v6728 & 0x1ffffff)
  t475 = (v6707 & 0x1ffffff)
  t476 = extract<31:0>(v6769)
  t477 = (v6776 & 0x1ffffff)
  t478 = -(v6741)
  t479 = (v6787 & 0x1ffffff)
  t480 = -(extract<31:0>(v6830))
  t481 = (0x1ffffff & v6858)
  t482 = extract<31:0>(v6911)
  t483 = extract<31:24>(v6911)
  t484 = extract<23:16>(v6911)
  t485 = extract<15:8>(v6911)
  t486 = (v6867 - v6842)
  t487 = extract<63:56>(v7022)
  t488 = extract<55:48>(v7022)
  t489 = extract<47:40>(v7022)
  t490 = extract<39:32>(v7022)
  t491 = extract<31:24>(v7022)
  t492 = extract<23:16>(v7022)
  t493 = extract<15:8>(v7022)
  t494 = extract<63:56>(v7035)
  t495 = extract<55:48>(v7035)
  t496 = extract<47:40>(v7035)
  t497 = extract<39:32>(v7035)
  t498 = extract<31:24>(v7035)
  t499 = extract<23:16>(v7035)
  t500 = extract<15:8>(v7035)
  t501 = extract<63:56>(v6598)
  t502 = extract<55:48>(v6598)
  t503 = extract<47:40>(v6598)
  t504 = extract<39:32>(v6598)
  t505 = extract<31:24>(v6598)
  t506 = extract<23:16>(v6598)
  t507 = extract<15:8>(v6598)
  t508 = (v6790 + extract<31:0>(v6830))
  t509 = -(v7063)
  t510 = (v7072 & 0x1ffffff)
  t511 = (extract<31:0>(v7095) & extract<31:0>(v6830))
  t512 = (v7097 | extract<31:0>(v7061))
  t513 = (v7105 + v6918)
  t514 = (v7124 - v7113)
  t515 = extract<63:56>(v7243)
  t516 = extract<55:48>(v7243)
  t517 = extract<47:40>(v7243)
  t518 = extract<39:32>(v7243)
  t519 = extract<31:24>(v7243)
  t520 = extract<23:16>(v7243)
  t521 = extract<15:8>(v7243)
  t522 = extract<63:56>(v7374)
  t523 = extract<55:48>(v7374)
  t524 = extract<47:40>(v7374)
  t525 = extract<39:32>(v7374)
  t526 = extract<31:24>(v7374)
  t527 = extract<23:16>(v7374)
  t528 = extract<15:8>(v7374)
  t529 = extract<63:56>(v7570)
  t530 = extract<55:48>(v7570)
  t531 = extract<47:40>(v7570)
  t532 = extract<39:32>(v7570)
  t533 = extract<31:24>(v7570)
  t534 = extract<23:16>(v7570)
  t535 = extract<15:8>(v7570)
  t536 = extract<63:56>(v7882)
  t537 = extract<55:48>(v7882)
  t538 = extract<47:40>(v7882)
  t539 = extract<39:32>(v7882)
  t540 = extract<31:24>(v7882)
  t541 = extract<23:16>(v7882)
  t542 = extract<15:8>(v7882)
  t543 = extract<63:56>(v7962)
  t544 = extract<55:48>(v7962)
  t545 = extract<47:40>(v7962)
  t546 = extract<39:32>(v7962)
  t547 = extract<31:24>(v7962)
  t548 = extract<23:16>(v7962)
  t549 = extract<15:8>(v7962)
  t550 = extract<63:56>(v7987)
  t551 = extract<55:48>(v7987)
  t552 = extract<47:40>(v7987)
  t553 = extract<39:32>(v7987)
  t554 = extract<31:24>(v7987)
  t555 = extract<23:16>(v7987)
  t556 = extract<15:8>(v7987)
  t557 = extract<63:56>(v8096)
  t558 = extract<55:48>(v8096)
  t559 = extract<47:40>(v8096)
  t560 = extract<39:32>(v8096)
  t561 = extract<31:24>(v8096)
  t562 = extract<23:16>(v8096)
  t563 = extract<15:8>(v8096)
  t564 = extract<63:56>(v8199)
  t565 = extract<55:48>(v8199)
  t566 = extract<47:40>(v8199)
  t567 = extract<39:32>(v8199)
  t568 = extract<31:24>(v8199)
  t569 = extract<23:16>(v8199)
  t570 = extract<15:8>(v8199)
  t571 = extract<63:56>(v8216)
  t572 = extract<55:48>(v8216)
  t573 = extract<47:40>(v8216)
  t574 = extract<39:32>(v8216)
  t575 = extract<31:24>(v8216)
  t576 = extract<23:16>(v8216)
  t577 = extract<15:8>(v8216)
  t578 = extract<63:56>(v8231)
  t579 = extract<55:48>(v8231)
  t580 = extract<47:40>(v8231)
  t581 = extract<39:32>(v8231)
  t582 = extract<31:24>(v8231)
  t583 = extract<23:16>(v8231)
  t584 = extract<15:8>(v8231)
  t585 = extract<63:56>(v8403)
  t586 = extract<55:48>(v8403)
  t587 = extract<47:40>(v8403)
  t588 = extract<39:32>(v8403)
  t589 = extract<31:24>(v8403)
  t590 = extract<23:16>(v8403)
  t591 = extract<15:8>(v8403)
  t592 = extract<31:0>(v8431)
  t593 = extract<63:56>(v8494)
  t594 = extract<55:48>(v8494)
  t595 = extract<47:40>(v8494)
  t596 = extract<39:32>(v8494)
  t597 = extract<31:24>(v8494)
  t598 = extract<23:16>(v8494)
  t599 = extract<15:8>(v8494)
  t600 = extract<63:56>(v8564)
  t601 = extract<55:48>(v8564)
  t602 = extract<47:40>(v8564)
  t603 = extract<39:32>(v8564)
  t604 = extract<31:24>(v8564)
  t605 = extract<23:16>(v8564)
  t606 = extract<15:8>(v8564)
  t607 = extract<63:56>(v8621)
  t608 = extract<55:48>(v8621)
  t609 = extract<47:40>(v8621)
  t610 = extract<39:32>(v8621)
  t611 = extract<31:24>(v8621)
  t612 = extract<23:16>(v8621)
  t613 = extract<15:8>(v8621)
  t614 = extract<63:56>(v8746)
  t615 = extract<55:48>(v8746)
  t616 = extract<47:40>(v8746)
  t617 = extract<39:32>(v8746)
  t618 = extract<31:24>(v8746)
  t619 = extract<23:16>(v8746)
  t620 = extract<15:8>(v8746)
  t621 = extract<63:56>(v8754)
  t622 = extract<55:48>(v8754)
  t623 = extract<47:40>(v8754)
  t624 = extract<39:32>(v8754)
  t625 = extract<31:24>(v8754)
  t626 = extract<23:16>(v8754)
  t627 = extract<15:8>(v8754)
  t628 = extract<63:56>(v8786)
  t629 = extract<55:48>(v8786)
  t630 = extract<47:40>(v8786)
  t631 = extract<39:32>(v8786)
  t632 = extract<31:24>(v8786)
  t633 = extract<23:16>(v8786)
  t634 = extract<15:8>(v8786)
  t635 = extract<63:56>(v8784)
  t636 = extract<55:48>(v8784)
  t637 = extract<47:40>(v8784)
  t638 = extract<39:32>(v8784)
  t639 = extract<31:24>(v8784)
  t640 = extract<23:16>(v8784)
  t641 = extract<15:8>(v8784)
  t642 = extract<7:0>(v8932)
  t643 = (0x2 * extract<7:0>(v8932))
  t644 = (0x3 * extract<7:0>(v8932))
  t645 = (0x4 * extract<7:0>(v8932))
  t646 = (0x5 * extract<7:0>(v8932))
  t647 = (0x6 * extract<7:0>(v8932))
  t648 = (0x7 * extract<7:0>(v8932))
  t649 = (0x8 * extract<7:0>(v8932))
  t650 = (0x9 * extract<7:0>(v8932))
  t651 = (0xa * extract<7:0>(v8932))
  t652 = (0xb * extract<7:0>(v8932))
  t653 = (0xc * extract<7:0>(v8932))
  t654 = (0xd * extract<7:0>(v8932))
  t655 = (0xe * extract<7:0>(v8932))
  t656 = (0xf * extract<7:0>(v8932))
  t657 = (0x10 * extract<7:0>(v8932))
  t658 = (0x11 * extract<7:0>(v8932))
  t659 = (0x12 * extract<7:0>(v8932))
  t660 = (0x13 * extract<7:0>(v8932))
  t661 = (0x14 * extract<7:0>(v8932))
  t662 = (0x15 * extract<7:0>(v8932))
  t663 = (0x16 * extract<7:0>(v8932))
  t664 = (0x17 * extract<7:0>(v8932))
  t665 = (0x18 * extract<7:0>(v8932))
  t666 = (0x19 * extract<7:0>(v8932))
  t667 = (0x1a * extract<7:0>(v8932))
  t668 = (0x1b * extract<7:0>(v8932))
  t669 = (0x1c * extract<7:0>(v8932))
  t670 = (0x1d * extract<7:0>(v8932))
  t671 = (0x1e * extract<7:0>(v8932))
  t672 = (0x1f * extract<7:0>(v8932))
  t673 = (0x20 * extract<7:0>(v8932))
  t674 = (0x21 * extract<7:0>(v8932))
  t675 = (0x22 * extract<7:0>(v8932))
  t676 = (0x23 * extract<7:0>(v8932))
  t677 = (0x24 * extract<7:0>(v8932))
  t678 = (0x25 * extract<7:0>(v8932))
  t679 = (0x26 * extract<7:0>(v8932))
  t680 = (0x27 * extract<7:0>(v8932))
  t681 = (0x28 * extract<7:0>(v8932))
  t682 = (0x29 * extract<7:0>(v8932))
  t683 = (0x2a * extract<7:0>(v8932))
  t684 = (0x2b * extract<7:0>(v8932))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ad7025: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14010b310: mov rbp, rsp
    rbp = v2770;

    // 0x14010b31a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14010b322: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14010b36c: mov rcx, r10
    rcx = v2865;

    // 0x14010b382: imul rdx, rsi
    rdx = v2887;

    // 0x14010b3ce: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14010b3d6: add rdx, rsi
    rdx = t1;

    // 0x14010b3f3: mov r14, rsi
    r14 = v3013;

    // 0x14010b3fa: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14010b405: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14010b411: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14010b41d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14010b426: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14010b435: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14010b444: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14010b450: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14010b45f: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14010b47d: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14010b489: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14010b4b7: mov rax, rsi
    rax = v3206;

    // 0x14010b4c5: mov rdi, rax
    rdi = v3221;

    // 0x14010b4eb: shr r11d, 0x1f
    r11 = t2;

    // 0x14010b4f3: imul r9, r11
    r9 = t3;

    // 0x14010b4f7: add rdi, r9
    rdi = t4;

    // 0x14010b50a: mov rcx, rsi
    rcx = v3326;

    // 0x14010b51d: imul rdi, r14
    rdi = v3309;

    // 0x14010b536: mov r12, rdx
    r12 = v3358;

    // 0x14010b539: xor r12, r9
    r12 = v3360;

    // 0x14010b540: mov rcx, r12
    rcx = v3382;

    // 0x14010b547: mov r14, r12
    r14 = v3382;

    // 0x14010b54e: shr r14, cl
    r14 = v3397;

    // 0x14010b55b: mov rdi, rdx
    rdi = v3358;

    // 0x14010b55e: xor rdi, r13
    rdi = v3411;

    // 0x14010b565: mov rcx, rdi
    rcx = v3422;

    // 0x14010b56c: mov rax, rdi
    rax = v3422;

    // 0x14010b59e: mov r14, rdx
    r14 = v3358;

    // 0x14010b5a1: xor r14, rdi
    r14 = v3489;

    // 0x14010b5a8: mov rcx, r14
    rcx = v3500;

    // 0x14010b5af: mov r12, r14
    r12 = v3500;

    // 0x14010b5da: mov r12, rdx
    r12 = v3358;

    // 0x14010b5dd: xor r12, rdi
    r12 = v3556;

    // 0x14010b5e4: mov rcx, r12
    rcx = v3567;

    // 0x14010b5eb: mov r13, r12
    r13 = v3567;

    // 0x14010b615: mov rax, rdx
    rax = v3358;

    // 0x14010b61c: mov rdi, rdx
    rdi = v3358;

    // 0x14010b676: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3080;

    // 0x14010b6a6: or al, byte ptr [rbp - 0x18]
    rax = t5;

    // 0x14010b6a9: movzx r13d, al
    r13 = t6;

    // 0x14010b6ad: imul rbx, r13
    rbx = t7;

    // 0x14010b6b1: add r12, rbx
    r12 = t8;

    // 0x14010b6f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3013;

    // 0x14010b6f5: imul r12, rdx
    r12 = v3878;

    // 0x14010b701: imul rcx, qword ptr [rbp - 8]
    rcx = v3905;

    // 0x14010b719: imul r8, r13
    r8 = t9;

    // 0x14010b71d: add rcx, r8
    rcx = t10;

    // 0x14010b720: imul rcx, rdx
    rcx = v4001;

    // 0x14010b735: mov r11, qword ptr [rbp - 0x20]
    r11 = v3221;

    // 0x14010b739: mov rax, r11
    rax = v4024;

    // 0x14010b749: mov r10, rcx
    r10 = v4013;

    // 0x14010b74c: mov rsi, rcx
    rsi = v4013;

    // 0x14010b74f: xor r10, r9
    r10 = v4036;

    // 0x14010b756: mov rcx, r10
    rcx = v4049;

    // 0x14010b75d: mov r8, r10
    r8 = v4049;

    // 0x14010b785: mov r9, rsi
    r9 = v4040;

    // 0x14010b788: xor r9, rax
    r9 = v4099;

    // 0x14010b78f: mov rcx, r9
    rcx = v4110;

    // 0x14010b796: mov r10, r9
    r10 = v4110;

    // 0x14010b7da: mov r8, rsi
    r8 = v4040;

    // 0x14010b7e1: xor r8, rax
    r8 = v4195;

    // 0x14010b7e8: mov rcx, r8
    rcx = v4217;

    // 0x14010b7ef: mov r14, r8
    r14 = v4217;

    // 0x14010b81f: or rax, r9
    rax = v4175;

    // 0x14010b830: mov r9, rsi
    r9 = v4040;

    // 0x14010b833: xor r9, rax
    r9 = v4309;

    // 0x14010b83a: mov rcx, r9
    rcx = v4320;

    // 0x14010b841: mov r14, r9
    r14 = v4320;

    // 0x14010b888: imul rbx, r12
    rbx = v4080;

    // 0x14010b8ac: imul rdx, r13
    rdx = t11;

    // 0x14010b8ba: add rsi, rdx
    rsi = t12;

    // 0x14010b8bd: mov r8, qword ptr [rbp - 8]
    r8 = v2852;

    // 0x14010b8c1: imul rcx, r8
    rcx = v4435;

    // 0x14010b8cb: add rsi, rax
    rsi = t13;

    // 0x14010b8d5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3013;

    // 0x14010b8d9: imul rsi, rbx
    rsi = v4506;

    // 0x14010b8dd: add rdi, rsi
    rdi = t14;

    // 0x14010b911: imul rdx, r8
    rdx = v4583;

    // 0x14010b915: mov rdi, r8
    rdi = v4484;

    // 0x14010b94f: mov r11, rcx
    r11 = v4650;

    // 0x14010b95c: mov r9, qword ptr [rbp - 0x58]
    r9 = v3106;

    // 0x14010b960: mov rsi, r9
    rsi = v4662;

    // 0x14010b963: xor rsi, rax
    rsi = v4660;

    // 0x14010b96a: mov rcx, rsi
    rcx = v4673;

    // 0x14010b971: mov rdx, rsi
    rdx = v4673;

    // 0x14010b978: shr rdx, cl
    rdx = v4688;

    // 0x14010b97b: imul r8, rbx
    r8 = v4624;

    // 0x14010b99a: mov r8, r9
    r8 = v4662;

    // 0x14010b99d: xor r8, rax
    r8 = v4736;

    // 0x14010b9a4: mov rcx, r8
    rcx = v4747;

    // 0x14010b9ab: mov rbx, r8
    rbx = v4747;

    // 0x14010b9bf: mov r14, r9
    r14 = v4662;

    // 0x14010b9c2: xor r9, rsi
    r9 = v4776;

    // 0x14010b9c9: mov rcx, r9
    rcx = v4787;

    // 0x14010b9d0: mov r11, r9
    r11 = v4787;

    // 0x14010ba22: mov r9, r14
    r9 = v4778;

    // 0x14010ba25: xor r9, rsi
    r9 = v4902;

    // 0x14010ba2c: mov rcx, r9
    rcx = v4913;

    // 0x14010ba33: mov r11, r9
    r11 = v4913;

    // 0x14010ba70: mov r8, r14
    r8 = v4778;

    // 0x14010ba73: xor r8, rsi
    r8 = v5005;

    // 0x14010ba7a: mov rcx, r8
    rcx = v5016;

    // 0x14010ba81: mov r9, r8
    r9 = v5016;

    // 0x14010bac2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4040;

    // 0x14010bac6: xor rsi, rdx
    rsi = v5104;

    // 0x14010bacd: mov rcx, rsi
    rcx = v5115;

    // 0x14010bad4: mov r8, rsi
    r8 = v5115;

    // 0x14010bb09: sub rdx, rax
    rdx = v5197;

    // 0x14010bb13: imul rdx, rcx
    rdx = v5199;

    // 0x14010bb17: add rdx, rax
    rdx = v5220;

    // 0x14010bb1a: mov rax, r8
    rax = v5155;

    // 0x14010bb37: mov r14, qword ptr [rbp - 0x48]
    r14 = v3067;

    // 0x14010bb3b: mov rax, r14
    rax = v5254;

    // 0x14010bb3e: xor rax, r8
    rax = t15;

    // 0x14010bb41: imul rax, r8
    rax = t16;

    // 0x14010bb45: mov rcx, rax
    rcx = v5265;

    // 0x14010bb48: shr rcx, 0x3c
    rcx = t17;

    // 0x14010bb4c: mov r11, rax
    r11 = v5265;

    // 0x14010bb4f: shr r11, 0x20
    r11 = t18;

    // 0x14010bb53: shr r11, cl
    r11 = t19;

    // 0x14010bb56: xor r11, rax
    r11 = t20;

    // 0x14010bb63: mov r9, r14
    r9 = v5254;

    // 0x14010bb66: xor r9, rsi
    r9 = t21;

    // 0x14010bb69: imul r9, rsi
    r9 = t22;

    // 0x14010bb6d: mov rcx, r9
    rcx = v5312;

    // 0x14010bb70: shr rcx, 0x3c
    rcx = t23;

    // 0x14010bb74: mov rax, r9
    rax = v5312;

    // 0x14010bb77: shr rax, 0x20
    rax = t24;

    // 0x14010bb7b: shr rax, cl
    rax = t25;

    // 0x14010bb7e: imul r11, r8
    r11 = t26;

    // 0x14010bb82: xor rax, r9
    rax = t27;

    // 0x14010bb85: imul rax, rsi
    rax = t28;

    // 0x14010bb89: xor r11, rax
    r11 = t29;

    // 0x14010bb96: mov r8, r14
    r8 = v5254;

    // 0x14010bb99: xor r8, rsi
    r8 = t30;

    // 0x14010bb9c: imul r8, rsi
    r8 = t31;

    // 0x14010bba0: mov rcx, r8
    rcx = v5374;

    // 0x14010bba3: shr rcx, 0x3c
    rcx = t32;

    // 0x14010bba7: mov r9, r8
    r9 = v5374;

    // 0x14010bbaa: shr r9, 0x20
    r9 = t33;

    // 0x14010bbae: shr r9, cl
    r9 = t34;

    // 0x14010bbbb: xor rcx, r11
    rcx = t35;

    // 0x14010bbbe: xor r9, r8
    r9 = t36;

    // 0x14010bbc1: imul r9, rsi
    r9 = t37;

    // 0x14010bbc5: xor r9, rax
    r9 = t38;

    // 0x14010bbd2: xor r8, r9
    r8 = t39;

    // 0x14010bbd5: or r8, rcx
    r8 = t40;

    // 0x14010bbe2: mov r9, r14
    r9 = v5254;

    // 0x14010bbe5: xor r9, rsi
    r9 = t41;

    // 0x14010bbe8: imul r9, rsi
    r9 = t42;

    // 0x14010bbec: mov rcx, r9
    rcx = v5457;

    // 0x14010bbef: shr rcx, 0x3c
    rcx = t43;

    // 0x14010bbf3: mov r11, r9
    r11 = v5457;

    // 0x14010bbf6: shr r11, 0x20
    r11 = t44;

    // 0x14010bbfa: shr r11, cl
    r11 = t45;

    // 0x14010bbfd: xor r11, r9
    r11 = t46;

    // 0x14010bc00: imul r11, rsi
    r11 = t47;

    // 0x14010bc04: xor r11, rax
    r11 = t48;

    // 0x14010bc11: xor rcx, r11
    rcx = t49;

    // 0x14010bc14: mov rsi, rdi
    rsi = v4595;

    // 0x14010bc21: imul r10, r12
    r10 = v5244;

    // 0x14010bc25: or rcx, r8
    rcx = t50;

    // 0x14010bc2d: sete cl
    rcx = t51;

    // 0x14010bc30: and ecx, esi
    rcx = t52;

    // 0x14010bc32: mov r9, rcx
    r9 = v5549;

    // 0x14010bc43: mov r8, r14
    r8 = v5254;

    // 0x14010bc46: xor r8, rsi
    r8 = t53;

    // 0x14010bc49: imul r8, rsi
    r8 = t54;

    // 0x14010bc4d: mov rcx, r8
    rcx = v5580;

    // 0x14010bc50: shr rcx, 0x3c
    rcx = t55;

    // 0x14010bc54: mov rdi, r8
    rdi = v5580;

    // 0x14010bc57: shr rdi, 0x20
    rdi = t56;

    // 0x14010bc5b: shr rdi, cl
    rdi = t57;

    // 0x14010bc5e: xor rdi, r8
    rdi = t58;

    // 0x14010bc61: imul rdi, rsi
    rdi = t59;

    // 0x14010bc65: xor rdi, rax
    rdi = t60;

    // 0x14010bc72: mov rax, rdi
    rax = v5620;

    // 0x14010bc75: sub rax, r10
    rax = t61;

    // 0x14010bc82: add rdx, rax
    rdx = t62;

    // 0x14010bc85: imul rdx, r9
    rdx = t63;

    // 0x14010bc89: add rdx, r10
    rdx = t64;

    // 0x14010bc8c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3013;

    // 0x14010bc92: and al, byte ptr [rbp - 0x18]
    rax = t65;

    // 0x14010bc9f: mov r14, qword ptr [rbp - 0x10]
    r14 = v3954;

    // 0x14010bca3: mov rsi, r14
    rsi = v5691;

    // 0x14010bca6: xor rsi, r8
    rsi = v5689;

    // 0x14010bcad: mov rcx, rsi
    rcx = v5702;

    // 0x14010bcb4: mov r10, rsi
    r10 = v5702;

    // 0x14010bccb: mov r11, r14
    r11 = v5691;

    // 0x14010bcce: xor r11, r9
    r11 = v5738;

    // 0x14010bcd5: mov rcx, r11
    rcx = v5749;

    // 0x14010bcdc: mov rsi, r11
    rsi = v5749;

    // 0x14010bcfe: mov r9, r14
    r9 = v5691;

    // 0x14010bd01: xor r9, r8
    r9 = v5800;

    // 0x14010bd08: mov rcx, r9
    rcx = v5811;

    // 0x14010bd0f: mov r11, r9
    r11 = v5811;

    // 0x14010bd4a: mov r10, r14
    r10 = v5691;

    // 0x14010bd4d: xor r10, r9
    r10 = v5883;

    // 0x14010bd54: mov rcx, r10
    rcx = v5894;

    // 0x14010bd5b: mov r11, r10
    r11 = v5894;

    // 0x14010bd7c: mov r9, rdi
    r9 = v5678;

    // 0x14010bd96: sub rcx, rdx
    rcx = t66;

    // 0x14010bda0: imul rcx, rdi
    rcx = v5974;

    // 0x14010bdac: movzx eax, al
    rax = t67;

    // 0x14010bdaf: and eax, ebx
    rax = t68;

    // 0x14010bdb1: mov rdi, rax
    rdi = v6020;

    // 0x14010bdbb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3844;

    // 0x14010bdcc: sub rsi, rdx
    rsi = t69;

    // 0x14010bdcf: sub rsi, rcx
    rsi = t70;

    // 0x14010bdd2: add rdx, qword ptr [rbp - 0xd0]
    rdx = t71;

    // 0x14010bdd9: add rdx, rcx
    rdx = t72;

    // 0x14010bde6: add rax, rdx
    rax = t73;

    // 0x14010bdf4: or r12, rdi
    r12 = v6027;

    // 0x14010bdf7: imul rsi, r12
    rsi = t74;

    // 0x14010bdfb: add rax, rsi
    rax = t75;

    // 0x14010be0c: mov rax, qword ptr [rbp - 0x120]
    rax = v3041;

    // 0x14010be13: imul rdx, rax
    rdx = t76;

    // 0x14010be17: mov r9, qword ptr [rbp - 0x128]
    r9 = v2936;

    // 0x14010be1e: sub rax, r9
    rax = t77;

    // 0x14010be2b: lea r8, [rax + rdi]
    r8 = t78;

    // 0x14010be33: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2977;

    // 0x14010be3a: sub rcx, r8
    rcx = v6162;

    // 0x14010be3d: mov r13, qword ptr [rbp - 0x20]
    r13 = v5207;

    // 0x14010be41: imul rcx, r13
    rcx = v6164;

    // 0x14010be45: mov r11, qword ptr [rbp - 0x90]
    r11 = v2956;

    // 0x14010be4c: add rdx, r11
    rdx = t79;

    // 0x14010be4f: sub rdx, r8
    rdx = v6180;

    // 0x14010be52: sub rdx, rcx
    rdx = t80;

    // 0x14010be55: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5515;

    // 0x14010be5c: imul rdx, rbx
    rdx = v6196;

    // 0x14010be60: lea rsi, [r8 + rcx]
    rsi = v6174;

    // 0x14010be64: mov r10, rcx
    r10 = v6174;

    // 0x14010be67: sub rax, rsi
    rax = t81;

    // 0x14010be6a: sub rax, rdx
    rax = t82;

    // 0x14010be6d: add rax, rdi
    rax = t83;

    // 0x14010be74: mov r15, r14
    r15 = v5691;

    // 0x14010be77: mov rdi, r14
    rdi = v5691;

    // 0x14010be7d: add rdi, r11
    rdi = v6178;

    // 0x14010be80: sub rdi, r8
    rdi = v6251;

    // 0x14010be83: sub rdi, r10
    rdi = t84;

    // 0x14010be86: mov r8, r9
    r8 = v6144;

    // 0x14010be89: add r8, rsi
    r8 = t85;

    // 0x14010be8c: sub rdi, rdx
    rdi = t86;

    // 0x14010be8f: add r8, rdx
    r8 = t87;

    // 0x14010be92: mov rcx, rax
    rcx = v6230;

    // 0x14010be95: mov r11, qword ptr [rbp - 8]
    r11 = v5549;

    // 0x14010be99: imul rcx, r11
    rcx = t88;

    // 0x14010be9d: sub rdi, rcx
    rdi = t89;

    // 0x14010bea0: sub rax, rcx
    rax = t90;

    // 0x14010bea3: add r8, rcx
    r8 = t91;

    // 0x14010bea6: mov r14, qword ptr [rbp - 0x18]
    r14 = v5982;

    // 0x14010beaa: imul rdi, r14
    rdi = v6309;

    // 0x14010beae: sub rax, rdi
    rax = t92;

    // 0x14010beb1: add r8, rdi
    r8 = t93;

    // 0x14010bebe: add rcx, r8
    rcx = t94;

    // 0x14010bec5: imul rax, r12
    rax = t95;

    // 0x14010bec9: add rcx, rax
    rcx = t96;

    // 0x14010bed3: mov rax, qword ptr [rbp - 0x70]
    rax = v4889;

    // 0x14010bed7: or rax, r13
    rax = v6399;

    // 0x14010beda: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5080;

    // 0x14010befa: mov r8, qword ptr [rbp - 0x98]
    r8 = v3054;

    // 0x14010bf01: imul rdi, r8
    rdi = t97;

    // 0x14010bf05: imul rcx, r8
    rcx = v6439;

    // 0x14010bf13: mov rsi, rcx
    rsi = v6445;

    // 0x14010bf16: imul rsi, rax
    rsi = t98;

    // 0x14010bf1a: add rsi, rdi
    rsi = t99;

    // 0x14010bf1d: imul rcx, rdx
    rcx = t100;

    // 0x14010bf2b: imul rdi, r8
    rdi = t101;

    // 0x14010bf2f: mov r10, r8
    r10 = v6439;

    // 0x14010bf32: imul r10, rax
    r10 = t102;

    // 0x14010bf39: imul rax, r8
    rax = t103;

    // 0x14010bf3d: add rax, qword ptr [rbp - 0x40]
    rax = t104;

    // 0x14010bf41: add rdi, rcx
    rdi = t105;

    // 0x14010bf44: imul rdi, rbx
    rdi = v6500;

    // 0x14010bf48: sub rcx, rdi
    rcx = t106;

    // 0x14010bf4b: add r10, rcx
    r10 = t107;

    // 0x14010bf4e: add rax, rcx
    rax = t108;

    // 0x14010bf51: add rdi, rsi
    rdi = t109;

    // 0x14010bf54: mov rcx, r10
    rcx = v6520;

    // 0x14010bf57: imul rcx, r11
    rcx = t110;

    // 0x14010bf5b: sub rax, rcx
    rax = t111;

    // 0x14010bf5e: sub r10, rcx
    r10 = t112;

    // 0x14010bf61: add rdi, rcx
    rdi = t113;

    // 0x14010bf64: imul rax, r14
    rax = v6550;

    // 0x14010bf68: sub r10, rax
    r10 = t114;

    // 0x14010bf6b: add rdi, rax
    rdi = t115;

    // 0x14010bf6e: imul r10, r12
    r10 = t116;

    // 0x14010bf72: add rdi, r10
    rdi = t117;

    // 0x14010bf75: mov rax, qword ptr [rbp - 0xf0]
    rax = v4280;

    // 0x14010bf7c: or rax, qword ptr [rbp - 0xe8]
    rax = v4391;

    // 0x14010bf83: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2822;

    // 0x14010bf87: or rcx, r11
    rcx = v6303;

    // 0x14010bf8a: or rcx, qword ptr [rbp - 0x100]
    rcx = v6617;

    // 0x14010bf91: or rcx, rax
    rcx = v6624;

    // 0x14010bfa1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3067;

    // 0x14010bfa5: imul rax, rbx
    rax = t118;

    // 0x14010bfa9: imul rcx, rbx
    rcx = t119;

    // 0x14010bfbb: mov rdx, rcx
    rdx = v6653;

    // 0x14010bfbe: imul rdx, rsi
    rdx = t120;

    // 0x14010bfc2: add rdx, rax
    rdx = t121;

    // 0x14010bfc9: mov rax, r15
    rax = v6240;

    // 0x14010bfce: or ecx, ebx
    rcx = t122;

    // 0x14010bfd0: lea r10d, [r15 + rbx]
    r10 = t123;

    // 0x14010bfd4: mov r11, r15
    r11 = v6240;

    // 0x14010bfd7: mov eax, r10d
    rax = t123;

    // 0x14010bfe1: imul r8, rbx
    r8 = t124;

    // 0x14010bfe5: mov edx, ebx
    rdx = t125;

    // 0x14010bfec: and edx, ecx
    rdx = t126;

    // 0x14010bfee: and eax, ecx
    rax = t127;

    // 0x14010bffd: mov rsi, rbx
    rsi = v6647;

    // 0x14010c000: mov r15, rbx
    r15 = v6647;

    // 0x14010c003: shr rsi, 0x19
    rsi = t128;

    // 0x14010c007: mov r13d, esi
    r13 = t129;

    // 0x14010c00a: and r13d, r9d
    r13 = t130;

    // 0x14010c00d: lea r12d, [r11 + rsi]
    r12 = t131;

    // 0x14010c011: or esi, r11d
    rsi = t132;

    // 0x14010c022: seta bl
    rbx = t133;

    // 0x14010c025: add r12d, r14d
    r12 = t131;

    // 0x14010c028: mov ecx, r12d
    rcx = t131;

    // 0x14010c02b: and ecx, r9d
    rcx = t134;

    // 0x14010c031: sub r12d, ebx
    r12 = t135;

    // 0x14010c034: and r9d, r12d
    r9 = t136;

    // 0x14010c037: shl r12, 0x19
    r12 = t137;

    // 0x14010c03b: or r10, r12
    r10 = v6875;

    // 0x14010c03e: mov rax, qword ptr [rbp - 0x10]
    rax = v3954;

    // 0x14010c04a: mov r12, r15
    r12 = v6767;

    // 0x14010c04d: shr r12, 0x32
    r12 = t138;

    // 0x14010c051: or eax, r12d
    rax = t139;

    // 0x14010c06c: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4536;

    // 0x14010c073: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4706;

    // 0x14010c09b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x14010c0a2: mov r9, qword ptr [rbp - 0x30]
    r9 = v6117;

    // 0x14010c0a9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6380;

    // 0x14010c0b8: mov rdi, rcx
    rdi = v7020;

    // 0x14010c0bb: seta al
    rax = t140;

    // 0x14010c0be: add esi, ebx
    rsi = t141;

    // 0x14010c0c0: neg esi
    rsi = t142;

    // 0x14010c0ca: sete cl
    rcx = t143;

    // 0x14010c0cd: and ecx, ebx
    rcx = t144;

    // 0x14010c0cf: or ecx, eax
    rcx = t145;

    // 0x14010c0d1: add ecx, dword ptr [rbp - 0x98]
    rcx = t146;

    // 0x14010c0d7: mov rax, qword ptr [rbp - 0x10]
    rax = v6891;

    // 0x14010c0db: add eax, r12d
    rax = t147;

    // 0x14010c0de: add eax, r13d
    rax = t147;

    // 0x14010c0e1: sub eax, ecx
    rax = t148;

    // 0x14010c0ed: and rdx, r10
    rdx = t149;

    // 0x14010c0f0: shl rax, 0x32
    rax = t150;

    // 0x14010c0f4: or rdx, rax
    rdx = t151;

    // 0x14010c0f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6653;

    // 0x14010c105: imul rcx, rax
    rcx = t152;

    // 0x14010c109: mov rax, qword ptr [rbp - 0x48]
    rax = v3067;

    // 0x14010c117: imul rax, rsi
    rax = t153;

    // 0x14010c11b: add r8, rdx
    r8 = t154;

    // 0x14010c11e: add r8, rcx
    r8 = t155;

    // 0x14010c121: add rax, rcx
    rax = t156;

    // 0x14010c124: mov r9, qword ptr [rbp - 0x18]
    r9 = v5982;

    // 0x14010c128: imul r8, r9
    r8 = v7197;

    // 0x14010c12c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6676;

    // 0x14010c130: add rcx, r8
    rcx = t157;

    // 0x14010c133: sub rax, r8
    rax = t158;

    // 0x14010c136: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6106;

    // 0x14010c13a: imul rax, rbx
    rax = t159;

    // 0x14010c13e: add rax, rcx
    rax = t160;

    // 0x14010c141: mov r10, rdi
    r10 = v7059;

    // 0x14010c156: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3093;

    // 0x14010c15d: imul rsi, r8
    rsi = t161;

    // 0x14010c161: mov r11, qword ptr [rbp - 0x90]
    r11 = v6417;

    // 0x14010c168: or r11, qword ptr [rbp - 8]
    r11 = t162;

    // 0x14010c16c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5515;

    // 0x14010c173: or r11, r13
    r11 = t163;

    // 0x14010c176: imul r11, r8
    r11 = t164;

    // 0x14010c184: mov rax, r11
    rax = v7292;

    // 0x14010c187: imul rax, rdi
    rax = t165;

    // 0x14010c18b: add rax, rsi
    rax = t166;

    // 0x14010c18e: imul r11, rcx
    r11 = t167;

    // 0x14010c196: imul rcx, r8
    rcx = t168;

    // 0x14010c19a: add rcx, rdx
    rcx = t169;

    // 0x14010c19d: imul r8, rdi
    r8 = t170;

    // 0x14010c1a1: add rcx, r11
    rcx = t171;

    // 0x14010c1a4: add r8, r11
    r8 = t172;

    // 0x14010c1a7: imul rcx, r9
    rcx = v7334;

    // 0x14010c1ab: add rax, rcx
    rax = t173;

    // 0x14010c1ae: sub r8, rcx
    r8 = t174;

    // 0x14010c1b1: imul r8, rbx
    r8 = t175;

    // 0x14010c1b5: add r8, rax
    r8 = t176;

    // 0x14010c1c9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2794;

    // 0x14010c256: mov rax, qword ptr [rbp - 0x58]
    rax = v3106;

    // 0x14010c261: mov r9, rax
    r9 = v7558;

    // 0x14010c264: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3171;

    // 0x14010c268: sub rsi, r10
    rsi = t177;

    // 0x14010c26f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5097;

    // 0x14010c27a: mov rbx, rsi
    rbx = v7591;

    // 0x14010c299: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5207;

    // 0x14010c29d: or r8, rsi
    r8 = v7609;

    // 0x14010c2a0: mov r11, r9
    r11 = v7566;

    // 0x14010c2a3: imul r9, r8
    r9 = v7566;

    // 0x14010c2b7: add rdx, rcx
    rdx = v7656;

    // 0x14010c2be: sub r11, rcx
    r11 = v7648;

    // 0x14010c2dc: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3119;

    // 0x14010c2e3: imul rdx, rdi
    rdx = t178;

    // 0x14010c2e7: lea r14, [rcx + rdi]
    r14 = t179;

    // 0x14010c2eb: imul r8, r14
    r8 = v7716;

    // 0x14010c2ef: add rdx, rcx
    rdx = t180;

    // 0x14010c2f2: sub rdx, r8
    rdx = t181;

    // 0x14010c2f5: imul rdx, r13
    rdx = v7730;

    // 0x14010c2f9: sub r14, r8
    r14 = t182;

    // 0x14010c2fc: sub r14, rdx
    r14 = t183;

    // 0x14010c2ff: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5982;

    // 0x14010c303: or rdi, rsi
    rdi = v7758;

    // 0x14010c30a: or rdi, qword ptr [rbp - 0x68]
    rdi = v7767;

    // 0x14010c312: mov r9, rbx
    r9 = v7595;

    // 0x14010c315: add r10, rbx
    r10 = v7543;

    // 0x14010c329: mov r12, qword ptr [rbp - 0x60]
    r12 = v4040;

    // 0x14010c334: mov rbx, r12
    rbx = v7817;

    // 0x14010c337: imul rbx, rsi
    rbx = v7825;

    // 0x14010c345: lea r10, [rbx + r11]
    r10 = v7827;

    // 0x14010c34d: add rbx, r9
    rbx = v7827;

    // 0x14010c350: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7570;

    // 0x14010c354: sub rsi, rbx
    rsi = t184;

    // 0x14010c357: sub rsi, r11
    rsi = v7874;

    // 0x14010c35e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4838;

    // 0x14010c365: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5155;

    // 0x14010c37c: imul r10, r13
    r10 = v7915;

    // 0x14010c388: mov r11, qword ptr [rbp - 0x118]
    r11 = v5620;

    // 0x14010c38f: sub r11, rsi
    r11 = t185;

    // 0x14010c39c: add r10, r11
    r10 = t186;

    // 0x14010c39f: mov r11, qword ptr [rbp - 8]
    r11 = v5549;

    // 0x14010c3a3: imul r10, r11
    r10 = t187;

    // 0x14010c3ab: add rsi, r10
    rsi = t188;

    // 0x14010c3b8: sub r10, rsi
    r10 = t189;

    // 0x14010c3c9: add rsi, rax
    rsi = v8006;

    // 0x14010c3cc: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8008;

    // 0x14010c3d5: or rdi, r11
    rdi = t190;

    // 0x14010c3d8: or rdi, r13
    rdi = t191;

    // 0x14010c3eb: imul rsi, r13
    rsi = v8055;

    // 0x14010c403: imul rsi, r11
    rsi = t192;

    // 0x14010c40b: sub rax, rsi
    rax = t193;

    // 0x14010c418: add r10, rax
    r10 = t194;

    // 0x14010c41b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5982;

    // 0x14010c41f: imul r10, rbx
    r10 = v8121;

    // 0x14010c423: sub rax, r10
    rax = t195;

    // 0x14010c430: add rsi, rax
    rsi = t196;

    // 0x14010c433: mov r9, r14
    r9 = v7750;

    // 0x14010c436: imul r9, r11
    r9 = t197;

    // 0x14010c43a: mov rax, r11
    rax = v7960;

    // 0x14010c43d: or rax, rbx
    rax = t198;

    // 0x14010c440: mov r13, qword ptr [rbp - 0x50]
    r13 = v6106;

    // 0x14010c444: or rdi, r13
    rdi = t199;

    // 0x14010c44f: mov r11, qword ptr [rbp - 0x28]
    r11 = v7882;

    // 0x14010c453: sub r11, r12
    r11 = v8189;

    // 0x14010c456: imul r11, r13
    r11 = t200;

    // 0x14010c45e: mov r11, qword ptr [rbp - 0x10]
    r11 = v7987;

    // 0x14010c462: imul r11, r13
    r11 = t201;

    // 0x14010c46a: imul rsi, r13
    rsi = t202;

    // 0x14010c472: or r13, rax
    r13 = t203;

    // 0x14010c47a: add r13, qword ptr [rbp - 0x58]
    r13 = v7660;

    // 0x14010c47e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x14010c48c: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3132;

    // 0x14010c493: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7478;

    // 0x14010c49a: sub r13, rbx
    r13 = t204;

    // 0x14010c4a7: add rax, r13
    rax = t205;

    // 0x14010c4aa: mov r13, qword ptr [rbp - 0x108]
    r13 = v6093;

    // 0x14010c4b5: or r13, qword ptr [rbp - 0x18]
    r13 = v5982;

    // 0x14010c4b9: add rcx, qword ptr [rbp - 0x138]
    rcx = v7700;

    // 0x14010c4c0: sub rcx, r8
    rcx = t206;

    // 0x14010c4c3: sub rcx, r9
    rcx = t207;

    // 0x14010c4c6: sub rcx, rdx
    rcx = t208;

    // 0x14010c4c9: imul rcx, r13
    rcx = v8337;

    // 0x14010c4cd: add r8, qword ptr [rbp - 0x48]
    r8 = t209;

    // 0x14010c4d1: add r8, rdx
    r8 = t210;

    // 0x14010c4d4: sub r14, r9
    r14 = t211;

    // 0x14010c4d7: add r8, r9
    r8 = t212;

    // 0x14010c4da: sub r14, rcx
    r14 = t213;

    // 0x14010c4dd: add r8, rcx
    r8 = t214;

    // 0x14010c4e0: mov r13, qword ptr [rbp - 0x110]
    r13 = v6020;

    // 0x14010c4e7: imul r14, r13
    r14 = t215;

    // 0x14010c4eb: add r8, r14
    r8 = t216;

    // 0x14010c4f5: mov cl, byte ptr [rbp - 0x80]
    rcx = t217;

    // 0x14010c4f8: xor cl, 0x17
    rcx = t218;

    // 0x14010c4fb: add cl, 0xaf
    rcx = t219;

    // 0x14010c4fe: mov edx, ecx
    rdx = t220;

    // 0x14010c500: mov rcx, rbx
    rcx = v8278;

    // 0x14010c503: and rcx, 0xffffffffffffff00
    rcx = t221;

    // 0x14010c50d: or rdx, rcx
    rdx = t222;

    // 0x14010c51a: imul rcx, rdx
    rcx = t223;

    // 0x14010c51e: sub rcx, rbx
    rcx = t224;

    // 0x14010c521: sub rcx, rax
    rcx = v8466;

    // 0x14010c524: imul rcx, r13
    rcx = t225;

    // 0x14010c528: add rcx, rax
    rcx = v8482;

    // 0x14010c52b: add rcx, rbx
    rcx = t226;

    // 0x14010c53f: imul rax, rdi
    rax = t227;

    // 0x14010c54d: add rcx, rax
    rcx = t228;

    // 0x14010c55f: mov rax, qword ptr [rbp - 0xa8]
    rax = v7790;

    // 0x14010c56a: add rax, r12
    rax = v8185;

    // 0x14010c56d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8199;

    // 0x14010c571: add rcx, rax
    rcx = v8562;

    // 0x14010c57b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4838;

    // 0x14010c58d: add rax, qword ptr [rbp - 0x70]
    rax = t229;

    // 0x14010c591: mov rcx, rax
    rcx = v8601;

    // 0x14010c59e: add rax, rcx
    rax = t230;

    // 0x14010c5a1: add rax, qword ptr [rbp - 0x10]
    rax = t231;

    // 0x14010c5ac: add r15, qword ptr [rbp - 0xb0]
    r15 = v3080;

    // 0x14010c5bb: add r15, qword ptr [rbp - 0x60]
    r15 = t232;

    // 0x14010c5bf: add r15, r10
    r15 = t233;

    // 0x14010c5c2: add r15, qword ptr [rbp - 8]
    r15 = t234;

    // 0x14010c5d0: add rax, r15
    rax = t235;

    // 0x14010c5d3: add rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x14010c5d7: mov r12, r11
    r12 = v8265;

    // 0x14010c5e1: pop rbp
    rbp = v2057;

    // 0x140411f8b: mov rsp, r12
    rsp = v8706;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7035;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6598;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7243;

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
    r9 = v7374;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8257;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8403;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8494;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8529;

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
    rdx = v8564;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8740;

    // 0x14014ff7b: mov rax, rcx
    rax = v8734;

    // 0x14014ff88: mov r10, rsi
    r10 = v8868;

    // 0x14014ff8b: imul r10, r8
    r10 = t237;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8876;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t238;

    // 0x14014ff96: mov rcx, r10
    rcx = v8876;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t239;

    // 0x14014ff9d: shr rbx, cl
    rbx = t240;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8790;

    // 0x14014ffa3: xor rbx, r10
    rbx = t241;

    // 0x14014ffa6: imul rbx, r8
    rbx = t242;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t243;

    // 0x14014ffad: shl rax, 0x30
    rax = t244;

    // 0x14014ffb1: or rax, r9
    rax = t245;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t246;

    // 0x14014ffc9: neg rcx
    rcx = t247;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t248;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t249;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t250;

    // 0x14014fff8: imul rdx, rbx
    rdx = t251;

    // 0x140150003: sub r9, rdx
    r9 = t252;

    // 0x140150006: mov rdx, rax
    rdx = v8932;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x1403f1502: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ad7036: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ad7047: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14010b30f: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14010b343: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57669460afdd811f;

    // 0x14010b34a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x14010b35a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57669460afdd8120;

    // 0x14010b361: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x14010b3b3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xc3;
    *(uint8_t*)0x7fff001fed0e = 0xc3;
    *(uint8_t*)0x7fff001fed0d = 0xb0;
    *(uint8_t*)0x7fff001fed0c = 0xa1;
    *(uint8_t*)0x7fff001fed0b = 0xdc;
    *(uint8_t*)0x7fff001fed0a = 0x37;
    *(uint8_t*)0x7fff001fed09 = 0x39;
    *(uint64_t*)0x7fff001fed08 = v2936;

    // 0x14010b3c7: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2956;

    // 0x14010b3d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t337;
    *(uint8_t*)0x7fff001fedae = t338;
    *(uint8_t*)0x7fff001fedad = t339;
    *(uint8_t*)0x7fff001fedac = t340;
    *(uint8_t*)0x7fff001fedab = t341;
    *(uint8_t*)0x7fff001fedaa = t342;
    *(uint8_t*)0x7fff001feda9 = t343;
    *(uint64_t*)0x7fff001feda8 = v2977;

    // 0x14010b3ec: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1b18c7a62ce17e04;

    // 0x14010b3f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3013;

    // 0x14010b3fe: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0x4a;
    *(uint8_t*)0x7fff001fed65 = 0x9d;
    *(uint8_t*)0x7fff001fed64 = 0xf3;
    *(uint8_t*)0x7fff001fed63 = 0x9c;
    *(uint8_t*)0x7fff001fed62 = 0xf1;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v3028;

    // 0x14010b40a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t344;
    *(uint8_t*)0x7fff001fed16 = t345;
    *(uint8_t*)0x7fff001fed15 = t346;
    *(uint8_t*)0x7fff001fed14 = t347;
    *(uint8_t*)0x7fff001fed13 = t348;
    *(uint8_t*)0x7fff001fed12 = t349;
    *(uint8_t*)0x7fff001fed11 = t350;
    *(uint64_t*)0x7fff001fed10 = v3041;

    // 0x14010b416: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t351;
    *(uint8_t*)0x7fff001fed9e = t352;
    *(uint8_t*)0x7fff001fed9d = t353;
    *(uint8_t*)0x7fff001fed9c = t354;
    *(uint8_t*)0x7fff001fed9b = t355;
    *(uint8_t*)0x7fff001fed9a = t356;
    *(uint8_t*)0x7fff001fed99 = t357;
    *(uint64_t*)0x7fff001fed98 = v3054;

    // 0x14010b422: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v3067;

    // 0x14010b42e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3080;

    // 0x14010b43d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v3093;

    // 0x14010b44c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3106;

    // 0x14010b458: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t372;
    *(uint8_t*)0x7fff001fecf6 = t373;
    *(uint8_t*)0x7fff001fecf5 = t374;
    *(uint8_t*)0x7fff001fecf4 = t375;
    *(uint8_t*)0x7fff001fecf3 = t376;
    *(uint8_t*)0x7fff001fecf2 = t377;
    *(uint8_t*)0x7fff001fecf1 = t378;
    *(uint64_t*)0x7fff001fecf0 = v3119;

    // 0x14010b467: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t379;
    *(uint8_t*)0x7fff001fecee = t380;
    *(uint8_t*)0x7fff001feced = t381;
    *(uint8_t*)0x7fff001fecec = t382;
    *(uint8_t*)0x7fff001feceb = t383;
    *(uint8_t*)0x7fff001fecea = t384;
    *(uint8_t*)0x7fff001fece9 = t385;
    *(uint64_t*)0x7fff001fece8 = v3132;

    // 0x14010b476: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3145;

    // 0x14010b485: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v3158;

    // 0x14010b491: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
    *(uint64_t*)0x7fff001fee08 = v3171;

    // 0x14010b49f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x1e;
    *(uint8_t*)0x7fff001fecd6 = 0x13;
    *(uint8_t*)0x7fff001fecd5 = 0xb9;
    *(uint8_t*)0x7fff001fecd4 = 0x9b;
    *(uint8_t*)0x7fff001fecd3 = 0xba;
    *(uint8_t*)0x7fff001fecd2 = 0xea;
    *(uint8_t*)0x7fff001fecd1 = 0x3f;
    *(uint64_t*)0x7fff001fecd0 = v2926;

    // 0x14010b4ba: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14010b4c1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3221;

    // 0x14010b4eb: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t400;

    // 0x14010b4ef: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t401;
    *(uint8_t*)0x7fff001fee1e = t402;
    *(uint8_t*)0x7fff001fee1d = t403;
    *(uint8_t*)0x7fff001fee1c = t404;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v3287;

    // 0x14010b52f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14010b627: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3358;

    // 0x14010b63a: cmp r9d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b648: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b6a0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3844;

    // 0x14010b6a9: movzx r13d, al
    *(bytes<0>*)<sym> = t408;

    // 0x14010b6fd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3954;

    // 0x14010b7c9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4182;

    // 0x14010b7dd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4040;

    // 0x14010b815: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4280;

    // 0x14010b864: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b86a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4391;

    // 0x14010b8e0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v4536;

    // 0x14010b982: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4706;

    // 0x14010b9eb: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xec;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0xa1;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x27;
    *(uint8_t*)0x7fff001fed72 = 0x67;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v4838;

    // 0x14010ba14: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4889;

    // 0x14010ba5a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4976;

    // 0x14010baa1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x581338d2ddfa285b;

    // 0x14010baa7: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5080;

    // 0x14010bae8: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xb;
    *(uint8_t*)0x7fff001fed06 = 0x20;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0x5;
    *(uint8_t*)0x7fff001fed03 = 0x14;
    *(uint8_t*)0x7fff001fed02 = 0xfc;
    *(uint8_t*)0x7fff001fed01 = 0x2b;
    *(uint64_t*)0x7fff001fed00 = v5155;

    // 0x14010baf3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5097;

    // 0x14010bb0f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5207;

    // 0x14010bc1a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5515;

    // 0x14010bc30: and ecx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14010bc35: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t417;
    *(uint8_t*)0x7fff001fee2e = t418;
    *(uint8_t*)0x7fff001fee2d = t419;
    *(uint8_t*)0x7fff001fee2c = t420;
    *(uint8_t*)0x7fff001fee2b = t421;
    *(uint8_t*)0x7fff001fee2a = t422;
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint64_t*)0x7fff001fee28 = v5549;

    // 0x14010bc68: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t424;
    *(uint8_t*)0x7fff001fed1e = t425;
    *(uint8_t*)0x7fff001fed1d = t426;
    *(uint8_t*)0x7fff001fed1c = t427;
    *(uint8_t*)0x7fff001fed1b = t428;
    *(uint8_t*)0x7fff001fed1a = t429;
    *(uint8_t*)0x7fff001fed19 = t430;
    *(uint64_t*)0x7fff001fed18 = v5620;

    // 0x14010bd82: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14010bd9c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5982;

    // 0x14010bdac: movzx eax, al
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x14010bdaf: and eax, ebx
    *(bytes<0>*)<sym> = t433;

    // 0x14010bdb4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t434;
    *(uint8_t*)0x7fff001fed26 = t435;
    *(uint8_t*)0x7fff001fed25 = t436;
    *(uint8_t*)0x7fff001fed24 = t437;
    *(uint8_t*)0x7fff001fed23 = t438;
    *(uint8_t*)0x7fff001fed22 = t439;
    *(uint8_t*)0x7fff001fed21 = t440;
    *(uint64_t*)0x7fff001fed20 = v6020;

    // 0x14010bded: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6093;

    // 0x14010bdfe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v6117;

    // 0x14010bec1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t438;
    *(uint8_t*)0x7fff001fede2 = t439;
    *(uint8_t*)0x7fff001fede1 = t440;
    *(uint64_t*)0x7fff001fede0 = v6106;

    // 0x14010becc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t452;
    *(uint8_t*)0x7fff001fedae = t453;
    *(uint8_t*)0x7fff001fedad = t454;
    *(uint8_t*)0x7fff001fedac = t455;
    *(uint8_t*)0x7fff001fedab = t456;
    *(uint8_t*)0x7fff001fedaa = t457;
    *(uint8_t*)0x7fff001feda9 = t458;
    *(uint64_t*)0x7fff001feda8 = v6380;

    // 0x14010bee5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6417;

    // 0x14010bfad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v6653;

    // 0x14010bfc5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t466;
    *(uint8_t*)0x7fff001fedf6 = t467;
    *(uint8_t*)0x7fff001fedf5 = t468;
    *(uint8_t*)0x7fff001fedf4 = t469;
    *(uint8_t*)0x7fff001fedf3 = t470;
    *(uint8_t*)0x7fff001fedf2 = t471;
    *(uint8_t*)0x7fff001fedf1 = t472;
    *(uint64_t*)0x7fff001fedf0 = v6676;

    // 0x14010bfce: or ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x14010bfd0: lea r10d, [r15 + rbx]
    *(bytes<0>*)<sym> = t473;

    // 0x14010bfe5: mov edx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x14010bfec: and edx, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x14010bfee: and eax, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x14010c007: mov r13d, esi
    *(bytes<0>*)<sym> = t476;

    // 0x14010c00a: and r13d, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x14010c00d: lea r12d, [r11 + rsi]
    *(bytes<0>*)<sym> = t476;

    // 0x14010c011: or esi, r11d
    *(bytes<0>*)<sym> = t476;

    // 0x14010c017: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c01f: cmp r10d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x14010c02b: and ecx, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x14010c031: sub r12d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x14010c034: and r9d, r12d
    *(bytes<0>*)<sym> = t481;

    // 0x14010c046: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6891;

    // 0x14010c051: or eax, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x14010c054: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t483;
    *(uint8_t*)0x7fff001fed9a = t484;
    *(uint8_t*)0x7fff001fed99 = t485;
    *(uint32_t*)0x7fff001fed98 = v6918;

    // 0x14010c05c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c07a: mov qword ptr [r13 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6954;

    // 0x14010c085: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c098: cmp r9d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x14010c0a6: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v7022;

    // 0x14010c0b0: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v7035;

    // 0x14010c0b4: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v6598;

    // 0x14010c0be: add esi, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x14010c0c0: neg esi
    *(bytes<0>*)<sym> = t509;

    // 0x14010c0c4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t510;

    // 0x14010c0cd: and ecx, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x14010c0cf: or ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14010c0d1: add ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t513;

    // 0x14010c0db: add eax, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x14010c0e1: sub eax, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x14010c144: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v7243;

    // 0x14010c1b8: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v7374;

    // 0x14010c207: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xa1;
    *(uint8_t*)0x7fff001fedee = 0xe4;
    *(uint8_t*)0x7fff001feded = 0xdd;
    *(uint8_t*)0x7fff001fedec = 0x9a;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0x2a;
    *(uint8_t*)0x7fff001fede9 = 0x30;
    *(uint64_t*)0x7fff001fede8 = v7450;

    // 0x14010c21a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x87;
    *(uint8_t*)0x7fff001fed96 = 0xe1;
    *(uint8_t*)0x7fff001fed95 = 0x30;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0xe3;
    *(uint8_t*)0x7fff001fed92 = 0x56;
    *(uint8_t*)0x7fff001fed91 = 0xdc;
    *(uint64_t*)0x7fff001fed90 = v7478;

    // 0x14010c26b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t529;
    *(uint8_t*)0x7fff001fee0e = t530;
    *(uint8_t*)0x7fff001fee0d = t531;
    *(uint8_t*)0x7fff001fee0c = t532;
    *(uint8_t*)0x7fff001fee0b = t533;
    *(uint8_t*)0x7fff001fee0a = t534;
    *(uint8_t*)0x7fff001fee09 = t535;
    *(uint64_t*)0x7fff001fee08 = v7570;

    // 0x14010c2ba: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7660;

    // 0x14010c2c1: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7679;

    // 0x14010c318: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x2b;
    *(uint8_t*)0x7fff001fed8d = 0xa1;
    *(uint8_t*)0x7fff001fed8c = 0x94;
    *(uint8_t*)0x7fff001fed8b = 0x55;
    *(uint8_t*)0x7fff001fed8a = 0x16;
    *(uint8_t*)0x7fff001fed89 = 0xbf;
    *(uint64_t*)0x7fff001fed88 = v7790;

    // 0x14010c349: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x5d;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0x5e;
    *(uint8_t*)0x7fff001fedfc = 0x6b;
    *(uint8_t*)0x7fff001fedfb = 0xaa;
    *(uint8_t*)0x7fff001fedfa = 0xe9;
    *(uint8_t*)0x7fff001fedf9 = 0x40;
    *(uint64_t*)0x7fff001fedf8 = v7851;

    // 0x14010c35a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t536;
    *(uint8_t*)0x7fff001fee0e = t537;
    *(uint8_t*)0x7fff001fee0d = t538;
    *(uint8_t*)0x7fff001fee0c = t539;
    *(uint8_t*)0x7fff001fee0b = t540;
    *(uint8_t*)0x7fff001fee0a = t541;
    *(uint8_t*)0x7fff001fee09 = t542;
    *(uint64_t*)0x7fff001fee08 = v7882;

    // 0x14010c380: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x92;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0xb1;
    *(uint8_t*)0x7fff001fedbc = 0x5a;
    *(uint8_t*)0x7fff001fedbb = 0x53;
    *(uint8_t*)0x7fff001fedba = 0x3b;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v7923;

    // 0x14010c3a7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t543;
    *(uint8_t*)0x7fff001fedc6 = t544;
    *(uint8_t*)0x7fff001fedc5 = t545;
    *(uint8_t*)0x7fff001fedc4 = t546;
    *(uint8_t*)0x7fff001fedc3 = t547;
    *(uint8_t*)0x7fff001fedc2 = t548;
    *(uint8_t*)0x7fff001fedc1 = t549;
    *(uint64_t*)0x7fff001fedc0 = v7962;

    // 0x14010c3bb: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
    *(uint64_t*)0x7fff001fee20 = v7987;

    // 0x14010c3d1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xb4;
    *(uint8_t*)0x7fff001fee16 = 0xbf;
    *(uint8_t*)0x7fff001fee15 = 0x8c;
    *(uint8_t*)0x7fff001fee14 = 0x4a;
    *(uint8_t*)0x7fff001fee13 = 0xd4;
    *(uint8_t*)0x7fff001fee12 = 0x58;
    *(uint8_t*)0x7fff001fee11 = 0xce;
    *(uint64_t*)0x7fff001fee10 = v8016;

    // 0x14010c3ef: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x63;
    *(uint8_t*)0x7fff001fedce = 0xd1;
    *(uint8_t*)0x7fff001fedcd = 0x2e;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0xaf;
    *(uint8_t*)0x7fff001fedca = 0xd9;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v8063;

    // 0x14010c407: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t557;
    *(uint8_t*)0x7fff001fedd6 = t558;
    *(uint8_t*)0x7fff001fedd5 = t559;
    *(uint8_t*)0x7fff001fedd4 = t560;
    *(uint8_t*)0x7fff001fedd3 = t561;
    *(uint8_t*)0x7fff001fedd2 = t562;
    *(uint8_t*)0x7fff001fedd1 = t563;
    *(uint64_t*)0x7fff001fedd0 = v8096;

    // 0x14010c45a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t564;
    *(uint8_t*)0x7fff001fee0e = t565;
    *(uint8_t*)0x7fff001fee0d = t566;
    *(uint8_t*)0x7fff001fee0c = t567;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v8199;

    // 0x14010c466: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t571;
    *(uint8_t*)0x7fff001fee26 = t572;
    *(uint8_t*)0x7fff001fee25 = t573;
    *(uint8_t*)0x7fff001fee24 = t574;
    *(uint8_t*)0x7fff001fee23 = t575;
    *(uint8_t*)0x7fff001fee22 = t576;
    *(uint8_t*)0x7fff001fee21 = t577;
    *(uint64_t*)0x7fff001fee20 = v8216;

    // 0x14010c46e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2e = t579;
    *(uint8_t*)0x7fff001fee2d = t580;
    *(uint8_t*)0x7fff001fee2c = t581;
    *(uint8_t*)0x7fff001fee2b = t582;
    *(uint8_t*)0x7fff001fee2a = t583;
    *(uint8_t*)0x7fff001fee29 = t584;
    *(uint64_t*)0x7fff001fee28 = v8231;

    // 0x14010c485: mov qword ptr [r11 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8257;

    // 0x14010c4ee: mov qword ptr [r11 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
    *(uint64_t*)0x7fff001fef40 = v8403;

    // 0x14010c4fe: mov edx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x14010c52e: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v8494;

    // 0x14010c558: mov qword ptr [r11 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8529;

    // 0x14010c574: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v8564;

    // 0x14010c5a5: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v8621;

    // 0x140411f8e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x140411f93;

    // 0x140411f9b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x140411f9f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t614;
    *(uint8_t*)0x7fff001feff6 = t615;
    *(uint8_t*)0x7fff001feff5 = t616;
    *(uint8_t*)0x7fff001feff4 = t617;
    *(uint8_t*)0x7fff001feff3 = t618;
    *(uint8_t*)0x7fff001feff2 = t619;
    *(uint8_t*)0x7fff001feff1 = t620;
    *(uint64_t*)0x7fff001feff0 = v8746;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t621;
    *(uint8_t*)0x7fff001fefee = t622;
    *(uint8_t*)0x7fff001fefed = t623;
    *(uint8_t*)0x7fff001fefec = t624;
    *(uint8_t*)0x7fff001fefeb = t625;
    *(uint8_t*)0x7fff001fefea = t626;
    *(uint8_t*)0x7fff001fefe9 = t627;
    *(uint64_t*)0x7fff001fefe8 = v8754;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t628;
    *(uint8_t*)0x7fff001fefe6 = t629;
    *(uint8_t*)0x7fff001fefe5 = t630;
    *(uint8_t*)0x7fff001fefe4 = t631;
    *(uint8_t*)0x7fff001fefe3 = t632;
    *(uint8_t*)0x7fff001fefe2 = t633;
    *(uint8_t*)0x7fff001fefe1 = t634;
    *(uint64_t*)0x7fff001fefe0 = v8786;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t635;
    *(uint8_t*)0x7fff001fefde = t636;
    *(uint8_t*)0x7fff001fefdd = t637;
    *(uint8_t*)0x7fff001fefdc = t638;
    *(uint8_t*)0x7fff001fefdb = t639;
    *(uint8_t*)0x7fff001fefda = t640;
    *(uint8_t*)0x7fff001fefd9 = t641;
    *(uint64_t*)0x7fff001fefd8 = v8784;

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
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;
```
