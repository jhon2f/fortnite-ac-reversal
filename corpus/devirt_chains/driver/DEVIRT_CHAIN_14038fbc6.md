# Devirtualized pseudocode — chain driver_14038fbc6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038fbc6` |
| seed | `0xf5a8e16b1f8214bf` |
| insns_emulated | `3522` |
| expected_insns | `1048` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf69f0ebd335aa422` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 5948 |
| stmts after lifting | 2291 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 758 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xf69f0ebd335a9188
   rcx = 0x7b88877a3489a7a4
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf69f0ebd335aa424
```

## CSE common sub-expressions

```
    t1 = (v3216 - v3076)
    t2 = concat(v3148, v3149, v3150, v3151, v3208, v3209, v3210, v3211)
    t3 = (v3449 - v3447)
    t4 = (v3439 + v3451)
    t5 = (v3469 + v3451)
    t6 = (v3447 + v3484)
    t7 = (v3476 - v3484)
    t8 = (v3504 + v3496)
    t9 = (v4875 ^ v4871)
   t10 = (v4877 * v4871)
   t11 = (v4888 >> 0x3c)
   t12 = (v4897 >> 0x20)
   t13 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t14 = (v4906 ^ v4884)
   t15 = (v4923 * v4871)
   t16 = (v4936 ^ v4934)
   t17 = (v4938 * v4934)
   t18 = (v4949 >> 0x3c)
   t19 = (v4958 >> 0x20)
   t20 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t21 = (v4967 ^ v4945)
   t22 = (v4974 * v4934)
   t23 = (v4930 ^ v4981)
   t24 = (v4992 ^ v4985)
   t25 = (v5003 ^ v5001)
   t26 = (v5007 * v5001)
   t27 = (v5018 >> 0x3c)
   t28 = (v5027 >> 0x20)
   t29 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t30 = (v5036 ^ v5014)
   t31 = (v5043 * v5001)
   t32 = (v5050 ^ v4981)
   t33 = (v5061 ^ v5054)
   t34 = (v5063 | v4994)
   t35 = concat(extract<63:8>(v4994), ((v5127 == 1) ? 0x1 : 0x0))
   t36 = (v5133 ^ v5131)
   t37 = (v5135 * v5131)
   t38 = (v5146 >> 0x3c)
   t39 = (v5155 >> 0x20)
   t40 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t41 = concat(extract<63:8>(v4994), 0x0)
   t42 = (v5164 ^ v5142)
   t43 = (v5178 * v5131)
   t44 = (v5185 ^ v4981)
   t45 = concat(0x0, ((v5204 == 1) ? 0x1 : 0x0))
   t46 = (v5223 ^ v5221)
   t47 = (v5225 * v5221)
   t48 = (v5236 >> 0x3c)
   t49 = (v5245 >> 0x20)
   t50 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t51 = (v5254 ^ v5232)
   t52 = (v5261 * v5221)
   t53 = (v5268 ^ v4981)
   t54 = (v5290 - v4472)
   t55 = (v5292 - v4746)
   t56 = (v5324 + v5316)
   t57 = (v5396 - v5394)
   t58 = (v5460 ^ v3076)
   t59 = (v5398 - v5501)
   t60 = (v5517 * v5468)
   t61 = (v5468 - v5423)
   t62 = (v5523 - v5484)
   t63 = (v5519 - v5423)
   t64 = (v5539 - v5484)
   t65 = (v5555 - v5423)
   t66 = (v5557 - v5484)
   t67 = (v5547 - v5581)
   t68 = (v5565 - v5581)
   t69 = (v5601 - v5581)
   t70 = (v5573 + v5581)
   t71 = zext<?>(v5726)
   t72 = (v5727 - v5729)
   t73 = (v5729 + v5739)
   t74 = (v6108 - v5743)
   t75 = (v6117 - v5743)
   t76 = (v6143 - v5743)
   t77 = (v6131 + v5743)
   t78 = (v6135 - v6131)
   t79 = (v6145 - v6131)
   t80 = (v6131 + v5739)
   t81 = -(v6223)
   t82 = (v6257 + v6275)
   t83 = (v6277 - v6285)
   t84 = (v6295 + v6287)
   t85 = (v6309 * v6275)
   t86 = (v6311 - v6285)
   t87 = (v6315 - v6305)
   t88 = (v6331 + v6323)
   t89 = (v6347 + v6285)
   t90 = -(v6347)
   t91 = (v6397 - v6366)
   t92 = concat(extract<63:8>(v6366), 0x74)
   t93 = zext<?>(v6409)
   t94 = concat(extract<63:8>(v6410), 0x74)
   t95 = zext<?>(v6512)
   t96 = concat(extract<63:8>(v6513), 0x75)
   t97 = (v6576 & v6572)
   t98 = (v6574 >> 0x1c)
   t99 = (v6608 & v6572)
  t100 = (v6467 + v3022)
  t101 = (v6852 >> 0x38)
  t102 = (v7266 - v7259)
  t103 = (v7276 + v7259)
  t104 = (v7310 - v7303)
  t105 = (v7312 + v7320)
  t106 = (v7384 + v7376)
  t107 = (v7398 * v7400)
  t108 = (v7400 - v7368)
  t109 = (v7406 + v6257)
  t110 = (v7414 - v7394)
  t111 = (v7430 + v7422)
  t112 = (v7402 - v7368)
  t113 = (v7444 - v7394)
  t114 = (v7452 - v7440)
  t115 = (v7468 + v7460)
  t116 = (v7376 - v7394)
  t117 = (v7484 - v7440)
  t118 = (v7500 + v7288)
  t119 = (v7322 - v7516)
  t120 = (v7394 + v7368)
  t121 = (v7524 - v7440)
  t122 = (v7532 + v7440)
  t123 = (v7594 + v7586)
  t124 = (v7864 - v7862)
  t125 = (v7874 + v7866)
  t126 = (v8295 * v8293)
  t127 = (v8301 >> 0x20)
  t128 = (v8310 >> 0x3c)
  t129 = (v8303 >> (zext<64>(extract<7:0>(v8312)) & 0x3f))
  t130 = (v8319 ^ v8297)
  t131 = (v8326 * v8293)
  t132 = (v8333 ^ v8289)
  t133 = (v8357 * v8337)
  t134 = (v8363 ^ v8289)
  t135 = (v8365 ^ v8359)
  t136 = (v8337 * v8291)
  t137 = (v8383 - v8379)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2844)
  t223 = extract<55:48>(v2844)
  t224 = extract<47:40>(v2844)
  t225 = extract<39:32>(v2844)
  t226 = extract<31:24>(v2844)
  t227 = extract<23:16>(v2844)
  t228 = extract<15:8>(v2844)
  t229 = extract<63:56>(v3007)
  t230 = extract<55:48>(v3007)
  t231 = extract<47:40>(v3007)
  t232 = extract<39:32>(v3007)
  t233 = extract<31:24>(v3007)
  t234 = extract<23:16>(v3007)
  t235 = extract<15:8>(v3007)
  t236 = extract<63:56>(v3022)
  t237 = extract<55:48>(v3022)
  t238 = extract<47:40>(v3022)
  t239 = extract<39:32>(v3022)
  t240 = extract<31:24>(v3022)
  t241 = extract<23:16>(v3022)
  t242 = extract<15:8>(v3022)
  t243 = extract<63:56>(v3050)
  t244 = extract<55:48>(v3050)
  t245 = extract<47:40>(v3050)
  t246 = extract<39:32>(v3050)
  t247 = extract<31:24>(v3050)
  t248 = extract<23:16>(v3050)
  t249 = extract<15:8>(v3050)
  t250 = extract<63:56>(v3078)
  t251 = extract<55:48>(v3078)
  t252 = extract<47:40>(v3078)
  t253 = extract<39:32>(v3078)
  t254 = extract<31:24>(v3078)
  t255 = extract<23:16>(v3078)
  t256 = extract<15:8>(v3078)
  t257 = extract<63:56>(v3091)
  t258 = extract<55:48>(v3091)
  t259 = extract<47:40>(v3091)
  t260 = extract<39:32>(v3091)
  t261 = extract<31:24>(v3091)
  t262 = extract<23:16>(v3091)
  t263 = extract<15:8>(v3091)
  t264 = extract<63:56>(v3104)
  t265 = extract<55:48>(v3104)
  t266 = extract<47:40>(v3104)
  t267 = extract<39:32>(v3104)
  t268 = extract<31:24>(v3104)
  t269 = extract<23:16>(v3104)
  t270 = extract<15:8>(v3104)
  t271 = extract<63:56>(v3117)
  t272 = extract<55:48>(v3117)
  t273 = extract<47:40>(v3117)
  t274 = extract<39:32>(v3117)
  t275 = extract<31:24>(v3117)
  t276 = extract<23:16>(v3117)
  t277 = extract<15:8>(v3117)
  t278 = extract<63:56>(v3035)
  t279 = extract<55:48>(v3035)
  t280 = extract<47:40>(v3035)
  t281 = extract<39:32>(v3035)
  t282 = extract<31:24>(v3035)
  t283 = extract<23:16>(v3035)
  t284 = extract<15:8>(v3035)
  t285 = extract<31:0>(v3091)
  t286 = extract<63:56>(v3076)
  t287 = extract<55:48>(v3076)
  t288 = extract<47:40>(v3076)
  t289 = extract<39:32>(v3076)
  t290 = extract<31:24>(v3076)
  t291 = extract<23:16>(v3076)
  t292 = extract<15:8>(v3076)
  t293 = extract<63:56>(v3529)
  t294 = extract<55:48>(v3529)
  t295 = extract<47:40>(v3529)
  t296 = extract<39:32>(v3529)
  t297 = extract<31:24>(v3529)
  t298 = extract<23:16>(v3529)
  t299 = extract<15:8>(v3529)
  t300 = (v5189 - v5196)
  t301 = extract<63:56>(v5272)
  t302 = extract<55:48>(v5272)
  t303 = extract<47:40>(v5272)
  t304 = extract<39:32>(v5272)
  t305 = extract<31:24>(v5272)
  t306 = extract<23:16>(v5272)
  t307 = extract<15:8>(v5272)
  t308 = extract<63:56>(v5695)
  t309 = extract<55:48>(v5695)
  t310 = extract<47:40>(v5695)
  t311 = extract<39:32>(v5695)
  t312 = extract<31:24>(v5695)
  t313 = extract<23:16>(v5695)
  t314 = extract<15:8>(v5695)
  t315 = extract<31:0>(v6407)
  t316 = extract<63:56>(v6689)
  t317 = extract<55:48>(v6689)
  t318 = extract<47:40>(v6689)
  t319 = extract<39:32>(v6689)
  t320 = extract<31:24>(v6689)
  t321 = extract<23:16>(v6689)
  t322 = extract<15:8>(v6689)
  t323 = extract<63:56>(v7003)
  t324 = extract<55:48>(v7003)
  t325 = extract<47:40>(v7003)
  t326 = extract<39:32>(v7003)
  t327 = extract<31:24>(v7003)
  t328 = extract<23:16>(v7003)
  t329 = extract<15:8>(v7003)
  t330 = extract<63:56>(v7160)
  t331 = extract<55:48>(v7160)
  t332 = extract<47:40>(v7160)
  t333 = extract<39:32>(v7160)
  t334 = extract<31:24>(v7160)
  t335 = extract<23:16>(v7160)
  t336 = extract<15:8>(v7160)
  t337 = extract<63:56>(v6245)
  t338 = extract<55:48>(v6245)
  t339 = extract<47:40>(v6245)
  t340 = extract<39:32>(v6245)
  t341 = extract<31:24>(v6245)
  t342 = extract<23:16>(v6245)
  t343 = extract<15:8>(v6245)
  t344 = extract<63:56>(v6380)
  t345 = extract<55:48>(v6380)
  t346 = extract<47:40>(v6380)
  t347 = extract<39:32>(v6380)
  t348 = extract<31:24>(v6380)
  t349 = extract<23:16>(v6380)
  t350 = extract<15:8>(v6380)
  t351 = extract<63:56>(v7195)
  t352 = extract<55:48>(v7195)
  t353 = extract<47:40>(v7195)
  t354 = extract<39:32>(v7195)
  t355 = extract<31:24>(v7195)
  t356 = extract<23:16>(v7195)
  t357 = extract<15:8>(v7195)
  t358 = extract<63:56>(v7280)
  t359 = extract<55:48>(v7280)
  t360 = extract<47:40>(v7280)
  t361 = extract<39:32>(v7280)
  t362 = extract<31:24>(v7280)
  t363 = extract<23:16>(v7280)
  t364 = extract<15:8>(v7280)
  t365 = extract<63:56>(v7610)
  t366 = extract<55:48>(v7610)
  t367 = extract<47:40>(v7610)
  t368 = extract<39:32>(v7610)
  t369 = extract<31:24>(v7610)
  t370 = extract<23:16>(v7610)
  t371 = extract<15:8>(v7610)
  t372 = extract<63:56>(v8165)
  t373 = extract<55:48>(v8165)
  t374 = extract<47:40>(v8165)
  t375 = extract<39:32>(v8165)
  t376 = extract<31:24>(v8165)
  t377 = extract<23:16>(v8165)
  t378 = extract<15:8>(v8165)
  t379 = extract<63:56>(v8173)
  t380 = extract<55:48>(v8173)
  t381 = extract<47:40>(v8173)
  t382 = extract<39:32>(v8173)
  t383 = extract<31:24>(v8173)
  t384 = extract<23:16>(v8173)
  t385 = extract<15:8>(v8173)
  t386 = extract<63:56>(v8205)
  t387 = extract<55:48>(v8205)
  t388 = extract<47:40>(v8205)
  t389 = extract<39:32>(v8205)
  t390 = extract<31:24>(v8205)
  t391 = extract<23:16>(v8205)
  t392 = extract<15:8>(v8205)
  t393 = extract<63:56>(v8203)
  t394 = extract<55:48>(v8203)
  t395 = extract<47:40>(v8203)
  t396 = extract<39:32>(v8203)
  t397 = extract<31:24>(v8203)
  t398 = extract<23:16>(v8203)
  t399 = extract<15:8>(v8203)
  t400 = extract<63:56>(v8159)
  t401 = extract<55:48>(v8159)
  t402 = extract<47:40>(v8159)
  t403 = extract<39:32>(v8159)
  t404 = extract<31:24>(v8159)
  t405 = extract<23:16>(v8159)
  t406 = extract<15:8>(v8159)
  t407 = extract<7:0>(v8385)
  t408 = (0x2 * extract<7:0>(v8385))
  t409 = (0x3 * extract<7:0>(v8385))
  t410 = (0x4 * extract<7:0>(v8385))
  t411 = (0x5 * extract<7:0>(v8385))
  t412 = (0x6 * extract<7:0>(v8385))
  t413 = (0x7 * extract<7:0>(v8385))
  t414 = (0x8 * extract<7:0>(v8385))
  t415 = (0x9 * extract<7:0>(v8385))
  t416 = (0xa * extract<7:0>(v8385))
  t417 = (0xb * extract<7:0>(v8385))
  t418 = (0xc * extract<7:0>(v8385))
  t419 = (0xd * extract<7:0>(v8385))
  t420 = (0xe * extract<7:0>(v8385))
  t421 = (0xf * extract<7:0>(v8385))
  t422 = (0x10 * extract<7:0>(v8385))
  t423 = (0x11 * extract<7:0>(v8385))
  t424 = (0x12 * extract<7:0>(v8385))
  t425 = (0x13 * extract<7:0>(v8385))
  t426 = (0x14 * extract<7:0>(v8385))
  t427 = (0x15 * extract<7:0>(v8385))
  t428 = (0x16 * extract<7:0>(v8385))
  t429 = (0x17 * extract<7:0>(v8385))
  t430 = (0x18 * extract<7:0>(v8385))
  t431 = (0x19 * extract<7:0>(v8385))
  t432 = (0x1a * extract<7:0>(v8385))
  t433 = (0x1b * extract<7:0>(v8385))
  t434 = (0x1c * extract<7:0>(v8385))
  t435 = (0x1d * extract<7:0>(v8385))
  t436 = (0x1e * extract<7:0>(v8385))
  t437 = (0x1f * extract<7:0>(v8385))
  t438 = (0x20 * extract<7:0>(v8385))
  t439 = (0x21 * extract<7:0>(v8385))
  t440 = (0x22 * extract<7:0>(v8385))
  t441 = (0x23 * extract<7:0>(v8385))
  t442 = (0x24 * extract<7:0>(v8385))
  t443 = (0x25 * extract<7:0>(v8385))
  t444 = (0x26 * extract<7:0>(v8385))
  t445 = (0x27 * extract<7:0>(v8385))
  t446 = (0x28 * extract<7:0>(v8385))
  t447 = (0x29 * extract<7:0>(v8385))
  t448 = (0x2a * extract<7:0>(v8385))
  t449 = (0x2b * extract<7:0>(v8385))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400aefef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c6315d: mov rbp, rsp
    rbp = v2809;

    // 0x140c63167: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c63172: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c6317b: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x140c631a2: mov rdx, rcx
    rdx = v2885;

    // 0x140c631a9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c631e8: mov rdx, r10
    rdx = v2957;

    // 0x140c631fe: imul r9, rbx
    r9 = v2977;

    // 0x140c63208: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c63216: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c6321f: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x140c63227: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140c63236: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c63242: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c6324e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140c63256: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140c63265: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140c63271: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c6327d: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140c6328c: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x140c63298: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140c632cb: imul r14, rbx
    r14 = v3177;

    // 0x140c632ea: mov r10, rdx
    r10 = v3214;

    // 0x140c632f4: sub r10, rdi
    r10 = t1;

    // 0x140c632f7: imul r10, rbx
    r10 = v3229;

    // 0x140c6331b: imul rbx, r8
    rbx = v3268;

    // 0x140c6333f: mov r8, rdx
    r8 = v3214;

    // 0x140c63345: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2885;

    // 0x140c63349: imul r14, rdx
    r14 = v3307;

    // 0x140c6339e: mov r8, rcx
    r8 = v3418;

    // 0x140c633bb: mov rcx, qword ptr [r10 + rdi]
    rcx = t2;

    // 0x140c633bf: mov r10, r13
    r10 = v3037;

    // 0x140c633c2: sub r10, rcx
    r10 = t3;

    // 0x140c633c5: add rbx, r10
    rbx = t4;

    // 0x140c633d5: add r14, r10
    r14 = t5;

    // 0x140c633d8: imul rbx, rdx
    rbx = v3459;

    // 0x140c633dc: add rcx, rbx
    rcx = t6;

    // 0x140c633df: sub r14, rbx
    r14 = t7;

    // 0x140c633ec: add r10, r14
    r10 = t8;

    // 0x140c633f7: add r10, rcx
    r10 = v3488;

    // 0x140c6340b: mov r14, rax
    r14 = v3143;

    // 0x140c63415: mov rcx, r14
    rcx = v3559;

    // 0x140c6341c: mov r13, r14
    r13 = v3559;

    // 0x140c63437: mov r12, rax
    r12 = v3143;

    // 0x140c63441: mov rcx, r12
    rcx = v3610;

    // 0x140c63448: mov rbx, r12
    rbx = v3610;

    // 0x140c6346a: mov r15, rax
    r15 = v3143;

    // 0x140c63474: mov rcx, r15
    rcx = v3672;

    // 0x140c6347b: mov r10, r15
    r10 = v3672;

    // 0x140c63499: mov r15, rax
    r15 = v3143;

    // 0x140c634a3: mov rcx, r15
    rcx = v3730;

    // 0x140c634aa: mov r12, r15
    r12 = v3730;

    // 0x140c63515: mov rcx, rax
    rcx = v3863;

    // 0x140c6351c: mov r12, rax
    r12 = v3863;

    // 0x140c63542: mov r8, rcx
    r8 = v3927;

    // 0x140c6354f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3063;

    // 0x140c63553: mov r15, rdx
    r15 = v3933;

    // 0x140c63556: xor r15, rbx
    r15 = v3931;

    // 0x140c6355d: mov rcx, r15
    rcx = v3944;

    // 0x140c63564: mov rax, r15
    rax = v3944;

    // 0x140c63589: mov r14, rdx
    r14 = v3933;

    // 0x140c6358c: xor r14, rbx
    r14 = v4002;

    // 0x140c63593: mov rcx, r14
    rcx = v4013;

    // 0x140c6359a: mov r15, r14
    r15 = v4013;

    // 0x140c635cc: mov r15, rdx
    r15 = v3933;

    // 0x140c635cf: xor r15, r14
    r15 = v4080;

    // 0x140c635d6: mov rcx, r15
    rcx = v4091;

    // 0x140c635dd: mov rbx, r15
    rbx = v4091;

    // 0x140c635fb: mov r15, rdx
    r15 = v3933;

    // 0x140c635fe: xor r15, r14
    r15 = v4138;

    // 0x140c63605: mov rcx, r15
    rcx = v4149;

    // 0x140c6360c: mov r12, r15
    r12 = v4149;

    // 0x140c63623: mov r13, rcx
    r13 = v4180;

    // 0x140c63644: mov r14, rcx
    r14 = v4220;

    // 0x140c6365e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2919;

    // 0x140c63675: sub rbx, r10
    rbx = v4279;

    // 0x140c63678: imul rbx, rcx
    rbx = v4281;

    // 0x140c6367c: mov rcx, r13
    rcx = v4187;

    // 0x140c6368f: mov r15, rcx
    r15 = v4313;

    // 0x140c636a3: xor rdx, r8
    rdx = v4333;

    // 0x140c636aa: mov rcx, rdx
    rcx = v4342;

    // 0x140c636b1: mov rdi, rdx
    rdi = v4342;

    // 0x140c636cc: add rbx, r10
    rbx = v4289;

    // 0x140c636cf: mov rcx, rdi
    rcx = v4382;

    // 0x140c636ec: mov r14, r9
    r14 = v3020;

    // 0x140c636f6: mov rcx, r14
    rcx = v4439;

    // 0x140c636fd: mov r10, r14
    r10 = v4439;

    // 0x140c6370b: add rax, rbx
    rax = v4400;

    // 0x140c6371f: mov r14, r9
    r14 = v3020;

    // 0x140c63729: mov rcx, r14
    rcx = v4502;

    // 0x140c63730: mov r8, r14
    r8 = v4502;

    // 0x140c6374e: mov r14, r9
    r14 = v3020;

    // 0x140c63758: mov rcx, r14
    rcx = v4560;

    // 0x140c6375f: mov r15, r14
    r15 = v4560;

    // 0x140c6379a: mov r14, r9
    r14 = v3020;

    // 0x140c637a4: mov rcx, r14
    rcx = v4643;

    // 0x140c637ab: mov r15, r14
    r15 = v4643;

    // 0x140c637cc: mov r12, r11
    r12 = v2857;

    // 0x140c637d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2885;

    // 0x140c637f2: imul rbx, rsi
    rbx = v4725;

    // 0x140c63810: mov rcx, r9
    rcx = v4775;

    // 0x140c63817: mov r14, r9
    r14 = v4775;

    // 0x140c63823: mov rdx, rdi
    rdx = v4804;

    // 0x140c6383b: mov r8, r14
    r8 = v4835;

    // 0x140c6384e: mov r15, qword ptr [rbp - 0x38]
    r15 = v3104;

    // 0x140c63852: mov r14, r15
    r14 = v4873;

    // 0x140c63855: xor r14, r10
    r14 = t9;

    // 0x140c63858: imul r14, r10
    r14 = t10;

    // 0x140c6385c: mov rcx, r14
    rcx = v4884;

    // 0x140c6385f: shr rcx, 0x3c
    rcx = t11;

    // 0x140c63863: mov r9, r14
    r9 = v4884;

    // 0x140c63866: shr r9, 0x20
    r9 = t12;

    // 0x140c6386a: shr r9, cl
    r9 = t13;

    // 0x140c6387a: xor r9, r14
    r9 = t14;

    // 0x140c6387d: imul r9, r10
    r9 = t15;

    // 0x140c6388b: mov r14, r15
    r14 = v4873;

    // 0x140c6388e: xor r14, r10
    r14 = t16;

    // 0x140c63891: imul r14, r10
    r14 = t17;

    // 0x140c63895: mov rcx, r14
    rcx = v4945;

    // 0x140c63898: shr rcx, 0x3c
    rcx = t18;

    // 0x140c6389c: mov r8, r14
    r8 = v4945;

    // 0x140c6389f: shr r8, 0x20
    r8 = t19;

    // 0x140c638a3: shr r8, cl
    r8 = t20;

    // 0x140c638a6: xor r8, r14
    r8 = t21;

    // 0x140c638a9: imul r8, r10
    r8 = t22;

    // 0x140c638ad: xor r9, r8
    r9 = t23;

    // 0x140c638ba: xor r14, r9
    r14 = t24;

    // 0x140c638c7: mov r10, r15
    r10 = v4873;

    // 0x140c638ca: mov r11, r15
    r11 = v4873;

    // 0x140c638cd: xor r10, r9
    r10 = t25;

    // 0x140c638d0: imul r10, r9
    r10 = t26;

    // 0x140c638d4: mov rcx, r10
    rcx = v5014;

    // 0x140c638d7: shr rcx, 0x3c
    rcx = t27;

    // 0x140c638db: mov r15, r10
    r15 = v5014;

    // 0x140c638de: shr r15, 0x20
    r15 = t28;

    // 0x140c638e2: shr r15, cl
    r15 = t29;

    // 0x140c638e5: xor r15, r10
    r15 = t30;

    // 0x140c638e8: imul r15, r9
    r15 = t31;

    // 0x140c638ec: xor r15, r8
    r15 = t32;

    // 0x140c638f9: xor rcx, r15
    rcx = t33;

    // 0x140c63903: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3381;

    // 0x140c6390a: lea r9, [rbx + rdi]
    r9 = v4746;

    // 0x140c6392a: or rcx, r14
    rcx = t34;

    // 0x140c6392d: sete r14b
    r14 = t35;

    // 0x140c6393b: mov r12, r11
    r12 = v5005;

    // 0x140c6393e: xor r12, r15
    r12 = t36;

    // 0x140c63941: imul r12, r15
    r12 = t37;

    // 0x140c63945: mov rcx, r12
    rcx = v5142;

    // 0x140c63948: shr rcx, 0x3c
    rcx = t38;

    // 0x140c6394c: mov r13, r12
    r13 = v5142;

    // 0x140c6394f: shr r13, 0x20
    r13 = t39;

    // 0x140c63953: shr r13, cl
    r13 = t40;

    // 0x140c63956: and r14b, sil
    r14 = t41;

    // 0x140c63959: xor r13, r12
    r13 = t42;

    // 0x140c6395c: imul r13, r15
    r13 = t43;

    // 0x140c63960: xor r13, r8
    r13 = t44;

    // 0x140c63975: sete dl
    rdx = t45;

    // 0x140c6397e: mov r15, rdx
    r15 = v5212;

    // 0x140c6398b: mov r14, r11
    r14 = v5005;

    // 0x140c6398e: xor r14, rsi
    r14 = t46;

    // 0x140c63991: imul r14, rsi
    r14 = t47;

    // 0x140c63995: mov rcx, r14
    rcx = v5232;

    // 0x140c63998: shr rcx, 0x3c
    rcx = t48;

    // 0x140c6399c: mov rdx, r14
    rdx = v5232;

    // 0x140c6399f: shr rdx, 0x20
    rdx = t49;

    // 0x140c639a3: shr rdx, cl
    rdx = t50;

    // 0x140c639a6: xor rdx, r14
    rdx = t51;

    // 0x140c639a9: imul rdx, rsi
    rdx = t52;

    // 0x140c639ad: xor rdx, r8
    rdx = t53;

    // 0x140c639b7: mov rcx, rdx
    rcx = v5272;

    // 0x140c639ba: sub rcx, rax
    rcx = t54;

    // 0x140c639bd: sub rcx, rbx
    rcx = t55;

    // 0x140c639c0: sub rcx, rdi
    rcx = v5300;

    // 0x140c639c3: sub rcx, r10
    rcx = v5308;

    // 0x140c639d0: add rax, rcx
    rax = t56;

    // 0x140c639da: add r9, r10
    r9 = v5334;

    // 0x140c639f5: add rcx, rax
    rcx = v5352;

    // 0x140c639fc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3130;

    // 0x140c63a00: mov r8, qword ptr [rbp - 0x50]
    r8 = v2844;

    // 0x140c63a04: sub r8, rdi
    r8 = t57;

    // 0x140c63a07: mov rax, qword ptr [rbp - 0xa0]
    rax = v3973;

    // 0x140c63a1c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2857;

    // 0x140c63a23: add rdi, rax
    rdi = v5394;

    // 0x140c63a50: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t58;

    // 0x140c63a57: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4313;

    // 0x140c63a5e: or rdx, qword ptr [rbp - 0xb8]
    rdx = v4261;

    // 0x140c63a65: imul r10, rdx
    r10 = v5441;

    // 0x140c63a69: mov r9, rdx
    r9 = v5477;

    // 0x140c63a70: add rax, r10
    rax = v5484;

    // 0x140c63a73: sub r8, rax
    r8 = t59;

    // 0x140c63a80: imul rax, rcx
    rax = t60;

    // 0x140c63a84: sub rcx, rdi
    rcx = t61;

    // 0x140c63a87: sub rcx, r10
    rcx = t62;

    // 0x140c63a8a: sub rax, rdi
    rax = t63;

    // 0x140c63a8d: sub rax, r10
    rax = t64;

    // 0x140c63a90: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3022;

    // 0x140c63a94: sub rsi, rdi
    rsi = t65;

    // 0x140c63a97: sub rsi, r10
    rsi = t66;

    // 0x140c63a9d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5531;

    // 0x140c63aa2: sub rax, rcx
    rax = t67;

    // 0x140c63aa5: sub rsi, rcx
    rsi = t68;

    // 0x140c63aa8: mov rdx, r8
    rdx = v5509;

    // 0x140c63aab: sub rdx, rcx
    rdx = t69;

    // 0x140c63aae: add r10, rcx
    r10 = t70;

    // 0x140c63ab6: sub rsi, rax
    rsi = v5593;

    // 0x140c63ab9: sub rdx, rax
    rdx = v5603;

    // 0x140c63abc: add r10, rax
    r10 = v5611;

    // 0x140c63ac4: sub rdx, rsi
    rdx = v5631;

    // 0x140c63ac7: add r10, rsi
    r10 = v5639;

    // 0x140c63ace: mov rdi, rdx
    rdi = v5667;

    // 0x140c63ad1: mov r8, qword ptr [rbp - 0x30]
    r8 = v3063;

    // 0x140c63ad5: mov rcx, r8
    rcx = v5673;

    // 0x140c63ae6: mov rax, rcx
    rax = v5677;

    // 0x140c63aec: mov rsi, rax
    rsi = v5688;

    // 0x140c63aef: add r10, rdi
    r10 = v5659;

    // 0x140c63afd: add rdi, rdx
    rdi = v5689;

    // 0x140c63b00: mov ecx, dword ptr [rbp - 0x20]
    rcx = t71;

    // 0x140c63b03: mov r13, qword ptr [rbp - 0x58]
    r13 = v3007;

    // 0x140c63b07: sub rcx, r13
    rcx = t72;

    // 0x140c63b0a: imul rcx, r9
    rcx = v5731;

    // 0x140c63b0e: add r13, rcx
    r13 = t73;

    // 0x140c63b2b: add rax, rsi
    rax = v5693;

    // 0x140c63b5e: mov r8, rax
    r8 = v5767;

    // 0x140c63b65: mov rdi, rax
    rdi = v5767;

    // 0x140c63ba9: mov r15, rax
    r15 = v5767;

    // 0x140c63c1f: sub r11, r13
    r11 = t74;

    // 0x140c63c22: mov r12, qword ptr [rbp - 0x18]
    r12 = v4733;

    // 0x140c63c26: imul r11, r12
    r11 = v6121;

    // 0x140c63c2a: sub rax, r13
    rax = t75;

    // 0x140c63c2d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3091;

    // 0x140c63c31: sub rsi, r13
    rsi = t76;

    // 0x140c63c34: lea rdx, [r11 + r13]
    rdx = t77;

    // 0x140c63c38: sub rax, r11
    rax = t78;

    // 0x140c63c3b: sub rsi, r11
    rsi = t79;

    // 0x140c63c3e: add r11, rcx
    r11 = t80;

    // 0x140c63c41: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4804;

    // 0x140c63c49: add rdx, rax
    rdx = v6153;

    // 0x140c63c4c: sub rsi, rax
    rsi = v6163;

    // 0x140c63c4f: add r11, rax
    r11 = v6171;

    // 0x140c63c52: mov r8, qword ptr [rbp - 0x10]
    r8 = v5105;

    // 0x140c63c5a: add rdx, rsi
    rdx = v6185;

    // 0x140c63c5d: add r11, rsi
    r11 = v6201;

    // 0x140c63c60: neg r11
    r11 = t81;

    // 0x140c63c63: mov r9, qword ptr [rbp - 0x90]
    r9 = v5219;

    // 0x140c63c6e: add r11, rdx
    r11 = v6215;

    // 0x140c63c7b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2857;

    // 0x140c63c86: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3078;

    // 0x140c63c8d: add rax, rsi
    rax = t82;

    // 0x140c63c90: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3022;

    // 0x140c63c94: sub rax, rdx
    rax = t83;

    // 0x140c63ca1: add rcx, rax
    rcx = t84;

    // 0x140c63ca4: imul rcx, r12
    rcx = v6297;

    // 0x140c63cb2: imul rax, rsi
    rax = t85;

    // 0x140c63cb6: sub rax, rdx
    rax = t86;

    // 0x140c63cb9: sub rax, rcx
    rax = t87;

    // 0x140c63cc6: add r10, rax
    r10 = t88;

    // 0x140c63cc9: mov rdi, rbx
    rdi = v6179;

    // 0x140c63cd0: add r10, rcx
    r10 = v6305;

    // 0x140c63cd3: mov rax, r9
    rax = v6239;

    // 0x140c63cd6: or rax, r8
    rax = v6209;

    // 0x140c63cd9: lea rcx, [r10 + rdx]
    rcx = t89;

    // 0x140c63cdd: mov r8, rdx
    r8 = v6285;

    // 0x140c63ce0: neg r10
    r10 = t90;

    // 0x140c63ce7: add r10, rcx
    r10 = v6364;

    // 0x140c63cea: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4220;

    // 0x140c63cf8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3050;

    // 0x140c63cfc: sub rsi, r8
    rsi = t91;

    // 0x140c63cff: mov r8b, byte ptr [rbp - 4]
    r8 = t92;

    // 0x140c63d03: mov ecx, r8d
    rcx = t93;

    // 0x140c63d09: or cl, bl
    rcx = t94;

    // 0x140c63d15: or r12, rdi
    r12 = v6129;

    // 0x140c63d18: or r12, rax
    r12 = v6430;

    // 0x140c63d22: or r12, rax
    r12 = v6437;

    // 0x140c63d25: imul r12, rsi
    r12 = v6399;

    // 0x140c63d36: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3063;

    // 0x140c63d3a: mov rcx, rdi
    rcx = v6480;

    // 0x140c63d5a: mov eax, r8d
    rax = t95;

    // 0x140c63d5d: or al, byte ptr [rbp - 0x60]
    rax = t96;

    // 0x140c63d66: or rax, r9
    rax = v6524;

    // 0x140c63d6d: imul rdx, rax
    rdx = v6494;

    // 0x140c63d7d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3104;

    // 0x140c63d81: mov r9, rdx
    r9 = v6574;

    // 0x140c63d84: and r9, rax
    r9 = t97;

    // 0x140c63d87: mov rbx, rdi
    rbx = v6480;

    // 0x140c63d94: shr rdx, 0x1c
    rdx = t98;

    // 0x140c63d98: and rdx, rax
    rdx = t99;

    // 0x140c63d9b: mov rax, r9
    rax = v6578;

    // 0x140c63da2: mov r14, rax
    r14 = v6624;

    // 0x140c63da9: mov r8, r9
    r8 = v6578;

    // 0x140c63db0: mov rax, r8
    rax = v6643;

    // 0x140c63db7: mov rsi, rdx
    rsi = v6615;

    // 0x140c63dbe: mov rcx, rsi
    rcx = v6658;

    // 0x140c63dc5: add rcx, r14
    rcx = v6628;

    // 0x140c63dc8: mov r13, rcx
    r13 = v6671;

    // 0x140c63dcb: add rcx, rax
    rcx = v6649;

    // 0x140c63dce: add r12, qword ptr [rbp - 0x40]
    r12 = t100;

    // 0x140c63e2e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3063;

    // 0x140c63e42: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3104;

    // 0x140c63e46: shr rdi, 0x38
    rdi = t101;

    // 0x140c63e56: mov rsi, rax
    rsi = v6717;

    // 0x140c63e91: mov r8, qword ptr [rbp - 0x110]
    r8 = v3331;

    // 0x140c63e98: mov r9, qword ptr [rbp - 0x100]
    r9 = v3529;

    // 0x140c63e9f: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3795;

    // 0x140c63ee3: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x140c63eea: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5375;

    // 0x140c63ef1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5695;

    // 0x140c63f01: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6689;

    // 0x140c63f0c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6553;

    // 0x140c63f17: mov rdx, rax
    rdx = v7145;

    // 0x140c63f38: mov rax, qword ptr [rbp - 0x38]
    rax = v3104;

    // 0x140c63f3c: sub rax, r15
    rax = t102;

    // 0x140c63f3f: imul rax, qword ptr [rbp - 0x70]
    rax = v7268;

    // 0x140c63f44: add rax, r15
    rax = t103;

    // 0x140c63f47: mov r12, r15
    r12 = v7259;

    // 0x140c63f5f: mov r13, qword ptr [rbp - 0x118]
    r13 = v3117;

    // 0x140c63f66: sub r13, rcx
    r13 = t104;

    // 0x140c63f73: add r13, rax
    r13 = t105;

    // 0x140c63f76: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3037;

    // 0x140c63f7d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2831;

    // 0x140c63f95: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3973;

    // 0x140c63fc0: add rcx, rsi
    rcx = v7303;

    // 0x140c63fc6: mov r15, qword ptr [rbp - 0x40]
    r15 = v3022;

    // 0x140c63fca: add r15, rax
    r15 = t106;

    // 0x140c63fcd: imul r15, qword ptr [rbp - 0x50]
    r15 = v7386;

    // 0x140c63fdc: mov r11, qword ptr [rbp - 0x98]
    r11 = v3078;

    // 0x140c63fe3: imul r10, r11
    r10 = t107;

    // 0x140c63fe7: sub r11, rcx
    r11 = t108;

    // 0x140c63fea: add r11, qword ptr [rbp - 0x20]
    r11 = t109;

    // 0x140c63fee: sub r11, r15
    r11 = t110;

    // 0x140c63ffb: add rbx, r11
    rbx = t111;

    // 0x140c63ffe: imul rbx, qword ptr [rbp - 0x18]
    rbx = v7432;

    // 0x140c64003: sub r10, rcx
    r10 = t112;

    // 0x140c64006: sub r10, r15
    r10 = t113;

    // 0x140c64009: sub r10, rbx
    r10 = t114;

    // 0x140c64016: add r11, r10
    r11 = t115;

    // 0x140c64019: mov r10, qword ptr [rbp - 0x80]
    r10 = v4804;

    // 0x140c64021: sub rax, r15
    rax = t116;

    // 0x140c64024: sub rax, rbx
    rax = t117;

    // 0x140c64027: sub rax, r11
    rax = v7492;

    // 0x140c6402a: add rax, r12
    rax = t118;

    // 0x140c6402d: add rsi, r15
    rsi = v7394;

    // 0x140c64030: sub r13, rsi
    r13 = t119;

    // 0x140c64033: add r15, rcx
    r15 = t120;

    // 0x140c64036: sub r13, rbx
    r13 = t121;

    // 0x140c64039: add r15, rbx
    r15 = t122;

    // 0x140c6403c: sub r13, r11
    r13 = v7540;

    // 0x140c6403f: add r15, r11
    r15 = v7548;

    // 0x140c64042: mov r12, qword ptr [rbp - 0x10]
    r12 = v5105;

    // 0x140c6404a: sub r13, rax
    r13 = v7556;

    // 0x140c6404d: add r15, rax
    r15 = v7564;

    // 0x140c6405a: add rax, r15
    rax = t123;

    // 0x140c6405d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5219;

    // 0x140c64068: add rax, r13
    rax = v7596;

    // 0x140c6406b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x140c64079: add r14, r8
    r14 = v7334;

    // 0x140c6407c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3037;

    // 0x140c64083: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4835;

    // 0x140c6408d: sub rcx, r8
    rcx = v7643;

    // 0x140c6409d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4313;

    // 0x140c640a8: sub rcx, rax
    rcx = v7651;

    // 0x140c640ab: mov rsi, rcx
    rsi = v7675;

    // 0x140c640bb: add rax, r14
    rax = v7631;

    // 0x140c640c2: add rax, rcx
    rax = v7695;

    // 0x140c640e3: add rsi, rcx
    rsi = v7727;

    // 0x140c640ed: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2831;

    // 0x140c640f4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3810;

    // 0x140c6410f: add rax, rcx
    rax = v7762;

    // 0x140c64130: add rsi, rcx
    rsi = v7804;

    // 0x140c64152: add rcx, rax
    rcx = v7841;

    // 0x140c6415c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4382;

    // 0x140c64163: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5272;

    // 0x140c6416a: sub rsi, rcx
    rsi = t124;

    // 0x140c64177: add rax, rsi
    rax = t125;

    // 0x140c6417d: mov rsi, rcx
    rsi = v7884;

    // 0x140c64191: add rcx, rax
    rcx = v7896;

    // 0x140c641a5: add rax, r9
    rax = v7927;

    // 0x140c641a8: imul rax, qword ptr [rbp - 0xb8]
    rax = v7929;

    // 0x140c641c4: sub r9, rcx
    r9 = v7941;

    // 0x140c641d4: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7973;

    // 0x140c641ed: sub r9, rdi
    r9 = v7985;

    // 0x140c64201: sub r9, r8
    r9 = v8007;

    // 0x140c64215: add rdx, r11
    rdx = v7639;

    // 0x140c6421b: add rdx, rcx
    rdx = v8059;

    // 0x140c64221: add rdx, rdi
    rdx = v8075;

    // 0x140c64224: add rdx, r8
    rdx = v8083;

    // 0x140c64227: add rdx, r10
    rdx = v8091;

    // 0x140c6423b: mov r12, r15
    r12 = v7618;

    // 0x140c64245: pop rbp
    rbp = v2057;

    // 0x1403d396b: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7160;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6245;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6380;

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
    r9 = v7195;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7208;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7280;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7610;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8209;

    // 0x14001603c: mov rax, rcx
    rax = v8153;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8153;

    // 0x140016056: imul r10, r9
    r10 = t126;

    // 0x14001605a: mov rbx, r10
    rbx = v8297;

    // 0x14001605d: shr rbx, 0x20
    rbx = t127;

    // 0x140016061: mov rcx, r10
    rcx = v8297;

    // 0x140016064: shr rcx, 0x3c
    rcx = t128;

    // 0x140016068: shr rbx, cl
    rbx = t129;

    // 0x14001606b: xor rbx, r10
    rbx = t130;

    // 0x14001606e: imul rbx, r9
    rbx = t131;

    // 0x140016072: xor rbx, rax
    rbx = t132;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t133;

    // 0x140016099: xor rdi, rax
    rdi = t134;

    // 0x14001609c: xor rdi, rcx
    rdi = t135;

    // 0x14001609f: imul rbx, rdx
    rbx = t136;

    // 0x1400160aa: sub rax, rbx
    rax = t137;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8372;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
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
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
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

    // 0x14038fbdd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400af000: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400af00e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400af020: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400af032: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400af047: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140c6315c: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c6316b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x7a;
    *(uint8_t*)0x7fff001fedae = 0xa9;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xf5;
    *(uint8_t*)0x7fff001fedaa = 0xb;
    *(uint8_t*)0x7fff001feda9 = 0x1f;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x140c63177: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t222;
    *(uint8_t*)0x7fff001fede6 = t223;
    *(uint8_t*)0x7fff001fede5 = t224;
    *(uint8_t*)0x7fff001fede4 = t225;
    *(uint8_t*)0x7fff001fede3 = t226;
    *(uint8_t*)0x7fff001fede2 = t227;
    *(uint8_t*)0x7fff001fede1 = t228;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x140c6319c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5b02c25adf8e38e;

    // 0x140c631a5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x140c631be: cmp r11, rax
    *(bytes<0>*)<sym> = 0x563fa16a2492683a;

    // 0x140c631c5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2919;

    // 0x140c631d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x563fa16a24926839;

    // 0x140c6320d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t229;
    *(uint8_t*)0x7fff001fedde = t230;
    *(uint8_t*)0x7fff001feddd = t231;
    *(uint8_t*)0x7fff001feddc = t232;
    *(uint8_t*)0x7fff001feddb = t233;
    *(uint8_t*)0x7fff001fedda = t234;
    *(uint8_t*)0x7fff001fedd9 = t235;
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x140c6321b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t236;
    *(uint8_t*)0x7fff001fedf6 = t237;
    *(uint8_t*)0x7fff001fedf5 = t238;
    *(uint8_t*)0x7fff001fedf4 = t239;
    *(uint8_t*)0x7fff001fedf3 = t240;
    *(uint8_t*)0x7fff001fedf2 = t241;
    *(uint8_t*)0x7fff001fedf1 = t242;
    *(uint64_t*)0x7fff001fedf0 = v3022;

    // 0x140c6322f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x140c6323e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t243;
    *(uint8_t*)0x7fff001fedce = t244;
    *(uint8_t*)0x7fff001fedcd = t245;
    *(uint8_t*)0x7fff001fedcc = t246;
    *(uint8_t*)0x7fff001fedcb = t247;
    *(uint8_t*)0x7fff001fedca = t248;
    *(uint8_t*)0x7fff001fedc9 = t249;
    *(uint64_t*)0x7fff001fedc8 = v3050;

    // 0x140c6324a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3063;

    // 0x140c6325e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t250;
    *(uint8_t*)0x7fff001fed9e = t251;
    *(uint8_t*)0x7fff001fed9d = t252;
    *(uint8_t*)0x7fff001fed9c = t253;
    *(uint8_t*)0x7fff001fed9b = t254;
    *(uint8_t*)0x7fff001fed9a = t255;
    *(uint8_t*)0x7fff001fed99 = t256;
    *(uint64_t*)0x7fff001fed98 = v3078;

    // 0x140c6326d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t257;
    *(uint8_t*)0x7fff001fee16 = t258;
    *(uint8_t*)0x7fff001fee15 = t259;
    *(uint8_t*)0x7fff001fee14 = t260;
    *(uint8_t*)0x7fff001fee13 = t261;
    *(uint8_t*)0x7fff001fee12 = t262;
    *(uint8_t*)0x7fff001fee11 = t263;
    *(uint64_t*)0x7fff001fee10 = v3091;

    // 0x140c63279: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t264;
    *(uint8_t*)0x7fff001fedfe = t265;
    *(uint8_t*)0x7fff001fedfd = t266;
    *(uint8_t*)0x7fff001fedfc = t267;
    *(uint8_t*)0x7fff001fedfb = t268;
    *(uint8_t*)0x7fff001fedfa = t269;
    *(uint8_t*)0x7fff001fedf9 = t270;
    *(uint64_t*)0x7fff001fedf8 = v3104;

    // 0x140c63285: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t271;
    *(uint8_t*)0x7fff001fed1e = t272;
    *(uint8_t*)0x7fff001fed1d = t273;
    *(uint8_t*)0x7fff001fed1c = t274;
    *(uint8_t*)0x7fff001fed1b = t275;
    *(uint8_t*)0x7fff001fed1a = t276;
    *(uint8_t*)0x7fff001fed19 = t277;
    *(uint64_t*)0x7fff001fed18 = v3117;

    // 0x140c63294: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3130;

    // 0x140c632aa: mov qword ptr [r15 + rsi], r14
    *(uint8_t*)0x7fff001fed0f = t278;
    *(uint8_t*)0x7fff001fed0e = t279;
    *(uint8_t*)0x7fff001fed0d = t280;
    *(uint8_t*)0x7fff001fed0c = t281;
    *(uint8_t*)0x7fff001fed0b = t282;
    *(uint8_t*)0x7fff001fed0a = t283;
    *(uint8_t*)0x7fff001fed09 = t284;
    *(uint64_t*)0x7fff001fed08 = v3035;

    // 0x140c632df: mov dword ptr [r10 + rsi], edx
    *(uint8_t*)0x7fff001fed0b = t261;
    *(uint8_t*)0x7fff001fed0a = t262;
    *(uint8_t*)0x7fff001fed09 = t263;
    *(uint32_t*)0x7fff001fed08 = t285;

    // 0x140c632ed: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t286;
    *(uint8_t*)0x7fff001fed6e = t287;
    *(uint8_t*)0x7fff001fed6d = t288;
    *(uint8_t*)0x7fff001fed6c = t289;
    *(uint8_t*)0x7fff001fed6b = t290;
    *(uint8_t*)0x7fff001fed6a = t291;
    *(uint8_t*)0x7fff001fed69 = t292;
    *(uint64_t*)0x7fff001fed68 = v3076;

    // 0x140c63350: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3331;

    // 0x140c63361: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xee72f363048b5243;

    // 0x140c63374: cmp r11, r15
    *(bytes<0>*)<sym> = 0xee72f363048b5244;

    // 0x140c633f3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3381;

    // 0x140c633fa: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t293;
    *(uint8_t*)0x7fff001fed36 = t294;
    *(uint8_t*)0x7fff001fed35 = t295;
    *(uint8_t*)0x7fff001fed34 = t296;
    *(uint8_t*)0x7fff001fed33 = t297;
    *(uint8_t*)0x7fff001fed32 = t298;
    *(uint8_t*)0x7fff001fed31 = t299;
    *(uint64_t*)0x7fff001fed30 = v3529;

    // 0x140c63430: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140c634dc: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3795;

    // 0x140c634e6: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x1f;
    *(uint8_t*)0x7fff001fed16 = 0xf5;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0x1a;
    *(uint8_t*)0x7fff001fed13 = 0xfc;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0x5a;
    *(uint64_t*)0x7fff001fed10 = v3810;

    // 0x140c6353c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x755e9bcd4fb40a63;

    // 0x140c63571: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3973;

    // 0x140c635bb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xf1;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0xe3;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0x63;
    *(uint64_t*)0x7fff001fed50 = v4062;

    // 0x140c63626: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x33;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0xf;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0xfe;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0x17;
    *(uint64_t*)0x7fff001fed58 = v4180;

    // 0x140c63647: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa9;
    *(uint8_t*)0x7fff001fed66 = 0x9f;
    *(uint8_t*)0x7fff001fed65 = 0xd8;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v4220;

    // 0x140c63664: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4261;

    // 0x140c63692: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4313;

    // 0x140c636c5: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x76;
    *(uint8_t*)0x7fff001fed2e = 0xa1;
    *(uint8_t*)0x7fff001fed2d = 0xd1;
    *(uint8_t*)0x7fff001fed2c = 0xc5;
    *(uint8_t*)0x7fff001fed2b = 0x95;
    *(uint8_t*)0x7fff001fed2a = 0x80;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v4382;

    // 0x140c637cf: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xcd;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0xb0;
    *(uint8_t*)0x7fff001fedbc = 0x68;
    *(uint8_t*)0x7fff001fedbb = 0x92;
    *(uint8_t*)0x7fff001fedba = 0x70;
    *(uint8_t*)0x7fff001fedb9 = 0xf6;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x140c637ee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4733;

    // 0x140c63826: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x140c63834: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xbf;
    *(uint8_t*)0x7fff001fed46 = 0xaa;
    *(uint8_t*)0x7fff001fed45 = 0xf6;
    *(uint8_t*)0x7fff001fed44 = 0x14;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0x6d;
    *(uint8_t*)0x7fff001fed41 = 0x81;
    *(uint64_t*)0x7fff001fed40 = v4835;

    // 0x140c63922: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5105;

    // 0x140c6396d: cmp r13, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x140c639b0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t301;
    *(uint8_t*)0x7fff001fed4e = t302;
    *(uint8_t*)0x7fff001fed4d = t303;
    *(uint8_t*)0x7fff001fed4c = t304;
    *(uint8_t*)0x7fff001fed4b = t305;
    *(uint8_t*)0x7fff001fed4a = t306;
    *(uint8_t*)0x7fff001fed49 = t307;
    *(uint64_t*)0x7fff001fed48 = v5272;

    // 0x140c639ee: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5219;

    // 0x140c639f8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x7c;
    *(uint8_t*)0x7fff001fee0e = 0x78;
    *(uint8_t*)0x7fff001fee0d = 0x14;
    *(uint8_t*)0x7fff001fee0c = 0x74;
    *(uint8_t*)0x7fff001fee0b = 0x47;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0x67;
    *(uint64_t*)0x7fff001fee08 = v5375;

    // 0x140c63a6c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5477;

    // 0x140c63af2: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t308;
    *(uint8_t*)0x7fff001fedee = t309;
    *(uint8_t*)0x7fff001feded = t310;
    *(uint8_t*)0x7fff001fedec = t311;
    *(uint8_t*)0x7fff001fedeb = t312;
    *(uint8_t*)0x7fff001fedea = t313;
    *(uint8_t*)0x7fff001fede9 = t314;
    *(uint64_t*)0x7fff001fede8 = v5695;

    // 0x140c63b00: mov ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t285;

    // 0x140c63b74: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63b7c: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bb4: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bc2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bcc: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63bdd: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63c82: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x57;
    *(uint8_t*)0x7fff001fee16 = 0xb;
    *(uint8_t*)0x7fff001fee15 = 0x50;
    *(uint8_t*)0x7fff001fee14 = 0x3e;
    *(uint8_t*)0x7fff001fee13 = 0x34;
    *(uint8_t*)0x7fff001fee12 = 0xf8;
    *(uint8_t*)0x7fff001fee11 = 0xd4;
    *(uint64_t*)0x7fff001fee10 = v6257;

    // 0x140c63d03: mov ecx, r8d
    *(bytes<0>*)<sym> = t315;

    // 0x140c63d5a: mov eax, r8d
    *(bytes<0>*)<sym> = t315;

    // 0x140c63d69: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6531;

    // 0x140c63d74: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6553;

    // 0x140c63da5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6624;

    // 0x140c63dd2: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t316;
    *(uint8_t*)0x7fff001fedd6 = t317;
    *(uint8_t*)0x7fff001fedd5 = t318;
    *(uint8_t*)0x7fff001fedd4 = t319;
    *(uint8_t*)0x7fff001fedd3 = t320;
    *(uint8_t*)0x7fff001fedd2 = t321;
    *(uint8_t*)0x7fff001fedd1 = t322;
    *(uint64_t*)0x7fff001fedd0 = v6689;

    // 0x140c63e13: mov dword ptr [rbp - 4], r12d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x140c63e25: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63e5f: cmp qword ptr [rbp - 0x58], r13
    *(bytes<0>*)<sym> = v6624;

    // 0x140c63e66: cmp rax, r13
    *(bytes<0>*)<sym> = v6717;

    // 0x140c63e87: cmp r14d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x5d5b2530;

    // 0x140c63ea6: mov qword ptr [rbx + r8], r9
    *(uint8_t*)0x7fff001ff00f = t323;
    *(uint8_t*)0x7fff001ff00e = t324;
    *(uint8_t*)0x7fff001ff00d = t325;
    *(uint8_t*)0x7fff001ff00c = t326;
    *(uint8_t*)0x7fff001ff00b = t327;
    *(uint8_t*)0x7fff001ff00a = t328;
    *(uint8_t*)0x7fff001ff009 = t329;
    *(uint64_t*)0x7fff001ff008 = v7003;

    // 0x140c63ec6: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63ed1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c63ee0: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x697c7f81;

    // 0x140c63eee: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x78;
    *(uint8_t*)0x7fff001fee45 = 0x14;
    *(uint8_t*)0x7fff001fee44 = 0x74;
    *(uint8_t*)0x7fff001fee43 = 0x47;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x67;
    *(uint64_t*)0x7fff001fee40 = v7147;

    // 0x140c63ef5: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v7160;

    // 0x140c63ef9: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v6245;

    // 0x140c63efd: mov qword ptr [rax + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
    *(uint64_t*)0x7fff001fee90 = v6380;

    // 0x140c63f05: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v7195;

    // 0x140c63f10: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7208;

    // 0x140c63f4a: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
    *(uint64_t*)0x7fff001fef98 = v7280;

    // 0x140c64072: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
    *(uint64_t*)0x7fff001fefb0 = v7610;

    // 0x140c640e6: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7739;

    // 0x140c64133: mov qword ptr [r15 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7816;

    // 0x140c64155: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7843;

    // 0x140c64194: mov qword ptr [r15 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7908;

    // 0x1403d396e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3973;

    // 0x1403d397b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1403d397f;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t372;
    *(uint8_t*)0x7fff001feff6 = t373;
    *(uint8_t*)0x7fff001feff5 = t374;
    *(uint8_t*)0x7fff001feff4 = t375;
    *(uint8_t*)0x7fff001feff3 = t376;
    *(uint8_t*)0x7fff001feff2 = t377;
    *(uint8_t*)0x7fff001feff1 = t378;
    *(uint64_t*)0x7fff001feff0 = v8165;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t379;
    *(uint8_t*)0x7fff001fefee = t380;
    *(uint8_t*)0x7fff001fefed = t381;
    *(uint8_t*)0x7fff001fefec = t382;
    *(uint8_t*)0x7fff001fefeb = t383;
    *(uint8_t*)0x7fff001fefea = t384;
    *(uint8_t*)0x7fff001fefe9 = t385;
    *(uint64_t*)0x7fff001fefe8 = v8173;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t386;
    *(uint8_t*)0x7fff001fefe6 = t387;
    *(uint8_t*)0x7fff001fefe5 = t388;
    *(uint8_t*)0x7fff001fefe4 = t389;
    *(uint8_t*)0x7fff001fefe3 = t390;
    *(uint8_t*)0x7fff001fefe2 = t391;
    *(uint8_t*)0x7fff001fefe1 = t392;
    *(uint64_t*)0x7fff001fefe0 = v8205;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t393;
    *(uint8_t*)0x7fff001fefde = t394;
    *(uint8_t*)0x7fff001fefdd = t395;
    *(uint8_t*)0x7fff001fefdc = t396;
    *(uint8_t*)0x7fff001fefdb = t397;
    *(uint8_t*)0x7fff001fefda = t398;
    *(uint8_t*)0x7fff001fefd9 = t399;
    *(uint64_t*)0x7fff001fefd8 = v8203;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x9f = t400;
    *(uint8_t*)0x9e = t401;
    *(uint8_t*)0x9d = t402;
    *(uint8_t*)0x9c = t403;
    *(uint8_t*)0x9b = t404;
    *(uint8_t*)0x9a = t405;
    *(uint8_t*)0x99 = t406;
    *(uint64_t*)0x98 = v8159;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xf69f0ebd335a9188: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t407;
    *(uint8_t*)0xf69f0ebd335a9188 = t407;

    // 0xf69f0ebd335a918a: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t408;
    *(uint8_t*)0xf69f0ebd335a9188 = t408;

    // 0xf69f0ebd335a918c: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t409;
    *(uint8_t*)0xf69f0ebd335a9188 = t409;

    // 0xf69f0ebd335a918e: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t410;
    *(uint8_t*)0xf69f0ebd335a9188 = t410;

    // 0xf69f0ebd335a9190: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t411;
    *(uint8_t*)0xf69f0ebd335a9188 = t411;

    // 0xf69f0ebd335a9192: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t412;
    *(uint8_t*)0xf69f0ebd335a9188 = t412;

    // 0xf69f0ebd335a9194: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t413;
    *(uint8_t*)0xf69f0ebd335a9188 = t413;

    // 0xf69f0ebd335a9196: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t414;
    *(uint8_t*)0xf69f0ebd335a9188 = t414;

    // 0xf69f0ebd335a9198: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t415;
    *(uint8_t*)0xf69f0ebd335a9188 = t415;

    // 0xf69f0ebd335a919a: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t416;
    *(uint8_t*)0xf69f0ebd335a9188 = t416;

    // 0xf69f0ebd335a919c: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t417;
    *(uint8_t*)0xf69f0ebd335a9188 = t417;

    // 0xf69f0ebd335a919e: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t418;
    *(uint8_t*)0xf69f0ebd335a9188 = t418;

    // 0xf69f0ebd335a91a0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t419;
    *(uint8_t*)0xf69f0ebd335a9188 = t419;

    // 0xf69f0ebd335a91a2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t420;
    *(uint8_t*)0xf69f0ebd335a9188 = t420;

    // 0xf69f0ebd335a91a4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t421;
    *(uint8_t*)0xf69f0ebd335a9188 = t421;

    // 0xf69f0ebd335a91a6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t422;
    *(uint8_t*)0xf69f0ebd335a9188 = t422;

    // 0xf69f0ebd335a91a8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t423;
    *(uint8_t*)0xf69f0ebd335a9188 = t423;

    // 0xf69f0ebd335a91aa: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t424;
    *(uint8_t*)0xf69f0ebd335a9188 = t424;

    // 0xf69f0ebd335a91ac: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t425;
    *(uint8_t*)0xf69f0ebd335a9188 = t425;

    // 0xf69f0ebd335a91ae: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t426;
    *(uint8_t*)0xf69f0ebd335a9188 = t426;

    // 0xf69f0ebd335a91b0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t427;
    *(uint8_t*)0xf69f0ebd335a9188 = t427;

    // 0xf69f0ebd335a91b2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t428;
    *(uint8_t*)0xf69f0ebd335a9188 = t428;

    // 0xf69f0ebd335a91b4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t429;
    *(uint8_t*)0xf69f0ebd335a9188 = t429;

    // 0xf69f0ebd335a91b6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t430;
    *(uint8_t*)0xf69f0ebd335a9188 = t430;

    // 0xf69f0ebd335a91b8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t431;
    *(uint8_t*)0xf69f0ebd335a9188 = t431;

    // 0xf69f0ebd335a91ba: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t432;
    *(uint8_t*)0xf69f0ebd335a9188 = t432;

    // 0xf69f0ebd335a91bc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t433;
    *(uint8_t*)0xf69f0ebd335a9188 = t433;

    // 0xf69f0ebd335a91be: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t434;
    *(uint8_t*)0xf69f0ebd335a9188 = t434;

    // 0xf69f0ebd335a91c0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t435;
    *(uint8_t*)0xf69f0ebd335a9188 = t435;

    // 0xf69f0ebd335a91c2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t436;
    *(uint8_t*)0xf69f0ebd335a9188 = t436;

    // 0xf69f0ebd335a91c4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t437;
    *(uint8_t*)0xf69f0ebd335a9188 = t437;

    // 0xf69f0ebd335a91c6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t438;
    *(uint8_t*)0xf69f0ebd335a9188 = t438;

    // 0xf69f0ebd335a91c8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t439;
    *(uint8_t*)0xf69f0ebd335a9188 = t439;

    // 0xf69f0ebd335a91ca: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t440;
    *(uint8_t*)0xf69f0ebd335a9188 = t440;

    // 0xf69f0ebd335a91cc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t441;
    *(uint8_t*)0xf69f0ebd335a9188 = t441;

    // 0xf69f0ebd335a91ce: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t442;
    *(uint8_t*)0xf69f0ebd335a9188 = t442;

    // 0xf69f0ebd335a91d0: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t443;
    *(uint8_t*)0xf69f0ebd335a9188 = t443;

    // 0xf69f0ebd335a91d2: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t444;
    *(uint8_t*)0xf69f0ebd335a9188 = t444;

    // 0xf69f0ebd335a91d4: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t445;
    *(uint8_t*)0xf69f0ebd335a9188 = t445;

    // 0xf69f0ebd335a91d6: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t446;
    *(uint8_t*)0xf69f0ebd335a9188 = t446;

    // 0xf69f0ebd335a91d8: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t447;
    *(uint8_t*)0xf69f0ebd335a9188 = t447;

    // 0xf69f0ebd335a91da: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t448;
    *(uint8_t*)0xf69f0ebd335a9188 = t448;

    // 0xf69f0ebd335a91dc: add byte ptr [rax], al
    *(uint8_t*)0xf69f0ebd335a9188 = t449;
    *(uint8_t*)0xf69f0ebd335a9188 = t449;
```
