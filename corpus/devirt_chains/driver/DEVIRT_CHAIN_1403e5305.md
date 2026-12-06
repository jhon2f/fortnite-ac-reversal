# Devirtualized pseudocode — chain driver_1403e5305

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e5305` |
| seed | `0xca19b6e0bfe4cc31` |
| insns_emulated | `4000` |
| expected_insns | `13906` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141015e70` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3673 |
| raw mem_writes | 2467 |
| stmts after lifting | 6140 |
| constant-only writes before fold | 4275 |
| constant-only writes after fold  | 4275 |
| byte-stores coalesced | 269 |
| stmts killed by DCE | 3166 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xd08924117bf35263
   rcx = 0x0
   rdx = 0xfffffffffffffd98
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fec90
   rip = 0x141015e77
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x1)
    t2 = (v4685 * v3626)
    t3 = (v4687 + v3397)
    t4 = (v4849 ^ v4845)
    t5 = (v4851 * v4845)
    t6 = (v4862 >> 0x3c)
    t7 = (v4871 >> 0x20)
    t8 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
    t9 = (v4889 ^ v4887)
   t10 = (v4893 * v4887)
   t11 = (v4904 >> 0x3c)
   t12 = (v4913 >> 0x20)
   t13 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
   t14 = (v4880 ^ v4858)
   t15 = (v4929 * v4845)
   t16 = (v4922 ^ v4900)
   t17 = (v4940 * v4887)
   t18 = (v4947 ^ v4936)
   t19 = (v4958 + v4951)
   t20 = (v4972 ^ v4970)
   t21 = (v4974 * v4970)
   t22 = (v4985 >> 0x3c)
   t23 = (v4994 >> 0x20)
   t24 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t25 = (v5003 ^ v4981)
   t26 = (v5010 * v4970)
   t27 = (v5017 ^ v4936)
   t28 = (v5028 ^ v5021)
   t29 = (v5039 ^ v5037)
   t30 = (v5041 * v5037)
   t31 = (v5052 >> 0x3c)
   t32 = (v5061 >> 0x20)
   t33 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
   t34 = (v5070 ^ v5048)
   t35 = (v5077 * v5037)
   t36 = (v5084 ^ v4936)
   t37 = (v5095 ^ v5088)
   t38 = (v5097 | v5030)
   t39 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t40 = (v5122 ^ v5120)
   t41 = (v5124 * v5120)
   t42 = (v5135 >> 0x3c)
   t43 = (v5144 >> 0x20)
   t44 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t45 = (v5153 ^ v5131)
   t46 = (v5160 * v5120)
   t47 = (v5167 ^ v4936)
   t48 = concat(0x0, ((v5186 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5192)
   t50 = (v4968 * v5193)
   t51 = (v9234 - v9236)
   t52 = (v9246 + v9238)
   t53 = (v9311 + v9236)
   t54 = (v9396 - v9315)
   t55 = concat(extract<63:8>(v9315), 0x1)
   t56 = (v10518 - v10499)
   t57 = (v10939 - v9315)
   t58 = (v10967 + v10959)
   t59 = (v11021 - v11013)
   t60 = (v11466 - v9315)
   t61 = (v11515 + v11507)
   t62 = (v11525 + v3405)
   t63 = (v11553 + v11551)
   t64 = (v11613 - v11611)
   t65 = (v11625 | v5193)
   t66 = (v11653 * v11615)
   t67 = (v11664 + v11611)
   t68 = (v13376 * v3457)
   t69 = (v13619 - v13621)
   t70 = (v13631 + v13621)
   t71 = (v13751 - v13753)
   t72 = (v13763 + v13753)
   t73 = (v13981 * v3613)
   t74 = (v14310 * v5193)
   t75 = (v14308 + v14329)
   t76 = zext<?>(v19342)
   t77 = (v19196 - v19345)
   t78 = (v19338 - v19345)
   t79 = (v19343 - v19345)
   t80 = (v19345 + v19355)
   t81 = (v19359 - v19355)
   t82 = (v19367 - v19355)
   t83 = (v19355 + v14329)
   t84 = (v19407 - v19399)
   t85 = (v19516 * v19518)
   t86 = (v19557 * v19539)
   t87 = (v19624 - v19626)
   t88 = (v19638 + v19626)
   t89 = (v19733 - v19735)
   t90 = (v19745 + v19735)
   t91 = (v19768 - v19770)
   t92 = (v19780 + v19770)
   t93 = concat(extract<63:8>(v21817), 0x0)
   t94 = (v22644 * v22646)
   t95 = (v22652 * v22646)
   t96 = (v22658 + v22654)
   t97 = (v22654 - v22668)
   t98 = (v22680 + v22672)
   t99 = (v22702 + v22694)
  t100 = (v22724 + v22716)
  t101 = (v22648 + v22605)
  t102 = (v22738 + v22668)
  t103 = (v22746 + v21570)
  t104 = (v22778 + v22770)
  t105 = (v23003 * v23001)
  t106 = (v23005 + v22096)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v3418)
  t192 = extract<55:48>(v3418)
  t193 = extract<47:40>(v3418)
  t194 = extract<39:32>(v3418)
  t195 = extract<31:24>(v3418)
  t196 = extract<23:16>(v3418)
  t197 = extract<15:8>(v3418)
  t198 = extract<63:56>(v3457)
  t199 = extract<55:48>(v3457)
  t200 = extract<47:40>(v3457)
  t201 = extract<39:32>(v3457)
  t202 = extract<31:24>(v3457)
  t203 = extract<23:16>(v3457)
  t204 = extract<15:8>(v3457)
  t205 = extract<63:56>(v3509)
  t206 = extract<55:48>(v3509)
  t207 = extract<47:40>(v3509)
  t208 = extract<39:32>(v3509)
  t209 = extract<31:24>(v3509)
  t210 = extract<23:16>(v3509)
  t211 = extract<15:8>(v3509)
  t212 = extract<63:56>(v3548)
  t213 = extract<55:48>(v3548)
  t214 = extract<47:40>(v3548)
  t215 = extract<39:32>(v3548)
  t216 = extract<31:24>(v3548)
  t217 = extract<23:16>(v3548)
  t218 = extract<15:8>(v3548)
  t219 = extract<63:56>(v3613)
  t220 = extract<55:48>(v3613)
  t221 = extract<47:40>(v3613)
  t222 = extract<39:32>(v3613)
  t223 = extract<31:24>(v3613)
  t224 = extract<23:16>(v3613)
  t225 = extract<15:8>(v3613)
  t226 = extract<63:56>(v3626)
  t227 = extract<55:48>(v3626)
  t228 = extract<47:40>(v3626)
  t229 = extract<39:32>(v3626)
  t230 = extract<31:24>(v3626)
  t231 = extract<23:16>(v3626)
  t232 = extract<15:8>(v3626)
  t233 = extract<63:56>(v3639)
  t234 = extract<55:48>(v3639)
  t235 = extract<47:40>(v3639)
  t236 = extract<39:32>(v3639)
  t237 = extract<31:24>(v3639)
  t238 = extract<23:16>(v3639)
  t239 = extract<15:8>(v3639)
  t240 = extract<63:56>(v3678)
  t241 = extract<55:48>(v3678)
  t242 = extract<47:40>(v3678)
  t243 = extract<39:32>(v3678)
  t244 = extract<31:24>(v3678)
  t245 = extract<23:16>(v3678)
  t246 = extract<15:8>(v3678)
  t247 = extract<63:56>(v3691)
  t248 = extract<55:48>(v3691)
  t249 = extract<47:40>(v3691)
  t250 = extract<39:32>(v3691)
  t251 = extract<31:24>(v3691)
  t252 = extract<23:16>(v3691)
  t253 = extract<15:8>(v3691)
  t254 = extract<63:56>(v4693)
  t255 = extract<55:48>(v4693)
  t256 = extract<47:40>(v4693)
  t257 = extract<39:32>(v4693)
  t258 = extract<31:24>(v4693)
  t259 = extract<23:16>(v4693)
  t260 = extract<15:8>(v4693)
  t261 = (v5171 - v5178)
  t262 = (extract<31:0>(v5190) & extract<31:0>(v5118))
  t263 = extract<63:56>(v5193)
  t264 = extract<55:48>(v5193)
  t265 = extract<47:40>(v5193)
  t266 = extract<39:32>(v5193)
  t267 = extract<31:24>(v5192)
  t268 = extract<23:16>(v5192)
  t269 = extract<15:8>(v5192)
  t270 = extract<63:56>(v5215)
  t271 = extract<55:48>(v5215)
  t272 = extract<47:40>(v5215)
  t273 = extract<39:32>(v5215)
  t274 = extract<31:24>(v5215)
  t275 = extract<23:16>(v5215)
  t276 = extract<15:8>(v5215)
  t277 = extract<63:56>(v9315)
  t278 = extract<55:48>(v9315)
  t279 = extract<47:40>(v9315)
  t280 = extract<39:32>(v9315)
  t281 = extract<31:24>(v9315)
  t282 = extract<23:16>(v9315)
  t283 = extract<15:8>(v9315)
  t284 = extract<63:56>(v10499)
  t285 = extract<55:48>(v10499)
  t286 = extract<47:40>(v10499)
  t287 = extract<39:32>(v10499)
  t288 = extract<31:24>(v10499)
  t289 = extract<23:16>(v10499)
  t290 = extract<15:8>(v10499)
  t291 = extract<63:56>(v11574)
  t292 = extract<55:48>(v11574)
  t293 = extract<47:40>(v11574)
  t294 = extract<39:32>(v11574)
  t295 = extract<31:24>(v11574)
  t296 = extract<23:16>(v11574)
  t297 = extract<15:8>(v11574)
  t298 = extract<63:56>(v11771)
  t299 = extract<55:48>(v11771)
  t300 = extract<47:40>(v11771)
  t301 = extract<39:32>(v11771)
  t302 = extract<31:24>(v11771)
  t303 = extract<23:16>(v11771)
  t304 = extract<15:8>(v11771)
  t305 = extract<63:56>(v13384)
  t306 = extract<55:48>(v13384)
  t307 = extract<47:40>(v13384)
  t308 = extract<39:32>(v13384)
  t309 = extract<31:24>(v13384)
  t310 = extract<23:16>(v13384)
  t311 = extract<15:8>(v13384)
  t312 = extract<63:56>(v13648)
  t313 = extract<55:48>(v13648)
  t314 = extract<47:40>(v13648)
  t315 = extract<39:32>(v13648)
  t316 = extract<31:24>(v13648)
  t317 = extract<23:16>(v13648)
  t318 = extract<15:8>(v13648)
  t319 = extract<63:56>(v13767)
  t320 = extract<55:48>(v13767)
  t321 = extract<47:40>(v13767)
  t322 = extract<39:32>(v13767)
  t323 = extract<31:24>(v13767)
  t324 = extract<23:16>(v13767)
  t325 = extract<15:8>(v13767)
  t326 = extract<63:56>(v14074)
  t327 = extract<55:48>(v14074)
  t328 = extract<47:40>(v14074)
  t329 = extract<39:32>(v14074)
  t330 = extract<31:24>(v14074)
  t331 = extract<23:16>(v14074)
  t332 = extract<15:8>(v14074)
  t333 = extract<63:56>(v14329)
  t334 = extract<55:48>(v14329)
  t335 = extract<47:40>(v14329)
  t336 = extract<39:32>(v14329)
  t337 = extract<31:24>(v14329)
  t338 = extract<23:16>(v14329)
  t339 = extract<15:8>(v14329)
  t340 = extract<63:56>(v14344)
  t341 = extract<55:48>(v14344)
  t342 = extract<47:40>(v14344)
  t343 = extract<39:32>(v14344)
  t344 = extract<31:24>(v14344)
  t345 = extract<23:16>(v14344)
  t346 = extract<15:8>(v14344)
  t347 = extract<31:0>(v3509)
  t348 = extract<63:56>(v19495)
  t349 = extract<55:48>(v19495)
  t350 = extract<47:40>(v19495)
  t351 = extract<39:32>(v19495)
  t352 = extract<31:24>(v19495)
  t353 = extract<23:16>(v19495)
  t354 = extract<15:8>(v19495)
  t355 = extract<63:56>(v19605)
  t356 = extract<55:48>(v19605)
  t357 = extract<47:40>(v19605)
  t358 = extract<39:32>(v19605)
  t359 = extract<31:24>(v19605)
  t360 = extract<23:16>(v19605)
  t361 = extract<15:8>(v19605)
  t362 = extract<63:56>(v19642)
  t363 = extract<55:48>(v19642)
  t364 = extract<47:40>(v19642)
  t365 = extract<39:32>(v19642)
  t366 = extract<31:24>(v19642)
  t367 = extract<23:16>(v19642)
  t368 = extract<15:8>(v19642)
  t369 = extract<63:56>(v19749)
  t370 = extract<55:48>(v19749)
  t371 = extract<47:40>(v19749)
  t372 = extract<39:32>(v19749)
  t373 = extract<31:24>(v19749)
  t374 = extract<23:16>(v19749)
  t375 = extract<15:8>(v19749)
  t376 = extract<63:56>(v19784)
  t377 = extract<55:48>(v19784)
  t378 = extract<47:40>(v19784)
  t379 = extract<39:32>(v19784)
  t380 = extract<31:24>(v19784)
  t381 = extract<23:16>(v19784)
  t382 = extract<15:8>(v19784)
  t383 = extract<63:56>(v21570)
  t384 = extract<55:48>(v21570)
  t385 = extract<47:40>(v21570)
  t386 = extract<39:32>(v21570)
  t387 = extract<31:24>(v21570)
  t388 = extract<23:16>(v21570)
  t389 = extract<15:8>(v21570)
  t390 = extract<63:56>(v21583)
  t391 = extract<55:48>(v21583)
  t392 = extract<47:40>(v21583)
  t393 = extract<39:32>(v21583)
  t394 = extract<31:24>(v21583)
  t395 = extract<23:16>(v21583)
  t396 = extract<15:8>(v21583)
  t397 = extract<63:56>(v21622)
  t398 = extract<55:48>(v21622)
  t399 = extract<47:40>(v21622)
  t400 = extract<39:32>(v21622)
  t401 = extract<31:24>(v21622)
  t402 = extract<23:16>(v21622)
  t403 = extract<15:8>(v21622)
  t404 = extract<63:56>(v21674)
  t405 = extract<55:48>(v21674)
  t406 = extract<47:40>(v21674)
  t407 = extract<39:32>(v21674)
  t408 = extract<31:24>(v21674)
  t409 = extract<23:16>(v21674)
  t410 = extract<15:8>(v21674)
  t411 = extract<63:56>(v21713)
  t412 = extract<55:48>(v21713)
  t413 = extract<47:40>(v21713)
  t414 = extract<39:32>(v21713)
  t415 = extract<31:24>(v21713)
  t416 = extract<23:16>(v21713)
  t417 = extract<15:8>(v21713)
  t418 = extract<63:56>(v21778)
  t419 = extract<55:48>(v21778)
  t420 = extract<47:40>(v21778)
  t421 = extract<39:32>(v21778)
  t422 = extract<31:24>(v21778)
  t423 = extract<23:16>(v21778)
  t424 = extract<15:8>(v21778)
  t425 = extract<63:56>(v21791)
  t426 = extract<55:48>(v21791)
  t427 = extract<47:40>(v21791)
  t428 = extract<39:32>(v21791)
  t429 = extract<31:24>(v21791)
  t430 = extract<23:16>(v21791)
  t431 = extract<15:8>(v21791)
  t432 = extract<63:56>(v21804)
  t433 = extract<55:48>(v21804)
  t434 = extract<47:40>(v21804)
  t435 = extract<39:32>(v21804)
  t436 = extract<31:24>(v21804)
  t437 = extract<23:16>(v21804)
  t438 = extract<15:8>(v21804)
  t439 = extract<63:56>(v21817)
  t440 = extract<55:48>(v21817)
  t441 = extract<47:40>(v21817)
  t442 = extract<39:32>(v21817)
  t443 = extract<31:24>(v21817)
  t444 = extract<23:16>(v21817)
  t445 = extract<15:8>(v21817)
  t446 = extract<63:56>(v22096)
  t447 = extract<55:48>(v22096)
  t448 = extract<47:40>(v22096)
  t449 = extract<39:32>(v22096)
  t450 = extract<31:24>(v22096)
  t451 = extract<23:16>(v22096)
  t452 = extract<15:8>(v22096)
  t453 = extract<63:56>(v22125)
  t454 = extract<55:48>(v22125)
  t455 = extract<47:40>(v22125)
  t456 = extract<39:32>(v22125)
  t457 = extract<31:24>(v22125)
  t458 = extract<23:16>(v22125)
  t459 = extract<15:8>(v22125)
  t460 = extract<63:56>(v22804)
  t461 = extract<55:48>(v22804)
  t462 = extract<47:40>(v22804)
  t463 = extract<39:32>(v22804)
  t464 = extract<31:24>(v22804)
  t465 = extract<23:16>(v22804)
  t466 = extract<15:8>(v22804)
  t467 = extract<63:56>(v22831)
  t468 = extract<55:48>(v22831)
  t469 = extract<47:40>(v22831)
  t470 = extract<39:32>(v22831)
  t471 = extract<31:24>(v22831)
  t472 = extract<23:16>(v22831)
  t473 = extract<15:8>(v22831)
  t474 = extract<63:56>(v23009)
  t475 = extract<55:48>(v23009)
  t476 = extract<47:40>(v23009)
  t477 = extract<39:32>(v23009)
  t478 = extract<31:24>(v23009)
  t479 = extract<23:16>(v23009)
  t480 = extract<15:8>(v23009)
  t481 = extract<63:56>(v23028)
  t482 = extract<55:48>(v23028)
  t483 = extract<47:40>(v23028)
  t484 = extract<39:32>(v23028)
  t485 = extract<31:24>(v23028)
  t486 = extract<23:16>(v23028)
  t487 = extract<15:8>(v23028)
  t488 = extract<63:56>(v23041)
  t489 = extract<55:48>(v23041)
  t490 = extract<47:40>(v23041)
  t491 = extract<39:32>(v23041)
  t492 = extract<31:24>(v23041)
  t493 = extract<23:16>(v23041)
  t494 = extract<15:8>(v23041)
  t495 = extract<63:56>(v23093)
  t496 = extract<55:48>(v23093)
  t497 = extract<47:40>(v23093)
  t498 = extract<39:32>(v23093)
  t499 = extract<31:24>(v23093)
  t500 = extract<23:16>(v23093)
  t501 = extract<15:8>(v23093)
  t502 = extract<63:56>(v23119)
  t503 = extract<55:48>(v23119)
  t504 = extract<47:40>(v23119)
  t505 = extract<39:32>(v23119)
  t506 = extract<31:24>(v23119)
  t507 = extract<23:16>(v23119)
  t508 = extract<15:8>(v23119)
  t509 = extract<63:56>(v23132)
  t510 = extract<55:48>(v23132)
  t511 = extract<47:40>(v23132)
  t512 = extract<39:32>(v23132)
  t513 = extract<31:24>(v23132)
  t514 = extract<23:16>(v23132)
  t515 = extract<15:8>(v23132)
  t516 = extract<63:56>(v23145)
  t517 = extract<55:48>(v23145)
  t518 = extract<47:40>(v23145)
  t519 = extract<39:32>(v23145)
  t520 = extract<31:24>(v23145)
  t521 = extract<23:16>(v23145)
  t522 = extract<15:8>(v23145)
  t523 = extract<63:56>(v23160)
  t524 = extract<55:48>(v23160)
  t525 = extract<47:40>(v23160)
  t526 = extract<39:32>(v23160)
  t527 = extract<31:24>(v23160)
  t528 = extract<23:16>(v23160)
  t529 = extract<15:8>(v23160)
  t530 = extract<63:56>(v23173)
  t531 = extract<55:48>(v23173)
  t532 = extract<47:40>(v23173)
  t533 = extract<39:32>(v23173)
  t534 = extract<31:24>(v23173)
  t535 = extract<23:16>(v23173)
  t536 = extract<15:8>(v23173)
  t537 = extract<63:56>(v23212)
  t538 = extract<55:48>(v23212)
  t539 = extract<47:40>(v23212)
  t540 = extract<39:32>(v23212)
  t541 = extract<31:24>(v23212)
  t542 = extract<23:16>(v23212)
  t543 = extract<15:8>(v23212)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14140c1eb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ebcb0: mov rbp, rsp
    rbp = v2770;

    // 0x1410ebcba: mov r13, r12
    r13 = v2673;

    // 0x1410ebcbd: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1410ebcc5: mov rdi, qword ptr [r13 + 0x198]
    rdi = v2731;

    // 0x1410ebced: setb r9b
    r9 = t1;

    // 0x1410ebd0a: mov r8, rdx
    r8 = v2845;

    // 0x1410ebd4e: mov rcx, r15
    rcx = v2909;

    // 0x1410ebd61: imul r10, rdx
    r10 = v2929;

    // 0x1410ebd99: sub rcx, rax
    rcx = v2989;

    // 0x1410ebda9: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x1410ebdb7: add r10, rax
    r10 = v3021;

    // 0x1410ebdba: add r10, rdx
    r10 = v3029;

    // 0x1410ebdbd: mov rsi, r11
    rsi = v3015;

    // 0x1410ebdce: mov rax, rsi
    rax = v3047;

    // 0x1410ebdd4: mov rcx, rax
    rcx = v3058;

    // 0x1410ebded: mov rax, r11
    rax = v3015;

    // 0x1410ebe0b: add rax, rcx
    rax = v3063;

    // 0x1410ebe1d: add rsi, rsi
    rsi = v3149;

    // 0x1410ebe2a: lea rcx, [rax + r11]
    rcx = v3164;

    // 0x1410ebe2e: mov rbx, rcx
    rbx = v3166;

    // 0x1410ebe31: sub rcx, rsi
    rcx = v3166;

    // 0x1410ebe37: mov rsi, rax
    rsi = v3131;

    // 0x1410ebea6: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1410ebeba: sub rdx, rcx
    rdx = v3357;

    // 0x1410ebeca: add rcx, rsi
    rcx = v3278;

    // 0x1410ebecd: mov r11, r8
    r11 = v2847;

    // 0x1410ebed4: add rax, rcx
    rax = v3383;

    // 0x1410ebed7: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1410ebee2: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1410ebf03: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1410ebf2f: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x1410ebf50: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x1410ebf96: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x1410ebfa4: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x1410ebfb2: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1410ebfdc: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x1410ebfea: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x1410ec04b: mov rax, r15
    rax = v2909;

    // 0x1410ec05e: or r9b, r11b
    r9 = t1;

    // 0x1410ec065: imul rdx, r8
    rdx = v3790;

    // 0x1410ec079: movdqu xmm0, xmmword ptr [rdx + rcx]
    zmm0 = 0x74ed77ed19d351b;

    // 0x1410ec08b: mov rdx, r15
    rdx = v2909;

    // 0x1410ec09e: imul rsi, r8
    rsi = v3852;

    // 0x1410ec0c4: mov rdx, r15
    rdx = v2909;

    // 0x1410ec0d7: imul rsi, r8
    rsi = v3905;

    // 0x1410ec0f0: mov rcx, r12
    rcx = v2794;

    // 0x1410ec11a: mov rax, qword ptr [rbp - 0x40]
    rax = v2885;

    // 0x1410ec11e: imul rsi, rax
    rsi = v3968;

    // 0x1410ec146: add r9, rsi
    r9 = v3978;

    // 0x1410ec172: mov rsi, r15
    rsi = v2909;

    // 0x1410ec19f: add rdx, r9
    rdx = v4093;

    // 0x1410ec1c4: mov r9, r15
    r9 = v2909;

    // 0x1410ec1de: add rdx, r10
    rdx = v4183;

    // 0x1410ec21e: imul rsi, rax
    rsi = v4229;

    // 0x1410ec222: mov rbx, rax
    rbx = v3976;

    // 0x1410ec239: add rcx, rsi
    rcx = v4254;

    // 0x1410ec24e: movdqu xmm4, xmmword ptr [rcx + rdx]
    zmm4 = 0x0;

    // 0x1410ec260: mov rdx, r15
    rdx = v2909;

    // 0x1410ec276: imul rsi, r8
    rsi = v4335;

    // 0x1410ec287: mov rcx, qword ptr [rdx + rcx]
    rcx = v3397;

    // 0x1410ec29f: mov rdx, r15
    rdx = v2909;

    // 0x1410ec2b5: imul rsi, r8
    rsi = v4399;

    // 0x1410ec2c6: mov rcx, qword ptr [rdx + rcx]
    rcx = v3397;

    // 0x1410ec2de: mov rdx, r15
    rdx = v2909;

    // 0x1410ec2f4: imul rsi, r8
    rsi = v4463;

    // 0x1410ec305: mov rcx, qword ptr [rdx + rcx]
    rcx = v3397;

    // 0x1410ec31d: mov rdx, r15
    rdx = v2909;

    // 0x1410ec333: imul rsi, r8
    rsi = v4527;

    // 0x1410ec344: mov rax, qword ptr [rdx + rcx]
    rax = v3397;

    // 0x1410ec35c: mov rdx, r15
    rdx = v2909;

    // 0x1410ec372: imul rsi, r8
    rsi = v4591;

    // 0x1410ec383: mov rax, qword ptr [rdx + rcx]
    rax = v3397;

    // 0x1410ec39b: mov rdx, r15
    rdx = v2909;

    // 0x1410ec3b1: imul rsi, r8
    rsi = v4655;

    // 0x1410ec3c6: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t2;

    // 0x1410ec3d8: add rsi, qword ptr [rdx + rcx]
    rsi = t3;

    // 0x1410ec3f0: mov rcx, r15
    rcx = v2909;

    // 0x1410ec406: mov r11, rdi
    r11 = v2796;

    // 0x1410ec416: mov rsi, rdx
    rsi = v4769;

    // 0x1410ec426: imul rdx, r8
    rdx = v4781;

    // 0x1410ec43e: imul rcx, r8
    rcx = v4814;

    // 0x1410ec456: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3691;

    // 0x1410ec45d: mov rsi, r9
    rsi = v4847;

    // 0x1410ec460: xor rsi, rdx
    rsi = t4;

    // 0x1410ec463: imul rsi, rdx
    rsi = t5;

    // 0x1410ec467: mov rcx, rsi
    rcx = v4858;

    // 0x1410ec46a: shr rcx, 0x3c
    rcx = t6;

    // 0x1410ec46e: mov rax, rsi
    rax = v4858;

    // 0x1410ec471: shr rax, 0x20
    rax = t7;

    // 0x1410ec475: shr rax, cl
    rax = t8;

    // 0x1410ec482: mov r8, r9
    r8 = v4847;

    // 0x1410ec485: mov r10, r9
    r10 = v4847;

    // 0x1410ec488: xor r8, rdi
    r8 = t9;

    // 0x1410ec48b: imul r8, rdi
    r8 = t10;

    // 0x1410ec48f: mov rcx, r8
    rcx = v4900;

    // 0x1410ec492: shr rcx, 0x3c
    rcx = t11;

    // 0x1410ec496: mov r9, r8
    r9 = v4900;

    // 0x1410ec499: shr r9, 0x20
    r9 = t12;

    // 0x1410ec49d: shr r9, cl
    r9 = t13;

    // 0x1410ec4a0: xor rax, rsi
    rax = t14;

    // 0x1410ec4a3: imul rax, rdx
    rax = t15;

    // 0x1410ec4a7: xor r9, r8
    r9 = t16;

    // 0x1410ec4aa: imul r9, rdi
    r9 = t17;

    // 0x1410ec4ae: xor r9, rax
    r9 = t18;

    // 0x1410ec4bb: add rcx, r9
    rcx = t19;

    // 0x1410ec4be: mov r9, rcx
    r9 = v4960;

    // 0x1410ec4cb: mov rsi, r10
    rsi = v4891;

    // 0x1410ec4ce: xor rsi, rdx
    rsi = t20;

    // 0x1410ec4d1: imul rsi, rdx
    rsi = t21;

    // 0x1410ec4d5: mov rcx, rsi
    rcx = v4981;

    // 0x1410ec4d8: shr rcx, 0x3c
    rcx = t22;

    // 0x1410ec4dc: mov rdi, rsi
    rdi = v4981;

    // 0x1410ec4df: shr rdi, 0x20
    rdi = t23;

    // 0x1410ec4e3: shr rdi, cl
    rdi = t24;

    // 0x1410ec4e6: xor rdi, rsi
    rdi = t25;

    // 0x1410ec4e9: imul rdi, rdx
    rdi = t26;

    // 0x1410ec4ed: xor rdi, rax
    rdi = t27;

    // 0x1410ec4fa: xor rsi, rdi
    rsi = t28;

    // 0x1410ec507: mov rdi, r10
    rdi = v4891;

    // 0x1410ec50a: xor rdi, rdx
    rdi = t29;

    // 0x1410ec50d: imul rdi, rdx
    rdi = t30;

    // 0x1410ec511: mov rcx, rdi
    rcx = v5048;

    // 0x1410ec514: shr rcx, 0x3c
    rcx = t31;

    // 0x1410ec518: mov r8, rdi
    r8 = v5048;

    // 0x1410ec51b: shr r8, 0x20
    r8 = t32;

    // 0x1410ec51f: shr r8, cl
    r8 = t33;

    // 0x1410ec522: xor r8, rdi
    r8 = t34;

    // 0x1410ec525: imul r8, rdx
    r8 = t35;

    // 0x1410ec529: xor r8, rax
    r8 = t36;

    // 0x1410ec536: xor rcx, r8
    rcx = t37;

    // 0x1410ec53b: or rcx, rsi
    rcx = t38;

    // 0x1410ec53e: sete dl
    rdx = t39;

    // 0x1410ec54b: mov rdi, r10
    rdi = v4891;

    // 0x1410ec54e: xor rdi, rsi
    rdi = t40;

    // 0x1410ec551: imul rdi, rsi
    rdi = t41;

    // 0x1410ec555: mov rcx, rdi
    rcx = v5131;

    // 0x1410ec558: shr rcx, 0x3c
    rcx = t42;

    // 0x1410ec55c: mov r8, rdi
    r8 = v5131;

    // 0x1410ec55f: shr r8, 0x20
    r8 = t43;

    // 0x1410ec563: shr r8, cl
    r8 = t44;

    // 0x1410ec566: xor r8, rdi
    r8 = t45;

    // 0x1410ec569: imul r8, rsi
    r8 = t46;

    // 0x1410ec56d: xor r8, rax
    r8 = t47;

    // 0x1410ec582: sete al
    rax = t48;

    // 0x1410ec585: and eax, edx
    rax = t49;

    // 0x1410ec58e: pshufd xmm5, xmm3, 0xee
    zmm5 = 0x0;

    // 0x1410ec593: pshufd xmm6, xmm4, 0xee
    zmm6 = 0x0;

    // 0x1410ec598: imul r9, rax
    r9 = t50;

    // 0x1410ec5ce: mov r11, rcx
    r11 = v5283;

    // 0x1410ec606: mov rax, r11
    rax = v5287;

    // 0x1410ec613: mov r8, r15
    r8 = v5305;

    // 0x1410ec63a: mov rax, r11
    rax = v5287;

    // 0x1410ec641: mov r9, r15
    r9 = v5305;

    // 0x1410ec670: mov rsi, r15
    rsi = v5305;

    // 0x1410ec677: mov r8, r11
    r8 = v5287;

    // 0x1410ec69f: mov rsi, r15
    rsi = v5305;

    // 0x1410ec6a6: mov r9, r11
    r9 = v5287;

    // 0x1410ec6dd: mov rsi, r12
    rsi = v5254;

    // 0x1410ec6e4: mov r8, r14
    r8 = v5243;

    // 0x1410ec70c: mov rsi, r12
    rsi = v5254;

    // 0x1410ec713: mov r9, r14
    r9 = v5243;

    // 0x1410ec753: mov rax, rsi
    rax = v5943;

    // 0x1410ec75a: or rdi, rax
    rdi = v5947;

    // 0x1410ec79e: or rdi, rax
    rdi = v6058;

    // 0x1410ec7a1: mov rcx, r11
    rcx = v5287;

    // 0x1410ec7a8: mov rax, r15
    rax = v5305;

    // 0x1410ec7b4: mov rcx, rsi
    rcx = v6107;

    // 0x1410ec7c8: or rdi, rcx
    rdi = v6111;

    // 0x1410ec7cf: mov rcx, r11
    rcx = v5287;

    // 0x1410ec7d6: mov rdx, r15
    rdx = v5305;

    // 0x1410ec810: or rdi, rax
    rdi = v6238;

    // 0x1410ec813: mov rcx, r12
    rcx = v5254;

    // 0x1410ec81a: mov rdx, r14
    rdx = v5243;

    // 0x1410ec829: mov rcx, r8
    rcx = v6289;

    // 0x1410ec83d: or rdi, rcx
    rdi = v6293;

    // 0x1410ec847: mov rcx, r12
    rcx = v5254;

    // 0x1410ec84e: mov rsi, r14
    rsi = v5243;

    // 0x1410ec88a: or rdi, rax
    rdi = v6427;

    // 0x1410ec88d: mov rax, r14
    rax = v5243;

    // 0x1410ec89b: mov rcx, r12
    rcx = v5254;

    // 0x1410ec8a7: mov rax, rdx
    rax = v6487;

    // 0x1410ec8aa: mov r8, rdx
    r8 = v6487;

    // 0x1410ec8be: or rdi, rax
    rdi = v6493;

    // 0x1410ec8c1: mov rsi, r11
    rsi = v5287;

    // 0x1410ec8c8: mov r9, r15
    r9 = v5305;

    // 0x1410ec8dc: mov rdx, r11
    rdx = v5287;

    // 0x1410ec8df: mov r14, r11
    r14 = v5287;

    // 0x1410ec8e6: mov r11, r12
    r11 = v5254;

    // 0x1410ec8ed: mov r10, r15
    r10 = v5305;

    // 0x1410ec92a: or rdi, rax
    rdi = v6660;

    // 0x1410ec937: mov r11, rdi
    r11 = v6676;

    // 0x1410ec93a: xor r11, rax
    r11 = v6683;

    // 0x1410ec941: mov rcx, r11
    rcx = v6694;

    // 0x1410ec948: mov r8, r11
    r8 = v6694;

    // 0x1410ec959: mov rbx, r8
    rbx = v6730;

    // 0x1410ec966: mov r11, rdi
    r11 = v6676;

    // 0x1410ec969: xor r11, rax
    r11 = v6736;

    // 0x1410ec970: mov rcx, r11
    rcx = v6747;

    // 0x1410ec977: mov r8, r11
    r8 = v6747;

    // 0x1410ec9f4: mov rax, r14
    rax = v6560;

    // 0x1410ec9fb: mov rdx, r15
    rdx = v5305;

    // 0x1410eca2e: mov r9, qword ptr [rbp - 0x198]
    r9 = v4137;

    // 0x1410eca4c: mov r8, rsi
    r8 = v7137;

    // 0x1410ecaa9: mov r8, r9
    r8 = v7105;

    // 0x1410ecabf: mov rsi, rdx
    rsi = v7332;

    // 0x1410ecade: mov r14, r9
    r14 = v7105;

    // 0x1410ecb22: mov r9, r11
    r9 = v7487;

    // 0x1410ecb25: xor r9, rax
    r9 = v7494;

    // 0x1410ecb2c: mov rcx, r9
    rcx = v7505;

    // 0x1410ecb33: mov rsi, r9
    rsi = v7505;

    // 0x1410ecb47: mov rbx, r11
    rbx = v7487;

    // 0x1410ecb4a: xor rbx, r10
    rbx = v7534;

    // 0x1410ecb51: mov rcx, rbx
    rcx = v7545;

    // 0x1410ecb58: mov rdx, rbx
    rdx = v7545;

    // 0x1410ecb7e: mov rdx, r14
    rdx = v7389;

    // 0x1410ecbbf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5243;

    // 0x1410ecbd2: mov r8, r12
    r8 = v5254;

    // 0x1410ecbfa: mov rax, rsi
    rax = v7759;

    // 0x1410ecc01: mov rcx, r12
    rcx = v5254;

    // 0x1410ecc33: mov r10, rsi
    r10 = v7759;

    // 0x1410ecc67: mov rax, qword ptr [rbp - 0x60]
    rax = v6560;

    // 0x1410eccc9: mov r8, qword ptr [rbp - 0x60]
    r8 = v6560;

    // 0x1410ecd3d: mov rcx, rsi
    rcx = v8386;

    // 0x1410ecd44: or rbx, rcx
    rbx = v8390;

    // 0x1410ecd86: or rbx, rax
    rbx = v8506;

    // 0x1410ecd89: mov r14, qword ptr [rbp - 0x198]
    r14 = v4137;

    // 0x1410ecda8: mov rcx, r8
    rcx = v8552;

    // 0x1410ecdbc: or rbx, rcx
    rbx = v8556;

    // 0x1410ece06: or rbx, rax
    rbx = v8699;

    // 0x1410ece16: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v5254;

    // 0x1410ece1d: mov rax, r8
    rax = v8722;

    // 0x1410ece24: mov r10, qword ptr [rbp - 0x88]
    r10 = v5243;

    // 0x1410ece2b: mov rcx, r10
    rcx = v8733;

    // 0x1410ece3a: mov rax, r9
    rax = v8754;

    // 0x1410ece41: or rbx, rax
    rbx = v8758;

    // 0x1410ece4c: mov rax, r8
    rax = v8722;

    // 0x1410ece53: mov rsi, r10
    rsi = v8733;

    // 0x1410ece8d: or rbx, rax
    rbx = v8892;

    // 0x1410ece9d: mov rsi, r10
    rsi = v8733;

    // 0x1410ecea5: mov rdx, r8
    rdx = v8722;

    // 0x1410eceb3: mov rax, r9
    rax = v8945;

    // 0x1410ecec1: or rbx, rax
    rbx = v8960;

    // 0x1410ecf03: or rbx, rax
    rbx = v9080;

    // 0x1410ecf10: mov rdx, rbx
    rdx = v9087;

    // 0x1410ecf13: xor rdx, rax
    rdx = v9094;

    // 0x1410ecf1a: mov rcx, rdx
    rcx = v9105;

    // 0x1410ecf21: mov r15, rdx
    r15 = v9105;

    // 0x1410ecf3c: mov rdx, rbx
    rdx = v9087;

    // 0x1410ecf3f: xor rdx, rax
    rdx = v9145;

    // 0x1410ecf46: mov rcx, rdx
    rcx = v9156;

    // 0x1410ecf4d: mov rsi, rdx
    rsi = v9156;

    // 0x1410ecf76: mov rax, rsi
    rax = v9215;

    // 0x1410ecf79: mov r9, qword ptr [rbp - 0x20]
    r9 = v5215;

    // 0x1410ecf7d: sub rax, r9
    rax = t51;

    // 0x1410ecf8a: add rcx, rax
    rcx = t52;

    // 0x1410ecf8d: mov r10, rcx
    r10 = v9248;

    // 0x1410ecf9a: mov rsi, r14
    rsi = v8520;

    // 0x1410ecf9d: xor rsi, rax
    rsi = v9258;

    // 0x1410ecfa4: mov rcx, rsi
    rcx = v9269;

    // 0x1410ecfab: mov rdx, rsi
    rdx = v9269;

    // 0x1410ecfc0: imul r10, rcx
    r10 = v9256;

    // 0x1410ecfc4: add r10, r9
    r10 = t53;

    // 0x1410ecfdc: mov rsi, r14
    rsi = v8520;

    // 0x1410ecfdf: xor rsi, rax
    rsi = v9345;

    // 0x1410ecfe6: mov rcx, rsi
    rcx = v9356;

    // 0x1410ecfed: mov r8, rsi
    r8 = v9356;

    // 0x1410ed008: sub r13, r10
    r13 = t54;

    // 0x1410ed01b: setne r10b
    r10 = t55;

    // 0x1410ed02d: mov rsi, r14
    rsi = v8520;

    // 0x1410ed030: xor rsi, rax
    rsi = v9429;

    // 0x1410ed037: mov rcx, rsi
    rcx = v9440;

    // 0x1410ed03e: mov r8, rsi
    r8 = v9440;

    // 0x1410ed071: mov rsi, r14
    rsi = v8520;

    // 0x1410ed074: xor rsi, rax
    rsi = v9503;

    // 0x1410ed07b: mov rcx, rsi
    rcx = v9514;

    // 0x1410ed082: mov r8, rsi
    r8 = v9514;

    // 0x1410ed0b8: mov rsi, r11
    rsi = v7487;

    // 0x1410ed0bb: xor rsi, rax
    rsi = v9584;

    // 0x1410ed0c2: mov rcx, rsi
    rcx = v9595;

    // 0x1410ed0c9: mov r9, rsi
    r9 = v9595;

    // 0x1410ed0da: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7592;

    // 0x1410ed0f8: mov rsi, r11
    rsi = v7487;

    // 0x1410ed0fb: xor rsi, r9
    rsi = v9653;

    // 0x1410ed102: mov rcx, rsi
    rcx = v9664;

    // 0x1410ed109: mov r10, rsi
    r10 = v9664;

    // 0x1410ed134: xor r11, rax
    r11 = v9720;

    // 0x1410ed13b: mov rcx, r11
    rcx = v9729;

    // 0x1410ed142: mov rsi, r11
    rsi = v9729;

    // 0x1410ed16d: mov r10, rbx
    r10 = v9087;

    // 0x1410ed170: xor r10, rsi
    r10 = v9785;

    // 0x1410ed177: mov rcx, r10
    rcx = v9796;

    // 0x1410ed17e: mov r11, r10
    r11 = v9796;

    // 0x1410ed1ae: or r9, r8
    r9 = v9646;

    // 0x1410ed1b1: or r9, rax
    r9 = v9778;

    // 0x1410ed1c6: mov rsi, rdi
    rsi = v6676;

    // 0x1410ed1c9: xor rsi, rax
    rsi = v9893;

    // 0x1410ed1d0: mov rcx, rsi
    rcx = v9904;

    // 0x1410ed1d7: mov r8, rsi
    r8 = v9904;

    // 0x1410ed1ee: mov r14, qword ptr [rbp - 0x38]
    r14 = v6783;

    // 0x1410ed214: mov r8, rbx
    r8 = v9087;

    // 0x1410ed217: xor r8, rax
    r8 = v9978;

    // 0x1410ed21e: mov rcx, r8
    rcx = v9989;

    // 0x1410ed225: mov r9, r8
    r9 = v9989;

    // 0x1410ed258: xor rbx, r8
    rbx = v10052;

    // 0x1410ed25f: mov rcx, rbx
    rcx = v10061;

    // 0x1410ed266: mov rax, rbx
    rax = v10061;

    // 0x1410ed297: mov r8, rdi
    r8 = v6676;

    // 0x1410ed29a: xor r8, rax
    r8 = v10124;

    // 0x1410ed2a1: mov rcx, r8
    rcx = v10135;

    // 0x1410ed2a8: mov r9, r8
    r9 = v10135;

    // 0x1410ed2db: xor rdi, rax
    rdi = v10192;

    // 0x1410ed2e2: mov rcx, rdi
    rcx = v10207;

    // 0x1410ed2e9: mov r8, rdi
    r8 = v10207;

    // 0x1410ed330: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x1410ed339: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2866;

    // 0x1410ed355: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4793;

    // 0x1410ed359: mov rcx, qword ptr [rax + rcx]
    rcx = v3397;

    // 0x1410ed367: mov rsi, rcx
    rsi = v10359;

    // 0x1410ed36a: mov r9, rcx
    r9 = v10359;

    // 0x1410ed374: mov rcx, rsi
    rcx = v10374;

    // 0x1410ed37b: mov rdx, rsi
    rdx = v10374;

    // 0x1410ed38f: mov r8, r9
    r8 = v10365;

    // 0x1410ed392: mov r15, r9
    r15 = v10365;

    // 0x1410ed39c: mov rcx, r8
    rcx = v10416;

    // 0x1410ed3a3: mov r9, r8
    r9 = v10416;

    // 0x1410ed3c8: mov r10, rbx
    r10 = v10329;

    // 0x1410ed3d0: mov rax, qword ptr [rbp - 0x20]
    rax = v9315;

    // 0x1410ed3d4: add rax, r13
    rax = v10497;

    // 0x1410ed3e5: sub rcx, rax
    rcx = t56;

    // 0x1410ed40d: mov rdi, r15
    rdi = v10407;

    // 0x1410ed41b: mov rcx, rdi
    rcx = v10574;

    // 0x1410ed422: mov r8, rdi
    r8 = v10574;

    // 0x1410ed454: mov rsi, r15
    rsi = v10407;

    // 0x1410ed457: mov r8, r15
    r8 = v10407;

    // 0x1410ed46b: mov rcx, rsi
    rcx = v10667;

    // 0x1410ed472: mov rdi, rsi
    rdi = v10667;

    // 0x1410ed4a7: mov rsi, r8
    rsi = v10645;

    // 0x1410ed4b5: mov rcx, rsi
    rcx = v10755;

    // 0x1410ed4bc: mov r12, rsi
    r12 = v10755;

    // 0x1410ed4c9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3391;

    // 0x1410ed4e4: mov r8, qword ptr [rbp - 0x80]
    r8 = v3015;

    // 0x1410ed4e8: mov r9, r8
    r9 = v10810;

    // 0x1410ed4eb: xor r9, r13
    r9 = v10808;

    // 0x1410ed4f2: mov rcx, r9
    rcx = v10821;

    // 0x1410ed4f9: mov r11, r9
    r11 = v10821;

    // 0x1410ed50d: mov r14, r8
    r14 = v10810;

    // 0x1410ed510: xor r14, r10
    r14 = v10850;

    // 0x1410ed517: mov rcx, r14
    rcx = v10861;

    // 0x1410ed51e: mov rbx, r14
    rbx = v10861;

    // 0x1410ed54a: mov rax, r12
    rax = v10921;

    // 0x1410ed54d: sub rax, qword ptr [rbp - 0x20]
    rax = t57;

    // 0x1410ed551: sub rax, qword ptr [rbp - 0xb8]
    rax = v10941;

    // 0x1410ed558: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10528;

    // 0x1410ed55f: sub rax, rcx
    rax = v10949;

    // 0x1410ed56c: add rdx, rax
    rdx = t58;

    // 0x1410ed57a: add rdx, rcx
    rdx = v10957;

    // 0x1410ed584: mov rax, qword ptr [rbp - 0x30]
    rax = v10499;

    // 0x1410ed588: add rax, rdx
    rax = v11011;

    // 0x1410ed595: sub rcx, rax
    rcx = t59;

    // 0x1410ed5cb: mov rdx, r8
    rdx = v10810;

    // 0x1410ed5d2: xor rdx, rax
    rdx = v11085;

    // 0x1410ed5d9: mov rcx, rdx
    rcx = v11100;

    // 0x1410ed5e0: mov rsi, rdx
    rsi = v11100;

    // 0x1410ed60b: mov rdx, r8
    rdx = v10810;

    // 0x1410ed615: xor rdx, rax
    rdx = v11157;

    // 0x1410ed61c: mov rcx, rdx
    rcx = v11172;

    // 0x1410ed623: mov rsi, rdx
    rsi = v11172;

    // 0x1410ed64e: mov r14, r8
    r14 = v10810;

    // 0x1410ed659: xor r14, rax
    r14 = v11229;

    // 0x1410ed660: mov rcx, r14
    rcx = v11246;

    // 0x1410ed667: mov rbx, r14
    rbx = v11246;

    // 0x1410ed67b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7824;

    // 0x1410ed682: mov r10, r12
    r10 = v11277;

    // 0x1410ed685: xor r10, rax
    r10 = v11275;

    // 0x1410ed68c: mov rcx, r10
    rcx = v11288;

    // 0x1410ed693: mov rsi, r10
    rsi = v11288;

    // 0x1410ed6a7: mov r9, r12
    r9 = v11277;

    // 0x1410ed6aa: xor r9, rax
    r9 = v11317;

    // 0x1410ed6b1: mov rcx, r9
    rcx = v11328;

    // 0x1410ed6b8: mov rdx, r9
    rdx = v11328;

    // 0x1410ed6bf: shr rdx, cl
    rdx = v11343;

    // 0x1410ed6cc: mov r8, r12
    r8 = v11277;

    // 0x1410ed6cf: xor r8, rax
    r8 = v11357;

    // 0x1410ed6d6: mov rcx, r8
    rcx = v11368;

    // 0x1410ed6dd: mov rdi, r8
    rdi = v11368;

    // 0x1410ed701: xor r12, r13
    r12 = v11415;

    // 0x1410ed708: mov rcx, r12
    rcx = v11424;

    // 0x1410ed70f: mov rax, r12
    rax = v11424;

    // 0x1410ed72d: sub rbx, qword ptr [rbp - 0x20]
    rbx = t60;

    // 0x1410ed731: sub rbx, qword ptr [rbp - 0xb8]
    rbx = v11473;

    // 0x1410ed738: sub rbx, qword ptr [rbp - 0xb0]
    rbx = v11481;

    // 0x1410ed73f: sub rbx, qword ptr [rbp - 0x240]
    rbx = v11489;

    // 0x1410ed746: mov r14, qword ptr [rbp - 0x238]
    r14 = v11053;

    // 0x1410ed74d: sub rbx, r14
    rbx = v11497;

    // 0x1410ed75a: add rcx, rbx
    rcx = t61;

    // 0x1410ed75d: mov r11, qword ptr [rbp - 0x30]
    r11 = v10499;

    // 0x1410ed761: add r11, qword ptr [rbp - 0x218]
    r11 = t62;

    // 0x1410ed768: add r11, qword ptr [rbp - 0x250]
    r11 = v11527;

    // 0x1410ed76f: add r11, r14
    r11 = v11535;

    // 0x1410ed772: mov rbx, r11
    rbx = v11543;

    // 0x1410ed77f: add r11, rbx
    r11 = t63;

    // 0x1410ed78a: add r11, rcx
    r11 = v11555;

    // 0x1410ed794: or r15, qword ptr [rbp - 0x248]
    r15 = v10795;

    // 0x1410ed79f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3691;

    // 0x1410ed7a6: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3418;

    // 0x1410ed7ad: sub rbx, r11
    rbx = t64;

    // 0x1410ed7b0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9298;

    // 0x1410ed7b7: or rcx, qword ptr [rbp - 0x28]
    rcx = v11623;

    // 0x1410ed7bb: or rcx, qword ptr [rbp - 0x1c0]
    rcx = t65;

    // 0x1410ed7c2: or rcx, r15
    rcx = v11632;

    // 0x1410ed7c5: or rcx, qword ptr [rbp - 0x70]
    rcx = v11639;

    // 0x1410ed7c9: or rcx, qword ptr [rbp - 0x78]
    rcx = v11646;

    // 0x1410ed7cd: imul rcx, rbx
    rcx = t66;

    // 0x1410ed7d1: mov rbx, rcx
    rbx = v11660;

    // 0x1410ed827: or rsi, rcx
    rsi = v11701;

    // 0x1410ed841: add rbx, r11
    rbx = t67;

    // 0x1410ed84b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x1410ed85d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2885;

    // 0x1410ed867: or rcx, rsi
    rcx = v11737;

    // 0x1410ed88a: mov r8, rdx
    r8 = v11854;

    // 0x1410ed88d: xor r8, rdi
    r8 = v11856;

    // 0x1410ed894: mov rcx, r8
    rcx = v11867;

    // 0x1410ed89b: mov r9, r8
    r9 = v11867;

    // 0x1410ed8af: mov rbx, rdx
    rbx = v11854;

    // 0x1410ed8b2: xor rbx, r11
    rbx = v11896;

    // 0x1410ed8b9: mov rcx, rbx
    rcx = v11907;

    // 0x1410ed8c0: mov r10, rbx
    r10 = v11907;

    // 0x1410ed8d4: mov r15, rdx
    r15 = v11854;

    // 0x1410ed8d7: xor r15, r14
    r15 = v11936;

    // 0x1410ed8de: mov rcx, r15
    rcx = v11947;

    // 0x1410ed8e5: mov r12, r15
    r12 = v11947;

    // 0x1410ed8f9: xor rdx, rsi
    rdx = v11976;

    // 0x1410ed900: mov rcx, rdx
    rcx = v11985;

    // 0x1410ed907: mov rax, rdx
    rax = v11985;

    // 0x1410ed946: or rdi, rcx
    rdi = v12045;

    // 0x1410ed968: or rcx, rdi
    rcx = v12079;

    // 0x1410ed96f: mov rax, qword ptr [rbp - 0x260]
    rax = v8686;

    // 0x1410ed98c: mov r9, rdx
    r9 = v12156;

    // 0x1410ed98f: xor r9, rcx
    r9 = v12158;

    // 0x1410ed996: mov rcx, r9
    rcx = v12169;

    // 0x1410ed99d: mov rdi, r9
    rdi = v12169;

    // 0x1410ed9b1: mov r11, rdx
    r11 = v12156;

    // 0x1410ed9b4: xor r11, r10
    r11 = v12198;

    // 0x1410ed9bb: mov rcx, r11
    rcx = v12209;

    // 0x1410ed9c2: mov rbx, r11
    rbx = v12209;

    // 0x1410ed9d6: mov r15, rdx
    r15 = v12156;

    // 0x1410ed9e0: xor r15, r14
    r15 = v12238;

    // 0x1410ed9e7: mov rcx, r15
    rcx = v12260;

    // 0x1410ed9ee: mov r12, r15
    r12 = v12260;

    // 0x1410eda02: xor rdx, r13
    rdx = v12289;

    // 0x1410eda09: mov rcx, rdx
    rcx = v12298;

    // 0x1410eda10: mov rax, rdx
    rax = v12298;

    // 0x1410eda63: or rsi, rcx
    rsi = v12377;

    // 0x1410eda7f: or rcx, rsi
    rcx = v12411;

    // 0x1410eda9e: mov r9, rdx
    r9 = v12478;

    // 0x1410edaa1: xor r9, rcx
    r9 = v12480;

    // 0x1410edaa8: mov rcx, r9
    rcx = v12491;

    // 0x1410edaaf: mov rdi, r9
    rdi = v12491;

    // 0x1410edac3: mov r11, rdx
    r11 = v12478;

    // 0x1410edac6: xor r11, r10
    r11 = v12520;

    // 0x1410edacd: mov rcx, r11
    rcx = v12531;

    // 0x1410edad4: mov rbx, r11
    rbx = v12531;

    // 0x1410edadb: shr rbx, cl
    rbx = v12546;

    // 0x1410edae8: mov r15, rdx
    r15 = v12478;

    // 0x1410edaeb: xor r15, r14
    r15 = v12560;

    // 0x1410edaf2: mov rcx, r15
    rcx = v12571;

    // 0x1410edaf9: mov r12, r15
    r12 = v12571;

    // 0x1410edb0d: xor rdx, r13
    rdx = v12600;

    // 0x1410edb14: mov rcx, rdx
    rcx = v12609;

    // 0x1410edb1b: mov rsi, rdx
    rsi = v12609;

    // 0x1410edb72: or rcx, rax
    rcx = v12695;

    // 0x1410edb8e: or rax, rcx
    rax = v12729;

    // 0x1410edba2: mov rdx, r8
    rdx = v12795;

    // 0x1410edbea: mov rax, rcx
    rax = v12859;

    // 0x1410edbf0: mov rdi, rax
    rdi = v12870;

    // 0x1410edc0b: mov r14, qword ptr [rbp - 0x108]
    r14 = v3444;

    // 0x1410edc12: sub rdi, r14
    rdi = v12875;

    // 0x1410edc15: mov r11, qword ptr [rbp - 0x110]
    r11 = v3431;

    // 0x1410edc1c: sbb rbx, r11
    rbx = v12895;

    // 0x1410edc1f: mov rax, qword ptr [rbp - 0x30]
    rax = v11810;

    // 0x1410edc23: imul rbx, rax
    rbx = v12915;

    // 0x1410edc27: imul rdi, rax
    rdi = v12905;

    // 0x1410edc2b: mov r9, rdi
    r9 = v12929;

    // 0x1410edc2e: add r9, r14
    r9 = v12933;

    // 0x1410edc31: mov r10, rbx
    r10 = v12925;

    // 0x1410edc34: adc r10, r11
    r10 = v12943;

    // 0x1410edc53: mov rax, rcx
    rax = v12859;

    // 0x1410edc5f: sub rax, r14
    rax = v12967;

    // 0x1410edc62: sbb r8, r11
    r8 = v12980;

    // 0x1410edc65: mov rcx, rdi
    rcx = v12929;

    // 0x1410edcb8: add r9, rax
    r9 = v12935;

    // 0x1410edcbb: adc r10, r8
    r10 = v12945;

    // 0x1410edccd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3391;

    // 0x1410edce7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10890;

    // 0x1410edcf4: sub rcx, rax
    rcx = v13006;

    // 0x1410edcf7: sbb r11, r8
    r11 = v13016;

    // 0x1410edcfe: mov rax, rcx
    rax = v13234;

    // 0x1410edd04: add rdx, r11
    rdx = v13250;

    // 0x1410edd07: add rax, r9
    rax = v13139;

    // 0x1410edd0e: adc rdx, r10
    rdx = v13147;

    // 0x1410edd32: or rcx, qword ptr [rbp - 0x28]
    rcx = v10342;

    // 0x1410edd36: mov r14, qword ptr [rbp - 0x20]
    r14 = v11593;

    // 0x1410edd3a: or rcx, r14
    rcx = v13345;

    // 0x1410edd3d: or rcx, rsi
    rcx = v13214;

    // 0x1410edd40: or rcx, qword ptr [rbp - 0x78]
    rcx = v10316;

    // 0x1410edd5c: add rdx, rax
    rdx = v13374;

    // 0x1410edd5f: imul rdx, qword ptr [rbp - 0x120]
    rdx = t68;

    // 0x1410edd6e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3483;

    // 0x1410edd75: mov r15, qword ptr [rbp - 0x88]
    r15 = v5243;

    // 0x1410edd7c: sub r8, r15
    r8 = v13399;

    // 0x1410edd7f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3470;

    // 0x1410edd86: mov r11, qword ptr [rbp - 0x60]
    r11 = v6560;

    // 0x1410edd8a: sbb rsi, r11
    rsi = v13411;

    // 0x1410eddba: or r10, rdi
    r10 = v13476;

    // 0x1410eddbd: mov rax, r10
    rax = v13478;

    // 0x1410eddc7: or rdx, rsi
    rdx = v13492;

    // 0x1410eddca: add rax, r15
    rax = v13401;

    // 0x1410eddf0: mov rax, qword ptr [rbp - 0x188]
    rax = v3496;

    // 0x1410eddf7: mov rsi, qword ptr [rbp - 0x298]
    rsi = v4621;

    // 0x1410ede04: or rdx, r14
    rdx = v13587;

    // 0x1410ede07: imul rax, rdx
    rax = v13579;

    // 0x1410ede15: mov rax, qword ptr [rbp - 0x210]
    rax = v3509;

    // 0x1410ede1c: mov rsi, qword ptr [rbp - 0x258]
    rsi = v10407;

    // 0x1410ede23: sub rax, rsi
    rax = t69;

    // 0x1410ede26: imul rax, rdx
    rax = v13623;

    // 0x1410ede2a: mov r9, rdx
    r9 = v13589;

    // 0x1410ede34: add rax, rsi
    rax = t70;

    // 0x1410ede3b: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x1410ede45: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3535;

    // 0x1410ede54: mov rax, qword ptr [rbp - 0x148]
    rax = v3522;

    // 0x1410ede5e: imul rax, r10
    rax = v13685;

    // 0x1410ede62: mov r8, rax
    r8 = v13693;

    // 0x1410ede65: mov rax, r10
    rax = v13478;

    // 0x1410ede68: mul rdx
    rax = v13673;

    // 0x1410ede6b: or rdx, r8
    rdx = v13697;

    // 0x1410ede82: mov rax, qword ptr [rbp - 0x190]
    rax = v3548;

    // 0x1410ede89: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v4557;

    // 0x1410ede90: sub rax, rdx
    rax = t71;

    // 0x1410ede93: imul rax, r9
    rax = v13755;

    // 0x1410ede97: add rax, rdx
    rax = t72;

    // 0x1410edea1: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1410edeab: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3574;

    // 0x1410edeba: mov rax, qword ptr [rbp - 0x160]
    rax = v3561;

    // 0x1410edec4: imul rax, r10
    rax = v13804;

    // 0x1410edec8: mov r8, rax
    r8 = v13812;

    // 0x1410edecb: mov rax, r10
    rax = v13478;

    // 0x1410eded5: mul rdx
    rax = v13792;

    // 0x1410eded8: or rdx, r8
    rdx = v13816;

    // 0x1410edeef: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1410edef9: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3600;

    // 0x1410edf08: mov rax, qword ptr [rbp - 0x170]
    rax = v3587;

    // 0x1410edf12: imul rax, r10
    rax = v13899;

    // 0x1410edf16: mov r8, rax
    r8 = v13907;

    // 0x1410edf19: mov rax, r10
    rax = v13478;

    // 0x1410edf1c: mul rdx
    rax = v13887;

    // 0x1410edf1f: or rdx, r8
    rdx = v13911;

    // 0x1410edf4e: add rcx, rax
    rcx = v13971;

    // 0x1410edf51: mov r8, rcx
    r8 = v13973;

    // 0x1410edf87: mov rdi, rax
    rdi = v14027;

    // 0x1410edf8a: xor rdi, rsi
    rdi = v14034;

    // 0x1410edf91: mov rcx, rdi
    rcx = v14045;

    // 0x1410edf98: mov rdx, rdi
    rdx = v14045;

    // 0x1410edfa2: imul r8, qword ptr [rbp - 0x178]
    r8 = t73;

    // 0x1410edfc2: mov rdi, rax
    rdi = v14027;

    // 0x1410edfc5: xor rdi, rsi
    rdi = v14100;

    // 0x1410edfcc: mov rcx, rdi
    rcx = v14111;

    // 0x1410edfd3: mov r8, rdi
    r8 = v14111;

    // 0x1410edffe: mov r8, rax
    r8 = v14027;

    // 0x1410ee001: xor r8, rsi
    r8 = v14167;

    // 0x1410ee008: mov rcx, r8
    rcx = v14178;

    // 0x1410ee00f: mov r9, r8
    r9 = v14178;

    // 0x1410ee030: or rsi, rdi
    rsi = v14160;

    // 0x1410ee03d: xor rax, r8
    rax = v14241;

    // 0x1410ee044: mov rcx, rax
    rcx = v14250;

    // 0x1410ee04b: mov rdi, rax
    rdi = v14250;

    // 0x1410ee06c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3015;

    // 0x1410ee070: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3278;

    // 0x1410ee07e: imul rcx, qword ptr [rbp - 0x1c0]
    rcx = t74;

    // 0x1410ee08d: add rdx, rcx
    rdx = t75;

    // 0x1410ee097: or rax, rsi
    rax = v14234;

    // 0x1410ee0ae: mov rcx, qword ptr [rbp - 0x280]
    rcx = v7137;

    // 0x1410ee0ea: mov rdi, rcx
    rdi = v14445;

    // 0x1410ee0ed: mov rbx, rcx
    rbx = v14445;

    // 0x1410ee0f0: xor rdi, rdx
    rdi = v14454;

    // 0x1410ee0f7: mov rcx, rdi
    rcx = v14467;

    // 0x1410ee0fe: mov rsi, rdi
    rsi = v14467;

    // 0x1410ee119: mov r8, rbx
    r8 = v14458;

    // 0x1410ee11c: xor r8, rdi
    r8 = v14507;

    // 0x1410ee123: mov rcx, r8
    rcx = v14518;

    // 0x1410ee12a: mov rdx, r8
    rdx = v14518;

    // 0x1410ee148: mov r9, rbx
    r9 = v14458;

    // 0x1410ee14b: xor r9, r8
    r9 = v14565;

    // 0x1410ee152: mov rcx, r9
    rcx = v14576;

    // 0x1410ee159: mov rdi, r9
    rdi = v14576;

    // 0x1410ee184: xor rbx, rsi
    rbx = v14632;

    // 0x1410ee18b: mov rcx, rbx
    rcx = v14641;

    // 0x1410ee192: mov r8, rbx
    r8 = v14641;

    // 0x1410ee1a9: or rcx, r11
    rcx = v14607;

    // 0x1410ee1c3: or rdx, rcx
    rdx = v14679;

    // 0x1410ee1c9: mov rbx, qword ptr [rbp - 0x270]
    rbx = v8945;

    // 0x1410ee1d9: mov rcx, qword ptr [rbp - 0x200]
    rcx = v9067;

    // 0x1410ee1f5: mov r8, rbx
    r8 = v14762;

    // 0x1410ee1f8: xor r8, rdi
    r8 = v14769;

    // 0x1410ee1ff: mov rcx, r8
    rcx = v14780;

    // 0x1410ee206: mov rsi, r8
    rsi = v14780;

    // 0x1410ee221: mov r8, rbx
    r8 = v14762;

    // 0x1410ee224: xor r8, rdi
    r8 = v14820;

    // 0x1410ee22b: mov rcx, r8
    rcx = v14831;

    // 0x1410ee232: mov r9, r8
    r9 = v14831;

    // 0x1410ee25d: mov r9, rbx
    r9 = v14762;

    // 0x1410ee260: xor r9, r8
    r9 = v14887;

    // 0x1410ee267: mov rcx, r9
    rcx = v14898;

    // 0x1410ee26e: mov r11, r9
    r11 = v14898;

    // 0x1410ee299: xor rbx, r9
    rbx = v14954;

    // 0x1410ee2a0: mov rcx, rbx
    rcx = v14963;

    // 0x1410ee2a7: mov r11, rbx
    r11 = v14963;

    // 0x1410ee2b1: or r8, rdi
    r8 = v14880;

    // 0x1410ee2cf: or rcx, r8
    rcx = v14992;

    // 0x1410ee2e5: mov rbx, qword ptr [rbp - 0x290]
    rbx = v7332;

    // 0x1410ee316: mov rdi, rbx
    rdi = v15119;

    // 0x1410ee319: xor rdi, rax
    rdi = v15126;

    // 0x1410ee320: mov rcx, rdi
    rcx = v15137;

    // 0x1410ee327: mov r8, rdi
    r8 = v15137;

    // 0x1410ee33e: mov r11, rbx
    r11 = v15119;

    // 0x1410ee341: xor r11, r9
    r11 = v15173;

    // 0x1410ee348: mov rcx, r11
    rcx = v15184;

    // 0x1410ee34f: mov rdi, r11
    rdi = v15184;

    // 0x1410ee371: mov r9, rbx
    r9 = v15119;

    // 0x1410ee374: xor r9, rax
    r9 = v15235;

    // 0x1410ee37b: mov rcx, r9
    rcx = v15246;

    // 0x1410ee382: mov r11, r9
    r11 = v15246;

    // 0x1410ee3b0: or r8, rcx
    r8 = v15277;

    // 0x1410ee3bd: xor rbx, r9
    rbx = v15318;

    // 0x1410ee3c4: mov rcx, rbx
    rcx = v15327;

    // 0x1410ee3cb: mov r11, rbx
    r11 = v15327;

    // 0x1410ee3f3: or rcx, r8
    rcx = v15311;

    // 0x1410ee412: mov r8, rdi
    r8 = v15423;

    // 0x1410ee415: xor r8, r11
    r8 = v15425;

    // 0x1410ee41c: mov rcx, r8
    rcx = v15436;

    // 0x1410ee423: mov r9, r8
    r9 = v15436;

    // 0x1410ee43a: mov r12, rdi
    r12 = v15423;

    // 0x1410ee43d: xor r12, r15
    r12 = v15472;

    // 0x1410ee444: mov rcx, r12
    rcx = v15483;

    // 0x1410ee44b: mov r8, r12
    r8 = v15483;

    // 0x1410ee46d: mov r15, rdi
    r15 = v15423;

    // 0x1410ee470: xor r15, r11
    r15 = v15534;

    // 0x1410ee477: mov rcx, r15
    rcx = v15545;

    // 0x1410ee47e: mov r12, r15
    r12 = v15545;

    // 0x1410ee4ac: or r9, rcx
    r9 = v15576;

    // 0x1410ee4b9: xor rdi, r11
    rdi = v15617;

    // 0x1410ee4c0: mov rcx, rdi
    rcx = v15626;

    // 0x1410ee4c7: mov r15, rdi
    r15 = v15626;

    // 0x1410ee4f0: or rcx, r9
    rcx = v15610;

    // 0x1410ee4f7: mov rbx, rsi
    rbx = v15710;

    // 0x1410ee501: mov rcx, qword ptr [rbp - 0x278]
    rcx = v8879;

    // 0x1410ee51e: mov r9, rsi
    r9 = v15742;

    // 0x1410ee521: xor r9, rdi
    r9 = v15744;

    // 0x1410ee528: mov rcx, r9
    rcx = v15755;

    // 0x1410ee52f: mov r8, r9
    r8 = v15755;

    // 0x1410ee54a: mov r11, rsi
    r11 = v15742;

    // 0x1410ee54d: xor r11, r9
    r11 = v15795;

    // 0x1410ee554: mov rcx, r11
    rcx = v15806;

    // 0x1410ee55b: mov rdi, r11
    rdi = v15806;

    // 0x1410ee579: mov r15, rsi
    r15 = v15742;

    // 0x1410ee57c: xor r15, r11
    r15 = v15853;

    // 0x1410ee583: mov rcx, r15
    rcx = v15864;

    // 0x1410ee58a: mov r9, r15
    r9 = v15864;

    // 0x1410ee5b5: xor rsi, r8
    rsi = v15920;

    // 0x1410ee5bc: mov rcx, rsi
    rcx = v15929;

    // 0x1410ee5c3: mov r11, rsi
    r11 = v15929;

    // 0x1410ee5da: or rcx, r12
    rcx = v15895;

    // 0x1410ee5ff: or rdi, rcx
    rdi = v15967;

    // 0x1410ee60a: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v6414;

    // 0x1410ee627: mov r9, rdx
    r9 = v16059;

    // 0x1410ee62a: xor r9, rdi
    r9 = v16061;

    // 0x1410ee631: mov rcx, r9
    rcx = v16072;

    // 0x1410ee638: mov r8, r9
    r8 = v16072;

    // 0x1410ee653: mov r11, rdx
    r11 = v16059;

    // 0x1410ee656: xor r11, r9
    r11 = v16112;

    // 0x1410ee65d: mov rcx, r11
    rcx = v16123;

    // 0x1410ee664: mov rdi, r11
    rdi = v16123;

    // 0x1410ee682: mov r15, rdx
    r15 = v16059;

    // 0x1410ee685: xor r15, r11
    r15 = v16170;

    // 0x1410ee68c: mov rcx, r15
    rcx = v16181;

    // 0x1410ee693: mov r9, r15
    r9 = v16181;

    // 0x1410ee6be: xor rdx, r8
    rdx = v16237;

    // 0x1410ee6c5: mov rcx, rdx
    rcx = v16246;

    // 0x1410ee6cc: mov r11, rdx
    r11 = v16246;

    // 0x1410ee6e3: or rcx, r12
    rcx = v16212;

    // 0x1410ee707: or rdi, rcx
    rdi = v16284;

    // 0x1410ee716: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v6647;

    // 0x1410ee733: mov r11, rsi
    r11 = v16376;

    // 0x1410ee736: xor r11, r9
    r11 = v16378;

    // 0x1410ee73d: mov rcx, r11
    rcx = v16389;

    // 0x1410ee744: mov r8, r11
    r8 = v16389;

    // 0x1410ee758: mov r12, rsi
    r12 = v16376;

    // 0x1410ee75b: xor r12, r15
    r12 = v16418;

    // 0x1410ee762: mov rcx, r12
    rcx = v16429;

    // 0x1410ee769: mov rdi, r12
    rdi = v16429;

    // 0x1410ee79b: mov r11, rsi
    r11 = v16376;

    // 0x1410ee79e: xor r11, r8
    r11 = v16496;

    // 0x1410ee7a5: mov rcx, r11
    rcx = v16507;

    // 0x1410ee7ac: mov r15, r11
    r15 = v16507;

    // 0x1410ee7cd: or r8, r9
    r8 = v16489;

    // 0x1410ee7d0: xor rsi, rax
    rsi = v15235;

    // 0x1410ee7d7: mov rcx, rsi
    rcx = v16577;

    // 0x1410ee7de: mov r9, rsi
    r9 = v16577;

    // 0x1410ee806: or rcx, r8
    rcx = v16563;

    // 0x1410ee815: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v6045;

    // 0x1410ee832: mov r9, rsi
    r9 = v16684;

    // 0x1410ee835: xor r9, r8
    r9 = v16686;

    // 0x1410ee83c: mov rcx, r9
    rcx = v16697;

    // 0x1410ee843: mov rdi, r9
    rdi = v16697;

    // 0x1410ee85e: mov r11, rsi
    r11 = v16684;

    // 0x1410ee861: xor r11, r8
    r11 = v16737;

    // 0x1410ee868: mov rcx, r11
    rcx = v16748;

    // 0x1410ee86f: mov r9, r11
    r9 = v16748;

    // 0x1410ee88d: mov r15, rsi
    r15 = v16684;

    // 0x1410ee890: xor r15, r11
    r15 = v16795;

    // 0x1410ee897: mov rcx, r15
    rcx = v16806;

    // 0x1410ee89e: mov r8, r15
    r8 = v16806;

    // 0x1410ee8a5: shr r8, cl
    r8 = v16821;

    // 0x1410ee8c9: xor rsi, r9
    rsi = v16862;

    // 0x1410ee8d0: mov rcx, rsi
    rcx = v16871;

    // 0x1410ee8d7: mov r11, rsi
    r11 = v16871;

    // 0x1410ee8de: shr r11, cl
    r11 = v16886;

    // 0x1410ee8ee: or rcx, r12
    rcx = v16837;

    // 0x1410ee916: or rdi, rcx
    rdi = v16909;

    // 0x1410ee91c: mov rcx, rax
    rcx = v16980;

    // 0x1410ee923: mov rax, qword ptr [rbp - 0x2a0]
    rax = v8493;

    // 0x1410ee945: mov r9, rax
    r9 = v17021;

    // 0x1410ee948: xor r9, r8
    r9 = v17023;

    // 0x1410ee94f: mov rcx, r9
    rcx = v17034;

    // 0x1410ee956: mov rdx, r9
    rdx = v17034;

    // 0x1410ee97d: mov rdi, rax
    rdi = v17021;

    // 0x1410ee980: xor rdi, rsi
    rdi = v17090;

    // 0x1410ee987: mov rcx, rdi
    rcx = v17101;

    // 0x1410ee98e: mov r8, rdi
    r8 = v17101;

    // 0x1410ee9b9: mov r8, rax
    r8 = v17021;

    // 0x1410ee9bc: xor r8, rdi
    r8 = v17157;

    // 0x1410ee9c3: mov rcx, r8
    rcx = v17168;

    // 0x1410ee9ca: mov r9, r8
    r9 = v17168;

    // 0x1410ee9f5: xor rax, r8
    rax = v17224;

    // 0x1410ee9fc: mov rcx, rax
    rcx = v17233;

    // 0x1410eea03: mov r9, rax
    r9 = v17233;

    // 0x1410eea0d: or rdi, rsi
    rdi = v17150;

    // 0x1410eea29: or rax, rdi
    rax = v17262;

    // 0x1410eea2f: mov rbx, rcx
    rbx = v17310;

    // 0x1410eea52: mov rdi, rax
    rdi = v17342;

    // 0x1410eea55: xor rdi, rsi
    rdi = v17344;

    // 0x1410eea5c: mov rcx, rdi
    rcx = v17355;

    // 0x1410eea63: mov rdx, rdi
    rdx = v17355;

    // 0x1410eea77: mov r9, rax
    r9 = v17342;

    // 0x1410eea7a: xor r9, r8
    r9 = v17384;

    // 0x1410eea81: mov rcx, r9
    rcx = v17395;

    // 0x1410eea88: mov r11, r9
    r11 = v17395;

    // 0x1410eeaba: mov r8, rax
    r8 = v17342;

    // 0x1410eeabd: xor r8, rsi
    r8 = v17462;

    // 0x1410eeac4: mov rcx, r8
    rcx = v17473;

    // 0x1410eeacb: mov r9, r8
    r9 = v17473;

    // 0x1410eeaec: or rsi, rdi
    rsi = v17455;

    // 0x1410eeaf9: xor rax, rdi
    rax = v17536;

    // 0x1410eeb00: mov rcx, rax
    rcx = v17545;

    // 0x1410eeb07: mov r8, rax
    r8 = v17545;

    // 0x1410eeb30: or rax, rsi
    rax = v17529;

    // 0x1410eeb5b: mov r9, rdx
    r9 = v17659;

    // 0x1410eeb5e: xor r9, r8
    r9 = v17661;

    // 0x1410eeb65: mov rcx, r9
    rcx = v17672;

    // 0x1410eeb6c: mov rdi, r9
    rdi = v17672;

    // 0x1410eeb80: mov r12, rdx
    r12 = v17659;

    // 0x1410eeb83: xor r12, r15
    r12 = v17701;

    // 0x1410eeb8a: mov rcx, r12
    rcx = v17712;

    // 0x1410eeb91: mov rsi, r12
    rsi = v17712;

    // 0x1410eeb98: shr rsi, cl
    rsi = v17727;

    // 0x1410eebc3: mov r9, rdx
    r9 = v17659;

    // 0x1410eebc6: xor r9, rdi
    r9 = v17779;

    // 0x1410eebcd: mov rcx, r9
    rcx = v17790;

    // 0x1410eebd4: mov r15, r9
    r15 = v17790;

    // 0x1410eebdb: shr r15, cl
    r15 = v17805;

    // 0x1410eebf5: or rdi, r8
    rdi = v17772;

    // 0x1410eec02: xor rdx, r8
    rdx = v17853;

    // 0x1410eec09: mov rcx, rdx
    rcx = v17862;

    // 0x1410eec10: mov r9, rdx
    r9 = v17862;

    // 0x1410eec17: shr r9, cl
    r9 = v17877;

    // 0x1410eec34: or rcx, rdi
    rcx = v17846;

    // 0x1410eec51: mov r8, rdi
    r8 = v17951;

    // 0x1410eec54: xor r8, rdx
    r8 = v17953;

    // 0x1410eec5b: mov rcx, r8
    rcx = v17964;

    // 0x1410eec62: mov r15, r8
    r15 = v17964;

    // 0x1410eec85: mov r8, rdi
    r8 = v17951;

    // 0x1410eec88: xor r8, rax
    r8 = v18020;

    // 0x1410eec8f: mov rcx, r8
    rcx = v18031;

    // 0x1410eec96: mov rdx, r8
    rdx = v18031;

    // 0x1410eecb4: mov r12, rdi
    r12 = v17951;

    // 0x1410eecb7: xor r12, r8
    r12 = v18078;

    // 0x1410eecbe: mov rcx, r12
    rcx = v18089;

    // 0x1410eecc5: mov rax, r12
    rax = v18089;

    // 0x1410eecf0: xor rdi, rdx
    rdi = v18145;

    // 0x1410eecf7: mov rcx, rdi
    rcx = v18154;

    // 0x1410eecfe: mov r8, rdi
    r8 = v18154;

    // 0x1410eed15: or rcx, rsi
    rcx = v18120;

    // 0x1410eed2f: or rax, rcx
    rax = v18192;

    // 0x1410eed48: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v6225;

    // 0x1410eed65: mov r8, rsi
    r8 = v18277;

    // 0x1410eed68: xor r8, rdx
    r8 = v18279;

    // 0x1410eed6f: mov rcx, r8
    rcx = v18290;

    // 0x1410eed76: mov rdi, r8
    rdi = v18290;

    // 0x1410eed8a: mov r15, rsi
    r15 = v18277;

    // 0x1410eed8d: xor r15, rbx
    r15 = v18319;

    // 0x1410eed94: mov rcx, r15
    rcx = v18330;

    // 0x1410eed9b: mov r12, r15
    r12 = v18330;

    // 0x1410eeda2: shr r12, cl
    r12 = v18345;

    // 0x1410eedcd: mov rbx, rsi
    rbx = v18277;

    // 0x1410eedd0: xor rbx, rdx
    rbx = v18397;

    // 0x1410eedd7: mov rcx, rbx
    rcx = v18408;

    // 0x1410eedde: mov r15, rbx
    r15 = v18408;

    // 0x1410eedff: or rdx, r8
    rdx = v18390;

    // 0x1410eee0c: xor rsi, r8
    rsi = v18471;

    // 0x1410eee13: mov rcx, rsi
    rcx = v18480;

    // 0x1410eee1a: mov rbx, rsi
    rbx = v18480;

    // 0x1410eee3e: or rcx, rdx
    rcx = v18464;

    // 0x1410eee5e: mov rbx, rdi
    rbx = v18569;

    // 0x1410eee61: xor rbx, rdx
    rbx = v18571;

    // 0x1410eee68: mov rcx, rbx
    rcx = v18582;

    // 0x1410eee6f: mov r8, rbx
    r8 = v18582;

    // 0x1410eee96: mov rbx, rdi
    rbx = v18569;

    // 0x1410eee99: xor rbx, rdx
    rbx = v18645;

    // 0x1410eeea0: mov rcx, rbx
    rcx = v18656;

    // 0x1410eeea7: mov rax, rbx
    rax = v18656;

    // 0x1410eeec5: mov rbx, rdi
    rbx = v18569;

    // 0x1410eeec8: xor rbx, r9
    rbx = v18703;

    // 0x1410eeecf: mov rcx, rbx
    rcx = v18714;

    // 0x1410eeed6: mov r12, rbx
    r12 = v18714;

    // 0x1410eef01: xor rdi, r8
    rdi = v18770;

    // 0x1410eef08: mov rcx, rdi
    rcx = v18779;

    // 0x1410eef0f: mov r9, rdi
    r9 = v18779;

    // 0x1410eef26: or rcx, rdx
    rcx = v18745;

    // 0x1410eef40: or rax, rcx
    rax = v18817;

    // 0x1410eef61: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v6981;

    // 0x1410eef68: mov rdi, r8
    rdi = v18882;

    // 0x1410eef6b: xor rdi, rdx
    rdi = v18880;

    // 0x1410eef72: mov rcx, rdi
    rcx = v18893;

    // 0x1410eef79: mov rax, rdi
    rax = v18893;

    // 0x1410eef97: mov rsi, r8
    rsi = v18882;

    // 0x1410eef9a: xor rsi, rdx
    rsi = v18940;

    // 0x1410eefa1: mov rcx, rsi
    rcx = v18951;

    // 0x1410eefa8: mov rdi, rsi
    rdi = v18951;

    // 0x1410eefd3: mov rdi, r8
    rdi = v18882;

    // 0x1410eefd6: xor rdi, rdx
    rdi = v19007;

    // 0x1410eefdd: mov rcx, rdi
    rcx = v19018;

    // 0x1410eefe4: mov r9, rdi
    r9 = v19018;

    // 0x1410ef00f: xor r8, rdi
    r8 = v19074;

    // 0x1410ef016: mov rcx, r8
    rcx = v19083;

    // 0x1410ef01d: mov r9, r8
    r9 = v19083;

    // 0x1410ef027: or rdx, rsi
    rdx = v19000;

    // 0x1410ef044: or rax, rdx
    rax = v19112;

    // 0x1410ef06f: mov rax, qword ptr [rbp - 0x60]
    rax = v17310;

    // 0x1410ef075: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16980;

    // 0x1410ef0ae: mov rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x1410ef0d3: mov edx, dword ptr [rbp - 0x210]
    rdx = t76;

    // 0x1410ef0d9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14344;

    // 0x1410ef0e0: sub rcx, rsi
    rcx = t77;

    // 0x1410ef0e3: imul rcx, qword ptr [rbp - 0x98]
    rcx = v19347;

    // 0x1410ef0eb: sub rax, rsi
    rax = t78;

    // 0x1410ef0ee: sub rdx, rsi
    rdx = t79;

    // 0x1410ef0f1: add rsi, rcx
    rsi = t80;

    // 0x1410ef0f4: sub rax, rcx
    rax = t81;

    // 0x1410ef0f7: sub rdx, rcx
    rdx = t82;

    // 0x1410ef0fa: add rcx, qword ptr [rbp - 0x118]
    rcx = t83;

    // 0x1410ef101: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14310;

    // 0x1410ef105: sub rdi, rcx
    rdi = t84;

    // 0x1410ef108: mov r9, qword ptr [rbp - 0x78]
    r9 = v10316;

    // 0x1410ef110: add rsi, rax
    rsi = v19375;

    // 0x1410ef113: sub rdx, rax
    rdx = v19391;

    // 0x1410ef116: sub rdi, rax
    rdi = v19409;

    // 0x1410ef119: mov rax, qword ptr [rbp - 0x28]
    rax = v10342;

    // 0x1410ef11d: or rax, qword ptr [rbp - 0x70]
    rax = v10890;

    // 0x1410ef125: mov r10, rax
    r10 = v19449;

    // 0x1410ef12c: add rsi, rdx
    rsi = v19423;

    // 0x1410ef12f: sub rdi, rdx
    rdi = v19439;

    // 0x1410ef132: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11593;

    // 0x1410ef13a: add rdi, rsi
    rdi = v19473;

    // 0x1410ef14f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3626;

    // 0x1410ef156: imul rcx, rsi
    rcx = t85;

    // 0x1410ef15a: mov rdi, qword ptr [rbp - 0x110]
    rdi = v13320;

    // 0x1410ef161: or rdi, r9
    rdi = v19417;

    // 0x1410ef168: mov rdx, rdi
    rdx = v19533;

    // 0x1410ef179: add rdx, rcx
    rdx = v19520;

    // 0x1410ef180: mov rax, rsi
    rax = v19518;

    // 0x1410ef183: imul rax, r8
    rax = t86;

    // 0x1410ef187: mov rcx, qword ptr [rbp - 0x308]
    rcx = v4693;

    // 0x1410ef18e: add rcx, rdi
    rcx = v19563;

    // 0x1410ef191: add rax, rdi
    rax = v19559;

    // 0x1410ef198: add rdx, rcx
    rdx = v19545;

    // 0x1410ef19b: sub rax, rcx
    rax = v19573;

    // 0x1410ef1a2: add rax, rdx
    rax = v19585;

    // 0x1410ef1ac: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3639;

    // 0x1410ef1b3: mov rcx, qword ptr [rbp - 0x310]
    rcx = v4429;

    // 0x1410ef1ba: sub rax, rcx
    rax = t87;

    // 0x1410ef1bd: mov r8, qword ptr [rbp - 0x128]
    r8 = v13589;

    // 0x1410ef1c4: imul rax, r8
    rax = v19628;

    // 0x1410ef1c8: add rax, rcx
    rax = t88;

    // 0x1410ef1d2: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3665;

    // 0x1410ef1d9: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5254;

    // 0x1410ef1e0: sub rcx, rsi
    rcx = v19661;

    // 0x1410ef1e3: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3652;

    // 0x1410ef1ea: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v5305;

    // 0x1410ef1f1: sbb rax, rdx
    rax = v19673;

    // 0x1410ef1f4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13478;

    // 0x1410ef203: add rcx, rsi
    rcx = v19663;

    // 0x1410ef217: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3678;

    // 0x1410ef21e: mov rcx, qword ptr [rbp - 0x320]
    rcx = v4365;

    // 0x1410ef225: sub rax, rcx
    rax = t89;

    // 0x1410ef228: imul rax, r8
    rax = v19737;

    // 0x1410ef22c: add rax, rcx
    rax = t90;

    // 0x1410ef236: mov rax, qword ptr [rbp - 0xa0]
    rax = v3691;

    // 0x1410ef23d: mov rcx, qword ptr [rbp - 0x318]
    rcx = v4493;

    // 0x1410ef244: sub rax, rcx
    rax = t91;

    // 0x1410ef247: imul rax, r8
    rax = v19772;

    // 0x1410ef24b: add rax, rcx
    rax = t92;

    // 0x1410ef255: mov r8, qword ptr [rbp - 0x208]
    r8 = v5447;

    // 0x1410ef25c: mov rax, r8
    rax = v19803;

    // 0x1410ef269: xor rax, rdx
    rax = v19807;

    // 0x1410ef270: mov rcx, rax
    rcx = v19816;

    // 0x1410ef277: mov rsi, rax
    rsi = v19816;

    // 0x1410ef2a3: mov r9, r8
    r9 = v19803;

    // 0x1410ef2a6: xor r9, rdx
    r9 = v19865;

    // 0x1410ef2ad: mov rcx, r9
    rcx = v19876;

    // 0x1410ef2b4: mov rax, r9
    rax = v19876;

    // 0x1410ef2d2: mov r9, r8
    r9 = v19803;

    // 0x1410ef2d5: xor r9, rdx
    r9 = v19923;

    // 0x1410ef2dc: mov rcx, r9
    rcx = v19934;

    // 0x1410ef2e3: mov r10, r9
    r10 = v19934;

    // 0x1410ef30e: xor r8, rdx
    r8 = v19990;

    // 0x1410ef315: mov rcx, r8
    rcx = v19999;

    // 0x1410ef31c: mov rsi, r8
    rsi = v19999;

    // 0x1410ef333: or rcx, r14
    rcx = v19965;

    // 0x1410ef357: mov r8, rbx
    r8 = v19847;

    // 0x1410ef35d: or rax, rcx
    rax = v20037;

    // 0x1410ef36e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v14400;

    // 0x1410ef375: mov rdx, rdi
    rdx = v20093;

    // 0x1410ef378: xor rdx, rax
    rdx = v20091;

    // 0x1410ef37f: mov rcx, rdx
    rcx = v20104;

    // 0x1410ef386: mov r10, rdx
    r10 = v20104;

    // 0x1410ef38d: shr r10, cl
    r10 = v20119;

    // 0x1410ef3a1: mov r9, rdi
    r9 = v20093;

    // 0x1410ef3a4: xor r9, rax
    r9 = v20144;

    // 0x1410ef3ab: mov rcx, r9
    rcx = v20155;

    // 0x1410ef3b2: mov rdx, r9
    rdx = v20155;

    // 0x1410ef3d0: mov r14, rdi
    r14 = v20093;

    // 0x1410ef3d3: xor r14, r9
    r14 = v20202;

    // 0x1410ef3da: mov rcx, r14
    rcx = v20213;

    // 0x1410ef3e1: mov rax, r14
    rax = v20213;

    // 0x1410ef40c: xor rdi, r9
    rdi = v20269;

    // 0x1410ef413: mov rcx, rdi
    rcx = v20278;

    // 0x1410ef41a: mov r10, rdi
    r10 = v20278;

    // 0x1410ef431: or rcx, rsi
    rcx = v20244;

    // 0x1410ef451: or rax, rcx
    rax = v20316;

    // 0x1410ef458: mov rax, qword ptr [rbp - 0x200]
    rax = v9067;

    // 0x1410ef476: mov r9, rax
    r9 = v20398;

    // 0x1410ef479: xor r9, rsi
    r9 = v20400;

    // 0x1410ef480: mov rcx, r9
    rcx = v20411;

    // 0x1410ef487: mov rdx, r9
    rdx = v20411;

    // 0x1410ef4a9: mov r9, rax
    r9 = v20398;

    // 0x1410ef4ac: xor r9, rsi
    r9 = v20461;

    // 0x1410ef4b3: mov rcx, r9
    rcx = v20472;

    // 0x1410ef4ba: mov r10, r9
    r10 = v20472;

    // 0x1410ef4e5: mov rsi, rax
    rsi = v20398;

    // 0x1410ef4e8: xor rsi, rdx
    rsi = v20528;

    // 0x1410ef4ef: mov rcx, rsi
    rcx = v20539;

    // 0x1410ef4f6: mov r9, rsi
    r9 = v20539;

    // 0x1410ef521: xor rax, rsi
    rax = v20595;

    // 0x1410ef528: mov rcx, rax
    rcx = v20604;

    // 0x1410ef52f: mov r9, rax
    r9 = v20604;

    // 0x1410ef539: or rdx, r12
    rdx = v20521;

    // 0x1410ef555: or rax, rdx
    rax = v20633;

    // 0x1410ef573: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v15076;

    // 0x1410ef57a: mov r10, rdi
    r10 = v20709;

    // 0x1410ef57d: xor r10, rdx
    r10 = v20707;

    // 0x1410ef584: mov rcx, r10
    rcx = v20720;

    // 0x1410ef58b: mov rax, r10
    rax = v20720;

    // 0x1410ef59f: mov r9, rdi
    r9 = v20709;

    // 0x1410ef5a2: xor r9, rsi
    r9 = v20749;

    // 0x1410ef5a9: mov rcx, r9
    rcx = v20760;

    // 0x1410ef5b0: mov r12, r9
    r12 = v20760;

    // 0x1410ef5e2: mov r9, rdi
    r9 = v20709;

    // 0x1410ef5e5: xor r9, rdx
    r9 = v20827;

    // 0x1410ef5ec: mov rcx, r9
    rcx = v20838;

    // 0x1410ef5f3: mov r10, r9
    r10 = v20838;

    // 0x1410ef614: or rdx, rsi
    rdx = v20820;

    // 0x1410ef621: mov r10, rdi
    r10 = v20709;

    // 0x1410ef624: xor r10, rsi
    r10 = v20901;

    // 0x1410ef62b: mov rcx, r10
    rcx = v20912;

    // 0x1410ef632: mov r9, r10
    r9 = v20912;

    // 0x1410ef655: or rax, rdx
    rax = v20894;

    // 0x1410ef669: mov rax, qword ptr [rbp - 0xd8]
    rax = v15710;

    // 0x1410ef683: and r14, rax
    r14 = v21032;

    // 0x1410ef69b: mov rax, r10
    rax = v21067;

    // 0x1410ef6cb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16980;

    // 0x1410ef6d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17310;

    // 0x1410ef708: and r11, rdx
    r11 = v21230;

    // 0x1410ef732: and r10, rcx
    r10 = v21078;

    // 0x1410ef735: mov r8, rcx
    r8 = v21263;

    // 0x1410ef744: mov rcx, rbx
    rcx = v21323;

    // 0x1410ef74a: mov rax, rcx
    rax = v21327;

    // 0x1410ef74d: mov rsi, rcx
    rsi = v21327;

    // 0x1410ef799: mov rdi, r8
    rdi = v21304;

    // 0x1410ef79c: and rax, r8
    rax = v21304;

    // 0x1410ef7aa: and r8, rdi
    r8 = v21456;

    // 0x1410ef7c3: or rdi, r11
    rdi = v21521;

    // 0x1410ef7d6: mov r8, qword ptr [rbp - 0x328]
    r8 = v4826;

    // 0x1410ef7dd: mov rax, qword ptr [rax + r8]
    rax = v3397;

    // 0x1410ef7e8: mov r12, qword ptr [rbp - 0x300]
    r12 = v2792;

    // 0x1410ef7ef: mov rax, qword ptr [rbp - 0xb8]
    rax = v11574;

    // 0x1410ef7fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v11771;

    // 0x1410ef806: mov rax, qword ptr [rbp - 0x58]
    rax = v13269;

    // 0x1410ef80f: mov rax, qword ptr [rbp - 0xc0]
    rax = v13288;

    // 0x1410ef81b: mov rax, qword ptr [rbp - 0xe0]
    rax = v13384;

    // 0x1410ef827: mov rax, qword ptr [rbp - 0x88]
    rax = v13503;

    // 0x1410ef833: mov rax, qword ptr [rbp - 0x130]
    rax = v13522;

    // 0x1410ef83f: mov rax, qword ptr [rbp - 0x188]
    rax = v13600;

    // 0x1410ef84b: mov rax, qword ptr [rbp - 0x38]
    rax = v13648;

    // 0x1410ef854: mov rax, qword ptr [rbp - 0x148]
    rax = v13713;

    // 0x1410ef860: mov rax, qword ptr [rbp - 0x140]
    rax = v13732;

    // 0x1410ef86c: mov rax, qword ptr [rbp - 0x190]
    rax = v13767;

    // 0x1410ef87b: mov rax, qword ptr [rbp - 0x160]
    rax = v13843;

    // 0x1410ef88a: mov rax, qword ptr [rbp - 0x158]
    rax = v13862;

    // 0x1410ef899: mov rax, qword ptr [rbp - 0x170]
    rax = v13927;

    // 0x1410ef8a8: mov rax, qword ptr [rbp - 0x168]
    rax = v13946;

    // 0x1410ef8b7: mov rax, qword ptr [rbp - 0x178]
    rax = v14074;

    // 0x1410ef8c6: mov rax, qword ptr [rbp - 0x80]
    rax = v19495;

    // 0x1410ef8d2: mov rax, qword ptr [rbp - 0xe8]
    rax = v19605;

    // 0x1410ef8e1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v19642;

    // 0x1410ef8f0: seta al
    rax = t93;

    // 0x1410ef920: mov rax, rcx
    rax = v21346;

    // 0x1410ef926: mov rdi, rax
    rdi = v21880;

    // 0x1410ef933: mov r13, qword ptr [rbp - 0x330]
    r13 = v3717;

    // 0x1410ef93a: sub rdi, r13
    rdi = v21885;

    // 0x1410ef93d: mov r15, qword ptr [rbp - 0x338]
    r15 = v3704;

    // 0x1410ef944: sbb r11, r15
    r11 = v21899;

    // 0x1410ef947: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v19695;

    // 0x1410ef956: mov r9, qword ptr [rbp - 0x30]
    r9 = v11810;

    // 0x1410ef95a: imul r11, r9
    r11 = v21919;

    // 0x1410ef95e: imul rdi, r9
    rdi = v21909;

    // 0x1410ef962: mov r8, rdi
    r8 = v21946;

    // 0x1410ef965: add r8, r13
    r8 = v21950;

    // 0x1410ef968: mov r10, r11
    r10 = v21942;

    // 0x1410ef96b: adc r10, r15
    r10 = v21960;

    // 0x1410ef96e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v19714;

    // 0x1410ef995: mov rax, rcx
    rax = v21346;

    // 0x1410ef9a5: sub rax, r13
    rax = v21993;

    // 0x1410ef9a8: sbb rsi, r15
    rsi = v22010;

    // 0x1410ef9ab: mov rcx, rdi
    rcx = v21946;

    // 0x1410ef9bf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13118;

    // 0x1410ef9cb: add r8, rax
    r8 = v21952;

    // 0x1410ef9ce: adc r10, rsi
    r10 = v21962;

    // 0x1410ef9d1: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v19749;

    // 0x1410ef9e0: sub rcx, rax
    rcx = v22036;

    // 0x1410ef9e3: sbb rbx, rsi
    rbx = v22046;

    // 0x1410ef9e6: mov rax, qword ptr [rbp - 0xa0]
    rax = v19784;

    // 0x1410ef9f5: mov rax, rcx
    rax = v22109;

    // 0x1410ef9f8: mov r13, qword ptr [rbp - 0xc8]
    r13 = v13216;

    // 0x1410efa02: mov rcx, rdx
    rcx = v22143;

    // 0x1410efa09: add rcx, rbx
    rcx = v22149;

    // 0x1410efa0c: add rax, r8
    rax = v22080;

    // 0x1410efa0f: adc rcx, r10
    rcx = v22088;

    // 0x1410efa24: mov r15, qword ptr [rbp - 0x198]
    r15 = v4137;

    // 0x1410efa39: mov rax, r15
    rax = v22190;

    // 0x1410efa3f: mov r8, rax
    r8 = v22200;

    // 0x1410efa42: mov rdi, rdx
    rdi = v22201;

    // 0x1410efa45: add rdi, rsi
    rdi = v22192;

    // 0x1410efa48: mov r14, qword ptr [rbp - 0x340]
    r14 = v3743;

    // 0x1410efa4f: sub r8, r14
    r8 = v22205;

    // 0x1410efa52: mov rbx, qword ptr [rbp - 0x348]
    rbx = v3730;

    // 0x1410efa59: sbb rdi, rbx
    rdi = v22209;

    // 0x1410efa64: mov r10, r8
    r10 = v22241;

    // 0x1410efa67: add r10, r14
    r10 = v22217;

    // 0x1410efa6a: mov r11, rdi
    r11 = v22237;

    // 0x1410efa7a: mov rax, r15
    rax = v22190;

    // 0x1410efa8e: add rdx, rsi
    rdx = v22276;

    // 0x1410efa91: sub rax, r14
    rax = v22269;

    // 0x1410efa94: sbb rdx, rbx
    rdx = v22280;

    // 0x1410efa97: mov rsi, r8
    rsi = v22241;

    // 0x1410efaa3: sbb r9, rdi
    r9 = v22314;

    // 0x1410efaa6: sub rax, r8
    rax = v22288;

    // 0x1410efaa9: sbb rdx, rdi
    rdx = v22296;

    // 0x1410efaac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13118;

    // 0x1410efab8: add r10, rax
    r10 = v22346;

    // 0x1410efabe: sub rsi, rax
    rsi = v22306;

    // 0x1410efac1: mov rax, r9
    rax = v22316;

    // 0x1410efac4: sbb rax, rdx
    rax = v22374;

    // 0x1410efacb: mov rdi, rax
    rdi = v22384;

    // 0x1410eface: mov rax, rsi
    rax = v22366;

    // 0x1410efad4: add rdx, rdi
    rdx = v22388;

    // 0x1410efad7: add rax, r10
    rax = v22350;

    // 0x1410efaff: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v9215;

    // 0x1410efb09: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10316;

    // 0x1410efb11: mov r8, qword ptr [rbp - 0x90]
    r8 = v21555;

    // 0x1410efb1b: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3405;

    // 0x1410efb22: sub r8, rax
    r8 = v22474;

    // 0x1410efb38: add rsi, rax
    rsi = v22510;

    // 0x1410efb48: mov r8, qword ptr [rbp - 0x28]
    r8 = v19449;

    // 0x1410efb50: add rax, rcx
    rax = v22528;

    // 0x1410efb97: mov r9, qword ptr [rbp - 0x350]
    r9 = v3336;

    // 0x1410efbae: add rcx, rax
    rcx = v22617;

    // 0x1410efbc3: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5193;

    // 0x1410efbca: imul rax, rcx
    rax = t94;

    // 0x1410efbd8: imul rdx, rcx
    rdx = t95;

    // 0x1410efbe6: add rcx, rdx
    rcx = t96;

    // 0x1410efbe9: imul rcx, qword ptr [rbp - 0x98]
    rcx = v22660;

    // 0x1410efbf1: sub rdx, rcx
    rdx = t97;

    // 0x1410efbfe: add rsi, rdx
    rsi = t98;

    // 0x1410efc05: sub rdx, rsi
    rdx = v22672;

    // 0x1410efc12: add rdi, rdx
    rdi = t99;

    // 0x1410efc19: sub rdx, rdi
    rdx = v22694;

    // 0x1410efc26: add r8, rdx
    r8 = t100;

    // 0x1410efc2e: add rax, r9
    rax = t101;

    // 0x1410efc31: add rax, rcx
    rax = t102;

    // 0x1410efc34: add rax, qword ptr [r12]
    rax = t103;

    // 0x1410efc38: add rax, rsi
    rax = v22754;

    // 0x1410efc3b: add rax, rdi
    rax = v22762;

    // 0x1410efc48: add rcx, rax
    rcx = t104;

    // 0x1410efc4b: add rcx, r8
    rcx = v22780;

    // 0x1410efc55: pop rbp
    rbp = v2057;

    // 0x141015ccc: mov rbp, rsp
    rbp = v22809;

    // 0x141015ccf: sub rsp, 0x1a0
    rsp = 0x7fff001fec90;

    // 0x141015cd6: mov rdi, qword ptr [r12 + 0x30]
    rdi = v21622;

    // 0x141015ce2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141015cea: mov rbx, qword ptr [r12 + 0x198]
    rbx = v22542;

    // 0x141015d2c: mov r8, rsi
    r8 = v22904;

    // 0x141015d33: lea r9, [rbp - 0x98]
    r9 = 0x7fff001fed98;

    // 0x141015d3a: mov rdx, r9
    rdx = v22919;

    // 0x141015d3d: sub rdx, r11
    rdx = 0xfffffffffffffd98;

    // 0x141015d40: mov rcx, rdx
    rcx = v22923;

    // 0x141015d53: imul rsi, r8
    rsi = v22943;

    // 0x141015d5e: add rax, rsi
    rax = 0xd08924117bf35263;

    // 0x141015d71: seta r8b
    r8 = 0x0;

    // 0x141015d7f: mov rcx, rdi
    rcx = v22831;

    // 0x141015d82: imul rcx, rsi
    rcx = t105;

    // 0x141015d86: add rcx, qword ptr [r12 + 0x150]
    rcx = t106;

    // 0x141015d95: mov rcx, qword ptr [r12]
    rcx = v21570;

    // 0x141015da0: mov rcx, qword ptr [r12 + 8]
    rcx = v21583;

    // 0x141015dac: mov rcx, qword ptr [r12 + 0x10]
    rcx = v21596;

    // 0x141015db8: mov rcx, qword ptr [r12 + 0x18]
    rcx = v21609;

    // 0x141015dc4: mov rcx, qword ptr [r12 + 0x48]
    rcx = v21661;

    // 0x141015dd0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v21713;

    // 0x141015ddc: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141015deb: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v21778;

    // 0x141015dfa: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v21791;

    // 0x141015e09: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v21804;

    // 0x141015e18: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141015e20: mov rcx, qword ptr [r12 + 0x120]
    rcx = v21817;

    // 0x141015e2c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v22125;

    // 0x141015e3b: mov rcx, qword ptr [r12 + 0x160]
    rcx = v22161;

    // 0x141015e4a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v22169;

    // 0x141015e59: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141015e68: mov rcx, qword ptr [r12 + 0x178]
    rcx = v22405;

    // 0x1403e530d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1403e5312;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403e531c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14140c1fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14140c20d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410ebcaf: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410ebcd6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf6e9e3c5f913d25;

    // 0x1410ebcea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeafdc23afe0e5fd9;

    // 0x1410ebd04: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa6236401829fc2f0;

    // 0x1410ebd1a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeafdc23afe0e5fda;

    // 0x1410ebd2d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf6e9e3c5f913d26;

    // 0x1410ebd33: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2885;

    // 0x1410ebde9: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x1410ebe56: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ebe5f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ebe81: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3278;

    // 0x1410ebead: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x40;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x3d;
    *(uint64_t*)0x7fff001feae0 = v3336;

    // 0x1410ebedb: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x40;
    *(uint8_t*)0x7fff001fec1e = 0x5;
    *(uint8_t*)0x7fff001fec1d = 0x2a;
    *(uint8_t*)0x7fff001fec1c = 0x69;
    *(uint8_t*)0x7fff001fec1b = 0xb9;
    *(uint8_t*)0x7fff001fec1a = 0x69;
    *(uint8_t*)0x7fff001fec19 = 0x75;
    *(uint64_t*)0x7fff001fec18 = v3405;

    // 0x1410ebee6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t191;
    *(uint8_t*)0x7fff001fed36 = t192;
    *(uint8_t*)0x7fff001fed35 = t193;
    *(uint8_t*)0x7fff001fed34 = t194;
    *(uint8_t*)0x7fff001fed33 = t195;
    *(uint8_t*)0x7fff001fed32 = t196;
    *(uint8_t*)0x7fff001fed31 = t197;
    *(uint64_t*)0x7fff001fed30 = v3418;

    // 0x1410ebef1: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x1410ebefc: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3444;

    // 0x1410ebf07: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t198;
    *(uint8_t*)0x7fff001fed16 = t199;
    *(uint8_t*)0x7fff001fed15 = t200;
    *(uint8_t*)0x7fff001fed14 = t201;
    *(uint8_t*)0x7fff001fed13 = t202;
    *(uint8_t*)0x7fff001fed12 = t203;
    *(uint8_t*)0x7fff001fed11 = t204;
    *(uint64_t*)0x7fff001fed10 = v3457;

    // 0x1410ebf12: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3470;

    // 0x1410ebf1d: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3483;

    // 0x1410ebf28: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3496;

    // 0x1410ebf33: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t205;
    *(uint8_t*)0x7fff001fec26 = t206;
    *(uint8_t*)0x7fff001fec25 = t207;
    *(uint8_t*)0x7fff001fec24 = t208;
    *(uint8_t*)0x7fff001fec23 = t209;
    *(uint8_t*)0x7fff001fec22 = t210;
    *(uint8_t*)0x7fff001fec21 = t211;
    *(uint64_t*)0x7fff001fec20 = v3509;

    // 0x1410ebf3e: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3522;

    // 0x1410ebf49: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3535;

    // 0x1410ebf57: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t212;
    *(uint8_t*)0x7fff001feca6 = t213;
    *(uint8_t*)0x7fff001feca5 = t214;
    *(uint8_t*)0x7fff001feca4 = t215;
    *(uint8_t*)0x7fff001feca3 = t216;
    *(uint8_t*)0x7fff001feca2 = t217;
    *(uint8_t*)0x7fff001feca1 = t218;
    *(uint64_t*)0x7fff001feca0 = v3548;

    // 0x1410ebf65: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3561;

    // 0x1410ebf73: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3574;

    // 0x1410ebf81: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3587;

    // 0x1410ebf8f: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3600;

    // 0x1410ebf9d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t219;
    *(uint8_t*)0x7fff001fecbe = t220;
    *(uint8_t*)0x7fff001fecbd = t221;
    *(uint8_t*)0x7fff001fecbc = t222;
    *(uint8_t*)0x7fff001fecbb = t223;
    *(uint8_t*)0x7fff001fecba = t224;
    *(uint8_t*)0x7fff001fecb9 = t225;
    *(uint64_t*)0x7fff001fecb8 = v3613;

    // 0x1410ebfab: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t226;
    *(uint8_t*)0x7fff001fed4e = t227;
    *(uint8_t*)0x7fff001fed4d = t228;
    *(uint8_t*)0x7fff001fed4c = t229;
    *(uint8_t*)0x7fff001fed4b = t230;
    *(uint8_t*)0x7fff001fed4a = t231;
    *(uint8_t*)0x7fff001fed49 = t232;
    *(uint64_t*)0x7fff001fed48 = v3626;

    // 0x1410ebfb9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t233;
    *(uint8_t*)0x7fff001fec96 = t234;
    *(uint8_t*)0x7fff001fec95 = t235;
    *(uint8_t*)0x7fff001fec94 = t236;
    *(uint8_t*)0x7fff001fec93 = t237;
    *(uint8_t*)0x7fff001fec92 = t238;
    *(uint8_t*)0x7fff001fec91 = t239;
    *(uint64_t*)0x7fff001fec90 = v3639;

    // 0x1410ebfc7: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v3652;

    // 0x1410ebfd5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v3665;

    // 0x1410ebfe3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t240;
    *(uint8_t*)0x7fff001fec7e = t241;
    *(uint8_t*)0x7fff001fec7d = t242;
    *(uint8_t*)0x7fff001fec7c = t243;
    *(uint8_t*)0x7fff001fec7b = t244;
    *(uint8_t*)0x7fff001fec7a = t245;
    *(uint8_t*)0x7fff001fec79 = t246;
    *(uint64_t*)0x7fff001fec78 = v3678;

    // 0x1410ebff1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t247;
    *(uint8_t*)0x7fff001fed96 = t248;
    *(uint8_t*)0x7fff001fed95 = t249;
    *(uint8_t*)0x7fff001fed94 = t250;
    *(uint8_t*)0x7fff001fed93 = t251;
    *(uint8_t*)0x7fff001fed92 = t252;
    *(uint8_t*)0x7fff001fed91 = t253;
    *(uint64_t*)0x7fff001fed90 = v3691;

    // 0x1410ebfff: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3704;

    // 0x1410ec00d: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3717;

    // 0x1410ec01b: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3730;

    // 0x1410ec029: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3743;

    // 0x1410ec03a: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001fec07 = 0x7;
    *(uint8_t*)0x7fff001fec06 = 0x4e;
    *(uint8_t*)0x7fff001fec05 = 0xd7;
    *(uint8_t*)0x7fff001fec04 = 0x7e;
    *(uint8_t*)0x7fff001fec03 = 0xd1;
    *(uint8_t*)0x7fff001fec02 = 0x9d;
    *(uint8_t*)0x7fff001fec01 = 0x35;
    *(uint64_t*)0x7fff001fec00 = v3397;

    // 0x1410ec15b: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3391;

    // 0x1410ec191: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v2866;

    // 0x1410ec1b0: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v4137;

    // 0x1410ec1ee: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1410ec28b: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x7;
    *(uint8_t*)0x7fff001feb16 = 0x4e;
    *(uint8_t*)0x7fff001feb15 = 0xd7;
    *(uint8_t*)0x7fff001feb14 = 0x7e;
    *(uint8_t*)0x7fff001feb13 = 0xd1;
    *(uint8_t*)0x7fff001feb12 = 0x9d;
    *(uint8_t*)0x7fff001feb11 = 0x35;
    *(uint64_t*)0x7fff001feb10 = v4365;

    // 0x1410ec2ca: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x7;
    *(uint8_t*)0x7fff001feb26 = 0x4e;
    *(uint8_t*)0x7fff001feb25 = 0xd7;
    *(uint8_t*)0x7fff001feb24 = 0x7e;
    *(uint8_t*)0x7fff001feb23 = 0xd1;
    *(uint8_t*)0x7fff001feb22 = 0x9d;
    *(uint8_t*)0x7fff001feb21 = 0x35;
    *(uint64_t*)0x7fff001feb20 = v4429;

    // 0x1410ec309: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x7;
    *(uint8_t*)0x7fff001feb1e = 0x4e;
    *(uint8_t*)0x7fff001feb1d = 0xd7;
    *(uint8_t*)0x7fff001feb1c = 0x7e;
    *(uint8_t*)0x7fff001feb1b = 0xd1;
    *(uint8_t*)0x7fff001feb1a = 0x9d;
    *(uint8_t*)0x7fff001feb19 = 0x35;
    *(uint64_t*)0x7fff001feb18 = v4493;

    // 0x1410ec348: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x7;
    *(uint8_t*)0x7fff001feb86 = 0x4e;
    *(uint8_t*)0x7fff001feb85 = 0xd7;
    *(uint8_t*)0x7fff001feb84 = 0x7e;
    *(uint8_t*)0x7fff001feb83 = 0xd1;
    *(uint8_t*)0x7fff001feb82 = 0x9d;
    *(uint8_t*)0x7fff001feb81 = 0x35;
    *(uint64_t*)0x7fff001feb80 = v4557;

    // 0x1410ec387: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x7;
    *(uint8_t*)0x7fff001feb9e = 0x4e;
    *(uint8_t*)0x7fff001feb9d = 0xd7;
    *(uint8_t*)0x7fff001feb9c = 0x7e;
    *(uint8_t*)0x7fff001feb9b = 0xd1;
    *(uint8_t*)0x7fff001feb9a = 0x9d;
    *(uint8_t*)0x7fff001feb99 = 0x35;
    *(uint64_t*)0x7fff001feb98 = v4621;

    // 0x1410ec3dc: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = t254;
    *(uint8_t*)0x7fff001feb2e = t255;
    *(uint8_t*)0x7fff001feb2d = t256;
    *(uint8_t*)0x7fff001feb2c = t257;
    *(uint8_t*)0x7fff001feb2b = t258;
    *(uint8_t*)0x7fff001feb2a = t259;
    *(uint8_t*)0x7fff001feb29 = t260;
    *(uint64_t*)0x7fff001feb28 = v4693;

    // 0x1410ec409: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x7f;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0xde;
    *(uint8_t*)0x7fff001fed8c = 0xe1;
    *(uint8_t*)0x7fff001fed8b = 0xc5;
    *(uint8_t*)0x7fff001fed8a = 0x66;
    *(uint8_t*)0x7fff001fed89 = 0xdd;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x1410ec42d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4793;

    // 0x1410ec445: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x6c;
    *(uint8_t*)0x7fff001feb0e = 0x6a;
    *(uint8_t*)0x7fff001feb0d = 0x82;
    *(uint8_t*)0x7fff001feb0c = 0xb3;
    *(uint8_t*)0x7fff001feb0b = 0x75;
    *(uint8_t*)0x7fff001feb0a = 0xfd;
    *(uint8_t*)0x7fff001feb09 = 0x9;
    *(uint64_t*)0x7fff001feb08 = v4826;

    // 0x1410ec57a: cmp r8, rax
    *(bytes<0>*)<sym> = t261;

    // 0x1410ec585: and eax, edx
    *(bytes<0>*)<sym> = t262;

    // 0x1410ec587: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t263;
    *(uint8_t*)0x7fff001fec76 = t264;
    *(uint8_t*)0x7fff001fec75 = t265;
    *(uint8_t*)0x7fff001fec74 = t266;
    *(uint8_t*)0x7fff001fec73 = t267;
    *(uint8_t*)0x7fff001fec72 = t268;
    *(uint8_t*)0x7fff001fec71 = t269;
    *(uint64_t*)0x7fff001fec70 = v5193;

    // 0x1410ec59c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t270;
    *(uint8_t*)0x7fff001fee16 = t271;
    *(uint8_t*)0x7fff001fee15 = t272;
    *(uint8_t*)0x7fff001fee14 = t273;
    *(uint8_t*)0x7fff001fee13 = t274;
    *(uint8_t*)0x7fff001fee12 = t275;
    *(uint8_t*)0x7fff001fee11 = t276;
    *(uint64_t*)0x7fff001fee10 = v5215;

    // 0x1410ec5f0: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec5f6: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec631: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5447;

    // 0x1410ec650: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec655: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec6ad: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec6c0: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec6cb: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1410ec71a: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec72d: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec738: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1410ec76a: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec776: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v6011;

    // 0x1410ec77d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec786: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6045;

    // 0x1410ec7e1: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6167;

    // 0x1410ec7e8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec7ee: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec7f8: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6225;

    // 0x1410ec855: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec862: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6380;

    // 0x1410ec869: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec872: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6414;

    // 0x1410ec890: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5243;

    // 0x1410ec8f8: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6587;

    // 0x1410ec8ff: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec904: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec912: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6647;

    // 0x1410ec988: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6783;

    // 0x1410ec98f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6798;

    // 0x1410ec9a8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec9ae: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec9be: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6560;

    // 0x1410ec9ea: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6981;

    // 0x1410eca05: mov dword ptr [rbp - 0x1e8], ebx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1410eca0b: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eca0f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eca1a: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1410eca4f: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7137;

    // 0x1410eca85: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eca8a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eca95: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1410ecac2: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7332;

    // 0x1410ecaf2: mov byte ptr [rbp - 0xf], bl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x1410ecaf5: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecafa: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecb04: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1410ecb70: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7592;

    // 0x1410ecb7a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7614;

    // 0x1410ecba3: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecba9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecbb1: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1410ecbf1: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v7824;

    // 0x1410ecc0b: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1410ecc11: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecc16: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecc21: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1410ecc3c: mov qword ptr [rbp - 0x300], r13
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xee;
    *(uint64_t*)0x7fff001feb30 = v2792;

    // 0x1410ecc43: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5254;

    // 0x1410ecca0: mov dword ptr [rbp - 0x1cc], r13d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1410ecca7: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eccac: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eccbe: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1410eccd3: mov qword ptr [rbp - 0x2d0], r15
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5305;

    // 0x1410ecd09: mov dword ptr [rbp - 0x1e0], r12d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1410ecd10: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecd16: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecd28: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1410ecd54: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8426;

    // 0x1410ecd5b: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecd61: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecd7b: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8493;

    // 0x1410ecdd6: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8619;

    // 0x1410ecddd: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecde3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecdfb: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v8686;

    // 0x1410ece5a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ece66: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8836;

    // 0x1410ece6d: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ece82: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v8879;

    // 0x1410eceb6: mov qword ptr [rbp - 0x270], r9
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8945;

    // 0x1410ecedc: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecee1: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecef8: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9067;

    // 0x1410ecf6f: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x3c;
    *(uint8_t*)0x7fff001feb3e = 0x78;
    *(uint8_t*)0x7fff001feb3d = 0xaa;
    *(uint8_t*)0x7fff001feb3c = 0xb4;
    *(uint8_t*)0x7fff001feb3b = 0x9e;
    *(uint8_t*)0x7fff001feb3a = 0x4f;
    *(uint8_t*)0x7fff001feb39 = 0x10;
    *(uint64_t*)0x7fff001feb38 = v9215;

    // 0x1410ecfb9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9298;

    // 0x1410ecfc7: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t277;
    *(uint8_t*)0x7fff001fee16 = t278;
    *(uint8_t*)0x7fff001fee15 = t279;
    *(uint8_t*)0x7fff001fee14 = t280;
    *(uint8_t*)0x7fff001fee13 = t281;
    *(uint8_t*)0x7fff001fee12 = t282;
    *(uint8_t*)0x7fff001fee11 = t283;
    *(uint64_t*)0x7fff001fee10 = v9315;

    // 0x1410ed018: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2987d1f61d5eafc5;

    // 0x1410ed01f: mov byte ptr [rbp - 0xd], r10b
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x1410ed05c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb08b1cc610aa3209;

    // 0x1410ed063: mov byte ptr [rbp - 0xe], r12b
    *(uint8_t*)0x7fff001fee22 = 0x1;

    // 0x1410ed0a3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf50359fd444c4928;

    // 0x1410ed0aa: mov byte ptr [rbp - 0xc], r14b
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x1410ed1a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed1aa: mov byte ptr [rbp - 0xb], r10b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x1410ed1b8: mov byte ptr [rbp - 0xa], r9b
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1410ed1ff: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed243: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed24a: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1410ed284: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed28a: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1410ed2c6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed2d7: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1410ed307: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed30e: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1410ed32c: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10316;

    // 0x1410ed347: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10342;

    // 0x1410ed3bf: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v10467;

    // 0x1410ed3d7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t284;
    *(uint8_t*)0x7fff001fee06 = t285;
    *(uint8_t*)0x7fff001fee05 = t286;
    *(uint8_t*)0x7fff001fee04 = t287;
    *(uint8_t*)0x7fff001fee03 = t288;
    *(uint8_t*)0x7fff001fee02 = t289;
    *(uint8_t*)0x7fff001fee01 = t290;
    *(uint64_t*)0x7fff001fee00 = v10499;

    // 0x1410ed3ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10528;

    // 0x1410ed410: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1410ed443: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1410ed45a: mov qword ptr [rbp - 0x258], r15
    *(uint8_t*)0x7fff001febdf = 0x7;
    *(uint8_t*)0x7fff001febde = 0x4e;
    *(uint8_t*)0x7fff001febdd = 0xd7;
    *(uint8_t*)0x7fff001febdc = 0x7e;
    *(uint8_t*)0x7fff001febdb = 0xd1;
    *(uint8_t*)0x7fff001febda = 0x9d;
    *(uint8_t*)0x7fff001febd9 = 0x35;
    *(uint64_t*)0x7fff001febd8 = v10407;

    // 0x1410ed496: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4baefe98dea54ace;

    // 0x1410ed4aa: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410ed4d3: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10795;

    // 0x1410ed52b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10890;

    // 0x1410ed543: mov qword ptr [rbp - 0x2d8], r12
    *(uint8_t*)0x7fff001feb5f = 0x59;
    *(uint8_t*)0x7fff001feb5e = 0x19;
    *(uint8_t*)0x7fff001feb5d = 0xfd;
    *(uint8_t*)0x7fff001feb5c = 0x3b;
    *(uint8_t*)0x7fff001feb5b = 0xcf;
    *(uint8_t*)0x7fff001feb5a = 0x19;
    *(uint8_t*)0x7fff001feb59 = 0x7d;
    *(uint64_t*)0x7fff001feb58 = v10921;

    // 0x1410ed573: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10977;

    // 0x1410ed57d: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10992;

    // 0x1410ed5aa: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11053;

    // 0x1410ed5be: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8a012eb9b826c1e9;

    // 0x1410ed5fe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7433eb92b19c1c7;

    // 0x1410ed641: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe62cd38dbea4a5cd;

    // 0x1410ed655: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410ed78d: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t291;
    *(uint8_t*)0x7fff001fed7e = t292;
    *(uint8_t*)0x7fff001fed7d = t293;
    *(uint8_t*)0x7fff001fed7c = t294;
    *(uint8_t*)0x7fff001fed7b = t295;
    *(uint8_t*)0x7fff001fed7a = t296;
    *(uint8_t*)0x7fff001fed79 = t297;
    *(uint64_t*)0x7fff001fed78 = v11574;

    // 0x1410ed79b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11593;

    // 0x1410ed844: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t298;
    *(uint8_t*)0x7fff001fed86 = t299;
    *(uint8_t*)0x7fff001fed85 = t300;
    *(uint8_t*)0x7fff001fed84 = t301;
    *(uint8_t*)0x7fff001fed83 = t302;
    *(uint8_t*)0x7fff001fed82 = t303;
    *(uint8_t*)0x7fff001fed81 = t304;
    *(uint64_t*)0x7fff001fed80 = v11771;

    // 0x1410ed857: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1410ed863: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11810;

    // 0x1410ed9d9: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v12156;

    // 0x1410edba5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v12795;

    // 0x1410edcac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13118;

    // 0x1410edced: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13216;

    // 0x1410edd0a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xd2;
    *(uint8_t*)0x7fff001fedde = 0xb;
    *(uint8_t*)0x7fff001feddd = 0x30;
    *(uint8_t*)0x7fff001feddc = 0x19;
    *(uint8_t*)0x7fff001feddb = 0x3c;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xd1;
    *(uint64_t*)0x7fff001fedd8 = v13269;

    // 0x1410edd11: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xcc;
    *(uint8_t*)0x7fff001fed76 = 0x33;
    *(uint8_t*)0x7fff001fed75 = 0x10;
    *(uint8_t*)0x7fff001fed74 = 0xcf;
    *(uint8_t*)0x7fff001fed73 = 0xd9;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v13288;

    // 0x1410edd2b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13320;

    // 0x1410edd67: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t305;
    *(uint8_t*)0x7fff001fed56 = t306;
    *(uint8_t*)0x7fff001fed55 = t307;
    *(uint8_t*)0x7fff001fed54 = t308;
    *(uint8_t*)0x7fff001fed53 = t309;
    *(uint8_t*)0x7fff001fed52 = t310;
    *(uint8_t*)0x7fff001fed51 = t311;
    *(uint64_t*)0x7fff001fed50 = v13384;

    // 0x1410eddcd: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13503;

    // 0x1410eddd7: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v13522;

    // 0x1410ede0e: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v13600;

    // 0x1410ede2d: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v13589;

    // 0x1410ede37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t312;
    *(uint8_t*)0x7fff001fedfe = t313;
    *(uint8_t*)0x7fff001fedfd = t314;
    *(uint8_t*)0x7fff001fedfc = t315;
    *(uint8_t*)0x7fff001fedfb = t316;
    *(uint8_t*)0x7fff001fedfa = t317;
    *(uint8_t*)0x7fff001fedf9 = t318;
    *(uint64_t*)0x7fff001fedf8 = v13648;

    // 0x1410ede71: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13713;

    // 0x1410ede7b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13732;

    // 0x1410ede9a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t319;
    *(uint8_t*)0x7fff001feca6 = t320;
    *(uint8_t*)0x7fff001feca5 = t321;
    *(uint8_t*)0x7fff001feca4 = t322;
    *(uint8_t*)0x7fff001feca3 = t323;
    *(uint8_t*)0x7fff001feca2 = t324;
    *(uint8_t*)0x7fff001feca1 = t325;
    *(uint64_t*)0x7fff001feca0 = v13767;

    // 0x1410edece: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13478;

    // 0x1410edede: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v13843;

    // 0x1410edee8: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v13862;

    // 0x1410edf25: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v13927;

    // 0x1410edf2f: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v13946;

    // 0x1410edfaa: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t326;
    *(uint8_t*)0x7fff001fecbe = t327;
    *(uint8_t*)0x7fff001fecbd = t328;
    *(uint8_t*)0x7fff001fecbc = t329;
    *(uint8_t*)0x7fff001fecbb = t330;
    *(uint8_t*)0x7fff001fecba = t331;
    *(uint8_t*)0x7fff001fecb9 = t332;
    *(uint64_t*)0x7fff001fecb8 = v14074;

    // 0x1410ee07a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14310;

    // 0x1410ee086: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t333;
    *(uint8_t*)0x7fff001fed1e = t334;
    *(uint8_t*)0x7fff001fed1d = t335;
    *(uint8_t*)0x7fff001fed1c = t336;
    *(uint8_t*)0x7fff001fed1b = t337;
    *(uint8_t*)0x7fff001fed1a = t338;
    *(uint8_t*)0x7fff001fed19 = t339;
    *(uint64_t*)0x7fff001fed18 = v14329;

    // 0x1410ee090: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t340;
    *(uint8_t*)0x7fff001feda6 = t341;
    *(uint8_t*)0x7fff001feda5 = t342;
    *(uint8_t*)0x7fff001feda4 = t343;
    *(uint8_t*)0x7fff001feda3 = t344;
    *(uint8_t*)0x7fff001feda2 = t345;
    *(uint8_t*)0x7fff001feda1 = t346;
    *(uint64_t*)0x7fff001feda0 = v14344;

    // 0x1410ee0bb: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v14400;

    // 0x1410ee2f2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15076;

    // 0x1410ee4fa: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v15710;

    // 0x1410ee607: mov dword ptr [rbp - 0x44], edx
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1410ee710: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x1410ee80f: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x1410ee91f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16980;

    // 0x1410ee966: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x1ff;

    // 0x1410eea32: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17310;

    // 0x1410eed3f: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1410eee7c: mov dword ptr [rbp - 0x4c], r10d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1410eef50: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1410ef0d3: mov edx, dword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = t347;

    // 0x1410ef128: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19449;

    // 0x1410ef13d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v19495;

    // 0x1410ef1a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t355;
    *(uint8_t*)0x7fff001fed4e = t356;
    *(uint8_t*)0x7fff001fed4d = t357;
    *(uint8_t*)0x7fff001fed4c = t358;
    *(uint8_t*)0x7fff001fed4b = t359;
    *(uint8_t*)0x7fff001fed4a = t360;
    *(uint8_t*)0x7fff001fed49 = t361;
    *(uint64_t*)0x7fff001fed48 = v19605;

    // 0x1410ef1cb: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t362;
    *(uint8_t*)0x7fff001fec96 = t363;
    *(uint8_t*)0x7fff001fec95 = t364;
    *(uint8_t*)0x7fff001fec94 = t365;
    *(uint8_t*)0x7fff001fec93 = t366;
    *(uint8_t*)0x7fff001fec92 = t367;
    *(uint8_t*)0x7fff001fec91 = t368;
    *(uint64_t*)0x7fff001fec90 = v19642;

    // 0x1410ef206: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v19695;

    // 0x1410ef210: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19714;

    // 0x1410ef22f: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t369;
    *(uint8_t*)0x7fff001fec7e = t370;
    *(uint8_t*)0x7fff001fec7d = t371;
    *(uint8_t*)0x7fff001fec7c = t372;
    *(uint8_t*)0x7fff001fec7b = t373;
    *(uint8_t*)0x7fff001fec7a = t374;
    *(uint8_t*)0x7fff001fec79 = t375;
    *(uint64_t*)0x7fff001fec78 = v19749;

    // 0x1410ef24e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t376;
    *(uint8_t*)0x7fff001fed96 = t377;
    *(uint8_t*)0x7fff001fed95 = t378;
    *(uint8_t*)0x7fff001fed94 = t379;
    *(uint8_t*)0x7fff001fed93 = t380;
    *(uint8_t*)0x7fff001fed92 = t381;
    *(uint8_t*)0x7fff001fed91 = t382;
    *(uint64_t*)0x7fff001fed90 = v19784;

    // 0x1410ef72b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410ef73a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410ef7b0: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7b9: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7c9: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7e1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x7;
    *(uint8_t*)0x7fff001feda6 = 0x4e;
    *(uint8_t*)0x7fff001feda5 = 0xd7;
    *(uint8_t*)0x7fff001feda4 = 0x7e;
    *(uint8_t*)0x7fff001feda3 = 0xd1;
    *(uint8_t*)0x7fff001feda2 = 0x9d;
    *(uint8_t*)0x7fff001feda1 = 0x35;
    *(uint64_t*)0x7fff001feda0 = v21555;

    // 0x1410ef7f6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v21570;

    // 0x1410ef801: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v21583;

    // 0x1410ef80a: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0xd2;
    *(uint8_t*)0x7fff001fee56 = 0xb;
    *(uint8_t*)0x7fff001fee55 = 0x30;
    *(uint8_t*)0x7fff001fee54 = 0x19;
    *(uint8_t*)0x7fff001fee53 = 0x3c;
    *(uint8_t*)0x7fff001fee52 = 0x8d;
    *(uint8_t*)0x7fff001fee51 = 0xd1;
    *(uint64_t*)0x7fff001fee50 = v21596;

    // 0x1410ef816: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0xcc;
    *(uint8_t*)0x7fff001fee5e = 0x33;
    *(uint8_t*)0x7fff001fee5d = 0x10;
    *(uint8_t*)0x7fff001fee5c = 0xcf;
    *(uint8_t*)0x7fff001fee5b = 0xd9;
    *(uint8_t*)0x7fff001fee5a = 0x64;
    *(uint8_t*)0x7fff001fee59 = 0x58;
    *(uint64_t*)0x7fff001fee58 = v21609;

    // 0x1410ef822: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v21622;

    // 0x1410ef82e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v21635;

    // 0x1410ef83a: mov qword ptr [r12 + 0x40], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v21648;

    // 0x1410ef846: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v21661;

    // 0x1410ef84f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t404;
    *(uint8_t*)0x7fff001fee96 = t405;
    *(uint8_t*)0x7fff001fee95 = t406;
    *(uint8_t*)0x7fff001fee94 = t407;
    *(uint8_t*)0x7fff001fee93 = t408;
    *(uint8_t*)0x7fff001fee92 = t409;
    *(uint8_t*)0x7fff001fee91 = t410;
    *(uint64_t*)0x7fff001fee90 = v21674;

    // 0x1410ef85b: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v21687;

    // 0x1410ef867: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v21700;

    // 0x1410ef873: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
    *(uint64_t*)0x7fff001feec8 = v21713;

    // 0x1410ef882: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v21726;

    // 0x1410ef891: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v21739;

    // 0x1410ef8a0: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v21752;

    // 0x1410ef8af: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v21765;

    // 0x1410ef8be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v21778;

    // 0x1410ef8ca: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
    *(uint64_t*)0x7fff001fef30 = v21791;

    // 0x1410ef8d9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t432;
    *(uint8_t*)0x7fff001fef3e = t433;
    *(uint8_t*)0x7fff001fef3d = t434;
    *(uint8_t*)0x7fff001fef3c = t435;
    *(uint8_t*)0x7fff001fef3b = t436;
    *(uint8_t*)0x7fff001fef3a = t437;
    *(uint8_t*)0x7fff001fef39 = t438;
    *(uint64_t*)0x7fff001fef38 = v21804;

    // 0x1410ef8e8: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
    *(uint64_t*)0x7fff001fef60 = v21817;

    // 0x1410ef94e: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v21927;

    // 0x1410ef975: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v21970;

    // 0x1410ef9d8: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v22096;

    // 0x1410ef9ed: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v22125;

    // 0x1410efa12: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x94;
    *(uint8_t*)0x7fff001fefa6 = 0x7e;
    *(uint8_t*)0x7fff001fefa5 = 0xb;
    *(uint8_t*)0x7fff001fefa4 = 0xad;
    *(uint8_t*)0x7fff001fefa3 = 0xaf;
    *(uint8_t*)0x7fff001fefa2 = 0x6f;
    *(uint8_t*)0x7fff001fefa1 = 0xa;
    *(uint64_t*)0x7fff001fefa0 = v22161;

    // 0x1410efadd: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0xa4;
    *(uint8_t*)0x7fff001fefae = 0x48;
    *(uint8_t*)0x7fff001fefad = 0x96;
    *(uint8_t*)0x7fff001fefac = 0x93;
    *(uint8_t*)0x7fff001fefab = 0x87;
    *(uint8_t*)0x7fff001fefaa = 0xd2;
    *(uint8_t*)0x7fff001fefa9 = 0x2;
    *(uint64_t*)0x7fff001fefa8 = v22169;

    // 0x1410efae5: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v22405;

    // 0x1410efaed: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v22413;

    // 0x1410efb53: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xf4;
    *(uint8_t*)0x7fff001fefdd = 0x9a;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0xdf;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v22542;

    // 0x1410efb79: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x45;
    *(uint8_t*)0x7fff001fefe6 = 0x62;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0x92;
    *(uint8_t*)0x7fff001fefe3 = 0xf;
    *(uint8_t*)0x7fff001fefe2 = 0xba;
    *(uint8_t*)0x7fff001fefe1 = 0xb7;
    *(uint64_t*)0x7fff001fefe0 = v22572;

    // 0x1410efbb1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0xa6;
    *(uint64_t*)0x7fff001fefe8 = v22625;

    // 0x141015ccb: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v22804;

    // 0x141015cdb: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t467;
    *(uint8_t*)0x7fff001fecce = t468;
    *(uint8_t*)0x7fff001feccd = t469;
    *(uint8_t*)0x7fff001feccc = t470;
    *(uint8_t*)0x7fff001feccb = t471;
    *(uint8_t*)0x7fff001fecca = t472;
    *(uint8_t*)0x7fff001fecc9 = t473;
    *(uint64_t*)0x7fff001fecc8 = v22831;

    // 0x141015d0b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4b6a11a45e6fd3cd;

    // 0x141015d12: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22874;

    // 0x141015d25: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4b6a11a45e6fd3ce;

    // 0x141015d2f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22904;

    // 0x141015d5a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v22844;

    // 0x141015d6e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaf0092e7c504bebc;

    // 0x141015d8e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t474;
    *(uint8_t*)0x7fff001fecc6 = t475;
    *(uint8_t*)0x7fff001fecc5 = t476;
    *(uint8_t*)0x7fff001fecc4 = t477;
    *(uint8_t*)0x7fff001fecc3 = t478;
    *(uint8_t*)0x7fff001fecc2 = t479;
    *(uint8_t*)0x7fff001fecc1 = t480;
    *(uint64_t*)0x7fff001fecc0 = v23009;

    // 0x141015d99: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t481;
    *(uint8_t*)0x7fff001fed06 = t482;
    *(uint8_t*)0x7fff001fed05 = t483;
    *(uint8_t*)0x7fff001fed04 = t484;
    *(uint8_t*)0x7fff001fed03 = t485;
    *(uint8_t*)0x7fff001fed02 = t486;
    *(uint8_t*)0x7fff001fed01 = t487;
    *(uint64_t*)0x7fff001fed00 = v23028;

    // 0x141015da5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t488;
    *(uint8_t*)0x7fff001fed5e = t489;
    *(uint8_t*)0x7fff001fed5d = t490;
    *(uint8_t*)0x7fff001fed5c = t491;
    *(uint8_t*)0x7fff001fed5b = t492;
    *(uint8_t*)0x7fff001fed5a = t493;
    *(uint8_t*)0x7fff001fed59 = t494;
    *(uint64_t*)0x7fff001fed58 = v23041;

    // 0x141015db1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xd2;
    *(uint8_t*)0x7fff001fecde = 0xb;
    *(uint8_t*)0x7fff001fecdd = 0x30;
    *(uint8_t*)0x7fff001fecdc = 0x19;
    *(uint8_t*)0x7fff001fecdb = 0x3c;
    *(uint8_t*)0x7fff001fecda = 0x8d;
    *(uint8_t*)0x7fff001fecd9 = 0xd1;
    *(uint64_t*)0x7fff001fecd8 = v23054;

    // 0x141015dbd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xcc;
    *(uint8_t*)0x7fff001fecd6 = 0x33;
    *(uint8_t*)0x7fff001fecd5 = 0x10;
    *(uint8_t*)0x7fff001fecd4 = 0xcf;
    *(uint8_t*)0x7fff001fecd3 = 0xd9;
    *(uint8_t*)0x7fff001fecd2 = 0x64;
    *(uint8_t*)0x7fff001fecd1 = 0x58;
    *(uint64_t*)0x7fff001fecd0 = v23067;

    // 0x141015dc9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v23080;

    // 0x141015dd8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v23093;

    // 0x141015de4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v23106;

    // 0x141015df3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t502;
    *(uint8_t*)0x7fff001fecbe = t503;
    *(uint8_t*)0x7fff001fecbd = t504;
    *(uint8_t*)0x7fff001fecbc = t505;
    *(uint8_t*)0x7fff001fecbb = t506;
    *(uint8_t*)0x7fff001fecba = t507;
    *(uint8_t*)0x7fff001fecb9 = t508;
    *(uint64_t*)0x7fff001fecb8 = v23119;

    // 0x141015e02: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t509;
    *(uint8_t*)0x7fff001fed46 = t510;
    *(uint8_t*)0x7fff001fed45 = t511;
    *(uint8_t*)0x7fff001fed44 = t512;
    *(uint8_t*)0x7fff001fed43 = t513;
    *(uint8_t*)0x7fff001fed42 = t514;
    *(uint8_t*)0x7fff001fed41 = t515;
    *(uint64_t*)0x7fff001fed40 = v23132;

    // 0x141015e11: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t516;
    *(uint8_t*)0x7fff001fed1e = t517;
    *(uint8_t*)0x7fff001fed1d = t518;
    *(uint8_t*)0x7fff001fed1c = t519;
    *(uint8_t*)0x7fff001fed1b = t520;
    *(uint8_t*)0x7fff001fed1a = t521;
    *(uint8_t*)0x7fff001fed19 = t522;
    *(uint64_t*)0x7fff001fed18 = v23145;

    // 0x141015e28: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t523;
    *(uint8_t*)0x7fff001fee1e = t524;
    *(uint8_t*)0x7fff001fee1d = t525;
    *(uint8_t*)0x7fff001fee1c = t526;
    *(uint8_t*)0x7fff001fee1b = t527;
    *(uint8_t*)0x7fff001fee1a = t528;
    *(uint8_t*)0x7fff001fee19 = t529;
    *(uint64_t*)0x7fff001fee18 = v23160;

    // 0x141015e34: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t530;
    *(uint8_t*)0x7fff001fecb6 = t531;
    *(uint8_t*)0x7fff001fecb5 = t532;
    *(uint8_t*)0x7fff001fecb4 = t533;
    *(uint8_t*)0x7fff001fecb3 = t534;
    *(uint8_t*)0x7fff001fecb2 = t535;
    *(uint8_t*)0x7fff001fecb1 = t536;
    *(uint64_t*)0x7fff001fecb0 = v23173;

    // 0x141015e43: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x94;
    *(uint8_t*)0x7fff001fecae = 0x7e;
    *(uint8_t*)0x7fff001fecad = 0xb;
    *(uint8_t*)0x7fff001fecac = 0xad;
    *(uint8_t*)0x7fff001fecab = 0xaf;
    *(uint8_t*)0x7fff001fecaa = 0x6f;
    *(uint8_t*)0x7fff001feca9 = 0xa;
    *(uint64_t*)0x7fff001feca8 = v23186;

    // 0x141015e52: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xa4;
    *(uint8_t*)0x7fff001fed0e = 0x48;
    *(uint8_t*)0x7fff001fed0d = 0x96;
    *(uint8_t*)0x7fff001fed0c = 0x93;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0xd2;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v23199;

    // 0x141015e61: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t537;
    *(uint8_t*)0x7fff001feca6 = t538;
    *(uint8_t*)0x7fff001feca5 = t539;
    *(uint8_t*)0x7fff001feca4 = t540;
    *(uint8_t*)0x7fff001feca3 = t541;
    *(uint8_t*)0x7fff001feca2 = t542;
    *(uint8_t*)0x7fff001feca1 = t543;
    *(uint64_t*)0x7fff001feca0 = v23212;

    // 0x141015e70: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v23225;
```
