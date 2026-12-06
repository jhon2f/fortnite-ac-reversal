# Devirtualized pseudocode — chain driver_14045193c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045193c` |
| seed | `0xa9f119220b3425cb` |
| insns_emulated | `3907` |
| expected_insns | `1241` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b363203f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1179 |
| raw mem_writes | 6400 |
| stmts after lifting | 2455 |
| constant-only writes before fold | 1467 |
| constant-only writes after fold  | 1467 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 871 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032bb38
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3632041
```

## CSE common sub-expressions

```
    t1 = (v2820 * v2792)
    t2 = (v2792 * v2885)
    t3 = (v2938 + v3183)
    t4 = (v2938 + v3223)
    t5 = (v4092 * v4077)
    t6 = zext<?>(v4100)
    t7 = zext<?>(v4103)
    t8 = zext<?>(v4111)
    t9 = zext<?>(v4114)
   t10 = (v4131 >> 0x16)
   t11 = zext<?>(v4153)
   t12 = zext<?>(v4167)
   t13 = zext<?>(v4200)
   t14 = (v4201 << 0x16)
   t15 = (v4205 | v4115)
   t16 = zext<?>(v4219)
   t17 = (v4234 >> 0x2c)
   t18 = zext<?>(v4303)
   t19 = (v4312 << 0x2c)
   t20 = (v4212 & v4327)
   t21 = (v4329 | v4320)
   t22 = (v4345 - v4336)
   t23 = (v4361 - v4336)
   t24 = (v4658 - v4628)
   t25 = (v4662 - v4654)
   t26 = (v5665 ^ v5661)
   t27 = (v5667 * v5661)
   t28 = (v5678 >> 0x3c)
   t29 = (v5687 >> 0x20)
   t30 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t31 = (v5696 ^ v5674)
   t32 = (v5723 * v5661)
   t33 = (v5736 ^ v5734)
   t34 = (v5738 * v5734)
   t35 = (v5749 >> 0x3c)
   t36 = (v5758 >> 0x20)
   t37 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t38 = (v5767 ^ v5745)
   t39 = (v5774 * v5734)
   t40 = (v5730 ^ v5781)
   t41 = (v5792 ^ v5785)
   t42 = (v5803 ^ v5801)
   t43 = (v5805 * v5801)
   t44 = (v5816 >> 0x3c)
   t45 = (v5825 >> 0x20)
   t46 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t47 = (v5834 ^ v5812)
   t48 = (v5841 * v5801)
   t49 = (v5848 ^ v5781)
   t50 = (v5859 ^ v5852)
   t51 = (v5861 | v5794)
   t52 = concat(0x0, ((v5884 == 1) ? 0x1 : 0x0))
   t53 = (v5901 ^ v5899)
   t54 = (v5903 * v5899)
   t55 = (v5914 >> 0x3c)
   t56 = (v5923 >> 0x20)
   t57 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
   t58 = (v5932 ^ v5910)
   t59 = (v5939 * v5899)
   t60 = (v5946 ^ v5781)
   t61 = (v5957 ^ v5950)
   t62 = concat(0x0, ((v5964 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5981)
   t64 = (v6075 * v5996)
   t65 = (v6293 - v6087)
   t66 = (v6477 - v6087)
   t67 = (v6484 - v6316)
   t68 = (v6500 + v6492)
   t69 = (v6087 + v6514)
   t70 = (v6516 + v6518)
   t71 = (v6518 + v6087)
   t72 = (v6536 - v6528)
   t73 = (v6671 - v6087)
   t74 = (v6689 - v6316)
   t75 = (v6721 + v6713)
   t76 = (v6798 - v6087)
   t77 = (v6800 - v6316)
   t78 = (v6852 + v6844)
   t79 = (v6902 * v6909)
   t80 = (v6915 * v6911)
   t81 = (v6923 * v6911)
   t82 = (v6934 - v6909)
   t83 = (v6936 + v6889)
   t84 = (v6952 + v6944)
   t85 = (v6917 + v6909)
   t86 = (v6954 + v6930)
   t87 = (v6962 + v6980)
   t88 = (v6930 - v6980)
   t89 = (v7000 * v6909)
   t90 = (v7002 + v6992)
   t91 = (v7131 - v7133)
   t92 = (v7209 | v5879)
   t93 = concat(0x0, ((v7216 == 0) ? 0x1 : 0x0))
   t94 = zext<?>(v7220)
   t95 = (v7221 | v7177)
   t96 = (v7228 * v7135)
   t97 = (v7235 + v7133)
   t98 = (v7271 * v7251)
   t99 = (v7283 * v6896)
  t100 = (v7263 + v7291)
  t101 = -(v7291)
  t102 = (v7311 + v7295)
  t103 = (v7908 * v7916)
  t104 = (v7924 - v7918)
  t105 = (v7946 - v7918)
  t106 = (v7948 - v7940)
  t107 = (v7499 + v7918)
  t108 = (v8098 - v7918)
  t109 = (v8106 - v7918)
  t110 = (v8114 + v7940)
  t111 = (v8122 - v7940)
  t112 = (v8130 - v7940)
  t113 = (v8208 + v8200)
  t114 = zext<?>(v8278)
  t115 = zext<?>(v8281)
  t116 = concat(0x0, ((v8298 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v8308)
  t118 = zext<?>(v8317)
  t119 = (v8328 << 0x16)
  t120 = (v8282 | v8330)
  t121 = concat(0x0, ((v8356 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v8360)
  t123 = zext<?>(v8368)
  t124 = concat(0x0, ((v8383 == 0) ? 0x1 : 0x0))
  t125 = zext<?>(v8387)
  t126 = zext<?>(v8397)
  t127 = zext<?>(v8406)
  t128 = (v8337 & v8414)
  t129 = (v8407 << 0x2c)
  t130 = (v8416 | v8423)
  t131 = (v8437 * v8430)
  t132 = (v8443 * v8430)
  t133 = (v8449 + v8445)
  t134 = (v8493 + v8473)
  t135 = (v8501 * v7916)
  t136 = (v8473 + v8513)
  t137 = (v8515 - v8509)
  t138 = (v8531 * v8513)
  t139 = (v8537 * v8513)
  t140 = (v8533 + v8473)
  t141 = (v8539 + v8473)
  t142 = (v8465 + v8525)
  t143 = (v8543 - v8525)
  t144 = (v8551 - v8525)
  t145 = (v8559 + v8527)
  t146 = (v8567 - v8527)
  t147 = (v8575 - v8527)
  t148 = (v8805 * v7916)
  t149 = -(v8813)
  t150 = (v8825 + v8817)
  t151 = (v8817 - v8835)
  t152 = (v8847 + v8839)
  t153 = (v8869 + v8861)
  t154 = (v8891 + v8883)
  t155 = (v8913 + v8905)
  t156 = (v8927 + v8813)
  t157 = (v8935 + v8835)
  t158 = (v8983 + v8975)
  t159 = (v8985 + v6868)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v2792)
  t245 = extract<55:48>(v2792)
  t246 = extract<47:40>(v2792)
  t247 = extract<39:32>(v2792)
  t248 = extract<31:24>(v2792)
  t249 = extract<23:16>(v2792)
  t250 = extract<15:8>(v2792)
  t251 = extract<63:56>(v2870)
  t252 = extract<55:48>(v2870)
  t253 = extract<47:40>(v2870)
  t254 = extract<39:32>(v2870)
  t255 = extract<31:24>(v2870)
  t256 = extract<23:16>(v2870)
  t257 = extract<15:8>(v2870)
  t258 = extract<63:56>(v3967)
  t259 = extract<55:48>(v3967)
  t260 = extract<47:40>(v3967)
  t261 = extract<39:32>(v3967)
  t262 = extract<31:24>(v3967)
  t263 = extract<23:16>(v3967)
  t264 = extract<15:8>(v3967)
  t265 = extract<63:56>(v3999)
  t266 = extract<55:48>(v3999)
  t267 = extract<47:40>(v3999)
  t268 = extract<39:32>(v3999)
  t269 = extract<31:24>(v3999)
  t270 = extract<23:16>(v3999)
  t271 = extract<15:8>(v3999)
  t272 = extract<63:56>(v4012)
  t273 = extract<55:48>(v4012)
  t274 = extract<47:40>(v4012)
  t275 = extract<39:32>(v4012)
  t276 = extract<31:24>(v4012)
  t277 = extract<23:16>(v4012)
  t278 = extract<15:8>(v4012)
  t279 = extract<63:56>(v4064)
  t280 = extract<55:48>(v4064)
  t281 = extract<47:40>(v4064)
  t282 = extract<39:32>(v4064)
  t283 = extract<31:24>(v4064)
  t284 = extract<23:16>(v4064)
  t285 = extract<15:8>(v4064)
  t286 = extract<63:56>(v4077)
  t287 = extract<55:48>(v4077)
  t288 = extract<47:40>(v4077)
  t289 = extract<39:32>(v4077)
  t290 = extract<31:24>(v4077)
  t291 = extract<23:16>(v4077)
  t292 = extract<15:8>(v4077)
  t293 = extract<31:0>(v4094)
  t294 = (v4100 & 0x3fffff)
  t295 = (v4111 & 0x3fffff)
  t296 = extract<63:56>(v4094)
  t297 = extract<55:48>(v4094)
  t298 = extract<47:40>(v4094)
  t299 = extract<39:32>(v4094)
  t300 = extract<31:24>(v4094)
  t301 = extract<23:16>(v4094)
  t302 = extract<15:8>(v4094)
  t303 = extract<31:0>(v4146)
  t304 = extract<63:56>(v4146)
  t305 = extract<55:48>(v4146)
  t306 = extract<47:40>(v4146)
  t307 = extract<39:32>(v4146)
  t308 = extract<31:24>(v4146)
  t309 = extract<23:16>(v4146)
  t310 = extract<15:8>(v4146)
  t311 = (v4153 & 0x3fffff)
  t312 = (v4200 & 0x3fffff)
  t313 = extract<63:56>(v4236)
  t314 = extract<55:48>(v4236)
  t315 = extract<47:40>(v4236)
  t316 = extract<39:32>(v4236)
  t317 = extract<31:24>(v4236)
  t318 = extract<23:16>(v4236)
  t319 = extract<15:8>(v4236)
  t320 = extract<31:0>(v4243)
  t321 = extract<63:56>(v5879)
  t322 = extract<55:48>(v5879)
  t323 = extract<47:40>(v5879)
  t324 = extract<39:32>(v5879)
  t325 = extract<31:24>(v5879)
  t326 = extract<23:16>(v5879)
  t327 = extract<15:8>(v5879)
  t328 = extract<63:56>(v5959)
  t329 = extract<55:48>(v5959)
  t330 = extract<47:40>(v5959)
  t331 = extract<39:32>(v5959)
  t332 = extract<31:24>(v5959)
  t333 = extract<23:16>(v5959)
  t334 = extract<15:8>(v5959)
  t335 = (extract<31:0>(v5979) & extract<31:0>(v5897))
  t336 = extract<63:56>(v5989)
  t337 = extract<55:48>(v5989)
  t338 = extract<47:40>(v5989)
  t339 = extract<39:32>(v5989)
  t340 = extract<31:24>(v5981)
  t341 = extract<23:16>(v5981)
  t342 = extract<15:8>(v5981)
  t343 = extract<63:56>(v6868)
  t344 = extract<55:48>(v6868)
  t345 = extract<47:40>(v6868)
  t346 = extract<39:32>(v6868)
  t347 = extract<31:24>(v6868)
  t348 = extract<23:16>(v6868)
  t349 = extract<15:8>(v6868)
  t350 = extract<63:56>(v7112)
  t351 = extract<55:48>(v7112)
  t352 = extract<47:40>(v7112)
  t353 = extract<39:32>(v7112)
  t354 = extract<31:24>(v7112)
  t355 = extract<23:16>(v7112)
  t356 = extract<15:8>(v7112)
  t357 = (0x1 & extract<31:0>(v7218))
  t358 = extract<63:56>(v7783)
  t359 = extract<55:48>(v7783)
  t360 = extract<47:40>(v7783)
  t361 = extract<39:32>(v7783)
  t362 = extract<31:24>(v7783)
  t363 = extract<23:16>(v7783)
  t364 = extract<15:8>(v7783)
  t365 = extract<63:56>(v7796)
  t366 = extract<55:48>(v7796)
  t367 = extract<47:40>(v7796)
  t368 = extract<39:32>(v7796)
  t369 = extract<31:24>(v7796)
  t370 = extract<23:16>(v7796)
  t371 = extract<15:8>(v7796)
  t372 = extract<63:56>(v7239)
  t373 = extract<55:48>(v7239)
  t374 = extract<47:40>(v7239)
  t375 = extract<39:32>(v7239)
  t376 = extract<31:24>(v7239)
  t377 = extract<23:16>(v7239)
  t378 = extract<15:8>(v7239)
  t379 = extract<63:56>(v7315)
  t380 = extract<55:48>(v7315)
  t381 = extract<47:40>(v7315)
  t382 = extract<39:32>(v7315)
  t383 = extract<31:24>(v7315)
  t384 = extract<23:16>(v7315)
  t385 = extract<15:8>(v7315)
  t386 = extract<63:56>(v7831)
  t387 = extract<55:48>(v7831)
  t388 = extract<47:40>(v7831)
  t389 = extract<39:32>(v7831)
  t390 = extract<31:24>(v7831)
  t391 = extract<23:16>(v7831)
  t392 = extract<15:8>(v7831)
  t393 = extract<63:56>(v8224)
  t394 = extract<55:48>(v8224)
  t395 = extract<47:40>(v8224)
  t396 = extract<39:32>(v8224)
  t397 = extract<31:24>(v8224)
  t398 = extract<23:16>(v8224)
  t399 = extract<15:8>(v8224)
  t400 = extract<31:0>((v8276 + v8274))
  t401 = (v8278 & 0x3fffff)
  t402 = (v8281 - 0x3fffe8)
  t403 = (extract<31:0>(v8306) + extract<31:0>(v8304))
  t404 = (0x3fffff + v8308)
  t405 = (v8308 & 0x3fffff)
  t406 = (extract<31:0>(v8358) & extract<31:0>(v8304))
  t407 = ~(v8317)
  t408 = (v8368 & 0x3fffff)
  t409 = (extract<31:0>(v8385) | v8360)
  t410 = (extract<31:0>(v8395) + v8387)
  t411 = (v8397 - 0x1)
  t412 = extract<63:56>(v8631)
  t413 = extract<55:48>(v8631)
  t414 = extract<47:40>(v8631)
  t415 = extract<39:32>(v8631)
  t416 = extract<31:24>(v8631)
  t417 = extract<23:16>(v8631)
  t418 = extract<15:8>(v8631)
  t419 = extract<7:0>(v9059)
  t420 = (0x2 * extract<7:0>(v9059))
  t421 = (0x3 * extract<7:0>(v9059))
  t422 = (0x4 * extract<7:0>(v9059))
  t423 = (0x5 * extract<7:0>(v9059))
  t424 = (0x6 * extract<7:0>(v9059))
  t425 = (0x7 * extract<7:0>(v9059))
  t426 = (0x8 * extract<7:0>(v9059))
  t427 = (0x9 * extract<7:0>(v9059))
  t428 = (0xa * extract<7:0>(v9059))
  t429 = (0xb * extract<7:0>(v9059))
  t430 = (0xc * extract<7:0>(v9059))
  t431 = (0xd * extract<7:0>(v9059))
  t432 = (0xe * extract<7:0>(v9059))
  t433 = (0xf * extract<7:0>(v9059))
  t434 = (0x10 * extract<7:0>(v9059))
  t435 = (0x11 * extract<7:0>(v9059))
  t436 = (0x12 * extract<7:0>(v9059))
  t437 = (0x13 * extract<7:0>(v9059))
  t438 = (0x14 * extract<7:0>(v9059))
  t439 = (0x15 * extract<7:0>(v9059))
  t440 = (0x16 * extract<7:0>(v9059))
  t441 = (0x17 * extract<7:0>(v9059))
  t442 = (0x18 * extract<7:0>(v9059))
  t443 = (0x19 * extract<7:0>(v9059))
  t444 = (0x1a * extract<7:0>(v9059))
  t445 = (0x1b * extract<7:0>(v9059))
  t446 = (0x1c * extract<7:0>(v9059))
  t447 = (0x1d * extract<7:0>(v9059))
  t448 = (0x1e * extract<7:0>(v9059))
  t449 = (0x1f * extract<7:0>(v9059))
  t450 = (0x20 * extract<7:0>(v9059))
  t451 = (0x21 * extract<7:0>(v9059))
  t452 = (0x22 * extract<7:0>(v9059))
  t453 = (0x23 * extract<7:0>(v9059))
  t454 = (0x24 * extract<7:0>(v9059))
  t455 = (0x25 * extract<7:0>(v9059))
  t456 = (0x26 * extract<7:0>(v9059))
  t457 = (0x27 * extract<7:0>(v9059))
  t458 = (0x28 * extract<7:0>(v9059))
  t459 = (0x29 * extract<7:0>(v9059))
  t460 = (0x2a * extract<7:0>(v9059))
  t461 = (0x2b * extract<7:0>(v9059))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411b8b84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420ce9d0: mov rbp, rsp
    rbp = v2770;

    // 0x1420ce9da: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x1420ce9e6: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1420cea18: mov rax, rcx
    rax = v2824;

    // 0x1420cea1b: mov r8, rcx
    r8 = v2824;

    // 0x1420cea1e: xor rax, rdx
    rax = v2828;

    // 0x1420cea25: mov rcx, rax
    rcx = v2841;

    // 0x1420cea2c: mov rsi, rax
    rsi = v2841;

    // 0x1420cea36: imul rdi, r14
    rdi = t1;

    // 0x1420cea4b: mov rbx, rsi
    rbx = v2887;

    // 0x1420cea58: mov rdi, r8
    rdi = v2832;

    // 0x1420cea5b: mov r9, r8
    r9 = v2832;

    // 0x1420cea5e: xor rdi, rsi
    rdi = v2896;

    // 0x1420cea65: mov rcx, rdi
    rcx = v2909;

    // 0x1420cea6c: mov r8, rdi
    r8 = v2909;

    // 0x1420cea76: imul r14, r11
    r14 = t2;

    // 0x1420cea9f: mov rdi, r9
    rdi = v2900;

    // 0x1420ceaa9: xor rdi, rdx
    rdi = v2973;

    // 0x1420ceab0: mov rcx, rdi
    rcx = v2995;

    // 0x1420ceab7: mov r8, rdi
    r8 = v2995;

    // 0x1420ceaf5: mov rdi, r9
    rdi = v2900;

    // 0x1420ceaf8: xor rdi, rsi
    rdi = v3089;

    // 0x1420ceaff: mov rcx, rdi
    rcx = v3100;

    // 0x1420ceb06: mov r8, rdi
    r8 = v3100;

    // 0x1420ceb3f: lea r15, [r14 + rax]
    r15 = t3;

    // 0x1420ceb47: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1420ceb6c: add r14, rcx
    r14 = t4;

    // 0x1420ceb6f: sub r14, r15
    r14 = v3225;

    // 0x1420ceb72: imul r14, rax
    r14 = v3233;

    // 0x1420cebab: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x1420cebaf: mov rdi, rdx
    rdi = v3302;

    // 0x1420cebb2: xor rdi, rsi
    rdi = v3300;

    // 0x1420cebb9: mov rcx, rdi
    rcx = v3313;

    // 0x1420cebc0: mov r8, rdi
    r8 = v3313;

    // 0x1420cebd1: mov r9, r8
    r9 = v3349;

    // 0x1420cebde: mov rdi, rdx
    rdi = v3302;

    // 0x1420cebe1: xor rdi, rsi
    rdi = v3355;

    // 0x1420cebe8: mov rcx, rdi
    rcx = v3366;

    // 0x1420cebef: mov r8, rdi
    r8 = v3366;

    // 0x1420cec1e: mov r8, rdx
    r8 = v3302;

    // 0x1420cec21: xor r8, rdi
    r8 = v3433;

    // 0x1420cec28: mov rcx, r8
    rcx = v3444;

    // 0x1420cec2f: mov rsi, r8
    rsi = v3444;

    // 0x1420cec43: mov r10, r9
    r10 = v3353;

    // 0x1420cec54: mov r8, rdx
    r8 = v3302;

    // 0x1420cec57: xor r8, rdi
    r8 = v3504;

    // 0x1420cec5e: mov rcx, r8
    rcx = v3515;

    // 0x1420cec65: mov r9, r8
    r9 = v3515;

    // 0x1420cecb0: mov r9, rdx
    r9 = v3302;

    // 0x1420cecb3: xor r9, r8
    r9 = v3611;

    // 0x1420cecba: mov rcx, r9
    rcx = v3622;

    // 0x1420cecc1: mov rdi, r9
    rdi = v3622;

    // 0x1420cecdc: mov r9, rdx
    r9 = v3302;

    // 0x1420cecdf: xor r9, r8
    r9 = v3662;

    // 0x1420cece6: mov rcx, r9
    rcx = v3673;

    // 0x1420ceced: mov r10, r9
    r10 = v3673;

    // 0x1420ced01: mov rbx, r10
    rbx = v3709;

    // 0x1420ced0e: mov r9, rdx
    r9 = v3302;

    // 0x1420ced11: xor r9, r8
    r9 = v3722;

    // 0x1420ced18: mov rcx, r9
    rcx = v3733;

    // 0x1420ced1f: mov r10, r9
    r10 = v3733;

    // 0x1420ced40: mov rax, rbx
    rax = v3720;

    // 0x1420ced54: or rdi, rcx
    rdi = v3764;

    // 0x1420ced64: xor rdx, rdi
    rdx = v3820;

    // 0x1420ced6b: mov rcx, rdx
    rcx = v3829;

    // 0x1420ced72: mov r9, rdx
    r9 = v3829;

    // 0x1420cedbb: or rcx, rdi
    rcx = v3940;

    // 0x1420cedc8: imul rsi, rcx
    rsi = v3949;

    // 0x1420cede2: imul rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1420cedf2: mov rax, qword ptr [rbp - 8]
    rax = v2870;

    // 0x1420cedf6: lea rcx, [r15 + rax]
    rcx = v3982;

    // 0x1420cedfa: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1420cee05: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1420cee11: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1420cee20: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1420cee2f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1420cee4a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1420cee59: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1420cee76: imul rsi, rdx
    rsi = t5;

    // 0x1420cee80: mov ecx, esi
    rcx = t6;

    // 0x1420cee82: and ecx, r15d
    rcx = t7;

    // 0x1420cee85: lea r8d, [rax + rsi]
    r8 = t8;

    // 0x1420cee89: and r8d, r15d
    r8 = t9;

    // 0x1420cee8c: mov rdx, rax
    rdx = v4090;

    // 0x1420cee93: mov r11, rsi
    r11 = v4094;

    // 0x1420cee96: mov r10, rsi
    r10 = v4094;

    // 0x1420ceea0: shr r11, 0x16
    r11 = t10;

    // 0x1420ceea4: mov edi, r11d
    rdi = t11;

    // 0x1420ceeae: and edi, r15d
    rdi = t12;

    // 0x1420ceebc: lea ecx, [rdx + r11]
    rcx = t13;

    // 0x1420ceec0: mov ebx, ecx
    rbx = t13;

    // 0x1420ceec2: shl rcx, 0x16
    rcx = t14;

    // 0x1420ceec6: or rcx, r8
    rcx = t15;

    // 0x1420ceec9: and ebx, r15d
    rbx = t16;

    // 0x1420ceed0: mov r8, r10
    r8 = v4133;

    // 0x1420ceed3: shr r8, 0x2c
    r8 = t17;

    // 0x1420ceed7: mov r10, r8
    r10 = v4236;

    // 0x1420ceefb: add eax, r10d
    rax = t18;

    // 0x1420ceefe: add edi, eax
    rdi = t18;

    // 0x1420cef00: shl rdi, 0x2c
    rdi = t19;

    // 0x1420cef0e: and rcx, rax
    rcx = t20;

    // 0x1420cef11: or rcx, rdi
    rcx = t21;

    // 0x1420cef1b: mov rax, r8
    rax = v4343;

    // 0x1420cef1e: sub rax, rcx
    rax = t22;

    // 0x1420cef2c: mov rdx, rdi
    rdx = v4359;

    // 0x1420cef2f: sub rdx, rcx
    rdx = t23;

    // 0x1420cef32: add rcx, rax
    rcx = v4336;

    // 0x1420cef35: sub rdx, rax
    rdx = v4363;

    // 0x1420cef38: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3210;

    // 0x1420cef3c: imul rdx, rbx
    rdx = v4379;

    // 0x1420cef48: mov rax, r9
    rax = v4025;

    // 0x1420cef58: mov r9, qword ptr [rbp - 0x20]
    r9 = v3191;

    // 0x1420cefb7: mov rsi, rcx
    rsi = v4504;

    // 0x1420cefe1: mov rax, r13
    rax = v3176;

    // 0x1420cefef: mov r13, rdi
    r13 = v4576;

    // 0x1420ceff2: sub r13, rsi
    r13 = v4584;

    // 0x1420ceff5: add rsi, r8
    rsi = v4343;

    // 0x1420ceffc: sub rdi, r15
    rdi = v4576;

    // 0x1420cefff: mov r14, rdi
    r14 = v4606;

    // 0x1420cf002: add r15, r8
    r15 = v4343;

    // 0x1420cf009: add r8, rdx
    r8 = v4343;

    // 0x1420cf00c: sub rcx, rdx
    rcx = v4533;

    // 0x1420cf01c: imul rax, rbx
    rax = v4646;

    // 0x1420cf020: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4012;

    // 0x1420cf027: mov rcx, r8
    rcx = v4628;

    // 0x1420cf02a: sub rdx, r8
    rdx = t24;

    // 0x1420cf034: sub rdx, rax
    rdx = t25;

    // 0x1420cf037: mov rcx, rdx
    rcx = v4689;

    // 0x1420cf03a: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x1420cf03e: mov rax, r8
    rax = v4699;

    // 0x1420cf056: mov r10, rax
    r10 = v4714;

    // 0x1420cf07a: mov r9, rax
    r9 = v4736;

    // 0x1420cf07d: mov r11, rdx
    r11 = v4737;

    // 0x1420cf087: mov rdx, rbx
    rdx = v4387;

    // 0x1420cf08a: imul r13, rbx
    r13 = v4586;

    // 0x1420cf08e: mov rax, qword ptr [rbp - 0x20]
    rax = v3191;

    // 0x1420cf09a: imul r14, rdx
    r14 = v4614;

    // 0x1420cf0bf: add r9, r10
    r9 = v4719;

    // 0x1420cf0f9: mov r8, r9
    r8 = v4830;

    // 0x1420cf106: mov rdi, r9
    rdi = v4830;

    // 0x1420cf129: mov rax, qword ptr [rbp - 0x80]
    rax = v4456;

    // 0x1420cf12d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4780;

    // 0x1420cf14f: mov rdx, r9
    rdx = v4830;

    // 0x1420cf1b1: mov r11, qword ptr [rbp - 0x18]
    r11 = v3210;

    // 0x1420cf1b5: imul rcx, r11
    rcx = v5225;

    // 0x1420cf1b9: mov r14, qword ptr [rbp - 0x48]
    r14 = v2805;

    // 0x1420cf1bd: add rax, r14
    rax = v5217;

    // 0x1420cf1d3: mov r15, qword ptr [rbp - 0x10]
    r15 = v3287;

    // 0x1420cf1e5: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4393;

    // 0x1420cf1e9: mov r8, rbx
    r8 = v5277;

    // 0x1420cf1ec: xor r8, rdi
    r8 = v5275;

    // 0x1420cf1f3: mov rcx, r8
    rcx = v5288;

    // 0x1420cf1fa: mov rsi, r8
    rsi = v5288;

    // 0x1420cf204: add rdx, rax
    rdx = v5261;

    // 0x1420cf218: mov rdi, rbx
    rdi = v5277;

    // 0x1420cf21b: xor rdi, rax
    rdi = v5336;

    // 0x1420cf222: mov rcx, rdi
    rcx = v5347;

    // 0x1420cf229: mov r8, rdi
    r8 = v5347;

    // 0x1420cf236: mov r10, r8
    r10 = v5376;

    // 0x1420cf243: mov r9, rbx
    r9 = v5277;

    // 0x1420cf246: xor r9, r8
    r9 = v5385;

    // 0x1420cf24d: mov rcx, r9
    rcx = v5396;

    // 0x1420cf254: mov rdi, r9
    rdi = v5396;

    // 0x1420cf276: mov r8, rbx
    r8 = v5277;

    // 0x1420cf279: xor r8, rax
    r8 = v5447;

    // 0x1420cf280: mov rcx, r8
    rcx = v5458;

    // 0x1420cf287: mov r9, r8
    r9 = v5458;

    // 0x1420cf2dc: mov r10, rbx
    r10 = v5277;

    // 0x1420cf2df: xor r10, r8
    r10 = v5567;

    // 0x1420cf2e6: mov rcx, r10
    rcx = v5578;

    // 0x1420cf2ed: mov r9, r10
    r9 = v5578;

    // 0x1420cf2f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4670;

    // 0x1420cf2fb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4795;

    // 0x1420cf31f: mov r9, rdx
    r9 = v5657;

    // 0x1420cf32c: mov r10, qword ptr [rbp - 8]
    r10 = v2870;

    // 0x1420cf330: mov r8, r10
    r8 = v5663;

    // 0x1420cf333: xor r8, rdx
    r8 = t26;

    // 0x1420cf336: imul r8, rdx
    r8 = t27;

    // 0x1420cf33a: mov rcx, r8
    rcx = v5674;

    // 0x1420cf33d: shr rcx, 0x3c
    rcx = t28;

    // 0x1420cf341: mov rsi, r8
    rsi = v5674;

    // 0x1420cf344: shr rsi, 0x20
    rsi = t29;

    // 0x1420cf348: shr rsi, cl
    rsi = t30;

    // 0x1420cf34e: mov rbx, r9
    rbx = v5703;

    // 0x1420cf355: xor rsi, r8
    rsi = t31;

    // 0x1420cf358: imul rsi, rdx
    rsi = t32;

    // 0x1420cf366: mov r8, r10
    r8 = v5663;

    // 0x1420cf369: xor r8, rdi
    r8 = t33;

    // 0x1420cf36c: imul r8, rdi
    r8 = t34;

    // 0x1420cf370: mov rcx, r8
    rcx = v5745;

    // 0x1420cf373: shr rcx, 0x3c
    rcx = t35;

    // 0x1420cf377: mov rdx, r8
    rdx = v5745;

    // 0x1420cf37a: shr rdx, 0x20
    rdx = t36;

    // 0x1420cf37e: shr rdx, cl
    rdx = t37;

    // 0x1420cf381: xor rdx, r8
    rdx = t38;

    // 0x1420cf384: imul rdx, rdi
    rdx = t39;

    // 0x1420cf388: xor rsi, rdx
    rsi = t40;

    // 0x1420cf395: xor r8, rsi
    r8 = t41;

    // 0x1420cf3a2: mov rdi, r10
    rdi = v5663;

    // 0x1420cf3a5: xor rdi, rsi
    rdi = t42;

    // 0x1420cf3a8: imul rdi, rsi
    rdi = t43;

    // 0x1420cf3ac: mov rcx, rdi
    rcx = v5812;

    // 0x1420cf3af: shr rcx, 0x3c
    rcx = t44;

    // 0x1420cf3b3: mov r9, rdi
    r9 = v5812;

    // 0x1420cf3b6: shr r9, 0x20
    r9 = t45;

    // 0x1420cf3ba: shr r9, cl
    r9 = t46;

    // 0x1420cf3bd: xor r9, rdi
    r9 = t47;

    // 0x1420cf3c0: imul r9, rsi
    r9 = t48;

    // 0x1420cf3c4: xor r9, rdx
    r9 = t49;

    // 0x1420cf3d1: xor rcx, r9
    rcx = t50;

    // 0x1420cf3da: or rcx, r8
    rcx = t51;

    // 0x1420cf3e1: sete dil
    rdi = t52;

    // 0x1420cf3ef: mov r9, r10
    r9 = v5663;

    // 0x1420cf3f2: xor r9, rsi
    r9 = t53;

    // 0x1420cf3f5: imul r9, rsi
    r9 = t54;

    // 0x1420cf3f9: mov rcx, r9
    rcx = v5910;

    // 0x1420cf3fc: shr rcx, 0x3c
    rcx = t55;

    // 0x1420cf400: mov r8, r9
    r8 = v5910;

    // 0x1420cf403: shr r8, 0x20
    r8 = t56;

    // 0x1420cf407: shr r8, cl
    r8 = t57;

    // 0x1420cf40a: xor r8, r9
    r8 = t58;

    // 0x1420cf40d: imul r8, rsi
    r8 = t59;

    // 0x1420cf411: xor r8, rdx
    r8 = t60;

    // 0x1420cf41e: xor rcx, r8
    rcx = t61;

    // 0x1420cf42a: sete cl
    rcx = t62;

    // 0x1420cf42d: and ecx, edi
    rcx = t63;

    // 0x1420cf42f: or ecx, dword ptr [rbp - 0x30]
    rcx = t63;

    // 0x1420cf432: mov r8, rcx
    r8 = v5989;

    // 0x1420cf439: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2900;

    // 0x1420cf440: xor rdx, rsi
    rdx = v5899;

    // 0x1420cf447: mov rcx, rdx
    rcx = v6018;

    // 0x1420cf44e: mov rdi, rdx
    rdi = v6018;

    // 0x1420cf463: sub rdi, rax
    rdi = v6058;

    // 0x1420cf473: imul rbx, r8
    rbx = t64;

    // 0x1420cf477: add rbx, rax
    rbx = v6083;

    // 0x1420cf484: mov rsi, r14
    rsi = v5233;

    // 0x1420cf487: xor rsi, rax
    rsi = v6095;

    // 0x1420cf48e: mov rcx, rsi
    rcx = v6106;

    // 0x1420cf495: mov rdx, rsi
    rdx = v6106;

    // 0x1420cf4a9: mov r8, r14
    r8 = v5233;

    // 0x1420cf4ac: xor r8, rdi
    r8 = v6135;

    // 0x1420cf4b3: mov rcx, r8
    rcx = v6146;

    // 0x1420cf4ba: mov r9, r8
    r9 = v6146;

    // 0x1420cf4ec: mov rdi, r14
    rdi = v5233;

    // 0x1420cf4ef: xor rdi, rax
    rdi = v6213;

    // 0x1420cf4f6: mov rcx, rdi
    rcx = v6224;

    // 0x1420cf4fd: mov r8, rdi
    r8 = v6224;

    // 0x1420cf504: shr r8, cl
    r8 = v6239;

    // 0x1420cf51e: mov rax, r11
    rax = v5227;

    // 0x1420cf523: mov r13, qword ptr [rbp - 0x20]
    r13 = v3191;

    // 0x1420cf534: sub r11, rbx
    r11 = t65;

    // 0x1420cf53f: imul r11, rdi
    r11 = v6295;

    // 0x1420cf554: mov r8, r14
    r8 = v5233;

    // 0x1420cf557: mov r12, r14
    r12 = v5233;

    // 0x1420cf55a: xor r8, rdi
    r8 = v6329;

    // 0x1420cf561: mov rcx, r8
    rcx = v6342;

    // 0x1420cf568: mov r9, r8
    r9 = v6342;

    // 0x1420cf59d: mov r8, r12
    r8 = v6333;

    // 0x1420cf5a0: mov rax, r12
    rax = v6333;

    // 0x1420cf5a3: xor r8, rdi
    r8 = v6415;

    // 0x1420cf5aa: mov rcx, r8
    rcx = v6428;

    // 0x1420cf5b1: mov r9, r8
    r9 = v6428;

    // 0x1420cf5cc: sub r9, rbx
    r9 = t66;

    // 0x1420cf5cf: sub r9, r11
    r9 = t67;

    // 0x1420cf5dc: add rsi, r9
    rsi = t68;

    // 0x1420cf5e3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3986;

    // 0x1420cf5ea: lea r10, [rbx + rcx]
    r10 = t69;

    // 0x1420cf5ee: lea rcx, [r11 + rsi]
    rcx = v6316;

    // 0x1420cf5f2: add r10, rcx
    r10 = t70;

    // 0x1420cf5f5: add rcx, rbx
    rcx = t71;

    // 0x1420cf602: sub rdi, rcx
    rdi = t72;

    // 0x1420cf608: mov r9, r15
    r9 = v5269;

    // 0x1420cf619: add r10, rdi
    r10 = v6520;

    // 0x1420cf61c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3415;

    // 0x1420cf638: mov rdx, rax
    rdx = v6419;

    // 0x1420cf63b: xor rax, r12
    rax = v6609;

    // 0x1420cf642: mov rcx, rax
    rcx = v6620;

    // 0x1420cf649: mov r15, rax
    r15 = v6620;

    // 0x1420cf657: mov r9, qword ptr [rbp - 0x90]
    r9 = v3598;

    // 0x1420cf670: sub r15, rbx
    r15 = t73;

    // 0x1420cf673: sub r15, r11
    r15 = t74;

    // 0x1420cf676: sub r15, rsi
    r15 = v6697;

    // 0x1420cf679: sub r15, rdi
    r15 = v6705;

    // 0x1420cf686: add r8, r15
    r8 = t75;

    // 0x1420cf693: xor rdx, r15
    rdx = v6731;

    // 0x1420cf69a: mov rcx, rdx
    rcx = v6740;

    // 0x1420cf6a1: mov rax, rdx
    rax = v6740;

    // 0x1420cf6ba: mov rcx, rax
    rcx = v6780;

    // 0x1420cf6bd: sub rcx, rbx
    rcx = t76;

    // 0x1420cf6c0: sub rcx, r11
    rcx = t77;

    // 0x1420cf6c3: sub rcx, rsi
    rcx = v6808;

    // 0x1420cf6c6: sub rcx, rdi
    rcx = v6816;

    // 0x1420cf6cd: add r10, r8
    r10 = v6574;

    // 0x1420cf6d0: sub rcx, r8
    rcx = v6824;

    // 0x1420cf6dd: add rax, rcx
    rax = t78;

    // 0x1420cf6e0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3899;

    // 0x1420cf6eb: add rax, r10
    rax = v6836;

    // 0x1420cf6ff: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5989;

    // 0x1420cf703: mov rcx, rbx
    rcx = v6896;

    // 0x1420cf706: mov r10, qword ptr [rbp - 0x38]
    r10 = v5703;

    // 0x1420cf70a: or rcx, r10
    rcx = v6898;

    // 0x1420cf70d: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x1420cf714: imul rcx, r8
    rcx = t79;

    // 0x1420cf722: imul rdi, rcx
    rdi = t80;

    // 0x1420cf733: imul rdx, rcx
    rdx = t81;

    // 0x1420cf737: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4038;

    // 0x1420cf73b: sub rcx, r8
    rcx = t82;

    // 0x1420cf73e: add rcx, rax
    rcx = t83;

    // 0x1420cf74b: add rax, rcx
    rax = t84;

    // 0x1420cf74e: add rdi, r8
    rdi = t85;

    // 0x1420cf751: add rax, rdx
    rax = t86;

    // 0x1420cf754: mov r11, qword ptr [rbp - 8]
    r11 = v6303;

    // 0x1420cf758: imul rax, r11
    rax = v6970;

    // 0x1420cf75c: add rdi, rax
    rdi = t87;

    // 0x1420cf75f: sub rdx, rax
    rdx = t88;

    // 0x1420cf76c: imul rax, r8
    rax = t89;

    // 0x1420cf774: mov r8, r14
    r8 = v6459;

    // 0x1420cf777: mov r13, qword ptr [rbp - 0x18]
    r13 = v6557;

    // 0x1420cf77b: or r8, r13
    r8 = v7019;

    // 0x1420cf785: mov rcx, rdx
    rcx = v6992;

    // 0x1420cf78c: add rdi, rcx
    rdi = v6984;

    // 0x1420cf78f: add rax, rdx
    rax = t90;

    // 0x1420cf792: sub rax, rcx
    rax = v7053;

    // 0x1420cf795: sub rdx, rcx
    rdx = v6992;

    // 0x1420cf7a3: add rdi, rax
    rdi = v7045;

    // 0x1420cf7a6: sub rdx, rax
    rdx = v7069;

    // 0x1420cf7ad: add rdx, rdi
    rdx = v7092;

    // 0x1420cf7b4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3999;

    // 0x1420cf7bb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4064;

    // 0x1420cf7c2: sub rdx, rdi
    rdx = t91;

    // 0x1420cf7c5: or r13, r11
    r13 = v6978;

    // 0x1420cf7c8: or r13, r14
    r13 = v7143;

    // 0x1420cf7cf: mov rax, rsi
    rax = v6862;

    // 0x1420cf7d2: or rax, r9
    rax = v6653;

    // 0x1420cf7d5: or rax, r13
    rax = v7150;

    // 0x1420cf7db: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3156;

    // 0x1420cf7ef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5959;

    // 0x1420cf7f3: or rsi, qword ptr [rbp - 0x58]
    rsi = t92;

    // 0x1420cf7f7: setne cl
    rcx = t93;

    // 0x1420cf7fa: and r11d, ecx
    r11 = t94;

    // 0x1420cf7fd: or r11, rax
    r11 = t95;

    // 0x1420cf800: imul r11, rdx
    r11 = t96;

    // 0x1420cf804: add r11, rdi
    r11 = t97;

    // 0x1420cf807: mov rsi, r10
    rsi = v6900;

    // 0x1420cf80a: mov rcx, r10
    rcx = v6900;

    // 0x1420cf80d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4012;

    // 0x1420cf826: add rdi, rdx
    rdi = v7251;

    // 0x1420cf833: imul r8, rdx
    r8 = t98;

    // 0x1420cf845: add r8, r9
    r8 = v7273;

    // 0x1420cf848: imul r8, rbx
    r8 = t99;

    // 0x1420cf84c: add rdi, r8
    rdi = t100;

    // 0x1420cf84f: sub r9, r8
    r9 = t101;

    // 0x1420cf852: imul r9, rax
    r9 = v7303;

    // 0x1420cf856: add r9, rdi
    r9 = t102;

    // 0x1420cf859: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2900;

    // 0x1420cf86e: mov r8, rdi
    r8 = v7323;

    // 0x1420cf89d: mov r12, rdi
    r12 = v7323;

    // 0x1420cf8c4: and rax, rdx
    rax = v7401;

    // 0x1420cf8d8: mov r15, rsi
    r15 = v7247;

    // 0x1420cf8ed: add r10, rcx
    r10 = v7483;

    // 0x1420cf916: mov rax, rdi
    rax = v7323;

    // 0x1420cf919: xor rax, r15
    rax = v7519;

    // 0x1420cf920: mov rcx, rax
    rcx = v7530;

    // 0x1420cf927: mov rdx, rax
    rdx = v7530;

    // 0x1420cf92e: shr rdx, cl
    rdx = v7545;

    // 0x1420cf931: add r14, rsi
    r14 = v7509;

    // 0x1420cf945: mov rsi, rdi
    rsi = v7323;

    // 0x1420cf948: xor rsi, rax
    rsi = v7578;

    // 0x1420cf94f: mov rcx, rsi
    rcx = v7589;

    // 0x1420cf956: mov r15, rsi
    r15 = v7589;

    // 0x1420cf992: mov rsi, rcx
    rsi = v7647;

    // 0x1420cf9c9: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1420cf9d0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6868;

    // 0x1420cf9d8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7112;

    // 0x1420cf9ee: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3967;

    // 0x1420cfa2b: mov r15, qword ptr [rbp - 0x30]
    r15 = v5989;

    // 0x1420cfa2f: imul rax, r15
    rax = t103;

    // 0x1420cfa33: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5189;

    // 0x1420cfa3a: sub rbx, rax
    rbx = t104;

    // 0x1420cfa3d: imul rbx, qword ptr [rbp - 8]
    rbx = v7932;

    // 0x1420cfa42: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x1420cfa46: lea rdx, [r14 + rcx]
    rdx = v7559;

    // 0x1420cfa4a: sub rdx, rax
    rdx = t105;

    // 0x1420cfa4d: sub rdx, rbx
    rdx = t106;

    // 0x1420cfa5a: mov r8, rcx
    r8 = v7944;

    // 0x1420cfa5d: mov r11, rcx
    r11 = v7944;

    // 0x1420cfa60: xor r8, rsi
    r8 = v7964;

    // 0x1420cfa67: mov rcx, r8
    rcx = v7977;

    // 0x1420cfa6e: mov rdi, r8
    rdi = v7977;

    // 0x1420cfa75: shr rdi, cl
    rdi = v7992;

    // 0x1420cfa9f: xor r11, r8
    r11 = v8027;

    // 0x1420cfaa6: mov rcx, r11
    rcx = v8036;

    // 0x1420cfaad: mov r9, r11
    r9 = v8036;

    // 0x1420cfadc: add rsi, r14
    rsi = v7559;

    // 0x1420cfae2: add r10, rax
    r10 = t107;

    // 0x1420cfae5: sub rsi, rax
    rsi = t108;

    // 0x1420cfae8: sub rdi, rax
    rdi = t109;

    // 0x1420cfaeb: add r10, rbx
    r10 = t110;

    // 0x1420cfaee: sub rsi, rbx
    rsi = t111;

    // 0x1420cfaf1: sub rdi, rbx
    rdi = t112;

    // 0x1420cfaf4: add r10, rdx
    r10 = v8138;

    // 0x1420cfaf7: sub rsi, rdx
    rsi = v8146;

    // 0x1420cfafa: sub rdi, rdx
    rdi = v8154;

    // 0x1420cfafd: mov r14, qword ptr [rbp - 0x90]
    r14 = v6653;

    // 0x1420cfb08: add r10, rsi
    r10 = v8162;

    // 0x1420cfb0b: sub rdi, rsi
    rdi = v8178;

    // 0x1420cfb18: add rax, rdi
    rax = t113;

    // 0x1420cfb1b: mov r11, qword ptr [rbp - 0x98]
    r11 = v3899;

    // 0x1420cfb26: add rax, r10
    rax = v8192;

    // 0x1420cfb3b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4051;

    // 0x1420cfb4a: add rax, rcx
    rax = v8245;

    // 0x1420cfb5a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4094;

    // 0x1420cfb61: lea ecx, [rsi + rax]
    rcx = t114;

    // 0x1420cfb64: and ecx, r13d
    rcx = t115;

    // 0x1420cfb6b: setb dl
    rdx = t116;

    // 0x1420cfb6e: mov rax, qword ptr [rbp - 0x110]
    rax = v4146;

    // 0x1420cfb75: add eax, edx
    rax = t117;

    // 0x1420cfb77: add r13d, eax
    r13 = t118;

    // 0x1420cfb7a: mov rdi, rax
    rdi = v8309;

    // 0x1420cfb7d: mov rax, r13
    rax = v8318;

    // 0x1420cfb80: shl rax, 0x16
    rax = t119;

    // 0x1420cfb84: or rcx, rax
    rcx = t120;

    // 0x1420cfb8f: sete al
    rax = t121;

    // 0x1420cfb92: and eax, edx
    rax = t122;

    // 0x1420cfb94: not r13d
    r13 = t123;

    // 0x1420cfba0: setne dl
    rdx = t124;

    // 0x1420cfba3: or edx, eax
    rdx = t125;

    // 0x1420cfba5: mov rax, qword ptr [rbp - 0x108]
    rax = v4236;

    // 0x1420cfbac: add eax, edx
    rax = t126;

    // 0x1420cfbae: dec eax
    rax = t127;

    // 0x1420cfbba: and rcx, rdx
    rcx = t128;

    // 0x1420cfbbd: shl rax, 0x2c
    rax = t129;

    // 0x1420cfbc1: or rcx, rax
    rcx = t130;

    // 0x1420cfbce: imul rax, rcx
    rax = t131;

    // 0x1420cfbdc: imul rdx, rcx
    rdx = t132;

    // 0x1420cfbe0: mov rcx, rsi
    rcx = v8276;

    // 0x1420cfbe3: add rcx, rdx
    rcx = t133;

    // 0x1420cfbe6: mov r13, qword ptr [rbp - 0x38]
    r13 = v5703;

    // 0x1420cfbee: add rax, rcx
    rax = v8439;

    // 0x1420cfbf1: sub rdx, rcx
    rdx = v8445;

    // 0x1420cfbf4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4504;

    // 0x1420cfc0f: add rsi, rdx
    rsi = t134;

    // 0x1420cfc12: imul rsi, r15
    rsi = t135;

    // 0x1420cfc16: mov r8, qword ptr [rbp - 0x120]
    r8 = v4077;

    // 0x1420cfc1d: lea rcx, [rdx + r8]
    rcx = t136;

    // 0x1420cfc21: sub rcx, rsi
    rcx = t137;

    // 0x1420cfc24: mov r9, rsi
    r9 = v8509;

    // 0x1420cfc27: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8517;

    // 0x1420cfc36: imul rsi, r8
    rsi = t138;

    // 0x1420cfc44: imul rdi, r8
    rdi = t139;

    // 0x1420cfc48: add rsi, rdx
    rsi = t140;

    // 0x1420cfc4b: add rdi, rdx
    rdi = t141;

    // 0x1420cfc4e: add rax, r9
    rax = t142;

    // 0x1420cfc51: sub rsi, r9
    rsi = t143;

    // 0x1420cfc54: sub rdi, r9
    rdi = t144;

    // 0x1420cfc57: add rax, rcx
    rax = t145;

    // 0x1420cfc5a: sub rsi, rcx
    rsi = t146;

    // 0x1420cfc5d: sub rdi, rcx
    rdi = t147;

    // 0x1420cfc64: add rax, rsi
    rax = v8583;

    // 0x1420cfc67: sub rdi, rsi
    rdi = v8599;

    // 0x1420cfc6e: add rdi, rax
    rdi = v8611;

    // 0x1420cfc95: sub rax, rcx
    rax = v8664;

    // 0x1420cfc98: mov r9, qword ptr [rbp - 0x18]
    r9 = v6557;

    // 0x1420cfca0: add rax, rcx
    rax = v8660;

    // 0x1420cfca3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6671;

    // 0x1420cfca7: sub rdx, rax
    rdx = v8688;

    // 0x1420cfcbb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6780;

    // 0x1420cfcbf: sub rdx, rax
    rdx = v8712;

    // 0x1420cfcc2: sub rdx, rcx
    rdx = v8714;

    // 0x1420cfcc5: mov rdi, rdx
    rdi = v8722;

    // 0x1420cfcd5: add rax, qword ptr [rbp - 0xb0]
    rax = v3986;

    // 0x1420cfcdc: add rax, rcx
    rax = v8742;

    // 0x1420cfcf0: add rcx, rdx
    rcx = v8760;

    // 0x1420cfd21: add rcx, rdx
    rcx = v8803;

    // 0x1420cfd24: imul rcx, r15
    rcx = t148;

    // 0x1420cfd28: sub rdx, rcx
    rdx = t149;

    // 0x1420cfd35: add rsi, rdx
    rsi = t150;

    // 0x1420cfd38: imul rsi, qword ptr [rbp - 8]
    rsi = v8827;

    // 0x1420cfd3d: sub rdx, rsi
    rdx = t151;

    // 0x1420cfd4a: add rdi, rdx
    rdi = t152;

    // 0x1420cfd52: sub rdx, rdi
    rdx = v8839;

    // 0x1420cfd5f: add r8, rdx
    r8 = t153;

    // 0x1420cfd66: sub rdx, r8
    rdx = v8861;

    // 0x1420cfd73: add r9, rdx
    r9 = t154;

    // 0x1420cfd7a: sub rdx, r9
    rdx = v8883;

    // 0x1420cfd87: add r10, rdx
    r10 = t155;

    // 0x1420cfd8e: add rax, qword ptr [rbp - 0x28]
    rax = v4038;

    // 0x1420cfd92: add rax, rcx
    rax = t156;

    // 0x1420cfd95: add rax, rsi
    rax = t157;

    // 0x1420cfd98: add rax, rdi
    rax = v8943;

    // 0x1420cfd9b: add rax, r8
    rax = v8951;

    // 0x1420cfd9e: add rax, r9
    rax = v8959;

    // 0x1420cfda1: add rax, r10
    rax = v8967;

    // 0x1420cfdae: add rcx, rax
    rcx = t158;

    // 0x1420cfdb1: add rcx, qword ptr [rbp - 0x10]
    rcx = t159;

    // 0x1420cfdbc: pop rbp
    rbp = v2057;

    // 0x140428bc1: mov rsp, r12
    rsp = v7781;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7796;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7239;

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
    rsi = v7315;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8224;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8255;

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
    rdx = v8631;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140428bd1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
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

    // 0x140451953: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411b8b95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411b8ba6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420ce9cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420ce9df: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t244;
    *(uint8_t*)0x7fff001fedae = t245;
    *(uint8_t*)0x7fff001fedad = t246;
    *(uint8_t*)0x7fff001fedac = t247;
    *(uint8_t*)0x7fff001fedab = t248;
    *(uint8_t*)0x7fff001fedaa = t249;
    *(uint8_t*)0x7fff001feda9 = t250;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1420ce9ee: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1420cea3a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t251;
    *(uint8_t*)0x7fff001fee2e = t252;
    *(uint8_t*)0x7fff001fee2d = t253;
    *(uint8_t*)0x7fff001fee2c = t254;
    *(uint8_t*)0x7fff001fee2b = t255;
    *(uint8_t*)0x7fff001fee2a = t256;
    *(uint8_t*)0x7fff001fee29 = t257;
    *(uint64_t*)0x7fff001fee28 = v2870;

    // 0x1420ceaa2: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2900;

    // 0x1420ceacb: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2942;

    // 0x1420ceae1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xbb;
    *(uint8_t*)0x7fff001fed46 = 0xcb;
    *(uint8_t*)0x7fff001fed45 = 0x35;
    *(uint8_t*)0x7fff001fed44 = 0x9f;
    *(uint8_t*)0x7fff001fed43 = 0xef;
    *(uint8_t*)0x7fff001fed42 = 0x5f;
    *(uint8_t*)0x7fff001fed41 = 0x2f;
    *(uint64_t*)0x7fff001fed40 = v3069;

    // 0x1420ceb2a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xdf;
    *(uint8_t*)0x7fff001fed4e = 0x9f;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0xa9;
    *(uint8_t*)0x7fff001fed4b = 0x48;
    *(uint8_t*)0x7fff001fed4a = 0x1a;
    *(uint8_t*)0x7fff001fed49 = 0x30;
    *(uint64_t*)0x7fff001fed48 = v3156;

    // 0x1420ceb5b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9ec3bde99c34bd8;

    // 0x1420ceb61: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3210;

    // 0x1420ceb80: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3191;

    // 0x1420ceb84: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7f5f8d55c13c549;

    // 0x1420ceb97: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7f5f8d55c13c54a;

    // 0x1420ceb9d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3287;

    // 0x1420cec10: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3415;

    // 0x1420cec46: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3353;

    // 0x1420cec7c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3546;

    // 0x1420cec9f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3598;

    // 0x1420ced43: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3720;

    // 0x1420ced93: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420ceda4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3899;

    // 0x1420cedeb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t258;
    *(uint8_t*)0x7fff001fed5e = t259;
    *(uint8_t*)0x7fff001fed5d = t260;
    *(uint8_t*)0x7fff001fed5c = t261;
    *(uint8_t*)0x7fff001fed5b = t262;
    *(uint8_t*)0x7fff001fed5a = t263;
    *(uint8_t*)0x7fff001fed59 = t264;
    *(uint64_t*)0x7fff001fed58 = v3967;

    // 0x1420cedfe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x98;
    *(uint8_t*)0x7fff001fed86 = 0x55;
    *(uint8_t*)0x7fff001fed85 = 0x66;
    *(uint8_t*)0x7fff001fed84 = 0xfa;
    *(uint8_t*)0x7fff001fed83 = 0xea;
    *(uint8_t*)0x7fff001fed82 = 0x65;
    *(uint8_t*)0x7fff001fed81 = 0x59;
    *(uint64_t*)0x7fff001fed80 = v3986;

    // 0x1420cee0a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t265;
    *(uint8_t*)0x7fff001fed66 = t266;
    *(uint8_t*)0x7fff001fed65 = t267;
    *(uint8_t*)0x7fff001fed64 = t268;
    *(uint8_t*)0x7fff001fed63 = t269;
    *(uint8_t*)0x7fff001fed62 = t270;
    *(uint8_t*)0x7fff001fed61 = t271;
    *(uint64_t*)0x7fff001fed60 = v3999;

    // 0x1420cee19: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t272;
    *(uint8_t*)0x7fff001fed96 = t273;
    *(uint8_t*)0x7fff001fed95 = t274;
    *(uint8_t*)0x7fff001fed94 = t275;
    *(uint8_t*)0x7fff001fed93 = t276;
    *(uint8_t*)0x7fff001fed92 = t277;
    *(uint8_t*)0x7fff001fed91 = t278;
    *(uint64_t*)0x7fff001fed90 = v4012;

    // 0x1420cee28: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4025;

    // 0x1420cee37: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v4038;

    // 0x1420cee43: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4051;

    // 0x1420cee52: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t279;
    *(uint8_t*)0x7fff001fed6e = t280;
    *(uint8_t*)0x7fff001fed6d = t281;
    *(uint8_t*)0x7fff001fed6c = t282;
    *(uint8_t*)0x7fff001fed6b = t283;
    *(uint8_t*)0x7fff001fed6a = t284;
    *(uint8_t*)0x7fff001fed69 = t285;
    *(uint64_t*)0x7fff001fed68 = v4064;

    // 0x1420cee61: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t286;
    *(uint8_t*)0x7fff001fed16 = t287;
    *(uint8_t*)0x7fff001fed15 = t288;
    *(uint8_t*)0x7fff001fed14 = t289;
    *(uint8_t*)0x7fff001fed13 = t290;
    *(uint8_t*)0x7fff001fed12 = t291;
    *(uint8_t*)0x7fff001fed11 = t292;
    *(uint64_t*)0x7fff001fed10 = v4077;

    // 0x1420cee80: mov ecx, esi
    *(bytes<0>*)<sym> = t293;

    // 0x1420cee82: and ecx, r15d
    *(bytes<0>*)<sym> = t294;

    // 0x1420cee85: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t293;

    // 0x1420cee89: and r8d, r15d
    *(bytes<0>*)<sym> = t295;

    // 0x1420cee99: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v4094;

    // 0x1420ceea4: mov edi, r11d
    *(bytes<0>*)<sym> = t303;

    // 0x1420ceea7: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t304;
    *(uint8_t*)0x7fff001fed26 = t305;
    *(uint8_t*)0x7fff001fed25 = t306;
    *(uint8_t*)0x7fff001fed24 = t307;
    *(uint8_t*)0x7fff001fed23 = t308;
    *(uint8_t*)0x7fff001fed22 = t309;
    *(uint8_t*)0x7fff001fed21 = t310;
    *(uint64_t*)0x7fff001fed20 = v4146;

    // 0x1420ceeae: and edi, r15d
    *(bytes<0>*)<sym> = t311;

    // 0x1420ceeb3: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420ceebc: lea ecx, [rdx + r11]
    *(bytes<0>*)<sym> = t303;

    // 0x1420ceec9: and ebx, r15d
    *(bytes<0>*)<sym> = t312;

    // 0x1420ceeda: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t313;
    *(uint8_t*)0x7fff001fed2e = t314;
    *(uint8_t*)0x7fff001fed2d = t315;
    *(uint8_t*)0x7fff001fed2c = t316;
    *(uint8_t*)0x7fff001fed2b = t317;
    *(uint8_t*)0x7fff001fed2a = t318;
    *(uint8_t*)0x7fff001fed29 = t319;
    *(uint64_t*)0x7fff001fed28 = v4236;

    // 0x1420ceee4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420ceeec: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420ceefb: add eax, r10d
    *(bytes<0>*)<sym> = t320;

    // 0x1420cef44: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4393;

    // 0x1420cef89: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4456;

    // 0x1420cefba: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x4c;
    *(uint8_t*)0x7fff001fed56 = 0x13;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0xb1;
    *(uint8_t*)0x7fff001fed53 = 0xed;
    *(uint8_t*)0x7fff001fed52 = 0xd8;
    *(uint8_t*)0x7fff001fed51 = 0xa4;
    *(uint64_t*)0x7fff001fed50 = v4504;

    // 0x1420cefe4: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3176;

    // 0x1420cf030: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4670;

    // 0x1420cf09e: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4780;

    // 0x1420cf0a7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4795;

    // 0x1420cf0ab: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1420cf0c5: movups xmmword ptr [r13 + rsi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1420cf115: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cf11f: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x33630be7;

    // 0x1420cf131: mov qword ptr [rsi + r15], rax
    *(uint8_t*)0x7fff001fecf7 = 0x6b;
    *(uint8_t*)0x7fff001fecf6 = 0xeb;
    *(uint8_t*)0x7fff001fecf5 = 0x47;
    *(uint8_t*)0x7fff001fecf4 = 0x4f;
    *(uint8_t*)0x7fff001fecf3 = 0x89;
    *(uint8_t*)0x7fff001fecf2 = 0xc1;
    *(uint8_t*)0x7fff001fecf1 = 0xc1;
    *(uint64_t*)0x7fff001fecf0 = v5013;

    // 0x1420cf15a: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cf165: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cf16d: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x7228c313;

    // 0x1420cf198: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xb9;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0x89;
    *(uint8_t*)0x7fff001fedd3 = 0xb3;
    *(uint8_t*)0x7fff001fedd2 = 0x63;
    *(uint8_t*)0x7fff001fedd1 = 0xb;
    *(uint64_t*)0x7fff001fedd0 = v5189;

    // 0x1420cf2b8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf;
    *(uint8_t*)0x7fff001fedb6 = 0x30;
    *(uint8_t*)0x7fff001fedb5 = 0x67;
    *(uint8_t*)0x7fff001fedb4 = 0x9f;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0x47;
    *(uint64_t*)0x7fff001fedb0 = v5523;

    // 0x1420cf2ff: mov qword ptr [rbx + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v5317;

    // 0x1420cf319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e10e9c52f082028;

    // 0x1420cf351: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5703;

    // 0x1420cf3dd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t321;
    *(uint8_t*)0x7fff001fedde = t322;
    *(uint8_t*)0x7fff001feddd = t323;
    *(uint8_t*)0x7fff001feddc = t324;
    *(uint8_t*)0x7fff001feddb = t325;
    *(uint8_t*)0x7fff001fedda = t326;
    *(uint8_t*)0x7fff001fedd9 = t327;
    *(uint64_t*)0x7fff001fedd8 = v5879;

    // 0x1420cf421: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t328;
    *(uint8_t*)0x7fff001fede6 = t329;
    *(uint8_t*)0x7fff001fede5 = t330;
    *(uint8_t*)0x7fff001fede4 = t331;
    *(uint8_t*)0x7fff001fede3 = t332;
    *(uint8_t*)0x7fff001fede2 = t333;
    *(uint8_t*)0x7fff001fede1 = t334;
    *(uint64_t*)0x7fff001fede0 = v5959;

    // 0x1420cf42d: and ecx, edi
    *(bytes<0>*)<sym> = t335;

    // 0x1420cf435: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v5989;

    // 0x1420cf53b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6303;

    // 0x1420cf58c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb7fbe5d16017feac;

    // 0x1420cf611: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6557;

    // 0x1420cf620: or qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xdf;
    *(uint8_t*)0x7fff001fed7e = 0x9b;
    *(uint8_t*)0x7fff001fed7d = 0x4b;
    *(uint8_t*)0x7fff001fed7c = 0x6e;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = 0xdf9b4b6efaaff7bf;

    // 0x1420cf66c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x36;
    *(uint8_t*)0x7fff001fedf6 = 0x52;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x71;
    *(uint8_t*)0x7fff001fedf3 = 0x9a;
    *(uint8_t*)0x7fff001fedf2 = 0x74;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v6671;

    // 0x1420cf6b6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0x48;
    *(uint8_t*)0x7fff001fedbd = 0x1a;
    *(uint8_t*)0x7fff001fedbc = 0xa9;
    *(uint8_t*)0x7fff001fedbb = 0x65;
    *(uint8_t*)0x7fff001fedba = 0x63;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6780;

    // 0x1420cf6ee: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v6868;

    // 0x1420cf770: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6459;

    // 0x1420cf77e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7021;

    // 0x1420cf798: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6653;

    // 0x1420cf7b0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v7112;

    // 0x1420cf7cb: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7150;

    // 0x1420cf7fa: and r11d, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x1420cf87e: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1420cf8a4: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1420cf9a6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cf9c7: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cf9d4: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t358;
    *(uint8_t*)0x7fff001fee46 = t359;
    *(uint8_t*)0x7fff001fee45 = t360;
    *(uint8_t*)0x7fff001fee44 = t361;
    *(uint8_t*)0x7fff001fee43 = t362;
    *(uint8_t*)0x7fff001fee42 = t363;
    *(uint8_t*)0x7fff001fee41 = t364;
    *(uint64_t*)0x7fff001fee40 = v7783;

    // 0x1420cf9dc: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
    *(uint64_t*)0x7fff001fee48 = v7796;

    // 0x1420cf9e1: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
    *(uint64_t*)0x7fff001fee70 = v7239;

    // 0x1420cf9e6: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
    *(uint64_t*)0x7fff001feec8 = v7315;

    // 0x1420cf9f5: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t386;
    *(uint8_t*)0x7fff001fef2e = t387;
    *(uint8_t*)0x7fff001fef2d = t388;
    *(uint8_t*)0x7fff001fef2c = t389;
    *(uint8_t*)0x7fff001fef2b = t390;
    *(uint8_t*)0x7fff001fef2a = t391;
    *(uint8_t*)0x7fff001fef29 = t392;
    *(uint64_t*)0x7fff001fef28 = v7831;

    // 0x1420cfa03: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cfb29: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
    *(uint64_t*)0x7fff001fef30 = v8224;

    // 0x1420cfb4d: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8255;

    // 0x1420cfb61: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t400;

    // 0x1420cfb64: and ecx, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x1420cfb69: cmp ecx, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1420cfb75: add eax, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1420cfb77: add r13d, eax
    *(bytes<0>*)<sym> = t404;

    // 0x1420cfb89: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t405;

    // 0x1420cfb92: and eax, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1420cfb94: not r13d
    *(bytes<0>*)<sym> = t407;

    // 0x1420cfb99: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t408;

    // 0x1420cfba3: or edx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x1420cfbac: add eax, edx
    *(bytes<0>*)<sym> = t410;

    // 0x1420cfbae: dec eax
    *(bytes<0>*)<sym> = t411;

    // 0x1420cfc71: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v8631;

    // 0x1420cfcf3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x26;
    *(uint8_t*)0x7fff001fefde = 0x4d;
    *(uint8_t*)0x7fff001fefdd = 0xa1;
    *(uint8_t*)0x7fff001fefdc = 0x5b;
    *(uint8_t*)0x7fff001fefdb = 0x94;
    *(uint8_t*)0x7fff001fefda = 0x66;
    *(uint8_t*)0x7fff001fefd9 = 0xe2;
    *(uint64_t*)0x7fff001fefd8 = v8772;

    // 0x140428bc4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x140428bc9;

    // 0x140428bd1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x140428bd5;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t419;
    *(uint8_t*)0xb9146189b3630be7 = t419;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t420;
    *(uint8_t*)0xb9146189b3630be7 = t420;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t421;
    *(uint8_t*)0xb9146189b3630be7 = t421;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t422;
    *(uint8_t*)0xb9146189b3630be7 = t422;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t423;
    *(uint8_t*)0xb9146189b3630be7 = t423;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t424;
    *(uint8_t*)0xb9146189b3630be7 = t424;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t425;
    *(uint8_t*)0xb9146189b3630be7 = t425;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t426;
    *(uint8_t*)0xb9146189b3630be7 = t426;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t427;
    *(uint8_t*)0xb9146189b3630be7 = t427;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t428;
    *(uint8_t*)0xb9146189b3630be7 = t428;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t429;
    *(uint8_t*)0xb9146189b3630be7 = t429;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t430;
    *(uint8_t*)0xb9146189b3630be7 = t430;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t431;
    *(uint8_t*)0xb9146189b3630be7 = t431;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t432;
    *(uint8_t*)0xb9146189b3630be7 = t432;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t433;
    *(uint8_t*)0xb9146189b3630be7 = t433;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t434;
    *(uint8_t*)0xb9146189b3630be7 = t434;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t435;
    *(uint8_t*)0xb9146189b3630be7 = t435;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t436;
    *(uint8_t*)0xb9146189b3630be7 = t436;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t437;
    *(uint8_t*)0xb9146189b3630be7 = t437;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t438;
    *(uint8_t*)0xb9146189b3630be7 = t438;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t439;
    *(uint8_t*)0xb9146189b3630be7 = t439;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t440;
    *(uint8_t*)0xb9146189b3630be7 = t440;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t441;
    *(uint8_t*)0xb9146189b3630be7 = t441;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t442;
    *(uint8_t*)0xb9146189b3630be7 = t442;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t443;
    *(uint8_t*)0xb9146189b3630be7 = t443;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t444;
    *(uint8_t*)0xb9146189b3630be7 = t444;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t445;
    *(uint8_t*)0xb9146189b3630be7 = t445;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t446;
    *(uint8_t*)0xb9146189b3630be7 = t446;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t447;
    *(uint8_t*)0xb9146189b3630be7 = t447;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t448;
    *(uint8_t*)0xb9146189b3630be7 = t448;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t449;
    *(uint8_t*)0xb9146189b3630be7 = t449;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t450;
    *(uint8_t*)0xb9146189b3630be7 = t450;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t451;
    *(uint8_t*)0xb9146189b3630be7 = t451;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t452;
    *(uint8_t*)0xb9146189b3630be7 = t452;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t453;
    *(uint8_t*)0xb9146189b3630be7 = t453;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t454;
    *(uint8_t*)0xb9146189b3630be7 = t454;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t455;
    *(uint8_t*)0xb9146189b3630be7 = t455;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t456;
    *(uint8_t*)0xb9146189b3630be7 = t456;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t457;
    *(uint8_t*)0xb9146189b3630be7 = t457;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t458;
    *(uint8_t*)0xb9146189b3630be7 = t458;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t459;
    *(uint8_t*)0xb9146189b3630be7 = t459;

    // 0xb9146189b3630c39: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t460;
    *(uint8_t*)0xb9146189b3630be7 = t460;

    // 0xb9146189b3630c3b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t461;
    *(uint8_t*)0xb9146189b3630be7 = t461;
```
