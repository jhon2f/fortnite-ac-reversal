# Devirtualized pseudocode — chain driver_1403b0e37

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b0e37` |
| seed | `0x807a5a6e28daa2d9` |
| insns_emulated | `1162` |
| expected_insns | `998` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 1301 |
| stmts after lifting | 2333 |
| constant-only writes before fold | 1376 |
| constant-only writes after fold  | 1376 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 814 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (0x4 + v2794)
    t2 = (v2794 >> 0x28)
    t3 = (v2807 & v2816)
    t4 = zext<?>(v2833)
    t5 = (v2834 << 0x28)
    t6 = (v2842 | v2818)
    t7 = (v2858 - v2849)
    t8 = (v3180 + v2849)
    t9 = (v3211 - v3184)
   t10 = (v3273 - v3260)
   t11 = (v3260 - v3184)
   t12 = (v3184 + v3221)
   t13 = (v3302 - v3221)
   t14 = (v3537 - v3447)
   t15 = (v3558 + v3447)
   t16 = (v3581 - v3573)
   t17 = (v3529 + v3583)
   t18 = (v3601 - v3573)
   t19 = (v3591 - v3624)
   t20 = (v3636 + v3628)
   t21 = (v3624 + v3573)
   t22 = (v5439 ^ v5435)
   t23 = (v5441 * v5435)
   t24 = (v5452 >> 0x3c)
   t25 = (v5461 >> 0x20)
   t26 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t27 = (v5470 ^ v5448)
   t28 = (v5485 * v5435)
   t29 = (v5498 ^ v5496)
   t30 = (v5500 * v5496)
   t31 = (v5511 >> 0x3c)
   t32 = (v5520 >> 0x20)
   t33 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t34 = (v5529 ^ v5507)
   t35 = (v5536 * v5496)
   t36 = (v5492 ^ v5543)
   t37 = (v5554 ^ v5547)
   t38 = (v5565 ^ v5563)
   t39 = (v5567 * v5563)
   t40 = (v5578 >> 0x3c)
   t41 = (v5587 >> 0x20)
   t42 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
   t43 = (v5596 ^ v5574)
   t44 = (v5603 * v5563)
   t45 = (v5610 ^ v5543)
   t46 = (v5623 ^ v5621)
   t47 = (v5627 * v5621)
   t48 = (v5638 >> 0x3c)
   t49 = (v5647 >> 0x20)
   t50 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
   t51 = (v5663 ^ v5614)
   t52 = (v5665 | v5556)
   t53 = (v5656 ^ v5634)
   t54 = (v5679 * v5621)
   t55 = (v5686 ^ v5543)
   t56 = (v5697 ^ v5690)
   t57 = (v5699 | v5672)
   t58 = concat(0x0, ((v5754 == 1) ? 0x1 : 0x0))
   t59 = (v5760 ^ v5758)
   t60 = (v5762 * v5758)
   t61 = (v5773 >> 0x3c)
   t62 = (v5782 >> 0x20)
   t63 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t64 = zext<?>(v5798)
   t65 = (v5791 ^ v5769)
   t66 = (v5817 * v5758)
   t67 = (v5824 ^ v5543)
   t68 = (v5846 - v5477)
   t69 = (v5848 - v5738)
   t70 = (v5864 + v5856)
   t71 = (v5866 * v5799)
   t72 = (v5738 + v5874)
   t73 = (v5880 - v5878)
   t74 = (v5882 - v5477)
   t75 = concat(extract<63:8>(v5799), 0x1)
   t76 = (v5995 - v5874)
   t77 = (v6003 - v6037)
   t78 = (v6049 + v6041)
   t79 = (v6357 + v5878)
   t80 = (v5890 - v6037)
   t81 = (v6365 + v6037)
   t82 = (v6373 - v6322)
   t83 = (v6381 + v6322)
   t84 = (v6405 + v6397)
   t85 = (v6476 | v5799)
   t86 = (v6478 | v3173)
   t87 = (v6468 * v6503)
   t88 = (v6622 - v6525)
   t89 = (v6694 + v6687)
   t90 = (v6775 - v6525)
   t91 = (v6879 + v6872)
   t92 = (v6525 + v6786)
   t93 = (v6887 - v6786)
   t94 = (v6702 - v6786)
   t95 = (v6895 + v6915)
   t96 = (v6905 - v6915)
   t97 = (v6984 - v6986)
   t98 = (v7012 | v7005)
   t99 = (v6988 * v7014)
  t100 = (v7021 + v6986)
  t101 = (v7048 * v7014)
  t102 = (v7083 * v7014)
  t103 = (v7217 * v7014)
  t104 = (v7261 - v7363)
  t105 = (v7416 - v7418)
  t106 = (v7420 * v7014)
  t107 = (v7428 + v7418)
  t108 = (v7446 * v7014)
  t109 = (v7492 * v6503)
  t110 = (v7506 - v7500)
  t111 = (v7530 + v7514)
  t112 = (v7586 * v7604)
  t113 = (v7596 + v7606)
  t114 = (v7629 + v5828)
  t115 = (v7631 * v5799)
  t116 = (v7655 + v7639)
  t117 = (v7720 * v7604)
  t118 = (v7710 - v7728)
  t119 = (v7732 + v7740)
  t120 = (v7732 - v7744)
  t121 = (v7756 + v7748)
  t122 = (v7748 - v7766)
  t123 = (v7770 + v7740)
  t124 = (v7798 + v7728)
  t125 = (v7806 + v7744)
  t126 = (v7814 + v7766)
  t127 = (v7838 + v7830)
  t128 = (v7840 + v6419)
  t129 = (v8034 * v8032)
  t130 = (v8040 >> 0x20)
  t131 = (v8049 >> 0x3c)
  t132 = (v8058 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t133 = (v8060 ^ v8036)
  t134 = (v8075 * v8032)
  t135 = (v8082 ^ v8030)
  t136 = (v8042 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t137 = (v8093 ^ v8036)
  t138 = (v8100 * v8032)
  t139 = (v8107 ^ v8030)
  t140 = (v8118 * v8111)
  t141 = (v8124 ^ v8120)
  t142 = (v8150 * v8086)
  t143 = -(v8152)
  t144 = (v8183 * v8111)
  t145 = (v8189 ^ v8185)
  t146 = (v8198 * v8086)
  t147 = -(v8200)
  t148 = (v8126 + v7940)
  t149 = (v8235 * v8111)
  t150 = (v8241 ^ v8237)
  t151 = concat(extract<63:8>(v8250), 0x0)
  t152 = concat(extract<63:8>(v8250), 0x8)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2794)
  t238 = extract<55:48>(v2794)
  t239 = extract<47:40>(v2794)
  t240 = extract<39:32>(v2794)
  t241 = extract<31:24>(v2794)
  t242 = extract<23:16>(v2794)
  t243 = extract<15:8>(v2794)
  t244 = (v2818 - 0x4)
  t245 = (extract<31:0>(v2809) + zext<?>(v2827))
  t246 = extract<63:56>(v3260)
  t247 = extract<55:48>(v3260)
  t248 = extract<47:40>(v3260)
  t249 = extract<39:32>(v3260)
  t250 = extract<31:24>(v3260)
  t251 = extract<23:16>(v3260)
  t252 = extract<15:8>(v3260)
  t253 = extract<63:56>(v3343)
  t254 = extract<55:48>(v3343)
  t255 = extract<47:40>(v3343)
  t256 = extract<39:32>(v3343)
  t257 = extract<31:24>(v3343)
  t258 = extract<23:16>(v3343)
  t259 = extract<15:8>(v3343)
  t260 = extract<63:56>(v3356)
  t261 = extract<55:48>(v3356)
  t262 = extract<47:40>(v3356)
  t263 = extract<39:32>(v3356)
  t264 = extract<31:24>(v3356)
  t265 = extract<23:16>(v3356)
  t266 = extract<15:8>(v3356)
  t267 = extract<63:56>(v3382)
  t268 = extract<55:48>(v3382)
  t269 = extract<47:40>(v3382)
  t270 = extract<39:32>(v3382)
  t271 = extract<31:24>(v3382)
  t272 = extract<23:16>(v3382)
  t273 = extract<15:8>(v3382)
  t274 = extract<63:56>(v3421)
  t275 = extract<55:48>(v3421)
  t276 = extract<47:40>(v3421)
  t277 = extract<39:32>(v3421)
  t278 = extract<31:24>(v3421)
  t279 = extract<23:16>(v3421)
  t280 = extract<15:8>(v3421)
  t281 = extract<63:56>(v3434)
  t282 = extract<55:48>(v3434)
  t283 = extract<47:40>(v3434)
  t284 = extract<39:32>(v3434)
  t285 = extract<31:24>(v3434)
  t286 = extract<23:16>(v3434)
  t287 = extract<15:8>(v3434)
  t288 = extract<63:56>(v3449)
  t289 = extract<55:48>(v3449)
  t290 = extract<47:40>(v3449)
  t291 = extract<39:32>(v3449)
  t292 = extract<31:24>(v3449)
  t293 = extract<23:16>(v3449)
  t294 = extract<15:8>(v3449)
  t295 = extract<63:56>(v3447)
  t296 = extract<55:48>(v3447)
  t297 = extract<47:40>(v3447)
  t298 = extract<39:32>(v3447)
  t299 = extract<31:24>(v3447)
  t300 = extract<23:16>(v3447)
  t301 = extract<15:8>(v3447)
  t302 = (extract<31:0>(v5756) & 0x1)
  t303 = extract<63:56>(v5799)
  t304 = extract<55:48>(v5799)
  t305 = extract<47:40>(v5799)
  t306 = extract<39:32>(v5799)
  t307 = extract<31:24>(v5798)
  t308 = extract<23:16>(v5798)
  t309 = extract<15:8>(v5798)
  t310 = extract<63:56>(v5828)
  t311 = extract<55:48>(v5828)
  t312 = extract<47:40>(v5828)
  t313 = extract<39:32>(v5828)
  t314 = extract<31:24>(v5828)
  t315 = extract<23:16>(v5828)
  t316 = extract<15:8>(v5828)
  t317 = extract<63:56>(v6419)
  t318 = extract<55:48>(v6419)
  t319 = extract<47:40>(v6419)
  t320 = extract<39:32>(v6419)
  t321 = extract<31:24>(v6419)
  t322 = extract<23:16>(v6419)
  t323 = extract<15:8>(v6419)
  t324 = extract<63:56>(v6478)
  t325 = extract<55:48>(v6478)
  t326 = extract<47:40>(v6478)
  t327 = extract<39:32>(v6478)
  t328 = extract<31:24>(v6478)
  t329 = extract<23:16>(v6478)
  t330 = extract<15:8>(v6478)
  t331 = extract<63:56>(v6503)
  t332 = extract<55:48>(v6503)
  t333 = extract<47:40>(v6503)
  t334 = extract<39:32>(v6503)
  t335 = extract<31:24>(v6503)
  t336 = extract<23:16>(v6503)
  t337 = extract<15:8>(v6503)
  t338 = extract<63:56>(v6960)
  t339 = extract<55:48>(v6960)
  t340 = extract<47:40>(v6960)
  t341 = extract<39:32>(v6960)
  t342 = extract<31:24>(v6960)
  t343 = extract<23:16>(v6960)
  t344 = extract<15:8>(v6960)
  t345 = extract<63:56>(v6950)
  t346 = extract<55:48>(v6950)
  t347 = extract<47:40>(v6950)
  t348 = extract<39:32>(v6950)
  t349 = extract<31:24>(v6950)
  t350 = extract<23:16>(v6950)
  t351 = extract<15:8>(v6950)
  t352 = extract<63:56>(v7025)
  t353 = extract<55:48>(v7025)
  t354 = extract<47:40>(v7025)
  t355 = extract<39:32>(v7025)
  t356 = extract<31:24>(v7025)
  t357 = extract<23:16>(v7025)
  t358 = extract<15:8>(v7025)
  t359 = extract<63:56>(v7060)
  t360 = extract<55:48>(v7060)
  t361 = extract<47:40>(v7060)
  t362 = extract<39:32>(v7060)
  t363 = extract<31:24>(v7060)
  t364 = extract<23:16>(v7060)
  t365 = extract<15:8>(v7060)
  t366 = extract<63:56>(v7095)
  t367 = extract<55:48>(v7095)
  t368 = extract<47:40>(v7095)
  t369 = extract<39:32>(v7095)
  t370 = extract<31:24>(v7095)
  t371 = extract<23:16>(v7095)
  t372 = extract<15:8>(v7095)
  t373 = extract<63:56>(v7229)
  t374 = extract<55:48>(v7229)
  t375 = extract<47:40>(v7229)
  t376 = extract<39:32>(v7229)
  t377 = extract<31:24>(v7229)
  t378 = extract<23:16>(v7229)
  t379 = extract<15:8>(v7229)
  t380 = extract<63:56>(v7397)
  t381 = extract<55:48>(v7397)
  t382 = extract<47:40>(v7397)
  t383 = extract<39:32>(v7397)
  t384 = extract<31:24>(v7397)
  t385 = extract<23:16>(v7397)
  t386 = extract<15:8>(v7397)
  t387 = extract<63:56>(v7458)
  t388 = extract<55:48>(v7458)
  t389 = extract<47:40>(v7458)
  t390 = extract<39:32>(v7458)
  t391 = extract<31:24>(v7458)
  t392 = extract<23:16>(v7458)
  t393 = extract<15:8>(v7458)
  t394 = extract<63:56>(v7440)
  t395 = extract<55:48>(v7440)
  t396 = extract<47:40>(v7440)
  t397 = extract<39:32>(v7440)
  t398 = extract<31:24>(v7440)
  t399 = extract<23:16>(v7440)
  t400 = extract<15:8>(v7440)
  t401 = extract<63:56>(v7534)
  t402 = extract<55:48>(v7534)
  t403 = extract<47:40>(v7534)
  t404 = extract<39:32>(v7534)
  t405 = extract<31:24>(v7534)
  t406 = extract<23:16>(v7534)
  t407 = extract<15:8>(v7534)
  t408 = extract<63:56>(v7610)
  t409 = extract<55:48>(v7610)
  t410 = extract<47:40>(v7610)
  t411 = extract<39:32>(v7610)
  t412 = extract<31:24>(v7610)
  t413 = extract<23:16>(v7610)
  t414 = extract<15:8>(v7610)
  t415 = extract<63:56>(v7663)
  t416 = extract<55:48>(v7663)
  t417 = extract<47:40>(v7663)
  t418 = extract<39:32>(v7663)
  t419 = extract<31:24>(v7663)
  t420 = extract<23:16>(v7663)
  t421 = extract<15:8>(v7663)
  t422 = extract<63:56>(v7920)
  t423 = extract<55:48>(v7920)
  t424 = extract<47:40>(v7920)
  t425 = extract<39:32>(v7920)
  t426 = extract<31:24>(v7920)
  t427 = extract<23:16>(v7920)
  t428 = extract<15:8>(v7920)
  t429 = extract<63:56>(v7896)
  t430 = extract<55:48>(v7896)
  t431 = extract<47:40>(v7896)
  t432 = extract<39:32>(v7896)
  t433 = extract<31:24>(v7896)
  t434 = extract<23:16>(v7896)
  t435 = extract<15:8>(v7896)
  t436 = extract<63:56>(v7904)
  t437 = extract<55:48>(v7904)
  t438 = extract<47:40>(v7904)
  t439 = extract<39:32>(v7904)
  t440 = extract<31:24>(v7904)
  t441 = extract<23:16>(v7904)
  t442 = extract<15:8>(v7904)
  t443 = extract<63:56>(v7936)
  t444 = extract<55:48>(v7936)
  t445 = extract<47:40>(v7936)
  t446 = extract<39:32>(v7936)
  t447 = extract<31:24>(v7936)
  t448 = extract<23:16>(v7936)
  t449 = extract<15:8>(v7936)
  t450 = extract<63:56>(v7934)
  t451 = extract<55:48>(v7934)
  t452 = extract<47:40>(v7934)
  t453 = extract<39:32>(v7934)
  t454 = extract<31:24>(v7934)
  t455 = extract<23:16>(v7934)
  t456 = extract<15:8>(v7934)
  t457 = extract<63:56>(-(v8191))
  t458 = extract<55:48>(-(v8191))
  t459 = extract<47:40>(-(v8191))
  t460 = extract<39:32>(-(v8191))
  t461 = extract<31:24>(-(v8191))
  t462 = extract<23:16>(-(v8191))
  t463 = extract<15:8>(-(v8191))
  t464 = -(v8191)
  t465 = (v8250 - 0x40)
  t466 = (v8250 - 0x320)
  t467 = extract<63:56>(v8231)
  t468 = extract<55:48>(v8231)
  t469 = extract<47:40>(v8231)
  t470 = extract<39:32>(v8231)
  t471 = extract<31:24>(v8231)
  t472 = extract<23:16>(v8231)
  t473 = extract<15:8>(v8231)
  t474 = extract<63:56>(v8250)
  t475 = extract<55:48>(v8250)
  t476 = extract<47:40>(v8250)
  t477 = extract<39:32>(v8250)
  t478 = extract<31:24>(v8250)
  t479 = extract<23:16>(v8250)
  t480 = extract<15:8>(v8250)
  t481 = extract<63:56>(v8258)
  t482 = extract<55:48>(v8258)
  t483 = extract<47:40>(v8258)
  t484 = extract<39:32>(v8258)
  t485 = extract<31:24>(v8258)
  t486 = extract<23:16>(v8258)
  t487 = extract<15:8>(v8258)
  t488 = extract<63:56>(v8279)
  t489 = extract<55:48>(v8279)
  t490 = extract<47:40>(v8279)
  t491 = extract<39:32>(v8279)
  t492 = extract<31:24>(v8279)
  t493 = extract<23:16>(v8279)
  t494 = extract<15:8>(v8279)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415e2504: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e9b9ef: mov rbp, rsp
    rbp = v2770;

    // 0x140e9b9f9: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140e9ba01: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140e9ba10: lea rax, [rdx + 4]
    rax = t1;

    // 0x140e9ba14: shr rdx, 0x28
    rdx = t2;

    // 0x140e9ba22: and rax, rcx
    rax = t3;

    // 0x140e9ba29: adc edx, 0
    rdx = t4;

    // 0x140e9ba2c: shl rdx, 0x28
    rdx = t5;

    // 0x140e9ba30: or rdx, rax
    rdx = t6;

    // 0x140e9ba37: mov rax, rcx
    rax = v2856;

    // 0x140e9ba3a: mov r14, rcx
    r14 = v2856;

    // 0x140e9ba3d: sub rax, rdx
    rax = t7;

    // 0x140e9ba4a: mov rdi, r10
    rdi = v2792;

    // 0x140e9ba4d: xor rdi, rsi
    rdi = v2870;

    // 0x140e9ba54: mov rcx, rdi
    rcx = v2881;

    // 0x140e9ba5b: mov r8, rdi
    r8 = v2881;

    // 0x140e9ba68: mov r11, r8
    r11 = v2910;

    // 0x140e9ba75: mov r9, r10
    r9 = v2792;

    // 0x140e9ba78: xor r9, r8
    r9 = v2919;

    // 0x140e9ba7f: mov rcx, r9
    rcx = v2930;

    // 0x140e9ba86: mov rdi, r9
    rdi = v2930;

    // 0x140e9baa8: mov r8, r10
    r8 = v2792;

    // 0x140e9baab: xor r8, rsi
    r8 = v2981;

    // 0x140e9bab2: mov rcx, r8
    rcx = v2992;

    // 0x140e9bab9: mov r9, r8
    r9 = v2992;

    // 0x140e9bada: mov rbx, r11
    rbx = v2959;

    // 0x140e9baf0: or rdi, rcx
    rdi = v3023;

    // 0x140e9bb01: mov r8, r10
    r8 = v2792;

    // 0x140e9bb04: mov r11, r10
    r11 = v2792;

    // 0x140e9bb0e: xor r8, rdi
    r8 = v3086;

    // 0x140e9bb15: mov rcx, r8
    rcx = v3110;

    // 0x140e9bb1c: mov r9, r8
    r9 = v3110;

    // 0x140e9bb23: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140e9bb52: imul rax, r13
    rax = v2862;

    // 0x140e9bb56: add rax, rdx
    rax = t8;

    // 0x140e9bb72: sub rcx, rax
    rcx = t9;

    // 0x140e9bb75: imul rcx, rdx
    rcx = v3213;

    // 0x140e9bb79: mov r9, rdx
    r9 = v3209;

    // 0x140e9bba1: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140e9bbb0: mov rdx, r14
    rdx = v2860;

    // 0x140e9bbb3: sub rdx, rsi
    rdx = t10;

    // 0x140e9bbbe: sub rsi, rax
    rsi = t11;

    // 0x140e9bbc1: add rsi, rdx
    rsi = v3294;

    // 0x140e9bbc4: add rax, rcx
    rax = t12;

    // 0x140e9bbc7: sub rsi, rcx
    rsi = t13;

    // 0x140e9bbca: imul rsi, r8
    rsi = v3318;

    // 0x140e9bbce: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140e9bbd9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140e9bbe5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140e9bbfd: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140e9bc0c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140e9bc18: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e9bc24: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140e9bc33: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140e9bc42: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140e9bc4a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140e9bc6d: mov rsi, r14
    rsi = v2860;

    // 0x140e9bc73: mov rcx, r14
    rcx = v3486;

    // 0x140e9bc8e: add rdx, rax
    rdx = v3477;

    // 0x140e9bc91: mov rax, rsi
    rax = v3484;

    // 0x140e9bc9b: sub rax, rdi
    rax = t14;

    // 0x140e9bc9e: imul rax, r13
    rax = v3550;

    // 0x140e9bca6: add rax, rdi
    rax = t15;

    // 0x140e9bca9: mov rcx, rbx
    rcx = v3395;

    // 0x140e9bcac: sub rcx, rax
    rcx = t16;

    // 0x140e9bcaf: add rdx, rcx
    rdx = t17;

    // 0x140e9bcb9: mov rcx, rbx
    rcx = v3599;

    // 0x140e9bcbc: sub rcx, rax
    rcx = t18;

    // 0x140e9bcbf: mov rsi, r9
    rsi = v3225;

    // 0x140e9bcc6: imul rcx, r9
    rcx = v3603;

    // 0x140e9bcca: sub rdx, rcx
    rdx = t19;

    // 0x140e9bcd7: add rdi, rdx
    rdi = t20;

    // 0x140e9bcda: add rcx, rax
    rcx = t21;

    // 0x140e9bce1: imul rdi, r8
    rdi = v3638;

    // 0x140e9bcf0: mov rcx, rax
    rcx = v3669;

    // 0x140e9bd13: or rcx, rax
    rcx = v3701;

    // 0x140e9bd1a: mov rax, rdx
    rax = v3738;

    // 0x140e9bd27: add rax, rcx
    rax = v3750;

    // 0x140e9bd3e: mov rcx, r14
    rcx = v3486;

    // 0x140e9bd55: imul rax, r8
    rax = v3762;

    // 0x140e9bd69: mov r10, rdx
    r10 = v3738;

    // 0x140e9bd6c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3408;

    // 0x140e9bd84: imul rax, r13
    rax = v3858;

    // 0x140e9bd95: imul r9, rsi
    r9 = v3891;

    // 0x140e9bdaa: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3462;

    // 0x140e9bdea: mov r8, rdx
    r8 = v4030;

    // 0x140e9bded: mov rax, rdx
    rax = v4030;

    // 0x140e9bdf0: xor r8, rsi
    r8 = v4037;

    // 0x140e9bdf7: mov rcx, r8
    rcx = v4050;

    // 0x140e9bdfe: mov r13, r8
    r13 = v4050;

    // 0x140e9be15: mov r12, rdx
    r12 = v4030;

    // 0x140e9be18: xor r12, r8
    r12 = v4086;

    // 0x140e9be1f: mov rcx, r12
    rcx = v4097;

    // 0x140e9be26: mov rdx, r12
    rdx = v4097;

    // 0x140e9be3e: mov r8, rdx
    r8 = v4137;

    // 0x140e9be4b: mov rdx, rax
    rdx = v4041;

    // 0x140e9be52: xor rax, r11
    rax = v4150;

    // 0x140e9be59: mov rcx, rax
    rcx = v4172;

    // 0x140e9be60: mov r12, rax
    r12 = v4172;

    // 0x140e9be81: mov r11, r8
    r11 = v4148;

    // 0x140e9be9f: xor rdx, r8
    rdx = v4250;

    // 0x140e9bea6: mov rcx, rdx
    rcx = v4259;

    // 0x140e9bead: mov r13, rdx
    r13 = v4259;

    // 0x140e9beda: or rax, rsi
    rax = v4203;

    // 0x140e9bee5: mov r8, qword ptr [rbp - 0x78]
    r8 = v3408;

    // 0x140e9bef0: mov rax, r15
    rax = v3903;

    // 0x140e9bf16: mov rax, qword ptr [rbp - 0x38]
    rax = v3802;

    // 0x140e9bf1e: add rdx, rax
    rdx = v4389;

    // 0x140e9bf24: mov r13, qword ptr [rbp - 0x18]
    r13 = v3258;

    // 0x140e9bf28: imul rdx, r13
    rdx = v4425;

    // 0x140e9bf4b: mov r12, qword ptr [rbp - 0x90]
    r12 = v3132;

    // 0x140e9bf55: mov rdx, r14
    rdx = v3486;

    // 0x140e9bf7d: mov rdx, r11
    rdx = v4511;

    // 0x140e9bf8a: add rdx, rsi
    rdx = v4527;

    // 0x140e9bf8d: imul rdx, r13
    rdx = v4535;

    // 0x140e9bfcf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3173;

    // 0x140e9bfd3: mov rdx, rdi
    rdx = v4612;

    // 0x140e9bfd6: imul rdx, r10
    rdx = v4604;

    // 0x140e9bff7: mov r15, qword ptr [rbp - 0x48]
    r15 = v3225;

    // 0x140e9bffb: imul rbx, r15
    rbx = v4636;

    // 0x140e9c009: add r10, rsi
    r10 = v4682;

    // 0x140e9c015: imul r10, r13
    r10 = v4690;

    // 0x140e9c030: mov r10, rdx
    r10 = v4747;

    // 0x140e9c040: mov rsi, rdi
    rsi = v4612;

    // 0x140e9c043: mov rbx, rdi
    rbx = v4612;

    // 0x140e9c046: imul rsi, r14
    rsi = v4766;

    // 0x140e9c054: mov r9, qword ptr [rbp - 0x10]
    r9 = v3395;

    // 0x140e9c06c: imul rdi, r15
    rdi = v4810;

    // 0x140e9c076: add r14, r11
    r14 = v4844;

    // 0x140e9c082: imul r14, r13
    r14 = v4852;

    // 0x140e9c0bd: imul rdx, r13
    rdx = v4926;

    // 0x140e9c0d5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4457;

    // 0x140e9c0d9: mov rsi, rdi
    rsi = v4977;

    // 0x140e9c0dc: xor rsi, rax
    rsi = v4975;

    // 0x140e9c0e3: mov rcx, rsi
    rcx = v4988;

    // 0x140e9c0ea: mov rdx, rsi
    rdx = v4988;

    // 0x140e9c101: mov r9, rdi
    r9 = v4977;

    // 0x140e9c104: xor r9, r8
    r9 = v5024;

    // 0x140e9c10b: mov rcx, r9
    rcx = v5035;

    // 0x140e9c112: mov rsi, r9
    rsi = v5035;

    // 0x140e9c134: mov r9, rdi
    r9 = v4977;

    // 0x140e9c137: xor r9, r8
    r9 = v5086;

    // 0x140e9c13e: mov rcx, r9
    rcx = v5097;

    // 0x140e9c145: mov r11, r9
    r11 = v5097;

    // 0x140e9c17d: mov r9, rdi
    r9 = v4977;

    // 0x140e9c180: xor r9, rsi
    r9 = v5163;

    // 0x140e9c187: mov rcx, r9
    rcx = v5174;

    // 0x140e9c18e: mov r11, r9
    r11 = v5174;

    // 0x140e9c1c2: mov r9, rdi
    r9 = v4977;

    // 0x140e9c1c5: xor r9, r8
    r9 = v5246;

    // 0x140e9c1cc: mov rcx, r9
    rcx = v5257;

    // 0x140e9c1d3: mov r11, r9
    r11 = v5257;

    // 0x140e9c1fe: mov rsi, rcx
    rsi = v5318;

    // 0x140e9c20f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2792;

    // 0x140e9c216: xor r8, rdx
    r8 = v5338;

    // 0x140e9c21d: mov rcx, r8
    rcx = v5349;

    // 0x140e9c224: mov rdi, r8
    rdi = v5349;

    // 0x140e9c244: mov rcx, rdi
    rcx = v5389;

    // 0x140e9c247: sub rcx, rax
    rcx = v5411;

    // 0x140e9c257: imul r11, rbx
    r11 = v5423;

    // 0x140e9c265: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3356;

    // 0x140e9c26c: mov r9, rsi
    r9 = v5437;

    // 0x140e9c26f: xor r9, rdx
    r9 = t22;

    // 0x140e9c272: imul r9, rdx
    r9 = t23;

    // 0x140e9c276: mov rcx, r9
    rcx = v5448;

    // 0x140e9c279: shr rcx, 0x3c
    rcx = t24;

    // 0x140e9c27d: mov r8, r9
    r8 = v5448;

    // 0x140e9c280: shr r8, 0x20
    r8 = t25;

    // 0x140e9c284: shr r8, cl
    r8 = t26;

    // 0x140e9c287: add r11, rax
    r11 = v5431;

    // 0x140e9c28a: xor r8, r9
    r8 = t27;

    // 0x140e9c28d: imul r8, rdx
    r8 = t28;

    // 0x140e9c29b: mov r9, rsi
    r9 = v5437;

    // 0x140e9c29e: xor r9, rax
    r9 = t29;

    // 0x140e9c2a1: imul r9, rax
    r9 = t30;

    // 0x140e9c2a5: mov rcx, r9
    rcx = v5507;

    // 0x140e9c2a8: shr rcx, 0x3c
    rcx = t31;

    // 0x140e9c2ac: mov rdx, r9
    rdx = v5507;

    // 0x140e9c2af: shr rdx, 0x20
    rdx = t32;

    // 0x140e9c2b3: shr rdx, cl
    rdx = t33;

    // 0x140e9c2b6: xor rdx, r9
    rdx = t34;

    // 0x140e9c2b9: imul rdx, rax
    rdx = t35;

    // 0x140e9c2bd: xor r8, rdx
    r8 = t36;

    // 0x140e9c2ca: xor rax, r8
    rax = t37;

    // 0x140e9c2d7: mov rbx, rsi
    rbx = v5437;

    // 0x140e9c2da: xor rbx, r9
    rbx = t38;

    // 0x140e9c2dd: imul rbx, r9
    rbx = t39;

    // 0x140e9c2e1: mov rcx, rbx
    rcx = v5574;

    // 0x140e9c2e4: shr rcx, 0x3c
    rcx = t40;

    // 0x140e9c2e8: mov r8, rbx
    r8 = v5574;

    // 0x140e9c2eb: shr r8, 0x20
    r8 = t41;

    // 0x140e9c2ef: shr r8, cl
    r8 = t42;

    // 0x140e9c2f2: xor r8, rbx
    r8 = t43;

    // 0x140e9c2f5: imul r8, r9
    r8 = t44;

    // 0x140e9c2f9: xor r8, rdx
    r8 = t45;

    // 0x140e9c306: mov rbx, rsi
    rbx = v5437;

    // 0x140e9c309: mov rdi, rsi
    rdi = v5437;

    // 0x140e9c30c: xor rbx, r9
    rbx = t46;

    // 0x140e9c30f: imul rbx, r9
    rbx = t47;

    // 0x140e9c313: mov rcx, rbx
    rcx = v5634;

    // 0x140e9c316: shr rcx, 0x3c
    rcx = t48;

    // 0x140e9c31a: mov r14, rbx
    r14 = v5634;

    // 0x140e9c31d: shr r14, 0x20
    r14 = t49;

    // 0x140e9c321: shr r14, cl
    r14 = t50;

    // 0x140e9c32e: xor rcx, r8
    rcx = t51;

    // 0x140e9c331: or rcx, rax
    rcx = t52;

    // 0x140e9c334: xor r14, rbx
    r14 = t53;

    // 0x140e9c337: imul r14, r9
    r14 = t54;

    // 0x140e9c33b: xor r14, rdx
    r14 = t55;

    // 0x140e9c348: xor rax, r14
    rax = t56;

    // 0x140e9c365: imul r8, rsi
    r8 = v5717;

    // 0x140e9c36b: or rax, rcx
    rax = t57;

    // 0x140e9c36e: sete sil
    rsi = t58;

    // 0x140e9c37c: mov rbx, rdi
    rbx = v5625;

    // 0x140e9c37f: xor rbx, r9
    rbx = t59;

    // 0x140e9c382: imul rbx, r9
    rbx = t60;

    // 0x140e9c386: mov rcx, rbx
    rcx = v5769;

    // 0x140e9c389: shr rcx, 0x3c
    rcx = t61;

    // 0x140e9c38d: mov rax, rbx
    rax = v5769;

    // 0x140e9c390: shr rax, 0x20
    rax = t62;

    // 0x140e9c394: shr rax, cl
    rax = t63;

    // 0x140e9c397: and esi, r15d
    rsi = t64;

    // 0x140e9c39e: xor rax, rbx
    rax = t65;

    // 0x140e9c3a1: imul rax, r9
    rax = t66;

    // 0x140e9c3a5: xor rax, rdx
    rax = t67;

    // 0x140e9c3ac: mov rcx, rax
    rcx = v5828;

    // 0x140e9c3af: sub rcx, r11
    rcx = t68;

    // 0x140e9c3b2: sub rcx, r8
    rcx = t69;

    // 0x140e9c3bf: add rdx, rcx
    rdx = t70;

    // 0x140e9c3c2: imul rdx, rsi
    rdx = t71;

    // 0x140e9c3c6: lea rbx, [r8 + rdx]
    rbx = t72;

    // 0x140e9c3d4: sub r15, rbx
    r15 = t73;

    // 0x140e9c3d7: sub r15, r11
    r15 = t74;

    // 0x140e9c3da: mov sil, byte ptr [rbp - 1]
    rsi = t75;

    // 0x140e9c3de: and sil, r13b
    rsi = t75;

    // 0x140e9c3eb: mov rax, qword ptr [rbp - 0x58]
    rax = v4041;

    // 0x140e9c3ef: xor rax, r14
    rax = v5907;

    // 0x140e9c3f6: mov rcx, rax
    rcx = v5918;

    // 0x140e9c3fd: mov r9, rax
    r9 = v5918;

    // 0x140e9c40b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4323;

    // 0x140e9c426: sub r9, rdx
    r9 = t76;

    // 0x140e9c42f: mov r10, r12
    r10 = v4472;

    // 0x140e9c439: mov r12, r15
    r12 = v5890;

    // 0x140e9c43c: imul r12, rax
    r12 = v6035;

    // 0x140e9c440: sub r9, r12
    r9 = t77;

    // 0x140e9c44d: add r13, r9
    r13 = t78;

    // 0x140e9c45a: mov rax, qword ptr [rbp - 0x68]
    rax = v3462;

    // 0x140e9c45e: mov rdx, rax
    rdx = v6061;

    // 0x140e9c461: xor rdx, r14
    rdx = v6059;

    // 0x140e9c468: mov rcx, rdx
    rcx = v6072;

    // 0x140e9c46f: mov r9, rdx
    r9 = v6072;

    // 0x140e9c486: mov rdx, rax
    rdx = v6061;

    // 0x140e9c489: mov r8, rax
    r8 = v6061;

    // 0x140e9c48c: xor rdx, rsi
    rdx = v6108;

    // 0x140e9c493: mov rcx, rdx
    rcx = v6121;

    // 0x140e9c49a: mov rax, rdx
    rax = v6121;

    // 0x140e9c4bc: mov rsi, r8
    rsi = v6112;

    // 0x140e9c4bf: mov rdx, r8
    rdx = v6112;

    // 0x140e9c4c2: xor rsi, r14
    rsi = v6172;

    // 0x140e9c4c9: mov rcx, rsi
    rcx = v6185;

    // 0x140e9c4d0: mov r8, rsi
    r8 = v6185;

    // 0x140e9c50b: xor rdx, r9
    rdx = v6257;

    // 0x140e9c512: mov rcx, rdx
    rcx = v6266;

    // 0x140e9c519: mov r8, rdx
    r8 = v6266;

    // 0x140e9c53a: imul r13, rdi
    r13 = v6051;

    // 0x140e9c54b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4726;

    // 0x140e9c56c: add r11, rbx
    r11 = t79;

    // 0x140e9c56f: sub r15, r12
    r15 = t80;

    // 0x140e9c572: add r11, r12
    r11 = t81;

    // 0x140e9c575: sub r15, r13
    r15 = t82;

    // 0x140e9c578: add r11, r13
    r11 = t83;

    // 0x140e9c585: add rax, r11
    rax = t84;

    // 0x140e9c58c: add rax, r15
    rax = v6407;

    // 0x140e9c59c: mov r9, qword ptr [rbp - 0x28]
    r9 = v4457;

    // 0x140e9c5a0: mov rax, r9
    rax = v6455;

    // 0x140e9c5a6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3343;

    // 0x140e9c5ad: sub rcx, rax
    rcx = v6466;

    // 0x140e9c5b0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5725;

    // 0x140e9c5b4: or rdx, qword ptr [rbp - 0x30]
    rdx = t85;

    // 0x140e9c5bc: or rdx, qword ptr [rbp - 0x70]
    rdx = t86;

    // 0x140e9c5c0: or rdx, qword ptr [rbp - 0x38]
    rdx = v6496;

    // 0x140e9c5c8: imul rcx, rdx
    rcx = t87;

    // 0x140e9c5cc: add rcx, rax
    rcx = v6521;

    // 0x140e9c5d5: mov r12, rsi
    r12 = v6337;

    // 0x140e9c5e2: add rax, rax
    rax = v6550;

    // 0x140e9c5ea: lea r11, [rsi + rbx]
    r11 = v6565;

    // 0x140e9c5ee: mov rsi, r11
    rsi = v6567;

    // 0x140e9c5f1: sub r11, rax
    r11 = v6567;

    // 0x140e9c5f4: mov rdx, r12
    rdx = v6535;

    // 0x140e9c607: mov r14, r12
    r14 = v6535;

    // 0x140e9c640: sub r11, rcx
    r11 = t88;

    // 0x140e9c643: add r11, r14
    r11 = t89;

    // 0x140e9c649: add r15, r15
    r15 = v6710;

    // 0x140e9c64c: add rbx, r9
    rbx = v6565;

    // 0x140e9c64f: mov rax, rbx
    rax = v6725;

    // 0x140e9c652: sub rbx, r15
    rbx = v6725;

    // 0x140e9c655: mov rdx, r9
    rdx = v6455;

    // 0x140e9c65f: mov rsi, r9
    rsi = v6455;

    // 0x140e9c66b: mov r14, r11
    r14 = v6702;

    // 0x140e9c66e: mov r10, qword ptr [rbp - 0x60]
    r10 = v6022;

    // 0x140e9c672: imul r14, r10
    r14 = v6782;

    // 0x140e9c676: mov r15, r9
    r15 = v6455;

    // 0x140e9c69b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4956;

    // 0x140e9c6a2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4888;

    // 0x140e9c6b7: sub rbx, rcx
    rbx = t90;

    // 0x140e9c6ba: add rbx, r15
    rbx = t91;

    // 0x140e9c6bd: lea rax, [rcx + r14]
    rax = t92;

    // 0x140e9c6c1: sub rbx, r14
    rbx = t93;

    // 0x140e9c6c4: sub r11, r14
    r11 = t94;

    // 0x140e9c6c7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5951;

    // 0x140e9c6cb: imul rbx, rdx
    rbx = v6897;

    // 0x140e9c6cf: add rax, rbx
    rax = t95;

    // 0x140e9c6d2: sub r11, rbx
    r11 = t96;

    // 0x140e9c6dd: add r11, rax
    r11 = v6919;

    // 0x140e9c6e0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x140e9c6e7: mov rax, qword ptr [rbp - 0x20]
    rax = v6419;

    // 0x140e9c6f2: mov rax, qword ptr [rbp - 0x98]
    rax = v3356;

    // 0x140e9c6f9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3434;

    // 0x140e9c700: sub rax, rcx
    rax = t97;

    // 0x140e9c703: mov r13, r10
    r13 = v6784;

    // 0x140e9c706: or r13, r8
    r13 = v6996;

    // 0x140e9c70c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6503;

    // 0x140e9c710: or r11, r13
    r11 = t98;

    // 0x140e9c713: imul rax, r11
    rax = t99;

    // 0x140e9c717: add rax, rcx
    rax = t100;

    // 0x140e9c71e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3369;

    // 0x140e9c725: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2792;

    // 0x140e9c72c: sub rax, r15
    rax = v7044;

    // 0x140e9c72f: imul rax, r11
    rax = t101;

    // 0x140e9c733: add rax, r15
    rax = v7056;

    // 0x140e9c73a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3382;

    // 0x140e9c741: mov r8, qword ptr [rbp - 0x68]
    r8 = v3462;

    // 0x140e9c745: sub rcx, r8
    rcx = v7079;

    // 0x140e9c748: imul rcx, r11
    rcx = t102;

    // 0x140e9c74c: add rcx, r8
    rcx = v7091;

    // 0x140e9c74f: mov rax, r9
    rax = v6455;

    // 0x140e9c76d: and rbx, r12
    rbx = v7125;

    // 0x140e9c794: or r14, r9
    r14 = v7159;

    // 0x140e9c797: mov rax, qword ptr [rbp - 0xf0]
    rax = v3421;

    // 0x140e9c79e: sub rax, r14
    rax = v7215;

    // 0x140e9c7a1: imul rax, r11
    rax = t103;

    // 0x140e9c7a5: add rax, r14
    rax = v7225;

    // 0x140e9c7b9: mov r14, qword ptr [rbp - 0x90]
    r14 = v3132;

    // 0x140e9c7d0: sub r8, r15
    r8 = v7081;

    // 0x140e9c7d7: mov rax, rbx
    rax = v7261;

    // 0x140e9c7da: sub rax, r15
    rax = v7281;

    // 0x140e9c7dd: sub rax, r8
    rax = v7283;

    // 0x140e9c7e0: mov r12, qword ptr [rbp - 0x40]
    r12 = v5951;

    // 0x140e9c7e4: imul rax, r12
    rax = v7291;

    // 0x140e9c7e8: add rax, r8
    rax = v7301;

    // 0x140e9c7eb: add r15, rax
    r15 = v7305;

    // 0x140e9c7f1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6350;

    // 0x140e9c7f9: add rax, r15
    rax = v7313;

    // 0x140e9c809: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3260;

    // 0x140e9c810: sub rbx, rdx
    rbx = t104;

    // 0x140e9c819: mov r9, r10
    r9 = v6784;

    // 0x140e9c81e: mov r15, rcx
    r15 = v7329;

    // 0x140e9c825: add rax, rdx
    rax = v7363;

    // 0x140e9c82f: mov rax, qword ptr [rbp - 0x118]
    rax = v2794;

    // 0x140e9c836: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3447;

    // 0x140e9c83d: sub rax, rsi
    rax = t105;

    // 0x140e9c840: imul rax, r11
    rax = t106;

    // 0x140e9c844: add rax, rsi
    rax = t107;

    // 0x140e9c847: mov rdx, rax
    rdx = v7432;

    // 0x140e9c84a: mov rax, rsi
    rax = v7418;

    // 0x140e9c84d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3669;

    // 0x140e9c854: sub rax, rsi
    rax = v7442;

    // 0x140e9c857: imul rax, r11
    rax = t108;

    // 0x140e9c85b: add rax, rsi
    rax = v7454;

    // 0x140e9c86c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3449;

    // 0x140e9c873: mov rax, qword ptr [rbp - 0x58]
    rax = v6337;

    // 0x140e9c877: sub rdx, rax
    rdx = v7488;

    // 0x140e9c87a: imul rdx, qword ptr [rbp - 0x18]
    rdx = t109;

    // 0x140e9c87f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3369;

    // 0x140e9c886: sub rcx, rax
    rcx = v7504;

    // 0x140e9c889: add rax, rdx
    rax = v7500;

    // 0x140e9c88c: sub rcx, rdx
    rcx = t110;

    // 0x140e9c88f: imul rcx, r13
    rcx = v7522;

    // 0x140e9c893: add rcx, rax
    rcx = t111;

    // 0x140e9c8aa: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3330;

    // 0x140e9c8b1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5389;

    // 0x140e9c8be: mov rsi, rcx
    rsi = v7566;

    // 0x140e9c8db: mov r8, qword ptr [rbp - 0x10]
    r8 = v6478;

    // 0x140e9c8df: imul rcx, r8
    rcx = t112;

    // 0x140e9c8e3: add rax, rcx
    rax = t113;

    // 0x140e9c8f7: add rax, qword ptr [rbp - 0x48]
    rax = t114;

    // 0x140e9c8fb: imul rax, qword ptr [rbp - 0x30]
    rax = t115;

    // 0x140e9c900: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3408;

    // 0x140e9c914: add rcx, rax
    rcx = t116;

    // 0x140e9c928: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5318;

    // 0x140e9c948: add rdx, rcx
    rdx = v7696;

    // 0x140e9c94b: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7698;

    // 0x140e9c960: imul rsi, r8
    rsi = t117;

    // 0x140e9c964: sub rcx, rsi
    rcx = t118;

    // 0x140e9c971: lea r10, [rcx + r8]
    r10 = t119;

    // 0x140e9c975: imul r10, r9
    r10 = v7742;

    // 0x140e9c979: sub rcx, r10
    rcx = t120;

    // 0x140e9c986: add r11, rcx
    r11 = t121;

    // 0x140e9c989: imul r11, r12
    r11 = v7758;

    // 0x140e9c98d: sub rcx, r11
    rcx = t122;

    // 0x140e9c990: add rcx, r8
    rcx = t123;

    // 0x140e9c997: add rax, rbx
    rax = v7643;

    // 0x140e9c99d: add rax, rsi
    rax = t124;

    // 0x140e9c9a0: add rax, r10
    rax = t125;

    // 0x140e9c9a3: add rax, r11
    rax = t126;

    // 0x140e9c9a6: add rax, rcx
    rax = v7822;

    // 0x140e9c9b3: add rcx, rax
    rcx = t127;

    // 0x140e9c9b6: add rcx, qword ptr [rbp - 0x20]
    rcx = t128;

    // 0x140e9c9ba: mov r12, rdi
    r12 = v6958;

    // 0x140e9c9c4: pop rbp
    rbp = v2057;

    // 0x1403e82be: mov rsp, r12
    rsp = v7856;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7025;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7060;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7095;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7229;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7335;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7397;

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
    rbx = v7458;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7440;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7534;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7884;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7884;

    // 0x1401b0df6: imul r8, rax
    r8 = t129;

    // 0x1401b0dfa: mov r14, r8
    r14 = v8036;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t130;

    // 0x1401b0e01: mov rcx, r8
    rcx = v8036;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t131;

    // 0x1401b0e08: mov r15, r14
    r15 = v8042;

    // 0x1401b0e0b: shr r15, cl
    r15 = t132;

    // 0x1401b0e17: xor r15, r8
    r15 = t133;

    // 0x1401b0e1a: imul r15, rax
    r15 = t134;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t135;

    // 0x1401b0e21: shr r14, cl
    r14 = t136;

    // 0x1401b0e24: xor r14, r8
    r14 = t137;

    // 0x1401b0e27: imul r14, rax
    r14 = t138;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t139;

    // 0x1401b0e38: imul rcx, r14
    rcx = t140;

    // 0x1401b0e46: xor rax, rcx
    rax = t141;

    // 0x1401b0e51: sub r8, rcx
    r8 = v8135;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t142;

    // 0x1401b0e69: neg rcx
    rcx = t143;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t144;

    // 0x1401b0e89: xor r8, rcx
    r8 = t145;

    // 0x1401b0e96: imul rcx, r15
    rcx = t146;

    // 0x1401b0ea1: neg rcx
    rcx = t147;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t148;

    // 0x1401b0eba: imul rcx, r14
    rcx = t149;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t150;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v8243;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v8231;

    // 0x14027c200: mov rax, rcx
    rax = v8258;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t151;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t152;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b0e4e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415e2515: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415e2526: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e9b9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e9ba09: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t237;
    *(uint8_t*)0x7fff001fed1e = t238;
    *(uint8_t*)0x7fff001fed1d = t239;
    *(uint8_t*)0x7fff001fed1c = t240;
    *(uint8_t*)0x7fff001fed1b = t241;
    *(uint8_t*)0x7fff001fed1a = t242;
    *(uint8_t*)0x7fff001fed19 = t243;
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x140e9ba25: cmp rax, 4
    *(bytes<0>*)<sym> = t244;

    // 0x140e9ba29: adc edx, 0
    *(bytes<0>*)<sym> = t245;

    // 0x140e9badd: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x140e9bb07: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140e9bb42: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9bb65: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x69ce9e7bf821655a;

    // 0x140e9bb86: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3050ee706f69f171;

    // 0x140e9bb89: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140e9bb9a: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3050ee706f69f172;

    // 0x140e9bba9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t246;
    *(uint8_t*)0x7fff001fed2e = t247;
    *(uint8_t*)0x7fff001fed2d = t248;
    *(uint8_t*)0x7fff001fed2c = t249;
    *(uint8_t*)0x7fff001fed2b = t250;
    *(uint8_t*)0x7fff001fed2a = t251;
    *(uint8_t*)0x7fff001fed29 = t252;
    *(uint64_t*)0x7fff001fed28 = v3260;

    // 0x140e9bbd2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x89;
    *(uint8_t*)0x7fff001fed86 = 0xc;
    *(uint8_t*)0x7fff001fed85 = 0xd5;
    *(uint8_t*)0x7fff001fed84 = 0x74;
    *(uint8_t*)0x7fff001fed83 = 0xb9;
    *(uint8_t*)0x7fff001fed82 = 0x65;
    *(uint8_t*)0x7fff001fed81 = 0x88;
    *(uint64_t*)0x7fff001fed80 = v3330;

    // 0x140e9bbde: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t253;
    *(uint8_t*)0x7fff001fed66 = t254;
    *(uint8_t*)0x7fff001fed65 = t255;
    *(uint8_t*)0x7fff001fed64 = t256;
    *(uint8_t*)0x7fff001fed63 = t257;
    *(uint8_t*)0x7fff001fed62 = t258;
    *(uint8_t*)0x7fff001fed61 = t259;
    *(uint64_t*)0x7fff001fed60 = v3343;

    // 0x140e9bbea: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t260;
    *(uint8_t*)0x7fff001fed9e = t261;
    *(uint8_t*)0x7fff001fed9d = t262;
    *(uint8_t*)0x7fff001fed9c = t263;
    *(uint8_t*)0x7fff001fed9b = t264;
    *(uint8_t*)0x7fff001fed9a = t265;
    *(uint8_t*)0x7fff001fed99 = t266;
    *(uint64_t*)0x7fff001fed98 = v3356;

    // 0x140e9bbf6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3369;

    // 0x140e9bc05: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t267;
    *(uint8_t*)0x7fff001fed4e = t268;
    *(uint8_t*)0x7fff001fed4d = t269;
    *(uint8_t*)0x7fff001fed4c = t270;
    *(uint8_t*)0x7fff001fed4b = t271;
    *(uint8_t*)0x7fff001fed4a = t272;
    *(uint8_t*)0x7fff001fed49 = t273;
    *(uint64_t*)0x7fff001fed48 = v3382;

    // 0x140e9bc14: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3395;

    // 0x140e9bc20: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3408;

    // 0x140e9bc2c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t274;
    *(uint8_t*)0x7fff001fed46 = t275;
    *(uint8_t*)0x7fff001fed45 = t276;
    *(uint8_t*)0x7fff001fed44 = t277;
    *(uint8_t*)0x7fff001fed43 = t278;
    *(uint8_t*)0x7fff001fed42 = t279;
    *(uint8_t*)0x7fff001fed41 = t280;
    *(uint64_t*)0x7fff001fed40 = v3421;

    // 0x140e9bc3b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t281;
    *(uint8_t*)0x7fff001fed56 = t282;
    *(uint8_t*)0x7fff001fed55 = t283;
    *(uint8_t*)0x7fff001fed54 = t284;
    *(uint8_t*)0x7fff001fed53 = t285;
    *(uint8_t*)0x7fff001fed52 = t286;
    *(uint8_t*)0x7fff001fed51 = t287;
    *(uint64_t*)0x7fff001fed50 = v3434;

    // 0x140e9bc52: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v3449;

    // 0x140e9bc5c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3462;

    // 0x140e9bc86: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3283;

    // 0x140e9bc94: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t295;
    *(uint8_t*)0x7fff001fed36 = t296;
    *(uint8_t*)0x7fff001fed35 = t297;
    *(uint8_t*)0x7fff001fed34 = t298;
    *(uint8_t*)0x7fff001fed33 = t299;
    *(uint8_t*)0x7fff001fed32 = t300;
    *(uint8_t*)0x7fff001fed31 = t301;
    *(uint64_t*)0x7fff001fed30 = v3447;

    // 0x140e9bca2: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x140e9bcc2: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3225;

    // 0x140e9bcdd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x140e9bce9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3669;

    // 0x140e9bd08: cmp rax, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9bd34: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0xf2;
    *(uint8_t*)0x7fff001feda5 = 0xd8;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint8_t*)0x7fff001feda3 = 0x8b;
    *(uint8_t*)0x7fff001feda2 = 0x7f;
    *(uint8_t*)0x7fff001feda1 = 0x52;
    *(uint64_t*)0x7fff001feda0 = v3132;

    // 0x140e9bd51: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3802;

    // 0x140e9bd88: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3860;

    // 0x140e9bda3: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140e9bdc7: cmp r13d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140e9bdd2: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9be4e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4041;

    // 0x140e9be84: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4148;

    // 0x140e9becd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9bed3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4323;

    // 0x140e9bee1: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140e9bf09: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e9bf3d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4457;

    // 0x140e9bfae: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v4566;

    // 0x140e9c01c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4726;

    // 0x140e9c089: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x2d;
    *(uint8_t*)0x7fff001fed7d = 0x20;
    *(uint8_t*)0x7fff001fed7c = 0x91;
    *(uint8_t*)0x7fff001fed7b = 0x2c;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0x4c;
    *(uint64_t*)0x7fff001fed78 = v4888;

    // 0x140e9c0c4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0xd;
    *(uint64_t*)0x7fff001fed70 = v4956;

    // 0x140e9c1f1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x50c67009180d53c1;

    // 0x140e9c201: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5318;

    // 0x140e9c239: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x6d;
    *(uint8_t*)0x7fff001fed6e = 0xd0;
    *(uint8_t*)0x7fff001fed6d = 0x42;
    *(uint8_t*)0x7fff001fed6c = 0x83;
    *(uint8_t*)0x7fff001fed6b = 0xe0;
    *(uint8_t*)0x7fff001fed6a = 0xda;
    *(uint8_t*)0x7fff001fed69 = 0x7e;
    *(uint64_t*)0x7fff001fed68 = v5389;

    // 0x140e9c361: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5725;

    // 0x140e9c397: and esi, r15d
    *(bytes<0>*)<sym> = t302;

    // 0x140e9c39a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t303;
    *(uint8_t*)0x7fff001fee06 = t304;
    *(uint8_t*)0x7fff001fee05 = t305;
    *(uint8_t*)0x7fff001fee04 = t306;
    *(uint8_t*)0x7fff001fee03 = t307;
    *(uint8_t*)0x7fff001fee02 = t308;
    *(uint8_t*)0x7fff001fee01 = t309;
    *(uint64_t*)0x7fff001fee00 = v5799;

    // 0x140e9c3a8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t310;
    *(uint8_t*)0x7fff001fedee = t311;
    *(uint8_t*)0x7fff001feded = t312;
    *(uint8_t*)0x7fff001fedec = t313;
    *(uint8_t*)0x7fff001fedeb = t314;
    *(uint8_t*)0x7fff001fedea = t315;
    *(uint8_t*)0x7fff001fede9 = t316;
    *(uint64_t*)0x7fff001fede8 = v5828;

    // 0x140e9c411: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5951;

    // 0x140e9c435: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6022;

    // 0x140e9c58f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v6419;

    // 0x140e9c5b8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v6478;

    // 0x140e9c5c4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t331;
    *(uint8_t*)0x7fff001fee1e = t332;
    *(uint8_t*)0x7fff001fee1d = t333;
    *(uint8_t*)0x7fff001fee1c = t334;
    *(uint8_t*)0x7fff001fee1b = t335;
    *(uint8_t*)0x7fff001fee1a = t336;
    *(uint8_t*)0x7fff001fee19 = t337;
    *(uint64_t*)0x7fff001fee18 = v6503;

    // 0x140e9c5d8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6337;

    // 0x140e9c620: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9c629: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6590;

    // 0x140e9c680: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9c68a: cmp rax, rsi
    *(bytes<0>*)<sym> = v6768;

    // 0x140e9c6a9: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x1b;
    *(uint8_t*)0x7fff001fedb1 = 0xd;
    *(uint64_t*)0x7fff001fedb0 = v6841;

    // 0x140e9c6d5: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6350;

    // 0x140e9c6eb: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v6960;

    // 0x140e9c6ee: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v6950;

    // 0x140e9c71a: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v7025;

    // 0x140e9c736: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t359;
    *(uint8_t*)0x7fff001fee8e = t360;
    *(uint8_t*)0x7fff001fee8d = t361;
    *(uint8_t*)0x7fff001fee8c = t362;
    *(uint8_t*)0x7fff001fee8b = t363;
    *(uint8_t*)0x7fff001fee8a = t364;
    *(uint8_t*)0x7fff001fee89 = t365;
    *(uint64_t*)0x7fff001fee88 = v7060;

    // 0x140e9c773: cmp rbx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e9c780: cmp rbx, r9
    *(bytes<0>*)<sym> = v7127;

    // 0x140e9c786: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
    *(uint64_t*)0x7fff001feec8 = v7095;

    // 0x140e9c7a8: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v7229;

    // 0x140e9c7fc: mov qword ptr [rdi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7335;

    // 0x140e9c828: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t380;
    *(uint8_t*)0x7fff001fef46 = t381;
    *(uint8_t*)0x7fff001fef45 = t382;
    *(uint8_t*)0x7fff001fef44 = t383;
    *(uint8_t*)0x7fff001fef43 = t384;
    *(uint8_t*)0x7fff001fef42 = t385;
    *(uint8_t*)0x7fff001fef41 = t386;
    *(uint64_t*)0x7fff001fef40 = v7397;

    // 0x140e9c85e: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t387;
    *(uint8_t*)0x7fff001fef96 = t388;
    *(uint8_t*)0x7fff001fef95 = t389;
    *(uint8_t*)0x7fff001fef94 = t390;
    *(uint8_t*)0x7fff001fef93 = t391;
    *(uint8_t*)0x7fff001fef92 = t392;
    *(uint8_t*)0x7fff001fef91 = t393;
    *(uint64_t*)0x7fff001fef90 = v7458;

    // 0x140e9c865: mov qword ptr [rdi + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t394;
    *(uint8_t*)0x7fff001fef9e = t395;
    *(uint8_t*)0x7fff001fef9d = t396;
    *(uint8_t*)0x7fff001fef9c = t397;
    *(uint8_t*)0x7fff001fef9b = t398;
    *(uint8_t*)0x7fff001fef9a = t399;
    *(uint8_t*)0x7fff001fef99 = t400;
    *(uint64_t*)0x7fff001fef98 = v7440;

    // 0x140e9c896: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
    *(uint64_t*)0x7fff001fefb0 = v7534;

    // 0x140e9c8e6: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v7610;

    // 0x140e9c917: mov qword ptr [rdi + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v7663;

    // 0x1403e82c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1403e82c6;

    // 0x1403e82ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x1403e82d2;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t422;
    *(uint8_t*)0x7fff001feff6 = t423;
    *(uint8_t*)0x7fff001feff5 = t424;
    *(uint8_t*)0x7fff001feff4 = t425;
    *(uint8_t*)0x7fff001feff3 = t426;
    *(uint8_t*)0x7fff001feff2 = t427;
    *(uint8_t*)0x7fff001feff1 = t428;
    *(uint64_t*)0x7fff001feff0 = v7920;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t429;
    *(uint8_t*)0x7fff001fefee = t430;
    *(uint8_t*)0x7fff001fefed = t431;
    *(uint8_t*)0x7fff001fefec = t432;
    *(uint8_t*)0x7fff001fefeb = t433;
    *(uint8_t*)0x7fff001fefea = t434;
    *(uint8_t*)0x7fff001fefe9 = t435;
    *(uint64_t*)0x7fff001fefe8 = v7896;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v7904;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v7936;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t450;
    *(uint8_t*)0x7fff001fefd6 = t451;
    *(uint8_t*)0x7fff001fefd5 = t452;
    *(uint8_t*)0x7fff001fefd4 = t453;
    *(uint8_t*)0x7fff001fefd3 = t454;
    *(uint8_t*)0x7fff001fefd2 = t455;
    *(uint8_t*)0x7fff001fefd1 = t456;
    *(uint64_t*)0x7fff001fefd0 = v7934;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v7940;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbbd0f1881aa52770 = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276f = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276e = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276d = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276c = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276b = 0x0;
    *(uint8_t*)0xbbd0f1881aa5276a = 0x0;
    *(uint64_t*)0xbbd0f1881aa52769 = v8142;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xdd86b6c8aef5cc90 = t457;
    *(uint8_t*)0xdd86b6c8aef5cc8f = t458;
    *(uint8_t*)0xdd86b6c8aef5cc8e = t459;
    *(uint8_t*)0xdd86b6c8aef5cc8d = t460;
    *(uint8_t*)0xdd86b6c8aef5cc8c = t461;
    *(uint8_t*)0xdd86b6c8aef5cc8b = t462;
    *(uint8_t*)0xdd86b6c8aef5cc8a = t463;
    *(uint64_t*)0xdd86b6c8aef5cc89 = t464;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t465;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t466;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t467;
    *(uint8_t*)0x7fff001fefa6 = t468;
    *(uint8_t*)0x7fff001fefa5 = t469;
    *(uint8_t*)0x7fff001fefa4 = t470;
    *(uint8_t*)0x7fff001fefa3 = t471;
    *(uint8_t*)0x7fff001fefa2 = t472;
    *(uint8_t*)0x7fff001fefa1 = t473;
    *(uint64_t*)0x7fff001fefa0 = v8231;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v8283;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t474;
    *(uint8_t*)0x7fff001fef8e = t475;
    *(uint8_t*)0x7fff001fef8d = t476;
    *(uint8_t*)0x7fff001fef8c = t477;
    *(uint8_t*)0x7fff001fef8b = t478;
    *(uint8_t*)0x7fff001fef8a = t479;
    *(uint8_t*)0x7fff001fef89 = t480;
    *(uint64_t*)0x7fff001fef88 = v8250;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8285;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t481;
    *(uint8_t*)0x7fff001fef7e = t482;
    *(uint8_t*)0x7fff001fef7d = t483;
    *(uint8_t*)0x7fff001fef7c = t484;
    *(uint8_t*)0x7fff001fef7b = t485;
    *(uint8_t*)0x7fff001fef7a = t486;
    *(uint8_t*)0x7fff001fef79 = t487;
    *(uint64_t*)0x7fff001fef78 = v8258;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t488;
    *(uint8_t*)0x7fff001fef76 = t489;
    *(uint8_t*)0x7fff001fef75 = t490;
    *(uint8_t*)0x7fff001fef74 = t491;
    *(uint8_t*)0x7fff001fef73 = t492;
    *(uint8_t*)0x7fff001fef72 = t493;
    *(uint8_t*)0x7fff001fef71 = t494;
    *(uint64_t*)0x7fff001fef70 = v8279;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8233;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
