# Devirtualized pseudocode — chain bdll_18039e593

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039e593` |
| seed | `0xac7b916f9d71c19e` |
| insns_emulated | `5318` |
| expected_insns | `2899` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2660 |
| raw mem_writes | 7402 |
| stmts after lifting | 5528 |
| constant-only writes before fold | 3542 |
| constant-only writes after fold  | 3542 |
| byte-stores coalesced | 310 |
| stmts killed by DCE | 2766 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4e2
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
    t8 = (v5901 - v5883)
    t9 = (v5911 - (v5833 + zext<?>(v5905)))
   t10 = (v5833 + zext<?>(v5933))
   t11 = -(v5949)
   t12 = -((v5833 + zext<?>(v5953)))
   t13 = (v5951 + v5133)
   t14 = (v5963 + zext<?>(v5973))
   t15 = (v5990 - zext<?>(v6011))
   t16 = (v5941 + zext<?>(v6048))
   t17 = zext<?>(v7859)
   t18 = zext<?>(v7862)
   t19 = zext<?>(v7865)
   t20 = (v8272 - v8274)
   t21 = (v8298 + v8274)
   t22 = (v8319 - v8312)
   t23 = (v8329 + v8321)
   t24 = (v8312 + v8339)
   t25 = (v8345 - v8352)
   t26 = (v8368 + v8360)
   t27 = (v8331 - v8384)
   t28 = (v8408 - v8352)
   t29 = (v8439 + v8431)
   t30 = (v8495 + v8487)
   t31 = (v8611 - v8613)
   t32 = (v8662 + v8613)
   t33 = -(v8613)
   t34 = -((v8609 + zext<?>(v8710)))
   t35 = extract<127:64>(zext<?>(v8708))
   t36 = (v8894 + v8887)
   t37 = (v8685 + v8893)
   t38 = ((v8918 + v8726) + zext<?>(v8912))
   t39 = (v8983 - v8900)
   t40 = (v8993 - (v8902 + zext<?>(v8987)))
   t41 = (v8920 + zext<?>(v9024))
   t42 = (v8891 - v8902)
   t43 = (v9030 + zext<?>(v9131))
   t44 = -(v9372)
   t45 = -(zext<?>(v9376))
   t46 = -(v9370)
   t47 = -(zext<?>(v9396))
   t48 = extract<127:64>(zext<?>(v9394))
   t49 = (v9440 | v9429)
   t50 = (v9449 + v9370)
   t51 = ((v9429 + v9434) + zext<?>(v9453))
   t52 = -(v9467)
   t53 = -((v9442 + zext<?>(v9482)))
   t54 = (v9513 - v9370)
   t55 = (v9523 - zext<?>(v9517))
   t56 = (v9515 - v9438)
   t57 = (v9525 - (v9442 + zext<?>(v9535)))
   t58 = (v9459 + zext<?>(v9561))
   t59 = (v9490 - zext<?>(v9577))
   t60 = (v9575 + v9394)
   t61 = ((v9583 + v9406) + zext<?>(v9593))
   t62 = (v9567 + zext<?>(v9621))
   t63 = (v9374 - v9433)
   t64 = (v9384 - (v9442 + zext<?>(v9650)))
   t65 = (v9656 + zext<?>(v9679))
   t66 = (v9685 - zext<?>(v9708))
   t67 = (v9714 - zext<?>(v9724))
   t68 = (v9627 + zext<?>(v9750))
   t69 = (v9599 - zext<?>(v9779))
   t70 = (v9785 - zext<?>(v9795))
   t71 = (v9756 + zext<?>(v9821))
   t72 = (v13282 & v13284)
   t73 = (0x10 + v13280)
   t74 = (v13293 & v13284)
   t75 = (v13302 >> 0x25)
   t76 = zext<?>(v13321)
   t77 = (v13322 << 0x25)
   t78 = (v13347 | v13295)
   t79 = (v13372 - v13354)
   t80 = (v13382 - (v13304 + zext<?>(v13376)))
   t81 = (v13304 + zext<?>(v13404))
   t82 = -(v13420)
   t83 = -((v13304 + zext<?>(v13424)))
   t84 = (v13422 + v12604)
   t85 = (v13434 + zext<?>(v13444))
   t86 = (v13461 - zext<?>(v13482))
   t87 = (v13412 + zext<?>(v13519))
   t88 = zext<?>(v14513)
   t89 = zext<?>(v15331)
   t90 = zext<?>(v15334)
   t91 = zext<?>(v15337)
   t92 = (v15744 - v15746)
   t93 = (v15791 - v15784)
   t94 = (v15801 + v15793)
   t95 = (v16083 - v16085)
   t96 = (v16178 - v16085)
   t97 = (v16188 - (v16081 + zext<?>(v16182)))
   t98 = (v16198 + zext<?>(v16384))
   t99 = (v16465 - zext<?>(v16459))
  t100 = (v16392 + zext<?>(v16496))
  t101 = (v16363 - zext<?>(v16563))
  t102 = (v16569 - zext<?>(v16579))
  t103 = (v16502 + zext<?>(v16603))
  t104 = -(v16844)
  t105 = -(zext<?>(v16848))
  t106 = (v16864 - v16842)
  t107 = (v16874 - zext<?>(v16868))
  t108 = zext<?>(v16925)
  t109 = (v16985 - v16842)
  t110 = (v16995 - zext<?>(v16989))
  t111 = (v16997 - zext<?>(v17007))
  t112 = (v16931 + zext<?>(v17033))
  t113 = (v16878 + zext<?>(v17065))
  t114 = (v17039 + zext<?>(v17093))
  t115 = (v16856 - zext<?>(v17122))
  t116 = (v17128 + zext<?>(v17151))
  t117 = (v17157 - zext<?>(v17180))
  t118 = (v17186 - zext<?>(v17196))
  t119 = (v17099 + zext<?>(v17222))
  t120 = (v17071 - zext<?>(v17251))
  t121 = (v17257 - zext<?>(v17267))
  t122 = (v17228 + zext<?>(v17293))
  t123 = zext<?>(v17774)
  t124 = zext<?>(v17785)
  t125 = (v17892 * v17890)
  t126 = (v17898 >> 0x20)
  t127 = (v17907 >> 0x3c)
  t128 = (v17900 >> (zext<64>(extract<7:0>(v17909)) & 0x3f))
  t129 = (v17916 ^ v17894)
  t130 = (v17923 * v17890)
  t131 = (v17930 ^ v17888)
  t132 = (v17941 * v17934)
  t133 = -(v17943)
  t134 = (v17959 * v17934)
  t135 = -(v17961)
  t136 = (v17977 * v17934)
  t137 = -(v17979)
  t138 = (v17995 * v17934)
  t139 = -(v17997)
  t140 = (v18013 * v17934)
  t141 = (v18019 ^ v17888)
  t142 = (v18021 ^ v18015)
  t143 = (v18035 * v17934)
  t144 = (v18041 - v18037)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2247)
  t202 = extract<55:48>(v2247)
  t203 = extract<47:40>(v2247)
  t204 = extract<39:32>(v2247)
  t205 = extract<31:24>(v2247)
  t206 = extract<23:16>(v2247)
  t207 = extract<15:8>(v2247)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v3996)
  t230 = extract<55:48>(v3996)
  t231 = extract<47:40>(v3996)
  t232 = extract<39:32>(v3996)
  t233 = extract<31:24>(v3996)
  t234 = extract<23:16>(v3996)
  t235 = extract<15:8>(v3996)
  t236 = extract<63:56>(v4009)
  t237 = extract<55:48>(v4009)
  t238 = extract<47:40>(v4009)
  t239 = extract<39:32>(v4009)
  t240 = extract<31:24>(v4009)
  t241 = extract<23:16>(v4009)
  t242 = extract<15:8>(v4009)
  t243 = extract<63:56>(v4022)
  t244 = extract<55:48>(v4022)
  t245 = extract<47:40>(v4022)
  t246 = extract<39:32>(v4022)
  t247 = extract<31:24>(v4022)
  t248 = extract<23:16>(v4022)
  t249 = extract<15:8>(v4022)
  t250 = extract<63:56>(v4035)
  t251 = extract<55:48>(v4035)
  t252 = extract<47:40>(v4035)
  t253 = extract<39:32>(v4035)
  t254 = extract<31:24>(v4035)
  t255 = extract<23:16>(v4035)
  t256 = extract<15:8>(v4035)
  t257 = extract<63:56>(v4048)
  t258 = extract<55:48>(v4048)
  t259 = extract<47:40>(v4048)
  t260 = extract<39:32>(v4048)
  t261 = extract<31:24>(v4048)
  t262 = extract<23:16>(v4048)
  t263 = extract<15:8>(v4048)
  t264 = extract<63:56>(v4087)
  t265 = extract<55:48>(v4087)
  t266 = extract<47:40>(v4087)
  t267 = extract<39:32>(v4087)
  t268 = extract<31:24>(v4087)
  t269 = extract<23:16>(v4087)
  t270 = extract<15:8>(v4087)
  t271 = (v5824 - v5815)
  t272 = (extract<31:0>(v5835) + zext<?>(v5844))
  t273 = extract<63:56>(v5883)
  t274 = extract<55:48>(v5883)
  t275 = extract<47:40>(v5883)
  t276 = extract<39:32>(v5883)
  t277 = extract<31:24>(v5883)
  t278 = extract<23:16>(v5883)
  t279 = extract<15:8>(v5883)
  t280 = extract<63:56>(v5971)
  t281 = extract<55:48>(v5971)
  t282 = extract<47:40>(v5971)
  t283 = extract<39:32>(v5971)
  t284 = extract<31:24>(v5971)
  t285 = extract<23:16>(v5971)
  t286 = extract<15:8>(v5971)
  t287 = extract<63:56>(v5990)
  t288 = extract<55:48>(v5990)
  t289 = extract<47:40>(v5990)
  t290 = extract<39:32>(v5990)
  t291 = extract<31:24>(v5990)
  t292 = extract<23:16>(v5990)
  t293 = extract<15:8>(v5990)
  t294 = extract<63:56>(v6046)
  t295 = extract<55:48>(v6046)
  t296 = extract<47:40>(v6046)
  t297 = extract<39:32>(v6046)
  t298 = extract<31:24>(v6046)
  t299 = extract<23:16>(v6046)
  t300 = extract<15:8>(v6046)
  t301 = extract<63:56>(v6065)
  t302 = extract<55:48>(v6065)
  t303 = extract<47:40>(v6065)
  t304 = extract<39:32>(v6065)
  t305 = extract<31:24>(v6065)
  t306 = extract<23:16>(v6065)
  t307 = extract<15:8>(v6065)
  t308 = concat(0xffffffffffffffff, v6065)
  t309 = concat(0x0, v6046)
  t310 = concat(v6065, v6046)
  t311 = extract<7:0>(v6065)
  t312 = extract<63:56>(v8509)
  t313 = extract<55:48>(v8509)
  t314 = extract<47:40>(v8509)
  t315 = extract<39:32>(v8509)
  t316 = extract<31:24>(v8509)
  t317 = extract<23:16>(v8509)
  t318 = extract<15:8>(v8509)
  t319 = extract<63:56>(v8666)
  t320 = extract<55:48>(v8666)
  t321 = extract<47:40>(v8666)
  t322 = extract<39:32>(v8666)
  t323 = extract<31:24>(v8666)
  t324 = extract<23:16>(v8666)
  t325 = extract<15:8>(v8666)
  t326 = extract<63:56>(v8687)
  t327 = extract<55:48>(v8687)
  t328 = extract<47:40>(v8687)
  t329 = extract<39:32>(v8687)
  t330 = extract<31:24>(v8687)
  t331 = extract<23:16>(v8687)
  t332 = extract<15:8>(v8687)
  t333 = extract<63:56>(v8302)
  t334 = extract<55:48>(v8302)
  t335 = extract<47:40>(v8302)
  t336 = extract<39:32>(v8302)
  t337 = extract<31:24>(v8302)
  t338 = extract<23:16>(v8302)
  t339 = extract<15:8>(v8302)
  t340 = extract<63:56>(v9129)
  t341 = extract<55:48>(v9129)
  t342 = extract<47:40>(v9129)
  t343 = extract<39:32>(v9129)
  t344 = extract<31:24>(v9129)
  t345 = extract<23:16>(v9129)
  t346 = extract<15:8>(v9129)
  t347 = extract<63:56>(v9148)
  t348 = extract<55:48>(v9148)
  t349 = extract<47:40>(v9148)
  t350 = extract<39:32>(v9148)
  t351 = extract<31:24>(v9148)
  t352 = extract<23:16>(v9148)
  t353 = extract<15:8>(v9148)
  t354 = extract<63:56>(v9406)
  t355 = extract<55:48>(v9406)
  t356 = extract<47:40>(v9406)
  t357 = extract<39:32>(v9406)
  t358 = extract<31:24>(v9406)
  t359 = extract<23:16>(v9406)
  t360 = extract<15:8>(v9406)
  t361 = extract<63:56>(v9433)
  t362 = extract<55:48>(v9433)
  t363 = extract<47:40>(v9433)
  t364 = extract<39:32>(v9433)
  t365 = extract<31:24>(v9433)
  t366 = extract<23:16>(v9433)
  t367 = extract<15:8>(v9433)
  t368 = extract<63:56>(v9498)
  t369 = extract<55:48>(v9498)
  t370 = extract<47:40>(v9498)
  t371 = extract<39:32>(v9498)
  t372 = extract<31:24>(v9498)
  t373 = extract<23:16>(v9498)
  t374 = extract<15:8>(v9498)
  t375 = extract<63:56>(v9635)
  t376 = extract<55:48>(v9635)
  t377 = extract<47:40>(v9635)
  t378 = extract<39:32>(v9635)
  t379 = extract<31:24>(v9635)
  t380 = extract<23:16>(v9635)
  t381 = extract<15:8>(v9635)
  t382 = extract<63:56>(v9664)
  t383 = extract<55:48>(v9664)
  t384 = extract<47:40>(v9664)
  t385 = extract<39:32>(v9664)
  t386 = extract<31:24>(v9664)
  t387 = extract<23:16>(v9664)
  t388 = extract<15:8>(v9664)
  t389 = extract<63:56>(v9693)
  t390 = extract<55:48>(v9693)
  t391 = extract<47:40>(v9693)
  t392 = extract<39:32>(v9693)
  t393 = extract<31:24>(v9693)
  t394 = extract<23:16>(v9693)
  t395 = extract<15:8>(v9693)
  t396 = extract<63:56>(v9764)
  t397 = extract<55:48>(v9764)
  t398 = extract<47:40>(v9764)
  t399 = extract<39:32>(v9764)
  t400 = extract<31:24>(v9764)
  t401 = extract<23:16>(v9764)
  t402 = extract<15:8>(v9764)
  t403 = extract<63:56>(v9827)
  t404 = extract<55:48>(v9827)
  t405 = extract<47:40>(v9827)
  t406 = extract<39:32>(v9827)
  t407 = extract<31:24>(v9827)
  t408 = extract<23:16>(v9827)
  t409 = extract<15:8>(v9827)
  t410 = extract<63:56>(v9819)
  t411 = extract<55:48>(v9819)
  t412 = extract<47:40>(v9819)
  t413 = extract<39:32>(v9819)
  t414 = extract<31:24>(v9819)
  t415 = extract<23:16>(v9819)
  t416 = extract<15:8>(v9819)
  t417 = extract<63:56>(v10236)
  t418 = extract<55:48>(v10236)
  t419 = extract<47:40>(v10236)
  t420 = extract<39:32>(v10236)
  t421 = extract<31:24>(v10236)
  t422 = extract<23:16>(v10236)
  t423 = extract<15:8>(v10236)
  t424 = extract<63:56>(v11467)
  t425 = extract<55:48>(v11467)
  t426 = extract<47:40>(v11467)
  t427 = extract<39:32>(v11467)
  t428 = extract<31:24>(v11467)
  t429 = extract<23:16>(v11467)
  t430 = extract<15:8>(v11467)
  t431 = extract<63:56>(v11480)
  t432 = extract<55:48>(v11480)
  t433 = extract<47:40>(v11480)
  t434 = extract<39:32>(v11480)
  t435 = extract<31:24>(v11480)
  t436 = extract<23:16>(v11480)
  t437 = extract<15:8>(v11480)
  t438 = extract<63:56>(v11493)
  t439 = extract<55:48>(v11493)
  t440 = extract<47:40>(v11493)
  t441 = extract<39:32>(v11493)
  t442 = extract<31:24>(v11493)
  t443 = extract<23:16>(v11493)
  t444 = extract<15:8>(v11493)
  t445 = extract<63:56>(v11506)
  t446 = extract<55:48>(v11506)
  t447 = extract<47:40>(v11506)
  t448 = extract<39:32>(v11506)
  t449 = extract<31:24>(v11506)
  t450 = extract<23:16>(v11506)
  t451 = extract<15:8>(v11506)
  t452 = extract<63:56>(v11519)
  t453 = extract<55:48>(v11519)
  t454 = extract<47:40>(v11519)
  t455 = extract<39:32>(v11519)
  t456 = extract<31:24>(v11519)
  t457 = extract<23:16>(v11519)
  t458 = extract<15:8>(v11519)
  t459 = extract<63:56>(v11532)
  t460 = extract<55:48>(v11532)
  t461 = extract<47:40>(v11532)
  t462 = extract<39:32>(v11532)
  t463 = extract<31:24>(v11532)
  t464 = extract<23:16>(v11532)
  t465 = extract<15:8>(v11532)
  t466 = extract<63:56>(v11545)
  t467 = extract<55:48>(v11545)
  t468 = extract<47:40>(v11545)
  t469 = extract<39:32>(v11545)
  t470 = extract<31:24>(v11545)
  t471 = extract<23:16>(v11545)
  t472 = extract<15:8>(v11545)
  t473 = extract<63:56>(v11560)
  t474 = extract<55:48>(v11560)
  t475 = extract<47:40>(v11560)
  t476 = extract<39:32>(v11560)
  t477 = extract<31:24>(v11560)
  t478 = extract<23:16>(v11560)
  t479 = extract<15:8>(v11560)
  t480 = extract<63:56>(v11573)
  t481 = extract<55:48>(v11573)
  t482 = extract<47:40>(v11573)
  t483 = extract<39:32>(v11573)
  t484 = extract<31:24>(v11573)
  t485 = extract<23:16>(v11573)
  t486 = extract<15:8>(v11573)
  t487 = extract<63:56>(v11558)
  t488 = extract<55:48>(v11558)
  t489 = extract<47:40>(v11558)
  t490 = extract<39:32>(v11558)
  t491 = extract<31:24>(v11558)
  t492 = extract<23:16>(v11558)
  t493 = extract<15:8>(v11558)
  t494 = (v13295 - v13286)
  t495 = (extract<31:0>(v13306) + zext<?>(v13315))
  t496 = extract<63:56>(v13354)
  t497 = extract<55:48>(v13354)
  t498 = extract<47:40>(v13354)
  t499 = extract<39:32>(v13354)
  t500 = extract<31:24>(v13354)
  t501 = extract<23:16>(v13354)
  t502 = extract<15:8>(v13354)
  t503 = extract<63:56>(v13442)
  t504 = extract<55:48>(v13442)
  t505 = extract<47:40>(v13442)
  t506 = extract<39:32>(v13442)
  t507 = extract<31:24>(v13442)
  t508 = extract<23:16>(v13442)
  t509 = extract<15:8>(v13442)
  t510 = extract<63:56>(v13461)
  t511 = extract<55:48>(v13461)
  t512 = extract<47:40>(v13461)
  t513 = extract<39:32>(v13461)
  t514 = extract<31:24>(v13461)
  t515 = extract<23:16>(v13461)
  t516 = extract<15:8>(v13461)
  t517 = extract<63:56>(v13517)
  t518 = extract<55:48>(v13517)
  t519 = extract<47:40>(v13517)
  t520 = extract<39:32>(v13517)
  t521 = extract<31:24>(v13517)
  t522 = extract<23:16>(v13517)
  t523 = extract<15:8>(v13517)
  t524 = extract<63:56>(v13536)
  t525 = extract<55:48>(v13536)
  t526 = extract<47:40>(v13536)
  t527 = extract<39:32>(v13536)
  t528 = extract<31:24>(v13536)
  t529 = extract<23:16>(v13536)
  t530 = extract<15:8>(v13536)
  t531 = concat(v6065, v12977)
  t532 = concat(0xffffffffffffffff, v13536)
  t533 = concat(v6065, v13517)
  t534 = concat(v13536, v13517)
  t535 = extract<7:0>(v13536)
  t536 = extract<63:56>(v16138)
  t537 = extract<55:48>(v16138)
  t538 = extract<47:40>(v16138)
  t539 = extract<39:32>(v16138)
  t540 = extract<31:24>(v16138)
  t541 = extract<23:16>(v16138)
  t542 = extract<15:8>(v16138)
  t543 = extract<63:56>(v16159)
  t544 = extract<55:48>(v16159)
  t545 = extract<47:40>(v16159)
  t546 = extract<39:32>(v16159)
  t547 = extract<31:24>(v16159)
  t548 = extract<23:16>(v16159)
  t549 = extract<15:8>(v16159)
  t550 = extract<63:56>(v15774)
  t551 = extract<55:48>(v15774)
  t552 = extract<47:40>(v15774)
  t553 = extract<39:32>(v15774)
  t554 = extract<31:24>(v15774)
  t555 = extract<23:16>(v15774)
  t556 = extract<15:8>(v15774)
  t557 = extract<63:56>(v16601)
  t558 = extract<55:48>(v16601)
  t559 = extract<47:40>(v16601)
  t560 = extract<39:32>(v16601)
  t561 = extract<31:24>(v16601)
  t562 = extract<23:16>(v16601)
  t563 = extract<15:8>(v16601)
  t564 = extract<63:56>(v16620)
  t565 = extract<55:48>(v16620)
  t566 = extract<47:40>(v16620)
  t567 = extract<39:32>(v16620)
  t568 = extract<31:24>(v16620)
  t569 = extract<23:16>(v16620)
  t570 = extract<15:8>(v16620)
  t571 = extract<63:56>(v16878)
  t572 = extract<55:48>(v16878)
  t573 = extract<47:40>(v16878)
  t574 = extract<39:32>(v16878)
  t575 = extract<31:24>(v16878)
  t576 = extract<23:16>(v16878)
  t577 = extract<15:8>(v16878)
  t578 = extract<63:56>(v17107)
  t579 = extract<55:48>(v17107)
  t580 = extract<47:40>(v17107)
  t581 = extract<39:32>(v17107)
  t582 = extract<31:24>(v17107)
  t583 = extract<23:16>(v17107)
  t584 = extract<15:8>(v17107)
  t585 = extract<63:56>(v17136)
  t586 = extract<55:48>(v17136)
  t587 = extract<47:40>(v17136)
  t588 = extract<39:32>(v17136)
  t589 = extract<31:24>(v17136)
  t590 = extract<23:16>(v17136)
  t591 = extract<15:8>(v17136)
  t592 = extract<63:56>(v17165)
  t593 = extract<55:48>(v17165)
  t594 = extract<47:40>(v17165)
  t595 = extract<39:32>(v17165)
  t596 = extract<31:24>(v17165)
  t597 = extract<23:16>(v17165)
  t598 = extract<15:8>(v17165)
  t599 = extract<63:56>(v17236)
  t600 = extract<55:48>(v17236)
  t601 = extract<47:40>(v17236)
  t602 = extract<39:32>(v17236)
  t603 = extract<31:24>(v17236)
  t604 = extract<23:16>(v17236)
  t605 = extract<15:8>(v17236)
  t606 = extract<63:56>(v17299)
  t607 = extract<55:48>(v17299)
  t608 = extract<47:40>(v17299)
  t609 = extract<39:32>(v17299)
  t610 = extract<31:24>(v17299)
  t611 = extract<23:16>(v17299)
  t612 = extract<15:8>(v17299)
  t613 = extract<63:56>(v17291)
  t614 = extract<55:48>(v17291)
  t615 = extract<47:40>(v17291)
  t616 = extract<39:32>(v17291)
  t617 = extract<31:24>(v17291)
  t618 = extract<23:16>(v17291)
  t619 = extract<15:8>(v17291)
  t620 = concat(v17168, v17169, v17170, v17171, v17172, v17173, v17174, v17175, v17239, v17240, v17241, v17242, v17243, v17244, v17245, v17246)
  t621 = concat(v17319, v17320, v17321, v17322, v17323, v17324, v17325, v17326, v17330, v17331, v17332, v17333, v17334, v17335, v17336, v17337)
  t622 = extract<63:56>(v17748)
  t623 = extract<55:48>(v17748)
  t624 = extract<47:40>(v17748)
  t625 = extract<39:32>(v17748)
  t626 = extract<31:24>(v17748)
  t627 = extract<23:16>(v17748)
  t628 = extract<15:8>(v17748)
  t629 = extract<63:56>(v17752)
  t630 = extract<55:48>(v17752)
  t631 = extract<47:40>(v17752)
  t632 = extract<39:32>(v17752)
  t633 = extract<31:24>(v17752)
  t634 = extract<23:16>(v17752)
  t635 = extract<15:8>(v17752)
  t636 = extract<63:56>(v17768)
  t637 = extract<55:48>(v17768)
  t638 = extract<47:40>(v17768)
  t639 = extract<39:32>(v17768)
  t640 = extract<31:24>(v17768)
  t641 = extract<23:16>(v17768)
  t642 = extract<15:8>(v17768)
  t643 = extract<63:56>(v17726)
  t644 = extract<55:48>(v17726)
  t645 = extract<47:40>(v17726)
  t646 = extract<39:32>(v17726)
  t647 = extract<31:24>(v17726)
  t648 = extract<23:16>(v17726)
  t649 = extract<15:8>(v17726)
  t650 = extract<63:56>(v17760)
  t651 = extract<55:48>(v17760)
  t652 = extract<47:40>(v17760)
  t653 = extract<39:32>(v17760)
  t654 = extract<31:24>(v17760)
  t655 = extract<23:16>(v17760)
  t656 = extract<15:8>(v17760)
  t657 = extract<7:0>(v18037)
  t658 = (0x2 * extract<7:0>(v18037))
  t659 = (0x3 * extract<7:0>(v18037))
  t660 = (0x4 * extract<7:0>(v18037))
  t661 = (0x5 * extract<7:0>(v18037))
  t662 = (0x6 * extract<7:0>(v18037))
  t663 = (0x7 * extract<7:0>(v18037))
  t664 = (0x8 * extract<7:0>(v18037))
  t665 = (0x9 * extract<7:0>(v18037))
  t666 = (0xa * extract<7:0>(v18037))
  t667 = (0xb * extract<7:0>(v18037))
  t668 = (0xc * extract<7:0>(v18037))
  t669 = (0xd * extract<7:0>(v18037))
  t670 = (0xe * extract<7:0>(v18037))
  t671 = (0xf * extract<7:0>(v18037))
  t672 = (0x10 * extract<7:0>(v18037))
  t673 = (0x11 * extract<7:0>(v18037))
  t674 = (0x12 * extract<7:0>(v18037))
  t675 = (0x13 * extract<7:0>(v18037))
  t676 = (0x14 * extract<7:0>(v18037))
  t677 = (0x15 * extract<7:0>(v18037))
  t678 = (0x16 * extract<7:0>(v18037))
  t679 = (0x17 * extract<7:0>(v18037))
  t680 = (0x18 * extract<7:0>(v18037))
  t681 = (0x19 * extract<7:0>(v18037))
  t682 = (0x1a * extract<7:0>(v18037))
  t683 = (0x1b * extract<7:0>(v18037))
  t684 = (0x1c * extract<7:0>(v18037))
  t685 = (0x1d * extract<7:0>(v18037))
  t686 = (0x1e * extract<7:0>(v18037))
  t687 = (0x1f * extract<7:0>(v18037))
  t688 = (0x20 * extract<7:0>(v18037))
  t689 = (0x21 * extract<7:0>(v18037))
  t690 = (0x22 * extract<7:0>(v18037))
  t691 = (0x23 * extract<7:0>(v18037))
  t692 = (0x24 * extract<7:0>(v18037))
  t693 = (0x25 * extract<7:0>(v18037))
  t694 = (0x26 * extract<7:0>(v18037))
  t695 = (0x27 * extract<7:0>(v18037))
  t696 = (0x28 * extract<7:0>(v18037))
  t697 = (0x29 * extract<7:0>(v18037))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18094d58e: mov rax, qword ptr [r12]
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

    // 0x180655a0f: add r12, rdi
    r12 = v3161;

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

    // 0x180655ba8: sub r9, r12
    r9 = v3942;

    // 0x180655bb2: lea rax, [r12 + r14]
    rax = v3958;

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

    // 0x180655c82: add rcx, rdx
    rcx = v4130;

    // 0x180655c89: add rax, rdx
    rax = v4130;

    // 0x180655cca: add rsi, r8
    rsi = v4222;

    // 0x180655ccd: mov r8, qword ptr [rbp - 0x30]
    r8 = v2838;

    // 0x180655cd5: sub rax, rcx
    rax = v4168;

    // 0x180655cd8: add rcx, r14
    rcx = v3958;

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

    // 0x180655d64: add rcx, rax
    rcx = v4436;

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

    // 0x180655dc0: sub rdx, rcx
    rdx = v4540;

    // 0x180655dc3: add rcx, r14
    rcx = v3958;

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

    // 0x180655e54: mov rsi, r14
    rsi = v3958;

    // 0x180655e5a: sub rsi, r9
    rsi = v4796;

    // 0x180655e64: imul rsi, rcx
    rsi = v4804;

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

    // 0x180655f2b: add r12, r11
    r12 = v5071;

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

    // 0x180655fb3: sub rcx, r12
    rcx = v5171;

    // 0x180655fb6: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180655fc9: add r15, r11
    r15 = v5227;

    // 0x180655fdf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2882;

    // 0x180655ff1: or r13, r11
    r13 = v5304;

    // 0x180655ffb: lea rax, [r9 + r8]
    rax = v4721;

    // 0x180656003: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2961;

    // 0x180656024: or r13, r8
    r13 = v5398;

    // 0x180656031: mov r9, qword ptr [rbp - 0x20]
    r9 = v3425;

    // 0x180656047: mov rax, rdx
    rax = v5439;

    // 0x18065604d: sub rax, rcx
    rax = v5443;

    // 0x180656050: imul rax, qword ptr [rbp - 0x48]
    rax = v5451;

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

    // 0x180656115: add r8, rax
    r8 = v5697;

    // 0x180656125: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4281;

    // 0x180656132: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2838;

    // 0x18065613a: sub rax, r8
    rax = v5736;

    // 0x18065614d: add rdx, r8
    rdx = v5768;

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

    // 0x1806561cb: mov r8, rax
    r8 = v5925;

    // 0x1806561ce: add r8, r14
    r8 = v5883;

    // 0x1806561d1: mov r10, rcx
    r10 = v5921;

    // 0x1806561d4: adc r10, r11
    r10 = t10;

    // 0x1806561d7: mov rdi, r14
    rdi = v5883;

    // 0x1806561da: neg rdi
    rdi = t11;

    // 0x1806561dd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4318;

    // 0x1806561e1: mov r14, rdx
    r14 = v5959;

    // 0x1806561e4: sbb r14, r11
    r14 = t12;

    // 0x1806561e7: add rdi, qword ptr [rbp - 0x38]
    rdi = t13;

    // 0x1806561f2: adc r14, 0
    r14 = t14;

    // 0x1806561fd: sub rdi, rax
    rdi = v5971;

    // 0x180656200: sbb r14, rcx
    r14 = t15;

    // 0x180656209: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4917;

    // 0x180656223: add rdi, r8
    rdi = v5931;

    // 0x18065622d: adc r14, r10
    r14 = t16;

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

    // 0x18065628d: lea rcx, [r12 + r11]
    rcx = v6029;

    // 0x1806562ae: sub rax, rcx
    rax = v6245;

    // 0x1806562b1: imul rax, qword ptr [rbp - 0x48]
    rax = v6253;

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

    // 0x18065653a: lea rdi, [rcx + r13]
    rdi = v5405;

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

    // 0x1806566c5: mov rax, r10
    rax = v7450;

    // 0x1806566d2: sub rax, rbx
    rax = v7510;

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

    // 0x180656762: mov r9, qword ptr [rbp - 0x78]
    r9 = v3490;

    // 0x18065676d: add r13, rdi
    r13 = v7431;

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
    zmm0 = t17;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    zmm1 = t18;

    // 0x1806567f9: movlhps xmm1, xmm0
    zmm1 = t19;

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

    // 0x180656875: lea r9, [rcx + rax]
    r9 = v7992;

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

    // 0x1806568d7: sub rax, rbx
    rax = v8095;

    // 0x1806568da: sub rax, qword ptr [rbp - 0x190]
    rax = v8103;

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
    rcx = t20;

    // 0x18065696e: imul rsi, rcx
    rsi = v8276;

    // 0x180656972: add rsi, rdx
    rsi = t21;

    // 0x180656982: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4009;

    // 0x180656989: sub r9, rdx
    r9 = t22;

    // 0x180656996: add rcx, r9
    rcx = t23;

    // 0x180656999: imul rdi, rcx
    rdi = v8331;

    // 0x1806569aa: add rdx, rdi
    rdx = t24;

    // 0x1806569ad: sub r10, rdx
    r10 = t25;

    // 0x1806569ba: add r9, r10
    r9 = t26;

    // 0x1806569bd: mov r13, qword ptr [rbp - 0x28]
    r13 = v7491;

    // 0x1806569c5: add rdi, r9
    rdi = v8339;

    // 0x1806569c8: sub rcx, rdi
    rcx = t27;

    // 0x1806569cb: mov rdi, rcx
    rdi = v8392;

    // 0x1806569df: sub r10, rdx
    r10 = t28;

    // 0x1806569e2: sub r10, r9
    r10 = v8415;

    // 0x1806569e5: sub r10, rdi
    r10 = v8423;

    // 0x1806569f2: add rbx, r10
    rbx = t29;

    // 0x1806569f5: add r9, rdx
    r9 = v8352;

    // 0x1806569f8: sub rcx, rdi
    rcx = v8392;

    // 0x1806569fb: add r9, rdi
    r9 = v8449;

    // 0x1806569fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v7727;

    // 0x180656a06: sub rcx, rbx
    rcx = v8457;

    // 0x180656a09: add r9, rbx
    r9 = v8465;

    // 0x180656a16: add rdx, r9
    rdx = t30;

    // 0x180656a1d: add rdx, rcx
    rdx = v8497;

    // 0x180656a27: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3394;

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

    // 0x180656a62: or rax, rcx
    rax = v8594;

    // 0x180656a65: imul rax, rdi
    rax = v8541;

    // 0x180656a69: mov rdx, rax
    rdx = v8603;

    // 0x180656a6c: mov r10, qword ptr [rbp - 0x118]
    r10 = v4035;

    // 0x180656a73: mov rax, r10
    rax = v8609;

    // 0x180656a76: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5883;

    // 0x180656a7d: sub rax, rcx
    rax = t31;

    // 0x180656a80: mov rdi, r13
    rdi = v8378;

    // 0x180656a83: or rdi, rbx
    rdi = v8569;

    // 0x180656a86: or rdi, r11
    rdi = v8234;

    // 0x180656a89: or rdi, r8
    rdi = v8254;

    // 0x180656a8c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8216;

    // 0x180656a93: or rdi, r12
    rdi = v8646;

    // 0x180656a96: or rdi, r14
    rdi = v8648;

    // 0x180656a99: imul rdi, rax
    rdi = v8615;

    // 0x180656a9d: add rdx, r9
    rdx = v8607;

    // 0x180656aa7: mov r11, rcx
    r11 = v8613;

    // 0x180656aaa: add rdi, rcx
    rdi = t32;

    // 0x180656ab4: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4074;

    // 0x180656abb: sub rbx, rcx
    rbx = t33;

    // 0x180656abe: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4061;

    // 0x180656ac5: sbb rdi, r10
    rdi = t34;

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
    rax = v8833;

    // 0x180656b3d: or rax, r10
    rax = v8791;

    // 0x180656b40: mov rcx, rax
    rcx = v8878;

    // 0x180656b43: imul rcx, rdi
    rcx = v8718;

    // 0x180656b47: mov r10, rdi
    r10 = v8718;

    // 0x180656b4a: mul rbx
    rax = v8708;
    rdx = t35;

    // 0x180656b4d: mov r9, rbx
    r9 = v8708;

    // 0x180656b50: mov rdi, rax
    rdi = v8893;

    // 0x180656b53: add rdx, rcx
    rdx = t36;

    // 0x180656b56: add r11, rax
    r11 = t37;

    // 0x180656b59: mov rcx, rdx
    rcx = v8902;

    // 0x180656b5c: adc rcx, r8
    rcx = t38;

    // 0x180656b5f: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180656b73: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8166;

    // 0x180656b88: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2673;

    // 0x180656b92: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5971;

    // 0x180656b99: sub r14, rdi
    r14 = t39;

    // 0x180656b9c: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5990;

    // 0x180656ba3: sbb r15, rdx
    r15 = t40;

    // 0x180656bb2: add r11, r14
    r11 = v8910;

    // 0x180656bb5: adc rcx, r15
    rcx = t41;

    // 0x180656bd0: mov r8, qword ptr [rbp - 0x48]
    r8 = v7768;

    // 0x180656bdb: mov rsi, r9
    rsi = v8898;

    // 0x180656be1: sbb r10, rdx
    r10 = t42;

    // 0x180656be4: sub rsi, r14
    rsi = v9089;

    // 0x180656be7: sbb r10, r15
    r10 = v9097;

    // 0x180656bf2: add rsi, r11
    rsi = v9022;

    // 0x180656bfc: adc r10, rcx
    r10 = t43;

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

    // 0x180656c75: add rcx, r8
    rcx = v9242;

    // 0x180656c78: mov rsi, r8
    rsi = v9222;

    // 0x180656c7b: sub rsi, rdi
    rsi = v9274;

    // 0x180656c7e: add rsi, rdx
    rsi = v9262;

    // 0x180656c81: add rax, rdi
    rax = v9258;

    // 0x180656c84: sub rcx, rdi
    rcx = v9266;

    // 0x180656c87: mov rdx, rsi
    rdx = v9284;

    // 0x180656c8f: add rax, rdx
    rax = v9310;

    // 0x180656c92: sub rcx, rdx
    rcx = v9300;

    // 0x180656c95: sub rsi, rdx
    rsi = v9284;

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
    r12 = t44;

    // 0x180656cbe: sbb r13, r13
    r13 = t45;

    // 0x180656cc1: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v4102;

    // 0x180656cc8: sub r15, rbx
    r15 = t46;

    // 0x180656ccb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4089;

    // 0x180656cd7: sbb rdx, rax
    rdx = t47;

    // 0x180656ce1: mov rax, qword ptr [rbp - 0x18]
    rax = v8791;

    // 0x180656ce5: mov r8, rax
    r8 = v9425;

    // 0x180656ce8: imul r8, rdx
    r8 = v9406;

    // 0x180656cec: mul r15
    rax = v9394;
    rdx = t48;

    // 0x180656cef: mov r9, rax
    r9 = v9433;

    // 0x180656cf2: mov r10, rdx
    r10 = v9434;

    // 0x180656cf5: or r10, r8
    r10 = t49;

    // 0x180656cf8: mov rdi, rax
    rdi = v9433;

    // 0x180656cfb: add rdi, rbx
    rdi = t50;

    // 0x180656cfe: adc r8, rdx
    r8 = t51;

    // 0x180656d01: mov rdx, rax
    rdx = v9433;

    // 0x180656d08: neg rdx
    rdx = t52;

    // 0x180656d11: sbb r14, r10
    r14 = t53;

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
    rcx = t55;

    // 0x180656d38: sub rax, r9
    rax = t56;

    // 0x180656d3b: sbb rcx, r10
    rcx = t57;

    // 0x180656d3e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8853;

    // 0x180656d4d: add rdi, rax
    rdi = v9451;

    // 0x180656d50: adc r8, rcx
    r8 = t58;

    // 0x180656d53: sub rdx, rax
    rdx = v9480;

    // 0x180656d56: sbb r14, rcx
    r14 = t59;

    // 0x180656d59: add rdx, r15
    rdx = t60;

    // 0x180656d5c: adc r14, qword ptr [rbp - 0x138]
    r14 = t61;

    // 0x180656d63: mov rbx, r14
    rbx = v9599;

    // 0x180656d66: mov r9, qword ptr [rbp - 0x140]
    r9 = v8833;

    // 0x180656d75: add rdi, r9
    rdi = v9559;

    // 0x180656d78: adc r8, rbx
    r8 = t62;

    // 0x180656d7b: mov r15, qword ptr [rbp - 0x110]
    r15 = v8666;

    // 0x180656d89: sub r12, qword ptr [rbp - 0x38]
    r12 = t63;

    // 0x180656d8d: sbb r13, r10
    r13 = t64;

    // 0x180656d90: mov r10, qword ptr [rbp - 0x98]
    r10 = v8687;

    // 0x180656d9e: add r12, qword ptr [rbp - 0x70]
    r12 = v9648;

    // 0x180656da2: adc r13, 0
    r13 = t65;

    // 0x180656da6: mov r10, qword ptr [rbp - 0x130]
    r10 = v9148;

    // 0x180656db4: sub r12, rax
    r12 = v9677;

    // 0x180656db7: sbb r13, rcx
    r13 = t66;

    // 0x180656dba: sub r12, r9
    r12 = v9706;

    // 0x180656dbd: sbb r13, rbx
    r13 = t67;

    // 0x180656dc0: mov rax, qword ptr [rbp - 0x68]
    rax = v8932;

    // 0x180656dcc: add rdi, r12
    rdi = v9619;

    // 0x180656dcf: adc r8, r13
    r8 = t68;

    // 0x180656dd2: mov rax, qword ptr [rbp - 0x128]
    rax = v9129;

    // 0x180656de0: sub rdx, r9
    rdx = v9591;

    // 0x180656de3: sbb r14, rbx
    r14 = t69;

    // 0x180656de6: sub rdx, r12
    rdx = v9777;

    // 0x180656de9: sbb r14, r13
    r14 = t70;

    // 0x180656dec: mov rax, qword ptr [rbp - 0x48]
    rax = v9069;

    // 0x180656df8: add rdx, rdi
    rdx = v9748;

    // 0x180656dfb: adc r14, r8
    r14 = t71;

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

    // 0x180656e5e: sub rdx, rcx
    rdx = v9898;

    // 0x180656e61: mov r8, rdx
    r8 = v9932;

    // 0x180656e71: add rcx, rax
    rcx = v9908;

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

    // 0x180656f04: sub rcx, rdx
    rcx = v10066;

    // 0x180656f18: sub rcx, rsi
    rcx = v10088;

    // 0x180656f2d: sub rcx, rdi
    rcx = v10110;

    // 0x180656f41: add rax, qword ptr [rbp - 0x180]
    rax = v3983;

    // 0x180656f4b: add rax, r9
    rax = v10162;

    // 0x180656f4e: add rax, rdx
    rax = v10170;

    // 0x180656f51: add rax, rsi
    rax = v10178;

    // 0x180656f54: add rax, rdi
    rax = v10186;

    // 0x180656f57: add rax, r8
    rax = v10194;

    // 0x180656f72: pop rbp
    rbp = v2057;

    // 0x1806557fa: mov rbp, rsp
    rbp = v10241;

    // 0x18065580b: mov r11, qword ptr [r12 + 0x170]
    r11 = v9362;

    // 0x180655813: mov r13, qword ptr [r12 + 0x198]
    r13 = v9976;

    // 0x18065585a: mov rcx, r11
    rcx = v10274;

    // 0x18065587d: or rdi, rax
    rdi = v10344;

    // 0x180655880: mov rax, r11
    rax = v10274;

    // 0x1806558b0: mov r8, r11
    r8 = v10274;

    // 0x1806558b3: xor r8, rdx
    r8 = v10484;

    // 0x1806558ba: mov rax, r8
    rax = v10495;

    // 0x1806558ca: mov rsi, r8
    rsi = v10495;

    // 0x1806558d7: or rdi, r9
    rdi = v10477;

    // 0x1806558e4: mov r10, r11
    r10 = v10274;

    // 0x1806558e7: xor r10, r9
    r10 = v10552;

    // 0x1806558ee: mov rax, r10
    rax = v10563;

    // 0x1806558f5: mov r14, r10
    r14 = v10563;

    // 0x18065594e: mov r8, r11
    r8 = v10274;

    // 0x180655951: xor r8, rsi
    r8 = v10673;

    // 0x180655958: mov rax, r8
    rax = v10684;

    // 0x18065595f: mov r9, r8
    r9 = v10684;

    // 0x18065599e: mov r10, rax
    r10 = v10777;

    // 0x1806559b2: mov r8, r11
    r8 = v10274;

    // 0x1806559b5: xor r8, rsi
    r8 = v10792;

    // 0x1806559bc: mov rax, r8
    rax = v10803;

    // 0x1806559c3: mov r9, r8
    r9 = v10803;

    // 0x180655a0f: add r12, rdi
    r12 = v10632;

    // 0x180655a4b: mov rdi, r11
    rdi = v10274;

    // 0x180655a4e: mov rsi, r11
    rsi = v10274;

    // 0x180655a5f: mov rdx, r11
    rdx = v10274;

    // 0x180655a76: or rsi, rax
    rsi = v11000;

    // 0x180655a83: mov r8, r11
    r8 = v10274;

    // 0x180655a86: xor r8, r10
    r8 = v11059;

    // 0x180655a8d: mov rax, r8
    rax = v11070;

    // 0x180655a9d: mov r9, r8
    r9 = v11070;

    // 0x180655ab7: mov rbx, rdi
    rbx = v10976;

    // 0x180655aba: xor rbx, r11
    rbx = v11127;

    // 0x180655ac1: mov rax, rbx
    rax = v11138;

    // 0x180655ac8: mov r8, rbx
    r8 = v11138;

    // 0x180655aed: mov r11, rdi
    r11 = v10976;

    // 0x180655af0: xor r11, r10
    r11 = v11193;

    // 0x180655af7: mov rax, r11
    rax = v11204;

    // 0x180655afe: mov rbx, r11
    rbx = v11204;

    // 0x180655b5a: mov rbx, rdi
    rbx = v10976;

    // 0x180655b5d: xor rbx, r11
    rbx = v11313;

    // 0x180655b64: mov rax, rbx
    rax = v11324;

    // 0x180655b6b: mov r14, rbx
    r14 = v11324;

    // 0x180655b9e: mov r8, rax
    r8 = v11389;

    // 0x180655ba5: add r9, rsi
    r9 = v11289;

    // 0x180655ba8: sub r9, r12
    r9 = v11413;

    // 0x180655bb2: lea rax, [r12 + r14]
    rax = v11429;

    // 0x180655bb6: mov r12, qword ptr [rbp - 0x78]
    r12 = v10961;

    // 0x180655bbe: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9868;

    // 0x180655bc5: mov rcx, qword ptr [rsi]
    rcx = v8951;

    // 0x180655bcf: mov r10, qword ptr [rsi + 0x50]
    r10 = v2234;

    // 0x180655bda: mov rcx, qword ptr [rsi + 0x78]
    rcx = v8302;

    // 0x180655be5: mov rcx, qword ptr [rsi + 0x80]
    rcx = v9498;

    // 0x180655bf3: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v9635;

    // 0x180655c01: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v9664;

    // 0x180655c0f: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x180655c1d: mov rcx, qword ptr [rsi + 0x148]
    rcx = v9693;

    // 0x180655c2b: mov rcx, qword ptr [rsi + 0x140]
    rcx = v9764;

    // 0x180655c39: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x180655c40: mov rdx, qword ptr [rsi + 0x188]
    rdx = v9827;

    // 0x180655c4e: mov rdx, qword ptr [rsi + 0x180]
    rdx = v9819;

    // 0x180655c5c: mov rbx, qword ptr [rsi + 0xc0]
    rbx = v2398;

    // 0x180655c67: mov rdx, rdi
    rdx = v10976;

    // 0x180655c74: sub rax, rdi
    rax = v11609;

    // 0x180655c77: mov r11, qword ptr [rbp - 0x20]
    r11 = v10896;

    // 0x180655c7b: mov rcx, r11
    rcx = v11619;

    // 0x180655c82: add rcx, rdx
    rcx = v11601;

    // 0x180655c89: add rax, rdx
    rax = v11601;

    // 0x180655cca: add rsi, r8
    rsi = v11693;

    // 0x180655ccd: mov r8, qword ptr [rbp - 0x30]
    r8 = v10309;

    // 0x180655cd5: sub rax, rcx
    rax = v11639;

    // 0x180655cd8: add rcx, r14
    rcx = v11429;

    // 0x180655d01: mov rbx, rdi
    rbx = v10976;

    // 0x180655d16: mov r9, qword ptr [rbp - 0x10]
    r9 = v10353;

    // 0x180655d1e: mov rsi, rdx
    rsi = v11821;

    // 0x180655d25: or rax, rsi
    rax = v11795;

    // 0x180655d36: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10432;

    // 0x180655d4d: or rax, rsi
    rax = v11881;

    // 0x180655d57: mov rcx, r10
    rcx = v11895;

    // 0x180655d64: add rcx, rax
    rcx = v11907;

    // 0x180655d80: mov r15, qword ptr [rbp - 0x50]
    r15 = v10980;

    // 0x180655d87: mov r11, qword ptr [rbp - 0x38]
    r11 = v11009;

    // 0x180655d95: or rsi, rax
    rsi = v11946;

    // 0x180655d98: mov rdx, r10
    rdx = v11895;

    // 0x180655da6: add rdx, rsi
    rdx = v11999;

    // 0x180655dc0: sub rdx, rcx
    rdx = v12011;

    // 0x180655dc3: add rcx, r14
    rcx = v11429;

    // 0x180655de8: mov rbx, r9
    rbx = v11819;

    // 0x180655deb: mov rdx, rcx
    rdx = v12125;

    // 0x180655df2: or r8, rdx
    r8 = v12101;

    // 0x180655e15: or r8, rdx
    r8 = v12185;

    // 0x180655e3d: mov r9, r10
    r9 = v11895;

    // 0x180655e43: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10896;

    // 0x180655e54: mov rsi, r14
    rsi = v11429;

    // 0x180655e5a: sub rsi, r9
    rsi = v12267;

    // 0x180655e64: imul rsi, rcx
    rsi = v12275;

    // 0x180655e6f: mov rax, qword ptr [rbp - 0x70]
    rax = v11789;

    // 0x180655e91: or rsi, rcx
    rsi = v12317;

    // 0x180655e94: mov rcx, r10
    rcx = v11895;

    // 0x180655e9d: mov r15, qword ptr [rbp - 0x28]
    r15 = v11389;

    // 0x180655ea5: add rcx, rsi
    rcx = v12366;

    // 0x180655ec8: mov r13, rax
    r13 = v12311;

    // 0x180655ee9: or r11, rcx
    r11 = v12433;

    // 0x180655ef3: mov rax, qword ptr [rbp - 0x18]
    rax = v10432;

    // 0x180655f11: or r11, rcx
    r11 = v12514;

    // 0x180655f14: mov rcx, r10
    rcx = v11895;

    // 0x180655f17: mov r12, r10
    r12 = v11895;

    // 0x180655f2b: add r12, r11
    r12 = v12542;

    // 0x180655f33: mov r10, r13
    r10 = v12427;

    // 0x180655f4b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11009;

    // 0x180655f56: or rdi, r11
    rdi = v12572;

    // 0x180655f67: add rcx, rdi
    rcx = v12634;

    // 0x180655f74: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10276;

    // 0x180655fb3: sub rcx, r12
    rcx = v12642;

    // 0x180655fb6: mov rax, qword ptr [rbp - 0x78]
    rax = v10961;

    // 0x180655fc9: add r15, r11
    r15 = v12698;

    // 0x180655fdf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10353;

    // 0x180655ff1: or r13, r11
    r13 = v12775;

    // 0x180655ffb: lea rax, [r9 + r8]
    rax = v12192;

    // 0x180656003: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10432;

    // 0x180656024: or r13, r8
    r13 = v12869;

    // 0x180656031: mov r9, qword ptr [rbp - 0x20]
    r9 = v10896;

    // 0x180656047: mov rax, rdx
    rax = v12910;

    // 0x18065604d: sub rax, rcx
    rax = v12914;

    // 0x180656050: imul rax, qword ptr [rbp - 0x48]
    rax = v12922;

    // 0x1806560a7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v11770;

    // 0x1806560d3: mov rax, rcx
    rax = v13078;

    // 0x1806560da: or r11, rax
    r11 = v13054;

    // 0x1806560fe: or r11, rax
    r11 = v13136;

    // 0x18065610b: sub r8, rdx
    r8 = v13030;

    // 0x180656115: add r8, rax
    r8 = v13168;

    // 0x180656125: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11752;

    // 0x18065612c: add rcx, rdx
    rcx = v13197;

    // 0x180656132: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10309;

    // 0x18065613a: sub rax, r8
    rax = v13207;

    // 0x18065614a: add rdx, r15
    rdx = v13028;

    // 0x18065614d: add rdx, r8
    rdx = v13239;

    // 0x180656150: mov r9, qword ptr [rbp - 0x78]
    r9 = v10961;

    // 0x180656158: add rdx, rcx
    rdx = v13247;

    // 0x180656162: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11506;

    // 0x180656169: mov rax, rdi
    rax = v13280;

    // 0x180656176: and rax, rdx
    rax = t72;

    // 0x180656179: lea rcx, [rdi + 0x10]
    rcx = t73;

    // 0x18065617d: and rcx, rdx
    rcx = t74;

    // 0x180656180: mov r14, rdi
    r14 = v13280;

    // 0x180656183: mov r11, rdi
    r11 = v13280;

    // 0x180656186: shr r14, 0x25
    r14 = t75;

    // 0x18065618d: adc r14d, 0
    r14 = t76;

    // 0x180656191: mov rax, qword ptr [rbp - 0xe0]
    rax = v12221;

    // 0x180656198: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v12296;

    // 0x18065619f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12833;

    // 0x1806561a7: shl r14, 0x25
    r14 = t77;

    // 0x1806561ab: or r14, rcx
    r14 = t78;

    // 0x1806561b5: mov rax, qword ptr [rbp - 0x58]
    rax = v12956;

    // 0x1806561b9: sub rax, r14
    rax = t79;

    // 0x1806561bc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12977;

    // 0x1806561c0: sbb rcx, r11
    rcx = t80;

    // 0x1806561cb: mov r8, rax
    r8 = v13396;

    // 0x1806561ce: add r8, r14
    r8 = v13354;

    // 0x1806561d1: mov r10, rcx
    r10 = v13392;

    // 0x1806561d4: adc r10, r11
    r10 = t81;

    // 0x1806561d7: mov rdi, r14
    rdi = v13354;

    // 0x1806561da: neg rdi
    rdi = t82;

    // 0x1806561dd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11789;

    // 0x1806561e1: mov r14, rdx
    r14 = v13430;

    // 0x1806561e4: sbb r14, r11
    r14 = t83;

    // 0x1806561e7: add rdi, qword ptr [rbp - 0x38]
    rdi = t84;

    // 0x1806561f2: adc r14, 0
    r14 = t85;

    // 0x1806561fd: sub rdi, rax
    rdi = v13442;

    // 0x180656200: sbb r14, rcx
    r14 = t86;

    // 0x180656209: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12388;

    // 0x180656223: add rdi, r8
    rdi = v13402;

    // 0x18065622d: adc r14, r10
    r14 = t87;

    // 0x18065623b: mov rdi, rdx
    rdi = v13430;

    // 0x18065624f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10353;

    // 0x180656255: mov rcx, rsi
    rcx = v13587;

    // 0x18065625c: or r8, rcx
    r8 = v13561;

    // 0x180656280: or r8, rcx
    r8 = v13644;

    // 0x18065628a: mov rax, r11
    rax = v13500;

    // 0x18065628d: lea rcx, [r12 + r11]
    rcx = v13500;

    // 0x1806562ae: sub rax, rcx
    rax = v13716;

    // 0x1806562b1: imul rax, qword ptr [rbp - 0x48]
    rax = v13724;

    // 0x1806562e8: mov r10, rdx
    r10 = v13430;

    // 0x1806562eb: xor r10, r8
    r10 = v13777;

    // 0x1806562f2: mov rsi, r10
    rsi = v13788;

    // 0x1806562fb: mov r15, rbx
    r15 = v12652;

    // 0x180656302: mov rdx, r10
    rdx = v13788;

    // 0x180656320: mov r12, rdi
    r12 = v13557;

    // 0x180656323: mov r10, rdi
    r10 = v13557;

    // 0x180656326: xor r10, r8
    r10 = v13851;

    // 0x18065632d: mov rsi, r10
    rsi = v13864;

    // 0x180656334: mov rdi, r10
    rdi = v13864;

    // 0x18065634e: mov r11, r12
    r11 = v13853;

    // 0x180656351: xor r11, r10
    r11 = v13904;

    // 0x180656358: mov rsi, r11
    rsi = v13915;

    // 0x18065635f: mov r14, r11
    r14 = v13915;

    // 0x1806563bf: mov r11, r12
    r11 = v13853;

    // 0x1806563c2: xor r11, r8
    r11 = v14045;

    // 0x1806563c9: mov rsi, r11
    rsi = v14056;

    // 0x1806563d0: mov r14, r11
    r14 = v14056;

    // 0x180656417: mov r11, r12
    r11 = v13853;

    // 0x18065641a: xor r11, r8
    r11 = v14153;

    // 0x180656421: mov rsi, r11
    rsi = v14164;

    // 0x180656428: mov r14, r11
    r14 = v14164;

    // 0x180656432: shr r14, cl
    r14 = v14181;

    // 0x180656476: mov r14, r12
    r14 = v13853;

    // 0x180656479: xor r14, r10
    r14 = v14270;

    // 0x180656480: mov rsi, r14
    rsi = v14281;

    // 0x180656487: mov rdi, r15
    rdi = v13803;

    // 0x180656490: mov rdx, r14
    rdx = v14281;

    // 0x18065649d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12727;

    // 0x1806564a4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v12746;

    // 0x1806564a8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13678;

    // 0x1806564ba: mov rsi, r12
    rsi = v13853;

    // 0x1806564bd: xor rsi, rbx
    rsi = v14349;

    // 0x1806564c4: mov r11, rsi
    r11 = v14360;

    // 0x1806564cb: mov r15, rsi
    r15 = v14360;

    // 0x1806564f2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13983;

    // 0x1806564fe: mov r9, qword ptr [rbp - 0x88]
    r9 = v13013;

    // 0x180656515: sub r8, rsi
    r8 = v14463;

    // 0x180656533: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12895;

    // 0x18065653a: lea rdi, [rcx + r13]
    rdi = v12876;

    // 0x180656543: movsd xmm1, qword ptr [rbp - 0x50]
    zmm1 = t88;

    // 0x180656560: mov rbx, r12
    rbx = v13853;

    // 0x180656563: xor rbx, r11
    rbx = v14524;

    // 0x18065656a: mov rsi, rbx
    rsi = v14535;

    // 0x180656571: mov r14, rbx
    r14 = v14535;

    // 0x18065657e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12930;

    // 0x1806565a3: mov r15, rsi
    r15 = v14624;

    // 0x1806565b4: mov r11, r12
    r11 = v13853;

    // 0x1806565b7: xor r11, rsi
    r11 = v14639;

    // 0x1806565be: mov rdi, r11
    rdi = v14650;

    // 0x1806565c5: mov r14, r11
    r14 = v14650;

    // 0x18065660b: mov r11, r12
    r11 = v13853;

    // 0x18065660e: xor r11, rsi
    r11 = v14745;

    // 0x180656615: mov rdi, r11
    rdi = v14756;

    // 0x18065661c: mov r14, r11
    r14 = v14756;

    // 0x180656633: add r8, qword ptr [rbp - 0x10]
    r8 = v14437;

    // 0x180656637: sub r14, r8
    r14 = v14800;

    // 0x18065664d: mov r9, rax
    r9 = v14835;

    // 0x180656661: mov rsi, r12
    rsi = v13853;

    // 0x180656664: xor rsi, rdx
    rsi = v14855;

    // 0x18065666b: mov rax, rsi
    rax = v14866;

    // 0x180656672: mov r10, rsi
    r10 = v14866;

    // 0x180656687: add rdi, r8
    rdi = v14807;

    // 0x18065669f: mov r14, qword ptr [rbp - 0x68]
    r14 = v10276;

    // 0x1806566a6: mov r9, qword ptr [rbp - 0x30]
    r9 = v10309;

    // 0x1806566b7: sub rbx, rdi
    rbx = v14953;

    // 0x1806566c5: mov rax, r10
    rax = v14922;

    // 0x1806566c8: sub rax, rdi
    rax = v14980;

    // 0x1806566d2: sub rax, rbx
    rax = v14982;

    // 0x1806566ec: mov r11, r12
    r11 = v13853;

    // 0x1806566ef: xor r11, rdx
    r11 = v15019;

    // 0x1806566f6: mov rax, r11
    rax = v15030;

    // 0x1806566fd: mov r8, r11
    r8 = v15030;

    // 0x180656720: mov r11, r12
    r11 = v13853;

    // 0x180656723: mov r15, r12
    r15 = v13853;

    // 0x180656726: xor r11, rdx
    r11 = v15076;

    // 0x18065672d: mov rax, r11
    rax = v15089;

    // 0x180656734: mov r12, r11
    r12 = v15089;

    // 0x180656749: mov rax, qword ptr [rbp - 0x20]
    rax = v10896;

    // 0x180656762: mov r9, qword ptr [rbp - 0x78]
    r9 = v10961;

    // 0x18065676d: add r13, rdi
    r13 = v14903;

    // 0x18065677a: sub rdi, r13
    rdi = v15189;

    // 0x18065679d: mov r10, rcx
    r10 = v15240;

    // 0x1806567ae: mov r11, r15
    r11 = v15080;

    // 0x1806567b1: mov rsi, r15
    rsi = v15080;

    // 0x1806567b4: xor r11, r8
    r11 = v15255;

    // 0x1806567bb: mov rax, r11
    rax = v15268;

    // 0x1806567c2: mov r14, r11
    r14 = v15268;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    zmm0 = t89;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    zmm1 = t90;

    // 0x1806567f9: movlhps xmm1, xmm0
    zmm1 = t91;

    // 0x180656811: mov r11, rsi
    r11 = v15259;

    // 0x180656814: xor r11, r15
    r11 = v15346;

    // 0x18065681b: mov rax, r11
    rax = v15357;

    // 0x180656822: mov r14, r11
    r14 = v15357;

    // 0x180656839: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13261;

    // 0x180656867: mov rax, qword ptr [rbp - 0x1a0]
    rax = v13658;

    // 0x18065686e: mov rcx, qword ptr [rbp - 0x198]
    rcx = v13701;

    // 0x180656875: lea r9, [rcx + rax]
    r9 = v15464;

    // 0x18065688e: xor rsi, r14
    rsi = v15479;

    // 0x180656895: mov r10, rsi
    r10 = v15488;

    // 0x18065689c: mov r11, rsi
    r11 = v15488;

    // 0x1806568aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13732;

    // 0x1806568b1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v13758;

    // 0x1806568cd: mov rax, r11
    rax = v15547;

    // 0x1806568d0: sub rax, qword ptr [rbp - 0x188]
    rax = v15565;

    // 0x1806568d7: sub rax, rbx
    rax = v15567;

    // 0x1806568da: sub rax, qword ptr [rbp - 0x190]
    rax = v15575;

    // 0x1806568e1: sub rax, rdi
    rax = v15583;

    // 0x1806568f1: add r13, qword ptr [rbp - 0x178]
    r13 = v11441;

    // 0x1806568f8: add r13, rdi
    r13 = v15609;

    // 0x180656906: add r13, rcx
    r13 = v15617;

    // 0x180656910: mov r15, qword ptr [rbp - 0x68]
    r15 = v10276;

    // 0x18065692b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v14835;

    // 0x180656932: or rdi, qword ptr [rbp - 0x40]
    rdi = v14473;

    // 0x18065693d: mov r11, qword ptr [rbp - 0x80]
    r11 = v14417;

    // 0x180656941: or rdi, r11
    rdi = v15706;

    // 0x18065694b: mov r8, qword ptr [rbp - 0x20]
    r8 = v15135;

    // 0x180656957: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v11467;

    // 0x18065695e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v11519;

    // 0x180656965: sub rcx, rdx
    rcx = t92;

    // 0x180656972: add rsi, rdx
    rsi = v15746;

    // 0x180656982: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v11480;

    // 0x180656989: sub r9, rdx
    r9 = t93;

    // 0x180656996: add rcx, r9
    rcx = t94;

    // 0x1806569aa: add rdx, rdi
    rdx = v15784;

    // 0x1806569bd: mov r13, qword ptr [rbp - 0x28]
    r13 = v14963;

    // 0x1806569c5: add rdi, r9
    rdi = v15852;

    // 0x1806569c8: sub rcx, rdi
    rcx = v15803;

    // 0x1806569cb: mov rdi, rcx
    rdi = v15864;

    // 0x1806569e2: sub r10, r9
    r10 = v15887;

    // 0x1806569e5: sub r10, rdi
    r10 = v15895;

    // 0x1806569f5: add r9, rdx
    r9 = v15824;

    // 0x1806569f8: sub rcx, rdi
    rcx = v15864;

    // 0x1806569fb: add r9, rdi
    r9 = v15921;

    // 0x1806569fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v15199;

    // 0x180656a06: sub rcx, rbx
    rcx = v15929;

    // 0x180656a09: add r9, rbx
    r9 = v15937;

    // 0x180656a1d: add rdx, rcx
    rdx = v15969;

    // 0x180656a27: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v10865;

    // 0x180656a35: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v11493;

    // 0x180656a3c: mov r9, qword ptr [rbp - 0x70]
    r9 = v11789;

    // 0x180656a40: sub rdi, r9
    rdi = v16009;

    // 0x180656a43: mov rcx, r14
    rcx = v15627;

    // 0x180656a4a: or rcx, r10
    rcx = v15945;

    // 0x180656a4d: mov rbx, r10
    rbx = v15945;

    // 0x180656a62: or rax, rcx
    rax = v16066;

    // 0x180656a65: imul rax, rdi
    rax = v16013;

    // 0x180656a69: mov rdx, rax
    rdx = v16075;

    // 0x180656a6c: mov r10, qword ptr [rbp - 0x118]
    r10 = v11506;

    // 0x180656a73: mov rax, r10
    rax = v16081;

    // 0x180656a76: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13354;

    // 0x180656a7d: sub rax, rcx
    rax = t95;

    // 0x180656a80: mov rdi, r13
    rdi = v15850;

    // 0x180656a83: or rdi, rbx
    rdi = v16041;

    // 0x180656a86: or rdi, r11
    rdi = v15706;

    // 0x180656a89: or rdi, r8
    rdi = v15726;

    // 0x180656a8c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v15688;

    // 0x180656a93: or rdi, r12
    rdi = v16118;

    // 0x180656a96: or rdi, r14
    rdi = v15627;

    // 0x180656a9d: add rdx, r9
    rdx = v16079;

    // 0x180656aa7: mov r11, rcx
    r11 = v16085;

    // 0x180656aaa: add rdi, rcx
    rdi = v16085;

    // 0x180656ab4: mov rbx, qword ptr [rbp - 0x128]
    rbx = v11545;

    // 0x180656abb: sub rbx, rcx
    rbx = t96;

    // 0x180656abe: mov rdi, qword ptr [rbp - 0x130]
    rdi = v11532;

    // 0x180656ac5: sbb rdi, r10
    rdi = t97;

    // 0x180656ac8: mov r8, r10
    r8 = v16081;

    // 0x180656aeb: mov rax, qword ptr [rbp - 0x88]
    rax = v13013;

    // 0x180656afc: mov r10, qword ptr [rbp - 0x18]
    r10 = v14624;

    // 0x180656b0d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10309;

    // 0x180656b1e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10777;

    // 0x180656b3a: or rax, rcx
    rax = v16305;

    // 0x180656b3d: or rax, r10
    rax = v16263;

    // 0x180656b40: mov rcx, rax
    rcx = v16350;

    // 0x180656b47: mov r10, rdi
    r10 = v16190;

    // 0x180656b4d: mov r9, rbx
    r9 = v16180;

    // 0x180656b50: mov rdi, rax
    rdi = v16365;

    // 0x180656b53: add rdx, rcx
    rdx = v16359;

    // 0x180656b56: add r11, rax
    r11 = v16157;

    // 0x180656b59: mov rcx, rdx
    rcx = v16374;

    // 0x180656b5c: adc rcx, r8
    rcx = t98;

    // 0x180656b5f: mov rax, qword ptr [rbp - 0x78]
    rax = v10961;

    // 0x180656b73: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v15638;

    // 0x180656b88: mov rbx, qword ptr [rbp - 0x120]
    rbx = v9868;

    // 0x180656b92: mov r14, qword ptr [rbp - 0xe8]
    r14 = v13442;

    // 0x180656b99: sub r14, rdi
    r14 = v16455;

    // 0x180656b9c: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13461;

    // 0x180656ba3: sbb r15, rdx
    r15 = t99;

    // 0x180656bb2: add r11, r14
    r11 = v16382;

    // 0x180656bb5: adc rcx, r15
    rcx = t100;

    // 0x180656bd0: mov r8, qword ptr [rbp - 0x48]
    r8 = v15240;

    // 0x180656bdb: mov rsi, r9
    rsi = v16370;

    // 0x180656bde: sub rsi, rdi
    rsi = v16559;

    // 0x180656be1: sbb r10, rdx
    r10 = t101;

    // 0x180656be4: sub rsi, r14
    rsi = v16561;

    // 0x180656be7: sbb r10, r15
    r10 = t102;

    // 0x180656bf2: add rsi, r11
    rsi = v16494;

    // 0x180656bfc: adc r10, rcx
    r10 = t103;

    // 0x180656c06: mov rax, qword ptr [rbp - 0x1b0]
    rax = v14248;

    // 0x180656c14: mov r8, qword ptr [rbp - 0xd0]
    r8 = v14026;

    // 0x180656c1e: or r8, r12
    r8 = v16650;

    // 0x180656c2f: mov r15, qword ptr [rbp - 0x70]
    r15 = v11789;

    // 0x180656c45: mov rax, r8
    rax = v16674;

    // 0x180656c4c: add rax, rsi
    rax = v16670;

    // 0x180656c5b: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v12698;

    // 0x180656c62: add rdi, rcx
    rdi = v16704;

    // 0x180656c65: add rcx, qword ptr [rbp - 0x38]
    rcx = v12604;

    // 0x180656c69: add rdi, r8
    rdi = v16706;

    // 0x180656c75: add rcx, r8
    rcx = v16714;

    // 0x180656c78: mov rsi, r8
    rsi = v16694;

    // 0x180656c7b: sub rsi, rdi
    rsi = v16746;

    // 0x180656c7e: add rsi, rdx
    rsi = v16734;

    // 0x180656c81: add rax, rdi
    rax = v16730;

    // 0x180656c84: sub rcx, rdi
    rcx = v16738;

    // 0x180656c87: mov rdx, rsi
    rdx = v16756;

    // 0x180656c8f: add rax, rdx
    rax = v16782;

    // 0x180656c92: sub rcx, rdx
    rcx = v16772;

    // 0x180656c95: sub rsi, rdx
    rsi = v16756;

    // 0x180656c9d: add rax, rcx
    rax = v16810;

    // 0x180656ca0: sub rsi, rcx
    rsi = v16802;

    // 0x180656ca8: add rsi, rax
    rsi = v16814;

    // 0x180656cab: mov rbx, qword ptr [rbp - 0x118]
    rbx = v11506;

    // 0x180656cb2: mov r12, rbx
    r12 = v16842;

    // 0x180656cb5: neg r12
    r12 = t104;

    // 0x180656cbe: sbb r13, r13
    r13 = t105;

    // 0x180656cc1: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v11573;

    // 0x180656cc8: sub r15, rbx
    r15 = t106;

    // 0x180656ccb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11560;

    // 0x180656cd7: sbb rdx, rax
    rdx = t107;

    // 0x180656ce1: mov rax, qword ptr [rbp - 0x18]
    rax = v16263;

    // 0x180656ce5: mov r8, rax
    r8 = v16897;

    // 0x180656cef: mov r9, rax
    r9 = v16905;

    // 0x180656cf2: mov r10, rdx
    r10 = v16906;

    // 0x180656cf5: or r10, r8
    r10 = v16901;

    // 0x180656cf8: mov rdi, rax
    rdi = v16905;

    // 0x180656cfb: add rdi, rbx
    rdi = v16842;

    // 0x180656cfe: adc r8, rdx
    r8 = t108;

    // 0x180656d01: mov rdx, rax
    rdx = v16905;

    // 0x180656d11: sbb r14, r10
    r14 = v16960;

    // 0x180656d14: mov rax, qword ptr [rbp - 0x108]
    rax = v15981;

    // 0x180656d1b: mov r11, qword ptr [rbp - 0x120]
    r11 = v9868;

    // 0x180656d29: mov rax, qword ptr [rbp - 0x58]
    rax = v12956;

    // 0x180656d2d: sub rax, rbx
    rax = t109;

    // 0x180656d30: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12977;

    // 0x180656d34: sbb rcx, 0
    rcx = t110;

    // 0x180656d38: sub rax, r9
    rax = v16987;

    // 0x180656d3b: sbb rcx, r10
    rcx = t111;

    // 0x180656d3e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v16325;

    // 0x180656d4d: add rdi, rax
    rdi = v16923;

    // 0x180656d50: adc r8, rcx
    r8 = t112;

    // 0x180656d53: sub rdx, rax
    rdx = v16952;

    // 0x180656d56: sbb r14, rcx
    r14 = v16962;

    // 0x180656d59: add rdx, r15
    rdx = v16866;

    // 0x180656d5c: adc r14, qword ptr [rbp - 0x138]
    r14 = t113;

    // 0x180656d63: mov rbx, r14
    rbx = v17071;

    // 0x180656d66: mov r9, qword ptr [rbp - 0x140]
    r9 = v16305;

    // 0x180656d75: add rdi, r9
    rdi = v17031;

    // 0x180656d78: adc r8, rbx
    r8 = t114;

    // 0x180656d7b: mov r15, qword ptr [rbp - 0x110]
    r15 = v16138;

    // 0x180656d89: sub r12, qword ptr [rbp - 0x38]
    r12 = v16846;

    // 0x180656d8d: sbb r13, r10
    r13 = t115;

    // 0x180656d90: mov r10, qword ptr [rbp - 0x98]
    r10 = v16159;

    // 0x180656d9e: add r12, qword ptr [rbp - 0x70]
    r12 = v17120;

    // 0x180656da2: adc r13, 0
    r13 = t116;

    // 0x180656da6: mov r10, qword ptr [rbp - 0x130]
    r10 = v16620;

    // 0x180656db4: sub r12, rax
    r12 = v17149;

    // 0x180656db7: sbb r13, rcx
    r13 = t117;

    // 0x180656dba: sub r12, r9
    r12 = v17178;

    // 0x180656dbd: sbb r13, rbx
    r13 = t118;

    // 0x180656dc0: mov rax, qword ptr [rbp - 0x68]
    rax = v16404;

    // 0x180656dcc: add rdi, r12
    rdi = v17091;

    // 0x180656dcf: adc r8, r13
    r8 = t119;

    // 0x180656dd2: mov rax, qword ptr [rbp - 0x128]
    rax = v16601;

    // 0x180656de0: sub rdx, r9
    rdx = v17063;

    // 0x180656de3: sbb r14, rbx
    r14 = t120;

    // 0x180656de6: sub rdx, r12
    rdx = v17249;

    // 0x180656de9: sbb r14, r13
    r14 = t121;

    // 0x180656dec: mov rax, qword ptr [rbp - 0x48]
    rax = v16541;

    // 0x180656df8: add rdx, rdi
    rdx = v17220;

    // 0x180656dfb: adc r14, r8
    r14 = t122;

    // 0x180656e13: mov r12, r11
    r12 = v16972;

    // 0x180656e20: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13963;

    // 0x180656e2a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14473;

    // 0x180656e32: add rax, rcx
    rax = v17344;

    // 0x180656e35: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15547;

    // 0x180656e3f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v11441;

    // 0x180656e56: mov r10, qword ptr [rbp - 0x20]
    r10 = v15135;

    // 0x180656e5e: sub rdx, rcx
    rdx = v17370;

    // 0x180656e61: mov r8, rdx
    r8 = v17404;

    // 0x180656e71: add rcx, rax
    rcx = v17380;

    // 0x180656e81: mov r11, qword ptr [rbp - 0x60]
    r11 = v15627;

    // 0x180656e89: add rax, rdx
    rax = v17434;

    // 0x180656eba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14417;

    // 0x180656eda: add rbx, rcx
    rbx = v17510;

    // 0x180656ee1: sub rcx, rbx
    rcx = v17506;

    // 0x180656ee4: mov r9, qword ptr [rbp - 0x90]
    r9 = v14835;

    // 0x180656eef: sub rcx, r9
    rcx = v17524;

    // 0x180656efc: add rdx, rcx
    rdx = v17546;

    // 0x180656f04: sub rcx, rdx
    rcx = v17538;

    // 0x180656f11: add rsi, rcx
    rsi = v17568;

    // 0x180656f18: sub rcx, rsi
    rcx = v17560;

    // 0x180656f25: add rdi, rcx
    rdi = v17590;

    // 0x180656f2d: sub rcx, rdi
    rcx = v17582;

    // 0x180656f3a: add r8, rcx
    r8 = v17612;

    // 0x180656f41: add rax, qword ptr [rbp - 0x180]
    rax = v11454;

    // 0x180656f48: add rax, rbx
    rax = v17626;

    // 0x180656f4b: add rax, r9
    rax = v17634;

    // 0x180656f4e: add rax, rdx
    rax = v17642;

    // 0x180656f51: add rax, rsi
    rax = v17650;

    // 0x180656f54: add rax, rdi
    rax = v17658;

    // 0x180656f57: add rax, r8
    rax = v17666;

    // 0x180656f72: pop rbp
    rbp = v10236;

    // 0x1803d10f2: mov rsp, r12
    rsp = v17340;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15774;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16970;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17107;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17136;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t123;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16834;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t124;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17742;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17740;

    // 0x180185aad: mov rdx, rcx
    rdx = v17740;

    // 0x180185ab0: imul rdx, rax
    rdx = t125;

    // 0x180185ab4: mov r15, rdx
    r15 = v17894;

    // 0x180185ab7: shr r15, 0x20
    r15 = t126;

    // 0x180185abb: mov rcx, rdx
    rcx = v17894;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t127;

    // 0x180185ac2: shr r15, cl
    r15 = t128;

    // 0x180185ac5: xor r15, rdx
    r15 = t129;

    // 0x180185ac8: imul r15, rax
    r15 = t130;

    // 0x180185acc: xor r15, rbx
    r15 = t131;

    // 0x180185ad9: imul rax, r15
    rax = t132;

    // 0x180185ae4: neg rax
    rax = t133;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t134;

    // 0x180185b00: neg rax
    rax = t135;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t136;

    // 0x180185b1c: neg rax
    rax = t137;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t138;

    // 0x180185b38: neg rax
    rax = t139;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t140;

    // 0x180185b57: xor r8, rbx
    r8 = t141;

    // 0x180185b5a: xor r8, rax
    r8 = t142;

    // 0x180185b67: imul rax, r15
    rax = t143;

    // 0x180185b72: sub r9, rax
    r9 = t144;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee7f = t152;
    *(uint8_t*)0x7fff001fee7e = t153;
    *(uint8_t*)0x7fff001fee7d = t154;
    *(uint8_t*)0x7fff001fee7c = t155;
    *(uint8_t*)0x7fff001fee7b = t156;
    *(uint8_t*)0x7fff001fee7a = t157;
    *(uint8_t*)0x7fff001fee79 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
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
    *(uint8_t*)0x7fff001feee7 = t180;
    *(uint8_t*)0x7fff001feee6 = t181;
    *(uint8_t*)0x7fff001feee5 = t182;
    *(uint8_t*)0x7fff001feee4 = t183;
    *(uint8_t*)0x7fff001feee3 = t184;
    *(uint8_t*)0x7fff001feee2 = t185;
    *(uint8_t*)0x7fff001feee1 = t186;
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
    *(uint8_t*)0x7fff001feeff = t187;
    *(uint8_t*)0x7fff001feefe = t188;
    *(uint8_t*)0x7fff001feefd = t189;
    *(uint8_t*)0x7fff001feefc = t190;
    *(uint8_t*)0x7fff001feefb = t191;
    *(uint8_t*)0x7fff001feefa = t192;
    *(uint8_t*)0x7fff001feef9 = t193;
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
    *(uint8_t*)0x7fff001fef0f = t194;
    *(uint8_t*)0x7fff001fef0e = t195;
    *(uint8_t*)0x7fff001fef0d = t196;
    *(uint8_t*)0x7fff001fef0c = t197;
    *(uint8_t*)0x7fff001fef0b = t198;
    *(uint8_t*)0x7fff001fef0a = t199;
    *(uint8_t*)0x7fff001fef09 = t200;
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
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef7f = t215;
    *(uint8_t*)0x7fff001fef7e = t216;
    *(uint8_t*)0x7fff001fef7d = t217;
    *(uint8_t*)0x7fff001fef7c = t218;
    *(uint8_t*)0x7fff001fef7b = t219;
    *(uint8_t*)0x7fff001fef7a = t220;
    *(uint8_t*)0x7fff001fef79 = t221;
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
    *(uint8_t*)0x7fff001fefbf = t222;
    *(uint8_t*)0x7fff001fefbe = t223;
    *(uint8_t*)0x7fff001fefbd = t224;
    *(uint8_t*)0x7fff001fefbc = t225;
    *(uint8_t*)0x7fff001fefbb = t226;
    *(uint8_t*)0x7fff001fefba = t227;
    *(uint8_t*)0x7fff001fefb9 = t228;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039e5aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18094d59f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18094d5b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806557f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180655804: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180655825: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb022c3e210a32ad;

    // 0x18065583b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb022c3e210a32ae;

    // 0x180655841: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2838;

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

    // 0x18065597e: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x180655994: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v3288;

    // 0x1806559a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3306;

    // 0x1806559ed: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v3394;

    // 0x180655a07: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x180655a21: cmp r13, rax
    *(bytes<0>*)<sym> = 0x91761b7655c1a5df;

    // 0x180655a37: cmp r13, rax
    *(bytes<0>*)<sym> = 0x91761b7655c1a5e0;

    // 0x180655a3d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3490;

    // 0x180655a54: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3509;

    // 0x180655a66: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3538;

    // 0x180655a6a: cmp rax, rsi
    *(bytes<0>*)<sym> = v3529;

    // 0x180655b8c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4c76a4708f87ffbd;

    // 0x180655ba1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3918;

    // 0x180655bc8: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3970;

    // 0x180655bd3: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v3983;

    // 0x180655bde: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t229;
    *(uint8_t*)0x7fff001fec6e = t230;
    *(uint8_t*)0x7fff001fec6d = t231;
    *(uint8_t*)0x7fff001fec6c = t232;
    *(uint8_t*)0x7fff001fec6b = t233;
    *(uint8_t*)0x7fff001fec6a = t234;
    *(uint8_t*)0x7fff001fec69 = t235;
    *(uint64_t*)0x7fff001fec68 = v3996;

    // 0x180655bec: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t236;
    *(uint8_t*)0x7fff001fec66 = t237;
    *(uint8_t*)0x7fff001fec65 = t238;
    *(uint8_t*)0x7fff001fec64 = t239;
    *(uint8_t*)0x7fff001fec63 = t240;
    *(uint8_t*)0x7fff001fec62 = t241;
    *(uint8_t*)0x7fff001fec61 = t242;
    *(uint64_t*)0x7fff001fec60 = v4009;

    // 0x180655bfa: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t243;
    *(uint8_t*)0x7fff001fec5e = t244;
    *(uint8_t*)0x7fff001fec5d = t245;
    *(uint8_t*)0x7fff001fec5c = t246;
    *(uint8_t*)0x7fff001fec5b = t247;
    *(uint8_t*)0x7fff001fec5a = t248;
    *(uint8_t*)0x7fff001fec59 = t249;
    *(uint64_t*)0x7fff001fec58 = v4022;

    // 0x180655c08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t250;
    *(uint8_t*)0x7fff001fed1e = t251;
    *(uint8_t*)0x7fff001fed1d = t252;
    *(uint8_t*)0x7fff001fed1c = t253;
    *(uint8_t*)0x7fff001fed1b = t254;
    *(uint8_t*)0x7fff001fed1a = t255;
    *(uint8_t*)0x7fff001fed19 = t256;
    *(uint64_t*)0x7fff001fed18 = v4035;

    // 0x180655c16: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t257;
    *(uint8_t*)0x7fff001fec76 = t258;
    *(uint8_t*)0x7fff001fec75 = t259;
    *(uint8_t*)0x7fff001fec74 = t260;
    *(uint8_t*)0x7fff001fec73 = t261;
    *(uint8_t*)0x7fff001fec72 = t262;
    *(uint8_t*)0x7fff001fec71 = t263;
    *(uint64_t*)0x7fff001fec70 = v4048;

    // 0x180655c24: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4061;

    // 0x180655c32: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4074;

    // 0x180655c47: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v4089;

    // 0x180655c55: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v4102;

    // 0x180655c63: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t264;
    *(uint8_t*)0x7fff001fecc6 = t265;
    *(uint8_t*)0x7fff001fecc5 = t266;
    *(uint8_t*)0x7fff001fecc4 = t267;
    *(uint8_t*)0x7fff001fecc3 = t268;
    *(uint8_t*)0x7fff001fecc2 = t269;
    *(uint8_t*)0x7fff001fecc1 = t270;
    *(uint64_t*)0x7fff001fecc0 = v4087;

    // 0x180655cdf: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fecc0 = v4234;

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
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x180656090: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x31fc1cd6a6055f4e;

    // 0x180656096: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5542;

    // 0x1806560c7: cmp r11d, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806560df: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18065615b: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5790;

    // 0x18065618a: cmp rcx, rax
    *(bytes<0>*)<sym> = t271;

    // 0x18065618d: adc r14d, 0
    *(bytes<0>*)<sym> = t272;

    // 0x1806561a3: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v5859;

    // 0x1806561ae: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t273;
    *(uint8_t*)0x7fff001fed5e = t274;
    *(uint8_t*)0x7fff001fed5d = t275;
    *(uint8_t*)0x7fff001fed5c = t276;
    *(uint8_t*)0x7fff001fed5b = t277;
    *(uint8_t*)0x7fff001fed5a = t278;
    *(uint8_t*)0x7fff001fed59 = t279;
    *(uint64_t*)0x7fff001fed58 = v5883;

    // 0x1806561eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t280;
    *(uint8_t*)0x7fff001fed4e = t281;
    *(uint8_t*)0x7fff001fed4d = t282;
    *(uint8_t*)0x7fff001fed4c = t283;
    *(uint8_t*)0x7fff001fed4b = t284;
    *(uint8_t*)0x7fff001fed4a = t285;
    *(uint8_t*)0x7fff001fed49 = t286;
    *(uint64_t*)0x7fff001fed48 = v5971;

    // 0x1806561f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t287;
    *(uint8_t*)0x7fff001fed56 = t288;
    *(uint8_t*)0x7fff001fed55 = t289;
    *(uint8_t*)0x7fff001fed54 = t290;
    *(uint8_t*)0x7fff001fed53 = t291;
    *(uint8_t*)0x7fff001fed52 = t292;
    *(uint8_t*)0x7fff001fed51 = t293;
    *(uint64_t*)0x7fff001fed50 = v5990;

    // 0x180656226: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t294;
    *(uint8_t*)0x7fff001fed86 = t295;
    *(uint8_t*)0x7fff001fed85 = t296;
    *(uint8_t*)0x7fff001fed84 = t297;
    *(uint8_t*)0x7fff001fed83 = t298;
    *(uint8_t*)0x7fff001fed82 = t299;
    *(uint8_t*)0x7fff001fed81 = t300;
    *(uint64_t*)0x7fff001fed80 = v6046;

    // 0x180656230: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t301;
    *(uint8_t*)0x7fff001fec8e = t302;
    *(uint8_t*)0x7fff001fec8d = t303;
    *(uint8_t*)0x7fff001fec8c = t304;
    *(uint8_t*)0x7fff001fec8b = t305;
    *(uint8_t*)0x7fff001fec8a = t306;
    *(uint8_t*)0x7fff001fec89 = t307;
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
    *(bytes<0>*)<sym> = 0x800c8aebbaa392d8;

    // 0x1806563a8: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6555;

    // 0x1806563f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4751c58cf6c80e1e;

    // 0x1806563fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v6660;

    // 0x180656454: cmp r14, rax
    *(bytes<0>*)<sym> = 0x237d435bcdfbf891;

    // 0x18065645a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v6777;

    // 0x1806564ac: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fecc0 = v6863;

    // 0x1806564ee: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6946;

    // 0x1806564fa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6966;

    // 0x18065651b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7002;

    // 0x180656530: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57e62ef74dcf4b4c;

    // 0x18065659c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xac7b105c2167fa4e;

    // 0x1806565a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7152;

    // 0x1806565f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb4db2870eb2320a8;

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
    *(bytes<0>*)<sym> = 0x6170038ad2e056d6;

    // 0x1806567a0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7768;

    // 0x1806567e6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x783fcb64d0d2bf58;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = t308;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t309;

    // 0x1806567f9: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t310;

    // 0x180656840: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001feccf = t301;
    *(uint8_t*)0x7fff001fecce = t302;
    *(uint8_t*)0x7fff001feccd = t303;
    *(uint8_t*)0x7fff001feccc = t304;
    *(uint8_t*)0x7fff001feccb = t305;
    *(uint8_t*)0x7fff001fecca = t306;
    *(uint8_t*)0x7fff001fecc9 = t307;
    *(uint8_t*)0x7fff001fecc8 = t311;
    *(uint8_t*)0x7fff001fecc7 = t294;
    *(uint8_t*)0x7fff001fecc6 = t295;
    *(uint8_t*)0x7fff001fecc5 = t296;
    *(uint8_t*)0x7fff001fecc4 = t297;
    *(uint8_t*)0x7fff001fecc3 = t298;
    *(uint8_t*)0x7fff001fecc2 = t299;
    *(uint8_t*)0x7fff001fecc1 = t300;
    *(uint128_t*)0x7fff001fecc0 = v7865;

    // 0x180656864: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbdf2bfecd994cb83;

    // 0x1806568b8: mov qword ptr [rcx + r9], r10
    *(uint64_t*)0x7fff001fecc0 = v8051;

    // 0x1806568c6: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v8075;

    // 0x180656909: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v8166;

    // 0x180656936: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v8216;

    // 0x180656a20: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t312;
    *(uint8_t*)0x7fff001fed2e = t313;
    *(uint8_t*)0x7fff001fed2d = t314;
    *(uint8_t*)0x7fff001fed2c = t315;
    *(uint8_t*)0x7fff001fed2b = t316;
    *(uint8_t*)0x7fff001fed2a = t317;
    *(uint8_t*)0x7fff001fed29 = t318;
    *(uint64_t*)0x7fff001fed28 = v8509;

    // 0x180656a46: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v8155;

    // 0x180656aa0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t319;
    *(uint8_t*)0x7fff001fed26 = t320;
    *(uint8_t*)0x7fff001fed25 = t321;
    *(uint8_t*)0x7fff001fed24 = t322;
    *(uint8_t*)0x7fff001fed23 = t323;
    *(uint8_t*)0x7fff001fed22 = t324;
    *(uint8_t*)0x7fff001fed21 = t325;
    *(uint64_t*)0x7fff001fed20 = v8666;

    // 0x180656aad: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t326;
    *(uint8_t*)0x7fff001fed9e = t327;
    *(uint8_t*)0x7fff001fed9d = t328;
    *(uint8_t*)0x7fff001fed9c = t329;
    *(uint8_t*)0x7fff001fed9b = t330;
    *(uint8_t*)0x7fff001fed9a = t331;
    *(uint8_t*)0x7fff001fed99 = t332;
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
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v8302;

    // 0x180656bd7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v9069;

    // 0x180656bf5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t340;
    *(uint8_t*)0x7fff001fed0e = t341;
    *(uint8_t*)0x7fff001fed0d = t342;
    *(uint8_t*)0x7fff001fed0c = t343;
    *(uint8_t*)0x7fff001fed0b = t344;
    *(uint8_t*)0x7fff001fed0a = t345;
    *(uint8_t*)0x7fff001fed09 = t346;
    *(uint64_t*)0x7fff001fed08 = v9129;

    // 0x180656bff: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t347;
    *(uint8_t*)0x7fff001fed06 = t348;
    *(uint8_t*)0x7fff001fed05 = t349;
    *(uint8_t*)0x7fff001fed04 = t350;
    *(uint8_t*)0x7fff001fed03 = t351;
    *(uint8_t*)0x7fff001fed02 = t352;
    *(uint8_t*)0x7fff001fed01 = t353;
    *(uint64_t*)0x7fff001fed00 = v9148;

    // 0x180656cda: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t354;
    *(uint8_t*)0x7fff001fecfe = t355;
    *(uint8_t*)0x7fff001fecfd = t356;
    *(uint8_t*)0x7fff001fecfc = t357;
    *(uint8_t*)0x7fff001fecfb = t358;
    *(uint8_t*)0x7fff001fecfa = t359;
    *(uint8_t*)0x7fff001fecf9 = t360;
    *(uint64_t*)0x7fff001fecf8 = v9406;

    // 0x180656d04: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t361;
    *(uint8_t*)0x7fff001fedfe = t362;
    *(uint8_t*)0x7fff001fedfd = t363;
    *(uint8_t*)0x7fff001fedfc = t364;
    *(uint8_t*)0x7fff001fedfb = t365;
    *(uint8_t*)0x7fff001fedfa = t366;
    *(uint8_t*)0x7fff001fedf9 = t367;
    *(uint64_t*)0x7fff001fedf8 = v9433;

    // 0x180656d22: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
    *(uint64_t*)0x7fff001feec0 = v9498;

    // 0x180656d82: mov qword ptr [r11 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
    *(uint64_t*)0x7fff001feef8 = v9635;

    // 0x180656d97: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
    *(uint64_t*)0x7fff001fef30 = v9664;

    // 0x180656dad: mov qword ptr [r11 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t389;
    *(uint8_t*)0x7fff001fef8e = t390;
    *(uint8_t*)0x7fff001fef8d = t391;
    *(uint8_t*)0x7fff001fef8c = t392;
    *(uint8_t*)0x7fff001fef8b = t393;
    *(uint8_t*)0x7fff001fef8a = t394;
    *(uint8_t*)0x7fff001fef89 = t395;
    *(uint64_t*)0x7fff001fef88 = v9693;

    // 0x180656dd9: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t396;
    *(uint8_t*)0x7fff001fef86 = t397;
    *(uint8_t*)0x7fff001fef85 = t398;
    *(uint8_t*)0x7fff001fef84 = t399;
    *(uint8_t*)0x7fff001fef83 = t400;
    *(uint8_t*)0x7fff001fef82 = t401;
    *(uint8_t*)0x7fff001fef81 = t402;
    *(uint64_t*)0x7fff001fef80 = v9764;

    // 0x180656dfe: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v9362;

    // 0x180656e05: mov qword ptr [r11 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t403;
    *(uint8_t*)0x7fff001fefce = t404;
    *(uint8_t*)0x7fff001fefcd = t405;
    *(uint8_t*)0x7fff001fefcc = t406;
    *(uint8_t*)0x7fff001fefcb = t407;
    *(uint8_t*)0x7fff001fefca = t408;
    *(uint8_t*)0x7fff001fefc9 = t409;
    *(uint64_t*)0x7fff001fefc8 = v9827;

    // 0x180656e0c: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t410;
    *(uint8_t*)0x7fff001fefc6 = t411;
    *(uint8_t*)0x7fff001fefc5 = t412;
    *(uint8_t*)0x7fff001fefc4 = t413;
    *(uint8_t*)0x7fff001fefc3 = t414;
    *(uint8_t*)0x7fff001fefc2 = t415;
    *(uint8_t*)0x7fff001fefc1 = t416;
    *(uint64_t*)0x7fff001fefc0 = v9819;

    // 0x180656e8c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9976;

    // 0x180656ea8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10005;

    // 0x1806557f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v10236;

    // 0x180655804: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v9868;

    // 0x180655825: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa525befa185c4d95;

    // 0x18065583b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa525befa185c4d96;

    // 0x180655841: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10309;

    // 0x180655851: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180655861: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10353;

    // 0x18065586b: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18065586e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180655887: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10432;

    // 0x18065588b: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655937: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v10649;

    // 0x180655941: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18065597e: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v10616;

    // 0x180655994: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x3b;
    *(uint8_t*)0x7fff001fec4e = 0x6;
    *(uint8_t*)0x7fff001fec4d = 0x75;
    *(uint8_t*)0x7fff001fec4c = 0xb3;
    *(uint8_t*)0x7fff001fec4b = 0xe9;
    *(uint8_t*)0x7fff001fec4a = 0x92;
    *(uint8_t*)0x7fff001fec49 = 0x80;
    *(uint64_t*)0x7fff001fec48 = v10759;

    // 0x1806559a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v10777;

    // 0x1806559ed: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x9;
    *(uint8_t*)0x7fff001fec56 = 0x30;
    *(uint8_t*)0x7fff001fec55 = 0xd3;
    *(uint8_t*)0x7fff001fec54 = 0x48;
    *(uint8_t*)0x7fff001fec53 = 0x17;
    *(uint8_t*)0x7fff001fec52 = 0x24;
    *(uint8_t*)0x7fff001fec51 = 0x23;
    *(uint64_t*)0x7fff001fec50 = v10865;

    // 0x1806559fc: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180655a07: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10896;

    // 0x180655a21: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5b99ae324d13c0c7;

    // 0x180655a37: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5b99ae324d13c0c8;

    // 0x180655a3d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10961;

    // 0x180655a54: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v10980;

    // 0x180655a66: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11009;

    // 0x180655a6a: cmp rax, rsi
    *(bytes<0>*)<sym> = v11000;

    // 0x180655b8c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd22356bdae16f733;

    // 0x180655ba1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11389;

    // 0x180655bc8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x60;
    *(uint8_t*)0x7fff001fecbe = 0x86;
    *(uint8_t*)0x7fff001fecbd = 0xd1;
    *(uint8_t*)0x7fff001fecbc = 0xf;
    *(uint8_t*)0x7fff001fecbb = 0x59;
    *(uint8_t*)0x7fff001fecba = 0x2e;
    *(uint8_t*)0x7fff001fecb9 = 0xf2;
    *(uint64_t*)0x7fff001fecb8 = v11441;

    // 0x180655bd3: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v11454;

    // 0x180655bde: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t424;
    *(uint8_t*)0x7fff001fec6e = t425;
    *(uint8_t*)0x7fff001fec6d = t426;
    *(uint8_t*)0x7fff001fec6c = t427;
    *(uint8_t*)0x7fff001fec6b = t428;
    *(uint8_t*)0x7fff001fec6a = t429;
    *(uint8_t*)0x7fff001fec69 = t430;
    *(uint64_t*)0x7fff001fec68 = v11467;

    // 0x180655bec: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t431;
    *(uint8_t*)0x7fff001fec66 = t432;
    *(uint8_t*)0x7fff001fec65 = t433;
    *(uint8_t*)0x7fff001fec64 = t434;
    *(uint8_t*)0x7fff001fec63 = t435;
    *(uint8_t*)0x7fff001fec62 = t436;
    *(uint8_t*)0x7fff001fec61 = t437;
    *(uint64_t*)0x7fff001fec60 = v11480;

    // 0x180655bfa: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t438;
    *(uint8_t*)0x7fff001fec5e = t439;
    *(uint8_t*)0x7fff001fec5d = t440;
    *(uint8_t*)0x7fff001fec5c = t441;
    *(uint8_t*)0x7fff001fec5b = t442;
    *(uint8_t*)0x7fff001fec5a = t443;
    *(uint8_t*)0x7fff001fec59 = t444;
    *(uint64_t*)0x7fff001fec58 = v11493;

    // 0x180655c08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v11506;

    // 0x180655c16: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t452;
    *(uint8_t*)0x7fff001fec76 = t453;
    *(uint8_t*)0x7fff001fec75 = t454;
    *(uint8_t*)0x7fff001fec74 = t455;
    *(uint8_t*)0x7fff001fec73 = t456;
    *(uint8_t*)0x7fff001fec72 = t457;
    *(uint8_t*)0x7fff001fec71 = t458;
    *(uint64_t*)0x7fff001fec70 = v11519;

    // 0x180655c24: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t459;
    *(uint8_t*)0x7fff001fed06 = t460;
    *(uint8_t*)0x7fff001fed05 = t461;
    *(uint8_t*)0x7fff001fed04 = t462;
    *(uint8_t*)0x7fff001fed03 = t463;
    *(uint8_t*)0x7fff001fed02 = t464;
    *(uint8_t*)0x7fff001fed01 = t465;
    *(uint64_t*)0x7fff001fed00 = v11532;

    // 0x180655c32: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint8_t*)0x7fff001fed0b = t470;
    *(uint8_t*)0x7fff001fed0a = t471;
    *(uint8_t*)0x7fff001fed09 = t472;
    *(uint64_t*)0x7fff001fed08 = v11545;

    // 0x180655c47: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t473;
    *(uint8_t*)0x7fff001fecfe = t474;
    *(uint8_t*)0x7fff001fecfd = t475;
    *(uint8_t*)0x7fff001fecfc = t476;
    *(uint8_t*)0x7fff001fecfb = t477;
    *(uint8_t*)0x7fff001fecfa = t478;
    *(uint8_t*)0x7fff001fecf9 = t479;
    *(uint64_t*)0x7fff001fecf8 = v11560;

    // 0x180655c55: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t480;
    *(uint8_t*)0x7fff001fec46 = t481;
    *(uint8_t*)0x7fff001fec45 = t482;
    *(uint8_t*)0x7fff001fec44 = t483;
    *(uint8_t*)0x7fff001fec43 = t484;
    *(uint8_t*)0x7fff001fec42 = t485;
    *(uint8_t*)0x7fff001fec41 = t486;
    *(uint64_t*)0x7fff001fec40 = v11573;

    // 0x180655c63: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t487;
    *(uint8_t*)0x7fff001fecc6 = t488;
    *(uint8_t*)0x7fff001fecc5 = t489;
    *(uint8_t*)0x7fff001fecc4 = t490;
    *(uint8_t*)0x7fff001fecc3 = t491;
    *(uint8_t*)0x7fff001fecc2 = t492;
    *(uint8_t*)0x7fff001fecc1 = t493;
    *(uint64_t*)0x7fff001fecc0 = v11558;

    // 0x180655cdf: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fecc0 = v11705;

    // 0x180655cf0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v11752;

    // 0x180655cfa: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v11770;

    // 0x180655d10: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655d2a: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655d6f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11789;

    // 0x180655d84: cmp rax, r15
    *(bytes<0>*)<sym> = v11946;

    // 0x180655ddd: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655df7: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655e22: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v10276;

    // 0x180655e36: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v12221;

    // 0x180655e60: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12283;

    // 0x180655e68: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v12296;

    // 0x180655e84: cmp rcx, r15
    *(bytes<0>*)<sym> = v12317;

    // 0x180655eac: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v12388;

    // 0x180655ec2: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x6dc1dcc9;

    // 0x180655eda: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180655eef: cmp r14d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655f47: cmp r11, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v12572;

    // 0x180655f59: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v12604;

    // 0x180655fac: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x87;
    *(uint8_t*)0x7fff001fec7e = 0x79;
    *(uint8_t*)0x7fff001fec7d = 0x93;
    *(uint8_t*)0x7fff001fec7c = 0xe4;
    *(uint8_t*)0x7fff001fec7b = 0x9d;
    *(uint8_t*)0x7fff001fec7a = 0x33;
    *(uint8_t*)0x7fff001fec79 = 0x3;
    *(uint64_t*)0x7fff001fec78 = v12698;

    // 0x180655fbe: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12727;

    // 0x180655fcc: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v12746;

    // 0x180655fdc: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180655ff7: cmp r14d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655fff: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12833;

    // 0x180656039: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12895;

    // 0x180656055: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12930;

    // 0x180656073: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x87;
    *(uint8_t*)0x7fff001fedde = 0x86;
    *(uint8_t*)0x7fff001feddd = 0xb;
    *(uint8_t*)0x7fff001feddc = 0xe1;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0xfb;
    *(uint8_t*)0x7fff001fedd9 = 0xe3;
    *(uint64_t*)0x7fff001fedd8 = v12956;

    // 0x180656080: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v12977;

    // 0x180656090: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xfc1faf929d577a36;

    // 0x180656096: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13013;

    // 0x1806560c7: cmp r11d, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806560df: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18065615b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x16;
    *(uint8_t*)0x7fff001fed76 = 0xd5;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v13261;

    // 0x18065618a: cmp rcx, rax
    *(bytes<0>*)<sym> = t494;

    // 0x18065618d: adc r14d, 0
    *(bytes<0>*)<sym> = t495;

    // 0x1806561a3: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v13330;

    // 0x1806561ae: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = t499;
    *(uint8_t*)0x7fff001fed5b = t500;
    *(uint8_t*)0x7fff001fed5a = t501;
    *(uint8_t*)0x7fff001fed59 = t502;
    *(uint64_t*)0x7fff001fed58 = v13354;

    // 0x1806561eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t503;
    *(uint8_t*)0x7fff001fed4e = t504;
    *(uint8_t*)0x7fff001fed4d = t505;
    *(uint8_t*)0x7fff001fed4c = t506;
    *(uint8_t*)0x7fff001fed4b = t507;
    *(uint8_t*)0x7fff001fed4a = t508;
    *(uint8_t*)0x7fff001fed49 = t509;
    *(uint64_t*)0x7fff001fed48 = v13442;

    // 0x1806561f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v13461;

    // 0x180656217: mov dword ptr [rcx + r11], eax
    *(uint32_t*)0x7fff001fecc0 = 0x6dc1dcc9;

    // 0x180656226: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t517;
    *(uint8_t*)0x7fff001fed86 = t518;
    *(uint8_t*)0x7fff001fed85 = t519;
    *(uint8_t*)0x7fff001fed84 = t520;
    *(uint8_t*)0x7fff001fed83 = t521;
    *(uint8_t*)0x7fff001fed82 = t522;
    *(uint8_t*)0x7fff001fed81 = t523;
    *(uint64_t*)0x7fff001fed80 = v13517;

    // 0x180656230: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t524;
    *(uint8_t*)0x7fff001fec8e = t525;
    *(uint8_t*)0x7fff001fec8d = t526;
    *(uint8_t*)0x7fff001fec8c = t527;
    *(uint8_t*)0x7fff001fec8b = t528;
    *(uint8_t*)0x7fff001fec8a = t529;
    *(uint8_t*)0x7fff001fec89 = t530;
    *(uint64_t*)0x7fff001fec88 = v13536;

    // 0x180656248: cmp r8d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x180656261: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180656283: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13658;

    // 0x180656291: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13678;

    // 0x1806562a4: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13701;

    // 0x1806562b6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v13732;

    // 0x1806562d7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v13758;

    // 0x18065637a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x16;
    *(uint8_t*)0x7fff001fed46 = 0x17;
    *(uint8_t*)0x7fff001fed45 = 0x48;
    *(uint8_t*)0x7fff001fed44 = 0xf8;
    *(uint8_t*)0x7fff001fed43 = 0x1a;
    *(uint8_t*)0x7fff001fed42 = 0xec;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v13963;

    // 0x18065638e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13983;

    // 0x1806563a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbeffc7f1aa69e534;

    // 0x1806563a8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14026;

    // 0x1806563b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806563f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5db4392f698bc105;

    // 0x1806563fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14131;

    // 0x180656407: mov dword ptr [rbp - 0x14c], edi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180656454: cmp r14, rax
    *(bytes<0>*)<sym> = 0xea3f575f0350b04c;

    // 0x18065645a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14248;

    // 0x180656465: mov dword ptr [rbp - 0x148], r9d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1806564ac: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fecc0 = v14334;

    // 0x1806564ee: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14417;

    // 0x1806564fa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v14437;

    // 0x18065651b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14473;

    // 0x180656530: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x27867527262ef3a8;

    // 0x180656543: movsd xmm1, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t531;

    // 0x180656582: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff87860be120fbe304;

    // 0x18065659c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8275a7ab6ba4d304;

    // 0x1806565a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v14624;

    // 0x1806565f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4be0f566d1570c2b;

    // 0x1806565fb: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x180656650: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14835;

    // 0x180656698: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xdc;
    *(uint8_t*)0x7fff001fed36 = 0x1d;
    *(uint8_t*)0x7fff001fed35 = 0x2a;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0x33;
    *(uint8_t*)0x7fff001fed32 = 0xc5;
    *(uint8_t*)0x7fff001fed31 = 0x76;
    *(uint64_t*)0x7fff001fed30 = v14922;

    // 0x1806566bd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14963;

    // 0x1806566cb: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14903;

    // 0x180656750: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15135;

    // 0x180656758: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15153;

    // 0x180656780: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15199;

    // 0x180656797: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa1f37af7dedbe335;

    // 0x1806567a0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v15240;

    // 0x1806567e6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18ff32c6869a7d50;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = t532;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t533;

    // 0x1806567f9: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t534;

    // 0x180656840: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff32f = t524;
    *(uint8_t*)0x7fff001ff32e = t525;
    *(uint8_t*)0x7fff001ff32d = t526;
    *(uint8_t*)0x7fff001ff32c = t527;
    *(uint8_t*)0x7fff001ff32b = t528;
    *(uint8_t*)0x7fff001ff32a = t529;
    *(uint8_t*)0x7fff001ff329 = t530;
    *(uint8_t*)0x7fff001ff328 = t535;
    *(uint8_t*)0x7fff001ff327 = t517;
    *(uint8_t*)0x7fff001ff326 = t518;
    *(uint8_t*)0x7fff001ff325 = t519;
    *(uint8_t*)0x7fff001ff324 = t520;
    *(uint8_t*)0x7fff001ff323 = t521;
    *(uint8_t*)0x7fff001ff322 = t522;
    *(uint8_t*)0x7fff001ff321 = t523;
    *(uint128_t*)0x7fff001ff320 = v15337;

    // 0x180656864: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbe007a8cb40a0e5f;

    // 0x18065687d: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1806568b8: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fecc7 = 0x78;
    *(uint8_t*)0x7fff001fecc6 = 0x89;
    *(uint8_t*)0x7fff001fecc5 = 0x93;
    *(uint8_t*)0x7fff001fecc4 = 0xe0;
    *(uint8_t*)0x7fff001fecc3 = 0xe2;
    *(uint8_t*)0x7fff001fecc2 = 0xfc;
    *(uint8_t*)0x7fff001fecc1 = 0x22;
    *(uint64_t*)0x7fff001fecc0 = v15523;

    // 0x1806568c6: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xa1;
    *(uint8_t*)0x7fff001fed3e = 0x84;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xf0;
    *(uint8_t*)0x7fff001fed3b = 0xf9;
    *(uint8_t*)0x7fff001fed3a = 0x47;
    *(uint8_t*)0x7fff001fed39 = 0x7f;
    *(uint64_t*)0x7fff001fed38 = v15547;

    // 0x180656909: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x60;
    *(uint8_t*)0x7fff001fed7e = 0x86;
    *(uint8_t*)0x7fff001fed7d = 0xd1;
    *(uint8_t*)0x7fff001fed7c = 0xf;
    *(uint8_t*)0x7fff001fed7b = 0x59;
    *(uint8_t*)0x7fff001fed7a = 0x2e;
    *(uint8_t*)0x7fff001fed79 = 0xf2;
    *(uint64_t*)0x7fff001fed78 = v15638;

    // 0x180656936: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15688;

    // 0x180656a20: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15981;

    // 0x180656a46: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15627;

    // 0x180656aa0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t536;
    *(uint8_t*)0x7fff001fed26 = t537;
    *(uint8_t*)0x7fff001fed25 = t538;
    *(uint8_t*)0x7fff001fed24 = t539;
    *(uint8_t*)0x7fff001fed23 = t540;
    *(uint8_t*)0x7fff001fed22 = t541;
    *(uint8_t*)0x7fff001fed21 = t542;
    *(uint64_t*)0x7fff001fed20 = v16138;

    // 0x180656aad: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t543;
    *(uint8_t*)0x7fff001fed9e = t544;
    *(uint8_t*)0x7fff001fed9d = t545;
    *(uint8_t*)0x7fff001fed9c = t546;
    *(uint8_t*)0x7fff001fed9b = t547;
    *(uint8_t*)0x7fff001fed9a = t548;
    *(uint8_t*)0x7fff001fed99 = t549;
    *(uint64_t*)0x7fff001fed98 = v16159;

    // 0x180656b06: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16263;

    // 0x180656b27: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16305;

    // 0x180656b33: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16325;

    // 0x180656b84: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xdc;
    *(uint8_t*)0x7fff001fee06 = 0xe9;
    *(uint8_t*)0x7fff001fee05 = 0xd5;
    *(uint8_t*)0x7fff001fee04 = 0x30;
    *(uint8_t*)0x7fff001fee03 = 0x1f;
    *(uint8_t*)0x7fff001fee02 = 0x35;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v16423;

    // 0x180656b8f: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = 0xdc;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0xd5;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0x35;
    *(uint8_t*)0x7fff001fee41 = 0xfc;
    *(uint64_t*)0x7fff001fee40 = v16423;

    // 0x180656ba6: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16404;

    // 0x180656bb8: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v15774;

    // 0x180656bd7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16541;

    // 0x180656bf5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v16601;

    // 0x180656bff: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v16620;

    // 0x180656cda: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t571;
    *(uint8_t*)0x7fff001fecfe = t572;
    *(uint8_t*)0x7fff001fecfd = t573;
    *(uint8_t*)0x7fff001fecfc = t574;
    *(uint8_t*)0x7fff001fecfb = t575;
    *(uint8_t*)0x7fff001fecfa = t576;
    *(uint8_t*)0x7fff001fecf9 = t577;
    *(uint64_t*)0x7fff001fecf8 = v16878;

    // 0x180656d04: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16905;

    // 0x180656d22: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v16970;

    // 0x180656d82: mov qword ptr [r11 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t578;
    *(uint8_t*)0x7fff001feefe = t579;
    *(uint8_t*)0x7fff001feefd = t580;
    *(uint8_t*)0x7fff001feefc = t581;
    *(uint8_t*)0x7fff001feefb = t582;
    *(uint8_t*)0x7fff001feefa = t583;
    *(uint8_t*)0x7fff001feef9 = t584;
    *(uint64_t*)0x7fff001feef8 = v17107;

    // 0x180656d97: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t585;
    *(uint8_t*)0x7fff001fef36 = t586;
    *(uint8_t*)0x7fff001fef35 = t587;
    *(uint8_t*)0x7fff001fef34 = t588;
    *(uint8_t*)0x7fff001fef33 = t589;
    *(uint8_t*)0x7fff001fef32 = t590;
    *(uint8_t*)0x7fff001fef31 = t591;
    *(uint64_t*)0x7fff001fef30 = v17136;

    // 0x180656dad: mov qword ptr [r11 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t592;
    *(uint8_t*)0x7fff001fef8e = t593;
    *(uint8_t*)0x7fff001fef8d = t594;
    *(uint8_t*)0x7fff001fef8c = t595;
    *(uint8_t*)0x7fff001fef8b = t596;
    *(uint8_t*)0x7fff001fef8a = t597;
    *(uint8_t*)0x7fff001fef89 = t598;
    *(uint64_t*)0x7fff001fef88 = v17165;

    // 0x180656dd9: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t599;
    *(uint8_t*)0x7fff001fef86 = t600;
    *(uint8_t*)0x7fff001fef85 = t601;
    *(uint8_t*)0x7fff001fef84 = t602;
    *(uint8_t*)0x7fff001fef83 = t603;
    *(uint8_t*)0x7fff001fef82 = t604;
    *(uint8_t*)0x7fff001fef81 = t605;
    *(uint64_t*)0x7fff001fef80 = v17236;

    // 0x180656dfe: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16834;

    // 0x180656e05: mov qword ptr [r11 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t606;
    *(uint8_t*)0x7fff001fefce = t607;
    *(uint8_t*)0x7fff001fefcd = t608;
    *(uint8_t*)0x7fff001fefcc = t609;
    *(uint8_t*)0x7fff001fefcb = t610;
    *(uint8_t*)0x7fff001fefca = t611;
    *(uint8_t*)0x7fff001fefc9 = t612;
    *(uint64_t*)0x7fff001fefc8 = v17299;

    // 0x180656e0c: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t613;
    *(uint8_t*)0x7fff001fefc6 = t614;
    *(uint8_t*)0x7fff001fefc5 = t615;
    *(uint8_t*)0x7fff001fefc4 = t616;
    *(uint8_t*)0x7fff001fefc3 = t617;
    *(uint8_t*)0x7fff001fefc2 = t618;
    *(uint8_t*)0x7fff001fefc1 = t619;
    *(uint64_t*)0x7fff001fefc0 = v17291;

    // 0x180656e8c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v17448;

    // 0x180656ea8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v17477;

    // 0x1803d10f5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1803d10fa;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t620;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t621;

    // 0x1803d1102: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1107;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t622;
    *(uint8_t*)0x7fff001feff6 = t623;
    *(uint8_t*)0x7fff001feff5 = t624;
    *(uint8_t*)0x7fff001feff4 = t625;
    *(uint8_t*)0x7fff001feff3 = t626;
    *(uint8_t*)0x7fff001feff2 = t627;
    *(uint8_t*)0x7fff001feff1 = t628;
    *(uint64_t*)0x7fff001feff0 = v17748;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t629;
    *(uint8_t*)0x7fff001fefee = t630;
    *(uint8_t*)0x7fff001fefed = t631;
    *(uint8_t*)0x7fff001fefec = t632;
    *(uint8_t*)0x7fff001fefeb = t633;
    *(uint8_t*)0x7fff001fefea = t634;
    *(uint8_t*)0x7fff001fefe9 = t635;
    *(uint64_t*)0x7fff001fefe8 = v17752;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17762;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefde = t637;
    *(uint8_t*)0x7fff001fefdd = t638;
    *(uint8_t*)0x7fff001fefdc = t639;
    *(uint8_t*)0x7fff001fefdb = t640;
    *(uint8_t*)0x7fff001fefda = t641;
    *(uint8_t*)0x7fff001fefd9 = t642;
    *(uint64_t*)0x7fff001fefd8 = v17768;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t643;
    *(uint8_t*)0x7fff001fefd6 = t644;
    *(uint8_t*)0x7fff001fefd5 = t645;
    *(uint8_t*)0x7fff001fefd4 = t646;
    *(uint8_t*)0x7fff001fefd3 = t647;
    *(uint8_t*)0x7fff001fefd2 = t648;
    *(uint8_t*)0x7fff001fefd1 = t649;
    *(uint64_t*)0x7fff001fefd0 = v17726;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t650;
    *(uint8_t*)0x7fff001fefce = t651;
    *(uint8_t*)0x7fff001fefcd = t652;
    *(uint8_t*)0x7fff001fefcc = t653;
    *(uint8_t*)0x7fff001fefcb = t654;
    *(uint8_t*)0x7fff001fefca = t655;
    *(uint8_t*)0x7fff001fefc9 = t656;
    *(uint64_t*)0x7fff001fefc8 = v17760;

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
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;
```
