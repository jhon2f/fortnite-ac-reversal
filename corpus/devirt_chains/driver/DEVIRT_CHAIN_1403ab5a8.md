# Devirtualized pseudocode — chain driver_1403ab5a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab5a8` |
| seed | `0x209b7f073f241425` |
| insns_emulated | `4000` |
| expected_insns | `2222` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25330` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2117 |
| raw mem_writes | 5287 |
| stmts after lifting | 4126 |
| constant-only writes before fold | 2364 |
| constant-only writes after fold  | 2364 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 1673 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25332
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v2994)
    t3 = concat(extract<63:8>(v2995), 0x1)
    t4 = (v3636 - v3127)
    t5 = (v3638 - v3629)
    t6 = (v3676 + v3668)
    t7 = (v3127 - v3901)
    t8 = (v3629 + v3911)
    t9 = (v4060 + v4039)
   t10 = (v4062 + v4070)
   t11 = (v4093 - v4084)
   t12 = (v4103 + v4095)
   t13 = (v4084 + v4047)
   t14 = (v4522 + v4514)
   t15 = (v4524 + v4576)
   t16 = (v4609 - v4602)
   t17 = (v4661 + v4611)
   t18 = (v4602 + v4985)
   t19 = (v4995 + v4987)
   t20 = (v4997 + v5030)
   t21 = (v5053 - v5044)
   t22 = (v5063 + v5055)
   t23 = (v5044 + v4985)
   t24 = (v5471 + v5461)
   t25 = (v5473 + v5508)
   t26 = (v5051 - v5534)
   t27 = (v5589 + v5541)
   t28 = (v5534 + v5469)
   t29 = (v5884 + v5876)
   t30 = (v5886 + v5872)
   t31 = (v5919 - v5912)
   t32 = (v5969 + v5921)
   t33 = (v5912 + v5469)
   t34 = (v6289 + v6281)
   t35 = (v6291 + v6277)
   t36 = (v6316 - v6318)
   t37 = (v6309 + v6320)
   t38 = (v6347 + v6328)
   t39 = (v6359 + v6320)
   t40 = (v6374 + v6366)
   t41 = (v6453 + v6432)
   t42 = -(v7723)
   t43 = (v7898 + v7723)
   t44 = -(v8217)
   t45 = (v8237 + v8217)
   t46 = (v8623 + v3127)
   t47 = (v8625 + v8616)
   t48 = (v8693 & v8674)
   t49 = (v8695 - v8302)
   t50 = (v8721 + v8713)
   t51 = (v8743 + v8322)
   t52 = (v8770 + v8777)
   t53 = (v8787 + v8779)
   t54 = (v8803 + v8777)
   t55 = (v8826 + v8818)
   t56 = (v8848 + v8838)
   t57 = (v9806 ^ v9808)
   t58 = (v9810 * v9808)
   t59 = (v9821 >> 0x3c)
   t60 = (v9830 >> 0x20)
   t61 = (v9832 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
   t62 = (v9839 ^ v9817)
   t63 = (v9855 ^ v9853)
   t64 = (v9857 * v9853)
   t65 = (v9868 >> 0x3c)
   t66 = (v9877 >> 0x20)
   t67 = (v9879 >> (zext<64>(extract<7:0>(v9870)) & 0x3f))
   t68 = (v9846 * v9808)
   t69 = (v9886 ^ v9864)
   t70 = (v9897 * v9853)
   t71 = (v9893 ^ v9904)
   t72 = (v9917 ^ v9915)
   t73 = (v9921 * v9915)
   t74 = (v9932 >> 0x3c)
   t75 = (v9941 >> 0x20)
   t76 = (v9943 >> (zext<64>(extract<7:0>(v9934)) & 0x3f))
   t77 = (v9957 ^ v9908)
   t78 = (v9950 ^ v9928)
   t79 = (v9979 * v9915)
   t80 = (v9986 ^ v9904)
   t81 = (v9997 ^ v9990)
   t82 = (v10021 ^ v10019)
   t83 = (v10023 * v10019)
   t84 = (v10034 >> 0x3c)
   t85 = (v10043 >> 0x20)
   t86 = (v10045 >> (zext<64>(extract<7:0>(v10036)) & 0x3f))
   t87 = (v10052 ^ v10030)
   t88 = (v10059 * v10019)
   t89 = (v10066 ^ v9904)
   t90 = (v10077 ^ v10070)
   t91 = (v10165 | v9966)
   t92 = (v10167 | v10086)
   t93 = concat(0x0, ((v10186 == 1) ? 0x1 : 0x0))
   t94 = (v10194 ^ v10192)
   t95 = (v10196 * v10192)
   t96 = (v10207 >> 0x3c)
   t97 = (v10216 >> 0x20)
   t98 = (v10218 >> (zext<64>(extract<7:0>(v10209)) & 0x3f))
   t99 = zext<?>(v10232)
  t100 = (v10225 ^ v10203)
  t101 = (v10253 * v10192)
  t102 = (v10260 ^ v9904)
  t103 = (v10264 - v10271)
  t104 = (v10281 + v10273)
  t105 = (v10283 * v10240)
  t106 = (v10271 + v10515)
  t107 = (v10562 - v10554)
  t108 = (v10602 - v10554)
  t109 = (v10604 - v10587)
  t110 = (v10620 + v10612)
  t111 = (v10612 - v10630)
  t112 = (v10653 + v10645)
  t113 = (v10975 - v10554)
  t114 = (v10993 - v11001)
  t115 = (v11003 - v10630)
  t116 = (v11027 + v11019)
  t117 = (v11043 + v11051)
  t118 = (v11147 - v10515)
  t119 = (v10564 - v11001)
  t120 = (v11163 - v11171)
  t121 = (v11155 - v11001)
  t122 = (v11189 - v11171)
  t123 = (v11298 + v11290)
  t124 = (v10554 + v2831)
  t125 = (v11308 + v11001)
  t126 = (v11316 + v11171)
  t127 = (v11356 + v11348)
  t128 = (v11358 + v11366)
  t129 = (v11413 - v11415)
  t130 = (v11417 + v11406)
  t131 = (v11433 + v11425)
  t132 = (v11443 | v10135)
  t133 = (v11435 * v11445)
  t134 = (v11467 - v11415)
  t135 = (v11469 - v11463)
  t136 = (v11463 + v11500)
  t137 = -(v11512)
  t138 = (v11500 + v11526)
  t139 = (v11488 - v11530)
  t140 = (v11504 + v11415)
  t141 = (v11504 + v11526)
  t142 = -(v11584)
  t143 = (v11514 - v11415)
  t144 = (v11662 - v11526)
  t145 = (v11526 + v11574)
  t146 = (v11722 + v11730)
  t147 = (v11755 - v11762)
  t148 = (v11798 + v11764)
  t149 = (v11800 * v11445)
  t150 = (v11808 + v11762)
  t151 = -(v11812)
  t152 = (v11812 + v11824)
  t153 = (v11808 + v11824)
  t154 = -(v11844)
  t155 = (v11824 + v11858)
  t156 = (v11814 - v11862)
  t157 = (v11886 * v11762)
  t158 = (v11888 - v11836)
  t159 = (v11900 - v11858)
  t160 = (v11836 + v11858)
  t161 = (v11846 - v11762)
  t162 = (v11960 - v11858)
  t163 = (v11858 + v11828)
  t164 = -(v12000)
  t165 = (v12076 + v12086)
  t166 = (v12109 | v9999)
  t167 = concat(extract<63:8>(v12086), 0x0)
  t168 = (v12111 | v9959)
  t169 = concat(extract<63:8>(v12129), ((v12134 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v12129), (((v12134 == 0) ? 0x1 : 0x0) & 0xe))
  t171 = zext<?>(v12164)
  t172 = (v12154 | v12165)
  t173 = (v12190 | v11856)
  t174 = (v12215 * v12197)
  t175 = (v12240 >> 0x28)
  t176 = (v12217 + v2844)
  t177 = (v12242 - v12268)
  t178 = (v12336 * v12268)
  t179 = -(v12268)
  t180 = (v12562 + v12546)
  t181 = (v12619 * v11445)
  t182 = (v12631 - v12627)
  t183 = (v12651 - v12627)
  t184 = (v12639 - v12669)
  t185 = (v12659 - v12669)
  t186 = (v12687 - v12683)
  t187 = (v12673 - v12683)
  t188 = (v12725 - v12627)
  t189 = (v12733 - v12669)
  t190 = (v12647 + v12627)
  t191 = (v12793 - v12627)
  t192 = (v12801 + v12669)
  t193 = (v12803 - v12669)
  t194 = (v12851 - v12683)
  t195 = (v12891 + v12883)
  t196 = (v12683 + v12811)
  t197 = (v12933 + v12943)
  t198 = (v13028 - v13026)
  t199 = (v13038 + v13030)
  t200 = (v13040 * v11445)
  t201 = (v13026 + v13048)
  t202 = -(v13052)
  t203 = (v13048 + v13072)
  t204 = -(v13076)
  t205 = (v13062 - v13072)
  t206 = (v13098 - v13094)
  t207 = (v13084 - v13094)
  t208 = (v13188 - v13207)
  t209 = (v13209 - v13217)
  t210 = (v13227 + v13219)
  t211 = (v13229 * v13255)
  t212 = (v13247 + v13257)
  t213 = (v13412 - v13414)
  t214 = (v13416 * v13255)
  t215 = (v13424 + v13414)
  t216 = -(v13447)
  t217 = (v13459 + v13447)
  t218 = (v13500 - v13072)
  t219 = (v13516 - v13094)
  t220 = (v13094 + v13052)
  t221 = (v13532 + v13072)
  t222 = (v13584 + v13592)
  t223 = (v12454 + v13188)
  t224 = (v13606 - v13608)
  t225 = (v13618 + v13610)
  t226 = (v13620 + v9427)
  t227 = (v13652 - v13642)
  t228 = (v13664 + v13642)
  t229 = (v13676 - v13668)
  t230 = (v13650 - v13692)
  t231 = (v13708 + v13692)
  t232 = concat(extract<63:8>(v13596), 0x1)
  t233 = (v14184 * v10233)
  t234 = (v14174 - v14192)
  t235 = (v14196 + v14204)
  t236 = (v14196 - v14208)
  t237 = (v14212 + v14220)
  t238 = (v14212 - v14224)
  t239 = (v14228 + v14204)
  t240 = (v14250 + v14242)
  t241 = (v14220 + v14264)
  t242 = (v14204 + v14284)
  t243 = (v14312 + v14304)
  t244 = (v14334 + v14192)
  t245 = (v14342 + v14208)
  t246 = (v14350 + v14224)
  t247 = (v14390 + v14322)
  t248 = (v14398 + v11383)
  t249 = (v14414 + v14406)
  t250 = (v14592 * v14590)
  t251 = (v14598 >> 0x20)
  t252 = (v14607 >> 0x3c)
  t253 = (v14600 >> (zext<64>(extract<7:0>(v14609)) & 0x3f))
  t254 = (v14616 ^ v14594)
  t255 = (v14625 * v14590)
  t256 = (v14632 ^ v14586)
  t257 = (v14588 << 0x30)
  t258 = (v14643 | v14482)
  t259 = (v14657 * v14636)
  t260 = -(v14659)
  t261 = (v14675 * v14636)
  t262 = (v14681 ^ v14586)
  t263 = (v14683 ^ v14677)
  t264 = (v14697 * v14636)
  t265 = (v14703 - v14699)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v2844)
  t351 = extract<55:48>(v2844)
  t352 = extract<47:40>(v2844)
  t353 = extract<39:32>(v2844)
  t354 = extract<31:24>(v2844)
  t355 = extract<23:16>(v2844)
  t356 = extract<15:8>(v2844)
  t357 = extract<31:0>(v2956)
  t358 = extract<63:56>(v3028)
  t359 = extract<55:48>(v3028)
  t360 = extract<47:40>(v3028)
  t361 = extract<39:32>(v3028)
  t362 = extract<31:24>(v3028)
  t363 = extract<23:16>(v3028)
  t364 = extract<15:8>(v3028)
  t365 = extract<63:56>(v3058)
  t366 = extract<55:48>(v3058)
  t367 = extract<47:40>(v3058)
  t368 = extract<39:32>(v3058)
  t369 = extract<31:24>(v3058)
  t370 = extract<23:16>(v3058)
  t371 = extract<15:8>(v3058)
  t372 = extract<63:56>(v3084)
  t373 = extract<55:48>(v3084)
  t374 = extract<47:40>(v3084)
  t375 = extract<39:32>(v3084)
  t376 = extract<31:24>(v3084)
  t377 = extract<23:16>(v3084)
  t378 = extract<15:8>(v3084)
  t379 = extract<63:56>(v3142)
  t380 = extract<55:48>(v3142)
  t381 = extract<47:40>(v3142)
  t382 = extract<39:32>(v3142)
  t383 = extract<31:24>(v3142)
  t384 = extract<23:16>(v3142)
  t385 = extract<15:8>(v3142)
  t386 = extract<63:56>(v3155)
  t387 = extract<55:48>(v3155)
  t388 = extract<47:40>(v3155)
  t389 = extract<39:32>(v3155)
  t390 = extract<31:24>(v3155)
  t391 = extract<23:16>(v3155)
  t392 = extract<15:8>(v3155)
  t393 = extract<63:56>(v3168)
  t394 = extract<55:48>(v3168)
  t395 = extract<47:40>(v3168)
  t396 = extract<39:32>(v3168)
  t397 = extract<31:24>(v3168)
  t398 = extract<23:16>(v3168)
  t399 = extract<15:8>(v3168)
  t400 = extract<63:56>(v3127)
  t401 = extract<55:48>(v3127)
  t402 = extract<47:40>(v3127)
  t403 = extract<39:32>(v3127)
  t404 = extract<31:24>(v3127)
  t405 = extract<23:16>(v3127)
  t406 = extract<15:8>(v3127)
  t407 = extract<63:56>(v3112)
  t408 = extract<55:48>(v3112)
  t409 = extract<47:40>(v3112)
  t410 = extract<39:32>(v3112)
  t411 = extract<31:24>(v3112)
  t412 = extract<23:16>(v3112)
  t413 = extract<15:8>(v3112)
  t414 = extract<63:56>(v3056)
  t415 = extract<55:48>(v3056)
  t416 = extract<47:40>(v3056)
  t417 = extract<39:32>(v3056)
  t418 = extract<31:24>(v3056)
  t419 = extract<23:16>(v3056)
  t420 = extract<15:8>(v3056)
  t421 = extract<63:56>(v3110)
  t422 = extract<55:48>(v3110)
  t423 = extract<47:40>(v3110)
  t424 = extract<39:32>(v3110)
  t425 = extract<31:24>(v3110)
  t426 = extract<23:16>(v3110)
  t427 = extract<15:8>(v3110)
  t428 = extract<63:56>(v3638)
  t429 = extract<55:48>(v3638)
  t430 = extract<47:40>(v3638)
  t431 = extract<39:32>(v3638)
  t432 = extract<31:24>(v3638)
  t433 = extract<23:16>(v3638)
  t434 = extract<15:8>(v3638)
  t435 = extract<63:56>(v3971)
  t436 = extract<55:48>(v3971)
  t437 = extract<47:40>(v3971)
  t438 = extract<39:32>(v3971)
  t439 = extract<31:24>(v3971)
  t440 = extract<23:16>(v3971)
  t441 = extract<15:8>(v3971)
  t442 = extract<63:56>(v3911)
  t443 = extract<55:48>(v3911)
  t444 = extract<47:40>(v3911)
  t445 = extract<39:32>(v3911)
  t446 = extract<31:24>(v3911)
  t447 = extract<23:16>(v3911)
  t448 = extract<15:8>(v3911)
  t449 = extract<63:56>(v6320)
  t450 = extract<55:48>(v6320)
  t451 = extract<47:40>(v6320)
  t452 = extract<39:32>(v6320)
  t453 = extract<31:24>(v6320)
  t454 = extract<23:16>(v6320)
  t455 = extract<15:8>(v6320)
  t456 = extract<63:56>(v6465)
  t457 = extract<55:48>(v6465)
  t458 = extract<47:40>(v6465)
  t459 = extract<39:32>(v6465)
  t460 = extract<31:24>(v6465)
  t461 = extract<23:16>(v6465)
  t462 = extract<15:8>(v6465)
  t463 = extract<63:56>(v7902)
  t464 = extract<55:48>(v7902)
  t465 = extract<47:40>(v7902)
  t466 = extract<39:32>(v7902)
  t467 = extract<31:24>(v7902)
  t468 = extract<23:16>(v7902)
  t469 = extract<15:8>(v7902)
  t470 = extract<63:56>(v8241)
  t471 = extract<55:48>(v8241)
  t472 = extract<47:40>(v8241)
  t473 = extract<39:32>(v8241)
  t474 = extract<31:24>(v8241)
  t475 = extract<23:16>(v8241)
  t476 = extract<15:8>(v8241)
  t477 = extract<63:56>(v8633)
  t478 = extract<55:48>(v8633)
  t479 = extract<47:40>(v8633)
  t480 = extract<39:32>(v8633)
  t481 = extract<31:24>(v8633)
  t482 = extract<23:16>(v8633)
  t483 = extract<15:8>(v8633)
  t484 = extract<63:56>(v8695)
  t485 = extract<55:48>(v8695)
  t486 = extract<47:40>(v8695)
  t487 = extract<39:32>(v8695)
  t488 = extract<31:24>(v8695)
  t489 = extract<23:16>(v8695)
  t490 = extract<15:8>(v8695)
  t491 = extract<63:56>(v8749)
  t492 = extract<55:48>(v8749)
  t493 = extract<47:40>(v8749)
  t494 = extract<39:32>(v8749)
  t495 = extract<31:24>(v8749)
  t496 = extract<23:16>(v8749)
  t497 = extract<15:8>(v8749)
  t498 = extract<63:56>(v9959)
  t499 = extract<55:48>(v9959)
  t500 = extract<47:40>(v9959)
  t501 = extract<39:32>(v9959)
  t502 = extract<31:24>(v9959)
  t503 = extract<23:16>(v9959)
  t504 = extract<15:8>(v9959)
  t505 = extract<63:56>(v9999)
  t506 = extract<55:48>(v9999)
  t507 = extract<47:40>(v9999)
  t508 = extract<39:32>(v9999)
  t509 = extract<31:24>(v9999)
  t510 = extract<23:16>(v9999)
  t511 = extract<15:8>(v9999)
  t512 = extract<63:56>(v10079)
  t513 = extract<55:48>(v10079)
  t514 = extract<47:40>(v10079)
  t515 = extract<39:32>(v10079)
  t516 = extract<31:24>(v10079)
  t517 = extract<23:16>(v10079)
  t518 = extract<15:8>(v10079)
  t519 = (extract<31:0>(v10190) & 0x1)
  t520 = extract<63:56>(v10233)
  t521 = extract<55:48>(v10233)
  t522 = extract<47:40>(v10233)
  t523 = extract<39:32>(v10233)
  t524 = extract<31:24>(v10232)
  t525 = extract<23:16>(v10232)
  t526 = extract<15:8>(v10232)
  t527 = extract<63:56>(v10515)
  t528 = extract<55:48>(v10515)
  t529 = extract<47:40>(v10515)
  t530 = extract<39:32>(v10515)
  t531 = extract<31:24>(v10515)
  t532 = extract<23:16>(v10515)
  t533 = extract<15:8>(v10515)
  t534 = extract<63:56>(v10587)
  t535 = extract<55:48>(v10587)
  t536 = extract<47:40>(v10587)
  t537 = extract<39:32>(v10587)
  t538 = extract<31:24>(v10587)
  t539 = extract<23:16>(v10587)
  t540 = extract<15:8>(v10587)
  t541 = extract<63:56>(v10630)
  t542 = extract<55:48>(v10630)
  t543 = extract<47:40>(v10630)
  t544 = extract<39:32>(v10630)
  t545 = extract<31:24>(v10630)
  t546 = extract<23:16>(v10630)
  t547 = extract<15:8>(v10630)
  t548 = extract<63:56>(v11383)
  t549 = extract<55:48>(v11383)
  t550 = extract<47:40>(v11383)
  t551 = extract<39:32>(v11383)
  t552 = extract<31:24>(v11383)
  t553 = extract<23:16>(v11383)
  t554 = extract<15:8>(v11383)
  t555 = extract<63:56>(v11445)
  t556 = extract<55:48>(v11445)
  t557 = extract<47:40>(v11445)
  t558 = extract<39:32>(v11445)
  t559 = extract<31:24>(v11445)
  t560 = extract<23:16>(v11445)
  t561 = extract<15:8>(v11445)
  t562 = extract<63:56>(v11469)
  t563 = extract<55:48>(v11469)
  t564 = extract<47:40>(v11469)
  t565 = extract<39:32>(v11469)
  t566 = extract<31:24>(v11469)
  t567 = extract<23:16>(v11469)
  t568 = extract<15:8>(v11469)
  t569 = extract<63:56>(v11734)
  t570 = extract<55:48>(v11734)
  t571 = extract<47:40>(v11734)
  t572 = extract<39:32>(v11734)
  t573 = extract<31:24>(v11734)
  t574 = extract<23:16>(v11734)
  t575 = extract<15:8>(v11734)
  t576 = extract<63:56>(v12090)
  t577 = extract<55:48>(v12090)
  t578 = extract<47:40>(v12090)
  t579 = extract<39:32>(v12090)
  t580 = extract<31:24>(v12090)
  t581 = extract<23:16>(v12090)
  t582 = extract<15:8>(v12090)
  t583 = (((v12134 == 0) ? 0x1 : 0x0) & 0xe)
  t584 = zext<?>(v12163)
  t585 = extract<63:56>(v12197)
  t586 = extract<55:48>(v12197)
  t587 = extract<47:40>(v12197)
  t588 = extract<39:32>(v12197)
  t589 = extract<31:24>(v12197)
  t590 = extract<23:16>(v12197)
  t591 = extract<15:8>(v12197)
  t592 = extract<63:56>(v12249)
  t593 = extract<55:48>(v12249)
  t594 = extract<47:40>(v12249)
  t595 = extract<39:32>(v12249)
  t596 = extract<31:24>(v12249)
  t597 = extract<23:16>(v12249)
  t598 = extract<15:8>(v12249)
  t599 = extract<63:56>(v12566)
  t600 = extract<55:48>(v12566)
  t601 = extract<47:40>(v12566)
  t602 = extract<39:32>(v12566)
  t603 = extract<31:24>(v12566)
  t604 = extract<23:16>(v12566)
  t605 = extract<15:8>(v12566)
  t606 = extract<63:56>(v12947)
  t607 = extract<55:48>(v12947)
  t608 = extract<47:40>(v12947)
  t609 = extract<39:32>(v12947)
  t610 = extract<31:24>(v12947)
  t611 = extract<23:16>(v12947)
  t612 = extract<15:8>(v12947)
  t613 = extract<63:56>((v12454 + v13188))
  t614 = extract<55:48>((v12454 + v13188))
  t615 = extract<47:40>((v12454 + v13188))
  t616 = extract<39:32>((v12454 + v13188))
  t617 = extract<31:24>((v12454 + v13188))
  t618 = extract<23:16>((v12454 + v13188))
  t619 = extract<15:8>((v12454 + v13188))
  t620 = extract<63:56>(v13261)
  t621 = extract<55:48>(v13261)
  t622 = extract<47:40>(v13261)
  t623 = extract<39:32>(v13261)
  t624 = extract<31:24>(v13261)
  t625 = extract<23:16>(v13261)
  t626 = extract<15:8>(v13261)
  t627 = extract<63:56>(v13428)
  t628 = extract<55:48>(v13428)
  t629 = extract<47:40>(v13428)
  t630 = extract<39:32>(v13428)
  t631 = extract<31:24>(v13428)
  t632 = extract<23:16>(v13428)
  t633 = extract<15:8>(v13428)
  t634 = extract<63:56>(v13463)
  t635 = extract<55:48>(v13463)
  t636 = extract<47:40>(v13463)
  t637 = extract<39:32>(v13463)
  t638 = extract<31:24>(v13463)
  t639 = extract<23:16>(v13463)
  t640 = extract<15:8>(v13463)
  t641 = extract<63:56>(v13886)
  t642 = extract<55:48>(v13886)
  t643 = extract<47:40>(v13886)
  t644 = extract<39:32>(v13886)
  t645 = extract<31:24>(v13886)
  t646 = extract<23:16>(v13886)
  t647 = extract<15:8>(v13886)
  t648 = extract<63:56>(v13899)
  t649 = extract<55:48>(v13899)
  t650 = extract<47:40>(v13899)
  t651 = extract<39:32>(v13899)
  t652 = extract<31:24>(v13899)
  t653 = extract<23:16>(v13899)
  t654 = extract<15:8>(v13899)
  t655 = extract<63:56>(v13912)
  t656 = extract<55:48>(v13912)
  t657 = extract<47:40>(v13912)
  t658 = extract<39:32>(v13912)
  t659 = extract<31:24>(v13912)
  t660 = extract<23:16>(v13912)
  t661 = extract<15:8>(v13912)
  t662 = extract<63:56>(v13925)
  t663 = extract<55:48>(v13925)
  t664 = extract<47:40>(v13925)
  t665 = extract<39:32>(v13925)
  t666 = extract<31:24>(v13925)
  t667 = extract<23:16>(v13925)
  t668 = extract<15:8>(v13925)
  t669 = extract<63:56>(v13938)
  t670 = extract<55:48>(v13938)
  t671 = extract<47:40>(v13938)
  t672 = extract<39:32>(v13938)
  t673 = extract<31:24>(v13938)
  t674 = extract<23:16>(v13938)
  t675 = extract<15:8>(v13938)
  t676 = extract<63:56>(v13951)
  t677 = extract<55:48>(v13951)
  t678 = extract<47:40>(v13951)
  t679 = extract<39:32>(v13951)
  t680 = extract<31:24>(v13951)
  t681 = extract<23:16>(v13951)
  t682 = extract<15:8>(v13951)
  t683 = extract<63:56>(v13975)
  t684 = extract<55:48>(v13975)
  t685 = extract<47:40>(v13975)
  t686 = extract<39:32>(v13975)
  t687 = extract<31:24>(v13975)
  t688 = extract<23:16>(v13975)
  t689 = extract<15:8>(v13975)
  t690 = extract<63:56>(v13999)
  t691 = extract<55:48>(v13999)
  t692 = extract<47:40>(v13999)
  t693 = extract<39:32>(v13999)
  t694 = extract<31:24>(v13999)
  t695 = extract<23:16>(v13999)
  t696 = extract<15:8>(v13999)
  t697 = extract<63:56>(v14012)
  t698 = extract<55:48>(v14012)
  t699 = extract<47:40>(v14012)
  t700 = extract<39:32>(v14012)
  t701 = extract<31:24>(v14012)
  t702 = extract<23:16>(v14012)
  t703 = extract<15:8>(v14012)
  t704 = extract<63:56>(v13596)
  t705 = extract<55:48>(v13596)
  t706 = extract<47:40>(v13596)
  t707 = extract<39:32>(v13596)
  t708 = extract<31:24>(v13596)
  t709 = extract<23:16>(v13596)
  t710 = extract<15:8>(v13596)
  t711 = extract<63:56>(v13724)
  t712 = extract<55:48>(v13724)
  t713 = extract<47:40>(v13724)
  t714 = extract<39:32>(v13724)
  t715 = extract<31:24>(v13724)
  t716 = extract<23:16>(v13724)
  t717 = extract<15:8>(v13724)
  t718 = extract<63:56>(v14464)
  t719 = extract<55:48>(v14464)
  t720 = extract<47:40>(v14464)
  t721 = extract<39:32>(v14464)
  t722 = extract<31:24>(v14464)
  t723 = extract<23:16>(v14464)
  t724 = extract<15:8>(v14464)
  t725 = extract<63:56>(v14472)
  t726 = extract<55:48>(v14472)
  t727 = extract<47:40>(v14472)
  t728 = extract<39:32>(v14472)
  t729 = extract<31:24>(v14472)
  t730 = extract<23:16>(v14472)
  t731 = extract<15:8>(v14472)
  t732 = extract<63:56>(v14504)
  t733 = extract<55:48>(v14504)
  t734 = extract<47:40>(v14504)
  t735 = extract<39:32>(v14504)
  t736 = extract<31:24>(v14504)
  t737 = extract<23:16>(v14504)
  t738 = extract<15:8>(v14504)
  t739 = extract<63:56>(v14502)
  t740 = extract<55:48>(v14502)
  t741 = extract<47:40>(v14502)
  t742 = extract<39:32>(v14502)
  t743 = extract<31:24>(v14502)
  t744 = extract<23:16>(v14502)
  t745 = extract<15:8>(v14502)
  t746 = extract<7:0>(v14650)
  t747 = (0x2 * extract<7:0>(v14650))
  t748 = (0x3 * extract<7:0>(v14650))
  t749 = (0x4 * extract<7:0>(v14650))
  t750 = (0x5 * extract<7:0>(v14650))
  t751 = (0x6 * extract<7:0>(v14650))
  t752 = (0x7 * extract<7:0>(v14650))
  t753 = (0x8 * extract<7:0>(v14650))
  t754 = (0x9 * extract<7:0>(v14650))
  t755 = (0xa * extract<7:0>(v14650))
  t756 = (0xb * extract<7:0>(v14650))
  t757 = (0xc * extract<7:0>(v14650))
  t758 = (0xd * extract<7:0>(v14650))
  t759 = (0xe * extract<7:0>(v14650))
  t760 = (0xf * extract<7:0>(v14650))
  t761 = (0x10 * extract<7:0>(v14650))
  t762 = (0x11 * extract<7:0>(v14650))
  t763 = (0x12 * extract<7:0>(v14650))
  t764 = (0x13 * extract<7:0>(v14650))
  t765 = (0x14 * extract<7:0>(v14650))
  t766 = (0x15 * extract<7:0>(v14650))
  t767 = (0x16 * extract<7:0>(v14650))
  t768 = (0x17 * extract<7:0>(v14650))
  t769 = (0x18 * extract<7:0>(v14650))
  t770 = (0x19 * extract<7:0>(v14650))
  t771 = (0x1a * extract<7:0>(v14650))
  t772 = (0x1b * extract<7:0>(v14650))
  t773 = (0x1c * extract<7:0>(v14650))
  t774 = (0x1d * extract<7:0>(v14650))
  t775 = (0x1e * extract<7:0>(v14650))
  t776 = (0x1f * extract<7:0>(v14650))
  t777 = (0x20 * extract<7:0>(v14650))
  t778 = (0x21 * extract<7:0>(v14650))
  t779 = (0x22 * extract<7:0>(v14650))
  t780 = (0x23 * extract<7:0>(v14650))
  t781 = (0x24 * extract<7:0>(v14650))
  t782 = (0x25 * extract<7:0>(v14650))
  t783 = (0x26 * extract<7:0>(v14650))
  t784 = (0x27 * extract<7:0>(v14650))
  t785 = (0x28 * extract<7:0>(v14650))
  t786 = (0x29 * extract<7:0>(v14650))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b7aa0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a543b8: mov rbp, rsp
    rbp = v2809;

    // 0x142a543c2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a543cd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a543d9: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x142a54412: mov rdi, rsi
    rdi = v2899;

    // 0x142a54430: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142a54445: setb bl
    rbx = t1;

    // 0x142a54458: mov rax, rdx
    rax = v2964;

    // 0x142a5445b: mov r13, rdx
    r13 = v2964;

    // 0x142a5446e: mov eax, ebx
    rax = t2;

    // 0x142a54470: or al, dil
    rax = t3;

    // 0x142a54476: imul rdx, rax
    rdx = v2986;

    // 0x142a5447a: mov rbx, rax
    rbx = v3004;

    // 0x142a54483: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a544a1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142a544a6: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142a544b5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142a544c4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142a544d3: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142a544e2: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142a544ea: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142a54501: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x142a54518: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x142a54527: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142a54536: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142a54545: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x142a54554: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2755;

    // 0x142a5457e: mov r8, r13
    r8 = v2974;

    // 0x142a54591: imul r9, rbx
    r9 = v3241;

    // 0x142a545b6: mov rdi, r13
    rdi = v2974;

    // 0x142a545c9: imul r8, rbx
    r8 = v3303;

    // 0x142a545cd: mov r9, rsi
    r9 = v2944;

    // 0x142a545f1: mov rsi, r13
    rsi = v2974;

    // 0x142a54604: imul rdi, rbx
    rdi = v3367;

    // 0x142a54629: mov rdx, r13
    rdx = v2974;

    // 0x142a5463c: imul rsi, rbx
    rsi = v3429;

    // 0x142a54650: mov rax, qword ptr [rbp - 0x28]
    rax = v3043;

    // 0x142a54665: mov rcx, r13
    rcx = v2974;

    // 0x142a54686: imul rdx, rbx
    rdx = v3504;

    // 0x142a546b3: mov rax, r13
    rax = v2974;

    // 0x142a546c6: imul rcx, rbx
    rcx = v3599;

    // 0x142a546e4: sub rax, r14
    rax = t4;

    // 0x142a546f2: sub rax, rdx
    rax = t5;

    // 0x142a546ff: add r10, rax
    r10 = t6;

    // 0x142a54710: mov r8, rcx
    r8 = v3686;

    // 0x142a54713: mov r13, rcx
    r13 = v3686;

    // 0x142a54716: xor r8, rax
    r8 = v3688;

    // 0x142a5471d: mov rcx, r8
    rcx = v3701;

    // 0x142a54724: mov r9, r8
    r9 = v3701;

    // 0x142a54731: mov r15, r9
    r15 = v3730;

    // 0x142a5473e: mov r11, r13
    r11 = v3692;

    // 0x142a54741: xor r11, r9
    r11 = v3739;

    // 0x142a54748: mov rcx, r11
    rcx = v3750;

    // 0x142a5474f: mov r8, r11
    r8 = v3750;

    // 0x142a54778: mov r9, r13
    r9 = v3692;

    // 0x142a5477b: xor r9, rsi
    r9 = v3801;

    // 0x142a54782: mov rcx, r9
    rcx = v3823;

    // 0x142a54789: mov r11, r9
    r11 = v3823;

    // 0x142a547aa: mov rsi, r15
    rsi = v3779;

    // 0x142a547c8: sub r14, r15
    r14 = t7;

    // 0x142a547cb: mov rax, r14
    rax = v3903;

    // 0x142a547d0: or r8, rcx
    r8 = v3854;

    // 0x142a547e0: mov r9, r13
    r9 = v3692;

    // 0x142a547e3: xor r9, r8
    r9 = v3929;

    // 0x142a547ea: mov rcx, r9
    rcx = v3940;

    // 0x142a547f1: mov r11, r9
    r11 = v3940;

    // 0x142a54805: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3155;

    // 0x142a54833: add rdx, rax
    rdx = t8;

    // 0x142a54836: mov r13, rax
    r13 = v3911;

    // 0x142a54847: add rcx, rdx
    rcx = t9;

    // 0x142a5484a: imul r10, rsi
    r10 = v3678;

    // 0x142a5484e: add rcx, r10
    rcx = t10;

    // 0x142a5485f: mov r10, qword ptr [rbp - 0x18]
    r10 = v3638;

    // 0x142a54863: mov rdi, r10
    rdi = v4091;

    // 0x142a54866: sub rdi, rsi
    rdi = t11;

    // 0x142a54873: add rdx, rdi
    rdx = t12;

    // 0x142a54876: mov rax, qword ptr [rbp - 0x10]
    rax = v2899;

    // 0x142a5487a: imul rcx, rax
    rcx = v4074;

    // 0x142a548c4: mov r15, rdi
    r15 = v4119;

    // 0x142a548c7: xor r15, r14
    r15 = v4205;

    // 0x142a548ce: mov rcx, r15
    rcx = v4216;

    // 0x142a548d5: mov r9, r15
    r9 = v4216;

    // 0x142a548f3: mov r14, rdi
    r14 = v4119;

    // 0x142a548f6: xor r14, r11
    r14 = v4263;

    // 0x142a548fd: mov rcx, r14
    rcx = v4274;

    // 0x142a54904: mov r15, r14
    r15 = v4274;

    // 0x142a5492f: mov r15, rdi
    r15 = v4119;

    // 0x142a54932: xor r15, r14
    r15 = v4330;

    // 0x142a54939: mov rcx, r15
    rcx = v4341;

    // 0x142a54947: mov r12, r15
    r12 = v4341;

    // 0x142a54972: xor rdi, r15
    rdi = v4408;

    // 0x142a54979: mov rcx, rdi
    rcx = v4417;

    // 0x142a54980: mov r12, rdi
    r12 = v4417;

    // 0x142a549b8: add rsi, r13
    rsi = t13;

    // 0x142a549c5: add r8, rsi
    r8 = t14;

    // 0x142a549cf: mov rsi, rcx
    rsi = v4539;

    // 0x142a549d2: mov r12, rcx
    r12 = v4539;

    // 0x142a549dc: mov r13, qword ptr [rbp - 0x40]
    r13 = v4021;

    // 0x142a549e0: or rsi, r13
    rsi = v4556;

    // 0x142a549e7: imul rdx, rsi
    rdx = v4105;

    // 0x142a549eb: add r8, rdx
    r8 = t15;

    // 0x142a549ee: mov r14, rax
    r14 = v4113;

    // 0x142a549f1: imul r8, rax
    r8 = v4580;

    // 0x142a54a0b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2857;

    // 0x142a54a12: mov rdi, r10
    rdi = v4091;

    // 0x142a54a15: sub rdi, rdx
    rdi = t16;

    // 0x142a54a22: mov r11, rcx
    r11 = v4596;

    // 0x142a54a25: mov r10, rcx
    r10 = v4596;

    // 0x142a54a28: xor r11, r9
    r11 = v4619;

    // 0x142a54a2f: mov rcx, r11
    rcx = v4632;

    // 0x142a54a36: mov r8, r11
    r8 = v4632;

    // 0x142a54a4a: add rsi, rdi
    rsi = t17;

    // 0x142a54a5e: mov r9, r10
    r9 = v4623;

    // 0x142a54a61: xor r9, rdi
    r9 = v4682;

    // 0x142a54a68: mov rcx, r9
    rcx = v4693;

    // 0x142a54a6f: mov r11, r9
    r11 = v4693;

    // 0x142a54a83: mov rbx, r11
    rbx = v4729;

    // 0x142a54aa6: mov r9, r10
    r9 = v4623;

    // 0x142a54ab0: xor r9, r8
    r9 = v4771;

    // 0x142a54ab7: mov rcx, r9
    rcx = v4793;

    // 0x142a54abe: mov r11, r9
    r11 = v4793;

    // 0x142a54af4: mov r9, r10
    r9 = v4623;

    // 0x142a54af7: xor r9, r8
    r9 = v4871;

    // 0x142a54afe: mov rcx, r9
    rcx = v4882;

    // 0x142a54b05: mov r11, r9
    r11 = v4882;

    // 0x142a54b2a: or rdi, rax
    rdi = v4853;

    // 0x142a54b2f: or rdi, r8
    rdi = v4931;

    // 0x142a54b35: mov r11, rcx
    r11 = v4970;

    // 0x142a54b3f: mov rax, qword ptr [rbp - 0x68]
    rax = v3911;

    // 0x142a54b43: add rdx, rax
    rdx = t18;

    // 0x142a54b50: add rcx, rdx
    rcx = t19;

    // 0x142a54b53: or r11, r13
    r11 = v4556;

    // 0x142a54b56: or r11, r12
    r11 = v5005;

    // 0x142a54b5d: imul rsi, r11
    rsi = v4663;

    // 0x142a54b61: add rcx, rsi
    rcx = t20;

    // 0x142a54b71: mov r10, qword ptr [rbp - 0x18]
    r10 = v3638;

    // 0x142a54b75: mov rdi, r10
    rdi = v5051;

    // 0x142a54b78: sub rdi, rsi
    rdi = t21;

    // 0x142a54b85: add rdx, rdi
    rdx = t22;

    // 0x142a54b88: imul rcx, r14
    rcx = v5034;

    // 0x142a54bd3: mov r12, r8
    r12 = v5079;

    // 0x142a54bd6: xor r12, r14
    r12 = v5163;

    // 0x142a54bdd: mov rcx, r12
    rcx = v5174;

    // 0x142a54be4: mov r15, r12
    r15 = v5174;

    // 0x142a54c02: mov r12, r8
    r12 = v5079;

    // 0x142a54c05: xor r12, r14
    r12 = v5221;

    // 0x142a54c0c: mov rcx, r12
    rcx = v5232;

    // 0x142a54c13: mov r9, r12
    r9 = v5232;

    // 0x142a54c3e: mov r12, r8
    r12 = v5079;

    // 0x142a54c41: xor r12, r15
    r12 = v5288;

    // 0x142a54c48: mov rcx, r12
    rcx = v5299;

    // 0x142a54c4f: mov r13, r12
    r13 = v5299;

    // 0x142a54c7a: xor r8, r12
    r8 = v5355;

    // 0x142a54c81: mov rcx, r8
    rcx = v5364;

    // 0x142a54c88: mov r13, r8
    r13 = v5364;

    // 0x142a54cbd: add rsi, rax
    rsi = t23;

    // 0x142a54cc0: mov r11, rax
    r11 = v4985;

    // 0x142a54ccd: add rdi, rsi
    rdi = t24;

    // 0x142a54cd9: or rsi, qword ptr [rbp - 0x50]
    rsi = v5012;

    // 0x142a54cdd: imul rdx, rsi
    rdx = v5065;

    // 0x142a54ce1: add rdi, rdx
    rdi = t25;

    // 0x142a54ce4: mov rax, qword ptr [rbp - 0x10]
    rax = v2899;

    // 0x142a54ce8: imul rdi, rax
    rdi = v5512;

    // 0x142a54d01: mov r13, qword ptr [rbp - 0x20]
    r13 = v2857;

    // 0x142a54d08: sub r10, rdi
    r10 = t26;

    // 0x142a54d15: mov r15, rdx
    r15 = v5528;

    // 0x142a54d18: xor r15, r14
    r15 = v5549;

    // 0x142a54d1f: mov rcx, r15
    rcx = v5560;

    // 0x142a54d26: mov r9, r15
    r9 = v5560;

    // 0x142a54d3a: add r8, r10
    r8 = t27;

    // 0x142a54d4e: mov r15, rdx
    r15 = v5528;

    // 0x142a54d51: xor r15, r14
    r15 = v5610;

    // 0x142a54d58: mov rcx, r15
    rcx = v5621;

    // 0x142a54d5f: mov rbx, r15
    rbx = v5621;

    // 0x142a54d7d: mov r14, rdx
    r14 = v5528;

    // 0x142a54d80: xor r14, r10
    r14 = v5668;

    // 0x142a54d87: mov rcx, r14
    rcx = v5679;

    // 0x142a54d8e: mov r15, r14
    r15 = v5679;

    // 0x142a54dbf: or r10, rcx
    r10 = v5710;

    // 0x142a54dd7: xor rdx, r15
    rdx = v5771;

    // 0x142a54dde: mov rcx, rdx
    rcx = v5780;

    // 0x142a54de5: mov r12, rdx
    r12 = v5780;

    // 0x142a54e12: mov rcx, rdx
    rcx = v5856;

    // 0x142a54e18: imul rcx, r8
    rcx = v5591;

    // 0x142a54e1c: add rdi, r11
    rdi = t28;

    // 0x142a54e29: add rsi, rdi
    rsi = t29;

    // 0x142a54e2c: add rsi, rcx
    rsi = t30;

    // 0x142a54e2f: imul rsi, rax
    rsi = v5894;

    // 0x142a54e4c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3638;

    // 0x142a54e50: sub r10, rsi
    r10 = t31;

    // 0x142a54e5d: mov r15, r8
    r15 = v5908;

    // 0x142a54e60: xor r15, r9
    r15 = v5929;

    // 0x142a54e67: mov rcx, r15
    rcx = v5940;

    // 0x142a54e6e: mov r14, r15
    r14 = v5940;

    // 0x142a54e82: add rdi, r10
    rdi = t32;

    // 0x142a54e96: mov r15, r8
    r15 = v5908;

    // 0x142a54e99: xor r15, r9
    r15 = v5990;

    // 0x142a54ea0: mov rcx, r15
    rcx = v6001;

    // 0x142a54ea7: mov r10, r15
    r10 = v6001;

    // 0x142a54ec5: mov r15, r8
    r15 = v5908;

    // 0x142a54ec8: xor r15, r9
    r15 = v6048;

    // 0x142a54ecf: mov rcx, r15
    rcx = v6059;

    // 0x142a54ed6: mov r12, r15
    r12 = v6059;

    // 0x142a54f07: or rbx, rcx
    rbx = v6090;

    // 0x142a54f18: xor r8, r14
    r8 = v6140;

    // 0x142a54f1f: mov rcx, r8
    rcx = v6149;

    // 0x142a54f26: mov r12, r8
    r12 = v6149;

    // 0x142a54f5c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5488;

    // 0x142a54f72: imul rcx, rdi
    rcx = v5971;

    // 0x142a54f76: add rsi, r11
    rsi = t33;

    // 0x142a54f83: add rax, rsi
    rax = t34;

    // 0x142a54f86: add rax, rcx
    rax = t35;

    // 0x142a54f96: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3127;

    // 0x142a54fa4: sub rsi, r8
    rsi = t36;

    // 0x142a54fa7: add rcx, rsi
    rcx = t37;

    // 0x142a54fbb: add r9, rcx
    r9 = t38;

    // 0x142a54fcb: add rcx, rsi
    rcx = t39;

    // 0x142a54fd8: add rdi, rcx
    rdi = t40;

    // 0x142a54fdb: mov r10, qword ptr [rbp - 0x10]
    r10 = v2899;

    // 0x142a54fdf: imul rax, r10
    rax = v6299;

    // 0x142a55002: mov rax, r8
    rax = v6318;

    // 0x142a5500c: mov r8, r9
    r8 = v6349;

    // 0x142a5500f: imul r8, qword ptr [rbp - 0x40]
    r8 = v6451;

    // 0x142a55014: add r8, rax
    r8 = t41;

    // 0x142a55017: imul r8, r10
    r8 = v6457;

    // 0x142a55054: mov r14, rsi
    r14 = v6392;

    // 0x142a55057: xor r14, r12
    r14 = v6561;

    // 0x142a5505e: mov rcx, r14
    rcx = v6572;

    // 0x142a55065: mov rdx, r14
    rdx = v6572;

    // 0x142a55083: mov r14, rsi
    r14 = v6392;

    // 0x142a55086: xor r14, rax
    r14 = v6619;

    // 0x142a5508d: mov rcx, r14
    rcx = v6630;

    // 0x142a55094: mov r12, r14
    r12 = v6630;

    // 0x142a550bf: mov r10, rsi
    r10 = v6392;

    // 0x142a550c2: xor r10, r14
    r10 = v6686;

    // 0x142a550c9: mov rcx, r10
    rcx = v6697;

    // 0x142a550d0: mov r12, r10
    r12 = v6697;

    // 0x142a550fb: xor rsi, r14
    rsi = v6753;

    // 0x142a55102: mov rcx, rsi
    rcx = v6762;

    // 0x142a55109: mov r12, rsi
    r12 = v6762;

    // 0x142a5514b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4970;

    // 0x142a55161: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5836;

    // 0x142a55165: or rdx, qword ptr [rbp - 0x90]
    rdx = v5751;

    // 0x142a5517d: mov r10, rdx
    r10 = v6933;

    // 0x142a55189: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4931;

    // 0x142a5518d: or rdx, qword ptr [rbp - 0x80]
    rdx = v4853;

    // 0x142a55194: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4758;

    // 0x142a5519e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5488;

    // 0x142a551b7: mov r12, qword ptr [rbp - 0x88]
    r12 = v4539;

    // 0x142a551be: or rsi, r12
    rsi = v7034;

    // 0x142a551c5: mov rbx, rsi
    rbx = v7036;

    // 0x142a551d9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2857;

    // 0x142a551e0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3071;

    // 0x142a551f4: sub rax, rdi
    rax = v7083;

    // 0x142a55204: mov r10, qword ptr [rbp - 0x68]
    r10 = v6432;

    // 0x142a55208: add rdi, r10
    rdi = v7109;

    // 0x142a5520b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4021;

    // 0x142a5520f: imul rcx, rsi
    rcx = v7101;

    // 0x142a5522a: sub rax, r9
    rax = v7142;

    // 0x142a5523a: add r9, r10
    r9 = v7109;

    // 0x142a5523d: imul rbx, rsi
    rbx = v7164;

    // 0x142a55241: mov r10, rsi
    r10 = v7119;

    // 0x142a55251: mov rsi, r14
    rsi = v7062;

    // 0x142a55257: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3315;

    // 0x142a5525b: mov r8, rdx
    r8 = v7205;

    // 0x142a5527c: mov r14, rdi
    r14 = v7240;

    // 0x142a5529a: mov rdx, rax
    rdx = v7261;

    // 0x142a552b8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6227;

    // 0x142a552cc: mov r11, qword ptr [rbp - 0x30]
    r11 = v2931;

    // 0x142a552d0: imul r14, r11
    r14 = v7248;

    // 0x142a55303: imul rax, r13
    rax = v7292;

    // 0x142a5530a: mov r14, r9
    r14 = v7209;

    // 0x142a5530d: mov rax, qword ptr [rbp - 0x150]
    rax = v6465;

    // 0x142a5531c: mov rax, qword ptr [rbp - 0x10]
    rax = v2899;

    // 0x142a55320: imul rcx, rax
    rcx = v7125;

    // 0x142a55328: imul rbx, rax
    rbx = v7186;

    // 0x142a5532c: imul rsi, rax
    rsi = v7440;

    // 0x142a55358: mov r9, r8
    r9 = v7471;

    // 0x142a55374: mov r8, rdx
    r8 = v7592;

    // 0x142a5537b: or rdi, r8
    rdi = v7602;

    // 0x142a553bb: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3142;

    // 0x142a553c2: sub rdi, r15
    rdi = t42;

    // 0x142a553c5: add rdi, rdx
    rdi = v7725;

    // 0x142a553d2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2857;

    // 0x142a553d9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2974;

    // 0x142a553f0: imul rax, qword ptr [rbp - 0x158]
    rax = v7764;

    // 0x142a55409: mov rcx, rdx
    rcx = v7743;

    // 0x142a5540f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7211;

    // 0x142a55430: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7261;

    // 0x142a55444: imul r8, r11
    r8 = v7815;

    // 0x142a5545b: imul r9, r13
    r9 = v7844;

    // 0x142a55466: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2899;

    // 0x142a5546a: imul rdi, rcx
    rdi = v7733;

    // 0x142a5546e: add rdi, r15
    rdi = t43;

    // 0x142a55474: imul rdx, rcx
    rdx = v7886;

    // 0x142a554ac: mov rax, qword ptr [rbp - 0x148]
    rax = v7363;

    // 0x142a554b7: mov r15, r14
    r15 = v7448;

    // 0x142a554d1: mov rax, r14
    rax = v8042;

    // 0x142a554e1: or rsi, rax
    rsi = v8052;

    // 0x142a55532: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3168;

    // 0x142a55539: sub rsi, rcx
    rsi = t44;

    // 0x142a5553c: add rsi, rax
    rsi = v8219;

    // 0x142a5553f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2899;

    // 0x142a55543: imul rsi, r9
    rsi = v8227;

    // 0x142a55547: add rsi, rcx
    rsi = t45;

    // 0x142a55558: mov r11, qword ptr [rbp - 0x20]
    r11 = v2857;

    // 0x142a5555f: mov r14, qword ptr [rbp - 0x70]
    r14 = v7261;

    // 0x142a55563: mov rax, r14
    rax = v8271;

    // 0x142a55594: mov rdx, rsi
    rdx = v8312;

    // 0x142a55597: mov r10, rsi
    r10 = v8312;

    // 0x142a555a1: mov r12, r15
    r12 = v8007;

    // 0x142a555a7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2931;

    // 0x142a555ab: imul rdx, rbx
    rdx = v8337;

    // 0x142a555af: mov r15, qword ptr [rbp - 0x60]
    r15 = v7211;

    // 0x142a555c6: imul rdi, r13
    rdi = v8285;

    // 0x142a555e3: mov r8, qword ptr [rbp - 0x48]
    r8 = v7471;

    // 0x142a555f1: mov rcx, r8
    rcx = v8419;

    // 0x142a55611: imul r8, r9
    r8 = v8449;

    // 0x142a5561b: imul rsi, r9
    rsi = v8383;

    // 0x142a5561f: mov r8, r9
    r8 = v8235;

    // 0x142a55633: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3071;

    // 0x142a5563a: mov rdx, r9
    rdx = v8513;

    // 0x142a5565d: mov rdx, r14
    rdx = v8271;

    // 0x142a55670: imul rdi, r13
    rdi = v8564;

    // 0x142a55674: imul rcx, rbx
    rcx = v8535;

    // 0x142a556a5: add r14, qword ptr [rbp - 0x178]
    r14 = t46;

    // 0x142a556ac: add r14, rsi
    r14 = t47;

    // 0x142a556de: mov rsi, r14
    rsi = v8633;

    // 0x142a556e1: and rsi, rdi
    rsi = t48;

    // 0x142a556eb: sub rsi, rax
    rsi = t49;

    // 0x142a556f8: add rax, rsi
    rax = t50;

    // 0x142a556fe: imul rdx, r8
    rdx = v8606;

    // 0x142a55702: imul rax, r8
    rax = v8723;

    // 0x142a55706: mov r13, r8
    r13 = v8491;

    // 0x142a55709: add rax, r10
    rax = t51;

    // 0x142a5571d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6320;

    // 0x142a55724: add rax, rdx
    rax = t52;

    // 0x142a55731: add rcx, rax
    rcx = t53;

    // 0x142a55749: add rax, rdx
    rax = t54;

    // 0x142a5574c: sub rax, rcx
    rax = v8810;

    // 0x142a55759: add rdx, rax
    rdx = t55;

    // 0x142a5575c: mov r10, qword ptr [rbp - 0x68]
    r10 = v6432;

    // 0x142a55760: add rcx, r10
    rcx = v8836;

    // 0x142a55763: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4021;

    // 0x142a55767: imul rdx, rdi
    rdx = v8828;

    // 0x142a5576b: add rdx, rcx
    rdx = t56;

    // 0x142a5578b: imul rdx, r8
    rdx = v8852;

    // 0x142a5578f: mov rsi, r12
    rsi = v8335;

    // 0x142a5579a: imul rcx, rbx
    rcx = v8879;

    // 0x142a557ab: mov rax, qword ptr [rbp - 0x58]
    rax = v3315;

    // 0x142a557c3: mov rsi, r11
    rsi = v8262;

    // 0x142a557d9: mov rax, qword ptr [rbp - 0x38]
    rax = v4558;

    // 0x142a557dd: or rax, qword ptr [rbp - 0x138]
    rax = v8978;

    // 0x142a557e4: imul rax, rcx
    rax = v8970;

    // 0x142a557eb: mov r11, rax
    r11 = v8991;

    // 0x142a55835: imul rdx, rdi
    rdx = v9029;

    // 0x142a5584c: imul rsi, r8
    rsi = v9068;

    // 0x142a55864: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3194;

    // 0x142a5586b: mov rsi, r14
    rsi = v9119;

    // 0x142a55875: mov rcx, rsi
    rcx = v9130;

    // 0x142a5587c: mov rax, rsi
    rax = v9130;

    // 0x142a55890: mov r8, r14
    r8 = v9119;

    // 0x142a5589a: mov rcx, r8
    rcx = v9170;

    // 0x142a558a1: mov r9, r8
    r9 = v9170;

    // 0x142a558b9: mov r15, r9
    r15 = v9217;

    // 0x142a558c6: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3097;

    // 0x142a558cd: mov r8, rdx
    r8 = v9225;

    // 0x142a558d0: xor r8, rdi
    r8 = v9223;

    // 0x142a558d7: mov rcx, r8
    rcx = v9236;

    // 0x142a558de: mov rsi, r8
    rsi = v9236;

    // 0x142a558f2: mov r10, rdx
    r10 = v9225;

    // 0x142a558f5: mov r12, rdx
    r12 = v9225;

    // 0x142a558f8: xor r10, r9
    r10 = v9265;

    // 0x142a558ff: mov rcx, r10
    rcx = v9278;

    // 0x142a55906: mov rdx, r10
    rdx = v9278;

    // 0x142a55938: mov r8, r12
    r8 = v9269;

    // 0x142a5593b: xor r8, rsi
    r8 = v9345;

    // 0x142a55942: mov rcx, r8
    rcx = v9356;

    // 0x142a55949: mov r9, r8
    r9 = v9356;

    // 0x142a5596a: imul r11, r13
    r11 = v8999;

    // 0x142a5599c: mov r8, r12
    r8 = v9269;

    // 0x142a5599f: xor r8, rdi
    r8 = v9471;

    // 0x142a559a6: mov rcx, r8
    rcx = v9482;

    // 0x142a559ad: mov r9, r8
    r9 = v9482;

    // 0x142a559df: mov rdi, r14
    rdi = v9119;

    // 0x142a559e9: mov rcx, rdi
    rcx = v9566;

    // 0x142a559f0: mov r8, rdi
    r8 = v9566;

    // 0x142a559f7: shr r8, cl
    r8 = v9581;

    // 0x142a55a1b: mov r8, r14
    r8 = v9119;

    // 0x142a55a25: mov rcx, r8
    rcx = v9633;

    // 0x142a55a2c: mov r9, r8
    r9 = v9633;

    // 0x142a55a60: mov r9, r14
    r9 = v9119;

    // 0x142a55a6a: mov rcx, r9
    rcx = v9716;

    // 0x142a55a71: mov r8, r9
    r8 = v9716;

    // 0x142a55a9e: mov r9, rax
    r9 = v9784;

    // 0x142a55aa5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3084;

    // 0x142a55aac: mov rax, r8
    rax = v9804;

    // 0x142a55ab9: xor rax, r10
    rax = t57;

    // 0x142a55abc: imul rax, r10
    rax = t58;

    // 0x142a55ac0: mov rcx, rax
    rcx = v9817;

    // 0x142a55ac3: shr rcx, 0x3c
    rcx = t59;

    // 0x142a55ac7: mov rdx, rax
    rdx = v9817;

    // 0x142a55aca: shr rdx, 0x20
    rdx = t60;

    // 0x142a55ace: shr rdx, cl
    rdx = t61;

    // 0x142a55ad1: xor rdx, rax
    rdx = t62;

    // 0x142a55ade: mov rdi, r8
    rdi = v9804;

    // 0x142a55ae1: xor rdi, rsi
    rdi = t63;

    // 0x142a55ae4: imul rdi, rsi
    rdi = t64;

    // 0x142a55ae8: mov rcx, rdi
    rcx = v9864;

    // 0x142a55aeb: shr rcx, 0x3c
    rcx = t65;

    // 0x142a55aef: mov rax, rdi
    rax = v9864;

    // 0x142a55af2: shr rax, 0x20
    rax = t66;

    // 0x142a55af6: shr rax, cl
    rax = t67;

    // 0x142a55af9: imul rdx, r10
    rdx = t68;

    // 0x142a55afd: xor rax, rdi
    rax = t69;

    // 0x142a55b00: imul rax, rsi
    rax = t70;

    // 0x142a55b04: xor rdx, rax
    rdx = t71;

    // 0x142a55b11: mov rdi, r8
    rdi = v9804;

    // 0x142a55b14: mov r10, r8
    r10 = v9804;

    // 0x142a55b17: xor rdi, rsi
    rdi = t72;

    // 0x142a55b1a: imul rdi, rsi
    rdi = t73;

    // 0x142a55b1e: mov rcx, rdi
    rcx = v9928;

    // 0x142a55b21: shr rcx, 0x3c
    rcx = t74;

    // 0x142a55b25: mov r8, rdi
    r8 = v9928;

    // 0x142a55b28: shr r8, 0x20
    r8 = t75;

    // 0x142a55b2c: shr r8, cl
    r8 = t76;

    // 0x142a55b39: xor rcx, rdx
    rcx = t77;

    // 0x142a55b3c: mov r11, rcx
    r11 = v9959;

    // 0x142a55b46: xor r8, rdi
    r8 = t78;

    // 0x142a55b49: imul r8, rsi
    r8 = t79;

    // 0x142a55b4d: xor r8, rax
    r8 = t80;

    // 0x142a55b5a: xor rcx, r8
    rcx = t81;

    // 0x142a55b5d: mov r14, rcx
    r14 = v9999;

    // 0x142a55b71: mov rsi, r10
    rsi = v9919;

    // 0x142a55b74: xor rsi, rdx
    rsi = t82;

    // 0x142a55b77: imul rsi, rdx
    rsi = t83;

    // 0x142a55b7b: mov rcx, rsi
    rcx = v10030;

    // 0x142a55b7e: shr rcx, 0x3c
    rcx = t84;

    // 0x142a55b82: mov rdi, rsi
    rdi = v10030;

    // 0x142a55b85: shr rdi, 0x20
    rdi = t85;

    // 0x142a55b89: shr rdi, cl
    rdi = t86;

    // 0x142a55b8c: xor rdi, rsi
    rdi = t87;

    // 0x142a55b8f: imul rdi, rdx
    rdi = t88;

    // 0x142a55b93: xor rdi, rax
    rdi = t89;

    // 0x142a55ba0: xor rcx, rdi
    rcx = t90;

    // 0x142a55ba3: mov rsi, rcx
    rsi = v10079;

    // 0x142a55bb1: mov r8, qword ptr [rbp - 0x30]
    r8 = v2931;

    // 0x142a55bc5: sub rdx, rbx
    rdx = v10114;

    // 0x142a55bd6: imul rdx, rcx
    rdx = v10116;

    // 0x142a55bda: mov r12, rdx
    r12 = v10148;

    // 0x142a55be4: mov rcx, r14
    rcx = v10006;

    // 0x142a55be7: or rcx, r11
    rcx = t91;

    // 0x142a55bec: or rcx, rsi
    rcx = t92;

    // 0x142a55bef: sete dl
    rdx = t93;

    // 0x142a55bf2: mov r9, rdx
    r9 = v10188;

    // 0x142a55bff: mov rsi, r10
    rsi = v9919;

    // 0x142a55c02: xor rsi, rdx
    rsi = t94;

    // 0x142a55c05: imul rsi, rdx
    rsi = t95;

    // 0x142a55c09: mov rcx, rsi
    rcx = v10203;

    // 0x142a55c0c: shr rcx, 0x3c
    rcx = t96;

    // 0x142a55c10: mov rdi, rsi
    rdi = v10203;

    // 0x142a55c13: shr rdi, 0x20
    rdi = t97;

    // 0x142a55c17: shr rdi, cl
    rdi = t98;

    // 0x142a55c1a: and r9d, r8d
    r9 = t99;

    // 0x142a55c1d: mov r14, r9
    r14 = v10233;

    // 0x142a55c27: xor rdi, rsi
    rdi = t100;

    // 0x142a55c2a: imul rdi, rdx
    rdi = t101;

    // 0x142a55c2e: xor rdi, rax
    rdi = t102;

    // 0x142a55c31: lea r11, [rbx + r12]
    r11 = v10152;

    // 0x142a55c35: sub rdi, r11
    rdi = t103;

    // 0x142a55c42: add rbx, rdi
    rbx = t104;

    // 0x142a55c4f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4623;

    // 0x142a55c56: xor rdx, rax
    rdx = v10291;

    // 0x142a55c5d: mov rcx, rdx
    rcx = v10302;

    // 0x142a55c64: mov rdi, rdx
    rdi = v10302;

    // 0x142a55c7c: mov r12, rdi
    r12 = v10342;

    // 0x142a55c86: mov r15, qword ptr [rbp - 0x28]
    r15 = v6973;

    // 0x142a55c97: mov r9, qword ptr [rbp - 0x80]
    r9 = v7452;

    // 0x142a55c9b: mov rdi, r9
    rdi = v10373;

    // 0x142a55c9e: xor rdi, rdx
    rdi = v10371;

    // 0x142a55ca5: mov rcx, rdi
    rcx = v10384;

    // 0x142a55cac: mov rax, rdi
    rax = v10384;

    // 0x142a55cb6: mov r10, qword ptr [rbp - 0x18]
    r10 = v7322;

    // 0x142a55cda: mov r8, r9
    r8 = v10373;

    // 0x142a55cdd: mov rdx, r9
    rdx = v10373;

    // 0x142a55ce0: xor r8, rdi
    r8 = v10462;

    // 0x142a55ce7: mov rcx, r8
    rcx = v10475;

    // 0x142a55cee: mov rsi, r8
    rsi = v10475;

    // 0x142a55cff: imul rbx, r14
    rbx = t105;

    // 0x142a55d0a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2857;

    // 0x142a55d1e: add r11, rbx
    r11 = t106;

    // 0x142a55d2b: sub r8, r11
    r8 = t107;

    // 0x142a55d35: mov r9, r8
    r9 = v10564;

    // 0x142a55d38: imul r9, rcx
    r9 = v10585;

    // 0x142a55d43: mov rdi, r12
    rdi = v10349;

    // 0x142a55d46: sub rdi, r11
    rdi = t108;

    // 0x142a55d49: sub rdi, r9
    rdi = t109;

    // 0x142a55d56: add rcx, rdi
    rcx = t110;

    // 0x142a55d59: imul rcx, r10
    rcx = v10622;

    // 0x142a55d61: sub rdi, rcx
    rdi = t111;

    // 0x142a55d6e: add r14, rdi
    r14 = t112;

    // 0x142a55d9d: mov rax, rdx
    rax = v10466;

    // 0x142a55da0: xor rax, r9
    rax = v10703;

    // 0x142a55da7: mov rcx, rax
    rcx = v10714;

    // 0x142a55dae: mov r12, rax
    r12 = v10714;

    // 0x142a55de9: mov rax, rdx
    rax = v10466;

    // 0x142a55dec: xor rax, r10
    rax = v10797;

    // 0x142a55df3: mov rcx, rax
    rcx = v10808;

    // 0x142a55dfa: mov r12, rax
    r12 = v10808;

    // 0x142a55e04: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8910;

    // 0x142a55e0b: mov r9, qword ptr [rbp - 0x120]
    r9 = v9098;

    // 0x142a55e12: mov r15, qword ptr [rbp - 0x38]
    r15 = v9412;

    // 0x142a55e47: xor rdx, r12
    rdx = v10901;

    // 0x142a55e4e: mov rcx, rdx
    rcx = v10910;

    // 0x142a55e55: mov r9, rdx
    r9 = v10910;

    // 0x142a55e79: sub r9, r11
    r9 = t113;

    // 0x142a55e7c: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v10587;

    // 0x142a55e83: sub r9, r15
    r9 = t114;

    // 0x142a55e86: sub r9, qword ptr [rbp - 0x30]
    r9 = t115;

    // 0x142a55e8a: sub r9, r14
    r9 = v11011;

    // 0x142a55e97: add r13, r9
    r13 = t116;

    // 0x142a55ea2: sub rdi, rax
    rdi = v10645;

    // 0x142a55eaf: add rdi, rcx
    rdi = t117;

    // 0x142a55eb2: mov r12, qword ptr [rbp - 0x88]
    r12 = v4539;

    // 0x142a55eb9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2899;

    // 0x142a55eca: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3692;

    // 0x142a55ed1: xor rbx, r9
    rbx = v11072;

    // 0x142a55ed8: mov rcx, rbx
    rcx = v11083;

    // 0x142a55edf: mov rdx, rbx
    rdx = v11083;

    // 0x142a55ee9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4021;

    // 0x142a55efe: sub rdx, qword ptr [rbp - 0x1c0]
    rdx = v11132;

    // 0x142a55f0c: sub rdx, qword ptr [rbp - 0x1b8]
    rdx = t118;

    // 0x142a55f13: sub r8, r15
    r8 = t119;

    // 0x142a55f16: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10630;

    // 0x142a55f1a: sub r8, rbx
    r8 = t120;

    // 0x142a55f1d: sub r8, r14
    r8 = v11173;

    // 0x142a55f20: sub rdx, r15
    rdx = t121;

    // 0x142a55f23: sub rdx, rbx
    rdx = t122;

    // 0x142a55f26: sub rdx, r14
    rdx = v11197;

    // 0x142a55f29: sub r8, r13
    r8 = v11181;

    // 0x142a55f2c: sub rdx, r13
    rdx = v11205;

    // 0x142a55f2f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7300;

    // 0x142a55f33: mov r14, qword ptr [rbp - 0x28]
    r14 = v10433;

    // 0x142a55f3e: mov r9, rcx
    r9 = v11233;

    // 0x142a55f4d: sub r8, rdi
    r8 = v11213;

    // 0x142a55f54: sub rdx, rdi
    rdx = v11221;

    // 0x142a55f57: sub rdx, r8
    rdx = v11282;

    // 0x142a55f64: add rcx, rdx
    rcx = t123;

    // 0x142a55f67: add r11, qword ptr [rbp - 0x1a8]
    r11 = t124;

    // 0x142a55f6e: add r11, r15
    r11 = t125;

    // 0x142a55f71: add r11, rbx
    r11 = t126;

    // 0x142a55f74: add r11, rax
    r11 = v11324;

    // 0x142a55f77: add r11, rdi
    r11 = v11332;

    // 0x142a55f7a: add r11, r8
    r11 = v11340;

    // 0x142a55f87: add rax, r11
    rax = t127;

    // 0x142a55f8a: imul rcx, rsi
    rcx = v11300;

    // 0x142a55f8e: mov r12, rsi
    r12 = v11114;

    // 0x142a55f95: add rax, rcx
    rax = t128;

    // 0x142a55fa9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2857;

    // 0x142a55fb0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3315;

    // 0x142a55fb4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2844;

    // 0x142a55fbb: sub rcx, rdi
    rcx = t129;

    // 0x142a55fbe: add rcx, rax
    rcx = t130;

    // 0x142a55fcb: add rax, rcx
    rax = t131;

    // 0x142a55fce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10233;

    // 0x142a55fd5: or rcx, qword ptr [rbp - 0x68]
    rcx = t132;

    // 0x142a55fdd: imul rax, rcx
    rax = t133;

    // 0x142a55fe1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3058;

    // 0x142a55fe8: sub rdx, rdi
    rdx = t134;

    // 0x142a55ff2: sub rdx, rax
    rdx = t135;

    // 0x142a55ff5: mov rcx, rdx
    rcx = v11488;

    // 0x142a55ff8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10572;

    // 0x142a55ffc: imul rcx, rbx
    rcx = v11496;

    // 0x142a56000: add rax, rcx
    rax = t136;

    // 0x142a56003: mov rsi, rax
    rsi = v11504;

    // 0x142a56006: neg rsi
    rsi = t137;

    // 0x142a56009: mov r10, qword ptr [rbp - 0x18]
    r10 = v10415;

    // 0x142a5600d: mov r13, r10
    r13 = v11522;

    // 0x142a56010: imul r13, rsi
    r13 = v11514;

    // 0x142a56014: add rcx, r13
    rcx = t138;

    // 0x142a56017: sub rdx, rcx
    rdx = t139;

    // 0x142a5601a: mov r8, r14
    r8 = v11231;

    // 0x142a56021: mov rcx, r9
    rcx = v11244;

    // 0x142a56024: mov r15, qword ptr [rbp - 0x38]
    r15 = v10946;

    // 0x142a56028: or rcx, r15
    rcx = v11554;

    // 0x142a56032: lea r14, [rax + rdi]
    r14 = t140;

    // 0x142a56036: add rax, r13
    rax = t141;

    // 0x142a56039: add rax, r8
    rax = v11576;

    // 0x142a5603c: neg rax
    rax = t142;

    // 0x142a56043: sub rdx, r8
    rdx = v11538;

    // 0x142a56046: sub rdx, rax
    rdx = v11604;

    // 0x142a56052: mov r9, qword ptr [rbp - 0x48]
    r9 = v7471;

    // 0x142a56059: sub rsi, rdi
    rsi = t143;

    // 0x142a5605c: add rsi, r9
    rsi = v11646;

    // 0x142a5605f: sub rsi, r8
    rsi = v11654;

    // 0x142a56062: sub rsi, r13
    rsi = t144;

    // 0x142a56065: add r13, r14
    r13 = t145;

    // 0x142a56068: add r13, r8
    r13 = v11678;

    // 0x142a56070: sub rsi, rdx
    rsi = v11670;

    // 0x142a56073: sub rsi, rax
    rsi = v11698;

    // 0x142a56076: add r13, rax
    r13 = v11686;

    // 0x142a56079: add r13, rdx
    r13 = v11714;

    // 0x142a5607c: imul rsi, r12
    rsi = v11706;

    // 0x142a56080: add r13, rsi
    r13 = t146;

    // 0x142a56097: mov r13, qword ptr [rbp - 0x198]
    r13 = v3028;

    // 0x142a5609e: sub rdx, r13
    rdx = t147;

    // 0x142a560aa: mov rax, qword ptr [rbp - 0xc8]
    rax = v7894;

    // 0x142a560be: add rcx, rdx
    rcx = t148;

    // 0x142a560c1: imul rcx, qword ptr [rbp - 0x30]
    rcx = t149;

    // 0x142a560c6: lea rsi, [rcx + r13]
    rsi = t150;

    // 0x142a560ca: sub rax, rsi
    rax = t151;

    // 0x142a560cd: mov rdi, rax
    rdi = v11814;

    // 0x142a560d0: imul rdi, rbx
    rdi = v11822;

    // 0x142a560d4: add rsi, rdi
    rsi = t152;

    // 0x142a560d7: add rcx, rdi
    rcx = t153;

    // 0x142a560da: mov rdx, rcx
    rdx = v11836;

    // 0x142a560dd: neg rdx
    rdx = t154;

    // 0x142a560e0: mov r14, r10
    r14 = v11522;

    // 0x142a560e3: mov r11, r10
    r11 = v11522;

    // 0x142a560e6: imul r14, rdx
    r14 = v11846;

    // 0x142a560ea: add rdi, r14
    rdi = t155;

    // 0x142a560ed: sub rax, rdi
    rax = t156;

    // 0x142a560f0: mov r10, qword ptr [rbp - 0x28]
    r10 = v10433;

    // 0x142a560f4: mov r8, r10
    r8 = v11878;

    // 0x142a56105: imul rdi, r13
    rdi = t157;

    // 0x142a56109: sub rdi, rcx
    rdi = t158;

    // 0x142a5610c: sub rdi, r8
    rdi = v11892;

    // 0x142a5610f: sub rdi, r14
    rdi = t159;

    // 0x142a56116: sub rax, r8
    rax = v11870;

    // 0x142a56119: sub rax, rdi
    rax = v11920;

    // 0x142a5611c: add rcx, r14
    rcx = t160;

    // 0x142a5611f: sub rdx, r13
    rdx = t161;

    // 0x142a56122: add rdx, qword ptr [rbp - 0x70]
    rdx = v11944;

    // 0x142a56126: sub rdx, r8
    rdx = v11952;

    // 0x142a56129: sub rdx, r14
    rdx = t162;

    // 0x142a5612c: add r14, rsi
    r14 = t163;

    // 0x142a5612f: add rcx, r8
    rcx = v11936;

    // 0x142a56132: add r14, r8
    r14 = v11976;

    // 0x142a56135: add rcx, rdi
    rcx = v11984;

    // 0x142a56138: sub rdx, rdi
    rdx = v11968;

    // 0x142a5613b: add r14, rdi
    r14 = v11992;

    // 0x142a5613e: neg rcx
    rcx = t164;

    // 0x142a56141: mov r13, qword ptr [rbp - 0x50]
    r13 = v11233;

    // 0x142a56149: sub rax, rcx
    rax = v11928;

    // 0x142a5614c: sub rdx, rcx
    rdx = v12008;

    // 0x142a5614f: add r14, rcx
    r14 = v12016;

    // 0x142a56152: mov r12, qword ptr [rbp - 0x10]
    r12 = v11257;

    // 0x142a5615a: sub rdx, rax
    rdx = v12046;

    // 0x142a5615d: add r14, rax
    r14 = v12054;

    // 0x142a56160: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11114;

    // 0x142a56164: imul rdx, rsi
    rdx = v12068;

    // 0x142a56168: add r14, rdx
    r14 = t165;

    // 0x142a56172: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v10079;

    // 0x142a56179: or rcx, qword ptr [rbp - 0x1d0]
    rcx = t166;

    // 0x142a56186: mov dl, byte ptr [rbp - 0x170]
    rdx = t167;

    // 0x142a5618e: or rcx, qword ptr [rbp - 0x1d8]
    rcx = t168;

    // 0x142a56195: setne cl
    rcx = t169;

    // 0x142a56198: or cl, dl
    rcx = t169;

    // 0x142a5619a: and cl, al
    rcx = t170;

    // 0x142a5619c: mov rdx, rbx
    rdx = v11498;

    // 0x142a561a2: mov r14, rsi
    r14 = v12084;

    // 0x142a561a5: movzx eax, cl
    rax = t171;

    // 0x142a561a8: or rdx, rax
    rdx = t172;

    // 0x142a561ab: or rdx, r12
    rdx = v12167;

    // 0x142a561ae: mov rdi, r10
    rdi = v11878;

    // 0x142a561b1: or rdx, r10
    rdx = v12174;

    // 0x142a561b4: or rdx, qword ptr [rbp - 0xa8]
    rdx = v12183;

    // 0x142a561bb: or rdx, r11
    rdx = t173;

    // 0x142a561c5: mov rax, qword ptr [rbp - 0x98]
    rax = v11469;

    // 0x142a561cc: imul rax, rdx
    rax = t174;

    // 0x142a561d0: mov r9, qword ptr [rbp - 0x20]
    r9 = v2857;

    // 0x142a561dd: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v8633;

    // 0x142a561e4: shr rsi, cl
    rsi = t175;

    // 0x142a561e7: add rax, qword ptr [rbp - 0xd8]
    rax = t176;

    // 0x142a561f5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3084;

    // 0x142a561fc: sub rsi, rcx
    rsi = t177;

    // 0x142a561ff: mov rax, qword ptr [rbp - 0xc0]
    rax = v4970;

    // 0x142a56212: mov rax, qword ptr [rbp - 0x90]
    rax = v6933;

    // 0x142a5621d: mov r12, rbx
    r12 = v11498;

    // 0x142a56237: imul rdx, rcx
    rdx = t178;

    // 0x142a5623b: sub rdx, rax
    rdx = v12338;

    // 0x142a56242: add rdx, rax
    rdx = v12332;

    // 0x142a5624f: mov r11, qword ptr [rbp - 0x48]
    r11 = v7471;

    // 0x142a56256: sub rsi, rdx
    rsi = v12270;

    // 0x142a56259: lea r8, [rdx + rcx]
    r8 = v12268;

    // 0x142a56260: mov rdi, rdx
    rdi = v12383;

    // 0x142a56263: sub rdx, rcx
    rdx = t179;

    // 0x142a56270: mov rcx, r9
    rcx = v12221;

    // 0x142a562bf: add rdx, rcx
    rdx = v12393;

    // 0x142a562c2: add rdx, r11
    rdx = v12494;

    // 0x142a562c9: add r8, rdi
    r8 = v12381;

    // 0x142a562cc: mov rax, rsi
    rax = v12373;

    // 0x142a562cf: sub rax, rdi
    rax = v12522;

    // 0x142a562d2: sub rdx, rdi
    rdx = v12502;

    // 0x142a562d5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11257;

    // 0x142a562dd: add r8, rax
    r8 = v12514;

    // 0x142a562e0: sub rdx, rax
    rdx = v12532;

    // 0x142a562e3: imul rdx, r14
    rdx = v12554;

    // 0x142a562e7: add rdx, r8
    rdx = t180;

    // 0x142a562f8: mov r11, qword ptr [rbp - 0x190]
    r11 = v3097;

    // 0x142a56303: mov rax, qword ptr [rbp - 0xe0]
    rax = v3181;

    // 0x142a5630d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9784;

    // 0x142a56315: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v8312;

    // 0x142a5631f: sub r9, rsi
    r9 = v12611;

    // 0x142a56322: imul r9, qword ptr [rbp - 0x30]
    r9 = t181;

    // 0x142a56327: sub r11, rsi
    r11 = v12595;

    // 0x142a5632a: sub r11, r9
    r11 = t182;

    // 0x142a5632d: lea r14, [rsi + rax]
    r14 = v12593;

    // 0x142a56331: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8419;

    // 0x142a5633b: sub rcx, r9
    rcx = t183;

    // 0x142a5633e: mov rdi, rcx
    rdi = v12659;

    // 0x142a56341: imul rdi, r12
    rdi = v12667;

    // 0x142a56345: sub r11, rdi
    r11 = t184;

    // 0x142a56348: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10415;

    // 0x142a5634c: imul rdx, r11
    rdx = v12673;

    // 0x142a56350: sub rcx, rdi
    rcx = t185;

    // 0x142a56353: sub rcx, rdx
    rcx = t186;

    // 0x142a56356: mov r12, qword ptr [rbp - 0x28]
    r12 = v10433;

    // 0x142a5635e: sub r11, rdx
    r11 = t187;

    // 0x142a56361: sub r11, r12
    r11 = v12709;

    // 0x142a56367: sub r8, r9
    r8 = t188;

    // 0x142a5636a: sub r8, rdi
    r8 = t189;

    // 0x142a5636d: sub r8, r12
    r8 = v12741;

    // 0x142a56378: sub rcx, r12
    rcx = v12695;

    // 0x142a5637b: sub rcx, r8
    rcx = v12769;

    // 0x142a56385: sub r10, rsi
    r10 = v12785;

    // 0x142a56388: lea rsi, [r14 + r9]
    rsi = t190;

    // 0x142a5638c: sub r10, r9
    r10 = t191;

    // 0x142a5638f: add rsi, rdi
    rsi = t192;

    // 0x142a56392: sub r10, rdi
    r10 = t193;

    // 0x142a56395: sub r11, r8
    r11 = v12717;

    // 0x142a5639c: sub rcx, r11
    rcx = v12777;

    // 0x142a563a3: sub r10, r12
    r10 = v12819;

    // 0x142a563a6: sub r10, rdx
    r10 = t194;

    // 0x142a563a9: sub r10, r8
    r10 = v12859;

    // 0x142a563ac: sub r10, r11
    r10 = v12867;

    // 0x142a563af: sub r10, rcx
    r10 = v12875;

    // 0x142a563bc: add rax, r10
    rax = t195;

    // 0x142a563bf: add rdx, rsi
    rdx = t196;

    // 0x142a563c2: add rdx, r12
    rdx = v12901;

    // 0x142a563c5: add rdx, r8
    rdx = v12909;

    // 0x142a563c8: add rdx, r11
    rdx = v12917;

    // 0x142a563cb: add rdx, rcx
    rdx = v12925;

    // 0x142a563ce: mov r9, qword ptr [rbp - 0x40]
    r9 = v11114;

    // 0x142a563d2: imul rax, r9
    rax = v12893;

    // 0x142a563d6: add rdx, rax
    rdx = t197;

    // 0x142a563e0: mov rax, qword ptr [rbp - 0x200]
    rax = v3114;

    // 0x142a56415: mov r8, qword ptr [rbp - 0x18]
    r8 = v10415;

    // 0x142a56420: mov r13, qword ptr [rbp - 0x188]
    r13 = v3168;

    // 0x142a56427: mov rax, qword ptr [rbp - 0xc0]
    rax = v12434;

    // 0x142a5642e: sub rax, r13
    rax = t198;

    // 0x142a5643b: add r11, rax
    r11 = t199;

    // 0x142a5643e: imul r11, qword ptr [rbp - 0x30]
    r11 = t200;

    // 0x142a56443: add r13, r11
    r13 = t201;

    // 0x142a56446: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8893;

    // 0x142a5644a: sub rdi, r13
    rdi = t202;

    // 0x142a5644d: mov r10, rdi
    r10 = v13062;

    // 0x142a56450: imul r10, qword ptr [rbp - 0x78]
    r10 = v13070;

    // 0x142a56455: add r11, r10
    r11 = t203;

    // 0x142a56458: neg r11
    r11 = t204;

    // 0x142a5645b: mov rax, r8
    rax = v13008;

    // 0x142a5645e: imul rax, r11
    rax = v13084;

    // 0x142a56462: sub rdi, r10
    rdi = t205;

    // 0x142a56465: sub rdi, rax
    rdi = t206;

    // 0x142a56468: mov r12, rdi
    r12 = v13106;

    // 0x142a56470: sub r11, rax
    r11 = t207;

    // 0x142a56473: sub r11, r12
    r11 = v13120;

    // 0x142a56476: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11556;

    // 0x142a56496: mov rbx, r9
    rbx = v12941;

    // 0x142a56499: imul r8, rcx
    r8 = v12978;

    // 0x142a564a4: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3127;

    // 0x142a564af: mov r14, qword ptr [rbp - 0x58]
    r14 = v3315;

    // 0x142a564b3: sub rcx, r14
    rcx = t208;

    // 0x142a564b6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12414;

    // 0x142a564bd: sub rcx, rsi
    rcx = t209;

    // 0x142a564ca: add rdx, rcx
    rdx = t210;

    // 0x142a564dd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12197;

    // 0x142a564e4: imul rdx, rcx
    rdx = t211;

    // 0x142a564e8: add r9, rdx
    r9 = t212;

    // 0x142a564ef: mov r15, qword ptr [rbp - 0x208]
    r15 = v3129;

    // 0x142a564f6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8695;

    // 0x142a564fd: sub rsi, r15
    rsi = v13282;

    // 0x142a56500: mov r9, qword ptr [rbp - 0x90]
    r9 = v12314;

    // 0x142a56519: sub rdx, r9
    rdx = v13300;

    // 0x142a56521: add rdx, r9
    rdx = v13294;

    // 0x142a56524: add r15, rdx
    r15 = v13316;

    // 0x142a56527: sub rsi, rdx
    rsi = v13284;

    // 0x142a5652d: mov r14, rdx
    r14 = v13340;

    // 0x142a56535: add r15, r14
    r15 = v13350;

    // 0x142a56538: sub rsi, r14
    rsi = v13332;

    // 0x142a5653b: sub rdx, r14
    rdx = v13340;

    // 0x142a5653e: mov r9, qword ptr [rbp - 0x10]
    r9 = v11257;

    // 0x142a56546: add r15, rsi
    r15 = v13380;

    // 0x142a56549: sub rdx, rsi
    rdx = v13370;

    // 0x142a56550: add rdx, r15
    rdx = v13384;

    // 0x142a56553: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3142;

    // 0x142a5655a: mov r15, qword ptr [rbp - 0x198]
    r15 = v3028;

    // 0x142a56561: sub rsi, r15
    rsi = t213;

    // 0x142a56564: imul rsi, rcx
    rsi = t214;

    // 0x142a56568: add rsi, r15
    rsi = t215;

    // 0x142a56572: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3155;

    // 0x142a56579: mov r14, qword ptr [rbp - 0x80]
    r14 = v7452;

    // 0x142a5657d: sub r14, rsi
    r14 = t216;

    // 0x142a56580: imul r14, rbx
    r14 = v13451;

    // 0x142a56584: add r14, rsi
    r14 = t217;

    // 0x142a5658b: sub rdi, r12
    rdi = v13106;

    // 0x142a5658e: sub rdi, r11
    rdi = v13482;

    // 0x142a56591: mov r15, qword ptr [rbp - 0xc8]
    r15 = v7894;

    // 0x142a56598: sub r15, r13
    r15 = t202;

    // 0x142a5659b: sub r15, r10
    r15 = t218;

    // 0x142a5659e: sub r15, r12
    r15 = v13508;

    // 0x142a565a1: sub r15, rax
    r15 = t219;

    // 0x142a565a4: add rax, r13
    rax = t220;

    // 0x142a565a7: add rax, r10
    rax = t221;

    // 0x142a565aa: add rax, r12
    rax = v13540;

    // 0x142a565b1: sub r15, rdi
    r15 = v13524;

    // 0x142a565b4: sub r15, r11
    r15 = v13560;

    // 0x142a565b7: add rax, r11
    rax = v13548;

    // 0x142a565ba: add rax, rdi
    rax = v13576;

    // 0x142a565bd: imul r15, rbx
    r15 = v13568;

    // 0x142a565c1: add rax, r15
    rax = t222;

    // 0x142a565c4: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v2831;

    // 0x142a565cb: mov rsi, r13
    rsi = v13604;

    // 0x142a565ce: mov rcx, qword ptr [rbp - 0x48]
    rcx = t223;

    // 0x142a565d2: sub rsi, rcx
    rsi = t224;

    // 0x142a565df: add r10, rsi
    r10 = t225;

    // 0x142a565e2: add r10, qword ptr [rbp - 0x140]
    r10 = t226;

    // 0x142a565e9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9784;

    // 0x142a565f1: add r10, rcx
    r10 = v13608;

    // 0x142a565fe: mov rsi, r11
    rsi = v13650;

    // 0x142a56601: sub rsi, r10
    rsi = t227;

    // 0x142a56604: mov r15, qword ptr [rbp - 0x18]
    r15 = v10415;

    // 0x142a56608: imul rsi, r15
    rsi = v13654;

    // 0x142a5660c: add rsi, r10
    rsi = t228;

    // 0x142a56619: sub r10, rsi
    r10 = t229;

    // 0x142a5661c: mov r9, qword ptr [rbp - 0x38]
    r9 = v10946;

    // 0x142a56624: add r10, rsi
    r10 = v13668;

    // 0x142a56627: sub r11, r10
    r11 = t230;

    // 0x142a56634: add rsi, r10
    rsi = t231;

    // 0x142a56637: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11233;

    // 0x142a5663f: add rsi, r11
    rsi = v13710;

    // 0x142a56642: mov r10, r13
    r10 = v13604;

    // 0x142a56648: mov r11, r10
    r11 = v13734;

    // 0x142a5664b: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3071;

    // 0x142a56663: imul r14, r15
    r14 = v13756;

    // 0x142a5667b: sub r11, r15
    r11 = v13762;

    // 0x142a56687: add r14, r15
    r14 = v13808;

    // 0x142a56697: mov r12, rcx
    r12 = v13718;

    // 0x142a5669e: add rbx, r11
    rbx = v13826;

    // 0x142a566a1: mov r14, qword ptr [rbp - 0x120]
    r14 = v10975;

    // 0x142a566b8: mov r9, qword ptr [rbp - 0x130]
    r9 = v10777;

    // 0x142a566cd: mov r15, qword ptr [rbp - 0x1f8]
    r15 = v2673;

    // 0x142a566d4: mov r9, qword ptr [rbp - 0x88]
    r9 = v11383;

    // 0x142a566de: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11734;

    // 0x142a566e9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12090;

    // 0x142a566f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12249;

    // 0x142a56702: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12566;

    // 0x142a5670d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12947;

    // 0x142a56722: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13261;

    // 0x142a56734: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13428;

    // 0x142a56742: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13463;

    // 0x142a56762: setne al
    rax = t232;

    // 0x142a56765: or al, byte ptr [rbp - 1]
    rax = t232;

    // 0x142a5676b: or rax, r12
    rax = v14067;

    // 0x142a5676e: imul rax, r11
    rax = v13860;

    // 0x142a56772: mov rsi, r14
    rsi = v13848;

    // 0x142a567d0: add rcx, rsi
    rcx = v14160;

    // 0x142a567d3: imul rcx, qword ptr [rbp - 0x68]
    rcx = v14162;

    // 0x142a567e8: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t233;

    // 0x142a567f0: sub rsi, rdi
    rsi = t234;

    // 0x142a567fd: lea r9, [rsi + rdx]
    r9 = t235;

    // 0x142a56801: imul r9, qword ptr [rbp - 0x78]
    r9 = v14206;

    // 0x142a56806: sub rsi, r9
    rsi = t236;

    // 0x142a56813: lea r10, [rsi + r8]
    r10 = t237;

    // 0x142a56817: imul r10, qword ptr [rbp - 0x18]
    r10 = v14222;

    // 0x142a5681c: sub rsi, r10
    rsi = t238;

    // 0x142a5681f: lea r11, [rsi + rdx]
    r11 = t239;

    // 0x142a56828: sub rsi, r11
    rsi = v14228;

    // 0x142a56835: add rbx, rsi
    rbx = t240;

    // 0x142a5683d: sub rsi, rbx
    rsi = v14242;

    // 0x142a56840: add r8, rsi
    r8 = t241;

    // 0x142a56847: sub rsi, r8
    rsi = v14264;

    // 0x142a5684a: add rdx, rsi
    rdx = t242;

    // 0x142a56852: sub rsi, rdx
    rsi = v14284;

    // 0x142a5685f: add r14, rsi
    r14 = t243;

    // 0x142a56862: imul r14, qword ptr [rbp - 0x40]
    r14 = v14314;

    // 0x142a56867: add rax, qword ptr [rbp - 0xe8]
    rax = v3071;

    // 0x142a56871: add rax, rdi
    rax = t244;

    // 0x142a56874: add rax, r9
    rax = t245;

    // 0x142a56877: add rax, r10
    rax = t246;

    // 0x142a5687a: add rax, r11
    rax = v14358;

    // 0x142a5687d: add rax, rbx
    rax = v14366;

    // 0x142a56880: add rax, r8
    rax = v14374;

    // 0x142a56883: add rax, rdx
    rax = v14382;

    // 0x142a56886: add rax, r14
    rax = t247;

    // 0x142a56889: add rax, qword ptr [rbp - 0x88]
    rax = t248;

    // 0x142a5689a: add rcx, rax
    rcx = t249;

    // 0x142a5689d: mov r12, r15
    r12 = v13884;

    // 0x142a568a7: pop rbp
    rbp = v2057;

    // 0x1403f8c33: mov rsp, r12
    rsp = v14424;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13899;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13912;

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
    rsi = v13925;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13938;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13951;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13180;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13975;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13404;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13999;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14012;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13596;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14458;

    // 0x14014ff7b: mov rax, rcx
    rax = v14452;

    // 0x14014ff88: mov r10, rsi
    r10 = v14586;

    // 0x14014ff8b: imul r10, r8
    r10 = t250;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14594;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t251;

    // 0x14014ff96: mov rcx, r10
    rcx = v14594;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t252;

    // 0x14014ff9d: shr rbx, cl
    rbx = t253;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14508;

    // 0x14014ffa3: xor rbx, r10
    rbx = t254;

    // 0x14014ffa6: imul rbx, r8
    rbx = t255;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t256;

    // 0x14014ffad: shl rax, 0x30
    rax = t257;

    // 0x14014ffb1: or rax, r9
    rax = t258;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t259;

    // 0x14014ffc9: neg rcx
    rcx = t260;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t261;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t262;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t263;

    // 0x14014fff8: imul rdx, rbx
    rdx = t264;

    // 0x140150003: sub r9, rdx
    r9 = t265;

    // 0x140150006: mov rdx, rax
    rdx = v14650;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x1403ab5bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b7ab1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b7abf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401b7ad1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401b7ae3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401b7af8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142a543b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a543c6: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xea;
    *(uint8_t*)0x7fff001fec8e = 0x85;
    *(uint8_t*)0x7fff001fec8d = 0x70;
    *(uint8_t*)0x7fff001fec8c = 0x97;
    *(uint8_t*)0x7fff001fec8b = 0xd4;
    *(uint8_t*)0x7fff001fec8a = 0x4e;
    *(uint8_t*)0x7fff001fec89 = 0x27;
    *(uint64_t*)0x7fff001fec88 = v2831;

    // 0x142a543d2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t350;
    *(uint8_t*)0x7fff001fed5e = t351;
    *(uint8_t*)0x7fff001fed5d = t352;
    *(uint8_t*)0x7fff001fed5c = t353;
    *(uint8_t*)0x7fff001fed5b = t354;
    *(uint8_t*)0x7fff001fed5a = t355;
    *(uint8_t*)0x7fff001fed59 = t356;
    *(uint64_t*)0x7fff001fed58 = v2844;

    // 0x142a543f8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x114daee6da695aaf;

    // 0x142a543fb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a5440b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x114daee6da695ab0;

    // 0x142a54415: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x142a54425: cmp r10, rax
    *(bytes<0>*)<sym> = 0x82271ace8d3c2d9c;

    // 0x142a5442c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2931;

    // 0x142a54442: cmp r10, rax
    *(bytes<0>*)<sym> = 0x82271ace8d3c2d9b;

    // 0x142a5446e: mov eax, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x142a54488: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t358;
    *(uint8_t*)0x7fff001fec9e = t359;
    *(uint8_t*)0x7fff001fec9d = t360;
    *(uint8_t*)0x7fff001fec9c = t361;
    *(uint8_t*)0x7fff001fec9b = t362;
    *(uint8_t*)0x7fff001fec9a = t363;
    *(uint8_t*)0x7fff001fec99 = t364;
    *(uint64_t*)0x7fff001fec98 = v3028;

    // 0x142a5449d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x142a544ae: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t365;
    *(uint8_t*)0x7fff001fed9e = t366;
    *(uint8_t*)0x7fff001fed9d = t367;
    *(uint8_t*)0x7fff001fed9c = t368;
    *(uint8_t*)0x7fff001fed9b = t369;
    *(uint8_t*)0x7fff001fed9a = t370;
    *(uint8_t*)0x7fff001fed99 = t371;
    *(uint64_t*)0x7fff001fed98 = v3058;

    // 0x142a544bd: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3071;

    // 0x142a544cc: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t372;
    *(uint8_t*)0x7fff001fed66 = t373;
    *(uint8_t*)0x7fff001fed65 = t374;
    *(uint8_t*)0x7fff001fed64 = t375;
    *(uint8_t*)0x7fff001fed63 = t376;
    *(uint8_t*)0x7fff001fed62 = t377;
    *(uint8_t*)0x7fff001fed61 = t378;
    *(uint64_t*)0x7fff001fed60 = v3084;

    // 0x142a544db: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3097;

    // 0x142a544fa: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3114;

    // 0x142a54511: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3129;

    // 0x142a54520: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t379;
    *(uint8_t*)0x7fff001fed46 = t380;
    *(uint8_t*)0x7fff001fed45 = t381;
    *(uint8_t*)0x7fff001fed44 = t382;
    *(uint8_t*)0x7fff001fed43 = t383;
    *(uint8_t*)0x7fff001fed42 = t384;
    *(uint8_t*)0x7fff001fed41 = t385;
    *(uint64_t*)0x7fff001fed40 = v3142;

    // 0x142a5452f: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t386;
    *(uint8_t*)0x7fff001fec96 = t387;
    *(uint8_t*)0x7fff001fec95 = t388;
    *(uint8_t*)0x7fff001fec94 = t389;
    *(uint8_t*)0x7fff001fec93 = t390;
    *(uint8_t*)0x7fff001fec92 = t391;
    *(uint8_t*)0x7fff001fec91 = t392;
    *(uint64_t*)0x7fff001fec90 = v3155;

    // 0x142a5453e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t393;
    *(uint8_t*)0x7fff001fecae = t394;
    *(uint8_t*)0x7fff001fecad = t395;
    *(uint8_t*)0x7fff001fecac = t396;
    *(uint8_t*)0x7fff001fecab = t397;
    *(uint8_t*)0x7fff001fecaa = t398;
    *(uint8_t*)0x7fff001feca9 = t399;
    *(uint64_t*)0x7fff001feca8 = v3168;

    // 0x142a5454d: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3181;

    // 0x142a5455c: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3194;

    // 0x142a5456d: mov qword ptr [r8 + rcx], r14
    *(uint8_t*)0x7fff001fed27 = t400;
    *(uint8_t*)0x7fff001fed26 = t401;
    *(uint8_t*)0x7fff001fed25 = t402;
    *(uint8_t*)0x7fff001fed24 = t403;
    *(uint8_t*)0x7fff001fed23 = t404;
    *(uint8_t*)0x7fff001fed22 = t405;
    *(uint8_t*)0x7fff001fed21 = t406;
    *(uint64_t*)0x7fff001fed20 = v3127;

    // 0x142a545a5: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001fed27 = t407;
    *(uint8_t*)0x7fff001fed26 = t408;
    *(uint8_t*)0x7fff001fed25 = t409;
    *(uint8_t*)0x7fff001fed24 = t410;
    *(uint8_t*)0x7fff001fed23 = t411;
    *(uint8_t*)0x7fff001fed22 = t412;
    *(uint8_t*)0x7fff001fed21 = t413;
    *(uint64_t*)0x7fff001fed20 = v3112;

    // 0x142a545e0: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t414;
    *(uint8_t*)0x7fff001fed26 = t415;
    *(uint8_t*)0x7fff001fed25 = t416;
    *(uint8_t*)0x7fff001fed24 = t417;
    *(uint8_t*)0x7fff001fed23 = t418;
    *(uint8_t*)0x7fff001fed22 = t419;
    *(uint8_t*)0x7fff001fed21 = t420;
    *(uint64_t*)0x7fff001fed20 = v3056;

    // 0x142a54618: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v3110;

    // 0x142a54654: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed20 = v3459;

    // 0x142a54668: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v2974;

    // 0x142a5467f: mov qword ptr [rbp - 0x158], rbx
    *(uint64_t*)0x7fff001fecd8 = v3010;

    // 0x142a5468a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3315;

    // 0x142a5469e: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fed27 = t365;
    *(uint8_t*)0x7fff001fed26 = t366;
    *(uint8_t*)0x7fff001fed25 = t367;
    *(uint8_t*)0x7fff001fed24 = t368;
    *(uint8_t*)0x7fff001fed23 = t369;
    *(uint8_t*)0x7fff001fed22 = t370;
    *(uint8_t*)0x7fff001fed21 = t371;
    *(uint64_t*)0x7fff001fed20 = v3058;

    // 0x142a546af: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x142a546e7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v3638;

    // 0x142a546eb: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = t400;
    *(uint8_t*)0x7fff001fecbe = t401;
    *(uint8_t*)0x7fff001fecbd = t402;
    *(uint8_t*)0x7fff001fecbc = t403;
    *(uint8_t*)0x7fff001fecbb = t404;
    *(uint8_t*)0x7fff001fecba = t405;
    *(uint8_t*)0x7fff001fecb9 = t406;
    *(uint64_t*)0x7fff001fecb8 = v3127;

    // 0x142a54771: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v3692;

    // 0x142a547ad: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v3779;

    // 0x142a5480c: mov qword ptr [rcx + rdi], r14
    *(uint8_t*)0x7fff001fed27 = t435;
    *(uint8_t*)0x7fff001fed26 = t436;
    *(uint8_t*)0x7fff001fed25 = t437;
    *(uint8_t*)0x7fff001fed24 = t438;
    *(uint8_t*)0x7fff001fed23 = t439;
    *(uint8_t*)0x7fff001fed22 = t440;
    *(uint8_t*)0x7fff001fed21 = t441;
    *(uint64_t*)0x7fff001fed20 = v3971;

    // 0x142a54826: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a5482f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4021;

    // 0x142a54839: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t442;
    *(uint8_t*)0x7fff001fedce = t443;
    *(uint8_t*)0x7fff001fedcd = t444;
    *(uint8_t*)0x7fff001fedcc = t445;
    *(uint8_t*)0x7fff001fedcb = t446;
    *(uint8_t*)0x7fff001fedca = t447;
    *(uint8_t*)0x7fff001fedc9 = t448;
    *(uint64_t*)0x7fff001fedc8 = v3911;

    // 0x142a5489a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a54940: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xee;
    *(uint64_t*)0x7fff001fec38 = v2673;

    // 0x142a549d5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4539;

    // 0x142a549e3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4558;

    // 0x142a54a98: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4758;

    // 0x142a54aa9: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4623;

    // 0x142a54acf: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v4740;

    // 0x142a54ae6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4853;

    // 0x142a54b26: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4931;

    // 0x142a54b38: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4970;

    // 0x142a54b59: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v5012;

    // 0x142a54ba8: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142a54cd5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5488;

    // 0x142a54dc2: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5751;

    // 0x142a54e08: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5836;

    // 0x142a54f47: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6198;

    // 0x142a54f58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6227;

    // 0x142a54f66: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x142a54faa: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t449;
    *(uint8_t*)0x7fff001fecf6 = t450;
    *(uint8_t*)0x7fff001fecf5 = t451;
    *(uint8_t*)0x7fff001fecf4 = t452;
    *(uint8_t*)0x7fff001fecf3 = t453;
    *(uint8_t*)0x7fff001fecf2 = t454;
    *(uint8_t*)0x7fff001fecf1 = t455;
    *(uint64_t*)0x7fff001fecf0 = v6320;

    // 0x142a55008: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6432;

    // 0x142a5501b: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t456;
    *(uint8_t*)0x7fff001fece6 = t457;
    *(uint8_t*)0x7fff001fece5 = t458;
    *(uint8_t*)0x7fff001fece4 = t459;
    *(uint8_t*)0x7fff001fece3 = t460;
    *(uint8_t*)0x7fff001fece2 = t461;
    *(uint8_t*)0x7fff001fece1 = t462;
    *(uint64_t*)0x7fff001fece0 = v6465;

    // 0x142a55027: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142a5502e: cmp edx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a5516f: or qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v6131;

    // 0x142a55180: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6933;

    // 0x142a5519a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6973;

    // 0x142a551b0: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v7016;

    // 0x142a551c8: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v7036;

    // 0x142a5526b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v7211;

    // 0x142a55296: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7261;

    // 0x142a552b1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7300;

    // 0x142a552be: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7322;

    // 0x142a552d4: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v7363;

    // 0x142a552f7: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint32_t*)0x7fff001fecb4 = 0x1;

    // 0x142a55318: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7452;

    // 0x142a5535b: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v7471;

    // 0x142a55364: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x142a5536b: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x142a5538b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a553a1: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a5548e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7894;

    // 0x142a5549a: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a554a9: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x142a554bd: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fed3f = t463;
    *(uint8_t*)0x7fff001fed3e = t464;
    *(uint8_t*)0x7fff001fed3d = t465;
    *(uint8_t*)0x7fff001fed3c = t466;
    *(uint8_t*)0x7fff001fed3b = t467;
    *(uint8_t*)0x7fff001fed3a = t468;
    *(uint8_t*)0x7fff001fed39 = t469;
    *(uint64_t*)0x7fff001fed38 = v7902;

    // 0x142a554ea: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a554f4: cmp edi, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a55508: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x142a55518: movups xmmword ptr [rdi + r10], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x142a5554a: mov qword ptr [rdx + r8], rsi
    *(uint8_t*)0x7fff001fed3f = t470;
    *(uint8_t*)0x7fff001fed3e = t471;
    *(uint8_t*)0x7fff001fed3d = t472;
    *(uint8_t*)0x7fff001fed3c = t473;
    *(uint8_t*)0x7fff001fed3b = t474;
    *(uint8_t*)0x7fff001fed3a = t475;
    *(uint8_t*)0x7fff001fed39 = t476;
    *(uint64_t*)0x7fff001fed38 = v8241;

    // 0x142a5559a: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x49;
    *(uint8_t*)0x7fff001fec4e = 0xb5;
    *(uint8_t*)0x7fff001fec4d = 0x4c;
    *(uint8_t*)0x7fff001fec4c = 0x57;
    *(uint8_t*)0x7fff001fec4b = 0x8;
    *(uint8_t*)0x7fff001fec4a = 0xa;
    *(uint8_t*)0x7fff001fec49 = 0x7a;
    *(uint64_t*)0x7fff001fec48 = v8312;

    // 0x142a555ea: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8419;

    // 0x142a55622: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001fed38 = v8471;

    // 0x142a556af: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = t477;
    *(uint8_t*)0x7fff001fec56 = t478;
    *(uint8_t*)0x7fff001fec55 = t479;
    *(uint8_t*)0x7fff001fec54 = t480;
    *(uint8_t*)0x7fff001fec53 = t481;
    *(uint8_t*)0x7fff001fec52 = t482;
    *(uint8_t*)0x7fff001fec51 = t483;
    *(uint64_t*)0x7fff001fec50 = v8633;

    // 0x142a556c3: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0xa9;
    *(uint8_t*)0x7fff001fec46 = 0x7c;
    *(uint8_t*)0x7fff001fec45 = 0x65;
    *(uint8_t*)0x7fff001fec44 = 0x9e;
    *(uint8_t*)0x7fff001fec43 = 0xba;
    *(uint8_t*)0x7fff001fec42 = 0x44;
    *(uint8_t*)0x7fff001fec41 = 0x56;
    *(uint64_t*)0x7fff001fec40 = v8654;

    // 0x142a556d7: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v8674;

    // 0x142a556e4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t484;
    *(uint8_t*)0x7fff001fecde = t485;
    *(uint8_t*)0x7fff001fecdd = t486;
    *(uint8_t*)0x7fff001fecdc = t487;
    *(uint8_t*)0x7fff001fecdb = t488;
    *(uint8_t*)0x7fff001fecda = t489;
    *(uint8_t*)0x7fff001fecd9 = t490;
    *(uint64_t*)0x7fff001fecd8 = v8695;

    // 0x142a5570c: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed3f = t491;
    *(uint8_t*)0x7fff001fed3e = t492;
    *(uint8_t*)0x7fff001fed3d = t493;
    *(uint8_t*)0x7fff001fed3c = t494;
    *(uint8_t*)0x7fff001fed3b = t495;
    *(uint8_t*)0x7fff001fed3a = t496;
    *(uint8_t*)0x7fff001fed39 = t497;
    *(uint64_t*)0x7fff001fed38 = v8749;

    // 0x142a55796: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8893;

    // 0x142a557a1: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v8910;

    // 0x142a55853: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v9098;

    // 0x142a5596e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9412;

    // 0x142a55975: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x12;
    *(uint8_t*)0x7fff001fecf6 = 0x18;
    *(uint8_t*)0x7fff001fecf5 = 0xf9;
    *(uint8_t*)0x7fff001fecf4 = 0xfe;
    *(uint8_t*)0x7fff001fecf3 = 0xd4;
    *(uint8_t*)0x7fff001fecf2 = 0x9;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v9427;

    // 0x142a559cd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6aa0873b66d2b0bc;

    // 0x142a55a8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x44cfbee705ab4072;

    // 0x142a55aa1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9784;

    // 0x142a55b3f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t498;
    *(uint8_t*)0x7fff001fec5e = t499;
    *(uint8_t*)0x7fff001fec5d = t500;
    *(uint8_t*)0x7fff001fec5c = t501;
    *(uint8_t*)0x7fff001fec5b = t502;
    *(uint8_t*)0x7fff001fec5a = t503;
    *(uint8_t*)0x7fff001fec59 = t504;
    *(uint64_t*)0x7fff001fec58 = v9959;

    // 0x142a55b60: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t505;
    *(uint8_t*)0x7fff001fec66 = t506;
    *(uint8_t*)0x7fff001fec65 = t507;
    *(uint8_t*)0x7fff001fec64 = t508;
    *(uint8_t*)0x7fff001fec63 = t509;
    *(uint8_t*)0x7fff001fec62 = t510;
    *(uint8_t*)0x7fff001fec61 = t511;
    *(uint64_t*)0x7fff001fec60 = v9999;

    // 0x142a55ba6: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t512;
    *(uint8_t*)0x7fff001fec6e = t513;
    *(uint8_t*)0x7fff001fec6d = t514;
    *(uint8_t*)0x7fff001fec6c = t515;
    *(uint8_t*)0x7fff001fec6b = t516;
    *(uint8_t*)0x7fff001fec6a = t517;
    *(uint8_t*)0x7fff001fec69 = t518;
    *(uint64_t*)0x7fff001fec68 = v10079;

    // 0x142a55bc8: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v10099;

    // 0x142a55bd2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10135;

    // 0x142a55bdd: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v10148;

    // 0x142a55c1a: and r9d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x142a55c20: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t520;
    *(uint8_t*)0x7fff001fed7e = t521;
    *(uint8_t*)0x7fff001fed7d = t522;
    *(uint8_t*)0x7fff001fed7c = t523;
    *(uint8_t*)0x7fff001fed7b = t524;
    *(uint8_t*)0x7fff001fed7a = t525;
    *(uint8_t*)0x7fff001fed79 = t526;
    *(uint64_t*)0x7fff001fed78 = v10233;

    // 0x142a55c7f: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x5d;
    *(uint8_t*)0x7fff001fecd6 = 0x2b;
    *(uint8_t*)0x7fff001fecd5 = 0x1e;
    *(uint8_t*)0x7fff001fecd4 = 0x45;
    *(uint8_t*)0x7fff001fecd3 = 0xa0;
    *(uint8_t*)0x7fff001fecd2 = 0x62;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v10342;

    // 0x142a55cbd: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10415;

    // 0x142a55cc5: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10433;

    // 0x142a55d03: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = t527;
    *(uint8_t*)0x7fff001fec7e = t528;
    *(uint8_t*)0x7fff001fec7d = t529;
    *(uint8_t*)0x7fff001fec7c = t530;
    *(uint8_t*)0x7fff001fec7b = t531;
    *(uint8_t*)0x7fff001fec7a = t532;
    *(uint8_t*)0x7fff001fec79 = t533;
    *(uint64_t*)0x7fff001fec78 = v10515;

    // 0x142a55d31: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10572;

    // 0x142a55d3c: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t534;
    *(uint8_t*)0x7fff001fec86 = t535;
    *(uint8_t*)0x7fff001fec85 = t536;
    *(uint8_t*)0x7fff001fec84 = t537;
    *(uint8_t*)0x7fff001fec83 = t538;
    *(uint8_t*)0x7fff001fec82 = t539;
    *(uint8_t*)0x7fff001fec81 = t540;
    *(uint64_t*)0x7fff001fec80 = v10587;

    // 0x142a55d5d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v10630;

    // 0x142a55d88: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xfc;
    *(uint8_t*)0x7fff001fecfe = 0xe6;
    *(uint8_t*)0x7fff001fecfd = 0x86;
    *(uint8_t*)0x7fff001fecfc = 0xb7;
    *(uint8_t*)0x7fff001fecfb = 0xa;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0x4a;
    *(uint64_t*)0x7fff001fecf8 = v10683;

    // 0x142a55dd5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x60;
    *(uint8_t*)0x7fff001fed06 = 0xfb;
    *(uint8_t*)0x7fff001fed05 = 0xfe;
    *(uint8_t*)0x7fff001fed04 = 0x37;
    *(uint8_t*)0x7fff001fed03 = 0xdc;
    *(uint8_t*)0x7fff001fed02 = 0x9b;
    *(uint8_t*)0x7fff001fed01 = 0x91;
    *(uint64_t*)0x7fff001fed00 = v10777;

    // 0x142a55e16: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10839;

    // 0x142a55e33: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0xb2;
    *(uint8_t*)0x7fff001fed0c = 0x85;
    *(uint8_t*)0x7fff001fed0b = 0x29;
    *(uint8_t*)0x7fff001fed0a = 0x61;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v10881;

    // 0x142a55e64: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10946;

    // 0x142a55e72: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x89;
    *(uint8_t*)0x7fff001fed16 = 0xcb;
    *(uint8_t*)0x7fff001fed15 = 0xa6;
    *(uint8_t*)0x7fff001fed14 = 0xb3;
    *(uint8_t*)0x7fff001fed13 = 0x85;
    *(uint8_t*)0x7fff001fed12 = 0x7a;
    *(uint8_t*)0x7fff001fed11 = 0x5e;
    *(uint64_t*)0x7fff001fed10 = v10975;

    // 0x142a55f41: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11233;

    // 0x142a55f49: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11257;

    // 0x142a55f91: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11114;

    // 0x142a55f98: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t548;
    *(uint8_t*)0x7fff001fedae = t549;
    *(uint8_t*)0x7fff001fedad = t550;
    *(uint8_t*)0x7fff001fedac = t551;
    *(uint8_t*)0x7fff001fedab = t552;
    *(uint8_t*)0x7fff001fedaa = t553;
    *(uint8_t*)0x7fff001feda9 = t554;
    *(uint64_t*)0x7fff001feda8 = v11383;

    // 0x142a55fd9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t555;
    *(uint8_t*)0x7fff001fee06 = t556;
    *(uint8_t*)0x7fff001fee05 = t557;
    *(uint8_t*)0x7fff001fee04 = t558;
    *(uint8_t*)0x7fff001fee03 = t559;
    *(uint8_t*)0x7fff001fee02 = t560;
    *(uint8_t*)0x7fff001fee01 = t561;
    *(uint64_t*)0x7fff001fee00 = v11445;

    // 0x142a55feb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t562;
    *(uint8_t*)0x7fff001fed9e = t563;
    *(uint8_t*)0x7fff001fed9d = t564;
    *(uint8_t*)0x7fff001fed9c = t565;
    *(uint8_t*)0x7fff001fed9b = t566;
    *(uint8_t*)0x7fff001fed9a = t567;
    *(uint8_t*)0x7fff001fed99 = t568;
    *(uint64_t*)0x7fff001fed98 = v11469;

    // 0x142a5602b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11556;

    // 0x142a56083: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t569;
    *(uint8_t*)0x7fff001fecce = t570;
    *(uint8_t*)0x7fff001feccd = t571;
    *(uint8_t*)0x7fff001feccc = t572;
    *(uint8_t*)0x7fff001feccb = t573;
    *(uint8_t*)0x7fff001fecca = t574;
    *(uint8_t*)0x7fff001fecc9 = t575;
    *(uint64_t*)0x7fff001fecc8 = v11734;

    // 0x142a5616b: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t576;
    *(uint8_t*)0x7fff001fed1e = t577;
    *(uint8_t*)0x7fff001fed1d = t578;
    *(uint8_t*)0x7fff001fed1c = t579;
    *(uint8_t*)0x7fff001fed1b = t580;
    *(uint8_t*)0x7fff001fed1a = t581;
    *(uint8_t*)0x7fff001fed19 = t582;
    *(uint64_t*)0x7fff001fed18 = v12090;

    // 0x142a561a5: movzx eax, cl
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x142a561be: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t585;
    *(uint8_t*)0x7fff001fecc6 = t586;
    *(uint8_t*)0x7fff001fecc5 = t587;
    *(uint8_t*)0x7fff001fecc4 = t588;
    *(uint8_t*)0x7fff001fecc3 = t589;
    *(uint8_t*)0x7fff001fecc2 = t590;
    *(uint8_t*)0x7fff001fecc1 = t591;
    *(uint64_t*)0x7fff001fecc0 = v12197;

    // 0x142a561ee: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t592;
    *(uint8_t*)0x7fff001fed9e = t593;
    *(uint8_t*)0x7fff001fed9d = t594;
    *(uint8_t*)0x7fff001fed9c = t595;
    *(uint8_t*)0x7fff001fed9b = t596;
    *(uint8_t*)0x7fff001fed9a = t597;
    *(uint8_t*)0x7fff001fed99 = t598;
    *(uint64_t*)0x7fff001fed98 = v12249;

    // 0x142a5620c: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142a56222: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12314;

    // 0x142a56283: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xc0;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0x47;
    *(uint8_t*)0x7fff001fed61 = 0xc9;
    *(uint64_t*)0x7fff001fed60 = v12414;

    // 0x142a56297: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x8;
    *(uint8_t*)0x7fff001fed76 = 0xf9;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0x19;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0xb1;
    *(uint64_t*)0x7fff001fed70 = v12434;

    // 0x142a562ab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12454;

    // 0x142a562ea: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v12566;

    // 0x142a563d9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t606;
    *(uint8_t*)0x7fff001fed56 = t607;
    *(uint8_t*)0x7fff001fed55 = t608;
    *(uint8_t*)0x7fff001fed54 = t609;
    *(uint8_t*)0x7fff001fed53 = t610;
    *(uint8_t*)0x7fff001fed52 = t611;
    *(uint8_t*)0x7fff001fed51 = t612;
    *(uint64_t*)0x7fff001fed50 = v12947;

    // 0x142a564ab: add qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t613;
    *(uint8_t*)0x7fff001fedee = t614;
    *(uint8_t*)0x7fff001feded = t615;
    *(uint8_t*)0x7fff001fedec = t616;
    *(uint8_t*)0x7fff001fedeb = t617;
    *(uint8_t*)0x7fff001fedea = t618;
    *(uint8_t*)0x7fff001fede9 = t619;
    *(uint64_t*)0x7fff001fede8 = t223;

    // 0x142a564eb: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v13261;

    // 0x142a5656b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t627;
    *(uint8_t*)0x7fff001fed46 = t628;
    *(uint8_t*)0x7fff001fed45 = t629;
    *(uint8_t*)0x7fff001fed44 = t630;
    *(uint8_t*)0x7fff001fed43 = t631;
    *(uint8_t*)0x7fff001fed42 = t632;
    *(uint8_t*)0x7fff001fed41 = t633;
    *(uint64_t*)0x7fff001fed40 = v13428;

    // 0x142a56587: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v13463;

    // 0x142a566db: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t641;
    *(uint8_t*)0x7fff001fee46 = t642;
    *(uint8_t*)0x7fff001fee45 = t643;
    *(uint8_t*)0x7fff001fee44 = t644;
    *(uint8_t*)0x7fff001fee43 = t645;
    *(uint8_t*)0x7fff001fee42 = t646;
    *(uint8_t*)0x7fff001fee41 = t647;
    *(uint64_t*)0x7fff001fee40 = v13886;

    // 0x142a566e5: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v13899;

    // 0x142a566f0: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t655;
    *(uint8_t*)0x7fff001fee76 = t656;
    *(uint8_t*)0x7fff001fee75 = t657;
    *(uint8_t*)0x7fff001fee74 = t658;
    *(uint8_t*)0x7fff001fee73 = t659;
    *(uint8_t*)0x7fff001fee72 = t660;
    *(uint8_t*)0x7fff001fee71 = t661;
    *(uint64_t*)0x7fff001fee70 = v13912;

    // 0x142a566fb: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t662;
    *(uint8_t*)0x7fff001feece = t663;
    *(uint8_t*)0x7fff001feecd = t664;
    *(uint8_t*)0x7fff001feecc = t665;
    *(uint8_t*)0x7fff001feecb = t666;
    *(uint8_t*)0x7fff001feeca = t667;
    *(uint8_t*)0x7fff001feec9 = t668;
    *(uint64_t*)0x7fff001feec8 = v13925;

    // 0x142a56706: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t669;
    *(uint8_t*)0x7fff001fef2e = t670;
    *(uint8_t*)0x7fff001fef2d = t671;
    *(uint8_t*)0x7fff001fef2c = t672;
    *(uint8_t*)0x7fff001fef2b = t673;
    *(uint8_t*)0x7fff001fef2a = t674;
    *(uint8_t*)0x7fff001fef29 = t675;
    *(uint64_t*)0x7fff001fef28 = v13938;

    // 0x142a56714: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t676;
    *(uint8_t*)0x7fff001fef36 = t677;
    *(uint8_t*)0x7fff001fef35 = t678;
    *(uint8_t*)0x7fff001fef34 = t679;
    *(uint8_t*)0x7fff001fef33 = t680;
    *(uint8_t*)0x7fff001fef32 = t681;
    *(uint8_t*)0x7fff001fef31 = t682;
    *(uint64_t*)0x7fff001fef30 = v13951;

    // 0x142a5671b: mov qword ptr [r15 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13180;

    // 0x142a56726: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t683;
    *(uint8_t*)0x7fff001fef66 = t684;
    *(uint8_t*)0x7fff001fef65 = t685;
    *(uint8_t*)0x7fff001fef64 = t686;
    *(uint8_t*)0x7fff001fef63 = t687;
    *(uint8_t*)0x7fff001fef62 = t688;
    *(uint8_t*)0x7fff001fef61 = t689;
    *(uint64_t*)0x7fff001fef60 = v13975;

    // 0x142a5672d: mov qword ptr [r15 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13404;

    // 0x142a5673b: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t690;
    *(uint8_t*)0x7fff001fef96 = t691;
    *(uint8_t*)0x7fff001fef95 = t692;
    *(uint8_t*)0x7fff001fef94 = t693;
    *(uint8_t*)0x7fff001fef93 = t694;
    *(uint8_t*)0x7fff001fef92 = t695;
    *(uint8_t*)0x7fff001fef91 = t696;
    *(uint64_t*)0x7fff001fef90 = v13999;

    // 0x142a56746: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t697;
    *(uint8_t*)0x7fff001fef9e = t698;
    *(uint8_t*)0x7fff001fef9d = t699;
    *(uint8_t*)0x7fff001fef9c = t700;
    *(uint8_t*)0x7fff001fef9b = t701;
    *(uint8_t*)0x7fff001fef9a = t702;
    *(uint8_t*)0x7fff001fef99 = t703;
    *(uint64_t*)0x7fff001fef98 = v14012;

    // 0x142a5674d: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v13596;

    // 0x142a56754: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t711;
    *(uint8_t*)0x7fff001fefde = t712;
    *(uint8_t*)0x7fff001fefdd = t713;
    *(uint8_t*)0x7fff001fefdc = t714;
    *(uint8_t*)0x7fff001fefdb = t715;
    *(uint8_t*)0x7fff001fefda = t716;
    *(uint8_t*)0x7fff001fefd9 = t717;
    *(uint64_t*)0x7fff001fefd8 = v13724;

    // 0x142a5675b: mov qword ptr [r15 + 0x1a0], rbx
    *(uint64_t*)0x7fff001fefe0 = v13840;

    // 0x142a56788: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14100;

    // 0x142a567a3: mov qword ptr [r15 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v14129;

    // 0x1403f8c36: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x1403f8c3b;

    // 0x1403f8c43: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x1403f8c47;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t718;
    *(uint8_t*)0x7fff001feff6 = t719;
    *(uint8_t*)0x7fff001feff5 = t720;
    *(uint8_t*)0x7fff001feff4 = t721;
    *(uint8_t*)0x7fff001feff3 = t722;
    *(uint8_t*)0x7fff001feff2 = t723;
    *(uint8_t*)0x7fff001feff1 = t724;
    *(uint64_t*)0x7fff001feff0 = v14464;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t725;
    *(uint8_t*)0x7fff001fefee = t726;
    *(uint8_t*)0x7fff001fefed = t727;
    *(uint8_t*)0x7fff001fefec = t728;
    *(uint8_t*)0x7fff001fefeb = t729;
    *(uint8_t*)0x7fff001fefea = t730;
    *(uint8_t*)0x7fff001fefe9 = t731;
    *(uint64_t*)0x7fff001fefe8 = v14472;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t732;
    *(uint8_t*)0x7fff001fefe6 = t733;
    *(uint8_t*)0x7fff001fefe5 = t734;
    *(uint8_t*)0x7fff001fefe4 = t735;
    *(uint8_t*)0x7fff001fefe3 = t736;
    *(uint8_t*)0x7fff001fefe2 = t737;
    *(uint8_t*)0x7fff001fefe1 = t738;
    *(uint64_t*)0x7fff001fefe0 = v14504;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v14502;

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
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;
```
