# Devirtualized pseudocode — chain driver_14040566d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040566d` |
| seed | `0x95584b72f93a7206` |
| insns_emulated | `4000` |
| expected_insns | `2635` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86282d3551faa11e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2378 |
| raw mem_writes | 4768 |
| stmts after lifting | 4690 |
| constant-only writes before fold | 3123 |
| constant-only writes after fold  | 3123 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 2284 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.81 |

## Final register state (meta.final_regs)

```
   rax = 0x86282d3551fa9736
   rcx = 0xd7345f861de970e8
   rdx = 0x1ddac2d9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x86282d3551faa120
```

## CSE common sub-expressions

```
    t1 = (v3110 * v2807)
    t2 = (v3103 + v3172)
    t3 = (v3182 * v2807)
    t4 = (v3184 + v2782)
    t5 = (v3188 + 0xfffffffffffffdc8)
    t6 = (v3196 - v3174)
    t7 = (v3212 + v3204)
    t8 = (v3174 + v3123)
    t9 = (v3237 + v3233)
   t10 = zext<?>(v3266)
   t11 = zext<?>(v3269)
   t12 = zext<?>(v3286)
   t13 = zext<?>(v3289)
   t14 = zext<?>(v3297)
   t15 = zext<?>(v3300)
   t16 = (v3308 >> 0x18)
   t17 = zext<?>(v3317)
   t18 = zext<?>(v3320)
   t19 = (v3328 >> 0x18)
   t20 = zext<?>(v3350)
   t21 = zext<?>(v3364)
   t22 = concat(0x0, (((~(v3390) & ~(v3394)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3398)
   t24 = zext<?>(v3401)
   t25 = (v3402 << 0x18)
   t26 = (v3301 | v3412)
   t27 = zext<?>(v3426)
   t28 = (v3284 >> 0x30)
   t29 = (v3441 >> 0x30)
   t30 = zext<?>(v3461)
   t31 = concat(0x0, (((~(v3479) & ~(v3483)) == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v3499 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3503)
   t34 = zext<?>(v3511)
   t35 = zext<?>(v3519)
   t36 = (v3520 << 0x30)
   t37 = (v3419 & v3535)
   t38 = (v3537 | v3528)
   t39 = (v2884 - v3544)
   t40 = concat(extract<63:8>(v5876), 0x0)
   t41 = zext<?>(v5889)
   t42 = concat(extract<63:8>(v5890), extract<7:0>((v5867 + v5878)))
   t43 = concat(extract<63:8>(v5892), (extract<7:0>((v5867 + v5878)) & 0x1f))
   t44 = concat(0x80df71, (0x3 + zext<?>(v5943)))
   t45 = concat(extract<63:8>(v5890), (extract<7:0>((v5867 + v5878)) & 0x1f))
   t46 = concat(0x80df71, ((0x3 + zext<?>(v5943)) << 0x5))
   t47 = concat(0x80df71, (((0x3 + zext<?>(v5943)) << 0x5) | (extract<7:0>((v5867 + v5878)) & 0x1f)))
   t48 = (v6007 ^ v6005)
   t49 = (v6009 * v6005)
   t50 = (v6020 >> 0x3c)
   t51 = (v6029 >> 0x20)
   t52 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
   t53 = (v6038 ^ v6016)
   t54 = (v6054 ^ v6052)
   t55 = (v6058 * v6052)
   t56 = (v6069 >> 0x3c)
   t57 = (v6078 >> 0x20)
   t58 = (v6080 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
   t59 = (v6045 * v6005)
   t60 = (v6087 ^ v6065)
   t61 = (v6098 * v6052)
   t62 = (v6113 ^ v6111)
   t63 = (v6115 * v6111)
   t64 = (v6126 >> 0x3c)
   t65 = (v6135 >> 0x20)
   t66 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t67 = (v6144 ^ v6122)
   t68 = (v6151 * v6111)
   t69 = (v6158 ^ v6094)
   t70 = (v6169 ^ v6162)
   t71 = (v6180 ^ v6178)
   t72 = (v6193 * v6178)
   t73 = (v6204 >> 0x3c)
   t74 = (v6213 >> 0x20)
   t75 = (v6215 >> (zext<64>(extract<7:0>(v6206)) & 0x3f))
   t76 = (v6222 ^ v6200)
   t77 = (v6229 * v6178)
   t78 = (v6236 ^ v6094)
   t79 = (v6247 ^ v6240)
   t80 = (v6109 ^ v6094)
   t81 = (v6274 + v6256)
   t82 = (v6249 | v6171)
   t83 = concat(0x0, ((v6296 == 1) ? 0x1 : 0x0))
   t84 = (v6302 ^ v6300)
   t85 = (v6304 * v6300)
   t86 = (v6315 >> 0x3c)
   t87 = (v6324 >> 0x20)
   t88 = (v6326 >> (zext<64>(extract<7:0>(v6317)) & 0x3f))
   t89 = (v6333 ^ v6311)
   t90 = (v6340 * v6300)
   t91 = (v6347 ^ v6094)
   t92 = concat(0x0, ((v6366 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6372)
   t94 = (v6276 * v6373)
   t95 = (v6417 - v6391)
   t96 = (v6427 + v6391)
   t97 = (v6782 - v6431)
   t98 = (v6832 + v6784)
   t99 = (v7738 - v7736)
  t100 = -(v7736)
  t101 = (v7876 - v6431)
  t102 = (v7886 - v7769)
  t103 = (v7902 + v7894)
  t104 = (v7748 - v7916)
  t105 = (v7941 ^ v7937)
  t106 = (v7943 * v7937)
  t107 = (v7954 >> 0x3c)
  t108 = (v7963 >> 0x20)
  t109 = (v7965 >> (zext<64>(extract<7:0>(v7956)) & 0x3f))
  t110 = (v7979 + v7929)
  t111 = (v7972 ^ v7950)
  t112 = (v7989 * v7937)
  t113 = (v8002 ^ v8000)
  t114 = (v8004 * v8000)
  t115 = (v8015 >> 0x3c)
  t116 = (v8024 >> 0x20)
  t117 = (v8026 >> (zext<64>(extract<7:0>(v8017)) & 0x3f))
  t118 = (v8033 ^ v8011)
  t119 = (v8040 * v8000)
  t120 = (v8047 ^ v7996)
  t121 = (v8058 ^ v8051)
  t122 = (v8069 ^ v8067)
  t123 = (v8071 * v8067)
  t124 = (v8082 >> 0x3c)
  t125 = (v8091 >> 0x20)
  t126 = (v8093 >> (zext<64>(extract<7:0>(v8084)) & 0x3f))
  t127 = (v8100 ^ v8078)
  t128 = (v8107 * v8067)
  t129 = (v8114 ^ v7996)
  t130 = (v8127 ^ v8125)
  t131 = (v8129 * v8125)
  t132 = (v8140 >> 0x3c)
  t133 = (v8149 >> 0x20)
  t134 = (v8151 >> (zext<64>(extract<7:0>(v8142)) & 0x3f))
  t135 = (v8165 ^ v8118)
  t136 = (v8167 | v8060)
  t137 = (v8158 ^ v8136)
  t138 = (v8181 * v8125)
  t139 = (v8188 ^ v7996)
  t140 = (v8199 ^ v8192)
  t141 = (v8201 | v8174)
  t142 = concat(0x0, ((v8243 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v8249)
  t144 = (v8261 ^ v8259)
  t145 = (v8263 * v8259)
  t146 = (v8274 >> 0x3c)
  t147 = (v8283 >> 0x20)
  t148 = (v8285 >> (zext<64>(extract<7:0>(v8276)) & 0x3f))
  t149 = (v8292 ^ v8270)
  t150 = (v8299 * v8259)
  t151 = (v8306 ^ v7996)
  t152 = (v8328 - v6431)
  t153 = (v8338 - v7769)
  t154 = (v8354 - v8221)
  t155 = (v8370 + v8362)
  t156 = (v6431 + v5658)
  t157 = (v8388 + v7916)
  t158 = (v8396 + v8221)
  t159 = (v8372 * v8257)
  t160 = (v8404 + v8425)
  t161 = (v8448 * v8450)
  t162 = (v8450 - v7939)
  t163 = (v8452 - v7939)
  t164 = (v8472 | v6399)
  t165 = (v8481 * v8456)
  t166 = (v8496 + v7939)
  t167 = (v8464 - v8496)
  t168 = (v8456 - v8516)
  t169 = (v8516 + v8564)
  t170 = (v8524 + v8564)
  t171 = (v8412 | v8225)
  t172 = -(v8568)
  t173 = (v8602 * v8584)
  t174 = (v8576 + v8610)
  t175 = (v8644 - v8635)
  t176 = (v8646 + v8654)
  t177 = (v8656 * v8483)
  t178 = (v8662 * v8642)
  t179 = (v8635 + v8658)
  t180 = (v8664 - v8668)
  t181 = (v8670 + v8654)
  t182 = (v8642 * v8690)
  t183 = (v8692 + v8696)
  t184 = (v8704 - v8635)
  t185 = (v8712 - v8658)
  t186 = (v8646 + v8696)
  t187 = (v8728 - v8658)
  t188 = (v8736 - v8744)
  t189 = zext<?>(v8775)
  t190 = zext<?>(v8778)
  t191 = zext<?>(v8786)
  t192 = zext<?>(v8789)
  t193 = zext<?>(v8797)
  t194 = zext<?>(v8806)
  t195 = zext<?>(v8809)
  t196 = zext<?>(v8817)
  t197 = zext<?>(v8826)
  t198 = zext<?>(v8829)
  t199 = zext<?>(v8838)
  t200 = (v8846 >> 0x1b)
  t201 = zext<?>(v8855)
  t202 = zext<?>(v8858)
  t203 = (v8866 >> 0x1a)
  t204 = zext<?>(v8875)
  t205 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8908)
  t207 = zext<?>(v8919)
  t208 = zext<?>(v8928)
  t209 = (v8929 << 0x1b)
  t210 = (v8839 | v8939)
  t211 = zext<?>(v8953)
  t212 = zext<?>(v8961)
  t213 = (v8969 >> 0x36)
  t214 = (v8773 >> 0x35)
  t215 = zext<?>(v8985)
  t216 = zext<?>(v8993)
  t217 = zext<?>(v9002)
  t218 = concat(0x0, ((v9023 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v9027)
  t220 = concat(0x0, (((~(v9044) & ~(v9048)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9062)
  t222 = zext<?>(v9070)
  t223 = zext<?>(v9092)
  t224 = concat(extract<63:16>(v8971), (extract<15:0>(v8971) + zext<?>(v9081)))
  t225 = zext<?>(v9103)
  t226 = (v9112 & v8946)
  t227 = zext<?>(v9121)
  t228 = (v9122 << 0x36)
  t229 = (v9114 | v9130)
  t230 = (v8696 + v9137)
  t231 = (v9137 * v9146)
  t232 = (v9148 + v8696)
  t233 = (v9144 - v8668)
  t234 = (v9152 - v8668)
  t235 = (v9160 - v9184)
  t236 = (v9168 - v9184)
  t237 = (v9176 + v9184)
  t238 = (v9218 - v9234)
  t239 = (v9226 + v9234)
  t240 = (v9254 + v9246)
  t241 = (v9238 * v8257)
  t242 = (v9256 + v9264)
  t243 = (v9289 - v9287)
  t244 = (v9299 | v8584)
  t245 = (v9319 | v9301)
  t246 = (v9328 * v9291)
  t247 = zext<?>(v9354)
  t248 = zext<?>(v9365)
  t249 = zext<?>(v9373)
  t250 = zext<?>(v9384)
  t251 = (v9335 + v9287)
  t252 = zext<?>(v9453)
  t253 = zext<?>(v9461)
  t254 = zext<?>(v9479)
  t255 = zext<?>(v9496)
  t256 = (v9497 << 0x18)
  t257 = (v9462 | v9505)
  t258 = (v9512 & v9530)
  t259 = (v9588 * v9539)
  t260 = zext<?>(v14846)
  t261 = zext<?>(v14855)
  t262 = zext<?>(v14864)
  t263 = zext<?>(v14874)
  t264 = zext<?>(v14885)
  t265 = zext<?>(v14914)
  t266 = zext<?>(v14922)
  t267 = concat(0x0, (((~(v14939) & ~(v14943)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v15127)
  t269 = zext<?>(v15146)
  t270 = (v15155 << 0x18)
  t271 = (v14923 | v15157)
  t272 = concat(0x0, ((v15183 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v15187)
  t274 = concat(extract<63:16>(v15188), (extract<15:0>(v15187) - zext<?>(v15197)))
  t275 = zext<?>(v15212)
  t276 = (v15213 << 0x30)
  t277 = (v15164 & v15222)
  t278 = (v15224 | v15215)
  t279 = (v15238 * v15231)
  t280 = (v15240 - v15244)
  t281 = -(v15266)
  t282 = (v15274 * v9301)
  t283 = (v15282 + v15258)
  t284 = (v15582 * v15590)
  t285 = (v15592 + v15574)
  t286 = (v15658 | v7317)
  t287 = (v15665 | v15644)
  t288 = (v15734 - v15738)
  t289 = (v15752 * v15738)
  t290 = (v15772 + v15738)
  t291 = -(v15772)
  t292 = (v15758 - v15768)
  t293 = (v15789 + v15799)
  t294 = (v15803 - v15799)
  t295 = (v15819 * v8257)
  t296 = (v15827 + v15811)
  t297 = (v15839 - v15738)
  t298 = (v15849 * v15841)
  t299 = (v15738 + v15851)
  t300 = (v15841 - v15851)
  t301 = (v15890 + v15863)
  t302 = (v15855 + v15900)
  t303 = zext<?>(v15914)
  t304 = zext<?>(v15919)
  t305 = concat(0x0, (((~(v15945) & ~(v15949)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v15953)
  t307 = zext<?>(v15964)
  t308 = zext<?>(v15973)
  t309 = (v15965 << 0x18)
  t310 = (v15920 | v15983)
  t311 = zext<?>(v16004)
  t312 = (0xade4b + (v16028 + v16030))
  t313 = concat(0x0, (((~(v16022) & ~(v16026)) == 1) ? 0x1 : 0x0))
  t314 = concat(0x0, ((v16157 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v16161)
  t316 = zext<?>(v16169)
  t317 = zext<?>(v16177)
  t318 = (v15990 & v16186)
  t319 = (v16178 << 0x30)
  t320 = (v16188 | v16195)
  t321 = (v16209 * v16202)
  t322 = (v16211 - v15904)
  t323 = (v15863 - v16229)
  t324 = (v16249 - v15904)
  t325 = (v16251 - v16245)
  t326 = (v16267 * v8584)
  t327 = (v16279 + v16245)
  t328 = (v16287 + v16275)
  t329 = (v16332 + v16316)
  t330 = (v16382 + v8310)
  t331 = (v16408 - v16418)
  t332 = (v16462 + v16454)
  t333 = (v16464 * v16490)
  t334 = (v16482 + v16492)
  t335 = (v16515 - v16334)
  t336 = (v16525 + v16334)
  t337 = (v16590 * v16592)
  t338 = (v16598 * v16592)
  t339 = (v16604 + v16600)
  t340 = (v16600 - v16614)
  t341 = (v16626 + v16618)
  t342 = (v16640 + v16648)
  t343 = (v16640 - v16652)
  t344 = (v16664 + v16656)
  t345 = (v16686 + v16678)
  t346 = (v16678 - v16696)
  t347 = (v16700 + v16648)
  t348 = (v16708 * v16490)
  t349 = (v16594 + v2794)
  t350 = (v16720 + v16614)
  t351 = (v16736 + v16652)
  t352 = (v16752 + v16696)
  t353 = (v16760 + v16716)
  t354 = (v16776 + v16768)
  t355 = (v16778 + v16032)
  t356 = (v16828 * v17017)
  t357 = (v17023 >> 0x20)
  t358 = (v17032 >> 0x3c)
  t359 = (v17025 >> (zext<64>(extract<7:0>(v17034)) & 0x3f))
  t360 = (v17041 ^ v17019)
  t361 = (v17059 * v17017)
  t362 = (v17066 ^ v17004)
  t363 = (v17077 * v17070)
  t364 = (v17083 ^ v17004)
  t365 = (v17085 ^ v17079)
  t366 = zext<?>(v17099)
  t367 = zext<?>(v17104)
  t368 = (v17112 * v17070)
  t369 = (v17118 - v17114)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2050)
  t378 = extract<55:48>(v2050)
  t379 = extract<47:40>(v2050)
  t380 = extract<39:32>(v2050)
  t381 = extract<31:24>(v2050)
  t382 = extract<23:16>(v2050)
  t383 = extract<15:8>(v2050)
  t384 = extract<63:56>(v2054)
  t385 = extract<55:48>(v2054)
  t386 = extract<47:40>(v2054)
  t387 = extract<39:32>(v2054)
  t388 = extract<31:24>(v2054)
  t389 = extract<23:16>(v2054)
  t390 = extract<15:8>(v2054)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2051)
  t406 = extract<55:48>(v2051)
  t407 = extract<47:40>(v2051)
  t408 = extract<39:32>(v2051)
  t409 = extract<31:24>(v2051)
  t410 = extract<23:16>(v2051)
  t411 = extract<15:8>(v2051)
  t412 = extract<63:56>(v2053)
  t413 = extract<55:48>(v2053)
  t414 = extract<47:40>(v2053)
  t415 = extract<39:32>(v2053)
  t416 = extract<31:24>(v2053)
  t417 = extract<23:16>(v2053)
  t418 = extract<15:8>(v2053)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2403)
  t434 = extract<55:48>(v2403)
  t435 = extract<47:40>(v2403)
  t436 = extract<39:32>(v2403)
  t437 = extract<31:24>(v2403)
  t438 = extract<23:16>(v2403)
  t439 = extract<15:8>(v2403)
  t440 = extract<63:56>(v2059)
  t441 = extract<55:48>(v2059)
  t442 = extract<47:40>(v2059)
  t443 = extract<39:32>(v2059)
  t444 = extract<31:24>(v2059)
  t445 = extract<23:16>(v2059)
  t446 = extract<15:8>(v2059)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2807)
  t455 = extract<55:48>(v2807)
  t456 = extract<47:40>(v2807)
  t457 = extract<39:32>(v2807)
  t458 = extract<31:24>(v2807)
  t459 = extract<23:16>(v2807)
  t460 = extract<15:8>(v2807)
  t461 = extract<63:56>(v3245)
  t462 = extract<55:48>(v3245)
  t463 = extract<47:40>(v3245)
  t464 = extract<39:32>(v3245)
  t465 = extract<31:24>(v3245)
  t466 = extract<23:16>(v3245)
  t467 = extract<15:8>(v3245)
  t468 = extract<31:0>(v3123)
  t469 = (v3266 & 0xffffff)
  t470 = extract<31:24>(v3269)
  t471 = extract<23:16>(v3269)
  t472 = extract<15:8>(v3269)
  t473 = extract<7:0>(v3269)
  t474 = extract<31:0>(v3284)
  t475 = (v3286 & 0xffffff)
  t476 = extract<31:0>((v3123 + v3284))
  t477 = (v3297 & 0xffffff)
  t478 = extract<31:0>(v3310)
  t479 = (v3317 & 0xffffff)
  t480 = extract<63:56>(v3123)
  t481 = extract<55:48>(v3123)
  t482 = extract<47:40>(v3123)
  t483 = extract<39:32>(v3123)
  t484 = extract<31:24>(v3123)
  t485 = extract<23:16>(v3123)
  t486 = extract<15:8>(v3123)
  t487 = extract<31:0>(v3343)
  t488 = extract<63:56>(v3343)
  t489 = extract<55:48>(v3343)
  t490 = extract<47:40>(v3343)
  t491 = extract<39:32>(v3343)
  t492 = extract<31:24>(v3343)
  t493 = extract<23:16>(v3343)
  t494 = extract<15:8>(v3343)
  t495 = (v3350 & 0xffffff)
  t496 = extract<31:24>(v3364)
  t497 = extract<23:16>(v3364)
  t498 = extract<15:8>(v3364)
  t499 = extract<7:0>(v3364)
  t500 = (v3289 - v3300)
  t501 = extract<31:0>((v3396 + v3343))
  t502 = (extract<31:0>(v3310) + v3398)
  t503 = (v3401 & 0xffffff)
  t504 = extract<63:56>(v3443)
  t505 = extract<55:48>(v3443)
  t506 = extract<47:40>(v3443)
  t507 = extract<39:32>(v3443)
  t508 = extract<31:24>(v3443)
  t509 = extract<23:16>(v3443)
  t510 = extract<15:8>(v3443)
  t511 = (extract<31:0>(v3434) + extract<31:0>(v3443))
  t512 = (v3320 - v3426)
  t513 = (v3398 & 0xffffff)
  t514 = (extract<31:0>(v3501) & extract<31:0>(v3396))
  t515 = (v3503 | extract<31:0>(v3485))
  t516 = (v3511 + v3461)
  t517 = extract<63:56>(v3544)
  t518 = extract<55:48>(v3544)
  t519 = extract<47:40>(v3544)
  t520 = extract<39:32>(v3544)
  t521 = extract<31:24>(v3544)
  t522 = extract<23:16>(v3544)
  t523 = extract<15:8>(v3544)
  t524 = extract<63:56>(v3570)
  t525 = extract<55:48>(v3570)
  t526 = extract<47:40>(v3570)
  t527 = extract<39:32>(v3570)
  t528 = extract<31:24>(v3570)
  t529 = extract<23:16>(v3570)
  t530 = extract<15:8>(v3570)
  t531 = extract<63:56>(v5671)
  t532 = extract<55:48>(v5671)
  t533 = extract<47:40>(v5671)
  t534 = extract<39:32>(v5671)
  t535 = extract<31:24>(v5671)
  t536 = extract<23:16>(v5671)
  t537 = extract<15:8>(v5671)
  t538 = extract<63:56>(v5684)
  t539 = extract<55:48>(v5684)
  t540 = extract<47:40>(v5684)
  t541 = extract<39:32>(v5684)
  t542 = extract<31:24>(v5684)
  t543 = extract<23:16>(v5684)
  t544 = extract<15:8>(v5684)
  t545 = extract<63:56>(v5699)
  t546 = extract<55:48>(v5699)
  t547 = extract<47:40>(v5699)
  t548 = extract<39:32>(v5699)
  t549 = extract<31:24>(v5699)
  t550 = extract<23:16>(v5699)
  t551 = extract<15:8>(v5699)
  t552 = extract<63:56>(v5712)
  t553 = extract<55:48>(v5712)
  t554 = extract<47:40>(v5712)
  t555 = extract<39:32>(v5712)
  t556 = extract<31:24>(v5712)
  t557 = extract<23:16>(v5712)
  t558 = extract<15:8>(v5712)
  t559 = extract<63:56>(v5725)
  t560 = extract<55:48>(v5725)
  t561 = extract<47:40>(v5725)
  t562 = extract<39:32>(v5725)
  t563 = extract<31:24>(v5725)
  t564 = extract<23:16>(v5725)
  t565 = extract<15:8>(v5725)
  t566 = extract<63:56>(v5751)
  t567 = extract<55:48>(v5751)
  t568 = extract<47:40>(v5751)
  t569 = extract<39:32>(v5751)
  t570 = extract<31:24>(v5751)
  t571 = extract<23:16>(v5751)
  t572 = extract<15:8>(v5751)
  t573 = extract<31:0>((v5867 + v5878))
  t574 = (extract<7:0>((v5867 + v5878)) & 0x1f)
  t575 = extract<63:56>(v6056)
  t576 = extract<55:48>(v6056)
  t577 = extract<47:40>(v6056)
  t578 = extract<39:32>(v6056)
  t579 = extract<31:24>(v6056)
  t580 = extract<23:16>(v6056)
  t581 = extract<15:8>(v6056)
  t582 = extract<63:56>(v6256)
  t583 = extract<55:48>(v6256)
  t584 = extract<47:40>(v6256)
  t585 = extract<39:32>(v6256)
  t586 = extract<31:24>(v6256)
  t587 = extract<23:16>(v6256)
  t588 = extract<15:8>(v6256)
  t589 = (v6351 - v6358)
  t590 = (extract<31:0>(v6370) & extract<31:0>(v6298))
  t591 = extract<63:56>(v6373)
  t592 = extract<55:48>(v6373)
  t593 = extract<47:40>(v6373)
  t594 = extract<39:32>(v6373)
  t595 = extract<31:24>(v6372)
  t596 = extract<23:16>(v6372)
  t597 = extract<15:8>(v6372)
  t598 = extract<63:56>(v7916)
  t599 = extract<55:48>(v7916)
  t600 = extract<47:40>(v7916)
  t601 = extract<39:32>(v7916)
  t602 = extract<31:24>(v7916)
  t603 = extract<23:16>(v7916)
  t604 = extract<15:8>(v7916)
  t605 = (extract<31:0>(v8247) & 0x1)
  t606 = extract<63:56>(v8310)
  t607 = extract<55:48>(v8310)
  t608 = extract<47:40>(v8310)
  t609 = extract<39:32>(v8310)
  t610 = extract<31:24>(v8310)
  t611 = extract<23:16>(v8310)
  t612 = extract<15:8>(v8310)
  t613 = extract<63:56>(v8257)
  t614 = extract<55:48>(v8257)
  t615 = extract<47:40>(v8257)
  t616 = extract<39:32>(v8257)
  t617 = extract<31:24>(v8249)
  t618 = extract<23:16>(v8249)
  t619 = extract<15:8>(v8249)
  t620 = extract<63:56>(v8429)
  t621 = extract<55:48>(v8429)
  t622 = extract<47:40>(v8429)
  t623 = extract<39:32>(v8429)
  t624 = extract<31:24>(v8429)
  t625 = extract<23:16>(v8429)
  t626 = extract<15:8>(v8429)
  t627 = extract<63:56>(v8474)
  t628 = extract<55:48>(v8474)
  t629 = extract<47:40>(v8474)
  t630 = extract<39:32>(v8474)
  t631 = extract<31:24>(v8474)
  t632 = extract<23:16>(v8474)
  t633 = extract<15:8>(v8474)
  t634 = extract<63:56>(v8584)
  t635 = extract<55:48>(v8584)
  t636 = extract<47:40>(v8584)
  t637 = extract<39:32>(v8584)
  t638 = extract<31:24>(v8584)
  t639 = extract<23:16>(v8584)
  t640 = extract<15:8>(v8584)
  t641 = extract<63:56>(v8614)
  t642 = extract<55:48>(v8614)
  t643 = extract<47:40>(v8614)
  t644 = extract<39:32>(v8614)
  t645 = extract<31:24>(v8614)
  t646 = extract<23:16>(v8614)
  t647 = extract<15:8>(v8614)
  t648 = extract<63:56>(v8744)
  t649 = extract<55:48>(v8744)
  t650 = extract<47:40>(v8744)
  t651 = extract<39:32>(v8744)
  t652 = extract<31:24>(v8744)
  t653 = extract<23:16>(v8744)
  t654 = extract<15:8>(v8744)
  t655 = extract<31:0>(v8773)
  t656 = (v8775 & 0x7ffffff)
  t657 = (v8786 & 0x2f17abe)
  t658 = (v8789 + v8789)
  t659 = extract<31:0>((0x6f17abe + v8773))
  t660 = (v8806 & 0x7ffffff)
  t661 = -(v8797)
  t662 = extract<31:0>((v8773 + v8818))
  t663 = (v8826 + 0x6f17abe)
  t664 = (v8829 & 0x7ffffff)
  t665 = extract<31:0>(v8848)
  t666 = (v8855 & 0x7ffffff)
  t667 = (extract<31:0>(v8868) & 0x37f4243)
  t668 = (v8838 - v8809)
  t669 = (v8809 - v8778)
  t670 = ((extract<31:0>(v8848) + 0x5bfa121) + zext<?>(v8902))
  t671 = (v8908 - v8875)
  t672 = (v8919 - extract<31:0>(v8898))
  t673 = (v8928 & 0x7ffffff)
  t674 = (v8908 & 0x7ffffff)
  t675 = (extract<31:0>(v8978) & 0x16f)
  t676 = (v8875 + extract<31:0>(v8898))
  t677 = -(v8993)
  t678 = (v9002 & 0x7ffffff)
  t679 = (extract<31:0>(v9025) & extract<31:0>(v8898))
  t680 = (v8953 - v8961)
  t681 = (((0x3 + zext<?>(v5943)) << 0x5) | (extract<7:0>((v5867 + v5878)) & 0x1f))
  t682 = (extract<31:0>(v9050) | v9027)
  t683 = (v9062 + v8985)
  t684 = (v8961 - v8858)
  t685 = zext<?>(v9091)
  t686 = (extract<31:0>(v9095) - v9070)
  t687 = (v9103 + 0x2b7)
  t688 = extract<63:56>(v9268)
  t689 = extract<55:48>(v9268)
  t690 = extract<47:40>(v9268)
  t691 = extract<39:32>(v9268)
  t692 = extract<31:24>(v9268)
  t693 = extract<23:16>(v9268)
  t694 = extract<15:8>(v9268)
  t695 = extract<63:56>(v9301)
  t696 = extract<55:48>(v9301)
  t697 = extract<47:40>(v9301)
  t698 = extract<39:32>(v9301)
  t699 = extract<31:24>(v9301)
  t700 = extract<23:16>(v9301)
  t701 = extract<15:8>(v9301)
  t702 = extract<63:56>(v9093)
  t703 = extract<55:48>(v9093)
  t704 = extract<47:40>(v9093)
  t705 = extract<39:32>(v9093)
  t706 = extract<31:24>(v9092)
  t707 = extract<23:16>(v9092)
  t708 = extract<15:8>(v9092)
  t709 = (0xdf7160 + v9092)
  t710 = (0xf0df7160 & v9092)
  t711 = (v9365 + v9365)
  t712 = (v9354 - v9373)
  t713 = extract<63:56>(v9425)
  t714 = extract<55:48>(v9425)
  t715 = extract<47:40>(v9425)
  t716 = extract<39:32>(v9425)
  t717 = extract<31:24>(v9425)
  t718 = extract<23:16>(v9425)
  t719 = extract<15:8>(v9425)
  t720 = (v9354 & 0xffffff)
  t721 = (v9384 & 0xffffff)
  t722 = (v9453 - 0xdf7160)
  t723 = (0x80 + zext<?>(v9471))
  t724 = (v9453 - v9461)
  t725 = (v9479 - zext<?>(v9490))
  t726 = extract<63:56>(v9853)
  t727 = extract<55:48>(v9853)
  t728 = extract<47:40>(v9853)
  t729 = extract<39:32>(v9853)
  t730 = extract<31:24>(v9853)
  t731 = extract<23:16>(v9853)
  t732 = extract<15:8>(v9853)
  t733 = extract<63:56>(v9868)
  t734 = extract<55:48>(v9868)
  t735 = extract<47:40>(v9868)
  t736 = extract<39:32>(v9868)
  t737 = extract<31:24>(v9868)
  t738 = extract<23:16>(v9868)
  t739 = extract<15:8>(v9868)
  t740 = (0x7869 + v9092)
  t741 = (v14846 + 0x69178000)
  t742 = (0x6917f869 & v9092)
  t743 = (v14864 + v14864)
  t744 = (v14855 - v14874)
  t745 = (v14855 & 0xffffff)
  t746 = (v14885 & 0xffffff)
  t747 = (v9092 - v14914)
  t748 = (0x69 + extract<31:0>(v14945))
  t749 = (v14914 - v14922)
  t750 = (v15127 - zext<?>(v15138))
  t751 = (extract<31:0>(v15185) & extract<31:0>(v14945))
  t752 = (v15127 - v15146)
  t753 = (extract<15:0>(v15187) - zext<?>(v15197))
  t754 = zext<?>(v15211)
  t755 = extract<63:56>(v15596)
  t756 = extract<55:48>(v15596)
  t757 = extract<47:40>(v15596)
  t758 = extract<39:32>(v15596)
  t759 = extract<31:24>(v15596)
  t760 = extract<23:16>(v15596)
  t761 = extract<15:8>(v15596)
  t762 = extract<31:0>((v15882 + v15912))
  t763 = (v15914 & 0xffffff)
  t764 = (v3269 - v15919)
  t765 = (0xccd213b6 + extract<31:0>(v15951))
  t766 = (extract<31:0>(v15962) + v15953)
  t767 = (0xffffff & v15964)
  t768 = (0x6dcc + extract<31:0>(v3443))
  t769 = (v3364 - v15973)
  t770 = extract<63:56>(v16032)
  t771 = extract<55:48>(v16032)
  t772 = extract<47:40>(v16032)
  t773 = extract<39:32>(v16032)
  t774 = extract<31:24>(v16032)
  t775 = extract<23:16>(v16032)
  t776 = extract<15:8>(v16032)
  t777 = extract<63:56>(v16058)
  t778 = extract<55:48>(v16058)
  t779 = extract<47:40>(v16058)
  t780 = extract<39:32>(v16058)
  t781 = extract<31:24>(v16058)
  t782 = extract<23:16>(v16058)
  t783 = extract<15:8>(v16058)
  t784 = extract<63:56>(v16071)
  t785 = extract<55:48>(v16071)
  t786 = extract<47:40>(v16071)
  t787 = extract<39:32>(v16071)
  t788 = extract<31:24>(v16071)
  t789 = extract<23:16>(v16071)
  t790 = extract<15:8>(v16071)
  t791 = extract<63:56>(v16084)
  t792 = extract<55:48>(v16084)
  t793 = extract<47:40>(v16084)
  t794 = extract<39:32>(v16084)
  t795 = extract<31:24>(v16084)
  t796 = extract<23:16>(v16084)
  t797 = extract<15:8>(v16084)
  t798 = extract<63:56>(v15286)
  t799 = extract<55:48>(v15286)
  t800 = extract<47:40>(v15286)
  t801 = extract<39:32>(v15286)
  t802 = extract<31:24>(v15286)
  t803 = extract<23:16>(v15286)
  t804 = extract<15:8>(v15286)
  t805 = extract<63:56>(v16108)
  t806 = extract<55:48>(v16108)
  t807 = extract<47:40>(v16108)
  t808 = extract<39:32>(v16108)
  t809 = extract<31:24>(v16108)
  t810 = extract<23:16>(v16108)
  t811 = extract<15:8>(v16108)
  t812 = extract<63:56>(v15831)
  t813 = extract<55:48>(v15831)
  t814 = extract<47:40>(v15831)
  t815 = extract<39:32>(v15831)
  t816 = extract<31:24>(v15831)
  t817 = extract<23:16>(v15831)
  t818 = extract<15:8>(v15831)
  t819 = (v15953 & 0xffffff)
  t820 = (extract<31:0>(v16159) & extract<31:0>(v15951))
  t821 = (v16161 | extract<31:0>(v16132))
  t822 = (v16169 + v16004)
  t823 = extract<63:56>(v16295)
  t824 = extract<55:48>(v16295)
  t825 = extract<47:40>(v16295)
  t826 = extract<39:32>(v16295)
  t827 = extract<31:24>(v16295)
  t828 = extract<23:16>(v16295)
  t829 = extract<15:8>(v16295)
  t830 = extract<63:56>(v16496)
  t831 = extract<55:48>(v16496)
  t832 = extract<47:40>(v16496)
  t833 = extract<39:32>(v16496)
  t834 = extract<31:24>(v16496)
  t835 = extract<23:16>(v16496)
  t836 = extract<15:8>(v16496)
  t837 = extract<63:56>(v16539)
  t838 = extract<55:48>(v16539)
  t839 = extract<47:40>(v16539)
  t840 = extract<39:32>(v16539)
  t841 = extract<31:24>(v16539)
  t842 = extract<23:16>(v16539)
  t843 = extract<15:8>(v16539)
  t844 = extract<63:56>(v16858)
  t845 = extract<55:48>(v16858)
  t846 = extract<47:40>(v16858)
  t847 = extract<39:32>(v16858)
  t848 = extract<31:24>(v16858)
  t849 = extract<23:16>(v16858)
  t850 = extract<15:8>(v16858)
  t851 = extract<63:56>(v16834)
  t852 = extract<55:48>(v16834)
  t853 = extract<47:40>(v16834)
  t854 = extract<39:32>(v16834)
  t855 = extract<31:24>(v16834)
  t856 = extract<23:16>(v16834)
  t857 = extract<15:8>(v16834)
  t858 = extract<63:56>(v16856)
  t859 = extract<55:48>(v16856)
  t860 = extract<47:40>(v16856)
  t861 = extract<39:32>(v16856)
  t862 = extract<31:24>(v16856)
  t863 = extract<23:16>(v16856)
  t864 = extract<15:8>(v16856)
  t865 = extract<63:56>(v16842)
  t866 = extract<55:48>(v16842)
  t867 = extract<47:40>(v16842)
  t868 = extract<39:32>(v16842)
  t869 = extract<31:24>(v16842)
  t870 = extract<23:16>(v16842)
  t871 = extract<15:8>(v16842)
  t872 = extract<63:56>(v16874)
  t873 = extract<55:48>(v16874)
  t874 = extract<47:40>(v16874)
  t875 = extract<39:32>(v16874)
  t876 = extract<31:24>(v16874)
  t877 = extract<23:16>(v16874)
  t878 = extract<15:8>(v16874)
  t879 = extract<63:56>(v16864)
  t880 = extract<55:48>(v16864)
  t881 = extract<47:40>(v16864)
  t882 = extract<39:32>(v16864)
  t883 = extract<31:24>(v16864)
  t884 = extract<23:16>(v16864)
  t885 = extract<15:8>(v16864)
  t886 = extract<63:56>(v16872)
  t887 = extract<55:48>(v16872)
  t888 = extract<47:40>(v16872)
  t889 = extract<39:32>(v16872)
  t890 = extract<31:24>(v16872)
  t891 = extract<23:16>(v16872)
  t892 = extract<15:8>(v16872)
  t893 = extract<63:56>(v16822)
  t894 = extract<55:48>(v16822)
  t895 = extract<47:40>(v16822)
  t896 = extract<39:32>(v16822)
  t897 = extract<31:24>(v16822)
  t898 = extract<23:16>(v16822)
  t899 = extract<15:8>(v16822)
  t900 = extract<63:56>(v16878)
  t901 = extract<55:48>(v16878)
  t902 = extract<47:40>(v16878)
  t903 = extract<39:32>(v16878)
  t904 = extract<31:24>(v16878)
  t905 = extract<23:16>(v16878)
  t906 = extract<15:8>(v16878)
  t907 = (extract<31:0>(v17070) * 0x7b3d69da)
  t908 = (v17099 ^ 0x646a61d9)
  t909 = extract<7:0>(v17120)
  t910 = (0x2 * extract<7:0>(v17120))
  t911 = (0x3 * extract<7:0>(v17120))
  t912 = (0x4 * extract<7:0>(v17120))
  t913 = (0x5 * extract<7:0>(v17120))
  t914 = (0x6 * extract<7:0>(v17120))
  t915 = (0x7 * extract<7:0>(v17120))
  t916 = (0x8 * extract<7:0>(v17120))
  t917 = (0x9 * extract<7:0>(v17120))
  t918 = (0xa * extract<7:0>(v17120))
  t919 = (0xb * extract<7:0>(v17120))
  t920 = (0xc * extract<7:0>(v17120))
  t921 = (0xd * extract<7:0>(v17120))
  t922 = (0xe * extract<7:0>(v17120))
  t923 = (0xf * extract<7:0>(v17120))
  t924 = (0x10 * extract<7:0>(v17120))
  t925 = (0x11 * extract<7:0>(v17120))
  t926 = (0x12 * extract<7:0>(v17120))
  t927 = (0x13 * extract<7:0>(v17120))
  t928 = (0x14 * extract<7:0>(v17120))
  t929 = (0x15 * extract<7:0>(v17120))
  t930 = (0x16 * extract<7:0>(v17120))
  t931 = (0x17 * extract<7:0>(v17120))
  t932 = (0x18 * extract<7:0>(v17120))
  t933 = (0x19 * extract<7:0>(v17120))
  t934 = (0x1a * extract<7:0>(v17120))
  t935 = (0x1b * extract<7:0>(v17120))
  t936 = (0x1c * extract<7:0>(v17120))
  t937 = (0x1d * extract<7:0>(v17120))
  t938 = (0x1e * extract<7:0>(v17120))
  t939 = (0x1f * extract<7:0>(v17120))
  t940 = (0x20 * extract<7:0>(v17120))
  t941 = (0x21 * extract<7:0>(v17120))
  t942 = (0x22 * extract<7:0>(v17120))
  t943 = (0x23 * extract<7:0>(v17120))
  t944 = (0x24 * extract<7:0>(v17120))
  t945 = (0x25 * extract<7:0>(v17120))
  t946 = (0x26 * extract<7:0>(v17120))
  t947 = (0x27 * extract<7:0>(v17120))
  t948 = (0x28 * extract<7:0>(v17120))
  t949 = (0x29 * extract<7:0>(v17120))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f1eaa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411c0f10: mov rbp, rsp
    rbp = v2770;

    // 0x1411c0f1a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1411c0f22: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1411c0f31: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1411c0f39: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1411c0f60: mov r9, rdx
    r9 = v2837;

    // 0x1411c0f7c: mov rsi, rdx
    rsi = v2869;

    // 0x1411c0f8d: mov rcx, r14
    rcx = v2884;

    // 0x1411c0fa3: imul rdx, rsi
    rdx = v2906;

    // 0x1411c0fba: mov r11, rsi
    r11 = v2935;

    // 0x1411c0fdd: imul rsi, r11
    rsi = v2966;

    // 0x1411c1022: imul rdx, r11
    rdx = v3052;

    // 0x1411c105e: imul rdx, r8
    rdx = t1;

    // 0x1411c1071: mov r11, r10
    r11 = v2809;

    // 0x1411c107b: mov rdi, rcx
    rdi = v3157;

    // 0x1411c1085: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1411c108d: add rsi, rax
    rsi = t2;

    // 0x1411c109a: imul rax, r8
    rax = t3;

    // 0x1411c109e: add rax, rbp
    rax = t4;

    // 0x1411c10a1: add rax, -0x238
    rax = t5;

    // 0x1411c10a7: sub rax, rsi
    rax = t6;

    // 0x1411c10b4: add rcx, rax
    rcx = t7;

    // 0x1411c10c0: imul rcx, rax
    rcx = v3214;

    // 0x1411c10c4: add rsi, rdx
    rsi = t8;

    // 0x1411c10c7: add rsi, rcx
    rsi = t9;

    // 0x1411c10d3: mov ecx, edx
    rcx = t10;

    // 0x1411c10d5: and ecx, ebx
    rcx = t11;

    // 0x1411c10dd: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1411c10e5: mov edi, ecx
    rdi = t12;

    // 0x1411c10e7: and edi, ebx
    rdi = t13;

    // 0x1411c10e9: lea r15d, [rdx + rcx]
    r15 = t14;

    // 0x1411c10ed: and r15d, ebx
    r15 = t15;

    // 0x1411c10f0: mov r8, rcx
    r8 = v3284;

    // 0x1411c10f3: shr r8, 0x18
    r8 = t16;

    // 0x1411c10f7: mov esi, r8d
    rsi = t17;

    // 0x1411c10fa: and esi, ebx
    rsi = t18;

    // 0x1411c10fc: mov r9, rdx
    r9 = v3123;

    // 0x1411c10ff: mov r10, rdx
    r10 = v3123;

    // 0x1411c1109: shr r9, 0x18
    r9 = t19;

    // 0x1411c110d: mov edx, r9d
    rdx = t20;

    // 0x1411c1117: and edx, ebx
    rdx = t21;

    // 0x1411c112a: seta dl
    rdx = t22;

    // 0x1411c112d: lea edi, [rdx + r9]
    rdi = t23;

    // 0x1411c1131: add r8d, edi
    r8 = t24;

    // 0x1411c1134: mov ebx, r8d
    rbx = t24;

    // 0x1411c1137: shl r8, 0x18
    r8 = t25;

    // 0x1411c113b: or r15, r8
    r15 = t26;

    // 0x1411c113e: and ebx, r13d
    rbx = t27;

    // 0x1411c1141: shr rcx, 0x30
    rcx = t28;

    // 0x1411c1145: mov r8, r10
    r8 = v3330;

    // 0x1411c1148: shr r8, 0x30
    r8 = t29;

    // 0x1411c1153: add ecx, r8d
    rcx = t30;

    // 0x1411c115b: seta r8b
    r8 = t31;

    // 0x1411c1167: sete sil
    rsi = t32;

    // 0x1411c116b: and esi, edx
    rsi = t33;

    // 0x1411c116d: or esi, r8d
    rsi = t34;

    // 0x1411c1170: add esi, ecx
    rsi = t35;

    // 0x1411c1172: shl rsi, 0x30
    rsi = t36;

    // 0x1411c1180: and r15, rcx
    r15 = t37;

    // 0x1411c1183: or r15, rsi
    r15 = t38;

    // 0x1411c118d: sub r14, r15
    r14 = t39;

    // 0x1411c1190: imul r14, rax
    r14 = v3562;

    // 0x1411c11cd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411c11f5: mov r8, rcx
    r8 = v3658;

    // 0x1411c1217: mov rdi, r8
    rdi = v3675;

    // 0x1411c1232: mov r9, rdi
    r9 = v3745;

    // 0x1411c123f: mov rdi, rcx
    rdi = v3812;

    // 0x1411c1329: mov rdi, rax
    rdi = v4177;

    // 0x1411c1376: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3850;

    // 0x1411c13c7: mov r12, rdi
    r12 = v4179;

    // 0x1411c13e1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4144;

    // 0x1411c1447: mov rdi, r12
    rdi = v4423;

    // 0x1411c1473: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4124;

    // 0x1411c16e4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2673;

    // 0x1411c16eb: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1411c16f5: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1411c16fd: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1411c1709: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x1411c1714: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x1411c1722: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1411c173b: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1411c1749: mov r8, qword ptr [rcx + 0x158]
    r8 = v2059;

    // 0x1411c175a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3005;

    // 0x1411c1761: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3082;

    // 0x1411c17a6: mov rax, qword ptr [rbp - 0x38]
    rax = v3245;

    // 0x1411c17aa: mov al, byte ptr [rcx + rax]
    rax = t40;

    // 0x1411c17b1: lea edx, [rdi + rax]
    rdx = t41;

    // 0x1411c17b4: mov ebx, edx
    rbx = t41;

    // 0x1411c17b9: sub dl, sil
    rdx = t42;

    // 0x1411c17c2: and bl, 0x1f
    rbx = t43;

    // 0x1411c17c5: shr al, 5
    rax = t40;

    // 0x1411c17d2: adc dil, al
    rdi = t44;

    // 0x1411c17d5: and dl, 0x1f
    rdx = t45;

    // 0x1411c17da: sbb dil, cl
    rdi = t44;

    // 0x1411c17dd: shl dil, 5
    rdi = t46;

    // 0x1411c17e1: or dil, dl
    rdi = t47;

    // 0x1411c17f2: mov rsi, r8
    rsi = v5764;

    // 0x1411c17f5: xor rsi, rdx
    rsi = t48;

    // 0x1411c17f8: imul rsi, rdx
    rsi = t49;

    // 0x1411c17fc: mov rcx, rsi
    rcx = v6016;

    // 0x1411c17ff: shr rcx, 0x3c
    rcx = t50;

    // 0x1411c1803: mov rax, rsi
    rax = v6016;

    // 0x1411c1806: shr rax, 0x20
    rax = t51;

    // 0x1411c180a: shr rax, cl
    rax = t52;

    // 0x1411c180d: xor rax, rsi
    rax = t53;

    // 0x1411c181a: mov rdi, r8
    rdi = v5764;

    // 0x1411c181d: mov r11, r8
    r11 = v5764;

    // 0x1411c1820: xor rdi, rsi
    rdi = t54;

    // 0x1411c1823: imul rdi, rsi
    rdi = t55;

    // 0x1411c1827: mov rcx, rdi
    rcx = v6065;

    // 0x1411c182a: shr rcx, 0x3c
    rcx = t56;

    // 0x1411c182e: mov r8, rdi
    r8 = v6065;

    // 0x1411c1831: shr r8, 0x20
    r8 = t57;

    // 0x1411c1835: shr r8, cl
    r8 = t58;

    // 0x1411c1838: imul rax, rdx
    rax = t59;

    // 0x1411c183c: xor r8, rdi
    r8 = t60;

    // 0x1411c183f: imul r8, rsi
    r8 = t61;

    // 0x1411c1843: mov r9, r8
    r9 = v6105;

    // 0x1411c1850: mov rsi, r11
    rsi = v6056;

    // 0x1411c1853: xor rsi, rdx
    rsi = t62;

    // 0x1411c1856: imul rsi, rdx
    rsi = t63;

    // 0x1411c185a: mov rcx, rsi
    rcx = v6122;

    // 0x1411c185d: shr rcx, 0x3c
    rcx = t64;

    // 0x1411c1861: mov r8, rsi
    r8 = v6122;

    // 0x1411c1864: shr r8, 0x20
    r8 = t65;

    // 0x1411c1868: shr r8, cl
    r8 = t66;

    // 0x1411c186b: xor r8, rsi
    r8 = t67;

    // 0x1411c186e: imul r8, rdx
    r8 = t68;

    // 0x1411c1872: xor r8, rax
    r8 = t69;

    // 0x1411c187f: xor rdi, r8
    rdi = t70;

    // 0x1411c188c: mov rsi, r11
    rsi = v6056;

    // 0x1411c1896: xor rsi, rdx
    rsi = t71;

    // 0x1411c1899: imul rsi, rdx
    rsi = t72;

    // 0x1411c189d: mov rcx, rsi
    rcx = v6200;

    // 0x1411c18a0: shr rcx, 0x3c
    rcx = t73;

    // 0x1411c18a4: mov r8, rsi
    r8 = v6200;

    // 0x1411c18a7: shr r8, 0x20
    r8 = t74;

    // 0x1411c18ab: shr r8, cl
    r8 = t75;

    // 0x1411c18ae: xor r8, rsi
    r8 = t76;

    // 0x1411c18b1: imul r8, rdx
    r8 = t77;

    // 0x1411c18b5: xor r8, rax
    r8 = t78;

    // 0x1411c18c2: xor rcx, r8
    rcx = t79;

    // 0x1411c18c5: xor r9, rax
    r9 = t80;

    // 0x1411c18d9: add rdx, r9
    rdx = t81;

    // 0x1411c18de: or rcx, rdi
    rcx = t82;

    // 0x1411c18e1: sete sil
    rsi = t83;

    // 0x1411c18ef: mov r8, r11
    r8 = v6056;

    // 0x1411c18f2: xor r8, rdi
    r8 = t84;

    // 0x1411c18f5: imul r8, rdi
    r8 = t85;

    // 0x1411c18f9: mov rcx, r8
    rcx = v6311;

    // 0x1411c18fc: shr rcx, 0x3c
    rcx = t86;

    // 0x1411c1900: mov r9, r8
    r9 = v6311;

    // 0x1411c1903: shr r9, 0x20
    r9 = t87;

    // 0x1411c1907: shr r9, cl
    r9 = t88;

    // 0x1411c190a: xor r9, r8
    r9 = t89;

    // 0x1411c190d: imul r9, rdi
    r9 = t90;

    // 0x1411c1911: xor r9, rax
    r9 = t91;

    // 0x1411c1926: sete al
    rax = t92;

    // 0x1411c1929: and eax, esi
    rax = t93;

    // 0x1411c1932: imul rdx, rax
    rdx = t94;

    // 0x1411c1936: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x1411c193a: mov r13, qword ptr [rbp - 0x90]
    r13 = v2869;

    // 0x1411c1955: sub r11, rdx
    r11 = t95;

    // 0x1411c1958: imul r11, rax
    r11 = v6419;

    // 0x1411c195c: add r11, rdx
    r11 = t96;

    // 0x1411c198f: mov r8, rcx
    r8 = v6441;

    // 0x1411c1992: mov r9, rcx
    r9 = v6441;

    // 0x1411c19a3: mov rdx, rax
    rdx = v6458;

    // 0x1411c19be: or r10, r8
    r10 = v6537;

    // 0x1411c19c5: mov r8, r9
    r8 = v6473;

    // 0x1411c19f9: mov r8, r10
    r8 = v6544;

    // 0x1411c19ff: or r8, rsi
    r8 = v6637;

    // 0x1411c1a0c: mov rdx, r8
    rdx = v6655;

    // 0x1411c1a0f: xor rdx, rax
    rdx = v6662;

    // 0x1411c1a16: mov rcx, rdx
    rcx = v6673;

    // 0x1411c1a1d: mov rbx, rdx
    rbx = v6673;

    // 0x1411c1a38: mov rdx, r8
    rdx = v6655;

    // 0x1411c1a3b: xor rdx, rax
    rdx = v6713;

    // 0x1411c1a42: mov rcx, rdx
    rcx = v6724;

    // 0x1411c1a49: mov rsi, rdx
    rsi = v6724;

    // 0x1411c1a64: mov rdx, rsi
    rdx = v6764;

    // 0x1411c1a67: sub rdx, r11
    rdx = t97;

    // 0x1411c1a74: mov rdi, r9
    rdi = v6473;

    // 0x1411c1a77: xor rdi, rsi
    rdi = v6792;

    // 0x1411c1a7e: mov rcx, rdi
    rcx = v6803;

    // 0x1411c1a85: mov rax, rdi
    rax = v6803;

    // 0x1411c1a99: add r15, rdx
    r15 = t98;

    // 0x1411c1aad: mov rdi, r9
    rdi = v6473;

    // 0x1411c1ab0: xor rdi, rsi
    rdi = v6853;

    // 0x1411c1ab7: mov rcx, rdi
    rcx = v6864;

    // 0x1411c1abe: mov rdx, rdi
    rdx = v6864;

    // 0x1411c1adc: mov rdi, r9
    rdi = v6473;

    // 0x1411c1adf: mov r10, r9
    r10 = v6473;

    // 0x1411c1ae9: xor rdi, rsi
    rdi = v6911;

    // 0x1411c1af0: mov rcx, rdi
    rcx = v6935;

    // 0x1411c1af7: mov r9, rdi
    r9 = v6935;

    // 0x1411c1b0e: mov r14, rcx
    r14 = v6966;

    // 0x1411c1b45: mov rdi, r10
    rdi = v6915;

    // 0x1411c1b48: xor rdi, rsi
    rdi = v7033;

    // 0x1411c1b4f: mov rcx, rdi
    rcx = v7044;

    // 0x1411c1b56: mov r9, rdi
    r9 = v7044;

    // 0x1411c1b91: mov rsi, r8
    rsi = v6655;

    // 0x1411c1b94: xor rsi, rdx
    rsi = v7127;

    // 0x1411c1b9b: mov rcx, rsi
    rcx = v7138;

    // 0x1411c1ba2: mov rdi, rsi
    rdi = v7138;

    // 0x1411c1ba9: shr rdi, cl
    rdi = v7153;

    // 0x1411c1be2: mov rsi, r8
    rsi = v6655;

    // 0x1411c1bec: xor rsi, rax
    rsi = v7231;

    // 0x1411c1bf3: mov rcx, rsi
    rcx = v7253;

    // 0x1411c1bfa: mov rdi, rsi
    rdi = v7253;

    // 0x1411c1c34: xor r8, rsi
    r8 = v7332;

    // 0x1411c1c3b: mov rcx, r8
    rcx = v7341;

    // 0x1411c1c42: mov r9, r8
    r9 = v7341;

    // 0x1411c1c77: mov r8, rdx
    r8 = v7432;

    // 0x1411c1c84: mov rdi, r12
    rdi = v5697;

    // 0x1411c1c8e: mov rcx, rdi
    rcx = v7447;

    // 0x1411c1c95: mov rsi, rdi
    rsi = v7447;

    // 0x1411c1ca5: mov rbx, r8
    rbx = v7478;

    // 0x1411c1cc0: mov rdi, r12
    rdi = v5697;

    // 0x1411c1cca: mov rcx, rdi
    rcx = v7520;

    // 0x1411c1cd1: mov rax, rdi
    rax = v7520;

    // 0x1411c1cfc: mov r9, r12
    r9 = v5697;

    // 0x1411c1d06: mov rcx, r9
    rcx = v7587;

    // 0x1411c1d0d: mov rsi, r9
    rsi = v7587;

    // 0x1411c1d2b: mov r9, r12
    r9 = v5697;

    // 0x1411c1d35: mov rcx, r9
    rcx = v7645;

    // 0x1411c1d3c: mov r10, r9
    r10 = v7645;

    // 0x1411c1d6d: mov r8, r15
    r8 = v6834;

    // 0x1411c1d74: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3157;

    // 0x1411c1d7d: mov r15, qword ptr [rbp - 0x28]
    r15 = v2809;

    // 0x1411c1d84: lea r14, [r11 + r8]
    r14 = v6431;

    // 0x1411c1d92: sub rbx, r14
    rbx = t99;

    // 0x1411c1d95: neg r14
    r14 = t100;

    // 0x1411c1da3: imul rbx, rdi
    rbx = v7740;

    // 0x1411c1db2: mov rdi, rdx
    rdi = v7789;

    // 0x1411c1dcd: mov rcx, r12
    rcx = v7818;

    // 0x1411c1dd4: mov rdx, r12
    rdx = v7818;

    // 0x1411c1def: mov rax, rdx
    rax = v7858;

    // 0x1411c1df2: sub rax, r11
    rax = t101;

    // 0x1411c1df5: sub rax, r8
    rax = v7878;

    // 0x1411c1df8: sub rax, rbx
    rax = t102;

    // 0x1411c1e05: add r13, rax
    r13 = t103;

    // 0x1411c1e0c: lea rax, [rbx + r13]
    rax = v7769;

    // 0x1411c1e17: sub r14, rax
    r14 = t104;

    // 0x1411c1e24: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5699;

    // 0x1411c1e2b: mov r10, r12
    r10 = v7939;

    // 0x1411c1e2e: xor r10, r9
    r10 = t105;

    // 0x1411c1e31: imul r10, r9
    r10 = t106;

    // 0x1411c1e35: mov rcx, r10
    rcx = v7950;

    // 0x1411c1e38: shr rcx, 0x3c
    rcx = t107;

    // 0x1411c1e3c: mov rdx, r10
    rdx = v7950;

    // 0x1411c1e3f: shr rdx, 0x20
    rdx = t108;

    // 0x1411c1e43: shr rdx, cl
    rdx = t109;

    // 0x1411c1e50: add rdi, r14
    rdi = t110;

    // 0x1411c1e53: xor rdx, r10
    rdx = t111;

    // 0x1411c1e56: imul rdx, r9
    rdx = t112;

    // 0x1411c1e64: mov r9, r12
    r9 = v7939;

    // 0x1411c1e67: xor r9, rax
    r9 = t113;

    // 0x1411c1e6a: imul r9, rax
    r9 = t114;

    // 0x1411c1e6e: mov rcx, r9
    rcx = v8011;

    // 0x1411c1e71: shr rcx, 0x3c
    rcx = t115;

    // 0x1411c1e75: mov r10, r9
    r10 = v8011;

    // 0x1411c1e78: shr r10, 0x20
    r10 = t116;

    // 0x1411c1e7c: shr r10, cl
    r10 = t117;

    // 0x1411c1e7f: xor r10, r9
    r10 = t118;

    // 0x1411c1e82: imul r10, rax
    r10 = t119;

    // 0x1411c1e86: xor r10, rdx
    r10 = t120;

    // 0x1411c1e93: xor rsi, r10
    rsi = t121;

    // 0x1411c1ea0: mov r14, r12
    r14 = v7939;

    // 0x1411c1ea3: xor r14, r10
    r14 = t122;

    // 0x1411c1ea6: imul r14, r10
    r14 = t123;

    // 0x1411c1eaa: mov rcx, r14
    rcx = v8078;

    // 0x1411c1ead: shr rcx, 0x3c
    rcx = t124;

    // 0x1411c1eb1: mov r9, r14
    r9 = v8078;

    // 0x1411c1eb4: shr r9, 0x20
    r9 = t125;

    // 0x1411c1eb8: shr r9, cl
    r9 = t126;

    // 0x1411c1ebb: xor r9, r14
    r9 = t127;

    // 0x1411c1ebe: imul r9, r10
    r9 = t128;

    // 0x1411c1ec2: xor r9, rdx
    r9 = t129;

    // 0x1411c1ecf: mov rax, r12
    rax = v7939;

    // 0x1411c1ed2: xor rax, r10
    rax = t130;

    // 0x1411c1ed5: imul rax, r10
    rax = t131;

    // 0x1411c1ed9: mov rcx, rax
    rcx = v8136;

    // 0x1411c1edc: shr rcx, 0x3c
    rcx = t132;

    // 0x1411c1ee0: mov r14, rax
    r14 = v8136;

    // 0x1411c1ee3: shr r14, 0x20
    r14 = t133;

    // 0x1411c1ee7: shr r14, cl
    r14 = t134;

    // 0x1411c1ef4: xor rcx, r9
    rcx = t135;

    // 0x1411c1ef7: or rcx, rsi
    rcx = t136;

    // 0x1411c1efa: xor r14, rax
    r14 = t137;

    // 0x1411c1efd: imul r14, r10
    r14 = t138;

    // 0x1411c1f01: xor r14, rdx
    r14 = t139;

    // 0x1411c1f0e: xor rax, r14
    rax = t140;

    // 0x1411c1f11: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2937;

    // 0x1411c1f22: imul rdi, rsi
    rdi = v7981;

    // 0x1411c1f26: mov r14, rsi
    r14 = v8219;

    // 0x1411c1f30: or rax, rcx
    rax = t141;

    // 0x1411c1f38: sete al
    rax = t142;

    // 0x1411c1f3b: and eax, r9d
    rax = t143;

    // 0x1411c1f3e: mov r9, rax
    r9 = v8250;

    // 0x1411c1f4b: mov rsi, r12
    rsi = v7939;

    // 0x1411c1f4e: xor rsi, rax
    rsi = t144;

    // 0x1411c1f51: imul rsi, rax
    rsi = t145;

    // 0x1411c1f55: mov rcx, rsi
    rcx = v8270;

    // 0x1411c1f58: shr rcx, 0x3c
    rcx = t146;

    // 0x1411c1f5c: mov r10, rsi
    r10 = v8270;

    // 0x1411c1f5f: shr r10, 0x20
    r10 = t147;

    // 0x1411c1f63: shr r10, cl
    r10 = t148;

    // 0x1411c1f66: xor r10, rsi
    r10 = t149;

    // 0x1411c1f69: imul r10, rax
    r10 = t150;

    // 0x1411c1f6d: xor r10, rdx
    r10 = t151;

    // 0x1411c1f77: mov rax, r10
    rax = v8310;

    // 0x1411c1f7a: sub rax, r11
    rax = t152;

    // 0x1411c1f7d: sub rax, r8
    rax = v8330;

    // 0x1411c1f80: sub rax, rbx
    rax = t153;

    // 0x1411c1f83: sub rax, r13
    rax = v8346;

    // 0x1411c1f86: sub rax, rdi
    rax = t154;

    // 0x1411c1f93: add rcx, rax
    rcx = t155;

    // 0x1411c1f96: add r11, qword ptr [rbp - 0xf0]
    r11 = t156;

    // 0x1411c1f9d: add r11, r8
    r11 = v8380;

    // 0x1411c1fa0: add r11, qword ptr [rbp - 0xb8]
    r11 = t157;

    // 0x1411c1fa7: add r11, rdi
    r11 = t158;

    // 0x1411c1faa: mov rsi, r9
    rsi = v8257;

    // 0x1411c1fb4: imul rcx, r9
    rcx = t159;

    // 0x1411c1fb8: add r11, rcx
    r11 = t160;

    // 0x1411c1fcc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5671;

    // 0x1411c1fd0: imul r8, rcx
    r8 = t161;

    // 0x1411c1fd4: sub rcx, r12
    rcx = t162;

    // 0x1411c1fd7: sub r8, r12
    r8 = t163;

    // 0x1411c1fda: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6373;

    // 0x1411c1fe1: or rdi, qword ptr [rbp - 0x98]
    rdi = t164;

    // 0x1411c1fe8: mov rax, rdi
    rax = v8474;

    // 0x1411c1feb: mov r11, rdi
    r11 = v8474;

    // 0x1411c1ff2: imul rax, rcx
    rax = t165;

    // 0x1411c1ff6: lea rdx, [rax + r12]
    rdx = t166;

    // 0x1411c1ffa: sub r8, rax
    r8 = t167;

    // 0x1411c1ffd: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7478;

    // 0x1411c2008: add rax, r8
    rax = v8496;

    // 0x1411c200b: add r8, rdx
    r8 = v8500;

    // 0x1411c200e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v7789;

    // 0x1411c2015: mov rdx, r10
    rdx = v8532;

    // 0x1411c2018: mov r9, qword ptr [rbp - 0x88]
    r9 = v7756;

    // 0x1411c201f: or rdx, r9
    rdx = v8536;

    // 0x1411c2029: sub rcx, rax
    rcx = t168;

    // 0x1411c202c: imul rcx, rdx
    rcx = v8556;

    // 0x1411c2030: add rax, rcx
    rax = t169;

    // 0x1411c2033: add r8, rcx
    r8 = t170;

    // 0x1411c2036: or rsi, r14
    rsi = t171;

    // 0x1411c2040: neg rax
    rax = t172;

    // 0x1411c2043: imul rax, rsi
    rax = t173;

    // 0x1411c2047: add r8, rax
    r8 = t174;

    // 0x1411c205e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5684;

    // 0x1411c2062: mov r8, rcx
    r8 = v8642;

    // 0x1411c2065: sub r8, rdx
    r8 = t175;

    // 0x1411c2072: lea rax, [r8 + r14]
    rax = t176;

    // 0x1411c2076: imul rax, r11
    rax = t177;

    // 0x1411c2084: imul rsi, rcx
    rsi = t178;

    // 0x1411c2088: lea r15, [rdx + rax]
    r15 = t179;

    // 0x1411c208c: sub rsi, r15
    rsi = t180;

    // 0x1411c208f: add rsi, r14
    rsi = t181;

    // 0x1411c20a0: imul rcx, rdi
    rcx = t182;

    // 0x1411c20a4: sub r14, rsi
    r14 = v8654;

    // 0x1411c20a7: add rcx, r14
    rcx = t183;

    // 0x1411c20aa: sub rcx, rdx
    rcx = t184;

    // 0x1411c20ad: sub rcx, rax
    rcx = t185;

    // 0x1411c20b0: add r8, r14
    r8 = t186;

    // 0x1411c20b3: sub r8, rax
    r8 = t187;

    // 0x1411c20b6: imul rcx, r9
    rcx = v8720;

    // 0x1411c20be: sub r8, rcx
    r8 = t188;

    // 0x1411c20cb: mov r11, qword ptr [rbp - 0x110]
    r11 = v5712;

    // 0x1411c20d2: mov ebx, r11d
    rbx = t189;

    // 0x1411c20d5: and ebx, r13d
    rbx = t190;

    // 0x1411c20d8: mov eax, r11d
    rax = t191;

    // 0x1411c20db: and eax, 0x2f17abe
    rax = t192;

    // 0x1411c20e0: add eax, eax
    rax = t193;

    // 0x1411c20e2: lea ecx, [r11 + 0x6f17abe]
    rcx = t194;

    // 0x1411c20e9: and ecx, r13d
    rcx = t195;

    // 0x1411c20ec: neg eax
    rax = t196;

    // 0x1411c20ee: lea r9d, [r11 + rax]
    r9 = t197;

    // 0x1411c20f2: add r9d, 0x6f17abe
    r9 = t198;

    // 0x1411c20f9: and r9d, r13d
    r9 = t199;

    // 0x1411c20fc: mov rdx, r11
    rdx = v8773;

    // 0x1411c20ff: shr rdx, 0x1b
    rdx = t200;

    // 0x1411c2103: mov r10d, edx
    r10 = t201;

    // 0x1411c2106: and r10d, r13d
    r10 = t202;

    // 0x1411c2109: mov rax, r11
    rax = v8773;

    // 0x1411c210c: shr rax, 0x1a
    rax = t203;

    // 0x1411c2110: and eax, 0x37f4243
    rax = t204;

    // 0x1411c211a: seta dil
    rdi = t205;

    // 0x1411c2120: adc edx, 0x5bfa121
    rdx = t206;

    // 0x1411c2126: mov ebx, edx
    rbx = t206;

    // 0x1411c2128: sub ebx, eax
    rbx = t207;

    // 0x1411c212a: sub ebx, edi
    rbx = t208;

    // 0x1411c212c: mov ecx, ebx
    rcx = t208;

    // 0x1411c212e: shl rbx, 0x1b
    rbx = t209;

    // 0x1411c2132: or r9, rbx
    r9 = t210;

    // 0x1411c2135: and ecx, r13d
    rcx = t211;

    // 0x1411c2138: and edx, r13d
    rdx = t212;

    // 0x1411c213b: mov r13, r11
    r13 = v8773;

    // 0x1411c213e: shr r13, 0x36
    r13 = t213;

    // 0x1411c2142: shr r11, 0x35
    r11 = t214;

    // 0x1411c2146: and r11d, 0x16f
    r11 = t215;

    // 0x1411c214d: add eax, edi
    rax = t216;

    // 0x1411c214f: neg eax
    rax = t217;

    // 0x1411c2158: sete bl
    rbx = t218;

    // 0x1411c215b: and ebx, edi
    rbx = t219;

    // 0x1411c2161: seta al
    rax = t220;

    // 0x1411c2164: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3544;

    // 0x1411c216b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3570;

    // 0x1411c216f: mov r12, qword ptr [rbp - 0x30]
    r12 = v5987;

    // 0x1411c2177: or eax, ebx
    rax = t221;

    // 0x1411c2179: add eax, r11d
    rax = t222;

    // 0x1411c217f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3245;

    // 0x1411c218d: movzx ecx, byte ptr [rdx + rcx]
    rcx = t223;

    // 0x1411c2191: adc r13w, 0
    r13 = t224;

    // 0x1411c2196: sub r13d, eax
    r13 = t225;

    // 0x1411c21a3: and rdx, r9
    rdx = t226;

    // 0x1411c21a6: add r13d, 0x2b7
    r13 = t227;

    // 0x1411c21ad: shl r13, 0x36
    r13 = t228;

    // 0x1411c21b1: or rdx, r13
    rdx = t229;

    // 0x1411c21b4: lea rax, [r14 + rdx]
    rax = t230;

    // 0x1411c21c2: imul rdx, rdi
    rdx = t231;

    // 0x1411c21c6: add rdx, r14
    rdx = t232;

    // 0x1411c21c9: sub rax, r15
    rax = t233;

    // 0x1411c21cc: sub rdx, r15
    rdx = t234;

    // 0x1411c21cf: add rsi, r15
    rsi = v8668;

    // 0x1411c21d2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8744;

    // 0x1411c21d6: sub rax, rdi
    rax = t235;

    // 0x1411c21d9: sub rdx, rdi
    rdx = t236;

    // 0x1411c21dc: add rsi, rdi
    rsi = t237;

    // 0x1411c21df: sub rax, r8
    rax = v9186;

    // 0x1411c21e2: sub rdx, r8
    rdx = v9194;

    // 0x1411c21e5: add rsi, r8
    rsi = v9202;

    // 0x1411c21e8: imul rax, qword ptr [rbp - 0xd0]
    rax = v9210;

    // 0x1411c21f0: sub rdx, rax
    rdx = t238;

    // 0x1411c21f3: add rsi, rax
    rsi = t239;

    // 0x1411c2200: add rax, rsi
    rax = t240;

    // 0x1411c2203: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t241;

    // 0x1411c220b: add rax, rdx
    rax = t242;

    // 0x1411c2215: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6056;

    // 0x1411c221c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5725;

    // 0x1411c2220: sub rsi, rdx
    rsi = t243;

    // 0x1411c2223: mov rax, qword ptr [rbp - 0xb8]
    rax = v8538;

    // 0x1411c222a: or rax, qword ptr [rbp - 0xc0]
    rax = t244;

    // 0x1411c2238: mov r12, qword ptr [rbp - 0x78]
    r12 = v8474;

    // 0x1411c223c: or r12, rax
    r12 = t245;

    // 0x1411c223f: or r12, qword ptr [rbp - 0x90]
    r12 = v9321;

    // 0x1411c2246: imul r12, rsi
    r12 = t246;

    // 0x1411c224a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5822;

    // 0x1411c2257: add edi, ecx
    rdi = t247;

    // 0x1411c225c: and esi, ecx
    rsi = t248;

    // 0x1411c225e: add esi, esi
    rsi = t249;

    // 0x1411c2260: mov ecx, edi
    rcx = t247;

    // 0x1411c2262: sub edi, esi
    rdi = t250;

    // 0x1411c2277: add r12, rdx
    r12 = t251;

    // 0x1411c2285: and ecx, edx
    rcx = t252;

    // 0x1411c2287: and edi, edx
    rdi = t253;

    // 0x1411c228e: adc eax, 0
    rax = t254;

    // 0x1411c2293: sbb eax, 0
    rax = t255;

    // 0x1411c2296: shl rax, 0x18
    rax = t256;

    // 0x1411c229a: or rdi, rax
    rdi = t257;

    // 0x1411c22a7: mov r11, qword ptr [rbp - 0x70]
    r11 = v3745;

    // 0x1411c22b8: and rdi, rcx
    rdi = t258;

    // 0x1411c22bb: or rdi, rax
    rdi = v9532;

    // 0x1411c22c8: mov r8, qword ptr [rbp - 0x108]
    r8 = v6655;

    // 0x1411c22cf: mov rdx, r8
    rdx = v9548;

    // 0x1411c22d2: xor rdx, rax
    rdx = v9546;

    // 0x1411c22d9: mov rcx, rdx
    rcx = v9559;

    // 0x1411c22e0: mov r9, rdx
    r9 = v9559;

    // 0x1411c22f4: imul rcx, rdi
    rcx = t259;

    // 0x1411c22f8: mov rbx, rcx
    rbx = v9590;

    // 0x1411c2305: xor r8, rdi
    r8 = v9596;

    // 0x1411c230c: mov rcx, r8
    rcx = v9605;

    // 0x1411c2313: mov rsi, r8
    rsi = v9605;

    // 0x1411c232b: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x1411c2339: mov rcx, rax
    rcx = v9665;

    // 0x1411c233c: mov rdx, rsi
    rdx = v9652;

    // 0x1411c2396: mov rax, rdx
    rax = v9677;

    // 0x1411c23a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v3677;

    // 0x1411c23be: mov r8, qword ptr [rbp - 0x118]
    r8 = v3643;

    // 0x1411c23c5: sub rbx, r8
    rbx = v9594;

    // 0x1411c23c8: imul rbx, qword ptr [rbp - 0x98]
    rbx = v9845;

    // 0x1411c23d7: add r8, rbx
    r8 = v9853;

    // 0x1411c2461: mov rax, r11
    rax = v9521;

    // 0x1411c2574: mov r9, qword ptr [rbp - 0x18]
    r9 = v9677;

    // 0x1411c2595: mov rax, qword ptr [rbp - 0x38]
    rax = v9765;

    // 0x1411c25d5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10116;

    // 0x1411c25e8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3812;

    // 0x1411c26a8: mov rax, qword ptr [rbp - 0x70]
    rax = v10467;

    // 0x1411c26b5: mov rdi, rax
    rdi = v11061;

    // 0x1411c26b8: mov rax, qword ptr [rbp - 0x18]
    rax = v9677;

    // 0x1411c27f4: mov rax, qword ptr [rbp - 0x28]
    rax = v10508;

    // 0x1411c27fb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10914;

    // 0x1411c28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v11264;

    // 0x1411c28f8: mov r14, qword ptr [rbp - 0x18]
    r14 = v9677;

    // 0x1411c29d8: mov rax, qword ptr [rbp - 0x58]
    rax = v11005;

    // 0x1411c2a0f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10914;

    // 0x1411c2adc: mov r9, qword ptr [rbp - 0x178]
    r9 = v12028;

    // 0x1411c2b10: mov rdi, r9
    rdi = v12686;

    // 0x1411c2b71: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11876;

    // 0x1411c2b7e: mov rsi, rcx
    rsi = v12922;

    // 0x1411c2c45: mov rax, qword ptr [rbp - 0xf8]
    rax = v9889;

    // 0x1411c2c9c: mov rax, qword ptr [rbp - 0x100]
    rax = v9746;

    // 0x1411c2cda: mov r14, qword ptr [rbp - 0x58]
    r14 = v12866;

    // 0x1411c2d07: mov r8, qword ptr [rbp - 0x10]
    r8 = v12989;

    // 0x1411c2eb8: mov rax, qword ptr [rbp - 0x50]
    rax = v13287;

    // 0x1411c2f12: mov r9, qword ptr [rbp - 0x10]
    r9 = v13826;

    // 0x1411c2f1d: mov rax, r9
    rax = v14347;

    // 0x1411c2f55: mov r11, r15
    r11 = v14432;

    // 0x1411c3046: mov rax, qword ptr [rbp - 0x80]
    rax = v14476;

    // 0x1411c3062: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9093;

    // 0x1411c3069: mov rax, qword ptr [rbp - 0x50]
    rax = v14432;

    // 0x1411c306d: add eax, ecx
    rax = t260;

    // 0x1411c306f: add eax, esi
    rax = t261;

    // 0x1411c3071: and edx, ecx
    rdx = t262;

    // 0x1411c3073: mov r9, rcx
    r9 = v14842;

    // 0x1411c3076: add edx, edx
    rdx = t263;

    // 0x1411c3078: mov r10d, eax
    r10 = t261;

    // 0x1411c307b: sub eax, edx
    rax = t264;

    // 0x1411c3090: and r10d, ecx
    r10 = t265;

    // 0x1411c3093: and eax, ecx
    rax = t266;

    // 0x1411c309a: seta cl
    rcx = t267;

    // 0x1411c30a3: mov r9, qword ptr [rbp - 0x10]
    r9 = v13826;

    // 0x1411c30d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v14476;

    // 0x1411c3112: add edx, ecx
    rdx = t268;

    // 0x1411c3117: mov edi, edx
    rdi = t268;

    // 0x1411c3119: sbb edi, 0
    rdi = t269;

    // 0x1411c311c: mov r9, rdi
    r9 = v15147;

    // 0x1411c311f: shl r9, 0x18
    r9 = t270;

    // 0x1411c3123: or rax, r9
    rax = t271;

    // 0x1411c312a: sete bl
    rbx = t272;

    // 0x1411c312d: and ebx, ecx
    rbx = t273;

    // 0x1411c3131: sbb bx, 0
    rbx = t274;

    // 0x1411c3135: movzx ecx, bx
    rcx = t275;

    // 0x1411c3138: shl rcx, 0x30
    rcx = t276;

    // 0x1411c3146: and rax, rdx
    rax = t277;

    // 0x1411c3149: or rax, rcx
    rax = t278;

    // 0x1411c3156: imul rdx, rax
    rdx = t279;

    // 0x1411c315a: mov rax, qword ptr [rbp - 0x118]
    rax = v9868;

    // 0x1411c3161: sub rdx, rax
    rdx = t280;

    // 0x1411c316c: add rax, rdx
    rax = v15244;

    // 0x1411c316f: add rdx, qword ptr [rbp - 0x108]
    rdx = v9853;

    // 0x1411c3176: neg rdx
    rdx = t281;

    // 0x1411c3179: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t282;

    // 0x1411c3181: add rdx, rax
    rdx = t283;

    // 0x1411c318e: mov r9, qword ptr [rbp - 0x98]
    r9 = v6399;

    // 0x1411c3195: imul rcx, r9
    rcx = v15294;

    // 0x1411c3199: mov rax, qword ptr [rbp - 0x170]
    rax = v3585;

    // 0x1411c31a0: add rcx, rax
    rcx = v15298;

    // 0x1411c31ad: imul rdi, r9
    rdi = v15312;

    // 0x1411c31b1: mov r13, rdi
    r13 = v15314;

    // 0x1411c31b4: sub r13, rax
    r13 = v15318;

    // 0x1411c31d2: mov rax, qword ptr [rbp - 0x200]
    rax = v3600;

    // 0x1411c31eb: mov r12, rax
    r12 = v15347;

    // 0x1411c31f8: mov r11, r10
    r11 = v15339;

    // 0x1411c3270: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7478;

    // 0x1411c327b: add rcx, r10
    rcx = v15304;

    // 0x1411c327e: sub rdi, r10
    rdi = v15314;

    // 0x1411c3281: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9301;

    // 0x1411c3288: imul rdi, r9
    rdi = t284;

    // 0x1411c328c: add rdi, rcx
    rdi = t285;

    // 0x1411c3295: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7093;

    // 0x1411c32a6: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v7020;

    // 0x1411c32af: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7419;

    // 0x1411c32bd: or r9, qword ptr [rbp - 0x208]
    r9 = v15590;

    // 0x1411c32c4: or r9, rcx
    r9 = v15651;

    // 0x1411c32c7: or r9, qword ptr [rbp - 0x1a8]
    r9 = t286;

    // 0x1411c32ce: or r9, rax
    r9 = t287;

    // 0x1411c32d1: mov rax, r9
    rax = v15672;

    // 0x1411c32ea: add r9, qword ptr [rbp - 0x1d0]
    r9 = v6473;

    // 0x1411c3312: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v5751;

    // 0x1411c3319: sub rax, rdi
    rax = t288;

    // 0x1411c332a: imul rsi, rdi
    rsi = t289;

    // 0x1411c332e: sub rsi, rax
    rsi = v15754;

    // 0x1411c3331: mov rcx, rsi
    rcx = v15758;

    // 0x1411c3334: imul rcx, qword ptr [rbp - 0x88]
    rcx = v15766;

    // 0x1411c333c: add rax, rcx
    rax = v15768;

    // 0x1411c333f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7789;

    // 0x1411c3346: or r8, qword ptr [rbp - 0xd0]
    r8 = v8219;

    // 0x1411c334d: lea r10, [rax + rdi]
    r10 = t290;

    // 0x1411c3351: neg rax
    rax = t291;

    // 0x1411c3354: imul rax, r8
    rax = v15791;

    // 0x1411c3358: sub rsi, rcx
    rsi = t292;

    // 0x1411c335b: add r10, rax
    r10 = t293;

    // 0x1411c335e: sub rsi, rax
    rsi = t294;

    // 0x1411c3361: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t295;

    // 0x1411c3369: add rsi, r10
    rsi = t296;

    // 0x1411c336c: mov r12, qword ptr [rbp - 0x228]
    r12 = v2807;

    // 0x1411c3373: sub r12, rdi
    r12 = t297;

    // 0x1411c3376: mov rax, qword ptr [rbp - 0xd8]
    rax = v6373;

    // 0x1411c337d: imul rax, r12
    rax = t298;

    // 0x1411c3381: add rdi, rax
    rdi = t299;

    // 0x1411c3384: sub r12, rax
    r12 = t300;

    // 0x1411c33ac: add r8, r12
    r8 = t301;

    // 0x1411c33af: imul r8, qword ptr [rbp - 0x98]
    r8 = v15892;

    // 0x1411c33b7: add rdi, r8
    rdi = t302;

    // 0x1411c33ba: mov rax, qword ptr [rbp - 0x210]
    rax = v3123;

    // 0x1411c33c1: lea r10d, [r11 + rax]
    r10 = t303;

    // 0x1411c33cb: and r10d, r15d
    r10 = t304;

    // 0x1411c33ce: mov r14, r11
    r14 = v15882;

    // 0x1411c33de: seta bl
    rbx = t305;

    // 0x1411c33e1: add r14d, ebx
    r14 = t306;

    // 0x1411c33e4: mov rax, qword ptr [rbp - 0x220]
    rax = v3343;

    // 0x1411c33eb: add eax, r14d
    rax = t307;

    // 0x1411c33ee: and r15d, eax
    r15 = t308;

    // 0x1411c33f1: mov r13d, r15d
    r13 = t308;

    // 0x1411c33f4: shl rax, 0x18
    rax = t309;

    // 0x1411c33f8: or r10, rax
    r10 = t310;

    // 0x1411c33ff: add r11d, dword ptr [rbp - 0x218]
    r11 = t311;

    // 0x1411c341a: mov r13, qword ptr [rbp - 0x190]
    r13 = v8429;

    // 0x1411c3421: lea rax, [rax + r13 + 0xade4b]
    rax = t312;

    // 0x1411c342d: mov r13, qword ptr [rbp - 0x168]
    r13 = v2673;

    // 0x1411c3438: mov rax, qword ptr [rbp - 0x188]
    rax = v8614;

    // 0x1411c3443: mov rax, qword ptr [rbp - 0x110]
    rax = v9268;

    // 0x1411c344e: mov rax, qword ptr [rbp - 0x78]
    rax = v9425;

    // 0x1411c3460: mov rax, qword ptr [rbp - 0x10]
    rax = v15596;

    // 0x1411c3472: seta r15b
    r15 = t313;

    // 0x1411c3486: sete dl
    rdx = t314;

    // 0x1411c3489: and edx, ebx
    rdx = t315;

    // 0x1411c348b: or edx, r15d
    rdx = t316;

    // 0x1411c348e: add edx, r11d
    rdx = t317;

    // 0x1411c349b: and r10, rax
    r10 = t318;

    // 0x1411c349e: shl rdx, 0x30
    rdx = t319;

    // 0x1411c34a2: or r10, rdx
    r10 = t320;

    // 0x1411c34af: imul rdx, r10
    rdx = t321;

    // 0x1411c34b3: sub rdx, rdi
    rdx = t322;

    // 0x1411c34b6: mov r14, qword ptr [rbp - 0x90]
    r14 = v7478;

    // 0x1411c34c1: add r8, rdx
    r8 = v15900;

    // 0x1411c34c4: sub r12, r8
    r12 = t323;

    // 0x1411c34c7: imul r12, qword ptr [rbp - 0xb8]
    r12 = v16237;

    // 0x1411c34cf: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6056;

    // 0x1411c34d6: sub rsi, rdi
    rsi = t324;

    // 0x1411c34d9: sub rsi, r12
    rsi = t325;

    // 0x1411c34dc: sub rsi, rdx
    rsi = v16259;

    // 0x1411c34df: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t326;

    // 0x1411c34e7: add rdx, rdi
    rdx = v15904;

    // 0x1411c34ea: add rdx, r12
    rdx = t327;

    // 0x1411c34ed: add rdx, rsi
    rdx = t328;

    // 0x1411c3501: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5658;

    // 0x1411c350b: mov rax, qword ptr [rbp - 0x98]
    rax = v6399;

    // 0x1411c3512: imul rdx, rax
    rdx = v16318;

    // 0x1411c3516: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6256;

    // 0x1411c351d: add rcx, rdi
    rcx = t329;

    // 0x1411c3548: sub rdi, r8
    rdi = v16352;

    // 0x1411c354b: add r8, rdx
    r8 = v16328;

    // 0x1411c355b: add rdi, qword ptr [rbp - 0x198]
    rdi = t330;

    // 0x1411c3562: mov r10, qword ptr [rbp - 0x88]
    r10 = v7756;

    // 0x1411c3569: imul rdx, r10
    rdx = v16400;

    // 0x1411c3570: sub rdi, rdx
    rdi = t331;

    // 0x1411c3580: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7789;

    // 0x1411c358b: sub rdi, rdx
    rdi = v16430;

    // 0x1411c3598: add r9, rdi
    r9 = t332;

    // 0x1411c359b: add rdx, r8
    rdx = v16422;

    // 0x1411c35ab: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8257;

    // 0x1411c35b2: imul r9, rbx
    r9 = t333;

    // 0x1411c35b6: add rdi, r9
    rdi = t334;

    // 0x1411c35ca: sub rdx, rcx
    rdx = t335;

    // 0x1411c35d7: add rdi, rcx
    rdi = t336;

    // 0x1411c35de: add rdi, rdx
    rdi = v16527;

    // 0x1411c3611: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6373;

    // 0x1411c3618: imul rdx, rcx
    rdx = t337;

    // 0x1411c3626: imul rsi, rcx
    rsi = t338;

    // 0x1411c3634: add rcx, rsi
    rcx = t339;

    // 0x1411c3637: imul rcx, rax
    rcx = v16606;

    // 0x1411c363b: sub rsi, rcx
    rsi = t340;

    // 0x1411c3648: add rdi, rsi
    rdi = t341;

    // 0x1411c364f: sub rsi, rdi
    rsi = v16618;

    // 0x1411c365c: lea r8, [rsi + r9]
    r8 = t342;

    // 0x1411c3660: imul r8, r10
    r8 = v16650;

    // 0x1411c3664: sub rsi, r8
    rsi = t343;

    // 0x1411c3671: add r10, rsi
    r10 = t344;

    // 0x1411c3678: sub rsi, r10
    rsi = v16656;

    // 0x1411c3685: add r11, rsi
    r11 = t345;

    // 0x1411c3688: imul r11, qword ptr [rbp - 0xd0]
    r11 = v16688;

    // 0x1411c3690: sub rsi, r11
    rsi = t346;

    // 0x1411c3693: add rsi, r9
    rsi = t347;

    // 0x1411c3696: imul rsi, rbx
    rsi = t348;

    // 0x1411c369a: add rdx, qword ptr [rbp - 0x230]
    rdx = t349;

    // 0x1411c36a1: add rdx, rcx
    rdx = t350;

    // 0x1411c36a4: add rdx, rdi
    rdx = v16728;

    // 0x1411c36a7: add rdx, r8
    rdx = t351;

    // 0x1411c36aa: add rdx, r10
    rdx = v16744;

    // 0x1411c36ad: add rdx, r11
    rdx = t352;

    // 0x1411c36b0: add rdx, rsi
    rdx = t353;

    // 0x1411c36bd: add rcx, rdx
    rcx = t354;

    // 0x1411c36c0: add rcx, qword ptr [rbp - 0x18]
    rcx = t355;

    // 0x1411c36c4: mov r12, r13
    r12 = v16045;

    // 0x1411c36ce: pop rbp
    rbp = v2057;

    // 0x14042ddc2: mov rsp, r12
    rsp = v16794;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16058;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16071;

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
    r9 = v16084;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15286;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v16108;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15691;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15831;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16295;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14011ab5c: mov rsi, r8
    rsi = v16828;

    // 0x14011ab6e: imul r8, rax
    r8 = t356;

    // 0x14011ab72: mov rdi, r8
    rdi = v17019;

    // 0x14011ab75: shr rdi, 0x20
    rdi = t357;

    // 0x14011ab79: mov rcx, r8
    rcx = v17019;

    // 0x14011ab7c: shr rcx, 0x3c
    rcx = t358;

    // 0x14011ab80: shr rdi, cl
    rdi = t359;

    // 0x14011ab88: xor rdi, r8
    rdi = t360;

    // 0x14011ab8b: imul rdi, rax
    rdi = t361;

    // 0x14011ab8f: xor rdi, rsi
    rdi = t362;

    // 0x14011ab9c: imul rax, rdi
    rax = t363;

    // 0x14011abaa: xor rbx, rsi
    rbx = t364;

    // 0x14011abad: xor rbx, rax
    rbx = t365;

    // 0x14011abb0: imul edx, edi, 0x7b3d69da
    rdx = t366;

    // 0x14011abb6: xor edx, 0x646a61d9
    rdx = t367;

    // 0x14011abc6: imul r14, rdi
    r14 = t368;

    // 0x14011abd1: sub rax, r14
    rax = t369;

    // 0x14011abd4: mov rcx, rbx
    rcx = v17092;

    // 0x14011abd7: call rax
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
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
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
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
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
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
    *(uint8_t*)0x7fff001feecf = t391;
    *(uint8_t*)0x7fff001feece = t392;
    *(uint8_t*)0x7fff001feecd = t393;
    *(uint8_t*)0x7fff001feecc = t394;
    *(uint8_t*)0x7fff001feecb = t395;
    *(uint8_t*)0x7fff001feeca = t396;
    *(uint8_t*)0x7fff001feec9 = t397;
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
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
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
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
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
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t440;
    *(uint8_t*)0x7fff001fef9e = t441;
    *(uint8_t*)0x7fff001fef9d = t442;
    *(uint8_t*)0x7fff001fef9c = t443;
    *(uint8_t*)0x7fff001fef9b = t444;
    *(uint8_t*)0x7fff001fef9a = t445;
    *(uint8_t*)0x7fff001fef99 = t446;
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
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140405684: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f1ebb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f1ecc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411c0f0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411c0f2a: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x40;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x3d;
    *(uint64_t*)0x7fff001fec00 = v2794;

    // 0x1411c0f5a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa5cdb94949e41bcf;

    // 0x1411c0f63: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2837;

    // 0x1411c0f76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa5cdb94949e41bd0;

    // 0x1411c0f7f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2869;

    // 0x1411c0fb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65ae601ce5335bb8;

    // 0x1411c0fe1: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v2937;

    // 0x1411c0ff1: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3005;

    // 0x1411c1039: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3082;

    // 0x1411c1057: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = t454;
    *(uint8_t*)0x7fff001fec0e = t455;
    *(uint8_t*)0x7fff001fec0d = t456;
    *(uint8_t*)0x7fff001fec0c = t457;
    *(uint8_t*)0x7fff001fec0b = t458;
    *(uint8_t*)0x7fff001fec0a = t459;
    *(uint8_t*)0x7fff001fec09 = t460;
    *(uint64_t*)0x7fff001fec08 = v2807;

    // 0x1411c106e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9e140c97262b16ae;

    // 0x1411c1074: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x1411c107e: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3157;

    // 0x1411c10ca: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v3245;

    // 0x1411c10d3: mov ecx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x1411c10d5: and ecx, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1411c10d7: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = t470;
    *(uint8_t*)0x7fff001fece2 = t471;
    *(uint8_t*)0x7fff001fece1 = t472;
    *(uint8_t*)0x7fff001fece0 = t473;
    *(uint32_t*)0x7fff001fece0 = v3269;

    // 0x1411c10e5: mov edi, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1411c10e7: and edi, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1411c10e9: lea r15d, [rdx + rcx]
    *(bytes<0>*)<sym> = t476;

    // 0x1411c10ed: and r15d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1411c10f7: mov esi, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1411c10fa: and esi, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1411c1102: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t480;
    *(uint8_t*)0x7fff001fec26 = t481;
    *(uint8_t*)0x7fff001fec25 = t482;
    *(uint8_t*)0x7fff001fec24 = t483;
    *(uint8_t*)0x7fff001fec23 = t484;
    *(uint8_t*)0x7fff001fec22 = t485;
    *(uint8_t*)0x7fff001fec21 = t486;
    *(uint64_t*)0x7fff001fec20 = v3123;

    // 0x1411c110d: mov edx, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x1411c1110: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = t488;
    *(uint8_t*)0x7fff001fec16 = t489;
    *(uint8_t*)0x7fff001fec15 = t490;
    *(uint8_t*)0x7fff001fec14 = t491;
    *(uint8_t*)0x7fff001fec13 = t492;
    *(uint8_t*)0x7fff001fec12 = t493;
    *(uint8_t*)0x7fff001fec11 = t494;
    *(uint64_t*)0x7fff001fec10 = v3343;

    // 0x1411c1117: and edx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1411c111f: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = t496;
    *(uint8_t*)0x7fff001fecde = t497;
    *(uint8_t*)0x7fff001fecdd = t498;
    *(uint8_t*)0x7fff001fecdc = t499;
    *(uint32_t*)0x7fff001fecdc = v3364;

    // 0x1411c1127: cmp edi, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1411c112d: lea edi, [rdx + r9]
    *(bytes<0>*)<sym> = t501;

    // 0x1411c1131: add r8d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x1411c113e: and ebx, r13d
    *(bytes<0>*)<sym> = t503;

    // 0x1411c114c: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = t504;
    *(uint8_t*)0x7fff001fec1e = t505;
    *(uint8_t*)0x7fff001fec1d = t506;
    *(uint8_t*)0x7fff001fec1c = t507;
    *(uint8_t*)0x7fff001fec1b = t508;
    *(uint8_t*)0x7fff001fec1a = t509;
    *(uint8_t*)0x7fff001fec19 = t510;
    *(uint64_t*)0x7fff001fec18 = v3443;

    // 0x1411c1153: add ecx, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x1411c1159: cmp esi, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x1411c1161: test edi, 0xffffff
    *(bytes<0>*)<sym> = t513;

    // 0x1411c116b: and esi, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1411c116d: or esi, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1411c1170: add esi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1411c1186: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t517;
    *(uint8_t*)0x7fff001fed4e = t518;
    *(uint8_t*)0x7fff001fed4d = t519;
    *(uint8_t*)0x7fff001fed4c = t520;
    *(uint8_t*)0x7fff001fed4b = t521;
    *(uint8_t*)0x7fff001fed4a = t522;
    *(uint8_t*)0x7fff001fed49 = t523;
    *(uint64_t*)0x7fff001fed48 = v3544;

    // 0x1411c1194: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t524;
    *(uint8_t*)0x7fff001fedb6 = t525;
    *(uint8_t*)0x7fff001fedb5 = t526;
    *(uint8_t*)0x7fff001fedb4 = t527;
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint64_t*)0x7fff001fedb0 = v3570;

    // 0x1411c11a0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3585;

    // 0x1411c11b5: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3600;

    // 0x1411c11d5: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3643;

    // 0x1411c11fb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3677;

    // 0x1411c1202: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0xea;

    // 0x1411c120b: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1411c1235: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3745;

    // 0x1411c1242: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3812;

    // 0x1411c1256: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3850;

    // 0x1411c126d: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1277: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c129f: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1411c12be: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1411c12d9: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1411c1314: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4124;

    // 0x1411c131b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4144;

    // 0x1411c1324: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1352: cmp dword ptr [rbp - 0xb8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c135c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c136c: cmp word ptr [rbp - 0x88], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c137d: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c138c: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1398: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1414: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xdf7d;

    // 0x1411c1425: mov dword ptr [rbp - 0x88], edi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1411c1435: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c143c: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1453: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4599;

    // 0x1411c14a3: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x3359;

    // 0x1411c14a8: cmp di, bx
    *(bytes<0>*)<sym> = 0xfefc;

    // 0x1411c151d: cmp dword ptr [rbp - 0x88], 0x3d85
    *(bytes<0>*)<sym> = 0xffffc27b;

    // 0x1411c1540: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xbd85;

    // 0x1411c154f: test ax, ax
    *(bytes<0>*)<sym> = 0x20;

    // 0x1411c1558: cmp cx, r12w
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1411c1582: cmp r9w, cx
    *(bytes<0>*)<sym> = 0xe400;

    // 0x1411c1589: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c15b9: cmp cx, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x2;

    // 0x1411c15c7: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c166e: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xff36d000;

    // 0x1411c167c: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1684: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c169e: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xffbbd000;

    // 0x1411c16b7: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xfea5;

    // 0x1411c16df: cmp si, cx
    *(bytes<0>*)<sym> = 0xaba0;

    // 0x1411c16ee: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xfe;
    *(uint8_t*)0x7fff001fed46 = 0x43;
    *(uint8_t*)0x7fff001fed45 = 0xe8;
    *(uint8_t*)0x7fff001fed44 = 0xd7;
    *(uint8_t*)0x7fff001fed43 = 0xab;
    *(uint8_t*)0x7fff001fed42 = 0xd;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v5658;

    // 0x1411c16f9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v5671;

    // 0x1411c1701: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t538;
    *(uint8_t*)0x7fff001fee1e = t539;
    *(uint8_t*)0x7fff001fee1d = t540;
    *(uint8_t*)0x7fff001fee1c = t541;
    *(uint8_t*)0x7fff001fee1b = t542;
    *(uint8_t*)0x7fff001fee1a = t543;
    *(uint8_t*)0x7fff001fee19 = t544;
    *(uint64_t*)0x7fff001fee18 = v5684;

    // 0x1411c170d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v5699;

    // 0x1411c171b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t552;
    *(uint8_t*)0x7fff001fed26 = t553;
    *(uint8_t*)0x7fff001fed25 = t554;
    *(uint8_t*)0x7fff001fed24 = t555;
    *(uint8_t*)0x7fff001fed23 = t556;
    *(uint8_t*)0x7fff001fed22 = t557;
    *(uint8_t*)0x7fff001fed21 = t558;
    *(uint64_t*)0x7fff001fed20 = v5712;

    // 0x1411c1729: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t559;
    *(uint8_t*)0x7fff001fedce = t560;
    *(uint8_t*)0x7fff001fedcd = t561;
    *(uint8_t*)0x7fff001fedcc = t562;
    *(uint8_t*)0x7fff001fedcb = t563;
    *(uint8_t*)0x7fff001fedca = t564;
    *(uint8_t*)0x7fff001fedc9 = t565;
    *(uint64_t*)0x7fff001fedc8 = v5725;

    // 0x1411c1734: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5738;

    // 0x1411c1742: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t566;
    *(uint8_t*)0x7fff001fec46 = t567;
    *(uint8_t*)0x7fff001fec45 = t568;
    *(uint8_t*)0x7fff001fec44 = t569;
    *(uint8_t*)0x7fff001fec43 = t570;
    *(uint8_t*)0x7fff001fec42 = t571;
    *(uint8_t*)0x7fff001fec41 = t572;
    *(uint64_t*)0x7fff001fec40 = v5751;

    // 0x1411c1768: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x11;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5770;

    // 0x1411c1780: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5822;

    // 0x1411c17b1: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t573;

    // 0x1411c17cf: cmp bl, sil
    *(bytes<0>*)<sym> = t574;

    // 0x1411c17d8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c17e4: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5987;

    // 0x1411c188f: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t575;
    *(uint8_t*)0x7fff001fecd6 = t576;
    *(uint8_t*)0x7fff001fecd5 = t577;
    *(uint8_t*)0x7fff001fecd4 = t578;
    *(uint8_t*)0x7fff001fecd3 = t579;
    *(uint8_t*)0x7fff001fecd2 = t580;
    *(uint8_t*)0x7fff001fecd1 = t581;
    *(uint64_t*)0x7fff001fecd0 = v6056;

    // 0x1411c18c8: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = t582;
    *(uint8_t*)0x7fff001fec3e = t583;
    *(uint8_t*)0x7fff001fec3d = t584;
    *(uint8_t*)0x7fff001fec3c = t585;
    *(uint8_t*)0x7fff001fec3b = t586;
    *(uint8_t*)0x7fff001fec3a = t587;
    *(uint8_t*)0x7fff001fec39 = t588;
    *(uint64_t*)0x7fff001fec38 = v6256;

    // 0x1411c191e: cmp r9, rax
    *(bytes<0>*)<sym> = t589;

    // 0x1411c1929: and eax, esi
    *(bytes<0>*)<sym> = t590;

    // 0x1411c192b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v6373;

    // 0x1411c1944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6399;

    // 0x1411c19ac: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c19d3: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c19da: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c1a5d: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x37;
    *(uint8_t*)0x7fff001fec4e = 0xa6;
    *(uint8_t*)0x7fff001fec4d = 0xa3;
    *(uint8_t*)0x7fff001fec4c = 0x49;
    *(uint8_t*)0x7fff001fec4b = 0x36;
    *(uint8_t*)0x7fff001fec4a = 0x22;
    *(uint8_t*)0x7fff001fec49 = 0x60;
    *(uint64_t*)0x7fff001fec48 = v6764;

    // 0x1411c1ae2: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6473;

    // 0x1411c1b11: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x24;
    *(uint8_t*)0x7fff001fec76 = 0x1d;
    *(uint8_t*)0x7fff001fec75 = 0xdc;
    *(uint8_t*)0x7fff001fec74 = 0xd6;
    *(uint8_t*)0x7fff001fec73 = 0x24;
    *(uint8_t*)0x7fff001fec72 = 0x3d;
    *(uint8_t*)0x7fff001fec71 = 0x9;
    *(uint64_t*)0x7fff001fec70 = v6966;

    // 0x1411c1b34: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7020;

    // 0x1411c1b77: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x78;
    *(uint8_t*)0x7fff001fec7e = 0x12;
    *(uint8_t*)0x7fff001fec7d = 0xf0;
    *(uint8_t*)0x7fff001fec7c = 0x45;
    *(uint8_t*)0x7fff001fec7b = 0x28;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0x27;
    *(uint64_t*)0x7fff001fec78 = v7093;

    // 0x1411c1bc5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3f180801aa3fa836;

    // 0x1411c1bcb: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7209;

    // 0x1411c1be5: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v6655;

    // 0x1411c1c1a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4bd7c9ce6514d524;

    // 0x1411c1c20: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7317;

    // 0x1411c1c66: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6054365cdeb53b30;

    // 0x1411c1c6d: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7419;

    // 0x1411c1ca8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7478;

    // 0x1411c1d9c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7756;

    // 0x1411c1db5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7789;

    // 0x1411c1de8: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xe0;
    *(uint8_t*)0x7fff001fec5e = 0xf5;
    *(uint8_t*)0x7fff001fec5d = 0x98;
    *(uint8_t*)0x7fff001fec5c = 0x12;
    *(uint8_t*)0x7fff001fec5b = 0xed;
    *(uint8_t*)0x7fff001fec5a = 0x85;
    *(uint8_t*)0x7fff001fec59 = 0x9a;
    *(uint64_t*)0x7fff001fec58 = v7858;

    // 0x1411c1e10: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t598;
    *(uint8_t*)0x7fff001fed7e = t599;
    *(uint8_t*)0x7fff001fed7d = t600;
    *(uint8_t*)0x7fff001fed7c = t601;
    *(uint8_t*)0x7fff001fed7b = t602;
    *(uint8_t*)0x7fff001fed7a = t603;
    *(uint8_t*)0x7fff001fed79 = t604;
    *(uint64_t*)0x7fff001fed78 = v7916;

    // 0x1411c1f29: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8219;

    // 0x1411c1f3b: and eax, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x1411c1f70: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t606;
    *(uint8_t*)0x7fff001fec9e = t607;
    *(uint8_t*)0x7fff001fec9d = t608;
    *(uint8_t*)0x7fff001fec9c = t609;
    *(uint8_t*)0x7fff001fec9b = t610;
    *(uint8_t*)0x7fff001fec9a = t611;
    *(uint8_t*)0x7fff001fec99 = t612;
    *(uint64_t*)0x7fff001fec98 = v8310;

    // 0x1411c1fad: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t613;
    *(uint8_t*)0x7fff001fed6e = t614;
    *(uint8_t*)0x7fff001fed6d = t615;
    *(uint8_t*)0x7fff001fed6c = t616;
    *(uint8_t*)0x7fff001fed6b = t617;
    *(uint8_t*)0x7fff001fed6a = t618;
    *(uint8_t*)0x7fff001fed69 = t619;
    *(uint64_t*)0x7fff001fed68 = v8257;

    // 0x1411c1fbb: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t620;
    *(uint8_t*)0x7fff001feca6 = t621;
    *(uint8_t*)0x7fff001feca5 = t622;
    *(uint8_t*)0x7fff001feca4 = t623;
    *(uint8_t*)0x7fff001feca3 = t624;
    *(uint8_t*)0x7fff001feca2 = t625;
    *(uint8_t*)0x7fff001feca1 = t626;
    *(uint64_t*)0x7fff001feca0 = v8429;

    // 0x1411c1fee: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t627;
    *(uint8_t*)0x7fff001fedbe = t628;
    *(uint8_t*)0x7fff001fedbd = t629;
    *(uint8_t*)0x7fff001fedbc = t630;
    *(uint8_t*)0x7fff001fedbb = t631;
    *(uint8_t*)0x7fff001fedba = t632;
    *(uint8_t*)0x7fff001fedb9 = t633;
    *(uint64_t*)0x7fff001fedb8 = v8474;

    // 0x1411c2022: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8538;

    // 0x1411c2039: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t634;
    *(uint8_t*)0x7fff001fed76 = t635;
    *(uint8_t*)0x7fff001fed75 = t636;
    *(uint8_t*)0x7fff001fed74 = t637;
    *(uint8_t*)0x7fff001fed73 = t638;
    *(uint8_t*)0x7fff001fed72 = t639;
    *(uint8_t*)0x7fff001fed71 = t640;
    *(uint64_t*)0x7fff001fed70 = v8584;

    // 0x1411c204a: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t641;
    *(uint8_t*)0x7fff001fecae = t642;
    *(uint8_t*)0x7fff001fecad = t643;
    *(uint8_t*)0x7fff001fecac = t644;
    *(uint8_t*)0x7fff001fecab = t645;
    *(uint8_t*)0x7fff001fecaa = t646;
    *(uint8_t*)0x7fff001feca9 = t647;
    *(uint64_t*)0x7fff001feca8 = v8614;

    // 0x1411c20ba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t648;
    *(uint8_t*)0x7fff001fee1e = t649;
    *(uint8_t*)0x7fff001fee1d = t650;
    *(uint8_t*)0x7fff001fee1c = t651;
    *(uint8_t*)0x7fff001fee1b = t652;
    *(uint8_t*)0x7fff001fee1a = t653;
    *(uint8_t*)0x7fff001fee19 = t654;
    *(uint64_t*)0x7fff001fee18 = v8744;

    // 0x1411c20d2: mov ebx, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x1411c20d5: and ebx, r13d
    *(bytes<0>*)<sym> = t656;

    // 0x1411c20d8: mov eax, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x1411c20db: and eax, 0x2f17abe
    *(bytes<0>*)<sym> = t657;

    // 0x1411c20e0: add eax, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1411c20e2: lea ecx, [r11 + 0x6f17abe]
    *(bytes<0>*)<sym> = t659;

    // 0x1411c20e9: and ecx, r13d
    *(bytes<0>*)<sym> = t660;

    // 0x1411c20ec: neg eax
    *(bytes<0>*)<sym> = t661;

    // 0x1411c20ee: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t662;

    // 0x1411c20f2: add r9d, 0x6f17abe
    *(bytes<0>*)<sym> = t663;

    // 0x1411c20f9: and r9d, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x1411c2103: mov r10d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x1411c2106: and r10d, r13d
    *(bytes<0>*)<sym> = t666;

    // 0x1411c2110: and eax, 0x37f4243
    *(bytes<0>*)<sym> = t667;

    // 0x1411c2117: cmp r9d, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1411c211e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x1411c2120: adc edx, 0x5bfa121
    *(bytes<0>*)<sym> = t670;

    // 0x1411c2128: sub ebx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x1411c212a: sub ebx, edi
    *(bytes<0>*)<sym> = t672;

    // 0x1411c2135: and ecx, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x1411c2138: and edx, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x1411c2146: and r11d, 0x16f
    *(bytes<0>*)<sym> = t675;

    // 0x1411c214d: add eax, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1411c214f: neg eax
    *(bytes<0>*)<sym> = t677;

    // 0x1411c2153: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t678;

    // 0x1411c215b: and ebx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x1411c215f: cmp ecx, edx
    *(bytes<0>*)<sym> = t680;

    // 0x1411c2173: mov byte ptr [rdi + rcx], r12b
    *(uint8_t*)0x7fff001febf8 = t681;
    *(uint8_t*)0x7fff001febf8 = t681;

    // 0x1411c2177: or eax, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x1411c2179: add eax, r11d
    *(bytes<0>*)<sym> = t683;

    // 0x1411c217c: cmp edx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1411c218d: movzx ecx, byte ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t685;

    // 0x1411c2196: sub r13d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1411c21a6: add r13d, 0x2b7
    *(bytes<0>*)<sym> = t687;

    // 0x1411c220e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t688;
    *(uint8_t*)0x7fff001fed26 = t689;
    *(uint8_t*)0x7fff001fed25 = t690;
    *(uint8_t*)0x7fff001fed24 = t691;
    *(uint8_t*)0x7fff001fed23 = t692;
    *(uint8_t*)0x7fff001fed22 = t693;
    *(uint8_t*)0x7fff001fed21 = t694;
    *(uint64_t*)0x7fff001fed20 = v9268;

    // 0x1411c2231: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t695;
    *(uint8_t*)0x7fff001fed4e = t696;
    *(uint8_t*)0x7fff001fed4d = t697;
    *(uint8_t*)0x7fff001fed4c = t698;
    *(uint8_t*)0x7fff001fed4b = t699;
    *(uint8_t*)0x7fff001fed4a = t700;
    *(uint8_t*)0x7fff001fed49 = t701;
    *(uint64_t*)0x7fff001fed48 = v9301;

    // 0x1411c2250: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t702;
    *(uint8_t*)0x7fff001fecb6 = t703;
    *(uint8_t*)0x7fff001fecb5 = t704;
    *(uint8_t*)0x7fff001fecb4 = t705;
    *(uint8_t*)0x7fff001fecb3 = t706;
    *(uint8_t*)0x7fff001fecb2 = t707;
    *(uint8_t*)0x7fff001fecb1 = t708;
    *(uint64_t*)0x7fff001fecb0 = v9093;

    // 0x1411c2257: add edi, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x1411c225c: and esi, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x1411c225e: add esi, esi
    *(bytes<0>*)<sym> = t711;

    // 0x1411c2262: sub edi, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1411c227a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t713;
    *(uint8_t*)0x7fff001fedbe = t714;
    *(uint8_t*)0x7fff001fedbd = t715;
    *(uint8_t*)0x7fff001fedbc = t716;
    *(uint8_t*)0x7fff001fedbb = t717;
    *(uint8_t*)0x7fff001fedba = t718;
    *(uint8_t*)0x7fff001fedb9 = t719;
    *(uint64_t*)0x7fff001fedb8 = v9425;

    // 0x1411c2285: and ecx, edx
    *(bytes<0>*)<sym> = t720;

    // 0x1411c2287: and edi, edx
    *(bytes<0>*)<sym> = t721;

    // 0x1411c2289: cmp ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1411c228e: adc eax, 0
    *(bytes<0>*)<sym> = t723;

    // 0x1411c2291: cmp ecx, edi
    *(bytes<0>*)<sym> = t724;

    // 0x1411c2293: sbb eax, 0
    *(bytes<0>*)<sym> = t725;

    // 0x1411c2399: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9677;

    // 0x1411c23d0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t726;
    *(uint8_t*)0x7fff001fed2e = t727;
    *(uint8_t*)0x7fff001fed2d = t728;
    *(uint8_t*)0x7fff001fed2c = t729;
    *(uint8_t*)0x7fff001fed2b = t730;
    *(uint8_t*)0x7fff001fed2a = t731;
    *(uint8_t*)0x7fff001fed29 = t732;
    *(uint64_t*)0x7fff001fed28 = v9853;

    // 0x1411c23da: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t733;
    *(uint8_t*)0x7fff001fed1e = t734;
    *(uint8_t*)0x7fff001fed1d = t735;
    *(uint8_t*)0x7fff001fed1c = t736;
    *(uint8_t*)0x7fff001fed1b = t737;
    *(uint8_t*)0x7fff001fed1a = t738;
    *(uint8_t*)0x7fff001fed19 = t739;
    *(uint64_t*)0x7fff001fed18 = v9868;

    // 0x1411c23eb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9889;

    // 0x1411c23f2: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0xe;
    *(uint8_t*)0x7fff001fed36 = 0x3b;
    *(uint8_t*)0x7fff001fed35 = 0x9;
    *(uint8_t*)0x7fff001fed34 = 0xd2;
    *(uint64_t*)0x7fff001fed30 = v9746;

    // 0x1411c2413: mov dword ptr [rbp - 0x80], r14d
    *(uint32_t*)0x7fff001fedb0 = 0x5d6;

    // 0x1411c241e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x91;
    *(uint8_t*)0x7fff001fedfe = 0xd4;
    *(uint8_t*)0x7fff001fedfd = 0xee;
    *(uint8_t*)0x7fff001fedfc = 0x13;
    *(uint64_t*)0x7fff001fedf8 = v9765;

    // 0x1411c2443: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x1b;

    // 0x1411c244e: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1411c2456: cmp dil, dl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1411c246f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10116;

    // 0x1411c24ae: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c24bf: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2551: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10467;

    // 0x1411c2570: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10508;

    // 0x1411c258e: cmp ax, si
    *(bytes<0>*)<sym> = 0x992e;

    // 0x1411c25bb: cmp dword ptr [rbp - 0x5c], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c25c2: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c25e0: cmp word ptr [rbp - 0x58], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c25f3: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2603: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2612: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2661: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10914;

    // 0x1411c2675: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x3425;

    // 0x1411c2682: cmp ax, si
    *(bytes<0>*)<sym> = 0xcbdb;

    // 0x1411c2690: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11005;

    // 0x1411c2734: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11264;

    // 0x1411c2772: mov dword ptr [rbp - 0x134], edi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1411c2783: mov dword ptr [rbp - 0x12c], r13d
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x4d;
    *(uint32_t*)0x7fff001fed04 = 0x4d;

    // 0x1411c2799: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1411c27ba: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1411c27c7: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c27eb: cmp word ptr [rbp - 0x30], r10w
    *(bytes<0>*)<sym> = 0x1200;

    // 0x1411c280f: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x9b;
    *(uint32_t*)0x7fff001fed0c = 0x9b;

    // 0x1411c282c: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1411c283a: cmp word ptr [rbp - 4], cx
    *(bytes<0>*)<sym> = 0x992e;

    // 0x1411c2841: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1411c2849: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2861: mov dword ptr [rbp - 0x5c], r11d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x1;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0x4b;
    *(uint32_t*)0x7fff001fedd4 = 0x1684b;

    // 0x1411c2872: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1411c28ba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11876;

    // 0x1411c28cc: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x34;
    *(uint8_t*)0x7fff001fed10 = 0x25;
    *(uint32_t*)0x7fff001fed10 = 0x3425;

    // 0x1411c28d9: mov dword ptr [rbp - 0x11c], r9d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x34;
    *(uint8_t*)0x7fff001fed14 = 0x25;
    *(uint32_t*)0x7fff001fed14 = 0x3425;

    // 0x1411c28f2: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x34;
    *(uint8_t*)0x7fff001fece8 = 0xd2;
    *(uint32_t*)0x7fff001fece8 = 0x34d2;

    // 0x1411c290f: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x192e;

    // 0x1411c2917: mov dword ptr [rbp - 0x14c], esi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x1411c2920: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0xb4;
    *(uint64_t*)0x7fff001fecb8 = v12028;

    // 0x1411c2929: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfc00;

    // 0x1411c2930: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1411c2965: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1411c2981: cmp ax, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c29aa: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1411c29b5: cmp ax, word ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = 0xff65;

    // 0x1411c29bf: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1411c29c7: cmp word ptr [rbp - 0x30], r10w
    *(bytes<0>*)<sym> = 0xf500;

    // 0x1411c2a04: cmp word ptr [rbp - 0x13c], si
    *(bytes<0>*)<sym> = 0xcbdb;

    // 0x1411c2a1b: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x3425;

    // 0x1411c2a29: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2a34: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2a67: cmp ax, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2a85: cmp ax, word ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2a94: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x9b;

    // 0x1411c2b09: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x3426;

    // 0x1411c2b2a: cmp r8w, si
    *(bytes<0>*)<sym> = 0xcbda;

    // 0x1411c2b35: cmp r10w, si
    *(bytes<0>*)<sym> = 0xb7f5;

    // 0x1411c2b3d: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x480b;

    // 0x1411c2b59: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12866;

    // 0x1411c2ba9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12989;

    // 0x1411c2baf: cmp bx, cx
    *(bytes<0>*)<sym> = 0xf0bd;

    // 0x1411c2bbc: cmp ax, cx
    *(bytes<0>*)<sym> = 0xf77c;

    // 0x1411c2c7e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v13287;

    // 0x1411c2c8b: cmp cx, r14w
    *(bytes<0>*)<sym> = 0xb78c;

    // 0x1411c2cc4: cmp dword ptr [rbp - 0x40], r8d
    *(bytes<0>*)<sym> = 0xff8a2000;

    // 0x1411c2ccb: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffa32000;

    // 0x1411c2cfc: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x1411c2d0e: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x9;

    // 0x1411c2d1f: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x1411c2d2b: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x7ff0;

    // 0x1411c2d7f: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3b;
    *(uint32_t*)0x7fff001fedc0 = 0x3b86;

    // 0x1411c2d8b: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x1ccd;

    // 0x1411c2d9a: cmp cx, di
    *(bytes<0>*)<sym> = 0xe333;

    // 0x1411c2da7: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x2;

    // 0x1411c2dbe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13826;

    // 0x1411c2deb: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1411c2e01: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x40;

    // 0x1411c2e30: mov dword ptr [rbp - 0x28], r10d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x11;

    // 0x1411c2e41: mov dword ptr [rbp - 0x40], r11d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x2a;

    // 0x1411c2e4e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1411c2e53: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1411c2e68: mov dword ptr [rbp - 8], r11d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1411c2e78: mov dword ptr [rbp - 0xf8], r10d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1411c2e8b: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2ea8: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1411c2eb1: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2ed1: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1411c2eda: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3;
    *(uint32_t*)0x7fff001fee00 = 0x340;

    // 0x1411c2eee: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1411c2f2f: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint8_t*)0x7fff001fedd0 = 0x55;
    *(uint32_t*)0x7fff001fedd0 = 0x455;

    // 0x1411c2f35: mov dword ptr [rbp - 0xa4], r11d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1411c2f3f: mov dword ptr [rbp - 0x1c], r10d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x24;
    *(uint8_t*)0x7fff001fee14 = 0x55;
    *(uint32_t*)0x7fff001fee14 = 0x2455;

    // 0x1411c2f58: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x78;
    *(uint64_t*)0x7fff001fede0 = v14432;

    // 0x1411c2f65: cmp di, r9w
    *(bytes<0>*)<sym> = 0xc797;

    // 0x1411c2f6c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14476;

    // 0x1411c2f72: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2fae: cmp ax, word ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c2fc4: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c300b: cmp si, word ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0xfbab;

    // 0x1411c3013: cmp word ptr [rbp - 0x60], r12w
    *(bytes<0>*)<sym> = 0x455;

    // 0x1411c302e: cmp cx, word ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411c3036: cmp si, cx
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1411c306d: add eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x1411c306f: add eax, esi
    *(bytes<0>*)<sym> = t741;

    // 0x1411c3071: and edx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x1411c3076: add edx, edx
    *(bytes<0>*)<sym> = t743;

    // 0x1411c307b: sub eax, edx
    *(bytes<0>*)<sym> = t744;

    // 0x1411c3090: and r10d, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x1411c3093: and eax, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x1411c3097: cmp r9d, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x1411c30ab: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14958;

    // 0x1411c30b9: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x27;

    // 0x1411c30d7: cmp r12w, bx
    *(bytes<0>*)<sym> = 0xffd9;

    // 0x1411c30e2: cmp r14w, bx
    *(bytes<0>*)<sym> = 0xffde;

    // 0x1411c30e9: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x22;

    // 0x1411c3112: add edx, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x1411c3114: cmp r10d, eax
    *(bytes<0>*)<sym> = t749;

    // 0x1411c3119: sbb edi, 0
    *(bytes<0>*)<sym> = t750;

    // 0x1411c3128: test edx, edx
    *(bytes<0>*)<sym> = v15127;

    // 0x1411c312d: and ebx, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x1411c312f: cmp edx, edi
    *(bytes<0>*)<sym> = t752;

    // 0x1411c3135: movzx ecx, bx
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x1411c3201: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xff6536a7;

    // 0x1411c322d: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0xffb614ca;

    // 0x1411c3237: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x49eb36;

    // 0x1411c328f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t755;
    *(uint8_t*)0x7fff001fee26 = t756;
    *(uint8_t*)0x7fff001fee25 = t757;
    *(uint8_t*)0x7fff001fee24 = t758;
    *(uint8_t*)0x7fff001fee23 = t759;
    *(uint8_t*)0x7fff001fee22 = t760;
    *(uint8_t*)0x7fff001fee21 = t761;
    *(uint64_t*)0x7fff001fee20 = v15596;

    // 0x1411c33c1: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t762;

    // 0x1411c33cb: and r10d, r15d
    *(bytes<0>*)<sym> = t763;

    // 0x1411c33d7: cmp dword ptr [rbp - 0x150], r10d
    *(bytes<0>*)<sym> = t764;

    // 0x1411c33e1: add r14d, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x1411c33eb: add eax, r14d
    *(bytes<0>*)<sym> = t766;

    // 0x1411c33ee: and r15d, eax
    *(bytes<0>*)<sym> = t767;

    // 0x1411c33ff: add r11d, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t768;

    // 0x1411c3409: cmp dword ptr [rbp - 0x154], r13d
    *(bytes<0>*)<sym> = t769;

    // 0x1411c3429: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t770;
    *(uint8_t*)0x7fff001fee1e = t771;
    *(uint8_t*)0x7fff001fee1d = t772;
    *(uint8_t*)0x7fff001fee1c = t773;
    *(uint8_t*)0x7fff001fee1b = t774;
    *(uint8_t*)0x7fff001fee1a = t775;
    *(uint8_t*)0x7fff001fee19 = t776;
    *(uint64_t*)0x7fff001fee18 = v16032;

    // 0x1411c3434: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t770;
    *(uint8_t*)0x7fff001fee46 = t771;
    *(uint8_t*)0x7fff001fee45 = t772;
    *(uint8_t*)0x7fff001fee44 = t773;
    *(uint8_t*)0x7fff001fee43 = t774;
    *(uint8_t*)0x7fff001fee42 = t775;
    *(uint8_t*)0x7fff001fee41 = t776;
    *(uint64_t*)0x7fff001fee40 = v16032;

    // 0x1411c343f: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t777;
    *(uint8_t*)0x7fff001fee4e = t778;
    *(uint8_t*)0x7fff001fee4d = t779;
    *(uint8_t*)0x7fff001fee4c = t780;
    *(uint8_t*)0x7fff001fee4b = t781;
    *(uint8_t*)0x7fff001fee4a = t782;
    *(uint8_t*)0x7fff001fee49 = t783;
    *(uint64_t*)0x7fff001fee48 = v16058;

    // 0x1411c344a: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t784;
    *(uint8_t*)0x7fff001fee76 = t785;
    *(uint8_t*)0x7fff001fee75 = t786;
    *(uint8_t*)0x7fff001fee74 = t787;
    *(uint8_t*)0x7fff001fee73 = t788;
    *(uint8_t*)0x7fff001fee72 = t789;
    *(uint8_t*)0x7fff001fee71 = t790;
    *(uint64_t*)0x7fff001fee70 = v16071;

    // 0x1411c3452: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t791;
    *(uint8_t*)0x7fff001fef2e = t792;
    *(uint8_t*)0x7fff001fef2d = t793;
    *(uint8_t*)0x7fff001fef2c = t794;
    *(uint8_t*)0x7fff001fef2b = t795;
    *(uint8_t*)0x7fff001fef2a = t796;
    *(uint8_t*)0x7fff001fef29 = t797;
    *(uint64_t*)0x7fff001fef28 = v16084;

    // 0x1411c3459: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t798;
    *(uint8_t*)0x7fff001fef36 = t799;
    *(uint8_t*)0x7fff001fef35 = t800;
    *(uint8_t*)0x7fff001fef34 = t801;
    *(uint8_t*)0x7fff001fef33 = t802;
    *(uint8_t*)0x7fff001fef32 = t803;
    *(uint8_t*)0x7fff001fef31 = t804;
    *(uint64_t*)0x7fff001fef30 = v15286;

    // 0x1411c3464: mov qword ptr [r13 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t805;
    *(uint8_t*)0x7fff001fef4e = t806;
    *(uint8_t*)0x7fff001fef4d = t807;
    *(uint8_t*)0x7fff001fef4c = t808;
    *(uint8_t*)0x7fff001fef4b = t809;
    *(uint8_t*)0x7fff001fef4a = t810;
    *(uint8_t*)0x7fff001fef49 = t811;
    *(uint64_t*)0x7fff001fef48 = v16108;

    // 0x1411c346b: mov qword ptr [r13 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15691;

    // 0x1411c3476: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t812;
    *(uint8_t*)0x7fff001fef96 = t813;
    *(uint8_t*)0x7fff001fef95 = t814;
    *(uint8_t*)0x7fff001fef94 = t815;
    *(uint8_t*)0x7fff001fef93 = t816;
    *(uint8_t*)0x7fff001fef92 = t817;
    *(uint8_t*)0x7fff001fef91 = t818;
    *(uint64_t*)0x7fff001fef90 = v15831;

    // 0x1411c347f: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t819;

    // 0x1411c3489: and edx, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x1411c348b: or edx, r15d
    *(bytes<0>*)<sym> = t821;

    // 0x1411c348e: add edx, r11d
    *(bytes<0>*)<sym> = t822;

    // 0x1411c34f0: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t823;
    *(uint8_t*)0x7fff001fefb6 = t824;
    *(uint8_t*)0x7fff001fefb5 = t825;
    *(uint8_t*)0x7fff001fefb4 = t826;
    *(uint8_t*)0x7fff001fefb3 = t827;
    *(uint8_t*)0x7fff001fefb2 = t828;
    *(uint8_t*)0x7fff001fefb1 = t829;
    *(uint64_t*)0x7fff001fefb0 = v16295;

    // 0x1411c35b9: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v16496;

    // 0x1411c35e1: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v16539;

    // 0x1411c35f2: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v16558;

    // 0x1411c3600: mov qword ptr [r13 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v16571;

    // 0x14042ddc5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14042ddca;

    // 0x14042ddd2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14042ddd6;

    // 0x14011ab4c: push r15
    *(uint8_t*)0x7fff001feff7 = t844;
    *(uint8_t*)0x7fff001feff6 = t845;
    *(uint8_t*)0x7fff001feff5 = t846;
    *(uint8_t*)0x7fff001feff4 = t847;
    *(uint8_t*)0x7fff001feff3 = t848;
    *(uint8_t*)0x7fff001feff2 = t849;
    *(uint8_t*)0x7fff001feff1 = t850;
    *(uint64_t*)0x7fff001feff0 = v16858;

    // 0x14011ab4e: push r14
    *(uint8_t*)0x7fff001fefef = t851;
    *(uint8_t*)0x7fff001fefee = t852;
    *(uint8_t*)0x7fff001fefed = t853;
    *(uint8_t*)0x7fff001fefec = t854;
    *(uint8_t*)0x7fff001fefeb = t855;
    *(uint8_t*)0x7fff001fefea = t856;
    *(uint8_t*)0x7fff001fefe9 = t857;
    *(uint64_t*)0x7fff001fefe8 = v16834;

    // 0x14011ab50: push r13
    *(uint8_t*)0x7fff001fefe7 = t858;
    *(uint8_t*)0x7fff001fefe6 = t859;
    *(uint8_t*)0x7fff001fefe5 = t860;
    *(uint8_t*)0x7fff001fefe4 = t861;
    *(uint8_t*)0x7fff001fefe3 = t862;
    *(uint8_t*)0x7fff001fefe2 = t863;
    *(uint8_t*)0x7fff001fefe1 = t864;
    *(uint64_t*)0x7fff001fefe0 = v16856;

    // 0x14011ab52: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16832;

    // 0x14011ab54: push rsi
    *(uint8_t*)0x7fff001fefd7 = t865;
    *(uint8_t*)0x7fff001fefd6 = t866;
    *(uint8_t*)0x7fff001fefd5 = t867;
    *(uint8_t*)0x7fff001fefd4 = t868;
    *(uint8_t*)0x7fff001fefd3 = t869;
    *(uint8_t*)0x7fff001fefd2 = t870;
    *(uint8_t*)0x7fff001fefd1 = t871;
    *(uint64_t*)0x7fff001fefd0 = v16842;

    // 0x14011ab55: push rdi
    *(uint8_t*)0x7fff001fefcf = t872;
    *(uint8_t*)0x7fff001fefce = t873;
    *(uint8_t*)0x7fff001fefcd = t874;
    *(uint8_t*)0x7fff001fefcc = t875;
    *(uint8_t*)0x7fff001fefcb = t876;
    *(uint8_t*)0x7fff001fefca = t877;
    *(uint8_t*)0x7fff001fefc9 = t878;
    *(uint64_t*)0x7fff001fefc8 = v16874;

    // 0x14011ab56: push rbp
    *(uint8_t*)0x7fff001fefc7 = t879;
    *(uint8_t*)0x7fff001fefc6 = t880;
    *(uint8_t*)0x7fff001fefc5 = t881;
    *(uint8_t*)0x7fff001fefc4 = t882;
    *(uint8_t*)0x7fff001fefc3 = t883;
    *(uint8_t*)0x7fff001fefc2 = t884;
    *(uint8_t*)0x7fff001fefc1 = t885;
    *(uint64_t*)0x7fff001fefc0 = v16864;

    // 0x14011ab57: push rbx
    *(uint8_t*)0x7fff001fefbf = t886;
    *(uint8_t*)0x7fff001fefbe = t887;
    *(uint8_t*)0x7fff001fefbd = t888;
    *(uint8_t*)0x7fff001fefbc = t889;
    *(uint8_t*)0x7fff001fefbb = t890;
    *(uint8_t*)0x7fff001fefba = t891;
    *(uint8_t*)0x7fff001fefb9 = t892;
    *(uint64_t*)0x7fff001fefb8 = v16872;

    // 0x14011ab5f: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fefb7 = t893;
    *(uint8_t*)0x7fff001fefb6 = t894;
    *(uint8_t*)0x7fff001fefb5 = t895;
    *(uint8_t*)0x7fff001fefb4 = t896;
    *(uint8_t*)0x7fff001fefb3 = t897;
    *(uint8_t*)0x7fff001fefb2 = t898;
    *(uint8_t*)0x7fff001fefb1 = t899;
    *(uint64_t*)0x7fff001fefb0 = v16822;

    // 0x14011ab83: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fefaf = t900;
    *(uint8_t*)0x7fff001fefae = t901;
    *(uint8_t*)0x7fff001fefad = t902;
    *(uint8_t*)0x7fff001fefac = t903;
    *(uint8_t*)0x7fff001fefab = t904;
    *(uint8_t*)0x7fff001fefaa = t905;
    *(uint8_t*)0x7fff001fefa9 = t906;
    *(uint64_t*)0x7fff001fefa8 = v16878;

    // 0x14011abb0: imul edx, edi, 0x7b3d69da
    *(bytes<0>*)<sym> = t907;

    // 0x14011abb6: xor edx, 0x646a61d9
    *(bytes<0>*)<sym> = t908;

    // 0x14011abd7: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x11;
    *(uint8_t*)0x7fff001fef59 = 0xab;
    *(uint64_t*)0x7fff001fef58 = 0x14011abd9;

    // 0x86282d3551fa9736: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t909;
    *(uint8_t*)0x86282d3551fa9736 = t909;

    // 0x86282d3551fa9738: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t910;
    *(uint8_t*)0x86282d3551fa9736 = t910;

    // 0x86282d3551fa973a: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t911;
    *(uint8_t*)0x86282d3551fa9736 = t911;

    // 0x86282d3551fa973c: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t912;
    *(uint8_t*)0x86282d3551fa9736 = t912;

    // 0x86282d3551fa973e: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t913;
    *(uint8_t*)0x86282d3551fa9736 = t913;

    // 0x86282d3551fa9740: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t914;
    *(uint8_t*)0x86282d3551fa9736 = t914;

    // 0x86282d3551fa9742: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t915;
    *(uint8_t*)0x86282d3551fa9736 = t915;

    // 0x86282d3551fa9744: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t916;
    *(uint8_t*)0x86282d3551fa9736 = t916;

    // 0x86282d3551fa9746: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t917;
    *(uint8_t*)0x86282d3551fa9736 = t917;

    // 0x86282d3551fa9748: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t918;
    *(uint8_t*)0x86282d3551fa9736 = t918;

    // 0x86282d3551fa974a: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t919;
    *(uint8_t*)0x86282d3551fa9736 = t919;

    // 0x86282d3551fa974c: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t920;
    *(uint8_t*)0x86282d3551fa9736 = t920;

    // 0x86282d3551fa974e: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t921;
    *(uint8_t*)0x86282d3551fa9736 = t921;

    // 0x86282d3551fa9750: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t922;
    *(uint8_t*)0x86282d3551fa9736 = t922;

    // 0x86282d3551fa9752: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t923;
    *(uint8_t*)0x86282d3551fa9736 = t923;

    // 0x86282d3551fa9754: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t924;
    *(uint8_t*)0x86282d3551fa9736 = t924;

    // 0x86282d3551fa9756: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t925;
    *(uint8_t*)0x86282d3551fa9736 = t925;

    // 0x86282d3551fa9758: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t926;
    *(uint8_t*)0x86282d3551fa9736 = t926;

    // 0x86282d3551fa975a: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t927;
    *(uint8_t*)0x86282d3551fa9736 = t927;

    // 0x86282d3551fa975c: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t928;
    *(uint8_t*)0x86282d3551fa9736 = t928;

    // 0x86282d3551fa975e: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t929;
    *(uint8_t*)0x86282d3551fa9736 = t929;

    // 0x86282d3551fa9760: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t930;
    *(uint8_t*)0x86282d3551fa9736 = t930;

    // 0x86282d3551fa9762: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t931;
    *(uint8_t*)0x86282d3551fa9736 = t931;

    // 0x86282d3551fa9764: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t932;
    *(uint8_t*)0x86282d3551fa9736 = t932;

    // 0x86282d3551fa9766: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t933;
    *(uint8_t*)0x86282d3551fa9736 = t933;

    // 0x86282d3551fa9768: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t934;
    *(uint8_t*)0x86282d3551fa9736 = t934;

    // 0x86282d3551fa976a: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t935;
    *(uint8_t*)0x86282d3551fa9736 = t935;

    // 0x86282d3551fa976c: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t936;
    *(uint8_t*)0x86282d3551fa9736 = t936;

    // 0x86282d3551fa976e: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t937;
    *(uint8_t*)0x86282d3551fa9736 = t937;

    // 0x86282d3551fa9770: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t938;
    *(uint8_t*)0x86282d3551fa9736 = t938;

    // 0x86282d3551fa9772: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t939;
    *(uint8_t*)0x86282d3551fa9736 = t939;

    // 0x86282d3551fa9774: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t940;
    *(uint8_t*)0x86282d3551fa9736 = t940;

    // 0x86282d3551fa9776: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t941;
    *(uint8_t*)0x86282d3551fa9736 = t941;

    // 0x86282d3551fa9778: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t942;
    *(uint8_t*)0x86282d3551fa9736 = t942;

    // 0x86282d3551fa977a: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t943;
    *(uint8_t*)0x86282d3551fa9736 = t943;

    // 0x86282d3551fa977c: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t944;
    *(uint8_t*)0x86282d3551fa9736 = t944;

    // 0x86282d3551fa977e: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t945;
    *(uint8_t*)0x86282d3551fa9736 = t945;

    // 0x86282d3551fa9780: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t946;
    *(uint8_t*)0x86282d3551fa9736 = t946;

    // 0x86282d3551fa9782: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t947;
    *(uint8_t*)0x86282d3551fa9736 = t947;

    // 0x86282d3551fa9784: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t948;
    *(uint8_t*)0x86282d3551fa9736 = t948;

    // 0x86282d3551fa9786: add byte ptr [rax], al
    *(uint8_t*)0x86282d3551fa9736 = t949;
    *(uint8_t*)0x86282d3551fa9736 = t949;
```
