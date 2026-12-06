# Devirtualized pseudocode — chain driver_140394050

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394050` |
| seed | `0xa78da237c7143d27` |
| insns_emulated | `4446` |
| expected_insns | `1941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1834 |
| raw mem_writes | 6655 |
| stmts after lifting | 3757 |
| constant-only writes before fold | 2094 |
| constant-only writes after fold  | 2094 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 1216 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2821 + v2818)
    t3 = concat(extract<63:8>(v2403), 0x1)
    t4 = (v2917 - v2818)
    t5 = (v2938 - v2821)
    t6 = zext<?>(v2948)
    t7 = concat(extract<63:8>(v2949), 0x1)
    t8 = zext<?>(v3161)
    t9 = (v2919 - v3162)
   t10 = (v3162 + v2818)
   t11 = (v4043 * v3081)
   t12 = concat(0x981dbb, (0xe6 - extract<7:0>(v4045)))
   t13 = concat(0x981dbb, ((0xe6 - extract<7:0>(v4045)) + 0xf7))
   t14 = concat(0x0, zext<16>(((0xe6 - extract<7:0>(v4045)) + 0xf7)))
   t15 = concat(extract<63:8>(v4452), (((0xe6 - extract<7:0>(v4045)) + 0xf7) + v4057))
   t16 = zext<?>(v4465)
   t17 = (v4470 ^ v4468)
   t18 = (v4474 * v4468)
   t19 = (v4485 >> 0x3c)
   t20 = (v4494 >> 0x20)
   t21 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t22 = (v4512 ^ v4510)
   t23 = (v4514 * v4510)
   t24 = (v4525 >> 0x3c)
   t25 = (v4534 >> 0x20)
   t26 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t27 = (v4503 ^ v4481)
   t28 = (v4550 * v4468)
   t29 = (v4543 ^ v4521)
   t30 = (v4561 * v4510)
   t31 = (v4557 ^ v4568)
   t32 = (v4579 ^ v4572)
   t33 = concat(0x0, ((v4586 == 1) ? 0x1 : 0x0))
   t34 = (v4620 ^ v4605)
   t35 = (v4622 * v4605)
   t36 = (v4633 >> 0x3c)
   t37 = (v4642 >> 0x20)
   t38 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t39 = (v4651 ^ v4629)
   t40 = (v4673 * v4605)
   t41 = (v4680 ^ v4568)
   t42 = (v4702 ^ v4684)
   t43 = concat(0x7fff001fec, ((v4709 == 1) ? 0x1 : 0x0))
   t44 = (v4730 ^ v4728)
   t45 = (v4732 * v4728)
   t46 = (v4743 >> 0x3c)
   t47 = (v4752 >> 0x20)
   t48 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t49 = (v4761 ^ v4739)
   t50 = (v4768 * v4728)
   t51 = zext<?>(v4779)
   t52 = concat(extract<63:8>(v4780), (((v4709 == 1) ? 0x1 : 0x0) & ((v4586 == 1) ? 0x1 : 0x0)))
   t53 = (v4775 ^ v4568)
   t54 = (v4796 ^ v4789)
   t55 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4854)
   t57 = zext<?>(v4857)
   t58 = (v4865 * v4858)
   t59 = (v4867 + v4834)
   t60 = (v4873 + v4871)
   t61 = (v5013 * v4858)
   t62 = (v5033 - v5015)
   t63 = (v5049 + v5015)
   t64 = (v5057 + v5067)
   t65 = (v5243 * v4858)
   t66 = (v5247 - v5255)
   t67 = (v5271 + v5255)
   t68 = (v5281 + v5267)
   t69 = (v5428 * v4858)
   t70 = (v5458 + v5466)
   t71 = (v5635 * v4858)
   t72 = (v5665 + v5673)
   t73 = (v5824 * v4858)
   t74 = (v5854 + v5862)
   t75 = (v6964 ^ v6962)
   t76 = (v6966 * v6962)
   t77 = (v6977 >> 0x3c)
   t78 = (v6986 >> 0x20)
   t79 = (v6988 >> (zext<64>(extract<7:0>(v6979)) & 0x3f))
   t80 = (v6995 ^ v6973)
   t81 = (v7002 * v6962)
   t82 = (v7009 ^ v4568)
   t83 = (v7121 + v7071)
   t84 = (v8530 - v8532)
   t85 = (v8567 - v8548)
   t86 = zext<?>(v8700)
   t87 = zext<?>(v8703)
   t88 = zext<?>(v8711)
   t89 = zext<?>(v8714)
   t90 = zext<?>(v8722)
   t91 = zext<?>(v8731)
   t92 = zext<?>(v8734)
   t93 = zext<?>(v8742)
   t94 = zext<?>(v8751)
   t95 = zext<?>(v8754)
   t96 = zext<?>(v8763)
   t97 = (v8771 >> 0x16)
   t98 = zext<?>(v8780)
   t99 = zext<?>(v8783)
  t100 = (v8791 >> 0x15)
  t101 = zext<?>(v8800)
  t102 = concat(0x0, (((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v8833)
  t104 = zext<?>(v8844)
  t105 = zext<?>(v8853)
  t106 = (v8854 << 0x16)
  t107 = (v8764 | v8864)
  t108 = zext<?>(v8880)
  t109 = (v8888 >> 0x2c)
  t110 = (v8897 >> 0x2b)
  t111 = zext<?>(v8906)
  t112 = zext<?>(v8916)
  t113 = concat(0x0, (((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8941)
  t115 = zext<?>(v8950)
  t116 = concat(0x0, ((v8971 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v8975)
  t118 = zext<?>(v8983)
  t119 = zext<?>(v8991)
  t120 = zext<?>(v9008)
  t121 = zext<?>(v9017)
  t122 = zext<?>(v9026)
  t123 = (v9027 << 0x2c)
  t124 = (v8871 & v9042)
  t125 = (v9044 | v9035)
  t126 = -(v3094)
  t127 = (v9069 + v9051)
  t128 = (v9208 | v4581)
  t129 = (v9210 | v4805)
  t130 = concat(extract<63:8>(v9239), ((v9244 == 0) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v9239), (((v9244 == 0) ? 0x1 : 0x0) | 0x1))
  t132 = zext<?>(v9264)
  t133 = (v9374 - v9365)
  t134 = (v9384 + v9376)
  t135 = concat(extract<63:8>(v9376), 0x4a)
  t136 = (v9396 + v9444)
  t137 = -(v9527)
  t138 = (v9492 - v9527)
  t139 = (v9533 + v9615)
  t140 = (v9739 - v9730)
  t141 = (v9760 & v9749)
  t142 = (v9769 >> 0x28)
  t143 = zext<?>(v9787)
  t144 = zext<?>(v9803)
  t145 = (v9749 & v9741)
  t146 = zext<?>(v9827)
  t147 = (v9828 << 0x28)
  t148 = (v9836 | v9812)
  t149 = (v9850 - v9843)
  t150 = -(v9866)
  t151 = (v9737 & v10135)
  t152 = (v9372 >> 0x29)
  t153 = zext<?>(v10173)
  t154 = zext<?>(v10189)
  t155 = (v9741 & v10135)
  t156 = zext<?>(v10213)
  t157 = (v10214 << 0x29)
  t158 = (v10198 - v9866)
  t159 = (v10229 + v10222)
  t160 = (v11166 - v11168)
  t161 = (v11180 + v11168)
  t162 = -(v11203)
  t163 = zext<?>(v11219)
  t164 = (v11220 - v11203)
  t165 = (v11278 - v11280)
  t166 = (v11290 + v11280)
  t167 = (v11335 ^ v11331)
  t168 = (v11337 * v11331)
  t169 = (v11348 >> 0x3c)
  t170 = (v11357 >> 0x20)
  t171 = (v11359 >> (zext<64>(extract<7:0>(v11350)) & 0x3f))
  t172 = (v11333 ^ v11380)
  t173 = (v11382 * v11380)
  t174 = (v11393 >> 0x3c)
  t175 = (v11402 >> 0x20)
  t176 = (v11404 >> (zext<64>(extract<7:0>(v11395)) & 0x3f))
  t177 = zext<?>(v11418)
  t178 = zext<?>(v11426)
  t179 = zext<?>(v11431)
  t180 = zext<?>(v11439)
  t181 = zext<?>(v11444)
  t182 = zext<?>(v11453)
  t183 = zext<?>(v11467)
  t184 = zext<?>(v11476)
  t185 = zext<?>(v11489)
  t186 = zext<?>(v11497)
  t187 = zext<?>(v11506)
  t188 = zext<?>(v11519)
  t189 = zext<?>(v11528)
  t190 = (v11537 * v11529)
  t191 = (v11520 - v11543)
  t192 = (v11539 - v11559)
  t193 = -(v11543)
  t194 = zext<?>(v11609)
  t195 = (v11599 + v11610)
  t196 = zext<?>(v11800)
  t197 = concat(extract<63:8>(v11801), (((v4810 == 1) ? 0x1 : 0x0) & ((v4709 == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v11801), 0x1)
  t199 = (v12821 - v12813)
  t200 = (v12831 + v12823)
  t201 = (v13224 * v13222)
  t202 = (v13230 >> 0x20)
  t203 = (v13239 >> 0x3c)
  t204 = (v13232 >> (zext<64>(extract<7:0>(v13241)) & 0x3f))
  t205 = (v13248 ^ v13226)
  t206 = (v13257 * v13222)
  t207 = (v13264 ^ v13218)
  t208 = (v13289 * v13268)
  t209 = -(v13291)
  t210 = (v13307 * v13268)
  t211 = (v13313 ^ v13218)
  t212 = (v13315 ^ v13309)
  t213 = (v13329 * v13268)
  t214 = (v13335 - v13331)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v2805)
  t300 = extract<55:48>(v2805)
  t301 = extract<47:40>(v2805)
  t302 = extract<39:32>(v2805)
  t303 = extract<31:24>(v2805)
  t304 = extract<23:16>(v2805)
  t305 = extract<15:8>(v2805)
  t306 = extract<31:0>(v2805)
  t307 = extract<63:56>(v2818)
  t308 = extract<55:48>(v2818)
  t309 = extract<47:40>(v2818)
  t310 = extract<39:32>(v2818)
  t311 = extract<31:24>(v2818)
  t312 = extract<23:16>(v2818)
  t313 = extract<15:8>(v2818)
  t314 = extract<31:0>(v2911)
  t315 = extract<63:56>(v2975)
  t316 = extract<55:48>(v2975)
  t317 = extract<47:40>(v2975)
  t318 = extract<39:32>(v2975)
  t319 = extract<31:24>(v2975)
  t320 = extract<23:16>(v2975)
  t321 = extract<15:8>(v2975)
  t322 = extract<63:56>(v2988)
  t323 = extract<55:48>(v2988)
  t324 = extract<47:40>(v2988)
  t325 = extract<39:32>(v2988)
  t326 = extract<31:24>(v2988)
  t327 = extract<23:16>(v2988)
  t328 = extract<15:8>(v2988)
  t329 = extract<63:56>(v3014)
  t330 = extract<55:48>(v3014)
  t331 = extract<47:40>(v3014)
  t332 = extract<39:32>(v3014)
  t333 = extract<31:24>(v3014)
  t334 = extract<23:16>(v3014)
  t335 = extract<15:8>(v3014)
  t336 = extract<63:56>(v3027)
  t337 = extract<55:48>(v3027)
  t338 = extract<47:40>(v3027)
  t339 = extract<39:32>(v3027)
  t340 = extract<31:24>(v3027)
  t341 = extract<23:16>(v3027)
  t342 = extract<15:8>(v3027)
  t343 = extract<63:56>(v3055)
  t344 = extract<55:48>(v3055)
  t345 = extract<47:40>(v3055)
  t346 = extract<39:32>(v3055)
  t347 = extract<31:24>(v3055)
  t348 = extract<23:16>(v3055)
  t349 = extract<15:8>(v3055)
  t350 = extract<63:56>(v3081)
  t351 = extract<55:48>(v3081)
  t352 = extract<47:40>(v3081)
  t353 = extract<39:32>(v3081)
  t354 = extract<31:24>(v3081)
  t355 = extract<23:16>(v3081)
  t356 = extract<15:8>(v3081)
  t357 = extract<63:56>(v3094)
  t358 = extract<55:48>(v3094)
  t359 = extract<47:40>(v3094)
  t360 = extract<39:32>(v3094)
  t361 = extract<31:24>(v3094)
  t362 = extract<23:16>(v3094)
  t363 = extract<15:8>(v3094)
  t364 = extract<63:56>(v3135)
  t365 = extract<55:48>(v3135)
  t366 = extract<47:40>(v3135)
  t367 = extract<39:32>(v3135)
  t368 = extract<31:24>(v3135)
  t369 = extract<23:16>(v3135)
  t370 = extract<15:8>(v3135)
  t371 = extract<31:0>(v3107)
  t372 = extract<63:56>(v3107)
  t373 = extract<55:48>(v3107)
  t374 = extract<47:40>(v3107)
  t375 = extract<39:32>(v3107)
  t376 = extract<31:24>(v3107)
  t377 = extract<23:16>(v3107)
  t378 = extract<15:8>(v3107)
  t379 = extract<63:56>(v3427)
  t380 = extract<55:48>(v3427)
  t381 = extract<47:40>(v3427)
  t382 = extract<39:32>(v3427)
  t383 = extract<31:24>(v3427)
  t384 = extract<23:16>(v3427)
  t385 = extract<15:8>(v3427)
  t386 = extract<63:56>(v3513)
  t387 = extract<55:48>(v3513)
  t388 = extract<47:40>(v3513)
  t389 = extract<39:32>(v3513)
  t390 = extract<31:24>(v3513)
  t391 = extract<23:16>(v3513)
  t392 = extract<15:8>(v3513)
  t393 = extract<63:56>(v3570)
  t394 = extract<55:48>(v3570)
  t395 = extract<47:40>(v3570)
  t396 = extract<39:32>(v3570)
  t397 = extract<31:24>(v3570)
  t398 = extract<23:16>(v3570)
  t399 = extract<15:8>(v3570)
  t400 = extract<63:56>(v4045)
  t401 = extract<55:48>(v4045)
  t402 = extract<47:40>(v4045)
  t403 = extract<39:32>(v4045)
  t404 = extract<31:24>(v4045)
  t405 = extract<23:16>(v4045)
  t406 = extract<15:8>(v4045)
  t407 = (((0xe6 - extract<7:0>(v4045)) + 0xf7) + v4057)
  t408 = zext<?>(v4464)
  t409 = extract<63:56>(v4581)
  t410 = extract<55:48>(v4581)
  t411 = extract<47:40>(v4581)
  t412 = extract<39:32>(v4581)
  t413 = extract<31:24>(v4581)
  t414 = extract<23:16>(v4581)
  t415 = extract<15:8>(v4581)
  t416 = ((v4586 == 1) ? 0x1 : 0x0)
  t417 = extract<63:56>(v4472)
  t418 = extract<55:48>(v4472)
  t419 = extract<47:40>(v4472)
  t420 = extract<39:32>(v4472)
  t421 = extract<31:24>(v4465)
  t422 = extract<23:16>(v4465)
  t423 = extract<15:8>(v4465)
  t424 = extract<63:56>(v4568)
  t425 = extract<55:48>(v4568)
  t426 = extract<47:40>(v4568)
  t427 = extract<39:32>(v4568)
  t428 = extract<31:24>(v4568)
  t429 = extract<23:16>(v4568)
  t430 = extract<15:8>(v4568)
  t431 = extract<63:56>(v4704)
  t432 = extract<55:48>(v4704)
  t433 = extract<47:40>(v4704)
  t434 = extract<39:32>(v4704)
  t435 = extract<31:24>(v4704)
  t436 = extract<23:16>(v4704)
  t437 = extract<15:8>(v4704)
  t438 = ((v4709 == 1) ? 0x1 : 0x0)
  t439 = extract<31:0>(v4722)
  t440 = extract<63:56>(v4805)
  t441 = extract<55:48>(v4805)
  t442 = extract<47:40>(v4805)
  t443 = extract<39:32>(v4805)
  t444 = extract<31:24>(v4805)
  t445 = extract<23:16>(v4805)
  t446 = extract<15:8>(v4805)
  t447 = ((v4810 == 1) ? 0x1 : 0x0)
  t448 = extract<31:0>(v4823)
  t449 = (((v4709 == 1) ? 0x1 : 0x0) & ((v4586 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v4853)
  t451 = (v4854 & extract<31:0>(v4823))
  t452 = extract<63:56>(v4881)
  t453 = extract<55:48>(v4881)
  t454 = extract<47:40>(v4881)
  t455 = extract<39:32>(v4881)
  t456 = extract<31:24>(v4881)
  t457 = extract<23:16>(v4881)
  t458 = extract<15:8>(v4881)
  t459 = extract<63:56>(v4858)
  t460 = extract<55:48>(v4858)
  t461 = extract<47:40>(v4858)
  t462 = extract<39:32>(v4858)
  t463 = extract<31:24>(v4857)
  t464 = extract<23:16>(v4857)
  t465 = extract<15:8>(v4857)
  t466 = extract<63:56>(v7013)
  t467 = extract<55:48>(v7013)
  t468 = extract<47:40>(v7013)
  t469 = extract<39:32>(v7013)
  t470 = extract<31:24>(v7013)
  t471 = extract<23:16>(v7013)
  t472 = extract<15:8>(v7013)
  t473 = extract<63:56>(v8548)
  t474 = extract<55:48>(v8548)
  t475 = extract<47:40>(v8548)
  t476 = extract<39:32>(v8548)
  t477 = extract<31:24>(v8548)
  t478 = extract<23:16>(v8548)
  t479 = extract<15:8>(v8548)
  t480 = extract<31:0>(v8698)
  t481 = (v8700 & 0x3fffff)
  t482 = (v8711 & 0x10cc45)
  t483 = (v8714 + v8714)
  t484 = extract<31:0>((0x30cc45 + v8698))
  t485 = (v8731 & 0x3fffff)
  t486 = -(v8722)
  t487 = extract<31:0>((v8698 + v8743))
  t488 = (v8751 + 0x30cc45)
  t489 = (v8754 & 0x3fffff)
  t490 = extract<31:0>(v8773)
  t491 = (v8780 & 0x3fffff)
  t492 = (extract<31:0>(v8793) & 0x36d1cb)
  t493 = (v8763 - v8734)
  t494 = (v8734 - v8703)
  t495 = ((extract<31:0>(v8773) + 0x3b68e5) + zext<?>(v8827))
  t496 = (v8833 - v8800)
  t497 = (v8844 - extract<31:0>(v8823))
  t498 = (v8853 & 0x3fffff)
  t499 = (extract<31:0>(v8899) & 0xd43f1)
  t500 = (v8833 & 0x3fffff)
  t501 = (v8880 - v8916)
  t502 = (v8800 + extract<31:0>(v8823))
  t503 = -(v8941)
  t504 = (v8950 & 0x3fffff)
  t505 = (extract<31:0>(v8973) & extract<31:0>(v8823))
  t506 = (v8975 | extract<31:0>(v8939))
  t507 = (v8983 + v8906)
  t508 = (v8916 - v8783)
  t509 = (extract<31:0>(v8890) + zext<?>(v9002))
  t510 = (v9008 - v8991)
  t511 = (v9017 + 0xea1f8)
  t512 = extract<63:56>(v9051)
  t513 = extract<55:48>(v9051)
  t514 = extract<47:40>(v9051)
  t515 = extract<39:32>(v9051)
  t516 = extract<31:24>(v9051)
  t517 = extract<23:16>(v9051)
  t518 = extract<15:8>(v9051)
  t519 = extract<63:56>(v9189)
  t520 = extract<55:48>(v9189)
  t521 = extract<47:40>(v9189)
  t522 = extract<39:32>(v9189)
  t523 = extract<31:24>(v9189)
  t524 = extract<23:16>(v9189)
  t525 = extract<15:8>(v9189)
  t526 = (((v9244 == 0) ? 0x1 : 0x0) | 0x1)
  t527 = zext<?>(v9263)
  t528 = extract<63:56>(v9448)
  t529 = extract<55:48>(v9448)
  t530 = extract<47:40>(v9448)
  t531 = extract<39:32>(v9448)
  t532 = extract<31:24>(v9448)
  t533 = extract<23:16>(v9448)
  t534 = extract<15:8>(v9448)
  t535 = extract<63:56>(v9707)
  t536 = extract<55:48>(v9707)
  t537 = extract<47:40>(v9707)
  t538 = extract<39:32>(v9707)
  t539 = extract<31:24>(v9707)
  t540 = extract<23:16>(v9707)
  t541 = extract<15:8>(v9707)
  t542 = extract<31:0>(v9771)
  t543 = (extract<31:0>(v9771) + zext<?>(v9797))
  t544 = (v9762 - v9812)
  t545 = (v9803 - (v9787 + zext<?>(v9821)))
  t546 = extract<31:0>(v10155)
  t547 = (extract<31:0>(v10155) + zext<?>(v10183))
  t548 = (v10148 - v10198)
  t549 = (v10189 - (v10173 + zext<?>(v10207)))
  t550 = extract<63:56>(v10303)
  t551 = extract<55:48>(v10303)
  t552 = extract<47:40>(v10303)
  t553 = extract<39:32>(v10303)
  t554 = extract<31:24>(v10303)
  t555 = extract<23:16>(v10303)
  t556 = extract<15:8>(v10303)
  t557 = extract<63:56>(v10729)
  t558 = extract<55:48>(v10729)
  t559 = extract<47:40>(v10729)
  t560 = extract<39:32>(v10729)
  t561 = extract<31:24>(v10729)
  t562 = extract<23:16>(v10729)
  t563 = extract<15:8>(v10729)
  t564 = extract<63:56>(v11184)
  t565 = extract<55:48>(v11184)
  t566 = extract<47:40>(v11184)
  t567 = extract<39:32>(v11184)
  t568 = extract<31:24>(v11184)
  t569 = extract<23:16>(v11184)
  t570 = extract<15:8>(v11184)
  t571 = extract<31:0>(v2975)
  t572 = extract<63:56>(v11294)
  t573 = extract<55:48>(v11294)
  t574 = extract<47:40>(v11294)
  t575 = extract<39:32>(v11294)
  t576 = extract<31:24>(v11294)
  t577 = extract<23:16>(v11294)
  t578 = extract<15:8>(v11294)
  t579 = (extract<31:0>(v11344) ^ extract<31:0>(v11366))
  t580 = (0xaeabb745 * v11418)
  t581 = (extract<31:0>(v11389) ^ extract<31:0>(v11411))
  t582 = (0xd2aa59b9 * v11431)
  t583 = (v11439 ^ v11426)
  t584 = extract<7:0>(v11062)
  t585 = zext<?>(v11452)
  t586 = (0x76cc781f - v11453)
  t587 = (v11467 + 0xed36a0e)
  t588 = (v11444 ^ 0x40de35f2)
  t589 = (v11489 - v11453)
  t590 = (v11497 + 0x7591d7ff)
  t591 = (v11476 + v11453)
  t592 = (v11506 + v11453)
  t593 = extract<31:0>(v11607)
  t594 = extract<63:56>(v11907)
  t595 = extract<55:48>(v11907)
  t596 = extract<47:40>(v11907)
  t597 = extract<39:32>(v11907)
  t598 = extract<31:24>(v11907)
  t599 = extract<23:16>(v11907)
  t600 = extract<15:8>(v11907)
  t601 = extract<63:56>(v12233)
  t602 = extract<55:48>(v12233)
  t603 = extract<47:40>(v12233)
  t604 = extract<39:32>(v12233)
  t605 = extract<31:24>(v12233)
  t606 = extract<23:16>(v12233)
  t607 = extract<15:8>(v12233)
  t608 = extract<63:56>(v12259)
  t609 = extract<55:48>(v12259)
  t610 = extract<47:40>(v12259)
  t611 = extract<39:32>(v12259)
  t612 = extract<31:24>(v12259)
  t613 = extract<23:16>(v12259)
  t614 = extract<15:8>(v12259)
  t615 = extract<63:56>(v12272)
  t616 = extract<55:48>(v12272)
  t617 = extract<47:40>(v12272)
  t618 = extract<39:32>(v12272)
  t619 = extract<31:24>(v12272)
  t620 = extract<23:16>(v12272)
  t621 = extract<15:8>(v12272)
  t622 = extract<63:56>(v12285)
  t623 = extract<55:48>(v12285)
  t624 = extract<47:40>(v12285)
  t625 = extract<39:32>(v12285)
  t626 = extract<31:24>(v12285)
  t627 = extract<23:16>(v12285)
  t628 = extract<15:8>(v12285)
  t629 = extract<63:56>(v12322)
  t630 = extract<55:48>(v12322)
  t631 = extract<47:40>(v12322)
  t632 = extract<39:32>(v12322)
  t633 = extract<31:24>(v12322)
  t634 = extract<23:16>(v12322)
  t635 = extract<15:8>(v12322)
  t636 = extract<63:56>(v11270)
  t637 = extract<55:48>(v11270)
  t638 = extract<47:40>(v11270)
  t639 = extract<39:32>(v11270)
  t640 = extract<31:24>(v11270)
  t641 = extract<23:16>(v11270)
  t642 = extract<15:8>(v11270)
  t643 = extract<63:56>(v12346)
  t644 = extract<55:48>(v12346)
  t645 = extract<47:40>(v12346)
  t646 = extract<39:32>(v12346)
  t647 = extract<31:24>(v12346)
  t648 = extract<23:16>(v12346)
  t649 = extract<15:8>(v12346)
  t650 = extract<63:56>(v11680)
  t651 = extract<55:48>(v11680)
  t652 = extract<47:40>(v11680)
  t653 = extract<39:32>(v11680)
  t654 = extract<31:24>(v11680)
  t655 = extract<23:16>(v11680)
  t656 = extract<15:8>(v11680)
  t657 = extract<63:56>(v13096)
  t658 = extract<55:48>(v13096)
  t659 = extract<47:40>(v13096)
  t660 = extract<39:32>(v13096)
  t661 = extract<31:24>(v13096)
  t662 = extract<23:16>(v13096)
  t663 = extract<15:8>(v13096)
  t664 = extract<63:56>(v13104)
  t665 = extract<55:48>(v13104)
  t666 = extract<47:40>(v13104)
  t667 = extract<39:32>(v13104)
  t668 = extract<31:24>(v13104)
  t669 = extract<23:16>(v13104)
  t670 = extract<15:8>(v13104)
  t671 = extract<63:56>(v13136)
  t672 = extract<55:48>(v13136)
  t673 = extract<47:40>(v13136)
  t674 = extract<39:32>(v13136)
  t675 = extract<31:24>(v13136)
  t676 = extract<23:16>(v13136)
  t677 = extract<15:8>(v13136)
  t678 = extract<63:56>(v13134)
  t679 = extract<55:48>(v13134)
  t680 = extract<47:40>(v13134)
  t681 = extract<39:32>(v13134)
  t682 = extract<31:24>(v13134)
  t683 = extract<23:16>(v13134)
  t684 = extract<15:8>(v13134)
  t685 = extract<7:0>(v13282)
  t686 = (0x2 * extract<7:0>(v13282))
  t687 = (0x3 * extract<7:0>(v13282))
  t688 = (0x4 * extract<7:0>(v13282))
  t689 = (0x5 * extract<7:0>(v13282))
  t690 = (0x6 * extract<7:0>(v13282))
  t691 = (0x7 * extract<7:0>(v13282))
  t692 = (0x8 * extract<7:0>(v13282))
  t693 = (0x9 * extract<7:0>(v13282))
  t694 = (0xa * extract<7:0>(v13282))
  t695 = (0xb * extract<7:0>(v13282))
  t696 = (0xc * extract<7:0>(v13282))
  t697 = (0xd * extract<7:0>(v13282))
  t698 = (0xe * extract<7:0>(v13282))
  t699 = (0xf * extract<7:0>(v13282))
  t700 = (0x10 * extract<7:0>(v13282))
  t701 = (0x11 * extract<7:0>(v13282))
  t702 = (0x12 * extract<7:0>(v13282))
  t703 = (0x13 * extract<7:0>(v13282))
  t704 = (0x14 * extract<7:0>(v13282))
  t705 = (0x15 * extract<7:0>(v13282))
  t706 = (0x16 * extract<7:0>(v13282))
  t707 = (0x17 * extract<7:0>(v13282))
  t708 = (0x18 * extract<7:0>(v13282))
  t709 = (0x19 * extract<7:0>(v13282))
  t710 = (0x1a * extract<7:0>(v13282))
  t711 = (0x1b * extract<7:0>(v13282))
  t712 = (0x1c * extract<7:0>(v13282))
  t713 = (0x1d * extract<7:0>(v13282))
  t714 = (0x1e * extract<7:0>(v13282))
  t715 = (0x1f * extract<7:0>(v13282))
  t716 = (0x20 * extract<7:0>(v13282))
  t717 = (0x21 * extract<7:0>(v13282))
  t718 = (0x22 * extract<7:0>(v13282))
  t719 = (0x23 * extract<7:0>(v13282))
  t720 = (0x24 * extract<7:0>(v13282))
  t721 = (0x25 * extract<7:0>(v13282))
  t722 = (0x26 * extract<7:0>(v13282))
  t723 = (0x27 * extract<7:0>(v13282))
  t724 = (0x28 * extract<7:0>(v13282))
  t725 = (0x29 * extract<7:0>(v13282))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14194be21: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427a8185: mov rbp, rsp
    rbp = v2770;

    // 0x1427a818f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427a819a: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1427a81a9: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1427a81b1: mov edx, eax
    rdx = t1;

    // 0x1427a81b3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1427a81e7: lea rax, [rdx + r10]
    rax = t2;

    // 0x1427a8212: setb bl
    rbx = t3;

    // 0x1427a821f: sub rcx, r10
    rcx = t4;

    // 0x1427a8229: mov rdi, rcx
    rdi = v2919;

    // 0x1427a822c: sub rdi, rdx
    rdi = t5;

    // 0x1427a822f: mov edx, ebx
    rdx = t6;

    // 0x1427a8231: or dl, r14b
    rdx = t7;

    // 0x1427a8238: imul rdi, r9
    rdi = v2940;

    // 0x1427a8240: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1427a824c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1427a8261: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1427a826d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1427a8279: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1427a8281: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1427a8290: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1427a829c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1427a82a8: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1427a82b7: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1427a82c3: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1427a82e9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1427a8303: mov eax, esi
    rax = t8;

    // 0x1427a830c: sub rcx, rax
    rcx = t9;

    // 0x1427a830f: add rax, r10
    rax = t10;

    // 0x1427a8312: imul rcx, r9
    rcx = v3175;

    // 0x1427a831e: mov rcx, r8
    rcx = v3040;

    // 0x1427a8321: mov r9, r8
    r9 = v3040;

    // 0x1427a8338: mov r8, qword ptr [rbp - 0x38]
    r8 = v2823;

    // 0x1427a8342: mov rdi, rcx
    rdi = v3214;

    // 0x1427a8367: mov r11, r8
    r11 = v3224;

    // 0x1427a83ed: mov rax, qword ptr [rbp - 0x78]
    rax = v3027;

    // 0x1427a843b: mov rax, qword ptr [rbp - 0x148]
    rax = v2805;

    // 0x1427a846b: mov r8, rdx
    r8 = v3212;

    // 0x1427a846e: mov rax, qword ptr [rbp - 0x98]
    rax = v2818;

    // 0x1427a84cd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3042;

    // 0x1427a852e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3148;

    // 0x1427a8535: mov r12, rax
    r12 = v3786;

    // 0x1427a8538: xor r12, r15
    r12 = v3773;

    // 0x1427a853f: mov rcx, r12
    rcx = v3797;

    // 0x1427a8546: mov rdx, r12
    rdx = v3797;

    // 0x1427a856e: mov r15, rax
    r15 = v3786;

    // 0x1427a8571: mov rsi, rax
    rsi = v3786;

    // 0x1427a8574: xor r15, rbx
    r15 = v3847;

    // 0x1427a857b: mov rcx, r15
    rcx = v3860;

    // 0x1427a8582: mov r12, r15
    r12 = v3860;

    // 0x1427a85a0: xor rax, r13
    rax = v3907;

    // 0x1427a85a7: mov rcx, rax
    rcx = v3916;

    // 0x1427a85ae: mov r15, rax
    r15 = v3916;

    // 0x1427a85d9: mov r12, rsi
    r12 = v3851;

    // 0x1427a85dc: xor r12, rax
    r12 = v3972;

    // 0x1427a85e3: mov rcx, r12
    rcx = v3983;

    // 0x1427a85ea: mov r13, r12
    r13 = v3983;

    // 0x1427a8619: imul rax, qword ptr [rbp - 0x90]
    rax = t11;

    // 0x1427a8633: sub r15b, al
    r15 = t12;

    // 0x1427a8636: add r15b, 0xf7
    r15 = t13;

    // 0x1427a8658: or rcx, rbx
    rcx = v3947;

    // 0x1427a8670: mov r13, qword ptr [rbp - 0x70]
    r13 = v3195;

    // 0x1427a8674: mov r12, r13
    r12 = v4140;

    // 0x1427a8677: xor r12, rbx
    r12 = v4138;

    // 0x1427a867e: mov rcx, r12
    rcx = v4151;

    // 0x1427a8685: mov rdx, r12
    rdx = v4151;

    // 0x1427a8699: mov rax, r13
    rax = v4140;

    // 0x1427a869c: mov r8, r13
    r8 = v4140;

    // 0x1427a869f: xor rax, rsi
    rax = v4180;

    // 0x1427a86a6: mov rcx, rax
    rcx = v4193;

    // 0x1427a86ad: mov r13, rax
    r13 = v4193;

    // 0x1427a86df: mov rsi, r8
    rsi = v4184;

    // 0x1427a86e2: xor rsi, rax
    rsi = v4260;

    // 0x1427a86e9: mov rcx, rsi
    rcx = v4271;

    // 0x1427a86f0: mov r13, rsi
    r13 = v4271;

    // 0x1427a871b: mov rsi, r8
    rsi = v4184;

    // 0x1427a871e: xor rsi, rax
    rsi = v4327;

    // 0x1427a8725: mov rcx, rsi
    rcx = v4338;

    // 0x1427a872c: mov r13, rsi
    r13 = v4338;

    // 0x1427a8763: or rbx, r12
    rbx = v4253;

    // 0x1427a8773: mul r15b
    rax = t14;

    // 0x1427a8776: add al, byte ptr [rbp - 0x138]
    rax = t15;

    // 0x1427a877c: movzx eax, al
    rax = t16;

    // 0x1427a8789: mov r12, rax
    r12 = v4466;

    // 0x1427a878c: mov r10, rax
    r10 = v4466;

    // 0x1427a878f: xor r12, r15
    r12 = t17;

    // 0x1427a8792: imul r12, r15
    r12 = t18;

    // 0x1427a8796: mov rcx, r12
    rcx = v4481;

    // 0x1427a8799: shr rcx, 0x3c
    rcx = t19;

    // 0x1427a879d: mov rbx, r12
    rbx = v4481;

    // 0x1427a87a0: shr rbx, 0x20
    rbx = t20;

    // 0x1427a87a4: shr rbx, cl
    rbx = t21;

    // 0x1427a87b1: mov rsi, rax
    rsi = v4466;

    // 0x1427a87b4: xor rsi, rdx
    rsi = t22;

    // 0x1427a87b7: imul rsi, rdx
    rsi = t23;

    // 0x1427a87bb: mov rcx, rsi
    rcx = v4521;

    // 0x1427a87be: shr rcx, 0x3c
    rcx = t24;

    // 0x1427a87c2: mov rax, rsi
    rax = v4521;

    // 0x1427a87c5: shr rax, 0x20
    rax = t25;

    // 0x1427a87c9: shr rax, cl
    rax = t26;

    // 0x1427a87cc: xor rbx, r12
    rbx = t27;

    // 0x1427a87cf: imul rbx, r15
    rbx = t28;

    // 0x1427a87d3: xor rax, rsi
    rax = t29;

    // 0x1427a87d6: imul rax, rdx
    rax = t30;

    // 0x1427a87da: xor rbx, rax
    rbx = t31;

    // 0x1427a87e7: xor rcx, rbx
    rcx = t32;

    // 0x1427a87f1: sete r14b
    r14 = t33;

    // 0x1427a8803: mov r8, r10
    r8 = v4472;

    // 0x1427a880d: mov rsi, r10
    rsi = v4472;

    // 0x1427a8810: xor rsi, rdx
    rsi = t34;

    // 0x1427a8813: imul rsi, rdx
    rsi = t35;

    // 0x1427a8817: mov rcx, rsi
    rcx = v4629;

    // 0x1427a881a: shr rcx, 0x3c
    rcx = t36;

    // 0x1427a881e: mov rbx, rsi
    rbx = v4629;

    // 0x1427a8821: shr rbx, 0x20
    rbx = t37;

    // 0x1427a8825: shr rbx, cl
    rbx = t38;

    // 0x1427a8828: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3705;

    // 0x1427a883a: xor rbx, rsi
    rbx = t39;

    // 0x1427a883d: imul rbx, rdx
    rbx = t40;

    // 0x1427a8841: xor rbx, rax
    rbx = t41;

    // 0x1427a8852: xor rcx, rbx
    rcx = t42;

    // 0x1427a885c: sete r10b
    r10 = t43;

    // 0x1427a886e: mov rsi, r8
    rsi = v4607;

    // 0x1427a8871: xor rsi, rdx
    rsi = t44;

    // 0x1427a8874: imul rsi, rdx
    rsi = t45;

    // 0x1427a8878: mov rcx, rsi
    rcx = v4739;

    // 0x1427a887b: shr rcx, 0x3c
    rcx = t46;

    // 0x1427a887f: mov rbx, rsi
    rbx = v4739;

    // 0x1427a8882: shr rbx, 0x20
    rbx = t47;

    // 0x1427a8886: shr rbx, cl
    rbx = t48;

    // 0x1427a8889: xor rbx, rsi
    rbx = t49;

    // 0x1427a888c: imul rbx, rdx
    rbx = t50;

    // 0x1427a8890: mov ecx, r10d
    rcx = t51;

    // 0x1427a8893: and cl, r14b
    rcx = t52;

    // 0x1427a8896: xor rbx, rax
    rbx = t53;

    // 0x1427a88a5: xor rsi, rbx
    rsi = t54;

    // 0x1427a88af: sete dl
    rdx = t55;

    // 0x1427a88cd: movzx r13d, cl
    r13 = t56;

    // 0x1427a88d1: and r13d, edx
    r13 = t57;

    // 0x1427a88d4: mov rax, r9
    rax = v3828;

    // 0x1427a88d7: imul rax, r13
    rax = t58;

    // 0x1427a88db: mov r9, qword ptr [rbp - 0x20]
    r9 = v3241;

    // 0x1427a88df: add rax, rsi
    rax = t59;

    // 0x1427a88e2: add rax, r9
    rax = t60;

    // 0x1427a8903: mov r10, rdx
    r10 = v4911;

    // 0x1427a8944: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2867;

    // 0x1427a894f: add rdx, rsi
    rdx = v4970;

    // 0x1427a896c: mov r12, qword ptr [rbp - 0x28]
    r12 = v3746;

    // 0x1427a8974: imul r14, r13
    r14 = t61;

    // 0x1427a897f: mov rcx, rdi
    rcx = v5019;

    // 0x1427a8982: mov r8, qword ptr [rbp - 0x88]
    r8 = v3210;

    // 0x1427a898f: sub rsi, r14
    rsi = t62;

    // 0x1427a8995: add rbx, r14
    rbx = t63;

    // 0x1427a8998: mov rax, qword ptr [rbp - 0x18]
    rax = v2958;

    // 0x1427a899c: imul rsi, rax
    rsi = v5041;

    // 0x1427a89a0: add rbx, rsi
    rbx = t64;

    // 0x1427a89a3: mov r14, qword ptr [rbp - 0x48]
    r14 = v4881;

    // 0x1427a89af: mov rsi, r9
    rsi = v4871;

    // 0x1427a89b5: sub rsi, r14
    rsi = v5087;

    // 0x1427a89b8: add r14, rdi
    r14 = v5019;

    // 0x1427a89bb: mov r9, r14
    r9 = v5103;

    // 0x1427a89c2: mov rdi, rsi
    rdi = v5113;

    // 0x1427a8a39: mov r14, r12
    r14 = v5011;

    // 0x1427a8a3f: imul r9, r13
    r9 = t65;

    // 0x1427a8a43: sub rsi, r9
    rsi = t66;

    // 0x1427a8a46: imul rsi, rax
    rsi = v5259;

    // 0x1427a8a4d: mov r10, r8
    r10 = v5023;

    // 0x1427a8a50: add rdx, r9
    rdx = t67;

    // 0x1427a8a53: add rdx, rsi
    rdx = t68;

    // 0x1427a8aa4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3042;

    // 0x1427a8ab8: mov rdx, rcx
    rdx = v5377;

    // 0x1427a8adf: mov rsi, rax
    rsi = v5408;

    // 0x1427a8af6: add rcx, r9
    rcx = v5316;

    // 0x1427a8b09: imul r8, r13
    r8 = t69;

    // 0x1427a8b0d: add rsi, r8
    rsi = t70;

    // 0x1427a8b10: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2888;

    // 0x1427a8b2b: sub rdx, rsi
    rdx = v5493;

    // 0x1427a8b3e: add rcx, rsi
    rcx = v5519;

    // 0x1427a8b45: add rcx, r8
    rcx = v5527;

    // 0x1427a8b6a: mov rdx, r10
    rdx = v5279;

    // 0x1427a8bb1: add rcx, rsi
    rcx = v5591;

    // 0x1427a8bc4: imul r8, r13
    r8 = t71;

    // 0x1427a8bcc: add rsi, r8
    rsi = t72;

    // 0x1427a8be3: sub rdx, rsi
    rdx = v5709;

    // 0x1427a8bf6: mov r9, rdi
    r9 = v5365;

    // 0x1427a8bf9: add rcx, rsi
    rcx = v5735;

    // 0x1427a8c00: add rcx, r8
    rcx = v5745;

    // 0x1427a8c5c: add r8, rcx
    r8 = v5771;

    // 0x1427a8c6f: imul rsi, r13
    rsi = t73;

    // 0x1427a8c73: add rcx, rsi
    rcx = t74;

    // 0x1427a8c76: mov r13, rbx
    r13 = v5478;

    // 0x1427a8c8d: sub rdx, rcx
    rdx = v5889;

    // 0x1427a8ca0: add r8, rcx
    r8 = v5915;

    // 0x1427a8ca7: add r8, rsi
    r8 = v5923;

    // 0x1427a8cdf: add rcx, rdx
    rcx = v5956;

    // 0x1427a8d13: sub rdx, rsi
    rdx = v6042;

    // 0x1427a8d26: add rcx, rsi
    rcx = v6068;

    // 0x1427a8d3a: add rdx, rdi
    rdx = v6086;

    // 0x1427a8d4e: mov r14, rax
    r14 = v5767;

    // 0x1427a8d51: mov rdi, rax
    rdi = v5767;

    // 0x1427a8d54: xor rdi, rsi
    rdi = v6117;

    // 0x1427a8d5b: mov rcx, rdi
    rcx = v6130;

    // 0x1427a8d62: mov rdx, rdi
    rdx = v6130;

    // 0x1427a8d76: mov r9, rax
    r9 = v5767;

    // 0x1427a8d79: xor r9, r8
    r9 = v6159;

    // 0x1427a8d80: mov rcx, r9
    rcx = v6170;

    // 0x1427a8d87: mov r10, r9
    r10 = v6170;

    // 0x1427a8da9: mov r8, rax
    r8 = v5767;

    // 0x1427a8dac: xor r8, rdi
    r8 = v6221;

    // 0x1427a8db3: mov rcx, r8
    rcx = v6232;

    // 0x1427a8dba: mov rsi, r8
    rsi = v6232;

    // 0x1427a8dd8: mov r8, rax
    r8 = v5767;

    // 0x1427a8ddb: xor r8, rdi
    r8 = v6279;

    // 0x1427a8de2: mov rcx, r8
    rcx = v6290;

    // 0x1427a8de9: mov r9, r8
    r9 = v6290;

    // 0x1427a8df0: shr r9, cl
    r9 = v6305;

    // 0x1427a8e41: mov r9, rax
    r9 = v5767;

    // 0x1427a8e44: xor r9, r8
    r9 = v6399;

    // 0x1427a8e4b: mov rcx, r9
    rcx = v6410;

    // 0x1427a8e52: mov r10, r9
    r10 = v6410;

    // 0x1427a8e78: mov r10, rdx
    r10 = v6474;

    // 0x1427a8e85: mov r9, rax
    r9 = v5767;

    // 0x1427a8e88: xor r9, r8
    r9 = v6478;

    // 0x1427a8e8f: mov rcx, r9
    rcx = v6489;

    // 0x1427a8e96: mov rdx, r9
    rdx = v6489;

    // 0x1427a8ea3: mov rax, r10
    rax = v6518;

    // 0x1427a8ebb: mov r9, r14
    r9 = v6119;

    // 0x1427a8ebe: xor r9, r8
    r9 = v6549;

    // 0x1427a8ec5: mov rcx, r9
    rcx = v6560;

    // 0x1427a8ecc: mov rdi, r9
    rdi = v6560;

    // 0x1427a8eea: mov r9, r14
    r9 = v6119;

    // 0x1427a8eed: xor r9, r8
    r9 = v6607;

    // 0x1427a8ef4: mov rcx, r9
    rcx = v6618;

    // 0x1427a8efb: mov r10, r9
    r10 = v6618;

    // 0x1427a8f02: shr r10, cl
    r10 = v6633;

    // 0x1427a8f39: mov r15, r11
    r15 = v3277;

    // 0x1427a8f4d: sub rdi, rsi
    rdi = v6722;

    // 0x1427a8f64: mov r9, r14
    r9 = v6119;

    // 0x1427a8f67: xor r9, r8
    r9 = v6745;

    // 0x1427a8f6e: mov rcx, r9
    rcx = v6756;

    // 0x1427a8f75: mov r10, r9
    r10 = v6756;

    // 0x1427a8fa0: mov r11, r8
    r11 = v6827;

    // 0x1427a8fad: mov r9, r14
    r9 = v6119;

    // 0x1427a8fb0: mov rax, r14
    rax = v6119;

    // 0x1427a8fb3: xor r9, r8
    r9 = v6831;

    // 0x1427a8fba: mov rcx, r9
    rcx = v6844;

    // 0x1427a8fc1: mov r10, r9
    r10 = v6844;

    // 0x1427a8fe7: add rdi, rsi
    rdi = v6683;

    // 0x1427a8fea: mov rcx, r10
    rcx = v6904;

    // 0x1427a8fed: sub rcx, rdi
    rcx = v6930;

    // 0x1427a9001: add rsi, rdi
    rsi = v6922;

    // 0x1427a900e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4472;

    // 0x1427a9015: xor rdi, rdx
    rdi = t75;

    // 0x1427a9018: imul rdi, rdx
    rdi = t76;

    // 0x1427a901c: mov rcx, rdi
    rcx = v6973;

    // 0x1427a901f: shr rcx, 0x3c
    rcx = t77;

    // 0x1427a9023: mov r8, rdi
    r8 = v6973;

    // 0x1427a9026: shr r8, 0x20
    r8 = t78;

    // 0x1427a902a: shr r8, cl
    r8 = t79;

    // 0x1427a902d: xor r8, rdi
    r8 = t80;

    // 0x1427a9030: imul r8, rdx
    r8 = t81;

    // 0x1427a9034: xor r8, qword ptr [rbp - 0x30]
    r8 = t82;

    // 0x1427a904f: sub rdx, rsi
    rdx = v7040;

    // 0x1427a9061: mov r12, rdx
    r12 = v7063;

    // 0x1427a9064: sub r8, r10
    r8 = v7013;

    // 0x1427a9071: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3148;

    // 0x1427a9078: mov r11, rbx
    r11 = v7081;

    // 0x1427a907b: xor r11, r9
    r11 = v7079;

    // 0x1427a9082: mov rcx, r11
    rcx = v7092;

    // 0x1427a9089: mov rdx, r11
    rdx = v7092;

    // 0x1427a9090: shr rdx, cl
    rdx = v7107;

    // 0x1427a909d: add rdi, r8
    rdi = t83;

    // 0x1427a90b1: mov r11, rbx
    r11 = v7081;

    // 0x1427a90b4: mov r14, rbx
    r14 = v7081;

    // 0x1427a90b7: xor r11, r9
    r11 = v7142;

    // 0x1427a90be: mov rcx, r11
    rcx = v7155;

    // 0x1427a90c5: mov r8, r11
    r8 = v7155;

    // 0x1427a90e3: mov r11, rbx
    r11 = v7081;

    // 0x1427a90e6: xor r11, r9
    r11 = v7202;

    // 0x1427a90ed: mov rcx, r11
    rcx = v7213;

    // 0x1427a90f4: mov rbx, r11
    rbx = v7213;

    // 0x1427a9133: mov r9, qword ptr [rbp - 0x10]
    r9 = v4858;

    // 0x1427a9152: mov r15, r14
    r15 = v7146;

    // 0x1427a9155: mov r9, r14
    r9 = v7146;

    // 0x1427a9158: xor r9, r8
    r9 = v7341;

    // 0x1427a915f: mov rcx, r9
    rcx = v7354;

    // 0x1427a9166: mov r11, r9
    r11 = v7354;

    // 0x1427a9196: mov r14, rcx
    r14 = v7435;

    // 0x1427a91a3: mov r9, r15
    r9 = v7343;

    // 0x1427a91a6: xor r9, r8
    r9 = v7439;

    // 0x1427a91ad: mov rcx, r9
    rcx = v7450;

    // 0x1427a91b4: mov r11, r9
    r11 = v7450;

    // 0x1427a91bb: shr r11, cl
    r11 = v7465;

    // 0x1427a91d2: sub r11, rsi
    r11 = v7510;

    // 0x1427a91d5: sub r11, r12
    r11 = v7517;

    // 0x1427a91d8: mov r13, r12
    r13 = v7069;

    // 0x1427a91db: sub r11, rdi
    r11 = v7525;

    // 0x1427a91ef: sub r10, rdi
    r10 = v7300;

    // 0x1427a91f2: sub r10, r8
    r10 = v7557;

    // 0x1427a91ff: add r11, r10
    r11 = v7573;

    // 0x1427a920c: mov r10, rax
    r10 = v6835;

    // 0x1427a920f: xor r10, r9
    r10 = v7583;

    // 0x1427a9216: mov rcx, r10
    rcx = v7594;

    // 0x1427a921d: mov rdx, r10
    rdx = v7594;

    // 0x1427a9234: mov rbx, rax
    rbx = v6835;

    // 0x1427a9237: mov r12, rax
    r12 = v6835;

    // 0x1427a923a: xor rbx, r10
    rbx = v7630;

    // 0x1427a9241: mov rcx, rbx
    rcx = v7643;

    // 0x1427a9248: mov r15, rbx
    r15 = v7643;

    // 0x1427a925d: mov rax, qword ptr [rbp - 0x38]
    rax = v2823;

    // 0x1427a9263: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2867;

    // 0x1427a928f: mov r15, r9
    r15 = v7741;

    // 0x1427a92a3: mov r10, r12
    r10 = v7634;

    // 0x1427a92a6: mov rax, r12
    rax = v7634;

    // 0x1427a92a9: xor r10, r9
    r10 = v7756;

    // 0x1427a92b0: mov rcx, r10
    rcx = v7769;

    // 0x1427a92b7: mov rbx, r10
    rbx = v7769;

    // 0x1427a92ea: mov r10, rax
    r10 = v7760;

    // 0x1427a92f4: xor r10, r9
    r10 = v7832;

    // 0x1427a92fb: mov rcx, r10
    rcx = v7854;

    // 0x1427a9302: mov rbx, r10
    rbx = v7854;

    // 0x1427a9347: xor rax, r10
    rax = v7945;

    // 0x1427a934e: mov rcx, rax
    rcx = v7954;

    // 0x1427a9355: mov r14, rax
    r14 = v7954;

    // 0x1427a9370: mov rcx, r14
    rcx = v7994;

    // 0x1427a9373: sub rcx, rsi
    rcx = v8012;

    // 0x1427a9376: sub rcx, r13
    rcx = v8014;

    // 0x1427a9379: sub rcx, rdi
    rcx = v8022;

    // 0x1427a937c: sub rcx, r8
    rcx = v8030;

    // 0x1427a937f: sub rcx, r11
    rcx = v8038;

    // 0x1427a938f: add rsi, qword ptr [rbp - 0x168]
    rsi = v2792;

    // 0x1427a9396: add rsi, r13
    rsi = v8064;

    // 0x1427a9399: add rsi, rdi
    rsi = v8072;

    // 0x1427a939c: add rsi, r8
    rsi = v8080;

    // 0x1427a939f: add rsi, r11
    rsi = v8088;

    // 0x1427a93c1: add rax, rdx
    rax = v8106;

    // 0x1427a93cb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2823;

    // 0x1427a93d7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5549;

    // 0x1427a93de: mov rdx, rdi
    rdx = v8176;

    // 0x1427a93e4: mov rax, qword ptr [rbp - 0x150]
    rax = v2975;

    // 0x1427a93eb: sub rax, rdx
    rax = v8187;

    // 0x1427a93f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3068;

    // 0x1427a9402: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a940a: add rdx, rcx
    rdx = v8229;

    // 0x1427a940d: sub r14, rdx
    r14 = v8209;

    // 0x1427a9410: mov r12, qword ptr [rbp - 0x80]
    r12 = v6704;

    // 0x1427a9418: add rcx, r14
    rcx = v8251;

    // 0x1427a941b: sub rax, rcx
    rax = v8189;

    // 0x1427a9420: mov r8, rsi
    r8 = v8157;

    // 0x1427a9429: mov rsi, rdi
    rsi = v8176;

    // 0x1427a942f: mov r9, rax
    r9 = v8263;

    // 0x1427a9437: sub rsi, rdx
    rsi = v8292;

    // 0x1427a943a: sub rsi, r14
    rsi = v8305;

    // 0x1427a943d: sub rsi, r9
    rsi = v8313;

    // 0x1427a9440: mov r11, rsi
    r11 = v8321;

    // 0x1427a944c: sub rax, rbx
    rax = v8263;

    // 0x1427a944f: mov r10, rax
    r10 = v8337;

    // 0x1427a9452: mov r15, qword ptr [rbp - 0x10]
    r15 = v7310;

    // 0x1427a9466: sub rsi, r11
    rsi = v8321;

    // 0x1427a9469: sub rsi, r10
    rsi = v8377;

    // 0x1427a946c: sub rdi, rdx
    rdi = v8370;

    // 0x1427a946f: sub rdi, r14
    rdi = v8393;

    // 0x1427a9472: sub rdi, r9
    rdi = v8401;

    // 0x1427a9475: sub rdi, r11
    rdi = v8409;

    // 0x1427a9478: mov r9, qword ptr [rbp - 0x20]
    r9 = v7481;

    // 0x1427a9480: sub rdi, r10
    rdi = v8417;

    // 0x1427a9483: sub rdi, rsi
    rdi = v8431;

    // 0x1427a9486: add rsi, r10
    rsi = v8349;

    // 0x1427a9489: add r14, rdx
    r14 = v8233;

    // 0x1427a948c: add r14, rbx
    r14 = v8335;

    // 0x1427a948f: sub rax, rsi
    rax = v8337;

    // 0x1427a9492: add r14, rsi
    r14 = v8447;

    // 0x1427a949a: sub rax, rdi
    rax = v8471;

    // 0x1427a949d: add r14, rdi
    r14 = v8487;

    // 0x1427a94a4: add r14, rax
    r14 = v8507;

    // 0x1427a94ae: mov r13, qword ptr [rbp - 0x158]
    r13 = v2988;

    // 0x1427a94b5: mov rax, qword ptr [rbp - 0x68]
    rax = v3094;

    // 0x1427a94b9: sub r13, rax
    r13 = t84;

    // 0x1427a94bc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a94c4: add rax, rcx
    rax = v8532;

    // 0x1427a94ce: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3001;

    // 0x1427a94d2: sub rdx, rax
    rdx = t85;

    // 0x1427a94dd: add rcx, rdx
    rcx = v8577;

    // 0x1427a94e0: sub r13, rcx
    r13 = v8534;

    // 0x1427a94e6: mov r12, r13
    r12 = v8600;

    // 0x1427a94ee: mov rdi, rcx
    rdi = v8608;

    // 0x1427a94f1: sub rdi, r12
    rdi = v8622;

    // 0x1427a94f4: mov r14, rdi
    r14 = v8624;

    // 0x1427a9507: sub r13, rax
    r13 = v8600;

    // 0x1427a950a: mov rax, r13
    rax = v8651;

    // 0x1427a9518: sub rdi, r14
    rdi = v8624;

    // 0x1427a951b: sub rdi, rax
    rdi = v8676;

    // 0x1427a9527: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3055;

    // 0x1427a952b: mov r15d, edx
    r15 = t86;

    // 0x1427a952e: and r15d, esi
    r15 = t87;

    // 0x1427a9531: mov r8d, edx
    r8 = t88;

    // 0x1427a9534: and r8d, 0x10cc45
    r8 = t89;

    // 0x1427a953b: add r8d, r8d
    r8 = t90;

    // 0x1427a953e: lea eax, [rdx + 0x30cc45]
    rax = t91;

    // 0x1427a9544: and eax, esi
    rax = t92;

    // 0x1427a9546: neg r8d
    r8 = t93;

    // 0x1427a9549: lea r9d, [rdx + r8]
    r9 = t94;

    // 0x1427a954d: add r9d, 0x30cc45
    r9 = t95;

    // 0x1427a9554: and r9d, esi
    r9 = t96;

    // 0x1427a9557: mov r8, rdx
    r8 = v8698;

    // 0x1427a955a: shr r8, 0x16
    r8 = t97;

    // 0x1427a955e: mov r10d, r8d
    r10 = t98;

    // 0x1427a9561: and r10d, esi
    r10 = t99;

    // 0x1427a9564: mov r11, rdx
    r11 = v8698;

    // 0x1427a9567: shr r11, 0x15
    r11 = t100;

    // 0x1427a956b: and r11d, 0x36d1cb
    r11 = t101;

    // 0x1427a9577: seta bl
    rbx = t102;

    // 0x1427a957d: adc r8d, 0x3b68e5
    r8 = t103;

    // 0x1427a9584: mov eax, r8d
    rax = t103;

    // 0x1427a9587: sub eax, r11d
    rax = t104;

    // 0x1427a958a: sub eax, ebx
    rax = t105;

    // 0x1427a958c: mov esi, eax
    rsi = t105;

    // 0x1427a958e: shl rax, 0x16
    rax = t106;

    // 0x1427a9592: or r9, rax
    r9 = t107;

    // 0x1427a959a: and esi, eax
    rsi = t108;

    // 0x1427a959c: mov r15, rdx
    r15 = v8698;

    // 0x1427a959f: shr r15, 0x2c
    r15 = t109;

    // 0x1427a95a3: mov rax, rdx
    rax = v8698;

    // 0x1427a95a6: shr rax, 0x2b
    rax = t110;

    // 0x1427a95aa: and eax, 0xd43f1
    rax = t111;

    // 0x1427a95b4: and r8d, edx
    r8 = t112;

    // 0x1427a95bc: seta dl
    rdx = t113;

    // 0x1427a95bf: add r11d, ebx
    r11 = t114;

    // 0x1427a95c2: neg r11d
    r11 = t115;

    // 0x1427a95ce: sete sil
    rsi = t116;

    // 0x1427a95d2: and esi, ebx
    rsi = t117;

    // 0x1427a95d4: or esi, edx
    rsi = t118;

    // 0x1427a95d6: add esi, eax
    rsi = t119;

    // 0x1427a95db: adc r15d, 0
    r15 = t120;

    // 0x1427a95df: sub r15d, esi
    r15 = t121;

    // 0x1427a95e2: add r15d, 0xea1f8
    r15 = t122;

    // 0x1427a95e9: shl r15, 0x2c
    r15 = t123;

    // 0x1427a95f7: and r9, rax
    r9 = t124;

    // 0x1427a95fa: or r9, r15
    r9 = t125;

    // 0x1427a9604: sub rcx, qword ptr [rbp - 0x68]
    rcx = t126;

    // 0x1427a9608: add rcx, r9
    rcx = t127;

    // 0x1427a960b: sub rcx, r12
    rcx = v9077;

    // 0x1427a960e: sub rcx, r14
    rcx = v9085;

    // 0x1427a9611: mov rax, qword ptr [rbp - 0x188]
    rax = v8661;

    // 0x1427a9618: sub rcx, rax
    rcx = v9093;

    // 0x1427a961b: sub rcx, rdi
    rcx = v9103;

    // 0x1427a961e: add rdi, rax
    rdi = v9101;

    // 0x1427a9621: mov rax, qword ptr [rbp - 0x58]
    rax = v8577;

    // 0x1427a9625: add rax, qword ptr [rbp - 0x198]
    rax = v8548;

    // 0x1427a962c: add rax, qword ptr [rbp - 0x190]
    rax = v9129;

    // 0x1427a9633: sub r13, rdi
    r13 = v8651;

    // 0x1427a9636: add rax, rdi
    rax = v9137;

    // 0x1427a9639: mov r12, qword ptr [rbp - 0x48]
    r12 = v7700;

    // 0x1427a9641: sub r13, rcx
    r13 = v9145;

    // 0x1427a9644: add rax, rcx
    rax = v9153;

    // 0x1427a9647: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8116;

    // 0x1427a9652: add rax, r13
    rax = v9175;

    // 0x1427a9659: mov rax, qword ptr [rbp - 0xb0]
    rax = v4704;

    // 0x1427a9660: or rax, qword ptr [rbp - 0xb8]
    rax = t128;

    // 0x1427a9667: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3210;

    // 0x1427a966e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3001;

    // 0x1427a9675: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4834;

    // 0x1427a967f: or rax, qword ptr [rbp - 0xa8]
    rax = t129;

    // 0x1427a9686: setne al
    rax = t130;

    // 0x1427a9690: or al, byte ptr [rbp - 2]
    rax = t131;

    // 0x1427a9693: movzx r8d, al
    r8 = t132;

    // 0x1427a9697: mov r9, qword ptr [rbp - 0x30]
    r9 = v7050;

    // 0x1427a969e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7481;

    // 0x1427a96ac: mov rax, rsi
    rax = v9231;

    // 0x1427a96b3: sub rcx, rax
    rcx = v9248;

    // 0x1427a96ba: add rcx, rax
    rcx = v9298;

    // 0x1427a96bd: mov rax, rdx
    rax = v9219;

    // 0x1427a96c0: add rax, rcx
    rax = v9322;

    // 0x1427a96ca: add rcx, rax
    rcx = v9324;

    // 0x1427a96e2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3014;

    // 0x1427a96e9: mov rcx, r15
    rcx = v9372;

    // 0x1427a96ec: sub rcx, rax
    rcx = t133;

    // 0x1427a96f9: add rdx, rcx
    rdx = t134;

    // 0x1427a970f: mov cl, byte ptr [rbp - 1]
    rcx = t135;

    // 0x1427a971a: or rax, r10
    rax = v9417;

    // 0x1427a9724: mov r14, r10
    r14 = v9183;

    // 0x1427a9727: imul rdx, rax
    rdx = v9386;

    // 0x1427a972b: add rdi, rdx
    rdi = t136;

    // 0x1427a9735: mov rax, qword ptr [rbp - 0x120]
    rax = v7760;

    // 0x1427a973c: mov rdx, rax
    rdx = v9467;

    // 0x1427a9746: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3027;

    // 0x1427a974a: sub rdi, rax
    rdi = v9490;

    // 0x1427a974d: mov r11, rax
    r11 = v9467;

    // 0x1427a975b: or rax, qword ptr [rbp - 0x28]
    rax = v9513;

    // 0x1427a975f: imul rax, rdi
    rax = v9492;

    // 0x1427a9763: mov rcx, rdx
    rcx = v9471;

    // 0x1427a9766: sub rcx, rax
    rcx = t137;

    // 0x1427a9769: mov r8, qword ptr [rbp - 0x70]
    r8 = v3195;

    // 0x1427a976d: add r8, rcx
    r8 = v9533;

    // 0x1427a9770: mov r10, r8
    r10 = v9543;

    // 0x1427a9777: sub rdi, rax
    rdi = t138;

    // 0x1427a977a: sub rdi, r10
    rdi = v9557;

    // 0x1427a977d: mov rdx, rdi
    rdx = v9565;

    // 0x1427a9785: sub r8, r10
    r8 = v9543;

    // 0x1427a9788: sub r8, rdx
    r8 = v9579;

    // 0x1427a978f: sub rdi, rdx
    rdi = v9565;

    // 0x1427a9792: sub rdi, r8
    rdi = v9599;

    // 0x1427a9795: mov r13, qword ptr [rbp - 0x40]
    r13 = v3055;

    // 0x1427a9799: add rcx, r13
    rcx = t139;

    // 0x1427a979c: sub rcx, r10
    rcx = v9617;

    // 0x1427a979f: add r10, r11
    r10 = v9500;

    // 0x1427a97a2: add r10, rax
    r10 = v9527;

    // 0x1427a97a5: sub rcx, r8
    rcx = v9625;

    // 0x1427a97a8: sub rcx, rdx
    rcx = v9649;

    // 0x1427a97ab: add r10, rdx
    r10 = v9641;

    // 0x1427a97ae: add r10, r8
    r10 = v9665;

    // 0x1427a97b5: mov rax, rdi
    rax = v9607;

    // 0x1427a97b8: sub rax, rcx
    rax = v9685;

    // 0x1427a97bb: add r10, rcx
    r10 = v9673;

    // 0x1427a97c2: add r10, rax
    r10 = v9695;

    // 0x1427a97c9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5549;

    // 0x1427a97d0: mov rcx, r14
    rcx = v9726;

    // 0x1427a97d3: or rcx, r15
    rcx = v9372;

    // 0x1427a97d6: lea rax, [r14 + r15]
    rax = v9372;

    // 0x1427a97da: mov r9, rax
    r9 = v9737;

    // 0x1427a97dd: sub r9, rcx
    r9 = t140;

    // 0x1427a97ea: mov rdx, r14
    rdx = v9726;

    // 0x1427a97f0: mov rsi, rax
    rsi = v9737;

    // 0x1427a97f3: and rsi, rcx
    rsi = t141;

    // 0x1427a97f6: mov r8, r15
    r8 = v9372;

    // 0x1427a97f9: shr r8, 0x28
    r8 = t142;

    // 0x1427a9804: or ebx, r8d
    rbx = t143;

    // 0x1427a980a: adc r14d, r8d
    r14 = t144;

    // 0x1427a980d: and rcx, r9
    rcx = t145;

    // 0x1427a9813: sbb r14d, ebx
    r14 = t146;

    // 0x1427a9816: shl r14, 0x28
    r14 = t147;

    // 0x1427a981a: or r14, rcx
    r14 = t148;

    // 0x1427a981d: mov r12, r13
    r12 = v9615;

    // 0x1427a9820: sub r12, r14
    r12 = t149;

    // 0x1427a9823: mov rcx, r12
    rcx = v9852;

    // 0x1427a982b: add r14, rcx
    r14 = v9843;

    // 0x1427a9833: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3068;

    // 0x1427a983e: mov r8, rdi
    r8 = v9876;

    // 0x1427a9855: mov r11, r8
    r11 = v9889;

    // 0x1427a9875: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5935;

    // 0x1427a987c: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v6098;

    // 0x1427a988d: mov r10, r8
    r10 = v9980;

    // 0x1427a9894: or r13, r10
    r13 = v9990;

    // 0x1427a98d3: or r13, rdx
    r13 = v10076;

    // 0x1427a98d6: sub r13, r14
    r13 = t150;

    // 0x1427a98de: add rcx, r13
    rcx = v10107;

    // 0x1427a98e1: mov rdi, r12
    rdi = v9852;

    // 0x1427a98e4: sub rdi, rcx
    rdi = v10119;

    // 0x1427a98e7: mov r8, rdi
    r8 = v10121;

    // 0x1427a98f9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5549;

    // 0x1427a9900: mov rdx, r10
    rdx = v10137;

    // 0x1427a9906: and rax, rcx
    rax = t151;

    // 0x1427a9909: shr r15, 0x29
    r15 = t152;

    // 0x1427a990d: mov rsi, r10
    rsi = v10137;

    // 0x1427a9916: or ebx, r15d
    rbx = t153;

    // 0x1427a991c: adc esi, r15d
    rsi = t154;

    // 0x1427a991f: and r9, rcx
    r9 = t155;

    // 0x1427a9925: sbb esi, ebx
    rsi = t156;

    // 0x1427a9927: shl rsi, 0x29
    rsi = t157;

    // 0x1427a992b: sub r9, r14
    r9 = t158;

    // 0x1427a992e: add r9, rsi
    r9 = t159;

    // 0x1427a9931: sub r9, r13
    r9 = v10237;

    // 0x1427a993b: sub r9, r8
    r9 = v10245;

    // 0x1427a993e: mov rdx, r9
    rdx = v10264;

    // 0x1427a994d: lea r15, [r14 + r13]
    r15 = v9866;

    // 0x1427a9955: add r15, rax
    r15 = v10289;

    // 0x1427a9958: mov rcx, rdi
    rcx = v10121;

    // 0x1427a995b: sub rcx, rax
    rcx = v10301;

    // 0x1427a996e: sub r9, rdx
    r9 = v10264;

    // 0x1427a9971: sub r9, rcx
    r9 = v10337;

    // 0x1427a9981: add r15, rax
    r15 = v10293;

    // 0x1427a998e: mov rsi, r10
    rsi = v10137;

    // 0x1427a99c9: or rax, rcx
    rax = v10457;

    // 0x1427a9a20: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10131;

    // 0x1427a9a27: add rcx, r13
    rcx = v10107;

    // 0x1427a9a2a: sub rax, rcx
    rax = v10613;

    // 0x1427a9a34: add rax, rsi
    rax = v10646;

    // 0x1427a9a37: sub rax, r14
    rax = t150;

    // 0x1427a9a3a: sub rax, qword ptr [rbp - 0xc0]
    rax = v10661;

    // 0x1427a9a41: sub rax, qword ptr [rbp - 0xa8]
    rax = v10669;

    // 0x1427a9a48: sub rax, r9
    rax = v10677;

    // 0x1427a9a4b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10303;

    // 0x1427a9a4f: sub rcx, qword ptr [rbp - 0x70]
    rcx = v10693;

    // 0x1427a9a58: add r15, rax
    r15 = v10370;

    // 0x1427a9a5b: sub rcx, rax
    rcx = v10695;

    // 0x1427a9a5e: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8116;

    // 0x1427a9a69: add rcx, r15
    rcx = v10707;

    // 0x1427a9a70: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a9a74: mov r12, qword ptr [rbp - 0x60]
    r12 = v3068;

    // 0x1427a9a98: mov rcx, rax
    rcx = v10764;

    // 0x1427a9a9b: sub rcx, r12
    rcx = v10768;

    // 0x1427a9a9e: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v8209;

    // 0x1427a9aa5: add r15, rcx
    r15 = v10770;

    // 0x1427a9aa8: mov r8, qword ptr [rbp - 0x80]
    r8 = v6704;

    // 0x1427a9ab0: sub rax, r15
    rax = v10764;

    // 0x1427a9ab3: mov rsi, rax
    rsi = v10794;

    // 0x1427a9ab6: mov r9, qword ptr [rbp - 0x28]
    r9 = v6875;

    // 0x1427a9acc: add rdi, rcx
    rdi = v10812;

    // 0x1427a9acf: sub rdi, r15
    rdi = v10819;

    // 0x1427a9ad2: sub rdi, rsi
    rdi = v10827;

    // 0x1427a9ae2: add rcx, qword ptr [rbp - 0x140]
    rcx = v3705;

    // 0x1427a9ae9: mov rdi, rdx
    rdi = v10845;

    // 0x1427a9aec: mov r10, qword ptr [rbp - 0x30]
    r10 = v7050;

    // 0x1427a9af4: sub rcx, r15
    rcx = v10853;

    // 0x1427a9af7: sub rcx, rsi
    rcx = v10869;

    // 0x1427a9afa: add rsi, rdi
    rsi = v10865;

    // 0x1427a9afd: sub rdx, rdi
    rdx = v10845;

    // 0x1427a9b00: sub rcx, rdi
    rcx = v10877;

    // 0x1427a9b03: sub rax, rsi
    rax = v10794;

    // 0x1427a9b06: mov rdi, rax
    rdi = v10909;

    // 0x1427a9b09: mov r11, qword ptr [rbp - 0x10]
    r11 = v7310;

    // 0x1427a9b11: sub rdx, rdi
    rdx = v10893;

    // 0x1427a9b14: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7481;

    // 0x1427a9b1c: sub rcx, rdi
    rcx = v10901;

    // 0x1427a9b1f: sub rcx, rdx
    rcx = v10939;

    // 0x1427a9b22: add rdx, rdi
    rdx = v10921;

    // 0x1427a9b25: add r14, r12
    r14 = v10750;

    // 0x1427a9b28: add r14, r15
    r14 = v10790;

    // 0x1427a9b2b: add r14, rsi
    r14 = v10885;

    // 0x1427a9b2e: sub rax, rdx
    rax = v10909;

    // 0x1427a9b31: add r14, rdx
    r14 = v10955;

    // 0x1427a9b34: mov r15, qword ptr [rbp - 0x48]
    r15 = v7700;

    // 0x1427a9b3c: sub rax, rcx
    rax = v10987;

    // 0x1427a9b3f: add r14, rcx
    r14 = v11005;

    // 0x1427a9b42: mov rdi, r13
    rdi = v10723;

    // 0x1427a9b49: add r14, rax
    r14 = v11027;

    // 0x1427a9b4c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3081;

    // 0x1427a9b53: sub rsi, r12
    rsi = v11039;

    // 0x1427a9b56: mov rax, r9
    rax = v10804;

    // 0x1427a9b59: or rax, r8
    rax = v10788;

    // 0x1427a9b60: mov r9, qword ptr [rbp - 0x138]
    r9 = v4045;

    // 0x1427a9b67: mov rcx, r9
    rcx = v11062;

    // 0x1427a9b6a: sub rcx, r12
    rcx = v11064;

    // 0x1427a9b6d: sub rcx, rax
    rcx = v11066;

    // 0x1427a9b70: mov rdx, rbx
    rdx = v10933;

    // 0x1427a9b73: or rdx, r10
    rdx = v10863;

    // 0x1427a9b76: mov r13, r10
    r13 = v10863;

    // 0x1427a9b79: or rdx, r11
    rdx = v10919;

    // 0x1427a9b84: sub rsi, rax
    rsi = v11041;

    // 0x1427a9b87: add rcx, rdx
    rcx = v11100;

    // 0x1427a9b8a: sub rsi, rdx
    rsi = v11106;

    // 0x1427a9b8d: mov rax, rdi
    rax = v11025;

    // 0x1427a9b90: mov r11, rdi
    r11 = v11025;

    // 0x1427a9b93: mov r12, r15
    r12 = v11003;

    // 0x1427a9b96: or rax, r15
    rax = v11003;

    // 0x1427a9b9d: add rsi, rcx
    rsi = v11114;

    // 0x1427a9ba7: mov rax, qword ptr [rbp - 0x68]
    rax = v3094;

    // 0x1427a9bab: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v9051;

    // 0x1427a9bb2: sub rax, rcx
    rax = t160;

    // 0x1427a9bb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9424;

    // 0x1427a9bbc: imul rax, rsi
    rax = v11170;

    // 0x1427a9bc0: add rax, rcx
    rax = t161;

    // 0x1427a9bc7: mov rax, qword ptr [rbp - 0x148]
    rax = v2805;

    // 0x1427a9bce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3148;

    // 0x1427a9bd5: sub rcx, rax
    rcx = t162;

    // 0x1427a9be0: mov r15d, dword ptr [rbp - 0x150]
    r15 = t163;

    // 0x1427a9be7: sub r15, rax
    r15 = t164;

    // 0x1427a9bea: sub r15, rcx
    r15 = v11222;

    // 0x1427a9bf1: add r15, rcx
    r15 = v11215;

    // 0x1427a9bf4: add rax, r15
    rax = v11203;

    // 0x1427a9bfe: add r15, rax
    r15 = v11250;

    // 0x1427a9c01: mov rax, qword ptr [rbp - 0x98]
    rax = v2818;

    // 0x1427a9c08: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2988;

    // 0x1427a9c0f: sub rax, rcx
    rax = t165;

    // 0x1427a9c12: imul rax, rsi
    rax = v11282;

    // 0x1427a9c16: add rax, rcx
    rax = t166;

    // 0x1427a9c42: mov r10, qword ptr [rbp - 0x130]
    r10 = v4472;

    // 0x1427a9c49: mov rsi, r10
    rsi = v11333;

    // 0x1427a9c4c: xor rsi, rax
    rsi = t167;

    // 0x1427a9c4f: imul rsi, rax
    rsi = t168;

    // 0x1427a9c53: mov rcx, rsi
    rcx = v11344;

    // 0x1427a9c56: shr rcx, 0x3c
    rcx = t169;

    // 0x1427a9c5a: mov rdi, rsi
    rdi = v11344;

    // 0x1427a9c5d: shr rdi, 0x20
    rdi = t170;

    // 0x1427a9c61: shr rdi, cl
    rdi = t171;

    // 0x1427a9c70: xor r10, rdx
    r10 = t172;

    // 0x1427a9c73: imul r10, rdx
    r10 = t173;

    // 0x1427a9c77: mov rcx, r10
    rcx = v11389;

    // 0x1427a9c7a: shr rcx, 0x3c
    rcx = t174;

    // 0x1427a9c7e: mov r8, r10
    r8 = v11389;

    // 0x1427a9c81: shr r8, 0x20
    r8 = t175;

    // 0x1427a9c85: shr r8, cl
    r8 = t176;

    // 0x1427a9c88: xor esi, edi
    rsi = t177;

    // 0x1427a9c8a: imul eax, esi
    rax = t178;

    // 0x1427a9c8d: xor r10d, r8d
    r10 = t179;

    // 0x1427a9c90: imul edx, r10d
    rdx = t180;

    // 0x1427a9c94: xor edx, eax
    rdx = t181;

    // 0x1427a9c96: movzx ecx, r9b
    rcx = t182;

    // 0x1427a9c9a: mov r10, qword ptr [rbp - 0x38]
    r10 = v2823;

    // 0x1427a9ca6: sub eax, ecx
    rax = t183;

    // 0x1427a9ca8: add eax, 0xed36a0e
    rax = t184;

    // 0x1427a9cad: imul eax, ebx
    rax = t184;

    // 0x1427a9cb0: xor edx, 0x40de35f2
    rdx = t185;

    // 0x1427a9cb6: sub edx, ecx
    rdx = t186;

    // 0x1427a9cb8: add edx, 0x7591d7ff
    rdx = t187;

    // 0x1427a9cbe: imul edx, ebx
    rdx = t187;

    // 0x1427a9cc1: add eax, ecx
    rax = t188;

    // 0x1427a9cc3: add edx, ecx
    rdx = t189;

    // 0x1427a9ccf: imul r8, rdx
    r8 = t190;

    // 0x1427a9cd3: mov rdi, qword ptr [rbp - 0x228]
    rdi = v3107;

    // 0x1427a9cda: sub rax, rdi
    rax = t191;

    // 0x1427a9cdd: mov rcx, rax
    rcx = v11545;

    // 0x1427a9ce4: lea rdx, [rcx + rdi]
    rdx = v11543;

    // 0x1427a9ce8: sub r8, rdx
    r8 = t192;

    // 0x1427a9cf0: add rcx, r8
    rcx = v11569;

    // 0x1427a9cf3: sub rax, rcx
    rax = v11545;

    // 0x1427a9cf9: mov rsi, rcx
    rsi = v11589;

    // 0x1427a9cfc: sub rsi, rdi
    rsi = t193;

    // 0x1427a9cff: mov r9, qword ptr [rbp - 0x100]
    r9 = v3135;

    // 0x1427a9d06: mov edi, r9d
    rdi = t194;

    // 0x1427a9d09: add rsi, rdi
    rsi = t195;

    // 0x1427a9d0c: add r8, rdx
    r8 = v11559;

    // 0x1427a9d14: sub rsi, rax
    rsi = v11612;

    // 0x1427a9d17: sub rcx, rax
    rcx = v11589;

    // 0x1427a9d1a: add r8, rax
    r8 = v11620;

    // 0x1427a9d21: sub rcx, rsi
    rcx = v11640;

    // 0x1427a9d24: add r8, rsi
    r8 = v11648;

    // 0x1427a9d2b: add r8, rcx
    r8 = v11668;

    // 0x1427a9d2e: mov rcx, qword ptr [rbp - 0x230]
    rcx = v3122;

    // 0x1427a9d46: mov rsi, qword ptr [rbp - 0x238]
    rsi = v3109;

    // 0x1427a9d69: mov rax, qword ptr [rbp - 0xe8]
    rax = v2867;

    // 0x1427a9d78: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v7741;

    // 0x1427a9d83: mov r10, rdi
    r10 = v11764;

    // 0x1427a9d86: mov rax, qword ptr [rbp - 0x1d8]
    rax = v7417;

    // 0x1427a9d9e: mov bl, byte ptr [rbp - 5]
    rbx = t33;

    // 0x1427a9da7: mov ecx, dword ptr [rbp - 0x118]
    rcx = t196;

    // 0x1427a9dad: and cl, byte ptr [rbp - 6]
    rcx = t197;

    // 0x1427a9db2: mov cl, byte ptr [rbp - 2]
    rcx = t198;

    // 0x1427a9dc6: or rcx, r10
    rcx = v11849;

    // 0x1427a9dc9: mov rax, rcx
    rax = v11851;

    // 0x1427a9dcc: mul rdx
    rax = v11712;

    // 0x1427a9dcf: imul rsi, rcx
    rsi = v11720;

    // 0x1427a9dd3: or rdx, rsi
    rdx = v11865;

    // 0x1427a9de8: mov rax, r9
    rax = v11607;

    // 0x1427a9deb: mov r12, qword ptr [rbp - 0x120]
    r12 = v7760;

    // 0x1427a9df2: sub rax, r12
    rax = v11903;

    // 0x1427a9dfc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a9e34: mov rdi, r12
    rdi = v11905;

    // 0x1427a9e47: mov rax, r12
    rax = v11905;

    // 0x1427a9e7f: mov r11, r12
    r11 = v11905;

    // 0x1427a9eb0: mov r9, qword ptr [rbp - 0x160]
    r9 = v2673;

    // 0x1427a9eb7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8138;

    // 0x1427a9ec1: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v8511;

    // 0x1427a9ecc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9189;

    // 0x1427a9ed4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9344;

    // 0x1427a9edf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9448;

    // 0x1427a9eea: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9707;

    // 0x1427a9ef5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10729;

    // 0x1427a9f07: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11147;

    // 0x1427a9f15: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11184;

    // 0x1427a9f27: mov rdi, qword ptr [rbp - 0x98]
    rdi = v11294;

    // 0x1427a9f3c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11876;

    // 0x1427a9f70: mov rax, qword ptr [rbp - 0x50]
    rax = v9471;

    // 0x1427a9f74: sub rax, rcx
    rax = v12443;

    // 0x1427a9f77: add rax, rsi
    rax = v12435;

    // 0x1427a9f7a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6704;

    // 0x1427a9f82: mov rdx, rax
    rdx = v12463;

    // 0x1427a9fa2: lea r8, [rsi + rax]
    r8 = v12486;

    // 0x1427a9fae: add rcx, rdx
    rcx = v12467;

    // 0x1427a9fb1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11907;

    // 0x1427a9fb8: sub rdi, rcx
    rdi = v12513;

    // 0x1427a9fbb: mov rbx, rdi
    rbx = v12515;

    // 0x1427a9fbe: mov r13, qword ptr [rbp - 0x28]
    r13 = v6875;

    // 0x1427a9fc6: add rcx, rbx
    rcx = v12527;

    // 0x1427a9fcc: mov r10, rcx
    r10 = v12539;

    // 0x1427a9fcf: mov r11, qword ptr [rbp - 0x30]
    r11 = v7050;

    // 0x1427a9fd7: sub rsi, r8
    rsi = v12482;

    // 0x1427a9fe4: add r8, rsi
    r8 = v12563;

    // 0x1427a9feb: sub rsi, r8
    rsi = v12555;

    // 0x1427a9ff8: add r9, rsi
    r9 = v12585;

    // 0x1427a9fff: sub rdi, rbx
    rdi = v12515;

    // 0x1427aa002: sub rdi, r10
    rdi = v12599;

    // 0x1427aa005: mov r11, rdi
    r11 = v12607;

    // 0x1427aa008: mov r15, rdi
    r15 = v12607;

    // 0x1427aa00b: mov r12, qword ptr [rbp - 0x10]
    r12 = v7310;

    // 0x1427aa013: sub rsi, r9
    rsi = v12577;

    // 0x1427aa020: add rdi, rsi
    rdi = v12633;

    // 0x1427aa027: sub rsi, rdi
    rsi = v12625;

    // 0x1427aa02a: add rax, rsi
    rax = v12486;

    // 0x1427aa02d: mov r14, qword ptr [rbp - 0x20]
    r14 = v7481;

    // 0x1427aa035: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7700;

    // 0x1427aa039: or r14, rdx
    r14 = v12669;

    // 0x1427aa03c: sub rcx, r10
    rcx = v12539;

    // 0x1427aa03f: sub rcx, r11
    rcx = v12678;

    // 0x1427aa046: mov r14, qword ptr [rbp - 0x50]
    r14 = v12463;

    // 0x1427aa04a: add r14, qword ptr [rbp - 0x38]
    r14 = v12120;

    // 0x1427aa04e: add r14, rbx
    r14 = v12527;

    // 0x1427aa051: add r14, r10
    r14 = v12551;

    // 0x1427aa054: mov r10, r15
    r10 = v12617;

    // 0x1427aa057: sub r10, r11
    r10 = v12724;

    // 0x1427aa05a: add r14, r11
    r14 = v12621;

    // 0x1427aa05d: sub r10, rcx
    r10 = v12726;

    // 0x1427aa060: add r14, rcx
    r14 = v12694;

    // 0x1427aa063: mov rcx, r14
    rcx = v12750;

    // 0x1427aa066: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8116;

    // 0x1427aa071: add rcx, r10
    rcx = v12762;

    // 0x1427aa074: mov r15, qword ptr [rbp - 0x160]
    r15 = v2673;

    // 0x1427aa082: mov r10, qword ptr [rbp - 0x208]
    r10 = v6355;

    // 0x1427aa089: mov r11, qword ptr [rbp - 0x200]
    r11 = v6904;

    // 0x1427aa0a4: add rcx, r10
    rcx = v12787;

    // 0x1427aa0a7: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v7013;

    // 0x1427aa0ae: sub r11, rcx
    r11 = t199;

    // 0x1427aa0bb: add r10, r11
    r10 = t200;

    // 0x1427aa0c2: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v7994;

    // 0x1427aa0cc: sub r11, r10
    r11 = v12847;

    // 0x1427aa0cf: mov rbx, r11
    rbx = v12855;

    // 0x1427aa0e6: add rcx, r10
    rcx = v12875;

    // 0x1427aa0fa: add r10, r11
    r10 = v12893;

    // 0x1427aa104: mov r12, r15
    r12 = v12774;

    // 0x1427aa116: sub rsi, rax
    rsi = v12647;

    // 0x1427aa123: add r10, rsi
    r10 = v12940;

    // 0x1427aa12a: sub rsi, r10
    rsi = v12932;

    // 0x1427aa137: add r11, rsi
    r11 = v12962;

    // 0x1427aa13e: add rcx, qword ptr [rbp - 0xf8]
    rcx = v3042;

    // 0x1427aa145: add rcx, qword ptr [rbp - 0x40]
    rcx = v12976;

    // 0x1427aa149: add rcx, r8
    rcx = v12984;

    // 0x1427aa14c: add rcx, r9
    rcx = v12992;

    // 0x1427aa14f: add rcx, rdi
    rcx = v13000;

    // 0x1427aa152: add rcx, rax
    rcx = v13008;

    // 0x1427aa155: add rcx, r10
    rcx = v13016;

    // 0x1427aa158: add rcx, r11
    rcx = v13024;

    // 0x1427aa176: pop rbp
    rbp = v2057;

    // 0x14049c78f: mov rsp, r12
    rsp = v12924;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12220;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12233;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12246;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12259;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12272;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12285;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11031;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12309;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12322;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11270;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12346;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11680;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12766;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13090;

    // 0x14014ff7b: mov rax, rcx
    rax = v13084;

    // 0x14014ff88: mov r10, rsi
    r10 = v13218;

    // 0x14014ff8b: imul r10, r8
    r10 = t201;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13226;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t202;

    // 0x14014ff96: mov rcx, r10
    rcx = v13226;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t203;

    // 0x14014ff9d: shr rbx, cl
    rbx = t204;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13140;

    // 0x14014ffa3: xor rbx, r10
    rbx = t205;

    // 0x14014ffa6: imul rbx, r8
    rbx = t206;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t207;

    // 0x14014ffb1: or rax, r9
    rax = v13114;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t208;

    // 0x14014ffc9: neg rcx
    rcx = t209;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t210;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t211;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t212;

    // 0x14014fff8: imul rdx, rbx
    rdx = t213;

    // 0x140150003: sub r9, rdx
    r9 = t214;

    // 0x140150006: mov rdx, rax
    rdx = v13282;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x140394067: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14194be32: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14194be43: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427a8184: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427a8193: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb5;
    *(uint8_t*)0x7fff001fecce = 0x3a;
    *(uint8_t*)0x7fff001feccd = 0x40;
    *(uint8_t*)0x7fff001feccc = 0x53;
    *(uint8_t*)0x7fff001feccb = 0x52;
    *(uint8_t*)0x7fff001fecca = 0xeb;
    *(uint8_t*)0x7fff001fecc9 = 0x2a;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1427a81a2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t299;
    *(uint8_t*)0x7fff001fecee = t300;
    *(uint8_t*)0x7fff001feced = t301;
    *(uint8_t*)0x7fff001fecec = t302;
    *(uint8_t*)0x7fff001feceb = t303;
    *(uint8_t*)0x7fff001fecea = t304;
    *(uint8_t*)0x7fff001fece9 = t305;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x1427a81b1: mov edx, eax
    *(bytes<0>*)<sym> = t306;

    // 0x1427a81bb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2823;

    // 0x1427a81c9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8950403965d2c28b;

    // 0x1427a81e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8950403965d2c28c;

    // 0x1427a81f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa89cf96272bbe830;

    // 0x1427a81fe: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2888;

    // 0x1427a820f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa89cf96272bbe82f;

    // 0x1427a8215: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1427a8222: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t307;
    *(uint8_t*)0x7fff001fed9e = t308;
    *(uint8_t*)0x7fff001fed9d = t309;
    *(uint8_t*)0x7fff001fed9c = t310;
    *(uint8_t*)0x7fff001fed9b = t311;
    *(uint8_t*)0x7fff001fed9a = t312;
    *(uint8_t*)0x7fff001fed99 = t313;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1427a822f: mov edx, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x1427a823c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x1427a8245: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t315;
    *(uint8_t*)0x7fff001fece6 = t316;
    *(uint8_t*)0x7fff001fece5 = t317;
    *(uint8_t*)0x7fff001fece4 = t318;
    *(uint8_t*)0x7fff001fece3 = t319;
    *(uint8_t*)0x7fff001fece2 = t320;
    *(uint8_t*)0x7fff001fece1 = t321;
    *(uint64_t*)0x7fff001fece0 = v2975;

    // 0x1427a8251: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t322;
    *(uint8_t*)0x7fff001fecde = t323;
    *(uint8_t*)0x7fff001fecdd = t324;
    *(uint8_t*)0x7fff001fecdc = t325;
    *(uint8_t*)0x7fff001fecdb = t326;
    *(uint8_t*)0x7fff001fecda = t327;
    *(uint8_t*)0x7fff001fecd9 = t328;
    *(uint64_t*)0x7fff001fecd8 = v2988;

    // 0x1427a825d: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3001;

    // 0x1427a8266: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t329;
    *(uint8_t*)0x7fff001fed76 = t330;
    *(uint8_t*)0x7fff001fed75 = t331;
    *(uint8_t*)0x7fff001fed74 = t332;
    *(uint8_t*)0x7fff001fed73 = t333;
    *(uint8_t*)0x7fff001fed72 = t334;
    *(uint8_t*)0x7fff001fed71 = t335;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x1427a8275: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x1427a8289: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3042;

    // 0x1427a8298: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t343;
    *(uint8_t*)0x7fff001fedf6 = t344;
    *(uint8_t*)0x7fff001fedf5 = t345;
    *(uint8_t*)0x7fff001fedf4 = t346;
    *(uint8_t*)0x7fff001fedf3 = t347;
    *(uint8_t*)0x7fff001fedf2 = t348;
    *(uint8_t*)0x7fff001fedf1 = t349;
    *(uint64_t*)0x7fff001fedf0 = v3055;

    // 0x1427a82a4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3068;

    // 0x1427a82b0: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t350;
    *(uint8_t*)0x7fff001feda6 = t351;
    *(uint8_t*)0x7fff001feda5 = t352;
    *(uint8_t*)0x7fff001feda4 = t353;
    *(uint8_t*)0x7fff001feda3 = t354;
    *(uint8_t*)0x7fff001feda2 = t355;
    *(uint8_t*)0x7fff001feda1 = t356;
    *(uint64_t*)0x7fff001feda0 = v3081;

    // 0x1427a82bf: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t357;
    *(uint8_t*)0x7fff001fedce = t358;
    *(uint8_t*)0x7fff001fedcd = t359;
    *(uint8_t*)0x7fff001fedcc = t360;
    *(uint8_t*)0x7fff001fedcb = t361;
    *(uint8_t*)0x7fff001fedca = t362;
    *(uint8_t*)0x7fff001fedc9 = t363;
    *(uint64_t*)0x7fff001fedc8 = v3094;

    // 0x1427a82d3: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3109;

    // 0x1427a82e2: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3122;

    // 0x1427a82f1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v3135;

    // 0x1427a82fc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3148;

    // 0x1427a8303: mov eax, esi
    *(bytes<0>*)<sym> = t371;

    // 0x1427a8305: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t372;
    *(uint8_t*)0x7fff001fec0e = t373;
    *(uint8_t*)0x7fff001fec0d = t374;
    *(uint8_t*)0x7fff001fec0c = t375;
    *(uint8_t*)0x7fff001fec0b = t376;
    *(uint8_t*)0x7fff001fec0a = t377;
    *(uint8_t*)0x7fff001fec09 = t378;
    *(uint64_t*)0x7fff001fec08 = v3107;

    // 0x1427a831a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3195;

    // 0x1427a8356: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001fecb7 = t357;
    *(uint8_t*)0x7fff001fecb6 = t358;
    *(uint8_t*)0x7fff001fecb5 = t359;
    *(uint8_t*)0x7fff001fecb4 = t360;
    *(uint8_t*)0x7fff001fecb3 = t361;
    *(uint8_t*)0x7fff001fecb2 = t362;
    *(uint8_t*)0x7fff001fecb1 = t363;
    *(uint64_t*)0x7fff001fecb0 = v3094;

    // 0x1427a837e: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fecb7 = t329;
    *(uint8_t*)0x7fff001fecb6 = t330;
    *(uint8_t*)0x7fff001fecb5 = t331;
    *(uint8_t*)0x7fff001fecb4 = t332;
    *(uint8_t*)0x7fff001fecb3 = t333;
    *(uint8_t*)0x7fff001fecb2 = t334;
    *(uint8_t*)0x7fff001fecb1 = t335;
    *(uint64_t*)0x7fff001fecb0 = v3014;

    // 0x1427a83a3: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t350;
    *(uint8_t*)0x7fff001fecb6 = t351;
    *(uint8_t*)0x7fff001fecb5 = t352;
    *(uint8_t*)0x7fff001fecb4 = t353;
    *(uint8_t*)0x7fff001fecb3 = t354;
    *(uint8_t*)0x7fff001fecb2 = t355;
    *(uint8_t*)0x7fff001fecb1 = t356;
    *(uint64_t*)0x7fff001fecb0 = v3081;

    // 0x1427a83c8: mov qword ptr [rcx + rdx], r13
    *(uint64_t*)0x7fff001fecb0 = v3001;

    // 0x1427a83f1: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t379;
    *(uint8_t*)0x7fff001fecb6 = t380;
    *(uint8_t*)0x7fff001fecb5 = t381;
    *(uint8_t*)0x7fff001fecb4 = t382;
    *(uint8_t*)0x7fff001fecb3 = t383;
    *(uint8_t*)0x7fff001fecb2 = t384;
    *(uint8_t*)0x7fff001fecb1 = t385;
    *(uint64_t*)0x7fff001fecb0 = v3427;

    // 0x1427a8416: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fecb7 = t372;
    *(uint8_t*)0x7fff001fecb6 = t373;
    *(uint8_t*)0x7fff001fecb5 = t374;
    *(uint8_t*)0x7fff001fecb4 = t375;
    *(uint8_t*)0x7fff001fecb3 = t376;
    *(uint8_t*)0x7fff001fecb2 = t377;
    *(uint8_t*)0x7fff001fecb1 = t378;
    *(uint64_t*)0x7fff001fecb0 = v3107;

    // 0x1427a8442: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t386;
    *(uint8_t*)0x7fff001fecb6 = t387;
    *(uint8_t*)0x7fff001fecb5 = t388;
    *(uint8_t*)0x7fff001fecb4 = t389;
    *(uint8_t*)0x7fff001fecb3 = t390;
    *(uint8_t*)0x7fff001fecb2 = t391;
    *(uint8_t*)0x7fff001fecb1 = t392;
    *(uint64_t*)0x7fff001fecb0 = v3513;

    // 0x1427a8456: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3241;

    // 0x1427a8475: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t393;
    *(uint8_t*)0x7fff001fecb6 = t394;
    *(uint8_t*)0x7fff001fecb5 = t395;
    *(uint8_t*)0x7fff001fecb4 = t396;
    *(uint8_t*)0x7fff001fecb3 = t397;
    *(uint8_t*)0x7fff001fecb2 = t398;
    *(uint8_t*)0x7fff001fecb1 = t399;
    *(uint64_t*)0x7fff001fecb0 = v3570;

    // 0x1427a84b5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2867;

    // 0x1427a84bc: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fecb0 = v3594;

    // 0x1427a84e7: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3210;

    // 0x1427a84f4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x7b;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0xc8;
    *(uint8_t*)0x7fff001fecf4 = 0x21;
    *(uint8_t*)0x7fff001fecf3 = 0x1c;
    *(uint8_t*)0x7fff001fecf2 = 0xb9;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v3705;

    // 0x1427a8508: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3726;

    // 0x1427a8516: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3746;

    // 0x1427a8527: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1427a8621: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v4045;

    // 0x1427a8647: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a864e: mov dword ptr [rbp - 0x110], r14d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x1;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x1427a865f: mov dword ptr [rbp - 0x114], r10d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x1427a8750: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a875b: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x1;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1427a8769: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x1427a877c: movzx eax, al
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x1427a87ea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t409;
    *(uint8_t*)0x7fff001fed7e = t410;
    *(uint8_t*)0x7fff001fed7d = t411;
    *(uint8_t*)0x7fff001fed7c = t412;
    *(uint8_t*)0x7fff001fed7b = t413;
    *(uint8_t*)0x7fff001fed7a = t414;
    *(uint8_t*)0x7fff001fed79 = t415;
    *(uint64_t*)0x7fff001fed78 = v4581;

    // 0x1427a87f5: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t416;
    *(uint8_t*)0x7fff001fee2b = t416;

    // 0x1427a8806: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v4472;

    // 0x1427a8836: mov qword ptr [rdi + r10], rcx
    *(uint64_t*)0x7fff001fecb0 = v4658;

    // 0x1427a8844: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t424;
    *(uint8_t*)0x7fff001fee06 = t425;
    *(uint8_t*)0x7fff001fee05 = t426;
    *(uint8_t*)0x7fff001fee04 = t427;
    *(uint8_t*)0x7fff001fee03 = t428;
    *(uint8_t*)0x7fff001fee02 = t429;
    *(uint8_t*)0x7fff001fee01 = t430;
    *(uint64_t*)0x7fff001fee00 = v4568;

    // 0x1427a8855: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v4704;

    // 0x1427a8860: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t438;
    *(uint8_t*)0x7fff001fee2a = t438;

    // 0x1427a8890: mov ecx, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x1427a88a8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t440;
    *(uint8_t*)0x7fff001fed8e = t441;
    *(uint8_t*)0x7fff001fed8d = t442;
    *(uint8_t*)0x7fff001fed8c = t443;
    *(uint8_t*)0x7fff001fed8b = t444;
    *(uint8_t*)0x7fff001fed8a = t445;
    *(uint8_t*)0x7fff001fed89 = t446;
    *(uint64_t*)0x7fff001fed88 = v4805;

    // 0x1427a88b2: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t447;
    *(uint32_t*)0x7fff001fed18 = t448;

    // 0x1427a88c6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4834;

    // 0x1427a88cd: movzx r13d, cl
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1427a88d1: and r13d, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1427a88e5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t452;
    *(uint8_t*)0x7fff001fedee = t453;
    *(uint8_t*)0x7fff001feded = t454;
    *(uint8_t*)0x7fff001fedec = t455;
    *(uint8_t*)0x7fff001fedeb = t456;
    *(uint8_t*)0x7fff001fedea = t457;
    *(uint8_t*)0x7fff001fede9 = t458;
    *(uint64_t*)0x7fff001fede8 = v4881;

    // 0x1427a8906: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x7c;
    *(uint8_t*)0x7fff001fec66 = 0x96;
    *(uint8_t*)0x7fff001fec65 = 0xb7;
    *(uint8_t*)0x7fff001fec64 = 0xe2;
    *(uint8_t*)0x7fff001fec63 = 0x22;
    *(uint8_t*)0x7fff001fec62 = 0xfe;
    *(uint8_t*)0x7fff001fec61 = 0x4f;
    *(uint64_t*)0x7fff001fec60 = v4911;

    // 0x1427a89d2: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = 0xdf;
    *(uint8_t*)0x7fff001fec26 = 0x73;
    *(uint8_t*)0x7fff001fec25 = 0x4;
    *(uint8_t*)0x7fff001fec24 = 0x31;
    *(uint8_t*)0x7fff001fec23 = 0x47;
    *(uint8_t*)0x7fff001fec22 = 0x9f;
    *(uint8_t*)0x7fff001fec21 = 0xf7;
    *(uint64_t*)0x7fff001fec20 = v5121;

    // 0x1427a89e8: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x92;
    *(uint8_t*)0x7fff001fec1e = 0x3a;
    *(uint8_t*)0x7fff001fec1d = 0xc0;
    *(uint8_t*)0x7fff001fec1c = 0x5;
    *(uint8_t*)0x7fff001fec1b = 0x87;
    *(uint8_t*)0x7fff001fec1a = 0x20;
    *(uint8_t*)0x7fff001fec19 = 0xdc;
    *(uint64_t*)0x7fff001fec18 = v5148;

    // 0x1427a89f3: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v5167;

    // 0x1427a89fa: mov qword ptr [rdi + r9], rdx
    *(uint64_t*)0x7fff001fecb0 = v4984;

    // 0x1427a8a16: movdqu xmmword ptr [rdx + rbx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x92;
    *(uint8_t*)0x7fff001fecb6 = 0x3a;
    *(uint8_t*)0x7fff001fecb5 = 0xc0;
    *(uint8_t*)0x7fff001fecb4 = 0x5;
    *(uint128_t*)0x7fff001fecb0 = 0x923ac0058720dcdc;

    // 0x1427a8a7c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc397d44b291c47c3;

    // 0x1427a8a7f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1427a8a90: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc397d44b291c47c4;

    // 0x1427a8aa1: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x82;
    *(uint8_t*)0x7fff001fecb2 = 0xa0;
    *(uint8_t*)0x7fff001fecb1 = 0x64;
    *(uint32_t*)0x7fff001fecb0 = 0x82a0646c;

    // 0x1427a8b56: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5549;

    // 0x1427a8bc8: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v4858;

    // 0x1427a8caa: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x75;
    *(uint8_t*)0x7fff001fec6e = 0xfc;
    *(uint8_t*)0x7fff001fec6d = 0x1e;
    *(uint8_t*)0x7fff001fec6c = 0x4d;
    *(uint8_t*)0x7fff001fec6b = 0x33;
    *(uint8_t*)0x7fff001fec6a = 0x76;
    *(uint8_t*)0x7fff001fec69 = 0xb0;
    *(uint64_t*)0x7fff001fec68 = v5935;

    // 0x1427a8d3d: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x14;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v6098;

    // 0x1427a8e1a: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0x31;
    *(uint8_t*)0x7fff001fec2e = 0x1c;
    *(uint8_t*)0x7fff001fec2d = 0xf3;
    *(uint8_t*)0x7fff001fec2c = 0x76;
    *(uint8_t*)0x7fff001fec2b = 0xe8;
    *(uint8_t*)0x7fff001fec2a = 0xe5;
    *(uint8_t*)0x7fff001fec29 = 0x6c;
    *(uint64_t*)0x7fff001fec28 = v6355;

    // 0x1427a8e72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4c36890338be290c;

    // 0x1427a8ea6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6518;

    // 0x1427a8f33: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x4a;

    // 0x1427a8f3f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6704;

    // 0x1427a8f99: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf2621089b67f7a95;

    // 0x1427a8fd2: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6875;

    // 0x1427a8fe0: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x83;
    *(uint8_t*)0x7fff001fec36 = 0xfc;
    *(uint8_t*)0x7fff001fec35 = 0x4;
    *(uint8_t*)0x7fff001fec34 = 0xd5;
    *(uint8_t*)0x7fff001fec33 = 0x33;
    *(uint8_t*)0x7fff001fec32 = 0xf9;
    *(uint8_t*)0x7fff001fec31 = 0xa8;
    *(uint64_t*)0x7fff001fec30 = v6904;

    // 0x1427a9038: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = t466;
    *(uint8_t*)0x7fff001fec3e = t467;
    *(uint8_t*)0x7fff001fec3d = t468;
    *(uint8_t*)0x7fff001fec3c = t469;
    *(uint8_t*)0x7fff001fec3b = t470;
    *(uint8_t*)0x7fff001fec3a = t471;
    *(uint8_t*)0x7fff001fec39 = t472;
    *(uint64_t*)0x7fff001fec38 = v7013;

    // 0x1427a9055: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7050;

    // 0x1427a910b: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0xda;
    *(uint8_t*)0x7fff001fec4e = 0x46;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0xd;
    *(uint8_t*)0x7fff001fec4b = 0x3b;
    *(uint8_t*)0x7fff001fec4a = 0x5c;
    *(uint8_t*)0x7fff001fec49 = 0x43;
    *(uint64_t*)0x7fff001fec48 = v7244;

    // 0x1427a9129: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x3a;
    *(uint8_t*)0x7fff001fec56 = 0xc;
    *(uint8_t*)0x7fff001fec55 = 0xe3;
    *(uint8_t*)0x7fff001fec54 = 0x21;
    *(uint8_t*)0x7fff001fec53 = 0x63;
    *(uint8_t*)0x7fff001fec52 = 0x62;
    *(uint8_t*)0x7fff001fec51 = 0x46;
    *(uint64_t*)0x7fff001fec50 = v7282;

    // 0x1427a913a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7310;

    // 0x1427a918c: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x16;
    *(uint8_t*)0x7fff001fec5e = 0x76;
    *(uint8_t*)0x7fff001fec5d = 0x2a;
    *(uint8_t*)0x7fff001fec5c = 0x50;
    *(uint8_t*)0x7fff001fec5b = 0x20;
    *(uint8_t*)0x7fff001fec5a = 0xa6;
    *(uint8_t*)0x7fff001fec59 = 0xeb;
    *(uint64_t*)0x7fff001fec58 = v7417;

    // 0x1427a91c4: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7481;

    // 0x1427a9270: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7700;

    // 0x1427a9288: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x657f52dbf8b6b849;

    // 0x1427a9292: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7741;

    // 0x1427a92d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf6fb0b5cc3cd498d;

    // 0x1427a92dc: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1427a92ed: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7760;

    // 0x1427a932c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2a4663f892e5f9e5;

    // 0x1427a9336: mov dword ptr [rbp - 0x104], r10d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1427a9369: mov qword ptr [rbp - 0x1f0], r14
    *(uint8_t*)0x7fff001fec47 = 0x3;
    *(uint8_t*)0x7fff001fec46 = 0x65;
    *(uint8_t*)0x7fff001fec45 = 0x18;
    *(uint8_t*)0x7fff001fec44 = 0x2a;
    *(uint8_t*)0x7fff001fec43 = 0x85;
    *(uint8_t*)0x7fff001fec42 = 0xab;
    *(uint8_t*)0x7fff001fec41 = 0xe1;
    *(uint64_t*)0x7fff001fec40 = v7994;

    // 0x1427a93ba: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8116;

    // 0x1427a93c4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x7c;
    *(uint8_t*)0x7fff001fed0e = 0x6a;
    *(uint8_t*)0x7fff001fed0d = 0x20;
    *(uint8_t*)0x7fff001fed0c = 0xdd;
    *(uint8_t*)0x7fff001fed0b = 0xd2;
    *(uint8_t*)0x7fff001fed0a = 0x92;
    *(uint8_t*)0x7fff001fed09 = 0xd6;
    *(uint64_t*)0x7fff001fed08 = v8138;

    // 0x1427a93fb: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8209;

    // 0x1427a94a7: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8511;

    // 0x1427a94c7: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t473;
    *(uint8_t*)0x7fff001fec9e = t474;
    *(uint8_t*)0x7fff001fec9d = t475;
    *(uint8_t*)0x7fff001fec9c = t476;
    *(uint8_t*)0x7fff001fec9b = t477;
    *(uint8_t*)0x7fff001fec9a = t478;
    *(uint8_t*)0x7fff001fec99 = t479;
    *(uint64_t*)0x7fff001fec98 = v8548;

    // 0x1427a94d9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8577;

    // 0x1427a9500: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8638;

    // 0x1427a9511: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8661;

    // 0x1427a952b: mov r15d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1427a952e: and r15d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1427a9531: mov r8d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1427a9534: and r8d, 0x10cc45
    *(bytes<0>*)<sym> = t482;

    // 0x1427a953b: add r8d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1427a953e: lea eax, [rdx + 0x30cc45]
    *(bytes<0>*)<sym> = t484;

    // 0x1427a9544: and eax, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1427a9546: neg r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1427a9549: lea r9d, [rdx + r8]
    *(bytes<0>*)<sym> = t487;

    // 0x1427a954d: add r9d, 0x30cc45
    *(bytes<0>*)<sym> = t488;

    // 0x1427a9554: and r9d, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1427a955e: mov r10d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1427a9561: and r10d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1427a956b: and r11d, 0x36d1cb
    *(bytes<0>*)<sym> = t492;

    // 0x1427a9574: cmp r9d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1427a957a: cmp eax, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x1427a957d: adc r8d, 0x3b68e5
    *(bytes<0>*)<sym> = t495;

    // 0x1427a9587: sub eax, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x1427a958a: sub eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1427a959a: and esi, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1427a95aa: and eax, 0xd43f1
    *(bytes<0>*)<sym> = t499;

    // 0x1427a95b4: and r8d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1427a95b9: cmp esi, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1427a95bf: add r11d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1427a95c2: neg r11d
    *(bytes<0>*)<sym> = t503;

    // 0x1427a95c7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t504;

    // 0x1427a95d2: and esi, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1427a95d4: or esi, edx
    *(bytes<0>*)<sym> = t506;

    // 0x1427a95d6: add esi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1427a95d8: cmp r8d, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x1427a95db: adc r15d, 0
    *(bytes<0>*)<sym> = t509;

    // 0x1427a95df: sub r15d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1427a95e2: add r15d, 0xea1f8
    *(bytes<0>*)<sym> = t511;

    // 0x1427a95fd: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t512;
    *(uint8_t*)0x7fff001fec96 = t513;
    *(uint8_t*)0x7fff001fec95 = t514;
    *(uint8_t*)0x7fff001fec94 = t515;
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint64_t*)0x7fff001fec90 = v9051;

    // 0x1427a9655: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v9189;

    // 0x1427a9693: movzx r8d, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1427a96a5: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9278;

    // 0x1427a96cd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v9344;

    // 0x1427a971d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9424;

    // 0x1427a972e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t528;
    *(uint8_t*)0x7fff001fed6e = t529;
    *(uint8_t*)0x7fff001fed6d = t530;
    *(uint8_t*)0x7fff001fed6c = t531;
    *(uint8_t*)0x7fff001fed6b = t532;
    *(uint8_t*)0x7fff001fed6a = t533;
    *(uint8_t*)0x7fff001fed69 = t534;
    *(uint64_t*)0x7fff001fed68 = v9448;

    // 0x1427a9742: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9471;

    // 0x1427a97c5: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t535;
    *(uint8_t*)0x7fff001fedbe = t536;
    *(uint8_t*)0x7fff001fedbd = t537;
    *(uint8_t*)0x7fff001fedbc = t538;
    *(uint8_t*)0x7fff001fedbb = t539;
    *(uint8_t*)0x7fff001fedba = t540;
    *(uint8_t*)0x7fff001fedb9 = t541;
    *(uint64_t*)0x7fff001fedb8 = v9707;

    // 0x1427a9804: or ebx, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x1427a9807: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9762;

    // 0x1427a980a: adc r14d, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x1427a9810: cmp rsi, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x1427a9813: sbb r14d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1427a985d: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9864: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1427a9883: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9965;

    // 0x1427a98aa: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9916: or ebx, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x1427a9919: cmp rax, rdx
    *(bytes<0>*)<sym> = v10148;

    // 0x1427a991c: adc esi, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x1427a9922: cmp rax, r9
    *(bytes<0>*)<sym> = t548;

    // 0x1427a9925: sbb esi, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x1427a9934: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10131;

    // 0x1427a9946: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10274;

    // 0x1427a995e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t550;
    *(uint8_t*)0x7fff001fedf6 = t551;
    *(uint8_t*)0x7fff001fedf5 = t552;
    *(uint8_t*)0x7fff001fedf4 = t553;
    *(uint8_t*)0x7fff001fedf3 = t554;
    *(uint8_t*)0x7fff001fedf2 = t555;
    *(uint8_t*)0x7fff001fedf1 = t556;
    *(uint64_t*)0x7fff001fedf0 = v10303;

    // 0x1427a9967: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10322;

    // 0x1427a997d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10357;

    // 0x1427a999e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a99ab: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1427a99e8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a99ef: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a99ff: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1427a9a6c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t557;
    *(uint8_t*)0x7fff001fedf6 = t558;
    *(uint8_t*)0x7fff001fedf5 = t559;
    *(uint8_t*)0x7fff001fedf4 = t560;
    *(uint8_t*)0x7fff001fedf3 = t561;
    *(uint8_t*)0x7fff001fedf2 = t562;
    *(uint8_t*)0x7fff001fedf1 = t563;
    *(uint64_t*)0x7fff001fedf0 = v10729;

    // 0x1427a9ba0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11147;

    // 0x1427a9bc3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t564;
    *(uint8_t*)0x7fff001fedce = t565;
    *(uint8_t*)0x7fff001fedcd = t566;
    *(uint8_t*)0x7fff001fedcc = t567;
    *(uint8_t*)0x7fff001fedcb = t568;
    *(uint8_t*)0x7fff001fedca = t569;
    *(uint8_t*)0x7fff001fedc9 = t570;
    *(uint64_t*)0x7fff001fedc8 = v11184;

    // 0x1427a9be0: mov r15d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t571;

    // 0x1427a9c19: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v11294;

    // 0x1427a9c88: xor esi, edi
    *(bytes<0>*)<sym> = t579;

    // 0x1427a9c8a: imul eax, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1427a9c8d: xor r10d, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x1427a9c90: imul edx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x1427a9c94: xor edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1427a9c96: movzx ecx, r9b
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x1427a9ca6: sub eax, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1427a9ca8: add eax, 0xed36a0e
    *(bytes<0>*)<sym> = t587;

    // 0x1427a9cb0: xor edx, 0x40de35f2
    *(bytes<0>*)<sym> = t588;

    // 0x1427a9cb6: sub edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x1427a9cb8: add edx, 0x7591d7ff
    *(bytes<0>*)<sym> = t590;

    // 0x1427a9cc1: add eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1427a9cc3: add edx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1427a9d06: mov edi, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x1427a9da7: mov ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t448;

    // 0x1427a9ddd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11876;

    // 0x1427a9df5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t594;
    *(uint8_t*)0x7fff001fed36 = t595;
    *(uint8_t*)0x7fff001fed35 = t596;
    *(uint8_t*)0x7fff001fed34 = t597;
    *(uint8_t*)0x7fff001fed33 = t598;
    *(uint8_t*)0x7fff001fed32 = t599;
    *(uint8_t*)0x7fff001fed31 = t600;
    *(uint64_t*)0x7fff001fed30 = v11907;

    // 0x1427a9e56: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9e5d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x776b98a0;

    // 0x1427a9e8a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12120;

    // 0x1427a9e97: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9ea2: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9ead: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x6c80e9dd;

    // 0x1427a9ebe: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0x20;
    *(uint8_t*)0x7fff001fee44 = 0xdd;
    *(uint8_t*)0x7fff001fee43 = 0xd2;
    *(uint8_t*)0x7fff001fee42 = 0x92;
    *(uint8_t*)0x7fff001fee41 = 0xd6;
    *(uint64_t*)0x7fff001fee40 = v12207;

    // 0x1427a9ec8: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12220;

    // 0x1427a9ed0: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v12233;

    // 0x1427a9edb: mov qword ptr [r9 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12246;

    // 0x1427a9ee6: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t608;
    *(uint8_t*)0x7fff001fee96 = t609;
    *(uint8_t*)0x7fff001fee95 = t610;
    *(uint8_t*)0x7fff001fee94 = t611;
    *(uint8_t*)0x7fff001fee93 = t612;
    *(uint8_t*)0x7fff001fee92 = t613;
    *(uint8_t*)0x7fff001fee91 = t614;
    *(uint64_t*)0x7fff001fee90 = v12259;

    // 0x1427a9eee: mov qword ptr [r9 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t615;
    *(uint8_t*)0x7fff001feece = t616;
    *(uint8_t*)0x7fff001feecd = t617;
    *(uint8_t*)0x7fff001feecc = t618;
    *(uint8_t*)0x7fff001feecb = t619;
    *(uint8_t*)0x7fff001feeca = t620;
    *(uint8_t*)0x7fff001feec9 = t621;
    *(uint64_t*)0x7fff001feec8 = v12272;

    // 0x1427a9ef9: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v12285;

    // 0x1427a9f00: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11031;

    // 0x1427a9f0e: mov qword ptr [r9 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12309;

    // 0x1427a9f19: mov qword ptr [r9 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t629;
    *(uint8_t*)0x7fff001fef46 = t630;
    *(uint8_t*)0x7fff001fef45 = t631;
    *(uint8_t*)0x7fff001fef44 = t632;
    *(uint8_t*)0x7fff001fef43 = t633;
    *(uint8_t*)0x7fff001fef42 = t634;
    *(uint8_t*)0x7fff001fef41 = t635;
    *(uint64_t*)0x7fff001fef40 = v12322;

    // 0x1427a9f20: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t636;
    *(uint8_t*)0x7fff001fef66 = t637;
    *(uint8_t*)0x7fff001fef65 = t638;
    *(uint8_t*)0x7fff001fef64 = t639;
    *(uint8_t*)0x7fff001fef63 = t640;
    *(uint8_t*)0x7fff001fef62 = t641;
    *(uint8_t*)0x7fff001fef61 = t642;
    *(uint64_t*)0x7fff001fef60 = v11270;

    // 0x1427a9f2e: mov qword ptr [r9 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t643;
    *(uint8_t*)0x7fff001fef96 = t644;
    *(uint8_t*)0x7fff001fef95 = t645;
    *(uint8_t*)0x7fff001fef94 = t646;
    *(uint8_t*)0x7fff001fef93 = t647;
    *(uint8_t*)0x7fff001fef92 = t648;
    *(uint8_t*)0x7fff001fef91 = t649;
    *(uint64_t*)0x7fff001fef90 = v12346;

    // 0x1427a9f35: mov qword ptr [r9 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t650;
    *(uint8_t*)0x7fff001fef9e = t651;
    *(uint8_t*)0x7fff001fef9d = t652;
    *(uint8_t*)0x7fff001fef9c = t653;
    *(uint8_t*)0x7fff001fef9b = t654;
    *(uint8_t*)0x7fff001fef9a = t655;
    *(uint8_t*)0x7fff001fef99 = t656;
    *(uint64_t*)0x7fff001fef98 = v11680;

    // 0x1427a9f40: mov qword ptr [r9 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12370;

    // 0x1427a9f47: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11895;

    // 0x1427a9f85: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12463;

    // 0x1427a9faa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12490;

    // 0x1427aa07b: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12766;

    // 0x1427aa0fd: mov qword ptr [r15 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v12905;

    // 0x14049c792: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x14049c797;

    // 0x14049c79f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x14049c7a3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t657;
    *(uint8_t*)0x7fff001feff6 = t658;
    *(uint8_t*)0x7fff001feff5 = t659;
    *(uint8_t*)0x7fff001feff4 = t660;
    *(uint8_t*)0x7fff001feff3 = t661;
    *(uint8_t*)0x7fff001feff2 = t662;
    *(uint8_t*)0x7fff001feff1 = t663;
    *(uint64_t*)0x7fff001feff0 = v13096;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t664;
    *(uint8_t*)0x7fff001fefee = t665;
    *(uint8_t*)0x7fff001fefed = t666;
    *(uint8_t*)0x7fff001fefec = t667;
    *(uint8_t*)0x7fff001fefeb = t668;
    *(uint8_t*)0x7fff001fefea = t669;
    *(uint8_t*)0x7fff001fefe9 = t670;
    *(uint64_t*)0x7fff001fefe8 = v13104;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t671;
    *(uint8_t*)0x7fff001fefe6 = t672;
    *(uint8_t*)0x7fff001fefe5 = t673;
    *(uint8_t*)0x7fff001fefe4 = t674;
    *(uint8_t*)0x7fff001fefe3 = t675;
    *(uint8_t*)0x7fff001fefe2 = t676;
    *(uint8_t*)0x7fff001fefe1 = t677;
    *(uint64_t*)0x7fff001fefe0 = v13136;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v13134;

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
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;
```
