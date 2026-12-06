# Devirtualized pseudocode — chain driver_14038f3b4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f3b4` |
| seed | `0x478917a68b5e76ca` |
| insns_emulated | `3451` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3e1d7ae9a8f3667a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 935 |
| raw mem_writes | 5989 |
| stmts after lifting | 2204 |
| constant-only writes before fold | 1122 |
| constant-only writes after fold  | 1122 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x3e1d7ae9a8f353b6
   rcx = 0xd63559a4565d6ff6
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3e1d7ae9a8f3667c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3270 * v3221)
    t4 = (v3278 ^ v3276)
    t5 = (v3280 * v3276)
    t6 = (v3291 >> 0x3c)
    t7 = (v3300 >> 0x20)
    t8 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
    t9 = (v3318 ^ v3316)
   t10 = (v3320 * v3316)
   t11 = (v3331 >> 0x3c)
   t12 = (v3340 >> 0x20)
   t13 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t14 = (v3309 ^ v3287)
   t15 = (v3356 * v3276)
   t16 = (v3349 ^ v3327)
   t17 = (v3367 * v3316)
   t18 = (v3374 ^ v3363)
   t19 = (v3385 ^ v3378)
   t20 = (v3418 ^ v3405)
   t21 = (v3420 * v3405)
   t22 = (v3431 >> 0x3c)
   t23 = (v3440 >> 0x20)
   t24 = (v3442 >> (zext<64>(extract<7:0>(v3433)) & 0x3f))
   t25 = (v3449 ^ v3427)
   t26 = (v3456 * v3405)
   t27 = (v3463 ^ v3363)
   t28 = (v3485 ^ v3478)
   t29 = (v3496 ^ v3494)
   t30 = (v3498 * v3494)
   t31 = (v3509 >> 0x3c)
   t32 = (v3518 >> 0x20)
   t33 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t34 = (v3527 ^ v3505)
   t35 = (v3534 * v3494)
   t36 = (v3541 ^ v3363)
   t37 = (v3552 ^ v3545)
   t38 = concat(0x0, ((v3566 == 1) ? 0x1 : 0x0))
   t39 = (v3487 | v3387)
   t40 = (v3962 + v3952)
   t41 = concat(extract<63:8>(v3964), 0x0)
   t42 = (v3561 | v3900)
   t43 = concat(0x0, ((v4041 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, (((v4041 == 0) ? 0x1 : 0x0) & 0x5c))
   t45 = zext<?>(v4060)
   t46 = (v4061 | v4009)
   t47 = (v4070 * v4063)
   t48 = (v4076 + v4072)
   t49 = (v4086 * v4063)
   t50 = (v4078 * 0x600000000400)
   t51 = (v4107 + v4088)
   t52 = (v4109 * v2053)
   t53 = concat(0x0, ((v5135 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, (((v5135 == 1) ? 0x1 : 0x0) & 0x1))
   t55 = zext<?>(v5147)
   t56 = zext<?>(v5152)
   t57 = (v5162 ^ v5160)
   t58 = (v5164 * v5160)
   t59 = (v5175 >> 0x3c)
   t60 = (v5184 >> 0x20)
   t61 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t62 = (v5193 ^ v5171)
   t63 = (v5200 * v5160)
   t64 = (v5207 ^ v3363)
   t65 = (v5211 - v5082)
   t66 = (v5218 - v5113)
   t67 = (v5274 + v5226)
   t68 = (v5276 * v5153)
   t69 = (v5113 + v5324)
   t70 = (v5328 + v5082)
   t71 = (v5346 - v5324)
   t72 = (v5362 - v5330)
   t73 = (v5354 - v5372)
   t74 = (v5384 + v5376)
   t75 = (v5330 + v4132)
   t76 = (v5394 + v5372)
   t77 = (v5410 + v5402)
   t78 = zext<?>(v5445)
   t79 = zext<?>(v5448)
   t80 = (v5449 + v5449)
   t81 = (v5443 + v5464)
   t82 = (v5466 - v5456)
   t83 = (v5495 | v5117)
   t84 = (v5515 - v5491)
   t85 = (v5517 * v5497)
   t86 = (v5470 & v5531)
   t87 = (v5540 >> 0x21)
   t88 = (v5549 >> 0x20)
   t89 = zext<?>(v5558)
   t90 = zext<?>(v5574)
   t91 = (v5472 & v5531)
   t92 = zext<?>(v5598)
   t93 = zext<?>(v5607)
   t94 = (v5608 << 0x21)
   t95 = (v5583 + v3952)
   t96 = (v5623 + v5616)
   t97 = (v5631 - v5525)
   t98 = (v5662 - v5527)
   t99 = (v5660 + v5641)
  t100 = (v5678 + v5527)
  t101 = (v5686 + v5694)
  t102 = (v4210 >> 0x25)
  t103 = zext<?>(v5766)
  t104 = zext<?>(v5769)
  t105 = (v5741 & v5777)
  t106 = zext<?>(v5847)
  t107 = (v5860 >> 0x15)
  t108 = zext<?>(v5892)
  t109 = zext<?>(v5900)
  t110 = (v5908 >> 0x16)
  t111 = zext<?>(v5926)
  t112 = zext<?>(v5929)
  t113 = (v5989 << 0x16)
  t114 = (v5901 | v5999)
  t115 = (v5764 >> 0x2b)
  t116 = zext<?>(v6059)
  t117 = zext<?>(v6067)
  t118 = (v6036 >> 0x2c)
  t119 = concat(0x0, (((~(v6091) & ~(v6095)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6130)
  t121 = zext<?>(v6209)
  t122 = zext<?>(v6218)
  t123 = (v6227 << 0x2c)
  t124 = (v6006 & v6242)
  t125 = (v6244 | v6235)
  t126 = (v6327 | v6329)
  t127 = (v6349 - v6273)
  t128 = (v6351 * v6331)
  t129 = (v6523 - v6273)
  t130 = (v6530 - v6359)
  t131 = (v6359 + v6273)
  t132 = (v6550 + v6546)
  t133 = (v6562 | v6329)
  t134 = -(v6273)
  t135 = (v6578 * v6569)
  t136 = (v6586 + v6273)
  t137 = (v6609 * v6611)
  t138 = (v6611 + v6617)
  t139 = (v6613 + v6617)
  t140 = (v6627 - v6635)
  t141 = (v6619 - v6635)
  t142 = (v6635 + v5641)
  t143 = (v6639 * v6663)
  t144 = (v6647 - v6665)
  t145 = (v6655 + v6665)
  t146 = (v6677 + v6685)
  t147 = zext<?>(v6701)
  t148 = zext<?>(v6704)
  t149 = zext<?>(v6712)
  t150 = zext<?>(v6721)
  t151 = zext<?>(v6724)
  t152 = zext<?>(v6732)
  t153 = zext<?>(v6741)
  t154 = zext<?>(v6750)
  t155 = zext<?>(v6759)
  t156 = (v6767 >> 0x16)
  t157 = (v6776 >> 0x15)
  t158 = zext<?>(v6785)
  t159 = concat(0x0, ((v6802 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v6819) & ~(v6823)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6827)
  t162 = zext<?>(v6838)
  t163 = zext<?>(v6843)
  t164 = zext<?>(v6851)
  t165 = zext<?>(v6860)
  t166 = zext<?>(v6869)
  t167 = (v6861 << 0x16)
  t168 = (v6760 | v6877)
  t169 = (v6891 >> 0x2c)
  t170 = (v6699 >> 0x2b)
  t171 = zext<?>(v6907)
  t172 = concat(0x0, ((v6924 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, ((v6944 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6948)
  t175 = zext<?>(v6956)
  t176 = zext<?>(v6971)
  t177 = concat(0x0, ((v6977 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6981)
  t179 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7095)
  t181 = zext<?>(v7103)
  t182 = zext<?>(v7112)
  t183 = zext<?>(v7121)
  t184 = (v6884 & v7130)
  t185 = zext<?>(v7139)
  t186 = (v7140 << 0x2c)
  t187 = (v7132 | v7148)
  t188 = (v7162 * v7164)
  t189 = (v7166 - v7155)
  t190 = (v7180 + v7155)
  t191 = (v7164 - v7184)
  t192 = (v7208 - v7184)
  t193 = (v7218 * v6663)
  t194 = (v7230 + v7226)
  t195 = (v7254 - v7226)
  t196 = (v7266 + v7246)
  t197 = (v7316 - v7318)
  t198 = (v7328 + v7318)
  t199 = (v7351 - v7155)
  t200 = (v7353 * v6331)
  t201 = (v7308 - v7155)
  t202 = (v7155 + v7361)
  t203 = (v7365 - v7361)
  t204 = (v7389 + v7373)
  t205 = (v7613 | v3996)
  t206 = (v7632 * v7615)
  t207 = (v7622 - v7640)
  t208 = (v7652 + v7644)
  t209 = (v7690 + v7640)
  t210 = (v7714 + v7706)
  t211 = (v7716 + v7006)
  t212 = (v7900 * v7898)
  t213 = (v7906 >> 0x20)
  t214 = (v7915 >> 0x3c)
  t215 = (v7908 >> (zext<64>(extract<7:0>(v7917)) & 0x3f))
  t216 = (v7924 ^ v7902)
  t217 = (v7931 * v7898)
  t218 = (v7938 ^ v7894)
  t219 = (v7962 * v7942)
  t220 = (v7968 ^ v7894)
  t221 = (v7970 ^ v7964)
  t222 = (v7942 * v7896)
  t223 = (v7988 - v7984)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v3221)
  t309 = extract<55:48>(v3221)
  t310 = extract<47:40>(v3221)
  t311 = extract<39:32>(v3221)
  t312 = extract<31:24>(v3221)
  t313 = extract<23:16>(v3221)
  t314 = extract<15:8>(v3221)
  t315 = extract<63:56>(v3387)
  t316 = extract<55:48>(v3387)
  t317 = extract<47:40>(v3387)
  t318 = extract<39:32>(v3387)
  t319 = extract<31:24>(v3387)
  t320 = extract<23:16>(v3387)
  t321 = extract<15:8>(v3387)
  t322 = extract<63:56>(v3272)
  t323 = extract<55:48>(v3272)
  t324 = extract<47:40>(v3272)
  t325 = extract<39:32>(v3272)
  t326 = extract<31:24>(v3272)
  t327 = extract<23:16>(v3272)
  t328 = extract<15:8>(v3272)
  t329 = extract<63:56>(v3363)
  t330 = extract<55:48>(v3363)
  t331 = extract<47:40>(v3363)
  t332 = extract<39:32>(v3363)
  t333 = extract<31:24>(v3363)
  t334 = extract<23:16>(v3363)
  t335 = extract<15:8>(v3363)
  t336 = extract<63:56>(v3964)
  t337 = extract<55:48>(v3964)
  t338 = extract<47:40>(v3964)
  t339 = extract<39:32>(v3964)
  t340 = extract<31:24>(v3964)
  t341 = extract<23:16>(v3964)
  t342 = extract<15:8>(v3964)
  t343 = (((v4041 == 0) ? 0x1 : 0x0) & 0x5c)
  t344 = zext<?>(v4059)
  t345 = extract<63:56>(v4092)
  t346 = extract<55:48>(v4092)
  t347 = extract<47:40>(v4092)
  t348 = extract<39:32>(v4092)
  t349 = extract<31:24>(v4092)
  t350 = extract<23:16>(v4092)
  t351 = extract<15:8>(v4092)
  t352 = extract<63:56>(v4117)
  t353 = extract<55:48>(v4117)
  t354 = extract<47:40>(v4117)
  t355 = extract<39:32>(v4117)
  t356 = extract<31:24>(v4117)
  t357 = extract<23:16>(v4117)
  t358 = extract<15:8>(v4117)
  t359 = extract<63:56>(v4145)
  t360 = extract<55:48>(v4145)
  t361 = extract<47:40>(v4145)
  t362 = extract<39:32>(v4145)
  t363 = extract<31:24>(v4145)
  t364 = extract<23:16>(v4145)
  t365 = extract<15:8>(v4145)
  t366 = extract<63:56>(v4158)
  t367 = extract<55:48>(v4158)
  t368 = extract<47:40>(v4158)
  t369 = extract<39:32>(v4158)
  t370 = extract<31:24>(v4158)
  t371 = extract<23:16>(v4158)
  t372 = extract<15:8>(v4158)
  t373 = extract<63:56>(v4171)
  t374 = extract<55:48>(v4171)
  t375 = extract<47:40>(v4171)
  t376 = extract<39:32>(v4171)
  t377 = extract<31:24>(v4171)
  t378 = extract<23:16>(v4171)
  t379 = extract<15:8>(v4171)
  t380 = extract<63:56>(v4184)
  t381 = extract<55:48>(v4184)
  t382 = extract<47:40>(v4184)
  t383 = extract<39:32>(v4184)
  t384 = extract<31:24>(v4184)
  t385 = extract<23:16>(v4184)
  t386 = extract<15:8>(v4184)
  t387 = extract<63:56>(v4197)
  t388 = extract<55:48>(v4197)
  t389 = extract<47:40>(v4197)
  t390 = extract<39:32>(v4197)
  t391 = extract<31:24>(v4197)
  t392 = extract<23:16>(v4197)
  t393 = extract<15:8>(v4197)
  t394 = extract<63:56>(v4212)
  t395 = extract<55:48>(v4212)
  t396 = extract<47:40>(v4212)
  t397 = extract<39:32>(v4212)
  t398 = extract<31:24>(v4212)
  t399 = extract<23:16>(v4212)
  t400 = extract<15:8>(v4212)
  t401 = (((v5135 == 1) ? 0x1 : 0x0) & 0x1)
  t402 = zext<?>(v5146)
  t403 = (extract<31:0>(v5150) & v5147)
  t404 = extract<63:56>(v5153)
  t405 = extract<55:48>(v5153)
  t406 = extract<47:40>(v5153)
  t407 = extract<39:32>(v5153)
  t408 = extract<31:24>(v5152)
  t409 = extract<23:16>(v5152)
  t410 = extract<15:8>(v5152)
  t411 = extract<63:56>(v5424)
  t412 = extract<55:48>(v5424)
  t413 = extract<47:40>(v5424)
  t414 = extract<39:32>(v5424)
  t415 = extract<31:24>(v5424)
  t416 = extract<23:16>(v5424)
  t417 = extract<15:8>(v5424)
  t418 = extract<31:0>(v5443)
  t419 = (v5445 & 0x2d56adf6)
  t420 = extract<63:56>(v5497)
  t421 = extract<55:48>(v5497)
  t422 = extract<47:40>(v5497)
  t423 = extract<39:32>(v5497)
  t424 = extract<31:24>(v5497)
  t425 = extract<23:16>(v5497)
  t426 = extract<15:8>(v5497)
  t427 = (extract<31:0>(v5551) & 0x24ec8a67)
  t428 = (v5533 - v5464)
  t429 = (extract<31:0>(v5542) + zext<?>(v5568))
  t430 = (v5533 - v5583)
  t431 = (v5574 - (v5558 + zext<?>(v5592)))
  t432 = (v5598 + 0x12764533)
  t433 = extract<63:56>(v5698)
  t434 = extract<55:48>(v5698)
  t435 = extract<47:40>(v5698)
  t436 = extract<39:32>(v5698)
  t437 = extract<31:24>(v5698)
  t438 = extract<23:16>(v5698)
  t439 = extract<15:8>(v5698)
  t440 = extract<31:0>(v5764)
  t441 = (v5766 & 0x3fffff)
  t442 = (v5847 & 0x3fffff)
  t443 = extract<31:0>(v5910)
  t444 = (extract<31:0>(v5910) & 0x3fffff)
  t445 = (v5926 & 0x3fffff)
  t446 = (v5929 - v6059)
  t447 = extract<31:0>(v6097)
  t448 = extract<31:0>(v6075)
  t449 = (v6209 + v6130)
  t450 = extract<63:56>(v6331)
  t451 = extract<55:48>(v6331)
  t452 = extract<47:40>(v6331)
  t453 = extract<39:32>(v6331)
  t454 = extract<31:24>(v6331)
  t455 = extract<23:16>(v6331)
  t456 = extract<15:8>(v6331)
  t457 = extract<63:56>(v6590)
  t458 = extract<55:48>(v6590)
  t459 = extract<47:40>(v6590)
  t460 = extract<39:32>(v6590)
  t461 = extract<31:24>(v6590)
  t462 = extract<23:16>(v6590)
  t463 = extract<15:8>(v6590)
  t464 = extract<31:0>(v6699)
  t465 = (v6701 & 0x1b6bdb)
  t466 = (v6704 + v6704)
  t467 = extract<31:0>((v6699 + v6697))
  t468 = (v6721 & 0x3fffff)
  t469 = -(v6712)
  t470 = (v6732 + extract<31:0>(v6699))
  t471 = (v6741 + 0x1b6bdb)
  t472 = (v6750 & 0x3fffff)
  t473 = (extract<31:0>(v6778) & 0x1693e)
  t474 = (v6724 - 0x1b6bdb)
  t475 = (v6759 - v6724)
  t476 = (extract<31:0>(v6769) + extract<31:0>(v6808))
  t477 = extract<31:0>((v6828 + v6836))
  t478 = (v6838 & 0x3fffff)
  t479 = (v6838 - v6785)
  t480 = (v6851 - extract<31:0>(v6825))
  t481 = (0x3fffff & v6860)
  t482 = (extract<31:0>(v6900) & 0xedc19)
  t483 = (v6843 - 0x20b49f)
  t484 = (v6827 & 0x3fffff)
  t485 = (extract<31:0>(v6946) & extract<31:0>(v6808))
  t486 = (v6948 | extract<31:0>(v6930))
  t487 = (v6785 | extract<31:0>(v6825))
  t488 = (extract<31:0>(v6979) & extract<31:0>(v6825))
  t489 = (v6869 - v6843)
  t490 = extract<63:56>(v7006)
  t491 = extract<55:48>(v7006)
  t492 = extract<47:40>(v7006)
  t493 = extract<39:32>(v7006)
  t494 = extract<31:24>(v7006)
  t495 = extract<23:16>(v7006)
  t496 = extract<15:8>(v7006)
  t497 = extract<63:56>(v7019)
  t498 = extract<55:48>(v7019)
  t499 = extract<47:40>(v7019)
  t500 = extract<39:32>(v7019)
  t501 = extract<31:24>(v7019)
  t502 = extract<23:16>(v7019)
  t503 = extract<15:8>(v7019)
  t504 = extract<63:56>(v6554)
  t505 = extract<55:48>(v6554)
  t506 = extract<47:40>(v6554)
  t507 = extract<39:32>(v6554)
  t508 = extract<31:24>(v6554)
  t509 = extract<23:16>(v6554)
  t510 = extract<15:8>(v6554)
  t511 = extract<63:56>(v7043)
  t512 = extract<55:48>(v7043)
  t513 = extract<47:40>(v7043)
  t514 = extract<39:32>(v7043)
  t515 = extract<31:24>(v7043)
  t516 = extract<23:16>(v7043)
  t517 = extract<15:8>(v7043)
  t518 = extract<63:56>(v7056)
  t519 = extract<55:48>(v7056)
  t520 = extract<47:40>(v7056)
  t521 = extract<39:32>(v7056)
  t522 = extract<31:24>(v7056)
  t523 = extract<23:16>(v7056)
  t524 = extract<15:8>(v7056)
  t525 = extract<63:56>(v7069)
  t526 = extract<55:48>(v7069)
  t527 = extract<47:40>(v7069)
  t528 = extract<39:32>(v7069)
  t529 = extract<31:24>(v7069)
  t530 = extract<23:16>(v7069)
  t531 = extract<15:8>(v7069)
  t532 = extract<63:56>(v6689)
  t533 = extract<55:48>(v6689)
  t534 = extract<47:40>(v6689)
  t535 = extract<39:32>(v6689)
  t536 = extract<31:24>(v6689)
  t537 = extract<23:16>(v6689)
  t538 = extract<15:8>(v6689)
  t539 = (extract<31:0>(v7093) | v6981)
  t540 = (v7095 + v6907)
  t541 = (v6956 + extract<31:0>(v6893))
  t542 = (v7112 - v7103)
  t543 = (v7121 + 0xf6e0c)
  t544 = extract<63:56>(v7270)
  t545 = extract<55:48>(v7270)
  t546 = extract<47:40>(v7270)
  t547 = extract<39:32>(v7270)
  t548 = extract<31:24>(v7270)
  t549 = extract<23:16>(v7270)
  t550 = extract<15:8>(v7270)
  t551 = extract<63:56>(v7332)
  t552 = extract<55:48>(v7332)
  t553 = extract<47:40>(v7332)
  t554 = extract<39:32>(v7332)
  t555 = extract<31:24>(v7332)
  t556 = extract<23:16>(v7332)
  t557 = extract<15:8>(v7332)
  t558 = extract<63:56>(v7393)
  t559 = extract<55:48>(v7393)
  t560 = extract<47:40>(v7393)
  t561 = extract<39:32>(v7393)
  t562 = extract<31:24>(v7393)
  t563 = extract<23:16>(v7393)
  t564 = extract<15:8>(v7393)
  t565 = extract<63:56>(v7770)
  t566 = extract<55:48>(v7770)
  t567 = extract<47:40>(v7770)
  t568 = extract<39:32>(v7770)
  t569 = extract<31:24>(v7770)
  t570 = extract<23:16>(v7770)
  t571 = extract<15:8>(v7770)
  t572 = extract<63:56>(v7778)
  t573 = extract<55:48>(v7778)
  t574 = extract<47:40>(v7778)
  t575 = extract<39:32>(v7778)
  t576 = extract<31:24>(v7778)
  t577 = extract<23:16>(v7778)
  t578 = extract<15:8>(v7778)
  t579 = extract<63:56>(v7810)
  t580 = extract<55:48>(v7810)
  t581 = extract<47:40>(v7810)
  t582 = extract<39:32>(v7810)
  t583 = extract<31:24>(v7810)
  t584 = extract<23:16>(v7810)
  t585 = extract<15:8>(v7810)
  t586 = extract<63:56>(v7808)
  t587 = extract<55:48>(v7808)
  t588 = extract<47:40>(v7808)
  t589 = extract<39:32>(v7808)
  t590 = extract<31:24>(v7808)
  t591 = extract<23:16>(v7808)
  t592 = extract<15:8>(v7808)
  t593 = extract<63:56>(v7764)
  t594 = extract<55:48>(v7764)
  t595 = extract<47:40>(v7764)
  t596 = extract<39:32>(v7764)
  t597 = extract<31:24>(v7764)
  t598 = extract<23:16>(v7764)
  t599 = extract<15:8>(v7764)
  t600 = extract<7:0>(v7990)
  t601 = (0x2 * extract<7:0>(v7990))
  t602 = (0x3 * extract<7:0>(v7990))
  t603 = (0x4 * extract<7:0>(v7990))
  t604 = (0x5 * extract<7:0>(v7990))
  t605 = (0x6 * extract<7:0>(v7990))
  t606 = (0x7 * extract<7:0>(v7990))
  t607 = (0x8 * extract<7:0>(v7990))
  t608 = (0x9 * extract<7:0>(v7990))
  t609 = (0xa * extract<7:0>(v7990))
  t610 = (0xb * extract<7:0>(v7990))
  t611 = (0xc * extract<7:0>(v7990))
  t612 = (0xd * extract<7:0>(v7990))
  t613 = (0xe * extract<7:0>(v7990))
  t614 = (0xf * extract<7:0>(v7990))
  t615 = (0x10 * extract<7:0>(v7990))
  t616 = (0x11 * extract<7:0>(v7990))
  t617 = (0x12 * extract<7:0>(v7990))
  t618 = (0x13 * extract<7:0>(v7990))
  t619 = (0x14 * extract<7:0>(v7990))
  t620 = (0x15 * extract<7:0>(v7990))
  t621 = (0x16 * extract<7:0>(v7990))
  t622 = (0x17 * extract<7:0>(v7990))
  t623 = (0x18 * extract<7:0>(v7990))
  t624 = (0x19 * extract<7:0>(v7990))
  t625 = (0x1a * extract<7:0>(v7990))
  t626 = (0x1b * extract<7:0>(v7990))
  t627 = (0x1c * extract<7:0>(v7990))
  t628 = (0x1d * extract<7:0>(v7990))
  t629 = (0x1e * extract<7:0>(v7990))
  t630 = (0x1f * extract<7:0>(v7990))
  t631 = (0x20 * extract<7:0>(v7990))
  t632 = (0x21 * extract<7:0>(v7990))
  t633 = (0x22 * extract<7:0>(v7990))
  t634 = (0x23 * extract<7:0>(v7990))
  t635 = (0x24 * extract<7:0>(v7990))
  t636 = (0x25 * extract<7:0>(v7990))
  t637 = (0x26 * extract<7:0>(v7990))
  t638 = (0x27 * extract<7:0>(v7990))
  t639 = (0x28 * extract<7:0>(v7990))
  t640 = (0x29 * extract<7:0>(v7990))
  t641 = (0x2a * extract<7:0>(v7990))
  t642 = (0x2b * extract<7:0>(v7990))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142288189: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140712fed: mov rbp, rsp
    rbp = v2770;

    // 0x140712ff7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140712fff: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140713007: mov r11, r12
    r11 = v2673;

    // 0x140713021: mov rdx, rcx
    rdx = v2809;

    // 0x14071305c: mov r9, r8
    r9 = v2873;

    // 0x14071306c: setb bl
    rbx = t1;

    // 0x140713072: or bl, r15b
    rbx = t2;

    // 0x140713079: imul r8, rsi
    r8 = v2829;

    // 0x1407130bd: imul r10, rdx
    r10 = v2982;

    // 0x1407130e5: imul rsi, r9
    rsi = v3021;

    // 0x140713109: imul r8, r15
    r8 = v3071;

    // 0x140713140: imul r8, r9
    r8 = v3135;

    // 0x140713164: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140713185: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x14071318c: mov r13, r11
    r13 = v2796;

    // 0x14071319a: imul r9, r15
    r9 = v3174;

    // 0x1407131af: imul rax, rcx
    rax = t3;

    // 0x1407131bd: mov r9, rax
    r9 = v3272;

    // 0x1407131c0: xor r9, rsi
    r9 = t4;

    // 0x1407131c3: imul r9, rsi
    r9 = t5;

    // 0x1407131c7: mov rcx, r9
    rcx = v3287;

    // 0x1407131ca: shr rcx, 0x3c
    rcx = t6;

    // 0x1407131ce: mov rdx, r9
    rdx = v3287;

    // 0x1407131d1: shr rdx, 0x20
    rdx = t7;

    // 0x1407131d5: shr rdx, cl
    rdx = t8;

    // 0x1407131e2: mov rbx, rax
    rbx = v3272;

    // 0x1407131e5: xor rbx, r11
    rbx = t9;

    // 0x1407131e8: imul rbx, r11
    rbx = t10;

    // 0x1407131ec: mov rcx, rbx
    rcx = v3327;

    // 0x1407131ef: shr rcx, 0x3c
    rcx = t11;

    // 0x1407131f3: mov r14, rbx
    r14 = v3327;

    // 0x1407131f6: shr r14, 0x20
    r14 = t12;

    // 0x1407131fa: shr r14, cl
    r14 = t13;

    // 0x1407131fd: xor rdx, r9
    rdx = t14;

    // 0x140713200: imul rdx, rsi
    rdx = t15;

    // 0x140713204: xor r14, rbx
    r14 = t16;

    // 0x140713207: imul r14, r11
    r14 = t17;

    // 0x14071320b: xor r14, rdx
    r14 = t18;

    // 0x140713218: xor rcx, r14
    rcx = t19;

    // 0x140713230: mov r9, rax
    r9 = v3272;

    // 0x140713233: xor r9, rsi
    r9 = t20;

    // 0x140713236: imul r9, rsi
    r9 = t21;

    // 0x14071323a: mov rcx, r9
    rcx = v3427;

    // 0x14071323d: shr rcx, 0x3c
    rcx = t22;

    // 0x140713241: mov r11, r9
    r11 = v3427;

    // 0x140713244: shr r11, 0x20
    r11 = t23;

    // 0x140713248: shr r11, cl
    r11 = t24;

    // 0x14071324b: xor r11, r9
    r11 = t25;

    // 0x14071324e: imul r11, rsi
    r11 = t26;

    // 0x140713256: xor r11, rdx
    r11 = t27;

    // 0x140713263: xor r9, r11
    r9 = t28;

    // 0x140713270: mov r11, rax
    r11 = v3272;

    // 0x140713273: xor r11, rsi
    r11 = t29;

    // 0x140713276: imul r11, rsi
    r11 = t30;

    // 0x14071327a: mov rcx, r11
    rcx = v3505;

    // 0x14071327d: shr rcx, 0x3c
    rcx = t31;

    // 0x140713281: mov r14, r11
    r14 = v3505;

    // 0x140713284: shr r14, 0x20
    r14 = t32;

    // 0x140713288: shr r14, cl
    r14 = t33;

    // 0x14071328b: xor r14, r11
    r14 = t34;

    // 0x14071328e: imul r14, rsi
    r14 = t35;

    // 0x140713292: xor r14, rdx
    r14 = t36;

    // 0x1407132a1: xor rbx, r14
    rbx = t37;

    // 0x1407132a4: sete al
    rax = t38;

    // 0x1407132ab: mov r8, qword ptr [r13 + 0xf0]
    r8 = v2406;

    // 0x1407132bc: mov r13, r8
    r13 = v3581;

    // 0x1407132bf: xor r13, r14
    r13 = v3583;

    // 0x1407132c6: mov rcx, r13
    rcx = v3594;

    // 0x1407132cd: mov r11, r13
    r11 = v3594;

    // 0x1407132e1: mov rax, r8
    rax = v3581;

    // 0x1407132e4: xor rax, rdx
    rax = v3623;

    // 0x1407132eb: mov rcx, rax
    rcx = v3634;

    // 0x1407132f2: mov rsi, rax
    rsi = v3634;

    // 0x14071330d: mov rdx, rsi
    rdx = v3681;

    // 0x140713327: mov r11, r8
    r11 = v3581;

    // 0x14071332a: xor r11, rsi
    r11 = v3703;

    // 0x140713331: mov rcx, r11
    rcx = v3714;

    // 0x140713338: mov r14, r11
    r14 = v3714;

    // 0x140713373: mov r14, r8
    r14 = v3581;

    // 0x140713376: xor r14, rsi
    r14 = v3799;

    // 0x14071337d: mov rcx, r14
    rcx = v3810;

    // 0x140713384: mov r13, r14
    r13 = v3810;

    // 0x1407133b5: mov rsi, rcx
    rsi = v3880;

    // 0x1407133bf: or r9, qword ptr [rbp - 8]
    r9 = t39;

    // 0x1407133f0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2796;

    // 0x1407133f4: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x1407133f8: add rdx, rcx
    rdx = t40;

    // 0x1407133ff: mov r13, rcx
    r13 = v3952;

    // 0x140713411: or rsi, rcx
    rsi = v3996;

    // 0x140713418: mov dl, byte ptr [rbp - 0x18]
    rdx = t41;

    // 0x14071341d: or rbx, r9
    rbx = t42;

    // 0x140713420: setne cl
    rcx = t43;

    // 0x140713423: or cl, dl
    rcx = t43;

    // 0x140713425: and cl, al
    rcx = t44;

    // 0x140713427: movzx eax, cl
    rax = t45;

    // 0x14071342a: or rax, rsi
    rax = t46;

    // 0x140713437: imul rcx, rax
    rcx = t47;

    // 0x140713445: add rdx, rcx
    rdx = t48;

    // 0x140713452: imul rcx, rax
    rcx = t49;

    // 0x140713456: imul rdx, qword ptr [rdi + 0x48]
    rdx = t50;

    // 0x14071346c: add rdx, rcx
    rdx = t51;

    // 0x14071346f: imul rdx, qword ptr [rdi + 0xf8]
    rdx = t52;

    // 0x14071347e: mov r15, qword ptr [rdi]
    r15 = v2710;

    // 0x140713488: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x140713493: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2054;

    // 0x14071349b: mov rcx, qword ptr [rdi + 0x88]
    rcx = v2058;

    // 0x1407134a6: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x1407134b4: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x1407134c2: mov r14, qword ptr [rdi + 0x158]
    r14 = v2059;

    // 0x1407134c9: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x1407134ef: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3251;

    // 0x140713501: mov rax, r8
    rax = v3581;

    // 0x140713504: xor rax, rdx
    rax = v4244;

    // 0x14071350b: mov rcx, rax
    rcx = v4255;

    // 0x140713512: mov rsi, rax
    rsi = v4255;

    // 0x14071351f: mov rdi, rsi
    rdi = v4284;

    // 0x14071352c: mov r10, r8
    r10 = v3581;

    // 0x14071352f: mov rbx, r8
    rbx = v3581;

    // 0x140713532: xor r10, rsi
    r10 = v4293;

    // 0x140713539: mov rcx, r10
    rcx = v4306;

    // 0x140713540: mov rax, r10
    rax = v4306;

    // 0x14071355f: mov rsi, r8
    rsi = v3581;

    // 0x140713562: xor rsi, rdx
    rsi = v4350;

    // 0x140713569: mov rcx, rsi
    rcx = v4361;

    // 0x140713570: mov r10, rsi
    r10 = v4361;

    // 0x14071359b: mov rsi, r8
    rsi = v3581;

    // 0x14071359e: xor rsi, rdx
    rsi = v4417;

    // 0x1407135a5: mov rcx, rsi
    rcx = v4428;

    // 0x1407135ac: mov r10, rsi
    r10 = v4428;

    // 0x1407135cd: add r12, r13
    r12 = v3983;

    // 0x1407135fd: mov r11, r8
    r11 = v3581;

    // 0x140713600: xor r11, rsi
    r11 = v4547;

    // 0x140713607: mov rcx, r11
    rcx = v4558;

    // 0x14071360e: mov r12, r11
    r12 = v4558;

    // 0x140713639: mov rdi, rax
    rdi = v4619;

    // 0x14071364d: mov r11, r8
    r11 = v3581;

    // 0x140713650: xor r11, rdx
    r11 = v4639;

    // 0x140713657: mov rcx, r11
    rcx = v4650;

    // 0x14071365e: mov rax, r11
    rax = v4650;

    // 0x140713672: mov r12, r8
    r12 = v3581;

    // 0x140713675: xor r12, rsi
    r12 = v4679;

    // 0x14071367c: mov rcx, r12
    rcx = v4690;

    // 0x140713683: mov r13, r12
    r13 = v4690;

    // 0x1407136b5: mov rsi, r8
    rsi = v3581;

    // 0x1407136b8: xor rsi, rdx
    rsi = v4757;

    // 0x1407136bf: mov rcx, rsi
    rcx = v4768;

    // 0x1407136c6: mov r12, rsi
    r12 = v4768;

    // 0x1407136cd: shr r12, cl
    r12 = v4783;

    // 0x1407136eb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x1407136f1: mov r8, qword ptr [rbp - 0x10]
    r8 = v2959;

    // 0x140713706: sub rdx, r10
    rdx = v4852;

    // 0x140713709: imul rdx, rsi
    rdx = v4854;

    // 0x14071371e: mov r12, rbx
    r12 = v4297;

    // 0x140713721: xor r12, r11
    r12 = v4875;

    // 0x140713728: mov rcx, r12
    rcx = v4886;

    // 0x14071372f: mov r13, r12
    r13 = v4886;

    // 0x140713759: mov r12, rsi
    r12 = v4957;

    // 0x140713766: mov r11, rbx
    r11 = v4297;

    // 0x140713769: xor r11, rsi
    r11 = v4961;

    // 0x140713770: mov rcx, r11
    rcx = v4972;

    // 0x140713777: mov r13, r11
    r13 = v4972;

    // 0x140713799: add rdx, r10
    rdx = v4862;

    // 0x14071379c: mov rcx, r13
    rcx = v5021;

    // 0x1407137ba: add rax, rdx
    rax = v5039;

    // 0x1407137bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2875;

    // 0x1407137d6: imul rdx, rcx
    rdx = v5103;

    // 0x1407137da: mov rdi, rcx
    rdi = v5111;

    // 0x1407137e4: sete cl
    rcx = t53;

    // 0x1407137e7: and cl, sil
    rcx = t54;

    // 0x1407137ea: movzx ecx, cl
    rcx = t55;

    // 0x1407137ed: mov r11, qword ptr [rbp - 0x20]
    r11 = v3568;

    // 0x1407137f1: and r11d, ecx
    r11 = t56;

    // 0x1407137fe: mov r10, qword ptr [rbp - 0x98]
    r10 = v3272;

    // 0x140713805: xor r10, rsi
    r10 = t57;

    // 0x140713808: imul r10, rsi
    r10 = t58;

    // 0x14071380c: mov rcx, r10
    rcx = v5171;

    // 0x14071380f: shr rcx, 0x3c
    rcx = t59;

    // 0x140713813: mov r9, r10
    r9 = v5171;

    // 0x140713816: shr r9, 0x20
    r9 = t60;

    // 0x14071381a: shr r9, cl
    r9 = t61;

    // 0x14071381d: xor r9, r10
    r9 = t62;

    // 0x140713820: imul r9, rsi
    r9 = t63;

    // 0x140713824: xor r9, qword ptr [rbp - 0x40]
    r9 = t64;

    // 0x140713828: sub r9, rax
    r9 = t65;

    // 0x14071382b: sub r9, rdx
    r9 = t66;

    // 0x140713838: mov r10, rbx
    r10 = v4297;

    // 0x14071383b: xor r10, rsi
    r10 = v5234;

    // 0x140713842: mov rcx, r10
    rcx = v5245;

    // 0x140713849: mov r8, r10
    r8 = v5245;

    // 0x14071385d: add rcx, r9
    rcx = t67;

    // 0x140713873: imul rcx, r11
    rcx = t68;

    // 0x140713877: lea rsi, [rdx + rcx]
    rsi = t69;

    // 0x14071387b: add rsi, rax
    rsi = t70;

    // 0x140713884: sub r8, rcx
    r8 = t71;

    // 0x140713891: sub rax, rsi
    rax = t72;

    // 0x140713894: imul rax, qword ptr [rbp - 0x88]
    rax = v5364;

    // 0x14071389c: sub r8, rax
    r8 = t73;

    // 0x1407138a9: add rcx, r8
    rcx = t74;

    // 0x1407138ac: add rsi, r15
    rsi = t75;

    // 0x1407138af: add rsi, rax
    rsi = t76;

    // 0x1407138bc: add rax, rsi
    rax = t77;

    // 0x1407138c7: add rax, rcx
    rax = v5412;

    // 0x1407138ce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4171;

    // 0x1407138d2: mov ecx, esi
    rcx = t78;

    // 0x1407138d4: and ecx, 0x2d56adf6
    rcx = t79;

    // 0x1407138da: add rcx, rcx
    rcx = t80;

    // 0x1407138e7: lea rax, [rsi + rdx]
    rax = t81;

    // 0x1407138eb: mov r10, rsi
    r10 = v5443;

    // 0x1407138ee: mov rsi, rax
    rsi = v5466;

    // 0x1407138f1: sub rax, rcx
    rax = t82;

    // 0x1407138f4: mov r15, r12
    r15 = v5003;

    // 0x1407138f7: or r15, qword ptr [rbp - 0x18]
    r15 = v4834;

    // 0x1407138fb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3964;

    // 0x1407138ff: imul r8, r15
    r8 = v5489;

    // 0x140713903: mov rcx, r11
    rcx = v5153;

    // 0x140713906: or rcx, rdi
    rcx = t83;

    // 0x14071390d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4484;

    // 0x140713914: sub r9, r8
    r9 = t84;

    // 0x140713917: mov rdi, r8
    rdi = v5491;

    // 0x14071391a: imul r9, rcx
    r9 = t85;

    // 0x140713928: and rsi, r11
    rsi = t86;

    // 0x14071392b: mov rcx, r10
    rcx = v5468;

    // 0x14071392e: shr rcx, 0x21
    rcx = t87;

    // 0x140713932: mov r8, r10
    r8 = v5468;

    // 0x140713935: shr r8, 0x20
    r8 = t88;

    // 0x140713939: and r8d, 0x24ec8a67
    r8 = t89;

    // 0x140713943: adc ecx, 0
    rcx = t90;

    // 0x140713946: and rax, r11
    rax = t91;

    // 0x14071394c: sbb ecx, r8d
    rcx = t92;

    // 0x14071394f: add ecx, 0x12764533
    rcx = t93;

    // 0x140713955: shl rcx, 0x21
    rcx = t94;

    // 0x140713959: add rax, qword ptr [rbp - 0x78]
    rax = t95;

    // 0x14071395d: add rax, rcx
    rax = t96;

    // 0x140713972: mov rcx, rdi
    rcx = v5525;

    // 0x140713975: sub rax, rdi
    rax = t97;

    // 0x140713978: sub rax, r9
    rax = t98;

    // 0x14071397b: add rcx, rdx
    rcx = t99;

    // 0x14071397e: add rcx, r9
    rcx = t100;

    // 0x140713981: imul rax, qword ptr [rbp - 8]
    rax = v5670;

    // 0x140713986: add rcx, rax
    rcx = t101;

    // 0x140713991: mov rcx, rbx
    rcx = v4297;

    // 0x14071399c: mov rax, r14
    rax = v4210;

    // 0x14071399f: shr r14, 0x25
    r14 = t102;

    // 0x1407139a7: add r14, rcx
    r14 = v5737;

    // 0x1407139b0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4158;

    // 0x1407139b4: mov esi, r13d
    rsi = t103;

    // 0x1407139b7: and esi, r12d
    rsi = t104;

    // 0x1407139c4: and rax, rcx
    rax = t105;

    // 0x1407139cd: mov r8, r14
    r8 = v5754;

    // 0x1407139d8: add r8, rax
    r8 = v5793;

    // 0x1407139e6: lea r9d, [r8 + r13]
    r9 = t106;

    // 0x1407139ea: mov r10d, r9d
    r10 = t106;

    // 0x1407139ed: sub r9d, eax
    r9 = t106;

    // 0x1407139f0: mov rcx, r13
    rcx = v5764;

    // 0x1407139f3: shr rcx, 0x15
    rcx = t107;

    // 0x1407139f7: mov rax, r8
    rax = v5814;

    // 0x140713a07: and r10d, r12d
    r10 = t108;

    // 0x140713a0a: and r9d, r12d
    r9 = t109;

    // 0x140713a0d: mov rcx, r13
    rcx = v5764;

    // 0x140713a10: shr rcx, 0x16
    rcx = t110;

    // 0x140713a14: mov rdx, r8
    rdx = v5814;

    // 0x140713a1b: lea r11d, [rdx + rcx]
    r11 = t111;

    // 0x140713a1f: and ecx, r12d
    rcx = t112;

    // 0x140713a33: add r11d, ebx
    r11 = t111;

    // 0x140713a36: mov esi, r11d
    rsi = t111;

    // 0x140713a39: sub r11d, eax
    r11 = t111;

    // 0x140713a3c: sub r11d, edi
    r11 = t111;

    // 0x140713a3f: mov r10d, r11d
    r10 = t111;

    // 0x140713a42: shl r11, 0x16
    r11 = t113;

    // 0x140713a46: or r9, r11
    r9 = t114;

    // 0x140713a49: mov r11, r8
    r11 = v5814;

    // 0x140713a57: mov r11, r13
    r11 = v5764;

    // 0x140713a5a: shr r13, 0x2b
    r13 = t115;

    // 0x140713a65: and esi, r12d
    rsi = t116;

    // 0x140713a68: and r10d, r12d
    r10 = t117;

    // 0x140713a6b: shr r11, 0x2c
    r11 = t118;

    // 0x140713a74: seta r13b
    r13 = t119;

    // 0x140713a87: or ecx, r13d
    rcx = t120;

    // 0x140713aa8: add r14d, r11d
    r14 = t121;

    // 0x140713aab: add r14d, ecx
    r14 = t122;

    // 0x140713aae: sub r14d, esi
    r14 = t122;

    // 0x140713ab1: shl r14, 0x2c
    r14 = t123;

    // 0x140713abf: and r9, rax
    r9 = t124;

    // 0x140713ac2: mov r13, qword ptr [rbp - 0x58]
    r13 = v4297;

    // 0x140713ac6: mov rsi, r13
    rsi = v6251;

    // 0x140713ad7: mov rax, rsi
    rax = v6255;

    // 0x140713add: mov r8, rax
    r8 = v6266;

    // 0x140713ae0: or r9, r14
    r9 = t125;

    // 0x140713ae8: mov rax, r13
    rax = v6251;

    // 0x140713b0c: mov rbx, r15
    rbx = v5482;

    // 0x140713b13: mov rdi, rbx
    rdi = v6320;

    // 0x140713b16: mov r10, qword ptr [rbp - 0x20]
    r10 = v5153;

    // 0x140713b1a: or rdi, r10
    rdi = t126;

    // 0x140713b21: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4145;

    // 0x140713b28: sub rsi, r9
    rsi = t127;

    // 0x140713b2b: imul rsi, rdi
    rsi = t128;

    // 0x140713b2f: add rax, r8
    rax = v6271;

    // 0x140713b46: add rcx, rax
    rcx = v6388;

    // 0x140713b49: add rdi, rdi
    rdi = v6381;

    // 0x140713b4c: mov r8, rcx
    r8 = v6390;

    // 0x140713b4f: sub rcx, rdi
    rcx = v6390;

    // 0x140713b55: mov rdi, rax
    rdi = v6363;

    // 0x140713b6a: mov rdx, r8
    rdx = v6439;

    // 0x140713b8f: sub rdi, r9
    rdi = t129;

    // 0x140713b92: sub rdi, rsi
    rdi = t130;

    // 0x140713b95: lea rax, [rsi + r9]
    rax = t131;

    // 0x140713b99: mov rsi, qword ptr [rbp - 8]
    rsi = v4009;

    // 0x140713b9d: imul rdi, rsi
    rdi = v6538;

    // 0x140713ba1: add rdi, rax
    rdi = t132;

    // 0x140713ba7: or rbx, r10
    rbx = t133;

    // 0x140713baa: mov rax, r13
    rax = v6251;

    // 0x140713bad: sub rax, r9
    rax = t134;

    // 0x140713bb0: imul rax, rbx
    rax = t135;

    // 0x140713bb4: add rax, r9
    rax = t136;

    // 0x140713bc5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4184;

    // 0x140713bcc: imul rax, rcx
    rax = t137;

    // 0x140713bd0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3952;

    // 0x140713bd4: add rcx, rdx
    rcx = t138;

    // 0x140713bd7: add rax, rdx
    rax = t139;

    // 0x140713bda: imul r15, rcx
    r15 = v6619;

    // 0x140713bde: sub rax, r15
    rax = t140;

    // 0x140713be1: sub rcx, r15
    rcx = t141;

    // 0x140713be4: add r15, qword ptr [rbp - 0x38]
    r15 = t142;

    // 0x140713be8: mov r13, qword ptr [rbp - 0x28]
    r13 = v5497;

    // 0x140713bec: imul rax, r13
    rax = t143;

    // 0x140713bf0: sub rcx, rax
    rcx = t144;

    // 0x140713bf3: add r15, rax
    r15 = t145;

    // 0x140713bf6: imul rcx, rsi
    rcx = v6669;

    // 0x140713bfa: add r15, rcx
    r15 = t146;

    // 0x140713c02: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4171;

    // 0x140713c06: mov eax, esi
    rax = t147;

    // 0x140713c08: and eax, edx
    rax = t148;

    // 0x140713c0a: add eax, eax
    rax = t149;

    // 0x140713c0c: lea r9d, [rsi + rdx]
    r9 = t150;

    // 0x140713c10: and r9d, r12d
    r9 = t151;

    // 0x140713c13: neg eax
    rax = t152;

    // 0x140713c15: add eax, esi
    rax = t153;

    // 0x140713c17: add eax, 0x1b6bdb
    rax = t154;

    // 0x140713c1c: and eax, r12d
    rax = t155;

    // 0x140713c1f: mov r8, rsi
    r8 = v6699;

    // 0x140713c22: shr r8, 0x16
    r8 = t156;

    // 0x140713c26: mov rcx, rsi
    rcx = v6699;

    // 0x140713c29: shr rcx, 0x15
    rcx = t157;

    // 0x140713c2d: and ecx, 0x1693e
    rcx = t158;

    // 0x140713c38: setb bl
    rbx = t159;

    // 0x140713c40: seta dl
    rdx = t160;

    // 0x140713c43: add r8d, ebx
    r8 = t161;

    // 0x140713c4c: lea r9d, [r8 + r10]
    r9 = t162;

    // 0x140713c50: mov r11d, r9d
    r11 = t162;

    // 0x140713c53: and r11d, r12d
    r11 = t163;

    // 0x140713c56: sub r9d, ecx
    r9 = t164;

    // 0x140713c59: sub r9d, edx
    r9 = t165;

    // 0x140713c5c: and r12d, r9d
    r12 = t166;

    // 0x140713c5f: shl r9, 0x16
    r9 = t167;

    // 0x140713c63: or rax, r9
    rax = t168;

    // 0x140713c66: mov r9, rsi
    r9 = v6699;

    // 0x140713c69: shr r9, 0x2c
    r9 = t169;

    // 0x140713c6d: shr rsi, 0x2b
    rsi = t170;

    // 0x140713c71: and esi, 0xedc19
    rsi = t171;

    // 0x140713c7d: setb r14b
    r14 = t172;

    // 0x140713c8b: sete r10b
    r10 = t173;

    // 0x140713c8f: and r10d, ebx
    r10 = t174;

    // 0x140713c92: or r10d, r14d
    r10 = t175;

    // 0x140713c97: or ecx, edx
    rcx = t176;

    // 0x140713c99: sete bl
    rbx = t177;

    // 0x140713c9c: and ebx, edx
    rbx = t178;

    // 0x140713ca3: mov r12, qword ptr [rbp - 0x80]
    r12 = v2796;

    // 0x140713ca7: mov r11, qword ptr [rbp - 0x40]
    r11 = v5424;

    // 0x140713caf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5698;

    // 0x140713cbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4092;

    // 0x140713cc9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6590;

    // 0x140713cd5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4117;

    // 0x140713cec: seta cl
    rcx = t179;

    // 0x140713cef: or ecx, ebx
    rcx = t180;

    // 0x140713cf1: add ecx, esi
    rcx = t181;

    // 0x140713cf3: add r10d, r9d
    r10 = t182;

    // 0x140713cf6: sub r10d, ecx
    r10 = t183;

    // 0x140713d03: and rax, rcx
    rax = t184;

    // 0x140713d06: add r10d, 0xf6e0c
    r10 = t185;

    // 0x140713d0d: shl r10, 0x2c
    r10 = t186;

    // 0x140713d11: or rax, r10
    rax = t187;

    // 0x140713d1e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3221;

    // 0x140713d25: imul rcx, rdi
    rcx = t188;

    // 0x140713d29: sub rcx, rax
    rcx = t189;

    // 0x140713d2c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4834;

    // 0x140713d30: imul rcx, rsi
    rcx = v7170;

    // 0x140713d34: add rcx, rax
    rcx = t190;

    // 0x140713d37: sub rdi, rcx
    rdi = t191;

    // 0x140713d3a: mov rdx, rdi
    rdx = v7192;

    // 0x140713d3d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5003;

    // 0x140713d48: mov r8, qword ptr [rbp - 0x98]
    r8 = v3272;

    // 0x140713d4f: sub r8, rcx
    r8 = t192;

    // 0x140713d52: sub r8, rdx
    r8 = v7210;

    // 0x140713d55: imul r8, r13
    r8 = t193;

    // 0x140713d59: add rcx, rdx
    rcx = v7184;

    // 0x140713d5c: sub rdi, rdx
    rdi = v7192;

    // 0x140713d5f: add rcx, r8
    rcx = t194;

    // 0x140713d62: mov rdx, rdi
    rdx = v7238;

    // 0x140713d65: sub rdx, r8
    rdx = t195;

    // 0x140713d68: mov r8, qword ptr [rbp - 8]
    r8 = v4009;

    // 0x140713d6c: imul rdx, r8
    rdx = v7256;

    // 0x140713d70: add rdx, rcx
    rdx = t196;

    // 0x140713d9d: mov rcx, rdx
    rcx = v7308;

    // 0x140713da0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4197;

    // 0x140713da7: sub rcx, rdi
    rcx = t197;

    // 0x140713daa: imul rcx, r8
    rcx = v7320;

    // 0x140713dae: add rcx, rdi
    rcx = t198;

    // 0x140713db9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4212;

    // 0x140713dc0: sub rcx, rax
    rcx = t199;

    // 0x140713dc3: imul rcx, qword ptr [rbp - 0x30]
    rcx = t200;

    // 0x140713dc8: sub rdx, rax
    rdx = t201;

    // 0x140713dcb: add rax, rcx
    rax = t202;

    // 0x140713dce: sub rdx, rcx
    rdx = t203;

    // 0x140713dd1: imul rdx, r8
    rdx = v7381;

    // 0x140713dd5: add rdx, rax
    rdx = t204;

    // 0x140713dea: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4503;

    // 0x140713df1: imul rax, rsi
    rax = v7416;

    // 0x140713df8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5021;

    // 0x140713e13: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5295;

    // 0x140713e1a: sub rdx, rcx
    rdx = v7462;

    // 0x140713e1d: mov r8, rdx
    r8 = v7470;

    // 0x140713e34: add rax, rcx
    rax = v7490;

    // 0x140713e44: mov r10, qword ptr [rbp - 0x90]
    r10 = v3880;

    // 0x140713e4f: add rcx, rdx
    rcx = v7508;

    // 0x140713e64: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4619;

    // 0x140713e87: add rcx, rdx
    rcx = v7555;

    // 0x140713e8a: imul rcx, rsi
    rcx = v7557;

    // 0x140713ea2: sub rdx, rsi
    rdx = v7569;

    // 0x140713eb2: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7601;

    // 0x140713eb7: mov r9, qword ptr [rbp - 0x20]
    r9 = v5153;

    // 0x140713ebb: or r9, qword ptr [rbp - 0x88]
    r9 = t205;

    // 0x140713ed2: imul r8, r9
    r8 = t206;

    // 0x140713ed6: sub rdx, r8
    rdx = t207;

    // 0x140713ee3: add r9, rdx
    r9 = t208;

    // 0x140713eea: add rax, qword ptr [rbp - 0x108]
    rax = v3182;

    // 0x140713ef4: add rax, rsi
    rax = v7674;

    // 0x140713efa: add rax, r8
    rax = t209;

    // 0x140713efd: add rax, r9
    rax = v7698;

    // 0x140713f0a: add rcx, rax
    rcx = t210;

    // 0x140713f0d: add rcx, r11
    rcx = t211;

    // 0x140713f17: pop rbp
    rbp = v2057;

    // 0x14049f861: mov rsp, r12
    rsp = v7004;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7019;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6554;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7043;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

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
    rax = v7056;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7069;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6689;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7270;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7332;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7393;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7814;

    // 0x14001603c: mov rax, rcx
    rax = v7758;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7758;

    // 0x140016056: imul r10, r9
    r10 = t212;

    // 0x14001605a: mov rbx, r10
    rbx = v7902;

    // 0x14001605d: shr rbx, 0x20
    rbx = t213;

    // 0x140016061: mov rcx, r10
    rcx = v7902;

    // 0x140016064: shr rcx, 0x3c
    rcx = t214;

    // 0x140016068: shr rbx, cl
    rbx = t215;

    // 0x14001606b: xor rbx, r10
    rbx = t216;

    // 0x14001606e: imul rbx, r9
    rbx = t217;

    // 0x140016072: xor rbx, rax
    rbx = t218;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t219;

    // 0x140016099: xor rdi, rax
    rdi = t220;

    // 0x14001609c: xor rdi, rcx
    rdi = t221;

    // 0x14001609f: imul rbx, rdx
    rbx = t222;

    // 0x1400160aa: sub rax, rbx
    rax = t223;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7977;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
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
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x14038f3cb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14228819a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422881ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140712fec: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140713041: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x25ab97ba7dfb1f9a;

    // 0x140713055: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x50db5e5c8fcdb96c;

    // 0x140713069: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x50db5e5c8fcdb96b;

    // 0x140713080: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1407130a3: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x7bc98c2db560ca24;

    // 0x1407130a9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2959;

    // 0x1407130e1: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x14071316b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3182;

    // 0x14071318f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140713193: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v3221;

    // 0x1407131a1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3251;

    // 0x14071321b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t315;
    *(uint8_t*)0x7fff001fee2e = t316;
    *(uint8_t*)0x7fff001fee2d = t317;
    *(uint8_t*)0x7fff001fee2c = t318;
    *(uint8_t*)0x7fff001fee2b = t319;
    *(uint8_t*)0x7fff001fee2a = t320;
    *(uint8_t*)0x7fff001fee29 = t321;
    *(uint64_t*)0x7fff001fee28 = v3387;

    // 0x140713229: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t322;
    *(uint8_t*)0x7fff001fed9e = t323;
    *(uint8_t*)0x7fff001fed9d = t324;
    *(uint8_t*)0x7fff001fed9c = t325;
    *(uint8_t*)0x7fff001fed9b = t326;
    *(uint8_t*)0x7fff001fed9a = t327;
    *(uint8_t*)0x7fff001fed99 = t328;
    *(uint64_t*)0x7fff001fed98 = v3272;

    // 0x140713252: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v3363;

    // 0x1407132a7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3568;

    // 0x14071334c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3692;

    // 0x1407133a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x925afce139c046f8;

    // 0x1407133b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3880;

    // 0x1407133c3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0x45;
    *(uint8_t*)0x7fff001fedc5 = 0x64;
    *(uint8_t*)0x7fff001fedc4 = 0x68;
    *(uint8_t*)0x7fff001fedc3 = 0xfa;
    *(uint8_t*)0x7fff001fedc2 = 0xbc;
    *(uint8_t*)0x7fff001fedc1 = 0xf6;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1407133df: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3931;

    // 0x1407133fb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t336;
    *(uint8_t*)0x7fff001fedd6 = t337;
    *(uint8_t*)0x7fff001fedd5 = t338;
    *(uint8_t*)0x7fff001fedd4 = t339;
    *(uint8_t*)0x7fff001fedd3 = t340;
    *(uint8_t*)0x7fff001fedd2 = t341;
    *(uint8_t*)0x7fff001fedd1 = t342;
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x140713402: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x96;
    *(uint8_t*)0x7fff001fedbe = 0x20;
    *(uint8_t*)0x7fff001fedbd = 0xcd;
    *(uint8_t*)0x7fff001fedbc = 0x48;
    *(uint8_t*)0x7fff001fedbb = 0xb9;
    *(uint8_t*)0x7fff001fedba = 0x83;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v3952;

    // 0x14071340a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3996;

    // 0x140713414: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4009;

    // 0x140713427: movzx eax, cl
    *(bytes<0>*)<sym> = t343;
    *(bytes<0>*)<sym> = t344;

    // 0x14071345b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t345;
    *(uint8_t*)0x7fff001fed4e = t346;
    *(uint8_t*)0x7fff001fed4d = t347;
    *(uint8_t*)0x7fff001fed4c = t348;
    *(uint8_t*)0x7fff001fed4b = t349;
    *(uint8_t*)0x7fff001fed4a = t350;
    *(uint8_t*)0x7fff001fed49 = t351;
    *(uint64_t*)0x7fff001fed48 = v4092;

    // 0x140713477: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t352;
    *(uint8_t*)0x7fff001fed56 = t353;
    *(uint8_t*)0x7fff001fed55 = t354;
    *(uint8_t*)0x7fff001fed54 = t355;
    *(uint8_t*)0x7fff001fed53 = t356;
    *(uint8_t*)0x7fff001fed52 = t357;
    *(uint8_t*)0x7fff001fed51 = t358;
    *(uint64_t*)0x7fff001fed50 = v4117;

    // 0x140713481: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xa3;
    *(uint8_t*)0x7fff001fed7e = 0x99;
    *(uint8_t*)0x7fff001fed7d = 0x16;
    *(uint8_t*)0x7fff001fed7c = 0xec;
    *(uint8_t*)0x7fff001fed7b = 0x2d;
    *(uint8_t*)0x7fff001fed7a = 0x48;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v4132;

    // 0x14071348c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v4145;

    // 0x140713497: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t366;
    *(uint8_t*)0x7fff001fee06 = t367;
    *(uint8_t*)0x7fff001fee05 = t368;
    *(uint8_t*)0x7fff001fee04 = t369;
    *(uint8_t*)0x7fff001fee03 = t370;
    *(uint8_t*)0x7fff001fee02 = t371;
    *(uint8_t*)0x7fff001fee01 = t372;
    *(uint64_t*)0x7fff001fee00 = v4158;

    // 0x1407134a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v4171;

    // 0x1407134ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t380;
    *(uint8_t*)0x7fff001fed66 = t381;
    *(uint8_t*)0x7fff001fed65 = t382;
    *(uint8_t*)0x7fff001fed64 = t383;
    *(uint8_t*)0x7fff001fed63 = t384;
    *(uint8_t*)0x7fff001fed62 = t385;
    *(uint8_t*)0x7fff001fed61 = t386;
    *(uint64_t*)0x7fff001fed60 = v4184;

    // 0x1407134bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t387;
    *(uint8_t*)0x7fff001fed46 = t388;
    *(uint8_t*)0x7fff001fed45 = t389;
    *(uint8_t*)0x7fff001fed44 = t390;
    *(uint8_t*)0x7fff001fed43 = t391;
    *(uint8_t*)0x7fff001fed42 = t392;
    *(uint8_t*)0x7fff001fed41 = t393;
    *(uint64_t*)0x7fff001fed40 = v4197;

    // 0x1407134d0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t394;
    *(uint8_t*)0x7fff001fed3e = t395;
    *(uint8_t*)0x7fff001fed3d = t396;
    *(uint8_t*)0x7fff001fed3c = t397;
    *(uint8_t*)0x7fff001fed3b = t398;
    *(uint8_t*)0x7fff001fed3a = t399;
    *(uint8_t*)0x7fff001fed39 = t400;
    *(uint64_t*)0x7fff001fed38 = v4212;

    // 0x1407134f3: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4231;

    // 0x1407135d0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x96;
    *(uint8_t*)0x7fff001fed8e = 0x20;
    *(uint8_t*)0x7fff001fed8d = 0xcd;
    *(uint8_t*)0x7fff001fed8c = 0x48;
    *(uint8_t*)0x7fff001fed8b = 0xb9;
    *(uint8_t*)0x7fff001fed8a = 0x83;
    *(uint8_t*)0x7fff001fed89 = 0x99;
    *(uint64_t*)0x7fff001fed88 = v4484;

    // 0x1407135da: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x7c;
    *(uint8_t*)0x7fff001fede6 = 0xd9;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0xe6;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v4503;

    // 0x14071362c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x389e40d047d2a364;

    // 0x14071363c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4619;

    // 0x1407136f8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x140713752: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2e73a6617bfc63bf;

    // 0x140713792: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0xaa;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x16;
    *(uint8_t*)0x7fff001fed6a = 0xe7;
    *(uint8_t*)0x7fff001fed69 = 0xc9;
    *(uint64_t*)0x7fff001fed68 = v5021;

    // 0x1407137b3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5003;

    // 0x1407137dd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5111;

    // 0x1407137e1: test r9, r9
    *(bytes<0>*)<sym> = v3900;

    // 0x1407137ea: movzx ecx, cl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1407137f1: and r11d, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x14071386b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xc1;
    *(uint8_t*)0x7fff001fedee = 0x9a;
    *(uint8_t*)0x7fff001feded = 0xa0;
    *(uint8_t*)0x7fff001fedec = 0xed;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0xe6;
    *(uint8_t*)0x7fff001fede9 = 0x21;
    *(uint64_t*)0x7fff001fede8 = v5295;

    // 0x14071386f: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t404;
    *(uint8_t*)0x7fff001fee16 = t405;
    *(uint8_t*)0x7fff001fee15 = t406;
    *(uint8_t*)0x7fff001fee14 = t407;
    *(uint8_t*)0x7fff001fee13 = t408;
    *(uint8_t*)0x7fff001fee12 = t409;
    *(uint8_t*)0x7fff001fee11 = t410;
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x1407138ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t411;
    *(uint8_t*)0x7fff001fedf6 = t412;
    *(uint8_t*)0x7fff001fedf5 = t413;
    *(uint8_t*)0x7fff001fedf4 = t414;
    *(uint8_t*)0x7fff001fedf3 = t415;
    *(uint8_t*)0x7fff001fedf2 = t416;
    *(uint8_t*)0x7fff001fedf1 = t417;
    *(uint64_t*)0x7fff001fedf0 = v5424;

    // 0x1407138d2: mov ecx, esi
    *(bytes<0>*)<sym> = t418;

    // 0x1407138d4: and ecx, 0x2d56adf6
    *(bytes<0>*)<sym> = t419;

    // 0x140713909: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v5497;

    // 0x140713939: and r8d, 0x24ec8a67
    *(bytes<0>*)<sym> = t427;

    // 0x140713940: cmp rsi, rdx
    *(bytes<0>*)<sym> = t428;

    // 0x140713943: adc ecx, 0
    *(bytes<0>*)<sym> = t429;

    // 0x140713949: cmp rsi, rax
    *(bytes<0>*)<sym> = t430;

    // 0x14071394c: sbb ecx, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x14071394f: add ecx, 0x12764533
    *(bytes<0>*)<sym> = t432;

    // 0x14071396e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x69;
    *(uint8_t*)0x7fff001fedfe = 0xdf;
    *(uint8_t*)0x7fff001fedfd = 0x32;
    *(uint8_t*)0x7fff001fedfc = 0xb7;
    *(uint8_t*)0x7fff001fedfb = 0x46;
    *(uint8_t*)0x7fff001fedfa = 0x7c;
    *(uint8_t*)0x7fff001fedf9 = 0x66;
    *(uint64_t*)0x7fff001fedf8 = v5641;

    // 0x140713989: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t433;
    *(uint8_t*)0x7fff001fedd6 = t434;
    *(uint8_t*)0x7fff001fedd5 = t435;
    *(uint8_t*)0x7fff001fedd4 = t436;
    *(uint8_t*)0x7fff001fedd3 = t437;
    *(uint8_t*)0x7fff001fedd2 = t438;
    *(uint8_t*)0x7fff001fedd1 = t439;
    *(uint64_t*)0x7fff001fedd0 = v5698;

    // 0x14071398d: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4297;

    // 0x1407139b4: mov esi, r13d
    *(bytes<0>*)<sym> = t440;

    // 0x1407139b7: and esi, r12d
    *(bytes<0>*)<sym> = t441;

    // 0x1407139e6: lea r9d, [r8 + r13]
    *(bytes<0>*)<sym> = t440;

    // 0x140713a07: and r10d, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x140713a0a: and r9d, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x140713a1b: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x140713a1f: and ecx, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x140713a24: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a2c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a65: and esi, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x140713a68: and r10d, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x140713a72: cmp ecx, esi
    *(bytes<0>*)<sym> = t446;

    // 0x140713a7c: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a87: or ecx, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x140713a8c: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a98: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713aa8: add r14d, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x140713aab: add r14d, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x140713b1d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v6331;

    // 0x140713b71: cmp edx, 0x7cbbf913
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713b7d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713bb7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v6590;

    // 0x140713c06: mov eax, esi
    *(bytes<0>*)<sym> = t464;

    // 0x140713c08: and eax, edx
    *(bytes<0>*)<sym> = t465;

    // 0x140713c0a: add eax, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140713c0c: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t467;

    // 0x140713c10: and r9d, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x140713c13: neg eax
    *(bytes<0>*)<sym> = t469;

    // 0x140713c15: add eax, esi
    *(bytes<0>*)<sym> = t470;

    // 0x140713c17: add eax, 0x1b6bdb
    *(bytes<0>*)<sym> = t471;

    // 0x140713c1c: and eax, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x140713c2d: and ecx, 0x1693e
    *(bytes<0>*)<sym> = t473;

    // 0x140713c35: cmp r9d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x140713c3d: cmp eax, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x140713c43: add r8d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x140713c4c: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t477;

    // 0x140713c53: and r11d, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x140713c56: sub r9d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x140713c59: sub r9d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x140713c5c: and r12d, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x140713c71: and esi, 0xedc19
    *(bytes<0>*)<sym> = t482;

    // 0x140713c7a: cmp r11d, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x140713c84: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t484;

    // 0x140713c8f: and r10d, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x140713c92: or r10d, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x140713c97: or ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x140713c9c: and ebx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140713ca0: cmp r12d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x140713cab: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t490;
    *(uint8_t*)0x7fff001fee46 = t491;
    *(uint8_t*)0x7fff001fee45 = t492;
    *(uint8_t*)0x7fff001fee44 = t493;
    *(uint8_t*)0x7fff001fee43 = t494;
    *(uint8_t*)0x7fff001fee42 = t495;
    *(uint8_t*)0x7fff001fee41 = t496;
    *(uint64_t*)0x7fff001fee40 = v7006;

    // 0x140713cb3: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t497;
    *(uint8_t*)0x7fff001fee4e = t498;
    *(uint8_t*)0x7fff001fee4d = t499;
    *(uint8_t*)0x7fff001fee4c = t500;
    *(uint8_t*)0x7fff001fee4b = t501;
    *(uint8_t*)0x7fff001fee4a = t502;
    *(uint8_t*)0x7fff001fee49 = t503;
    *(uint64_t*)0x7fff001fee48 = v7019;

    // 0x140713cb8: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t504;
    *(uint8_t*)0x7fff001fee76 = t505;
    *(uint8_t*)0x7fff001fee75 = t506;
    *(uint8_t*)0x7fff001fee74 = t507;
    *(uint8_t*)0x7fff001fee73 = t508;
    *(uint8_t*)0x7fff001fee72 = t509;
    *(uint8_t*)0x7fff001fee71 = t510;
    *(uint64_t*)0x7fff001fee70 = v6554;

    // 0x140713cc4: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t511;
    *(uint8_t*)0x7fff001fee8e = t512;
    *(uint8_t*)0x7fff001fee8d = t513;
    *(uint8_t*)0x7fff001fee8c = t514;
    *(uint8_t*)0x7fff001fee8b = t515;
    *(uint8_t*)0x7fff001fee8a = t516;
    *(uint8_t*)0x7fff001fee89 = t517;
    *(uint64_t*)0x7fff001fee88 = v7043;

    // 0x140713ccd: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v7056;

    // 0x140713cdc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v7069;

    // 0x140713ce4: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t532;
    *(uint8_t*)0x7fff001fef46 = t533;
    *(uint8_t*)0x7fff001fef45 = t534;
    *(uint8_t*)0x7fff001fef44 = t535;
    *(uint8_t*)0x7fff001fef43 = t536;
    *(uint8_t*)0x7fff001fef42 = t537;
    *(uint8_t*)0x7fff001fef41 = t538;
    *(uint64_t*)0x7fff001fef40 = v6689;

    // 0x140713cef: or ecx, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x140713cf1: add ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x140713cf3: add r10d, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x140713cf6: sub r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x140713d06: add r10d, 0xf6e0c
    *(bytes<0>*)<sym> = t543;

    // 0x140713d73: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
    *(uint64_t*)0x7fff001fef60 = v7270;

    // 0x140713db1: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t551;
    *(uint8_t*)0x7fff001fef96 = t552;
    *(uint8_t*)0x7fff001fef95 = t553;
    *(uint8_t*)0x7fff001fef94 = t554;
    *(uint8_t*)0x7fff001fef93 = t555;
    *(uint8_t*)0x7fff001fef92 = t556;
    *(uint8_t*)0x7fff001fef91 = t557;
    *(uint64_t*)0x7fff001fef90 = v7332;

    // 0x140713dd8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
    *(uint64_t*)0x7fff001fefb0 = v7393;

    // 0x140713e52: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7522;

    // 0x14049f864: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14049f869;

    // 0x14049f871: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14049f875;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v7770;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v7778;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v7810;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v7808;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t593;
    *(uint8_t*)0x7fff001ff05e = t594;
    *(uint8_t*)0x7fff001ff05d = t595;
    *(uint8_t*)0x7fff001ff05c = t596;
    *(uint8_t*)0x7fff001ff05b = t597;
    *(uint8_t*)0x7fff001ff05a = t598;
    *(uint8_t*)0x7fff001ff059 = t599;
    *(uint64_t*)0x7fff001ff058 = v7764;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x3e1d7ae9a8f353b6: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t600;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t600;

    // 0x3e1d7ae9a8f353b8: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t601;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t601;

    // 0x3e1d7ae9a8f353ba: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t602;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t602;

    // 0x3e1d7ae9a8f353bc: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t603;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t603;

    // 0x3e1d7ae9a8f353be: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t604;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t604;

    // 0x3e1d7ae9a8f353c0: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t605;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t605;

    // 0x3e1d7ae9a8f353c2: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t606;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t606;

    // 0x3e1d7ae9a8f353c4: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t607;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t607;

    // 0x3e1d7ae9a8f353c6: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t608;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t608;

    // 0x3e1d7ae9a8f353c8: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t609;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t609;

    // 0x3e1d7ae9a8f353ca: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t610;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t610;

    // 0x3e1d7ae9a8f353cc: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t611;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t611;

    // 0x3e1d7ae9a8f353ce: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t612;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t612;

    // 0x3e1d7ae9a8f353d0: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t613;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t613;

    // 0x3e1d7ae9a8f353d2: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t614;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t614;

    // 0x3e1d7ae9a8f353d4: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t615;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t615;

    // 0x3e1d7ae9a8f353d6: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t616;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t616;

    // 0x3e1d7ae9a8f353d8: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t617;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t617;

    // 0x3e1d7ae9a8f353da: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t618;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t618;

    // 0x3e1d7ae9a8f353dc: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t619;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t619;

    // 0x3e1d7ae9a8f353de: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t620;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t620;

    // 0x3e1d7ae9a8f353e0: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t621;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t621;

    // 0x3e1d7ae9a8f353e2: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t622;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t622;

    // 0x3e1d7ae9a8f353e4: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t623;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t623;

    // 0x3e1d7ae9a8f353e6: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t624;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t624;

    // 0x3e1d7ae9a8f353e8: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t625;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t625;

    // 0x3e1d7ae9a8f353ea: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t626;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t626;

    // 0x3e1d7ae9a8f353ec: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t627;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t627;

    // 0x3e1d7ae9a8f353ee: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t628;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t628;

    // 0x3e1d7ae9a8f353f0: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t629;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t629;

    // 0x3e1d7ae9a8f353f2: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t630;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t630;

    // 0x3e1d7ae9a8f353f4: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t631;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t631;

    // 0x3e1d7ae9a8f353f6: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t632;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t632;

    // 0x3e1d7ae9a8f353f8: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t633;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t633;

    // 0x3e1d7ae9a8f353fa: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t634;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t634;

    // 0x3e1d7ae9a8f353fc: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t635;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t635;

    // 0x3e1d7ae9a8f353fe: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t636;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t636;

    // 0x3e1d7ae9a8f35400: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t637;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t637;

    // 0x3e1d7ae9a8f35402: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t638;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t638;

    // 0x3e1d7ae9a8f35404: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t639;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t639;

    // 0x3e1d7ae9a8f35406: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t640;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t640;

    // 0x3e1d7ae9a8f35408: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t641;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t641;

    // 0x3e1d7ae9a8f3540a: add byte ptr [rax], al
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t642;
    *(uint8_t*)0x3e1d7ae9a8f353b6 = t642;
```
