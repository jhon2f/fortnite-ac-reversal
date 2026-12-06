# Devirtualized pseudocode — chain bdll_18040364b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040364b` |
| seed | `0x2c6307d21519574a` |
| insns_emulated | `4000` |
| expected_insns | `931` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7d79e46317b01db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 915 |
| raw mem_writes | 7209 |
| stmts after lifting | 8124 |
| constant-only writes before fold | 6980 |
| constant-only writes after fold  | 6980 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6458 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x380ead0ecfbf21ae
   rdx = 0x20
   r12 = 0x380ead0ecfbf21ae
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0xb7d79e46317b01dd
```

## CSE common sub-expressions

```
    t1 = (v2792 ^ v2898)
    t2 = (v2902 * v2898)
    t3 = (v2913 >> 0x3c)
    t4 = (v2922 >> 0x20)
    t5 = (v2924 >> (zext<64>(extract<7:0>(v2915)) & 0x3f))
    t6 = (v2940 ^ v2938)
    t7 = (v2942 * v2938)
    t8 = (v2953 >> 0x3c)
    t9 = (v2962 >> 0x20)
   t10 = (v2964 >> (zext<64>(extract<7:0>(v2955)) & 0x3f))
   t11 = (v2931 ^ v2909)
   t12 = (v2978 * v2898)
   t13 = (v2971 ^ v2949)
   t14 = (v2989 * v2938)
   t15 = (v2996 ^ v2985)
   t16 = (v3007 ^ v3000)
   t17 = (v3018 ^ v3016)
   t18 = (v3031 * v3016)
   t19 = (v3042 >> 0x3c)
   t20 = (v3051 >> 0x20)
   t21 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
   t22 = (v3060 ^ v3038)
   t23 = (v3067 * v3016)
   t24 = (v3087 ^ v2985)
   t25 = (v3111 ^ v3091)
   t26 = (v3120 & v3074)
   t27 = (v3113 | v3009)
   t28 = concat(0x0, ((v3214 == 1) ? 0x1 : 0x0))
   t29 = (v2900 ^ v3218)
   t30 = (v3220 * v3218)
   t31 = (v3231 >> 0x3c)
   t32 = (v3240 >> 0x20)
   t33 = (v3242 >> (zext<64>(extract<7:0>(v3233)) & 0x3f))
   t34 = (v3249 ^ v3227)
   t35 = (v3256 * v3218)
   t36 = (v3263 ^ v3098)
   t37 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3330)
   t39 = (v3409 * v3331)
   t40 = (v3411 + v2234)
   t41 = (v3595 | v3458)
   t42 = (v3593 + v3458)
   t43 = (v3604 - v3597)
   t44 = (v3618 * v3620)
   t45 = (v3637 * v3622)
   t46 = (v3639 - v3620)
   t47 = (v3525 + v3643)
   t48 = (v3698 >> 0x1b)
   t49 = (v3718 * v3331)
   t50 = (v3735 * v3720)
   t51 = (v3737 - v3700)
   t52 = (v3527 + v3741)
   t53 = (v3792 & v3779)
   t54 = (v3608 & v3779)
   t55 = (v3458 >> 0x29)
   t56 = zext<?>(v3824)
   t57 = zext<?>(v3840)
   t58 = (v3610 & v3779)
   t59 = zext<?>(v3864)
   t60 = (v3865 << 0x29)
   t61 = (v3873 | v3849)
   t62 = (v3913 - v3915)
   t63 = (v4065 - v3911)
   t64 = (v4057 - v4079)
   t65 = (v4091 + v4083)
   t66 = (v4067 - v4079)
   t67 = (v4079 + v3911)
   t68 = (v4109 + v4111)
   t69 = (v4101 - v4111)
   t70 = zext<?>(v4365)
   t71 = zext<?>(v4372)
   t72 = zext<?>(v4380)
   t73 = zext<?>(v4383)
   t74 = zext<?>(v4391)
   t75 = concat(extract<63:16>(v4392), (extract<15:0>(v4391) + zext<?>(v4401)))
   t76 = zext<?>(v4415)
   t77 = (v4436 ^ v4423)
   t78 = (v4438 * v4423)
   t79 = (v4449 >> 0x3c)
   t80 = (v4458 >> 0x20)
   t81 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t82 = zext<?>(v4474)
   t83 = (v4467 ^ v4445)
   t84 = (v4489 * v4423)
   t85 = (v4500 ^ v2985)
   t86 = (v4711 + v4551)
   t87 = (v4713 * v3331)
   t88 = (v4747 - v4721)
   t89 = (v4757 + v4721)
   t90 = (v4931 - v4938)
   t91 = (v4954 + v4946)
   t92 = (v5176 - v5010)
   t93 = (v5362 - v5010)
   t94 = (v5369 - v5199)
   t95 = (v5385 + v5377)
   t96 = (v5399 ^ v5395)
   t97 = (v5401 * v5395)
   t98 = (v5412 >> 0x3c)
   t99 = (v5421 >> 0x20)
  t100 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
  t101 = (v5430 ^ v5408)
  t102 = (v5446 ^ v5444)
  t103 = (v5450 * v5444)
  t104 = (v5461 >> 0x3c)
  t105 = (v5470 >> 0x20)
  t106 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
  t107 = (v5437 * v5395)
  t108 = (v5479 ^ v5457)
  t109 = (v5490 * v5444)
  t110 = (v5497 ^ v5486)
  t111 = (v5510 ^ v5508)
  t112 = (v5512 * v5508)
  t113 = (v5523 >> 0x3c)
  t114 = (v5532 >> 0x20)
  t115 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t116 = (v5548 ^ v5501)
  t117 = (v5541 ^ v5519)
  t118 = (v5557 * v5508)
  t119 = (v5564 ^ v5486)
  t120 = (v5575 ^ v5568)
  t121 = (v5577 | v5550)
  t122 = (v5593 ^ v5591)
  t123 = (v5595 * v5591)
  t124 = (v5606 >> 0x3c)
  t125 = (v5615 >> 0x20)
  t126 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
  t127 = (v5624 ^ v5602)
  t128 = (v5631 * v5591)
  t129 = (v5638 ^ v5486)
  t130 = (v5649 ^ v5642)
  t131 = (v5673 + v5010)
  t132 = (v5683 - v5675)
  t133 = (v5651 | v5584)
  t134 = concat(0x0, ((v5722 == 1) ? 0x1 : 0x0))
  t135 = (v5726 * v3622)
  t136 = (v5728 + v5448)
  t137 = (v5732 ^ v5742)
  t138 = (v5744 * v5742)
  t139 = (v5755 >> 0x3c)
  t140 = (v5764 >> 0x20)
  t141 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
  t142 = (v5773 ^ v5751)
  t143 = (v5787 * v5742)
  t144 = (v5794 ^ v5486)
  t145 = (v5816 - v5010)
  t146 = (v5818 - v5199)
  t147 = (v5850 + v5842)
  t148 = (v5675 + v3445)
  t149 = (v5868 + v5891)
  t150 = (v5920 - v5922)
  t151 = (v5941 | v5943)
  t152 = (v5945 | v5952)
  t153 = (v5924 * v5979)
  t154 = (v5986 + v5922)
  t155 = (v6064 - v6052)
  t156 = (v6130 + v2794)
  t157 = (v6142 + v6132)
  t158 = (v6132 + v6164)
  t159 = (v6182 - v6158)
  t160 = (v6198 + v6190)
  t161 = (v5734 + v6158)
  t162 = (v6216 - v6158)
  t163 = (v6208 + v6226)
  t164 = (v6218 - v6226)
  t165 = (v6302 - v6306)
  t166 = (v6316 + v6306)
  t167 = (v6292 & v6328)
  t168 = (v6355 >> 0x25)
  t169 = (v6357 >> 0x24)
  t170 = zext<?>(v6397)
  t171 = (v6294 & v6406)
  t172 = (v6423 << 0x25)
  t173 = (v6431 | v6408)
  t174 = (v6445 - v6320)
  t175 = (v6459 - v6320)
  t176 = (v6320 + v6455)
  t177 = (v6461 - v6455)
  t178 = (v6616 * v6618)
  t179 = (v6620 + v6624)
  t180 = (v6609 + v6657)
  t181 = (v6626 + v6688)
  t182 = (v6730 + v6657)
  t183 = (v6738 - v6688)
  t184 = (v6754 - v6688)
  t185 = (v6692 + v6766)
  t186 = (v6756 - v6766)
  t187 = (v6811 * v6618)
  t188 = (v6817 * v6618)
  t189 = (v6813 + v6624)
  t190 = (v6819 - v6624)
  t191 = (v6851 + v6831)
  t192 = (v6550 + v6831)
  t193 = (v6831 + v3074)
  t194 = (v6823 + v6883)
  t195 = (v6867 - v6883)
  t196 = (v6875 - v6883)
  t197 = (v6887 + v6911)
  t198 = (v6903 - v6911)
  t199 = (v6956 - v6958)
  t200 = (v6960 * v5979)
  t201 = (v6968 + v6958)
  t202 = (v7011 * v7019)
  t203 = (v6999 + v7021)
  t204 = (v6839 + v7025)
  t205 = (v7041 - v7033)
  t206 = (v7051 + v7043)
  t207 = (v7061 - v7025)
  t208 = (v7063 - v7071)
  t209 = (v7085 + v7083)
  t210 = (v7053 - v7071)
  t211 = (v7099 - v7095)
  t212 = (v7021 + v3181)
  t213 = (v7119 + v7071)
  t214 = (v7127 + v7095)
  t215 = (v7215 - v6438)
  t216 = (v7248 - v7250)
  t217 = (v7250 + v7266)
  t218 = (v7284 - v7276)
  t219 = (v7296 + v7294)
  t220 = (v7331 + v5798)
  t221 = (v7358 * v7019)
  t222 = (v7364 + v7360)
  t223 = (v7360 - v7374)
  t224 = (v7386 + v7378)
  t225 = (v7417 + v7409)
  t226 = (v7409 - v7427)
  t227 = (v7439 + v7431)
  t228 = (v7441 + 0x1a2cc)
  t229 = (v7469 + v7461)
  t230 = (v7374 + v3426)
  t231 = (v7491 + v7427)
  t232 = (v7523 + v7515)
  t233 = (v7525 + v5901)
  t234 = (v7755 * v7753)
  t235 = (v7761 >> 0x20)
  t236 = (v7770 >> 0x3c)
  t237 = (v7763 >> (zext<64>(extract<7:0>(v7772)) & 0x3f))
  t238 = (v7779 ^ v7757)
  t239 = (v7786 * v7753)
  t240 = (v7793 ^ v7583)
  t241 = concat(extract<63:8>(v7623), 0x1)
  t242 = (v7854 * v7797)
  t243 = (v7860 ^ v7583)
  t244 = (v7862 ^ v7856)
  t245 = (v7876 * v7797)
  t246 = (v7882 - v7878)
  t247 = (v7898 & v7852)
  t248 = (v7896 >> 0x27)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2247)
  t306 = extract<55:48>(v2247)
  t307 = extract<47:40>(v2247)
  t308 = extract<39:32>(v2247)
  t309 = extract<31:24>(v2247)
  t310 = extract<23:16>(v2247)
  t311 = extract<15:8>(v2247)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2900)
  t334 = extract<55:48>(v2900)
  t335 = extract<47:40>(v2900)
  t336 = extract<39:32>(v2900)
  t337 = extract<31:24>(v2900)
  t338 = extract<23:16>(v2900)
  t339 = extract<15:8>(v2900)
  t340 = extract<63:56>(v3074)
  t341 = extract<55:48>(v3074)
  t342 = extract<47:40>(v3074)
  t343 = extract<39:32>(v3074)
  t344 = extract<31:24>(v3074)
  t345 = extract<23:16>(v3074)
  t346 = extract<15:8>(v3074)
  t347 = extract<63:56>(v2985)
  t348 = extract<55:48>(v2985)
  t349 = extract<47:40>(v2985)
  t350 = extract<39:32>(v2985)
  t351 = extract<31:24>(v2985)
  t352 = extract<23:16>(v2985)
  t353 = extract<15:8>(v2985)
  t354 = extract<63:56>(v3133)
  t355 = extract<55:48>(v3133)
  t356 = extract<47:40>(v3133)
  t357 = extract<39:32>(v3133)
  t358 = extract<31:24>(v3133)
  t359 = extract<23:16>(v3133)
  t360 = extract<15:8>(v3133)
  t361 = (v3267 - v3274)
  t362 = (extract<31:0>(v3291) & extract<31:0>(v3216))
  t363 = extract<63:56>(v3371)
  t364 = extract<55:48>(v3371)
  t365 = extract<47:40>(v3371)
  t366 = extract<39:32>(v3371)
  t367 = extract<31:24>(v3371)
  t368 = extract<23:16>(v3371)
  t369 = extract<15:8>(v3371)
  t370 = extract<63:56>(v3390)
  t371 = extract<55:48>(v3390)
  t372 = extract<47:40>(v3390)
  t373 = extract<39:32>(v3390)
  t374 = extract<31:24>(v3390)
  t375 = extract<23:16>(v3390)
  t376 = extract<15:8>(v3390)
  t377 = extract<63:56>(v3331)
  t378 = extract<55:48>(v3331)
  t379 = extract<47:40>(v3331)
  t380 = extract<39:32>(v3331)
  t381 = extract<31:24>(v3330)
  t382 = extract<23:16>(v3330)
  t383 = extract<15:8>(v3330)
  t384 = extract<63:56>(v3426)
  t385 = extract<55:48>(v3426)
  t386 = extract<47:40>(v3426)
  t387 = extract<39:32>(v3426)
  t388 = extract<31:24>(v3426)
  t389 = extract<23:16>(v3426)
  t390 = extract<15:8>(v3426)
  t391 = extract<63:56>(v3460)
  t392 = extract<55:48>(v3460)
  t393 = extract<47:40>(v3460)
  t394 = extract<39:32>(v3460)
  t395 = extract<31:24>(v3460)
  t396 = extract<23:16>(v3460)
  t397 = extract<15:8>(v3460)
  t398 = extract<63:56>(v3473)
  t399 = extract<55:48>(v3473)
  t400 = extract<47:40>(v3473)
  t401 = extract<39:32>(v3473)
  t402 = extract<31:24>(v3473)
  t403 = extract<23:16>(v3473)
  t404 = extract<15:8>(v3473)
  t405 = extract<63:56>(v3486)
  t406 = extract<55:48>(v3486)
  t407 = extract<47:40>(v3486)
  t408 = extract<39:32>(v3486)
  t409 = extract<31:24>(v3486)
  t410 = extract<23:16>(v3486)
  t411 = extract<15:8>(v3486)
  t412 = extract<63:56>(v3512)
  t413 = extract<55:48>(v3512)
  t414 = extract<47:40>(v3512)
  t415 = extract<39:32>(v3512)
  t416 = extract<31:24>(v3512)
  t417 = extract<23:16>(v3512)
  t418 = extract<15:8>(v3512)
  t419 = extract<63:56>(v3622)
  t420 = extract<55:48>(v3622)
  t421 = extract<47:40>(v3622)
  t422 = extract<39:32>(v3622)
  t423 = extract<31:24>(v3622)
  t424 = extract<23:16>(v3622)
  t425 = extract<15:8>(v3622)
  t426 = extract<63:56>(v3643)
  t427 = extract<55:48>(v3643)
  t428 = extract<47:40>(v3643)
  t429 = extract<39:32>(v3643)
  t430 = extract<31:24>(v3643)
  t431 = extract<23:16>(v3643)
  t432 = extract<15:8>(v3643)
  t433 = extract<63:56>(v3662)
  t434 = extract<55:48>(v3662)
  t435 = extract<47:40>(v3662)
  t436 = extract<39:32>(v3662)
  t437 = extract<31:24>(v3662)
  t438 = extract<23:16>(v3662)
  t439 = extract<15:8>(v3662)
  t440 = extract<63:56>(v3700)
  t441 = extract<55:48>(v3700)
  t442 = extract<47:40>(v3700)
  t443 = extract<39:32>(v3700)
  t444 = extract<31:24>(v3700)
  t445 = extract<23:16>(v3700)
  t446 = extract<15:8>(v3700)
  t447 = extract<63:56>(v3720)
  t448 = extract<55:48>(v3720)
  t449 = extract<47:40>(v3720)
  t450 = extract<39:32>(v3720)
  t451 = extract<31:24>(v3720)
  t452 = extract<23:16>(v3720)
  t453 = extract<15:8>(v3720)
  t454 = extract<63:56>(v3741)
  t455 = extract<55:48>(v3741)
  t456 = extract<47:40>(v3741)
  t457 = extract<39:32>(v3741)
  t458 = extract<31:24>(v3741)
  t459 = extract<23:16>(v3741)
  t460 = extract<15:8>(v3741)
  t461 = extract<63:56>(v3760)
  t462 = extract<55:48>(v3760)
  t463 = extract<47:40>(v3760)
  t464 = extract<39:32>(v3760)
  t465 = extract<31:24>(v3760)
  t466 = extract<23:16>(v3760)
  t467 = extract<15:8>(v3760)
  t468 = extract<63:56>(v3458)
  t469 = extract<55:48>(v3458)
  t470 = extract<47:40>(v3458)
  t471 = extract<39:32>(v3458)
  t472 = extract<31:24>(v3458)
  t473 = extract<23:16>(v3458)
  t474 = extract<15:8>(v3458)
  t475 = (0x28835c | extract<31:0>(v3808))
  t476 = (v3801 - v3794)
  t477 = ((0x28835c + extract<31:0>(v3808)) + zext<?>(v3834))
  t478 = (v3801 - v3849)
  t479 = (v3840 - (v3824 + zext<?>(v3858)))
  t480 = extract<63:56>(v3880)
  t481 = extract<55:48>(v3880)
  t482 = extract<47:40>(v3880)
  t483 = extract<39:32>(v3880)
  t484 = extract<31:24>(v3880)
  t485 = extract<23:16>(v3880)
  t486 = extract<15:8>(v3880)
  t487 = extract<31:0>(v3880)
  t488 = (v4365 & 0x1ffff)
  t489 = extract<31:0>((0x1 + v4366))
  t490 = (v4380 & 0x1ffff)
  t491 = (v4365 >> 0x11)
  t492 = (v4383 - v4372)
  t493 = (extract<31:0>(v4407) << 0x11)
  t494 = (v4415 | v4383)
  t495 = extract<31:24>(v4474)
  t496 = extract<23:16>(v4474)
  t497 = extract<15:8>(v4474)
  t498 = extract<63:56>(v4544)
  t499 = extract<55:48>(v4544)
  t500 = extract<47:40>(v4544)
  t501 = extract<39:32>(v4544)
  t502 = extract<31:24>(v4544)
  t503 = extract<23:16>(v4544)
  t504 = extract<15:8>(v4544)
  t505 = extract<63:56>(v5798)
  t506 = extract<55:48>(v5798)
  t507 = extract<47:40>(v5798)
  t508 = extract<39:32>(v5798)
  t509 = extract<31:24>(v5798)
  t510 = extract<23:16>(v5798)
  t511 = extract<15:8>(v5798)
  t512 = extract<63:56>(v5901)
  t513 = extract<55:48>(v5901)
  t514 = extract<47:40>(v5901)
  t515 = extract<39:32>(v5901)
  t516 = extract<31:24>(v5901)
  t517 = extract<23:16>(v5901)
  t518 = extract<15:8>(v5901)
  t519 = extract<63:56>(v5990)
  t520 = extract<55:48>(v5990)
  t521 = extract<47:40>(v5990)
  t522 = extract<39:32>(v5990)
  t523 = extract<31:24>(v5990)
  t524 = extract<23:16>(v5990)
  t525 = extract<15:8>(v5990)
  t526 = extract<63:56>(v6100)
  t527 = extract<55:48>(v6100)
  t528 = extract<47:40>(v6100)
  t529 = extract<39:32>(v6100)
  t530 = extract<31:24>(v6100)
  t531 = extract<23:16>(v6100)
  t532 = extract<15:8>(v6100)
  t533 = extract<63:56>(v6250)
  t534 = extract<55:48>(v6250)
  t535 = extract<47:40>(v6250)
  t536 = extract<39:32>(v6250)
  t537 = extract<31:24>(v6250)
  t538 = extract<23:16>(v6250)
  t539 = extract<15:8>(v6250)
  t540 = (extract<31:0>(v6359) + zext<?>(v6391))
  t541 = extract<63:56>(v6489)
  t542 = extract<55:48>(v6489)
  t543 = extract<47:40>(v6489)
  t544 = extract<39:32>(v6489)
  t545 = extract<31:24>(v6489)
  t546 = extract<23:16>(v6489)
  t547 = extract<15:8>(v6489)
  t548 = extract<63:56>(v6792)
  t549 = extract<55:48>(v6792)
  t550 = extract<47:40>(v6792)
  t551 = extract<39:32>(v6792)
  t552 = extract<31:24>(v6792)
  t553 = extract<23:16>(v6792)
  t554 = extract<15:8>(v6792)
  t555 = extract<63:56>(v6937)
  t556 = extract<55:48>(v6937)
  t557 = extract<47:40>(v6937)
  t558 = extract<39:32>(v6937)
  t559 = extract<31:24>(v6937)
  t560 = extract<23:16>(v6937)
  t561 = extract<15:8>(v6937)
  t562 = extract<63:56>(v6972)
  t563 = extract<55:48>(v6972)
  t564 = extract<47:40>(v6972)
  t565 = extract<39:32>(v6972)
  t566 = extract<31:24>(v6972)
  t567 = extract<23:16>(v6972)
  t568 = extract<15:8>(v6972)
  t569 = extract<63:56>(v7143)
  t570 = extract<55:48>(v7143)
  t571 = extract<47:40>(v7143)
  t572 = extract<39:32>(v7143)
  t573 = extract<31:24>(v7143)
  t574 = extract<23:16>(v7143)
  t575 = extract<15:8>(v7143)
  t576 = extract<63:56>(v7229)
  t577 = extract<55:48>(v7229)
  t578 = extract<47:40>(v7229)
  t579 = extract<39:32>(v7229)
  t580 = extract<31:24>(v7229)
  t581 = extract<23:16>(v7229)
  t582 = extract<15:8>(v7229)
  t583 = extract<63:56>(v7310)
  t584 = extract<55:48>(v7310)
  t585 = extract<47:40>(v7310)
  t586 = extract<39:32>(v7310)
  t587 = extract<31:24>(v7310)
  t588 = extract<23:16>(v7310)
  t589 = extract<15:8>(v7310)
  t590 = extract<63:56>(v7339)
  t591 = extract<55:48>(v7339)
  t592 = extract<47:40>(v7339)
  t593 = extract<39:32>(v7339)
  t594 = extract<31:24>(v7339)
  t595 = extract<23:16>(v7339)
  t596 = extract<15:8>(v7339)
  t597 = extract<63:56>(v7593)
  t598 = extract<55:48>(v7593)
  t599 = extract<47:40>(v7593)
  t600 = extract<39:32>(v7593)
  t601 = extract<31:24>(v7593)
  t602 = extract<23:16>(v7593)
  t603 = extract<15:8>(v7593)
  t604 = extract<63:56>(v7613)
  t605 = extract<55:48>(v7613)
  t606 = extract<47:40>(v7613)
  t607 = extract<39:32>(v7613)
  t608 = extract<31:24>(v7613)
  t609 = extract<23:16>(v7613)
  t610 = extract<15:8>(v7613)
  t611 = extract<63:56>(v7603)
  t612 = extract<55:48>(v7603)
  t613 = extract<47:40>(v7603)
  t614 = extract<39:32>(v7603)
  t615 = extract<31:24>(v7603)
  t616 = extract<23:16>(v7603)
  t617 = extract<15:8>(v7603)
  t618 = extract<63:56>(v7609)
  t619 = extract<55:48>(v7609)
  t620 = extract<47:40>(v7609)
  t621 = extract<39:32>(v7609)
  t622 = extract<31:24>(v7609)
  t623 = extract<23:16>(v7609)
  t624 = extract<15:8>(v7609)
  t625 = extract<63:56>(v7567)
  t626 = extract<55:48>(v7567)
  t627 = extract<47:40>(v7567)
  t628 = extract<39:32>(v7567)
  t629 = extract<31:24>(v7567)
  t630 = extract<23:16>(v7567)
  t631 = extract<15:8>(v7567)
  t632 = extract<63:56>(v7623)
  t633 = extract<55:48>(v7623)
  t634 = extract<47:40>(v7623)
  t635 = extract<39:32>(v7623)
  t636 = extract<31:24>(v7623)
  t637 = extract<23:16>(v7623)
  t638 = extract<15:8>(v7623)
  t639 = extract<63:56>(v7601)
  t640 = extract<55:48>(v7601)
  t641 = extract<47:40>(v7601)
  t642 = extract<39:32>(v7601)
  t643 = extract<31:24>(v7601)
  t644 = extract<23:16>(v7601)
  t645 = extract<15:8>(v7601)
  t646 = extract<63:56>(v7595)
  t647 = extract<55:48>(v7595)
  t648 = extract<47:40>(v7595)
  t649 = extract<39:32>(v7595)
  t650 = extract<31:24>(v7595)
  t651 = extract<23:16>(v7595)
  t652 = extract<15:8>(v7595)
  t653 = extract<63:56>(v7583)
  t654 = extract<55:48>(v7583)
  t655 = extract<47:40>(v7583)
  t656 = extract<39:32>(v7583)
  t657 = extract<31:24>(v7583)
  t658 = extract<23:16>(v7583)
  t659 = extract<15:8>(v7583)
  t660 = extract<63:56>(v7751)
  t661 = extract<55:48>(v7751)
  t662 = extract<47:40>(v7751)
  t663 = extract<39:32>(v7751)
  t664 = extract<31:24>(v7751)
  t665 = extract<23:16>(v7751)
  t666 = extract<15:8>(v7751)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ba3ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815fe332: mov rbp, rsp
    rbp = v2770;

    // 0x1815fe33c: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1815fe344: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1815fe34c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1815fe382: mov rcx, r15
    rcx = v2839;

    // 0x1815fe395: imul rdi, rsi
    rdi = v2859;

    // 0x1815fe3ad: mov rsi, r9
    rsi = v2792;

    // 0x1815fe3b0: xor r9, rdi
    r9 = t1;

    // 0x1815fe3b3: imul r9, rdi
    r9 = t2;

    // 0x1815fe3b7: mov rcx, r9
    rcx = v2909;

    // 0x1815fe3ba: shr rcx, 0x3c
    rcx = t3;

    // 0x1815fe3be: mov rax, r9
    rax = v2909;

    // 0x1815fe3c1: shr rax, 0x20
    rax = t4;

    // 0x1815fe3c5: shr rax, cl
    rax = t5;

    // 0x1815fe3d2: mov r11, rsi
    r11 = v2900;

    // 0x1815fe3d5: xor r11, r10
    r11 = t6;

    // 0x1815fe3d8: imul r11, r10
    r11 = t7;

    // 0x1815fe3dc: mov rcx, r11
    rcx = v2949;

    // 0x1815fe3df: shr rcx, 0x3c
    rcx = t8;

    // 0x1815fe3e3: mov rbx, r11
    rbx = v2949;

    // 0x1815fe3e6: shr rbx, 0x20
    rbx = t9;

    // 0x1815fe3ea: shr rbx, cl
    rbx = t10;

    // 0x1815fe3ed: xor rax, r9
    rax = t11;

    // 0x1815fe3f0: imul rax, rdi
    rax = t12;

    // 0x1815fe3f4: xor rbx, r11
    rbx = t13;

    // 0x1815fe3f7: imul rbx, r10
    rbx = t14;

    // 0x1815fe3fb: xor rbx, rax
    rbx = t15;

    // 0x1815fe408: xor r9, rbx
    r9 = t16;

    // 0x1815fe415: mov r10, rsi
    r10 = v2900;

    // 0x1815fe41c: xor r10, rdi
    r10 = t17;

    // 0x1815fe41f: imul r10, rdi
    r10 = t18;

    // 0x1815fe423: mov rcx, r10
    rcx = v3038;

    // 0x1815fe426: shr rcx, 0x3c
    rcx = t19;

    // 0x1815fe42a: mov r11, r10
    r11 = v3038;

    // 0x1815fe42d: shr r11, 0x20
    r11 = t20;

    // 0x1815fe431: shr r11, cl
    r11 = t21;

    // 0x1815fe434: xor r11, r10
    r11 = t22;

    // 0x1815fe437: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1815fe446: imul r11, rdi
    r11 = t23;

    // 0x1815fe44a: xor r11, rax
    r11 = t24;

    // 0x1815fe44d: mov r8, rax
    r8 = v2985;

    // 0x1815fe45e: xor rcx, r11
    rcx = t25;

    // 0x1815fe470: and rbx, r10
    rbx = t26;

    // 0x1815fe49e: mov r13, rax
    r13 = v3181;

    // 0x1815fe4aa: or rcx, r9
    rcx = t27;

    // 0x1815fe4ad: sete dil
    rdi = t28;

    // 0x1815fe4bb: xor rsi, r9
    rsi = t29;

    // 0x1815fe4be: imul rsi, r9
    rsi = t30;

    // 0x1815fe4c2: mov rcx, rsi
    rcx = v3227;

    // 0x1815fe4c5: shr rcx, 0x3c
    rcx = t31;

    // 0x1815fe4c9: mov r11, rsi
    r11 = v3227;

    // 0x1815fe4cc: shr r11, 0x20
    r11 = t32;

    // 0x1815fe4d0: shr r11, cl
    r11 = t33;

    // 0x1815fe4d3: xor r11, rsi
    r11 = t34;

    // 0x1815fe4d6: imul r11, r9
    r11 = t35;

    // 0x1815fe4da: xor r11, r8
    r11 = t36;

    // 0x1815fe4ed: sete r8b
    r8 = t37;

    // 0x1815fe4f3: mov rsi, rdx
    rsi = v2796;

    // 0x1815fe506: and r8d, edi
    r8 = t38;

    // 0x1815fe509: mov rdi, r13
    rdi = v3312;

    // 0x1815fe525: sub rcx, r13
    rcx = v3357;

    // 0x1815fe528: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1815fe530: add rdi, rcx
    rdi = v3369;

    // 0x1815fe537: add rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815fe54d: imul rcx, r8
    rcx = t39;

    // 0x1815fe555: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x1815fe561: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1815fe56c: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1815fe571: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1815fe580: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1815fe58f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1815fe59e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1815fe5ad: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1815fe5bc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815fe5c1: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x1815fe5e1: mov r14, rsi
    r14 = v3295;

    // 0x1815fe5f7: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3563;

    // 0x1815fe5fc: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x1815fe606: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3181;

    // 0x1815fe60d: mov rcx, rdi
    rcx = v3593;

    // 0x1815fe610: or rcx, r10
    rcx = t41;

    // 0x1815fe613: lea rsi, [rdi + r10]
    rsi = t42;

    // 0x1815fe617: mov rbx, rdi
    rbx = v3593;

    // 0x1815fe61a: mov rdi, rsi
    rdi = v3604;

    // 0x1815fe61d: sub rsi, rcx
    rsi = t43;

    // 0x1815fe620: mov r9, r8
    r9 = v3331;

    // 0x1815fe623: mov r15, qword ptr [rbp - 8]
    r15 = v2900;

    // 0x1815fe627: imul r9, r15
    r9 = t44;

    // 0x1815fe639: imul rcx, r9
    rcx = t45;

    // 0x1815fe63d: sub rcx, r15
    rcx = t46;

    // 0x1815fe647: add rax, rcx
    rax = t47;

    // 0x1815fe65a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3074;

    // 0x1815fe661: shr r15, cl
    r15 = t48;

    // 0x1815fe66b: mov rcx, r15
    rcx = v3700;

    // 0x1815fe66e: imul rcx, r8
    rcx = t49;

    // 0x1815fe683: imul r9, rcx
    r9 = t50;

    // 0x1815fe687: sub r9, r15
    r9 = t51;

    // 0x1815fe691: add r11, r9
    r11 = t52;

    // 0x1815fe6ac: mov r9, r10
    r9 = v3458;

    // 0x1815fe6af: and r9, rcx
    r9 = t53;

    // 0x1815fe6b2: and rdi, rcx
    rdi = t54;

    // 0x1815fe6b5: shr r10, 0x29
    r10 = t55;

    // 0x1815fe6c0: or r15d, r10d
    r15 = t56;

    // 0x1815fe6c6: adc ebx, r10d
    rbx = t57;

    // 0x1815fe6c9: and rsi, rcx
    rsi = t58;

    // 0x1815fe6cf: sbb ebx, r15d
    rbx = t59;

    // 0x1815fe6d2: shl rbx, 0x29
    rbx = t60;

    // 0x1815fe6d6: or rbx, rsi
    rbx = t61;

    // 0x1815fe6f5: mov rdx, r8
    rdx = v3911;

    // 0x1815fe6f8: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3486;

    // 0x1815fe6ff: sub rdx, r10
    rdx = t62;

    // 0x1815fe761: or rcx, r15
    rcx = v3972;

    // 0x1815fe77b: mov rdx, r10
    rdx = v3915;

    // 0x1815fe77e: sub rdx, r8
    rdx = t63;

    // 0x1815fe781: mov r14, qword ptr [rbp - 0x10]
    r14 = v2824;

    // 0x1815fe785: mov rdi, r14
    rdi = v4075;

    // 0x1815fe788: imul rdi, rdx
    rdi = v4067;

    // 0x1815fe78c: sub r13, rdi
    r13 = t64;

    // 0x1815fe799: add r9, r13
    r9 = t65;

    // 0x1815fe79c: sub rdx, rdi
    rdx = t66;

    // 0x1815fe79f: lea rsi, [rdi + r8]
    rsi = t67;

    // 0x1815fe7a3: imul r9, r11
    r9 = v4093;

    // 0x1815fe7a7: add rsi, r9
    rsi = t68;

    // 0x1815fe7aa: sub rdx, r9
    rdx = t69;

    // 0x1815fe7ca: mov rsi, rax
    rsi = v4159;

    // 0x1815fe7db: mov rdx, rsi
    rdx = v4196;

    // 0x1815fe7e2: or rdi, rdx
    rdi = v4163;

    // 0x1815fe7e5: mov rdx, rax
    rdx = v4159;

    // 0x1815fe817: or rdx, r9
    rdx = v4273;

    // 0x1815fe81a: mov rdi, rax
    rdi = v4159;

    // 0x1815fe838: btr rdx, 0x3f
    rdx = v4294;

    // 0x1815fe840: add rdx, rcx
    rdx = v4345;

    // 0x1815fe847: mov esi, dword ptr [rdx + r8]
    rsi = t70;

    // 0x1815fe850: mov edi, esi
    rdi = t70;

    // 0x1815fe852: and edi, ecx
    rdi = t71;

    // 0x1815fe854: lea r9d, [rsi + 1]
    r9 = t72;

    // 0x1815fe858: and r9d, ecx
    r9 = t73;

    // 0x1815fe85b: shr esi, 0x11
    rsi = t74;

    // 0x1815fe861: adc si, 0
    rsi = t75;

    // 0x1815fe865: shl esi, 0x11
    rsi = t76;

    // 0x1815fe876: mov r12, qword ptr [rbp - 8]
    r12 = v2900;

    // 0x1815fe87a: xor r12, rdi
    r12 = t77;

    // 0x1815fe87d: imul r12, rdi
    r12 = t78;

    // 0x1815fe881: mov rcx, r12
    rcx = v4445;

    // 0x1815fe884: shr rcx, 0x3c
    rcx = t79;

    // 0x1815fe888: mov rax, r12
    rax = v4445;

    // 0x1815fe88b: shr rax, 0x20
    rax = t80;

    // 0x1815fe88f: shr rax, cl
    rax = t81;

    // 0x1815fe892: or esi, r9d
    rsi = t82;

    // 0x1815fe899: xor rax, r12
    rax = t83;

    // 0x1815fe89c: imul rax, rdi
    rax = t84;

    // 0x1815fe8a0: mov r9, rax
    r9 = v4496;

    // 0x1815fe8ad: mov rax, qword ptr [rbp - 0x88]
    rax = v3499;

    // 0x1815fe8b4: mov rdi, rax
    rdi = v4504;

    // 0x1815fe8b7: xor rdi, rdx
    rdi = v4502;

    // 0x1815fe8be: mov rcx, rdi
    rcx = v4515;

    // 0x1815fe8c5: mov rsi, rdi
    rsi = v4515;

    // 0x1815fe8cf: xor r9, qword ptr [rbp - 0x20]
    r9 = t85;

    // 0x1815fe8d3: mov rbx, r9
    rbx = v4544;

    // 0x1815fe8ee: mov r8, rax
    r8 = v4504;

    // 0x1815fe8f1: xor r8, rdi
    r8 = v4575;

    // 0x1815fe8f8: mov rcx, r8
    rcx = v4586;

    // 0x1815fe8ff: mov rdx, r8
    rdx = v4586;

    // 0x1815fe92a: mov rdi, rax
    rdi = v4504;

    // 0x1815fe92d: mov r10, rax
    r10 = v4504;

    // 0x1815fe930: xor rdi, rsi
    rdi = v4642;

    // 0x1815fe937: mov rcx, rdi
    rcx = v4655;

    // 0x1815fe93e: mov r9, rdi
    r9 = v4655;

    // 0x1815fe969: add rsi, rbx
    rsi = t86;

    // 0x1815fe96c: imul rsi, qword ptr [rbp - 0x40]
    rsi = t87;

    // 0x1815fe971: mov r13, qword ptr [rbp - 0x18]
    r13 = v3544;

    // 0x1815fe989: sub rdi, rsi
    rdi = t88;

    // 0x1815fe98c: imul rdi, rax
    rdi = v4749;

    // 0x1815fe9a1: mov rax, r10
    rax = v4646;

    // 0x1815fe9a4: mov rbx, r10
    rbx = v4646;

    // 0x1815fe9a7: xor rax, r9
    rax = v4770;

    // 0x1815fe9ae: mov rcx, rax
    rcx = v4783;

    // 0x1815fe9b5: mov r12, rax
    r12 = v4783;

    // 0x1815fe9e0: mov r10, r8
    r10 = v4854;

    // 0x1815fe9f1: mov r9, rbx
    r9 = v4774;

    // 0x1815fe9f4: xor r9, r8
    r9 = v4860;

    // 0x1815fe9fb: mov rcx, r9
    rcx = v4871;

    // 0x1815fea02: mov r14, r9
    r14 = v4871;

    // 0x1815fea0f: mov rbx, r10
    rbx = v4900;

    // 0x1815fea20: add rdi, rsi
    rdi = t89;

    // 0x1815fea23: sub r14, rdi
    r14 = t90;

    // 0x1815fea30: add r10, r14
    r10 = t91;

    // 0x1815fea3d: mov r9, qword ptr [rbp - 0x68]
    r9 = v4131;

    // 0x1815fea41: mov r8, r9
    r8 = v4966;

    // 0x1815fea44: xor r8, rdx
    r8 = v4964;

    // 0x1815fea4b: mov rcx, r8
    rcx = v4977;

    // 0x1815fea52: mov rax, r8
    rax = v4977;

    // 0x1815fea60: add r10, rdi
    r10 = v4938;

    // 0x1815fea74: mov r8, r9
    r8 = v4966;

    // 0x1815fea77: xor r8, rdi
    r8 = v5029;

    // 0x1815fea7e: mov rcx, r8
    rcx = v5040;

    // 0x1815fea85: mov rdx, r8
    rdx = v5040;

    // 0x1815feaa3: mov r8, r9
    r8 = v4966;

    // 0x1815feaa6: mov rsi, r9
    rsi = v4966;

    // 0x1815feaa9: xor r8, rdi
    r8 = v5087;

    // 0x1815feab0: mov rcx, r8
    rcx = v5100;

    // 0x1815feab7: mov r9, r8
    r9 = v5100;

    // 0x1815feae8: mov r12, r13
    r12 = v4725;

    // 0x1815feaf8: sub r8, r10
    r8 = t92;

    // 0x1815feb03: imul r8, rdi
    r8 = v5178;

    // 0x1815feb1a: mov r9, rsi
    r9 = v5091;

    // 0x1815feb1d: xor r9, rdi
    r9 = v5219;

    // 0x1815feb24: mov rcx, r9
    rcx = v5230;

    // 0x1815feb2b: mov r11, r9
    r11 = v5230;

    // 0x1815feb6a: mov rdi, rsi
    rdi = v5091;

    // 0x1815feb6d: xor rdi, rdx
    rdi = v5311;

    // 0x1815feb74: mov rcx, rdi
    rcx = v5322;

    // 0x1815feb7b: mov r9, rdi
    r9 = v5322;

    // 0x1815feb8f: sub r9, r10
    r9 = t93;

    // 0x1815feb92: sub r9, r8
    r9 = t94;

    // 0x1815feb9f: add rdi, r9
    rdi = t95;

    // 0x1815febac: mov rbx, qword ptr [rbp - 8]
    rbx = v2900;

    // 0x1815febb0: mov r9, rbx
    r9 = v5397;

    // 0x1815febb3: xor r9, rax
    r9 = t96;

    // 0x1815febb6: imul r9, rax
    r9 = t97;

    // 0x1815febba: mov rcx, r9
    rcx = v5408;

    // 0x1815febbd: shr rcx, 0x3c
    rcx = t98;

    // 0x1815febc1: mov rdx, r9
    rdx = v5408;

    // 0x1815febc4: shr rdx, 0x20
    rdx = t99;

    // 0x1815febc8: shr rdx, cl
    rdx = t100;

    // 0x1815febcb: xor rdx, r9
    rdx = t101;

    // 0x1815febd8: mov r14, rbx
    r14 = v5397;

    // 0x1815febdb: mov r13, rbx
    r13 = v5397;

    // 0x1815febde: xor r14, r9
    r14 = t102;

    // 0x1815febe1: imul r14, r9
    r14 = t103;

    // 0x1815febe5: mov rcx, r14
    rcx = v5457;

    // 0x1815febe8: shr rcx, 0x3c
    rcx = t104;

    // 0x1815febec: mov r11, r14
    r11 = v5457;

    // 0x1815febef: shr r11, 0x20
    r11 = t105;

    // 0x1815febf3: shr r11, cl
    r11 = t106;

    // 0x1815febf6: imul rdx, rax
    rdx = t107;

    // 0x1815febfa: xor r11, r14
    r11 = t108;

    // 0x1815febfd: imul r11, r9
    r11 = t109;

    // 0x1815fec01: xor r11, rdx
    r11 = t110;

    // 0x1815fec0e: mov r9, rbx
    r9 = v5397;

    // 0x1815fec11: xor r9, rax
    r9 = t111;

    // 0x1815fec14: imul r9, rax
    r9 = t112;

    // 0x1815fec18: mov rcx, r9
    rcx = v5519;

    // 0x1815fec1b: shr rcx, 0x3c
    rcx = t113;

    // 0x1815fec1f: mov r14, r9
    r14 = v5519;

    // 0x1815fec22: shr r14, 0x20
    r14 = t114;

    // 0x1815fec26: shr r14, cl
    r14 = t115;

    // 0x1815fec33: xor rcx, r11
    rcx = t116;

    // 0x1815fec36: xor r14, r9
    r14 = t117;

    // 0x1815fec39: imul r14, rax
    r14 = t118;

    // 0x1815fec3d: xor r14, rdx
    r14 = t119;

    // 0x1815fec4a: xor rax, r14
    rax = t120;

    // 0x1815fec4d: or rax, rcx
    rax = t121;

    // 0x1815fec5a: mov r11, rbx
    r11 = v5397;

    // 0x1815fec5d: xor r11, r9
    r11 = t122;

    // 0x1815fec60: imul r11, r9
    r11 = t123;

    // 0x1815fec64: mov rcx, r11
    rcx = v5602;

    // 0x1815fec67: shr rcx, 0x3c
    rcx = t124;

    // 0x1815fec6b: mov r14, r11
    r14 = v5602;

    // 0x1815fec6e: shr r14, 0x20
    r14 = t125;

    // 0x1815fec72: shr r14, cl
    r14 = t126;

    // 0x1815fec75: xor r14, r11
    r14 = t127;

    // 0x1815fec78: imul r14, r9
    r14 = t128;

    // 0x1815fec7c: xor r14, rdx
    r14 = t129;

    // 0x1815fec89: xor rcx, r14
    rcx = t130;

    // 0x1815fec90: mov r15, qword ptr [rbp - 0x28]
    r15 = v3972;

    // 0x1815fec9a: lea rbx, [r8 + rdi]
    rbx = v5199;

    // 0x1815fec9e: add rbx, r10
    rbx = t131;

    // 0x1815fecab: sub r11, rbx
    r11 = t132;

    // 0x1815fecbc: or rcx, rax
    rcx = t133;

    // 0x1815fecbf: sete sil
    rsi = t134;

    // 0x1815feccd: imul rax, qword ptr [rbp - 0x30]
    rax = t135;

    // 0x1815fecd2: mov r9, r13
    r9 = v5448;

    // 0x1815fecd5: add rax, r13
    rax = t136;

    // 0x1815fece2: xor r9, r14
    r9 = t137;

    // 0x1815fece5: imul r9, r14
    r9 = t138;

    // 0x1815fece9: mov rcx, r9
    rcx = v5751;

    // 0x1815fecec: shr rcx, 0x3c
    rcx = t139;

    // 0x1815fecf0: mov r12, r9
    r12 = v5751;

    // 0x1815fecf3: shr r12, 0x20
    r12 = t140;

    // 0x1815fecf7: shr r12, cl
    r12 = t141;

    // 0x1815fecfd: xor r12, r9
    r12 = t142;

    // 0x1815fed00: imul r12, r14
    r12 = t143;

    // 0x1815fed04: xor r12, rdx
    r12 = t144;

    // 0x1815fed0e: mov rcx, r12
    rcx = v5798;

    // 0x1815fed11: sub rcx, r10
    rcx = t145;

    // 0x1815fed14: sub rcx, r8
    rcx = t146;

    // 0x1815fed17: sub rcx, rdi
    rcx = v5826;

    // 0x1815fed1a: sub rcx, r11
    rcx = v5834;

    // 0x1815fed27: add rdx, rcx
    rdx = t147;

    // 0x1815fed2a: add rbx, qword ptr [rbp - 0xb8]
    rbx = t148;

    // 0x1815fed31: add rbx, r11
    rbx = v5860;

    // 0x1815fed46: add rbx, rcx
    rbx = t149;

    // 0x1815fed49: add rbx, rdx
    rbx = v5893;

    // 0x1815fed50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3458;

    // 0x1815fed57: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3880;

    // 0x1815fed5e: sub rcx, rdi
    rcx = t150;

    // 0x1815fed61: mov r13, rsi
    r13 = v5780;

    // 0x1815fed64: or r13, qword ptr [rbp - 0x58]
    r13 = v5693;

    // 0x1815fed68: mov r12, qword ptr [rbp - 0x40]
    r12 = v3331;

    // 0x1815fed6c: mov r8, qword ptr [rbp - 0x20]
    r8 = v5186;

    // 0x1815fed70: or r12, r8
    r12 = t151;

    // 0x1815fed73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4729;

    // 0x1815fed77: or r12, rdx
    r12 = t152;

    // 0x1815fed7a: or r12, r13
    r12 = v5954;

    // 0x1815fed7d: mov r15, qword ptr [rbp - 0x60]
    r15 = v4900;

    // 0x1815fed81: or r12, r15
    r12 = v5961;

    // 0x1815fed84: mov r9, qword ptr [rbp - 0x10]
    r9 = v5293;

    // 0x1815fed88: or r12, r9
    r12 = v5970;

    // 0x1815fed8b: imul rcx, r12
    rcx = t153;

    // 0x1815fed8f: add rcx, rdi
    rcx = t154;

    // 0x1815fed92: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1815fedaf: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3312;

    // 0x1815fedb6: or r15, rdx
    r15 = v5952;

    // 0x1815fedb9: mov rdx, r15
    rdx = v6036;

    // 0x1815fedbf: imul rdx, qword ptr [rbp - 0x38]
    rdx = v3371;

    // 0x1815fedc4: add rcx, rdx
    rcx = v6052;

    // 0x1815fedc7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3390;

    // 0x1815fedce: sub rsi, rdx
    rsi = t155;

    // 0x1815fedd1: mov rdx, r13
    rdx = v5934;

    // 0x1815fedd4: or rdx, r9
    rdx = v5977;

    // 0x1815feddb: mov r9, rdx
    r9 = v6076;

    // 0x1815fede2: add rsi, rcx
    rsi = v6056;

    // 0x1815fedf3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3544;

    // 0x1815fedfa: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3643;

    // 0x1815fee01: add rsi, qword ptr [rbp - 0x50]
    rsi = t156;

    // 0x1815fee12: add rcx, rsi
    rcx = t157;

    // 0x1815fee15: imul rcx, r15
    rcx = v6150;

    // 0x1815fee2a: add rsi, rdi
    rsi = t158;

    // 0x1815fee2d: sub rsi, rcx
    rsi = t159;

    // 0x1815fee3a: add rdi, rsi
    rdi = t160;

    // 0x1815fee3d: add rax, rcx
    rax = t161;

    // 0x1815fee40: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3662;

    // 0x1815fee47: sub rdx, rcx
    rdx = t162;

    // 0x1815fee4a: imul rdi, r8
    rdi = v6200;

    // 0x1815fee4e: add rax, rdi
    rax = t163;

    // 0x1815fee51: sub rdx, rdi
    rdx = t164;

    // 0x1815fee58: add rdx, rax
    rdx = v6230;

    // 0x1815fee5f: mov r11, qword ptr [rbp - 0x80]
    r11 = v4159;

    // 0x1815fee63: mov rdi, r11
    rdi = v6269;

    // 0x1815fee66: mov rax, qword ptr [rbp - 0x90]
    rax = v3512;

    // 0x1815fee70: add rdi, rdi
    rdi = v6275;

    // 0x1815fee73: lea rsi, [r11 + rax]
    rsi = v6273;

    // 0x1815fee77: mov r9, rsi
    r9 = v6290;

    // 0x1815fee7a: sub rsi, rdi
    rsi = v6290;

    // 0x1815fee7d: mov r8, rax
    r8 = v6273;

    // 0x1815fee80: mov rdi, rax
    rdi = v6273;

    // 0x1815fee83: mov rax, qword ptr [rbp - 0x98]
    rax = v3473;

    // 0x1815fee8a: sub r8, rax
    r8 = t165;

    // 0x1815fee8d: imul r8, r15
    r8 = v6308;

    // 0x1815fee91: add r8, rax
    r8 = t166;

    // 0x1815fee9e: mov rdx, r11
    rdx = v6269;

    // 0x1815feea4: and r9, rax
    r9 = t167;

    // 0x1815feea7: mov rcx, r11
    rcx = v6269;

    // 0x1815feeae: mov r14, rdi
    r14 = v6304;

    // 0x1815feeb1: mov rax, rdi
    rax = v6304;

    // 0x1815feeb4: shr r14, 0x25
    r14 = t168;

    // 0x1815feeb8: mov r10, r11
    r10 = v6269;

    // 0x1815feebf: shr rax, 0x24
    rax = t169;

    // 0x1815feec9: adc r14d, ecx
    r14 = t170;

    // 0x1815feed6: and rsi, rcx
    rsi = t171;

    // 0x1815feedc: sbb r14d, eax
    r14 = t170;

    // 0x1815feedf: shl r14, 0x25
    r14 = t172;

    // 0x1815feee3: or r14, rsi
    r14 = t173;

    // 0x1815feee6: mov rax, r14
    rax = v6438;

    // 0x1815feee9: sub rax, r8
    rax = t174;

    // 0x1815feeec: imul rax, qword ptr [rbp - 0x20]
    rax = v6447;

    // 0x1815feef1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3460;

    // 0x1815feef8: sub rcx, r8
    rcx = t175;

    // 0x1815feefb: add r8, rax
    r8 = t176;

    // 0x1815feefe: sub rcx, rax
    rcx = t177;

    // 0x1815fef06: add rcx, r8
    rcx = v6469;

    // 0x1815fef09: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1815fef14: mov rax, qword ptr [rbp - 0x18]
    rax = v3544;

    // 0x1815fef24: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4016;

    // 0x1815fef28: or rcx, rax
    rcx = v6516;

    // 0x1815fef2b: or rcx, r13
    rcx = v5934;

    // 0x1815fef2e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3473;

    // 0x1815fef35: mov rax, r8
    rax = v6550;

    // 0x1815fef38: sub rax, r11
    rax = v6552;

    // 0x1815fef3b: or rcx, qword ptr [rbp - 0x10]
    rcx = v5293;

    // 0x1815fef47: add rax, r11
    rax = v6269;

    // 0x1815fef51: mov r13, rdx
    r13 = v6497;

    // 0x1815fef6f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3720;

    // 0x1815fef76: imul r11, rsi
    r11 = t178;

    // 0x1815fef7a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3700;

    // 0x1815fef81: add r11, rdx
    r11 = t179;

    // 0x1815fef90: mov r9, qword ptr [rbp - 0x118]
    r9 = v3741;

    // 0x1815fef97: add rax, r9
    rax = t180;

    // 0x1815fef9a: add rax, r10
    rax = v6659;

    // 0x1815fef9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4131;

    // 0x1815fefb2: imul rax, r15
    rax = v6667;

    // 0x1815fefb6: add r11, rax
    r11 = t181;

    // 0x1815fefc8: add rdi, rcx
    rdi = v6681;

    // 0x1815fefcb: add rdi, r9
    rdi = t182;

    // 0x1815fefce: sub rdi, rax
    rdi = t183;

    // 0x1815fefd1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3760;

    // 0x1815fefd8: sub rcx, rax
    rcx = t184;

    // 0x1815fefdb: mov r10, qword ptr [rbp - 0x20]
    r10 = v5186;

    // 0x1815fefdf: imul rdi, r10
    rdi = v6746;

    // 0x1815fefe3: add r11, rdi
    r11 = t185;

    // 0x1815fefe6: sub rcx, rdi
    rcx = t186;

    // 0x1815fefe9: mov r9, qword ptr [rbp - 8]
    r9 = v6076;

    // 0x1815feff1: add rcx, r11
    rcx = v6770;

    // 0x1815ff005: imul rax, rsi
    rax = t187;

    // 0x1815ff013: imul rdi, rsi
    rdi = t188;

    // 0x1815ff017: add rax, rdx
    rax = t189;

    // 0x1815ff01a: sub rdi, rdx
    rdi = t190;

    // 0x1815ff01d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x1815ff031: add rbx, rdi
    rbx = t191;

    // 0x1815ff034: add r8, rdi
    r8 = t192;

    // 0x1815ff037: add rdi, qword ptr [rbp - 0xa8]
    rdi = t193;

    // 0x1815ff03e: imul rbx, r15
    rbx = v6859;

    // 0x1815ff042: add rax, rbx
    rax = t194;

    // 0x1815ff045: sub r8, rbx
    r8 = t195;

    // 0x1815ff048: sub rdi, rbx
    rdi = t196;

    // 0x1815ff04b: imul r8, r10
    r8 = v6895;

    // 0x1815ff04f: add rax, r8
    rax = t197;

    // 0x1815ff052: sub rdi, r8
    rdi = t198;

    // 0x1815ff059: mov r11, r9
    r11 = v6786;

    // 0x1815ff05c: add rdi, rax
    rdi = v6915;

    // 0x1815ff066: mov rax, qword ptr [rbp - 0x140]
    rax = v3120;

    // 0x1815ff06d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3133;

    // 0x1815ff074: sub rax, rcx
    rax = t199;

    // 0x1815ff077: imul rax, r12
    rax = t200;

    // 0x1815ff07b: add rax, rcx
    rax = t201;

    // 0x1815ff085: mov r12, r13
    r12 = v6603;

    // 0x1815ff096: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3153;

    // 0x1815ff0ad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3331;

    // 0x1815ff0b1: imul rax, rdi
    rax = t202;

    // 0x1815ff0b5: add rsi, rax
    rsi = t203;

    // 0x1815ff0b8: add rdx, rsi
    rdx = t204;

    // 0x1815ff0bb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3486;

    // 0x1815ff0c2: sub r9, rdx
    r9 = t205;

    // 0x1815ff0cf: add rcx, r9
    rcx = t206;

    // 0x1815ff0d2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6164;

    // 0x1815ff0d6: sub rdx, rsi
    rdx = t207;

    // 0x1815ff0d9: imul r15, rcx
    r15 = v7053;

    // 0x1815ff0dd: sub rdx, r15
    rdx = t208;

    // 0x1815ff0e0: mov rsi, rdx
    rsi = v7075;

    // 0x1815ff0ed: add rdx, rsi
    rdx = t209;

    // 0x1815ff0f0: imul rdx, r10
    rdx = v7087;

    // 0x1815ff0f4: sub rcx, r15
    rcx = t210;

    // 0x1815ff0f7: sub rcx, rdx
    rcx = t211;

    // 0x1815ff0fe: add rax, qword ptr [rbp - 0xb0]
    rax = t212;

    // 0x1815ff105: add rax, r15
    rax = t213;

    // 0x1815ff108: add rax, rdx
    rax = t214;

    // 0x1815ff10b: add rax, rcx
    rax = v7135;

    // 0x1815ff115: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3942;

    // 0x1815ff11c: or rcx, qword ptr [rbp - 0x18]
    rcx = v7162;

    // 0x1815ff120: mov rax, qword ptr [rbp - 0x88]
    rax = v3499;

    // 0x1815ff127: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4159;

    // 0x1815ff12b: sub rax, rdx
    rax = v7171;

    // 0x1815ff12e: mov r9, qword ptr [rbp - 0x28]
    r9 = v5780;

    // 0x1815ff132: or rcx, r9
    rcx = v7164;

    // 0x1815ff139: add rcx, rdx
    rcx = v7173;

    // 0x1815ff143: mov rax, qword ptr [rbp - 0x90]
    rax = v3512;

    // 0x1815ff14a: sub rax, r14
    rax = t215;

    // 0x1815ff152: add rax, r14
    rax = v6438;

    // 0x1815ff166: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4544;

    // 0x1815ff16d: sub rax, rcx
    rax = t216;

    // 0x1815ff170: mov r8, qword ptr [rbp - 0x58]
    r8 = v5693;

    // 0x1815ff178: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3445;

    // 0x1815ff17f: add rcx, rdx
    rcx = t217;

    // 0x1815ff182: add rcx, rax
    rcx = v7268;

    // 0x1815ff18f: sub rax, rcx
    rax = t218;

    // 0x1815ff192: mov rsi, rcx
    rsi = v7276;

    // 0x1815ff19f: add rcx, rsi
    rcx = t219;

    // 0x1815ff1a6: add rcx, rax
    rcx = v7298;

    // 0x1815ff1bd: add rax, qword ptr [rbp - 0xc0]
    rax = t220;

    // 0x1815ff1d5: imul rcx, rdi
    rcx = t221;

    // 0x1815ff1e3: add rax, rcx
    rax = t222;

    // 0x1815ff1e6: imul rax, qword ptr [rbp - 0x70]
    rax = v7366;

    // 0x1815ff1eb: sub rcx, rax
    rcx = t223;

    // 0x1815ff1f8: add rdx, rcx
    rdx = t224;

    // 0x1815ff200: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5293;

    // 0x1815ff204: or rdi, r10
    rdi = v6764;

    // 0x1815ff207: sub rcx, rdx
    rcx = v7378;

    // 0x1815ff214: add rsi, rcx
    rsi = t225;

    // 0x1815ff217: imul rsi, rdi
    rsi = v7419;

    // 0x1815ff21b: sub rcx, rsi
    rcx = t226;

    // 0x1815ff228: add rdi, rcx
    rdi = t227;

    // 0x1815ff22b: add rdi, 0x1a2cc
    rdi = t228;

    // 0x1815ff236: sub rcx, rdi
    rcx = v7431;

    // 0x1815ff243: add r8, rcx
    r8 = t229;

    // 0x1815ff24a: add rax, qword ptr [rbp - 0x150]
    rax = t230;

    // 0x1815ff251: add rax, rdx
    rax = v7483;

    // 0x1815ff254: add rax, rsi
    rax = t231;

    // 0x1815ff257: add rax, rdi
    rax = v7499;

    // 0x1815ff25a: add rax, r8
    rax = v7507;

    // 0x1815ff267: add rcx, rax
    rcx = t232;

    // 0x1815ff26a: add rcx, qword ptr [rbp - 0x30]
    rcx = t233;

    // 0x1815ff275: pop rbp
    rbp = v2057;

    // 0x1803a3129: mov rsp, r12
    rsp = v6991;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5990;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6100;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6250;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6489;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6584;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6792;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6937;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6972;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7143;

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
    rax = v7196;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7229;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d616: mov r15, r8
    r15 = v7573;

    // 0x18005d619: mov rdi, rcx
    rdi = v7581;

    // 0x18005d626: mov r8, rdx
    r8 = v7583;

    // 0x18005d629: imul r8, rax
    r8 = t234;

    // 0x18005d62d: mov rsi, r8
    rsi = v7757;

    // 0x18005d630: shr rsi, 0x20
    rsi = t235;

    // 0x18005d634: mov rcx, r8
    rcx = v7757;

    // 0x18005d637: shr rcx, 0x3c
    rcx = t236;

    // 0x18005d63b: shr rsi, cl
    rsi = t237;

    // 0x18005d63e: xor rsi, r8
    rsi = t238;

    // 0x18005d641: imul rsi, rax
    rsi = t239;

    // 0x18005d645: xor rsi, rdx
    rsi = t240;

    // 0x18005d64d: mov r14, qword ptr [r9]
    r14 = 0x0;

    // 0x18005d650: mov rax, qword ptr [r14 + 8]
    rax = 0x0;

    // 0x18005d654: mov bpl, 1
    rbp = t241;

    // 0x18005d66f: movabs rbx, 0x7fffffffff
    rbx = 0x7fffffffff;

    // 0x18005d683: imul rcx, rsi
    rcx = t242;

    // 0x18005d691: xor r12, rdx
    r12 = t243;

    // 0x18005d694: xor r12, rcx
    r12 = t244;

    // 0x18005d6a1: imul rcx, rsi
    rcx = t245;

    // 0x18005d6ac: sub rdi, rcx
    rdi = t246;

    // 0x18005d6af: mov r13, rax
    r13 = v7817;

    // 0x18005d6b2: lea rdx, [rax + 0x20]
    rdx = 0x20;

    // 0x18005d6b6: mov r8, r15
    r8 = v7749;

    // 0x18005d6b9: mov r9, r8
    r9 = v7896;

    // 0x18005d6bc: and r9, rbx
    r9 = t247;

    // 0x18005d6bf: shr r8, 0x27
    r8 = t248;

    // 0x18005d6c3: mov rcx, r12
    rcx = v7869;

    // 0x18005d6c6: call rdi
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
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
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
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
    *(uint8_t*)0x7fff001feeff = t291;
    *(uint8_t*)0x7fff001feefe = t292;
    *(uint8_t*)0x7fff001feefd = t293;
    *(uint8_t*)0x7fff001feefc = t294;
    *(uint8_t*)0x7fff001feefb = t295;
    *(uint8_t*)0x7fff001feefa = t296;
    *(uint8_t*)0x7fff001feef9 = t297;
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
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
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
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef7f = t319;
    *(uint8_t*)0x7fff001fef7e = t320;
    *(uint8_t*)0x7fff001fef7d = t321;
    *(uint8_t*)0x7fff001fef7c = t322;
    *(uint8_t*)0x7fff001fef7b = t323;
    *(uint8_t*)0x7fff001fef7a = t324;
    *(uint8_t*)0x7fff001fef79 = t325;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180403662: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ba3bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ba3cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815fe331: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815fe36d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9fa6199570f32008;

    // 0x1815fe374: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x1815fe39c: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1815fe418: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t333;
    *(uint8_t*)0x7fff001fee2e = t334;
    *(uint8_t*)0x7fff001fee2d = t335;
    *(uint8_t*)0x7fff001fee2c = t336;
    *(uint8_t*)0x7fff001fee2b = t337;
    *(uint8_t*)0x7fff001fee2a = t338;
    *(uint8_t*)0x7fff001fee29 = t339;
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x1815fe43f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t340;
    *(uint8_t*)0x7fff001fed8e = t341;
    *(uint8_t*)0x7fff001fed8d = t342;
    *(uint8_t*)0x7fff001fed8c = t343;
    *(uint8_t*)0x7fff001fed8b = t344;
    *(uint8_t*)0x7fff001fed8a = t345;
    *(uint8_t*)0x7fff001fed89 = t346;
    *(uint64_t*)0x7fff001fed88 = v3074;

    // 0x1815fe450: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1815fe469: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3120;

    // 0x1815fe473: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t354;
    *(uint8_t*)0x7fff001fecfe = t355;
    *(uint8_t*)0x7fff001fecfd = t356;
    *(uint8_t*)0x7fff001fecfc = t357;
    *(uint8_t*)0x7fff001fecfb = t358;
    *(uint8_t*)0x7fff001fecfa = t359;
    *(uint8_t*)0x7fff001fecf9 = t360;
    *(uint64_t*)0x7fff001fecf8 = v3133;

    // 0x1815fe487: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x94;
    *(uint8_t*)0x7fff001fecee = 0xca;
    *(uint8_t*)0x7fff001feced = 0x62;
    *(uint8_t*)0x7fff001fecec = 0x23;
    *(uint8_t*)0x7fff001feceb = 0x70;
    *(uint8_t*)0x7fff001fecea = 0x32;
    *(uint8_t*)0x7fff001fece9 = 0xd1;
    *(uint64_t*)0x7fff001fece8 = v3153;

    // 0x1815fe4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x51;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0xb8;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xe3;
    *(uint8_t*)0x7fff001fed82 = 0xd8;
    *(uint8_t*)0x7fff001fed81 = 0x6c;
    *(uint64_t*)0x7fff001fed80 = v3181;

    // 0x1815fe4ea: cmp r11, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1815fe4ff: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3312;

    // 0x1815fe506: and r8d, edi
    *(bytes<0>*)<sym> = t362;

    // 0x1815fe510: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3340;

    // 0x1815fe533: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v3371;

    // 0x1815fe53c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t370;
    *(uint8_t*)0x7fff001fed36 = t371;
    *(uint8_t*)0x7fff001fed35 = t372;
    *(uint8_t*)0x7fff001fed34 = t373;
    *(uint8_t*)0x7fff001fed33 = t374;
    *(uint8_t*)0x7fff001fed32 = t375;
    *(uint8_t*)0x7fff001fed31 = t376;
    *(uint64_t*)0x7fff001fed30 = v3390;

    // 0x1815fe551: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v3331;

    // 0x1815fe55a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t384;
    *(uint8_t*)0x7fff001fece6 = t385;
    *(uint8_t*)0x7fff001fece5 = t386;
    *(uint8_t*)0x7fff001fece4 = t387;
    *(uint8_t*)0x7fff001fece3 = t388;
    *(uint8_t*)0x7fff001fece2 = t389;
    *(uint8_t*)0x7fff001fece1 = t390;
    *(uint64_t*)0x7fff001fece0 = v3426;

    // 0x1815fe565: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd8;
    *(uint8_t*)0x7fff001fed7e = 0x1;
    *(uint8_t*)0x7fff001fed7d = 0x54;
    *(uint8_t*)0x7fff001fed7c = 0x9a;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0xd7;
    *(uint8_t*)0x7fff001fed79 = 0x54;
    *(uint64_t*)0x7fff001fed78 = v3445;

    // 0x1815fe579: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t391;
    *(uint8_t*)0x7fff001fed16 = t392;
    *(uint8_t*)0x7fff001fed15 = t393;
    *(uint8_t*)0x7fff001fed14 = t394;
    *(uint8_t*)0x7fff001fed13 = t395;
    *(uint8_t*)0x7fff001fed12 = t396;
    *(uint8_t*)0x7fff001fed11 = t397;
    *(uint64_t*)0x7fff001fed10 = v3460;

    // 0x1815fe588: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t398;
    *(uint8_t*)0x7fff001fed9e = t399;
    *(uint8_t*)0x7fff001fed9d = t400;
    *(uint8_t*)0x7fff001fed9c = t401;
    *(uint8_t*)0x7fff001fed9b = t402;
    *(uint8_t*)0x7fff001fed9a = t403;
    *(uint8_t*)0x7fff001fed99 = t404;
    *(uint64_t*)0x7fff001fed98 = v3473;

    // 0x1815fe597: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t405;
    *(uint8_t*)0x7fff001fed96 = t406;
    *(uint8_t*)0x7fff001fed95 = t407;
    *(uint8_t*)0x7fff001fed94 = t408;
    *(uint8_t*)0x7fff001fed93 = t409;
    *(uint8_t*)0x7fff001fed92 = t410;
    *(uint8_t*)0x7fff001fed91 = t411;
    *(uint64_t*)0x7fff001fed90 = v3486;

    // 0x1815fe5a6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3499;

    // 0x1815fe5b5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t412;
    *(uint8_t*)0x7fff001feda6 = t413;
    *(uint8_t*)0x7fff001feda5 = t414;
    *(uint8_t*)0x7fff001feda4 = t415;
    *(uint8_t*)0x7fff001feda3 = t416;
    *(uint8_t*)0x7fff001feda2 = t417;
    *(uint8_t*)0x7fff001feda1 = t418;
    *(uint64_t*)0x7fff001feda0 = v3512;

    // 0x1815fe5d3: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001fecdf = t354;
    *(uint8_t*)0x7fff001fecde = t355;
    *(uint8_t*)0x7fff001fecdd = t356;
    *(uint8_t*)0x7fff001fecdc = t357;
    *(uint8_t*)0x7fff001fecdb = t358;
    *(uint8_t*)0x7fff001fecda = t359;
    *(uint8_t*)0x7fff001fecd9 = t360;
    *(uint64_t*)0x7fff001fecd8 = v3133;

    // 0x1815fe62b: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t419;
    *(uint8_t*)0x7fff001fee06 = t420;
    *(uint8_t*)0x7fff001fee05 = t421;
    *(uint8_t*)0x7fff001fee04 = t422;
    *(uint8_t*)0x7fff001fee03 = t423;
    *(uint8_t*)0x7fff001fee02 = t424;
    *(uint8_t*)0x7fff001fee01 = t425;
    *(uint64_t*)0x7fff001fee00 = v3622;

    // 0x1815fe640: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t426;
    *(uint8_t*)0x7fff001fed5e = t427;
    *(uint8_t*)0x7fff001fed5d = t428;
    *(uint8_t*)0x7fff001fed5c = t429;
    *(uint8_t*)0x7fff001fed5b = t430;
    *(uint8_t*)0x7fff001fed5a = t431;
    *(uint8_t*)0x7fff001fed59 = t432;
    *(uint64_t*)0x7fff001fed58 = v3643;

    // 0x1815fe64a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t433;
    *(uint8_t*)0x7fff001fed4e = t434;
    *(uint8_t*)0x7fff001fed4d = t435;
    *(uint8_t*)0x7fff001fed4c = t436;
    *(uint8_t*)0x7fff001fed4b = t437;
    *(uint8_t*)0x7fff001fed4a = t438;
    *(uint8_t*)0x7fff001fed49 = t439;
    *(uint64_t*)0x7fff001fed48 = v3662;

    // 0x1815fe664: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t440;
    *(uint8_t*)0x7fff001fed26 = t441;
    *(uint8_t*)0x7fff001fed25 = t442;
    *(uint8_t*)0x7fff001fed24 = t443;
    *(uint8_t*)0x7fff001fed23 = t444;
    *(uint8_t*)0x7fff001fed22 = t445;
    *(uint8_t*)0x7fff001fed21 = t446;
    *(uint64_t*)0x7fff001fed20 = v3700;

    // 0x1815fe672: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x1815fe68a: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t454;
    *(uint8_t*)0x7fff001fed1e = t455;
    *(uint8_t*)0x7fff001fed1d = t456;
    *(uint8_t*)0x7fff001fed1c = t457;
    *(uint8_t*)0x7fff001fed1b = t458;
    *(uint8_t*)0x7fff001fed1a = t459;
    *(uint8_t*)0x7fff001fed19 = t460;
    *(uint64_t*)0x7fff001fed18 = v3741;

    // 0x1815fe694: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v3760;

    // 0x1815fe6a5: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v3458;

    // 0x1815fe6c0: or r15d, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1815fe6c3: cmp rdi, r9
    *(bytes<0>*)<sym> = t476;

    // 0x1815fe6c6: adc ebx, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x1815fe6cc: cmp rdi, rsi
    *(bytes<0>*)<sym> = t478;

    // 0x1815fe6cf: sbb ebx, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x1815fe6d9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t480;
    *(uint8_t*)0x7fff001fed6e = t481;
    *(uint8_t*)0x7fff001fed6d = t482;
    *(uint8_t*)0x7fff001fed6c = t483;
    *(uint8_t*)0x7fff001fed6b = t484;
    *(uint8_t*)0x7fff001fed6a = t485;
    *(uint8_t*)0x7fff001fed69 = t486;
    *(uint64_t*)0x7fff001fed68 = v3880;

    // 0x1815fe6ea: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fecdf = t480;
    *(uint8_t*)0x7fff001fecde = t481;
    *(uint8_t*)0x7fff001fecdd = t482;
    *(uint8_t*)0x7fff001fecdc = t483;
    *(uint8_t*)0x7fff001fecdb = t484;
    *(uint8_t*)0x7fff001fecda = t485;
    *(uint8_t*)0x7fff001fecd9 = t486;
    *(uint64_t*)0x7fff001fecd8 = v3880;

    // 0x1815fe70e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd7df81538737cb8f;

    // 0x1815fe715: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3942;

    // 0x1815fe729: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd7df81538737cb90;

    // 0x1815fe73d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x504cc7e60f6871de;

    // 0x1815fe74e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x504cc7e60f6871dd;

    // 0x1815fe751: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3544;

    // 0x1815fe75d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x1815fe7b1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4131;

    // 0x1815fe7b9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3972;

    // 0x1815fe7d3: cmp edi, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe7e8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4159;

    // 0x1815fe7f3: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe821: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fe847: mov esi, dword ptr [rdx + r8]
    *(bytes<0>*)<sym> = t487;

    // 0x1815fe852: and edi, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1815fe854: lea r9d, [rsi + 1]
    *(bytes<0>*)<sym> = t489;

    // 0x1815fe858: and r9d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1815fe85b: shr esi, 0x11
    *(bytes<0>*)<sym> = t491;

    // 0x1815fe85e: cmp r9d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1815fe865: shl esi, 0x11
    *(bytes<0>*)<sym> = t493;

    // 0x1815fe872: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1815fe892: or esi, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1815fe895: mov dword ptr [rdx + r8], esi
    *(uint8_t*)0x7fff001fecdb = t495;
    *(uint8_t*)0x7fff001fecda = t496;
    *(uint8_t*)0x7fff001fecd9 = t497;
    *(uint32_t*)0x7fff001fecd8 = v4474;

    // 0x1815fe8d6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t498;
    *(uint8_t*)0x7fff001fed56 = t499;
    *(uint8_t*)0x7fff001fed55 = t500;
    *(uint8_t*)0x7fff001fed54 = t501;
    *(uint8_t*)0x7fff001fed53 = t502;
    *(uint8_t*)0x7fff001fed52 = t503;
    *(uint8_t*)0x7fff001fed51 = t504;
    *(uint64_t*)0x7fff001fed50 = v4544;

    // 0x1815fe97b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4729;

    // 0x1815fe9d9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xccaec93e0f3423c9;

    // 0x1815fea12: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4900;

    // 0x1815feaff: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5186;

    // 0x1815feb49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbe8126768e295954;

    // 0x1815feb5c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5293;

    // 0x1815fecb2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5693;

    // 0x1815fed07: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v5798;

    // 0x1815fed34: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5780;

    // 0x1815fed4c: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v5901;

    // 0x1815fed96: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v5901;

    // 0x1815fed99: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v5990;

    // 0x1815fedde: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6076;

    // 0x1815fede5: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
    *(uint64_t*)0x7fff001fee78 = v6100;

    // 0x1815fee26: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x5c;
    *(uint8_t*)0x7fff001fedfe = 0x62;
    *(uint8_t*)0x7fff001fedfd = 0x8d;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x1a;
    *(uint8_t*)0x7fff001fedfa = 0x62;
    *(uint8_t*)0x7fff001fedf9 = 0xe;
    *(uint64_t*)0x7fff001fedf8 = v6164;

    // 0x1815fee5b: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t533;
    *(uint8_t*)0x7fff001feebe = t534;
    *(uint8_t*)0x7fff001feebd = t535;
    *(uint8_t*)0x7fff001feebc = t536;
    *(uint8_t*)0x7fff001feebb = t537;
    *(uint8_t*)0x7fff001feeba = t538;
    *(uint8_t*)0x7fff001feeb9 = t539;
    *(uint64_t*)0x7fff001feeb8 = v6250;

    // 0x1815feec6: cmp r9, rdx
    *(bytes<0>*)<sym> = v6339;

    // 0x1815feec9: adc r14d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x1815feed9: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fef0d: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t541;
    *(uint8_t*)0x7fff001feec6 = t542;
    *(uint8_t*)0x7fff001feec5 = t543;
    *(uint8_t*)0x7fff001feec4 = t544;
    *(uint8_t*)0x7fff001feec3 = t545;
    *(uint8_t*)0x7fff001feec2 = t546;
    *(uint8_t*)0x7fff001feec1 = t547;
    *(uint64_t*)0x7fff001feec0 = v6489;

    // 0x1815fef20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6516;

    // 0x1815fef3f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6562;

    // 0x1815fef4a: mov qword ptr [rdx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v6584;

    // 0x1815fef84: cmp rax, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815fefbd: cmp rcx, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815feff4: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t548;
    *(uint8_t*)0x7fff001fef0e = t549;
    *(uint8_t*)0x7fff001fef0d = t550;
    *(uint8_t*)0x7fff001fef0c = t551;
    *(uint8_t*)0x7fff001fef0b = t552;
    *(uint8_t*)0x7fff001fef0a = t553;
    *(uint8_t*)0x7fff001fef09 = t554;
    *(uint64_t*)0x7fff001fef08 = v6792;

    // 0x1815ff05f: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t555;
    *(uint8_t*)0x7fff001fef36 = t556;
    *(uint8_t*)0x7fff001fef35 = t557;
    *(uint8_t*)0x7fff001fef34 = t558;
    *(uint8_t*)0x7fff001fef33 = t559;
    *(uint8_t*)0x7fff001fef32 = t560;
    *(uint8_t*)0x7fff001fef31 = t561;
    *(uint64_t*)0x7fff001fef30 = v6937;

    // 0x1815ff07e: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t562;
    *(uint8_t*)0x7fff001fef3e = t563;
    *(uint8_t*)0x7fff001fef3d = t564;
    *(uint8_t*)0x7fff001fef3c = t565;
    *(uint8_t*)0x7fff001fef3b = t566;
    *(uint8_t*)0x7fff001fef3a = t567;
    *(uint8_t*)0x7fff001fef39 = t568;
    *(uint64_t*)0x7fff001fef38 = v6972;

    // 0x1815ff10e: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t569;
    *(uint8_t*)0x7fff001fef66 = t570;
    *(uint8_t*)0x7fff001fef65 = t571;
    *(uint8_t*)0x7fff001fef64 = t572;
    *(uint8_t*)0x7fff001fef63 = t573;
    *(uint8_t*)0x7fff001fef62 = t574;
    *(uint8_t*)0x7fff001fef61 = t575;
    *(uint64_t*)0x7fff001fef60 = v7143;

    // 0x1815ff13c: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7196;

    // 0x1815ff155: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t576;
    *(uint8_t*)0x7fff001fefbe = t577;
    *(uint8_t*)0x7fff001fefbd = t578;
    *(uint8_t*)0x7fff001fefbc = t579;
    *(uint8_t*)0x7fff001fefbb = t580;
    *(uint8_t*)0x7fff001fefba = t581;
    *(uint8_t*)0x7fff001fefb9 = t582;
    *(uint64_t*)0x7fff001fefb8 = v7229;

    // 0x1815ff1a9: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t583;
    *(uint8_t*)0x7fff001fefde = t584;
    *(uint8_t*)0x7fff001fefdd = t585;
    *(uint8_t*)0x7fff001fefdc = t586;
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint64_t*)0x7fff001fefd8 = v7310;

    // 0x1815ff1c4: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t590;
    *(uint8_t*)0x7fff001fefe6 = t591;
    *(uint8_t*)0x7fff001fefe5 = t592;
    *(uint8_t*)0x7fff001fefe4 = t593;
    *(uint8_t*)0x7fff001fefe3 = t594;
    *(uint8_t*)0x7fff001fefe2 = t595;
    *(uint8_t*)0x7fff001fefe1 = t596;
    *(uint64_t*)0x7fff001fefe0 = v7339;

    // 0x1803a312c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1803a3131;

    // 0x1803a3139: call 0x18005d606
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1803a313e;

    // 0x18005d606: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7589;

    // 0x18005d608: push r14
    *(uint8_t*)0x7fff001fefef = t597;
    *(uint8_t*)0x7fff001fefee = t598;
    *(uint8_t*)0x7fff001fefed = t599;
    *(uint8_t*)0x7fff001fefec = t600;
    *(uint8_t*)0x7fff001fefeb = t601;
    *(uint8_t*)0x7fff001fefea = t602;
    *(uint8_t*)0x7fff001fefe9 = t603;
    *(uint64_t*)0x7fff001fefe8 = v7593;

    // 0x18005d60a: push r13
    *(uint8_t*)0x7fff001fefe7 = t604;
    *(uint8_t*)0x7fff001fefe6 = t605;
    *(uint8_t*)0x7fff001fefe5 = t606;
    *(uint8_t*)0x7fff001fefe4 = t607;
    *(uint8_t*)0x7fff001fefe3 = t608;
    *(uint8_t*)0x7fff001fefe2 = t609;
    *(uint8_t*)0x7fff001fefe1 = t610;
    *(uint64_t*)0x7fff001fefe0 = v7613;

    // 0x18005d60c: push r12
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v7603;

    // 0x18005d60e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t618;
    *(uint8_t*)0x7fff001fefd6 = t619;
    *(uint8_t*)0x7fff001fefd5 = t620;
    *(uint8_t*)0x7fff001fefd4 = t621;
    *(uint8_t*)0x7fff001fefd3 = t622;
    *(uint8_t*)0x7fff001fefd2 = t623;
    *(uint8_t*)0x7fff001fefd1 = t624;
    *(uint64_t*)0x7fff001fefd0 = v7609;

    // 0x18005d60f: push rdi
    *(uint8_t*)0x7fff001fefcf = t625;
    *(uint8_t*)0x7fff001fefce = t626;
    *(uint8_t*)0x7fff001fefcd = t627;
    *(uint8_t*)0x7fff001fefcc = t628;
    *(uint8_t*)0x7fff001fefcb = t629;
    *(uint8_t*)0x7fff001fefca = t630;
    *(uint8_t*)0x7fff001fefc9 = t631;
    *(uint64_t*)0x7fff001fefc8 = v7567;

    // 0x18005d610: push rbp
    *(uint8_t*)0x7fff001fefc7 = t632;
    *(uint8_t*)0x7fff001fefc6 = t633;
    *(uint8_t*)0x7fff001fefc5 = t634;
    *(uint8_t*)0x7fff001fefc4 = t635;
    *(uint8_t*)0x7fff001fefc3 = t636;
    *(uint8_t*)0x7fff001fefc2 = t637;
    *(uint8_t*)0x7fff001fefc1 = t638;
    *(uint64_t*)0x7fff001fefc0 = v7623;

    // 0x18005d611: push rbx
    *(uint8_t*)0x7fff001fefbf = t639;
    *(uint8_t*)0x7fff001fefbe = t640;
    *(uint8_t*)0x7fff001fefbd = t641;
    *(uint8_t*)0x7fff001fefbc = t642;
    *(uint8_t*)0x7fff001fefbb = t643;
    *(uint8_t*)0x7fff001fefba = t644;
    *(uint8_t*)0x7fff001fefb9 = t645;
    *(uint64_t*)0x7fff001fefb8 = v7601;

    // 0x18005d648: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v7595;

    // 0x18005d657: cmp byte ptr [rax + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d65b: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef8f = t653;
    *(uint8_t*)0x7fff001fef8e = t654;
    *(uint8_t*)0x7fff001fef8d = t655;
    *(uint8_t*)0x7fff001fef8c = t656;
    *(uint8_t*)0x7fff001fef8b = t657;
    *(uint8_t*)0x7fff001fef8a = t658;
    *(uint8_t*)0x7fff001fef89 = t659;
    *(uint64_t*)0x7fff001fef88 = v7583;

    // 0x18005d66a: mov qword ptr [rsp + 0x38], rdi
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v7751;

    // 0x18005d6c6: call rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd6;
    *(uint64_t*)0x7fff001fef58 = 0x18005d6c8;

    // 0xb7d79e46317b01db: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
