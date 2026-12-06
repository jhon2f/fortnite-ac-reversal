# Devirtualized pseudocode — chain driver_140481c51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140481c51` |
| seed | `0xef370242f2447da4` |
| insns_emulated | `4000` |
| expected_insns | `13691` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1411f1d46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3604 |
| raw mem_writes | 2833 |
| stmts after lifting | 6437 |
| constant-only writes before fold | 4632 |
| constant-only writes after fold  | 4632 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 2914 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xe5c804aa3915d939
   rcx = 0x0
   rdx = 0xef087f3ea524f5c9
   r12 = 0xce1c44fa7573cf57
   r13 = 0x20
   rsp = 0x7fff001fe7c0
   rip = 0x1411f1d49
```

## CSE common sub-expressions

```
    t1 = (v8870 ^ v8866)
    t2 = (v8872 * v8866)
    t3 = (v8883 >> 0x3c)
    t4 = (v8909 >> 0x36)
    t5 = zext<?>(v8920)
    t6 = (v8913 >> (zext<64>(extract<7:0>(v8885)) & 0x3f))
    t7 = (v8923 ^ v8879)
    t8 = (v8939 ^ v8937)
    t9 = (v8941 * v8937)
   t10 = (v8952 >> 0x3c)
   t11 = (v8961 >> 0x36)
   t12 = zext<?>(v8972)
   t13 = (v8965 >> (zext<64>(extract<7:0>(v8954)) & 0x3f))
   t14 = (v8930 * v8866)
   t15 = (v8988 ^ v8986)
   t16 = (v8990 * v8986)
   t17 = (v9001 >> 0x3c)
   t18 = (v9010 >> 0x36)
   t19 = zext<?>(v9021)
   t20 = (v9014 >> (zext<64>(extract<7:0>(v9003)) & 0x3f))
   t21 = (v8975 ^ v8948)
   t22 = (v9031 * v8937)
   t23 = (v9024 ^ v8997)
   t24 = (v9042 * v8986)
   t25 = (v9055 - v8749)
   t26 = (v9038 ^ v8982)
   t27 = (v9125 + v9107)
   t28 = (v9049 ^ v8982)
   t29 = (v9142 ^ v9135)
   t30 = concat(0x0, ((v9156 == 0) ? 0x1 : 0x0))
   t31 = (v9173 ^ v9171)
   t32 = (v9175 * v9171)
   t33 = (v9186 >> 0x3c)
   t34 = (v9195 >> 0x36)
   t35 = zext<?>(v9206)
   t36 = (v9199 >> (zext<64>(extract<7:0>(v9188)) & 0x3f))
   t37 = (v9209 ^ v9182)
   t38 = (v9216 * v9171)
   t39 = (v9223 ^ v8982)
   t40 = (v9234 ^ v9227)
   t41 = concat(0x0, ((v9248 == 0) ? 0x1 : 0x0))
   t42 = (v9243 | v9151)
   t43 = concat(0x0, ((v9275 == 1) ? 0x1 : 0x0))
   t44 = (v8868 ^ v9279)
   t45 = (v9281 * v9279)
   t46 = (v9292 >> 0x3c)
   t47 = (v9301 >> 0x36)
   t48 = zext<?>(v9312)
   t49 = (v9305 >> (zext<64>(extract<7:0>(v9294)) & 0x3f))
   t50 = (v9315 ^ v9288)
   t51 = (v9322 * v9279)
   t52 = (v9329 ^ v8982)
   t53 = concat(0x0, ((v9362 == 0) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v9362 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v9444)
   t56 = (v9127 * v9445)
   t57 = (v9572 - v9529)
   t58 = concat(extract<63:8>(v9333), 0x0)
   t59 = (v9582 + v9529)
   t60 = (v9877 - v9884)
   t61 = (v9900 + v9892)
   t62 = (v9936 ^ v9932)
   t63 = (v9938 * v9932)
   t64 = (v9949 >> 0x3c)
   t65 = (v9975 >> 0x20)
   t66 = zext<?>(v9986)
   t67 = (v9979 >> (zext<64>(extract<7:0>(v9951)) & 0x3f))
   t68 = (v9989 ^ v9945)
   t69 = (v10008 * v9932)
   t70 = (v10021 ^ v10019)
   t71 = (v10025 * v10019)
   t72 = (v10036 >> 0x3c)
   t73 = (v10045 >> 0x20)
   t74 = zext<?>(v10056)
   t75 = (v10049 >> (zext<64>(extract<7:0>(v10038)) & 0x3f))
   t76 = (v10059 ^ v10032)
   t77 = (v10066 * v10019)
   t78 = (v10088 - v10000)
   t79 = (v10073 ^ v10015)
   t80 = (v10133 ^ v10126)
   t81 = concat(0x0, ((v10147 == 1) ? 0x1 : 0x0))
   t82 = (v10179 ^ v10175)
   t83 = (v10181 * v10175)
   t84 = (v10192 >> 0x3c)
   t85 = (v10201 >> 0x20)
   t86 = zext<?>(v10212)
   t87 = (v10205 >> (zext<64>(extract<7:0>(v10194)) & 0x3f))
   t88 = (v10215 ^ v10188)
   t89 = (v10222 * v10175)
   t90 = (v10229 ^ v10015)
   t91 = (v10240 ^ v10233)
   t92 = concat(extract<63:8>(v10023), ((v10247 == 1) ? 0x1 : 0x0))
   t93 = (v10268 ^ v10266)
   t94 = (v10270 * v10266)
   t95 = (v10281 >> 0x3c)
   t96 = (v10290 >> 0x20)
   t97 = zext<?>(v10301)
   t98 = (v10294 >> (zext<64>(extract<7:0>(v10283)) & 0x3f))
   t99 = (v10304 ^ v10277)
  t100 = (v10317 * v10266)
  t101 = zext<?>(v10328)
  t102 = concat(extract<63:8>(v10329), (((v10147 == 1) ? 0x1 : 0x0) & ((v10247 == 1) ? 0x1 : 0x0)))
  t103 = concat(extract<63:8>(v10329), ((((v10147 == 1) ? 0x1 : 0x0) & ((v10247 == 1) ? 0x1 : 0x0)) & 0x1))
  t104 = (v10324 ^ v10015)
  t105 = (v10352 ^ v10345)
  t106 = concat(0x0, ((v10366 == 1) ? 0x1 : 0x0))
  t107 = (v10390 ^ v10388)
  t108 = (v10392 * v10388)
  t109 = (v10403 >> 0x3c)
  t110 = (v10412 >> 0x20)
  t111 = zext<?>(v10423)
  t112 = (v10416 >> (zext<64>(extract<7:0>(v10405)) & 0x3f))
  t113 = (v10426 ^ v10399)
  t114 = (v10433 * v10388)
  t115 = concat(extract<63:8>(v10177), 0x20)
  t116 = zext<?>(v10472)
  t117 = (v10440 ^ v10015)
  t118 = zext<?>(v10537)
  t119 = zext<?>(v10611)
  t120 = zext<?>(v10614)
  t121 = zext<?>(v10670)
  t122 = zext<?>(v10673)
  t123 = (v10692 - v10000)
  t124 = (v10694 - v10702)
  t125 = (v10704 + v10712)
  t126 = (v10714 * v10674)
  t127 = (v10702 + v10722)
  t128 = (v10739 + v10000)
  t129 = (v10749 - v10741)
  t130 = (v10957 - v10000)
  t131 = (v10959 - v10111)
  t132 = (v10967 - v10722)
  t133 = (v10975 - v10772)
  t134 = (v10991 + v10983)
  t135 = (v10741 + v2988)
  t136 = (v11001 + v10772)
  t137 = (v11017 + v11009)
  t138 = (v11070 | v11072)
  t139 = (v11074 * v11081)
  t140 = (v11089 * v11083)
  t141 = (v11083 * v11095)
  t142 = (v11101 * v11081)
  t143 = (v11095 * v11081)
  t144 = (v11111 * v11081)
  t145 = (v11081 * v11087)
  t146 = (v11097 + v11117)
  t147 = (v11133 + v11091)
  t148 = (v11091 - v11155)
  t149 = (v11139 + v11159)
  t150 = (v11107 + v11159)
  t151 = (v11113 + v11159)
  t152 = (v11155 + v11121)
  t153 = (v11167 * v11199)
  t154 = (v11175 - v11201)
  t155 = (v11183 - v11201)
  t156 = (v11191 + v11201)
  t157 = (v11213 - v11229)
  t158 = (v11221 + v11229)
  t159 = (v11276 * v11272)
  t160 = (v11282 * v11274)
  t161 = (v11290 * v11286)
  t162 = (v11292 + v11278)
  t163 = (v11304 * v11286)
  t164 = (v11312 * v11274)
  t165 = (v11274 * v11310)
  t166 = (v11322 & v11324)
  t167 = (v11326 + v11326)
  t168 = (v11341 + v11324)
  t169 = (v11343 - v11333)
  t170 = (v11314 + v11306)
  t171 = (v11375 & v11373)
  t172 = (v11351 & v11373)
  t173 = (v11391 >> 0x25)
  t174 = (v11324 >> 0x24)
  t175 = zext<?>(v11407)
  t176 = zext<?>(v11423)
  t177 = (v11353 & v11373)
  t178 = zext<?>(v11447)
  t179 = zext<?>(v11456)
  t180 = (v11457 << 0x25)
  t181 = (v11465 | v11432)
  t182 = (v11318 + v11306)
  t183 = (v11479 + v11472)
  t184 = (v11472 * v11491)
  t185 = (v11493 + v11489)
  t186 = (v11487 - v11369)
  t187 = (v11497 - v11369)
  t188 = (v11369 + v11515)
  t189 = (v11519 - v11515)
  t190 = (v11296 + v11527)
  t191 = (v11361 - v11527)
  t192 = (v11529 * v11199)
  t193 = (v11537 + v11555)
  t194 = (v11545 - v11555)
  t195 = (v11599 + v11559)
  t196 = (v11622 * v11626)
  t197 = (v11632 * v11628)
  t198 = (v11638 * v11628)
  t199 = (v11634 + v11626)
  t200 = -(v11626)
  t201 = (v11654 + v11640)
  t202 = (v11644 + v11672)
  t203 = (v11640 - v11672)
  t204 = (v11692 * v11626)
  t205 = (v11698 * v11626)
  t206 = (v11704 | v11513)
  t207 = (v11717 * v11684)
  t208 = (v11694 + v11684)
  t209 = (v11700 + v11684)
  t210 = (v11676 + v11724)
  t211 = (v11728 - v11724)
  t212 = (v11736 - v11724)
  t213 = (v11744 + v11768)
  t214 = (v11760 - v11768)
  t215 = (v11813 | v9158)
  t216 = (v11822 | v9364)
  t217 = (v11829 | v9250)
  t218 = (v11836 | v11706)
  t219 = (v11879 * v11872)
  t220 = (v11885 + v11881)
  t221 = (v11887 * v2792)
  t222 = (v11910 | v10242)
  t223 = (v11912 | v10142)
  t224 = concat(extract<63:8>(v11980), ((v11985 == 0) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v11980), (((v11985 == 0) ? 0x1 : 0x0) & 0xac))
  t226 = zext<?>(v12004)
  t227 = (v12005 | v11579)
  t228 = (v11930 + v12025)
  t229 = (v12018 * v12027)
  t230 = (v12033 * v12025)
  t231 = (v12035 + v11930)
  t232 = (v12039 - v12029)
  t233 = (v12029 + v11921)
  t234 = (v12063 + v12055)
  t235 = zext<?>(v12675)
  t236 = zext<?>(v12680)
  t237 = zext<?>(v12697)
  t238 = (v17154 * v17130)
  t239 = (v17162 * v17130)
  t240 = (v17168 + v17211)
  t241 = (v17226 * v17213)
  t242 = (v17160 + v17228)
  t243 = (v17168 - v17228)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v3028)
  t329 = extract<55:48>(v3028)
  t330 = extract<47:40>(v3028)
  t331 = extract<39:32>(v3028)
  t332 = extract<31:24>(v3028)
  t333 = extract<23:16>(v3028)
  t334 = extract<15:8>(v3028)
  t335 = extract<63:56>(v3066)
  t336 = extract<55:48>(v3066)
  t337 = extract<47:40>(v3066)
  t338 = extract<39:32>(v3066)
  t339 = extract<31:24>(v3066)
  t340 = extract<23:16>(v3066)
  t341 = extract<15:8>(v3066)
  t342 = extract<63:56>(v3105)
  t343 = extract<55:48>(v3105)
  t344 = extract<47:40>(v3105)
  t345 = extract<39:32>(v3105)
  t346 = extract<31:24>(v3105)
  t347 = extract<23:16>(v3105)
  t348 = extract<15:8>(v3105)
  t349 = extract<63:56>(v3133)
  t350 = extract<55:48>(v3133)
  t351 = extract<47:40>(v3133)
  t352 = extract<39:32>(v3133)
  t353 = extract<31:24>(v3133)
  t354 = extract<23:16>(v3133)
  t355 = extract<15:8>(v3133)
  t356 = extract<63:56>(v3172)
  t357 = extract<55:48>(v3172)
  t358 = extract<47:40>(v3172)
  t359 = extract<39:32>(v3172)
  t360 = extract<31:24>(v3172)
  t361 = extract<23:16>(v3172)
  t362 = extract<15:8>(v3172)
  t363 = extract<63:56>(v3198)
  t364 = extract<55:48>(v3198)
  t365 = extract<47:40>(v3198)
  t366 = extract<39:32>(v3198)
  t367 = extract<31:24>(v3198)
  t368 = extract<23:16>(v3198)
  t369 = extract<15:8>(v3198)
  t370 = extract<63:56>(v3237)
  t371 = extract<55:48>(v3237)
  t372 = extract<47:40>(v3237)
  t373 = extract<39:32>(v3237)
  t374 = extract<31:24>(v3237)
  t375 = extract<23:16>(v3237)
  t376 = extract<15:8>(v3237)
  t377 = extract<63:56>(v3276)
  t378 = extract<55:48>(v3276)
  t379 = extract<47:40>(v3276)
  t380 = extract<39:32>(v3276)
  t381 = extract<31:24>(v3276)
  t382 = extract<23:16>(v3276)
  t383 = extract<15:8>(v3276)
  t384 = extract<31:0>(v8885)
  t385 = extract<31:0>(v8954)
  t386 = extract<31:0>(v9003)
  t387 = extract<63:56>(v9092)
  t388 = extract<55:48>(v9092)
  t389 = extract<47:40>(v9092)
  t390 = extract<39:32>(v9092)
  t391 = extract<31:24>(v9092)
  t392 = extract<23:16>(v9092)
  t393 = extract<15:8>(v9092)
  t394 = extract<63:56>(v9107)
  t395 = extract<55:48>(v9107)
  t396 = extract<47:40>(v9107)
  t397 = extract<39:32>(v9107)
  t398 = extract<31:24>(v9107)
  t399 = extract<23:16>(v9107)
  t400 = extract<15:8>(v9107)
  t401 = extract<31:0>(v9188)
  t402 = extract<31:0>(v9294)
  t403 = (v9333 - v9340)
  t404 = (extract<31:0>(v9379) & extract<31:0>(v9277))
  t405 = extract<63:56>(v9445)
  t406 = extract<55:48>(v9445)
  t407 = extract<47:40>(v9445)
  t408 = extract<39:32>(v9445)
  t409 = extract<31:24>(v9444)
  t410 = extract<23:16>(v9444)
  t411 = extract<15:8>(v9444)
  t412 = extract<31:0>(v9951)
  t413 = extract<31:0>(v10038)
  t414 = extract<63:56>(v10111)
  t415 = extract<55:48>(v10111)
  t416 = extract<47:40>(v10111)
  t417 = extract<39:32>(v10111)
  t418 = extract<31:24>(v10111)
  t419 = extract<23:16>(v10111)
  t420 = extract<15:8>(v10111)
  t421 = extract<63:56>(v10142)
  t422 = extract<55:48>(v10142)
  t423 = extract<47:40>(v10142)
  t424 = extract<39:32>(v10142)
  t425 = extract<31:24>(v10142)
  t426 = extract<23:16>(v10142)
  t427 = extract<15:8>(v10142)
  t428 = extract<31:0>(v10194)
  t429 = extract<63:56>(v10242)
  t430 = extract<55:48>(v10242)
  t431 = extract<47:40>(v10242)
  t432 = extract<39:32>(v10242)
  t433 = extract<31:24>(v10242)
  t434 = extract<23:16>(v10242)
  t435 = extract<15:8>(v10242)
  t436 = ((v10247 == 1) ? 0x1 : 0x0)
  t437 = extract<31:0>(v10283)
  t438 = extract<31:0>(v10162)
  t439 = extract<63:56>(v10361)
  t440 = extract<55:48>(v10361)
  t441 = extract<47:40>(v10361)
  t442 = extract<39:32>(v10361)
  t443 = extract<31:24>(v10361)
  t444 = extract<23:16>(v10361)
  t445 = extract<15:8>(v10361)
  t446 = extract<31:0>(v10379)
  t447 = extract<31:0>(v10405)
  t448 = extract<31:0>(v10470)
  t449 = extract<63:56>(v10491)
  t450 = extract<55:48>(v10491)
  t451 = extract<47:40>(v10491)
  t452 = extract<39:32>(v10491)
  t453 = extract<31:24>(v10491)
  t454 = extract<23:16>(v10491)
  t455 = extract<15:8>(v10491)
  t456 = ((((v10147 == 1) ? 0x1 : 0x0) & ((v10247 == 1) ? 0x1 : 0x0)) & 0x1)
  t457 = zext<?>(v10669)
  t458 = (v10670 & extract<31:0>(v10379))
  t459 = extract<63:56>(v10674)
  t460 = extract<55:48>(v10674)
  t461 = extract<47:40>(v10674)
  t462 = extract<39:32>(v10674)
  t463 = extract<31:24>(v10673)
  t464 = extract<23:16>(v10673)
  t465 = extract<15:8>(v10673)
  t466 = extract<63:56>(v11042)
  t467 = extract<55:48>(v11042)
  t468 = extract<47:40>(v11042)
  t469 = extract<39:32>(v11042)
  t470 = extract<31:24>(v11042)
  t471 = extract<23:16>(v11042)
  t472 = extract<15:8>(v11042)
  t473 = extract<63:56>(v11253)
  t474 = extract<55:48>(v11253)
  t475 = extract<47:40>(v11253)
  t476 = extract<39:32>(v11253)
  t477 = extract<31:24>(v11253)
  t478 = extract<23:16>(v11253)
  t479 = extract<15:8>(v11253)
  t480 = (extract<31:0>(v11400) & 0x519f303)
  t481 = (v11384 - v11377)
  t482 = (extract<31:0>(v11393) + zext<?>(v11417))
  t483 = (v11384 - v11432)
  t484 = (v11423 - (v11407 + zext<?>(v11441)))
  t485 = (v11447 + 0x28cf981)
  t486 = extract<63:56>(v11603)
  t487 = extract<55:48>(v11603)
  t488 = extract<47:40>(v11603)
  t489 = extract<39:32>(v11603)
  t490 = extract<31:24>(v11603)
  t491 = extract<23:16>(v11603)
  t492 = extract<15:8>(v11603)
  t493 = extract<63:56>(v11792)
  t494 = extract<55:48>(v11792)
  t495 = extract<47:40>(v11792)
  t496 = extract<39:32>(v11792)
  t497 = extract<31:24>(v11792)
  t498 = extract<23:16>(v11792)
  t499 = extract<15:8>(v11792)
  t500 = extract<63:56>(v11706)
  t501 = extract<55:48>(v11706)
  t502 = extract<47:40>(v11706)
  t503 = extract<39:32>(v11706)
  t504 = extract<31:24>(v11706)
  t505 = extract<23:16>(v11706)
  t506 = extract<15:8>(v11706)
  t507 = extract<63:56>(v11895)
  t508 = extract<55:48>(v11895)
  t509 = extract<47:40>(v11895)
  t510 = extract<39:32>(v11895)
  t511 = extract<31:24>(v11895)
  t512 = extract<23:16>(v11895)
  t513 = extract<15:8>(v11895)
  t514 = (((v11985 == 0) ? 0x1 : 0x0) & 0xac)
  t515 = zext<?>(v12003)
  t516 = extract<63:56>(v12005)
  t517 = extract<55:48>(v12005)
  t518 = extract<47:40>(v12005)
  t519 = extract<39:32>(v12005)
  t520 = extract<31:24>(v12004)
  t521 = extract<23:16>(v12004)
  t522 = extract<15:8>(v12004)
  t523 = extract<63:56>(v12077)
  t524 = extract<55:48>(v12077)
  t525 = extract<47:40>(v12077)
  t526 = extract<39:32>(v12077)
  t527 = extract<31:24>(v12077)
  t528 = extract<23:16>(v12077)
  t529 = extract<15:8>(v12077)
  t530 = extract<31:0>(v12673)
  t531 = (v12675 & 0xff)
  t532 = extract<31:24>(v12680)
  t533 = extract<23:16>(v12680)
  t534 = extract<15:8>(v12680)
  t535 = (extract<31:0>(v12695) - v12680)
  t536 = extract<63:56>(v12698)
  t537 = extract<55:48>(v12698)
  t538 = extract<47:40>(v12698)
  t539 = extract<39:32>(v12698)
  t540 = extract<31:24>(v12697)
  t541 = extract<23:16>(v12697)
  t542 = extract<15:8>(v12697)
  t543 = extract<63:56>(v17213)
  t544 = extract<55:48>(v17213)
  t545 = extract<47:40>(v17213)
  t546 = extract<39:32>(v17213)
  t547 = extract<31:24>(v17213)
  t548 = extract<23:16>(v17213)
  t549 = extract<15:8>(v17213)
  t550 = extract<63:56>(v17228)
  t551 = extract<55:48>(v17228)
  t552 = extract<47:40>(v17228)
  t553 = extract<39:32>(v17228)
  t554 = extract<31:24>(v17228)
  t555 = extract<23:16>(v17228)
  t556 = extract<15:8>(v17228)
  t557 = extract<63:56>(v17243)
  t558 = extract<55:48>(v17243)
  t559 = extract<47:40>(v17243)
  t560 = extract<39:32>(v17243)
  t561 = extract<31:24>(v17243)
  t562 = extract<23:16>(v17243)
  t563 = extract<15:8>(v17243)
  t564 = extract<63:56>(v17262)
  t565 = extract<55:48>(v17262)
  t566 = extract<47:40>(v17262)
  t567 = extract<39:32>(v17262)
  t568 = extract<31:24>(v17262)
  t569 = extract<23:16>(v17262)
  t570 = extract<15:8>(v17262)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141479362: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411edf07: mov rbp, rsp
    rbp = v2770;

    // 0x1411edf0a: sub rsp, 0x670
    rsp = 0x7fff001fe7c0;

    // 0x1411edf11: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1411edf19: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1411edf72: mov rcx, rdx
    rcx = v2874;

    // 0x1411edf75: mov r9, rdx
    r9 = v2874;

    // 0x1411edf8f: imul rdx, rsi
    rdx = v2907;

    // 0x1411edf93: mov r10, rsi
    r10 = v2870;

    // 0x1411edfb0: mov rdi, rsi
    rdi = v2949;

    // 0x1411edfd3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1411edfeb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1411edff7: imul rsi, rdi
    rsi = v2980;

    // 0x1411edffb: mov r8, rdi
    r8 = v2951;

    // 0x1411ee008: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1411ee029: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1411ee043: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1411ee05e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1411ee06d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1411ee07c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1411ee08b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1411ee0b8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1411ee0e2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1411ee138: mov rcx, r9
    rcx = v2884;

    // 0x1411ee14b: imul rdx, r10
    rdx = v3360;

    // 0x1411ee17c: imul rsi, r8
    rsi = v3410;

    // 0x1411ee18d: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1411ee192: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1411ee1b2: mov rcx, rax
    rcx = v3469;

    // 0x1411ee1b9: mov rdx, rcx
    rdx = v3489;

    // 0x1411ee1c0: mov rcx, rax
    rcx = v3469;

    // 0x1411ee1c3: mov r8, rax
    r8 = v3469;

    // 0x1411ee1f6: mov rcx, r8
    rcx = v3511;

    // 0x1411ee204: mov r15, rax
    r15 = v3531;

    // 0x1411ee20b: mov rcx, r8
    rcx = v3511;

    // 0x1411ee219: mov rcx, rax
    rcx = v3531;

    // 0x1411ee229: mov r9, rax
    r9 = v3531;

    // 0x1411ee24e: mov rax, r8
    rax = v3511;

    // 0x1411ee25e: mov rcx, rax
    rcx = v3736;

    // 0x1411ee27d: mov r8, rcx
    r8 = v3795;

    // 0x1411ee291: mov rax, r9
    rax = v3651;

    // 0x1411ee298: mov rsi, r9
    rsi = v3651;

    // 0x1411ee2a3: mov r14, rax
    r14 = v3851;

    // 0x1411ee2de: mov r9, rdx
    r9 = v3962;

    // 0x1411ee2e1: xor r9, r8
    r9 = v3964;

    // 0x1411ee2e8: mov rax, r9
    rax = v3975;

    // 0x1411ee2ef: mov rdi, r9
    rdi = v3975;

    // 0x1411ee30e: mov r9, rdx
    r9 = v3962;

    // 0x1411ee311: xor r9, r8
    r9 = v4019;

    // 0x1411ee318: mov rax, r9
    rax = v4030;

    // 0x1411ee31f: mov r11, r9
    r11 = v4030;

    // 0x1411ee34e: mov r11, rdx
    r11 = v3962;

    // 0x1411ee351: xor r11, r9
    r11 = v4090;

    // 0x1411ee358: mov rax, r11
    rax = v4101;

    // 0x1411ee35f: mov rbx, r11
    rbx = v4101;

    // 0x1411ee384: or rax, r8
    rax = v4083;

    // 0x1411ee398: xor rdx, r8
    rdx = v4179;

    // 0x1411ee39f: mov rax, rdx
    rax = v4188;

    // 0x1411ee3a6: mov r9, rdx
    r9 = v4188;

    // 0x1411ee3d2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3118;

    // 0x1411ee3d6: mov rax, rdi
    rax = v4259;

    // 0x1411ee3ee: mov rdx, rdi
    rdx = v4259;

    // 0x1411ee3f1: mov rsi, rdi
    rsi = v4259;

    // 0x1411ee41a: mov r11, rdx
    r11 = v4378;

    // 0x1411ee41d: xor r11, r9
    r11 = v4380;

    // 0x1411ee424: mov rax, r11
    rax = v4391;

    // 0x1411ee42b: mov r8, r11
    r8 = v4391;

    // 0x1411ee443: mov r14, rdx
    r14 = v4378;

    // 0x1411ee446: xor r14, rbx
    r14 = v4424;

    // 0x1411ee44d: mov rax, r14
    rax = v4435;

    // 0x1411ee454: mov rdi, r14
    rdi = v4435;

    // 0x1411ee47d: mov rbx, rdx
    rbx = v4378;

    // 0x1411ee480: xor rbx, r11
    rbx = v4497;

    // 0x1411ee487: mov rax, rbx
    rax = v4508;

    // 0x1411ee48e: mov r9, rbx
    r9 = v4508;

    // 0x1411ee4c1: xor rdx, r8
    rdx = v4579;

    // 0x1411ee4c8: mov rax, rdx
    rax = v4588;

    // 0x1411ee4cf: mov r11, rdx
    r11 = v4588;

    // 0x1411ee50f: mov rax, rsi
    rax = v4308;

    // 0x1411ee52d: mov rdi, rsi
    rdi = v4308;

    // 0x1411ee55f: mov r9, rdx
    r9 = v4803;

    // 0x1411ee562: xor r9, r8
    r9 = v4805;

    // 0x1411ee569: mov rax, r9
    rax = v4816;

    // 0x1411ee570: mov rdi, r9
    rdi = v4816;

    // 0x1411ee58f: mov r9, rdx
    r9 = v4803;

    // 0x1411ee592: xor r9, r8
    r9 = v4860;

    // 0x1411ee599: mov rax, r9
    rax = v4871;

    // 0x1411ee5a0: mov r11, r9
    r11 = v4871;

    // 0x1411ee5cf: mov r11, rdx
    r11 = v4803;

    // 0x1411ee5d2: xor r11, r9
    r11 = v4931;

    // 0x1411ee5d9: mov rax, r11
    rax = v4942;

    // 0x1411ee5e0: mov rbx, r11
    rbx = v4942;

    // 0x1411ee605: or rax, r8
    rax = v4924;

    // 0x1411ee619: xor rdx, r8
    rdx = v5020;

    // 0x1411ee620: mov rax, rdx
    rax = v5029;

    // 0x1411ee627: mov r9, rdx
    r9 = v5029;

    // 0x1411ee653: mov r15, rsi
    r15 = v4308;

    // 0x1411ee688: mov r8, rdx
    r8 = v5173;

    // 0x1411ee68b: xor r8, rsi
    r8 = v5175;

    // 0x1411ee692: mov rax, r8
    rax = v5186;

    // 0x1411ee699: mov rdi, r8
    rdi = v5186;

    // 0x1411ee6b8: mov r9, rdx
    r9 = v5173;

    // 0x1411ee6bb: xor r9, r8
    r9 = v5230;

    // 0x1411ee6c2: mov rax, r9
    rax = v5241;

    // 0x1411ee6c9: mov rsi, r9
    rsi = v5241;

    // 0x1411ee6f8: mov r9, rdx
    r9 = v5173;

    // 0x1411ee6fb: xor r9, rdi
    r9 = v5301;

    // 0x1411ee702: mov rax, r9
    rax = v5312;

    // 0x1411ee709: mov r11, r9
    r11 = v5312;

    // 0x1411ee72e: or rax, r8
    rax = v5294;

    // 0x1411ee742: xor rdx, rdi
    rdx = v5390;

    // 0x1411ee749: mov rax, rdx
    rax = v5399;

    // 0x1411ee750: mov r8, rdx
    r8 = v5399;

    // 0x1411ee75b: shr r8, cl
    r8 = v5416;

    // 0x1411ee77c: mov rax, qword ptr [rbp - 0xf0]
    rax = v2794;

    // 0x1411ee794: mov r13, r15
    r13 = v5100;

    // 0x1411ee79c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3651;

    // 0x1411ee7bf: mov r8, rdx
    r8 = v5560;

    // 0x1411ee7c2: xor r8, rdi
    r8 = v5562;

    // 0x1411ee7c9: mov rax, r8
    rax = v5573;

    // 0x1411ee7d0: mov rsi, r8
    rsi = v5573;

    // 0x1411ee7eb: mov r11, rdx
    r11 = v5560;

    // 0x1411ee7ee: xor r11, r9
    r11 = v5613;

    // 0x1411ee7f5: mov rax, r11
    rax = v5624;

    // 0x1411ee7fc: mov r8, r11
    r8 = v5624;

    // 0x1411ee822: mov r9, rdx
    r9 = v5560;

    // 0x1411ee825: xor r9, rdi
    r9 = v5679;

    // 0x1411ee82c: mov rax, r9
    rax = v5690;

    // 0x1411ee833: mov r11, r9
    r11 = v5690;

    // 0x1411ee87d: xor rdx, rdi
    rdx = v5781;

    // 0x1411ee884: mov rax, rdx
    rax = v5790;

    // 0x1411ee88b: mov r8, rdx
    r8 = v5790;

    // 0x1411ee8b4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3131;

    // 0x1411ee8b8: mov rcx, r15
    rcx = v5861;

    // 0x1411ee8c9: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3582;

    // 0x1411ee8f2: mov rsi, rdx
    rsi = v5941;

    // 0x1411ee8f5: xor rsi, rbx
    rsi = v5943;

    // 0x1411ee8fc: mov rax, rsi
    rax = v5954;

    // 0x1411ee903: mov r8, rsi
    r8 = v5954;

    // 0x1411ee91b: mov r11, rdx
    r11 = v5941;

    // 0x1411ee91e: xor r11, r9
    r11 = v5987;

    // 0x1411ee925: mov rax, r11
    rax = v5998;

    // 0x1411ee92c: mov rdi, r11
    rdi = v5998;

    // 0x1411ee955: mov rbx, rdx
    rbx = v5941;

    // 0x1411ee958: xor rbx, r11
    rbx = v6060;

    // 0x1411ee95f: mov rax, rbx
    rax = v6071;

    // 0x1411ee966: mov rsi, rbx
    rsi = v6071;

    // 0x1411ee995: xor rdx, r11
    rdx = v6131;

    // 0x1411ee99c: mov rax, rdx
    rax = v6140;

    // 0x1411ee9a3: mov rbx, rdx
    rbx = v6140;

    // 0x1411ee9c5: or rax, r9
    rax = v6106;

    // 0x1411ee9fb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3511;

    // 0x1411eea21: mov r14, rdx
    r14 = v6320;

    // 0x1411eea24: xor r14, rbx
    r14 = v6322;

    // 0x1411eea2b: mov rax, r14
    rax = v6333;

    // 0x1411eea32: mov r11, r14
    r11 = v6333;

    // 0x1411eea4a: mov r15, rdx
    r15 = v6320;

    // 0x1411eea4d: xor r15, r9
    r15 = v6366;

    // 0x1411eea54: mov rax, r15
    rax = v6377;

    // 0x1411eea5b: mov rsi, r15
    rsi = v6377;

    // 0x1411eea84: mov r15, rdx
    r15 = v6320;

    // 0x1411eea87: xor r15, r14
    r15 = v6439;

    // 0x1411eea8e: mov rax, r15
    rax = v6450;

    // 0x1411eea95: mov rbx, r15
    rbx = v6450;

    // 0x1411eeac4: xor rdx, r14
    rdx = v6510;

    // 0x1411eeacb: mov rax, rdx
    rax = v6519;

    // 0x1411eead2: mov r15, rdx
    r15 = v6519;

    // 0x1411eeaed: or r11, r9
    r11 = v6485;

    // 0x1411eeb18: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3535;

    // 0x1411eeb46: mov r9, r14
    r9 = v6668;

    // 0x1411eeb49: xor r9, rsi
    r9 = v6670;

    // 0x1411eeb50: mov rax, r9
    rax = v6681;

    // 0x1411eeb57: mov rdx, r9
    rdx = v6681;

    // 0x1411eeb76: mov r15, r14
    r15 = v6668;

    // 0x1411eeb79: xor r15, r9
    r15 = v6725;

    // 0x1411eeb80: mov rax, r15
    rax = v6736;

    // 0x1411eeb87: mov rsi, r15
    rsi = v6736;

    // 0x1411eebbd: mov r9, r14
    r9 = v6668;

    // 0x1411eebc0: xor r9, rdx
    r9 = v6807;

    // 0x1411eebc7: mov rax, r9
    rax = v6818;

    // 0x1411eebce: mov r15, r9
    r15 = v6818;

    // 0x1411eebf0: xor r14, r9
    r14 = v6869;

    // 0x1411eebf7: mov rax, r14
    rax = v6878;

    // 0x1411eebfe: mov r13, r14
    r13 = v6878;

    // 0x1411eec30: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3131;

    // 0x1411eec3c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3489;

    // 0x1411eec66: mov r13, rsi
    r13 = v7016;

    // 0x1411eec69: xor r13, r9
    r13 = v7018;

    // 0x1411eec70: mov rax, r13
    rax = v7029;

    // 0x1411eec77: mov r15, r13
    r15 = v7029;

    // 0x1411eec96: mov rax, rsi
    rax = v7016;

    // 0x1411eec99: xor rax, r9
    rax = v7073;

    // 0x1411eeca0: mov rdx, rax
    rdx = v7084;

    // 0x1411eeca7: mov r13, rax
    r13 = v7084;

    // 0x1411eecd6: mov rax, rsi
    rax = v7016;

    // 0x1411eecd9: xor rax, rdi
    rax = v7144;

    // 0x1411eece0: mov r13, rax
    r13 = v7155;

    // 0x1411eece7: mov r9, rax
    r9 = v7155;

    // 0x1411eed0a: xor rsi, rdi
    rsi = v7206;

    // 0x1411eed11: mov rax, rsi
    rax = v7215;

    // 0x1411eed18: mov r13, rsi
    r13 = v7215;

    // 0x1411eed4a: or rcx, rdx
    rcx = v7137;

    // 0x1411eed4d: or r14, r8
    r14 = v6913;

    // 0x1411eed52: or rcx, rax
    rcx = v7250;

    // 0x1411eed69: or r12, r14
    r12 = v7291;

    // 0x1411eed76: mov rax, r11
    rax = v6561;

    // 0x1411eed79: or rax, rbx
    rax = v6588;

    // 0x1411eed86: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5843;

    // 0x1411eed8a: or rcx, qword ptr [rbp - 0xe0]
    rcx = v5725;

    // 0x1411eed97: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6231;

    // 0x1411eed9e: or rdx, qword ptr [rbp - 0xd8]
    rdx = v6193;

    // 0x1411eedb8: mov rax, qword ptr [rbp - 0x1e8]
    rax = v5763;

    // 0x1411eedbf: or rax, rcx
    rax = v7382;

    // 0x1411eedcc: mov rax, qword ptr [rbp - 0x190]
    rax = v5372;

    // 0x1411eedd3: or rax, qword ptr [rbp - 0x120]
    rax = v5452;

    // 0x1411eede4: mov rax, qword ptr [rbp - 0x118]
    rax = v5002;

    // 0x1411eedeb: or rax, qword ptr [rbp - 0x110]
    rax = v5082;

    // 0x1411eedfc: mov r13, qword ptr [rbp - 0x258]
    r13 = v4661;

    // 0x1411eee03: or r13, qword ptr [rbp - 0x260]
    r13 = v4623;

    // 0x1411eee0a: mov r12, qword ptr [rbp - 0x70]
    r12 = v4543;

    // 0x1411eee0e: mov rax, r12
    rax = v7513;

    // 0x1411eee11: or rax, r13
    rax = v7506;

    // 0x1411eee20: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4241;

    // 0x1411eee27: or rcx, qword ptr [rbp - 0xe8]
    rcx = v4161;

    // 0x1411eee43: or rbx, r11
    rbx = v6561;

    // 0x1411eee4f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3651;

    // 0x1411eee53: mov rsi, r15
    rsi = v7598;

    // 0x1411eee61: mov rax, r15
    rax = v7598;

    // 0x1411eee68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3118;

    // 0x1411eee6c: mov rcx, rdi
    rcx = v7629;

    // 0x1411eee7d: mov rsi, rdi
    rsi = v7629;

    // 0x1411eee80: mov rbx, rdi
    rbx = v7629;

    // 0x1411eee97: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3511;

    // 0x1411eeebc: mov r8, rdx
    r8 = v7748;

    // 0x1411eeebf: xor r8, rsi
    r8 = v7750;

    // 0x1411eeec6: mov rax, r8
    rax = v7761;

    // 0x1411eeecd: mov rdi, r8
    rdi = v7761;

    // 0x1411eeeec: mov r9, rdx
    r9 = v7748;

    // 0x1411eeeef: xor r9, r8
    r9 = v7805;

    // 0x1411eeef6: mov rax, r9
    rax = v7816;

    // 0x1411eeefd: mov rsi, r9
    rsi = v7816;

    // 0x1411eef2c: mov r9, rdx
    r9 = v7748;

    // 0x1411eef2f: xor r9, rdi
    r9 = v7876;

    // 0x1411eef36: mov rax, r9
    rax = v7887;

    // 0x1411eef3d: mov r11, r9
    r11 = v7887;

    // 0x1411eef62: or rdi, r8
    rdi = v7869;

    // 0x1411eef6f: xor rdx, r8
    rdx = v7954;

    // 0x1411eef76: mov rax, rdx
    rax = v7963;

    // 0x1411eef7d: mov r9, rdx
    r9 = v7963;

    // 0x1411eefa4: or rax, rdi
    rax = v7947;

    // 0x1411eefbc: or r13, r12
    r13 = v7513;

    // 0x1411eefca: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5082;

    // 0x1411eefd1: or rcx, qword ptr [rbp - 0x118]
    rcx = v5002;

    // 0x1411eefe1: mov rax, r15
    rax = v7598;

    // 0x1411eefef: mov rcx, r15
    rcx = v7598;

    // 0x1411eeff6: mov rdi, rcx
    rdi = v8127;

    // 0x1411ef040: mov rdi, rdx
    rdi = v8260;

    // 0x1411ef043: xor rdi, rsi
    rdi = v8262;

    // 0x1411ef04a: mov rax, rdi
    rax = v8273;

    // 0x1411ef051: mov r8, rdi
    r8 = v8273;

    // 0x1411ef070: mov r9, rdx
    r9 = v8260;

    // 0x1411ef073: xor r9, rdi
    r9 = v8317;

    // 0x1411ef07a: mov rax, r9
    rax = v8328;

    // 0x1411ef081: mov rsi, r9
    rsi = v8328;

    // 0x1411ef08c: shr rsi, cl
    rsi = v8345;

    // 0x1411ef0b0: mov r11, rdx
    r11 = v8260;

    // 0x1411ef0b3: xor r11, r9
    r11 = v8388;

    // 0x1411ef0ba: mov rax, r11
    rax = v8399;

    // 0x1411ef0c1: mov r8, r11
    r8 = v8399;

    // 0x1411ef0e7: xor rdx, r9
    rdx = v8454;

    // 0x1411ef0ee: mov rax, rdx
    rax = v8463;

    // 0x1411ef0f5: mov r11, rdx
    r11 = v8463;

    // 0x1411ef127: or rcx, rax
    rcx = v8498;

    // 0x1411ef12c: or rcx, rdi
    rcx = v8381;

    // 0x1411ef141: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5452;

    // 0x1411ef148: or rcx, qword ptr [rbp - 0x190]
    rcx = v5372;

    // 0x1411ef15a: or r14, qword ptr [rbp - 0x130]
    r14 = v6789;

    // 0x1411ef16a: mov rax, qword ptr [rbp - 0x18]
    rax = v7382;

    // 0x1411ef16e: or rax, qword ptr [rbp - 0x1e8]
    rax = v5763;

    // 0x1411ef186: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2794;

    // 0x1411ef1be: mov rdi, qword ptr [rbp - 0x270]
    rdi = v2874;

    // 0x1411ef1c5: mov rcx, rdi
    rcx = v8689;

    // 0x1411ef1d8: mov r8, qword ptr [rbp - 0x268]
    r8 = v2870;

    // 0x1411ef1df: imul rdx, r8
    rdx = v8703;

    // 0x1411ef1e3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2792;

    // 0x1411ef205: sub r13, r12
    r13 = v8739;

    // 0x1411ef208: imul r13, r8
    r13 = v8741;

    // 0x1411ef219: mov rcx, rdi
    rcx = v8689;

    // 0x1411ef22e: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v2951;

    // 0x1411ef23b: imul rax, rcx
    rax = v8774;

    // 0x1411ef256: mov rdx, r9
    rdx = v8638;

    // 0x1411ef281: mov r15, qword ptr [rbp - 0x208]
    r15 = v3105;

    // 0x1411ef288: mov rsi, r15
    rsi = v8868;

    // 0x1411ef28b: xor rsi, r8
    rsi = t1;

    // 0x1411ef28e: imul rsi, r8
    rsi = t2;

    // 0x1411ef292: mov r9, rsi
    r9 = v8879;

    // 0x1411ef295: shr r9, 0x3c
    r9 = t3;

    // 0x1411ef29f: mov rdx, rsi
    rdx = v8879;

    // 0x1411ef2a4: shr rdx, cl
    rdx = t4;

    // 0x1411ef2a7: mov ecx, r9d
    rcx = t5;

    // 0x1411ef2aa: shr rdx, cl
    rdx = t6;

    // 0x1411ef2ad: xor rdx, rsi
    rdx = t7;

    // 0x1411ef2ba: mov rdi, r15
    rdi = v8868;

    // 0x1411ef2bd: xor rdi, rsi
    rdi = t8;

    // 0x1411ef2c0: imul rdi, rsi
    rdi = t9;

    // 0x1411ef2c4: mov r9, rdi
    r9 = v8948;

    // 0x1411ef2c7: shr r9, 0x3c
    r9 = t10;

    // 0x1411ef2cb: mov r10, rdi
    r10 = v8948;

    // 0x1411ef2d0: shr r10, cl
    r10 = t11;

    // 0x1411ef2d3: mov ecx, r9d
    rcx = t12;

    // 0x1411ef2d6: shr r10, cl
    r10 = t13;

    // 0x1411ef2d9: imul rdx, r8
    rdx = t14;

    // 0x1411ef2e7: mov r11, r15
    r11 = v8868;

    // 0x1411ef2ea: xor r11, r8
    r11 = t15;

    // 0x1411ef2ed: imul r11, r8
    r11 = t16;

    // 0x1411ef2f1: mov r9, r11
    r9 = v8997;

    // 0x1411ef2f4: shr r9, 0x3c
    r9 = t17;

    // 0x1411ef2f8: mov rbx, r11
    rbx = v8997;

    // 0x1411ef2fd: shr rbx, cl
    rbx = t18;

    // 0x1411ef300: mov ecx, r9d
    rcx = t19;

    // 0x1411ef303: shr rbx, cl
    rbx = t20;

    // 0x1411ef306: xor r10, rdi
    r10 = t21;

    // 0x1411ef309: imul r10, rsi
    r10 = t22;

    // 0x1411ef30d: xor rbx, r11
    rbx = t23;

    // 0x1411ef310: imul rbx, r8
    rbx = t24;

    // 0x1411ef314: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3133;

    // 0x1411ef31b: sub rcx, r12
    rcx = v9053;

    // 0x1411ef31e: mov rsi, r13
    rsi = v8749;

    // 0x1411ef321: sub rcx, r13
    rcx = t25;

    // 0x1411ef324: add rsi, r12
    rsi = v9063;

    // 0x1411ef32e: imul rcx, r14
    rcx = v9065;

    // 0x1411ef339: xor r10, rdx
    r10 = t26;

    // 0x1411ef34d: add r13, r10
    r13 = t27;

    // 0x1411ef350: xor rbx, rdx
    rbx = t28;

    // 0x1411ef35f: xor r11, rbx
    r11 = t29;

    // 0x1411ef362: setne cl
    rcx = t30;

    // 0x1411ef376: mov rbx, r15
    rbx = v8868;

    // 0x1411ef379: xor rbx, rsi
    rbx = t31;

    // 0x1411ef37c: imul rbx, rsi
    rbx = t32;

    // 0x1411ef380: mov r9, rbx
    r9 = v9182;

    // 0x1411ef383: shr r9, 0x3c
    r9 = t33;

    // 0x1411ef387: mov r14, rbx
    r14 = v9182;

    // 0x1411ef38c: shr r14, cl
    r14 = t34;

    // 0x1411ef38f: mov ecx, r9d
    rcx = t35;

    // 0x1411ef392: shr r14, cl
    r14 = t36;

    // 0x1411ef395: xor r14, rbx
    r14 = t37;

    // 0x1411ef398: imul r14, rsi
    r14 = t38;

    // 0x1411ef39c: xor r14, rdx
    r14 = t39;

    // 0x1411ef3ab: xor rcx, r14
    rcx = t40;

    // 0x1411ef3ae: setne sil
    rsi = t41;

    // 0x1411ef3bb: or rcx, r11
    rcx = t42;

    // 0x1411ef3be: sete sil
    rsi = t43;

    // 0x1411ef3cc: xor r15, r11
    r15 = t44;

    // 0x1411ef3cf: imul r15, r11
    r15 = t45;

    // 0x1411ef3d3: mov r9, r15
    r9 = v9288;

    // 0x1411ef3d6: shr r9, 0x3c
    r9 = t46;

    // 0x1411ef3da: mov rbx, r15
    rbx = v9288;

    // 0x1411ef3df: shr rbx, cl
    rbx = t47;

    // 0x1411ef3e2: mov ecx, r9d
    rcx = t48;

    // 0x1411ef3e5: shr rbx, cl
    rbx = t49;

    // 0x1411ef3e8: xor rbx, r15
    rbx = t50;

    // 0x1411ef3eb: imul rbx, r11
    rbx = t51;

    // 0x1411ef3ef: xor rbx, rdx
    rbx = t52;

    // 0x1411ef403: setne dl
    rdx = t53;

    // 0x1411ef40d: sete cl
    rcx = t54;

    // 0x1411ef410: mov rdi, rcx
    rdi = v9377;

    // 0x1411ef41d: mov r11, r12
    r11 = v8737;

    // 0x1411ef420: xor r11, r9
    r11 = v9381;

    // 0x1411ef427: mov rax, r11
    rax = v9392;

    // 0x1411ef42e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2794;

    // 0x1411ef440: mov rdx, r11
    rdx = v9392;

    // 0x1411ef44e: and edi, esi
    rdi = t55;

    // 0x1411ef457: xor rdx, r11
    rdx = v9392;

    // 0x1411ef468: mov r9, r12
    r9 = v8737;

    // 0x1411ef46b: xor r9, rsi
    r9 = v9474;

    // 0x1411ef472: mov rax, r9
    rax = v9485;

    // 0x1411ef479: mov r11, r9
    r11 = v9485;

    // 0x1411ef487: xor r11, r9
    r11 = v9485;

    // 0x1411ef48e: imul r13, rdi
    r13 = t56;

    // 0x1411ef492: mov rcx, r8
    rcx = v9405;

    // 0x1411ef49e: mov r14, r8
    r14 = v9405;

    // 0x1411ef4bc: sub r15, r13
    r15 = t57;

    // 0x1411ef4bf: imul r15, rax
    r15 = v9574;

    // 0x1411ef4d3: sete bl
    rbx = t58;

    // 0x1411ef4e6: mov r9, r12
    r9 = v8737;

    // 0x1411ef4e9: mov rsi, r12
    rsi = v8737;

    // 0x1411ef4ec: xor r9, rdi
    r9 = v9609;

    // 0x1411ef4f3: mov rax, r9
    rax = v9622;

    // 0x1411ef4fa: mov r11, r9
    r11 = v9622;

    // 0x1411ef508: xor r11, r9
    r11 = v9622;

    // 0x1411ef524: mov r12, rcx
    r12 = v9690;

    // 0x1411ef538: mov r9, rsi
    r9 = v9613;

    // 0x1411ef542: xor r9, rdi
    r9 = v9705;

    // 0x1411ef549: mov rax, r9
    rax = v9727;

    // 0x1411ef550: mov r11, r9
    r11 = v9727;

    // 0x1411ef565: xor r11, r9
    r11 = v9727;

    // 0x1411ef56c: and bl, r12b
    rbx = t58;

    // 0x1411ef56f: and bl, r8b
    rbx = t58;

    // 0x1411ef59a: xor rsi, rdi
    rsi = v9824;

    // 0x1411ef5a1: mov rax, rsi
    rax = v9833;

    // 0x1411ef5a8: mov r11, rsi
    r11 = v9833;

    // 0x1411ef5b6: xor r11, rsi
    r11 = v9833;

    // 0x1411ef5c0: add r15, r13
    r15 = t59;

    // 0x1411ef5c3: sub r11, r15
    r11 = t60;

    // 0x1411ef5d0: add r12, r11
    r12 = t61;

    // 0x1411ef5d9: mov r8, rax
    r8 = v9912;

    // 0x1411ef5ed: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3028;

    // 0x1411ef5f4: mov rsi, rdi
    rsi = v9934;

    // 0x1411ef5f7: xor rsi, rdx
    rsi = t62;

    // 0x1411ef5fa: imul rsi, rdx
    rsi = t63;

    // 0x1411ef5fe: mov r9, rsi
    r9 = v9945;

    // 0x1411ef601: shr r9, 0x3c
    r9 = t64;

    // 0x1411ef60c: mov r11, rsi
    r11 = v9945;

    // 0x1411ef611: shr r11, cl
    r11 = t65;

    // 0x1411ef614: mov ecx, r9d
    rcx = t66;

    // 0x1411ef617: shr r11, cl
    r11 = t67;

    // 0x1411ef61e: add r12, r15
    r12 = v9884;

    // 0x1411ef621: xor r11, rsi
    r11 = t68;

    // 0x1411ef624: imul r11, rdx
    r11 = t69;

    // 0x1411ef632: mov rsi, rdi
    rsi = v9934;

    // 0x1411ef635: mov r10, rdi
    r10 = v9934;

    // 0x1411ef638: xor rsi, rdx
    rsi = t70;

    // 0x1411ef63b: imul rsi, rdx
    rsi = t71;

    // 0x1411ef63f: mov r9, rsi
    r9 = v10032;

    // 0x1411ef642: shr r9, 0x3c
    r9 = t72;

    // 0x1411ef646: mov rdi, rsi
    rdi = v10032;

    // 0x1411ef64b: shr rdi, cl
    rdi = t73;

    // 0x1411ef64e: mov ecx, r9d
    rcx = t74;

    // 0x1411ef651: shr rdi, cl
    rdi = t75;

    // 0x1411ef654: xor rdi, rsi
    rdi = t76;

    // 0x1411ef657: imul rdi, rdx
    rdi = t77;

    // 0x1411ef671: sub rdx, r12
    rdx = t78;

    // 0x1411ef67e: imul rdx, rcx
    rdx = v10090;

    // 0x1411ef686: xor rdi, r11
    rdi = t79;

    // 0x1411ef695: xor rdx, rdi
    rdx = t80;

    // 0x1411ef69f: sete cl
    rcx = t81;

    // 0x1411ef6a2: mov r8, rcx
    r8 = v10160;

    // 0x1411ef6b6: mov r14, r10
    r14 = v10023;

    // 0x1411ef6b9: mov rdi, r10
    rdi = v10023;

    // 0x1411ef6bc: xor rdi, rdx
    rdi = t82;

    // 0x1411ef6bf: imul rdi, rdx
    rdi = t83;

    // 0x1411ef6c3: mov r9, rdi
    r9 = v10188;

    // 0x1411ef6c6: shr r9, 0x3c
    r9 = t84;

    // 0x1411ef6ca: mov rbx, rdi
    rbx = v10188;

    // 0x1411ef6cf: shr rbx, cl
    rbx = t85;

    // 0x1411ef6d2: mov ecx, r9d
    rcx = t86;

    // 0x1411ef6d5: shr rbx, cl
    rbx = t87;

    // 0x1411ef6d8: xor rbx, rdi
    rbx = t88;

    // 0x1411ef6db: imul rbx, rdx
    rbx = t89;

    // 0x1411ef6df: xor rbx, r11
    rbx = t90;

    // 0x1411ef6ec: xor rcx, rbx
    rcx = t91;

    // 0x1411ef6f6: sete r10b
    r10 = t92;

    // 0x1411ef70b: mov rdi, r14
    rdi = v10177;

    // 0x1411ef70e: xor rdi, rdx
    rdi = t93;

    // 0x1411ef711: imul rdi, rdx
    rdi = t94;

    // 0x1411ef715: mov r9, rdi
    r9 = v10277;

    // 0x1411ef718: shr r9, 0x3c
    r9 = t95;

    // 0x1411ef71c: mov rbx, rdi
    rbx = v10277;

    // 0x1411ef721: shr rbx, cl
    rbx = t96;

    // 0x1411ef724: mov ecx, r9d
    rcx = t97;

    // 0x1411ef727: shr rbx, cl
    rbx = t98;

    // 0x1411ef72a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9073;

    // 0x1411ef731: mov r9, qword ptr [rbp - 0x118]
    r9 = v9092;

    // 0x1411ef73c: xor rbx, rdi
    rbx = t99;

    // 0x1411ef73f: imul rbx, rdx
    rbx = t100;

    // 0x1411ef743: mov edx, r8d
    rdx = t101;

    // 0x1411ef746: and dl, r10b
    rdx = t102;

    // 0x1411ef749: and dl, sil
    rdx = t103;

    // 0x1411ef74c: xor rbx, r11
    rbx = t104;

    // 0x1411ef75b: xor rsi, rbx
    rsi = t105;

    // 0x1411ef765: sete cl
    rcx = t106;

    // 0x1411ef778: mov rbx, r14
    rbx = v10177;

    // 0x1411ef77b: xor rbx, rdi
    rbx = t107;

    // 0x1411ef77e: imul rbx, rdi
    rbx = t108;

    // 0x1411ef782: mov r9, rbx
    r9 = v10399;

    // 0x1411ef785: shr r9, 0x3c
    r9 = t109;

    // 0x1411ef789: mov rsi, rbx
    rsi = v10399;

    // 0x1411ef78e: shr rsi, cl
    rsi = t110;

    // 0x1411ef791: mov ecx, r9d
    rcx = t111;

    // 0x1411ef794: shr rsi, cl
    rsi = t112;

    // 0x1411ef797: xor rsi, rbx
    rsi = t113;

    // 0x1411ef79a: imul rsi, rdi
    rsi = t114;

    // 0x1411ef7a8: mov rax, r13
    rax = v10315;

    // 0x1411ef7ab: xor rax, r15
    rax = v10444;

    // 0x1411ef7b2: mov r9, rax
    r9 = v10455;

    // 0x1411ef7b9: mov rdi, rax
    rdi = v10455;

    // 0x1411ef7bc: mov r14b, byte ptr [rbp - 1]
    r14 = t115;

    // 0x1411ef7c0: mov ecx, r14d
    rcx = t116;

    // 0x1411ef7cc: xor rsi, r11
    rsi = t117;

    // 0x1411ef7cf: mov r10, rsi
    r10 = v10491;

    // 0x1411ef7e3: mov r11, r13
    r11 = v10315;

    // 0x1411ef7e6: xor r11, rbx
    r11 = v10511;

    // 0x1411ef7ed: mov rsi, r11
    rsi = v10522;

    // 0x1411ef7f4: mov r9, r11
    r9 = v10522;

    // 0x1411ef7f7: mov ecx, r14d
    rcx = t118;

    // 0x1411ef81d: mov r8, r13
    r8 = v10315;

    // 0x1411ef820: xor r8, rsi
    r8 = v10585;

    // 0x1411ef827: mov rax, r8
    rax = v10596;

    // 0x1411ef82e: mov r11, r8
    r11 = v10596;

    // 0x1411ef831: mov ecx, r14d
    rcx = t119;

    // 0x1411ef834: mov r15d, r14d
    r15 = t120;

    // 0x1411ef863: movzx edx, dl
    rdx = t121;

    // 0x1411ef866: and edx, dword ptr [rbp - 0x258]
    rdx = t122;

    // 0x1411ef873: mov rdi, r10
    rdi = v10498;

    // 0x1411ef876: sub rdi, r12
    rdi = t123;

    // 0x1411ef879: mov r8, qword ptr [rbp - 0x18]
    r8 = v10111;

    // 0x1411ef87d: sub rdi, r8
    rdi = t124;

    // 0x1411ef88a: add rdi, rsi
    rdi = t125;

    // 0x1411ef88d: imul rdi, rdx
    rdi = t126;

    // 0x1411ef891: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2794;

    // 0x1411ef89a: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v2951;

    // 0x1411ef8a4: lea rdx, [r8 + rdi]
    rdx = t127;

    // 0x1411ef8a8: add rdx, r12
    rdx = t128;

    // 0x1411ef8b5: sub r11, rdx
    r11 = t129;

    // 0x1411ef8c2: imul r11, rsi
    r11 = v10751;

    // 0x1411ef8d6: mov rax, r13
    rax = v10315;

    // 0x1411ef8d9: xor rax, r14
    rax = v10785;

    // 0x1411ef8e0: mov rsi, rax
    rsi = v10796;

    // 0x1411ef8e7: mov r8, rax
    r8 = v10796;

    // 0x1411ef8ea: mov ecx, r15d
    rcx = t120;

    // 0x1411ef914: mov r14, rcx
    r14 = v10871;

    // 0x1411ef921: mov r8, r13
    r8 = v10315;

    // 0x1411ef924: xor r8, rsi
    r8 = v10875;

    // 0x1411ef92b: mov rax, r8
    rax = v10886;

    // 0x1411ef932: mov r10, r8
    r10 = v10886;

    // 0x1411ef935: mov ecx, r15d
    rcx = t120;

    // 0x1411ef957: mov rax, r10
    rax = v10939;

    // 0x1411ef95a: sub rax, r12
    rax = t130;

    // 0x1411ef95d: sub rax, qword ptr [rbp - 0x18]
    rax = t131;

    // 0x1411ef961: sub rax, rdi
    rax = t132;

    // 0x1411ef964: sub rax, r11
    rax = t133;

    // 0x1411ef971: add rcx, rax
    rcx = t134;

    // 0x1411ef974: add rdx, qword ptr [rbp - 0x310]
    rdx = t135;

    // 0x1411ef97b: add rdx, r11
    rdx = t136;

    // 0x1411ef988: add rax, rdx
    rax = t137;

    // 0x1411ef996: add rax, rcx
    rax = v11019;

    // 0x1411ef9a0: mov r15, qword ptr [rbp - 0x190]
    r15 = v9912;

    // 0x1411ef9a7: or r15, qword ptr [rbp - 0x208]
    r15 = v9554;

    // 0x1411ef9ae: mov rdx, r15
    rdx = v11063;

    // 0x1411ef9b1: mov r10, qword ptr [rbp - 0x268]
    r10 = v9445;

    // 0x1411ef9b8: or rdx, r10
    rdx = t138;

    // 0x1411ef9bb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3028;

    // 0x1411ef9c2: imul rdx, r8
    rdx = t139;

    // 0x1411ef9d4: imul rdi, rdx
    rdi = t140;

    // 0x1411ef9e2: imul rdx, rcx
    rdx = t141;

    // 0x1411ef9ea: imul r11, r8
    r11 = t142;

    // 0x1411ef9ee: imul rcx, r8
    rcx = t143;

    // 0x1411ef9fc: imul r9, r8
    r9 = t144;

    // 0x1411efa00: imul r8, rsi
    r8 = t145;

    // 0x1411efa04: add rdx, r8
    rdx = t146;

    // 0x1411efa12: lea rbx, [r11 + r8]
    rbx = v11103;

    // 0x1411efa1a: add r8, r11
    r8 = v11103;

    // 0x1411efa1d: add rbx, rdi
    rbx = t147;

    // 0x1411efa20: imul rbx, qword ptr [rbp - 0x1e8]
    rbx = v11147;

    // 0x1411efa28: sub rdi, rbx
    rdi = t148;

    // 0x1411efa2b: add r8, rdi
    r8 = t149;

    // 0x1411efa2e: add rcx, rdi
    rcx = t150;

    // 0x1411efa31: add r9, rdi
    r9 = t151;

    // 0x1411efa34: add rbx, rdx
    rbx = t152;

    // 0x1411efa37: mov rdx, qword ptr [rbp - 0x270]
    rdx = v10674;

    // 0x1411efa3e: imul r8, rdx
    r8 = t153;

    // 0x1411efa42: sub rcx, r8
    rcx = t154;

    // 0x1411efa45: sub r9, r8
    r9 = t155;

    // 0x1411efa48: add rbx, r8
    rbx = t156;

    // 0x1411efa4b: imul rcx, qword ptr [rbp - 0x120]
    rcx = v11205;

    // 0x1411efa53: sub r9, rcx
    r9 = t157;

    // 0x1411efa56: add rbx, rcx
    rbx = t158;

    // 0x1411efa5d: add rbx, r9
    rbx = v11241;

    // 0x1411efa71: mov rax, qword ptr [rbp - 0xf8]
    rax = v3066;

    // 0x1411efa78: mov rsi, rax
    rsi = v11274;

    // 0x1411efa7b: imul rsi, rcx
    rsi = t159;

    // 0x1411efa7f: mov rdi, r10
    rdi = v11072;

    // 0x1411efa82: mov rbx, r10
    rbx = v11072;

    // 0x1411efa85: imul rdi, rax
    rdi = t160;

    // 0x1411efa93: imul rcx, rdi
    rcx = t161;

    // 0x1411efa97: add rcx, rsi
    rcx = t162;

    // 0x1411efaa4: imul rsi, rdi
    rsi = t163;

    // 0x1411efab6: imul r14, rax
    r14 = t164;

    // 0x1411efaba: imul rax, rdi
    rax = t165;

    // 0x1411efac8: mov r11, qword ptr [rbp - 0x20]
    r11 = v3237;

    // 0x1411efacc: and rdi, r11
    rdi = t166;

    // 0x1411efacf: add rdi, rdi
    rdi = t167;

    // 0x1411efadc: add r9, r11
    r9 = t168;

    // 0x1411efadf: mov r8, r9
    r8 = v11343;

    // 0x1411efae2: sub r9, rdi
    r9 = t169;

    // 0x1411efae5: add r14, rsi
    r14 = t170;

    // 0x1411efae8: imul r15, r14
    r15 = v11361;

    // 0x1411efaf6: mov r10, r11
    r10 = v11324;

    // 0x1411efaf9: and r10, r12
    r10 = t171;

    // 0x1411efafc: and r8, r12
    r8 = t172;

    // 0x1411efaff: mov rdi, r11
    rdi = v11324;

    // 0x1411efb02: shr rdi, 0x25
    rdi = t173;

    // 0x1411efb06: shr r11, 0x24
    r11 = t174;

    // 0x1411efb0a: and r11d, 0x519f303
    r11 = t175;

    // 0x1411efb14: adc edi, 0
    rdi = t176;

    // 0x1411efb17: and r9, r12
    r9 = t177;

    // 0x1411efb1d: sbb edi, r11d
    rdi = t178;

    // 0x1411efb20: add edi, 0x28cf981
    rdi = t179;

    // 0x1411efb26: shl rdi, 0x25
    rdi = t180;

    // 0x1411efb2a: or rdi, r9
    rdi = t181;

    // 0x1411efb2d: add rax, rsi
    rax = t182;

    // 0x1411efb30: lea rsi, [rax + rdi]
    rsi = t183;

    // 0x1411efb34: mov r8, rax
    r8 = v11479;

    // 0x1411efb41: imul rdi, rax
    rdi = t184;

    // 0x1411efb45: add rdi, r8
    rdi = t185;

    // 0x1411efb48: sub rsi, r15
    rsi = t186;

    // 0x1411efb4b: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v10098;

    // 0x1411efb52: imul rsi, r8
    rsi = v11505;

    // 0x1411efb56: sub rdi, r15
    rdi = t187;

    // 0x1411efb59: lea rax, [r15 + rsi]
    rax = t188;

    // 0x1411efb5d: sub rdi, rsi
    rdi = t189;

    // 0x1411efb60: add rcx, rax
    rcx = t190;

    // 0x1411efb63: sub r14, rax
    r14 = t191;

    // 0x1411efb66: mov rsi, rdx
    rsi = v11199;

    // 0x1411efb69: imul rdi, rdx
    rdi = t192;

    // 0x1411efb6d: add rcx, rdi
    rcx = t193;

    // 0x1411efb70: sub r14, rdi
    r14 = t194;

    // 0x1411efb73: mov r12, qword ptr [rbp - 0x118]
    r12 = v10921;

    // 0x1411efb7a: mov rax, r12
    rax = v11575;

    // 0x1411efb7d: mov r15, qword ptr [rbp - 0x120]
    r15 = v10759;

    // 0x1411efb84: or rax, r15
    rax = v11579;

    // 0x1411efb8e: imul r14, rax
    r14 = v11567;

    // 0x1411efb92: add r14, rcx
    r14 = t195;

    // 0x1411efb9c: mov rdx, rbx
    rdx = v11284;

    // 0x1411efb9f: mov r9, rbx
    r9 = v11284;

    // 0x1411efba2: mov r11, qword ptr [rbp - 0x158]
    r11 = v3133;

    // 0x1411efba9: imul rdx, r11
    rdx = t196;

    // 0x1411efbb7: imul rax, rdx
    rax = t197;

    // 0x1411efbc5: imul rcx, rdx
    rcx = t198;

    // 0x1411efbc9: add rax, r11
    rax = t199;

    // 0x1411efbcc: mov rdx, qword ptr [rbp - 0x230]
    rdx = v9613;

    // 0x1411efbd3: sub rdx, r11
    rdx = t200;

    // 0x1411efbd6: add rdx, rcx
    rdx = t201;

    // 0x1411efbd9: mov rdi, qword ptr [rbp - 0x208]
    rdi = v9554;

    // 0x1411efbe0: imul rdx, rdi
    rdx = v11662;

    // 0x1411efbe4: add rax, rdx
    rax = t202;

    // 0x1411efbe7: sub rcx, rdx
    rcx = t203;

    // 0x1411efbf4: imul rdx, r11
    rdx = t204;

    // 0x1411efc02: imul r10, r11
    r10 = t205;

    // 0x1411efc06: mov r11, rsi
    r11 = v11553;

    // 0x1411efc09: or r11, r8
    r11 = t206;

    // 0x1411efc0c: mov r8, qword ptr [rbp - 0x190]
    r8 = v9912;

    // 0x1411efc13: mov rsi, r8
    rsi = v11713;

    // 0x1411efc16: or rsi, r11
    rsi = v11706;

    // 0x1411efc19: imul rsi, rcx
    rsi = t207;

    // 0x1411efc1d: add rdx, rcx
    rdx = t208;

    // 0x1411efc20: add r10, rcx
    r10 = t209;

    // 0x1411efc23: add rax, rsi
    rax = t210;

    // 0x1411efc26: sub rdx, rsi
    rdx = t211;

    // 0x1411efc29: sub r10, rsi
    r10 = t212;

    // 0x1411efc2c: imul rdx, r15
    rdx = v11752;

    // 0x1411efc30: add rax, rdx
    rax = t213;

    // 0x1411efc33: sub r10, rdx
    r10 = t214;

    // 0x1411efc3a: add r10, rax
    r10 = v11772;

    // 0x1411efc44: mov rax, r15
    rax = v11579;

    // 0x1411efc4a: mov r10, rdi
    r10 = v11670;

    // 0x1411efc4d: or rax, qword ptr [rbp - 0x128]
    rax = t215;

    // 0x1411efc54: or rax, qword ptr [rbp - 0x198]
    rax = t216;

    // 0x1411efc5b: or rax, qword ptr [rbp - 0x1a0]
    rax = t217;

    // 0x1411efc62: or rax, r11
    rax = t218;

    // 0x1411efc65: mov r14, r11
    r14 = v11706;

    // 0x1411efc6f: or rax, r8
    rax = v11843;

    // 0x1411efc72: mov rdi, r8
    rdi = v11713;

    // 0x1411efc75: or rax, r12
    rax = v11863;

    // 0x1411efc82: imul rcx, rax
    rcx = t219;

    // 0x1411efc90: add rax, rcx
    rax = t220;

    // 0x1411efc93: imul rax, qword ptr [rbp - 0x100]
    rax = t221;

    // 0x1411efca2: mov rbx, qword ptr [rbp - 0x278]
    rbx = v10361;

    // 0x1411efca9: or rbx, qword ptr [rbp - 0x228]
    rbx = t222;

    // 0x1411efcf1: or rbx, qword ptr [rbp - 0x238]
    rbx = t223;

    // 0x1411efcf8: setne bl
    rbx = t224;

    // 0x1411efcfb: or bl, r8b
    rbx = t224;

    // 0x1411efcfe: and bl, dl
    rbx = t225;

    // 0x1411efd00: movzx edx, bl
    rdx = t226;

    // 0x1411efd0a: or rdx, r15
    rdx = t227;

    // 0x1411efd0d: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3172;

    // 0x1411efd14: lea rsi, [rcx + rbx]
    rsi = t228;

    // 0x1411efd18: imul rdx, rsi
    rdx = t229;

    // 0x1411efd26: imul rsi, rbx
    rsi = t230;

    // 0x1411efd2a: add rsi, rcx
    rsi = t231;

    // 0x1411efd2d: sub rsi, rdx
    rsi = t232;

    // 0x1411efd30: add rdx, rax
    rdx = t233;

    // 0x1411efd3d: add rax, rdx
    rax = t234;

    // 0x1411efd44: add rax, rsi
    rax = v12065;

    // 0x1411efd4e: mov rax, r9
    rax = v11624;

    // 0x1411efd51: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3185;

    // 0x1411efd78: add rdx, rcx
    rdx = v12098;

    // 0x1411efd7b: sub r13, rcx
    r13 = v10315;

    // 0x1411efd8c: add r13, r11
    r13 = v12112;

    // 0x1411efd8f: mov rcx, r13
    rcx = v12138;

    // 0x1411efd96: add rdx, rcx
    rdx = v12148;

    // 0x1411efd99: sub r11, rcx
    r11 = v12112;

    // 0x1411efd9c: mov rsi, r11
    rsi = v12160;

    // 0x1411efda3: add rax, r11
    rax = v12160;

    // 0x1411efda6: sub rax, rsi
    rax = v12174;

    // 0x1411efdb1: add rsi, rcx
    rsi = v12148;

    // 0x1411efdb4: sub r13, rsi
    r13 = v12138;

    // 0x1411efdb7: sub r13, rax
    r13 = v12204;

    // 0x1411efdba: add rdx, rdi
    rdx = v12194;

    // 0x1411efdbd: sub r11, rdi
    r11 = v12160;

    // 0x1411efdc4: add rdx, r13
    rdx = v12236;

    // 0x1411efdc7: sub r11, r13
    r11 = v12228;

    // 0x1411efdca: mov r13, qword ptr [rbp - 0x68]
    r13 = v3092;

    // 0x1411efdce: mov rax, r13
    rax = v12256;

    // 0x1411efde1: mov r14, qword ptr [rbp - 0x2f8]
    r14 = v3079;

    // 0x1411efde8: mov rax, r14
    rax = v12287;

    // 0x1411efdff: mov rcx, r14
    rcx = v12287;

    // 0x1411efe19: mov rcx, r14
    rcx = v12287;

    // 0x1411efe34: mov rcx, r13
    rcx = v12256;

    // 0x1411efe46: or rcx, rax
    rcx = v12404;

    // 0x1411efe63: or rcx, rax
    rcx = v12447;

    // 0x1411efe66: mov rsi, r14
    rsi = v12287;

    // 0x1411efe78: or rsi, rcx
    rsi = v12463;

    // 0x1411efe7b: mov rax, r14
    rax = v12287;

    // 0x1411efe82: mov r10, rax
    r10 = v12506;

    // 0x1411efe96: or rsi, rax
    rsi = v12515;

    // 0x1411efea3: mov r9, rsi
    r9 = v12531;

    // 0x1411efea6: xor r9, r8
    r9 = v12538;

    // 0x1411efead: mov rax, r9
    rax = v12549;

    // 0x1411efeb4: mov rdi, r9
    rdi = v12549;

    // 0x1411efecd: add r11, rdx
    r11 = v12240;

    // 0x1411efed7: xor rdi, r9
    rdi = v12549;

    // 0x1411efee8: mov r9, rsi
    r9 = v12531;

    // 0x1411efeeb: xor r9, r8
    r9 = v12618;

    // 0x1411efef2: mov rax, r9
    rax = v12629;

    // 0x1411efef9: mov rdx, r9
    rdx = v12629;

    // 0x1411eff07: xor rdx, r9
    rdx = v12629;

    // 0x1411eff0e: mov rax, qword ptr [rbp - 0x200]
    rax = v3198;

    // 0x1411eff15: mov ecx, eax
    rcx = t235;

    // 0x1411eff1d: and ecx, r11d
    rcx = t236;

    // 0x1411eff26: mov rax, qword ptr [rbp - 0x20]
    rax = v3237;

    // 0x1411eff2a: sub eax, ecx
    rax = t237;

    // 0x1411eff30: mov rax, r14
    rax = v12287;

    // 0x1411eff6c: mov r8, rsi
    r8 = v12531;

    // 0x1411eff6f: xor r8, rdi
    r8 = v12783;

    // 0x1411eff76: mov rax, r8
    rax = v12794;

    // 0x1411eff7d: mov r9, r8
    r9 = v12794;

    // 0x1411eff8b: xor r9, r8
    r9 = v12794;

    // 0x1411effb4: xor rsi, r8
    rsi = v12871;

    // 0x1411effbb: mov rax, rsi
    rax = v12880;

    // 0x1411effc2: mov r9, rsi
    r9 = v12880;

    // 0x1411effd0: xor r9, rsi
    r9 = v12880;

    // 0x1411efff7: mov r8, r13
    r8 = v12256;

    // 0x1411efffa: mov rax, r13
    rax = v12256;

    // 0x1411f0013: mov rax, r14
    rax = v12287;

    // 0x1411f0040: mov r13, qword ptr [rbp - 0x180]
    r13 = v3224;

    // 0x1411f004d: mov rax, qword ptr [rbp - 0xf0]
    rax = v2794;

    // 0x1411f0065: mov r12, qword ptr [rbp - 0x10]
    r12 = v3511;

    // 0x1411f007f: or rsi, rcx
    rsi = v13074;

    // 0x1411f00bf: or rsi, rax
    rsi = v13237;

    // 0x1411f00de: mov rax, rcx
    rax = v13295;

    // 0x1411f00f2: or rsi, rax
    rsi = v13299;

    // 0x1411f00fc: mov rax, r8
    rax = v12959;

    // 0x1411f0148: or rsi, rax
    rsi = v13439;

    // 0x1411f016b: or rsi, rcx
    rsi = v13474;

    // 0x1411f01a2: or rsi, rax
    rsi = v13553;

    // 0x1411f01a5: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v3211;

    // 0x1411f01ac: mov rcx, r9
    rcx = v13576;

    // 0x1411f01b8: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v7602;

    // 0x1411f01d7: or rsi, rcx
    rsi = v13607;

    // 0x1411f020e: or rsi, rax
    rsi = v13686;

    // 0x1411f021b: mov rbx, rsi
    rbx = v13702;

    // 0x1411f021e: xor rbx, r8
    rbx = v13709;

    // 0x1411f0225: mov rax, rbx
    rax = v13720;

    // 0x1411f022c: mov r11, rbx
    r11 = v13720;

    // 0x1411f0247: mov r15, rsi
    r15 = v13702;

    // 0x1411f024a: xor r15, r10
    r15 = v13755;

    // 0x1411f0251: mov rax, r15
    rax = v13766;

    // 0x1411f0258: mov rdi, r15
    rdi = v13766;

    // 0x1411f0265: xor r11, rbx
    r11 = v13720;

    // 0x1411f026c: xor rdi, r15
    rdi = v13766;

    // 0x1411f0292: mov r10, rsi
    r10 = v13702;

    // 0x1411f0295: xor r10, r8
    r10 = v13847;

    // 0x1411f029c: mov rax, r10
    rax = v13858;

    // 0x1411f02a3: mov r11, r10
    r11 = v13858;

    // 0x1411f02b9: xor r11, r10
    r11 = v13858;

    // 0x1411f02df: xor rsi, r8
    rsi = v13937;

    // 0x1411f02e6: mov rax, rsi
    rax = v13946;

    // 0x1411f02ed: mov r10, rsi
    r10 = v13946;

    // 0x1411f02fb: xor r10, rsi
    r10 = v13946;

    // 0x1411f0324: mov r15, r9
    r15 = v13576;

    // 0x1411f0332: mov rcx, r12
    rcx = v13117;

    // 0x1411f033d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3535;

    // 0x1411f034b: mov r8, rcx
    r8 = v14049;

    // 0x1411f0365: mov r11, r13
    r11 = v13081;

    // 0x1411f0368: mov rcx, r13
    rcx = v13081;

    // 0x1411f0374: mov rsi, r8
    rsi = v14081;

    // 0x1411f03a0: mov rax, r13
    rax = v13081;

    // 0x1411f03e0: mov rdx, r9
    rdx = v13576;

    // 0x1411f03ec: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3602;

    // 0x1411f0409: mov rdx, rsi
    rdx = v14351;

    // 0x1411f0438: mov rsi, r9
    rsi = v13576;

    // 0x1411f0448: mov r9, qword ptr [rbp - 0x50]
    r9 = v3651;

    // 0x1411f044c: mov rdx, r9
    rdx = v14474;

    // 0x1411f0480: mov rdx, r9
    rdx = v14474;

    // 0x1411f04ab: mov r13, qword ptr [rbp - 0x68]
    r13 = v3092;

    // 0x1411f04bd: mov r14, r10
    r14 = v14634;

    // 0x1411f04c4: or r14, rcx
    r14 = v14613;

    // 0x1411f051c: or r14, rax
    r14 = v14769;

    // 0x1411f0531: mov rax, r10
    rax = v14811;

    // 0x1411f0545: or r14, rax
    r14 = v14815;

    // 0x1411f0582: or r14, rax
    r14 = v14909;

    // 0x1411f0598: mov rax, rcx
    rax = v14956;

    // 0x1411f059b: mov r10, rcx
    r10 = v14956;

    // 0x1411f05af: or r14, rax
    r14 = v14962;

    // 0x1411f05fa: or r14, rax
    r14 = v15089;

    // 0x1411f05fd: mov rsi, r11
    rsi = v14127;

    // 0x1411f0600: mov rax, r11
    rax = v14127;

    // 0x1411f0607: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3582;

    // 0x1411f0613: mov rax, rcx
    rax = v15133;

    // 0x1411f0627: or r14, rax
    r14 = v15137;

    // 0x1411f062a: mov rax, rdx
    rax = v15123;

    // 0x1411f0631: mov rdx, rax
    rdx = v15170;

    // 0x1411f0634: mov rax, r11
    rax = v14127;

    // 0x1411f066f: or r14, rax
    r14 = v15259;

    // 0x1411f067c: mov rbx, r14
    rbx = v15275;

    // 0x1411f067f: xor rbx, r10
    rbx = v15282;

    // 0x1411f0686: mov rax, rbx
    rax = v15293;

    // 0x1411f068d: mov r11, rbx
    r11 = v15293;

    // 0x1411f06a0: xor r11, rbx
    r11 = v15293;

    // 0x1411f06b1: mov rbx, r14
    rbx = v15275;

    // 0x1411f06b4: xor rbx, r10
    rbx = v15339;

    // 0x1411f06bb: mov rax, rbx
    rax = v15350;

    // 0x1411f06c2: mov r12, rbx
    r12 = v15350;

    // 0x1411f06cf: xor r12, rbx
    r12 = v15350;

    // 0x1411f0727: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3651;

    // 0x1411f07ff: mov rdx, rsi
    rdx = v15112;

    // 0x1411f0806: mov r9, qword ptr [rbp - 0x10]
    r9 = v3511;

    // 0x1411f080a: mov r10, r9
    r10 = v15842;

    // 0x1411f0843: mov rdx, rsi
    rdx = v15112;

    // 0x1411f0894: mov rdx, rcx
    rdx = v16059;

    // 0x1411f089b: or rdx, rax
    rdx = v16033;

    // 0x1411f089e: mov rax, rsi
    rax = v15112;

    // 0x1411f08d9: or rdx, rax
    rdx = v16157;

    // 0x1411f08dc: mov rax, rsi
    rax = v15112;

    // 0x1411f08e5: mov r11, qword ptr [rbp - 0x28]
    r11 = v3489;

    // 0x1411f08f0: mov rax, r8
    rax = v16192;

    // 0x1411f0904: or rdx, rax
    rdx = v16196;

    // 0x1411f090a: mov rax, r11
    rax = v16182;

    // 0x1411f0911: mov r10, rax
    r10 = v16236;

    // 0x1411f0955: or rdx, rax
    rdx = v16323;

    // 0x1411f0969: mov r10, rsi
    r10 = v16361;

    // 0x1411f0989: or rdx, rcx
    rdx = v16387;

    // 0x1411f09c7: or rdx, rax
    rdx = v16493;

    // 0x1411f09d3: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3844;

    // 0x1411f09f3: or rdx, rcx
    rdx = v16534;

    // 0x1411f0a2d: or rdx, rax
    rdx = v16622;

    // 0x1411f0a3a: mov r9, rdx
    r9 = v16629;

    // 0x1411f0a3d: xor r9, r8
    r9 = v16636;

    // 0x1411f0a44: mov rsi, r9
    rsi = v16647;

    // 0x1411f0a52: mov rcx, r9
    rcx = v16647;

    // 0x1411f0a66: mov r11, rdx
    r11 = v16629;

    // 0x1411f0a69: xor r11, r10
    r11 = v16680;

    // 0x1411f0a70: mov r13, r11
    r13 = v16691;

    // 0x1411f0a78: mov rcx, r11
    rcx = v16691;

    // 0x1411f0a82: xor rsi, r9
    rsi = v16647;

    // 0x1411f0a89: xor r13, r11
    r13 = v16691;

    // 0x1411f0ab1: mov r10, r14
    r10 = v15275;

    // 0x1411f0ab4: xor r10, r8
    r10 = v16770;

    // 0x1411f0abb: mov r11, r10
    r11 = v16781;

    // 0x1411f0ac3: mov rcx, r10
    rcx = v16781;

    // 0x1411f0adb: xor r11, r10
    r11 = v16781;

    // 0x1411f0b01: mov r8, rdx
    r8 = v16629;

    // 0x1411f0b04: xor r8, rdi
    r8 = v16863;

    // 0x1411f0b0b: mov r10, r8
    r10 = v16874;

    // 0x1411f0b16: mov rcx, r8
    rcx = v16874;

    // 0x1411f0b20: xor r10, r8
    r10 = v16874;

    // 0x1411f0b47: xor rdx, r8
    rdx = v16944;

    // 0x1411f0b4e: mov r10, rdx
    r10 = v16953;

    // 0x1411f0b56: mov rcx, rdx
    rcx = v16953;

    // 0x1411f0b65: xor r10, rdx
    r10 = v16953;

    // 0x1411f0b8b: xor r14, rdx
    r14 = v17035;

    // 0x1411f0b92: mov r8, r14
    r8 = v17044;

    // 0x1411f0b9b: mov rcx, r14
    rcx = v17044;

    // 0x1411f0ba5: xor r8, r14
    r8 = v17044;

    // 0x1411f0bc9: add edx, dword ptr [rbp - 0x1c0]
    rdx = t236;

    // 0x1411f0bcf: mov r9, qword ptr [rbp - 0x158]
    r9 = v11953;

    // 0x1411f0bd6: or r9, qword ptr [rbp - 0x300]
    r9 = v2848;

    // 0x1411f0bdd: or r9, qword ptr [rbp - 0xb0]
    r9 = v11706;

    // 0x1411f0bee: imul rax, rdx
    rax = t238;

    // 0x1411f0bf2: mov rsi, rax
    rsi = v17156;

    // 0x1411f0bff: imul rax, rdx
    rax = t239;

    // 0x1411f0c03: mov rdi, rax
    rdi = v17164;

    // 0x1411f0c06: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3315;

    // 0x1411f0c1e: or r9, qword ptr [rbp - 0x190]
    r9 = v17147;

    // 0x1411f0c25: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3198;

    // 0x1411f0c2c: lea r8, [rdi + rdx]
    r8 = t240;

    // 0x1411f0c37: mov rdx, r9
    rdx = v17204;

    // 0x1411f0c3a: imul rdx, r8
    rdx = t241;

    // 0x1411f0c45: add rsi, rdx
    rsi = t242;

    // 0x1411f0c4f: sub rdi, rdx
    rdi = t243;

    // 0x1411f0c59: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3146;

    // 0x1411f0c81: mov r13, rdi
    r13 = v17338;

    // 0x1411f0c84: xor r13, rax
    r13 = v17340;

    // 0x1411f0c8b: mov rsi, r13
    rsi = v17351;

    // 0x1411f0c98: mov rcx, r13
    rcx = v17351;

    // 0x1411f0cac: mov rbx, rdi
    rbx = v17338;

    // 0x1411f0caf: xor rbx, r9
    rbx = v17384;

    // 0x1411f0cb6: mov r14, rbx
    r14 = v17395;

    // 0x1411f0cbf: mov rcx, rbx
    rcx = v17395;

    // 0x1411f0cd3: mov r8, rdi
    r8 = v17338;

    // 0x1411f0cd6: xor r8, r10
    r8 = v17426;

    // 0x1411f0cdd: mov r11, r8
    r11 = v17437;

    // 0x1411f0ce6: mov rcx, r8
    rcx = v17437;

    // 0x1411f0cfa: xor rdi, r12
    rdi = v17468;

    // 0x1411f0d01: mov rdx, rdi
    rdx = v17477;

    // 0x1411f0d0a: mov rcx, rdi
    rcx = v17477;

    // 0x1411f0d49: or rcx, rax
    rcx = v17539;

    // 0x1411f0d6e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3131;

    // 0x1411f0d72: mov rax, rdx
    rax = v17629;

    // 0x1411f0da7: mov r9, rsi
    r9 = v17709;

    // 0x1411f0daa: xor r9, rdi
    r9 = v17711;

    // 0x1411f0db1: mov rbx, r9
    rbx = v17722;

    // 0x1411f0db4: mov r13d, r15d
    r13 = 0x20;

    // 0x1411f0dbd: mov rcx, r9
    rcx = v17722;

    // 0x1411f0dd1: mov r15, rsi
    r15 = v17709;

    // 0x1411f0dd4: xor r15, r11
    r15 = v17755;

    // 0x1411f0ddb: mov r14, r15
    r14 = v17766;

    // 0x1411f0de4: mov rcx, r15
    rcx = v17766;

    // 0x1411f0df8: mov rax, rsi
    rax = v17709;

    // 0x1411f0dfb: xor rax, r12
    rax = v17797;

    // 0x1411f0e02: mov rdx, rax
    rdx = v17808;

    // 0x1411f0e0b: mov rcx, rax
    rcx = v17808;

    // 0x1411f0e1f: xor rsi, r8
    rsi = v17839;

    // 0x1411f0e26: mov r10, rsi
    r10 = v17848;

    // 0x1411f0e2f: mov rcx, rsi
    rcx = v17848;

    // 0x1411f0e9a: or rax, rcx
    rax = v17910;

    // 0x1411f0e9d: or rax, rdx
    rax = v17986;

    // 0x1411f0eaa: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3131;

    // 0x1411f0ee0: mov rdx, rax
    rdx = v18111;

    // 0x1411f0ee3: xor rdx, r11
    rdx = v18113;

    // 0x1411f0eea: mov rdi, rdx
    rdi = v18124;

    // 0x1411f0ef3: mov rcx, rdx
    rcx = v18124;

    // 0x1411f0f07: mov r15, rax
    r15 = v18111;

    // 0x1411f0f0a: xor r15, r14
    r15 = v18155;

    // 0x1411f0f11: mov r12, r15
    r12 = v18166;

    // 0x1411f0f1a: mov rcx, r15
    rcx = v18166;

    // 0x1411f0f2e: mov rbx, rax
    rbx = v18111;

    // 0x1411f0f31: xor rbx, r9
    rbx = v18197;

    // 0x1411f0f38: mov rsi, rbx
    rsi = v18208;

    // 0x1411f0f41: mov rcx, rbx
    rcx = v18208;

    // 0x1411f0f55: xor rax, r8
    rax = v18239;

    // 0x1411f0f5c: mov r10, rax
    r10 = v18248;

    // 0x1411f0f65: mov rcx, rax
    rcx = v18248;

    // 0x1411f0fd0: mov rax, rdx
    rax = v18348;

    // 0x1411f0fd3: or rax, rcx
    rax = v18310;

    // 0x1411f0fd6: or rax, rsi
    rax = v18386;

    // 0x1411f0fe5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v17611;

    // 0x1411f0fec: or rcx, qword ptr [rbp - 0x20]
    rcx = v17573;

    // 0x1411f1003: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3315;

    // 0x1411f1032: mov rsi, rax
    rsi = v18535;

    // 0x1411f1035: xor rsi, rdx
    rsi = v18537;

    // 0x1411f103c: mov rdi, rsi
    rdi = v18548;

    // 0x1411f1045: mov rcx, rsi
    rcx = v18548;

    // 0x1411f1059: mov r14, rax
    r14 = v18535;

    // 0x1411f105c: xor r14, rbx
    r14 = v18579;

    // 0x1411f1063: mov r9, r14
    r9 = v18590;

    // 0x1411f106c: mov rcx, r14
    rcx = v18590;

    // 0x1411f1073: shr r9, cl
    r9 = v18598;

    // 0x1411f1080: mov r11, rax
    r11 = v18535;

    // 0x1411f1083: xor r11, r8
    r11 = v18621;

    // 0x1411f108a: mov r15, r11
    r15 = v18632;

    // 0x1411f1093: mov rcx, r11
    rcx = v18632;

    // 0x1411f10a7: xor rax, r12
    rax = v18663;

    // 0x1411f10ae: mov r10, rax
    r10 = v18672;

    // 0x1411f10b7: mov rcx, rax
    rcx = v18672;

    // 0x1411f1122: mov rax, rdx
    rax = v18772;

    // 0x1411f1125: or rax, rcx
    rax = v18734;

    // 0x1411f1128: or rax, rsi
    rax = v18810;

    // 0x1411f1135: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3131;

    // 0x1411f1139: mov rax, rcx
    rax = v18857;

    // 0x1411f116a: mov rsi, rax
    rsi = v18928;

    // 0x1411f116d: xor rsi, rdx
    rsi = v18930;

    // 0x1411f1174: mov rdi, rsi
    rdi = v18941;

    // 0x1411f117d: mov rcx, rsi
    rcx = v18941;

    // 0x1411f1191: mov rbx, rax
    rbx = v18928;

    // 0x1411f1194: xor rbx, r11
    rbx = v18972;

    // 0x1411f119b: mov r9, rbx
    r9 = v18983;

    // 0x1411f11a4: mov rcx, rbx
    rcx = v18983;

    // 0x1411f11b8: mov r14, rax
    r14 = v18928;

    // 0x1411f11bb: xor r14, r8
    r14 = v19014;

    // 0x1411f11c2: mov r15, r14
    r15 = v19025;

    // 0x1411f11cb: mov rcx, r14
    rcx = v19025;

    // 0x1411f11df: xor rax, r12
    rax = v19056;

    // 0x1411f11e6: mov r10, rax
    r10 = v19065;

    // 0x1411f11ef: mov rcx, rax
    rcx = v19065;

    // 0x1411f125a: mov rax, rdx
    rax = v19165;

    // 0x1411f125d: or rax, rcx
    rax = v19127;

    // 0x1411f1260: or rax, rsi
    rax = v19203;

    // 0x1411f126d: mov r12, qword ptr [rbp - 0x60]
    r12 = v3315;

    // 0x1411f1283: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7562;

    // 0x1411f1293: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8046;

    // 0x1411f129a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v18844;

    // 0x1411f12a6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8562;

    // 0x1411f12aa: mov rsi, qword ptr [rbp - 0x140]
    rsi = v18018;

    // 0x1411f12b7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v18420;

    // 0x1411f12c7: mov rcx, qword ptr [rbp - 0x180]
    rcx = v18458;

    // 0x1411f12de: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3146;

    // 0x1411f12e9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16361;

    // 0x1411f1310: mov rsi, rdx
    rsi = v19441;

    // 0x1411f1313: xor rsi, r8
    rsi = v19443;

    // 0x1411f131a: mov rax, rsi
    rax = v19454;

    // 0x1411f1321: mov rdi, rsi
    rdi = v19454;

    // 0x1411f133c: mov r10, rdx
    r10 = v19441;

    // 0x1411f133f: xor r10, r9
    r10 = v19494;

    // 0x1411f1346: mov rax, r10
    rax = v19505;

    // 0x1411f134d: mov rsi, r10
    rsi = v19505;

    // 0x1411f1373: mov r9, rdx
    r9 = v19441;

    // 0x1411f1376: xor r9, r8
    r9 = v19560;

    // 0x1411f137d: mov rax, r9
    rax = v19571;

    // 0x1411f1384: mov r10, r9
    r10 = v19571;

    // 0x1411f139f: mov r11, rax
    r11 = v19606;

    // 0x1411f13c0: mov r9, rax
    r9 = v19646;

    // 0x1411f13d4: xor rdx, rdi
    rdx = v19666;

    // 0x1411f13db: mov rax, rdx
    rax = v19675;

    // 0x1411f13e2: mov r8, rdx
    r8 = v19675;

    // 0x1411f140e: mov rax, r9
    rax = v19653;

    // 0x1411f1411: or rax, r11
    rax = v19613;

    // 0x1411f1414: or rax, rcx
    rax = v19728;

    // 0x1411f145e: mov r8, rdx
    r8 = v19864;

    // 0x1411f1461: xor r8, rdi
    r8 = v19866;

    // 0x1411f1468: mov rax, r8
    rax = v19877;

    // 0x1411f146f: mov rsi, r8
    rsi = v19877;

    // 0x1411f148a: mov r10, rdx
    r10 = v19864;

    // 0x1411f148d: xor r10, r9
    r10 = v19917;

    // 0x1411f1494: mov rax, r10
    rax = v19928;

    // 0x1411f149b: mov r8, r10
    r8 = v19928;

    // 0x1411f14c1: mov r9, rdx
    r9 = v19864;

    // 0x1411f14c4: xor r9, rdi
    r9 = v19983;

    // 0x1411f14cb: mov rax, r9
    rax = v19994;

    // 0x1411f14d2: mov r10, r9
    r10 = v19994;

    // 0x1411f1504: mov r9, rax
    r9 = v20056;

    // 0x1411f1511: xor rdx, rdi
    rdx = v20065;

    // 0x1411f1518: mov rax, rdx
    rax = v20074;

    // 0x1411f151f: mov r8, rdx
    r8 = v20074;

    // 0x1411f152d: or r9, r11
    r9 = v20029;

    // 0x1411f1555: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3131;

    // 0x1411f1566: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13121;

    // 0x1411f158c: mov r8, rdx
    r8 = v20241;

    // 0x1411f158f: xor r8, rdi
    r8 = v20243;

    // 0x1411f1596: mov rax, r8
    rax = v20254;

    // 0x1411f159d: mov rsi, r8
    rsi = v20254;

    // 0x1411f15b5: mov r11, rdx
    r11 = v20241;

    // 0x1411f15b8: xor r11, r10
    r11 = v20287;

    // 0x1411f15bf: mov rax, r11
    rax = v20298;

    // 0x1411f15c6: mov r9, r11
    r9 = v20298;

    // 0x1411f15ef: mov r10, rdx
    r10 = v20241;

    // 0x1411f15f2: xor r10, r8
    r10 = v20360;

    // 0x1411f15f9: mov rax, r10
    rax = v20371;

    // 0x1411f1600: mov rdi, r10
    rdi = v20371;

    // 0x1411f161b: mov r11, rax
    r11 = v20406;

    // 0x1411f1639: xor rdx, r8
    rdx = v20444;

    // 0x1411f1640: mov rax, rdx
    rax = v20453;

    // 0x1411f1647: mov r9, rdx
    r9 = v20453;

    // 0x1411f1687: or rax, r11
    rax = v20413;

    // 0x1411f168a: or rax, rcx
    rax = v20526;

    // 0x1411f1694: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3118;

    // 0x1411f16a6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14478;

    // 0x1411f16cf: mov r8, rdx
    r8 = v20649;

    // 0x1411f16d2: xor r8, rdi
    r8 = v20651;

    // 0x1411f16d9: mov rax, r8
    rax = v20662;

    // 0x1411f16e0: mov rsi, r8
    rsi = v20662;

    // 0x1411f16f8: mov r11, rdx
    r11 = v20649;

    // 0x1411f16fb: xor r11, r10
    r11 = v20695;

    // 0x1411f1702: mov rax, r11
    rax = v20706;

    // 0x1411f1709: mov r9, r11
    r9 = v20706;

    // 0x1411f1732: mov r10, rdx
    r10 = v20649;

    // 0x1411f1735: xor r10, r8
    r10 = v20768;

    // 0x1411f173c: mov rax, r10
    rax = v20779;

    // 0x1411f1743: mov rdi, r10
    rdi = v20779;

    // 0x1411f174e: shr rdi, cl
    rdi = v20796;

    // 0x1411f175e: mov r9, rax
    r9 = v20814;

    // 0x1411f177c: xor rdx, r10
    rdx = v20852;

    // 0x1411f1783: mov rax, rdx
    rax = v20861;

    // 0x1411f178a: mov r8, rdx
    r8 = v20861;

    // 0x1411f17ca: or rax, r9
    rax = v20821;

    // 0x1411f17cd: or rax, rcx
    rax = v20934;

    // 0x1411f17da: mov rax, r12
    rax = v19250;

    // 0x1411f17f3: mov rsi, rax
    rsi = v20990;

    // 0x1411f17f6: mov r9, rax
    r9 = v20990;

    // 0x1411f17fd: xor rsi, rdx
    rsi = v20997;

    // 0x1411f1804: mov rax, rsi
    rax = v21021;

    // 0x1411f180b: mov r10, rsi
    r10 = v21021;

    // 0x1411f1823: xor r9, r8
    r9 = v21054;

    // 0x1411f182a: mov rax, r9
    rax = v21063;

    // 0x1411f1831: mov rdi, r9
    rdi = v21063;

    // 0x1411f185e: mov r12, qword ptr [rbp - 0x50]
    r12 = v17283;

    // 0x1411f1862: mov rsi, r12
    rsi = v21138;

    // 0x1411f1865: xor rsi, rdx
    rsi = v21136;

    // 0x1411f186c: mov rax, rsi
    rax = v21149;

    // 0x1411f1873: mov r9, rsi
    r9 = v21149;

    // 0x1411f188e: mov r11, rax
    r11 = v21184;

    // 0x1411f18ad: mov rsi, r12
    rsi = v21138;

    // 0x1411f18b0: xor rsi, rdx
    rsi = v21226;

    // 0x1411f18b7: mov rax, rsi
    rax = v21237;

    // 0x1411f18be: mov rdi, rsi
    rdi = v21237;

    // 0x1411f18e3: mov r9, rax
    r9 = v21290;

    // 0x1411f18f2: mov rbx, r15
    rbx = v19380;

    // 0x1411f1901: mov rsi, rbx
    rsi = v21314;

    // 0x1411f1904: xor rsi, rdx
    rsi = v21321;

    // 0x1411f190b: mov rax, rsi
    rax = v21332;

    // 0x1411f1912: mov r14, rsi
    r14 = v21332;

    // 0x1411f192d: mov rdi, rbx
    rdi = v21314;

    // 0x1411f1937: xor rdi, rsi
    rdi = v21372;

    // 0x1411f193e: mov rax, rdi
    rax = v21394;

    // 0x1411f1945: mov r8, rdi
    r8 = v21394;

    // 0x1411f1950: shr r8, cl
    r8 = v21411;

    // 0x1411f1975: mov r10, rax
    r10 = v21462;

    // 0x1411f197f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3146;

    // 0x1411f1983: mov rax, r8
    rax = v21482;

    // 0x1411f1994: mov rdi, rax
    rdi = v21486;

    // 0x1411f1997: mov r15, rax
    r15 = v21486;

    // 0x1411f199e: xor rdi, rsi
    rdi = v21493;

    // 0x1411f19a5: mov rax, rdi
    rax = v21517;

    // 0x1411f19ac: mov rdx, rdi
    rdx = v21517;

    // 0x1411f19cb: mov rdi, r15
    rdi = v21497;

    // 0x1411f19ce: xor rdi, rsi
    rdi = v21561;

    // 0x1411f19d5: mov rax, rdi
    rax = v21572;

    // 0x1411f19dc: mov r15, rdi
    r15 = v21572;

    // 0x1411f1a0f: mov rax, r9
    rax = v21297;

    // 0x1411f1a12: or rax, r11
    rax = v21191;

    // 0x1411f1a15: mov rdi, r10
    rdi = v21469;

    // 0x1411f1a18: or rdi, rcx
    rdi = v21636;

    // 0x1411f1a1b: or rdi, rax
    rdi = v21656;

    // 0x1411f1a1e: mov rax, r8
    rax = v21482;

    // 0x1411f1a21: mov r15, r8
    r15 = v21482;

    // 0x1411f1a3a: mov rsi, rax
    rsi = v21692;

    // 0x1411f1a3d: mov r9, rax
    r9 = v21692;

    // 0x1411f1a44: xor rsi, rdx
    rsi = v21699;

    // 0x1411f1a4b: mov rax, rsi
    rax = v21723;

    // 0x1411f1a52: mov r8, rsi
    r8 = v21723;

    // 0x1411f1a6d: xor r9, rsi
    r9 = v21763;

    // 0x1411f1a74: mov rax, r9
    rax = v21772;

    // 0x1411f1a7b: mov r10, r9
    r10 = v21772;

    // 0x1411f1aa5: xor rbx, rdx
    rbx = v21838;

    // 0x1411f1aac: mov rax, rbx
    rax = v21847;

    // 0x1411f1ab3: mov rsi, rbx
    rsi = v21847;

    // 0x1411f1ace: mov r11, rax
    r11 = v21882;

    // 0x1411f1aec: xor r12, rdx
    r12 = v21920;

    // 0x1411f1af3: mov rax, r12
    rax = v21929;

    // 0x1411f1afa: mov r9, r12
    r9 = v21929;

    // 0x1411f1b15: mov rcx, rax
    rcx = v21964;

    // 0x1411f1b3e: or r11, rcx
    r11 = v21971;

    // 0x1411f1b41: or r11, rax
    r11 = v22004;

    // 0x1411f1b44: or r11, rdi
    r11 = v21672;

    // 0x1411f1b47: mov r10, qword ptr [rbp - 0x60]
    r10 = v3315;

    // 0x1411f1b4b: mov rax, r10
    rax = v22043;

    // 0x1411f1b65: mov rdi, rax
    rdi = v22056;

    // 0x1411f1b68: mov r8, rax
    r8 = v22056;

    // 0x1411f1b72: xor rdi, rdx
    rdi = v22063;

    // 0x1411f1b79: mov rax, rdi
    rax = v22087;

    // 0x1411f1b80: mov rsi, rdi
    rsi = v22087;

    // 0x1411f1b9b: xor r8, rdi
    r8 = v22127;

    // 0x1411f1ba2: mov rax, r8
    rax = v22136;

    // 0x1411f1ba9: mov rbx, r8
    rbx = v22136;

    // 0x1411f1be0: mov rbx, r15
    rbx = v21681;

    // 0x1411f1be7: and rbx, r9
    rbx = 0x0;

    // 0x1411f1bf4: mov rsi, rbx
    rsi = v22231;

    // 0x1411f1bf7: xor rsi, rdx
    rsi = v22238;

    // 0x1411f1bfe: mov rax, rsi
    rax = v22249;

    // 0x1411f1c05: mov r9, rsi
    r9 = v22249;

    // 0x1411f1c20: mov r8, rbx
    r8 = v22231;

    // 0x1411f1c23: xor r8, rdi
    r8 = v22289;

    // 0x1411f1c2a: mov rax, r8
    rax = v22300;

    // 0x1411f1c31: mov rsi, r8
    rsi = v22300;

    // 0x1411f1c3f: imul r9, rdx
    r9 = 0x52f6fa674366e67c;

    // 0x1411f1c57: mov rdi, rbx
    rdi = v22231;

    // 0x1411f1c5a: xor rdi, rdx
    rdi = v22355;

    // 0x1411f1c61: mov rax, rdi
    rax = v22366;

    // 0x1411f1c68: mov r8, rdi
    r8 = v22366;

    // 0x1411f1c9a: mov rsi, rax
    rsi = v22428;

    // 0x1411f1c9d: mov rax, r10
    rax = v22043;

    // 0x1411f1ca4: mov edi, 0xff
    rdi = 0xff;

    // 0x1411f1cac: movabs r8, 0x5cab38a2554c8da3
    r8 = 0x5cab38a2554c8da3;

    // 0x1411f1cb6: mov rdx, rax
    rdx = v22448;

    // 0x1411f1cb9: mov r10, rax
    r10 = v22448;

    // 0x1411f1cc3: xor rdx, r8
    rdx = v22455;

    // 0x1411f1cc6: imul rdx, r8
    rdx = 0xef087f3ea524f5c9;

    // 0x1411f1cca: mov rax, rdx
    rax = v22479;

    // 0x1411f1cd1: mov r14, rdx
    r14 = v22479;

    // 0x1411f1cdf: or rsi, r15
    rsi = v22401;

    // 0x1411f1cf3: xor r10, rsi
    r10 = v22530;

    // 0x1411f1cf6: imul r10, rsi
    r10 = 0x37c1fa43112f659;

    // 0x1411f1cfa: mov rax, r10
    rax = v22539;

    // 0x1411f1d01: mov r12, r10
    r12 = v22539;

    // 0x1411f1d0a: mov ecx, eax
    rcx = 0x0;

    // 0x1411f1d0c: shr r12, cl
    r12 = v22556;

    // 0x1411f1d24: xor r12, r14
    r12 = 0xce1c44fa7573cf57;

    // 0x1411f1d27: mov r15, qword ptr [rbp - 0x58]
    r15 = v3146;

    // 0x1411f1d2f: and r15, rdi
    r15 = 0x0;

    // 0x1411f1d32: movabs r14, 0xdca74ac5b32244d5
    r14 = 0xdca74ac5b32244d5;

    // 0x1411f1d3c: mov rsi, r15
    rsi = v22621;

    // 0x1411f1d3f: xor rsi, r14
    rsi = v22628;

    // 0x1411f1d42: imul rsi, r14
    rsi = 0xe5c804aa3915d939;

    // 0x1411f1d46: mov rax, rsi
    rax = v22639;

    // 0x140481c59: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140481c5e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x140481c68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141479373: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xae;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0x73;
    *(uint8_t*)0x7fff001fee44 = 0x6d;
    *(uint8_t*)0x7fff001fee43 = 0xc9;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0x62;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141479384: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0xfa;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x69;
    *(uint8_t*)0x7fff001fefdb = 0xd1;
    *(uint8_t*)0x7fff001fefda = 0x24;
    *(uint8_t*)0x7fff001fefd9 = 0xa;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411edf06: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411edf3a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66e44c592c403e56;

    // 0x1411edf41: mov dword ptr [rbp - 0x21c], edi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint32_t*)0x7fff001fec14 = 0x1;

    // 0x1411edf53: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x782c24d1af0065e7;

    // 0x1411edf59: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v2848;

    // 0x1411edf78: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v2874;

    // 0x1411edf96: mov qword ptr [rbp - 0x268], rsi
    *(uint64_t*)0x7fff001febc8 = v2870;

    // 0x1411edfa9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1635f8b0b3385140;

    // 0x1411edfd7: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0xae;
    *(uint8_t*)0x7fff001feb26 = 0xca;
    *(uint8_t*)0x7fff001feb25 = 0x73;
    *(uint8_t*)0x7fff001feb24 = 0x6d;
    *(uint8_t*)0x7fff001feb23 = 0xc9;
    *(uint8_t*)0x7fff001feb22 = 0xbf;
    *(uint8_t*)0x7fff001feb21 = 0x62;
    *(uint64_t*)0x7fff001feb20 = v2988;

    // 0x1411edfe1: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1411edff0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t328;
    *(uint8_t*)0x7fff001fed86 = t329;
    *(uint8_t*)0x7fff001fed85 = t330;
    *(uint8_t*)0x7fff001fed84 = t331;
    *(uint8_t*)0x7fff001fed83 = t332;
    *(uint8_t*)0x7fff001fed82 = t333;
    *(uint8_t*)0x7fff001fed81 = t334;
    *(uint64_t*)0x7fff001fed80 = v3028;

    // 0x1411edffe: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v2951;

    // 0x1411ee00d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t335;
    *(uint8_t*)0x7fff001fed3e = t336;
    *(uint8_t*)0x7fff001fed3d = t337;
    *(uint8_t*)0x7fff001fed3c = t338;
    *(uint8_t*)0x7fff001fed3b = t339;
    *(uint8_t*)0x7fff001fed3a = t340;
    *(uint8_t*)0x7fff001fed39 = t341;
    *(uint64_t*)0x7fff001fed38 = v3066;

    // 0x1411ee019: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3079;

    // 0x1411ee025: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3092;

    // 0x1411ee02e: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t342;
    *(uint8_t*)0x7fff001fec2e = t343;
    *(uint8_t*)0x7fff001fec2d = t344;
    *(uint8_t*)0x7fff001fec2c = t345;
    *(uint8_t*)0x7fff001fec2b = t346;
    *(uint8_t*)0x7fff001fec2a = t347;
    *(uint8_t*)0x7fff001fec29 = t348;
    *(uint64_t*)0x7fff001fec28 = v3105;

    // 0x1411ee03a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3118;

    // 0x1411ee04b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t349;
    *(uint8_t*)0x7fff001fecde = t350;
    *(uint8_t*)0x7fff001fecdd = t351;
    *(uint8_t*)0x7fff001fecdc = t352;
    *(uint8_t*)0x7fff001fecdb = t353;
    *(uint8_t*)0x7fff001fecda = t354;
    *(uint8_t*)0x7fff001fecd9 = t355;
    *(uint64_t*)0x7fff001fecd8 = v3133;

    // 0x1411ee05a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3146;

    // 0x1411ee066: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x1;
    *(uint8_t*)0x7fff001feb2b = 0x40;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x3d;
    *(uint64_t*)0x7fff001feb28 = v3159;

    // 0x1411ee075: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t356;
    *(uint8_t*)0x7fff001fec76 = t357;
    *(uint8_t*)0x7fff001fec75 = t358;
    *(uint8_t*)0x7fff001fec74 = t359;
    *(uint8_t*)0x7fff001fec73 = t360;
    *(uint8_t*)0x7fff001fec72 = t361;
    *(uint8_t*)0x7fff001fec71 = t362;
    *(uint64_t*)0x7fff001fec70 = v3172;

    // 0x1411ee084: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3185;

    // 0x1411ee093: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t363;
    *(uint8_t*)0x7fff001fec36 = t364;
    *(uint8_t*)0x7fff001fec35 = t365;
    *(uint8_t*)0x7fff001fec34 = t366;
    *(uint8_t*)0x7fff001fec33 = t367;
    *(uint8_t*)0x7fff001fec32 = t368;
    *(uint8_t*)0x7fff001fec31 = t369;
    *(uint64_t*)0x7fff001fec30 = v3198;

    // 0x1411ee0a2: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3211;

    // 0x1411ee0b1: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3224;

    // 0x1411ee0c0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v3237;

    // 0x1411ee0cc: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3250;

    // 0x1411ee0db: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3263;

    // 0x1411ee0ea: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = t377;
    *(uint8_t*)0x7fff001fe816 = t378;
    *(uint8_t*)0x7fff001fe815 = t379;
    *(uint8_t*)0x7fff001fe814 = t380;
    *(uint8_t*)0x7fff001fe813 = t381;
    *(uint8_t*)0x7fff001fe812 = t382;
    *(uint8_t*)0x7fff001fe811 = t383;
    *(uint64_t*)0x7fff001fe810 = v3276;

    // 0x1411ee0f9: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3289;

    // 0x1411ee108: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3302;

    // 0x1411ee117: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3315;

    // 0x1411ee128: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1411ee15c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xfa;
    *(uint8_t*)0x7fff001fed46 = 0xfa;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0x69;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0x24;
    *(uint8_t*)0x7fff001fed41 = 0xa;
    *(uint64_t*)0x7fff001fed40 = v2794;

    // 0x1411ee1bc: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3489;

    // 0x1411ee1ca: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3513;

    // 0x1411ee1db: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3535;

    // 0x1411ee1f0: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1411ee1fd: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3582;

    // 0x1411ee212: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3611;

    // 0x1411ee220: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3631;

    // 0x1411ee22f: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1411ee242: cmp r13b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411ee248: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1411ee251: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3511;

    // 0x1411ee267: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1411ee26e: mov dword ptr [rbp - 0x240], esi
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1411ee278: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411ee280: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v3795;

    // 0x1411ee294: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3651;

    // 0x1411ee2a6: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v3851;

    // 0x1411ee2ad: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3131;

    // 0x1411ee2c7: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee387: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4161;

    // 0x1411ee3cb: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v4241;

    // 0x1411ee3dd: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v3844;

    // 0x1411ee3fa: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee3ff: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411ee4a9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4543;

    // 0x1411ee4ea: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4623;

    // 0x1411ee508: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4661;

    // 0x1411ee51b: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3602;

    // 0x1411ee536: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee53c: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411ee608: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5002;

    // 0x1411ee64c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5082;

    // 0x1411ee670: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee731: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v5372;

    // 0x1411ee775: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5452;

    // 0x1411ee7a8: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee84e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5725;

    // 0x1411ee86c: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v5763;

    // 0x1411ee8b0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5843;

    // 0x1411ee8d8: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ee9b1: mov qword ptr [rbp - 0x660], r12
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x7f;
    *(uint8_t*)0x7fff001fe7d4 = 0xff;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x1f;
    *(uint8_t*)0x7fff001fe7d1 = 0xee;
    *(uint64_t*)0x7fff001fe7d0 = v2673;

    // 0x1411ee9c8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6193;

    // 0x1411ee9e6: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6231;

    // 0x1411eea07: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411eeb0f: mov byte ptr [rbp - 0x250], dil
    *(uint8_t*)0x7fff001febe0 = 0xff;

    // 0x1411eeb27: cmp cl, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411eebac: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6789;

    // 0x1411eec48: cmp cl, byte ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411eed58: mov qword ptr [rbp - 0x658], rdx
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v7312;

    // 0x1411eed62: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7325;

    // 0x1411eed6f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7345;

    // 0x1411eed7f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7367;

    // 0x1411eed91: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7382;

    // 0x1411eeda8: mov dword ptr [rbp - 0x2ec], eax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint32_t*)0x7fff001feb44 = 0x1;

    // 0x1411eedb1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7425;

    // 0x1411eedc5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7447;

    // 0x1411eeddd: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7469;

    // 0x1411eedf5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7491;

    // 0x1411eee17: mov qword ptr [rbp - 0x4b8], rax
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v7524;

    // 0x1411eee31: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x1;
    *(uint32_t*)0x7fff001feb48 = 0x1;

    // 0x1411eee3a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7562;

    // 0x1411eee49: mov dword ptr [rbp - 0x2e4], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x1;
    *(uint32_t*)0x7fff001feb4c = 0x1;

    // 0x1411eee5a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7602;

    // 0x1411eee8a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411eee90: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411eee9e: mov dword ptr [rbp - 0x1b0], eax
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1411eefaa: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x1;
    *(uint32_t*)0x7fff001feb50 = 0x1;

    // 0x1411eefb3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8046;

    // 0x1411eefc2: mov dword ptr [rbp - 0x2dc], eax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint32_t*)0x7fff001feb54 = 0x1;

    // 0x1411eefdb: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x1;
    *(uint32_t*)0x7fff001feb58 = 0x1;

    // 0x1411eefe9: mov dword ptr [rbp - 0x138], esi
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1411eeff9: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v8127;

    // 0x1411ef01b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ef021: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411ef0c7: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1411ef132: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint32_t*)0x7fff001feb5c = 0x1;

    // 0x1411ef13b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8562;

    // 0x1411ef152: mov dword ptr [rbp - 0x2d0], eax
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x1;
    *(uint32_t*)0x7fff001feb60 = 0x1;

    // 0x1411ef164: mov dword ptr [rbp - 0x2cc], eax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint32_t*)0x7fff001feb64 = 0x1;

    // 0x1411ef175: sete byte ptr [rbp - 0x89]
    *(uint8_t*)0x7fff001feda7 = 0x1;

    // 0x1411ef18d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x66e44c592c403e55;

    // 0x1411ef1a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x782c24d1af0065e8;

    // 0x1411ef1ab: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x1411ef245: mov qword ptr [rbp - 0x648], rdx
    *(uint8_t*)0x7fff001fe7ef = 0x5f;
    *(uint8_t*)0x7fff001fe7ee = 0xcb;
    *(uint8_t*)0x7fff001fe7ed = 0xbb;
    *(uint8_t*)0x7fff001fe7ec = 0x36;
    *(uint8_t*)0x7fff001fe7eb = 0xa5;
    *(uint8_t*)0x7fff001fe7ea = 0xba;
    *(uint8_t*)0x7fff001fe7e9 = 0xd7;
    *(uint64_t*)0x7fff001fe7e8 = v8807;

    // 0x1411ef270: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = 0xc1;
    *(uint8_t*)0x7fff001fe7f6 = 0xbc;
    *(uint8_t*)0x7fff001fe7f5 = 0x95;
    *(uint8_t*)0x7fff001fe7f4 = 0x6a;
    *(uint8_t*)0x7fff001fe7f3 = 0x88;
    *(uint8_t*)0x7fff001fe7f2 = 0xb9;
    *(uint8_t*)0x7fff001fe7f1 = 0x4d;
    *(uint64_t*)0x7fff001fe7f0 = v8847;

    // 0x1411ef2a7: mov ecx, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x1411ef2d3: mov ecx, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x1411ef300: mov ecx, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x1411ef327: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v9073;

    // 0x1411ef332: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t387;
    *(uint8_t*)0x7fff001fed1e = t388;
    *(uint8_t*)0x7fff001fed1d = t389;
    *(uint8_t*)0x7fff001fed1c = t390;
    *(uint8_t*)0x7fff001fed1b = t391;
    *(uint8_t*)0x7fff001fed1a = t392;
    *(uint8_t*)0x7fff001fed19 = t393;
    *(uint64_t*)0x7fff001fed18 = v9092;

    // 0x1411ef33c: mov qword ptr [rbp - 0x650], r10
    *(uint8_t*)0x7fff001fe7e7 = t394;
    *(uint8_t*)0x7fff001fe7e6 = t395;
    *(uint8_t*)0x7fff001fe7e5 = t396;
    *(uint8_t*)0x7fff001fe7e4 = t397;
    *(uint8_t*)0x7fff001fe7e3 = t398;
    *(uint8_t*)0x7fff001fe7e2 = t399;
    *(uint8_t*)0x7fff001fe7e1 = t400;
    *(uint64_t*)0x7fff001fe7e0 = v9107;

    // 0x1411ef365: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v9158;

    // 0x1411ef38f: mov ecx, r9d
    *(bytes<0>*)<sym> = t401;

    // 0x1411ef3b2: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9250;

    // 0x1411ef3e2: mov ecx, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x1411ef400: cmp rbx, rax
    *(bytes<0>*)<sym> = t403;

    // 0x1411ef406: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9364;

    // 0x1411ef44e: and edi, esi
    *(bytes<0>*)<sym> = t404;

    // 0x1411ef450: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = t405;
    *(uint8_t*)0x7fff001febce = t406;
    *(uint8_t*)0x7fff001febcd = t407;
    *(uint8_t*)0x7fff001febcc = t408;
    *(uint8_t*)0x7fff001febcb = t409;
    *(uint8_t*)0x7fff001febca = t410;
    *(uint8_t*)0x7fff001febc9 = t411;
    *(uint64_t*)0x7fff001febc8 = v9445;

    // 0x1411ef499: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xac;

    // 0x1411ef4ab: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9554;

    // 0x1411ef4d0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b097b414584337c;

    // 0x1411ef4d6: mov byte ptr [rbp - 0x86], bl
    *(uint8_t*)0x7fff001fedaa = 0x0;

    // 0x1411ef51e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7ae4af7116beaf89;

    // 0x1411ef527: mov qword ptr [rbp - 0x5a8], rcx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v9690;

    // 0x1411ef53b: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v9613;

    // 0x1411ef581: cmp r11, rax
    *(bytes<0>*)<sym> = 0x54580c81ff4287e3;

    // 0x1411ef58a: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x1411ef5dc: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9912;

    // 0x1411ef614: mov ecx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x1411ef64e: mov ecx, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x1411ef677: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v10098;

    // 0x1411ef682: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t414;
    *(uint8_t*)0x7fff001fee1e = t415;
    *(uint8_t*)0x7fff001fee1d = t416;
    *(uint8_t*)0x7fff001fee1c = t417;
    *(uint8_t*)0x7fff001fee1b = t418;
    *(uint8_t*)0x7fff001fee1a = t419;
    *(uint8_t*)0x7fff001fee19 = t420;
    *(uint64_t*)0x7fff001fee18 = v10111;

    // 0x1411ef698: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t421;
    *(uint8_t*)0x7fff001febfe = t422;
    *(uint8_t*)0x7fff001febfd = t423;
    *(uint8_t*)0x7fff001febfc = t424;
    *(uint8_t*)0x7fff001febfb = t425;
    *(uint8_t*)0x7fff001febfa = t426;
    *(uint8_t*)0x7fff001febf9 = t427;
    *(uint64_t*)0x7fff001febf8 = v10142;

    // 0x1411ef6a5: mov qword ptr [rbp - 0x588], rcx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v10160;

    // 0x1411ef6d2: mov ecx, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x1411ef6ef: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t429;
    *(uint8_t*)0x7fff001fec0e = t430;
    *(uint8_t*)0x7fff001fec0d = t431;
    *(uint8_t*)0x7fff001fec0c = t432;
    *(uint8_t*)0x7fff001fec0b = t433;
    *(uint8_t*)0x7fff001fec0a = t434;
    *(uint8_t*)0x7fff001fec09 = t435;
    *(uint64_t*)0x7fff001fec08 = v10242;

    // 0x1411ef6fa: mov byte ptr [rbp - 0x84], r10b
    *(uint8_t*)0x7fff001fedac = t436;
    *(uint8_t*)0x7fff001fedac = t436;

    // 0x1411ef724: mov ecx, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x1411ef743: mov edx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1411ef75e: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = t439;
    *(uint8_t*)0x7fff001febbe = t440;
    *(uint8_t*)0x7fff001febbd = t441;
    *(uint8_t*)0x7fff001febbc = t442;
    *(uint8_t*)0x7fff001febbb = t443;
    *(uint8_t*)0x7fff001febba = t444;
    *(uint8_t*)0x7fff001febb9 = t445;
    *(uint64_t*)0x7fff001febb8 = v10361;

    // 0x1411ef768: mov dword ptr [rbp - 0x258], ecx
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint32_t*)0x7fff001febd8 = t446;

    // 0x1411ef791: mov ecx, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1411ef7c0: mov ecx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1411ef7d2: mov qword ptr [rbp - 0x638], rsi
    *(uint8_t*)0x7fff001fe7ff = t449;
    *(uint8_t*)0x7fff001fe7fe = t450;
    *(uint8_t*)0x7fff001fe7fd = t451;
    *(uint8_t*)0x7fff001fe7fc = t452;
    *(uint8_t*)0x7fff001fe7fb = t453;
    *(uint8_t*)0x7fff001fe7fa = t454;
    *(uint8_t*)0x7fff001fe7f9 = t455;
    *(uint64_t*)0x7fff001fe7f8 = v10491;

    // 0x1411ef7f7: mov ecx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1411ef831: mov ecx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1411ef834: mov r15d, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1411ef863: movzx edx, dl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1411ef866: and edx, dword ptr [rbp - 0x258]
    *(bytes<0>*)<sym> = t458;

    // 0x1411ef86c: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = t459;
    *(uint8_t*)0x7fff001febc6 = t460;
    *(uint8_t*)0x7fff001febc5 = t461;
    *(uint8_t*)0x7fff001febc4 = t462;
    *(uint8_t*)0x7fff001febc3 = t463;
    *(uint8_t*)0x7fff001febc2 = t464;
    *(uint8_t*)0x7fff001febc1 = t465;
    *(uint64_t*)0x7fff001febc0 = v10674;

    // 0x1411ef8bb: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10759;

    // 0x1411ef90e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4ffcade40735ef18;

    // 0x1411ef950: mov qword ptr [rbp - 0x630], r10
    *(uint8_t*)0x7fff001fe807 = 0xef;
    *(uint8_t*)0x7fff001fe806 = 0x26;
    *(uint8_t*)0x7fff001fe805 = 0xe9;
    *(uint8_t*)0x7fff001fe804 = 0xff;
    *(uint8_t*)0x7fff001fe803 = 0xc;
    *(uint8_t*)0x7fff001fe802 = 0x3a;
    *(uint8_t*)0x7fff001fe801 = 0x4d;
    *(uint64_t*)0x7fff001fe800 = v10939;

    // 0x1411ef98f: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10921;

    // 0x1411ef999: mov qword ptr [rbp - 0x628], rax
    *(uint8_t*)0x7fff001fe80f = t466;
    *(uint8_t*)0x7fff001fe80e = t467;
    *(uint8_t*)0x7fff001fe80d = t468;
    *(uint8_t*)0x7fff001fe80c = t469;
    *(uint8_t*)0x7fff001fe80b = t470;
    *(uint8_t*)0x7fff001fe80a = t471;
    *(uint8_t*)0x7fff001fe809 = t472;
    *(uint64_t*)0x7fff001fe808 = v11042;

    // 0x1411efa60: mov qword ptr [rbp - 0x618], rbx
    *(uint8_t*)0x7fff001fe81f = t473;
    *(uint8_t*)0x7fff001fe81e = t474;
    *(uint8_t*)0x7fff001fe81d = t475;
    *(uint8_t*)0x7fff001fe81c = t476;
    *(uint8_t*)0x7fff001fe81b = t477;
    *(uint8_t*)0x7fff001fe81a = t478;
    *(uint8_t*)0x7fff001fe819 = t479;
    *(uint64_t*)0x7fff001fe818 = v11253;

    // 0x1411efb0a: and r11d, 0x519f303
    *(bytes<0>*)<sym> = t480;

    // 0x1411efb11: cmp r8, r10
    *(bytes<0>*)<sym> = t481;

    // 0x1411efb14: adc edi, 0
    *(bytes<0>*)<sym> = t482;

    // 0x1411efb1a: cmp r8, r9
    *(bytes<0>*)<sym> = t483;

    // 0x1411efb1d: sbb edi, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x1411efb20: add edi, 0x28cf981
    *(bytes<0>*)<sym> = t485;

    // 0x1411efb87: mov qword ptr [rbp - 0x558], rax
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v11581;

    // 0x1411efb95: mov qword ptr [rbp - 0x610], r14
    *(uint8_t*)0x7fff001fe827 = t486;
    *(uint8_t*)0x7fff001fe826 = t487;
    *(uint8_t*)0x7fff001fe825 = t488;
    *(uint8_t*)0x7fff001fe824 = t489;
    *(uint8_t*)0x7fff001fe823 = t490;
    *(uint8_t*)0x7fff001fe822 = t491;
    *(uint8_t*)0x7fff001fe821 = t492;
    *(uint64_t*)0x7fff001fe820 = v11603;

    // 0x1411efc3d: mov qword ptr [rbp - 0x608], r10
    *(uint8_t*)0x7fff001fe82f = t493;
    *(uint8_t*)0x7fff001fe82e = t494;
    *(uint8_t*)0x7fff001fe82d = t495;
    *(uint8_t*)0x7fff001fe82c = t496;
    *(uint8_t*)0x7fff001fe82b = t497;
    *(uint8_t*)0x7fff001fe82a = t498;
    *(uint8_t*)0x7fff001fe829 = t499;
    *(uint64_t*)0x7fff001fe828 = v11792;

    // 0x1411efc68: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t500;
    *(uint8_t*)0x7fff001fed86 = t501;
    *(uint8_t*)0x7fff001fed85 = t502;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint8_t*)0x7fff001fed83 = t504;
    *(uint8_t*)0x7fff001fed82 = t505;
    *(uint8_t*)0x7fff001fed81 = t506;
    *(uint64_t*)0x7fff001fed80 = v11706;

    // 0x1411efc9b: mov qword ptr [rbp - 0x600], rax
    *(uint8_t*)0x7fff001fe837 = t507;
    *(uint8_t*)0x7fff001fe836 = t508;
    *(uint8_t*)0x7fff001fe835 = t509;
    *(uint8_t*)0x7fff001fe834 = t510;
    *(uint8_t*)0x7fff001fe833 = t511;
    *(uint8_t*)0x7fff001fe832 = t512;
    *(uint8_t*)0x7fff001fe831 = t513;
    *(uint64_t*)0x7fff001fe830 = v11895;

    // 0x1411efcd2: mov qword ptr [rbp - 0x530], rdx
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v11938;

    // 0x1411efce0: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v11953;

    // 0x1411efd00: movzx edx, bl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1411efd03: mov qword ptr [rbp - 0x538], rdx
    *(uint8_t*)0x7fff001fe8ff = t516;
    *(uint8_t*)0x7fff001fe8fe = t517;
    *(uint8_t*)0x7fff001fe8fd = t518;
    *(uint8_t*)0x7fff001fe8fc = t519;
    *(uint8_t*)0x7fff001fe8fb = t520;
    *(uint8_t*)0x7fff001fe8fa = t521;
    *(uint8_t*)0x7fff001fe8f9 = t522;
    *(uint64_t*)0x7fff001fe8f8 = v12005;

    // 0x1411efd47: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t523;
    *(uint8_t*)0x7fff001febbe = t524;
    *(uint8_t*)0x7fff001febbd = t525;
    *(uint8_t*)0x7fff001febbc = t526;
    *(uint8_t*)0x7fff001febbb = t527;
    *(uint8_t*)0x7fff001febba = t528;
    *(uint8_t*)0x7fff001febb9 = t529;
    *(uint64_t*)0x7fff001febb8 = v12077;

    // 0x1411efdd5: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v12260;

    // 0x1411efdef: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v12291;

    // 0x1411efe06: mov qword ptr [rbp - 0x4a0], rcx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v12327;

    // 0x1411efe21: mov qword ptr [rbp - 0x490], rcx
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v12370;

    // 0x1411efe3b: mov qword ptr [rbp - 0x488], rcx
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v12413;

    // 0x1411efe6d: mov qword ptr [rbp - 0x498], rsi
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v12472;

    // 0x1411efed0: mov qword ptr [rbp - 0x5f8], r11
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v12588;

    // 0x1411eff15: mov ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1411eff1d: and ecx, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x1411eff20: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = t532;
    *(uint8_t*)0x7fff001fec72 = t533;
    *(uint8_t*)0x7fff001fec71 = t534;
    *(uint32_t*)0x7fff001fec70 = v12680;

    // 0x1411eff2a: sub eax, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1411eff2c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t536;
    *(uint8_t*)0x7fff001fee16 = t537;
    *(uint8_t*)0x7fff001fee15 = t538;
    *(uint8_t*)0x7fff001fee14 = t539;
    *(uint8_t*)0x7fff001fee13 = t540;
    *(uint8_t*)0x7fff001fee12 = t541;
    *(uint8_t*)0x7fff001fee11 = t542;
    *(uint64_t*)0x7fff001fee10 = v12698;

    // 0x1411eff37: mov qword ptr [rbp - 0x4c0], rax
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v12719;

    // 0x1411eff46: mov qword ptr [rbp - 0x4b0], r10
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v12739;

    // 0x1411eff5c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1968be75a40a7163;

    // 0x1411effa1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5d22f6fd733577b;

    // 0x1411effe4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa26107c9f109951b;

    // 0x1411f0001: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v12963;

    // 0x1411f001a: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v13006;

    // 0x1411f0031: mov qword ptr [rbp - 0x4c8], r14
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v13047;

    // 0x1411f006f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v13121;

    // 0x1411f008a: mov byte ptr [rbp - 0x88], bl
    *(uint8_t*)0x7fff001feda8 = 0x0;

    // 0x1411f0096: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1411f009f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f00a7: mov qword ptr [rbp - 0x5f0], rax
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v13224;

    // 0x1411f00d2: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1411f0109: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f0116: mov dword ptr [rbp - 0x128], edi
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1411f0122: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v13392;

    // 0x1411f0129: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0130: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v13426;

    // 0x1411f0176: mov byte ptr [rbp - 0x87], bl
    *(uint8_t*)0x7fff001feda9 = 0x0;

    // 0x1411f017f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f018a: mov qword ptr [rbp - 0x5c8], rax
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v13540;

    // 0x1411f01e2: mov byte ptr [rbp - 0x85], bl
    *(uint8_t*)0x7fff001fedab = 0x0;

    // 0x1411f01eb: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f01f6: mov qword ptr [rbp - 0x5a0], rax
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v13673;

    // 0x1411f0282: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf6dabfb126974f8f;

    // 0x1411f02cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x64c02ee4670038cd;

    // 0x1411f030f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd3461ebcc5849ef3;

    // 0x1411f031e: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1411f0354: cmp dl, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f037b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v14149;

    // 0x1411f0397: mov qword ptr [rbp - 0x510], rax
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v14203;

    // 0x1411f03ab: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f03b2: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14247;

    // 0x1411f03c0: mov dword ptr [rbp - 0x2c8], esi
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x1411f03c6: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f03ce: mov dword ptr [rbp - 0x2c4], eax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x1411f0412: mov byte ptr [rbp - 0x83], bl
    *(uint8_t*)0x7fff001fedad = 0x0;

    // 0x1411f041b: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0426: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x1411f0456: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v14478;

    // 0x1411f0479: mov byte ptr [rbp - 0x82], r10b
    *(uint8_t*)0x7fff001fedae = 0x0;

    // 0x1411f0487: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v14547;

    // 0x1411f0491: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0499: mov dword ptr [rbp - 0x2b0], eax
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1411f04db: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f04f5: mov qword ptr [rbp - 0x430], r10
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v14722;

    // 0x1411f04fc: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0504: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v14756;

    // 0x1411f055b: mov qword ptr [rbp - 0x508], r10
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v14862;

    // 0x1411f0562: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f056a: mov qword ptr [rbp - 0x500], rax
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v14896;

    // 0x1411f058b: mov dword ptr [rbp - 0x1a8], r12d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1411f05bf: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f05c5: mov dword ptr [rbp - 0x1a0], edi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1411f05d2: mov qword ptr [rbp - 0x570], r10
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v15042;

    // 0x1411f05d9: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f05e2: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v15076;

    // 0x1411f063e: mov qword ptr [rbp - 0x5e8], rcx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v15188;

    // 0x1411f0645: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0649: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f0657: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v15246;

    // 0x1411f06e5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3e76cb81953cc8b6;

    // 0x1411f06eb: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1411f070e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f073c: mov byte ptr [rbp - 0x80], r10b
    *(uint8_t*)0x7fff001fedb0 = 0x0;

    // 0x1411f0746: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v15548;

    // 0x1411f0753: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0765: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x1411f077e: mov dword ptr [rbp - 0xa0], r9d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1411f07c8: mov dword ptr [rbp - 0x100], r9d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1411f07d2: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x1411f07d8: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f07de: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f07f4: mov dword ptr [rbp - 0x2a0], ecx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x1411f0811: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v15846;

    // 0x1411f084e: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f0856: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v15951;

    // 0x1411f0861: mov dword ptr [rbp - 0x2c0], r8d
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x1411f0868: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0878: mov dword ptr [rbp - 0x2bc], ecx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x1411f08b2: mov qword ptr [rbp - 0x578], rcx
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v16101;

    // 0x1411f08b9: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f08ce: mov qword ptr [rbp - 0x560], rax
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v16144;

    // 0x1411f091c: mov qword ptr [rbp - 0x5d8], r8
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v16252;

    // 0x1411f0923: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f092a: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411f093d: mov qword ptr [rbp - 0x5d0], rax
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v16310;

    // 0x1411f096c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v16361;

    // 0x1411f0999: mov byte ptr [rbp - 0x7f], sil
    *(uint8_t*)0x7fff001fedb1 = 0x0;

    // 0x1411f09a0: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1411f09a6: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f09bc: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v16480;

    // 0x1411f09ff: mov byte ptr [rbp - 0x81], r8b
    *(uint8_t*)0x7fff001fedaf = 0x0;

    // 0x1411f0a09: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0a15: mov qword ptr [rbp - 0x4f8], rax
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v16600;

    // 0x1411f0aa0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2da9904d5cd70c83;

    // 0x1411f0af1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1a96c6b00746aed2;

    // 0x1411f0b36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70668e54ea4210dc;

    // 0x1411f0b7b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf9f90308bce1f628;

    // 0x1411f0bbb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x70bf48463bb5886e;

    // 0x1411f0c30: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t543;
    *(uint8_t*)0x7fff001fecd6 = t544;
    *(uint8_t*)0x7fff001fecd5 = t545;
    *(uint8_t*)0x7fff001fecd4 = t546;
    *(uint8_t*)0x7fff001fecd3 = t547;
    *(uint8_t*)0x7fff001fecd2 = t548;
    *(uint8_t*)0x7fff001fecd1 = t549;
    *(uint64_t*)0x7fff001fecd0 = v17213;

    // 0x1411f0c3e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t550;
    *(uint8_t*)0x7fff001fecde = t551;
    *(uint8_t*)0x7fff001fecdd = t552;
    *(uint8_t*)0x7fff001fecdc = t553;
    *(uint8_t*)0x7fff001fecdb = t554;
    *(uint8_t*)0x7fff001fecda = t555;
    *(uint8_t*)0x7fff001fecd9 = t556;
    *(uint64_t*)0x7fff001fecd8 = v17228;

    // 0x1411f0c48: mov qword ptr [rbp - 0x3a8], rsi
    *(uint8_t*)0x7fff001fea8f = t557;
    *(uint8_t*)0x7fff001fea8e = t558;
    *(uint8_t*)0x7fff001fea8d = t559;
    *(uint8_t*)0x7fff001fea8c = t560;
    *(uint8_t*)0x7fff001fea8b = t561;
    *(uint8_t*)0x7fff001fea8a = t562;
    *(uint8_t*)0x7fff001fea89 = t563;
    *(uint64_t*)0x7fff001fea88 = v17243;

    // 0x1411f0c52: mov qword ptr [rbp - 0x3a0], rdi
    *(uint8_t*)0x7fff001fea97 = t564;
    *(uint8_t*)0x7fff001fea96 = t565;
    *(uint8_t*)0x7fff001fea95 = t566;
    *(uint8_t*)0x7fff001fea94 = t567;
    *(uint8_t*)0x7fff001fea93 = t568;
    *(uint8_t*)0x7fff001fea92 = t569;
    *(uint8_t*)0x7fff001fea91 = t570;
    *(uint64_t*)0x7fff001fea90 = v17262;

    // 0x1411f0c60: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17283;

    // 0x1411f0c66: cmp al, byte ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0d4c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17573;

    // 0x1411f0d67: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v17611;

    // 0x1411f0d90: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0e57: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v17910;

    // 0x1411f0e75: mov qword ptr [rbp - 0x5b8], rax
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v17948;

    // 0x1411f0e93: mov qword ptr [rbp - 0x5b0], rdx
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v17986;

    // 0x1411f0ea3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18018;

    // 0x1411f0ec9: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f0f8d: mov qword ptr [rbp - 0x598], rcx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v18310;

    // 0x1411f0fab: mov qword ptr [rbp - 0x590], rdx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v18348;

    // 0x1411f0fc9: mov qword ptr [rbp - 0x580], rsi
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v18386;

    // 0x1411f0fdc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18420;

    // 0x1411f0ff3: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x1;
    *(uint32_t*)0x7fff001feb88 = 0x1;

    // 0x1411f0ffc: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18458;

    // 0x1411f1017: cmp al, byte ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f10df: mov qword ptr [rbp - 0x460], rcx
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v18734;

    // 0x1411f10fd: mov qword ptr [rbp - 0x458], rdx
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v18772;

    // 0x1411f111b: mov qword ptr [rbp - 0x450], rsi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v18810;

    // 0x1411f112e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18844;

    // 0x1411f114f: cmp al, byte ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f1217: mov qword ptr [rbp - 0x550], rcx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v19127;

    // 0x1411f1235: mov qword ptr [rbp - 0x548], rdx
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v19165;

    // 0x1411f1253: mov qword ptr [rbp - 0x540], rsi
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v19203;

    // 0x1411f1266: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19237;

    // 0x1411f128d: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1411f12b3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19304;

    // 0x1411f12c0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19325;

    // 0x1411f12d0: mov dword ptr [rbp - 0x294], ecx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x1411f12d8: mov dword ptr [rbp - 0x298], edx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x1411f12f8: cmp cl, byte ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f13a2: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v19606;

    // 0x1411f13c3: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v19646;

    // 0x1411f1407: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v19728;

    // 0x1411f141a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19762;

    // 0x1411f1431: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19792;

    // 0x1411f1443: cmp cl, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f1530: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20107;

    // 0x1411f154e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20145;

    // 0x1411f1572: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f161e: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v20406;

    // 0x1411f1662: mov qword ptr [rbp - 0x528], rax
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v20488;

    // 0x1411f1680: mov qword ptr [rbp - 0x518], rcx
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v20526;

    // 0x1411f1690: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20558;

    // 0x1411f16b5: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411f1761: mov qword ptr [rbp - 0x4e8], rax
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v20814;

    // 0x1411f17a5: mov qword ptr [rbp - 0x4e0], rax
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v20896;

    // 0x1411f17c3: mov qword ptr [rbp - 0x4d8], rcx
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v20934;

    // 0x1411f17d3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20966;

    // 0x1411f17f9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20990;

    // 0x1411f1846: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xa8;
    *(uint8_t*)0x7fff001fedf6 = 0x51;
    *(uint8_t*)0x7fff001fedf5 = 0xc7;
    *(uint8_t*)0x7fff001fedf4 = 0x6b;
    *(uint8_t*)0x7fff001fedf3 = 0x1b;
    *(uint8_t*)0x7fff001fedf2 = 0x4c;
    *(uint8_t*)0x7fff001fedf1 = 0xca;
    *(uint64_t*)0x7fff001fedf0 = v21103;

    // 0x1411f1891: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v21184;

    // 0x1411f189f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x1c;
    *(uint8_t*)0x7fff001fee1e = 0x8d;
    *(uint8_t*)0x7fff001fee1d = 0x69;
    *(uint8_t*)0x7fff001fee1c = 0x56;
    *(uint8_t*)0x7fff001fee1b = 0x26;
    *(uint8_t*)0x7fff001fee1a = 0x6b;
    *(uint8_t*)0x7fff001fee19 = 0xe8;
    *(uint64_t*)0x7fff001fee18 = v21211;

    // 0x1411f18e6: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v21290;

    // 0x1411f1930: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21314;

    // 0x1411f1961: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = 0x8;
    *(uint8_t*)0x7fff001fec5e = 0x70;
    *(uint8_t*)0x7fff001fec5d = 0x35;
    *(uint8_t*)0x7fff001fec5c = 0x12;
    *(uint8_t*)0x7fff001fec5b = 0x9e;
    *(uint8_t*)0x7fff001fec5a = 0xa3;
    *(uint8_t*)0x7fff001fec59 = 0x58;
    *(uint64_t*)0x7fff001fec58 = v21427;

    // 0x1411f1978: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v21462;

    // 0x1411f199a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21486;

    // 0x1411f19f1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x51;
    *(uint8_t*)0x7fff001fed96 = 0xeb;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0x4;
    *(uint8_t*)0x7fff001fed93 = 0xb8;
    *(uint8_t*)0x7fff001fed92 = 0xac;
    *(uint8_t*)0x7fff001fed91 = 0x83;
    *(uint64_t*)0x7fff001fed90 = v21612;

    // 0x1411f1a08: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v21636;

    // 0x1411f1a40: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21692;

    // 0x1411f1a94: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xd8;
    *(uint8_t*)0x7fff001fedfe = 0x5a;
    *(uint8_t*)0x7fff001fedfd = 0x19;
    *(uint8_t*)0x7fff001fedfc = 0x3a;
    *(uint8_t*)0x7fff001fedfb = 0xe0;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0xc2;
    *(uint64_t*)0x7fff001fedf8 = v21816;

    // 0x1411f1ad1: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v21882;

    // 0x1411f1b18: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v21964;

    // 0x1411f1b37: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v22004;

    // 0x1411f1b6b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22056;

    // 0x1411f1bc2: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xd0;
    *(uint8_t*)0x7fff001fed66 = 0xc4;
    *(uint8_t*)0x7fff001fed65 = 0xed;
    *(uint8_t*)0x7fff001fed64 = 0xa4;
    *(uint8_t*)0x7fff001fed63 = 0xf6;
    *(uint8_t*)0x7fff001fed62 = 0xb1;
    *(uint8_t*)0x7fff001fed61 = 0x65;
    *(uint64_t*)0x7fff001fed60 = v22180;

    // 0x1411f1bd9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22204;

    // 0x1411f1cbc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22448;

    // 0x1411f1ce2: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v22512;

    // 0x1411f1d16: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x4c;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0x1d;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0xc4;
    *(uint8_t*)0x7fff001fed82 = 0x98;
    *(uint8_t*)0x7fff001fed81 = 0xd6;
    *(uint64_t*)0x7fff001fed80 = v22579;
```
