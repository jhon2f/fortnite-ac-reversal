# Devirtualized pseudocode — chain bdll_1803d5aff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5aff` |
| seed | `0xf220980e14115ced` |
| insns_emulated | `4000` |
| expected_insns | `986` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a580874c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1695 |
| raw mem_writes | 6069 |
| stmts after lifting | 3614 |
| constant-only writes before fold | 2127 |
| constant-only writes after fold  | 2127 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1492 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a580874e
```

## CSE common sub-expressions

```
    t1 = (v3741 - v3743)
    t2 = (v3734 + v3745)
    t3 = (v3761 + v3753)
    t4 = (v5845 ^ v5841)
    t5 = (v5847 * v5841)
    t6 = (v5858 >> 0x3c)
    t7 = (v5867 >> 0x20)
    t8 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
    t9 = (v5885 ^ v5883)
   t10 = (v5887 * v5883)
   t11 = (v5898 >> 0x3c)
   t12 = (v5907 >> 0x20)
   t13 = (v5909 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
   t14 = (v5876 ^ v5854)
   t15 = (v5923 * v5841)
   t16 = (v5916 ^ v5894)
   t17 = (v5934 * v5883)
   t18 = (v5930 ^ v5941)
   t19 = (v5952 ^ v5945)
   t20 = (v5963 ^ v5961)
   t21 = (v5965 * v5961)
   t22 = (v5976 >> 0x3c)
   t23 = (v5985 >> 0x20)
   t24 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
   t25 = (v5994 ^ v5972)
   t26 = (v6001 * v5961)
   t27 = (v6008 ^ v5941)
   t28 = (v6019 ^ v6012)
   t29 = (v6030 ^ v6028)
   t30 = (v6032 * v6028)
   t31 = (v6043 >> 0x3c)
   t32 = (v6052 >> 0x20)
   t33 = (v6054 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
   t34 = (v6021 | v5954)
   t35 = (v6061 ^ v6039)
   t36 = (v6075 * v6028)
   t37 = (v6082 ^ v5941)
   t38 = (v6093 ^ v6086)
   t39 = (v6095 | v6068)
   t40 = concat(0x0, ((v6175 == 1) ? 0x1 : 0x0))
   t41 = (v5843 ^ v6213)
   t42 = (v6215 * v6213)
   t43 = (v6226 >> 0x3c)
   t44 = (v6235 >> 0x20)
   t45 = (v6239 >> (zext<64>(extract<7:0>(v6228)) & 0x3f))
   t46 = (v6246 ^ v6237)
   t47 = (v6262 * v6213)
   t48 = (v6269 ^ v5941)
   t49 = (v6280 - v4953)
   t50 = (v6322 + v6314)
   t51 = zext<?>(v6403)
   t52 = zext<?>(v6406)
   t53 = zext<?>(v6414)
   t54 = zext<?>(v6417)
   t55 = (v6425 >> 0x19)
   t56 = zext<?>(v6436)
   t57 = zext<?>(v6439)
   t58 = zext<?>(v6455)
   t59 = zext<?>(v6471)
   t60 = (v6456 << 0x19)
   t61 = (v6418 | v6479)
   t62 = (v6427 >> 0x32)
   t63 = concat(extract<63:16>(v6493), (extract<15:0>(v6493) + zext<?>(v6502)))
   t64 = (v6516 & v6486)
   t65 = zext<?>(v6526)
   t66 = (v6527 << 0x32)
   t67 = (v6518 | v6529)
   t68 = (v6545 - v6536)
   t69 = (v6560 + v6552)
   t70 = (v6570 - v6536)
   t71 = (v6644 - v6536)
   t72 = (v6646 - v6640)
   t73 = (v6673 + v6536)
   t74 = (v6536 + v6640)
   t75 = (v6715 + v3338)
   t76 = (v6717 + v6711)
   t77 = zext<?>(v6929)
   t78 = zext<?>(v6932)
   t79 = (v6941 * v6933)
   t80 = zext<?>(v7107)
   t81 = zext<?>(v7110)
   t82 = zext<?>(v7125)
   t83 = zext<?>(v7128)
   t84 = zext<?>(v7137)
   t85 = zext<?>(v7170)
   t86 = concat(0x0, (extract<15:0>(v7170) + zext<?>(v7187)))
   t87 = zext<?>(v7201)
   t88 = zext<?>(v7209)
   t89 = (v7217 * v7210)
   t90 = (v6273 - v7265)
   t91 = (v7394 + v7386)
   t92 = (v7784 + v7812)
   t93 = (v7784 >> 0x23)
   t94 = (v7814 & v7823)
   t95 = zext<?>(v7840)
   t96 = (v7841 << 0x23)
   t97 = (v7849 | v7825)
   t98 = (v8178 - v7863)
   t99 = (v8371 ^ v8369)
  t100 = (v8373 * v8369)
  t101 = (v8384 >> 0x3c)
  t102 = (v8393 >> 0x20)
  t103 = (v8395 >> (zext<64>(extract<7:0>(v8386)) & 0x3f))
  t104 = (v8402 ^ v8380)
  t105 = (v8409 * v8369)
  t106 = (v8422 ^ v8420)
  t107 = (v8424 * v8420)
  t108 = (v8435 >> 0x3c)
  t109 = (v8444 >> 0x20)
  t110 = (v8446 >> (zext<64>(extract<7:0>(v8437)) & 0x3f))
  t111 = (v8453 ^ v8431)
  t112 = (v8460 * v8420)
  t113 = (v8467 ^ v8416)
  t114 = (v8478 ^ v8471)
  t115 = (v8489 ^ v8487)
  t116 = (v8491 * v8487)
  t117 = (v8502 >> 0x3c)
  t118 = (v8511 >> 0x20)
  t119 = (v8513 >> (zext<64>(extract<7:0>(v8504)) & 0x3f))
  t120 = (v8520 ^ v8498)
  t121 = (v8527 * v8487)
  t122 = (v8534 ^ v8416)
  t123 = (v8545 ^ v8538)
  t124 = (v8565 - v8190)
  t125 = (v8569 - v8273)
  t126 = (v8547 | v8480)
  t127 = concat(0x0, ((v8633 == 1) ? 0x1 : 0x0))
  t128 = (v8639 ^ v8637)
  t129 = (v8641 * v8637)
  t130 = (v8652 >> 0x3c)
  t131 = (v8661 >> 0x20)
  t132 = (v8663 >> (zext<64>(extract<7:0>(v8654)) & 0x3f))
  t133 = (v8670 ^ v8648)
  t134 = (v8677 * v8637)
  t135 = (v8684 ^ v8416)
  t136 = concat(0x0, ((v8703 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v8709)
  t138 = (v8745 * v8743)
  t139 = (v8758 + v2234)
  t140 = (v8172 ^ v8907)
  t141 = (v8909 * v8907)
  t142 = (v8920 >> 0x3c)
  t143 = (v8929 >> 0x20)
  t144 = (v8931 >> (zext<64>(extract<7:0>(v8922)) & 0x3f))
  t145 = (v8938 ^ v8916)
  t146 = (v8966 * v8907)
  t147 = (v8973 ^ v8416)
  t148 = (v9024 + v8977)
  t149 = (v9026 * v8717)
  t150 = (v9038 - v9034)
  t151 = (v9079 + v9034)
  t152 = (v9384 - v9083)
  t153 = (v9613 - v9083)
  t154 = (v9644 + v9623)
  t155 = (v9658 ^ v9656)
  t156 = (v9660 * v9656)
  t157 = (v9671 >> 0x3c)
  t158 = (v9680 >> 0x20)
  t159 = (v9682 >> (zext<64>(extract<7:0>(v9673)) & 0x3f))
  t160 = (v9698 ^ v9696)
  t161 = (v9700 * v9696)
  t162 = (v9711 >> 0x3c)
  t163 = (v9720 >> 0x20)
  t164 = (v9722 >> (zext<64>(extract<7:0>(v9713)) & 0x3f))
  t165 = (v9689 ^ v9667)
  t166 = (v9736 * v9656)
  t167 = (v9729 ^ v9707)
  t168 = (v9747 * v9696)
  t169 = (v9754 ^ v9743)
  t170 = (v9765 ^ v9758)
  t171 = (v9776 ^ v9774)
  t172 = (v9778 * v9774)
  t173 = (v9789 >> 0x3c)
  t174 = (v9798 >> 0x20)
  t175 = (v9800 >> (zext<64>(extract<7:0>(v9791)) & 0x3f))
  t176 = (v9807 ^ v9785)
  t177 = (v9814 * v9774)
  t178 = (v9821 ^ v9743)
  t179 = (v9832 ^ v9825)
  t180 = (v9868 - v9860)
  t181 = (v9834 | v9767)
  t182 = (v9904 + v9902)
  t183 = concat(0x0, ((v9900 == 1) ? 0x1 : 0x0))
  t184 = (v10060 ^ v10058)
  t185 = (v10062 * v10058)
  t186 = (v10073 >> 0x3c)
  t187 = (v10082 >> 0x20)
  t188 = (v10084 >> (zext<64>(extract<7:0>(v10075)) & 0x3f))
  t189 = (v10091 ^ v10069)
  t190 = (v10120 * v10058)
  t191 = (v10127 ^ v9743)
  t192 = concat(0x0, ((v10153 == 1) ? 0x1 : 0x0))
  t193 = (v9654 ^ v10159)
  t194 = (v10161 * v10159)
  t195 = (v10172 >> 0x3c)
  t196 = (v10181 >> 0x20)
  t197 = (v10183 >> (zext<64>(extract<7:0>(v10174)) & 0x3f))
  t198 = (v10190 ^ v10168)
  t199 = (v10206 * v10159)
  t200 = (v10213 ^ v9743)
  t201 = (v10217 - v9083)
  t202 = (v10256 + v10248)
  t203 = (v9860 + v9910)
  t204 = (v10282 + v10274)
  t205 = -(v10422)
  t206 = zext<?>(v10446)
  t207 = (v10449 | v10330)
  t208 = -(v10451)
  t209 = (v10447 + v10458)
  t210 = (v10466 + 0x1ff)
  t211 = (v10447 + v10330)
  t212 = concat(0x0, ((v10493 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v10509)
  t214 = (v10468 & v10413)
  t215 = (v10510 << 0x23)
  t216 = (v10532 + v10442)
  t217 = (v10518 - v10534)
  t218 = (v10542 + v10525)
  t219 = (v10566 - v10568)
  t220 = (v10602 + v10570)
  t221 = (v10564 - v10534)
  t222 = (v10631 - v10560)
  t223 = (v10442 + v10560)
  t224 = (v10560 + v10534)
  t225 = -(v10678)
  t226 = -(v10732)
  t227 = (v10752 - v10746)
  t228 = (v10732 + v10772)
  t229 = -(v10772)
  t230 = (v10570 - v10810)
  t231 = (v10810 + v10568)
  t232 = (v10810 + v10822)
  t233 = -(v10828)
  t234 = (v10844 - v10568)
  t235 = (v10865 + v10846)
  t236 = (v10822 + v10826)
  t237 = -(v10969)
  t238 = (v10985 >> 0x9)
  t239 = (v10979 + v10969)
  t240 = (v10996 - v10994)
  t241 = -(v10994)
  t242 = (v10994 + v11006)
  t243 = (v11012 - v11006)
  t244 = (v11006 + v10979)
  t245 = -(v11056)
  t246 = -(v11084)
  t247 = (v10987 - v11084)
  t248 = (v11098 - v11094)
  t249 = (v11114 + v11094)
  t250 = (v11084 + v11120)
  t251 = -(v11120)
  t252 = (v10969 - v11167)
  t253 = (v11187 + v11197)
  t254 = (v11311 - v11313)
  t255 = (v11323 + v11315)
  t256 = concat(extract<63:8>(v11076), 0x1)
  t257 = (v11485 + v11479)
  t258 = (v11512 * v11514)
  t259 = (v11520 + v11516)
  t260 = (v11623 + v8977)
  t261 = (v11625 * v11514)
  t262 = (v11637 - v11633)
  t263 = (v11647 + v11639)
  t264 = (v11671 - v11663)
  t265 = (v11663 + v9910)
  t266 = (v11689 + v11681)
  t267 = (v11516 - v11532)
  t268 = (v11732 + v11724)
  t269 = (v11754 + v11746)
  t270 = (v11778 + v11768)
  t271 = (v11800 + v11792)
  t272 = (v11532 + v8762)
  t273 = (v11854 + v11846)
  t274 = (v11856 + v10307)
  t275 = (v12076 * v12074)
  t276 = (v12082 >> 0x20)
  t277 = (v12091 >> 0x3c)
  t278 = zext<?>(v12102)
  t279 = (v12100 >> (zext<64>(extract<7:0>(v12093)) & 0x3f))
  t280 = (v12105 ^ v12078)
  t281 = (v12112 * v12074)
  t282 = (v12119 ^ v12072)
  t283 = (v12070 << 0x9)
  t284 = (v12130 | v11906)
  t285 = zext<?>(v12145)
  t286 = (v12084 >> (zext<64>(extract<7:0>(v12093)) & 0x3f))
  t287 = (v12078 ^ v12148)
  t288 = (v12155 * v12074)
  t289 = (v12162 ^ v12072)
  t290 = (v12173 * v12123)
  t291 = -(v12175)
  t292 = (v12191 * v12123)
  t293 = -(v12193)
  t294 = (v12209 * v12123)
  t295 = -(v12211)
  t296 = (v12227 * v12123)
  t297 = -(v12229)
  t298 = (v12245 * v12166)
  t299 = (v12251 ^ v12072)
  t300 = (v12253 ^ v12247)
  t301 = (v12267 * v12123)
  t302 = (v12273 - v12269)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2048)
  t325 = extract<55:48>(v2048)
  t326 = extract<47:40>(v2048)
  t327 = extract<39:32>(v2048)
  t328 = extract<31:24>(v2048)
  t329 = extract<23:16>(v2048)
  t330 = extract<15:8>(v2048)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2054)
  t346 = extract<55:48>(v2054)
  t347 = extract<47:40>(v2054)
  t348 = extract<39:32>(v2054)
  t349 = extract<31:24>(v2054)
  t350 = extract<23:16>(v2054)
  t351 = extract<15:8>(v2054)
  t352 = extract<63:56>(v2051)
  t353 = extract<55:48>(v2051)
  t354 = extract<47:40>(v2051)
  t355 = extract<39:32>(v2051)
  t356 = extract<31:24>(v2051)
  t357 = extract<23:16>(v2051)
  t358 = extract<15:8>(v2051)
  t359 = extract<63:56>(v2247)
  t360 = extract<55:48>(v2247)
  t361 = extract<47:40>(v2247)
  t362 = extract<39:32>(v2247)
  t363 = extract<31:24>(v2247)
  t364 = extract<23:16>(v2247)
  t365 = extract<15:8>(v2247)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2053)
  t374 = extract<55:48>(v2053)
  t375 = extract<47:40>(v2053)
  t376 = extract<39:32>(v2053)
  t377 = extract<31:24>(v2053)
  t378 = extract<23:16>(v2053)
  t379 = extract<15:8>(v2053)
  t380 = extract<63:56>(v2057)
  t381 = extract<55:48>(v2057)
  t382 = extract<47:40>(v2057)
  t383 = extract<39:32>(v2057)
  t384 = extract<31:24>(v2057)
  t385 = extract<23:16>(v2057)
  t386 = extract<15:8>(v2057)
  t387 = extract<63:56>(v3286)
  t388 = extract<55:48>(v3286)
  t389 = extract<47:40>(v3286)
  t390 = extract<39:32>(v3286)
  t391 = extract<31:24>(v3286)
  t392 = extract<23:16>(v3286)
  t393 = extract<15:8>(v3286)
  t394 = extract<63:56>(v3299)
  t395 = extract<55:48>(v3299)
  t396 = extract<47:40>(v3299)
  t397 = extract<39:32>(v3299)
  t398 = extract<31:24>(v3299)
  t399 = extract<23:16>(v3299)
  t400 = extract<15:8>(v3299)
  t401 = extract<63:56>(v3312)
  t402 = extract<55:48>(v3312)
  t403 = extract<47:40>(v3312)
  t404 = extract<39:32>(v3312)
  t405 = extract<31:24>(v3312)
  t406 = extract<23:16>(v3312)
  t407 = extract<15:8>(v3312)
  t408 = extract<63:56>(v3325)
  t409 = extract<55:48>(v3325)
  t410 = extract<47:40>(v3325)
  t411 = extract<39:32>(v3325)
  t412 = extract<31:24>(v3325)
  t413 = extract<23:16>(v3325)
  t414 = extract<15:8>(v3325)
  t415 = extract<63:56>(v3338)
  t416 = extract<55:48>(v3338)
  t417 = extract<47:40>(v3338)
  t418 = extract<39:32>(v3338)
  t419 = extract<31:24>(v3338)
  t420 = extract<23:16>(v3338)
  t421 = extract<15:8>(v3338)
  t422 = extract<63:56>(v3351)
  t423 = extract<55:48>(v3351)
  t424 = extract<47:40>(v3351)
  t425 = extract<39:32>(v3351)
  t426 = extract<31:24>(v3351)
  t427 = extract<23:16>(v3351)
  t428 = extract<15:8>(v3351)
  t429 = extract<31:0>(v6401)
  t430 = (v6403 & 0x1ffffff)
  t431 = extract<31:0>((0x4 + v6401))
  t432 = (v6414 & 0x1ffffff)
  t433 = extract<31:0>(v6429)
  t434 = (v6436 & 0x1ffffff)
  t435 = (v6417 - v6406)
  t436 = (extract<31:0>(v6429) + zext<?>(v6449))
  t437 = (0x1ffffff & v6455)
  t438 = (v6471 - v6439)
  t439 = (extract<15:0>(v6493) + zext<?>(v6502))
  t440 = zext<?>(v6525)
  t441 = extract<63:56>(v6677)
  t442 = extract<55:48>(v6677)
  t443 = extract<47:40>(v6677)
  t444 = extract<39:32>(v6677)
  t445 = extract<31:24>(v6677)
  t446 = extract<23:16>(v6677)
  t447 = extract<15:8>(v6677)
  t448 = extract<63:56>(v6693)
  t449 = extract<55:48>(v6693)
  t450 = extract<47:40>(v6693)
  t451 = extract<39:32>(v6693)
  t452 = extract<31:24>(v6693)
  t453 = extract<23:16>(v6693)
  t454 = extract<15:8>(v6693)
  t455 = extract<63:56>(v6903)
  t456 = extract<55:48>(v6903)
  t457 = extract<47:40>(v6903)
  t458 = extract<39:32>(v6903)
  t459 = extract<31:24>(v6903)
  t460 = extract<23:16>(v6903)
  t461 = extract<15:8>(v6903)
  t462 = extract<31:0>((v6901 + v6922))
  t463 = (v6929 + 0x9571e315)
  t464 = extract<31:0>(v7105)
  t465 = (v7107 & 0x1ffff)
  t466 = extract<31:0>((v7118 + v6901))
  t467 = (v7125 + 0xf8ec7123)
  t468 = (v7128 & 0x1ffff)
  t469 = (extract<31:0>(v7105) >> 0x11)
  t470 = (v7137 - v7110)
  t471 = (extract<31:0>(v7193) << 0x11)
  t472 = (v7201 | v7137)
  t473 = extract<63:56>(v7757)
  t474 = extract<55:48>(v7757)
  t475 = extract<47:40>(v7757)
  t476 = extract<39:32>(v7757)
  t477 = extract<31:24>(v7757)
  t478 = extract<23:16>(v7757)
  t479 = extract<15:8>(v7757)
  t480 = extract<63:56>(v7784)
  t481 = extract<55:48>(v7784)
  t482 = extract<47:40>(v7784)
  t483 = extract<39:32>(v7784)
  t484 = extract<31:24>(v7784)
  t485 = extract<23:16>(v7784)
  t486 = extract<15:8>(v7784)
  t487 = (v7825 - v7812)
  t488 = ((extract<31:0>(v7816) + 0xffffffff) + zext<?>(v7834))
  t489 = extract<63:56>(v7863)
  t490 = extract<55:48>(v7863)
  t491 = extract<47:40>(v7863)
  t492 = extract<39:32>(v7863)
  t493 = extract<31:24>(v7863)
  t494 = extract<23:16>(v7863)
  t495 = extract<15:8>(v7863)
  t496 = extract<63:56>(v8269)
  t497 = extract<55:48>(v8269)
  t498 = extract<47:40>(v8269)
  t499 = extract<39:32>(v8269)
  t500 = extract<31:24>(v8269)
  t501 = extract<23:16>(v8269)
  t502 = extract<15:8>(v8269)
  t503 = (v8688 - v8695)
  t504 = (extract<31:0>(v8707) & extract<31:0>(v8635))
  t505 = extract<63:56>(v8717)
  t506 = extract<55:48>(v8717)
  t507 = extract<47:40>(v8717)
  t508 = extract<39:32>(v8717)
  t509 = extract<31:24>(v8709)
  t510 = extract<23:16>(v8709)
  t511 = extract<15:8>(v8709)
  t512 = extract<63:56>(v8762)
  t513 = extract<55:48>(v8762)
  t514 = extract<47:40>(v8762)
  t515 = extract<39:32>(v8762)
  t516 = extract<31:24>(v8762)
  t517 = extract<23:16>(v8762)
  t518 = extract<15:8>(v8762)
  t519 = extract<63:56>(v8977)
  t520 = extract<55:48>(v8977)
  t521 = extract<47:40>(v8977)
  t522 = extract<39:32>(v8977)
  t523 = extract<31:24>(v8977)
  t524 = extract<23:16>(v8977)
  t525 = extract<15:8>(v8977)
  t526 = extract<63:56>(v9923)
  t527 = extract<55:48>(v9923)
  t528 = extract<47:40>(v9923)
  t529 = extract<39:32>(v9923)
  t530 = extract<31:24>(v9923)
  t531 = extract<23:16>(v9923)
  t532 = extract<15:8>(v9923)
  t533 = extract<63:56>(v9936)
  t534 = extract<55:48>(v9936)
  t535 = extract<47:40>(v9936)
  t536 = extract<39:32>(v9936)
  t537 = extract<31:24>(v9936)
  t538 = extract<23:16>(v9936)
  t539 = extract<15:8>(v9936)
  t540 = extract<63:56>(v9949)
  t541 = extract<55:48>(v9949)
  t542 = extract<47:40>(v9949)
  t543 = extract<39:32>(v9949)
  t544 = extract<31:24>(v9949)
  t545 = extract<23:16>(v9949)
  t546 = extract<15:8>(v9949)
  t547 = extract<63:56>(v9962)
  t548 = extract<55:48>(v9962)
  t549 = extract<47:40>(v9962)
  t550 = extract<39:32>(v9962)
  t551 = extract<31:24>(v9962)
  t552 = extract<23:16>(v9962)
  t553 = extract<15:8>(v9962)
  t554 = extract<63:56>(v9975)
  t555 = extract<55:48>(v9975)
  t556 = extract<47:40>(v9975)
  t557 = extract<39:32>(v9975)
  t558 = extract<31:24>(v9975)
  t559 = extract<23:16>(v9975)
  t560 = extract<15:8>(v9975)
  t561 = (v10131 - v10138)
  t562 = extract<63:56>(v10307)
  t563 = extract<55:48>(v10307)
  t564 = extract<47:40>(v10307)
  t565 = extract<39:32>(v10307)
  t566 = extract<31:24>(v10307)
  t567 = extract<23:16>(v10307)
  t568 = extract<15:8>(v10307)
  t569 = extract<31:0>(v7784)
  t570 = (v10476 - v10330)
  t571 = (v10476 - v10468)
  t572 = (extract<31:0>(v10499) - zext<?>(v10503))
  t573 = extract<63:56>(v10713)
  t574 = extract<55:48>(v10713)
  t575 = extract<47:40>(v10713)
  t576 = extract<39:32>(v10713)
  t577 = extract<31:24>(v10713)
  t578 = extract<23:16>(v10713)
  t579 = extract<15:8>(v10713)
  t580 = extract<63:56>(v11360)
  t581 = extract<55:48>(v11360)
  t582 = extract<47:40>(v11360)
  t583 = extract<39:32>(v11360)
  t584 = extract<31:24>(v11360)
  t585 = extract<23:16>(v11360)
  t586 = extract<15:8>(v11360)
  t587 = extract<63:56>(v11373)
  t588 = extract<55:48>(v11373)
  t589 = extract<47:40>(v11373)
  t590 = extract<39:32>(v11373)
  t591 = extract<31:24>(v11373)
  t592 = extract<23:16>(v11373)
  t593 = extract<15:8>(v11373)
  t594 = extract<63:56>(v10800)
  t595 = extract<55:48>(v10800)
  t596 = extract<47:40>(v10800)
  t597 = extract<39:32>(v10800)
  t598 = extract<31:24>(v10800)
  t599 = extract<23:16>(v10800)
  t600 = extract<15:8>(v10800)
  t601 = extract<63:56>(v10913)
  t602 = extract<55:48>(v10913)
  t603 = extract<47:40>(v10913)
  t604 = extract<39:32>(v10913)
  t605 = extract<31:24>(v10913)
  t606 = extract<23:16>(v10913)
  t607 = extract<15:8>(v10913)
  t608 = extract<63:56>(v11076)
  t609 = extract<55:48>(v11076)
  t610 = extract<47:40>(v11076)
  t611 = extract<39:32>(v11076)
  t612 = extract<31:24>(v11076)
  t613 = extract<23:16>(v11076)
  t614 = extract<15:8>(v11076)
  t615 = extract<63:56>(v11159)
  t616 = extract<55:48>(v11159)
  t617 = extract<47:40>(v11159)
  t618 = extract<39:32>(v11159)
  t619 = extract<31:24>(v11159)
  t620 = extract<23:16>(v11159)
  t621 = extract<15:8>(v11159)
  t622 = extract<63:56>(v11493)
  t623 = extract<55:48>(v11493)
  t624 = extract<47:40>(v11493)
  t625 = extract<39:32>(v11493)
  t626 = extract<31:24>(v11493)
  t627 = extract<23:16>(v11493)
  t628 = extract<15:8>(v11493)
  t629 = extract<63:56>(v11705)
  t630 = extract<55:48>(v11705)
  t631 = extract<47:40>(v11705)
  t632 = extract<39:32>(v11705)
  t633 = extract<31:24>(v11705)
  t634 = extract<23:16>(v11705)
  t635 = extract<15:8>(v11705)
  t636 = extract<63:56>(v11922)
  t637 = extract<55:48>(v11922)
  t638 = extract<47:40>(v11922)
  t639 = extract<39:32>(v11922)
  t640 = extract<31:24>(v11922)
  t641 = extract<23:16>(v11922)
  t642 = extract<15:8>(v11922)
  t643 = extract<63:56>(v11926)
  t644 = extract<55:48>(v11926)
  t645 = extract<47:40>(v11926)
  t646 = extract<39:32>(v11926)
  t647 = extract<31:24>(v11926)
  t648 = extract<23:16>(v11926)
  t649 = extract<15:8>(v11926)
  t650 = extract<63:56>(v11946)
  t651 = extract<55:48>(v11946)
  t652 = extract<47:40>(v11946)
  t653 = extract<39:32>(v11946)
  t654 = extract<31:24>(v11946)
  t655 = extract<23:16>(v11946)
  t656 = extract<15:8>(v11946)
  t657 = extract<63:56>(v11942)
  t658 = extract<55:48>(v11942)
  t659 = extract<47:40>(v11942)
  t660 = extract<39:32>(v11942)
  t661 = extract<31:24>(v11942)
  t662 = extract<23:16>(v11942)
  t663 = extract<15:8>(v11942)
  t664 = extract<63:56>(v11900)
  t665 = extract<55:48>(v11900)
  t666 = extract<47:40>(v11900)
  t667 = extract<39:32>(v11900)
  t668 = extract<31:24>(v11900)
  t669 = extract<23:16>(v11900)
  t670 = extract<15:8>(v11900)
  t671 = extract<31:0>(v12093)
  t672 = extract<7:0>(v12269)
  t673 = (0x2 * extract<7:0>(v12269))
  t674 = (0x3 * extract<7:0>(v12269))
  t675 = (0x4 * extract<7:0>(v12269))
  t676 = (0x5 * extract<7:0>(v12269))
  t677 = (0x6 * extract<7:0>(v12269))
  t678 = (0x7 * extract<7:0>(v12269))
  t679 = (0x8 * extract<7:0>(v12269))
  t680 = (0x9 * extract<7:0>(v12269))
  t681 = (0xa * extract<7:0>(v12269))
  t682 = (0xb * extract<7:0>(v12269))
  t683 = (0xc * extract<7:0>(v12269))
  t684 = (0xd * extract<7:0>(v12269))
  t685 = (0xe * extract<7:0>(v12269))
  t686 = (0xf * extract<7:0>(v12269))
  t687 = (0x10 * extract<7:0>(v12269))
  t688 = (0x11 * extract<7:0>(v12269))
  t689 = (0x12 * extract<7:0>(v12269))
  t690 = (0x13 * extract<7:0>(v12269))
  t691 = (0x14 * extract<7:0>(v12269))
  t692 = (0x15 * extract<7:0>(v12269))
  t693 = (0x16 * extract<7:0>(v12269))
  t694 = (0x17 * extract<7:0>(v12269))
  t695 = (0x18 * extract<7:0>(v12269))
  t696 = (0x19 * extract<7:0>(v12269))
  t697 = (0x1a * extract<7:0>(v12269))
  t698 = (0x1b * extract<7:0>(v12269))
  t699 = (0x1c * extract<7:0>(v12269))
  t700 = (0x1d * extract<7:0>(v12269))
  t701 = (0x1e * extract<7:0>(v12269))
  t702 = (0x1f * extract<7:0>(v12269))
  t703 = (0x20 * extract<7:0>(v12269))
  t704 = (0x21 * extract<7:0>(v12269))
  t705 = (0x22 * extract<7:0>(v12269))
  t706 = (0x23 * extract<7:0>(v12269))
  t707 = (0x24 * extract<7:0>(v12269))
  t708 = (0x25 * extract<7:0>(v12269))
  t709 = (0x26 * extract<7:0>(v12269))
  t710 = (0x27 * extract<7:0>(v12269))
  t711 = (0x28 * extract<7:0>(v12269))
  t712 = (0x29 * extract<7:0>(v12269))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18122cb31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ae35c9: mov rbp, rsp
    rbp = v2770;

    // 0x180ae35d3: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180ae35df: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180ae35fa: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ae3643: mov r14, rax
    r14 = v2885;

    // 0x180ae3646: xor r14, r9
    r14 = v2887;

    // 0x180ae364d: mov rcx, r14
    rcx = v2898;

    // 0x180ae3654: mov rdi, r14
    rdi = v2898;

    // 0x180ae367c: mov r14, rax
    r14 = v2885;

    // 0x180ae367f: xor r14, r8
    r14 = v2948;

    // 0x180ae3686: mov rcx, r14
    rcx = v2959;

    // 0x180ae368d: mov r9, r14
    r9 = v2959;

    // 0x180ae36ab: mov r14, rax
    r14 = v2885;

    // 0x180ae36b2: xor r14, r8
    r14 = v3006;

    // 0x180ae36b9: mov rcx, r14
    rcx = v3028;

    // 0x180ae36c0: mov r15, r14
    r15 = v3028;

    // 0x180ae36d7: mov r13, rcx
    r13 = v3059;

    // 0x180ae370b: or rcx, r13
    rcx = v3066;

    // 0x180ae371c: xor rax, r8
    rax = v3146;

    // 0x180ae3723: mov rcx, rax
    rcx = v3155;

    // 0x180ae372a: mov r15, rax
    r15 = v3155;

    // 0x180ae3772: imul rcx, r8
    rcx = v3235;

    // 0x180ae3776: mov r15, r8
    r15 = v3226;

    // 0x180ae3789: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180ae3794: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180ae37a0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ae37ac: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180ae37bb: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ae37ca: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ae37d6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180ae388e: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180ae38a6: imul rdi, r15
    rdi = v3561;

    // 0x180ae38be: mov rcx, r13
    rcx = v3364;

    // 0x180ae38d5: mov r13, r15
    r13 = v3584;

    // 0x180ae38ec: sub r14, r8
    r14 = v3657;

    // 0x180ae38ff: add rdi, r8
    rdi = v3683;

    // 0x180ae3906: add rdi, r12
    rdi = v3691;

    // 0x180ae3925: mov r8, qword ptr [rbp - 0x48]
    r8 = v3338;

    // 0x180ae392d: sub r8, r12
    r8 = t1;

    // 0x180ae3930: add rdi, r8
    rdi = t2;

    // 0x180ae393d: add r14, rdi
    r14 = t3;

    // 0x180ae3962: mov r15, rsi
    r15 = v2824;

    // 0x180ae39f5: imul rdx, qword ptr [rbp - 0x50]
    rdx = v3965;

    // 0x180ae3a14: sub rcx, rsi
    rcx = v4014;

    // 0x180ae3a27: add rdx, rsi
    rdx = v4040;

    // 0x180ae3a2e: add rdx, rdi
    rdx = v4048;

    // 0x180ae3a3e: mov rsi, rax
    rsi = v3541;

    // 0x180ae3b19: mov r10, rax
    r10 = v4305;

    // 0x180ae3b26: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2885;

    // 0x180ae3b2a: xor rsi, rax
    rsi = v4315;

    // 0x180ae3b31: mov rcx, rsi
    rcx = v4326;

    // 0x180ae3b38: mov rdi, rsi
    rdi = v4326;

    // 0x180ae3b4c: mov r8, rdi
    r8 = v4366;

    // 0x180ae3b60: mov r15, qword ptr [rbp - 0x78]
    r15 = v2826;

    // 0x180ae3b64: mov rax, r15
    rax = v4388;

    // 0x180ae3b67: xor rax, rdi
    rax = v4386;

    // 0x180ae3b6e: mov rcx, rax
    rcx = v4399;

    // 0x180ae3b75: mov rsi, rax
    rsi = v4399;

    // 0x180ae3b8c: mov r14, r15
    r14 = v4388;

    // 0x180ae3b8f: xor r14, r9
    r14 = v4435;

    // 0x180ae3b96: mov rcx, r14
    rcx = v4446;

    // 0x180ae3b9d: mov rax, r14
    rax = v4446;

    // 0x180ae3bbf: mov r9, r15
    r9 = v4388;

    // 0x180ae3bc2: xor r9, rdi
    r9 = v4497;

    // 0x180ae3bc9: mov rcx, r9
    rcx = v4508;

    // 0x180ae3bd0: mov r14, r9
    r14 = v4508;

    // 0x180ae3bfe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3226;

    // 0x180ae3c02: mov r11, qword ptr [rbp - 8]
    r11 = v4099;

    // 0x180ae3c06: imul r11, rsi
    r11 = v4575;

    // 0x180ae3c24: mov r11, qword ptr [rbp - 0x40]
    r11 = v3808;

    // 0x180ae3c28: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4137;

    // 0x180ae3c55: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4267;

    // 0x180ae3c79: imul rdi, rsi
    rdi = v4714;

    // 0x180ae3c90: mov r10, r15
    r10 = v4388;

    // 0x180ae3c93: xor r10, r9
    r10 = v4742;

    // 0x180ae3c9a: mov rcx, r10
    rcx = v4753;

    // 0x180ae3ca1: mov r13, r10
    r13 = v4753;

    // 0x180ae3cc9: mov r11, r8
    r11 = v4817;

    // 0x180ae3cd6: mov r10, r15
    r10 = v4388;

    // 0x180ae3cd9: xor r10, r9
    r10 = v4821;

    // 0x180ae3ce0: mov rcx, r10
    rcx = v4832;

    // 0x180ae3ce7: mov r8, r10
    r8 = v4832;

    // 0x180ae3d1a: mov rcx, r8
    rcx = v4911;

    // 0x180ae3d31: add r8, rdi
    r8 = v4722;

    // 0x180ae3d3e: mov rax, qword ptr [rbp - 0x30]
    rax = v2885;

    // 0x180ae3d42: mov rdx, rax
    rdx = v4963;

    // 0x180ae3d45: xor rdx, rdi
    rdx = v4961;

    // 0x180ae3d4c: mov rcx, rdx
    rcx = v4974;

    // 0x180ae3d53: mov rsi, rdx
    rsi = v4974;

    // 0x180ae3d6a: mov r10, rax
    r10 = v4963;

    // 0x180ae3d6d: mov r11, rax
    r11 = v4963;

    // 0x180ae3d70: xor r10, r9
    r10 = v5010;

    // 0x180ae3d77: mov rcx, r10
    rcx = v5023;

    // 0x180ae3d7e: mov rdx, r10
    rdx = v5023;

    // 0x180ae3da0: mov r9, rax
    r9 = v4963;

    // 0x180ae3da3: xor r9, rdi
    r9 = v5074;

    // 0x180ae3daa: mov rcx, r9
    rcx = v5085;

    // 0x180ae3db1: mov r10, r9
    r10 = v5085;

    // 0x180ae3ddf: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x180ae3de3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3584;

    // 0x180ae3dfd: mov r15, r13
    r15 = v5174;

    // 0x180ae3e04: or rdi, rcx
    rdi = v5116;

    // 0x180ae3e0e: mov rcx, qword ptr [rbp - 8]
    rcx = v4577;

    // 0x180ae3e24: mov rax, r11
    rax = v5014;

    // 0x180ae3e27: xor rax, r10
    rax = v5203;

    // 0x180ae3e2e: mov rcx, rax
    rcx = v5214;

    // 0x180ae3e35: mov r12, rax
    r12 = v5214;

    // 0x180ae3e4e: mov r9, qword ptr [rbp - 0x38]
    r9 = v3859;

    // 0x180ae3e52: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4620;

    // 0x180ae3e90: mov rdi, r11
    rdi = v5014;

    // 0x180ae3e93: xor rdi, rax
    rdi = v5332;

    // 0x180ae3e9a: mov rcx, rdi
    rcx = v5343;

    // 0x180ae3ea1: mov rsi, rdi
    rsi = v5343;

    // 0x180ae3ebc: mov rax, rsi
    rax = v5383;

    // 0x180ae3ec2: mov r11, r15
    r11 = v5184;

    // 0x180ae3ec5: sub rax, r15
    rax = v5403;

    // 0x180ae3ed5: mov rsi, rcx
    rsi = v5423;

    // 0x180ae3ee2: mov r15, qword ptr [rbp - 0x78]
    r15 = v2826;

    // 0x180ae3ee6: mov r14, r15
    r14 = v5435;

    // 0x180ae3ee9: xor r14, r9
    r14 = v5433;

    // 0x180ae3ef0: mov rcx, r14
    rcx = v5446;

    // 0x180ae3ef7: mov rdx, r14
    rdx = v5446;

    // 0x180ae3f0b: mov r10, r15
    r10 = v5435;

    // 0x180ae3f0e: xor r10, rax
    r10 = v5475;

    // 0x180ae3f15: mov rcx, r10
    rcx = v5486;

    // 0x180ae3f1c: mov r12, r10
    r12 = v5486;

    // 0x180ae3f4e: mov r10, r15
    r10 = v5435;

    // 0x180ae3f51: xor r10, r9
    r10 = v5553;

    // 0x180ae3f58: mov rcx, r10
    rcx = v5564;

    // 0x180ae3f5f: mov r14, r10
    r14 = v5564;

    // 0x180ae3f80: mov r12, rsi
    r12 = v5431;

    // 0x180ae3f9a: mov r10, r15
    r10 = v5435;

    // 0x180ae3f9d: xor r10, r9
    r10 = v5642;

    // 0x180ae3fa4: mov rcx, r10
    rcx = v5653;

    // 0x180ae3fab: mov r14, r10
    r14 = v5653;

    // 0x180ae3fd9: mov rbx, rcx
    rbx = v5716;

    // 0x180ae3fea: mov rsi, r15
    rsi = v5435;

    // 0x180ae3fed: xor rsi, rax
    rsi = v5736;

    // 0x180ae3ff4: mov rcx, rsi
    rcx = v5747;

    // 0x180ae3ffb: mov r9, rsi
    r9 = v5747;

    // 0x180ae4012: mov rdx, r11
    rdx = v5411;

    // 0x180ae401c: sub r9, r11
    r9 = v5794;

    // 0x180ae401f: sub r9, r12
    r9 = v5815;

    // 0x180ae4039: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3286;

    // 0x180ae4040: mov r15, rsi
    r15 = v5843;

    // 0x180ae4043: xor r15, r9
    r15 = t4;

    // 0x180ae4046: imul r15, r9
    r15 = t5;

    // 0x180ae404a: mov rcx, r15
    rcx = v5854;

    // 0x180ae404d: shr rcx, 0x3c
    rcx = t6;

    // 0x180ae4051: mov r14, r15
    r14 = v5854;

    // 0x180ae4054: shr r14, 0x20
    r14 = t7;

    // 0x180ae4058: shr r14, cl
    r14 = t8;

    // 0x180ae4065: mov r11, rsi
    r11 = v5843;

    // 0x180ae4068: xor r11, rax
    r11 = t9;

    // 0x180ae406b: imul r11, rax
    r11 = t10;

    // 0x180ae406f: mov rcx, r11
    rcx = v5894;

    // 0x180ae4072: shr rcx, 0x3c
    rcx = t11;

    // 0x180ae4076: mov r10, r11
    r10 = v5894;

    // 0x180ae4079: shr r10, 0x20
    r10 = t12;

    // 0x180ae407d: shr r10, cl
    r10 = t13;

    // 0x180ae4080: xor r14, r15
    r14 = t14;

    // 0x180ae4083: imul r14, r9
    r14 = t15;

    // 0x180ae4087: xor r10, r11
    r10 = t16;

    // 0x180ae408a: imul r10, rax
    r10 = t17;

    // 0x180ae408e: xor r14, r10
    r14 = t18;

    // 0x180ae409b: xor r9, r14
    r9 = t19;

    // 0x180ae40a8: mov r11, rsi
    r11 = v5843;

    // 0x180ae40ab: xor r11, rax
    r11 = t20;

    // 0x180ae40ae: imul r11, rax
    r11 = t21;

    // 0x180ae40b2: mov rcx, r11
    rcx = v5972;

    // 0x180ae40b5: shr rcx, 0x3c
    rcx = t22;

    // 0x180ae40b9: mov r15, r11
    r15 = v5972;

    // 0x180ae40bc: shr r15, 0x20
    r15 = t23;

    // 0x180ae40c0: shr r15, cl
    r15 = t24;

    // 0x180ae40c3: xor r15, r11
    r15 = t25;

    // 0x180ae40c6: imul r15, rax
    r15 = t26;

    // 0x180ae40ca: xor r15, r10
    r15 = t27;

    // 0x180ae40d7: xor r14, r15
    r14 = t28;

    // 0x180ae40e4: mov r11, rsi
    r11 = v5843;

    // 0x180ae40e7: xor r11, rax
    r11 = t29;

    // 0x180ae40ea: imul r11, rax
    r11 = t30;

    // 0x180ae40ee: mov rcx, r11
    rcx = v6039;

    // 0x180ae40f1: shr rcx, 0x3c
    rcx = t31;

    // 0x180ae40f5: mov r15, r11
    r15 = v6039;

    // 0x180ae40f8: shr r15, 0x20
    r15 = t32;

    // 0x180ae40fc: shr r15, cl
    r15 = t33;

    // 0x180ae40ff: or r14, r9
    r14 = t34;

    // 0x180ae4102: xor r15, r11
    r15 = t35;

    // 0x180ae4105: imul r15, rax
    r15 = t36;

    // 0x180ae4109: xor r15, r10
    r15 = t37;

    // 0x180ae4116: xor rax, r15
    rax = t38;

    // 0x180ae411d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3808;

    // 0x180ae412e: sub r13, r9
    r13 = v5174;

    // 0x180ae4131: sub r13, rdi
    r13 = v6130;

    // 0x180ae4141: or rax, r14
    rax = t39;

    // 0x180ae414c: mov rax, qword ptr [rbp - 0xc8]
    rax = v4635;

    // 0x180ae4158: mov rax, qword ptr [rbp - 0xc0]
    rax = v4650;

    // 0x180ae4164: mov rax, qword ptr [rbp - 0xb8]
    rax = v4665;

    // 0x180ae4170: mov rax, qword ptr [rbp - 0x20]
    rax = v4682;

    // 0x180ae4179: sete cl
    rcx = t40;

    // 0x180ae417c: mov rax, rcx
    rax = v6209;

    // 0x180ae4189: xor rsi, rdx
    rsi = t41;

    // 0x180ae418c: imul rsi, rdx
    rsi = t42;

    // 0x180ae4190: mov rcx, rsi
    rcx = v6222;

    // 0x180ae4193: shr rcx, 0x3c
    rcx = t43;

    // 0x180ae4197: mov r15, rsi
    r15 = v6222;

    // 0x180ae419a: mov r11, rsi
    r11 = v6222;

    // 0x180ae419d: shr r15, 0x20
    r15 = t44;

    // 0x180ae41a1: shr r15, cl
    r15 = t45;

    // 0x180ae41a6: mov rsi, rax
    rsi = v6253;

    // 0x180ae41a9: xor r15, r11
    r15 = t46;

    // 0x180ae41ac: imul r15, rdx
    r15 = t47;

    // 0x180ae41b0: xor r15, r10
    r15 = t48;

    // 0x180ae41b3: mov rax, r15
    rax = v6273;

    // 0x180ae41b6: sub rax, r8
    rax = t49;

    // 0x180ae41b9: sub rax, qword ptr [rbp - 0xa8]
    rax = v6282;

    // 0x180ae41c0: sub rax, r12
    rax = v6290;

    // 0x180ae41c3: sub rax, rdi
    rax = v6298;

    // 0x180ae41c6: sub rax, r13
    rax = v6306;

    // 0x180ae41d3: add rcx, rax
    rcx = t50;

    // 0x180ae41dd: add r8, qword ptr [rbp - 8]
    r8 = v6332;

    // 0x180ae41e1: add r8, rdi
    r8 = v6340;

    // 0x180ae41e4: add r8, r13
    r8 = v6348;

    // 0x180ae41f8: mov r10, rsi
    r10 = v6260;

    // 0x180ae41fb: add rax, rcx
    rax = v6366;

    // 0x180ae4207: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3325;

    // 0x180ae420e: mov edx, edi
    rdx = t51;

    // 0x180ae4210: and edx, eax
    rdx = t52;

    // 0x180ae4212: lea ecx, [rdi + 4]
    rcx = t53;

    // 0x180ae4215: and ecx, eax
    rcx = t54;

    // 0x180ae4217: mov rsi, rdi
    rsi = v6401;

    // 0x180ae421a: mov r8, rdi
    r8 = v6401;

    // 0x180ae421d: shr rsi, 0x19
    rsi = t55;

    // 0x180ae4221: mov edi, esi
    rdi = t56;

    // 0x180ae4223: and edi, eax
    rdi = t57;

    // 0x180ae4227: adc esi, 0
    rsi = t58;

    // 0x180ae422a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4697;

    // 0x180ae4236: and eax, esi
    rax = t59;

    // 0x180ae4238: shl rsi, 0x19
    rsi = t60;

    // 0x180ae423c: or rcx, rsi
    rcx = t61;

    // 0x180ae423f: shr r8, 0x32
    r8 = t62;

    // 0x180ae4245: adc r8w, 0
    r8 = t63;

    // 0x180ae4254: and rax, rcx
    rax = t64;

    // 0x180ae4257: movzx ecx, r8w
    rcx = t65;

    // 0x180ae425b: shl rcx, 0x32
    rcx = t66;

    // 0x180ae425f: or rax, rcx
    rax = t67;

    // 0x180ae4270: sub rcx, rax
    rcx = t68;

    // 0x180ae427d: add rdx, rcx
    rdx = t69;

    // 0x180ae4280: mov r9, qword ptr [rbp - 0x110]
    r9 = v3299;

    // 0x180ae4287: sub r9, rax
    r9 = t70;

    // 0x180ae428a: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5154;

    // 0x180ae4291: mov rcx, r12
    rcx = v6580;

    // 0x180ae4294: or rcx, qword ptr [rbp - 0x18]
    rcx = v6146;

    // 0x180ae4298: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4882;

    // 0x180ae429f: or rcx, rbx
    rcx = v6591;

    // 0x180ae42a2: mov rsi, rcx
    rsi = v6593;

    // 0x180ae42a5: or rsi, r10
    rsi = v6378;

    // 0x180ae42ac: mov r14, qword ptr [rbp - 0x38]
    r14 = v5716;

    // 0x180ae42b0: or rsi, r14
    rsi = v6620;

    // 0x180ae42b3: mov r11, qword ptr [rbp - 0x10]
    r11 = v5314;

    // 0x180ae42b7: or rsi, r11
    rsi = v6629;

    // 0x180ae42ba: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3226;

    // 0x180ae42be: imul rdx, rdi
    rdx = v6562;

    // 0x180ae42c2: mov r8, qword ptr [rbp - 0x118]
    r8 = v3312;

    // 0x180ae42c9: sub r8, rax
    r8 = t71;

    // 0x180ae42cc: sub r8, rdx
    r8 = t72;

    // 0x180ae42d3: or rsi, rdi
    rsi = v6638;

    // 0x180ae42d6: imul rsi, r9
    rsi = v6572;

    // 0x180ae42da: add rsi, rax
    rsi = t73;

    // 0x180ae42dd: add rax, rdx
    rax = t74;

    // 0x180ae42e0: add r8, rax
    r8 = v6685;

    // 0x180ae42ed: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180ae430d: add rdx, qword ptr [rbp - 0x48]
    rdx = t75;

    // 0x180ae4311: add rdx, rdi
    rdx = t76;

    // 0x180ae4317: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3204;

    // 0x180ae431e: or rdi, qword ptr [rbp - 0x130]
    rdi = v3059;

    // 0x180ae4325: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x180ae432c: mov r9, qword ptr [rbp - 0x20]
    r9 = v6380;

    // 0x180ae433e: mov r8, rdi
    r8 = v6749;

    // 0x180ae4345: mov rsi, r13
    rsi = v6788;

    // 0x180ae4348: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3117;

    // 0x180ae434f: or rsi, rdi
    rsi = v6792;

    // 0x180ae4352: or rsi, r10
    rsi = v6378;

    // 0x180ae4355: or rcx, r14
    rcx = v6620;

    // 0x180ae4358: or rcx, rsi
    rcx = v6801;

    // 0x180ae435b: or rcx, r11
    rcx = v6629;

    // 0x180ae436f: add rdx, rcx
    rdx = v6835;

    // 0x180ae4383: mov rax, qword ptr [rbp - 0xd0]
    rax = v5243;

    // 0x180ae43a0: or r13, rbx
    r13 = v6591;

    // 0x180ae43a3: or r13, rdi
    r13 = v6792;

    // 0x180ae43a6: mov r14, qword ptr [rbp - 0x128]
    r14 = v3351;

    // 0x180ae43ad: lea rax, [r11 + r14]
    rax = v6901;

    // 0x180ae43b9: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x180ae43c2: lea edi, [r14 + rax]
    rdi = t77;

    // 0x180ae43c6: add edi, 0x9571e315
    rdi = t78;

    // 0x180ae43d6: imul rdx, rdi
    rdx = t79;

    // 0x180ae43da: sub r11, r13
    r11 = v6883;

    // 0x180ae43dd: add rdx, r11
    rdx = v6943;

    // 0x180ae43e4: add r13, rdx
    r13 = v6963;

    // 0x180ae43f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v2885;

    // 0x180ae43f9: mov rsi, r10
    rsi = v6988;

    // 0x180ae43fc: xor rsi, rax
    rsi = v6986;

    // 0x180ae4403: mov rcx, rsi
    rcx = v6999;

    // 0x180ae440a: mov r8, rsi
    r8 = v6999;

    // 0x180ae4414: sub r11, rdx
    r11 = v6947;

    // 0x180ae4421: xor r10, rdx
    r10 = v7036;

    // 0x180ae4428: mov rcx, r10
    rcx = v7045;

    // 0x180ae442f: mov r9, r10
    r9 = v7045;

    // 0x180ae444d: mov r8, r14
    r8 = v6901;

    // 0x180ae4450: mov ecx, r8d
    rcx = t80;

    // 0x180ae4453: and ecx, eax
    rcx = t81;

    // 0x180ae445b: lea esi, [rdx + r14]
    rsi = t82;

    // 0x180ae445f: add esi, 0xf8ec7123
    rsi = t83;

    // 0x180ae4465: and esi, eax
    rsi = t84;

    // 0x180ae4471: shr r8d, 0x11
    r8 = t85;

    // 0x180ae447a: adc dx, r8w
    rdx = t86;

    // 0x180ae447e: shl edx, 0x11
    rdx = t87;

    // 0x180ae4481: or edx, esi
    rdx = t88;

    // 0x180ae448d: imul r14, rdx
    r14 = t89;

    // 0x180ae4491: add r14, r11
    r14 = v7219;

    // 0x180ae4494: add r11, rdi
    r11 = v6933;

    // 0x180ae4497: mov rax, qword ptr [rbp - 0x100]
    rax = v4366;

    // 0x180ae449e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4911;

    // 0x180ae44b9: add rdi, rax
    rdi = v7239;

    // 0x180ae44c9: mov rsi, r12
    rsi = v6580;

    // 0x180ae44d0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5383;

    // 0x180ae44da: sub rcx, rax
    rcx = v7291;

    // 0x180ae44dd: mov rdx, rcx
    rdx = v7299;

    // 0x180ae44ed: mov r8, qword ptr [rbp - 0x10]
    r8 = v5314;

    // 0x180ae44fd: add rdx, rdi
    rdx = v7265;

    // 0x180ae450d: sub r15, rdi
    r15 = t90;

    // 0x180ae4510: sub r15, rax
    r15 = v7356;

    // 0x180ae4513: sub r15, rcx
    r15 = v7364;

    // 0x180ae4516: mov r9, qword ptr [rbp - 0x18]
    r9 = v6146;

    // 0x180ae451e: sub r15, r12
    r15 = v7372;

    // 0x180ae452b: add r13, r15
    r13 = t91;

    // 0x180ae4538: imul rax, qword ptr [rbp - 0x50]
    rax = v7404;

    // 0x180ae454e: sub rax, r15
    rax = v7406;

    // 0x180ae4563: mov rcx, r8
    rcx = v7319;

    // 0x180ae456a: sub rax, rbx
    rax = v7424;

    // 0x180ae457e: sub r11, r14
    r11 = v7231;

    // 0x180ae4581: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5716;

    // 0x180ae4589: sub rax, r8
    rax = v7446;

    // 0x180ae459d: sub rax, rdx
    rax = v7482;

    // 0x180ae45a7: sub rax, r10
    rax = v7504;

    // 0x180ae45b7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6378;

    // 0x180ae45c3: or rcx, r9
    rcx = v7380;

    // 0x180ae45c6: mov rax, qword ptr [rbp - 0x48]
    rax = v6903;

    // 0x180ae45ca: sub rax, qword ptr [rbp - 0x28]
    rax = v7559;

    // 0x180ae45ce: mov r9, qword ptr [rbp - 8]
    r9 = v6967;

    // 0x180ae45d2: add r9, r14
    r9 = v7442;

    // 0x180ae45d5: sub rax, r14
    rax = v7561;

    // 0x180ae45d8: add r9, r11
    r9 = v7478;

    // 0x180ae45db: sub rax, r11
    rax = v7579;

    // 0x180ae45e2: add rax, r9
    rax = v7587;

    // 0x180ae45e5: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x180ae45fa: add rdi, qword ptr [rbp - 0x30]
    rdi = v7628;

    // 0x180ae45fe: add rdi, r12
    rdi = v7636;

    // 0x180ae460e: add rax, r13
    rax = v7654;

    // 0x180ae4618: mov r12, r9
    r12 = v7615;

    // 0x180ae461b: add r15, qword ptr [rbp - 0x140]
    r15 = v3254;

    // 0x180ae4622: add r15, rbx
    r15 = v7683;

    // 0x180ae4625: add r15, r8
    r15 = v7691;

    // 0x180ae4628: add r15, rdx
    r15 = v7699;

    // 0x180ae462b: add r15, r10
    r15 = v7707;

    // 0x180ae462e: add r15, rsi
    r15 = v7715;

    // 0x180ae4649: pop rbp
    rbp = v2057;

    // 0x180acff25: mov rbp, rsp
    rbp = v7762;

    // 0x180acff2f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180acff46: mov r15, qword ptr [r12 + 0x198]
    r15 = v7662;

    // 0x180acff5c: lea rcx, [rdi + rax]
    rcx = t92;

    // 0x180acff60: shr rdi, 0x23
    rdi = t93;

    // 0x180acff6e: and rcx, rdx
    rcx = t94;

    // 0x180acff74: adc edi, -1
    rdi = t95;

    // 0x180acff77: shl rdi, 0x23
    rdi = t96;

    // 0x180acff7b: or rdi, rcx
    rdi = t97;

    // 0x180acff7e: mov r13, rdi
    r13 = v7856;

    // 0x180acff8a: mov rax, rsi
    rax = v7797;

    // 0x180acffb1: mov r9, rsi
    r9 = v7910;

    // 0x180acffbb: mov rcx, r9
    rcx = v7946;

    // 0x180acffc2: mov rdi, r9
    rdi = v7946;

    // 0x180acffd6: mov r11, rsi
    r11 = v7910;

    // 0x180acffe0: mov rcx, r11
    rcx = v7986;

    // 0x180acffe7: mov rbx, r11
    rbx = v7986;

    // 0x180ad0019: mov r10, rsi
    r10 = v7910;

    // 0x180ad0023: mov rcx, r10
    rcx = v8064;

    // 0x180ad002a: mov r11, r10
    r11 = v8064;

    // 0x180ad0031: shr r11, cl
    r11 = v8079;

    // 0x180ad005f: mov rcx, rsi
    rcx = v8136;

    // 0x180ad0066: mov r10, rsi
    r10 = v8136;

    // 0x180ad0073: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180ad0083: sub rcx, r13
    rcx = t98;

    // 0x180ad0086: mov rsi, rcx
    rsi = v8180;

    // 0x180ad0089: mov r12, r13
    r12 = v7863;

    // 0x180ad00b6: imul rsi, rax
    rsi = v8188;

    // 0x180ad00ba: mov rdi, rsi
    rdi = v8269;

    // 0x180ad00cb: mov r13, r15
    r13 = v7799;

    // 0x180ad010e: mov rsi, rdx
    rsi = v8354;

    // 0x180ad0122: mov r10, r14
    r10 = v8172;

    // 0x180ad0125: xor r10, r9
    r10 = t99;

    // 0x180ad0128: imul r10, r9
    r10 = t100;

    // 0x180ad012c: mov rcx, r10
    rcx = v8380;

    // 0x180ad012f: shr rcx, 0x3c
    rcx = t101;

    // 0x180ad0133: mov rdx, r10
    rdx = v8380;

    // 0x180ad0136: shr rdx, 0x20
    rdx = t102;

    // 0x180ad013a: shr rdx, cl
    rdx = t103;

    // 0x180ad013d: xor rdx, r10
    rdx = t104;

    // 0x180ad0140: imul rdx, r9
    rdx = t105;

    // 0x180ad014e: mov r10, r14
    r10 = v8172;

    // 0x180ad0151: xor r10, r9
    r10 = t106;

    // 0x180ad0154: imul r10, r9
    r10 = t107;

    // 0x180ad0158: mov rcx, r10
    rcx = v8431;

    // 0x180ad015b: shr rcx, 0x3c
    rcx = t108;

    // 0x180ad015f: mov r11, r10
    r11 = v8431;

    // 0x180ad0162: shr r11, 0x20
    r11 = t109;

    // 0x180ad0166: shr r11, cl
    r11 = t110;

    // 0x180ad0169: xor r11, r10
    r11 = t111;

    // 0x180ad016c: imul r11, r9
    r11 = t112;

    // 0x180ad0170: xor r11, rdx
    r11 = t113;

    // 0x180ad017d: xor rbx, r11
    rbx = t114;

    // 0x180ad018a: mov r10, r14
    r10 = v8172;

    // 0x180ad018d: xor r10, r9
    r10 = t115;

    // 0x180ad0190: imul r10, r9
    r10 = t116;

    // 0x180ad0194: mov rcx, r10
    rcx = v8498;

    // 0x180ad0197: shr rcx, 0x3c
    rcx = t117;

    // 0x180ad019b: mov r11, r10
    r11 = v8498;

    // 0x180ad019e: shr r11, 0x20
    r11 = t118;

    // 0x180ad01a2: shr r11, cl
    r11 = t119;

    // 0x180ad01a5: xor r11, r10
    r11 = t120;

    // 0x180ad01a8: imul r11, r9
    r11 = t121;

    // 0x180ad01ac: xor r11, rdx
    r11 = t122;

    // 0x180ad01b9: xor rcx, r11
    rcx = t123;

    // 0x180ad01c9: mov r11, rsi
    r11 = v8563;

    // 0x180ad01cc: mov rax, rsi
    rax = v8563;

    // 0x180ad01cf: sub r11, r12
    r11 = t124;

    // 0x180ad01d2: sub r11, rdi
    r11 = t125;

    // 0x180ad01e2: mov r12, qword ptr [rbp - 0x68]
    r12 = v7681;

    // 0x180ad01fd: or rcx, rbx
    rcx = t126;

    // 0x180ad0200: sete r11b
    r11 = t127;

    // 0x180ad020e: mov rsi, r14
    rsi = v8172;

    // 0x180ad0211: xor rsi, rbx
    rsi = t128;

    // 0x180ad0214: imul rsi, rbx
    rsi = t129;

    // 0x180ad0218: mov rcx, rsi
    rcx = v8648;

    // 0x180ad021b: shr rcx, 0x3c
    rcx = t130;

    // 0x180ad021f: mov r15, rsi
    r15 = v8648;

    // 0x180ad0222: shr r15, 0x20
    r15 = t131;

    // 0x180ad0226: shr r15, cl
    r15 = t132;

    // 0x180ad0229: xor r15, rsi
    r15 = t133;

    // 0x180ad022c: imul r15, rbx
    r15 = t134;

    // 0x180ad0230: xor r15, rdx
    r15 = t135;

    // 0x180ad0245: sete cl
    rcx = t136;

    // 0x180ad0248: and ecx, r11d
    rcx = t137;

    // 0x180ad024b: mov r11, rcx
    r11 = v8710;

    // 0x180ad024e: mov rcx, rax
    rcx = v8567;

    // 0x180ad026f: mov rcx, r11
    rcx = v8717;

    // 0x180ad0279: imul rcx, rsi
    rcx = t138;

    // 0x180ad027d: add rcx, qword ptr [r12 + 0x50]
    rcx = t139;

    // 0x180ad0289: add rdi, r9
    rdi = v8596;

    // 0x180ad02a2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6843;

    // 0x180ad02d1: mov rdi, rax
    rdi = v8859;

    // 0x180ad02f1: mov r15, rax
    r15 = v8888;

    // 0x180ad030b: xor r14, r9
    r14 = t140;

    // 0x180ad030e: imul r14, r9
    r14 = t141;

    // 0x180ad0312: mov rcx, r14
    rcx = v8916;

    // 0x180ad0315: shr rcx, 0x3c
    rcx = t142;

    // 0x180ad0319: mov r10, r14
    r10 = v8916;

    // 0x180ad031c: shr r10, 0x20
    r10 = t143;

    // 0x180ad0320: shr r10, cl
    r10 = t144;

    // 0x180ad0334: xor r10, r14
    r10 = t145;

    // 0x180ad0337: imul r10, r9
    r10 = t146;

    // 0x180ad033b: xor r10, rdx
    r10 = t147;

    // 0x180ad034b: mov rdx, rcx
    rdx = v8997;

    // 0x180ad0363: add rax, r10
    rax = t148;

    // 0x180ad0366: imul rax, r11
    rax = t149;

    // 0x180ad0374: sub r12, rax
    r12 = t150;

    // 0x180ad038c: imul r12, rcx
    r12 = v9040;

    // 0x180ad0390: add r12, rax
    r12 = t151;

    // 0x180ad0393: mov r11, qword ptr [rbp - 0x68]
    r11 = v7681;

    // 0x180ad0397: mov rax, qword ptr [r11 + 0x170]
    rax = v2411;

    // 0x180ad03a8: mov rsi, rax
    rsi = v9093;

    // 0x180ad03ab: mov r10, rax
    r10 = v9093;

    // 0x180ad03ae: xor rsi, rdx
    rsi = v9095;

    // 0x180ad03b5: mov rcx, rsi
    rcx = v9108;

    // 0x180ad03bc: mov rax, rsi
    rax = v9108;

    // 0x180ad03d3: mov r9, r10
    r9 = v9099;

    // 0x180ad03d6: xor r9, r8
    r9 = v9144;

    // 0x180ad03dd: mov rcx, r9
    rcx = v9155;

    // 0x180ad03e4: mov rsi, r9
    rsi = v9155;

    // 0x180ad0406: mov r8, r10
    r8 = v9099;

    // 0x180ad0409: xor r8, rdx
    r8 = v9206;

    // 0x180ad0410: mov rcx, r8
    rcx = v9217;

    // 0x180ad0417: mov r9, r8
    r9 = v9217;

    // 0x180ad041e: shr r9, cl
    r9 = v9232;

    // 0x180ad042e: mov rsi, rcx
    rsi = v9248;

    // 0x180ad044f: mov rdx, rcx
    rdx = v9288;

    // 0x180ad048f: sub rdi, r12
    rdi = t152;

    // 0x180ad049d: mov r14, rdi
    r14 = v9407;

    // 0x180ad04a0: mov rcx, rsi
    rcx = v9255;

    // 0x180ad04b7: mov r8, r10
    r8 = v9099;

    // 0x180ad04ba: xor r8, rsi
    r8 = v9424;

    // 0x180ad04c1: mov rcx, r8
    rcx = v9446;

    // 0x180ad04c8: mov r9, r8
    r9 = v9446;

    // 0x180ad050d: mov rsi, r10
    rsi = v9099;

    // 0x180ad0510: xor rsi, rdx
    rsi = v9544;

    // 0x180ad0517: mov rcx, rsi
    rcx = v9555;

    // 0x180ad051e: mov rdi, rsi
    rdi = v9555;

    // 0x180ad0539: mov rax, rdi
    rax = v9595;

    // 0x180ad053c: sub rax, r12
    rax = t153;

    // 0x180ad053f: sub rax, r14
    rax = v9615;

    // 0x180ad0542: mov r13, r14
    r13 = v9411;

    // 0x180ad0556: add r15, rax
    r15 = t154;

    // 0x180ad0559: mov r8, qword ptr [r11 + 0x120]
    r8 = v2058;

    // 0x180ad056a: mov rdi, r8
    rdi = v9654;

    // 0x180ad056d: xor rdi, r10
    rdi = t155;

    // 0x180ad0570: imul rdi, r10
    rdi = t156;

    // 0x180ad0574: mov rcx, rdi
    rcx = v9667;

    // 0x180ad0577: shr rcx, 0x3c
    rcx = t157;

    // 0x180ad057b: mov rax, rdi
    rax = v9667;

    // 0x180ad057e: shr rax, 0x20
    rax = t158;

    // 0x180ad0582: shr rax, cl
    rax = t159;

    // 0x180ad058f: mov rsi, r8
    rsi = v9654;

    // 0x180ad0592: xor rsi, rdx
    rsi = t160;

    // 0x180ad0595: imul rsi, rdx
    rsi = t161;

    // 0x180ad0599: mov rcx, rsi
    rcx = v9707;

    // 0x180ad059c: shr rcx, 0x3c
    rcx = t162;

    // 0x180ad05a0: mov r14, rsi
    r14 = v9707;

    // 0x180ad05a3: shr r14, 0x20
    r14 = t163;

    // 0x180ad05a7: shr r14, cl
    r14 = t164;

    // 0x180ad05aa: xor rax, rdi
    rax = t165;

    // 0x180ad05ad: imul rax, r10
    rax = t166;

    // 0x180ad05b1: xor r14, rsi
    r14 = t167;

    // 0x180ad05b4: imul r14, rdx
    r14 = t168;

    // 0x180ad05b8: xor r14, rax
    r14 = t169;

    // 0x180ad05c5: xor rdi, r14
    rdi = t170;

    // 0x180ad05d2: mov rsi, r8
    rsi = v9654;

    // 0x180ad05d5: xor rsi, rdx
    rsi = t171;

    // 0x180ad05d8: imul rsi, rdx
    rsi = t172;

    // 0x180ad05dc: mov rcx, rsi
    rcx = v9785;

    // 0x180ad05df: shr rcx, 0x3c
    rcx = t173;

    // 0x180ad05e3: mov r10, rsi
    r10 = v9785;

    // 0x180ad05e6: shr r10, 0x20
    r10 = t174;

    // 0x180ad05ea: shr r10, cl
    r10 = t175;

    // 0x180ad05ed: xor r10, rsi
    r10 = t176;

    // 0x180ad05f0: imul r10, rdx
    r10 = t177;

    // 0x180ad05f4: xor r10, rax
    r10 = t178;

    // 0x180ad0601: xor rcx, r10
    rcx = t179;

    // 0x180ad0608: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8288;

    // 0x180ad060f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8817;

    // 0x180ad061d: add rdx, r12
    rdx = v9083;

    // 0x180ad062a: sub rsi, rdx
    rsi = t180;

    // 0x180ad0639: or rcx, rdi
    rcx = t181;

    // 0x180ad063c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7863;

    // 0x180ad0640: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8269;

    // 0x180ad0644: lea rcx, [rdi + rcx]
    rcx = t182;

    // 0x180ad0650: mov rdi, qword ptr [r11]
    rdi = v6751;

    // 0x180ad0657: mov rdi, qword ptr [r11 + 0x38]
    rdi = v2050;

    // 0x180ad0662: mov rdi, qword ptr [r11 + 0x78]
    rdi = v6677;

    // 0x180ad066a: mov rdi, qword ptr [r11 + 0x80]
    rdi = v2049;

    // 0x180ad0678: mov rdi, qword ptr [r11 + 0xc8]
    rdi = v2051;

    // 0x180ad0686: mov rdi, qword ptr [r11 + 0x138]
    rdi = v2053;

    // 0x180ad0691: mov rdi, qword ptr [r11 + 0x178]
    rdi = v7607;

    // 0x180ad069f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8606;

    // 0x180ad06a3: mov rcx, qword ptr [rdi + rcx]
    rcx = v3117;

    // 0x180ad06b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8781;

    // 0x180ad06cb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9319;

    // 0x180ad06d4: sete bl
    rbx = t183;

    // 0x180ad06e1: mov r10, r8
    r10 = v9654;

    // 0x180ad06e4: xor r10, rdi
    r10 = t184;

    // 0x180ad06e7: imul r10, rdi
    r10 = t185;

    // 0x180ad06eb: mov rcx, r10
    rcx = v10069;

    // 0x180ad06ee: shr rcx, 0x3c
    rcx = t186;

    // 0x180ad06f2: mov r13, r10
    r13 = v10069;

    // 0x180ad06f5: shr r13, 0x20
    r13 = t187;

    // 0x180ad06f9: shr r13, cl
    r13 = t188;

    // 0x180ad06fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8947;

    // 0x180ad0700: mov r14, qword ptr [rbp - 0x40]
    r14 = v9334;

    // 0x180ad070b: xor r13, r10
    r13 = t189;

    // 0x180ad070e: imul r13, rdi
    r13 = t190;

    // 0x180ad0712: xor r13, rax
    r13 = t191;

    // 0x180ad0724: sete dil
    rdi = t192;

    // 0x180ad0728: mov r13, rdi
    r13 = v10155;

    // 0x180ad0735: xor r8, rdi
    r8 = t193;

    // 0x180ad0738: imul r8, rdi
    r8 = t194;

    // 0x180ad073c: mov rcx, r8
    rcx = v10168;

    // 0x180ad073f: shr rcx, 0x3c
    rcx = t195;

    // 0x180ad0743: mov r10, r8
    r10 = v10168;

    // 0x180ad0746: shr r10, 0x20
    r10 = t196;

    // 0x180ad074a: shr r10, cl
    r10 = t197;

    // 0x180ad0753: xor r10, r8
    r10 = t198;

    // 0x180ad0756: imul r10, rdi
    r10 = t199;

    // 0x180ad075a: xor r10, rax
    r10 = t200;

    // 0x180ad075d: sub r10, r12
    r10 = t201;

    // 0x180ad0760: sub r10, qword ptr [rbp - 0x98]
    r10 = v10224;

    // 0x180ad0767: sub r10, r15
    r10 = v10232;

    // 0x180ad076a: sub r10, rsi
    r10 = v10240;

    // 0x180ad0777: add rax, r10
    rax = t202;

    // 0x180ad077a: add rdx, qword ptr [rbp - 0x30]
    rdx = t203;

    // 0x180ad077e: add rdx, rsi
    rdx = v10266;

    // 0x180ad078b: add rcx, rdx
    rcx = t204;

    // 0x180ad0796: add rcx, rax
    rcx = v10284;

    // 0x180ad079d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10003;

    // 0x180ad07ac: mov rcx, rdx
    rcx = v10328;

    // 0x180ad07af: or rcx, rax
    rcx = v10330;

    // 0x180ad07b5: add rcx, rdx
    rcx = v10341;

    // 0x180ad07bf: add rdx, rax
    rdx = v10330;

    // 0x180ad07e2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9923;

    // 0x180ad07e9: sub rcx, r11
    rcx = t205;

    // 0x180ad07ec: add rcx, rsi
    rcx = v10424;

    // 0x180ad07ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8997;

    // 0x180ad07f6: imul rcx, r9
    rcx = v10432;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    rsi = t206;

    // 0x180ad0800: mov rdx, rsi
    rdx = v10447;

    // 0x180ad0803: or rdx, rax
    rdx = t207;

    // 0x180ad0806: neg rdx
    rdx = t208;

    // 0x180ad0809: lea r10, [rsi + rdx]
    r10 = t209;

    // 0x180ad080d: add r10, 0x1ff
    r10 = t210;

    // 0x180ad0814: add rsi, rax
    rsi = t211;

    // 0x180ad081c: setb dil
    rdi = t212;

    // 0x180ad0823: sbb edi, 0
    rdi = t213;

    // 0x180ad0826: and r10, r8
    r10 = t214;

    // 0x180ad0829: shl rdi, 0x23
    rdi = t215;

    // 0x180ad082d: mov rdx, r11
    rdx = v10422;

    // 0x180ad0830: add rdx, rcx
    rdx = t216;

    // 0x180ad0833: sub r10, rdx
    r10 = t217;

    // 0x180ad0836: add r10, rdi
    r10 = t218;

    // 0x180ad0839: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9048;

    // 0x180ad0840: imul r10, rsi
    r10 = v10550;

    // 0x180ad0844: mov r8, qword ptr [rbp - 0x60]
    r8 = v7797;

    // 0x180ad0848: mov rdi, r8
    rdi = v10564;

    // 0x180ad084b: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9949;

    // 0x180ad0852: sub rdi, r11
    rdi = t219;

    // 0x180ad085f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8288;

    // 0x180ad0877: lea rax, [r12 + rdi]
    rax = t220;

    // 0x180ad0882: sub r8, rdx
    r8 = t221;

    // 0x180ad0885: sub r8, r10
    r8 = t222;

    // 0x180ad0888: add rcx, r10
    rcx = t223;

    // 0x180ad088b: add r10, rdx
    r10 = t224;

    // 0x180ad088e: mov r12, qword ptr [rbp - 0x10]
    r12 = v9526;

    // 0x180ad0892: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9394;

    // 0x180ad0896: or r12, rdx
    r12 = v10665;

    // 0x180ad089d: add rcx, r8
    rcx = v10647;

    // 0x180ad08a0: add r10, r8
    r10 = v10655;

    // 0x180ad08a3: or r13, qword ptr [rbp - 0x80]
    r13 = v9878;

    // 0x180ad08a7: neg rcx
    rcx = t225;

    // 0x180ad08ae: add r10, rcx
    r10 = v10686;

    // 0x180ad08b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9936;

    // 0x180ad08b9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10020;

    // 0x180ad08bd: sub rdx, rcx
    rdx = t226;

    // 0x180ad08c0: mov r10, qword ptr [rbp - 0x88]
    r10 = v9061;

    // 0x180ad08c7: imul rdx, r10
    rdx = v10736;

    // 0x180ad08cb: mov r8, qword ptr [rbp - 0x78]
    r8 = v9099;

    // 0x180ad08cf: sub r8, rcx
    r8 = t226;

    // 0x180ad08d2: sub r8, rdx
    r8 = t227;

    // 0x180ad08d9: add r8, rdx
    r8 = v10746;

    // 0x180ad08dc: add rcx, r8
    rcx = t228;

    // 0x180ad08df: neg r8
    r8 = t229;

    // 0x180ad08e6: add r8, rcx
    r8 = v10780;

    // 0x180ad08e9: mov rdx, r9
    rdx = v10440;

    // 0x180ad08ec: imul rax, r9
    rax = v10610;

    // 0x180ad08f0: sub rdi, rax
    rdi = t230;

    // 0x180ad08f3: imul rdi, rsi
    rdi = v10814;

    // 0x180ad08f7: lea rcx, [rax + r11]
    rcx = t231;

    // 0x180ad08fb: add rax, rdi
    rax = t232;

    // 0x180ad08fe: neg rax
    rax = t233;

    // 0x180ad0901: mov r9, rax
    r9 = v10836;

    // 0x180ad0904: sub r9, r11
    r9 = t234;

    // 0x180ad0921: add r15, r9
    r15 = t235;

    // 0x180ad0924: add rdi, rcx
    rdi = t236;

    // 0x180ad092b: sub rax, r15
    rax = v10836;

    // 0x180ad092e: add rdi, r15
    rdi = v10881;

    // 0x180ad0935: add rdi, rax
    rdi = v10901;

    // 0x180ad0942: mov rax, rbx
    rax = v10580;

    // 0x180ad0957: mov r11, r14
    r11 = v10960;

    // 0x180ad095a: mov rax, qword ptr [rbp - 0x90]
    rax = v7784;

    // 0x180ad0961: sub r11, rax
    r11 = t237;

    // 0x180ad0964: imul r11, rdx
    r11 = v10971;

    // 0x180ad0968: mov rbx, rdx
    rbx = v10808;

    // 0x180ad096b: mov r9, rax
    r9 = v10969;

    // 0x180ad096e: shr r9, cl
    r9 = t238;

    // 0x180ad0971: lea r15, [r11 + rax]
    r15 = t239;

    // 0x180ad0975: mov rcx, r9
    rcx = v10987;

    // 0x180ad0978: sub rcx, r15
    rcx = t240;

    // 0x180ad097b: imul rcx, rsi
    rcx = v10998;

    // 0x180ad097f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9099;

    // 0x180ad0983: sub rdx, r15
    rdx = t241;

    // 0x180ad0986: add r15, rcx
    r15 = t242;

    // 0x180ad0989: sub rdx, rcx
    rdx = t243;

    // 0x180ad098c: add rcx, r11
    rcx = t244;

    // 0x180ad0993: add r15, rdx
    r15 = v11020;

    // 0x180ad0996: add rcx, rdx
    rcx = v11036;

    // 0x180ad0999: neg rcx
    rcx = t245;

    // 0x180ad09a0: add rcx, r15
    rcx = v11048;

    // 0x180ad09a3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9962;

    // 0x180ad09aa: sub r14, r11
    r14 = t246;

    // 0x180ad09ad: imul r14, rbx
    r14 = v11086;

    // 0x180ad09b1: sub r9, r11
    r9 = t247;

    // 0x180ad09b4: sub r9, r14
    r9 = t248;

    // 0x180ad09b7: imul r9, rsi
    r9 = v11106;

    // 0x180ad09bb: mov rdx, rsi
    rdx = v10558;

    // 0x180ad09be: add r9, r14
    r9 = t249;

    // 0x180ad09c1: add r11, r9
    r11 = t250;

    // 0x180ad09c4: mov rsi, r11
    rsi = v11128;

    // 0x180ad09c7: mov r11, r13
    r11 = v10694;

    // 0x180ad09ca: or r11, r12
    r11 = v10667;

    // 0x180ad09cd: neg r9
    r9 = t251;

    // 0x180ad09d4: add r9, rsi
    r9 = v11136;

    // 0x180ad09d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8819;

    // 0x180ad09de: imul r10, rsi
    r10 = v11167;

    // 0x180ad09f3: sub rax, rsi
    rax = t252;

    // 0x180ad0a04: add rax, r11
    rax = t253;

    // 0x180ad0a0b: add r15, rax
    r15 = v11179;

    // 0x180ad0a0e: sub r11, rax
    r11 = v11197;

    // 0x180ad0a15: add r11, r15
    r11 = v11213;

    // 0x180ad0a31: or r15, qword ptr [rbp - 0x118]
    r15 = v8354;

    // 0x180ad0a38: or r15, qword ptr [rbp - 0x18]
    r15 = v9394;

    // 0x180ad0a3c: or r15, qword ptr [rbp - 0x10]
    r15 = v9526;

    // 0x180ad0a40: or r15, r13
    r15 = v10694;

    // 0x180ad0a43: or r15, rdx
    r15 = v11118;

    // 0x180ad0a46: imul r15, r14
    r15 = v11243;

    // 0x180ad0a4a: mov rax, qword ptr [rbp - 0x38]
    rax = v10612;

    // 0x180ad0a51: mov r15, qword ptr [rbp - 0x28]
    r15 = v9975;

    // 0x180ad0a55: mov r10, qword ptr [rbp - 0x58]
    r10 = v10925;

    // 0x180ad0a59: sub r15, r10
    r15 = t254;

    // 0x180ad0a66: add r14, r15
    r14 = t255;

    // 0x180ad0a69: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9502;

    // 0x180ad0a84: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7681;

    // 0x180ad0a88: mov r15, qword ptr [rbp - 0x20]
    r15 = v10307;

    // 0x180ad0a8f: mov r15, qword ptr [rbp - 0x60]
    r15 = v10713;

    // 0x180ad0abe: mov r11, rdx
    r11 = v11358;

    // 0x180ad0ac1: setne cl
    rcx = t256;

    // 0x180ad0ac4: or cl, bl
    rcx = t256;

    // 0x180ad0ac6: and cl, sil
    rcx = t256;

    // 0x180ad0acc: or rcx, r13
    rcx = v11470;

    // 0x180ad0acf: imul rcx, r14
    rcx = v11325;

    // 0x180ad0ae0: add rdx, rcx
    rdx = t257;

    // 0x180ad0af4: mov r8, qword ptr [rbp - 0x108]
    r8 = v8717;

    // 0x180ad0afb: imul rcx, r8
    rcx = t258;

    // 0x180ad0b09: add rax, rcx
    rax = t259;

    // 0x180ad0b0c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9061;

    // 0x180ad0b13: imul rax, rdx
    rax = v11522;

    // 0x180ad0b17: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9988;

    // 0x180ad0b30: add rsi, rdi
    rsi = v11536;

    // 0x180ad0b33: mov r9, qword ptr [rbp - 0x28]
    r9 = v9975;

    // 0x180ad0b37: sub r9, rdi
    r9 = v11556;

    // 0x180ad0b48: add r9, rdi
    r9 = v11558;

    // 0x180ad0b4f: add rsi, r9
    rsi = v11580;

    // 0x180ad0b52: sub rdi, r9
    rdi = v11568;

    // 0x180ad0b59: add rdi, rsi
    rdi = v11584;

    // 0x180ad0b6d: add rdx, qword ptr [rbp - 0x110]
    rdx = t260;

    // 0x180ad0b74: imul rdx, r8
    rdx = t261;

    // 0x180ad0b78: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9595;

    // 0x180ad0b7f: sub rdi, rdx
    rdi = t262;

    // 0x180ad0b8c: add rsi, rdi
    rsi = t263;

    // 0x180ad0b8f: mov r8, qword ptr [rbp - 0x10]
    r8 = v9526;

    // 0x180ad0b97: add rsi, rdx
    rsi = v11633;

    // 0x180ad0ba4: sub rdx, rsi
    rdx = t264;

    // 0x180ad0ba7: add rsi, qword ptr [rbp - 0x30]
    rsi = t265;

    // 0x180ad0bb5: add rdi, rsi
    rdi = t266;

    // 0x180ad0bb8: mov r9, qword ptr [rbp - 0x80]
    r9 = v9878;

    // 0x180ad0bc0: add rdi, rdx
    rdi = v11691;

    // 0x180ad0bca: sub rcx, rax
    rcx = t267;

    // 0x180ad0bd7: add rdx, rcx
    rdx = t268;

    // 0x180ad0bdf: sub rcx, rdx
    rcx = v11724;

    // 0x180ad0bec: add rsi, rcx
    rsi = t269;

    // 0x180ad0bf3: sub rcx, rsi
    rcx = v11746;

    // 0x180ad0bf6: mov r8, rsi
    r8 = v11764;

    // 0x180ad0c03: add rsi, rcx
    rsi = t270;

    // 0x180ad0c0a: sub rcx, rsi
    rcx = v11768;

    // 0x180ad0c17: add rdi, rcx
    rdi = t271;

    // 0x180ad0c1f: add rax, qword ptr [rbp - 0x120]
    rax = t272;

    // 0x180ad0c26: add rax, rdx
    rax = v11814;

    // 0x180ad0c29: add rax, r8
    rax = v11822;

    // 0x180ad0c2c: add rax, rsi
    rax = v11830;

    // 0x180ad0c2f: add rax, rdi
    rax = v11838;

    // 0x180ad0c3c: add rcx, rax
    rcx = t273;

    // 0x180ad0c3f: add rcx, qword ptr [rbp - 0x20]
    rcx = t274;

    // 0x180ad0c43: mov r12, r11
    r12 = v11452;

    // 0x180ad0c4d: pop rbp
    rbp = v7757;

    // 0x1803ae94c: mov rsp, r12
    rsp = v11872;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11373;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10800;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10913;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6693;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11076;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11159;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11233;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11303;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11493;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11604;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v11928;

    // 0x180185f4a: mov rdi, rcx
    rdi = v11914;

    // 0x180185f57: mov r15, rcx
    r15 = v11914;

    // 0x180185f5a: imul r15, r14
    r15 = t275;

    // 0x180185f5e: mov r13, r15
    r13 = v12078;

    // 0x180185f61: shr r13, 0x20
    r13 = t276;

    // 0x180185f65: mov rbx, r15
    rbx = v12078;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t277;

    // 0x180185f6c: mov r12, r13
    r12 = v12084;

    // 0x180185f6f: mov ecx, ebx
    rcx = t278;

    // 0x180185f71: shr r12, cl
    r12 = t279;

    // 0x180185f74: xor r12, r15
    r12 = t280;

    // 0x180185f77: imul r12, r14
    r12 = t281;

    // 0x180185f7b: xor r12, rdi
    r12 = t282;

    // 0x180185f7e: shl rsi, 9
    rsi = t283;

    // 0x180185f82: or rsi, r8
    rsi = t284;

    // 0x180185f97: mov ecx, ebx
    rcx = t285;

    // 0x180185f99: shr r13, cl
    r13 = t286;

    // 0x180185f9c: xor r15, r13
    r15 = t287;

    // 0x180185f9f: imul r15, r14
    r15 = t288;

    // 0x180185fa3: xor r15, rdi
    r15 = t289;

    // 0x180185fb0: imul rax, r12
    rax = t290;

    // 0x180185fbb: neg rax
    rax = t291;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t292;

    // 0x180185fd7: neg rax
    rax = t293;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t294;

    // 0x180185ff3: neg rax
    rax = t295;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t296;

    // 0x18018600f: neg rax
    rax = t297;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t298;

    // 0x18018602e: xor r8, rdi
    r8 = t299;

    // 0x180186031: xor r8, rax
    r8 = t300;

    // 0x18018603e: imul rax, r12
    rax = t301;

    // 0x180186049: sub r9, rax
    r9 = t302;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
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
    *(uint8_t*)0x7fff001fee7f = t310;
    *(uint8_t*)0x7fff001fee7e = t311;
    *(uint8_t*)0x7fff001fee7d = t312;
    *(uint8_t*)0x7fff001fee7c = t313;
    *(uint8_t*)0x7fff001fee7b = t314;
    *(uint8_t*)0x7fff001fee7a = t315;
    *(uint8_t*)0x7fff001fee79 = t316;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001feebf = t324;
    *(uint8_t*)0x7fff001feebe = t325;
    *(uint8_t*)0x7fff001feebd = t326;
    *(uint8_t*)0x7fff001feebc = t327;
    *(uint8_t*)0x7fff001feebb = t328;
    *(uint8_t*)0x7fff001feeba = t329;
    *(uint8_t*)0x7fff001feeb9 = t330;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t331;
    *(uint8_t*)0x7fff001feec6 = t332;
    *(uint8_t*)0x7fff001feec5 = t333;
    *(uint8_t*)0x7fff001feec4 = t334;
    *(uint8_t*)0x7fff001feec3 = t335;
    *(uint8_t*)0x7fff001feec2 = t336;
    *(uint8_t*)0x7fff001feec1 = t337;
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
    *(uint8_t*)0x7fff001feee7 = t338;
    *(uint8_t*)0x7fff001feee6 = t339;
    *(uint8_t*)0x7fff001feee5 = t340;
    *(uint8_t*)0x7fff001feee4 = t341;
    *(uint8_t*)0x7fff001feee3 = t342;
    *(uint8_t*)0x7fff001feee2 = t343;
    *(uint8_t*)0x7fff001feee1 = t344;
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
    *(uint8_t*)0x7fff001feeff = t345;
    *(uint8_t*)0x7fff001feefe = t346;
    *(uint8_t*)0x7fff001feefd = t347;
    *(uint8_t*)0x7fff001feefc = t348;
    *(uint8_t*)0x7fff001feefb = t349;
    *(uint8_t*)0x7fff001feefa = t350;
    *(uint8_t*)0x7fff001feef9 = t351;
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
    *(uint8_t*)0x7fff001fef0f = t352;
    *(uint8_t*)0x7fff001fef0e = t353;
    *(uint8_t*)0x7fff001fef0d = t354;
    *(uint8_t*)0x7fff001fef0c = t355;
    *(uint8_t*)0x7fff001fef0b = t356;
    *(uint8_t*)0x7fff001fef0a = t357;
    *(uint8_t*)0x7fff001fef09 = t358;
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
    *(uint8_t*)0x7fff001fef37 = t359;
    *(uint8_t*)0x7fff001fef36 = t360;
    *(uint8_t*)0x7fff001fef35 = t361;
    *(uint8_t*)0x7fff001fef34 = t362;
    *(uint8_t*)0x7fff001fef33 = t363;
    *(uint8_t*)0x7fff001fef32 = t364;
    *(uint8_t*)0x7fff001fef31 = t365;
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
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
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
    *(uint8_t*)0x7fff001fef7f = t373;
    *(uint8_t*)0x7fff001fef7e = t374;
    *(uint8_t*)0x7fff001fef7d = t375;
    *(uint8_t*)0x7fff001fef7c = t376;
    *(uint8_t*)0x7fff001fef7b = t377;
    *(uint8_t*)0x7fff001fef7a = t378;
    *(uint8_t*)0x7fff001fef79 = t379;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t380;
    *(uint8_t*)0x7fff001fefbe = t381;
    *(uint8_t*)0x7fff001fefbd = t382;
    *(uint8_t*)0x7fff001fefbc = t383;
    *(uint8_t*)0x7fff001fefbb = t384;
    *(uint8_t*)0x7fff001fefba = t385;
    *(uint8_t*)0x7fff001fefb9 = t386;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d5b16: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18122cb42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18122cb53: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ae35c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t380;
    *(uint8_t*)0x7fff001fee36 = t381;
    *(uint8_t*)0x7fff001fee35 = t382;
    *(uint8_t*)0x7fff001fee34 = t383;
    *(uint8_t*)0x7fff001fee33 = t384;
    *(uint8_t*)0x7fff001fee32 = t385;
    *(uint8_t*)0x7fff001fee31 = t386;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ae35db: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180ae35f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x466a5eafc9770726;

    // 0x180ae3602: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2826;

    // 0x180ae36ae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2885;

    // 0x180ae36da: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3059;

    // 0x180ae3702: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x180ae374b: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3204;

    // 0x180ae3779: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3226;

    // 0x180ae3782: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x1e;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0x4e;
    *(uint8_t*)0x7fff001fecf4 = 0x61;
    *(uint8_t*)0x7fff001fecf3 = 0x1c;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0x64;
    *(uint64_t*)0x7fff001fecf0 = v3254;

    // 0x180ae378d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3273;

    // 0x180ae3799: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t387;
    *(uint8_t*)0x7fff001fed3e = t388;
    *(uint8_t*)0x7fff001fed3d = t389;
    *(uint8_t*)0x7fff001fed3c = t390;
    *(uint8_t*)0x7fff001fed3b = t391;
    *(uint8_t*)0x7fff001fed3a = t392;
    *(uint8_t*)0x7fff001fed39 = t393;
    *(uint64_t*)0x7fff001fed38 = v3286;

    // 0x180ae37a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t394;
    *(uint8_t*)0x7fff001fed26 = t395;
    *(uint8_t*)0x7fff001fed25 = t396;
    *(uint8_t*)0x7fff001fed24 = t397;
    *(uint8_t*)0x7fff001fed23 = t398;
    *(uint8_t*)0x7fff001fed22 = t399;
    *(uint8_t*)0x7fff001fed21 = t400;
    *(uint64_t*)0x7fff001fed20 = v3299;

    // 0x180ae37b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t401;
    *(uint8_t*)0x7fff001fed1e = t402;
    *(uint8_t*)0x7fff001fed1d = t403;
    *(uint8_t*)0x7fff001fed1c = t404;
    *(uint8_t*)0x7fff001fed1b = t405;
    *(uint8_t*)0x7fff001fed1a = t406;
    *(uint8_t*)0x7fff001fed19 = t407;
    *(uint64_t*)0x7fff001fed18 = v3312;

    // 0x180ae37c3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t408;
    *(uint8_t*)0x7fff001fed2e = t409;
    *(uint8_t*)0x7fff001fed2d = t410;
    *(uint8_t*)0x7fff001fed2c = t411;
    *(uint8_t*)0x7fff001fed2b = t412;
    *(uint8_t*)0x7fff001fed2a = t413;
    *(uint8_t*)0x7fff001fed29 = t414;
    *(uint64_t*)0x7fff001fed28 = v3325;

    // 0x180ae37d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v3338;

    // 0x180ae37de: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t422;
    *(uint8_t*)0x7fff001fed0e = t423;
    *(uint8_t*)0x7fff001fed0d = t424;
    *(uint8_t*)0x7fff001fed0c = t425;
    *(uint8_t*)0x7fff001fed0b = t426;
    *(uint8_t*)0x7fff001fed0a = t427;
    *(uint8_t*)0x7fff001fed09 = t428;
    *(uint64_t*)0x7fff001fed08 = v3351;

    // 0x180ae37e9: mov qword ptr [rdx + r13], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae380e: movups xmmword ptr [rdx + r13], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x180ae384e: mov qword ptr [rdx + r13], rdi
    *(uint64_t*)0x7fff001fedc0 = v3465;

    // 0x180ae3862: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180ae38b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xec8559511dac5a5e;

    // 0x180ae38c1: mov qword ptr [r12 + r13], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae38d8: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3584;

    // 0x180ae3955: mov dword ptr [rbp - 0x54], r15d
    *(uint32_t*)0x7fff001feddc = 0xb812bc7c;

    // 0x180ae3965: mov qword ptr [r8 + r12], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae39a0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3859;

    // 0x180ae39a8: mov qword ptr [r8 + r12], rsi
    *(uint64_t*)0x7fff001fedc0 = v3859;

    // 0x180ae39cd: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3808;

    // 0x180ae39d1: mov qword ptr [r8 + r12], rbx
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180ae3a5b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4099;

    // 0x180ae3a7c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4137;

    // 0x180ae3a8d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x180ae3af8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4267;

    // 0x180ae3b4f: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4366;

    // 0x180ae3c0a: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4577;

    // 0x180ae3c30: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4620;

    // 0x180ae3c38: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v4635;

    // 0x180ae3c43: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v4650;

    // 0x180ae3c4e: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v4665;

    // 0x180ae3c5d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4682;

    // 0x180ae3c65: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v4697;

    // 0x180ae3cc2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdb6ad29a6873d340;

    // 0x180ae3cfb: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x180ae3d02: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4882;

    // 0x180ae3d13: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4911;

    // 0x180ae3de9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5154;

    // 0x180ae3e43: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5243;

    // 0x180ae3e56: mov qword ptr [rbx + rcx], r9
    *(uint64_t*)0x7fff001fedc0 = v5258;

    // 0x180ae3e71: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae3e82: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5314;

    // 0x180ae3eb5: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5383;

    // 0x180ae3fc9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6a77791db1346ea3;

    // 0x180ae3fdc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5716;

    // 0x180ae4015: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v5411;

    // 0x180ae412a: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6117;

    // 0x180ae4137: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6146;

    // 0x180ae41fe: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6380;

    // 0x180ae420e: mov edx, edi
    *(bytes<0>*)<sym> = t429;

    // 0x180ae4210: and edx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x180ae4212: lea ecx, [rdi + 4]
    *(bytes<0>*)<sym> = t431;

    // 0x180ae4215: and ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x180ae4221: mov edi, esi
    *(bytes<0>*)<sym> = t433;

    // 0x180ae4223: and edi, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180ae4225: cmp ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x180ae4227: adc esi, 0
    *(bytes<0>*)<sym> = t436;

    // 0x180ae4231: mov word ptr [rdx + r9], r14w
    *(uint16_t*)0x7fff001fedc0 = 0xbc7c;

    // 0x180ae4236: and eax, esi
    *(bytes<0>*)<sym> = t437;

    // 0x180ae4243: cmp eax, edi
    *(bytes<0>*)<sym> = t438;

    // 0x180ae4257: movzx ecx, r8w
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x180ae42a8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6378;

    // 0x180ae4330: mov qword ptr [rdi], r9
    *(uint64_t*)0x7fff001fee40 = v6751;

    // 0x180ae4333: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v6677;

    // 0x180ae4337: mov qword ptr [rdi + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t448;
    *(uint8_t*)0x7fff001feee6 = t449;
    *(uint8_t*)0x7fff001feee5 = t450;
    *(uint8_t*)0x7fff001feee4 = t451;
    *(uint8_t*)0x7fff001feee3 = t452;
    *(uint8_t*)0x7fff001feee2 = t453;
    *(uint8_t*)0x7fff001feee1 = t454;
    *(uint64_t*)0x7fff001feee0 = v6693;

    // 0x180ae4372: mov qword ptr [r8 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6843;

    // 0x180ae438e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6866;

    // 0x180ae43b1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t455;
    *(uint8_t*)0x7fff001fedee = t456;
    *(uint8_t*)0x7fff001feded = t457;
    *(uint8_t*)0x7fff001fedec = t458;
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint64_t*)0x7fff001fede8 = v6903;

    // 0x180ae43c2: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t462;

    // 0x180ae43c6: add edi, 0x9571e315
    *(bytes<0>*)<sym> = t463;

    // 0x180ae43e7: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6967;

    // 0x180ae4450: mov ecx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x180ae4453: and ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x180ae445b: lea esi, [rdx + r14]
    *(bytes<0>*)<sym> = t466;

    // 0x180ae445f: add esi, 0xf8ec7123
    *(bytes<0>*)<sym> = t467;

    // 0x180ae4465: and esi, eax
    *(bytes<0>*)<sym> = t468;

    // 0x180ae4467: add qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6967;

    // 0x180ae4471: shr r8d, 0x11
    *(bytes<0>*)<sym> = t469;

    // 0x180ae4478: cmp esi, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x180ae447e: shl edx, 0x11
    *(bytes<0>*)<sym> = t471;

    // 0x180ae4481: or edx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x180ae44f9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7325;

    // 0x180ae45ec: mov qword ptr [r9 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7607;

    // 0x180ae4611: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7662;

    // 0x180acff24: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v7757;

    // 0x180acff37: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t480;
    *(uint8_t*)0x7fff001feda6 = t481;
    *(uint8_t*)0x7fff001feda5 = t482;
    *(uint8_t*)0x7fff001feda4 = t483;
    *(uint8_t*)0x7fff001feda3 = t484;
    *(uint8_t*)0x7fff001feda2 = t485;
    *(uint8_t*)0x7fff001feda1 = t486;
    *(uint64_t*)0x7fff001feda0 = v7784;

    // 0x180acff4e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v7681;

    // 0x180acff71: cmp rcx, rax
    *(bytes<0>*)<sym> = t487;

    // 0x180acff74: adc edi, -1
    *(bytes<0>*)<sym> = t488;

    // 0x180acff8d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7797;

    // 0x180ad008c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t489;
    *(uint8_t*)0x7fff001fee06 = t490;
    *(uint8_t*)0x7fff001fee05 = t491;
    *(uint8_t*)0x7fff001fee04 = t492;
    *(uint8_t*)0x7fff001fee03 = t493;
    *(uint8_t*)0x7fff001fee02 = t494;
    *(uint8_t*)0x7fff001fee01 = t495;
    *(uint64_t*)0x7fff001fee00 = v7863;

    // 0x180ad00b2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8256;

    // 0x180ad00bd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t496;
    *(uint8_t*)0x7fff001fee0e = t497;
    *(uint8_t*)0x7fff001fee0d = t498;
    *(uint8_t*)0x7fff001fee0c = t499;
    *(uint8_t*)0x7fff001fee0b = t500;
    *(uint8_t*)0x7fff001fee0a = t501;
    *(uint8_t*)0x7fff001fee09 = t502;
    *(uint64_t*)0x7fff001fee08 = v8269;

    // 0x180ad00ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeeb277026f3c23b5;

    // 0x180ad00d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ad00df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeeb277026f3c23b6;

    // 0x180ad00f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69016b2e6786b38;

    // 0x180ad0108: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69016b2e6786b37;

    // 0x180ad0111: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8354;

    // 0x180ad01f6: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v8606;

    // 0x180ad023d: cmp r15, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x180ad0248: and ecx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x180ad0272: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t505;
    *(uint8_t*)0x7fff001fed2e = t506;
    *(uint8_t*)0x7fff001fed2d = t507;
    *(uint8_t*)0x7fff001fed2c = t508;
    *(uint8_t*)0x7fff001fed2b = t509;
    *(uint8_t*)0x7fff001fed2a = t510;
    *(uint8_t*)0x7fff001fed29 = t511;
    *(uint64_t*)0x7fff001fed28 = v8717;

    // 0x180ad0282: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t512;
    *(uint8_t*)0x7fff001fed16 = t513;
    *(uint8_t*)0x7fff001fed15 = t514;
    *(uint8_t*)0x7fff001fed14 = t515;
    *(uint8_t*)0x7fff001fed13 = t516;
    *(uint8_t*)0x7fff001fed12 = t517;
    *(uint8_t*)0x7fff001fed11 = t518;
    *(uint64_t*)0x7fff001fed10 = v8762;

    // 0x180ad028c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8781;

    // 0x180ad029c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba4ab1de44a03618;

    // 0x180ad02aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xb4;
    *(uint8_t*)0x7fff001fed36 = 0x1e;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0x1d;
    *(uint8_t*)0x7fff001fed33 = 0x26;
    *(uint8_t*)0x7fff001fed32 = 0x1e;
    *(uint8_t*)0x7fff001fed31 = 0xcf;
    *(uint64_t*)0x7fff001fed30 = v8819;

    // 0x180ad0330: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8947;

    // 0x180ad033e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t519;
    *(uint8_t*)0x7fff001fed26 = t520;
    *(uint8_t*)0x7fff001fed25 = t521;
    *(uint8_t*)0x7fff001fed24 = t522;
    *(uint8_t*)0x7fff001fed23 = t523;
    *(uint8_t*)0x7fff001fed22 = t524;
    *(uint8_t*)0x7fff001fed21 = t525;
    *(uint64_t*)0x7fff001fed20 = v8977;

    // 0x180ad034e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8997;

    // 0x180ad037b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9048;

    // 0x180ad0385: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9061;

    // 0x180ad0431: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe4;
    *(uint8_t*)0x7fff001fed4e = 0xf9;
    *(uint8_t*)0x7fff001fed4d = 0xf5;
    *(uint8_t*)0x7fff001fed4c = 0x41;
    *(uint8_t*)0x7fff001fed4b = 0x69;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v9248;

    // 0x180ad0452: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x73;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0x32;
    *(uint8_t*)0x7fff001fed44 = 0xa3;
    *(uint8_t*)0x7fff001fed43 = 0x26;
    *(uint8_t*)0x7fff001fed42 = 0x46;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v9288;

    // 0x180ad0459: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8817;

    // 0x180ad0464: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9319;

    // 0x180ad046c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9334;

    // 0x180ad0470: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x91;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0x44;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0xe5;
    *(uint8_t*)0x7fff001fedc2 = 0xf8;
    *(uint8_t*)0x7fff001fedc1 = 0x95;
    *(uint64_t*)0x7fff001fedc0 = v8288;

    // 0x180ad047a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x180ad0495: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9394;

    // 0x180ad04b3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9099;

    // 0x180ad04eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x72;
    *(uint8_t*)0x7fff001fed56 = 0xa4;
    *(uint8_t*)0x7fff001fed55 = 0x5b;
    *(uint8_t*)0x7fff001fed54 = 0xc;
    *(uint8_t*)0x7fff001fed53 = 0x60;
    *(uint8_t*)0x7fff001fed52 = 0x7b;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v9502;

    // 0x180ad04ff: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9526;

    // 0x180ad0532: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd3;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0xa9;
    *(uint8_t*)0x7fff001fed3b = 0x85;
    *(uint8_t*)0x7fff001fed3a = 0xbf;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v9595;

    // 0x180ad0545: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9411;

    // 0x180ad0631: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9878;

    // 0x180ad0653: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xdb;
    *(uint8_t*)0x7fff001fee06 = 0x44;
    *(uint8_t*)0x7fff001fee05 = 0x57;
    *(uint8_t*)0x7fff001fee04 = 0x29;
    *(uint8_t*)0x7fff001fee03 = 0x91;
    *(uint8_t*)0x7fff001fee02 = 0x44;
    *(uint8_t*)0x7fff001fee01 = 0xef;
    *(uint64_t*)0x7fff001fee00 = v9910;

    // 0x180ad065b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t526;
    *(uint8_t*)0x7fff001fed8e = t527;
    *(uint8_t*)0x7fff001fed8d = t528;
    *(uint8_t*)0x7fff001fed8c = t529;
    *(uint8_t*)0x7fff001fed8b = t530;
    *(uint8_t*)0x7fff001fed8a = t531;
    *(uint8_t*)0x7fff001fed89 = t532;
    *(uint64_t*)0x7fff001fed88 = v9923;

    // 0x180ad0666: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t533;
    *(uint8_t*)0x7fff001fedde = t534;
    *(uint8_t*)0x7fff001feddd = t535;
    *(uint8_t*)0x7fff001feddc = t536;
    *(uint8_t*)0x7fff001feddb = t537;
    *(uint8_t*)0x7fff001fedda = t538;
    *(uint8_t*)0x7fff001fedd9 = t539;
    *(uint64_t*)0x7fff001fedd8 = v9936;

    // 0x180ad0671: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v9949;

    // 0x180ad067f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t547;
    *(uint8_t*)0x7fff001fed66 = t548;
    *(uint8_t*)0x7fff001fed65 = t549;
    *(uint8_t*)0x7fff001fed64 = t550;
    *(uint8_t*)0x7fff001fed63 = t551;
    *(uint8_t*)0x7fff001fed62 = t552;
    *(uint8_t*)0x7fff001fed61 = t553;
    *(uint64_t*)0x7fff001fed60 = v9962;

    // 0x180ad068d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v9975;

    // 0x180ad0698: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9988;

    // 0x180ad06a7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10003;

    // 0x180ad06c0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10020;

    // 0x180ad06cf: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x180ad0704: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001fed07 = 0x99;
    *(uint8_t*)0x7fff001fed06 = 0x7f;
    *(uint8_t*)0x7fff001fed05 = 0x11;
    *(uint8_t*)0x7fff001fed04 = 0x3f;
    *(uint8_t*)0x7fff001fed03 = 0xa3;
    *(uint8_t*)0x7fff001fed02 = 0x62;
    *(uint8_t*)0x7fff001fed01 = 0x8a;
    *(uint64_t*)0x7fff001fed00 = v10098;

    // 0x180ad0721: cmp r13, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x180ad0792: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10199;

    // 0x180ad0799: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v10307;

    // 0x180ad07c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad07cb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v10365;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t569;

    // 0x180ad0819: cmp rsi, rax
    *(bytes<0>*)<sym> = t570;

    // 0x180ad0820: cmp rsi, r10
    *(bytes<0>*)<sym> = t571;

    // 0x180ad0823: sbb edi, 0
    *(bytes<0>*)<sym> = t572;

    // 0x180ad0866: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x3;
    *(uint8_t*)0x7fff001fedf6 = 0x6a;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0x2c;
    *(uint8_t*)0x7fff001fedf3 = 0x2d;
    *(uint8_t*)0x7fff001fedf2 = 0xf;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v10582;

    // 0x180ad087e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v10612;

    // 0x180ad08b1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t573;
    *(uint8_t*)0x7fff001fedd6 = t574;
    *(uint8_t*)0x7fff001fedd5 = t575;
    *(uint8_t*)0x7fff001fedd4 = t576;
    *(uint8_t*)0x7fff001fedd3 = t577;
    *(uint8_t*)0x7fff001fedd2 = t578;
    *(uint8_t*)0x7fff001fedd1 = t579;
    *(uint64_t*)0x7fff001fedd0 = v10713;

    // 0x180ad0948: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xcb;
    *(uint8_t*)0x7fff001fedde = 0x52;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint8_t*)0x7fff001feddb = 0xdf;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v10925;

    // 0x180ad0a8c: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v11360;

    // 0x180ad0a93: mov qword ptr [rdx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v11373;

    // 0x180ad0a97: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v10800;

    // 0x180ad0a9b: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v10913;

    // 0x180ad0aa2: mov qword ptr [rdx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t608;
    *(uint8_t*)0x7fff001feefe = t609;
    *(uint8_t*)0x7fff001feefd = t610;
    *(uint8_t*)0x7fff001feefc = t611;
    *(uint8_t*)0x7fff001feefb = t612;
    *(uint8_t*)0x7fff001feefa = t613;
    *(uint8_t*)0x7fff001feef9 = t614;
    *(uint64_t*)0x7fff001feef8 = v11076;

    // 0x180ad0aa9: mov qword ptr [rdx + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t615;
    *(uint8_t*)0x7fff001fef0e = t616;
    *(uint8_t*)0x7fff001fef0d = t617;
    *(uint8_t*)0x7fff001fef0c = t618;
    *(uint8_t*)0x7fff001fef0b = t619;
    *(uint8_t*)0x7fff001fef0a = t620;
    *(uint8_t*)0x7fff001fef09 = t621;
    *(uint64_t*)0x7fff001fef08 = v11159;

    // 0x180ad0ab0: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf1;
    *(uint64_t*)0x7fff001fef30 = v11233;

    // 0x180ad0ab7: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11303;

    // 0x180ad0ae3: mov qword ptr [r11 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t622;
    *(uint8_t*)0x7fff001fef7e = t623;
    *(uint8_t*)0x7fff001fef7d = t624;
    *(uint8_t*)0x7fff001fef7c = t625;
    *(uint8_t*)0x7fff001fef7b = t626;
    *(uint8_t*)0x7fff001fef7a = t627;
    *(uint8_t*)0x7fff001fef79 = t628;
    *(uint64_t*)0x7fff001fef78 = v11493;

    // 0x180ad0b5c: mov qword ptr [r11 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11604;

    // 0x180ad0bc3: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefde = t630;
    *(uint8_t*)0x7fff001fefdd = t631;
    *(uint8_t*)0x7fff001fefdc = t632;
    *(uint8_t*)0x7fff001fefdb = t633;
    *(uint8_t*)0x7fff001fefda = t634;
    *(uint8_t*)0x7fff001fefd9 = t635;
    *(uint64_t*)0x7fff001fefd8 = v11705;

    // 0x1803ae94f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae954;

    // 0x1803ae95c: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae961;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t636;
    *(uint8_t*)0x7fff001feff6 = t637;
    *(uint8_t*)0x7fff001feff5 = t638;
    *(uint8_t*)0x7fff001feff4 = t639;
    *(uint8_t*)0x7fff001feff3 = t640;
    *(uint8_t*)0x7fff001feff2 = t641;
    *(uint8_t*)0x7fff001feff1 = t642;
    *(uint64_t*)0x7fff001feff0 = v11922;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v11926;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t650;
    *(uint8_t*)0x7fff001fefe6 = t651;
    *(uint8_t*)0x7fff001fefe5 = t652;
    *(uint8_t*)0x7fff001fefe4 = t653;
    *(uint8_t*)0x7fff001fefe3 = t654;
    *(uint8_t*)0x7fff001fefe2 = t655;
    *(uint8_t*)0x7fff001fefe1 = t656;
    *(uint64_t*)0x7fff001fefe0 = v11946;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11936;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t657;
    *(uint8_t*)0x7fff001fefd6 = t658;
    *(uint8_t*)0x7fff001fefd5 = t659;
    *(uint8_t*)0x7fff001fefd4 = t660;
    *(uint8_t*)0x7fff001fefd3 = t661;
    *(uint8_t*)0x7fff001fefd2 = t662;
    *(uint8_t*)0x7fff001fefd1 = t663;
    *(uint64_t*)0x7fff001fefd0 = v11942;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t664;
    *(uint8_t*)0x7fff001fefce = t665;
    *(uint8_t*)0x7fff001fefcd = t666;
    *(uint8_t*)0x7fff001fefcc = t667;
    *(uint8_t*)0x7fff001fefcb = t668;
    *(uint8_t*)0x7fff001fefca = t669;
    *(uint8_t*)0x7fff001fefc9 = t670;
    *(uint64_t*)0x7fff001fefc8 = v11900;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf1;
    *(uint64_t*)0x7fff001fefc0 = v11934;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;
```
