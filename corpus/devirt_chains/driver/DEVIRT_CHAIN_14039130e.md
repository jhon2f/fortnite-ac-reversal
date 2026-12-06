# Devirtualized pseudocode — chain driver_14039130e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039130e` |
| seed | `0xf4644e7d6d9f333b` |
| insns_emulated | `1177` |
| expected_insns | `2186` |
| halt_reason | `cpu_fault=3 (disasm='sidt [rax]' va=0x14040600f)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14040600f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 1387 |
| stmts after lifting | 2419 |
| constant-only writes before fold | 1293 |
| constant-only writes after fold  | 1293 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 732 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff080
   rcx = 0x140405fff
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0xaf2c098a1768ec69
   rsp = 0x7fff001fee38
   rip = 0x14040600f
```

## CSE common sub-expressions

```
    t1 = (v3500 * v3498)
    t2 = (v3502 + v2948)
    t3 = (v5525 ^ v5521)
    t4 = (v5527 * v5521)
    t5 = (v5538 >> 0x3c)
    t6 = (v5547 >> 0x20)
    t7 = (v5549 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
    t8 = (v5556 ^ v5534)
    t9 = (v5571 * v5521)
   t10 = (v5584 ^ v5582)
   t11 = (v5586 * v5582)
   t12 = (v5597 >> 0x3c)
   t13 = (v5606 >> 0x20)
   t14 = (v5608 >> (zext<64>(extract<7:0>(v5599)) & 0x3f))
   t15 = (v5615 ^ v5593)
   t16 = (v5622 * v5582)
   t17 = (v5578 ^ v5629)
   t18 = (v5640 ^ v5633)
   t19 = (v5651 ^ v5649)
   t20 = (v5655 * v5649)
   t21 = (v5666 >> 0x3c)
   t22 = (v5675 >> 0x20)
   t23 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t24 = (v5684 ^ v5662)
   t25 = (v5691 * v5649)
   t26 = (v5698 ^ v5629)
   t27 = (v5709 ^ v5702)
   t28 = (v5711 | v5642)
   t29 = concat(0x0, ((v5790 == 1) ? 0x1 : 0x0))
   t30 = (v5796 ^ v5794)
   t31 = (v5798 * v5794)
   t32 = (v5809 >> 0x3c)
   t33 = (v5818 >> 0x20)
   t34 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
   t35 = (v5827 ^ v5805)
   t36 = (v5834 * v5794)
   t37 = (v5841 ^ v5629)
   t38 = concat(0x0, ((v5867 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5871)
   t40 = zext<?>(v5886)
   t41 = (v5909 * v5887)
   t42 = (v5905 + v5917)
   t43 = (v5933 ^ v5929)
   t44 = (v5935 * v5929)
   t45 = (v5946 >> 0x3c)
   t46 = (v5955 >> 0x20)
   t47 = (v5957 >> (zext<64>(extract<7:0>(v5948)) & 0x3f))
   t48 = (v5971 - v5921)
   t49 = (v5964 ^ v5942)
   t50 = (v5981 * v5929)
   t51 = (v5994 ^ v5992)
   t52 = (v5996 * v5992)
   t53 = (v6007 >> 0x3c)
   t54 = (v6016 >> 0x20)
   t55 = (v6018 >> (zext<64>(extract<7:0>(v6009)) & 0x3f))
   t56 = (v6025 ^ v6003)
   t57 = (v6032 * v5992)
   t58 = (v5988 ^ v6039)
   t59 = (v6050 ^ v6043)
   t60 = (v6061 ^ v6059)
   t61 = (v6063 * v6059)
   t62 = (v6074 >> 0x3c)
   t63 = (v6083 >> 0x20)
   t64 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t65 = (v6092 ^ v6070)
   t66 = (v6099 * v6059)
   t67 = (v6106 ^ v6039)
   t68 = (v6119 ^ v6117)
   t69 = (v6121 * v6117)
   t70 = (v6132 >> 0x3c)
   t71 = (v6141 >> 0x20)
   t72 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
   t73 = (v6157 ^ v6110)
   t74 = (v6159 | v6052)
   t75 = (v6150 ^ v6128)
   t76 = (v6173 * v6117)
   t77 = (v6180 ^ v6039)
   t78 = (v6191 ^ v6184)
   t79 = (v6193 | v6166)
   t80 = concat(0x0, ((v6244 == 1) ? 0x1 : 0x0))
   t81 = (v6258 ^ v6256)
   t82 = (v6260 * v6256)
   t83 = (v6271 >> 0x3c)
   t84 = (v6280 >> 0x20)
   t85 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t86 = (v6289 ^ v6267)
   t87 = (v6303 * v6256)
   t88 = (v6310 ^ v6039)
   t89 = (v6314 - v5563)
   t90 = (v6332 - v6340)
   t91 = (v6342 - v5917)
   t92 = (v6366 + v6358)
   t93 = (v6384 + v5917)
   t94 = (v6408 + v6400)
   t95 = (v6482 * v6484)
   t96 = (v6486 - v6475)
   t97 = (v6522 + v6475)
   t98 = (v6545 - v6526)
   t99 = (v6547 + v6536)
  t100 = (v6563 * v6484)
  t101 = (v6484 - v6526)
  t102 = (v6565 - v6526)
  t103 = (v6583 - v6579)
  t104 = (v6591 * v6599)
  t105 = (v6555 - v6579)
  t106 = (v6605 - v6601)
  t107 = (v6621 + v6613)
  t108 = (v6579 + v6526)
  t109 = (v6631 + v6601)
  t110 = (v6694 - v6692)
  t111 = (v6733 | v6706)
  t112 = (v6696 * v6742)
  t113 = (v6760 + v6692)
  t114 = concat(extract<63:8>(v6692), 0x0)
  t115 = (v6726 | v6577)
  t116 = (v6860 * v6853)
  t117 = (v6862 + v6783)
  t118 = (v5931 - v6885)
  t119 = (v6887 * v6853)
  t120 = (v6895 + v6885)
  t121 = zext<?>(v6933)
  t122 = zext<?>(v6941)
  t123 = zext<?>(v6946)
  t124 = (v6955 - v6250)
  t125 = (v6957 * v6853)
  t126 = (v6965 + v6250)
  t127 = zext<?>(v6979)
  t128 = zext<?>(v6982)
  t129 = zext<?>(v6990)
  t130 = zext<?>(v6998)
  t131 = (v6931 >> 0x1b)
  t132 = zext<?>(v7013)
  t133 = zext<?>(v7016)
  t134 = zext<?>(v7033)
  t135 = zext<?>(v7036)
  t136 = concat(0x0, (((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v7095)
  t139 = zext<?>(v7106)
  t140 = zext<?>(v7114)
  t141 = zext<?>(v7123)
  t142 = zext<?>(v7132)
  t143 = (v7124 << 0x1b)
  t144 = (v6999 | v7140)
  t145 = (v7161 >> 0x36)
  t146 = zext<?>(v7172)
  t147 = concat(0x0, (((~(v7189) & ~(v7193)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7197)
  t149 = concat(0x0, ((v7218 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7222)
  t151 = zext<?>(v7230)
  t152 = concat(0x0, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7333)
  t154 = zext<?>(v7342)
  t155 = concat(0x0, ((v7363 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7367)
  t157 = zext<?>(v7375)
  t158 = zext<?>(v7383)
  t159 = zext<?>(v7392)
  t160 = zext<?>(v7401)
  t161 = zext<?>(v7410)
  t162 = (v7419 & v7147)
  t163 = (v7411 << 0x36)
  t164 = (v7421 | v7428)
  t165 = (v7451 * v7453)
  t166 = (v7453 - v7435)
  t167 = (v7455 - v7435)
  t168 = (v7471 - v7467)
  t169 = (v7459 - v7467)
  t170 = (v7467 + v7435)
  t171 = (v7479 * v5887)
  t172 = (v7495 + v7503)
  t173 = (v7487 - v7503)
  t174 = zext<?>(v7575)
  t175 = -(v7590)
  t176 = (v7632 + v4582)
  t177 = (v7648 - v7435)
  t178 = (v7658 + v7435)
  t179 = (v7672 - v7664)
  t180 = (v7727 - v7664)
  t181 = (v7734 - v7708)
  t182 = (v7750 + v7742)
  t183 = (v7771 * v3103)
  t184 = (v7773 - v7777)
  t185 = (v7787 + v7777)
  t186 = (v7966 * v7573)
  t187 = (v7973 - v7940)
  t188 = (v8004 * v7573)
  t189 = (v8006 - v7940)
  t190 = (v8010 - v8000)
  t191 = (v8018 * v8026)
  t192 = (v8032 * v8026)
  t193 = (v7930 * v8026)
  t194 = (v8096 * v8026)
  t195 = (v8026 | v7998)
  t196 = (v8115 * v8108)
  t197 = (v8121 + v8117)
  t198 = (v7640 - v8117)
  t199 = (v8166 * v3038)
  t200 = (v8168 + v7940)
  t201 = (v8172 + v8000)
  t202 = (v7988 - v8000)
  t203 = (v8180 + v8028)
  t204 = (v8188 - v8028)
  t205 = (v8237 * v6742)
  t206 = (v8243 + v8239)
  t207 = (v8245 * v3051)
  t208 = (v8268 - v8270)
  t209 = (v8272 * v8280)
  t210 = (v8282 + v8270)
  t211 = (v8305 - v8307)
  t212 = (v8309 * v8280)
  t213 = (v8317 + v8307)
  t214 = (v8340 + v8342)
  t215 = (v8352 - v8342)
  t216 = (v8344 + v8362)
  t217 = (v8354 - v8362)
  t218 = (v8403 - v7791)
  t219 = (v8405 * v8108)
  t220 = (v8417 - v7791)
  t221 = (v8419 - v8413)
  t222 = (v8413 + v7791)
  t223 = (v6314 - v7865)
  t224 = (v8466 - v7916)
  t225 = (v8468 - v8476)
  t226 = (v8488 + v8486)
  t227 = (v8506 + v8476)
  t228 = (v8522 + v8514)
  t229 = (v8086 - v8104)
  t230 = (v8686 + v8678)
  t231 = (v8708 + v8700)
  t232 = (v8738 + v8104)
  t233 = (v8754 + v6435)
  t234 = (v8772 + v8762)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2956)
  t320 = extract<55:48>(v2956)
  t321 = extract<47:40>(v2956)
  t322 = extract<39:32>(v2956)
  t323 = extract<31:24>(v2956)
  t324 = extract<23:16>(v2956)
  t325 = extract<15:8>(v2956)
  t326 = extract<63:56>(v2969)
  t327 = extract<55:48>(v2969)
  t328 = extract<47:40>(v2969)
  t329 = extract<39:32>(v2969)
  t330 = extract<31:24>(v2969)
  t331 = extract<23:16>(v2969)
  t332 = extract<15:8>(v2969)
  t333 = extract<63:56>(v2995)
  t334 = extract<55:48>(v2995)
  t335 = extract<47:40>(v2995)
  t336 = extract<39:32>(v2995)
  t337 = extract<31:24>(v2995)
  t338 = extract<23:16>(v2995)
  t339 = extract<15:8>(v2995)
  t340 = extract<63:56>(v3008)
  t341 = extract<55:48>(v3008)
  t342 = extract<47:40>(v3008)
  t343 = extract<39:32>(v3008)
  t344 = extract<31:24>(v3008)
  t345 = extract<23:16>(v3008)
  t346 = extract<15:8>(v3008)
  t347 = extract<63:56>(v3023)
  t348 = extract<55:48>(v3023)
  t349 = extract<47:40>(v3023)
  t350 = extract<39:32>(v3023)
  t351 = extract<31:24>(v3023)
  t352 = extract<23:16>(v3023)
  t353 = extract<15:8>(v3023)
  t354 = extract<63:56>(v3038)
  t355 = extract<55:48>(v3038)
  t356 = extract<47:40>(v3038)
  t357 = extract<39:32>(v3038)
  t358 = extract<31:24>(v3038)
  t359 = extract<23:16>(v3038)
  t360 = extract<15:8>(v3038)
  t361 = extract<63:56>(v3051)
  t362 = extract<55:48>(v3051)
  t363 = extract<47:40>(v3051)
  t364 = extract<39:32>(v3051)
  t365 = extract<31:24>(v3051)
  t366 = extract<23:16>(v3051)
  t367 = extract<15:8>(v3051)
  t368 = extract<63:56>(v3064)
  t369 = extract<55:48>(v3064)
  t370 = extract<47:40>(v3064)
  t371 = extract<39:32>(v3064)
  t372 = extract<31:24>(v3064)
  t373 = extract<23:16>(v3064)
  t374 = extract<15:8>(v3064)
  t375 = extract<63:56>(v3077)
  t376 = extract<55:48>(v3077)
  t377 = extract<47:40>(v3077)
  t378 = extract<39:32>(v3077)
  t379 = extract<31:24>(v3077)
  t380 = extract<23:16>(v3077)
  t381 = extract<15:8>(v3077)
  t382 = extract<63:56>(v3090)
  t383 = extract<55:48>(v3090)
  t384 = extract<47:40>(v3090)
  t385 = extract<39:32>(v3090)
  t386 = extract<31:24>(v3090)
  t387 = extract<23:16>(v3090)
  t388 = extract<15:8>(v3090)
  t389 = extract<63:56>(v3103)
  t390 = extract<55:48>(v3103)
  t391 = extract<47:40>(v3103)
  t392 = extract<39:32>(v3103)
  t393 = extract<31:24>(v3103)
  t394 = extract<23:16>(v3103)
  t395 = extract<15:8>(v3103)
  t396 = extract<63:56>(v3508)
  t397 = extract<55:48>(v3508)
  t398 = extract<47:40>(v3508)
  t399 = extract<39:32>(v3508)
  t400 = extract<31:24>(v3508)
  t401 = extract<23:16>(v3508)
  t402 = extract<15:8>(v3508)
  t403 = (v5845 - v5852)
  t404 = (extract<31:0>(v5869) & extract<31:0>(v5792))
  t405 = (v5871 & 0x1)
  t406 = extract<63:56>(v5887)
  t407 = extract<55:48>(v5887)
  t408 = extract<47:40>(v5887)
  t409 = extract<39:32>(v5887)
  t410 = extract<31:24>(v5886)
  t411 = extract<23:16>(v5886)
  t412 = extract<15:8>(v5886)
  t413 = extract<63:56>(v6314)
  t414 = extract<55:48>(v6314)
  t415 = extract<47:40>(v6314)
  t416 = extract<39:32>(v6314)
  t417 = extract<31:24>(v6314)
  t418 = extract<23:16>(v6314)
  t419 = extract<15:8>(v6314)
  t420 = extract<63:56>(v6435)
  t421 = extract<55:48>(v6435)
  t422 = extract<47:40>(v6435)
  t423 = extract<39:32>(v6435)
  t424 = extract<31:24>(v6435)
  t425 = extract<23:16>(v6435)
  t426 = extract<15:8>(v6435)
  t427 = extract<63:56>(v6742)
  t428 = extract<55:48>(v6742)
  t429 = extract<47:40>(v6742)
  t430 = extract<39:32>(v6742)
  t431 = extract<31:24>(v6742)
  t432 = extract<23:16>(v6742)
  t433 = extract<15:8>(v6742)
  t434 = extract<63:56>(v6764)
  t435 = extract<55:48>(v6764)
  t436 = extract<47:40>(v6764)
  t437 = extract<39:32>(v6764)
  t438 = extract<31:24>(v6764)
  t439 = extract<23:16>(v6764)
  t440 = extract<15:8>(v6764)
  t441 = extract<63:56>(v6866)
  t442 = extract<55:48>(v6866)
  t443 = extract<47:40>(v6866)
  t444 = extract<39:32>(v6866)
  t445 = extract<31:24>(v6866)
  t446 = extract<23:16>(v6866)
  t447 = extract<15:8>(v6866)
  t448 = extract<63:56>(v6853)
  t449 = extract<55:48>(v6853)
  t450 = extract<47:40>(v6853)
  t451 = extract<39:32>(v6853)
  t452 = extract<31:24>(v6853)
  t453 = extract<23:16>(v6853)
  t454 = extract<15:8>(v6853)
  t455 = extract<63:56>(v6910)
  t456 = extract<55:48>(v6910)
  t457 = extract<47:40>(v6910)
  t458 = extract<39:32>(v6910)
  t459 = extract<31:24>(v6910)
  t460 = extract<23:16>(v6910)
  t461 = extract<15:8>(v6910)
  t462 = (0xc30caf60 | extract<31:0>(v6931))
  t463 = extract<31:0>((v6250 + v6931))
  t464 = (v6941 - v6933)
  t465 = extract<31:0>(v6931)
  t466 = (v6979 & 0x7ffffff)
  t467 = (v6941 & 0x7ffffff)
  t468 = (v6946 & 0x7ffffff)
  t469 = extract<31:0>(v7006)
  t470 = (v7013 & 0x7ffffff)
  t471 = extract<31:0>((v7026 + v7006))
  t472 = (extract<31:0>(v7006) | 0x3bde5af8)
  t473 = (v6982 - v6990)
  t474 = (v6998 - v6990)
  t475 = (v7033 + extract<31:0>(v7059))
  t476 = (v7095 & 0x7ffffff)
  t477 = (v7095 - v7036)
  t478 = (v7114 - extract<31:0>(v7076))
  t479 = (0x7ffffff & v7123)
  t480 = (0x47 | extract<31:0>(v7163))
  t481 = (v7016 - v7106)
  t482 = (0x3bde5af8 + extract<31:0>(v7059))
  t483 = (v7197 & 0x7ffffff)
  t484 = (extract<31:0>(v7220) & extract<31:0>(v7059))
  t485 = (v7222 | extract<31:0>(v7195))
  t486 = (v7132 - v7106)
  t487 = extract<63:56>(v7255)
  t488 = extract<55:48>(v7255)
  t489 = extract<47:40>(v7255)
  t490 = extract<39:32>(v7255)
  t491 = extract<31:24>(v7255)
  t492 = extract<23:16>(v7255)
  t493 = extract<15:8>(v7255)
  t494 = extract<63:56>(v6671)
  t495 = extract<55:48>(v6671)
  t496 = extract<47:40>(v6671)
  t497 = extract<39:32>(v6671)
  t498 = extract<31:24>(v6671)
  t499 = extract<23:16>(v6671)
  t500 = extract<15:8>(v6671)
  t501 = extract<63:56>(v7279)
  t502 = extract<55:48>(v7279)
  t503 = extract<47:40>(v7279)
  t504 = extract<39:32>(v7279)
  t505 = extract<31:24>(v7279)
  t506 = extract<23:16>(v7279)
  t507 = extract<15:8>(v7279)
  t508 = extract<63:56>(v7292)
  t509 = extract<55:48>(v7292)
  t510 = extract<47:40>(v7292)
  t511 = extract<39:32>(v7292)
  t512 = extract<31:24>(v7292)
  t513 = extract<23:16>(v7292)
  t514 = extract<15:8>(v7292)
  t515 = extract<63:56>(v6969)
  t516 = extract<55:48>(v6969)
  t517 = extract<47:40>(v6969)
  t518 = extract<39:32>(v6969)
  t519 = extract<31:24>(v6969)
  t520 = extract<23:16>(v6969)
  t521 = extract<15:8>(v6969)
  t522 = extract<63:56>(v7316)
  t523 = extract<55:48>(v7316)
  t524 = extract<47:40>(v7316)
  t525 = extract<39:32>(v7316)
  t526 = extract<31:24>(v7316)
  t527 = extract<23:16>(v7316)
  t528 = extract<15:8>(v7316)
  t529 = (v7036 + extract<31:0>(v7076))
  t530 = -(v7333)
  t531 = (v7342 & 0x7ffffff)
  t532 = (extract<31:0>(v7365) & extract<31:0>(v7076))
  t533 = (v7367 | extract<31:0>(v7331))
  t534 = (v7375 + v7172)
  t535 = (0x47 + extract<31:0>(v7163))
  t536 = (v7392 + v7230)
  t537 = (v7401 - v7383)
  t538 = extract<63:56>(v7527)
  t539 = extract<55:48>(v7527)
  t540 = extract<47:40>(v7527)
  t541 = extract<39:32>(v7527)
  t542 = extract<31:24>(v7527)
  t543 = extract<23:16>(v7527)
  t544 = extract<15:8>(v7527)
  t545 = (extract<31:0>(v7573) * 0xe923e673)
  t546 = extract<63:56>(v7594)
  t547 = extract<55:48>(v7594)
  t548 = extract<47:40>(v7594)
  t549 = extract<39:32>(v7594)
  t550 = extract<31:24>(v7575)
  t551 = extract<23:16>(v7575)
  t552 = extract<15:8>(v7575)
  t553 = extract<63:56>(v7613)
  t554 = extract<55:48>(v7613)
  t555 = extract<47:40>(v7613)
  t556 = extract<39:32>(v7613)
  t557 = extract<31:24>(v7613)
  t558 = extract<23:16>(v7613)
  t559 = extract<15:8>(v7613)
  t560 = extract<63:56>(v7674)
  t561 = extract<55:48>(v7674)
  t562 = extract<47:40>(v7674)
  t563 = extract<39:32>(v7674)
  t564 = extract<31:24>(v7674)
  t565 = extract<23:16>(v7674)
  t566 = extract<15:8>(v7674)
  t567 = extract<63:56>(v7664)
  t568 = extract<55:48>(v7664)
  t569 = extract<47:40>(v7664)
  t570 = extract<39:32>(v7664)
  t571 = extract<31:24>(v7664)
  t572 = extract<23:16>(v7664)
  t573 = extract<15:8>(v7664)
  t574 = extract<63:56>(v7708)
  t575 = extract<55:48>(v7708)
  t576 = extract<47:40>(v7708)
  t577 = extract<39:32>(v7708)
  t578 = extract<31:24>(v7708)
  t579 = extract<23:16>(v7708)
  t580 = extract<15:8>(v7708)
  t581 = extract<63:56>(v7752)
  t582 = extract<55:48>(v7752)
  t583 = extract<47:40>(v7752)
  t584 = extract<39:32>(v7752)
  t585 = extract<31:24>(v7752)
  t586 = extract<23:16>(v7752)
  t587 = extract<15:8>(v7752)
  t588 = extract<63:56>((v6314 - v7865))
  t589 = extract<55:48>((v6314 - v7865))
  t590 = extract<47:40>((v6314 - v7865))
  t591 = extract<39:32>((v6314 - v7865))
  t592 = extract<31:24>((v6314 - v7865))
  t593 = extract<23:16>((v6314 - v7865))
  t594 = extract<15:8>((v6314 - v7865))
  t595 = extract<63:56>(v7940)
  t596 = extract<55:48>(v7940)
  t597 = extract<47:40>(v7940)
  t598 = extract<39:32>(v7940)
  t599 = extract<31:24>(v7940)
  t600 = extract<23:16>(v7940)
  t601 = extract<15:8>(v7940)
  t602 = extract<63:56>(v8034)
  t603 = extract<55:48>(v8034)
  t604 = extract<47:40>(v8034)
  t605 = extract<39:32>(v8034)
  t606 = extract<31:24>(v8034)
  t607 = extract<23:16>(v8034)
  t608 = extract<15:8>(v8034)
  t609 = extract<63:56>(v8049)
  t610 = extract<55:48>(v8049)
  t611 = extract<47:40>(v8049)
  t612 = extract<39:32>(v8049)
  t613 = extract<31:24>(v8049)
  t614 = extract<23:16>(v8049)
  t615 = extract<15:8>(v8049)
  t616 = extract<63:56>(v8145)
  t617 = extract<55:48>(v8145)
  t618 = extract<47:40>(v8145)
  t619 = extract<39:32>(v8145)
  t620 = extract<31:24>(v8145)
  t621 = extract<23:16>(v8145)
  t622 = extract<15:8>(v8145)
  t623 = extract<63:56>(v8216)
  t624 = extract<55:48>(v8216)
  t625 = extract<47:40>(v8216)
  t626 = extract<39:32>(v8216)
  t627 = extract<31:24>(v8216)
  t628 = extract<23:16>(v8216)
  t629 = extract<15:8>(v8216)
  t630 = extract<63:56>(v8253)
  t631 = extract<55:48>(v8253)
  t632 = extract<47:40>(v8253)
  t633 = extract<39:32>(v8253)
  t634 = extract<31:24>(v8253)
  t635 = extract<23:16>(v8253)
  t636 = extract<15:8>(v8253)
  t637 = extract<63:56>(v8286)
  t638 = extract<55:48>(v8286)
  t639 = extract<47:40>(v8286)
  t640 = extract<39:32>(v8286)
  t641 = extract<31:24>(v8286)
  t642 = extract<23:16>(v8286)
  t643 = extract<15:8>(v8286)
  t644 = extract<63:56>(v8321)
  t645 = extract<55:48>(v8321)
  t646 = extract<47:40>(v8321)
  t647 = extract<39:32>(v8321)
  t648 = extract<31:24>(v8321)
  t649 = extract<23:16>(v8321)
  t650 = extract<15:8>(v8321)
  t651 = extract<63:56>(v8384)
  t652 = extract<55:48>(v8384)
  t653 = extract<47:40>(v8384)
  t654 = extract<39:32>(v8384)
  t655 = extract<31:24>(v8384)
  t656 = extract<23:16>(v8384)
  t657 = extract<15:8>(v8384)
  t658 = extract<63:56>(v8447)
  t659 = extract<55:48>(v8447)
  t660 = extract<47:40>(v8447)
  t661 = extract<39:32>(v8447)
  t662 = extract<31:24>(v8447)
  t663 = extract<23:16>(v8447)
  t664 = extract<15:8>(v8447)
  t665 = extract<63:56>(v8538)
  t666 = extract<55:48>(v8538)
  t667 = extract<47:40>(v8538)
  t668 = extract<39:32>(v8538)
  t669 = extract<31:24>(v8538)
  t670 = extract<23:16>(v8538)
  t671 = extract<15:8>(v8538)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016f86b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb4f4d: mov rbp, rsp
    rbp = v2770;

    // 0x140bb4f57: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bb4f62: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140bb4f9d: mov r13, rdi
    r13 = v2852;

    // 0x140bb4fa0: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bb4fc1: mov r15, rsi
    r15 = v2833;

    // 0x140bb4fce: mov rcx, rsi
    rcx = v2885;

    // 0x140bb4fd4: mov rdi, rcx
    rdi = v2889;

    // 0x140bb4fe7: imul r8, rax
    r8 = v2909;

    // 0x140bb500b: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140bb5014: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140bb5026: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140bb5032: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140bb503e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140bb5046: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140bb5055: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140bb505d: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x140bb506c: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140bb507b: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140bb508a: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140bb5099: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140bb50a5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140bb50cf: mov rdi, rcx
    rdi = v2889;

    // 0x140bb50e2: imul r8, rax
    r8 = v3150;

    // 0x140bb50f6: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb510e: mov rdi, rcx
    rdi = v2889;

    // 0x140bb5121: imul r8, rax
    r8 = v3214;

    // 0x140bb5135: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb514d: mov rdi, rcx
    rdi = v2889;

    // 0x140bb5160: imul r8, rax
    r8 = v3278;

    // 0x140bb5174: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb518c: mov rdi, rcx
    rdi = v2889;

    // 0x140bb519f: imul r8, rax
    r8 = v3342;

    // 0x140bb51b3: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb51cb: mov rdi, rcx
    rdi = v2889;

    // 0x140bb51de: imul r8, rax
    r8 = v3406;

    // 0x140bb51f2: mov rdx, qword ptr [rdi + rdx]
    rdx = v2948;

    // 0x140bb520a: mov rdi, rcx
    rdi = v2889;

    // 0x140bb521d: imul r8, rax
    r8 = v3470;

    // 0x140bb5231: mov rdi, r11
    rdi = v3038;

    // 0x140bb5234: imul rdi, rax
    rdi = t1;

    // 0x140bb5242: add rdi, qword ptr [rax + rdx]
    rdi = t2;

    // 0x140bb525a: mov rax, rbx
    rax = v2856;

    // 0x140bb5287: imul rdi, r13
    rdi = v3584;

    // 0x140bb528e: mov rdx, rsi
    rdx = v3596;

    // 0x140bb52b5: imul r8, r15
    r8 = v3624;

    // 0x140bb52f1: imul rax, r13
    rax = v3729;

    // 0x140bb530e: imul rdx, r15
    rdx = v3770;

    // 0x140bb5336: imul rax, r13
    rax = v3836;

    // 0x140bb534c: mov rdi, rdx
    rdi = v3865;

    // 0x140bb5384: add rsi, rdx
    rsi = v3934;

    // 0x140bb5393: mov r13, r14
    r13 = v3036;

    // 0x140bb539a: mov r9, r14
    r9 = v3036;

    // 0x140bb53d2: add r14, rax
    r14 = v4045;

    // 0x140bb53e3: mov rdx, r12
    rdx = v4079;

    // 0x140bb53ea: add rdx, r14
    rdx = v4060;

    // 0x140bb5427: mov r8, r10
    r8 = v4109;

    // 0x140bb5499: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4023;

    // 0x140bb54a1: mov r13, qword ptr [rbp - 0x58]
    r13 = v3036;

    // 0x140bb54a5: mov rax, r13
    rax = v4381;

    // 0x140bb54b7: mov r8, r10
    r8 = v4109;

    // 0x140bb5522: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4005;

    // 0x140bb552d: mov rax, rcx
    rax = v4582;

    // 0x140bb5552: add rax, rcx
    rax = v4632;

    // 0x140bb5566: mov r8, qword ptr [rbp - 8]
    r8 = v2982;

    // 0x140bb556a: mov rsi, r8
    rsi = v4665;

    // 0x140bb5574: mov rcx, rsi
    rcx = v4676;

    // 0x140bb557b: mov rdx, rsi
    rdx = v4676;

    // 0x140bb5592: mov rdi, r8
    rdi = v4665;

    // 0x140bb5595: mov r10, r8
    r10 = v4665;

    // 0x140bb559f: mov rcx, rdi
    rcx = v4725;

    // 0x140bb55a6: mov r8, rdi
    r8 = v4725;

    // 0x140bb55bb: mov r9, r8
    r9 = v4765;

    // 0x140bb55c8: mov rsi, r10
    rsi = v4716;

    // 0x140bb55d2: mov rcx, rsi
    rcx = v4782;

    // 0x140bb55d9: mov r8, rsi
    r8 = v4782;

    // 0x140bb5604: mov rsi, r10
    rsi = v4716;

    // 0x140bb560e: mov rcx, rsi
    rcx = v4849;

    // 0x140bb5615: mov r8, rsi
    r8 = v4849;

    // 0x140bb565f: mov r8, r10
    r8 = v4716;

    // 0x140bb5669: mov rcx, r8
    rcx = v4960;

    // 0x140bb5670: mov r9, r8
    r9 = v4960;

    // 0x140bb569b: mov r11, rcx
    r11 = v5021;

    // 0x140bb56ac: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3180;

    // 0x140bb56b3: mov rdx, r10
    rdx = v5043;

    // 0x140bb56bd: mov rcx, rdx
    rcx = v5054;

    // 0x140bb56c4: mov r8, rdx
    r8 = v5054;

    // 0x140bb56db: mov r9, r10
    r9 = v5043;

    // 0x140bb56e5: mov rcx, r9
    rcx = v5101;

    // 0x140bb56ec: mov rdx, r9
    rdx = v5101;

    // 0x140bb570e: mov rdi, r10
    rdi = v5043;

    // 0x140bb5711: mov rbx, r10
    rbx = v5043;

    // 0x140bb571b: mov rcx, rdi
    rcx = v5165;

    // 0x140bb5722: mov r9, rdi
    r9 = v5165;

    // 0x140bb5739: mov rdx, rcx
    rdx = v5196;

    // 0x140bb5762: mov r12, qword ptr [rbp - 0x98]
    r12 = v2805;

    // 0x140bb576c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2854;

    // 0x140bb5781: sub r10, rsi
    r10 = v5282;

    // 0x140bb5784: imul r10, rax
    r10 = v5284;

    // 0x140bb5788: mov rax, rdx
    rax = v5203;

    // 0x140bb579b: mov rdi, rbx
    rdi = v5156;

    // 0x140bb57a5: mov rcx, rdi
    rcx = v5318;

    // 0x140bb57ac: mov r9, rdi
    r9 = v5318;

    // 0x140bb57bd: mov rdx, r11
    rdx = v5262;

    // 0x140bb57e6: mov rdx, rcx
    rdx = v5400;

    // 0x140bb57f7: mov rdi, rbx
    rdi = v5156;

    // 0x140bb5801: mov rcx, rdi
    rcx = v5431;

    // 0x140bb5808: mov r11, rdi
    r11 = v5431;

    // 0x140bb5823: add r10, rsi
    r10 = v5292;

    // 0x140bb5826: mov rax, r11
    rax = v5471;

    // 0x140bb5847: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2995;

    // 0x140bb584e: mov rdi, r9
    rdi = v5523;

    // 0x140bb5851: xor rdi, rax
    rdi = t3;

    // 0x140bb5854: imul rdi, rax
    rdi = t4;

    // 0x140bb5858: mov rcx, rdi
    rcx = v5534;

    // 0x140bb585b: shr rcx, 0x3c
    rcx = t5;

    // 0x140bb585f: mov rsi, rdi
    rsi = v5534;

    // 0x140bb5862: shr rsi, 0x20
    rsi = t6;

    // 0x140bb5866: shr rsi, cl
    rsi = t7;

    // 0x140bb5869: add r15, r10
    r15 = v5489;

    // 0x140bb586c: xor rsi, rdi
    rsi = t8;

    // 0x140bb586f: imul rsi, rax
    rsi = t9;

    // 0x140bb587d: mov r8, r9
    r8 = v5523;

    // 0x140bb5880: xor r8, rdi
    r8 = t10;

    // 0x140bb5883: imul r8, rdi
    r8 = t11;

    // 0x140bb5887: mov rcx, r8
    rcx = v5593;

    // 0x140bb588a: shr rcx, 0x3c
    rcx = t12;

    // 0x140bb588e: mov rax, r8
    rax = v5593;

    // 0x140bb5891: shr rax, 0x20
    rax = t13;

    // 0x140bb5895: shr rax, cl
    rax = t14;

    // 0x140bb5898: xor rax, r8
    rax = t15;

    // 0x140bb589b: imul rax, rdi
    rax = t16;

    // 0x140bb589f: xor rsi, rax
    rsi = t17;

    // 0x140bb58ac: xor rdi, rsi
    rdi = t18;

    // 0x140bb58b9: mov r8, r9
    r8 = v5523;

    // 0x140bb58bc: mov r10, r9
    r10 = v5523;

    // 0x140bb58bf: xor r8, rsi
    r8 = t19;

    // 0x140bb58c2: imul r8, rsi
    r8 = t20;

    // 0x140bb58c6: mov rcx, r8
    rcx = v5662;

    // 0x140bb58c9: shr rcx, 0x3c
    rcx = t21;

    // 0x140bb58cd: mov r9, r8
    r9 = v5662;

    // 0x140bb58d0: shr r9, 0x20
    r9 = t22;

    // 0x140bb58d4: shr r9, cl
    r9 = t23;

    // 0x140bb58d7: xor r9, r8
    r9 = t24;

    // 0x140bb58da: imul r9, rsi
    r9 = t25;

    // 0x140bb58de: xor r9, rax
    r9 = t26;

    // 0x140bb58eb: xor rcx, r9
    rcx = t27;

    // 0x140bb58f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2881;

    // 0x140bb590b: imul r8, rsi
    r8 = v5731;

    // 0x140bb590f: mov r9, r8
    r9 = v5752;

    // 0x140bb591e: or rcx, rdi
    rcx = t28;

    // 0x140bb5921: sete bl
    rbx = t29;

    // 0x140bb592e: mov r8, r10
    r8 = v5653;

    // 0x140bb5931: xor r8, rdi
    r8 = t30;

    // 0x140bb5934: imul r8, rdi
    r8 = t31;

    // 0x140bb5938: mov rcx, r8
    rcx = v5805;

    // 0x140bb593b: shr rcx, 0x3c
    rcx = t32;

    // 0x140bb593f: mov r10, r8
    r10 = v5805;

    // 0x140bb5942: shr r10, 0x20
    r10 = t33;

    // 0x140bb5946: shr r10, cl
    r10 = t34;

    // 0x140bb5949: xor r10, r8
    r10 = t35;

    // 0x140bb594c: imul r10, rdi
    r10 = t36;

    // 0x140bb5950: xor r10, rax
    r10 = t37;

    // 0x140bb5962: sete cl
    rcx = t38;

    // 0x140bb5965: and ecx, ebx
    rcx = t39;

    // 0x140bb5967: or ecx, esi
    rcx = t39;

    // 0x140bb5969: and ecx, edx
    rcx = t40;

    // 0x140bb5980: imul rbx, rcx
    rbx = t41;

    // 0x140bb5984: add rax, rbx
    rax = t42;

    // 0x140bb5991: mov r13, qword ptr [rbp - 0x38]
    r13 = v3008;

    // 0x140bb5995: mov r10, r13
    r10 = v5931;

    // 0x140bb5998: xor r10, r8
    r10 = t43;

    // 0x140bb599b: imul r10, r8
    r10 = t44;

    // 0x140bb599f: mov rcx, r10
    rcx = v5942;

    // 0x140bb59a2: shr rcx, 0x3c
    rcx = t45;

    // 0x140bb59a6: mov rdi, r10
    rdi = v5942;

    // 0x140bb59a9: shr rdi, 0x20
    rdi = t46;

    // 0x140bb59ad: shr rdi, cl
    rdi = t47;

    // 0x140bb59ba: sub r9, rax
    r9 = t48;

    // 0x140bb59bd: xor rdi, r10
    rdi = t49;

    // 0x140bb59c0: imul rdi, r8
    rdi = t50;

    // 0x140bb59ce: mov r10, r13
    r10 = v5931;

    // 0x140bb59d1: xor r10, rax
    r10 = t51;

    // 0x140bb59d4: imul r10, rax
    r10 = t52;

    // 0x140bb59d8: mov rcx, r10
    rcx = v6003;

    // 0x140bb59db: shr rcx, 0x3c
    rcx = t53;

    // 0x140bb59df: mov r8, r10
    r8 = v6003;

    // 0x140bb59e2: shr r8, 0x20
    r8 = t54;

    // 0x140bb59e6: shr r8, cl
    r8 = t55;

    // 0x140bb59e9: xor r8, r10
    r8 = t56;

    // 0x140bb59ec: imul r8, rax
    r8 = t57;

    // 0x140bb59f0: xor rdi, r8
    rdi = t58;

    // 0x140bb59fd: xor rax, rdi
    rax = t59;

    // 0x140bb5a0a: mov r11, r13
    r11 = v5931;

    // 0x140bb5a0d: xor r11, r10
    r11 = t60;

    // 0x140bb5a10: imul r11, r10
    r11 = t61;

    // 0x140bb5a14: mov rcx, r11
    rcx = v6070;

    // 0x140bb5a17: shr rcx, 0x3c
    rcx = t62;

    // 0x140bb5a1b: mov rdi, r11
    rdi = v6070;

    // 0x140bb5a1e: shr rdi, 0x20
    rdi = t63;

    // 0x140bb5a22: shr rdi, cl
    rdi = t64;

    // 0x140bb5a25: xor rdi, r11
    rdi = t65;

    // 0x140bb5a28: imul rdi, r10
    rdi = t66;

    // 0x140bb5a2c: xor rdi, r8
    rdi = t67;

    // 0x140bb5a39: mov r11, r13
    r11 = v5931;

    // 0x140bb5a3c: xor r11, r10
    r11 = t68;

    // 0x140bb5a3f: imul r11, r10
    r11 = t69;

    // 0x140bb5a43: mov rcx, r11
    rcx = v6128;

    // 0x140bb5a46: shr rcx, 0x3c
    rcx = t70;

    // 0x140bb5a4a: mov r14, r11
    r14 = v6128;

    // 0x140bb5a4d: shr r14, 0x20
    r14 = t71;

    // 0x140bb5a51: shr r14, cl
    r14 = t72;

    // 0x140bb5a5e: xor rcx, rdi
    rcx = t73;

    // 0x140bb5a61: or rcx, rax
    rcx = t74;

    // 0x140bb5a64: xor r14, r11
    r14 = t75;

    // 0x140bb5a67: imul r14, r10
    r14 = t76;

    // 0x140bb5a6b: xor r14, r8
    r14 = t77;

    // 0x140bb5a78: xor rax, r14
    rax = t78;

    // 0x140bb5a7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3865;

    // 0x140bb5a81: mov r10, r12
    r10 = v5258;

    // 0x140bb5a8f: mov r14, rdi
    r14 = v6213;

    // 0x140bb5a9b: or rax, rcx
    rax = t79;

    // 0x140bb5aa8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3674;

    // 0x140bb5aac: mov r12, qword ptr [rax + rcx]
    r12 = v2948;

    // 0x140bb5ab0: sete dil
    rdi = t80;

    // 0x140bb5ab4: mov r11, rdi
    r11 = v6252;

    // 0x140bb5ac1: mov rax, r13
    rax = v5931;

    // 0x140bb5ac4: xor rax, rsi
    rax = t81;

    // 0x140bb5ac7: imul rax, rsi
    rax = t82;

    // 0x140bb5acb: mov rcx, rax
    rcx = v6267;

    // 0x140bb5ace: shr rcx, 0x3c
    rcx = t83;

    // 0x140bb5ad2: mov rdi, rax
    rdi = v6267;

    // 0x140bb5ad5: shr rdi, 0x20
    rdi = t84;

    // 0x140bb5ad9: shr rdi, cl
    rdi = t85;

    // 0x140bb5adf: xor rdi, rax
    rdi = t86;

    // 0x140bb5ae2: imul rdi, rsi
    rdi = t87;

    // 0x140bb5ae6: xor rdi, r8
    rdi = t88;

    // 0x140bb5aed: sub rdi, r15
    rdi = t89;

    // 0x140bb5af0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5752;

    // 0x140bb5af4: sub rdi, rdx
    rdi = t90;

    // 0x140bb5af7: sub rdi, rbx
    rdi = t91;

    // 0x140bb5afa: sub rdi, r9
    rdi = v6350;

    // 0x140bb5b07: add rcx, rdi
    rcx = t92;

    // 0x140bb5b14: add r15, rbx
    r15 = t93;

    // 0x140bb5b17: add r15, r9
    r15 = v6392;

    // 0x140bb5b24: add rax, r15
    rax = t94;

    // 0x140bb5b2b: mov rdx, r11
    rdx = v6296;

    // 0x140bb5b35: add rax, rcx
    rax = v6410;

    // 0x140bb5b3c: mov rdi, r10
    rdi = v6204;

    // 0x140bb5b47: mov rax, r12
    rax = v6250;

    // 0x140bb5b57: mov r10, qword ptr [rbp - 0x50]
    r10 = v2956;

    // 0x140bb5b5b: imul rsi, r10
    rsi = t95;

    // 0x140bb5b5f: sub rsi, rax
    rsi = t96;

    // 0x140bb5b62: mov r9, qword ptr [rbp - 0x30]
    r9 = v5400;

    // 0x140bb5b66: mov rcx, r9
    rcx = v6498;

    // 0x140bb5b69: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5264;

    // 0x140bb5b6d: or rcx, rbx
    rcx = v6502;

    // 0x140bb5b74: imul rsi, rcx
    rsi = v6490;

    // 0x140bb5b78: add rsi, rax
    rsi = t97;

    // 0x140bb5b88: mov rcx, rdi
    rcx = v6454;

    // 0x140bb5b8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3021;

    // 0x140bb5b92: sub rdi, rsi
    rdi = t98;

    // 0x140bb5b95: add rdi, rax
    rdi = t99;

    // 0x140bb5ba2: imul rax, r10
    rax = t100;

    // 0x140bb5ba6: sub r10, rsi
    r10 = t101;

    // 0x140bb5ba9: mov r15, qword ptr [rbp - 0x20]
    r15 = v5739;

    // 0x140bb5bad: imul r10, r15
    r10 = v6569;

    // 0x140bb5bb1: sub rax, rsi
    rax = t102;

    // 0x140bb5bb4: sub rax, r10
    rax = t103;

    // 0x140bb5bb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v5887;

    // 0x140bb5bbb: imul rax, r11
    rax = t104;

    // 0x140bb5bbf: sub rdi, r10
    rdi = t105;

    // 0x140bb5bc2: sub rdi, rax
    rdi = t106;

    // 0x140bb5bcf: add r8, rdi
    r8 = t107;

    // 0x140bb5bd2: add r10, rsi
    r10 = t108;

    // 0x140bb5bd5: add r10, rax
    r10 = t109;

    // 0x140bb5bd8: or rdx, r14
    rdx = v6219;

    // 0x140bb5bdf: mov rdi, rdx
    rdi = v6647;

    // 0x140bb5be6: add r10, r8
    r10 = v6639;

    // 0x140bb5be9: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5376;

    // 0x140bb5bf8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3077;

    // 0x140bb5bff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2969;

    // 0x140bb5c03: sub rsi, rcx
    rsi = t110;

    // 0x140bb5c06: mov rdx, rbx
    rdx = v6502;

    // 0x140bb5c10: mov rbx, rdi
    rbx = v6658;

    // 0x140bb5c13: or rbx, r11
    rbx = v6599;

    // 0x140bb5c16: mov rdi, rbx
    rdi = v6726;

    // 0x140bb5c19: or rdi, rdx
    rdi = t111;

    // 0x140bb5c1c: or rdi, r9
    rdi = v6735;

    // 0x140bb5c23: imul rsi, rdi
    rsi = t112;

    // 0x140bb5c27: add rsi, rcx
    rsi = t113;

    // 0x140bb5c2e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3436;

    // 0x140bb5c35: mov r9, qword ptr [rbp - 8]
    r9 = v2982;

    // 0x140bb5c3c: mov cl, byte ptr [rbp - 0x88]
    rcx = t114;

    // 0x140bb5c55: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3798;

    // 0x140bb5c59: mov rdx, qword ptr [rdx + rdi]
    rdx = v2948;

    // 0x140bb5c68: or rbx, r15
    rbx = t115;

    // 0x140bb5c6e: or rbx, rax
    rbx = v6844;

    // 0x140bb5c71: mov rax, r9
    rax = v6787;

    // 0x140bb5c74: imul rax, rbx
    rax = t116;

    // 0x140bb5c78: add rax, rsi
    rax = t117;

    // 0x140bb5c7f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3372;

    // 0x140bb5c86: sub r13, rcx
    r13 = t118;

    // 0x140bb5c89: imul r13, rbx
    r13 = t119;

    // 0x140bb5c94: add r13, rcx
    r13 = t120;

    // 0x140bb5c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3090;

    // 0x140bb5ca2: or esi, r8d
    rsi = t121;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    rdx = t122;

    // 0x140bb5ca9: mov eax, edx
    rax = t122;

    // 0x140bb5cab: sub edx, esi
    rdx = t123;

    // 0x140bb5cad: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2995;

    // 0x140bb5cb4: sub rsi, r12
    rsi = t124;

    // 0x140bb5cb7: imul rsi, rbx
    rsi = t125;

    // 0x140bb5cbb: add rsi, r12
    rsi = t126;

    // 0x140bb5cc4: mov r11d, r8d
    r11 = t127;

    // 0x140bb5cc7: and r11d, r9d
    r11 = t128;

    // 0x140bb5cca: and eax, r9d
    rax = t129;

    // 0x140bb5ccd: and edx, r9d
    rdx = t130;

    // 0x140bb5cd0: shr r8, 0x1b
    r8 = t131;

    // 0x140bb5cd4: mov ebx, r8d
    rbx = t132;

    // 0x140bb5cd7: and ebx, r9d
    rbx = t133;

    // 0x140bb5cda: mov r14, r12
    r14 = v6250;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    rdi = t134;

    // 0x140bb5ce5: or r8d, r14d
    r8 = t135;

    // 0x140bb5cee: seta r15b
    r15 = t136;

    // 0x140bb5cf7: seta r11b
    r11 = t137;

    // 0x140bb5d05: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3946;

    // 0x140bb5d0c: mov r13, qword ptr [rbp - 0x110]
    r13 = v4644;

    // 0x140bb5d17: add edi, r15d
    rdi = t138;

    // 0x140bb5d1a: mov ecx, edi
    rcx = t138;

    // 0x140bb5d1c: and ecx, r9d
    rcx = t139;

    // 0x140bb5d1f: sub edi, r8d
    rdi = t140;

    // 0x140bb5d22: sub edi, r11d
    rdi = t141;

    // 0x140bb5d25: and r9d, edi
    r9 = t142;

    // 0x140bb5d28: shl rdi, 0x1b
    rdi = t143;

    // 0x140bb5d2c: or rdx, rdi
    rdx = t144;

    // 0x140bb5d33: mov r13, qword ptr [rbp - 0x48]
    r13 = v3090;

    // 0x140bb5d37: shr r13, 0x36
    r13 = t145;

    // 0x140bb5d3e: or edi, r13d
    rdi = t146;

    // 0x140bb5d45: seta al
    rax = t147;

    // 0x140bb5d48: add r14d, r15d
    r14 = t148;

    // 0x140bb5d54: sete bl
    rbx = t149;

    // 0x140bb5d57: and ebx, r15d
    rbx = t150;

    // 0x140bb5d5a: or ebx, eax
    rbx = t151;

    // 0x140bb5d61: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x140bb5d68: mov r9, qword ptr [rbp - 0x18]
    r9 = v6435;

    // 0x140bb5d73: mov r9, qword ptr [rbp - 0x40]
    r9 = v6764;

    // 0x140bb5d7b: mov r9, qword ptr [rbp - 8]
    r9 = v6866;

    // 0x140bb5d87: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6910;

    // 0x140bb5d92: mov r9, rcx
    r9 = v7253;

    // 0x140bb5d95: seta al
    rax = t152;

    // 0x140bb5d98: add r8d, r11d
    r8 = t153;

    // 0x140bb5d9b: neg r8d
    r8 = t154;

    // 0x140bb5da7: sete cl
    rcx = t155;

    // 0x140bb5daa: and ecx, r11d
    rcx = t156;

    // 0x140bb5dad: or ecx, eax
    rcx = t157;

    // 0x140bb5daf: add ecx, edi
    rcx = t158;

    // 0x140bb5db1: add r12d, r13d
    r12 = t159;

    // 0x140bb5db4: add r12d, ebx
    r12 = t160;

    // 0x140bb5db7: sub r12d, ecx
    r12 = t161;

    // 0x140bb5dc4: and rcx, rdx
    rcx = t162;

    // 0x140bb5dc7: shl r12, 0x36
    r12 = t163;

    // 0x140bb5dcb: or rcx, r12
    rcx = t164;

    // 0x140bb5dce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6706;

    // 0x140bb5dd2: or rsi, qword ptr [rbp - 0x30]
    rsi = v7442;

    // 0x140bb5de0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3023;

    // 0x140bb5de7: imul rax, rdx
    rax = t165;

    // 0x140bb5deb: sub rdx, rcx
    rdx = t166;

    // 0x140bb5dee: imul rsi, rdx
    rsi = v7459;

    // 0x140bb5df2: sub rax, rcx
    rax = t167;

    // 0x140bb5df5: sub rax, rsi
    rax = t168;

    // 0x140bb5df8: sub rdx, rsi
    rdx = t169;

    // 0x140bb5dfb: add rsi, rcx
    rsi = t170;

    // 0x140bb5dfe: imul rax, qword ptr [rbp - 0x28]
    rax = t171;

    // 0x140bb5e03: add rsi, rax
    rsi = t172;

    // 0x140bb5e06: sub rdx, rax
    rdx = t173;

    // 0x140bb5e0e: add rdx, rsi
    rdx = v7507;

    // 0x140bb5e22: mov rax, qword ptr [rbp - 0x58]
    rax = v3036;

    // 0x140bb5e34: mov r11, rax
    r11 = v7548;

    // 0x140bb5e42: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3038;

    // 0x140bb5e49: imul eax, r9d, 0xe923e673
    rax = t174;

    // 0x140bb5e50: add rax, r11
    rax = v7576;

    // 0x140bb5e53: mov r14, qword ptr [rbp - 0x70]
    r14 = v6504;

    // 0x140bb5e57: imul rax, r14
    rax = v7580;

    // 0x140bb5e5b: add rdx, rax
    rdx = v7590;

    // 0x140bb5e62: sub rsi, rax
    rsi = t175;

    // 0x140bb5e69: sub r11, rax
    r11 = t175;

    // 0x140bb5e6c: add r11, qword ptr [rbp - 0x118]
    r11 = t176;

    // 0x140bb5e73: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3308;

    // 0x140bb5e7a: sub rdx, rcx
    rdx = t177;

    // 0x140bb5e7d: imul rdx, r14
    rdx = v7650;

    // 0x140bb5e81: mov rsi, r14
    rsi = v7588;

    // 0x140bb5e84: add rdx, rcx
    rdx = t178;

    // 0x140bb5e87: mov rax, qword ptr [rbp - 0x48]
    rax = v3090;

    // 0x140bb5e8b: sub rax, rdx
    rax = t179;

    // 0x140bb5e99: mov rcx, rax
    rcx = v7674;

    // 0x140bb5e9c: mov r12, qword ptr [rbp - 0x20]
    r12 = v5739;

    // 0x140bb5ea0: imul rcx, r12
    rcx = v7704;

    // 0x140bb5eb2: mov r8, qword ptr [rbp - 0x98]
    r8 = v2805;

    // 0x140bb5ebc: sub rax, rdx
    rax = t180;

    // 0x140bb5ebf: sub rax, rcx
    rax = t181;

    // 0x140bb5ecc: add rcx, rax
    rcx = t182;

    // 0x140bb5edd: imul rbx, qword ptr [rbp - 0xe8]
    rbx = t183;

    // 0x140bb5ee5: mov rax, qword ptr [rbp - 0x80]
    rax = v6815;

    // 0x140bb5ee9: sub rbx, rax
    rbx = t184;

    // 0x140bb5eec: imul rbx, r14
    rbx = v7779;

    // 0x140bb5ef0: add rbx, rax
    rbx = t185;

    // 0x140bb5ef3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x140bb5efa: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4905;

    // 0x140bb5f3a: imul rdi, rsi
    rdi = v7826;

    // 0x140bb5f48: mov rax, rdx
    rax = v7890;

    // 0x140bb5f51: imul r14, r12
    r14 = v7908;

    // 0x140bb5f65: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3508;

    // 0x140bb5f6c: imul r10, rsi
    r10 = v7938;

    // 0x140bb5f89: add r13, r8
    r13 = v7950;

    // 0x140bb5f8c: imul r13, rsi
    r13 = v7952;

    // 0x140bb5f9d: imul rcx, r9
    rcx = t186;

    // 0x140bb5fa8: sub rcx, r10
    rcx = t187;

    // 0x140bb5fab: mov rsi, rcx
    rsi = v7988;

    // 0x140bb5fae: mov rdx, r12
    rdx = v7706;

    // 0x140bb5fb1: imul rsi, r12
    rsi = v7996;

    // 0x140bb5fbf: imul rax, r9
    rax = t188;

    // 0x140bb5fc3: sub rax, r10
    rax = t189;

    // 0x140bb5fc6: sub rax, rsi
    rax = t190;

    // 0x140bb5fc9: mov r10, qword ptr [rbp - 0x28]
    r10 = v5887;

    // 0x140bb5fcd: imul rax, r10
    rax = t191;

    // 0x140bb5fd1: mov r9, qword ptr [rbp - 8]
    r9 = v7752;

    // 0x140bb5fd5: imul r9, r10
    r9 = t192;

    // 0x140bb5fdd: imul r15, r10
    r15 = t193;

    // 0x140bb5ff8: imul r12, rdx
    r12 = v8074;

    // 0x140bb600c: imul r9, r10
    r9 = t194;

    // 0x140bb6010: or r10, rdx
    r10 = t195;

    // 0x140bb6013: mov r15, qword ptr [rbp - 0x58]
    r15 = v7613;

    // 0x140bb6017: imul r15, r10
    r15 = t196;

    // 0x140bb601b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7594;

    // 0x140bb601f: add rdx, r15
    rdx = t197;

    // 0x140bb6022: sub r11, r15
    r11 = t198;

    // 0x140bb6025: mov r15, qword ptr [rbp - 0x50]
    r15 = v6647;

    // 0x140bb602d: add r11, rdx
    r11 = v8123;

    // 0x140bb6030: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2673;

    // 0x140bb6048: imul r11, qword ptr [rbp - 0xe0]
    r11 = t199;

    // 0x140bb6050: add r11, qword ptr [rbp - 0xb8]
    r11 = t200;

    // 0x140bb6057: add r11, rsi
    r11 = t201;

    // 0x140bb605a: sub rcx, rsi
    rcx = t202;

    // 0x140bb605d: add r11, rax
    r11 = t203;

    // 0x140bb6060: sub rcx, rax
    rcx = t204;

    // 0x140bb6067: add rcx, r11
    rcx = v8196;

    // 0x140bb606a: mov r11, rdx
    r11 = v8153;

    // 0x140bb607e: imul rax, qword ptr [rbp - 0x78]
    rax = t205;

    // 0x140bb608d: add rdx, rax
    rdx = t206;

    // 0x140bb6090: imul rdx, qword ptr [rbp - 0x158]
    rdx = t207;

    // 0x140bb609f: mov rax, qword ptr [rbp - 0x160]
    rax = v3064;

    // 0x140bb60a6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3244;

    // 0x140bb60ad: sub rax, rdx
    rax = t208;

    // 0x140bb60b0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6853;

    // 0x140bb60b7: imul rax, rcx
    rax = t209;

    // 0x140bb60bb: add rax, rdx
    rax = t210;

    // 0x140bb60c5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3077;

    // 0x140bb60cc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3180;

    // 0x140bb60d3: sub rax, rdx
    rax = t211;

    // 0x140bb60d6: imul rax, rcx
    rax = t212;

    // 0x140bb60da: add rax, rdx
    rax = t213;

    // 0x140bb60e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7664;

    // 0x140bb60eb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7708;

    // 0x140bb60ef: add rcx, rdx
    rcx = t214;

    // 0x140bb60f2: mov rax, qword ptr [rbp - 0x48]
    rax = v7674;

    // 0x140bb60f6: sub rax, rdx
    rax = t215;

    // 0x140bb60f9: mov rdx, qword ptr [rbp - 8]
    rdx = v8034;

    // 0x140bb60fd: add rcx, rdx
    rcx = t216;

    // 0x140bb6100: sub rax, rdx
    rax = t217;

    // 0x140bb6107: add rax, rcx
    rax = v8364;

    // 0x140bb6111: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3103;

    // 0x140bb6118: sub rdx, rbx
    rdx = t218;

    // 0x140bb611b: imul rdx, r10
    rdx = t219;

    // 0x140bb611f: mov rax, qword ptr [rbp - 0xa8]
    rax = v2995;

    // 0x140bb6126: sub rax, rbx
    rax = t220;

    // 0x140bb6129: sub rax, rdx
    rax = t221;

    // 0x140bb6130: add rdx, rbx
    rdx = t222;

    // 0x140bb6133: add rdx, rax
    rdx = v8439;

    // 0x140bb613d: mov rax, qword ptr [rbp - 0x60]
    rax = t223;

    // 0x140bb6141: sub rax, r14
    rax = t224;

    // 0x140bb6144: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8049;

    // 0x140bb614b: sub rax, rdx
    rax = t225;

    // 0x140bb614e: mov rcx, rax
    rcx = v8478;

    // 0x140bb615b: add rax, rcx
    rax = t226;

    // 0x140bb6165: add rdi, rdx
    rdi = t227;

    // 0x140bb6172: add rdx, rdi
    rdx = t228;

    // 0x140bb6175: mov r10, qword ptr [rbp - 0x100]
    r10 = v6296;

    // 0x140bb6180: add rdx, rax
    rdx = v8524;

    // 0x140bb619b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x140bb61a2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3021;

    // 0x140bb61c9: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8598;

    // 0x140bb61fb: add rdx, rax
    rdx = v8580;

    // 0x140bb6214: sub r8, r9
    r8 = t229;

    // 0x140bb6221: add rdx, r8
    rdx = t230;

    // 0x140bb6224: imul rdx, qword ptr [rbp - 0x108]
    rdx = 0x0;

    // 0x140bb622c: sub r8, rdx
    r8 = v8678;

    // 0x140bb6239: add rsi, r8
    rsi = t231;

    // 0x140bb623c: imul rsi, r10
    rsi = 0x0;

    // 0x140bb6240: add rax, rcx
    rax = v8568;

    // 0x140bb6249: add rax, r9
    rax = t232;

    // 0x140bb624c: add rax, rdx
    rax = v8746;

    // 0x140bb624f: add rax, qword ptr [rbp - 0x18]
    rax = t233;

    // 0x140bb625d: add rcx, rsi
    rcx = v8770;

    // 0x140bb6260: add rcx, rax
    rcx = t234;

    // 0x140bb6263: mov r12, r11
    r12 = v8224;

    // 0x140bb626d: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x140405fff: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v8620;

    // 0x140406007: mov rax, qword ptr [r12 + 0x198]
    rax = v8538;

    // 0x140391316: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x14039131b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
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
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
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

    // 0x140391325: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016f87c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016f88d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb4f4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb4f5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x3b;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x13;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140bb4f83: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbb7dc6d5493662;

    // 0x140bb4f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4145f1df288901c8;

    // 0x140bb4fb2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4145f1df288901c7;

    // 0x140bb5010: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t319;
    *(uint8_t*)0x7fff001fede6 = t320;
    *(uint8_t*)0x7fff001fede5 = t321;
    *(uint8_t*)0x7fff001fede4 = t322;
    *(uint8_t*)0x7fff001fede3 = t323;
    *(uint8_t*)0x7fff001fede2 = t324;
    *(uint8_t*)0x7fff001fede1 = t325;
    *(uint64_t*)0x7fff001fede0 = v2956;

    // 0x140bb5019: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x140bb5022: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2982;

    // 0x140bb502b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t333;
    *(uint8_t*)0x7fff001fed8e = t334;
    *(uint8_t*)0x7fff001fed8d = t335;
    *(uint8_t*)0x7fff001fed8c = t336;
    *(uint8_t*)0x7fff001fed8b = t337;
    *(uint8_t*)0x7fff001fed8a = t338;
    *(uint8_t*)0x7fff001fed89 = t339;
    *(uint64_t*)0x7fff001fed88 = v2995;

    // 0x140bb503a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t340;
    *(uint8_t*)0x7fff001fedfe = t341;
    *(uint8_t*)0x7fff001fedfd = t342;
    *(uint8_t*)0x7fff001fedfc = t343;
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x140bb504e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t347;
    *(uint8_t*)0x7fff001feda6 = t348;
    *(uint8_t*)0x7fff001feda5 = t349;
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint8_t*)0x7fff001feda3 = t351;
    *(uint8_t*)0x7fff001feda2 = t352;
    *(uint8_t*)0x7fff001feda1 = t353;
    *(uint64_t*)0x7fff001feda0 = v3023;

    // 0x140bb5065: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v3038;

    // 0x140bb5074: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t361;
    *(uint8_t*)0x7fff001fecde = t362;
    *(uint8_t*)0x7fff001fecdd = t363;
    *(uint8_t*)0x7fff001fecdc = t364;
    *(uint8_t*)0x7fff001fecdb = t365;
    *(uint8_t*)0x7fff001fecda = t366;
    *(uint8_t*)0x7fff001fecd9 = t367;
    *(uint64_t*)0x7fff001fecd8 = v3051;

    // 0x140bb5083: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t368;
    *(uint8_t*)0x7fff001fecd6 = t369;
    *(uint8_t*)0x7fff001fecd5 = t370;
    *(uint8_t*)0x7fff001fecd4 = t371;
    *(uint8_t*)0x7fff001fecd3 = t372;
    *(uint8_t*)0x7fff001fecd2 = t373;
    *(uint8_t*)0x7fff001fecd1 = t374;
    *(uint64_t*)0x7fff001fecd0 = v3064;

    // 0x140bb5092: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v3077;

    // 0x140bb50a1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t382;
    *(uint8_t*)0x7fff001fedee = t383;
    *(uint8_t*)0x7fff001feded = t384;
    *(uint8_t*)0x7fff001fedec = t385;
    *(uint8_t*)0x7fff001fedeb = t386;
    *(uint8_t*)0x7fff001fedea = t387;
    *(uint8_t*)0x7fff001fede9 = t388;
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x140bb50ad: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t389;
    *(uint8_t*)0x7fff001fed4e = t390;
    *(uint8_t*)0x7fff001fed4d = t391;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint8_t*)0x7fff001fed4b = t393;
    *(uint8_t*)0x7fff001fed4a = t394;
    *(uint8_t*)0x7fff001fed49 = t395;
    *(uint64_t*)0x7fff001fed48 = v3103;

    // 0x140bb50be: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fecc8 = v2948;

    // 0x140bb50fa: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x11;
    *(uint8_t*)0x7fff001fed6e = 0xde;
    *(uint8_t*)0x7fff001fed6d = 0xf2;
    *(uint8_t*)0x7fff001fed6c = 0xd7;
    *(uint8_t*)0x7fff001fed6b = 0xc3;
    *(uint8_t*)0x7fff001fed6a = 0xc;
    *(uint8_t*)0x7fff001fed69 = 0xaf;
    *(uint64_t*)0x7fff001fed68 = v3180;

    // 0x140bb5139: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x11;
    *(uint8_t*)0x7fff001fece6 = 0xde;
    *(uint8_t*)0x7fff001fece5 = 0xf2;
    *(uint8_t*)0x7fff001fece4 = 0xd7;
    *(uint8_t*)0x7fff001fece3 = 0xc3;
    *(uint8_t*)0x7fff001fece2 = 0xc;
    *(uint8_t*)0x7fff001fece1 = 0xaf;
    *(uint64_t*)0x7fff001fece0 = v3244;

    // 0x140bb5178: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3308;

    // 0x140bb51b7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x11;
    *(uint8_t*)0x7fff001fecf6 = 0xde;
    *(uint8_t*)0x7fff001fecf5 = 0xf2;
    *(uint8_t*)0x7fff001fecf4 = 0xd7;
    *(uint8_t*)0x7fff001fecf3 = 0xc3;
    *(uint8_t*)0x7fff001fecf2 = 0xc;
    *(uint8_t*)0x7fff001fecf1 = 0xaf;
    *(uint64_t*)0x7fff001fecf0 = v3372;

    // 0x140bb51f6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x11;
    *(uint8_t*)0x7fff001fecfe = 0xde;
    *(uint8_t*)0x7fff001fecfd = 0xf2;
    *(uint8_t*)0x7fff001fecfc = 0xd7;
    *(uint8_t*)0x7fff001fecfb = 0xc3;
    *(uint8_t*)0x7fff001fecfa = 0xc;
    *(uint8_t*)0x7fff001fecf9 = 0xaf;
    *(uint64_t*)0x7fff001fecf8 = v3436;

    // 0x140bb5246: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t396;
    *(uint8_t*)0x7fff001fed7e = t397;
    *(uint8_t*)0x7fff001fed7d = t398;
    *(uint8_t*)0x7fff001fed7c = t399;
    *(uint8_t*)0x7fff001fed7b = t400;
    *(uint8_t*)0x7fff001fed7a = t401;
    *(uint8_t*)0x7fff001fed79 = t402;
    *(uint64_t*)0x7fff001fed78 = v3508;

    // 0x140bb525d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v2856;

    // 0x140bb52a7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x140bb52b1: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x140bb52bc: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3674;

    // 0x140bb52ed: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x140bb5315: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3798;

    // 0x140bb5346: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa27977fa9d8490d8;

    // 0x140bb534f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3865;

    // 0x140bb5360: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x7b;
    *(uint8_t*)0x7fff001fed9e = 0xd7;
    *(uint8_t*)0x7fff001fed9d = 0xa6;
    *(uint8_t*)0x7fff001fed9c = 0xd4;
    *(uint8_t*)0x7fff001fed9b = 0x1f;
    *(uint8_t*)0x7fff001fed9a = 0x5f;
    *(uint8_t*)0x7fff001fed99 = 0x67;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x140bb5387: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0xf8;
    *(uint8_t*)0x7fff001fed0b = 0x3;
    *(uint8_t*)0x7fff001fed0a = 0x9b;
    *(uint8_t*)0x7fff001fed09 = 0x6d;
    *(uint64_t*)0x7fff001fed08 = v3946;

    // 0x140bb5396: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x140bb53b4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4005;

    // 0x140bb53bf: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4023;

    // 0x140bb53ce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4045;

    // 0x140bb53d5: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140bb543a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5441: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb5467: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb547a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54c0: cmp qword ptr [rbp - 0x20], r14
    *(bytes<0>*)<sym> = v4045;

    // 0x140bb54c7: cmp r10, r14
    *(bytes<0>*)<sym> = v4109;

    // 0x140bb54dc: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb54e9: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb551b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa8;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0xa0;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0xb5;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0x7b;
    *(uint64_t*)0x7fff001fed18 = v4582;

    // 0x140bb5555: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x44;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0x97;
    *(uint8_t*)0x7fff001fed24 = 0xa1;
    *(uint8_t*)0x7fff001fed23 = 0xf1;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x63;
    *(uint64_t*)0x7fff001fed20 = v4644;

    // 0x140bb5639: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf9;
    *(uint8_t*)0x7fff001fed16 = 0x51;
    *(uint8_t*)0x7fff001fed15 = 0x54;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0xb2;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x91;
    *(uint64_t*)0x7fff001fed10 = v4905;

    // 0x140bb568e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ae9eba5405c6545;

    // 0x140bb569e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5021;

    // 0x140bb573c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5196;

    // 0x140bb5757: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xa6;
    *(uint8_t*)0x7fff001fed3e = 0x64;
    *(uint8_t*)0x7fff001fed3d = 0x83;
    *(uint8_t*)0x7fff001fed3c = 0x24;
    *(uint8_t*)0x7fff001fed3b = 0xba;
    *(uint8_t*)0x7fff001fed3a = 0xb3;
    *(uint8_t*)0x7fff001fed39 = 0x26;
    *(uint64_t*)0x7fff001fed38 = v5236;

    // 0x140bb5773: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x140bb57d2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x11;
    *(uint8_t*)0x7fff001fed46 = 0x47;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0x58;
    *(uint8_t*)0x7fff001fed43 = 0x91;
    *(uint8_t*)0x7fff001fed42 = 0x98;
    *(uint8_t*)0x7fff001fed41 = 0xe7;
    *(uint64_t*)0x7fff001fed40 = v5376;

    // 0x140bb57e9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5400;

    // 0x140bb581c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x7d;
    *(uint8_t*)0x7fff001fed06 = 0x2c;
    *(uint8_t*)0x7fff001fed05 = 0xa5;
    *(uint8_t*)0x7fff001fed04 = 0xce;
    *(uint8_t*)0x7fff001fed03 = 0x45;
    *(uint8_t*)0x7fff001fed02 = 0x1e;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v5471;

    // 0x140bb5907: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5739;

    // 0x140bb5912: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5752;

    // 0x140bb595f: cmp r10, rax
    *(bytes<0>*)<sym> = t403;

    // 0x140bb5965: and ecx, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x140bb5969: and ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x140bb596b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t406;
    *(uint8_t*)0x7fff001fee0e = t407;
    *(uint8_t*)0x7fff001fee0d = t408;
    *(uint8_t*)0x7fff001fee0c = t409;
    *(uint8_t*)0x7fff001fee0b = t410;
    *(uint8_t*)0x7fff001fee0a = t411;
    *(uint8_t*)0x7fff001fee09 = t412;
    *(uint64_t*)0x7fff001fee08 = v5887;

    // 0x140bb5a92: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6213;

    // 0x140bb5ae9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t413;
    *(uint8_t*)0x7fff001fedd6 = t414;
    *(uint8_t*)0x7fff001fedd5 = t415;
    *(uint8_t*)0x7fff001fedd4 = t416;
    *(uint8_t*)0x7fff001fedd3 = t417;
    *(uint8_t*)0x7fff001fedd2 = t418;
    *(uint8_t*)0x7fff001fedd1 = t419;
    *(uint64_t*)0x7fff001fedd0 = v6314;

    // 0x140bb5b2e: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6296;

    // 0x140bb5b38: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t420;
    *(uint8_t*)0x7fff001fee1e = t421;
    *(uint8_t*)0x7fff001fee1d = t422;
    *(uint8_t*)0x7fff001fee1c = t423;
    *(uint8_t*)0x7fff001fee1b = t424;
    *(uint8_t*)0x7fff001fee1a = t425;
    *(uint8_t*)0x7fff001fee19 = t426;
    *(uint64_t*)0x7fff001fee18 = v6435;

    // 0x140bb5b70: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6504;

    // 0x140bb5be2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6647;

    // 0x140bb5c0c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6706;

    // 0x140bb5c1f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t427;
    *(uint8_t*)0x7fff001fedbe = t428;
    *(uint8_t*)0x7fff001fedbd = t429;
    *(uint8_t*)0x7fff001fedbc = t430;
    *(uint8_t*)0x7fff001fedbb = t431;
    *(uint8_t*)0x7fff001fedba = t432;
    *(uint8_t*)0x7fff001fedb9 = t433;
    *(uint64_t*)0x7fff001fedb8 = v6742;

    // 0x140bb5c2a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v6764;

    // 0x140bb5c5d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x11;
    *(uint8_t*)0x7fff001fedb6 = 0xde;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0xc;
    *(uint8_t*)0x7fff001fedb1 = 0xaf;
    *(uint64_t*)0x7fff001fedb0 = v6815;

    // 0x140bb5c7b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t441;
    *(uint8_t*)0x7fff001fee2e = t442;
    *(uint8_t*)0x7fff001fee2d = t443;
    *(uint8_t*)0x7fff001fee2c = t444;
    *(uint8_t*)0x7fff001fee2b = t445;
    *(uint8_t*)0x7fff001fee2a = t446;
    *(uint8_t*)0x7fff001fee29 = t447;
    *(uint64_t*)0x7fff001fee28 = v6866;

    // 0x140bb5c8d: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t448;
    *(uint8_t*)0x7fff001fedae = t449;
    *(uint8_t*)0x7fff001fedad = t450;
    *(uint8_t*)0x7fff001fedac = t451;
    *(uint8_t*)0x7fff001fedab = t452;
    *(uint8_t*)0x7fff001fedaa = t453;
    *(uint8_t*)0x7fff001feda9 = t454;
    *(uint64_t*)0x7fff001feda8 = v6853;

    // 0x140bb5c97: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t455;
    *(uint8_t*)0x7fff001fedfe = t456;
    *(uint8_t*)0x7fff001fedfd = t457;
    *(uint8_t*)0x7fff001fedfc = t458;
    *(uint8_t*)0x7fff001fedfb = t459;
    *(uint8_t*)0x7fff001fedfa = t460;
    *(uint8_t*)0x7fff001fedf9 = t461;
    *(uint64_t*)0x7fff001fedf8 = v6910;

    // 0x140bb5ca2: or esi, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x140bb5ca5: lea edx, [r12 + r8]
    *(bytes<0>*)<sym> = t463;

    // 0x140bb5cab: sub edx, esi
    *(bytes<0>*)<sym> = t464;

    // 0x140bb5cc4: mov r11d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x140bb5cc7: and r11d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x140bb5cca: and eax, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x140bb5ccd: and edx, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x140bb5cd4: mov ebx, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x140bb5cd7: and ebx, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x140bb5ce1: lea edi, [r14 + r8]
    *(bytes<0>*)<sym> = t471;

    // 0x140bb5ce5: or r8d, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x140bb5ceb: cmp r11d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x140bb5cf5: cmp edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x140bb5d13: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001feccf = 0x44;
    *(uint8_t*)0x7fff001fecce = 0xb8;
    *(uint8_t*)0x7fff001feccd = 0x97;
    *(uint8_t*)0x7fff001feccc = 0xa1;
    *(uint8_t*)0x7fff001feccb = 0xf1;
    *(uint8_t*)0x7fff001fecca = 0x8b;
    *(uint8_t*)0x7fff001fecc9 = 0x63;
    *(uint64_t*)0x7fff001fecc8 = v7082;

    // 0x140bb5d17: add edi, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x140bb5d1c: and ecx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x140bb5d1f: sub edi, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x140bb5d22: sub edi, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x140bb5d25: and r9d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x140bb5d3e: or edi, r13d
    *(bytes<0>*)<sym> = t480;

    // 0x140bb5d43: cmp ebx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x140bb5d48: add r14d, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x140bb5d4d: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t483;

    // 0x140bb5d57: and ebx, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x140bb5d5a: or ebx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140bb5d5e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x140bb5d6c: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v7255;

    // 0x140bb5d6f: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x140bb5d77: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v7279;

    // 0x140bb5d7f: mov qword ptr [rcx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t508;
    *(uint8_t*)0x7fff001fee8e = t509;
    *(uint8_t*)0x7fff001fee8d = t510;
    *(uint8_t*)0x7fff001fee8c = t511;
    *(uint8_t*)0x7fff001fee8b = t512;
    *(uint8_t*)0x7fff001fee8a = t513;
    *(uint8_t*)0x7fff001fee89 = t514;
    *(uint64_t*)0x7fff001fee88 = v7292;

    // 0x140bb5d83: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v6969;

    // 0x140bb5d8b: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
    *(uint64_t*)0x7fff001feec8 = v7316;

    // 0x140bb5d98: add r8d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x140bb5d9b: neg r8d
    *(bytes<0>*)<sym> = t530;

    // 0x140bb5da0: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t531;

    // 0x140bb5daa: and ecx, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x140bb5dad: or ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x140bb5daf: add ecx, edi
    *(bytes<0>*)<sym> = t534;

    // 0x140bb5db1: add r12d, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x140bb5db4: add r12d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x140bb5db7: sub r12d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x140bb5e11: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t538;
    *(uint8_t*)0x7fff001fef2e = t539;
    *(uint8_t*)0x7fff001fef2d = t540;
    *(uint8_t*)0x7fff001fef2c = t541;
    *(uint8_t*)0x7fff001fef2b = t542;
    *(uint8_t*)0x7fff001fef2a = t543;
    *(uint8_t*)0x7fff001fef29 = t544;
    *(uint64_t*)0x7fff001fef28 = v7527;

    // 0x140bb5e49: imul eax, r9d, 0xe923e673
    *(bytes<0>*)<sym> = t545;

    // 0x140bb5e5e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t546;
    *(uint8_t*)0x7fff001fedf6 = t547;
    *(uint8_t*)0x7fff001fedf5 = t548;
    *(uint8_t*)0x7fff001fedf4 = t549;
    *(uint8_t*)0x7fff001fedf3 = t550;
    *(uint8_t*)0x7fff001fedf2 = t551;
    *(uint8_t*)0x7fff001fedf1 = t552;
    *(uint64_t*)0x7fff001fedf0 = v7594;

    // 0x140bb5e65: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t553;
    *(uint8_t*)0x7fff001fedde = t554;
    *(uint8_t*)0x7fff001feddd = t555;
    *(uint8_t*)0x7fff001feddc = t556;
    *(uint8_t*)0x7fff001feddb = t557;
    *(uint8_t*)0x7fff001fedda = t558;
    *(uint8_t*)0x7fff001fedd9 = t559;
    *(uint64_t*)0x7fff001fedd8 = v7613;

    // 0x140bb5e8e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v7674;

    // 0x140bb5e92: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t567;
    *(uint8_t*)0x7fff001fed86 = t568;
    *(uint8_t*)0x7fff001fed85 = t569;
    *(uint8_t*)0x7fff001fed84 = t570;
    *(uint8_t*)0x7fff001fed83 = t571;
    *(uint8_t*)0x7fff001fed82 = t572;
    *(uint8_t*)0x7fff001fed81 = t573;
    *(uint64_t*)0x7fff001fed80 = v7664;

    // 0x140bb5ea4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v7708;

    // 0x140bb5ecf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t581;
    *(uint8_t*)0x7fff001fee2e = t582;
    *(uint8_t*)0x7fff001fee2d = t583;
    *(uint8_t*)0x7fff001fee2c = t584;
    *(uint8_t*)0x7fff001fee2b = t585;
    *(uint8_t*)0x7fff001fee2a = t586;
    *(uint8_t*)0x7fff001fee29 = t587;
    *(uint64_t*)0x7fff001fee28 = v7752;

    // 0x140bb5f05: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0x6;
    *(uint8_t*)0x7fff001fee23 = 0xed;
    *(uint8_t*)0x7fff001fee22 = 0x42;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v7803;

    // 0x140bb5f41: sub qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t588;
    *(uint8_t*)0x7fff001fedd6 = t589;
    *(uint8_t*)0x7fff001fedd5 = t590;
    *(uint8_t*)0x7fff001fedd4 = t591;
    *(uint8_t*)0x7fff001fedd3 = t592;
    *(uint8_t*)0x7fff001fedd2 = t593;
    *(uint8_t*)0x7fff001fedd1 = t594;
    *(uint64_t*)0x7fff001fedd0 = t223;

    // 0x140bb5fa1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t595;
    *(uint8_t*)0x7fff001fed7e = t596;
    *(uint8_t*)0x7fff001fed7d = t597;
    *(uint8_t*)0x7fff001fed7c = t598;
    *(uint8_t*)0x7fff001fed7b = t599;
    *(uint8_t*)0x7fff001fed7a = t600;
    *(uint8_t*)0x7fff001fed79 = t601;
    *(uint64_t*)0x7fff001fed78 = v7940;

    // 0x140bb5fd9: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t602;
    *(uint8_t*)0x7fff001fee2e = t603;
    *(uint8_t*)0x7fff001fee2d = t604;
    *(uint8_t*)0x7fff001fee2c = t605;
    *(uint8_t*)0x7fff001fee2b = t606;
    *(uint8_t*)0x7fff001fee2a = t607;
    *(uint8_t*)0x7fff001fee29 = t608;
    *(uint64_t*)0x7fff001fee28 = v8034;

    // 0x140bb5fe1: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t609;
    *(uint8_t*)0x7fff001feda6 = t610;
    *(uint8_t*)0x7fff001feda5 = t611;
    *(uint8_t*)0x7fff001feda4 = t612;
    *(uint8_t*)0x7fff001feda3 = t613;
    *(uint8_t*)0x7fff001feda2 = t614;
    *(uint8_t*)0x7fff001feda1 = t615;
    *(uint64_t*)0x7fff001feda0 = v8049;

    // 0x140bb6037: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t616;
    *(uint8_t*)0x7fff001fef36 = t617;
    *(uint8_t*)0x7fff001fef35 = t618;
    *(uint8_t*)0x7fff001fef34 = t619;
    *(uint8_t*)0x7fff001fef33 = t620;
    *(uint8_t*)0x7fff001fef32 = t621;
    *(uint8_t*)0x7fff001fef31 = t622;
    *(uint64_t*)0x7fff001fef30 = v8145;

    // 0x140bb606d: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t623;
    *(uint8_t*)0x7fff001fef3e = t624;
    *(uint8_t*)0x7fff001fef3d = t625;
    *(uint8_t*)0x7fff001fef3c = t626;
    *(uint8_t*)0x7fff001fef3b = t627;
    *(uint8_t*)0x7fff001fef3a = t628;
    *(uint8_t*)0x7fff001fef39 = t629;
    *(uint64_t*)0x7fff001fef38 = v8216;

    // 0x140bb6098: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v8253;

    // 0x140bb60be: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t637;
    *(uint8_t*)0x7fff001fef66 = t638;
    *(uint8_t*)0x7fff001fef65 = t639;
    *(uint8_t*)0x7fff001fef64 = t640;
    *(uint8_t*)0x7fff001fef63 = t641;
    *(uint8_t*)0x7fff001fef62 = t642;
    *(uint8_t*)0x7fff001fef61 = t643;
    *(uint64_t*)0x7fff001fef60 = v8286;

    // 0x140bb60dd: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t644;
    *(uint8_t*)0x7fff001fef96 = t645;
    *(uint8_t*)0x7fff001fef95 = t646;
    *(uint8_t*)0x7fff001fef94 = t647;
    *(uint8_t*)0x7fff001fef93 = t648;
    *(uint8_t*)0x7fff001fef92 = t649;
    *(uint8_t*)0x7fff001fef91 = t650;
    *(uint64_t*)0x7fff001fef90 = v8321;

    // 0x140bb610a: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t651;
    *(uint8_t*)0x7fff001fef9e = t652;
    *(uint8_t*)0x7fff001fef9d = t653;
    *(uint8_t*)0x7fff001fef9c = t654;
    *(uint8_t*)0x7fff001fef9b = t655;
    *(uint8_t*)0x7fff001fef9a = t656;
    *(uint8_t*)0x7fff001fef99 = t657;
    *(uint64_t*)0x7fff001fef98 = v8384;

    // 0x140bb6136: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v8447;

    // 0x140bb6183: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t665;
    *(uint8_t*)0x7fff001fefde = t666;
    *(uint8_t*)0x7fff001fefdd = t667;
    *(uint8_t*)0x7fff001fefdc = t668;
    *(uint8_t*)0x7fff001fefdb = t669;
    *(uint8_t*)0x7fff001fefda = t670;
    *(uint8_t*)0x7fff001fefd9 = t671;
    *(uint64_t*)0x7fff001fefd8 = v8538;

    // 0x140bb61de: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xe7;
    *(uint64_t*)0x7fff001fefe0 = v8620;

    // 0x140bb61fe: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0xfe;
    *(uint64_t*)0x7fff001fefe8 = v8653;
```
