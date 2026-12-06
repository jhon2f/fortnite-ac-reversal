# Devirtualized pseudocode — chain bdll_1803c3b39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3b39` |
| seed | `0xb06855e6a3a4b03e` |
| insns_emulated | `1017` |
| expected_insns | `925` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 910 |
| raw mem_writes | 1140 |
| stmts after lifting | 2050 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x86858cacb8c3f2a0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3370 - v2846)
    t3 = (v3525 + v3532)
    t4 = (v3534 - v3505)
    t5 = (v3550 + v3542)
    t6 = (v3573 + v3579)
    t7 = (v3860 + v3532)
    t8 = (v3867 - v3816)
    t9 = (v3886 - v3854)
   t10 = (v3902 + v3894)
   t11 = (v3959 - v2846)
   t12 = (v2846 - v3957)
   t13 = (v3997 - v3990)
   t14 = (v4015 + v4007)
   t15 = (v4038 - v4025)
   t16 = (v4054 + v4046)
   t17 = (v3990 + v4005)
   t18 = (v4064 + v4025)
   t19 = (v4072 + v4093)
   t20 = (v4975 ^ v4971)
   t21 = (v4977 * v4971)
   t22 = (v4988 >> 0x3c)
   t23 = (v4997 >> 0x20)
   t24 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t25 = (v5006 ^ v4984)
   t26 = (v5021 * v4971)
   t27 = (v5034 ^ v5032)
   t28 = (v5036 * v5032)
   t29 = (v5047 >> 0x3c)
   t30 = (v5056 >> 0x20)
   t31 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t32 = (v5065 ^ v5043)
   t33 = (v5072 * v5032)
   t34 = (v5028 ^ v5079)
   t35 = (v5090 ^ v5083)
   t36 = (v5101 ^ v5099)
   t37 = (v5103 * v5099)
   t38 = (v5114 >> 0x3c)
   t39 = (v5123 >> 0x20)
   t40 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t41 = (v5132 ^ v5110)
   t42 = (v5139 * v5099)
   t43 = (v5146 ^ v5079)
   t44 = (v5159 ^ v5157)
   t45 = (v5161 * v5157)
   t46 = (v5172 >> 0x3c)
   t47 = (v5181 >> 0x20)
   t48 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t49 = (v5197 ^ v5150)
   t50 = (v5199 | v5092)
   t51 = (v5190 ^ v5168)
   t52 = (v5213 * v5157)
   t53 = (v5220 ^ v5079)
   t54 = (v5231 ^ v5224)
   t55 = (v5233 | v5206)
   t56 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t57 = (v5307 ^ v5305)
   t58 = (v5309 * v5305)
   t59 = (v5320 >> 0x3c)
   t60 = (v5329 >> 0x20)
   t61 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t62 = zext<?>(v5345)
   t63 = (v5338 ^ v5316)
   t64 = (v5366 * v5305)
   t65 = (v5373 ^ v5079)
   t66 = (v5377 - v5013)
   t67 = (v5384 - v5285)
   t68 = (v5442 + v5392)
   t69 = (v5444 * v5353)
   t70 = (v5285 + v5597)
   t71 = (v5612 + v5013)
   t72 = (v5622 - v5614)
   t73 = (v5864 - v5597)
   t74 = (v5872 - v5645)
   t75 = (v5888 + v5880)
   t76 = (v5614 + v2792)
   t77 = (v5898 + v5645)
   t78 = (v5914 + v5906)
   t79 = (v5957 | v5964)
   t80 = (v6097 * v5964)
   t81 = (v5964 | v5951)
   t82 = (v6180 - v6172)
   t83 = (v6142 - v6172)
   t84 = (v6212 * v6120)
   t85 = (v6172 + v6224)
   t86 = (v6198 - v6224)
   t87 = (v6232 + v6224)
   t88 = -(v6240)
   t89 = (v6248 - v6272)
   t90 = (v6256 + v6272)
   t91 = (v6410 - v6392)
   t92 = (v6412 - v6334)
   t93 = (v6428 + v6420)
   t94 = (v6438 - v6440)
   t95 = (v6430 * v6487)
   t96 = (v6494 + v6402)
   t97 = (v6402 - v6440)
   t98 = (v6440 + v6528)
   t99 = (v6442 - v6528)
  t100 = -(v6558)
  t101 = (v6566 * v6476)
  t102 = (v6578 + v6574)
  t103 = (v6586 - v6574)
  t104 = (v6635 - v6637)
  t105 = (v6639 + v6647)
  t106 = (v6649 - v6705)
  t107 = (v6757 - v6705)
  t108 = (v6749 * v6807)
  t109 = (v6783 - v6809)
  t110 = (v6791 - v6809)
  t111 = (v6799 + v6809)
  t112 = (v6821 - v6839)
  t113 = (v6829 + v6839)
  t114 = (v6884 - v3011)
  t115 = (v6886 - v6343)
  t116 = (v6904 + v6902)
  t117 = (v6906 * v6487)
  t118 = (v6667 + v6914)
  t119 = (v6943 | v6807)
  t120 = (v6974 - v6976)
  t121 = (v6992 - v6990)
  t122 = (v6978 - v7006)
  t123 = (v7028 - v7006)
  t124 = (v7030 - v6976)
  t125 = (v7046 * v6957)
  t126 = (v7002 + v6990)
  t127 = (v7006 + v7058)
  t128 = (v7014 - v7058)
  t129 = (v7066 + v7058)
  t130 = -(v7074)
  t131 = (v7082 - v7108)
  t132 = (v7090 + v7108)
  t133 = (v6961 * v7180)
  t134 = (v7192 - v7168)
  t135 = (v7194 - v7188)
  t136 = (v7212 + v7210)
  t137 = (v7180 - v7188)
  t138 = (v7188 + v7168)
  t139 = (v7222 - v7238)
  t140 = (v7230 + v7238)
  t141 = (v7258 + v7250)
  t142 = (v6087 - v7356)
  t143 = (v7366 + v7358)
  t144 = (v7358 - v7376)
  t145 = (v7388 + v7380)
  t146 = (v7426 + v7356)
  t147 = (v7434 + v7376)
  t148 = (v7458 + v7450)
  t149 = (v7460 + v5930)
  t150 = (v7622 * v7620)
  t151 = (v7628 >> 0x20)
  t152 = (v7637 >> 0x3c)
  t153 = (v7630 >> (zext<64>(extract<7:0>(v7639)) & 0x3f))
  t154 = (v7646 ^ v7624)
  t155 = (v7653 * v7620)
  t156 = (v7660 ^ v7618)
  t157 = (v7671 * v7664)
  t158 = (v7677 ^ v7673)
  t159 = (v7664 * v7694)
  t160 = (v7700 ^ v7696)
  t161 = (v7719 * v7616)
  t162 = extract<127:64>((zext<?>(v7719) * zext<?>(v7616)))
  t163 = extract<63:0>(bvudiv(concat(v7722, v7721), zext<?>(v7508)))
  t164 = extract<63:0>(bvurem(concat(v7722, v7721), zext<?>(v7508)))
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2247)
  t222 = extract<55:48>(v2247)
  t223 = extract<47:40>(v2247)
  t224 = extract<39:32>(v2247)
  t225 = extract<31:24>(v2247)
  t226 = extract<23:16>(v2247)
  t227 = extract<15:8>(v2247)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2805)
  t250 = extract<55:48>(v2805)
  t251 = extract<47:40>(v2805)
  t252 = extract<39:32>(v2805)
  t253 = extract<31:24>(v2805)
  t254 = extract<23:16>(v2805)
  t255 = extract<15:8>(v2805)
  t256 = extract<63:56>(v2818)
  t257 = extract<55:48>(v2818)
  t258 = extract<47:40>(v2818)
  t259 = extract<39:32>(v2818)
  t260 = extract<31:24>(v2818)
  t261 = extract<23:16>(v2818)
  t262 = extract<15:8>(v2818)
  t263 = extract<63:56>(v2831)
  t264 = extract<55:48>(v2831)
  t265 = extract<47:40>(v2831)
  t266 = extract<39:32>(v2831)
  t267 = extract<31:24>(v2831)
  t268 = extract<23:16>(v2831)
  t269 = extract<15:8>(v2831)
  t270 = extract<63:56>(v2959)
  t271 = extract<55:48>(v2959)
  t272 = extract<47:40>(v2959)
  t273 = extract<39:32>(v2959)
  t274 = extract<31:24>(v2959)
  t275 = extract<23:16>(v2959)
  t276 = extract<15:8>(v2959)
  t277 = extract<63:56>(v2972)
  t278 = extract<55:48>(v2972)
  t279 = extract<47:40>(v2972)
  t280 = extract<39:32>(v2972)
  t281 = extract<31:24>(v2972)
  t282 = extract<23:16>(v2972)
  t283 = extract<15:8>(v2972)
  t284 = extract<63:56>(v2985)
  t285 = extract<55:48>(v2985)
  t286 = extract<47:40>(v2985)
  t287 = extract<39:32>(v2985)
  t288 = extract<31:24>(v2985)
  t289 = extract<23:16>(v2985)
  t290 = extract<15:8>(v2985)
  t291 = extract<63:56>(v2998)
  t292 = extract<55:48>(v2998)
  t293 = extract<47:40>(v2998)
  t294 = extract<39:32>(v2998)
  t295 = extract<31:24>(v2998)
  t296 = extract<23:16>(v2998)
  t297 = extract<15:8>(v2998)
  t298 = extract<63:56>(v3024)
  t299 = extract<55:48>(v3024)
  t300 = extract<47:40>(v3024)
  t301 = extract<39:32>(v3024)
  t302 = extract<31:24>(v3024)
  t303 = extract<23:16>(v3024)
  t304 = extract<15:8>(v3024)
  t305 = extract<63:56>(v3050)
  t306 = extract<55:48>(v3050)
  t307 = extract<47:40>(v3050)
  t308 = extract<39:32>(v3050)
  t309 = extract<31:24>(v3050)
  t310 = extract<23:16>(v3050)
  t311 = extract<15:8>(v3050)
  t312 = extract<63:56>(v3063)
  t313 = extract<55:48>(v3063)
  t314 = extract<47:40>(v3063)
  t315 = extract<39:32>(v3063)
  t316 = extract<31:24>(v3063)
  t317 = extract<23:16>(v3063)
  t318 = extract<15:8>(v3063)
  t319 = extract<63:56>(v3089)
  t320 = extract<55:48>(v3089)
  t321 = extract<47:40>(v3089)
  t322 = extract<39:32>(v3089)
  t323 = extract<31:24>(v3089)
  t324 = extract<23:16>(v3089)
  t325 = extract<15:8>(v3089)
  t326 = extract<63:56>(v3552)
  t327 = extract<55:48>(v3552)
  t328 = extract<47:40>(v3552)
  t329 = extract<39:32>(v3552)
  t330 = extract<31:24>(v3552)
  t331 = extract<23:16>(v3552)
  t332 = extract<15:8>(v3552)
  t333 = extract<63:56>(v3598)
  t334 = extract<55:48>(v3598)
  t335 = extract<47:40>(v3598)
  t336 = extract<39:32>(v3598)
  t337 = extract<31:24>(v3598)
  t338 = extract<23:16>(v3598)
  t339 = extract<15:8>(v3598)
  t340 = extract<63:56>(v3867)
  t341 = extract<55:48>(v3867)
  t342 = extract<47:40>(v3867)
  t343 = extract<39:32>(v3867)
  t344 = extract<31:24>(v3867)
  t345 = extract<23:16>(v3867)
  t346 = extract<15:8>(v3867)
  t347 = extract<63:56>(v3936)
  t348 = extract<55:48>(v3936)
  t349 = extract<47:40>(v3936)
  t350 = extract<39:32>(v3936)
  t351 = extract<31:24>(v3936)
  t352 = extract<23:16>(v3936)
  t353 = extract<15:8>(v3936)
  t354 = extract<63:56>(v4097)
  t355 = extract<55:48>(v4097)
  t356 = extract<47:40>(v4097)
  t357 = extract<39:32>(v4097)
  t358 = extract<31:24>(v4097)
  t359 = extract<23:16>(v4097)
  t360 = extract<15:8>(v4097)
  t361 = (extract<31:0>(v5303) & 0x1)
  t362 = extract<63:56>(v5346)
  t363 = extract<55:48>(v5346)
  t364 = extract<47:40>(v5346)
  t365 = extract<39:32>(v5346)
  t366 = extract<31:24>(v5345)
  t367 = extract<23:16>(v5345)
  t368 = extract<15:8>(v5345)
  t369 = extract<63:56>(v5930)
  t370 = extract<55:48>(v5930)
  t371 = extract<47:40>(v5930)
  t372 = extract<39:32>(v5930)
  t373 = extract<31:24>(v5930)
  t374 = extract<23:16>(v5930)
  t375 = extract<15:8>(v5930)
  t376 = extract<63:56>(v5966)
  t377 = extract<55:48>(v5966)
  t378 = extract<47:40>(v5966)
  t379 = extract<39:32>(v5966)
  t380 = extract<31:24>(v5966)
  t381 = extract<23:16>(v5966)
  t382 = extract<15:8>(v5966)
  t383 = extract<63:56>(v6105)
  t384 = extract<55:48>(v6105)
  t385 = extract<47:40>(v6105)
  t386 = extract<39:32>(v6105)
  t387 = extract<31:24>(v6105)
  t388 = extract<23:16>(v6105)
  t389 = extract<15:8>(v6105)
  t390 = extract<63:56>(v6120)
  t391 = extract<55:48>(v6120)
  t392 = extract<47:40>(v6120)
  t393 = extract<39:32>(v6120)
  t394 = extract<31:24>(v6120)
  t395 = extract<23:16>(v6120)
  t396 = extract<15:8>(v6120)
  t397 = extract<63:56>(v5938)
  t398 = extract<55:48>(v5938)
  t399 = extract<47:40>(v5938)
  t400 = extract<39:32>(v5938)
  t401 = extract<31:24>(v5938)
  t402 = extract<23:16>(v5938)
  t403 = extract<15:8>(v5938)
  t404 = extract<63:56>(v6298)
  t405 = extract<55:48>(v6298)
  t406 = extract<47:40>(v6298)
  t407 = extract<39:32>(v6298)
  t408 = extract<31:24>(v6298)
  t409 = extract<23:16>(v6298)
  t410 = extract<15:8>(v6298)
  t411 = extract<63:56>(v6614)
  t412 = extract<55:48>(v6614)
  t413 = extract<47:40>(v6614)
  t414 = extract<39:32>(v6614)
  t415 = extract<31:24>(v6614)
  t416 = extract<23:16>(v6614)
  t417 = extract<15:8>(v6614)
  t418 = extract<63:56>(v6863)
  t419 = extract<55:48>(v6863)
  t420 = extract<47:40>(v6863)
  t421 = extract<39:32>(v6863)
  t422 = extract<31:24>(v6863)
  t423 = extract<23:16>(v6863)
  t424 = extract<15:8>(v6863)
  t425 = extract<63:56>(v6918)
  t426 = extract<55:48>(v6918)
  t427 = extract<47:40>(v6918)
  t428 = extract<39:32>(v6918)
  t429 = extract<31:24>(v6918)
  t430 = extract<23:16>(v6918)
  t431 = extract<15:8>(v6918)
  t432 = extract<63:56>(v7134)
  t433 = extract<55:48>(v7134)
  t434 = extract<47:40>(v7134)
  t435 = extract<39:32>(v7134)
  t436 = extract<31:24>(v7134)
  t437 = extract<23:16>(v7134)
  t438 = extract<15:8>(v7134)
  t439 = extract<63:56>(v6498)
  t440 = extract<55:48>(v6498)
  t441 = extract<47:40>(v6498)
  t442 = extract<39:32>(v6498)
  t443 = extract<31:24>(v6498)
  t444 = extract<23:16>(v6498)
  t445 = extract<15:8>(v6498)
  t446 = extract<63:56>(v7272)
  t447 = extract<55:48>(v7272)
  t448 = extract<47:40>(v7272)
  t449 = extract<39:32>(v7272)
  t450 = extract<31:24>(v7272)
  t451 = extract<23:16>(v7272)
  t452 = extract<15:8>(v7272)
  t453 = extract<63:56>(v7544)
  t454 = extract<55:48>(v7544)
  t455 = extract<47:40>(v7544)
  t456 = extract<39:32>(v7544)
  t457 = extract<31:24>(v7544)
  t458 = extract<23:16>(v7544)
  t459 = extract<15:8>(v7544)
  t460 = extract<63:56>(v7502)
  t461 = extract<55:48>(v7502)
  t462 = extract<47:40>(v7502)
  t463 = extract<39:32>(v7502)
  t464 = extract<31:24>(v7502)
  t465 = extract<23:16>(v7502)
  t466 = extract<15:8>(v7502)
  t467 = extract<63:56>(v7536)
  t468 = extract<55:48>(v7536)
  t469 = extract<47:40>(v7536)
  t470 = extract<39:32>(v7536)
  t471 = extract<31:24>(v7536)
  t472 = extract<23:16>(v7536)
  t473 = extract<15:8>(v7536)
  t474 = (v7530 & v7679)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810a2d7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18126b7e1: mov rbp, rsp
    rbp = v2770;

    // 0x18126b7eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18126b7f3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18126b7ff: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18126b80b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18126b81a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18126b829: sub rdi, rsi
    rdi = t1;

    // 0x18126b852: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18126b874: or rdx, rax
    rdx = v2873;

    // 0x18126b877: imul rdi, rdx
    rdi = v2848;

    // 0x18126b87f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18126b88b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18126b89a: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x18126b8a9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18126b8b5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18126b8c1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18126b8df: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18126b8eb: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18126b8fa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18126b906: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18126b920: mov r11, r8
    r11 = v3102;

    // 0x18126b92d: mov rdi, r8
    rdi = v3102;

    // 0x18126b943: or r14, r10
    r14 = v3117;

    // 0x18126b946: mov r15, rsi
    r15 = v2846;

    // 0x18126b94c: mov rcx, r9
    rcx = v2892;

    // 0x18126b94f: imul r15, r9
    r15 = v3167;

    // 0x18126b95d: or rdi, r10
    rdi = v3117;

    // 0x18126b994: mov r9, qword ptr [rbp - 0x60]
    r9 = v2894;

    // 0x18126b9a8: imul r15, rax
    r15 = v3257;

    // 0x18126b9af: imul rdi, rax
    rdi = v3221;

    // 0x18126b9ee: imul r11, rax
    r11 = v3340;

    // 0x18126b9f5: mov rdi, r13
    rdi = v2985;

    // 0x18126b9f8: sub rdi, rsi
    rdi = t2;

    // 0x18126b9fb: imul rdi, rdx
    rdi = v3372;

    // 0x18126ba10: mov rdi, rsi
    rdi = v2846;

    // 0x18126ba16: mov r11, rdi
    r11 = v3406;

    // 0x18126ba29: imul r14, rcx
    r14 = v3426;

    // 0x18126ba53: mov rdx, rax
    rdx = v2873;

    // 0x18126ba56: imul r15, rax
    r15 = v3465;

    // 0x18126ba7e: mov r13, qword ptr [rbp - 0x30]
    r13 = v3050;

    // 0x18126ba82: add r11, r13
    r11 = t3;

    // 0x18126ba85: sub r11, rax
    r11 = t4;

    // 0x18126ba92: add r15, r11
    r15 = t5;

    // 0x18126ba9c: mov r11, r15
    r11 = v3552;

    // 0x18126ba9f: imul r11, rdx
    r11 = v3571;

    // 0x18126bab7: add r11, r15
    r11 = t6;

    // 0x18126baf2: imul r10, rcx
    r10 = v3647;

    // 0x18126bb3d: imul r15, rax
    r15 = v3728;

    // 0x18126bb6b: imul r12, rdx
    r12 = v3778;

    // 0x18126bb7f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3076;

    // 0x18126bb97: imul r12, rcx
    r12 = v3835;

    // 0x18126bba8: add rax, r13
    rax = t7;

    // 0x18126bbb2: sub rax, r14
    rax = t8;

    // 0x18126bbb5: sub rax, r12
    rax = t9;

    // 0x18126bbc2: add r13, rax
    r13 = t10;

    // 0x18126bbd5: mov r12, rdx
    r12 = v3489;

    // 0x18126bbd8: imul r13, rdx
    r13 = v3904;

    // 0x18126bbdc: add r14, r13
    r14 = v3932;

    // 0x18126bbed: mov r14, qword ptr [rbp - 0x10]
    r14 = v3089;

    // 0x18126bbf1: mov r10, r14
    r10 = v3957;

    // 0x18126bbf4: sub r10, rsi
    r10 = t11;

    // 0x18126bbf7: imul r10, qword ptr [rbp - 0x28]
    r10 = v3961;

    // 0x18126bbfc: mov rax, qword ptr [r10 + rsi]
    rax = v3362;

    // 0x18126bc11: mov r13, rbx
    r13 = v2844;

    // 0x18126bc17: sub rsi, r14
    rsi = t12;

    // 0x18126bc1a: mov r15, r14
    r15 = v3957;

    // 0x18126bc1d: sub rsi, rdx
    rsi = t13;

    // 0x18126bc2a: add r10, rsi
    r10 = t14;

    // 0x18126bc2d: imul r10, rcx
    r10 = v4017;

    // 0x18126bc41: sub rax, r10
    rax = t15;

    // 0x18126bc4e: add r14, rax
    r14 = t16;

    // 0x18126bc51: add rdx, r15
    rdx = t17;

    // 0x18126bc54: add rdx, r10
    rdx = t18;

    // 0x18126bc57: mov rcx, r12
    rcx = v3930;

    // 0x18126bc5e: imul r14, r12
    r14 = v4056;

    // 0x18126bc62: add rdx, r14
    rdx = t19;

    // 0x18126bc8d: imul r10, rax
    r10 = v4135;

    // 0x18126bc9e: mov r11, r8
    r11 = v3102;

    // 0x18126bca1: xor r11, rax
    r11 = v4164;

    // 0x18126bca8: mov rcx, r11
    rcx = v4175;

    // 0x18126bcaf: mov rdi, r11
    rdi = v4175;

    // 0x18126bccd: mov r10, r8
    r10 = v3102;

    // 0x18126bcd0: xor r10, rax
    r10 = v4223;

    // 0x18126bcd7: mov rcx, r10
    rcx = v4234;

    // 0x18126bcde: mov r11, r10
    r11 = v4234;

    // 0x18126bd09: mov r15, r8
    r15 = v3102;

    // 0x18126bd0c: xor r15, r11
    r15 = v4291;

    // 0x18126bd13: mov rcx, r15
    rcx = v4302;

    // 0x18126bd1a: mov r10, r15
    r10 = v4302;

    // 0x18126bd38: mov r15, r8
    r15 = v3102;

    // 0x18126bd3b: xor r15, r11
    r15 = v4349;

    // 0x18126bd42: mov rcx, r15
    rcx = v4360;

    // 0x18126bd49: mov r12, r15
    r12 = v4360;

    // 0x18126bd8b: xor r8, r11
    r8 = v4441;

    // 0x18126bd92: mov rcx, r8
    rcx = v4450;

    // 0x18126bd99: mov r15, r8
    r15 = v4450;

    // 0x18126bdc5: mov rsi, rcx
    rsi = v4511;

    // 0x18126bdd6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3076;

    // 0x18126bdda: mov r10, rdx
    r10 = v4533;

    // 0x18126bddd: xor r10, r8
    r10 = v4531;

    // 0x18126bde4: mov rcx, r10
    rcx = v4544;

    // 0x18126bdeb: mov rdi, r10
    rdi = v4544;

    // 0x18126bdff: mov r15, rdx
    r15 = v4533;

    // 0x18126be02: mov r9, rdx
    r9 = v4533;

    // 0x18126be05: xor r15, r11
    r15 = v4573;

    // 0x18126be0c: mov rcx, r15
    rcx = v4586;

    // 0x18126be13: mov r12, r15
    r12 = v4586;

    // 0x18126be45: mov r11, rdx
    r11 = v4533;

    // 0x18126be48: xor r11, r8
    r11 = v4653;

    // 0x18126be4f: mov rcx, r11
    rcx = v4664;

    // 0x18126be56: mov r15, r11
    r15 = v4664;

    // 0x18126be7e: mov rsi, qword ptr [rbp - 8]
    rsi = v3175;

    // 0x18126be92: sub r8, rax
    r8 = v4746;

    // 0x18126be95: imul r8, rdx
    r8 = v4748;

    // 0x18126beaa: mov r15, r9
    r15 = v4577;

    // 0x18126bead: xor r15, r11
    r15 = v4769;

    // 0x18126beb4: mov rcx, r15
    rcx = v4780;

    // 0x18126bebb: mov r12, r15
    r12 = v4780;

    // 0x18126beed: mov r11, rdx
    r11 = v4850;

    // 0x18126befe: mov r10, r9
    r10 = v4577;

    // 0x18126bf01: xor r10, rsi
    r10 = v4870;

    // 0x18126bf08: mov rcx, r10
    rcx = v4881;

    // 0x18126bf0f: mov rdx, r10
    rdx = v4881;

    // 0x18126bf2a: add r8, rax
    r8 = v4756;

    // 0x18126bf2d: mov rcx, rdx
    rcx = v4921;

    // 0x18126bf4e: mov rax, qword ptr [rbp - 0x58]
    rax = v2998;

    // 0x18126bf52: mov rdi, rax
    rdi = v4973;

    // 0x18126bf55: xor rdi, rsi
    rdi = t20;

    // 0x18126bf58: imul rdi, rsi
    rdi = t21;

    // 0x18126bf5c: mov rcx, rdi
    rcx = v4984;

    // 0x18126bf5f: shr rcx, 0x3c
    rcx = t22;

    // 0x18126bf63: mov r10, rdi
    r10 = v4984;

    // 0x18126bf66: shr r10, 0x20
    r10 = t23;

    // 0x18126bf6a: shr r10, cl
    r10 = t24;

    // 0x18126bf6d: add rbx, r8
    rbx = v4939;

    // 0x18126bf70: xor r10, rdi
    r10 = t25;

    // 0x18126bf73: imul r10, rsi
    r10 = t26;

    // 0x18126bf81: mov r8, rax
    r8 = v4973;

    // 0x18126bf84: xor r8, rsi
    r8 = t27;

    // 0x18126bf87: imul r8, rsi
    r8 = t28;

    // 0x18126bf8b: mov rcx, r8
    rcx = v5043;

    // 0x18126bf8e: shr rcx, 0x3c
    rcx = t29;

    // 0x18126bf92: mov rdi, r8
    rdi = v5043;

    // 0x18126bf95: shr rdi, 0x20
    rdi = t30;

    // 0x18126bf99: shr rdi, cl
    rdi = t31;

    // 0x18126bf9c: xor rdi, r8
    rdi = t32;

    // 0x18126bf9f: imul rdi, rsi
    rdi = t33;

    // 0x18126bfa3: xor r10, rdi
    r10 = t34;

    // 0x18126bfb0: xor rsi, r10
    rsi = t35;

    // 0x18126bfbd: mov r11, rax
    r11 = v4973;

    // 0x18126bfc0: xor r11, r10
    r11 = t36;

    // 0x18126bfc3: imul r11, r10
    r11 = t37;

    // 0x18126bfc7: mov rcx, r11
    rcx = v5110;

    // 0x18126bfca: shr rcx, 0x3c
    rcx = t38;

    // 0x18126bfce: mov r8, r11
    r8 = v5110;

    // 0x18126bfd1: shr r8, 0x20
    r8 = t39;

    // 0x18126bfd5: shr r8, cl
    r8 = t40;

    // 0x18126bfd8: xor r8, r11
    r8 = t41;

    // 0x18126bfdb: imul r8, r10
    r8 = t42;

    // 0x18126bfdf: xor r8, rdi
    r8 = t43;

    // 0x18126bfec: mov r11, rax
    r11 = v4973;

    // 0x18126bfef: xor r11, r10
    r11 = t44;

    // 0x18126bff2: imul r11, r10
    r11 = t45;

    // 0x18126bff6: mov rcx, r11
    rcx = v5168;

    // 0x18126bff9: shr rcx, 0x3c
    rcx = t46;

    // 0x18126bffd: mov r15, r11
    r15 = v5168;

    // 0x18126c000: shr r15, 0x20
    r15 = t47;

    // 0x18126c004: shr r15, cl
    r15 = t48;

    // 0x18126c011: xor rcx, r8
    rcx = t49;

    // 0x18126c014: or rcx, rsi
    rcx = t50;

    // 0x18126c017: xor r15, r11
    r15 = t51;

    // 0x18126c01a: imul r15, r10
    r15 = t52;

    // 0x18126c01e: xor r15, rdi
    r15 = t53;

    // 0x18126c02b: xor r8, r15
    r8 = t54;

    // 0x18126c02e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3688;

    // 0x18126c054: imul rsi, rdx
    rsi = v5264;

    // 0x18126c05a: or r8, rcx
    r8 = t55;

    // 0x18126c05d: sete dl
    rdx = t56;

    // 0x18126c06a: mov r11, rax
    r11 = v4973;

    // 0x18126c06d: xor r11, r10
    r11 = t57;

    // 0x18126c070: imul r11, r10
    r11 = t58;

    // 0x18126c074: mov rcx, r11
    rcx = v5316;

    // 0x18126c077: shr rcx, 0x3c
    rcx = t59;

    // 0x18126c07b: mov r8, r11
    r8 = v5316;

    // 0x18126c07e: shr r8, 0x20
    r8 = t60;

    // 0x18126c082: shr r8, cl
    r8 = t61;

    // 0x18126c085: and edx, r15d
    rdx = t62;

    // 0x18126c088: mov rax, rdx
    rax = v5346;

    // 0x18126c08f: xor r8, r11
    r8 = t63;

    // 0x18126c092: imul r8, r10
    r8 = t64;

    // 0x18126c096: xor r8, rdi
    r8 = t65;

    // 0x18126c099: sub r8, rbx
    r8 = t66;

    // 0x18126c09c: sub r8, rsi
    r8 = t67;

    // 0x18126c0a9: mov rdx, r9
    rdx = v4577;

    // 0x18126c0ac: mov r15, r9
    r15 = v4577;

    // 0x18126c0af: xor r15, r11
    r15 = v5400;

    // 0x18126c0b6: mov rcx, r15
    rcx = v5413;

    // 0x18126c0bd: mov r10, r15
    r10 = v5413;

    // 0x18126c0d1: add rdi, r8
    rdi = t68;

    // 0x18126c0e5: mov r15, r9
    r15 = v4577;

    // 0x18126c0e8: xor r15, r11
    r15 = v5463;

    // 0x18126c0ef: mov rcx, r15
    rcx = v5474;

    // 0x18126c0f6: mov r8, r15
    r8 = v5474;

    // 0x18126c0fd: shr r8, cl
    r8 = v5489;

    // 0x18126c121: mov r15, r9
    r15 = v4577;

    // 0x18126c124: xor r15, r10
    r15 = v5530;

    // 0x18126c12b: mov rcx, r15
    rcx = v5541;

    // 0x18126c132: mov r12, r15
    r12 = v5541;

    // 0x18126c153: imul rdi, rax
    rdi = t69;

    // 0x18126c157: mov r9, qword ptr [rbp - 0x48]
    r9 = v3930;

    // 0x18126c161: lea r15, [rsi + rdi]
    r15 = t70;

    // 0x18126c165: add r15, rbx
    r15 = t71;

    // 0x18126c172: sub r10, r15
    r10 = t72;

    // 0x18126c17d: imul r10, rax
    r10 = v5624;

    // 0x18126c192: mov rax, rdx
    rax = v5402;

    // 0x18126c195: xor rax, r11
    rax = v5658;

    // 0x18126c19c: mov rcx, rax
    rcx = v5669;

    // 0x18126c1a3: mov r12, rax
    r12 = v5669;

    // 0x18126c1d3: mov r9, qword ptr [rbp - 0x18]
    r9 = v4097;

    // 0x18126c1fa: mov r11, rcx
    r11 = v5772;

    // 0x18126c207: mov r9, rdx
    r9 = v5402;

    // 0x18126c20a: xor r9, rax
    r9 = v5776;

    // 0x18126c211: mov rcx, r9
    rcx = v5787;

    // 0x18126c218: mov rdx, r9
    rdx = v5787;

    // 0x18126c237: mov rax, rdx
    rax = v5836;

    // 0x18126c240: sub rax, rdi
    rax = t73;

    // 0x18126c243: sub rax, r10
    rax = t74;

    // 0x18126c250: add rcx, rax
    rcx = t75;

    // 0x18126c253: add r15, qword ptr [rbp - 0x70]
    r15 = t76;

    // 0x18126c257: add r15, r10
    r15 = t77;

    // 0x18126c264: add rax, r15
    rax = t78;

    // 0x18126c26b: mov r13, r11
    r13 = v5818;

    // 0x18126c26e: add rax, rcx
    rax = v5916;

    // 0x18126c271: mov rbx, rax
    rbx = v5930;

    // 0x18126c27b: mov rax, qword ptr [rbp - 0x40]
    rax = v5272;

    // 0x18126c27f: mov rcx, rax
    rcx = v5951;

    // 0x18126c282: mov r8, qword ptr [rbp - 0x20]
    r8 = v5632;

    // 0x18126c289: mov r12, qword ptr [rbp - 0x80]
    r12 = v5346;

    // 0x18126c28d: or rcx, r12
    rcx = t79;

    // 0x18126c29e: mov r15, qword ptr [rbp - 0x28]
    r15 = v4511;

    // 0x18126c2b0: add rdx, r10
    rdx = v5992;

    // 0x18126c2b3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4728;

    // 0x18126c2b7: imul rdx, rsi
    rdx = v5994;

    // 0x18126c2d2: mov r11, qword ptr [rbp - 8]
    r11 = v4850;

    // 0x18126c2e1: sub r10, rdx
    r10 = v6019;

    // 0x18126c2f1: imul rdx, rax
    rdx = v6064;

    // 0x18126c30c: imul rdx, r12
    rdx = t80;

    // 0x18126c317: or r12, rax
    r12 = t81;

    // 0x18126c31e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2818;

    // 0x18126c325: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5744;

    // 0x18126c32c: sub rdx, r14
    rdx = v6138;

    // 0x18126c32f: mov rax, r15
    rax = v5986;

    // 0x18126c33a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3050;

    // 0x18126c33e: sub rdi, rcx
    rdi = v6158;

    // 0x18126c341: imul rdi, rsi
    rdi = v6160;

    // 0x18126c345: add rax, rdi
    rax = v6168;

    // 0x18126c348: mov r9, qword ptr [rbp - 0x58]
    r9 = v2998;

    // 0x18126c34c: sub r9, rax
    r9 = t82;

    // 0x18126c34f: sub r9, r14
    r9 = v6182;

    // 0x18126c352: sub rdx, rax
    rdx = t83;

    // 0x18126c355: mov rsi, rdx
    rsi = v6198;

    // 0x18126c35c: sub r9, rsi
    r9 = v6190;

    // 0x18126c35f: imul r9, r12
    r9 = t84;

    // 0x18126c363: add r9, rsi
    r9 = v6220;

    // 0x18126c366: add rdi, rcx
    rdi = v6168;

    // 0x18126c369: add rax, r9
    rax = t85;

    // 0x18126c36c: sub rdx, r9
    rdx = t86;

    // 0x18126c36f: add rdi, r9
    rdi = t87;

    // 0x18126c372: neg rax
    rax = t88;

    // 0x18126c375: imul rax, r8
    rax = v6264;

    // 0x18126c379: sub rdx, rax
    rdx = t89;

    // 0x18126c37c: add rdi, rax
    rdi = t90;

    // 0x18126c37f: mov r8, r13
    r8 = v5928;

    // 0x18126c386: add rdi, rdx
    rdi = v6284;

    // 0x18126c389: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x18126c39e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3988;

    // 0x18126c3d2: or r13, qword ptr [rbp - 0x108]
    r13 = v2924;

    // 0x18126c3e3: mov r11, qword ptr [rbp - 0x68]
    r11 = v3011;

    // 0x18126c3ed: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2831;

    // 0x18126c3f4: sub rdx, r11
    rdx = t91;

    // 0x18126c3f7: sub rdx, rcx
    rdx = t92;

    // 0x18126c404: add rbx, rdx
    rbx = t93;

    // 0x18126c407: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2959;

    // 0x18126c40e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3063;

    // 0x18126c415: sub rdx, rsi
    rdx = t94;

    // 0x18126c418: mov rcx, r15
    rcx = v5986;

    // 0x18126c41f: mov rdi, r8
    rdi = v6292;

    // 0x18126c426: or r13, r8
    r13 = v6292;

    // 0x18126c429: mov r8, qword ptr [rbp - 0x78]
    r8 = v5966;

    // 0x18126c42d: or r13, r8
    r13 = v6476;

    // 0x18126c430: mov r14, qword ptr [rbp - 8]
    r14 = v4850;

    // 0x18126c434: or r13, r14
    r13 = v6478;

    // 0x18126c437: imul rbx, r13
    rbx = t95;

    // 0x18126c43b: add rbx, rax
    rbx = t96;

    // 0x18126c43e: sub rax, rsi
    rax = t97;

    // 0x18126c441: sub rax, rcx
    rax = v6506;

    // 0x18126c444: mov r9, qword ptr [rbp - 0x10]
    r9 = v4728;

    // 0x18126c448: imul rax, r9
    rax = v6514;

    // 0x18126c44c: add rax, rcx
    rax = v6524;

    // 0x18126c44f: add rsi, rax
    rsi = t98;

    // 0x18126c452: sub rdx, rax
    rdx = t99;

    // 0x18126c455: mov rcx, rdx
    rcx = v6544;

    // 0x18126c45c: add rax, rcx
    rax = v6528;

    // 0x18126c45f: neg rax
    rax = t100;

    // 0x18126c462: imul rax, r8
    rax = t101;

    // 0x18126c466: add rsi, rcx
    rsi = v6536;

    // 0x18126c469: sub rdx, rcx
    rdx = v6544;

    // 0x18126c46c: add rsi, rax
    rsi = t102;

    // 0x18126c46f: sub rdx, rax
    rdx = t103;

    // 0x18126c476: add rdx, rsi
    rdx = v6594;

    // 0x18126c479: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x18126c481: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2972;

    // 0x18126c488: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3505;

    // 0x18126c48f: sub rdi, rdx
    rdi = t104;

    // 0x18126c49c: add rdi, rax
    rdi = t105;

    // 0x18126c49f: mov rax, r15
    rax = v5986;

    // 0x18126c4ba: sub rcx, rax
    rcx = v6675;

    // 0x18126c4ca: imul r11, r9
    r11 = v6693;

    // 0x18126c4ce: lea rsi, [rax + r11]
    rsi = v6701;

    // 0x18126c4d5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5759;

    // 0x18126c4df: sub rdi, rsi
    rdi = t106;

    // 0x18126c4e2: mov rcx, rdi
    rcx = v6725;

    // 0x18126c4e9: sub r8, rcx
    r8 = v6717;

    // 0x18126c4f9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3552;

    // 0x18126c500: sub r9, rsi
    r9 = t107;

    // 0x18126c503: add rax, qword ptr [rbp - 0xe8]
    rax = v3579;

    // 0x18126c50d: sub r9, rcx
    r9 = v6759;

    // 0x18126c510: sub rdi, rcx
    rdi = v6725;

    // 0x18126c513: add rax, rcx
    rax = v6775;

    // 0x18126c516: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6120;

    // 0x18126c51a: imul r8, rsi
    r8 = t108;

    // 0x18126c51e: sub r9, r8
    r9 = t109;

    // 0x18126c521: sub rdi, r8
    rdi = t110;

    // 0x18126c524: add rax, r8
    rax = t111;

    // 0x18126c527: mov r14, qword ptr [rbp - 0x20]
    r14 = v5632;

    // 0x18126c52b: imul r9, r14
    r9 = v6813;

    // 0x18126c52f: sub rdi, r9
    rdi = t112;

    // 0x18126c532: add rax, r9
    rax = t113;

    // 0x18126c53a: add rax, rdi
    rax = v6851;

    // 0x18126c53d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x18126c548: mov rax, qword ptr [rbp - 0xf8]
    rax = v2985;

    // 0x18126c54f: sub rax, qword ptr [rbp - 0x68]
    rax = t114;

    // 0x18126c553: sub rax, r12
    rax = t115;

    // 0x18126c556: mov rcx, rax
    rcx = v6894;

    // 0x18126c563: add rax, rcx
    rax = t116;

    // 0x18126c566: imul rax, r13
    rax = t117;

    // 0x18126c56a: add r15, rax
    r15 = t118;

    // 0x18126c574: mov r8, qword ptr [rbp - 0x10]
    r8 = v4728;

    // 0x18126c578: mov rax, r8
    rax = v6937;

    // 0x18126c57b: mov r13, qword ptr [rbp - 8]
    r13 = v4850;

    // 0x18126c57f: or rax, r13
    rax = v6939;

    // 0x18126c582: or rax, rsi
    rax = t119;

    // 0x18126c585: mov r12, rsi
    r12 = v6807;

    // 0x18126c588: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4511;

    // 0x18126c58c: or rax, rcx
    rax = v6950;

    // 0x18126c59d: mov r15, qword ptr [rbp - 0x130]
    r15 = v3024;

    // 0x18126c5a4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3973;

    // 0x18126c5ab: sub r15, rdi
    r15 = t120;

    // 0x18126c5b2: lea rdx, [rdi + rcx]
    rdx = v6976;

    // 0x18126c5b6: mov r9, qword ptr [rbp - 0x140]
    r9 = v2805;

    // 0x18126c5bd: sub r9, rdx
    r9 = t121;

    // 0x18126c5c0: imul r9, r8
    r9 = v6994;

    // 0x18126c5c4: add rcx, r9
    rcx = v7002;

    // 0x18126c5c7: sub r15, rcx
    r15 = t122;

    // 0x18126c5ca: mov rsi, r15
    rsi = v7014;

    // 0x18126c5d1: mov r13, qword ptr [rbp - 0x138]
    r13 = v3037;

    // 0x18126c5d8: sub r13, rcx
    r13 = t123;

    // 0x18126c5db: sub r13, rdi
    r13 = t124;

    // 0x18126c5de: sub r13, rsi
    r13 = v7038;

    // 0x18126c5e1: imul r13, r12
    r13 = t125;

    // 0x18126c5e5: add r13, rsi
    r13 = v7054;

    // 0x18126c5e8: add r9, rdx
    r9 = t126;

    // 0x18126c5eb: add rcx, r13
    rcx = t127;

    // 0x18126c5ee: sub r15, r13
    r15 = t128;

    // 0x18126c5f1: add r9, r13
    r9 = t129;

    // 0x18126c5f4: neg rcx
    rcx = t130;

    // 0x18126c5f7: mov r8, r14
    r8 = v6837;

    // 0x18126c5fa: imul rcx, r14
    rcx = v7098;

    // 0x18126c5fe: sub r15, rcx
    r15 = t131;

    // 0x18126c601: add r9, rcx
    r9 = t132;

    // 0x18126c604: mov r14, qword ptr [rbp - 0x18]
    r14 = v6292;

    // 0x18126c60c: add r9, r15
    r9 = v7120;

    // 0x18126c60f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x18126c623: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3076;

    // 0x18126c627: mov r9, qword ptr [rbp - 0x30]
    r9 = v6352;

    // 0x18126c63b: imul rax, rcx
    rax = t133;

    // 0x18126c63f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3867;

    // 0x18126c646: sub rdx, r9
    rdx = t134;

    // 0x18126c649: sub rdx, rax
    rdx = t135;

    // 0x18126c64c: mov rdi, rdx
    rdi = v7202;

    // 0x18126c659: add rdx, rdi
    rdx = t136;

    // 0x18126c65c: sub rcx, rax
    rcx = t137;

    // 0x18126c65f: add rax, r9
    rax = t138;

    // 0x18126c662: imul rdx, r8
    rdx = v7214;

    // 0x18126c666: sub rcx, rdx
    rcx = t139;

    // 0x18126c669: add rax, rdx
    rax = t140;

    // 0x18126c676: add rdx, rax
    rdx = t141;

    // 0x18126c67d: add rdx, rcx
    rdx = v7260;

    // 0x18126c688: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4921;

    // 0x18126c68f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5836;

    // 0x18126c6a7: mov rdx, rcx
    rdx = v7313;

    // 0x18126c6bb: add rcx, rax
    rcx = v7325;

    // 0x18126c6c6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6105;

    // 0x18126c6cd: sub r10, rdx
    r10 = t142;

    // 0x18126c6da: add rax, r10
    rax = t143;

    // 0x18126c6dd: imul rax, r8
    rax = v7368;

    // 0x18126c6e1: sub r10, rax
    r10 = t144;

    // 0x18126c6ee: add rcx, r10
    rcx = t145;

    // 0x18126c6f5: add r11, qword ptr [rbp - 0x60]
    r11 = v2894;

    // 0x18126c700: add r11, qword ptr [rbp - 0xa0]
    r11 = v7410;

    // 0x18126c70e: add r11, rdx
    r11 = t146;

    // 0x18126c711: add r11, rax
    r11 = t147;

    // 0x18126c714: add r11, rcx
    r11 = v7442;

    // 0x18126c721: add rax, r11
    rax = t148;

    // 0x18126c724: add rax, qword ptr [rbp - 0x90]
    rax = t149;

    // 0x18126c732: pop rbp
    rbp = v2057;

    // 0x1803956dd: mov rsp, r12
    rsp = v7142;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6298;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6614;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6863;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6918;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7134;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6498;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7272;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7518;

    // 0x18014a178: mov rax, rcx
    rax = v7516;

    // 0x18014a185: mov rsi, rcx
    rsi = v7516;

    // 0x18014a188: imul rsi, r11
    rsi = t150;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7624;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t151;

    // 0x18014a193: mov rcx, rsi
    rcx = v7624;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t152;

    // 0x18014a19a: shr rdx, cl
    rdx = t153;

    // 0x18014a19d: xor rdx, rsi
    rdx = t154;

    // 0x18014a1a0: imul rdx, r11
    rdx = t155;

    // 0x18014a1a4: xor rdx, rax
    rdx = t156;

    // 0x18014a1b1: imul rax, rdx
    rax = t157;

    // 0x18014a1bf: xor rcx, rax
    rcx = t158;

    // 0x18014a1d1: imul rdx, rax
    rdx = t159;

    // 0x18014a1df: xor rsi, rdx
    rsi = t160;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7679;

    // 0x18014a1ea: mov rax, r11
    rax = v7709;

    // 0x18014a1ed: mul r10
    rax = t161;
    rdx = t162;

    // 0x18014a1f0: div r8
    rax = t163;
    rdx = t164;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee7f = t172;
    *(uint8_t*)0x7fff001fee7e = t173;
    *(uint8_t*)0x7fff001fee7d = t174;
    *(uint8_t*)0x7fff001fee7c = t175;
    *(uint8_t*)0x7fff001fee7b = t176;
    *(uint8_t*)0x7fff001fee7a = t177;
    *(uint8_t*)0x7fff001fee79 = t178;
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
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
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
    *(uint8_t*)0x7fff001feebf = t186;
    *(uint8_t*)0x7fff001feebe = t187;
    *(uint8_t*)0x7fff001feebd = t188;
    *(uint8_t*)0x7fff001feebc = t189;
    *(uint8_t*)0x7fff001feebb = t190;
    *(uint8_t*)0x7fff001feeba = t191;
    *(uint8_t*)0x7fff001feeb9 = t192;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t193;
    *(uint8_t*)0x7fff001feec6 = t194;
    *(uint8_t*)0x7fff001feec5 = t195;
    *(uint8_t*)0x7fff001feec4 = t196;
    *(uint8_t*)0x7fff001feec3 = t197;
    *(uint8_t*)0x7fff001feec2 = t198;
    *(uint8_t*)0x7fff001feec1 = t199;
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
    *(uint8_t*)0x7fff001feee7 = t200;
    *(uint8_t*)0x7fff001feee6 = t201;
    *(uint8_t*)0x7fff001feee5 = t202;
    *(uint8_t*)0x7fff001feee4 = t203;
    *(uint8_t*)0x7fff001feee3 = t204;
    *(uint8_t*)0x7fff001feee2 = t205;
    *(uint8_t*)0x7fff001feee1 = t206;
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
    *(uint8_t*)0x7fff001feeff = t207;
    *(uint8_t*)0x7fff001feefe = t208;
    *(uint8_t*)0x7fff001feefd = t209;
    *(uint8_t*)0x7fff001feefc = t210;
    *(uint8_t*)0x7fff001feefb = t211;
    *(uint8_t*)0x7fff001feefa = t212;
    *(uint8_t*)0x7fff001feef9 = t213;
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
    *(uint8_t*)0x7fff001fef0f = t214;
    *(uint8_t*)0x7fff001fef0e = t215;
    *(uint8_t*)0x7fff001fef0d = t216;
    *(uint8_t*)0x7fff001fef0c = t217;
    *(uint8_t*)0x7fff001fef0b = t218;
    *(uint8_t*)0x7fff001fef0a = t219;
    *(uint8_t*)0x7fff001fef09 = t220;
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
    *(uint8_t*)0x7fff001fef37 = t221;
    *(uint8_t*)0x7fff001fef36 = t222;
    *(uint8_t*)0x7fff001fef35 = t223;
    *(uint8_t*)0x7fff001fef34 = t224;
    *(uint8_t*)0x7fff001fef33 = t225;
    *(uint8_t*)0x7fff001fef32 = t226;
    *(uint8_t*)0x7fff001fef31 = t227;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef7f = t235;
    *(uint8_t*)0x7fff001fef7e = t236;
    *(uint8_t*)0x7fff001fef7d = t237;
    *(uint8_t*)0x7fff001fef7c = t238;
    *(uint8_t*)0x7fff001fef7b = t239;
    *(uint8_t*)0x7fff001fef7a = t240;
    *(uint8_t*)0x7fff001fef79 = t241;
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
    *(uint8_t*)0x7fff001fefbf = t242;
    *(uint8_t*)0x7fff001fefbe = t243;
    *(uint8_t*)0x7fff001fefbd = t244;
    *(uint8_t*)0x7fff001fefbc = t245;
    *(uint8_t*)0x7fff001fefbb = t246;
    *(uint8_t*)0x7fff001fefba = t247;
    *(uint8_t*)0x7fff001fefb9 = t248;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c3b50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810a2d8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810a2d9f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18126b7e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18126b7ef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe6;
    *(uint8_t*)0x7fff001fedc6 = 0x35;
    *(uint8_t*)0x7fff001fedc5 = 0x12;
    *(uint8_t*)0x7fff001fedc4 = 0x13;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x92;
    *(uint8_t*)0x7fff001fedc1 = 0xe0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18126b7f8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t249;
    *(uint8_t*)0x7fff001fecf6 = t250;
    *(uint8_t*)0x7fff001fecf5 = t251;
    *(uint8_t*)0x7fff001fecf4 = t252;
    *(uint8_t*)0x7fff001fecf3 = t253;
    *(uint8_t*)0x7fff001fecf2 = t254;
    *(uint8_t*)0x7fff001fecf1 = t255;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x18126b804: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t256;
    *(uint8_t*)0x7fff001fed26 = t257;
    *(uint8_t*)0x7fff001fed25 = t258;
    *(uint8_t*)0x7fff001fed24 = t259;
    *(uint8_t*)0x7fff001fed23 = t260;
    *(uint8_t*)0x7fff001fed22 = t261;
    *(uint8_t*)0x7fff001fed21 = t262;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x18126b813: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t263;
    *(uint8_t*)0x7fff001fed16 = t264;
    *(uint8_t*)0x7fff001fed15 = t265;
    *(uint8_t*)0x7fff001fed14 = t266;
    *(uint8_t*)0x7fff001fed13 = t267;
    *(uint8_t*)0x7fff001fed12 = t268;
    *(uint8_t*)0x7fff001fed11 = t269;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x18126b838: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4972aa08c2cdd3c;

    // 0x18126b84b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc68cc45441928f58;

    // 0x18126b857: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2894;

    // 0x18126b867: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc68cc45441928f57;

    // 0x18126b86d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2924;

    // 0x18126b87b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x18126b884: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t270;
    *(uint8_t*)0x7fff001fed1e = t271;
    *(uint8_t*)0x7fff001fed1d = t272;
    *(uint8_t*)0x7fff001fed1c = t273;
    *(uint8_t*)0x7fff001fed1b = t274;
    *(uint8_t*)0x7fff001fed1a = t275;
    *(uint8_t*)0x7fff001fed19 = t276;
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x18126b893: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t277;
    *(uint8_t*)0x7fff001fed0e = t278;
    *(uint8_t*)0x7fff001fed0d = t279;
    *(uint8_t*)0x7fff001fed0c = t280;
    *(uint8_t*)0x7fff001fed0b = t281;
    *(uint8_t*)0x7fff001fed0a = t282;
    *(uint8_t*)0x7fff001fed09 = t283;
    *(uint64_t*)0x7fff001fed08 = v2972;

    // 0x18126b8a2: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t284;
    *(uint8_t*)0x7fff001fed3e = t285;
    *(uint8_t*)0x7fff001fed3d = t286;
    *(uint8_t*)0x7fff001fed3c = t287;
    *(uint8_t*)0x7fff001fed3b = t288;
    *(uint8_t*)0x7fff001fed3a = t289;
    *(uint8_t*)0x7fff001fed39 = t290;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x18126b8b1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t291;
    *(uint8_t*)0x7fff001fedde = t292;
    *(uint8_t*)0x7fff001feddd = t293;
    *(uint8_t*)0x7fff001feddc = t294;
    *(uint8_t*)0x7fff001feddb = t295;
    *(uint8_t*)0x7fff001fedda = t296;
    *(uint8_t*)0x7fff001fedd9 = t297;
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x18126b8bd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3011;

    // 0x18126b8c9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t298;
    *(uint8_t*)0x7fff001fed06 = t299;
    *(uint8_t*)0x7fff001fed05 = t300;
    *(uint8_t*)0x7fff001fed04 = t301;
    *(uint8_t*)0x7fff001fed03 = t302;
    *(uint8_t*)0x7fff001fed02 = t303;
    *(uint8_t*)0x7fff001fed01 = t304;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x18126b8d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3037;

    // 0x18126b8e7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t305;
    *(uint8_t*)0x7fff001fee06 = t306;
    *(uint8_t*)0x7fff001fee05 = t307;
    *(uint8_t*)0x7fff001fee04 = t308;
    *(uint8_t*)0x7fff001fee03 = t309;
    *(uint8_t*)0x7fff001fee02 = t310;
    *(uint8_t*)0x7fff001fee01 = t311;
    *(uint64_t*)0x7fff001fee00 = v3050;

    // 0x18126b8f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t312;
    *(uint8_t*)0x7fff001fed36 = t313;
    *(uint8_t*)0x7fff001fed35 = t314;
    *(uint8_t*)0x7fff001fed34 = t315;
    *(uint8_t*)0x7fff001fed33 = t316;
    *(uint8_t*)0x7fff001fed32 = t317;
    *(uint8_t*)0x7fff001fed31 = t318;
    *(uint64_t*)0x7fff001fed30 = v3063;

    // 0x18126b902: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x18126b90e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
    *(uint64_t*)0x7fff001fee20 = v3089;

    // 0x18126b934: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126b953: cmp r10, r11
    *(bytes<0>*)<sym> = v3117;

    // 0x18126b9b3: mov qword ptr [rdi + r10], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xd;
    *(uint64_t*)0x18 = v3289;

    // 0x18126b9ff: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7 = 0x7a;
    *(uint8_t*)0x6 = 0xc6;
    *(uint8_t*)0x5 = 0x69;
    *(uint8_t*)0x4 = 0x11;
    *(uint8_t*)0x3 = 0x20;
    *(uint8_t*)0x2 = 0x4;
    *(uint8_t*)0x1 = 0xe4;
    *(uint64_t*)0x0 = v3362;

    // 0x18126ba6a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x80;
    *(uint8_t*)0x7fff001fed5e = 0x22;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0x95;
    *(uint8_t*)0x7fff001fed5b = 0x33;
    *(uint8_t*)0x7fff001fed5a = 0x77;
    *(uint8_t*)0x7fff001fed59 = 0x73;
    *(uint64_t*)0x7fff001fed58 = v3505;

    // 0x18126ba95: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t326;
    *(uint8_t*)0x7fff001fed46 = t327;
    *(uint8_t*)0x7fff001fed45 = t328;
    *(uint8_t*)0x7fff001fed44 = t329;
    *(uint8_t*)0x7fff001fed43 = t330;
    *(uint8_t*)0x7fff001fed42 = t331;
    *(uint8_t*)0x7fff001fed41 = t332;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x18126bab0: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xd;
    *(uint8_t*)0x7fff001fed4e = 0x86;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0xa6;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0x51;
    *(uint8_t*)0x7fff001fed49 = 0xd4;
    *(uint64_t*)0x7fff001fed48 = v3579;

    // 0x18126bac4: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x1803209bf = t333;
    *(uint8_t*)0x1803209be = t334;
    *(uint8_t*)0x1803209bd = t335;
    *(uint8_t*)0x1803209bc = t336;
    *(uint8_t*)0x1803209bb = t337;
    *(uint8_t*)0x1803209ba = t338;
    *(uint8_t*)0x1803209b9 = t339;
    *(uint64_t*)0x1803209b8 = v3598;

    // 0x18126bb00: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x831893bca9a0cdef;

    // 0x18126bb13: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x831893bca9a0cdf0;

    // 0x18126bb19: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x18126bb54: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x18126bb93: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3175;

    // 0x18126bbab: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t340;
    *(uint8_t*)0x7fff001fed56 = t341;
    *(uint8_t*)0x7fff001fed55 = t342;
    *(uint8_t*)0x7fff001fed54 = t343;
    *(uint8_t*)0x7fff001fed53 = t344;
    *(uint8_t*)0x7fff001fed52 = t345;
    *(uint8_t*)0x7fff001fed51 = t346;
    *(uint64_t*)0x7fff001fed50 = v3867;

    // 0x18126bbe9: mov qword ptr [r15 + r10], r14
    *(uint8_t*)0x1803209c7 = t347;
    *(uint8_t*)0x1803209c6 = t348;
    *(uint8_t*)0x1803209c5 = t349;
    *(uint8_t*)0x1803209c4 = t350;
    *(uint8_t*)0x1803209c3 = t351;
    *(uint8_t*)0x1803209c2 = t352;
    *(uint8_t*)0x1803209c1 = t353;
    *(uint64_t*)0x1803209c0 = v3936;

    // 0x18126bc00: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x7a;
    *(uint8_t*)0x7fff001fed66 = 0xc6;
    *(uint8_t*)0x7fff001fed65 = 0x69;
    *(uint8_t*)0x7fff001fed64 = 0x11;
    *(uint8_t*)0x7fff001fed63 = 0x20;
    *(uint8_t*)0x7fff001fed62 = 0x4;
    *(uint8_t*)0x7fff001fed61 = 0xe4;
    *(uint64_t*)0x7fff001fed60 = v3973;

    // 0x18126bc5a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3930;

    // 0x18126bc65: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t354;
    *(uint8_t*)0x7fff001fee1e = t355;
    *(uint8_t*)0x7fff001fee1d = t356;
    *(uint8_t*)0x7fff001fee1c = t357;
    *(uint8_t*)0x7fff001fee1b = t358;
    *(uint8_t*)0x7fff001fee1a = t359;
    *(uint8_t*)0x7fff001fee19 = t360;
    *(uint64_t*)0x7fff001fee18 = v4097;

    // 0x18126bdb7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3754c1b91ecc4f66;

    // 0x18126bdc8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4511;

    // 0x18126be84: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4728;

    // 0x18126bedc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x44c7f1d9fab81d09;

    // 0x18126bef0: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4850;

    // 0x18126bf23: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0xb5;
    *(uint8_t*)0x7fff001fed6c = 0x8a;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0xb9;
    *(uint8_t*)0x7fff001fed69 = 0xd;
    *(uint64_t*)0x7fff001fed68 = v4921;

    // 0x18126c035: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0x92;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0x52;
    *(uint8_t*)0x7fff001fed7b = 0x76;
    *(uint8_t*)0x7fff001fed7a = 0xbd;
    *(uint8_t*)0x7fff001fed79 = 0x65;
    *(uint64_t*)0x7fff001fed78 = v3988;

    // 0x18126c050: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5272;

    // 0x18126c085: and edx, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x18126c08b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v5346;

    // 0x18126c179: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5632;

    // 0x18126c1c6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3ec3fef9bd202f54;

    // 0x18126c1db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5744;

    // 0x18126c1f0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5759;

    // 0x18126c233: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0x1b;
    *(uint8_t*)0x7fff001feded = 0x32;
    *(uint8_t*)0x7fff001fedec = 0x4e;
    *(uint8_t*)0x7fff001fedeb = 0x13;
    *(uint8_t*)0x7fff001fedea = 0x3b;
    *(uint8_t*)0x7fff001fede9 = 0x81;
    *(uint64_t*)0x7fff001fede8 = v5836;

    // 0x18126c274: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v5930;

    // 0x18126c290: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t376;
    *(uint8_t*)0x7fff001fedbe = t377;
    *(uint8_t*)0x7fff001fedbd = t378;
    *(uint8_t*)0x7fff001fedbc = t379;
    *(uint8_t*)0x7fff001fedbb = t380;
    *(uint8_t*)0x7fff001fedba = t381;
    *(uint8_t*)0x7fff001fedb9 = t382;
    *(uint64_t*)0x7fff001fedb8 = v5966;

    // 0x18126c2bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xfc;
    *(uint8_t*)0x7fff001fed8e = 0x37;
    *(uint8_t*)0x7fff001fed8d = 0x27;
    *(uint8_t*)0x7fff001fed8c = 0x6d;
    *(uint8_t*)0x7fff001fed8b = 0x24;
    *(uint8_t*)0x7fff001fed8a = 0xbe;
    *(uint8_t*)0x7fff001fed89 = 0x68;
    *(uint64_t*)0x7fff001fed88 = v6004;

    // 0x18126c2da: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6039;

    // 0x18126c2f5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xaf;
    *(uint8_t*)0x7fff001fed9e = 0xaa;
    *(uint8_t*)0x7fff001fed9d = 0x39;
    *(uint8_t*)0x7fff001fed9c = 0xe4;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0x36;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v6072;

    // 0x18126c310: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v6105;

    // 0x18126c31a: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v6120;

    // 0x18126c38d: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v5938;

    // 0x18126c390: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
    *(uint64_t*)0x7fff001fee78 = v6298;

    // 0x18126c3c2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xd3;
    *(uint8_t*)0x7fff001fee06 = 0x94;
    *(uint8_t*)0x7fff001fee05 = 0xf6;
    *(uint8_t*)0x7fff001fee04 = 0xcb;
    *(uint8_t*)0x7fff001fee03 = 0x7d;
    *(uint8_t*)0x7fff001fee02 = 0xdb;
    *(uint8_t*)0x7fff001fee01 = 0xcc;
    *(uint64_t*)0x7fff001fee00 = v6352;

    // 0x18126c422: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6292;

    // 0x18126c47d: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t411;
    *(uint8_t*)0x7fff001feebe = t412;
    *(uint8_t*)0x7fff001feebd = t413;
    *(uint8_t*)0x7fff001feebc = t414;
    *(uint8_t*)0x7fff001feebb = t415;
    *(uint8_t*)0x7fff001feeba = t416;
    *(uint8_t*)0x7fff001feeb9 = t417;
    *(uint64_t*)0x7fff001feeb8 = v6614;

    // 0x18126c541: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t418;
    *(uint8_t*)0x7fff001feec6 = t419;
    *(uint8_t*)0x7fff001feec5 = t420;
    *(uint8_t*)0x7fff001feec4 = t421;
    *(uint8_t*)0x7fff001feec3 = t422;
    *(uint8_t*)0x7fff001feec2 = t423;
    *(uint8_t*)0x7fff001feec1 = t424;
    *(uint64_t*)0x7fff001feec0 = v6863;

    // 0x18126c56d: mov qword ptr [rdx + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t425;
    *(uint8_t*)0x7fff001feee6 = t426;
    *(uint8_t*)0x7fff001feee5 = t427;
    *(uint8_t*)0x7fff001feee4 = t428;
    *(uint8_t*)0x7fff001feee3 = t429;
    *(uint8_t*)0x7fff001feee2 = t430;
    *(uint8_t*)0x7fff001feee1 = t431;
    *(uint64_t*)0x7fff001feee0 = v6918;

    // 0x18126c613: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t432;
    *(uint8_t*)0x7fff001fef0e = t433;
    *(uint8_t*)0x7fff001fef0d = t434;
    *(uint8_t*)0x7fff001fef0c = t435;
    *(uint8_t*)0x7fff001fef0b = t436;
    *(uint8_t*)0x7fff001fef0a = t437;
    *(uint8_t*)0x7fff001fef09 = t438;
    *(uint64_t*)0x7fff001fef08 = v7134;

    // 0x18126c61b: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
    *(uint64_t*)0x7fff001fef30 = v6498;

    // 0x18126c680: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v7272;

    // 0x18126c6be: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x2;
    *(uint8_t*)0x7fff001fefdc = 0x69;
    *(uint8_t*)0x7fff001fefdb = 0x7f;
    *(uint8_t*)0x7fff001fefda = 0xaf;
    *(uint8_t*)0x7fff001fefd9 = 0x1c;
    *(uint64_t*)0x7fff001fefd8 = v7337;

    // 0x1803956e0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1803956e5;

    // 0x1803956ed: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1803956f2;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t453;
    *(uint8_t*)0x7fff001feff6 = t454;
    *(uint8_t*)0x7fff001feff5 = t455;
    *(uint8_t*)0x7fff001feff4 = t456;
    *(uint8_t*)0x7fff001feff3 = t457;
    *(uint8_t*)0x7fff001feff2 = t458;
    *(uint8_t*)0x7fff001feff1 = t459;
    *(uint64_t*)0x7fff001feff0 = v7544;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t460;
    *(uint8_t*)0x7fff001fefee = t461;
    *(uint8_t*)0x7fff001fefed = t462;
    *(uint8_t*)0x7fff001fefec = t463;
    *(uint8_t*)0x7fff001fefeb = t464;
    *(uint8_t*)0x7fff001fefea = t465;
    *(uint8_t*)0x7fff001fefe9 = t466;
    *(uint64_t*)0x7fff001fefe8 = v7502;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t467;
    *(uint8_t*)0x7fff001fefe6 = t468;
    *(uint8_t*)0x7fff001fefe5 = t469;
    *(uint8_t*)0x7fff001fefe4 = t470;
    *(uint8_t*)0x7fff001fefe3 = t471;
    *(uint8_t*)0x7fff001fefe2 = t472;
    *(uint8_t*)0x7fff001fefe1 = t473;
    *(uint64_t*)0x7fff001fefe0 = v7536;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7530;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t474;
```
