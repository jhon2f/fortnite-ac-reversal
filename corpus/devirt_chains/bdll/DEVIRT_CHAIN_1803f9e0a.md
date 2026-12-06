# Devirtualized pseudocode — chain bdll_1803f9e0a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9e0a` |
| seed | `0x7a25b954b1ddb9d8` |
| insns_emulated | `4000` |
| expected_insns | `1472` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcca6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2429 |
| raw mem_writes | 5078 |
| stmts after lifting | 5079 |
| constant-only writes before fold | 3317 |
| constant-only writes after fold  | 3317 |
| byte-stores coalesced | 284 |
| stmts killed by DCE | 2464 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcca8
```

## CSE common sub-expressions

```
    t1 = (v5811 & v5813)
    t2 = (0x10 + v5809)
    t3 = (v5822 & v5813)
    t4 = (v5831 >> 0x25)
    t5 = zext<?>(v5850)
    t6 = (v5851 << 0x25)
    t7 = (v5876 | v5824)
    t8 = -(v5883)
    t9 = -((v5833 + zext<?>(v5905)))
   t10 = (v5929 + v5883)
   t11 = ((v5939 + v5833) + zext<?>(v5933))
   t12 = -(v5949)
   t13 = -((v5833 + zext<?>(v5953)))
   t14 = (v5951 + v5133)
   t15 = (v5963 + zext<?>(v5973))
   t16 = (v5971 - v5925)
   t17 = (v5990 - (v5921 + zext<?>(v6011)))
   t18 = (v5941 + zext<?>(v6048))
   t19 = zext<?>(v7859)
   t20 = zext<?>(v7862)
   t21 = zext<?>(v7865)
   t22 = (v8272 - v8274)
   t23 = (v8298 + v8274)
   t24 = (v8319 - v8312)
   t25 = (v8329 + v8321)
   t26 = (v8312 + v8339)
   t27 = (v8345 - v8352)
   t28 = (v8368 + v8360)
   t29 = (v8339 + v8380)
   t30 = (v8331 - v8384)
   t31 = (v8408 - v8352)
   t32 = (v8415 - v8380)
   t33 = (v8423 - v8402)
   t34 = (v8439 + v8431)
   t35 = (v8380 + v8352)
   t36 = (v8392 - v8402)
   t37 = (v8449 + v8402)
   t38 = (v8495 + v8487)
   t39 = (v8611 - v8613)
   t40 = (v8662 + v8613)
   t41 = -(v8613)
   t42 = -((v8609 + zext<?>(v8710)))
   t43 = extract<127:64>(zext<?>(v8708))
   t44 = (v8894 + v8887)
   t45 = (v8685 + v8893)
   t46 = ((v8918 + v8726) + zext<?>(v8912))
   t47 = (v8983 - v8900)
   t48 = (v8993 - (v8902 + zext<?>(v8987)))
   t49 = (v8920 + zext<?>(v9024))
   t50 = (v8891 - v8902)
   t51 = (v9030 + zext<?>(v9131))
   t52 = -(v9372)
   t53 = -(zext<?>(v9376))
   t54 = -(v9370)
   t55 = -(zext<?>(v9396))
   t56 = extract<127:64>(zext<?>(v9394))
   t57 = (v9440 | v9429)
   t58 = (v9449 + v9370)
   t59 = ((v9429 + v9434) + zext<?>(v9453))
   t60 = -(v9467)
   t61 = -((v9442 + zext<?>(v9482)))
   t62 = -(zext<?>(v9517))
   t63 = (v9515 - v9438)
   t64 = (v9525 - (v9442 + zext<?>(v9535)))
   t65 = (v9451 + v9555)
   t66 = ((v9459 + v9551) + zext<?>(v9561))
   t67 = (v9480 - v9555)
   t68 = (v9490 - (v9551 + zext<?>(v9577)))
   t69 = (v9575 + v9394)
   t70 = ((v9583 + v9406) + zext<?>(v9593))
   t71 = (v9559 + v9615)
   t72 = ((v9567 + v9611) + zext<?>(v9621))
   t73 = (v9374 - v9433)
   t74 = (v9384 - (v9442 + zext<?>(v9650)))
   t75 = (v9656 + zext<?>(v9679))
   t76 = (v9677 - v9555)
   t77 = (v9685 - (v9551 + zext<?>(v9708)))
   t78 = (v9706 - v9615)
   t79 = (v9714 - (v9611 + zext<?>(v9724)))
   t80 = (v9627 + zext<?>(v9750))
   t81 = (v9591 - v9615)
   t82 = (v9599 - (v9611 + zext<?>(v9779)))
   t83 = (v9785 - zext<?>(v9795))
   t84 = (v9756 + zext<?>(v9821))
   t85 = (v10515 + v10507)
   t86 = (v10507 + v2053)
   t87 = (v10589 - v10602)
   t88 = (v10713 - v10616)
   t89 = zext<?>(v11140)
   t90 = (v11485 + v11483)
   t91 = (v14622 + v12580)
   t92 = (v14645 - v14647)
   t93 = (v14680 - v14672)
   t94 = (v14730 - v14712)
   t95 = (v14851 - v14844)
   t96 = (v14853 + v14861)
   t97 = (v14885 - v14877)
   t98 = (v14887 + v14861)
   t99 = (v14938 - v14931)
  t100 = (v15071 + v14940)
  t101 = (v14950 + v15081)
  t102 = (v15247 - v12518)
  t103 = (v15257 + v15249)
  t104 = (v15267 + v12538)
  t105 = (v15303 + v12580)
  t106 = (v15315 - v15108)
  t107 = (v15325 - zext<?>(v15319))
  t108 = (v15710 - zext<?>(v15704))
  t109 = (v15852 - zext<?>(v15846))
  t110 = (v15854 - zext<?>(v15879))
  t111 = (v16504 * v16502)
  t112 = (v16510 >> 0x20)
  t113 = (v16519 >> 0x3c)
  t114 = (v16512 >> (zext<64>(extract<7:0>(v16521)) & 0x3f))
  t115 = (v16528 ^ v16506)
  t116 = (v16535 * v16502)
  t117 = (v16542 ^ v16500)
  t118 = (v16553 * v16546)
  t119 = -(v16555)
  t120 = (v16571 * v16546)
  t121 = -(v16573)
  t122 = (v16589 * v16546)
  t123 = -(v16591)
  t124 = (v16607 * v16546)
  t125 = -(v16609)
  t126 = (v16625 * v16546)
  t127 = (v16631 ^ v16500)
  t128 = (v16633 ^ v16627)
  t129 = (v16647 * v16546)
  t130 = (v16653 - v16649)
  t131 = extract<63:56>(v2059)
  t132 = extract<55:48>(v2059)
  t133 = extract<47:40>(v2059)
  t134 = extract<39:32>(v2059)
  t135 = extract<31:24>(v2059)
  t136 = extract<23:16>(v2059)
  t137 = extract<15:8>(v2059)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2056)
  t146 = extract<55:48>(v2056)
  t147 = extract<47:40>(v2056)
  t148 = extract<39:32>(v2056)
  t149 = extract<31:24>(v2056)
  t150 = extract<23:16>(v2056)
  t151 = extract<15:8>(v2056)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2049)
  t160 = extract<55:48>(v2049)
  t161 = extract<47:40>(v2049)
  t162 = extract<39:32>(v2049)
  t163 = extract<31:24>(v2049)
  t164 = extract<23:16>(v2049)
  t165 = extract<15:8>(v2049)
  t166 = extract<63:56>(v2055)
  t167 = extract<55:48>(v2055)
  t168 = extract<47:40>(v2055)
  t169 = extract<39:32>(v2055)
  t170 = extract<31:24>(v2055)
  t171 = extract<23:16>(v2055)
  t172 = extract<15:8>(v2055)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2247)
  t188 = extract<55:48>(v2247)
  t189 = extract<47:40>(v2247)
  t190 = extract<39:32>(v2247)
  t191 = extract<31:24>(v2247)
  t192 = extract<23:16>(v2247)
  t193 = extract<15:8>(v2247)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v3996)
  t216 = extract<55:48>(v3996)
  t217 = extract<47:40>(v3996)
  t218 = extract<39:32>(v3996)
  t219 = extract<31:24>(v3996)
  t220 = extract<23:16>(v3996)
  t221 = extract<15:8>(v3996)
  t222 = extract<63:56>(v4009)
  t223 = extract<55:48>(v4009)
  t224 = extract<47:40>(v4009)
  t225 = extract<39:32>(v4009)
  t226 = extract<31:24>(v4009)
  t227 = extract<23:16>(v4009)
  t228 = extract<15:8>(v4009)
  t229 = extract<63:56>(v4022)
  t230 = extract<55:48>(v4022)
  t231 = extract<47:40>(v4022)
  t232 = extract<39:32>(v4022)
  t233 = extract<31:24>(v4022)
  t234 = extract<23:16>(v4022)
  t235 = extract<15:8>(v4022)
  t236 = extract<63:56>(v4035)
  t237 = extract<55:48>(v4035)
  t238 = extract<47:40>(v4035)
  t239 = extract<39:32>(v4035)
  t240 = extract<31:24>(v4035)
  t241 = extract<23:16>(v4035)
  t242 = extract<15:8>(v4035)
  t243 = extract<63:56>(v4048)
  t244 = extract<55:48>(v4048)
  t245 = extract<47:40>(v4048)
  t246 = extract<39:32>(v4048)
  t247 = extract<31:24>(v4048)
  t248 = extract<23:16>(v4048)
  t249 = extract<15:8>(v4048)
  t250 = extract<63:56>(v4087)
  t251 = extract<55:48>(v4087)
  t252 = extract<47:40>(v4087)
  t253 = extract<39:32>(v4087)
  t254 = extract<31:24>(v4087)
  t255 = extract<23:16>(v4087)
  t256 = extract<15:8>(v4087)
  t257 = (v5824 - v5815)
  t258 = (extract<31:0>(v5835) + zext<?>(v5844))
  t259 = extract<63:56>(v5883)
  t260 = extract<55:48>(v5883)
  t261 = extract<47:40>(v5883)
  t262 = extract<39:32>(v5883)
  t263 = extract<31:24>(v5883)
  t264 = extract<23:16>(v5883)
  t265 = extract<15:8>(v5883)
  t266 = extract<63:56>(v5971)
  t267 = extract<55:48>(v5971)
  t268 = extract<47:40>(v5971)
  t269 = extract<39:32>(v5971)
  t270 = extract<31:24>(v5971)
  t271 = extract<23:16>(v5971)
  t272 = extract<15:8>(v5971)
  t273 = extract<63:56>(v5990)
  t274 = extract<55:48>(v5990)
  t275 = extract<47:40>(v5990)
  t276 = extract<39:32>(v5990)
  t277 = extract<31:24>(v5990)
  t278 = extract<23:16>(v5990)
  t279 = extract<15:8>(v5990)
  t280 = extract<63:56>(v6046)
  t281 = extract<55:48>(v6046)
  t282 = extract<47:40>(v6046)
  t283 = extract<39:32>(v6046)
  t284 = extract<31:24>(v6046)
  t285 = extract<23:16>(v6046)
  t286 = extract<15:8>(v6046)
  t287 = extract<63:56>(v6065)
  t288 = extract<55:48>(v6065)
  t289 = extract<47:40>(v6065)
  t290 = extract<39:32>(v6065)
  t291 = extract<31:24>(v6065)
  t292 = extract<23:16>(v6065)
  t293 = extract<15:8>(v6065)
  t294 = concat(0x0, v6065)
  t295 = concat(0x0, v6046)
  t296 = concat(v6065, v6046)
  t297 = extract<63:56>(v8509)
  t298 = extract<55:48>(v8509)
  t299 = extract<47:40>(v8509)
  t300 = extract<39:32>(v8509)
  t301 = extract<31:24>(v8509)
  t302 = extract<23:16>(v8509)
  t303 = extract<15:8>(v8509)
  t304 = extract<63:56>(v8687)
  t305 = extract<55:48>(v8687)
  t306 = extract<47:40>(v8687)
  t307 = extract<39:32>(v8687)
  t308 = extract<31:24>(v8687)
  t309 = extract<23:16>(v8687)
  t310 = extract<15:8>(v8687)
  t311 = extract<63:56>(v8302)
  t312 = extract<55:48>(v8302)
  t313 = extract<47:40>(v8302)
  t314 = extract<39:32>(v8302)
  t315 = extract<31:24>(v8302)
  t316 = extract<23:16>(v8302)
  t317 = extract<15:8>(v8302)
  t318 = extract<63:56>(v9129)
  t319 = extract<55:48>(v9129)
  t320 = extract<47:40>(v9129)
  t321 = extract<39:32>(v9129)
  t322 = extract<31:24>(v9129)
  t323 = extract<23:16>(v9129)
  t324 = extract<15:8>(v9129)
  t325 = extract<63:56>(v9148)
  t326 = extract<55:48>(v9148)
  t327 = extract<47:40>(v9148)
  t328 = extract<39:32>(v9148)
  t329 = extract<31:24>(v9148)
  t330 = extract<23:16>(v9148)
  t331 = extract<15:8>(v9148)
  t332 = extract<63:56>(v9406)
  t333 = extract<55:48>(v9406)
  t334 = extract<47:40>(v9406)
  t335 = extract<39:32>(v9406)
  t336 = extract<31:24>(v9406)
  t337 = extract<23:16>(v9406)
  t338 = extract<15:8>(v9406)
  t339 = extract<63:56>(v9433)
  t340 = extract<55:48>(v9433)
  t341 = extract<47:40>(v9433)
  t342 = extract<39:32>(v9433)
  t343 = extract<31:24>(v9433)
  t344 = extract<23:16>(v9433)
  t345 = extract<15:8>(v9433)
  t346 = extract<63:56>(v9498)
  t347 = extract<55:48>(v9498)
  t348 = extract<47:40>(v9498)
  t349 = extract<39:32>(v9498)
  t350 = extract<31:24>(v9498)
  t351 = extract<23:16>(v9498)
  t352 = extract<15:8>(v9498)
  t353 = extract<63:56>(v9664)
  t354 = extract<55:48>(v9664)
  t355 = extract<47:40>(v9664)
  t356 = extract<39:32>(v9664)
  t357 = extract<31:24>(v9664)
  t358 = extract<23:16>(v9664)
  t359 = extract<15:8>(v9664)
  t360 = extract<63:56>(v9693)
  t361 = extract<55:48>(v9693)
  t362 = extract<47:40>(v9693)
  t363 = extract<39:32>(v9693)
  t364 = extract<31:24>(v9693)
  t365 = extract<23:16>(v9693)
  t366 = extract<15:8>(v9693)
  t367 = extract<63:56>(v9764)
  t368 = extract<55:48>(v9764)
  t369 = extract<47:40>(v9764)
  t370 = extract<39:32>(v9764)
  t371 = extract<31:24>(v9764)
  t372 = extract<23:16>(v9764)
  t373 = extract<15:8>(v9764)
  t374 = extract<63:56>(v9827)
  t375 = extract<55:48>(v9827)
  t376 = extract<47:40>(v9827)
  t377 = extract<39:32>(v9827)
  t378 = extract<31:24>(v9827)
  t379 = extract<23:16>(v9827)
  t380 = extract<15:8>(v9827)
  t381 = extract<63:56>(v9819)
  t382 = extract<55:48>(v9819)
  t383 = extract<47:40>(v9819)
  t384 = extract<39:32>(v9819)
  t385 = extract<31:24>(v9819)
  t386 = extract<23:16>(v9819)
  t387 = extract<15:8>(v9819)
  t388 = extract<63:56>(v10236)
  t389 = extract<55:48>(v10236)
  t390 = extract<47:40>(v10236)
  t391 = extract<39:32>(v10236)
  t392 = extract<31:24>(v10236)
  t393 = extract<23:16>(v10236)
  t394 = extract<15:8>(v10236)
  t395 = extract<63:56>(v10517)
  t396 = extract<55:48>(v10517)
  t397 = extract<47:40>(v10517)
  t398 = extract<39:32>(v10517)
  t399 = extract<31:24>(v10517)
  t400 = extract<23:16>(v10517)
  t401 = extract<15:8>(v10517)
  t402 = extract<63:56>(v10536)
  t403 = extract<55:48>(v10536)
  t404 = extract<47:40>(v10536)
  t405 = extract<39:32>(v10536)
  t406 = extract<31:24>(v10536)
  t407 = extract<23:16>(v10536)
  t408 = extract<15:8>(v10536)
  t409 = extract<63:56>(v10589)
  t410 = extract<55:48>(v10589)
  t411 = extract<47:40>(v10589)
  t412 = extract<39:32>(v10589)
  t413 = extract<31:24>(v10589)
  t414 = extract<23:16>(v10589)
  t415 = extract<15:8>(v10589)
  t416 = extract<63:56>(v10612)
  t417 = extract<55:48>(v10612)
  t418 = extract<47:40>(v10612)
  t419 = extract<39:32>(v10612)
  t420 = extract<31:24>(v10612)
  t421 = extract<23:16>(v10612)
  t422 = extract<15:8>(v10612)
  t423 = concat(v6065, v10263)
  t424 = extract<63:56>(v11160)
  t425 = extract<55:48>(v11160)
  t426 = extract<47:40>(v11160)
  t427 = extract<39:32>(v11160)
  t428 = extract<31:24>(v11160)
  t429 = extract<23:16>(v11160)
  t430 = extract<15:8>(v11160)
  t431 = extract<63:56>(v11186)
  t432 = extract<55:48>(v11186)
  t433 = extract<47:40>(v11186)
  t434 = extract<39:32>(v11186)
  t435 = extract<31:24>(v11186)
  t436 = extract<23:16>(v11186)
  t437 = extract<15:8>(v11186)
  t438 = extract<63:56>(v11199)
  t439 = extract<55:48>(v11199)
  t440 = extract<47:40>(v11199)
  t441 = extract<39:32>(v11199)
  t442 = extract<31:24>(v11199)
  t443 = extract<23:16>(v11199)
  t444 = extract<15:8>(v11199)
  t445 = extract<63:56>(v11212)
  t446 = extract<55:48>(v11212)
  t447 = extract<47:40>(v11212)
  t448 = extract<39:32>(v11212)
  t449 = extract<31:24>(v11212)
  t450 = extract<23:16>(v11212)
  t451 = extract<15:8>(v11212)
  t452 = extract<63:56>(v11225)
  t453 = extract<55:48>(v11225)
  t454 = extract<47:40>(v11225)
  t455 = extract<39:32>(v11225)
  t456 = extract<31:24>(v11225)
  t457 = extract<23:16>(v11225)
  t458 = extract<15:8>(v11225)
  t459 = extract<63:56>(v11251)
  t460 = extract<55:48>(v11251)
  t461 = extract<47:40>(v11251)
  t462 = extract<39:32>(v11251)
  t463 = extract<31:24>(v11251)
  t464 = extract<23:16>(v11251)
  t465 = extract<15:8>(v11251)
  t466 = extract<63:56>(v11264)
  t467 = extract<55:48>(v11264)
  t468 = extract<47:40>(v11264)
  t469 = extract<39:32>(v11264)
  t470 = extract<31:24>(v11264)
  t471 = extract<23:16>(v11264)
  t472 = extract<15:8>(v11264)
  t473 = extract<63:56>(v11277)
  t474 = extract<55:48>(v11277)
  t475 = extract<47:40>(v11277)
  t476 = extract<39:32>(v11277)
  t477 = extract<31:24>(v11277)
  t478 = extract<23:16>(v11277)
  t479 = extract<15:8>(v11277)
  t480 = extract<63:56>(v11290)
  t481 = extract<55:48>(v11290)
  t482 = extract<47:40>(v11290)
  t483 = extract<39:32>(v11290)
  t484 = extract<31:24>(v11290)
  t485 = extract<23:16>(v11290)
  t486 = extract<15:8>(v11290)
  t487 = extract<63:56>(v11303)
  t488 = extract<55:48>(v11303)
  t489 = extract<47:40>(v11303)
  t490 = extract<39:32>(v11303)
  t491 = extract<31:24>(v11303)
  t492 = extract<23:16>(v11303)
  t493 = extract<15:8>(v11303)
  t494 = extract<63:56>(v11316)
  t495 = extract<55:48>(v11316)
  t496 = extract<47:40>(v11316)
  t497 = extract<39:32>(v11316)
  t498 = extract<31:24>(v11316)
  t499 = extract<23:16>(v11316)
  t500 = extract<15:8>(v11316)
  t501 = extract<63:56>(v11552)
  t502 = extract<55:48>(v11552)
  t503 = extract<47:40>(v11552)
  t504 = extract<39:32>(v11552)
  t505 = extract<31:24>(v11552)
  t506 = extract<23:16>(v11552)
  t507 = extract<15:8>(v11552)
  t508 = extract<63:56>(v14626)
  t509 = extract<55:48>(v14626)
  t510 = extract<47:40>(v14626)
  t511 = extract<39:32>(v14626)
  t512 = extract<31:24>(v14626)
  t513 = extract<23:16>(v14626)
  t514 = extract<15:8>(v14626)
  t515 = extract<63:56>(v14821)
  t516 = extract<55:48>(v14821)
  t517 = extract<47:40>(v14821)
  t518 = extract<39:32>(v14821)
  t519 = extract<31:24>(v14821)
  t520 = extract<23:16>(v14821)
  t521 = extract<15:8>(v14821)
  t522 = extract<63:56>(v15085)
  t523 = extract<55:48>(v15085)
  t524 = extract<47:40>(v15085)
  t525 = extract<39:32>(v15085)
  t526 = extract<31:24>(v15085)
  t527 = extract<23:16>(v15085)
  t528 = extract<15:8>(v15085)
  t529 = extract<63:56>(v15271)
  t530 = extract<55:48>(v15271)
  t531 = extract<47:40>(v15271)
  t532 = extract<39:32>(v15271)
  t533 = extract<31:24>(v15271)
  t534 = extract<23:16>(v15271)
  t535 = extract<15:8>(v15271)
  t536 = extract<63:56>(v15307)
  t537 = extract<55:48>(v15307)
  t538 = extract<47:40>(v15307)
  t539 = extract<39:32>(v15307)
  t540 = extract<31:24>(v15307)
  t541 = extract<23:16>(v15307)
  t542 = extract<15:8>(v15307)
  t543 = extract<63:56>(v16362)
  t544 = extract<55:48>(v16362)
  t545 = extract<47:40>(v16362)
  t546 = extract<39:32>(v16362)
  t547 = extract<31:24>(v16362)
  t548 = extract<23:16>(v16362)
  t549 = extract<15:8>(v16362)
  t550 = extract<63:56>(v16382)
  t551 = extract<55:48>(v16382)
  t552 = extract<47:40>(v16382)
  t553 = extract<39:32>(v16382)
  t554 = extract<31:24>(v16382)
  t555 = extract<23:16>(v16382)
  t556 = extract<15:8>(v16382)
  t557 = extract<63:56>(v16340)
  t558 = extract<55:48>(v16340)
  t559 = extract<47:40>(v16340)
  t560 = extract<39:32>(v16340)
  t561 = extract<31:24>(v16340)
  t562 = extract<23:16>(v16340)
  t563 = extract<15:8>(v16340)
  t564 = extract<63:56>(v16374)
  t565 = extract<55:48>(v16374)
  t566 = extract<47:40>(v16374)
  t567 = extract<39:32>(v16374)
  t568 = extract<31:24>(v16374)
  t569 = extract<23:16>(v16374)
  t570 = extract<15:8>(v16374)
  t571 = extract<7:0>(v16649)
  t572 = (0x2 * extract<7:0>(v16649))
  t573 = (0x3 * extract<7:0>(v16649))
  t574 = (0x4 * extract<7:0>(v16649))
  t575 = (0x5 * extract<7:0>(v16649))
  t576 = (0x6 * extract<7:0>(v16649))
  t577 = (0x7 * extract<7:0>(v16649))
  t578 = (0x8 * extract<7:0>(v16649))
  t579 = (0x9 * extract<7:0>(v16649))
  t580 = (0xa * extract<7:0>(v16649))
  t581 = (0xb * extract<7:0>(v16649))
  t582 = (0xc * extract<7:0>(v16649))
  t583 = (0xd * extract<7:0>(v16649))
  t584 = (0xe * extract<7:0>(v16649))
  t585 = (0xf * extract<7:0>(v16649))
  t586 = (0x10 * extract<7:0>(v16649))
  t587 = (0x11 * extract<7:0>(v16649))
  t588 = (0x12 * extract<7:0>(v16649))
  t589 = (0x13 * extract<7:0>(v16649))
  t590 = (0x14 * extract<7:0>(v16649))
  t591 = (0x15 * extract<7:0>(v16649))
  t592 = (0x16 * extract<7:0>(v16649))
  t593 = (0x17 * extract<7:0>(v16649))
  t594 = (0x18 * extract<7:0>(v16649))
  t595 = (0x19 * extract<7:0>(v16649))
  t596 = (0x1a * extract<7:0>(v16649))
  t597 = (0x1b * extract<7:0>(v16649))
  t598 = (0x1c * extract<7:0>(v16649))
  t599 = (0x1d * extract<7:0>(v16649))
  t600 = (0x1e * extract<7:0>(v16649))
  t601 = (0x1f * extract<7:0>(v16649))
  t602 = (0x20 * extract<7:0>(v16649))
  t603 = (0x21 * extract<7:0>(v16649))
  t604 = (0x22 * extract<7:0>(v16649))
  t605 = (0x23 * extract<7:0>(v16649))
  t606 = (0x24 * extract<7:0>(v16649))
  t607 = (0x25 * extract<7:0>(v16649))
  t608 = (0x26 * extract<7:0>(v16649))
  t609 = (0x27 * extract<7:0>(v16649))
  t610 = (0x28 * extract<7:0>(v16649))
  t611 = (0x29 * extract<7:0>(v16649))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815daf30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806557fa: mov rbp, rsp
    rbp = v2770;

    // 0x18065580b: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180655813: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18065585a: mov rcx, r11
    rcx = v2803;

    // 0x18065587d: or rdi, rax
    rdi = v2873;

    // 0x180655880: mov rax, r11
    rax = v2803;

    // 0x1806558b0: mov r8, r11
    r8 = v2803;

    // 0x1806558b3: xor r8, rdx
    r8 = v3013;

    // 0x1806558ba: mov rax, r8
    rax = v3024;

    // 0x1806558ca: mov rsi, r8
    rsi = v3024;

    // 0x1806558d7: or rdi, r9
    rdi = v3006;

    // 0x1806558e4: mov r10, r11
    r10 = v2803;

    // 0x1806558e7: xor r10, r9
    r10 = v3081;

    // 0x1806558ee: mov rax, r10
    rax = v3092;

    // 0x1806558f5: mov r14, r10
    r14 = v3092;

    // 0x18065594e: mov r8, r11
    r8 = v2803;

    // 0x180655951: xor r8, rsi
    r8 = v3202;

    // 0x180655958: mov rax, r8
    rax = v3213;

    // 0x18065595f: mov r9, r8
    r9 = v3213;

    // 0x18065599e: mov r10, rax
    r10 = v3306;

    // 0x1806559b2: mov r8, r11
    r8 = v2803;

    // 0x1806559b5: xor r8, rsi
    r8 = v3321;

    // 0x1806559bc: mov rax, r8
    rax = v3332;

    // 0x1806559c3: mov r9, r8
    r9 = v3332;

    // 0x180655a0b: imul r12, rax
    r12 = v3151;

    // 0x180655a12: imul r12, qword ptr [rbp - 0x30]
    r12 = v3447;

    // 0x180655a4b: mov rdi, r11
    rdi = v2803;

    // 0x180655a4e: mov rsi, r11
    rsi = v2803;

    // 0x180655a5f: mov rdx, r11
    rdx = v2803;

    // 0x180655a76: or rsi, rax
    rsi = v3529;

    // 0x180655a83: mov r8, r11
    r8 = v2803;

    // 0x180655a86: xor r8, r10
    r8 = v3588;

    // 0x180655a8d: mov rax, r8
    rax = v3599;

    // 0x180655a9d: mov r9, r8
    r9 = v3599;

    // 0x180655ab7: mov rbx, rdi
    rbx = v3505;

    // 0x180655aba: xor rbx, r11
    rbx = v3656;

    // 0x180655ac1: mov rax, rbx
    rax = v3667;

    // 0x180655ac8: mov r8, rbx
    r8 = v3667;

    // 0x180655aed: mov r11, rdi
    r11 = v3505;

    // 0x180655af0: xor r11, r10
    r11 = v3722;

    // 0x180655af7: mov rax, r11
    rax = v3733;

    // 0x180655afe: mov rbx, r11
    rbx = v3733;

    // 0x180655b5a: mov rbx, rdi
    rbx = v3505;

    // 0x180655b5d: xor rbx, r11
    rbx = v3842;

    // 0x180655b64: mov rax, rbx
    rax = v3853;

    // 0x180655b6b: mov r14, rbx
    r14 = v3853;

    // 0x180655b9e: mov r8, rax
    r8 = v3918;

    // 0x180655ba5: add r9, rsi
    r9 = v3818;

    // 0x180655bb6: mov r12, qword ptr [rbp - 0x78]
    r12 = v3490;

    // 0x180655bbe: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2673;

    // 0x180655bc5: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x180655bcf: mov r10, qword ptr [rsi + 0x50]
    r10 = v2234;

    // 0x180655bda: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x180655be5: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x180655bf3: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x180655c01: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2247;

    // 0x180655c0f: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x180655c39: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x180655c5c: mov rbx, qword ptr [rsi + 0xc0]
    rbx = v2398;

    // 0x180655c67: mov rdx, rdi
    rdx = v3505;

    // 0x180655c74: sub rax, rdi
    rax = v4138;

    // 0x180655c77: mov r11, qword ptr [rbp - 0x20]
    r11 = v3425;

    // 0x180655c7b: mov rcx, r11
    rcx = v4148;

    // 0x180655c7e: imul rcx, rax
    rcx = v4140;

    // 0x180655c89: add rax, rdx
    rax = v4130;

    // 0x180655cca: add rsi, r8
    rsi = v4222;

    // 0x180655ccd: mov r8, qword ptr [rbp - 0x30]
    r8 = v2838;

    // 0x180655cd1: imul rcx, r8
    rcx = v4156;

    // 0x180655d01: mov rbx, rdi
    rbx = v3505;

    // 0x180655d16: mov r9, qword ptr [rbp - 0x10]
    r9 = v2882;

    // 0x180655d1e: mov rsi, rdx
    rsi = v4350;

    // 0x180655d25: or rax, rsi
    rax = v4324;

    // 0x180655d36: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2961;

    // 0x180655d4d: or rax, rsi
    rax = v4410;

    // 0x180655d57: mov rcx, r10
    rcx = v4424;

    // 0x180655d60: imul rcx, r11
    rcx = v4428;

    // 0x180655d67: imul rcx, r8
    rcx = v4448;

    // 0x180655d80: mov r15, qword ptr [rbp - 0x50]
    r15 = v3509;

    // 0x180655d87: mov r11, qword ptr [rbp - 0x38]
    r11 = v3538;

    // 0x180655d95: or rsi, rax
    rsi = v4475;

    // 0x180655d98: mov rdx, r10
    rdx = v4424;

    // 0x180655da6: add rdx, rsi
    rdx = v4528;

    // 0x180655de8: mov rbx, r9
    rbx = v4348;

    // 0x180655deb: mov rdx, rcx
    rdx = v4654;

    // 0x180655df2: or r8, rdx
    r8 = v4630;

    // 0x180655e15: or r8, rdx
    r8 = v4714;

    // 0x180655e3d: mov r9, r10
    r9 = v4424;

    // 0x180655e43: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3425;

    // 0x180655e47: imul r9, rdi
    r9 = v4771;

    // 0x180655e54: mov rsi, r14
    rsi = v3958;

    // 0x180655e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v4318;

    // 0x180655e91: or rsi, rcx
    rsi = v4846;

    // 0x180655e94: mov rcx, r10
    rcx = v4424;

    // 0x180655e9d: mov r15, qword ptr [rbp - 0x28]
    r15 = v3918;

    // 0x180655ea5: add rcx, rsi
    rcx = v4895;

    // 0x180655ec8: mov r13, rax
    r13 = v4840;

    // 0x180655ee9: or r11, rcx
    r11 = v4962;

    // 0x180655ef3: mov rax, qword ptr [rbp - 0x18]
    rax = v2961;

    // 0x180655f11: or r11, rcx
    r11 = v5043;

    // 0x180655f14: mov rcx, r10
    rcx = v4424;

    // 0x180655f17: mov r12, r10
    r12 = v4424;

    // 0x180655f27: imul r12, rdi
    r12 = v5061;

    // 0x180655f2e: imul r12, qword ptr [rbp - 0x30]
    r12 = v5083;

    // 0x180655f33: mov r10, r13
    r10 = v4956;

    // 0x180655f4b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3538;

    // 0x180655f56: or rdi, r11
    rdi = v5101;

    // 0x180655f67: add rcx, rdi
    rcx = v5163;

    // 0x180655f74: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2805;

    // 0x180655fb6: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180655fc9: add r15, r11
    r15 = v5227;

    // 0x180655fdf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2882;

    // 0x180655ff1: or r13, r11
    r13 = v5304;

    // 0x180656003: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2961;

    // 0x180656024: or r13, r8
    r13 = v5398;

    // 0x180656031: mov r9, qword ptr [rbp - 0x20]
    r9 = v3425;

    // 0x180656035: imul rcx, r9
    rcx = v5414;

    // 0x180656047: mov rax, rdx
    rax = v5439;

    // 0x1806560a7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4299;

    // 0x1806560b4: imul rdx, rax
    rdx = v5567;

    // 0x1806560d3: mov rax, rcx
    rax = v5607;

    // 0x1806560da: or r11, rax
    r11 = v5583;

    // 0x1806560fe: or r11, rax
    r11 = v5665;

    // 0x180656111: imul rax, r9
    rax = v5681;

    // 0x180656125: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4281;

    // 0x180656132: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2838;

    // 0x180656136: imul r8, rsi
    r8 = v5709;

    // 0x180656150: mov r9, qword ptr [rbp - 0x78]
    r9 = v3490;

    // 0x180656158: add rdx, rcx
    rdx = v5776;

    // 0x180656162: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4035;

    // 0x180656169: mov rax, rdi
    rax = v5809;

    // 0x180656176: and rax, rdx
    rax = t1;

    // 0x180656179: lea rcx, [rdi + 0x10]
    rcx = t2;

    // 0x18065617d: and rcx, rdx
    rcx = t3;

    // 0x180656180: mov r14, rdi
    r14 = v5809;

    // 0x180656183: mov r11, rdi
    r11 = v5809;

    // 0x180656186: shr r14, 0x25
    r14 = t4;

    // 0x18065618d: adc r14d, 0
    r14 = t5;

    // 0x180656191: mov rax, qword ptr [rbp - 0xe0]
    rax = v4750;

    // 0x180656198: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4825;

    // 0x18065619f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5362;

    // 0x1806561a7: shl r14, 0x25
    r14 = t6;

    // 0x1806561ab: or r14, rcx
    r14 = t7;

    // 0x1806561b5: mov rax, qword ptr [rbp - 0x58]
    rax = v5485;

    // 0x1806561b9: sub rax, r14
    rax = t8;

    // 0x1806561bc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5506;

    // 0x1806561c0: sbb rcx, r11
    rcx = t9;

    // 0x1806561c3: imul rcx, rsi
    rcx = v5913;

    // 0x1806561c7: imul rax, rsi
    rax = v5903;

    // 0x1806561cb: mov r8, rax
    r8 = v5925;

    // 0x1806561ce: add r8, r14
    r8 = t10;

    // 0x1806561d1: mov r10, rcx
    r10 = v5921;

    // 0x1806561d4: adc r10, r11
    r10 = t11;

    // 0x1806561d7: mov rdi, r14
    rdi = v5883;

    // 0x1806561da: neg rdi
    rdi = t12;

    // 0x1806561dd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4318;

    // 0x1806561e1: mov r14, rdx
    r14 = v5959;

    // 0x1806561e4: sbb r14, r11
    r14 = t13;

    // 0x1806561e7: add rdi, qword ptr [rbp - 0x38]
    rdi = t14;

    // 0x1806561f2: adc r14, 0
    r14 = t15;

    // 0x1806561fd: sub rdi, rax
    rdi = t16;

    // 0x180656200: sbb r14, rcx
    r14 = t17;

    // 0x180656209: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4917;

    // 0x180656223: add rdi, r8
    rdi = v5931;

    // 0x18065622d: adc r14, r10
    r14 = t18;

    // 0x18065623b: mov rdi, rdx
    rdi = v5959;

    // 0x18065624f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2882;

    // 0x180656255: mov rcx, rsi
    rcx = v6116;

    // 0x18065625c: or r8, rcx
    r8 = v6090;

    // 0x180656280: or r8, rcx
    r8 = v6173;

    // 0x18065628a: mov rax, r11
    rax = v6029;

    // 0x18065629f: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6222;

    // 0x1806562e8: mov r10, rdx
    r10 = v5959;

    // 0x1806562eb: xor r10, r8
    r10 = v6306;

    // 0x1806562f2: mov rsi, r10
    rsi = v6317;

    // 0x1806562fb: mov r15, rbx
    r15 = v5181;

    // 0x180656302: mov rdx, r10
    rdx = v6317;

    // 0x180656320: mov r12, rdi
    r12 = v6086;

    // 0x180656323: mov r10, rdi
    r10 = v6086;

    // 0x180656326: xor r10, r8
    r10 = v6380;

    // 0x18065632d: mov rsi, r10
    rsi = v6393;

    // 0x180656334: mov rdi, r10
    rdi = v6393;

    // 0x18065634e: mov r11, r12
    r11 = v6382;

    // 0x180656351: xor r11, r10
    r11 = v6433;

    // 0x180656358: mov rsi, r11
    rsi = v6444;

    // 0x18065635f: mov r14, r11
    r14 = v6444;

    // 0x1806563bf: mov r11, r12
    r11 = v6382;

    // 0x1806563c2: xor r11, r8
    r11 = v6574;

    // 0x1806563c9: mov rsi, r11
    rsi = v6585;

    // 0x1806563d0: mov r14, r11
    r14 = v6585;

    // 0x180656417: mov r11, r12
    r11 = v6382;

    // 0x18065641a: xor r11, r8
    r11 = v6682;

    // 0x180656421: mov rsi, r11
    rsi = v6693;

    // 0x180656428: mov r14, r11
    r14 = v6693;

    // 0x180656432: shr r14, cl
    r14 = v6710;

    // 0x180656476: mov r14, r12
    r14 = v6382;

    // 0x180656479: xor r14, r10
    r14 = v6799;

    // 0x180656480: mov rsi, r14
    rsi = v6810;

    // 0x180656487: mov rdi, r15
    rdi = v6332;

    // 0x180656490: mov rdx, r14
    rdx = v6810;

    // 0x18065649d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5256;

    // 0x1806564a4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5275;

    // 0x1806564a8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6207;

    // 0x1806564ba: mov rsi, r12
    rsi = v6382;

    // 0x1806564bd: xor rsi, rbx
    rsi = v6878;

    // 0x1806564c4: mov r11, rsi
    r11 = v6889;

    // 0x1806564cb: mov r15, rsi
    r15 = v6889;

    // 0x1806564f2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6512;

    // 0x1806564fe: mov r9, qword ptr [rbp - 0x88]
    r9 = v5542;

    // 0x180656515: sub r8, rsi
    r8 = v6992;

    // 0x18065651f: imul r8, rcx
    r8 = v6994;

    // 0x180656533: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5424;

    // 0x180656560: mov rbx, r12
    rbx = v6382;

    // 0x180656563: xor rbx, r11
    rbx = v7052;

    // 0x18065656a: mov rsi, rbx
    rsi = v7063;

    // 0x180656571: mov r14, rbx
    r14 = v7063;

    // 0x18065657e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5459;

    // 0x1806565a3: mov r15, rsi
    r15 = v7152;

    // 0x1806565b4: mov r11, r12
    r11 = v6382;

    // 0x1806565b7: xor r11, rsi
    r11 = v7167;

    // 0x1806565be: mov rdi, r11
    rdi = v7178;

    // 0x1806565c5: mov r14, r11
    r14 = v7178;

    // 0x18065660b: mov r11, r12
    r11 = v6382;

    // 0x18065660e: xor r11, rsi
    r11 = v7273;

    // 0x180656615: mov rdi, r11
    rdi = v7284;

    // 0x18065661c: mov r14, r11
    r14 = v7284;

    // 0x180656633: add r8, qword ptr [rbp - 0x10]
    r8 = v7015;

    // 0x18065664d: mov r9, rax
    r9 = v7363;

    // 0x180656661: mov rsi, r12
    rsi = v6382;

    // 0x180656664: xor rsi, rdx
    rsi = v7383;

    // 0x18065666b: mov rax, rsi
    rax = v7394;

    // 0x180656672: mov r10, rsi
    r10 = v7394;

    // 0x180656687: add rdi, r8
    rdi = v7335;

    // 0x18065669f: mov r14, qword ptr [rbp - 0x68]
    r14 = v2805;

    // 0x1806566a6: mov r9, qword ptr [rbp - 0x30]
    r9 = v2838;

    // 0x1806566c1: imul rbx, rax
    rbx = v7483;

    // 0x1806566c5: mov rax, r10
    rax = v7450;

    // 0x1806566ec: mov r11, r12
    r11 = v6382;

    // 0x1806566ef: xor r11, rdx
    r11 = v7547;

    // 0x1806566f6: mov rax, r11
    rax = v7558;

    // 0x1806566fd: mov r8, r11
    r8 = v7558;

    // 0x180656720: mov r11, r12
    r11 = v6382;

    // 0x180656723: mov r15, r12
    r15 = v6382;

    // 0x180656726: xor r11, rdx
    r11 = v7604;

    // 0x18065672d: mov rax, r11
    rax = v7617;

    // 0x180656734: mov r12, r11
    r12 = v7617;

    // 0x180656749: mov rax, qword ptr [rbp - 0x20]
    rax = v3425;

    // 0x180656754: imul rsi, rax
    rsi = v7539;

    // 0x180656762: mov r9, qword ptr [rbp - 0x78]
    r9 = v3490;

    // 0x18065679d: mov r10, rcx
    r10 = v7768;

    // 0x1806567ae: mov r11, r15
    r11 = v7608;

    // 0x1806567b1: mov rsi, r15
    rsi = v7608;

    // 0x1806567b4: xor r11, r8
    r11 = v7783;

    // 0x1806567bb: mov rax, r11
    rax = v7796;

    // 0x1806567c2: mov r14, r11
    r14 = v7796;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    zmm0 = t19;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    zmm1 = t20;

    // 0x1806567f9: movlhps xmm1, xmm0
    zmm1 = t21;

    // 0x180656811: mov r11, rsi
    r11 = v7787;

    // 0x180656814: xor r11, r15
    r11 = v7874;

    // 0x18065681b: mov rax, r11
    rax = v7885;

    // 0x180656822: mov r14, r11
    r14 = v7885;

    // 0x180656839: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5790;

    // 0x180656867: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6187;

    // 0x18065686e: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6230;

    // 0x18065688e: xor rsi, r14
    rsi = v8007;

    // 0x180656895: mov r10, rsi
    r10 = v8016;

    // 0x18065689c: mov r11, rsi
    r11 = v8016;

    // 0x1806568aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6261;

    // 0x1806568b1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6287;

    // 0x1806568cd: mov rax, r11
    rax = v8075;

    // 0x1806568e1: sub rax, rdi
    rax = v8111;

    // 0x1806568f8: add r13, rdi
    r13 = v8137;

    // 0x180656906: add r13, rcx
    r13 = v8145;

    // 0x180656910: mov r15, qword ptr [rbp - 0x68]
    r15 = v2805;

    // 0x18065692b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7363;

    // 0x180656932: or rdi, qword ptr [rbp - 0x40]
    rdi = v7002;

    // 0x18065693d: mov r11, qword ptr [rbp - 0x80]
    r11 = v6946;

    // 0x180656941: or rdi, r11
    rdi = v8216;

    // 0x18065694b: mov r8, qword ptr [rbp - 0x20]
    r8 = v7663;

    // 0x180656957: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3996;

    // 0x18065695e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4048;

    // 0x180656965: sub rcx, rdx
    rcx = t22;

    // 0x18065696e: imul rsi, rcx
    rsi = v8276;

    // 0x180656972: add rsi, rdx
    rsi = t23;

    // 0x180656982: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4009;

    // 0x180656989: sub r9, rdx
    r9 = t24;

    // 0x180656996: add rcx, r9
    rcx = t25;

    // 0x180656999: imul rdi, rcx
    rdi = v8331;

    // 0x1806569aa: add rdx, rdi
    rdx = t26;

    // 0x1806569ad: sub r10, rdx
    r10 = t27;

    // 0x1806569ba: add r9, r10
    r9 = t28;

    // 0x1806569bd: mov r13, qword ptr [rbp - 0x28]
    r13 = v7491;

    // 0x1806569c1: imul r9, r13
    r9 = v8370;

    // 0x1806569c5: add rdi, r9
    rdi = t29;

    // 0x1806569c8: sub rcx, rdi
    rcx = t30;

    // 0x1806569cb: mov rdi, rcx
    rdi = v8392;

    // 0x1806569ce: imul rdi, r8
    rdi = v8400;

    // 0x1806569df: sub r10, rdx
    r10 = t31;

    // 0x1806569e2: sub r10, r9
    r10 = t32;

    // 0x1806569e5: sub r10, rdi
    r10 = t33;

    // 0x1806569f2: add rbx, r10
    rbx = t34;

    // 0x1806569f5: add r9, rdx
    r9 = t35;

    // 0x1806569f8: sub rcx, rdi
    rcx = t36;

    // 0x1806569fb: add r9, rdi
    r9 = t37;

    // 0x1806569fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v7727;

    // 0x180656a06: sub rcx, rbx
    rcx = v8457;

    // 0x180656a09: add r9, rbx
    r9 = v8465;

    // 0x180656a16: add rdx, r9
    rdx = t38;

    // 0x180656a1d: add rdx, rcx
    rdx = v8497;

    // 0x180656a27: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3394;

    // 0x180656a2e: or rdx, qword ptr [rbp - 0x110]
    rdx = v3178;

    // 0x180656a35: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4022;

    // 0x180656a3c: mov r9, qword ptr [rbp - 0x70]
    r9 = v4318;

    // 0x180656a40: sub rdi, r9
    rdi = v8537;

    // 0x180656a43: mov rcx, r14
    rcx = v8155;

    // 0x180656a4a: or rcx, r10
    rcx = v8473;

    // 0x180656a4d: mov rbx, r10
    rbx = v8473;

    // 0x180656a50: or rdx, qword ptr [rbp - 0x1e8]
    rdx = v3288;

    // 0x180656a62: or rax, rcx
    rax = v8562;

    // 0x180656a69: mov rdx, rax
    rdx = v8603;

    // 0x180656a6c: mov r10, qword ptr [rbp - 0x118]
    r10 = v4035;

    // 0x180656a73: mov rax, r10
    rax = v8609;

    // 0x180656a76: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5883;

    // 0x180656a7d: sub rax, rcx
    rax = t39;

    // 0x180656a80: mov rdi, r13
    rdi = v8378;

    // 0x180656a83: or rdi, rbx
    rdi = v8623;

    // 0x180656a86: or rdi, r11
    rdi = v8625;

    // 0x180656a8c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8216;

    // 0x180656a96: or rdi, r14
    rdi = v8648;

    // 0x180656a99: imul rdi, rax
    rdi = v8615;

    // 0x180656a9d: add rdx, r9
    rdx = v8539;

    // 0x180656aa7: mov r11, rcx
    r11 = v8613;

    // 0x180656aaa: add rdi, rcx
    rdi = t40;

    // 0x180656ab4: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4074;

    // 0x180656abb: sub rbx, rcx
    rbx = t41;

    // 0x180656abe: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4061;

    // 0x180656ac5: sbb rdi, r10
    rdi = t42;

    // 0x180656ac8: mov r8, r10
    r8 = v8609;

    // 0x180656aeb: mov rax, qword ptr [rbp - 0x88]
    rax = v5542;

    // 0x180656afc: mov r10, qword ptr [rbp - 0x18]
    r10 = v7152;

    // 0x180656b0d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2838;

    // 0x180656b1e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3306;

    // 0x180656b3a: or rax, rcx
    rax = v8853;

    // 0x180656b40: mov rcx, rax
    rcx = v8878;

    // 0x180656b43: imul rcx, rdi
    rcx = v8718;

    // 0x180656b47: mov r10, rdi
    r10 = v8718;

    // 0x180656b4a: mul rbx
    rax = v8708;
    rdx = t43;

    // 0x180656b4d: mov r9, rbx
    r9 = v8708;

    // 0x180656b50: mov rdi, rax
    rdi = v8893;

    // 0x180656b53: add rdx, rcx
    rdx = t44;

    // 0x180656b56: add r11, rax
    r11 = t45;

    // 0x180656b59: mov rcx, rdx
    rcx = v8902;

    // 0x180656b5c: adc rcx, r8
    rcx = t46;

    // 0x180656b5f: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180656b73: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8166;

    // 0x180656b88: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2673;

    // 0x180656b92: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5971;

    // 0x180656b99: sub r14, rdi
    r14 = t47;

    // 0x180656b9c: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5990;

    // 0x180656ba3: sbb r15, rdx
    r15 = t48;

    // 0x180656bb2: add r11, r14
    r11 = v8910;

    // 0x180656bb5: adc rcx, r15
    rcx = t49;

    // 0x180656bd0: mov r8, qword ptr [rbp - 0x48]
    r8 = v7768;

    // 0x180656bdb: mov rsi, r9
    rsi = v8898;

    // 0x180656be1: sbb r10, rdx
    r10 = t50;

    // 0x180656be4: sub rsi, r14
    rsi = v9089;

    // 0x180656be7: sbb r10, r15
    r10 = v9097;

    // 0x180656bf2: add rsi, r11
    rsi = v9022;

    // 0x180656bfc: adc r10, rcx
    r10 = t51;

    // 0x180656c06: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6777;

    // 0x180656c14: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6555;

    // 0x180656c2f: mov r15, qword ptr [rbp - 0x70]
    r15 = v4318;

    // 0x180656c45: mov rax, r8
    rax = v9202;

    // 0x180656c4c: add rax, rsi
    rax = v9198;

    // 0x180656c5b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5227;

    // 0x180656c62: add rdi, rcx
    rdi = v9232;

    // 0x180656c65: add rcx, qword ptr [rbp - 0x38]
    rcx = v5133;

    // 0x180656c69: add rdi, r8
    rdi = v9234;

    // 0x180656c6c: imul rdi, qword ptr [rbp - 0x28]
    rdi = v9250;

    // 0x180656c75: add rcx, r8
    rcx = v9242;

    // 0x180656c78: mov rsi, r8
    rsi = v9222;

    // 0x180656c7e: add rsi, rdx
    rsi = v9276;

    // 0x180656c81: add rax, rdi
    rax = v9258;

    // 0x180656c87: mov rdx, rsi
    rdx = v9284;

    // 0x180656c8a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9308;

    // 0x180656c9d: add rax, rcx
    rax = v9338;

    // 0x180656ca0: sub rsi, rcx
    rsi = v9330;

    // 0x180656ca8: add rsi, rax
    rsi = v9342;

    // 0x180656cab: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4035;

    // 0x180656cb2: mov r12, rbx
    r12 = v9370;

    // 0x180656cb5: neg r12
    r12 = t52;

    // 0x180656cbe: sbb r13, r13
    r13 = t53;

    // 0x180656cc1: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v4102;

    // 0x180656cc8: sub r15, rbx
    r15 = t54;

    // 0x180656ccb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4089;

    // 0x180656cd7: sbb rdx, rax
    rdx = t55;

    // 0x180656ce1: mov rax, qword ptr [rbp - 0x18]
    rax = v8791;

    // 0x180656ce5: mov r8, rax
    r8 = v9425;

    // 0x180656ce8: imul r8, rdx
    r8 = v9406;

    // 0x180656cec: mul r15
    rax = v9394;
    rdx = t56;

    // 0x180656cef: mov r9, rax
    r9 = v9433;

    // 0x180656cf2: mov r10, rdx
    r10 = v9434;

    // 0x180656cf5: or r10, r8
    r10 = t57;

    // 0x180656cf8: mov rdi, rax
    rdi = v9433;

    // 0x180656cfb: add rdi, rbx
    rdi = t58;

    // 0x180656cfe: adc r8, rdx
    r8 = t59;

    // 0x180656d01: mov rdx, rax
    rdx = v9433;

    // 0x180656d08: neg rdx
    rdx = t60;

    // 0x180656d11: sbb r14, r10
    r14 = t61;

    // 0x180656d14: mov rax, qword ptr [rbp - 0x108]
    rax = v8509;

    // 0x180656d1b: mov r11, qword ptr [rbp - 0x120]
    r11 = v2673;

    // 0x180656d29: mov rax, qword ptr [rbp - 0x58]
    rax = v5485;

    // 0x180656d2d: sub rax, rbx
    rax = t54;

    // 0x180656d30: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5506;

    // 0x180656d34: sbb rcx, 0
    rcx = t62;

    // 0x180656d38: sub rax, r9
    rax = t63;

    // 0x180656d3b: sbb rcx, r10
    rcx = t64;

    // 0x180656d3e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8853;

    // 0x180656d45: imul rcx, rbx
    rcx = v9541;

    // 0x180656d49: imul rax, rbx
    rax = v9533;

    // 0x180656d4d: add rdi, rax
    rdi = t65;

    // 0x180656d50: adc r8, rcx
    r8 = t66;

    // 0x180656d53: sub rdx, rax
    rdx = t67;

    // 0x180656d56: sbb r14, rcx
    r14 = t68;

    // 0x180656d59: add rdx, r15
    rdx = t69;

    // 0x180656d5c: adc r14, qword ptr [rbp - 0x138]
    r14 = t70;

    // 0x180656d63: mov rbx, r14
    rbx = v9599;

    // 0x180656d66: mov r9, qword ptr [rbp - 0x140]
    r9 = v8833;

    // 0x180656d6d: imul rbx, r9
    rbx = v9607;

    // 0x180656d71: imul r9, rdx
    r9 = v9591;

    // 0x180656d75: add rdi, r9
    rdi = t71;

    // 0x180656d78: adc r8, rbx
    r8 = t72;

    // 0x180656d7b: mov r15, qword ptr [rbp - 0x110]
    r15 = v8666;

    // 0x180656d89: sub r12, qword ptr [rbp - 0x38]
    r12 = t73;

    // 0x180656d8d: sbb r13, r10
    r13 = t74;

    // 0x180656d90: mov r10, qword ptr [rbp - 0x98]
    r10 = v8687;

    // 0x180656d9e: add r12, qword ptr [rbp - 0x70]
    r12 = v9648;

    // 0x180656da2: adc r13, 0
    r13 = t75;

    // 0x180656da6: mov r10, qword ptr [rbp - 0x130]
    r10 = v9148;

    // 0x180656db4: sub r12, rax
    r12 = t76;

    // 0x180656db7: sbb r13, rcx
    r13 = t77;

    // 0x180656dba: sub r12, r9
    r12 = t78;

    // 0x180656dbd: sbb r13, rbx
    r13 = t79;

    // 0x180656dc0: mov rax, qword ptr [rbp - 0x68]
    rax = v8932;

    // 0x180656dcc: add rdi, r12
    rdi = v9619;

    // 0x180656dcf: adc r8, r13
    r8 = t80;

    // 0x180656dd2: mov rax, qword ptr [rbp - 0x128]
    rax = v9129;

    // 0x180656de0: sub rdx, r9
    rdx = t81;

    // 0x180656de3: sbb r14, rbx
    r14 = t82;

    // 0x180656de6: sub rdx, r12
    rdx = v9777;

    // 0x180656de9: sbb r14, r13
    r14 = t83;

    // 0x180656dec: mov rax, qword ptr [rbp - 0x48]
    rax = v9069;

    // 0x180656df8: add rdx, rdi
    rdx = v9748;

    // 0x180656dfb: adc r14, r8
    r14 = t84;

    // 0x180656e13: mov r12, r11
    r12 = v9500;

    // 0x180656e20: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6492;

    // 0x180656e2a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7002;

    // 0x180656e2e: imul rax, rdi
    rax = v9874;

    // 0x180656e35: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8075;

    // 0x180656e3f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3970;

    // 0x180656e56: mov r10, qword ptr [rbp - 0x20]
    r10 = v7663;

    // 0x180656e5a: imul rcx, r10
    rcx = v9918;

    // 0x180656e61: mov r8, rdx
    r8 = v9932;

    // 0x180656e81: mov r11, qword ptr [rbp - 0x60]
    r11 = v8155;

    // 0x180656e89: add rax, rdx
    rax = v9962;

    // 0x180656eba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6946;

    // 0x180656eda: add rbx, rcx
    rbx = v10038;

    // 0x180656edd: imul rbx, rdi
    rbx = v10040;

    // 0x180656ee4: mov r9, qword ptr [rbp - 0x90]
    r9 = v7363;

    // 0x180656eef: sub rcx, r9
    rcx = v10052;

    // 0x180656eff: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10076;

    // 0x180656f14: imul rsi, r10
    rsi = v10098;

    // 0x180656f2d: sub rcx, rdi
    rcx = v10110;

    // 0x180656f41: add rax, qword ptr [rbp - 0x180]
    rax = v3983;

    // 0x180656f4b: add rax, r9
    rax = v10162;

    // 0x180656f54: add rax, rdi
    rax = v10186;

    // 0x180656f57: add rax, r8
    rax = v10194;

    // 0x180656f72: pop rbp
    rbp = v2057;

    // 0x18050a5ed: mov rbp, rsp
    rbp = v10241;

    // 0x18050a5f7: mov r8, qword ptr [r12 + 0xb8]
    r8 = v9635;

    // 0x18050a5ff: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18050a607: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v10005;

    // 0x18050a64d: mov rdx, rsi
    rdx = v10320;

    // 0x18050a650: mov r11, rsi
    r11 = v10320;

    // 0x18050a671: add rax, rsi
    rax = v10356;

    // 0x18050a685: mov rsi, r8
    rsi = v10263;

    // 0x18050a692: mov rdx, r8
    rdx = v10263;

    // 0x18050a6a3: or rdx, rdi
    rdx = v10407;

    // 0x18050a6cf: mov rdx, rsi
    rdx = v10486;

    // 0x18050a6d5: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18050a6da: add rsi, rdx
    rsi = t85;

    // 0x18050a6e4: add rdx, qword ptr [r12 + 0x138]
    rdx = t86;

    // 0x18050a6f3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9976;

    // 0x18050a708: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v9664;

    // 0x18050a71e: sub rsi, r8
    rsi = t87;

    // 0x18050a721: imul rsi, rdx
    rsi = v10604;

    // 0x18050a725: mov rbx, rsi
    rbx = v10612;

    // 0x18050a755: mov r9, r10
    r9 = v10267;

    // 0x18050a76d: mov rdi, r11
    rdi = v10324;

    // 0x18050a770: mov r15, r11
    r15 = v10324;

    // 0x18050a776: sub rdi, rbx
    rdi = t88;

    // 0x18050a77c: imul rdi, rcx
    rdi = v10721;

    // 0x18050a780: mov r13, qword ptr [r12 + 0x170]
    r13 = v9362;

    // 0x18050a79c: mov r11, r13
    r11 = v10735;

    // 0x18050a7b8: mov rsi, rdx
    rsi = v10806;

    // 0x18050a7bf: or r10, rsi
    r10 = v10757;

    // 0x18050a7c2: mov rsi, r13
    rsi = v10735;

    // 0x18050a7f2: mov r12, r13
    r12 = v10735;

    // 0x18050a7f5: xor r12, rsi
    r12 = v10882;

    // 0x18050a7fc: mov rdx, r12
    rdx = v10904;

    // 0x18050a80b: mov r14, r12
    r14 = v10904;

    // 0x18050a826: or r10, r8
    r10 = v10954;

    // 0x18050a83a: mov r8, r13
    r8 = v10735;

    // 0x18050a83d: xor r8, rsi
    r8 = v10979;

    // 0x18050a844: mov rdx, r8
    rdx = v10990;

    // 0x18050a84b: mov rbx, r8
    rbx = v10990;

    // 0x18050a864: mov r8, r10
    r8 = v10961;

    // 0x18050a89a: mov r14, r13
    r14 = v10735;

    // 0x18050a89d: xor r14, rsi
    r14 = v11090;

    // 0x18050a8a4: mov r12, r14
    r12 = v11101;

    // 0x18050a8ab: mov rdx, r14
    rdx = v11101;

    // 0x18050a8c1: shr rdx, cl
    rdx = v11124;

    // 0x18050a8c4: movsd xmm1, qword ptr [rbp - 0xe0]
    zmm1 = t89;

    // 0x18050a8cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9868;

    // 0x18050a8d3: mov r12, qword ptr [rcx]
    r12 = v8951;

    // 0x18050a8dd: mov r12, qword ptr [rcx + 8]
    r12 = v2059;

    // 0x18050a8e8: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x18050a8f0: mov r12, qword ptr [rcx + 0x78]
    r12 = v8302;

    // 0x18050a8fb: mov r12, qword ptr [rcx + 0x80]
    r12 = v9498;

    // 0x18050a909: mov r12, qword ptr [rcx + 0xa0]
    r12 = v2055;

    // 0x18050a917: mov r12, qword ptr [rcx + 0xc8]
    r12 = v2051;

    // 0x18050a930: mov r12, qword ptr [rcx + 0x120]
    r12 = v2058;

    // 0x18050a93e: mov r12, qword ptr [rcx + 0x148]
    r12 = v9693;

    // 0x18050a94c: mov r12, qword ptr [rcx + 0x140]
    r12 = v9764;

    // 0x18050a95a: mov r9, qword ptr [rcx + 0x178]
    r9 = v2057;

    // 0x18050a968: mov r12, qword ptr [rcx + 0x188]
    r12 = v9827;

    // 0x18050a976: mov r12, qword ptr [rcx + 0x180]
    r12 = v9819;

    // 0x18050a999: mov r9, qword ptr [rbp - 0x20]
    r9 = v11030;

    // 0x18050a9b2: mov r12, rcx
    r12 = v11387;

    // 0x18050a9c6: mov rsi, r13
    rsi = v10735;

    // 0x18050a9c9: xor rsi, rax
    rsi = v11402;

    // 0x18050a9d0: mov rdx, rsi
    rdx = v11413;

    // 0x18050a9d7: mov r14, rsi
    r14 = v11413;

    // 0x18050aa08: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10612;

    // 0x18050aa0c: lea rcx, [rcx + r14]
    rcx = t90;

    // 0x18050aa10: mov rcx, qword ptr [rdi + rcx]
    rcx = v6492;

    // 0x18050aa29: mov rcx, r14
    rcx = v11483;

    // 0x18050aa3a: add rcx, r8
    rcx = v11047;

    // 0x18050aa3d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10689;

    // 0x18050aa4f: mov rax, qword ptr [rbp - 0x90]
    rax = v11290;

    // 0x18050aa5a: mov rax, r13
    rax = v10735;

    // 0x18050aa60: mov rcx, r14
    rcx = v11483;

    // 0x18050aa63: sub rcx, r13
    rcx = v11575;

    // 0x18050aa66: mov r8, r13
    r8 = v10735;

    // 0x18050aa6d: add rcx, rax
    rcx = v11567;

    // 0x18050aa7a: mov r15, qword ptr [rbp - 0x98]
    r15 = v10267;

    // 0x18050aa99: mov r13, rsi
    r13 = v11544;

    // 0x18050aaa4: mov r10, r8
    r10 = v11585;

    // 0x18050aaba: mov rsi, rdx
    rsi = v11675;

    // 0x18050aac1: or rax, rsi
    rax = v11651;

    // 0x18050aad2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10826;

    // 0x18050aae9: or rax, rsi
    rax = v11735;

    // 0x18050aaec: mov rcx, r14
    rcx = v11483;

    // 0x18050aaf9: add rcx, rax
    rcx = v11759;

    // 0x18050ab03: mov r8, r15
    r8 = v11601;

    // 0x18050ab28: or rax, rsi
    rax = v11806;

    // 0x18050ab37: mov r15, rbx
    r15 = v11716;

    // 0x18050ab58: or rax, rsi
    rax = v11891;

    // 0x18050ab5b: mov rcx, r14
    rcx = v11483;

    // 0x18050ab61: mov rdx, rbx
    rdx = v11876;

    // 0x18050ab6b: add rcx, rax
    rcx = v11917;

    // 0x18050ab72: mov rbx, r8
    rbx = v11785;

    // 0x18050ab84: mov r8, rdx
    r8 = v11915;

    // 0x18050aba2: mov rsi, rdx
    rsi = v12008;

    // 0x18050aba9: or rax, rsi
    rax = v11984;

    // 0x18050abc4: or rax, rsi
    rax = v12064;

    // 0x18050abc7: mov rcx, r14
    rcx = v11483;

    // 0x18050abd4: add rcx, rax
    rcx = v12088;

    // 0x18050ac19: or rdi, rax
    rdi = v12143;

    // 0x18050ac44: or rdi, rax
    rdi = v12233;

    // 0x18050ac4e: mov rcx, rdi
    rcx = v12240;

    // 0x18050ac54: mov rax, r14
    rax = v11483;

    // 0x18050ac5e: mov r15, r9
    r15 = v11525;

    // 0x18050ac61: add rax, rcx
    rax = v12260;

    // 0x18050ac68: mov r9, r13
    r9 = v11632;

    // 0x18050ac78: mov r13, rbx
    r13 = v11941;

    // 0x18050ac9c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11647;

    // 0x18050acb8: or rcx, r11
    rcx = v12368;

    // 0x18050accc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10826;

    // 0x18050acea: or rcx, rdx
    rcx = v12457;

    // 0x18050aced: mov rax, r14
    rax = v11483;

    // 0x18050acf6: mov rbx, r15
    rbx = v12282;

    // 0x18050acfd: add rax, rcx
    rax = v12488;

    // 0x18050ad00: mov r15, r9
    r15 = v12296;

    // 0x18050ad3d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10265;

    // 0x18050ad4f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10486;

    // 0x18050ad61: add rax, rcx
    rax = v12632;

    // 0x18050adaf: add rax, rcx
    rax = v12721;

    // 0x18050adb2: mov rbx, rax
    rbx = v12733;

    // 0x18050adbf: mov r12, r13
    r12 = v12307;

    // 0x18050ade4: mov r13, qword ptr [rbp - 0x48]
    r13 = v11647;

    // 0x18050ade8: mov rdi, r13
    rdi = v12785;

    // 0x18050adeb: xor rdi, rax
    rdi = v12783;

    // 0x18050adf2: mov rsi, rdi
    rsi = v12796;

    // 0x18050ae02: mov r8, rdi
    r8 = v12796;

    // 0x18050ae20: mov r9, r13
    r9 = v12785;

    // 0x18050ae23: xor r9, rdi
    r9 = v12857;

    // 0x18050ae2a: mov rsi, r9
    rsi = v12868;

    // 0x18050ae31: mov rax, r9
    rax = v12868;

    // 0x18050ae5f: mov r9, r13
    r9 = v12785;

    // 0x18050ae62: xor r9, r8
    r9 = v12929;

    // 0x18050ae69: mov rsi, r9
    rsi = v12940;

    // 0x18050ae70: mov r10, r9
    r10 = v12940;

    // 0x18050ae9e: mov r10, r13
    r10 = v12785;

    // 0x18050aea1: xor r10, r9
    r10 = v13000;

    // 0x18050aea8: mov rsi, r10
    rsi = v13011;

    // 0x18050aeaf: mov r11, r10
    r11 = v13011;

    // 0x18050aeed: mov r9, r13
    r9 = v12785;

    // 0x18050aef0: xor r9, r8
    r9 = v13102;

    // 0x18050aef7: mov rsi, r9
    rsi = v13113;

    // 0x18050aefe: mov r10, r9
    r10 = v13113;

    // 0x18050af34: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10307;

    // 0x18050af4b: sub r13, rdi
    r13 = v13211;

    // 0x18050af58: mov r11, qword ptr [rbp - 0x30]
    r11 = v10555;

    // 0x18050af5c: mov r10, r11
    r10 = v13223;

    // 0x18050af66: mov rsi, r10
    rsi = v13234;

    // 0x18050af76: mov r8, r10
    r8 = v13234;

    // 0x18050af8e: add r13, rdi
    r13 = v13196;

    // 0x18050afa2: mov r9, r11
    r9 = v13223;

    // 0x18050afac: mov rsi, r9
    rsi = v13331;

    // 0x18050afb3: mov r10, r9
    r10 = v13331;

    // 0x18050afc7: mov rax, r14
    rax = v13200;

    // 0x18050afd9: sub r15, r13
    r15 = v13386;

    // 0x18050affd: mov rbx, rsi
    rbx = v13437;

    // 0x18050b011: mov r9, r11
    r9 = v13223;

    // 0x18050b01b: mov rsi, r9
    rsi = v13463;

    // 0x18050b022: mov r10, r9
    r10 = v13463;

    // 0x18050b058: mov r9, r11
    r9 = v13223;

    // 0x18050b062: mov rsi, r9
    rsi = v13541;

    // 0x18050b069: mov r10, r9
    r10 = v13541;

    // 0x18050b0ac: mov rax, r11
    rax = v13223;

    // 0x18050b0b6: mov rsi, rax
    rsi = v13647;

    // 0x18050b0bd: mov r10, rax
    r10 = v13647;

    // 0x18050b0db: mov rcx, r10
    rcx = v13691;

    // 0x18050b0de: sub rcx, r13
    rcx = v13709;

    // 0x18050b0e1: sub rcx, r15
    rcx = v13711;

    // 0x18050b0f1: mov r10, rax
    r10 = v13729;

    // 0x18050b0fe: mov r12, qword ptr [rbp - 0x48]
    r12 = v11647;

    // 0x18050b102: mov r8, r12
    r8 = v13741;

    // 0x18050b105: xor r8, rsi
    r8 = v13739;

    // 0x18050b10c: mov rdx, r8
    rdx = v13752;

    // 0x18050b113: mov rax, r8
    rax = v13752;

    // 0x18050b133: mov rdx, rax
    rdx = v13798;

    // 0x18050b14b: mov rax, qword ptr [rbp - 0x98]
    rax = v10267;

    // 0x18050b154: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10689;

    // 0x18050b169: mov rsi, r10
    rsi = v13838;

    // 0x18050b17a: add rdi, r13
    rdi = v13301;

    // 0x18050b187: sub r10, rdi
    r10 = v13900;

    // 0x18050b195: mov rcx, rdx
    rcx = v13805;

    // 0x18050b198: sub rcx, r13
    rcx = v13927;

    // 0x18050b19b: sub rcx, r15
    rcx = v13929;

    // 0x18050b19e: sub rcx, rsi
    rcx = v13937;

    // 0x18050b1a1: sub rcx, r10
    rcx = v13945;

    // 0x18050b1bb: mov rbx, r12
    rbx = v13741;

    // 0x18050b1be: mov rsi, r12
    rsi = v13741;

    // 0x18050b1c1: xor rbx, rax
    rbx = v13971;

    // 0x18050b1c8: mov rdx, rbx
    rdx = v13984;

    // 0x18050b1cf: mov r11, rbx
    r11 = v13984;

    // 0x18050b1f1: mov rbx, r12
    rbx = v13741;

    // 0x18050b1f4: xor rbx, rax
    rbx = v14030;

    // 0x18050b1fb: mov rdx, rbx
    rdx = v14041;

    // 0x18050b202: mov r12, rbx
    r12 = v14041;

    // 0x18050b217: mov rax, qword ptr [rbp - 0x10]
    rax = v12496;

    // 0x18050b222: mov r9, r8
    r9 = v13846;

    // 0x18050b251: mov rbx, rsi
    rbx = v13975;

    // 0x18050b254: xor rbx, rax
    rbx = v14146;

    // 0x18050b25b: mov rdx, rbx
    rdx = v14157;

    // 0x18050b262: mov r12, rbx
    r12 = v14157;

    // 0x18050b2a5: mov rax, rsi
    rax = v13975;

    // 0x18050b2a8: mov r8, rsi
    r8 = v13975;

    // 0x18050b2ab: xor rax, r12
    rax = v14245;

    // 0x18050b2b2: mov rsi, rax
    rsi = v14258;

    // 0x18050b2b9: mov rdx, rax
    rdx = v14258;

    // 0x18050b2c7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12764;

    // 0x18050b2d2: mov r15, qword ptr [rbp - 0x80]
    r15 = v13071;

    // 0x18050b2f6: mov r12, rcx
    r12 = v14343;

    // 0x18050b30a: mov rsi, r8
    rsi = v14249;

    // 0x18050b30d: xor rsi, rax
    rsi = v14358;

    // 0x18050b314: mov rdx, rsi
    rdx = v14369;

    // 0x18050b31b: mov r15, rsi
    r15 = v14369;

    // 0x18050b331: mov rdx, rcx
    rdx = v14411;

    // 0x18050b342: mov rax, r15
    rax = v14431;

    // 0x18050b345: sub rax, qword ptr [rbp - 0x108]
    rax = v14449;

    // 0x18050b34c: sub rax, qword ptr [rbp - 0x100]
    rax = v14451;

    // 0x18050b353: sub rax, qword ptr [rbp - 0xf8]
    rax = v14459;

    // 0x18050b35a: sub rax, r10
    rax = v14467;

    // 0x18050b35d: sub rax, r14
    rax = v14475;

    // 0x18050b36d: add rdi, qword ptr [rbp - 0xd8]
    rdi = v11147;

    // 0x18050b374: add rdi, r10
    rdi = v14501;

    // 0x18050b377: add rdi, r14
    rdi = v14509;

    // 0x18050b38f: add rax, rcx
    rax = v14527;

    // 0x18050b392: mov rcx, rax
    rcx = v14550;

    // 0x18050b39c: mov r10, qword ptr [rbp - 0x98]
    r10 = v10267;

    // 0x18050b3b0: or r15, qword ptr [rbp - 0x160]
    r15 = v10646;

    // 0x18050b3b7: mov r11, qword ptr [rbp - 0x70]
    r11 = v9868;

    // 0x18050b3be: or rdx, qword ptr [rbp - 0x10]
    rdx = v14087;

    // 0x18050b3c2: or r15, rdx
    r15 = v14586;

    // 0x18050b3c5: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10517;

    // 0x18050b3cc: imul rcx, r15
    rcx = v14620;

    // 0x18050b3d0: add rcx, qword ptr [rbp - 0x58]
    rcx = t91;

    // 0x18050b3d8: mov r9, qword ptr [rbp - 0x150]
    r9 = v11186;

    // 0x18050b3df: mov rdi, qword ptr [rbp - 0x148]
    rdi = v11251;

    // 0x18050b3e6: sub r9, rdi
    r9 = t92;

    // 0x18050b3e9: mov r13, qword ptr [rbp - 0x28]
    r13 = v13178;

    // 0x18050b3ed: or r13, qword ptr [rbp - 0x60]
    r13 = v13284;

    // 0x18050b3f1: mov rsi, r13
    rsi = v14659;

    // 0x18050b3f8: add rdi, rsi
    rdi = v14647;

    // 0x18050b3fb: mov r8, qword ptr [rbp - 0x168]
    r8 = v10589;

    // 0x18050b402: sub r8, rdi
    r8 = t93;

    // 0x18050b405: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13396;

    // 0x18050b40d: add rsi, r8
    rsi = v14692;

    // 0x18050b410: sub r9, rsi
    r9 = v14649;

    // 0x18050b413: add r8, rdi
    r8 = v14672;

    // 0x18050b416: mov rdi, r9
    rdi = v14704;

    // 0x18050b419: mov r12, qword ptr [rbp - 0x30]
    r12 = v13820;

    // 0x18050b421: mov rax, qword ptr [rbp - 0x40]
    rax = v11238;

    // 0x18050b425: mov rsi, qword ptr [rbp - 0x130]
    rsi = v12240;

    // 0x18050b42f: imul rax, r15
    rax = v14732;

    // 0x18050b43a: sub rsi, r8
    rsi = t94;

    // 0x18050b43d: sub rsi, rdi
    rsi = v14763;

    // 0x18050b440: sub r9, rdi
    r9 = v14704;

    // 0x18050b443: add r8, rdi
    r8 = v14712;

    // 0x18050b446: mov rax, qword ptr [rbp - 0x18]
    rax = v13910;

    // 0x18050b44e: sub r9, rsi
    r9 = v14779;

    // 0x18050b451: add r8, rsi
    r8 = v14787;

    // 0x18050b458: add r8, r9
    r8 = v14809;

    // 0x18050b469: mov r11, r10
    r11 = v14571;

    // 0x18050b46f: mov r14, qword ptr [rbp - 0x178]
    r14 = v11199;

    // 0x18050b476: sub r14, rdi
    r14 = t95;

    // 0x18050b483: add r14, rsi
    r14 = t96;

    // 0x18050b486: mov r8, r13
    r8 = v14659;

    // 0x18050b48d: add rdi, r8
    rdi = v14844;

    // 0x18050b490: mov rbx, qword ptr [rbp - 0x180]
    rbx = v11160;

    // 0x18050b497: sub rbx, rdi
    rbx = t97;

    // 0x18050b49a: add rbx, rsi
    rbx = t98;

    // 0x18050b4a1: add r8, rbx
    r8 = v14903;

    // 0x18050b4a4: sub r14, r8
    r14 = v14863;

    // 0x18050b4a7: mov rsi, r14
    rsi = v14915;

    // 0x18050b4bb: mov r12, qword ptr [rbp - 0x188]
    r12 = v11212;

    // 0x18050b4c2: sub r12, r8
    r12 = t99;

    // 0x18050b4d5: sub r8, rbx
    r8 = v14958;

    // 0x18050b4d8: sub r8, rsi
    r8 = v14966;

    // 0x18050b4ec: sub r14, rsi
    r14 = v14915;

    // 0x18050b4ef: sub r14, r10
    r14 = v14996;

    // 0x18050b4f6: add rbx, rdi
    rbx = v14877;

    // 0x18050b4f9: add rbx, rsi
    rbx = v15016;

    // 0x18050b4fc: add rbx, r10
    rbx = v15024;

    // 0x18050b50c: add rdx, r14
    rdx = v15042;

    // 0x18050b50f: mov r14, qword ptr [rbp - 0x70]
    r14 = v9868;

    // 0x18050b524: add rdx, r12
    rdx = t100;

    // 0x18050b527: imul rdx, r15
    rdx = v15073;

    // 0x18050b52b: add r9, rdx
    r9 = t101;

    // 0x18050b535: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10263;

    // 0x18050b53c: mov rdx, rdi
    rdx = v15104;

    // 0x18050b53f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v10446;

    // 0x18050b549: or r13, rcx
    r13 = v14690;

    // 0x18050b55e: mov rbx, rdi
    rbx = v15104;

    // 0x18050b561: lea rdi, [r12 + r13]
    rdi = v15108;

    // 0x18050b568: mov r10, qword ptr [rbp - 0x30]
    r10 = v13820;

    // 0x18050b570: mov r8, qword ptr [rbp - 0x10]
    r8 = v14087;

    // 0x18050b574: or r8, rax
    r8 = v14795;

    // 0x18050b577: mov r9, qword ptr [rbp - 0x48]
    r9 = v11647;

    // 0x18050b57e: sub r9, rsi
    r9 = v15164;

    // 0x18050b585: add rdi, rsi
    rdi = v15137;

    // 0x18050b588: add rsi, r13
    rsi = v15125;

    // 0x18050b58b: sub rdx, rsi
    rdx = v15110;

    // 0x18050b58e: add rdi, r9
    rdi = v15184;

    // 0x18050b591: sub rdx, r9
    rdx = v15200;

    // 0x18050b599: add rdx, rdi
    rdx = v15208;

    // 0x18050b5a3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11225;

    // 0x18050b5aa: sub rdx, qword ptr [rbp - 0x138]
    rdx = t102;

    // 0x18050b5bb: add rcx, rdx
    rcx = t103;

    // 0x18050b5be: imul rcx, r15
    rcx = v15259;

    // 0x18050b5c2: add rcx, qword ptr [rbp - 0x140]
    rcx = t104;

    // 0x18050b5d0: mov rax, qword ptr [rbp - 0x40]
    rax = v14744;

    // 0x18050b5db: imul r15, qword ptr [rbp - 0x1c0]
    r15 = v10536;

    // 0x18050b5e3: add r15, qword ptr [rbp - 0x58]
    r15 = t105;

    // 0x18050b5e7: mov r9, qword ptr [rbp - 0x198]
    r9 = v11277;

    // 0x18050b5ee: sub r9, r12
    r9 = t106;

    // 0x18050b5f1: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v11264;

    // 0x18050b5f8: sbb rdi, rbx
    rdi = t107;

    // 0x18050b5fb: mov r13, rbx
    r13 = v15135;

    // 0x18050b616: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10307;

    // 0x18050b620: mov rcx, r11
    rcx = v15368;

    // 0x18050b62a: mov r11, qword ptr [rbp - 0x118]
    r11 = v13437;

    // 0x18050b634: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11387;

    // 0x18050b641: mov rax, qword ptr [rbp - 0xa0]
    rax = v10689;

    // 0x18050b652: mov r14, rdx
    r14 = v15415;

    // 0x18050b667: mov rbx, qword ptr [rbp - 0x110]
    rbx = v14343;

    // 0x18050b679: or rsi, qword ptr [rbp - 0x28]
    rsi = v13178;

    // 0x18050b67d: or rsi, r11
    rsi = v15388;

    // 0x18050b680: mov rax, r8
    rax = v15435;

    // 0x18050b683: or rax, r14
    rax = v15422;

    // 0x18050b686: or rax, rbx
    rax = v15460;

    // 0x18050b689: or rax, rsi
    rax = v15476;

    // 0x18050b690: mov rcx, rdi
    rcx = v15506;

    // 0x18050b696: mov rdi, rdx
    rdi = v15513;

    // 0x18050b699: add rdi, rcx
    rdi = v15510;

    // 0x18050b69c: add rax, r12
    rax = v15108;

    // 0x18050b6a6: mov r11, qword ptr [rbp - 0x48]
    r11 = v11647;

    // 0x18050b6aa: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v11489;

    // 0x18050b6b1: sub rcx, r11
    rcx = v15556;

    // 0x18050b6c7: sub r9, rcx
    r9 = v15572;

    // 0x18050b6d2: add rcx, r9
    rcx = v15584;

    // 0x18050b6d8: mov rdx, rcx
    rdx = v15598;

    // 0x18050b6db: sub rdx, r11
    rdx = v15606;

    // 0x18050b6de: add rdx, qword ptr [rbp - 0x68]
    rdx = v12764;

    // 0x18050b6f0: add r9, rax
    r9 = v15588;

    // 0x18050b6f8: sub rcx, rdx
    rcx = v15598;

    // 0x18050b6fb: add r9, rdx
    r9 = v15638;

    // 0x18050b6fe: add r10, rcx
    r10 = v15642;

    // 0x18050b701: mov r15, qword ptr [rbp - 0x10]
    r15 = v14087;

    // 0x18050b709: sub rcx, r10
    rcx = v15642;

    // 0x18050b70c: add r9, r10
    r9 = v15668;

    // 0x18050b714: add r9, rcx
    r9 = v15688;

    // 0x18050b717: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v11316;

    // 0x18050b71e: sub r14, r13
    r14 = v15700;

    // 0x18050b721: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v11303;

    // 0x18050b728: sbb r12, 0
    r12 = t108;

    // 0x18050b72c: mov r10, rsi
    r10 = v15476;

    // 0x18050b733: mov rax, rsi
    rax = v15476;

    // 0x18050b739: mov rcx, rax
    rcx = v15728;

    // 0x18050b73c: mov r11, rdx
    r11 = v15729;

    // 0x18050b73f: or r11, r10
    r11 = v15722;

    // 0x18050b742: mov rsi, rax
    rsi = v15728;

    // 0x18050b745: mov rax, r13
    rax = v15335;

    // 0x18050b748: add rsi, r13
    rsi = v15335;

    // 0x18050b74e: mov r13, qword ptr [rbp - 0x70]
    r13 = v9868;

    // 0x18050b759: mov rdi, qword ptr [rbp - 0x158]
    rdi = v12318;

    // 0x18050b760: sub rdi, rax
    rdi = v15777;

    // 0x18050b763: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12337;

    // 0x18050b76a: sbb rdx, 0
    rdx = v15787;

    // 0x18050b76e: sub rdi, rcx
    rdi = v15779;

    // 0x18050b771: sbb rdx, r11
    rdx = v15789;

    // 0x18050b77c: add rsi, rdi
    rsi = v15817;

    // 0x18050b782: or rbx, qword ptr [rbp - 0xa8]
    rbx = v15415;

    // 0x18050b789: sub r14, rcx
    r14 = v15702;

    // 0x18050b78c: mov rax, r12
    rax = v15712;

    // 0x18050b78f: sbb rax, r11
    rax = t109;

    // 0x18050b792: mov r12, r13
    r12 = v15764;

    // 0x18050b795: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15527;

    // 0x18050b7a0: sub r14, rdi
    r14 = v15844;

    // 0x18050b7a3: sbb rax, rdx
    rax = t110;

    // 0x18050b7b5: add r14, rsi
    r14 = v15821;

    // 0x18050b7d3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11147;

    // 0x18050b7dd: mov r8, qword ptr [rbp - 0x30]
    r8 = v13820;

    // 0x18050b7e5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v13798;

    // 0x18050b7ec: sub rdx, rax
    rdx = v15968;

    // 0x18050b800: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14431;

    // 0x18050b804: sub rdx, rax
    rdx = v15992;

    // 0x18050b807: sub rdx, rcx
    rdx = v15994;

    // 0x18050b80a: mov rdi, rdx
    rdi = v16002;

    // 0x18050b81a: add rax, rsi
    rax = v15952;

    // 0x18050b81d: add rax, rcx
    rax = v16022;

    // 0x18050b82d: mov r11, qword ptr [rbp - 0x20]
    r11 = v14418;

    // 0x18050b835: add rcx, rdx
    rcx = v16040;

    // 0x18050b864: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13178;

    // 0x18050b884: add rcx, rdx
    rcx = v16116;

    // 0x18050b88c: sub rdx, rcx
    rdx = v16112;

    // 0x18050b899: add rsi, rdx
    rsi = v16138;

    // 0x18050b8a1: sub rdx, rsi
    rdx = v16130;

    // 0x18050b8ae: add rdi, rdx
    rdi = v16160;

    // 0x18050b8b5: sub rdx, rdi
    rdx = v16152;

    // 0x18050b8c2: add r8, rdx
    r8 = v16182;

    // 0x18050b8ca: sub rdx, r8
    rdx = v16174;

    // 0x18050b8d7: add r9, rdx
    r9 = v16204;

    // 0x18050b8de: sub rdx, r9
    rdx = v16196;

    // 0x18050b8eb: add r10, rdx
    r10 = v16226;

    // 0x18050b8f2: add rax, qword ptr [rbp - 0x78]
    rax = v11173;

    // 0x18050b8f6: add rax, rcx
    rax = v16240;

    // 0x18050b8f9: add rax, rsi
    rax = v16248;

    // 0x18050b8fc: add rax, rdi
    rax = v16256;

    // 0x18050b8ff: add rax, r8
    rax = v16264;

    // 0x18050b902: add rax, r9
    rax = v16272;

    // 0x18050b905: add rax, r10
    rax = v16280;

    // 0x18050b923: pop rbp
    rbp = v10236;

    // 0x1803eb6e4: mov rsp, r12
    rsp = v15862;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14626;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14821;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15050;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15085;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15228;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15271;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9664;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15290;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15307;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15692;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v16356;

    // 0x180185aa0: mov rbx, rcx
    rbx = v16354;

    // 0x180185aad: mov rdx, rcx
    rdx = v16354;

    // 0x180185ab0: imul rdx, rax
    rdx = t111;

    // 0x180185ab4: mov r15, rdx
    r15 = v16506;

    // 0x180185ab7: shr r15, 0x20
    r15 = t112;

    // 0x180185abb: mov rcx, rdx
    rcx = v16506;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t113;

    // 0x180185ac2: shr r15, cl
    r15 = t114;

    // 0x180185ac5: xor r15, rdx
    r15 = t115;

    // 0x180185ac8: imul r15, rax
    r15 = t116;

    // 0x180185acc: xor r15, rbx
    r15 = t117;

    // 0x180185ad9: imul rax, r15
    rax = t118;

    // 0x180185ae4: neg rax
    rax = t119;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t120;

    // 0x180185b00: neg rax
    rax = t121;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t122;

    // 0x180185b1c: neg rax
    rax = t123;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t124;

    // 0x180185b38: neg rax
    rax = t125;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t126;

    // 0x180185b57: xor r8, rbx
    r8 = t127;

    // 0x180185b5a: xor r8, rax
    r8 = t128;

    // 0x180185b67: imul rax, r15
    rax = t129;

    // 0x180185b72: sub r9, rax
    r9 = t130;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t138;
    *(uint8_t*)0x7fff001fee7e = t139;
    *(uint8_t*)0x7fff001fee7d = t140;
    *(uint8_t*)0x7fff001fee7c = t141;
    *(uint8_t*)0x7fff001fee7b = t142;
    *(uint8_t*)0x7fff001fee7a = t143;
    *(uint8_t*)0x7fff001fee79 = t144;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t145;
    *(uint8_t*)0x7fff001fee26 = t146;
    *(uint8_t*)0x7fff001fee25 = t147;
    *(uint8_t*)0x7fff001fee24 = t148;
    *(uint8_t*)0x7fff001fee23 = t149;
    *(uint8_t*)0x7fff001fee22 = t150;
    *(uint8_t*)0x7fff001fee21 = t151;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t152;
    *(uint8_t*)0x7fff001feebe = t153;
    *(uint8_t*)0x7fff001feebd = t154;
    *(uint8_t*)0x7fff001feebc = t155;
    *(uint8_t*)0x7fff001feebb = t156;
    *(uint8_t*)0x7fff001feeba = t157;
    *(uint8_t*)0x7fff001feeb9 = t158;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t159;
    *(uint8_t*)0x7fff001feec6 = t160;
    *(uint8_t*)0x7fff001feec5 = t161;
    *(uint8_t*)0x7fff001feec4 = t162;
    *(uint8_t*)0x7fff001feec3 = t163;
    *(uint8_t*)0x7fff001feec2 = t164;
    *(uint8_t*)0x7fff001feec1 = t165;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t166;
    *(uint8_t*)0x7fff001feee6 = t167;
    *(uint8_t*)0x7fff001feee5 = t168;
    *(uint8_t*)0x7fff001feee4 = t169;
    *(uint8_t*)0x7fff001feee3 = t170;
    *(uint8_t*)0x7fff001feee2 = t171;
    *(uint8_t*)0x7fff001feee1 = t172;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t173;
    *(uint8_t*)0x7fff001feefe = t174;
    *(uint8_t*)0x7fff001feefd = t175;
    *(uint8_t*)0x7fff001feefc = t176;
    *(uint8_t*)0x7fff001feefb = t177;
    *(uint8_t*)0x7fff001feefa = t178;
    *(uint8_t*)0x7fff001feef9 = t179;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t180;
    *(uint8_t*)0x7fff001fef0e = t181;
    *(uint8_t*)0x7fff001fef0d = t182;
    *(uint8_t*)0x7fff001fef0c = t183;
    *(uint8_t*)0x7fff001fef0b = t184;
    *(uint8_t*)0x7fff001fef0a = t185;
    *(uint8_t*)0x7fff001fef09 = t186;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t187;
    *(uint8_t*)0x7fff001fef36 = t188;
    *(uint8_t*)0x7fff001fef35 = t189;
    *(uint8_t*)0x7fff001fef34 = t190;
    *(uint8_t*)0x7fff001fef33 = t191;
    *(uint8_t*)0x7fff001fef32 = t192;
    *(uint8_t*)0x7fff001fef31 = t193;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t201;
    *(uint8_t*)0x7fff001fef7e = t202;
    *(uint8_t*)0x7fff001fef7d = t203;
    *(uint8_t*)0x7fff001fef7c = t204;
    *(uint8_t*)0x7fff001fef7b = t205;
    *(uint8_t*)0x7fff001fef7a = t206;
    *(uint8_t*)0x7fff001fef79 = t207;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t208;
    *(uint8_t*)0x7fff001fefbe = t209;
    *(uint8_t*)0x7fff001fefbd = t210;
    *(uint8_t*)0x7fff001fefbc = t211;
    *(uint8_t*)0x7fff001fefbb = t212;
    *(uint8_t*)0x7fff001fefba = t213;
    *(uint8_t*)0x7fff001fefb9 = t214;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f9e21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815daf41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815daf52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806557f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180655804: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180655825: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c9bb31cf5583071;

    // 0x18065583b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c9bb31cf5583072;

    // 0x180655841: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2838;

    // 0x180655851: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180655861: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x18065586e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180655887: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x18065588b: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655937: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3178;

    // 0x180655941: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18065597e: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x180655994: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3288;

    // 0x1806559a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3306;

    // 0x1806559ed: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3394;

    // 0x1806559fc: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x180655a07: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x180655a21: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd30fa2552a0fa3a3;

    // 0x180655a37: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd30fa2552a0fa3a4;

    // 0x180655a3d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3490;

    // 0x180655a54: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3509;

    // 0x180655a66: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3538;

    // 0x180655a6a: cmp rax, rsi
    *(bytes<0>*)<sym> = v3529;

    // 0x180655b8c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x32afc1a659c549cd;

    // 0x180655ba1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3918;

    // 0x180655bc8: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3970;

    // 0x180655bd3: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v3983;

    // 0x180655bde: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t215;
    *(uint8_t*)0x7fff001fec6e = t216;
    *(uint8_t*)0x7fff001fec6d = t217;
    *(uint8_t*)0x7fff001fec6c = t218;
    *(uint8_t*)0x7fff001fec6b = t219;
    *(uint8_t*)0x7fff001fec6a = t220;
    *(uint8_t*)0x7fff001fec69 = t221;
    *(uint64_t*)0x7fff001fec68 = v3996;

    // 0x180655bec: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t222;
    *(uint8_t*)0x7fff001fec66 = t223;
    *(uint8_t*)0x7fff001fec65 = t224;
    *(uint8_t*)0x7fff001fec64 = t225;
    *(uint8_t*)0x7fff001fec63 = t226;
    *(uint8_t*)0x7fff001fec62 = t227;
    *(uint8_t*)0x7fff001fec61 = t228;
    *(uint64_t*)0x7fff001fec60 = v4009;

    // 0x180655bfa: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t229;
    *(uint8_t*)0x7fff001fec5e = t230;
    *(uint8_t*)0x7fff001fec5d = t231;
    *(uint8_t*)0x7fff001fec5c = t232;
    *(uint8_t*)0x7fff001fec5b = t233;
    *(uint8_t*)0x7fff001fec5a = t234;
    *(uint8_t*)0x7fff001fec59 = t235;
    *(uint64_t*)0x7fff001fec58 = v4022;

    // 0x180655c08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t236;
    *(uint8_t*)0x7fff001fed1e = t237;
    *(uint8_t*)0x7fff001fed1d = t238;
    *(uint8_t*)0x7fff001fed1c = t239;
    *(uint8_t*)0x7fff001fed1b = t240;
    *(uint8_t*)0x7fff001fed1a = t241;
    *(uint8_t*)0x7fff001fed19 = t242;
    *(uint64_t*)0x7fff001fed18 = v4035;

    // 0x180655c16: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t243;
    *(uint8_t*)0x7fff001fec76 = t244;
    *(uint8_t*)0x7fff001fec75 = t245;
    *(uint8_t*)0x7fff001fec74 = t246;
    *(uint8_t*)0x7fff001fec73 = t247;
    *(uint8_t*)0x7fff001fec72 = t248;
    *(uint8_t*)0x7fff001fec71 = t249;
    *(uint64_t*)0x7fff001fec70 = v4048;

    // 0x180655c24: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4061;

    // 0x180655c32: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4074;

    // 0x180655c47: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4089;

    // 0x180655c55: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4102;

    // 0x180655c63: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001fecd7 = t250;
    *(uint8_t*)0x7fff001fecd6 = t251;
    *(uint8_t*)0x7fff001fecd5 = t252;
    *(uint8_t*)0x7fff001fecd4 = t253;
    *(uint8_t*)0x7fff001fecd3 = t254;
    *(uint8_t*)0x7fff001fecd2 = t255;
    *(uint8_t*)0x7fff001fecd1 = t256;
    *(uint64_t*)0x7fff001fecd0 = v4087;

    // 0x180655cdf: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fecd0 = v4234;

    // 0x180655cf0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4281;

    // 0x180655cfa: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4299;

    // 0x180655d10: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655d2a: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655d6f: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4318;

    // 0x180655d84: cmp rax, r15
    *(bytes<0>*)<sym> = v4475;

    // 0x180655ddd: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655df7: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655e22: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180655e36: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4750;

    // 0x180655e60: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4812;

    // 0x180655e68: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4825;

    // 0x180655e84: cmp rcx, r15
    *(bytes<0>*)<sym> = v4846;

    // 0x180655eac: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4917;

    // 0x180655ec2: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x50bdbed5;

    // 0x180655eda: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180655eef: cmp r14d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655f47: cmp r11, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v5101;

    // 0x180655f59: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5133;

    // 0x180655fac: mov qword ptr [rbp - 0x1b8], r11
    *(uint64_t*)0x7fff001fec78 = v5227;

    // 0x180655fbe: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5256;

    // 0x180655fcc: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5275;

    // 0x180655fdc: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180655ff7: cmp r14d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655fff: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5362;

    // 0x180656039: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5424;

    // 0x180656055: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5459;

    // 0x180656073: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x180656080: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x180656090: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x7395a3b57a535d12;

    // 0x180656096: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5542;

    // 0x1806560c7: cmp r11d, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806560df: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18065615b: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5790;

    // 0x18065618a: cmp rcx, rax
    *(bytes<0>*)<sym> = t257;

    // 0x18065618d: adc r14d, 0
    *(bytes<0>*)<sym> = t258;

    // 0x1806561a3: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fecd0 = v5859;

    // 0x1806561ae: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t259;
    *(uint8_t*)0x7fff001fed5e = t260;
    *(uint8_t*)0x7fff001fed5d = t261;
    *(uint8_t*)0x7fff001fed5c = t262;
    *(uint8_t*)0x7fff001fed5b = t263;
    *(uint8_t*)0x7fff001fed5a = t264;
    *(uint8_t*)0x7fff001fed59 = t265;
    *(uint64_t*)0x7fff001fed58 = v5883;

    // 0x1806561eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t266;
    *(uint8_t*)0x7fff001fed4e = t267;
    *(uint8_t*)0x7fff001fed4d = t268;
    *(uint8_t*)0x7fff001fed4c = t269;
    *(uint8_t*)0x7fff001fed4b = t270;
    *(uint8_t*)0x7fff001fed4a = t271;
    *(uint8_t*)0x7fff001fed49 = t272;
    *(uint64_t*)0x7fff001fed48 = v5971;

    // 0x1806561f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t273;
    *(uint8_t*)0x7fff001fed56 = t274;
    *(uint8_t*)0x7fff001fed55 = t275;
    *(uint8_t*)0x7fff001fed54 = t276;
    *(uint8_t*)0x7fff001fed53 = t277;
    *(uint8_t*)0x7fff001fed52 = t278;
    *(uint8_t*)0x7fff001fed51 = t279;
    *(uint64_t*)0x7fff001fed50 = v5990;

    // 0x180656217: mov dword ptr [rcx + r11], eax
    *(uint32_t*)0x7fff001fecc0 = 0x50bdbed5;

    // 0x180656226: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t280;
    *(uint8_t*)0x7fff001fed86 = t281;
    *(uint8_t*)0x7fff001fed85 = t282;
    *(uint8_t*)0x7fff001fed84 = t283;
    *(uint8_t*)0x7fff001fed83 = t284;
    *(uint8_t*)0x7fff001fed82 = t285;
    *(uint8_t*)0x7fff001fed81 = t286;
    *(uint64_t*)0x7fff001fed80 = v6046;

    // 0x180656230: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t287;
    *(uint8_t*)0x7fff001fec8e = t288;
    *(uint8_t*)0x7fff001fec8d = t289;
    *(uint8_t*)0x7fff001fec8c = t290;
    *(uint8_t*)0x7fff001fec8b = t291;
    *(uint8_t*)0x7fff001fec8a = t292;
    *(uint8_t*)0x7fff001fec89 = t293;
    *(uint64_t*)0x7fff001fec88 = v6065;

    // 0x180656248: cmp r8d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x180656261: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180656283: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v6187;

    // 0x180656291: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6207;

    // 0x1806562a4: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v6230;

    // 0x1806562b6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6261;

    // 0x1806562d7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6287;

    // 0x18065637a: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v6492;

    // 0x18065638e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6512;

    // 0x1806563a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd33d0329f1c500e7;

    // 0x1806563a8: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6555;

    // 0x1806563f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9060be059f567c8a;

    // 0x1806563fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v6660;

    // 0x180656407: mov dword ptr [rbp - 0x14c], edi
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180656454: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5084614ed51aad09;

    // 0x18065645a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v6777;

    // 0x180656465: mov dword ptr [rbp - 0x148], r9d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1806564ac: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fecd0 = v6863;

    // 0x1806564ee: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6946;

    // 0x1806564fa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6966;

    // 0x18065651b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7002;

    // 0x180656530: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb3c55dc119c2acd;

    // 0x18065659c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd486e74bcaa178a8;

    // 0x1806565a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7152;

    // 0x1806565f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5292c2ba6d6f6079;

    // 0x1806565fb: mov dword ptr [rbp - 0x144], esi
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180656650: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7363;

    // 0x180656698: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v7450;

    // 0x1806566bd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7491;

    // 0x1806566cb: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v7431;

    // 0x180656750: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7663;

    // 0x180656758: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v7681;

    // 0x180656780: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7727;

    // 0x180656797: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb157d1f8971f2e7a;

    // 0x1806567a0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7768;

    // 0x1806567e6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3dd609b0463791d8;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = t294;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t295;

    // 0x1806567f9: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t296;

    // 0x180656840: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fecdf = t287;
    *(uint8_t*)0x7fff001fecde = t288;
    *(uint8_t*)0x7fff001fecdd = t289;
    *(uint8_t*)0x7fff001fecdc = t290;
    *(uint8_t*)0x7fff001fecdb = t291;
    *(uint8_t*)0x7fff001fecda = t292;
    *(uint8_t*)0x7fff001fecd9 = t293;
    *(uint8_t*)0x7fff001fecd7 = t280;
    *(uint8_t*)0x7fff001fecd6 = t281;
    *(uint8_t*)0x7fff001fecd5 = t282;
    *(uint8_t*)0x7fff001fecd4 = t283;
    *(uint8_t*)0x7fff001fecd3 = t284;
    *(uint8_t*)0x7fff001fecd2 = t285;
    *(uint8_t*)0x7fff001fecd1 = t286;
    *(uint128_t*)0x7fff001fecd0 = v7865;

    // 0x180656864: cmp r14, rax
    *(bytes<0>*)<sym> = 0x69575b62be782fc3;

    // 0x18065687d: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1806568b8: mov qword ptr [rcx + r9], r10
    *(uint64_t*)0x7fff001fecd0 = v8051;

    // 0x1806568c6: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v8075;

    // 0x180656909: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v8166;

    // 0x180656936: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v8216;

    // 0x180656a20: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t297;
    *(uint8_t*)0x7fff001fed2e = t298;
    *(uint8_t*)0x7fff001fed2d = t299;
    *(uint8_t*)0x7fff001fed2c = t300;
    *(uint8_t*)0x7fff001fed2b = t301;
    *(uint8_t*)0x7fff001fed2a = t302;
    *(uint8_t*)0x7fff001fed29 = t303;
    *(uint64_t*)0x7fff001fed28 = v8509;

    // 0x180656a46: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v8155;

    // 0x180656aa0: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v8666;

    // 0x180656aad: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t304;
    *(uint8_t*)0x7fff001fed9e = t305;
    *(uint8_t*)0x7fff001fed9d = t306;
    *(uint8_t*)0x7fff001fed9c = t307;
    *(uint8_t*)0x7fff001fed9b = t308;
    *(uint8_t*)0x7fff001fed9a = t309;
    *(uint8_t*)0x7fff001fed99 = t310;
    *(uint64_t*)0x7fff001fed98 = v8687;

    // 0x180656b06: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v8791;

    // 0x180656b27: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v8833;

    // 0x180656b33: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8853;

    // 0x180656b84: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8951;

    // 0x180656b8f: mov qword ptr [rbx], r8
    *(uint64_t*)0x7fff001fee40 = v8951;

    // 0x180656ba6: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v8932;

    // 0x180656bb8: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t311;
    *(uint8_t*)0x7fff001feebe = t312;
    *(uint8_t*)0x7fff001feebd = t313;
    *(uint8_t*)0x7fff001feebc = t314;
    *(uint8_t*)0x7fff001feebb = t315;
    *(uint8_t*)0x7fff001feeba = t316;
    *(uint8_t*)0x7fff001feeb9 = t317;
    *(uint64_t*)0x7fff001feeb8 = v8302;

    // 0x180656bd7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v9069;

    // 0x180656bf5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t318;
    *(uint8_t*)0x7fff001fed0e = t319;
    *(uint8_t*)0x7fff001fed0d = t320;
    *(uint8_t*)0x7fff001fed0c = t321;
    *(uint8_t*)0x7fff001fed0b = t322;
    *(uint8_t*)0x7fff001fed0a = t323;
    *(uint8_t*)0x7fff001fed09 = t324;
    *(uint64_t*)0x7fff001fed08 = v9129;

    // 0x180656bff: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t325;
    *(uint8_t*)0x7fff001fed06 = t326;
    *(uint8_t*)0x7fff001fed05 = t327;
    *(uint8_t*)0x7fff001fed04 = t328;
    *(uint8_t*)0x7fff001fed03 = t329;
    *(uint8_t*)0x7fff001fed02 = t330;
    *(uint8_t*)0x7fff001fed01 = t331;
    *(uint64_t*)0x7fff001fed00 = v9148;

    // 0x180656cda: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t332;
    *(uint8_t*)0x7fff001fecfe = t333;
    *(uint8_t*)0x7fff001fecfd = t334;
    *(uint8_t*)0x7fff001fecfc = t335;
    *(uint8_t*)0x7fff001fecfb = t336;
    *(uint8_t*)0x7fff001fecfa = t337;
    *(uint8_t*)0x7fff001fecf9 = t338;
    *(uint64_t*)0x7fff001fecf8 = v9406;

    // 0x180656d04: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t339;
    *(uint8_t*)0x7fff001fedfe = t340;
    *(uint8_t*)0x7fff001fedfd = t341;
    *(uint8_t*)0x7fff001fedfc = t342;
    *(uint8_t*)0x7fff001fedfb = t343;
    *(uint8_t*)0x7fff001fedfa = t344;
    *(uint8_t*)0x7fff001fedf9 = t345;
    *(uint64_t*)0x7fff001fedf8 = v9433;

    // 0x180656d22: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t346;
    *(uint8_t*)0x7fff001feec6 = t347;
    *(uint8_t*)0x7fff001feec5 = t348;
    *(uint8_t*)0x7fff001feec4 = t349;
    *(uint8_t*)0x7fff001feec3 = t350;
    *(uint8_t*)0x7fff001feec2 = t351;
    *(uint8_t*)0x7fff001feec1 = t352;
    *(uint64_t*)0x7fff001feec0 = v9498;

    // 0x180656d82: mov qword ptr [r11 + 0xb8], r15
    *(uint64_t*)0x7fff001feef8 = v9635;

    // 0x180656d97: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v9664;

    // 0x180656dad: mov qword ptr [r11 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t360;
    *(uint8_t*)0x7fff001fef8e = t361;
    *(uint8_t*)0x7fff001fef8d = t362;
    *(uint8_t*)0x7fff001fef8c = t363;
    *(uint8_t*)0x7fff001fef8b = t364;
    *(uint8_t*)0x7fff001fef8a = t365;
    *(uint8_t*)0x7fff001fef89 = t366;
    *(uint64_t*)0x7fff001fef88 = v9693;

    // 0x180656dd9: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t367;
    *(uint8_t*)0x7fff001fef86 = t368;
    *(uint8_t*)0x7fff001fef85 = t369;
    *(uint8_t*)0x7fff001fef84 = t370;
    *(uint8_t*)0x7fff001fef83 = t371;
    *(uint8_t*)0x7fff001fef82 = t372;
    *(uint8_t*)0x7fff001fef81 = t373;
    *(uint64_t*)0x7fff001fef80 = v9764;

    // 0x180656dfe: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v9362;

    // 0x180656e05: mov qword ptr [r11 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t374;
    *(uint8_t*)0x7fff001fefce = t375;
    *(uint8_t*)0x7fff001fefcd = t376;
    *(uint8_t*)0x7fff001fefcc = t377;
    *(uint8_t*)0x7fff001fefcb = t378;
    *(uint8_t*)0x7fff001fefca = t379;
    *(uint8_t*)0x7fff001fefc9 = t380;
    *(uint64_t*)0x7fff001fefc8 = v9827;

    // 0x180656e0c: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t381;
    *(uint8_t*)0x7fff001fefc6 = t382;
    *(uint8_t*)0x7fff001fefc5 = t383;
    *(uint8_t*)0x7fff001fefc4 = t384;
    *(uint8_t*)0x7fff001fefc3 = t385;
    *(uint8_t*)0x7fff001fefc2 = t386;
    *(uint8_t*)0x7fff001fefc1 = t387;
    *(uint64_t*)0x7fff001fefc0 = v9819;

    // 0x180656e8c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9976;

    // 0x180656ea8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10005;

    // 0x18050a5ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t388;
    *(uint8_t*)0x7fff001fee36 = t389;
    *(uint8_t*)0x7fff001fee35 = t390;
    *(uint8_t*)0x7fff001fee34 = t391;
    *(uint8_t*)0x7fff001fee33 = t392;
    *(uint8_t*)0x7fff001fee32 = t393;
    *(uint8_t*)0x7fff001fee31 = t394;
    *(uint64_t*)0x7fff001fee30 = v10236;

    // 0x18050a626: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeaf60b3331dfb247;

    // 0x18050a638: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xeaf60b3331dfb248;

    // 0x18050a63f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10307;

    // 0x18050a66d: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10265;

    // 0x18050a67e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10263;

    // 0x18050a699: cmp rdi, rsi
    *(bytes<0>*)<sym> = v10407;

    // 0x18050a6a6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10446;

    // 0x18050a6ba: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v10466;

    // 0x18050a6cb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10486;

    // 0x18050a6dd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t395;
    *(uint8_t*)0x7fff001fecc6 = t396;
    *(uint8_t*)0x7fff001fecc5 = t397;
    *(uint8_t*)0x7fff001fecc4 = t398;
    *(uint8_t*)0x7fff001fecc3 = t399;
    *(uint8_t*)0x7fff001fecc2 = t400;
    *(uint8_t*)0x7fff001fecc1 = t401;
    *(uint64_t*)0x7fff001fecc0 = v10517;

    // 0x18050a6ec: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t402;
    *(uint8_t*)0x7fff001fec76 = t403;
    *(uint8_t*)0x7fff001fec75 = t404;
    *(uint8_t*)0x7fff001fec74 = t405;
    *(uint8_t*)0x7fff001fec73 = t406;
    *(uint8_t*)0x7fff001fec72 = t407;
    *(uint8_t*)0x7fff001fec71 = t408;
    *(uint64_t*)0x7fff001fec70 = v10536;

    // 0x18050a6fb: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10555;

    // 0x18050a702: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x3;
    *(uint8_t*)0x7fff001fede6 = 0xd1;
    *(uint8_t*)0x7fff001fede5 = 0x90;
    *(uint8_t*)0x7fff001fede4 = 0xbb;
    *(uint32_t*)0x7fff001fede4 = 0x3d190bb;

    // 0x18050a710: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t409;
    *(uint8_t*)0x7fff001fecce = t410;
    *(uint8_t*)0x7fff001feccd = t411;
    *(uint8_t*)0x7fff001feccc = t412;
    *(uint8_t*)0x7fff001feccb = t413;
    *(uint8_t*)0x7fff001fecca = t414;
    *(uint8_t*)0x7fff001fecc9 = t415;
    *(uint64_t*)0x7fff001fecc8 = v10589;

    // 0x18050a728: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v10612;

    // 0x18050a738: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d14bf11d0b8ea73;

    // 0x18050a73f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10646;

    // 0x18050a752: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8d14bf11d0b8ea74;

    // 0x18050a758: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x62;
    *(uint8_t*)0x7fff001fed9e = 0xb0;
    *(uint8_t*)0x7fff001fed9d = 0x4a;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x88;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0xb2;
    *(uint64_t*)0x7fff001fed98 = v10267;

    // 0x18050a763: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10689;

    // 0x18050a792: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18050a7a8: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18050a7ad: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a7c9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10826;

    // 0x18050a7d0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a7ee: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v9868;

    // 0x18050a860: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11030;

    // 0x18050a87a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6035887978d84d59;

    // 0x18050a889: mov dword ptr [rbp - 0xbc], r15d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18050a8c4: movsd xmm1, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t423;

    // 0x18050a8d6: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0x75;
    *(uint8_t*)0x7fff001fed5d = 0xdd;
    *(uint8_t*)0x7fff001fed5c = 0x12;
    *(uint8_t*)0x7fff001fed5b = 0x64;
    *(uint8_t*)0x7fff001fed5a = 0xc6;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v11147;

    // 0x18050a8e1: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t424;
    *(uint8_t*)0x7fff001fecb6 = t425;
    *(uint8_t*)0x7fff001fecb5 = t426;
    *(uint8_t*)0x7fff001fecb4 = t427;
    *(uint8_t*)0x7fff001fecb3 = t428;
    *(uint8_t*)0x7fff001fecb2 = t429;
    *(uint8_t*)0x7fff001fecb1 = t430;
    *(uint64_t*)0x7fff001fecb0 = v11160;

    // 0x18050a8ec: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v11173;

    // 0x18050a8f4: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v11186;

    // 0x18050a902: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = t438;
    *(uint8_t*)0x7fff001fecbe = t439;
    *(uint8_t*)0x7fff001fecbd = t440;
    *(uint8_t*)0x7fff001fecbc = t441;
    *(uint8_t*)0x7fff001fecbb = t442;
    *(uint8_t*)0x7fff001fecba = t443;
    *(uint8_t*)0x7fff001fecb9 = t444;
    *(uint64_t*)0x7fff001fecb8 = v11199;

    // 0x18050a910: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = t445;
    *(uint8_t*)0x7fff001fecae = t446;
    *(uint8_t*)0x7fff001fecad = t447;
    *(uint8_t*)0x7fff001fecac = t448;
    *(uint8_t*)0x7fff001fecab = t449;
    *(uint8_t*)0x7fff001fecaa = t450;
    *(uint8_t*)0x7fff001feca9 = t451;
    *(uint64_t*)0x7fff001feca8 = v11212;

    // 0x18050a91e: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = t452;
    *(uint8_t*)0x7fff001feca6 = t453;
    *(uint8_t*)0x7fff001feca5 = t454;
    *(uint8_t*)0x7fff001feca4 = t455;
    *(uint8_t*)0x7fff001feca3 = t456;
    *(uint8_t*)0x7fff001feca2 = t457;
    *(uint8_t*)0x7fff001feca1 = t458;
    *(uint64_t*)0x7fff001feca0 = v11225;

    // 0x18050a92c: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v11238;

    // 0x18050a937: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v11251;

    // 0x18050a945: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = t466;
    *(uint8_t*)0x7fff001fec96 = t467;
    *(uint8_t*)0x7fff001fec95 = t468;
    *(uint8_t*)0x7fff001fec94 = t469;
    *(uint8_t*)0x7fff001fec93 = t470;
    *(uint8_t*)0x7fff001fec92 = t471;
    *(uint8_t*)0x7fff001fec91 = t472;
    *(uint64_t*)0x7fff001fec90 = v11264;

    // 0x18050a953: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t473;
    *(uint8_t*)0x7fff001fec9e = t474;
    *(uint8_t*)0x7fff001fec9d = t475;
    *(uint8_t*)0x7fff001fec9c = t476;
    *(uint8_t*)0x7fff001fec9b = t477;
    *(uint8_t*)0x7fff001fec9a = t478;
    *(uint8_t*)0x7fff001fec99 = t479;
    *(uint64_t*)0x7fff001fec98 = v11277;

    // 0x18050a961: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t480;
    *(uint8_t*)0x7fff001feda6 = t481;
    *(uint8_t*)0x7fff001feda5 = t482;
    *(uint8_t*)0x7fff001feda4 = t483;
    *(uint8_t*)0x7fff001feda3 = t484;
    *(uint8_t*)0x7fff001feda2 = t485;
    *(uint8_t*)0x7fff001feda1 = t486;
    *(uint64_t*)0x7fff001feda0 = v11290;

    // 0x18050a96f: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = t487;
    *(uint8_t*)0x7fff001fec7e = t488;
    *(uint8_t*)0x7fff001fec7d = t489;
    *(uint8_t*)0x7fff001fec7c = t490;
    *(uint8_t*)0x7fff001fec7b = t491;
    *(uint8_t*)0x7fff001fec7a = t492;
    *(uint8_t*)0x7fff001fec79 = t493;
    *(uint64_t*)0x7fff001fec78 = v11303;

    // 0x18050a97d: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = t494;
    *(uint8_t*)0x7fff001fec86 = t495;
    *(uint8_t*)0x7fff001fec85 = t496;
    *(uint8_t*)0x7fff001fec84 = t497;
    *(uint8_t*)0x7fff001fec83 = t498;
    *(uint8_t*)0x7fff001fec82 = t499;
    *(uint8_t*)0x7fff001fec81 = t500;
    *(uint64_t*)0x7fff001fec80 = v11316;

    // 0x18050a98e: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x10;

    // 0x18050a9ac: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xac5579b61fe87f03;

    // 0x18050a9b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11387;

    // 0x18050a9fe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x24438299d2025626;

    // 0x18050aa14: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x15;
    *(uint8_t*)0x7fff001fec8e = 0x74;
    *(uint8_t*)0x7fff001fec8d = 0xe7;
    *(uint8_t*)0x7fff001fec8c = 0xac;
    *(uint8_t*)0x7fff001fec8b = 0x29;
    *(uint8_t*)0x7fff001fec8a = 0xdf;
    *(uint8_t*)0x7fff001fec89 = 0xb2;
    *(uint64_t*)0x7fff001fec88 = v11489;

    // 0x18050aa23: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18050aa56: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v11552;

    // 0x18050aa9c: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed40 = v11620;

    // 0x18050aab0: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050aac6: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ab19: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18050ab32: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ab87: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11647;

    // 0x18050ab98: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050abae: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ac0a: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x20;

    // 0x18050ac1f: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050ac2f: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed40 = v12127;

    // 0x18050ac47: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12240;

    // 0x18050ac8a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x87;
    *(uint8_t*)0x7fff001fecde = 0xdf;
    *(uint8_t*)0x7fff001fecdd = 0xf7;
    *(uint8_t*)0x7fff001fecdc = 0xbb;
    *(uint8_t*)0x7fff001fecdb = 0x3f;
    *(uint8_t*)0x7fff001fecda = 0xa0;
    *(uint8_t*)0x7fff001fecd9 = 0x83;
    *(uint64_t*)0x7fff001fecd8 = v12318;

    // 0x18050ac95: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12337;

    // 0x18050acaa: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x30;

    // 0x18050acbb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050acd3: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x87dff7bb3fa08388;

    // 0x18050ad14: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x58;
    *(uint8_t*)0x7fff001fecfe = 0xe;
    *(uint8_t*)0x7fff001fecfd = 0x5e;
    *(uint8_t*)0x7fff001fecfc = 0x24;
    *(uint8_t*)0x7fff001fecfb = 0x3e;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x57;
    *(uint64_t*)0x7fff001fecf8 = v12518;

    // 0x18050ad28: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x87;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x7;
    *(uint8_t*)0x7fff001fecf4 = 0xbb;
    *(uint8_t*)0x7fff001fecf3 = 0x3f;
    *(uint8_t*)0x7fff001fecf2 = 0x9f;
    *(uint8_t*)0x7fff001fecf1 = 0x8c;
    *(uint64_t*)0x7fff001fecf0 = v12538;

    // 0x18050ad2f: mov qword ptr [rax + r10], rcx
    *(uint64_t*)0x7fff001fed40 = v12538;

    // 0x18050ad48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0xe0;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0xc3;
    *(uint8_t*)0x7fff001feddb = 0xc0;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v12580;

    // 0x18050ad5a: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v12496;

    // 0x18050ad77: mov dword ptr [rax + r10], ecx
    *(uint32_t*)0x7fff001fed40 = 0x40609c78;

    // 0x18050add6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0xdf;
    *(uint8_t*)0x7fff001fedcd = 0xf8;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0xc0;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x2e;
    *(uint64_t*)0x7fff001fedc8 = v12764;

    // 0x18050aed7: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v13071;

    // 0x18050af1f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbe634f1fef4a5993;

    // 0x18050af2c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13178;

    // 0x18050af86: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13284;

    // 0x18050afdf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13396;

    // 0x18050aff6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5187e0098ec6aa7;

    // 0x18050b000: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13437;

    // 0x18050b043: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x207335b7d02d3758;

    // 0x18050b04a: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18050b094: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd083fe8c63855717;

    // 0x18050b09c: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18050b0d4: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x3c;
    *(uint8_t*)0x7fff001fed0e = 0x89;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0x70;
    *(uint8_t*)0x7fff001fed0b = 0x2d;
    *(uint8_t*)0x7fff001fed0a = 0x61;
    *(uint8_t*)0x7fff001fed09 = 0x57;
    *(uint64_t*)0x7fff001fed08 = v13691;

    // 0x18050b136: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x15;
    *(uint8_t*)0x7fff001fed16 = 0x7a;
    *(uint8_t*)0x7fff001fed15 = 0x57;
    *(uint8_t*)0x7fff001fed14 = 0x2a;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0xc6;
    *(uint64_t*)0x7fff001fed10 = v13798;

    // 0x18050b143: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13820;

    // 0x18050b15e: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13409;

    // 0x18050b16c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13838;

    // 0x18050b173: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13301;

    // 0x18050b18d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13910;

    // 0x18050b21e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14087;

    // 0x18050b238: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x82959f01567eb423;

    // 0x18050b241: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18050b28c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6b09b2af2b7220bd;

    // 0x18050b295: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18050b2d6: mov qword ptr [r15 + rsi], rcx
    *(uint8_t*)0x7fff001fed47 = 0x77;
    *(uint8_t*)0x7fff001fed46 = 0xdf;
    *(uint8_t*)0x7fff001fed45 = 0xf8;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xc0;
    *(uint8_t*)0x7fff001fed42 = 0x82;
    *(uint8_t*)0x7fff001fed41 = 0x2e;
    *(uint64_t*)0x7fff001fed40 = v14291;

    // 0x18050b2f0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x63d2b20a0e9f8b45;

    // 0x18050b2f9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14343;

    // 0x18050b33e: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9e;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0xf0;
    *(uint8_t*)0x7fff001fedb4 = 0x6d;
    *(uint8_t*)0x7fff001fedb3 = 0xb6;
    *(uint8_t*)0x7fff001fedb2 = 0xc3;
    *(uint8_t*)0x7fff001fedb1 = 0xf5;
    *(uint64_t*)0x7fff001fedb0 = v14431;

    // 0x18050b387: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14418;

    // 0x18050b395: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0xdd;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0xb9;
    *(uint8_t*)0x7fff001fedab = 0xd;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x28;
    *(uint64_t*)0x7fff001feda8 = v14550;

    // 0x18050b3bb: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0xb9;
    *(uint8_t*)0x7fff001fee43 = 0xd;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x28;
    *(uint64_t*)0x7fff001fee40 = v14558;

    // 0x18050b3d4: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v14626;

    // 0x18050b436: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14744;

    // 0x18050b45b: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v14821;

    // 0x18050b513: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v15050;

    // 0x18050b52e: mov qword ptr [r14 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t522;
    *(uint8_t*)0x7fff001feee6 = t523;
    *(uint8_t*)0x7fff001feee5 = t524;
    *(uint8_t*)0x7fff001feee4 = t525;
    *(uint8_t*)0x7fff001feee3 = t526;
    *(uint8_t*)0x7fff001feee2 = t527;
    *(uint8_t*)0x7fff001feee1 = t528;
    *(uint64_t*)0x7fff001feee0 = v15085;

    // 0x18050b59c: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v15228;

    // 0x18050b5c9: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v15271;

    // 0x18050b5d4: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15290;

    // 0x18050b5fe: mov qword ptr [r14 + 0x138], r15
    *(uint8_t*)0x7fff001fef7f = t536;
    *(uint8_t*)0x7fff001fef7e = t537;
    *(uint8_t*)0x7fff001fef7d = t538;
    *(uint8_t*)0x7fff001fef7c = t539;
    *(uint8_t*)0x7fff001fef7b = t540;
    *(uint8_t*)0x7fff001fef7a = t541;
    *(uint8_t*)0x7fff001fef79 = t542;
    *(uint64_t*)0x7fff001fef78 = v15307;

    // 0x18050b655: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15415;

    // 0x18050b69f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15527;

    // 0x18050b752: mov qword ptr [r13 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v15546;

    // 0x18050b799: mov qword ptr [r13 + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v15864;

    // 0x18050b7a6: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15692;

    // 0x18050b7bb: mov qword ptr [r13 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v15920;

    // 0x18050b7c2: mov qword ptr [r13 + 0x180], r14
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v15912;

    // 0x18050b838: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v16054;

    // 0x18050b853: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16083;

    // 0x1803eb6e7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb6ec;

    // 0x1803eb6f4: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb6f9;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v16362;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v16366;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v16376;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v16382;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t557;
    *(uint8_t*)0x7fff001fefd6 = t558;
    *(uint8_t*)0x7fff001fefd5 = t559;
    *(uint8_t*)0x7fff001fefd4 = t560;
    *(uint8_t*)0x7fff001fefd3 = t561;
    *(uint8_t*)0x7fff001fefd2 = t562;
    *(uint8_t*)0x7fff001fefd1 = t563;
    *(uint64_t*)0x7fff001fefd0 = v16340;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t564;
    *(uint8_t*)0x7fff001fefce = t565;
    *(uint8_t*)0x7fff001fefcd = t566;
    *(uint8_t*)0x7fff001fefcc = t567;
    *(uint8_t*)0x7fff001fefcb = t568;
    *(uint8_t*)0x7fff001fefca = t569;
    *(uint8_t*)0x7fff001fefc9 = t570;
    *(uint64_t*)0x7fff001fefc8 = v16374;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;
```
