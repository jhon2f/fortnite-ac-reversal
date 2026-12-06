# Devirtualized pseudocode — chain driver_14039a3e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039a3e6` |
| seed | `0x4a8db914d110c571` |
| insns_emulated | `10000` |
| expected_insns | `8095` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8564b53875ef2556` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 7602 |
| raw mem_writes | 7916 |
| stmts after lifting | 12018 |
| constant-only writes before fold | 8329 |
| constant-only writes after fold  | 8329 |
| byte-stores coalesced | 488 |
| stmts killed by DCE | 6880 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.91 |

## Final register state (meta.final_regs)

```
   rax = 0x8564b53875ef175a
   rcx = 0xce468f57f29948ea
   rdx = 0x21d9c21c8a9d0c1b
   r12 = 0xde2e9d74565465ad
   r13 = 0x7fff001ffa9a
   rsp = 0x7fff001fef88
   rip = 0x8564b53875ef2558
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3181)
    t3 = concat(extract<63:8>(v3182), 0x1)
    t4 = (v3374 + v3355)
    t5 = (v3436 + v3417)
    t6 = zext<?>(v3560)
    t7 = zext<?>(v14678)
    t8 = zext<?>(v14683)
    t9 = zext<?>(v14692)
   t10 = (v19590 - v19575)
   t11 = (v19575 + v3334)
   t12 = (v19610 + v19608)
   t13 = (v19661 + v3561)
   t14 = (v19663 - v19673)
   t15 = (v19673 + v3397)
   t16 = (v19693 + v19685)
   t17 = (v19726 - v19728)
   t18 = (v25519 * v25521)
   t19 = concat(extract<63:8>(v36449), 0x0)
   t20 = zext<?>(v36503)
   t21 = concat(extract<63:8>(v36504), 0x0)
   t22 = concat(extract<63:8>(v36598), 0x1)
   t23 = (v36955 - v36953)
   t24 = (v36965 + v36957)
   t25 = (v36984 - v36992)
   t26 = (v37004 + v36996)
   t27 = (v36992 + v2850)
   t28 = (v39400 + v39381)
   t29 = (v39485 + v39466)
   t30 = zext<?>(v39910)
   t31 = (v39942 ^ v39940)
   t32 = (v39944 * v39940)
   t33 = (v39955 >> 0x3c)
   t34 = (v39964 >> 0x20)
   t35 = (v39966 >> (zext<64>(extract<7:0>(v39957)) & 0x3f))
   t36 = (v39973 ^ v39951)
   t37 = (v39980 * v39940)
   t38 = (v39993 ^ v39991)
   t39 = (v39995 * v39991)
   t40 = (v40006 >> 0x3c)
   t41 = (v40015 >> 0x20)
   t42 = (v40017 >> (zext<64>(extract<7:0>(v40008)) & 0x3f))
   t43 = (v40024 ^ v40002)
   t44 = (v40031 * v39991)
   t45 = (v39904 + v39466)
   t46 = (v39987 ^ v40042)
   t47 = (v40146 ^ v40137)
   t48 = concat(0x0, ((v40160 == 1) ? 0x1 : 0x0))
   t49 = (v40177 ^ v40175)
   t50 = (v40179 * v40175)
   t51 = (v40190 >> 0x3c)
   t52 = (v40199 >> 0x20)
   t53 = (v40201 >> (zext<64>(extract<7:0>(v40192)) & 0x3f))
   t54 = (v40208 ^ v40186)
   t55 = (v40215 * v40175)
   t56 = (v40222 ^ v40144)
   t57 = (v40244 ^ v40226)
   t58 = (v40255 ^ v40253)
   t59 = (v40257 * v40253)
   t60 = (v40268 >> 0x3c)
   t61 = (v40277 >> 0x20)
   t62 = (v40279 >> (zext<64>(extract<7:0>(v40270)) & 0x3f))
   t63 = (v40286 ^ v40264)
   t64 = (v40293 * v40253)
   t65 = (v40300 ^ v40144)
   t66 = (v40311 ^ v40304)
   t67 = (v40313 | v40246)
   t68 = (v40155 | v40320)
   t69 = concat(0x0, ((v40350 == 0) ? 0x1 : 0x0))
   t70 = (v40354 * v40352)
   t71 = (v40383 - v40356)
   t72 = (v40399 + v40356)
   t73 = (v40407 + v40417)
   t74 = zext<?>(v40432)
   t75 = (v40789 * v40352)
   t76 = (v40771 - v40791)
   t77 = (v40803 + v40795)
   t78 = (v40823 - v40791)
   t79 = (v40753 + v40791)
   t80 = (v40831 - v40847)
   t81 = (v40839 + v40847)
   t82 = zext<?>(v40890)
   t83 = zext<?>(v40899)
   t84 = zext<?>(v40914)
   t85 = (v41306 ^ v41302)
   t86 = (v41308 * v41302)
   t87 = (v41319 >> 0x3c)
   t88 = (v41328 >> 0x20)
   t89 = (v41330 >> (zext<64>(extract<7:0>(v41321)) & 0x3f))
   t90 = (v41337 ^ v41315)
   t91 = (v41353 ^ v41351)
   t92 = (v41355 * v41351)
   t93 = (v41366 >> 0x3c)
   t94 = (v41375 >> 0x20)
   t95 = (v41377 >> (zext<64>(extract<7:0>(v41368)) & 0x3f))
   t96 = (v41344 * v41302)
   t97 = (v41384 ^ v41362)
   t98 = (v41395 * v41351)
   t99 = (v41391 ^ v41402)
  t100 = (v41415 ^ v41413)
  t101 = (v41417 * v41413)
  t102 = (v41428 >> 0x3c)
  t103 = (v41437 >> 0x20)
  t104 = (v41439 >> (zext<64>(extract<7:0>(v41430)) & 0x3f))
  t105 = (v41453 ^ v41406)
  t106 = (v41446 ^ v41424)
  t107 = (v41462 * v41413)
  t108 = (v41469 ^ v41402)
  t109 = (v41480 ^ v41473)
  t110 = (v41482 | v41455)
  t111 = concat(0x0, ((v41505 == 1) ? 0x1 : 0x0))
  t112 = (v41511 ^ v41509)
  t113 = (v41515 * v41509)
  t114 = (v41526 >> 0x3c)
  t115 = (v41535 >> 0x20)
  t116 = (v41537 >> (zext<64>(extract<7:0>(v41528)) & 0x3f))
  t117 = (v41544 ^ v41522)
  t118 = (v41551 * v41509)
  t119 = (v41558 ^ v41402)
  t120 = concat(0x0, ((v41577 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v41583)
  t122 = (v41683 - v41653)
  t123 = (v41685 + v41693)
  t124 = (v41714 * v41695)
  t125 = (v41744 - v41729)
  t126 = (v41643 + v41746)
  t127 = (v41675 - v41808)
  t128 = (v41823 + v25531)
  t129 = (v39933 ^ v41841)
  t130 = (v41843 * v41841)
  t131 = (v41854 >> 0x3c)
  t132 = (v41863 >> 0x20)
  t133 = (v41865 >> (zext<64>(extract<7:0>(v41856)) & 0x3f))
  t134 = (v41872 ^ v41850)
  t135 = (v41879 * v41841)
  t136 = (v41886 ^ v40144)
  t137 = (v41897 + v41890)
  t138 = concat(0x0, ((v41920 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v41926)
  t140 = (v41927 * v41899)
  t141 = (v41942 ^ v41940)
  t142 = (v41944 * v41940)
  t143 = (v41955 >> 0x3c)
  t144 = (v41964 >> 0x20)
  t145 = (v41966 >> (zext<64>(extract<7:0>(v41957)) & 0x3f))
  t146 = (v41973 ^ v41951)
  t147 = (v41980 * v41940)
  t148 = (v41987 ^ v41402)
  t149 = (v42009 - v41938)
  t150 = (v42019 + v42011)
  t151 = (v42021 * v41716)
  t152 = (v42029 + v41938)
  t153 = (v42099 - v42033)
  t154 = (v42092 - v42033)
  t155 = (v42113 - v42109)
  t156 = (v42129 + v42121)
  t157 = (v42156 - v42143)
  t158 = (v42158 - v42033)
  t159 = (v42275 - v42033)
  t160 = (v42277 - v42109)
  t161 = (v42309 + v42301)
  t162 = (v42426 - v42033)
  t163 = (v42433 - v42109)
  t164 = (v42477 + v42469)
  t165 = (v42033 + v39785)
  t166 = (v42487 + v42143)
  t167 = (v42519 + v42511)
  t168 = (v42552 * v39402)
  t169 = (v42567 + v42554)
  t170 = (v42560 - v42569)
  t171 = (v42585 + v42577)
  t172 = (v42736 & v42738)
  t173 = (v42740 + v42740)
  t174 = (v42728 + v42738)
  t175 = (v42755 - v42747)
  t176 = (v42767 >> 0x29)
  t177 = zext<?>(v42785)
  t178 = (v42797 - v42793)
  t179 = (v42799 - v42554)
  t180 = (v42825 & v42823)
  t181 = (v42757 & v42823)
  t182 = (v42841 >> 0x2a)
  t183 = zext<?>(v42865)
  t184 = (v42759 & v42823)
  t185 = zext<?>(v42889)
  t186 = (v42890 << 0x2a)
  t187 = (v42898 | v42874)
  t188 = (v42912 * v42905)
  t189 = (v42914 + v42807)
  t190 = (v42936 - v42793)
  t191 = (v42938 - v42554)
  t192 = (v42554 + v42928)
  t193 = (v42954 + v42793)
  t194 = (v41833 - v43041)
  t195 = (v43043 + v43051)
  t196 = (v43061 - v43063)
  t197 = (v43065 - v43041)
  t198 = (v43041 + v41653)
  t199 = (v43083 + v43063)
  t200 = (v43119 + v43111)
  t201 = (v43190 | v43197)
  t202 = (v43206 * v43199)
  t203 = (v43208 + v42928)
  t204 = (v43233 - v43231)
  t205 = -(v43231)
  t206 = (v43253 - v43245)
  t207 = (v43231 + v43273)
  t208 = -(v43273)
  t209 = (v43354 * v42905)
  t210 = (v43360 * v42905)
  t211 = (v43362 + v39824)
  t212 = (v43374 + v43356)
  t213 = (v43395 - v43388)
  t214 = (v43405 + v43397)
  t215 = (v43444 + v43438)
  t216 = -(v43471)
  t217 = (v43481 | v43197)
  t218 = (v43483 * v43473)
  t219 = (v43471 + v43490)
  t220 = -(v43494)
  t221 = (v43490 + v43512)
  t222 = (v43473 - v43516)
  t223 = (v43534 - v43494)
  t224 = (v43544 - v43512)
  t225 = (v43568 + v43560)
  t226 = (v43512 + v43494)
  t227 = (v43199 * v39487)
  t228 = (v43634 + v43640)
  t229 = zext<?>(v43671)
  t230 = zext<?>(v43674)
  t231 = zext<?>(v43682)
  t232 = zext<?>(v43685)
  t233 = zext<?>(v43693)
  t234 = zext<?>(v43702)
  t235 = zext<?>(v43705)
  t236 = zext<?>(v43713)
  t237 = zext<?>(v43722)
  t238 = zext<?>(v43731)
  t239 = zext<?>(v43740)
  t240 = (v43748 >> 0x1a)
  t241 = zext<?>(v43757)
  t242 = zext<?>(v43760)
  t243 = (v43669 >> 0x19)
  t244 = zext<?>(v43775)
  t245 = concat(0x0, (((~(v43792) & ~(v43796)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v43825)
  t247 = zext<?>(v43836)
  t248 = zext<?>(v43845)
  t249 = (v43846 << 0x1a)
  t250 = (v43856 | v43741)
  t251 = zext<?>(v43872)
  t252 = zext<?>(v43880)
  t253 = (v43890 >> 0x34)
  t254 = (v43888 >> 0x33)
  t255 = zext<?>(v43906)
  t256 = concat(0x0, (((~(v43925) & ~(v43929)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v43933)
  t258 = zext<?>(v43942)
  t259 = concat(0x0, ((v43963 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v43967)
  t261 = zext<?>(v43975)
  t262 = zext<?>(v43983)
  t263 = concat(extract<63:16>(v43892), (extract<15:0>(v43892) + zext<?>(v43993)))
  t264 = zext<?>(v44118)
  t265 = (v44127 & v43863)
  t266 = zext<?>(v44136)
  t267 = (v44137 << 0x34)
  t268 = (v44129 | v44145)
  t269 = (v44170 - v44152)
  t270 = (v44256 * v44258)
  t271 = (v44264 * v44258)
  t272 = (v44258 * v44270)
  t273 = (v44152 + v44276)
  t274 = (v44278 - v44272)
  t275 = (v44276 + v44168)
  t276 = (v44298 - v44272)
  t277 = (v44306 - v44294)
  t278 = (v44270 - v44272)
  t279 = (v44328 - v44294)
  t280 = (v44272 + v43640)
  t281 = (v44356 + v44294)
  t282 = (v44454 - v44452)
  t283 = (v44464 + v44456)
  t284 = (v44452 + v39785)
  t285 = (v44484 + v44482)
  t286 = (v44519 + v44266)
  t287 = (v44266 - v44529)
  t288 = (v44541 + v44533)
  t289 = (v44563 + v44555)
  t290 = (v44585 + v44577)
  t291 = (v44607 + v44599)
  t292 = (v44260 + v39837)
  t293 = (v44621 + v44529)
  t294 = (v44669 + v44661)
  t295 = (v44671 + v44001)
  t296 = (v44901 * v44899)
  t297 = (v44907 >> 0x20)
  t298 = (v44916 >> 0x3c)
  t299 = (v44909 >> (zext<64>(extract<7:0>(v44918)) & 0x3f))
  t300 = concat(extract<63:8>(v44918), ((v44937 == 1) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v44719), ((v44946 == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v44719), (((v44946 == 1) ? 0x1 : 0x0) | ((v44937 == 1) ? 0x1 : 0x0)))
  t303 = (v44903 ^ v44925)
  t304 = (v44958 * v44899)
  t305 = (v44965 ^ v44769)
  t306 = (v44895 + v44897)
  t307 = (v44984 * v44969)
  t308 = (v44990 ^ v44986)
  t309 = (v45032 * v44969)
  t310 = (v45029 ^ v45038)
  t311 = (v45040 ^ v45034)
  t312 = (v45054 * v44969)
  t313 = (v45060 - v45056)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<31:0>(v3124)
  t399 = extract<63:56>(v3376)
  t400 = extract<55:48>(v3376)
  t401 = extract<47:40>(v3376)
  t402 = extract<39:32>(v3376)
  t403 = extract<31:24>(v3376)
  t404 = extract<23:16>(v3376)
  t405 = extract<15:8>(v3376)
  t406 = extract<63:56>(v3438)
  t407 = extract<55:48>(v3438)
  t408 = extract<47:40>(v3438)
  t409 = extract<39:32>(v3438)
  t410 = extract<31:24>(v3438)
  t411 = extract<23:16>(v3438)
  t412 = extract<15:8>(v3438)
  t413 = extract<63:56>(v3521)
  t414 = extract<55:48>(v3521)
  t415 = extract<47:40>(v3521)
  t416 = extract<39:32>(v3521)
  t417 = extract<31:24>(v3521)
  t418 = extract<23:16>(v3521)
  t419 = extract<15:8>(v3521)
  t420 = extract<63:56>(v3534)
  t421 = extract<55:48>(v3534)
  t422 = extract<47:40>(v3534)
  t423 = extract<39:32>(v3534)
  t424 = extract<31:24>(v3534)
  t425 = extract<23:16>(v3534)
  t426 = extract<15:8>(v3534)
  t427 = extract<63:56>(v3547)
  t428 = extract<55:48>(v3547)
  t429 = extract<47:40>(v3547)
  t430 = extract<39:32>(v3547)
  t431 = extract<31:24>(v3547)
  t432 = extract<23:16>(v3547)
  t433 = extract<15:8>(v3547)
  t434 = extract<31:0>(v2059)
  t435 = extract<63:56>(v3561)
  t436 = extract<55:48>(v3561)
  t437 = extract<47:40>(v3561)
  t438 = extract<39:32>(v3561)
  t439 = extract<63:56>(v3600)
  t440 = extract<55:48>(v3600)
  t441 = extract<47:40>(v3600)
  t442 = extract<39:32>(v3600)
  t443 = extract<31:24>(v3600)
  t444 = extract<23:16>(v3600)
  t445 = extract<15:8>(v3600)
  t446 = (extract<31:0>(v3547) * 0x201008cb)
  t447 = (v14678 - 0xda9a3b13)
  t448 = (v14683 + 0x598b8f13)
  t449 = extract<63:56>(v19642)
  t450 = extract<55:48>(v19642)
  t451 = extract<47:40>(v19642)
  t452 = extract<39:32>(v19642)
  t453 = extract<31:24>(v19642)
  t454 = extract<23:16>(v19642)
  t455 = extract<15:8>(v19642)
  t456 = extract<63:56>(v19707)
  t457 = extract<55:48>(v19707)
  t458 = extract<47:40>(v19707)
  t459 = extract<39:32>(v19707)
  t460 = extract<31:24>(v19707)
  t461 = extract<23:16>(v19707)
  t462 = extract<15:8>(v19707)
  t463 = extract<63:56>(v19742)
  t464 = extract<55:48>(v19742)
  t465 = extract<47:40>(v19742)
  t466 = extract<39:32>(v19742)
  t467 = extract<31:24>(v19742)
  t468 = extract<23:16>(v19742)
  t469 = extract<15:8>(v19742)
  t470 = extract<63:56>(v25531)
  t471 = extract<55:48>(v25531)
  t472 = extract<47:40>(v25531)
  t473 = extract<39:32>(v25531)
  t474 = extract<31:24>(v25531)
  t475 = extract<23:16>(v25531)
  t476 = extract<15:8>(v25531)
  t477 = extract<63:56>(v36296)
  t478 = extract<55:48>(v36296)
  t479 = extract<47:40>(v36296)
  t480 = extract<39:32>(v36296)
  t481 = extract<31:24>(v36296)
  t482 = extract<23:16>(v36296)
  t483 = extract<15:8>(v36296)
  t484 = extract<63:56>(v36449)
  t485 = extract<55:48>(v36449)
  t486 = extract<47:40>(v36449)
  t487 = extract<39:32>(v36449)
  t488 = extract<31:24>(v36449)
  t489 = extract<23:16>(v36449)
  t490 = extract<15:8>(v36449)
  t491 = extract<31:0>(v36496)
  t492 = extract<63:56>(v36598)
  t493 = extract<55:48>(v36598)
  t494 = extract<47:40>(v36598)
  t495 = extract<39:32>(v36598)
  t496 = extract<31:24>(v36598)
  t497 = extract<23:16>(v36598)
  t498 = extract<15:8>(v36598)
  t499 = extract<63:56>(v36918)
  t500 = extract<55:48>(v36918)
  t501 = extract<47:40>(v36918)
  t502 = extract<39:32>(v36918)
  t503 = extract<31:24>(v36918)
  t504 = extract<23:16>(v36918)
  t505 = extract<15:8>(v36918)
  t506 = extract<63:56>(v37026)
  t507 = extract<55:48>(v37026)
  t508 = extract<47:40>(v37026)
  t509 = extract<39:32>(v37026)
  t510 = extract<31:24>(v37026)
  t511 = extract<23:16>(v37026)
  t512 = extract<15:8>(v37026)
  t513 = extract<63:56>(v37796)
  t514 = extract<55:48>(v37796)
  t515 = extract<47:40>(v37796)
  t516 = extract<39:32>(v37796)
  t517 = extract<31:24>(v37796)
  t518 = extract<23:16>(v37796)
  t519 = extract<15:8>(v37796)
  t520 = extract<63:56>(v39402)
  t521 = extract<55:48>(v39402)
  t522 = extract<47:40>(v39402)
  t523 = extract<39:32>(v39402)
  t524 = extract<31:24>(v39402)
  t525 = extract<23:16>(v39402)
  t526 = extract<15:8>(v39402)
  t527 = extract<63:56>(v39487)
  t528 = extract<55:48>(v39487)
  t529 = extract<47:40>(v39487)
  t530 = extract<39:32>(v39487)
  t531 = extract<31:24>(v39487)
  t532 = extract<23:16>(v39487)
  t533 = extract<15:8>(v39487)
  t534 = extract<63:56>(v39798)
  t535 = extract<55:48>(v39798)
  t536 = extract<47:40>(v39798)
  t537 = extract<39:32>(v39798)
  t538 = extract<31:24>(v39798)
  t539 = extract<23:16>(v39798)
  t540 = extract<15:8>(v39798)
  t541 = extract<63:56>(v39811)
  t542 = extract<55:48>(v39811)
  t543 = extract<47:40>(v39811)
  t544 = extract<39:32>(v39811)
  t545 = extract<31:24>(v39811)
  t546 = extract<23:16>(v39811)
  t547 = extract<15:8>(v39811)
  t548 = extract<63:56>(v39824)
  t549 = extract<55:48>(v39824)
  t550 = extract<47:40>(v39824)
  t551 = extract<39:32>(v39824)
  t552 = extract<31:24>(v39824)
  t553 = extract<23:16>(v39824)
  t554 = extract<15:8>(v39824)
  t555 = extract<63:56>(v39850)
  t556 = extract<55:48>(v39850)
  t557 = extract<47:40>(v39850)
  t558 = extract<39:32>(v39850)
  t559 = extract<31:24>(v39850)
  t560 = extract<23:16>(v39850)
  t561 = extract<15:8>(v39850)
  t562 = extract<63:56>(v39863)
  t563 = extract<55:48>(v39863)
  t564 = extract<47:40>(v39863)
  t565 = extract<39:32>(v39863)
  t566 = extract<31:24>(v39863)
  t567 = extract<23:16>(v39863)
  t568 = extract<15:8>(v39863)
  t569 = extract<31:0>(v25531)
  t570 = extract<63:56>(v40059)
  t571 = extract<55:48>(v40059)
  t572 = extract<47:40>(v40059)
  t573 = extract<39:32>(v40059)
  t574 = extract<31:24>(v40059)
  t575 = extract<23:16>(v40059)
  t576 = extract<15:8>(v40059)
  t577 = extract<63:56>(v40144)
  t578 = extract<55:48>(v40144)
  t579 = extract<47:40>(v40144)
  t580 = extract<39:32>(v40144)
  t581 = extract<31:24>(v40144)
  t582 = extract<23:16>(v40144)
  t583 = extract<15:8>(v40144)
  t584 = extract<63:56>(v40320)
  t585 = extract<55:48>(v40320)
  t586 = extract<47:40>(v40320)
  t587 = extract<39:32>(v40320)
  t588 = extract<31:24>(v40320)
  t589 = extract<23:16>(v40320)
  t590 = extract<15:8>(v40320)
  t591 = extract<15:0>(v25531)
  t592 = zext<?>(v40431)
  t593 = extract<63:56>(v40433)
  t594 = extract<55:48>(v40433)
  t595 = extract<47:40>(v40433)
  t596 = extract<39:32>(v40433)
  t597 = extract<31:24>(v40432)
  t598 = extract<23:16>(v40432)
  t599 = (0x4cc9a9dd - v40432)
  t600 = (v40890 + 0x5643)
  t601 = (v40899 + v40432)
  t602 = extract<15:8>(v40914)
  t603 = extract<7:0>(v40914)
  t604 = extract<15:0>(v40914)
  t605 = (v41562 - v41569)
  t606 = (extract<31:0>(v41581) & extract<31:0>(v41507))
  t607 = extract<63:56>(v41695)
  t608 = extract<55:48>(v41695)
  t609 = extract<47:40>(v41695)
  t610 = extract<39:32>(v41695)
  t611 = extract<31:24>(v41695)
  t612 = extract<23:16>(v41695)
  t613 = extract<15:8>(v41695)
  t614 = extract<63:56>(v41591)
  t615 = extract<55:48>(v41591)
  t616 = extract<47:40>(v41591)
  t617 = extract<39:32>(v41591)
  t618 = extract<31:24>(v41583)
  t619 = extract<23:16>(v41583)
  t620 = extract<15:8>(v41583)
  t621 = extract<63:56>(v41729)
  t622 = extract<55:48>(v41729)
  t623 = extract<47:40>(v41729)
  t624 = extract<39:32>(v41729)
  t625 = extract<31:24>(v41729)
  t626 = extract<23:16>(v41729)
  t627 = extract<15:8>(v41729)
  t628 = extract<63:56>(v41808)
  t629 = extract<55:48>(v41808)
  t630 = extract<47:40>(v41808)
  t631 = extract<39:32>(v41808)
  t632 = extract<31:24>(v41808)
  t633 = extract<23:16>(v41808)
  t634 = extract<15:8>(v41808)
  t635 = (extract<31:0>(v41924) & extract<31:0>(v41922))
  t636 = extract<63:56>(v41991)
  t637 = extract<55:48>(v41991)
  t638 = extract<47:40>(v41991)
  t639 = extract<39:32>(v41991)
  t640 = extract<31:24>(v41991)
  t641 = extract<23:16>(v41991)
  t642 = extract<15:8>(v41991)
  t643 = extract<63:56>(v42143)
  t644 = extract<55:48>(v42143)
  t645 = extract<47:40>(v42143)
  t646 = extract<39:32>(v42143)
  t647 = extract<31:24>(v42143)
  t648 = extract<23:16>(v42143)
  t649 = extract<15:8>(v42143)
  t650 = extract<63:56>(v42533)
  t651 = extract<55:48>(v42533)
  t652 = extract<47:40>(v42533)
  t653 = extract<39:32>(v42533)
  t654 = extract<31:24>(v42533)
  t655 = extract<23:16>(v42533)
  t656 = extract<15:8>(v42533)
  t657 = (extract<31:0>(v42769) & 0x6c7c4)
  t658 = (v42834 - v42827)
  t659 = ((0x363e2 + extract<31:0>(v42843)) + zext<?>(v42859))
  t660 = (v42834 - v42874)
  t661 = (v42865 - (v42785 + zext<?>(v42883)))
  t662 = extract<63:56>(v43022)
  t663 = extract<55:48>(v43022)
  t664 = extract<47:40>(v43022)
  t665 = extract<39:32>(v43022)
  t666 = extract<31:24>(v43022)
  t667 = extract<23:16>(v43022)
  t668 = extract<15:8>(v43022)
  t669 = extract<63:56>(v43142)
  t670 = extract<55:48>(v43142)
  t671 = extract<47:40>(v43142)
  t672 = extract<39:32>(v43142)
  t673 = extract<31:24>(v43142)
  t674 = extract<23:16>(v43142)
  t675 = extract<15:8>(v43142)
  t676 = extract<63:56>(v43212)
  t677 = extract<55:48>(v43212)
  t678 = extract<47:40>(v43212)
  t679 = extract<39:32>(v43212)
  t680 = extract<31:24>(v43212)
  t681 = extract<23:16>(v43212)
  t682 = extract<15:8>(v43212)
  t683 = extract<63:56>(v43452)
  t684 = extract<55:48>(v43452)
  t685 = extract<47:40>(v43452)
  t686 = extract<39:32>(v43452)
  t687 = extract<31:24>(v43452)
  t688 = extract<23:16>(v43452)
  t689 = extract<15:8>(v43452)
  t690 = extract<31:0>(v43669)
  t691 = (v43671 & 0x3ffffff)
  t692 = (v43682 & 0x113f0dc)
  t693 = (v43685 + v43685)
  t694 = extract<31:0>((0x313f0dc + v43669))
  t695 = (v43702 & 0x3ffffff)
  t696 = -(v43693)
  t697 = (v43713 + extract<31:0>(v43669))
  t698 = (v43722 + 0x313f0dc)
  t699 = (v43731 & 0x3ffffff)
  t700 = extract<31:0>(v43750)
  t701 = (v43757 & 0x3ffffff)
  t702 = (extract<31:0>(v43768) & 0x2917e2d)
  t703 = (v43740 - v43705)
  t704 = (v43705 - v43674)
  t705 = ((extract<31:0>(v43750) + 0x148bf16) + zext<?>(v43819))
  t706 = (v43825 - v43775)
  t707 = (v43836 - extract<31:0>(v43798))
  t708 = (v43845 & 0x3ffffff)
  t709 = (v43825 & 0x3ffffff)
  t710 = (extract<31:0>(v43899) & 0x54a)
  t711 = (v43872 - v43880)
  t712 = (v43775 + extract<31:0>(v43798))
  t713 = -(v43933)
  t714 = (v43942 & 0x3ffffff)
  t715 = (extract<31:0>(v43965) & extract<31:0>(v43798))
  t716 = (v43967 | extract<31:0>(v43931))
  t717 = (v43975 | v43906)
  t718 = (v43880 - v43760)
  t719 = extract<63:56>(v44001)
  t720 = extract<55:48>(v44001)
  t721 = extract<47:40>(v44001)
  t722 = extract<39:32>(v44001)
  t723 = extract<31:24>(v44001)
  t724 = extract<23:16>(v44001)
  t725 = extract<15:8>(v44001)
  t726 = extract<63:56>(v44014)
  t727 = extract<55:48>(v44014)
  t728 = extract<47:40>(v44014)
  t729 = extract<39:32>(v44014)
  t730 = extract<31:24>(v44014)
  t731 = extract<23:16>(v44014)
  t732 = extract<15:8>(v44014)
  t733 = extract<63:56>(v44027)
  t734 = extract<55:48>(v44027)
  t735 = extract<47:40>(v44027)
  t736 = extract<39:32>(v44027)
  t737 = extract<31:24>(v44027)
  t738 = extract<23:16>(v44027)
  t739 = extract<15:8>(v44027)
  t740 = extract<63:56>(v44040)
  t741 = extract<55:48>(v44040)
  t742 = extract<47:40>(v44040)
  t743 = extract<39:32>(v44040)
  t744 = extract<31:24>(v44040)
  t745 = extract<23:16>(v44040)
  t746 = extract<15:8>(v44040)
  t747 = extract<63:56>(v43312)
  t748 = extract<55:48>(v43312)
  t749 = extract<47:40>(v43312)
  t750 = extract<39:32>(v43312)
  t751 = extract<31:24>(v43312)
  t752 = extract<23:16>(v43312)
  t753 = extract<15:8>(v43312)
  t754 = extract<63:56>(v43378)
  t755 = extract<55:48>(v43378)
  t756 = extract<47:40>(v43378)
  t757 = extract<39:32>(v43378)
  t758 = extract<31:24>(v43378)
  t759 = extract<23:16>(v43378)
  t760 = extract<15:8>(v43378)
  t761 = extract<63:56>(v44075)
  t762 = extract<55:48>(v44075)
  t763 = extract<47:40>(v44075)
  t764 = extract<39:32>(v44075)
  t765 = extract<31:24>(v44075)
  t766 = extract<23:16>(v44075)
  t767 = extract<15:8>(v44075)
  t768 = extract<63:56>(v43626)
  t769 = extract<55:48>(v43626)
  t770 = extract<47:40>(v43626)
  t771 = extract<39:32>(v43626)
  t772 = extract<31:24>(v43626)
  t773 = extract<23:16>(v43626)
  t774 = extract<15:8>(v43626)
  t775 = extract<63:56>(v43659)
  t776 = extract<55:48>(v43659)
  t777 = extract<47:40>(v43659)
  t778 = extract<39:32>(v43659)
  t779 = extract<31:24>(v43659)
  t780 = extract<23:16>(v43659)
  t781 = extract<15:8>(v43659)
  t782 = (extract<31:0>(v44110) - v43983)
  t783 = (v44118 + 0xaa5)
  t784 = extract<63:56>(v44184)
  t785 = extract<55:48>(v44184)
  t786 = extract<47:40>(v44184)
  t787 = extract<39:32>(v44184)
  t788 = extract<31:24>(v44184)
  t789 = extract<23:16>(v44184)
  t790 = extract<15:8>(v44184)
  t791 = extract<63:56>(v44380)
  t792 = extract<55:48>(v44380)
  t793 = extract<47:40>(v44380)
  t794 = extract<39:32>(v44380)
  t795 = extract<31:24>(v44380)
  t796 = extract<23:16>(v44380)
  t797 = extract<15:8>(v44380)
  t798 = extract<63:56>(v44500)
  t799 = extract<55:48>(v44500)
  t800 = extract<47:40>(v44500)
  t801 = extract<39:32>(v44500)
  t802 = extract<31:24>(v44500)
  t803 = extract<23:16>(v44500)
  t804 = extract<15:8>(v44500)
  t805 = extract<63:56>(v44749)
  t806 = extract<55:48>(v44749)
  t807 = extract<47:40>(v44749)
  t808 = extract<39:32>(v44749)
  t809 = extract<31:24>(v44749)
  t810 = extract<23:16>(v44749)
  t811 = extract<15:8>(v44749)
  t812 = extract<63:56>(v44725)
  t813 = extract<55:48>(v44725)
  t814 = extract<47:40>(v44725)
  t815 = extract<39:32>(v44725)
  t816 = extract<31:24>(v44725)
  t817 = extract<23:16>(v44725)
  t818 = extract<15:8>(v44725)
  t819 = extract<63:56>(v44747)
  t820 = extract<55:48>(v44747)
  t821 = extract<47:40>(v44747)
  t822 = extract<39:32>(v44747)
  t823 = extract<31:24>(v44747)
  t824 = extract<23:16>(v44747)
  t825 = extract<15:8>(v44747)
  t826 = extract<63:56>(v44723)
  t827 = extract<55:48>(v44723)
  t828 = extract<47:40>(v44723)
  t829 = extract<39:32>(v44723)
  t830 = extract<31:24>(v44723)
  t831 = extract<23:16>(v44723)
  t832 = extract<15:8>(v44723)
  t833 = extract<63:56>(v44733)
  t834 = extract<55:48>(v44733)
  t835 = extract<47:40>(v44733)
  t836 = extract<39:32>(v44733)
  t837 = extract<31:24>(v44733)
  t838 = extract<23:16>(v44733)
  t839 = extract<15:8>(v44733)
  t840 = extract<63:56>(v44765)
  t841 = extract<55:48>(v44765)
  t842 = extract<47:40>(v44765)
  t843 = extract<39:32>(v44765)
  t844 = extract<31:24>(v44765)
  t845 = extract<23:16>(v44765)
  t846 = extract<15:8>(v44765)
  t847 = extract<63:56>(v44755)
  t848 = extract<55:48>(v44755)
  t849 = extract<47:40>(v44755)
  t850 = extract<39:32>(v44755)
  t851 = extract<31:24>(v44755)
  t852 = extract<23:16>(v44755)
  t853 = extract<15:8>(v44755)
  t854 = extract<63:56>(v44763)
  t855 = extract<55:48>(v44763)
  t856 = extract<47:40>(v44763)
  t857 = extract<39:32>(v44763)
  t858 = extract<31:24>(v44763)
  t859 = extract<23:16>(v44763)
  t860 = extract<15:8>(v44763)
  t861 = (v44895 - v44992)
  t862 = extract<63:56>(v44769)
  t863 = extract<55:48>(v44769)
  t864 = extract<47:40>(v44769)
  t865 = extract<39:32>(v44769)
  t866 = extract<31:24>(v44769)
  t867 = extract<23:16>(v44769)
  t868 = extract<15:8>(v44769)
  t869 = (v44897 - v44982)
  t870 = extract<7:0>(v45062)
  t871 = (0x2 * extract<7:0>(v45062))
  t872 = (0x3 * extract<7:0>(v45062))
  t873 = (0x4 * extract<7:0>(v45062))
  t874 = (0x5 * extract<7:0>(v45062))
  t875 = (0x6 * extract<7:0>(v45062))
  t876 = (0x7 * extract<7:0>(v45062))
  t877 = (0x8 * extract<7:0>(v45062))
  t878 = (0x9 * extract<7:0>(v45062))
  t879 = (0xa * extract<7:0>(v45062))
  t880 = (0xb * extract<7:0>(v45062))
  t881 = (0xc * extract<7:0>(v45062))
  t882 = (0xd * extract<7:0>(v45062))
  t883 = (0xe * extract<7:0>(v45062))
  t884 = (0xf * extract<7:0>(v45062))
  t885 = (0x10 * extract<7:0>(v45062))
  t886 = (0x11 * extract<7:0>(v45062))
  t887 = (0x12 * extract<7:0>(v45062))
  t888 = (0x13 * extract<7:0>(v45062))
  t889 = (0x14 * extract<7:0>(v45062))
  t890 = (0x15 * extract<7:0>(v45062))
  t891 = (0x16 * extract<7:0>(v45062))
  t892 = (0x17 * extract<7:0>(v45062))
  t893 = (0x18 * extract<7:0>(v45062))
  t894 = (0x19 * extract<7:0>(v45062))
  t895 = (0x1a * extract<7:0>(v45062))
  t896 = (0x1b * extract<7:0>(v45062))
  t897 = (0x1c * extract<7:0>(v45062))
  t898 = (0x1d * extract<7:0>(v45062))
  t899 = (0x1e * extract<7:0>(v45062))
  t900 = (0x1f * extract<7:0>(v45062))
  t901 = (0x20 * extract<7:0>(v45062))
  t902 = (0x21 * extract<7:0>(v45062))
  t903 = (0x22 * extract<7:0>(v45062))
  t904 = (0x23 * extract<7:0>(v45062))
  t905 = (0x24 * extract<7:0>(v45062))
  t906 = (0x25 * extract<7:0>(v45062))
  t907 = (0x26 * extract<7:0>(v45062))
  t908 = (0x27 * extract<7:0>(v45062))
  t909 = (0x28 * extract<7:0>(v45062))
  t910 = (0x29 * extract<7:0>(v45062))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14280a2e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c756ea: mov rbp, rsp
    rbp = v2770;

    // 0x140c756f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140c75700: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140c7570c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c75738: mov r8, rax
    r8 = v2850;

    // 0x140c7574e: mov rdx, rcx
    rdx = v2871;

    // 0x140c75751: mov rdi, rcx
    rdi = v2871;

    // 0x140c75754: xor rdx, rax
    rdx = v2873;

    // 0x140c7575b: mov rcx, rdx
    rcx = v2886;

    // 0x140c75762: mov rsi, rdx
    rsi = v2886;

    // 0x140c7577a: mov r9, rsi
    r9 = v2924;

    // 0x140c75787: mov rsi, rdi
    rsi = v2877;

    // 0x140c7578a: mov r11, rdi
    r11 = v2877;

    // 0x140c7578d: xor rsi, rax
    rsi = v2930;

    // 0x140c75794: mov rcx, rsi
    rcx = v2943;

    // 0x140c7579b: mov rdi, rsi
    rdi = v2943;

    // 0x140c757a2: mov rdx, r8
    rdx = v2858;

    // 0x140c757c7: mov r10, rax
    r10 = v3016;

    // 0x140c757db: mov rdi, r11
    rdi = v2934;

    // 0x140c757de: mov r14, r11
    r14 = v2934;

    // 0x140c757e8: xor rdi, rax
    rdi = v3031;

    // 0x140c757ef: mov rcx, rdi
    rcx = v3055;

    // 0x140c757f6: mov r8, rdi
    r8 = v3055;

    // 0x140c7580a: mov r11, r9
    r11 = v2928;

    // 0x140c7581e: sete bl
    rbx = t1;

    // 0x140c7582e: mov r8, r14
    r8 = v3035;

    // 0x140c75831: xor r8, rax
    r8 = v3130;

    // 0x140c75838: mov rcx, r8
    rcx = v3141;

    // 0x140c7583f: mov r9, r8
    r9 = v3141;

    // 0x140c75850: mov eax, ebx
    rax = t2;

    // 0x140c75852: and al, r10b
    rax = t3;

    // 0x140c7587f: imul rdx, rax
    rdx = v2974;

    // 0x140c7589e: or rdi, rsi
    rdi = v3009;

    // 0x140c758c6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140c758f3: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140c758f8: add rsi, rax
    rsi = t4;

    // 0x140c7592a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c7592f: add rax, rsi
    rax = t5;

    // 0x140c75946: mov rax, r15
    rax = v2915;

    // 0x140c75949: mov r13, qword ptr [rbp - 0x50]
    r13 = v2792;

    // 0x140c75961: or rdi, rcx
    rdi = v3200;

    // 0x140c75968: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c75973: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c7597f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c7598e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    rcx = t6;

    // 0x140c759ca: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c75a48: mov r14, rdi
    r14 = v3639;

    // 0x140c75a4b: xor r14, rax
    r14 = v3767;

    // 0x140c75a52: mov rcx, r14
    rcx = v3778;

    // 0x140c75a59: mov r11, r14
    r11 = v3778;

    // 0x140c75a74: mov r12, rdi
    r12 = v3639;

    // 0x140c75a77: xor r12, r15
    r12 = v3807;

    // 0x140c75a7e: mov rcx, r12
    rcx = v3829;

    // 0x140c75a85: mov r10, r12
    r10 = v3829;

    // 0x140c75ab7: mov r11, rdi
    r11 = v3639;

    // 0x140c75aba: xor r11, rax
    r11 = v3896;

    // 0x140c75ac1: mov rcx, r11
    rcx = v3907;

    // 0x140c75ac8: mov r15, r11
    r15 = v3907;

    // 0x140c75af6: xor rdi, r11
    rdi = v3970;

    // 0x140c75afd: mov rcx, rdi
    rcx = v3979;

    // 0x140c75b04: mov r14, rdi
    r14 = v3979;

    // 0x140c75b45: mov r11, qword ptr [rbp - 0x40]
    r11 = v3470;

    // 0x140c75b4d: imul rax, rdi
    rax = v4096;

    // 0x140c75b5e: mov rbx, rcx
    rbx = v4104;

    // 0x140c75b6a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3259;

    // 0x140c75b75: add rsi, r8
    rsi = v4138;

    // 0x140c75b90: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2818;

    // 0x140c75bab: imul rsi, rdi
    rsi = v4185;

    // 0x140c75bc3: add rcx, rax
    rcx = v4226;

    // 0x140c75be4: imul rsi, rdi
    rsi = v4265;

    // 0x140c75bf8: mov r13, r10
    r13 = v4146;

    // 0x140c75bfb: add r8, rax
    r8 = v4295;

    // 0x140c75c36: mov rax, r12
    rax = v4162;

    // 0x140c75c41: or r8, rax
    r8 = v4385;

    // 0x140c75c4e: mov rax, r8
    rax = v4392;

    // 0x140c75c51: xor rax, rdx
    rax = v4399;

    // 0x140c75c58: mov rcx, rax
    rcx = v4410;

    // 0x140c75c5f: mov r11, rax
    r11 = v4410;

    // 0x140c75c73: mov rbx, r8
    rbx = v4392;

    // 0x140c75c76: xor rbx, r9
    rbx = v4439;

    // 0x140c75c7d: mov rcx, rbx
    rcx = v4450;

    // 0x140c75c84: mov r10, rbx
    r10 = v4450;

    // 0x140c75cd6: mov r11, r8
    r11 = v4392;

    // 0x140c75cd9: xor r11, rax
    r11 = v4543;

    // 0x140c75ce0: mov rcx, r11
    rcx = v4554;

    // 0x140c75ce7: mov r14, r11
    r14 = v4554;

    // 0x140c75d1a: xor r8, rax
    r8 = v4617;

    // 0x140c75d21: mov rcx, r8
    rcx = v4626;

    // 0x140c75d28: mov r11, r8
    r11 = v4626;

    // 0x140c75d5f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3470;

    // 0x140c75d66: imul rax, rcx
    rax = v4723;

    // 0x140c75d7c: add rbx, r9
    rbx = v4759;

    // 0x140c75d7f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2805;

    // 0x140c75da3: mov rdi, r9
    rdi = v4812;

    // 0x140c75da6: xor rdi, rax
    rdi = v4814;

    // 0x140c75dad: mov rcx, rdi
    rcx = v4825;

    // 0x140c75db4: mov r8, rdi
    r8 = v4825;

    // 0x140c75dcb: mov r10, r9
    r10 = v4812;

    // 0x140c75dce: xor r10, rdi
    r10 = v4861;

    // 0x140c75dd5: mov rcx, r10
    rcx = v4872;

    // 0x140c75ddc: mov r14, r10
    r14 = v4872;

    // 0x140c75e20: mov rdx, rcx
    rdx = v4959;

    // 0x140c75e34: mov r8, r9
    r8 = v4812;

    // 0x140c75e37: xor r8, rax
    r8 = v4974;

    // 0x140c75e3e: mov rcx, r8
    rcx = v4985;

    // 0x140c75e45: mov r15, r8
    r15 = v4985;

    // 0x140c75e4c: shr r15, cl
    r15 = v5000;

    // 0x140c75e6b: mov rsi, rcx
    rsi = v5049;

    // 0x140c75e7f: xor r9, rax
    r9 = v5064;

    // 0x140c75e86: mov rcx, r9
    rcx = v5073;

    // 0x140c75e8d: mov r15, r9
    r15 = v5073;

    // 0x140c75ea1: mov r14, rsi
    r14 = v5051;

    // 0x140c75ec7: mov rdi, rcx
    rdi = v5150;

    // 0x140c75ece: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4334;

    // 0x140c75eda: mov rax, qword ptr [rbp - 0x78]
    rax = v4319;

    // 0x140c75ee9: or rdx, rax
    rdx = v5183;

    // 0x140c75f03: mov r13, rdx
    r13 = v5210;

    // 0x140c75f06: xor r13, rsi
    r13 = v5217;

    // 0x140c75f0d: mov rcx, r13
    rcx = v5228;

    // 0x140c75f14: mov r12, r13
    r12 = v5228;

    // 0x140c75f2b: mov rax, rdx
    rax = v5210;

    // 0x140c75f2e: xor rax, r13
    rax = v5264;

    // 0x140c75f35: mov rcx, rax
    rcx = v5275;

    // 0x140c75f3c: mov r15, rax
    r15 = v5275;

    // 0x140c75f72: mov r15, rdx
    r15 = v5210;

    // 0x140c75f75: xor r15, rax
    r15 = v5345;

    // 0x140c75f7c: mov rcx, r15
    rcx = v5356;

    // 0x140c75f83: mov rsi, r15
    rsi = v5356;

    // 0x140c75fb5: xor rdx, rax
    rdx = v5422;

    // 0x140c75fbc: mov rcx, rdx
    rcx = v5431;

    // 0x140c75fc3: mov rsi, rdx
    rsi = v5431;

    // 0x140c75fe9: or rcx, r15
    rcx = v5495;

    // 0x140c75fec: mov r9, qword ptr [rbp - 0x330]
    r9 = v4072;

    // 0x140c75ff3: mov rax, r9
    rax = v5504;

    // 0x140c75ff9: or rax, r14
    rax = v5508;

    // 0x140c76009: mov rax, qword ptr [rbp - 0x40]
    rax = v3470;

    // 0x140c76010: imul r13, rax
    r13 = v5549;

    // 0x140c7602a: add r10, r11
    r10 = v5585;

    // 0x140c7602d: mov rcx, qword ptr [rbp - 8]
    rcx = v4162;

    // 0x140c7603f: mov rdx, rcx
    rdx = v5607;

    // 0x140c76042: mov rdi, rcx
    rdi = v5607;

    // 0x140c76045: xor rdx, rax
    rdx = v5614;

    // 0x140c7604c: mov rcx, rdx
    rcx = v5627;

    // 0x140c76053: mov r12, rdx
    r12 = v5627;

    // 0x140c7606a: mov rsi, rdi
    rsi = v5618;

    // 0x140c7606d: xor rsi, rdx
    rsi = v5663;

    // 0x140c76074: mov rcx, rsi
    rcx = v5674;

    // 0x140c7607b: mov r8, rsi
    r8 = v5674;

    // 0x140c760da: mov rdx, rdi
    rdx = v5618;

    // 0x140c760dd: xor rdx, rax
    rdx = v5769;

    // 0x140c760e4: mov rcx, rdx
    rcx = v5791;

    // 0x140c760eb: mov rsi, rdx
    rsi = v5791;

    // 0x140c76129: mov rdx, rdi
    rdx = v5618;

    // 0x140c7612c: xor rdx, rax
    rdx = v5878;

    // 0x140c76133: mov rcx, rdx
    rcx = v5889;

    // 0x140c7613a: mov rsi, rdx
    rsi = v5889;

    // 0x140c7618e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4334;

    // 0x140c76199: or r10, rax
    r10 = v5993;

    // 0x140c7619c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4319;

    // 0x140c761b1: or r10, rcx
    r10 = v6029;

    // 0x140c761be: mov rdx, r10
    rdx = v6045;

    // 0x140c761c1: xor rdx, rbx
    rdx = v6052;

    // 0x140c761c8: mov rcx, rdx
    rcx = v6063;

    // 0x140c761cf: mov rax, rdx
    rax = v6063;

    // 0x140c761e6: mov r13, r10
    r13 = v6045;

    // 0x140c761e9: xor r13, rdx
    r13 = v6099;

    // 0x140c761f0: mov rcx, r13
    rcx = v6110;

    // 0x140c761f7: mov rsi, r13
    rsi = v6110;

    // 0x140c76221: mov r8, rdx
    r8 = v6178;

    // 0x140c76235: mov rdx, r10
    rdx = v6045;

    // 0x140c76238: xor rdx, rax
    rdx = v6193;

    // 0x140c7623f: mov rcx, rdx
    rcx = v6204;

    // 0x140c76246: mov r13, rdx
    r13 = v6204;

    // 0x140c76276: xor r10, rax
    r10 = v6270;

    // 0x140c7627d: mov rcx, r10
    rcx = v6279;

    // 0x140c76284: mov rdx, r10
    rdx = v6279;

    // 0x140c762ba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5049;

    // 0x140c762c5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4959;

    // 0x140c762cf: or rdx, rcx
    rdx = v6374;

    // 0x140c762d2: mov rcx, rdi
    rcx = v5973;

    // 0x140c762d5: or rcx, r9
    rcx = v6397;

    // 0x140c762db: or rsi, rbx
    rsi = v6343;

    // 0x140c762eb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3470;

    // 0x140c762f3: imul rax, rcx
    rax = v6447;

    // 0x140c762f7: mov r8, qword ptr [rbp - 0x38]
    r8 = v4120;

    // 0x140c76301: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x140c7630b: mov r9, qword ptr [rbp - 0x100]
    r9 = v3259;

    // 0x140c76316: add r11, r14
    r11 = v6481;

    // 0x140c76333: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2818;

    // 0x140c76350: imul rsi, rcx
    rsi = v6528;

    // 0x140c76361: add rax, rdx
    rax = v6564;

    // 0x140c76380: mov r8, qword ptr [rbp - 0x240]
    r8 = v3321;

    // 0x140c763a2: imul rdi, rcx
    rdi = v6619;

    // 0x140c763c0: add rdx, rsi
    rdx = v6659;

    // 0x140c763f0: imul rdi, rcx
    rdi = v6702;

    // 0x140c76404: add rdx, rsi
    rdx = v6732;

    // 0x140c76463: mov rax, r9
    rax = v6859;

    // 0x140c76466: mov rdi, qword ptr [rbp - 8]
    rdi = v4162;

    // 0x140c764cc: or rax, rcx
    rax = v6978;

    // 0x140c764d6: mov r9, rcx
    r9 = v7001;

    // 0x140c764f4: mov rsi, rdi
    rsi = v7046;

    // 0x140c764f7: mov r8, rdi
    r8 = v7046;

    // 0x140c76512: or rax, rsi
    rax = v7063;

    // 0x140c7655a: or rax, rcx
    rax = v7184;

    // 0x140c7656e: mov r10, rcx
    r10 = v7211;

    // 0x140c7657b: mov r11, rsi
    r11 = v7224;

    // 0x140c76586: mov rdx, rsi
    rdx = v7245;

    // 0x140c76589: mov rdi, rsi
    rdi = v7245;

    // 0x140c765a4: or rax, rdx
    rax = v7262;

    // 0x140c765e6: or rax, rcx
    rax = v7376;

    // 0x140c765fe: mov rsi, rdi
    rsi = v7427;

    // 0x140c76601: mov r8, rdi
    r8 = v7427;

    // 0x140c7661c: or rax, rsi
    rax = v7444;

    // 0x140c76664: or rax, rcx
    rax = v7565;

    // 0x140c76671: mov rdx, rax
    rdx = v7581;

    // 0x140c76674: xor rdx, rdi
    rdx = v7588;

    // 0x140c7667b: mov rcx, rdx
    rcx = v7599;

    // 0x140c76682: mov rsi, rdx
    rsi = v7599;

    // 0x140c76689: shr rsi, cl
    rsi = v7614;

    // 0x140c76699: mov r9, rax
    r9 = v7581;

    // 0x140c7669c: xor r9, r8
    r9 = v7635;

    // 0x140c766a3: mov rcx, r9
    rcx = v7646;

    // 0x140c766aa: mov rdx, r9
    rdx = v7646;

    // 0x140c766e6: mov rdi, rax
    rdi = v7581;

    // 0x140c766e9: xor rdi, rsi
    rdi = v7727;

    // 0x140c766f0: mov rcx, rdi
    rcx = v7738;

    // 0x140c766f7: mov r8, rdi
    r8 = v7738;

    // 0x140c7672f: xor rax, rsi
    rax = v7815;

    // 0x140c76736: mov rcx, rax
    rcx = v7824;

    // 0x140c7673d: mov rdi, rax
    rdi = v7824;

    // 0x140c7676a: mov rdx, r10
    rdx = v7215;

    // 0x140c76779: mov rcx, r11
    rcx = v7228;

    // 0x140c76782: mov rdi, rdx
    rdi = v7939;

    // 0x140c76791: mov rsi, r10
    rsi = v7215;

    // 0x140c76798: mov rdx, r11
    rdx = v7228;

    // 0x140c767cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v7001;

    // 0x140c767fe: mov r9, r8
    r9 = v8145;

    // 0x140c76818: mov rax, r14
    rax = v6825;

    // 0x140c76826: mov rdi, r11
    rdi = v8077;

    // 0x140c7682d: mov rax, r13
    rax = v6805;

    // 0x140c7683b: mov r8, r12
    r8 = v7025;

    // 0x140c7683e: mov r11, r12
    r11 = v7025;

    // 0x140c76871: mov rsi, r13
    rsi = v6805;

    // 0x140c76878: mov rcx, r14
    rcx = v6825;

    // 0x140c76888: mov r8, rdi
    r8 = v8356;

    // 0x140c768a3: mov rsi, r13
    rsi = v6805;

    // 0x140c768aa: mov rdi, r14
    rdi = v6825;

    // 0x140c768ad: mov r12, r14
    r12 = v6825;

    // 0x140c768dd: mov rax, r10
    rax = v7215;

    // 0x140c768e5: mov r14, qword ptr [rbp - 0x48]
    r14 = v7228;

    // 0x140c768f8: mov r8, rdi
    r8 = v8542;

    // 0x140c76913: mov rsi, r10
    rsi = v7215;

    // 0x140c7691a: mov rdi, r14
    rdi = v8523;

    // 0x140c76957: mov rsi, rdx
    rsi = v8689;

    // 0x140c7695a: xor rsi, r8
    rsi = v8696;

    // 0x140c76961: mov rcx, rsi
    rcx = v8707;

    // 0x140c76968: mov rdi, rsi
    rdi = v8707;

    // 0x140c7697f: mov r10, rdx
    r10 = v8689;

    // 0x140c76982: xor r10, r9
    r10 = v8743;

    // 0x140c76989: mov rcx, r10
    rcx = v8754;

    // 0x140c76990: mov rsi, r10
    rsi = v8754;

    // 0x140c76997: shr rsi, cl
    rsi = v8769;

    // 0x140c769cd: mov r8, rdx
    r8 = v8689;

    // 0x140c769d0: xor r8, rdi
    r8 = v8835;

    // 0x140c769d7: mov rcx, r8
    rcx = v8846;

    // 0x140c769de: mov r9, r8
    r9 = v8846;

    // 0x140c76a16: xor rdx, rdi
    rdx = v8923;

    // 0x140c76a1d: mov rcx, rdx
    rcx = v8932;

    // 0x140c76a24: mov r8, rdx
    r8 = v8932;

    // 0x140c76a55: mov rsi, r13
    rsi = v6805;

    // 0x140c76a65: mov rdx, r12
    rdx = v8422;

    // 0x140c76a6f: mov rdi, rsi
    rdi = v9058;

    // 0x140c76a82: mov rsi, r12
    rsi = v8422;

    // 0x140c76aaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v7001;

    // 0x140c76aae: mov rdx, r12
    rdx = v9176;

    // 0x140c76ab5: mov r13, r11
    r13 = v8240;

    // 0x140c76ab8: mov rsi, r11
    rsi = v8240;

    // 0x140c76ace: mov r9, rdi
    r9 = v9221;

    // 0x140c76adb: mov r8, rdx
    r8 = v9238;

    // 0x140c76ae5: mov rdx, r12
    rdx = v9176;

    // 0x140c76ae8: mov r10, r12
    r10 = v9176;

    // 0x140c76aef: mov rdi, r11
    rdi = v8240;

    // 0x140c76b4d: mov r8, rdi
    r8 = v9411;

    // 0x140c76bc2: mov rdi, rsi
    rdi = v9602;

    // 0x140c76c13: mov rdx, r14
    rdx = v8523;

    // 0x140c76c1e: mov rcx, rax
    rcx = v8512;

    // 0x140c76c2d: mov rdx, r8
    rdx = v9793;

    // 0x140c76c34: or rbx, rdx
    rbx = v9797;

    // 0x140c76c7c: or rbx, rcx
    rbx = v9910;

    // 0x140c76c90: mov rdx, rsi
    rdx = v9959;

    // 0x140c76c93: mov rdi, rsi
    rdi = v9959;

    // 0x140c76cae: or rbx, rdx
    rbx = v9976;

    // 0x140c76cf1: or rbx, rcx
    rbx = v10088;

    // 0x140c76cf4: mov rdx, r10
    rdx = v9260;

    // 0x140c76cfb: mov rcx, r13
    rcx = v9187;

    // 0x140c76d07: mov rdx, rsi
    rdx = v10137;

    // 0x140c76d0a: mov rdi, rsi
    rdi = v10137;

    // 0x140c76d25: or rbx, rdx
    rbx = v10154;

    // 0x140c76d28: mov rax, qword ptr [rbp - 0x60]
    rax = v8422;

    // 0x140c76d2c: mov rdx, rax
    rdx = v10177;

    // 0x140c76d3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v6805;

    // 0x140c76d3e: mov rdx, r14
    rdx = v10199;

    // 0x140c76d51: mov rdx, rax
    rdx = v10177;

    // 0x140c76d5f: mov rdx, r10
    rdx = v9260;

    // 0x140c76d66: mov rsi, r14
    rsi = v10199;

    // 0x140c76d69: mov r8, r14
    r8 = v10199;

    // 0x140c76d77: mov rsi, r13
    rsi = v9187;

    // 0x140c76dad: or rbx, rcx
    rbx = v10352;

    // 0x140c76db0: mov rdx, r10
    rdx = v9260;

    // 0x140c76db7: mov rcx, r13
    rcx = v9187;

    // 0x140c76dc3: mov rdx, rsi
    rdx = v10401;

    // 0x140c76dc6: mov rdi, rsi
    rdi = v10401;

    // 0x140c76de1: or rbx, rdx
    rbx = v10418;

    // 0x140c76de4: mov rdx, rax
    rdx = v10177;

    // 0x140c76df2: mov rdx, r14
    rdx = v10199;

    // 0x140c76e05: mov rdx, rax
    rdx = v10177;

    // 0x140c76e13: mov rdx, r10
    rdx = v9260;

    // 0x140c76e1a: mov rsi, r14
    rsi = v10199;

    // 0x140c76e28: mov rsi, r13
    rsi = v9187;

    // 0x140c76e5e: or rbx, rcx
    rbx = v10610;

    // 0x140c76e6b: mov rdi, rbx
    rdi = v10626;

    // 0x140c76e6e: xor rdi, rdx
    rdi = v10633;

    // 0x140c76e75: mov rcx, rdi
    rcx = v10644;

    // 0x140c76e7c: mov r9, rdi
    r9 = v10644;

    // 0x140c76e90: mov r10, rbx
    r10 = v10626;

    // 0x140c76e93: xor r10, rsi
    r10 = v10673;

    // 0x140c76e9a: mov rcx, r10
    rcx = v10684;

    // 0x140c76ea1: mov r14, r10
    r14 = v10684;

    // 0x140c76ee3: mov r9, r8
    r9 = v10267;

    // 0x140c76f32: mov rax, qword ptr [rbp - 0x38]
    rax = v7001;

    // 0x140c76f5c: mov r9, rdi
    r9 = v10983;

    // 0x140c76f69: mov r10, rcx
    r10 = v11000;

    // 0x140c76fb4: mov rcx, r15
    rcx = v9572;

    // 0x140c76fbb: mov rdi, r12
    rdi = v9583;

    // 0x140c76fca: mov rsi, rdx
    rsi = v11152;

    // 0x140c76fe9: mov r14, qword ptr [rbp - 0x48]
    r14 = v7228;

    // 0x140c76fed: mov rcx, r14
    rcx = v11207;

    // 0x140c76ff5: mov rdx, r12
    rdx = v9583;

    // 0x140c7700d: mov r8, qword ptr [rbp - 0x70]
    r8 = v8512;

    // 0x140c7703a: mov rsi, rdx
    rsi = v11284;

    // 0x140c770c6: mov rdx, rsi
    rdx = v11531;

    // 0x140c770cd: or r9, rdx
    r9 = v11535;

    // 0x140c770e7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8191;

    // 0x140c77115: or r9, rax
    r9 = v11638;

    // 0x140c77118: mov rcx, r8
    rcx = v11262;

    // 0x140c7711f: mov r10, r14
    r10 = v11207;

    // 0x140c77122: mov rdx, r14
    rdx = v11207;

    // 0x140c77130: mov rcx, rsi
    rcx = v11691;

    // 0x140c7714b: or r9, rcx
    r9 = v11706;

    // 0x140c77155: mov rcx, r8
    rcx = v11262;

    // 0x140c7715c: mov rdi, r14
    rdi = v11207;

    // 0x140c77194: or r9, rax
    r9 = v11829;

    // 0x140c771a8: mov rcx, rdx
    rcx = v11878;

    // 0x140c771ab: mov rsi, rdx
    rsi = v11878;

    // 0x140c771c6: or r9, rcx
    r9 = v11895;

    // 0x140c771cd: mov rcx, r15
    rcx = v9572;

    // 0x140c771d4: mov rdx, r12
    rdx = v9583;

    // 0x140c77209: or r9, rax
    r9 = v12007;

    // 0x140c7720c: mov rcx, r15
    rcx = v9572;

    // 0x140c77213: mov rax, r12
    rax = v9583;

    // 0x140c7721f: mov rcx, rdx
    rcx = v12056;

    // 0x140c77222: mov rsi, rdx
    rsi = v12056;

    // 0x140c7723d: or r9, rcx
    r9 = v12073;

    // 0x140c77244: mov rcx, r15
    rcx = v9572;

    // 0x140c7724b: mov rdx, r12
    rdx = v9583;

    // 0x140c77280: or r9, rax
    r9 = v12185;

    // 0x140c7728d: mov rdx, r9
    rdx = v12201;

    // 0x140c77290: xor rdx, r8
    rdx = v12208;

    // 0x140c77297: mov rcx, rdx
    rcx = v12219;

    // 0x140c7729e: mov rax, rdx
    rax = v12219;

    // 0x140c772a5: shr rax, cl
    rax = v12234;

    // 0x140c772b2: mov rsi, r9
    rsi = v12201;

    // 0x140c772b5: xor rsi, rdi
    rsi = v12248;

    // 0x140c772bc: mov rcx, rsi
    rcx = v12259;

    // 0x140c772c3: mov r14, rsi
    r14 = v12259;

    // 0x140c772f7: mov rdx, r12
    rdx = v9583;

    // 0x140c77302: mov rcx, r15
    rcx = v9572;

    // 0x140c7730b: mov rdi, rdx
    rdi = v12374;

    // 0x140c7731a: mov rsi, r12
    rsi = v9583;

    // 0x140c77321: mov rdx, r15
    rdx = v9572;

    // 0x140c77347: mov r8, r10
    r8 = v11670;

    // 0x140c7734a: mov rcx, r10
    rcx = v11670;

    // 0x140c77351: mov r11, qword ptr [rbp - 0x70]
    r11 = v8512;

    // 0x140c77355: mov rdx, r11
    rdx = v12507;

    // 0x140c7737b: mov rcx, r8
    rcx = v12496;

    // 0x140c77382: mov rsi, r11
    rsi = v12507;

    // 0x140c773c9: mov rcx, r8
    rcx = v12496;

    // 0x140c773d4: mov rsi, rdx
    rsi = v12705;

    // 0x140c77427: mov rdx, r15
    rdx = v9572;

    // 0x140c7742e: mov rcx, r12
    rcx = v9583;

    // 0x140c77479: mov r11, qword ptr [rbp - 0x38]
    r11 = v7001;

    // 0x140c77480: mov rdi, qword ptr [rbp - 0x158]
    rdi = v9187;

    // 0x140c774a2: mov rcx, r8
    rcx = v13006;

    // 0x140c774a9: or rax, rcx
    rax = v13046;

    // 0x140c774f0: or rax, rcx
    rax = v13158;

    // 0x140c774f3: mov rcx, r11
    rcx = v12992;

    // 0x140c774fa: mov rdx, rdi
    rdx = v12996;

    // 0x140c774fd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6805;

    // 0x140c77510: mov rcx, r13
    rcx = v13216;

    // 0x140c77524: or rax, rcx
    rax = v13220;

    // 0x140c77527: mov rcx, r11
    rcx = v12992;

    // 0x140c7752e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8422;

    // 0x140c7756c: or rax, rcx
    rax = v13329;

    // 0x140c7756f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10203;

    // 0x140c77576: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v10181;

    // 0x140c77583: mov rcx, rdx
    rcx = v13364;

    // 0x140c7759b: or rax, rcx
    rax = v13379;

    // 0x140c7759e: mov rcx, rsi
    rcx = v13352;

    // 0x140c775a6: mov rsi, rcx
    rsi = v13412;

    // 0x140c775b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10238;

    // 0x140c775e5: or rax, rcx
    rax = v13481;

    // 0x140c775e8: mov rdx, qword ptr [rbp - 0x3c0]
    rdx = v10443;

    // 0x140c775f1: mov rdi, qword ptr [rbp - 0x3c8]
    rdi = v10463;

    // 0x140c775fe: mov rdx, rsi
    rdx = v13518;

    // 0x140c77619: or rax, rdx
    rax = v13533;

    // 0x140c7761f: mov rdx, rdi
    rdx = v13508;

    // 0x140c77627: mov rdi, rdx
    rdi = v13573;

    // 0x140c77637: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10498;

    // 0x140c77662: or rax, rcx
    rax = v13642;

    // 0x140c7766f: mov r11, rax
    r11 = v13658;

    // 0x140c77672: xor r11, rdx
    r11 = v13665;

    // 0x140c77679: mov rcx, r11
    rcx = v13676;

    // 0x140c77680: mov r8, r11
    r8 = v13676;

    // 0x140c77694: mov r15, rax
    r15 = v13658;

    // 0x140c77697: xor r15, rsi
    r15 = v13705;

    // 0x140c7769e: mov rcx, r15
    rcx = v13716;

    // 0x140c776a5: mov r12, r15
    r12 = v13716;

    // 0x140c776de: mov rsi, rbx
    rsi = v10626;

    // 0x140c776e1: xor rsi, rdx
    rsi = v13793;

    // 0x140c776e8: mov rcx, rsi
    rcx = v13804;

    // 0x140c776ef: mov r11, rsi
    r11 = v13804;

    // 0x140c77700: mov rdi, qword ptr [rbp - 0x268]
    rdi = v10720;

    // 0x140c7772a: mov rsi, rax
    rsi = v13658;

    // 0x140c7772d: xor rsi, rdx
    rsi = v13883;

    // 0x140c77734: mov rcx, rsi
    rcx = v13894;

    // 0x140c7773b: mov r11, rsi
    r11 = v13894;

    // 0x140c7776d: mov rsi, r9
    rsi = v12201;

    // 0x140c77770: xor rsi, rdx
    rsi = v13960;

    // 0x140c77777: mov rcx, rsi
    rcx = v13971;

    // 0x140c7777e: mov r11, rsi
    r11 = v13971;

    // 0x140c777b5: xor rax, rdx
    rax = v14048;

    // 0x140c777bc: mov rcx, rax
    rcx = v14057;

    // 0x140c777c3: mov rsi, rax
    rsi = v14057;

    // 0x140c777fa: xor r9, rdx
    r9 = v14134;

    // 0x140c77801: mov rcx, r9
    rcx = v14143;

    // 0x140c77808: mov rax, r9
    rax = v14143;

    // 0x140c7783a: xor rbx, rax
    rbx = v14209;

    // 0x140c77841: mov rcx, rbx
    rcx = v14218;

    // 0x140c77848: mov rdx, rbx
    rdx = v14218;

    // 0x140c77879: mov rax, qword ptr [rbp - 0xa0]
    rax = v2934;

    // 0x140c77880: xor rax, rcx
    rax = v14284;

    // 0x140c7788e: mov rcx, rax
    rcx = v14295;

    // 0x140c778a0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4781;

    // 0x140c778a4: add rdx, qword ptr [rbp - 0x1f8]
    rdx = v5993;

    // 0x140c778b5: mov r10, rdx
    r10 = v14346;

    // 0x140c778bc: xor r10, rcx
    r10 = v14354;

    // 0x140c778c3: mov rcx, r10
    rcx = v14376;

    // 0x140c778ca: mov r8, r10
    r8 = v14376;

    // 0x140c778de: xor rdx, rax
    rdx = v14405;

    // 0x140c778e5: mov rcx, rdx
    rcx = v14414;

    // 0x140c778ec: mov r14, rdx
    r14 = v14414;

    // 0x140c778f6: mov rax, qword ptr [rbp - 0x210]
    rax = v5515;

    // 0x140c7790b: or rax, qword ptr [rbp - 0x2e0]
    rax = v14452;

    // 0x140c77912: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v7888;

    // 0x140c77923: mov rax, qword ptr [rbp - 0x280]
    rax = v8910;

    // 0x140c7792a: or rax, qword ptr [rbp - 0x2b0]
    rax = v8822;

    // 0x140c77931: or rax, qword ptr [rbp - 0x278]
    rax = v8996;

    // 0x140c77938: or rax, rcx
    rax = v14475;

    // 0x140c7793b: or rax, qword ptr [rbp - 0x3b8]
    rax = v14498;

    // 0x140c77942: or r11, qword ptr [rbp - 0x110]
    r11 = v14035;

    // 0x140c77949: or r11, rax
    r11 = v14505;

    // 0x140c7794c: or r15, qword ptr [rbp - 0x270]
    r15 = v10770;

    // 0x140c77953: or r15, r11
    r15 = v14519;

    // 0x140c77956: or r12, qword ptr [rbp - 0x48]
    r12 = v13870;

    // 0x140c7795a: or r12, qword ptr [rbp - 0x108]
    r12 = v14121;

    // 0x140c77961: or r12, r15
    r12 = v14533;

    // 0x140c77964: or r12, rsi
    r12 = v14554;

    // 0x140c77971: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2818;

    // 0x140c7797b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x140c7797f: mov rsi, rdi
    rsi = v14579;

    // 0x140c77982: mov r11, qword ptr [rbp - 0x240]
    r11 = v3321;

    // 0x140c7798f: mov rcx, qword ptr [rbp - 0x300]
    rcx = v6782;

    // 0x140c77996: imul rcx, r12
    rcx = v14601;

    // 0x140c7799a: mov rax, qword ptr [rbp - 0x318]
    rax = v6754;

    // 0x140c779a7: mov rbx, rcx
    rbx = v14603;

    // 0x140c779bd: mov r11, qword ptr [rbp - 0x100]
    r11 = v3259;

    // 0x140c779c8: add rax, rcx
    rax = v14645;

    // 0x140c779cb: mov rbx, rax
    rbx = v14659;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    rsi = t7;

    // 0x140c779e1: sub esi, ecx
    rsi = t8;

    // 0x140c779e3: add esi, 0x598b8f13
    rsi = t9;

    // 0x140c779ed: mov rax, r11
    rax = v14653;

    // 0x140c77a12: mov rsi, rdi
    rsi = v14579;

    // 0x140c77a15: mov rbx, rdi
    rbx = v14579;

    // 0x140c77a75: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3355;

    // 0x140c77a94: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3470;

    // 0x140c77abb: imul rsi, r12
    rsi = v14905;

    // 0x140c77ad6: add r15, r11
    r15 = v14935;

    // 0x140c77afa: mov r15, r9
    r15 = v14570;

    // 0x140c77b25: add rsi, r11
    rsi = v15014;

    // 0x140c77b2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v14326;

    // 0x140c77bbe: mov r8, qword ptr [rbp - 0x18]
    r8 = v14346;

    // 0x140c77bc2: mov rdx, r8
    rdx = v15186;

    // 0x140c77bc5: xor rdx, rax
    rdx = v15184;

    // 0x140c77bcc: mov rcx, rdx
    rcx = v15197;

    // 0x140c77bd3: mov rsi, rdx
    rsi = v15197;

    // 0x140c77c1b: mov rdx, r8
    rdx = v15186;

    // 0x140c77c1e: xor rdx, rax
    rdx = v15303;

    // 0x140c77c25: mov rcx, rdx
    rcx = v15314;

    // 0x140c77c2c: mov rsi, rdx
    rsi = v15314;

    // 0x140c77c33: shr rsi, cl
    rsi = v15329;

    // 0x140c77c74: mov rsi, r8
    rsi = v15186;

    // 0x140c77c77: xor rsi, rcx
    rsi = v15416;

    // 0x140c77c82: mov rcx, rsi
    rcx = v15427;

    // 0x140c77c9a: mov rdx, qword ptr [rbp - 0x230]
    rdx = v5618;

    // 0x140c77ca1: xor rdx, rax
    rdx = v15465;

    // 0x140c77ca8: mov rcx, rdx
    rcx = v15476;

    // 0x140c77caf: mov r14, rdx
    r14 = v15476;

    // 0x140c77cd6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6965;

    // 0x140c77ce6: mov rbx, qword ptr [rbp - 0x170]
    rbx = v7046;

    // 0x140c77cfc: mov rax, qword ptr [rbp - 0x1a8]
    rax = v7171;

    // 0x140c77d0f: mov rax, qword ptr [rbp - 0xe8]
    rax = v7245;

    // 0x140c77d22: mov rax, qword ptr [rbp - 0xb0]
    rax = v7363;

    // 0x140c77d35: mov rax, qword ptr [rbp - 0xc8]
    rax = v7427;

    // 0x140c77d48: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7552;

    // 0x140c77d6d: or rbx, rax
    rbx = v15728;

    // 0x140c77d8f: or rbx, rax
    rbx = v15755;

    // 0x140c77d92: mov rax, qword ptr [rbp - 0x290]
    rax = v9221;

    // 0x140c77daa: or rbx, rax
    rbx = v15780;

    // 0x140c77dad: mov rax, qword ptr [rbp - 0x378]
    rax = v9325;

    // 0x140c77dc5: or rbx, rax
    rbx = v15805;

    // 0x140c77dc8: mov rax, qword ptr [rbp - 0x1b8]
    rax = v9411;

    // 0x140c77de0: or rbx, rax
    rbx = v15830;

    // 0x140c77de3: mov rax, qword ptr [rbp - 0x128]
    rax = v9536;

    // 0x140c77dfb: or rbx, rax
    rbx = v15855;

    // 0x140c77dfe: mov rax, qword ptr [rbp - 0x288]
    rax = v9602;

    // 0x140c77e16: or rbx, rax
    rbx = v15880;

    // 0x140c77e19: mov rax, qword ptr [rbp - 0x168]
    rax = v9718;

    // 0x140c77e31: or rbx, rax
    rbx = v15905;

    // 0x140c77e3e: mov r8, rbx
    r8 = v15921;

    // 0x140c77e41: xor r8, r10
    r8 = v15928;

    // 0x140c77e48: mov rcx, r8
    rcx = v15939;

    // 0x140c77e4f: mov rdi, r8
    rdi = v15939;

    // 0x140c77e63: mov r15, rbx
    r15 = v15921;

    // 0x140c77e66: xor r15, r9
    r15 = v15968;

    // 0x140c77e6d: mov rcx, r15
    rcx = v15979;

    // 0x140c77e74: mov r12, r15
    r12 = v15979;

    // 0x140c77e98: mov rcx, rsi
    rcx = v16023;

    // 0x140c77e9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15114;

    // 0x140c77e9f: sub rcx, rdx
    rcx = v16030;

    // 0x140c77ec1: add rax, rdx
    rax = v16032;

    // 0x140c77ec4: sub r14, rax
    r14 = v15540;

    // 0x140c77f08: mov rax, qword ptr [rbp - 0x130]
    rax = v5865;

    // 0x140c77f30: sub rcx, rsi
    rcx = v16121;

    // 0x140c77f4b: mov rax, qword ptr [rbp - 0x258]
    rax = v11625;

    // 0x140c77f5b: mov r10, qword ptr [rbp - 0x250]
    r10 = v11691;

    // 0x140c77f73: mov rax, qword ptr [rbp - 0xe0]
    rax = v11816;

    // 0x140c77f88: mov rax, qword ptr [rbp - 0x350]
    rax = v11878;

    // 0x140c77f9d: mov rax, qword ptr [rbp - 0x90]
    rax = v11994;

    // 0x140c77fb2: mov rax, qword ptr [rbp - 0x248]
    rax = v12056;

    // 0x140c77fc7: mov rax, qword ptr [rbp - 0x160]
    rax = v12172;

    // 0x140c77fee: or r10, rax
    r10 = v16463;

    // 0x140c78010: or r10, rax
    r10 = v16490;

    // 0x140c78013: mov rax, qword ptr [rbp - 0x3f0]
    rax = v12541;

    // 0x140c7802b: or r10, rax
    r10 = v16515;

    // 0x140c7802e: mov rax, qword ptr [rbp - 0x228]
    rax = v12648;

    // 0x140c78046: or r10, rax
    r10 = v16540;

    // 0x140c78049: mov rax, qword ptr [rbp - 0x3e8]
    rax = v12705;

    // 0x140c78061: or r10, rax
    r10 = v16565;

    // 0x140c78064: mov rax, qword ptr [rbp - 0xd0]
    rax = v12809;

    // 0x140c7807c: or r10, rax
    r10 = v16590;

    // 0x140c7807f: mov rax, qword ptr [rbp - 0x150]
    rax = v12873;

    // 0x140c78097: or r10, rax
    r10 = v16615;

    // 0x140c7809a: mov rax, qword ptr [rbp - 0x70]
    rax = v13008;

    // 0x140c780af: or r10, rax
    r10 = v16640;

    // 0x140c780bc: mov rdx, r10
    rdx = v16656;

    // 0x140c780bf: xor rdx, rax
    rdx = v16663;

    // 0x140c780c6: mov rcx, rdx
    rcx = v16674;

    // 0x140c780cd: mov r11, rdx
    r11 = v16674;

    // 0x140c780e1: mov r8, r10
    r8 = v16656;

    // 0x140c780e4: xor r8, rsi
    r8 = v16703;

    // 0x140c780eb: mov rcx, r8
    rcx = v16714;

    // 0x140c780f2: mov r9, r8
    r9 = v16714;

    // 0x140c78121: mov rax, qword ptr [rbp - 0x3d8]
    rax = v13145;

    // 0x140c78142: mov rax, qword ptr [rbp - 0x158]
    rax = v13316;

    // 0x140c78157: mov rax, qword ptr [rbp - 0x58]
    rax = v13364;

    // 0x140c78169: mov rax, qword ptr [rbp - 0xd8]
    rax = v13468;

    // 0x140c7817e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v13518;

    // 0x140c78193: mov rax, qword ptr [rbp - 0x60]
    rax = v13629;

    // 0x140c781b0: or r13, rax
    r13 = v16957;

    // 0x140c781cb: or r13, rax
    r13 = v16973;

    // 0x140c781ce: mov rax, qword ptr [rbp - 0x1d8]
    rax = v8145;

    // 0x140c781dc: or r13, rax
    r13 = v16998;

    // 0x140c781df: mov rax, qword ptr [rbp - 0x198]
    rax = v8294;

    // 0x140c781f7: or r13, rax
    r13 = v17021;

    // 0x140c781fa: mov rax, qword ptr [rbp - 0x1d0]
    rax = v8356;

    // 0x140c78208: or r13, rax
    r13 = v17046;

    // 0x140c7820b: mov rax, qword ptr [rbp - 0x78]
    rax = v8476;

    // 0x140c78220: or r13, rax
    r13 = v17069;

    // 0x140c78223: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8542;

    // 0x140c78231: or r13, rax
    r13 = v17094;

    // 0x140c78234: mov rax, qword ptr [rbp - 0xa8]
    rax = v8660;

    // 0x140c78242: or r13, rax
    r13 = v17117;

    // 0x140c7824f: mov r8, r13
    r8 = v17131;

    // 0x140c78252: xor r8, rsi
    r8 = v17138;

    // 0x140c78259: mov rcx, r8
    rcx = v17149;

    // 0x140c78260: mov rax, r8
    rax = v17149;

    // 0x140c78274: mov r14, r13
    r14 = v17131;

    // 0x140c78277: xor r14, r9
    r14 = v17178;

    // 0x140c7827e: mov rcx, r14
    rcx = v17189;

    // 0x140c78285: mov rdx, r14
    rdx = v17189;

    // 0x140c782b7: mov rsi, r13
    rsi = v17131;

    // 0x140c782c1: xor rsi, rax
    rsi = v17257;

    // 0x140c782c8: mov rcx, rsi
    rcx = v17272;

    // 0x140c782cf: mov r8, rsi
    r8 = v17272;

    // 0x140c782fa: mov rsi, r10
    rsi = v16656;

    // 0x140c78304: xor rsi, rax
    rsi = v17329;

    // 0x140c7830b: mov rcx, rsi
    rcx = v17344;

    // 0x140c78312: mov r8, rsi
    r8 = v17344;

    // 0x140c7834c: mov rsi, rbx
    rsi = v15921;

    // 0x140c78356: xor rsi, rax
    rsi = v17414;

    // 0x140c7835d: mov rcx, rsi
    rcx = v17429;

    // 0x140c78364: mov r8, rsi
    r8 = v17429;

    // 0x140c78375: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16147;

    // 0x140c78390: mov rax, qword ptr [rbp - 0x308]
    rax = v9897;

    // 0x140c783a0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9959;

    // 0x140c783bb: mov rcx, qword ptr [rbp - 0x358]
    rcx = v10075;

    // 0x140c783d6: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v10137;

    // 0x140c783f0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v10339;

    // 0x140c783fc: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v10401;

    // 0x140c78416: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10597;

    // 0x140c78422: mov rcx, r9
    rcx = v17373;

    // 0x140c78429: or rax, rcx
    rax = v17684;

    // 0x140c7844b: or rax, rcx
    rax = v17720;

    // 0x140c7844e: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v10983;

    // 0x140c7845c: or rax, rcx
    rax = v17736;

    // 0x140c7846c: mov rcx, qword ptr [rbp - 0x360]
    rcx = v11081;

    // 0x140c78477: or rax, rcx
    rax = v17768;

    // 0x140c7847a: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11152;

    // 0x140c78492: or rax, rcx
    rax = v17784;

    // 0x140c784a2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11286;

    // 0x140c784ad: or rax, rcx
    rax = v17818;

    // 0x140c784b0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11284;

    // 0x140c784be: or rax, rcx
    rax = v17834;

    // 0x140c784ce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11481;

    // 0x140c784d9: or rax, rcx
    rax = v17866;

    // 0x140c784e6: mov r14, rax
    r14 = v17873;

    // 0x140c784e9: xor r14, r9
    r14 = v17880;

    // 0x140c784f0: mov rcx, r14
    rcx = v17891;

    // 0x140c784f7: mov r8, r14
    r8 = v17891;

    // 0x140c7850b: mov r12, rax
    r12 = v17873;

    // 0x140c7850e: xor r12, r15
    r12 = v17920;

    // 0x140c78515: mov rcx, r12
    rcx = v17931;

    // 0x140c7851c: mov rsi, r12
    rsi = v17931;

    // 0x140c78559: xor rbx, r8
    rbx = v17999;

    // 0x140c78560: mov rcx, rbx
    rcx = v18014;

    // 0x140c78567: mov r9, rbx
    r9 = v18014;

    // 0x140c78595: xor r13, r8
    r13 = v18071;

    // 0x140c7859c: mov rcx, r13
    rcx = v18082;

    // 0x140c785a3: mov r9, r13
    r9 = v18082;

    // 0x140c785d9: xor r10, rdx
    r10 = v18139;

    // 0x140c785e0: mov rcx, r10
    rcx = v18154;

    // 0x140c785e7: mov rdi, r10
    rdi = v18154;

    // 0x140c78612: mov rdi, rax
    rdi = v17873;

    // 0x140c78620: xor rdi, rdx
    rdi = v18211;

    // 0x140c78627: mov rcx, rdi
    rcx = v18228;

    // 0x140c7862e: mov r8, rdi
    r8 = v18228;

    // 0x140c78664: xor rax, rdx
    rax = v18285;

    // 0x140c7866b: mov rcx, rax
    rcx = v18300;

    // 0x140c78672: mov rdi, rax
    rdi = v18300;

    // 0x140c786f7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x140c786fb: mov rdx, rsi
    rdx = v18485;

    // 0x140c786fe: xor rdx, r10
    rdx = v18483;

    // 0x140c78705: mov rcx, rdx
    rcx = v18496;

    // 0x140c7870c: mov r15, rdx
    r15 = v18496;

    // 0x140c78720: mov r8, rsi
    r8 = v18485;

    // 0x140c78723: mov r11, rsi
    r11 = v18485;

    // 0x140c78726: xor r8, rdi
    r8 = v18525;

    // 0x140c7872d: mov rcx, r8
    rcx = v18538;

    // 0x140c78734: mov rsi, r8
    rsi = v18538;

    // 0x140c78749: mov rax, qword ptr [rbp - 0x80]
    rax = v16239;

    // 0x140c78751: mov r14, qword ptr [rbp - 0x38]
    r14 = v15060;

    // 0x140c78755: mov r13, qword ptr [rbp - 0x48]
    r13 = v16074;

    // 0x140c78759: sub r14, r13
    r14 = v18591;

    // 0x140c78760: mov r12, qword ptr [rbp - 0xc8]
    r12 = v16224;

    // 0x140c7876b: sub r14, r12
    r14 = v18595;

    // 0x140c7876e: sub r14, rax
    r14 = v18627;

    // 0x140c78771: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3220;

    // 0x140c78778: mov r9, qword ptr [rbp - 0x18]
    r9 = v18470;

    // 0x140c78792: or r9, rbx
    r9 = v18647;

    // 0x140c787ad: mov rcx, r13
    rcx = v18593;

    // 0x140c787b0: add rcx, r12
    rcx = v18614;

    // 0x140c787ba: sub rcx, r14
    rcx = v18738;

    // 0x140c787bd: sub rcx, rax
    rcx = v18746;

    // 0x140c787ca: add r9, rcx
    r9 = v18762;

    // 0x140c787db: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2818;

    // 0x140c787e4: mov r8, qword ptr [rbp - 0x100]
    r8 = v3259;

    // 0x140c78824: mov rdx, r11
    rdx = v18529;

    // 0x140c78827: xor rdx, rax
    rdx = v18868;

    // 0x140c7882e: mov rcx, rdx
    rcx = v18879;

    // 0x140c78835: mov rsi, rdx
    rsi = v18879;

    // 0x140c78874: mov rdx, r11
    rdx = v18529;

    // 0x140c78877: mov r13, r11
    r13 = v18529;

    // 0x140c7887a: xor rdx, rax
    rdx = v18966;

    // 0x140c78881: mov rcx, rdx
    rcx = v18979;

    // 0x140c78888: mov rsi, rdx
    rsi = v18979;

    // 0x140c788be: xor r13, rax
    r13 = v19052;

    // 0x140c788c5: mov rcx, r13
    rcx = v19061;

    // 0x140c788cc: mov r11, r13
    r11 = v19061;

    // 0x140c788de: mov rax, qword ptr [rbp - 8]
    rax = v4162;

    // 0x140c788ed: mov r10, qword ptr [rbp - 0x148]
    r10 = v11284;

    // 0x140c788ff: mov rax, qword ptr [rbp - 0x120]
    rax = v11481;

    // 0x140c78926: mov r9, r10
    r9 = v19182;

    // 0x140c78929: xor r9, rax
    r9 = v19189;

    // 0x140c78937: mov rcx, r9
    rcx = v19200;

    // 0x140c7894f: mov r12, r10
    r12 = v19182;

    // 0x140c78952: xor r12, rax
    r12 = v19238;

    // 0x140c78959: mov rcx, r12
    rcx = v19249;

    // 0x140c78960: mov rdx, r12
    rdx = v19249;

    // 0x140c78974: mov r8, r10
    r8 = v19182;

    // 0x140c78977: xor r8, rax
    r8 = v19278;

    // 0x140c7897e: mov rcx, r8
    rcx = v19289;

    // 0x140c78985: mov rdi, r8
    rdi = v19289;

    // 0x140c78999: xor r10, rax
    r10 = v19318;

    // 0x140c789a0: mov rcx, r10
    rcx = v19327;

    // 0x140c789a7: mov rsi, r10
    rsi = v19327;

    // 0x140c789bf: mov rbx, rcx
    rbx = v19365;

    // 0x140c789d6: sub r11, qword ptr [rbp - 0x48]
    r11 = v19387;

    // 0x140c789da: sub r11, r14
    r11 = v19394;

    // 0x140c789dd: mov r15, qword ptr [rbp - 0x80]
    r15 = v18587;

    // 0x140c789e1: sub r11, r15
    r11 = v19402;

    // 0x140c789e4: mov r13, qword ptr [rbp - 0x258]
    r13 = v18818;

    // 0x140c789eb: sub r11, r13
    r11 = v19412;

    // 0x140c789fb: mov r11, qword ptr [rbp - 0xc8]
    r11 = v16224;

    // 0x140c78a02: add r11, qword ptr [rbp - 0x338]
    r11 = v3508;

    // 0x140c78a09: add r11, r15
    r11 = v19442;

    // 0x140c78a0c: add r11, r14
    r11 = v19450;

    // 0x140c78a0f: add r11, r13
    r11 = v19458;

    // 0x140c78a12: mov r14, r11
    r14 = v19466;

    // 0x140c78a2d: add r11, rcx
    r11 = v19478;

    // 0x140c78a34: mov r11, qword ptr [rbp - 0x270]
    r11 = v15160;

    // 0x140c78a42: mov rcx, qword ptr [rbp - 0x238]
    rcx = v5973;

    // 0x140c78a50: or rcx, qword ptr [rbp - 0x420]
    rcx = v19531;

    // 0x140c78a5e: or rcx, r11
    rcx = v19545;

    // 0x140c78a65: or rcx, qword ptr [rbp - 0x40]
    rcx = v19559;

    // 0x140c78a69: mov r11, qword ptr [rbp - 0x430]
    r11 = v3376;

    // 0x140c78a70: imul r11, rcx
    r11 = v19573;

    // 0x140c78a7b: mov r14, qword ptr [rbp - 0xf0]
    r14 = v14840;

    // 0x140c78a82: sub r14, r11
    r14 = t10;

    // 0x140c78a85: add r11, qword ptr [rbp - 0x2c8]
    r11 = t11;

    // 0x140c78a8c: mov r15, r11
    r15 = v19600;

    // 0x140c78a99: add r11, r15
    r11 = t12;

    // 0x140c78a9c: or rbx, qword ptr [rbp - 0x50]
    rbx = v18800;

    // 0x140c78aab: add r11, r14
    r11 = v19612;

    // 0x140c78ab5: mov r11, qword ptr [rbp - 0x440]
    r11 = v3417;

    // 0x140c78abc: add r11, qword ptr [rbp - 0x428]
    r11 = t13;

    // 0x140c78ac3: mov r14, qword ptr [rbp - 0x2c0]
    r14 = v3438;

    // 0x140c78aca: imul r14, rcx
    r14 = v19671;

    // 0x140c78ace: sub r11, r14
    r11 = t14;

    // 0x140c78ad1: add r14, qword ptr [rbp - 0x2d0]
    r14 = t15;

    // 0x140c78ae2: add rcx, r14
    rcx = t16;

    // 0x140c78ae9: add rcx, r11
    rcx = v19695;

    // 0x140c78af0: mov rcx, qword ptr [rbp - 0x328]
    rcx = v3521;

    // 0x140c78af7: mov r11, qword ptr [rbp - 0x438]
    r11 = v3534;

    // 0x140c78afe: sub rcx, r11
    rcx = t17;

    // 0x140c78b05: add rcx, r11
    rcx = v19728;

    // 0x140c78b19: mov r11, qword ptr [rbp - 0x68]
    r11 = v2805;

    // 0x140c78b1d: mov rbx, r11
    rbx = v19763;

    // 0x140c78b2e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19107;

    // 0x140c78b36: add rcx, rbx
    rcx = v19767;

    // 0x140c78b3d: mov r13, qword ptr [rbp - 0x88]
    r13 = v3220;

    // 0x140c78b48: mov rax, qword ptr [rbp - 8]
    rax = v19120;

    // 0x140c78b50: mov rcx, rbx
    rcx = v19767;

    // 0x140c78b53: mov r15, rbx
    r15 = v19767;

    // 0x140c78b56: sub rcx, r13
    rcx = v19810;

    // 0x140c78b59: add rcx, rax
    rcx = v19806;

    // 0x140c78b64: add rcx, r13
    rcx = v19800;

    // 0x140c78b67: mov rbx, rcx
    rbx = v19834;

    // 0x140c78bc1: or rdx, rcx
    rdx = v19879;

    // 0x140c78bf0: add r11, rbx
    r11 = v19842;

    // 0x140c78bfa: sub r15, rbx
    r15 = v19812;

    // 0x140c78c04: or rcx, rdx
    rcx = v19915;

    // 0x140c78c0b: mov rax, qword ptr [rbp - 0x168]
    rax = v9718;

    // 0x140c78c22: mov rsi, qword ptr [rbp - 0x408]
    rsi = v11000;

    // 0x140c78c4b: mov rax, rsi
    rax = v20073;

    // 0x140c78c4e: xor rax, rbx
    rax = v20080;

    // 0x140c78c55: mov rcx, rax
    rcx = v20091;

    // 0x140c78c5c: mov rdi, rax
    rdi = v20091;

    // 0x140c78c70: mov rdx, rsi
    rdx = v20073;

    // 0x140c78c73: xor rdx, r9
    rdx = v20120;

    // 0x140c78c7a: mov rcx, rdx
    rcx = v20131;

    // 0x140c78c81: mov r8, rdx
    r8 = v20131;

    // 0x140c78c95: mov r11, rsi
    r11 = v20073;

    // 0x140c78c98: xor r11, r10
    r11 = v20160;

    // 0x140c78c9f: mov rcx, r11
    rcx = v20171;

    // 0x140c78ca6: mov r14, r11
    r14 = v20171;

    // 0x140c78cba: xor rsi, r15
    rsi = v20200;

    // 0x140c78cc1: mov rcx, rsi
    rcx = v20209;

    // 0x140c78cc8: mov r12, rsi
    r12 = v20209;

    // 0x140c78d07: or rcx, rax
    rcx = v20269;

    // 0x140c78d21: or rax, rcx
    rax = v20303;

    // 0x140c78d27: mov rax, qword ptr [rbp - 0x1a8]
    rax = v7171;

    // 0x140c78d3e: mov rsi, qword ptr [rbp - 0x118]
    rsi = v17511;

    // 0x140c78d61: mov r8, rsi
    r8 = v20402;

    // 0x140c78d64: xor r8, rdi
    r8 = v20409;

    // 0x140c78d6b: mov rcx, r8
    rcx = v20420;

    // 0x140c78d72: mov rax, r8
    rax = v20420;

    // 0x140c78d79: shr rax, cl
    rax = v20435;

    // 0x140c78d86: mov r10, rsi
    r10 = v20402;

    // 0x140c78d89: xor r10, r9
    r10 = v20449;

    // 0x140c78d90: mov rcx, r10
    rcx = v20460;

    // 0x140c78d97: mov rdx, r10
    rdx = v20460;

    // 0x140c78dab: mov r11, rsi
    r11 = v20402;

    // 0x140c78dae: xor r11, r14
    r11 = v20489;

    // 0x140c78db5: mov rcx, r11
    rcx = v20500;

    // 0x140c78dbc: mov r15, r11
    r15 = v20500;

    // 0x140c78dd0: xor rsi, r12
    rsi = v20529;

    // 0x140c78dd7: mov rcx, rsi
    rcx = v20538;

    // 0x140c78dde: mov r13, rsi
    r13 = v20538;

    // 0x140c78e25: or rdx, rcx
    rdx = v20618;

    // 0x140c78e3f: or rax, rdx
    rax = v20652;

    // 0x140c78e46: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8294;

    // 0x140c78e53: mov rax, qword ptr [rbp - 0x350]
    rax = v11878;

    // 0x140c78e69: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11994;

    // 0x140c78e8d: mov r9, rax
    r9 = v20768;

    // 0x140c78e90: xor r9, r12
    r9 = v20775;

    // 0x140c78e97: mov rcx, r9
    rcx = v20786;

    // 0x140c78e9e: mov rdi, r9
    rdi = v20786;

    // 0x140c78eb2: mov rbx, rax
    rbx = v20768;

    // 0x140c78eb5: xor rbx, r10
    rbx = v20815;

    // 0x140c78ebc: mov rcx, rbx
    rcx = v20826;

    // 0x140c78ec3: mov rdx, rbx
    rdx = v20826;

    // 0x140c78ed7: mov r11, rax
    r11 = v20768;

    // 0x140c78eda: xor r11, r13
    r11 = v20855;

    // 0x140c78ee1: mov rcx, r11
    rcx = v20866;

    // 0x140c78ee8: mov r14, r11
    r14 = v20866;

    // 0x140c78f04: xor rax, r8
    rax = v20910;

    // 0x140c78f0b: mov rcx, rax
    rcx = v20919;

    // 0x140c78f12: mov r15, rax
    r15 = v20919;

    // 0x140c78f51: or rdx, rcx
    rdx = v20979;

    // 0x140c78f6b: or rcx, rdx
    rcx = v21013;

    // 0x140c78f77: mov rax, qword ptr [rbp - 0x180]
    rax = v10339;

    // 0x140c78f84: mov r13, qword ptr [rbp - 0x150]
    r13 = v12873;

    // 0x140c78f9c: mov rax, qword ptr [rbp - 0x70]
    rax = v13008;

    // 0x140c78fc0: mov rdi, r13
    rdi = v21143;

    // 0x140c78fc3: xor rdi, rsi
    rdi = v21150;

    // 0x140c78fca: mov rcx, rdi
    rcx = v21161;

    // 0x140c78fd1: mov rax, rdi
    rax = v21161;

    // 0x140c78fe5: mov rdx, r13
    rdx = v21143;

    // 0x140c78fe8: xor rdx, r8
    rdx = v21190;

    // 0x140c78fef: mov rcx, rdx
    rcx = v21201;

    // 0x140c78ff6: mov r9, rdx
    r9 = v21201;

    // 0x140c7900a: mov r11, r13
    r11 = v21143;

    // 0x140c7900d: xor r11, r10
    r11 = v21230;

    // 0x140c79014: mov rcx, r11
    rcx = v21241;

    // 0x140c7901b: mov r14, r11
    r14 = v21241;

    // 0x140c7902f: xor r13, r15
    r13 = v21270;

    // 0x140c79036: mov rcx, r13
    rcx = v21279;

    // 0x140c7903d: mov r12, r13
    r12 = v21279;

    // 0x140c79044: shr r12, cl
    r12 = v21294;

    // 0x140c7907c: or rdx, rcx
    rdx = v21339;

    // 0x140c79096: or rax, rdx
    rax = v21373;

    // 0x140c790a4: mov rax, qword ptr [rbp - 0x160]
    rax = v12172;

    // 0x140c790bb: mov r12, qword ptr [rbp - 0x410]
    r12 = v9238;

    // 0x140c790e6: mov rdi, r12
    rdi = v21488;

    // 0x140c790e9: xor rdi, rax
    rdi = v21495;

    // 0x140c790f0: mov rcx, rdi
    rcx = v21506;

    // 0x140c790f7: mov r8, rdi
    r8 = v21506;

    // 0x140c7910b: mov rdx, r12
    rdx = v21488;

    // 0x140c7910e: xor rdx, r13
    rdx = v21535;

    // 0x140c79115: mov rcx, rdx
    rcx = v21546;

    // 0x140c7911c: mov r9, rdx
    r9 = v21546;

    // 0x140c79130: mov r11, r12
    r11 = v21488;

    // 0x140c79133: xor r11, r10
    r11 = v21575;

    // 0x140c7913a: mov rcx, r11
    rcx = v21586;

    // 0x140c79141: mov rbx, r11
    rbx = v21586;

    // 0x140c79155: xor r12, r14
    r12 = v21615;

    // 0x140c7915c: mov rcx, r12
    rcx = v21624;

    // 0x140c79163: mov r15, r12
    r15 = v21624;

    // 0x140c791a2: or rcx, rax
    rcx = v21684;

    // 0x140c791bc: or rax, rcx
    rax = v21718;

    // 0x140c791c3: mov rax, qword ptr [rbp - 0x190]
    rax = v10597;

    // 0x140c791d0: mov r11, qword ptr [rbp - 0x290]
    r11 = v16450;

    // 0x140c791e8: mov rax, qword ptr [rbp - 0x288]
    rax = v16477;

    // 0x140c7920f: mov rdi, r11
    rdi = v21836;

    // 0x140c79212: xor rdi, rax
    rdi = v21843;

    // 0x140c79219: mov rcx, rdi
    rcx = v21854;

    // 0x140c79220: mov r8, rdi
    r8 = v21854;

    // 0x140c79234: mov r14, r11
    r14 = v21836;

    // 0x140c79237: xor r14, r10
    r14 = v21883;

    // 0x140c7923e: mov rcx, r14
    rcx = v21894;

    // 0x140c79245: mov r9, r14
    r9 = v21894;

    // 0x140c79259: mov rbx, r11
    rbx = v21836;

    // 0x140c7925c: xor rbx, rdx
    rbx = v21923;

    // 0x140c79263: mov rcx, rbx
    rcx = v21934;

    // 0x140c7926a: mov r15, rbx
    r15 = v21934;

    // 0x140c7927e: xor r11, r12
    r11 = v21963;

    // 0x140c79285: mov rcx, r11
    rcx = v21972;

    // 0x140c7928c: mov r13, r11
    r13 = v21972;

    // 0x140c792d7: or rcx, rax
    rcx = v22052;

    // 0x140c792f1: or rax, rcx
    rax = v22086;

    // 0x140c792f7: mov rax, qword ptr [rbp - 0x158]
    rax = v13316;

    // 0x140c79304: mov rsi, qword ptr [rbp - 0x188]
    rsi = v11152;

    // 0x140c7931a: mov rax, qword ptr [rbp - 0x98]
    rax = v11286;

    // 0x140c7933e: mov r8, rsi
    r8 = v22202;

    // 0x140c79341: xor r8, r11
    r8 = v22209;

    // 0x140c79348: mov rcx, r8
    rcx = v22220;

    // 0x140c7934f: mov rax, r8
    rax = v22220;

    // 0x140c79363: mov rdx, rsi
    rdx = v22202;

    // 0x140c79366: xor rdx, r9
    rdx = v22249;

    // 0x140c7936d: mov rcx, rdx
    rcx = v22260;

    // 0x140c79374: mov r10, rdx
    r10 = v22260;

    // 0x140c79388: mov r14, rsi
    r14 = v22202;

    // 0x140c7938b: xor r14, rdi
    r14 = v22289;

    // 0x140c79392: mov rcx, r14
    rcx = v22300;

    // 0x140c79399: mov r15, r14
    r15 = v22300;

    // 0x140c793ad: xor rsi, r12
    rsi = v22329;

    // 0x140c793b4: mov rcx, rsi
    rcx = v22338;

    // 0x140c793bb: mov r13, rsi
    r13 = v22338;

    // 0x140c793fa: or rdx, rcx
    rdx = v22398;

    // 0x140c79417: or rax, rdx
    rax = v22432;

    // 0x140c7941e: mov rax, qword ptr [rbp - 0xd0]
    rax = v12809;

    // 0x140c7942b: mov r11, qword ptr [rbp - 0x280]
    r11 = v17373;

    // 0x140c79443: mov rax, qword ptr [rbp - 0x278]
    rax = v17707;

    // 0x140c7946a: mov r8, r11
    r8 = v22555;

    // 0x140c7946d: xor r8, r9
    r8 = v22562;

    // 0x140c79474: mov rcx, r8
    rcx = v22573;

    // 0x140c7947b: mov r10, r8
    r10 = v22573;

    // 0x140c7948f: mov r12, r11
    r12 = v22555;

    // 0x140c79492: xor r12, rsi
    r12 = v22602;

    // 0x140c79499: mov rcx, r12
    rcx = v22613;

    // 0x140c794a0: mov r14, r12
    r14 = v22613;

    // 0x140c794b4: mov rdx, r11
    rdx = v22555;

    // 0x140c794b7: xor rdx, rdi
    rdx = v22642;

    // 0x140c794be: mov rcx, rdx
    rcx = v22653;

    // 0x140c794c5: mov rax, rdx
    rax = v22653;

    // 0x140c794e0: xor r11, rbx
    r11 = v22696;

    // 0x140c794e7: mov rcx, r11
    rcx = v22705;

    // 0x140c794ee: mov r13, r11
    r13 = v22705;

    // 0x140c79531: or rdx, rcx
    rdx = v22772;

    // 0x140c7954d: or rax, rdx
    rax = v22806;

    // 0x140c79553: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7552;

    // 0x140c79560: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7245;

    // 0x140c79576: mov rax, qword ptr [rbp - 0xb0]
    rax = v7363;

    // 0x140c7959a: mov r10, rsi
    r10 = v22929;

    // 0x140c7959d: xor r10, rax
    r10 = v22936;

    // 0x140c795a4: mov rcx, r10
    rcx = v22947;

    // 0x140c795ab: mov rdi, r10
    rdi = v22947;

    // 0x140c795bf: mov r14, rsi
    r14 = v22929;

    // 0x140c795c2: xor r14, r13
    r14 = v22976;

    // 0x140c795c9: mov rcx, r14
    rcx = v22987;

    // 0x140c795d0: mov rdx, r14
    rdx = v22987;

    // 0x140c795e4: mov r11, rsi
    r11 = v22929;

    // 0x140c795e7: xor r11, r8
    r11 = v23016;

    // 0x140c795ee: mov rcx, r11
    rcx = v23027;

    // 0x140c795f5: mov r9, r11
    r9 = v23027;

    // 0x140c795fc: shr r9, cl
    r9 = v23042;

    // 0x140c79609: xor rsi, r12
    rsi = v23056;

    // 0x140c79610: mov rcx, rsi
    rcx = v23065;

    // 0x140c79617: mov rax, rsi
    rax = v23065;

    // 0x140c7966c: or rdx, rcx
    rdx = v23150;

    // 0x140c79688: or rcx, rdx
    rcx = v23184;

    // 0x140c7968f: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v9411;

    // 0x140c7969f: mov rax, qword ptr [rbp - 0x128]
    rax = v9536;

    // 0x140c796c3: mov r10, rdi
    r10 = v23278;

    // 0x140c796c6: xor r10, r13
    r10 = v23285;

    // 0x140c796cd: mov rcx, r10
    rcx = v23296;

    // 0x140c796d4: mov rax, r10
    rax = v23296;

    // 0x140c796e8: mov rbx, rdi
    rbx = v23278;

    // 0x140c796eb: xor rbx, r12
    rbx = v23325;

    // 0x140c796f2: mov rcx, rbx
    rcx = v23336;

    // 0x140c796f9: mov r14, rbx
    r14 = v23336;

    // 0x140c79700: shr r14, cl
    r14 = v23351;

    // 0x140c7970d: mov r8, rdi
    r8 = v23278;

    // 0x140c79710: xor r8, rdx
    r8 = v23365;

    // 0x140c79717: mov rcx, r8
    rcx = v23376;

    // 0x140c7971e: mov r9, r8
    r9 = v23376;

    // 0x140c79732: xor rdi, r11
    rdi = v23405;

    // 0x140c79739: mov rcx, rdi
    rcx = v23414;

    // 0x140c79740: mov r15, rdi
    r15 = v23414;

    // 0x140c7977f: or rdx, rcx
    rdx = v23474;

    // 0x140c797a4: or rax, rdx
    rax = v23508;

    // 0x140c797aa: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v8542;

    // 0x140c797ba: mov rax, qword ptr [rbp - 0xa8]
    rax = v8660;

    // 0x140c797de: mov r14, rsi
    r14 = v23616;

    // 0x140c797e1: xor r14, r10
    r14 = v23623;

    // 0x140c797e8: mov rcx, r14
    rcx = v23634;

    // 0x140c797ef: mov rax, r14
    rax = v23634;

    // 0x140c79803: mov r12, rsi
    r12 = v23616;

    // 0x140c79806: xor r12, r15
    r12 = v23663;

    // 0x140c7980d: mov rcx, r12
    rcx = v23674;

    // 0x140c79814: mov rdx, r12
    rdx = v23674;

    // 0x140c79828: mov r8, rsi
    r8 = v23616;

    // 0x140c7982b: xor r8, rdi
    r8 = v23703;

    // 0x140c79832: mov rcx, r8
    rcx = v23714;

    // 0x140c79839: mov r9, r8
    r9 = v23714;

    // 0x140c7984d: xor rsi, r11
    rsi = v23743;

    // 0x140c79854: mov rcx, rsi
    rcx = v23752;

    // 0x140c7985b: mov r13, rsi
    r13 = v23752;

    // 0x140c798a3: or rdx, rcx
    rdx = v23826;

    // 0x140c798bf: or rax, rdx
    rax = v23860;

    // 0x140c798c6: mov rax, qword ptr [rbp - 0xd8]
    rax = v13468;

    // 0x140c798e0: mov rdx, qword ptr [rbp - 0x418]
    rdx = v12556;

    // 0x140c79907: mov r10, rdx
    r10 = v23968;

    // 0x140c7990a: xor r10, rax
    r10 = v23975;

    // 0x140c79911: mov rcx, r10
    rcx = v23986;

    // 0x140c79918: mov r14, r10
    r14 = v23986;

    // 0x140c7992c: mov rax, rdx
    rax = v23968;

    // 0x140c7992f: xor rax, r12
    rax = v24015;

    // 0x140c79936: mov rcx, rax
    rcx = v24026;

    // 0x140c7993d: mov r15, rax
    r15 = v24026;

    // 0x140c79951: mov r8, rdx
    r8 = v23968;

    // 0x140c79954: xor r8, rsi
    r8 = v24055;

    // 0x140c7995b: mov rcx, r8
    rcx = v24066;

    // 0x140c79962: mov r9, r8
    r9 = v24066;

    // 0x140c79976: xor rdx, r11
    rdx = v24095;

    // 0x140c7997d: mov rcx, rdx
    rcx = v24104;

    // 0x140c79984: mov r13, rdx
    r13 = v24104;

    // 0x140c799d2: or rcx, rax
    rcx = v24180;

    // 0x140c799ee: or rax, rcx
    rax = v24214;

    // 0x140c799f4: mov rax, qword ptr [rbp - 0xe0]
    rax = v11816;

    // 0x140c79a01: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v8356;

    // 0x140c79a17: mov rax, qword ptr [rbp - 0x78]
    rax = v8476;

    // 0x140c79a38: mov r14, rsi
    r14 = v24337;

    // 0x140c79a3b: xor r14, rax
    r14 = v24344;

    // 0x140c79a42: mov rcx, r14
    rcx = v24355;

    // 0x140c79a49: mov r15, r14
    r15 = v24355;

    // 0x140c79a5d: mov rdx, rsi
    rdx = v24337;

    // 0x140c79a60: xor rdx, rax
    rdx = v24384;

    // 0x140c79a67: mov rcx, rdx
    rcx = v24395;

    // 0x140c79a6e: mov r12, rdx
    r12 = v24395;

    // 0x140c79a82: mov r8, rsi
    r8 = v24337;

    // 0x140c79a85: xor r8, r13
    r8 = v24424;

    // 0x140c79a8c: mov rcx, r8
    rcx = v24435;

    // 0x140c79a93: mov r9, r8
    r9 = v24435;

    // 0x140c79aa7: xor rsi, r10
    rsi = v24464;

    // 0x140c79aae: mov rcx, rsi
    rcx = v24473;

    // 0x140c79ab5: mov r11, rsi
    r11 = v24473;

    // 0x140c79b03: or rcx, rax
    rcx = v24549;

    // 0x140c79b20: or rax, rcx
    rax = v24583;

    // 0x140c79b27: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v13518;

    // 0x140c79b37: mov rax, qword ptr [rbp - 0x60]
    rax = v13629;

    // 0x140c79b58: mov r14, rsi
    r14 = v24677;

    // 0x140c79b5b: xor r14, rax
    r14 = v24684;

    // 0x140c79b62: mov rcx, r14
    rcx = v24695;

    // 0x140c79b69: mov r15, r14
    r15 = v24695;

    // 0x140c79b7d: mov rdx, rsi
    rdx = v24677;

    // 0x140c79b80: xor rdx, rax
    rdx = v24724;

    // 0x140c79b87: mov rcx, rdx
    rcx = v24735;

    // 0x140c79b8e: mov r12, rdx
    r12 = v24735;

    // 0x140c79ba2: mov r8, rsi
    r8 = v24677;

    // 0x140c79ba5: xor r8, rdi
    r8 = v24764;

    // 0x140c79bac: mov rcx, r8
    rcx = v24775;

    // 0x140c79bb3: mov r9, r8
    r9 = v24775;

    // 0x140c79bba: shr r9, cl
    r9 = v24790;

    // 0x140c79bc7: xor rsi, r11
    rsi = v24804;

    // 0x140c79bce: mov rcx, rsi
    rcx = v24813;

    // 0x140c79bd5: mov r13, rsi
    r13 = v24813;

    // 0x140c79c25: or rcx, rax
    rcx = v24889;

    // 0x140c79c41: or rdx, rcx
    rdx = v24923;

    // 0x140c79c48: mov rax, qword ptr [rbp - 0x2a0]
    rax = v15715;

    // 0x140c79c5f: mov rcx, qword ptr [rbp - 0x298]
    rcx = v15742;

    // 0x140c79c7c: mov r15, rax
    r15 = v25017;

    // 0x140c79c7f: xor r15, rcx
    r15 = v25024;

    // 0x140c79c86: mov rcx, r15
    rcx = v25035;

    // 0x140c79c8d: mov rbx, r15
    rbx = v25035;

    // 0x140c79ca1: mov rdx, rax
    rdx = v25017;

    // 0x140c79ca4: xor rdx, r14
    rdx = v25064;

    // 0x140c79cab: mov rcx, rdx
    rcx = v25075;

    // 0x140c79cb2: mov r12, rdx
    r12 = v25075;

    // 0x140c79cc6: mov r8, rax
    r8 = v25017;

    // 0x140c79cc9: xor r8, rsi
    r8 = v25104;

    // 0x140c79cd0: mov rcx, r8
    rcx = v25115;

    // 0x140c79cd7: mov r9, r8
    r9 = v25115;

    // 0x140c79ceb: xor rax, r11
    rax = v25144;

    // 0x140c79cf2: mov rcx, rax
    rcx = v25153;

    // 0x140c79cf9: mov r13, rax
    r13 = v25153;

    // 0x140c79d48: or rdx, rcx
    rdx = v25229;

    // 0x140c79d64: or rsi, rdx
    rsi = v25263;

    // 0x140c79d79: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v19985;

    // 0x140c79d80: lea rax, [rcx + rdx]
    rax = v25336;

    // 0x140c79d9a: add rcx, rdx
    rcx = v25353;

    // 0x140c79d9d: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v19966;

    // 0x140c79da4: add rdx, rax
    rdx = v25347;

    // 0x140c79da7: sub rcx, rax
    rcx = v25357;

    // 0x140c79daa: add rax, qword ptr [rbp - 0x88]
    rax = v19842;

    // 0x140c79db6: add rdx, rcx
    rdx = v25391;

    // 0x140c79db9: add rax, rcx
    rax = v25391;

    // 0x140c79dbc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19779;

    // 0x140c79dc0: sub rcx, rax
    rcx = v25411;

    // 0x140c79dc8: add rdx, rcx
    rdx = v25421;

    // 0x140c79dcb: mov rsi, rdx
    rsi = v25425;

    // 0x140c79dd1: sub rax, rcx
    rax = v25435;

    // 0x140c79de6: mov rcx, qword ptr [rbp - 0x140]
    rcx = v18667;

    // 0x140c79df1: add rdx, rax
    rdx = v25443;

    // 0x140c79df4: add rsi, rcx
    rsi = v25466;

    // 0x140c79df7: sub rdx, rcx
    rdx = v25470;

    // 0x140c79dfa: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v19620;

    // 0x140c79e05: add rdx, rsi
    rdx = v25478;

    // 0x140c79e19: mov rax, qword ptr [rbp - 0x218]
    rax = v3547;

    // 0x140c79e20: imul rdx, rax
    rdx = t18;

    // 0x140c79e28: add rdx, rax
    rdx = v25521;

    // 0x140c79e3c: mov rsi, qword ptr [rbp - 0x368]
    rsi = v3587;

    // 0x140c79e43: mov rcx, rsi
    rcx = v25552;

    // 0x140c79e50: mov rax, rsi
    rax = v25552;

    // 0x140c79e56: mov r11, rax
    r11 = v25560;

    // 0x140c79e5d: add rdx, rcx
    rdx = v25567;

    // 0x140c79e60: mov rcx, qword ptr [rbp - 0x370]
    rcx = v3574;

    // 0x140c79e67: mov rax, rcx
    rax = v25579;

    // 0x140c79e6e: add rax, rdx
    rax = v25571;

    // 0x140c79e71: mov rbx, rax
    rbx = v25587;

    // 0x140c79e88: mov rax, rsi
    rax = v25552;

    // 0x140c79e8e: mov r14, rax
    r14 = v25603;

    // 0x140c79e99: add rdx, rdi
    rdx = v25610;

    // 0x140c79ea0: add r9, rdx
    r9 = v25625;

    // 0x140c79ea3: mov rdx, qword ptr [rbp - 0x450]
    rdx = v5183;

    // 0x140c79eaa: add rdx, qword ptr [rbp - 0x458]
    rdx = v4799;

    // 0x140c79eb1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4334;

    // 0x140c79ec9: or rdx, rcx
    rdx = v25657;

    // 0x140c79ecc: mov rcx, rdx
    rcx = v25673;

    // 0x140c79ef5: mov rax, rdx
    rax = v25673;

    // 0x140c79efb: add rsi, rdx
    rsi = v25712;

    // 0x140c79f02: add rsi, rcx
    rsi = v25724;

    // 0x140c79f05: add rax, r14
    rax = v25608;

    // 0x140c79f08: mov rdx, rax
    rdx = v25736;

    // 0x140c79f28: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3016;

    // 0x140c79f52: mov rcx, rax
    rcx = v25827;

    // 0x140c79f5d: add r11, rax
    r11 = v25840;

    // 0x140c79f71: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5865;

    // 0x140c79f90: mov rdx, rax
    rdx = v25840;

    // 0x140c79fa2: sbb rdx, rcx
    rdx = v25944;

    // 0x140c79fac: sub r14, rax
    r14 = v25608;

    // 0x140c79fb6: sbb r9, rcx
    r9 = v25637;

    // 0x140c79fc0: mov rax, qword ptr [rbp - 0x120]
    rax = v11481;

    // 0x140c79fda: mov rsi, rax
    rsi = v26020;

    // 0x140c79fdd: xor rsi, rdx
    rsi = v26022;

    // 0x140c79fe4: mov rcx, rsi
    rcx = v26033;

    // 0x140c79feb: mov rdi, rsi
    rdi = v26033;

    // 0x140c79fff: mov rbx, rax
    rbx = v26020;

    // 0x140c7a002: xor rbx, r10
    rbx = v26062;

    // 0x140c7a009: mov rcx, rbx
    rcx = v26073;

    // 0x140c7a010: mov r11, rbx
    r11 = v26073;

    // 0x140c7a024: mov r8, rax
    r8 = v26020;

    // 0x140c7a027: xor r8, r12
    r8 = v26102;

    // 0x140c7a02e: mov rcx, r8
    rcx = v26113;

    // 0x140c7a035: mov r9, r8
    r9 = v26113;

    // 0x140c7a03c: shr r9, cl
    r9 = v26128;

    // 0x140c7a049: xor rax, r14
    rax = v26142;

    // 0x140c7a050: mov rcx, rax
    rcx = v26151;

    // 0x140c7a057: mov r15, rax
    r15 = v26151;

    // 0x140c7a096: or rdx, rcx
    rdx = v26211;

    // 0x140c7a0b0: or rax, rdx
    rax = v26245;

    // 0x140c7a0bd: mov r12, qword ptr [rbp - 0x2d0]
    r12 = v20032;

    // 0x140c7a0c4: mov rdi, r12
    rdi = v26288;

    // 0x140c7a0cb: xor rdi, rsi
    rdi = v26286;

    // 0x140c7a0d2: mov rcx, rdi
    rcx = v26301;

    // 0x140c7a0d9: mov rdx, rdi
    rdx = v26301;

    // 0x140c7a0ed: mov r11, r12
    r11 = v26288;

    // 0x140c7a0f0: xor r11, r10
    r11 = v26330;

    // 0x140c7a0f7: mov rcx, r11
    rcx = v26341;

    // 0x140c7a0fe: mov rbx, r11
    rbx = v26341;

    // 0x140c7a112: mov r9, r12
    r9 = v26288;

    // 0x140c7a115: xor r9, rax
    r9 = v26370;

    // 0x140c7a11c: mov rcx, r9
    rcx = v26381;

    // 0x140c7a123: mov r14, r9
    r14 = v26381;

    // 0x140c7a137: xor r12, r8
    r12 = v26410;

    // 0x140c7a13e: mov rcx, r12
    rcx = v26419;

    // 0x140c7a145: mov r15, r12
    r15 = v26419;

    // 0x140c7a184: or rax, rcx
    rax = v26479;

    // 0x140c7a1a3: or rcx, rax
    rcx = v26513;

    // 0x140c7a1aa: mov rax, qword ptr [rbp - 0x358]
    rax = v10075;

    // 0x140c7a1c4: mov rdx, rax
    rdx = v26588;

    // 0x140c7a1c7: xor rdx, rcx
    rdx = v26590;

    // 0x140c7a1ce: mov rcx, rdx
    rcx = v26601;

    // 0x140c7a1d5: mov r14, rdx
    r14 = v26601;

    // 0x140c7a1e9: mov r10, rax
    r10 = v26588;

    // 0x140c7a1ec: xor r10, r12
    r10 = v26630;

    // 0x140c7a1f3: mov rcx, r10
    rcx = v26641;

    // 0x140c7a1fa: mov r15, r10
    r15 = v26641;

    // 0x140c7a20e: mov rsi, rax
    rsi = v26588;

    // 0x140c7a211: xor rsi, r11
    rsi = v26670;

    // 0x140c7a218: mov rcx, rsi
    rcx = v26681;

    // 0x140c7a21f: mov r9, rsi
    r9 = v26681;

    // 0x140c7a233: xor rax, r8
    rax = v26710;

    // 0x140c7a23a: mov rcx, rax
    rcx = v26719;

    // 0x140c7a241: mov rbx, rax
    rbx = v26719;

    // 0x140c7a294: or rdx, rcx
    rdx = v26798;

    // 0x140c7a2b0: or rcx, rdx
    rcx = v26832;

    // 0x140c7a2b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11994;

    // 0x140c7a2d0: mov r14, rsi
    r14 = v26899;

    // 0x140c7a2d3: xor r14, rcx
    r14 = v26901;

    // 0x140c7a2da: mov rcx, r14
    rcx = v26912;

    // 0x140c7a2e1: mov r11, r14
    r11 = v26912;

    // 0x140c7a2e8: shr r11, cl
    r11 = v26927;

    // 0x140c7a2f5: mov r10, rsi
    r10 = v26899;

    // 0x140c7a2f8: xor r10, r15
    r10 = v26941;

    // 0x140c7a2ff: mov rcx, r10
    rcx = v26952;

    // 0x140c7a306: mov r12, r10
    r12 = v26952;

    // 0x140c7a31a: mov rdx, rsi
    rdx = v26899;

    // 0x140c7a31d: xor rdx, rbx
    rdx = v26981;

    // 0x140c7a324: mov rcx, rdx
    rcx = v26992;

    // 0x140c7a32b: mov r8, rdx
    r8 = v26992;

    // 0x140c7a33f: xor rsi, r9
    rsi = v27021;

    // 0x140c7a346: mov rcx, rsi
    rcx = v27030;

    // 0x140c7a34d: mov rdi, rsi
    rdi = v27030;

    // 0x140c7a3a8: or rcx, rax
    rcx = v27127;

    // 0x140c7a3c4: or rax, rcx
    rax = v27161;

    // 0x140c7a3cb: mov rax, qword ptr [rbp - 0x70]
    rax = v13008;

    // 0x140c7a3e3: mov r15, r11
    r15 = v27228;

    // 0x140c7a3e6: xor r15, rax
    r15 = v27230;

    // 0x140c7a3ed: mov rcx, r15
    rcx = v27241;

    // 0x140c7a3f4: mov rbx, r15
    rbx = v27241;

    // 0x140c7a408: mov r10, r11
    r10 = v27228;

    // 0x140c7a40b: xor r10, r12
    r10 = v27270;

    // 0x140c7a412: mov rcx, r10
    rcx = v27281;

    // 0x140c7a419: mov r13, r10
    r13 = v27281;

    // 0x140c7a42d: mov r8, r11
    r8 = v27228;

    // 0x140c7a430: xor r8, rax
    r8 = v27310;

    // 0x140c7a437: mov rcx, r8
    rcx = v27321;

    // 0x140c7a43e: mov r9, r8
    r9 = v27321;

    // 0x140c7a452: xor r11, r14
    r11 = v27350;

    // 0x140c7a459: mov rcx, r11
    rcx = v27359;

    // 0x140c7a460: mov rdi, r11
    rdi = v27359;

    // 0x140c7a46f: mov rdx, qword ptr [rbp - 8]
    rdx = v27075;

    // 0x140c7a4bd: or rax, rcx
    rax = v27458;

    // 0x140c7a4d9: or rcx, rax
    rcx = v27492;

    // 0x140c7a4ea: mov rdx, qword ptr [rbp - 0x160]
    rdx = v21447;

    // 0x140c7a4f1: mov r14, rdx
    r14 = v27544;

    // 0x140c7a4f4: xor r14, rbx
    r14 = v27542;

    // 0x140c7a4fb: mov rcx, r14
    rcx = v27555;

    // 0x140c7a502: mov r11, r14
    r11 = v27555;

    // 0x140c7a50c: mov r10, rdx
    r10 = v27544;

    // 0x140c7a519: xor r10, r13
    r10 = v27586;

    // 0x140c7a520: mov rcx, r10
    rcx = v27595;

    // 0x140c7a527: mov r15, r10
    r15 = v27595;

    // 0x140c7a53b: mov r8, rdx
    r8 = v27544;

    // 0x140c7a53e: xor r8, rax
    r8 = v27624;

    // 0x140c7a545: mov rcx, r8
    rcx = v27635;

    // 0x140c7a54c: mov r9, r8
    r9 = v27635;

    // 0x140c7a560: xor rdx, rdi
    rdx = v27664;

    // 0x140c7a567: mov rcx, rdx
    rcx = v27673;

    // 0x140c7a56e: mov r12, rdx
    r12 = v27673;

    // 0x140c7a5b7: or rax, rcx
    rax = v27765;

    // 0x140c7a5d3: or rcx, rax
    rcx = v27799;

    // 0x140c7a5e4: mov rdx, qword ptr [rbp - 0x448]
    rdx = v12635;

    // 0x140c7a5eb: mov rbx, rdx
    rbx = v27851;

    // 0x140c7a5ee: xor rbx, rax
    rbx = v27849;

    // 0x140c7a5f5: mov rcx, rbx
    rcx = v27862;

    // 0x140c7a5fc: mov r8, rbx
    r8 = v27862;

    // 0x140c7a610: mov r10, rdx
    r10 = v27851;

    // 0x140c7a613: xor r10, r14
    r10 = v27891;

    // 0x140c7a61a: mov rcx, r10
    rcx = v27902;

    // 0x140c7a621: mov r15, r10
    r15 = v27902;

    // 0x140c7a635: mov rax, rdx
    rax = v27851;

    // 0x140c7a638: xor rax, r12
    rax = v27931;

    // 0x140c7a63f: mov rcx, rax
    rcx = v27942;

    // 0x140c7a646: mov r13, rax
    r13 = v27942;

    // 0x140c7a65a: xor rdx, r9
    rdx = v27971;

    // 0x140c7a661: mov rcx, rdx
    rcx = v27980;

    // 0x140c7a668: mov rdi, rdx
    rdi = v27980;

    // 0x140c7a686: and r11, rcx
    r11 = v28024;

    // 0x140c7a6cf: or rax, rcx
    rax = v28086;

    // 0x140c7a6eb: or rcx, rax
    rcx = v28120;

    // 0x140c7a6f2: mov rax, qword ptr [rbp - 0x98]
    rax = v11286;

    // 0x140c7a70d: mov r14, r8
    r14 = v28187;

    // 0x140c7a710: xor r14, rbx
    r14 = v28189;

    // 0x140c7a717: mov rcx, r14
    rcx = v28200;

    // 0x140c7a71e: mov r11, r14
    r11 = v28200;

    // 0x140c7a732: mov r10, r8
    r10 = v28187;

    // 0x140c7a735: xor r10, r15
    r10 = v28229;

    // 0x140c7a73c: mov rcx, r10
    rcx = v28240;

    // 0x140c7a743: mov r12, r10
    r12 = v28240;

    // 0x140c7a757: mov r13, r8
    r13 = v28187;

    // 0x140c7a75a: xor r13, rax
    r13 = v28269;

    // 0x140c7a761: mov rcx, r13
    rcx = v28280;

    // 0x140c7a768: mov r9, r13
    r9 = v28280;

    // 0x140c7a77c: xor r8, rcx
    r8 = v28309;

    // 0x140c7a783: mov rcx, r8
    rcx = v28318;

    // 0x140c7a78a: mov rdi, r8
    rdi = v28318;

    // 0x140c7a7a4: mov rdx, qword ptr [rbp - 8]
    rdx = v28035;

    // 0x140c7a7a8: and rdx, rcx
    rdx = v28362;

    // 0x140c7a7e7: or rsi, rcx
    rsi = v28422;

    // 0x140c7a80d: or rcx, rsi
    rcx = v28456;

    // 0x140c7a81d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v22508;

    // 0x140c7a824: mov r8, r13
    r8 = v28510;

    // 0x140c7a827: xor r8, rcx
    r8 = v28508;

    // 0x140c7a82e: mov rcx, r8
    rcx = v28521;

    // 0x140c7a835: mov r11, r8
    r11 = v28521;

    // 0x140c7a849: mov r10, r13
    r10 = v28510;

    // 0x140c7a84c: xor r10, r14
    r10 = v28550;

    // 0x140c7a853: mov rcx, r10
    rcx = v28561;

    // 0x140c7a85a: mov rbx, r10
    rbx = v28561;

    // 0x140c7a86e: mov rdx, r13
    rdx = v28510;

    // 0x140c7a871: xor rdx, r15
    rdx = v28590;

    // 0x140c7a878: mov rcx, rdx
    rcx = v28601;

    // 0x140c7a87f: mov r12, rdx
    r12 = v28601;

    // 0x140c7a893: xor r13, r9
    r13 = v28630;

    // 0x140c7a89a: mov rcx, r13
    rcx = v28639;

    // 0x140c7a8a1: mov rdi, r13
    rdi = v28639;

    // 0x140c7a8bb: mov rsi, qword ptr [rbp - 8]
    rsi = v28373;

    // 0x140c7a8bf: and rsi, rcx
    rsi = v28683;

    // 0x140c7a908: or rcx, rax
    rcx = v28745;

    // 0x140c7a924: or rax, rcx
    rax = v28779;

    // 0x140c7a92a: mov r13, rdx
    r13 = v28827;

    // 0x140c7a93b: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v16810;

    // 0x140c7a942: mov rsi, r15
    rsi = v28844;

    // 0x140c7a945: xor rsi, rax
    rsi = v28842;

    // 0x140c7a94c: mov rcx, rsi
    rcx = v28855;

    // 0x140c7a953: mov r8, rsi
    r8 = v28855;

    // 0x140c7a967: mov rbx, r15
    rbx = v28844;

    // 0x140c7a96a: xor rbx, r10
    rbx = v28884;

    // 0x140c7a971: mov rcx, rbx
    rcx = v28895;

    // 0x140c7a978: mov r11, rbx
    r11 = v28895;

    // 0x140c7a98c: mov r9, r15
    r9 = v28844;

    // 0x140c7a98f: xor r9, rdx
    r9 = v28924;

    // 0x140c7a996: mov rcx, r9
    rcx = v28935;

    // 0x140c7a99d: mov r14, r9
    r14 = v28935;

    // 0x140c7a9b1: xor r15, r12
    r15 = v28964;

    // 0x140c7a9b8: mov rcx, r15
    rcx = v28973;

    // 0x140c7a9bf: mov rdi, r15
    rdi = v28973;

    // 0x140c7a9fe: or rcx, rax
    rcx = v29033;

    // 0x140c7aa22: or rdx, rcx
    rdx = v29067;

    // 0x140c7aa28: mov rax, qword ptr [rbp - 0x360]
    rax = v11081;

    // 0x140c7aa43: mov rax, r11
    rax = v29146;

    // 0x140c7aa46: xor rax, r8
    rax = v29148;

    // 0x140c7aa4d: mov rcx, rax
    rcx = v29159;

    // 0x140c7aa54: mov r14, rax
    r14 = v29159;

    // 0x140c7aa68: mov r12, r11
    r12 = v29146;

    // 0x140c7aa6b: xor r12, r10
    r12 = v29188;

    // 0x140c7aa72: mov rcx, r12
    rcx = v29199;

    // 0x140c7aa79: mov r15, r12
    r15 = v29199;

    // 0x140c7aa8d: mov r9, r11
    r9 = v29146;

    // 0x140c7aa90: xor r9, rdx
    r9 = v29228;

    // 0x140c7aa97: mov rcx, r9
    rcx = v29239;

    // 0x140c7aa9e: mov r13, r9
    r13 = v29239;

    // 0x140c7aab2: xor r11, rdi
    r11 = v29268;

    // 0x140c7aab9: mov rcx, r11
    rcx = v29277;

    // 0x140c7aac0: mov rsi, r11
    rsi = v29277;

    // 0x140c7aaff: or rcx, rax
    rcx = v29337;

    // 0x140c7ab1d: or rax, rcx
    rax = v29371;

    // 0x140c7ab2e: mov r11, qword ptr [rbp - 0x168]
    r11 = v20363;

    // 0x140c7ab35: mov r14, r11
    r14 = v29431;

    // 0x140c7ab38: xor r14, rax
    r14 = v29429;

    // 0x140c7ab3f: mov rcx, r14
    rcx = v29442;

    // 0x140c7ab46: mov r8, r14
    r8 = v29442;

    // 0x140c7ab5a: mov r15, r11
    r15 = v29431;

    // 0x140c7ab5d: xor r15, r10
    r15 = v29471;

    // 0x140c7ab64: mov rcx, r15
    rcx = v29482;

    // 0x140c7ab6b: mov r12, r15
    r12 = v29482;

    // 0x140c7ab75: mov rdx, r11
    rdx = v29431;

    // 0x140c7ab82: xor rdx, rcx
    rdx = v29513;

    // 0x140c7ab89: mov rcx, rdx
    rcx = v29522;

    // 0x140c7ab90: mov r9, rdx
    r9 = v29522;

    // 0x140c7aba4: xor r11, rdi
    r11 = v29551;

    // 0x140c7abab: mov rcx, r11
    rcx = v29560;

    // 0x140c7abb2: mov r13, r11
    r13 = v29560;

    // 0x140c7ac03: or rcx, rax
    rcx = v29637;

    // 0x140c7ac1f: or rax, rcx
    rax = v29673;

    // 0x140c7ac30: mov rdx, qword ptr [rbp - 0x198]
    rdx = v20721;

    // 0x140c7ac37: mov r11, rdx
    r11 = v29725;

    // 0x140c7ac3a: xor r11, rax
    r11 = v29723;

    // 0x140c7ac41: mov rcx, r11
    rcx = v29736;

    // 0x140c7ac48: mov rsi, r11
    rsi = v29736;

    // 0x140c7ac5c: mov r10, rdx
    r10 = v29725;

    // 0x140c7ac5f: xor r10, rax
    r10 = v29765;

    // 0x140c7ac66: mov rcx, r10
    rcx = v29776;

    // 0x140c7ac6d: mov r14, r10
    r14 = v29776;

    // 0x140c7ac81: mov r12, rdx
    r12 = v29725;

    // 0x140c7ac84: xor r12, r15
    r12 = v29805;

    // 0x140c7ac8b: mov rcx, r12
    rcx = v29816;

    // 0x140c7ac92: mov r9, r12
    r9 = v29816;

    // 0x140c7aca6: xor rdx, r8
    rdx = v29845;

    // 0x140c7acad: mov rcx, rdx
    rcx = v29854;

    // 0x140c7acb4: mov r13, rdx
    r13 = v29854;

    // 0x140c7ad17: or rcx, rax
    rcx = v29953;

    // 0x140c7ad33: or rax, rcx
    rax = v29987;

    // 0x140c7ad44: mov rdx, qword ptr [rbp - 0x180]
    rdx = v21096;

    // 0x140c7ad4b: mov r8, rdx
    r8 = v30039;

    // 0x140c7ad4e: xor r8, rax
    r8 = v30037;

    // 0x140c7ad55: mov rcx, r8
    rcx = v30050;

    // 0x140c7ad5c: mov r11, r8
    r11 = v30050;

    // 0x140c7ad70: mov r10, rdx
    r10 = v30039;

    // 0x140c7ad73: xor r10, r14
    r10 = v30079;

    // 0x140c7ad7a: mov rcx, r10
    rcx = v30090;

    // 0x140c7ad81: mov rbx, r10
    rbx = v30090;

    // 0x140c7ad95: mov r12, rdx
    r12 = v30039;

    // 0x140c7ad98: xor r12, r15
    r12 = v30119;

    // 0x140c7ad9f: mov rcx, r12
    rcx = v30130;

    // 0x140c7ada6: mov r9, r12
    r9 = v30130;

    // 0x140c7adad: shr r9, cl
    r9 = v30145;

    // 0x140c7adba: xor rdx, rdi
    rdx = v30159;

    // 0x140c7adc1: mov rcx, rdx
    rcx = v30168;

    // 0x140c7adc8: mov r13, rdx
    r13 = v30168;

    // 0x140c7add7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v29899;

    // 0x140c7ae25: or rcx, rax
    rcx = v30267;

    // 0x140c7ae41: or rax, rcx
    rax = v30301;

    // 0x140c7ae47: mov rax, qword ptr [rbp - 0x378]
    rax = v9325;

    // 0x140c7ae61: mov r11, rsi
    r11 = v30368;

    // 0x140c7ae64: xor r11, r8
    r11 = v30370;

    // 0x140c7ae6b: mov rcx, r11
    rcx = v30381;

    // 0x140c7ae72: mov rbx, r11
    rbx = v30381;

    // 0x140c7ae7c: mov r10, rsi
    r10 = v30368;

    // 0x140c7ae89: xor r10, rax
    r10 = v30412;

    // 0x140c7ae90: mov rcx, r10
    rcx = v30421;

    // 0x140c7ae97: mov r14, r10
    r14 = v30421;

    // 0x140c7aeab: mov r12, rsi
    r12 = v30368;

    // 0x140c7aeae: xor r12, r15
    r12 = v30450;

    // 0x140c7aeb5: mov rcx, r12
    rcx = v30461;

    // 0x140c7aebc: mov r9, r12
    r9 = v30461;

    // 0x140c7aed0: xor rsi, rdi
    rsi = v30490;

    // 0x140c7aed7: mov rcx, rsi
    rcx = v30499;

    // 0x140c7aede: mov r13, rsi
    r13 = v30499;

    // 0x140c7af27: or rcx, rax
    rcx = v30591;

    // 0x140c7af43: or rax, rcx
    rax = v30625;

    // 0x140c7af54: mov rdx, qword ptr [rbp - 0x190]
    rdx = v21789;

    // 0x140c7af5b: mov r8, rdx
    r8 = v30677;

    // 0x140c7af5e: xor r8, rax
    r8 = v30675;

    // 0x140c7af65: mov rcx, r8
    rcx = v30688;

    // 0x140c7af6c: mov r11, r8
    r11 = v30688;

    // 0x140c7af76: mov r10, rdx
    r10 = v30677;

    // 0x140c7af83: xor r10, r13
    r10 = v30719;

    // 0x140c7af8a: mov rcx, r10
    rcx = v30728;

    // 0x140c7af91: mov rbx, r10
    rbx = v30728;

    // 0x140c7afa5: mov r15, rdx
    r15 = v30677;

    // 0x140c7afa8: xor r15, r14
    r15 = v30757;

    // 0x140c7afaf: mov rcx, r15
    rcx = v30768;

    // 0x140c7afb6: mov r9, r15
    r9 = v30768;

    // 0x140c7afca: xor rdx, r12
    rdx = v30797;

    // 0x140c7afd1: mov rcx, rdx
    rcx = v30806;

    // 0x140c7afd8: mov rdi, rdx
    rdi = v30806;

    // 0x140c7aff6: and rcx, rax
    rcx = v30850;

    // 0x140c7b03f: or rcx, rax
    rcx = v30912;

    // 0x140c7b05b: or rax, rcx
    rax = v30946;

    // 0x140c7b06c: mov rdx, qword ptr [rbp - 0x188]
    rdx = v22155;

    // 0x140c7b073: mov r8, rdx
    r8 = v30998;

    // 0x140c7b076: xor r8, rax
    r8 = v30996;

    // 0x140c7b07d: mov rcx, r8
    rcx = v31009;

    // 0x140c7b084: mov r11, r8
    r11 = v31009;

    // 0x140c7b098: mov r10, rdx
    r10 = v30998;

    // 0x140c7b09b: xor r10, rax
    r10 = v31038;

    // 0x140c7b0a2: mov rcx, r10
    rcx = v31049;

    // 0x140c7b0a9: mov rbx, r10
    rbx = v31049;

    // 0x140c7b0bd: mov r12, rdx
    r12 = v30998;

    // 0x140c7b0c0: xor r12, r14
    r12 = v31078;

    // 0x140c7b0c7: mov rcx, r12
    rcx = v31089;

    // 0x140c7b0ce: mov r9, r12
    r9 = v31089;

    // 0x140c7b0e2: xor rdx, r13
    rdx = v31118;

    // 0x140c7b0e9: mov rcx, rdx
    rcx = v31127;

    // 0x140c7b0f0: mov rdi, rdx
    rdi = v31127;

    // 0x140c7b10a: mov r15, qword ptr [rbp - 0x18]
    r15 = v30861;

    // 0x140c7b10e: and r15, rax
    r15 = v31171;

    // 0x140c7b15d: or rcx, rax
    rcx = v31224;

    // 0x140c7b179: or rax, rcx
    rax = v31258;

    // 0x140c7b189: mov r8, qword ptr [rbp - 0x460]
    r8 = v10907;

    // 0x140c7b190: mov r11, r8
    r11 = v31310;

    // 0x140c7b193: xor r11, rax
    r11 = v31308;

    // 0x140c7b19a: mov rcx, r11
    rcx = v31321;

    // 0x140c7b1a1: mov rsi, r11
    rsi = v31321;

    // 0x140c7b1b5: mov r10, r8
    r10 = v31310;

    // 0x140c7b1b8: xor r10, rax
    r10 = v31350;

    // 0x140c7b1bf: mov rcx, r10
    rcx = v31361;

    // 0x140c7b1c6: mov r14, r10
    r14 = v31361;

    // 0x140c7b1da: mov r12, r8
    r12 = v31310;

    // 0x140c7b1dd: xor r12, rbx
    r12 = v31390;

    // 0x140c7b1e4: mov rcx, r12
    rcx = v31401;

    // 0x140c7b1eb: mov r9, r12
    r9 = v31401;

    // 0x140c7b1ff: xor r8, r13
    r8 = v31430;

    // 0x140c7b206: mov rcx, r8
    rcx = v31439;

    // 0x140c7b20d: mov rdi, r8
    rdi = v31439;

    // 0x140c7b227: and r15, rcx
    r15 = v31483;

    // 0x140c7b26c: or rcx, rax
    rcx = v31532;

    // 0x140c7b289: or rax, rcx
    rax = v31566;

    // 0x140c7b290: mov rax, r13
    rax = v31614;

    // 0x140c7b29d: mov rsi, qword ptr [rbp - 8]
    rsi = v28694;

    // 0x140c7b2a1: mov rdx, rsi
    rdx = v31637;

    // 0x140c7b2b2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v29101;

    // 0x140c7b2b9: mov rcx, rdi
    rcx = v31671;

    // 0x140c7b2c9: mov rax, rdx
    rax = v31652;

    // 0x140c7b2d3: mov rax, rcx
    rax = v31675;

    // 0x140c7b2d6: sbb rax, rdi
    rax = v31729;

    // 0x140c7b2e0: mov rax, qword ptr [rbp - 0xb0]
    rax = v7363;

    // 0x140c7b2fa: mov r8, rax
    r8 = v31767;

    // 0x140c7b2fd: xor r8, rsi
    r8 = v31769;

    // 0x140c7b304: mov rcx, r8
    rcx = v31780;

    // 0x140c7b30b: mov r11, r8
    r11 = v31780;

    // 0x140c7b31f: mov r14, rax
    r14 = v31767;

    // 0x140c7b322: xor r14, rdx
    r14 = v31809;

    // 0x140c7b329: mov rcx, r14
    rcx = v31820;

    // 0x140c7b330: mov rbx, r14
    rbx = v31820;

    // 0x140c7b344: mov r9, rax
    r9 = v31767;

    // 0x140c7b347: xor r9, rdi
    r9 = v31849;

    // 0x140c7b34e: mov rcx, r9
    rcx = v31860;

    // 0x140c7b355: mov r15, r9
    r15 = v31860;

    // 0x140c7b369: xor rax, r10
    rax = v31889;

    // 0x140c7b370: mov rcx, rax
    rcx = v31898;

    // 0x140c7b377: mov r12, rax
    r12 = v31898;

    // 0x140c7b3b6: or rsi, rcx
    rsi = v31958;

    // 0x140c7b3d2: or rax, rsi
    rax = v31992;

    // 0x140c7b3d8: mov rax, qword ptr [rbp - 0x128]
    rax = v9536;

    // 0x140c7b3f3: mov rax, r11
    rax = v32059;

    // 0x140c7b3f6: xor rax, rcx
    rax = v32061;

    // 0x140c7b3fd: mov rcx, rax
    rcx = v32072;

    // 0x140c7b404: mov rbx, rax
    rbx = v32072;

    // 0x140c7b418: mov r15, r11
    r15 = v32059;

    // 0x140c7b41b: xor r15, r8
    r15 = v32101;

    // 0x140c7b422: mov rcx, r15
    rcx = v32112;

    // 0x140c7b429: mov r14, r15
    r14 = v32112;

    // 0x140c7b43d: mov r9, r11
    r9 = v32059;

    // 0x140c7b440: xor r9, rdi
    r9 = v32141;

    // 0x140c7b447: mov rcx, r9
    rcx = v32152;

    // 0x140c7b44e: mov r12, r9
    r12 = v32152;

    // 0x140c7b462: xor r11, r10
    r11 = v32181;

    // 0x140c7b469: mov rcx, r11
    rcx = v32190;

    // 0x140c7b470: mov rsi, r11
    rsi = v32190;

    // 0x140c7b47c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v28827;

    // 0x140c7b4c5: or rcx, rax
    rcx = v32281;

    // 0x140c7b4e2: or rax, rcx
    rax = v32315;

    // 0x140c7b4e9: mov rax, qword ptr [rbp - 0xa8]
    rax = v8660;

    // 0x140c7b503: mov rdi, rsi
    rdi = v32382;

    // 0x140c7b506: xor rdi, rax
    rdi = v32384;

    // 0x140c7b50d: mov rcx, rdi
    rcx = v32395;

    // 0x140c7b514: mov r14, rdi
    r14 = v32395;

    // 0x140c7b528: mov rax, rsi
    rax = v32382;

    // 0x140c7b52b: xor rax, rcx
    rax = v32424;

    // 0x140c7b532: mov rcx, rax
    rcx = v32435;

    // 0x140c7b539: mov r15, rax
    r15 = v32435;

    // 0x140c7b540: shr r15, cl
    r15 = v32450;

    // 0x140c7b54d: mov rbx, rsi
    rbx = v32382;

    // 0x140c7b550: xor rbx, rcx
    rbx = v32464;

    // 0x140c7b557: mov rcx, rbx
    rcx = v32475;

    // 0x140c7b55e: mov r8, rbx
    r8 = v32475;

    // 0x140c7b572: xor rsi, r10
    rsi = v32504;

    // 0x140c7b579: mov rcx, rsi
    rcx = v32513;

    // 0x140c7b580: mov rdx, rsi
    rdx = v32513;

    // 0x140c7b594: mov r11, qword ptr [rbp - 0x2e0]
    r11 = v14947;

    // 0x140c7b59b: mov r12, qword ptr [rbp - 0x2d8]
    r12 = v15026;

    // 0x140c7b5ab: mov r11, qword ptr [rbp - 0x68]
    r11 = v32229;

    // 0x140c7b60c: or rcx, rax
    rcx = v32620;

    // 0x140c7b628: or rax, rcx
    rax = v32656;

    // 0x140c7b62e: mov rax, qword ptr [rbp - 0x228]
    rax = v12648;

    // 0x140c7b651: mov rdi, rax
    rdi = v32732;

    // 0x140c7b654: xor rdi, rsi
    rdi = v32734;

    // 0x140c7b65b: mov rcx, rdi
    rcx = v32745;

    // 0x140c7b662: mov r8, rdi
    r8 = v32745;

    // 0x140c7b683: mov rdi, rax
    rdi = v32732;

    // 0x140c7b686: xor rdi, rdx
    rdi = v32800;

    // 0x140c7b68d: mov rcx, rdi
    rcx = v32811;

    // 0x140c7b694: mov rsi, rdi
    rsi = v32811;

    // 0x140c7b6b2: mov r9, rax
    r9 = v32732;

    // 0x140c7b6b5: xor r9, rdi
    r9 = v32858;

    // 0x140c7b6bc: mov rcx, r9
    rcx = v32869;

    // 0x140c7b6c3: mov rdx, r9
    rdx = v32869;

    // 0x140c7b6ee: xor rax, rsi
    rax = v32925;

    // 0x140c7b6f5: mov rcx, rax
    rcx = v32934;

    // 0x140c7b6fc: mov rdi, rax
    rdi = v32934;

    // 0x140c7b713: or rcx, r10
    rcx = v32900;

    // 0x140c7b72f: or rax, rcx
    rax = v32972;

    // 0x140c7b73b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v24290;

    // 0x140c7b742: mov rsi, r10
    rsi = v33037;

    // 0x140c7b74f: xor rsi, rdi
    rsi = v33041;

    // 0x140c7b756: mov rcx, rsi
    rcx = v33050;

    // 0x140c7b75d: mov r8, rsi
    r8 = v33050;

    // 0x140c7b76c: mov rbx, r11
    rbx = v32781;

    // 0x140c7b77b: mov rdx, r10
    rdx = v33037;

    // 0x140c7b788: xor rdx, rdi
    rdx = v33110;

    // 0x140c7b78f: mov rcx, rdx
    rcx = v33119;

    // 0x140c7b796: mov rsi, rdx
    rsi = v33119;

    // 0x140c7b7c1: mov rdi, r10
    rdi = v33037;

    // 0x140c7b7c4: xor rdi, rsi
    rdi = v33175;

    // 0x140c7b7cb: mov rcx, rdi
    rcx = v33186;

    // 0x140c7b7d2: mov r9, rdi
    r9 = v33186;

    // 0x140c7b7fd: mov r9, r10
    r9 = v33037;

    // 0x140c7b800: xor r9, rdi
    r9 = v33242;

    // 0x140c7b807: mov rcx, r9
    rcx = v33253;

    // 0x140c7b80a: mov r10, r9
    r10 = v33253;

    // 0x140c7b818: or rsi, rdx
    rsi = v33168;

    // 0x140c7b834: or rcx, rsi
    rcx = v33282;

    // 0x140c7b84a: mov r11, qword ptr [rbp - 0x380]
    r11 = v8169;

    // 0x140c7b851: mov r8, r11
    r8 = v33349;

    // 0x140c7b854: xor r8, rdi
    r8 = v33347;

    // 0x140c7b85b: mov rcx, r8
    rcx = v33360;

    // 0x140c7b862: mov rsi, r8
    rsi = v33360;

    // 0x140c7b88d: mov r8, r11
    r8 = v33349;

    // 0x140c7b890: xor r8, rdi
    r8 = v33416;

    // 0x140c7b897: mov rcx, r8
    rcx = v33427;

    // 0x140c7b89e: mov rdx, r8
    rdx = v33427;

    // 0x140c7b8bc: mov r9, r11
    r9 = v33349;

    // 0x140c7b8bf: xor r9, r8
    r9 = v33474;

    // 0x140c7b8c6: mov rcx, r9
    rcx = v33485;

    // 0x140c7b8cd: mov rdi, r9
    rdi = v33485;

    // 0x140c7b8f8: mov r9, r11
    r9 = v33349;

    // 0x140c7b8fb: xor r9, rsi
    r9 = v33541;

    // 0x140c7b902: mov rcx, r9
    rcx = v33552;

    // 0x140c7b909: mov r8, r9
    r8 = v33552;

    // 0x140c7b920: or rcx, r10
    rcx = v33516;

    // 0x140c7b93c: or rdx, rcx
    rdx = v33590;

    // 0x140c7b953: and rbx, r15
    rbx = v33655;

    // 0x140c7b963: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v17529;

    // 0x140c7b96a: mov rdi, r10
    rdi = v33673;

    // 0x140c7b96d: xor rdi, rdx
    rdi = v33671;

    // 0x140c7b974: mov rcx, rdi
    rcx = v33684;

    // 0x140c7b97b: mov rsi, rdi
    rsi = v33684;

    // 0x140c7b992: mov r9, r10
    r9 = v33673;

    // 0x140c7b995: xor r9, r8
    r9 = v33720;

    // 0x140c7b99c: mov rcx, r9
    rcx = v33731;

    // 0x140c7b9a3: mov rdi, r9
    rdi = v33731;

    // 0x140c7b9c5: mov r8, r10
    r8 = v33673;

    // 0x140c7b9c8: xor r8, rdx
    r8 = v33782;

    // 0x140c7b9cf: mov rcx, r8
    rcx = v33793;

    // 0x140c7b9d6: mov r9, r8
    r9 = v33793;

    // 0x140c7ba04: or rdx, rcx
    rdx = v33824;

    // 0x140c7ba11: mov r9, r10
    r9 = v33673;

    // 0x140c7ba14: xor r9, rdi
    r9 = v33865;

    // 0x140c7ba1b: mov rcx, r9
    rcx = v33876;

    // 0x140c7ba22: mov r8, r9
    r8 = v33876;

    // 0x140c7ba45: or rcx, rdx
    rcx = v33858;

    // 0x140c7ba5c: and rbx, r14
    rbx = v33963;

    // 0x140c7ba6c: mov r11, qword ptr [rbp - 0x118]
    r11 = v22882;

    // 0x140c7ba73: mov r8, r11
    r8 = v33981;

    // 0x140c7ba76: xor r8, rdi
    r8 = v33979;

    // 0x140c7ba7d: mov rcx, r8
    rcx = v33992;

    // 0x140c7ba84: mov rsi, r8
    rsi = v33992;

    // 0x140c7ba98: mov r10, r11
    r10 = v33981;

    // 0x140c7ba9b: xor r10, r9
    r10 = v34021;

    // 0x140c7baa2: mov rcx, r10
    rcx = v34032;

    // 0x140c7baa9: mov rdx, r10
    rdx = v34032;

    // 0x140c7badb: mov r8, r11
    r8 = v33981;

    // 0x140c7bade: xor r8, rsi
    r8 = v34099;

    // 0x140c7bae5: mov rcx, r8
    rcx = v34110;

    // 0x140c7baec: mov r9, r8
    r9 = v34110;

    // 0x140c7bb0d: or rsi, rdi
    rsi = v34092;

    // 0x140c7bb1a: mov r9, r11
    r9 = v33981;

    // 0x140c7bb1d: xor r9, rdi
    r9 = v34173;

    // 0x140c7bb24: mov rcx, r9
    rcx = v34184;

    // 0x140c7bb2b: mov r8, r9
    r8 = v34184;

    // 0x140c7bb4e: or rcx, rsi
    rcx = v34166;

    // 0x140c7bb66: mov r10, qword ptr [rbp - 0x200]
    r10 = v15570;

    // 0x140c7bb6d: mov rdx, r10
    rdx = v34276;

    // 0x140c7bb70: xor rdx, rdi
    rdx = v34274;

    // 0x140c7bb77: mov rcx, rdx
    rcx = v34287;

    // 0x140c7bb7e: mov rsi, rdx
    rsi = v34287;

    // 0x140c7bb85: shr rsi, cl
    rsi = v34302;

    // 0x140c7bb95: mov r9, r10
    r9 = v34276;

    // 0x140c7bb98: xor r9, r8
    r9 = v34323;

    // 0x140c7bb9f: mov rcx, r9
    rcx = v34334;

    // 0x140c7bba6: mov rdx, r9
    rdx = v34334;

    // 0x140c7bbc8: mov r8, r10
    r8 = v34276;

    // 0x140c7bbcb: xor r8, rdi
    r8 = v34385;

    // 0x140c7bbd2: mov rcx, r8
    rcx = v34396;

    // 0x140c7bbd9: mov r9, r8
    r9 = v34396;

    // 0x140c7bc07: or rsi, rcx
    rsi = v34427;

    // 0x140c7bc14: mov r9, r10
    r9 = v34276;

    // 0x140c7bc17: xor r9, rdi
    r9 = v34468;

    // 0x140c7bc1e: mov rcx, r9
    rcx = v34479;

    // 0x140c7bc25: mov r8, r9
    r8 = v34479;

    // 0x140c7bc50: or rcx, rsi
    rcx = v34461;

    // 0x140c7bc6e: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v16305;

    // 0x140c7bc75: mov rdx, r10
    rdx = v34594;

    // 0x140c7bc82: xor rdx, r9
    rdx = v34598;

    // 0x140c7bc89: mov rcx, rdx
    rcx = v34607;

    // 0x140c7bc90: mov rsi, rdx
    rsi = v34607;

    // 0x140c7bca7: mov r8, r10
    r8 = v34594;

    // 0x140c7bcaa: xor r8, rdi
    r8 = v34643;

    // 0x140c7bcb1: mov rcx, r8
    rcx = v34654;

    // 0x140c7bcb8: mov rdx, r8
    rdx = v34654;

    // 0x140c7bcda: mov r8, r10
    r8 = v34594;

    // 0x140c7bcdd: xor r8, rdi
    r8 = v34705;

    // 0x140c7bce4: mov rcx, r8
    rcx = v34716;

    // 0x140c7bceb: mov r9, r8
    r9 = v34716;

    // 0x140c7bd19: or rsi, rcx
    rsi = v34747;

    // 0x140c7bd26: mov r9, r10
    r9 = v34594;

    // 0x140c7bd29: xor r9, rdi
    r9 = v34788;

    // 0x140c7bd30: mov rcx, r9
    rcx = v34799;

    // 0x140c7bd37: mov r8, r9
    r8 = v34799;

    // 0x140c7bd3e: shr r8, cl
    r8 = v34814;

    // 0x140c7bd5a: or rcx, rsi
    rcx = v34781;

    // 0x140c7bd76: mov r10, qword ptr [rbp - 0xe8]
    r10 = v23927;

    // 0x140c7bd7d: mov rdi, r10
    rdi = v34897;

    // 0x140c7bd80: xor rdi, rdx
    rdi = v34895;

    // 0x140c7bd87: mov rcx, rdi
    rcx = v34908;

    // 0x140c7bd8e: mov rsi, rdi
    rsi = v34908;

    // 0x140c7bda5: mov r9, r10
    r9 = v34897;

    // 0x140c7bda8: xor r9, r8
    r9 = v34944;

    // 0x140c7bdaf: mov rcx, r9
    rcx = v34955;

    // 0x140c7bdb6: mov rdi, r9
    rdi = v34955;

    // 0x140c7bdd8: mov r8, r10
    r8 = v34897;

    // 0x140c7bddb: xor r8, rdx
    r8 = v35006;

    // 0x140c7bde2: mov rcx, r8
    rcx = v35017;

    // 0x140c7bde9: mov r9, r8
    r9 = v35017;

    // 0x140c7be17: or rdi, rcx
    rdi = v35048;

    // 0x140c7be24: mov r9, r10
    r9 = v34897;

    // 0x140c7be27: xor r9, rdx
    r9 = v35089;

    // 0x140c7be2e: mov rcx, r9
    rcx = v35100;

    // 0x140c7be35: mov r8, r9
    r8 = v35100;

    // 0x140c7be62: or rcx, rdi
    rcx = v35082;

    // 0x140c7be6b: mov rax, qword ptr [rbp - 0x78]
    rax = v8476;

    // 0x140c7be78: mov rdi, rax
    rdi = v35211;

    // 0x140c7be85: xor rdi, r8
    rdi = v35215;

    // 0x140c7be8c: mov rcx, rdi
    rcx = v35224;

    // 0x140c7be93: mov rsi, rdi
    rsi = v35224;

    // 0x140c7be9a: shr rsi, cl
    rsi = v35239;

    // 0x140c7beb7: mov r8, rax
    r8 = v35211;

    // 0x140c7beba: xor r8, rdi
    r8 = v35281;

    // 0x140c7bec1: mov rcx, r8
    rcx = v35292;

    // 0x140c7bec8: mov rdx, r8
    rdx = v35292;

    // 0x140c7bee6: mov r9, rax
    r9 = v35211;

    // 0x140c7bee9: xor r9, r8
    r9 = v35339;

    // 0x140c7bef0: mov rcx, r9
    rcx = v35350;

    // 0x140c7bef7: mov rdi, r9
    rdi = v35350;

    // 0x140c7bf22: xor rax, rsi
    rax = v35406;

    // 0x140c7bf29: mov rcx, rax
    rcx = v35415;

    // 0x140c7bf30: mov r8, rax
    r8 = v35415;

    // 0x140c7bf47: or rcx, r10
    rcx = v35381;

    // 0x140c7bf6a: or rax, rcx
    rax = v35453;

    // 0x140c7bf7a: and r13, rax
    r13 = v35522;

    // 0x140c7bf7d: mov rax, qword ptr [rbp - 0x60]
    rax = v13629;

    // 0x140c7bf97: mov r8, rax
    r8 = v35548;

    // 0x140c7bf9a: xor r8, rdi
    r8 = v35550;

    // 0x140c7bfa1: mov rcx, r8
    rcx = v35561;

    // 0x140c7bfa8: mov rsi, r8
    rsi = v35561;

    // 0x140c7bfcd: mov r8, rax
    r8 = v35548;

    // 0x140c7bfd0: xor r8, rdi
    r8 = v35618;

    // 0x140c7bfd7: mov rcx, r8
    rcx = v35629;

    // 0x140c7bfde: mov rdx, r8
    rdx = v35629;

    // 0x140c7bffc: mov r9, rax
    r9 = v35548;

    // 0x140c7bfff: xor r9, r8
    r9 = v35676;

    // 0x140c7c006: mov rcx, r9
    rcx = v35687;

    // 0x140c7c00d: mov rdi, r9
    rdi = v35687;

    // 0x140c7c038: xor rax, rsi
    rax = v35743;

    // 0x140c7c03f: mov rcx, rax
    rcx = v35752;

    // 0x140c7c046: mov r8, rax
    r8 = v35752;

    // 0x140c7c05d: or rcx, r10
    rcx = v35718;

    // 0x140c7c080: or rax, rcx
    rax = v35790;

    // 0x140c7c086: and r13, r15
    r13 = v33655;

    // 0x140c7c089: mov r10, qword ptr [rbp - 0x468]
    r10 = v9352;

    // 0x140c7c090: mov rsi, r10
    rsi = v35866;

    // 0x140c7c09d: xor rsi, rdi
    rsi = v35870;

    // 0x140c7c0a4: mov rcx, rsi
    rcx = v35879;

    // 0x140c7c0ab: mov rax, rsi
    rax = v35879;

    // 0x140c7c0d0: mov rdi, r10
    rdi = v35866;

    // 0x140c7c0d3: xor rdi, rdx
    rdi = v35936;

    // 0x140c7c0da: mov rcx, rdi
    rcx = v35947;

    // 0x140c7c0e1: mov rsi, rdi
    rsi = v35947;

    // 0x140c7c0ff: mov r8, r10
    r8 = v35866;

    // 0x140c7c102: xor r8, rdi
    r8 = v35994;

    // 0x140c7c109: mov rcx, r8
    rcx = v36005;

    // 0x140c7c110: mov rdx, r8
    rdx = v36005;

    // 0x140c7c13b: mov r8, r10
    r8 = v35866;

    // 0x140c7c13e: xor r8, rsi
    r8 = v36061;

    // 0x140c7c145: mov rcx, r8
    rcx = v36072;

    // 0x140c7c14c: mov rdi, r8
    rdi = v36072;

    // 0x140c7c163: or rcx, r9
    rcx = v36036;

    // 0x140c7c189: or rax, rcx
    rax = v36110;

    // 0x140c7c18f: and r13, r14
    r13 = v33963;

    // 0x140c7c1a4: mov rax, rbx
    rax = v33972;

    // 0x140c7c1aa: mov rdx, qword ptr [rbp - 0x90]
    rdx = v31652;

    // 0x140c7c1b5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v31675;

    // 0x140c7c1b9: mov rcx, rsi
    rcx = v36241;

    // 0x140c7c1bc: sbb rcx, qword ptr [rbp - 0xf8]
    rcx = v36243;

    // 0x140c7c1c6: mov rdi, qword ptr [rbp - 8]
    rdi = v31710;

    // 0x140c7c1cd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v31731;

    // 0x140c7c1d4: sbb rsi, rdx
    rsi = v36241;

    // 0x140c7c1d7: mov r12, qword ptr [rbp - 0x388]
    r12 = v2673;

    // 0x140c7c1de: mov rcx, qword ptr [rbp - 0x48]
    rcx = v19501;

    // 0x140c7c1e6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v19642;

    // 0x140c7c1f2: sbb r13, rax
    r13 = v36253;

    // 0x140c7c1ff: mov rsi, rdi
    rsi = v36261;

    // 0x140c7c202: mov rbx, rdi
    rbx = v36261;

    // 0x140c7c205: mov r9, qword ptr [rbp - 0xe0]
    r9 = v25965;

    // 0x140c7c20c: add rsi, r9
    rsi = v36338;

    // 0x140c7c20f: mov rcx, rdx
    rcx = v36331;

    // 0x140c7c212: mov r14, rdx
    r14 = v36331;

    // 0x140c7c215: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v25984;

    // 0x140c7c21c: adc rcx, r11
    rcx = v36352;

    // 0x140c7c21f: mov r13, qword ptr [rbp - 0x130]
    r13 = v25905;

    // 0x140c7c22e: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v25844;

    // 0x140c7c235: add r10, rsi
    r10 = v36372;

    // 0x140c7c238: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v25863;

    // 0x140c7c24c: mov rax, rbx
    rax = v36340;

    // 0x140c7c263: mov r8, r14
    r8 = v36354;

    // 0x140c7c26d: add rax, r9
    rax = v36406;

    // 0x140c7c270: adc r8, r11
    r8 = v36425;

    // 0x140c7c273: mov rdx, qword ptr [rbp - 0x80]
    rdx = v19707;

    // 0x140c7c27c: sub rax, rsi
    rax = v36433;

    // 0x140c7c27f: sbb r8, rcx
    r8 = v36441;

    // 0x140c7c282: mov r9, r8
    r9 = v36470;

    // 0x140c7c285: mov dl, byte ptr [rbp - 0x2f8]
    rdx = t19;

    // 0x140c7c28b: or dl, byte ptr [rbp - 0x210]
    rdx = t19;

    // 0x140c7c291: or dl, byte ptr [rbp - 0x220]
    rdx = t19;

    // 0x140c7c297: or dl, byte ptr [rbp - 0x308]
    rdx = t19;

    // 0x140c7c29d: mov ebx, edx
    rbx = t20;

    // 0x140c7c29f: mov dl, byte ptr [rbp - 0x230]
    rdx = t19;

    // 0x140c7c2a5: or dl, byte ptr [rbp - 0x208]
    rdx = t19;

    // 0x140c7c2ab: or dl, bl
    rdx = t19;

    // 0x140c7c2ad: or dl, byte ptr [rbp - 0xa0]
    rdx = t19;

    // 0x140c7c2b3: mov bl, byte ptr [rbp - 0x2f0]
    rbx = t21;

    // 0x140c7c2b9: or bl, byte ptr [rbp - 0xc0]
    rbx = t21;

    // 0x140c7c2bf: or bl, byte ptr [rbp - 0x300]
    rbx = t21;

    // 0x140c7c2c5: or bl, dl
    rbx = t21;

    // 0x140c7c2d9: add r10, rax
    r10 = v36576;

    // 0x140c7c2dc: mov rbx, rdi
    rbx = v36388;

    // 0x140c7c2e2: mov rdx, qword ptr [rbp - 0x328]
    rdx = v19742;

    // 0x140c7c2f1: mov dl, byte ptr [rbp - 9]
    rdx = t22;

    // 0x140c7c2f4: or dl, byte ptr [rbp - 0xa]
    rdx = t22;

    // 0x140c7c2f7: or dl, byte ptr [rbp - 0xb]
    rdx = t22;

    // 0x140c7c2fe: mov r8, qword ptr [rbp - 0x138]
    r8 = v25789;

    // 0x140c7c308: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v25925;

    // 0x140c7c30f: sub r14, rsi
    r14 = v36638;

    // 0x140c7c312: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v25946;

    // 0x140c7c319: sbb rdi, rcx
    rdi = v36648;

    // 0x140c7c31c: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v25500;

    // 0x140c7c32b: sub r14, rax
    r14 = v36640;

    // 0x140c7c32e: sbb rdi, r9
    rdi = v36650;

    // 0x140c7c331: mov rax, qword ptr [rbp - 0x1c8]
    rax = v25736;

    // 0x140c7c338: add rax, r14
    rax = v36671;

    // 0x140c7c33b: mov rdx, qword ptr [rbp - 0x218]
    rdx = v25757;

    // 0x140c7c34d: add r10, rax
    r10 = v36711;

    // 0x140c7c350: mov rcx, rax
    rcx = v36711;

    // 0x140c7c356: mov rax, r8
    rax = v36629;

    // 0x140c7c366: sub r14, rcx
    r14 = v36671;

    // 0x140c7c369: sbb rdi, rdx
    rdi = v36679;

    // 0x140c7c36c: mov rcx, rdi
    rcx = v36761;

    // 0x140c7c373: mov rsi, r14
    rsi = v36753;

    // 0x140c7c37a: add r10, rsi
    r10 = v36777;

    // 0x140c7c3a9: mov rax, qword ptr [rbp - 0x368]
    rax = v3587;

    // 0x140c7c3b3: add rdx, qword ptr [rbp - 0x58]
    rdx = v25610;

    // 0x140c7c3b7: mov r8, qword ptr [rbp - 0x370]
    r8 = v3574;

    // 0x140c7c3c2: add r8, rdx
    r8 = v36833;

    // 0x140c7c3c9: add rax, r14
    rax = v36753;

    // 0x140c7c3cf: sub rax, rsi
    rax = v36862;

    // 0x140c7c3d2: sbb r8, rcx
    r8 = v36870;

    // 0x140c7c3dd: add rax, r10
    rax = v36781;

    // 0x140c7c3e3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v25531;

    // 0x140c7c402: mov rdx, qword ptr [rbp - 0x480]
    rdx = v2829;

    // 0x140c7c409: mov rcx, qword ptr [rbp - 0x470]
    rcx = v3600;

    // 0x140c7c410: sub rcx, rdx
    rcx = t23;

    // 0x140c7c41d: add rax, rcx
    rax = t24;

    // 0x140c7c434: imul rax, qword ptr [rbp - 0x238]
    rax = v36967;

    // 0x140c7c43c: sub rcx, rax
    rcx = t25;

    // 0x140c7c449: add rdx, rcx
    rdx = t26;

    // 0x140c7c454: add rax, qword ptr [rbp - 0x478]
    rax = t27;

    // 0x140c7c45b: add rax, rdx
    rax = v37018;

    // 0x140c7c470: mov rsi, qword ptr [rbp - 0x390]
    rsi = v3626;

    // 0x140c7c477: mov rcx, rsi
    rcx = v37047;

    // 0x140c7c488: mov rax, rsi
    rax = v37047;

    // 0x140c7c48e: mov r10, rax
    r10 = v37059;

    // 0x140c7c491: add rdx, rcx
    rdx = v37051;

    // 0x140c7c494: mov rcx, qword ptr [rbp - 0x398]
    rcx = v3613;

    // 0x140c7c49b: mov r9, rcx
    r9 = v37074;

    // 0x140c7c4a2: add r9, rdx
    r9 = v37066;

    // 0x140c7c4af: mov rax, rsi
    rax = v37047;

    // 0x140c7c4b5: mov r14, rax
    r14 = v37094;

    // 0x140c7c4c6: add rdx, rbx
    rdx = v37103;

    // 0x140c7c4cd: add rdi, rdx
    rdi = v37107;

    // 0x140c7c505: mov rax, qword ptr [rbp - 0x78]
    rax = v35487;

    // 0x140c7c51a: and rcx, rax
    rcx = v37219;

    // 0x140c7c51d: mov rax, qword ptr [rbp - 0x60]
    rax = v35824;

    // 0x140c7c532: and rcx, rax
    rcx = v37244;

    // 0x140c7c535: mov rax, qword ptr [rbp - 0x128]
    rax = v36144;

    // 0x140c7c54d: and rcx, rax
    rcx = v37269;

    // 0x140c7c550: mov rax, qword ptr [rbp - 0x120]
    rax = v36203;

    // 0x140c7c55e: mov rax, qword ptr [rbp - 0x18]
    rax = v31492;

    // 0x140c7c562: mov r12, rax
    r12 = v37294;

    // 0x140c7c565: add r12, r14
    r12 = v37296;

    // 0x140c7c568: mov rsi, rcx
    rsi = v37287;

    // 0x140c7c56b: adc rsi, rdi
    rsi = v37306;

    // 0x140c7c56e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v25905;

    // 0x140c7c57d: add r10, r12
    r10 = v37322;

    // 0x140c7c594: add rax, r14
    rax = v37346;

    // 0x140c7c597: adc rcx, rdi
    rcx = v37363;

    // 0x140c7c59a: mov rdi, r12
    rdi = v37322;

    // 0x140c7c5a5: sbb rdx, rsi
    rdx = v37397;

    // 0x140c7c5a8: sub rax, r12
    rax = v37371;

    // 0x140c7c5ab: sbb rcx, rsi
    rcx = v37379;

    // 0x140c7c5ae: mov rsi, qword ptr [rbp - 8]
    rsi = v36554;

    // 0x140c7c5ba: add r10, rax
    r10 = v37429;

    // 0x140c7c5c0: or r13, qword ptr [rbp - 0x138]
    r13 = v36631;

    // 0x140c7c5c7: sub rdi, rax
    rdi = v37389;

    // 0x140c7c5ca: mov rsi, rdx
    rsi = v37399;

    // 0x140c7c5cd: sbb rsi, rcx
    rsi = v37464;

    // 0x140c7c5d0: mov rax, rdi
    rax = v37456;

    // 0x140c7c5d6: mov rcx, rax
    rcx = v37476;

    // 0x140c7c5d9: mov r8, rdx
    r8 = v37477;

    // 0x140c7c5dc: mov rax, rsi
    rax = v37466;

    // 0x140c7c5df: mov r14, rsi
    r14 = v37466;

    // 0x140c7c5e6: or r8, rax
    r8 = v37489;

    // 0x140c7c5e9: add r10, rcx
    r10 = v37481;

    // 0x140c7c5f9: mov rax, qword ptr [rbp - 0x390]
    rax = v3626;

    // 0x140c7c603: add rdx, rbx
    rdx = v37103;

    // 0x140c7c606: mov rbx, qword ptr [rbp - 0x398]
    rbx = v3613;

    // 0x140c7c611: add rbx, rdx
    rbx = v37525;

    // 0x140c7c614: add rax, rdi
    rax = v37456;

    // 0x140c7c61a: sub rax, rcx
    rax = v37547;

    // 0x140c7c61d: sbb rbx, r8
    rbx = v37555;

    // 0x140c7c628: add rax, r10
    rax = v37500;

    // 0x140c7c62e: mov r12, qword ptr [rbp - 0x388]
    r12 = v2673;

    // 0x140c7c645: mov rdx, qword ptr [rbp - 0x318]
    rdx = v16121;

    // 0x140c7c651: mov rax, qword ptr [rbp - 0x38]
    rax = v18595;

    // 0x140c7c655: sub rax, rdx
    rax = v37633;

    // 0x140c7c66d: mov rcx, rax
    rcx = v37653;

    // 0x140c7c670: add rdx, qword ptr [rbp - 0x338]
    rdx = v3508;

    // 0x140c7c684: add rax, rcx
    rax = v37669;

    // 0x140c7c699: mov rdx, qword ptr [rbp - 0x238]
    rdx = v19566;

    // 0x140c7c6a0: imul rax, rdx
    rax = v37696;

    // 0x140c7c6ae: imul rcx, rdx
    rcx = v37704;

    // 0x140c7c6c4: sub rcx, rdx
    rcx = v37706;

    // 0x140c7c6e3: add rax, rdx
    rax = v37746;

    // 0x140c7c6e6: add rax, rsi
    rax = v37754;

    // 0x140c7c701: pop rbp
    rbp = v2057;

    // 0x1414b27d3: mov rbp, rsp
    rbp = v37801;

    // 0x1414b27dd: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414b27e9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v36658;

    // 0x1414b27f1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v37677;

    // 0x1414b282a: mov r9, rdx
    r9 = v37869;

    // 0x1414b282d: xor r9, r8
    r9 = v37871;

    // 0x1414b2834: mov rcx, r9
    rcx = v37882;

    // 0x1414b283b: mov rsi, r9
    rsi = v37882;

    // 0x1414b2859: mov r8, rdx
    r8 = v37869;

    // 0x1414b285c: xor r8, rdi
    r8 = v37930;

    // 0x1414b2863: mov rcx, r8
    rcx = v37941;

    // 0x1414b286a: mov r9, r8
    r9 = v37941;

    // 0x1414b2895: mov r9, rdx
    r9 = v37869;

    // 0x1414b2898: xor r9, rdi
    r9 = v37997;

    // 0x1414b289f: mov rcx, r9
    rcx = v38008;

    // 0x1414b28a6: mov r10, r9
    r10 = v38008;

    // 0x1414b28c9: or rcx, r8
    rcx = v37990;

    // 0x1414b28da: xor rdx, r8
    rdx = v38080;

    // 0x1414b28e1: mov rcx, rdx
    rcx = v38089;

    // 0x1414b28e8: mov r9, rdx
    r9 = v38089;

    // 0x1414b2913: imul rcx, rax
    rcx = v37911;

    // 0x1414b2917: mov rdx, rcx
    rdx = v38157;

    // 0x1414b2959: imul rax, rcx
    rax = v38239;

    // 0x1414b2981: mov r14, r11
    r14 = v37836;

    // 0x1414b2984: mov rdi, r11
    rdi = v37836;

    // 0x1414b2987: xor rdi, rax
    rdi = v38292;

    // 0x1414b298e: mov rcx, rdi
    rcx = v38305;

    // 0x1414b2995: mov rsi, rdi
    rsi = v38305;

    // 0x1414b29ac: mov r8, r11
    r8 = v37836;

    // 0x1414b29af: xor r8, rdi
    r8 = v38341;

    // 0x1414b29b6: mov rcx, r8
    rcx = v38352;

    // 0x1414b29bd: mov rdx, r8
    rdx = v38352;

    // 0x1414b29dc: mov rax, r11
    rax = v37836;

    // 0x1414b29df: xor rax, r9
    rax = v38396;

    // 0x1414b29e6: mov rcx, rax
    rcx = v38407;

    // 0x1414b29ed: mov rdi, rax
    rdi = v38407;

    // 0x1414b2a04: mov r10, r14
    r10 = v38294;

    // 0x1414b2a07: xor r10, r11
    r10 = v38443;

    // 0x1414b2a0e: mov rcx, r10
    rcx = v38454;

    // 0x1414b2a15: mov r8, r10
    r8 = v38454;

    // 0x1414b2a3e: mov rax, rcx
    rax = v38496;

    // 0x1414b2a41: mov rbx, rcx
    rbx = v38496;

    // 0x1414b2a44: xor rax, r9
    rax = v38500;

    // 0x1414b2a4b: mov rcx, rax
    rcx = v38513;

    // 0x1414b2a52: mov r10, rax
    r10 = v38513;

    // 0x1414b2a67: mov r11, r10
    r11 = v38553;

    // 0x1414b2a74: mov r9, rbx
    r9 = v38504;

    // 0x1414b2a77: xor r9, rax
    r9 = v38559;

    // 0x1414b2a7e: mov rcx, r9
    rcx = v38570;

    // 0x1414b2a85: mov r10, r9
    r10 = v38570;

    // 0x1414b2b31: mov r9, rbx
    r9 = v38504;

    // 0x1414b2b3b: mov rdi, rbx
    rdi = v38504;

    // 0x1414b2b3e: xor rdi, rdx
    rdi = v38816;

    // 0x1414b2b45: mov rcx, rdi
    rcx = v38840;

    // 0x1414b2b4c: mov r8, rdi
    r8 = v38840;

    // 0x1414b2b7b: xor r9, r8
    r9 = v38907;

    // 0x1414b2b82: mov rcx, r9
    rcx = v38916;

    // 0x1414b2b89: mov rdi, r9
    rdi = v38916;

    // 0x1414b2ba7: mov r9, r14
    r9 = v38294;

    // 0x1414b2baa: xor r9, r8
    r9 = v38963;

    // 0x1414b2bb1: mov rcx, r9
    rcx = v38974;

    // 0x1414b2bb8: mov rsi, r9
    rsi = v38974;

    // 0x1414b2be0: mov r8, r14
    r8 = v38294;

    // 0x1414b2be3: mov r11, r14
    r11 = v38294;

    // 0x1414b2be6: xor r8, rdi
    r8 = v39023;

    // 0x1414b2bed: mov rcx, r8
    rcx = v39036;

    // 0x1414b2bf4: mov r9, r8
    r9 = v39036;

    // 0x1414b2c05: mov rax, qword ptr [rbp - 0x68]
    rax = v37838;

    // 0x1414b2c3a: mov r8, r11
    r8 = v39027;

    // 0x1414b2c41: xor r8, rdi
    r8 = v39126;

    // 0x1414b2c48: mov rcx, r8
    rcx = v39148;

    // 0x1414b2c4f: mov r9, r8
    r9 = v39148;

    // 0x1414b2c8c: mov r8, r11
    r8 = v39027;

    // 0x1414b2c8f: xor r8, rdi
    r8 = v39236;

    // 0x1414b2c96: mov rcx, r8
    rcx = v39247;

    // 0x1414b2c9d: mov r9, r8
    r9 = v39247;

    // 0x1414b2ce8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v37823;

    // 0x1414b2d0a: mov rcx, qword ptr [r12 + 8]
    rcx = v36296;

    // 0x1414b2d0f: add rcx, rdx
    rcx = t28;

    // 0x1414b2d32: mov rdi, rax
    rdi = v39076;

    // 0x1414b2d50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v36918;

    // 0x1414b2d58: add rdx, rcx
    rdx = t29;

    // 0x1414b2d6a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v38279;

    // 0x1414b2d7a: mov r13, rdi
    r13 = v39451;

    // 0x1414b2da6: or rcx, rax
    rcx = v39615;

    // 0x1414b2db3: mov rax, rcx
    rax = v39628;

    // 0x1414b2db9: mov r8, rax
    r8 = v39639;

    // 0x1414b2dbc: mov rdi, rdx
    rdi = v39640;

    // 0x1414b2dcd: add rdi, rax
    rdi = v39650;

    // 0x1414b2de8: mov rax, rcx
    rax = v39628;

    // 0x1414b2dee: mov r11, rax
    r11 = v39672;

    // 0x1414b2df1: add rdx, r9
    rdx = v39664;

    // 0x1414b2dfe: add r11, rcx
    r11 = v39687;

    // 0x1414b2e12: adc rax, rdx
    rax = v39708;

    // 0x1414b2e26: add rax, r8
    rax = v39729;

    // 0x1414b2e29: mov r15, rax
    r15 = v39731;

    // 0x1414b2e3d: adc rax, rdi
    rax = v39752;

    // 0x1414b2e4e: mov rax, qword ptr [rbp - 0x38]
    rax = v38157;

    // 0x1414b2e55: mov rcx, qword ptr [r12]
    rcx = v36283;

    // 0x1414b2e60: mov rcx, qword ptr [r12 + 0x30]
    rcx = v36449;

    // 0x1414b2e69: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1414b2e75: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1414b2e81: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1414b2e90: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v36598;

    // 0x1414b2e9f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1414b2eae: mov rcx, qword ptr [r12 + 0x160]
    rcx = v36902;

    // 0x1414b2ebd: mov rcx, qword ptr [r12 + 0x178]
    rcx = v37587;

    // 0x1414b2ecc: mov r9, qword ptr [r12 + 0x168]
    r9 = v36910;

    // 0x1414b2ed4: mov r8, qword ptr [r12 + 0x170]
    r8 = v37026;

    // 0x1414b2edc: mov rdi, qword ptr [r12 + 0x180]
    rdi = v37595;

    // 0x1414b2ee4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v38247;

    // 0x1414b2ee8: mov eax, dword ptr [rcx + rax]
    rax = t30;

    // 0x1414b2ef2: mov r12, qword ptr [rbp - 0x30]
    r12 = v39027;

    // 0x1414b2efa: or r12, rax
    r12 = v39911;

    // 0x1414b2f07: mov rdx, r12
    rdx = v39933;

    // 0x1414b2f0a: xor rdx, rax
    rdx = t31;

    // 0x1414b2f0d: imul rdx, rax
    rdx = t32;

    // 0x1414b2f11: mov rcx, rdx
    rcx = v39951;

    // 0x1414b2f14: shr rcx, 0x3c
    rcx = t33;

    // 0x1414b2f18: mov r10, rdx
    r10 = v39951;

    // 0x1414b2f1b: shr r10, 0x20
    r10 = t34;

    // 0x1414b2f1f: shr r10, cl
    r10 = t35;

    // 0x1414b2f22: xor r10, rdx
    r10 = t36;

    // 0x1414b2f25: imul r10, rax
    r10 = t37;

    // 0x1414b2f33: mov rsi, r12
    rsi = v39933;

    // 0x1414b2f36: xor rsi, rdx
    rsi = t38;

    // 0x1414b2f39: imul rsi, rdx
    rsi = t39;

    // 0x1414b2f3d: mov rcx, rsi
    rcx = v40002;

    // 0x1414b2f40: shr rcx, 0x3c
    rcx = t40;

    // 0x1414b2f44: mov rax, rsi
    rax = v40002;

    // 0x1414b2f47: shr rax, 0x20
    rax = t41;

    // 0x1414b2f4b: shr rax, cl
    rax = t42;

    // 0x1414b2f4e: xor rax, rsi
    rax = t43;

    // 0x1414b2f51: imul rax, rdx
    rax = t44;

    // 0x1414b2f55: mov rcx, rax
    rcx = v40038;

    // 0x1414b2f63: add r8, qword ptr [rbp - 0xd8]
    r8 = t45;

    // 0x1414b2f89: mov rdx, rbx
    rdx = v39773;

    // 0x1414b2f8c: mov rax, qword ptr [rbp - 0x48]
    rax = v37823;

    // 0x1414b2f93: mov r11, rdx
    r11 = v40106;

    // 0x1414b2faa: xor r10, rcx
    r10 = t46;

    // 0x1414b2fad: mov rdx, rcx
    rdx = v40042;

    // 0x1414b2fbc: xor rdi, r10
    rdi = t47;

    // 0x1414b2fbf: sete cl
    rcx = t48;

    // 0x1414b2fd3: mov rbx, r12
    rbx = v39933;

    // 0x1414b2fd6: xor rbx, r10
    rbx = t49;

    // 0x1414b2fd9: imul rbx, r10
    rbx = t50;

    // 0x1414b2fdd: mov rcx, rbx
    rcx = v40186;

    // 0x1414b2fe0: shr rcx, 0x3c
    rcx = t51;

    // 0x1414b2fe4: mov r14, rbx
    r14 = v40186;

    // 0x1414b2fe7: shr r14, 0x20
    r14 = t52;

    // 0x1414b2feb: shr r14, cl
    r14 = t53;

    // 0x1414b2fee: xor r14, rbx
    r14 = t54;

    // 0x1414b2ff1: imul r14, r10
    r14 = t55;

    // 0x1414b2ff5: xor r14, rdx
    r14 = t56;

    // 0x1414b3009: xor r10, r14
    r10 = t57;

    // 0x1414b3016: mov r9, r12
    r9 = v39933;

    // 0x1414b3019: xor r9, rbx
    r9 = t58;

    // 0x1414b301c: imul r9, rbx
    r9 = t59;

    // 0x1414b3020: mov rcx, r9
    rcx = v40264;

    // 0x1414b3023: shr rcx, 0x3c
    rcx = t60;

    // 0x1414b3027: mov r14, r9
    r14 = v40264;

    // 0x1414b302a: shr r14, 0x20
    r14 = t61;

    // 0x1414b302e: shr r14, cl
    r14 = t62;

    // 0x1414b3031: xor r14, r9
    r14 = t63;

    // 0x1414b3034: imul r14, rbx
    r14 = t64;

    // 0x1414b3038: xor r14, rdx
    r14 = t65;

    // 0x1414b3045: xor rdx, r14
    rdx = t66;

    // 0x1414b3048: or rdx, r10
    rdx = t67;

    // 0x1414b3055: or rdi, rdx
    rdi = t68;

    // 0x1414b3058: setne r14b
    r14 = t69;

    // 0x1414b3060: imul rdi, r14
    rdi = t70;

    // 0x1414b3072: mov r10, rax
    r10 = v40104;

    // 0x1414b307b: sub r8, rdi
    r8 = t71;

    // 0x1414b3081: add rsi, rdi
    rsi = t72;

    // 0x1414b3084: mov r15, qword ptr [rbp - 0x90]
    r15 = v38216;

    // 0x1414b308b: imul r8, r15
    r8 = v40391;

    // 0x1414b308f: add rsi, r8
    rsi = t73;

    // 0x1414b309c: movzx eax, word ptr [rdi + rsi]
    rax = t74;

    // 0x1414b30ae: mov rax, r13
    rax = v39544;

    // 0x1414b30cf: mov rdi, rcx
    rdi = v40375;

    // 0x1414b30f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v38279;

    // 0x1414b3128: mov r8, rcx
    r8 = v40375;

    // 0x1414b3142: add rdi, r9
    rdi = v40610;

    // 0x1414b3185: add rdi, r8
    rdi = v40683;

    // 0x1414b31cb: mov r11, qword ptr [rbp - 0xd0]
    r11 = v39837;

    // 0x1414b31d5: mov r8, r10
    r8 = v40373;

    // 0x1414b31ec: imul rdi, r14
    rdi = t75;

    // 0x1414b31f0: sub r8, rdi
    r8 = t76;

    // 0x1414b31fd: add r9, r8
    r9 = t77;

    // 0x1414b320d: sub rsi, rdi
    rsi = t78;

    // 0x1414b3210: add rcx, rdi
    rcx = t79;

    // 0x1414b3213: imul r9, r15
    r9 = v40805;

    // 0x1414b3217: sub rsi, r9
    rsi = t80;

    // 0x1414b321a: add rcx, r9
    rcx = t81;

    // 0x1414b3221: add rcx, rsi
    rcx = v40859;

    // 0x1414b322c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v40433;

    // 0x1414b3230: sub esi, edx
    rsi = t82;

    // 0x1414b3232: add esi, 0x5643
    rsi = t83;

    // 0x1414b3238: imul esi, r15d
    rsi = t83;

    // 0x1414b323c: mov r13, r15
    r13 = v40415;

    // 0x1414b323f: add esi, edx
    rsi = t84;

    // 0x1414b3259: mov r8, rax
    r8 = v40448;

    // 0x1414b327c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v40106;

    // 0x1414b32b5: mov r10, r11
    r10 = v40751;

    // 0x1414b32d2: imul r9, rbx
    r9 = v41012;

    // 0x1414b32f7: imul rdi, r13
    rdi = v41093;

    // 0x1414b330b: imul rcx, rbx
    rcx = v41103;

    // 0x1414b3315: mov r10, qword ptr [rbp - 0x28]
    r10 = v38279;

    // 0x1414b331d: add r14, rdx
    r14 = v41145;

    // 0x1414b3351: imul rsi, r13
    rsi = v41206;

    // 0x1414b338c: add rdx, rdi
    rdx = v41271;

    // 0x1414b33a0: mov rax, qword ptr [rbp - 0x58]
    rax = v40433;

    // 0x1414b33a4: mov rdi, rax
    rdi = v41304;

    // 0x1414b33a7: xor rdi, rsi
    rdi = t85;

    // 0x1414b33aa: imul rdi, rsi
    rdi = t86;

    // 0x1414b33ae: mov rcx, rdi
    rcx = v41315;

    // 0x1414b33b1: shr rcx, 0x3c
    rcx = t87;

    // 0x1414b33b5: mov rdx, rdi
    rdx = v41315;

    // 0x1414b33b8: shr rdx, 0x20
    rdx = t88;

    // 0x1414b33bc: shr rdx, cl
    rdx = t89;

    // 0x1414b33bf: xor rdx, rdi
    rdx = t90;

    // 0x1414b33cc: mov r9, rax
    r9 = v41304;

    // 0x1414b33cf: xor r9, rdi
    r9 = t91;

    // 0x1414b33d2: imul r9, rdi
    r9 = t92;

    // 0x1414b33d6: mov rcx, r9
    rcx = v41362;

    // 0x1414b33d9: shr rcx, 0x3c
    rcx = t93;

    // 0x1414b33dd: mov r14, r9
    r14 = v41362;

    // 0x1414b33e0: shr r14, 0x20
    r14 = t94;

    // 0x1414b33e4: shr r14, cl
    r14 = t95;

    // 0x1414b33e7: imul rdx, rsi
    rdx = t96;

    // 0x1414b33eb: xor r14, r9
    r14 = t97;

    // 0x1414b33ee: imul r14, rdi
    r14 = t98;

    // 0x1414b33f2: xor rdx, r14
    rdx = t99;

    // 0x1414b33ff: mov rdi, rax
    rdi = v41304;

    // 0x1414b3402: xor rdi, rsi
    rdi = t100;

    // 0x1414b3405: imul rdi, rsi
    rdi = t101;

    // 0x1414b3409: mov rcx, rdi
    rcx = v41424;

    // 0x1414b340c: shr rcx, 0x3c
    rcx = t102;

    // 0x1414b3410: mov r9, rdi
    r9 = v41424;

    // 0x1414b3413: shr r9, 0x20
    r9 = t103;

    // 0x1414b3417: shr r9, cl
    r9 = t104;

    // 0x1414b3424: xor rcx, rdx
    rcx = t105;

    // 0x1414b3427: xor r9, rdi
    r9 = t106;

    // 0x1414b342a: imul r9, rsi
    r9 = t107;

    // 0x1414b342e: xor r9, r14
    r9 = t108;

    // 0x1414b343b: xor rsi, r9
    rsi = t109;

    // 0x1414b3444: or rsi, rcx
    rsi = t110;

    // 0x1414b3447: sete dl
    rdx = t111;

    // 0x1414b3454: mov rdi, rax
    rdi = v41304;

    // 0x1414b3457: mov r11, rax
    r11 = v41304;

    // 0x1414b345a: xor rdi, rsi
    rdi = t112;

    // 0x1414b345d: imul rdi, rsi
    rdi = t113;

    // 0x1414b3461: mov rcx, rdi
    rcx = v41522;

    // 0x1414b3464: shr rcx, 0x3c
    rcx = t114;

    // 0x1414b3468: mov r9, rdi
    r9 = v41522;

    // 0x1414b346b: shr r9, 0x20
    r9 = t115;

    // 0x1414b346f: shr r9, cl
    r9 = t116;

    // 0x1414b3472: xor r9, rdi
    r9 = t117;

    // 0x1414b3475: imul r9, rsi
    r9 = t118;

    // 0x1414b3479: xor r9, r14
    r9 = t119;

    // 0x1414b348e: sete al
    rax = t120;

    // 0x1414b3491: and eax, edx
    rax = t121;

    // 0x1414b3493: mov rdi, rax
    rdi = v41584;

    // 0x1414b3499: mov rdx, r13
    rdx = v40912;

    // 0x1414b34ae: mov rdx, qword ptr [rbp - 0x80]
    rdx = v38665;

    // 0x1414b34e2: mov rbx, r8
    rbx = v40932;

    // 0x1414b34e5: mov r13, r9
    r13 = v41653;

    // 0x1414b34eb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v39798;

    // 0x1414b34ef: sub rcx, r9
    rcx = t122;

    // 0x1414b34fc: add rcx, r8
    rcx = t123;

    // 0x1414b3503: mov r8, rdi
    r8 = v41591;

    // 0x1414b3506: mov r9, rdi
    r9 = v41591;

    // 0x1414b350d: imul r8, rcx
    r8 = t124;

    // 0x1414b3518: mov rcx, r13
    rcx = v41675;

    // 0x1414b351b: sub rcx, r8
    rcx = t125;

    // 0x1414b351e: add rsi, rcx
    rsi = t126;

    // 0x1414b3521: mov rcx, rdx
    rcx = v41625;

    // 0x1414b3524: mov rdi, rdx
    rdi = v41625;

    // 0x1414b352b: or rcx, rax
    rcx = v41597;

    // 0x1414b3532: mov r10, rax
    r10 = v41597;

    // 0x1414b3539: imul rsi, rcx
    rsi = v41754;

    // 0x1414b3544: sub r13, rsi
    r13 = t127;

    // 0x1414b354e: add r13, qword ptr [r15 + rax]
    r13 = t128;

    // 0x1414b355c: xor r12, rdx
    r12 = t129;

    // 0x1414b355f: imul r12, rdx
    r12 = t130;

    // 0x1414b3563: mov rcx, r12
    rcx = v41850;

    // 0x1414b3566: shr rcx, 0x3c
    rcx = t131;

    // 0x1414b356a: mov rsi, r12
    rsi = v41850;

    // 0x1414b356d: shr rsi, 0x20
    rsi = t132;

    // 0x1414b3571: shr rsi, cl
    rsi = t133;

    // 0x1414b3574: xor rsi, r12
    rsi = t134;

    // 0x1414b3577: imul rsi, rdx
    rsi = t135;

    // 0x1414b357b: xor rsi, qword ptr [rbp - 0x110]
    rsi = t136;

    // 0x1414b358c: add rax, rsi
    rax = t137;

    // 0x1414b3599: sete cl
    rcx = t138;

    // 0x1414b359c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v40162;

    // 0x1414b35a3: and edx, ecx
    rdx = t139;

    // 0x1414b35a5: imul rdx, rax
    rdx = t140;

    // 0x1414b35a9: mov r8, rdx
    r8 = v41934;

    // 0x1414b35b6: mov rdx, r11
    rdx = v41513;

    // 0x1414b35b9: xor rdx, rax
    rdx = t141;

    // 0x1414b35bc: imul rdx, rax
    rdx = t142;

    // 0x1414b35c0: mov rcx, rdx
    rcx = v41951;

    // 0x1414b35c3: shr rcx, 0x3c
    rcx = t143;

    // 0x1414b35c7: mov rsi, rdx
    rsi = v41951;

    // 0x1414b35ca: shr rsi, 0x20
    rsi = t144;

    // 0x1414b35ce: shr rsi, cl
    rsi = t145;

    // 0x1414b35d1: xor rsi, rdx
    rsi = t146;

    // 0x1414b35d4: imul rsi, rax
    rsi = t147;

    // 0x1414b35d8: xor rsi, r14
    rsi = t148;

    // 0x1414b35e2: mov rcx, rsi
    rcx = v41991;

    // 0x1414b35e5: sub rcx, r8
    rcx = t149;

    // 0x1414b35f2: add rdx, rcx
    rdx = t150;

    // 0x1414b35f5: imul rdx, r9
    rdx = t151;

    // 0x1414b35f9: add rdx, r8
    rdx = t152;

    // 0x1414b3606: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v38504;

    // 0x1414b360d: xor rsi, rax
    rsi = v42041;

    // 0x1414b3614: mov rcx, rsi
    rcx = v42052;

    // 0x1414b361b: mov r8, rsi
    r8 = v42052;

    // 0x1414b363a: sub r9, rdx
    r9 = t153;

    // 0x1414b363d: imul r9, r10
    r9 = v42101;

    // 0x1414b3641: sub r8, rdx
    r8 = t154;

    // 0x1414b3644: sub r8, r9
    r8 = t155;

    // 0x1414b3651: add r11, r8
    r11 = t156;

    // 0x1414b3658: lea rax, [r9 + r11]
    rax = v42109;

    // 0x1414b366a: sub r15, rax
    r15 = t157;

    // 0x1414b366d: sub r15, rdx
    r15 = t158;

    // 0x1414b367a: mov r12, qword ptr [rbp - 0x30]
    r12 = v39027;

    // 0x1414b367e: mov r8, r12
    r8 = v42176;

    // 0x1414b3681: xor r8, rax
    r8 = v42174;

    // 0x1414b3688: mov rcx, r8
    rcx = v42187;

    // 0x1414b368f: mov rsi, r8
    rsi = v42187;

    // 0x1414b36b0: mov r14, rbx
    r14 = v41671;

    // 0x1414b36b3: mov rax, qword ptr [rbp - 0x28]
    rax = v38279;

    // 0x1414b36c4: mov rcx, rsi
    rcx = v42227;

    // 0x1414b36c7: sub rcx, rdx
    rcx = t159;

    // 0x1414b36ca: sub rcx, r9
    rcx = t160;

    // 0x1414b36cd: sub rcx, r11
    rcx = v42285;

    // 0x1414b36d0: sub rcx, r15
    rcx = v42293;

    // 0x1414b36dd: add rdi, rcx
    rdi = t161;

    // 0x1414b36e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v41031;

    // 0x1414b36f3: mov r10, qword ptr [rbp - 0x78]
    r10 = v39223;

    // 0x1414b3708: mov rax, r12
    rax = v42176;

    // 0x1414b370b: xor rax, rbx
    rax = v42357;

    // 0x1414b3712: mov rcx, rax
    rcx = v42368;

    // 0x1414b3719: mov r12, rax
    r12 = v42368;

    // 0x1414b3720: shr r12, cl
    r12 = v42383;

    // 0x1414b3738: sub r12, rdx
    r12 = t162;

    // 0x1414b373b: sub r12, r9
    r12 = t163;

    // 0x1414b373e: sub r12, r11
    r12 = v42441;

    // 0x1414b3745: sub r12, r15
    r12 = v42449;

    // 0x1414b3748: sub r12, rdi
    r12 = v42461;

    // 0x1414b3755: add rax, r12
    rax = t164;

    // 0x1414b3758: add rdx, qword ptr [rbp - 0xe8]
    rdx = t165;

    // 0x1414b375f: add rdx, qword ptr [rbp - 0x40]
    rdx = t166;

    // 0x1414b3763: add rdx, r15
    rdx = v42495;

    // 0x1414b3766: add rdx, rdi
    rdx = v42503;

    // 0x1414b3773: add rcx, rdx
    rcx = t167;

    // 0x1414b377a: add rcx, rax
    rcx = v42521;

    // 0x1414b3781: mov rbx, qword ptr [rbp - 0x20]
    rbx = v41591;

    // 0x1414b3785: imul rbx, qword ptr [rbp - 0x70]
    rbx = t168;

    // 0x1414b3797: mov rcx, qword ptr [rbp - 0x148]
    rcx = v39340;

    // 0x1414b379e: add rcx, rbx
    rcx = t169;

    // 0x1414b37a1: sub rax, rcx
    rax = t170;

    // 0x1414b37ae: add r10, rax
    r10 = t171;

    // 0x1414b37bb: mov r9, qword ptr [rbp - 0x30]
    r9 = v39027;

    // 0x1414b37bf: mov rdx, r9
    rdx = v42597;

    // 0x1414b37c2: xor rdx, rax
    rdx = v42595;

    // 0x1414b37c9: mov rcx, rdx
    rcx = v42608;

    // 0x1414b37d0: mov rsi, rdx
    rsi = v42608;

    // 0x1414b37e4: mov r8, r9
    r8 = v42597;

    // 0x1414b37e7: xor r8, rdi
    r8 = v42637;

    // 0x1414b37ee: mov rcx, r8
    rcx = v42648;

    // 0x1414b37f5: mov r12, r8
    r12 = v42648;

    // 0x1414b382e: mov rax, rdx
    rax = v42728;

    // 0x1414b3831: mov r14, qword ptr [rbp - 0x38]
    r14 = v39824;

    // 0x1414b3835: and rax, r14
    rax = t172;

    // 0x1414b3838: add rax, rax
    rax = t173;

    // 0x1414b383b: lea rcx, [rdx + r14]
    rcx = t174;

    // 0x1414b383f: mov rsi, rcx
    rsi = v42755;

    // 0x1414b3842: sub rcx, rax
    rcx = t175;

    // 0x1414b3845: mov rdi, r14
    rdi = v42738;

    // 0x1414b3848: shr rdi, 0x29
    rdi = t176;

    // 0x1414b384c: mov r8, rdx
    r8 = v42728;

    // 0x1414b3853: and edi, edx
    rdi = t177;

    // 0x1414b3855: imul r10, qword ptr [rbp - 0x18]
    r10 = v42587;

    // 0x1414b385a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v39381;

    // 0x1414b3861: sub r11, r10
    r11 = t178;

    // 0x1414b3864: sub r11, rbx
    r11 = t179;

    // 0x1414b3867: lea rdx, [r11 + r9]
    rdx = v42807;

    // 0x1414b386b: mov r15, qword ptr [rbp - 0x48]
    r15 = v42258;

    // 0x1414b387d: mov r12, r14
    r12 = v42738;

    // 0x1414b3880: and r12, r9
    r12 = t180;

    // 0x1414b3883: and rsi, r9
    rsi = t181;

    // 0x1414b3886: mov rax, r14
    rax = v42738;

    // 0x1414b3889: shr rax, 0x2a
    rax = t182;

    // 0x1414b3894: adc r8d, eax
    r8 = t183;

    // 0x1414b3897: and rcx, r9
    rcx = t184;

    // 0x1414b389d: sbb r8d, edi
    r8 = t185;

    // 0x1414b38a0: shl r8, 0x2a
    r8 = t186;

    // 0x1414b38a4: or r8, rcx
    r8 = t187;

    // 0x1414b38b1: imul rsi, r8
    rsi = t188;

    // 0x1414b38b5: add rsi, r11
    rsi = t189;

    // 0x1414b38c9: mov rax, qword ptr [rbp - 0x70]
    rax = v39402;

    // 0x1414b38cd: sub rax, r10
    rax = t190;

    // 0x1414b38d0: sub rax, rbx
    rax = t191;

    // 0x1414b38d3: add rbx, rcx
    rbx = t192;

    // 0x1414b38d6: add rbx, r10
    rbx = t193;

    // 0x1414b38d9: sub rsi, rdx
    rsi = v42918;

    // 0x1414b38dc: sub rax, rdx
    rax = v42946;

    // 0x1414b38df: add rbx, rdx
    rbx = v42962;

    // 0x1414b38e2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v42321;

    // 0x1414b38ea: sub rax, rsi
    rax = v42978;

    // 0x1414b38ed: add rbx, rsi
    rbx = v42986;

    // 0x1414b38f0: mov r14, qword ptr [rbp - 0x78]
    r14 = v42397;

    // 0x1414b38f8: add rbx, rax
    rbx = v43008;

    // 0x1414b38ff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v41729;

    // 0x1414b3906: sub r13, rdi
    r13 = t194;

    // 0x1414b3913: add r13, rax
    r13 = t195;

    // 0x1414b3916: mov rax, qword ptr [rbp - 0x60]
    rax = v41695;

    // 0x1414b391a: mov r10, qword ptr [rbp - 0x100]
    r10 = v41808;

    // 0x1414b3921: sub rax, r10
    rax = t196;

    // 0x1414b3924: sub rax, rdi
    rax = t197;

    // 0x1414b3927: mov r9, rax
    r9 = v43073;

    // 0x1414b392a: add rdi, qword ptr [rbp - 0x90]
    rdi = t198;

    // 0x1414b3931: add rdi, r10
    rdi = t199;

    // 0x1414b3938: sub r9, r13
    r9 = v43081;

    // 0x1414b393b: add rdi, r13
    rdi = v43091;

    // 0x1414b3948: add r11, rdi
    r11 = t200;

    // 0x1414b394b: mov rdi, r14
    rdi = v43016;

    // 0x1414b394e: or rdi, rdx
    rdi = v42994;

    // 0x1414b3955: add r11, r9
    r11 = v43121;

    // 0x1414b395f: mov rbx, rdi
    rbx = v43131;

    // 0x1414b3962: or rbx, r15
    rbx = v42817;

    // 0x1414b396c: mov r12, r15
    r12 = v42817;

    // 0x1414b396f: or rbx, qword ptr [rbp - 0x50]
    rbx = v41597;

    // 0x1414b3973: or rbx, qword ptr [rbp - 0x80]
    rbx = v43183;

    // 0x1414b3977: mov r10, qword ptr [rbp - 0x20]
    r10 = v41591;

    // 0x1414b397b: or rbx, r10
    rbx = t201;

    // 0x1414b397e: mov rax, qword ptr [rbp - 0xc0]
    rax = v39423;

    // 0x1414b3985: imul rax, rbx
    rax = t202;

    // 0x1414b3989: add rax, rcx
    rax = t203;

    // 0x1414b3993: mov rax, qword ptr [rbp - 0x150]
    rax = v39811;

    // 0x1414b399a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v40517;

    // 0x1414b39a1: sub rcx, rax
    rcx = t204;

    // 0x1414b39a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v41777;

    // 0x1414b39a8: imul rcx, r11
    rcx = v43235;

    // 0x1414b39ac: mov r15, qword ptr [rbp - 0x30]
    r15 = v39027;

    // 0x1414b39b0: mov r13, r15
    r13 = v43249;

    // 0x1414b39b3: sub r13, rax
    r13 = t205;

    // 0x1414b39b6: sub r13, rcx
    r13 = t206;

    // 0x1414b39bd: add r13, rcx
    r13 = v43245;

    // 0x1414b39c0: add rax, r13
    rax = t207;

    // 0x1414b39c3: neg r13
    r13 = t208;

    // 0x1414b39ce: add r13, rax
    r13 = v43281;

    // 0x1414b39d1: mov rax, qword ptr [rbp - 0x1c0]
    rax = v38748;

    // 0x1414b39d8: mov rsi, qword ptr [rbp - 0x138]
    rsi = v40474;

    // 0x1414b39df: or rax, rsi
    rax = v43322;

    // 0x1414b39e2: or rax, qword ptr [rbp - 0x1d0]
    rax = v43324;

    // 0x1414b39e9: or rax, r14
    rax = v43331;

    // 0x1414b39ec: or rax, qword ptr [rbp - 0x1c8]
    rax = v43338;

    // 0x1414b39f3: mov rcx, rax
    rcx = v43345;

    // 0x1414b3a00: imul rax, r8
    rax = t209;

    // 0x1414b3a0e: imul r9, r8
    r9 = t210;

    // 0x1414b3a12: add r9, qword ptr [rbp - 0x38]
    r9 = t211;

    // 0x1414b3a16: imul r9, rcx
    r9 = v43366;

    // 0x1414b3a1a: add r9, rax
    r9 = t212;

    // 0x1414b3a2b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v39850;

    // 0x1414b3a32: sub rdx, rax
    rdx = t213;

    // 0x1414b3a3f: add rcx, rdx
    rcx = t214;

    // 0x1414b3a49: or rdx, rsi
    rdx = v43322;

    // 0x1414b3a4c: or rdx, rdi
    rdx = v43424;

    // 0x1414b3a4f: imul rdx, rcx
    rdx = v43407;

    // 0x1414b3a60: add rcx, rdx
    rcx = t215;

    // 0x1414b3a67: mov rdi, qword ptr [rbp - 0x58]
    rdi = v40433;

    // 0x1414b3a6b: sub r15, rdi
    r15 = t216;

    // 0x1414b3a6e: mov rax, qword ptr [rbp - 0x130]
    rax = v40352;

    // 0x1414b3a75: or rax, r10
    rax = t217;

    // 0x1414b3a78: imul rax, r15
    rax = t218;

    // 0x1414b3a7c: add rdi, rax
    rdi = t219;

    // 0x1414b3a7f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v38504;

    // 0x1414b3a86: sub r8, rdi
    r8 = t220;

    // 0x1414b3a89: imul r8, r11
    r8 = v43504;

    // 0x1414b3a8d: add rax, r8
    rax = t221;

    // 0x1414b3a90: sub r15, rax
    r15 = t222;

    // 0x1414b3aa2: mov rcx, r15
    rcx = v43524;

    // 0x1414b3aa9: sub rax, rdi
    rax = t223;

    // 0x1414b3aac: sub rax, r8
    rax = t224;

    // 0x1414b3aaf: sub rax, rcx
    rax = v43552;

    // 0x1414b3abc: add rdx, rax
    rdx = t225;

    // 0x1414b3abf: add r8, rdi
    r8 = t226;

    // 0x1414b3ac2: sub r15, rcx
    r15 = v43524;

    // 0x1414b3ac5: add r8, rcx
    r8 = v43578;

    // 0x1414b3acd: sub r15, rdx
    r15 = v43586;

    // 0x1414b3ad0: add r8, rdx
    r8 = v43594;

    // 0x1414b3ad7: add r8, r15
    r8 = v43614;

    // 0x1414b3ada: imul rbx, qword ptr [rbp - 0x178]
    rbx = t227;

    // 0x1414b3af7: add rbx, rax
    rbx = t228;

    // 0x1414b3aff: mov rdi, qword ptr [rbp - 0x38]
    rdi = v39824;

    // 0x1414b3b03: mov r11d, edi
    r11 = t229;

    // 0x1414b3b06: and r11d, edx
    r11 = t230;

    // 0x1414b3b09: mov eax, edi
    rax = t231;

    // 0x1414b3b0b: and eax, 0x113f0dc
    rax = t232;

    // 0x1414b3b10: add eax, eax
    rax = t233;

    // 0x1414b3b12: lea ecx, [rdi + 0x313f0dc]
    rcx = t234;

    // 0x1414b3b18: and ecx, edx
    rcx = t235;

    // 0x1414b3b1a: neg eax
    rax = t236;

    // 0x1414b3b1c: add eax, edi
    rax = t237;

    // 0x1414b3b1e: add eax, 0x313f0dc
    rax = t238;

    // 0x1414b3b23: and eax, edx
    rax = t239;

    // 0x1414b3b25: mov r15, rdi
    r15 = v43669;

    // 0x1414b3b28: shr r15, 0x1a
    r15 = t240;

    // 0x1414b3b2c: mov r12d, r15d
    r12 = t241;

    // 0x1414b3b2f: and r12d, edx
    r12 = t242;

    // 0x1414b3b32: shr rdi, 0x19
    rdi = t243;

    // 0x1414b3b36: and edi, 0x2917e2d
    rdi = t244;

    // 0x1414b3b40: seta sil
    rsi = t245;

    // 0x1414b3b4e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v41159;

    // 0x1414b3b55: mov rdx, qword ptr [rbp - 0x120]
    rdx = v41283;

    // 0x1414b3b63: adc r15d, 0x148bf16
    r15 = t246;

    // 0x1414b3b6a: mov r11d, r15d
    r11 = t246;

    // 0x1414b3b6d: sub r11d, edi
    r11 = t247;

    // 0x1414b3b70: sub r11d, esi
    r11 = t248;

    // 0x1414b3b73: mov ecx, r11d
    rcx = t248;

    // 0x1414b3b76: shl r11, 0x1a
    r11 = t249;

    // 0x1414b3b7a: or r11, rax
    r11 = t250;

    // 0x1414b3b82: and ecx, eax
    rcx = t251;

    // 0x1414b3b84: and r15d, eax
    r15 = t252;

    // 0x1414b3b87: mov rax, qword ptr [rbp - 0x38]
    rax = v39824;

    // 0x1414b3b8b: mov rdx, rax
    rdx = v43888;

    // 0x1414b3b8e: shr rdx, 0x34
    rdx = t253;

    // 0x1414b3b92: shr rax, 0x33
    rax = t254;

    // 0x1414b3b96: and eax, 0x54a
    rax = t255;

    // 0x1414b3b9b: mov r10, rax
    r10 = v43907;

    // 0x1414b3ba3: seta al
    rax = t256;

    // 0x1414b3ba6: add edi, esi
    rdi = t257;

    // 0x1414b3ba8: neg edi
    rdi = t258;

    // 0x1414b3bb2: sete cl
    rcx = t259;

    // 0x1414b3bb5: and ecx, esi
    rcx = t260;

    // 0x1414b3bb7: or ecx, eax
    rcx = t261;

    // 0x1414b3bb9: or ecx, r10d
    rcx = t262;

    // 0x1414b3bbf: mov r12, qword ptr [rbp - 0x168]
    r12 = v37603;

    // 0x1414b3bc6: mov r10, qword ptr [rbp - 0x28]
    r10 = v42533;

    // 0x1414b3bce: mov rax, qword ptr [rbp - 0x70]
    rax = v43022;

    // 0x1414b3bd7: mov rax, qword ptr [rbp - 0xa8]
    rax = v43142;

    // 0x1414b3be3: mov rax, qword ptr [rbp - 0xc0]
    rax = v43212;

    // 0x1414b3bfc: mov rax, qword ptr [rbp - 0x68]
    rax = v43452;

    // 0x1414b3c18: adc dx, 0
    rdx = t263;

    // 0x1414b3c1c: sub edx, ecx
    rdx = t264;

    // 0x1414b3c28: and rcx, r11
    rcx = t265;

    // 0x1414b3c2b: add edx, 0xaa5
    rdx = t266;

    // 0x1414b3c31: shl rdx, 0x34
    rdx = t267;

    // 0x1414b3c35: or rcx, rdx
    rcx = t268;

    // 0x1414b3c38: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v43163;

    // 0x1414b3c3f: or rdx, qword ptr [rbp - 0x1b0]
    rdx = v39615;

    // 0x1414b3c46: mov r8, qword ptr [rbp - 0x188]
    r8 = v39863;

    // 0x1414b3c4d: mov rax, r8
    rax = v44168;

    // 0x1414b3c50: sub rax, rcx
    rax = t269;

    // 0x1414b3c57: add rax, rcx
    rax = v44152;

    // 0x1414b3c62: mov rsi, qword ptr [rbp - 0x198]
    rsi = v39754;

    // 0x1414b3c69: mov rdx, qword ptr [rbp - 0x190]
    rdx = v39876;

    // 0x1414b3c74: mov rax, qword ptr [rbp - 0x160]
    rax = v39731;

    // 0x1414b3c7e: add rdx, rsi
    rdx = v44207;

    // 0x1414b3c81: add rdx, qword ptr [rbp - 0x170]
    rdx = v40044;

    // 0x1414b3ca2: mov rax, qword ptr [rbp - 0x20]
    rax = v41591;

    // 0x1414b3ca6: imul rsi, rax
    rsi = t270;

    // 0x1414b3cb4: imul r11, rax
    r11 = t271;

    // 0x1414b3cb8: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v40059;

    // 0x1414b3cbf: imul rax, rdi
    rax = t272;

    // 0x1414b3cc3: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v39466;

    // 0x1414b3cca: add rcx, rdx
    rcx = t273;

    // 0x1414b3ccd: sub rcx, rax
    rcx = t274;

    // 0x1414b3cd0: imul rcx, qword ptr [rbp - 0x18]
    rcx = v44286;

    // 0x1414b3cd5: add rdx, r8
    rdx = t275;

    // 0x1414b3cd8: sub rdx, rax
    rdx = t276;

    // 0x1414b3cdb: sub rdx, rcx
    rdx = t277;

    // 0x1414b3cde: mov r9, qword ptr [rbp - 0x48]
    r9 = v42258;

    // 0x1414b3ce6: sub rdi, rax
    rdi = t278;

    // 0x1414b3ce9: sub rdi, rcx
    rdi = t279;

    // 0x1414b3cec: sub rdi, rdx
    rdi = v44336;

    // 0x1414b3cf4: add rax, qword ptr [rbp - 0x30]
    rax = t280;

    // 0x1414b3cf8: add rax, rcx
    rax = t281;

    // 0x1414b3cfb: add rax, rdx
    rax = v44364;

    // 0x1414b3cfe: add rax, rdi
    rax = v44372;

    // 0x1414b3d09: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v39710;

    // 0x1414b3d10: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v39889;

    // 0x1414b3d1b: mov rax, qword ptr [rbp - 0x1a8]
    rax = v39689;

    // 0x1414b3d25: add rdx, rcx
    rdx = v44403;

    // 0x1414b3d28: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v40078;

    // 0x1414b3d3f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v41991;

    // 0x1414b3d46: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v42227;

    // 0x1414b3d4d: sub rdx, rcx
    rdx = t282;

    // 0x1414b3d5a: add rax, rdx
    rax = t283;

    // 0x1414b3d5d: add rcx, qword ptr [rbp - 0xe8]
    rcx = t284;

    // 0x1414b3d64: mov rdx, rcx
    rdx = v44474;

    // 0x1414b3d71: add rcx, rdx
    rcx = t285;

    // 0x1414b3d74: mov r8, qword ptr [rbp - 0x10]
    r8 = v42321;

    // 0x1414b3d7c: add rcx, rax
    rcx = v44486;

    // 0x1414b3d91: add rax, r11
    rax = t286;

    // 0x1414b3d94: imul rax, qword ptr [rbp - 0x50]
    rax = v44521;

    // 0x1414b3d99: sub r11, rax
    r11 = t287;

    // 0x1414b3da6: add rcx, r11
    rcx = t288;

    // 0x1414b3dae: sub r11, rcx
    r11 = v44533;

    // 0x1414b3dbb: add rdx, r11
    rdx = t289;

    // 0x1414b3dc2: sub r11, rdx
    r11 = v44555;

    // 0x1414b3dcf: add rdi, r11
    rdi = t290;

    // 0x1414b3dd6: sub r11, rdi
    r11 = v44577;

    // 0x1414b3de3: add r8, r11
    r8 = t291;

    // 0x1414b3deb: add rsi, qword ptr [rbp - 0xd0]
    rsi = t292;

    // 0x1414b3df2: add rsi, rax
    rsi = t293;

    // 0x1414b3df5: add rsi, rcx
    rsi = v44629;

    // 0x1414b3df8: add rsi, rdx
    rsi = v44637;

    // 0x1414b3dfb: add rsi, rdi
    rsi = v44645;

    // 0x1414b3dfe: add rsi, r8
    rsi = v44653;

    // 0x1414b3e0b: add rax, rsi
    rax = t294;

    // 0x1414b3e0e: add rax, r10
    rax = t295;

    // 0x1414b3e18: pop rbp
    rbp = v37796;

    // 0x140485ab3: mov rsp, r12
    rsp = v43999;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v44014;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v44027;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v44040;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v43312;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v43378;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v44075;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v43626;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v43659;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v44184;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v44380;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccf19: mov rbx, r8
    rbx = v44719;

    // 0x1400ccf1c: mov rsi, rcx
    rsi = v44713;

    // 0x1400ccf29: mov r12, rdx
    r12 = v44769;

    // 0x1400ccf2c: imul r12, rax
    r12 = t296;

    // 0x1400ccf30: mov r9, r12
    r9 = v44903;

    // 0x1400ccf33: shr r9, 0x20
    r9 = t297;

    // 0x1400ccf37: mov rcx, r12
    rcx = v44903;

    // 0x1400ccf3a: shr rcx, 0x3c
    rcx = t298;

    // 0x1400ccf3e: shr r9, cl
    r9 = t299;

    // 0x1400ccf44: sete cl
    rcx = t300;

    // 0x1400ccf4a: sete r8b
    r8 = t301;

    // 0x1400ccf4e: or r8b, cl
    r8 = t302;

    // 0x1400ccf57: xor r12, r9
    r12 = t303;

    // 0x1400ccf5a: imul r12, rax
    r12 = t304;

    // 0x1400ccf5e: xor r12, rdx
    r12 = t305;

    // 0x1400ccf61: movabs r8, 0xcd93eb846cfec514
    r8 = 0xcd93eb846cfec514;

    // 0x1400ccf75: movabs r9, 0x14cafff027f6aab2
    r9 = 0x14cafff027f6aab2;

    // 0x1400ccf7f: lea r15, [rbx + rsi]
    r15 = t306;

    // 0x1400ccf8d: imul rax, r12
    rax = t307;

    // 0x1400ccf9b: xor rbp, rax
    rbp = t308;

    // 0x1400ccfe7: mov r13, rsi
    r13 = v44897;

    // 0x1400ccfed: mov rcx, qword ptr [rsp + 0x20]
    rcx = v44769;

    // 0x1400cd002: imul rax, r12
    rax = t309;

    // 0x1400cd010: xor rcx, rdx
    rcx = t310;

    // 0x1400cd013: xor rcx, rax
    rcx = t311;

    // 0x1400cd020: imul rdx, r12
    rdx = t312;

    // 0x1400cd02b: sub rax, rdx
    rax = t313;

    // 0x1400cd02e: call rax
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039a3fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14280a2f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14280a30a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c756e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c756fc: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140c75708: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x140c75724: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = 0xfd;
    *(uint8_t*)0x7fff001fe9b6 = 0xa1;
    *(uint8_t*)0x7fff001fe9b5 = 0x63;
    *(uint8_t*)0x7fff001fe9b4 = 0x39;
    *(uint8_t*)0x7fff001fe9b3 = 0x52;
    *(uint8_t*)0x7fff001fe9b2 = 0x6f;
    *(uint8_t*)0x7fff001fe9b1 = 0x77;
    *(uint64_t*)0x7fff001fe9b0 = v2829;

    // 0x140c7573b: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x7f;
    *(uint8_t*)0x7fff001fe9bc = 0xff;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x1f;
    *(uint8_t*)0x7fff001fe9b9 = 0xf8;
    *(uint64_t*)0x7fff001fe9b8 = v2850;

    // 0x140c757ca: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3016;

    // 0x140c757e1: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2934;

    // 0x140c7580d: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2928;

    // 0x140c75850: mov eax, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x140c7586d: mov dword ptr [rbp - 0x348], ebx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x140c75878: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3220;

    // 0x140c75890: cmp r13, rax
    *(bytes<0>*)<sym> = 0xad28837d7cf72f9e;

    // 0x140c75897: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3259;

    // 0x140c758bc: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x140c758ce: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint8_t*)0x7fff001febf3 = 0x40;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x3d;
    *(uint64_t*)0x7fff001febf0 = v3321;

    // 0x140c758d8: mov qword ptr [rbp - 0x2c8], rsi
    *(uint64_t*)0x7fff001feb68 = v3334;

    // 0x140c758ec: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3355;

    // 0x140c758fb: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = t399;
    *(uint8_t*)0x7fff001fea06 = t400;
    *(uint8_t*)0x7fff001fea05 = t401;
    *(uint8_t*)0x7fff001fea04 = t402;
    *(uint8_t*)0x7fff001fea03 = t403;
    *(uint8_t*)0x7fff001fea02 = t404;
    *(uint8_t*)0x7fff001fea01 = t405;
    *(uint64_t*)0x7fff001fea00 = v3376;

    // 0x140c7590f: mov qword ptr [rbp - 0x2d0], rax
    *(uint64_t*)0x7fff001feb60 = v3397;

    // 0x140c75923: mov qword ptr [rbp - 0x440], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0xff;
    *(uint8_t*)0x7fff001fe9f6 = 0xff;
    *(uint8_t*)0x7fff001fe9f5 = 0xff;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0xff;
    *(uint8_t*)0x7fff001fe9f2 = 0xff;
    *(uint8_t*)0x7fff001fe9f1 = 0xfd;
    *(uint64_t*)0x7fff001fe9f0 = v3417;

    // 0x140c75932: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t406;
    *(uint8_t*)0x7fff001feb76 = t407;
    *(uint8_t*)0x7fff001feb75 = t408;
    *(uint8_t*)0x7fff001feb74 = t409;
    *(uint8_t*)0x7fff001feb73 = t410;
    *(uint8_t*)0x7fff001feb72 = t411;
    *(uint8_t*)0x7fff001feb71 = t412;
    *(uint64_t*)0x7fff001feb70 = v3438;

    // 0x140c75950: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3470;

    // 0x140c7596c: mov qword ptr [rbp - 0x338], rcx
    *(uint64_t*)0x7fff001feaf8 = v3508;

    // 0x140c75978: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t413;
    *(uint8_t*)0x7fff001feb0e = t414;
    *(uint8_t*)0x7fff001feb0d = t415;
    *(uint8_t*)0x7fff001feb0c = t416;
    *(uint8_t*)0x7fff001feb0b = t417;
    *(uint8_t*)0x7fff001feb0a = t418;
    *(uint8_t*)0x7fff001feb09 = t419;
    *(uint64_t*)0x7fff001feb08 = v3521;

    // 0x140c75987: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = t420;
    *(uint8_t*)0x7fff001fe9fe = t421;
    *(uint8_t*)0x7fff001fe9fd = t422;
    *(uint8_t*)0x7fff001fe9fc = t423;
    *(uint8_t*)0x7fff001fe9fb = t424;
    *(uint8_t*)0x7fff001fe9fa = t425;
    *(uint8_t*)0x7fff001fe9f9 = t426;
    *(uint64_t*)0x7fff001fe9f8 = v3534;

    // 0x140c75996: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t427;
    *(uint8_t*)0x7fff001fec1e = t428;
    *(uint8_t*)0x7fff001fec1d = t429;
    *(uint8_t*)0x7fff001fec1c = t430;
    *(uint8_t*)0x7fff001fec1b = t431;
    *(uint8_t*)0x7fff001fec1a = t432;
    *(uint8_t*)0x7fff001fec19 = t433;
    *(uint64_t*)0x7fff001fec18 = v3547;

    // 0x140c7599d: mov ecx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t434;

    // 0x140c759a5: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = t435;
    *(uint8_t*)0x7fff001fea0e = t436;
    *(uint8_t*)0x7fff001fea0d = t437;
    *(uint8_t*)0x7fff001fea0c = t438;
    *(uint8_t*)0x7fff001fea0b = t388;
    *(uint8_t*)0x7fff001fea0a = t389;
    *(uint8_t*)0x7fff001fea09 = t390;
    *(uint64_t*)0x7fff001fea08 = v3561;

    // 0x140c759b4: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3574;

    // 0x140c759c3: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3587;

    // 0x140c759d2: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = t439;
    *(uint8_t*)0x7fff001fe9c6 = t440;
    *(uint8_t*)0x7fff001fe9c5 = t441;
    *(uint8_t*)0x7fff001fe9c4 = t442;
    *(uint8_t*)0x7fff001fe9c3 = t443;
    *(uint8_t*)0x7fff001fe9c2 = t444;
    *(uint8_t*)0x7fff001fe9c1 = t445;
    *(uint64_t*)0x7fff001fe9c0 = v3600;

    // 0x140c759e1: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3613;

    // 0x140c759f0: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3626;

    // 0x140c75a1b: cmp ax, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x140c75a22: cmp bx, ax
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c75a6d: mov qword ptr [rbp - 0x388], r12
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v2673;

    // 0x140c75b39: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4072;

    // 0x140c75baf: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4120;

    // 0x140c75c0c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4319;

    // 0x140c75c1f: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4334;

    // 0x140c75c39: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4162;

    // 0x140c75cc3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd4bed6c61661df0;

    // 0x140c75d05: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe3a695255d6bf36f;

    // 0x140c75d46: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ec2e28666837766;

    // 0x140c75d87: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4781;

    // 0x140c75d8e: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v4799;

    // 0x140c75e1a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe5406f61fb497fe4;

    // 0x140c75e23: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4959;

    // 0x140c75e65: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa899ed9093e57e76;

    // 0x140c75e6e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5049;

    // 0x140c75eb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x641f340c87c7bcd2;

    // 0x140c75eca: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5150;

    // 0x140c75ee2: mov qword ptr [rbp - 0x450], rax
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v5183;

    // 0x140c75f61: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd92f083f7fdeb1bd;

    // 0x140c75fa4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x45a8cbf74c4f5bd1;

    // 0x140c75fe3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf8b77576e87fc2d0;

    // 0x140c75ffc: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5515;

    // 0x140c760c3: mov dword ptr [rbp - 0x1e8], eax
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140c760d3: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5618;

    // 0x140c760fc: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0xf2;
    *(uint8_t*)0x7fff001fec16 = 0x72;
    *(uint8_t*)0x7fff001fec15 = 0x1b;
    *(uint8_t*)0x7fff001fec14 = 0xb2;
    *(uint8_t*)0x7fff001fec13 = 0x8d;
    *(uint8_t*)0x7fff001fec12 = 0xd5;
    *(uint8_t*)0x7fff001fec11 = 0xdd;
    *(uint64_t*)0x7fff001fec10 = v5714;

    // 0x140c76118: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5865;

    // 0x140c7615c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa799ecabca0cdd11;

    // 0x140c76171: mov dword ptr [rbp - 0x1e0], ecx
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140c7617b: mov qword ptr [rbp - 0x238], rdi
    *(uint64_t*)0x7fff001febf8 = v5973;

    // 0x140c76187: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v5993;

    // 0x140c7621b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6a5bcfd510673f64;

    // 0x140c76224: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v6178;

    // 0x140c76266: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4d91b4e26bb8e360;

    // 0x140c762a4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xceea952e6b11bc8d;

    // 0x140c762b3: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v6359;

    // 0x140c762de: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v6413;

    // 0x140c76414: mov qword ptr [rbp - 0x318], rax
    *(uint64_t*)0x7fff001feb18 = v6754;

    // 0x140c7642b: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xfd;
    *(uint8_t*)0x7fff001feb33 = 0xbf;
    *(uint8_t*)0x7fff001feb32 = 0xed;
    *(uint8_t*)0x7fff001feb31 = 0x35;
    *(uint64_t*)0x7fff001feb30 = v6782;

    // 0x140c7648b: mov qword ptr [rbp - 0x200], r9
    *(uint64_t*)0x7fff001fec30 = v6909;

    // 0x140c76492: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c764a8: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c764b4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v6965;

    // 0x140c764d9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7001;

    // 0x140c764fa: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v7046;

    // 0x140c76532: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76538: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76542: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v7171;

    // 0x140c7658c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v7245;

    // 0x140c765b8: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c765c6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c765ce: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7363;

    // 0x140c76604: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v7427;

    // 0x140c7663c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76642: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7664c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v7552;

    // 0x140c766ce: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd88fd35eff0256d6;

    // 0x140c766d5: mov qword ptr [rbp - 0x2e0], rdi
    *(uint64_t*)0x7fff001feb50 = v7714;

    // 0x140c76717: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1e6bc5f941fec84;

    // 0x140c7671e: mov qword ptr [rbp - 0x2d8], rsi
    *(uint64_t*)0x7fff001feb58 = v7802;

    // 0x140c7675d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3ffd5d663445c613;

    // 0x140c76763: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7888;

    // 0x140c76775: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v7228;

    // 0x140c76785: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7939;

    // 0x140c7679f: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c767aa: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c767b0: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8026;

    // 0x140c767c6: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140c767e1: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140c76801: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v8145;

    // 0x140c7680f: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8169;

    // 0x140c7681f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8191;

    // 0x140c76834: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v8220;

    // 0x140c7684e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76854: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7685e: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v8294;

    // 0x140c7688b: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v8356;

    // 0x140c768bd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c768c3: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c768cd: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8476;

    // 0x140c768fb: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v8542;

    // 0x140c76921: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76930: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7693a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8660;

    // 0x140c769b5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c769bc: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8822;

    // 0x140c769fe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a05: mov qword ptr [rbp - 0x280], rdi
    *(uint64_t*)0x7fff001febb0 = v8910;

    // 0x140c76a44: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a4a: mov qword ptr [rbp - 0x278], rdx
    *(uint64_t*)0x7fff001febb8 = v8996;

    // 0x140c76a51: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6805;

    // 0x140c76a61: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v8422;

    // 0x140c76a72: mov qword ptr [rbp - 0x2a0], rsi
    *(uint64_t*)0x7fff001feb90 = v9058;

    // 0x140c76a8d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a94: cmp r15b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76a9a: mov qword ptr [rbp - 0x298], r13
    *(uint64_t*)0x7fff001feb98 = v9141;

    // 0x140c76ad1: mov qword ptr [rbp - 0x290], rdi
    *(uint64_t*)0x7fff001feba0 = v9221;

    // 0x140c76ade: mov qword ptr [rbp - 0x410], rdx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v9238;

    // 0x140c76aff: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b05: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b11: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v9325;

    // 0x140c76b1b: mov dword ptr [rbp - 0x340], edx
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x140c76b24: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v9352;

    // 0x140c76b50: mov qword ptr [rbp - 0x1b8], rdi
    *(uint64_t*)0x7fff001fec78 = v9411;

    // 0x140c76b78: cmp r15b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b89: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76b92: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v9536;

    // 0x140c76bc5: mov qword ptr [rbp - 0x288], rsi
    *(uint64_t*)0x7fff001feba8 = v9602;

    // 0x140c76bf1: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76bf7: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c00: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v9718;

    // 0x140c76c1a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8512;

    // 0x140c76c4c: mov qword ptr [rbp - 0x310], r8
    *(uint64_t*)0x7fff001feb20 = v9847;

    // 0x140c76c53: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c5a: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76c64: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9897;

    // 0x140c76c96: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v9959;

    // 0x140c76cca: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76cd0: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76cd9: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v10075;

    // 0x140c76d0d: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v10137;

    // 0x140c76d33: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10181;

    // 0x140c76d45: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v10203;

    // 0x140c76d58: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v10238;

    // 0x140c76d70: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10269;

    // 0x140c76d86: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76d8c: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76d95: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v10339;

    // 0x140c76dc9: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v10401;

    // 0x140c76deb: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v10443;

    // 0x140c76df9: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v10463;

    // 0x140c76e0c: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v10498;

    // 0x140c76e21: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v10527;

    // 0x140c76e37: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76e3d: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76e46: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v10597;

    // 0x140c76eb2: mov qword ptr [rbp - 0x268], r9
    *(uint64_t*)0x7fff001febc8 = v10720;

    // 0x140c76ecf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76ed5: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v10770;

    // 0x140c76f0a: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f11: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f17: mov dword ptr [rbp - 0xc0], r8d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c76f2b: mov qword ptr [rbp - 0x460], r8
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v10907;

    // 0x140c76f40: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v9187;

    // 0x140c76f5f: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10983;

    // 0x140c76f6c: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v11000;

    // 0x140c76f86: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f8c: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c76f95: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v11081;

    // 0x140c76f9f: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x140c76fcd: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v11152;

    // 0x140c77004: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7700a: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77023: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11286;

    // 0x140c7703d: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v11284;

    // 0x140c77066: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c77078: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140c77085: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77093: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7709d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v11481;

    // 0x140c770dd: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v11573;

    // 0x140c770e4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c770f1: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c770fd: mov qword ptr [rbp - 0x258], rax
    *(uint64_t*)0x7fff001febd8 = v11625;

    // 0x140c77133: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11691;

    // 0x140c77163: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77174: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7717c: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v11816;

    // 0x140c771ae: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v11878;

    // 0x140c771e3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c771e9: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c771f1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11994;

    // 0x140c77225: mov qword ptr [rbp - 0x248], rdx
    *(uint64_t*)0x7fff001febe8 = v12056;

    // 0x140c7725a: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77260: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77268: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v12172;

    // 0x140c772ea: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c772f0: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v12334;

    // 0x140c7730e: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v12374;

    // 0x140c77328: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77333: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77339: mov qword ptr [rbp - 0x400], rsi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v12461;

    // 0x140c77369: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v12541;

    // 0x140c77374: mov qword ptr [rbp - 0x418], r10
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v12556;

    // 0x140c77391: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77397: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c773a0: mov qword ptr [rbp - 0x448], rdx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v12635;

    // 0x140c773aa: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12648;

    // 0x140c773b6: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x140c773d7: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v12705;

    // 0x140c773f9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77405: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77414: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v12809;

    // 0x140c7743e: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v12873;

    // 0x140c7746c: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77473: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77492: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v13008;

    // 0x140c774c2: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v13095;

    // 0x140c774c9: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c774cf: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c774d8: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v13145;

    // 0x140c77545: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7754b: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77554: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v13316;

    // 0x140c77586: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13364;

    // 0x140c775b4: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c775c1: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c775cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v13468;

    // 0x140c77601: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v13518;

    // 0x140c77635: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77641: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7764d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13629;

    // 0x140c776cd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77716: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7771c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v13870;

    // 0x140c7775c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7779e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777a4: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v14035;

    // 0x140c777e3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c777e9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v14121;

    // 0x140c77829: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77868: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77887: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v14295;

    // 0x140c7789c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14326;

    // 0x140c778b8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v14346;

    // 0x140c779d7: imul esi, dword ptr [rbp - 0x218], 0x201008cb
    *(bytes<0>*)<sym> = t446;

    // 0x140c779e1: sub esi, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x140c779e3: add esi, 0x598b8f13
    *(bytes<0>*)<sym> = t448;

    // 0x140c77a02: mov dword ptr [rsi + rbx], ecx
    *(uint32_t*)0x7fff001fe9a0 = 0x810eac00;

    // 0x140c77a50: mov qword ptr [r11 + rdi], r15
    *(uint8_t*)0x7fff001fea87 = 0x69;
    *(uint8_t*)0x7fff001fea86 = 0xdb;
    *(uint8_t*)0x7fff001fea85 = 0xeb;
    *(uint8_t*)0x7fff001fea84 = 0x8b;
    *(uint8_t*)0x7fff001fea83 = 0x23;
    *(uint8_t*)0x7fff001fea82 = 0x83;
    *(uint8_t*)0x7fff001fea81 = 0x54;
    *(uint64_t*)0x7fff001fea80 = v14784;

    // 0x140c77a80: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v14840;

    // 0x140c77ad9: mov qword ptr [rbp - 0x2e0], r15
    *(uint8_t*)0x7fff001feb57 = 0x15;
    *(uint8_t*)0x7fff001feb56 = 0xd1;
    *(uint8_t*)0x7fff001feb55 = 0x1a;
    *(uint8_t*)0x7fff001feb54 = 0xb6;
    *(uint8_t*)0x7fff001feb53 = 0x26;
    *(uint8_t*)0x7fff001feb52 = 0x1;
    *(uint8_t*)0x7fff001feb51 = 0x22;
    *(uint64_t*)0x7fff001feb50 = v14947;

    // 0x140c77b28: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x40;
    *(uint8_t*)0x7fff001feb5a = 0x27;
    *(uint8_t*)0x7fff001feb59 = 0xbf;
    *(uint64_t*)0x7fff001feb58 = v15026;

    // 0x140c77b4c: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v15060;

    // 0x140c77b87: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15114;

    // 0x140c77b9c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6880d0b4904d7d02;

    // 0x140c77ba2: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15160;

    // 0x140c77bae: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140c77be4: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v15100;

    // 0x140c77bf9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9627f50ac68f9f6;

    // 0x140c77bff: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v15279;

    // 0x140c77c0b: mov dword ptr [rbp - 0x2b8], ecx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140c77c54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdefc0b9b988bf2b0;

    // 0x140c77c5a: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v15394;

    // 0x140c77c64: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140c77c7e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v15427;

    // 0x140c77cf3: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v15570;

    // 0x140c77d62: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v15715;

    // 0x140c77d77: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v15742;

    // 0x140c77eba: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v16052;

    // 0x140c77ec7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v16074;

    // 0x140c77ee8: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x9e;
    *(uint8_t*)0x7fff001feb1e = 0x44;
    *(uint8_t*)0x7fff001feb1d = 0x3f;
    *(uint8_t*)0x7fff001feb1c = 0x6c;
    *(uint8_t*)0x7fff001feb1b = 0x30;
    *(uint8_t*)0x7fff001feb1a = 0x25;
    *(uint8_t*)0x7fff001feb19 = 0x85;
    *(uint64_t*)0x7fff001feb18 = v16121;

    // 0x140c77ef6: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v16147;

    // 0x140c77f01: add qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x44;
    *(uint8_t*)0x7fff001feafe = 0xfa;
    *(uint8_t*)0x7fff001feafd = 0x2c;
    *(uint8_t*)0x7fff001feafc = 0xc6;
    *(uint8_t*)0x7fff001feafb = 0x17;
    *(uint8_t*)0x7fff001feafa = 0xae;
    *(uint8_t*)0x7fff001feaf9 = 0xf0;
    *(uint64_t*)0x7fff001feaf8 = v3508;

    // 0x140c77f1e: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v16206;

    // 0x140c77f29: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v16224;

    // 0x140c77f33: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16239;

    // 0x140c77f44: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c77f69: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16305;

    // 0x140c77fe3: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v16450;

    // 0x140c77ff8: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v16477;

    // 0x140c78117: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78138: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v16810;

    // 0x140c782aa: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c782ed: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78324: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v17373;

    // 0x140c7833f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78386: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c783aa: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v17511;

    // 0x140c783b4: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v17529;

    // 0x140c783c5: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140c78440: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v17707;

    // 0x140c78541: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78585: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c785c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78605: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c7864c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c78690: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c786e9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18470;

    // 0x140c78745: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v18567;

    // 0x140c7875c: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v18595;

    // 0x140c78767: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v18587;

    // 0x140c7877f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v18647;

    // 0x140c7878b: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v18667;

    // 0x140c78795: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v18685;

    // 0x140c787b3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v18719;

    // 0x140c787ee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18800;

    // 0x140c787f6: mov qword ptr [rbp - 0x258], r9
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v18818;

    // 0x140c7880c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x51bf633edec39696;

    // 0x140c78814: mov dword ptr [rbp - 0x2e8], ecx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x140c78849: mov dword ptr [rbp - 0x250], ebx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x140c7885e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xed213f9bec8460c8;

    // 0x140c78864: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x140c788a8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4e5e8a9264b78837;

    // 0x140c788ae: mov dword ptr [rbp - 0xbc], ebx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c788e2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v19107;

    // 0x140c788e9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v19120;

    // 0x140c78930: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x97;
    *(uint8_t*)0x7fff001febee = 0x1e;
    *(uint8_t*)0x7fff001febed = 0x57;
    *(uint8_t*)0x7fff001febec = 0xf2;
    *(uint8_t*)0x7fff001febeb = 0xb0;
    *(uint8_t*)0x7fff001febea = 0x89;
    *(uint8_t*)0x7fff001febe9 = 0xae;
    *(uint64_t*)0x7fff001febe8 = v19200;

    // 0x140c78a22: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v19372;

    // 0x140c78a30: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v19501;

    // 0x140c78a74: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v19566;

    // 0x140c78aa0: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19620;

    // 0x140c78aae: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t449;
    *(uint8_t*)0x7fff001fed6e = t450;
    *(uint8_t*)0x7fff001fed6d = t451;
    *(uint8_t*)0x7fff001fed6c = t452;
    *(uint8_t*)0x7fff001fed6b = t453;
    *(uint8_t*)0x7fff001fed6a = t454;
    *(uint8_t*)0x7fff001fed69 = t455;
    *(uint64_t*)0x7fff001fed68 = v19642;

    // 0x140c78aec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v19707;

    // 0x140c78b08: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t463;
    *(uint8_t*)0x7fff001feb0e = t464;
    *(uint8_t*)0x7fff001feb0d = t465;
    *(uint8_t*)0x7fff001feb0c = t466;
    *(uint8_t*)0x7fff001feb0b = t467;
    *(uint8_t*)0x7fff001feb0a = t468;
    *(uint8_t*)0x7fff001feb09 = t469;
    *(uint64_t*)0x7fff001feb08 = v19742;

    // 0x140c78b39: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v19779;

    // 0x140c78be9: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v19842;

    // 0x140c78bf3: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v19966;

    // 0x140c78bfd: mov qword ptr [rbp - 0x2c0], r15
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v19985;

    // 0x140c78c1b: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v20032;

    // 0x140c78d37: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v20363;

    // 0x140c78e60: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v20721;

    // 0x140c78f92: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v21096;

    // 0x140c790b4: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v21447;

    // 0x140c791de: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v21789;

    // 0x140c79311: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v22155;

    // 0x140c79439: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v22508;

    // 0x140c7956d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v22882;

    // 0x140c7962a: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1ff;

    // 0x140c7979c: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x200;

    // 0x140c798d9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v23927;

    // 0x140c79a0e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v24290;

    // 0x140c79e08: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v25500;

    // 0x140c79e2b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t470;
    *(uint8_t*)0x7fff001fedae = t471;
    *(uint8_t*)0x7fff001fedad = t472;
    *(uint8_t*)0x7fff001fedac = t473;
    *(uint8_t*)0x7fff001fedab = t474;
    *(uint8_t*)0x7fff001fedaa = t475;
    *(uint8_t*)0x7fff001feda9 = t476;
    *(uint64_t*)0x7fff001feda8 = v25531;

    // 0x140c79e95: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v25610;

    // 0x140c79f0b: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v25736;

    // 0x140c79f15: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v25757;

    // 0x140c79f31: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v25789;

    // 0x140c79f60: mov qword ptr [rbp - 0x1c0], r11
    *(uint64_t*)0x7fff001fec70 = v25844;

    // 0x140c79f6a: mov qword ptr [rbp - 0x1b8], rbx
    *(uint64_t*)0x7fff001fec78 = v25863;

    // 0x140c79f89: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v25905;

    // 0x140c79f96: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v25925;

    // 0x140c79fa5: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v25946;

    // 0x140c79faf: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v25965;

    // 0x140c79fb9: mov qword ptr [rbp - 0x1a8], r9
    *(uint64_t*)0x7fff001fec88 = v25984;

    // 0x140c7a365: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v27075;

    // 0x140c7a47a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v27406;

    // 0x140c7a68c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v28035;

    // 0x140c7a7ae: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v28373;

    // 0x140c7a8c5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v28694;

    // 0x140c7a92d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v28827;

    // 0x140c7aa1b: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v29101;

    // 0x140c7acca: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v29899;

    // 0x140c7ade2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v30215;

    // 0x140c7affc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v30861;

    // 0x140c7b296: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v31618;

    // 0x140c7b2a4: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v31492;

    // 0x140c7b2ab: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v31652;

    // 0x140c7b2bf: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v31675;

    // 0x140c7b2cf: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v31710;

    // 0x140c7b2d9: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v31731;

    // 0x140c7b482: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v32229;

    // 0x140c7b5a2: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x1;
    *(uint8_t*)0x7fff001fe9a3 = 0x40;
    *(uint8_t*)0x7fff001fe9a2 = 0x27;
    *(uint8_t*)0x7fff001fe9a1 = 0xbf;
    *(uint64_t*)0x7fff001fe9a0 = v32546;

    // 0x140c7bc49: mov dword ptr [rbp - 0xb0], r11d
    *(uint32_t*)0x7fff001fed80 = 0xffffffff;

    // 0x140c7bc5b: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x140c7be59: mov dword ptr [rbp - 0xa8], r11d
    *(uint32_t*)0x7fff001fed88 = 0xffffffff;

    // 0x140c7bf64: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v35487;

    // 0x140c7c07a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v35824;

    // 0x140c7c180: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v36144;

    // 0x140c7c19d: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v36203;

    // 0x140c7c1b1: cmp rdx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140c7c1ca: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140c7c1e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v36283;

    // 0x140c7c1ed: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v36296;

    // 0x140c7c277: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v36449;

    // 0x140c7c29d: mov ebx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x140c7c2cd: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v36554;

    // 0x140c7c2e9: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v36598;

    // 0x140c7c323: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v36658;

    // 0x140c7c35f: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v36735;

    // 0x140c7c3ea: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
    *(uint64_t*)0x7fff001fef60 = v36918;

    // 0x140c7c3f2: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v36902;

    // 0x140c7c3fa: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v36910;

    // 0x140c7c45e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v37026;

    // 0x140c7c635: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v37587;

    // 0x140c7c63d: mov qword ptr [r12 + 0x180], rbx
    *(uint64_t*)0x7fff001fefc0 = v37595;

    // 0x140c7c687: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v37677;

    // 0x1414b27d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v37796;

    // 0x1414b27e5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v37823;

    // 0x1414b2906: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414b291a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v38157;

    // 0x1414b2928: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x59765833d95d4c1d;

    // 0x1414b293b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x59765833d95d4c1e;

    // 0x1414b293e: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v37838;

    // 0x1414b2945: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v38216;

    // 0x1414b295d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v38247;

    // 0x1414b296d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd00045b9dd349108;

    // 0x1414b2973: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v38279;

    // 0x1414b2a96: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v38392;

    // 0x1414b2abb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v38665;

    // 0x1414b2ace: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414b2ad5: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v38702;

    // 0x1414b2adf: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1414b2af1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414b2af8: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v38748;

    // 0x1414b2b02: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1414b2b13: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414b2b1a: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v38794;

    // 0x1414b2b24: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1414b2b34: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v38504;

    // 0x1414b2b5d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v38557;

    // 0x1414b2c0e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x1414b2c20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x676877d6b43fa753;

    // 0x1414b2c2a: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1414b2c3d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v39027;

    // 0x1414b2c63: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x99;
    *(uint8_t*)0x7fff001fecf6 = 0x54;
    *(uint8_t*)0x7fff001fecf5 = 0x3d;
    *(uint8_t*)0x7fff001fecf4 = 0x29;
    *(uint8_t*)0x7fff001fecf3 = 0x2c;
    *(uint8_t*)0x7fff001fecf2 = 0xf3;
    *(uint8_t*)0x7fff001fecf1 = 0x8;
    *(uint64_t*)0x7fff001fecf0 = v39019;

    // 0x1414b2c77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7752567f7b79bbc4;

    // 0x1414b2c7e: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v39223;

    // 0x1414b2cbd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x64238b53e23b9bef;

    // 0x1414b2cc4: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1414b2ccd: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v39320;

    // 0x1414b2ce1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xb0;
    *(uint8_t*)0x7fff001fecee = 0x6e;
    *(uint8_t*)0x7fff001feced = 0x68;
    *(uint8_t*)0x7fff001fecec = 0x68;
    *(uint8_t*)0x7fff001feceb = 0x10;
    *(uint8_t*)0x7fff001fecea = 0xb5;
    *(uint8_t*)0x7fff001fece9 = 0xac;
    *(uint64_t*)0x7fff001fece8 = v39340;

    // 0x1414b2cef: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v39360;

    // 0x1414b2d03: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v39381;

    // 0x1414b2d12: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t520;
    *(uint8_t*)0x7fff001fedc6 = t521;
    *(uint8_t*)0x7fff001fedc5 = t522;
    *(uint8_t*)0x7fff001fedc4 = t523;
    *(uint8_t*)0x7fff001fedc3 = t524;
    *(uint8_t*)0x7fff001fedc2 = t525;
    *(uint8_t*)0x7fff001fedc1 = t526;
    *(uint64_t*)0x7fff001fedc0 = v39402;

    // 0x1414b2d1e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v39423;

    // 0x1414b2d35: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xc;
    *(uint8_t*)0x7fff001fecb6 = 0x5;
    *(uint8_t*)0x7fff001fecb5 = 0xc4;
    *(uint8_t*)0x7fff001fecb4 = 0xe8;
    *(uint8_t*)0x7fff001fecb3 = 0x63;
    *(uint8_t*)0x7fff001fecb2 = 0x7f;
    *(uint8_t*)0x7fff001fecb1 = 0x8c;
    *(uint64_t*)0x7fff001fecb0 = v39444;

    // 0x1414b2d49: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd5;
    *(uint8_t*)0x7fff001fed5e = 0x48;
    *(uint8_t*)0x7fff001fed5d = 0xa6;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0xf0;
    *(uint8_t*)0x7fff001fed5a = 0xbd;
    *(uint8_t*)0x7fff001fed59 = 0x40;
    *(uint64_t*)0x7fff001fed58 = v39466;

    // 0x1414b2d5b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t527;
    *(uint8_t*)0x7fff001fecbe = t528;
    *(uint8_t*)0x7fff001fecbd = t529;
    *(uint8_t*)0x7fff001fecbc = t530;
    *(uint8_t*)0x7fff001fecbb = t531;
    *(uint8_t*)0x7fff001fecba = t532;
    *(uint8_t*)0x7fff001fecb9 = t533;
    *(uint64_t*)0x7fff001fecb8 = v39487;

    // 0x1414b2d9f: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v39615;

    // 0x1414b2e01: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0xe6;
    *(uint8_t*)0x7fff001fec8e = 0xf;
    *(uint8_t*)0x7fff001fec8d = 0xe0;
    *(uint8_t*)0x7fff001fec8c = 0x1a;
    *(uint8_t*)0x7fff001fec8b = 0x30;
    *(uint8_t*)0x7fff001fec8a = 0x8a;
    *(uint8_t*)0x7fff001fec89 = 0x8d;
    *(uint64_t*)0x7fff001fec88 = v39689;

    // 0x1414b2e15: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x1a;
    *(uint8_t*)0x7fff001fec56 = 0xca;
    *(uint8_t*)0x7fff001fec55 = 0xe0;
    *(uint8_t*)0x7fff001fec54 = 0x40;
    *(uint8_t*)0x7fff001fec53 = 0x85;
    *(uint8_t*)0x7fff001fec52 = 0x5a;
    *(uint8_t*)0x7fff001fec51 = 0xaa;
    *(uint64_t*)0x7fff001fec50 = v39710;

    // 0x1414b2e2c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xfd;
    *(uint8_t*)0x7fff001fecd6 = 0x2d;
    *(uint8_t*)0x7fff001fecd5 = 0xf6;
    *(uint8_t*)0x7fff001fecd4 = 0x3b;
    *(uint8_t*)0x7fff001fecd3 = 0x99;
    *(uint8_t*)0x7fff001fecd2 = 0x1a;
    *(uint8_t*)0x7fff001fecd1 = 0x15;
    *(uint64_t*)0x7fff001fecd0 = v39731;

    // 0x1414b2e40: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xa6;
    *(uint8_t*)0x7fff001fec9e = 0xe;
    *(uint8_t*)0x7fff001fec9d = 0x81;
    *(uint8_t*)0x7fff001fec9c = 0xda;
    *(uint8_t*)0x7fff001fec9b = 0xb5;
    *(uint8_t*)0x7fff001fec9a = 0x88;
    *(uint8_t*)0x7fff001fec99 = 0xd9;
    *(uint64_t*)0x7fff001fec98 = v39754;

    // 0x1414b2e59: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x74;
    *(uint8_t*)0x7fff001fed4e = 0xfd;
    *(uint8_t*)0x7fff001fed4d = 0xc;
    *(uint8_t*)0x7fff001fed4c = 0x4;
    *(uint8_t*)0x7fff001fed4b = 0x9d;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v39785;

    // 0x1414b2e65: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t534;
    *(uint8_t*)0x7fff001fedd6 = t535;
    *(uint8_t*)0x7fff001fedd5 = t536;
    *(uint8_t*)0x7fff001fedd4 = t537;
    *(uint8_t*)0x7fff001fedd3 = t538;
    *(uint8_t*)0x7fff001fedd2 = t539;
    *(uint8_t*)0x7fff001fedd1 = t540;
    *(uint64_t*)0x7fff001fedd0 = v39798;

    // 0x1414b2e6e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t541;
    *(uint8_t*)0x7fff001fece6 = t542;
    *(uint8_t*)0x7fff001fece5 = t543;
    *(uint8_t*)0x7fff001fece4 = t544;
    *(uint8_t*)0x7fff001fece3 = t545;
    *(uint8_t*)0x7fff001fece2 = t546;
    *(uint8_t*)0x7fff001fece1 = t547;
    *(uint64_t*)0x7fff001fece0 = v39811;

    // 0x1414b2e7d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t548;
    *(uint8_t*)0x7fff001fedfe = t549;
    *(uint8_t*)0x7fff001fedfd = t550;
    *(uint8_t*)0x7fff001fedfc = t551;
    *(uint8_t*)0x7fff001fedfb = t552;
    *(uint8_t*)0x7fff001fedfa = t553;
    *(uint8_t*)0x7fff001fedf9 = t554;
    *(uint64_t*)0x7fff001fedf8 = v39824;

    // 0x1414b2e89: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v39837;

    // 0x1414b2e98: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t555;
    *(uint8_t*)0x7fff001fecde = t556;
    *(uint8_t*)0x7fff001fecdd = t557;
    *(uint8_t*)0x7fff001fecdc = t558;
    *(uint8_t*)0x7fff001fecdb = t559;
    *(uint8_t*)0x7fff001fecda = t560;
    *(uint8_t*)0x7fff001fecd9 = t561;
    *(uint64_t*)0x7fff001fecd8 = v39850;

    // 0x1414b2ea7: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t562;
    *(uint8_t*)0x7fff001fecae = t563;
    *(uint8_t*)0x7fff001fecad = t564;
    *(uint8_t*)0x7fff001fecac = t565;
    *(uint8_t*)0x7fff001fecab = t566;
    *(uint8_t*)0x7fff001fecaa = t567;
    *(uint8_t*)0x7fff001feca9 = t568;
    *(uint64_t*)0x7fff001feca8 = v39863;

    // 0x1414b2eb6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v39876;

    // 0x1414b2ec5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v39889;

    // 0x1414b2ee8: mov eax, dword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t569;

    // 0x1414b2eeb: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v37603;

    // 0x1414b2f5c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v40044;

    // 0x1414b2f6a: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t570;
    *(uint8_t*)0x7fff001fec96 = t571;
    *(uint8_t*)0x7fff001fec95 = t572;
    *(uint8_t*)0x7fff001fec94 = t573;
    *(uint8_t*)0x7fff001fec93 = t574;
    *(uint8_t*)0x7fff001fec92 = t575;
    *(uint8_t*)0x7fff001fec91 = t576;
    *(uint64_t*)0x7fff001fec90 = v40059;

    // 0x1414b2f75: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v40078;

    // 0x1414b2f96: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v40106;

    // 0x1414b2fc2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v40162;

    // 0x1414b2ff8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t577;
    *(uint8_t*)0x7fff001fed26 = t578;
    *(uint8_t*)0x7fff001fed25 = t579;
    *(uint8_t*)0x7fff001fed24 = t580;
    *(uint8_t*)0x7fff001fed23 = t581;
    *(uint8_t*)0x7fff001fed22 = t582;
    *(uint8_t*)0x7fff001fed21 = t583;
    *(uint64_t*)0x7fff001fed20 = v40144;

    // 0x1414b304b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v40320;

    // 0x1414b3064: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v40352;

    // 0x1414b309c: movzx eax, word ptr [rdi + rsi]
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x1414b30a0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t593;
    *(uint8_t*)0x7fff001fedde = t594;
    *(uint8_t*)0x7fff001feddd = t595;
    *(uint8_t*)0x7fff001feddc = t596;
    *(uint8_t*)0x7fff001feddb = t597;
    *(uint8_t*)0x7fff001fedda = t598;
    *(uint8_t*)0x7fff001fedd9 = t476;
    *(uint64_t*)0x7fff001fedd8 = v40433;

    // 0x1414b30c1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd00045b9dd349107;

    // 0x1414b30c8: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v40474;

    // 0x1414b30f2: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v40517;

    // 0x1414b3117: mov dword ptr [r8 + r9], edi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint32_t*)0x7fff001ff084 = 0x0;

    // 0x1414b315d: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x10;
    *(uint32_t*)0x7fff001ff1e0 = 0x10;

    // 0x1414b31a0: mov word ptr [rsi + rdi], cx
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x10;
    *(uint16_t*)0x7fff001ff1e4 = 0x10;

    // 0x1414b3230: sub esi, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1414b3232: add esi, 0x5643
    *(bytes<0>*)<sym> = t600;

    // 0x1414b323f: add esi, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1414b324b: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001ffa99 = t602;
    *(uint8_t*)0x7fff001ffa98 = t603;
    *(uint16_t*)0x7fff001ffa98 = t604;

    // 0x1414b32d6: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v41031;

    // 0x1414b3320: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xc7;
    *(uint8_t*)0x7fff001fed96 = 0xdd;
    *(uint8_t*)0x7fff001fed95 = 0x8a;
    *(uint8_t*)0x7fff001fed94 = 0x47;
    *(uint8_t*)0x7fff001fed93 = 0x6d;
    *(uint8_t*)0x7fff001fed92 = 0xb9;
    *(uint8_t*)0x7fff001fed91 = 0xda;
    *(uint64_t*)0x7fff001fed90 = v41159;

    // 0x1414b338f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0xcf;
    *(uint64_t*)0x7fff001fed10 = v41283;

    // 0x1414b3486: cmp r9, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x1414b3491: and eax, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1414b349e: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v39320;

    // 0x1414b34db: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x42;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xd5;
    *(uint8_t*)0x7fff001feda4 = 0x4a;
    *(uint8_t*)0x7fff001feda3 = 0x53;
    *(uint8_t*)0x7fff001feda2 = 0x4c;
    *(uint8_t*)0x7fff001feda1 = 0xbe;
    *(uint64_t*)0x7fff001feda0 = v41653;

    // 0x1414b34ff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t607;
    *(uint8_t*)0x7fff001fedd6 = t608;
    *(uint8_t*)0x7fff001fedd5 = t609;
    *(uint8_t*)0x7fff001fedd4 = t610;
    *(uint8_t*)0x7fff001fedd3 = t611;
    *(uint8_t*)0x7fff001fedd2 = t612;
    *(uint8_t*)0x7fff001fedd1 = t613;
    *(uint64_t*)0x7fff001fedd0 = v41695;

    // 0x1414b3509: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t614;
    *(uint8_t*)0x7fff001fee16 = t615;
    *(uint8_t*)0x7fff001fee15 = t616;
    *(uint8_t*)0x7fff001fee14 = t617;
    *(uint8_t*)0x7fff001fee13 = t618;
    *(uint8_t*)0x7fff001fee12 = t619;
    *(uint8_t*)0x7fff001fee11 = t620;
    *(uint64_t*)0x7fff001fee10 = v41591;

    // 0x1414b3511: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t621;
    *(uint8_t*)0x7fff001fed3e = t622;
    *(uint8_t*)0x7fff001fed3d = t623;
    *(uint8_t*)0x7fff001fed3c = t624;
    *(uint8_t*)0x7fff001fed3b = t625;
    *(uint8_t*)0x7fff001fed3a = t626;
    *(uint8_t*)0x7fff001fed39 = t627;
    *(uint64_t*)0x7fff001fed38 = v41729;

    // 0x1414b3527: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v41625;

    // 0x1414b352e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v41777;

    // 0x1414b3535: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v41597;

    // 0x1414b353d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t628;
    *(uint8_t*)0x7fff001fed36 = t629;
    *(uint8_t*)0x7fff001fed35 = t630;
    *(uint8_t*)0x7fff001fed34 = t631;
    *(uint8_t*)0x7fff001fed33 = t632;
    *(uint8_t*)0x7fff001fed32 = t633;
    *(uint8_t*)0x7fff001fed31 = t634;
    *(uint64_t*)0x7fff001fed30 = v41808;

    // 0x1414b3591: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v40320;

    // 0x1414b35a3: and edx, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1414b35db: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t636;
    *(uint8_t*)0x7fff001fed9e = t637;
    *(uint8_t*)0x7fff001fed9d = t638;
    *(uint8_t*)0x7fff001fed9c = t639;
    *(uint8_t*)0x7fff001fed9b = t640;
    *(uint8_t*)0x7fff001fed9a = t641;
    *(uint8_t*)0x7fff001fed99 = t642;
    *(uint64_t*)0x7fff001fed98 = v41991;

    // 0x1414b365c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t643;
    *(uint8_t*)0x7fff001fedf6 = t644;
    *(uint8_t*)0x7fff001fedf5 = t645;
    *(uint8_t*)0x7fff001fedf4 = t646;
    *(uint8_t*)0x7fff001fedf3 = t647;
    *(uint8_t*)0x7fff001fedf2 = t648;
    *(uint8_t*)0x7fff001fedf1 = t649;
    *(uint64_t*)0x7fff001fedf0 = v42143;

    // 0x1414b36a7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xc3;
    *(uint8_t*)0x7fff001fed86 = 0xdd;
    *(uint8_t*)0x7fff001fed85 = 0xb2;
    *(uint8_t*)0x7fff001fed84 = 0x32;
    *(uint8_t*)0x7fff001fed83 = 0x24;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0x18;
    *(uint64_t*)0x7fff001fed80 = v42227;

    // 0x1414b36bc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v42258;

    // 0x1414b36e7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v42321;

    // 0x1414b3726: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v42397;

    // 0x1414b377d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t650;
    *(uint8_t*)0x7fff001fee0e = t651;
    *(uint8_t*)0x7fff001fee0d = t652;
    *(uint8_t*)0x7fff001fee0c = t653;
    *(uint8_t*)0x7fff001fee0b = t654;
    *(uint8_t*)0x7fff001fee0a = t655;
    *(uint8_t*)0x7fff001fee09 = t656;
    *(uint64_t*)0x7fff001fee08 = v42533;

    // 0x1414b381d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x1a;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0x68;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint8_t*)0x7fff001fedf3 = 0xe8;
    *(uint8_t*)0x7fff001fedf2 = 0x1a;
    *(uint8_t*)0x7fff001fedf1 = 0xd5;
    *(uint64_t*)0x7fff001fedf0 = v42708;

    // 0x1414b3853: and edi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1414b3891: cmp rsi, r12
    *(bytes<0>*)<sym> = t658;

    // 0x1414b3894: adc r8d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1414b389a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t660;

    // 0x1414b389d: sbb r8d, edi
    *(bytes<0>*)<sym> = t661;

    // 0x1414b38fb: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t662;
    *(uint8_t*)0x7fff001fedc6 = t663;
    *(uint8_t*)0x7fff001fedc5 = t664;
    *(uint8_t*)0x7fff001fedc4 = t665;
    *(uint8_t*)0x7fff001fedc3 = t666;
    *(uint8_t*)0x7fff001fedc2 = t667;
    *(uint8_t*)0x7fff001fedc1 = t668;
    *(uint64_t*)0x7fff001fedc0 = v43022;

    // 0x1414b3958: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t669;
    *(uint8_t*)0x7fff001fed8e = t670;
    *(uint8_t*)0x7fff001fed8d = t671;
    *(uint8_t*)0x7fff001fed8c = t672;
    *(uint8_t*)0x7fff001fed8b = t673;
    *(uint8_t*)0x7fff001fed8a = t674;
    *(uint8_t*)0x7fff001fed89 = t675;
    *(uint64_t*)0x7fff001fed88 = v43142;

    // 0x1414b3965: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v43163;

    // 0x1414b398c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t676;
    *(uint8_t*)0x7fff001fed76 = t677;
    *(uint8_t*)0x7fff001fed75 = t678;
    *(uint8_t*)0x7fff001fed74 = t679;
    *(uint8_t*)0x7fff001fed73 = t680;
    *(uint8_t*)0x7fff001fed72 = t681;
    *(uint8_t*)0x7fff001fed71 = t682;
    *(uint64_t*)0x7fff001fed70 = v43212;

    // 0x1414b39ca: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v43131;

    // 0x1414b3a63: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t683;
    *(uint8_t*)0x7fff001fedce = t684;
    *(uint8_t*)0x7fff001fedcd = t685;
    *(uint8_t*)0x7fff001fedcc = t686;
    *(uint8_t*)0x7fff001fedcb = t687;
    *(uint8_t*)0x7fff001fedca = t688;
    *(uint8_t*)0x7fff001fedc9 = t689;
    *(uint64_t*)0x7fff001fedc8 = v43452;

    // 0x1414b3af3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0x59;
    *(uint8_t*)0x7fff001fee04 = 0x76;
    *(uint8_t*)0x7fff001fee03 = 0xf;
    *(uint8_t*)0x7fff001fee02 = 0x42;
    *(uint8_t*)0x7fff001fee01 = 0xbf;
    *(uint64_t*)0x7fff001fee00 = v43640;

    // 0x1414b3b03: mov r11d, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1414b3b06: and r11d, edx
    *(bytes<0>*)<sym> = t691;

    // 0x1414b3b09: mov eax, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1414b3b0b: and eax, 0x113f0dc
    *(bytes<0>*)<sym> = t692;

    // 0x1414b3b10: add eax, eax
    *(bytes<0>*)<sym> = t693;

    // 0x1414b3b12: lea ecx, [rdi + 0x313f0dc]
    *(bytes<0>*)<sym> = t694;

    // 0x1414b3b18: and ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x1414b3b1a: neg eax
    *(bytes<0>*)<sym> = t696;

    // 0x1414b3b1c: add eax, edi
    *(bytes<0>*)<sym> = t697;

    // 0x1414b3b1e: add eax, 0x313f0dc
    *(bytes<0>*)<sym> = t698;

    // 0x1414b3b23: and eax, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1414b3b2c: mov r12d, r15d
    *(bytes<0>*)<sym> = t700;

    // 0x1414b3b2f: and r12d, edx
    *(bytes<0>*)<sym> = t701;

    // 0x1414b3b36: and edi, 0x2917e2d
    *(bytes<0>*)<sym> = t702;

    // 0x1414b3b3e: cmp eax, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x1414b3b5c: mov qword ptr [r10 + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcf;
    *(uint64_t*)0x7fff001ff008 = v43804;

    // 0x1414b3b60: cmp ecx, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x1414b3b63: adc r15d, 0x148bf16
    *(bytes<0>*)<sym> = t705;

    // 0x1414b3b6d: sub r11d, edi
    *(bytes<0>*)<sym> = t706;

    // 0x1414b3b70: sub r11d, esi
    *(bytes<0>*)<sym> = t707;

    // 0x1414b3b82: and ecx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1414b3b84: and r15d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x1414b3b96: and eax, 0x54a
    *(bytes<0>*)<sym> = t710;

    // 0x1414b3ba0: cmp ecx, r15d
    *(bytes<0>*)<sym> = t711;

    // 0x1414b3ba6: add edi, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1414b3ba8: neg edi
    *(bytes<0>*)<sym> = t713;

    // 0x1414b3bac: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t714;

    // 0x1414b3bb5: and ecx, esi
    *(bytes<0>*)<sym> = t715;

    // 0x1414b3bb7: or ecx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x1414b3bb9: or ecx, r10d
    *(bytes<0>*)<sym> = t717;

    // 0x1414b3bbc: cmp r15d, r12d
    *(bytes<0>*)<sym> = t718;

    // 0x1414b3bca: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t719;
    *(uint8_t*)0x7fff001fee46 = t720;
    *(uint8_t*)0x7fff001fee45 = t721;
    *(uint8_t*)0x7fff001fee44 = t722;
    *(uint8_t*)0x7fff001fee43 = t723;
    *(uint8_t*)0x7fff001fee42 = t724;
    *(uint8_t*)0x7fff001fee41 = t725;
    *(uint64_t*)0x7fff001fee40 = v44001;

    // 0x1414b3bd2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t726;
    *(uint8_t*)0x7fff001fee4e = t727;
    *(uint8_t*)0x7fff001fee4d = t728;
    *(uint8_t*)0x7fff001fee4c = t729;
    *(uint8_t*)0x7fff001fee4b = t730;
    *(uint8_t*)0x7fff001fee4a = t731;
    *(uint8_t*)0x7fff001fee49 = t732;
    *(uint64_t*)0x7fff001fee48 = v44014;

    // 0x1414b3bde: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t733;
    *(uint8_t*)0x7fff001fee76 = t734;
    *(uint8_t*)0x7fff001fee75 = t735;
    *(uint8_t*)0x7fff001fee74 = t736;
    *(uint8_t*)0x7fff001fee73 = t737;
    *(uint8_t*)0x7fff001fee72 = t738;
    *(uint8_t*)0x7fff001fee71 = t739;
    *(uint64_t*)0x7fff001fee70 = v44027;

    // 0x1414b3bea: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t740;
    *(uint8_t*)0x7fff001fee8e = t741;
    *(uint8_t*)0x7fff001fee8d = t742;
    *(uint8_t*)0x7fff001fee8c = t743;
    *(uint8_t*)0x7fff001fee8b = t744;
    *(uint8_t*)0x7fff001fee8a = t745;
    *(uint8_t*)0x7fff001fee89 = t746;
    *(uint64_t*)0x7fff001fee88 = v44040;

    // 0x1414b3bef: mov qword ptr [r12 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t747;
    *(uint8_t*)0x7fff001fee96 = t748;
    *(uint8_t*)0x7fff001fee95 = t749;
    *(uint8_t*)0x7fff001fee94 = t750;
    *(uint8_t*)0x7fff001fee93 = t751;
    *(uint8_t*)0x7fff001fee92 = t752;
    *(uint8_t*)0x7fff001fee91 = t753;
    *(uint64_t*)0x7fff001fee90 = v43312;

    // 0x1414b3bf4: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t754;
    *(uint8_t*)0x7fff001feece = t755;
    *(uint8_t*)0x7fff001feecd = t756;
    *(uint8_t*)0x7fff001feecc = t757;
    *(uint8_t*)0x7fff001feecb = t758;
    *(uint8_t*)0x7fff001feeca = t759;
    *(uint8_t*)0x7fff001feec9 = t760;
    *(uint64_t*)0x7fff001feec8 = v43378;

    // 0x1414b3c00: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t761;
    *(uint8_t*)0x7fff001fef2e = t762;
    *(uint8_t*)0x7fff001fef2d = t763;
    *(uint8_t*)0x7fff001fef2c = t764;
    *(uint8_t*)0x7fff001fef2b = t765;
    *(uint8_t*)0x7fff001fef2a = t766;
    *(uint8_t*)0x7fff001fef29 = t767;
    *(uint64_t*)0x7fff001fef28 = v44075;

    // 0x1414b3c08: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t768;
    *(uint8_t*)0x7fff001fef36 = t769;
    *(uint8_t*)0x7fff001fef35 = t770;
    *(uint8_t*)0x7fff001fef34 = t771;
    *(uint8_t*)0x7fff001fef33 = t772;
    *(uint8_t*)0x7fff001fef32 = t773;
    *(uint8_t*)0x7fff001fef31 = t774;
    *(uint64_t*)0x7fff001fef30 = v43626;

    // 0x1414b3c10: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t775;
    *(uint8_t*)0x7fff001fef66 = t776;
    *(uint8_t*)0x7fff001fef65 = t777;
    *(uint8_t*)0x7fff001fef64 = t778;
    *(uint8_t*)0x7fff001fef63 = t779;
    *(uint8_t*)0x7fff001fef62 = t780;
    *(uint8_t*)0x7fff001fef61 = t781;
    *(uint64_t*)0x7fff001fef60 = v43659;

    // 0x1414b3c1c: sub edx, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x1414b3c2b: add edx, 0xaa5
    *(bytes<0>*)<sym> = t783;

    // 0x1414b3c5a: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t784;
    *(uint8_t*)0x7fff001fef9e = t785;
    *(uint8_t*)0x7fff001fef9d = t786;
    *(uint8_t*)0x7fff001fef9c = t787;
    *(uint8_t*)0x7fff001fef9b = t788;
    *(uint8_t*)0x7fff001fef9a = t789;
    *(uint8_t*)0x7fff001fef99 = t790;
    *(uint64_t*)0x7fff001fef98 = v44184;

    // 0x1414b3c88: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v44213;

    // 0x1414b3c90: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v44226;

    // 0x1414b3d01: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t791;
    *(uint8_t*)0x7fff001fefb6 = t792;
    *(uint8_t*)0x7fff001fefb5 = t793;
    *(uint8_t*)0x7fff001fefb4 = t794;
    *(uint8_t*)0x7fff001fefb3 = t795;
    *(uint8_t*)0x7fff001fefb2 = t796;
    *(uint8_t*)0x7fff001fefb1 = t797;
    *(uint64_t*)0x7fff001fefb0 = v44380;

    // 0x1414b3d2f: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v44422;

    // 0x1414b3d37: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v44409;

    // 0x1414b3d7f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t798;
    *(uint8_t*)0x7fff001fefde = t799;
    *(uint8_t*)0x7fff001fefdd = t800;
    *(uint8_t*)0x7fff001fefdc = t801;
    *(uint8_t*)0x7fff001fefdb = t802;
    *(uint8_t*)0x7fff001fefda = t803;
    *(uint8_t*)0x7fff001fefd9 = t804;
    *(uint64_t*)0x7fff001fefd8 = v44500;

    // 0x140485ab6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x140485abb;

    // 0x140485ac3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x140485ac7;

    // 0x1400ccf09: push r15
    *(uint8_t*)0x7fff001feff7 = t805;
    *(uint8_t*)0x7fff001feff6 = t806;
    *(uint8_t*)0x7fff001feff5 = t807;
    *(uint8_t*)0x7fff001feff4 = t808;
    *(uint8_t*)0x7fff001feff3 = t809;
    *(uint8_t*)0x7fff001feff2 = t810;
    *(uint8_t*)0x7fff001feff1 = t811;
    *(uint64_t*)0x7fff001feff0 = v44749;

    // 0x1400ccf0b: push r14
    *(uint8_t*)0x7fff001fefef = t812;
    *(uint8_t*)0x7fff001fefee = t813;
    *(uint8_t*)0x7fff001fefed = t814;
    *(uint8_t*)0x7fff001fefec = t815;
    *(uint8_t*)0x7fff001fefeb = t816;
    *(uint8_t*)0x7fff001fefea = t817;
    *(uint8_t*)0x7fff001fefe9 = t818;
    *(uint64_t*)0x7fff001fefe8 = v44725;

    // 0x1400ccf0d: push r13
    *(uint8_t*)0x7fff001fefe7 = t819;
    *(uint8_t*)0x7fff001fefe6 = t820;
    *(uint8_t*)0x7fff001fefe5 = t821;
    *(uint8_t*)0x7fff001fefe4 = t822;
    *(uint8_t*)0x7fff001fefe3 = t823;
    *(uint8_t*)0x7fff001fefe2 = t824;
    *(uint8_t*)0x7fff001fefe1 = t825;
    *(uint64_t*)0x7fff001fefe0 = v44747;

    // 0x1400ccf0f: push r12
    *(uint8_t*)0x7fff001fefdf = t826;
    *(uint8_t*)0x7fff001fefde = t827;
    *(uint8_t*)0x7fff001fefdd = t828;
    *(uint8_t*)0x7fff001fefdc = t829;
    *(uint8_t*)0x7fff001fefdb = t830;
    *(uint8_t*)0x7fff001fefda = t831;
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint64_t*)0x7fff001fefd8 = v44723;

    // 0x1400ccf11: push rsi
    *(uint8_t*)0x7fff001fefd7 = t833;
    *(uint8_t*)0x7fff001fefd6 = t834;
    *(uint8_t*)0x7fff001fefd5 = t835;
    *(uint8_t*)0x7fff001fefd4 = t836;
    *(uint8_t*)0x7fff001fefd3 = t837;
    *(uint8_t*)0x7fff001fefd2 = t838;
    *(uint8_t*)0x7fff001fefd1 = t839;
    *(uint64_t*)0x7fff001fefd0 = v44733;

    // 0x1400ccf12: push rdi
    *(uint8_t*)0x7fff001fefcf = t840;
    *(uint8_t*)0x7fff001fefce = t841;
    *(uint8_t*)0x7fff001fefcd = t842;
    *(uint8_t*)0x7fff001fefcc = t843;
    *(uint8_t*)0x7fff001fefcb = t844;
    *(uint8_t*)0x7fff001fefca = t845;
    *(uint8_t*)0x7fff001fefc9 = t846;
    *(uint64_t*)0x7fff001fefc8 = v44765;

    // 0x1400ccf13: push rbp
    *(uint8_t*)0x7fff001fefc7 = t847;
    *(uint8_t*)0x7fff001fefc6 = t848;
    *(uint8_t*)0x7fff001fefc5 = t849;
    *(uint8_t*)0x7fff001fefc4 = t850;
    *(uint8_t*)0x7fff001fefc3 = t851;
    *(uint8_t*)0x7fff001fefc2 = t852;
    *(uint8_t*)0x7fff001fefc1 = t853;
    *(uint64_t*)0x7fff001fefc0 = v44755;

    // 0x1400ccf14: push rbx
    *(uint8_t*)0x7fff001fefbf = t854;
    *(uint8_t*)0x7fff001fefbe = t855;
    *(uint8_t*)0x7fff001fefbd = t856;
    *(uint8_t*)0x7fff001fefbc = t857;
    *(uint8_t*)0x7fff001fefbb = t858;
    *(uint8_t*)0x7fff001fefba = t859;
    *(uint8_t*)0x7fff001fefb9 = t860;
    *(uint64_t*)0x7fff001fefb8 = v44763;

    // 0x1400ccf41: test rsi, rsi
    *(bytes<0>*)<sym> = v44897;

    // 0x1400ccf47: test r8, r8
    *(bytes<0>*)<sym> = v44719;

    // 0x1400ccf9e: cmp rbx, rbp
    *(bytes<0>*)<sym> = t861;

    // 0x1400ccfa1: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v44769;

    // 0x1400ccfea: cmp rsi, r15
    *(bytes<0>*)<sym> = t869;

    // 0x1400cd02e: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xd0;
    *(uint64_t*)0x7fff001fef88 = 0x1400cd030;

    // 0x8564b53875ef175a: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t870;
    *(uint8_t*)0x8564b53875ef175a = t870;

    // 0x8564b53875ef175c: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t871;
    *(uint8_t*)0x8564b53875ef175a = t871;

    // 0x8564b53875ef175e: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t872;
    *(uint8_t*)0x8564b53875ef175a = t872;

    // 0x8564b53875ef1760: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t873;
    *(uint8_t*)0x8564b53875ef175a = t873;

    // 0x8564b53875ef1762: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t874;
    *(uint8_t*)0x8564b53875ef175a = t874;

    // 0x8564b53875ef1764: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t875;
    *(uint8_t*)0x8564b53875ef175a = t875;

    // 0x8564b53875ef1766: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t876;
    *(uint8_t*)0x8564b53875ef175a = t876;

    // 0x8564b53875ef1768: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t877;
    *(uint8_t*)0x8564b53875ef175a = t877;

    // 0x8564b53875ef176a: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t878;
    *(uint8_t*)0x8564b53875ef175a = t878;

    // 0x8564b53875ef176c: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t879;
    *(uint8_t*)0x8564b53875ef175a = t879;

    // 0x8564b53875ef176e: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t880;
    *(uint8_t*)0x8564b53875ef175a = t880;

    // 0x8564b53875ef1770: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t881;
    *(uint8_t*)0x8564b53875ef175a = t881;

    // 0x8564b53875ef1772: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t882;
    *(uint8_t*)0x8564b53875ef175a = t882;

    // 0x8564b53875ef1774: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t883;
    *(uint8_t*)0x8564b53875ef175a = t883;

    // 0x8564b53875ef1776: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t884;
    *(uint8_t*)0x8564b53875ef175a = t884;

    // 0x8564b53875ef1778: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t885;
    *(uint8_t*)0x8564b53875ef175a = t885;

    // 0x8564b53875ef177a: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t886;
    *(uint8_t*)0x8564b53875ef175a = t886;

    // 0x8564b53875ef177c: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t887;
    *(uint8_t*)0x8564b53875ef175a = t887;

    // 0x8564b53875ef177e: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t888;
    *(uint8_t*)0x8564b53875ef175a = t888;

    // 0x8564b53875ef1780: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t889;
    *(uint8_t*)0x8564b53875ef175a = t889;

    // 0x8564b53875ef1782: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t890;
    *(uint8_t*)0x8564b53875ef175a = t890;

    // 0x8564b53875ef1784: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t891;
    *(uint8_t*)0x8564b53875ef175a = t891;

    // 0x8564b53875ef1786: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t892;
    *(uint8_t*)0x8564b53875ef175a = t892;

    // 0x8564b53875ef1788: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t893;
    *(uint8_t*)0x8564b53875ef175a = t893;

    // 0x8564b53875ef178a: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t894;
    *(uint8_t*)0x8564b53875ef175a = t894;

    // 0x8564b53875ef178c: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t895;
    *(uint8_t*)0x8564b53875ef175a = t895;

    // 0x8564b53875ef178e: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t896;
    *(uint8_t*)0x8564b53875ef175a = t896;

    // 0x8564b53875ef1790: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t897;
    *(uint8_t*)0x8564b53875ef175a = t897;

    // 0x8564b53875ef1792: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t898;
    *(uint8_t*)0x8564b53875ef175a = t898;

    // 0x8564b53875ef1794: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t899;
    *(uint8_t*)0x8564b53875ef175a = t899;

    // 0x8564b53875ef1796: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t900;
    *(uint8_t*)0x8564b53875ef175a = t900;

    // 0x8564b53875ef1798: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t901;
    *(uint8_t*)0x8564b53875ef175a = t901;

    // 0x8564b53875ef179a: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t902;
    *(uint8_t*)0x8564b53875ef175a = t902;

    // 0x8564b53875ef179c: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t903;
    *(uint8_t*)0x8564b53875ef175a = t903;

    // 0x8564b53875ef179e: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t904;
    *(uint8_t*)0x8564b53875ef175a = t904;

    // 0x8564b53875ef17a0: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t905;
    *(uint8_t*)0x8564b53875ef175a = t905;

    // 0x8564b53875ef17a2: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t906;
    *(uint8_t*)0x8564b53875ef175a = t906;

    // 0x8564b53875ef17a4: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t907;
    *(uint8_t*)0x8564b53875ef175a = t907;

    // 0x8564b53875ef17a6: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t908;
    *(uint8_t*)0x8564b53875ef175a = t908;

    // 0x8564b53875ef17a8: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t909;
    *(uint8_t*)0x8564b53875ef175a = t909;

    // 0x8564b53875ef17aa: add byte ptr [rax], al
    *(uint8_t*)0x8564b53875ef175a = t910;
    *(uint8_t*)0x8564b53875ef175a = t910;
```
