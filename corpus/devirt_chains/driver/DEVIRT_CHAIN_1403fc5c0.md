# Devirtualized pseudocode — chain driver_1403fc5c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fc5c0` |
| seed | `0xa6565879113aa440` |
| insns_emulated | `4000` |
| expected_insns | `1941` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140ef165d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3556 |
| raw mem_writes | 3538 |
| stmts after lifting | 7094 |
| constant-only writes before fold | 4827 |
| constant-only writes after fold  | 4827 |
| byte-stores coalesced | 351 |
| stmts killed by DCE | 3739 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x56b040000
   rcx = 0x1f038
   rdx = 0xab61ff00
   r12 = 0x526da2e0
   r13 = 0x0
   rsp = 0x7fff001fec60
   rip = 0x140ef1663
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
   t12 = concat(0xb9adde, (0xfc - extract<7:0>(v4045)))
   t13 = concat(0xb9adde, ((0xfc - extract<7:0>(v4045)) + 0xf7))
   t14 = concat(0x0, zext<16>(((0xfc - extract<7:0>(v4045)) + 0xf7)))
   t15 = concat(extract<63:8>(v4452), (((0xfc - extract<7:0>(v4045)) + 0xf7) + v4057))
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
   t83 = (v7013 - v7067)
   t84 = (v7121 + v7071)
   t85 = (v8187 - v8180)
   t86 = (v8189 - v8255)
   t87 = (v8530 - v8532)
   t88 = (v8567 - v8548)
   t89 = (v8534 - v8592)
   t90 = -(v8592)
   t91 = zext<?>(v8700)
   t92 = zext<?>(v8703)
   t93 = zext<?>(v8711)
   t94 = zext<?>(v8714)
   t95 = zext<?>(v8722)
   t96 = zext<?>(v8731)
   t97 = zext<?>(v8734)
   t98 = zext<?>(v8742)
   t99 = zext<?>(v8751)
  t100 = zext<?>(v8754)
  t101 = zext<?>(v8763)
  t102 = (v8771 >> 0x16)
  t103 = zext<?>(v8780)
  t104 = zext<?>(v8783)
  t105 = (v8791 >> 0x15)
  t106 = zext<?>(v8800)
  t107 = concat(0x0, (((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v8833)
  t109 = zext<?>(v8844)
  t110 = zext<?>(v8853)
  t111 = (v8854 << 0x16)
  t112 = (v8764 | v8864)
  t113 = zext<?>(v8880)
  t114 = (v8888 >> 0x2c)
  t115 = (v8897 >> 0x2b)
  t116 = zext<?>(v8906)
  t117 = zext<?>(v8916)
  t118 = concat(0x0, (((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v8941)
  t120 = zext<?>(v8950)
  t121 = concat(0x0, ((v8971 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v8975)
  t123 = zext<?>(v8983)
  t124 = zext<?>(v8991)
  t125 = zext<?>(v9008)
  t126 = zext<?>(v9017)
  t127 = zext<?>(v9026)
  t128 = (v9027 << 0x2c)
  t129 = (v8871 & v9042)
  t130 = (v9044 | v9035)
  t131 = (v8608 - v3094)
  t132 = (v9069 + v9051)
  t133 = (v9127 + v8548)
  t134 = (v9208 | v4581)
  t135 = (v9210 | v4805)
  t136 = concat(extract<63:8>(v9239), ((v9244 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v9239), (((v9244 == 0) ? 0x1 : 0x0) | 0x1))
  t138 = zext<?>(v9264)
  t139 = (v9374 - v9365)
  t140 = (v9384 + v9376)
  t141 = concat(extract<63:8>(v9376), 0x50)
  t142 = (v9396 + v9444)
  t143 = (v9728 | v9372)
  t144 = (v9726 + v9372)
  t145 = (v9739 - v9730)
  t146 = (v9760 & v9749)
  t147 = (v9769 >> 0x28)
  t148 = zext<?>(v9787)
  t149 = zext<?>(v9803)
  t150 = (v9749 & v9741)
  t151 = zext<?>(v9827)
  t152 = (v9828 << 0x28)
  t153 = (v9836 | v9812)
  t154 = (v9850 - v9843)
  t155 = -(v9866)
  t156 = (v10119 - v10111)
  t157 = (v9737 & v10135)
  t158 = (v9372 >> 0x29)
  t159 = zext<?>(v10173)
  t160 = zext<?>(v10189)
  t161 = (v9741 & v10135)
  t162 = zext<?>(v10213)
  t163 = (v10214 << 0x29)
  t164 = (v10198 - v9866)
  t165 = (v10229 + v10222)
  t166 = (v10237 - v10107)
  t167 = (v9866 + v10107)
  t168 = (v10613 - v10622)
  t169 = (v10653 - v9866)
  t170 = (v11066 - v11058)
  t171 = (v11041 - v11058)
  t172 = (v11166 - v11168)
  t173 = (v11180 + v11168)
  t174 = -(v11203)
  t175 = zext<?>(v11219)
  t176 = (v11220 - v11203)
  t177 = (v11278 - v11280)
  t178 = (v11290 + v11280)
  t179 = (v11335 ^ v11331)
  t180 = (v11337 * v11331)
  t181 = (v11348 >> 0x3c)
  t182 = (v11357 >> 0x20)
  t183 = (v11359 >> (zext<64>(extract<7:0>(v11350)) & 0x3f))
  t184 = (v11333 ^ v11380)
  t185 = (v11382 * v11380)
  t186 = (v11393 >> 0x3c)
  t187 = (v11402 >> 0x20)
  t188 = (v11404 >> (zext<64>(extract<7:0>(v11395)) & 0x3f))
  t189 = zext<?>(v11418)
  t190 = zext<?>(v11426)
  t191 = zext<?>(v11431)
  t192 = zext<?>(v11439)
  t193 = zext<?>(v11444)
  t194 = zext<?>(v11453)
  t195 = zext<?>(v11467)
  t196 = zext<?>(v11476)
  t197 = zext<?>(v11489)
  t198 = zext<?>(v11497)
  t199 = zext<?>(v11506)
  t200 = zext<?>(v11519)
  t201 = zext<?>(v11528)
  t202 = (v11537 * v11529)
  t203 = (v11520 - v11543)
  t204 = (v11539 - v11559)
  t205 = -(v11543)
  t206 = zext<?>(v11609)
  t207 = (v11599 + v11610)
  t208 = zext<?>(v11800)
  t209 = concat(extract<63:8>(v11801), (((v4810 == 1) ? 0x1 : 0x0) & ((v4709 == 1) ? 0x1 : 0x0)))
  t210 = concat(extract<63:8>(v11801), 0x1)
  t211 = (v12513 - v12505)
  t212 = (v12821 - v12813)
  t213 = (v12831 + v12823)
  t214 = (v22360 * v14129)
  t215 = (v22391 * v14297)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2805)
  t301 = extract<55:48>(v2805)
  t302 = extract<47:40>(v2805)
  t303 = extract<39:32>(v2805)
  t304 = extract<31:24>(v2805)
  t305 = extract<23:16>(v2805)
  t306 = extract<15:8>(v2805)
  t307 = extract<31:0>(v2805)
  t308 = extract<63:56>(v2818)
  t309 = extract<55:48>(v2818)
  t310 = extract<47:40>(v2818)
  t311 = extract<39:32>(v2818)
  t312 = extract<31:24>(v2818)
  t313 = extract<23:16>(v2818)
  t314 = extract<15:8>(v2818)
  t315 = extract<31:0>(v2911)
  t316 = extract<63:56>(v2975)
  t317 = extract<55:48>(v2975)
  t318 = extract<47:40>(v2975)
  t319 = extract<39:32>(v2975)
  t320 = extract<31:24>(v2975)
  t321 = extract<23:16>(v2975)
  t322 = extract<15:8>(v2975)
  t323 = extract<63:56>(v2988)
  t324 = extract<55:48>(v2988)
  t325 = extract<47:40>(v2988)
  t326 = extract<39:32>(v2988)
  t327 = extract<31:24>(v2988)
  t328 = extract<23:16>(v2988)
  t329 = extract<15:8>(v2988)
  t330 = extract<63:56>(v3014)
  t331 = extract<55:48>(v3014)
  t332 = extract<47:40>(v3014)
  t333 = extract<39:32>(v3014)
  t334 = extract<31:24>(v3014)
  t335 = extract<23:16>(v3014)
  t336 = extract<15:8>(v3014)
  t337 = extract<63:56>(v3027)
  t338 = extract<55:48>(v3027)
  t339 = extract<47:40>(v3027)
  t340 = extract<39:32>(v3027)
  t341 = extract<31:24>(v3027)
  t342 = extract<23:16>(v3027)
  t343 = extract<15:8>(v3027)
  t344 = extract<63:56>(v3055)
  t345 = extract<55:48>(v3055)
  t346 = extract<47:40>(v3055)
  t347 = extract<39:32>(v3055)
  t348 = extract<31:24>(v3055)
  t349 = extract<23:16>(v3055)
  t350 = extract<15:8>(v3055)
  t351 = extract<63:56>(v3081)
  t352 = extract<55:48>(v3081)
  t353 = extract<47:40>(v3081)
  t354 = extract<39:32>(v3081)
  t355 = extract<31:24>(v3081)
  t356 = extract<23:16>(v3081)
  t357 = extract<15:8>(v3081)
  t358 = extract<63:56>(v3094)
  t359 = extract<55:48>(v3094)
  t360 = extract<47:40>(v3094)
  t361 = extract<39:32>(v3094)
  t362 = extract<31:24>(v3094)
  t363 = extract<23:16>(v3094)
  t364 = extract<15:8>(v3094)
  t365 = extract<63:56>(v3135)
  t366 = extract<55:48>(v3135)
  t367 = extract<47:40>(v3135)
  t368 = extract<39:32>(v3135)
  t369 = extract<31:24>(v3135)
  t370 = extract<23:16>(v3135)
  t371 = extract<15:8>(v3135)
  t372 = extract<31:0>(v3107)
  t373 = extract<63:56>(v3107)
  t374 = extract<55:48>(v3107)
  t375 = extract<47:40>(v3107)
  t376 = extract<39:32>(v3107)
  t377 = extract<31:24>(v3107)
  t378 = extract<23:16>(v3107)
  t379 = extract<15:8>(v3107)
  t380 = extract<63:56>(v3427)
  t381 = extract<55:48>(v3427)
  t382 = extract<47:40>(v3427)
  t383 = extract<39:32>(v3427)
  t384 = extract<31:24>(v3427)
  t385 = extract<23:16>(v3427)
  t386 = extract<15:8>(v3427)
  t387 = extract<63:56>(v3513)
  t388 = extract<55:48>(v3513)
  t389 = extract<47:40>(v3513)
  t390 = extract<39:32>(v3513)
  t391 = extract<31:24>(v3513)
  t392 = extract<23:16>(v3513)
  t393 = extract<15:8>(v3513)
  t394 = extract<63:56>(v3570)
  t395 = extract<55:48>(v3570)
  t396 = extract<47:40>(v3570)
  t397 = extract<39:32>(v3570)
  t398 = extract<31:24>(v3570)
  t399 = extract<23:16>(v3570)
  t400 = extract<15:8>(v3570)
  t401 = extract<63:56>(v4045)
  t402 = extract<55:48>(v4045)
  t403 = extract<47:40>(v4045)
  t404 = extract<39:32>(v4045)
  t405 = extract<31:24>(v4045)
  t406 = extract<23:16>(v4045)
  t407 = extract<15:8>(v4045)
  t408 = (((0xfc - extract<7:0>(v4045)) + 0xf7) + v4057)
  t409 = zext<?>(v4464)
  t410 = extract<63:56>(v4581)
  t411 = extract<55:48>(v4581)
  t412 = extract<47:40>(v4581)
  t413 = extract<39:32>(v4581)
  t414 = extract<31:24>(v4581)
  t415 = extract<23:16>(v4581)
  t416 = extract<15:8>(v4581)
  t417 = ((v4586 == 1) ? 0x1 : 0x0)
  t418 = extract<63:56>(v4472)
  t419 = extract<55:48>(v4472)
  t420 = extract<47:40>(v4472)
  t421 = extract<39:32>(v4472)
  t422 = extract<31:24>(v4465)
  t423 = extract<23:16>(v4465)
  t424 = extract<15:8>(v4465)
  t425 = extract<63:56>(v4568)
  t426 = extract<55:48>(v4568)
  t427 = extract<47:40>(v4568)
  t428 = extract<39:32>(v4568)
  t429 = extract<31:24>(v4568)
  t430 = extract<23:16>(v4568)
  t431 = extract<15:8>(v4568)
  t432 = extract<63:56>(v4704)
  t433 = extract<55:48>(v4704)
  t434 = extract<47:40>(v4704)
  t435 = extract<39:32>(v4704)
  t436 = extract<31:24>(v4704)
  t437 = extract<23:16>(v4704)
  t438 = extract<15:8>(v4704)
  t439 = ((v4709 == 1) ? 0x1 : 0x0)
  t440 = extract<31:0>(v4722)
  t441 = extract<63:56>(v4805)
  t442 = extract<55:48>(v4805)
  t443 = extract<47:40>(v4805)
  t444 = extract<39:32>(v4805)
  t445 = extract<31:24>(v4805)
  t446 = extract<23:16>(v4805)
  t447 = extract<15:8>(v4805)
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
  t480 = extract<63:56>(v8577)
  t481 = extract<55:48>(v8577)
  t482 = extract<47:40>(v8577)
  t483 = extract<39:32>(v8577)
  t484 = extract<31:24>(v8577)
  t485 = extract<23:16>(v8577)
  t486 = extract<15:8>(v8577)
  t487 = extract<31:0>(v8698)
  t488 = (v8700 & 0x3fffff)
  t489 = (v8711 & 0x10cc45)
  t490 = (v8714 + v8714)
  t491 = extract<31:0>((0x30cc45 + v8698))
  t492 = (v8731 & 0x3fffff)
  t493 = -(v8722)
  t494 = extract<31:0>((v8698 + v8743))
  t495 = (v8751 + 0x30cc45)
  t496 = (v8754 & 0x3fffff)
  t497 = extract<31:0>(v8773)
  t498 = (v8780 & 0x3fffff)
  t499 = (extract<31:0>(v8793) & 0x36d1cb)
  t500 = (v8763 - v8734)
  t501 = (v8734 - v8703)
  t502 = ((extract<31:0>(v8773) + 0x3b68e5) + zext<?>(v8827))
  t503 = (v8833 - v8800)
  t504 = (v8844 - extract<31:0>(v8823))
  t505 = (v8853 & 0x3fffff)
  t506 = (extract<31:0>(v8899) & 0xd43f1)
  t507 = (v8833 & 0x3fffff)
  t508 = (v8880 - v8916)
  t509 = (v8800 + extract<31:0>(v8823))
  t510 = -(v8941)
  t511 = (v8950 & 0x3fffff)
  t512 = (extract<31:0>(v8973) & extract<31:0>(v8823))
  t513 = (v8975 | extract<31:0>(v8939))
  t514 = (v8983 + v8906)
  t515 = (v8916 - v8783)
  t516 = (extract<31:0>(v8890) + zext<?>(v9002))
  t517 = (v9008 - v8991)
  t518 = (v9017 + 0xea1f8)
  t519 = extract<63:56>(v9051)
  t520 = extract<55:48>(v9051)
  t521 = extract<47:40>(v9051)
  t522 = extract<39:32>(v9051)
  t523 = extract<31:24>(v9051)
  t524 = extract<23:16>(v9051)
  t525 = extract<15:8>(v9051)
  t526 = extract<63:56>(v9189)
  t527 = extract<55:48>(v9189)
  t528 = extract<47:40>(v9189)
  t529 = extract<39:32>(v9189)
  t530 = extract<31:24>(v9189)
  t531 = extract<23:16>(v9189)
  t532 = extract<15:8>(v9189)
  t533 = (((v9244 == 0) ? 0x1 : 0x0) | 0x1)
  t534 = zext<?>(v9263)
  t535 = extract<63:56>(v9448)
  t536 = extract<55:48>(v9448)
  t537 = extract<47:40>(v9448)
  t538 = extract<39:32>(v9448)
  t539 = extract<31:24>(v9448)
  t540 = extract<23:16>(v9448)
  t541 = extract<15:8>(v9448)
  t542 = (0xc6e90e | extract<31:0>(v9771))
  t543 = (v9762 - v9753)
  t544 = ((0xc6e90e + extract<31:0>(v9771)) + zext<?>(v9797))
  t545 = (v9762 - v9812)
  t546 = (v9803 - (v9787 + zext<?>(v9821)))
  t547 = (0x637487 | extract<31:0>(v10155))
  t548 = (v10148 - v10141)
  t549 = ((0x637487 + extract<31:0>(v10155)) + zext<?>(v10183))
  t550 = (v10148 - v10198)
  t551 = (v10189 - (v10173 + zext<?>(v10207)))
  t552 = extract<63:56>(v10303)
  t553 = extract<55:48>(v10303)
  t554 = extract<47:40>(v10303)
  t555 = extract<39:32>(v10303)
  t556 = extract<31:24>(v10303)
  t557 = extract<23:16>(v10303)
  t558 = extract<15:8>(v10303)
  t559 = extract<63:56>(v10729)
  t560 = extract<55:48>(v10729)
  t561 = extract<47:40>(v10729)
  t562 = extract<39:32>(v10729)
  t563 = extract<31:24>(v10729)
  t564 = extract<23:16>(v10729)
  t565 = extract<15:8>(v10729)
  t566 = extract<63:56>(v11147)
  t567 = extract<55:48>(v11147)
  t568 = extract<47:40>(v11147)
  t569 = extract<39:32>(v11147)
  t570 = extract<31:24>(v11147)
  t571 = extract<23:16>(v11147)
  t572 = extract<15:8>(v11147)
  t573 = extract<63:56>(v11184)
  t574 = extract<55:48>(v11184)
  t575 = extract<47:40>(v11184)
  t576 = extract<39:32>(v11184)
  t577 = extract<31:24>(v11184)
  t578 = extract<23:16>(v11184)
  t579 = extract<15:8>(v11184)
  t580 = extract<31:0>(v2975)
  t581 = extract<63:56>(v11294)
  t582 = extract<55:48>(v11294)
  t583 = extract<47:40>(v11294)
  t584 = extract<39:32>(v11294)
  t585 = extract<31:24>(v11294)
  t586 = extract<23:16>(v11294)
  t587 = extract<15:8>(v11294)
  t588 = (extract<31:0>(v11344) ^ extract<31:0>(v11366))
  t589 = (0xaeabb745 * v11418)
  t590 = (extract<31:0>(v11389) ^ extract<31:0>(v11411))
  t591 = (0xd2aa59b9 * v11431)
  t592 = (v11439 ^ v11426)
  t593 = extract<7:0>(v11062)
  t594 = zext<?>(v11452)
  t595 = (0x577c1d05 - v11453)
  t596 = (v11467 + 0xed36a0e)
  t597 = (v11444 ^ 0x40de35f2)
  t598 = (v11489 - v11453)
  t599 = (v11497 + 0x7591d7ff)
  t600 = (v11476 + v11453)
  t601 = (v11506 + v11453)
  t602 = extract<31:0>(v11607)
  t603 = extract<63:56>(v11907)
  t604 = extract<55:48>(v11907)
  t605 = extract<47:40>(v11907)
  t606 = extract<39:32>(v11907)
  t607 = extract<31:24>(v11907)
  t608 = extract<23:16>(v11907)
  t609 = extract<15:8>(v11907)
  t610 = extract<63:56>(v12233)
  t611 = extract<55:48>(v12233)
  t612 = extract<47:40>(v12233)
  t613 = extract<39:32>(v12233)
  t614 = extract<31:24>(v12233)
  t615 = extract<23:16>(v12233)
  t616 = extract<15:8>(v12233)
  t617 = extract<63:56>(v12259)
  t618 = extract<55:48>(v12259)
  t619 = extract<47:40>(v12259)
  t620 = extract<39:32>(v12259)
  t621 = extract<31:24>(v12259)
  t622 = extract<23:16>(v12259)
  t623 = extract<15:8>(v12259)
  t624 = extract<63:56>(v12285)
  t625 = extract<55:48>(v12285)
  t626 = extract<47:40>(v12285)
  t627 = extract<39:32>(v12285)
  t628 = extract<31:24>(v12285)
  t629 = extract<23:16>(v12285)
  t630 = extract<15:8>(v12285)
  t631 = extract<63:56>(v12309)
  t632 = extract<55:48>(v12309)
  t633 = extract<47:40>(v12309)
  t634 = extract<39:32>(v12309)
  t635 = extract<31:24>(v12309)
  t636 = extract<23:16>(v12309)
  t637 = extract<15:8>(v12309)
  t638 = extract<63:56>(v12322)
  t639 = extract<55:48>(v12322)
  t640 = extract<47:40>(v12322)
  t641 = extract<39:32>(v12322)
  t642 = extract<31:24>(v12322)
  t643 = extract<23:16>(v12322)
  t644 = extract<15:8>(v12322)
  t645 = extract<63:56>(v11270)
  t646 = extract<55:48>(v11270)
  t647 = extract<47:40>(v11270)
  t648 = extract<39:32>(v11270)
  t649 = extract<31:24>(v11270)
  t650 = extract<23:16>(v11270)
  t651 = extract<15:8>(v11270)
  t652 = extract<63:56>(v12346)
  t653 = extract<55:48>(v12346)
  t654 = extract<47:40>(v12346)
  t655 = extract<39:32>(v12346)
  t656 = extract<31:24>(v12346)
  t657 = extract<23:16>(v12346)
  t658 = extract<15:8>(v12346)
  t659 = extract<63:56>(v11680)
  t660 = extract<55:48>(v11680)
  t661 = extract<47:40>(v11680)
  t662 = extract<39:32>(v11680)
  t663 = extract<31:24>(v11680)
  t664 = extract<23:16>(v11680)
  t665 = extract<15:8>(v11680)
  t666 = extract<63:56>(v13136)
  t667 = extract<55:48>(v13136)
  t668 = extract<47:40>(v13136)
  t669 = extract<39:32>(v13136)
  t670 = extract<31:24>(v13136)
  t671 = extract<23:16>(v13136)
  t672 = extract<15:8>(v13136)
  t673 = extract<63:56>(v13126)
  t674 = extract<55:48>(v13126)
  t675 = extract<47:40>(v13126)
  t676 = extract<39:32>(v13126)
  t677 = extract<31:24>(v13126)
  t678 = extract<23:16>(v13126)
  t679 = extract<15:8>(v13126)
  t680 = extract<63:56>(v13134)
  t681 = extract<55:48>(v13134)
  t682 = extract<47:40>(v13134)
  t683 = extract<39:32>(v13134)
  t684 = extract<31:24>(v13134)
  t685 = extract<23:16>(v13134)
  t686 = extract<15:8>(v13134)
  t687 = extract<63:56>(v13090)
  t688 = extract<55:48>(v13090)
  t689 = extract<47:40>(v13090)
  t690 = extract<39:32>(v13090)
  t691 = extract<31:24>(v13090)
  t692 = extract<23:16>(v13090)
  t693 = extract<15:8>(v13090)
  t694 = extract<63:56>(v13096)
  t695 = extract<55:48>(v13096)
  t696 = extract<47:40>(v13096)
  t697 = extract<39:32>(v13096)
  t698 = extract<31:24>(v13096)
  t699 = extract<23:16>(v13096)
  t700 = extract<15:8>(v13096)
  t701 = extract<63:56>(v13344)
  t702 = extract<55:48>(v13344)
  t703 = extract<47:40>(v13344)
  t704 = extract<39:32>(v13344)
  t705 = extract<31:24>(v13344)
  t706 = extract<23:16>(v13344)
  t707 = extract<15:8>(v13344)
  t708 = extract<63:56>(v13114)
  t709 = extract<55:48>(v13114)
  t710 = extract<47:40>(v13114)
  t711 = extract<39:32>(v13114)
  t712 = extract<31:24>(v13114)
  t713 = extract<23:16>(v13114)
  t714 = extract<15:8>(v13114)
  t715 = extract<63:56>(v13118)
  t716 = extract<55:48>(v13118)
  t717 = extract<47:40>(v13118)
  t718 = extract<39:32>(v13118)
  t719 = extract<31:24>(v13118)
  t720 = extract<23:16>(v13118)
  t721 = extract<15:8>(v13118)
  t722 = extract<63:56>(v13120)
  t723 = extract<55:48>(v13120)
  t724 = extract<47:40>(v13120)
  t725 = extract<39:32>(v13120)
  t726 = extract<31:24>(v13120)
  t727 = extract<23:16>(v13120)
  t728 = extract<15:8>(v13120)
  t729 = extract<63:56>(v13347)
  t730 = extract<55:48>(v13347)
  t731 = extract<47:40>(v13347)
  t732 = extract<39:32>(v13347)
  t733 = extract<31:24>(v13347)
  t734 = extract<23:16>(v13347)
  t735 = extract<15:8>(v13347)
  t736 = extract<63:56>(v13701)
  t737 = extract<55:48>(v13701)
  t738 = extract<47:40>(v13701)
  t739 = extract<39:32>(v13701)
  t740 = extract<31:24>(v13701)
  t741 = extract<23:16>(v13701)
  t742 = extract<15:8>(v13701)
  t743 = extract<63:56>(v13350)
  t744 = extract<55:48>(v13350)
  t745 = extract<47:40>(v13350)
  t746 = extract<39:32>(v13350)
  t747 = extract<31:24>(v13350)
  t748 = extract<23:16>(v13350)
  t749 = extract<15:8>(v13350)
  t750 = extract<63:56>(v14129)
  t751 = extract<55:48>(v14129)
  t752 = extract<47:40>(v14129)
  t753 = extract<39:32>(v14129)
  t754 = extract<31:24>(v14129)
  t755 = extract<23:16>(v14129)
  t756 = extract<15:8>(v14129)
  t757 = extract<63:56>(v14246)
  t758 = extract<55:48>(v14246)
  t759 = extract<47:40>(v14246)
  t760 = extract<39:32>(v14246)
  t761 = extract<31:24>(v14246)
  t762 = extract<23:16>(v14246)
  t763 = extract<15:8>(v14246)
  t764 = extract<63:56>(v14297)
  t765 = extract<55:48>(v14297)
  t766 = extract<47:40>(v14297)
  t767 = extract<39:32>(v14297)
  t768 = extract<31:24>(v14297)
  t769 = extract<23:16>(v14297)
  t770 = extract<15:8>(v14297)
  t771 = extract<63:56>(v22368)
  t772 = extract<55:48>(v22368)
  t773 = extract<47:40>(v22368)
  t774 = extract<39:32>(v22368)
  t775 = extract<31:24>(v22368)
  t776 = extract<23:16>(v22368)
  t777 = extract<15:8>(v22368)
  t778 = extract<63:56>(v22399)
  t779 = extract<55:48>(v22399)
  t780 = extract<47:40>(v22399)
  t781 = extract<39:32>(v22399)
  t782 = extract<31:24>(v22399)
  t783 = extract<23:16>(v22399)
  t784 = extract<15:8>(v22399)
  t785 = extract<63:56>(v22668)
  t786 = extract<55:48>(v22668)
  t787 = extract<47:40>(v22668)
  t788 = extract<39:32>(v22668)
  t789 = extract<31:24>(v22668)
  t790 = extract<23:16>(v22668)
  t791 = extract<15:8>(v22668)
  t792 = extract<63:56>(v22878)
  t793 = extract<55:48>(v22878)
  t794 = extract<47:40>(v22878)
  t795 = extract<39:32>(v22878)
  t796 = extract<31:24>(v22878)
  t797 = extract<23:16>(v22878)
  t798 = extract<15:8>(v22878)
  t799 = extract<63:56>(v22906)
  t800 = extract<55:48>(v22906)
  t801 = extract<47:40>(v22906)
  t802 = extract<39:32>(v22906)
  t803 = extract<31:24>(v22906)
  t804 = extract<23:16>(v22906)
  t805 = extract<15:8>(v22906)
  t806 = extract<63:56>(v22932)
  t807 = extract<55:48>(v22932)
  t808 = extract<47:40>(v22932)
  t809 = extract<39:32>(v22932)
  t810 = extract<31:24>(v22932)
  t811 = extract<23:16>(v22932)
  t812 = extract<15:8>(v22932)
  t813 = extract<63:56>(v22945)
  t814 = extract<55:48>(v22945)
  t815 = extract<47:40>(v22945)
  t816 = extract<39:32>(v22945)
  t817 = extract<31:24>(v22945)
  t818 = extract<23:16>(v22945)
  t819 = extract<15:8>(v22945)
  t820 = extract<63:56>(v22958)
  t821 = extract<55:48>(v22958)
  t822 = extract<47:40>(v22958)
  t823 = extract<39:32>(v22958)
  t824 = extract<31:24>(v22958)
  t825 = extract<23:16>(v22958)
  t826 = extract<15:8>(v22958)
  t827 = extract<63:56>(v22971)
  t828 = extract<55:48>(v22971)
  t829 = extract<47:40>(v22971)
  t830 = extract<39:32>(v22971)
  t831 = extract<31:24>(v22971)
  t832 = extract<23:16>(v22971)
  t833 = extract<15:8>(v22971)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008191b: mov rax, qword ptr [r12]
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

    // 0x1427a8af2: imul rcx, r12
    rcx = v5389;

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

    // 0x1427a8bad: imul rcx, r12
    rcx = v5608;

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

    // 0x1427a8c58: imul r8, r12
    r8 = v5797;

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

    // 0x1427a8cdb: imul rcx, r12
    rcx = v5982;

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

    // 0x1427a8f50: imul rdi, rax
    rdi = v6724;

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
    rdi = v6732;

    // 0x1427a8fea: mov rcx, r10
    rcx = v6904;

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

    // 0x1427a905d: lea r10, [rsi + rdx]
    r10 = v6954;

    // 0x1427a9061: mov r12, rdx
    r12 = v7063;

    // 0x1427a9064: sub r8, r10
    r8 = t83;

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
    rdi = t84;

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

    // 0x1427a9376: sub rcx, r13
    rcx = v8014;

    // 0x1427a9379: sub rcx, rdi
    rcx = v8022;

    // 0x1427a937c: sub rcx, r8
    rcx = v8030;

    // 0x1427a937f: sub rcx, r11
    rcx = v8038;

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
    rax = t85;

    // 0x1427a93f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3068;

    // 0x1427a9402: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a940a: add rdx, rcx
    rdx = v8180;

    // 0x1427a9410: mov r12, qword ptr [rbp - 0x80]
    r12 = v6704;

    // 0x1427a9414: imul r14, r12
    r14 = v8241;

    // 0x1427a9418: add rcx, r14
    rcx = v8251;

    // 0x1427a941b: sub rax, rcx
    rax = t86;

    // 0x1427a9420: mov r8, rsi
    r8 = v8157;

    // 0x1427a9429: mov rsi, rdi
    rsi = v8176;

    // 0x1427a942f: mov r9, rax
    r9 = v8263;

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
    r13 = t87;

    // 0x1427a94bc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6518;

    // 0x1427a94c4: add rax, rcx
    rax = v8532;

    // 0x1427a94ce: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3001;

    // 0x1427a94d2: sub rdx, rax
    rdx = t88;

    // 0x1427a94d5: imul rdx, r12
    rdx = v8569;

    // 0x1427a94dd: add rcx, rdx
    rcx = v8577;

    // 0x1427a94e0: sub r13, rcx
    r13 = t89;

    // 0x1427a94e3: neg rcx
    rcx = t90;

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
    r15 = t91;

    // 0x1427a952e: and r15d, esi
    r15 = t92;

    // 0x1427a9531: mov r8d, edx
    r8 = t93;

    // 0x1427a9534: and r8d, 0x10cc45
    r8 = t94;

    // 0x1427a953b: add r8d, r8d
    r8 = t95;

    // 0x1427a953e: lea eax, [rdx + 0x30cc45]
    rax = t96;

    // 0x1427a9544: and eax, esi
    rax = t97;

    // 0x1427a9546: neg r8d
    r8 = t98;

    // 0x1427a9549: lea r9d, [rdx + r8]
    r9 = t99;

    // 0x1427a954d: add r9d, 0x30cc45
    r9 = t100;

    // 0x1427a9554: and r9d, esi
    r9 = t101;

    // 0x1427a9557: mov r8, rdx
    r8 = v8698;

    // 0x1427a955a: shr r8, 0x16
    r8 = t102;

    // 0x1427a955e: mov r10d, r8d
    r10 = t103;

    // 0x1427a9561: and r10d, esi
    r10 = t104;

    // 0x1427a9564: mov r11, rdx
    r11 = v8698;

    // 0x1427a9567: shr r11, 0x15
    r11 = t105;

    // 0x1427a956b: and r11d, 0x36d1cb
    r11 = t106;

    // 0x1427a9577: seta bl
    rbx = t107;

    // 0x1427a957d: adc r8d, 0x3b68e5
    r8 = t108;

    // 0x1427a9584: mov eax, r8d
    rax = t108;

    // 0x1427a9587: sub eax, r11d
    rax = t109;

    // 0x1427a958a: sub eax, ebx
    rax = t110;

    // 0x1427a958c: mov esi, eax
    rsi = t110;

    // 0x1427a958e: shl rax, 0x16
    rax = t111;

    // 0x1427a9592: or r9, rax
    r9 = t112;

    // 0x1427a959a: and esi, eax
    rsi = t113;

    // 0x1427a959c: mov r15, rdx
    r15 = v8698;

    // 0x1427a959f: shr r15, 0x2c
    r15 = t114;

    // 0x1427a95a3: mov rax, rdx
    rax = v8698;

    // 0x1427a95a6: shr rax, 0x2b
    rax = t115;

    // 0x1427a95aa: and eax, 0xd43f1
    rax = t116;

    // 0x1427a95b4: and r8d, edx
    r8 = t117;

    // 0x1427a95bc: seta dl
    rdx = t118;

    // 0x1427a95bf: add r11d, ebx
    r11 = t119;

    // 0x1427a95c2: neg r11d
    r11 = t120;

    // 0x1427a95ce: sete sil
    rsi = t121;

    // 0x1427a95d2: and esi, ebx
    rsi = t122;

    // 0x1427a95d4: or esi, edx
    rsi = t123;

    // 0x1427a95d6: add esi, eax
    rsi = t124;

    // 0x1427a95db: adc r15d, 0
    r15 = t125;

    // 0x1427a95df: sub r15d, esi
    r15 = t126;

    // 0x1427a95e2: add r15d, 0xea1f8
    r15 = t127;

    // 0x1427a95e9: shl r15, 0x2c
    r15 = t128;

    // 0x1427a95f7: and r9, rax
    r9 = t129;

    // 0x1427a95fa: or r9, r15
    r9 = t130;

    // 0x1427a9604: sub rcx, qword ptr [rbp - 0x68]
    rcx = t131;

    // 0x1427a9608: add rcx, r9
    rcx = t132;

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
    rax = t133;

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
    rax = t134;

    // 0x1427a9667: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3210;

    // 0x1427a966e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3001;

    // 0x1427a9675: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4834;

    // 0x1427a967f: or rax, qword ptr [rbp - 0xa8]
    rax = t135;

    // 0x1427a9686: setne al
    rax = t136;

    // 0x1427a9690: or al, byte ptr [rbp - 2]
    rax = t137;

    // 0x1427a9693: movzx r8d, al
    r8 = t138;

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
    rcx = t139;

    // 0x1427a96f9: add rdx, rcx
    rdx = t140;

    // 0x1427a970f: mov cl, byte ptr [rbp - 1]
    rcx = t141;

    // 0x1427a971a: or rax, r10
    rax = v9417;

    // 0x1427a9724: mov r14, r10
    r14 = v9183;

    // 0x1427a9727: imul rdx, rax
    rdx = v9386;

    // 0x1427a972b: add rdi, rdx
    rdi = t142;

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
    rax = v6875;

    // 0x1427a9763: mov rcx, rdx
    rcx = v9471;

    // 0x1427a9766: sub rcx, rax
    rcx = v9531;

    // 0x1427a9769: mov r8, qword ptr [rbp - 0x70]
    r8 = v3195;

    // 0x1427a976d: add r8, rcx
    r8 = v9533;

    // 0x1427a9770: mov r10, r8
    r10 = v9543;

    // 0x1427a9777: sub rdi, rax
    rdi = v9492;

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
    rcx = v9615;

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
    r10 = v9575;

    // 0x1427a97ae: add r10, r8
    r10 = v9595;

    // 0x1427a97b5: mov rax, rdi
    rax = v9607;

    // 0x1427a97b8: sub rax, rcx
    rax = v9685;

    // 0x1427a97bb: add r10, rcx
    r10 = v9681;

    // 0x1427a97c2: add r10, rax
    r10 = v9703;

    // 0x1427a97c9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5549;

    // 0x1427a97d0: mov rcx, r14
    rcx = v9726;

    // 0x1427a97d3: or rcx, r15
    rcx = t143;

    // 0x1427a97d6: lea rax, [r14 + r15]
    rax = t144;

    // 0x1427a97da: mov r9, rax
    r9 = v9737;

    // 0x1427a97dd: sub r9, rcx
    r9 = t145;

    // 0x1427a97ea: mov rdx, r14
    rdx = v9726;

    // 0x1427a97f0: mov rsi, rax
    rsi = v9737;

    // 0x1427a97f3: and rsi, rcx
    rsi = t146;

    // 0x1427a97f6: mov r8, r15
    r8 = v9372;

    // 0x1427a97f9: shr r8, 0x28
    r8 = t147;

    // 0x1427a9804: or ebx, r8d
    rbx = t148;

    // 0x1427a980a: adc r14d, r8d
    r14 = t149;

    // 0x1427a980d: and rcx, r9
    rcx = t150;

    // 0x1427a9813: sbb r14d, ebx
    r14 = t151;

    // 0x1427a9816: shl r14, 0x28
    r14 = t152;

    // 0x1427a981a: or r14, rcx
    r14 = t153;

    // 0x1427a981d: mov r12, r13
    r12 = v9615;

    // 0x1427a9820: sub r12, r14
    r12 = t154;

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
    r13 = t155;

    // 0x1427a98d9: imul r13, qword ptr [rbp - 0x80]
    r13 = v10099;

    // 0x1427a98de: add rcx, r13
    rcx = v10107;

    // 0x1427a98e1: mov rdi, r12
    rdi = v9852;

    // 0x1427a98e4: sub rdi, rcx
    rdi = t156;

    // 0x1427a98e7: mov r8, rdi
    r8 = v10121;

    // 0x1427a98f9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5549;

    // 0x1427a9900: mov rdx, r10
    rdx = v10137;

    // 0x1427a9906: and rax, rcx
    rax = t157;

    // 0x1427a9909: shr r15, 0x29
    r15 = t158;

    // 0x1427a990d: mov rsi, r10
    rsi = v10137;

    // 0x1427a9916: or ebx, r15d
    rbx = t159;

    // 0x1427a991c: adc esi, r15d
    rsi = t160;

    // 0x1427a991f: and r9, rcx
    r9 = t161;

    // 0x1427a9925: sbb esi, ebx
    rsi = t162;

    // 0x1427a9927: shl rsi, 0x29
    rsi = t163;

    // 0x1427a992b: sub r9, r14
    r9 = t164;

    // 0x1427a992e: add r9, rsi
    r9 = t165;

    // 0x1427a9931: sub r9, r13
    r9 = t166;

    // 0x1427a993b: sub r9, r8
    r9 = v10245;

    // 0x1427a993e: mov rdx, r9
    rdx = v10264;

    // 0x1427a994d: lea r15, [r14 + r13]
    r15 = t167;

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

    // 0x1427a9a20: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10131;

    // 0x1427a9a27: add rcx, r13
    rcx = v10107;

    // 0x1427a9a2a: sub rax, rcx
    rax = t168;

    // 0x1427a9a34: add rax, rsi
    rax = v10630;

    // 0x1427a9a37: sub rax, r14
    rax = t169;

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

    // 0x1427a9b5c: imul rax, rsi
    rax = v11041;

    // 0x1427a9b60: mov r9, qword ptr [rbp - 0x138]
    r9 = v4045;

    // 0x1427a9b67: mov rcx, r9
    rcx = v11062;

    // 0x1427a9b6a: sub rcx, r12
    rcx = v11064;

    // 0x1427a9b6d: sub rcx, rax
    rcx = t170;

    // 0x1427a9b70: mov rdx, rbx
    rdx = v10933;

    // 0x1427a9b73: or rdx, r10
    rdx = v10863;

    // 0x1427a9b76: mov r13, r10
    r13 = v10863;

    // 0x1427a9b79: or rdx, r11
    rdx = v10919;

    // 0x1427a9b80: lea rcx, [rax + r12]
    rcx = v11058;

    // 0x1427a9b84: sub rsi, rax
    rsi = t171;

    // 0x1427a9b87: add rcx, rdx
    rcx = v11104;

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
    rax = t172;

    // 0x1427a9bb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9424;

    // 0x1427a9bbc: imul rax, rsi
    rax = v11170;

    // 0x1427a9bc0: add rax, rcx
    rax = t173;

    // 0x1427a9bc7: mov rax, qword ptr [rbp - 0x148]
    rax = v2805;

    // 0x1427a9bce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3148;

    // 0x1427a9bd5: sub rcx, rax
    rcx = t174;

    // 0x1427a9be0: mov r15d, dword ptr [rbp - 0x150]
    r15 = t175;

    // 0x1427a9be7: sub r15, rax
    r15 = t176;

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
    rax = t177;

    // 0x1427a9c12: imul rax, rsi
    rax = v11282;

    // 0x1427a9c16: add rax, rcx
    rax = t178;

    // 0x1427a9c42: mov r10, qword ptr [rbp - 0x130]
    r10 = v4472;

    // 0x1427a9c49: mov rsi, r10
    rsi = v11333;

    // 0x1427a9c4c: xor rsi, rax
    rsi = t179;

    // 0x1427a9c4f: imul rsi, rax
    rsi = t180;

    // 0x1427a9c53: mov rcx, rsi
    rcx = v11344;

    // 0x1427a9c56: shr rcx, 0x3c
    rcx = t181;

    // 0x1427a9c5a: mov rdi, rsi
    rdi = v11344;

    // 0x1427a9c5d: shr rdi, 0x20
    rdi = t182;

    // 0x1427a9c61: shr rdi, cl
    rdi = t183;

    // 0x1427a9c70: xor r10, rdx
    r10 = t184;

    // 0x1427a9c73: imul r10, rdx
    r10 = t185;

    // 0x1427a9c77: mov rcx, r10
    rcx = v11389;

    // 0x1427a9c7a: shr rcx, 0x3c
    rcx = t186;

    // 0x1427a9c7e: mov r8, r10
    r8 = v11389;

    // 0x1427a9c81: shr r8, 0x20
    r8 = t187;

    // 0x1427a9c85: shr r8, cl
    r8 = t188;

    // 0x1427a9c88: xor esi, edi
    rsi = t189;

    // 0x1427a9c8a: imul eax, esi
    rax = t190;

    // 0x1427a9c8d: xor r10d, r8d
    r10 = t191;

    // 0x1427a9c90: imul edx, r10d
    rdx = t192;

    // 0x1427a9c94: xor edx, eax
    rdx = t193;

    // 0x1427a9c96: movzx ecx, r9b
    rcx = t194;

    // 0x1427a9c9a: mov r10, qword ptr [rbp - 0x38]
    r10 = v2823;

    // 0x1427a9ca6: sub eax, ecx
    rax = t195;

    // 0x1427a9ca8: add eax, 0xed36a0e
    rax = t196;

    // 0x1427a9cad: imul eax, ebx
    rax = t196;

    // 0x1427a9cb0: xor edx, 0x40de35f2
    rdx = t197;

    // 0x1427a9cb6: sub edx, ecx
    rdx = t198;

    // 0x1427a9cb8: add edx, 0x7591d7ff
    rdx = t199;

    // 0x1427a9cbe: imul edx, ebx
    rdx = t199;

    // 0x1427a9cc1: add eax, ecx
    rax = t200;

    // 0x1427a9cc3: add edx, ecx
    rdx = t201;

    // 0x1427a9ccf: imul r8, rdx
    r8 = t202;

    // 0x1427a9cd3: mov rdi, qword ptr [rbp - 0x228]
    rdi = v3107;

    // 0x1427a9cda: sub rax, rdi
    rax = t203;

    // 0x1427a9cdd: mov rcx, rax
    rcx = v11545;

    // 0x1427a9ce4: lea rdx, [rcx + rdi]
    rdx = v11543;

    // 0x1427a9ce8: sub r8, rdx
    r8 = t204;

    // 0x1427a9cf0: add rcx, r8
    rcx = v11569;

    // 0x1427a9cf3: sub rax, rcx
    rax = v11545;

    // 0x1427a9cf9: mov rsi, rcx
    rsi = v11589;

    // 0x1427a9cfc: sub rsi, rdi
    rsi = t205;

    // 0x1427a9cff: mov r9, qword ptr [rbp - 0x100]
    r9 = v3135;

    // 0x1427a9d06: mov edi, r9d
    rdi = t206;

    // 0x1427a9d09: add rsi, rdi
    rsi = t207;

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
    rcx = t208;

    // 0x1427a9dad: and cl, byte ptr [rbp - 6]
    rcx = t209;

    // 0x1427a9db2: mov cl, byte ptr [rbp - 2]
    rcx = t210;

    // 0x1427a9dc6: or rcx, r10
    rcx = v11849;

    // 0x1427a9dc9: mov rax, rcx
    rax = v11851;

    // 0x1427a9dcc: mul rdx
    rax = v11712;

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

    // 0x1427a9f7e: imul rax, rdi
    rax = v12453;

    // 0x1427a9f82: mov rdx, rax
    rdx = v12463;

    // 0x1427a9fa2: lea r8, [rsi + rax]
    r8 = v12486;

    // 0x1427a9fa6: imul r8, rdi
    r8 = v12488;

    // 0x1427a9fae: add rcx, rdx
    rcx = v12467;

    // 0x1427a9fb1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11907;

    // 0x1427a9fb8: sub rdi, rcx
    rdi = t211;

    // 0x1427a9fbb: mov rbx, rdi
    rbx = v12515;

    // 0x1427a9fbe: mov r13, qword ptr [rbp - 0x28]
    r13 = v6875;

    // 0x1427a9fc6: add rcx, rbx
    rcx = v12505;

    // 0x1427a9fcc: mov r10, rcx
    r10 = v12539;

    // 0x1427a9fcf: mov r11, qword ptr [rbp - 0x30]
    r11 = v7050;

    // 0x1427a9feb: sub rsi, r8
    rsi = v12555;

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

    // 0x1427aa027: sub rsi, rdi
    rsi = v12625;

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
    r14 = v12698;

    // 0x1427aa04e: add r14, rbx
    r14 = v12700;

    // 0x1427aa051: add r14, r10
    r14 = v12708;

    // 0x1427aa054: mov r10, r15
    r10 = v12617;

    // 0x1427aa057: sub r10, r11
    r10 = v12724;

    // 0x1427aa05a: add r14, r11
    r14 = v12716;

    // 0x1427aa05d: sub r10, rcx
    r10 = v12726;

    // 0x1427aa060: add r14, rcx
    r14 = v12734;

    // 0x1427aa063: mov rcx, r14
    rcx = v12750;

    // 0x1427aa066: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8116;

    // 0x1427aa071: add rcx, r10
    rcx = v12758;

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
    r11 = t212;

    // 0x1427aa0bb: add r10, r11
    r10 = t213;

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

    // 0x1427aa12a: sub rsi, r10
    rsi = v12932;

    // 0x1427aa13e: add rcx, qword ptr [rbp - 0xf8]
    rcx = v3042;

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

    // 0x1403ed90d: mov rsp, r12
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

    // 0x1401bb085: mov rax, rdx
    rax = v13140;

    // 0x1401bb088: mov rdi, rcx
    rdi = v13084;

    // 0x1401bb095: mov r10, rax
    r10 = v13218;

    // 0x1401bb09c: mov rbx, r10
    rbx = v13226;

    // 0x1401bb0a3: mov rcx, r10
    rcx = v13226;

    // 0x1401bb0aa: shr rbx, cl
    rbx = v13232;

    // 0x1401bb0c7: or rdi, r9
    rdi = v13114;

    // 0x1401bb21e: pop rbx
    rbx = v13134;

    // 0x1401bb21f: pop rbp
    rbp = v13126;

    // 0x1401bb220: pop rdi
    rdi = v13136;

    // 0x1401bb221: pop rsi
    rsi = v13104;

    // 0x14038d0ae: pop rax
    rax = v13329;

    // 0x14038d0c9: pop rax
    rax = v13579;

    // 0x14038d18b: pop rbx
    rbx = v13344;

    // 0x14038d18c: pop rax
    rax = v13626;

    // 0x1419b9cf1: mov rax, qword ptr [r12]
    rax = v13975;

    // 0x140afb9e6: mov rbp, rsp
    rbp = v14068;

    // 0x140afb9f0: mov rax, qword ptr [r12]
    rax = v14008;

    // 0x140afb9fb: mov rax, qword ptr [r12 + 8]
    rax = v13306;

    // 0x140afba07: mov rax, qword ptr [r12 + 0x48]
    rax = v13094;

    // 0x140afba13: mov rax, qword ptr [r12 + 0x50]
    rax = v13096;

    // 0x140afba1f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v13613;

    // 0x140afba27: mov r13, qword ptr [r12 + 0x198]
    r13 = v14029;

    // 0x140afba4e: mov rsi, rdx
    rsi = v14172;

    // 0x140afba58: mov rcx, rdx
    rcx = v14176;

    // 0x140afba5b: mov r8, rdx
    r8 = v14176;

    // 0x140afba72: mov rdi, rsi
    rdi = v14174;

    // 0x140afba75: add rdx, rax
    rdx = v14148;

    // 0x140afba99: mov rcx, qword ptr [r12 + 0x30]
    rcx = v13090;

    // 0x140afba9e: add rcx, rax
    rcx = v14244;

    // 0x140afbaa8: add rax, qword ptr [r12 + 0x170]
    rax = v13222;

    // 0x140afbab7: mov rax, qword ptr [r12 + 0xc0]
    rax = v13688;

    // 0x140afbac6: mov rax, qword ptr [r12 + 0xe8]
    rax = v13114;

    // 0x140afbad5: mov rax, qword ptr [r12 + 0xf0]
    rax = v13704;

    // 0x140afbaff: mov rcx, r8
    rcx = v14180;

    // 0x140afbb16: add rdx, rax
    rdx = v14340;

    // 0x140afbb33: mov rcx, r8
    rcx = v14180;

    // 0x140afbb36: mov rbx, r8
    rbx = v14180;

    // 0x140afbb4d: add rdx, rax
    rdx = v14385;

    // 0x140afbb6a: mov rcx, r8
    rcx = v14180;

    // 0x140afbb7d: mov r8, rdi
    r8 = v14204;

    // 0x140afbb84: add r9, rax
    r9 = v14432;

    // 0x140afbb94: mov rcx, rbx
    rcx = v14394;

    // 0x140afbbab: add rdi, rax
    rdi = v14475;

    // 0x140afbbbb: mov rcx, rbx
    rcx = v14394;

    // 0x140afbbd6: add r11, rax
    r11 = v14516;

    // 0x140afbbe9: mov rcx, rbx
    rcx = v14575;

    // 0x140afbc0d: mov r15, r14
    r15 = v14142;

    // 0x140afbc46: mov rax, rbx
    rax = v14575;

    // 0x140afbc64: add r14, rcx
    r14 = v14719;

    // 0x140afbc7c: mov rax, rbx
    rax = v14575;

    // 0x140afbc96: add r10, rcx
    r10 = v14801;

    // 0x140afbca9: mov rbx, rdx
    rbx = v14428;

    // 0x140afbcb6: mov r15, r14
    r15 = v14830;

    // 0x140afbcc3: mov rax, qword ptr [rbp - 0x10]
    rax = v14595;

    // 0x140afbcf1: mov rdx, rsi
    rdx = v14381;

    // 0x140afbdf2: mov rax, qword ptr [rbp - 8]
    rax = v14626;

    // 0x140afbdf6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14885;

    // 0x140afbdfa: mov r10, qword ptr [rbp - 0x48]
    r10 = v14656;

    // 0x140afbe24: mov rax, qword ptr [rbp - 0xd0]
    rax = v14428;

    // 0x140afbe30: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v14381;

    // 0x140afbe3a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14830;

    // 0x140afbe4c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15056;

    // 0x140afbefc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14144;

    // 0x140afbf03: mov rax, qword ptr [rbp - 0x20]
    rax = v14575;

    // 0x140afbf20: add rsi, rcx
    rsi = v15728;

    // 0x140afbf45: mov rax, qword ptr [rbp - 8]
    rax = v14626;

    // 0x140afbf56: mov rax, qword ptr [rbp - 0x58]
    rax = v15126;

    // 0x140afbf60: mov r8, rax
    r8 = v15802;

    // 0x140afc029: mov rax, qword ptr [rbp - 0x58]
    rax = v15126;

    // 0x140afc034: mov rax, qword ptr [rbp - 0x48]
    rax = v15796;

    // 0x140afc0f0: mov rax, qword ptr [rbp - 0x20]
    rax = v14575;

    // 0x140afc10d: add rdx, rcx
    rdx = v16496;

    // 0x140afc114: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15141;

    // 0x140afc11d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v14325;

    // 0x140afc126: mov rdi, rdx
    rdi = v16523;

    // 0x140afc133: mov r15, rsi
    r15 = v16527;

    // 0x140afc1eb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14325;

    // 0x140afc29a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14144;

    // 0x140afc2a1: mov rax, qword ptr [rbp - 0x20]
    rax = v14575;

    // 0x140afc2ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14624;

    // 0x140afc2c1: add rsi, rcx
    rsi = v17197;

    // 0x140afc2f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15156;

    // 0x140afc300: mov r9, rax
    r9 = v17260;

    // 0x140afc311: mov r10, rsi
    r10 = v17266;

    // 0x140afc3c8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15156;

    // 0x140afc3d6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17260;

    // 0x140afc451: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14738;

    // 0x140afc47f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14144;

    // 0x140afc4c2: add r8, rax
    r8 = v17889;

    // 0x140afc50a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v14809;

    // 0x140afc517: mov rax, qword ptr [rbp - 0x20]
    rax = v14575;

    // 0x140afc51e: sub rax, rcx
    rax = v18041;

    // 0x140afc521: mov rdx, rax
    rdx = v18049;

    // 0x140afc535: add r8, rcx
    r8 = v18069;

    // 0x140afc53c: add r8, rax
    r8 = v18077;

    // 0x140afc548: mov r9, qword ptr [rbp - 0x60]
    r9 = v14310;

    // 0x140afc54c: mov r10, r9
    r10 = v18110;

    // 0x140afc571: mov r12, r11
    r12 = v18155;

    // 0x140afc58d: mov rdx, rsi
    rdx = v18191;

    // 0x140afc5d3: mov rcx, rdx
    rcx = v18204;

    // 0x140afc638: mov r10, qword ptr [rbp - 0x60]
    r10 = v14310;

    // 0x140afc662: mov rsi, rdi
    rsi = v18221;

    // 0x140afc67e: mov r10, qword ptr [rbp - 0x80]
    r10 = v15736;

    // 0x140afc6e9: mov r8, rax
    r8 = v18732;

    // 0x140afc6f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v14310;

    // 0x140afc6f4: mov rcx, r13
    rcx = v18752;

    // 0x140afc705: mov rax, rcx
    rax = v18756;

    // 0x140afc70b: mov rsi, rax
    rsi = v18767;

    // 0x140afc720: mov r12, qword ptr [rbp - 0x10]
    r12 = v18137;

    // 0x140afc74a: add rax, rsi
    rax = v18815;

    // 0x140afc759: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16504;

    // 0x140afc793: mov rsi, rax
    rsi = v18820;

    // 0x140afc79e: mov r9, rax
    r9 = v18820;

    // 0x140afc7d2: mov r14, rax
    r14 = v18820;

    // 0x140afc83b: sub rcx, r11
    rcx = v19209;

    // 0x140afc83e: add r11, r12
    r11 = v18788;

    // 0x140afc84e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v17944;

    // 0x140afc859: add rax, rcx
    rax = v19235;

    // 0x140afc866: mov rsi, qword ptr [rbp - 0x90]
    rsi = v15141;

    // 0x140afc86d: mov rdi, rsi
    rdi = v19259;

    // 0x140afc870: xor rdi, rdx
    rdi = v19257;

    // 0x140afc877: mov rcx, rdi
    rcx = v19270;

    // 0x140afc87e: mov r10, rdi
    r10 = v19270;

    // 0x140afc892: mov r9, rsi
    r9 = v19259;

    // 0x140afc895: mov r11, rsi
    r11 = v19259;

    // 0x140afc898: xor r9, r8
    r9 = v19299;

    // 0x140afc89f: mov rcx, r9
    rcx = v19312;

    // 0x140afc8a6: mov rsi, r9
    rsi = v19312;

    // 0x140afc8c8: mov r8, r11
    r8 = v19303;

    // 0x140afc8cb: xor r8, rdi
    r8 = v19363;

    // 0x140afc8d2: mov rcx, r8
    rcx = v19374;

    // 0x140afc8d9: mov rdx, r8
    rdx = v19374;

    // 0x140afc8f7: mov r8, r11
    r8 = v19303;

    // 0x140afc8fa: xor r8, rdi
    r8 = v19421;

    // 0x140afc901: mov rcx, r8
    rcx = v19432;

    // 0x140afc908: mov r9, r8
    r9 = v19432;

    // 0x140afc960: mov r9, r11
    r9 = v19303;

    // 0x140afc963: xor r9, r8
    r9 = v19541;

    // 0x140afc96a: mov rcx, r9
    rcx = v19552;

    // 0x140afc971: mov r10, r9
    r10 = v19552;

    // 0x140afc998: mov r10, rsi
    r10 = v19616;

    // 0x140afc9a5: mov r9, r13
    r9 = v18752;

    // 0x140afc9af: mov rcx, r9
    rcx = v19631;

    // 0x140afc9b6: mov r8, r9
    r8 = v19631;

    // 0x140afc9ca: mov r11, qword ptr [rbp - 0x78]
    r11 = v17205;

    // 0x140afc9d8: mov r11, r10
    r11 = v19673;

    // 0x140afc9f0: mov r9, r13
    r9 = v18752;

    // 0x140afc9fa: mov rcx, r9
    rcx = v19715;

    // 0x140afca01: mov rsi, r9
    rsi = v19715;

    // 0x140afca1f: mov r9, r13
    r9 = v18752;

    // 0x140afca29: mov rcx, r9
    rcx = v19773;

    // 0x140afca30: mov r10, r9
    r10 = v19773;

    // 0x140afca62: mov r9, qword ptr [rbp - 0x18]
    r9 = v14459;

    // 0x140afca69: mov r11, qword ptr [rbp - 0x30]
    r11 = v14144;

    // 0x140afca7a: sub rdi, rdx
    rdi = v19855;

    // 0x140afca9c: mov r9, r13
    r9 = v18752;

    // 0x140afcaa6: mov rcx, r9
    rcx = v19909;

    // 0x140afcaad: mov r10, r9
    r10 = v19909;

    // 0x140afcad5: mov r10, r8
    r10 = v19973;

    // 0x140afcae2: mov r9, r13
    r9 = v18752;

    // 0x140afcaec: mov rcx, r9
    rcx = v19988;

    // 0x140afcaf3: mov r15, r9
    r15 = v19988;

    // 0x140afcb15: add rdi, rdx
    rdi = v19838;

    // 0x140afcb18: mov rcx, r15
    rcx = v20048;

    // 0x140afcb1b: sub rcx, rdi
    rcx = v20074;

    // 0x140afcb2f: add r12, rdi
    r12 = v20066;

    // 0x140afcb3c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v14116;

    // 0x140afcb43: mov rdi, r10
    rdi = v20108;

    // 0x140afcb4d: mov rcx, rdi
    rcx = v20119;

    // 0x140afcb54: mov rdx, rdi
    rdx = v20119;

    // 0x140afcb6b: mov r9, r10
    r9 = v20108;

    // 0x140afcb75: mov rcx, r9
    rcx = v20166;

    // 0x140afcb7c: mov rdi, r9
    rdi = v20166;

    // 0x140afcb9e: mov r8, r10
    r8 = v20108;

    // 0x140afcba1: mov r15, r10
    r15 = v20108;

    // 0x140afcbab: mov rcx, r8
    rcx = v20230;

    // 0x140afcbb2: mov r9, r8
    r9 = v20230;

    // 0x140afcbe3: mov r10, r11
    r10 = v19846;

    // 0x140afcbe6: mov r11, r14
    r11 = v19243;

    // 0x140afcbf6: sub rbx, r12
    rbx = v20308;

    // 0x140afcc16: mov r8, r15
    r8 = v20221;

    // 0x140afcc20: mov rcx, r8
    rcx = v20355;

    // 0x140afcc27: mov r9, r8
    r9 = v20355;

    // 0x140afcc3b: mov r14, qword ptr [rbp - 0x38]
    r14 = v18089;

    // 0x140afcc6b: mov r11, rcx
    r11 = v20440;

    // 0x140afcc7c: mov rdi, r15
    rdi = v20221;

    // 0x140afcc86: mov rcx, rdi
    rcx = v20471;

    // 0x140afcc8d: mov rsi, rdi
    rsi = v20471;

    // 0x140afcca1: sub rsi, r12
    rsi = v20511;

    // 0x140afcca4: sub rsi, rbx
    rsi = v20518;

    // 0x140afccb1: mov r8, r13
    r8 = v18752;

    // 0x140afccbb: mov rcx, r8
    rcx = v20545;

    // 0x140afccc2: mov rdx, r8
    rdx = v20545;

    // 0x140afccea: mov r8, r13
    r8 = v18752;

    // 0x140afccf4: mov rcx, r8
    rcx = v20606;

    // 0x140afccfb: mov rsi, r8
    rsi = v20606;

    // 0x140afcd19: mov r8, r13
    r8 = v18752;

    // 0x140afcd23: mov rcx, r8
    rcx = v20664;

    // 0x140afcd2a: mov r9, r8
    r9 = v20664;

    // 0x140afcd5c: mov rdi, r10
    rdi = v20297;

    // 0x140afcd5f: mov r11, qword ptr [rbp - 0x88]
    r11 = v18013;

    // 0x140afcd75: add rdi, r12
    rdi = v20098;

    // 0x140afcd82: sub r8, rdi
    r8 = v20767;

    // 0x140afcd9a: mov r10, r13
    r10 = v18752;

    // 0x140afcda4: mov rcx, r10
    rcx = v20801;

    // 0x140afcdab: mov r14, r10
    r14 = v20801;

    // 0x140afcdd5: mov r11, rsi
    r11 = v20872;

    // 0x140afcde2: mov r14, r13
    r14 = v18752;

    // 0x140afcdec: mov rcx, r14
    rcx = v20887;

    // 0x140afcdf3: mov rsi, r14
    rsi = v20887;

    // 0x140afce12: mov rcx, rsi
    rcx = v20947;

    // 0x140afce15: sub rcx, r12
    rcx = v20954;

    // 0x140afce18: sub rcx, rbx
    rcx = v20956;

    // 0x140afce1b: sub rcx, rax
    rcx = v20964;

    // 0x140afce1e: sub rcx, r8
    rcx = v20972;

    // 0x140afce2e: add rdi, qword ptr [rbp - 0xb0]
    rdi = v14090;

    // 0x140afce35: add rdi, r8
    rdi = v20998;

    // 0x140afce49: add rcx, rax
    rcx = v21016;

    // 0x140afce5e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v14103;

    // 0x140afce69: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19673;

    // 0x140afce7b: mov r8, rdx
    r8 = v21059;

    // 0x140afce82: add r8, rcx
    r8 = v21053;

    // 0x140afce95: add r13, qword ptr [rbp - 0xa8]
    r13 = v14116;

    // 0x140afce9c: add r13, rdx
    r13 = v21093;

    // 0x140afce9f: add r15, rdx
    r15 = v21079;

    // 0x140afcea2: mov rax, qword ptr [rbp - 0x18]
    rax = v20318;

    // 0x140afceaa: mov rax, r13
    rax = v21101;

    // 0x140afceb2: add r8, rax
    r8 = v21137;

    // 0x140afcebc: sub r15, rax
    r15 = v21109;

    // 0x140afcec6: sub r13, rax
    r13 = v21101;

    // 0x140afcec9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15126;

    // 0x140afcecd: mov rax, rcx
    rax = v21187;

    // 0x140afced0: mov r12, qword ptr [rbp - 0x50]
    r12 = v14325;

    // 0x140afced4: add rax, r12
    rax = v21191;

    // 0x140afced9: mov r10, rcx
    r10 = v21187;

    // 0x140afcedc: mov r11, qword ptr [rbp - 0xc8]
    r11 = v14381;

    // 0x140afcee6: add rdx, rdx
    rdx = v21207;

    // 0x140afcee9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v14428;

    // 0x140afcef0: mov rcx, r9
    rcx = v21222;

    // 0x140afcef3: add rcx, r11
    rcx = v21205;

    // 0x140afcf08: mov r14, r9
    r14 = v21222;

    // 0x140afcf18: mov r9, qword ptr [rbp - 0x98]
    r9 = v15156;

    // 0x140afcf22: add r10, r10
    r10 = v21293;

    // 0x140afcf2e: mov r10, r9
    r10 = v21291;

    // 0x140afcf42: add rcx, rcx
    rcx = v21336;

    // 0x140afcf49: mov r9, qword ptr [rbp - 0x90]
    r9 = v15141;

    // 0x140afcf53: add r9, r10
    r9 = v21326;

    // 0x140afcf56: add r9, r8
    r9 = v21252;

    // 0x140afcf59: sub r9, rdx
    r9 = v21416;

    // 0x140afcf5c: mov r8, qword ptr [rbp - 0x40]
    r8 = v17260;

    // 0x140afcf63: add rdx, r9
    rdx = v21434;

    // 0x140afcf66: add rax, rax
    rax = v21401;

    // 0x140afcf75: sub rdx, rdi
    rdx = v21436;

    // 0x140afcf78: sub rdx, rcx
    rdx = v21483;

    // 0x140afcf7b: sub rdx, rax
    rdx = v21491;

    // 0x140afcf7e: add r9, r9
    r9 = v21476;

    // 0x140afcf81: sub rdx, r9
    rdx = v21499;

    // 0x140afcf86: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15796;

    // 0x140afcfc3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14310;

    // 0x140afcfca: or rcx, rax
    rcx = v21597;

    // 0x140afcfea: mov r14, qword ptr [rbp - 0x10]
    r14 = v19673;

    // 0x140afcff2: sub rax, rcx
    rax = v21635;

    // 0x140afcff5: mov r8, rcx
    r8 = v21654;

    // 0x140afcff8: mov r9, qword ptr [rbp - 0x20]
    r9 = v18732;

    // 0x140afd015: mov r10, qword ptr [rbp - 0x28]
    r10 = v19191;

    // 0x140afd01f: mov rdi, qword ptr [rbp - 8]
    rdi = v19865;

    // 0x140afd027: add r8, rcx
    r8 = v21710;

    // 0x140afd02e: sub r9, rcx
    r9 = v21682;

    // 0x140afd031: sub r10, rcx
    r10 = v21692;

    // 0x140afd034: mov r8, r10
    r8 = v21741;

    // 0x140afd037: sub rbx, rcx
    rbx = v21700;

    // 0x140afd04b: mov rcx, r14
    rcx = v21652;

    // 0x140afd04e: mov rax, r14
    rax = v21652;

    // 0x140afd055: mov r14, qword ptr [rbp - 0x80]
    r14 = v20048;

    // 0x140afd059: sub r14, rax
    r14 = v21777;

    // 0x140afd069: mov r12, qword ptr [rbp - 0x78]
    r12 = v20019;

    // 0x140afd071: sub r10, rax
    r10 = v21761;

    // 0x140afd074: add rax, rdx
    rax = v21799;

    // 0x140afd07b: sub r10, rdx
    r10 = v21803;

    // 0x140afd0a0: mov r11, qword ptr [rbp - 0x70]
    r11 = v20744;

    // 0x140afd0a4: mov r14, r11
    r14 = v21862;

    // 0x140afd0a7: or r14, rdi
    r14 = v21708;

    // 0x140afd0b4: add rdx, rsi
    rdx = v21873;

    // 0x140afd0bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v20918;

    // 0x140afd0bf: or r14, rdi
    r14 = v21887;

    // 0x140afd0c2: mov rcx, r9
    rcx = v21733;

    // 0x140afd0cd: mov r9, r8
    r9 = v21749;

    // 0x140afd0d0: sub r9, rcx
    r9 = v21913;

    // 0x140afd0d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v21117;

    // 0x140afd0df: mov rax, rbx
    rax = v21751;

    // 0x140afd0e2: sub rax, rcx
    rax = v21940;

    // 0x140afd0e5: sub rax, r9
    rax = v21942;

    // 0x140afd0f0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v21639;

    // 0x140afd0f4: sub rbx, qword ptr [rbp - 0x58]
    rbx = v21973;

    // 0x140afd0f8: sub rbx, rcx
    rbx = v21975;

    // 0x140afd0fb: sub rbx, r9
    rbx = v21983;

    // 0x140afd0fe: sub rbx, rax
    rbx = v21991;

    // 0x140afd101: mov rcx, rdi
    rcx = v21887;

    // 0x140afd116: sub rdi, qword ptr [rbp - 0x50]
    rdi = v22024;

    // 0x140afd11e: mov rax, r11
    rax = v21862;

    // 0x140afd121: sub r10, rdi
    r10 = v21830;

    // 0x140afd133: sub rsi, rdx
    rsi = v21858;

    // 0x140afd140: lea r11, [rsi + r9]
    r11 = v22075;

    // 0x140afd14c: mov rbx, r12
    rbx = v21797;

    // 0x140afd14f: sub rsi, r11
    rsi = v22067;

    // 0x140afd15c: add r11, rsi
    r11 = v22104;

    // 0x140afd163: sub rsi, r11
    rsi = v22096;

    // 0x140afd166: add r9, rsi
    r9 = v22075;

    // 0x140afd16d: sub rsi, r9
    rsi = v22118;

    // 0x140afd17a: add rsi, r15
    rsi = v22146;

    // 0x140afd181: or rcx, rax
    rcx = v22038;

    // 0x140afd184: mov r15, qword ptr [rbp - 0xb8]
    r15 = v21160;

    // 0x140afd18b: mov rax, r15
    rax = v22167;

    // 0x140afd192: mov r12, qword ptr [rbp - 0x88]
    r12 = v21141;

    // 0x140afd199: add r12, rax
    r12 = v22171;

    // 0x140afd19c: sub r13, rax
    r13 = v21179;

    // 0x140afd19f: sub r15, rax
    r15 = v22167;

    // 0x140afd1a2: mov rax, r15
    rax = v22193;

    // 0x140afd1a9: add r12, r13
    r12 = v22203;

    // 0x140afd1ac: sub rax, r13
    rax = v22201;

    // 0x140afd1b3: add rax, r12
    rax = v22207;

    // 0x140afd1b6: mov r12, qword ptr [rbp - 0xe0]
    r12 = v13971;

    // 0x140afd1bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v21028;

    // 0x140afd1ca: or r14, r8
    r14 = v21923;

    // 0x140afd1cd: or r14, rbx
    r14 = v22094;

    // 0x140afd1e1: mov rax, qword ptr [rbp - 0xe8]
    rax = v14246;

    // 0x140afd1ec: add rax, r13
    rax = v22277;

    // 0x140afd1f4: mov rax, r14
    rax = v22268;

    // 0x140afd1f7: mov r8, qword ptr [rbp - 0x10]
    r8 = v19673;

    // 0x140afd1fb: or rax, r8
    rax = v22312;

    // 0x140afd216: add r15, rcx
    r15 = v22327;

    // 0x140afd23e: add r15, rcx
    r15 = v22358;

    // 0x140afd241: imul r15, qword ptr [rbp - 0x110]
    r15 = t214;

    // 0x140afd266: add rax, rcx
    rax = v22389;

    // 0x140afd269: imul rax, qword ptr [rbp - 0xf8]
    rax = t215;

    // 0x140afd28b: add rax, qword ptr [rbp - 0x58]
    rax = v22416;

    // 0x140afd28f: add rax, qword ptr [rbp - 0x20]
    rax = v22420;

    // 0x140afd293: add rax, qword ptr [rbp - 0x28]
    rax = v22428;

    // 0x140afd297: add rax, qword ptr [rbp - 0x60]
    rax = v22436;

    // 0x140afd29b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v22009;

    // 0x140afd29f: add rcx, rax
    rcx = v22444;

    // 0x140afd2b2: add r14, r13
    r14 = v22277;

    // 0x140afd2bd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14090;

    // 0x140afd2c4: mov rax, qword ptr [rbp - 0x50]
    rax = v21811;

    // 0x140afd2c8: add rax, rcx
    rax = v22496;

    // 0x140afd2cb: add rax, rdi
    rax = v22500;

    // 0x140afd2ce: mov rdi, rax
    rdi = v22508;

    // 0x140afd2de: add rax, r10
    rax = v22520;

    // 0x140afd2e9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v19497;

    // 0x140afd300: add rax, qword ptr [rbp - 0x90]
    rax = v22559;

    // 0x140afd30f: mov rax, r8
    rax = v22312;

    // 0x140afd320: add rax, qword ptr [rbp - 0x108]
    rax = v14284;

    // 0x140afd327: add rdx, rax
    rdx = v22594;

    // 0x140afd32a: add rdx, qword ptr [rbp - 8]
    rdx = v22602;

    // 0x140afd32e: add rdx, r11
    rdx = v22610;

    // 0x140afd331: add rdx, r9
    rdx = v22618;

    // 0x140afd334: add rdx, rsi
    rdx = v22626;

    // 0x140afd34f: pop rbp
    rbp = v13347;

    // 0x140ef113f: mov rbp, rsp
    rbp = v22673;

    // 0x140ef1142: sub rsp, 0x1d0
    rsp = 0x7fff001fec60;

    // 0x140ef1149: mov rax, qword ptr [r12]
    rax = v22237;

    // 0x140ef1154: mov rax, qword ptr [r12 + 8]
    rax = v22227;

    // 0x140ef1160: mov rax, qword ptr [r12 + 0x30]
    rax = v22291;

    // 0x140ef116c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v13613;

    // 0x140ef1174: mov r8, qword ptr [r12 + 0x198]
    r8 = v22528;

    // 0x140ef119c: mov r14, rsi
    r14 = v22764;

    // 0x140ef11b9: mov rdi, rsi
    rdi = v22796;

    // 0x140ef11c3: mov rax, r15
    rax = v22800;

    // 0x140ef11c9: mov rdx, rax
    rdx = v22804;

    // 0x140ef11dc: mov rdx, qword ptr [r12 + 0x48]
    rdx = v22337;

    // 0x140ef11e8: imul rsi, rdi
    rsi = v22824;

    // 0x140ef11ec: mov r13, rdi
    r13 = v22798;

    // 0x140ef11fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v22368;

    // 0x140ef1208: mov rsi, qword ptr [r12 + 0x88]
    rsi = v13353;

    // 0x140ef1217: mov r11, qword ptr [r12 + 0xc0]
    r11 = v13688;

    // 0x140ef121f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v22399;

    // 0x140ef122e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v22454;

    // 0x140ef123a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v13118;

    // 0x140ef1249: mov rdx, qword ptr [r12 + 0x100]
    rdx = v13120;

    // 0x140ef1258: mov rdx, qword ptr [r12 + 0x150]
    rdx = v13701;

    // 0x140ef1267: mov rdx, qword ptr [r12 + 0x158]
    rdx = v13350;

    // 0x140ef1276: mov rdx, qword ptr [r12 + 0x170]
    rdx = v22477;

    // 0x140ef12a6: mov r9, rdx
    r9 = v23021;

    // 0x140ef12b0: mov rsi, rdi
    rsi = v23030;

    // 0x140ef12ca: imul rsi, r9
    rsi = v23063;

    // 0x140ef12e1: imul rdx, r13
    rdx = v23083;

    // 0x140ef12f2: mov rcx, qword ptr [rdx + rcx]
    rcx = v22891;

    // 0x140ef130a: mov rcx, rdi
    rcx = v23030;

    // 0x140ef1321: imul rdi, r9
    rdi = v23174;

    // 0x140ef1343: imul rsi, r13
    rsi = v23207;

    // 0x140ef1354: mov rdx, qword ptr [rsi + rdx]
    rdx = v22891;

    // 0x140ef137f: imul rcx, r9
    rcx = v23299;

    // 0x140ef138c: imul rsi, r13
    rsi = v23319;

    // 0x140ef139d: mov rcx, qword ptr [rcx + rdx]
    rcx = v22891;

    // 0x140ef13b2: mov r15, qword ptr [rbp - 0x90]
    r15 = v22721;

    // 0x140ef13bd: mov r9, rcx
    r9 = v23374;

    // 0x140ef13e4: mov rdi, rsi
    rdi = v23417;

    // 0x140ef13f9: add rdx, rax
    rdx = v22804;

    // 0x140ef13fc: mov rax, rdx
    rax = v23438;

    // 0x140ef140f: or r14, rdi
    r14 = v23419;

    // 0x140ef141a: lea rax, [rbx + r9]
    rax = v22734;

    // 0x140ef1421: add rcx, rsi
    rcx = v23490;

    // 0x140ef1461: add r10, rcx
    r10 = v23559;

    // 0x140ef1467: and r13b, 0x1f
    r13 = 0x0;

    // 0x140ef148d: and dl, al
    rdx = 0xab61ff00;

    // 0x140ef14a1: mov ebx, 0x1ffff
    rbx = 0x1ffff;

    // 0x140ef14ac: mov r9, rax
    r9 = v23638;

    // 0x140ef14d6: mov rcx, r9
    rcx = v23655;

    // 0x140ef14eb: mov r11, rcx
    r11 = v23736;

    // 0x140ef1565: mov r9, r15
    r9 = v23925;

    // 0x140ef1574: mov edi, 0x4126
    rdi = 0x4126;

    // 0x140ef1580: shl r12d, 5
    r12 = 0x526da2e0;

    // 0x140ef15b8: sub esi, eax
    rsi = 0x58ff01c;

    // 0x140ef15c3: and r11d, ebx
    r11 = 0x1f01c;

    // 0x140ef15d5: sub r15d, r14d
    r15 = 0x2beb;

    // 0x140ef15d8: mov r14, qword ptr [rbp - 0x50]
    r14 = v22736;

    // 0x140ef162a: and ecx, ebx
    rcx = 0x1f038;

    // 0x140ef164c: and r9d, eax
    r9 = 0x3f000;

    // 0x140ef164f: shr r8d, 0x12
    r8 = 0x3888;

    // 0x140ef165d: add rax, 0x1e6fd01b
    rax = 0x56b040000;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fc5d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008192c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008193d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427a8184: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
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
    *(uint8_t*)0x7fff001fecef = t300;
    *(uint8_t*)0x7fff001fecee = t301;
    *(uint8_t*)0x7fff001feced = t302;
    *(uint8_t*)0x7fff001fecec = t303;
    *(uint8_t*)0x7fff001feceb = t304;
    *(uint8_t*)0x7fff001fecea = t305;
    *(uint8_t*)0x7fff001fece9 = t306;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x1427a81b1: mov edx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1427a81bb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2823;

    // 0x1427a81c9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd1fe95be8762e591;

    // 0x1427a81e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd1fe95be8762e592;

    // 0x1427a81f7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf14b4ee7944c0b36;

    // 0x1427a81fe: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2888;

    // 0x1427a820f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf14b4ee7944c0b35;

    // 0x1427a8222: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t308;
    *(uint8_t*)0x7fff001fed9e = t309;
    *(uint8_t*)0x7fff001fed9d = t310;
    *(uint8_t*)0x7fff001fed9c = t311;
    *(uint8_t*)0x7fff001fed9b = t312;
    *(uint8_t*)0x7fff001fed9a = t313;
    *(uint8_t*)0x7fff001fed99 = t314;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1427a822f: mov edx, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x1427a823c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x1427a8245: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t316;
    *(uint8_t*)0x7fff001fece6 = t317;
    *(uint8_t*)0x7fff001fece5 = t318;
    *(uint8_t*)0x7fff001fece4 = t319;
    *(uint8_t*)0x7fff001fece3 = t320;
    *(uint8_t*)0x7fff001fece2 = t321;
    *(uint8_t*)0x7fff001fece1 = t322;
    *(uint64_t*)0x7fff001fece0 = v2975;

    // 0x1427a8251: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t323;
    *(uint8_t*)0x7fff001fecde = t324;
    *(uint8_t*)0x7fff001fecdd = t325;
    *(uint8_t*)0x7fff001fecdc = t326;
    *(uint8_t*)0x7fff001fecdb = t327;
    *(uint8_t*)0x7fff001fecda = t328;
    *(uint8_t*)0x7fff001fecd9 = t329;
    *(uint64_t*)0x7fff001fecd8 = v2988;

    // 0x1427a825d: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3001;

    // 0x1427a8266: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t330;
    *(uint8_t*)0x7fff001fed76 = t331;
    *(uint8_t*)0x7fff001fed75 = t332;
    *(uint8_t*)0x7fff001fed74 = t333;
    *(uint8_t*)0x7fff001fed73 = t334;
    *(uint8_t*)0x7fff001fed72 = t335;
    *(uint8_t*)0x7fff001fed71 = t336;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x1427a8275: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x1427a8289: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3042;

    // 0x1427a8298: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t344;
    *(uint8_t*)0x7fff001fedf6 = t345;
    *(uint8_t*)0x7fff001fedf5 = t346;
    *(uint8_t*)0x7fff001fedf4 = t347;
    *(uint8_t*)0x7fff001fedf3 = t348;
    *(uint8_t*)0x7fff001fedf2 = t349;
    *(uint8_t*)0x7fff001fedf1 = t350;
    *(uint64_t*)0x7fff001fedf0 = v3055;

    // 0x1427a82a4: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3068;

    // 0x1427a82b0: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t351;
    *(uint8_t*)0x7fff001feda6 = t352;
    *(uint8_t*)0x7fff001feda5 = t353;
    *(uint8_t*)0x7fff001feda4 = t354;
    *(uint8_t*)0x7fff001feda3 = t355;
    *(uint8_t*)0x7fff001feda2 = t356;
    *(uint8_t*)0x7fff001feda1 = t357;
    *(uint64_t*)0x7fff001feda0 = v3081;

    // 0x1427a82bf: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t358;
    *(uint8_t*)0x7fff001fedce = t359;
    *(uint8_t*)0x7fff001fedcd = t360;
    *(uint8_t*)0x7fff001fedcc = t361;
    *(uint8_t*)0x7fff001fedcb = t362;
    *(uint8_t*)0x7fff001fedca = t363;
    *(uint8_t*)0x7fff001fedc9 = t364;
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
    *(uint8_t*)0x7fff001fed37 = t365;
    *(uint8_t*)0x7fff001fed36 = t366;
    *(uint8_t*)0x7fff001fed35 = t367;
    *(uint8_t*)0x7fff001fed34 = t368;
    *(uint8_t*)0x7fff001fed33 = t369;
    *(uint8_t*)0x7fff001fed32 = t370;
    *(uint8_t*)0x7fff001fed31 = t371;
    *(uint64_t*)0x7fff001fed30 = v3135;

    // 0x1427a82fc: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3148;

    // 0x1427a8303: mov eax, esi
    *(bytes<0>*)<sym> = t372;

    // 0x1427a8305: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t373;
    *(uint8_t*)0x7fff001fec0e = t374;
    *(uint8_t*)0x7fff001fec0d = t375;
    *(uint8_t*)0x7fff001fec0c = t376;
    *(uint8_t*)0x7fff001fec0b = t377;
    *(uint8_t*)0x7fff001fec0a = t378;
    *(uint8_t*)0x7fff001fec09 = t379;
    *(uint64_t*)0x7fff001fec08 = v3107;

    // 0x1427a831a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3195;

    // 0x1427a8356: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001fecb7 = t358;
    *(uint8_t*)0x7fff001fecb6 = t359;
    *(uint8_t*)0x7fff001fecb5 = t360;
    *(uint8_t*)0x7fff001fecb4 = t361;
    *(uint8_t*)0x7fff001fecb3 = t362;
    *(uint8_t*)0x7fff001fecb2 = t363;
    *(uint8_t*)0x7fff001fecb1 = t364;
    *(uint64_t*)0x7fff001fecb0 = v3094;

    // 0x1427a837e: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fecb7 = t330;
    *(uint8_t*)0x7fff001fecb6 = t331;
    *(uint8_t*)0x7fff001fecb5 = t332;
    *(uint8_t*)0x7fff001fecb4 = t333;
    *(uint8_t*)0x7fff001fecb3 = t334;
    *(uint8_t*)0x7fff001fecb2 = t335;
    *(uint8_t*)0x7fff001fecb1 = t336;
    *(uint64_t*)0x7fff001fecb0 = v3014;

    // 0x1427a83a3: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fecb7 = t351;
    *(uint8_t*)0x7fff001fecb6 = t352;
    *(uint8_t*)0x7fff001fecb5 = t353;
    *(uint8_t*)0x7fff001fecb4 = t354;
    *(uint8_t*)0x7fff001fecb3 = t355;
    *(uint8_t*)0x7fff001fecb2 = t356;
    *(uint8_t*)0x7fff001fecb1 = t357;
    *(uint64_t*)0x7fff001fecb0 = v3081;

    // 0x1427a83c8: mov qword ptr [rcx + rdx], r13
    *(uint64_t*)0x7fff001fecb0 = v3001;

    // 0x1427a83f1: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t380;
    *(uint8_t*)0x7fff001fecb6 = t381;
    *(uint8_t*)0x7fff001fecb5 = t382;
    *(uint8_t*)0x7fff001fecb4 = t383;
    *(uint8_t*)0x7fff001fecb3 = t384;
    *(uint8_t*)0x7fff001fecb2 = t385;
    *(uint8_t*)0x7fff001fecb1 = t386;
    *(uint64_t*)0x7fff001fecb0 = v3427;

    // 0x1427a8416: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fecb7 = t373;
    *(uint8_t*)0x7fff001fecb6 = t374;
    *(uint8_t*)0x7fff001fecb5 = t375;
    *(uint8_t*)0x7fff001fecb4 = t376;
    *(uint8_t*)0x7fff001fecb3 = t377;
    *(uint8_t*)0x7fff001fecb2 = t378;
    *(uint8_t*)0x7fff001fecb1 = t379;
    *(uint64_t*)0x7fff001fecb0 = v3107;

    // 0x1427a8442: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t387;
    *(uint8_t*)0x7fff001fecb6 = t388;
    *(uint8_t*)0x7fff001fecb5 = t389;
    *(uint8_t*)0x7fff001fecb4 = t390;
    *(uint8_t*)0x7fff001fecb3 = t391;
    *(uint8_t*)0x7fff001fecb2 = t392;
    *(uint8_t*)0x7fff001fecb1 = t393;
    *(uint64_t*)0x7fff001fecb0 = v3513;

    // 0x1427a8456: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3241;

    // 0x1427a8475: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t394;
    *(uint8_t*)0x7fff001fecb6 = t395;
    *(uint8_t*)0x7fff001fecb5 = t396;
    *(uint8_t*)0x7fff001fecb4 = t397;
    *(uint8_t*)0x7fff001fecb3 = t398;
    *(uint8_t*)0x7fff001fecb2 = t399;
    *(uint8_t*)0x7fff001fecb1 = t400;
    *(uint64_t*)0x7fff001fecb0 = v3570;

    // 0x1427a84b5: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v2867;

    // 0x1427a84bc: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fecb0 = v3594;

    // 0x1427a84e7: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3210;

    // 0x1427a84f4: mov qword ptr [rbp - 0x140], rsi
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
    *(uint8_t*)0x7fff001fecff = t401;
    *(uint8_t*)0x7fff001fecfe = t402;
    *(uint8_t*)0x7fff001fecfd = t403;
    *(uint8_t*)0x7fff001fecfc = t404;
    *(uint8_t*)0x7fff001fecfb = t405;
    *(uint8_t*)0x7fff001fecfa = t406;
    *(uint8_t*)0x7fff001fecf9 = t407;
    *(uint64_t*)0x7fff001fecf8 = v4045;

    // 0x1427a8647: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a864e: mov dword ptr [rbp - 0x110], r14d
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x1427a865f: mov dword ptr [rbp - 0x114], r10d
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x1427a8750: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a875b: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1427a8769: mov dword ptr [rbp - 0x10c], eax
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x1427a877c: movzx eax, al
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x1427a87ea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v4581;

    // 0x1427a87f5: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t417;
    *(uint8_t*)0x7fff001fee2b = t417;

    // 0x1427a8806: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t418;
    *(uint8_t*)0x7fff001fed06 = t419;
    *(uint8_t*)0x7fff001fed05 = t420;
    *(uint8_t*)0x7fff001fed04 = t421;
    *(uint8_t*)0x7fff001fed03 = t422;
    *(uint8_t*)0x7fff001fed02 = t423;
    *(uint8_t*)0x7fff001fed01 = t424;
    *(uint64_t*)0x7fff001fed00 = v4472;

    // 0x1427a8836: mov qword ptr [rdi + r10], rcx
    *(uint64_t*)0x7fff001fecb0 = v4658;

    // 0x1427a8844: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t425;
    *(uint8_t*)0x7fff001fee06 = t426;
    *(uint8_t*)0x7fff001fee05 = t427;
    *(uint8_t*)0x7fff001fee04 = t428;
    *(uint8_t*)0x7fff001fee03 = t429;
    *(uint8_t*)0x7fff001fee02 = t430;
    *(uint8_t*)0x7fff001fee01 = t431;
    *(uint64_t*)0x7fff001fee00 = v4568;

    // 0x1427a8855: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
    *(uint64_t*)0x7fff001fed80 = v4704;

    // 0x1427a8860: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t439;
    *(uint8_t*)0x7fff001fee2a = t439;

    // 0x1427a8890: mov ecx, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x1427a88a8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v4805;

    // 0x1427a88b2: mov dword ptr [rbp - 0x118], edx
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
    *(uint64_t*)0x7fff001fec60 = v4911;

    // 0x1427a89d2: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = 0x14;
    *(uint8_t*)0x7fff001fec26 = 0x21;
    *(uint8_t*)0x7fff001fec25 = 0x52;
    *(uint8_t*)0x7fff001fec24 = 0xbe;
    *(uint8_t*)0x7fff001fec23 = 0x66;
    *(uint8_t*)0x7fff001fec22 = 0x2f;
    *(uint8_t*)0x7fff001fec21 = 0x92;
    *(uint64_t*)0x7fff001fec20 = v5121;

    // 0x1427a89e8: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0xc6;
    *(uint8_t*)0x7fff001fec1e = 0xe9;
    *(uint8_t*)0x7fff001fec1d = 0xe;
    *(uint8_t*)0x7fff001fec1c = 0x92;
    *(uint8_t*)0x7fff001fec1b = 0xa5;
    *(uint8_t*)0x7fff001fec1a = 0xb0;
    *(uint8_t*)0x7fff001fec19 = 0x77;
    *(uint64_t*)0x7fff001fec18 = v5148;

    // 0x1427a89f3: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0xff;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0xff;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0xff;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xff;
    *(uint64_t*)0x7fff001fec10 = v5167;

    // 0x1427a89fa: mov qword ptr [rdi + r9], rdx
    *(uint64_t*)0x7fff001fecb0 = v4984;

    // 0x1427a8a16: movdqu xmmword ptr [rdx + rbx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0xc6;
    *(uint8_t*)0x7fff001fecb6 = 0xe9;
    *(uint8_t*)0x7fff001fecb5 = 0xe;
    *(uint8_t*)0x7fff001fecb4 = 0x92;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffc6e90e92a5b077f2;

    // 0x1427a8a7c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc4629d04aac6ac9;

    // 0x1427a8a90: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xc4629d04aac6aca;

    // 0x1427a8aa1: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fecb3 = 0xa2;
    *(uint8_t*)0x7fff001fecb2 = 0x50;
    *(uint8_t*)0x7fff001fecb1 = 0x87;
    *(uint32_t*)0x7fff001fecb0 = 0xa2508776;

    // 0x1427a8b56: mov qword ptr [rbp - 0xd8], rcx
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
    *(uint64_t*)0x7fff001fec68 = v5935;

    // 0x1427a8d3d: mov qword ptr [rbp - 0x1c0], rdx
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
    *(uint64_t*)0x7fff001fee18 = v6518;

    // 0x1427a8f3f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6704;

    // 0x1427a8f99: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf2621089b67f7a95;

    // 0x1427a8fd2: mov qword ptr [rbp - 0x28], r11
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
    *(uint64_t*)0x7fff001fee10 = v7481;

    // 0x1427a9270: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7700;

    // 0x1427a9288: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x657f52dbf8b6b849;

    // 0x1427a9292: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v7741;

    // 0x1427a92d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf6fb0b5cc3cd498d;

    // 0x1427a92ed: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7760;

    // 0x1427a932c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2a4663f892e5f9e5;

    // 0x1427a9336: mov dword ptr [rbp - 0x104], r10d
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
    *(uint64_t*)0x7fff001fed60 = v8116;

    // 0x1427a93c4: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v8138;

    // 0x1427a93fb: mov qword ptr [rbp - 0x1a8], r14
    *(uint64_t*)0x7fff001fec88 = v8209;

    // 0x1427a94a7: mov qword ptr [rbp - 0x1b0], r14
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
    *(uint8_t*)0x7fff001feddf = t480;
    *(uint8_t*)0x7fff001fedde = t481;
    *(uint8_t*)0x7fff001feddd = t482;
    *(uint8_t*)0x7fff001feddc = t483;
    *(uint8_t*)0x7fff001feddb = t484;
    *(uint8_t*)0x7fff001fedda = t485;
    *(uint8_t*)0x7fff001fedd9 = t486;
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
    *(bytes<0>*)<sym> = t487;

    // 0x1427a952e: and r15d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x1427a9531: mov r8d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1427a9534: and r8d, 0x10cc45
    *(bytes<0>*)<sym> = t489;

    // 0x1427a953b: add r8d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1427a953e: lea eax, [rdx + 0x30cc45]
    *(bytes<0>*)<sym> = t491;

    // 0x1427a9544: and eax, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1427a9546: neg r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1427a9549: lea r9d, [rdx + r8]
    *(bytes<0>*)<sym> = t494;

    // 0x1427a954d: add r9d, 0x30cc45
    *(bytes<0>*)<sym> = t495;

    // 0x1427a9554: and r9d, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1427a955e: mov r10d, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x1427a9561: and r10d, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1427a956b: and r11d, 0x36d1cb
    *(bytes<0>*)<sym> = t499;

    // 0x1427a9574: cmp r9d, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1427a957a: cmp eax, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x1427a957d: adc r8d, 0x3b68e5
    *(bytes<0>*)<sym> = t502;

    // 0x1427a9587: sub eax, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x1427a958a: sub eax, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1427a959a: and esi, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1427a95aa: and eax, 0xd43f1
    *(bytes<0>*)<sym> = t506;

    // 0x1427a95b4: and r8d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1427a95b9: cmp esi, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1427a95bf: add r11d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1427a95c2: neg r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1427a95c7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t511;

    // 0x1427a95d2: and esi, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x1427a95d4: or esi, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1427a95d6: add esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1427a95d8: cmp r8d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1427a95db: adc r15d, 0
    *(bytes<0>*)<sym> = t516;

    // 0x1427a95df: sub r15d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1427a95e2: add r15d, 0xea1f8
    *(bytes<0>*)<sym> = t518;

    // 0x1427a95fd: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t519;
    *(uint8_t*)0x7fff001fec96 = t520;
    *(uint8_t*)0x7fff001fec95 = t521;
    *(uint8_t*)0x7fff001fec94 = t522;
    *(uint8_t*)0x7fff001fec93 = t523;
    *(uint8_t*)0x7fff001fec92 = t524;
    *(uint8_t*)0x7fff001fec91 = t525;
    *(uint64_t*)0x7fff001fec90 = v9051;

    // 0x1427a9655: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t526;
    *(uint8_t*)0x7fff001fedde = t527;
    *(uint8_t*)0x7fff001feddd = t528;
    *(uint8_t*)0x7fff001feddc = t529;
    *(uint8_t*)0x7fff001feddb = t530;
    *(uint8_t*)0x7fff001fedda = t531;
    *(uint8_t*)0x7fff001fedd9 = t532;
    *(uint64_t*)0x7fff001fedd8 = v9189;

    // 0x1427a9693: movzx r8d, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x1427a96a5: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v9278;

    // 0x1427a96cd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9344;

    // 0x1427a971d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9424;

    // 0x1427a972e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t535;
    *(uint8_t*)0x7fff001fed6e = t536;
    *(uint8_t*)0x7fff001fed6d = t537;
    *(uint8_t*)0x7fff001fed6c = t538;
    *(uint8_t*)0x7fff001fed6b = t539;
    *(uint8_t*)0x7fff001fed6a = t540;
    *(uint8_t*)0x7fff001fed69 = t541;
    *(uint64_t*)0x7fff001fed68 = v9448;

    // 0x1427a9742: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9471;

    // 0x1427a97c5: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v9707;

    // 0x1427a9804: or ebx, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x1427a9807: cmp rsi, rdx
    *(bytes<0>*)<sym> = t543;

    // 0x1427a980a: adc r14d, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x1427a9810: cmp rsi, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x1427a9813: sbb r14d, ebx
    *(bytes<0>*)<sym> = t546;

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
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xb0;
    *(uint64_t*)0x7fff001ff008 = v9965;

    // 0x1427a98aa: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9916: or ebx, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x1427a9919: cmp rax, rdx
    *(bytes<0>*)<sym> = t548;

    // 0x1427a991c: adc esi, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x1427a9922: cmp rax, r9
    *(bytes<0>*)<sym> = t550;

    // 0x1427a9925: sbb esi, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1427a9934: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v10131;

    // 0x1427a9946: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10274;

    // 0x1427a995e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v10303;

    // 0x1427a9967: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10322;

    // 0x1427a997d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10357;

    // 0x1427a999e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffd08776;

    // 0x1427a99ab: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427a99e8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffa4a8a;

    // 0x1427a99ef: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3a4a8a;

    // 0x1427a99ff: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9a6c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v10729;

    // 0x1427a9ba0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t566;
    *(uint8_t*)0x7fff001feda6 = t567;
    *(uint8_t*)0x7fff001feda5 = t568;
    *(uint8_t*)0x7fff001feda4 = t569;
    *(uint8_t*)0x7fff001feda3 = t570;
    *(uint8_t*)0x7fff001feda2 = t571;
    *(uint8_t*)0x7fff001feda1 = t572;
    *(uint64_t*)0x7fff001feda0 = v11147;

    // 0x1427a9bc3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t573;
    *(uint8_t*)0x7fff001fedce = t574;
    *(uint8_t*)0x7fff001fedcd = t575;
    *(uint8_t*)0x7fff001fedcc = t576;
    *(uint8_t*)0x7fff001fedcb = t577;
    *(uint8_t*)0x7fff001fedca = t578;
    *(uint8_t*)0x7fff001fedc9 = t579;
    *(uint64_t*)0x7fff001fedc8 = v11184;

    // 0x1427a9be0: mov r15d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t580;

    // 0x1427a9c19: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t581;
    *(uint8_t*)0x7fff001fed9e = t582;
    *(uint8_t*)0x7fff001fed9d = t583;
    *(uint8_t*)0x7fff001fed9c = t584;
    *(uint8_t*)0x7fff001fed9b = t585;
    *(uint8_t*)0x7fff001fed9a = t586;
    *(uint8_t*)0x7fff001fed99 = t587;
    *(uint64_t*)0x7fff001fed98 = v11294;

    // 0x1427a9c88: xor esi, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1427a9c8a: imul eax, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1427a9c8d: xor r10d, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x1427a9c90: imul edx, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1427a9c94: xor edx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1427a9c96: movzx ecx, r9b
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1427a9ca6: sub eax, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1427a9ca8: add eax, 0xed36a0e
    *(bytes<0>*)<sym> = t596;

    // 0x1427a9cb0: xor edx, 0x40de35f2
    *(bytes<0>*)<sym> = t597;

    // 0x1427a9cb6: sub edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x1427a9cb8: add edx, 0x7591d7ff
    *(bytes<0>*)<sym> = t599;

    // 0x1427a9cc1: add eax, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1427a9cc3: add edx, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1427a9d06: mov edi, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x1427a9da7: mov ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t448;

    // 0x1427a9ddd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11876;

    // 0x1427a9df5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t603;
    *(uint8_t*)0x7fff001fed36 = t604;
    *(uint8_t*)0x7fff001fed35 = t605;
    *(uint8_t*)0x7fff001fed34 = t606;
    *(uint8_t*)0x7fff001fed33 = t607;
    *(uint8_t*)0x7fff001fed32 = t608;
    *(uint8_t*)0x7fff001fed31 = t609;
    *(uint64_t*)0x7fff001fed30 = v11907;

    // 0x1427a9e56: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9e5d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x776b98a0;

    // 0x1427a9e8a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v12120;

    // 0x1427a9e97: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9ea2: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427a9ead: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x6c80e9dd;

    // 0x1427a9ebe: mov qword ptr [r9], rdi
    *(uint64_t*)0x7fff001fee40 = v12207;

    // 0x1427a9ec8: mov qword ptr [r9 + 8], rdi
    *(uint64_t*)0x7fff001fee48 = v12220;

    // 0x1427a9ed0: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t610;
    *(uint8_t*)0x7fff001fee76 = t611;
    *(uint8_t*)0x7fff001fee75 = t612;
    *(uint8_t*)0x7fff001fee74 = t613;
    *(uint8_t*)0x7fff001fee73 = t614;
    *(uint8_t*)0x7fff001fee72 = t615;
    *(uint8_t*)0x7fff001fee71 = t616;
    *(uint64_t*)0x7fff001fee70 = v12233;

    // 0x1427a9edb: mov qword ptr [r9 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v12246;

    // 0x1427a9ee6: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t617;
    *(uint8_t*)0x7fff001fee96 = t618;
    *(uint8_t*)0x7fff001fee95 = t619;
    *(uint8_t*)0x7fff001fee94 = t620;
    *(uint8_t*)0x7fff001fee93 = t621;
    *(uint8_t*)0x7fff001fee92 = t622;
    *(uint8_t*)0x7fff001fee91 = t623;
    *(uint64_t*)0x7fff001fee90 = v12259;

    // 0x1427a9eee: mov qword ptr [r9 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v12272;

    // 0x1427a9ef9: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t624;
    *(uint8_t*)0x7fff001fef2e = t625;
    *(uint8_t*)0x7fff001fef2d = t626;
    *(uint8_t*)0x7fff001fef2c = t627;
    *(uint8_t*)0x7fff001fef2b = t628;
    *(uint8_t*)0x7fff001fef2a = t629;
    *(uint8_t*)0x7fff001fef29 = t630;
    *(uint64_t*)0x7fff001fef28 = v12285;

    // 0x1427a9f00: mov qword ptr [r9 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v11031;

    // 0x1427a9f0e: mov qword ptr [r9 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t631;
    *(uint8_t*)0x7fff001fef3e = t632;
    *(uint8_t*)0x7fff001fef3d = t633;
    *(uint8_t*)0x7fff001fef3c = t634;
    *(uint8_t*)0x7fff001fef3b = t635;
    *(uint8_t*)0x7fff001fef3a = t636;
    *(uint8_t*)0x7fff001fef39 = t637;
    *(uint64_t*)0x7fff001fef38 = v12309;

    // 0x1427a9f19: mov qword ptr [r9 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t638;
    *(uint8_t*)0x7fff001fef46 = t639;
    *(uint8_t*)0x7fff001fef45 = t640;
    *(uint8_t*)0x7fff001fef44 = t641;
    *(uint8_t*)0x7fff001fef43 = t642;
    *(uint8_t*)0x7fff001fef42 = t643;
    *(uint8_t*)0x7fff001fef41 = t644;
    *(uint64_t*)0x7fff001fef40 = v12322;

    // 0x1427a9f20: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t645;
    *(uint8_t*)0x7fff001fef66 = t646;
    *(uint8_t*)0x7fff001fef65 = t647;
    *(uint8_t*)0x7fff001fef64 = t648;
    *(uint8_t*)0x7fff001fef63 = t649;
    *(uint8_t*)0x7fff001fef62 = t650;
    *(uint8_t*)0x7fff001fef61 = t651;
    *(uint64_t*)0x7fff001fef60 = v11270;

    // 0x1427a9f2e: mov qword ptr [r9 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t652;
    *(uint8_t*)0x7fff001fef96 = t653;
    *(uint8_t*)0x7fff001fef95 = t654;
    *(uint8_t*)0x7fff001fef94 = t655;
    *(uint8_t*)0x7fff001fef93 = t656;
    *(uint8_t*)0x7fff001fef92 = t657;
    *(uint8_t*)0x7fff001fef91 = t658;
    *(uint64_t*)0x7fff001fef90 = v12346;

    // 0x1427a9f35: mov qword ptr [r9 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t659;
    *(uint8_t*)0x7fff001fef9e = t660;
    *(uint8_t*)0x7fff001fef9d = t661;
    *(uint8_t*)0x7fff001fef9c = t662;
    *(uint8_t*)0x7fff001fef9b = t663;
    *(uint8_t*)0x7fff001fef9a = t664;
    *(uint8_t*)0x7fff001fef99 = t665;
    *(uint64_t*)0x7fff001fef98 = v11680;

    // 0x1427a9f40: mov qword ptr [r9 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v12370;

    // 0x1427a9f47: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11895;

    // 0x1427a9f85: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v12463;

    // 0x1427a9faa: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v12490;

    // 0x1427aa07b: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v12766;

    // 0x1427aa0fd: mov qword ptr [r15 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v12905;

    // 0x1403ed91d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed921;

    // 0x1401bb07d: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v13104;

    // 0x1401bb07e: push rdi
    *(uint8_t*)0x7fff001fefef = t666;
    *(uint8_t*)0x7fff001fefee = t667;
    *(uint8_t*)0x7fff001fefed = t668;
    *(uint8_t*)0x7fff001fefec = t669;
    *(uint8_t*)0x7fff001fefeb = t670;
    *(uint8_t*)0x7fff001fefea = t671;
    *(uint8_t*)0x7fff001fefe9 = t672;
    *(uint64_t*)0x7fff001fefe8 = v13136;

    // 0x1401bb07f: push rbp
    *(uint8_t*)0x7fff001fefe7 = t673;
    *(uint8_t*)0x7fff001fefe6 = t674;
    *(uint8_t*)0x7fff001fefe5 = t675;
    *(uint8_t*)0x7fff001fefe4 = t676;
    *(uint8_t*)0x7fff001fefe3 = t677;
    *(uint8_t*)0x7fff001fefe2 = t678;
    *(uint8_t*)0x7fff001fefe1 = t679;
    *(uint64_t*)0x7fff001fefe0 = v13126;

    // 0x1401bb080: push rbx
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v13134;

    // 0x1401bb203: test ebp, ebp
    *(bytes<0>*)<sym> = 0x5b3bfeba;

    // 0x1401bb210: cmp eax, 0x9009e5b1
    *(bytes<0>*)<sym> = 0x34bcefc9;

    // 0x1403ed929: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed92e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v13306;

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
    *(uint8_t*)0x7fff001fee77 = t687;
    *(uint8_t*)0x7fff001fee76 = t688;
    *(uint8_t*)0x7fff001fee75 = t689;
    *(uint8_t*)0x7fff001fee74 = t690;
    *(uint8_t*)0x7fff001fee73 = t691;
    *(uint8_t*)0x7fff001fee72 = t692;
    *(uint8_t*)0x7fff001fee71 = t693;
    *(uint64_t*)0x7fff001fee70 = v13090;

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
    *(uint64_t*)0x7fff001fee88 = v13094;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t694;
    *(uint8_t*)0x7fff001fee96 = t695;
    *(uint8_t*)0x7fff001fee95 = t696;
    *(uint8_t*)0x7fff001fee94 = t697;
    *(uint8_t*)0x7fff001fee93 = t698;
    *(uint8_t*)0x7fff001fee92 = t699;
    *(uint8_t*)0x7fff001fee91 = t700;
    *(uint64_t*)0x7fff001fee90 = v13096;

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
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13353;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13329;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13565;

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
    *(uint64_t*)0x7fff001fee30 = v13579;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13613;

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
    *(uint64_t*)0x7fff001fee28 = v13626;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v13344;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v13688;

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
    *(uint8_t*)0x7fff001fef2f = t708;
    *(uint8_t*)0x7fff001fef2e = t709;
    *(uint8_t*)0x7fff001fef2d = t710;
    *(uint8_t*)0x7fff001fef2c = t711;
    *(uint8_t*)0x7fff001fef2b = t712;
    *(uint8_t*)0x7fff001fef2a = t713;
    *(uint8_t*)0x7fff001fef29 = t714;
    *(uint64_t*)0x7fff001fef28 = v13114;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v13704;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t715;
    *(uint8_t*)0x7fff001fef3e = t716;
    *(uint8_t*)0x7fff001fef3d = t717;
    *(uint8_t*)0x7fff001fef3c = t718;
    *(uint8_t*)0x7fff001fef3b = t719;
    *(uint8_t*)0x7fff001fef3a = t720;
    *(uint8_t*)0x7fff001fef39 = t721;
    *(uint64_t*)0x7fff001fef38 = v13118;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t722;
    *(uint8_t*)0x7fff001fef46 = t723;
    *(uint8_t*)0x7fff001fef45 = t724;
    *(uint8_t*)0x7fff001fef44 = t725;
    *(uint8_t*)0x7fff001fef43 = t726;
    *(uint8_t*)0x7fff001fef42 = t727;
    *(uint8_t*)0x7fff001fef41 = t728;
    *(uint64_t*)0x7fff001fef40 = v13120;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13122;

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
    *(uint8_t*)0x7fff001fef67 = t729;
    *(uint8_t*)0x7fff001fef66 = t730;
    *(uint8_t*)0x7fff001fef65 = t731;
    *(uint8_t*)0x7fff001fef64 = t732;
    *(uint8_t*)0x7fff001fef63 = t733;
    *(uint8_t*)0x7fff001fef62 = t734;
    *(uint8_t*)0x7fff001fef61 = t735;
    *(uint64_t*)0x7fff001fef60 = v13347;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x3;
    *(uint8_t*)0x7fff001fef6e = 0x49;
    *(uint8_t*)0x7fff001fef6d = 0xa4;
    *(uint8_t*)0x7fff001fef6c = 0x10;
    *(uint8_t*)0x7fff001fef6b = 0xc5;
    *(uint8_t*)0x7fff001fef6a = 0xc0;
    *(uint8_t*)0x7fff001fef69 = 0xb8;
    *(uint64_t*)0x7fff001fef68 = v13226;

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
    *(uint8_t*)0x7fff001fef97 = t736;
    *(uint8_t*)0x7fff001fef96 = t737;
    *(uint8_t*)0x7fff001fef95 = t738;
    *(uint8_t*)0x7fff001fef94 = t739;
    *(uint8_t*)0x7fff001fef93 = t740;
    *(uint8_t*)0x7fff001fef92 = t741;
    *(uint8_t*)0x7fff001fef91 = t742;
    *(uint64_t*)0x7fff001fef90 = v13701;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t743;
    *(uint8_t*)0x7fff001fef9e = t744;
    *(uint8_t*)0x7fff001fef9d = t745;
    *(uint8_t*)0x7fff001fef9c = t746;
    *(uint8_t*)0x7fff001fef9b = t747;
    *(uint8_t*)0x7fff001fef9a = t748;
    *(uint8_t*)0x7fff001fef99 = t749;
    *(uint64_t*)0x7fff001fef98 = v13350;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v13222;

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

    // 0x1403ed938: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13975;

    // 0x1419b9d02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14008;

    // 0x1419b9d13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14029;

    // 0x140afb9e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t729;
    *(uint8_t*)0x7fff001fee36 = t730;
    *(uint8_t*)0x7fff001fee35 = t731;
    *(uint8_t*)0x7fff001fee34 = t732;
    *(uint8_t*)0x7fff001fee33 = t733;
    *(uint8_t*)0x7fff001fee32 = t734;
    *(uint8_t*)0x7fff001fee31 = t735;
    *(uint64_t*)0x7fff001fee30 = v13347;

    // 0x140afb9f4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x14;
    *(uint8_t*)0x7fff001fed86 = 0x8b;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0xd4;
    *(uint8_t*)0x7fff001fed82 = 0xa7;
    *(uint8_t*)0x7fff001fed81 = 0xc7;
    *(uint64_t*)0x7fff001fed80 = v14090;

    // 0x140afba00: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v14103;

    // 0x140afba0c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v14116;

    // 0x140afba18: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t750;
    *(uint8_t*)0x7fff001fed26 = t751;
    *(uint8_t*)0x7fff001fed25 = t752;
    *(uint8_t*)0x7fff001fed24 = t753;
    *(uint8_t*)0x7fff001fed23 = t754;
    *(uint8_t*)0x7fff001fed22 = t755;
    *(uint8_t*)0x7fff001fed21 = t756;
    *(uint64_t*)0x7fff001fed20 = v14129;

    // 0x140afba48: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcb6973dd49d4f72c;

    // 0x140afba85: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x80;
    *(uint8_t*)0x7fff001fed46 = 0xb2;
    *(uint8_t*)0x7fff001fed45 = 0x96;
    *(uint8_t*)0x7fff001fed44 = 0xd6;
    *(uint8_t*)0x7fff001fed43 = 0x9e;
    *(uint8_t*)0x7fff001fed42 = 0xd7;
    *(uint8_t*)0x7fff001fed41 = 0x12;
    *(uint64_t*)0x7fff001fed40 = v14216;

    // 0x140afbaa1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t757;
    *(uint8_t*)0x7fff001fed4e = t758;
    *(uint8_t*)0x7fff001fed4d = t759;
    *(uint8_t*)0x7fff001fed4c = t760;
    *(uint8_t*)0x7fff001fed4b = t761;
    *(uint8_t*)0x7fff001fed4a = t762;
    *(uint8_t*)0x7fff001fed49 = t763;
    *(uint64_t*)0x7fff001fed48 = v14246;

    // 0x140afbab0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0xaf;
    *(uint8_t*)0x7fff001fed34 = 0xd7;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0x55;
    *(uint8_t*)0x7fff001fed31 = 0x8c;
    *(uint64_t*)0x7fff001fed30 = v14265;

    // 0x140afbabf: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v14284;

    // 0x140afbace: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t764;
    *(uint8_t*)0x7fff001fed3e = t765;
    *(uint8_t*)0x7fff001fed3d = t766;
    *(uint8_t*)0x7fff001fed3c = t767;
    *(uint8_t*)0x7fff001fed3b = t768;
    *(uint8_t*)0x7fff001fed3a = t769;
    *(uint8_t*)0x7fff001fed39 = t770;
    *(uint64_t*)0x7fff001fed38 = v14297;

    // 0x140afbadd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14310;

    // 0x140afbaee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14325;

    // 0x140afbbd2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14459;

    // 0x140afbbfc: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v14595;

    // 0x140afbc13: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v14626;

    // 0x140afbc31: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14656;

    // 0x140afbc42: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v14575;

    // 0x140afbc60: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v14624;

    // 0x140afbc67: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v14738;

    // 0x140afbc75: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v14144;

    // 0x140afbc99: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v14809;

    // 0x140afbcac: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v14428;

    // 0x140afbcb9: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v14830;

    // 0x140afbccb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14885;

    // 0x140afbcdc: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0xbc641a49;

    // 0x140afbce7: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v13971;

    // 0x140afbcf4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14381;

    // 0x140afbd42: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v15056;

    // 0x140afbd57: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd62: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbd74: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15126;

    // 0x140afbd85: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v15141;

    // 0x140afbd9a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v15156;

    // 0x140afbdb2: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140afbdcd: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdd7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15243;

    // 0x140afbdeb: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbdfe: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001ff087 = 0xd7;
    *(uint8_t*)0x7fff001ff086 = 0x70;
    *(uint8_t*)0x7fff001ff085 = 0xbe;
    *(uint8_t*)0x7fff001ff084 = 0x55;
    *(uint8_t*)0x7fff001ff083 = 0xc0;
    *(uint8_t*)0x7fff001ff082 = 0x6a;
    *(uint8_t*)0x7fff001ff081 = 0xab;
    *(uint64_t*)0x7fff001ff080 = v15294;

    // 0x140afbe21: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x79f7;

    // 0x140afbe44: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe53: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe62: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe6f: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe90: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbe96: test dword ptr [rbp - 0x78], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeb6: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbec3: cmp word ptr [rbp - 0x48], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbeee: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0xfcfba16c;

    // 0x140afbf23: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v15736;

    // 0x140afbf41: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v15766;

    // 0x140afbf6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x57;
    *(uint8_t*)0x7fff001fedee = 0x72;
    *(uint8_t*)0x7fff001feded = 0xd2;
    *(uint8_t*)0x7fff001fedec = 0xb4;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xd0;
    *(uint8_t*)0x7fff001fede9 = 0xd5;
    *(uint64_t*)0x7fff001fede8 = v15796;

    // 0x140afbfca: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfdf: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afbfed: cmp si, r10w
    *(bytes<0>*)<sym> = 0xdf5b;

    // 0x140afc00a: cmp r13w, si
    *(bytes<0>*)<sym> = 0xd600;

    // 0x140afc057: cmp word ptr [rbp - 8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc063: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc077: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc084: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc0a2: cmp dx, si
    *(bytes<0>*)<sym> = 0x9fbf;

    // 0x140afc0ad: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x1fbf;

    // 0x140afc0bf: cmp si, di
    *(bytes<0>*)<sym> = 0xf035;

    // 0x140afc0df: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x7ca8a7b;

    // 0x140afc110: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16504;

    // 0x140afc183: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc19e: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc1af: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0xb37;

    // 0x140afc1c7: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc209: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc214: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc226: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc232: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc255: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc262: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc26e: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x69c5;

    // 0x140afc28a: mov dword ptr [rbp - 0xbc], ebx
    *(uint8_t*)0x7fff001fed77 = 0xf4;
    *(uint8_t*)0x7fff001fed76 = 0xe2;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0x37;
    *(uint32_t*)0x7fff001fed74 = 0xf4e28b37;

    // 0x140afc2c4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v17205;

    // 0x140afc303: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17260;

    // 0x140afc363: cmp bx, ax
    *(bytes<0>*)<sym> = 0xe739;

    // 0x140afc36b: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc386: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x763;

    // 0x140afc39f: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xff7a;

    // 0x140afc3e1: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0xfc0f;

    // 0x140afc3ec: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x3f1;

    // 0x140afc3fd: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc409: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afc41f: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x7c00;

    // 0x140afc42d: cmp di, r11w
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x140afc441: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x1a0a;

    // 0x140afc45b: mov dword ptr [rax + rcx], esi
    *(uint8_t*)0x7fff001ff08b = 0xbc;
    *(uint8_t*)0x7fff001ff08a = 0x64;
    *(uint8_t*)0x7fff001ff089 = 0x1a;
    *(uint8_t*)0x7fff001ff088 = 0x49;
    *(uint32_t*)0x7fff001ff088 = 0xbc641a49;

    // 0x140afc4b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa6f07e80de16f9d8;

    // 0x140afc4bb: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v17944;

    // 0x140afc4f2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7b3269705bb338a0;

    // 0x140afc4f9: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v18013;

    // 0x140afc514: mov dword ptr [rax + rdx], ebx
    *(uint8_t*)0x7fff001ff08f = 0xfc;
    *(uint8_t*)0x7fff001ff08e = 0xfb;
    *(uint8_t*)0x7fff001ff08d = 0xa1;
    *(uint8_t*)0x7fff001ff08c = 0x6c;
    *(uint32_t*)0x7fff001ff08c = 0xfcfba16c;

    // 0x140afc53f: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v18089;

    // 0x140afc566: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18137;

    // 0x140afc57f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18168;

    // 0x140afc5e7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffc28900;

    // 0x140afc5f1: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xfffef000;

    // 0x140afc618: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x6d859d;

    // 0x140afc62c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xffed859d;

    // 0x140afc66c: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = 0xff63a4d440000000;

    // 0x140afc686: mov dword ptr [rax + r10], r13d
    *(uint8_t*)0x7fff001ff093 = 0x7;
    *(uint8_t*)0x7fff001ff092 = 0xca;
    *(uint8_t*)0x7fff001ff091 = 0x8a;
    *(uint8_t*)0x7fff001ff090 = 0x7b;
    *(uint32_t*)0x7fff001ff090 = 0x7ca8a7b;

    // 0x140afc68a: cmp rdi, r12
    *(bytes<0>*)<sym> = 0xff973e0000000000;

    // 0x140afc6aa: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe6f4e7;

    // 0x140afc6b8: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x66f4e7;

    // 0x140afc6ec: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18732;

    // 0x140afc763: mov dword ptr [rsi + rdi], ebx
    *(uint8_t*)0x7fff001ff097 = 0xf4;
    *(uint8_t*)0x7fff001ff096 = 0xe2;
    *(uint8_t*)0x7fff001ff095 = 0x8b;
    *(uint8_t*)0x7fff001ff094 = 0x37;
    *(uint32_t*)0x7fff001ff094 = 0xf4e28b37;

    // 0x140afc7af: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xfffef000;

    // 0x140afc7b6: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x8ba93;

    // 0x140afc7ef: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xde9ce;

    // 0x140afc7fe: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0xde9ce;

    // 0x140afc812: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfff9eb1f;

    // 0x140afc834: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v19191;

    // 0x140afc939: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x28;
    *(uint8_t*)0x7fff001fed96 = 0xc;
    *(uint8_t*)0x7fff001fed95 = 0xc;
    *(uint8_t*)0x7fff001fed94 = 0x32;
    *(uint8_t*)0x7fff001fed93 = 0x46;
    *(uint8_t*)0x7fff001fed92 = 0x29;
    *(uint8_t*)0x7fff001fed91 = 0x33;
    *(uint64_t*)0x7fff001fed90 = v19497;

    // 0x140afc991: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8e3feea08cd7383;

    // 0x140afc9d1: mov dword ptr [rcx + r11], ebx
    *(uint8_t*)0x7fff001ff09b = 0x4c;
    *(uint8_t*)0x7fff001ff09a = 0xfd;
    *(uint8_t*)0x7fff001ff099 = 0x9f;
    *(uint8_t*)0x7fff001ff098 = 0xa4;
    *(uint32_t*)0x7fff001ff098 = 0x4cfd9fa4;

    // 0x140afc9db: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v19673;

    // 0x140afca81: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v19865;

    // 0x140afcace: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a19c190e8dc6952;

    // 0x140afcb03: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20019;

    // 0x140afcb11: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v20048;

    // 0x140afcbfd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v20318;

    // 0x140afcc3f: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff0a3 = 0xf;
    *(uint8_t*)0x7fff001ff0a2 = 0x16;
    *(uint8_t*)0x7fff001ff0a1 = 0xb7;
    *(uint8_t*)0x7fff001ff0a0 = 0x93;
    *(uint8_t*)0x7fff001ff09f = 0x7a;
    *(uint8_t*)0x7fff001ff09e = 0x3d;
    *(uint8_t*)0x7fff001ff09d = 0x95;
    *(uint64_t*)0x7fff001ff09c = v19249;

    // 0x140afcc5a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x946b4bb59a5e27e7;

    // 0x140afcc6e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20440;

    // 0x140afcd6d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20744;

    // 0x140afcdce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1fc9d69cfb31dd18;

    // 0x140afce04: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v20918;

    // 0x140afce4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v21028;

    // 0x140afcea6: or qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v21117;

    // 0x140afceb5: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v21141;

    // 0x140afcebf: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21160;

    // 0x140afcfcd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x5a;
    *(uint8_t*)0x7fff001fed9a = 0x91;
    *(uint8_t*)0x7fff001fed99 = 0x93;
    *(uint64_t*)0x7fff001fed98 = v21615;

    // 0x140afcfe6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v21639;

    // 0x140afd02a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v21714;

    // 0x140afd077: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v21811;

    // 0x140afd0c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21898;

    // 0x140afd0db: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v21925;

    // 0x140afd0ec: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21958;

    // 0x140afd108: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22009;

    // 0x140afd12c: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v22052;

    // 0x140afd148: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22079;

    // 0x140afd1c1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x94;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x4c;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0xc4;
    *(uint64_t*)0x7fff001fee40 = v22237;

    // 0x140afd1c5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v22227;

    // 0x140afd1ef: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v22291;

    // 0x140afd221: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x32;
    *(uint8_t*)0x7fff001fee8e = 0x54;
    *(uint8_t*)0x7fff001fee8d = 0x1;
    *(uint8_t*)0x7fff001fee8c = 0x3b;
    *(uint8_t*)0x7fff001fee8b = 0xb4;
    *(uint8_t*)0x7fff001fee8a = 0x7a;
    *(uint8_t*)0x7fff001fee89 = 0x94;
    *(uint64_t*)0x7fff001fee88 = v22337;

    // 0x140afd249: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t771;
    *(uint8_t*)0x7fff001fee96 = t772;
    *(uint8_t*)0x7fff001fee95 = t773;
    *(uint8_t*)0x7fff001fee94 = t774;
    *(uint8_t*)0x7fff001fee93 = t775;
    *(uint8_t*)0x7fff001fee92 = t776;
    *(uint8_t*)0x7fff001fee91 = t777;
    *(uint64_t*)0x7fff001fee90 = v22368;

    // 0x140afd271: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t778;
    *(uint8_t*)0x7fff001fef2e = t779;
    *(uint8_t*)0x7fff001fef2d = t780;
    *(uint8_t*)0x7fff001fef2c = t781;
    *(uint8_t*)0x7fff001fef2b = t782;
    *(uint8_t*)0x7fff001fef2a = t783;
    *(uint8_t*)0x7fff001fef29 = t784;
    *(uint64_t*)0x7fff001fef28 = v22399;

    // 0x140afd2a2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x16;
    *(uint8_t*)0x7fff001fef36 = 0xfc;
    *(uint8_t*)0x7fff001fef35 = 0x52;
    *(uint8_t*)0x7fff001fef34 = 0x71;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0x84;
    *(uint8_t*)0x7fff001fef31 = 0x37;
    *(uint64_t*)0x7fff001fef30 = v22454;

    // 0x140afd2b5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v22477;

    // 0x140afd2e1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0x2d;
    *(uint8_t*)0x7fff001fefdd = 0xe8;
    *(uint8_t*)0x7fff001fefdc = 0xe1;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0x61;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v22528;

    // 0x140afd307: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xab;
    *(uint8_t*)0x7fff001fefe6 = 0x74;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x66;
    *(uint8_t*)0x7fff001fefe3 = 0x3d;
    *(uint8_t*)0x7fff001fefe2 = 0xec;
    *(uint8_t*)0x7fff001fefe1 = 0x1e;
    *(uint64_t*)0x7fff001fefe0 = v22567;

    // 0x140ef113e: push rbp
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v22668;

    // 0x140ef114d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x94;
    *(uint8_t*)0x7fff001fecde = 0xda;
    *(uint8_t*)0x7fff001fecdd = 0x7d;
    *(uint8_t*)0x7fff001fecdc = 0x1d;
    *(uint8_t*)0x7fff001fecdb = 0x4c;
    *(uint8_t*)0x7fff001fecda = 0x7b;
    *(uint8_t*)0x7fff001fecd9 = 0xc4;
    *(uint64_t*)0x7fff001fecd8 = v22695;

    // 0x140ef1159: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22708;

    // 0x140ef1165: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22721;

    // 0x140ef1195: cmp r8, rax
    *(bytes<0>*)<sym> = 0x158d2b2487c911d3;

    // 0x140ef119f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22764;

    // 0x140ef11b2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x158d2b2487c911d4;

    // 0x140ef11e1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x32;
    *(uint8_t*)0x7fff001fed4e = 0x54;
    *(uint8_t*)0x7fff001fed4d = 0x1;
    *(uint8_t*)0x7fff001fed4c = 0x3b;
    *(uint8_t*)0x7fff001fed4b = 0xb4;
    *(uint8_t*)0x7fff001fed4a = 0x7a;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v22832;

    // 0x140ef11f5: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v22235;

    // 0x140ef1201: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t792;
    *(uint8_t*)0x7fff001fec96 = t793;
    *(uint8_t*)0x7fff001fec95 = t794;
    *(uint8_t*)0x7fff001fec94 = t795;
    *(uint8_t*)0x7fff001fec93 = t796;
    *(uint8_t*)0x7fff001fec92 = t797;
    *(uint8_t*)0x7fff001fec91 = t798;
    *(uint64_t*)0x7fff001fec90 = v22878;

    // 0x140ef1210: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22891;

    // 0x140ef1227: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t799;
    *(uint8_t*)0x7fff001fec8e = t800;
    *(uint8_t*)0x7fff001fec8d = t801;
    *(uint8_t*)0x7fff001fec8c = t802;
    *(uint8_t*)0x7fff001fec8b = t803;
    *(uint8_t*)0x7fff001fec8a = t804;
    *(uint8_t*)0x7fff001fec89 = t805;
    *(uint64_t*)0x7fff001fec88 = v22906;

    // 0x140ef1236: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x16;
    *(uint8_t*)0x7fff001fedf6 = 0xfc;
    *(uint8_t*)0x7fff001fedf5 = 0x52;
    *(uint8_t*)0x7fff001fedf4 = 0x71;
    *(uint8_t*)0x7fff001fedf3 = 0xc7;
    *(uint8_t*)0x7fff001fedf2 = 0x84;
    *(uint8_t*)0x7fff001fedf1 = 0x37;
    *(uint64_t*)0x7fff001fedf0 = v22919;

    // 0x140ef1242: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t806;
    *(uint8_t*)0x7fff001fec6e = t807;
    *(uint8_t*)0x7fff001fec6d = t808;
    *(uint8_t*)0x7fff001fec6c = t809;
    *(uint8_t*)0x7fff001fec6b = t810;
    *(uint8_t*)0x7fff001fec6a = t811;
    *(uint8_t*)0x7fff001fec69 = t812;
    *(uint64_t*)0x7fff001fec68 = v22932;

    // 0x140ef1251: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t813;
    *(uint8_t*)0x7fff001fed5e = t814;
    *(uint8_t*)0x7fff001fed5d = t815;
    *(uint8_t*)0x7fff001fed5c = t816;
    *(uint8_t*)0x7fff001fed5b = t817;
    *(uint8_t*)0x7fff001fed5a = t818;
    *(uint8_t*)0x7fff001fed59 = t819;
    *(uint64_t*)0x7fff001fed58 = v22945;

    // 0x140ef1260: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t820;
    *(uint8_t*)0x7fff001fecf6 = t821;
    *(uint8_t*)0x7fff001fecf5 = t822;
    *(uint8_t*)0x7fff001fecf4 = t823;
    *(uint8_t*)0x7fff001fecf3 = t824;
    *(uint8_t*)0x7fff001fecf2 = t825;
    *(uint8_t*)0x7fff001fecf1 = t826;
    *(uint64_t*)0x7fff001fecf0 = v22958;

    // 0x140ef126f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t827;
    *(uint8_t*)0x7fff001fed16 = t828;
    *(uint8_t*)0x7fff001fed15 = t829;
    *(uint8_t*)0x7fff001fed14 = t830;
    *(uint8_t*)0x7fff001fed13 = t831;
    *(uint8_t*)0x7fff001fed12 = t832;
    *(uint8_t*)0x7fff001fed11 = t833;
    *(uint64_t*)0x7fff001fed10 = v22971;

    // 0x140ef127e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22984;

    // 0x140ef128f: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22891;

    // 0x140ef12b6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xfc;
    *(uint64_t*)0x7fff001fedb0 = v23034;

    // 0x140ef12d7: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v22734;

    // 0x140ef12f6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v23132;

    // 0x140ef1325: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23028;

    // 0x140ef1335: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v22904;

    // 0x140ef133f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22849;

    // 0x140ef1358: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23267;

    // 0x140ef13a1: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v23357;

    // 0x140ef13c0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23374;

    // 0x140ef13dd: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xd97779fb16beba58;

    // 0x140ef13e7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23417;

    // 0x140ef1416: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23466;

    // 0x140ef1432: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v23508;

    // 0x140ef1443: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x91;
    *(uint8_t*)0x7fff001fede6 = 0x2d;
    *(uint8_t*)0x7fff001fede5 = 0xe8;
    *(uint8_t*)0x7fff001fede4 = 0xe1;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0x61;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v22736;

    // 0x140ef147d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v23590;

    // 0x140ef14b2: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23657;

    // 0x140ef14b9: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x140ef14c1: cmp al, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ef14ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x5a;
    *(uint8_t*)0x7fff001fed1a = 0x91;
    *(uint8_t*)0x7fff001fed19 = 0x93;
    *(uint64_t*)0x7fff001fed18 = v23736;

    // 0x140ef14f8: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x2d;
    *(uint32_t*)0x7fff001fee28 = 0x2d48;

    // 0x140ef1505: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x5a;
    *(uint32_t*)0x7fff001fedd0 = 0x5a91;

    // 0x140ef1512: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x10202;

    // 0x140ef151a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffffa919;

    // 0x140ef156c: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffff73c7;

    // 0x140ef15c6: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x5c2;

    // 0x140ef15ce: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x1a2e5;

    // 0x140ef162c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x140ef1638: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x38;
```
