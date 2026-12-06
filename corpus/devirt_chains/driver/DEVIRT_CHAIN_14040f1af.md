# Devirtualized pseudocode — chain driver_14040f1af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f1af` |
| seed | `0x575c0a80ff55a333` |
| insns_emulated | `3852` |
| expected_insns | `1244` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc302c53d555a7e84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1173 |
| raw mem_writes | 6268 |
| stmts after lifting | 2433 |
| constant-only writes before fold | 1407 |
| constant-only writes after fold  | 1407 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 829 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0xc302c53d555a6aa0
   rcx = 0x140329ec8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc302c53d555a7e86
```

## CSE common sub-expressions

```
    t1 = (v3964 >> 0x29)
    t2 = (v3962 + 0x20)
    t3 = (v3973 & v3981)
    t4 = zext<?>(v3998)
    t5 = (v3999 << 0x29)
    t6 = (v4020 | v3983)
    t7 = (v4034 - v3955)
    t8 = (v4044 + v3955)
    t9 = (v4050 - v4044)
   t10 = (v4287 - v4027)
   t11 = (v4452 - v4027)
   t12 = (v5303 ^ v5299)
   t13 = (v5305 * v5299)
   t14 = (v5316 >> 0x3c)
   t15 = (v5325 >> 0x20)
   t16 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t17 = (v5334 ^ v5312)
   t18 = (v5349 * v5299)
   t19 = (v5362 ^ v5360)
   t20 = (v5364 * v5360)
   t21 = (v5375 >> 0x3c)
   t22 = (v5384 >> 0x20)
   t23 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
   t24 = (v5393 ^ v5371)
   t25 = (v5400 * v5360)
   t26 = (v5356 ^ v5407)
   t27 = (v5418 + v5411)
   t28 = (v5430 ^ v5428)
   t29 = (v5432 * v5428)
   t30 = (v5443 >> 0x3c)
   t31 = (v5452 >> 0x20)
   t32 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t33 = (v5461 ^ v5439)
   t34 = (v5468 * v5428)
   t35 = (v5475 ^ v5407)
   t36 = (v5488 ^ v5486)
   t37 = (v5490 * v5486)
   t38 = (v5501 >> 0x3c)
   t39 = (v5510 >> 0x20)
   t40 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t41 = (v5526 ^ v5479)
   t42 = (v5519 ^ v5497)
   t43 = (v5535 * v5486)
   t44 = (v5542 ^ v5407)
   t45 = (v5553 ^ v5546)
   t46 = (v5555 | v5528)
   t47 = concat(0x0, ((v5574 == 1) ? 0x1 : 0x0))
   t48 = (v5580 ^ v5578)
   t49 = (v5582 * v5578)
   t50 = (v5593 >> 0x3c)
   t51 = (v5602 >> 0x20)
   t52 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
   t53 = (v5611 ^ v5589)
   t54 = (v5633 * v5578)
   t55 = (v5640 ^ v5407)
   t56 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5710)
   t58 = (v5711 * v5420)
   t59 = (v5782 - v5718)
   t60 = (v5784 + 0xdeaf1)
   t61 = (v5817 + v5718)
   t62 = (v5718 + v5813)
   t63 = (v5846 - v5838)
   t64 = (v5856 + v5848)
   t65 = (v6076 - v6068)
   t66 = (v6282 - v6068)
   t67 = (v6284 - v6099)
   t68 = (v6300 + v6292)
   t69 = (v6314 ^ v6310)
   t70 = (v6316 * v6310)
   t71 = (v6327 >> 0x3c)
   t72 = (v6336 >> 0x20)
   t73 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t74 = (v6356 + v6068)
   t75 = (v6377 - v6369)
   t76 = (v6345 ^ v6323)
   t77 = (v6387 * v6310)
   t78 = (v6400 ^ v6398)
   t79 = (v6404 * v6398)
   t80 = (v6415 >> 0x3c)
   t81 = (v6424 >> 0x20)
   t82 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
   t83 = (v6433 ^ v6411)
   t84 = (v6440 * v6398)
   t85 = (v6447 ^ v6394)
   t86 = (v6458 ^ v6451)
   t87 = (v6469 ^ v6467)
   t88 = (v6471 * v6467)
   t89 = (v6482 >> 0x3c)
   t90 = (v6491 >> 0x20)
   t91 = (v6493 >> (zext<64>(extract<7:0>(v6484)) & 0x3f))
   t92 = (v6500 ^ v6478)
   t93 = (v6507 * v6467)
   t94 = (v6514 ^ v6394)
   t95 = (v6525 ^ v6518)
   t96 = (v6527 | v6460)
   t97 = concat(0x0, ((v6567 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((v6567 == 1) ? 0x1 : 0x0) & 0x1))
   t99 = (v6580 ^ v6578)
  t100 = (v6582 * v6578)
  t101 = (v6593 >> 0x3c)
  t102 = (v6602 >> 0x20)
  t103 = (v6604 >> (zext<64>(extract<7:0>(v6595)) & 0x3f))
  t104 = (v6611 ^ v6589)
  t105 = (v6618 * v6578)
  t106 = (v6625 ^ v6394)
  t107 = concat(0x0, ((v6651 == 1) ? 0x1 : 0x0))
  t108 = (v6402 ^ v6657)
  t109 = (v6659 * v6657)
  t110 = (v6670 >> 0x3c)
  t111 = (v6679 >> 0x20)
  t112 = (v6681 >> (zext<64>(extract<7:0>(v6672)) & 0x3f))
  t113 = zext<?>(v6696)
  t114 = zext<?>(v6699)
  t115 = (v6688 ^ v6666)
  t116 = (v6718 * v6657)
  t117 = (v6725 ^ v6394)
  t118 = (v6747 - v6068)
  t119 = (v6749 - v6099)
  t120 = (v6765 - v6558)
  t121 = (v6781 + v6773)
  t122 = (v5813 + v5819)
  t123 = (v6799 + v6356)
  t124 = (v6807 + v6558)
  t125 = (v6783 * v6700)
  t126 = (v6815 + v6827)
  t127 = (v6829 + v6823)
  t128 = (v6889 * v6891)
  t129 = (v6899 * v6897)
  t130 = (v7257 + v6903)
  t131 = (v7264 + v7250)
  t132 = (v7286 * v6901)
  t133 = (v7288 - v7282)
  t134 = (v7314 * v6901)
  t135 = (v6893 + v7306)
  t136 = (v7321 - v7306)
  t137 = (v6903 - v7306)
  t138 = (v7360 + v7341)
  t139 = (v7325 + v7400)
  t140 = (v7368 - v7400)
  t141 = (v7420 + v7412)
  t142 = (v7432 | v7434)
  t143 = (v7422 * v7436)
  t144 = (v7443 + v7404)
  t145 = (v7583 | v7556)
  t146 = (v7604 - v7527)
  t147 = (v7606 * v7597)
  t148 = (v7614 + v7527)
  t149 = (v7637 * v7639)
  t150 = (v7639 - v7645)
  t151 = (v7641 - v7645)
  t152 = (v7683 + v7691)
  t153 = (v7675 - v7691)
  t154 = (v7703 * v7713)
  t155 = (v7720 + v7695)
  t156 = (v7999 | v7556)
  t157 = (v8256 * v8272)
  t158 = (v8334 - v8308)
  t159 = (v8336 - v8330)
  t160 = (v8344 * v8352)
  t161 = (v8359 + v8330)
  t162 = (v8363 + v8308)
  t163 = (v8423 - v8399)
  t164 = (v8425 - v8419)
  t165 = (v8433 * v8352)
  t166 = (v8441 + v8419)
  t167 = (v8445 + v8399)
  t168 = (v8472 & v8474)
  t169 = (v8476 + v8476)
  t170 = (v8491 + v8474)
  t171 = (v8493 - v8483)
  t172 = (v8511 & v8513)
  t173 = (v8501 & v8513)
  t174 = (v8529 >> 0x29)
  t175 = (v8538 >> 0x28)
  t176 = zext<?>(v8547)
  t177 = zext<?>(v8563)
  t178 = (v8503 & v8513)
  t179 = zext<?>(v8587)
  t180 = zext<?>(v8596)
  t181 = (v8597 << 0x29)
  t182 = (v8572 - v8474)
  t183 = (v8612 + v8605)
  t184 = (v8474 + v8628)
  t185 = (v8642 - v8632)
  t186 = -(v8656)
  t187 = (v8678 - v8632)
  t188 = (v8693 + v8672)
  t189 = (v8695 - v8672)
  t190 = (v8719 + v8711)
  t191 = (v8721 * v8272)
  t192 = (v8729 + v8703)
  t193 = (v8796 + v6729)
  t194 = (v8814 - v8824)
  t195 = (v8876 + v8868)
  t196 = (v8878 * v8886)
  t197 = (v8888 + v8860)
  t198 = (v8983 + v5819)
  t199 = (v9124 * v8886)
  t200 = (v9168 + v9132)
  t201 = (v9184 + v9176)
  t202 = (v9186 + v6837)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2878)
  t288 = extract<55:48>(v2878)
  t289 = extract<47:40>(v2878)
  t290 = extract<39:32>(v2878)
  t291 = extract<31:24>(v2878)
  t292 = extract<23:16>(v2878)
  t293 = extract<15:8>(v2878)
  t294 = extract<63:56>(v2968)
  t295 = extract<55:48>(v2968)
  t296 = extract<47:40>(v2968)
  t297 = extract<39:32>(v2968)
  t298 = extract<31:24>(v2968)
  t299 = extract<23:16>(v2968)
  t300 = extract<15:8>(v2968)
  t301 = extract<63:56>(v2981)
  t302 = extract<55:48>(v2981)
  t303 = extract<47:40>(v2981)
  t304 = extract<39:32>(v2981)
  t305 = extract<31:24>(v2981)
  t306 = extract<23:16>(v2981)
  t307 = extract<15:8>(v2981)
  t308 = extract<63:56>(v3007)
  t309 = extract<55:48>(v3007)
  t310 = extract<47:40>(v3007)
  t311 = extract<39:32>(v3007)
  t312 = extract<31:24>(v3007)
  t313 = extract<23:16>(v3007)
  t314 = extract<15:8>(v3007)
  t315 = extract<63:56>(v3033)
  t316 = extract<55:48>(v3033)
  t317 = extract<47:40>(v3033)
  t318 = extract<39:32>(v3033)
  t319 = extract<31:24>(v3033)
  t320 = extract<23:16>(v3033)
  t321 = extract<15:8>(v3033)
  t322 = extract<63:56>(v3046)
  t323 = extract<55:48>(v3046)
  t324 = extract<47:40>(v3046)
  t325 = extract<39:32>(v3046)
  t326 = extract<31:24>(v3046)
  t327 = extract<23:16>(v3046)
  t328 = extract<15:8>(v3046)
  t329 = extract<63:56>(v3059)
  t330 = extract<55:48>(v3059)
  t331 = extract<47:40>(v3059)
  t332 = extract<39:32>(v3059)
  t333 = extract<31:24>(v3059)
  t334 = extract<23:16>(v3059)
  t335 = extract<15:8>(v3059)
  t336 = (v3983 - 0x20)
  t337 = (extract<31:0>(v3966) + zext<?>(v3992))
  t338 = extract<63:56>(v4472)
  t339 = extract<55:48>(v4472)
  t340 = extract<47:40>(v4472)
  t341 = extract<39:32>(v4472)
  t342 = extract<31:24>(v4472)
  t343 = extract<23:16>(v4472)
  t344 = extract<15:8>(v4472)
  t345 = (v5644 - v5651)
  t346 = (extract<31:0>(v5668) & extract<31:0>(v5576))
  t347 = extract<63:56>(v5819)
  t348 = extract<55:48>(v5819)
  t349 = extract<47:40>(v5819)
  t350 = extract<39:32>(v5819)
  t351 = extract<31:24>(v5819)
  t352 = extract<23:16>(v5819)
  t353 = extract<15:8>(v5819)
  t354 = extract<63:56>(v6356)
  t355 = extract<55:48>(v6356)
  t356 = extract<47:40>(v6356)
  t357 = extract<39:32>(v6356)
  t358 = extract<31:24>(v6356)
  t359 = extract<23:16>(v6356)
  t360 = extract<15:8>(v6356)
  t361 = (v6629 - v6636)
  t362 = (((v6567 == 1) ? 0x1 : 0x0) & 0x1)
  t363 = zext<?>(v6695)
  t364 = (extract<31:0>(v6655) & v6696)
  t365 = extract<63:56>(v6700)
  t366 = extract<55:48>(v6700)
  t367 = extract<47:40>(v6700)
  t368 = extract<39:32>(v6700)
  t369 = extract<31:24>(v6699)
  t370 = extract<23:16>(v6699)
  t371 = extract<15:8>(v6699)
  t372 = extract<63:56>(v6729)
  t373 = extract<55:48>(v6729)
  t374 = extract<47:40>(v6729)
  t375 = extract<39:32>(v6729)
  t376 = extract<31:24>(v6729)
  t377 = extract<23:16>(v6729)
  t378 = extract<15:8>(v6729)
  t379 = extract<63:56>(v6837)
  t380 = extract<55:48>(v6837)
  t381 = extract<47:40>(v6837)
  t382 = extract<39:32>(v6837)
  t383 = extract<31:24>(v6837)
  t384 = extract<23:16>(v6837)
  t385 = extract<15:8>(v6837)
  t386 = extract<63:56>(v7436)
  t387 = extract<55:48>(v7436)
  t388 = extract<47:40>(v7436)
  t389 = extract<39:32>(v7436)
  t390 = extract<31:24>(v7436)
  t391 = extract<23:16>(v7436)
  t392 = extract<15:8>(v7436)
  t393 = extract<63:56>(v7470)
  t394 = extract<55:48>(v7470)
  t395 = extract<47:40>(v7470)
  t396 = extract<39:32>(v7470)
  t397 = extract<31:24>(v7470)
  t398 = extract<23:16>(v7470)
  t399 = extract<15:8>(v7470)
  t400 = extract<63:56>(v7460)
  t401 = extract<55:48>(v7460)
  t402 = extract<47:40>(v7460)
  t403 = extract<39:32>(v7460)
  t404 = extract<31:24>(v7460)
  t405 = extract<23:16>(v7460)
  t406 = extract<15:8>(v7460)
  t407 = extract<63:56>(v7618)
  t408 = extract<55:48>(v7618)
  t409 = extract<47:40>(v7618)
  t410 = extract<39:32>(v7618)
  t411 = extract<31:24>(v7618)
  t412 = extract<23:16>(v7618)
  t413 = extract<15:8>(v7618)
  t414 = extract<63:56>(v7724)
  t415 = extract<55:48>(v7724)
  t416 = extract<47:40>(v7724)
  t417 = extract<39:32>(v7724)
  t418 = extract<31:24>(v7724)
  t419 = extract<23:16>(v7724)
  t420 = extract<15:8>(v7724)
  t421 = extract<63:56>(v8278)
  t422 = extract<55:48>(v8278)
  t423 = extract<47:40>(v8278)
  t424 = extract<39:32>(v8278)
  t425 = extract<31:24>(v8278)
  t426 = extract<23:16>(v8278)
  t427 = extract<15:8>(v8278)
  t428 = extract<63:56>(v8371)
  t429 = extract<55:48>(v8371)
  t430 = extract<47:40>(v8371)
  t431 = extract<39:32>(v8371)
  t432 = extract<31:24>(v8371)
  t433 = extract<23:16>(v8371)
  t434 = extract<15:8>(v8371)
  t435 = extract<63:56>(v8453)
  t436 = extract<55:48>(v8453)
  t437 = extract<47:40>(v8453)
  t438 = extract<39:32>(v8453)
  t439 = extract<31:24>(v8453)
  t440 = extract<23:16>(v8453)
  t441 = extract<15:8>(v8453)
  t442 = (extract<31:0>(v8540) & 0x162c43)
  t443 = (v8522 - v8515)
  t444 = (extract<31:0>(v8531) + zext<?>(v8557))
  t445 = (v8522 - v8572)
  t446 = (v8563 - (v8547 + zext<?>(v8581)))
  t447 = (v8587 + 0x4b1621)
  t448 = extract<63:56>(v8733)
  t449 = extract<55:48>(v8733)
  t450 = extract<47:40>(v8733)
  t451 = extract<39:32>(v8733)
  t452 = extract<31:24>(v8733)
  t453 = extract<23:16>(v8733)
  t454 = extract<15:8>(v8733)
  t455 = extract<63:56>(v8892)
  t456 = extract<55:48>(v8892)
  t457 = extract<47:40>(v8892)
  t458 = extract<39:32>(v8892)
  t459 = extract<31:24>(v8892)
  t460 = extract<23:16>(v8892)
  t461 = extract<15:8>(v8892)
  t462 = extract<63:56>(v8991)
  t463 = extract<55:48>(v8991)
  t464 = extract<47:40>(v8991)
  t465 = extract<39:32>(v8991)
  t466 = extract<31:24>(v8991)
  t467 = extract<23:16>(v8991)
  t468 = extract<15:8>(v8991)
  t469 = extract<7:0>(v9262)
  t470 = (0x2 * extract<7:0>(v9262))
  t471 = (0x3 * extract<7:0>(v9262))
  t472 = (0x4 * extract<7:0>(v9262))
  t473 = (0x5 * extract<7:0>(v9262))
  t474 = (0x6 * extract<7:0>(v9262))
  t475 = (0x7 * extract<7:0>(v9262))
  t476 = (0x8 * extract<7:0>(v9262))
  t477 = (0x9 * extract<7:0>(v9262))
  t478 = (0xa * extract<7:0>(v9262))
  t479 = (0xb * extract<7:0>(v9262))
  t480 = (0xc * extract<7:0>(v9262))
  t481 = (0xd * extract<7:0>(v9262))
  t482 = (0xe * extract<7:0>(v9262))
  t483 = (0xf * extract<7:0>(v9262))
  t484 = (0x10 * extract<7:0>(v9262))
  t485 = (0x11 * extract<7:0>(v9262))
  t486 = (0x12 * extract<7:0>(v9262))
  t487 = (0x13 * extract<7:0>(v9262))
  t488 = (0x14 * extract<7:0>(v9262))
  t489 = (0x15 * extract<7:0>(v9262))
  t490 = (0x16 * extract<7:0>(v9262))
  t491 = (0x17 * extract<7:0>(v9262))
  t492 = (0x18 * extract<7:0>(v9262))
  t493 = (0x19 * extract<7:0>(v9262))
  t494 = (0x1a * extract<7:0>(v9262))
  t495 = (0x1b * extract<7:0>(v9262))
  t496 = (0x1c * extract<7:0>(v9262))
  t497 = (0x1d * extract<7:0>(v9262))
  t498 = (0x1e * extract<7:0>(v9262))
  t499 = (0x1f * extract<7:0>(v9262))
  t500 = (0x20 * extract<7:0>(v9262))
  t501 = (0x21 * extract<7:0>(v9262))
  t502 = (0x22 * extract<7:0>(v9262))
  t503 = (0x23 * extract<7:0>(v9262))
  t504 = (0x24 * extract<7:0>(v9262))
  t505 = (0x25 * extract<7:0>(v9262))
  t506 = (0x26 * extract<7:0>(v9262))
  t507 = (0x27 * extract<7:0>(v9262))
  t508 = (0x28 * extract<7:0>(v9262))
  t509 = (0x29 * extract<7:0>(v9262))
  t510 = (0x2a * extract<7:0>(v9262))
  t511 = (0x2b * extract<7:0>(v9262))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e5a16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d6f2f1: mov rbp, rsp
    rbp = v2770;

    // 0x140d6f2fb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d6f306: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140d6f30e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d6f32d: mov rcx, r8
    rcx = v2820;

    // 0x140d6f357: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d6f391: imul rdx, rcx
    rdx = v2840;

    // 0x140d6f395: mov r10, rcx
    r10 = v2944;

    // 0x140d6f39e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140d6f3aa: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140d6f3b9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d6f3c5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d6f3d1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140d6f3dd: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140d6f3ec: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140d6f3fb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d6f425: mov rcx, r8
    rcx = v2820;

    // 0x140d6f438: imul rdx, r10
    rdx = v3106;

    // 0x140d6f45d: mov rcx, r8
    rcx = v2820;

    // 0x140d6f470: imul rdx, r10
    rdx = v3168;

    // 0x140d6f474: mov rsi, r10
    rsi = v2950;

    // 0x140d6f49c: mov rax, r8
    rax = v2820;

    // 0x140d6f4d3: imul rcx, rsi
    rcx = v3243;

    // 0x140d6f508: mov rsi, rcx
    rsi = v3318;

    // 0x140d6f521: mov r9, r14
    r9 = v3377;

    // 0x140d6f52b: mov r9, rcx
    r9 = v3318;

    // 0x140d6f57f: mov rax, qword ptr [rbp - 0x18]
    rax = v2908;

    // 0x140d6f583: imul r15, rax
    r15 = v3496;

    // 0x140d6f58e: mov r14, r11
    r14 = v3510;

    // 0x140d6f5cb: imul r12, rax
    r12 = v3568;

    // 0x140d6f5cf: mov r13, rax
    r13 = v3504;

    // 0x140d6f5d5: mov r15, qword ptr [rbp - 0x20]
    r15 = v2865;

    // 0x140d6f5d9: imul r14, r15
    r14 = v3530;

    // 0x140d6f61c: mov r14, r11
    r14 = v3510;

    // 0x140d6f61f: mov rdx, r11
    rdx = v3510;

    // 0x140d6f625: imul rdx, r13
    rdx = v3714;

    // 0x140d6f629: mov rdx, qword ptr [rdx + r10]
    rdx = v3592;

    // 0x140d6f64d: mov rbx, r10
    rbx = v3776;

    // 0x140d6f677: mov rcx, r11
    rcx = v3510;

    // 0x140d6f67d: imul rcx, r13
    rcx = v3857;

    // 0x140d6f68b: mov r10, rsi
    r10 = v3886;

    // 0x140d6f6b2: mov rax, qword ptr [rbp - 0x50]
    rax = v2878;

    // 0x140d6f6b6: mov r11, rax
    r11 = v3962;

    // 0x140d6f6b9: shr r11, 0x29
    r11 = t1;

    // 0x140d6f6bd: add rax, 0x20
    rax = t2;

    // 0x140d6f6cb: and rax, rsi
    rax = t3;

    // 0x140d6f6d2: adc r11d, 0
    r11 = t4;

    // 0x140d6f6d6: mov rcx, qword ptr [rcx + rdx]
    rcx = v3592;

    // 0x140d6f6e1: shl r11, 0x29
    r11 = t5;

    // 0x140d6f6e5: or r11, rax
    r11 = t6;

    // 0x140d6f6e8: mov rax, r11
    rax = v4027;

    // 0x140d6f6eb: sub rax, rdi
    rax = t7;

    // 0x140d6f6ee: imul rax, r13
    rax = v4036;

    // 0x140d6f6f2: mov rcx, r14
    rcx = v3710;

    // 0x140d6f6f8: lea rdx, [rax + rdi]
    rdx = t8;

    // 0x140d6f6fc: sub rcx, rax
    rcx = t9;

    // 0x140d6f6ff: imul rcx, r15
    rcx = v4060;

    // 0x140d6f703: mov rax, qword ptr [rcx + rdx]
    rax = v3592;

    // 0x140d6f711: mov rdi, rax
    rdi = v4072;

    // 0x140d6f714: mov rsi, rax
    rsi = v4072;

    // 0x140d6f71e: mov rcx, rdi
    rcx = v4087;

    // 0x140d6f725: mov rax, rdi
    rax = v4087;

    // 0x140d6f740: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f74a: mov rcx, rdi
    rcx = v4138;

    // 0x140d6f751: mov r9, rdi
    r9 = v4138;

    // 0x140d6f765: mov r10, r9
    r10 = v4174;

    // 0x140d6f772: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f780: mov rcx, rdi
    rcx = v4209;

    // 0x140d6f787: mov r9, rdi
    r9 = v4209;

    // 0x140d6f7c0: mov r15, rbx
    r15 = v4285;

    // 0x140d6f7c3: sub r15, r11
    r15 = t10;

    // 0x140d6f7d8: mov rdi, rsi
    rdi = v4078;

    // 0x140d6f7e2: mov rcx, rdi
    rcx = v4324;

    // 0x140d6f7e9: mov r9, rdi
    r9 = v4324;

    // 0x140d6f814: mov rsi, rcx
    rsi = v4385;

    // 0x140d6f821: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x140d6f84b: mov rax, r14
    rax = v3710;

    // 0x140d6f84e: sub rax, r11
    rax = t11;

    // 0x140d6f851: sub rax, r15
    rax = v4454;

    // 0x140d6f854: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2950;

    // 0x140d6f858: imul rax, rdi
    rax = v4462;

    // 0x140d6f863: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2805;

    // 0x140d6f875: sub r8, rbx
    r8 = v2820;

    // 0x140d6f87c: imul r8, rdi
    r8 = v4517;

    // 0x140d6f893: mov r9, rsi
    r9 = v4546;

    // 0x140d6f8a7: mov rsi, rdx
    rsi = v4396;

    // 0x140d6f8aa: sub rax, rbx
    rax = v4563;

    // 0x140d6f8bd: mov r10, rdx
    r10 = v4590;

    // 0x140d6f8c0: add rbx, rcx
    rbx = v4487;

    // 0x140d6f8cf: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3020;

    // 0x140d6f8d3: mov rdx, rdi
    rdx = v4629;

    // 0x140d6f8e0: imul r10, r9
    r10 = v4598;

    // 0x140d6f903: mov r15, r12
    r15 = v4689;

    // 0x140d6f915: add r15, rax
    r15 = v4702;

    // 0x140d6f91f: mov r10, r9
    r10 = v4725;

    // 0x140d6f926: add r10, r15
    r10 = v4717;

    // 0x140d6f96c: mov r13, rsi
    r13 = v4755;

    // 0x140d6f991: mov rax, qword ptr [rbp - 0x88]
    rax = v4437;

    // 0x140d6f998: lea rcx, [rax + r11]
    rcx = v4027;

    // 0x140d6f9ce: mov rax, qword ptr [rbp - 0x68]
    rax = v3020;

    // 0x140d6f9e2: mov rax, rsi
    rax = v4755;

    // 0x140d6f9f3: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4407;

    // 0x140d6f9fa: mov r14, qword ptr [rbp - 0x98]
    r14 = v4472;

    // 0x140d6fa6b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4671;

    // 0x140d6fa76: mov rax, rcx
    rax = v5237;

    // 0x140d6fa96: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5277;

    // 0x140d6faa5: mov r11, qword ptr [rbp - 0x58]
    r11 = v3007;

    // 0x140d6faa9: mov r8, r11
    r8 = v5301;

    // 0x140d6faac: xor r8, rax
    r8 = t12;

    // 0x140d6faaf: imul r8, rax
    r8 = t13;

    // 0x140d6fab3: mov rcx, r8
    rcx = v5312;

    // 0x140d6fab6: shr rcx, 0x3c
    rcx = t14;

    // 0x140d6faba: mov rdx, r8
    rdx = v5312;

    // 0x140d6fabd: shr rdx, 0x20
    rdx = t15;

    // 0x140d6fac1: shr rdx, cl
    rdx = t16;

    // 0x140d6fac7: xor rdx, r8
    rdx = t17;

    // 0x140d6faca: imul rdx, rax
    rdx = t18;

    // 0x140d6fad8: mov r8, r11
    r8 = v5301;

    // 0x140d6fadb: xor r8, rsi
    r8 = t19;

    // 0x140d6fade: imul r8, rsi
    r8 = t20;

    // 0x140d6fae2: mov rcx, r8
    rcx = v5371;

    // 0x140d6fae5: shr rcx, 0x3c
    rcx = t21;

    // 0x140d6fae9: mov rax, r8
    rax = v5371;

    // 0x140d6faec: shr rax, 0x20
    rax = t22;

    // 0x140d6faf0: shr rax, cl
    rax = t23;

    // 0x140d6faf3: xor rax, r8
    rax = t24;

    // 0x140d6faf6: imul rax, rsi
    rax = t25;

    // 0x140d6fafa: xor rdx, rax
    rdx = t26;

    // 0x140d6fb07: add rsi, rdx
    rsi = t27;

    // 0x140d6fb14: mov r9, r11
    r9 = v5301;

    // 0x140d6fb17: xor r9, r8
    r9 = t28;

    // 0x140d6fb1a: imul r9, r8
    r9 = t29;

    // 0x140d6fb1e: mov rcx, r9
    rcx = v5439;

    // 0x140d6fb21: shr rcx, 0x3c
    rcx = t30;

    // 0x140d6fb25: mov rdx, r9
    rdx = v5439;

    // 0x140d6fb28: shr rdx, 0x20
    rdx = t31;

    // 0x140d6fb2c: shr rdx, cl
    rdx = t32;

    // 0x140d6fb2f: xor rdx, r9
    rdx = t33;

    // 0x140d6fb32: imul rdx, r8
    rdx = t34;

    // 0x140d6fb36: xor rdx, rax
    rdx = t35;

    // 0x140d6fb43: mov r9, r11
    r9 = v5301;

    // 0x140d6fb46: xor r9, r8
    r9 = t36;

    // 0x140d6fb49: imul r9, r8
    r9 = t37;

    // 0x140d6fb4d: mov rcx, r9
    rcx = v5497;

    // 0x140d6fb50: shr rcx, 0x3c
    rcx = t38;

    // 0x140d6fb54: mov r10, r9
    r10 = v5497;

    // 0x140d6fb57: shr r10, 0x20
    r10 = t39;

    // 0x140d6fb5b: shr r10, cl
    r10 = t40;

    // 0x140d6fb68: xor rcx, rdx
    rcx = t41;

    // 0x140d6fb6b: xor r10, r9
    r10 = t42;

    // 0x140d6fb6e: imul r10, r8
    r10 = t43;

    // 0x140d6fb72: xor r10, rax
    r10 = t44;

    // 0x140d6fb7f: xor rdx, r10
    rdx = t45;

    // 0x140d6fb84: or rdx, rcx
    rdx = t46;

    // 0x140d6fb87: sete bl
    rbx = t47;

    // 0x140d6fb94: mov r9, r11
    r9 = v5301;

    // 0x140d6fb97: xor r9, rdx
    r9 = t48;

    // 0x140d6fb9a: imul r9, rdx
    r9 = t49;

    // 0x140d6fb9e: mov rcx, r9
    rcx = v5589;

    // 0x140d6fba1: shr rcx, 0x3c
    rcx = t50;

    // 0x140d6fba5: mov r8, r9
    r8 = v5589;

    // 0x140d6fba8: shr r8, 0x20
    r8 = t51;

    // 0x140d6fbac: shr r8, cl
    r8 = t52;

    // 0x140d6fbaf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4608;

    // 0x140d6fbb3: mov r10, qword ptr [rbp - 0x38]
    r10 = v4654;

    // 0x140d6fbbc: xor r8, r9
    r8 = t53;

    // 0x140d6fbbf: imul r8, rdx
    r8 = t54;

    // 0x140d6fbc3: xor r8, rax
    r8 = t55;

    // 0x140d6fbd6: sete r14b
    r14 = t56;

    // 0x140d6fbe4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4078;

    // 0x140d6fbef: mov rcx, rdi
    rcx = v5681;

    // 0x140d6fbf6: mov r8, rdi
    r8 = v5681;

    // 0x140d6fc00: and r14d, ebx
    r14 = t57;

    // 0x140d6fc03: imul r14, rsi
    r14 = t58;

    // 0x140d6fc19: mov r15, qword ptr [rbp - 0x60]
    r15 = v4392;

    // 0x140d6fc1d: mov rax, qword ptr [rbp - 0x18]
    rax = v2908;

    // 0x140d6fc28: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x140d6fc38: sub r9, r14
    r9 = t59;

    // 0x140d6fc3b: add r9, 0xdeaf1
    r9 = t60;

    // 0x140d6fc49: imul r9, rax
    r9 = v5792;

    // 0x140d6fc4d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x140d6fc54: add rax, r14
    rax = t61;

    // 0x140d6fc5b: add r14, r9
    r14 = t62;

    // 0x140d6fc5e: mov rax, r8
    rax = v5733;

    // 0x140d6fc61: sub rax, r14
    rax = t63;

    // 0x140d6fc6e: add r13, rax
    r13 = t64;

    // 0x140d6fc7b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3020;

    // 0x140d6fc7f: mov rdi, r11
    rdi = v5868;

    // 0x140d6fc82: xor rdi, rsi
    rdi = v5866;

    // 0x140d6fc89: mov rcx, rdi
    rcx = v5879;

    // 0x140d6fc90: mov rax, rdi
    rax = v5879;

    // 0x140d6fca4: mov r10, r11
    r10 = v5868;

    // 0x140d6fca7: xor r10, r8
    r10 = v5908;

    // 0x140d6fcae: mov rcx, r10
    rcx = v5919;

    // 0x140d6fcb5: mov rbx, r10
    rbx = v5919;

    // 0x140d6fce7: mov r8, r11
    r8 = v5868;

    // 0x140d6fcea: xor r8, rdi
    r8 = v5986;

    // 0x140d6fcf1: mov rcx, r8
    rcx = v5997;

    // 0x140d6fcf8: mov r10, r8
    r10 = v5997;

    // 0x140d6fd1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2865;

    // 0x140d6fd26: add r14, r13
    r14 = v5838;

    // 0x140d6fd33: sub r8, r14
    r8 = t65;

    // 0x140d6fd3d: imul r8, rdx
    r8 = v6078;

    // 0x140d6fd54: mov rdi, r11
    rdi = v5868;

    // 0x140d6fd57: xor rdi, rsi
    rdi = v6119;

    // 0x140d6fd5e: mov rcx, rdi
    rcx = v6130;

    // 0x140d6fd65: mov r10, rdi
    r10 = v6130;

    // 0x140d6fd94: mov rdx, rsi
    rdx = v6193;

    // 0x140d6fda5: mov rdi, r11
    rdi = v5868;

    // 0x140d6fda8: xor rdi, rsi
    rdi = v6213;

    // 0x140d6fdaf: mov rcx, rdi
    rcx = v6224;

    // 0x140d6fdb6: mov r10, rdi
    r10 = v6224;

    // 0x140d6fdd1: mov rax, r10
    rax = v6264;

    // 0x140d6fdd4: sub rax, r14
    rax = t66;

    // 0x140d6fdd7: sub rax, r8
    rax = t67;

    // 0x140d6fde4: add rdi, rax
    rdi = t68;

    // 0x140d6fdf1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3046;

    // 0x140d6fdf8: mov rbx, r11
    rbx = v6312;

    // 0x140d6fdfb: xor rbx, r10
    rbx = t69;

    // 0x140d6fdfe: imul rbx, r10
    rbx = t70;

    // 0x140d6fe02: mov rcx, rbx
    rcx = v6323;

    // 0x140d6fe05: shr rcx, 0x3c
    rcx = t71;

    // 0x140d6fe09: mov rax, rbx
    rax = v6323;

    // 0x140d6fe0c: shr rax, 0x20
    rax = t72;

    // 0x140d6fe10: shr rax, cl
    rax = t73;

    // 0x140d6fe17: lea rcx, [r8 + rdi]
    rcx = v6099;

    // 0x140d6fe1f: add rcx, r14
    rcx = t74;

    // 0x140d6fe2c: sub rsi, rcx
    rsi = t75;

    // 0x140d6fe2f: xor rax, rbx
    rax = t76;

    // 0x140d6fe32: imul rax, r10
    rax = t77;

    // 0x140d6fe40: mov rbx, r11
    rbx = v6312;

    // 0x140d6fe43: mov rdx, r11
    rdx = v6312;

    // 0x140d6fe46: xor rbx, r10
    rbx = t78;

    // 0x140d6fe49: imul rbx, r10
    rbx = t79;

    // 0x140d6fe4d: mov rcx, rbx
    rcx = v6411;

    // 0x140d6fe50: shr rcx, 0x3c
    rcx = t80;

    // 0x140d6fe54: mov r15, rbx
    r15 = v6411;

    // 0x140d6fe57: shr r15, 0x20
    r15 = t81;

    // 0x140d6fe5b: shr r15, cl
    r15 = t82;

    // 0x140d6fe5e: xor r15, rbx
    r15 = t83;

    // 0x140d6fe61: imul r15, r10
    r15 = t84;

    // 0x140d6fe65: xor r15, rax
    r15 = t85;

    // 0x140d6fe72: xor r10, r15
    r10 = t86;

    // 0x140d6fe7f: mov r15, r11
    r15 = v6312;

    // 0x140d6fe82: xor r15, rbx
    r15 = t87;

    // 0x140d6fe85: imul r15, rbx
    r15 = t88;

    // 0x140d6fe89: mov rcx, r15
    rcx = v6478;

    // 0x140d6fe8c: shr rcx, 0x3c
    rcx = t89;

    // 0x140d6fe90: mov r12, r15
    r12 = v6478;

    // 0x140d6fe93: shr r12, 0x20
    r12 = t90;

    // 0x140d6fe97: shr r12, cl
    r12 = t91;

    // 0x140d6fe9a: xor r12, r15
    r12 = t92;

    // 0x140d6fe9d: imul r12, rbx
    r12 = t93;

    // 0x140d6fea1: xor r12, rax
    r12 = t94;

    // 0x140d6feae: xor rcx, r12
    rcx = t95;

    // 0x140d6feb1: mov r15, qword ptr [rbp - 0x10]
    r15 = v4546;

    // 0x140d6fec3: imul rsi, r11
    rsi = v6379;

    // 0x140d6fec7: or rcx, r10
    rcx = t96;

    // 0x140d6feca: sete bl
    rbx = t97;

    // 0x140d6fecd: and bl, r15b
    rbx = t98;

    // 0x140d6feda: mov r15, rdx
    r15 = v6402;

    // 0x140d6fedd: xor r15, r10
    r15 = t99;

    // 0x140d6fee0: imul r15, r10
    r15 = t100;

    // 0x140d6fee4: mov rcx, r15
    rcx = v6589;

    // 0x140d6fee7: shr rcx, 0x3c
    rcx = t101;

    // 0x140d6feeb: mov r12, r15
    r12 = v6589;

    // 0x140d6feee: shr r12, 0x20
    r12 = t102;

    // 0x140d6fef2: shr r12, cl
    r12 = t103;

    // 0x140d6fef5: xor r12, r15
    r12 = t104;

    // 0x140d6fef8: imul r12, r10
    r12 = t105;

    // 0x140d6fefc: xor r12, rax
    r12 = t106;

    // 0x140d6ff0f: sete r10b
    r10 = t107;

    // 0x140d6ff13: mov r11, r10
    r11 = v6653;

    // 0x140d6ff20: xor rdx, r10
    rdx = t108;

    // 0x140d6ff23: imul rdx, r10
    rdx = t109;

    // 0x140d6ff27: mov rcx, rdx
    rcx = v6666;

    // 0x140d6ff2a: shr rcx, 0x3c
    rcx = t110;

    // 0x140d6ff2e: mov r15, rdx
    r15 = v6666;

    // 0x140d6ff31: shr r15, 0x20
    r15 = t111;

    // 0x140d6ff35: shr r15, cl
    r15 = t112;

    // 0x140d6ff38: movzx ecx, bl
    rcx = t113;

    // 0x140d6ff3b: and r11d, ecx
    r11 = t114;

    // 0x140d6ff42: xor r15, rdx
    r15 = t115;

    // 0x140d6ff45: imul r15, r10
    r15 = t116;

    // 0x140d6ff49: xor r15, rax
    r15 = t117;

    // 0x140d6ff50: mov rax, r15
    rax = v6729;

    // 0x140d6ff53: sub rax, r14
    rax = t118;

    // 0x140d6ff56: sub rax, r8
    rax = t119;

    // 0x140d6ff59: sub rax, rdi
    rax = v6757;

    // 0x140d6ff5c: sub rax, rsi
    rax = t120;

    // 0x140d6ff69: add rcx, rax
    rcx = t121;

    // 0x140d6ff6c: add r9, qword ptr [rbp - 0x58]
    r9 = t122;

    // 0x140d6ff70: add r9, r13
    r9 = v6791;

    // 0x140d6ff73: add r9, qword ptr [rbp - 0x28]
    r9 = t123;

    // 0x140d6ff77: add r9, rsi
    r9 = t124;

    // 0x140d6ff7a: imul rcx, r11
    rcx = t125;

    // 0x140d6ff88: add r9, rax
    r9 = t126;

    // 0x140d6ff8b: add r9, rcx
    r9 = t127;

    // 0x140d6ff9c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4078;

    // 0x140d6ffb4: mov r9, r8
    r9 = v6877;

    // 0x140d6ffc4: mov rax, qword ptr [rbp - 0x50]
    rax = v2878;

    // 0x140d6ffc8: imul r10, rax
    r10 = t128;

    // 0x140d6ffd6: mov r11, rax
    r11 = v6891;

    // 0x140d6ffd9: mov r15, rax
    r15 = v6891;

    // 0x140d6ffdc: imul r11, rdx
    r11 = t129;

    // 0x140d6ffed: mov rsi, rcx
    rsi = v6858;

    // 0x140d6fff4: mov rax, rcx
    rax = v6858;

    // 0x140d70023: mov rax, rsi
    rax = v6997;

    // 0x140d70037: mov r9, rcx
    r9 = v7029;

    // 0x140d70045: mov r8, r13
    r8 = v7042;

    // 0x140d70056: mov rbx, r8
    rbx = v7059;

    // 0x140d7009e: mov r13, rdi
    r13 = v7158;

    // 0x140d700d3: add r8, r11
    r8 = t130;

    // 0x140d700d6: add r8, r13
    r8 = t131;

    // 0x140d700d9: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5800;

    // 0x140d700dd: imul r8, rbx
    r8 = v7272;

    // 0x140d700eb: imul rax, r15
    rax = t132;

    // 0x140d700ef: sub rax, r8
    rax = t133;

    // 0x140d700f2: mov r14, qword ptr [rbp - 0x60]
    r14 = v5755;

    // 0x140d700fa: add rax, r8
    rax = v7282;

    // 0x140d70100: imul rdx, r15
    rdx = t134;

    // 0x140d70104: add r10, rax
    r10 = t135;

    // 0x140d70107: sub rdx, rax
    rdx = t136;

    // 0x140d7010a: sub r11, rax
    r11 = t137;

    // 0x140d70117: mov r8, qword ptr [rbp - 0x30]
    r8 = v2807;

    // 0x140d70122: add rax, r11
    rax = t138;

    // 0x140d70125: mov r9, qword ptr [rbp - 0x18]
    r9 = v6193;

    // 0x140d70129: mov rcx, r9
    rcx = v7376;

    // 0x140d7012c: mov r12, qword ptr [rbp - 0x38]
    r12 = v6086;

    // 0x140d70130: or rcx, r12
    rcx = v7380;

    // 0x140d70137: imul rdx, rcx
    rdx = v7333;

    // 0x140d7013b: add r10, rdx
    r10 = t139;

    // 0x140d7013e: sub rax, rdx
    rax = t140;

    // 0x140d7014b: add rcx, rax
    rcx = t141;

    // 0x140d7014e: mov r11, qword ptr [rbp - 0x40]
    r11 = v6700;

    // 0x140d70152: mov rdx, r11
    rdx = v7430;

    // 0x140d70155: mov rax, qword ptr [rbp - 0x20]
    rax = v6545;

    // 0x140d70159: or rdx, rax
    rdx = t142;

    // 0x140d7015c: imul rcx, rdx
    rcx = t143;

    // 0x140d70160: mov r13, rdx
    r13 = v7436;

    // 0x140d70167: add rcx, r10
    rcx = t144;

    // 0x140d7016a: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x140d70171: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6837;

    // 0x140d70183: mov rdx, r8
    rdx = v7351;

    // 0x140d7019e: mov rdx, r11
    rdx = v7430;

    // 0x140d701a1: or rdx, r9
    rdx = v7554;

    // 0x140d701a4: mov r8, r14
    r8 = v7300;

    // 0x140d701a7: mov rcx, r14
    rcx = v7300;

    // 0x140d701aa: or rcx, rdi
    rcx = v7547;

    // 0x140d701ad: or rdi, rax
    rdi = v7434;

    // 0x140d701b0: mov r14, r12
    r14 = v7380;

    // 0x140d701b6: or rdi, rdx
    rdi = t145;

    // 0x140d701b9: or rdi, r8
    rdi = v7590;

    // 0x140d701bc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2968;

    // 0x140d701c3: sub r8, rsi
    r8 = t146;

    // 0x140d701c6: imul r8, rdi
    r8 = t147;

    // 0x140d701ca: add r8, rsi
    r8 = t148;

    // 0x140d701db: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2981;

    // 0x140d701e2: imul rsi, rdi
    rsi = t149;

    // 0x140d701e6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3059;

    // 0x140d701ed: sub rdi, r8
    rdi = t150;

    // 0x140d701f4: sub rsi, r8
    rsi = t151;

    // 0x140d701f7: sub rsi, rcx
    rsi = v7659;

    // 0x140d701fa: sub rdi, rcx
    rdi = v7647;

    // 0x140d701fd: add rcx, r8
    rcx = v7645;

    // 0x140d70200: imul rsi, r12
    rsi = v7667;

    // 0x140d70204: add rcx, rsi
    rcx = t152;

    // 0x140d70207: sub rdi, rsi
    rdi = t153;

    // 0x140d7020a: mov rsi, r13
    rsi = v7447;

    // 0x140d7020d: or rsi, r9
    rsi = v7711;

    // 0x140d70210: imul rdi, rsi
    rdi = t154;

    // 0x140d70214: add rdi, rcx
    rdi = t155;

    // 0x140d7021e: mov rdi, rbx
    rdi = v7280;

    // 0x140d70221: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x140d70228: imul rdi, rax
    rdi = v7745;

    // 0x140d70236: mov rsi, rdi
    rsi = v7747;

    // 0x140d7025c: mov r13, qword ptr [rbp - 0x70]
    r13 = v4078;

    // 0x140d70260: mov r12, r13
    r12 = v7775;

    // 0x140d7026a: mov rcx, r12
    rcx = v7786;

    // 0x140d70271: mov rbx, r12
    rbx = v7786;

    // 0x140d7028c: mov rcx, r13
    rcx = v7824;

    // 0x140d70293: mov r9, r13
    r9 = v7824;

    // 0x140d702cc: mov r13, rax
    r13 = v7745;

    // 0x140d702d6: mov r11, rax
    r11 = v7745;

    // 0x140d702ed: mov r12, r13
    r12 = v7903;

    // 0x140d70316: mov rcx, r14
    rcx = v7581;

    // 0x140d7031d: or rcx, rdx
    rcx = t156;

    // 0x140d70320: mov rdx, r13
    rdx = v7903;

    // 0x140d7032a: mov r12, qword ptr [rbp - 0x60]
    r12 = v5755;

    // 0x140d70332: add rsi, r11
    rsi = v7759;

    // 0x140d70335: sub rdx, r11
    rdx = v8019;

    // 0x140d7033c: add rdx, rsi
    rdx = v8033;

    // 0x140d7036b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3020;

    // 0x140d7036f: mov rdx, r11
    rdx = v8089;

    // 0x140d70376: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4407;

    // 0x140d7037d: add rdi, rdx
    rdi = v8097;

    // 0x140d70380: mov rax, qword ptr [rbp - 0x48]
    rax = v5800;

    // 0x140d70384: imul rdi, rax
    rdi = v8099;

    // 0x140d7038b: mov r10, rdi
    r10 = v8109;

    // 0x140d703c1: add r8, r10
    r8 = v8121;

    // 0x140d703c8: add r10, rdi
    r10 = v8121;

    // 0x140d703d1: imul r9, r14
    r9 = v8184;

    // 0x140d703d5: sub rdx, rdi
    rdx = v8113;

    // 0x140d703db: add rdx, qword ptr [rbp - 0x98]
    rdx = v5237;

    // 0x140d703e2: add rdi, r8
    rdi = v8164;

    // 0x140d703f0: sub rdx, rsi
    rdx = v8220;

    // 0x140d703f3: add rdi, rsi
    rdi = v8252;

    // 0x140d703f6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7436;

    // 0x140d703fa: imul rdx, rbx
    rdx = t157;

    // 0x140d703fe: add rdi, rdx
    rdi = v8274;

    // 0x140d70412: mov r13, qword ptr [rbp - 0x30]
    r13 = v2807;

    // 0x140d70419: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3726;

    // 0x140d70430: mov r11, rax
    r11 = v8107;

    // 0x140d70433: imul rsi, rax
    rsi = v8320;

    // 0x140d70437: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3033;

    // 0x140d7043e: sub rdi, r8
    rdi = t158;

    // 0x140d70441: sub rdi, rsi
    rdi = t159;

    // 0x140d70444: or rcx, r12
    rcx = v8006;

    // 0x140d70447: imul rdi, rcx
    rdi = t160;

    // 0x140d7044b: add rdi, rsi
    rdi = t161;

    // 0x140d7044e: add rdi, r8
    rdi = t162;

    // 0x140d70465: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4007;

    // 0x140d7047c: imul rsi, rax
    rsi = v8411;

    // 0x140d70480: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3046;

    // 0x140d70487: sub rdi, r8
    rdi = t163;

    // 0x140d7048a: sub rdi, rsi
    rdi = t164;

    // 0x140d7048d: imul rdi, rcx
    rdi = t165;

    // 0x140d70491: add rdi, rsi
    rdi = t166;

    // 0x140d70494: add rdi, r8
    rdi = t167;

    // 0x140d704a8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3059;

    // 0x140d704af: and rdx, r9
    rdx = t168;

    // 0x140d704b2: add rdx, rdx
    rdx = t169;

    // 0x140d704bf: add rcx, r9
    rcx = t170;

    // 0x140d704c2: mov rsi, rcx
    rsi = v8493;

    // 0x140d704c5: sub rcx, rdx
    rcx = t171;

    // 0x140d704c8: mov rdx, r9
    rdx = v8474;

    // 0x140d704d5: and rdx, r10
    rdx = t172;

    // 0x140d704d8: and rsi, r10
    rsi = t173;

    // 0x140d704db: mov rdi, r9
    rdi = v8474;

    // 0x140d704de: shr rdi, 0x29
    rdi = t174;

    // 0x140d704e2: mov r8, r9
    r8 = v8474;

    // 0x140d704e5: shr r8, 0x28
    r8 = t175;

    // 0x140d704e9: and r8d, 0x162c43
    r8 = t176;

    // 0x140d704f3: adc edi, 0
    rdi = t177;

    // 0x140d704f6: and rcx, r10
    rcx = t178;

    // 0x140d704fc: sbb edi, r8d
    rdi = t179;

    // 0x140d704ff: add edi, 0x4b1621
    rdi = t180;

    // 0x140d70505: shl rdi, 0x29
    rdi = t181;

    // 0x140d70509: sub rcx, r9
    rcx = t182;

    // 0x140d7050c: add rcx, rdi
    rcx = t183;

    // 0x140d7050f: imul rcx, rax
    rcx = v8620;

    // 0x140d70513: add r9, rcx
    r9 = t184;

    // 0x140d70516: mov r8, qword ptr [rbp - 0x70]
    r8 = v4078;

    // 0x140d7051a: mov rdx, r8
    rdx = v8640;

    // 0x140d7051d: sub rdx, r9
    rdx = t185;

    // 0x140d70524: add rcx, rdx
    rcx = v8628;

    // 0x140d70527: neg rcx
    rcx = t186;

    // 0x140d7052a: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8664;

    // 0x140d7053c: sub rsi, r9
    rsi = t187;

    // 0x140d7053f: lea rdi, [r9 + rdx]
    rdi = v8632;

    // 0x140d70543: sub rsi, rdx
    rsi = v8685;

    // 0x140d70546: add rdi, rcx
    rdi = t188;

    // 0x140d70549: sub rsi, rcx
    rsi = t189;

    // 0x140d70556: add rcx, rsi
    rcx = t190;

    // 0x140d70559: imul rcx, rbx
    rcx = t191;

    // 0x140d7055d: add rcx, rdi
    rcx = t192;

    // 0x140d70567: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x140d7056e: mov rax, rdx
    rax = v8752;

    // 0x140d70571: mov rsi, r8
    rsi = v8640;

    // 0x140d7058f: add rsi, rcx
    rsi = v8756;

    // 0x140d70592: sub rax, rcx
    rax = v8758;

    // 0x140d705a2: add rax, qword ptr [rbp - 0x80]
    rax = t193;

    // 0x140d705a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6086;

    // 0x140d705aa: imul rcx, r10
    rcx = v8806;

    // 0x140d705b1: sub rax, rcx
    rax = t194;

    // 0x140d705c1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6193;

    // 0x140d705c9: add rsi, rcx
    rsi = v8828;

    // 0x140d705cc: sub rax, rcx
    rax = v8836;

    // 0x140d705d9: add rcx, rax
    rcx = t195;

    // 0x140d705dc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6700;

    // 0x140d705e0: imul rcx, rbx
    rcx = t196;

    // 0x140d705e4: add rcx, rsi
    rcx = t197;

    // 0x140d70623: add rdx, rcx
    rdx = v8948;

    // 0x140d70637: mov r9, qword ptr [rbp - 0x78]
    r9 = v2994;

    // 0x140d7063e: add rax, qword ptr [rbp - 0x58]
    rax = t198;

    // 0x140d70653: mov rsi, r11
    rsi = v8328;

    // 0x140d70656: imul rax, r11
    rax = v9010;

    // 0x140d70664: imul rsi, rcx
    rsi = v9018;

    // 0x140d70680: sub rsi, rcx
    rsi = v9020;

    // 0x140d70690: imul rdx, r10
    rdx = v9056;

    // 0x140d70697: mov r10, rsi
    r10 = v9068;

    // 0x140d706ab: sub r10, rsi
    r10 = v9076;

    // 0x140d706bb: imul rdi, qword ptr [rbp - 0x20]
    rdi = v9102;

    // 0x140d706d0: imul r8, rbx
    r8 = t199;

    // 0x140d706d7: add rax, rcx
    rax = v9136;

    // 0x140d706dd: add rax, rsi
    rax = v9152;

    // 0x140d706e3: add rax, r8
    rax = t200;

    // 0x140d706f0: add rcx, rax
    rcx = t201;

    // 0x140d706f3: add rcx, qword ptr [rbp - 0x10]
    rcx = t202;

    // 0x140d706f7: mov r12, r15
    r12 = v7468;

    // 0x140d70701: pop rbp
    rbp = v2057;

    // 0x14042b2a4: mov rsp, r12
    rsp = v9202;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7460;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7618;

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
    rsi = v7724;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8278;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8371;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8453;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8733;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042b2b4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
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
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x14040f1c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e5a27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e5a38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d6f2f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d6f2ff: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x2e;
    *(uint8_t*)0x7fff001fed75 = 0x46;
    *(uint8_t*)0x7fff001fed74 = 0x10;
    *(uint8_t*)0x7fff001fed73 = 0x5;
    *(uint8_t*)0x7fff001fed72 = 0x4a;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140d6f34c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6b2c7e8f40d8592c;

    // 0x140d6f353: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140d6f35c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t287;
    *(uint8_t*)0x7fff001fede6 = t288;
    *(uint8_t*)0x7fff001fede5 = t289;
    *(uint8_t*)0x7fff001fede4 = t290;
    *(uint8_t*)0x7fff001fede3 = t291;
    *(uint8_t*)0x7fff001fede2 = t292;
    *(uint8_t*)0x7fff001fede1 = t293;
    *(uint64_t*)0x7fff001fede0 = v2878;

    // 0x140d6f36d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x822dfb9fba5207a8;

    // 0x140d6f374: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x140d6f382: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x822dfb9fba5207a7;

    // 0x140d6f388: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140d6f3a3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t294;
    *(uint8_t*)0x7fff001fed56 = t295;
    *(uint8_t*)0x7fff001fed55 = t296;
    *(uint8_t*)0x7fff001fed54 = t297;
    *(uint8_t*)0x7fff001fed53 = t298;
    *(uint8_t*)0x7fff001fed52 = t299;
    *(uint8_t*)0x7fff001fed51 = t300;
    *(uint64_t*)0x7fff001fed50 = v2968;

    // 0x140d6f3b2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t301;
    *(uint8_t*)0x7fff001fed4e = t302;
    *(uint8_t*)0x7fff001fed4d = t303;
    *(uint8_t*)0x7fff001fed4c = t304;
    *(uint8_t*)0x7fff001fed4b = t305;
    *(uint8_t*)0x7fff001fed4a = t306;
    *(uint8_t*)0x7fff001fed49 = t307;
    *(uint64_t*)0x7fff001fed48 = v2981;

    // 0x140d6f3c1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x140d6f3cd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t308;
    *(uint8_t*)0x7fff001fedde = t309;
    *(uint8_t*)0x7fff001feddd = t310;
    *(uint8_t*)0x7fff001feddc = t311;
    *(uint8_t*)0x7fff001feddb = t312;
    *(uint8_t*)0x7fff001fedda = t313;
    *(uint8_t*)0x7fff001fedd9 = t314;
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x140d6f3d9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3020;

    // 0x140d6f3e5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t315;
    *(uint8_t*)0x7fff001fed3e = t316;
    *(uint8_t*)0x7fff001fed3d = t317;
    *(uint8_t*)0x7fff001fed3c = t318;
    *(uint8_t*)0x7fff001fed3b = t319;
    *(uint8_t*)0x7fff001fed3a = t320;
    *(uint8_t*)0x7fff001fed39 = t321;
    *(uint64_t*)0x7fff001fed38 = v3033;

    // 0x140d6f3f4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v3046;

    // 0x140d6f403: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t329;
    *(uint8_t*)0x7fff001fed7e = t330;
    *(uint8_t*)0x7fff001fed7d = t331;
    *(uint8_t*)0x7fff001fed7c = t332;
    *(uint8_t*)0x7fff001fed7b = t333;
    *(uint8_t*)0x7fff001fed7a = t334;
    *(uint8_t*)0x7fff001fed79 = t335;
    *(uint64_t*)0x7fff001fed78 = v3059;

    // 0x140d6f414: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed37 = t301;
    *(uint8_t*)0x7fff001fed36 = t302;
    *(uint8_t*)0x7fff001fed35 = t303;
    *(uint8_t*)0x7fff001fed34 = t304;
    *(uint8_t*)0x7fff001fed33 = t305;
    *(uint8_t*)0x7fff001fed32 = t306;
    *(uint8_t*)0x7fff001fed31 = t307;
    *(uint64_t*)0x7fff001fed30 = v2981;

    // 0x140d6f44c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed37 = t322;
    *(uint8_t*)0x7fff001fed36 = t323;
    *(uint8_t*)0x7fff001fed35 = t324;
    *(uint8_t*)0x7fff001fed34 = t325;
    *(uint8_t*)0x7fff001fed33 = t326;
    *(uint8_t*)0x7fff001fed32 = t327;
    *(uint8_t*)0x7fff001fed31 = t328;
    *(uint64_t*)0x7fff001fed30 = v3046;

    // 0x140d6f477: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x140d6f48b: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed37 = t315;
    *(uint8_t*)0x7fff001fed36 = t316;
    *(uint8_t*)0x7fff001fed35 = t317;
    *(uint8_t*)0x7fff001fed34 = t318;
    *(uint8_t*)0x7fff001fed33 = t319;
    *(uint8_t*)0x7fff001fed32 = t320;
    *(uint8_t*)0x7fff001fed31 = t321;
    *(uint64_t*)0x7fff001fed30 = v3033;

    // 0x140d6f4c9: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140d6f4e4: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed30 = v3262;

    // 0x140d6f516: cmp ebx, 0x48
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f535: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f564: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xe9;
    *(uint8_t*)0x7fff001fee06 = 0xe3;
    *(uint8_t*)0x7fff001fee05 = 0xe9;
    *(uint8_t*)0x7fff001fee04 = 0xd8;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0x1;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x140d6f5aa: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140d6f5dd: mov qword ptr [r14 + rbx], r10
    *(uint64_t*)0x7fff001fed30 = v3592;

    // 0x140d6f5ed: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x50;

    // 0x140d6f600: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6f62d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x90;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0xfd;
    *(uint8_t*)0x7fff001fed44 = 0xd9;
    *(uint8_t*)0x7fff001fed43 = 0xfb;
    *(uint8_t*)0x7fff001fed42 = 0x9b;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v3726;

    // 0x140d6f637: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x25;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0x97;
    *(uint8_t*)0x7fff001fed64 = 0x78;
    *(uint8_t*)0x7fff001fed63 = 0xe7;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v3318;

    // 0x140d6f642: cmp edx, 0x58
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f659: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f683: cmp edi, 0x60
    *(bytes<0>*)<sym> = 0x39000;

    // 0x140d6f698: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x1de39e;

    // 0x140d6f6ce: cmp rax, 0x20
    *(bytes<0>*)<sym> = t336;

    // 0x140d6f6d2: adc r11d, 0
    *(bytes<0>*)<sym> = t337;

    // 0x140d6f6da: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x90;
    *(uint8_t*)0x7fff001fed5e = 0x90;
    *(uint8_t*)0x7fff001fed5d = 0xfd;
    *(uint8_t*)0x7fff001fed5c = 0xd9;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0x9b;
    *(uint8_t*)0x7fff001fed59 = 0xf1;
    *(uint64_t*)0x7fff001fed58 = v4007;

    // 0x140d6f775: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x90;
    *(uint8_t*)0x7fff001fedc6 = 0x90;
    *(uint8_t*)0x7fff001fedc5 = 0xfd;
    *(uint8_t*)0x7fff001fedc4 = 0xd9;
    *(uint8_t*)0x7fff001fedc3 = 0xfb;
    *(uint8_t*)0x7fff001fedc2 = 0x9b;
    *(uint8_t*)0x7fff001fedc1 = 0xf1;
    *(uint64_t*)0x7fff001fedc0 = v4078;

    // 0x140d6f7a8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4185;

    // 0x140d6f807: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4fe11a165c22cec6;

    // 0x140d6f835: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x67;
    *(uint8_t*)0x7fff001fed86 = 0x97;
    *(uint8_t*)0x7fff001fed85 = 0xc;
    *(uint8_t*)0x7fff001fed84 = 0xe6;
    *(uint8_t*)0x7fff001fed83 = 0x8a;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0xb3;
    *(uint64_t*)0x7fff001fed80 = v4407;

    // 0x140d6f83c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4392;

    // 0x140d6f844: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v4437;

    // 0x140d6f85c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t338;
    *(uint8_t*)0x7fff001fed9e = t339;
    *(uint8_t*)0x7fff001fed9d = t340;
    *(uint8_t*)0x7fff001fed9c = t341;
    *(uint8_t*)0x7fff001fed9b = t342;
    *(uint8_t*)0x7fff001fed9a = t343;
    *(uint8_t*)0x7fff001fed99 = t344;
    *(uint64_t*)0x7fff001fed98 = v4472;

    // 0x140d6f88c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2211a80f3fa8f6e;

    // 0x140d6f896: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4546;

    // 0x140d6f8c6: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4608;

    // 0x140d6f8e4: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4654;

    // 0x140d6f8f5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4671;

    // 0x140d6f911: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4702;

    // 0x140d6f979: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140d6f989: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6f98f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x15a6aa0;

    // 0x140d6f9eb: cmp qword ptr [rbp - 0x28], r15
    *(bytes<0>*)<sym> = v4702;

    // 0x140d6fa01: mov qword ptr [r14 + rcx], r9
    *(uint8_t*)0x7fff001fed37 = 0x67;
    *(uint8_t*)0x7fff001fed36 = 0x97;
    *(uint8_t*)0x7fff001fed35 = 0xc;
    *(uint8_t*)0x7fff001fed34 = 0xe6;
    *(uint8_t*)0x7fff001fed33 = 0x8a;
    *(uint8_t*)0x7fff001fed32 = 0xb5;
    *(uint8_t*)0x7fff001fed31 = 0xb3;
    *(uint64_t*)0x7fff001fed30 = v5043;

    // 0x140d6fa05: cmp rsi, r15
    *(bytes<0>*)<sym> = v4755;

    // 0x140d6fa20: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6fa2e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6fa41: cmp r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x1629eaa;

    // 0x140d6fa64: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc3;
    *(uint8_t*)0x7fff001fed9e = 0x2;
    *(uint8_t*)0x7fff001fed9d = 0xc5;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0x5a;
    *(uint8_t*)0x7fff001fed99 = 0x6a;
    *(uint64_t*)0x7fff001fed98 = v5237;

    // 0x140d6fbb7: mov qword ptr [r10 + rcx - 0x60], rdi
    *(uint8_t*)0x7fff001ff00f = 0xc3;
    *(uint8_t*)0x7fff001ff00e = 0x2;
    *(uint8_t*)0x7fff001ff00d = 0xc5;
    *(uint8_t*)0x7fff001ff00c = 0x3d;
    *(uint8_t*)0x7fff001ff00b = 0x55;
    *(uint8_t*)0x7fff001ff00a = 0x5a;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v5341;

    // 0x140d6fbd3: cmp r8, rax
    *(bytes<0>*)<sym> = t345;

    // 0x140d6fc00: and r14d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x140d6fc12: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x66;
    *(uint8_t*)0x7fff001feda6 = 0x4f;
    *(uint8_t*)0x7fff001feda5 = 0x2e;
    *(uint8_t*)0x7fff001feda4 = 0xea;
    *(uint8_t*)0x7fff001feda3 = 0xfc;
    *(uint8_t*)0x7fff001feda2 = 0xa2;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v5733;

    // 0x140d6fc24: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5755;

    // 0x140d6fc45: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5800;

    // 0x140d6fc57: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v5819;

    // 0x140d6fd39: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6086;

    // 0x140d6fd83: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd302bace33c7044e;

    // 0x140d6fd97: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6193;

    // 0x140d6fdca: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x5c;
    *(uint8_t*)0x7fff001fedad = 0x13;
    *(uint8_t*)0x7fff001fedac = 0xe8;
    *(uint8_t*)0x7fff001fedab = 0x4b;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0xf1;
    *(uint64_t*)0x7fff001feda8 = v6264;

    // 0x140d6fe1b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v6356;

    // 0x140d6febf: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6545;

    // 0x140d6ff0c: cmp r12, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x140d6ff38: movzx ecx, bl
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x140d6ff3b: and r11d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x140d6ff3e: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v6700;

    // 0x140d6ff4c: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v6729;

    // 0x140d6ff8e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v6837;

    // 0x140d70000: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xffffffd9fb9bf170;

    // 0x140d70009: cmp r9, r8
    *(bytes<0>*)<sym> = 0x1316336280;

    // 0x140d700a7: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x29a6d800000;

    // 0x140d700ae: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x94221800000;

    // 0x140d70133: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7382;

    // 0x140d70163: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t386;
    *(uint8_t*)0x7fff001fee0e = t387;
    *(uint8_t*)0x7fff001fee0d = t388;
    *(uint8_t*)0x7fff001fee0c = t389;
    *(uint8_t*)0x7fff001fee0b = t390;
    *(uint8_t*)0x7fff001fee0a = t391;
    *(uint8_t*)0x7fff001fee09 = t392;
    *(uint64_t*)0x7fff001fee08 = v7436;

    // 0x140d70175: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = t393;
    *(uint8_t*)0x7fff001fee46 = t394;
    *(uint8_t*)0x7fff001fee45 = t395;
    *(uint8_t*)0x7fff001fee44 = t396;
    *(uint8_t*)0x7fff001fee43 = t397;
    *(uint8_t*)0x7fff001fee42 = t398;
    *(uint8_t*)0x7fff001fee41 = t399;
    *(uint64_t*)0x7fff001fee40 = v7470;

    // 0x140d70178: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v7460;

    // 0x140d701cd: mov qword ptr [r15 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t407;
    *(uint8_t*)0x7fff001fee76 = t408;
    *(uint8_t*)0x7fff001fee75 = t409;
    *(uint8_t*)0x7fff001fee74 = t410;
    *(uint8_t*)0x7fff001fee73 = t411;
    *(uint8_t*)0x7fff001fee72 = t412;
    *(uint8_t*)0x7fff001fee71 = t413;
    *(uint64_t*)0x7fff001fee70 = v7618;

    // 0x140d70217: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
    *(uint64_t*)0x7fff001feec8 = v7724;

    // 0x140d702f8: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xffffff7c9785c302;

    // 0x140d7033f: mov qword ptr [r15 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8053;

    // 0x140d70401: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v8278;

    // 0x140d70451: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v8371;

    // 0x140d70497: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v8453;

    // 0x140d704e9: and r8d, 0x162c43
    *(bytes<0>*)<sym> = t442;

    // 0x140d704f0: cmp rsi, rdx
    *(bytes<0>*)<sym> = t443;

    // 0x140d704f3: adc edi, 0
    *(bytes<0>*)<sym> = t444;

    // 0x140d704f9: cmp rsi, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x140d704fc: sbb edi, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x140d704ff: add edi, 0x4b1621
    *(bytes<0>*)<sym> = t447;

    // 0x140d70560: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t448;
    *(uint8_t*)0x7fff001fefb6 = t449;
    *(uint8_t*)0x7fff001fefb5 = t450;
    *(uint8_t*)0x7fff001fefb4 = t451;
    *(uint8_t*)0x7fff001fefb3 = t452;
    *(uint8_t*)0x7fff001fefb2 = t453;
    *(uint8_t*)0x7fff001fefb1 = t454;
    *(uint64_t*)0x7fff001fefb0 = v8733;

    // 0x140d705e7: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t455;
    *(uint8_t*)0x7fff001fefde = t456;
    *(uint8_t*)0x7fff001fefdd = t457;
    *(uint8_t*)0x7fff001fefdc = t458;
    *(uint8_t*)0x7fff001fefdb = t459;
    *(uint8_t*)0x7fff001fefda = t460;
    *(uint8_t*)0x7fff001fefd9 = t461;
    *(uint64_t*)0x7fff001fefd8 = v8892;

    // 0x140d70626: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x71;
    *(uint8_t*)0x7fff001fefe6 = 0x2d;
    *(uint8_t*)0x7fff001fefe5 = 0x9f;
    *(uint8_t*)0x7fff001fefe4 = 0x26;
    *(uint8_t*)0x7fff001fefe3 = 0xbc;
    *(uint8_t*)0x7fff001fefe2 = 0xb3;
    *(uint8_t*)0x7fff001fefe1 = 0x3d;
    *(uint64_t*)0x7fff001fefe0 = v8960;

    // 0x140d70642: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v8991;

    // 0x14042b2a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14042b2ac;

    // 0x14042b2b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14042b2b8;

    // 0xc302c53d555a6aa0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t469;
    *(uint8_t*)0xc302c53d555a6aa0 = t469;

    // 0xc302c53d555a6aa2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t470;
    *(uint8_t*)0xc302c53d555a6aa0 = t470;

    // 0xc302c53d555a6aa4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t471;
    *(uint8_t*)0xc302c53d555a6aa0 = t471;

    // 0xc302c53d555a6aa6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t472;
    *(uint8_t*)0xc302c53d555a6aa0 = t472;

    // 0xc302c53d555a6aa8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t473;
    *(uint8_t*)0xc302c53d555a6aa0 = t473;

    // 0xc302c53d555a6aaa: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t474;
    *(uint8_t*)0xc302c53d555a6aa0 = t474;

    // 0xc302c53d555a6aac: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t475;
    *(uint8_t*)0xc302c53d555a6aa0 = t475;

    // 0xc302c53d555a6aae: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t476;
    *(uint8_t*)0xc302c53d555a6aa0 = t476;

    // 0xc302c53d555a6ab0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t477;
    *(uint8_t*)0xc302c53d555a6aa0 = t477;

    // 0xc302c53d555a6ab2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t478;
    *(uint8_t*)0xc302c53d555a6aa0 = t478;

    // 0xc302c53d555a6ab4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t479;
    *(uint8_t*)0xc302c53d555a6aa0 = t479;

    // 0xc302c53d555a6ab6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t480;
    *(uint8_t*)0xc302c53d555a6aa0 = t480;

    // 0xc302c53d555a6ab8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t481;
    *(uint8_t*)0xc302c53d555a6aa0 = t481;

    // 0xc302c53d555a6aba: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t482;
    *(uint8_t*)0xc302c53d555a6aa0 = t482;

    // 0xc302c53d555a6abc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t483;
    *(uint8_t*)0xc302c53d555a6aa0 = t483;

    // 0xc302c53d555a6abe: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t484;
    *(uint8_t*)0xc302c53d555a6aa0 = t484;

    // 0xc302c53d555a6ac0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t485;
    *(uint8_t*)0xc302c53d555a6aa0 = t485;

    // 0xc302c53d555a6ac2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t486;
    *(uint8_t*)0xc302c53d555a6aa0 = t486;

    // 0xc302c53d555a6ac4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t487;
    *(uint8_t*)0xc302c53d555a6aa0 = t487;

    // 0xc302c53d555a6ac6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t488;
    *(uint8_t*)0xc302c53d555a6aa0 = t488;

    // 0xc302c53d555a6ac8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t489;
    *(uint8_t*)0xc302c53d555a6aa0 = t489;

    // 0xc302c53d555a6aca: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t490;
    *(uint8_t*)0xc302c53d555a6aa0 = t490;

    // 0xc302c53d555a6acc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t491;
    *(uint8_t*)0xc302c53d555a6aa0 = t491;

    // 0xc302c53d555a6ace: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t492;
    *(uint8_t*)0xc302c53d555a6aa0 = t492;

    // 0xc302c53d555a6ad0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t493;
    *(uint8_t*)0xc302c53d555a6aa0 = t493;

    // 0xc302c53d555a6ad2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t494;
    *(uint8_t*)0xc302c53d555a6aa0 = t494;

    // 0xc302c53d555a6ad4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t495;
    *(uint8_t*)0xc302c53d555a6aa0 = t495;

    // 0xc302c53d555a6ad6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t496;
    *(uint8_t*)0xc302c53d555a6aa0 = t496;

    // 0xc302c53d555a6ad8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t497;
    *(uint8_t*)0xc302c53d555a6aa0 = t497;

    // 0xc302c53d555a6ada: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t498;
    *(uint8_t*)0xc302c53d555a6aa0 = t498;

    // 0xc302c53d555a6adc: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t499;
    *(uint8_t*)0xc302c53d555a6aa0 = t499;

    // 0xc302c53d555a6ade: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t500;
    *(uint8_t*)0xc302c53d555a6aa0 = t500;

    // 0xc302c53d555a6ae0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t501;
    *(uint8_t*)0xc302c53d555a6aa0 = t501;

    // 0xc302c53d555a6ae2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t502;
    *(uint8_t*)0xc302c53d555a6aa0 = t502;

    // 0xc302c53d555a6ae4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t503;
    *(uint8_t*)0xc302c53d555a6aa0 = t503;

    // 0xc302c53d555a6ae6: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t504;
    *(uint8_t*)0xc302c53d555a6aa0 = t504;

    // 0xc302c53d555a6ae8: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t505;
    *(uint8_t*)0xc302c53d555a6aa0 = t505;

    // 0xc302c53d555a6aea: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t506;
    *(uint8_t*)0xc302c53d555a6aa0 = t506;

    // 0xc302c53d555a6aec: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t507;
    *(uint8_t*)0xc302c53d555a6aa0 = t507;

    // 0xc302c53d555a6aee: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t508;
    *(uint8_t*)0xc302c53d555a6aa0 = t508;

    // 0xc302c53d555a6af0: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t509;
    *(uint8_t*)0xc302c53d555a6aa0 = t509;

    // 0xc302c53d555a6af2: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t510;
    *(uint8_t*)0xc302c53d555a6aa0 = t510;

    // 0xc302c53d555a6af4: add byte ptr [rax], al
    *(uint8_t*)0xc302c53d555a6aa0 = t511;
    *(uint8_t*)0xc302c53d555a6aa0 = t511;
```
