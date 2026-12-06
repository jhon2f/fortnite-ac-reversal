# Devirtualized pseudocode — chain driver_140464a3c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140464a3c` |
| seed | `0xe40751879b1332d3` |
| insns_emulated | `4000` |
| expected_insns | `1334` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcc4f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1249 |
| raw mem_writes | 6645 |
| stmts after lifting | 2770 |
| constant-only writes before fold | 1533 |
| constant-only writes after fold  | 1533 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x120089
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcc51
```

## CSE common sub-expressions

```
    t1 = (v4248 - v3689)
    t2 = (v4250 - v4241)
    t3 = (v4266 + v4258)
    t4 = (v5938 ^ v5934)
    t5 = (v5940 * v5934)
    t6 = (v5951 >> 0x3c)
    t7 = (v5977 >> 0x20)
    t8 = zext<?>(v5988)
    t9 = (v5981 >> (zext<64>(extract<7:0>(v5953)) & 0x3f))
   t10 = (v5991 ^ v5947)
   t11 = (v6035 * v5934)
   t12 = (v6048 ^ v6046)
   t13 = (v6050 * v6046)
   t14 = (v6061 >> 0x3c)
   t15 = (v6070 >> 0x20)
   t16 = zext<?>(v6081)
   t17 = (v6074 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
   t18 = (v6084 ^ v6057)
   t19 = (v6091 * v6046)
   t20 = (v6042 ^ v6098)
   t21 = (v6109 ^ v6102)
   t22 = (v6120 ^ v6118)
   t23 = (v6124 * v6118)
   t24 = (v6135 >> 0x3c)
   t25 = (v6144 >> 0x20)
   t26 = zext<?>(v6155)
   t27 = (v6148 >> (zext<64>(extract<7:0>(v6137)) & 0x3f))
   t28 = (v6158 ^ v6131)
   t29 = (v6165 * v6118)
   t30 = (v6172 ^ v6098)
   t31 = (v6183 ^ v6176)
   t32 = (v6185 | v6111)
   t33 = concat(extract<63:8>(v6176), ((v6239 == 1) ? 0x1 : 0x0))
   t34 = (v6245 ^ v6243)
   t35 = (v6249 * v6243)
   t36 = (v6260 >> 0x3c)
   t37 = (v6269 >> 0x20)
   t38 = zext<?>(v6280)
   t39 = (v6273 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t40 = (v6283 ^ v6256)
   t41 = (v6305 * v6243)
   t42 = concat(0x0, (0x1 & ((v6239 == 1) ? 0x1 : 0x0)))
   t43 = (v6312 ^ v6098)
   t44 = concat(0x0, ((v6345 == 1) ? 0x1 : 0x0))
   t45 = (v6353 ^ v6351)
   t46 = (v6355 * v6351)
   t47 = (v6366 >> 0x3c)
   t48 = (v6375 >> 0x20)
   t49 = zext<?>(v6386)
   t50 = (v6379 >> (zext<64>(extract<7:0>(v6368)) & 0x3f))
   t51 = zext<?>(v6397)
   t52 = zext<?>(v6400)
   t53 = (v6389 ^ v6362)
   t54 = (v6419 * v6351)
   t55 = (v6426 ^ v6098)
   t56 = (v6430 - v6437)
   t57 = (v6453 + v6445)
   t58 = (v6455 * v6401)
   t59 = (v6473 ^ v6469)
   t60 = (v6475 * v6469)
   t61 = (v6486 >> 0x3c)
   t62 = (v6512 >> 0x12)
   t63 = zext<?>(v6523)
   t64 = (v6516 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
   t65 = (v6467 + v6437)
   t66 = (v6543 ^ v6541)
   t67 = (v6547 * v6541)
   t68 = (v6558 >> 0x3c)
   t69 = (v6567 >> 0x12)
   t70 = zext<?>(v6578)
   t71 = (v6571 >> (zext<64>(extract<7:0>(v6560)) & 0x3f))
   t72 = (v6526 ^ v6482)
   t73 = (v6588 * v6469)
   t74 = (v6581 ^ v6554)
   t75 = (v6599 * v6541)
   t76 = (v6595 ^ v6606)
   t77 = (v6619 ^ v6617)
   t78 = (v6621 * v6617)
   t79 = (v6632 >> 0x3c)
   t80 = (v6641 >> 0x12)
   t81 = zext<?>(v6652)
   t82 = (v6645 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
   t83 = (v6662 ^ v6610)
   t84 = (v6655 ^ v6628)
   t85 = (v6684 * v6617)
   t86 = (v6691 ^ v6606)
   t87 = (v6702 ^ v6695)
   t88 = (v6733 - v6533)
   t89 = (v6764 | v6704)
   t90 = concat(extract<63:8>(v6554), ((v6771 == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v6554), 0x0)
   t92 = (v6784 ^ v6782)
   t93 = (v6786 * v6782)
   t94 = (v6797 >> 0x3c)
   t95 = (v6806 >> 0x12)
   t96 = zext<?>(v6817)
   t97 = (v6810 >> (zext<64>(extract<7:0>(v6799)) & 0x3f))
   t98 = (v6820 ^ v6793)
   t99 = (v6827 * v6782)
  t100 = (v6834 ^ v6606)
  t101 = (v6845 ^ v6838)
  t102 = concat(0x0, ((v6852 == 1) ? 0x1 : 0x0))
  t103 = (v6893 ^ v6891)
  t104 = (v6895 * v6891)
  t105 = (v6906 >> 0x3c)
  t106 = (v6915 >> 0x12)
  t107 = zext<?>(v6926)
  t108 = (v6919 >> (zext<64>(extract<7:0>(v6908)) & 0x3f))
  t109 = (v6929 ^ v6902)
  t110 = (v6936 * v6891)
  t111 = (v6943 ^ v6606)
  t112 = (v6965 - v6743)
  t113 = (v7068 + v6986)
  t114 = (v7269 - v7261)
  t115 = (v7479 - v6743)
  t116 = (v7513 + v7505)
  t117 = (v7261 + v3135)
  t118 = (v7539 + v7531)
  t119 = (v7596 - v7570)
  t120 = (v7614 - v7570)
  t121 = (v7624 + v7644)
  t122 = (v7634 - v7644)
  t123 = (v7656 * v7691)
  t124 = (v7711 + v7648)
  t125 = (v7740 & v7736)
  t126 = (v7742 + v7742)
  t127 = (v7736 + v7738)
  t128 = (v7757 - v7749)
  t129 = (v7777 & v7775)
  t130 = (v7765 & v7775)
  t131 = (v7793 >> 0x2a)
  t132 = (v7802 >> 0x29)
  t133 = zext<?>(v7811)
  t134 = (v7767 & v7775)
  t135 = concat(0x0, (((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7843)
  t137 = zext<?>(v7859)
  t138 = zext<?>(v7868)
  t139 = zext<?>(v7877)
  t140 = (v7878 << 0x2a)
  t141 = (v7886 | v7819)
  t142 = (v7900 - v7893)
  t143 = (v7918 - v7893)
  t144 = (v7944 + v7954)
  t145 = (v7936 - v7954)
  t146 = (v7966 * v7715)
  t147 = (v7974 + v7958)
  t148 = (v7986 - v7988)
  t149 = (v8049 - v7893)
  t150 = (v8061 | v7675)
  t151 = (v8051 * v8075)
  t152 = (v8086 - v7893)
  t153 = (v7893 + v8082)
  t154 = (v8088 - v8082)
  t155 = (v8124 - v7738)
  t156 = (v8138 - v7738)
  t157 = (v8176 | v6664)
  t158 = (v8178 | v6704)
  t159 = concat(extract<63:8>(v7728), ((v8220 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v7728), (((v8220 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = concat(extract<63:8>(v7728), ((((v8220 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
  t162 = zext<?>(v8327)
  t163 = (v8196 * v8330)
  t164 = (v8304 + v8337)
  t165 = (v8362 | v8364)
  t166 = (v8360 + v8364)
  t167 = (v8373 - v8366)
  t168 = (v8375 & v8387)
  t169 = (v8403 >> 0x2a)
  t170 = zext<?>(v8423)
  t171 = zext<?>(v8439)
  t172 = (v8377 & v8387)
  t173 = zext<?>(v8463)
  t174 = (v8464 << 0x2a)
  t175 = (v8472 | v8448)
  t176 = (v8486 - v8479)
  t177 = -(v8479)
  t178 = (v8516 + v8536)
  t179 = (v8526 - v8536)
  t180 = (v8548 * v8556)
  t181 = (v8558 + v8540)
  t182 = (v8616 * v8599)
  t183 = (v8624 + v8614)
  t184 = (v8636 - v8628)
  t185 = (v8638 + v8646)
  t186 = -(v8628)
  t187 = (v8709 - v8707)
  t188 = (v8711 * v8075)
  t189 = (v8723 - v8719)
  t190 = (v8719 + v8707)
  t191 = (v8772 - v8770)
  t192 = (v8774 * v8330)
  t193 = (v8782 + v8770)
  t194 = zext<?>(v8805)
  t195 = (v8806 - v8808)
  t196 = (v8822 - v8808)
  t197 = (v8875 - v8364)
  t198 = (v8890 + v8882)
  t199 = (v8904 - v8364)
  t200 = (v8955 - v8957)
  t201 = (v8971 - v8957)
  t202 = (v9020 - v9022)
  t203 = (v9097 - v9083)
  t204 = (v9099 * v8556)
  t205 = (v9107 + v9089)
  t206 = (v9161 - v8707)
  t207 = (v9236 - v9228)
  t208 = (v9246 + v9238)
  t209 = (v9443 * v6401)
  t210 = (v9433 - v9451)
  t211 = (v9463 + v9455)
  t212 = (v9477 + v9483)
  t213 = (v9511 + v9503)
  t214 = (v9533 + v9451)
  t215 = (v9573 + v9565)
  t216 = (v9575 + v7577)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3148)
  t302 = extract<55:48>(v3148)
  t303 = extract<47:40>(v3148)
  t304 = extract<39:32>(v3148)
  t305 = extract<31:24>(v3148)
  t306 = extract<23:16>(v3148)
  t307 = extract<15:8>(v3148)
  t308 = extract<63:56>(v3161)
  t309 = extract<55:48>(v3161)
  t310 = extract<47:40>(v3161)
  t311 = extract<39:32>(v3161)
  t312 = extract<31:24>(v3161)
  t313 = extract<23:16>(v3161)
  t314 = extract<15:8>(v3161)
  t315 = extract<63:56>(v3187)
  t316 = extract<55:48>(v3187)
  t317 = extract<47:40>(v3187)
  t318 = extract<39:32>(v3187)
  t319 = extract<31:24>(v3187)
  t320 = extract<23:16>(v3187)
  t321 = extract<15:8>(v3187)
  t322 = extract<63:56>(v3200)
  t323 = extract<55:48>(v3200)
  t324 = extract<47:40>(v3200)
  t325 = extract<39:32>(v3200)
  t326 = extract<31:24>(v3200)
  t327 = extract<23:16>(v3200)
  t328 = extract<15:8>(v3200)
  t329 = extract<63:56>(v3215)
  t330 = extract<55:48>(v3215)
  t331 = extract<47:40>(v3215)
  t332 = extract<39:32>(v3215)
  t333 = extract<31:24>(v3215)
  t334 = extract<23:16>(v3215)
  t335 = extract<15:8>(v3215)
  t336 = extract<63:56>(v3241)
  t337 = extract<55:48>(v3241)
  t338 = extract<47:40>(v3241)
  t339 = extract<39:32>(v3241)
  t340 = extract<31:24>(v3241)
  t341 = extract<23:16>(v3241)
  t342 = extract<15:8>(v3241)
  t343 = extract<63:56>(v3254)
  t344 = extract<55:48>(v3254)
  t345 = extract<47:40>(v3254)
  t346 = extract<39:32>(v3254)
  t347 = extract<31:24>(v3254)
  t348 = extract<23:16>(v3254)
  t349 = extract<15:8>(v3254)
  t350 = extract<63:56>(v3267)
  t351 = extract<55:48>(v3267)
  t352 = extract<47:40>(v3267)
  t353 = extract<39:32>(v3267)
  t354 = extract<31:24>(v3267)
  t355 = extract<23:16>(v3267)
  t356 = extract<15:8>(v3267)
  t357 = extract<63:56>(v3280)
  t358 = extract<55:48>(v3280)
  t359 = extract<47:40>(v3280)
  t360 = extract<39:32>(v3280)
  t361 = extract<31:24>(v3280)
  t362 = extract<23:16>(v3280)
  t363 = extract<15:8>(v3280)
  t364 = extract<63:56>(v3293)
  t365 = extract<55:48>(v3293)
  t366 = extract<47:40>(v3293)
  t367 = extract<39:32>(v3293)
  t368 = extract<31:24>(v3293)
  t369 = extract<23:16>(v3293)
  t370 = extract<15:8>(v3293)
  t371 = extract<63:56>(v3306)
  t372 = extract<55:48>(v3306)
  t373 = extract<47:40>(v3306)
  t374 = extract<39:32>(v3306)
  t375 = extract<31:24>(v3306)
  t376 = extract<23:16>(v3306)
  t377 = extract<15:8>(v3306)
  t378 = extract<63:56>(v3787)
  t379 = extract<55:48>(v3787)
  t380 = extract<47:40>(v3787)
  t381 = extract<39:32>(v3787)
  t382 = extract<31:24>(v3787)
  t383 = extract<23:16>(v3787)
  t384 = extract<15:8>(v3787)
  t385 = extract<63:56>(v3851)
  t386 = extract<55:48>(v3851)
  t387 = extract<47:40>(v3851)
  t388 = extract<39:32>(v3851)
  t389 = extract<31:24>(v3851)
  t390 = extract<23:16>(v3851)
  t391 = extract<15:8>(v3851)
  t392 = extract<63:56>(v3915)
  t393 = extract<55:48>(v3915)
  t394 = extract<47:40>(v3915)
  t395 = extract<39:32>(v3915)
  t396 = extract<31:24>(v3915)
  t397 = extract<23:16>(v3915)
  t398 = extract<15:8>(v3915)
  t399 = extract<63:56>(v4974)
  t400 = extract<55:48>(v4974)
  t401 = extract<47:40>(v4974)
  t402 = extract<39:32>(v4974)
  t403 = extract<31:24>(v4974)
  t404 = extract<23:16>(v4974)
  t405 = extract<15:8>(v4974)
  t406 = extract<63:56>(v5125)
  t407 = extract<55:48>(v5125)
  t408 = extract<47:40>(v5125)
  t409 = extract<39:32>(v5125)
  t410 = extract<31:24>(v5125)
  t411 = extract<23:16>(v5125)
  t412 = extract<15:8>(v5125)
  t413 = extract<63:56>(v5846)
  t414 = extract<55:48>(v5846)
  t415 = extract<47:40>(v5846)
  t416 = extract<39:32>(v5846)
  t417 = extract<31:24>(v5846)
  t418 = extract<23:16>(v5846)
  t419 = extract<15:8>(v5846)
  t420 = extract<63:56>(v5917)
  t421 = extract<55:48>(v5917)
  t422 = extract<47:40>(v5917)
  t423 = extract<39:32>(v5917)
  t424 = extract<31:24>(v5917)
  t425 = extract<23:16>(v5917)
  t426 = extract<15:8>(v5917)
  t427 = extract<31:0>(v5953)
  t428 = extract<31:0>(v6063)
  t429 = extract<31:0>(v6137)
  t430 = extract<31:0>(v6262)
  t431 = (v6323 - v6330)
  t432 = extract<31:0>(v6368)
  t433 = (0x1 & ((v6239 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v6396)
  t435 = (extract<31:0>(v6349) & v6397)
  t436 = extract<63:56>(v6401)
  t437 = extract<55:48>(v6401)
  t438 = extract<47:40>(v6401)
  t439 = extract<39:32>(v6401)
  t440 = extract<31:24>(v6400)
  t441 = extract<23:16>(v6400)
  t442 = extract<15:8>(v6400)
  t443 = extract<31:0>(v6488)
  t444 = extract<31:0>(v6560)
  t445 = extract<31:0>(v6634)
  t446 = extract<63:56>(v6664)
  t447 = extract<55:48>(v6664)
  t448 = extract<47:40>(v6664)
  t449 = extract<39:32>(v6664)
  t450 = extract<31:24>(v6664)
  t451 = extract<23:16>(v6664)
  t452 = extract<15:8>(v6664)
  t453 = extract<63:56>(v6704)
  t454 = extract<55:48>(v6704)
  t455 = extract<47:40>(v6704)
  t456 = extract<39:32>(v6704)
  t457 = extract<31:24>(v6704)
  t458 = extract<23:16>(v6704)
  t459 = extract<15:8>(v6704)
  t460 = extract<31:0>(v6799)
  t461 = extract<63:56>(v6847)
  t462 = extract<55:48>(v6847)
  t463 = extract<47:40>(v6847)
  t464 = extract<39:32>(v6847)
  t465 = extract<31:24>(v6847)
  t466 = extract<23:16>(v6847)
  t467 = extract<15:8>(v6847)
  t468 = extract<31:0>(v6908)
  t469 = extract<63:56>(v6947)
  t470 = extract<55:48>(v6947)
  t471 = extract<47:40>(v6947)
  t472 = extract<39:32>(v6947)
  t473 = extract<31:24>(v6947)
  t474 = extract<23:16>(v6947)
  t475 = extract<15:8>(v6947)
  t476 = extract<63:56>(v6743)
  t477 = extract<55:48>(v6743)
  t478 = extract<47:40>(v6743)
  t479 = extract<39:32>(v6743)
  t480 = extract<31:24>(v6743)
  t481 = extract<23:16>(v6743)
  t482 = extract<15:8>(v6743)
  t483 = extract<63:56>(v7577)
  t484 = extract<55:48>(v7577)
  t485 = extract<47:40>(v7577)
  t486 = extract<39:32>(v7577)
  t487 = extract<31:24>(v7577)
  t488 = extract<23:16>(v7577)
  t489 = extract<15:8>(v7577)
  t490 = extract<63:56>(v7691)
  t491 = extract<55:48>(v7691)
  t492 = extract<47:40>(v7691)
  t493 = extract<39:32>(v7691)
  t494 = (extract<31:0>(v7804) & 0x2b1d42)
  t495 = (v7819 - v7786)
  t496 = (extract<31:0>(v7841) | v7811)
  t497 = (v7786 - v7779)
  t498 = (extract<31:0>(v7795) + zext<?>(v7853))
  t499 = (v7859 - v7843)
  t500 = (v7868 + 0x158ea1)
  t501 = extract<63:56>(v8224)
  t502 = extract<55:48>(v8224)
  t503 = extract<47:40>(v8224)
  t504 = extract<39:32>(v8224)
  t505 = extract<31:24>(v8224)
  t506 = extract<23:16>(v8224)
  t507 = extract<15:8>(v8224)
  t508 = extract<63:56>(v7728)
  t509 = extract<55:48>(v7728)
  t510 = extract<47:40>(v7728)
  t511 = extract<39:32>(v7728)
  t512 = extract<31:24>(v7728)
  t513 = extract<23:16>(v7728)
  t514 = extract<15:8>(v7728)
  t515 = extract<63:56>(v7978)
  t516 = extract<55:48>(v7978)
  t517 = extract<47:40>(v7978)
  t518 = extract<39:32>(v7978)
  t519 = extract<31:24>(v7978)
  t520 = extract<23:16>(v7978)
  t521 = extract<15:8>(v7978)
  t522 = extract<63:56>(v8116)
  t523 = extract<55:48>(v8116)
  t524 = extract<47:40>(v8116)
  t525 = extract<39:32>(v8116)
  t526 = extract<31:24>(v8116)
  t527 = extract<23:16>(v8116)
  t528 = extract<15:8>(v8116)
  t529 = extract<63:56>(v8168)
  t530 = extract<55:48>(v8168)
  t531 = extract<47:40>(v8168)
  t532 = extract<39:32>(v8168)
  t533 = extract<31:24>(v8168)
  t534 = extract<23:16>(v8168)
  t535 = extract<15:8>(v8168)
  t536 = ((((v8220 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t537 = zext<?>(v8326)
  t538 = extract<63:56>(v8341)
  t539 = extract<55:48>(v8341)
  t540 = extract<47:40>(v8341)
  t541 = extract<39:32>(v8341)
  t542 = extract<31:24>(v8341)
  t543 = extract<23:16>(v8341)
  t544 = extract<15:8>(v8341)
  t545 = (0x269b31 | extract<31:0>(v8405))
  t546 = (v8396 - v8389)
  t547 = ((0x269b31 + extract<31:0>(v8405)) + zext<?>(v8433))
  t548 = (v8396 - v8448)
  t549 = (v8439 - (v8423 + zext<?>(v8457)))
  t550 = extract<63:56>(v8562)
  t551 = extract<55:48>(v8562)
  t552 = extract<47:40>(v8562)
  t553 = extract<39:32>(v8562)
  t554 = extract<31:24>(v8562)
  t555 = extract<23:16>(v8562)
  t556 = extract<15:8>(v8562)
  t557 = extract<63:56>(v8688)
  t558 = extract<55:48>(v8688)
  t559 = extract<47:40>(v8688)
  t560 = extract<39:32>(v8688)
  t561 = extract<31:24>(v8688)
  t562 = extract<23:16>(v8688)
  t563 = extract<15:8>(v8688)
  t564 = extract<63:56>(v8751)
  t565 = extract<55:48>(v8751)
  t566 = extract<47:40>(v8751)
  t567 = extract<39:32>(v8751)
  t568 = extract<31:24>(v8751)
  t569 = extract<23:16>(v8751)
  t570 = extract<15:8>(v8751)
  t571 = extract<63:56>(v8786)
  t572 = extract<55:48>(v8786)
  t573 = extract<47:40>(v8786)
  t574 = extract<39:32>(v8786)
  t575 = extract<31:24>(v8786)
  t576 = extract<23:16>(v8786)
  t577 = extract<15:8>(v8786)
  t578 = extract<31:0>(v3161)
  t579 = extract<63:56>(v8852)
  t580 = extract<55:48>(v8852)
  t581 = extract<47:40>(v8852)
  t582 = extract<39:32>(v8852)
  t583 = extract<31:24>(v8852)
  t584 = extract<23:16>(v8852)
  t585 = extract<15:8>(v8852)
  t586 = extract<63:56>(v8934)
  t587 = extract<55:48>(v8934)
  t588 = extract<47:40>(v8934)
  t589 = extract<39:32>(v8934)
  t590 = extract<31:24>(v8934)
  t591 = extract<23:16>(v8934)
  t592 = extract<15:8>(v8934)
  t593 = extract<63:56>(v9001)
  t594 = extract<55:48>(v9001)
  t595 = extract<47:40>(v9001)
  t596 = extract<39:32>(v9001)
  t597 = extract<31:24>(v9001)
  t598 = extract<23:16>(v9001)
  t599 = extract<15:8>(v9001)
  t600 = extract<63:56>(v9111)
  t601 = extract<55:48>(v9111)
  t602 = extract<47:40>(v9111)
  t603 = extract<39:32>(v9111)
  t604 = extract<31:24>(v9111)
  t605 = extract<23:16>(v9111)
  t606 = extract<15:8>(v9111)
  t607 = extract<7:0>(v9651)
  t608 = (0x2 * extract<7:0>(v9651))
  t609 = (0x3 * extract<7:0>(v9651))
  t610 = (0x4 * extract<7:0>(v9651))
  t611 = (0x5 * extract<7:0>(v9651))
  t612 = (0x6 * extract<7:0>(v9651))
  t613 = (0x7 * extract<7:0>(v9651))
  t614 = (0x8 * extract<7:0>(v9651))
  t615 = (0x9 * extract<7:0>(v9651))
  t616 = (0xa * extract<7:0>(v9651))
  t617 = (0xb * extract<7:0>(v9651))
  t618 = (0xc * extract<7:0>(v9651))
  t619 = (0xd * extract<7:0>(v9651))
  t620 = (0xe * extract<7:0>(v9651))
  t621 = (0xf * extract<7:0>(v9651))
  t622 = (0x10 * extract<7:0>(v9651))
  t623 = (0x11 * extract<7:0>(v9651))
  t624 = (0x12 * extract<7:0>(v9651))
  t625 = (0x13 * extract<7:0>(v9651))
  t626 = (0x14 * extract<7:0>(v9651))
  t627 = (0x15 * extract<7:0>(v9651))
  t628 = (0x16 * extract<7:0>(v9651))
  t629 = (0x17 * extract<7:0>(v9651))
  t630 = (0x18 * extract<7:0>(v9651))
  t631 = (0x19 * extract<7:0>(v9651))
  t632 = (0x1a * extract<7:0>(v9651))
  t633 = (0x1b * extract<7:0>(v9651))
  t634 = (0x1c * extract<7:0>(v9651))
  t635 = (0x1d * extract<7:0>(v9651))
  t636 = (0x1e * extract<7:0>(v9651))
  t637 = (0x1f * extract<7:0>(v9651))
  t638 = (0x20 * extract<7:0>(v9651))
  t639 = (0x21 * extract<7:0>(v9651))
  t640 = (0x22 * extract<7:0>(v9651))
  t641 = (0x23 * extract<7:0>(v9651))
  t642 = (0x24 * extract<7:0>(v9651))
  t643 = (0x25 * extract<7:0>(v9651))
  t644 = (0x26 * extract<7:0>(v9651))
  t645 = (0x27 * extract<7:0>(v9651))
  t646 = (0x28 * extract<7:0>(v9651))
  t647 = (0x29 * extract<7:0>(v9651))
  t648 = (0x2a * extract<7:0>(v9651))
  t649 = (0x2b * extract<7:0>(v9651))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401235bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14205b2a0: mov rbp, rsp
    rbp = v2783;

    // 0x14205b2aa: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14205b2b6: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14205b2e3: mov rbx, r12
    rbx = v2673;

    // 0x14205b2e6: mov r12, rdx
    r12 = v2805;

    // 0x14205b3f5: mov r15, r14
    r15 = v3109;

    // 0x14205b403: mov rdi, qword ptr [rbx]
    rdi = v2710;

    // 0x14205b40d: mov rdi, qword ptr [rbx + 8]
    rdi = v2048;

    // 0x14205b418: mov rdi, qword ptr [rbx + 0x30]
    rdi = v2050;

    // 0x14205b42e: mov rdi, qword ptr [rbx + 0x50]
    rdi = v2054;

    // 0x14205b439: mov rdi, qword ptr [rbx + 0x88]
    rdi = v2058;

    // 0x14205b447: mov r14, qword ptr [rbx + 0xc0]
    r14 = v2390;

    // 0x14205b44e: mov rdi, qword ptr [rbx + 0xe8]
    rdi = v2051;

    // 0x14205b45c: mov rdi, qword ptr [rbx + 0xf0]
    rdi = v2406;

    // 0x14205b46a: mov rdi, qword ptr [rbx + 0xf8]
    rdi = v2053;

    // 0x14205b478: mov rdi, qword ptr [rbx + 0x100]
    rdi = v2055;

    // 0x14205b486: mov rdi, qword ptr [rbx + 0x120]
    rdi = v2057;

    // 0x14205b494: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x14205b4a2: mov rdi, qword ptr [rbx + 0x158]
    rdi = v2059;

    // 0x14205b4b0: mov rdi, qword ptr [rbx + 0x170]
    rdi = v2049;

    // 0x14205b4be: mov rdi, qword ptr [rbx + 0x198]
    rdi = v2729;

    // 0x14205b4d4: mov rdx, rdi
    rdx = v3332;

    // 0x14205b4da: mov rdi, rdx
    rdi = v3347;

    // 0x14205b4ed: imul r8, r15
    r8 = v3367;

    // 0x14205b4fe: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x14205b521: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2837;

    // 0x14205b529: add r11, r15
    r11 = v3440;

    // 0x14205b530: mov rax, qword ptr [rax + r8]
    rax = v2891;

    // 0x14205b53b: mov rax, qword ptr [r13 + r8]
    rax = v2891;

    // 0x14205b547: mov rax, qword ptr [rsi + r8]
    rax = v2891;

    // 0x14205b552: mov rax, qword ptr [rcx + r8]
    rax = v2891;

    // 0x14205b55d: mov rax, qword ptr [r10 + r8]
    rax = v2891;

    // 0x14205b572: mov rax, qword ptr [rax + r11]
    rax = v2891;

    // 0x14205b5aa: mov r11, qword ptr [rbp - 0x18]
    r11 = v3109;

    // 0x14205b5ae: imul rcx, r11
    rcx = v3563;

    // 0x14205b5d2: mov r10, rbx
    r10 = v3448;

    // 0x14205b5d9: add rax, rsi
    rax = v3639;

    // 0x14205b5e6: mov rax, qword ptr [rcx + rax]
    rax = v2891;

    // 0x14205b5fe: mov rax, r8
    rax = v3462;

    // 0x14205b601: mov r15, r8
    r15 = v3462;

    // 0x14205b604: mov r13, qword ptr [rbp - 0x58]
    r13 = v2805;

    // 0x14205b60b: mov rcx, rax
    rcx = v3691;

    // 0x14205b631: mov r8, rdi
    r8 = v3736;

    // 0x14205b64d: imul rsi, rcx
    rsi = v3711;

    // 0x14205b661: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3254;

    // 0x14205b679: mov rsi, rax
    rsi = v3691;

    // 0x14205b68c: imul rdi, rcx
    rdi = v3821;

    // 0x14205b6a0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3187;

    // 0x14205b6b8: mov rsi, rax
    rsi = v3691;

    // 0x14205b6cb: imul rdi, rcx
    rdi = v3885;

    // 0x14205b6df: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3241;

    // 0x14205b6f7: mov rsi, rax
    rsi = v3691;

    // 0x14205b70a: imul rdi, rcx
    rdi = v3949;

    // 0x14205b71e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3174;

    // 0x14205b736: mov rdx, rax
    rdx = v3691;

    // 0x14205b749: imul rsi, rcx
    rsi = v4013;

    // 0x14205b760: mov rdx, rax
    rdx = v3691;

    // 0x14205b773: imul rsi, rcx
    rsi = v4062;

    // 0x14205b791: mov rdx, rax
    rdx = v3691;

    // 0x14205b7a4: imul rsi, rcx
    rsi = v4122;

    // 0x14205b7cf: imul rdx, r11
    rdx = v4180;

    // 0x14205b7f7: add r10, rdx
    r10 = v4188;

    // 0x14205b807: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3280;

    // 0x14205b80e: sub rdx, r13
    rdx = t1;

    // 0x14205b811: sub rdx, rcx
    rdx = t2;

    // 0x14205b81e: add rsi, rdx
    rsi = t3;

    // 0x14205b835: add rdx, rsi
    rdx = v4286;

    // 0x14205b85d: add r15, rdx
    r15 = v3687;

    // 0x14205b874: sub rcx, rdx
    rcx = v4376;

    // 0x14205b8a5: mov rsi, r11
    rsi = v3588;

    // 0x14205b8a8: imul rdx, r11
    rdx = v4432;

    // 0x14205b8d7: add r12, rdx
    r12 = v4442;

    // 0x14205b946: imul r15, rsi
    r15 = v4600;

    // 0x14205b967: mov rcx, r14
    rcx = v3213;

    // 0x14205b977: mov r14, r8
    r14 = v3738;

    // 0x14205b97d: sub rax, rdx
    rax = v4671;

    // 0x14205b990: add r15, rdx
    r15 = v4697;

    // 0x14205b993: mov r13, qword ptr [rbp - 0x20]
    r13 = v2837;

    // 0x14205b99b: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3228;

    // 0x14205b9a2: mov rsi, rdi
    rsi = v4719;

    // 0x14205b9b3: mov rax, rsi
    rax = v4723;

    // 0x14205b9b9: mov r9, rax
    r9 = v4734;

    // 0x14205b9bc: add r15, rcx
    r15 = v4705;

    // 0x14205b9d1: mov rcx, rdi
    rcx = v4719;

    // 0x14205b9e9: mov rcx, rax
    rcx = v4789;

    // 0x14205b9ec: mov r8, rdx
    r8 = v4790;

    // 0x14205ba0c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4394;

    // 0x14205ba36: mov r12, r14
    r12 = v4669;

    // 0x14205ba3d: add r11, qword ptr [rbp - 0xd8]
    r11 = v4542;

    // 0x14205ba56: add rcx, r9
    rcx = v4739;

    // 0x14205ba66: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3200;

    // 0x14205baa5: mov rsi, rcx
    rsi = v4956;

    // 0x14205bab2: mov rax, rcx
    rax = v4956;

    // 0x14205bad9: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3293;

    // 0x14205bae0: mov r11, qword ptr [rbp - 0x98]
    r11 = v4082;

    // 0x14205bafe: mov r11, rcx
    r11 = v4956;

    // 0x14205bb76: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5379;

    // 0x14205bb7b: mov rax, qword ptr [rbp - 0xb8]
    rax = v4448;

    // 0x14205bbb4: add rax, rdx
    rax = v5448;

    // 0x14205bbc5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3174;

    // 0x14205bbcc: mov rdi, r8
    rdi = v5481;

    // 0x14205bbd6: mov rdx, rdi
    rdx = v5492;

    // 0x14205bbdd: mov r9, qword ptr [rbp - 0x28]
    r9 = v2818;

    // 0x14205bbe8: mov r10, rdi
    r10 = v5492;

    // 0x14205bbfc: mov rbx, r10
    rbx = v5551;

    // 0x14205bc09: mov rdi, r8
    rdi = v5481;

    // 0x14205bc0c: mov r14, r8
    r14 = v5481;

    // 0x14205bc16: mov rdx, rdi
    rdx = v5570;

    // 0x14205bc1d: mov r10, rdi
    r10 = v5570;

    // 0x14205bc2a: xor r10, rdi
    r10 = v5570;

    // 0x14205bc37: mov r11, r14
    r11 = v5561;

    // 0x14205bc41: mov rdx, r11
    rdx = v5621;

    // 0x14205bc48: mov rdi, r11
    rdi = v5621;

    // 0x14205bc59: xor rdi, r11
    rdi = v5621;

    // 0x14205bc6d: mov r8, r14
    r8 = v5561;

    // 0x14205bc77: mov rdx, r8
    rdx = v5687;

    // 0x14205bc7e: mov r11, r8
    r11 = v5687;

    // 0x14205bcd9: mov r8, r14
    r8 = v5561;

    // 0x14205bce3: mov rdx, r8
    rdx = v5811;

    // 0x14205bcea: mov rbx, r8
    rbx = v5811;

    // 0x14205bd01: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3267;

    // 0x14205bd08: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4142;

    // 0x14205bd10: mov rax, qword ptr [rbp - 0x48]
    rax = v4298;

    // 0x14205bd14: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4808;

    // 0x14205bd1b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4835;

    // 0x14205bd23: xor rbx, r8
    rbx = v5811;

    // 0x14205bd3c: mov rax, qword ptr [rbp - 0x40]
    rax = v4348;

    // 0x14205bd40: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4852;

    // 0x14205bd44: mov rax, qword ptr [rdx + rax]
    rax = v5846;

    // 0x14205bd52: mov r14, rcx
    r14 = v5930;

    // 0x14205bd5f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3187;

    // 0x14205bd66: mov r10, rbx
    r10 = v5936;

    // 0x14205bd69: xor r10, rax
    r10 = t4;

    // 0x14205bd6c: imul r10, rax
    r10 = t5;

    // 0x14205bd70: mov rdx, r10
    rdx = v5947;

    // 0x14205bd73: shr rdx, 0x3c
    rdx = t6;

    // 0x14205bd82: mov rdi, r10
    rdi = v5947;

    // 0x14205bd88: shr rdi, cl
    rdi = t7;

    // 0x14205bd8b: mov ecx, edx
    rcx = t8;

    // 0x14205bd8d: shr rdi, cl
    rdi = t9;

    // 0x14205bd90: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4869;

    // 0x14205bd94: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4896;

    // 0x14205bd9b: mov r12, qword ptr [rbp - 0x80]
    r12 = v4928;

    // 0x14205bda6: mov r12, r14
    r12 = v6015;

    // 0x14205bdad: xor rdi, r10
    rdi = t10;

    // 0x14205bdb0: imul rdi, rax
    rdi = t11;

    // 0x14205bdbe: mov r10, rbx
    r10 = v5936;

    // 0x14205bdc1: xor r10, rax
    r10 = t12;

    // 0x14205bdc4: imul r10, rax
    r10 = t13;

    // 0x14205bdc8: mov rdx, r10
    rdx = v6057;

    // 0x14205bdcb: shr rdx, 0x3c
    rdx = t14;

    // 0x14205bdcf: mov rsi, r10
    rsi = v6057;

    // 0x14205bdd5: shr rsi, cl
    rsi = t15;

    // 0x14205bdd8: mov ecx, edx
    rcx = t16;

    // 0x14205bdda: shr rsi, cl
    rsi = t17;

    // 0x14205bddd: xor rsi, r10
    rsi = t18;

    // 0x14205bde0: imul rsi, rax
    rsi = t19;

    // 0x14205bde4: xor rdi, rsi
    rdi = t20;

    // 0x14205bdf1: xor r13, rdi
    r13 = t21;

    // 0x14205bdfe: mov r10, rbx
    r10 = v5936;

    // 0x14205be01: mov r14, rbx
    r14 = v5936;

    // 0x14205be04: xor r10, rdi
    r10 = t22;

    // 0x14205be07: imul r10, rdi
    r10 = t23;

    // 0x14205be0b: mov rdx, r10
    rdx = v6131;

    // 0x14205be0e: shr rdx, 0x3c
    rdx = t24;

    // 0x14205be12: mov rbx, r10
    rbx = v6131;

    // 0x14205be18: shr rbx, cl
    rbx = t25;

    // 0x14205be1b: mov ecx, edx
    rcx = t26;

    // 0x14205be1d: shr rbx, cl
    rbx = t27;

    // 0x14205be20: xor rbx, r10
    rbx = t28;

    // 0x14205be23: imul rbx, rdi
    rbx = t29;

    // 0x14205be27: xor rbx, rsi
    rbx = t30;

    // 0x14205be34: xor rcx, rbx
    rcx = t31;

    // 0x14205be3b: mov r12, r9
    r12 = v5505;

    // 0x14205be41: mov rax, qword ptr [rbp - 0x18]
    rax = v3109;

    // 0x14205be55: sub rdi, r11
    rdi = v6220;

    // 0x14205be58: imul rdi, rdx
    rdi = v6222;

    // 0x14205be5c: or rcx, r13
    rcx = t32;

    // 0x14205be5f: sete bl
    rbx = t33;

    // 0x14205be6c: mov r10, r14
    r10 = v6122;

    // 0x14205be6f: mov r13, r14
    r13 = v6122;

    // 0x14205be72: xor r10, r9
    r10 = t34;

    // 0x14205be75: imul r10, r9
    r10 = t35;

    // 0x14205be79: mov rdx, r10
    rdx = v6256;

    // 0x14205be7c: shr rdx, 0x3c
    rdx = t36;

    // 0x14205be80: mov r14, r10
    r14 = v6256;

    // 0x14205be86: shr r14, cl
    r14 = t37;

    // 0x14205be89: mov ecx, edx
    rcx = t38;

    // 0x14205be8b: shr r14, cl
    r14 = t39;

    // 0x14205be98: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5460;

    // 0x14205bea0: xor r14, r10
    r14 = t40;

    // 0x14205bea3: imul r14, r9
    r14 = t41;

    // 0x14205bea7: and al, bl
    rax = t42;

    // 0x14205bea9: xor r14, rsi
    r14 = t43;

    // 0x14205bebb: sete dl
    rdx = t44;

    // 0x14205bebe: mov rbx, rdx
    rbx = v6347;

    // 0x14205becb: mov r9, r13
    r9 = v6247;

    // 0x14205bece: xor r9, r14
    r9 = t45;

    // 0x14205bed1: imul r9, r14
    r9 = t46;

    // 0x14205bed5: mov rdx, r9
    rdx = v6362;

    // 0x14205bed8: shr rdx, 0x3c
    rdx = t47;

    // 0x14205bedc: mov r10, r9
    r10 = v6362;

    // 0x14205bee2: shr r10, cl
    r10 = t48;

    // 0x14205bee5: mov ecx, edx
    rcx = t49;

    // 0x14205bee7: shr r10, cl
    r10 = t50;

    // 0x14205beea: movzx eax, al
    rax = t51;

    // 0x14205beed: and ebx, eax
    rbx = t52;

    // 0x14205bef3: xor r10, r9
    r10 = t53;

    // 0x14205bef6: imul r10, r14
    r10 = t54;

    // 0x14205befa: xor r10, rsi
    r10 = t55;

    // 0x14205befd: add rdi, r11
    rdi = v6230;

    // 0x14205bf00: sub r10, rdi
    r10 = t56;

    // 0x14205bf0d: add rax, r10
    rax = t57;

    // 0x14205bf10: imul rax, rbx
    rax = t58;

    // 0x14205bf14: mov r11, rax
    r11 = v6463;

    // 0x14205bf21: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3215;

    // 0x14205bf28: mov r10, rsi
    r10 = v6471;

    // 0x14205bf2b: xor r10, r9
    r10 = t59;

    // 0x14205bf2e: imul r10, r9
    r10 = t60;

    // 0x14205bf32: mov rdx, r10
    rdx = v6482;

    // 0x14205bf35: shr rdx, 0x3c
    rdx = t61;

    // 0x14205bf40: mov r8, r10
    r8 = v6482;

    // 0x14205bf45: shr r8, cl
    r8 = t62;

    // 0x14205bf48: mov ecx, edx
    rcx = t63;

    // 0x14205bf4a: shr r8, cl
    r8 = t64;

    // 0x14205bf4d: add r11, rdi
    r11 = t65;

    // 0x14205bf5a: mov rbx, rsi
    rbx = v6471;

    // 0x14205bf5d: mov r14, rsi
    r14 = v6471;

    // 0x14205bf60: xor rbx, rdi
    rbx = t66;

    // 0x14205bf63: imul rbx, rdi
    rbx = t67;

    // 0x14205bf67: mov rdx, rbx
    rdx = v6554;

    // 0x14205bf6a: shr rdx, 0x3c
    rdx = t68;

    // 0x14205bf6e: mov rsi, rbx
    rsi = v6554;

    // 0x14205bf73: shr rsi, cl
    rsi = t69;

    // 0x14205bf76: mov ecx, edx
    rcx = t70;

    // 0x14205bf78: shr rsi, cl
    rsi = t71;

    // 0x14205bf7b: xor r8, r10
    r8 = t72;

    // 0x14205bf7e: imul r8, r9
    r8 = t73;

    // 0x14205bf82: xor rsi, rbx
    rsi = t74;

    // 0x14205bf85: imul rsi, rdi
    rsi = t75;

    // 0x14205bf89: xor r8, rsi
    r8 = t76;

    // 0x14205bf96: mov r9, r14
    r9 = v6545;

    // 0x14205bf99: xor r9, rdi
    r9 = t77;

    // 0x14205bf9c: imul r9, rdi
    r9 = t78;

    // 0x14205bfa0: mov rdx, r9
    rdx = v6628;

    // 0x14205bfa3: shr rdx, 0x3c
    rdx = t79;

    // 0x14205bfa7: mov r10, r9
    r10 = v6628;

    // 0x14205bfac: shr r10, cl
    r10 = t80;

    // 0x14205bfaf: mov ecx, edx
    rcx = t81;

    // 0x14205bfb1: shr r10, cl
    r10 = t82;

    // 0x14205bfbe: xor rcx, r8
    rcx = t83;

    // 0x14205bfc1: mov r8, rcx
    r8 = v6664;

    // 0x14205bfc8: xor r10, r9
    r10 = t84;

    // 0x14205bfcb: imul r10, rdi
    r10 = t85;

    // 0x14205bfcf: xor r10, rsi
    r10 = t86;

    // 0x14205bfdc: xor rdi, r10
    rdi = t87;

    // 0x14205bfe6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4669;

    // 0x14205bff6: sub r9, r11
    r9 = t88;

    // 0x14205bff9: mov r15, r11
    r15 = v6533;

    // 0x14205c007: mov r11, r9
    r11 = v6758;

    // 0x14205c00a: mov rcx, r8
    rcx = v6671;

    // 0x14205c00d: or rcx, rdi
    rcx = t89;

    // 0x14205c010: sete bl
    rbx = t90;

    // 0x14205c013: and bl, dl
    rbx = t91;

    // 0x14205c01f: mov r8, r14
    r8 = v6545;

    // 0x14205c022: xor r8, rdi
    r8 = t92;

    // 0x14205c025: imul r8, rdi
    r8 = t93;

    // 0x14205c029: mov rdx, r8
    rdx = v6793;

    // 0x14205c02c: shr rdx, 0x3c
    rdx = t94;

    // 0x14205c030: mov r10, r8
    r10 = v6793;

    // 0x14205c035: shr r10, cl
    r10 = t95;

    // 0x14205c038: mov ecx, edx
    rcx = t96;

    // 0x14205c03a: shr r10, cl
    r10 = t97;

    // 0x14205c03d: xor r10, r8
    r10 = t98;

    // 0x14205c040: imul r10, rdi
    r10 = t99;

    // 0x14205c044: xor r10, rsi
    r10 = t100;

    // 0x14205c051: xor rcx, r10
    rcx = t101;

    // 0x14205c060: sete dl
    rdx = t102;

    // 0x14205c068: mov r13, rdx
    r13 = v6871;

    // 0x14205c079: mov r8, r14
    r8 = v6545;

    // 0x14205c07c: xor r8, rdi
    r8 = t103;

    // 0x14205c07f: imul r8, rdi
    r8 = t104;

    // 0x14205c083: mov rdx, r8
    rdx = v6902;

    // 0x14205c086: shr rdx, 0x3c
    rdx = t105;

    // 0x14205c08a: mov r9, r8
    r9 = v6902;

    // 0x14205c08f: shr r9, cl
    r9 = t106;

    // 0x14205c092: mov ecx, edx
    rcx = t107;

    // 0x14205c094: shr r9, cl
    r9 = t108;

    // 0x14205c097: xor r9, r8
    r9 = t109;

    // 0x14205c09a: imul r9, rdi
    r9 = t110;

    // 0x14205c09e: xor r9, rsi
    r9 = t111;

    // 0x14205c0a8: mov rsi, r9
    rsi = v6947;

    // 0x14205c0ab: sub rsi, r15
    rsi = t112;

    // 0x14205c0b5: sub rsi, r11
    rsi = v6967;

    // 0x14205c0c6: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3531;

    // 0x14205c0cd: mov r10, r9
    r10 = v7007;

    // 0x14205c0d7: mov rdx, r10
    rdx = v7018;

    // 0x14205c0e5: mov rdi, r10
    rdi = v7018;

    // 0x14205c0fc: add r14, rsi
    r14 = t113;

    // 0x14205c110: mov r10, r9
    r10 = v7007;

    // 0x14205c11a: mov rdx, r10
    rdx = v7100;

    // 0x14205c121: mov rsi, r10
    rsi = v7100;

    // 0x14205c14f: mov r8, r9
    r8 = v7007;

    // 0x14205c159: mov rdx, r8
    rdx = v7171;

    // 0x14205c160: mov r10, r8
    r10 = v7171;

    // 0x14205c188: mov rdx, r12
    rdx = v6196;

    // 0x14205c195: mov r10, qword ptr [rbp - 0x20]
    r10 = v2837;

    // 0x14205c1a0: add rdi, r15
    rdi = v6743;

    // 0x14205c1ad: sub r8, rdi
    r8 = t114;

    // 0x14205c1cc: mov rdx, r9
    rdx = v7007;

    // 0x14205c1cf: mov r15, r9
    r15 = v7007;

    // 0x14205c1d9: mov rbx, rdx
    rbx = v7318;

    // 0x14205c1e0: mov r12, rdx
    r12 = v7318;

    // 0x14205c1ea: shr r12, cl
    r12 = v7335;

    // 0x14205c20c: mov r10, rdx
    r10 = v7393;

    // 0x14205c219: mov r12, r15
    r12 = v7309;

    // 0x14205c223: mov rdx, r12
    rdx = v7408;

    // 0x14205c22a: mov rbx, r12
    rbx = v7408;

    // 0x14205c24c: mov rax, rbx
    rax = v7461;

    // 0x14205c24f: sub rax, qword ptr [rbp - 0x138]
    rax = t115;

    // 0x14205c256: sub rax, qword ptr [rbp - 0x68]
    rax = v7481;

    // 0x14205c25a: sub rax, r14
    rax = v7489;

    // 0x14205c25d: sub rax, r8
    rax = v7497;

    // 0x14205c26a: add rdx, rax
    rdx = t116;

    // 0x14205c26d: add rdi, qword ptr [rbp - 0x130]
    rdi = t117;

    // 0x14205c274: add rdi, r8
    rdi = v7523;

    // 0x14205c281: add rax, rdi
    rax = t118;

    // 0x14205c288: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2818;

    // 0x14205c295: add rax, rdx
    rax = v7541;

    // 0x14205c29c: mov rax, qword ptr [rbp - 0x108]
    rax = v3148;

    // 0x14205c2a3: sub rax, r15
    rax = t119;

    // 0x14205c2a6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6015;

    // 0x14205c2aa: mov rcx, rbx
    rcx = v7606;

    // 0x14205c2b1: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3241;

    // 0x14205c2b8: sub rdx, r15
    rdx = t120;

    // 0x14205c2bb: lea rsi, [rcx + r15]
    rsi = v7570;

    // 0x14205c2bf: sub rdx, rcx
    rdx = v7616;

    // 0x14205c2c2: sub rax, rcx
    rax = v7598;

    // 0x14205c2c5: mov r11, qword ptr [rbp - 0x40]
    r11 = v6202;

    // 0x14205c2c9: imul rdx, r11
    rdx = v7626;

    // 0x14205c2cd: add rsi, rdx
    rsi = t121;

    // 0x14205c2d0: sub rax, rdx
    rax = t122;

    // 0x14205c2d3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6871;

    // 0x14205c2d7: or rcx, qword ptr [rbp - 0x50]
    rcx = v6745;

    // 0x14205c2db: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7279;

    // 0x14205c2df: mov r13, qword ptr [rbp - 0x18]
    r13 = v6401;

    // 0x14205c2e3: or rdi, r13
    rdi = v7675;

    // 0x14205c2e6: or rdi, rcx
    rdi = v7677;

    // 0x14205c2e9: or rdi, r10
    rdi = v7684;

    // 0x14205c2ec: mov rdx, r10
    rdx = v7443;

    // 0x14205c2f6: imul rax, rdi
    rax = t123;

    // 0x14205c2fa: mov r14, rdi
    r14 = v7691;

    // 0x14205c301: add rax, rsi
    rax = t124;

    // 0x14205c30e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3200;

    // 0x14205c315: mov rdi, r10
    rdi = v7738;

    // 0x14205c318: and rdi, rsi
    rdi = t125;

    // 0x14205c31b: add rdi, rdi
    rdi = t126;

    // 0x14205c31e: add rsi, r10
    rsi = t127;

    // 0x14205c321: mov r9, rsi
    r9 = v7757;

    // 0x14205c324: sub rsi, rdi
    rsi = t128;

    // 0x14205c331: mov rdi, r10
    rdi = v7738;

    // 0x14205c334: and rdi, r12
    rdi = t129;

    // 0x14205c337: and r9, r12
    r9 = t130;

    // 0x14205c33a: mov r8, r10
    r8 = v7738;

    // 0x14205c33d: shr r8, 0x2a
    r8 = t131;

    // 0x14205c341: mov r15, r10
    r15 = v7738;

    // 0x14205c344: shr r15, 0x29
    r15 = t132;

    // 0x14205c348: and r15d, 0x2b1d42
    r15 = t133;

    // 0x14205c34f: and rsi, r12
    rsi = t134;

    // 0x14205c358: seta r12b
    r12 = t135;

    // 0x14205c35c: or r12d, r15d
    r12 = t136;

    // 0x14205c362: adc r8d, 0
    r8 = t137;

    // 0x14205c366: sub r8d, r12d
    r8 = t138;

    // 0x14205c369: add r8d, 0x158ea1
    r8 = t139;

    // 0x14205c370: shl r8, 0x2a
    r8 = t140;

    // 0x14205c374: or r8, rsi
    r8 = t141;

    // 0x14205c377: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3161;

    // 0x14205c37e: sub rdi, r8
    rdi = t142;

    // 0x14205c381: mov r15, rbx
    r15 = v7606;

    // 0x14205c384: mov rsi, rbx
    rsi = v7606;

    // 0x14205c38b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3254;

    // 0x14205c392: sub r9, r8
    r9 = t143;

    // 0x14205c395: sub r9, rsi
    r9 = v7920;

    // 0x14205c398: sub rdi, rsi
    rdi = v7902;

    // 0x14205c39b: add rsi, r8
    rsi = v7893;

    // 0x14205c39e: mov r12, r11
    r12 = v7642;

    // 0x14205c3a1: imul r9, r11
    r9 = v7928;

    // 0x14205c3a5: add rsi, r9
    rsi = t144;

    // 0x14205c3a8: sub rdi, r9
    rdi = t145;

    // 0x14205c3ab: imul rdi, r14
    rdi = t146;

    // 0x14205c3af: add rdi, rsi
    rdi = t147;

    // 0x14205c3b2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3215;

    // 0x14205c3b9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3174;

    // 0x14205c3c0: sub rsi, r9
    rsi = t148;

    // 0x14205c3c7: mov r14, qword ptr [rbp - 0x158]
    r14 = v3516;

    // 0x14205c3d1: add r9, rsi
    r9 = v7988;

    // 0x14205c3d4: sub r14, rsi
    r14 = v8004;

    // 0x14205c3d7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7279;

    // 0x14205c3db: or rbx, rdx
    rbx = v7698;

    // 0x14205c3e2: add r14, r9
    r14 = v8012;

    // 0x14205c3e5: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3187;

    // 0x14205c3ec: sub r11, r8
    r11 = t149;

    // 0x14205c3ef: mov rsi, r12
    rsi = v7952;

    // 0x14205c3f2: or rsi, r15
    rsi = v8059;

    // 0x14205c3f5: or rsi, r13
    rsi = t150;

    // 0x14205c3f8: or rsi, rcx
    rsi = v8068;

    // 0x14205c3fb: imul r11, rsi
    r11 = t151;

    // 0x14205c3ff: mov r9, qword ptr [rbp - 0x100]
    r9 = v3663;

    // 0x14205c406: sub r9, r8
    r9 = t152;

    // 0x14205c409: add r8, r11
    r8 = t153;

    // 0x14205c40c: sub r9, r11
    r9 = t154;

    // 0x14205c413: add r9, r8
    r9 = v8096;

    // 0x14205c416: mov r8, qword ptr [rbp - 0x128]
    r8 = v3306;

    // 0x14205c41d: sub r8, r10
    r8 = t155;

    // 0x14205c424: mov r11, qword ptr [rbp - 0x160]
    r11 = v3503;

    // 0x14205c42b: sub r11, r10
    r11 = t156;

    // 0x14205c42e: sub r11, r8
    r11 = v8140;

    // 0x14205c435: add r11, r8
    r11 = v8134;

    // 0x14205c438: add r11, r10
    r11 = v7738;

    // 0x14205c43b: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6847;

    // 0x14205c442: or rdx, qword ptr [rbp - 0x70]
    rdx = t157;

    // 0x14205c46c: or rdx, qword ptr [rbp - 0x78]
    rdx = t158;

    // 0x14205c470: mov r10, qword ptr [rbp - 0x168]
    r10 = v2850;

    // 0x14205c477: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7577;

    // 0x14205c495: setne al
    rax = t159;

    // 0x14205c4a9: or al, r12b
    rax = t160;

    // 0x14205c4ac: and al, r15b
    rax = t161;

    // 0x14205c4af: movzx eax, al
    rax = t162;

    // 0x14205c4b2: or rax, rbx
    rax = v8328;

    // 0x14205c4b5: imul r8, rax
    r8 = t163;

    // 0x14205c4b9: add rdi, r8
    rdi = t164;

    // 0x14205c4c3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3531;

    // 0x14205c4ca: mov rdi, r14
    rdi = v8360;

    // 0x14205c4cd: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3280;

    // 0x14205c4d4: or rdi, r11
    rdi = t165;

    // 0x14205c4d7: lea r8, [r14 + r11]
    r8 = t166;

    // 0x14205c4db: mov r9, r8
    r9 = v8373;

    // 0x14205c4de: sub r8, rdi
    r8 = t167;

    // 0x14205c4e1: mov rdi, r14
    rdi = v8360;

    // 0x14205c4f1: and r9, rdx
    r9 = t168;

    // 0x14205c4f4: mov r15, r11
    r15 = v8364;

    // 0x14205c4f7: shr r15, 0x2a
    r15 = t169;

    // 0x14205c4fb: mov r12, r14
    r12 = v8360;

    // 0x14205c505: or r13d, r15d
    r13 = t170;

    // 0x14205c50b: adc r12d, r15d
    r12 = t171;

    // 0x14205c50e: and r8, rdx
    r8 = t172;

    // 0x14205c514: sbb r12d, r13d
    r12 = t173;

    // 0x14205c517: shl r12, 0x2a
    r12 = t174;

    // 0x14205c51b: or r12, r8
    r12 = t175;

    // 0x14205c51e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3215;

    // 0x14205c525: sub r8, r12
    r8 = t176;

    // 0x14205c528: mov rdi, r8
    rdi = v8488;

    // 0x14205c52b: mov r9, r8
    r9 = v8488;

    // 0x14205c52e: mov r13, qword ptr [rbp - 0x10]
    r13 = v6015;

    // 0x14205c536: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4542;

    // 0x14205c53d: sub r15, r12
    r15 = t177;

    // 0x14205c540: lea r8, [rdi + r12]
    r8 = v8479;

    // 0x14205c544: sub r15, rdi
    r15 = v8508;

    // 0x14205c547: sub r9, rdi
    r9 = v8498;

    // 0x14205c54a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6202;

    // 0x14205c54e: imul r15, rdx
    r15 = v8518;

    // 0x14205c552: add r8, r15
    r8 = t178;

    // 0x14205c555: sub r9, r15
    r9 = t179;

    // 0x14205c558: mov r12, qword ptr [rbp - 0x68]
    r12 = v7691;

    // 0x14205c55c: imul r9, r12
    r9 = t180;

    // 0x14205c560: add r9, r8
    r9 = t181;

    // 0x14205c579: or rdi, qword ptr [rbp - 0x18]
    rdi = v6401;

    // 0x14205c587: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3228;

    // 0x14205c592: mov r15, qword ptr [rbp - 0x150]
    r15 = v5343;

    // 0x14205c59c: imul r9, rdi
    r9 = t182;

    // 0x14205c5a0: add r9, r15
    r9 = t183;

    // 0x14205c5a3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5393;

    // 0x14205c5aa: sub rdi, r9
    rdi = t184;

    // 0x14205c5b7: add rdi, r15
    rdi = t185;

    // 0x14205c5be: sub r8, r9
    r8 = t186;

    // 0x14205c5c1: add r9, rdi
    r9 = v8628;

    // 0x14205c5c4: sub r8, rdi
    r8 = v8660;

    // 0x14205c5cb: add r8, r9
    r8 = v8668;

    // 0x14205c5d5: mov r8, qword ptr [rbp - 0x178]
    r8 = v3319;

    // 0x14205c5dc: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3241;

    // 0x14205c5e3: sub rdi, r8
    rdi = t187;

    // 0x14205c5e6: imul rdi, rsi
    rdi = t188;

    // 0x14205c5ed: sub r14, rdi
    r14 = t189;

    // 0x14205c5f0: add rdi, r8
    rdi = t190;

    // 0x14205c5f7: add r14, rdi
    r14 = v8739;

    // 0x14205c601: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3148;

    // 0x14205c608: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3254;

    // 0x14205c60f: sub rdi, rsi
    rdi = t191;

    // 0x14205c612: imul rdi, rax
    rdi = t192;

    // 0x14205c616: add rdi, rsi
    rdi = t193;

    // 0x14205c620: mov eax, dword ptr [rbp - 0x118]
    rax = t194;

    // 0x14205c626: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3267;

    // 0x14205c62d: sub rax, rsi
    rax = t195;

    // 0x14205c634: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3477;

    // 0x14205c63b: sub rdi, rsi
    rdi = t196;

    // 0x14205c63e: add rsi, rax
    rsi = v8808;

    // 0x14205c641: sub rdi, rax
    rdi = v8824;

    // 0x14205c648: add rdi, rsi
    rdi = v8832;

    // 0x14205c65c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2818;

    // 0x14205c663: sub rax, r11
    rax = t197;

    // 0x14205c670: add rsi, rax
    rsi = t198;

    // 0x14205c677: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3464;

    // 0x14205c67e: sub rdi, r11
    rdi = t199;

    // 0x14205c681: sub rdi, rsi
    rdi = v8906;

    // 0x14205c688: add rdi, rsi
    rdi = v8900;

    // 0x14205c68b: add rdi, r11
    rdi = v8364;

    // 0x14205c695: mov r14, qword ptr [rbp - 0x90]
    r14 = v5917;

    // 0x14205c69c: mov rax, r14
    rax = v8953;

    // 0x14205c69f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3293;

    // 0x14205c6a6: sub rax, rsi
    rax = t200;

    // 0x14205c6ad: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3490;

    // 0x14205c6b4: sub rdi, rsi
    rdi = t201;

    // 0x14205c6b7: add rsi, rax
    rsi = v8957;

    // 0x14205c6ba: sub rdi, rax
    rdi = v8973;

    // 0x14205c6c1: add rdi, rsi
    rdi = v8981;

    // 0x14205c6cb: mov r9, qword ptr [rbp - 0x128]
    r9 = v3306;

    // 0x14205c6d2: mov r11, qword ptr [rbp - 0x100]
    r11 = v3663;

    // 0x14205c6d9: sub r9, r11
    r9 = t202;

    // 0x14205c6dc: mov rax, r13
    rax = v8500;

    // 0x14205c6f3: sub rsi, rax
    rsi = v9047;

    // 0x14205c703: lea rsi, [rax + r11]
    rsi = v9022;

    // 0x14205c707: sub r9, rax
    r9 = v9024;

    // 0x14205c70a: imul rdi, rdx
    rdi = v9065;

    // 0x14205c70e: mov r13, rdx
    r13 = v8534;

    // 0x14205c714: mov rax, r9
    rax = v9075;

    // 0x14205c717: sub rax, rdi
    rax = t203;

    // 0x14205c71a: imul rax, r12
    rax = t204;

    // 0x14205c71e: add rax, rsi
    rax = t205;

    // 0x14205c749: mov rcx, r14
    rcx = v8953;

    // 0x14205c74c: sub rcx, r8
    rcx = t206;

    // 0x14205c74f: sub rcx, rdx
    rcx = v9163;

    // 0x14205c756: add rcx, rdx
    rcx = v9157;

    // 0x14205c759: add rcx, r8
    rcx = v8707;

    // 0x14205c76d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5756;

    // 0x14205c777: mov r8, qword ptr [rbp - 0x50]
    r8 = v6745;

    // 0x14205c77f: add rax, rcx
    rax = v9212;

    // 0x14205c782: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6947;

    // 0x14205c789: sub rdx, rax
    rdx = t207;

    // 0x14205c796: add rcx, rdx
    rcx = t208;

    // 0x14205c7a6: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3213;

    // 0x14205c7b3: mov r9, qword ptr [rbp - 0x48]
    r9 = v6871;

    // 0x14205c7bb: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3135;

    // 0x14205c7c6: add rdi, rcx
    rdi = v9289;

    // 0x14205c7dc: add rax, rcx
    rax = v9319;

    // 0x14205c7f0: add rcx, rdi
    rcx = v9337;

    // 0x14205c81d: add rcx, rax
    rcx = v9384;

    // 0x14205c82a: mov rax, qword ptr [rbp - 0x10]
    rax = v6015;

    // 0x14205c843: add rcx, rdx
    rcx = v9419;

    // 0x14205c846: imul rcx, r13
    rcx = v9421;

    // 0x14205c85a: imul rsi, qword ptr [rbp - 0x18]
    rsi = t209;

    // 0x14205c85f: sub rdx, rsi
    rdx = t210;

    // 0x14205c86c: add rdi, rdx
    rdi = t211;

    // 0x14205c881: sub rdx, rdi
    rdx = v9455;

    // 0x14205c884: add r8, rdx
    r8 = t212;

    // 0x14205c88b: sub rdx, r8
    rdx = v9483;

    // 0x14205c898: add r9, rdx
    r9 = t213;

    // 0x14205c89f: add rax, r11
    rax = v9265;

    // 0x14205c8a5: add rax, rsi
    rax = t214;

    // 0x14205c8a8: add rax, rdi
    rax = v9541;

    // 0x14205c8ab: add rax, r8
    rax = v9549;

    // 0x14205c8ae: add rax, r9
    rax = v9557;

    // 0x14205c8bb: add rcx, rax
    rcx = t215;

    // 0x14205c8be: add rcx, qword ptr [rbp - 0x20]
    rcx = t216;

    // 0x14205c8c2: mov r12, r10
    r12 = v8222;

    // 0x14205c8cc: pop rbp
    rbp = v2057;

    // 0x1403b3e59: mov rsp, r12
    rsp = v9591;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7728;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7978;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8041;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8116;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8168;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8562;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8688;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8751;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8786;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8852;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8934;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9001;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9111;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b3e69: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x140464a53: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401235ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401235dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401235f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14205b29f: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14205b2b2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14205b2cb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb80d17d26481b0fc;

    // 0x14205b3a7: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x14205b3da: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x4e9f3d6eb1a0f51d;

    // 0x14205b3dd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14205b3ee: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x4e9f3d6eb1a0f51e;

    // 0x14205b3f8: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3109;

    // 0x14205b3fc: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2850;

    // 0x14205b406: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xe1;
    *(uint8_t*)0x7fff001fed06 = 0x86;
    *(uint8_t*)0x7fff001fed05 = 0xaf;
    *(uint8_t*)0x7fff001fed04 = 0x40;
    *(uint8_t*)0x7fff001fed03 = 0x38;
    *(uint8_t*)0x7fff001fed02 = 0x64;
    *(uint8_t*)0x7fff001fed01 = 0x76;
    *(uint64_t*)0x7fff001fed00 = v3135;

    // 0x14205b411: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t301;
    *(uint8_t*)0x7fff001fed2e = t302;
    *(uint8_t*)0x7fff001fed2d = t303;
    *(uint8_t*)0x7fff001fed2c = t304;
    *(uint8_t*)0x7fff001fed2b = t305;
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed29 = t307;
    *(uint64_t*)0x7fff001fed28 = v3148;

    // 0x14205b41c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t308;
    *(uint8_t*)0x7fff001fed1e = t309;
    *(uint8_t*)0x7fff001fed1d = t310;
    *(uint8_t*)0x7fff001fed1c = t311;
    *(uint8_t*)0x7fff001fed1b = t312;
    *(uint8_t*)0x7fff001fed1a = t313;
    *(uint8_t*)0x7fff001fed19 = t314;
    *(uint64_t*)0x7fff001fed18 = v3161;

    // 0x14205b427: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3174;

    // 0x14205b432: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t315;
    *(uint8_t*)0x7fff001fed8e = t316;
    *(uint8_t*)0x7fff001fed8d = t317;
    *(uint8_t*)0x7fff001fed8c = t318;
    *(uint8_t*)0x7fff001fed8b = t319;
    *(uint8_t*)0x7fff001fed8a = t320;
    *(uint8_t*)0x7fff001fed89 = t321;
    *(uint64_t*)0x7fff001fed88 = v3187;

    // 0x14205b440: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t322;
    *(uint8_t*)0x7fff001fed4e = t323;
    *(uint8_t*)0x7fff001fed4d = t324;
    *(uint8_t*)0x7fff001fed4c = t325;
    *(uint8_t*)0x7fff001fed4b = t326;
    *(uint8_t*)0x7fff001fed4a = t327;
    *(uint8_t*)0x7fff001fed49 = t328;
    *(uint64_t*)0x7fff001fed48 = v3200;

    // 0x14205b455: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v3215;

    // 0x14205b463: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3228;

    // 0x14205b471: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v3241;

    // 0x14205b47f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t343;
    *(uint8_t*)0x7fff001fed76 = t344;
    *(uint8_t*)0x7fff001fed75 = t345;
    *(uint8_t*)0x7fff001fed74 = t346;
    *(uint8_t*)0x7fff001fed73 = t347;
    *(uint8_t*)0x7fff001fed72 = t348;
    *(uint8_t*)0x7fff001fed71 = t349;
    *(uint64_t*)0x7fff001fed70 = v3254;

    // 0x14205b48d: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t350;
    *(uint8_t*)0x7fff001fed26 = t351;
    *(uint8_t*)0x7fff001fed25 = t352;
    *(uint8_t*)0x7fff001fed24 = t353;
    *(uint8_t*)0x7fff001fed23 = t354;
    *(uint8_t*)0x7fff001fed22 = t355;
    *(uint8_t*)0x7fff001fed21 = t356;
    *(uint64_t*)0x7fff001fed20 = v3267;

    // 0x14205b49b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t357;
    *(uint8_t*)0x7fff001fed3e = t358;
    *(uint8_t*)0x7fff001fed3d = t359;
    *(uint8_t*)0x7fff001fed3c = t360;
    *(uint8_t*)0x7fff001fed3b = t361;
    *(uint8_t*)0x7fff001fed3a = t362;
    *(uint8_t*)0x7fff001fed39 = t363;
    *(uint64_t*)0x7fff001fed38 = v3280;

    // 0x14205b4a9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t364;
    *(uint8_t*)0x7fff001fed16 = t365;
    *(uint8_t*)0x7fff001fed15 = t366;
    *(uint8_t*)0x7fff001fed14 = t367;
    *(uint8_t*)0x7fff001fed13 = t368;
    *(uint8_t*)0x7fff001fed12 = t369;
    *(uint8_t*)0x7fff001fed11 = t370;
    *(uint64_t*)0x7fff001fed10 = v3293;

    // 0x14205b4b7: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t371;
    *(uint8_t*)0x7fff001fed0e = t372;
    *(uint8_t*)0x7fff001fed0d = t373;
    *(uint8_t*)0x7fff001fed0c = t374;
    *(uint8_t*)0x7fff001fed0b = t375;
    *(uint8_t*)0x7fff001fed0a = t376;
    *(uint8_t*)0x7fff001fed09 = t377;
    *(uint64_t*)0x7fff001fed08 = v3306;

    // 0x14205b4c5: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x8;
    *(uint8_t*)0x7fff001fecbe = 0x34;
    *(uint8_t*)0x7fff001fecbd = 0xd;
    *(uint8_t*)0x7fff001fecbc = 0xbe;
    *(uint8_t*)0x7fff001fecbb = 0x72;
    *(uint8_t*)0x7fff001fecba = 0xeb;
    *(uint8_t*)0x7fff001fecb9 = 0xc7;
    *(uint64_t*)0x7fff001fecb8 = v3319;

    // 0x14205b4d0: mov qword ptr [rdx + rdi], r8
    *(uint64_t*)0x7fff001fedd0 = v2891;

    // 0x14205b534: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x9a;
    *(uint8_t*)0x7fff001fecb6 = 0x6c;
    *(uint8_t*)0x7fff001fecb5 = 0xc5;
    *(uint8_t*)0x7fff001fecb4 = 0xad;
    *(uint8_t*)0x7fff001fecb3 = 0x4b;
    *(uint8_t*)0x7fff001fecb2 = 0xc1;
    *(uint8_t*)0x7fff001fecb1 = 0x18;
    *(uint64_t*)0x7fff001fecb0 = v3464;

    // 0x14205b540: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x9a;
    *(uint8_t*)0x7fff001fecc6 = 0x6c;
    *(uint8_t*)0x7fff001fecc5 = 0xc5;
    *(uint8_t*)0x7fff001fecc4 = 0xad;
    *(uint8_t*)0x7fff001fecc3 = 0x4b;
    *(uint8_t*)0x7fff001fecc2 = 0xc1;
    *(uint8_t*)0x7fff001fecc1 = 0x18;
    *(uint64_t*)0x7fff001fecc0 = v3477;

    // 0x14205b54b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x9a;
    *(uint8_t*)0x7fff001fecae = 0x6c;
    *(uint8_t*)0x7fff001fecad = 0xc5;
    *(uint8_t*)0x7fff001fecac = 0xad;
    *(uint8_t*)0x7fff001fecab = 0x4b;
    *(uint8_t*)0x7fff001fecaa = 0xc1;
    *(uint8_t*)0x7fff001feca9 = 0x18;
    *(uint64_t*)0x7fff001feca8 = v3490;

    // 0x14205b556: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x9a;
    *(uint8_t*)0x7fff001fecd6 = 0x6c;
    *(uint8_t*)0x7fff001fecd5 = 0xc5;
    *(uint8_t*)0x7fff001fecd4 = 0xad;
    *(uint8_t*)0x7fff001fecd3 = 0x4b;
    *(uint8_t*)0x7fff001fecd2 = 0xc1;
    *(uint8_t*)0x7fff001fecd1 = 0x18;
    *(uint64_t*)0x7fff001fecd0 = v3503;

    // 0x14205b561: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x9a;
    *(uint8_t*)0x7fff001fecde = 0x6c;
    *(uint8_t*)0x7fff001fecdd = 0xc5;
    *(uint8_t*)0x7fff001fecdc = 0xad;
    *(uint8_t*)0x7fff001fecdb = 0x4b;
    *(uint8_t*)0x7fff001fecda = 0xc1;
    *(uint8_t*)0x7fff001fecd9 = 0x18;
    *(uint64_t*)0x7fff001fecd8 = v3516;

    // 0x14205b576: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x9a;
    *(uint8_t*)0x7fff001fed66 = 0x6c;
    *(uint8_t*)0x7fff001fed65 = 0xc5;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0x4b;
    *(uint8_t*)0x7fff001fed62 = 0xc1;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v3531;

    // 0x14205b5c8: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3213;

    // 0x14205b5ea: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x9a;
    *(uint8_t*)0x7fff001fed36 = 0x6c;
    *(uint8_t*)0x7fff001fed35 = 0xc5;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0x4b;
    *(uint8_t*)0x7fff001fed32 = 0xc1;
    *(uint8_t*)0x7fff001fed31 = 0x18;
    *(uint64_t*)0x7fff001fed30 = v3663;

    // 0x14205b62a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5fe61f9eaac1f8a;

    // 0x14205b63e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5fe61f9eaac1f89;

    // 0x14205b644: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14205b668: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fedd7 = t378;
    *(uint8_t*)0x7fff001fedd6 = t379;
    *(uint8_t*)0x7fff001fedd5 = t380;
    *(uint8_t*)0x7fff001fedd4 = t381;
    *(uint8_t*)0x7fff001fedd3 = t382;
    *(uint8_t*)0x7fff001fedd2 = t383;
    *(uint8_t*)0x7fff001fedd1 = t384;
    *(uint64_t*)0x7fff001fedd0 = v3787;

    // 0x14205b6a7: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v3851;

    // 0x14205b6e6: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fedd7 = t392;
    *(uint8_t*)0x7fff001fedd6 = t393;
    *(uint8_t*)0x7fff001fedd5 = t394;
    *(uint8_t*)0x7fff001fedd4 = t395;
    *(uint8_t*)0x7fff001fedd3 = t396;
    *(uint8_t*)0x7fff001fedd2 = t397;
    *(uint8_t*)0x7fff001fedd1 = t398;
    *(uint64_t*)0x7fff001fedd0 = v3915;

    // 0x14205b725: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fedd0 = v3979;

    // 0x14205b77d: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4082;

    // 0x14205b7ae: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4142;

    // 0x14205b838: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4298;

    // 0x14205b860: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4348;

    // 0x14205b884: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4394;

    // 0x14205b8b9: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4448;

    // 0x14205b911: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4542;

    // 0x14205b932: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x98;
    *(uint8_t*)0x7fff001fee0e = 0xce;
    *(uint8_t*)0x7fff001fee0d = 0x5;
    *(uint8_t*)0x7fff001fee0c = 0xae;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x74;
    *(uint8_t*)0x7fff001fee09 = 0x8a;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14205b9fa: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4808;

    // 0x14205ba08: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4835;

    // 0x14205ba14: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4852;

    // 0x14205ba20: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4869;

    // 0x14205ba2b: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4896;

    // 0x14205ba39: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4669;

    // 0x14205ba44: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v4928;

    // 0x14205ba6d: mov qword ptr [rax + rbx], rdx
    *(uint8_t*)0x7fff001fedd7 = t399;
    *(uint8_t*)0x7fff001fedd6 = t400;
    *(uint8_t*)0x7fff001fedd5 = t401;
    *(uint8_t*)0x7fff001fedd4 = t402;
    *(uint8_t*)0x7fff001fedd3 = t403;
    *(uint8_t*)0x7fff001fedd2 = t404;
    *(uint8_t*)0x7fff001fedd1 = t405;
    *(uint64_t*)0x7fff001fedd0 = v4974;

    // 0x14205bac0: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205bac7: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x4db7f7;

    // 0x14205bae7: mov qword ptr [rdx + r11], rbx
    *(uint8_t*)0x7fff001fedd7 = t406;
    *(uint8_t*)0x7fff001fedd6 = t407;
    *(uint8_t*)0x7fff001fedd5 = t408;
    *(uint8_t*)0x7fff001fedd4 = t409;
    *(uint8_t*)0x7fff001fedd3 = t410;
    *(uint8_t*)0x7fff001fedd2 = t411;
    *(uint8_t*)0x7fff001fedd1 = t412;
    *(uint64_t*)0x7fff001fedd0 = v5125;

    // 0x14205bb1a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205bb25: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205bb33: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x1cf25d;

    // 0x14205bb58: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x92;
    *(uint8_t*)0x7fff001fece6 = 0x3a;
    *(uint8_t*)0x7fff001fece5 = 0xce;
    *(uint8_t*)0x7fff001fece4 = 0x79;
    *(uint8_t*)0x7fff001fece3 = 0x2e;
    *(uint8_t*)0x7fff001fece2 = 0xcd;
    *(uint8_t*)0x7fff001fece1 = 0xb7;
    *(uint64_t*)0x7fff001fece0 = v5343;

    // 0x14205bb86: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x12;
    *(uint8_t*)0x7fff001fed7c = 0xb1;
    *(uint8_t*)0x7fff001fed7b = 0xe3;
    *(uint8_t*)0x7fff001fed7a = 0x87;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v5393;

    // 0x14205bbb7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5460;

    // 0x14205bcb2: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xa7;
    *(uint8_t*)0x7fff001fed9e = 0x6a;
    *(uint8_t*)0x7fff001fed9d = 0x6d;
    *(uint8_t*)0x7fff001fed9c = 0x58;
    *(uint8_t*)0x7fff001fed9b = 0xe2;
    *(uint8_t*)0x7fff001fed9a = 0xb4;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v5756;

    // 0x14205bd0c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fedd7 = t413;
    *(uint8_t*)0x7fff001fedd6 = t414;
    *(uint8_t*)0x7fff001fedd5 = t415;
    *(uint8_t*)0x7fff001fedd4 = t416;
    *(uint8_t*)0x7fff001fedd3 = t417;
    *(uint8_t*)0x7fff001fedd2 = t418;
    *(uint8_t*)0x7fff001fedd1 = t419;
    *(uint64_t*)0x7fff001fedd0 = v5846;

    // 0x14205bd1f: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v5861;

    // 0x14205bd39: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbb81e385503da04e;

    // 0x14205bd48: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t420;
    *(uint8_t*)0x7fff001feda6 = t421;
    *(uint8_t*)0x7fff001feda5 = t422;
    *(uint8_t*)0x7fff001feda4 = t423;
    *(uint8_t*)0x7fff001feda3 = t424;
    *(uint8_t*)0x7fff001feda2 = t425;
    *(uint8_t*)0x7fff001feda1 = t426;
    *(uint64_t*)0x7fff001feda0 = v5917;

    // 0x14205bd8b: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x14205bd9f: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v6002;

    // 0x14205bda9: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6015;

    // 0x14205bdd8: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14205be1b: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x14205be47: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6202;

    // 0x14205be89: mov ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14205be9c: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v6292;

    // 0x14205beb8: cmp r14, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14205bee5: mov ecx, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14205beea: movzx eax, al
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x14205beed: and ebx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x14205beef: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t436;
    *(uint8_t*)0x7fff001fee1e = t437;
    *(uint8_t*)0x7fff001fee1d = t438;
    *(uint8_t*)0x7fff001fee1c = t439;
    *(uint8_t*)0x7fff001fee1b = t440;
    *(uint8_t*)0x7fff001fee1a = t441;
    *(uint8_t*)0x7fff001fee19 = t442;
    *(uint64_t*)0x7fff001fee18 = v6401;

    // 0x14205bf48: mov ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x14205bf76: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x14205bfaf: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x14205bfc4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t446;
    *(uint8_t*)0x7fff001fedc6 = t447;
    *(uint8_t*)0x7fff001fedc5 = t448;
    *(uint8_t*)0x7fff001fedc4 = t449;
    *(uint8_t*)0x7fff001fedc3 = t450;
    *(uint8_t*)0x7fff001fedc2 = t451;
    *(uint8_t*)0x7fff001fedc1 = t452;
    *(uint64_t*)0x7fff001fedc0 = v6664;

    // 0x14205bfdf: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t453;
    *(uint8_t*)0x7fff001fedbe = t454;
    *(uint8_t*)0x7fff001fedbd = t455;
    *(uint8_t*)0x7fff001fedbc = t456;
    *(uint8_t*)0x7fff001fedbb = t457;
    *(uint8_t*)0x7fff001fedba = t458;
    *(uint8_t*)0x7fff001fedb9 = t459;
    *(uint64_t*)0x7fff001fedb8 = v6704;

    // 0x14205bfff: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6745;

    // 0x14205c038: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14205c054: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t461;
    *(uint8_t*)0x7fff001fecee = t462;
    *(uint8_t*)0x7fff001feced = t463;
    *(uint8_t*)0x7fff001fecec = t464;
    *(uint8_t*)0x7fff001feceb = t465;
    *(uint8_t*)0x7fff001fecea = t466;
    *(uint8_t*)0x7fff001fece9 = t467;
    *(uint64_t*)0x7fff001fece8 = v6847;

    // 0x14205c06b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6871;

    // 0x14205c092: mov ecx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x14205c0a1: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t469;
    *(uint8_t*)0x7fff001fedae = t470;
    *(uint8_t*)0x7fff001fedad = t471;
    *(uint8_t*)0x7fff001fedac = t472;
    *(uint8_t*)0x7fff001fedab = t473;
    *(uint8_t*)0x7fff001fedaa = t474;
    *(uint8_t*)0x7fff001feda9 = t475;
    *(uint64_t*)0x7fff001feda8 = v6947;

    // 0x14205c0ae: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t476;
    *(uint8_t*)0x7fff001fecfe = t477;
    *(uint8_t*)0x7fff001fecfd = t478;
    *(uint8_t*)0x7fff001fecfc = t479;
    *(uint8_t*)0x7fff001fecfb = t480;
    *(uint8_t*)0x7fff001fecfa = t481;
    *(uint8_t*)0x7fff001fecf9 = t482;
    *(uint64_t*)0x7fff001fecf8 = v6743;

    // 0x14205c0b8: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v6762;

    // 0x14205c1b3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7279;

    // 0x14205c206: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2636679647315e8d;

    // 0x14205c248: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x1b;
    *(uint8_t*)0x7fff001fedb6 = 0x3;
    *(uint8_t*)0x7fff001fedb5 = 0x1d;
    *(uint8_t*)0x7fff001fedb4 = 0x3;
    *(uint8_t*)0x7fff001fedb3 = 0x43;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0xd5;
    *(uint64_t*)0x7fff001fedb0 = v7461;

    // 0x14205c298: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t483;
    *(uint8_t*)0x7fff001fee16 = t484;
    *(uint8_t*)0x7fff001fee15 = t485;
    *(uint8_t*)0x7fff001fee14 = t486;
    *(uint8_t*)0x7fff001fee13 = t487;
    *(uint8_t*)0x7fff001fee12 = t488;
    *(uint8_t*)0x7fff001fee11 = t489;
    *(uint64_t*)0x7fff001fee10 = v7577;

    // 0x14205c2ef: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7443;

    // 0x14205c2fd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t440;
    *(uint8_t*)0x7fff001fedca = t441;
    *(uint8_t*)0x7fff001fedc9 = t442;
    *(uint64_t*)0x7fff001fedc8 = v7691;

    // 0x14205c348: and r15d, 0x2b1d42
    *(bytes<0>*)<sym> = t494;

    // 0x14205c355: cmp rsi, r9
    *(bytes<0>*)<sym> = t495;

    // 0x14205c35c: or r12d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x14205c35f: cmp r9, rdi
    *(bytes<0>*)<sym> = t497;

    // 0x14205c362: adc r8d, 0
    *(bytes<0>*)<sym> = t498;

    // 0x14205c366: sub r8d, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x14205c369: add r8d, 0x158ea1
    *(bytes<0>*)<sym> = t500;

    // 0x14205c47b: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v8224;

    // 0x14205c47e: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7728;

    // 0x14205c482: mov qword ptr [r10 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v7978;

    // 0x14205c486: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8041;

    // 0x14205c48a: mov qword ptr [r10 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t522;
    *(uint8_t*)0x7fff001fee96 = t523;
    *(uint8_t*)0x7fff001fee95 = t524;
    *(uint8_t*)0x7fff001fee94 = t525;
    *(uint8_t*)0x7fff001fee93 = t526;
    *(uint8_t*)0x7fff001fee92 = t527;
    *(uint8_t*)0x7fff001fee91 = t528;
    *(uint64_t*)0x7fff001fee90 = v8116;

    // 0x14205c48e: mov qword ptr [r10 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t529;
    *(uint8_t*)0x7fff001feece = t530;
    *(uint8_t*)0x7fff001feecd = t531;
    *(uint8_t*)0x7fff001feecc = t532;
    *(uint8_t*)0x7fff001feecb = t533;
    *(uint8_t*)0x7fff001feeca = t534;
    *(uint8_t*)0x7fff001feec9 = t535;
    *(uint64_t*)0x7fff001feec8 = v8168;

    // 0x14205c4af: movzx eax, al
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14205c4bc: mov qword ptr [r10 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t538;
    *(uint8_t*)0x7fff001feeee = t539;
    *(uint8_t*)0x7fff001feeed = t540;
    *(uint8_t*)0x7fff001feeec = t541;
    *(uint8_t*)0x7fff001feeeb = t542;
    *(uint8_t*)0x7fff001feeea = t543;
    *(uint8_t*)0x7fff001feee9 = t544;
    *(uint64_t*)0x7fff001feee8 = v8341;

    // 0x14205c505: or r13d, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x14205c508: cmp r9, rdi
    *(bytes<0>*)<sym> = t546;

    // 0x14205c50b: adc r12d, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x14205c511: cmp r9, r8
    *(bytes<0>*)<sym> = t548;

    // 0x14205c514: sbb r12d, r13d
    *(bytes<0>*)<sym> = t549;

    // 0x14205c563: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v8562;

    // 0x14205c5ce: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t557;
    *(uint8_t*)0x7fff001fef36 = t558;
    *(uint8_t*)0x7fff001fef35 = t559;
    *(uint8_t*)0x7fff001fef34 = t560;
    *(uint8_t*)0x7fff001fef33 = t561;
    *(uint8_t*)0x7fff001fef32 = t562;
    *(uint8_t*)0x7fff001fef31 = t563;
    *(uint64_t*)0x7fff001fef30 = v8688;

    // 0x14205c5fa: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v8751;

    // 0x14205c619: mov qword ptr [r10 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
    *(uint64_t*)0x7fff001fef40 = v8786;

    // 0x14205c620: mov eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t578;

    // 0x14205c64b: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t579;
    *(uint8_t*)0x7fff001fef66 = t580;
    *(uint8_t*)0x7fff001fef65 = t581;
    *(uint8_t*)0x7fff001fef64 = t582;
    *(uint8_t*)0x7fff001fef63 = t583;
    *(uint8_t*)0x7fff001fef62 = t584;
    *(uint8_t*)0x7fff001fef61 = t585;
    *(uint64_t*)0x7fff001fef60 = v8852;

    // 0x14205c68e: mov qword ptr [r10 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t586;
    *(uint8_t*)0x7fff001fef96 = t587;
    *(uint8_t*)0x7fff001fef95 = t588;
    *(uint8_t*)0x7fff001fef94 = t589;
    *(uint8_t*)0x7fff001fef93 = t590;
    *(uint8_t*)0x7fff001fef92 = t591;
    *(uint8_t*)0x7fff001fef91 = t592;
    *(uint64_t*)0x7fff001fef90 = v8934;

    // 0x14205c6c4: mov qword ptr [r10 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t593;
    *(uint8_t*)0x7fff001fef9e = t594;
    *(uint8_t*)0x7fff001fef9d = t595;
    *(uint8_t*)0x7fff001fef9c = t596;
    *(uint8_t*)0x7fff001fef9b = t597;
    *(uint8_t*)0x7fff001fef9a = t598;
    *(uint8_t*)0x7fff001fef99 = t599;
    *(uint64_t*)0x7fff001fef98 = v9001;

    // 0x14205c721: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v9111;

    // 0x14205c75c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8;
    *(uint8_t*)0x7fff001fefde = 0x34;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0xbe;
    *(uint8_t*)0x7fff001fefdb = 0x72;
    *(uint8_t*)0x7fff001fefda = 0xeb;
    *(uint8_t*)0x7fff001fefd9 = 0xc7;
    *(uint64_t*)0x7fff001fefd8 = v9191;

    // 0x14205c7f3: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xec;
    *(uint8_t*)0x7fff001fefe6 = 0xa6;
    *(uint8_t*)0x7fff001fefe5 = 0x9f;
    *(uint8_t*)0x7fff001fefe4 = 0x88;
    *(uint8_t*)0x7fff001fefe3 = 0xe3;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0x9a;
    *(uint64_t*)0x7fff001fefe0 = v9349;

    // 0x14205c832: mov qword ptr [r10 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x7d;
    *(uint64_t*)0x7fff001fefe8 = v9392;

    // 0x1403b3e5c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403b3e61;

    // 0x1403b3e69: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3e6d;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t607;
    *(uint8_t*)0x923ace792ecdb7f7 = t607;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t608;
    *(uint8_t*)0x923ace792ecdb7f7 = t608;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t609;
    *(uint8_t*)0x923ace792ecdb7f7 = t609;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t610;
    *(uint8_t*)0x923ace792ecdb7f7 = t610;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t611;
    *(uint8_t*)0x923ace792ecdb7f7 = t611;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t612;
    *(uint8_t*)0x923ace792ecdb7f7 = t612;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t613;
    *(uint8_t*)0x923ace792ecdb7f7 = t613;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t614;
    *(uint8_t*)0x923ace792ecdb7f7 = t614;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t615;
    *(uint8_t*)0x923ace792ecdb7f7 = t615;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t616;
    *(uint8_t*)0x923ace792ecdb7f7 = t616;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t617;
    *(uint8_t*)0x923ace792ecdb7f7 = t617;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t618;
    *(uint8_t*)0x923ace792ecdb7f7 = t618;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t619;
    *(uint8_t*)0x923ace792ecdb7f7 = t619;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t620;
    *(uint8_t*)0x923ace792ecdb7f7 = t620;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t621;
    *(uint8_t*)0x923ace792ecdb7f7 = t621;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t622;
    *(uint8_t*)0x923ace792ecdb7f7 = t622;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t623;
    *(uint8_t*)0x923ace792ecdb7f7 = t623;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t624;
    *(uint8_t*)0x923ace792ecdb7f7 = t624;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t625;
    *(uint8_t*)0x923ace792ecdb7f7 = t625;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t626;
    *(uint8_t*)0x923ace792ecdb7f7 = t626;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t627;
    *(uint8_t*)0x923ace792ecdb7f7 = t627;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t628;
    *(uint8_t*)0x923ace792ecdb7f7 = t628;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t629;
    *(uint8_t*)0x923ace792ecdb7f7 = t629;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t630;
    *(uint8_t*)0x923ace792ecdb7f7 = t630;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t631;
    *(uint8_t*)0x923ace792ecdb7f7 = t631;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t632;
    *(uint8_t*)0x923ace792ecdb7f7 = t632;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t633;
    *(uint8_t*)0x923ace792ecdb7f7 = t633;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t634;
    *(uint8_t*)0x923ace792ecdb7f7 = t634;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t635;
    *(uint8_t*)0x923ace792ecdb7f7 = t635;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t636;
    *(uint8_t*)0x923ace792ecdb7f7 = t636;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t637;
    *(uint8_t*)0x923ace792ecdb7f7 = t637;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t638;
    *(uint8_t*)0x923ace792ecdb7f7 = t638;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t639;
    *(uint8_t*)0x923ace792ecdb7f7 = t639;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t640;
    *(uint8_t*)0x923ace792ecdb7f7 = t640;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t641;
    *(uint8_t*)0x923ace792ecdb7f7 = t641;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t642;
    *(uint8_t*)0x923ace792ecdb7f7 = t642;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t643;
    *(uint8_t*)0x923ace792ecdb7f7 = t643;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t644;
    *(uint8_t*)0x923ace792ecdb7f7 = t644;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t645;
    *(uint8_t*)0x923ace792ecdb7f7 = t645;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t646;
    *(uint8_t*)0x923ace792ecdb7f7 = t646;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t647;
    *(uint8_t*)0x923ace792ecdb7f7 = t647;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t648;
    *(uint8_t*)0x923ace792ecdb7f7 = t648;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t649;
    *(uint8_t*)0x923ace792ecdb7f7 = t649;
```
