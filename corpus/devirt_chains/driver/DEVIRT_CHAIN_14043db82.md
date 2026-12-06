# Devirtualized pseudocode — chain driver_14043db82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043db82` |
| seed | `0xcd8a71add10a35fd` |
| insns_emulated | `4000` |
| expected_insns | `4470` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142109be7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3645 |
| raw mem_writes | 2322 |
| stmts after lifting | 5967 |
| constant-only writes before fold | 4282 |
| constant-only writes after fold  | 4282 |
| byte-stores coalesced | 232 |
| stmts killed by DCE | 2958 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0xea5213cc9482f9c
   r12 = 0xffff
   r13 = 0x0
   rsp = 0x7fff001fea90
   rip = 0x142109beb
```

## CSE common sub-expressions

```
    t1 = (v3421 - v3094)
    t2 = (v3442 + v3423)
    t3 = (v3444 - v3403)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = concat(extract<63:8>(v3423), 0x0)
    t6 = (v11648 + v11646)
    t7 = (v11650 - v11658)
    t8 = (v11658 + v3094)
    t9 = zext<?>(v11809)
   t10 = zext<?>(v11812)
   t11 = zext<?>(v11820)
   t12 = zext<?>(v11823)
   t13 = (v11831 >> 0x1c)
   t14 = zext<?>(v11842)
   t15 = zext<?>(v11845)
   t16 = zext<?>(v11863)
   t17 = (v11864 << 0x1c)
   t18 = (v11824 | v11874)
   t19 = zext<?>(v11888)
   t20 = (v11896 >> 0x38)
   t21 = concat(extract<63:8>(v11898), (extract<7:0>(v11898) + zext<?>(v11907)))
   t22 = zext<?>(v11922)
   t23 = (v11923 << 0x38)
   t24 = (v11881 & v11932)
   t25 = (v11934 | v11925)
   t26 = (v11964 - v11956)
   t27 = (v11966 + v11974)
   t28 = (v12072 ^ v12068)
   t29 = (v12074 * v12068)
   t30 = (v12085 >> 0x3c)
   t31 = (v12094 >> 0x20)
   t32 = (v12096 >> (zext<64>(extract<7:0>(v12087)) & 0x3f))
   t33 = (v12112 ^ v12110)
   t34 = (v12114 * v12110)
   t35 = (v12125 >> 0x3c)
   t36 = (v12134 >> 0x20)
   t37 = (v12136 >> (zext<64>(extract<7:0>(v12127)) & 0x3f))
   t38 = (v12103 ^ v12081)
   t39 = (v12150 * v12068)
   t40 = (v12143 ^ v12121)
   t41 = (v12161 * v12110)
   t42 = (v12168 ^ v12157)
   t43 = concat(0x16dda6a4945597, ((v12187 == 1) ? 0x1 : 0x0))
   t44 = (v12197 ^ v12195)
   t45 = (v12199 * v12195)
   t46 = (v12210 >> 0x3c)
   t47 = (v12219 >> 0x20)
   t48 = (v12221 >> (zext<64>(extract<7:0>(v12212)) & 0x3f))
   t49 = (v12228 ^ v12206)
   t50 = (v12235 * v12195)
   t51 = (v12242 ^ v12157)
   t52 = concat(extract<63:8>(v12081), ((v12272 == 1) ? 0x1 : 0x0))
   t53 = (v12070 ^ v12280)
   t54 = (v12282 * v12280)
   t55 = (v12293 >> 0x3c)
   t56 = (v12302 >> 0x20)
   t57 = (v12304 >> (zext<64>(extract<7:0>(v12295)) & 0x3f))
   t58 = (v12311 ^ v12289)
   t59 = (v12318 * v12280)
   t60 = zext<?>(v12329)
   t61 = concat(extract<63:8>(v12330), (((v12272 == 1) ? 0x1 : 0x0) & ((v12187 == 1) ? 0x1 : 0x0)))
   t62 = (v12325 ^ v12157)
   t63 = concat(0x0, ((v12354 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v12385)
   t65 = zext<?>(v12388)
   t66 = (v12060 * v12389)
   t67 = (v12396 + v11780)
   t68 = (v12463 - v12465)
   t69 = (v12467 - v12505)
   t70 = (v12520 + v12512)
   t71 = (v12505 + v12465)
   t72 = (v12534 + v12530)
   t73 = (v12615 + v11941)
   t74 = (v12747 - v12739)
   t75 = (v12757 + v12749)
   t76 = (v12858 * v12389)
   t77 = (v12958 + v12910)
   t78 = (v13539 ^ v13535)
   t79 = (v13541 * v13535)
   t80 = (v13552 >> 0x3c)
   t81 = (v13561 >> 0x20)
   t82 = (v13563 >> (zext<64>(extract<7:0>(v13554)) & 0x3f))
   t83 = (v13570 ^ v13548)
   t84 = (v13585 * v13535)
   t85 = (v13598 ^ v13596)
   t86 = (v13600 * v13596)
   t87 = (v13611 >> 0x3c)
   t88 = (v13620 >> 0x20)
   t89 = (v13622 >> (zext<64>(extract<7:0>(v13613)) & 0x3f))
   t90 = (v13629 ^ v13607)
   t91 = (v13636 * v13596)
   t92 = (v13592 ^ v13643)
   t93 = (v13654 ^ v13647)
   t94 = (v13665 ^ v13663)
   t95 = (v13667 * v13663)
   t96 = (v13678 >> 0x3c)
   t97 = (v13687 >> 0x20)
   t98 = (v13689 >> (zext<64>(extract<7:0>(v13680)) & 0x3f))
   t99 = (v13696 ^ v13674)
  t100 = (v13703 * v13663)
  t101 = (v13710 ^ v13643)
  t102 = (v13723 ^ v13721)
  t103 = (v13725 * v13721)
  t104 = (v13736 >> 0x3c)
  t105 = (v13745 >> 0x20)
  t106 = (v13747 >> (zext<64>(extract<7:0>(v13738)) & 0x3f))
  t107 = (v13761 ^ v13714)
  t108 = (v13763 | v13656)
  t109 = (v13754 ^ v13732)
  t110 = (v13777 * v13721)
  t111 = (v13784 ^ v13643)
  t112 = (v13795 ^ v13788)
  t113 = (v13797 | v13770)
  t114 = concat(0x0, ((v13874 == 1) ? 0x1 : 0x0))
  t115 = (v13537 ^ v13889)
  t116 = (v13891 * v13889)
  t117 = (v13902 >> 0x3c)
  t118 = (v13911 >> 0x20)
  t119 = (v13913 >> (zext<64>(extract<7:0>(v13904)) & 0x3f))
  t120 = (v13920 ^ v13898)
  t121 = (v13927 * v13889)
  t122 = (v13934 ^ v13643)
  t123 = (v13956 - v13577)
  t124 = (v13982 + v13974)
  t125 = zext<?>(v13992)
  t126 = (v14052 ^ v14048)
  t127 = (v14054 * v14048)
  t128 = (v14065 >> 0x3c)
  t129 = (v14074 >> 0x20)
  t130 = (v14076 >> (zext<64>(extract<7:0>(v14067)) & 0x3f))
  t131 = (v14083 ^ v14061)
  t132 = (v14099 ^ v14097)
  t133 = (v14101 * v14097)
  t134 = (v14112 >> 0x3c)
  t135 = (v14121 >> 0x20)
  t136 = (v14123 >> (zext<64>(extract<7:0>(v14114)) & 0x3f))
  t137 = (v14090 * v14048)
  t138 = (v14130 ^ v14108)
  t139 = (v14141 * v14097)
  t140 = (v14148 ^ v14137)
  t141 = concat(0x0, ((v14202 == 1) ? 0x1 : 0x0))
  t142 = (v14215 ^ v14213)
  t143 = (v14217 * v14213)
  t144 = (v14228 >> 0x3c)
  t145 = (v14237 >> 0x20)
  t146 = (v14239 >> (zext<64>(extract<7:0>(v14230)) & 0x3f))
  t147 = (v14246 ^ v14224)
  t148 = (v14253 * v14213)
  t149 = (v14260 ^ v14137)
  t150 = concat(0x0, ((v14286 == 1) ? 0x1 : 0x0))
  t151 = (v14303 ^ v14301)
  t152 = (v14305 * v14301)
  t153 = (v14316 >> 0x3c)
  t154 = (v14325 >> 0x20)
  t155 = (v14327 >> (zext<64>(extract<7:0>(v14318)) & 0x3f))
  t156 = (v14334 ^ v14312)
  t157 = (v14341 * v14301)
  t158 = zext<?>(v14352)
  t159 = concat(extract<63:8>(v14353), (((v14202 == 1) ? 0x1 : 0x0) & ((v14286 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v14353), 0x0)
  t161 = (v14348 ^ v14137)
  t162 = concat(0x0, ((v14393 == 1) ? 0x1 : 0x0))
  t163 = (v14050 ^ v14397)
  t164 = (v14399 * v14397)
  t165 = (v14410 >> 0x3c)
  t166 = (v14419 >> 0x20)
  t167 = (v14421 >> (zext<64>(extract<7:0>(v14412)) & 0x3f))
  t168 = (v14428 ^ v14406)
  t169 = (v14435 * v14397)
  t170 = (v14442 ^ v14137)
  t171 = (v14464 - v13577)
  t172 = (v14508 ^ v14506)
  t173 = (v14510 * v14506)
  t174 = (v14521 >> 0x3c)
  t175 = (v14530 >> 0x20)
  t176 = (v14532 >> (zext<64>(extract<7:0>(v14523)) & 0x3f))
  t177 = (v14546 + v14498)
  t178 = (v14539 ^ v14517)
  t179 = (v14556 * v14506)
  t180 = (v14563 ^ v12157)
  t181 = (v14585 - v13577)
  t182 = (v14661 + v14653)
  t183 = (v15186 - v15188)
  t184 = zext<?>(v16418)
  t185 = zext<?>(v16521)
  t186 = concat(extract<63:8>(v16522), (((v12354 == 1) ? 0x1 : 0x0) & ((v12187 == 1) ? 0x1 : 0x0)))
  t187 = concat(extract<63:8>(v16522), ((((v12354 == 1) ? 0x1 : 0x0) & ((v12187 == 1) ? 0x1 : 0x0)) & ((v12272 == 1) ? 0x1 : 0x0)))
  t188 = zext<?>(v16539)
  t189 = zext<?>(v16542)
  t190 = zext<?>(v16559)
  t191 = zext<?>(v16571)
  t192 = (v16769 * v16771)
  t193 = (v16777 + v16773)
  t194 = (v16787 - v16771)
  t195 = -(v16826)
  t196 = -(v19745)
  t197 = (v22647 + v22494)
  t198 = (v22712 * v22714)
  t199 = (v22720 + v22716)
  t200 = (v22763 - v22734)
  t201 = (v22753 + v22769)
  t202 = (v22765 - v22734)
  t203 = (v22813 + v22805)
  t204 = (v22835 - v22494)
  t205 = (v22845 + v22494)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2805)
  t291 = extract<55:48>(v2805)
  t292 = extract<47:40>(v2805)
  t293 = extract<39:32>(v2805)
  t294 = extract<31:24>(v2805)
  t295 = extract<23:16>(v2805)
  t296 = extract<15:8>(v2805)
  t297 = extract<63:56>(v2977)
  t298 = extract<55:48>(v2977)
  t299 = extract<47:40>(v2977)
  t300 = extract<39:32>(v2977)
  t301 = extract<31:24>(v2977)
  t302 = extract<23:16>(v2977)
  t303 = extract<15:8>(v2977)
  t304 = extract<63:56>(v2990)
  t305 = extract<55:48>(v2990)
  t306 = extract<47:40>(v2990)
  t307 = extract<39:32>(v2990)
  t308 = extract<31:24>(v2990)
  t309 = extract<23:16>(v2990)
  t310 = extract<15:8>(v2990)
  t311 = extract<63:56>(v3003)
  t312 = extract<55:48>(v3003)
  t313 = extract<47:40>(v3003)
  t314 = extract<39:32>(v3003)
  t315 = extract<31:24>(v3003)
  t316 = extract<23:16>(v3003)
  t317 = extract<15:8>(v3003)
  t318 = extract<63:56>(v3029)
  t319 = extract<55:48>(v3029)
  t320 = extract<47:40>(v3029)
  t321 = extract<39:32>(v3029)
  t322 = extract<31:24>(v3029)
  t323 = extract<23:16>(v3029)
  t324 = extract<15:8>(v3029)
  t325 = extract<63:56>(v3042)
  t326 = extract<55:48>(v3042)
  t327 = extract<47:40>(v3042)
  t328 = extract<39:32>(v3042)
  t329 = extract<31:24>(v3042)
  t330 = extract<23:16>(v3042)
  t331 = extract<15:8>(v3042)
  t332 = extract<63:56>(v3055)
  t333 = extract<55:48>(v3055)
  t334 = extract<47:40>(v3055)
  t335 = extract<39:32>(v3055)
  t336 = extract<31:24>(v3055)
  t337 = extract<23:16>(v3055)
  t338 = extract<15:8>(v3055)
  t339 = extract<63:56>(v3068)
  t340 = extract<55:48>(v3068)
  t341 = extract<47:40>(v3068)
  t342 = extract<39:32>(v3068)
  t343 = extract<31:24>(v3068)
  t344 = extract<23:16>(v3068)
  t345 = extract<15:8>(v3068)
  t346 = extract<63:56>(v3081)
  t347 = extract<55:48>(v3081)
  t348 = extract<47:40>(v3081)
  t349 = extract<39:32>(v3081)
  t350 = extract<31:24>(v3081)
  t351 = extract<23:16>(v3081)
  t352 = extract<15:8>(v3081)
  t353 = extract<63:56>(v3094)
  t354 = extract<55:48>(v3094)
  t355 = extract<47:40>(v3094)
  t356 = extract<39:32>(v3094)
  t357 = extract<31:24>(v3094)
  t358 = extract<23:16>(v3094)
  t359 = extract<15:8>(v3094)
  t360 = extract<63:56>(v3133)
  t361 = extract<55:48>(v3133)
  t362 = extract<47:40>(v3133)
  t363 = extract<39:32>(v3133)
  t364 = extract<31:24>(v3133)
  t365 = extract<23:16>(v3133)
  t366 = extract<15:8>(v3133)
  t367 = extract<63:56>(v3423)
  t368 = extract<55:48>(v3423)
  t369 = extract<47:40>(v3423)
  t370 = extract<39:32>(v3423)
  t371 = extract<31:24>(v3423)
  t372 = extract<23:16>(v3423)
  t373 = extract<15:8>(v3423)
  t374 = extract<63:56>(v3452)
  t375 = extract<55:48>(v3452)
  t376 = extract<47:40>(v3452)
  t377 = extract<39:32>(v3452)
  t378 = extract<31:24>(v3452)
  t379 = extract<23:16>(v3452)
  t380 = extract<15:8>(v3452)
  t381 = extract<63:56>(v11726)
  t382 = extract<55:48>(v11726)
  t383 = extract<47:40>(v11726)
  t384 = extract<39:32>(v11726)
  t385 = extract<31:24>(v11726)
  t386 = extract<23:16>(v11726)
  t387 = extract<15:8>(v11726)
  t388 = extract<31:0>(v11807)
  t389 = (v11809 & 0xfffffff)
  t390 = extract<31:0>((0x8 + v11807))
  t391 = (v11820 & 0xfffffff)
  t392 = extract<31:0>(v11835)
  t393 = (v11842 & 0xfffffff)
  t394 = (v11823 - v11812)
  t395 = (extract<31:0>(v11835) + zext<?>(v11857))
  t396 = (v11863 & 0xfffffff)
  t397 = (v11888 - v11845)
  t398 = (extract<7:0>(v11898) + zext<?>(v11907))
  t399 = zext<?>(v11921)
  t400 = (v12172 - v12179)
  t401 = ((v12187 == 1) ? 0x1 : 0x0)
  t402 = extract<63:56>(v12157)
  t403 = extract<55:48>(v12157)
  t404 = extract<47:40>(v12157)
  t405 = extract<39:32>(v12157)
  t406 = extract<31:24>(v12157)
  t407 = extract<23:16>(v12157)
  t408 = extract<15:8>(v12157)
  t409 = (v12246 - v12264)
  t410 = ((v12272 == 1) ? 0x1 : 0x0)
  t411 = extract<31:0>(v12274)
  t412 = (v12339 - v12346)
  t413 = ((v12354 == 1) ? 0x1 : 0x0)
  t414 = extract<31:0>(v12375)
  t415 = (((v12272 == 1) ? 0x1 : 0x0) & ((v12187 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v12384)
  t417 = (v12385 & extract<31:0>(v12375))
  t418 = extract<63:56>(v12389)
  t419 = extract<55:48>(v12389)
  t420 = extract<47:40>(v12389)
  t421 = extract<39:32>(v12389)
  t422 = extract<31:24>(v12388)
  t423 = extract<23:16>(v12388)
  t424 = extract<15:8>(v12388)
  t425 = extract<63:56>(v12486)
  t426 = extract<55:48>(v12486)
  t427 = extract<47:40>(v12486)
  t428 = extract<39:32>(v12486)
  t429 = extract<31:24>(v12486)
  t430 = extract<23:16>(v12486)
  t431 = extract<15:8>(v12486)
  t432 = extract<63:56>(v12542)
  t433 = extract<55:48>(v12542)
  t434 = extract<47:40>(v12542)
  t435 = extract<39:32>(v12542)
  t436 = extract<31:24>(v12542)
  t437 = extract<23:16>(v12542)
  t438 = extract<15:8>(v12542)
  t439 = extract<63:56>(v13938)
  t440 = extract<55:48>(v13938)
  t441 = extract<47:40>(v13938)
  t442 = extract<39:32>(v13938)
  t443 = extract<31:24>(v13938)
  t444 = extract<23:16>(v13938)
  t445 = extract<15:8>(v13938)
  t446 = extract<31:0>(v13876)
  t447 = (v14180 - v14187)
  t448 = ((v14202 == 1) ? 0x1 : 0x0)
  t449 = extract<31:0>(v14204)
  t450 = (v14264 - v14271)
  t451 = (v14371 - v14378)
  t452 = extract<63:56>(v14446)
  t453 = extract<55:48>(v14446)
  t454 = extract<47:40>(v14446)
  t455 = extract<39:32>(v14446)
  t456 = extract<31:24>(v14446)
  t457 = extract<23:16>(v14446)
  t458 = extract<15:8>(v14446)
  t459 = extract<63:56>(v14567)
  t460 = extract<55:48>(v14567)
  t461 = extract<47:40>(v14567)
  t462 = extract<39:32>(v14567)
  t463 = extract<31:24>(v14567)
  t464 = extract<23:16>(v14567)
  t465 = extract<15:8>(v14567)
  t466 = extract<63:56>(v15202)
  t467 = extract<55:48>(v15202)
  t468 = extract<47:40>(v15202)
  t469 = extract<39:32>(v15202)
  t470 = extract<31:24>(v15202)
  t471 = extract<23:16>(v15202)
  t472 = extract<15:8>(v15202)
  t473 = (extract<31:0>(v16416) | 0x693abfdb)
  t474 = ((((v12354 == 1) ? 0x1 : 0x0) & ((v12187 == 1) ? 0x1 : 0x0)) & ((v12272 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v16538)
  t476 = (v16539 | 0x693abfdb)
  t477 = (extract<31:0>(v16569) & extract<31:0>(v14395))
  t478 = extract<63:56>(v16803)
  t479 = extract<55:48>(v16803)
  t480 = extract<47:40>(v16803)
  t481 = extract<39:32>(v16803)
  t482 = extract<31:24>(v16803)
  t483 = extract<23:16>(v16803)
  t484 = extract<15:8>(v16803)
  t485 = extract<63:56>(v16884)
  t486 = extract<55:48>(v16884)
  t487 = extract<47:40>(v16884)
  t488 = extract<39:32>(v16884)
  t489 = extract<31:24>(v16884)
  t490 = extract<23:16>(v16884)
  t491 = extract<15:8>(v16884)
  t492 = extract<63:56>(v19749)
  t493 = extract<55:48>(v19749)
  t494 = extract<47:40>(v19749)
  t495 = extract<39:32>(v19749)
  t496 = extract<31:24>(v19749)
  t497 = extract<23:16>(v19749)
  t498 = extract<15:8>(v19749)
  t499 = extract<63:56>(v19745)
  t500 = extract<55:48>(v19745)
  t501 = extract<47:40>(v19745)
  t502 = extract<39:32>(v19745)
  t503 = extract<31:24>(v19745)
  t504 = extract<23:16>(v19745)
  t505 = extract<15:8>(v19745)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007965d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142105e3e: mov rbp, rsp
    rbp = v2770;

    // 0x142105e41: sub rsp, 0x3a0
    rsp = 0x7fff001fea90;

    // 0x142105e48: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142105e53: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142105e6b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142105ead: mov rdi, rsi
    rdi = v2889;

    // 0x142105eb0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142105ec2: mov rcx, rdx
    rcx = v2897;

    // 0x142105ec5: mov r8, rdx
    r8 = v2897;

    // 0x142105eeb: add rax, rdx
    rax = v2944;

    // 0x142105f08: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142105f14: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142105f20: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142105f2f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142105f3e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142105f4d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142105f5c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142105f6b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142105f7a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142105f89: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142105fb3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142105fea: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x142105ffc: mov rcx, r8
    rcx = v2907;

    // 0x142106016: add rax, rdx
    rax = v3209;

    // 0x14210603a: mov rcx, r8
    rcx = v2907;

    // 0x142106066: add rax, rdx
    rax = v3306;

    // 0x14210608d: mov rcx, r8
    rcx = v2907;

    // 0x1421060a7: add rax, rdx
    rax = v3377;

    // 0x1421060b4: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x1421060b9: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1421060be: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1421060de: sub rdx, r10
    rdx = t1;

    // 0x1421060ec: add rax, rdx
    rax = t2;

    // 0x1421060ef: sub rax, rcx
    rax = t3;

    // 0x142106126: seta bl
    rbx = t4;

    // 0x14210612b: setne dl
    rdx = t5;

    // 0x142106166: seta bl
    rbx = t4;

    // 0x142106169: or bl, dil
    rbx = t4;

    // 0x14210617e: add bl, sil
    rbx = t4;

    // 0x142106181: sub bl, dil
    rbx = t4;

    // 0x142106184: shl bl, 6
    rbx = t4;

    // 0x1421061e1: seta bl
    rbx = t4;

    // 0x142106229: seta bl
    rbx = t4;

    // 0x14210622c: or bl, dl
    rbx = t4;

    // 0x14210623d: add bl, dil
    rbx = t4;

    // 0x142106240: sub bl, dl
    rbx = t4;

    // 0x142106259: mov rax, r10
    rax = v3471;

    // 0x142106260: mov rsi, r13
    rsi = v3482;

    // 0x142106286: mov rdx, r10
    rdx = v3471;

    // 0x14210628d: mov rax, r13
    rax = v3482;

    // 0x1421062cc: mov rsi, r10
    rsi = v3471;

    // 0x1421062d3: mov r8, r13
    r8 = v3482;

    // 0x14210631b: mov rax, r14
    rax = v3764;

    // 0x142106322: mov r8, r15
    r8 = v3753;

    // 0x142106343: mov rax, r10
    rax = v3471;

    // 0x142106351: mov rax, r13
    rax = v3482;

    // 0x14210635f: mov rax, r10
    rax = v3471;

    // 0x14210636e: mov rax, r14
    rax = v3764;

    // 0x14210637a: mov rdi, r13
    rdi = v3482;

    // 0x142106385: mov rdi, r15
    rdi = v3753;

    // 0x1421063cb: mov r8, r10
    r8 = v3471;

    // 0x1421063d9: mov r8, r14
    r8 = v3764;

    // 0x1421063e0: mov r9, r13
    r9 = v3482;

    // 0x1421063ee: mov r9, r15
    r9 = v3753;

    // 0x142106430: mov rcx, r11
    rcx = v4715;

    // 0x142106441: mov rdx, rcx
    rdx = v4904;

    // 0x142106444: mov rdi, rcx
    rdi = v4904;

    // 0x142106447: xor rdx, rax
    rdx = v4911;

    // 0x14210644e: mov rcx, rdx
    rcx = v4924;

    // 0x142106455: mov rsi, rdx
    rsi = v4924;

    // 0x14210645c: shr rsi, cl
    rsi = v4939;

    // 0x142106462: mov r8, rsi
    r8 = v4953;

    // 0x14210646f: mov rsi, rdi
    rsi = v4915;

    // 0x142106472: mov r9, rdi
    r9 = v4915;

    // 0x142106475: xor rsi, rdx
    rsi = v4962;

    // 0x14210647c: mov rcx, rsi
    rcx = v4975;

    // 0x142106483: mov rdi, rsi
    rdi = v4975;

    // 0x1421064ad: mov rdi, rcx
    rdi = v5043;

    // 0x1421064c1: mov rdx, r9
    rdx = v4966;

    // 0x1421064c4: mov r10, r9
    r10 = v4966;

    // 0x1421064ce: xor rdx, rax
    rdx = v5058;

    // 0x1421064d5: mov rcx, rdx
    rcx = v5082;

    // 0x1421064dc: mov rsi, rdx
    rsi = v5082;

    // 0x1421064f0: mov r9, r8
    r9 = v5004;

    // 0x14210650c: mov r8, rcx
    r8 = v5159;

    // 0x142106520: mov rdx, r10
    rdx = v5062;

    // 0x142106523: xor rdx, rax
    rdx = v5174;

    // 0x14210652a: mov rcx, rdx
    rcx = v5185;

    // 0x142106531: mov rsi, rdx
    rsi = v5185;

    // 0x142106542: or r8, rdi
    r8 = v5045;

    // 0x142106564: or r8, rax
    r8 = v5251;

    // 0x14210656b: mov rax, r13
    rax = v3482;

    // 0x142106579: mov rdi, r15
    rdi = v3753;

    // 0x142106580: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3471;

    // 0x142106584: mov rax, rdx
    rax = v5311;

    // 0x142106592: mov rax, r14
    rax = v3764;

    // 0x1421065a0: mov rcx, r13
    rcx = v3482;

    // 0x1421065ae: mov r9, r15
    r9 = v3753;

    // 0x1421065b5: mov rcx, rdx
    rcx = v5311;

    // 0x1421065b8: mov r8, rdx
    r8 = v5311;

    // 0x1421065c6: mov rdx, r14
    rdx = v3764;

    // 0x1421065f7: mov rsi, r13
    rsi = v3482;

    // 0x142106605: mov rdi, r15
    rdi = v3753;

    // 0x14210660c: mov rsi, r8
    rsi = v5396;

    // 0x14210661a: mov r11, r14
    r11 = v3764;

    // 0x14210667e: mov rdx, r8
    rdx = v5396;

    // 0x142106685: mov rax, r13
    rax = v3482;

    // 0x1421066c7: mov r9, r8
    r9 = v5396;

    // 0x1421066ce: mov r11, r13
    r11 = v3482;

    // 0x142106729: mov rdi, rdx
    rdi = v6053;

    // 0x142106744: mov rdx, r15
    rdx = v3753;

    // 0x14210674f: mov rax, r14
    rax = v3764;

    // 0x1421067da: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v3227;

    // 0x1421067f8: mov rdi, rcx
    rdi = v6426;

    // 0x1421068b6: mov rax, r10
    rax = v6767;

    // 0x1421068bd: or rsi, rax
    rsi = v6771;

    // 0x1421068dc: mov r15, r14
    r15 = v6396;

    // 0x142106923: or rsi, r11
    rsi = v6911;

    // 0x14210697c: or rsi, rax
    rsi = v7062;

    // 0x14210697f: mov r9, qword ptr [rbp - 0x28]
    r9 = v3753;

    // 0x142106983: mov rcx, r9
    rcx = v7085;

    // 0x14210698a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3764;

    // 0x14210698e: mov rax, rbx
    rax = v7096;

    // 0x14210699b: mov rcx, r10
    rcx = v7115;

    // 0x1421069af: or rsi, rcx
    rsi = v7119;

    // 0x1421069b2: mov rcx, r13
    rcx = v3482;

    // 0x1421069c0: mov rdi, r8
    rdi = v5396;

    // 0x1421069c3: mov rdx, r8
    rdx = v5396;

    // 0x1421069d5: mov rdx, r13
    rdx = v3482;

    // 0x1421069d8: mov r15, r13
    r15 = v3482;

    // 0x1421069ed: mov r14, r9
    r14 = v7085;

    // 0x1421069f0: mov r8, r9
    r8 = v7085;

    // 0x1421069f7: mov r13, rdi
    r13 = v7162;

    // 0x1421069fe: mov r9, rbx
    r9 = v7096;

    // 0x142106a38: mov r12, rcx
    r12 = v7324;

    // 0x142106a4c: or rsi, r12
    rsi = v7350;

    // 0x142106ac1: or rsi, rax
    rsi = v7548;

    // 0x142106ac4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4500;

    // 0x142106aca: mov r10, qword ptr [rbp - 0x38]
    r10 = v4527;

    // 0x142106ad5: mov rcx, r9
    rcx = v7585;

    // 0x142106ae9: or rsi, rcx
    rsi = v7589;

    // 0x142106af1: mov rdx, r10
    rdx = v7619;

    // 0x142106af4: mov r10, qword ptr [rbp - 0x68]
    r10 = v4566;

    // 0x142106b15: mov r9, qword ptr [rbp - 0x70]
    r9 = v4604;

    // 0x142106b21: mov r14, r9
    r14 = v7679;

    // 0x142106b2b: mov r12, r10
    r12 = v7699;

    // 0x142106b46: or rsi, r9
    rsi = v7722;

    // 0x142106b97: or rsi, rax
    rsi = v7855;

    // 0x142106b9a: mov rax, qword ptr [rbp - 0x178]
    rax = v5315;

    // 0x142106ba3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5284;

    // 0x142106bb1: mov rax, r9
    rax = v7892;

    // 0x142106bc5: or rsi, rax
    rsi = v7896;

    // 0x142106bce: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5398;

    // 0x142106bf1: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v5367;

    // 0x142106c00: mov r14, r9
    r14 = v7984;

    // 0x142106c22: or rsi, r9
    rsi = v8025;

    // 0x142106c73: or rsi, rax
    rsi = v8158;

    // 0x142106c80: mov rdx, rsi
    rdx = v8174;

    // 0x142106c83: mov r8, rsi
    r8 = v8174;

    // 0x142106c86: xor rdx, rax
    rdx = v8181;

    // 0x142106c8d: mov rcx, rdx
    rcx = v8194;

    // 0x142106c94: mov rsi, rdx
    rsi = v8194;

    // 0x142106ca1: mov r9, rsi
    r9 = v8223;

    // 0x142106cae: mov rsi, r8
    rsi = v8185;

    // 0x142106cb1: mov r10, r8
    r10 = v8185;

    // 0x142106cb4: xor rsi, rdx
    rsi = v8232;

    // 0x142106cbb: mov rcx, rsi
    rcx = v8245;

    // 0x142106cc2: mov r8, rsi
    r8 = v8245;

    // 0x142106cda: mov rbx, r9
    rbx = v8274;

    // 0x142106cef: mov r8, rcx
    r8 = v8315;

    // 0x142106d00: mov rdx, r10
    rdx = v8236;

    // 0x142106d0a: xor rdx, rax
    rdx = v8330;

    // 0x142106d11: mov rcx, rdx
    rcx = v8352;

    // 0x142106d18: mov rsi, rdx
    rsi = v8352;

    // 0x142106d29: mov r9, qword ptr [rbp - 0x40]
    r9 = v5264;

    // 0x142106d2d: or r9, r8
    r9 = v8317;

    // 0x142106d4c: mov r8, rcx
    r8 = v8436;

    // 0x142106d60: mov rdx, r10
    rdx = v8236;

    // 0x142106d63: xor rdx, rax
    rdx = v8451;

    // 0x142106d6a: mov rcx, rdx
    rcx = v8462;

    // 0x142106d71: mov rsi, rdx
    rsi = v8462;

    // 0x142106da1: or rax, r8
    rax = v8438;

    // 0x142106dab: or r9, rax
    r9 = v8534;

    // 0x142106db2: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3227;

    // 0x142106e4f: mov rax, qword ptr [rbp - 0x130]
    rax = v7144;

    // 0x142106e56: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7166;

    // 0x142106e64: mov rdx, rax
    rdx = v8868;

    // 0x142106e91: mov r8, qword ptr [rbp - 0x160]
    r8 = v7214;

    // 0x142106eb5: mov rdx, r8
    rdx = v8951;

    // 0x142106f1b: mov r9, rdx
    r9 = v9175;

    // 0x142106f3a: mov rdx, r10
    rdx = v8570;

    // 0x142106fd2: mov r13, qword ptr [rbp - 0x20]
    r13 = v3764;

    // 0x142106fd9: mov r11, qword ptr [rbp - 0x28]
    r11 = v3753;

    // 0x142106fe5: mov rdx, rcx
    rdx = v9510;

    // 0x142107008: mov r12, qword ptr [rbp - 0x18]
    r12 = v3471;

    // 0x142107020: mov r9, qword ptr [rbp - 0x140]
    r9 = v3482;

    // 0x1421070df: mov rax, r11
    rax = v9500;

    // 0x1421070e6: mov r10, r13
    r10 = v9496;

    // 0x1421070e9: mov rsi, r13
    rsi = v9496;

    // 0x1421070f8: mov rax, rdx
    rax = v9929;

    // 0x1421070ff: or rdi, rax
    rdi = v9933;

    // 0x142107108: mov rcx, r9
    rcx = v9605;

    // 0x142107117: mov r13, qword ptr [rbp - 0x18]
    r13 = v3471;

    // 0x14210711b: mov rax, r13
    rax = v9980;

    // 0x142107123: mov r12, r10
    r12 = v9908;

    // 0x142107165: or rdi, r10
    rdi = v10078;

    // 0x14210716d: mov r10, r11
    r10 = v9500;

    // 0x142107174: mov r15, r12
    r15 = v9991;

    // 0x1421071c6: or rdi, rax
    rdi = v10233;

    // 0x1421071c9: mov r8, r12
    r8 = v9991;

    // 0x1421071df: mov rax, rcx
    rax = v10275;

    // 0x1421071e2: mov rdx, rcx
    rdx = v10275;

    // 0x1421071f6: or rdi, rax
    rdi = v10281;

    // 0x1421071f9: mov r10, r13
    r10 = v9980;

    // 0x142107273: or rdi, r14
    rdi = v10474;

    // 0x1421072df: or rdi, rax
    rdi = v10661;

    // 0x1421072e9: mov rax, rdx
    rax = v10683;

    // 0x1421072fd: or rdi, rax
    rdi = v10687;

    // 0x14210734c: or rdi, r15
    rdi = v10814;

    // 0x1421073a8: or rdi, rax
    rdi = v10962;

    // 0x1421073b7: mov rax, rdx
    rax = v10986;

    // 0x1421073cb: or rdi, rax
    rdi = v10990;

    // 0x142107415: or rdi, rsi
    rdi = v11115;

    // 0x14210745b: mov rdx, rdi
    rdx = v11122;

    // 0x142107472: or rdx, rax
    rdx = v11265;

    // 0x14210747f: mov r8, rdx
    r8 = v11272;

    // 0x142107482: mov r10, rdx
    r10 = v11272;

    // 0x142107485: xor r8, rsi
    r8 = v11279;

    // 0x14210748c: mov rcx, r8
    rcx = v11292;

    // 0x142107493: mov rax, r8
    rax = v11292;

    // 0x1421074aa: mov r9, rdx
    r9 = v11272;

    // 0x1421074ad: xor r9, r8
    r9 = v11328;

    // 0x1421074b4: mov rcx, r9
    rcx = v11339;

    // 0x1421074bb: mov rdx, r9
    rdx = v11339;

    // 0x1421074d3: mov rdi, rdx
    rdi = v11379;

    // 0x1421074e8: mov r9, rdx
    r9 = v11409;

    // 0x142107500: mov rsi, r10
    rsi = v11283;

    // 0x142107503: xor rsi, rax
    rsi = v11424;

    // 0x14210750a: mov rcx, rsi
    rcx = v11446;

    // 0x142107511: mov r8, rsi
    r8 = v11446;

    // 0x14210753b: mov r8, rcx
    r8 = v11521;

    // 0x14210754f: mov rax, r10
    rax = v11283;

    // 0x142107552: xor rax, rdx
    rax = v11536;

    // 0x142107559: mov rcx, rax
    rcx = v11547;

    // 0x142107560: mov rsi, rax
    rsi = v11547;

    // 0x14210756d: mov rax, r8
    rax = v11523;

    // 0x142107570: or rax, r9
    rax = v11411;

    // 0x142107596: or rcx, rax
    rcx = v11585;

    // 0x1421075a7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3423;

    // 0x1421075ab: add rsi, rax
    rsi = t6;

    // 0x1421075ae: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3403;

    // 0x1421075b2: sub rsi, rdx
    rsi = t7;

    // 0x1421075b5: add rdx, qword ptr [rbp - 0x50]
    rdx = t8;

    // 0x1421075b9: mov rax, qword ptr [rbp - 0x40]
    rax = v8552;

    // 0x1421075bd: or rax, rcx
    rax = v11628;

    // 0x1421075c0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3452;

    // 0x1421075c8: mov rcx, rax
    rcx = v11678;

    // 0x1421075cf: sub rsi, r8
    rsi = v11660;

    // 0x1421075d2: add rdx, r8
    rdx = v11668;

    // 0x1421075d5: mov r15, qword ptr [rbp - 0x80]
    r15 = v2891;

    // 0x1421075dd: add rdx, rsi
    rdx = v11712;

    // 0x1421075ee: mov r10, qword ptr [rbp - 0x90]
    r10 = v2831;

    // 0x1421075ff: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v2893;

    // 0x142107609: mov r12, rbx
    r12 = v11760;

    // 0x14210761c: mov rax, rcx
    rax = v11691;

    // 0x14210762c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3055;

    // 0x142107633: mov ecx, edx
    rcx = t9;

    // 0x142107635: and ecx, esi
    rcx = t10;

    // 0x142107637: lea r9d, [rdx + 8]
    r9 = t11;

    // 0x14210763b: and r9d, esi
    r9 = t12;

    // 0x14210763e: mov r8, rdx
    r8 = v11807;

    // 0x142107641: mov rdi, rdx
    rdi = v11807;

    // 0x142107644: shr r8, 0x1c
    r8 = t13;

    // 0x142107648: mov r14d, r8d
    r14 = t14;

    // 0x14210764b: and r14d, esi
    r14 = t15;

    // 0x142107656: adc r8d, 0
    r8 = t16;

    // 0x14210765a: mov ecx, r8d
    rcx = t16;

    // 0x14210765d: shl r8, 0x1c
    r8 = t17;

    // 0x142107661: or r9, r8
    r9 = t18;

    // 0x142107664: and ecx, edx
    rcx = t19;

    // 0x142107666: mov r8, rdi
    r8 = v11833;

    // 0x142107669: shr r8, 0x38
    r8 = t20;

    // 0x142107670: adc r8b, 0
    r8 = t21;

    // 0x142107674: movzx ecx, r8b
    rcx = t22;

    // 0x142107678: shl rcx, 0x38
    rcx = t23;

    // 0x142107686: and r9, rdx
    r9 = t24;

    // 0x142107689: or r9, rcx
    r9 = t25;

    // 0x14210768f: add r11, rax
    r11 = v11948;

    // 0x142107692: mov r14, r9
    r14 = v11941;

    // 0x142107695: sub r14, r11
    r14 = t26;

    // 0x1421076a2: add r14, rax
    r14 = t27;

    // 0x1421076cc: mov rdx, r13
    rdx = v11758;

    // 0x1421076f7: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v3042;

    // 0x1421076fe: mov r13, r10
    r13 = v12070;

    // 0x142107701: xor r13, r15
    r13 = t28;

    // 0x142107704: imul r13, r15
    r13 = t29;

    // 0x142107708: mov rcx, r13
    rcx = v12081;

    // 0x14210770b: shr rcx, 0x3c
    rcx = t30;

    // 0x14210770f: mov rsi, r13
    rsi = v12081;

    // 0x142107712: shr rsi, 0x20
    rsi = t31;

    // 0x142107716: shr rsi, cl
    rsi = t32;

    // 0x142107723: mov rdx, r10
    rdx = v12070;

    // 0x142107726: xor rdx, r8
    rdx = t33;

    // 0x142107729: imul rdx, r8
    rdx = t34;

    // 0x14210772d: mov rcx, rdx
    rcx = v12121;

    // 0x142107730: shr rcx, 0x3c
    rcx = t35;

    // 0x142107734: mov rax, rdx
    rax = v12121;

    // 0x142107737: shr rax, 0x20
    rax = t36;

    // 0x14210773b: shr rax, cl
    rax = t37;

    // 0x14210773e: xor rsi, r13
    rsi = t38;

    // 0x142107741: imul rsi, r15
    rsi = t39;

    // 0x142107745: xor rax, rdx
    rax = t40;

    // 0x142107748: imul rax, r8
    rax = t41;

    // 0x14210774c: xor rax, rsi
    rax = t42;

    // 0x14210775c: sete r15b
    r15 = t43;

    // 0x14210776e: mov rdx, r10
    rdx = v12070;

    // 0x142107771: xor rdx, rax
    rdx = t44;

    // 0x142107774: imul rdx, rax
    rdx = t45;

    // 0x142107778: mov rcx, rdx
    rcx = v12206;

    // 0x14210777b: shr rcx, 0x3c
    rcx = t46;

    // 0x14210777f: mov r8, rdx
    r8 = v12206;

    // 0x142107782: shr r8, 0x20
    r8 = t47;

    // 0x142107786: shr r8, cl
    r8 = t48;

    // 0x142107789: xor r8, rdx
    r8 = t49;

    // 0x14210778c: imul r8, rax
    r8 = t50;

    // 0x142107790: xor r8, rsi
    r8 = t51;

    // 0x1421077a4: sete r13b
    r13 = t52;

    // 0x1421077b6: xor r10, rax
    r10 = t53;

    // 0x1421077b9: imul r10, rax
    r10 = t54;

    // 0x1421077bd: mov rcx, r10
    rcx = v12289;

    // 0x1421077c0: shr rcx, 0x3c
    rcx = t55;

    // 0x1421077c4: mov r8, r10
    r8 = v12289;

    // 0x1421077c7: shr r8, 0x20
    r8 = t56;

    // 0x1421077cb: shr r8, cl
    r8 = t57;

    // 0x1421077ce: xor r8, r10
    r8 = t58;

    // 0x1421077d1: imul r8, rax
    r8 = t59;

    // 0x1421077d5: mov eax, r13d
    rax = t60;

    // 0x1421077d8: and al, r15b
    rax = t61;

    // 0x1421077db: xor r8, rsi
    r8 = t62;

    // 0x1421077f5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11726;

    // 0x142107809: sete cl
    rcx = t63;

    // 0x142107812: movzx r15d, al
    r15 = t64;

    // 0x142107816: and r15d, ecx
    r15 = t65;

    // 0x142107819: imul rdi, r15
    rdi = t66;

    // 0x142107821: add rdi, r12
    rdi = t67;

    // 0x142107824: sub rdi, r14
    rdi = v12411;

    // 0x142107827: sub rdi, qword ptr [rbp - 0x20]
    rdi = v12419;

    // 0x14210782b: add r14, r11
    r14 = v11956;

    // 0x14210782e: mov r11, qword ptr [rbp - 0x48]
    r11 = v12005;

    // 0x142107836: add r14, rdi
    r14 = v12435;

    // 0x14210784e: mov rax, rsi
    rax = v12461;

    // 0x142107851: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3068;

    // 0x142107858: sub rax, rdi
    rax = t68;

    // 0x14210785b: mov rcx, qword ptr [rbp - 0x238]
    rcx = v2859;

    // 0x142107862: or rcx, r11
    rcx = v12475;

    // 0x142107865: mov rdx, rcx
    rdx = v12477;

    // 0x142107868: imul rdx, rax
    rdx = v12467;

    // 0x14210787d: mov r14, qword ptr [rbp - 0x90]
    r14 = v2831;

    // 0x142107887: sub rax, r10
    rax = t69;

    // 0x142107894: add rdx, rax
    rdx = t70;

    // 0x142107897: imul rdx, rcx
    rdx = v12522;

    // 0x14210789b: add r10, rdi
    r10 = t71;

    // 0x14210789e: add r10, rdx
    r10 = t72;

    // 0x1421078a8: mov rax, rsi
    rax = v12461;

    // 0x1421078ab: mov r8, rsi
    r8 = v12461;

    // 0x1421078ae: sub rax, r12
    rax = v12561;

    // 0x1421078b1: imul rax, rcx
    rax = v12565;

    // 0x1421078c9: mov r10, r14
    r10 = v12503;

    // 0x1421078d9: mov rdx, rcx
    rdx = v12590;

    // 0x1421078dc: mov rcx, rax
    rcx = v12601;

    // 0x1421078df: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v2893;

    // 0x1421078e9: add rcx, r9
    rcx = t73;

    // 0x1421078fb: sub rcx, rbx
    rcx = v12623;

    // 0x1421078fe: sub rax, rbx
    rax = v12639;

    // 0x142107904: add rdx, rbx
    rdx = v12667;

    // 0x142107907: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2891;

    // 0x14210790f: sub rax, rcx
    rax = v12659;

    // 0x142107912: add rdx, rcx
    rdx = v12675;

    // 0x142107919: mov r14, r11
    r14 = v12443;

    // 0x14210791c: add rdx, rax
    rdx = v12697;

    // 0x14210793a: mov rcx, rdi
    rcx = v12465;

    // 0x14210793d: sub rcx, rax
    rcx = t74;

    // 0x14210794a: add rdx, rcx
    rdx = t75;

    // 0x14210795e: add rcx, rdx
    rcx = v12769;

    // 0x142107968: mov rax, r13
    rax = v12613;

    // 0x142107998: mov r13, r10
    r13 = v12597;

    // 0x1421079b6: mov rax, qword ptr [rbp - 0x10]
    rax = v11283;

    // 0x1421079ba: xor rax, rsi
    rax = v12866;

    // 0x1421079c1: mov rcx, rax
    rcx = v12877;

    // 0x1421079c8: mov r10, rax
    r10 = v12877;

    // 0x1421079cb: mov rdi, rax
    rdi = v12877;

    // 0x1421079e9: mov r9, qword ptr [rbp - 0x180]
    r9 = v4966;

    // 0x1421079f0: xor r9, rax
    r9 = v12918;

    // 0x1421079f7: mov rcx, r9
    rcx = v12929;

    // 0x1421079fe: mov r8, r9
    r8 = v12929;

    // 0x142107a08: imul rbx, r15
    rbx = t76;

    // 0x142107a0c: add rbx, rdx
    rbx = t77;

    // 0x142107a3a: mov r9, qword ptr [rbp - 0x150]
    r9 = v8236;

    // 0x142107a41: xor r9, rdi
    r9 = v13018;

    // 0x142107a48: mov rcx, r9
    rcx = v13029;

    // 0x142107a4f: mov rdx, r9
    rdx = v13029;

    // 0x142107a79: mov r8, r12
    r8 = v12459;

    // 0x142107a7c: xor r8, rdi
    r8 = v13090;

    // 0x142107a83: mov rcx, r8
    rcx = v13101;

    // 0x142107a8a: mov rax, r8
    rax = v13101;

    // 0x142107aad: mov r8, r12
    r8 = v12459;

    // 0x142107ab0: mov r15, r12
    r15 = v12459;

    // 0x142107ab3: xor r8, rdi
    r8 = v13152;

    // 0x142107aba: mov rcx, r8
    rcx = v13165;

    // 0x142107ac1: mov rsi, r8
    rsi = v13165;

    // 0x142107adf: mov r8, r12
    r8 = v12459;

    // 0x142107ae2: xor r8, rdi
    r8 = v13212;

    // 0x142107ae9: mov rcx, r8
    rcx = v13223;

    // 0x142107af0: mov r9, r8
    r9 = v13223;

    // 0x142107b1e: mov r12, qword ptr [rbp - 0x80]
    r12 = v2891;

    // 0x142107b2d: sub rbx, r11
    rbx = v12962;

    // 0x142107b52: mov r8, r15
    r8 = v13156;

    // 0x142107b55: xor r8, rdi
    r8 = v13344;

    // 0x142107b5c: mov rcx, r8
    rcx = v13366;

    // 0x142107b63: mov r9, r8
    r9 = v13366;

    // 0x142107b8e: mov r9, rcx
    r9 = v13427;

    // 0x142107ba2: mov rdi, r15
    rdi = v13156;

    // 0x142107ba5: xor rdi, rsi
    rdi = v13447;

    // 0x142107bac: mov rcx, rdi
    rcx = v13458;

    // 0x142107bb3: mov r8, rdi
    r8 = v13458;

    // 0x142107be8: mov rax, qword ptr [rbp - 0xb8]
    rax = v3003;

    // 0x142107bef: mov r8, rax
    r8 = v13537;

    // 0x142107bf2: xor r8, rsi
    r8 = t78;

    // 0x142107bf5: imul r8, rsi
    r8 = t79;

    // 0x142107bf9: mov rcx, r8
    rcx = v13548;

    // 0x142107bfc: shr rcx, 0x3c
    rcx = t80;

    // 0x142107c00: mov rdi, r8
    rdi = v13548;

    // 0x142107c03: shr rdi, 0x20
    rdi = t81;

    // 0x142107c07: shr rdi, cl
    rdi = t82;

    // 0x142107c0a: add r11, rdx
    r11 = v13505;

    // 0x142107c0d: xor rdi, r8
    rdi = t83;

    // 0x142107c10: imul rdi, rsi
    rdi = t84;

    // 0x142107c1e: mov r8, rax
    r8 = v13537;

    // 0x142107c21: xor r8, rdx
    r8 = t85;

    // 0x142107c24: imul r8, rdx
    r8 = t86;

    // 0x142107c28: mov rcx, r8
    rcx = v13607;

    // 0x142107c2b: shr rcx, 0x3c
    rcx = t87;

    // 0x142107c2f: mov rsi, r8
    rsi = v13607;

    // 0x142107c32: shr rsi, 0x20
    rsi = t88;

    // 0x142107c36: shr rsi, cl
    rsi = t89;

    // 0x142107c39: xor rsi, r8
    rsi = t90;

    // 0x142107c3c: imul rsi, rdx
    rsi = t91;

    // 0x142107c40: xor rdi, rsi
    rdi = t92;

    // 0x142107c4d: xor rdx, rdi
    rdx = t93;

    // 0x142107c5a: mov r9, rax
    r9 = v13537;

    // 0x142107c5d: xor r9, r8
    r9 = t94;

    // 0x142107c60: imul r9, r8
    r9 = t95;

    // 0x142107c64: mov rcx, r9
    rcx = v13674;

    // 0x142107c67: shr rcx, 0x3c
    rcx = t96;

    // 0x142107c6b: mov rdi, r9
    rdi = v13674;

    // 0x142107c6e: shr rdi, 0x20
    rdi = t97;

    // 0x142107c72: shr rdi, cl
    rdi = t98;

    // 0x142107c75: xor rdi, r9
    rdi = t99;

    // 0x142107c78: imul rdi, r8
    rdi = t100;

    // 0x142107c7c: xor rdi, rsi
    rdi = t101;

    // 0x142107c89: mov r9, rax
    r9 = v13537;

    // 0x142107c8c: xor r9, r8
    r9 = t102;

    // 0x142107c8f: imul r9, r8
    r9 = t103;

    // 0x142107c93: mov rcx, r9
    rcx = v13732;

    // 0x142107c96: shr rcx, 0x3c
    rcx = t104;

    // 0x142107c9a: mov r10, r9
    r10 = v13732;

    // 0x142107c9d: shr r10, 0x20
    r10 = t105;

    // 0x142107ca1: shr r10, cl
    r10 = t106;

    // 0x142107cae: xor rcx, rdi
    rcx = t107;

    // 0x142107cb1: or rcx, rdx
    rcx = t108;

    // 0x142107cb4: xor r10, r9
    r10 = t109;

    // 0x142107cb7: imul r10, r8
    r10 = t110;

    // 0x142107cbb: xor r10, rsi
    r10 = t111;

    // 0x142107cc8: xor r8, r10
    r8 = t112;

    // 0x142107cea: lea rdi, [r11 + r10]
    rdi = v13577;

    // 0x142107d04: or r8, rcx
    r8 = t113;

    // 0x142107d07: sete dl
    rdx = t114;

    // 0x142107d18: xor rax, r8
    rax = t115;

    // 0x142107d1b: imul rax, r8
    rax = t116;

    // 0x142107d1f: mov rcx, rax
    rcx = v13898;

    // 0x142107d22: shr rcx, 0x3c
    rcx = t117;

    // 0x142107d26: mov r9, rax
    r9 = v13898;

    // 0x142107d29: shr r9, 0x20
    r9 = t118;

    // 0x142107d2d: shr r9, cl
    r9 = t119;

    // 0x142107d30: xor r9, rax
    r9 = t120;

    // 0x142107d33: imul r9, r8
    r9 = t121;

    // 0x142107d37: xor r9, rsi
    r9 = t122;

    // 0x142107d41: mov rcx, r9
    rcx = v13938;

    // 0x142107d44: sub rcx, r11
    rcx = t123;

    // 0x142107d47: sub rcx, r10
    rcx = v13958;

    // 0x142107d4a: sub rcx, r13
    rcx = v13966;

    // 0x142107d57: add r14, rcx
    r14 = t124;

    // 0x142107d5a: mov eax, edx
    rax = t125;

    // 0x142107d72: sub rdi, rax
    rdi = v13850;

    // 0x142107d8c: mov rax, qword ptr [rbp - 0x88]
    rax = v3055;

    // 0x142107d93: mov r9, rax
    r9 = v14050;

    // 0x142107d96: xor r9, rdx
    r9 = t126;

    // 0x142107d99: imul r9, rdx
    r9 = t127;

    // 0x142107d9d: mov rcx, r9
    rcx = v14061;

    // 0x142107da0: shr rcx, 0x3c
    rcx = t128;

    // 0x142107da4: mov rdi, r9
    rdi = v14061;

    // 0x142107da7: shr rdi, 0x20
    rdi = t129;

    // 0x142107dab: shr rdi, cl
    rdi = t130;

    // 0x142107dae: xor rdi, r9
    rdi = t131;

    // 0x142107dbb: mov rbx, rax
    rbx = v14050;

    // 0x142107dbe: xor rbx, r9
    rbx = t132;

    // 0x142107dc1: imul rbx, r9
    rbx = t133;

    // 0x142107dc5: mov rcx, rbx
    rcx = v14108;

    // 0x142107dc8: shr rcx, 0x3c
    rcx = t134;

    // 0x142107dcc: mov r15, rbx
    r15 = v14108;

    // 0x142107dcf: shr r15, 0x20
    r15 = t135;

    // 0x142107dd3: shr r15, cl
    r15 = t136;

    // 0x142107dd6: imul rdi, rdx
    rdi = t137;

    // 0x142107dda: xor r15, rbx
    r15 = t138;

    // 0x142107ddd: imul r15, r9
    r15 = t139;

    // 0x142107de1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2831;

    // 0x142107de8: mov r12, qword ptr [rbp - 0x48]
    r12 = v12005;

    // 0x142107dfa: xor r15, rdi
    r15 = t140;

    // 0x142107e0c: sete sil
    rsi = t141;

    // 0x142107e20: mov rbx, rax
    rbx = v14050;

    // 0x142107e23: xor rbx, r9
    rbx = t142;

    // 0x142107e26: imul rbx, r9
    rbx = t143;

    // 0x142107e2a: mov rcx, rbx
    rcx = v14224;

    // 0x142107e2d: shr rcx, 0x3c
    rcx = t144;

    // 0x142107e31: mov r15, rbx
    r15 = v14224;

    // 0x142107e34: shr r15, 0x20
    r15 = t145;

    // 0x142107e38: shr r15, cl
    r15 = t146;

    // 0x142107e3b: xor r15, rbx
    r15 = t147;

    // 0x142107e3e: imul r15, r9
    r15 = t148;

    // 0x142107e42: xor r15, rdi
    r15 = t149;

    // 0x142107e55: sete r9b
    r9 = t150;

    // 0x142107e67: mov rbx, rax
    rbx = v14050;

    // 0x142107e6a: xor rbx, rdx
    rbx = t151;

    // 0x142107e6d: imul rbx, rdx
    rbx = t152;

    // 0x142107e71: mov rcx, rbx
    rcx = v14312;

    // 0x142107e74: shr rcx, 0x3c
    rcx = t153;

    // 0x142107e78: mov r15, rbx
    r15 = v14312;

    // 0x142107e7b: shr r15, 0x20
    r15 = t154;

    // 0x142107e7f: shr r15, cl
    r15 = t155;

    // 0x142107e82: xor r15, rbx
    r15 = t156;

    // 0x142107e85: imul r15, rdx
    r15 = t157;

    // 0x142107e89: mov edx, esi
    rdx = t158;

    // 0x142107e8b: and dl, r9b
    rdx = t159;

    // 0x142107e8e: and dl, r12b
    rdx = t160;

    // 0x142107e91: mov rsi, r12
    rsi = v14154;

    // 0x142107e94: xor r15, rdi
    r15 = t161;

    // 0x142107ea6: sete bl
    rbx = t162;

    // 0x142107eb3: xor rax, r15
    rax = t163;

    // 0x142107eb6: imul rax, r15
    rax = t164;

    // 0x142107eba: mov rcx, rax
    rcx = v14406;

    // 0x142107ebd: shr rcx, 0x3c
    rcx = t165;

    // 0x142107ec1: mov r12, rax
    r12 = v14406;

    // 0x142107ec4: shr r12, 0x20
    r12 = t166;

    // 0x142107ec8: shr r12, cl
    r12 = t167;

    // 0x142107ecb: xor r12, rax
    r12 = t168;

    // 0x142107ece: imul r12, r15
    r12 = t169;

    // 0x142107ed2: xor r12, rdi
    r12 = t170;

    // 0x142107edc: mov rdi, r12
    rdi = v14446;

    // 0x142107edf: sub rdi, r11
    rdi = t171;

    // 0x142107ee2: sub rdi, r10
    rdi = v14466;

    // 0x142107ee5: sub rdi, r13
    rdi = v14474;

    // 0x142107ee8: sub rdi, r14
    rdi = v14482;

    // 0x142107eeb: sub rdi, r8
    rdi = v14490;

    // 0x142107ef8: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v3042;

    // 0x142107eff: xor r12, r15
    r12 = t172;

    // 0x142107f02: imul r12, r15
    r12 = t173;

    // 0x142107f06: mov rcx, r12
    rcx = v14517;

    // 0x142107f09: shr rcx, 0x3c
    rcx = t174;

    // 0x142107f0d: mov rax, r12
    rax = v14517;

    // 0x142107f10: shr rax, 0x20
    rax = t175;

    // 0x142107f14: shr rax, cl
    rax = t176;

    // 0x142107f21: add rcx, rdi
    rcx = t177;

    // 0x142107f24: xor rax, r12
    rax = t178;

    // 0x142107f27: imul rax, r15
    rax = t179;

    // 0x142107f2b: xor rax, qword ptr [rbp - 0x50]
    rax = t180;

    // 0x142107f36: mov rdi, rax
    rdi = v14567;

    // 0x142107f39: sub rdi, r11
    rdi = t181;

    // 0x142107f3c: sub rdi, r10
    rdi = v14587;

    // 0x142107f3f: sub rdi, r13
    rdi = v14595;

    // 0x142107f42: sub rdi, r14
    rdi = v14603;

    // 0x142107f4e: mov r14, rax
    r14 = v14621;

    // 0x142107f55: sub rdi, r8
    rdi = v14611;

    // 0x142107f58: sub rdi, rcx
    rdi = v14645;

    // 0x142107f65: add r9, rdi
    r9 = t182;

    // 0x142107f6f: add r11, r10
    r11 = v14671;

    // 0x142107f72: add r11, qword ptr [rbp - 0x78]
    r11 = v14679;

    // 0x142107f76: add r11, r8
    r11 = v14687;

    // 0x142107f79: add r11, rcx
    r11 = v14695;

    // 0x142107f89: mov rax, qword ptr [rbp - 0x30]
    rax = v12389;

    // 0x142107f93: mov rdx, rax
    rdx = v14723;

    // 0x142107f9a: add rcx, r9
    rcx = v14713;

    // 0x142107fa1: mov rax, qword ptr [rbp - 0xc0]
    rax = v13820;

    // 0x142107fa8: or rax, qword ptr [rbp - 0x28]
    rax = v14163;

    // 0x142107fac: or rax, qword ptr [rbp - 0xb8]
    rax = v13995;

    // 0x142107fb3: mov rcx, r14
    rcx = v14632;

    // 0x142107fb6: or rcx, rdx
    rcx = v14734;

    // 0x142107fc0: or rax, rcx
    rax = v14784;

    // 0x142107fc3: mov r12, qword ptr [rbp - 0x2f8]
    r12 = v5043;

    // 0x142107fca: or rax, r12
    rax = v14809;

    // 0x142107fcd: mov r14, qword ptr [rbp - 0x300]
    r14 = v5159;

    // 0x142107fd4: mov rcx, r14
    rcx = v14818;

    // 0x142107fd7: or rcx, qword ptr [rbp - 0xa8]
    rcx = v5251;

    // 0x142107fde: or rcx, rax
    rcx = v14811;

    // 0x142107fe1: or rcx, qword ptr [rbp - 0x38]
    rcx = v8315;

    // 0x142107fe5: or rcx, qword ptr [rbp - 0x290]
    rcx = v8534;

    // 0x142107fec: mov r8, rcx
    r8 = v14843;

    // 0x142107fef: mov rax, qword ptr [rbp - 0xf0]
    rax = v6898;

    // 0x142107fff: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v7049;

    // 0x14210801a: mov rdx, rcx
    rdx = v14892;

    // 0x14210801d: mov rsi, rcx
    rsi = v14892;

    // 0x142108020: xor rdx, rax
    rdx = v14894;

    // 0x142108027: mov rcx, rdx
    rcx = v14907;

    // 0x14210802e: mov rdi, rdx
    rdi = v14907;

    // 0x142108038: or r8, qword ptr [rbp - 0x268]
    r8 = v11628;

    // 0x14210803f: mov r11, r8
    r11 = v14936;

    // 0x14210805a: mov r8, rsi
    r8 = v14898;

    // 0x14210805d: xor r8, rdx
    r8 = v14967;

    // 0x142108064: mov rcx, r8
    rcx = v14978;

    // 0x14210806b: mov rax, r8
    rax = v14978;

    // 0x142108096: mov r9, rsi
    r9 = v14898;

    // 0x1421080a0: xor r9, r8
    r9 = v15034;

    // 0x1421080a7: mov rcx, r9
    rcx = v15056;

    // 0x1421080ae: mov rdi, r9
    rdi = v15056;

    // 0x1421080cc: mov r9, rsi
    r9 = v14898;

    // 0x1421080cf: xor r9, r8
    r9 = v15103;

    // 0x1421080d6: mov rcx, r9
    rcx = v15114;

    // 0x1421080dd: mov r10, r9
    r10 = v15114;

    // 0x1421080f4: or rcx, rdx
    rcx = v15027;

    // 0x14210810e: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v2805;

    // 0x142108115: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3068;

    // 0x14210811c: sub rdx, rsi
    rdx = t183;

    // 0x142108123: add rdx, rsi
    rdx = v15188;

    // 0x14210812d: or rax, rcx
    rax = v15152;

    // 0x142108133: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9324;

    // 0x142108159: mov rdi, rdx
    rdi = v15265;

    // 0x14210815c: xor rdi, r9
    rdi = v15267;

    // 0x142108163: mov rcx, rdi
    rcx = v15278;

    // 0x14210816a: mov r8, rdi
    r8 = v15278;

    // 0x142108181: mov r11, rdx
    r11 = v15265;

    // 0x142108184: xor r11, r10
    r11 = v15314;

    // 0x14210818b: mov rcx, r11
    rcx = v15325;

    // 0x142108192: mov rdi, r11
    rdi = v15325;

    // 0x1421081b4: mov r10, rdx
    r10 = v15265;

    // 0x1421081b7: xor r10, r9
    r10 = v15376;

    // 0x1421081be: mov rcx, r10
    rcx = v15387;

    // 0x1421081c5: mov r11, r10
    r11 = v15387;

    // 0x1421081f3: or r9, rcx
    r9 = v15418;

    // 0x142108200: xor rdx, r8
    rdx = v15459;

    // 0x142108207: mov rcx, rdx
    rcx = v15468;

    // 0x14210820e: mov r10, rdx
    r10 = v15468;

    // 0x142108234: or rcx, r9
    rcx = v15452;

    // 0x14210823b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6555;

    // 0x14210826e: mov r10, rdx
    r10 = v15590;

    // 0x142108271: xor r10, r9
    r10 = v15592;

    // 0x142108278: mov rcx, r10
    rcx = v15603;

    // 0x14210827f: mov rdi, r10
    rdi = v15603;

    // 0x1421082a0: mov r9, rdx
    r9 = v15590;

    // 0x1421082a3: xor r9, rax
    r9 = v15653;

    // 0x1421082aa: mov rcx, r9
    rcx = v15664;

    // 0x1421082b1: mov r8, r9
    r8 = v15664;

    // 0x1421082cf: mov r10, rdx
    r10 = v15590;

    // 0x1421082d2: xor r10, r9
    r10 = v15711;

    // 0x1421082d9: mov rcx, r10
    rcx = v15722;

    // 0x1421082e0: mov rax, r10
    rax = v15722;

    // 0x14210830b: xor rdx, r8
    rdx = v15778;

    // 0x142108312: mov rcx, rdx
    rcx = v15787;

    // 0x142108319: mov r9, rdx
    r9 = v15787;

    // 0x142108330: or rcx, r11
    rcx = v15753;

    // 0x14210834c: or rax, rcx
    rax = v15825;

    // 0x142108366: mov r9, qword ptr [rbp - 0x60]
    r9 = v8888;

    // 0x14210836a: mov r8, r9
    r8 = v15893;

    // 0x14210836d: xor r8, rdi
    r8 = v15891;

    // 0x142108374: mov rcx, r8
    rcx = v15904;

    // 0x14210837b: mov rax, r8
    rax = v15904;

    // 0x142108398: mov rdi, r9
    rdi = v15893;

    // 0x14210839b: mov r10, r9
    r10 = v15893;

    // 0x14210839e: xor rdi, rdx
    rdi = v15952;

    // 0x1421083a5: mov rcx, rdi
    rcx = v15965;

    // 0x1421083ac: mov r8, rdi
    r8 = v15965;

    // 0x1421083d7: xor r9, r8
    r9 = v16021;

    // 0x1421083de: mov rcx, r9
    rcx = v16030;

    // 0x1421083e5: mov rdi, r9
    rdi = v16030;

    // 0x142108403: mov r9, r10
    r9 = v15956;

    // 0x142108406: xor r9, r8
    r9 = v16077;

    // 0x14210840d: mov rcx, r9
    rcx = v16088;

    // 0x142108414: mov r10, r9
    r10 = v16088;

    // 0x14210842b: or rcx, rdx
    rcx = v16014;

    // 0x142108447: or rax, rcx
    rax = v16126;

    // 0x14210846a: mov r13, qword ptr [rbp - 0x90]
    r13 = v2831;

    // 0x142108488: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5251;

    // 0x142108492: mov rax, r14
    rax = v14818;

    // 0x142108497: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v8521;

    // 0x1421084a0: mov rax, qword ptr [rbp - 0x2c8]
    rax = v8436;

    // 0x1421084ac: mov rdx, qword ptr [rbp - 0x270]
    rdx = v11615;

    // 0x1421084b9: mov rcx, qword ptr [rbp - 0x288]
    rcx = v11521;

    // 0x1421084d6: mov r10, rax
    r10 = v16338;

    // 0x1421084d9: mov r14, rax
    r14 = v16338;

    // 0x1421084ff: mov rax, r10
    rax = v16360;

    // 0x142108509: add rdx, r11
    rdx = v16366;

    // 0x14210850c: mov r11, r14
    r11 = v16347;

    // 0x142108517: add r9, rdx
    r9 = v16390;

    // 0x14210851a: mov rax, qword ptr [rbp - 0x18]
    rax = v13876;

    // 0x14210851e: or eax, r13d
    rax = t184;

    // 0x142108540: mov rax, r10
    rax = v16360;

    // 0x142108546: mov rdi, rax
    rdi = v16454;

    // 0x142108549: add rdx, r14
    rdx = v16446;

    // 0x142108550: add r11, rdx
    r11 = v16461;

    // 0x142108556: sbb r11, r15
    r11 = v16473;

    // 0x142108559: mov r10, rdi
    r10 = v16481;

    // 0x14210855c: mov rdx, qword ptr [rbp - 0x348]
    rdx = v2927;

    // 0x142108563: add r10, rdx
    r10 = v16497;

    // 0x142108566: mov rcx, r11
    rcx = v16489;

    // 0x142108569: mov r14, qword ptr [rbp - 0x350]
    r14 = v2818;

    // 0x142108573: mov eax, dword ptr [rbp - 0x218]
    rax = t185;

    // 0x142108579: and al, byte ptr [rbp - 1]
    rax = t186;

    // 0x14210857c: and al, byte ptr [rbp - 2]
    rax = t187;

    // 0x14210857f: movzx eax, al
    rax = t188;

    // 0x142108582: or eax, r13d
    rax = t189;

    // 0x142108585: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12005;

    // 0x14210858b: mov r13d, dword ptr [rbp - 0x214]
    r13 = t190;

    // 0x142108595: mov r12, qword ptr [rbp - 0x10]
    r12 = v14288;

    // 0x142108599: and r12d, ebx
    r12 = t191;

    // 0x1421085ac: mov rax, rdx
    rax = v16499;

    // 0x1421085c0: add rdx, rsi
    rdx = v16597;

    // 0x1421085c3: mov rsi, r14
    rsi = v16511;

    // 0x1421085ca: add rsi, rdx
    rsi = v16608;

    // 0x1421085cd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16426;

    // 0x1421085d9: add rax, rdi
    rax = v16481;

    // 0x1421085df: sub rax, r10
    rax = v16640;

    // 0x1421085e2: sbb rsi, rcx
    rsi = v16648;

    // 0x1421085f0: or rdx, rsi
    rdx = v16683;

    // 0x1421085f3: add r10, r8
    r10 = v16329;

    // 0x1421085f6: adc rcx, r15
    rcx = v16315;

    // 0x1421085f9: add r10, qword ptr [rbp - 0x38]
    r10 = v16699;

    // 0x1421085fd: adc rcx, r9
    rcx = v16707;

    // 0x142108600: add r10, rax
    r10 = v16715;

    // 0x142108607: adc rcx, rdx
    rcx = v16723;

    // 0x142108618: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2990;

    // 0x14210861f: imul rax, rdx
    rax = t192;

    // 0x14210862d: add rcx, rax
    rcx = t193;

    // 0x142108630: mov rax, qword ptr [rbp - 0x1e8]
    rax = v2977;

    // 0x142108637: sub rax, rdx
    rax = t194;

    // 0x14210863a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v14936;

    // 0x142108645: add rax, rdx
    rax = v16771;

    // 0x142108654: add rcx, rdx
    rcx = v16771;

    // 0x142108657: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13156;

    // 0x14210865b: mov rax, rdx
    rax = v16834;

    // 0x14210865e: sub rax, rcx
    rax = t195;

    // 0x142108674: sub rsi, rcx
    rsi = t195;

    // 0x142108677: add rcx, rax
    rcx = v16826;

    // 0x14210867a: sub rsi, rax
    rsi = v16856;

    // 0x142108682: add rsi, rcx
    rsi = v16864;

    // 0x142108689: mov r14, qword ptr [rbp - 0x2b0]
    r14 = v9510;

    // 0x1421086c5: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3029;

    // 0x1421086cc: mov r9, qword ptr [rbp - 0x280]
    r9 = v12360;

    // 0x1421086d3: sub rdi, r9
    rdi = v16970;

    // 0x1421086e8: mov rsi, r14
    rsi = v16984;

    // 0x1421086eb: xor rsi, rax
    rsi = v16991;

    // 0x1421086f2: mov rcx, rsi
    rcx = v17002;

    // 0x1421086f9: mov rdx, rsi
    rdx = v17002;

    // 0x142108703: mov rcx, rdi
    rcx = v16974;

    // 0x14210870a: add rcx, r9
    rcx = v16972;

    // 0x142108725: mov rdi, r14
    rdi = v16984;

    // 0x142108728: xor rdi, rsi
    rdi = v17067;

    // 0x14210872f: mov rcx, rdi
    rcx = v17078;

    // 0x142108736: mov rax, rdi
    rax = v17078;

    // 0x142108754: mov r8, r14
    r8 = v16984;

    // 0x142108757: xor r8, rdi
    r8 = v17125;

    // 0x14210875e: mov rcx, r8
    rcx = v17136;

    // 0x142108765: mov rsi, r8
    rsi = v17136;

    // 0x142108790: xor r14, rdx
    r14 = v17192;

    // 0x142108797: mov rcx, r14
    rcx = v17201;

    // 0x14210879e: mov rdi, r14
    rdi = v17201;

    // 0x1421087b5: or rcx, r9
    rcx = v17167;

    // 0x1421087cf: or rax, rcx
    rax = v17239;

    // 0x1421087d5: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v10461;

    // 0x1421087e5: mov rdx, qword ptr [rbp - 0x298]
    rdx = v10648;

    // 0x1421087f4: mov rdx, rcx
    rdx = v17315;

    // 0x1421087f7: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v9175;

    // 0x14210880d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9324;

    // 0x142108842: mov rdi, rcx
    rdi = v17403;

    // 0x142108845: mov r11, rcx
    r11 = v17403;

    // 0x142108848: xor rdi, rdx
    rdi = v17412;

    // 0x14210884f: mov rcx, rdi
    rcx = v17425;

    // 0x142108856: mov rsi, rdi
    rsi = v17425;

    // 0x142108871: mov r8, r11
    r8 = v17416;

    // 0x142108874: xor r8, rdi
    r8 = v17465;

    // 0x14210887b: mov rcx, r8
    rcx = v17476;

    // 0x142108882: mov rdx, r8
    rdx = v17476;

    // 0x1421088a0: mov r9, r11
    r9 = v17416;

    // 0x1421088a3: xor r9, r8
    r9 = v17523;

    // 0x1421088aa: mov rcx, r9
    rcx = v17534;

    // 0x1421088b1: mov rdi, r9
    rdi = v17534;

    // 0x1421088dc: xor r11, rsi
    r11 = v17590;

    // 0x1421088e3: mov rcx, r11
    rcx = v17599;

    // 0x1421088ea: mov r8, r11
    r8 = v17599;

    // 0x142108901: or rcx, r10
    rcx = v17565;

    // 0x14210891b: or rdx, rcx
    rdx = v17637;

    // 0x142108940: mov rbx, qword ptr [rbp - 0x320]
    rbx = v6426;

    // 0x142108953: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6555;

    // 0x14210897d: mov r8, rbx
    r8 = v17795;

    // 0x142108980: xor r8, rdi
    r8 = v17802;

    // 0x142108987: mov rcx, r8
    rcx = v17813;

    // 0x14210898e: mov rsi, r8
    rsi = v17813;

    // 0x1421089a2: mov r10, rbx
    r10 = v17795;

    // 0x1421089a5: xor r10, r9
    r10 = v17842;

    // 0x1421089ac: mov rcx, r10
    rcx = v17853;

    // 0x1421089b3: mov r11, r10
    r11 = v17853;

    // 0x1421089e5: mov r9, rbx
    r9 = v17795;

    // 0x1421089e8: xor r9, rdi
    r9 = v17920;

    // 0x1421089ef: mov rcx, r9
    rcx = v17931;

    // 0x1421089f6: mov r10, r9
    r10 = v17931;

    // 0x142108a17: or rdi, r8
    rdi = v17913;

    // 0x142108a24: xor rbx, r8
    rbx = v17994;

    // 0x142108a2b: mov rcx, rbx
    rcx = v18003;

    // 0x142108a32: mov r9, rbx
    r9 = v18003;

    // 0x142108a57: or rcx, rdi
    rcx = v17987;

    // 0x142108a5d: mov r11, qword ptr [rbp - 0x340]
    r11 = v6053;

    // 0x142108a97: mov r8, r11
    r8 = v18146;

    // 0x142108a9a: xor r8, rdi
    r8 = v18153;

    // 0x142108aa1: mov rcx, r8
    rcx = v18164;

    // 0x142108aa8: mov rsi, r8
    rsi = v18164;

    // 0x142108ac3: mov r8, r11
    r8 = v18146;

    // 0x142108ac6: xor r8, rdi
    r8 = v18204;

    // 0x142108acd: mov rcx, r8
    rcx = v18215;

    // 0x142108ad4: mov r9, r8
    r9 = v18215;

    // 0x142108aff: mov r9, r11
    r9 = v18146;

    // 0x142108b02: xor r9, r8
    r9 = v18271;

    // 0x142108b09: mov rcx, r9
    rcx = v18282;

    // 0x142108b10: mov r10, r9
    r10 = v18282;

    // 0x142108b3b: xor r11, r9
    r11 = v18338;

    // 0x142108b42: mov rcx, r11
    rcx = v18347;

    // 0x142108b49: mov r10, r11
    r10 = v18347;

    // 0x142108b53: or r8, rdi
    r8 = v18264;

    // 0x142108b72: or rcx, r8
    rcx = v18376;

    // 0x142108ba1: mov r10, rsi
    r10 = v18473;

    // 0x142108ba4: xor r10, r9
    r10 = v18475;

    // 0x142108bab: mov rcx, r10
    rcx = v18486;

    // 0x142108bb2: mov r8, r10
    r8 = v18486;

    // 0x142108bc6: mov rbx, rsi
    rbx = v18473;

    // 0x142108bc9: xor rbx, r11
    rbx = v18515;

    // 0x142108bd0: mov rcx, rbx
    rcx = v18526;

    // 0x142108bd7: mov rdi, rbx
    rdi = v18526;

    // 0x142108c09: mov r10, rsi
    r10 = v18473;

    // 0x142108c0c: xor r10, r8
    r10 = v18593;

    // 0x142108c13: mov rcx, r10
    rcx = v18604;

    // 0x142108c1a: mov r11, r10
    r11 = v18604;

    // 0x142108c3b: or r8, r9
    r8 = v18586;

    // 0x142108c48: xor rsi, r9
    rsi = v18667;

    // 0x142108c4f: mov rcx, rsi
    rcx = v18676;

    // 0x142108c56: mov r10, rsi
    r10 = v18676;

    // 0x142108c7e: or rcx, r8
    rcx = v18660;

    // 0x142108c84: mov rbx, rax
    rbx = v18760;

    // 0x142108c8e: mov rax, qword ptr [rbp - 0x330]
    rax = v7324;

    // 0x142108c9e: mov rcx, qword ptr [rbp - 0x328]
    rcx = v7535;

    // 0x142108cb9: mov r8, rax
    r8 = v18815;

    // 0x142108cbc: xor r8, rdi
    r8 = v18817;

    // 0x142108cc3: mov rcx, r8
    rcx = v18828;

    // 0x142108cca: mov rsi, r8
    rsi = v18828;

    // 0x142108cde: mov r10, rax
    r10 = v18815;

    // 0x142108ce1: xor r10, r9
    r10 = v18857;

    // 0x142108ce8: mov rcx, r10
    rcx = v18868;

    // 0x142108cef: mov r11, r10
    r11 = v18868;

    // 0x142108d21: mov r9, rax
    r9 = v18815;

    // 0x142108d24: xor r9, rdi
    r9 = v18935;

    // 0x142108d2b: mov rcx, r9
    rcx = v18946;

    // 0x142108d32: mov r10, r9
    r10 = v18946;

    // 0x142108d53: or rdi, r8
    rdi = v18928;

    // 0x142108d60: xor rax, r8
    rax = v19009;

    // 0x142108d67: mov rcx, rax
    rcx = v19018;

    // 0x142108d6e: mov r9, rax
    r9 = v19018;

    // 0x142108d75: shr r9, cl
    r9 = v19033;

    // 0x142108d96: or rax, rdi
    rax = v19002;

    // 0x142108d9c: mov r11, rcx
    r11 = v19102;

    // 0x142108db0: mov r10, qword ptr [rbp - 0x358]
    r10 = v5736;

    // 0x142108db7: mov rax, r10
    rax = v19119;

    // 0x142108dba: xor rax, rsi
    rax = v19117;

    // 0x142108dc1: mov rcx, rax
    rcx = v19130;

    // 0x142108dc8: mov rdx, rax
    rdx = v19130;

    // 0x142108ddf: mov r8, r10
    r8 = v19119;

    // 0x142108de2: xor r8, rax
    r8 = v19166;

    // 0x142108de9: mov rcx, r8
    rcx = v19177;

    // 0x142108df0: mov rdi, r8
    rdi = v19177;

    // 0x142108e12: mov r8, r10
    r8 = v19119;

    // 0x142108e15: xor r8, rsi
    r8 = v19228;

    // 0x142108e1c: mov rcx, r8
    rcx = v19239;

    // 0x142108e23: mov r9, r8
    r9 = v19239;

    // 0x142108e51: or rsi, rcx
    rsi = v19270;

    // 0x142108e5e: mov r9, r10
    r9 = v19119;

    // 0x142108e61: xor r9, rdi
    r9 = v19311;

    // 0x142108e68: mov rcx, r9
    rcx = v19322;

    // 0x142108e6f: mov r8, r9
    r8 = v19322;

    // 0x142108e9a: or rcx, rsi
    rcx = v19304;

    // 0x142108ea1: mov r14, rdi
    r14 = v19408;

    // 0x142108ea8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10065;

    // 0x142108eb8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10220;

    // 0x142108ed6: mov r9, rsi
    r9 = v19463;

    // 0x142108ed9: xor r9, rdi
    r9 = v19465;

    // 0x142108ee0: mov rcx, r9
    rcx = v19476;

    // 0x142108ee7: mov r8, r9
    r8 = v19476;

    // 0x142108f02: mov r10, rsi
    r10 = v19463;

    // 0x142108f05: xor r10, r9
    r10 = v19516;

    // 0x142108f0c: mov rcx, r10
    rcx = v19527;

    // 0x142108f13: mov rdi, r10
    rdi = v19527;

    // 0x142108f31: mov r11, rsi
    r11 = v19463;

    // 0x142108f34: xor r11, r10
    r11 = v19574;

    // 0x142108f3b: mov rcx, r11
    rcx = v19585;

    // 0x142108f42: mov r9, r11
    r9 = v19585;

    // 0x142108f6d: xor rsi, r8
    rsi = v19641;

    // 0x142108f74: mov rcx, rsi
    rcx = v19650;

    // 0x142108f7b: mov r10, rsi
    r10 = v19650;

    // 0x142108f92: or rcx, rbx
    rcx = v19616;

    // 0x142108fb4: or rsi, rcx
    rsi = v19688;

    // 0x142108fb7: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3068;

    // 0x142108fbe: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v12486;

    // 0x142108fc5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3055;

    // 0x142108fd4: mov r14, rdi
    r14 = v19762;

    // 0x142108fde: mov rcx, qword ptr [rbp - 0x310]
    rcx = v10801;

    // 0x142108fee: mov rsi, qword ptr [rbp - 0x308]
    rsi = v10949;

    // 0x14210900c: mov r9, rsi
    r9 = v19817;

    // 0x14210900f: xor r9, r8
    r9 = v19819;

    // 0x142109016: mov rcx, r9
    rcx = v19830;

    // 0x14210901d: mov rdi, r9
    rdi = v19830;

    // 0x142109031: mov r10, qword ptr [rbp - 0x2d8]
    r10 = v12542;

    // 0x142109038: mov r15, qword ptr [rbp - 0x20]
    r15 = v13156;

    // 0x142109051: mov r9, rsi
    r9 = v19817;

    // 0x142109054: xor r9, r8
    r9 = v19887;

    // 0x14210905b: mov rcx, r9
    rcx = v19898;

    // 0x142109062: mov r10, r9
    r10 = v19898;

    // 0x14210908d: mov r10, rsi
    r10 = v19817;

    // 0x142109090: xor r10, r9
    r10 = v19954;

    // 0x142109097: mov rcx, r10
    rcx = v19965;

    // 0x14210909e: mov r11, r10
    r11 = v19965;

    // 0x1421090c9: xor rsi, r10
    rsi = v20021;

    // 0x1421090d0: mov rcx, rsi
    rcx = v20030;

    // 0x1421090d7: mov r11, rsi
    r11 = v20030;

    // 0x1421090e1: or r9, r8
    r9 = v19947;

    // 0x142109108: or rcx, r9
    rcx = v20059;

    // 0x142109120: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11102;

    // 0x142109130: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11252;

    // 0x14210914c: mov r8, rdx
    r8 = v20190;

    // 0x14210914f: xor r8, rdi
    r8 = v20192;

    // 0x142109156: mov rcx, r8
    rcx = v20203;

    // 0x14210915d: mov rsi, r8
    rsi = v20203;

    // 0x142109174: mov r10, rdx
    r10 = v20190;

    // 0x142109177: xor r10, r9
    r10 = v20239;

    // 0x14210917e: mov rcx, r10
    rcx = v20250;

    // 0x142109185: mov r8, r10
    r8 = v20250;

    // 0x1421091a7: mov r9, rdx
    r9 = v20190;

    // 0x1421091aa: xor r9, rdi
    r9 = v20301;

    // 0x1421091b1: mov rcx, r9
    rcx = v20312;

    // 0x1421091b8: mov r10, r9
    r10 = v20312;

    // 0x1421091e6: or rdi, rcx
    rdi = v20343;

    // 0x1421091f3: xor rdx, r8
    rdx = v20384;

    // 0x1421091fa: mov rcx, rdx
    rcx = v20393;

    // 0x142109201: mov r9, rdx
    r9 = v20393;

    // 0x142109224: or rcx, rdi
    rcx = v20377;

    // 0x142109227: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12573;

    // 0x142109244: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v3809;

    // 0x14210924b: mov rdi, r11
    rdi = v20489;

    // 0x14210924e: xor rdi, rdx
    rdi = v20487;

    // 0x142109255: mov rcx, rdi
    rcx = v20500;

    // 0x14210925c: mov rsi, rdi
    rsi = v20500;

    // 0x142109263: shr rsi, cl
    rsi = v20515;

    // 0x142109270: mov r8, qword ptr [rbp - 0x2f0]
    r8 = v12711;

    // 0x142109277: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v12781;

    // 0x142109293: mov r8, r11
    r8 = v20489;

    // 0x142109296: xor r8, rdi
    r8 = v20557;

    // 0x14210929d: mov rcx, r8
    rcx = v20568;

    // 0x1421092a4: mov rdx, r8
    rdx = v20568;

    // 0x1421092c2: mov r9, r11
    r9 = v20489;

    // 0x1421092c5: xor r9, r8
    r9 = v20615;

    // 0x1421092cc: mov rcx, r9
    rcx = v20626;

    // 0x1421092d3: mov rdi, r9
    rdi = v20626;

    // 0x1421092fe: mov r9, r11
    r9 = v20489;

    // 0x142109301: xor r9, rsi
    r9 = v20682;

    // 0x142109308: mov rcx, r9
    rcx = v20693;

    // 0x14210930f: mov r8, r9
    r8 = v20693;

    // 0x142109326: or rcx, r10
    rcx = v20657;

    // 0x142109347: or rdx, rcx
    rdx = v20731;

    // 0x142109383: mov r10, rsi
    r10 = v20846;

    // 0x142109386: xor r10, r9
    r10 = v20848;

    // 0x14210938d: mov rcx, r10
    rcx = v20859;

    // 0x142109394: mov r8, r10
    r8 = v20859;

    // 0x1421093b1: mov r10, rsi
    r10 = v20846;

    // 0x1421093b4: xor r10, r9
    r10 = v20906;

    // 0x1421093bb: mov rcx, r10
    rcx = v20917;

    // 0x1421093c2: mov rdi, r10
    rdi = v20917;

    // 0x1421093e3: mov r8, rsi
    r8 = v20846;

    // 0x1421093e6: xor r8, rax
    r8 = v19166;

    // 0x1421093ed: mov rcx, r8
    rcx = v20982;

    // 0x1421093f4: mov r10, r8
    r10 = v20982;

    // 0x142109415: or rax, r9
    rax = v20966;

    // 0x142109422: xor rsi, r8
    rsi = v21045;

    // 0x142109429: mov rcx, rsi
    rcx = v21054;

    // 0x142109430: mov r9, rsi
    r9 = v21054;

    // 0x142109453: or rcx, rax
    rcx = v21038;

    // 0x142109461: mov rax, qword ptr [rbp - 0x368]
    rax = v7707;

    // 0x142109471: mov rcx, qword ptr [rbp - 0x360]
    rcx = v7842;

    // 0x14210947f: mov rcx, rax
    rcx = v21170;

    // 0x142109494: mov r9, rsi
    r9 = v21188;

    // 0x142109497: xor r9, r8
    r9 = v21190;

    // 0x14210949e: mov rcx, r9
    rcx = v21201;

    // 0x1421094a5: mov rdi, r9
    rdi = v21201;

    // 0x1421094c2: mov r8, rsi
    r8 = v21188;

    // 0x1421094c5: xor r8, rdx
    r8 = v21248;

    // 0x1421094cc: mov rcx, r8
    rcx = v21259;

    // 0x1421094d3: mov r9, r8
    r9 = v21259;

    // 0x1421094fe: mov r9, rsi
    r9 = v21188;

    // 0x142109501: xor r9, r8
    r9 = v21315;

    // 0x142109508: mov rcx, r9
    rcx = v21326;

    // 0x14210950f: mov r10, r9
    r10 = v21326;

    // 0x14210953a: xor rsi, r9
    rsi = v21382;

    // 0x142109541: mov rcx, rsi
    rcx = v21391;

    // 0x142109548: mov r10, rsi
    r10 = v21391;

    // 0x142109552: or r8, rdx
    r8 = v21308;

    // 0x14210956e: or rcx, r8
    rcx = v21420;

    // 0x142109574: mov r10, rdx
    r10 = v21468;

    // 0x1421095a8: mov r9, rsi
    r9 = v21523;

    // 0x1421095ab: xor r9, rdi
    r9 = v21525;

    // 0x1421095b2: mov rcx, r9
    rcx = v21536;

    // 0x1421095b9: mov r8, r9
    r8 = v21536;

    // 0x1421095d2: mov rdi, rsi
    rdi = v21523;

    // 0x1421095df: xor rdi, r9
    rdi = v21594;

    // 0x1421095e6: mov rcx, rdi
    rcx = v21603;

    // 0x1421095ed: mov rax, rdi
    rax = v21603;

    // 0x142109618: mov r9, rsi
    r9 = v21523;

    // 0x14210961b: xor r9, r8
    r9 = v21659;

    // 0x142109622: mov rcx, r9
    rcx = v21670;

    // 0x142109629: mov r10, r9
    r10 = v21670;

    // 0x142109654: xor rsi, r9
    rsi = v21726;

    // 0x14210965b: mov rcx, rsi
    rcx = v21735;

    // 0x142109662: mov r10, rsi
    r10 = v21735;

    // 0x142109669: shr r10, cl
    r10 = v21750;

    // 0x14210966c: or r8, rdi
    r8 = v21652;

    // 0x142109688: or rax, r8
    rax = v21764;

    // 0x14210968e: mov r10, rcx
    r10 = v21812;

    // 0x142109698: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8012;

    // 0x1421096a8: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8145;

    // 0x1421096c3: mov r9, rsi
    r9 = v21867;

    // 0x1421096c6: xor r9, r8
    r9 = v21869;

    // 0x1421096cd: mov rcx, r9
    rcx = v21880;

    // 0x1421096d4: mov rdi, r9
    rdi = v21880;

    // 0x1421096f7: mov r9, rsi
    r9 = v21867;

    // 0x1421096fa: xor r9, rdx
    r9 = v21936;

    // 0x142109701: mov rcx, r9
    rcx = v21947;

    // 0x142109708: mov r8, r9
    r8 = v21947;

    // 0x142109726: mov r10, rsi
    r10 = v21867;

    // 0x142109729: xor r10, r9
    r10 = v21994;

    // 0x142109730: mov rcx, r10
    rcx = v22005;

    // 0x142109737: mov rdx, r10
    rdx = v22005;

    // 0x142109762: xor rsi, r8
    rsi = v22061;

    // 0x142109769: mov rcx, rsi
    rcx = v22070;

    // 0x142109770: mov r9, rsi
    r9 = v22070;

    // 0x142109787: or rcx, r11
    rcx = v22036;

    // 0x1421097a1: or rdx, rcx
    rdx = v22108;

    // 0x1421097e0: mov rsi, rax
    rsi = v22220;

    // 0x1421097e3: xor rsi, r8
    rsi = v22222;

    // 0x1421097ea: mov rcx, rsi
    rcx = v22233;

    // 0x1421097f1: mov rdi, rsi
    rdi = v22233;

    // 0x142109808: mov r10, rax
    r10 = v22220;

    // 0x14210980b: xor r10, r9
    r10 = v22269;

    // 0x142109812: mov rcx, r10
    rcx = v22280;

    // 0x142109819: mov rsi, r10
    rsi = v22280;

    // 0x14210983b: mov r9, rax
    r9 = v22220;

    // 0x14210983e: xor r9, r8
    r9 = v22331;

    // 0x142109845: mov rcx, r9
    rcx = v22342;

    // 0x14210984c: mov r10, r9
    r10 = v22342;

    // 0x14210987a: or rdi, rcx
    rdi = v22373;

    // 0x142109887: xor rax, r8
    rax = v22414;

    // 0x14210988e: mov rcx, rax
    rcx = v22423;

    // 0x142109895: mov r9, rax
    r9 = v22423;

    // 0x1421098b6: or rax, rdi
    rax = v22407;

    // 0x1421098c0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v13290;

    // 0x1421098c7: lea rax, [rcx + rax]
    rax = v22486;

    // 0x1421098cb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13313;

    // 0x1421098d2: mov rax, qword ptr [rcx + rax]
    rax = v19745;

    // 0x1421098f0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11678;

    // 0x142109914: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13995;

    // 0x14210991b: mov rdx, rsi
    rdx = v22555;

    // 0x14210991e: or rdx, qword ptr [rbp - 0xc0]
    rdx = v13820;

    // 0x142109928: lea r9, [rdi + r15]
    r9 = v22566;

    // 0x142109930: add rdi, qword ptr [rbp - 0x378]
    rdi = v22566;

    // 0x142109937: mov r10, qword ptr [rbp - 0x90]
    r10 = v2831;

    // 0x142109949: or rbx, qword ptr [rbp - 0x238]
    rbx = v2859;

    // 0x142109950: mov r8, qword ptr [rbp - 0x28]
    r8 = v14163;

    // 0x142109954: or rbx, r8
    rbx = v22603;

    // 0x142109957: or rbx, rsi
    rbx = v22612;

    // 0x14210995a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v14784;

    // 0x142109961: or rbx, rsi
    rbx = v22619;

    // 0x142109964: mov rdx, r8
    rdx = v22610;

    // 0x142109979: sub r14, r13
    r14 = t196;

    // 0x14210997c: mov r11, r13
    r11 = v19745;

    // 0x14210997f: add r14, rax
    r14 = t197;

    // 0x142109986: or rsi, r8
    rsi = v22610;

    // 0x142109989: sub rdi, r9
    rdi = v22580;

    // 0x142109990: add r12, rcx
    r12 = v22530;

    // 0x142109993: add r12, r9
    r12 = v22688;

    // 0x142109996: add r12, rdi
    r12 = v22696;

    // 0x1421099a3: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3042;

    // 0x1421099aa: imul rcx, rdi
    rcx = t198;

    // 0x1421099b8: add rsi, rcx
    rsi = t199;

    // 0x1421099bf: add rsi, rdi
    rsi = v22714;

    // 0x1421099e6: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v2893;

    // 0x1421099f1: sub r8, rsi
    r8 = t200;

    // 0x1421099f4: add rdi, r8
    rdi = t201;

    // 0x1421099fc: sub rcx, rsi
    rcx = t202;

    // 0x1421099ff: add rsi, rdi
    rsi = v22734;

    // 0x142109a02: sub rcx, rdi
    rcx = v22789;

    // 0x142109a0f: add r13, rcx
    r13 = t203;

    // 0x142109a17: add r13, rsi
    r13 = v22797;

    // 0x142109a1a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3055;

    // 0x142109a21: sub rcx, rax
    rcx = t204;

    // 0x142109a24: imul rbx, rcx
    rbx = v22837;

    // 0x142109a28: add rbx, rax
    rbx = t205;

    // 0x142109a39: add rax, r11
    rax = v22655;

    // 0x142109a3c: add r14, rax
    r14 = v22863;

    // 0x142109a68: mov rsi, rax
    rsi = v22919;

    // 0x142109a6b: xor rsi, rdx
    rsi = v22921;

    // 0x142109a72: mov rcx, rsi
    rcx = v22932;

    // 0x142109a79: mov r10, rsi
    r10 = v22932;

    // 0x142109a8d: or r15, qword ptr [rbp - 0x100]
    r15 = 0xfffffffffffffff;

    // 0x142109aa5: mov rdi, rax
    rdi = v22919;

    // 0x142109aa8: xor rdi, rdx
    rdi = v22981;

    // 0x142109aaf: mov rcx, rdi
    rcx = v22992;

    // 0x142109ab6: mov rsi, rdi
    rsi = v22992;

    // 0x142109ad4: mov r8, rax
    r8 = v22919;

    // 0x142109ad7: xor r8, r9
    r8 = v23039;

    // 0x142109ade: mov rcx, r8
    rcx = v23050;

    // 0x142109ae5: mov rdx, r8
    rdx = v23050;

    // 0x142109b10: xor rax, rsi
    rax = v23106;

    // 0x142109b17: mov rcx, rax
    rcx = v23115;

    // 0x142109b1e: mov r8, rax
    r8 = v23115;

    // 0x142109b35: or rcx, rdi
    rcx = v23081;

    // 0x142109b4f: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3081;

    // 0x142109b56: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13156;

    // 0x142109b5a: sub rdx, rsi
    rdx = v23187;

    // 0x142109b65: add rdx, rsi
    rdx = v23189;

    // 0x142109b79: mov rdx, r15
    rdx = v22963;

    // 0x142109b86: or rax, rcx
    rax = v23153;

    // 0x142109b89: sete al
    rax = 0x1;

    // 0x142109b8c: movabs rsi, 0x46da9959adb5a333
    rsi = 0x46da9959adb5a333;

    // 0x142109b96: mov r10, qword ptr [rbp - 0x168]
    r10 = v17333;

    // 0x142109b9d: mov rdi, r10
    rdi = v23255;

    // 0x142109ba0: xor rdi, rsi
    rdi = v23253;

    // 0x142109ba7: mov rcx, rdi
    rcx = v23266;

    // 0x142109bae: mov rdx, rdi
    rdx = v23266;

    // 0x142109bbb: movabs r8, 0x888d58e8975c6455
    r8 = 0x888d58e8975c6455;

    // 0x142109bc5: mov r9, r10
    r9 = v23255;

    // 0x142109bc8: xor r9, r8
    r9 = v23302;

    // 0x142109bcb: imul r9, r8
    r9 = 0xb9069c48a6a8439;

    // 0x142109bcf: mov rcx, r9
    rcx = v23313;

    // 0x142109bd2: shr rcx, 0x3c
    rcx = 0x0;

    // 0x142109bd6: mov rdi, r9
    rdi = v23313;

    // 0x142109bdd: shr rdi, cl
    rdi = v23328;

    // 0x142109be0: imul rdx, rsi
    rdx = 0xea5213cc9482f9c;

    // 0x142109be7: imul rdi, r8
    rdi = 0xb51d3edaef33d901;

    // 0x14043db8a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14043db8f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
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
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x14043db99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007966e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0xa8;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x66;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0x66;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007967f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x39;
    *(uint8_t*)0x7fff001fefde = 0xe8;
    *(uint8_t*)0x7fff001fefdd = 0xf4;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xbf;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142105e3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142105e4c: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x1d;
    *(uint8_t*)0x7fff001febf6 = 0xa8;
    *(uint8_t*)0x7fff001febf5 = 0x3f;
    *(uint8_t*)0x7fff001febf4 = 0x8;
    *(uint8_t*)0x7fff001febf3 = 0x66;
    *(uint8_t*)0x7fff001febf2 = 0xaf;
    *(uint8_t*)0x7fff001febf1 = 0x66;
    *(uint64_t*)0x7fff001febf0 = v2792;

    // 0x142105e58: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t290;
    *(uint8_t*)0x7fff001fec5e = t291;
    *(uint8_t*)0x7fff001fec5d = t292;
    *(uint8_t*)0x7fff001fec5c = t293;
    *(uint8_t*)0x7fff001fec5b = t294;
    *(uint8_t*)0x7fff001fec5a = t295;
    *(uint8_t*)0x7fff001fec59 = t296;
    *(uint64_t*)0x7fff001fec58 = v2805;

    // 0x142105e64: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v2818;

    // 0x142105e8c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7f62b766d469784f;

    // 0x142105e93: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v2859;

    // 0x142105ea6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7f62b766d4697850;

    // 0x142105edd: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v2927;

    // 0x142105f01: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v2962;

    // 0x142105f0d: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t297;
    *(uint8_t*)0x7fff001fec4e = t298;
    *(uint8_t*)0x7fff001fec4d = t299;
    *(uint8_t*)0x7fff001fec4c = t300;
    *(uint8_t*)0x7fff001fec4b = t301;
    *(uint8_t*)0x7fff001fec4a = t302;
    *(uint8_t*)0x7fff001fec49 = t303;
    *(uint64_t*)0x7fff001fec48 = v2977;

    // 0x142105f19: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t304;
    *(uint8_t*)0x7fff001fecce = t305;
    *(uint8_t*)0x7fff001feccd = t306;
    *(uint8_t*)0x7fff001feccc = t307;
    *(uint8_t*)0x7fff001feccb = t308;
    *(uint8_t*)0x7fff001fecca = t309;
    *(uint8_t*)0x7fff001fecc9 = t310;
    *(uint64_t*)0x7fff001fecc8 = v2990;

    // 0x142105f28: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t311;
    *(uint8_t*)0x7fff001fed7e = t312;
    *(uint8_t*)0x7fff001fed7d = t313;
    *(uint8_t*)0x7fff001fed7c = t314;
    *(uint8_t*)0x7fff001fed7b = t315;
    *(uint8_t*)0x7fff001fed7a = t316;
    *(uint8_t*)0x7fff001fed79 = t317;
    *(uint64_t*)0x7fff001fed78 = v3003;

    // 0x142105f37: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x40;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x3d;
    *(uint64_t*)0x7fff001febe8 = v3016;

    // 0x142105f46: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t318;
    *(uint8_t*)0x7fff001fec46 = t319;
    *(uint8_t*)0x7fff001fec45 = t320;
    *(uint8_t*)0x7fff001fec44 = t321;
    *(uint8_t*)0x7fff001fec43 = t322;
    *(uint8_t*)0x7fff001fec42 = t323;
    *(uint8_t*)0x7fff001fec41 = t324;
    *(uint64_t*)0x7fff001fec40 = v3029;

    // 0x142105f55: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t325;
    *(uint8_t*)0x7fff001fec56 = t326;
    *(uint8_t*)0x7fff001fec55 = t327;
    *(uint8_t*)0x7fff001fec54 = t328;
    *(uint8_t*)0x7fff001fec53 = t329;
    *(uint8_t*)0x7fff001fec52 = t330;
    *(uint8_t*)0x7fff001fec51 = t331;
    *(uint64_t*)0x7fff001fec50 = v3042;

    // 0x142105f64: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t332;
    *(uint8_t*)0x7fff001fedae = t333;
    *(uint8_t*)0x7fff001fedad = t334;
    *(uint8_t*)0x7fff001fedac = t335;
    *(uint8_t*)0x7fff001fedab = t336;
    *(uint8_t*)0x7fff001fedaa = t337;
    *(uint8_t*)0x7fff001feda9 = t338;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x142105f73: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t339;
    *(uint8_t*)0x7fff001fec6e = t340;
    *(uint8_t*)0x7fff001fec6d = t341;
    *(uint8_t*)0x7fff001fec6c = t342;
    *(uint8_t*)0x7fff001fec6b = t343;
    *(uint8_t*)0x7fff001fec6a = t344;
    *(uint8_t*)0x7fff001fec69 = t345;
    *(uint64_t*)0x7fff001fec68 = v3068;

    // 0x142105f82: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t346;
    *(uint8_t*)0x7fff001fec2e = t347;
    *(uint8_t*)0x7fff001fec2d = t348;
    *(uint8_t*)0x7fff001fec2c = t349;
    *(uint8_t*)0x7fff001fec2b = t350;
    *(uint8_t*)0x7fff001fec2a = t351;
    *(uint8_t*)0x7fff001fec29 = t352;
    *(uint64_t*)0x7fff001fec28 = v3081;

    // 0x142105f91: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v3094;

    // 0x142105f9d: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3107;

    // 0x142105fac: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3120;

    // 0x142105fbb: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t360;
    *(uint8_t*)0x7fff001feaa6 = t361;
    *(uint8_t*)0x7fff001feaa5 = t362;
    *(uint8_t*)0x7fff001feaa4 = t363;
    *(uint8_t*)0x7fff001feaa3 = t364;
    *(uint8_t*)0x7fff001feaa2 = t365;
    *(uint8_t*)0x7fff001feaa1 = t366;
    *(uint64_t*)0x7fff001feaa0 = v3133;

    // 0x142105fca: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3146;

    // 0x142105fd9: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3159;

    // 0x142106026: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3227;

    // 0x14210603d: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2907;

    // 0x142106058: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2891;

    // 0x14210605c: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v2893;

    // 0x142106086: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x39;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0xf4;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0x69;
    *(uint8_t*)0x7fff001feda2 = 0x3a;
    *(uint8_t*)0x7fff001feda1 = 0xbf;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x1421060d0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3403;

    // 0x1421060e1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t367;
    *(uint8_t*)0x7fff001fedbe = t368;
    *(uint8_t*)0x7fff001fedbd = t369;
    *(uint8_t*)0x7fff001fedbc = t370;
    *(uint8_t*)0x7fff001fedbb = t371;
    *(uint8_t*)0x7fff001fedba = t372;
    *(uint8_t*)0x7fff001fedb9 = t373;
    *(uint64_t*)0x7fff001fedb8 = v3423;

    // 0x1421060f2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t374;
    *(uint8_t*)0x7fff001fedee = t375;
    *(uint8_t*)0x7fff001feded = t376;
    *(uint8_t*)0x7fff001fedec = t377;
    *(uint8_t*)0x7fff001fedeb = t378;
    *(uint8_t*)0x7fff001fedea = t379;
    *(uint8_t*)0x7fff001fede9 = t380;
    *(uint64_t*)0x7fff001fede8 = v3452;

    // 0x142106123: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106129: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106151: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106163: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210616c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061b8: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3809;

    // 0x1421061ce: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061d8: mov dword ptr [rbp - 0x228], edi
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1421061de: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421061f2: mov dword ptr [rbp - 0x220], edi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x14210621e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106226: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210622e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106245: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x142106294: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062a1: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062b4: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1421062da: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062e9: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421062f0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106307: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x14210634a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4500;

    // 0x142106358: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4527;

    // 0x142106362: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3471;

    // 0x14210636a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4566;

    // 0x142106381: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4604;

    // 0x142106390: mov dword ptr [rbp - 0x188], esi
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142106396: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210639c: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421063d2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4739;

    // 0x1421063e7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4768;

    // 0x1421063f5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106407: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210640c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106422: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1421064a7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421064b0: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5043;

    // 0x1421064c7: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v4966;

    // 0x1421064f3: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v5004;

    // 0x142106506: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210650f: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v5159;

    // 0x142106552: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210655d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5251;

    // 0x142106567: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5264;

    // 0x142106572: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5284;

    // 0x14210658b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5315;

    // 0x1421065a7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v5367;

    // 0x1421065bf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5398;

    // 0x1421065d1: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421065d7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421065fe: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v5517;

    // 0x142106613: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5546;

    // 0x142106624: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210662f: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106638: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106675: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v5736;

    // 0x14210668f: mov dword ptr [rbp - 0x1b8], ecx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x142106695: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210669a: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066ae: mov dword ptr [rbp - 0x1b0], r9d
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1421066db: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066e2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421066ed: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106704: mov dword ptr [rbp - 0x1a8], eax
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x14210672c: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v6053;

    // 0x142106747: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3753;

    // 0x142106752: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3764;

    // 0x14210675f: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142106762: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106768: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210677a: mov dword ptr [rbp - 0xc8], r10d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14210679e: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067a6: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067b1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421067c8: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1421067fb: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6426;

    // 0x14210681f: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210682f: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106842: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v6555;

    // 0x14210686b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210687a: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106881: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106898: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1421068e6: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v6835;

    // 0x1421068ed: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421068f3: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210690b: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v6898;

    // 0x142106938: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106948: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210694d: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106964: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7049;

    // 0x1421069b9: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7144;

    // 0x1421069ca: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v7166;

    // 0x1421069db: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3482;

    // 0x1421069e6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7214;

    // 0x142106a05: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a0f: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7270;

    // 0x142106a16: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a2a: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v7324;

    // 0x142106a31: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2673;

    // 0x142106a5c: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v7395;

    // 0x142106a6b: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v7420;

    // 0x142106a79: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a84: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106a8d: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106aa9: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7535;

    // 0x142106b02: mov qword ptr [rbp - 0x370], r9
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v7640;

    // 0x142106b09: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b0f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b2e: mov qword ptr [rbp - 0x368], r9
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v7707;

    // 0x142106b50: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b56: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b60: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106b7f: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v7842;

    // 0x142106bd9: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106be4: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v7954;

    // 0x142106beb: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c0a: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8012;

    // 0x142106c2c: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c32: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c3c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106c5b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8145;

    // 0x142106ce9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106cf2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8315;

    // 0x142106d03: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v8236;

    // 0x142106d30: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v8296;

    // 0x142106d46: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106d4f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8436;

    // 0x142106d8f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106d9a: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v8521;

    // 0x142106da4: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8534;

    // 0x142106dae: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8552;

    // 0x142106de7: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ded: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e1a: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e21: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e2d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e73: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8888;

    // 0x142106e7b: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142106e81: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106e86: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ea0: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142106ebf: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ec4: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ed2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106ef2: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142106f1e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v9175;

    // 0x142106f4f: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142106f53: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106f59: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106f7a: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v9324;

    // 0x142106f95: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fa7: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fac: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142106fca: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142106fe8: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v9510;

    // 0x142107012: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14210702d: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142107042: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107049: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107068: mov dword ptr [rbp - 0xd0], r14d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142107080: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142107093: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1421070a0: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070b0: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070b5: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421070d4: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142107129: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9993;

    // 0x142107130: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107135: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210715a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10065;

    // 0x14210717b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107181: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210718f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421071bb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10220;

    // 0x142107202: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14210721b: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142107234: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210723d: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10398;

    // 0x142107244: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107268: mov qword ptr [rbp - 0x2a0], r14
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10461;

    // 0x142107280: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142107295: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072a4: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072ae: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421072d4: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10648;

    // 0x14210730a: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10725;

    // 0x142107311: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107317: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107341: mov qword ptr [rbp - 0x310], r15
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v10801;

    // 0x14210735c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107362: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210736f: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210739d: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10949;

    // 0x1421073d8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11028;

    // 0x1421073df: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421073e5: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210740a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11102;

    // 0x14210741b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210742f: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107438: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142107467: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11252;

    // 0x1421074e2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421074eb: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v11409;

    // 0x1421074fc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11283;

    // 0x142107525: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11390;

    // 0x142107535: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210753e: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11521;

    // 0x142107584: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14210758f: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11615;

    // 0x142107599: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11628;

    // 0x1421075cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11678;

    // 0x1421075e0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v11726;

    // 0x142107623: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11790;

    // 0x142107633: mov ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x142107635: and ecx, esi
    *(bytes<0>*)<sym> = t389;

    // 0x142107637: lea r9d, [rdx + 8]
    *(bytes<0>*)<sym> = t390;

    // 0x14210763b: and r9d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x142107648: mov r14d, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x14210764b: and r14d, esi
    *(bytes<0>*)<sym> = t393;

    // 0x142107653: cmp r9d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x142107656: adc r8d, 0
    *(bytes<0>*)<sym> = t395;

    // 0x142107664: and ecx, edx
    *(bytes<0>*)<sym> = t396;

    // 0x14210766d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t397;

    // 0x142107674: movzx ecx, r8b
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x1421076b5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x581e9af8e6133ec4;

    // 0x1421076bb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12005;

    // 0x1421076d9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12031;

    // 0x142107759: cmp rax, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x142107760: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t401;
    *(uint8_t*)0x7fff001fee2f = t401;

    // 0x142107793: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v12157;

    // 0x1421077a1: cmp r8, rax
    *(bytes<0>*)<sym> = t409;

    // 0x1421077a8: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t410;
    *(uint8_t*)0x7fff001fee2e = t410;

    // 0x1421077d5: mov eax, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x1421077e8: cmp r8, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1421077fd: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12360;

    // 0x14210780c: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = t413;
    *(uint32_t*)0x7fff001fec18 = t414;

    // 0x142107812: movzx r15d, al
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x142107816: and r15d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x14210781d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v12389;

    // 0x14210786c: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = t425;
    *(uint8_t*)0x7fff001feb66 = t426;
    *(uint8_t*)0x7fff001feb65 = t427;
    *(uint8_t*)0x7fff001feb64 = t428;
    *(uint8_t*)0x7fff001feb63 = t429;
    *(uint8_t*)0x7fff001feb62 = t430;
    *(uint8_t*)0x7fff001feb61 = t431;
    *(uint64_t*)0x7fff001feb60 = v12486;

    // 0x1421078a1: mov qword ptr [rbp - 0x2d8], r10
    *(uint8_t*)0x7fff001feb5f = t432;
    *(uint8_t*)0x7fff001feb5e = t433;
    *(uint8_t*)0x7fff001feb5d = t434;
    *(uint8_t*)0x7fff001feb5c = t435;
    *(uint8_t*)0x7fff001feb5b = t436;
    *(uint8_t*)0x7fff001feb5a = t437;
    *(uint8_t*)0x7fff001feb59 = t438;
    *(uint64_t*)0x7fff001feb58 = v12542;

    // 0x1421078b5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xeb;
    *(uint64_t*)0x7fff001fed38 = v12573;

    // 0x14210791f: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0xa1;
    *(uint8_t*)0x7fff001feb46 = 0x1b;
    *(uint8_t*)0x7fff001feb45 = 0x46;
    *(uint8_t*)0x7fff001feb44 = 0xfb;
    *(uint8_t*)0x7fff001feb43 = 0x4e;
    *(uint8_t*)0x7fff001feb42 = 0x4f;
    *(uint8_t*)0x7fff001feb41 = 0x54;
    *(uint64_t*)0x7fff001feb40 = v12711;

    // 0x142107961: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x1;
    *(uint8_t*)0x7fff001feb4b = 0x40;
    *(uint8_t*)0x7fff001feb4a = 0x1;
    *(uint8_t*)0x7fff001feb49 = 0xaf;
    *(uint64_t*)0x7fff001feb48 = v12781;

    // 0x142107b26: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13290;

    // 0x142107b34: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13313;

    // 0x142107b4e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13156;

    // 0x142107b81: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e1741c7fc9572de;

    // 0x142107b91: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13427;

    // 0x142107ce3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13820;

    // 0x142107d0a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13876;

    // 0x142107d3a: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t439;
    *(uint8_t*)0x7fff001fecde = t440;
    *(uint8_t*)0x7fff001fecdd = t441;
    *(uint8_t*)0x7fff001fecdc = t442;
    *(uint8_t*)0x7fff001fecdb = t443;
    *(uint8_t*)0x7fff001fecda = t444;
    *(uint8_t*)0x7fff001fecd9 = t445;
    *(uint64_t*)0x7fff001fecd8 = v13938;

    // 0x142107d5a: mov eax, edx
    *(bytes<0>*)<sym> = t446;

    // 0x142107d5f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13995;

    // 0x142107d6e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14017;

    // 0x142107df2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14163;

    // 0x142107e09: cmp r15, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x142107e10: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = t448;
    *(uint32_t*)0x7fff001fec1c = t449;

    // 0x142107e52: cmp r15, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x142107e59: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14288;

    // 0x142107e89: mov edx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x142107ea3: cmp r15, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x142107ed5: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t452;
    *(uint8_t*)0x7fff001fece6 = t453;
    *(uint8_t*)0x7fff001fece5 = t454;
    *(uint8_t*)0x7fff001fece4 = t455;
    *(uint8_t*)0x7fff001fece3 = t456;
    *(uint8_t*)0x7fff001fece2 = t457;
    *(uint8_t*)0x7fff001fece1 = t458;
    *(uint64_t*)0x7fff001fece0 = v14446;

    // 0x142107f2f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v14567;

    // 0x142107f51: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14621;

    // 0x142107f96: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14723;

    // 0x142107f9d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x79;
    *(uint8_t*)0x7fff001fedbe = 0xfb;
    *(uint8_t*)0x7fff001fedbd = 0xbf;
    *(uint8_t*)0x7fff001fedbc = 0xe4;
    *(uint8_t*)0x7fff001fedbb = 0x5a;
    *(uint8_t*)0x7fff001fedba = 0xe6;
    *(uint8_t*)0x7fff001fedb9 = 0xbb;
    *(uint64_t*)0x7fff001fedb8 = v14747;

    // 0x142107fb9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14784;

    // 0x142108042: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14936;

    // 0x142108099: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14898;

    // 0x142108126: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t466;
    *(uint8_t*)0x7fff001fec5e = t467;
    *(uint8_t*)0x7fff001fec5d = t468;
    *(uint8_t*)0x7fff001fec5c = t469;
    *(uint8_t*)0x7fff001fec5b = t470;
    *(uint8_t*)0x7fff001fec5a = t471;
    *(uint8_t*)0x7fff001fec59 = t472;
    *(uint64_t*)0x7fff001fec58 = v15202;

    // 0x142108459: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v16192;

    // 0x1421084dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16338;

    // 0x142108505: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16374;

    // 0x14210851e: or eax, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x142108524: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16426;

    // 0x142108573: mov eax, dword ptr [rbp - 0x218]
    *(bytes<0>*)<sym> = t414;

    // 0x14210857f: movzx eax, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x142108582: or eax, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x14210858b: mov r13d, dword ptr [rbp - 0x214]
    *(bytes<0>*)<sym> = t449;

    // 0x142108599: and r12d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1421085e5: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16586;

    // 0x142108603: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v16731;

    // 0x14210860a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v16750;

    // 0x142108648: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t478;
    *(uint8_t*)0x7fff001fec4e = t479;
    *(uint8_t*)0x7fff001fec4d = t480;
    *(uint8_t*)0x7fff001fec4c = t481;
    *(uint8_t*)0x7fff001fec4b = t482;
    *(uint8_t*)0x7fff001fec4a = t483;
    *(uint8_t*)0x7fff001fec49 = t484;
    *(uint64_t*)0x7fff001fec48 = v16803;

    // 0x142108685: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t485;
    *(uint8_t*)0x7fff001fedfe = t486;
    *(uint8_t*)0x7fff001fedfd = t487;
    *(uint8_t*)0x7fff001fedfc = t488;
    *(uint8_t*)0x7fff001fedfb = t489;
    *(uint8_t*)0x7fff001fedfa = t490;
    *(uint8_t*)0x7fff001fedf9 = t491;
    *(uint64_t*)0x7fff001fedf8 = v16884;

    // 0x14210870d: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17037;

    // 0x142108804: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v17333;

    // 0x14210894d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17729;

    // 0x142108c87: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18760;

    // 0x142108d9f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19102;

    // 0x142108ea4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19408;

    // 0x142108fcc: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001febd7 = t492;
    *(uint8_t*)0x7fff001febd6 = t493;
    *(uint8_t*)0x7fff001febd5 = t494;
    *(uint8_t*)0x7fff001febd4 = t495;
    *(uint8_t*)0x7fff001febd3 = t496;
    *(uint8_t*)0x7fff001febd2 = t497;
    *(uint8_t*)0x7fff001febd1 = t498;
    *(uint64_t*)0x7fff001febd0 = v19749;

    // 0x142108fd7: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19762;

    // 0x14210903c: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001febd0 = v19863;

    // 0x142109113: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x14210922e: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001febd7 = t499;
    *(uint8_t*)0x7fff001febd6 = t500;
    *(uint8_t*)0x7fff001febd5 = t501;
    *(uint8_t*)0x7fff001febd4 = t502;
    *(uint8_t*)0x7fff001febd3 = t503;
    *(uint8_t*)0x7fff001febd2 = t504;
    *(uint8_t*)0x7fff001febd1 = t505;
    *(uint64_t*)0x7fff001febd0 = v19745;

    // 0x142109237: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x14210927e: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xaf;
    *(uint64_t*)0x7fff001ff008 = v20533;

    // 0x14210934e: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x14210945a: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21124;

    // 0x142109577: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v21468;

    // 0x142109691: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21812;

    // 0x1421097ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22151;

    // 0x1421098de: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x142109b68: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v23203;

    // 0x142109b7f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xf;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v23226;
```
