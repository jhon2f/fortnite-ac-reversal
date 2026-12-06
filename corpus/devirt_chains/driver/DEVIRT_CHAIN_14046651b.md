# Devirtualized pseudocode — chain driver_14046651b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046651b` |
| seed | `0x9acb14c7e4513e01` |
| insns_emulated | `3761` |
| expected_insns | `1060` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 6461 |
| stmts after lifting | 2363 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 661 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef92
```

## CSE common sub-expressions

```
    t1 = (v3001 + v2993)
    t2 = (v2993 + v2054)
    t3 = (v3062 + v3041)
    t4 = (v2933 + v2055)
    t5 = (v3240 + v3388)
    t6 = (v3242 + v3388)
    t7 = (v3464 - v2855)
    t8 = (v3489 + v3468)
    t9 = (v3504 + v3496)
   t10 = (v3729 - v3466)
   t11 = -(v3739)
   t12 = (v3760 - v3727)
   t13 = (v3863 + v3731)
   t14 = (v3225 + v3890)
   t15 = -(v3897)
   t16 = (v3905 + v2795)
   t17 = (v3913 + 0xfffffffffffffea0)
   t18 = (v3923 + v3915)
   t19 = (v3890 + v3468)
   t20 = (v4280 + v4272)
   t21 = (v4282 + v4268)
   t22 = (v4480 ^ v4476)
   t23 = (v4482 * v4476)
   t24 = (v4493 >> 0x3c)
   t25 = (v4502 >> 0x20)
   t26 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t27 = (v4511 ^ v4489)
   t28 = (v4526 * v4476)
   t29 = (v4539 ^ v4537)
   t30 = (v4543 * v4537)
   t31 = (v4554 >> 0x3c)
   t32 = (v4563 >> 0x20)
   t33 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t34 = (v4572 ^ v4550)
   t35 = (v4588 ^ v4586)
   t36 = (v4590 * v4586)
   t37 = (v4601 >> 0x3c)
   t38 = (v4610 >> 0x20)
   t39 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t40 = (v4579 * v4537)
   t41 = (v4619 ^ v4597)
   t42 = (v4630 * v4586)
   t43 = (v4626 ^ v4533)
   t44 = (v4663 + v4645)
   t45 = (v4637 ^ v4533)
   t46 = (v4680 ^ v4673)
   t47 = concat(0x0, ((v4694 == 0) ? 0x1 : 0x0))
   t48 = (v4711 ^ v4709)
   t49 = (v4713 * v4709)
   t50 = (v4724 >> 0x3c)
   t51 = (v4733 >> 0x20)
   t52 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t53 = (v4742 ^ v4720)
   t54 = (v4749 * v4709)
   t55 = (v4756 ^ v4533)
   t56 = (v4767 ^ v4760)
   t57 = concat(0x0, ((v4781 == 0) ? 0x1 : 0x0))
   t58 = (v4776 | v4689)
   t59 = concat(0x0, ((v4808 == 1) ? 0x1 : 0x0))
   t60 = (v4829 ^ v4827)
   t61 = (v4831 * v4827)
   t62 = (v4842 >> 0x3c)
   t63 = (v4851 >> 0x20)
   t64 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t65 = (v4860 ^ v4838)
   t66 = (v4880 * v4827)
   t67 = (v4887 ^ v4533)
   t68 = concat(0x0, ((v4913 == 0) ? 0x1 : 0x0))
   t69 = concat(0x0, ((v4913 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4932)
   t71 = (v4957 ^ v4953)
   t72 = (v4959 * v4953)
   t73 = (v4970 >> 0x3c)
   t74 = (v4979 >> 0x20)
   t75 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t76 = (v4997 ^ v4995)
   t77 = (v5001 * v4995)
   t78 = (v5012 >> 0x3c)
   t79 = (v5021 >> 0x20)
   t80 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
   t81 = (v4988 ^ v4966)
   t82 = (v5037 * v4953)
   t83 = (v5030 ^ v5008)
   t84 = (v5048 * v4995)
   t85 = (v5055 ^ v5044)
   t86 = (v5066 ^ v5059)
   t87 = (v5077 ^ v5075)
   t88 = (v5079 * v5075)
   t89 = (v5090 >> 0x3c)
   t90 = (v5099 >> 0x20)
   t91 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
   t92 = (v5108 ^ v5086)
   t93 = (v5115 * v5075)
   t94 = (v5122 ^ v5044)
   t95 = (v5133 ^ v5126)
   t96 = (v4665 * v4940)
   t97 = (v5170 - v5142)
   t98 = (v5135 | v5068)
   t99 = concat(0x0, ((v5189 == 1) ? 0x1 : 0x0))
  t100 = (v5195 ^ v5193)
  t101 = (v5197 * v5193)
  t102 = (v5208 >> 0x3c)
  t103 = (v5217 >> 0x20)
  t104 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t105 = (v5226 ^ v5204)
  t106 = (v5233 * v5193)
  t107 = concat(0x0, (0x1 & ((v5189 == 1) ? 0x1 : 0x0)))
  t108 = (v5240 ^ v5044)
  t109 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
  t110 = (v5281 ^ v5279)
  t111 = (v5283 * v5279)
  t112 = (v5294 >> 0x3c)
  t113 = (v5303 >> 0x20)
  t114 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
  t115 = zext<?>(v5320)
  t116 = zext<?>(v5323)
  t117 = (v5312 ^ v5290)
  t118 = (v5342 * v5279)
  t119 = (v5349 ^ v5044)
  t120 = (v5180 + v5142)
  t121 = (v5353 - v5360)
  t122 = (v5418 + v5368)
  t123 = (v5420 * v5324)
  t124 = (v5432 - v5360)
  t125 = (v5434 - v5428)
  t126 = (v5782 - v5360)
  t127 = (v5789 - v5428)
  t128 = (v5797 - v5680)
  t129 = (v5813 + v5805)
  t130 = (v5883 - v5360)
  t131 = (v5905 - v5428)
  t132 = (v5913 - v5680)
  t133 = (v5921 - v5901)
  t134 = (v5937 + v5929)
  t135 = (v5360 + v3121)
  t136 = (v5947 + v5428)
  t137 = (v5955 + v5680)
  t138 = (v5963 + v5901)
  t139 = (v5979 + v5971)
  t140 = (v5981 + v6002)
  t141 = (v6027 | v6029)
  t142 = (v6031 | v6049)
  t143 = (v6058 * v6051)
  t144 = (v6064 - v6060)
  t145 = (v6060 + v2973)
  t146 = (v6082 + v6074)
  t147 = (v6084 + v6163)
  t148 = (v6025 | v6049)
  t149 = (v6217 | v6128)
  t150 = (v6231 * v6224)
  t151 = (v6224 * v3064)
  t152 = (v6263 * v6215)
  t153 = (v6253 + v6271)
  t154 = -(v6283)
  t155 = (v6329 + v6249)
  t156 = (v6233 + v6196)
  t157 = (v6237 + v2891)
  t158 = (v6447 * v6345)
  t159 = (v6255 - v6271)
  t160 = (v6271 + v3326)
  t161 = (v6727 - v6449)
  t162 = (v6751 - v6449)
  t163 = (v6735 + v6449)
  t164 = (v6787 - v6783)
  t165 = (v6753 - v6783)
  t166 = (v6761 + v6783)
  t167 = (v6803 - v6821)
  t168 = (v6811 + v6821)
  t169 = (v6833 + v6843)
  t170 = (v6051 * v3426)
  t171 = (v7185 - v6868)
  t172 = (v6868 + v6196)
  t173 = (v7223 - v7254)
  t174 = (v7238 - v7254)
  t175 = (v7195 + v7254)
  t176 = (v7266 - v7282)
  t177 = (v7274 + v7282)
  t178 = (v7294 + v7302)
  t179 = (v7325 + v7327)
  t180 = (v7337 * v7329)
  t181 = (v7343 - v7339)
  t182 = (v7329 - v7339)
  t183 = (v7339 + v2891)
  t184 = (v7345 * v6031)
  t185 = (v7353 - v7369)
  t186 = (v7361 + v7369)
  t187 = (v7381 + v7389)
  t188 = (v7412 | v4783)
  t189 = (v7421 | v7414)
  t190 = (v7423 | v5324)
  t191 = (v7430 | v6121)
  t192 = (v7444 * v7437)
  t193 = (v7450 + v7446)
  t194 = -(v7475)
  t195 = (v7475 + v7487)
  t196 = (v7493 - v7487)
  t197 = (v7503 - v7487)
  t198 = (v7511 + v7535)
  t199 = (v7527 - v7535)
  t200 = (v7557 + v7541)
  t201 = (v7582 * v7437)
  t202 = (v7588 + v7584)
  t203 = (v7649 - v7651)
  t204 = (v7725 - v7661)
  t205 = (v7727 + v7708)
  t206 = (v7727 + v7771)
  t207 = (v7779 - v7737)
  t208 = (v7661 + v7651)
  t209 = (v7795 + v7737)
  t210 = (v7803 + v7813)
  t211 = (v7836 * v7838)
  t212 = (v7840 - v7651)
  t213 = (v7846 * v7854)
  t214 = (v7844 + v7856)
  t215 = (v7870 - v7856)
  t216 = (v7880 + v7872)
  t217 = (v7882 * v7890)
  t218 = (v7868 + v7892)
  t219 = (v7872 - v7892)
  t220 = (v7641 + v7904)
  t221 = (v7904 - v7920)
  t222 = (v7708 + v7924)
  t223 = (v7924 + v7771)
  t224 = (v7944 - v7940)
  t225 = (v7920 + v7896)
  t226 = (v7964 + v7940)
  t227 = (v7972 + v7960)
  t228 = (v8001 + v4645)
  t229 = (v8028 * v7854)
  t230 = (v8034 * v7854)
  t231 = (v8040 + v8036)
  t232 = (v8042 * v7890)
  t233 = (v8036 - v8050)
  t234 = (v8062 + v8054)
  t235 = (v8030 + v3147)
  t236 = (v8076 + v8050)
  t237 = (v8084 + v8072)
  t238 = (v8100 + v8092)
  t239 = (v8102 + v6006)
  t240 = (v8272 * v8270)
  t241 = (v8278 >> 0x20)
  t242 = (v8287 >> 0x3c)
  t243 = (v8280 >> (zext<64>(extract<7:0>(v8289)) & 0x3f))
  t244 = (v8296 ^ v8274)
  t245 = (v8303 * v8270)
  t246 = (v8310 ^ v8268)
  t247 = (v8321 * v8314)
  t248 = (v8327 ^ v8268)
  t249 = (v8329 ^ v8323)
  t250 = (v8343 * v8314)
  t251 = (v8349 ^ v8345)
  t252 = (v8358 * v8314)
  t253 = (v8364 - v8360)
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
  t338 = extract<63:56>(v3003)
  t339 = extract<55:48>(v3003)
  t340 = extract<47:40>(v3003)
  t341 = extract<39:32>(v3003)
  t342 = extract<31:24>(v3003)
  t343 = extract<23:16>(v3003)
  t344 = extract<15:8>(v3003)
  t345 = extract<63:56>(v3022)
  t346 = extract<55:48>(v3022)
  t347 = extract<47:40>(v3022)
  t348 = extract<39:32>(v3022)
  t349 = extract<31:24>(v3022)
  t350 = extract<23:16>(v3022)
  t351 = extract<15:8>(v3022)
  t352 = extract<63:56>(v3064)
  t353 = extract<55:48>(v3064)
  t354 = extract<47:40>(v3064)
  t355 = extract<39:32>(v3064)
  t356 = extract<31:24>(v3064)
  t357 = extract<23:16>(v3064)
  t358 = extract<15:8>(v3064)
  t359 = extract<63:56>(v3083)
  t360 = extract<55:48>(v3083)
  t361 = extract<47:40>(v3083)
  t362 = extract<39:32>(v3083)
  t363 = extract<31:24>(v3083)
  t364 = extract<23:16>(v3083)
  t365 = extract<15:8>(v3083)
  t366 = extract<63:56>(v3186)
  t367 = extract<55:48>(v3186)
  t368 = extract<47:40>(v3186)
  t369 = extract<39:32>(v3186)
  t370 = extract<31:24>(v3186)
  t371 = extract<23:16>(v3186)
  t372 = extract<15:8>(v3186)
  t373 = extract<63:56>(v3212)
  t374 = extract<55:48>(v3212)
  t375 = extract<47:40>(v3212)
  t376 = extract<39:32>(v3212)
  t377 = extract<31:24>(v3212)
  t378 = extract<23:16>(v3212)
  t379 = extract<15:8>(v3212)
  t380 = extract<63:56>(v3227)
  t381 = extract<55:48>(v3227)
  t382 = extract<47:40>(v3227)
  t383 = extract<39:32>(v3227)
  t384 = extract<31:24>(v3227)
  t385 = extract<23:16>(v3227)
  t386 = extract<15:8>(v3227)
  t387 = extract<63:56>(v3407)
  t388 = extract<55:48>(v3407)
  t389 = extract<47:40>(v3407)
  t390 = extract<39:32>(v3407)
  t391 = extract<31:24>(v3407)
  t392 = extract<23:16>(v3407)
  t393 = extract<15:8>(v3407)
  t394 = extract<63:56>(v3426)
  t395 = extract<55:48>(v3426)
  t396 = extract<47:40>(v3426)
  t397 = extract<39:32>(v3426)
  t398 = extract<31:24>(v3426)
  t399 = extract<23:16>(v3426)
  t400 = extract<15:8>(v3426)
  t401 = extract<63:56>(v3468)
  t402 = extract<55:48>(v3468)
  t403 = extract<47:40>(v3468)
  t404 = extract<39:32>(v3468)
  t405 = extract<31:24>(v3468)
  t406 = extract<23:16>(v3468)
  t407 = extract<15:8>(v3468)
  t408 = extract<63:56>(v3741)
  t409 = extract<55:48>(v3741)
  t410 = extract<47:40>(v3741)
  t411 = extract<39:32>(v3741)
  t412 = extract<31:24>(v3741)
  t413 = extract<23:16>(v3741)
  t414 = extract<15:8>(v3741)
  t415 = extract<63:56>(v4645)
  t416 = extract<55:48>(v4645)
  t417 = extract<47:40>(v4645)
  t418 = extract<39:32>(v4645)
  t419 = extract<31:24>(v4645)
  t420 = extract<23:16>(v4645)
  t421 = extract<15:8>(v4645)
  t422 = (v4891 - v4898)
  t423 = (extract<31:0>(v4930) & extract<31:0>(v4825))
  t424 = extract<63:56>(v4933)
  t425 = extract<55:48>(v4933)
  t426 = extract<47:40>(v4933)
  t427 = extract<39:32>(v4933)
  t428 = extract<31:24>(v4932)
  t429 = extract<23:16>(v4932)
  t430 = extract<15:8>(v4932)
  t431 = (v5251 - v5258)
  t432 = (0x1 & ((v5189 == 1) ? 0x1 : 0x0))
  t433 = zext<?>(v5319)
  t434 = (extract<31:0>(v5277) & v5320)
  t435 = extract<63:56>(v5324)
  t436 = extract<55:48>(v5324)
  t437 = extract<47:40>(v5324)
  t438 = extract<39:32>(v5324)
  t439 = extract<31:24>(v5323)
  t440 = extract<23:16>(v5323)
  t441 = extract<15:8>(v5323)
  t442 = extract<63:56>(v6006)
  t443 = extract<55:48>(v6006)
  t444 = extract<47:40>(v6006)
  t445 = extract<39:32>(v6006)
  t446 = extract<31:24>(v6006)
  t447 = extract<23:16>(v6006)
  t448 = extract<15:8>(v6006)
  t449 = extract<63:56>(v6031)
  t450 = extract<55:48>(v6031)
  t451 = extract<47:40>(v6031)
  t452 = extract<39:32>(v6031)
  t453 = extract<31:24>(v6031)
  t454 = extract<23:16>(v6031)
  t455 = extract<15:8>(v6031)
  t456 = extract<63:56>(v6167)
  t457 = extract<55:48>(v6167)
  t458 = extract<47:40>(v6167)
  t459 = extract<39:32>(v6167)
  t460 = extract<31:24>(v6167)
  t461 = extract<23:16>(v6167)
  t462 = extract<15:8>(v6167)
  t463 = extract<63:56>(v6337)
  t464 = extract<55:48>(v6337)
  t465 = extract<47:40>(v6337)
  t466 = extract<39:32>(v6337)
  t467 = extract<31:24>(v6337)
  t468 = extract<23:16>(v6337)
  t469 = extract<15:8>(v6337)
  t470 = extract<63:56>(v6420)
  t471 = extract<55:48>(v6420)
  t472 = extract<47:40>(v6420)
  t473 = extract<39:32>(v6420)
  t474 = extract<31:24>(v6420)
  t475 = extract<23:16>(v6420)
  t476 = extract<15:8>(v6420)
  t477 = extract<63:56>(v6660)
  t478 = extract<55:48>(v6660)
  t479 = extract<47:40>(v6660)
  t480 = extract<39:32>(v6660)
  t481 = extract<31:24>(v6660)
  t482 = extract<23:16>(v6660)
  t483 = extract<15:8>(v6660)
  t484 = extract<63:56>(v6673)
  t485 = extract<55:48>(v6673)
  t486 = extract<47:40>(v6673)
  t487 = extract<39:32>(v6673)
  t488 = extract<31:24>(v6673)
  t489 = extract<23:16>(v6673)
  t490 = extract<15:8>(v6673)
  t491 = extract<63:56>(v6686)
  t492 = extract<55:48>(v6686)
  t493 = extract<47:40>(v6686)
  t494 = extract<39:32>(v6686)
  t495 = extract<31:24>(v6686)
  t496 = extract<23:16>(v6686)
  t497 = extract<15:8>(v6686)
  t498 = extract<63:56>(v6439)
  t499 = extract<55:48>(v6439)
  t500 = extract<47:40>(v6439)
  t501 = extract<39:32>(v6439)
  t502 = extract<31:24>(v6439)
  t503 = extract<23:16>(v6439)
  t504 = extract<15:8>(v6439)
  t505 = extract<63:56>(v6847)
  t506 = extract<55:48>(v6847)
  t507 = extract<47:40>(v6847)
  t508 = extract<39:32>(v6847)
  t509 = extract<31:24>(v6847)
  t510 = extract<23:16>(v6847)
  t511 = extract<15:8>(v6847)
  t512 = extract<63:56>(v7306)
  t513 = extract<55:48>(v7306)
  t514 = extract<47:40>(v7306)
  t515 = extract<39:32>(v7306)
  t516 = extract<31:24>(v7306)
  t517 = extract<23:16>(v7306)
  t518 = extract<15:8>(v7306)
  t519 = extract<63:56>(v7393)
  t520 = extract<55:48>(v7393)
  t521 = extract<47:40>(v7393)
  t522 = extract<39:32>(v7393)
  t523 = extract<31:24>(v7393)
  t524 = extract<23:16>(v7393)
  t525 = extract<15:8>(v7393)
  t526 = extract<63:56>(v7561)
  t527 = extract<55:48>(v7561)
  t528 = extract<47:40>(v7561)
  t529 = extract<39:32>(v7561)
  t530 = extract<31:24>(v7561)
  t531 = extract<23:16>(v7561)
  t532 = extract<15:8>(v7561)
  t533 = extract<63:56>(v7817)
  t534 = extract<55:48>(v7817)
  t535 = extract<47:40>(v7817)
  t536 = extract<39:32>(v7817)
  t537 = extract<31:24>(v7817)
  t538 = extract<23:16>(v7817)
  t539 = extract<15:8>(v7817)
  t540 = extract<63:56>(v7980)
  t541 = extract<55:48>(v7980)
  t542 = extract<47:40>(v7980)
  t543 = extract<39:32>(v7980)
  t544 = extract<31:24>(v7980)
  t545 = extract<23:16>(v7980)
  t546 = extract<15:8>(v7980)
  t547 = extract<63:56>(v8009)
  t548 = extract<55:48>(v8009)
  t549 = extract<47:40>(v8009)
  t550 = extract<39:32>(v8009)
  t551 = extract<31:24>(v8009)
  t552 = extract<23:16>(v8009)
  t553 = extract<15:8>(v8009)
  t554 = extract<63:56>(v8164)
  t555 = extract<55:48>(v8164)
  t556 = extract<47:40>(v8164)
  t557 = extract<39:32>(v8164)
  t558 = extract<31:24>(v8164)
  t559 = extract<23:16>(v8164)
  t560 = extract<15:8>(v8164)
  t561 = extract<63:56>(v8196)
  t562 = extract<55:48>(v8196)
  t563 = extract<47:40>(v8196)
  t564 = extract<39:32>(v8196)
  t565 = extract<31:24>(v8196)
  t566 = extract<23:16>(v8196)
  t567 = extract<15:8>(v8196)
  t568 = extract<63:56>(v8194)
  t569 = extract<55:48>(v8194)
  t570 = extract<47:40>(v8194)
  t571 = extract<39:32>(v8194)
  t572 = extract<31:24>(v8194)
  t573 = extract<23:16>(v8194)
  t574 = extract<15:8>(v8194)
  t575 = extract<7:0>(v8360)
  t576 = (0x2 * extract<7:0>(v8360))
  t577 = (0x3 * extract<7:0>(v8360))
  t578 = (0x4 * extract<7:0>(v8360))
  t579 = (0x5 * extract<7:0>(v8360))
  t580 = (0x6 * extract<7:0>(v8360))
  t581 = (0x7 * extract<7:0>(v8360))
  t582 = (0x8 * extract<7:0>(v8360))
  t583 = (0x9 * extract<7:0>(v8360))
  t584 = (0xa * extract<7:0>(v8360))
  t585 = (0xb * extract<7:0>(v8360))
  t586 = (0xc * extract<7:0>(v8360))
  t587 = (0xd * extract<7:0>(v8360))
  t588 = (0xe * extract<7:0>(v8360))
  t589 = (0xf * extract<7:0>(v8360))
  t590 = (0x10 * extract<7:0>(v8360))
  t591 = (0x11 * extract<7:0>(v8360))
  t592 = (0x12 * extract<7:0>(v8360))
  t593 = (0x13 * extract<7:0>(v8360))
  t594 = (0x14 * extract<7:0>(v8360))
  t595 = (0x15 * extract<7:0>(v8360))
  t596 = (0x16 * extract<7:0>(v8360))
  t597 = (0x17 * extract<7:0>(v8360))
  t598 = (0x18 * extract<7:0>(v8360))
  t599 = (0x19 * extract<7:0>(v8360))
  t600 = (0x1a * extract<7:0>(v8360))
  t601 = (0x1b * extract<7:0>(v8360))
  t602 = (0x1c * extract<7:0>(v8360))
  t603 = (0x1d * extract<7:0>(v8360))
  t604 = (0x1e * extract<7:0>(v8360))
  t605 = (0x1f * extract<7:0>(v8360))
  t606 = (0x20 * extract<7:0>(v8360))
  t607 = (0x21 * extract<7:0>(v8360))
  t608 = (0x22 * extract<7:0>(v8360))
  t609 = (0x23 * extract<7:0>(v8360))
  t610 = (0x24 * extract<7:0>(v8360))
  t611 = (0x25 * extract<7:0>(v8360))
  t612 = (0x26 * extract<7:0>(v8360))
  t613 = (0x27 * extract<7:0>(v8360))
  t614 = (0x28 * extract<7:0>(v8360))
  t615 = (0x29 * extract<7:0>(v8360))
  t616 = (0x2a * extract<7:0>(v8360))
  t617 = (0x2b * extract<7:0>(v8360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e59713: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140043ee4: mov rbp, rsp
    rbp = v2783;

    // 0x140043eee: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140043ef6: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140043f1d: mov rsi, rdx
    rsi = v2835;

    // 0x140043f20: mov rax, rdi
    rax = v2805;

    // 0x140043f26: mov rdx, rax
    rdx = v2841;

    // 0x140043f30: mov r8, rax
    r8 = v2851;

    // 0x140043f33: mov r15, rax
    r15 = v2851;

    // 0x140043f39: mov r11, r8
    r11 = v2857;

    // 0x140043f49: mov r9, rax
    r9 = v2869;

    // 0x140043f59: mov r8, rdi
    r8 = v2805;

    // 0x140043f5f: mov r10, rax
    r10 = v2891;

    // 0x140043f83: mov rax, rdx
    rax = v2849;

    // 0x140043f8d: mov r13, r11
    r13 = v2865;

    // 0x140043f94: imul rcx, rsi
    rcx = v2941;

    // 0x140043fba: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x140043fbf: add r14, r11
    r14 = t1;

    // 0x140043fc9: add r11, qword ptr [r12 + 0x50]
    r11 = t2;

    // 0x140043fd5: mov r14, r8
    r14 = v2889;

    // 0x140043fdc: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140043fe4: add r8, r9
    r8 = t3;

    // 0x140043fee: add rdx, qword ptr [r12 + 0x100]
    rdx = t4;

    // 0x14004400c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140044020: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14004402f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14004404a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140044068: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140044074: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14004407c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14004408b: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x140044090: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1400440a9: mov rdi, r13
    rdi = v2943;

    // 0x1400440bc: imul r10, rsi
    r10 = v3276;

    // 0x140044127: add r11, rcx
    r11 = t5;

    // 0x14004412e: add rdx, rcx
    rdx = t6;

    // 0x14004414c: mov rdx, r8
    rdx = v3225;

    // 0x14004414f: mov r13, r15
    r13 = v2855;

    // 0x140044152: sub rdx, r15
    rdx = t7;

    // 0x140044166: add rcx, rdx
    rcx = t8;

    // 0x140044173: add rdi, rcx
    rdi = t9;

    // 0x140044176: imul rdi, r9
    rdi = v3506;

    // 0x140044188: mov r10, rsi
    r10 = v3518;

    // 0x14004418b: xor r10, rdi
    r10 = v3520;

    // 0x140044192: mov rcx, r10
    rcx = v3531;

    // 0x140044199: mov rdx, r10
    rdx = v3531;

    // 0x1400441b0: mov r14, rsi
    r14 = v3518;

    // 0x1400441b3: xor r14, r11
    r14 = v3567;

    // 0x1400441ba: mov rcx, r14
    rcx = v3578;

    // 0x1400441c1: mov r10, r14
    r10 = v3578;

    // 0x1400441c8: shr r10, cl
    r10 = v3593;

    // 0x1400441e3: mov r11, rsi
    r11 = v3518;

    // 0x1400441ed: xor r11, rdi
    r11 = v3629;

    // 0x1400441f4: mov rcx, r11
    rcx = v3651;

    // 0x1400441fb: mov r14, r11
    r14 = v3651;

    // 0x140044230: mov rax, qword ptr [rbp - 0x60]
    rax = v3212;

    // 0x140044234: mov r10, rax
    r10 = v3727;

    // 0x140044237: sub r10, r13
    r10 = t10;

    // 0x14004423a: mov rdi, rax
    rdi = v3727;

    // 0x14004423d: neg rdi
    rdi = t11;

    // 0x14004424e: sub rdi, rax
    rdi = t12;

    // 0x140044254: or r15, rcx
    r15 = v3682;

    // 0x140044265: xor rsi, r14
    rsi = v3786;

    // 0x14004426c: mov rcx, rsi
    rcx = v3795;

    // 0x140044273: mov r15, rsi
    r15 = v3795;

    // 0x14004429f: imul rdi, rax
    rdi = v3762;

    // 0x1400442a3: mov rsi, rax
    rsi = v3856;

    // 0x1400442aa: add rdi, r10
    rdi = t13;

    // 0x1400442ba: add r8, r14
    r8 = t14;

    // 0x1400442bd: neg r8
    r8 = t15;

    // 0x1400442c0: lea rax, [r8 + rbp]
    rax = t16;

    // 0x1400442c4: add rax, -0x160
    rax = t17;

    // 0x1400442d4: add rdx, rax
    rdx = t18;

    // 0x1400442d7: imul rdi, r9
    rdi = v3880;

    // 0x1400442ea: mov rax, rcx
    rax = v3937;

    // 0x1400442ed: mov rdi, rcx
    rdi = v3937;

    // 0x1400442f0: xor rax, r10
    rax = v3939;

    // 0x1400442f7: mov rcx, rax
    rcx = v3952;

    // 0x1400442fe: mov r13, rax
    r13 = v3952;

    // 0x140044315: mov r11, rdi
    r11 = v3943;

    // 0x140044318: xor r11, rax
    r11 = v3988;

    // 0x14004431f: mov rcx, r11
    rcx = v3999;

    // 0x140044326: mov r15, r11
    r15 = v3999;

    // 0x14004435c: mov r11, rdi
    r11 = v3943;

    // 0x140044363: xor r11, rax
    r11 = v4069;

    // 0x14004436a: mov rcx, r11
    rcx = v4091;

    // 0x140044371: mov r15, r11
    r15 = v4091;

    // 0x1400443a4: mov r11, rdi
    r11 = v3943;

    // 0x1400443a7: xor r11, rax
    r11 = v4159;

    // 0x1400443ae: mov rcx, r11
    rcx = v4170;

    // 0x1400443b5: mov r15, r11
    r15 = v4170;

    // 0x1400443bc: shr r15, cl
    r15 = v4185;

    // 0x1400443ef: imul rax, rdx
    rax = v3925;

    // 0x1400443f3: add r14, qword ptr [rbp - 0x10]
    r14 = t19;

    // 0x140044401: add r15, r14
    r15 = t20;

    // 0x140044404: add r15, rax
    r15 = t21;

    // 0x140044414: mov rax, qword ptr [rbp - 0x18]
    rax = v2865;

    // 0x140044428: imul rcx, qword ptr [rbp - 8]
    rcx = v4319;

    // 0x140044454: imul rsi, r9
    rsi = v4358;

    // 0x14004449d: imul r8, r9
    r8 = v4433;

    // 0x1400444a1: mov rbx, r9
    rbx = v3462;

    // 0x1400444b5: mov rax, qword ptr [rbp - 0x88]
    rax = v3227;

    // 0x1400444bc: mov r10, rax
    r10 = v4478;

    // 0x1400444bf: xor r10, rdx
    r10 = t22;

    // 0x1400444c2: imul r10, rdx
    r10 = t23;

    // 0x1400444c6: mov rcx, r10
    rcx = v4489;

    // 0x1400444c9: shr rcx, 0x3c
    rcx = t24;

    // 0x1400444cd: mov r14, r10
    r14 = v4489;

    // 0x1400444d0: shr r14, 0x20
    r14 = t25;

    // 0x1400444d4: shr r14, cl
    r14 = t26;

    // 0x1400444da: xor r14, r10
    r14 = t27;

    // 0x1400444dd: imul r14, rdx
    r14 = t28;

    // 0x1400444eb: mov r8, rax
    r8 = v4478;

    // 0x1400444ee: mov r9, rax
    r9 = v4478;

    // 0x1400444f1: xor r8, rdx
    r8 = t29;

    // 0x1400444f4: imul r8, rdx
    r8 = t30;

    // 0x1400444f8: mov rcx, r8
    rcx = v4550;

    // 0x1400444fb: shr rcx, 0x3c
    rcx = t31;

    // 0x1400444ff: mov rax, r8
    rax = v4550;

    // 0x140044502: shr rax, 0x20
    rax = t32;

    // 0x140044506: shr rax, cl
    rax = t33;

    // 0x140044509: xor rax, r8
    rax = t34;

    // 0x140044516: mov r11, r9
    r11 = v4541;

    // 0x140044519: xor r11, r8
    r11 = t35;

    // 0x14004451c: imul r11, r8
    r11 = t36;

    // 0x140044520: mov rcx, r11
    rcx = v4597;

    // 0x140044523: shr rcx, 0x3c
    rcx = t37;

    // 0x140044527: mov r10, r11
    r10 = v4597;

    // 0x14004452a: shr r10, 0x20
    r10 = t38;

    // 0x14004452e: shr r10, cl
    r10 = t39;

    // 0x140044531: imul rax, rdx
    rax = t40;

    // 0x140044535: xor r10, r11
    r10 = t41;

    // 0x140044538: imul r10, r8
    r10 = t42;

    // 0x14004453c: imul r15, rbx
    r15 = v4290;

    // 0x140044540: xor rax, r14
    rax = t43;

    // 0x140044554: add rdx, rax
    rdx = t44;

    // 0x140044557: xor r10, r14
    r10 = t45;

    // 0x140044566: xor r11, r10
    r11 = t46;

    // 0x140044569: setne al
    rax = t47;

    // 0x14004457d: mov rax, r9
    rax = v4541;

    // 0x140044580: xor rax, r8
    rax = t48;

    // 0x140044583: imul rax, r8
    rax = t49;

    // 0x140044587: mov rcx, rax
    rcx = v4720;

    // 0x14004458a: shr rcx, 0x3c
    rcx = t50;

    // 0x14004458e: mov r10, rax
    r10 = v4720;

    // 0x140044591: shr r10, 0x20
    r10 = t51;

    // 0x140044595: shr r10, cl
    r10 = t52;

    // 0x140044598: xor r10, rax
    r10 = t53;

    // 0x14004459b: imul r10, r8
    r10 = t54;

    // 0x14004459f: xor r10, r14
    r10 = t55;

    // 0x1400445ae: xor rax, r10
    rax = t56;

    // 0x1400445b1: setne cl
    rcx = t57;

    // 0x1400445be: or rax, r11
    rax = t58;

    // 0x1400445d4: sete r10b
    r10 = t59;

    // 0x1400445e2: mov r8, r9
    r8 = v4541;

    // 0x1400445e5: xor r8, rax
    r8 = t60;

    // 0x1400445e8: imul r8, rax
    r8 = t61;

    // 0x1400445ec: mov rcx, r8
    rcx = v4838;

    // 0x1400445ef: shr rcx, 0x3c
    rcx = t62;

    // 0x1400445f3: mov r9, r8
    r9 = v4838;

    // 0x1400445f6: shr r9, 0x20
    r9 = t63;

    // 0x1400445fa: shr r9, cl
    r9 = t64;

    // 0x14004460b: xor r9, r8
    r9 = t65;

    // 0x14004460e: imul r9, rax
    r9 = t66;

    // 0x140044612: xor r9, r14
    r9 = t67;

    // 0x140044624: setne cl
    rcx = t68;

    // 0x140044633: sete al
    rax = t69;

    // 0x140044636: and eax, r10d
    rax = t70;

    // 0x140044639: mov rbx, rax
    rbx = v4933;

    // 0x14004464a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3212;

    // 0x14004464e: mov r9, r10
    r9 = v4955;

    // 0x140044651: xor r9, rax
    r9 = t71;

    // 0x140044654: imul r9, rax
    r9 = t72;

    // 0x140044658: mov rcx, r9
    rcx = v4966;

    // 0x14004465b: shr rcx, 0x3c
    rcx = t73;

    // 0x14004465f: mov rsi, r9
    rsi = v4966;

    // 0x140044662: shr rsi, 0x20
    rsi = t74;

    // 0x140044666: shr rsi, cl
    rsi = t75;

    // 0x140044673: mov r8, r10
    r8 = v4955;

    // 0x140044676: mov r11, r10
    r11 = v4955;

    // 0x140044679: xor r8, rdi
    r8 = t76;

    // 0x14004467c: imul r8, rdi
    r8 = t77;

    // 0x140044680: mov rcx, r8
    rcx = v5008;

    // 0x140044683: shr rcx, 0x3c
    rcx = t78;

    // 0x140044687: mov r10, r8
    r10 = v5008;

    // 0x14004468a: shr r10, 0x20
    r10 = t79;

    // 0x14004468e: shr r10, cl
    r10 = t80;

    // 0x140044691: xor rsi, r9
    rsi = t81;

    // 0x140044694: imul rsi, rax
    rsi = t82;

    // 0x140044698: xor r10, r8
    r10 = t83;

    // 0x14004469b: imul r10, rdi
    r10 = t84;

    // 0x14004469f: xor r10, rsi
    r10 = t85;

    // 0x1400446ac: xor r9, r10
    r9 = t86;

    // 0x1400446b9: mov rdi, r11
    rdi = v4999;

    // 0x1400446bc: xor rdi, rax
    rdi = t87;

    // 0x1400446bf: imul rdi, rax
    rdi = t88;

    // 0x1400446c3: mov rcx, rdi
    rcx = v5086;

    // 0x1400446c6: shr rcx, 0x3c
    rcx = t89;

    // 0x1400446ca: mov r8, rdi
    r8 = v5086;

    // 0x1400446cd: shr r8, 0x20
    r8 = t90;

    // 0x1400446d1: shr r8, cl
    r8 = t91;

    // 0x1400446d4: xor r8, rdi
    r8 = t92;

    // 0x1400446d7: imul r8, rax
    r8 = t93;

    // 0x1400446db: xor r8, rsi
    r8 = t94;

    // 0x1400446e8: xor rcx, r8
    rcx = t95;

    // 0x1400446eb: imul rdx, rbx
    rdx = t96;

    // 0x1400446ef: mov r15, qword ptr [rbp - 0x50]
    r15 = v2807;

    // 0x1400446f6: mov rbx, qword ptr [rbp - 8]
    rbx = v2837;

    // 0x14004470a: sub rax, rdx
    rax = t97;

    // 0x14004470d: imul rax, rdi
    rax = v5172;

    // 0x140044711: or rcx, r9
    rcx = t98;

    // 0x140044714: sete dil
    rdi = t99;

    // 0x140044722: mov r9, r11
    r9 = v4999;

    // 0x140044725: xor r9, r8
    r9 = t100;

    // 0x140044728: imul r9, r8
    r9 = t101;

    // 0x14004472c: mov rcx, r9
    rcx = v5204;

    // 0x14004472f: shr rcx, 0x3c
    rcx = t102;

    // 0x140044733: mov r10, r9
    r10 = v5204;

    // 0x140044736: shr r10, 0x20
    r10 = t103;

    // 0x14004473a: shr r10, cl
    r10 = t104;

    // 0x14004473d: xor r10, r9
    r10 = t105;

    // 0x140044740: imul r10, r8
    r10 = t106;

    // 0x140044744: and bl, dil
    rbx = t107;

    // 0x140044747: xor r10, rsi
    r10 = t108;

    // 0x140044759: sete dil
    rdi = t109;

    // 0x14004475d: mov r10, rdi
    r10 = v5275;

    // 0x14004476a: mov r8, r11
    r8 = v4999;

    // 0x14004476d: xor r8, rdi
    r8 = t110;

    // 0x140044770: imul r8, rdi
    r8 = t111;

    // 0x140044774: mov rcx, r8
    rcx = v5290;

    // 0x140044777: shr rcx, 0x3c
    rcx = t112;

    // 0x14004477b: mov r9, r8
    r9 = v5290;

    // 0x14004477e: shr r9, 0x20
    r9 = t113;

    // 0x140044782: shr r9, cl
    r9 = t114;

    // 0x140044785: movzx ecx, bl
    rcx = t115;

    // 0x140044788: and r10d, ecx
    r10 = t116;

    // 0x14004478f: xor r9, r8
    r9 = t117;

    // 0x140044792: imul r9, rdi
    r9 = t118;

    // 0x140044796: xor r9, rsi
    r9 = t119;

    // 0x140044799: add rax, rdx
    rax = t120;

    // 0x14004479c: sub r9, rax
    r9 = t121;

    // 0x1400447a9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3134;

    // 0x1400447ad: mov r8, rsi
    r8 = v5378;

    // 0x1400447b7: mov rcx, r8
    rcx = v5389;

    // 0x1400447be: mov r11, r8
    r11 = v5389;

    // 0x1400447d2: add rdx, r9
    rdx = t122;

    // 0x1400447d5: imul rdx, r10
    rdx = t123;

    // 0x1400447e3: sub rbx, rax
    rbx = t124;

    // 0x1400447e6: sub rbx, rdx
    rbx = t125;

    // 0x1400447fa: mov r8, rsi
    r8 = v5378;

    // 0x140044804: mov rcx, r8
    rcx = v5472;

    // 0x14004480b: mov r9, r8
    r9 = v5472;

    // 0x140044836: mov r8, rsi
    r8 = v5378;

    // 0x140044840: mov rcx, r8
    rcx = v5539;

    // 0x140044847: mov r14, r8
    r14 = v5539;

    // 0x140044879: mov rcx, rsi
    rcx = v5604;

    // 0x140044880: mov r8, rsi
    r8 = v5604;

    // 0x1400448a4: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3462;

    // 0x1400448b5: imul rbx, rsi
    rbx = v5442;

    // 0x1400448ce: mov r11, r8
    r11 = v5667;

    // 0x1400448d7: mov r14, rcx
    r14 = v5722;

    // 0x1400448e4: mov r8, qword ptr [rbp - 0x58]
    r8 = v3943;

    // 0x1400448e8: xor r8, rdi
    r8 = v5731;

    // 0x1400448ef: mov rcx, r8
    rcx = v5742;

    // 0x1400448f6: mov r9, r8
    r9 = v5742;

    // 0x14004490a: sub r9, rax
    r9 = t126;

    // 0x14004490d: sub r9, rdx
    r9 = t127;

    // 0x140044910: sub r9, rbx
    r9 = t128;

    // 0x14004491d: add rdi, r9
    rdi = t129;

    // 0x14004492a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3518;

    // 0x140044931: xor r9, r8
    r9 = v5823;

    // 0x140044938: mov rcx, r9
    rcx = v5834;

    // 0x14004493f: mov r10, r9
    r10 = v5834;

    // 0x140044949: mov r15, qword ptr [rbp - 0x38]
    r15 = v3856;

    // 0x140044962: imul rdi, r14
    rdi = v5815;

    // 0x140044966: sub r10, rax
    r10 = t130;

    // 0x140044969: sub r10, rdx
    r10 = t131;

    // 0x14004496c: sub r10, rbx
    r10 = t132;

    // 0x14004496f: sub r10, rdi
    r10 = t133;

    // 0x14004497c: add rcx, r10
    rcx = t134;

    // 0x14004497f: add rax, qword ptr [rbp - 0xa8]
    rax = t135;

    // 0x140044986: add rax, rdx
    rax = t136;

    // 0x140044989: add rax, rbx
    rax = t137;

    // 0x14004498c: add rax, rdi
    rax = t138;

    // 0x140044999: add rdi, rax
    rdi = t139;

    // 0x14004499c: mov rdx, r15
    rdx = v5865;

    // 0x1400449a3: imul rcx, r15
    rcx = v5939;

    // 0x1400449a7: add rdi, rcx
    rdi = t140;

    // 0x1400449ae: mov r9, qword ptr [rbp - 0x80]
    r9 = v5324;

    // 0x1400449b2: mov r15, r9
    r15 = v6025;

    // 0x1400449b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5152;

    // 0x1400449b9: or r15, rdi
    r15 = t141;

    // 0x1400449c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4933;

    // 0x1400449c4: or r15, r10
    r15 = t142;

    // 0x1400449c7: mov rax, qword ptr [rbp - 0xf8]
    rax = v3003;

    // 0x1400449ce: imul rax, r15
    rax = t143;

    // 0x1400449d2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3022;

    // 0x1400449d6: sub rcx, rax
    rcx = t144;

    // 0x1400449d9: add rax, qword ptr [rbp - 0x20]
    rax = t145;

    // 0x1400449e7: add r8, rax
    r8 = t146;

    // 0x1400449ea: mov rax, r14
    rax = v5729;

    // 0x1400449f0: mov rdx, rdi
    rdx = v6029;

    // 0x1400449fd: or rdx, rax
    rdx = v6114;

    // 0x140044a00: mov rdi, rdx
    rdi = v6121;

    // 0x140044a07: mov rdx, rax
    rdx = v6094;

    // 0x140044a11: mov rax, rcx
    rax = v6066;

    // 0x140044a14: imul rax, rdx
    rax = v6161;

    // 0x140044a18: add r8, rax
    r8 = t147;

    // 0x140044a38: mov rdx, r10
    rdx = v6049;

    // 0x140044a3b: or r9, r10
    r9 = t148;

    // 0x140044a3e: or r9, rdi
    r9 = t149;

    // 0x140044a41: mov r10, qword ptr [rbp - 0x68]
    r10 = v3407;

    // 0x140044a45: imul r10, r9
    r10 = t150;

    // 0x140044a49: imul r9, qword ptr [rbp - 0x108]
    r9 = t151;

    // 0x140044a5b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3160;

    // 0x140044a6d: mov r13, rax
    r13 = v6249;

    // 0x140044a70: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3306;

    // 0x140044a7a: add rdi, r13
    rdi = v6255;

    // 0x140044a7d: imul rdi, rdx
    rdi = t152;

    // 0x140044a81: add rcx, rdi
    rcx = t153;

    // 0x140044a84: mov rbx, rcx
    rbx = v6275;

    // 0x140044a91: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4812;

    // 0x140044a98: mov r8, r12
    r8 = v6287;

    // 0x140044a9b: xor r8, rdx
    r8 = v6285;

    // 0x140044aa2: mov rcx, r8
    rcx = v6298;

    // 0x140044aa9: mov r11, r8
    r11 = v6298;

    // 0x140044ab3: mov rcx, rsi
    rcx = v6243;

    // 0x140044ab6: sub rcx, rbx
    rcx = t154;

    // 0x140044ab9: add rcx, rax
    rcx = t155;

    // 0x140044abc: mov rbx, rcx
    rbx = v6337;

    // 0x140044ad4: mov r8, r12
    r8 = v6287;

    // 0x140044ad7: xor r8, rax
    r8 = v6369;

    // 0x140044ade: mov rcx, r8
    rcx = v6380;

    // 0x140044ae5: mov rsi, r8
    rsi = v6380;

    // 0x140044af6: add r10, r14
    r10 = t156;

    // 0x140044afd: add r9, qword ptr [rbp - 0xa0]
    r9 = t157;

    // 0x140044b04: mov r10, qword ptr [rbp - 8]
    r10 = v6031;

    // 0x140044b08: imul r10, rbx
    r10 = t158;

    // 0x140044b0c: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x140044b42: mov rdx, r12
    rdx = v6287;

    // 0x140044b45: xor rdx, r11
    rdx = v6506;

    // 0x140044b4c: mov rcx, rdx
    rcx = v6517;

    // 0x140044b53: mov rax, rdx
    rax = v6517;

    // 0x140044b82: xor r12, r8
    r12 = v6576;

    // 0x140044b89: mov rcx, r12
    rcx = v6585;

    // 0x140044b90: mov rdx, r12
    rdx = v6585;

    // 0x140044bb9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x140044bc0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6006;

    // 0x140044bc7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6167;

    // 0x140044bcf: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6420;

    // 0x140044bde: mov rsi, rdx
    rsi = v6658;

    // 0x140044bef: sub r13, rdi
    r13 = t159;

    // 0x140044bf2: add rdi, qword ptr [rbp - 0x110]
    rdi = t160;

    // 0x140044bf9: sub r13, r10
    r13 = t161;

    // 0x140044bfc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6337;

    // 0x140044c00: sub rdx, r10
    rdx = t162;

    // 0x140044c03: add rdi, r10
    rdi = t163;

    // 0x140044c06: mov r8, qword ptr [rbp - 0x58]
    r8 = v3943;

    // 0x140044c0d: lea rax, [r9 + r13]
    rax = v6743;

    // 0x140044c11: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5678;

    // 0x140044c18: imul rax, r10
    rax = v6779;

    // 0x140044c1c: add r13, r8
    r13 = v6743;

    // 0x140044c1f: sub r13, rax
    r13 = t164;

    // 0x140044c22: sub rdx, rax
    rdx = t165;

    // 0x140044c25: add rdi, rax
    rdi = t166;

    // 0x140044c28: mov r12, qword ptr [rbp - 0x40]
    r12 = v5729;

    // 0x140044c2c: imul r13, r12
    r13 = v6795;

    // 0x140044c30: sub rdx, r13
    rdx = t167;

    // 0x140044c33: add rdi, r13
    rdi = t168;

    // 0x140044c36: mov r13, qword ptr [rbp - 0x38]
    r13 = v5865;

    // 0x140044c3a: imul rdx, r13
    rdx = v6825;

    // 0x140044c3e: add rdi, rdx
    rdi = t169;

    // 0x140044c48: mov rbx, rsi
    rbx = v6710;

    // 0x140044c4b: imul r15, qword ptr [rbp - 0x120]
    r15 = t170;

    // 0x140044c5c: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x140044c68: mov rdi, rax
    rdi = v6897;

    // 0x140044c75: mov rsi, r8
    rsi = v6769;

    // 0x140044c78: xor rsi, rdx
    rsi = v6907;

    // 0x140044c7f: mov rcx, rsi
    rcx = v6918;

    // 0x140044c86: mov rax, rsi
    rax = v6918;

    // 0x140044ca1: mov rsi, r8
    rsi = v6769;

    // 0x140044cb1: xor rsi, rdx
    rsi = v6980;

    // 0x140044cb8: mov rcx, rsi
    rcx = v6989;

    // 0x140044cbb: mov rdi, rsi
    rdi = v6989;

    // 0x140044cf7: mov r8, qword ptr [rbp - 0x90]
    r8 = v3518;

    // 0x140044cfe: mov rdx, r8
    rdx = v7057;

    // 0x140044d01: xor rdx, rax
    rdx = v7055;

    // 0x140044d08: mov rcx, rdx
    rcx = v7068;

    // 0x140044d0f: mov rdi, rdx
    rdi = v7068;

    // 0x140044d2a: mov rdx, r8
    rdx = v7057;

    // 0x140044d2d: xor rdx, rax
    rdx = v7108;

    // 0x140044d34: mov rcx, rdx
    rcx = v7119;

    // 0x140044d37: mov r8, rdx
    r8 = v7119;

    // 0x140044d69: mov r8, qword ptr [rbp - 0x128]
    r8 = v3388;

    // 0x140044d70: sub r8, r15
    r8 = t171;

    // 0x140044d73: add r15, qword ptr [rbp - 0x30]
    r15 = t172;

    // 0x140044d84: mov rdi, rsi
    rdi = v7047;

    // 0x140044d8a: add rdi, r8
    rdi = v7187;

    // 0x140044d90: add rdx, r8
    rdx = v7187;

    // 0x140044d93: add r8, r14
    r8 = v7187;

    // 0x140044d96: imul r8, r10
    r8 = v7246;

    // 0x140044d9a: sub rdi, r8
    rdi = t173;

    // 0x140044d9d: sub rdx, r8
    rdx = t174;

    // 0x140044da0: add r15, r8
    r15 = t175;

    // 0x140044da3: imul rdi, r12
    rdi = v7258;

    // 0x140044da7: sub rdx, rdi
    rdx = t176;

    // 0x140044daa: add r15, rdi
    r15 = t177;

    // 0x140044dad: imul rdx, r13
    rdx = v7286;

    // 0x140044db1: add r15, rdx
    r15 = t178;

    // 0x140044dbb: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3083;

    // 0x140044dcc: add rdi, rdx
    rdi = t179;

    // 0x140044dcf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4933;

    // 0x140044dd3: imul rdx, rdi
    rdx = t180;

    // 0x140044dd7: mov r8, qword ptr [rbp - 0x140]
    r8 = v3102;

    // 0x140044dde: sub r8, rdx
    r8 = t181;

    // 0x140044de1: sub rdi, rdx
    rdi = t182;

    // 0x140044de4: add rdx, qword ptr [rbp - 0xa0]
    rdx = t183;

    // 0x140044deb: imul r8, qword ptr [rbp - 8]
    r8 = t184;

    // 0x140044df0: sub rdi, r8
    rdi = t185;

    // 0x140044df3: add rdx, r8
    rdx = t186;

    // 0x140044df6: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7373;

    // 0x140044dfb: add rdx, rdi
    rdx = t187;

    // 0x140044e05: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4915;

    // 0x140044e0c: or rdx, qword ptr [rbp - 0xe0]
    rdx = t188;

    // 0x140044e13: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4696;

    // 0x140044e1a: or r11, rdx
    r11 = t189;

    // 0x140044e1d: or r11, qword ptr [rbp - 0x80]
    r11 = t190;

    // 0x140044e21: or r11, qword ptr [rbp - 0x10]
    r11 = t191;

    // 0x140044e2f: imul rdx, r11
    rdx = t192;

    // 0x140044e3d: add rdi, rdx
    rdi = t193;

    // 0x140044e4f: mov r8, qword ptr [rbp - 0x150]
    r8 = v3186;

    // 0x140044e56: sub r9, r8
    r9 = t194;

    // 0x140044e59: mov r15, r10
    r15 = v6781;

    // 0x140044e5c: imul r9, r10
    r9 = v7477;

    // 0x140044e60: mov rdx, rsi
    rdx = v7047;

    // 0x140044e63: sub rdx, r8
    rdx = t194;

    // 0x140044e66: mov rdi, rcx
    rdi = v7177;

    // 0x140044e69: sub rdi, r8
    rdi = t194;

    // 0x140044e6c: add r8, r9
    r8 = t195;

    // 0x140044e6f: sub rdx, r9
    rdx = t196;

    // 0x140044e72: sub rdi, r9
    rdi = t197;

    // 0x140044e75: imul rdx, r12
    rdx = v7519;

    // 0x140044e79: mov r10, r12
    r10 = v6819;

    // 0x140044e7c: add r8, rdx
    r8 = t198;

    // 0x140044e7f: sub rdi, rdx
    rdi = t199;

    // 0x140044e82: imul rdi, r13
    rdi = v7549;

    // 0x140044e86: add rdi, r8
    rdi = t200;

    // 0x140044e89: mov r12, rbx
    r12 = v6866;

    // 0x140044e9d: imul rdx, r11
    rdx = t201;

    // 0x140044eab: add rdi, rdx
    rdi = t202;

    // 0x140044ed4: mov rdi, rdx
    rdi = v7641;

    // 0x140044ed7: mov r14, qword ptr [rbp - 0x60]
    r14 = v3212;

    // 0x140044edb: sub rdi, r14
    rdi = t203;

    // 0x140044ede: imul rdi, r15
    rdi = v7653;

    // 0x140044ee2: mov r13, r15
    r13 = v7485;

    // 0x140044eff: mov r11, qword ptr [rbp - 0x130]
    r11 = v3741;

    // 0x140044f06: mov r8, r11
    r8 = v7723;

    // 0x140044f09: sub r8, rdi
    r8 = t204;

    // 0x140044f0c: lea r9, [r8 + rsi]
    r9 = t205;

    // 0x140044f10: imul r9, r10
    r9 = v7735;

    // 0x140044f14: mov r15, r10
    r15 = v7539;

    // 0x140044f2e: add r8, rax
    r8 = t206;

    // 0x140044f31: sub r8, r9
    r8 = t207;

    // 0x140044f34: add rdi, r14
    rdi = t208;

    // 0x140044f37: add rdi, r9
    rdi = t209;

    // 0x140044f3a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5865;

    // 0x140044f3e: imul r8, rbx
    r8 = v7787;

    // 0x140044f42: add rdi, r8
    rdi = t210;

    // 0x140044f57: mov r9, qword ptr [rbp - 0x88]
    r9 = v3227;

    // 0x140044f5e: imul rcx, r9
    rcx = t211;

    // 0x140044f62: mov rdi, r14
    rdi = v7651;

    // 0x140044f65: sub rcx, r14
    rcx = t212;

    // 0x140044f68: mov r10, qword ptr [rbp - 0x18]
    r10 = v4933;

    // 0x140044f6c: imul rcx, r10
    rcx = t213;

    // 0x140044f70: add rdi, rcx
    rdi = t214;

    // 0x140044f73: mov r8, rdi
    r8 = v7860;

    // 0x140044f76: mov rdi, r11
    rdi = v7723;

    // 0x140044f79: sub rdi, rcx
    rdi = t215;

    // 0x140044f7c: mov rcx, r9
    rcx = v7838;

    // 0x140044f7f: add rcx, rdi
    rcx = t216;

    // 0x140044f82: mov r9, qword ptr [rbp - 8]
    r9 = v6031;

    // 0x140044f86: imul rcx, r9
    rcx = t217;

    // 0x140044f8a: add r8, rcx
    r8 = t218;

    // 0x140044f8d: sub rdi, rcx
    rdi = t219;

    // 0x140044f90: add rdx, rdi
    rdx = t220;

    // 0x140044f93: imul rdx, r13
    rdx = v7912;

    // 0x140044f97: sub rdi, rdx
    rdi = t221;

    // 0x140044f9a: add rsi, rdi
    rsi = t222;

    // 0x140044f9d: imul rsi, r15
    rsi = v7932;

    // 0x140044fa1: add rdi, rax
    rdi = t223;

    // 0x140044fa4: sub rdi, rsi
    rdi = t224;

    // 0x140044fa7: imul rdi, rbx
    rdi = v7952;

    // 0x140044fab: add rdx, r8
    rdx = t225;

    // 0x140044fae: add rdx, rsi
    rdx = t226;

    // 0x140044fb1: add rdx, rdi
    rdx = t227;

    // 0x140044fcd: add rax, qword ptr [rbp - 0x118]
    rax = t228;

    // 0x140044fe6: imul rax, r10
    rax = t229;

    // 0x140044ff4: imul rcx, r10
    rcx = t230;

    // 0x140045002: add rdx, rcx
    rdx = t231;

    // 0x140045005: imul rdx, r9
    rdx = t232;

    // 0x140045009: sub rcx, rdx
    rcx = t233;

    // 0x140045016: add rsi, rcx
    rsi = t234;

    // 0x140045019: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8064;

    // 0x14004501e: add rax, qword ptr [rbp - 0x98]
    rax = t235;

    // 0x140045025: add rax, rdx
    rax = t236;

    // 0x140045028: add rax, rsi
    rax = t237;

    // 0x140045035: add rcx, rax
    rcx = t238;

    // 0x140045038: add rcx, qword ptr [rbp - 0x28]
    rcx = t239;

    // 0x140045043: pop rbp
    rbp = v2057;

    // 0x140394962: mov rsp, r12
    rsp = v7569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6673;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6686;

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
    r9 = v6439;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6847;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7306;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7393;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7460;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7561;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7598;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7817;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7980;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8200;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8144;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8144;

    // 0x1401b0898: imul rdx, rax
    rdx = t240;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8274;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t241;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8274;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t242;

    // 0x1401b08aa: shr rbx, cl
    rbx = t243;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t244;

    // 0x1401b08b0: imul rbx, rax
    rbx = t245;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t246;

    // 0x1401b08c1: imul rax, rbx
    rax = t247;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t248;

    // 0x1401b08d2: xor rcx, rax
    rcx = t249;

    // 0x1401b08df: imul rax, rbx
    rax = t250;

    // 0x1401b08ed: xor r8, rax
    r8 = t251;

    // 0x1401b08fa: imul rax, rbx
    rax = t252;

    // 0x1401b0905: sub r9, rax
    r9 = t253;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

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

    // 0x140466532: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e59724: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e59732: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e59747: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140043ee3: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140043f17: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62cb482affcc2d04;

    // 0x140043f62: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0xd7;
    *(uint8_t*)0x7fff001fed95 = 0x79;
    *(uint8_t*)0x7fff001fed94 = 0x2f;
    *(uint8_t*)0x7fff001fed93 = 0x52;
    *(uint8_t*)0x7fff001fed92 = 0xbe;
    *(uint8_t*)0x7fff001fed91 = 0x23;
    *(uint64_t*)0x7fff001fed90 = v2891;

    // 0x140043f90: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x140043f98: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x140043fa9: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x140043fc2: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v3003;

    // 0x140043fce: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x140043fd8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2889;

    // 0x140043fe7: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t352;
    *(uint8_t*)0x7fff001fed2e = t353;
    *(uint8_t*)0x7fff001fed2d = t354;
    *(uint8_t*)0x7fff001fed2c = t355;
    *(uint8_t*)0x7fff001fed2b = t356;
    *(uint8_t*)0x7fff001fed2a = t357;
    *(uint8_t*)0x7fff001fed29 = t358;
    *(uint64_t*)0x7fff001fed28 = v3064;

    // 0x140043ff6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t359;
    *(uint8_t*)0x7fff001fecfe = t360;
    *(uint8_t*)0x7fff001fecfd = t361;
    *(uint8_t*)0x7fff001fecfc = t362;
    *(uint8_t*)0x7fff001fecfb = t363;
    *(uint8_t*)0x7fff001fecfa = t364;
    *(uint8_t*)0x7fff001fecf9 = t365;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x140044005: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x90;
    *(uint8_t*)0x7fff001fecf6 = 0x12;
    *(uint8_t*)0x7fff001fecf5 = 0x77;
    *(uint8_t*)0x7fff001fecf4 = 0x59;
    *(uint8_t*)0x7fff001fecf3 = 0xe9;
    *(uint8_t*)0x7fff001fecf2 = 0x2a;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v3102;

    // 0x140044010: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x49;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0xcc;
    *(uint8_t*)0x7fff001fed8b = 0xf5;
    *(uint8_t*)0x7fff001fed8a = 0xd4;
    *(uint8_t*)0x7fff001fed89 = 0x28;
    *(uint64_t*)0x7fff001fed88 = v3121;

    // 0x14004401c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x140044028: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3147;

    // 0x140044037: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3160;

    // 0x140044043: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3173;

    // 0x140044052: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t366;
    *(uint8_t*)0x7fff001fece6 = t367;
    *(uint8_t*)0x7fff001fece5 = t368;
    *(uint8_t*)0x7fff001fece4 = t369;
    *(uint8_t*)0x7fff001fece3 = t370;
    *(uint8_t*)0x7fff001fece2 = t371;
    *(uint8_t*)0x7fff001fece1 = t372;
    *(uint64_t*)0x7fff001fece0 = v3186;

    // 0x140044061: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3199;

    // 0x140044070: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v3212;

    // 0x140044084: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t380;
    *(uint8_t*)0x7fff001fedae = t381;
    *(uint8_t*)0x7fff001fedad = t382;
    *(uint8_t*)0x7fff001fedac = t383;
    *(uint8_t*)0x7fff001fedab = t384;
    *(uint8_t*)0x7fff001fedaa = t385;
    *(uint8_t*)0x7fff001feda9 = t386;
    *(uint64_t*)0x7fff001feda8 = v3227;

    // 0x140044098: mov qword ptr [rcx + r10], rdi
    *(uint64_t*)0x7fff001fecc8 = v2923;

    // 0x1400440d3: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x71;
    *(uint8_t*)0x7fff001fed36 = 0xa;
    *(uint8_t*)0x7fff001fed35 = 0xc4;
    *(uint8_t*)0x7fff001fed34 = 0xc7;
    *(uint8_t*)0x7fff001fed33 = 0xca;
    *(uint8_t*)0x7fff001fed32 = 0x23;
    *(uint8_t*)0x7fff001fed31 = 0x6;
    *(uint64_t*)0x7fff001fed30 = v3306;

    // 0x1400440e7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0xaf;
    *(uint8_t*)0x7fff001fed25 = 0x93;
    *(uint8_t*)0x7fff001fed24 = 0x25;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0xb;
    *(uint64_t*)0x7fff001fed20 = v3326;

    // 0x1400440f8: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001feccf = 0xd;
    *(uint8_t*)0x7fff001fecce = 0xaf;
    *(uint8_t*)0x7fff001feccd = 0x93;
    *(uint8_t*)0x7fff001feccc = 0x25;
    *(uint8_t*)0x7fff001feccb = 0xcd;
    *(uint8_t*)0x7fff001fecca = 0x92;
    *(uint8_t*)0x7fff001fecc9 = 0xb;
    *(uint64_t*)0x7fff001fecc8 = v3326;

    // 0x140044109: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb7;
    *(uint8_t*)0x7fff001fed4e = 0x97;
    *(uint8_t*)0x7fff001fed4d = 0xf8;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v3360;

    // 0x140044120: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0x28;
    *(uint8_t*)0x7fff001fed0d = 0x7d;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0xad;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0x3c;
    *(uint64_t*)0x7fff001fed08 = v3388;

    // 0x14004412a: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v3407;

    // 0x140044131: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t394;
    *(uint8_t*)0x7fff001fed16 = t395;
    *(uint8_t*)0x7fff001fed15 = t396;
    *(uint8_t*)0x7fff001fed14 = t397;
    *(uint8_t*)0x7fff001fed13 = t398;
    *(uint8_t*)0x7fff001fed12 = t399;
    *(uint8_t*)0x7fff001fed11 = t400;
    *(uint64_t*)0x7fff001fed10 = v3426;

    // 0x140044145: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x21c174d5064d2188;

    // 0x140044155: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v3468;

    // 0x1400441e6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3518;

    // 0x14004421c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0xfc;
    *(uint8_t*)0x7fff001fed65 = 0x79;
    *(uint8_t*)0x7fff001fed64 = 0xa0;
    *(uint8_t*)0x7fff001fed63 = 0x52;
    *(uint8_t*)0x7fff001fed62 = 0x95;
    *(uint8_t*)0x7fff001fed61 = 0xb5;
    *(uint64_t*)0x7fff001fed60 = v3607;

    // 0x140044240: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t408;
    *(uint8_t*)0x7fff001fed06 = t409;
    *(uint8_t*)0x7fff001fed05 = t410;
    *(uint8_t*)0x7fff001fed04 = t411;
    *(uint8_t*)0x7fff001fed03 = t412;
    *(uint8_t*)0x7fff001fed02 = t413;
    *(uint8_t*)0x7fff001fed01 = t414;
    *(uint64_t*)0x7fff001fed00 = v3741;

    // 0x140044291: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400442a6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3856;

    // 0x14004434b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004435f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3943;

    // 0x140044391: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400443c2: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1400443da: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400443e5: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140044465: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xa6;
    *(uint8_t*)0x7fff001fede6 = 0x6;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x28;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0xa3;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1400444a4: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3462;

    // 0x140044543: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t415;
    *(uint8_t*)0x7fff001fed1e = t416;
    *(uint8_t*)0x7fff001fed1d = t417;
    *(uint8_t*)0x7fff001fed1c = t418;
    *(uint8_t*)0x7fff001fed1b = t419;
    *(uint8_t*)0x7fff001fed1a = t420;
    *(uint8_t*)0x7fff001fed19 = t421;
    *(uint64_t*)0x7fff001fed18 = v4645;

    // 0x14004456c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4696;

    // 0x1400445b4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4783;

    // 0x1400445cd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4812;

    // 0x140044607: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4518;

    // 0x140044621: cmp r9, rax
    *(bytes<0>*)<sym> = t422;

    // 0x140044627: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4915;

    // 0x140044636: and eax, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x14004463c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v4933;

    // 0x1400446fc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5152;

    // 0x140044756: cmp r10, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x140044785: movzx ecx, bl
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x140044788: and r10d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14004478b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t435;
    *(uint8_t*)0x7fff001fedb6 = t436;
    *(uint8_t*)0x7fff001fedb5 = t437;
    *(uint8_t*)0x7fff001fedb4 = t438;
    *(uint8_t*)0x7fff001fedb3 = t439;
    *(uint8_t*)0x7fff001fedb2 = t440;
    *(uint8_t*)0x7fff001fedb1 = t441;
    *(uint64_t*)0x7fff001fedb0 = v5324;

    // 0x1400448b9: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14004495e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5729;

    // 0x14004499f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5865;

    // 0x1400449aa: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v6006;

    // 0x1400449bc: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t449;
    *(uint8_t*)0x7fff001fee2e = t450;
    *(uint8_t*)0x7fff001fee2d = t451;
    *(uint8_t*)0x7fff001fee2c = t452;
    *(uint8_t*)0x7fff001fee2b = t453;
    *(uint8_t*)0x7fff001fee2a = t454;
    *(uint8_t*)0x7fff001fee29 = t455;
    *(uint64_t*)0x7fff001fee28 = v6031;

    // 0x1400449f3: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5678;

    // 0x140044a03: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6121;

    // 0x140044a0d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6143;

    // 0x140044a1b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t456;
    *(uint8_t*)0x7fff001fedee = t457;
    *(uint8_t*)0x7fff001feded = t458;
    *(uint8_t*)0x7fff001fedec = t459;
    *(uint8_t*)0x7fff001fedeb = t460;
    *(uint8_t*)0x7fff001fedea = t461;
    *(uint8_t*)0x7fff001fede9 = t462;
    *(uint64_t*)0x7fff001fede8 = v6167;

    // 0x140044a34: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xa7;
    *(uint8_t*)0x7fff001fee06 = 0xd7;
    *(uint8_t*)0x7fff001fee05 = 0x82;
    *(uint8_t*)0x7fff001fee04 = 0x4f;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0xc3;
    *(uint64_t*)0x7fff001fee00 = v6196;

    // 0x140044abf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v6337;

    // 0x140044af9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v6420;

    // 0x140044b31: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044b71: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044bb6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044bc4: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t477;
    *(uint8_t*)0x7fff001fee46 = t478;
    *(uint8_t*)0x7fff001fee45 = t479;
    *(uint8_t*)0x7fff001fee44 = t480;
    *(uint8_t*)0x7fff001fee43 = t481;
    *(uint8_t*)0x7fff001fee42 = t482;
    *(uint8_t*)0x7fff001fee41 = t483;
    *(uint64_t*)0x7fff001fee40 = v6660;

    // 0x140044bcb: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t484;
    *(uint8_t*)0x7fff001fee4e = t485;
    *(uint8_t*)0x7fff001fee4d = t486;
    *(uint8_t*)0x7fff001fee4c = t487;
    *(uint8_t*)0x7fff001fee4b = t488;
    *(uint8_t*)0x7fff001fee4a = t489;
    *(uint8_t*)0x7fff001fee49 = t490;
    *(uint64_t*)0x7fff001fee48 = v6673;

    // 0x140044bd3: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t491;
    *(uint8_t*)0x7fff001fee76 = t492;
    *(uint8_t*)0x7fff001fee75 = t493;
    *(uint8_t*)0x7fff001fee74 = t494;
    *(uint8_t*)0x7fff001fee73 = t495;
    *(uint8_t*)0x7fff001fee72 = t496;
    *(uint8_t*)0x7fff001fee71 = t497;
    *(uint64_t*)0x7fff001fee70 = v6686;

    // 0x140044bd7: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v6439;

    // 0x140044c41: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t505;
    *(uint8_t*)0x7fff001fef36 = t506;
    *(uint8_t*)0x7fff001fef35 = t507;
    *(uint8_t*)0x7fff001fef34 = t508;
    *(uint8_t*)0x7fff001fef33 = t509;
    *(uint8_t*)0x7fff001fef32 = t510;
    *(uint8_t*)0x7fff001fef31 = t511;
    *(uint64_t*)0x7fff001fef30 = v6847;

    // 0x140044db4: mov qword ptr [rbx + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t512;
    *(uint8_t*)0x7fff001fef3e = t513;
    *(uint8_t*)0x7fff001fef3d = t514;
    *(uint8_t*)0x7fff001fef3c = t515;
    *(uint8_t*)0x7fff001fef3b = t516;
    *(uint8_t*)0x7fff001fef3a = t517;
    *(uint8_t*)0x7fff001fef39 = t518;
    *(uint64_t*)0x7fff001fef38 = v7306;

    // 0x140044dfe: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
    *(uint64_t*)0x7fff001fef40 = v7393;

    // 0x140044e48: mov qword ptr [rbx + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7460;

    // 0x140044e8c: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v7561;

    // 0x140044eb6: mov qword ptr [rbx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7598;

    // 0x140044ec3: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044eed: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044f1d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044f45: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v7817;

    // 0x140044fb4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
    *(uint64_t*)0x7fff001fefb0 = v7980;

    // 0x140044fd4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint64_t*)0x7fff001fefd8 = v8009;

    // 0x140394965: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x14039496a;

    // 0x140394972: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140394976;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t554;
    *(uint8_t*)0x7fff001feff6 = t555;
    *(uint8_t*)0x7fff001feff5 = t556;
    *(uint8_t*)0x7fff001feff4 = t557;
    *(uint8_t*)0x7fff001feff3 = t558;
    *(uint8_t*)0x7fff001feff2 = t559;
    *(uint8_t*)0x7fff001feff1 = t560;
    *(uint64_t*)0x7fff001feff0 = v8164;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t561;
    *(uint8_t*)0x7fff001fefee = t562;
    *(uint8_t*)0x7fff001fefed = t563;
    *(uint8_t*)0x7fff001fefec = t564;
    *(uint8_t*)0x7fff001fefeb = t565;
    *(uint8_t*)0x7fff001fefea = t566;
    *(uint8_t*)0x7fff001fefe9 = t567;
    *(uint64_t*)0x7fff001fefe8 = v8196;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t568;
    *(uint8_t*)0x7fff001fefe6 = t569;
    *(uint8_t*)0x7fff001fefe5 = t570;
    *(uint8_t*)0x7fff001fefe4 = t571;
    *(uint8_t*)0x7fff001fefe3 = t572;
    *(uint8_t*)0x7fff001fefe2 = t573;
    *(uint8_t*)0x7fff001fefe1 = t574;
    *(uint64_t*)0x7fff001fefe0 = v8194;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;
```
