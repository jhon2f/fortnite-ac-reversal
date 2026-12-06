# Devirtualized pseudocode — chain driver_140429eb3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429eb3` |
| seed | `0x3fc3e659a2e201d9` |
| insns_emulated | `3801` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe12a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1082 |
| raw mem_writes | 6452 |
| stmts after lifting | 2438 |
| constant-only writes before fold | 1417 |
| constant-only writes after fold  | 1417 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe12c
```

## CSE common sub-expressions

```
    t1 = (v3494 >> 0x3e)
    t2 = (v5562 ^ v5558)
    t3 = (v5564 * v5558)
    t4 = (v5575 >> 0x3c)
    t5 = (v5584 >> 0x20)
    t6 = (v5586 >> (zext<64>(extract<7:0>(v5577)) & 0x3f))
    t7 = (v5593 ^ v5571)
    t8 = (v5609 ^ v5607)
    t9 = (v5611 * v5607)
   t10 = (v5622 >> 0x3c)
   t11 = (v5631 >> 0x20)
   t12 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t13 = (v5600 * v5558)
   t14 = (v5640 ^ v5618)
   t15 = (v5651 * v5607)
   t16 = (v5658 ^ v5647)
   t17 = (v5671 ^ v5669)
   t18 = (v5673 * v5669)
   t19 = (v5684 >> 0x3c)
   t20 = (v5693 >> 0x20)
   t21 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t22 = (v5709 ^ v5662)
   t23 = (v5702 ^ v5680)
   t24 = (v5718 * v5669)
   t25 = (v5725 ^ v5647)
   t26 = (v5736 ^ v5729)
   t27 = (v5738 | v5711)
   t28 = (v5754 ^ v5752)
   t29 = (v5756 * v5752)
   t30 = (v5767 >> 0x3c)
   t31 = (v5776 >> 0x20)
   t32 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t33 = (v5785 ^ v5763)
   t34 = (v5792 * v5752)
   t35 = (v5799 ^ v5647)
   t36 = (v5810 ^ v5803)
   t37 = (v5812 | v5745)
   t38 = concat(0x0, ((v5841 == 0) ? 0x1 : 0x0))
   t39 = zext<?>(v5895)
   t40 = (v5821 * v5903)
   t41 = (v6310 - v5978)
   t42 = (v5978 + v6320)
   t43 = (v6337 - v6335)
   t44 = (v6387 + v6339)
   t45 = (v6335 + v6542)
   t46 = (v6587 - v6579)
   t47 = (v6781 - v6579)
   t48 = (v6788 - v6597)
   t49 = (v6804 + v6796)
   t50 = (v6818 + v6579)
   t51 = (v6839 - v6831)
   t52 = (v6853 ^ v6849)
   t53 = (v6855 * v6849)
   t54 = (v6866 >> 0x3c)
   t55 = (v6875 >> 0x20)
   t56 = (v6877 >> (zext<64>(extract<7:0>(v6868)) & 0x3f))
   t57 = (v6884 ^ v6862)
   t58 = (v6900 ^ v6898)
   t59 = (v6902 * v6898)
   t60 = (v6913 >> 0x3c)
   t61 = (v6922 >> 0x20)
   t62 = (v6924 >> (zext<64>(extract<7:0>(v6915)) & 0x3f))
   t63 = (v6891 * v6849)
   t64 = (v6931 ^ v6909)
   t65 = (v6942 * v6898)
   t66 = (v6949 ^ v6938)
   t67 = (v6962 ^ v6960)
   t68 = (v6964 * v6960)
   t69 = (v6975 >> 0x3c)
   t70 = (v6984 >> 0x20)
   t71 = (v6986 >> (zext<64>(extract<7:0>(v6977)) & 0x3f))
   t72 = (v7000 ^ v6953)
   t73 = (v6993 ^ v6971)
   t74 = (v7009 * v6960)
   t75 = (v7016 ^ v6938)
   t76 = (v7027 ^ v7020)
   t77 = (v7029 | v7002)
   t78 = (v7045 ^ v7043)
   t79 = (v7047 * v7043)
   t80 = (v7058 >> 0x3c)
   t81 = (v7067 >> 0x20)
   t82 = (v7069 >> (zext<64>(extract<7:0>(v7060)) & 0x3f))
   t83 = (v7076 ^ v7054)
   t84 = (v7083 * v7043)
   t85 = (v7090 ^ v6938)
   t86 = (v7101 ^ v7094)
   t87 = (v7103 | v7036)
   t88 = concat(0x0, ((v7152 == 1) ? 0x1 : 0x0))
   t89 = (v6851 ^ v7158)
   t90 = (v7160 * v7158)
   t91 = (v7171 >> 0x3c)
   t92 = (v7180 >> 0x20)
   t93 = (v7182 >> (zext<64>(extract<7:0>(v7173)) & 0x3f))
   t94 = zext<?>(v7196)
   t95 = (v7189 ^ v7167)
   t96 = (v7204 * v7158)
   t97 = (v7211 ^ v6938)
   t98 = (v7215 - v6579)
   t99 = (v7222 - v6597)
  t100 = (v7238 - v7136)
  t101 = (v7254 + v7246)
  t102 = (v5978 + v3261)
  t103 = (v7264 + v6320)
  t104 = (v7272 + v6542)
  t105 = (v7280 + v6818)
  t106 = (v7288 + v7136)
  t107 = (v7304 + v7296)
  t108 = (v7256 * v7197)
  t109 = (v7306 + v7314)
  t110 = (v3380 + v3795)
  t111 = (v7382 * v7384)
  t112 = (v7392 - v7386)
  t113 = (v7384 - v7386)
  t114 = (v7414 - v7410)
  t115 = (v7430 + v7390)
  t116 = (v7432 - v7386)
  t117 = (v7440 - v7410)
  t118 = (v7386 + v7456)
  t119 = (v7458 + v7410)
  t120 = (v7448 - v7520)
  t121 = (v7466 + v7520)
  t122 = (v7318 | v7123)
  t123 = (v7524 * v7540)
  t124 = (v7532 + v7547)
  t125 = (v7581 & v3341)
  t126 = (v7596 - v7589)
  t127 = (v7606 * v7598)
  t128 = (v7614 - v7589)
  t129 = (v7589 + v7610)
  t130 = (v7616 - v7610)
  t131 = (v7598 - v7610)
  t132 = (v7624 + v7650)
  t133 = (v7662 - v7650)
  t134 = (v7672 | v7540)
  t135 = (v7664 * v7681)
  t136 = (v7688 + v7654)
  t137 = (v7713 * v7715)
  t138 = (v7723 - v7717)
  t139 = (v7715 - v7717)
  t140 = (v7717 + v7456)
  t141 = (v7739 - v7755)
  t142 = (v7747 + v7755)
  t143 = (v7759 * v7681)
  t144 = (v7767 + v7775)
  t145 = (v7799 | v7711)
  t146 = (v7808 | v7681)
  t147 = (v7810 * v7791)
  t148 = (v7897 * v7711)
  t149 = concat(extract<63:8>(v7779), 0x0)
  t150 = (v8094 - v8112)
  t151 = (v8130 - v7899)
  t152 = (v8112 + v8142)
  t153 = (v8132 - v8142)
  t154 = (v8154 * v7681)
  t155 = (v8162 + v8146)
  t156 = (v7801 | v7500)
  t157 = -(v8196)
  t158 = (v8185 * v8198)
  t159 = (v8210 - v8196)
  t160 = (v8212 - v8206)
  t161 = (v8220 * v7540)
  t162 = (v8228 + v8206)
  t163 = (v8232 + v8196)
  t164 = (v8304 * v8261)
  t165 = (v8360 - v8353)
  t166 = (v8370 * v8372)
  t167 = (v8378 * v8372)
  t168 = (v8372 * v8362)
  t169 = (v8384 + v8353)
  t170 = (v8388 - v8384)
  t171 = (v8362 - v8384)
  t172 = (v8396 + v8414)
  t173 = (v8426 - v8414)
  t174 = (v8428 * v7681)
  t175 = (v8436 + v8418)
  t176 = (v8544 + v8380)
  t177 = (v8380 - v8554)
  t178 = (v8566 + v8558)
  t179 = (v8558 - v8576)
  t180 = (v8588 + v8580)
  t181 = (v8610 + v8602)
  t182 = (v8602 - v8620)
  t183 = (v8632 + v8624)
  t184 = (v8634 * v7197)
  t185 = (v8374 + v3302)
  t186 = (v8646 + v8554)
  t187 = (v8654 + v8576)
  t188 = (v8670 + v8620)
  t189 = (v8678 + v8642)
  t190 = (v8694 + v8686)
  t191 = (v8696 + v7331)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v3276)
  t277 = extract<55:48>(v3276)
  t278 = extract<47:40>(v3276)
  t279 = extract<39:32>(v3276)
  t280 = extract<31:24>(v3276)
  t281 = extract<23:16>(v3276)
  t282 = extract<15:8>(v3276)
  t283 = extract<63:56>(v3289)
  t284 = extract<55:48>(v3289)
  t285 = extract<47:40>(v3289)
  t286 = extract<39:32>(v3289)
  t287 = extract<31:24>(v3289)
  t288 = extract<23:16>(v3289)
  t289 = extract<15:8>(v3289)
  t290 = extract<63:56>(v3315)
  t291 = extract<55:48>(v3315)
  t292 = extract<47:40>(v3315)
  t293 = extract<39:32>(v3315)
  t294 = extract<31:24>(v3315)
  t295 = extract<23:16>(v3315)
  t296 = extract<15:8>(v3315)
  t297 = extract<63:56>(v3328)
  t298 = extract<55:48>(v3328)
  t299 = extract<47:40>(v3328)
  t300 = extract<39:32>(v3328)
  t301 = extract<31:24>(v3328)
  t302 = extract<23:16>(v3328)
  t303 = extract<15:8>(v3328)
  t304 = extract<63:56>(v3341)
  t305 = extract<55:48>(v3341)
  t306 = extract<47:40>(v3341)
  t307 = extract<39:32>(v3341)
  t308 = extract<31:24>(v3341)
  t309 = extract<23:16>(v3341)
  t310 = extract<15:8>(v3341)
  t311 = extract<63:56>(v3356)
  t312 = extract<55:48>(v3356)
  t313 = extract<47:40>(v3356)
  t314 = extract<39:32>(v3356)
  t315 = extract<31:24>(v3356)
  t316 = extract<23:16>(v3356)
  t317 = extract<15:8>(v3356)
  t318 = extract<63:56>(v3380)
  t319 = extract<55:48>(v3380)
  t320 = extract<47:40>(v3380)
  t321 = extract<39:32>(v3380)
  t322 = extract<31:24>(v3380)
  t323 = extract<23:16>(v3380)
  t324 = extract<15:8>(v3380)
  t325 = extract<63:56>(v3354)
  t326 = extract<55:48>(v3354)
  t327 = extract<47:40>(v3354)
  t328 = extract<39:32>(v3354)
  t329 = extract<31:24>(v3354)
  t330 = extract<23:16>(v3354)
  t331 = extract<15:8>(v3354)
  t332 = extract<63:56>(v3496)
  t333 = extract<55:48>(v3496)
  t334 = extract<47:40>(v3496)
  t335 = extract<39:32>(v3496)
  t336 = extract<31:24>(v3496)
  t337 = extract<23:16>(v3496)
  t338 = extract<15:8>(v3496)
  t339 = extract<63:56>((v3380 + v3795))
  t340 = extract<55:48>((v3380 + v3795))
  t341 = extract<47:40>((v3380 + v3795))
  t342 = extract<39:32>((v3380 + v3795))
  t343 = extract<31:24>((v3380 + v3795))
  t344 = extract<23:16>((v3380 + v3795))
  t345 = extract<15:8>((v3380 + v3795))
  t346 = (extract<31:0>(v5851) & 0x1)
  t347 = extract<63:56>(v5896)
  t348 = extract<55:48>(v5896)
  t349 = extract<47:40>(v5896)
  t350 = extract<39:32>(v5896)
  t351 = extract<31:24>(v5895)
  t352 = extract<23:16>(v5895)
  t353 = extract<15:8>(v5895)
  t354 = extract<63:56>(v6320)
  t355 = extract<55:48>(v6320)
  t356 = extract<47:40>(v6320)
  t357 = extract<39:32>(v6320)
  t358 = extract<31:24>(v6320)
  t359 = extract<23:16>(v6320)
  t360 = extract<15:8>(v6320)
  t361 = extract<63:56>(v6542)
  t362 = extract<55:48>(v6542)
  t363 = extract<47:40>(v6542)
  t364 = extract<39:32>(v6542)
  t365 = extract<31:24>(v6542)
  t366 = extract<23:16>(v6542)
  t367 = extract<15:8>(v6542)
  t368 = extract<63:56>(v6818)
  t369 = extract<55:48>(v6818)
  t370 = extract<47:40>(v6818)
  t371 = extract<39:32>(v6818)
  t372 = extract<31:24>(v6818)
  t373 = extract<23:16>(v6818)
  t374 = extract<15:8>(v6818)
  t375 = (extract<31:0>(v7156) & 0x1)
  t376 = extract<63:56>(v7197)
  t377 = extract<55:48>(v7197)
  t378 = extract<47:40>(v7197)
  t379 = extract<39:32>(v7197)
  t380 = extract<31:24>(v7196)
  t381 = extract<23:16>(v7196)
  t382 = extract<15:8>(v7196)
  t383 = extract<63:56>(v7331)
  t384 = extract<55:48>(v7331)
  t385 = extract<47:40>(v7331)
  t386 = extract<39:32>(v7331)
  t387 = extract<31:24>(v7331)
  t388 = extract<23:16>(v7331)
  t389 = extract<15:8>(v7331)
  t390 = extract<63:56>(v7540)
  t391 = extract<55:48>(v7540)
  t392 = extract<47:40>(v7540)
  t393 = extract<39:32>(v7540)
  t394 = extract<31:24>(v7540)
  t395 = extract<23:16>(v7540)
  t396 = extract<15:8>(v7540)
  t397 = extract<63:56>(v7692)
  t398 = extract<55:48>(v7692)
  t399 = extract<47:40>(v7692)
  t400 = extract<39:32>(v7692)
  t401 = extract<31:24>(v7692)
  t402 = extract<23:16>(v7692)
  t403 = extract<15:8>(v7692)
  t404 = extract<63:56>(v7878)
  t405 = extract<55:48>(v7878)
  t406 = extract<47:40>(v7878)
  t407 = extract<39:32>(v7878)
  t408 = extract<31:24>(v7878)
  t409 = extract<23:16>(v7878)
  t410 = extract<15:8>(v7878)
  t411 = extract<63:56>(v7999)
  t412 = extract<55:48>(v7999)
  t413 = extract<47:40>(v7999)
  t414 = extract<39:32>(v7999)
  t415 = extract<31:24>(v7999)
  t416 = extract<23:16>(v7999)
  t417 = extract<15:8>(v7999)
  t418 = extract<63:56>(v7562)
  t419 = extract<55:48>(v7562)
  t420 = extract<47:40>(v7562)
  t421 = extract<39:32>(v7562)
  t422 = extract<31:24>(v7562)
  t423 = extract<23:16>(v7562)
  t424 = extract<15:8>(v7562)
  t425 = extract<63:56>(v8023)
  t426 = extract<55:48>(v8023)
  t427 = extract<47:40>(v8023)
  t428 = extract<39:32>(v8023)
  t429 = extract<31:24>(v8023)
  t430 = extract<23:16>(v8023)
  t431 = extract<15:8>(v8023)
  t432 = extract<63:56>(v7779)
  t433 = extract<55:48>(v7779)
  t434 = extract<47:40>(v7779)
  t435 = extract<39:32>(v7779)
  t436 = extract<31:24>(v7779)
  t437 = extract<23:16>(v7779)
  t438 = extract<15:8>(v7779)
  t439 = extract<63:56>(v7868)
  t440 = extract<55:48>(v7868)
  t441 = extract<47:40>(v7868)
  t442 = extract<39:32>(v7868)
  t443 = extract<31:24>(v7868)
  t444 = extract<23:16>(v7868)
  t445 = extract<15:8>(v7868)
  t446 = extract<63:56>(v8166)
  t447 = extract<55:48>(v8166)
  t448 = extract<47:40>(v8166)
  t449 = extract<39:32>(v8166)
  t450 = extract<31:24>(v8166)
  t451 = extract<23:16>(v8166)
  t452 = extract<15:8>(v8166)
  t453 = extract<63:56>(v8240)
  t454 = extract<55:48>(v8240)
  t455 = extract<47:40>(v8240)
  t456 = extract<39:32>(v8240)
  t457 = extract<31:24>(v8240)
  t458 = extract<23:16>(v8240)
  t459 = extract<15:8>(v8240)
  t460 = extract<63:56>(v8315)
  t461 = extract<55:48>(v8315)
  t462 = extract<47:40>(v8315)
  t463 = extract<39:32>(v8315)
  t464 = extract<31:24>(v8315)
  t465 = extract<23:16>(v8315)
  t466 = extract<15:8>(v8315)
  t467 = extract<63:56>(v8440)
  t468 = extract<55:48>(v8440)
  t469 = extract<47:40>(v8440)
  t470 = extract<39:32>(v8440)
  t471 = extract<31:24>(v8440)
  t472 = extract<23:16>(v8440)
  t473 = extract<15:8>(v8440)
  t474 = extract<7:0>(v8770)
  t475 = (0x2 * extract<7:0>(v8770))
  t476 = (0x3 * extract<7:0>(v8770))
  t477 = (0x4 * extract<7:0>(v8770))
  t478 = (0x5 * extract<7:0>(v8770))
  t479 = (0x6 * extract<7:0>(v8770))
  t480 = (0x7 * extract<7:0>(v8770))
  t481 = (0x8 * extract<7:0>(v8770))
  t482 = (0x9 * extract<7:0>(v8770))
  t483 = (0xa * extract<7:0>(v8770))
  t484 = (0xb * extract<7:0>(v8770))
  t485 = (0xc * extract<7:0>(v8770))
  t486 = (0xd * extract<7:0>(v8770))
  t487 = (0xe * extract<7:0>(v8770))
  t488 = (0xf * extract<7:0>(v8770))
  t489 = (0x10 * extract<7:0>(v8770))
  t490 = (0x11 * extract<7:0>(v8770))
  t491 = (0x12 * extract<7:0>(v8770))
  t492 = (0x13 * extract<7:0>(v8770))
  t493 = (0x14 * extract<7:0>(v8770))
  t494 = (0x15 * extract<7:0>(v8770))
  t495 = (0x16 * extract<7:0>(v8770))
  t496 = (0x17 * extract<7:0>(v8770))
  t497 = (0x18 * extract<7:0>(v8770))
  t498 = (0x19 * extract<7:0>(v8770))
  t499 = (0x1a * extract<7:0>(v8770))
  t500 = (0x1b * extract<7:0>(v8770))
  t501 = (0x1c * extract<7:0>(v8770))
  t502 = (0x1d * extract<7:0>(v8770))
  t503 = (0x1e * extract<7:0>(v8770))
  t504 = (0x1f * extract<7:0>(v8770))
  t505 = (0x20 * extract<7:0>(v8770))
  t506 = (0x21 * extract<7:0>(v8770))
  t507 = (0x22 * extract<7:0>(v8770))
  t508 = (0x23 * extract<7:0>(v8770))
  t509 = (0x24 * extract<7:0>(v8770))
  t510 = (0x25 * extract<7:0>(v8770))
  t511 = (0x26 * extract<7:0>(v8770))
  t512 = (0x27 * extract<7:0>(v8770))
  t513 = (0x28 * extract<7:0>(v8770))
  t514 = (0x29 * extract<7:0>(v8770))
  t515 = (0x2a * extract<7:0>(v8770))
  t516 = (0x2b * extract<7:0>(v8770))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141725b7c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14193ef2c: mov rbp, rsp
    rbp = v2770;

    // 0x14193ef36: mov r14, r12
    r14 = v2673;

    // 0x14193ef39: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14193ef41: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14193ef4d: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14193ef6f: mov rsi, rcx
    rsi = v2820;

    // 0x14193ef72: mov rbx, rcx
    rbx = v2820;

    // 0x14193ef75: xor rsi, rdi
    rsi = v2822;

    // 0x14193ef7c: mov rcx, rsi
    rcx = v2835;

    // 0x14193ef83: mov rdx, rsi
    rdx = v2835;

    // 0x14193ef97: mov r8, rcx
    r8 = v2866;

    // 0x14193efa7: mov r10, rbx
    r10 = v2826;

    // 0x14193efaa: xor r10, r9
    r10 = v2883;

    // 0x14193efb1: mov rcx, r10
    rcx = v2894;

    // 0x14193efb8: mov r11, r10
    r11 = v2894;

    // 0x14193eff8: mov r10, rbx
    r10 = v2826;

    // 0x14193effb: xor r10, rdi
    r10 = v2964;

    // 0x14193f002: mov rcx, r10
    rcx = v2986;

    // 0x14193f009: mov r11, r10
    r11 = v2986;

    // 0x14193f030: or rcx, r9
    rcx = v2957;

    // 0x14193f041: mov r10, rbx
    r10 = v2826;

    // 0x14193f044: xor r10, r9
    r10 = v3069;

    // 0x14193f04b: mov rcx, r10
    rcx = v3080;

    // 0x14193f052: mov r11, r10
    r11 = v3080;

    // 0x14193f081: imul rcx, rdx
    rcx = v3137;

    // 0x14193f085: mov r10, rdx
    r10 = v3143;

    // 0x14193f0cb: imul rsi, rdx
    rsi = v3223;

    // 0x14193f0cf: mov r11, rdx
    r11 = v3203;

    // 0x14193f0d5: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x14193f0e7: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x14193f0f2: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x14193f100: mov rdi, qword ptr [r14 + 0xc0]
    rdi = v2390;

    // 0x14193f10e: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x14193f11c: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x14193f12a: mov r9, qword ptr [r14 + 0x150]
    r9 = v2403;

    // 0x14193f138: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x14193f13f: mov rsi, qword ptr [r14 + 0x170]
    rsi = v2049;

    // 0x14193f154: mov rdx, qword ptr [r14 + 8]
    rdx = v2048;

    // 0x14193f18c: imul rsi, r10
    rsi = v3427;

    // 0x14193f19c: imul rcx, r11
    rcx = v3441;

    // 0x14193f1ac: mov rsi, r9
    rsi = v3341;

    // 0x14193f1af: shr rsi, cl
    rsi = t1;

    // 0x14193f1e5: imul rsi, r10
    rsi = v3546;

    // 0x14193f1f5: imul rcx, r11
    rcx = v3560;

    // 0x14193f25c: imul rcx, r10
    rcx = v3690;

    // 0x14193f274: imul rax, r11
    rax = v3726;

    // 0x14193f2cb: imul rsi, r10
    rsi = v3843;

    // 0x14193f2db: imul rcx, r11
    rcx = v3857;

    // 0x14193f2f3: mov r8, qword ptr [rbp - 0x38]
    r8 = v2796;

    // 0x14193f2f7: mov r9, r8
    r9 = v3906;

    // 0x14193f2fa: xor r9, rsi
    r9 = v3904;

    // 0x14193f301: mov rcx, r9
    rcx = v3917;

    // 0x14193f308: mov r10, r9
    r10 = v3917;

    // 0x14193f31f: mov r11, r8
    r11 = v3906;

    // 0x14193f322: xor r11, rdx
    r11 = v3953;

    // 0x14193f329: mov rcx, r11
    rcx = v3964;

    // 0x14193f330: mov r9, r11
    r9 = v3964;

    // 0x14193f348: mov rdx, r10
    rdx = v3993;

    // 0x14193f355: mov r10, r8
    r10 = v3906;

    // 0x14193f358: xor r10, rsi
    r10 = v4017;

    // 0x14193f35f: mov rcx, r10
    rcx = v4028;

    // 0x14193f366: mov r11, r10
    r11 = v4028;

    // 0x14193f387: mov rax, rdx
    rax = v4015;

    // 0x14193f3cf: mov r15, r12
    r15 = v2809;

    // 0x14193f3e1: or r10, rcx
    r10 = v4059;

    // 0x14193f3f1: xor r8, r10
    r8 = v4214;

    // 0x14193f3f8: mov rcx, r8
    rcx = v4223;

    // 0x14193f3ff: mov r14, r8
    r14 = v4223;

    // 0x14193f413: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3805;

    // 0x14193f440: mov r8, qword ptr [rbp - 0x10]
    r8 = v2874;

    // 0x14193f448: imul rcx, rdi
    rcx = v4308;

    // 0x14193f44c: mov r10, rdi
    r10 = v4299;

    // 0x14193f467: mov r12, qword ptr [rbp - 8]
    r12 = v2794;

    // 0x14193f471: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3173;

    // 0x14193f478: or rcx, rdx
    rcx = v4333;

    // 0x14193f47b: imul r9, rcx
    r9 = v4343;

    // 0x14193f4a7: imul rsi, r10
    rsi = v4420;

    // 0x14193f4b5: imul r14, rcx
    r14 = v4445;

    // 0x14193f4c9: mov rbx, rcx
    rbx = v4467;

    // 0x14193f4e0: mov rdi, r8
    rdi = v4306;

    // 0x14193f4f3: imul r9, r10
    r9 = v4509;

    // 0x14193f4f7: mov r11, r10
    r11 = v4314;

    // 0x14193f529: mov rax, qword ptr [rbp - 0x28]
    rax = v3154;

    // 0x14193f52d: imul r10, rax
    r10 = v4563;

    // 0x14193f540: mov r10, qword ptr [rbp - 0x18]
    r10 = v3251;

    // 0x14193f548: sub r9, rdi
    r9 = v4603;

    // 0x14193f54e: add rsi, rdi
    rsi = v4625;

    // 0x14193f551: imul r9, rdx
    r9 = v4617;

    // 0x14193f56d: mov rcx, r8
    rcx = v4306;

    // 0x14193f570: mov r12, r8
    r12 = v4306;

    // 0x14193f5a0: imul r12, rax
    r12 = v4725;

    // 0x14193f5a7: imul r9, r11
    r9 = v4698;

    // 0x14193f5c5: sub r13, rcx
    r13 = v4779;

    // 0x14193f5cf: imul r13, rdx
    r13 = v4795;

    // 0x14193f5f4: mov rax, qword ptr [rbp - 0x90]
    rax = v3885;

    // 0x14193f611: sub rax, rcx
    rax = v4876;

    // 0x14193f628: add r12, rcx
    r12 = v4910;

    // 0x14193f62e: imul rdx, rdi
    rdx = v4902;

    // 0x14193f66f: mov rax, qword ptr [rbp - 0x38]
    rax = v2796;

    // 0x14193f673: mov rcx, rax
    rcx = v5006;

    // 0x14193f687: mov rdx, r10
    rdx = v5031;

    // 0x14193f695: mov r9, r8
    r9 = v5044;

    // 0x14193f6a7: add r9, rsi
    r9 = v5057;

    // 0x14193f6b9: mov rdx, r9
    rdx = v5072;

    // 0x14193f6cc: mov r13, rbx
    r13 = v5080;

    // 0x14193f6d5: add rbx, rbx
    rbx = v5112;

    // 0x14193f6d8: mov r9, rsi
    r9 = v5084;

    // 0x14193f6db: sub rsi, rbx
    rsi = v5084;

    // 0x14193f6f1: imul r11, qword ptr [rbp - 0x18]
    r11 = v4996;

    // 0x14193f704: mov r15, qword ptr [rbp - 0x38]
    r15 = v2796;

    // 0x14193f72d: mov r10, r12
    r10 = v5103;

    // 0x14193f747: mov r15, qword ptr [rbp - 0x88]
    r15 = v4382;

    // 0x14193f795: mov rax, r10
    rax = v5411;

    // 0x14193f7c6: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5457;

    // 0x14193f7d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2826;

    // 0x14193f7dc: xor rsi, rax
    rsi = v5487;

    // 0x14193f7e3: mov rcx, rsi
    rcx = v5498;

    // 0x14193f7ea: mov rdx, rsi
    rdx = v5498;

    // 0x14193f7f1: shr rdx, cl
    rdx = v5513;

    // 0x14193f7ff: mov r9, rdx
    r9 = v5538;

    // 0x14193f813: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3289;

    // 0x14193f81a: mov rsi, r12
    rsi = v5560;

    // 0x14193f81d: xor rsi, rdx
    rsi = t2;

    // 0x14193f820: imul rsi, rdx
    rsi = t3;

    // 0x14193f824: mov rcx, rsi
    rcx = v5571;

    // 0x14193f827: shr rcx, 0x3c
    rcx = t4;

    // 0x14193f82b: mov rax, rsi
    rax = v5571;

    // 0x14193f82e: shr rax, 0x20
    rax = t5;

    // 0x14193f832: shr rax, cl
    rax = t6;

    // 0x14193f835: xor rax, rsi
    rax = t7;

    // 0x14193f842: mov r8, r12
    r8 = v5560;

    // 0x14193f845: xor r8, rdi
    r8 = t8;

    // 0x14193f848: imul r8, rdi
    r8 = t9;

    // 0x14193f84c: mov rcx, r8
    rcx = v5618;

    // 0x14193f84f: shr rcx, 0x3c
    rcx = t10;

    // 0x14193f853: mov rsi, r8
    rsi = v5618;

    // 0x14193f856: shr rsi, 0x20
    rsi = t11;

    // 0x14193f85a: shr rsi, cl
    rsi = t12;

    // 0x14193f85d: imul rax, rdx
    rax = t13;

    // 0x14193f861: xor rsi, r8
    rsi = t14;

    // 0x14193f864: imul rsi, rdi
    rsi = t15;

    // 0x14193f868: xor rsi, rax
    rsi = t16;

    // 0x14193f875: mov rdi, r12
    rdi = v5560;

    // 0x14193f878: xor rdi, rdx
    rdi = t17;

    // 0x14193f87b: imul rdi, rdx
    rdi = t18;

    // 0x14193f87f: mov rcx, rdi
    rcx = v5680;

    // 0x14193f882: shr rcx, 0x3c
    rcx = t19;

    // 0x14193f886: mov r8, rdi
    r8 = v5680;

    // 0x14193f889: shr r8, 0x20
    r8 = t20;

    // 0x14193f88d: shr r8, cl
    r8 = t21;

    // 0x14193f89a: xor rcx, rsi
    rcx = t22;

    // 0x14193f89d: xor r8, rdi
    r8 = t23;

    // 0x14193f8a0: imul r8, rdx
    r8 = t24;

    // 0x14193f8a4: xor r8, rax
    r8 = t25;

    // 0x14193f8b1: xor rdx, r8
    rdx = t26;

    // 0x14193f8b4: or rdx, rcx
    rdx = t27;

    // 0x14193f8c1: mov rdi, r12
    rdi = v5560;

    // 0x14193f8c4: xor rdi, rsi
    rdi = t28;

    // 0x14193f8c7: imul rdi, rsi
    rdi = t29;

    // 0x14193f8cb: mov rcx, rdi
    rcx = v5763;

    // 0x14193f8ce: shr rcx, 0x3c
    rcx = t30;

    // 0x14193f8d2: mov r8, rdi
    r8 = v5763;

    // 0x14193f8d5: shr r8, 0x20
    r8 = t31;

    // 0x14193f8d9: shr r8, cl
    r8 = t32;

    // 0x14193f8dc: xor r8, rdi
    r8 = t33;

    // 0x14193f8df: imul r8, rsi
    r8 = t34;

    // 0x14193f8e3: xor r8, rax
    r8 = t35;

    // 0x14193f8f0: xor rax, r8
    rax = t36;

    // 0x14193f902: or rax, rdx
    rax = t37;

    // 0x14193f90f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4656;

    // 0x14193f917: setne cl
    rcx = t38;

    // 0x14193f91a: mov rdi, rcx
    rdi = v5849;

    // 0x14193f927: mov rdx, rsi
    rdx = v5847;

    // 0x14193f92a: mov r8, rsi
    r8 = v5847;

    // 0x14193f92d: xor rdx, rax
    rdx = v5853;

    // 0x14193f934: mov rcx, rdx
    rcx = v5866;

    // 0x14193f93b: mov rsi, rdx
    rsi = v5866;

    // 0x14193f945: and edi, dword ptr [rbp - 0x28]
    rdi = t39;

    // 0x14193f948: mov r9, rdi
    r9 = v5896;

    // 0x14193f960: mov rdi, r8
    rdi = v5857;

    // 0x14193f963: xor rdi, rdx
    rdi = v5927;

    // 0x14193f96a: mov rcx, rdi
    rcx = v5938;

    // 0x14193f971: mov rax, rdi
    rax = v5938;

    // 0x14193f982: imul rbx, r9
    rbx = t40;

    // 0x14193f9a9: mov rdi, r8
    rdi = v5857;

    // 0x14193f9b0: xor rdi, rsi
    rdi = v6018;

    // 0x14193f9b7: mov rcx, rdi
    rcx = v6040;

    // 0x14193f9be: mov r9, rdi
    r9 = v6040;

    // 0x14193f9e9: mov r9, r8
    r9 = v5857;

    // 0x14193f9ec: xor r9, rdi
    r9 = v6096;

    // 0x14193f9f3: mov rcx, r9
    rcx = v6107;

    // 0x14193f9fa: mov r11, r9
    r11 = v6107;

    // 0x14193fa2d: mov rax, qword ptr [rbp - 0x18]
    rax = v3251;

    // 0x14193fa33: mov rdi, rcx
    rdi = v6199;

    // 0x14193fa3a: mov r8, qword ptr [rbp - 0x58]
    r8 = v4314;

    // 0x14193fa4f: mov r10, qword ptr [rbp - 0x38]
    r10 = v2796;

    // 0x14193fa53: mov rdx, r10
    rdx = v6241;

    // 0x14193fa56: xor rdx, rax
    rdx = v6239;

    // 0x14193fa5d: mov rcx, rdx
    rcx = v6252;

    // 0x14193fa64: mov rsi, rdx
    rsi = v6252;

    // 0x14193fa87: sub rax, rbx
    rax = t41;

    // 0x14193fa8a: imul rax, rdi
    rax = v6312;

    // 0x14193fa92: lea r12, [rbx + rax]
    r12 = t42;

    // 0x14193fa96: mov rdx, rsi
    rdx = v6292;

    // 0x14193fa99: sub rdx, r12
    rdx = t43;

    // 0x14193faa6: mov rdi, r10
    rdi = v6241;

    // 0x14193faa9: xor rdi, rsi
    rdi = v6347;

    // 0x14193fab0: mov rcx, rdi
    rcx = v6358;

    // 0x14193fab7: mov rax, rdi
    rax = v6358;

    // 0x14193facb: add r11, rdx
    r11 = t44;

    // 0x14193fadf: mov rdi, r10
    rdi = v6241;

    // 0x14193fae2: xor rdi, rsi
    rdi = v6408;

    // 0x14193fae9: mov rcx, rdi
    rcx = v6419;

    // 0x14193faf0: mov rdx, rdi
    rdx = v6419;

    // 0x14193fb0e: mov rdi, r10
    rdi = v6241;

    // 0x14193fb11: xor rdi, rsi
    rdi = v6466;

    // 0x14193fb18: mov rcx, rdi
    rcx = v6477;

    // 0x14193fb1f: mov r9, rdi
    r9 = v6477;

    // 0x14193fb4d: imul r11, r8
    r11 = v6389;

    // 0x14193fb58: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4186;

    // 0x14193fb5f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4333;

    // 0x14193fb6a: add r12, r11
    r12 = t45;

    // 0x14193fb77: sub r14, r12
    r14 = t46;

    // 0x14193fb7a: imul r14, rsi
    r14 = v6589;

    // 0x14193fb8e: mov r8, r10
    r8 = v6241;

    // 0x14193fb91: mov rdi, r10
    rdi = v6241;

    // 0x14193fb94: xor rdi, rsi
    rdi = v6610;

    // 0x14193fb9b: mov rcx, rdi
    rcx = v6623;

    // 0x14193fba2: mov r15, rdi
    r15 = v6623;

    // 0x14193fbb6: mov r10, qword ptr [rbp - 0x20]
    r10 = v4938;

    // 0x14193fbc5: mov rsi, r9
    rsi = v6559;

    // 0x14193fbe9: mov r10, rdx
    r10 = v6710;

    // 0x14193fbfa: mov rsi, r8
    rsi = v6612;

    // 0x14193fbfd: xor rsi, rdx
    rsi = v6730;

    // 0x14193fc04: mov rcx, rsi
    rcx = v6741;

    // 0x14193fc0b: mov rdi, rsi
    rdi = v6741;

    // 0x14193fc1f: sub rdi, r12
    rdi = t47;

    // 0x14193fc22: sub rdi, r14
    rdi = t48;

    // 0x14193fc2f: add r11, rdi
    r11 = t49;

    // 0x14193fc36: lea rax, [r14 + r11]
    rax = v6597;

    // 0x14193fc3e: add rax, r12
    rax = t50;

    // 0x14193fc4b: sub r10, rax
    r10 = t51;

    // 0x14193fc58: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3289;

    // 0x14193fc5f: mov rax, r9
    rax = v6851;

    // 0x14193fc62: xor rax, r13
    rax = t52;

    // 0x14193fc65: imul rax, r13
    rax = t53;

    // 0x14193fc69: mov rcx, rax
    rcx = v6862;

    // 0x14193fc6c: shr rcx, 0x3c
    rcx = t54;

    // 0x14193fc70: mov rsi, rax
    rsi = v6862;

    // 0x14193fc73: shr rsi, 0x20
    rsi = t55;

    // 0x14193fc77: shr rsi, cl
    rsi = t56;

    // 0x14193fc7a: xor rsi, rax
    rsi = t57;

    // 0x14193fc87: mov rdx, r9
    rdx = v6851;

    // 0x14193fc8a: xor rdx, rdi
    rdx = t58;

    // 0x14193fc8d: imul rdx, rdi
    rdx = t59;

    // 0x14193fc91: mov rcx, rdx
    rcx = v6909;

    // 0x14193fc94: shr rcx, 0x3c
    rcx = t60;

    // 0x14193fc98: mov rax, rdx
    rax = v6909;

    // 0x14193fc9b: shr rax, 0x20
    rax = t61;

    // 0x14193fc9f: shr rax, cl
    rax = t62;

    // 0x14193fca2: imul rsi, r13
    rsi = t63;

    // 0x14193fca6: xor rax, rdx
    rax = t64;

    // 0x14193fca9: imul rax, rdi
    rax = t65;

    // 0x14193fcad: xor rax, rsi
    rax = t66;

    // 0x14193fcba: mov r13, r9
    r13 = v6851;

    // 0x14193fcbd: xor r13, rdx
    r13 = t67;

    // 0x14193fcc0: imul r13, rdx
    r13 = t68;

    // 0x14193fcc4: mov rcx, r13
    rcx = v6971;

    // 0x14193fcc7: shr rcx, 0x3c
    rcx = t69;

    // 0x14193fccb: mov rdi, r13
    rdi = v6971;

    // 0x14193fcce: shr rdi, 0x20
    rdi = t70;

    // 0x14193fcd2: shr rdi, cl
    rdi = t71;

    // 0x14193fcdf: xor rcx, rax
    rcx = t72;

    // 0x14193fce2: xor rdi, r13
    rdi = t73;

    // 0x14193fce5: imul rdi, rdx
    rdi = t74;

    // 0x14193fce9: xor rdi, rsi
    rdi = t75;

    // 0x14193fcf6: xor r13, rdi
    r13 = t76;

    // 0x14193fcf9: or r13, rcx
    r13 = t77;

    // 0x14193fd06: mov rdx, r9
    rdx = v6851;

    // 0x14193fd09: xor rdx, rax
    rdx = t78;

    // 0x14193fd0c: imul rdx, rax
    rdx = t79;

    // 0x14193fd10: mov rcx, rdx
    rcx = v7054;

    // 0x14193fd13: shr rcx, 0x3c
    rcx = t80;

    // 0x14193fd17: mov rdi, rdx
    rdi = v7054;

    // 0x14193fd1a: shr rdi, 0x20
    rdi = t81;

    // 0x14193fd1e: shr rdi, cl
    rdi = t82;

    // 0x14193fd21: xor rdi, rdx
    rdi = t83;

    // 0x14193fd24: imul rdi, rax
    rdi = t84;

    // 0x14193fd28: xor rdi, rsi
    rdi = t85;

    // 0x14193fd35: xor rax, rdi
    rax = t86;

    // 0x14193fd38: mov r8, qword ptr [rbp - 0x10]
    r8 = v4841;

    // 0x14193fd3f: mov r15, qword ptr [rbp - 0x98]
    r15 = v4186;

    // 0x14193fd50: imul r10, rcx
    r10 = v6841;

    // 0x14193fd56: or rax, r13
    rax = t87;

    // 0x14193fd59: sete cl
    rcx = t88;

    // 0x14193fd5c: mov r13, rcx
    r13 = v7154;

    // 0x14193fd69: xor r9, rax
    r9 = t89;

    // 0x14193fd6c: imul r9, rax
    r9 = t90;

    // 0x14193fd70: mov rcx, r9
    rcx = v7167;

    // 0x14193fd73: shr rcx, 0x3c
    rcx = t91;

    // 0x14193fd77: mov rdi, r9
    rdi = v7167;

    // 0x14193fd7a: shr rdi, 0x20
    rdi = t92;

    // 0x14193fd7e: shr rdi, cl
    rdi = t93;

    // 0x14193fd81: and r13d, r8d
    r13 = t94;

    // 0x14193fd84: xor rdi, r9
    rdi = t95;

    // 0x14193fd87: imul rdi, rax
    rdi = t96;

    // 0x14193fd8b: xor rdi, rsi
    rdi = t97;

    // 0x14193fd8e: sub rdi, r12
    rdi = t98;

    // 0x14193fd91: sub rdi, r14
    rdi = t99;

    // 0x14193fd94: sub rdi, r11
    rdi = v7230;

    // 0x14193fd97: sub rdi, r10
    rdi = t100;

    // 0x14193fda4: add rax, rdi
    rax = t101;

    // 0x14193fda7: add rbx, qword ptr [rbp - 0xd8]
    rbx = t102;

    // 0x14193fdae: add rbx, qword ptr [rbp - 0x60]
    rbx = t103;

    // 0x14193fdb2: add rbx, qword ptr [rbp - 0xe0]
    rbx = t104;

    // 0x14193fdb9: add rbx, qword ptr [rbp - 0x20]
    rbx = t105;

    // 0x14193fdbd: add rbx, r10
    rbx = t106;

    // 0x14193fdca: add rcx, rbx
    rcx = t107;

    // 0x14193fdcd: imul rax, r13
    rax = t108;

    // 0x14193fdd1: mov r9, r13
    r9 = v7197;

    // 0x14193fdd8: add rcx, rax
    rcx = t109;

    // 0x14193fddf: mov rsi, r15
    rsi = v7114;

    // 0x14193fdea: mov r11, qword ptr [rbp - 0x70]
    r11 = v5278;

    // 0x14193fdee: mov rax, r11
    rax = v7369;

    // 0x14193fdf4: mov r8, qword ptr [rbp - 8]
    r8 = v5896;

    // 0x14193fdf8: mov r15, r8
    r15 = v7380;

    // 0x14193fdfb: mov rdx, qword ptr [rbp - 0x50]
    rdx = t110;

    // 0x14193fdff: imul r15, rdx
    r15 = t111;

    // 0x14193fe03: mov r10, qword ptr [rbp - 0x100]
    r10 = v3795;

    // 0x14193fe0d: sub rax, r15
    rax = t112;

    // 0x14193fe10: mov r14, qword ptr [rbp - 0x48]
    r14 = v6199;

    // 0x14193fe14: imul rax, r14
    rax = v7400;

    // 0x14193fe18: sub rdx, r15
    rdx = t113;

    // 0x14193fe1b: sub rdx, rax
    rdx = t114;

    // 0x14193fe1e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3328;

    // 0x14193fe25: add rcx, r10
    rcx = t115;

    // 0x14193fe28: sub rcx, r15
    rcx = t116;

    // 0x14193fe2b: sub rcx, rax
    rcx = t117;

    // 0x14193fe2e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3805;

    // 0x14193fe35: add r15, rdi
    r15 = t118;

    // 0x14193fe38: add r15, rax
    r15 = t119;

    // 0x14193fe3b: mov rax, qword ptr [rbp - 0x58]
    rax = v6221;

    // 0x14193fe43: mov r12, rax
    r12 = v7476;

    // 0x14193fe46: mov r13, rax
    r13 = v7476;

    // 0x14193fe4d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6710;

    // 0x14193fe51: or r12, rbx
    r12 = v7483;

    // 0x14193fe58: mov rax, rdx
    rax = v7422;

    // 0x14193fe5b: imul rax, r12
    rax = v7518;

    // 0x14193fe5f: sub rcx, rax
    rcx = t120;

    // 0x14193fe62: add r15, rax
    r15 = t121;

    // 0x14193fe65: or r9, qword ptr [rbp - 0x28]
    r9 = t122;

    // 0x14193fe69: imul rcx, r9
    rcx = t123;

    // 0x14193fe71: add r15, rcx
    r15 = t124;

    // 0x14193fe8e: and rcx, qword ptr [rbp - 0x110]
    rcx = t125;

    // 0x14193fe95: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3276;

    // 0x14193fe9c: sub rdx, rcx
    rdx = t126;

    // 0x14193fe9f: mov rax, r8
    rax = v7380;

    // 0x14193fea2: mov r12, r8
    r12 = v7380;

    // 0x14193fea5: imul rax, rdx
    rax = t127;

    // 0x14193fea9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4467;

    // 0x14193feb0: sub rsi, rcx
    rsi = t128;

    // 0x14193feb3: add rcx, rax
    rcx = t129;

    // 0x14193feb6: sub rsi, rax
    rsi = t130;

    // 0x14193feb9: sub rdx, rax
    rdx = t131;

    // 0x14193febc: mov r8, r14
    r8 = v7408;

    // 0x14193febf: imul rsi, r14
    rsi = v7632;

    // 0x14193fec3: add rcx, rsi
    rcx = t132;

    // 0x14193fec6: mov rax, rdx
    rax = v7640;

    // 0x14193fec9: sub rax, rsi
    rax = t133;

    // 0x14193fecc: mov r14, r13
    r14 = v7485;

    // 0x14193fecf: or r14, r9
    r14 = t134;

    // 0x14193fed2: or r14, rbx
    r14 = v7674;

    // 0x14193fed5: imul rax, r14
    rax = t135;

    // 0x14193fed9: add rax, rcx
    rax = t136;

    // 0x14193fee3: mov r9, r12
    r9 = v7608;

    // 0x14193fee6: mov rsi, r12
    rsi = v7608;

    // 0x14193fee9: mov rax, qword ptr [rbp - 0x108]
    rax = v4134;

    // 0x14193fef0: imul rsi, rax
    rsi = t137;

    // 0x14193fef4: mov rcx, r10
    rcx = v7390;

    // 0x14193fefa: sub rcx, rsi
    rcx = t138;

    // 0x14193fefd: sub rax, rsi
    rax = t139;

    // 0x14193ff00: add rsi, rdi
    rsi = t140;

    // 0x14193ff03: imul rcx, r8
    rcx = v7731;

    // 0x14193ff07: sub rax, rcx
    rax = t141;

    // 0x14193ff0a: add rsi, rcx
    rsi = t142;

    // 0x14193ff0d: imul rax, r14
    rax = t143;

    // 0x14193ff11: add rsi, rax
    rsi = t144;

    // 0x14193ff14: mov rax, qword ptr [rbp - 0xa0]
    rax = v3289;

    // 0x14193ff1b: mov r12, qword ptr [rbp - 0x30]
    r12 = v5857;

    // 0x14193ff1f: sub rax, r12
    rax = v7787;

    // 0x14193ff22: mov r13, r8
    r13 = v7648;

    // 0x14193ff25: or r13, r9
    r13 = t145;

    // 0x14193ff28: mov rdi, r13
    rdi = v7801;

    // 0x14193ff2b: or rdi, r14
    rdi = t146;

    // 0x14193ff2e: imul rdi, rax
    rdi = t147;

    // 0x14193ff58: add rdi, r12
    rdi = v7817;

    // 0x14193ff5b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3315;

    // 0x14193ff62: sub rcx, r12
    rcx = v7876;

    // 0x14193ff6c: mov r8, rcx
    r8 = v7878;

    // 0x14193ff6f: imul r8, r9
    r8 = t148;

    // 0x14193ff87: mov rbx, r10
    rbx = v7939;

    // 0x14193ff8e: or rdx, rbx
    rdx = v7861;

    // 0x14193ffa4: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2792;

    // 0x14193ffab: mov r10, qword ptr [rbp - 0x10]
    r10 = v7331;

    // 0x14193ffb8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7692;

    // 0x14193ffd7: sete sil
    rsi = t149;

    // 0x14193fff6: mov r9, qword ptr [rbp - 0x30]
    r9 = v5857;

    // 0x14193fffa: lea rdx, [r8 + r9]
    rdx = v7899;

    // 0x14193fffe: sub rax, rdx
    rax = t150;

    // 0x141940001: add rax, rcx
    rax = v8114;

    // 0x141940004: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7878;

    // 0x14194000b: sub rcx, r8
    rcx = t151;

    // 0x14194000e: mov r10, qword ptr [rbp - 0x48]
    r10 = v6199;

    // 0x141940012: imul rax, r10
    rax = v8122;

    // 0x141940016: add rdx, rax
    rdx = t152;

    // 0x141940019: sub rcx, rax
    rcx = t153;

    // 0x14194001c: imul rcx, r14
    rcx = t154;

    // 0x141940020: add rcx, rdx
    rcx = t155;

    // 0x14194002b: or r13, qword ptr [rbp - 0x20]
    r13 = t156;

    // 0x14194002f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2796;

    // 0x141940033: mov rax, rdx
    rax = v8192;

    // 0x141940036: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3496;

    // 0x14194003d: sub rax, rcx
    rax = t157;

    // 0x141940040: imul r13, rax
    r13 = t158;

    // 0x141940044: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5411;

    // 0x14194004b: sub rsi, rcx
    rsi = t159;

    // 0x14194004e: sub rsi, r13
    rsi = t160;

    // 0x141940051: imul rsi, qword ptr [rbp - 0x60]
    rsi = t161;

    // 0x141940056: add rsi, r13
    rsi = t162;

    // 0x141940059: add rsi, rcx
    rsi = t163;

    // 0x141940064: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3328;

    // 0x14194006b: sub rcx, rdx
    rcx = v8259;

    // 0x14194007b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6005;

    // 0x141940081: mov rax, qword ptr [rbp - 0xc8]
    rax = v3173;

    // 0x141940088: or rax, r14
    rax = v7681;

    // 0x14194008b: or rax, rsi
    rax = v8297;

    // 0x14194008e: imul rax, rcx
    rax = t164;

    // 0x141940092: add rax, rdx
    rax = v8311;

    // 0x1419400c2: mov r8, qword ptr [rbp - 0x128]
    r8 = v3356;

    // 0x1419400c9: sub r8, rsi
    r8 = t165;

    // 0x1419400d6: mov rax, qword ptr [rbp - 8]
    rax = v5896;

    // 0x1419400da: imul rdx, rax
    rdx = t166;

    // 0x1419400e8: imul rdi, rax
    rdi = t167;

    // 0x1419400ec: imul rax, r8
    rax = t168;

    // 0x1419400f3: lea rcx, [rax + rsi]
    rcx = t169;

    // 0x1419400f7: sub r9, rax
    r9 = t170;

    // 0x1419400fa: sub r8, rax
    r8 = t171;

    // 0x1419400fd: imul r9, r10
    r9 = v8398;

    // 0x141940101: add rcx, r9
    rcx = t172;

    // 0x141940104: mov rax, r8
    rax = v8406;

    // 0x141940107: sub rax, r9
    rax = t173;

    // 0x14194010a: imul rax, r14
    rax = t174;

    // 0x14194010e: add rax, rcx
    rax = t175;

    // 0x141940119: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5538;

    // 0x141940120: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6292;

    // 0x141940134: imul rax, qword ptr [rbp - 0x58]
    rax = v8473;

    // 0x141940162: add rsi, rcx
    rsi = v8517;

    // 0x141940177: add rax, rdi
    rax = t176;

    // 0x14194017a: imul rax, r10
    rax = v8546;

    // 0x14194017e: sub rdi, rax
    rdi = t177;

    // 0x14194018b: add rcx, rdi
    rcx = t178;

    // 0x14194018e: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8568;

    // 0x141940193: sub rdi, rcx
    rdi = t179;

    // 0x1419401a0: add rsi, rdi
    rsi = t180;

    // 0x1419401a8: sub rdi, rsi
    rdi = v8580;

    // 0x1419401b5: add r8, rdi
    r8 = t181;

    // 0x1419401b8: imul r8, qword ptr [rbp - 0x28]
    r8 = v8612;

    // 0x1419401bd: sub rdi, r8
    rdi = t182;

    // 0x1419401ca: add r9, rdi
    r9 = t183;

    // 0x1419401cd: imul r9, qword ptr [rbp - 0x68]
    r9 = t184;

    // 0x1419401d2: add rdx, qword ptr [rbp - 0xd0]
    rdx = t185;

    // 0x1419401d9: add rdx, rax
    rdx = t186;

    // 0x1419401dc: add rdx, rcx
    rdx = t187;

    // 0x1419401df: add rdx, rsi
    rdx = v8662;

    // 0x1419401e2: add rdx, r8
    rdx = t188;

    // 0x1419401e5: add rdx, r9
    rdx = t189;

    // 0x1419401f2: add rax, rdx
    rax = t190;

    // 0x1419401f5: add rax, qword ptr [rbp - 0x10]
    rax = t191;

    // 0x141940200: pop rbp
    rbp = v2057;

    // 0x140457412: mov rsp, r12
    rsp = v7997;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7562;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8023;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7779;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7868;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8166;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8240;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8315;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8440;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140457422: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x140429eca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141725b8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141725b9e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14193ef2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14193ef49: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x14193eff4: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x14193f01d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2933;

    // 0x14193f070: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193f095: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x6ac6e18469f774b1;

    // 0x14193f09c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3173;

    // 0x14193f0af: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x6ac6e18469f774b2;

    // 0x14193f0d8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x1e;
    *(uint8_t*)0x7fff001fed5e = 0x4a;
    *(uint8_t*)0x7fff001fed5d = 0x16;
    *(uint8_t*)0x7fff001fed5c = 0x69;
    *(uint8_t*)0x7fff001fed5b = 0xe6;
    *(uint8_t*)0x7fff001fed5a = 0x4e;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v3261;

    // 0x14193f0eb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t276;
    *(uint8_t*)0x7fff001fed8e = t277;
    *(uint8_t*)0x7fff001fed8d = t278;
    *(uint8_t*)0x7fff001fed8c = t279;
    *(uint8_t*)0x7fff001fed8b = t280;
    *(uint8_t*)0x7fff001fed8a = t281;
    *(uint8_t*)0x7fff001fed89 = t282;
    *(uint64_t*)0x7fff001fed88 = v3276;

    // 0x14193f0f9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t283;
    *(uint8_t*)0x7fff001fed96 = t284;
    *(uint8_t*)0x7fff001fed95 = t285;
    *(uint8_t*)0x7fff001fed94 = t286;
    *(uint8_t*)0x7fff001fed93 = t287;
    *(uint8_t*)0x7fff001fed92 = t288;
    *(uint8_t*)0x7fff001fed91 = t289;
    *(uint64_t*)0x7fff001fed90 = v3289;

    // 0x14193f107: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3302;

    // 0x14193f115: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t290;
    *(uint8_t*)0x7fff001fed86 = t291;
    *(uint8_t*)0x7fff001fed85 = t292;
    *(uint8_t*)0x7fff001fed84 = t293;
    *(uint8_t*)0x7fff001fed83 = t294;
    *(uint8_t*)0x7fff001fed82 = t295;
    *(uint8_t*)0x7fff001fed81 = t296;
    *(uint64_t*)0x7fff001fed80 = v3315;

    // 0x14193f123: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t297;
    *(uint8_t*)0x7fff001fed76 = t298;
    *(uint8_t*)0x7fff001fed75 = t299;
    *(uint8_t*)0x7fff001fed74 = t300;
    *(uint8_t*)0x7fff001fed73 = t301;
    *(uint8_t*)0x7fff001fed72 = t302;
    *(uint8_t*)0x7fff001fed71 = t303;
    *(uint64_t*)0x7fff001fed70 = v3328;

    // 0x14193f131: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t304;
    *(uint8_t*)0x7fff001fed26 = t305;
    *(uint8_t*)0x7fff001fed25 = t306;
    *(uint8_t*)0x7fff001fed24 = t307;
    *(uint8_t*)0x7fff001fed23 = t308;
    *(uint8_t*)0x7fff001fed22 = t309;
    *(uint8_t*)0x7fff001fed21 = t310;
    *(uint64_t*)0x7fff001fed20 = v3341;

    // 0x14193f146: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t311;
    *(uint8_t*)0x7fff001fed0e = t312;
    *(uint8_t*)0x7fff001fed0d = t313;
    *(uint8_t*)0x7fff001fed0c = t314;
    *(uint8_t*)0x7fff001fed0b = t315;
    *(uint8_t*)0x7fff001fed0a = t316;
    *(uint8_t*)0x7fff001fed09 = t317;
    *(uint64_t*)0x7fff001fed08 = v3356;

    // 0x14193f14d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x14193f158: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t318;
    *(uint8_t*)0x7fff001fede6 = t319;
    *(uint8_t*)0x7fff001fede5 = t320;
    *(uint8_t*)0x7fff001fede4 = t321;
    *(uint8_t*)0x7fff001fede3 = t322;
    *(uint8_t*)0x7fff001fede2 = t323;
    *(uint8_t*)0x7fff001fede1 = t324;
    *(uint64_t*)0x7fff001fede0 = v3380;

    // 0x14193f16a: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t325;
    *(uint8_t*)0x7fff001fece6 = t326;
    *(uint8_t*)0x7fff001fece5 = t327;
    *(uint8_t*)0x7fff001fece4 = t328;
    *(uint8_t*)0x7fff001fece3 = t329;
    *(uint8_t*)0x7fff001fece2 = t330;
    *(uint8_t*)0x7fff001fece1 = t331;
    *(uint64_t*)0x7fff001fece0 = v3354;

    // 0x14193f1b2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t332;
    *(uint8_t*)0x7fff001fed1e = t333;
    *(uint8_t*)0x7fff001fed1d = t334;
    *(uint8_t*)0x7fff001fed1c = t335;
    *(uint8_t*)0x7fff001fed1b = t336;
    *(uint8_t*)0x7fff001fed1a = t337;
    *(uint8_t*)0x7fff001fed19 = t338;
    *(uint64_t*)0x7fff001fed18 = v3496;

    // 0x14193f1c3: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fece7 = t332;
    *(uint8_t*)0x7fff001fece6 = t333;
    *(uint8_t*)0x7fff001fece5 = t334;
    *(uint8_t*)0x7fff001fece4 = t335;
    *(uint8_t*)0x7fff001fece3 = t336;
    *(uint8_t*)0x7fff001fece2 = t337;
    *(uint8_t*)0x7fff001fece1 = t338;
    *(uint64_t*)0x7fff001fece0 = v3496;

    // 0x14193f219: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x7c;
    *(uint8_t*)0x7fff001fed16 = 0x23;
    *(uint8_t*)0x7fff001fed15 = 0xd;
    *(uint8_t*)0x7fff001fed14 = 0xd5;
    *(uint8_t*)0x7fff001fed13 = 0xf4;
    *(uint8_t*)0x7fff001fed12 = 0x24;
    *(uint8_t*)0x7fff001fed11 = 0x59;
    *(uint64_t*)0x7fff001fed10 = v3615;

    // 0x14193f236: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fece0 = v3651;

    // 0x14193f258: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x14193f260: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3154;

    // 0x14193f26a: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x14193f278: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3251;

    // 0x14193f2a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x74;
    *(uint8_t*)0x7fff001fed7e = 0x20;
    *(uint8_t*)0x7fff001fed7d = 0xf1;
    *(uint8_t*)0x7fff001fed7c = 0xd3;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x5b;
    *(uint64_t*)0x7fff001fed78 = v3805;

    // 0x14193f2e2: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3885;

    // 0x14193f38a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4015;

    // 0x14193f39b: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x8b;
    *(uint8_t*)0x7fff001fed36 = 0xdf;
    *(uint8_t*)0x7fff001fed35 = 0xe;
    *(uint8_t*)0x7fff001fed34 = 0x2c;
    *(uint8_t*)0x7fff001fed33 = 0x43;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xa4;
    *(uint64_t*)0x7fff001fed30 = v3795;

    // 0x14193f3a2: add qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t339;
    *(uint8_t*)0x7fff001fede6 = t340;
    *(uint8_t*)0x7fff001fede5 = t341;
    *(uint8_t*)0x7fff001fede4 = t342;
    *(uint8_t*)0x7fff001fede3 = t343;
    *(uint8_t*)0x7fff001fede2 = t344;
    *(uint8_t*)0x7fff001fede1 = t345;
    *(uint64_t*)0x7fff001fede0 = t110;

    // 0x14193f3a9: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x8b;
    *(uint8_t*)0x7fff001fed2e = 0xdf;
    *(uint8_t*)0x7fff001fed2d = 0x6e;
    *(uint8_t*)0x7fff001fed2c = 0x2c;
    *(uint8_t*)0x7fff001fed2b = 0x43;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xa8;
    *(uint64_t*)0x7fff001fed28 = v4134;

    // 0x14193f3bf: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0xbbffec7a;

    // 0x14193f41a: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fece0 = v4254;

    // 0x14193f432: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193f45b: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x2f0c70f007b3529a;

    // 0x14193f482: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4382;

    // 0x14193f4ab: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4422;

    // 0x14193f4cc: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5b;
    *(uint8_t*)0x7fff001fed46 = 0x6d;
    *(uint8_t*)0x7fff001fed45 = 0xd4;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0xfa;
    *(uint8_t*)0x7fff001fed42 = 0x8d;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v4467;

    // 0x14193f4fa: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4314;

    // 0x14193f555: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4333;

    // 0x14193f55c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4656;

    // 0x14193f5df: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1e2588fd73356746;

    // 0x14193f5e6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4841;

    // 0x14193f5fe: mov dword ptr [rdx + rax], esi
    *(uint32_t*)0x7fff001fece0 = 0xbbffec7a;

    // 0x14193f635: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x14193f643: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xed;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0xc1;
    *(uint8_t*)0x7fff001fed9c = 0xe;
    *(uint8_t*)0x7fff001fed9b = 0x3;
    *(uint8_t*)0x7fff001fed9a = 0x3c;
    *(uint8_t*)0x7fff001fed99 = 0x6a;
    *(uint64_t*)0x7fff001fed98 = v4186;

    // 0x14193f6a3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5057;

    // 0x14193f6f8: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193f736: cmp qword ptr [rbp - 8], rdx
    *(bytes<0>*)<sym> = v5057;

    // 0x14193f752: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x74;
    *(uint8_t*)0x7fff001fedc6 = 0x20;
    *(uint8_t*)0x7fff001fedc5 = 0xf1;
    *(uint8_t*)0x7fff001fedc4 = 0xd3;
    *(uint8_t*)0x7fff001fedc3 = 0xbb;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xec;
    *(uint64_t*)0x7fff001fedc0 = v5278;

    // 0x14193f756: cmp r12, rdx
    *(bytes<0>*)<sym> = v5103;

    // 0x14193f760: movups xmmword ptr [r14 + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14193f77e: cmp r9, r13
    *(bytes<0>*)<sym> = v5146;

    // 0x14193f798: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xe1;
    *(uint8_t*)0x7fff001feda6 = 0x9d;
    *(uint8_t*)0x7fff001feda5 = 0x4d;
    *(uint8_t*)0x7fff001feda4 = 0x24;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0x3f;
    *(uint8_t*)0x7fff001feda1 = 0xcc;
    *(uint64_t*)0x7fff001feda0 = v5411;

    // 0x14193f802: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xe6;
    *(uint8_t*)0x7fff001fedae = 0x5f;
    *(uint8_t*)0x7fff001fedad = 0x13;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x9f;
    *(uint8_t*)0x7fff001fedaa = 0xaf;
    *(uint8_t*)0x7fff001feda9 = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v5538;

    // 0x14193f945: and edi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t346;

    // 0x14193f94b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t347;
    *(uint8_t*)0x7fff001fee2e = t348;
    *(uint8_t*)0x7fff001fee2d = t349;
    *(uint8_t*)0x7fff001fee2c = t350;
    *(uint8_t*)0x7fff001fee2b = t351;
    *(uint8_t*)0x7fff001fee2a = t352;
    *(uint8_t*)0x7fff001fee29 = t353;
    *(uint64_t*)0x7fff001fee28 = v5896;

    // 0x14193f99b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6005;

    // 0x14193f9ac: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5857;

    // 0x14193fa1e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xfa;
    *(uint8_t*)0x7fff001fed4c = 0xbd;
    *(uint8_t*)0x7fff001fed4b = 0xef;
    *(uint8_t*)0x7fff001fed4a = 0xdb;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v6163;

    // 0x14193fa36: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6199;

    // 0x14193fa41: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6221;

    // 0x14193fa79: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x96;
    *(uint8_t*)0x7fff001fedbe = 0x4c;
    *(uint8_t*)0x7fff001fedbd = 0xbd;
    *(uint8_t*)0x7fff001fedbc = 0xd;
    *(uint8_t*)0x7fff001fedbb = 0x54;
    *(uint8_t*)0x7fff001fedba = 0xcd;
    *(uint8_t*)0x7fff001fedb9 = 0x36;
    *(uint64_t*)0x7fff001fedb8 = v6292;

    // 0x14193fa8e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t354;
    *(uint8_t*)0x7fff001fedd6 = t355;
    *(uint8_t*)0x7fff001fedd5 = t356;
    *(uint8_t*)0x7fff001fedd4 = t357;
    *(uint8_t*)0x7fff001fedd3 = t358;
    *(uint8_t*)0x7fff001fedd2 = t359;
    *(uint8_t*)0x7fff001fedd1 = t360;
    *(uint64_t*)0x7fff001fedd0 = v6320;

    // 0x14193fb51: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t361;
    *(uint8_t*)0x7fff001fed56 = t362;
    *(uint8_t*)0x7fff001fed55 = t363;
    *(uint8_t*)0x7fff001fed54 = t364;
    *(uint8_t*)0x7fff001fed53 = t365;
    *(uint8_t*)0x7fff001fed52 = t366;
    *(uint8_t*)0x7fff001fed51 = t367;
    *(uint64_t*)0x7fff001fed50 = v6542;

    // 0x14193fb66: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6561;

    // 0x14193fbba: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5479;

    // 0x14193fbd8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6022a284f59a0619;

    // 0x14193fbec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6710;

    // 0x14193fc3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t368;
    *(uint8_t*)0x7fff001fee16 = t369;
    *(uint8_t*)0x7fff001fee15 = t370;
    *(uint8_t*)0x7fff001fee14 = t371;
    *(uint8_t*)0x7fff001fee13 = t372;
    *(uint8_t*)0x7fff001fee12 = t373;
    *(uint8_t*)0x7fff001fee11 = t374;
    *(uint64_t*)0x7fff001fee10 = v6818;

    // 0x14193fd4c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7123;

    // 0x14193fd81: and r13d, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x14193fdd4: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v7197;

    // 0x14193fddb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v7331;

    // 0x14193fe49: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7476;

    // 0x14193fe54: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7500;

    // 0x14193fe6d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v7540;

    // 0x14193fedc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t397;
    *(uint8_t*)0x7fff001fed8e = t398;
    *(uint8_t*)0x7fff001fed8d = t399;
    *(uint8_t*)0x7fff001fed8c = t400;
    *(uint8_t*)0x7fff001fed8b = t401;
    *(uint8_t*)0x7fff001fed8a = t402;
    *(uint8_t*)0x7fff001fed89 = t403;
    *(uint64_t*)0x7fff001fed88 = v7692;

    // 0x14193ff65: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t404;
    *(uint8_t*)0x7fff001fed86 = t405;
    *(uint8_t*)0x7fff001fed85 = t406;
    *(uint8_t*)0x7fff001fed84 = t407;
    *(uint8_t*)0x7fff001fed83 = t408;
    *(uint8_t*)0x7fff001fed82 = t409;
    *(uint8_t*)0x7fff001fed81 = t410;
    *(uint64_t*)0x7fff001fed80 = v7878;

    // 0x14193ff75: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x3bffec7a;

    // 0x14193ff7c: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x14193ffa1: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14193ffaf: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v7999;

    // 0x14193ffb3: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v7562;

    // 0x14193ffbf: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v8023;

    // 0x14193ffc4: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t432;
    *(uint8_t*)0x7fff001fee8e = t433;
    *(uint8_t*)0x7fff001fee8d = t434;
    *(uint8_t*)0x7fff001fee8c = t435;
    *(uint8_t*)0x7fff001fee8b = t436;
    *(uint8_t*)0x7fff001fee8a = t437;
    *(uint8_t*)0x7fff001fee89 = t438;
    *(uint64_t*)0x7fff001fee88 = v7779;

    // 0x14193ffcc: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t439;
    *(uint8_t*)0x7fff001feece = t440;
    *(uint8_t*)0x7fff001feecd = t441;
    *(uint8_t*)0x7fff001feecc = t442;
    *(uint8_t*)0x7fff001feecb = t443;
    *(uint8_t*)0x7fff001feeca = t444;
    *(uint8_t*)0x7fff001feec9 = t445;
    *(uint64_t*)0x7fff001feec8 = v7868;

    // 0x141940023: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t446;
    *(uint8_t*)0x7fff001fef2e = t447;
    *(uint8_t*)0x7fff001fef2d = t448;
    *(uint8_t*)0x7fff001fef2c = t449;
    *(uint8_t*)0x7fff001fef2b = t450;
    *(uint8_t*)0x7fff001fef2a = t451;
    *(uint8_t*)0x7fff001fef29 = t452;
    *(uint64_t*)0x7fff001fef28 = v8166;

    // 0x14194005c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t453;
    *(uint8_t*)0x7fff001fef36 = t454;
    *(uint8_t*)0x7fff001fef35 = t455;
    *(uint8_t*)0x7fff001fef34 = t456;
    *(uint8_t*)0x7fff001fef33 = t457;
    *(uint8_t*)0x7fff001fef32 = t458;
    *(uint8_t*)0x7fff001fef31 = t459;
    *(uint64_t*)0x7fff001fef30 = v8240;

    // 0x141940070: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v6163;

    // 0x141940095: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v8315;

    // 0x141940111: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v8440;

    // 0x141940165: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0x46;
    *(uint8_t*)0x7fff001fefdd = 0xd1;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0xa2;
    *(uint8_t*)0x7fff001fefda = 0xee;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v8525;

    // 0x140457415: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x14045741a;

    // 0x140457422: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x140457426;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t474;
    *(uint8_t*)0xe19d4d24663fccee = t474;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t475;
    *(uint8_t*)0xe19d4d24663fccee = t475;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t476;
    *(uint8_t*)0xe19d4d24663fccee = t476;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t477;
    *(uint8_t*)0xe19d4d24663fccee = t477;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t489;
    *(uint8_t*)0xe19d4d24663fccee = t489;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t490;
    *(uint8_t*)0xe19d4d24663fccee = t490;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t491;
    *(uint8_t*)0xe19d4d24663fccee = t491;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t492;
    *(uint8_t*)0xe19d4d24663fccee = t492;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t493;
    *(uint8_t*)0xe19d4d24663fccee = t493;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t494;
    *(uint8_t*)0xe19d4d24663fccee = t494;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t495;
    *(uint8_t*)0xe19d4d24663fccee = t495;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t496;
    *(uint8_t*)0xe19d4d24663fccee = t496;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t497;
    *(uint8_t*)0xe19d4d24663fccee = t497;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t498;
    *(uint8_t*)0xe19d4d24663fccee = t498;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t499;
    *(uint8_t*)0xe19d4d24663fccee = t499;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t500;
    *(uint8_t*)0xe19d4d24663fccee = t500;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t501;
    *(uint8_t*)0xe19d4d24663fccee = t501;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t502;
    *(uint8_t*)0xe19d4d24663fccee = t502;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t503;
    *(uint8_t*)0xe19d4d24663fccee = t503;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t504;
    *(uint8_t*)0xe19d4d24663fccee = t504;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t505;
    *(uint8_t*)0xe19d4d24663fccee = t505;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t506;
    *(uint8_t*)0xe19d4d24663fccee = t506;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t507;
    *(uint8_t*)0xe19d4d24663fccee = t507;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t508;
    *(uint8_t*)0xe19d4d24663fccee = t508;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t509;
    *(uint8_t*)0xe19d4d24663fccee = t509;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t510;
    *(uint8_t*)0xe19d4d24663fccee = t510;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t511;
    *(uint8_t*)0xe19d4d24663fccee = t511;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t512;
    *(uint8_t*)0xe19d4d24663fccee = t512;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t513;
    *(uint8_t*)0xe19d4d24663fccee = t513;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t514;
    *(uint8_t*)0xe19d4d24663fccee = t514;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t515;
    *(uint8_t*)0xe19d4d24663fccee = t515;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t516;
    *(uint8_t*)0xe19d4d24663fccee = t516;
```
