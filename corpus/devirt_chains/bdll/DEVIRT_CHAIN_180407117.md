# Devirtualized pseudocode — chain bdll_180407117

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180407117` |
| seed | `0x1323d6ecc193ecc2` |
| insns_emulated | `3643` |
| expected_insns | `909` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed394897c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 6649 |
| stmts after lifting | 2421 |
| constant-only writes before fold | 1422 |
| constant-only writes after fold  | 1422 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed394897e
```

## CSE common sub-expressions

```
    t1 = (v3318 ^ v3316)
    t2 = (v3320 * v3316)
    t3 = (v3331 >> 0x3c)
    t4 = (v3340 >> 0x20)
    t5 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
    t6 = (v3369 ^ v3367)
    t7 = (v3371 * v3367)
    t8 = (v3382 >> 0x3c)
    t9 = (v3391 >> 0x20)
   t10 = (v3393 >> (zext<64>(extract<7:0>(v3384)) & 0x3f))
   t11 = (v3349 ^ v3327)
   t12 = (v3407 * v3316)
   t13 = (v3400 ^ v3378)
   t14 = (v3418 * v3367)
   t15 = (v3414 ^ v3425)
   t16 = (v3438 ^ v3429)
   t17 = (v3462 ^ v3447)
   t18 = (v3464 * v3447)
   t19 = (v3475 >> 0x3c)
   t20 = (v3484 >> 0x20)
   t21 = (v3486 >> (zext<64>(extract<7:0>(v3477)) & 0x3f))
   t22 = (v3493 ^ v3471)
   t23 = (v3500 * v3447)
   t24 = (v3507 ^ v3436)
   t25 = (v3531 ^ v3511)
   t26 = (v3533 | v3440)
   t27 = concat(extract<63:8>(v3440), ((v3554 == 1) ? 0x1 : 0x0))
   t28 = (v3560 ^ v3558)
   t29 = (v3562 * v3558)
   t30 = (v3573 >> 0x3c)
   t31 = (v3582 >> 0x20)
   t32 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t33 = (v3591 ^ v3569)
   t34 = (v3598 * v3558)
   t35 = concat(extract<63:8>(v3440), 0x0)
   t36 = (v3605 ^ v3518)
   t37 = concat(0x0, ((v3631 == 1) ? 0x1 : 0x0))
   t38 = (v4778 ^ v4774)
   t39 = (v4780 * v4774)
   t40 = (v4791 >> 0x3c)
   t41 = (v4800 >> 0x20)
   t42 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t43 = (v4818 ^ v4816)
   t44 = (v4820 * v4816)
   t45 = (v4831 >> 0x3c)
   t46 = (v4840 >> 0x20)
   t47 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
   t48 = (v4809 ^ v4787)
   t49 = (v4856 * v4774)
   t50 = (v4849 ^ v4827)
   t51 = (v4867 * v4816)
   t52 = (v4874 ^ v4863)
   t53 = (v4885 ^ v4878)
   t54 = (v4896 ^ v4894)
   t55 = (v4898 * v4894)
   t56 = (v4909 >> 0x3c)
   t57 = (v4918 >> 0x20)
   t58 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t59 = (v4927 ^ v4905)
   t60 = (v4934 * v4894)
   t61 = (v4941 ^ v4863)
   t62 = (v4952 ^ v4945)
   t63 = (v4963 ^ v4961)
   t64 = (v4967 * v4961)
   t65 = (v4978 >> 0x3c)
   t66 = (v4987 >> 0x20)
   t67 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t68 = (v4954 | v4887)
   t69 = (v4996 ^ v4974)
   t70 = (v5010 * v4961)
   t71 = (v5017 ^ v4863)
   t72 = (v5028 ^ v5021)
   t73 = (v5030 | v5003)
   t74 = concat(0x0, ((v5085 == 1) ? 0x1 : 0x0))
   t75 = (v5098 ^ v5096)
   t76 = (v5100 * v5096)
   t77 = (v5111 >> 0x3c)
   t78 = (v5120 >> 0x20)
   t79 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t80 = (v5129 ^ v5107)
   t81 = (v5136 * v5096)
   t82 = (v5143 ^ v4863)
   t83 = (v5172 + v5164)
   t84 = concat(extract<63:8>(v5107), 0x0)
   t85 = (v5581 - v5579)
   t86 = (v5579 ^ v5616)
   t87 = (v5618 * v5616)
   t88 = (v5629 >> 0x3c)
   t89 = (v5638 >> 0x20)
   t90 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
   t91 = (v5647 ^ v5625)
   t92 = (v5654 * v5616)
   t93 = (v5661 ^ v3436)
   t94 = (v5717 + v5665)
   t95 = (v5811 + v5803)
   t96 = (v5941 - v5939)
   t97 = (v6045 - v6047)
   t98 = (v6057 + v6047)
   t99 = (v6069 * v6061)
  t100 = (v6087 + v5147)
  t101 = (v6204 * v6206)
  t102 = (v6206 - v6212)
  t103 = (v6222 * v6043)
  t104 = (v6224 - v6230)
  t105 = (v6071 - v6246)
  t106 = (v6208 - v6212)
  t107 = (v6226 - v6246)
  t108 = (v6484 * v6212)
  t109 = (v6490 + v6212)
  t110 = (v6490 - v6494)
  t111 = (v6506 + v6498)
  t112 = (v6486 + v6498)
  t113 = (v6528 + v6494)
  t114 = (v6560 + v6552)
  t115 = (v6595 - v6593)
  t116 = (v6663 * v6665)
  t117 = (v6665 + v6671)
  t118 = (v6667 + v6671)
  t119 = (v6681 - v6689)
  t120 = (v6701 - v6689)
  t121 = (v6689 + v4536)
  t122 = (v6739 + v6731)
  t123 = (v6774 - v6772)
  t124 = (v7183 + v7175)
  t125 = (v7610 * v7608)
  t126 = (v7616 >> 0x20)
  t127 = (v7625 >> 0x3c)
  t128 = (v7618 >> (zext<64>(extract<7:0>(v7627)) & 0x3f))
  t129 = (v7634 ^ v7612)
  t130 = (v7645 * v7608)
  t131 = (v7654 ^ v7592)
  t132 = (v7652 * v7658)
  t133 = (v7643 ^ v7592)
  t134 = (v7688 ^ v7684)
  t135 = (v7641 * v7658)
  t136 = (v7600 ^ v7592)
  t137 = (v7706 ^ v7702)
  t138 = (v7598 * v7658)
  t139 = (v7720 ^ v7596)
  t140 = (v7606 * v7658)
  t141 = -(v7731)
  t142 = (v7747 * v7658)
  t143 = -(v7749)
  t144 = (v7765 * v7658)
  t145 = -(v7767)
  t146 = (v7604 * v7658)
  t147 = -(v7783)
  t148 = (v7602 * v7658)
  t149 = (v7803 - v7799)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2247)
  t207 = extract<55:48>(v2247)
  t208 = extract<47:40>(v2247)
  t209 = extract<39:32>(v2247)
  t210 = extract<31:24>(v2247)
  t211 = extract<23:16>(v2247)
  t212 = extract<15:8>(v2247)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v3314)
  t235 = extract<55:48>(v3314)
  t236 = extract<47:40>(v3314)
  t237 = extract<39:32>(v3314)
  t238 = extract<31:24>(v3314)
  t239 = extract<23:16>(v3314)
  t240 = extract<15:8>(v3314)
  t241 = extract<63:56>(v3436)
  t242 = extract<55:48>(v3436)
  t243 = extract<47:40>(v3436)
  t244 = extract<39:32>(v3436)
  t245 = extract<31:24>(v3436)
  t246 = extract<23:16>(v3436)
  t247 = extract<15:8>(v3436)
  t248 = (v3616 - v3623)
  t249 = extract<63:56>(v3773)
  t250 = extract<55:48>(v3773)
  t251 = extract<47:40>(v3773)
  t252 = extract<39:32>(v3773)
  t253 = extract<31:24>(v3773)
  t254 = extract<23:16>(v3773)
  t255 = extract<15:8>(v3773)
  t256 = extract<63:56>(v3786)
  t257 = extract<55:48>(v3786)
  t258 = extract<47:40>(v3786)
  t259 = extract<39:32>(v3786)
  t260 = extract<31:24>(v3786)
  t261 = extract<23:16>(v3786)
  t262 = extract<15:8>(v3786)
  t263 = extract<63:56>(v3812)
  t264 = extract<55:48>(v3812)
  t265 = extract<47:40>(v3812)
  t266 = extract<39:32>(v3812)
  t267 = extract<31:24>(v3812)
  t268 = extract<23:16>(v3812)
  t269 = extract<15:8>(v3812)
  t270 = extract<63:56>(v3825)
  t271 = extract<55:48>(v3825)
  t272 = extract<47:40>(v3825)
  t273 = extract<39:32>(v3825)
  t274 = extract<31:24>(v3825)
  t275 = extract<23:16>(v3825)
  t276 = extract<15:8>(v3825)
  t277 = extract<63:56>(v3838)
  t278 = extract<55:48>(v3838)
  t279 = extract<47:40>(v3838)
  t280 = extract<39:32>(v3838)
  t281 = extract<31:24>(v3838)
  t282 = extract<23:16>(v3838)
  t283 = extract<15:8>(v3838)
  t284 = extract<63:56>(v3851)
  t285 = extract<55:48>(v3851)
  t286 = extract<47:40>(v3851)
  t287 = extract<39:32>(v3851)
  t288 = extract<31:24>(v3851)
  t289 = extract<23:16>(v3851)
  t290 = extract<15:8>(v3851)
  t291 = extract<63:56>(v3877)
  t292 = extract<55:48>(v3877)
  t293 = extract<47:40>(v3877)
  t294 = extract<39:32>(v3877)
  t295 = extract<31:24>(v3877)
  t296 = extract<23:16>(v3877)
  t297 = extract<15:8>(v3877)
  t298 = extract<63:56>(v3890)
  t299 = extract<55:48>(v3890)
  t300 = extract<47:40>(v3890)
  t301 = extract<39:32>(v3890)
  t302 = extract<31:24>(v3890)
  t303 = extract<23:16>(v3890)
  t304 = extract<15:8>(v3890)
  t305 = extract<63:56>(v5597)
  t306 = extract<55:48>(v5597)
  t307 = extract<47:40>(v5597)
  t308 = extract<39:32>(v5597)
  t309 = extract<31:24>(v5597)
  t310 = extract<23:16>(v5597)
  t311 = extract<15:8>(v5597)
  t312 = extract<63:56>(v5746)
  t313 = extract<55:48>(v5746)
  t314 = extract<47:40>(v5746)
  t315 = extract<39:32>(v5746)
  t316 = extract<31:24>(v5746)
  t317 = extract<23:16>(v5746)
  t318 = extract<15:8>(v5746)
  t319 = extract<63:56>(v5955)
  t320 = extract<55:48>(v5955)
  t321 = extract<47:40>(v5955)
  t322 = extract<39:32>(v5955)
  t323 = extract<31:24>(v5955)
  t324 = extract<23:16>(v5955)
  t325 = extract<15:8>(v5955)
  t326 = extract<63:56>(v6003)
  t327 = extract<55:48>(v6003)
  t328 = extract<47:40>(v6003)
  t329 = extract<39:32>(v6003)
  t330 = extract<31:24>(v6003)
  t331 = extract<23:16>(v6003)
  t332 = extract<15:8>(v6003)
  t333 = extract<63:56>(v6332)
  t334 = extract<55:48>(v6332)
  t335 = extract<47:40>(v6332)
  t336 = extract<39:32>(v6332)
  t337 = extract<31:24>(v6332)
  t338 = extract<23:16>(v6332)
  t339 = extract<15:8>(v6332)
  t340 = extract<63:56>(v6450)
  t341 = extract<55:48>(v6450)
  t342 = extract<47:40>(v6450)
  t343 = extract<39:32>(v6450)
  t344 = extract<31:24>(v6450)
  t345 = extract<23:16>(v6450)
  t346 = extract<15:8>(v6450)
  t347 = extract<63:56>(v6574)
  t348 = extract<55:48>(v6574)
  t349 = extract<47:40>(v6574)
  t350 = extract<39:32>(v6574)
  t351 = extract<31:24>(v6574)
  t352 = extract<23:16>(v6574)
  t353 = extract<15:8>(v6574)
  t354 = extract<63:56>(v6609)
  t355 = extract<55:48>(v6609)
  t356 = extract<47:40>(v6609)
  t357 = extract<39:32>(v6609)
  t358 = extract<31:24>(v6609)
  t359 = extract<23:16>(v6609)
  t360 = extract<15:8>(v6609)
  t361 = extract<63:56>(v6753)
  t362 = extract<55:48>(v6753)
  t363 = extract<47:40>(v6753)
  t364 = extract<39:32>(v6753)
  t365 = extract<31:24>(v6753)
  t366 = extract<23:16>(v6753)
  t367 = extract<15:8>(v6753)
  t368 = extract<63:56>(v6788)
  t369 = extract<55:48>(v6788)
  t370 = extract<47:40>(v6788)
  t371 = extract<39:32>(v6788)
  t372 = extract<31:24>(v6788)
  t373 = extract<23:16>(v6788)
  t374 = extract<15:8>(v6788)
  t375 = extract<63:56>(v6952)
  t376 = extract<55:48>(v6952)
  t377 = extract<47:40>(v6952)
  t378 = extract<39:32>(v6952)
  t379 = extract<31:24>(v6952)
  t380 = extract<23:16>(v6952)
  t381 = extract<15:8>(v6952)
  t382 = extract<63:56>(v7432)
  t383 = extract<55:48>(v7432)
  t384 = extract<47:40>(v7432)
  t385 = extract<39:32>(v7432)
  t386 = extract<31:24>(v7432)
  t387 = extract<23:16>(v7432)
  t388 = extract<15:8>(v7432)
  t389 = extract<63:56>(v7436)
  t390 = extract<55:48>(v7436)
  t391 = extract<47:40>(v7436)
  t392 = extract<39:32>(v7436)
  t393 = extract<31:24>(v7436)
  t394 = extract<23:16>(v7436)
  t395 = extract<15:8>(v7436)
  t396 = extract<63:56>(v7456)
  t397 = extract<55:48>(v7456)
  t398 = extract<47:40>(v7456)
  t399 = extract<39:32>(v7456)
  t400 = extract<31:24>(v7456)
  t401 = extract<23:16>(v7456)
  t402 = extract<15:8>(v7456)
  t403 = extract<63:56>(v7452)
  t404 = extract<55:48>(v7452)
  t405 = extract<47:40>(v7452)
  t406 = extract<39:32>(v7452)
  t407 = extract<31:24>(v7452)
  t408 = extract<23:16>(v7452)
  t409 = extract<15:8>(v7452)
  t410 = extract<63:56>(v7410)
  t411 = extract<55:48>(v7410)
  t412 = extract<47:40>(v7410)
  t413 = extract<39:32>(v7410)
  t414 = extract<31:24>(v7410)
  t415 = extract<23:16>(v7410)
  t416 = extract<15:8>(v7410)
  t417 = extract<63:56>(v7466)
  t418 = extract<55:48>(v7466)
  t419 = extract<47:40>(v7466)
  t420 = extract<39:32>(v7466)
  t421 = extract<31:24>(v7466)
  t422 = extract<23:16>(v7466)
  t423 = extract<15:8>(v7466)
  t424 = extract<63:56>(v7444)
  t425 = extract<55:48>(v7444)
  t426 = extract<47:40>(v7444)
  t427 = extract<39:32>(v7444)
  t428 = extract<31:24>(v7444)
  t429 = extract<23:16>(v7444)
  t430 = extract<15:8>(v7444)
  t431 = extract<63:56>(v7594)
  t432 = extract<55:48>(v7594)
  t433 = extract<47:40>(v7594)
  t434 = extract<39:32>(v7594)
  t435 = extract<31:24>(v7594)
  t436 = extract<23:16>(v7594)
  t437 = extract<15:8>(v7594)
  t438 = extract<7:0>(v7805)
  t439 = (0x2 * extract<7:0>(v7805))
  t440 = (0x3 * extract<7:0>(v7805))
  t441 = (0x4 * extract<7:0>(v7805))
  t442 = (0x5 * extract<7:0>(v7805))
  t443 = (0x6 * extract<7:0>(v7805))
  t444 = (0x7 * extract<7:0>(v7805))
  t445 = (0x8 * extract<7:0>(v7805))
  t446 = (0x9 * extract<7:0>(v7805))
  t447 = (0xa * extract<7:0>(v7805))
  t448 = (0xb * extract<7:0>(v7805))
  t449 = (0xc * extract<7:0>(v7805))
  t450 = (0xd * extract<7:0>(v7805))
  t451 = (0xe * extract<7:0>(v7805))
  t452 = (0xf * extract<7:0>(v7805))
  t453 = (0x10 * extract<7:0>(v7805))
  t454 = (0x11 * extract<7:0>(v7805))
  t455 = (0x12 * extract<7:0>(v7805))
  t456 = (0x13 * extract<7:0>(v7805))
  t457 = (0x14 * extract<7:0>(v7805))
  t458 = (0x15 * extract<7:0>(v7805))
  t459 = (0x16 * extract<7:0>(v7805))
  t460 = (0x17 * extract<7:0>(v7805))
  t461 = (0x18 * extract<7:0>(v7805))
  t462 = (0x19 * extract<7:0>(v7805))
  t463 = (0x1a * extract<7:0>(v7805))
  t464 = (0x1b * extract<7:0>(v7805))
  t465 = (0x1c * extract<7:0>(v7805))
  t466 = (0x1d * extract<7:0>(v7805))
  t467 = (0x1e * extract<7:0>(v7805))
  t468 = (0x1f * extract<7:0>(v7805))
  t469 = (0x20 * extract<7:0>(v7805))
  t470 = (0x21 * extract<7:0>(v7805))
  t471 = (0x22 * extract<7:0>(v7805))
  t472 = (0x23 * extract<7:0>(v7805))
  t473 = (0x24 * extract<7:0>(v7805))
  t474 = (0x25 * extract<7:0>(v7805))
  t475 = (0x26 * extract<7:0>(v7805))
  t476 = (0x27 * extract<7:0>(v7805))
  t477 = (0x28 * extract<7:0>(v7805))
  t478 = (0x29 * extract<7:0>(v7805))
  t479 = (0x2a * extract<7:0>(v7805))
  t480 = (0x2b * extract<7:0>(v7805))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816a705f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18159aa39: mov rbp, rsp
    rbp = v2809;

    // 0x18159aa43: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18159aa4b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18159aa53: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x18159aadb: mov r11, rdi
    r11 = v2833;

    // 0x18159aade: xor r11, rdx
    r11 = v2968;

    // 0x18159aae5: mov rcx, r11
    rcx = v2979;

    // 0x18159aaec: mov r10, r11
    r10 = v2979;

    // 0x18159ab03: mov r14, rdi
    r14 = v2833;

    // 0x18159ab06: mov r8, rdi
    r8 = v2833;

    // 0x18159ab09: xor r14, r11
    r14 = v3015;

    // 0x18159ab10: mov rcx, r14
    rcx = v3028;

    // 0x18159ab17: mov rax, r14
    rax = v3028;

    // 0x18159ab50: mov r11, r8
    r11 = v3019;

    // 0x18159ab5a: xor r11, r10
    r11 = v3108;

    // 0x18159ab61: mov rcx, r11
    rcx = v3130;

    // 0x18159ab68: mov r14, r11
    r14 = v3130;

    // 0x18159aba2: mov r14, r8
    r14 = v3019;

    // 0x18159aba5: xor r14, r11
    r14 = v3217;

    // 0x18159abac: mov rcx, r14
    rcx = v3228;

    // 0x18159abb3: mov r15, r14
    r15 = v3228;

    // 0x18159abe9: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18159abfb: mov r15, rdx
    r15 = v3314;

    // 0x18159abfe: xor r15, r14
    r15 = t1;

    // 0x18159ac01: imul r15, r14
    r15 = t2;

    // 0x18159ac05: mov rcx, r15
    rcx = v3327;

    // 0x18159ac08: shr rcx, 0x3c
    rcx = t3;

    // 0x18159ac0c: mov r11, r15
    r11 = v3327;

    // 0x18159ac0f: shr r11, 0x20
    r11 = t4;

    // 0x18159ac13: shr r11, cl
    r11 = t5;

    // 0x18159ac27: mov r13, rdx
    r13 = v3314;

    // 0x18159ac2a: xor r13, r12
    r13 = t6;

    // 0x18159ac2d: imul r13, r12
    r13 = t7;

    // 0x18159ac31: mov rcx, r13
    rcx = v3378;

    // 0x18159ac34: shr rcx, 0x3c
    rcx = t8;

    // 0x18159ac38: mov rax, r13
    rax = v3378;

    // 0x18159ac3b: shr rax, 0x20
    rax = t9;

    // 0x18159ac3f: shr rax, cl
    rax = t10;

    // 0x18159ac42: xor r11, r15
    r11 = t11;

    // 0x18159ac45: imul r11, r14
    r11 = t12;

    // 0x18159ac49: xor rax, r13
    rax = t13;

    // 0x18159ac4c: imul rax, r12
    rax = t14;

    // 0x18159ac50: xor r11, rax
    r11 = t15;

    // 0x18159ac53: mov r13, rax
    r13 = v3425;

    // 0x18159ac60: xor r14, r11
    r14 = t16;

    // 0x18159ac6d: mov rax, rdx
    rax = v3314;

    // 0x18159ac74: mov r15, rdx
    r15 = v3314;

    // 0x18159ac77: xor r15, r11
    r15 = t17;

    // 0x18159ac7a: imul r15, r11
    r15 = t18;

    // 0x18159ac7e: mov rcx, r15
    rcx = v3471;

    // 0x18159ac81: shr rcx, 0x3c
    rcx = t19;

    // 0x18159ac85: mov r12, r15
    r12 = v3471;

    // 0x18159ac88: shr r12, 0x20
    r12 = t20;

    // 0x18159ac8c: shr r12, cl
    r12 = t21;

    // 0x18159ac8f: xor r12, r15
    r12 = t22;

    // 0x18159ac92: imul r12, r11
    r12 = t23;

    // 0x18159ac96: xor r12, r13
    r12 = t24;

    // 0x18159ac99: mov rdx, r13
    rdx = v3436;

    // 0x18159acaa: xor rcx, r12
    rcx = t25;

    // 0x18159acb3: or rcx, r14
    rcx = t26;

    // 0x18159acb6: sete r14b
    r14 = t27;

    // 0x18159acc4: mov r12, rax
    r12 = v3449;

    // 0x18159acc7: xor r12, r15
    r12 = t28;

    // 0x18159acca: imul r12, r15
    r12 = t29;

    // 0x18159acce: mov rcx, r12
    rcx = v3569;

    // 0x18159acd1: shr rcx, 0x3c
    rcx = t30;

    // 0x18159acd5: mov r13, r12
    r13 = v3569;

    // 0x18159acd8: shr r13, 0x20
    r13 = t31;

    // 0x18159acdc: shr r13, cl
    r13 = t32;

    // 0x18159acdf: xor r13, r12
    r13 = t33;

    // 0x18159ace2: imul r13, r15
    r13 = t34;

    // 0x18159ace6: and r14b, sil
    r14 = t35;

    // 0x18159ace9: xor r13, rdx
    r13 = t36;

    // 0x18159acff: sete r15b
    r15 = t37;

    // 0x18159ad11: or rdi, qword ptr [rbp - 0x20]
    rdi = v3106;

    // 0x18159ad18: or r8, r10
    r8 = v3312;

    // 0x18159ad23: or r15, rcx
    r15 = v3678;

    // 0x18159ad2d: or r8, r15
    r8 = v3671;

    // 0x18159ad41: imul rcx, r8
    rcx = v3727;

    // 0x18159ad52: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x18159ad68: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x18159ad72: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x18159ad7a: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x18159ad82: mov rax, qword ptr [rcx + 0x50]
    rax = v2234;

    // 0x18159ad8d: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x18159ad98: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x18159ada6: mov rdx, qword ptr [rcx + 0xb8]
    rdx = v2054;

    // 0x18159adb4: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x18159add0: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2058;

    // 0x18159adde: mov rdx, qword ptr [rcx + 0x138]
    rdx = v2053;

    // 0x18159adec: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x18159adfa: mov rax, qword ptr [rcx + 0x1a0]
    rax = v2742;

    // 0x18159ae05: mov rax, qword ptr [rcx + 0x1a8]
    rax = v2755;

    // 0x18159ae17: mov rcx, qword ptr [rbp - 8]
    rcx = v2893;

    // 0x18159ae1b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2919;

    // 0x18159ae4d: mov r15, r9
    r15 = v2835;

    // 0x18159af48: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3019;

    // 0x18159af4f: mov r14, rbx
    r14 = v4255;

    // 0x18159af52: xor r14, r11
    r14 = v4253;

    // 0x18159af59: mov rcx, r14
    rcx = v4266;

    // 0x18159af60: mov rsi, r14
    rsi = v4266;

    // 0x18159af77: mov r12, rbx
    r12 = v4255;

    // 0x18159af7a: mov rdi, rbx
    rdi = v4255;

    // 0x18159af7d: xor r12, r14
    r12 = v4302;

    // 0x18159af84: mov rcx, r12
    rcx = v4315;

    // 0x18159af8b: mov rbx, r12
    rbx = v4315;

    // 0x18159afaa: mov r14, rdi
    r14 = v4306;

    // 0x18159afad: xor r14, r11
    r14 = v4359;

    // 0x18159afb4: mov rcx, r14
    rcx = v4370;

    // 0x18159afbb: mov r12, r14
    r12 = v4370;

    // 0x18159afe6: mov r12, rdi
    r12 = v4306;

    // 0x18159afe9: xor r12, r14
    r12 = v4426;

    // 0x18159aff0: mov rcx, r12
    rcx = v4437;

    // 0x18159aff7: mov r13, r12
    r13 = v4437;

    // 0x18159b01f: mov rax, qword ptr [rdx + r14]
    rax = v3946;

    // 0x18159b02a: mov rax, qword ptr [r8 + r14]
    rax = v3946;

    // 0x18159b032: mov rax, qword ptr [r9 + r14]
    rax = v3946;

    // 0x18159b065: mov rax, qword ptr [r10 + r14]
    rax = v3946;

    // 0x18159b097: mov r10, rdi
    r10 = v4306;

    // 0x18159b09a: xor r10, r9
    r10 = v4629;

    // 0x18159b0a1: mov rcx, r10
    rcx = v4640;

    // 0x18159b0a8: mov r11, r10
    r11 = v4640;

    // 0x18159b0e8: mov rdi, r15
    rdi = v3995;

    // 0x18159b116: mov rax, qword ptr [rbp - 0x10]
    rax = v3786;

    // 0x18159b11a: mov r10, rax
    r10 = v4776;

    // 0x18159b11d: xor r10, r9
    r10 = t38;

    // 0x18159b120: imul r10, r9
    r10 = t39;

    // 0x18159b124: mov rcx, r10
    rcx = v4787;

    // 0x18159b127: shr rcx, 0x3c
    rcx = t40;

    // 0x18159b12b: mov r8, r10
    r8 = v4787;

    // 0x18159b12e: shr r8, 0x20
    r8 = t41;

    // 0x18159b132: shr r8, cl
    r8 = t42;

    // 0x18159b13f: mov r14, rax
    r14 = v4776;

    // 0x18159b142: xor r14, r11
    r14 = t43;

    // 0x18159b145: imul r14, r11
    r14 = t44;

    // 0x18159b149: mov rcx, r14
    rcx = v4827;

    // 0x18159b14c: shr rcx, 0x3c
    rcx = t45;

    // 0x18159b150: mov r12, r14
    r12 = v4827;

    // 0x18159b153: shr r12, 0x20
    r12 = t46;

    // 0x18159b157: shr r12, cl
    r12 = t47;

    // 0x18159b15a: xor r8, r10
    r8 = t48;

    // 0x18159b15d: imul r8, r9
    r8 = t49;

    // 0x18159b161: xor r12, r14
    r12 = t50;

    // 0x18159b164: imul r12, r11
    r12 = t51;

    // 0x18159b168: xor r12, r8
    r12 = t52;

    // 0x18159b175: xor r9, r12
    r9 = t53;

    // 0x18159b182: mov r11, rax
    r11 = v4776;

    // 0x18159b185: xor r11, r10
    r11 = t54;

    // 0x18159b188: imul r11, r10
    r11 = t55;

    // 0x18159b18c: mov rcx, r11
    rcx = v4905;

    // 0x18159b18f: shr rcx, 0x3c
    rcx = t56;

    // 0x18159b193: mov r14, r11
    r14 = v4905;

    // 0x18159b196: shr r14, 0x20
    r14 = t57;

    // 0x18159b19a: shr r14, cl
    r14 = t58;

    // 0x18159b19d: xor r14, r11
    r14 = t59;

    // 0x18159b1a0: imul r14, r10
    r14 = t60;

    // 0x18159b1a4: xor r14, r8
    r14 = t61;

    // 0x18159b1b1: xor r10, r14
    r10 = t62;

    // 0x18159b1be: mov r14, rax
    r14 = v4776;

    // 0x18159b1c1: mov r13, rax
    r13 = v4776;

    // 0x18159b1c4: xor r14, r11
    r14 = t63;

    // 0x18159b1c7: imul r14, r11
    r14 = t64;

    // 0x18159b1cb: mov rcx, r14
    rcx = v4974;

    // 0x18159b1ce: shr rcx, 0x3c
    rcx = t65;

    // 0x18159b1d2: mov r12, r14
    r12 = v4974;

    // 0x18159b1d5: shr r12, 0x20
    r12 = t66;

    // 0x18159b1d9: shr r12, cl
    r12 = t67;

    // 0x18159b1dc: or r10, r9
    r10 = t68;

    // 0x18159b1df: xor r12, r14
    r12 = t69;

    // 0x18159b1e2: imul r12, r11
    r12 = t70;

    // 0x18159b1e6: xor r12, r8
    r12 = t71;

    // 0x18159b1f3: xor rcx, r12
    rcx = t72;

    // 0x18159b204: sub r9, rdx
    r9 = v5046;

    // 0x18159b20b: mov r14, rax
    r14 = v5039;

    // 0x18159b218: or rcx, r10
    rcx = t73;

    // 0x18159b21b: sete r15b
    r15 = t74;

    // 0x18159b22c: mov r10, r13
    r10 = v4965;

    // 0x18159b22f: xor r10, rsi
    r10 = t75;

    // 0x18159b232: imul r10, rsi
    r10 = t76;

    // 0x18159b236: mov rcx, r10
    rcx = v5107;

    // 0x18159b239: shr rcx, 0x3c
    rcx = t77;

    // 0x18159b23d: mov r13, r10
    r13 = v5107;

    // 0x18159b240: shr r13, 0x20
    r13 = t78;

    // 0x18159b244: shr r13, cl
    r13 = t79;

    // 0x18159b247: xor r13, r10
    r13 = t80;

    // 0x18159b24a: imul r13, rsi
    r13 = t81;

    // 0x18159b24e: xor r13, r8
    r13 = t82;

    // 0x18159b251: add r9, rdx
    r9 = v4719;

    // 0x18159b254: mov rcx, r13
    rcx = v5147;

    // 0x18159b257: sub rcx, r9
    rcx = v5162;

    // 0x18159b264: add rdx, rcx
    rdx = t83;

    // 0x18159b278: seta r10b
    r10 = t84;

    // 0x18159b27c: add rdx, r9
    rdx = v5154;

    // 0x18159b281: mov r11, rdi
    r11 = v4732;

    // 0x18159b291: sub r8, rdx
    r8 = v5217;

    // 0x18159b2a2: mov rax, qword ptr [rbp - 0x48]
    rax = v3197;

    // 0x18159b2ae: mov rax, qword ptr [rbp - 0xb0]
    rax = v3760;

    // 0x18159b2d2: add rbx, rsi
    rbx = v4596;

    // 0x18159b2d5: mov rcx, rbx
    rcx = v5295;

    // 0x18159b2e5: mov r14, rax
    r14 = v5255;

    // 0x18159b2f5: mov rax, qword ptr [rbp - 0x38]
    rax = v4193;

    // 0x18159b300: mov rax, qword ptr [rax + rcx]
    rax = v3946;

    // 0x18159b30b: mov rax, qword ptr [rbp - 0x30]
    rax = v4208;

    // 0x18159b30f: mov rax, qword ptr [rax + rcx]
    rax = v3946;

    // 0x18159b317: mov rax, qword ptr [rbp - 0x28]
    rax = v4223;

    // 0x18159b31b: mov rax, qword ptr [rax + rcx]
    rax = v3946;

    // 0x18159b323: mov rax, qword ptr [rbp - 0xd8]
    rax = v3903;

    // 0x18159b335: sub rsi, rax
    rsi = v5336;

    // 0x18159b338: mov rax, qword ptr [rbp - 0x40]
    rax = v4238;

    // 0x18159b34e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3019;

    // 0x18159b355: xor rsi, rax
    rsi = v5445;

    // 0x18159b35c: mov rcx, rsi
    rcx = v5456;

    // 0x18159b363: mov rdi, rsi
    rdi = v5456;

    // 0x18159b378: mov rcx, rdi
    rcx = v5496;

    // 0x18159b389: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3299;

    // 0x18159b39a: sub rcx, rdx
    rcx = v5503;

    // 0x18159b39d: sub rcx, r8
    rcx = v5553;

    // 0x18159b3ad: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3314;

    // 0x18159b3b1: mov rcx, qword ptr [rbp - 8]
    rcx = v4508;

    // 0x18159b3b5: sub rcx, rdi
    rcx = t85;

    // 0x18159b3b8: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3691;

    // 0x18159b3c3: add rcx, rdi
    rcx = v5579;

    // 0x18159b3d4: xor rdi, r10
    rdi = t86;

    // 0x18159b3d7: imul rdi, r10
    rdi = t87;

    // 0x18159b3db: mov rcx, rdi
    rcx = v5625;

    // 0x18159b3de: shr rcx, 0x3c
    rcx = t88;

    // 0x18159b3e2: mov rsi, rdi
    rsi = v5625;

    // 0x18159b3e5: shr rsi, 0x20
    rsi = t89;

    // 0x18159b3e9: shr rsi, cl
    rsi = t90;

    // 0x18159b3ec: xor rsi, rdi
    rsi = t91;

    // 0x18159b3ef: imul rsi, r10
    rsi = t92;

    // 0x18159b3f3: xor rsi, qword ptr [rbp - 0x68]
    rsi = t93;

    // 0x18159b3ff: add rcx, rdx
    rcx = v5198;

    // 0x18159b40c: mov r9, qword ptr [rbp - 0x60]
    r9 = v3929;

    // 0x18159b41b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3799;

    // 0x18159b426: sub r12, r10
    r12 = v5715;

    // 0x18159b43d: add r12, rsi
    r12 = t94;

    // 0x18159b447: sub rsi, rdx
    rsi = v5665;

    // 0x18159b44a: sub rsi, r8
    rsi = v5765;

    // 0x18159b44d: sub rsi, rax
    rsi = v5773;

    // 0x18159b45a: sub rax, rcx
    rax = v5789;

    // 0x18159b462: sub rsi, rax
    rsi = v5781;

    // 0x18159b46f: add rdx, rsi
    rdx = t95;

    // 0x18159b472: add rcx, r14
    rcx = v5332;

    // 0x18159b475: add rcx, rax
    rcx = v5821;

    // 0x18159b48d: add rax, rdx
    rax = v5839;

    // 0x18159b490: mov rdx, rax
    rdx = v5851;

    // 0x18159b4da: or r14, qword ptr [rbp - 0x120]
    r14 = v4742;

    // 0x18159b4e1: mov rax, qword ptr [rbp - 0x78]
    rax = v3773;

    // 0x18159b4e5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4521;

    // 0x18159b4ec: sub rcx, rax
    rcx = t96;

    // 0x18159b4f3: add rcx, rax
    rcx = v5939;

    // 0x18159b4f6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x18159b50e: imul rax, qword ptr [rbp - 0x88]
    rax = v5987;

    // 0x18159b523: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3786;

    // 0x18159b538: mov r8, qword ptr [rbp - 0x150]
    r8 = v3825;

    // 0x18159b53f: mov rax, r8
    rax = v6043;

    // 0x18159b542: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3916;

    // 0x18159b546: sub rax, rcx
    rax = t97;

    // 0x18159b549: imul rax, r9
    rax = v6049;

    // 0x18159b54d: add rax, rcx
    rax = t98;

    // 0x18159b55a: imul r9, rax
    r9 = t99;

    // 0x18159b56b: mov rcx, rax
    rcx = v6077;

    // 0x18159b578: add rax, r13
    rax = t100;

    // 0x18159b598: mov r10, qword ptr [rbp - 0x18]
    r10 = v4701;

    // 0x18159b5aa: add rax, r12
    rax = v6135;

    // 0x18159b5ad: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5039;

    // 0x18159b5bc: sub r12, rax
    r12 = v6131;

    // 0x18159b5c9: add rax, r12
    rax = v6170;

    // 0x18159b5d4: mov rdi, r15
    rdi = v5089;

    // 0x18159b5d7: or rdi, qword ptr [rbp - 0xb8]
    rdi = v5227;

    // 0x18159b5e8: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3812;

    // 0x18159b5ef: imul rdx, rcx
    rdx = t101;

    // 0x18159b5f3: mov r15, qword ptr [rbp - 0x160]
    r15 = v3838;

    // 0x18159b5fa: sub rcx, r15
    rcx = t102;

    // 0x18159b607: mov r13, r8
    r13 = v6043;

    // 0x18159b60a: imul rsi, r8
    rsi = t103;

    // 0x18159b60e: mov rax, qword ptr [rbp - 0xd0]
    rax = v3877;

    // 0x18159b615: sub r13, rax
    r13 = t104;

    // 0x18159b618: mov r8, r10
    r8 = v6129;

    // 0x18159b61f: lea r11, [r8 + rax]
    r11 = v6230;

    // 0x18159b623: sub r9, r11
    r9 = t105;

    // 0x18159b62a: or rbx, r10
    rbx = v6129;

    // 0x18159b62d: or rbx, rdi
    rbx = v6197;

    // 0x18159b634: sub rdx, r15
    rdx = t106;

    // 0x18159b637: sub rdx, rbx
    rdx = v6278;

    // 0x18159b63a: sub rcx, rbx
    rcx = v6214;

    // 0x18159b63d: lea rax, [rbx + r15]
    rax = v6212;

    // 0x18159b641: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5535;

    // 0x18159b64c: add rax, rdx
    rax = v6302;

    // 0x18159b64f: sub rcx, rdx
    rcx = v6294;

    // 0x18159b652: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3691;

    // 0x18159b65d: add rcx, rax
    rcx = v6310;

    // 0x18159b660: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x18159b66b: add r8, r9
    r8 = v6256;

    // 0x18159b66e: sub r13, r8
    r13 = v6232;

    // 0x18159b671: sub rsi, r11
    rsi = t107;

    // 0x18159b674: lea rax, [r11 + r9]
    rax = v6246;

    // 0x18159b678: sub rsi, r9
    rsi = v6369;

    // 0x18159b67b: or r14, rdi
    r14 = v5932;

    // 0x18159b682: add rax, rdi
    rax = v6377;

    // 0x18159b685: sub rsi, rdi
    rsi = v6379;

    // 0x18159b688: sub r13, rdi
    r13 = v6361;

    // 0x18159b68b: mov rdi, rbx
    rdi = v6304;

    // 0x18159b692: add rax, rsi
    rax = v6398;

    // 0x18159b695: sub r13, rsi
    r13 = v6414;

    // 0x18159b69c: mov r8, rdx
    r8 = v6326;

    // 0x18159b69f: add r13, rax
    r13 = v6428;

    // 0x18159b6a2: mov r11, r10
    r11 = v6340;

    // 0x18159b6ac: mov rax, qword ptr [rbp - 0x168]
    rax = v3745;

    // 0x18159b6c4: imul rax, r15
    rax = t108;

    // 0x18159b6c8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5880;

    // 0x18159b6cf: lea rcx, [rdx + r15]
    rcx = t109;

    // 0x18159b6d3: imul rcx, r14
    rcx = v6492;

    // 0x18159b6d7: sub rdx, rcx
    rdx = t110;

    // 0x18159b6da: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5378;

    // 0x18159b6de: add rsi, rdx
    rsi = t111;

    // 0x18159b6e1: add rax, rdx
    rax = t112;

    // 0x18159b6ee: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3799;

    // 0x18159b6f9: add rdx, rcx
    rdx = t113;

    // 0x18159b700: sub rsi, rax
    rsi = v6508;

    // 0x18159b703: add rdx, rax
    rdx = v6532;

    // 0x18159b710: add rax, rdx
    rax = t114;

    // 0x18159b717: add rax, rsi
    rax = v6562;

    // 0x18159b721: mov rax, qword ptr [rbp - 0x170]
    rax = v3851;

    // 0x18159b728: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4495;

    // 0x18159b72f: sub rcx, rax
    rcx = t115;

    // 0x18159b736: add rcx, rax
    rcx = v6593;

    // 0x18159b740: mov rax, qword ptr [rbp - 0x178]
    rax = v3864;

    // 0x18159b747: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5348;

    // 0x18159b755: add rcx, rax
    rcx = v6628;

    // 0x18159b769: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3877;

    // 0x18159b770: imul rax, rcx
    rax = t116;

    // 0x18159b774: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4556;

    // 0x18159b77b: add rcx, rdx
    rcx = t117;

    // 0x18159b77e: add rax, rdx
    rax = t118;

    // 0x18159b781: imul rcx, r14
    rcx = v6673;

    // 0x18159b785: sub rax, rcx
    rax = t119;

    // 0x18159b788: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4577;

    // 0x18159b78f: sub rdx, rcx
    rdx = t120;

    // 0x18159b792: add rcx, qword ptr [rbp - 0x148]
    rcx = t121;

    // 0x18159b79d: sub rdx, rax
    rdx = v6703;

    // 0x18159b7a0: add rcx, rax
    rcx = v6711;

    // 0x18159b7ad: add rax, rcx
    rax = t122;

    // 0x18159b7b4: add rax, rdx
    rax = v6741;

    // 0x18159b7be: mov rax, qword ptr [rbp - 0x180]
    rax = v3890;

    // 0x18159b7c5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5363;

    // 0x18159b7c9: sub rcx, rax
    rcx = t123;

    // 0x18159b7d0: add rcx, rax
    rcx = v6772;

    // 0x18159b7da: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3019;

    // 0x18159b7e1: mov rax, rsi
    rax = v6807;

    // 0x18159b7e4: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3903;

    // 0x18159b7ee: imul rax, qword ptr [rbp - 0x60]
    rax = v6813;

    // 0x18159b7fd: mov rdx, r9
    rdx = v6811;

    // 0x18159b819: add rsi, rcx
    rsi = v6837;

    // 0x18159b81c: add rdx, rcx
    rdx = v6837;

    // 0x18159b834: sub rdx, r14
    rdx = v6859;

    // 0x18159b837: sub rsi, r14
    rsi = v6851;

    // 0x18159b83a: add rcx, r14
    rcx = v6881;

    // 0x18159b841: sub rsi, rdx
    rsi = v6893;

    // 0x18159b844: add rcx, rdx
    rcx = v6909;

    // 0x18159b84b: add rcx, rsi
    rcx = v6929;

    // 0x18159b855: mov rax, qword ptr [rbp - 8]
    rax = v5597;

    // 0x18159b860: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5305;

    // 0x18159b867: mov r9, qword ptr [rbp - 0x38]
    r9 = v5401;

    // 0x18159b86b: sub rcx, r9
    rcx = v6965;

    // 0x18159b87b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5227;

    // 0x18159b886: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5505;

    // 0x18159b88a: sub rcx, r9
    rcx = v6993;

    // 0x18159b88d: sub rcx, rax
    rcx = v6995;

    // 0x18159b890: mov rsi, rcx
    rsi = v7003;

    // 0x18159b8a0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5280;

    // 0x18159b8a4: add rsi, qword ptr [rbp - 0x50]
    rsi = v5257;

    // 0x18159b8a8: add rsi, r9
    rsi = v7025;

    // 0x18159b8ab: mov r9, qword ptr [rbp - 0x40]
    r9 = v5426;

    // 0x18159b8af: sub r9, rax
    r9 = v7041;

    // 0x18159b8b2: add rsi, rax
    rsi = v7033;

    // 0x18159b8b9: sub r9, rcx
    r9 = v7043;

    // 0x18159b8bc: add rsi, rcx
    rsi = v7051;

    // 0x18159b8d0: add rax, r9
    rax = v7081;

    // 0x18159b8da: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5901;

    // 0x18159b8e1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6097;

    // 0x18159b8e5: sub rcx, rsi
    rcx = v7112;

    // 0x18159b8ff: add rcx, rsi
    rcx = v7134;

    // 0x18159b906: add rcx, rax
    rcx = v7136;

    // 0x18159b910: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5727;

    // 0x18159b91c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5746;

    // 0x18159b923: sub rsi, rcx
    rsi = v7173;

    // 0x18159b930: add rax, rsi
    rax = t124;

    // 0x18159b93b: add rcx, qword ptr [rbp - 0x68]
    rcx = v5698;

    // 0x18159b93f: mov rsi, rcx
    rsi = v7197;

    // 0x18159b94c: add rcx, rsi
    rcx = v7207;

    // 0x18159b94f: add rcx, rax
    rcx = v7209;

    // 0x18159b96a: add rax, qword ptr [rbp - 0x88]
    rax = v7238;

    // 0x18159b987: or rdi, rdx
    rdi = v6987;

    // 0x18159b98a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6180;

    // 0x18159b98e: sub r12, rsi
    r12 = v6162;

    // 0x18159b99b: add rcx, r12
    rcx = v7288;

    // 0x18159b9a2: sub r12, rcx
    r12 = v7280;

    // 0x18159b9af: add rdx, r12
    rdx = v7310;

    // 0x18159b9b6: add rax, r10
    rax = v6526;

    // 0x18159b9b9: add rax, qword ptr [rbp - 0x10]
    rax = v7324;

    // 0x18159b9bd: add rax, rsi
    rax = v7332;

    // 0x18159b9c0: add rax, rcx
    rax = v7340;

    // 0x18159b9c3: add rax, rdx
    rax = v7348;

    // 0x18159b9d7: mov r12, r11
    r12 = v6458;

    // 0x18159b9e1: pop rbp
    rbp = v2057;

    // 0x180398310: mov rsp, r12
    rsp = v7382;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5955;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6003;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6332;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6450;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6471;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6574;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6609;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6644;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6753;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6788;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6933;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6952;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7426;

    // 0x180185c2c: mov r8, rcx
    r8 = v7424;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7592;

    // 0x180185c78: imul rax, rdx
    rax = t125;

    // 0x180185c7c: mov rbp, rax
    rbp = v7612;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t126;

    // 0x180185c83: mov rcx, rax
    rcx = v7612;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t127;

    // 0x180185c8a: shr rbp, cl
    rbp = t128;

    // 0x180185ca1: xor rbp, rax
    rbp = t129;

    // 0x180185cae: imul rbp, rdx
    rbp = t130;

    // 0x180185cb2: xor rbp, r15
    rbp = t131;

    // 0x180185e2a: imul rax, rbp
    rax = t132;

    // 0x180185e2e: xor r14, r15
    r14 = t133;

    // 0x180185e31: xor r14, rax
    r14 = t134;

    // 0x180185e34: imul rsi, rbp
    rsi = t135;

    // 0x180185e38: xor rbx, r15
    rbx = t136;

    // 0x180185e3b: xor rbx, rsi
    rbx = t137;

    // 0x180185e3e: imul rdi, rbp
    rdi = t138;

    // 0x180185e42: xor rdi, r10
    rdi = t139;

    // 0x180185e45: imul r12, rbp
    r12 = t140;

    // 0x180185e50: neg r12
    r12 = t141;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t142;

    // 0x180185e6c: neg rax
    rax = t143;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t144;

    // 0x180185e88: neg rax
    rax = t145;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t146;

    // 0x180185e9a: neg r13
    r13 = t147;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t148;

    // 0x180185eac: sub rax, r9
    rax = t149;

    // 0x180185eaf: mov r8, r14
    r8 = v7695;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee7f = t157;
    *(uint8_t*)0x7fff001fee7e = t158;
    *(uint8_t*)0x7fff001fee7d = t159;
    *(uint8_t*)0x7fff001fee7c = t160;
    *(uint8_t*)0x7fff001fee7b = t161;
    *(uint8_t*)0x7fff001fee7a = t162;
    *(uint8_t*)0x7fff001fee79 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001feebf = t171;
    *(uint8_t*)0x7fff001feebe = t172;
    *(uint8_t*)0x7fff001feebd = t173;
    *(uint8_t*)0x7fff001feebc = t174;
    *(uint8_t*)0x7fff001feebb = t175;
    *(uint8_t*)0x7fff001feeba = t176;
    *(uint8_t*)0x7fff001feeb9 = t177;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t178;
    *(uint8_t*)0x7fff001feec6 = t179;
    *(uint8_t*)0x7fff001feec5 = t180;
    *(uint8_t*)0x7fff001feec4 = t181;
    *(uint8_t*)0x7fff001feec3 = t182;
    *(uint8_t*)0x7fff001feec2 = t183;
    *(uint8_t*)0x7fff001feec1 = t184;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t185;
    *(uint8_t*)0x7fff001feee6 = t186;
    *(uint8_t*)0x7fff001feee5 = t187;
    *(uint8_t*)0x7fff001feee4 = t188;
    *(uint8_t*)0x7fff001feee3 = t189;
    *(uint8_t*)0x7fff001feee2 = t190;
    *(uint8_t*)0x7fff001feee1 = t191;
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
    *(uint8_t*)0x7fff001feeff = t192;
    *(uint8_t*)0x7fff001feefe = t193;
    *(uint8_t*)0x7fff001feefd = t194;
    *(uint8_t*)0x7fff001feefc = t195;
    *(uint8_t*)0x7fff001feefb = t196;
    *(uint8_t*)0x7fff001feefa = t197;
    *(uint8_t*)0x7fff001feef9 = t198;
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
    *(uint8_t*)0x7fff001fef0f = t199;
    *(uint8_t*)0x7fff001fef0e = t200;
    *(uint8_t*)0x7fff001fef0d = t201;
    *(uint8_t*)0x7fff001fef0c = t202;
    *(uint8_t*)0x7fff001fef0b = t203;
    *(uint8_t*)0x7fff001fef0a = t204;
    *(uint8_t*)0x7fff001fef09 = t205;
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
    *(uint8_t*)0x7fff001fef37 = t206;
    *(uint8_t*)0x7fff001fef36 = t207;
    *(uint8_t*)0x7fff001fef35 = t208;
    *(uint8_t*)0x7fff001fef34 = t209;
    *(uint8_t*)0x7fff001fef33 = t210;
    *(uint8_t*)0x7fff001fef32 = t211;
    *(uint8_t*)0x7fff001fef31 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t220;
    *(uint8_t*)0x7fff001fef7e = t221;
    *(uint8_t*)0x7fff001fef7d = t222;
    *(uint8_t*)0x7fff001fef7c = t223;
    *(uint8_t*)0x7fff001fef7b = t224;
    *(uint8_t*)0x7fff001fef7a = t225;
    *(uint8_t*)0x7fff001fef79 = t226;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t227;
    *(uint8_t*)0x7fff001fefbe = t228;
    *(uint8_t*)0x7fff001fefbd = t229;
    *(uint8_t*)0x7fff001fefbc = t230;
    *(uint8_t*)0x7fff001fefbb = t231;
    *(uint8_t*)0x7fff001fefba = t232;
    *(uint8_t*)0x7fff001fefb9 = t233;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040712e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816a7070: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816a707e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816a7090: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1816a70a2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1816a70b7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18159aa38: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18159aa67: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5af71b7e2f0e9aaa;

    // 0x18159aa99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x18159aab7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2919;

    // 0x18159aac7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x68c5f0d06a311027;

    // 0x18159aacd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2955;

    // 0x18159ab3e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3088;

    // 0x18159ab53: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3019;

    // 0x18159ab7c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3068;

    // 0x18159ab90: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3197;

    // 0x18159abd7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e91f6fa95ba1ebd;

    // 0x18159abde: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3299;

    // 0x18159ac16: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18159ac70: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t234;
    *(uint8_t*)0x7fff001fedc6 = t235;
    *(uint8_t*)0x7fff001fedc5 = t236;
    *(uint8_t*)0x7fff001fedc4 = t237;
    *(uint8_t*)0x7fff001fedc3 = t238;
    *(uint8_t*)0x7fff001fedc2 = t239;
    *(uint8_t*)0x7fff001fedc1 = t240;
    *(uint64_t*)0x7fff001fedc0 = v3314;

    // 0x18159ac9c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t241;
    *(uint8_t*)0x7fff001fedce = t242;
    *(uint8_t*)0x7fff001fedcd = t243;
    *(uint8_t*)0x7fff001fedcc = t244;
    *(uint8_t*)0x7fff001fedcb = t245;
    *(uint8_t*)0x7fff001fedca = t246;
    *(uint8_t*)0x7fff001fedc9 = t247;
    *(uint64_t*)0x7fff001fedc8 = v3436;

    // 0x18159acf6: cmp r13, rcx
    *(bytes<0>*)<sym> = t248;

    // 0x18159ad0a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3639;

    // 0x18159ad1f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3678;

    // 0x18159ad26: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3691;

    // 0x18159ad30: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3709;

    // 0x18159ad61: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3745;

    // 0x18159ad6b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x82;
    *(uint8_t*)0x7fff001fed86 = 0xb9;
    *(uint8_t*)0x7fff001fed85 = 0xe0;
    *(uint8_t*)0x7fff001fed84 = 0x36;
    *(uint8_t*)0x7fff001fed83 = 0x5f;
    *(uint8_t*)0x7fff001fed82 = 0x67;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v3760;

    // 0x18159ad76: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t249;
    *(uint8_t*)0x7fff001fedbe = t250;
    *(uint8_t*)0x7fff001fedbd = t251;
    *(uint8_t*)0x7fff001fedbc = t252;
    *(uint8_t*)0x7fff001fedbb = t253;
    *(uint8_t*)0x7fff001fedba = t254;
    *(uint8_t*)0x7fff001fedb9 = t255;
    *(uint64_t*)0x7fff001fedb8 = v3773;

    // 0x18159ad7e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
    *(uint64_t*)0x7fff001fee20 = v3786;

    // 0x18159ad86: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3799;

    // 0x18159ad91: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t263;
    *(uint8_t*)0x7fff001fecde = t264;
    *(uint8_t*)0x7fff001fecdd = t265;
    *(uint8_t*)0x7fff001fecdc = t266;
    *(uint8_t*)0x7fff001fecdb = t267;
    *(uint8_t*)0x7fff001fecda = t268;
    *(uint8_t*)0x7fff001fecd9 = t269;
    *(uint64_t*)0x7fff001fecd8 = v3812;

    // 0x18159ad9f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t270;
    *(uint8_t*)0x7fff001fece6 = t271;
    *(uint8_t*)0x7fff001fece5 = t272;
    *(uint8_t*)0x7fff001fece4 = t273;
    *(uint8_t*)0x7fff001fece3 = t274;
    *(uint8_t*)0x7fff001fece2 = t275;
    *(uint8_t*)0x7fff001fece1 = t276;
    *(uint64_t*)0x7fff001fece0 = v3825;

    // 0x18159adad: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t277;
    *(uint8_t*)0x7fff001fecd6 = t278;
    *(uint8_t*)0x7fff001fecd5 = t279;
    *(uint8_t*)0x7fff001fecd4 = t280;
    *(uint8_t*)0x7fff001fecd3 = t281;
    *(uint8_t*)0x7fff001fecd2 = t282;
    *(uint8_t*)0x7fff001fecd1 = t283;
    *(uint64_t*)0x7fff001fecd0 = v3838;

    // 0x18159adbb: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t284;
    *(uint8_t*)0x7fff001fecc6 = t285;
    *(uint8_t*)0x7fff001fecc5 = t286;
    *(uint8_t*)0x7fff001fecc4 = t287;
    *(uint8_t*)0x7fff001fecc3 = t288;
    *(uint8_t*)0x7fff001fecc2 = t289;
    *(uint8_t*)0x7fff001fecc1 = t290;
    *(uint64_t*)0x7fff001fecc0 = v3851;

    // 0x18159adc9: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3864;

    // 0x18159add7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t291;
    *(uint8_t*)0x7fff001fed66 = t292;
    *(uint8_t*)0x7fff001fed65 = t293;
    *(uint8_t*)0x7fff001fed64 = t294;
    *(uint8_t*)0x7fff001fed63 = t295;
    *(uint8_t*)0x7fff001fed62 = t296;
    *(uint8_t*)0x7fff001fed61 = t297;
    *(uint64_t*)0x7fff001fed60 = v3877;

    // 0x18159ade5: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t298;
    *(uint8_t*)0x7fff001fecb6 = t299;
    *(uint8_t*)0x7fff001fecb5 = t300;
    *(uint8_t*)0x7fff001fecb4 = t301;
    *(uint8_t*)0x7fff001fecb3 = t302;
    *(uint8_t*)0x7fff001fecb2 = t303;
    *(uint8_t*)0x7fff001fecb1 = t304;
    *(uint64_t*)0x7fff001fecb0 = v3890;

    // 0x18159adf3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb7;
    *(uint8_t*)0x7fff001fed5e = 0xbd;
    *(uint8_t*)0x7fff001fed5d = 0xad;
    *(uint8_t*)0x7fff001fed5c = 0x88;
    *(uint8_t*)0x7fff001fed5b = 0x1d;
    *(uint8_t*)0x7fff001fed5a = 0x61;
    *(uint8_t*)0x7fff001fed59 = 0x65;
    *(uint64_t*)0x7fff001fed58 = v3903;

    // 0x18159ae01: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3916;

    // 0x18159ae0c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3929;

    // 0x18159ae1f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed8f = 0xcb;
    *(uint8_t*)0x7fff001fed8e = 0x68;
    *(uint8_t*)0x7fff001fed8d = 0xf7;
    *(uint8_t*)0x7fff001fed8c = 0xc2;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0x37;
    *(uint8_t*)0x7fff001fed89 = 0x88;
    *(uint64_t*)0x7fff001fed88 = v3946;

    // 0x18159af22: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4193;

    // 0x18159af2a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4208;

    // 0x18159af32: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4223;

    // 0x18159af3a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4238;

    // 0x18159b023: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xcb;
    *(uint8_t*)0x7fff001fed06 = 0x68;
    *(uint8_t*)0x7fff001fed05 = 0xf7;
    *(uint8_t*)0x7fff001fed04 = 0xc2;
    *(uint8_t*)0x7fff001fed03 = 0xf1;
    *(uint8_t*)0x7fff001fed02 = 0x37;
    *(uint8_t*)0x7fff001fed01 = 0x88;
    *(uint64_t*)0x7fff001fed00 = v4495;

    // 0x18159b02e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4508;

    // 0x18159b036: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xcb;
    *(uint8_t*)0x7fff001fed0e = 0x68;
    *(uint8_t*)0x7fff001fed0d = 0xf7;
    *(uint8_t*)0x7fff001fed0c = 0xc2;
    *(uint8_t*)0x7fff001fed0b = 0xf1;
    *(uint8_t*)0x7fff001fed0a = 0x37;
    *(uint8_t*)0x7fff001fed09 = 0x88;
    *(uint64_t*)0x7fff001fed08 = v4521;

    // 0x18159b04a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x43;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0x81;
    *(uint8_t*)0x7fff001fecec = 0xd2;
    *(uint8_t*)0x7fff001feceb = 0xb4;
    *(uint8_t*)0x7fff001fecea = 0xda;
    *(uint8_t*)0x7fff001fece9 = 0x31;
    *(uint64_t*)0x7fff001fece8 = v4536;

    // 0x18159b05e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x2a;
    *(uint8_t*)0x7fff001fecfe = 0x5f;
    *(uint8_t*)0x7fff001fecfd = 0xdd;
    *(uint8_t*)0x7fff001fecfc = 0x2;
    *(uint8_t*)0x7fff001fecfb = 0xf8;
    *(uint8_t*)0x7fff001fecfa = 0xc9;
    *(uint8_t*)0x7fff001fecf9 = 0x89;
    *(uint64_t*)0x7fff001fecf8 = v4556;

    // 0x18159b06c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xf5;
    *(uint8_t*)0x7fff001fecf6 = 0xc8;
    *(uint8_t*)0x7fff001fecf5 = 0xd4;
    *(uint8_t*)0x7fff001fecf4 = 0xc5;
    *(uint8_t*)0x7fff001fecf3 = 0xea;
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0x11;
    *(uint64_t*)0x7fff001fecf0 = v4577;

    // 0x18159b0c6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4e5007d3a4fe8b02;

    // 0x18159b0d4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4701;

    // 0x18159b0eb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf69e8d4f2add771b;

    // 0x18159b0f2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4742;

    // 0x18159b105: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf69e8d4f2add771c;

    // 0x18159b20e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5039;

    // 0x18159b275: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x68c5f0d06a311028;

    // 0x18159b297: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5227;

    // 0x18159b2b9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xf5;
    *(uint8_t*)0x7fff001fede6 = 0xf4;
    *(uint8_t*)0x7fff001fede5 = 0x7d;
    *(uint8_t*)0x7fff001fede4 = 0xd7;
    *(uint8_t*)0x7fff001fede3 = 0x4d;
    *(uint8_t*)0x7fff001fede2 = 0x7d;
    *(uint8_t*)0x7fff001fede1 = 0xaf;
    *(uint64_t*)0x7fff001fede0 = v5257;

    // 0x18159b2ce: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5280;

    // 0x18159b2db: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x8c;
    *(uint8_t*)0x7fff001fed1e = 0xc5;
    *(uint8_t*)0x7fff001fed1d = 0x62;
    *(uint8_t*)0x7fff001fed1c = 0x5f;
    *(uint8_t*)0x7fff001fed1b = 0x11;
    *(uint8_t*)0x7fff001fed1a = 0xe9;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v5305;

    // 0x18159b304: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xcb;
    *(uint8_t*)0x7fff001fed26 = 0x68;
    *(uint8_t*)0x7fff001fed25 = 0xf7;
    *(uint8_t*)0x7fff001fed24 = 0xc2;
    *(uint8_t*)0x7fff001fed23 = 0xf1;
    *(uint8_t*)0x7fff001fed22 = 0x37;
    *(uint8_t*)0x7fff001fed21 = 0x88;
    *(uint64_t*)0x7fff001fed20 = v5348;

    // 0x18159b313: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xcb;
    *(uint8_t*)0x7fff001fee06 = 0x68;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0xc2;
    *(uint8_t*)0x7fff001fee03 = 0xf1;
    *(uint8_t*)0x7fff001fee02 = 0x37;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v5363;

    // 0x18159b31f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xcb;
    *(uint8_t*)0x7fff001fee0e = 0x68;
    *(uint8_t*)0x7fff001fee0d = 0xf7;
    *(uint8_t*)0x7fff001fee0c = 0xc2;
    *(uint8_t*)0x7fff001fee0b = 0xf1;
    *(uint8_t*)0x7fff001fee0a = 0x37;
    *(uint8_t*)0x7fff001fee09 = 0x88;
    *(uint64_t*)0x7fff001fee08 = v5378;

    // 0x18159b331: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5401;

    // 0x18159b340: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x62;
    *(uint8_t*)0x7fff001fedf6 = 0x1e;
    *(uint8_t*)0x7fff001fedf5 = 0xd3;
    *(uint8_t*)0x7fff001fedf4 = 0x69;
    *(uint8_t*)0x7fff001fedf3 = 0x5a;
    *(uint8_t*)0x7fff001fedf2 = 0x13;
    *(uint8_t*)0x7fff001fedf1 = 0xcc;
    *(uint64_t*)0x7fff001fedf0 = v5426;

    // 0x18159b37e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x52;
    *(uint8_t*)0x7fff001fedde = 0xc;
    *(uint8_t*)0x7fff001feddd = 0xdb;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0xd5;
    *(uint8_t*)0x7fff001fedda = 0x2d;
    *(uint8_t*)0x7fff001fedd9 = 0x6a;
    *(uint64_t*)0x7fff001fedd8 = v5505;

    // 0x18159b393: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5535;

    // 0x18159b3c6: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2e = t306;
    *(uint8_t*)0x7fff001fee2d = t307;
    *(uint8_t*)0x7fff001fee2c = t308;
    *(uint8_t*)0x7fff001fee2b = t309;
    *(uint8_t*)0x7fff001fee2a = t310;
    *(uint8_t*)0x7fff001fee29 = t311;
    *(uint64_t*)0x7fff001fee28 = v5597;

    // 0x18159b417: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5698;

    // 0x18159b436: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x1e;
    *(uint8_t*)0x7fff001fed36 = 0x79;
    *(uint8_t*)0x7fff001fed35 = 0xbd;
    *(uint8_t*)0x7fff001fed34 = 0xd5;
    *(uint8_t*)0x7fff001fed33 = 0xdf;
    *(uint8_t*)0x7fff001fed32 = 0x87;
    *(uint8_t*)0x7fff001fed31 = 0x27;
    *(uint64_t*)0x7fff001fed30 = v5727;

    // 0x18159b440: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t312;
    *(uint8_t*)0x7fff001fed3e = t313;
    *(uint8_t*)0x7fff001fed3d = t314;
    *(uint8_t*)0x7fff001fed3c = t315;
    *(uint8_t*)0x7fff001fed3b = t316;
    *(uint8_t*)0x7fff001fed3a = t317;
    *(uint8_t*)0x7fff001fed39 = t318;
    *(uint64_t*)0x7fff001fed38 = v5746;

    // 0x18159b493: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x3d;
    *(uint8_t*)0x7fff001fedc6 = 0x6a;
    *(uint8_t*)0x7fff001fedc5 = 0x7c;
    *(uint8_t*)0x7fff001fedc4 = 0x14;
    *(uint8_t*)0x7fff001fedc3 = 0x14;
    *(uint8_t*)0x7fff001fedc2 = 0xa3;
    *(uint8_t*)0x7fff001fedc1 = 0x6;
    *(uint64_t*)0x7fff001fedc0 = v5851;

    // 0x18159b4b2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0xdd;
    *(uint8_t*)0x7fff001fed4c = 0x15;
    *(uint8_t*)0x7fff001fed4b = 0x69;
    *(uint8_t*)0x7fff001fed4a = 0x25;
    *(uint8_t*)0x7fff001fed49 = 0x39;
    *(uint64_t*)0x7fff001fed48 = v5880;

    // 0x18159b4c6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0x72;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0x4d;
    *(uint8_t*)0x7fff001fed43 = 0x2b;
    *(uint8_t*)0x7fff001fed42 = 0x3;
    *(uint8_t*)0x7fff001fed41 = 0x4b;
    *(uint64_t*)0x7fff001fed40 = v5901;

    // 0x18159b4fd: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0x7c;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x14;
    *(uint8_t*)0x7fff001fee42 = 0xa3;
    *(uint8_t*)0x7fff001fee41 = 0x6;
    *(uint64_t*)0x7fff001fee40 = v5859;

    // 0x18159b500: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v5955;

    // 0x18159b528: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
    *(uint64_t*)0x7fff001fee78 = v6003;

    // 0x18159b534: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6025;

    // 0x18159b57f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6097;

    // 0x18159b587: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6112;

    // 0x18159b5b8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6147;

    // 0x18159b5d0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6180;

    // 0x18159b667: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v6332;

    // 0x18159b6a5: mov qword ptr [r10 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v6450;

    // 0x18159b6b3: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6471;

    // 0x18159b71a: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
    *(uint64_t*)0x7fff001feef8 = v6574;

    // 0x18159b739: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v6609;

    // 0x18159b758: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6644;

    // 0x18159b7b7: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v6753;

    // 0x18159b7d3: mov qword ptr [r11 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
    *(uint64_t*)0x7fff001fef78 = v6788;

    // 0x18159b84e: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6933;

    // 0x18159b859: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v6952;

    // 0x18159b8d3: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7093;

    // 0x18159b909: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7148;

    // 0x18159b952: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7217;

    // 0x18159b971: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7246;

    // 0x180398313: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x180398318;

    // 0x180398320: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x180398325;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t382;
    *(uint8_t*)0x7fff001feff6 = t383;
    *(uint8_t*)0x7fff001feff5 = t384;
    *(uint8_t*)0x7fff001feff4 = t385;
    *(uint8_t*)0x7fff001feff3 = t386;
    *(uint8_t*)0x7fff001feff2 = t387;
    *(uint8_t*)0x7fff001feff1 = t388;
    *(uint64_t*)0x7fff001feff0 = v7432;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t389;
    *(uint8_t*)0x7fff001fefee = t390;
    *(uint8_t*)0x7fff001fefed = t391;
    *(uint8_t*)0x7fff001fefec = t392;
    *(uint8_t*)0x7fff001fefeb = t393;
    *(uint8_t*)0x7fff001fefea = t394;
    *(uint8_t*)0x7fff001fefe9 = t395;
    *(uint64_t*)0x7fff001fefe8 = v7436;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t396;
    *(uint8_t*)0x7fff001fefe6 = t397;
    *(uint8_t*)0x7fff001fefe5 = t398;
    *(uint8_t*)0x7fff001fefe4 = t399;
    *(uint8_t*)0x7fff001fefe3 = t400;
    *(uint8_t*)0x7fff001fefe2 = t401;
    *(uint8_t*)0x7fff001fefe1 = t402;
    *(uint64_t*)0x7fff001fefe0 = v7456;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7446;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t403;
    *(uint8_t*)0x7fff001fefd6 = t404;
    *(uint8_t*)0x7fff001fefd5 = t405;
    *(uint8_t*)0x7fff001fefd4 = t406;
    *(uint8_t*)0x7fff001fefd3 = t407;
    *(uint8_t*)0x7fff001fefd2 = t408;
    *(uint8_t*)0x7fff001fefd1 = t409;
    *(uint64_t*)0x7fff001fefd0 = v7452;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t410;
    *(uint8_t*)0x7fff001fefce = t411;
    *(uint8_t*)0x7fff001fefcd = t412;
    *(uint8_t*)0x7fff001fefcc = t413;
    *(uint8_t*)0x7fff001fefcb = t414;
    *(uint8_t*)0x7fff001fefca = t415;
    *(uint8_t*)0x7fff001fefc9 = t416;
    *(uint64_t*)0x7fff001fefc8 = v7410;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t417;
    *(uint8_t*)0x7fff001fefc6 = t418;
    *(uint8_t*)0x7fff001fefc5 = t419;
    *(uint8_t*)0x7fff001fefc4 = t420;
    *(uint8_t*)0x7fff001fefc3 = t421;
    *(uint8_t*)0x7fff001fefc2 = t422;
    *(uint8_t*)0x7fff001fefc1 = t423;
    *(uint64_t*)0x7fff001fefc0 = v7466;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t424;
    *(uint8_t*)0x7fff001fefbe = t425;
    *(uint8_t*)0x7fff001fefbd = t426;
    *(uint8_t*)0x7fff001fefbc = t427;
    *(uint8_t*)0x7fff001fefbb = t428;
    *(uint8_t*)0x7fff001fefba = t429;
    *(uint8_t*)0x7fff001fefb9 = t430;
    *(uint64_t*)0x7fff001fefb8 = v7444;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7594;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v7594;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t438;
    *(uint8_t*)0xa7a9e26ed394751e = t438;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t439;
    *(uint8_t*)0xa7a9e26ed394751e = t439;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t440;
    *(uint8_t*)0xa7a9e26ed394751e = t440;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t441;
    *(uint8_t*)0xa7a9e26ed394751e = t441;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t442;
    *(uint8_t*)0xa7a9e26ed394751e = t442;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t443;
    *(uint8_t*)0xa7a9e26ed394751e = t443;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t444;
    *(uint8_t*)0xa7a9e26ed394751e = t444;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t445;
    *(uint8_t*)0xa7a9e26ed394751e = t445;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t446;
    *(uint8_t*)0xa7a9e26ed394751e = t446;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t447;
    *(uint8_t*)0xa7a9e26ed394751e = t447;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t448;
    *(uint8_t*)0xa7a9e26ed394751e = t448;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t449;
    *(uint8_t*)0xa7a9e26ed394751e = t449;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t450;
    *(uint8_t*)0xa7a9e26ed394751e = t450;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t451;
    *(uint8_t*)0xa7a9e26ed394751e = t451;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t452;
    *(uint8_t*)0xa7a9e26ed394751e = t452;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t453;
    *(uint8_t*)0xa7a9e26ed394751e = t453;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t454;
    *(uint8_t*)0xa7a9e26ed394751e = t454;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t455;
    *(uint8_t*)0xa7a9e26ed394751e = t455;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t456;
    *(uint8_t*)0xa7a9e26ed394751e = t456;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t457;
    *(uint8_t*)0xa7a9e26ed394751e = t457;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t458;
    *(uint8_t*)0xa7a9e26ed394751e = t458;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t459;
    *(uint8_t*)0xa7a9e26ed394751e = t459;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t460;
    *(uint8_t*)0xa7a9e26ed394751e = t460;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t461;
    *(uint8_t*)0xa7a9e26ed394751e = t461;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t462;
    *(uint8_t*)0xa7a9e26ed394751e = t462;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t463;
    *(uint8_t*)0xa7a9e26ed394751e = t463;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t464;
    *(uint8_t*)0xa7a9e26ed394751e = t464;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t465;
    *(uint8_t*)0xa7a9e26ed394751e = t465;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t466;
    *(uint8_t*)0xa7a9e26ed394751e = t466;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t467;
    *(uint8_t*)0xa7a9e26ed394751e = t467;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t468;
    *(uint8_t*)0xa7a9e26ed394751e = t468;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t469;
    *(uint8_t*)0xa7a9e26ed394751e = t469;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t470;
    *(uint8_t*)0xa7a9e26ed394751e = t470;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t471;
    *(uint8_t*)0xa7a9e26ed394751e = t471;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t472;
    *(uint8_t*)0xa7a9e26ed394751e = t472;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t473;
    *(uint8_t*)0xa7a9e26ed394751e = t473;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t474;
    *(uint8_t*)0xa7a9e26ed394751e = t474;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t475;
    *(uint8_t*)0xa7a9e26ed394751e = t475;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t476;
    *(uint8_t*)0xa7a9e26ed394751e = t476;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t477;
    *(uint8_t*)0xa7a9e26ed394751e = t477;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t478;
    *(uint8_t*)0xa7a9e26ed394751e = t478;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t479;
    *(uint8_t*)0xa7a9e26ed394751e = t479;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t480;
    *(uint8_t*)0xa7a9e26ed394751e = t480;
```
