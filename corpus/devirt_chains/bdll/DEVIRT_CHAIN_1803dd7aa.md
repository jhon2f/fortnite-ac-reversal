# Devirtualized pseudocode — chain bdll_1803dd7aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd7aa` |
| seed | `0xc4202585839e0bb6` |
| insns_emulated | `3734` |
| expected_insns | `2247` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808af2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 6547 |
| stmts after lifting | 2482 |
| constant-only writes before fold | 1334 |
| constant-only writes after fold  | 1334 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 704 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808af4
```

## CSE common sub-expressions

```
    t1 = (v2997 ^ v2995)
    t2 = (v2999 * v2995)
    t3 = (v3010 >> 0x3c)
    t4 = (v3019 >> 0x20)
    t5 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t6 = (v3028 ^ v3006)
    t7 = (v3051 * v2995)
    t8 = (v3064 ^ v3062)
    t9 = (v3066 * v3062)
   t10 = (v3077 >> 0x3c)
   t11 = (v3086 >> 0x20)
   t12 = (v3088 >> (zext<64>(extract<7:0>(v3079)) & 0x3f))
   t13 = (v3095 ^ v3073)
   t14 = (v3102 * v3062)
   t15 = (v3109 ^ v3058)
   t16 = (v3122 ^ v3120)
   t17 = (v3126 * v3120)
   t18 = (v3137 >> 0x3c)
   t19 = (v3146 >> 0x20)
   t20 = (v3148 >> (zext<64>(extract<7:0>(v3139)) & 0x3f))
   t21 = (v3162 + v3113)
   t22 = (v3155 ^ v3133)
   t23 = (v3172 * v3120)
   t24 = (v3179 ^ v3058)
   t25 = (v3190 ^ v3183)
   t26 = concat(0x0, ((v3204 == 0) ? 0x1 : 0x0))
   t27 = (v3221 ^ v3219)
   t28 = (v3236 * v3219)
   t29 = (v3247 >> 0x3c)
   t30 = (v3256 >> 0x20)
   t31 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t32 = (v3265 ^ v3243)
   t33 = (v3272 * v3219)
   t34 = (v3279 ^ v3058)
   t35 = (v3290 ^ v3283)
   t36 = concat(0x0, ((v3304 == 0) ? 0x1 : 0x0))
   t37 = (v3299 | v3199)
   t38 = concat(0x0, ((v3331 == 1) ? 0x1 : 0x0))
   t39 = (v3337 ^ v3335)
   t40 = (v3339 * v3335)
   t41 = (v3350 >> 0x3c)
   t42 = (v3359 >> 0x20)
   t43 = (v3361 >> (zext<64>(extract<7:0>(v3352)) & 0x3f))
   t44 = (v3368 ^ v3346)
   t45 = (v3375 * v3335)
   t46 = (v3382 ^ v3058)
   t47 = concat(0x0, ((v3408 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3408 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3427)
   t50 = (v3164 * v3435)
   t51 = (v4069 - v3637)
   t52 = (v4079 + v4071)
   t53 = (v4312 - v4137)
   t54 = (v4405 - v4375)
   t55 = (v4616 - v4314)
   t56 = (v4649 + v4641)
   t57 = (v4667 - v4375)
   t58 = (v5119 - v4314)
   t59 = (v5161 + v5153)
   t60 = (v4375 + v3725)
   t61 = (v5195 + v5187)
   t62 = (v5241 ^ v5237)
   t63 = (v5243 * v5237)
   t64 = (v5254 >> 0x3c)
   t65 = (v5263 >> 0x20)
   t66 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t67 = (v5272 ^ v5250)
   t68 = (v5239 ^ v5286)
   t69 = (v5288 * v5286)
   t70 = (v5299 >> 0x3c)
   t71 = (v5308 >> 0x20)
   t72 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t73 = (v5279 * v5237)
   t74 = (v5317 ^ v5295)
   t75 = (v5328 * v5286)
   t76 = (v5335 ^ v5324)
   t77 = (v5346 | v3410)
   t78 = (v5366 ^ 0x30bdfa6e)
   t79 = (v5375 + v5368)
   t80 = zext<?>(v5387)
   t81 = (v5377 + v5388)
   t82 = (v5377 | v5388)
   t83 = (v5390 - v5392)
   t84 = zext<?>(v5409)
   t85 = concat(extract<63:8>(v5410), (extract<7:0>(v5339) ^ 0x34))
   t86 = concat(extract<63:8>(v5410), ((extract<7:0>(v5339) ^ 0x34) + 0xde))
   t87 = (v5385 >> (zext<64>(((extract<7:0>(v5339) ^ 0x34) + 0xde)) & 0x3f))
   t88 = (v5436 - v5429)
   t89 = (v5497 | v5499)
   t90 = (v5438 * v5526)
   t91 = (v5544 + v5429)
   t92 = (v5399 & v5567)
   t93 = concat(0x0, (((~(v5585) & ~(v5589)) == 1) ? 0x1 : 0x0))
   t94 = (v5401 & v5567)
   t95 = zext<?>(v5608)
   t96 = (v5609 << 0x23)
   t97 = (v5617 | v5593)
   t98 = (v5640 * v5642)
   t99 = (v5642 - v5624)
  t100 = (v5648 * v5631)
  t101 = (v5644 - v5624)
  t102 = (v5660 - v5656)
  t103 = (v5693 + v5624)
  t104 = (v5720 | v5348)
  t105 = (v5738 - v5736)
  t106 = (v5748 * v5740)
  t107 = -(v5736)
  t108 = (v5787 - v5755)
  t109 = (v5740 - v5755)
  t110 = (v5755 + v5736)
  t111 = (v5896 ^ v5339)
  t112 = (v5909 * v5905)
  t113 = (v5915 + v5911)
  t114 = (v5917 + v5898)
  t115 = (v6005 * v5907)
  t116 = (v5925 * v3428)
  t117 = (v6022 * v5907)
  t118 = (v6029 - v6011)
  t119 = (v6007 + v6067)
  t120 = (v5911 - v6526)
  t121 = (v6585 * v3790)
  t122 = (v6587 - v6526)
  t123 = (v6698 * v6691)
  t124 = (v6704 + v6700)
  t125 = (v6706 * v3816)
  t126 = (v6718 - v6720)
  t127 = (v6722 * v5526)
  t128 = (v6730 + v6720)
  t129 = (v6753 * v6755)
  t130 = (v6755 - v6761)
  t131 = (v6757 - v6761)
  t132 = (v6818 * v6691)
  t133 = (v6824 + v6820)
  t134 = (v6826 * v3855)
  t135 = concat(extract<63:8>(v6983), 0x1)
  t136 = (v7068 * v7070)
  t137 = (v7097 - v7093)
  t138 = (v7177 * v7179)
  t139 = (v7627 * v7629)
  t140 = (v7631 + v7635)
  t141 = (v7788 * v7629)
  t142 = (v7794 + v7790)
  t143 = (v7816 + v7808)
  t144 = (v7838 + v7830)
  t145 = (v7860 + v7852)
  t146 = (v7882 + v7874)
  t147 = (v7904 + v7896)
  t148 = (v7966 + v7958)
  t149 = (v7968 + v5218)
  t150 = (v8186 * v8184)
  t151 = (v8192 >> 0x20)
  t152 = (v8201 >> 0x3c)
  t153 = zext<?>(v8212)
  t154 = (v8210 >> (zext<64>(extract<7:0>(v8203)) & 0x3f))
  t155 = (v8215 ^ v8188)
  t156 = (v8222 * v8184)
  t157 = (v8229 ^ v8182)
  t158 = (v8180 << 0x9)
  t159 = (v8240 | v8016)
  t160 = zext<?>(v8255)
  t161 = (v8194 >> (zext<64>(extract<7:0>(v8203)) & 0x3f))
  t162 = (v8188 ^ v8258)
  t163 = (v8265 * v8184)
  t164 = (v8272 ^ v8182)
  t165 = (v8283 * v8233)
  t166 = -(v8285)
  t167 = (v8301 * v8233)
  t168 = -(v8303)
  t169 = (v8319 * v8233)
  t170 = -(v8321)
  t171 = (v8337 * v8233)
  t172 = -(v8339)
  t173 = (v8355 * v8276)
  t174 = (v8361 ^ v8182)
  t175 = (v8363 ^ v8357)
  t176 = (v8377 * v8233)
  t177 = (v8383 - v8379)
  t178 = extract<63:56>(v2059)
  t179 = extract<55:48>(v2059)
  t180 = extract<47:40>(v2059)
  t181 = extract<39:32>(v2059)
  t182 = extract<31:24>(v2059)
  t183 = extract<23:16>(v2059)
  t184 = extract<15:8>(v2059)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2247)
  t235 = extract<55:48>(v2247)
  t236 = extract<47:40>(v2247)
  t237 = extract<39:32>(v2247)
  t238 = extract<31:24>(v2247)
  t239 = extract<23:16>(v2247)
  t240 = extract<15:8>(v2247)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v3124)
  t263 = extract<55:48>(v3124)
  t264 = extract<47:40>(v3124)
  t265 = extract<39:32>(v3124)
  t266 = extract<31:24>(v3124)
  t267 = extract<23:16>(v3124)
  t268 = extract<15:8>(v3124)
  t269 = (v3386 - v3393)
  t270 = (extract<31:0>(v3425) & extract<31:0>(v3333))
  t271 = extract<63:56>(v3428)
  t272 = extract<55:48>(v3428)
  t273 = extract<47:40>(v3428)
  t274 = extract<39:32>(v3428)
  t275 = extract<31:24>(v3427)
  t276 = extract<23:16>(v3427)
  t277 = extract<15:8>(v3427)
  t278 = extract<63:56>(v3738)
  t279 = extract<55:48>(v3738)
  t280 = extract<47:40>(v3738)
  t281 = extract<39:32>(v3738)
  t282 = extract<31:24>(v3738)
  t283 = extract<23:16>(v3738)
  t284 = extract<15:8>(v3738)
  t285 = extract<63:56>(v3751)
  t286 = extract<55:48>(v3751)
  t287 = extract<47:40>(v3751)
  t288 = extract<39:32>(v3751)
  t289 = extract<31:24>(v3751)
  t290 = extract<23:16>(v3751)
  t291 = extract<15:8>(v3751)
  t292 = extract<63:56>(v3777)
  t293 = extract<55:48>(v3777)
  t294 = extract<47:40>(v3777)
  t295 = extract<39:32>(v3777)
  t296 = extract<31:24>(v3777)
  t297 = extract<23:16>(v3777)
  t298 = extract<15:8>(v3777)
  t299 = extract<63:56>(v3790)
  t300 = extract<55:48>(v3790)
  t301 = extract<47:40>(v3790)
  t302 = extract<39:32>(v3790)
  t303 = extract<31:24>(v3790)
  t304 = extract<23:16>(v3790)
  t305 = extract<15:8>(v3790)
  t306 = extract<63:56>(v3816)
  t307 = extract<55:48>(v3816)
  t308 = extract<47:40>(v3816)
  t309 = extract<39:32>(v3816)
  t310 = extract<31:24>(v3816)
  t311 = extract<23:16>(v3816)
  t312 = extract<15:8>(v3816)
  t313 = extract<63:56>(v3829)
  t314 = extract<55:48>(v3829)
  t315 = extract<47:40>(v3829)
  t316 = extract<39:32>(v3829)
  t317 = extract<31:24>(v3829)
  t318 = extract<23:16>(v3829)
  t319 = extract<15:8>(v3829)
  t320 = extract<63:56>(v3842)
  t321 = extract<55:48>(v3842)
  t322 = extract<47:40>(v3842)
  t323 = extract<39:32>(v3842)
  t324 = extract<31:24>(v3842)
  t325 = extract<23:16>(v3842)
  t326 = extract<15:8>(v3842)
  t327 = extract<63:56>(v3868)
  t328 = extract<55:48>(v3868)
  t329 = extract<47:40>(v3868)
  t330 = extract<39:32>(v3868)
  t331 = extract<31:24>(v3868)
  t332 = extract<23:16>(v3868)
  t333 = extract<15:8>(v3868)
  t334 = extract<63:56>(v3881)
  t335 = extract<55:48>(v3881)
  t336 = extract<47:40>(v3881)
  t337 = extract<39:32>(v3881)
  t338 = extract<31:24>(v3881)
  t339 = extract<23:16>(v3881)
  t340 = extract<15:8>(v3881)
  t341 = extract<63:56>(v4314)
  t342 = extract<55:48>(v4314)
  t343 = extract<47:40>(v4314)
  t344 = extract<39:32>(v4314)
  t345 = extract<31:24>(v4314)
  t346 = extract<23:16>(v4314)
  t347 = extract<15:8>(v4314)
  t348 = extract<63:56>(v5218)
  t349 = extract<55:48>(v5218)
  t350 = extract<47:40>(v5218)
  t351 = extract<39:32>(v5218)
  t352 = extract<31:24>(v5218)
  t353 = extract<23:16>(v5218)
  t354 = extract<15:8>(v5218)
  t355 = extract<63:56>(v5348)
  t356 = extract<55:48>(v5348)
  t357 = extract<47:40>(v5348)
  t358 = extract<39:32>(v5348)
  t359 = extract<31:24>(v5348)
  t360 = extract<23:16>(v5348)
  t361 = extract<15:8>(v5348)
  t362 = extract<31:0>(v5385)
  t363 = extract<31:0>(v5339)
  t364 = extract<63:56>(v5429)
  t365 = extract<55:48>(v5429)
  t366 = extract<47:40>(v5429)
  t367 = extract<39:32>(v5429)
  t368 = extract<31:24>(v5429)
  t369 = extract<23:16>(v5429)
  t370 = extract<15:8>(v5429)
  t371 = extract<63:56>(v5526)
  t372 = extract<55:48>(v5526)
  t373 = extract<47:40>(v5526)
  t374 = extract<39:32>(v5526)
  t375 = extract<31:24>(v5526)
  t376 = extract<23:16>(v5526)
  t377 = extract<15:8>(v5526)
  t378 = extract<63:56>(v5548)
  t379 = extract<55:48>(v5548)
  t380 = extract<47:40>(v5548)
  t381 = extract<39:32>(v5548)
  t382 = extract<31:24>(v5548)
  t383 = extract<23:16>(v5548)
  t384 = extract<15:8>(v5548)
  t385 = (v5388 - v5569)
  t386 = (v5569 - v5593)
  t387 = (extract<31:0>(v5591) - zext<?>(v5602))
  t388 = extract<63:56>(v5701)
  t389 = extract<55:48>(v5701)
  t390 = extract<47:40>(v5701)
  t391 = extract<39:32>(v5701)
  t392 = extract<31:24>(v5701)
  t393 = extract<23:16>(v5701)
  t394 = extract<15:8>(v5701)
  t395 = extract<63:56>(v5877)
  t396 = extract<55:48>(v5877)
  t397 = extract<47:40>(v5877)
  t398 = extract<39:32>(v5877)
  t399 = extract<31:24>(v5877)
  t400 = extract<23:16>(v5877)
  t401 = extract<15:8>(v5877)
  t402 = extract<63:56>(v6033)
  t403 = extract<55:48>(v6033)
  t404 = extract<47:40>(v6033)
  t405 = extract<39:32>(v6033)
  t406 = extract<31:24>(v6033)
  t407 = extract<23:16>(v6033)
  t408 = extract<15:8>(v6033)
  t409 = extract<63:56>(v6067)
  t410 = extract<55:48>(v6067)
  t411 = extract<47:40>(v6067)
  t412 = extract<39:32>(v6067)
  t413 = extract<31:24>(v6067)
  t414 = extract<23:16>(v6067)
  t415 = extract<15:8>(v6067)
  t416 = extract<63:56>(v6086)
  t417 = extract<55:48>(v6086)
  t418 = extract<47:40>(v6086)
  t419 = extract<39:32>(v6086)
  t420 = extract<31:24>(v6086)
  t421 = extract<23:16>(v6086)
  t422 = extract<15:8>(v6086)
  t423 = extract<63:56>(v6734)
  t424 = extract<55:48>(v6734)
  t425 = extract<47:40>(v6734)
  t426 = extract<39:32>(v6734)
  t427 = extract<31:24>(v6734)
  t428 = extract<23:16>(v6734)
  t429 = extract<15:8>(v6734)
  t430 = extract<63:56>(v6898)
  t431 = extract<55:48>(v6898)
  t432 = extract<47:40>(v6898)
  t433 = extract<39:32>(v6898)
  t434 = extract<31:24>(v6898)
  t435 = extract<23:16>(v6898)
  t436 = extract<15:8>(v6898)
  t437 = extract<63:56>(v6911)
  t438 = extract<55:48>(v6911)
  t439 = extract<47:40>(v6911)
  t440 = extract<39:32>(v6911)
  t441 = extract<31:24>(v6911)
  t442 = extract<23:16>(v6911)
  t443 = extract<15:8>(v6911)
  t444 = extract<63:56>(v6924)
  t445 = extract<55:48>(v6924)
  t446 = extract<47:40>(v6924)
  t447 = extract<39:32>(v6924)
  t448 = extract<31:24>(v6924)
  t449 = extract<23:16>(v6924)
  t450 = extract<15:8>(v6924)
  t451 = extract<63:56>(v6937)
  t452 = extract<55:48>(v6937)
  t453 = extract<47:40>(v6937)
  t454 = extract<39:32>(v6937)
  t455 = extract<31:24>(v6937)
  t456 = extract<23:16>(v6937)
  t457 = extract<15:8>(v6937)
  t458 = extract<63:56>(v6643)
  t459 = extract<55:48>(v6643)
  t460 = extract<47:40>(v6643)
  t461 = extract<39:32>(v6643)
  t462 = extract<31:24>(v6643)
  t463 = extract<23:16>(v6643)
  t464 = extract<15:8>(v6643)
  t465 = extract<63:56>(v6714)
  t466 = extract<55:48>(v6714)
  t467 = extract<47:40>(v6714)
  t468 = extract<39:32>(v6714)
  t469 = extract<31:24>(v6714)
  t470 = extract<23:16>(v6714)
  t471 = extract<15:8>(v6714)
  t472 = extract<63:56>(v6983)
  t473 = extract<55:48>(v6983)
  t474 = extract<47:40>(v6983)
  t475 = extract<39:32>(v6983)
  t476 = extract<31:24>(v6983)
  t477 = extract<23:16>(v6983)
  t478 = extract<15:8>(v6983)
  t479 = extract<63:56>(v6810)
  t480 = extract<55:48>(v6810)
  t481 = extract<47:40>(v6810)
  t482 = extract<39:32>(v6810)
  t483 = extract<31:24>(v6810)
  t484 = extract<23:16>(v6810)
  t485 = extract<15:8>(v6810)
  t486 = extract<63:56>(v6834)
  t487 = extract<55:48>(v6834)
  t488 = extract<47:40>(v6834)
  t489 = extract<39:32>(v6834)
  t490 = extract<31:24>(v6834)
  t491 = extract<23:16>(v6834)
  t492 = extract<15:8>(v6834)
  t493 = extract<63:56>(v7049)
  t494 = extract<55:48>(v7049)
  t495 = extract<47:40>(v7049)
  t496 = extract<39:32>(v7049)
  t497 = extract<31:24>(v7049)
  t498 = extract<23:16>(v7049)
  t499 = extract<15:8>(v7049)
  t500 = extract<63:56>(v7127)
  t501 = extract<55:48>(v7127)
  t502 = extract<47:40>(v7127)
  t503 = extract<39:32>(v7127)
  t504 = extract<31:24>(v7127)
  t505 = extract<23:16>(v7127)
  t506 = extract<15:8>(v7127)
  t507 = extract<63:56>(v7189)
  t508 = extract<55:48>(v7189)
  t509 = extract<47:40>(v7189)
  t510 = extract<39:32>(v7189)
  t511 = extract<31:24>(v7189)
  t512 = extract<23:16>(v7189)
  t513 = extract<15:8>(v7189)
  t514 = extract<63:56>(v8032)
  t515 = extract<55:48>(v8032)
  t516 = extract<47:40>(v8032)
  t517 = extract<39:32>(v8032)
  t518 = extract<31:24>(v8032)
  t519 = extract<23:16>(v8032)
  t520 = extract<15:8>(v8032)
  t521 = extract<63:56>(v8036)
  t522 = extract<55:48>(v8036)
  t523 = extract<47:40>(v8036)
  t524 = extract<39:32>(v8036)
  t525 = extract<31:24>(v8036)
  t526 = extract<23:16>(v8036)
  t527 = extract<15:8>(v8036)
  t528 = extract<63:56>(v8056)
  t529 = extract<55:48>(v8056)
  t530 = extract<47:40>(v8056)
  t531 = extract<39:32>(v8056)
  t532 = extract<31:24>(v8056)
  t533 = extract<23:16>(v8056)
  t534 = extract<15:8>(v8056)
  t535 = extract<63:56>(v8046)
  t536 = extract<55:48>(v8046)
  t537 = extract<47:40>(v8046)
  t538 = extract<39:32>(v8046)
  t539 = extract<31:24>(v8046)
  t540 = extract<23:16>(v8046)
  t541 = extract<15:8>(v8046)
  t542 = extract<63:56>(v8052)
  t543 = extract<55:48>(v8052)
  t544 = extract<47:40>(v8052)
  t545 = extract<39:32>(v8052)
  t546 = extract<31:24>(v8052)
  t547 = extract<23:16>(v8052)
  t548 = extract<15:8>(v8052)
  t549 = extract<63:56>(v8010)
  t550 = extract<55:48>(v8010)
  t551 = extract<47:40>(v8010)
  t552 = extract<39:32>(v8010)
  t553 = extract<31:24>(v8010)
  t554 = extract<23:16>(v8010)
  t555 = extract<15:8>(v8010)
  t556 = extract<63:56>(v8044)
  t557 = extract<55:48>(v8044)
  t558 = extract<47:40>(v8044)
  t559 = extract<39:32>(v8044)
  t560 = extract<31:24>(v8044)
  t561 = extract<23:16>(v8044)
  t562 = extract<15:8>(v8044)
  t563 = extract<31:0>(v8203)
  t564 = extract<7:0>(v8379)
  t565 = (0x2 * extract<7:0>(v8379))
  t566 = (0x3 * extract<7:0>(v8379))
  t567 = (0x4 * extract<7:0>(v8379))
  t568 = (0x5 * extract<7:0>(v8379))
  t569 = (0x6 * extract<7:0>(v8379))
  t570 = (0x7 * extract<7:0>(v8379))
  t571 = (0x8 * extract<7:0>(v8379))
  t572 = (0x9 * extract<7:0>(v8379))
  t573 = (0xa * extract<7:0>(v8379))
  t574 = (0xb * extract<7:0>(v8379))
  t575 = (0xc * extract<7:0>(v8379))
  t576 = (0xd * extract<7:0>(v8379))
  t577 = (0xe * extract<7:0>(v8379))
  t578 = (0xf * extract<7:0>(v8379))
  t579 = (0x10 * extract<7:0>(v8379))
  t580 = (0x11 * extract<7:0>(v8379))
  t581 = (0x12 * extract<7:0>(v8379))
  t582 = (0x13 * extract<7:0>(v8379))
  t583 = (0x14 * extract<7:0>(v8379))
  t584 = (0x15 * extract<7:0>(v8379))
  t585 = (0x16 * extract<7:0>(v8379))
  t586 = (0x17 * extract<7:0>(v8379))
  t587 = (0x18 * extract<7:0>(v8379))
  t588 = (0x19 * extract<7:0>(v8379))
  t589 = (0x1a * extract<7:0>(v8379))
  t590 = (0x1b * extract<7:0>(v8379))
  t591 = (0x1c * extract<7:0>(v8379))
  t592 = (0x1d * extract<7:0>(v8379))
  t593 = (0x1e * extract<7:0>(v8379))
  t594 = (0x1f * extract<7:0>(v8379))
  t595 = (0x20 * extract<7:0>(v8379))
  t596 = (0x21 * extract<7:0>(v8379))
  t597 = (0x22 * extract<7:0>(v8379))
  t598 = (0x23 * extract<7:0>(v8379))
  t599 = (0x24 * extract<7:0>(v8379))
  t600 = (0x25 * extract<7:0>(v8379))
  t601 = (0x26 * extract<7:0>(v8379))
  t602 = (0x27 * extract<7:0>(v8379))
  t603 = (0x28 * extract<7:0>(v8379))
  t604 = (0x29 * extract<7:0>(v8379))
  t605 = (0x2a * extract<7:0>(v8379))
  t606 = (0x2b * extract<7:0>(v8379))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018b461: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811f0e5e: mov rbp, rsp
    rbp = v2791;

    // 0x1811f0e68: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1811f0e70: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2752;

    // 0x1811f0e9b: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1811f0ee6: mov rsi, rdi
    rsi = v2916;

    // 0x1811f0ef9: imul r8, rcx
    r8 = v2936;

    // 0x1811f0f20: imul r9, rcx
    r9 = v2983;

    // 0x1811f0f2e: mov r10, r11
    r10 = v2852;

    // 0x1811f0f31: xor r10, rdi
    r10 = t1;

    // 0x1811f0f34: imul r10, rdi
    r10 = t2;

    // 0x1811f0f38: mov rcx, r10
    rcx = v3006;

    // 0x1811f0f3b: shr rcx, 0x3c
    rcx = t3;

    // 0x1811f0f3f: mov r8, r10
    r8 = v3006;

    // 0x1811f0f42: shr r8, 0x20
    r8 = t4;

    // 0x1811f0f46: shr r8, cl
    r8 = t5;

    // 0x1811f0f4f: xor r8, r10
    r8 = t6;

    // 0x1811f0f52: imul r8, rdi
    r8 = t7;

    // 0x1811f0f60: mov r9, r11
    r9 = v2852;

    // 0x1811f0f63: xor r9, rdx
    r9 = t8;

    // 0x1811f0f66: imul r9, rdx
    r9 = t9;

    // 0x1811f0f6a: mov rcx, r9
    rcx = v3073;

    // 0x1811f0f6d: shr rcx, 0x3c
    rcx = t10;

    // 0x1811f0f71: mov rdi, r9
    rdi = v3073;

    // 0x1811f0f74: shr rdi, 0x20
    rdi = t11;

    // 0x1811f0f78: shr rdi, cl
    rdi = t12;

    // 0x1811f0f7b: xor rdi, r9
    rdi = t13;

    // 0x1811f0f7e: imul rdi, rdx
    rdi = t14;

    // 0x1811f0f82: xor rdi, r8
    rdi = t15;

    // 0x1811f0f8f: mov r10, r11
    r10 = v2852;

    // 0x1811f0f92: mov rbx, r11
    rbx = v2852;

    // 0x1811f0f95: xor r10, r9
    r10 = t16;

    // 0x1811f0f98: imul r10, r9
    r10 = t17;

    // 0x1811f0f9c: mov rcx, r10
    rcx = v3133;

    // 0x1811f0f9f: shr rcx, 0x3c
    rcx = t18;

    // 0x1811f0fa3: mov r11, r10
    r11 = v3133;

    // 0x1811f0fa6: shr r11, 0x20
    r11 = t19;

    // 0x1811f0faa: shr r11, cl
    r11 = t20;

    // 0x1811f0fb7: add rdx, rdi
    rdx = t21;

    // 0x1811f0fba: xor r11, r10
    r11 = t22;

    // 0x1811f0fbd: imul r11, r9
    r11 = t23;

    // 0x1811f0fc1: xor r11, r8
    r11 = t24;

    // 0x1811f0fd0: xor r9, r11
    r9 = t25;

    // 0x1811f0fd3: setne cl
    rcx = t26;

    // 0x1811f0fe4: mov r10, rbx
    r10 = v3124;

    // 0x1811f0fe7: mov r15, rbx
    r15 = v3124;

    // 0x1811f0ff1: xor r10, rdi
    r10 = t27;

    // 0x1811f0ff4: imul r10, rdi
    r10 = t28;

    // 0x1811f0ff8: mov rcx, r10
    rcx = v3243;

    // 0x1811f0ffb: shr rcx, 0x3c
    rcx = t29;

    // 0x1811f0fff: mov r11, r10
    r11 = v3243;

    // 0x1811f1002: shr r11, 0x20
    r11 = t30;

    // 0x1811f1006: shr r11, cl
    r11 = t31;

    // 0x1811f1009: xor r11, r10
    r11 = t32;

    // 0x1811f100c: imul r11, rdi
    r11 = t33;

    // 0x1811f1010: xor r11, r8
    r11 = t34;

    // 0x1811f101f: xor rcx, r11
    rcx = t35;

    // 0x1811f1022: setne dil
    rdi = t36;

    // 0x1811f102c: or rcx, r9
    rcx = t37;

    // 0x1811f102f: sete bl
    rbx = t38;

    // 0x1811f103c: mov r10, r15
    r10 = v3223;

    // 0x1811f103f: xor r10, r9
    r10 = t39;

    // 0x1811f1042: imul r10, r9
    r10 = t40;

    // 0x1811f1046: mov rcx, r10
    rcx = v3346;

    // 0x1811f1049: shr rcx, 0x3c
    rcx = t41;

    // 0x1811f104d: mov r11, r10
    r11 = v3346;

    // 0x1811f1050: shr r11, 0x20
    r11 = t42;

    // 0x1811f1054: shr r11, cl
    r11 = t43;

    // 0x1811f1057: xor r11, r10
    r11 = t44;

    // 0x1811f105a: imul r11, r9
    r11 = t45;

    // 0x1811f105e: xor r11, r8
    r11 = t46;

    // 0x1811f1070: setne dil
    rdi = t47;

    // 0x1811f107d: sete cl
    rcx = t48;

    // 0x1811f1080: and ecx, ebx
    rcx = t49;

    // 0x1811f1082: mov rdi, rcx
    rdi = v3428;

    // 0x1811f1089: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811f109b: mov r8, rcx
    r8 = v3448;

    // 0x1811f109e: mov r15, rcx
    r15 = v3448;

    // 0x1811f10a1: xor r8, r10
    r8 = v3450;

    // 0x1811f10a8: mov rcx, r8
    rcx = v3463;

    // 0x1811f10af: mov r9, r8
    r9 = v3463;

    // 0x1811f10c6: mov rbx, r15
    rbx = v3454;

    // 0x1811f10c9: xor rbx, r11
    rbx = v3499;

    // 0x1811f10d0: mov rcx, rbx
    rcx = v3510;

    // 0x1811f10d7: mov r8, rbx
    r8 = v3510;

    // 0x1811f10f9: mov r11, r15
    r11 = v3454;

    // 0x1811f10fc: xor r11, r10
    r11 = v3561;

    // 0x1811f1103: mov rcx, r11
    rcx = v3572;

    // 0x1811f110a: mov rbx, r11
    rbx = v3572;

    // 0x1811f1138: imul rdx, rdi
    rdx = t50;

    // 0x1811f114e: mov r10, r15
    r10 = v3454;

    // 0x1811f1151: xor r10, r9
    r10 = v3657;

    // 0x1811f1158: mov rcx, r10
    rcx = v3668;

    // 0x1811f115f: mov r11, r10
    r11 = v3668;

    // 0x1811f1180: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1811f118b: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811f1194: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1811f119d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1811f11a9: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1811f11b2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1811f11d0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1811f11df: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1811f11eb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1811f1209: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1811f1218: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1811f1297: mov r9, rax
    r9 = v3980;

    // 0x1811f12ab: mov rsi, r15
    rsi = v3454;

    // 0x1811f12ae: xor rsi, rax
    rsi = v4000;

    // 0x1811f12b5: mov rcx, rsi
    rcx = v4011;

    // 0x1811f12bc: mov rdi, rsi
    rdi = v4011;

    // 0x1811f12d7: mov rcx, rdi
    rcx = v4051;

    // 0x1811f12da: sub rcx, rdx
    rcx = t51;

    // 0x1811f12e7: add rax, rcx
    rax = t52;

    // 0x1811f12ee: mov rdi, rax
    rdi = v4089;

    // 0x1811f12fb: mov r11, r15
    r11 = v3454;

    // 0x1811f12fe: mov r9, r15
    r9 = v3454;

    // 0x1811f1301: xor r9, r8
    r9 = v4095;

    // 0x1811f1308: mov rcx, r9
    rcx = v4108;

    // 0x1811f130f: mov rsi, r9
    rsi = v4108;

    // 0x1811f1319: add rdi, rdx
    rdi = v3637;

    // 0x1811f132d: mov r8, r15
    r8 = v3454;

    // 0x1811f1330: xor r8, rdx
    r8 = v4156;

    // 0x1811f1337: mov rcx, r8
    rcx = v4167;

    // 0x1811f133e: mov r9, r8
    r9 = v4167;

    // 0x1811f1345: shr r9, cl
    r9 = v4182;

    // 0x1811f1369: mov rsi, r15
    rsi = v3454;

    // 0x1811f136c: xor rsi, rdx
    rsi = v4223;

    // 0x1811f1373: mov rcx, rsi
    rcx = v4234;

    // 0x1811f137a: mov r8, rsi
    r8 = v4234;

    // 0x1811f139b: mov rdx, rax
    rdx = v4283;

    // 0x1811f139e: mov rax, qword ptr [rbp - 0x40]
    rax = v2815;

    // 0x1811f13b6: mov r8, rdi
    r8 = v4137;

    // 0x1811f13b9: sub r15, rdi
    r15 = t53;

    // 0x1811f13e2: add rdi, r15
    rdi = v4137;

    // 0x1811f13f7: sub rcx, rdi
    rcx = t54;

    // 0x1811f1419: mov rsi, r11
    rsi = v4097;

    // 0x1811f141c: xor r11, r10
    r11 = v4450;

    // 0x1811f1423: mov rcx, r11
    rcx = v4461;

    // 0x1811f142a: mov r14, r11
    r14 = v4461;

    // 0x1811f1464: mov rdx, rax
    rdx = v4543;

    // 0x1811f1475: mov rax, rsi
    rax = v4452;

    // 0x1811f1478: mov r11, rsi
    r11 = v4452;

    // 0x1811f147b: xor r11, r10
    r11 = v4563;

    // 0x1811f1482: mov rcx, r11
    rcx = v4576;

    // 0x1811f1489: mov r14, r11
    r14 = v4576;

    // 0x1811f149d: sub r14, r8
    r14 = t55;

    // 0x1811f14a0: sub r14, r15
    r14 = v4623;

    // 0x1811f14a3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4415;

    // 0x1811f14a7: sub r14, r8
    r14 = v4631;

    // 0x1811f14b4: add rsi, r14
    rsi = t56;

    // 0x1811f14c9: sub r11, r10
    r11 = v4665;

    // 0x1811f14cc: sub r11, rdi
    r11 = t57;

    // 0x1811f14e0: mov r12, rax
    r12 = v4565;

    // 0x1811f14e3: xor r12, r15
    r12 = v4683;

    // 0x1811f14ea: mov rcx, r12
    rcx = v4705;

    // 0x1811f14f1: mov r14, r12
    r14 = v4705;

    // 0x1811f1505: mov r9, rax
    r9 = v4565;

    // 0x1811f1508: mov rdx, rax
    rdx = v4565;

    // 0x1811f150b: xor r9, r13
    r9 = v4734;

    // 0x1811f1512: mov rcx, r9
    rcx = v4747;

    // 0x1811f1519: mov rax, r9
    rax = v4747;

    // 0x1811f1531: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2815;

    // 0x1811f1567: mov r14, rdx
    r14 = v4738;

    // 0x1811f156a: mov r13, rdx
    r13 = v4738;

    // 0x1811f156d: xor r14, r9
    r14 = v4849;

    // 0x1811f1574: mov rcx, r14
    rcx = v4862;

    // 0x1811f157b: mov r15, r14
    r15 = v4862;

    // 0x1811f15b4: mov r14, r13
    r14 = v4853;

    // 0x1811f15be: xor r14, rdx
    r14 = v4939;

    // 0x1811f15c5: mov rcx, r14
    rcx = v4961;

    // 0x1811f15cc: mov r15, r14
    r15 = v4961;

    // 0x1811f160b: mov r15, r13
    r15 = v4853;

    // 0x1811f160e: xor r15, r9
    r15 = v5050;

    // 0x1811f1615: mov rcx, r15
    rcx = v5061;

    // 0x1811f161c: mov r12, r15
    r12 = v5061;

    // 0x1811f1637: mov rax, r12
    rax = v5101;

    // 0x1811f163a: sub rax, qword ptr [rbp - 0x30]
    rax = t58;

    // 0x1811f163e: sub rax, qword ptr [rbp - 0x10]
    rax = v5121;

    // 0x1811f1642: sub rax, r8
    rax = v5129;

    // 0x1811f1645: sub rax, rsi
    rax = v5137;

    // 0x1811f1648: sub rax, r11
    rax = v5145;

    // 0x1811f1655: add rcx, rax
    rcx = t59;

    // 0x1811f1658: add rdi, qword ptr [rbp - 0xd8]
    rdi = t60;

    // 0x1811f165f: add rdi, r10
    rdi = v5171;

    // 0x1811f1662: add rdi, r11
    rdi = v5179;

    // 0x1811f166f: add rax, rdi
    rax = t61;

    // 0x1811f167d: add rax, rcx
    rax = v5197;

    // 0x1811f168e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3124;

    // 0x1811f1695: mov rax, r8
    rax = v5239;

    // 0x1811f1698: xor rax, rdx
    rax = t62;

    // 0x1811f169b: imul rax, rdx
    rax = t63;

    // 0x1811f169f: mov rcx, rax
    rcx = v5250;

    // 0x1811f16a2: shr rcx, 0x3c
    rcx = t64;

    // 0x1811f16a6: mov rsi, rax
    rsi = v5250;

    // 0x1811f16a9: shr rsi, 0x20
    rsi = t65;

    // 0x1811f16ad: shr rsi, cl
    rsi = t66;

    // 0x1811f16b0: xor rsi, rax
    rsi = t67;

    // 0x1811f16bd: xor r8, rdi
    r8 = t68;

    // 0x1811f16c0: imul r8, rdi
    r8 = t69;

    // 0x1811f16c4: mov rcx, r8
    rcx = v5295;

    // 0x1811f16c7: shr rcx, 0x3c
    rcx = t70;

    // 0x1811f16cb: mov rax, r8
    rax = v5295;

    // 0x1811f16ce: shr rax, 0x20
    rax = t71;

    // 0x1811f16d2: shr rax, cl
    rax = t72;

    // 0x1811f16d5: imul rsi, rdx
    rsi = t73;

    // 0x1811f16d9: xor rax, r8
    rax = t74;

    // 0x1811f16dc: imul rax, rdi
    rax = t75;

    // 0x1811f16e0: xor rax, rsi
    rax = t76;

    // 0x1811f16e3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3206;

    // 0x1811f16e7: or r9, qword ptr [rbp - 0x68]
    r9 = t77;

    // 0x1811f16ef: mov rcx, rax
    rcx = v5339;

    // 0x1811f16f2: xor rcx, 0x30bdfa6e
    rcx = t78;

    // 0x1811f1703: add rdi, rcx
    rdi = t79;

    // 0x1811f1706: mov r11, qword ptr [rbp - 0x58]
    r11 = v3738;

    // 0x1811f170a: mov esi, r11d
    rsi = t80;

    // 0x1811f170d: lea rdx, [rdi + rsi]
    rdx = t81;

    // 0x1811f1711: or rdi, rsi
    rdi = t82;

    // 0x1811f1714: mov r8, rdx
    r8 = v5390;

    // 0x1811f1717: sub rdx, rdi
    rdx = t83;

    // 0x1811f171a: mov ecx, eax
    rcx = t84;

    // 0x1811f171c: xor cl, 0x34
    rcx = t85;

    // 0x1811f171f: add cl, 0xde
    rcx = t86;

    // 0x1811f1722: mov r10, r11
    r10 = v5385;

    // 0x1811f1725: shr r11, cl
    r11 = t87;

    // 0x1811f1728: mov rdi, r10
    rdi = v5427;

    // 0x1811f172b: sub rdi, r11
    rdi = t88;

    // 0x1811f1732: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4294;

    // 0x1811f1739: mov r14, r10
    r14 = v5457;

    // 0x1811f173c: or r14, qword ptr [rbp - 0x38]
    r14 = v4809;

    // 0x1811f1740: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4348;

    // 0x1811f1747: or r14, r13
    r14 = v5468;

    // 0x1811f174a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3980;

    // 0x1811f1751: or r14, rbx
    r14 = v5477;

    // 0x1811f175b: mov rcx, r9
    rcx = v5348;

    // 0x1811f175e: mov r12, qword ptr [rbp - 0x70]
    r12 = v3306;

    // 0x1811f1762: or rcx, r12
    rcx = t89;

    // 0x1811f1765: or rcx, r14
    rcx = v5501;

    // 0x1811f1768: mov r14, qword ptr [rbp - 0x48]
    r14 = v4543;

    // 0x1811f176c: mov r9, r14
    r9 = v5515;

    // 0x1811f176f: or r9, r15
    r9 = v5207;

    // 0x1811f1772: or r9, rcx
    r9 = v5508;

    // 0x1811f1779: imul rdi, r9
    rdi = t90;

    // 0x1811f177d: add rdi, r11
    rdi = t91;

    // 0x1811f178e: and r8, rdi
    r8 = t92;

    // 0x1811f1797: seta r9b
    r9 = t93;

    // 0x1811f179b: and rdx, rdi
    rdx = t94;

    // 0x1811f17a1: sbb r9d, 0
    r9 = t95;

    // 0x1811f17a5: shl r9, 0x23
    r9 = t96;

    // 0x1811f17a9: or r9, rdx
    r9 = t97;

    // 0x1811f17ac: or rcx, r14
    rcx = v5508;

    // 0x1811f17af: mov r11, r14
    r11 = v5515;

    // 0x1811f17bc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3751;

    // 0x1811f17c0: imul rsi, rdx
    rsi = t98;

    // 0x1811f17c4: sub rdx, r9
    rdx = t99;

    // 0x1811f17c7: imul rdx, rcx
    rdx = t100;

    // 0x1811f17cb: sub rsi, r9
    rsi = t101;

    // 0x1811f17ce: sub rsi, rdx
    rsi = t102;

    // 0x1811f17d1: mov r14, r15
    r14 = v5207;

    // 0x1811f17dc: add rsi, rdx
    rsi = v5656;

    // 0x1811f17df: add rsi, r9
    rsi = t103;

    // 0x1811f17e6: or r12, r10
    r12 = v5499;

    // 0x1811f17e9: mov r15, r10
    r15 = v5457;

    // 0x1811f17ec: or r12, qword ptr [rbp - 0x18]
    r12 = t104;

    // 0x1811f17f0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3816;

    // 0x1811f17f7: mov r9, qword ptr [rbp - 0x78]
    r9 = v3777;

    // 0x1811f17fb: sub r9, rsi
    r9 = t105;

    // 0x1811f17fe: or r12, rbx
    r12 = v5729;

    // 0x1811f1801: imul r12, r9
    r12 = t106;

    // 0x1811f1805: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2815;

    // 0x1811f180f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3963;

    // 0x1811f1816: mov rdx, r8
    rdx = v5776;

    // 0x1811f181c: sub rdx, rsi
    rdx = t107;

    // 0x1811f181f: sub rdx, r12
    rdx = t108;

    // 0x1811f1822: sub r9, r12
    r9 = t109;

    // 0x1811f1825: lea rcx, [r12 + rsi]
    rcx = t110;

    // 0x1811f1829: or r11, r13
    r11 = v5468;

    // 0x1811f1834: add rcx, rdx
    rcx = v5811;

    // 0x1811f1837: sub r9, rdx
    r9 = v5803;

    // 0x1811f183a: mov rsi, r14
    rsi = v5676;

    // 0x1811f183d: or rsi, qword ptr [rbp - 0x38]
    rsi = v4809;

    // 0x1811f1845: mov rdx, r9
    rdx = v5843;

    // 0x1811f184c: add rdx, rcx
    rdx = v5835;

    // 0x1811f185d: xor rcx, rax
    rcx = t111;

    // 0x1811f186a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3790;

    // 0x1811f1871: mov r10, rdi
    r10 = v5907;

    // 0x1811f1874: imul r10, r11
    r10 = t112;

    // 0x1811f1882: add r13, r10
    r13 = t113;

    // 0x1811f1885: add r13, rcx
    r13 = t114;

    // 0x1811f1888: mov rdx, r8
    rdx = v5776;

    // 0x1811f1898: mov r9, r8
    r9 = v5776;

    // 0x1811f18c0: imul rsi, rdi
    rsi = t115;

    // 0x1811f18c4: imul r13, qword ptr [rbp - 0x80]
    r13 = t116;

    // 0x1811f18c9: or rbx, r15
    rbx = v5727;

    // 0x1811f18cf: imul r11, rdi
    r11 = t117;

    // 0x1811f18d3: sub r11, r13
    r11 = t118;

    // 0x1811f18e8: add r13, rbx
    r13 = v6011;

    // 0x1811f18f2: add rsi, r13
    rsi = t119;

    // 0x1811f1903: mov rcx, r9
    rcx = v5956;

    // 0x1811f1914: mov rdi, rcx
    rdi = v6114;

    // 0x1811f1917: mov r15, rcx
    r15 = v6114;

    // 0x1811f196c: or r14, rax
    r14 = v6309;

    // 0x1811f196f: mov rax, r15
    rax = v6153;

    // 0x1811f19e8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6067;

    // 0x1811f19ef: sub r10, rdx
    r10 = t120;

    // 0x1811f19f2: add r10, rcx
    r10 = v6528;

    // 0x1811f19fc: add r10, rax
    r10 = v6536;

    // 0x1811f1a04: mov rax, qword ptr [rbp - 0xf0]
    rax = v6052;

    // 0x1811f1a0b: add rax, r10
    rax = v6561;

    // 0x1811f1a0e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6033;

    // 0x1811f1a15: sub rcx, rax
    rcx = v6575;

    // 0x1811f1a22: imul rax, qword ptr [rbp - 0xc0]
    rax = t121;

    // 0x1811f1a2a: sub rax, rdx
    rax = t122;

    // 0x1811f1a2d: mov r13, qword ptr [rbp - 0x38]
    r13 = v4809;

    // 0x1811f1a35: sub rax, rcx
    rax = v6591;

    // 0x1811f1a38: sub rax, r10
    rax = v6605;

    // 0x1811f1a3b: add r10, qword ptr [rbp - 0x100]
    r10 = v6086;

    // 0x1811f1a42: add r10, rcx
    r10 = v6621;

    // 0x1811f1a45: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5207;

    // 0x1811f1a4d: add r10, rax
    r10 = v6629;

    // 0x1811f1a5a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3803;

    // 0x1811f1a69: add rax, rdx
    rax = v6653;

    // 0x1811f1a6c: mov r11, qword ptr [rbp - 0x108]
    r11 = v5479;

    // 0x1811f1a73: mov rsi, r11
    rsi = v6671;

    // 0x1811f1a76: or rsi, qword ptr [rbp - 0x80]
    rsi = v3428;

    // 0x1811f1a7a: or rsi, rbx
    rsi = v6675;

    // 0x1811f1a7d: mov r8, qword ptr [rbp - 0x48]
    r8 = v4543;

    // 0x1811f1a81: or rsi, r8
    rsi = v6682;

    // 0x1811f1a8e: imul rdx, rsi
    rdx = t123;

    // 0x1811f1a9c: add rcx, rdx
    rcx = t124;

    // 0x1811f1a9f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t125;

    // 0x1811f1aa7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3829;

    // 0x1811f1aab: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5429;

    // 0x1811f1aaf: sub rdi, rdx
    rdi = t126;

    // 0x1811f1ab2: imul rdi, qword ptr [rbp - 0x58]
    rdi = t127;

    // 0x1811f1ab7: add rdi, rdx
    rdi = t128;

    // 0x1811f1ac8: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3842;

    // 0x1811f1acf: imul rdx, rdi
    rdx = t129;

    // 0x1811f1ad3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3124;

    // 0x1811f1ada: sub rdi, r9
    rdi = t130;

    // 0x1811f1add: or r11, r8
    r11 = v6689;

    // 0x1811f1ae4: sub rdx, r9
    rdx = t131;

    // 0x1811f1ae7: sub rdx, r11
    rdx = v6782;

    // 0x1811f1aea: add r11, r9
    r11 = v6761;

    // 0x1811f1af1: add rdx, r11
    rdx = v6798;

    // 0x1811f1afe: imul rdi, rsi
    rdi = t132;

    // 0x1811f1b0c: add rsi, rdi
    rsi = t133;

    // 0x1811f1b0f: imul rsi, qword ptr [rbp - 0x150]
    rsi = t134;

    // 0x1811f1b17: mov r14, qword ptr [rbp - 0x40]
    r14 = v2815;

    // 0x1811f1b20: mov r15, qword ptr [rbp - 0x128]
    r15 = v4328;

    // 0x1811f1b43: mov r8, qword ptr [rbp - 0x98]
    r8 = v3963;

    // 0x1811f1b4a: sub r9, r8
    r9 = v6761;

    // 0x1811f1b4d: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4519;

    // 0x1811f1b5b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1811f1b62: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5218;

    // 0x1811f1b6a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5548;

    // 0x1811f1b73: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5701;

    // 0x1811f1b7c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5877;

    // 0x1811f1b9d: mov rax, qword ptr [rbp - 0x20]
    rax = v6734;

    // 0x1811f1bb9: setne al
    rax = t135;

    // 0x1811f1bc5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5853;

    // 0x1811f1bc9: or rcx, rax
    rcx = v7029;

    // 0x1811f1bcc: imul rcx, r9
    rcx = v6879;

    // 0x1811f1bd0: add rcx, r8
    rcx = v7045;

    // 0x1811f1be5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3868;

    // 0x1811f1bec: imul rcx, rdx
    rcx = t136;

    // 0x1811f1bf0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3948;

    // 0x1811f1bf7: sub rdx, rsi
    rdx = v7070;

    // 0x1811f1bfa: or rax, r13
    rax = v7029;

    // 0x1811f1bfd: imul rax, rdx
    rax = v7078;

    // 0x1811f1c01: sub rcx, rsi
    rcx = v7072;

    // 0x1811f1c04: sub rcx, rax
    rcx = t137;

    // 0x1811f1c07: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5207;

    // 0x1811f1c0f: add rcx, rax
    rcx = v7093;

    // 0x1811f1c12: add rcx, rsi
    rcx = v7119;

    // 0x1811f1c27: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4853;

    // 0x1811f1c36: add rax, rcx
    rax = v7148;

    // 0x1811f1c4b: mov rax, qword ptr [rbp - 0x168]
    rax = v3881;

    // 0x1811f1c52: imul rsi, rax
    rsi = t138;

    // 0x1811f1c5a: add rsi, rax
    rsi = v7179;

    // 0x1811f1c5d: mov rbx, r14
    rbx = v6838;

    // 0x1811f1c60: mov r14, r15
    r14 = v6844;

    // 0x1811f1c71: mov r10, r14
    r10 = v7215;

    // 0x1811f1c74: mov r12, qword ptr [rbp - 0x170]
    r12 = v3894;

    // 0x1811f1c97: mov rax, r14
    rax = v7226;

    // 0x1811f1ca1: add rdx, rdi
    rdx = v7232;

    // 0x1811f1ca4: mov r13, qword ptr [rbp - 0x178]
    r13 = v3907;

    // 0x1811f1cb3: add r9, rdx
    r9 = v7256;

    // 0x1811f1cc3: add r8, qword ptr [rbp - 0x180]
    r8 = v3933;

    // 0x1811f1cd4: mov rax, r14
    rax = v7226;

    // 0x1811f1cda: mov rdi, rax
    rdi = v7303;

    // 0x1811f1ceb: add rdx, rax
    rdx = v7312;

    // 0x1811f1cf2: add r10, rdx
    r10 = v7316;

    // 0x1811f1cf8: mov rax, rbx
    rax = v7197;

    // 0x1811f1d00: sub rdi, r12
    rdi = v7308;

    // 0x1811f1d03: sbb r10, r13
    r10 = v7328;

    // 0x1811f1d06: mov r11, rdi
    r11 = v7349;

    // 0x1811f1d09: add r11, r8
    r11 = v7291;

    // 0x1811f1d0c: mov rbx, r10
    rbx = v7357;

    // 0x1811f1d28: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4926;

    // 0x1811f1d49: mov rax, r8
    rax = v7291;

    // 0x1811f1d53: add r14, rdx
    r14 = v7431;

    // 0x1811f1d59: add rax, rdi
    rax = v7430;

    // 0x1811f1d5c: adc r14, r10
    r14 = v7447;

    // 0x1811f1d5f: sub rax, r11
    rax = v7455;

    // 0x1811f1d62: sbb r14, rbx
    r14 = v7463;

    // 0x1811f1d6d: add r11, r12
    r11 = v7224;

    // 0x1811f1d73: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1811f1d82: add r11, qword ptr [rbp - 0x20]
    r11 = v7240;

    // 0x1811f1d89: add r11, rax
    r11 = v7491;

    // 0x1811f1da9: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3920;

    // 0x1811f1db4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5207;

    // 0x1811f1dbc: add rax, rcx
    rax = v7580;

    // 0x1811f1dd8: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3980;

    // 0x1811f1ded: mov r8, qword ptr [rbp - 0x80]
    r8 = v3428;

    // 0x1811f1df1: imul rax, r8
    rax = t139;

    // 0x1811f1df5: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3764;

    // 0x1811f1dfc: add rax, rdx
    rax = t140;

    // 0x1811f1dff: sub rdx, rcx
    rdx = v7635;

    // 0x1811f1e17: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4294;

    // 0x1811f1e22: sub rdx, rdi
    rdx = v7645;

    // 0x1811f1e28: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4348;

    // 0x1811f1e33: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5101;

    // 0x1811f1e3a: sub rsi, rcx
    rsi = v7693;

    // 0x1811f1e3d: sub rsi, rdi
    rsi = v7695;

    // 0x1811f1e40: sub rsi, rdx
    rsi = v7703;

    // 0x1811f1e43: mov r11, rsi
    r11 = v7711;

    // 0x1811f1e53: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3725;

    // 0x1811f1e5a: add rcx, rdi
    rcx = v7731;

    // 0x1811f1e5d: add rcx, rdx
    rcx = v7739;

    // 0x1811f1e71: add rdx, rsi
    rdx = v7757;

    // 0x1811f1e86: imul rcx, r8
    rcx = t141;

    // 0x1811f1e94: add rdx, rcx
    rdx = t142;

    // 0x1811f1e9b: sub rcx, rdx
    rcx = v7790;

    // 0x1811f1ea8: add rsi, rcx
    rsi = t143;

    // 0x1811f1eaf: sub rcx, rsi
    rcx = v7808;

    // 0x1811f1ebc: add rdi, rcx
    rdi = t144;

    // 0x1811f1ec3: sub rcx, rdi
    rcx = v7830;

    // 0x1811f1ed0: add r8, rcx
    r8 = t145;

    // 0x1811f1ed8: sub rcx, r8
    rcx = v7852;

    // 0x1811f1ee5: add r9, rcx
    r9 = t146;

    // 0x1811f1eed: sub rcx, r9
    rcx = v7874;

    // 0x1811f1efa: add r10, rcx
    r10 = t147;

    // 0x1811f1f01: add rax, rdx
    rax = v7637;

    // 0x1811f1f04: add rax, rsi
    rax = v7918;

    // 0x1811f1f07: add rax, rdi
    rax = v7926;

    // 0x1811f1f0a: add rax, r8
    rax = v7934;

    // 0x1811f1f0d: add rax, r9
    rax = v7942;

    // 0x1811f1f10: add rax, r10
    rax = v7950;

    // 0x1811f1f1d: add rcx, rax
    rcx = t148;

    // 0x1811f1f20: add rcx, qword ptr [rbp - 0x30]
    rcx = t149;

    // 0x1811f1f2b: pop rbp
    rbp = v2057;

    // 0x1803c5a94: mov rsp, r12
    rsp = v7511;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6911;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6924;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6937;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6643;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6663;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6714;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6983;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6810;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6834;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7049;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7127;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7158;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7189;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7592;

    // 0x180185f47: mov rsi, r9
    rsi = v8038;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8024;

    // 0x180185f57: mov r15, rcx
    r15 = v8024;

    // 0x180185f5a: imul r15, r14
    r15 = t150;

    // 0x180185f5e: mov r13, r15
    r13 = v8188;

    // 0x180185f61: shr r13, 0x20
    r13 = t151;

    // 0x180185f65: mov rbx, r15
    rbx = v8188;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t152;

    // 0x180185f6c: mov r12, r13
    r12 = v8194;

    // 0x180185f6f: mov ecx, ebx
    rcx = t153;

    // 0x180185f71: shr r12, cl
    r12 = t154;

    // 0x180185f74: xor r12, r15
    r12 = t155;

    // 0x180185f77: imul r12, r14
    r12 = t156;

    // 0x180185f7b: xor r12, rdi
    r12 = t157;

    // 0x180185f7e: shl rsi, 9
    rsi = t158;

    // 0x180185f82: or rsi, r8
    rsi = t159;

    // 0x180185f97: mov ecx, ebx
    rcx = t160;

    // 0x180185f99: shr r13, cl
    r13 = t161;

    // 0x180185f9c: xor r15, r13
    r15 = t162;

    // 0x180185f9f: imul r15, r14
    r15 = t163;

    // 0x180185fa3: xor r15, rdi
    r15 = t164;

    // 0x180185fb0: imul rax, r12
    rax = t165;

    // 0x180185fbb: neg rax
    rax = t166;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t167;

    // 0x180185fd7: neg rax
    rax = t168;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t169;

    // 0x180185ff3: neg rax
    rax = t170;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t171;

    // 0x18018600f: neg rax
    rax = t172;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t173;

    // 0x18018602e: xor r8, rdi
    r8 = t174;

    // 0x180186031: xor r8, rax
    r8 = t175;

    // 0x18018603e: imul rax, r12
    rax = t176;

    // 0x180186049: sub r9, rax
    r9 = t177;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee7f = t185;
    *(uint8_t*)0x7fff001fee7e = t186;
    *(uint8_t*)0x7fff001fee7d = t187;
    *(uint8_t*)0x7fff001fee7c = t188;
    *(uint8_t*)0x7fff001fee7b = t189;
    *(uint8_t*)0x7fff001fee7a = t190;
    *(uint8_t*)0x7fff001fee79 = t191;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001feebf = t199;
    *(uint8_t*)0x7fff001feebe = t200;
    *(uint8_t*)0x7fff001feebd = t201;
    *(uint8_t*)0x7fff001feebc = t202;
    *(uint8_t*)0x7fff001feebb = t203;
    *(uint8_t*)0x7fff001feeba = t204;
    *(uint8_t*)0x7fff001feeb9 = t205;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t206;
    *(uint8_t*)0x7fff001feec6 = t207;
    *(uint8_t*)0x7fff001feec5 = t208;
    *(uint8_t*)0x7fff001feec4 = t209;
    *(uint8_t*)0x7fff001feec3 = t210;
    *(uint8_t*)0x7fff001feec2 = t211;
    *(uint8_t*)0x7fff001feec1 = t212;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t213;
    *(uint8_t*)0x7fff001feee6 = t214;
    *(uint8_t*)0x7fff001feee5 = t215;
    *(uint8_t*)0x7fff001feee4 = t216;
    *(uint8_t*)0x7fff001feee3 = t217;
    *(uint8_t*)0x7fff001feee2 = t218;
    *(uint8_t*)0x7fff001feee1 = t219;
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
    *(uint8_t*)0x7fff001feeff = t220;
    *(uint8_t*)0x7fff001feefe = t221;
    *(uint8_t*)0x7fff001feefd = t222;
    *(uint8_t*)0x7fff001feefc = t223;
    *(uint8_t*)0x7fff001feefb = t224;
    *(uint8_t*)0x7fff001feefa = t225;
    *(uint8_t*)0x7fff001feef9 = t226;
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
    *(uint8_t*)0x7fff001fef0f = t227;
    *(uint8_t*)0x7fff001fef0e = t228;
    *(uint8_t*)0x7fff001fef0d = t229;
    *(uint8_t*)0x7fff001fef0c = t230;
    *(uint8_t*)0x7fff001fef0b = t231;
    *(uint8_t*)0x7fff001fef0a = t232;
    *(uint8_t*)0x7fff001fef09 = t233;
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
    *(uint8_t*)0x7fff001fef37 = t234;
    *(uint8_t*)0x7fff001fef36 = t235;
    *(uint8_t*)0x7fff001fef35 = t236;
    *(uint8_t*)0x7fff001fef34 = t237;
    *(uint8_t*)0x7fff001fef33 = t238;
    *(uint8_t*)0x7fff001fef32 = t239;
    *(uint8_t*)0x7fff001fef31 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef7f = t248;
    *(uint8_t*)0x7fff001fef7e = t249;
    *(uint8_t*)0x7fff001fef7d = t250;
    *(uint8_t*)0x7fff001fef7c = t251;
    *(uint8_t*)0x7fff001fef7b = t252;
    *(uint8_t*)0x7fff001fef7a = t253;
    *(uint8_t*)0x7fff001fef79 = t254;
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
    *(uint8_t*)0x7fff001fefbf = t255;
    *(uint8_t*)0x7fff001fefbe = t256;
    *(uint8_t*)0x7fff001fefbd = t257;
    *(uint8_t*)0x7fff001fefbc = t258;
    *(uint8_t*)0x7fff001fefbb = t259;
    *(uint8_t*)0x7fff001fefba = t260;
    *(uint8_t*)0x7fff001fefb9 = t261;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dd7c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018b472: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018b47d: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x26b6f64f92b392c5db12793587aef923;

    // 0x18018b493: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1811f0e5d: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811f0e91: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa06c262df9419a5e;

    // 0x1811f0e98: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1811f0eb0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe23693fd524fb724;

    // 0x1811f0ec1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe23693fd524fb723;

    // 0x1811f0ec4: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x93;
    *(uint8_t*)0x7fff001fedf6 = 0x91;
    *(uint8_t*)0x7fff001fedf5 = 0x43;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0x8c;
    *(uint8_t*)0x7fff001fedf2 = 0x49;
    *(uint8_t*)0x7fff001fedf1 = 0x33;
    *(uint64_t*)0x7fff001fedf0 = v2815;

    // 0x1811f0ed0: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x1811f0fd6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3206;

    // 0x1811f0fea: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t262;
    *(uint8_t*)0x7fff001fed8e = t263;
    *(uint8_t*)0x7fff001fed8d = t264;
    *(uint8_t*)0x7fff001fed8c = t265;
    *(uint8_t*)0x7fff001fed8b = t266;
    *(uint8_t*)0x7fff001fed8a = t267;
    *(uint8_t*)0x7fff001fed89 = t268;
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x1811f1026: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3306;

    // 0x1811f106d: cmp r11, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x1811f1074: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3410;

    // 0x1811f1080: and ecx, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x1811f1085: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t271;
    *(uint8_t*)0x7fff001fedb6 = t272;
    *(uint8_t*)0x7fff001fedb5 = t273;
    *(uint8_t*)0x7fff001fedb4 = t274;
    *(uint8_t*)0x7fff001fedb3 = t275;
    *(uint8_t*)0x7fff001fedb2 = t276;
    *(uint8_t*)0x7fff001fedb1 = t277;
    *(uint64_t*)0x7fff001fedb0 = v3428;

    // 0x1811f117d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb91180260812f99c;

    // 0x1811f1184: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x48;
    *(uint8_t*)0x7fff001fed5e = 0x27;
    *(uint8_t*)0x7fff001fed5d = 0xc3;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0xb9;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3725;

    // 0x1811f1190: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t278;
    *(uint8_t*)0x7fff001fedde = t279;
    *(uint8_t*)0x7fff001feddd = t280;
    *(uint8_t*)0x7fff001feddc = t281;
    *(uint8_t*)0x7fff001feddb = t282;
    *(uint8_t*)0x7fff001fedda = t283;
    *(uint8_t*)0x7fff001fedd9 = t284;
    *(uint64_t*)0x7fff001fedd8 = v3738;

    // 0x1811f1199: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t285;
    *(uint8_t*)0x7fff001fedd6 = t286;
    *(uint8_t*)0x7fff001fedd5 = t287;
    *(uint8_t*)0x7fff001fedd4 = t288;
    *(uint8_t*)0x7fff001fedd3 = t289;
    *(uint8_t*)0x7fff001fedd2 = t290;
    *(uint8_t*)0x7fff001fedd1 = t291;
    *(uint64_t*)0x7fff001fedd0 = v3751;

    // 0x1811f11a2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v3764;

    // 0x1811f11ae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t292;
    *(uint8_t*)0x7fff001fedbe = t293;
    *(uint8_t*)0x7fff001fedbd = t294;
    *(uint8_t*)0x7fff001fedbc = t295;
    *(uint8_t*)0x7fff001fedbb = t296;
    *(uint8_t*)0x7fff001fedba = t297;
    *(uint8_t*)0x7fff001fedb9 = t298;
    *(uint64_t*)0x7fff001fedb8 = v3777;

    // 0x1811f11ba: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t299;
    *(uint8_t*)0x7fff001fed76 = t300;
    *(uint8_t*)0x7fff001fed75 = t301;
    *(uint8_t*)0x7fff001fed74 = t302;
    *(uint8_t*)0x7fff001fed73 = t303;
    *(uint8_t*)0x7fff001fed72 = t304;
    *(uint8_t*)0x7fff001fed71 = t305;
    *(uint64_t*)0x7fff001fed70 = v3790;

    // 0x1811f11c9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3803;

    // 0x1811f11d8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v3816;

    // 0x1811f11e7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t313;
    *(uint8_t*)0x7fff001fee16 = t314;
    *(uint8_t*)0x7fff001fee15 = t315;
    *(uint8_t*)0x7fff001fee14 = t316;
    *(uint8_t*)0x7fff001fee13 = t317;
    *(uint8_t*)0x7fff001fee12 = t318;
    *(uint8_t*)0x7fff001fee11 = t319;
    *(uint64_t*)0x7fff001fee10 = v3829;

    // 0x1811f11f3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t320;
    *(uint8_t*)0x7fff001fecee = t321;
    *(uint8_t*)0x7fff001feced = t322;
    *(uint8_t*)0x7fff001fecec = t323;
    *(uint8_t*)0x7fff001feceb = t324;
    *(uint8_t*)0x7fff001fecea = t325;
    *(uint8_t*)0x7fff001fece9 = t326;
    *(uint64_t*)0x7fff001fece8 = v3842;

    // 0x1811f1202: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3855;

    // 0x1811f1211: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t327;
    *(uint8_t*)0x7fff001fecd6 = t328;
    *(uint8_t*)0x7fff001fecd5 = t329;
    *(uint8_t*)0x7fff001fecd4 = t330;
    *(uint8_t*)0x7fff001fecd3 = t331;
    *(uint8_t*)0x7fff001fecd2 = t332;
    *(uint8_t*)0x7fff001fecd1 = t333;
    *(uint64_t*)0x7fff001fecd0 = v3868;

    // 0x1811f1220: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t334;
    *(uint8_t*)0x7fff001fecce = t335;
    *(uint8_t*)0x7fff001feccd = t336;
    *(uint8_t*)0x7fff001feccc = t337;
    *(uint8_t*)0x7fff001feccb = t338;
    *(uint8_t*)0x7fff001fecca = t339;
    *(uint8_t*)0x7fff001fecc9 = t340;
    *(uint64_t*)0x7fff001fecc8 = v3881;

    // 0x1811f122f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3894;

    // 0x1811f123e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3907;

    // 0x1811f124d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3920;

    // 0x1811f125c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x87;
    *(uint8_t*)0x7fff001fecb2 = 0xae;
    *(uint8_t*)0x7fff001fecb1 = 0xf9;
    *(uint64_t*)0x7fff001fecb0 = v3933;

    // 0x1811f1271: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3948;

    // 0x1811f1286: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3963;

    // 0x1811f129a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3980;

    // 0x1811f12d0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xe1;
    *(uint8_t*)0x7fff001fecae = 0x12;
    *(uint8_t*)0x7fff001fecad = 0x3d;
    *(uint8_t*)0x7fff001fecac = 0x74;
    *(uint8_t*)0x7fff001fecab = 0x88;
    *(uint8_t*)0x7fff001fecaa = 0xe4;
    *(uint8_t*)0x7fff001feca9 = 0x4d;
    *(uint64_t*)0x7fff001feca8 = v4051;

    // 0x1811f13a5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4294;

    // 0x1811f13c4: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4328;

    // 0x1811f13d1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4348;

    // 0x1811f13db: mov dword ptr [rbp - 0x88], r14d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1811f13e5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4324;

    // 0x1811f13e9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t341;
    *(uint8_t*)0x7fff001fee06 = t342;
    *(uint8_t*)0x7fff001fee05 = t343;
    *(uint8_t*)0x7fff001fee04 = t344;
    *(uint8_t*)0x7fff001fee03 = t345;
    *(uint8_t*)0x7fff001fee02 = t346;
    *(uint8_t*)0x7fff001fee01 = t347;
    *(uint64_t*)0x7fff001fee00 = v4314;

    // 0x1811f13fe: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4415;

    // 0x1811f1405: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xf7;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0x6e;
    *(uint8_t*)0x7fff001fed04 = 0xf1;
    *(uint8_t*)0x7fff001fed03 = 0x7b;
    *(uint8_t*)0x7fff001fed02 = 0x47;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v4430;

    // 0x1811f1450: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd;
    *(uint8_t*)0x7fff001fed1e = 0x37;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x85;
    *(uint8_t*)0x7fff001fed1b = 0x3f;
    *(uint8_t*)0x7fff001fed1a = 0x2;
    *(uint8_t*)0x7fff001fed19 = 0xb;
    *(uint64_t*)0x7fff001fed18 = v4519;

    // 0x1811f1467: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4543;

    // 0x1811f14d9: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1811f153f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4809;

    // 0x1811f1554: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8ac1cc65d1e400a1;

    // 0x1811f155a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811f159c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x86246147b8058002;

    // 0x1811f15a3: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4926;

    // 0x1811f15b7: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4853;

    // 0x1811f15f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7fd07f7f02c87ad6;

    // 0x1811f15fb: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1811f1630: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0xb8;
    *(uint8_t*)0x7fff001fecf6 = 0x10;
    *(uint8_t*)0x7fff001fecf5 = 0x24;
    *(uint8_t*)0x7fff001fecf4 = 0x8b;
    *(uint8_t*)0x7fff001fecf3 = 0x13;
    *(uint8_t*)0x7fff001fecf2 = 0x32;
    *(uint8_t*)0x7fff001fecf1 = 0xe2;
    *(uint64_t*)0x7fff001fecf0 = v5101;

    // 0x1811f1680: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v5218;

    // 0x1811f16eb: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t355;
    *(uint8_t*)0x7fff001fee1e = t356;
    *(uint8_t*)0x7fff001fee1d = t357;
    *(uint8_t*)0x7fff001fee1c = t358;
    *(uint8_t*)0x7fff001fee1b = t359;
    *(uint8_t*)0x7fff001fee1a = t360;
    *(uint8_t*)0x7fff001fee19 = t361;
    *(uint64_t*)0x7fff001fee18 = v5348;

    // 0x1811f170a: mov esi, r11d
    *(bytes<0>*)<sym> = t362;

    // 0x1811f171a: mov ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x1811f172e: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t364;
    *(uint8_t*)0x7fff001fede6 = t365;
    *(uint8_t*)0x7fff001fede5 = t366;
    *(uint8_t*)0x7fff001fede4 = t367;
    *(uint8_t*)0x7fff001fede3 = t368;
    *(uint8_t*)0x7fff001fede2 = t369;
    *(uint8_t*)0x7fff001fede1 = t370;
    *(uint64_t*)0x7fff001fede0 = v5429;

    // 0x1811f1754: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5479;

    // 0x1811f1775: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t371;
    *(uint8_t*)0x7fff001fedde = t372;
    *(uint8_t*)0x7fff001feddd = t373;
    *(uint8_t*)0x7fff001feddc = t374;
    *(uint8_t*)0x7fff001feddb = t375;
    *(uint8_t*)0x7fff001fedda = t376;
    *(uint8_t*)0x7fff001fedd9 = t377;
    *(uint64_t*)0x7fff001fedd8 = v5526;

    // 0x1811f1780: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v5548;

    // 0x1811f1794: cmp rsi, r8
    *(bytes<0>*)<sym> = t385;

    // 0x1811f179e: cmp r8, rdx
    *(bytes<0>*)<sym> = t386;

    // 0x1811f17a1: sbb r9d, 0
    *(bytes<0>*)<sym> = t387;

    // 0x1811f17d4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5207;

    // 0x1811f17e2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v5701;

    // 0x1811f182c: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5813;

    // 0x1811f1841: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5853;

    // 0x1811f184f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t395;
    *(uint8_t*)0x7fff001fedbe = t396;
    *(uint8_t*)0x7fff001fedbd = t397;
    *(uint8_t*)0x7fff001fedbc = t398;
    *(uint8_t*)0x7fff001fedbb = t399;
    *(uint8_t*)0x7fff001fedba = t400;
    *(uint8_t*)0x7fff001fedb9 = t401;
    *(uint64_t*)0x7fff001fedb8 = v5877;

    // 0x1811f18d6: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t402;
    *(uint8_t*)0x7fff001fed3e = t403;
    *(uint8_t*)0x7fff001fed3d = t404;
    *(uint8_t*)0x7fff001fed3c = t405;
    *(uint8_t*)0x7fff001fed3b = t406;
    *(uint8_t*)0x7fff001fed3a = t407;
    *(uint8_t*)0x7fff001fed39 = t408;
    *(uint64_t*)0x7fff001fed38 = v6033;

    // 0x1811f18e1: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6052;

    // 0x1811f18eb: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v6067;

    // 0x1811f18f5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v6086;

    // 0x1811f1926: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1811f192f: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f1938: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1811f1948: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6232;

    // 0x1811f195c: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f1980: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f1987: cmp dword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f1998: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f19af: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f19bb: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f19c2: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811f1aba: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t423;
    *(uint8_t*)0x7fff001fee16 = t424;
    *(uint8_t*)0x7fff001fee15 = t425;
    *(uint8_t*)0x7fff001fee14 = t426;
    *(uint8_t*)0x7fff001fee13 = t427;
    *(uint8_t*)0x7fff001fee12 = t428;
    *(uint8_t*)0x7fff001fee11 = t429;
    *(uint64_t*)0x7fff001fee10 = v6734;

    // 0x1811f1b66: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t430;
    *(uint8_t*)0x7fff001fee46 = t431;
    *(uint8_t*)0x7fff001fee45 = t432;
    *(uint8_t*)0x7fff001fee44 = t433;
    *(uint8_t*)0x7fff001fee43 = t434;
    *(uint8_t*)0x7fff001fee42 = t435;
    *(uint8_t*)0x7fff001fee41 = t436;
    *(uint64_t*)0x7fff001fee40 = v6898;

    // 0x1811f1b6e: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v6911;

    // 0x1811f1b77: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t444;
    *(uint8_t*)0x7fff001fee7e = t445;
    *(uint8_t*)0x7fff001fee7d = t446;
    *(uint8_t*)0x7fff001fee7c = t447;
    *(uint8_t*)0x7fff001fee7b = t448;
    *(uint8_t*)0x7fff001fee7a = t449;
    *(uint8_t*)0x7fff001fee79 = t450;
    *(uint64_t*)0x7fff001fee78 = v6924;

    // 0x1811f1b80: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t451;
    *(uint8_t*)0x7fff001feebe = t452;
    *(uint8_t*)0x7fff001feebd = t453;
    *(uint8_t*)0x7fff001feebc = t454;
    *(uint8_t*)0x7fff001feebb = t455;
    *(uint8_t*)0x7fff001feeba = t456;
    *(uint8_t*)0x7fff001feeb9 = t457;
    *(uint64_t*)0x7fff001feeb8 = v6937;

    // 0x1811f1b85: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t458;
    *(uint8_t*)0x7fff001feec6 = t459;
    *(uint8_t*)0x7fff001feec5 = t460;
    *(uint8_t*)0x7fff001feec4 = t461;
    *(uint8_t*)0x7fff001feec3 = t462;
    *(uint8_t*)0x7fff001feec2 = t463;
    *(uint8_t*)0x7fff001feec1 = t464;
    *(uint64_t*)0x7fff001feec0 = v6643;

    // 0x1811f1b8d: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6663;

    // 0x1811f1b95: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t465;
    *(uint8_t*)0x7fff001feee6 = t466;
    *(uint8_t*)0x7fff001feee5 = t467;
    *(uint8_t*)0x7fff001feee4 = t468;
    *(uint8_t*)0x7fff001feee3 = t469;
    *(uint8_t*)0x7fff001feee2 = t470;
    *(uint8_t*)0x7fff001feee1 = t471;
    *(uint64_t*)0x7fff001feee0 = v6714;

    // 0x1811f1ba1: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t472;
    *(uint8_t*)0x7fff001fef0e = t473;
    *(uint8_t*)0x7fff001fef0d = t474;
    *(uint8_t*)0x7fff001fef0c = t475;
    *(uint8_t*)0x7fff001fef0b = t476;
    *(uint8_t*)0x7fff001fef0a = t477;
    *(uint8_t*)0x7fff001fef09 = t478;
    *(uint64_t*)0x7fff001fef08 = v6983;

    // 0x1811f1ba9: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v6810;

    // 0x1811f1bb1: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v6834;

    // 0x1811f1bd3: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v7049;

    // 0x1811f1c15: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t500;
    *(uint8_t*)0x7fff001fef7e = t501;
    *(uint8_t*)0x7fff001fef7d = t502;
    *(uint8_t*)0x7fff001fef7c = t503;
    *(uint8_t*)0x7fff001fef7b = t504;
    *(uint8_t*)0x7fff001fef7a = t505;
    *(uint8_t*)0x7fff001fef79 = t506;
    *(uint64_t*)0x7fff001fef78 = v7127;

    // 0x1811f1c39: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7158;

    // 0x1811f1c9d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7240;

    // 0x1811f1d7a: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t507;
    *(uint8_t*)0x7fff001fefbe = t508;
    *(uint8_t*)0x7fff001fefbd = t509;
    *(uint8_t*)0x7fff001fefbc = t510;
    *(uint8_t*)0x7fff001fefbb = t511;
    *(uint8_t*)0x7fff001fefba = t512;
    *(uint8_t*)0x7fff001fefb9 = t513;
    *(uint64_t*)0x7fff001fefb8 = v7189;

    // 0x1811f1d8f: mov qword ptr [r12 + 0x180], r11
    *(uint64_t*)0x7fff001fefc0 = v7540;

    // 0x1811f1d97: mov qword ptr [r12 + 0x188], rbx
    *(uint64_t*)0x7fff001fefc8 = v7548;

    // 0x1811f1dbf: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7592;

    // 0x1811f1e74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7769;

    // 0x1803c5a97: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5a9c;

    // 0x1803c5aa4: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1803c5aa9;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t514;
    *(uint8_t*)0x7fff001feff6 = t515;
    *(uint8_t*)0x7fff001feff5 = t516;
    *(uint8_t*)0x7fff001feff4 = t517;
    *(uint8_t*)0x7fff001feff3 = t518;
    *(uint8_t*)0x7fff001feff2 = t519;
    *(uint8_t*)0x7fff001feff1 = t520;
    *(uint64_t*)0x7fff001feff0 = v8032;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t521;
    *(uint8_t*)0x7fff001fefee = t522;
    *(uint8_t*)0x7fff001fefed = t523;
    *(uint8_t*)0x7fff001fefec = t524;
    *(uint8_t*)0x7fff001fefeb = t525;
    *(uint8_t*)0x7fff001fefea = t526;
    *(uint8_t*)0x7fff001fefe9 = t527;
    *(uint64_t*)0x7fff001fefe8 = v8036;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t528;
    *(uint8_t*)0x7fff001fefe6 = t529;
    *(uint8_t*)0x7fff001fefe5 = t530;
    *(uint8_t*)0x7fff001fefe4 = t531;
    *(uint8_t*)0x7fff001fefe3 = t532;
    *(uint8_t*)0x7fff001fefe2 = t533;
    *(uint8_t*)0x7fff001fefe1 = t534;
    *(uint64_t*)0x7fff001fefe0 = v8056;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v8046;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t542;
    *(uint8_t*)0x7fff001fefd6 = t543;
    *(uint8_t*)0x7fff001fefd5 = t544;
    *(uint8_t*)0x7fff001fefd4 = t545;
    *(uint8_t*)0x7fff001fefd3 = t546;
    *(uint8_t*)0x7fff001fefd2 = t547;
    *(uint8_t*)0x7fff001fefd1 = t548;
    *(uint64_t*)0x7fff001fefd0 = v8052;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t549;
    *(uint8_t*)0x7fff001fefce = t550;
    *(uint8_t*)0x7fff001fefcd = t551;
    *(uint8_t*)0x7fff001fefcc = t552;
    *(uint8_t*)0x7fff001fefcb = t553;
    *(uint8_t*)0x7fff001fefca = t554;
    *(uint8_t*)0x7fff001fefc9 = t555;
    *(uint64_t*)0x7fff001fefc8 = v8010;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t556;
    *(uint8_t*)0x7fff001fefc6 = t557;
    *(uint8_t*)0x7fff001fefc5 = t558;
    *(uint8_t*)0x7fff001fefc4 = t559;
    *(uint8_t*)0x7fff001fefc3 = t560;
    *(uint8_t*)0x7fff001fefc2 = t561;
    *(uint8_t*)0x7fff001fefc1 = t562;
    *(uint64_t*)0x7fff001fefc0 = v8044;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;
```
