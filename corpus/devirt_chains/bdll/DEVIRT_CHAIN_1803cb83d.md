# Devirtualized pseudocode — chain bdll_1803cb83d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb83d` |
| seed | `0xb5448ab8679d5aa0` |
| insns_emulated | `3690` |
| expected_insns | `973` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7ac83e099551f1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 6372 |
| stmts after lifting | 2260 |
| constant-only writes before fold | 1240 |
| constant-only writes after fold  | 1240 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6b62251a7b789459
   rdx = 0x4e20a15c2de4177c
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef28
   rip = 0xb7ac83e099551f1f
```

## CSE common sub-expressions

```
    t1 = (v2954 * v2055)
    t2 = (v3296 + v3283)
    t3 = (v3308 ^ v3306)
    t4 = (v3310 * v3306)
    t5 = (v3321 >> 0x3c)
    t6 = (v3330 >> 0x20)
    t7 = (v3332 >> (zext<64>(extract<7:0>(v3323)) & 0x3f))
    t8 = (v3339 ^ v3317)
    t9 = (v3362 * v3306)
   t10 = (v3377 ^ v3375)
   t11 = (v3379 * v3375)
   t12 = (v3390 >> 0x3c)
   t13 = (v3399 >> 0x20)
   t14 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t15 = (v3408 ^ v3386)
   t16 = (v3424 ^ v3422)
   t17 = (v3426 * v3422)
   t18 = (v3437 >> 0x3c)
   t19 = (v3446 >> 0x20)
   t20 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t21 = (v3415 * v3375)
   t22 = (v3455 ^ v3433)
   t23 = (v3466 * v3422)
   t24 = (v3473 ^ v3462)
   t25 = (v3486 ^ v3484)
   t26 = (v3499 * v3484)
   t27 = (v3510 >> 0x3c)
   t28 = (v3519 >> 0x20)
   t29 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t30 = (v3535 ^ v3477)
   t31 = (v3528 ^ v3506)
   t32 = (v3544 * v3484)
   t33 = (v3551 ^ v3462)
   t34 = (v3562 ^ v3555)
   t35 = -(v3580)
   t36 = (v3640 + v2059)
   t37 = (v3373 ^ v3462)
   t38 = (v3685 + v3667)
   t39 = (v3564 | v3537)
   t40 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t41 = (v3298 ^ v3711)
   t42 = (v3713 * v3711)
   t43 = (v3724 >> 0x3c)
   t44 = (v3733 >> 0x20)
   t45 = (v3735 >> (zext<64>(extract<7:0>(v3726)) & 0x3f))
   t46 = (v3742 ^ v3720)
   t47 = (v3749 * v3711)
   t48 = (v3756 ^ v3462)
   t49 = concat(0x0, ((v3782 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3921)
   t51 = (v3687 * v3922)
   t52 = (v3973 - v3969)
   t53 = (v3983 + v3975)
   t54 = (v4269 - v4032)
   t55 = (v4474 - v4032)
   t56 = (v4481 - v4283)
   t57 = (v4550 + v4502)
   t58 = (v4564 + v4032)
   t59 = (v4585 - v4577)
   t60 = (v4941 - v4032)
   t61 = (v4943 - v4951)
   t62 = (v4977 + v4969)
   t63 = (v5380 - v4032)
   t64 = (v5382 - v4951)
   t65 = (v5422 + v5414)
   t66 = (v4032 + v3826)
   t67 = (v5432 + v4564)
   t68 = (v5464 + v5456)
   t69 = (v5519 - v5521)
   t70 = -(v5660)
   t71 = (v5639 * v5687)
   t72 = (v5689 + v5677)
   t73 = (v5701 - v5687)
   t74 = (v5512 + v5707)
   t75 = (v5773 + v5723)
   t76 = (v5861 + v5707)
   t77 = (v5893 + v5885)
   t78 = (v5905 + v5660)
   t79 = (v5996 - v3878)
   t80 = (v6325 - v6527)
   t81 = (v6529 + v6518)
   t82 = (v6597 ^ v6593)
   t83 = (v6599 * v6593)
   t84 = (v6610 >> 0x3c)
   t85 = (v6619 >> 0x20)
   t86 = (v6621 >> (zext<64>(extract<7:0>(v6612)) & 0x3f))
   t87 = (v6628 ^ v6606)
   t88 = (v6635 * v6593)
   t89 = (v6648 ^ v6646)
   t90 = (v6650 * v6646)
   t91 = (v6661 >> 0x3c)
   t92 = (v6657 >> 0x20)
   t93 = (v6672 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
   t94 = (v6679 ^ v6663)
   t95 = (v6686 * v6646)
   t96 = (v6693 ^ v6642)
   t97 = (v6704 ^ v6697)
   t98 = (v6713 * v6706)
   t99 = (v6719 * v6721)
  t100 = (v6727 + v6723)
  t101 = (v6729 + v6715)
  t102 = (v6745 * v6721)
  t103 = (v6751 * v6721)
  t104 = (v6737 * v6757)
  t105 = (v6753 - v6759)
  t106 = (v6771 + v6763)
  t107 = (v6759 + v6747)
  t108 = (v6789 + v6781)
  t109 = (v6791 + v6835)
  t110 = concat(extract<63:8>(v6839), 0x1)
  t111 = (v6828 | v6757)
  t112 = (v7023 * v7016)
  t113 = (v7029 + v7025)
  t114 = (v7031 * v6525)
  t115 = (v7054 * v7016)
  t116 = (v7060 + v7056)
  t117 = (v7062 * v3891)
  t118 = (v7292 * v6757)
  t119 = (v7304 - v7300)
  t120 = (v7314 + v7306)
  t121 = (v7336 - v7328)
  t122 = (v7346 + v7338)
  t123 = (v7360 - v7328)
  t124 = (v7380 + v7378)
  t125 = (v7328 + v7290)
  t126 = (v7410 + v7402)
  t127 = (v7441 + v3667)
  t128 = (v7468 * v6757)
  t129 = (v7470 + v3852)
  t130 = (v7482 * v6757)
  t131 = (v7484 + v7488)
  t132 = (v7504 + v7496)
  t133 = (v7496 - v7514)
  t134 = (v7526 + v7518)
  t135 = (v7548 + v7540)
  t136 = (v7562 + v7488)
  t137 = (v7582 + v7514)
  t138 = (v7622 + v7614)
  t139 = (v7624 + v5489)
  t140 = (v7852 * v7850)
  t141 = (v7858 >> 0x20)
  t142 = (v7867 >> 0x3c)
  t143 = (v7860 >> (zext<64>(extract<7:0>(v7869)) & 0x3f))
  t144 = (v7876 ^ v7854)
  t145 = (v7887 * v7850)
  t146 = (v7894 ^ v7848)
  t147 = (v7926 * v7898)
  t148 = (v7932 ^ v7928)
  t149 = extract<63:0>(bvsdiv(0x0, sext<?>(v7934)))
  t150 = extract<63:0>(bvsmod(0x0, sext<?>(v7934)))
  t151 = (v7949 * v7898)
  t152 = (v7955 ^ v7951)
  t153 = (v7964 >> (zext<64>(extract<7:0>(v7957)) & 0x3f))
  t154 = (v7946 + v7957)
  t155 = (v7975 * v7898)
  t156 = (v7981 ^ v7977)
  t157 = (v7990 - v7966)
  t158 = (v7966 + v7946)
  t159 = (((v8010 | v8014) == 1) ? v7973 : v8000)
  t160 = (((~(v8031) & ~(v8035)) == 1) ? v7983 : v8027)
  t161 = (v7934 * v8037)
  t162 = (v8043 * v7898)
  t163 = (v8049 ^ v7848)
  t164 = (v8051 ^ v8045)
  t165 = (v8065 * v7898)
  t166 = (v8071 - v8067)
  t167 = extract<63:56>(v2059)
  t168 = extract<55:48>(v2059)
  t169 = extract<47:40>(v2059)
  t170 = extract<39:32>(v2059)
  t171 = extract<31:24>(v2059)
  t172 = extract<23:16>(v2059)
  t173 = extract<15:8>(v2059)
  t174 = extract<63:56>(v2050)
  t175 = extract<55:48>(v2050)
  t176 = extract<47:40>(v2050)
  t177 = extract<39:32>(v2050)
  t178 = extract<31:24>(v2050)
  t179 = extract<23:16>(v2050)
  t180 = extract<15:8>(v2050)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2049)
  t196 = extract<55:48>(v2049)
  t197 = extract<47:40>(v2049)
  t198 = extract<39:32>(v2049)
  t199 = extract<31:24>(v2049)
  t200 = extract<23:16>(v2049)
  t201 = extract<15:8>(v2049)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2247)
  t224 = extract<55:48>(v2247)
  t225 = extract<47:40>(v2247)
  t226 = extract<39:32>(v2247)
  t227 = extract<31:24>(v2247)
  t228 = extract<23:16>(v2247)
  t229 = extract<15:8>(v2247)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v3283)
  t252 = extract<55:48>(v3283)
  t253 = extract<47:40>(v3283)
  t254 = extract<39:32>(v3283)
  t255 = extract<31:24>(v3283)
  t256 = extract<23:16>(v3283)
  t257 = extract<15:8>(v3283)
  t258 = extract<63:56>(v3298)
  t259 = extract<55:48>(v3298)
  t260 = extract<47:40>(v3298)
  t261 = extract<39:32>(v3298)
  t262 = extract<31:24>(v3298)
  t263 = extract<23:16>(v3298)
  t264 = extract<15:8>(v3298)
  t265 = extract<63:56>(v3580)
  t266 = extract<55:48>(v3580)
  t267 = extract<47:40>(v3580)
  t268 = extract<39:32>(v3580)
  t269 = extract<31:24>(v3580)
  t270 = extract<23:16>(v3580)
  t271 = extract<15:8>(v3580)
  t272 = extract<63:56>(v3648)
  t273 = extract<55:48>(v3648)
  t274 = extract<47:40>(v3648)
  t275 = extract<39:32>(v3648)
  t276 = extract<31:24>(v3648)
  t277 = extract<23:16>(v3648)
  t278 = extract<15:8>(v3648)
  t279 = extract<63:56>(v3667)
  t280 = extract<55:48>(v3667)
  t281 = extract<47:40>(v3667)
  t282 = extract<39:32>(v3667)
  t283 = extract<31:24>(v3667)
  t284 = extract<23:16>(v3667)
  t285 = extract<15:8>(v3667)
  t286 = (v3760 - v3767)
  t287 = extract<63:56>(v3839)
  t288 = extract<55:48>(v3839)
  t289 = extract<47:40>(v3839)
  t290 = extract<39:32>(v3839)
  t291 = extract<31:24>(v3839)
  t292 = extract<23:16>(v3839)
  t293 = extract<15:8>(v3839)
  t294 = extract<63:56>(v3865)
  t295 = extract<55:48>(v3865)
  t296 = extract<47:40>(v3865)
  t297 = extract<39:32>(v3865)
  t298 = extract<31:24>(v3865)
  t299 = extract<23:16>(v3865)
  t300 = extract<15:8>(v3865)
  t301 = extract<63:56>(v3878)
  t302 = extract<55:48>(v3878)
  t303 = extract<47:40>(v3878)
  t304 = extract<39:32>(v3878)
  t305 = extract<31:24>(v3878)
  t306 = extract<23:16>(v3878)
  t307 = extract<15:8>(v3878)
  t308 = extract<63:56>(v3904)
  t309 = extract<55:48>(v3904)
  t310 = extract<47:40>(v3904)
  t311 = extract<39:32>(v3904)
  t312 = extract<31:24>(v3904)
  t313 = extract<23:16>(v3904)
  t314 = extract<15:8>(v3904)
  t315 = (extract<31:0>(v3784) & extract<31:0>(v3709))
  t316 = extract<63:56>(v3922)
  t317 = extract<55:48>(v3922)
  t318 = extract<47:40>(v3922)
  t319 = extract<39:32>(v3922)
  t320 = extract<31:24>(v3921)
  t321 = extract<23:16>(v3921)
  t322 = extract<15:8>(v3921)
  t323 = extract<63:56>(v4283)
  t324 = extract<55:48>(v4283)
  t325 = extract<47:40>(v4283)
  t326 = extract<39:32>(v4283)
  t327 = extract<31:24>(v4283)
  t328 = extract<23:16>(v4283)
  t329 = extract<15:8>(v4283)
  t330 = extract<63:56>(v4564)
  t331 = extract<55:48>(v4564)
  t332 = extract<47:40>(v4564)
  t333 = extract<39:32>(v4564)
  t334 = extract<31:24>(v4564)
  t335 = extract<23:16>(v4564)
  t336 = extract<15:8>(v4564)
  t337 = extract<63:56>(v5489)
  t338 = extract<55:48>(v5489)
  t339 = extract<47:40>(v5489)
  t340 = extract<39:32>(v5489)
  t341 = extract<31:24>(v5489)
  t342 = extract<23:16>(v5489)
  t343 = extract<15:8>(v5489)
  t344 = extract<63:56>(v5620)
  t345 = extract<55:48>(v5620)
  t346 = extract<47:40>(v5620)
  t347 = extract<39:32>(v5620)
  t348 = extract<31:24>(v5620)
  t349 = extract<23:16>(v5620)
  t350 = extract<15:8>(v5620)
  t351 = extract<63:56>(v5660)
  t352 = extract<55:48>(v5660)
  t353 = extract<47:40>(v5660)
  t354 = extract<39:32>(v5660)
  t355 = extract<31:24>(v5660)
  t356 = extract<23:16>(v5660)
  t357 = extract<15:8>(v5660)
  t358 = extract<63:56>(v5977)
  t359 = extract<55:48>(v5977)
  t360 = extract<47:40>(v5977)
  t361 = extract<39:32>(v5977)
  t362 = extract<31:24>(v5977)
  t363 = extract<23:16>(v5977)
  t364 = extract<15:8>(v5977)
  t365 = extract<63:56>(v5998)
  t366 = extract<55:48>(v5998)
  t367 = extract<47:40>(v5998)
  t368 = extract<39:32>(v5998)
  t369 = extract<31:24>(v5998)
  t370 = extract<23:16>(v5998)
  t371 = extract<15:8>(v5998)
  t372 = extract<63:56>(v6874)
  t373 = extract<55:48>(v6874)
  t374 = extract<47:40>(v6874)
  t375 = extract<39:32>(v6874)
  t376 = extract<31:24>(v6874)
  t377 = extract<23:16>(v6874)
  t378 = extract<15:8>(v6874)
  t379 = extract<63:56>(v6887)
  t380 = extract<55:48>(v6887)
  t381 = extract<47:40>(v6887)
  t382 = extract<39:32>(v6887)
  t383 = extract<31:24>(v6887)
  t384 = extract<23:16>(v6887)
  t385 = extract<15:8>(v6887)
  t386 = extract<63:56>(v6900)
  t387 = extract<55:48>(v6900)
  t388 = extract<47:40>(v6900)
  t389 = extract<39:32>(v6900)
  t390 = extract<31:24>(v6900)
  t391 = extract<23:16>(v6900)
  t392 = extract<15:8>(v6900)
  t393 = extract<63:56>(v6591)
  t394 = extract<55:48>(v6591)
  t395 = extract<47:40>(v6591)
  t396 = extract<39:32>(v6591)
  t397 = extract<31:24>(v6591)
  t398 = extract<23:16>(v6591)
  t399 = extract<15:8>(v6591)
  t400 = extract<63:56>(v6839)
  t401 = extract<55:48>(v6839)
  t402 = extract<47:40>(v6839)
  t403 = extract<39:32>(v6839)
  t404 = extract<31:24>(v6839)
  t405 = extract<23:16>(v6839)
  t406 = extract<15:8>(v6839)
  t407 = extract<63:56>(v7039)
  t408 = extract<55:48>(v7039)
  t409 = extract<47:40>(v7039)
  t410 = extract<39:32>(v7039)
  t411 = extract<31:24>(v7039)
  t412 = extract<23:16>(v7039)
  t413 = extract<15:8>(v7039)
  t414 = extract<63:56>(v7070)
  t415 = extract<55:48>(v7070)
  t416 = extract<47:40>(v7070)
  t417 = extract<39:32>(v7070)
  t418 = extract<31:24>(v7070)
  t419 = extract<23:16>(v7070)
  t420 = extract<15:8>(v7070)
  t421 = extract<63:56>(v7420)
  t422 = extract<55:48>(v7420)
  t423 = extract<47:40>(v7420)
  t424 = extract<39:32>(v7420)
  t425 = extract<31:24>(v7420)
  t426 = extract<23:16>(v7420)
  t427 = extract<15:8>(v7420)
  t428 = extract<63:56>(v7449)
  t429 = extract<55:48>(v7449)
  t430 = extract<47:40>(v7449)
  t431 = extract<39:32>(v7449)
  t432 = extract<31:24>(v7449)
  t433 = extract<23:16>(v7449)
  t434 = extract<15:8>(v7449)
  t435 = extract<63:56>(v7688)
  t436 = extract<55:48>(v7688)
  t437 = extract<47:40>(v7688)
  t438 = extract<39:32>(v7688)
  t439 = extract<31:24>(v7688)
  t440 = extract<23:16>(v7688)
  t441 = extract<15:8>(v7688)
  t442 = extract<63:56>(v7692)
  t443 = extract<55:48>(v7692)
  t444 = extract<47:40>(v7692)
  t445 = extract<39:32>(v7692)
  t446 = extract<31:24>(v7692)
  t447 = extract<23:16>(v7692)
  t448 = extract<15:8>(v7692)
  t449 = extract<63:56>(v7712)
  t450 = extract<55:48>(v7712)
  t451 = extract<47:40>(v7712)
  t452 = extract<39:32>(v7712)
  t453 = extract<31:24>(v7712)
  t454 = extract<23:16>(v7712)
  t455 = extract<15:8>(v7712)
  t456 = extract<63:56>(v7702)
  t457 = extract<55:48>(v7702)
  t458 = extract<47:40>(v7702)
  t459 = extract<39:32>(v7702)
  t460 = extract<31:24>(v7702)
  t461 = extract<23:16>(v7702)
  t462 = extract<15:8>(v7702)
  t463 = extract<63:56>(v7708)
  t464 = extract<55:48>(v7708)
  t465 = extract<47:40>(v7708)
  t466 = extract<39:32>(v7708)
  t467 = extract<31:24>(v7708)
  t468 = extract<23:16>(v7708)
  t469 = extract<15:8>(v7708)
  t470 = extract<63:56>(v7666)
  t471 = extract<55:48>(v7666)
  t472 = extract<47:40>(v7666)
  t473 = extract<39:32>(v7666)
  t474 = extract<31:24>(v7666)
  t475 = extract<23:16>(v7666)
  t476 = extract<15:8>(v7666)
  t477 = extract<63:56>(v7722)
  t478 = extract<55:48>(v7722)
  t479 = extract<47:40>(v7722)
  t480 = extract<39:32>(v7722)
  t481 = extract<31:24>(v7722)
  t482 = extract<23:16>(v7722)
  t483 = extract<15:8>(v7722)
  t484 = extract<63:56>(v7700)
  t485 = extract<55:48>(v7700)
  t486 = extract<47:40>(v7700)
  t487 = extract<39:32>(v7700)
  t488 = extract<31:24>(v7700)
  t489 = extract<23:16>(v7700)
  t490 = extract<15:8>(v7700)
  t491 = (v8000 - v7973)
  t492 = extract<63:56>(v7973)
  t493 = extract<55:48>(v7973)
  t494 = extract<47:40>(v7973)
  t495 = extract<39:32>(v7973)
  t496 = extract<31:24>(v7973)
  t497 = extract<23:16>(v7973)
  t498 = extract<15:8>(v7973)
  t499 = (v7946 - v7992)
  t500 = extract<7:0>(v8067)
  t501 = (0x2 * extract<7:0>(v8067))
  t502 = (0x3 * extract<7:0>(v8067))
  t503 = (0x4 * extract<7:0>(v8067))
  t504 = (0x5 * extract<7:0>(v8067))
  t505 = (0x6 * extract<7:0>(v8067))
  t506 = (0x7 * extract<7:0>(v8067))
  t507 = (0x8 * extract<7:0>(v8067))
  t508 = (0x9 * extract<7:0>(v8067))
  t509 = (0xa * extract<7:0>(v8067))
  t510 = (0xb * extract<7:0>(v8067))
  t511 = (0xc * extract<7:0>(v8067))
  t512 = (0xd * extract<7:0>(v8067))
  t513 = (0xe * extract<7:0>(v8067))
  t514 = (0xf * extract<7:0>(v8067))
  t515 = (0x10 * extract<7:0>(v8067))
  t516 = (0x11 * extract<7:0>(v8067))
  t517 = (0x12 * extract<7:0>(v8067))
  t518 = (0x13 * extract<7:0>(v8067))
  t519 = (0x14 * extract<7:0>(v8067))
  t520 = (0x15 * extract<7:0>(v8067))
  t521 = (0x16 * extract<7:0>(v8067))
  t522 = (0x17 * extract<7:0>(v8067))
  t523 = (0x18 * extract<7:0>(v8067))
  t524 = (0x19 * extract<7:0>(v8067))
  t525 = (0x1a * extract<7:0>(v8067))
  t526 = (0x1b * extract<7:0>(v8067))
  t527 = (0x1c * extract<7:0>(v8067))
  t528 = (0x1d * extract<7:0>(v8067))
  t529 = (0x1e * extract<7:0>(v8067))
  t530 = (0x1f * extract<7:0>(v8067))
  t531 = (0x20 * extract<7:0>(v8067))
  t532 = (0x21 * extract<7:0>(v8067))
  t533 = (0x22 * extract<7:0>(v8067))
  t534 = (0x23 * extract<7:0>(v8067))
  t535 = (0x24 * extract<7:0>(v8067))
  t536 = (0x25 * extract<7:0>(v8067))
  t537 = (0x26 * extract<7:0>(v8067))
  t538 = (0x27 * extract<7:0>(v8067))
  t539 = (0x28 * extract<7:0>(v8067))
  t540 = (0x29 * extract<7:0>(v8067))
  t541 = (0x2a * extract<7:0>(v8067))
  t542 = (0x2b * extract<7:0>(v8067))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181472ab8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a086e9: mov rbp, rsp
    rbp = v2770;

    // 0x180a086f3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180a08702: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180a0870a: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180a08735: mov rax, rcx
    rax = v2840;

    // 0x180a0877e: mov r9, r14
    r9 = v2805;

    // 0x180a08781: xor r9, r8
    r9 = v2912;

    // 0x180a08788: mov rcx, r9
    rcx = v2923;

    // 0x180a0878f: mov rsi, r9
    rsi = v2923;

    // 0x180a08796: shr rsi, cl
    rsi = v2938;

    // 0x180a087b7: mov r10, r14
    r10 = v2805;

    // 0x180a087ba: xor r10, r9
    r10 = v2973;

    // 0x180a087c1: mov rcx, r10
    rcx = v2984;

    // 0x180a087c8: mov rdi, r10
    rdi = v2984;

    // 0x180a087dc: mov rbx, r14
    rbx = v2805;

    // 0x180a087df: xor rbx, r11
    rbx = v3013;

    // 0x180a087e6: mov rcx, rbx
    rcx = v3024;

    // 0x180a087ed: mov r8, rbx
    r8 = v3024;

    // 0x180a0880f: mov r10, r14
    r10 = v2805;

    // 0x180a08812: xor r10, r9
    r10 = v3075;

    // 0x180a08819: mov rcx, r10
    rcx = v3086;

    // 0x180a08820: mov r11, r10
    r11 = v3086;

    // 0x180a08831: imul r13, qword ptr [r12 + 0xa0]
    r13 = t1;

    // 0x180a088b2: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180a088c1: mov rax, r13
    rax = v3126;

    // 0x180a088c4: add rax, rdi
    rax = t2;

    // 0x180a088d1: mov r8, rax
    r8 = v3298;

    // 0x180a088d4: xor r8, rdi
    r8 = t3;

    // 0x180a088d7: imul r8, rdi
    r8 = t4;

    // 0x180a088db: mov rcx, r8
    rcx = v3317;

    // 0x180a088de: shr rcx, 0x3c
    rcx = t5;

    // 0x180a088e2: mov r9, r8
    r9 = v3317;

    // 0x180a088e5: shr r9, 0x20
    r9 = t6;

    // 0x180a088e9: shr r9, cl
    r9 = t7;

    // 0x180a088f6: xor r9, r8
    r9 = t8;

    // 0x180a088f9: imul r9, rdi
    r9 = t9;

    // 0x180a088fd: mov rbx, r9
    rbx = v3369;

    // 0x180a0890a: mov r9, rax
    r9 = v3298;

    // 0x180a0890d: xor r9, r8
    r9 = t10;

    // 0x180a08910: imul r9, r8
    r9 = t11;

    // 0x180a08914: mov rcx, r9
    rcx = v3386;

    // 0x180a08917: shr rcx, 0x3c
    rcx = t12;

    // 0x180a0891b: mov rdi, r9
    rdi = v3386;

    // 0x180a0891e: shr rdi, 0x20
    rdi = t13;

    // 0x180a08922: shr rdi, cl
    rdi = t14;

    // 0x180a08925: xor rdi, r9
    rdi = t15;

    // 0x180a08932: mov r11, rax
    r11 = v3298;

    // 0x180a08935: xor r11, r10
    r11 = t16;

    // 0x180a08938: imul r11, r10
    r11 = t17;

    // 0x180a0893c: mov rcx, r11
    rcx = v3433;

    // 0x180a0893f: shr rcx, 0x3c
    rcx = t18;

    // 0x180a08943: mov r9, r11
    r9 = v3433;

    // 0x180a08946: shr r9, 0x20
    r9 = t19;

    // 0x180a0894a: shr r9, cl
    r9 = t20;

    // 0x180a0894d: imul rdi, r8
    rdi = t21;

    // 0x180a08951: xor r9, r11
    r9 = t22;

    // 0x180a08954: imul r9, r10
    r9 = t23;

    // 0x180a08958: xor r9, rdi
    r9 = t24;

    // 0x180a08965: mov r10, rax
    r10 = v3298;

    // 0x180a0896f: xor r10, r8
    r10 = t25;

    // 0x180a08972: imul r10, r8
    r10 = t26;

    // 0x180a08976: mov rcx, r10
    rcx = v3506;

    // 0x180a08979: shr rcx, 0x3c
    rcx = t27;

    // 0x180a0897d: mov r11, r10
    r11 = v3506;

    // 0x180a08980: shr r11, 0x20
    r11 = t28;

    // 0x180a08984: shr r11, cl
    r11 = t29;

    // 0x180a08991: xor rcx, r9
    rcx = t30;

    // 0x180a08994: xor r11, r10
    r11 = t31;

    // 0x180a08997: imul r11, r8
    r11 = t32;

    // 0x180a0899b: xor r11, rdi
    r11 = t33;

    // 0x180a089a8: xor r9, r11
    r9 = t34;

    // 0x180a089b1: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x180a089b6: mov r11, r8
    r11 = v3573;

    // 0x180a089b9: mov r15, r8
    r15 = v3573;

    // 0x180a089e4: sub r8, r10
    r8 = t35;

    // 0x180a089e7: add r8, qword ptr [r12 + 8]
    r8 = t36;

    // 0x180a089f0: xor rbx, rdi
    rbx = t37;

    // 0x180a08a04: add r8, rbx
    r8 = t38;

    // 0x180a08a09: or r9, rcx
    r9 = t39;

    // 0x180a08a0c: sete bl
    rbx = t40;

    // 0x180a08a19: xor rax, r9
    rax = t41;

    // 0x180a08a1c: imul rax, r9
    rax = t42;

    // 0x180a08a20: mov rcx, rax
    rcx = v3720;

    // 0x180a08a23: shr rcx, 0x3c
    rcx = t43;

    // 0x180a08a27: mov r11, rax
    r11 = v3720;

    // 0x180a08a2a: shr r11, 0x20
    r11 = t44;

    // 0x180a08a2e: shr r11, cl
    r11 = t45;

    // 0x180a08a31: xor r11, rax
    r11 = t46;

    // 0x180a08a34: imul r11, r9
    r11 = t47;

    // 0x180a08a38: xor r11, rdi
    r11 = t48;

    // 0x180a08a4b: sete r10b
    r10 = t49;

    // 0x180a08a59: mov r9, r14
    r9 = v2805;

    // 0x180a08a5c: xor r9, rdi
    r9 = v3786;

    // 0x180a08a63: mov rcx, r9
    rcx = v3797;

    // 0x180a08a6a: mov r11, r9
    r11 = v3797;

    // 0x180a08a74: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a08a7f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a08a88: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a08a94: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180a08aa0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180a08abe: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a08ad5: and r10d, ebx
    r10 = t50;

    // 0x180a08af0: imul r8, r10
    r8 = t51;

    // 0x180a08af4: mov rcx, r11
    rcx = v3951;

    // 0x180a08af7: sub rcx, r8
    rcx = t52;

    // 0x180a08b04: add rax, rcx
    rax = t53;

    // 0x180a08b15: mov r15, qword ptr [rbp - 0x10]
    r15 = v2807;

    // 0x180a08b32: add rax, r8
    rax = v3969;

    // 0x180a08b3f: mov r8, r14
    r8 = v2805;

    // 0x180a08b42: xor r8, rdi
    r8 = v4040;

    // 0x180a08b49: mov rcx, r8
    rcx = v4051;

    // 0x180a08b50: mov rsi, r8
    rsi = v4051;

    // 0x180a08b64: mov r11, r14
    r11 = v2805;

    // 0x180a08b67: xor r11, r9
    r11 = v4080;

    // 0x180a08b6e: mov rcx, r11
    rcx = v4091;

    // 0x180a08b75: mov rbx, r11
    rbx = v4091;

    // 0x180a08b9d: mov r11, rcx
    r11 = v4151;

    // 0x180a08bb1: mov r8, r14
    r8 = v2805;

    // 0x180a08bb4: xor r8, rdi
    r8 = v4171;

    // 0x180a08bbb: mov rcx, r8
    rcx = v4182;

    // 0x180a08bc2: mov r9, r8
    r9 = v4182;

    // 0x180a08c00: sub r8, rax
    r8 = t54;

    // 0x180a08c03: imul r8, rcx
    r8 = v4271;

    // 0x180a08c07: mov r9, r8
    r9 = v4279;

    // 0x180a08c0a: mov rcx, r11
    rcx = v4158;

    // 0x180a08c1d: mov r8, r14
    r8 = v2805;

    // 0x180a08c27: xor r8, rdi
    r8 = v4296;

    // 0x180a08c2e: mov rcx, r8
    rcx = v4318;

    // 0x180a08c35: mov r11, r8
    r11 = v4318;

    // 0x180a08c64: mov r10, rcx
    r10 = v4399;

    // 0x180a08c71: mov r11, r14
    r11 = v2805;

    // 0x180a08c74: xor r11, r8
    r11 = v4403;

    // 0x180a08c7b: mov rcx, r11
    rcx = v4414;

    // 0x180a08c82: mov rdi, r11
    rdi = v4414;

    // 0x180a08ca0: sub rdi, rax
    rdi = t55;

    // 0x180a08ca3: mov rsi, r9
    rsi = v4283;

    // 0x180a08cad: sub rdi, r9
    rdi = t56;

    // 0x180a08cba: mov r11, r13
    r11 = v3919;

    // 0x180a08cbd: xor r11, r8
    r11 = v4510;

    // 0x180a08cc4: mov rcx, r11
    rcx = v4521;

    // 0x180a08ccb: mov rdx, r11
    rdx = v4521;

    // 0x180a08cd2: shr rdx, cl
    rdx = v4536;

    // 0x180a08cdf: add r9, rdi
    r9 = t57;

    // 0x180a08ce6: lea rcx, [rsi + r9]
    rcx = v4489;

    // 0x180a08cee: add rcx, rax
    rcx = t58;

    // 0x180a08cfb: sub rdi, rcx
    rdi = t59;

    // 0x180a08d0f: mov rbx, r13
    rbx = v3919;

    // 0x180a08d12: mov rsi, r13
    rsi = v3919;

    // 0x180a08d15: xor rbx, r11
    rbx = v4606;

    // 0x180a08d1c: mov rcx, rbx
    rcx = v4619;

    // 0x180a08d23: mov r8, rbx
    r8 = v4619;

    // 0x180a08d41: mov rbx, r13
    rbx = v3919;

    // 0x180a08d44: xor rbx, r11
    rbx = v4666;

    // 0x180a08d4b: mov rcx, rbx
    rcx = v4677;

    // 0x180a08d52: mov r14, rbx
    r14 = v4677;

    // 0x180a08d80: mov r13, qword ptr [rbp - 0x18]
    r13 = v2840;

    // 0x180a08da6: mov r11, rsi
    r11 = v4610;

    // 0x180a08da9: xor r11, r8
    r11 = v4779;

    // 0x180a08db0: mov rcx, r11
    rcx = v4790;

    // 0x180a08db7: mov r14, r11
    r14 = v4790;

    // 0x180a08dec: mov r11, rsi
    r11 = v4610;

    // 0x180a08def: xor r11, r8
    r11 = v4863;

    // 0x180a08df6: mov rcx, r11
    rcx = v4874;

    // 0x180a08dfd: mov r15, r11
    r15 = v4874;

    // 0x180a08e1e: mov rcx, r15
    rcx = v4923;

    // 0x180a08e21: sub rcx, rax
    rcx = t60;

    // 0x180a08e24: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4283;

    // 0x180a08e2b: sub rcx, r13
    rcx = t61;

    // 0x180a08e2e: sub rcx, r9
    rcx = v4953;

    // 0x180a08e31: sub rcx, rdi
    rcx = v4961;

    // 0x180a08e3e: add rdx, rcx
    rdx = t62;

    // 0x180a08e4b: mov r14, rsi
    r14 = v4610;

    // 0x180a08e4e: xor r14, rbx
    r14 = v4987;

    // 0x180a08e55: mov rcx, r14
    rcx = v4998;

    // 0x180a08e5c: mov r11, r14
    r11 = v4998;

    // 0x180a08e77: mov r12, rsi
    r12 = v4610;

    // 0x180a08e7a: xor r12, r15
    r12 = v5027;

    // 0x180a08e81: mov rcx, r12
    rcx = v5049;

    // 0x180a08e88: mov r8, r12
    r8 = v5049;

    // 0x180a08eba: mov r14, rsi
    r14 = v4610;

    // 0x180a08ebd: xor r14, r11
    r14 = v5116;

    // 0x180a08ec4: mov rcx, r14
    rcx = v5127;

    // 0x180a08ecb: mov r15, r14
    r15 = v5127;

    // 0x180a08f07: mov r14, rsi
    r14 = v4610;

    // 0x180a08f0e: xor r14, r11
    r14 = v5214;

    // 0x180a08f15: mov rcx, r14
    rcx = v5236;

    // 0x180a08f1c: mov r15, r14
    r15 = v5236;

    // 0x180a08f44: mov r15, r11
    r15 = v5300;

    // 0x180a08f51: xor rsi, r11
    rsi = v5304;

    // 0x180a08f58: mov rcx, rsi
    rcx = v5313;

    // 0x180a08f5f: mov r12, rsi
    r12 = v5313;

    // 0x180a08f80: mov rcx, r12
    rcx = v5362;

    // 0x180a08f83: sub rcx, rax
    rcx = t63;

    // 0x180a08f86: sub rcx, r13
    rcx = t64;

    // 0x180a08f89: sub rcx, r9
    rcx = v5390;

    // 0x180a08f8c: sub rcx, rdi
    rcx = v5398;

    // 0x180a08f8f: sub rcx, rdx
    rcx = v5406;

    // 0x180a08f9c: add rsi, rcx
    rsi = t65;

    // 0x180a08f9f: add rax, qword ptr [rbp - 0x98]
    rax = t66;

    // 0x180a08fa6: add rax, qword ptr [rbp - 0x28]
    rax = t67;

    // 0x180a08faa: add rax, rdi
    rax = v5440;

    // 0x180a08fad: add rax, rdx
    rax = v5448;

    // 0x180a08fba: add rcx, rax
    rcx = t68;

    // 0x180a08fc5: add rcx, rsi
    rcx = v5466;

    // 0x180a08fd6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2807;

    // 0x180a08fdd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3839;

    // 0x180a08fe1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3904;

    // 0x180a08fe5: sub rdx, rsi
    rdx = t69;

    // 0x180a08ffd: mov rcx, r10
    rcx = v4905;

    // 0x180a09000: or rcx, r15
    rcx = v5344;

    // 0x180a09007: mov rdi, r12
    rdi = v5562;

    // 0x180a0900a: mov r15, qword ptr [rbp - 0x40]
    r15 = v4753;

    // 0x180a0900e: or rdi, r15
    rdi = v5591;

    // 0x180a09011: mov r10, qword ptr [rbp - 0x68]
    r10 = v4445;

    // 0x180a09015: or rdi, r10
    rdi = v5600;

    // 0x180a09018: or rdi, rcx
    rdi = v5571;

    // 0x180a0901f: add rdi, rsi
    rdi = v5521;

    // 0x180a09030: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3608;

    // 0x180a0903c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3648;

    // 0x180a09040: imul rcx, qword ptr [rbp - 0x88]
    rcx = v5658;

    // 0x180a0904c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3625;

    // 0x180a09053: sub r13, rcx
    r13 = t70;

    // 0x180a0905a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3580;

    // 0x180a0905e: imul rdx, rcx
    rdx = t71;

    // 0x180a09062: add rdx, r13
    rdx = t72;

    // 0x180a09065: mov r8, r13
    r8 = v5677;

    // 0x180a0906c: sub r8, rcx
    r8 = t73;

    // 0x180a0906f: add rax, r8
    rax = t74;

    // 0x180a09072: sub rax, r13
    rax = v5715;

    // 0x180a0907f: mov r11, qword ptr [rbp - 0x60]
    r11 = v4610;

    // 0x180a09083: mov rbx, r11
    rbx = v5733;

    // 0x180a09086: xor rbx, r9
    rbx = v5731;

    // 0x180a0908d: mov rcx, rbx
    rcx = v5744;

    // 0x180a09094: mov r14, rbx
    r14 = v5744;

    // 0x180a090a8: add rdi, rax
    rdi = t75;

    // 0x180a090bc: mov r9, r11
    r9 = v5733;

    // 0x180a090bf: xor r9, rax
    r9 = v5794;

    // 0x180a090c6: mov rcx, r9
    rcx = v5805;

    // 0x180a090cd: mov rbx, r9
    rbx = v5805;

    // 0x180a090f2: add rsi, r8
    rsi = t76;

    // 0x180a090f9: sub rsi, r13
    rsi = v5865;

    // 0x180a090fc: sub rsi, rdi
    rsi = v5877;

    // 0x180a09109: add rax, rsi
    rax = t77;

    // 0x180a0910c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5643;

    // 0x180a09110: add rcx, qword ptr [rbp - 0x80]
    rcx = v3580;

    // 0x180a09114: add rcx, qword ptr [rbp - 0x48]
    rcx = t78;

    // 0x180a09118: sub rdx, r13
    rdx = v5693;

    // 0x180a0911b: add rcx, r13
    rcx = v5913;

    // 0x180a0911e: sub rdx, rdi
    rdx = v5921;

    // 0x180a09121: add rcx, rdi
    rcx = v5929;

    // 0x180a09129: sub rdx, rax
    rdx = v5937;

    // 0x180a0912c: add rcx, rax
    rcx = v5945;

    // 0x180a09134: add rcx, rdx
    rcx = v5965;

    // 0x180a0913b: mov rax, qword ptr [rbp - 0x50]
    rax = v3865;

    // 0x180a0913f: sub rax, qword ptr [rbp - 0x90]
    rax = t79;

    // 0x180a0914a: or r12, r10
    r12 = v5600;

    // 0x180a09181: mov r10, r11
    r10 = v5733;

    // 0x180a09193: mov r8, r11
    r8 = v5733;

    // 0x180a09196: mov r15, r11
    r15 = v5733;

    // 0x180a091e9: mov rcx, rax
    rcx = v6240;

    // 0x180a091f9: mov rdx, r9
    rdx = v6261;

    // 0x180a09241: mov rax, r15
    rax = v6114;

    // 0x180a09244: mov rdx, r15
    rdx = v6114;

    // 0x180a09294: mov r9, qword ptr [rbp - 0x90]
    r9 = v3878;

    // 0x180a0929b: lea rax, [r12 + r9]
    rax = v6525;

    // 0x180a0929f: sub rcx, rax
    rcx = t80;

    // 0x180a092a2: add rcx, rsi
    rcx = t81;

    // 0x180a092a5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5998;

    // 0x180a092a9: sub rbx, r12
    rbx = v6545;

    // 0x180a092ac: mov r14, qword ptr [rbp - 0x40]
    r14 = v4753;

    // 0x180a092b4: add rax, rcx
    rax = v6527;

    // 0x180a092b7: sub rbx, rcx
    rbx = v6547;

    // 0x180a092ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5571;

    // 0x180a092c2: add rbx, rax
    rbx = v6561;

    // 0x180a092c5: mov r12, rbx
    r12 = v6583;

    // 0x180a092d2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3298;

    // 0x180a092d9: mov rsi, r8
    rsi = v6595;

    // 0x180a092dc: xor rsi, rax
    rsi = t82;

    // 0x180a092df: imul rsi, rax
    rsi = t83;

    // 0x180a092e3: mov rcx, rsi
    rcx = v6606;

    // 0x180a092e6: shr rcx, 0x3c
    rcx = t84;

    // 0x180a092ea: mov rdi, rsi
    rdi = v6606;

    // 0x180a092ed: shr rdi, 0x20
    rdi = t85;

    // 0x180a092f1: shr rdi, cl
    rdi = t86;

    // 0x180a092f4: xor rdi, rsi
    rdi = t87;

    // 0x180a092f7: imul rdi, rax
    rdi = t88;

    // 0x180a09305: mov rsi, r8
    rsi = v6595;

    // 0x180a09308: xor rsi, rax
    rsi = t89;

    // 0x180a0930b: imul rsi, rax
    rsi = t90;

    // 0x180a0930f: mov rcx, rsi
    rcx = v6657;

    // 0x180a09312: mov r8, rsi
    r8 = v6657;

    // 0x180a09315: shr rcx, 0x3c
    rcx = t91;

    // 0x180a09319: shr rsi, 0x20
    rsi = t92;

    // 0x180a0931d: shr rsi, cl
    rsi = t93;

    // 0x180a09320: xor rsi, r8
    rsi = t94;

    // 0x180a09323: imul rsi, rax
    rsi = t95;

    // 0x180a09327: xor rsi, rdi
    rsi = t96;

    // 0x180a09334: xor rax, rsi
    rax = t97;

    // 0x180a09341: imul rcx, rax
    rcx = t98;

    // 0x180a0934f: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3283;

    // 0x180a09356: imul rsi, rdi
    rsi = t99;

    // 0x180a09364: add rax, rsi
    rax = t100;

    // 0x180a09367: add rax, rcx
    rax = t101;

    // 0x180a09374: imul rcx, rdi
    rcx = t102;

    // 0x180a09382: imul rsi, rdi
    rsi = t103;

    // 0x180a09386: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3922;

    // 0x180a0938d: imul rax, r10
    rax = t104;

    // 0x180a09391: sub rsi, rax
    rsi = t105;

    // 0x180a0939e: add rdi, rsi
    rdi = t106;

    // 0x180a093a1: add rax, rcx
    rax = t107;

    // 0x180a093ae: add rcx, rax
    rcx = t108;

    // 0x180a093b1: mov r8, qword ptr [rbp - 0x88]
    r8 = v4251;

    // 0x180a093b8: mov rax, r8
    rax = v6799;

    // 0x180a093bb: or rax, r14
    rax = v6801;

    // 0x180a093be: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3573;

    // 0x180a093c5: or rax, rbx
    rax = v6803;

    // 0x180a093c8: mov r14, qword ptr [rbp - 0x68]
    r14 = v4445;

    // 0x180a093cc: or rax, r14
    rax = v6812;

    // 0x180a093cf: or rax, rdx
    rax = v6821;

    // 0x180a093d2: imul rdi, rax
    rdi = v6773;

    // 0x180a093d6: add rcx, rdi
    rcx = t109;

    // 0x180a093d9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4381;

    // 0x180a093f6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x180a093fd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5489;

    // 0x180a09404: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5620;

    // 0x180a0940c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5977;

    // 0x180a09422: mov r12, rsi
    r12 = v6872;

    // 0x180a09425: setne cl
    rcx = t110;

    // 0x180a09435: or cl, byte ptr [rbp - 1]
    rcx = t110;

    // 0x180a0943d: or rcx, rdx
    rcx = v6577;

    // 0x180a0944a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2792;

    // 0x180a09459: add rsi, rdi
    rsi = v6987;

    // 0x180a09464: or rax, r10
    rax = t111;

    // 0x180a09471: imul rcx, rax
    rcx = t112;

    // 0x180a0947f: add rsi, rcx
    rsi = t113;

    // 0x180a09482: imul rsi, r9
    rsi = t114;

    // 0x180a09498: imul rcx, rax
    rcx = t115;

    // 0x180a094a6: add rax, rcx
    rax = t116;

    // 0x180a094a9: imul rax, qword ptr [rbp - 0x100]
    rax = t117;

    // 0x180a094b9: mov r9, qword ptr [rbp - 0x128]
    r9 = v3266;

    // 0x180a094c0: or r9, r8
    r9 = v7085;

    // 0x180a094c3: mov r15, r8
    r15 = v6799;

    // 0x180a094cd: or r9, qword ptr [rbp - 0x130]
    r9 = v7096;

    // 0x180a094de: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2805;

    // 0x180a094e5: mov rcx, r8
    rcx = v7112;

    // 0x180a094ec: or r9, r14
    r9 = v7103;

    // 0x180a09505: add rax, rcx
    rax = v7116;

    // 0x180a09525: add r8, rcx
    r8 = v7153;

    // 0x180a09528: add r13, r8
    r13 = v7159;

    // 0x180a0952e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4610;

    // 0x180a09536: add rdx, r8
    rdx = v7173;

    // 0x180a09539: mov r11, qword ptr [rbp - 0x40]
    r11 = v4753;

    // 0x180a09541: add rax, r13
    rax = v7213;

    // 0x180a09544: sub rdx, r13
    rdx = v7203;

    // 0x180a09547: sub rcx, r13
    rcx = v7153;

    // 0x180a0954a: mov r8, qword ptr [rbp - 0x70]
    r8 = v4905;

    // 0x180a09552: add rax, rdx
    rax = v7243;

    // 0x180a09555: sub rcx, rdx
    rcx = v7233;

    // 0x180a09558: mov r9, qword ptr [rbp - 0x78]
    r9 = v5344;

    // 0x180a09560: add rcx, rax
    rcx = v7247;

    // 0x180a09575: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3826;

    // 0x180a0957f: imul rcx, r10
    rcx = t118;

    // 0x180a09583: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3951;

    // 0x180a0958a: sub rdx, rcx
    rdx = t119;

    // 0x180a09597: add rax, rdx
    rax = t120;

    // 0x180a0959e: add rax, rcx
    rax = v7300;

    // 0x180a095a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4923;

    // 0x180a095a8: sub rdx, rax
    rdx = t121;

    // 0x180a095b5: add rcx, rdx
    rcx = t122;

    // 0x180a095bc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5362;

    // 0x180a095c3: sub rdx, rax
    rdx = t123;

    // 0x180a095c6: sub rdx, rcx
    rdx = v7362;

    // 0x180a095c9: mov r8, rdx
    r8 = v7370;

    // 0x180a095d6: add rdx, r8
    rdx = t124;

    // 0x180a095dd: add rax, rsi
    rax = t125;

    // 0x180a095e0: add rax, rcx
    rax = v7394;

    // 0x180a095ed: add rcx, rax
    rcx = t126;

    // 0x180a095f0: add rcx, rdx
    rcx = v7412;

    // 0x180a09608: add rax, qword ptr [rbp - 0x120]
    rax = t127;

    // 0x180a09621: imul rdx, r10
    rdx = t128;

    // 0x180a09625: add rdx, qword ptr [rbp - 0x118]
    rdx = t129;

    // 0x180a09636: imul rax, r10
    rax = t130;

    // 0x180a09644: lea rcx, [rax + rsi]
    rcx = t131;

    // 0x180a0964c: sub rax, rcx
    rax = v7484;

    // 0x180a09659: add rdi, rax
    rdi = t132;

    // 0x180a0965c: imul rdi, r15
    rdi = v7506;

    // 0x180a09660: sub rax, rdi
    rax = t133;

    // 0x180a0966d: add r8, rax
    r8 = t134;

    // 0x180a09674: sub rax, r8
    rax = v7518;

    // 0x180a09681: add r9, rax
    r9 = t135;

    // 0x180a09688: sub rax, r9
    rax = v7540;

    // 0x180a0968b: add rax, rsi
    rax = t136;

    // 0x180a09693: add rcx, rdx
    rcx = v7474;

    // 0x180a09696: add rcx, rdi
    rcx = t137;

    // 0x180a09699: add rcx, r8
    rcx = v7590;

    // 0x180a0969c: add rcx, r9
    rcx = v7598;

    // 0x180a0969f: add rcx, rax
    rcx = v7606;

    // 0x180a096ac: add rax, rcx
    rax = t138;

    // 0x180a096af: add rax, qword ptr [rbp - 0x18]
    rax = t139;

    // 0x180a096ba: pop rbp
    rbp = v2057;

    // 0x1803caa63: mov rsp, r12
    rsp = v6935;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6887;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6900;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6591;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6839;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7039;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7070;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7269;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18021da35: mov r12, rcx
    r12 = v7680;

    // 0x18021da42: mov r9, rcx
    r9 = v7680;

    // 0x18021da45: imul r9, rax
    r9 = t140;

    // 0x18021da49: mov r13, r9
    r13 = v7854;

    // 0x18021da4c: shr r13, 0x20
    r13 = t141;

    // 0x18021da50: mov rcx, r9
    rcx = v7854;

    // 0x18021da53: shr rcx, 0x3c
    rcx = t142;

    // 0x18021da57: shr r13, cl
    r13 = t143;

    // 0x18021da5a: mov rdi, r8
    rdi = v7672;

    // 0x18021da5d: mov rbx, rdx
    rbx = v7682;

    // 0x18021da60: xor r13, r9
    r13 = t144;

    // 0x18021da63: imul r13, rax
    r13 = t145;

    // 0x18021da67: xor r13, r12
    r13 = t146;

    // 0x18021da6a: mov rsi, qword ptr [r8 + 8]
    rsi = 0x0;

    // 0x18021dac3: mov r14, rsi
    r14 = v7905;

    // 0x18021dac6: sub r14, qword ptr [rdi]
    r14 = v7916;

    // 0x18021dad3: imul rax, r13
    rax = t147;

    // 0x18021dae1: xor r8, rax
    r8 = t148;

    // 0x18021dae4: mov rax, r14
    rax = v7918;

    // 0x18021dae9: idiv r8
    rax = t149;
    rdx = t150;

    // 0x18021daf6: imul rdx, r13
    rdx = t151;

    // 0x18021db04: xor rcx, rdx
    rcx = t152;

    // 0x18021db07: mov rbp, rax
    rbp = v7946;

    // 0x18021db0a: shr rbp, cl
    rbp = t153;

    // 0x18021db0d: lea r9, [rax + rcx]
    r9 = t154;

    // 0x18021db1b: imul rcx, r13
    rcx = t155;

    // 0x18021db29: xor rdx, rcx
    rdx = t156;

    // 0x18021db2c: mov rcx, rdx
    rcx = v7983;

    // 0x18021db2f: sub rcx, rbp
    rcx = t157;

    // 0x18021db32: add rbp, rax
    rbp = t158;

    // 0x18021db3d: cmovbe rbp, r9
    rbp = t159;

    // 0x18021db44: cmova rbp, rdx
    rbp = t160;

    // 0x18021db48: imul r8, rbp
    r8 = t161;

    // 0x18021db56: imul rax, r13
    rax = t162;

    // 0x18021db64: xor rcx, r12
    rcx = t163;

    // 0x18021db67: xor rcx, rax
    rcx = t164;

    // 0x18021db74: imul rax, r13
    rax = t165;

    // 0x18021db7f: sub r9, rax
    r9 = t166;

    // 0x18021db82: mov rdx, r8
    rdx = v8039;

    // 0x18021db85: call r9
    rsp = 0x7fff001fef28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t167;
    *(uint8_t*)0x7fff001fee4e = t168;
    *(uint8_t*)0x7fff001fee4d = t169;
    *(uint8_t*)0x7fff001fee4c = t170;
    *(uint8_t*)0x7fff001fee4b = t171;
    *(uint8_t*)0x7fff001fee4a = t172;
    *(uint8_t*)0x7fff001fee49 = t173;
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
    *(uint8_t*)0x7fff001fee7f = t174;
    *(uint8_t*)0x7fff001fee7e = t175;
    *(uint8_t*)0x7fff001fee7d = t176;
    *(uint8_t*)0x7fff001fee7c = t177;
    *(uint8_t*)0x7fff001fee7b = t178;
    *(uint8_t*)0x7fff001fee7a = t179;
    *(uint8_t*)0x7fff001fee79 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001feebf = t188;
    *(uint8_t*)0x7fff001feebe = t189;
    *(uint8_t*)0x7fff001feebd = t190;
    *(uint8_t*)0x7fff001feebc = t191;
    *(uint8_t*)0x7fff001feebb = t192;
    *(uint8_t*)0x7fff001feeba = t193;
    *(uint8_t*)0x7fff001feeb9 = t194;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t195;
    *(uint8_t*)0x7fff001feec6 = t196;
    *(uint8_t*)0x7fff001feec5 = t197;
    *(uint8_t*)0x7fff001feec4 = t198;
    *(uint8_t*)0x7fff001feec3 = t199;
    *(uint8_t*)0x7fff001feec2 = t200;
    *(uint8_t*)0x7fff001feec1 = t201;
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
    *(uint8_t*)0x7fff001feee7 = t202;
    *(uint8_t*)0x7fff001feee6 = t203;
    *(uint8_t*)0x7fff001feee5 = t204;
    *(uint8_t*)0x7fff001feee4 = t205;
    *(uint8_t*)0x7fff001feee3 = t206;
    *(uint8_t*)0x7fff001feee2 = t207;
    *(uint8_t*)0x7fff001feee1 = t208;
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
    *(uint8_t*)0x7fff001feeff = t209;
    *(uint8_t*)0x7fff001feefe = t210;
    *(uint8_t*)0x7fff001feefd = t211;
    *(uint8_t*)0x7fff001feefc = t212;
    *(uint8_t*)0x7fff001feefb = t213;
    *(uint8_t*)0x7fff001feefa = t214;
    *(uint8_t*)0x7fff001feef9 = t215;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t216;
    *(uint8_t*)0x7fff001fef0e = t217;
    *(uint8_t*)0x7fff001fef0d = t218;
    *(uint8_t*)0x7fff001fef0c = t219;
    *(uint8_t*)0x7fff001fef0b = t220;
    *(uint8_t*)0x7fff001fef0a = t221;
    *(uint8_t*)0x7fff001fef09 = t222;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t223;
    *(uint8_t*)0x7fff001fef36 = t224;
    *(uint8_t*)0x7fff001fef35 = t225;
    *(uint8_t*)0x7fff001fef34 = t226;
    *(uint8_t*)0x7fff001fef33 = t227;
    *(uint8_t*)0x7fff001fef32 = t228;
    *(uint8_t*)0x7fff001fef31 = t229;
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
    *(uint8_t*)0x7fff001fef67 = t230;
    *(uint8_t*)0x7fff001fef66 = t231;
    *(uint8_t*)0x7fff001fef65 = t232;
    *(uint8_t*)0x7fff001fef64 = t233;
    *(uint8_t*)0x7fff001fef63 = t234;
    *(uint8_t*)0x7fff001fef62 = t235;
    *(uint8_t*)0x7fff001fef61 = t236;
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
    *(uint8_t*)0x7fff001fef7f = t237;
    *(uint8_t*)0x7fff001fef7e = t238;
    *(uint8_t*)0x7fff001fef7d = t239;
    *(uint8_t*)0x7fff001fef7c = t240;
    *(uint8_t*)0x7fff001fef7b = t241;
    *(uint8_t*)0x7fff001fef7a = t242;
    *(uint8_t*)0x7fff001fef79 = t243;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t244;
    *(uint8_t*)0x7fff001fefbe = t245;
    *(uint8_t*)0x7fff001fefbd = t246;
    *(uint8_t*)0x7fff001fefbc = t247;
    *(uint8_t*)0x7fff001fefbb = t248;
    *(uint8_t*)0x7fff001fefba = t249;
    *(uint8_t*)0x7fff001fefb9 = t250;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cb854: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181472ac9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181472ada: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a086e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a086fb: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x180a0871c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeb71dd7ac065d057;

    // 0x180a0871f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a0872f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeb71dd7ac065d058;

    // 0x180a08738: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x180a08749: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x180a08856: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd68cb6503d3fbe94;

    // 0x180a0885d: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3179;

    // 0x180a0886a: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180a0887c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x28fdaeb5fd74a9b5;

    // 0x180a08883: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3227;

    // 0x180a0889d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92d6ca3b82eb063;

    // 0x180a088a4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3266;

    // 0x180a088ba: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t251;
    *(uint8_t*)0x7fff001fed2e = t252;
    *(uint8_t*)0x7fff001fed2d = t253;
    *(uint8_t*)0x7fff001fed2c = t254;
    *(uint8_t*)0x7fff001fed2b = t255;
    *(uint8_t*)0x7fff001fed2a = t256;
    *(uint8_t*)0x7fff001fed29 = t257;
    *(uint64_t*)0x7fff001fed28 = v3283;

    // 0x180a088f2: mov dword ptr [rbp - 0x58], r10d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180a08968: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t258;
    *(uint8_t*)0x7fff001fed4e = t259;
    *(uint8_t*)0x7fff001fed4d = t260;
    *(uint8_t*)0x7fff001fed4c = t261;
    *(uint8_t*)0x7fff001fed4b = t262;
    *(uint8_t*)0x7fff001fed4a = t263;
    *(uint8_t*)0x7fff001fed49 = t264;
    *(uint64_t*)0x7fff001fed48 = v3298;

    // 0x180a089bc: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3573;

    // 0x180a089c3: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v3580;

    // 0x180a089cb: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3608;

    // 0x180a089dd: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3625;

    // 0x180a089ec: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t272;
    *(uint8_t*)0x7fff001fedee = t273;
    *(uint8_t*)0x7fff001feded = t274;
    *(uint8_t*)0x7fff001fedec = t275;
    *(uint8_t*)0x7fff001fedeb = t276;
    *(uint8_t*)0x7fff001fedea = t277;
    *(uint8_t*)0x7fff001fede9 = t278;
    *(uint64_t*)0x7fff001fede8 = v3648;

    // 0x180a089f3: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t279;
    *(uint8_t*)0x7fff001fed16 = t280;
    *(uint8_t*)0x7fff001fed15 = t281;
    *(uint8_t*)0x7fff001fed14 = t282;
    *(uint8_t*)0x7fff001fed13 = t283;
    *(uint8_t*)0x7fff001fed12 = t284;
    *(uint8_t*)0x7fff001fed11 = t285;
    *(uint64_t*)0x7fff001fed10 = v3667;

    // 0x180a08a48: cmp r11, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x180a08a78: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0xd4;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0x82;
    *(uint8_t*)0x7fff001fed9a = 0x63;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3826;

    // 0x180a08a84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t287;
    *(uint8_t*)0x7fff001fedfe = t288;
    *(uint8_t*)0x7fff001fedfd = t289;
    *(uint8_t*)0x7fff001fedfc = t290;
    *(uint8_t*)0x7fff001fedfb = t291;
    *(uint8_t*)0x7fff001fedfa = t292;
    *(uint8_t*)0x7fff001fedf9 = t293;
    *(uint64_t*)0x7fff001fedf8 = v3839;

    // 0x180a08a8d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3852;

    // 0x180a08a9c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t294;
    *(uint8_t*)0x7fff001fede6 = t295;
    *(uint8_t*)0x7fff001fede5 = t296;
    *(uint8_t*)0x7fff001fede4 = t297;
    *(uint8_t*)0x7fff001fede3 = t298;
    *(uint8_t*)0x7fff001fede2 = t299;
    *(uint8_t*)0x7fff001fede1 = t300;
    *(uint64_t*)0x7fff001fede0 = v3865;

    // 0x180a08aa8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v3878;

    // 0x180a08ab7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3891;

    // 0x180a08ac6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t308;
    *(uint8_t*)0x7fff001fee06 = t309;
    *(uint8_t*)0x7fff001fee05 = t310;
    *(uint8_t*)0x7fff001fee04 = t311;
    *(uint8_t*)0x7fff001fee03 = t312;
    *(uint8_t*)0x7fff001fee02 = t313;
    *(uint8_t*)0x7fff001fee01 = t314;
    *(uint64_t*)0x7fff001fee00 = v3904;

    // 0x180a08ad5: and r10d, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x180a08ad8: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t316;
    *(uint8_t*)0x7fff001fed46 = t317;
    *(uint8_t*)0x7fff001fed45 = t318;
    *(uint8_t*)0x7fff001fed44 = t319;
    *(uint8_t*)0x7fff001fed43 = t320;
    *(uint8_t*)0x7fff001fed42 = t321;
    *(uint8_t*)0x7fff001fed41 = t322;
    *(uint64_t*)0x7fff001fed40 = v3922;

    // 0x180a08ae9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x44;
    *(uint8_t*)0x7fff001fed26 = 0xf0;
    *(uint8_t*)0x7fff001fed25 = 0xb9;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xc3;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v3951;

    // 0x180a08b19: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x87e4825de9ca4f5;

    // 0x180a08b1c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a08b2c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x87e4825de9ca4f6;

    // 0x180a08ba0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x7e;
    *(uint8_t*)0x7fff001fed66 = 0x5c;
    *(uint8_t*)0x7fff001fed65 = 0x17;
    *(uint8_t*)0x7fff001fed64 = 0x6f;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0xb7;
    *(uint8_t*)0x7fff001fed61 = 0x6e;
    *(uint64_t*)0x7fff001fed60 = v4151;

    // 0x180a08be3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4e;
    *(uint8_t*)0x7fff001fed5e = 0xe7;
    *(uint8_t*)0x7fff001fed5d = 0x9b;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0x13;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v4231;

    // 0x180a08bef: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4251;

    // 0x180a08c20: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x180a08c5a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8e;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x26;
    *(uint8_t*)0x7fff001fed6b = 0x98;
    *(uint8_t*)0x7fff001fed6a = 0x62;
    *(uint8_t*)0x7fff001fed69 = 0x85;
    *(uint64_t*)0x7fff001fed68 = v4381;

    // 0x180a08c92: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x180a08ca6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t323;
    *(uint8_t*)0x7fff001fed96 = t324;
    *(uint8_t*)0x7fff001fed95 = t325;
    *(uint8_t*)0x7fff001fed94 = t326;
    *(uint8_t*)0x7fff001fed93 = t327;
    *(uint8_t*)0x7fff001fed92 = t328;
    *(uint8_t*)0x7fff001fed91 = t329;
    *(uint64_t*)0x7fff001fed90 = v4283;

    // 0x180a08cea: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t330;
    *(uint8_t*)0x7fff001fee0e = t331;
    *(uint8_t*)0x7fff001fee0d = t332;
    *(uint8_t*)0x7fff001fee0c = t333;
    *(uint8_t*)0x7fff001fee0b = t334;
    *(uint8_t*)0x7fff001fee0a = t335;
    *(uint8_t*)0x7fff001fee09 = t336;
    *(uint64_t*)0x7fff001fee08 = v4564;

    // 0x180a08d8e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4753;

    // 0x180a08ddb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6b09e5b946d57631;

    // 0x180a08e17: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xbc;
    *(uint8_t*)0x7fff001fed76 = 0x24;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x12;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0x86;
    *(uint64_t*)0x7fff001fed70 = v4923;

    // 0x180a08e70: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180a08eec: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x180a08f0a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4610;

    // 0x180a08f3d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c2d17c8f23901d3;

    // 0x180a08f79: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0xd;
    *(uint8_t*)0x7fff001fed7e = 0x13;
    *(uint8_t*)0x7fff001fed7d = 0x56;
    *(uint8_t*)0x7fff001fed7c = 0xb;
    *(uint8_t*)0x7fff001fed7b = 0xea;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0x6b;
    *(uint64_t*)0x7fff001fed78 = v5362;

    // 0x180a08fc1: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5344;

    // 0x180a08fc8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t337;
    *(uint8_t*)0x7fff001fee1e = t338;
    *(uint8_t*)0x7fff001fee1d = t339;
    *(uint8_t*)0x7fff001fee1c = t340;
    *(uint8_t*)0x7fff001fee1b = t341;
    *(uint8_t*)0x7fff001fee1a = t342;
    *(uint8_t*)0x7fff001fee19 = t343;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x180a08ff5: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5549;

    // 0x180a09003: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5571;

    // 0x180a09022: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v5620;

    // 0x180a09038: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5643;

    // 0x180a09048: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v5660;

    // 0x180a09137: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t358;
    *(uint8_t*)0x7fff001fee16 = t359;
    *(uint8_t*)0x7fff001fee15 = t360;
    *(uint8_t*)0x7fff001fee14 = t361;
    *(uint8_t*)0x7fff001fee13 = t362;
    *(uint8_t*)0x7fff001fee12 = t363;
    *(uint8_t*)0x7fff001fee11 = t364;
    *(uint64_t*)0x7fff001fee10 = v5977;

    // 0x180a09146: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t365;
    *(uint8_t*)0x7fff001fede6 = t366;
    *(uint8_t*)0x7fff001fede5 = t367;
    *(uint8_t*)0x7fff001fede4 = t368;
    *(uint8_t*)0x7fff001fede3 = t369;
    *(uint8_t*)0x7fff001fede2 = t370;
    *(uint8_t*)0x7fff001fede1 = t371;
    *(uint64_t*)0x7fff001fede0 = v5998;

    // 0x180a091a6: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a091ad: cmp esi, eax
    *(bytes<0>*)<sym> = 0x37941455;

    // 0x180a0922a: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x49fdf5e00000000;

    // 0x180a09232: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9a40c0740000000;

    // 0x180a09251: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0925e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09272: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x1c6f15b1;

    // 0x180a09401: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t372;
    *(uint8_t*)0x7fff001fee46 = t373;
    *(uint8_t*)0x7fff001fee45 = t374;
    *(uint8_t*)0x7fff001fee44 = t375;
    *(uint8_t*)0x7fff001fee43 = t376;
    *(uint8_t*)0x7fff001fee42 = t377;
    *(uint8_t*)0x7fff001fee41 = t378;
    *(uint64_t*)0x7fff001fee40 = v6874;

    // 0x180a09408: mov qword ptr [rsi + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t379;
    *(uint8_t*)0x7fff001fee7e = t380;
    *(uint8_t*)0x7fff001fee7d = t381;
    *(uint8_t*)0x7fff001fee7c = t382;
    *(uint8_t*)0x7fff001fee7b = t383;
    *(uint8_t*)0x7fff001fee7a = t384;
    *(uint8_t*)0x7fff001fee79 = t385;
    *(uint64_t*)0x7fff001fee78 = v6887;

    // 0x180a09410: mov qword ptr [rsi + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v6900;

    // 0x180a09414: mov qword ptr [rsi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v6591;

    // 0x180a0941b: mov qword ptr [rsi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t400;
    *(uint8_t*)0x7fff001feefe = t401;
    *(uint8_t*)0x7fff001feefd = t402;
    *(uint8_t*)0x7fff001feefc = t403;
    *(uint8_t*)0x7fff001feefb = t404;
    *(uint8_t*)0x7fff001feefa = t405;
    *(uint8_t*)0x7fff001feef9 = t406;
    *(uint64_t*)0x7fff001feef8 = v6839;

    // 0x180a0945c: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6997;

    // 0x180a09486: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
    *(uint64_t*)0x7fff001fef30 = v7039;

    // 0x180a094b1: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v7070;

    // 0x180a09563: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7269;

    // 0x180a095f3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v7420;

    // 0x180a0960f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t428;
    *(uint8_t*)0x7fff001fefe6 = t429;
    *(uint8_t*)0x7fff001fefe5 = t430;
    *(uint8_t*)0x7fff001fefe4 = t431;
    *(uint8_t*)0x7fff001fefe3 = t432;
    *(uint8_t*)0x7fff001fefe2 = t433;
    *(uint8_t*)0x7fff001fefe1 = t434;
    *(uint64_t*)0x7fff001fefe0 = v7449;

    // 0x1803caa66: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803caa6b;

    // 0x1803caa73: call 0x18021da22
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1803caa78;

    // 0x18021da22: push r15
    *(uint8_t*)0x7fff001feff7 = t435;
    *(uint8_t*)0x7fff001feff6 = t436;
    *(uint8_t*)0x7fff001feff5 = t437;
    *(uint8_t*)0x7fff001feff4 = t438;
    *(uint8_t*)0x7fff001feff3 = t439;
    *(uint8_t*)0x7fff001feff2 = t440;
    *(uint8_t*)0x7fff001feff1 = t441;
    *(uint64_t*)0x7fff001feff0 = v7688;

    // 0x18021da24: push r14
    *(uint8_t*)0x7fff001fefef = t442;
    *(uint8_t*)0x7fff001fefee = t443;
    *(uint8_t*)0x7fff001fefed = t444;
    *(uint8_t*)0x7fff001fefec = t445;
    *(uint8_t*)0x7fff001fefeb = t446;
    *(uint8_t*)0x7fff001fefea = t447;
    *(uint8_t*)0x7fff001fefe9 = t448;
    *(uint64_t*)0x7fff001fefe8 = v7692;

    // 0x18021da26: push r13
    *(uint8_t*)0x7fff001fefe7 = t449;
    *(uint8_t*)0x7fff001fefe6 = t450;
    *(uint8_t*)0x7fff001fefe5 = t451;
    *(uint8_t*)0x7fff001fefe4 = t452;
    *(uint8_t*)0x7fff001fefe3 = t453;
    *(uint8_t*)0x7fff001fefe2 = t454;
    *(uint8_t*)0x7fff001fefe1 = t455;
    *(uint64_t*)0x7fff001fefe0 = v7712;

    // 0x18021da28: push r12
    *(uint8_t*)0x7fff001fefdf = t456;
    *(uint8_t*)0x7fff001fefde = t457;
    *(uint8_t*)0x7fff001fefdd = t458;
    *(uint8_t*)0x7fff001fefdc = t459;
    *(uint8_t*)0x7fff001fefdb = t460;
    *(uint8_t*)0x7fff001fefda = t461;
    *(uint8_t*)0x7fff001fefd9 = t462;
    *(uint64_t*)0x7fff001fefd8 = v7702;

    // 0x18021da2a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t463;
    *(uint8_t*)0x7fff001fefd6 = t464;
    *(uint8_t*)0x7fff001fefd5 = t465;
    *(uint8_t*)0x7fff001fefd4 = t466;
    *(uint8_t*)0x7fff001fefd3 = t467;
    *(uint8_t*)0x7fff001fefd2 = t468;
    *(uint8_t*)0x7fff001fefd1 = t469;
    *(uint64_t*)0x7fff001fefd0 = v7708;

    // 0x18021da2b: push rdi
    *(uint8_t*)0x7fff001fefcf = t470;
    *(uint8_t*)0x7fff001fefce = t471;
    *(uint8_t*)0x7fff001fefcd = t472;
    *(uint8_t*)0x7fff001fefcc = t473;
    *(uint8_t*)0x7fff001fefcb = t474;
    *(uint8_t*)0x7fff001fefca = t475;
    *(uint8_t*)0x7fff001fefc9 = t476;
    *(uint64_t*)0x7fff001fefc8 = v7666;

    // 0x18021da2c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t477;
    *(uint8_t*)0x7fff001fefc6 = t478;
    *(uint8_t*)0x7fff001fefc5 = t479;
    *(uint8_t*)0x7fff001fefc4 = t480;
    *(uint8_t*)0x7fff001fefc3 = t481;
    *(uint8_t*)0x7fff001fefc2 = t482;
    *(uint8_t*)0x7fff001fefc1 = t483;
    *(uint64_t*)0x7fff001fefc0 = v7722;

    // 0x18021da2d: push rbx
    *(uint8_t*)0x7fff001fefbf = t484;
    *(uint8_t*)0x7fff001fefbe = t485;
    *(uint8_t*)0x7fff001fefbd = t486;
    *(uint8_t*)0x7fff001fefbc = t487;
    *(uint8_t*)0x7fff001fefbb = t488;
    *(uint8_t*)0x7fff001fefba = t489;
    *(uint8_t*)0x7fff001fefb9 = t490;
    *(uint64_t*)0x7fff001fefb8 = v7700;

    // 0x18021da6e: cmp rsi, qword ptr [r8 + 0x10]
    *(bytes<0>*)<sym> = v7905;

    // 0x18021dae7: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021db35: cmp rbp, r9
    *(bytes<0>*)<sym> = t491;

    // 0x18021db38: mov qword ptr [rsp + 0x70], r9
    *(uint8_t*)0x7fff001fefa7 = t492;
    *(uint8_t*)0x7fff001fefa6 = t493;
    *(uint8_t*)0x7fff001fefa5 = t494;
    *(uint8_t*)0x7fff001fefa4 = t495;
    *(uint8_t*)0x7fff001fefa3 = t496;
    *(uint8_t*)0x7fff001fefa2 = t497;
    *(uint8_t*)0x7fff001fefa1 = t498;
    *(uint64_t*)0x7fff001fefa0 = v7973;

    // 0x18021db41: cmp rax, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x18021db85: call r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x21;
    *(uint8_t*)0x7fff001fef29 = 0xdb;
    *(uint64_t*)0x7fff001fef28 = 0x18021db88;

    // 0xb7ac83e099550ae3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xb7ac83e099550ae5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xb7ac83e099550ae7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xb7ac83e099550ae9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xb7ac83e099550aeb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xb7ac83e099550aed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xb7ac83e099550aef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xb7ac83e099550af1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xb7ac83e099550af3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xb7ac83e099550af5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xb7ac83e099550af7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xb7ac83e099550af9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xb7ac83e099550afb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xb7ac83e099550afd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xb7ac83e099550aff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xb7ac83e099550b01: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xb7ac83e099550b03: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xb7ac83e099550b05: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xb7ac83e099550b07: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xb7ac83e099550b09: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xb7ac83e099550b0b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0xb7ac83e099550b0d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0xb7ac83e099550b0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0xb7ac83e099550b11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0xb7ac83e099550b13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0xb7ac83e099550b15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0xb7ac83e099550b17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xb7ac83e099550b19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xb7ac83e099550b1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xb7ac83e099550b1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xb7ac83e099550b1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xb7ac83e099550b21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xb7ac83e099550b23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xb7ac83e099550b25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xb7ac83e099550b27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xb7ac83e099550b29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xb7ac83e099550b2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xb7ac83e099550b2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xb7ac83e099550b2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xb7ac83e099550b31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xb7ac83e099550b33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xb7ac83e099550b35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xb7ac83e099550b37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;
```
