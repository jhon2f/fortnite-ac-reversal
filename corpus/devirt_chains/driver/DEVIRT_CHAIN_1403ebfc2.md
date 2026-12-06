# Devirtualized pseudocode — chain driver_1403ebfc2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ebfc2` |
| seed | `0x127b54fd13ec0173` |
| insns_emulated | `3841` |
| expected_insns | `1265` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1193 |
| raw mem_writes | 6381 |
| stmts after lifting | 2630 |
| constant-only writes before fold | 1536 |
| constant-only writes after fold  | 1536 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 831 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13a6
```

## CSE common sub-expressions

```
    t1 = (v3392 ^ v3390)
    t2 = (v3394 * v3390)
    t3 = (v3405 >> 0x3c)
    t4 = (v3414 >> 0x20)
    t5 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
    t6 = (v3423 ^ v3401)
    t7 = (v3430 * v3390)
    t8 = (v3443 ^ v3441)
    t9 = (v3445 * v3441)
   t10 = (v3456 >> 0x3c)
   t11 = (v3465 >> 0x20)
   t12 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t13 = (v3474 ^ v3452)
   t14 = (v3481 * v3441)
   t15 = (v3488 ^ v3437)
   t16 = concat(0x0, ((v3534 == 1) ? 0x1 : 0x0))
   t17 = (v3551 ^ v3549)
   t18 = (v3564 * v3549)
   t19 = (v3575 >> 0x3c)
   t20 = (v3584 >> 0x20)
   t21 = (v3586 >> (zext<64>(extract<7:0>(v3577)) & 0x3f))
   t22 = (v3593 ^ v3571)
   t23 = (v3600 * v3549)
   t24 = (v3607 ^ v3437)
   t25 = concat(0xd43058ede8b734, ((v3637 == 1) ? 0x1 : 0x0))
   t26 = (v3388 ^ v3645)
   t27 = (v3647 * v3645)
   t28 = (v3658 >> 0x3c)
   t29 = (v3667 >> 0x20)
   t30 = (v3669 >> (zext<64>(extract<7:0>(v3660)) & 0x3f))
   t31 = (v3676 ^ v3654)
   t32 = (v3683 * v3645)
   t33 = zext<?>(v3694)
   t34 = concat(extract<63:8>(v3695), (((v3534 == 1) ? 0x1 : 0x0) & ((v3637 == 1) ? 0x1 : 0x0)))
   t35 = concat(extract<63:8>(v3695), 0x0)
   t36 = (v3690 ^ v3437)
   t37 = concat(0x0, ((v3733 == 1) ? 0x1 : 0x0))
   t38 = (v5151 + v5143)
   t39 = (v5153 - v4070)
   t40 = (v5161 - v5137)
   t41 = (v5185 - v5220)
   t42 = (v5201 + v5220)
   t43 = (v5549 ^ v5545)
   t44 = (v5551 * v5545)
   t45 = (v5562 >> 0x3c)
   t46 = (v5571 >> 0x20)
   t47 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t48 = (v5589 ^ v5587)
   t49 = (v5593 * v5587)
   t50 = (v5604 >> 0x3c)
   t51 = (v5613 >> 0x20)
   t52 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t53 = (v5580 ^ v5558)
   t54 = (v5629 * v5545)
   t55 = (v5622 ^ v5600)
   t56 = (v5640 * v5587)
   t57 = (v5636 ^ v5647)
   t58 = (v5658 + v5651)
   t59 = (v5670 ^ v5668)
   t60 = (v5672 * v5668)
   t61 = (v5683 >> 0x3c)
   t62 = (v5692 >> 0x20)
   t63 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
   t64 = (v5701 ^ v5679)
   t65 = (v5708 * v5668)
   t66 = (v5715 ^ v5647)
   t67 = (v5726 ^ v5719)
   t68 = (v5737 ^ v5735)
   t69 = (v5739 * v5735)
   t70 = (v5750 >> 0x3c)
   t71 = (v5759 >> 0x20)
   t72 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t73 = (v5768 ^ v5746)
   t74 = (v5775 * v5735)
   t75 = (v5782 ^ v5647)
   t76 = (v5793 ^ v5786)
   t77 = (v5795 | v5728)
   t78 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t79 = (v5820 ^ v5818)
   t80 = (v5822 * v5818)
   t81 = (v5833 >> 0x3c)
   t82 = (v5842 >> 0x20)
   t83 = (v5844 >> (zext<64>(extract<7:0>(v5835)) & 0x3f))
   t84 = (v5851 ^ v5829)
   t85 = (v5858 * v5818)
   t86 = (v5865 ^ v5647)
   t87 = concat(0x0, ((v5891 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5895)
   t89 = (v5896 * v5660)
   t90 = (v6177 - v5943)
   t91 = (v6179 + 0x5fd1e)
   t92 = (v5943 + v6664)
   t93 = (v5943 + v6335)
   t94 = (v6687 - v6679)
   t95 = (v6697 + v6689)
   t96 = (v6743 - v6735)
   t97 = (v6837 - v6735)
   t98 = (v6839 - v6753)
   t99 = (v6855 + v6847)
  t100 = (v6896 ^ v6894)
  t101 = (v6898 * v6894)
  t102 = (v6909 >> 0x3c)
  t103 = (v6918 >> 0x20)
  t104 = (v6920 >> (zext<64>(extract<7:0>(v6911)) & 0x3f))
  t105 = (v6940 - v6735)
  t106 = (v6942 - v6938)
  t107 = (v6927 ^ v6905)
  t108 = (v6958 * v6894)
  t109 = (v6965 ^ v3437)
  t110 = (v6987 - v6735)
  t111 = (v6989 - v6753)
  t112 = (v7027 + v7019)
  t113 = (v6335 + v6666)
  t114 = (v7045 + v6938)
  t115 = (v7069 + v7061)
  t116 = (v7106 * v7108)
  t117 = (v7140 * v7138)
  t118 = (v7142 + v7110)
  t119 = (v7134 * v7104)
  t120 = (v7158 * v7108)
  t121 = (v7166 + v7160)
  t122 = (v7181 + v7173)
  t123 = (v7191 + v7160)
  t124 = (v7201 * v7108)
  t125 = (v7108 * v7138)
  t126 = (v7183 + v7154)
  t127 = (v7154 - v7221)
  t128 = (v7193 + v7225)
  t129 = (v7203 + v7225)
  t130 = (v7207 + v7225)
  t131 = (v7221 + v7146)
  t132 = (v7357 * v7359)
  t133 = zext<?>(v7385)
  t134 = (v7383 - v4154)
  t135 = (v7417 * v7415)
  t136 = (v7419 + v7361)
  t137 = (v7411 * v7355)
  t138 = (v7435 * v7359)
  t139 = (v7359 * v7415)
  t140 = (v7437 + v7431)
  t141 = (v7441 + v7431)
  t142 = (v7652 - v7654)
  t143 = (v7668 - v7632)
  t144 = (v7670 - v7664)
  t145 = (v7697 + v7654)
  t146 = (v7770 * v7772)
  t147 = (v7772 - v7742)
  t148 = (v7774 - v7742)
  t149 = (v7794 + v7820)
  t150 = (v7810 - v7820)
  t151 = (v7802 - v7820)
  t152 = -(v7386)
  t153 = (v7386 + v7924)
  t154 = -(v7928)
  t155 = (v7914 - v7952)
  t156 = (v7976 + v7990)
  t157 = (v7978 - v7990)
  t158 = (v7960 - v7990)
  t159 = (v7686 + v7664)
  t160 = (v8065 + v7632)
  t161 = (v8103 + v8113)
  t162 = (v8105 - v8113)
  t163 = (v8131 + v8123)
  t164 = (v8212 * v8214)
  t165 = (v8214 - v8186)
  t166 = (v8216 - v8186)
  t167 = (v8236 + v8262)
  t168 = (v8252 - v8262)
  t169 = (v8244 - v8262)
  t170 = (v8361 * v8363)
  t171 = (v8363 - v8353)
  t172 = (v8365 - v8353)
  t173 = (v8383 - v8379)
  t174 = (v8369 - v8379)
  t175 = (v8379 + v8353)
  t176 = zext<?>(v8536)
  t177 = concat(extract<63:8>(v8537), (((v3733 == 1) ? 0x1 : 0x0) & ((v3637 == 1) ? 0x1 : 0x0)))
  t178 = (v8651 * v8653)
  t179 = (v8665 * v8663)
  t180 = (v8667 + v8655)
  t181 = (v8679 * v8653)
  t182 = (v8681 + v3897)
  t183 = (v8659 * v8649)
  t184 = (v8685 + v8693)
  t185 = (v8671 + v8709)
  t186 = (v8705 - v8709)
  t187 = (v8663 * v8653)
  t188 = (v8733 * v8653)
  t189 = (v8729 + v8721)
  t190 = (v8735 + v8721)
  t191 = (v8908 + v6969)
  t192 = (v9006 + v8998)
  t193 = (v9075 + v6666)
  t194 = (v9268 + v7085)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = (v3512 - v3519)
  t280 = extract<63:56>(v3388)
  t281 = extract<55:48>(v3388)
  t282 = extract<47:40>(v3388)
  t283 = extract<39:32>(v3388)
  t284 = extract<31:24>(v3388)
  t285 = extract<23:16>(v3388)
  t286 = extract<15:8>(v3388)
  t287 = extract<63:56>(v3437)
  t288 = extract<55:48>(v3437)
  t289 = extract<47:40>(v3437)
  t290 = extract<39:32>(v3437)
  t291 = extract<31:24>(v3437)
  t292 = extract<23:16>(v3437)
  t293 = extract<15:8>(v3437)
  t294 = (v3611 - v3629)
  t295 = ((v3637 == 1) ? 0x1 : 0x0)
  t296 = extract<31:0>(v3536)
  t297 = (v3711 - v3718)
  t298 = ((v3733 == 1) ? 0x1 : 0x0)
  t299 = extract<31:0>(v3735)
  t300 = extract<63:56>(v3843)
  t301 = extract<55:48>(v3843)
  t302 = extract<47:40>(v3843)
  t303 = extract<39:32>(v3843)
  t304 = extract<31:24>(v3843)
  t305 = extract<23:16>(v3843)
  t306 = extract<15:8>(v3843)
  t307 = extract<63:56>(v3871)
  t308 = extract<55:48>(v3871)
  t309 = extract<47:40>(v3871)
  t310 = extract<39:32>(v3871)
  t311 = extract<31:24>(v3871)
  t312 = extract<23:16>(v3871)
  t313 = extract<15:8>(v3871)
  t314 = extract<63:56>(v3884)
  t315 = extract<55:48>(v3884)
  t316 = extract<47:40>(v3884)
  t317 = extract<39:32>(v3884)
  t318 = extract<31:24>(v3884)
  t319 = extract<23:16>(v3884)
  t320 = extract<15:8>(v3884)
  t321 = extract<63:56>(v3899)
  t322 = extract<55:48>(v3899)
  t323 = extract<47:40>(v3899)
  t324 = extract<39:32>(v3899)
  t325 = extract<31:24>(v3899)
  t326 = extract<23:16>(v3899)
  t327 = extract<15:8>(v3899)
  t328 = extract<63:56>(v3912)
  t329 = extract<55:48>(v3912)
  t330 = extract<47:40>(v3912)
  t331 = extract<39:32>(v3912)
  t332 = extract<31:24>(v3912)
  t333 = extract<23:16>(v3912)
  t334 = extract<15:8>(v3912)
  t335 = extract<63:56>(v3938)
  t336 = extract<55:48>(v3938)
  t337 = extract<47:40>(v3938)
  t338 = extract<39:32>(v3938)
  t339 = extract<31:24>(v3938)
  t340 = extract<23:16>(v3938)
  t341 = extract<15:8>(v3938)
  t342 = extract<63:56>(v3951)
  t343 = extract<55:48>(v3951)
  t344 = extract<47:40>(v3951)
  t345 = extract<39:32>(v3951)
  t346 = extract<31:24>(v3951)
  t347 = extract<23:16>(v3951)
  t348 = extract<15:8>(v3951)
  t349 = extract<63:56>(v3964)
  t350 = extract<55:48>(v3964)
  t351 = extract<47:40>(v3964)
  t352 = extract<39:32>(v3964)
  t353 = extract<31:24>(v3964)
  t354 = extract<23:16>(v3964)
  t355 = extract<15:8>(v3964)
  t356 = extract<63:56>(v4003)
  t357 = extract<55:48>(v4003)
  t358 = extract<47:40>(v4003)
  t359 = extract<39:32>(v4003)
  t360 = extract<31:24>(v4003)
  t361 = extract<23:16>(v4003)
  t362 = extract<15:8>(v4003)
  t363 = (v5869 - v5876)
  t364 = (extract<31:0>(v5893) & extract<31:0>(v5816))
  t365 = extract<63:56>(v6666)
  t366 = extract<55:48>(v6666)
  t367 = extract<47:40>(v6666)
  t368 = extract<39:32>(v6666)
  t369 = extract<31:24>(v6666)
  t370 = extract<23:16>(v6666)
  t371 = extract<15:8>(v6666)
  t372 = extract<63:56>(v6969)
  t373 = extract<55:48>(v6969)
  t374 = extract<47:40>(v6969)
  t375 = extract<39:32>(v6969)
  t376 = extract<31:24>(v6969)
  t377 = extract<23:16>(v6969)
  t378 = extract<15:8>(v6969)
  t379 = extract<63:56>(v7085)
  t380 = extract<55:48>(v7085)
  t381 = extract<47:40>(v7085)
  t382 = extract<39:32>(v7085)
  t383 = extract<31:24>(v7085)
  t384 = extract<23:16>(v7085)
  t385 = extract<15:8>(v7085)
  t386 = extract<63:56>(v7323)
  t387 = extract<55:48>(v7323)
  t388 = extract<47:40>(v7323)
  t389 = extract<39:32>(v7323)
  t390 = extract<31:24>(v7323)
  t391 = extract<23:16>(v7323)
  t392 = extract<15:8>(v7323)
  t393 = extract<31:0>(v7383)
  t394 = extract<63:56>(v7396)
  t395 = extract<55:48>(v7396)
  t396 = extract<47:40>(v7396)
  t397 = extract<39:32>(v7396)
  t398 = extract<31:24>(v7396)
  t399 = extract<23:16>(v7396)
  t400 = extract<15:8>(v7396)
  t401 = extract<63:56>(v7487)
  t402 = extract<55:48>(v7487)
  t403 = extract<47:40>(v7487)
  t404 = extract<39:32>(v7487)
  t405 = extract<31:24>(v7487)
  t406 = extract<23:16>(v7487)
  t407 = extract<15:8>(v7487)
  t408 = extract<63:56>(v7701)
  t409 = extract<55:48>(v7701)
  t410 = extract<47:40>(v7701)
  t411 = extract<39:32>(v7701)
  t412 = extract<31:24>(v7701)
  t413 = extract<23:16>(v7701)
  t414 = extract<15:8>(v7701)
  t415 = extract<63:56>(v7874)
  t416 = extract<55:48>(v7874)
  t417 = extract<47:40>(v7874)
  t418 = extract<39:32>(v7874)
  t419 = extract<31:24>(v7874)
  t420 = extract<23:16>(v7874)
  t421 = extract<15:8>(v7874)
  t422 = extract<63:56>(v7893)
  t423 = extract<55:48>(v7893)
  t424 = extract<47:40>(v7893)
  t425 = extract<39:32>(v7893)
  t426 = extract<31:24>(v7893)
  t427 = extract<23:16>(v7893)
  t428 = extract<15:8>(v7893)
  t429 = extract<63:56>(v8046)
  t430 = extract<55:48>(v8046)
  t431 = extract<47:40>(v8046)
  t432 = extract<39:32>(v8046)
  t433 = extract<31:24>(v8046)
  t434 = extract<23:16>(v8046)
  t435 = extract<15:8>(v8046)
  t436 = extract<63:56>(v8073)
  t437 = extract<55:48>(v8073)
  t438 = extract<47:40>(v8073)
  t439 = extract<39:32>(v8073)
  t440 = extract<31:24>(v8073)
  t441 = extract<23:16>(v8073)
  t442 = extract<15:8>(v8073)
  t443 = extract<63:56>(v8145)
  t444 = extract<55:48>(v8145)
  t445 = extract<47:40>(v8145)
  t446 = extract<39:32>(v8145)
  t447 = extract<31:24>(v8145)
  t448 = extract<23:16>(v8145)
  t449 = extract<15:8>(v8145)
  t450 = extract<63:56>(v8316)
  t451 = extract<55:48>(v8316)
  t452 = extract<47:40>(v8316)
  t453 = extract<39:32>(v8316)
  t454 = extract<31:24>(v8316)
  t455 = extract<23:16>(v8316)
  t456 = extract<15:8>(v8316)
  t457 = extract<63:56>(v8439)
  t458 = extract<55:48>(v8439)
  t459 = extract<47:40>(v8439)
  t460 = extract<39:32>(v8439)
  t461 = extract<31:24>(v8439)
  t462 = extract<23:16>(v8439)
  t463 = extract<15:8>(v8439)
  t464 = extract<63:56>(v8813)
  t465 = extract<55:48>(v8813)
  t466 = extract<47:40>(v8813)
  t467 = extract<39:32>(v8813)
  t468 = extract<31:24>(v8813)
  t469 = extract<23:16>(v8813)
  t470 = extract<15:8>(v8813)
  t471 = extract<63:56>(v9083)
  t472 = extract<55:48>(v9083)
  t473 = extract<47:40>(v9083)
  t474 = extract<39:32>(v9083)
  t475 = extract<31:24>(v9083)
  t476 = extract<23:16>(v9083)
  t477 = extract<15:8>(v9083)
  t478 = extract<7:0>(v9342)
  t479 = (0x2 * extract<7:0>(v9342))
  t480 = (0x3 * extract<7:0>(v9342))
  t481 = (0x4 * extract<7:0>(v9342))
  t482 = (0x5 * extract<7:0>(v9342))
  t483 = (0x6 * extract<7:0>(v9342))
  t484 = (0x7 * extract<7:0>(v9342))
  t485 = (0x8 * extract<7:0>(v9342))
  t486 = (0x9 * extract<7:0>(v9342))
  t487 = (0xa * extract<7:0>(v9342))
  t488 = (0xb * extract<7:0>(v9342))
  t489 = (0xc * extract<7:0>(v9342))
  t490 = (0xd * extract<7:0>(v9342))
  t491 = (0xe * extract<7:0>(v9342))
  t492 = (0xf * extract<7:0>(v9342))
  t493 = (0x10 * extract<7:0>(v9342))
  t494 = (0x11 * extract<7:0>(v9342))
  t495 = (0x12 * extract<7:0>(v9342))
  t496 = (0x13 * extract<7:0>(v9342))
  t497 = (0x14 * extract<7:0>(v9342))
  t498 = (0x15 * extract<7:0>(v9342))
  t499 = (0x16 * extract<7:0>(v9342))
  t500 = (0x17 * extract<7:0>(v9342))
  t501 = (0x18 * extract<7:0>(v9342))
  t502 = (0x19 * extract<7:0>(v9342))
  t503 = (0x1a * extract<7:0>(v9342))
  t504 = (0x1b * extract<7:0>(v9342))
  t505 = (0x1c * extract<7:0>(v9342))
  t506 = (0x1d * extract<7:0>(v9342))
  t507 = (0x1e * extract<7:0>(v9342))
  t508 = (0x1f * extract<7:0>(v9342))
  t509 = (0x20 * extract<7:0>(v9342))
  t510 = (0x21 * extract<7:0>(v9342))
  t511 = (0x22 * extract<7:0>(v9342))
  t512 = (0x23 * extract<7:0>(v9342))
  t513 = (0x24 * extract<7:0>(v9342))
  t514 = (0x25 * extract<7:0>(v9342))
  t515 = (0x26 * extract<7:0>(v9342))
  t516 = (0x27 * extract<7:0>(v9342))
  t517 = (0x28 * extract<7:0>(v9342))
  t518 = (0x29 * extract<7:0>(v9342))
  t519 = (0x2a * extract<7:0>(v9342))
  t520 = (0x2b * extract<7:0>(v9342))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141819ce6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd4b57: mov rbp, rsp
    rbp = v2770;

    // 0x141cd4b61: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141cd4b69: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141cd4b78: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141cd4b80: mov r9, r12
    r9 = v2673;

    // 0x141cd4bc2: mov r8, rcx
    r8 = v2878;

    // 0x141cd4beb: imul rcx, r8
    rcx = v2935;

    // 0x141cd4c4b: mov r11, rdi
    r11 = v2794;

    // 0x141cd4c4e: xor r11, rdx
    r11 = v3053;

    // 0x141cd4c55: mov rcx, r11
    rcx = v3064;

    // 0x141cd4c5c: mov rax, r11
    rax = v3064;

    // 0x141cd4c73: mov r15, rdi
    r15 = v2794;

    // 0x141cd4c76: xor r15, r11
    r15 = v3100;

    // 0x141cd4c7d: mov rcx, r15
    rcx = v3111;

    // 0x141cd4c84: mov rsi, r15
    rsi = v3111;

    // 0x141cd4cbe: mov r15, rdi
    r15 = v2794;

    // 0x141cd4cc1: xor r15, rax
    r15 = v3191;

    // 0x141cd4cc8: mov rcx, r15
    rcx = v3202;

    // 0x141cd4ccf: mov rdx, r15
    rdx = v3202;

    // 0x141cd4ce3: mov r8, rsi
    r8 = v3151;

    // 0x141cd4d0c: mov rax, rdi
    rax = v2794;

    // 0x141cd4d0f: xor rax, rsi
    rax = v3291;

    // 0x141cd4d16: mov rcx, rax
    rcx = v3302;

    // 0x141cd4d1d: mov rdx, rax
    rdx = v3302;

    // 0x141cd4d4d: mov r8, qword ptr [r9 + 0x158]
    r8 = v2059;

    // 0x141cd4d5e: mov rsi, r8
    rsi = v3388;

    // 0x141cd4d61: xor rsi, rdx
    rsi = t1;

    // 0x141cd4d64: imul rsi, rdx
    rsi = t2;

    // 0x141cd4d68: mov rcx, rsi
    rcx = v3401;

    // 0x141cd4d6b: shr rcx, 0x3c
    rcx = t3;

    // 0x141cd4d6f: mov r9, rsi
    r9 = v3401;

    // 0x141cd4d72: shr r9, 0x20
    r9 = t4;

    // 0x141cd4d76: shr r9, cl
    r9 = t5;

    // 0x141cd4d79: xor r9, rsi
    r9 = t6;

    // 0x141cd4d7c: imul r9, rdx
    r9 = t7;

    // 0x141cd4d8a: mov rax, r8
    rax = v3388;

    // 0x141cd4d8d: xor rax, rdx
    rax = t8;

    // 0x141cd4d90: imul rax, rdx
    rax = t9;

    // 0x141cd4d94: mov rcx, rax
    rcx = v3452;

    // 0x141cd4d97: shr rcx, 0x3c
    rcx = t10;

    // 0x141cd4d9b: mov rsi, rax
    rsi = v3452;

    // 0x141cd4d9e: shr rsi, 0x20
    rsi = t11;

    // 0x141cd4da2: shr rsi, cl
    rsi = t12;

    // 0x141cd4da5: xor rsi, rax
    rsi = t13;

    // 0x141cd4da8: imul rsi, rdx
    rsi = t14;

    // 0x141cd4db9: xor rsi, r9
    rsi = t15;

    // 0x141cd4dcb: sete bl
    rbx = t16;

    // 0x141cd4ddf: mov rax, r8
    rax = v3388;

    // 0x141cd4de9: xor rax, rdx
    rax = t17;

    // 0x141cd4dec: imul rax, rdx
    rax = t18;

    // 0x141cd4df0: mov rcx, rax
    rcx = v3571;

    // 0x141cd4df3: shr rcx, 0x3c
    rcx = t19;

    // 0x141cd4df7: mov rsi, rax
    rsi = v3571;

    // 0x141cd4dfa: shr rsi, 0x20
    rsi = t20;

    // 0x141cd4dfe: shr rsi, cl
    rsi = t21;

    // 0x141cd4e01: xor rsi, rax
    rsi = t22;

    // 0x141cd4e04: imul rsi, rdx
    rsi = t23;

    // 0x141cd4e08: xor rsi, r9
    rsi = t24;

    // 0x141cd4e1c: sete al
    rax = t25;

    // 0x141cd4e2c: xor r8, r11
    r8 = t26;

    // 0x141cd4e2f: imul r8, r11
    r8 = t27;

    // 0x141cd4e33: mov rcx, r8
    rcx = v3654;

    // 0x141cd4e36: shr rcx, 0x3c
    rcx = t28;

    // 0x141cd4e3a: mov rsi, r8
    rsi = v3654;

    // 0x141cd4e3d: shr rsi, 0x20
    rsi = t29;

    // 0x141cd4e41: shr rsi, cl
    rsi = t30;

    // 0x141cd4e44: xor rsi, r8
    rsi = t31;

    // 0x141cd4e47: imul rsi, r11
    rsi = t32;

    // 0x141cd4e4b: mov ecx, ebx
    rcx = t33;

    // 0x141cd4e4d: and cl, al
    rcx = t34;

    // 0x141cd4e4f: and cl, r10b
    rcx = t35;

    // 0x141cd4e52: xor rsi, r9
    rsi = t36;

    // 0x141cd4e64: sete dl
    rdx = t37;

    // 0x141cd4e6a: or r12, qword ptr [rbp - 0x28]
    r12 = v3189;

    // 0x141cd4e71: or rdi, r15
    rdi = v3386;

    // 0x141cd4e8b: mov rdx, rax
    rdx = v3767;

    // 0x141cd4e8e: or rdx, rcx
    rdx = v3785;

    // 0x141cd4e98: or rdi, rdx
    rdi = v3758;

    // 0x141cd4ea5: imul rax, rdi
    rax = v3825;

    // 0x141cd4eb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x141cd4ebd: imul rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x141cd4ecc: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x141cd4ed6: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x141cd4ede: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x141cd4eed: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x141cd4ef8: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x141cd4f03: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x141cd4f11: mov rax, qword ptr [rdx + 0xf8]
    rax = v2053;

    // 0x141cd4f1f: mov rax, qword ptr [rdx + 0x120]
    rax = v2057;

    // 0x141cd4f2a: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x141cd4f54: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x141cd4f6c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2974;

    // 0x141cd4f7e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x141cd4f85: mov r13, qword ptr [rbp - 0x20]
    r13 = v2906;

    // 0x141cd4f89: mov rcx, r13
    rcx = v4042;

    // 0x141cd4f9c: mov r12, qword ptr [rbp - 0x10]
    r12 = v2878;

    // 0x141cd4fa0: imul rdx, r12
    rdx = v4056;

    // 0x141cd4fa4: mov r10, qword ptr [rbp - 0x18]
    r10 = v2792;

    // 0x141cd4fb8: mov rax, qword ptr [rcx + rax]
    rax = v4018;

    // 0x141cd4fd0: mov rcx, r13
    rcx = v4042;

    // 0x141cd4fe3: imul rdx, r12
    rdx = v4124;

    // 0x141cd4ff7: mov rax, qword ptr [rcx + rax]
    rax = v4018;

    // 0x141cd500f: mov rcx, r13
    rcx = v4042;

    // 0x141cd5022: imul rdx, r12
    rdx = v4188;

    // 0x141cd5036: mov rax, qword ptr [rcx + rax]
    rax = v4018;

    // 0x141cd504e: mov rcx, r13
    rcx = v4042;

    // 0x141cd5061: imul rdx, r12
    rdx = v4252;

    // 0x141cd5075: mov rax, qword ptr [rcx + rax]
    rax = v4018;

    // 0x141cd50ab: mov r11, r9
    r11 = v3897;

    // 0x141cd50d1: imul rsi, r12
    rsi = v4370;

    // 0x141cd50d5: mov rcx, r13
    rcx = v4042;

    // 0x141cd50f1: imul rdi, r8
    rdi = v4402;

    // 0x141cd50f8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2848;

    // 0x141cd5102: mov rbx, r8
    rbx = v4322;

    // 0x141cd5108: mov r15, rcx
    r15 = v4449;

    // 0x141cd510b: imul r15, rax
    r15 = v4297;

    // 0x141cd5125: mov r8, qword ptr [rsi + rdx]
    r8 = v4018;

    // 0x141cd513d: mov rsi, r13
    rsi = v4042;

    // 0x141cd5150: imul rdi, rcx
    rdi = v4506;

    // 0x141cd5195: imul rdi, r12
    rdi = v4583;

    // 0x141cd5199: mov rsi, r13
    rsi = v4042;

    // 0x141cd51b5: imul r8, rbx
    r8 = v4615;

    // 0x141cd51c6: mov r8, qword ptr [rsi + rdx]
    r8 = v4472;

    // 0x141cd51de: mov rsi, r13
    rsi = v4042;

    // 0x141cd51f1: imul rdi, rcx
    rdi = v4687;

    // 0x141cd5236: imul rdi, r12
    rdi = v4764;

    // 0x141cd523a: mov rsi, r13
    rsi = v4042;

    // 0x141cd5256: imul r8, rbx
    r8 = v4796;

    // 0x141cd5267: mov rdx, qword ptr [rsi + rdx]
    rdx = v4653;

    // 0x141cd527f: mov rsi, rax
    rsi = v4297;

    // 0x141cd5292: imul rdi, rcx
    rdi = v4868;

    // 0x141cd52b7: mov rsi, r13
    rsi = v4042;

    // 0x141cd52ca: imul rdi, rcx
    rdi = v4921;

    // 0x141cd52ef: mov rsi, rax
    rsi = v4297;

    // 0x141cd5302: imul rdi, rcx
    rdi = v4991;

    // 0x141cd5328: mov rsi, r13
    rsi = v4042;

    // 0x141cd533b: imul rdi, rcx
    rdi = v5044;

    // 0x141cd5381: imul rdi, r12
    rdi = v5129;

    // 0x141cd5392: mov r8, qword ptr [rbp - 0x88]
    r8 = v3899;

    // 0x141cd5399: add r8, rsi
    r8 = t38;

    // 0x141cd539c: sub r8, r10
    r8 = t39;

    // 0x141cd539f: sub r8, rdi
    r8 = t40;

    // 0x141cd53b2: imul r8, rbx
    r8 = v5169;

    // 0x141cd53b6: sub rsi, r8
    rsi = t41;

    // 0x141cd53b9: add rdx, r8
    rdx = t42;

    // 0x141cd53bc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3051;

    // 0x141cd53c7: add rdx, rsi
    rdx = v5232;

    // 0x141cd53dc: mov rdx, r10
    rdx = v4070;

    // 0x141cd5416: imul rdi, r12
    rdi = v5300;

    // 0x141cd542a: imul rdx, rbx
    rdx = v5339;

    // 0x141cd5464: imul rsi, rcx
    rsi = v5411;

    // 0x141cd54c6: imul rax, rcx
    rax = v5525;

    // 0x141cd54d7: mov rax, qword ptr [rbp - 0x80]
    rax = v3912;

    // 0x141cd54db: mov rdi, rax
    rdi = v5547;

    // 0x141cd54de: xor rdi, rdx
    rdi = t43;

    // 0x141cd54e1: imul rdi, rdx
    rdi = t44;

    // 0x141cd54e5: mov rcx, rdi
    rcx = v5558;

    // 0x141cd54e8: shr rcx, 0x3c
    rcx = t45;

    // 0x141cd54ec: mov rsi, rdi
    rsi = v5558;

    // 0x141cd54ef: shr rsi, 0x20
    rsi = t46;

    // 0x141cd54f3: shr rsi, cl
    rsi = t47;

    // 0x141cd5500: mov r9, rax
    r9 = v5547;

    // 0x141cd5503: mov r11, rax
    r11 = v5547;

    // 0x141cd5506: xor r9, r8
    r9 = t48;

    // 0x141cd5509: imul r9, r8
    r9 = t49;

    // 0x141cd550d: mov rcx, r9
    rcx = v5600;

    // 0x141cd5510: shr rcx, 0x3c
    rcx = t50;

    // 0x141cd5514: mov rax, r9
    rax = v5600;

    // 0x141cd5517: shr rax, 0x20
    rax = t51;

    // 0x141cd551b: shr rax, cl
    rax = t52;

    // 0x141cd551e: xor rsi, rdi
    rsi = t53;

    // 0x141cd5521: imul rsi, rdx
    rsi = t54;

    // 0x141cd5525: xor rax, r9
    rax = t55;

    // 0x141cd5528: imul rax, r8
    rax = t56;

    // 0x141cd552c: xor rsi, rax
    rsi = t57;

    // 0x141cd5539: add rdx, rsi
    rdx = t58;

    // 0x141cd5546: mov rdi, r11
    rdi = v5591;

    // 0x141cd5549: xor rdi, rsi
    rdi = t59;

    // 0x141cd554c: imul rdi, rsi
    rdi = t60;

    // 0x141cd5550: mov rcx, rdi
    rcx = v5679;

    // 0x141cd5553: shr rcx, 0x3c
    rcx = t61;

    // 0x141cd5557: mov r8, rdi
    r8 = v5679;

    // 0x141cd555a: shr r8, 0x20
    r8 = t62;

    // 0x141cd555e: shr r8, cl
    r8 = t63;

    // 0x141cd5561: xor r8, rdi
    r8 = t64;

    // 0x141cd5564: imul r8, rsi
    r8 = t65;

    // 0x141cd5568: xor r8, rax
    r8 = t66;

    // 0x141cd5575: xor rdi, r8
    rdi = t67;

    // 0x141cd5582: mov r8, r11
    r8 = v5591;

    // 0x141cd5585: xor r8, rsi
    r8 = t68;

    // 0x141cd5588: imul r8, rsi
    r8 = t69;

    // 0x141cd558c: mov rcx, r8
    rcx = v5746;

    // 0x141cd558f: shr rcx, 0x3c
    rcx = t70;

    // 0x141cd5593: mov r9, r8
    r9 = v5746;

    // 0x141cd5596: shr r9, 0x20
    r9 = t71;

    // 0x141cd559a: shr r9, cl
    r9 = t72;

    // 0x141cd559d: xor r9, r8
    r9 = t73;

    // 0x141cd55a0: imul r9, rsi
    r9 = t74;

    // 0x141cd55a4: xor r9, rax
    r9 = t75;

    // 0x141cd55b1: xor rcx, r9
    rcx = t76;

    // 0x141cd55b6: or rcx, rdi
    rcx = t77;

    // 0x141cd55b9: sete sil
    rsi = t78;

    // 0x141cd55c7: mov r8, r11
    r8 = v5591;

    // 0x141cd55ca: xor r8, rdi
    r8 = t79;

    // 0x141cd55cd: imul r8, rdi
    r8 = t80;

    // 0x141cd55d1: mov rcx, r8
    rcx = v5829;

    // 0x141cd55d4: shr rcx, 0x3c
    rcx = t81;

    // 0x141cd55d8: mov r11, r8
    r11 = v5829;

    // 0x141cd55db: shr r11, 0x20
    r11 = t82;

    // 0x141cd55df: shr r11, cl
    r11 = t83;

    // 0x141cd55e2: xor r11, r8
    r11 = t84;

    // 0x141cd55e5: imul r11, rdi
    r11 = t85;

    // 0x141cd55e9: xor r11, rax
    r11 = t86;

    // 0x141cd55fc: sete r9b
    r9 = t87;

    // 0x141cd5600: and r9d, esi
    r9 = t88;

    // 0x141cd560d: mov rdi, rbx
    rdi = v5469;

    // 0x141cd5617: mov rcx, rdi
    rcx = v5914;

    // 0x141cd561e: mov rsi, rdi
    rsi = v5914;

    // 0x141cd5628: imul r9, rdx
    r9 = t89;

    // 0x141cd563d: mov rdx, rbx
    rdx = v5469;

    // 0x141cd5647: mov rcx, rdx
    rcx = v5969;

    // 0x141cd564e: mov rdi, rdx
    rdi = v5969;

    // 0x141cd5679: mov r8, rbx
    r8 = v5469;

    // 0x141cd568a: mov rcx, r8
    rcx = v6047;

    // 0x141cd5691: mov rdx, r8
    rdx = v6047;

    // 0x141cd56af: mov r8, rbx
    r8 = v5469;

    // 0x141cd56b9: mov rcx, r8
    rcx = v6105;

    // 0x141cd56c0: mov r11, r8
    r11 = v6105;

    // 0x141cd56fb: sub r8, r9
    r8 = t90;

    // 0x141cd56fe: add r8, 0x5fd1e
    r8 = t91;

    // 0x141cd5728: mov rsi, rdx
    rsi = v6211;

    // 0x141cd5732: mov rcx, rsi
    rcx = v6226;

    // 0x141cd5739: mov rdi, rsi
    rdi = v6226;

    // 0x141cd5754: mov rsi, rdx
    rsi = v6211;

    // 0x141cd575e: mov rcx, rsi
    rcx = v6277;

    // 0x141cd5765: mov r10, rsi
    r10 = v6277;

    // 0x141cd577d: imul r8, r11
    r8 = v6187;

    // 0x141cd57a7: mov r10, rdx
    r10 = v6211;

    // 0x141cd57b1: mov rcx, r10
    rcx = v6386;

    // 0x141cd57b8: mov rbx, r10
    rbx = v6386;

    // 0x141cd57bf: shr rbx, cl
    rbx = v6401;

    // 0x141cd57f6: mov r10, rdx
    r10 = v6211;

    // 0x141cd5800: mov rcx, r10
    rcx = v6482;

    // 0x141cd5807: mov rbx, r10
    rbx = v6482;

    // 0x141cd583d: mov r10, rcx
    r10 = v6573;

    // 0x141cd5851: mov rcx, rdx
    rcx = v6586;

    // 0x141cd5858: mov rsi, rdx
    rsi = v6586;

    // 0x141cd587e: mov rax, qword ptr [rbp - 0xd0]
    rax = v3858;

    // 0x141cd5885: lea r13, [r9 + rax]
    r13 = t92;

    // 0x141cd5890: add r9, r8
    r9 = t93;

    // 0x141cd5893: mov rax, rsi
    rax = v6646;

    // 0x141cd5896: sub rax, r9
    rax = t94;

    // 0x141cd58a3: add rdi, rax
    rdi = t95;

    // 0x141cd58aa: mov r12, r14
    r12 = v4033;

    // 0x141cd58b0: mov r10, qword ptr [rbp - 0x78]
    r10 = v4447;

    // 0x141cd58bb: add r9, rdi
    r9 = v6679;

    // 0x141cd58c8: sub rbx, r9
    rbx = t96;

    // 0x141cd58cb: imul rbx, rax
    rbx = v6745;

    // 0x141cd58cf: mov rax, qword ptr [rbp - 0x60]
    rax = v3271;

    // 0x141cd58e5: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2794;

    // 0x141cd58ec: xor r14, rax
    r14 = v6768;

    // 0x141cd58f3: mov rcx, r14
    rcx = v6779;

    // 0x141cd58fa: mov rdx, r14
    rdx = v6779;

    // 0x141cd5913: mov rcx, rdx
    rcx = v6819;

    // 0x141cd5916: sub rcx, r9
    rcx = t97;

    // 0x141cd5919: sub rcx, rbx
    rcx = t98;

    // 0x141cd5926: add rax, rcx
    rax = t99;

    // 0x141cd5930: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3373;

    // 0x141cd5944: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3388;

    // 0x141cd594b: xor r14, r10
    r14 = t100;

    // 0x141cd594e: imul r14, r10
    r14 = t101;

    // 0x141cd5952: mov rcx, r14
    rcx = v6905;

    // 0x141cd5955: shr rcx, 0x3c
    rcx = t102;

    // 0x141cd5959: mov r15, r14
    r15 = v6905;

    // 0x141cd595c: shr r15, 0x20
    r15 = t103;

    // 0x141cd5960: shr r15, cl
    r15 = t104;

    // 0x141cd5967: lea rdx, [rbx + rax]
    rdx = v6753;

    // 0x141cd5975: sub rsi, r9
    rsi = t105;

    // 0x141cd5978: sub rsi, rdx
    rsi = t106;

    // 0x141cd597b: xor r15, r14
    r15 = t107;

    // 0x141cd597e: imul r15, r10
    r15 = t108;

    // 0x141cd5982: xor r15, qword ptr [rbp - 0x58]
    r15 = t109;

    // 0x141cd598a: mov rcx, r15
    rcx = v6969;

    // 0x141cd598d: sub rcx, r9
    rcx = t110;

    // 0x141cd5990: sub rcx, rbx
    rcx = t111;

    // 0x141cd5993: sub rcx, rax
    rcx = v6997;

    // 0x141cd5996: mov r10, qword ptr [rbp - 0x90]
    r10 = v3785;

    // 0x141cd59a1: sub rcx, rsi
    rcx = v7005;

    // 0x141cd59ae: add rax, rcx
    rax = t112;

    // 0x141cd59b1: add r8, r13
    r8 = t113;

    // 0x141cd59b4: add r8, rdi
    r8 = v7037;

    // 0x141cd59b7: add r8, rdx
    r8 = t114;

    // 0x141cd59ba: add r8, rsi
    r8 = v7053;

    // 0x141cd59c7: add r11, r8
    r11 = t115;

    // 0x141cd59ca: mov r14, qword ptr [rbp - 0x98]
    r14 = v3767;

    // 0x141cd59d5: add r11, rax
    r11 = v7071;

    // 0x141cd59ea: mov r15, qword ptr [rbp - 0x50]
    r15 = v3871;

    // 0x141cd59ee: imul rcx, r15
    rcx = t116;

    // 0x141cd59f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6617;

    // 0x141cd59f6: or rdx, qword ptr [rbp - 0x20]
    rdx = v6317;

    // 0x141cd59fe: imul rdx, r15
    rdx = v7108;

    // 0x141cd5a0c: mov rsi, rdx
    rsi = v7134;

    // 0x141cd5a0f: imul rsi, r8
    rsi = t117;

    // 0x141cd5a13: add rsi, rcx
    rsi = t118;

    // 0x141cd5a16: imul rdx, rax
    rdx = t119;

    // 0x141cd5a1e: imul rax, r15
    rax = t120;

    // 0x141cd5a2f: add rdi, rax
    rdi = t121;

    // 0x141cd5a3c: add rcx, rdi
    rcx = t122;

    // 0x141cd5a49: add r9, rax
    r9 = t123;

    // 0x141cd5a56: imul rax, r15
    rax = t124;

    // 0x141cd5a5a: imul r15, r8
    r15 = t125;

    // 0x141cd5a5e: add rcx, rdx
    rcx = t126;

    // 0x141cd5a61: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6717;

    // 0x141cd5a65: imul rcx, rdi
    rcx = v7211;

    // 0x141cd5a69: sub rdx, rcx
    rdx = t127;

    // 0x141cd5a6c: add r9, rdx
    r9 = t128;

    // 0x141cd5a6f: add rax, rdx
    rax = t129;

    // 0x141cd5a72: add r15, rdx
    r15 = t130;

    // 0x141cd5a75: add rcx, rsi
    rcx = t131;

    // 0x141cd5a78: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6876;

    // 0x141cd5a80: sub rax, r9
    rax = v7241;

    // 0x141cd5a83: sub r15, r9
    r15 = v7249;

    // 0x141cd5a86: add rcx, r9
    rcx = v7257;

    // 0x141cd5a8d: mov r9, r10
    r9 = v7013;

    // 0x141cd5a90: sub r15, rax
    r15 = v7279;

    // 0x141cd5a93: add rcx, rax
    rcx = v7287;

    // 0x141cd5a9a: mov r10, r14
    r10 = v7079;

    // 0x141cd5a9d: add rcx, r15
    rcx = v7309;

    // 0x141cd5aa0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x141cd5abe: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3884;

    // 0x141cd5ac5: imul r8, rcx
    r8 = t132;

    // 0x141cd5ac9: mov rax, rdx
    rax = v7265;

    // 0x141cd5acc: or rax, rdi
    rax = v7219;

    // 0x141cd5acf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7116;

    // 0x141cd5ad3: or rdx, rax
    rdx = v7374;

    // 0x141cd5ad6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3951;

    // 0x141cd5ada: mov ebx, esi
    rbx = t133;

    // 0x141cd5adc: sub rsi, qword ptr [rbp - 0xc0]
    rsi = t134;

    // 0x141cd5ae3: imul rsi, rdx
    rsi = v7388;

    // 0x141cd5aeb: imul rdx, rcx
    rdx = v7359;

    // 0x141cd5af9: mov rdi, rdx
    rdi = v7411;

    // 0x141cd5afc: imul rdi, rsi
    rdi = t135;

    // 0x141cd5b00: add rdi, r8
    rdi = t136;

    // 0x141cd5b03: imul rdx, r11
    rdx = t137;

    // 0x141cd5b11: imul r8, rcx
    r8 = t138;

    // 0x141cd5b15: imul rcx, rsi
    rcx = t139;

    // 0x141cd5b19: add r8, rdx
    r8 = t140;

    // 0x141cd5b1c: add rcx, rdx
    rcx = t141;

    // 0x141cd5b1f: mov r14, r9
    r14 = v7299;

    // 0x141cd5b26: add rdi, r8
    rdi = v7423;

    // 0x141cd5b29: sub rcx, r8
    rcx = v7453;

    // 0x141cd5b30: add rcx, rdi
    rcx = v7467;

    // 0x141cd5b42: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2807;

    // 0x141cd5b49: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4472;

    // 0x141cd5b60: mov r13, qword ptr [rbp - 0x20]
    r13 = v6317;

    // 0x141cd5b64: imul rsi, r13
    rsi = v7529;

    // 0x141cd5b68: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3897;

    // 0x141cd5b78: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3800;

    // 0x141cd5b7f: mov r11, rax
    r11 = v7367;

    // 0x141cd5b86: or rsi, rax
    rsi = v7367;

    // 0x141cd5b89: mov r9, qword ptr [rbp - 0x18]
    r9 = v6617;

    // 0x141cd5b8d: or rsi, r9
    rsi = v7584;

    // 0x141cd5b90: imul rdx, rsi
    rdx = v7561;

    // 0x141cd5ba9: mov r15, qword ptr [rbp - 0x140]
    r15 = v4653;

    // 0x141cd5bc0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3899;

    // 0x141cd5bc7: mov rax, qword ptr [rbp - 0xa8]
    rax = v4834;

    // 0x141cd5bce: sub rdi, rax
    rdi = t142;

    // 0x141cd5bd1: imul rdx, r13
    rdx = v7644;

    // 0x141cd5bd5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3938;

    // 0x141cd5bdc: sub rcx, r15
    rcx = t143;

    // 0x141cd5bdf: sub rcx, rdx
    rcx = t144;

    // 0x141cd5be2: imul rcx, rsi
    rcx = v7678;

    // 0x141cd5be9: imul rsi, rdi
    rsi = v7656;

    // 0x141cd5bed: add rsi, rax
    rsi = t145;

    // 0x141cd5bff: mov r8, qword ptr [rbp - 0x150]
    r8 = v4457;

    // 0x141cd5c0a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4282;

    // 0x141cd5c14: imul rsi, r13
    rsi = v7730;

    // 0x141cd5c30: mov rax, r9
    rax = v7591;

    // 0x141cd5c3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3912;

    // 0x141cd5c41: imul r8, r9
    r8 = t146;

    // 0x141cd5c45: sub r9, rsi
    r9 = t147;

    // 0x141cd5c48: sub r8, rsi
    r8 = t148;

    // 0x141cd5c4b: add rsi, rdi
    rsi = v7742;

    // 0x141cd5c4e: sub r9, rdi
    r9 = v7778;

    // 0x141cd5c51: sub r8, rdi
    r8 = v7786;

    // 0x141cd5c54: mov rdi, r9
    rdi = v7802;

    // 0x141cd5c57: imul rdi, r11
    rdi = v7818;

    // 0x141cd5c5b: add rsi, rdi
    rsi = t149;

    // 0x141cd5c5e: sub r8, rdi
    r8 = t150;

    // 0x141cd5c61: sub r9, rdi
    r9 = t151;

    // 0x141cd5c68: add rsi, r8
    rsi = v7824;

    // 0x141cd5c6b: sub r9, r8
    r9 = v7840;

    // 0x141cd5c6e: mov r11, r10
    r11 = v7321;

    // 0x141cd5c75: add r9, rsi
    r9 = v7852;

    // 0x141cd5c80: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3843;

    // 0x141cd5c99: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2794;

    // 0x141cd5ca4: sub rdi, rbx
    rdi = t152;

    // 0x141cd5ca7: mov r8, r13
    r8 = v7537;

    // 0x141cd5caa: imul r8, rdi
    r8 = v7914;

    // 0x141cd5cae: add rbx, r8
    rbx = t153;

    // 0x141cd5cb1: mov r9, qword ptr [rbp - 0x38]
    r9 = v5256;

    // 0x141cd5cb5: sub r9, rbx
    r9 = t154;

    // 0x141cd5cbc: mov r10, rax
    r10 = v7768;

    // 0x141cd5cbf: add r8, r9
    r8 = v7924;

    // 0x141cd5cc2: sub rdi, r8
    rdi = t155;

    // 0x141cd5cc5: sub rsi, rbx
    rsi = t154;

    // 0x141cd5cc8: lea rax, [rbx + r9]
    rax = v7928;

    // 0x141cd5ccc: sub rsi, r9
    rsi = v7968;

    // 0x141cd5ccf: mov r8, rdi
    r8 = v7960;

    // 0x141cd5cd2: mov r9, qword ptr [rbp - 0x10]
    r9 = v6717;

    // 0x141cd5cd6: imul r8, r9
    r8 = v7986;

    // 0x141cd5cda: add rax, r8
    rax = t156;

    // 0x141cd5cdd: sub rsi, r8
    rsi = t157;

    // 0x141cd5ce0: sub rdi, r8
    rdi = t158;

    // 0x141cd5ce3: mov r14, qword ptr [rbp - 0x48]
    r14 = v6876;

    // 0x141cd5ceb: add rax, rsi
    rax = v7994;

    // 0x141cd5cee: sub rdi, rsi
    rdi = v8010;

    // 0x141cd5cf1: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3800;

    // 0x141cd5cfc: add rdi, rax
    rdi = v8024;

    // 0x141cd5d07: add rcx, rdx
    rcx = t159;

    // 0x141cd5d0a: add rcx, r15
    rcx = t160;

    // 0x141cd5d1f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x141cd5d26: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4154;

    // 0x141cd5d30: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7396;

    // 0x141cd5d34: add rdx, rcx
    rdx = t161;

    // 0x141cd5d37: sub rax, rcx
    rax = t162;

    // 0x141cd5d44: add rsi, rax
    rsi = t163;

    // 0x141cd5d4b: add rsi, rdx
    rsi = v8115;

    // 0x141cd5d60: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5469;

    // 0x141cd5d6b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4090;

    // 0x141cd5d75: imul rax, r13
    rax = v8174;

    // 0x141cd5d9b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3964;

    // 0x141cd5da2: imul rsi, rdi
    rsi = t164;

    // 0x141cd5da6: sub rdi, rax
    rdi = t165;

    // 0x141cd5da9: sub rsi, rax
    rsi = t166;

    // 0x141cd5dac: add rax, rdx
    rax = v8186;

    // 0x141cd5daf: sub rdi, rdx
    rdi = v8220;

    // 0x141cd5db2: sub rsi, rdx
    rsi = v8228;

    // 0x141cd5db5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7367;

    // 0x141cd5db9: imul rcx, rdi
    rcx = v8244;

    // 0x141cd5dbd: add rax, rcx
    rax = t167;

    // 0x141cd5dc0: sub rsi, rcx
    rsi = t168;

    // 0x141cd5dc3: sub rdi, rcx
    rdi = t169;

    // 0x141cd5dc6: mov r13, qword ptr [rbp - 0x90]
    r13 = v3785;

    // 0x141cd5dd1: add rax, rsi
    rax = v8266;

    // 0x141cd5dd4: sub rdi, rsi
    rdi = v8282;

    // 0x141cd5ddb: add rdi, rax
    rdi = v8296;

    // 0x141cd5de6: mov rax, qword ptr [rbp - 0x178]
    rax = v4218;

    // 0x141cd5ded: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4834;

    // 0x141cd5df7: mov r15, qword ptr [rbp - 0x30]
    r15 = v7116;

    // 0x141cd5dff: add rsi, rax
    rsi = v8335;

    // 0x141cd5e0c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3388;

    // 0x141cd5e13: imul rax, rcx
    rax = t170;

    // 0x141cd5e17: sub rcx, rsi
    rcx = t171;

    // 0x141cd5e1a: mov rdx, rcx
    rdx = v8369;

    // 0x141cd5e1d: imul rdx, r9
    rdx = v8377;

    // 0x141cd5e21: sub rax, rsi
    rax = t172;

    // 0x141cd5e24: sub rax, rdx
    rax = t173;

    // 0x141cd5e2b: sub rcx, rdx
    rcx = t174;

    // 0x141cd5e2e: sub rcx, rax
    rcx = v8403;

    // 0x141cd5e35: add rdx, rsi
    rdx = t175;

    // 0x141cd5e38: add rdx, rax
    rdx = v8423;

    // 0x141cd5e3b: add rdx, rcx
    rdx = v8431;

    // 0x141cd5e48: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3990;

    // 0x141cd5e57: mov r9, qword ptr [rbp - 0x190]
    r9 = v3977;

    // 0x141cd5e6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4447;

    // 0x141cd5e74: or rdx, qword ptr [rbp - 0xe8]
    rdx = v8495;

    // 0x141cd5e7b: mov rsi, rdx
    rsi = v8502;

    // 0x141cd5e7e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3051;

    // 0x141cd5e87: or rax, rsi
    rax = v8509;

    // 0x141cd5e8a: mov r10, qword ptr [rbp - 0x118]
    r10 = v6449;

    // 0x141cd5e98: mov esi, dword ptr [rbp - 0x6c]
    rsi = t176;

    // 0x141cd5e9b: and sil, byte ptr [rbp - 1]
    rsi = t177;

    // 0x141cd5ea5: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3536;

    // 0x141cd5eae: or rax, r14
    rax = v8520;

    // 0x141cd5eb1: or rax, rsi
    rax = v8564;

    // 0x141cd5ebb: or rax, r10
    rax = v8578;

    // 0x141cd5ebe: mov rsi, r9
    rsi = v8465;

    // 0x141cd5ec1: imul rsi, rax
    rsi = v8592;

    // 0x141cd5ec5: mul rdi
    rax = v8453;

    // 0x141cd5ec8: add rdx, rsi
    rdx = v8594;

    // 0x141cd5eef: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4003;

    // 0x141cd5ef6: imul rsi, rdi
    rsi = t178;

    // 0x141cd5efa: imul r15, rdi
    r15 = v8653;

    // 0x141cd5f08: mov rcx, r15
    rcx = v8659;

    // 0x141cd5f0b: imul rcx, rax
    rcx = t179;

    // 0x141cd5f0f: add rcx, rsi
    rcx = t180;

    // 0x141cd5f16: imul rsi, rdi
    rsi = t181;

    // 0x141cd5f1a: add rsi, qword ptr [rbp - 0xb8]
    rsi = t182;

    // 0x141cd5f21: imul r15, rdx
    r15 = t183;

    // 0x141cd5f25: add rsi, r15
    rsi = t184;

    // 0x141cd5f28: mov r8, r15
    r8 = v8693;

    // 0x141cd5f2b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6717;

    // 0x141cd5f2f: imul rsi, r15
    rsi = v8697;

    // 0x141cd5f33: add rcx, rsi
    rcx = t185;

    // 0x141cd5f36: sub r8, rsi
    r8 = t186;

    // 0x141cd5f39: imul rax, rdi
    rax = t187;

    // 0x141cd5f47: imul rdx, rdi
    rdx = t188;

    // 0x141cd5f4b: add rax, r8
    rax = t189;

    // 0x141cd5f4e: add rdx, r8
    rdx = t190;

    // 0x141cd5f51: mov rsi, rax
    rsi = v8739;

    // 0x141cd5f54: mov r11, r14
    r11 = v8018;

    // 0x141cd5f5b: add rcx, rsi
    rcx = v8713;

    // 0x141cd5f5e: sub rdx, rsi
    rdx = v8747;

    // 0x141cd5f61: sub rax, rsi
    rax = v8739;

    // 0x141cd5f68: add rcx, rdx
    rcx = v8763;

    // 0x141cd5f6b: sub rax, rdx
    rax = v8779;

    // 0x141cd5f6e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3767;

    // 0x141cd5f79: add rax, rcx
    rax = v8791;

    // 0x141cd5f84: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3858;

    // 0x141cd5f8b: mov r8, qword ptr [rbp - 0x38]
    r8 = v5256;

    // 0x141cd5f8f: sub r9, r8
    r9 = v8832;

    // 0x141cd5f9f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6317;

    // 0x141cd5fa3: imul rax, r10
    rax = v8846;

    // 0x141cd5fa7: add r8, rax
    r8 = v8856;

    // 0x141cd5fc1: mov r14, qword ptr [rbp - 0x18]
    r14 = v6617;

    // 0x141cd5fc9: add r8, rax
    r8 = v8860;

    // 0x141cd5fcc: sub r9, rax
    r9 = v8868;

    // 0x141cd5fe4: mov rbx, r11
    rbx = v8757;

    // 0x141cd5fe7: mov rcx, r9
    rcx = v8908;

    // 0x141cd5fea: sub rcx, rax
    rcx = v8940;

    // 0x141cd5ffa: add r9, qword ptr [rbp - 0x60]
    r9 = t191;

    // 0x141cd5ffe: mov rcx, r8
    rcx = v8900;

    // 0x141cd6001: add rcx, rax
    rcx = v8968;

    // 0x141cd6004: sub r9, rax
    r9 = v8960;

    // 0x141cd600b: add rcx, rdx
    rcx = v8970;

    // 0x141cd600e: sub r9, rdx
    r9 = v8978;

    // 0x141cd601b: add rax, r9
    rax = t192;

    // 0x141cd6022: mov r9, rsi
    r9 = v8807;

    // 0x141cd6025: add rax, rcx
    rax = v8990;

    // 0x141cd605d: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3925;

    // 0x141cd6067: add rax, qword ptr [rbp - 0x120]
    rax = t193;

    // 0x141cd6080: mov rcx, r10
    rcx = v8854;

    // 0x141cd6083: imul rax, r10
    rax = v9102;

    // 0x141cd6091: imul r10, rcx
    r10 = v9110;

    // 0x141cd60a6: sub r10, rcx
    r10 = v9112;

    // 0x141cd60b6: imul rdx, r15
    rdx = v9140;

    // 0x141cd60ce: sub r10, rsi
    r10 = v9152;

    // 0x141cd60e2: sub r10, rdi
    r10 = v9174;

    // 0x141cd60f9: add rax, rcx
    rax = v9218;

    // 0x141cd60ff: add rax, rsi
    rax = v9234;

    // 0x141cd6102: add rax, rdi
    rax = v9242;

    // 0x141cd6105: add rax, r8
    rax = v9250;

    // 0x141cd6115: add rcx, qword ptr [rbp - 0x58]
    rcx = t194;

    // 0x141cd6120: pop rbp
    rbp = v2057;

    // 0x1403cf8bf: mov rsp, r12
    rsp = v7331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7323;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7487;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7604;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7701;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7874;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7893;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8046;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8073;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8145;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8316;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8439;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8813;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cf8cf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x1403ebfd9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141819cf7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141819d08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd4b56: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd4b71: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x141cd4b83: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141cd4ba3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2e88ac3ff4b9a1a9;

    // 0x141cd4ba9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2848;

    // 0x141cd4bbc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2e88ac3ff4b9a1aa;

    // 0x141cd4bc5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x141cd4bd0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141cd4bd7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2906;

    // 0x141cd4c0f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2974;

    // 0x141cd4c1f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa1e79b91bf3548d;

    // 0x141cd4c25: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x141cd4c36: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd5b505861d7eb222;

    // 0x141cd4c39: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xb4;
    *(uint8_t*)0x7fff001fedf6 = 0xaa;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0x7b;
    *(uint8_t*)0x7fff001fedf3 = 0x2f;
    *(uint8_t*)0x7fff001fedf2 = 0xcd;
    *(uint8_t*)0x7fff001fedf1 = 0x1a;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x141cd4cac: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3171;

    // 0x141cd4ce6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3151;

    // 0x141cd4cfa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3271;

    // 0x141cd4d3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc4e0b7148fb6d5da;

    // 0x141cd4d45: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3373;

    // 0x141cd4daf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3051;

    // 0x141cd4dc8: cmp rsi, rax
    *(bytes<0>*)<sym> = t279;

    // 0x141cd4dce: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3536;

    // 0x141cd4de2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t280;
    *(uint8_t*)0x7fff001fed56 = t281;
    *(uint8_t*)0x7fff001fed55 = t282;
    *(uint8_t*)0x7fff001fed54 = t283;
    *(uint8_t*)0x7fff001fed53 = t284;
    *(uint8_t*)0x7fff001fed52 = t285;
    *(uint8_t*)0x7fff001fed51 = t286;
    *(uint64_t*)0x7fff001fed50 = v3388;

    // 0x141cd4e0b: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x141cd4e19: cmp rsi, rax
    *(bytes<0>*)<sym> = t294;

    // 0x141cd4e1f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t295;
    *(uint8_t*)0x7fff001fee2f = t295;

    // 0x141cd4e4b: mov ecx, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x141cd4e61: cmp rsi, rax
    *(bytes<0>*)<sym> = t297;

    // 0x141cd4e67: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t298;
    *(uint32_t*)0x7fff001fedc4 = t299;

    // 0x141cd4e79: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3767;

    // 0x141cd4e84: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3785;

    // 0x141cd4e91: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3800;

    // 0x141cd4ec5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t300;
    *(uint8_t*)0x7fff001fecce = t301;
    *(uint8_t*)0x7fff001feccd = t302;
    *(uint8_t*)0x7fff001feccc = t303;
    *(uint8_t*)0x7fff001feccb = t304;
    *(uint8_t*)0x7fff001fecca = t305;
    *(uint8_t*)0x7fff001fecc9 = t306;
    *(uint64_t*)0x7fff001fecc8 = v3843;

    // 0x141cd4ecf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0x51;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0xeb;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x7c;
    *(uint64_t*)0x7fff001fed60 = v3858;

    // 0x141cd4eda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t307;
    *(uint8_t*)0x7fff001fede6 = t308;
    *(uint8_t*)0x7fff001fede5 = t309;
    *(uint8_t*)0x7fff001fede4 = t310;
    *(uint8_t*)0x7fff001fede3 = t311;
    *(uint8_t*)0x7fff001fede2 = t312;
    *(uint8_t*)0x7fff001fede1 = t313;
    *(uint64_t*)0x7fff001fede0 = v3871;

    // 0x141cd4ee2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t314;
    *(uint8_t*)0x7fff001fecfe = t315;
    *(uint8_t*)0x7fff001fecfd = t316;
    *(uint8_t*)0x7fff001fecfc = t317;
    *(uint8_t*)0x7fff001fecfb = t318;
    *(uint8_t*)0x7fff001fecfa = t319;
    *(uint8_t*)0x7fff001fecf9 = t320;
    *(uint64_t*)0x7fff001fecf8 = v3884;

    // 0x141cd4ef1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v3899;

    // 0x141cd4eff: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t328;
    *(uint8_t*)0x7fff001fedb6 = t329;
    *(uint8_t*)0x7fff001fedb5 = t330;
    *(uint8_t*)0x7fff001fedb4 = t331;
    *(uint8_t*)0x7fff001fedb3 = t332;
    *(uint8_t*)0x7fff001fedb2 = t333;
    *(uint8_t*)0x7fff001fedb1 = t334;
    *(uint64_t*)0x7fff001fedb0 = v3912;

    // 0x141cd4f0a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3925;

    // 0x141cd4f18: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t335;
    *(uint8_t*)0x7fff001fecd6 = t336;
    *(uint8_t*)0x7fff001fecd5 = t337;
    *(uint8_t*)0x7fff001fecd4 = t338;
    *(uint8_t*)0x7fff001fecd3 = t339;
    *(uint8_t*)0x7fff001fecd2 = t340;
    *(uint8_t*)0x7fff001fecd1 = t341;
    *(uint64_t*)0x7fff001fecd0 = v3938;

    // 0x141cd4f26: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v3951;

    // 0x141cd4f31: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t349;
    *(uint8_t*)0x7fff001fecb6 = t350;
    *(uint8_t*)0x7fff001fecb5 = t351;
    *(uint8_t*)0x7fff001fecb4 = t352;
    *(uint8_t*)0x7fff001fecb3 = t353;
    *(uint8_t*)0x7fff001fecb2 = t354;
    *(uint8_t*)0x7fff001fecb1 = t355;
    *(uint64_t*)0x7fff001fecb0 = v3964;

    // 0x141cd4f3f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3977;

    // 0x141cd4f4d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3990;

    // 0x141cd4f5b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t356;
    *(uint8_t*)0x7fff001fec9e = t357;
    *(uint8_t*)0x7fff001fec9d = t358;
    *(uint8_t*)0x7fff001fec9c = t359;
    *(uint8_t*)0x7fff001fec9b = t360;
    *(uint8_t*)0x7fff001fec9a = t361;
    *(uint8_t*)0x7fff001fec99 = t362;
    *(uint64_t*)0x7fff001fec98 = v4003;

    // 0x141cd4f70: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fed30 = v4018;

    // 0x141cd4fbc: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x61;
    *(uint8_t*)0x7fff001fecc6 = 0x9a;
    *(uint8_t*)0x7fff001fecc5 = 0x88;
    *(uint8_t*)0x7fff001fecc4 = 0x52;
    *(uint8_t*)0x7fff001fecc3 = 0xf5;
    *(uint8_t*)0x7fff001fecc2 = 0x8e;
    *(uint8_t*)0x7fff001fecc1 = 0x15;
    *(uint64_t*)0x7fff001fecc0 = v4090;

    // 0x141cd4ffb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x61;
    *(uint8_t*)0x7fff001fed76 = 0x9a;
    *(uint8_t*)0x7fff001fed75 = 0x88;
    *(uint8_t*)0x7fff001fed74 = 0x52;
    *(uint8_t*)0x7fff001fed73 = 0xf5;
    *(uint8_t*)0x7fff001fed72 = 0x8e;
    *(uint8_t*)0x7fff001fed71 = 0x15;
    *(uint64_t*)0x7fff001fed70 = v4154;

    // 0x141cd503a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x61;
    *(uint8_t*)0x7fff001fecbe = 0x9a;
    *(uint8_t*)0x7fff001fecbd = 0x88;
    *(uint8_t*)0x7fff001fecbc = 0x52;
    *(uint8_t*)0x7fff001fecbb = 0xf5;
    *(uint8_t*)0x7fff001fecba = 0x8e;
    *(uint8_t*)0x7fff001fecb9 = 0x15;
    *(uint64_t*)0x7fff001fecb8 = v4218;

    // 0x141cd5079: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x61;
    *(uint8_t*)0x7fff001fecde = 0x9a;
    *(uint8_t*)0x7fff001fecdd = 0x88;
    *(uint8_t*)0x7fff001fecdc = 0x52;
    *(uint8_t*)0x7fff001fecdb = 0xf5;
    *(uint8_t*)0x7fff001fecda = 0x8e;
    *(uint8_t*)0x7fff001fecd9 = 0x15;
    *(uint64_t*)0x7fff001fecd8 = v4282;

    // 0x141cd5097: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa1e79b91bf3548e;

    // 0x141cd5114: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x15;
    *(uint64_t*)0x7fff001fece0 = v4457;

    // 0x141cd5129: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x61;
    *(uint8_t*)0x7fff001fecee = 0x9a;
    *(uint8_t*)0x7fff001feced = 0x88;
    *(uint8_t*)0x7fff001fecec = 0x52;
    *(uint8_t*)0x7fff001feceb = 0xf5;
    *(uint8_t*)0x7fff001fecea = 0x8e;
    *(uint8_t*)0x7fff001fece9 = 0x15;
    *(uint64_t*)0x7fff001fece8 = v4472;

    // 0x141cd5164: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed30 = v4472;

    // 0x141cd51ca: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x61;
    *(uint8_t*)0x7fff001fecf6 = 0x9a;
    *(uint8_t*)0x7fff001fecf5 = 0x88;
    *(uint8_t*)0x7fff001fecf4 = 0x52;
    *(uint8_t*)0x7fff001fecf3 = 0xf5;
    *(uint8_t*)0x7fff001fecf2 = 0x8e;
    *(uint8_t*)0x7fff001fecf1 = 0x15;
    *(uint64_t*)0x7fff001fecf0 = v4653;

    // 0x141cd5205: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed30 = v4653;

    // 0x141cd526b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x61;
    *(uint8_t*)0x7fff001fed8e = 0x9a;
    *(uint8_t*)0x7fff001fed8d = 0x88;
    *(uint8_t*)0x7fff001fed8c = 0x52;
    *(uint8_t*)0x7fff001fed8b = 0xf5;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0x15;
    *(uint64_t*)0x7fff001fed88 = v4834;

    // 0x141cd534f: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x61;
    *(uint8_t*)0x7fff001fed36 = 0x9a;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0x52;
    *(uint8_t*)0x7fff001fed33 = 0xf5;
    *(uint8_t*)0x7fff001fed32 = 0x8e;
    *(uint128_t*)0x7fff001fed30 = 0x619a8852f58e1582;

    // 0x141cd53ae: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4447;

    // 0x141cd53d8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5256;

    // 0x141cd5443: mov qword ptr [rdx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5256;

    // 0x141cd5468: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3897;

    // 0x141cd54a2: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0x7fff001fed31 = 0x23;
    *(uint16_t*)0x7fff001fed30 = 0x2356;

    // 0x141cd55f9: cmp r11, rax
    *(bytes<0>*)<sym> = t363;

    // 0x141cd5600: and r9d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x141cd567c: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x15;
    *(uint64_t*)0x7fff001fed28 = v5469;

    // 0x141cd5779: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6317;

    // 0x141cd5796: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6362;

    // 0x141cd57df: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6449;

    // 0x141cd582c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd8274ca97924055;

    // 0x141cd5833: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6560;

    // 0x141cd5869: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6617;

    // 0x141cd5877: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xf0;
    *(uint8_t*)0x7fff001fed06 = 0xc2;
    *(uint8_t*)0x7fff001fed05 = 0x4b;
    *(uint8_t*)0x7fff001fed04 = 0x9f;
    *(uint8_t*)0x7fff001fed03 = 0x93;
    *(uint8_t*)0x7fff001fed02 = 0x61;
    *(uint8_t*)0x7fff001fed01 = 0x95;
    *(uint64_t*)0x7fff001fed00 = v6646;

    // 0x141cd5889: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t365;
    *(uint8_t*)0x7fff001fed16 = t366;
    *(uint8_t*)0x7fff001fed15 = t367;
    *(uint8_t*)0x7fff001fed14 = t368;
    *(uint8_t*)0x7fff001fed13 = t369;
    *(uint8_t*)0x7fff001fed12 = t370;
    *(uint8_t*)0x7fff001fed11 = t371;
    *(uint64_t*)0x7fff001fed10 = v6666;

    // 0x141cd58b7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6717;

    // 0x141cd590f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x53;
    *(uint8_t*)0x7fff001fedce = 0xdf;
    *(uint8_t*)0x7fff001fedcd = 0x70;
    *(uint8_t*)0x7fff001fedcc = 0xba;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0xa3;
    *(uint8_t*)0x7fff001fedc9 = 0x3b;
    *(uint64_t*)0x7fff001fedc8 = v6819;

    // 0x141cd5936: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6876;

    // 0x141cd5986: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t372;
    *(uint8_t*)0x7fff001fedd6 = t373;
    *(uint8_t*)0x7fff001fedd5 = t374;
    *(uint8_t*)0x7fff001fedd4 = t375;
    *(uint8_t*)0x7fff001fedd3 = t376;
    *(uint8_t*)0x7fff001fedd2 = t377;
    *(uint8_t*)0x7fff001fedd1 = t378;
    *(uint64_t*)0x7fff001fedd0 = v6969;

    // 0x141cd59d8: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v7085;

    // 0x141cd59fa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7116;

    // 0x141cd5aa7: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v7085;

    // 0x141cd5aab: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v7323;

    // 0x141cd5ada: mov ebx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x141cd5ae7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t394;
    *(uint8_t*)0x7fff001fee0e = t395;
    *(uint8_t*)0x7fff001fee0d = t396;
    *(uint8_t*)0x7fff001fee0c = t397;
    *(uint8_t*)0x7fff001fee0b = t398;
    *(uint8_t*)0x7fff001fee0a = t399;
    *(uint8_t*)0x7fff001fee09 = t400;
    *(uint64_t*)0x7fff001fee08 = v7396;

    // 0x141cd5b33: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v7487;

    // 0x141cd5b82: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7367;

    // 0x141cd5b97: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7604;

    // 0x141cd5bf0: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v7701;

    // 0x141cd5c78: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
    *(uint64_t*)0x7fff001feec8 = v7874;

    // 0x141cd5c87: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v7893;

    // 0x141cd5cff: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v8046;

    // 0x141cd5d0d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v8073;

    // 0x141cd5d4e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v8145;

    // 0x141cd5dde: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v8316;

    // 0x141cd5e61: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v8439;

    // 0x141cd5e98: mov esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t299;

    // 0x141cd5ed1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8611;

    // 0x141cd5ed9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8619;

    // 0x141cd5f7c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v8813;

    // 0x141cd6028: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb9;
    *(uint8_t*)0x7fff001fefde = 0x6a;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xb9;
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0x5e;
    *(uint64_t*)0x7fff001fefd8 = v9022;

    // 0x141cd604b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x5e;
    *(uint8_t*)0x7fff001fefe6 = 0xa4;
    *(uint8_t*)0x7fff001fefe5 = 0x97;
    *(uint8_t*)0x7fff001fefe4 = 0xcd;
    *(uint8_t*)0x7fff001fefe3 = 0x9;
    *(uint8_t*)0x7fff001fefe2 = 0xd0;
    *(uint8_t*)0x7fff001fefe1 = 0x2e;
    *(uint64_t*)0x7fff001fefe0 = v9052;

    // 0x141cd606e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t471;
    *(uint8_t*)0x7fff001fefee = t472;
    *(uint8_t*)0x7fff001fefed = t473;
    *(uint8_t*)0x7fff001fefec = t474;
    *(uint8_t*)0x7fff001fefeb = t475;
    *(uint8_t*)0x7fff001fefea = t476;
    *(uint8_t*)0x7fff001fefe9 = t477;
    *(uint64_t*)0x7fff001fefe8 = v9083;

    // 0x1403cf8c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1403cf8c7;

    // 0x1403cf8cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1403cf8d3;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;
```
