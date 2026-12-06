# Devirtualized pseudocode — chain driver_1403ba5fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba5fe` |
| seed | `0xbea7fe43ec655c8a` |
| insns_emulated | `4000` |
| expected_insns | `1230` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1528` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1148 |
| raw mem_writes | 6786 |
| stmts after lifting | 7934 |
| constant-only writes before fold | 6653 |
| constant-only writes after fold  | 6653 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6125 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152a
```

## CSE common sub-expressions

```
    t1 = (v2925 ^ v2923)
    t2 = (v2927 * v2923)
    t3 = (v2938 >> 0x3c)
    t4 = (v2947 >> 0x20)
    t5 = (v2949 >> (zext<64>(extract<7:0>(v2940)) & 0x3f))
    t6 = (v2956 ^ v2934)
    t7 = (v2963 * v2923)
    t8 = (v2976 ^ v2974)
    t9 = (v2978 * v2974)
   t10 = (v2989 >> 0x3c)
   t11 = (v2998 >> 0x20)
   t12 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
   t13 = (v3007 ^ v2985)
   t14 = (v3014 * v2974)
   t15 = (v3021 ^ v2970)
   t16 = (v3034 ^ v3032)
   t17 = (v3036 * v3032)
   t18 = (v3047 >> 0x3c)
   t19 = (v3056 >> 0x20)
   t20 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t21 = (v3072 + v3025)
   t22 = (v3065 ^ v3043)
   t23 = (v3082 * v3032)
   t24 = (v3089 ^ v2970)
   t25 = (v3102 ^ v3100)
   t26 = (v3104 * v3100)
   t27 = (v3115 >> 0x3c)
   t28 = (v3124 >> 0x20)
   t29 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t30 = (v3140 ^ v3093)
   t31 = (v3133 ^ v3111)
   t32 = (v3149 * v3100)
   t33 = (v3156 ^ v2970)
   t34 = (v3167 ^ v3160)
   t35 = (v3189 * v3176)
   t36 = (v3169 | v3142)
   t37 = concat(0x0, ((v3220 == 1) ? 0x1 : 0x0))
   t38 = (v2805 ^ v3224)
   t39 = (v3226 * v3224)
   t40 = (v3237 >> 0x3c)
   t41 = (v3246 >> 0x20)
   t42 = (v3248 >> (zext<64>(extract<7:0>(v3239)) & 0x3f))
   t43 = (v3255 ^ v3233)
   t44 = (v3262 * v3224)
   t45 = (v3269 ^ v2970)
   t46 = concat(0x0, ((v3288 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3294)
   t48 = (v3295 * v3074)
   t49 = (v3317 + v3302)
   t50 = zext<?>(v3338)
   t51 = (v3339 + v3352)
   t52 = (v3356 & v3352)
   t53 = concat(0x0, ((v3376 == 1) ? 0x1 : 0x0))
   t54 = (0x3f + v3339)
   t55 = zext<?>(v3394)
   t56 = (v3384 | v3365)
   t57 = (v3354 - v3403)
   t58 = (v3421 & v3352)
   t59 = zext<?>(v3444)
   t60 = (v3883 * v3881)
   t61 = (v3889 + v3885)
   t62 = (v3903 * v3868)
   t63 = (v3905 - v3899)
   t64 = (v3445 << 0x29)
   t65 = (v3940 | v3429)
   t66 = (v3885 - v3921)
   t67 = (v3965 + 0x600000000400)
   t68 = (v3992 * v3947)
   t69 = (v4017 * v3339)
   t70 = (v4229 * v4146)
   t71 = zext<?>(v4235)
   t72 = zext<?>(v4238)
   t73 = zext<?>(v4246)
   t74 = zext<?>(v4251)
   t75 = (v4279 >> 0x18)
   t76 = zext<?>(v4288)
   t77 = zext<?>(v4291)
   t78 = concat(0x0, (((~(v4308) & ~(v4312)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4316)
   t80 = zext<?>(v4325)
   t81 = (v4326 << 0x18)
   t82 = (v4330 | v4252)
   t83 = zext<?>(v4344)
   t84 = (v4359 >> 0x30)
   t85 = zext<?>(v4379)
   t86 = concat(0x0, (((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4434)
   t88 = zext<?>(v4443)
   t89 = concat(0x0, ((v4466 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4470)
   t91 = zext<?>(v4478)
   t92 = zext<?>(v4486)
   t93 = (v4487 << 0x30)
   t94 = (v4337 & v4502)
   t95 = (v4504 - v4511)
   t96 = (v4513 + v4495)
   t97 = (v4537 + v3191)
   t98 = zext<?>(v4564)
   t99 = zext<?>(v4579)
  t100 = zext<?>(v4582)
  t101 = zext<?>(v4590)
  t102 = (v4614 >> 0x13)
  t103 = (v4539 >> 0x12)
  t104 = zext<?>(v4655)
  t105 = zext<?>(v4695)
  t106 = zext<?>(v4704)
  t107 = zext<?>(v4712)
  t108 = (v4727 - v4729)
  t109 = (v4752 - v4739)
  t110 = (v4768 + v4760)
  t111 = (v4739 + v4729)
  t112 = zext<?>(v4803)
  t113 = zext<?>(v4806)
  t114 = concat(0x0, (((~(v4854) & ~(v4858)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4862)
  t116 = (v4871 << 0x18)
  t117 = (v4881 | v4807)
  t118 = zext<?>(v4904)
  t119 = zext<?>(v4913)
  t120 = concat(0x0, (((~(v4930) & ~(v4934)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4938)
  t122 = zext<?>(v4947)
  t123 = concat(0x0, ((v4970 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v4974)
  t125 = zext<?>(v4982)
  t126 = zext<?>(v4990)
  t127 = (v4888 & v4999)
  t128 = (v4991 << 0x30)
  t129 = (v5001 - v4729)
  t130 = (v5015 + v5008)
  t131 = (v5565 * v4146)
  t132 = (v5578 ^ v5576)
  t133 = (v5582 * v5576)
  t134 = (v5593 >> 0x3c)
  t135 = (v5602 >> 0x20)
  t136 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t137 = (v5611 ^ v5589)
  t138 = (v5627 ^ v5625)
  t139 = (v5629 * v5625)
  t140 = (v5640 >> 0x3c)
  t141 = (v5649 >> 0x20)
  t142 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t143 = (v5618 * v5576)
  t144 = (v5658 ^ v5636)
  t145 = (v5669 * v5625)
  t146 = (v5665 ^ v5676)
  t147 = (v5689 ^ v5687)
  t148 = (v5702 * v5687)
  t149 = (v5713 >> 0x3c)
  t150 = (v5722 >> 0x20)
  t151 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t152 = (v5738 ^ v5680)
  t153 = (v5731 ^ v5709)
  t154 = (v5747 * v5687)
  t155 = (v5754 ^ v5676)
  t156 = (v5776 ^ v5758)
  t157 = (v5778 | v5740)
  t158 = concat(0x0, ((v5815 == 1) ? 0x1 : 0x0))
  t159 = (v5821 ^ v5819)
  t160 = (v5823 * v5819)
  t161 = (v5834 >> 0x3c)
  t162 = (v5843 >> 0x20)
  t163 = (v5845 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
  t164 = (v5852 ^ v5830)
  t165 = (v5859 * v5819)
  t166 = (v5866 ^ v5676)
  t167 = concat(0x0, ((v5885 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5891)
  t169 = (v5892 * v5555)
  t170 = (v5910 + v5795)
  t171 = (v5973 ^ v5975)
  t172 = -(v6001)
  t173 = (v6024 - v5999)
  t174 = -(v6036)
  t175 = zext<?>(v6056)
  t176 = zext<?>(v6082)
  t177 = concat(0xffffff, ((v6088 == 0) ? 0x1 : 0x0))
  t178 = (v6083 << 0x29)
  t179 = (v6093 | v5977)
  t180 = (v6109 ^ v6107)
  t181 = (v6113 * v6107)
  t182 = (v6124 >> 0x3c)
  t183 = (v6133 >> 0x20)
  t184 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
  t185 = (v6142 ^ v6120)
  t186 = (v6158 ^ v6156)
  t187 = (v6160 * v6156)
  t188 = (v6171 >> 0x3c)
  t189 = (v6180 >> 0x20)
  t190 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t191 = (v6149 * v6107)
  t192 = (v6189 ^ v6167)
  t193 = (v6200 * v6156)
  t194 = (v6207 ^ v6196)
  t195 = (v6220 ^ v6218)
  t196 = (v6222 * v6218)
  t197 = (v6233 >> 0x3c)
  t198 = (v6242 >> 0x20)
  t199 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
  t200 = (v6258 ^ v6211)
  t201 = (v6251 ^ v6229)
  t202 = (v6267 * v6218)
  t203 = (v6274 ^ v6196)
  t204 = (v6285 ^ v6278)
  t205 = (v6287 | v6260)
  t206 = (v6111 ^ v6301)
  t207 = (v6303 * v6301)
  t208 = (v6314 >> 0x3c)
  t209 = (v6323 >> 0x20)
  t210 = (v6325 >> (zext<64>(extract<7:0>(v6316)) & 0x3f))
  t211 = (v6332 ^ v6310)
  t212 = (v6339 * v6301)
  t213 = (v6346 ^ v6196)
  t214 = (v6357 ^ v6350)
  t215 = (v6359 | v6294)
  t216 = concat(0x0, ((v6378 == 0) ? 0x1 : 0x0))
  t217 = zext<?>(v6423)
  t218 = zext<?>(v6426)
  t219 = (v6026 * v6427)
  t220 = (v6478 - v6463)
  t221 = (v6488 + v6480)
  t222 = (v6456 - v6034)
  t223 = (v6463 + v6498)
  t224 = (v6534 - v6521)
  t225 = (v6544 + v6536)
  t226 = (v6480 - v6558)
  t227 = (v6616 + v6566)
  t228 = (v6971 - v6978)
  t229 = (v6988 - v6990)
  t230 = (v7016 + v7008)
  t231 = (v7028 ^ v7026)
  t232 = (v7030 * v7026)
  t233 = (v7041 >> 0x3c)
  t234 = (v7050 >> 0x20)
  t235 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
  t236 = (v7059 ^ v7037)
  t237 = (v7086 * v7026)
  t238 = (v7093 ^ v5676)
  t239 = (v7097 - v6990)
  t240 = (v7104 - v6978)
  t241 = (v7148 + v7140)
  t242 = (v7158 + v3319)
  t243 = (v7160 + v6558)
  t244 = (v7204 + v7196)
  t245 = (v7206 + 0x3768a)
  t246 = (v7231 * v7233)
  t247 = (v7241 * v7233)
  t248 = (v7235 + v7252)
  t249 = (v7248 - v7252)
  t250 = (v7281 * v4146)
  t251 = (v7291 + v7283)
  t252 = (v7440 + v7298)
  t253 = (v7457 - v6978)
  t254 = (v7459 * v7467)
  t255 = (v7473 - v7469)
  t256 = (v7483 + v7475)
  t257 = (v7507 - v7499)
  t258 = (v7530 + v7509)
  t259 = (v6980 - v7517)
  t260 = (v7573 + v7565)
  t261 = (v7216 + v7204)
  t262 = (v7707 * v7467)
  t263 = (v7719 + v7715)
  t264 = (v7715 - v7731)
  t265 = (v7743 + v7735)
  t266 = (v7583 + v7770)
  t267 = (v7820 + v7801)
  t268 = (v7905 * v7907)
  t269 = (v7913 * v7907)
  t270 = (v7919 * v7915)
  t271 = (v7921 + v7909)
  t272 = (v7933 * v7915)
  t273 = (v7941 * v7907)
  t274 = (v7943 + v7935)
  t275 = (v7961 * v7907)
  t276 = (v7935 - v7957)
  t277 = (v7963 + v7967)
  t278 = (v7925 + v7987)
  t279 = (v7947 - v7987)
  t280 = (v7907 * v7939)
  t281 = (v8011 + v7378)
  t282 = (v8015 + v7967)
  t283 = (v8059 + v8051)
  t284 = (v8138 - v8120)
  t285 = (v8177 * v8179)
  t286 = (v8179 * v8196)
  t287 = (v8213 * v8215)
  t288 = (v8215 * v8196)
  t289 = (v8260 | v8196)
  t290 = (v8276 * v8196)
  t291 = (v8293 * v8295)
  t292 = (v8196 * v8295)
  t293 = (v8305 * v8301)
  t294 = (v8307 + v8297)
  t295 = (v8319 * v8301)
  t296 = (v8325 * v8295)
  t297 = (v8327 + v8321)
  t298 = (v8345 * v8295)
  t299 = (v8347 + v8321)
  t300 = (v8351 - v8341)
  t301 = (v8311 + v8341)
  t302 = (v8331 - v8341)
  t303 = (v8472 ^ v8468)
  t304 = (v8474 * v8468)
  t305 = (v8485 >> 0x3c)
  t306 = (v8494 >> 0x20)
  t307 = (v8496 >> (zext<64>(extract<7:0>(v8487)) & 0x3f))
  t308 = zext<?>(v8510)
  t309 = (v8470 ^ v8518)
  t310 = (v8520 * v8518)
  t311 = (v8531 >> 0x3c)
  t312 = (v8540 >> 0x20)
  t313 = (v8542 >> (zext<64>(extract<7:0>(v8533)) & 0x3f))
  t314 = zext<?>(v8556)
  t315 = zext<?>(v8561)
  t316 = zext<?>(v8569)
  t317 = zext<?>(v8574)
  t318 = concat(extract<63:8>(v8582), (extract<7:0>(v8574) ^ 0xca))
  t319 = concat(extract<63:8>(v8582), ((extract<7:0>(v8574) ^ 0xca) + 0xf9))
  t320 = concat(extract<63:8>(v8638), (extract<7:0>(v8574) ^ 0xc5))
  t321 = concat(extract<63:8>(v8638), ((extract<7:0>(v8574) ^ 0xc5) + 0xf6))
  t322 = concat(extract<63:8>(v8575), (extract<7:0>(v8574) ^ 0x52))
  t323 = concat(extract<63:8>(v8575), ((extract<7:0>(v8574) ^ 0x52) + 0x79))
  t324 = zext<?>(v8688)
  t325 = (v8758 * v8760)
  t326 = (v8762 + v8181)
  t327 = (v8774 * v8760)
  t328 = (v8776 + v3998)
  t329 = (v8795 + v8766)
  t330 = (v8818 * v8820)
  t331 = (v8822 + v8217)
  t332 = (v8834 * v8820)
  t333 = (v8836 + v4023)
  t334 = (v8848 + v8826)
  t335 = (v8269 * v8906)
  t336 = (v8918 - v8914)
  t337 = (v8965 + v3319)
  t338 = (v8985 + v8983)
  t339 = (v9026 + v9018)
  t340 = (v9040 + v9042)
  t341 = (v9044 + 0x3768a)
  t342 = (v7731 + v8278)
  t343 = (v9100 + v9092)
  t344 = (v9102 + v9052)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v3176)
  t430 = extract<55:48>(v3176)
  t431 = extract<47:40>(v3176)
  t432 = extract<39:32>(v3176)
  t433 = extract<31:24>(v3176)
  t434 = extract<23:16>(v3176)
  t435 = extract<15:8>(v3176)
  t436 = extract<63:56>(v3191)
  t437 = extract<55:48>(v3191)
  t438 = extract<47:40>(v3191)
  t439 = extract<39:32>(v3191)
  t440 = extract<31:24>(v3191)
  t441 = extract<23:16>(v3191)
  t442 = extract<15:8>(v3191)
  t443 = (v3273 - v3280)
  t444 = (extract<31:0>(v3292) & extract<31:0>(v3222))
  t445 = extract<63:56>(v3302)
  t446 = extract<55:48>(v3302)
  t447 = extract<47:40>(v3302)
  t448 = extract<39:32>(v3302)
  t449 = extract<31:24>(v3302)
  t450 = extract<23:16>(v3302)
  t451 = extract<15:8>(v3302)
  t452 = extract<63:56>(v3319)
  t453 = extract<55:48>(v3319)
  t454 = extract<47:40>(v3319)
  t455 = extract<39:32>(v3319)
  t456 = extract<31:24>(v3319)
  t457 = extract<23:16>(v3319)
  t458 = extract<15:8>(v3319)
  t459 = extract<31:0>(v3195)
  t460 = extract<63:56>(v3339)
  t461 = extract<55:48>(v3339)
  t462 = extract<47:40>(v3339)
  t463 = extract<39:32>(v3339)
  t464 = extract<31:24>(v3195)
  t465 = extract<23:16>(v3195)
  t466 = extract<15:8>(v3195)
  t467 = (v3358 - v3365)
  t468 = (v3384 - 0x3f)
  t469 = (extract<31:0>(v3382) + zext<?>(v3388))
  t470 = extract<63:56>(v3403)
  t471 = extract<55:48>(v3403)
  t472 = extract<47:40>(v3403)
  t473 = extract<39:32>(v3403)
  t474 = extract<31:24>(v3403)
  t475 = extract<23:16>(v3403)
  t476 = extract<15:8>(v3403)
  t477 = (v3358 - v3429)
  t478 = (v3394 - zext<?>(v3438))
  t479 = extract<63:56>(v3445)
  t480 = extract<55:48>(v3445)
  t481 = extract<47:40>(v3445)
  t482 = extract<39:32>(v3445)
  t483 = extract<31:24>(v3444)
  t484 = extract<23:16>(v3444)
  t485 = extract<15:8>(v3444)
  t486 = extract<63:56>(v3868)
  t487 = extract<55:48>(v3868)
  t488 = extract<47:40>(v3868)
  t489 = extract<39:32>(v3868)
  t490 = extract<31:24>(v3868)
  t491 = extract<23:16>(v3868)
  t492 = extract<15:8>(v3868)
  t493 = extract<63:56>(v3921)
  t494 = extract<55:48>(v3921)
  t495 = extract<47:40>(v3921)
  t496 = extract<39:32>(v3921)
  t497 = extract<31:24>(v3921)
  t498 = extract<23:16>(v3921)
  t499 = extract<15:8>(v3921)
  t500 = extract<63:56>(v3947)
  t501 = extract<55:48>(v3947)
  t502 = extract<47:40>(v3947)
  t503 = extract<39:32>(v3947)
  t504 = extract<31:24>(v3947)
  t505 = extract<23:16>(v3947)
  t506 = extract<15:8>(v3947)
  t507 = extract<63:56>(v3973)
  t508 = extract<55:48>(v3973)
  t509 = extract<47:40>(v3973)
  t510 = extract<39:32>(v3973)
  t511 = extract<31:24>(v3973)
  t512 = extract<23:16>(v3973)
  t513 = extract<15:8>(v3973)
  t514 = extract<63:56>(v3998)
  t515 = extract<55:48>(v3998)
  t516 = extract<47:40>(v3998)
  t517 = extract<39:32>(v3998)
  t518 = extract<31:24>(v3998)
  t519 = extract<23:16>(v3998)
  t520 = extract<15:8>(v3998)
  t521 = extract<63:56>(v4023)
  t522 = extract<55:48>(v4023)
  t523 = extract<47:40>(v4023)
  t524 = extract<39:32>(v4023)
  t525 = extract<31:24>(v4023)
  t526 = extract<23:16>(v4023)
  t527 = extract<15:8>(v4023)
  t528 = extract<63:56>(v4133)
  t529 = extract<55:48>(v4133)
  t530 = extract<47:40>(v4133)
  t531 = extract<39:32>(v4133)
  t532 = extract<31:24>(v4133)
  t533 = extract<23:16>(v4133)
  t534 = extract<15:8>(v4133)
  t535 = extract<63:56>(v4146)
  t536 = extract<55:48>(v4146)
  t537 = extract<47:40>(v4146)
  t538 = extract<39:32>(v4146)
  t539 = extract<31:24>(v4146)
  t540 = extract<23:16>(v4146)
  t541 = extract<15:8>(v4146)
  t542 = extract<63:56>(v4172)
  t543 = extract<55:48>(v4172)
  t544 = extract<47:40>(v4172)
  t545 = extract<39:32>(v4172)
  t546 = extract<31:24>(v4172)
  t547 = extract<23:16>(v4172)
  t548 = extract<15:8>(v4172)
  t549 = extract<63:56>(v4185)
  t550 = extract<55:48>(v4185)
  t551 = extract<47:40>(v4185)
  t552 = extract<39:32>(v4185)
  t553 = extract<31:24>(v4185)
  t554 = extract<23:16>(v4185)
  t555 = extract<15:8>(v4185)
  t556 = extract<31:0>(v4231)
  t557 = (v4235 & 0xfffffc)
  t558 = (v4246 & 0xffffff)
  t559 = extract<31:0>(v4281)
  t560 = (v4288 & 0xffffff)
  t561 = (v4238 - v4251)
  t562 = extract<31:0>(v4314)
  t563 = extract<31:0>((v4317 + v4281))
  t564 = (v4325 & 0xffffff)
  t565 = extract<63:56>(v4361)
  t566 = extract<55:48>(v4361)
  t567 = extract<47:40>(v4361)
  t568 = extract<39:32>(v4361)
  t569 = extract<31:24>(v4361)
  t570 = extract<23:16>(v4361)
  t571 = extract<15:8>(v4361)
  t572 = extract<31:0>(v4361)
  t573 = (v4291 - v4344)
  t574 = (v4316 - 0xc68a4fc8)
  t575 = (v4434 & 0xffffff)
  t576 = (v4443 - 0x296f34)
  t577 = (extract<31:0>(v4468) & extract<31:0>(v4314))
  t578 = (v4470 | extract<31:0>(v4403))
  t579 = (v4478 + v4379)
  t580 = extract<31:0>(v4539)
  t581 = (v4579 & 0x7ffff)
  t582 = (v4564 & 0x7ffff)
  t583 = extract<31:0>(v4687)
  t584 = (v4695 << 0x13)
  t585 = (v4704 | v4655)
  t586 = extract<31:24>(v4712)
  t587 = extract<23:16>(v4712)
  t588 = extract<15:8>(v4712)
  t589 = extract<7:0>(v4712)
  t590 = (v4803 & 0xffffff)
  t591 = -(v4806)
  t592 = (extract<31:0>(v4281) + extract<31:0>(v4860))
  t593 = (v4862 & 0xffffff)
  t594 = -(v4913)
  t595 = (v4862 - 0xc68a4fc8)
  t596 = (v4938 & 0xffffff)
  t597 = (v4947 - 0x296f34)
  t598 = (extract<31:0>(v4972) & extract<31:0>(v4860))
  t599 = (v4974 | extract<31:0>(v4936))
  t600 = (v4982 + v4904)
  t601 = extract<63:56>(v5580)
  t602 = extract<55:48>(v5580)
  t603 = extract<47:40>(v5580)
  t604 = extract<39:32>(v5580)
  t605 = extract<31:24>(v5580)
  t606 = extract<23:16>(v5580)
  t607 = extract<15:8>(v5580)
  t608 = extract<63:56>(v5676)
  t609 = extract<55:48>(v5676)
  t610 = extract<47:40>(v5676)
  t611 = extract<39:32>(v5676)
  t612 = extract<31:24>(v5676)
  t613 = extract<23:16>(v5676)
  t614 = extract<15:8>(v5676)
  t615 = (v5870 - v5877)
  t616 = (extract<31:0>(v5889) & extract<31:0>(v5817))
  t617 = extract<63:56>(v5892)
  t618 = extract<55:48>(v5892)
  t619 = extract<47:40>(v5892)
  t620 = extract<39:32>(v5892)
  t621 = extract<31:24>(v5891)
  t622 = extract<23:16>(v5891)
  t623 = extract<15:8>(v5891)
  t624 = extract<63:56>(v6003)
  t625 = extract<55:48>(v6003)
  t626 = extract<47:40>(v6003)
  t627 = extract<39:32>(v6003)
  t628 = extract<31:24>(v6003)
  t629 = extract<23:16>(v6003)
  t630 = extract<15:8>(v6003)
  t631 = (v6038 - 0x1)
  t632 = ((v3444 + 0xffffffff) + zext<?>(v6048))
  t633 = (v5977 - v6038)
  t634 = (v6056 + zext<?>(v6076))
  t635 = ((v6088 == 0) ? 0x1 : 0x0)
  t636 = zext<?>(v6422)
  t637 = (v6423 & extract<31:0>(v6380))
  t638 = extract<63:56>(v6427)
  t639 = extract<55:48>(v6427)
  t640 = extract<47:40>(v6427)
  t641 = extract<39:32>(v6427)
  t642 = extract<31:24>(v6426)
  t643 = extract<23:16>(v6426)
  t644 = extract<15:8>(v6426)
  t645 = extract<63:56>(v6463)
  t646 = extract<55:48>(v6463)
  t647 = extract<47:40>(v6463)
  t648 = extract<39:32>(v6463)
  t649 = extract<31:24>(v6463)
  t650 = extract<23:16>(v6463)
  t651 = extract<15:8>(v6463)
  t652 = extract<63:56>(v6502)
  t653 = extract<55:48>(v6502)
  t654 = extract<47:40>(v6502)
  t655 = extract<39:32>(v6502)
  t656 = extract<31:24>(v6502)
  t657 = extract<23:16>(v6502)
  t658 = extract<15:8>(v6502)
  t659 = extract<63:56>(v6521)
  t660 = extract<55:48>(v6521)
  t661 = extract<47:40>(v6521)
  t662 = extract<39:32>(v6521)
  t663 = extract<31:24>(v6521)
  t664 = extract<23:16>(v6521)
  t665 = extract<15:8>(v6521)
  t666 = extract<63:56>(v7208)
  t667 = extract<55:48>(v7208)
  t668 = extract<47:40>(v7208)
  t669 = extract<39:32>(v7208)
  t670 = extract<31:24>(v7208)
  t671 = extract<23:16>(v7208)
  t672 = extract<15:8>(v7208)
  t673 = extract<63:56>(v7262)
  t674 = extract<55:48>(v7262)
  t675 = extract<47:40>(v7262)
  t676 = extract<39:32>(v7262)
  t677 = extract<31:24>(v7262)
  t678 = extract<23:16>(v7262)
  t679 = extract<15:8>(v7262)
  t680 = extract<63:56>(v7499)
  t681 = extract<55:48>(v7499)
  t682 = extract<47:40>(v7499)
  t683 = extract<39:32>(v7499)
  t684 = extract<31:24>(v7499)
  t685 = extract<23:16>(v7499)
  t686 = extract<15:8>(v7499)
  t687 = extract<63:56>(v7585)
  t688 = extract<55:48>(v7585)
  t689 = extract<47:40>(v7585)
  t690 = extract<39:32>(v7585)
  t691 = extract<31:24>(v7585)
  t692 = extract<23:16>(v7585)
  t693 = extract<15:8>(v7585)
  t694 = extract<63:56>(v7801)
  t695 = extract<55:48>(v7801)
  t696 = extract<47:40>(v7801)
  t697 = extract<39:32>(v7801)
  t698 = extract<31:24>(v7801)
  t699 = extract<23:16>(v7801)
  t700 = extract<15:8>(v7801)
  t701 = extract<63:56>(v7884)
  t702 = extract<55:48>(v7884)
  t703 = extract<47:40>(v7884)
  t704 = extract<39:32>(v7884)
  t705 = extract<31:24>(v7884)
  t706 = extract<23:16>(v7884)
  t707 = extract<15:8>(v7884)
  t708 = extract<63:56>(v8075)
  t709 = extract<55:48>(v8075)
  t710 = extract<47:40>(v8075)
  t711 = extract<39:32>(v8075)
  t712 = extract<31:24>(v8075)
  t713 = extract<23:16>(v8075)
  t714 = extract<15:8>(v8075)
  t715 = extract<63:56>(v8158)
  t716 = extract<55:48>(v8158)
  t717 = extract<47:40>(v8158)
  t718 = extract<39:32>(v8158)
  t719 = extract<31:24>(v8158)
  t720 = extract<23:16>(v8158)
  t721 = extract<15:8>(v8158)
  t722 = extract<63:56>(v8181)
  t723 = extract<55:48>(v8181)
  t724 = extract<47:40>(v8181)
  t725 = extract<39:32>(v8181)
  t726 = extract<31:24>(v8181)
  t727 = extract<23:16>(v8181)
  t728 = extract<15:8>(v8181)
  t729 = extract<63:56>(v8198)
  t730 = extract<55:48>(v8198)
  t731 = extract<47:40>(v8198)
  t732 = extract<39:32>(v8198)
  t733 = extract<31:24>(v8198)
  t734 = extract<23:16>(v8198)
  t735 = extract<15:8>(v8198)
  t736 = extract<63:56>(v8217)
  t737 = extract<55:48>(v8217)
  t738 = extract<47:40>(v8217)
  t739 = extract<39:32>(v8217)
  t740 = extract<31:24>(v8217)
  t741 = extract<23:16>(v8217)
  t742 = extract<15:8>(v8217)
  t743 = extract<63:56>(v8232)
  t744 = extract<55:48>(v8232)
  t745 = extract<47:40>(v8232)
  t746 = extract<39:32>(v8232)
  t747 = extract<31:24>(v8232)
  t748 = extract<23:16>(v8232)
  t749 = extract<15:8>(v8232)
  t750 = extract<63:56>(v8278)
  t751 = extract<55:48>(v8278)
  t752 = extract<47:40>(v8278)
  t753 = extract<39:32>(v8278)
  t754 = extract<31:24>(v8278)
  t755 = extract<23:16>(v8278)
  t756 = extract<15:8>(v8278)
  t757 = (extract<31:0>(v8481) ^ extract<31:0>(v8503))
  t758 = (0xaa76b3a3 * v8510)
  t759 = (extract<31:0>(v8527) ^ extract<31:0>(v8549))
  t760 = (0x565d56b7 * v8561)
  t761 = (v8569 ^ v8556)
  t762 = extract<63:56>(v8610)
  t763 = extract<55:48>(v8610)
  t764 = extract<47:40>(v8610)
  t765 = extract<39:32>(v8610)
  t766 = extract<31:24>(v8610)
  t767 = extract<23:16>(v8610)
  t768 = extract<15:8>(v8610)
  t769 = extract<31:0>(v8678)
  t770 = extract<63:56>(v8799)
  t771 = extract<55:48>(v8799)
  t772 = extract<47:40>(v8799)
  t773 = extract<39:32>(v8799)
  t774 = extract<31:24>(v8799)
  t775 = extract<23:16>(v8799)
  t776 = extract<15:8>(v8799)
  t777 = extract<63:56>(v8852)
  t778 = extract<55:48>(v8852)
  t779 = extract<47:40>(v8852)
  t780 = extract<39:32>(v8852)
  t781 = extract<31:24>(v8852)
  t782 = extract<23:16>(v8852)
  t783 = extract<15:8>(v8852)
  t784 = extract<63:56>(v8887)
  t785 = extract<55:48>(v8887)
  t786 = extract<47:40>(v8887)
  t787 = extract<39:32>(v8887)
  t788 = extract<31:24>(v8887)
  t789 = extract<23:16>(v8887)
  t790 = extract<15:8>(v8887)
  t791 = extract<63:56>(v8946)
  t792 = extract<55:48>(v8946)
  t793 = extract<47:40>(v8946)
  t794 = extract<39:32>(v8946)
  t795 = extract<31:24>(v8946)
  t796 = extract<23:16>(v8946)
  t797 = extract<15:8>(v8946)
  t798 = extract<63:56>(v8995)
  t799 = extract<55:48>(v8995)
  t800 = extract<47:40>(v8995)
  t801 = extract<39:32>(v8995)
  t802 = extract<31:24>(v8995)
  t803 = extract<23:16>(v8995)
  t804 = extract<15:8>(v8995)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e0c36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141728b37: mov rbp, rsp
    rbp = v2770;

    // 0x141728b41: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141728b50: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141728b58: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141728b72: mov rax, rcx
    rax = v2826;

    // 0x141728bc7: mov r8, rdx
    r8 = v2805;

    // 0x141728bca: xor r8, rdi
    r8 = t1;

    // 0x141728bcd: imul r8, rdi
    r8 = t2;

    // 0x141728bd1: mov rcx, r8
    rcx = v2934;

    // 0x141728bd4: shr rcx, 0x3c
    rcx = t3;

    // 0x141728bd8: mov rsi, r8
    rsi = v2934;

    // 0x141728bdb: shr rsi, 0x20
    rsi = t4;

    // 0x141728bdf: shr rsi, cl
    rsi = t5;

    // 0x141728be2: xor rsi, r8
    rsi = t6;

    // 0x141728be5: imul rsi, rdi
    rsi = t7;

    // 0x141728bf3: mov r8, rdx
    r8 = v2805;

    // 0x141728bf6: xor r8, rdi
    r8 = t8;

    // 0x141728bf9: imul r8, rdi
    r8 = t9;

    // 0x141728bfd: mov rcx, r8
    rcx = v2985;

    // 0x141728c00: shr rcx, 0x3c
    rcx = t10;

    // 0x141728c04: mov r9, r8
    r9 = v2985;

    // 0x141728c07: shr r9, 0x20
    r9 = t11;

    // 0x141728c0b: shr r9, cl
    r9 = t12;

    // 0x141728c0e: xor r9, r8
    r9 = t13;

    // 0x141728c11: imul r9, rdi
    r9 = t14;

    // 0x141728c15: xor r9, rsi
    r9 = t15;

    // 0x141728c22: mov r11, rdx
    r11 = v2805;

    // 0x141728c25: xor r11, r10
    r11 = t16;

    // 0x141728c28: imul r11, r10
    r11 = t17;

    // 0x141728c2c: mov rcx, r11
    rcx = v3043;

    // 0x141728c2f: shr rcx, 0x3c
    rcx = t18;

    // 0x141728c33: mov r8, r11
    r8 = v3043;

    // 0x141728c36: shr r8, 0x20
    r8 = t19;

    // 0x141728c3a: shr r8, cl
    r8 = t20;

    // 0x141728c47: add rdi, r9
    rdi = t21;

    // 0x141728c4a: xor r8, r11
    r8 = t22;

    // 0x141728c4d: imul r8, r10
    r8 = t23;

    // 0x141728c51: xor r8, rsi
    r8 = t24;

    // 0x141728c5e: mov r10, rdx
    r10 = v2805;

    // 0x141728c61: xor r10, r9
    r10 = t25;

    // 0x141728c64: imul r10, r9
    r10 = t26;

    // 0x141728c68: mov rcx, r10
    rcx = v3111;

    // 0x141728c6b: shr rcx, 0x3c
    rcx = t27;

    // 0x141728c6f: mov r11, r10
    r11 = v3111;

    // 0x141728c72: shr r11, 0x20
    r11 = t28;

    // 0x141728c76: shr r11, cl
    r11 = t29;

    // 0x141728c83: xor rcx, r8
    rcx = t30;

    // 0x141728c86: xor r11, r10
    r11 = t31;

    // 0x141728c89: imul r11, r9
    r11 = t32;

    // 0x141728c8d: xor r11, rsi
    r11 = t33;

    // 0x141728c9a: xor r8, r11
    r8 = t34;

    // 0x141728c9d: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x141728cb6: imul rax, r9
    rax = t35;

    // 0x141728cba: mov r10, rax
    r10 = v3191;

    // 0x141728cc3: or r8, rcx
    r8 = t36;

    // 0x141728cc6: sete bl
    rbx = t37;

    // 0x141728cd3: xor rdx, r8
    rdx = t38;

    // 0x141728cd6: imul rdx, r8
    rdx = t39;

    // 0x141728cda: mov rcx, rdx
    rcx = v3233;

    // 0x141728cdd: shr rcx, 0x3c
    rcx = t40;

    // 0x141728ce1: mov r9, rdx
    r9 = v3233;

    // 0x141728ce4: shr r9, 0x20
    r9 = t41;

    // 0x141728ce8: shr r9, cl
    r9 = t42;

    // 0x141728ceb: xor r9, rdx
    r9 = t43;

    // 0x141728cee: imul r9, r8
    r9 = t44;

    // 0x141728cf2: xor r9, rsi
    r9 = t45;

    // 0x141728d07: sete al
    rax = t46;

    // 0x141728d0a: and eax, ebx
    rax = t47;

    // 0x141728d0c: imul rax, rdi
    rax = t48;

    // 0x141728d14: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141728d18: add rcx, rax
    rcx = t49;

    // 0x141728d22: mov edi, r10d
    rdi = t50;

    // 0x141728d33: lea r10, [rdi + r8]
    r10 = t51;

    // 0x141728d37: mov rcx, r10
    rcx = v3354;

    // 0x141728d3a: and rcx, r8
    rcx = t52;

    // 0x141728d4c: setb bl
    rbx = t53;

    // 0x141728d4f: lea rax, [rdi + 0x3f]
    rax = t54;

    // 0x141728d57: adc ebx, 0
    rbx = t55;

    // 0x141728d5a: or rax, rdx
    rax = t56;

    // 0x141728d61: sub r10, rax
    r10 = t57;

    // 0x141728d64: and r10, r8
    r10 = t58;

    // 0x141728d6a: sbb ebx, 0
    rbx = t59;

    // 0x141728d71: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141728d83: mov rdi, r14
    rdi = v3464;

    // 0x141728d86: xor rdi, rdx
    rdi = v3466;

    // 0x141728d8d: mov rcx, rdi
    rcx = v3477;

    // 0x141728d94: mov rax, rdi
    rax = v3477;

    // 0x141728daf: mov r8, r14
    r8 = v3464;

    // 0x141728db2: xor r8, rdx
    r8 = v3517;

    // 0x141728db9: mov rcx, r8
    rcx = v3528;

    // 0x141728dc0: mov rdi, r8
    rdi = v3528;

    // 0x141728dd7: mov r11, r14
    r11 = v3464;

    // 0x141728dda: xor r11, r9
    r11 = v3564;

    // 0x141728de1: mov rcx, r11
    rcx = v3575;

    // 0x141728de8: mov r8, r11
    r8 = v3575;

    // 0x141728e07: mov r9, r14
    r9 = v3464;

    // 0x141728e0a: xor r9, rdx
    r9 = v3619;

    // 0x141728e11: mov rcx, r9
    rcx = v3630;

    // 0x141728e18: mov r11, r9
    r11 = v3630;

    // 0x141728eb3: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141728ec9: mov rdx, rdi
    rdx = v3868;

    // 0x141728ecc: imul rdx, rcx
    rdx = t60;

    // 0x141728ed0: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141728ed8: add rcx, rdx
    rcx = t61;

    // 0x141728edb: imul rcx, rsi
    rcx = v3891;

    // 0x141728ee9: imul r8, rdi
    r8 = t62;

    // 0x141728eed: sub r8, rcx
    r8 = t63;

    // 0x141728ef4: add r8, rcx
    r8 = v3899;

    // 0x141728efe: shl rbx, 0x29
    rbx = t64;

    // 0x141728f02: or rbx, r10
    rbx = t65;

    // 0x141728f0c: sub rdx, r8
    rdx = t66;

    // 0x141728f0f: add rdx, qword ptr [r12 + 0x48]
    rdx = t67;

    // 0x141728f25: imul rdx, rbx
    rdx = t68;

    // 0x141728f29: add rdx, qword ptr [r12 + 0x108]
    rdx = v3994;

    // 0x141728f42: imul rcx, qword ptr [rbp - 0x68]
    rcx = t69;

    // 0x141728f47: add rcx, qword ptr [r12 + 0x128]
    rcx = v4019;

    // 0x141728f5d: mov r9, r14
    r9 = v3464;

    // 0x141728f81: or r9, rcx
    r9 = v4066;

    // 0x141728f90: mov r8, r13
    r8 = v2807;

    // 0x141728f9d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141728fa9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141728fb5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141728fc4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141728fd3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141728fe6: mov rax, qword ptr [rbp - 0x28]
    rax = v2889;

    // 0x141728ffb: imul r14, r15
    r14 = v4217;

    // 0x141729009: imul r10, rsi
    r10 = t70;

    // 0x14172900d: mov ecx, r10d
    rcx = t71;

    // 0x141729010: and ecx, 0xfffffc
    rcx = t72;

    // 0x141729016: lea esi, [rax + r10]
    rsi = t73;

    // 0x14172901f: and esi, ebx
    rsi = t74;

    // 0x141729021: mov r11, rax
    r11 = v4202;

    // 0x14172902f: mov r13, r10
    r13 = v4231;

    // 0x141729032: shr r13, 0x18
    r13 = t75;

    // 0x141729036: mov edi, r13d
    rdi = t76;

    // 0x141729039: and edi, ebx
    rdi = t77;

    // 0x141729040: seta r15b
    r15 = t78;

    // 0x141729044: add eax, r15d
    rax = t79;

    // 0x141729047: lea ecx, [rax + r13]
    rcx = t80;

    // 0x14172904b: mov edx, ecx
    rdx = t80;

    // 0x14172904d: shl rcx, 0x18
    rcx = t81;

    // 0x141729051: or rcx, rsi
    rcx = t82;

    // 0x141729054: and edx, ebx
    rdx = t83;

    // 0x14172905a: mov rsi, r10
    rsi = v4231;

    // 0x14172905d: shr rsi, 0x30
    rsi = t84;

    // 0x141729065: add r11d, esi
    r11 = t85;

    // 0x14172906c: seta sil
    rsi = t86;

    // 0x141729070: mov r12, r8
    r12 = v4112;

    // 0x141729083: sub eax, edx
    rax = t87;

    // 0x141729085: and eax, ebx
    rax = t88;

    // 0x141729090: sete dl
    rdx = t89;

    // 0x141729093: and edx, r15d
    rdx = t90;

    // 0x141729096: or edx, esi
    rdx = t91;

    // 0x141729098: add edx, r11d
    rdx = t92;

    // 0x14172909b: shl rdx, 0x30
    rdx = t93;

    // 0x1417290a9: and rcx, rax
    rcx = t94;

    // 0x1417290b0: sub rcx, rax
    rcx = t95;

    // 0x1417290b3: add rcx, rdx
    rcx = t96;

    // 0x1417290b6: mov r11, qword ptr [rbp - 0x18]
    r11 = v2826;

    // 0x1417290cc: add rcx, qword ptr [rbp - 8]
    rcx = t97;

    // 0x1417290d7: lea edi, [r15 + rcx]
    rdi = t98;

    // 0x1417290db: mov ebx, edi
    rbx = t98;

    // 0x1417290dd: sub edi, esi
    rdi = t98;

    // 0x1417290e4: mov esi, ecx
    rsi = t99;

    // 0x1417290e6: and esi, eax
    rsi = t100;

    // 0x1417290e8: and ebx, eax
    rbx = t101;

    // 0x1417290f5: mov rax, rcx
    rax = v4539;

    // 0x1417290f8: shr rax, 0x13
    rax = t102;

    // 0x141729105: shr rcx, 0x12
    rcx = t103;

    // 0x141729110: and edi, edx
    rdi = t104;

    // 0x14172911a: adc ax, r8w
    rax = v4616;

    // 0x14172911e: sub eax, ecx
    rax = t105;

    // 0x141729120: shl eax, 0x13
    rax = t106;

    // 0x141729123: or eax, edi
    rax = t107;

    // 0x141729129: mov rax, qword ptr [rbp - 0xe0]
    rax = v4172;

    // 0x141729134: sub rax, r8
    rax = t108;

    // 0x141729137: imul rax, qword ptr [rbp - 0x30]
    rax = v4731;

    // 0x14172914d: sub rcx, rax
    rcx = t109;

    // 0x14172915a: add rdx, rcx
    rdx = t110;

    // 0x14172915d: add rax, r8
    rax = t111;

    // 0x141729173: lea edx, [rax + r10]
    rdx = t112;

    // 0x141729177: and edx, r9d
    rdx = t113;

    // 0x14172917a: mov rbx, rax
    rbx = v4790;

    // 0x14172917d: mov rdi, rax
    rdi = v4790;

    // 0x141729191: seta al
    rax = t114;

    // 0x141729194: add r13d, eax
    r13 = t115;

    // 0x141729197: add ebx, r13d
    rbx = t115;

    // 0x14172919a: mov ecx, ebx
    rcx = t115;

    // 0x14172919c: shl rbx, 0x18
    rbx = t116;

    // 0x1417291a0: or rbx, rdx
    rbx = t117;

    // 0x1417291a3: mov rdx, rdi
    rdx = v4816;

    // 0x1417291aa: add edx, dword ptr [rbp - 0x28]
    rdx = t118;

    // 0x1417291ad: and ecx, r9d
    rcx = t119;

    // 0x1417291b4: seta dil
    rdi = t120;

    // 0x1417291b8: sub r13d, dword ptr [rbp - 0x38]
    r13 = t121;

    // 0x1417291bc: and r13d, r9d
    r13 = t122;

    // 0x1417291c9: sete cl
    rcx = t123;

    // 0x1417291cc: and ecx, eax
    rcx = t124;

    // 0x1417291ce: or ecx, edi
    rcx = t125;

    // 0x1417291d0: add ecx, edx
    rcx = t126;

    // 0x1417291dc: and rbx, rax
    rbx = t127;

    // 0x1417291df: shl rcx, 0x30
    rcx = t128;

    // 0x1417291e3: sub rbx, r8
    rbx = t129;

    // 0x1417291e6: add rbx, rcx
    rbx = t130;

    // 0x1417291fb: mov rax, r14
    rax = v5033;

    // 0x141729202: mov rdi, r14
    rdi = v5033;

    // 0x1417292ca: mov r13, r11
    r13 = v4529;

    // 0x1417292f0: mov r12, qword ptr [rbp - 0x58]
    r12 = v4112;

    // 0x141729308: imul r8, qword ptr [rbp - 0x30]
    r8 = v5501;

    // 0x141729318: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x14172934c: imul rcx, qword ptr [rbp - 0x60]
    rcx = t131;

    // 0x14172935b: mov r10, rcx
    r10 = v5572;

    // 0x14172935e: mov r14, rcx
    r14 = v5572;

    // 0x141729361: xor r10, rdx
    r10 = t132;

    // 0x141729364: imul r10, rdx
    r10 = t133;

    // 0x141729368: mov rcx, r10
    rcx = v5589;

    // 0x14172936b: shr rcx, 0x3c
    rcx = t134;

    // 0x14172936f: mov r9, r10
    r9 = v5589;

    // 0x141729372: shr r9, 0x20
    r9 = t135;

    // 0x141729376: shr r9, cl
    r9 = t136;

    // 0x141729379: xor r9, r10
    r9 = t137;

    // 0x141729386: mov r11, r14
    r11 = v5580;

    // 0x141729389: xor r11, r10
    r11 = t138;

    // 0x14172938c: imul r11, r10
    r11 = t139;

    // 0x141729390: mov rcx, r11
    rcx = v5636;

    // 0x141729393: shr rcx, 0x3c
    rcx = t140;

    // 0x141729397: mov r15, r11
    r15 = v5636;

    // 0x14172939a: shr r15, 0x20
    r15 = t141;

    // 0x14172939e: shr r15, cl
    r15 = t142;

    // 0x1417293a1: imul r9, rdx
    r9 = t143;

    // 0x1417293a5: xor r15, r11
    r15 = t144;

    // 0x1417293a8: imul r15, r10
    r15 = t145;

    // 0x1417293ac: xor r9, r15
    r9 = t146;

    // 0x1417293b9: mov r10, r14
    r10 = v5580;

    // 0x1417293c3: xor r10, rdx
    r10 = t147;

    // 0x1417293c6: imul r10, rdx
    r10 = t148;

    // 0x1417293ca: mov rcx, r10
    rcx = v5709;

    // 0x1417293cd: shr rcx, 0x3c
    rcx = t149;

    // 0x1417293d1: mov r11, r10
    r11 = v5709;

    // 0x1417293d4: shr r11, 0x20
    r11 = t150;

    // 0x1417293d8: shr r11, cl
    r11 = t151;

    // 0x1417293e5: xor rcx, r9
    rcx = t152;

    // 0x1417293e8: xor r11, r10
    r11 = t153;

    // 0x1417293eb: imul r11, rdx
    r11 = t154;

    // 0x1417293ef: xor r11, r15
    r11 = t155;

    // 0x141729400: xor r9, r11
    r9 = t156;

    // 0x14172940f: or r9, rcx
    r9 = t157;

    // 0x141729412: sete dl
    rdx = t158;

    // 0x14172941f: mov r10, r14
    r10 = v5580;

    // 0x141729422: xor r10, r9
    r10 = t159;

    // 0x141729425: imul r10, r9
    r10 = t160;

    // 0x141729429: mov rcx, r10
    rcx = v5830;

    // 0x14172942c: shr rcx, 0x3c
    rcx = t161;

    // 0x141729430: mov r11, r10
    r11 = v5830;

    // 0x141729433: shr r11, 0x20
    r11 = t162;

    // 0x141729437: shr r11, cl
    r11 = t163;

    // 0x14172943a: xor r11, r10
    r11 = t164;

    // 0x14172943d: imul r11, r9
    r11 = t165;

    // 0x141729441: xor r11, r15
    r11 = t166;

    // 0x141729456: sete cl
    rcx = t167;

    // 0x141729459: and ecx, edx
    rcx = t168;

    // 0x14172945f: imul rcx, rdi
    rcx = t169;

    // 0x141729463: add rcx, rsi
    rcx = t170;

    // 0x141729466: mov rsi, rcx
    rsi = v5914;

    // 0x14172947d: mov rdx, qword ptr [rbp - 8]
    rdx = v4790;

    // 0x141729481: sub rcx, rdx
    rcx = v5933;

    // 0x141729495: add r15, rdx
    r15 = v5941;

    // 0x141729498: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3403;

    // 0x1417294a6: xor rdi, rdx
    rdi = t171;

    // 0x1417294b1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3302;

    // 0x1417294b5: mov rdx, rcx
    rdx = v5999;

    // 0x1417294b8: neg rdx
    rdx = t172;

    // 0x1417294bb: mov rsi, rdx
    rsi = v6003;

    // 0x1417294cc: sub r14, rcx
    r14 = t173;

    // 0x1417294cf: mov r10, rcx
    r10 = v5999;

    // 0x1417294d2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3339;

    // 0x1417294d6: neg rcx
    rcx = t174;

    // 0x1417294dd: mov r9, qword ptr [rbp - 0x50]
    r9 = v3445;

    // 0x1417294e1: adc r9d, -1
    r9 = t175;

    // 0x1417294ef: adc r9d, 0
    r9 = t176;

    // 0x1417294f3: setns al
    rax = t177;

    // 0x1417294f6: shl r9, 0x29
    r9 = t178;

    // 0x1417294fa: or r9, rdi
    r9 = t179;

    // 0x141729507: mov r8, r9
    r8 = v6100;

    // 0x14172950a: mov rbx, r9
    rbx = v6100;

    // 0x14172950d: xor r8, rdx
    r8 = t180;

    // 0x141729510: imul r8, rdx
    r8 = t181;

    // 0x141729514: mov rcx, r8
    rcx = v6120;

    // 0x141729517: shr rcx, 0x3c
    rcx = t182;

    // 0x14172951b: mov rdi, r8
    rdi = v6120;

    // 0x14172951e: shr rdi, 0x20
    rdi = t183;

    // 0x141729522: shr rdi, cl
    rdi = t184;

    // 0x141729525: xor rdi, r8
    rdi = t185;

    // 0x141729532: mov r11, rbx
    r11 = v6111;

    // 0x141729535: xor r11, r9
    r11 = t186;

    // 0x141729538: imul r11, r9
    r11 = t187;

    // 0x14172953c: mov rcx, r11
    rcx = v6167;

    // 0x14172953f: shr rcx, 0x3c
    rcx = t188;

    // 0x141729543: mov r8, r11
    r8 = v6167;

    // 0x141729546: shr r8, 0x20
    r8 = t189;

    // 0x14172954a: shr r8, cl
    r8 = t190;

    // 0x14172954d: imul rdi, rdx
    rdi = t191;

    // 0x141729551: xor r8, r11
    r8 = t192;

    // 0x141729554: imul r8, r9
    r8 = t193;

    // 0x141729558: xor r8, rdi
    r8 = t194;

    // 0x141729565: mov r9, rbx
    r9 = v6111;

    // 0x141729568: xor r9, rdx
    r9 = t195;

    // 0x14172956b: imul r9, rdx
    r9 = t196;

    // 0x14172956f: mov rcx, r9
    rcx = v6229;

    // 0x141729572: shr rcx, 0x3c
    rcx = t197;

    // 0x141729576: mov r11, r9
    r11 = v6229;

    // 0x141729579: shr r11, 0x20
    r11 = t198;

    // 0x14172957d: shr r11, cl
    r11 = t199;

    // 0x14172958a: xor rcx, r8
    rcx = t200;

    // 0x14172958d: xor r11, r9
    r11 = t201;

    // 0x141729590: imul r11, rdx
    r11 = t202;

    // 0x141729594: xor r11, rdi
    r11 = t203;

    // 0x1417295a1: xor r8, r11
    r8 = t204;

    // 0x1417295a4: or r8, rcx
    r8 = t205;

    // 0x1417295b1: xor rbx, rdx
    rbx = t206;

    // 0x1417295b4: imul rbx, rdx
    rbx = t207;

    // 0x1417295b8: mov rcx, rbx
    rcx = v6310;

    // 0x1417295bb: shr rcx, 0x3c
    rcx = t208;

    // 0x1417295bf: mov r9, rbx
    r9 = v6310;

    // 0x1417295c2: shr r9, 0x20
    r9 = t209;

    // 0x1417295c6: shr r9, cl
    r9 = t210;

    // 0x1417295c9: xor r9, rbx
    r9 = t211;

    // 0x1417295cc: imul r9, rdx
    r9 = t212;

    // 0x1417295d0: xor r9, rdi
    r9 = t213;

    // 0x1417295dd: xor rcx, r9
    rcx = t214;

    // 0x1417295e2: or rcx, r8
    rcx = t215;

    // 0x1417295e5: setne dl
    rdx = t216;

    // 0x1417295f2: mov r8, qword ptr [rbp - 0x90]
    r8 = v3464;

    // 0x1417295f9: xor r8, rdi
    r8 = v6382;

    // 0x141729600: mov rcx, r8
    rcx = v6393;

    // 0x141729607: mov r9, r8
    r9 = v6393;

    // 0x141729611: movzx eax, al
    rax = t217;

    // 0x141729614: and eax, edx
    rax = t218;

    // 0x141729625: imul r14, rax
    r14 = t219;

    // 0x14172962d: mov r8, rsi
    r8 = v6011;

    // 0x141729630: sub r8, r14
    r8 = t220;

    // 0x14172963d: add rdi, r8
    rdi = t221;

    // 0x141729640: imul rdi, qword ptr [rbp - 0xc8]
    rdi = v6490;

    // 0x141729648: sub r9, r10
    r9 = t222;

    // 0x14172964f: lea rcx, [r14 + rdi]
    rcx = t223;

    // 0x14172965a: mov rax, r9
    rax = v6502;

    // 0x14172965d: sub rax, rcx
    rax = t224;

    // 0x14172966a: add r13, rax
    r13 = t225;

    // 0x141729675: add rdi, r13
    rdi = v6498;

    // 0x141729678: sub r8, rdi
    r8 = t226;

    // 0x141729685: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4202;

    // 0x14172968c: mov r14, rsi
    r14 = v6576;

    // 0x14172968f: xor r14, r11
    r14 = v6574;

    // 0x141729696: mov rcx, r14
    rcx = v6587;

    // 0x14172969d: mov rbx, r14
    rbx = v6587;

    // 0x1417296b1: add r9, r8
    r9 = t227;

    // 0x1417296c5: mov r11, rsi
    r11 = v6576;

    // 0x1417296c8: xor r11, r8
    r11 = v6637;

    // 0x1417296cf: mov rcx, r11
    rcx = v6648;

    // 0x1417296d6: mov r14, r11
    r14 = v6648;

    // 0x141729701: mov r14, rsi
    r14 = v6576;

    // 0x141729704: xor r14, r11
    r14 = v6704;

    // 0x14172970b: mov rcx, r14
    rcx = v6715;

    // 0x141729712: mov r12, r14
    r12 = v6715;

    // 0x141729719: shr r12, cl
    r12 = v6730;

    // 0x141729733: mov rax, qword ptr [rbp - 0x58]
    rax = v4112;

    // 0x14172973a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2826;

    // 0x141729750: mov rax, qword ptr [rbp - 0x48]
    rax = v5509;

    // 0x14172976a: mov rax, rsi
    rax = v6576;

    // 0x14172976d: xor rax, r11
    rax = v6816;

    // 0x141729774: mov rcx, rax
    rcx = v6827;

    // 0x14172977b: mov r12, rax
    r12 = v6827;

    // 0x141729785: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5984;

    // 0x1417297b8: xor rsi, rax
    rsi = v6913;

    // 0x1417297bf: mov rcx, rsi
    rcx = v6922;

    // 0x1417297c6: mov r8, rsi
    r8 = v6922;

    // 0x1417297e1: mov r12, qword ptr [rbp - 0x80]
    r12 = v3302;

    // 0x1417297e5: sub r8, r12
    r8 = t228;

    // 0x1417297e8: mov rax, r8
    rax = v6980;

    // 0x1417297eb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6521;

    // 0x1417297f2: sub rax, rdx
    rax = t229;

    // 0x1417297f5: sub rax, r13
    rax = v6992;

    // 0x1417297f8: sub rax, r9
    rax = v7000;

    // 0x141729805: add rsi, rax
    rsi = t230;

    // 0x141729812: mov r11, qword ptr [rbp - 0x88]
    r11 = v5580;

    // 0x141729819: xor r11, rax
    r11 = t231;

    // 0x14172981c: imul r11, rax
    r11 = t232;

    // 0x141729820: mov rcx, r11
    rcx = v7037;

    // 0x141729823: shr rcx, 0x3c
    rcx = t233;

    // 0x141729827: mov rbx, r11
    rbx = v7037;

    // 0x14172982a: shr rbx, 0x20
    rbx = t234;

    // 0x14172982e: shr rbx, cl
    rbx = t235;

    // 0x141729831: mov r14, qword ptr [rbp - 0x10]
    r14 = v5892;

    // 0x14172983c: xor rbx, r11
    rbx = t236;

    // 0x14172983f: imul rbx, rax
    rbx = t237;

    // 0x141729843: xor rbx, qword ptr [rbp - 0x38]
    rbx = t238;

    // 0x141729847: sub rbx, rdx
    rbx = t239;

    // 0x14172984a: sub rbx, r12
    rbx = t240;

    // 0x14172984d: sub rbx, r13
    rbx = v7112;

    // 0x141729854: sub rbx, r9
    rbx = v7120;

    // 0x141729857: sub rbx, rsi
    rbx = v7132;

    // 0x141729864: add rax, rbx
    rax = t241;

    // 0x141729867: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6463;

    // 0x14172986b: add rcx, qword ptr [rbp - 0xf0]
    rcx = t242;

    // 0x141729872: add rcx, rdi
    rcx = t243;

    // 0x141729875: add rcx, r9
    rcx = v7168;

    // 0x141729878: add rcx, rsi
    rcx = v7176;

    // 0x14172987f: add rcx, rax
    rcx = v7184;

    // 0x14172988c: lea rax, [r11 + rcx]
    rax = t244;

    // 0x141729890: add rax, 0x3768a
    rax = t245;

    // 0x141729896: mov r13, rcx
    r13 = v7196;

    // 0x141729899: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1417298ad: mov rax, qword ptr [rbp - 0xb0]
    rax = v3868;

    // 0x1417298b4: imul rbx, rax
    rbx = t246;

    // 0x1417298c5: imul rcx, rax
    rcx = t247;

    // 0x1417298c9: mov rax, qword ptr [rbp - 0xa8]
    rax = v3921;

    // 0x1417298d0: add rbx, rax
    rbx = t248;

    // 0x1417298d3: sub rcx, rax
    rcx = t249;

    // 0x1417298e7: imul rax, qword ptr [rbp - 0x60]
    rax = t250;

    // 0x1417298f6: mov r14, qword ptr [rbp - 0x58]
    r14 = v4112;

    // 0x1417298fd: add rdx, rax
    rdx = t251;

    // 0x141729909: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5033;

    // 0x14172992c: mov rcx, r14
    rcx = v7289;

    // 0x14172995e: add r10, rdx
    r10 = t252;

    // 0x14172996d: sub rax, r12
    rax = t253;

    // 0x141729970: mov r14, qword ptr [rbp - 0x78]
    r14 = v6427;

    // 0x141729974: imul rax, r14
    rax = t254;

    // 0x141729978: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6502;

    // 0x14172997c: sub rcx, rax
    rcx = t255;

    // 0x141729989: add rdx, rcx
    rdx = t256;

    // 0x14172998c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3850;

    // 0x141729997: add rdx, rax
    rdx = v7469;

    // 0x14172999a: mov rax, qword ptr [rbp - 8]
    rax = v6003;

    // 0x14172999e: sub rax, rdx
    rax = t257;

    // 0x1417299a1: mov r12, rdx
    r12 = v7499;

    // 0x1417299b2: add rdx, rax
    rdx = t258;

    // 0x1417299b5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6784;

    // 0x1417299c1: sub r8, r12
    r8 = t259;

    // 0x1417299c4: sub r8, rdx
    r8 = v7557;

    // 0x1417299d1: add rdx, r8
    rdx = t260;

    // 0x1417299d4: mov r9, r11
    r9 = v7204;

    // 0x1417299d7: add r13, r11
    r13 = t261;

    // 0x1417299ec: add r10, r8
    r10 = v7442;

    // 0x141729a0a: mov rax, qword ptr [rbp - 0x90]
    rax = v3464;

    // 0x141729a11: sub r12, rax
    r12 = v7637;

    // 0x141729a18: mov r10, rcx
    r10 = v7540;

    // 0x141729a1b: add r12, rax
    r12 = v7641;

    // 0x141729a1e: sub rdi, r12
    rdi = v7633;

    // 0x141729a34: mov rcx, r15
    rcx = v6953;

    // 0x141729a47: imul rax, r14
    rax = t262;

    // 0x141729a55: add r13, rax
    r13 = t263;

    // 0x141729a58: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3672;

    // 0x141729a5f: imul r13, r15
    r13 = v7721;

    // 0x141729a63: sub rax, r13
    rax = t264;

    // 0x141729a70: add rdx, rax
    rdx = t265;

    // 0x141729a7b: mov r11, rsi
    r11 = v7493;

    // 0x141729a7e: sub rax, rdx
    rax = v7735;

    // 0x141729a81: add r9, rax
    r9 = t266;

    // 0x141729a8c: sub rax, r9
    rax = v7770;

    // 0x141729a9d: add rdx, rax
    rdx = t267;

    // 0x141729aa8: mov r9, rcx
    r9 = v7703;

    // 0x141729aab: or r9, r10
    r9 = v7655;

    // 0x141729aae: mov rax, qword ptr [rbp - 0xa8]
    rax = v7262;

    // 0x141729ab9: add rbx, rax
    rbx = v7254;

    // 0x141729abc: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3973;

    // 0x141729ac3: sub rsi, rax
    rsi = v7868;

    // 0x141729ac6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7068;

    // 0x141729ace: add rsi, rbx
    rsi = v7860;

    // 0x141729ad1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x141729ae6: mov rax, qword ptr [rbp - 0xf8]
    rax = v4133;

    // 0x141729aed: imul rdi, rax
    rdi = t268;

    // 0x141729af1: mov r10, r14
    r10 = v7467;

    // 0x141729af4: imul r10, rax
    r10 = t269;

    // 0x141729b02: imul rsi, r10
    rsi = t270;

    // 0x141729b06: add rsi, rdi
    rsi = t271;

    // 0x141729b13: imul rdi, r10
    rdi = t272;

    // 0x141729b25: imul rbx, rax
    rbx = t273;

    // 0x141729b29: add rbx, rdi
    rbx = t274;

    // 0x141729b2c: mov r14, rbx
    r14 = v7947;

    // 0x141729b2f: imul r14, r15
    r14 = v7955;

    // 0x141729b3d: imul r15, rax
    r15 = t275;

    // 0x141729b41: sub rdi, r14
    rdi = t276;

    // 0x141729b44: add r15, rdi
    r15 = t277;

    // 0x141729b4b: add r14, r15
    r14 = v7957;

    // 0x141729b4e: add rsi, r14
    rsi = t278;

    // 0x141729b51: sub rbx, r14
    rbx = t279;

    // 0x141729b54: imul rax, r10
    rax = t280;

    // 0x141729b58: add rax, qword ptr [rbp - 0xb0]
    rax = t281;

    // 0x141729b5f: add rax, rdi
    rax = t282;

    // 0x141729b62: sub rax, r15
    rax = v8023;

    // 0x141729b69: add rsi, rbx
    rsi = v7995;

    // 0x141729b6c: sub rax, rbx
    rax = v8031;

    // 0x141729b79: add rdi, rax
    rdi = t283;

    // 0x141729b7c: mov r10, rcx
    r10 = v7878;

    // 0x141729b83: add rdi, rsi
    rdi = v8043;

    // 0x141729b99: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4146;

    // 0x141729b9d: add rsi, rdi
    rsi = v8100;

    // 0x141729ba0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7618;

    // 0x141729ba7: add rsi, rcx
    rsi = v8102;

    // 0x141729baa: add rcx, rdi
    rcx = v8100;

    // 0x141729bbb: add r8, r11
    r8 = v8130;

    // 0x141729bbe: sub r8, rcx
    r8 = t284;

    // 0x141729bc5: add r8, rsi
    r8 = v8112;

    // 0x141729bd9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3947;

    // 0x141729be0: imul rcx, rax
    rcx = t285;

    // 0x141729be8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6427;

    // 0x141729bec: imul rax, rcx
    rax = t286;

    // 0x141729c01: mov rax, qword ptr [rbp - 0x68]
    rax = v3339;

    // 0x141729c05: imul rdx, rax
    rdx = t287;

    // 0x141729c0d: imul rax, rcx
    rax = t288;

    // 0x141729c15: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3672;

    // 0x141729c1c: mov rbx, r8
    rbx = v8247;

    // 0x141729c1f: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3850;

    // 0x141729c26: or rbx, r14
    rbx = v8249;

    // 0x141729c29: or rbx, r9
    rbx = v8253;

    // 0x141729c2c: mov r15, rbx
    r15 = v8260;

    // 0x141729c2f: or rbx, rcx
    rbx = t289;

    // 0x141729c3c: imul rax, rcx
    rax = t290;

    // 0x141729c4e: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3176;

    // 0x141729c55: imul rdx, rdi
    rdx = t291;

    // 0x141729c59: imul rcx, rdi
    rcx = t292;

    // 0x141729c67: imul r10, rcx
    r10 = t293;

    // 0x141729c6b: add r10, rdx
    r10 = t294;

    // 0x141729c78: imul rdx, rcx
    rdx = t295;

    // 0x141729c86: imul rsi, rdi
    rsi = t296;

    // 0x141729c8a: add rsi, rdx
    rsi = t297;

    // 0x141729c8d: mov rcx, rsi
    rcx = v8331;

    // 0x141729c90: imul rcx, r8
    rcx = v8339;

    // 0x141729c9e: imul rax, rdi
    rax = t298;

    // 0x141729ca2: add rax, rdx
    rax = t299;

    // 0x141729ca5: sub rax, rcx
    rax = t300;

    // 0x141729cac: add r10, rcx
    r10 = t301;

    // 0x141729caf: sub rsi, rcx
    rsi = t302;

    // 0x141729cb2: add r10, rax
    r10 = v8371;

    // 0x141729cb5: sub rsi, rax
    rsi = v8379;

    // 0x141729cb8: mov rax, qword ptr [rbp - 0x110]
    rax = v3806;

    // 0x141729cbf: or rax, qword ptr [rbp - 0x108]
    rax = v8403;

    // 0x141729cc6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3746;

    // 0x141729cd0: mov rax, qword ptr [rbp - 0xd8]
    rax = v3777;

    // 0x141729cda: mov r14, qword ptr [rbp - 0x10]
    r14 = v7068;

    // 0x141729cde: or rax, r14
    rax = v8423;

    // 0x141729ce1: or rax, r9
    rax = v8432;

    // 0x141729ceb: or r9, r14
    r9 = v8430;

    // 0x141729cfc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5580;

    // 0x141729d03: mov r8, rdi
    r8 = v8470;

    // 0x141729d06: xor r8, r9
    r8 = t303;

    // 0x141729d09: imul r8, r9
    r8 = t304;

    // 0x141729d0d: mov rcx, r8
    rcx = v8481;

    // 0x141729d10: shr rcx, 0x3c
    rcx = t305;

    // 0x141729d14: mov rax, r8
    rax = v8481;

    // 0x141729d17: shr rax, 0x20
    rax = t306;

    // 0x141729d1b: shr rax, cl
    rax = t307;

    // 0x141729d1e: xor r8d, eax
    r8 = t308;

    // 0x141729d2b: xor rdi, rax
    rdi = t309;

    // 0x141729d2e: imul rdi, rax
    rdi = t310;

    // 0x141729d32: mov rcx, rdi
    rcx = v8527;

    // 0x141729d35: shr rcx, 0x3c
    rcx = t311;

    // 0x141729d39: mov rdx, rdi
    rdx = v8527;

    // 0x141729d3c: shr rdx, 0x20
    rdx = t312;

    // 0x141729d40: shr rdx, cl
    rdx = t313;

    // 0x141729d43: imul r9d, r8d
    r9 = t314;

    // 0x141729d47: xor edi, edx
    rdi = t315;

    // 0x141729d49: imul eax, edi
    rax = t316;

    // 0x141729d4c: xor eax, r9d
    rax = t317;

    // 0x141729d4f: mov ecx, eax
    rcx = t317;

    // 0x141729d51: xor cl, 0xca
    rcx = t318;

    // 0x141729d54: add cl, 0xf9
    rcx = t319;

    // 0x141729d57: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5033;

    // 0x141729d5f: add rsi, r10
    rsi = v8387;

    // 0x141729d62: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2673;

    // 0x141729d72: mov ecx, eax
    rcx = t317;

    // 0x141729d74: xor cl, 0xc5
    rcx = t320;

    // 0x141729d77: add cl, 0xf6
    rcx = t321;

    // 0x141729d80: xor al, 0x52
    rax = t322;

    // 0x141729d82: add al, 0x79
    rax = t323;

    // 0x141729d86: mov ecx, eax
    rcx = t324;

    // 0x141729d8e: sub rdx, r12
    rdx = v8705;

    // 0x141729d91: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7673;

    // 0x141729d95: sub rdx, rcx
    rdx = v8707;

    // 0x141729d9c: add rdx, r12
    rdx = v7657;

    // 0x141729d9f: add rdx, rcx
    rdx = v8715;

    // 0x141729da9: mov r12, r8
    r12 = v8618;

    // 0x141729db6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8198;

    // 0x141729dbd: imul rax, rdx
    rax = t325;

    // 0x141729dc1: add rax, qword ptr [rbp - 0x18]
    rax = t326;

    // 0x141729dcf: imul rcx, rdx
    rcx = t327;

    // 0x141729dd3: add rcx, qword ptr [rbp - 0x128]
    rcx = t328;

    // 0x141729dda: or r15, r14
    r15 = v8267;

    // 0x141729ddd: imul rcx, r15
    rcx = v8780;

    // 0x141729de1: add rcx, rax
    rcx = t329;

    // 0x141729df5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8232;

    // 0x141729df9: imul rax, rdx
    rax = t330;

    // 0x141729dfd: add rax, qword ptr [rbp - 0x20]
    rax = t331;

    // 0x141729e0b: imul rcx, rdx
    rcx = t332;

    // 0x141729e0f: add rcx, qword ptr [rbp - 0x130]
    rcx = t333;

    // 0x141729e16: imul rcx, r15
    rcx = v8840;

    // 0x141729e1a: add rcx, rax
    rcx = t334;

    // 0x141729e2e: imul rax, qword ptr [rbp - 0xd8]
    rax = v8871;

    // 0x141729e43: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v4172;

    // 0x141729e52: mov rax, qword ptr [rbp - 0x90]
    rax = v3464;

    // 0x141729e59: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4185;

    // 0x141729e60: sub rcx, rax
    rcx = v8904;

    // 0x141729e63: imul rbx, rcx
    rbx = t335;

    // 0x141729e67: sub r11, rax
    r11 = v8130;

    // 0x141729e6a: add rax, rbx
    rax = v8914;

    // 0x141729e6d: sub r11, rbx
    r11 = t336;

    // 0x141729e74: add r11, rax
    r11 = v8926;

    // 0x141729e7e: mov rax, qword ptr [rbp - 0x58]
    rax = v7499;

    // 0x141729e82: add rax, qword ptr [rbp - 0xf0]
    rax = t337;

    // 0x141729e89: add rax, qword ptr [rbp - 0x80]
    rax = v8967;

    // 0x141729e8d: mov rcx, rax
    rcx = v8975;

    // 0x141729e9a: add rax, rcx
    rax = t338;

    // 0x141729e9d: add rax, qword ptr [rbp - 0xa0]
    rax = v8987;

    // 0x141729eab: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7830;

    // 0x141729eaf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7801;

    // 0x141729eb3: sub rcx, rsi
    rcx = v9016;

    // 0x141729ec0: add rax, rcx
    rax = t339;

    // 0x141729ec7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4159;

    // 0x141729ece: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7585;

    // 0x141729ed2: add rcx, rdx
    rcx = t340;

    // 0x141729ed5: add rcx, 0x3768a
    rcx = t341;

    // 0x141729edc: add r13, qword ptr [rbp - 0x60]
    r13 = t342;

    // 0x141729ee0: add r13, qword ptr [rbp - 8]
    r13 = v9060;

    // 0x141729ee4: add r13, qword ptr [rbp - 0x50]
    r13 = v9068;

    // 0x141729ee8: add r13, rsi
    r13 = v9076;

    // 0x141729eeb: add r13, rax
    r13 = v9084;

    // 0x141729ef8: add rax, r13
    rax = t343;

    // 0x141729efb: add rax, rcx
    rax = t344;

    // 0x141729f05: pop rbp
    rbp = v2057;

    // 0x1403f91a4: mov rsp, r12
    rsp = v8756;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7884;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8075;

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
    rsi = v8158;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8610;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8737;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8799;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8852;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8887;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8946;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f91b4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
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
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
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

    // 0x1403ba615: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e0c47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e0c58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141728b36: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141728b49: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141728b6c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8aa434d572e5c416;

    // 0x141728b75: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x141728b80: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2843;

    // 0x141728ba5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x141728bb6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1249a9635f97ac6e;

    // 0x141728ca5: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t429;
    *(uint8_t*)0x7fff001fecfe = t430;
    *(uint8_t*)0x7fff001fecfd = t431;
    *(uint8_t*)0x7fff001fecfc = t432;
    *(uint8_t*)0x7fff001fecfb = t433;
    *(uint8_t*)0x7fff001fecfa = t434;
    *(uint8_t*)0x7fff001fecf9 = t435;
    *(uint64_t*)0x7fff001fecf8 = v3176;

    // 0x141728cbd: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t436;
    *(uint8_t*)0x7fff001fee2e = t437;
    *(uint8_t*)0x7fff001fee2d = t438;
    *(uint8_t*)0x7fff001fee2c = t439;
    *(uint8_t*)0x7fff001fee2b = t440;
    *(uint8_t*)0x7fff001fee2a = t441;
    *(uint8_t*)0x7fff001fee29 = t442;
    *(uint64_t*)0x7fff001fee28 = v3191;

    // 0x141728cff: cmp r9, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x141728d0a: and eax, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x141728d10: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v3302;

    // 0x141728d1b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t452;
    *(uint8_t*)0x7fff001fed46 = t453;
    *(uint8_t*)0x7fff001fed45 = t454;
    *(uint8_t*)0x7fff001fed44 = t455;
    *(uint8_t*)0x7fff001fed43 = t456;
    *(uint8_t*)0x7fff001fed42 = t457;
    *(uint8_t*)0x7fff001fed41 = t458;
    *(uint64_t*)0x7fff001fed40 = v3319;

    // 0x141728d22: mov edi, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x141728d25: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
    *(uint64_t*)0x7fff001fedc8 = v3339;

    // 0x141728d49: cmp rcx, rdx
    *(bytes<0>*)<sym> = t467;

    // 0x141728d53: cmp rax, 0x3f
    *(bytes<0>*)<sym> = t468;

    // 0x141728d57: adc ebx, 0
    *(bytes<0>*)<sym> = t469;

    // 0x141728d5d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t470;
    *(uint8_t*)0x7fff001fedbe = t471;
    *(uint8_t*)0x7fff001fedbd = t472;
    *(uint8_t*)0x7fff001fedbc = t473;
    *(uint8_t*)0x7fff001fedbb = t474;
    *(uint8_t*)0x7fff001fedba = t475;
    *(uint8_t*)0x7fff001fedb9 = t476;
    *(uint64_t*)0x7fff001fedb8 = v3403;

    // 0x141728d67: cmp rcx, r10
    *(bytes<0>*)<sym> = t477;

    // 0x141728d6a: sbb ebx, 0
    *(bytes<0>*)<sym> = t478;

    // 0x141728d6d: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v3445;

    // 0x141728e2f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3672;

    // 0x141728e36: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3513;

    // 0x141728e52: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7a939025f3a250cd;

    // 0x141728e58: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3746;

    // 0x141728e75: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3777;

    // 0x141728e90: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3806;

    // 0x141728ea0: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x141728eac: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x141728eb8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v3868;

    // 0x141728ef7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t493;
    *(uint8_t*)0x7fff001fed8e = t494;
    *(uint8_t*)0x7fff001fed8d = t495;
    *(uint8_t*)0x7fff001fed8c = t496;
    *(uint8_t*)0x7fff001fed8b = t497;
    *(uint8_t*)0x7fff001fed8a = t498;
    *(uint8_t*)0x7fff001fed89 = t499;
    *(uint64_t*)0x7fff001fed88 = v3921;

    // 0x141728f05: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t500;
    *(uint8_t*)0x7fff001fed66 = t501;
    *(uint8_t*)0x7fff001fed65 = t502;
    *(uint8_t*)0x7fff001fed64 = t503;
    *(uint8_t*)0x7fff001fed63 = t504;
    *(uint8_t*)0x7fff001fed62 = t505;
    *(uint8_t*)0x7fff001fed61 = t506;
    *(uint64_t*)0x7fff001fed60 = v3947;

    // 0x141728f14: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t507;
    *(uint8_t*)0x7fff001fed36 = t508;
    *(uint8_t*)0x7fff001fed35 = t509;
    *(uint8_t*)0x7fff001fed34 = t510;
    *(uint8_t*)0x7fff001fed33 = t511;
    *(uint8_t*)0x7fff001fed32 = t512;
    *(uint8_t*)0x7fff001fed31 = t513;
    *(uint64_t*)0x7fff001fed30 = v3973;

    // 0x141728f31: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t514;
    *(uint8_t*)0x7fff001fed0e = t515;
    *(uint8_t*)0x7fff001fed0d = t516;
    *(uint8_t*)0x7fff001fed0c = t517;
    *(uint8_t*)0x7fff001fed0b = t518;
    *(uint8_t*)0x7fff001fed0a = t519;
    *(uint8_t*)0x7fff001fed09 = t520;
    *(uint64_t*)0x7fff001fed08 = v3998;

    // 0x141728f4f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t521;
    *(uint8_t*)0x7fff001fed06 = t522;
    *(uint8_t*)0x7fff001fed05 = t523;
    *(uint8_t*)0x7fff001fed04 = t524;
    *(uint8_t*)0x7fff001fed03 = t525;
    *(uint8_t*)0x7fff001fed02 = t526;
    *(uint8_t*)0x7fff001fed01 = t527;
    *(uint64_t*)0x7fff001fed00 = v4023;

    // 0x141728f56: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3464;

    // 0x141728f75: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x141728f93: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1249a9635f97ac6d;

    // 0x141728f96: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141728fa2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t528;
    *(uint8_t*)0x7fff001fed3e = t529;
    *(uint8_t*)0x7fff001fed3d = t530;
    *(uint8_t*)0x7fff001fed3c = t531;
    *(uint8_t*)0x7fff001fed3b = t532;
    *(uint8_t*)0x7fff001fed3a = t533;
    *(uint8_t*)0x7fff001fed39 = t534;
    *(uint64_t*)0x7fff001fed38 = v4133;

    // 0x141728fb1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t535;
    *(uint8_t*)0x7fff001fedd6 = t536;
    *(uint8_t*)0x7fff001fedd5 = t537;
    *(uint8_t*)0x7fff001fedd4 = t538;
    *(uint8_t*)0x7fff001fedd3 = t539;
    *(uint8_t*)0x7fff001fedd2 = t540;
    *(uint8_t*)0x7fff001fedd1 = t541;
    *(uint64_t*)0x7fff001fedd0 = v4146;

    // 0x141728fbd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v4159;

    // 0x141728fcc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t542;
    *(uint8_t*)0x7fff001fed56 = t543;
    *(uint8_t*)0x7fff001fed55 = t544;
    *(uint8_t*)0x7fff001fed54 = t545;
    *(uint8_t*)0x7fff001fed53 = t546;
    *(uint8_t*)0x7fff001fed52 = t547;
    *(uint8_t*)0x7fff001fed51 = t548;
    *(uint64_t*)0x7fff001fed50 = v4172;

    // 0x141728fdb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t549;
    *(uint8_t*)0x7fff001fed1e = t550;
    *(uint8_t*)0x7fff001fed1d = t551;
    *(uint8_t*)0x7fff001fed1c = t552;
    *(uint8_t*)0x7fff001fed1b = t553;
    *(uint8_t*)0x7fff001fed1a = t554;
    *(uint8_t*)0x7fff001fed19 = t555;
    *(uint64_t*)0x7fff001fed18 = v4185;

    // 0x141728ff1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4204;

    // 0x14172900d: mov ecx, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x141729010: and ecx, 0xfffffc
    *(bytes<0>*)<sym> = t557;

    // 0x141729016: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t556;

    // 0x14172901f: and esi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x141729024: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4202;

    // 0x141729036: mov edi, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x141729039: and edi, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x14172903e: cmp ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141729044: add eax, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x141729047: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t563;

    // 0x141729054: and edx, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x141729061: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v4361;

    // 0x141729065: add r11d, esi
    *(bytes<0>*)<sym> = t572;

    // 0x14172906a: cmp edi, edx
    *(bytes<0>*)<sym> = t573;

    // 0x141729073: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4112;

    // 0x141729080: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0xc68a4fc8;

    // 0x141729083: sub eax, edx
    *(bytes<0>*)<sym> = t574;

    // 0x141729085: and eax, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x14172908e: cmp eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x141729093: and edx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x141729096: or edx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x141729098: add edx, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x1417290d7: lea edi, [r15 + rcx]
    *(bytes<0>*)<sym> = t580;

    // 0x1417290e4: mov esi, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x1417290e6: and esi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1417290e8: and ebx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1417290f1: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141729102: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141729110: and edi, edx
    *(bytes<0>*)<sym> = t582;

    // 0x141729112: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141729118: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172911e: sub eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x141729120: shl eax, 0x13
    *(bytes<0>*)<sym> = t584;

    // 0x141729123: or eax, edi
    *(bytes<0>*)<sym> = t585;

    // 0x141729125: mov dword ptr [r14 + r9], eax
    *(uint8_t*)0x7fff001fedc3 = t586;
    *(uint8_t*)0x7fff001fedc2 = t587;
    *(uint8_t*)0x7fff001fedc1 = t588;
    *(uint8_t*)0x7fff001fedc0 = t589;
    *(uint32_t*)0x7fff001fedc0 = v4712;

    // 0x141729173: lea edx, [rax + r10]
    *(bytes<0>*)<sym> = t556;

    // 0x141729177: and edx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x141729180: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4790;

    // 0x14172918f: cmp ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x141729194: add r13d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1417291aa: add edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t572;

    // 0x1417291ad: and ecx, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x1417291b2: cmp esi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1417291b8: sub r13d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t595;

    // 0x1417291bc: and r13d, r9d
    *(bytes<0>*)<sym> = t596;

    // 0x1417291c6: cmp r13d, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1417291cc: and ecx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1417291ce: or ecx, edi
    *(bytes<0>*)<sym> = t599;

    // 0x1417291d0: add ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x141729295: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5033;

    // 0x1417292cd: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417292d5: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14172930d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5509;

    // 0x1417293bc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t601;
    *(uint8_t*)0x7fff001fedae = t602;
    *(uint8_t*)0x7fff001fedad = t603;
    *(uint8_t*)0x7fff001fedac = t604;
    *(uint8_t*)0x7fff001fedab = t605;
    *(uint8_t*)0x7fff001fedaa = t606;
    *(uint8_t*)0x7fff001feda9 = t607;
    *(uint64_t*)0x7fff001feda8 = v5580;

    // 0x1417293f2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t608;
    *(uint8_t*)0x7fff001fedfe = t609;
    *(uint8_t*)0x7fff001fedfd = t610;
    *(uint8_t*)0x7fff001fedfc = t611;
    *(uint8_t*)0x7fff001fedfb = t612;
    *(uint8_t*)0x7fff001fedfa = t613;
    *(uint8_t*)0x7fff001fedf9 = t614;
    *(uint64_t*)0x7fff001fedf8 = v5676;

    // 0x14172944e: cmp r11, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x141729459: and ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x14172945b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t617;
    *(uint8_t*)0x7fff001fee26 = t618;
    *(uint8_t*)0x7fff001fee25 = t619;
    *(uint8_t*)0x7fff001fee24 = t620;
    *(uint8_t*)0x7fff001fee23 = t621;
    *(uint8_t*)0x7fff001fee22 = t622;
    *(uint8_t*)0x7fff001fee21 = t623;
    *(uint64_t*)0x7fff001fee20 = v5892;

    // 0x1417294ad: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5984;

    // 0x1417294be: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t624;
    *(uint8_t*)0x7fff001fee2e = t625;
    *(uint8_t*)0x7fff001fee2d = t626;
    *(uint8_t*)0x7fff001fee2c = t627;
    *(uint8_t*)0x7fff001fee2b = t628;
    *(uint8_t*)0x7fff001fee2a = t629;
    *(uint8_t*)0x7fff001fee29 = t630;
    *(uint64_t*)0x7fff001fee28 = v6003;

    // 0x1417294d9: cmp rcx, 1
    *(bytes<0>*)<sym> = t631;

    // 0x1417294e1: adc r9d, -1
    *(bytes<0>*)<sym> = t632;

    // 0x1417294e9: mov dword ptr [rbx + rdx], eax
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint8_t*)0x7fff001fedc0 = 0xff;
    *(uint32_t*)0x7fff001fedc0 = 0xffffffff;

    // 0x1417294ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1417294ef: adc r9d, 0
    *(bytes<0>*)<sym> = t634;

    // 0x141729611: movzx eax, al
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x141729614: and eax, edx
    *(bytes<0>*)<sym> = t637;

    // 0x141729616: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t638;
    *(uint8_t*)0x7fff001fedbe = t639;
    *(uint8_t*)0x7fff001fedbd = t640;
    *(uint8_t*)0x7fff001fedbc = t641;
    *(uint8_t*)0x7fff001fedbb = t642;
    *(uint8_t*)0x7fff001fedba = t643;
    *(uint8_t*)0x7fff001fedb9 = t644;
    *(uint64_t*)0x7fff001fedb8 = v6427;

    // 0x141729629: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v6463;

    // 0x14172964b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t652;
    *(uint8_t*)0x7fff001fede6 = t653;
    *(uint8_t*)0x7fff001fede5 = t654;
    *(uint8_t*)0x7fff001fede4 = t655;
    *(uint8_t*)0x7fff001fede3 = t656;
    *(uint8_t*)0x7fff001fede2 = t657;
    *(uint8_t*)0x7fff001fede1 = t658;
    *(uint64_t*)0x7fff001fede0 = v6502;

    // 0x141729653: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t659;
    *(uint8_t*)0x7fff001fed9e = t660;
    *(uint8_t*)0x7fff001fed9d = t661;
    *(uint8_t*)0x7fff001fed9c = t662;
    *(uint8_t*)0x7fff001fed9b = t663;
    *(uint8_t*)0x7fff001fed9a = t664;
    *(uint8_t*)0x7fff001fed99 = t665;
    *(uint64_t*)0x7fff001fed98 = v6521;

    // 0x141729745: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6784;

    // 0x141729789: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5965;

    // 0x1417297a7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6df7daea607b22bd;

    // 0x141729838: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7068;

    // 0x1417298a0: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v7208;

    // 0x1417298d6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t673;
    *(uint8_t*)0x7fff001fed8e = t674;
    *(uint8_t*)0x7fff001fed8d = t675;
    *(uint8_t*)0x7fff001fed8c = t676;
    *(uint8_t*)0x7fff001fed8b = t677;
    *(uint8_t*)0x7fff001fed8a = t678;
    *(uint8_t*)0x7fff001fed89 = t679;
    *(uint64_t*)0x7fff001fed88 = v7262;

    // 0x141729932: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x81;
    *(uint8_t*)0x7fff001fed86 = 0x9;
    *(uint8_t*)0x7fff001fed85 = 0xe7;
    *(uint8_t*)0x7fff001fed84 = 0x24;
    *(uint8_t*)0x7fff001fed83 = 0x76;
    *(uint8_t*)0x7fff001fed82 = 0xf0;
    *(uint8_t*)0x7fff001fed81 = 0x8a;
    *(uint64_t*)0x7fff001fed80 = v7378;

    // 0x141729946: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7398;

    // 0x1417299a4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t680;
    *(uint8_t*)0x7fff001fedde = t681;
    *(uint8_t*)0x7fff001feddd = t682;
    *(uint8_t*)0x7fff001feddc = t683;
    *(uint8_t*)0x7fff001feddb = t684;
    *(uint8_t*)0x7fff001fedda = t685;
    *(uint8_t*)0x7fff001fedd9 = t686;
    *(uint64_t*)0x7fff001fedd8 = v7499;

    // 0x1417299bd: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7542;

    // 0x1417299da: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t687;
    *(uint8_t*)0x7fff001fee06 = t688;
    *(uint8_t*)0x7fff001fee05 = t689;
    *(uint8_t*)0x7fff001fee04 = t690;
    *(uint8_t*)0x7fff001fee03 = t691;
    *(uint8_t*)0x7fff001fee02 = t692;
    *(uint8_t*)0x7fff001fee01 = t693;
    *(uint64_t*)0x7fff001fee00 = v7585;

    // 0x1417299f3: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7618;

    // 0x141729a25: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7673;

    // 0x141729a2d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7688;

    // 0x141729a77: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7753;

    // 0x141729a88: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7786;

    // 0x141729a8f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t694;
    *(uint8_t*)0x7fff001fedee = t695;
    *(uint8_t*)0x7fff001feded = t696;
    *(uint8_t*)0x7fff001fedec = t697;
    *(uint8_t*)0x7fff001fedeb = t698;
    *(uint8_t*)0x7fff001fedea = t699;
    *(uint8_t*)0x7fff001fede9 = t700;
    *(uint64_t*)0x7fff001fede8 = v7801;

    // 0x141729aa4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7830;

    // 0x141729ad8: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t701;
    *(uint8_t*)0x7fff001fee4e = t702;
    *(uint8_t*)0x7fff001fee4d = t703;
    *(uint8_t*)0x7fff001fee4c = t704;
    *(uint8_t*)0x7fff001fee4b = t705;
    *(uint8_t*)0x7fff001fee4a = t706;
    *(uint8_t*)0x7fff001fee49 = t707;
    *(uint64_t*)0x7fff001fee48 = v7884;

    // 0x141729b86: mov qword ptr [rdx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t708;
    *(uint8_t*)0x7fff001fee76 = t709;
    *(uint8_t*)0x7fff001fee75 = t710;
    *(uint8_t*)0x7fff001fee74 = t711;
    *(uint8_t*)0x7fff001fee73 = t712;
    *(uint8_t*)0x7fff001fee72 = t713;
    *(uint8_t*)0x7fff001fee71 = t714;
    *(uint64_t*)0x7fff001fee70 = v8075;

    // 0x141729bc8: mov qword ptr [rdx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t715;
    *(uint8_t*)0x7fff001feece = t716;
    *(uint8_t*)0x7fff001feecd = t717;
    *(uint8_t*)0x7fff001feecc = t718;
    *(uint8_t*)0x7fff001feecb = t719;
    *(uint8_t*)0x7fff001feeca = t720;
    *(uint8_t*)0x7fff001feec9 = t721;
    *(uint64_t*)0x7fff001feec8 = v8158;

    // 0x141729be4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t722;
    *(uint8_t*)0x7fff001fee1e = t723;
    *(uint8_t*)0x7fff001fee1d = t724;
    *(uint8_t*)0x7fff001fee1c = t725;
    *(uint8_t*)0x7fff001fee1b = t726;
    *(uint8_t*)0x7fff001fee1a = t727;
    *(uint8_t*)0x7fff001fee19 = t728;
    *(uint64_t*)0x7fff001fee18 = v8181;

    // 0x141729bf0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t729;
    *(uint8_t*)0x7fff001fed66 = t730;
    *(uint8_t*)0x7fff001fed65 = t731;
    *(uint8_t*)0x7fff001fed64 = t732;
    *(uint8_t*)0x7fff001fed63 = t733;
    *(uint8_t*)0x7fff001fed62 = t734;
    *(uint8_t*)0x7fff001fed61 = t735;
    *(uint64_t*)0x7fff001fed60 = v8198;

    // 0x141729c09: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t736;
    *(uint8_t*)0x7fff001fee16 = t737;
    *(uint8_t*)0x7fff001fee15 = t738;
    *(uint8_t*)0x7fff001fee14 = t739;
    *(uint8_t*)0x7fff001fee13 = t740;
    *(uint8_t*)0x7fff001fee12 = t741;
    *(uint8_t*)0x7fff001fee11 = t742;
    *(uint64_t*)0x7fff001fee10 = v8217;

    // 0x141729c11: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t743;
    *(uint8_t*)0x7fff001fedce = t744;
    *(uint8_t*)0x7fff001fedcd = t745;
    *(uint8_t*)0x7fff001fedcc = t746;
    *(uint8_t*)0x7fff001fedcb = t747;
    *(uint8_t*)0x7fff001fedca = t748;
    *(uint8_t*)0x7fff001fedc9 = t749;
    *(uint64_t*)0x7fff001fedc8 = v8232;

    // 0x141729c40: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t750;
    *(uint8_t*)0x7fff001fedd6 = t751;
    *(uint8_t*)0x7fff001fedd5 = t752;
    *(uint8_t*)0x7fff001fedd4 = t753;
    *(uint8_t*)0x7fff001fedd3 = t754;
    *(uint8_t*)0x7fff001fedd2 = t755;
    *(uint8_t*)0x7fff001fedd1 = t756;
    *(uint64_t*)0x7fff001fedd0 = v8278;

    // 0x141729ce4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8439;

    // 0x141729d1e: xor r8d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x141729d43: imul r9d, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x141729d47: xor edi, edx
    *(bytes<0>*)<sym> = t759;

    // 0x141729d49: imul eax, edi
    *(bytes<0>*)<sym> = t760;

    // 0x141729d4c: xor eax, r9d
    *(bytes<0>*)<sym> = t761;

    // 0x141729d69: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t762;
    *(uint8_t*)0x7fff001fef2e = t763;
    *(uint8_t*)0x7fff001fef2d = t764;
    *(uint8_t*)0x7fff001fef2c = t765;
    *(uint8_t*)0x7fff001fef2b = t766;
    *(uint8_t*)0x7fff001fef2a = t767;
    *(uint8_t*)0x7fff001fef29 = t768;
    *(uint64_t*)0x7fff001fef28 = v8610;

    // 0x141729d86: mov ecx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x141729da2: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8737;

    // 0x141729de4: mov qword ptr [r8 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = t770;
    *(uint8_t*)0x7fff001fef4e = t771;
    *(uint8_t*)0x7fff001fef4d = t772;
    *(uint8_t*)0x7fff001fef4c = t773;
    *(uint8_t*)0x7fff001fef4b = t774;
    *(uint8_t*)0x7fff001fef4a = t775;
    *(uint8_t*)0x7fff001fef49 = t776;
    *(uint64_t*)0x7fff001fef48 = v8799;

    // 0x141729e1d: mov qword ptr [r8 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t777;
    *(uint8_t*)0x7fff001fef6e = t778;
    *(uint8_t*)0x7fff001fef6d = t779;
    *(uint8_t*)0x7fff001fef6c = t780;
    *(uint8_t*)0x7fff001fef6b = t781;
    *(uint8_t*)0x7fff001fef6a = t782;
    *(uint8_t*)0x7fff001fef69 = t783;
    *(uint64_t*)0x7fff001fef68 = v8852;

    // 0x141729e4b: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t784;
    *(uint8_t*)0x7fff001fef9e = t785;
    *(uint8_t*)0x7fff001fef9d = t786;
    *(uint8_t*)0x7fff001fef9c = t787;
    *(uint8_t*)0x7fff001fef9b = t788;
    *(uint8_t*)0x7fff001fef9a = t789;
    *(uint8_t*)0x7fff001fef99 = t790;
    *(uint64_t*)0x7fff001fef98 = v8887;

    // 0x141729e77: mov qword ptr [r8 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t791;
    *(uint8_t*)0x7fff001fefb6 = t792;
    *(uint8_t*)0x7fff001fefb5 = t793;
    *(uint8_t*)0x7fff001fefb4 = t794;
    *(uint8_t*)0x7fff001fefb3 = t795;
    *(uint8_t*)0x7fff001fefb2 = t796;
    *(uint8_t*)0x7fff001fefb1 = t797;
    *(uint64_t*)0x7fff001fefb0 = v8946;

    // 0x141729ea4: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t798;
    *(uint8_t*)0x7fff001fefde = t799;
    *(uint8_t*)0x7fff001fefdd = t800;
    *(uint8_t*)0x7fff001fefdc = t801;
    *(uint8_t*)0x7fff001fefdb = t802;
    *(uint8_t*)0x7fff001fefda = t803;
    *(uint8_t*)0x7fff001fefd9 = t804;
    *(uint64_t*)0x7fff001fefd8 = v8995;

    // 0x1403f91a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1403f91ac;

    // 0x1403f91b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1403f91b8;

    // 0x1528: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
