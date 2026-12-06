# Devirtualized pseudocode — chain bdll_1803d2e2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2e2a` |
| seed | `0xb743509fad57b348` |
| insns_emulated | `4000` |
| expected_insns | `1472` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd5ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6530 |
| stmts after lifting | 3169 |
| constant-only writes before fold | 2033 |
| constant-only writes after fold  | 2033 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 1294 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd5bc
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
   t10 = (v5929 + v5883)
   t11 = ((v5939 + v5833) + zext<?>(v5933))
   t12 = -(v5949)
   t13 = -((v5833 + zext<?>(v5953)))
   t14 = (v5951 + v5133)
   t15 = (v5963 + zext<?>(v5973))
   t16 = (v5971 - v5925)
   t17 = (v5990 - (v5921 + zext<?>(v6011)))
   t18 = (v6042 + v5931)
   t19 = ((v6038 + v5941) + zext<?>(v6048))
   t20 = zext<?>(v7859)
   t21 = zext<?>(v7862)
   t22 = zext<?>(v7865)
   t23 = (v8272 - v8274)
   t24 = (v8319 - v8312)
   t25 = (v8329 + v8321)
   t26 = (v8312 + v8339)
   t27 = (v8345 - v8352)
   t28 = (v8368 + v8360)
   t29 = (v8339 + v8380)
   t30 = (v8331 - v8384)
   t31 = (v8408 - v8352)
   t32 = (v8415 - v8380)
   t33 = (v8439 + v8431)
   t34 = (v8380 + v8352)
   t35 = (v8457 - v8475)
   t36 = (v8465 + v8475)
   t37 = (v8495 + v8487)
   t38 = (v8611 - v8613)
   t39 = (v8662 + v8613)
   t40 = -(v8613)
   t41 = -((v8609 + zext<?>(v8710)))
   t42 = extract<127:64>(zext<?>(v8708))
   t43 = (v8894 + v8887)
   t44 = (v8685 + v8893)
   t45 = ((v8918 + v8726) + zext<?>(v8912))
   t46 = (v8983 - v8900)
   t47 = (v8993 - (v8902 + zext<?>(v8987)))
   t48 = (v8910 + v9018)
   t49 = ((v8920 + v9014) + zext<?>(v9024))
   t50 = (v8891 - v8902)
   t51 = -(v9018)
   t52 = (v9097 - (v9014 + zext<?>(v9107)))
   t53 = (v9030 + zext<?>(v9131))
   t54 = -(v9372)
   t55 = -(zext<?>(v9376))
   t56 = -(v9370)
   t57 = -(zext<?>(v9396))
   t58 = extract<127:64>(zext<?>(v9394))
   t59 = (v9440 | v9429)
   t60 = (v9449 + v9370)
   t61 = ((v9429 + v9434) + zext<?>(v9453))
   t62 = -(v9467)
   t63 = -((v9442 + zext<?>(v9482)))
   t64 = (v9513 - v9370)
   t65 = (v9523 - zext<?>(v9517))
   t66 = (v9515 - v9438)
   t67 = (v9525 - (v9442 + zext<?>(v9535)))
   t68 = (v9451 + v9555)
   t69 = ((v9459 + v9551) + zext<?>(v9561))
   t70 = (v9480 - v9555)
   t71 = (v9490 - (v9551 + zext<?>(v9577)))
   t72 = (v9575 + v9394)
   t73 = ((v9583 + v9406) + zext<?>(v9593))
   t74 = (v9567 + zext<?>(v9621))
   t75 = (v9374 - v9433)
   t76 = (v9384 - (v9442 + zext<?>(v9650)))
   t77 = (v9656 + zext<?>(v9679))
   t78 = (v9677 - v9555)
   t79 = (v9685 - (v9551 + zext<?>(v9708)))
   t80 = (v9714 - zext<?>(v9724))
   t81 = (v9619 + v9744)
   t82 = ((v9627 + v9740) + zext<?>(v9750))
   t83 = (v9599 - zext<?>(v9779))
   t84 = (v9777 - v9744)
   t85 = (v9785 - (v9740 + zext<?>(v9795)))
   t86 = (v9756 + zext<?>(v9821))
   t87 = zext<?>(v10302)
   t88 = zext<?>(v10313)
   t89 = (v10420 * v10418)
   t90 = (v10426 >> 0x20)
   t91 = (v10435 >> 0x3c)
   t92 = (v10428 >> (zext<64>(extract<7:0>(v10437)) & 0x3f))
   t93 = (v10444 ^ v10422)
   t94 = (v10451 * v10418)
   t95 = (v10458 ^ v10416)
   t96 = (v10469 * v10462)
   t97 = -(v10471)
   t98 = (v10487 * v10462)
   t99 = -(v10489)
  t100 = (v10505 * v10462)
  t101 = -(v10507)
  t102 = (v10523 * v10462)
  t103 = -(v10525)
  t104 = (v10541 * v10462)
  t105 = (v10547 ^ v10416)
  t106 = (v10549 ^ v10543)
  t107 = (v10563 * v10462)
  t108 = (v10569 - v10565)
  t109 = extract<63:56>(v2059)
  t110 = extract<55:48>(v2059)
  t111 = extract<47:40>(v2059)
  t112 = extract<39:32>(v2059)
  t113 = extract<31:24>(v2059)
  t114 = extract<23:16>(v2059)
  t115 = extract<15:8>(v2059)
  t116 = extract<63:56>(v2050)
  t117 = extract<55:48>(v2050)
  t118 = extract<47:40>(v2050)
  t119 = extract<39:32>(v2050)
  t120 = extract<31:24>(v2050)
  t121 = extract<23:16>(v2050)
  t122 = extract<15:8>(v2050)
  t123 = extract<63:56>(v2056)
  t124 = extract<55:48>(v2056)
  t125 = extract<47:40>(v2056)
  t126 = extract<39:32>(v2056)
  t127 = extract<31:24>(v2056)
  t128 = extract<23:16>(v2056)
  t129 = extract<15:8>(v2056)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2049)
  t138 = extract<55:48>(v2049)
  t139 = extract<47:40>(v2049)
  t140 = extract<39:32>(v2049)
  t141 = extract<31:24>(v2049)
  t142 = extract<23:16>(v2049)
  t143 = extract<15:8>(v2049)
  t144 = extract<63:56>(v2055)
  t145 = extract<55:48>(v2055)
  t146 = extract<47:40>(v2055)
  t147 = extract<39:32>(v2055)
  t148 = extract<31:24>(v2055)
  t149 = extract<23:16>(v2055)
  t150 = extract<15:8>(v2055)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2051)
  t159 = extract<55:48>(v2051)
  t160 = extract<47:40>(v2051)
  t161 = extract<39:32>(v2051)
  t162 = extract<31:24>(v2051)
  t163 = extract<23:16>(v2051)
  t164 = extract<15:8>(v2051)
  t165 = extract<63:56>(v2247)
  t166 = extract<55:48>(v2247)
  t167 = extract<47:40>(v2247)
  t168 = extract<39:32>(v2247)
  t169 = extract<31:24>(v2247)
  t170 = extract<23:16>(v2247)
  t171 = extract<15:8>(v2247)
  t172 = extract<63:56>(v2058)
  t173 = extract<55:48>(v2058)
  t174 = extract<47:40>(v2058)
  t175 = extract<39:32>(v2058)
  t176 = extract<31:24>(v2058)
  t177 = extract<23:16>(v2058)
  t178 = extract<15:8>(v2058)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v3996)
  t194 = extract<55:48>(v3996)
  t195 = extract<47:40>(v3996)
  t196 = extract<39:32>(v3996)
  t197 = extract<31:24>(v3996)
  t198 = extract<23:16>(v3996)
  t199 = extract<15:8>(v3996)
  t200 = extract<63:56>(v4009)
  t201 = extract<55:48>(v4009)
  t202 = extract<47:40>(v4009)
  t203 = extract<39:32>(v4009)
  t204 = extract<31:24>(v4009)
  t205 = extract<23:16>(v4009)
  t206 = extract<15:8>(v4009)
  t207 = extract<63:56>(v4022)
  t208 = extract<55:48>(v4022)
  t209 = extract<47:40>(v4022)
  t210 = extract<39:32>(v4022)
  t211 = extract<31:24>(v4022)
  t212 = extract<23:16>(v4022)
  t213 = extract<15:8>(v4022)
  t214 = extract<63:56>(v4035)
  t215 = extract<55:48>(v4035)
  t216 = extract<47:40>(v4035)
  t217 = extract<39:32>(v4035)
  t218 = extract<31:24>(v4035)
  t219 = extract<23:16>(v4035)
  t220 = extract<15:8>(v4035)
  t221 = extract<63:56>(v4048)
  t222 = extract<55:48>(v4048)
  t223 = extract<47:40>(v4048)
  t224 = extract<39:32>(v4048)
  t225 = extract<31:24>(v4048)
  t226 = extract<23:16>(v4048)
  t227 = extract<15:8>(v4048)
  t228 = extract<63:56>(v4087)
  t229 = extract<55:48>(v4087)
  t230 = extract<47:40>(v4087)
  t231 = extract<39:32>(v4087)
  t232 = extract<31:24>(v4087)
  t233 = extract<23:16>(v4087)
  t234 = extract<15:8>(v4087)
  t235 = (v5824 - v5815)
  t236 = (extract<31:0>(v5835) + zext<?>(v5844))
  t237 = extract<63:56>(v5883)
  t238 = extract<55:48>(v5883)
  t239 = extract<47:40>(v5883)
  t240 = extract<39:32>(v5883)
  t241 = extract<31:24>(v5883)
  t242 = extract<23:16>(v5883)
  t243 = extract<15:8>(v5883)
  t244 = extract<63:56>(v5971)
  t245 = extract<55:48>(v5971)
  t246 = extract<47:40>(v5971)
  t247 = extract<39:32>(v5971)
  t248 = extract<31:24>(v5971)
  t249 = extract<23:16>(v5971)
  t250 = extract<15:8>(v5971)
  t251 = extract<63:56>(v5990)
  t252 = extract<55:48>(v5990)
  t253 = extract<47:40>(v5990)
  t254 = extract<39:32>(v5990)
  t255 = extract<31:24>(v5990)
  t256 = extract<23:16>(v5990)
  t257 = extract<15:8>(v5990)
  t258 = extract<63:56>(v6046)
  t259 = extract<55:48>(v6046)
  t260 = extract<47:40>(v6046)
  t261 = extract<39:32>(v6046)
  t262 = extract<31:24>(v6046)
  t263 = extract<23:16>(v6046)
  t264 = extract<15:8>(v6046)
  t265 = extract<63:56>(v6065)
  t266 = extract<55:48>(v6065)
  t267 = extract<47:40>(v6065)
  t268 = extract<39:32>(v6065)
  t269 = extract<31:24>(v6065)
  t270 = extract<23:16>(v6065)
  t271 = extract<15:8>(v6065)
  t272 = concat(0xffffffffffffffff, v6065)
  t273 = concat(0x0, v6046)
  t274 = concat(v6065, v6046)
  t275 = extract<7:0>(v6065)
  t276 = extract<63:56>(v8509)
  t277 = extract<55:48>(v8509)
  t278 = extract<47:40>(v8509)
  t279 = extract<39:32>(v8509)
  t280 = extract<31:24>(v8509)
  t281 = extract<23:16>(v8509)
  t282 = extract<15:8>(v8509)
  t283 = extract<63:56>(v8666)
  t284 = extract<55:48>(v8666)
  t285 = extract<47:40>(v8666)
  t286 = extract<39:32>(v8666)
  t287 = extract<31:24>(v8666)
  t288 = extract<23:16>(v8666)
  t289 = extract<15:8>(v8666)
  t290 = extract<63:56>(v8687)
  t291 = extract<55:48>(v8687)
  t292 = extract<47:40>(v8687)
  t293 = extract<39:32>(v8687)
  t294 = extract<31:24>(v8687)
  t295 = extract<23:16>(v8687)
  t296 = extract<15:8>(v8687)
  t297 = extract<63:56>(v8302)
  t298 = extract<55:48>(v8302)
  t299 = extract<47:40>(v8302)
  t300 = extract<39:32>(v8302)
  t301 = extract<31:24>(v8302)
  t302 = extract<23:16>(v8302)
  t303 = extract<15:8>(v8302)
  t304 = extract<63:56>(v9129)
  t305 = extract<55:48>(v9129)
  t306 = extract<47:40>(v9129)
  t307 = extract<39:32>(v9129)
  t308 = extract<31:24>(v9129)
  t309 = extract<23:16>(v9129)
  t310 = extract<15:8>(v9129)
  t311 = extract<63:56>(v9148)
  t312 = extract<55:48>(v9148)
  t313 = extract<47:40>(v9148)
  t314 = extract<39:32>(v9148)
  t315 = extract<31:24>(v9148)
  t316 = extract<23:16>(v9148)
  t317 = extract<15:8>(v9148)
  t318 = extract<63:56>(v9406)
  t319 = extract<55:48>(v9406)
  t320 = extract<47:40>(v9406)
  t321 = extract<39:32>(v9406)
  t322 = extract<31:24>(v9406)
  t323 = extract<23:16>(v9406)
  t324 = extract<15:8>(v9406)
  t325 = extract<63:56>(v9433)
  t326 = extract<55:48>(v9433)
  t327 = extract<47:40>(v9433)
  t328 = extract<39:32>(v9433)
  t329 = extract<31:24>(v9433)
  t330 = extract<23:16>(v9433)
  t331 = extract<15:8>(v9433)
  t332 = extract<63:56>(v9498)
  t333 = extract<55:48>(v9498)
  t334 = extract<47:40>(v9498)
  t335 = extract<39:32>(v9498)
  t336 = extract<31:24>(v9498)
  t337 = extract<23:16>(v9498)
  t338 = extract<15:8>(v9498)
  t339 = extract<63:56>(v9635)
  t340 = extract<55:48>(v9635)
  t341 = extract<47:40>(v9635)
  t342 = extract<39:32>(v9635)
  t343 = extract<31:24>(v9635)
  t344 = extract<23:16>(v9635)
  t345 = extract<15:8>(v9635)
  t346 = extract<63:56>(v9664)
  t347 = extract<55:48>(v9664)
  t348 = extract<47:40>(v9664)
  t349 = extract<39:32>(v9664)
  t350 = extract<31:24>(v9664)
  t351 = extract<23:16>(v9664)
  t352 = extract<15:8>(v9664)
  t353 = extract<63:56>(v9693)
  t354 = extract<55:48>(v9693)
  t355 = extract<47:40>(v9693)
  t356 = extract<39:32>(v9693)
  t357 = extract<31:24>(v9693)
  t358 = extract<23:16>(v9693)
  t359 = extract<15:8>(v9693)
  t360 = extract<63:56>(v9764)
  t361 = extract<55:48>(v9764)
  t362 = extract<47:40>(v9764)
  t363 = extract<39:32>(v9764)
  t364 = extract<31:24>(v9764)
  t365 = extract<23:16>(v9764)
  t366 = extract<15:8>(v9764)
  t367 = extract<63:56>(v9827)
  t368 = extract<55:48>(v9827)
  t369 = extract<47:40>(v9827)
  t370 = extract<39:32>(v9827)
  t371 = extract<31:24>(v9827)
  t372 = extract<23:16>(v9827)
  t373 = extract<15:8>(v9827)
  t374 = extract<63:56>(v9819)
  t375 = extract<55:48>(v9819)
  t376 = extract<47:40>(v9819)
  t377 = extract<39:32>(v9819)
  t378 = extract<31:24>(v9819)
  t379 = extract<23:16>(v9819)
  t380 = extract<15:8>(v9819)
  t381 = concat(v9696, v9697, v9698, v9699, v9700, v9701, v9702, v9703, v9767, v9768, v9769, v9770, v9771, v9772, v9773, v9774)
  t382 = concat(v9847, v9848, v9849, v9850, v9851, v9852, v9853, v9854, v9858, v9859, v9860, v9861, v9862, v9863, v9864, v9865)
  t383 = extract<63:56>(v10276)
  t384 = extract<55:48>(v10276)
  t385 = extract<47:40>(v10276)
  t386 = extract<39:32>(v10276)
  t387 = extract<31:24>(v10276)
  t388 = extract<23:16>(v10276)
  t389 = extract<15:8>(v10276)
  t390 = extract<63:56>(v10280)
  t391 = extract<55:48>(v10280)
  t392 = extract<47:40>(v10280)
  t393 = extract<39:32>(v10280)
  t394 = extract<31:24>(v10280)
  t395 = extract<23:16>(v10280)
  t396 = extract<15:8>(v10280)
  t397 = extract<63:56>(v10296)
  t398 = extract<55:48>(v10296)
  t399 = extract<47:40>(v10296)
  t400 = extract<39:32>(v10296)
  t401 = extract<31:24>(v10296)
  t402 = extract<23:16>(v10296)
  t403 = extract<15:8>(v10296)
  t404 = extract<63:56>(v10254)
  t405 = extract<55:48>(v10254)
  t406 = extract<47:40>(v10254)
  t407 = extract<39:32>(v10254)
  t408 = extract<31:24>(v10254)
  t409 = extract<23:16>(v10254)
  t410 = extract<15:8>(v10254)
  t411 = extract<63:56>(v10288)
  t412 = extract<55:48>(v10288)
  t413 = extract<47:40>(v10288)
  t414 = extract<39:32>(v10288)
  t415 = extract<31:24>(v10288)
  t416 = extract<23:16>(v10288)
  t417 = extract<15:8>(v10288)
  t418 = extract<7:0>(v10565)
  t419 = (0x2 * extract<7:0>(v10565))
  t420 = (0x3 * extract<7:0>(v10565))
  t421 = (0x4 * extract<7:0>(v10565))
  t422 = (0x5 * extract<7:0>(v10565))
  t423 = (0x6 * extract<7:0>(v10565))
  t424 = (0x7 * extract<7:0>(v10565))
  t425 = (0x8 * extract<7:0>(v10565))
  t426 = (0x9 * extract<7:0>(v10565))
  t427 = (0xa * extract<7:0>(v10565))
  t428 = (0xb * extract<7:0>(v10565))
  t429 = (0xc * extract<7:0>(v10565))
  t430 = (0xd * extract<7:0>(v10565))
  t431 = (0xe * extract<7:0>(v10565))
  t432 = (0xf * extract<7:0>(v10565))
  t433 = (0x10 * extract<7:0>(v10565))
  t434 = (0x11 * extract<7:0>(v10565))
  t435 = (0x12 * extract<7:0>(v10565))
  t436 = (0x13 * extract<7:0>(v10565))
  t437 = (0x14 * extract<7:0>(v10565))
  t438 = (0x15 * extract<7:0>(v10565))
  t439 = (0x16 * extract<7:0>(v10565))
  t440 = (0x17 * extract<7:0>(v10565))
  t441 = (0x18 * extract<7:0>(v10565))
  t442 = (0x19 * extract<7:0>(v10565))
  t443 = (0x1a * extract<7:0>(v10565))
  t444 = (0x1b * extract<7:0>(v10565))
  t445 = (0x1c * extract<7:0>(v10565))
  t446 = (0x1d * extract<7:0>(v10565))
  t447 = (0x1e * extract<7:0>(v10565))
  t448 = (0x1f * extract<7:0>(v10565))
  t449 = (0x20 * extract<7:0>(v10565))
  t450 = (0x21 * extract<7:0>(v10565))
  t451 = (0x22 * extract<7:0>(v10565))
  t452 = (0x23 * extract<7:0>(v10565))
  t453 = (0x24 * extract<7:0>(v10565))
  t454 = (0x25 * extract<7:0>(v10565))
  t455 = (0x26 * extract<7:0>(v10565))
  t456 = (0x27 * extract<7:0>(v10565))
  t457 = (0x28 * extract<7:0>(v10565))
  t458 = (0x29 * extract<7:0>(v10565))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813200c5: mov rax, qword ptr [r12]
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

    // 0x180655b49: or rcx, rax
    rcx = v3772;

    // 0x180655b5a: mov rbx, rdi
    rbx = v3505;

    // 0x180655b5d: xor rbx, r11
    rbx = v3842;

    // 0x180655b64: mov rax, rbx
    rax = v3853;

    // 0x180655b6b: mov r14, rbx
    r14 = v3853;

    // 0x180655b9a: imul r9, rax
    r9 = v3808;

    // 0x180655b9e: mov r8, rax
    r8 = v3918;

    // 0x180655bb6: mov r12, qword ptr [rbp - 0x78]
    r12 = v3490;

    // 0x180655bba: imul r9, r12
    r9 = v3950;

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

    // 0x180655c85: imul rax, r8
    rax = v4140;

    // 0x180655cc6: imul r8, r12
    r8 = v4204;

    // 0x180655ccd: mov r8, qword ptr [rbp - 0x30]
    r8 = v2838;

    // 0x180655cd1: imul rcx, r8
    rcx = v4156;

    // 0x180655cdb: imul rax, r12
    rax = v4248;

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

    // 0x180655da1: imul rdx, qword ptr [rbp - 0x28]
    rdx = v4520;

    // 0x180655dc6: imul rdx, r12
    rdx = v4594;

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

    // 0x180655ea1: imul rcx, r15
    rcx = v4887;

    // 0x180655ea8: imul rcx, r12
    rcx = v4909;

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

    // 0x180655f2e: imul r12, qword ptr [rbp - 0x30]
    r12 = v5083;

    // 0x180655f33: mov r10, r13
    r10 = v4956;

    // 0x180655f4b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3538;

    // 0x180655f56: or rdi, r11
    rdi = v5101;

    // 0x180655f60: imul rcx, r15
    rcx = v5151;

    // 0x180655f74: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2805;

    // 0x180655fb6: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180655fba: imul rcx, rax
    rcx = v5246;

    // 0x180655fc5: imul r15, rax
    r15 = v5209;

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

    // 0x180656136: imul r8, rsi
    r8 = v5709;

    // 0x180656150: mov r9, qword ptr [rbp - 0x78]
    r9 = v3490;

    // 0x180656154: imul rcx, r9
    rcx = v5760;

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

    // 0x18065621b: imul r14, r9
    r14 = v6017;

    // 0x18065621f: imul rdi, r9
    rdi = v6009;

    // 0x180656223: add rdi, r8
    rdi = t18;

    // 0x18065622d: adc r14, r10
    r14 = t19;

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

    // 0x180656762: mov r9, qword ptr [rbp - 0x78]
    r9 = v3490;

    // 0x180656769: lea r13, [rbx + rsi]
    r13 = v7504;

    // 0x180656784: imul rdi, rax
    rdi = v7719;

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
    zmm0 = t20;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    zmm1 = t21;

    // 0x1806567f9: movlhps xmm1, xmm0
    zmm1 = t22;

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

    // 0x1806568da: sub rax, qword ptr [rbp - 0x190]
    rax = v8103;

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
    rcx = t23;

    // 0x180656972: add rsi, rdx
    rsi = v8274;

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

    // 0x1806569df: sub r10, rdx
    r10 = t31;

    // 0x1806569e2: sub r10, r9
    r10 = t32;

    // 0x1806569e5: sub r10, rdi
    r10 = v8423;

    // 0x1806569f2: add rbx, r10
    rbx = t33;

    // 0x1806569f5: add r9, rdx
    r9 = t34;

    // 0x1806569f8: sub rcx, rdi
    rcx = v8392;

    // 0x1806569fb: add r9, rdi
    r9 = v8449;

    // 0x1806569fe: mov r10, qword ptr [rbp - 0x10]
    r10 = v7727;

    // 0x180656a02: imul rbx, r10
    rbx = v8441;

    // 0x180656a06: sub rcx, rbx
    rcx = t35;

    // 0x180656a09: add r9, rbx
    r9 = t36;

    // 0x180656a16: add rdx, r9
    rdx = t37;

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
    rax = v8562;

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
    rax = t38;

    // 0x180656a80: mov rdi, r13
    rdi = v8378;

    // 0x180656a83: or rdi, rbx
    rdi = v8623;

    // 0x180656a86: or rdi, r11
    rdi = v8625;

    // 0x180656a89: or rdi, r8
    rdi = v8632;

    // 0x180656a8c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8216;

    // 0x180656a96: or rdi, r14
    rdi = v8648;

    // 0x180656a99: imul rdi, rax
    rdi = v8615;

    // 0x180656a9d: add rdx, r9
    rdx = v8607;

    // 0x180656aa7: mov r11, rcx
    r11 = v8613;

    // 0x180656aaa: add rdi, rcx
    rdi = t39;

    // 0x180656ab4: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4074;

    // 0x180656abb: sub rbx, rcx
    rbx = t40;

    // 0x180656abe: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4061;

    // 0x180656ac5: sbb rdi, r10
    rdi = t41;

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
    rdx = t42;

    // 0x180656b4d: mov r9, rbx
    r9 = v8708;

    // 0x180656b50: mov rdi, rax
    rdi = v8893;

    // 0x180656b53: add rdx, rcx
    rdx = t43;

    // 0x180656b56: add r11, rax
    r11 = t44;

    // 0x180656b59: mov rcx, rdx
    rcx = v8902;

    // 0x180656b5c: adc rcx, r8
    rcx = t45;

    // 0x180656b5f: mov rax, qword ptr [rbp - 0x78]
    rax = v3490;

    // 0x180656b73: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8166;

    // 0x180656b88: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2673;

    // 0x180656b92: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5971;

    // 0x180656b99: sub r14, rdi
    r14 = t46;

    // 0x180656b9c: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5990;

    // 0x180656ba3: sbb r15, rdx
    r15 = t47;

    // 0x180656baa: imul r15, r13
    r15 = v8995;

    // 0x180656bae: imul r14, r13
    r14 = v8985;

    // 0x180656bb2: add r11, r14
    r11 = t48;

    // 0x180656bb5: adc rcx, r15
    rcx = t49;

    // 0x180656bd0: mov r8, qword ptr [rbp - 0x48]
    r8 = v7768;

    // 0x180656bdb: mov rsi, r9
    rsi = v8898;

    // 0x180656be1: sbb r10, rdx
    r10 = t50;

    // 0x180656be4: sub rsi, r14
    rsi = t51;

    // 0x180656be7: sbb r10, r15
    r10 = t52;

    // 0x180656bf2: add rsi, r11
    rsi = v9022;

    // 0x180656bfc: adc r10, rcx
    r10 = t53;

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

    // 0x180656c8f: add rax, rdx
    rax = v9292;

    // 0x180656c92: sub rcx, rdx
    rcx = v9300;

    // 0x180656c95: sub rsi, rdx
    rsi = v9284;

    // 0x180656c98: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9322;

    // 0x180656ca8: add rsi, rax
    rsi = v9342;

    // 0x180656cab: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4035;

    // 0x180656cb2: mov r12, rbx
    r12 = v9370;

    // 0x180656cb5: neg r12
    r12 = t54;

    // 0x180656cbe: sbb r13, r13
    r13 = t55;

    // 0x180656cc1: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v4102;

    // 0x180656cc8: sub r15, rbx
    r15 = t56;

    // 0x180656ccb: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4089;

    // 0x180656cd7: sbb rdx, rax
    rdx = t57;

    // 0x180656ce1: mov rax, qword ptr [rbp - 0x18]
    rax = v8791;

    // 0x180656ce5: mov r8, rax
    r8 = v9425;

    // 0x180656ce8: imul r8, rdx
    r8 = v9406;

    // 0x180656cec: mul r15
    rax = v9394;
    rdx = t58;

    // 0x180656cef: mov r9, rax
    r9 = v9433;

    // 0x180656cf2: mov r10, rdx
    r10 = v9434;

    // 0x180656cf5: or r10, r8
    r10 = t59;

    // 0x180656cf8: mov rdi, rax
    rdi = v9433;

    // 0x180656cfb: add rdi, rbx
    rdi = t60;

    // 0x180656cfe: adc r8, rdx
    r8 = t61;

    // 0x180656d01: mov rdx, rax
    rdx = v9433;

    // 0x180656d08: neg rdx
    rdx = t62;

    // 0x180656d11: sbb r14, r10
    r14 = t63;

    // 0x180656d14: mov rax, qword ptr [rbp - 0x108]
    rax = v8509;

    // 0x180656d1b: mov r11, qword ptr [rbp - 0x120]
    r11 = v2673;

    // 0x180656d29: mov rax, qword ptr [rbp - 0x58]
    rax = v5485;

    // 0x180656d2d: sub rax, rbx
    rax = t64;

    // 0x180656d30: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5506;

    // 0x180656d34: sbb rcx, 0
    rcx = t65;

    // 0x180656d38: sub rax, r9
    rax = t66;

    // 0x180656d3b: sbb rcx, r10
    rcx = t67;

    // 0x180656d3e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8853;

    // 0x180656d45: imul rcx, rbx
    rcx = v9541;

    // 0x180656d49: imul rax, rbx
    rax = v9533;

    // 0x180656d4d: add rdi, rax
    rdi = t68;

    // 0x180656d50: adc r8, rcx
    r8 = t69;

    // 0x180656d53: sub rdx, rax
    rdx = t70;

    // 0x180656d56: sbb r14, rcx
    r14 = t71;

    // 0x180656d59: add rdx, r15
    rdx = t72;

    // 0x180656d5c: adc r14, qword ptr [rbp - 0x138]
    r14 = t73;

    // 0x180656d63: mov rbx, r14
    rbx = v9599;

    // 0x180656d66: mov r9, qword ptr [rbp - 0x140]
    r9 = v8833;

    // 0x180656d75: add rdi, r9
    rdi = v9559;

    // 0x180656d78: adc r8, rbx
    r8 = t74;

    // 0x180656d7b: mov r15, qword ptr [rbp - 0x110]
    r15 = v8666;

    // 0x180656d89: sub r12, qword ptr [rbp - 0x38]
    r12 = t75;

    // 0x180656d8d: sbb r13, r10
    r13 = t76;

    // 0x180656d90: mov r10, qword ptr [rbp - 0x98]
    r10 = v8687;

    // 0x180656d9e: add r12, qword ptr [rbp - 0x70]
    r12 = v9648;

    // 0x180656da2: adc r13, 0
    r13 = t77;

    // 0x180656da6: mov r10, qword ptr [rbp - 0x130]
    r10 = v9148;

    // 0x180656db4: sub r12, rax
    r12 = t78;

    // 0x180656db7: sbb r13, rcx
    r13 = t79;

    // 0x180656dba: sub r12, r9
    r12 = v9706;

    // 0x180656dbd: sbb r13, rbx
    r13 = t80;

    // 0x180656dc0: mov rax, qword ptr [rbp - 0x68]
    rax = v8932;

    // 0x180656dc4: imul r13, rax
    r13 = v9730;

    // 0x180656dc8: imul r12, rax
    r12 = v9722;

    // 0x180656dcc: add rdi, r12
    rdi = t81;

    // 0x180656dcf: adc r8, r13
    r8 = t82;

    // 0x180656dd2: mov rax, qword ptr [rbp - 0x128]
    rax = v9129;

    // 0x180656de0: sub rdx, r9
    rdx = v9591;

    // 0x180656de3: sbb r14, rbx
    r14 = t83;

    // 0x180656de6: sub rdx, r12
    rdx = t84;

    // 0x180656de9: sbb r14, r13
    r14 = t85;

    // 0x180656dec: mov rax, qword ptr [rbp - 0x48]
    rax = v9069;

    // 0x180656df8: add rdx, rdi
    rdx = v9748;

    // 0x180656dfb: adc r14, r8
    r14 = t86;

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

    // 0x180656eff: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10076;

    // 0x180656f18: sub rcx, rsi
    rcx = v10088;

    // 0x180656f28: imul rdi, qword ptr [rbp - 0x10]
    rdi = v10120;

    // 0x180656f41: add rax, qword ptr [rbp - 0x180]
    rax = v3983;

    // 0x180656f4b: add rax, r9
    rax = v10162;

    // 0x180656f51: add rax, rsi
    rax = v10178;

    // 0x180656f57: add rax, r8
    rax = v10194;

    // 0x180656f72: pop rbp
    rbp = v2057;

    // 0x1803ff9d9: mov rsp, r12
    rsp = v9868;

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
    rcx = v8302;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9498;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9635;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9664;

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
    zmm1 = t87;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9362;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t88;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10270;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10268;

    // 0x180185aad: mov rdx, rcx
    rdx = v10268;

    // 0x180185ab0: imul rdx, rax
    rdx = t89;

    // 0x180185ab4: mov r15, rdx
    r15 = v10422;

    // 0x180185ab7: shr r15, 0x20
    r15 = t90;

    // 0x180185abb: mov rcx, rdx
    rcx = v10422;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t91;

    // 0x180185ac2: shr r15, cl
    r15 = t92;

    // 0x180185ac5: xor r15, rdx
    r15 = t93;

    // 0x180185ac8: imul r15, rax
    r15 = t94;

    // 0x180185acc: xor r15, rbx
    r15 = t95;

    // 0x180185ad9: imul rax, r15
    rax = t96;

    // 0x180185ae4: neg rax
    rax = t97;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t98;

    // 0x180185b00: neg rax
    rax = t99;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t100;

    // 0x180185b1c: neg rax
    rax = t101;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t102;

    // 0x180185b38: neg rax
    rax = t103;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t104;

    // 0x180185b57: xor r8, rbx
    r8 = t105;

    // 0x180185b5a: xor r8, rax
    r8 = t106;

    // 0x180185b67: imul rax, r15
    rax = t107;

    // 0x180185b72: sub r9, rax
    r9 = t108;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t109;
    *(uint8_t*)0x7fff001fee4e = t110;
    *(uint8_t*)0x7fff001fee4d = t111;
    *(uint8_t*)0x7fff001fee4c = t112;
    *(uint8_t*)0x7fff001fee4b = t113;
    *(uint8_t*)0x7fff001fee4a = t114;
    *(uint8_t*)0x7fff001fee49 = t115;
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
    *(uint8_t*)0x7fff001fee7f = t116;
    *(uint8_t*)0x7fff001fee7e = t117;
    *(uint8_t*)0x7fff001fee7d = t118;
    *(uint8_t*)0x7fff001fee7c = t119;
    *(uint8_t*)0x7fff001fee7b = t120;
    *(uint8_t*)0x7fff001fee7a = t121;
    *(uint8_t*)0x7fff001fee79 = t122;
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
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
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
    *(uint8_t*)0x7fff001feebf = t130;
    *(uint8_t*)0x7fff001feebe = t131;
    *(uint8_t*)0x7fff001feebd = t132;
    *(uint8_t*)0x7fff001feebc = t133;
    *(uint8_t*)0x7fff001feebb = t134;
    *(uint8_t*)0x7fff001feeba = t135;
    *(uint8_t*)0x7fff001feeb9 = t136;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t137;
    *(uint8_t*)0x7fff001feec6 = t138;
    *(uint8_t*)0x7fff001feec5 = t139;
    *(uint8_t*)0x7fff001feec4 = t140;
    *(uint8_t*)0x7fff001feec3 = t141;
    *(uint8_t*)0x7fff001feec2 = t142;
    *(uint8_t*)0x7fff001feec1 = t143;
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
    *(uint8_t*)0x7fff001feee7 = t144;
    *(uint8_t*)0x7fff001feee6 = t145;
    *(uint8_t*)0x7fff001feee5 = t146;
    *(uint8_t*)0x7fff001feee4 = t147;
    *(uint8_t*)0x7fff001feee3 = t148;
    *(uint8_t*)0x7fff001feee2 = t149;
    *(uint8_t*)0x7fff001feee1 = t150;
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
    *(uint8_t*)0x7fff001feeff = t151;
    *(uint8_t*)0x7fff001feefe = t152;
    *(uint8_t*)0x7fff001feefd = t153;
    *(uint8_t*)0x7fff001feefc = t154;
    *(uint8_t*)0x7fff001feefb = t155;
    *(uint8_t*)0x7fff001feefa = t156;
    *(uint8_t*)0x7fff001feef9 = t157;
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
    *(uint8_t*)0x7fff001fef0f = t158;
    *(uint8_t*)0x7fff001fef0e = t159;
    *(uint8_t*)0x7fff001fef0d = t160;
    *(uint8_t*)0x7fff001fef0c = t161;
    *(uint8_t*)0x7fff001fef0b = t162;
    *(uint8_t*)0x7fff001fef0a = t163;
    *(uint8_t*)0x7fff001fef09 = t164;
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
    *(uint8_t*)0x7fff001fef37 = t165;
    *(uint8_t*)0x7fff001fef36 = t166;
    *(uint8_t*)0x7fff001fef35 = t167;
    *(uint8_t*)0x7fff001fef34 = t168;
    *(uint8_t*)0x7fff001fef33 = t169;
    *(uint8_t*)0x7fff001fef32 = t170;
    *(uint8_t*)0x7fff001fef31 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef7f = t179;
    *(uint8_t*)0x7fff001fef7e = t180;
    *(uint8_t*)0x7fff001fef7d = t181;
    *(uint8_t*)0x7fff001fef7c = t182;
    *(uint8_t*)0x7fff001fef7b = t183;
    *(uint8_t*)0x7fff001fef7a = t184;
    *(uint8_t*)0x7fff001fef79 = t185;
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
    *(uint8_t*)0x7fff001fefbf = t186;
    *(uint8_t*)0x7fff001fefbe = t187;
    *(uint8_t*)0x7fff001fefbd = t188;
    *(uint8_t*)0x7fff001fefbc = t189;
    *(uint8_t*)0x7fff001fefbb = t190;
    *(uint8_t*)0x7fff001fefba = t191;
    *(uint8_t*)0x7fff001fefb9 = t192;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d2e41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813200d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813200e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806557f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180655804: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180655825: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8480856aa61e715d;

    // 0x18065583b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8480856aa61e715e;

    // 0x180655841: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2838;

    // 0x180655851: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180655861: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x18065586b: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18065586e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180655887: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x18065588b: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655937: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3178;

    // 0x180655941: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18065597e: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x180655994: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x4f;
    *(uint8_t*)0x7fff001fec4e = 0x93;
    *(uint8_t*)0x7fff001fec4d = 0x96;
    *(uint8_t*)0x7fff001fec4c = 0x5b;
    *(uint8_t*)0x7fff001fec4b = 0xce;
    *(uint8_t*)0x7fff001fec4a = 0xf1;
    *(uint8_t*)0x7fff001fec49 = 0x6d;
    *(uint64_t*)0x7fff001fec48 = v3288;

    // 0x1806559a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3306;

    // 0x1806559ed: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x68;
    *(uint8_t*)0x7fff001fec56 = 0xbe;
    *(uint8_t*)0x7fff001fec55 = 0x36;
    *(uint8_t*)0x7fff001fec54 = 0xa7;
    *(uint8_t*)0x7fff001fec53 = 0x62;
    *(uint8_t*)0x7fff001fec52 = 0xa6;
    *(uint8_t*)0x7fff001fec51 = 0x7a;
    *(uint64_t*)0x7fff001fec50 = v3394;

    // 0x1806559fc: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180655a07: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x180655a21: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3af474a2dad5e48f;

    // 0x180655a37: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3af474a2dad5e490;

    // 0x180655a3d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3490;

    // 0x180655a54: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3509;

    // 0x180655a66: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3538;

    // 0x180655a6a: cmp rax, rsi
    *(bytes<0>*)<sym> = v3529;

    // 0x180655b8c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655ba1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3918;

    // 0x180655bc8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x60;
    *(uint8_t*)0x7fff001fecbe = 0x86;
    *(uint8_t*)0x7fff001fecbd = 0xd1;
    *(uint8_t*)0x7fff001fecbc = 0xf;
    *(uint8_t*)0x7fff001fecbb = 0x59;
    *(uint8_t*)0x7fff001fecba = 0x2e;
    *(uint8_t*)0x7fff001fecb9 = 0xf2;
    *(uint64_t*)0x7fff001fecb8 = v3970;

    // 0x180655bd3: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3983;

    // 0x180655bde: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t193;
    *(uint8_t*)0x7fff001fec6e = t194;
    *(uint8_t*)0x7fff001fec6d = t195;
    *(uint8_t*)0x7fff001fec6c = t196;
    *(uint8_t*)0x7fff001fec6b = t197;
    *(uint8_t*)0x7fff001fec6a = t198;
    *(uint8_t*)0x7fff001fec69 = t199;
    *(uint64_t*)0x7fff001fec68 = v3996;

    // 0x180655bec: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t200;
    *(uint8_t*)0x7fff001fec66 = t201;
    *(uint8_t*)0x7fff001fec65 = t202;
    *(uint8_t*)0x7fff001fec64 = t203;
    *(uint8_t*)0x7fff001fec63 = t204;
    *(uint8_t*)0x7fff001fec62 = t205;
    *(uint8_t*)0x7fff001fec61 = t206;
    *(uint64_t*)0x7fff001fec60 = v4009;

    // 0x180655bfa: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t207;
    *(uint8_t*)0x7fff001fec5e = t208;
    *(uint8_t*)0x7fff001fec5d = t209;
    *(uint8_t*)0x7fff001fec5c = t210;
    *(uint8_t*)0x7fff001fec5b = t211;
    *(uint8_t*)0x7fff001fec5a = t212;
    *(uint8_t*)0x7fff001fec59 = t213;
    *(uint64_t*)0x7fff001fec58 = v4022;

    // 0x180655c08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v4035;

    // 0x180655c16: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t221;
    *(uint8_t*)0x7fff001fec76 = t222;
    *(uint8_t*)0x7fff001fec75 = t223;
    *(uint8_t*)0x7fff001fec74 = t224;
    *(uint8_t*)0x7fff001fec73 = t225;
    *(uint8_t*)0x7fff001fec72 = t226;
    *(uint8_t*)0x7fff001fec71 = t227;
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
    *(uint8_t*)0x7fff001fecd7 = t228;
    *(uint8_t*)0x7fff001fecd6 = t229;
    *(uint8_t*)0x7fff001fecd5 = t230;
    *(uint8_t*)0x7fff001fecd4 = t231;
    *(uint8_t*)0x7fff001fecd3 = t232;
    *(uint8_t*)0x7fff001fecd2 = t233;
    *(uint8_t*)0x7fff001fecd1 = t234;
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
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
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
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x180655eda: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180655eef: cmp r14d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180655f47: cmp r11, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v5101;

    // 0x180655f59: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5133;

    // 0x180655fac: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x27;
    *(uint8_t*)0x7fff001fec7e = 0xde;
    *(uint8_t*)0x7fff001fec7d = 0xcd;
    *(uint8_t*)0x7fff001fec7c = 0x53;
    *(uint8_t*)0x7fff001fec7b = 0xe;
    *(uint8_t*)0x7fff001fec7a = 0xf0;
    *(uint8_t*)0x7fff001fec79 = 0x1e;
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
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5424;

    // 0x180656055: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5459;

    // 0x180656073: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xe7;
    *(uint8_t*)0x7fff001fedde = 0xe0;
    *(uint8_t*)0x7fff001feddd = 0xce;
    *(uint8_t*)0x7fff001feddc = 0x72;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0x39;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x180656080: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x180656090: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xdb7a76032b199dfe;

    // 0x180656096: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5542;

    // 0x1806560c7: cmp r11d, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806560df: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18065615b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x16;
    *(uint8_t*)0x7fff001fed76 = 0xd5;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v5790;

    // 0x18065618a: cmp rcx, rax
    *(bytes<0>*)<sym> = t235;

    // 0x18065618d: adc r14d, 0
    *(bytes<0>*)<sym> = t236;

    // 0x1806561a3: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v5859;

    // 0x1806561ae: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t237;
    *(uint8_t*)0x7fff001fed5e = t238;
    *(uint8_t*)0x7fff001fed5d = t239;
    *(uint8_t*)0x7fff001fed5c = t240;
    *(uint8_t*)0x7fff001fed5b = t241;
    *(uint8_t*)0x7fff001fed5a = t242;
    *(uint8_t*)0x7fff001fed59 = t243;
    *(uint64_t*)0x7fff001fed58 = v5883;

    // 0x1806561eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t244;
    *(uint8_t*)0x7fff001fed4e = t245;
    *(uint8_t*)0x7fff001fed4d = t246;
    *(uint8_t*)0x7fff001fed4c = t247;
    *(uint8_t*)0x7fff001fed4b = t248;
    *(uint8_t*)0x7fff001fed4a = t249;
    *(uint8_t*)0x7fff001fed49 = t250;
    *(uint64_t*)0x7fff001fed48 = v5971;

    // 0x1806561f6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t251;
    *(uint8_t*)0x7fff001fed56 = t252;
    *(uint8_t*)0x7fff001fed55 = t253;
    *(uint8_t*)0x7fff001fed54 = t254;
    *(uint8_t*)0x7fff001fed53 = t255;
    *(uint8_t*)0x7fff001fed52 = t256;
    *(uint8_t*)0x7fff001fed51 = t257;
    *(uint64_t*)0x7fff001fed50 = v5990;

    // 0x180656217: mov dword ptr [rcx + r11], eax
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x180656226: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v6046;

    // 0x180656230: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = t265;
    *(uint8_t*)0x7fff001fec8e = t266;
    *(uint8_t*)0x7fff001fec8d = t267;
    *(uint8_t*)0x7fff001fec8c = t268;
    *(uint8_t*)0x7fff001fec8b = t269;
    *(uint8_t*)0x7fff001fec8a = t270;
    *(uint8_t*)0x7fff001fec89 = t271;
    *(uint64_t*)0x7fff001fec88 = v6065;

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
    *(uint64_t*)0x7fff001fec90 = v6187;

    // 0x180656291: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6207;

    // 0x1806562a4: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6230;

    // 0x1806562b6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6261;

    // 0x1806562d7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6287;

    // 0x18065637a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xbc;
    *(uint8_t*)0x7fff001fed46 = 0x1a;
    *(uint8_t*)0x7fff001fed45 = 0x70;
    *(uint8_t*)0x7fff001fed44 = 0x7e;
    *(uint8_t*)0x7fff001fed43 = 0x87;
    *(uint8_t*)0x7fff001fed42 = 0x3f;
    *(uint8_t*)0x7fff001fed41 = 0x2c;
    *(uint64_t*)0x7fff001fed40 = v6492;

    // 0x18065638e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6512;

    // 0x1806563a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35d140e1a6f52bbb;

    // 0x1806563a8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6555;

    // 0x1806563b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806563f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80c175c2f3055868;

    // 0x1806563fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6660;

    // 0x180656407: mov dword ptr [rbp - 0x14c], edi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180656454: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8ef730a39ae181b3;

    // 0x18065645a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6777;

    // 0x180656465: mov dword ptr [rbp - 0x148], r9d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1806564ac: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x80;
    *(uint8_t*)0x7fff001fecd2 = 0x2f;
    *(uint8_t*)0x7fff001fecd1 = 0xe;
    *(uint64_t*)0x7fff001fecd0 = v6863;

    // 0x1806564ee: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6946;

    // 0x1806564fa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6966;

    // 0x18065651b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7002;

    // 0x180656530: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7ae940d665303e6;

    // 0x180656582: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffffe7e0ce728e39becc;

    // 0x18065659c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f95fa322c3961f9;

    // 0x1806565a6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7152;

    // 0x1806565f1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe046d3f6a95f2344;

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
    *(uint64_t*)0x7fff001feda0 = v7363;

    // 0x180656698: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x5;
    *(uint8_t*)0x7fff001fed36 = 0xe;
    *(uint8_t*)0x7fff001fed35 = 0x1b;
    *(uint8_t*)0x7fff001fed34 = 0x5f;
    *(uint8_t*)0x7fff001fed33 = 0x7b;
    *(uint8_t*)0x7fff001fed32 = 0x61;
    *(uint8_t*)0x7fff001fed31 = 0x67;
    *(uint64_t*)0x7fff001fed30 = v7450;

    // 0x1806566bd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7491;

    // 0x1806566cb: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x83;
    *(uint8_t*)0x7fff001fecae = 0x9c;
    *(uint8_t*)0x7fff001fecad = 0xfb;
    *(uint8_t*)0x7fff001fecac = 0xdf;
    *(uint8_t*)0x7fff001fecab = 0x39;
    *(uint8_t*)0x7fff001fecaa = 0xf8;
    *(uint8_t*)0x7fff001feca9 = 0xf6;
    *(uint64_t*)0x7fff001feca8 = v7431;

    // 0x180656750: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7663;

    // 0x180656758: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7681;

    // 0x180656780: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7727;

    // 0x180656797: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8f142dad9da24465;

    // 0x1806567a0: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7768;

    // 0x1806567e6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x43d6e06f7d23e6aa;

    // 0x1806567e9: movsd xmm0, qword ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = t272;

    // 0x1806567f1: movsd xmm1, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t273;

    // 0x1806567f9: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t274;

    // 0x180656840: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff1ff = t265;
    *(uint8_t*)0x7fff001ff1fe = t266;
    *(uint8_t*)0x7fff001ff1fd = t267;
    *(uint8_t*)0x7fff001ff1fc = t268;
    *(uint8_t*)0x7fff001ff1fb = t269;
    *(uint8_t*)0x7fff001ff1fa = t270;
    *(uint8_t*)0x7fff001ff1f9 = t271;
    *(uint8_t*)0x7fff001ff1f8 = t275;
    *(uint8_t*)0x7fff001ff1f7 = t258;
    *(uint8_t*)0x7fff001ff1f6 = t259;
    *(uint8_t*)0x7fff001ff1f5 = t260;
    *(uint8_t*)0x7fff001ff1f4 = t261;
    *(uint8_t*)0x7fff001ff1f3 = t262;
    *(uint8_t*)0x7fff001ff1f2 = t263;
    *(uint8_t*)0x7fff001ff1f1 = t264;
    *(uint128_t*)0x7fff001ff1f0 = v7865;

    // 0x180656864: cmp r14, rax
    *(bytes<0>*)<sym> = 0xccada5c4cae2076d;

    // 0x18065687d: mov dword ptr [rbp - 0xc0], r8d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1806568b8: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fecc7 = 0x97;
    *(uint8_t*)0x7fff001fecc6 = 0xec;
    *(uint8_t*)0x7fff001fecc5 = 0xd1;
    *(uint8_t*)0x7fff001fecc4 = 0x71;
    *(uint8_t*)0x7fff001fecc3 = 0x51;
    *(uint8_t*)0x7fff001fecc2 = 0xb9;
    *(uint8_t*)0x7fff001fecc1 = 0xbf;
    *(uint64_t*)0x7fff001fecc0 = v8051;

    // 0x1806568c6: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x5d;
    *(uint8_t*)0x7fff001fed3e = 0xe4;
    *(uint8_t*)0x7fff001fed3d = 0xcd;
    *(uint8_t*)0x7fff001fed3c = 0x70;
    *(uint8_t*)0x7fff001fed3b = 0x2e;
    *(uint8_t*)0x7fff001fed3a = 0xec;
    *(uint8_t*)0x7fff001fed39 = 0x3a;
    *(uint64_t*)0x7fff001fed38 = v8075;

    // 0x180656909: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0x94;
    *(uint8_t*)0x7fff001fed7d = 0x6a;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0xd0;
    *(uint8_t*)0x7fff001fed79 = 0x9e;
    *(uint64_t*)0x7fff001fed78 = v8166;

    // 0x180656936: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8216;

    // 0x180656a20: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v8509;

    // 0x180656a46: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8155;

    // 0x180656aa0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t283;
    *(uint8_t*)0x7fff001fed26 = t284;
    *(uint8_t*)0x7fff001fed25 = t285;
    *(uint8_t*)0x7fff001fed24 = t286;
    *(uint8_t*)0x7fff001fed23 = t287;
    *(uint8_t*)0x7fff001fed22 = t288;
    *(uint8_t*)0x7fff001fed21 = t289;
    *(uint64_t*)0x7fff001fed20 = v8666;

    // 0x180656aad: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t290;
    *(uint8_t*)0x7fff001fed9e = t291;
    *(uint8_t*)0x7fff001fed9d = t292;
    *(uint8_t*)0x7fff001fed9c = t293;
    *(uint8_t*)0x7fff001fed9b = t294;
    *(uint8_t*)0x7fff001fed9a = t295;
    *(uint8_t*)0x7fff001fed99 = t296;
    *(uint64_t*)0x7fff001fed98 = v8687;

    // 0x180656b06: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8791;

    // 0x180656b27: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8833;

    // 0x180656b33: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8853;

    // 0x180656b84: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0xf7;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0x83;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0xa8;
    *(uint64_t*)0x7fff001fee00 = v8951;

    // 0x180656b8f: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = 0x2a;
    *(uint8_t*)0x7fff001fee46 = 0xf7;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0xc6;
    *(uint8_t*)0x7fff001fee43 = 0x83;
    *(uint8_t*)0x7fff001fee42 = 0xd7;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v8951;

    // 0x180656ba6: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8932;

    // 0x180656bb8: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v8302;

    // 0x180656bd7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9069;

    // 0x180656bf5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t304;
    *(uint8_t*)0x7fff001fed0e = t305;
    *(uint8_t*)0x7fff001fed0d = t306;
    *(uint8_t*)0x7fff001fed0c = t307;
    *(uint8_t*)0x7fff001fed0b = t308;
    *(uint8_t*)0x7fff001fed0a = t309;
    *(uint8_t*)0x7fff001fed09 = t310;
    *(uint64_t*)0x7fff001fed08 = v9129;

    // 0x180656bff: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t311;
    *(uint8_t*)0x7fff001fed06 = t312;
    *(uint8_t*)0x7fff001fed05 = t313;
    *(uint8_t*)0x7fff001fed04 = t314;
    *(uint8_t*)0x7fff001fed03 = t315;
    *(uint8_t*)0x7fff001fed02 = t316;
    *(uint8_t*)0x7fff001fed01 = t317;
    *(uint64_t*)0x7fff001fed00 = v9148;

    // 0x180656cda: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t318;
    *(uint8_t*)0x7fff001fecfe = t319;
    *(uint8_t*)0x7fff001fecfd = t320;
    *(uint8_t*)0x7fff001fecfc = t321;
    *(uint8_t*)0x7fff001fecfb = t322;
    *(uint8_t*)0x7fff001fecfa = t323;
    *(uint8_t*)0x7fff001fecf9 = t324;
    *(uint64_t*)0x7fff001fecf8 = v9406;

    // 0x180656d04: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t325;
    *(uint8_t*)0x7fff001fedfe = t326;
    *(uint8_t*)0x7fff001fedfd = t327;
    *(uint8_t*)0x7fff001fedfc = t328;
    *(uint8_t*)0x7fff001fedfb = t329;
    *(uint8_t*)0x7fff001fedfa = t330;
    *(uint8_t*)0x7fff001fedf9 = t331;
    *(uint64_t*)0x7fff001fedf8 = v9433;

    // 0x180656d22: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
    *(uint64_t*)0x7fff001feec0 = v9498;

    // 0x180656d82: mov qword ptr [r11 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t339;
    *(uint8_t*)0x7fff001feefe = t340;
    *(uint8_t*)0x7fff001feefd = t341;
    *(uint8_t*)0x7fff001feefc = t342;
    *(uint8_t*)0x7fff001feefb = t343;
    *(uint8_t*)0x7fff001feefa = t344;
    *(uint8_t*)0x7fff001feef9 = t345;
    *(uint64_t*)0x7fff001feef8 = v9635;

    // 0x180656d97: mov qword ptr [r11 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t346;
    *(uint8_t*)0x7fff001fef36 = t347;
    *(uint8_t*)0x7fff001fef35 = t348;
    *(uint8_t*)0x7fff001fef34 = t349;
    *(uint8_t*)0x7fff001fef33 = t350;
    *(uint8_t*)0x7fff001fef32 = t351;
    *(uint8_t*)0x7fff001fef31 = t352;
    *(uint64_t*)0x7fff001fef30 = v9664;

    // 0x180656dad: mov qword ptr [r11 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t353;
    *(uint8_t*)0x7fff001fef8e = t354;
    *(uint8_t*)0x7fff001fef8d = t355;
    *(uint8_t*)0x7fff001fef8c = t356;
    *(uint8_t*)0x7fff001fef8b = t357;
    *(uint8_t*)0x7fff001fef8a = t358;
    *(uint8_t*)0x7fff001fef89 = t359;
    *(uint64_t*)0x7fff001fef88 = v9693;

    // 0x180656dd9: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t360;
    *(uint8_t*)0x7fff001fef86 = t361;
    *(uint8_t*)0x7fff001fef85 = t362;
    *(uint8_t*)0x7fff001fef84 = t363;
    *(uint8_t*)0x7fff001fef83 = t364;
    *(uint8_t*)0x7fff001fef82 = t365;
    *(uint8_t*)0x7fff001fef81 = t366;
    *(uint64_t*)0x7fff001fef80 = v9764;

    // 0x180656dfe: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9362;

    // 0x180656e05: mov qword ptr [r11 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t367;
    *(uint8_t*)0x7fff001fefce = t368;
    *(uint8_t*)0x7fff001fefcd = t369;
    *(uint8_t*)0x7fff001fefcc = t370;
    *(uint8_t*)0x7fff001fefcb = t371;
    *(uint8_t*)0x7fff001fefca = t372;
    *(uint8_t*)0x7fff001fefc9 = t373;
    *(uint64_t*)0x7fff001fefc8 = v9827;

    // 0x180656e0c: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t374;
    *(uint8_t*)0x7fff001fefc6 = t375;
    *(uint8_t*)0x7fff001fefc5 = t376;
    *(uint8_t*)0x7fff001fefc4 = t377;
    *(uint8_t*)0x7fff001fefc3 = t378;
    *(uint8_t*)0x7fff001fefc2 = t379;
    *(uint8_t*)0x7fff001fefc1 = t380;
    *(uint64_t*)0x7fff001fefc0 = v9819;

    // 0x180656e8c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9976;

    // 0x180656ea8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10005;

    // 0x1803ff9dc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff9e1;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t381;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t382;

    // 0x1803ff9e9: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ff9ee;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t383;
    *(uint8_t*)0x7fff001feff6 = t384;
    *(uint8_t*)0x7fff001feff5 = t385;
    *(uint8_t*)0x7fff001feff4 = t386;
    *(uint8_t*)0x7fff001feff3 = t387;
    *(uint8_t*)0x7fff001feff2 = t388;
    *(uint8_t*)0x7fff001feff1 = t389;
    *(uint64_t*)0x7fff001feff0 = v10276;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t390;
    *(uint8_t*)0x7fff001fefee = t391;
    *(uint8_t*)0x7fff001fefed = t392;
    *(uint8_t*)0x7fff001fefec = t393;
    *(uint8_t*)0x7fff001fefeb = t394;
    *(uint8_t*)0x7fff001fefea = t395;
    *(uint8_t*)0x7fff001fefe9 = t396;
    *(uint64_t*)0x7fff001fefe8 = v10280;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10290;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t397;
    *(uint8_t*)0x7fff001fefde = t398;
    *(uint8_t*)0x7fff001fefdd = t399;
    *(uint8_t*)0x7fff001fefdc = t400;
    *(uint8_t*)0x7fff001fefdb = t401;
    *(uint8_t*)0x7fff001fefda = t402;
    *(uint8_t*)0x7fff001fefd9 = t403;
    *(uint64_t*)0x7fff001fefd8 = v10296;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t404;
    *(uint8_t*)0x7fff001fefd6 = t405;
    *(uint8_t*)0x7fff001fefd5 = t406;
    *(uint8_t*)0x7fff001fefd4 = t407;
    *(uint8_t*)0x7fff001fefd3 = t408;
    *(uint8_t*)0x7fff001fefd2 = t409;
    *(uint8_t*)0x7fff001fefd1 = t410;
    *(uint64_t*)0x7fff001fefd0 = v10254;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t411;
    *(uint8_t*)0x7fff001fefce = t412;
    *(uint8_t*)0x7fff001fefcd = t413;
    *(uint8_t*)0x7fff001fefcc = t414;
    *(uint8_t*)0x7fff001fefcb = t415;
    *(uint8_t*)0x7fff001fefca = t416;
    *(uint8_t*)0x7fff001fefc9 = t417;
    *(uint64_t*)0x7fff001fefc8 = v10288;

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
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;
```
