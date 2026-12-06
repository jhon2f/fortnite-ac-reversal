# Devirtualized pseudocode — chain driver_140414dac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414dac` |
| seed | `0x8527c3542511c0d9` |
| insns_emulated | `3024` |
| expected_insns | `2745` |
| halt_reason | `cpu_fault=2 (disasm='int3' va=0x1404035fb)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404035fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2651 |
| raw mem_writes | 3123 |
| stmts after lifting | 5774 |
| constant-only writes before fold | 3443 |
| constant-only writes after fold  | 3443 |
| byte-stores coalesced | 333 |
| stmts killed by DCE | 2808 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x140425edf
   rcx = 0x1404035f3
   rdx = 0x7fff001fefe8
   r12 = 0x7fff001fee08
   r13 = 0x0
   rsp = 0x7fff001fedf8
   rip = 0x1404035fb
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = (v2807 >> 0x1c)
    t4 = concat(0x0, ((v2825 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2833)
    t6 = (v2842 << 0x1c)
    t7 = (v2800 | v2844)
    t8 = (v2858 >> 0x38)
    t9 = concat(extract<63:8>(v2834), ((v2872 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2825 == 1) ? 0x1 : 0x0) & ((v2872 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2825 == 1) ? 0x1 : 0x0) & ((v2872 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2860)))
   t12 = zext<?>(v2892)
   t13 = (v2893 << 0x38)
   t14 = (v2902 & v2851)
   t15 = (v2904 | v2895)
   t16 = concat(extract<63:8>(v2403), 0x1)
   t17 = zext<?>(v3256)
   t18 = concat(extract<63:8>(v3257), 0x1)
   t19 = (v3279 - v2918)
   t20 = (v3453 ^ v3451)
   t21 = (v3455 * v3451)
   t22 = (v3466 >> 0x3c)
   t23 = (v3475 >> 0x20)
   t24 = (v3477 >> (zext<64>(extract<7:0>(v3468)) & 0x3f))
   t25 = (v3484 ^ v3462)
   t26 = (v3498 * v3451)
   t27 = (v3511 ^ v3509)
   t28 = (v3513 * v3509)
   t29 = (v3524 >> 0x3c)
   t30 = (v3533 >> 0x20)
   t31 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
   t32 = (v3542 ^ v3520)
   t33 = (v3549 * v3509)
   t34 = (v3556 ^ v3505)
   t35 = (v3569 ^ v3567)
   t36 = (v3584 * v3567)
   t37 = (v3595 >> 0x3c)
   t38 = (v3604 >> 0x20)
   t39 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t40 = (v3620 ^ v3560)
   t41 = (v3613 ^ v3591)
   t42 = (v3629 * v3567)
   t43 = (v3636 ^ v3505)
   t44 = (v3658 ^ v3640)
   t45 = (v3660 | v3622)
   t46 = concat(extract<63:8>(v3711), ((v3716 == 1) ? 0x1 : 0x0))
   t47 = (v3722 ^ v3720)
   t48 = (v3724 * v3720)
   t49 = (v3735 >> 0x3c)
   t50 = (v3744 >> 0x20)
   t51 = (v3746 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t52 = (v3753 ^ v3731)
   t53 = (v3760 * v3720)
   t54 = concat(extract<63:8>(v3711), 0x0)
   t55 = (v3767 ^ v3505)
   t56 = concat(0x0, ((v3793 == 1) ? 0x1 : 0x0))
   t57 = (v5166 ^ v5162)
   t58 = (v5168 * v5162)
   t59 = (v5179 >> 0x3c)
   t60 = (v5188 >> 0x20)
   t61 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t62 = (v5197 ^ v5175)
   t63 = (v5224 * v5162)
   t64 = (v5237 ^ v5235)
   t65 = (v5239 * v5235)
   t66 = (v5250 >> 0x3c)
   t67 = (v5259 >> 0x20)
   t68 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t69 = (v5268 ^ v5246)
   t70 = (v5275 * v5235)
   t71 = (v5282 ^ v5231)
   t72 = (v5333 ^ v5326)
   t73 = concat(0x0, ((v5347 == 1) ? 0x1 : 0x0))
   t74 = (v5364 ^ v5362)
   t75 = (v5366 * v5362)
   t76 = (v5377 >> 0x3c)
   t77 = (v5386 >> 0x20)
   t78 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t79 = (v5395 ^ v5373)
   t80 = (v5402 * v5362)
   t81 = (v5409 ^ v5231)
   t82 = (v5427 ^ v5420)
   t83 = concat(0x0, ((v5441 == 1) ? 0x1 : 0x0))
   t84 = (v5460 ^ v5456)
   t85 = (v5462 * v5456)
   t86 = (v5473 >> 0x3c)
   t87 = (v5482 >> 0x20)
   t88 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t89 = (v5491 ^ v5469)
   t90 = (v5506 * v5456)
   t91 = (v5513 ^ v5231)
   t92 = (v5524 ^ v5517)
   t93 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
   t94 = (v5555 ^ v5553)
   t95 = (v5559 * v5553)
   t96 = (v5570 >> 0x3c)
   t97 = (v5579 >> 0x20)
   t98 = (v5581 >> (zext<64>(extract<7:0>(v5572)) & 0x3f))
   t99 = zext<?>(v5595)
  t100 = (v5588 ^ v5566)
  t101 = (v5610 * v5553)
  t102 = (v5617 ^ v5231)
  t103 = (v5647 - v5639)
  t104 = (v5695 + v5649)
  t105 = (v5937 ^ v5935)
  t106 = (v5939 * v5935)
  t107 = (v5950 >> 0x3c)
  t108 = (v5959 >> 0x20)
  t109 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
  t110 = (v5968 ^ v5946)
  t111 = (v5975 * v5935)
  t112 = (v5982 ^ v3505)
  t113 = (v5993 - v5760)
  t114 = (v6033 + v6025)
  t115 = (v6104 - v6106)
  t116 = (v6118 + v6108)
  t117 = (v6133 + v6125)
  t118 = (v6157 - v6147)
  t119 = (v6171 + v6161)
  t120 = (v6183 + v6108)
  t121 = (v6254 + v6246)
  t122 = (v6332 - v6325)
  t123 = (v6342 + v6334)
  t124 = (v6390 + v6398)
  t125 = (v6663 - v6656)
  t126 = (v6673 + v6665)
  t127 = (v6741 + v6735)
  t128 = (v7060 - v7053)
  t129 = (v7070 + v7062)
  t130 = (v7109 - v7094)
  t131 = (v7125 + v7117)
  t132 = (v7072 - v7094)
  t133 = (v7094 + v7053)
  t134 = (v7171 + v7163)
  t135 = (v7195 | v5436)
  t136 = concat(extract<63:8>(v7117), 0x1)
  t137 = (v7197 | v5342)
  t138 = concat(extract<63:8>(v7229), ((v7234 == 0) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v7229), (((v7234 == 0) ? 0x1 : 0x0) | 0x1))
  t140 = concat(extract<63:8>(v7187), 0x1)
  t141 = zext<?>(v7390)
  t142 = zext<?>(v7393)
  t143 = zext<?>(v7403)
  t144 = (v7411 * v7210)
  t145 = (v7422 * v7204)
  t146 = (v7428 - v7418)
  t147 = (v7488 - v7481)
  t148 = (v7498 + v7490)
  t149 = (v7514 + v7508)
  t150 = (v7550 - v7543)
  t151 = (v7560 + v7552)
  t152 = (v7572 * v7562)
  t153 = (v7583 - v7579)
  t154 = (v7599 + v7591)
  t155 = (v7562 - v7579)
  t156 = (v7579 + v7543)
  t157 = (v7645 + v7637)
  t158 = (v7722 - v7714)
  t159 = (v7732 + v7724)
  t160 = (v5986 - v7696)
  t161 = (v7862 + v7854)
  t162 = (v9907 ^ v9905)
  t163 = (v9909 * v9905)
  t164 = (v9920 >> 0x3c)
  t165 = (v9929 >> 0x20)
  t166 = (v9931 >> (zext<64>(extract<7:0>(v9922)) & 0x3f))
  t167 = (v9947 ^ v9945)
  t168 = (v9949 * v9945)
  t169 = (v9960 >> 0x3c)
  t170 = (v9969 >> 0x20)
  t171 = (v9971 >> (zext<64>(extract<7:0>(v9962)) & 0x3f))
  t172 = (v9938 ^ v9916)
  t173 = (v9985 * v9905)
  t174 = (v9978 ^ v9956)
  t175 = (v9996 * v9945)
  t176 = (v9992 ^ v10003)
  t177 = (v10014 ^ v10007)
  t178 = (v10025 ^ v10023)
  t179 = (v10027 * v10023)
  t180 = (v10038 >> 0x3c)
  t181 = (v10047 >> 0x20)
  t182 = (v10049 >> (zext<64>(extract<7:0>(v10040)) & 0x3f))
  t183 = (v10056 ^ v10034)
  t184 = (v10063 * v10023)
  t185 = (v10070 ^ v10003)
  t186 = (v10081 ^ v10074)
  t187 = (v10092 ^ v10090)
  t188 = (v10094 * v10090)
  t189 = (v10105 >> 0x3c)
  t190 = (v10114 >> 0x20)
  t191 = (v10116 >> (zext<64>(extract<7:0>(v10107)) & 0x3f))
  t192 = (v10083 | v10016)
  t193 = (v10123 ^ v10101)
  t194 = (v10137 * v10090)
  t195 = (v10144 ^ v10003)
  t196 = (v10155 ^ v10148)
  t197 = (v10157 | v10130)
  t198 = concat(0x0, ((v10216 == 1) ? 0x1 : 0x0))
  t199 = (v9903 ^ v10227)
  t200 = (v10229 * v10227)
  t201 = (v10240 >> 0x3c)
  t202 = (v10249 >> 0x20)
  t203 = (v10251 >> (zext<64>(extract<7:0>(v10242)) & 0x3f))
  t204 = (v10258 ^ v10236)
  t205 = (v10265 * v10227)
  t206 = (v10272 ^ v10003)
  t207 = (v10299 + v10291)
  t208 = (v10939 - v10926)
  t209 = (v10957 + v10949)
  t210 = (v10999 - v11006)
  t211 = (v11016 + v11008)
  t212 = (v11049 - v11051)
  t213 = (v11148 * v11146)
  t214 = (v11205 * v11144)
  t215 = (v11668 + v11672)
  t216 = (v11661 + v11672)
  t217 = (v11191 * v11144)
  t218 = -(v11781)
  t219 = (v11144 - v11814)
  t220 = (v12851 ^ v12849)
  t221 = (v12855 * v12849)
  t222 = (v12866 >> 0x3c)
  t223 = (v12875 >> 0x20)
  t224 = (v12877 >> (zext<64>(extract<7:0>(v12868)) & 0x3f))
  t225 = (v12884 ^ v12862)
  t226 = (v12900 ^ v12898)
  t227 = (v12902 * v12898)
  t228 = (v12913 >> 0x3c)
  t229 = (v12922 >> 0x20)
  t230 = (v12924 >> (zext<64>(extract<7:0>(v12915)) & 0x3f))
  t231 = (v12891 * v12849)
  t232 = (v12931 ^ v12909)
  t233 = (v12942 * v12898)
  t234 = (v12949 ^ v12938)
  t235 = (v12962 ^ v12960)
  t236 = (v12975 * v12960)
  t237 = (v12986 >> 0x3c)
  t238 = (v12995 >> 0x20)
  t239 = (v12997 >> (zext<64>(extract<7:0>(v12988)) & 0x3f))
  t240 = (v13011 ^ v12953)
  t241 = (v13004 ^ v12982)
  t242 = (v13020 * v12960)
  t243 = (v13027 ^ v12938)
  t244 = (v13038 ^ v13031)
  t245 = (v13040 | v13013)
  t246 = (v13056 ^ v13054)
  t247 = (v13058 * v13054)
  t248 = (v13069 >> 0x3c)
  t249 = (v13078 >> 0x20)
  t250 = (v13080 >> (zext<64>(extract<7:0>(v13071)) & 0x3f))
  t251 = (v13087 ^ v13065)
  t252 = (v13094 * v13054)
  t253 = (v13101 ^ v12938)
  t254 = (v13112 ^ v13105)
  t255 = (v13114 | v13047)
  t256 = concat(0x0, ((v13140 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v13222)
  t258 = (v13245 ^ v13243)
  t259 = (v13249 * v13243)
  t260 = (v13260 >> 0x3c)
  t261 = (v13269 >> 0x20)
  t262 = (v13271 >> (zext<64>(extract<7:0>(v13262)) & 0x3f))
  t263 = (v13287 ^ v13285)
  t264 = (v13289 * v13285)
  t265 = (v13300 >> 0x3c)
  t266 = (v13309 >> 0x20)
  t267 = (v13311 >> (zext<64>(extract<7:0>(v13302)) & 0x3f))
  t268 = (v13278 ^ v13256)
  t269 = (v13325 * v13243)
  t270 = (v13318 ^ v13296)
  t271 = (v13336 * v13285)
  t272 = (v13332 ^ v13343)
  t273 = (v13354 ^ v13347)
  t274 = (v13378 ^ v13363)
  t275 = (v13380 * v13363)
  t276 = (v13391 >> 0x3c)
  t277 = (v13400 >> 0x20)
  t278 = (v13402 >> (zext<64>(extract<7:0>(v13393)) & 0x3f))
  t279 = (v13409 ^ v13387)
  t280 = (v13416 * v13363)
  t281 = (v13423 ^ v13343)
  t282 = (v13434 ^ v13427)
  t283 = (v13436 | v13356)
  t284 = concat(extract<63:8>(v13465), ((v13470 == 1) ? 0x1 : 0x0))
  t285 = (v13476 ^ v13474)
  t286 = (v13478 * v13474)
  t287 = (v13489 >> 0x3c)
  t288 = (v13498 >> 0x20)
  t289 = (v13500 >> (zext<64>(extract<7:0>(v13491)) & 0x3f))
  t290 = concat(extract<63:8>(v13465), 0x0)
  t291 = (v13507 ^ v13485)
  t292 = (v13521 * v13474)
  t293 = (v13528 ^ v13343)
  t294 = concat(0x0, ((v13547 == 1) ? 0x1 : 0x0))
  t295 = (v13895 | v13897)
  t296 = (v13974 | v13888)
  t297 = (v14006 * v13999)
  t298 = (v14012 + v14008)
  t299 = (v14022 * v7302)
  t300 = (v14138 ^ v14136)
  t301 = (v14140 * v14136)
  t302 = (v14151 >> 0x3c)
  t303 = (v14160 >> 0x20)
  t304 = (v14162 >> (zext<64>(extract<7:0>(v14153)) & 0x3f))
  t305 = (v14169 ^ v14147)
  t306 = (v14185 * v14136)
  t307 = (v14192 ^ v12938)
  t308 = (v14196 - v14232)
  t309 = (v14248 + v14240)
  t310 = (v14262 ^ v14258)
  t311 = (v14264 * v14258)
  t312 = (v14275 >> 0x3c)
  t313 = (v14284 >> 0x20)
  t314 = (v14286 >> (zext<64>(extract<7:0>(v14277)) & 0x3f))
  t315 = (v14250 * v13223)
  t316 = (v14300 + v14232)
  t317 = (v14293 ^ v14271)
  t318 = (v14312 * v14258)
  t319 = (v14319 ^ v13343)
  t320 = (v14341 - v14304)
  t321 = (v14323 - v14304)
  t322 = (v14411 + v14363)
  t323 = (v14464 - v14304)
  t324 = (v14490 - v14456)
  t325 = (v14514 + v14506)
  t326 = (v14456 + v14526)
  t327 = (v14555 + v14547)
  t328 = (v14588 & v14260)
  t329 = (v14592 + v14592)
  t330 = (v14607 + v14260)
  t331 = (v14609 - v14599)
  t332 = (v14645 * v14629)
  t333 = (v14657 * v14629)
  t334 = (v14676 * v14663)
  t335 = (v14659 + v14678)
  t336 = (v14695 * v13899)
  t337 = (v14709 & v14707)
  t338 = (v14617 & v14707)
  t339 = (v14725 >> 0x25)
  t340 = (v14590 >> 0x24)
  t341 = zext<?>(v14741)
  t342 = zext<?>(v14757)
  t343 = (v14619 & v14707)
  t344 = zext<?>(v14781)
  t345 = (v14766 + v14659)
  t346 = zext<?>(v14798)
  t347 = (v14799 << 0x25)
  t348 = (v14790 + v14807)
  t349 = -(v14703)
  t350 = (v14814 + v14822)
  t351 = (v14651 * v14629)
  t352 = (v14851 + v14822)
  t353 = (v14875 * v14629)
  t354 = (v14877 + v14822)
  t355 = (v14889 + v14703)
  t356 = (v14966 * v14964)
  t357 = (v15557 - v15531)
  t358 = (v16237 - v16218)
  t359 = (v16247 + v16239)
  t360 = (v16300 * v13223)
  t361 = (v16290 - v16308)
  t362 = (v16326 + v16318)
  t363 = (v16350 + v16342)
  t364 = (v16405 * v16397)
  t365 = (v16419 - v16407)
  t366 = (v16466 - v16407)
  t367 = (v16492 + v16484)
  t368 = (v16458 + v16482)
  t369 = (v16397 - v16482)
  t370 = concat(extract<63:8>(v16524), 0x0)
  t371 = concat(extract<63:8>(v16407), ((v13140 == 0) ? 0x1 : 0x0))
  t372 = concat(extract<63:8>(v16407), (((v13140 == 0) ? 0x1 : 0x0) & 0x84))
  t373 = zext<?>(v16597)
  t374 = (v16607 * v14663)
  t375 = (v16609 * v16613)
  t376 = (v16620 + v14678)
  t377 = (v16645 * v16647)
  t378 = (v16653 * v16647)
  t379 = (v16659 * v16655)
  t380 = (v16661 + v16649)
  t381 = (v16673 * v16647)
  t382 = (v16655 * v16643)
  t383 = (v16679 + v16675)
  t384 = (v16863 + v16855)
  t385 = (v16885 + v16877)
  t386 = (v16907 + v16308)
  t387 = (v16955 + v16947)
  t388 = (v16957 + v14569)
  t389 = zext<?>(v17781)
  t390 = zext<?>(v17858)
  t391 = zext<?>(v17935)
  t392 = zext<?>(v18088)
  t393 = zext<?>(v18317)
  t394 = zext<?>(v18356)
  t395 = zext<?>(v18433)
  t396 = zext<?>(v18548)
  t397 = zext<?>(v18587)
  t398 = zext<?>(v18626)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<31:0>((0x8 + v2792))
  t484 = (v2796 & 0xfffffff)
  t485 = (v2799 - 0x8)
  t486 = (extract<31:0>(v2809) + extract<31:0>(v2831))
  t487 = (v2833 & 0xfffffff)
  t488 = ((((v2825 == 1) ? 0x1 : 0x0) & ((v2872 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2860))
  t489 = zext<?>(v2891)
  t490 = extract<63:56>(v2911)
  t491 = extract<55:48>(v2911)
  t492 = extract<47:40>(v2911)
  t493 = extract<39:32>(v2911)
  t494 = extract<31:24>(v2911)
  t495 = extract<23:16>(v2911)
  t496 = extract<15:8>(v2911)
  t497 = extract<31:0>(v3033)
  t498 = extract<63:56>(v2792)
  t499 = extract<55:48>(v2792)
  t500 = extract<47:40>(v2792)
  t501 = extract<39:32>(v2792)
  t502 = extract<31:24>(v2792)
  t503 = extract<23:16>(v2792)
  t504 = extract<15:8>(v2792)
  t505 = extract<63:56>(v3505)
  t506 = extract<55:48>(v3505)
  t507 = extract<47:40>(v3505)
  t508 = extract<39:32>(v3505)
  t509 = extract<31:24>(v3505)
  t510 = extract<23:16>(v3505)
  t511 = extract<15:8>(v3505)
  t512 = (v3778 - v3785)
  t513 = extract<63:56>(v3907)
  t514 = extract<55:48>(v3907)
  t515 = extract<47:40>(v3907)
  t516 = extract<39:32>(v3907)
  t517 = extract<31:24>(v3907)
  t518 = extract<23:16>(v3907)
  t519 = extract<15:8>(v3907)
  t520 = extract<63:56>(v3922)
  t521 = extract<55:48>(v3922)
  t522 = extract<47:40>(v3922)
  t523 = extract<39:32>(v3922)
  t524 = extract<31:24>(v3922)
  t525 = extract<23:16>(v3922)
  t526 = extract<15:8>(v3922)
  t527 = extract<63:56>(v3950)
  t528 = extract<55:48>(v3950)
  t529 = extract<47:40>(v3950)
  t530 = extract<39:32>(v3950)
  t531 = extract<31:24>(v3950)
  t532 = extract<23:16>(v3950)
  t533 = extract<15:8>(v3950)
  t534 = extract<63:56>(v3963)
  t535 = extract<55:48>(v3963)
  t536 = extract<47:40>(v3963)
  t537 = extract<39:32>(v3963)
  t538 = extract<31:24>(v3963)
  t539 = extract<23:16>(v3963)
  t540 = extract<15:8>(v3963)
  t541 = extract<63:56>(v3976)
  t542 = extract<55:48>(v3976)
  t543 = extract<47:40>(v3976)
  t544 = extract<39:32>(v3976)
  t545 = extract<31:24>(v3976)
  t546 = extract<23:16>(v3976)
  t547 = extract<15:8>(v3976)
  t548 = extract<63:56>(v4006)
  t549 = extract<55:48>(v4006)
  t550 = extract<47:40>(v4006)
  t551 = extract<39:32>(v4006)
  t552 = extract<31:24>(v4006)
  t553 = extract<23:16>(v4006)
  t554 = extract<15:8>(v4006)
  t555 = extract<63:56>(v4019)
  t556 = extract<55:48>(v4019)
  t557 = extract<47:40>(v4019)
  t558 = extract<39:32>(v4019)
  t559 = extract<31:24>(v4019)
  t560 = extract<23:16>(v4019)
  t561 = extract<15:8>(v4019)
  t562 = extract<63:56>(v4032)
  t563 = extract<55:48>(v4032)
  t564 = extract<47:40>(v4032)
  t565 = extract<39:32>(v4032)
  t566 = extract<31:24>(v4032)
  t567 = extract<23:16>(v4032)
  t568 = extract<15:8>(v4032)
  t569 = extract<63:56>(v5342)
  t570 = extract<55:48>(v5342)
  t571 = extract<47:40>(v5342)
  t572 = extract<39:32>(v5342)
  t573 = extract<31:24>(v5342)
  t574 = extract<23:16>(v5342)
  t575 = extract<15:8>(v5342)
  t576 = extract<63:56>(v5436)
  t577 = extract<55:48>(v5436)
  t578 = extract<47:40>(v5436)
  t579 = extract<39:32>(v5436)
  t580 = extract<31:24>(v5436)
  t581 = extract<23:16>(v5436)
  t582 = extract<15:8>(v5436)
  t583 = extract<63:56>(v5533)
  t584 = extract<55:48>(v5533)
  t585 = extract<47:40>(v5533)
  t586 = extract<39:32>(v5533)
  t587 = extract<31:24>(v5533)
  t588 = extract<23:16>(v5533)
  t589 = extract<15:8>(v5533)
  t590 = (extract<31:0>(v5551) & extract<31:0>(v5454))
  t591 = extract<63:56>(v5621)
  t592 = extract<55:48>(v5621)
  t593 = extract<47:40>(v5621)
  t594 = extract<39:32>(v5621)
  t595 = extract<31:24>(v5621)
  t596 = extract<23:16>(v5621)
  t597 = extract<15:8>(v5621)
  t598 = extract<63:56>(v6304)
  t599 = extract<55:48>(v6304)
  t600 = extract<47:40>(v6304)
  t601 = extract<39:32>(v6304)
  t602 = extract<31:24>(v6304)
  t603 = extract<23:16>(v6304)
  t604 = extract<15:8>(v6304)
  t605 = extract<63:56>(v6402)
  t606 = extract<55:48>(v6402)
  t607 = extract<47:40>(v6402)
  t608 = extract<39:32>(v6402)
  t609 = extract<31:24>(v6402)
  t610 = extract<23:16>(v6402)
  t611 = extract<15:8>(v6402)
  t612 = extract<63:56>(v6749)
  t613 = extract<55:48>(v6749)
  t614 = extract<47:40>(v6749)
  t615 = extract<39:32>(v6749)
  t616 = extract<31:24>(v6749)
  t617 = extract<23:16>(v6749)
  t618 = extract<15:8>(v6749)
  t619 = extract<63:56>(v7276)
  t620 = extract<55:48>(v7276)
  t621 = extract<47:40>(v7276)
  t622 = extract<39:32>(v7276)
  t623 = extract<31:24>(v7276)
  t624 = extract<23:16>(v7276)
  t625 = extract<15:8>(v7276)
  t626 = extract<63:56>(v7289)
  t627 = extract<55:48>(v7289)
  t628 = extract<47:40>(v7289)
  t629 = extract<39:32>(v7289)
  t630 = extract<31:24>(v7289)
  t631 = extract<23:16>(v7289)
  t632 = extract<15:8>(v7289)
  t633 = extract<63:56>(v7315)
  t634 = extract<55:48>(v7315)
  t635 = extract<47:40>(v7315)
  t636 = extract<39:32>(v7315)
  t637 = extract<31:24>(v7315)
  t638 = extract<23:16>(v7315)
  t639 = extract<15:8>(v7315)
  t640 = extract<63:56>(v7328)
  t641 = extract<55:48>(v7328)
  t642 = extract<47:40>(v7328)
  t643 = extract<39:32>(v7328)
  t644 = extract<31:24>(v7328)
  t645 = extract<23:16>(v7328)
  t646 = extract<15:8>(v7328)
  t647 = extract<63:56>(v7352)
  t648 = extract<55:48>(v7352)
  t649 = extract<47:40>(v7352)
  t650 = extract<39:32>(v7352)
  t651 = extract<31:24>(v7352)
  t652 = extract<23:16>(v7352)
  t653 = extract<15:8>(v7352)
  t654 = extract<63:56>(v7187)
  t655 = extract<55:48>(v7187)
  t656 = extract<47:40>(v7187)
  t657 = extract<39:32>(v7187)
  t658 = extract<31:24>(v7187)
  t659 = extract<23:16>(v7187)
  t660 = extract<15:8>(v7187)
  t661 = (((v7234 == 0) ? 0x1 : 0x0) | 0x1)
  t662 = zext<?>(v7389)
  t663 = (v7390 & 0x1)
  t664 = (0x67 & v7393)
  t665 = extract<63:56>(v7456)
  t666 = extract<55:48>(v7456)
  t667 = extract<47:40>(v7456)
  t668 = extract<39:32>(v7456)
  t669 = extract<31:24>(v7456)
  t670 = extract<23:16>(v7456)
  t671 = extract<15:8>(v7456)
  t672 = extract<63:56>(v7522)
  t673 = extract<55:48>(v7522)
  t674 = extract<47:40>(v7522)
  t675 = extract<39:32>(v7522)
  t676 = extract<31:24>(v7522)
  t677 = extract<23:16>(v7522)
  t678 = extract<15:8>(v7522)
  t679 = extract<63:56>(v7659)
  t680 = extract<55:48>(v7659)
  t681 = extract<47:40>(v7659)
  t682 = extract<39:32>(v7659)
  t683 = extract<31:24>(v7659)
  t684 = extract<23:16>(v7659)
  t685 = extract<15:8>(v7659)
  t686 = extract<63:56>(v10978)
  t687 = extract<55:48>(v10978)
  t688 = extract<47:40>(v10978)
  t689 = extract<39:32>(v10978)
  t690 = extract<31:24>(v10978)
  t691 = extract<23:16>(v10978)
  t692 = extract<15:8>(v10978)
  t693 = extract<63:56>(v11030)
  t694 = extract<55:48>(v11030)
  t695 = extract<47:40>(v11030)
  t696 = extract<39:32>(v11030)
  t697 = extract<31:24>(v11030)
  t698 = extract<23:16>(v11030)
  t699 = extract<15:8>(v11030)
  t700 = extract<63:56>(v11078)
  t701 = extract<55:48>(v11078)
  t702 = extract<47:40>(v11078)
  t703 = extract<39:32>(v11078)
  t704 = extract<31:24>(v11078)
  t705 = extract<23:16>(v11078)
  t706 = extract<15:8>(v11078)
  t707 = extract<63:56>(v11211)
  t708 = extract<55:48>(v11211)
  t709 = extract<47:40>(v11211)
  t710 = extract<39:32>(v11211)
  t711 = extract<31:24>(v11211)
  t712 = extract<23:16>(v11211)
  t713 = extract<15:8>(v11211)
  t714 = extract<63:56>(v11360)
  t715 = extract<55:48>(v11360)
  t716 = extract<47:40>(v11360)
  t717 = extract<39:32>(v11360)
  t718 = extract<31:24>(v11360)
  t719 = extract<23:16>(v11360)
  t720 = extract<15:8>(v11360)
  t721 = extract<63:56>(v11373)
  t722 = extract<55:48>(v11373)
  t723 = extract<47:40>(v11373)
  t724 = extract<39:32>(v11373)
  t725 = extract<31:24>(v11373)
  t726 = extract<23:16>(v11373)
  t727 = extract<15:8>(v11373)
  t728 = extract<63:56>(v11569)
  t729 = extract<55:48>(v11569)
  t730 = extract<47:40>(v11569)
  t731 = extract<39:32>(v11569)
  t732 = extract<31:24>(v11569)
  t733 = extract<23:16>(v11569)
  t734 = extract<15:8>(v11569)
  t735 = extract<63:56>(v11582)
  t736 = extract<55:48>(v11582)
  t737 = extract<47:40>(v11582)
  t738 = extract<39:32>(v11582)
  t739 = extract<31:24>(v11582)
  t740 = extract<23:16>(v11582)
  t741 = extract<15:8>(v11582)
  t742 = extract<63:56>(v11595)
  t743 = extract<55:48>(v11595)
  t744 = extract<47:40>(v11595)
  t745 = extract<39:32>(v11595)
  t746 = extract<31:24>(v11595)
  t747 = extract<23:16>(v11595)
  t748 = extract<15:8>(v11595)
  t749 = extract<63:56>(v11760)
  t750 = extract<55:48>(v11760)
  t751 = extract<47:40>(v11760)
  t752 = extract<39:32>(v11760)
  t753 = extract<31:24>(v11760)
  t754 = extract<23:16>(v11760)
  t755 = extract<15:8>(v11760)
  t756 = extract<63:56>(v11795)
  t757 = extract<55:48>(v11795)
  t758 = extract<47:40>(v11795)
  t759 = extract<39:32>(v11795)
  t760 = extract<31:24>(v11795)
  t761 = extract<23:16>(v11795)
  t762 = extract<15:8>(v11795)
  t763 = extract<63:56>(v11828)
  t764 = extract<55:48>(v11828)
  t765 = extract<47:40>(v11828)
  t766 = extract<39:32>(v11828)
  t767 = extract<31:24>(v11828)
  t768 = extract<23:16>(v11828)
  t769 = extract<15:8>(v11828)
  t770 = extract<63:56>(v12853)
  t771 = extract<55:48>(v12853)
  t772 = extract<47:40>(v12853)
  t773 = extract<39:32>(v12853)
  t774 = extract<31:24>(v12853)
  t775 = extract<23:16>(v12853)
  t776 = extract<15:8>(v12853)
  t777 = ((v13140 == 0) ? 0x1 : 0x0)
  t778 = (extract<31:0>(v13144) & 0x1)
  t779 = extract<63:56>(v13223)
  t780 = extract<55:48>(v13223)
  t781 = extract<47:40>(v13223)
  t782 = extract<39:32>(v13223)
  t783 = extract<31:24>(v13222)
  t784 = extract<23:16>(v13222)
  t785 = extract<15:8>(v13222)
  t786 = extract<63:56>(v13247)
  t787 = extract<55:48>(v13247)
  t788 = extract<47:40>(v13247)
  t789 = extract<39:32>(v13247)
  t790 = extract<31:24>(v13247)
  t791 = extract<23:16>(v13247)
  t792 = extract<15:8>(v13247)
  t793 = (v13532 - v13539)
  t794 = extract<63:56>(v13899)
  t795 = extract<55:48>(v13899)
  t796 = extract<47:40>(v13899)
  t797 = extract<39:32>(v13899)
  t798 = extract<31:24>(v13899)
  t799 = extract<23:16>(v13899)
  t800 = extract<15:8>(v13899)
  t801 = extract<63:56>(v13981)
  t802 = extract<55:48>(v13981)
  t803 = extract<47:40>(v13981)
  t804 = extract<39:32>(v13981)
  t805 = extract<31:24>(v13981)
  t806 = extract<23:16>(v13981)
  t807 = extract<15:8>(v13981)
  t808 = extract<63:56>(v14093)
  t809 = extract<55:48>(v14093)
  t810 = extract<47:40>(v14093)
  t811 = extract<39:32>(v14093)
  t812 = extract<31:24>(v14093)
  t813 = extract<23:16>(v14093)
  t814 = extract<15:8>(v14093)
  t815 = extract<63:56>(v14323)
  t816 = extract<55:48>(v14323)
  t817 = extract<47:40>(v14323)
  t818 = extract<39:32>(v14323)
  t819 = extract<31:24>(v14323)
  t820 = extract<23:16>(v14323)
  t821 = extract<15:8>(v14323)
  t822 = extract<63:56>(v14569)
  t823 = extract<55:48>(v14569)
  t824 = extract<47:40>(v14569)
  t825 = extract<39:32>(v14569)
  t826 = extract<31:24>(v14569)
  t827 = extract<23:16>(v14569)
  t828 = extract<15:8>(v14569)
  t829 = extract<63:56>(v14663)
  t830 = extract<55:48>(v14663)
  t831 = extract<47:40>(v14663)
  t832 = extract<39:32>(v14663)
  t833 = extract<31:24>(v14663)
  t834 = extract<23:16>(v14663)
  t835 = extract<15:8>(v14663)
  t836 = extract<63:56>(v14678)
  t837 = extract<55:48>(v14678)
  t838 = extract<47:40>(v14678)
  t839 = extract<39:32>(v14678)
  t840 = extract<31:24>(v14678)
  t841 = extract<23:16>(v14678)
  t842 = extract<15:8>(v14678)
  t843 = (extract<31:0>(v14734) & 0x255e001)
  t844 = (v14718 - v14711)
  t845 = (extract<31:0>(v14727) + zext<?>(v14751))
  t846 = (v14718 - v14766)
  t847 = (v14757 - (v14741 + zext<?>(v14775)))
  t848 = (v14781 + 0x52af000)
  t849 = extract<63:56>(v14943)
  t850 = extract<55:48>(v14943)
  t851 = extract<47:40>(v14943)
  t852 = extract<39:32>(v14943)
  t853 = extract<31:24>(v14943)
  t854 = extract<23:16>(v14943)
  t855 = extract<15:8>(v14943)
  t856 = extract<63:56>(v14976)
  t857 = extract<55:48>(v14976)
  t858 = extract<47:40>(v14976)
  t859 = extract<39:32>(v14976)
  t860 = extract<31:24>(v14976)
  t861 = extract<23:16>(v14976)
  t862 = extract<15:8>(v14976)
  t863 = extract<63:56>(v16041)
  t864 = extract<55:48>(v16041)
  t865 = extract<47:40>(v16041)
  t866 = extract<39:32>(v16041)
  t867 = extract<31:24>(v16041)
  t868 = extract<23:16>(v16041)
  t869 = extract<15:8>(v16041)
  t870 = extract<63:56>(v16106)
  t871 = extract<55:48>(v16106)
  t872 = extract<47:40>(v16106)
  t873 = extract<39:32>(v16106)
  t874 = extract<31:24>(v16106)
  t875 = extract<23:16>(v16106)
  t876 = extract<15:8>(v16106)
  t877 = extract<63:56>(v16119)
  t878 = extract<55:48>(v16119)
  t879 = extract<47:40>(v16119)
  t880 = extract<39:32>(v16119)
  t881 = extract<31:24>(v16119)
  t882 = extract<23:16>(v16119)
  t883 = extract<15:8>(v16119)
  t884 = extract<63:56>(v16132)
  t885 = extract<55:48>(v16132)
  t886 = extract<47:40>(v16132)
  t887 = extract<39:32>(v16132)
  t888 = extract<31:24>(v16132)
  t889 = extract<23:16>(v16132)
  t890 = extract<15:8>(v16132)
  t891 = extract<63:56>(v16145)
  t892 = extract<55:48>(v16145)
  t893 = extract<47:40>(v16145)
  t894 = extract<39:32>(v16145)
  t895 = extract<31:24>(v16145)
  t896 = extract<23:16>(v16145)
  t897 = extract<15:8>(v16145)
  t898 = extract<63:56>(v16546)
  t899 = extract<55:48>(v16546)
  t900 = extract<47:40>(v16546)
  t901 = extract<39:32>(v16546)
  t902 = extract<31:24>(v16546)
  t903 = extract<23:16>(v16546)
  t904 = extract<15:8>(v16546)
  t905 = (((v13140 == 0) ? 0x1 : 0x0) & 0x84)
  t906 = zext<?>(v16596)
  t907 = extract<63:56>(v16624)
  t908 = extract<55:48>(v16624)
  t909 = extract<47:40>(v16624)
  t910 = extract<39:32>(v16624)
  t911 = extract<31:24>(v16624)
  t912 = extract<23:16>(v16624)
  t913 = extract<15:8>(v16624)
  t914 = extract<63:56>(v16695)
  t915 = extract<55:48>(v16695)
  t916 = extract<47:40>(v16695)
  t917 = extract<39:32>(v16695)
  t918 = extract<31:24>(v16695)
  t919 = extract<23:16>(v16695)
  t920 = extract<15:8>(v16695)
  t921 = extract<63:56>(v17001)
  t922 = extract<55:48>(v17001)
  t923 = extract<47:40>(v17001)
  t924 = extract<39:32>(v17001)
  t925 = extract<31:24>(v17001)
  t926 = extract<23:16>(v17001)
  t927 = extract<15:8>(v17001)
  t928 = extract<63:56>(v17007)
  t929 = extract<55:48>(v17007)
  t930 = extract<47:40>(v17007)
  t931 = extract<39:32>(v17007)
  t932 = extract<31:24>(v17007)
  t933 = extract<23:16>(v17007)
  t934 = extract<15:8>(v17007)
  t935 = extract<63:56>(v17011)
  t936 = extract<55:48>(v17011)
  t937 = extract<47:40>(v17011)
  t938 = extract<39:32>(v17011)
  t939 = extract<31:24>(v17011)
  t940 = extract<23:16>(v17011)
  t941 = extract<15:8>(v17011)
  t942 = extract<63:56>(v17013)
  t943 = extract<55:48>(v17013)
  t944 = extract<47:40>(v17013)
  t945 = extract<39:32>(v17013)
  t946 = extract<31:24>(v17013)
  t947 = extract<23:16>(v17013)
  t948 = extract<15:8>(v17013)
  t949 = extract<63:56>(v17021)
  t950 = extract<55:48>(v17021)
  t951 = extract<47:40>(v17021)
  t952 = extract<39:32>(v17021)
  t953 = extract<31:24>(v17021)
  t954 = extract<23:16>(v17021)
  t955 = extract<15:8>(v17021)
  t956 = extract<63:56>(v17033)
  t957 = extract<55:48>(v17033)
  t958 = extract<47:40>(v17033)
  t959 = extract<39:32>(v17033)
  t960 = extract<31:24>(v17033)
  t961 = extract<23:16>(v17033)
  t962 = extract<15:8>(v17033)
  t963 = extract<63:56>(v17301)
  t964 = extract<55:48>(v17301)
  t965 = extract<47:40>(v17301)
  t966 = extract<39:32>(v17301)
  t967 = extract<31:24>(v17301)
  t968 = extract<23:16>(v17301)
  t969 = extract<15:8>(v17301)
  t970 = extract<63:56>(v17348)
  t971 = extract<55:48>(v17348)
  t972 = extract<47:40>(v17348)
  t973 = extract<39:32>(v17348)
  t974 = extract<31:24>(v17348)
  t975 = extract<23:16>(v17348)
  t976 = extract<15:8>(v17348)
  t977 = extract<63:56>(v17051)
  t978 = extract<55:48>(v17051)
  t979 = extract<47:40>(v17051)
  t980 = extract<39:32>(v17051)
  t981 = extract<31:24>(v17051)
  t982 = extract<23:16>(v17051)
  t983 = extract<15:8>(v17051)
  t984 = extract<63:56>(v17031)
  t985 = extract<55:48>(v17031)
  t986 = extract<47:40>(v17031)
  t987 = extract<39:32>(v17031)
  t988 = extract<31:24>(v17031)
  t989 = extract<23:16>(v17031)
  t990 = extract<15:8>(v17031)
  t991 = extract<63:56>(v17426)
  t992 = extract<55:48>(v17426)
  t993 = extract<47:40>(v17426)
  t994 = extract<39:32>(v17426)
  t995 = extract<31:24>(v17426)
  t996 = extract<23:16>(v17426)
  t997 = extract<15:8>(v17426)
  t998 = extract<63:56>(v17035)
  t999 = extract<55:48>(v17035)
  t1000 = extract<47:40>(v17035)
  t1001 = extract<39:32>(v17035)
  t1002 = extract<31:24>(v17035)
  t1003 = extract<23:16>(v17035)
  t1004 = extract<15:8>(v17035)
  t1005 = extract<63:56>(v17037)
  t1006 = extract<55:48>(v17037)
  t1007 = extract<47:40>(v17037)
  t1008 = extract<39:32>(v17037)
  t1009 = extract<31:24>(v17037)
  t1010 = extract<23:16>(v17037)
  t1011 = extract<15:8>(v17037)
  t1012 = extract<63:56>(v17043)
  t1013 = extract<55:48>(v17043)
  t1014 = extract<47:40>(v17043)
  t1015 = extract<39:32>(v17043)
  t1016 = extract<31:24>(v17043)
  t1017 = extract<23:16>(v17043)
  t1018 = extract<15:8>(v17043)
  t1019 = extract<63:56>(v17423)
  t1020 = extract<55:48>(v17423)
  t1021 = extract<47:40>(v17423)
  t1022 = extract<39:32>(v17423)
  t1023 = extract<31:24>(v17423)
  t1024 = extract<23:16>(v17423)
  t1025 = extract<15:8>(v17423)
  t1026 = extract<63:56>(v17053)
  t1027 = extract<55:48>(v17053)
  t1028 = extract<47:40>(v17053)
  t1029 = extract<39:32>(v17053)
  t1030 = extract<31:24>(v17053)
  t1031 = extract<23:16>(v17053)
  t1032 = extract<15:8>(v17053)
  t1033 = extract<63:56>(v17057)
  t1034 = extract<55:48>(v17057)
  t1035 = extract<47:40>(v17057)
  t1036 = extract<39:32>(v17057)
  t1037 = extract<31:24>(v17057)
  t1038 = extract<23:16>(v17057)
  t1039 = extract<15:8>(v17057)
  t1040 = concat(v17114, v17115, v17116, v17117, v17118, v17119, v17120, v17121, v17095, v17096, v17097, v17098, v17099, v17100, v17101, v17102)
  t1041 = concat(v17144, v17145, v17146, v17147, v17148, v17149, v17150, v17151, v17125, v17126, v17127, v17128, v17129, v17130, v17131, v17132)
  t1042 = concat(v17185, v17186, v17187, v17188, v17189, v17190, v17191, v17192, v17174, v17175, v17176, v17177, v17178, v17179, v17180, v17181)
  t1043 = concat(v17291, v17292, v17293, v17294, v17295, v17296, v17297, v17298, v17253, v17254, v17255, v17256, v17257, v17258, v17259, v17260)
  t1044 = concat(v17481, v17482, v17483, v17484, v17485, v17486, v17487, v17488, v17470, v17471, v17472, v17473, v17474, v17475, v17476, v17477)
  t1045 = concat(v17503, v17504, v17505, v17506, v17507, v17508, v17509, v17510, v17492, v17493, v17494, v17495, v17496, v17497, v17498, v17499)
  t1046 = concat(v17544, v17545, v17546, v17547, v17548, v17549, v17550, v17551, v17525, v17526, v17527, v17528, v17529, v17530, v17531, v17532)
  t1047 = concat(v17604, v17605, v17606, v17607, v17608, v17609, v17610, v17611, v17585, v17586, v17587, v17588, v17589, v17590, v17591, v17592)
  t1048 = concat(v17634, v17635, v17636, v17637, v17638, v17639, v17640, v17641, v17615, v17616, v17617, v17618, v17619, v17620, v17621, v17622)
  t1049 = concat(v17645, v17646, v17647, v17648, v17649, v17650, v17651, v17652, v17626, v17627, v17628, v17629, v17630, v17631, v17632, v17633)
  t1050 = extract<63:56>(v18764)
  t1051 = extract<55:48>(v18764)
  t1052 = extract<47:40>(v18764)
  t1053 = extract<39:32>(v18764)
  t1054 = extract<31:24>(v18764)
  t1055 = extract<23:16>(v18764)
  t1056 = extract<15:8>(v18764)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141422565: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140671ada: mov rbp, rsp
    rbp = v2770;

    // 0x140671ae4: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x140671aec: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140671af4: lea ecx, [r14 + 8]
    rcx = t1;

    // 0x140671af8: and ecx, 0xfffffff
    rcx = t2;

    // 0x140671afe: mov rax, r14
    rax = v2792;

    // 0x140671b01: shr rax, 0x1c
    rax = t3;

    // 0x140671b0a: setb dl
    rdx = t4;

    // 0x140671b0d: add eax, edx
    rax = t5;

    // 0x140671b0f: mov rsi, rax
    rsi = v2834;

    // 0x140671b12: shl rsi, 0x1c
    rsi = t6;

    // 0x140671b16: or rcx, rsi
    rcx = t7;

    // 0x140671b19: mov rsi, r14
    rsi = v2792;

    // 0x140671b1c: shr rsi, 0x38
    rsi = t8;

    // 0x140671b25: sete al
    rax = t9;

    // 0x140671b28: and dl, al
    rdx = t10;

    // 0x140671b2a: add dl, sil
    rdx = t11;

    // 0x140671b2d: movzx edx, dl
    rdx = t12;

    // 0x140671b30: shl rdx, 0x38
    rdx = t13;

    // 0x140671b3e: and rax, rcx
    rax = t14;

    // 0x140671b41: or rax, rdx
    rax = t15;

    // 0x140671b44: mov r15, rax
    r15 = v2911;

    // 0x140671ba1: setb bl
    rbx = t16;

    // 0x140671bb1: mov rdi, rsi
    rdi = v3021;

    // 0x140671bbb: mov rcx, rsi
    rcx = v3050;

    // 0x140671bc2: mov r8, rsi
    r8 = v3050;

    // 0x140671bd3: mov r11, r8
    r11 = v3086;

    // 0x140671be0: mov rsi, rdi
    rsi = v3041;

    // 0x140671bea: mov rcx, rsi
    rcx = v3103;

    // 0x140671bf1: mov r8, rsi
    r8 = v3103;

    // 0x140671c08: mov r10, rdi
    r10 = v3041;

    // 0x140671c16: mov rcx, rdi
    rcx = v3161;

    // 0x140671c1d: mov r9, rdi
    r9 = v3161;

    // 0x140671c3c: mov rsi, r10
    rsi = v3141;

    // 0x140671c46: mov rcx, rsi
    rcx = v3216;

    // 0x140671c4d: mov r10, rsi
    r10 = v3216;

    // 0x140671c5e: mov ecx, ebx
    rcx = t17;

    // 0x140671c60: or cl, r13b
    rcx = t18;

    // 0x140671c71: mov rdi, rdx
    rdi = v3277;

    // 0x140671c74: sub rdi, r15
    rdi = t19;

    // 0x140671c7e: imul rdi, rax
    rdi = v3281;

    // 0x140671cf2: mov r9, r14
    r9 = v2792;

    // 0x140671cf5: xor r9, r8
    r9 = t20;

    // 0x140671cf8: imul r9, r8
    r9 = t21;

    // 0x140671cfc: mov rcx, r9
    rcx = v3462;

    // 0x140671cff: shr rcx, 0x3c
    rcx = t22;

    // 0x140671d03: mov rax, r9
    rax = v3462;

    // 0x140671d06: shr rax, 0x20
    rax = t23;

    // 0x140671d0a: shr rax, cl
    rax = t24;

    // 0x140671d0f: xor rax, r9
    rax = t25;

    // 0x140671d12: imul rax, r8
    rax = t26;

    // 0x140671d20: mov r10, r14
    r10 = v2792;

    // 0x140671d23: xor r10, r9
    r10 = t27;

    // 0x140671d26: imul r10, r9
    r10 = t28;

    // 0x140671d2a: mov rcx, r10
    rcx = v3520;

    // 0x140671d2d: shr rcx, 0x3c
    rcx = t29;

    // 0x140671d31: mov r8, r10
    r8 = v3520;

    // 0x140671d34: shr r8, 0x20
    r8 = t30;

    // 0x140671d38: shr r8, cl
    r8 = t31;

    // 0x140671d3b: xor r8, r10
    r8 = t32;

    // 0x140671d3e: imul r8, r9
    r8 = t33;

    // 0x140671d42: xor r8, rax
    r8 = t34;

    // 0x140671d4f: mov r10, r14
    r10 = v2792;

    // 0x140671d52: mov r12, r14
    r12 = v2792;

    // 0x140671d59: xor r10, r9
    r10 = t35;

    // 0x140671d5c: imul r10, r9
    r10 = t36;

    // 0x140671d60: mov rcx, r10
    rcx = v3591;

    // 0x140671d63: shr rcx, 0x3c
    rcx = t37;

    // 0x140671d67: mov r11, r10
    r11 = v3591;

    // 0x140671d6a: shr r11, 0x20
    r11 = t38;

    // 0x140671d6e: shr r11, cl
    r11 = t39;

    // 0x140671d7b: xor rcx, r8
    rcx = t40;

    // 0x140671d7e: xor r11, r10
    r11 = t41;

    // 0x140671d81: imul r11, r9
    r11 = t42;

    // 0x140671d85: xor r11, rax
    r11 = t43;

    // 0x140671d99: xor r8, r11
    r8 = t44;

    // 0x140671d9c: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x140671db0: mov r14, r9
    r14 = v3691;

    // 0x140671db7: or r8, rcx
    r8 = t45;

    // 0x140671dba: sete r8b
    r8 = t46;

    // 0x140671dc8: mov r10, r12
    r10 = v3571;

    // 0x140671dcb: xor r10, r9
    r10 = t47;

    // 0x140671dce: imul r10, r9
    r10 = t48;

    // 0x140671dd2: mov rcx, r10
    rcx = v3731;

    // 0x140671dd5: shr rcx, 0x3c
    rcx = t49;

    // 0x140671dd9: mov r11, r10
    r11 = v3731;

    // 0x140671ddc: shr r11, 0x20
    r11 = t50;

    // 0x140671de0: shr r11, cl
    r11 = t51;

    // 0x140671de3: xor r11, r10
    r11 = t52;

    // 0x140671de6: imul r11, r9
    r11 = t53;

    // 0x140671dea: and r8b, r13b
    r8 = t54;

    // 0x140671ded: xor r11, rax
    r11 = t55;

    // 0x140671e02: sete al
    rax = t56;

    // 0x140671e12: mov r13, qword ptr [rbp - 0x28]
    r13 = v2959;

    // 0x140671e16: or r13, rax
    r13 = v3819;

    // 0x140671e2a: or rcx, r14
    rcx = v3698;

    // 0x140671e2d: or rcx, r13
    rcx = v3821;

    // 0x140671e3a: imul r8, rcx
    r8 = v3873;

    // 0x140671e55: imul r8, rcx
    r8 = v3889;

    // 0x140671e66: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x140671e6d: imul r9, qword ptr [r14 + 0x50]
    r9 = v2054;

    // 0x140671e79: imul rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x140671e88: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140671e92: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140671e9d: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140671ea8: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x140671eb6: mov r8, qword ptr [r14 + 0xa8]
    r8 = v2315;

    // 0x140671ebd: mov r10, qword ptr [r14 + 0xc0]
    r10 = v2390;

    // 0x140671ec4: mov rbx, qword ptr [r14 + 0xf0]
    rbx = v2406;

    // 0x140671ed2: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x140671ee0: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x140671eee: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x140671efc: mov rax, qword ptr [rbp - 0x18]
    rax = v2911;

    // 0x140671f18: mov rax, rdx
    rax = v3277;

    // 0x140671f1e: mov rdi, rax
    rdi = v4071;

    // 0x140671f31: mov r12, qword ptr [rbp - 0x38]
    r12 = v3289;

    // 0x140671f35: imul r9, r12
    r9 = v4091;

    // 0x140671f5a: mov rdi, r8
    rdi = v3989;

    // 0x140671f9b: mov rdi, r9
    rdi = v4180;

    // 0x140671f9e: mov r13, r9
    r13 = v4180;

    // 0x140671fa4: add rsi, rdi
    rsi = v4216;

    // 0x140671fc1: mov r11, r10
    r11 = v3991;

    // 0x140671feb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2989;

    // 0x140671ff3: add r8, r9
    r8 = v4291;

    // 0x140671ffb: sub rsi, rcx
    rsi = v4224;

    // 0x140671ffe: add rcx, rdx
    rcx = v3277;

    // 0x140672016: mov r14, r15
    r14 = v3667;

    // 0x140672039: imul rsi, r12
    rsi = v4369;

    // 0x14067203d: mov r11, r12
    r11 = v4099;

    // 0x14067204f: mov r8, r12
    r8 = v4401;

    // 0x140672059: mov rcx, r8
    rcx = v4414;

    // 0x140672060: mov rax, r8
    rax = v4414;

    // 0x140672077: mov r9, r12
    r9 = v4401;

    // 0x140672081: mov rcx, r9
    rcx = v4461;

    // 0x140672088: mov r15, r9
    r15 = v4461;

    // 0x14067208f: shr r15, cl
    r15 = v4476;

    // 0x1406720aa: mov r8, r12
    r8 = v4401;

    // 0x1406720b4: mov rcx, r8
    rcx = v4523;

    // 0x1406720bb: mov r9, r8
    r9 = v4523;

    // 0x1406720d2: mov rdi, rcx
    rdi = v4554;

    // 0x14067210f: mov r8, r12
    r8 = v4401;

    // 0x140672119: mov rcx, r8
    rcx = v4647;

    // 0x140672120: mov r9, r8
    r9 = v4647;

    // 0x14067216a: mov r8, rax
    r8 = v4748;

    // 0x14067216d: xor r8, rsi
    r8 = v4750;

    // 0x140672174: mov rcx, r8
    rcx = v4761;

    // 0x14067217b: mov rbx, r8
    rbx = v4761;

    // 0x140672185: sub rdx, r10
    rdx = v4740;

    // 0x140672188: imul rdx, r11
    rdx = v4790;

    // 0x1406721a1: mov rsi, rax
    rsi = v4748;

    // 0x1406721a4: xor rsi, rdx
    rsi = v4824;

    // 0x1406721ab: mov rcx, rsi
    rcx = v4835;

    // 0x1406721b2: mov rdi, rsi
    rdi = v4835;

    // 0x1406721c6: mov r9, rax
    r9 = v4748;

    // 0x1406721c9: xor r9, r8
    r9 = v4864;

    // 0x1406721d0: mov rcx, r9
    rcx = v4875;

    // 0x1406721d7: mov r13, r9
    r13 = v4875;

    // 0x140672209: mov r8, rax
    r8 = v4748;

    // 0x14067220c: xor r8, rdx
    r8 = v4942;

    // 0x140672213: mov rcx, r8
    rcx = v4953;

    // 0x14067221a: mov r9, r8
    r9 = v4953;

    // 0x14067225f: or rcx, rsi
    rcx = v4935;

    // 0x140672270: xor rax, rsi
    rax = v5070;

    // 0x140672277: mov rcx, rax
    rcx = v5079;

    // 0x14067227e: mov r13, rax
    r13 = v5079;

    // 0x140672285: shr r13, cl
    r13 = v5094;

    // 0x1406722a8: lea rax, [r10 + rax]
    rax = v5143;

    // 0x1406722b3: mov rax, rcx
    rax = v5158;

    // 0x1406722c0: mov r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x1406722c4: mov rbx, r9
    rbx = v5164;

    // 0x1406722c7: xor rbx, rsi
    rbx = t57;

    // 0x1406722ca: imul rbx, rsi
    rbx = t58;

    // 0x1406722ce: mov rcx, rbx
    rcx = v5175;

    // 0x1406722d1: shr rcx, 0x3c
    rcx = t59;

    // 0x1406722d5: mov rdx, rbx
    rdx = v5175;

    // 0x1406722d8: shr rdx, 0x20
    rdx = t60;

    // 0x1406722dc: shr rdx, cl
    rdx = t61;

    // 0x1406722e1: mov rdi, rax
    rdi = v5204;

    // 0x1406722e8: xor rdx, rbx
    rdx = t62;

    // 0x1406722eb: imul rdx, rsi
    rdx = t63;

    // 0x1406722f9: mov rsi, r9
    rsi = v5164;

    // 0x1406722fc: xor rsi, rax
    rsi = t64;

    // 0x1406722ff: imul rsi, rax
    rsi = t65;

    // 0x140672303: mov rcx, rsi
    rcx = v5246;

    // 0x140672306: shr rcx, 0x3c
    rcx = t66;

    // 0x14067230a: mov rbx, rsi
    rbx = v5246;

    // 0x14067230d: shr rbx, 0x20
    rbx = t67;

    // 0x140672311: shr rbx, cl
    rbx = t68;

    // 0x140672314: xor rbx, rsi
    rbx = t69;

    // 0x140672317: imul rbx, rax
    rbx = t70;

    // 0x14067231b: imul r14, rdi
    r14 = v5046;

    // 0x14067231f: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x140672323: mov r8, qword ptr [rbp - 0x10]
    r8 = v3008;

    // 0x14067233f: xor rbx, rdx
    rbx = t71;

    // 0x14067234e: xor rax, rbx
    rax = t72;

    // 0x140672358: sete dil
    rdi = t73;

    // 0x140672366: mov rax, r9
    rax = v5164;

    // 0x140672369: xor rax, rsi
    rax = t74;

    // 0x14067236c: imul rax, rsi
    rax = t75;

    // 0x140672370: mov rcx, rax
    rcx = v5373;

    // 0x140672373: shr rcx, 0x3c
    rcx = t76;

    // 0x140672377: mov rbx, rax
    rbx = v5373;

    // 0x14067237a: shr rbx, 0x20
    rbx = t77;

    // 0x14067237e: shr rbx, cl
    rbx = t78;

    // 0x140672381: xor rbx, rax
    rbx = t79;

    // 0x140672384: imul rbx, rsi
    rbx = t80;

    // 0x14067238b: xor rbx, rdx
    rbx = t81;

    // 0x14067239b: xor rax, rbx
    rax = t82;

    // 0x1406723a5: sete r10b
    r10 = t83;

    // 0x1406723b3: mov rsi, r9
    rsi = v5164;

    // 0x1406723b6: mov rax, r9
    rax = v5164;

    // 0x1406723b9: xor rax, r8
    rax = t84;

    // 0x1406723bc: imul rax, r8
    rax = t85;

    // 0x1406723c0: mov rcx, rax
    rcx = v5469;

    // 0x1406723c3: shr rcx, 0x3c
    rcx = t86;

    // 0x1406723c7: mov rbx, rax
    rbx = v5469;

    // 0x1406723ca: shr rbx, 0x20
    rbx = t87;

    // 0x1406723ce: shr rbx, cl
    rbx = t88;

    // 0x1406723d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4798;

    // 0x1406723d5: mov r9, qword ptr [rbp - 0x58]
    r9 = v5145;

    // 0x1406723dd: xor rbx, rax
    rbx = t89;

    // 0x1406723e0: imul rbx, r8
    rbx = t90;

    // 0x1406723e4: xor rbx, rdx
    rbx = t91;

    // 0x1406723f4: xor rax, rbx
    rax = t92;

    // 0x1406723fe: sete r9b
    r9 = t93;

    // 0x14067240c: mov r8, rsi
    r8 = v5458;

    // 0x14067240f: mov rbx, rsi
    rbx = v5458;

    // 0x140672412: xor r8, rax
    r8 = t94;

    // 0x140672415: imul r8, rax
    r8 = t95;

    // 0x140672419: mov rcx, r8
    rcx = v5566;

    // 0x14067241c: shr rcx, 0x3c
    rcx = t96;

    // 0x140672420: mov rsi, r8
    rsi = v5566;

    // 0x140672423: shr rsi, 0x20
    rsi = t97;

    // 0x140672427: shr rsi, cl
    rsi = t98;

    // 0x14067242a: and r9d, r10d
    r9 = t99;

    // 0x140672430: xor rsi, r8
    rsi = t100;

    // 0x140672433: imul rsi, rax
    rsi = t101;

    // 0x140672437: xor rsi, rdx
    rsi = t102;

    // 0x14067243e: add r13, r14
    r13 = v5286;

    // 0x140672441: mov rax, rsi
    rax = v5621;

    // 0x140672444: sub rax, r13
    rax = t103;

    // 0x140672458: mov rcx, r12
    rcx = v5666;

    // 0x14067245f: mov rdi, r12
    rdi = v5666;

    // 0x140672473: add rdx, rax
    rdx = t104;

    // 0x140672476: mov r14, qword ptr [rbp - 0x18]
    r14 = v4718;

    // 0x140672493: mov r12, r9
    r12 = v5603;

    // 0x14067249a: add rdx, r13
    rdx = v5639;

    // 0x14067249d: mov rcx, rdi
    rcx = v5725;

    // 0x1406724ba: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3041;

    // 0x1406724c5: mov rcx, rdi
    rcx = v5799;

    // 0x1406724cc: mov r11, rdi
    r11 = v5799;

    // 0x1406724d6: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x1406724f3: lea r8, [rdx + rax]
    r8 = v5760;

    // 0x140672512: sub r11, rax
    r11 = v5901;

    // 0x140672515: sub r11, r9
    r11 = v5909;

    // 0x14067252f: mov r11, rbx
    r11 = v5557;

    // 0x140672532: xor r11, rdi
    r11 = t105;

    // 0x140672535: imul r11, rdi
    r11 = t106;

    // 0x140672539: mov rcx, r11
    rcx = v5946;

    // 0x14067253c: shr rcx, 0x3c
    rcx = t107;

    // 0x140672540: mov rbx, r11
    rbx = v5946;

    // 0x140672543: shr rbx, 0x20
    rbx = t108;

    // 0x140672547: shr rbx, cl
    rbx = t109;

    // 0x14067254a: xor rbx, r11
    rbx = t110;

    // 0x14067254d: imul rbx, rdi
    rbx = t111;

    // 0x140672551: xor rbx, qword ptr [rbp - 0xd8]
    rbx = t112;

    // 0x140672558: mov rcx, rbx
    rcx = v5986;

    // 0x14067255b: sub rcx, rdx
    rcx = t113;

    // 0x14067255e: sub rcx, rax
    rcx = v5995;

    // 0x140672561: mov r11, qword ptr [rbp - 0x50]
    r11 = v3691;

    // 0x140672569: sub rcx, r9
    rcx = v6003;

    // 0x14067256c: sub rcx, r10
    rcx = v6017;

    // 0x140672579: add rax, rcx
    rax = t114;

    // 0x140672583: add r8, r9
    r8 = v6043;

    // 0x140672586: add r8, r10
    r8 = v6051;

    // 0x140672596: mov r13, qword ptr [rbp - 0x90]
    r13 = v3801;

    // 0x1406725a1: add rcx, rax
    rcx = v6069;

    // 0x1406725a8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3991;

    // 0x1406725af: mov rax, rsi
    rax = v6102;

    // 0x1406725b2: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3950;

    // 0x1406725b9: sub rax, rdi
    rax = t115;

    // 0x1406725c9: add rdx, rax
    rdx = t116;

    // 0x1406725d6: add rcx, rdx
    rcx = t117;

    // 0x1406725dd: add rdi, rcx
    rdi = v6106;

    // 0x1406725ee: sub rdx, rdi
    rdx = t118;

    // 0x1406725f1: mov rsi, rdi
    rsi = v6147;

    // 0x1406725fe: add rdi, rdx
    rdi = t119;

    // 0x14067260e: mov r12, r15
    r12 = v5828;

    // 0x140672611: add rdx, rax
    rdx = t120;

    // 0x140672618: add rsi, rdi
    rsi = v6169;

    // 0x14067261b: sub rdx, rcx
    rdx = v6192;

    // 0x140672622: sub rdx, rdi
    rdx = v6212;

    // 0x140672628: mov rax, r8
    rax = v6230;

    // 0x14067262b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5884;

    // 0x140672633: sub rdx, rax
    rdx = v6222;

    // 0x140672640: add rcx, rdx
    rcx = t121;

    // 0x140672643: add rsi, rax
    rsi = v6204;

    // 0x140672646: sub r8, rax
    r8 = v6230;

    // 0x14067264d: add rsi, rcx
    rsi = v6264;

    // 0x140672650: sub r8, rcx
    r8 = v6272;

    // 0x140672657: add r8, rsi
    r8 = v6284;

    // 0x14067266b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3963;

    // 0x140672672: sub rdx, rax
    rdx = t122;

    // 0x14067267f: add rcx, rdx
    rcx = t123;

    // 0x140672682: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3362;

    // 0x14067268d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3422;

    // 0x1406726a9: imul rcx, rdx
    rcx = v6344;

    // 0x1406726ad: add rsi, rcx
    rsi = t124;

    // 0x1406726be: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3041;

    // 0x1406726d3: mov rdi, rsi
    rdi = v6423;

    // 0x1406726e7: mov rcx, rdi
    rcx = v6450;

    // 0x1406726ee: mov r8, rdi
    r8 = v6450;

    // 0x1406726f8: mov r10, rsi
    r10 = v6423;

    // 0x14067270c: mov rcx, r10
    rcx = v6490;

    // 0x140672713: mov r15, r10
    r15 = v6490;

    // 0x14067273f: sub rcx, rax
    rcx = v6550;

    // 0x14067275d: lea rdi, [rax + rsi]
    rdi = v6423;

    // 0x140672761: sub rcx, rax
    rcx = v6581;

    // 0x140672764: mov rsi, r11
    rsi = v6011;

    // 0x14067276b: add rdi, rdx
    rdi = v6585;

    // 0x14067276e: sub rcx, rdx
    rcx = v6587;

    // 0x14067277e: mov rdx, r13
    rdx = v6077;

    // 0x140672785: add rax, rdi
    rax = v6601;

    // 0x140672796: mov r11, r12
    r11 = v6190;

    // 0x14067279c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3976;

    // 0x1406727a3: sub rdi, rax
    rdi = t125;

    // 0x1406727b0: add rcx, rdi
    rcx = t126;

    // 0x1406727b3: mov r13, r9
    r13 = v6240;

    // 0x1406727b6: mov r12, qword ptr [rbp - 0x78]
    r12 = v5294;

    // 0x1406727ba: or r13, r12
    r13 = v6685;

    // 0x1406727bd: mov r9, qword ptr [rbp - 0x38]
    r9 = v5204;

    // 0x1406727c1: or r13, r9
    r13 = v6694;

    // 0x1406727c4: mov r8, rsi
    r8 = v6595;

    // 0x1406727c7: or r8, rdx
    r8 = v6627;

    // 0x1406727ca: or r8, r13
    r8 = v6696;

    // 0x1406727cd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5603;

    // 0x1406727d1: or r8, rdx
    r8 = v6712;

    // 0x1406727d4: or r8, qword ptr [rbp - 0x18]
    r8 = v6721;

    // 0x1406727d8: imul r8, rcx
    r8 = v6675;

    // 0x1406727e9: add rcx, r8
    rcx = t127;

    // 0x140672807: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3993;

    // 0x140672834: add r15, r9
    r15 = v6770;

    // 0x14067283a: add rdi, r14
    rdi = v6821;

    // 0x14067284e: add r15, rdi
    r15 = v6813;

    // 0x140672861: mov r12, rdx
    r12 = v6719;

    // 0x140672868: mov rcx, r15
    rcx = v6850;

    // 0x14067286e: sub rcx, rax
    rcx = v6884;

    // 0x14067287e: add r9, rdi
    r9 = v6837;

    // 0x140672881: sub r10, r9
    r10 = v6801;

    // 0x140672884: add r8, r14
    r8 = v6821;

    // 0x140672887: sub r8, rdi
    r8 = v6926;

    // 0x14067288a: sub r10, rax
    r10 = v6918;

    // 0x14067288d: sub r8, rax
    r8 = v6934;

    // 0x140672890: add rax, r15
    rax = v6850;

    // 0x140672893: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5707;

    // 0x14067289b: sub r10, rdx
    r10 = v6942;

    // 0x14067289e: sub r8, rdx
    r8 = v6950;

    // 0x1406728a1: add rax, rdx
    rax = v6958;

    // 0x1406728a4: mov r14, qword ptr [rbp - 0x50]
    r14 = v3691;

    // 0x1406728a8: mov r15, r14
    r15 = v6996;

    // 0x1406728ab: or r15, qword ptr [rbp - 0x10]
    r15 = v5884;

    // 0x1406728b3: sub r8, r10
    r8 = v6980;

    // 0x1406728b6: add rax, r10
    rax = v6988;

    // 0x1406728c6: mov r9, qword ptr [rbp - 0x90]
    r9 = v3801;

    // 0x1406728d1: add r10, r8
    r10 = v7039;

    // 0x1406728e1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4006;

    // 0x1406728e8: sub rdx, rcx
    rdx = t128;

    // 0x1406728f5: add rax, rdx
    rax = t129;

    // 0x1406728f8: or r13, r12
    r13 = v6696;

    // 0x1406728fb: or r13, rsi
    r13 = v7080;

    // 0x1406728fe: imul r13, rax
    r13 = v7072;

    // 0x14067290f: mov rdx, r8
    rdx = v7100;

    // 0x140672915: sub rdx, r13
    rdx = t130;

    // 0x140672922: add rsi, rdx
    rsi = t131;

    // 0x140672925: sub rax, r13
    rax = t132;

    // 0x140672928: add r13, rcx
    r13 = t133;

    // 0x14067292f: sub rax, rsi
    rax = v7135;

    // 0x140672932: add r13, rsi
    r13 = v7143;

    // 0x14067293f: add rcx, r13
    rcx = t134;

    // 0x140672946: mov r12, r9
    r12 = v7037;

    // 0x140672949: add rcx, rax
    rcx = v7173;

    // 0x14067294c: mov rax, qword ptr [rbp - 0xa8]
    rax = v5533;

    // 0x140672953: or rax, qword ptr [rbp - 0xb0]
    rax = t135;

    // 0x14067295a: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4019;

    // 0x140672961: mov r13, rdi
    r13 = v7204;

    // 0x140672964: mov r11, qword ptr [rbp - 0x120]
    r11 = v4047;

    // 0x14067296b: sub r13, r11
    r13 = v7206;

    // 0x14067296e: mov dl, byte ptr [rbp - 1]
    rdx = t136;

    // 0x140672971: mov r14, qword ptr [rbp - 0x140]
    r14 = v3839;

    // 0x14067297b: or rax, qword ptr [rbp - 0xb8]
    rax = t137;

    // 0x140672982: setne al
    rax = t138;

    // 0x140672985: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4696;

    // 0x140672993: or al, dl
    rax = t139;

    // 0x14067299c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x1406729a3: mov r9, qword ptr [rbp - 0x20]
    r9 = v6083;

    // 0x1406729aa: mov r9, qword ptr [rbp - 0x60]
    r9 = v6304;

    // 0x1406729b2: mov r9, qword ptr [rbp - 0x28]
    r9 = v6402;

    // 0x1406729ba: mov r9, qword ptr [rbp - 0x40]
    r9 = v6633;

    // 0x1406729c2: mov r9, qword ptr [rbp - 0x130]
    r9 = v3907;

    // 0x1406729cd: mov r9, qword ptr [rbp - 0x68]
    r9 = v6749;

    // 0x1406729df: mov r9, qword ptr [rbp - 0x138]
    r9 = v3922;

    // 0x1406729f4: mov r9, rsi
    r9 = v7261;

    // 0x1406729f7: setne cl
    rcx = t140;

    // 0x1406729fa: or cl, dl
    rcx = t140;

    // 0x1406729ff: movzx eax, al
    rax = t141;

    // 0x140672a02: and eax, ecx
    rax = t142;

    // 0x140672a08: and ecx, eax
    rcx = t143;

    // 0x140672a0a: or rcx, r15
    rcx = v7404;

    // 0x140672a0d: imul rcx, r13
    rcx = t144;

    // 0x140672a1b: imul rdx, rdi
    rdx = t145;

    // 0x140672a1f: sub rdx, r11
    rdx = v7424;

    // 0x140672a22: sub rdx, rcx
    rdx = t146;

    // 0x140672a29: add rdx, rcx
    rdx = v7418;

    // 0x140672a2c: add rdx, r11
    rdx = v7448;

    // 0x140672a2f: mov r13, r9
    r13 = v7376;

    // 0x140672a43: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x140672a4a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x140672a4e: sub rsi, rcx
    rsi = t147;

    // 0x140672a5b: add rdx, rsi
    rdx = t148;

    // 0x140672a5e: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7500;

    // 0x140672a70: add rsi, rdx
    rsi = t149;

    // 0x140672a87: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4032;

    // 0x140672a8e: sub rsi, rdx
    rsi = t150;

    // 0x140672a9b: add rcx, rsi
    rcx = t151;

    // 0x140672a9e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5884;

    // 0x140672aa2: or rax, r10
    rax = v7394;

    // 0x140672aa5: imul rax, rcx
    rax = t152;

    // 0x140672aac: sub r8, rax
    r8 = t153;

    // 0x140672ab9: add rsi, r8
    rsi = t154;

    // 0x140672abc: sub rcx, rax
    rcx = t155;

    // 0x140672abf: add rax, rdx
    rax = t156;

    // 0x140672ac7: sub rcx, rsi
    rcx = v7609;

    // 0x140672aca: add rax, rsi
    rax = v7617;

    // 0x140672ad7: add rdx, rax
    rdx = t157;

    // 0x140672ade: add rdx, rcx
    rdx = v7647;

    // 0x140672af9: mov r9, qword ptr [rbp - 0x38]
    r9 = v5204;

    // 0x140672afd: imul rdx, r9
    rdx = v7680;

    // 0x140672b01: mov r11, qword ptr [rbp - 0x88]
    r11 = v3991;

    // 0x140672b19: mov r8, qword ptr [rbp - 0x78]
    r8 = v5294;

    // 0x140672b21: add rdx, rax
    rdx = v7690;

    // 0x140672b24: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5621;

    // 0x140672b28: sub rsi, rdx
    rsi = t158;

    // 0x140672b35: add rdi, rsi
    rdi = t159;

    // 0x140672b38: mov r15, qword ptr [rbp - 0x30]
    r15 = v5603;

    // 0x140672b40: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5725;

    // 0x140672b4a: sub rdx, rax
    rdx = v7750;

    // 0x140672b4d: sub rdx, rdi
    rdx = v7758;

    // 0x140672b61: add rdx, rcx
    rdx = v7696;

    // 0x140672b64: sub rbx, rcx
    rbx = t160;

    // 0x140672b67: sub rbx, rax
    rbx = v7794;

    // 0x140672b6a: sub rbx, rdi
    rbx = v7802;

    // 0x140672b6d: mov r14, qword ptr [rbp - 0x18]
    r14 = v5707;

    // 0x140672b75: add rdx, rsi
    rdx = v7786;

    // 0x140672b78: sub rbx, rsi
    rbx = v7810;

    // 0x140672b8c: sub rbx, rax
    rbx = v7832;

    // 0x140672b99: add rcx, rbx
    rcx = t161;

    // 0x140672ba7: add rdx, rax
    rdx = v7872;

    // 0x140672bb7: add rax, rcx
    rax = v7894;

    // 0x140672bcb: imul rax, r9
    rax = v7921;

    // 0x140672bd9: imul rcx, r9
    rcx = v7927;

    // 0x140672bee: sub rcx, rdx
    rcx = v7929;

    // 0x140672c02: sub rcx, rsi
    rcx = v7947;

    // 0x140672c17: sub rcx, rdi
    rcx = v7969;

    // 0x140672c2b: sub rcx, r9
    rcx = v7985;

    // 0x140672c40: sub rcx, r10
    rcx = v8007;

    // 0x140672c4d: add rax, rdx
    rax = v8049;

    // 0x140672c50: add rax, rsi
    rax = v8057;

    // 0x140672c53: add rax, rdi
    rax = v8065;

    // 0x140672c56: add rax, r9
    rax = v8073;

    // 0x140672c59: add rax, r10
    rax = v8081;

    // 0x140672c5c: add rax, rcx
    rax = v8089;

    // 0x140672c70: mov r12, r13
    r12 = v7464;

    // 0x140672c7a: pop rbp
    rbp = v2057;

    // 0x140418d85: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7902;

    // 0x141251de4: mov rax, qword ptr [r12]
    rax = v7263;

    // 0x14118fd11: mov rbp, rsp
    rbp = v8206;

    // 0x14118fd1b: mov r11, r12
    r11 = v8123;

    // 0x14118fd1e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14118fd26: mov r9, qword ptr [r12 + 0x198]
    r9 = v8167;

    // 0x14118fd51: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7043;

    // 0x14118fd9d: imul rsi, rcx
    rsi = v8339;

    // 0x14118fdb7: mov r10, rdx
    r10 = v8379;

    // 0x14118fde8: add rdi, rdx
    rdi = v8441;

    // 0x14118fdfc: mov rdi, r8
    rdi = v8273;

    // 0x14118fe0d: mov rax, rdi
    rax = v8472;

    // 0x14118fe13: mov rcx, rax
    rcx = v8483;

    // 0x14118fe16: mov rax, r8
    rax = v8273;

    // 0x14118fe39: mov rax, rsi
    rax = v8503;

    // 0x14118fe42: add rax, rcx
    rax = v8488;

    // 0x14118fe6e: mov r8, rax
    r8 = v8554;

    // 0x14118fe75: mov r10, rax
    r10 = v8554;

    // 0x14118febc: mov r12, rax
    r12 = v8554;

    // 0x14118fec3: mov r14, rax
    r14 = v8554;

    // 0x14118ff16: mov rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x14118ff1d: mov r15, r11
    r15 = v8228;

    // 0x14118ff51: mov r14, qword ptr [rbp - 0x10]
    r14 = v8232;

    // 0x14118ff5e: mov r11, rsi
    r11 = v8976;

    // 0x14118ff7c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8273;

    // 0x14118ff80: mov rsi, rdx
    rsi = v9035;

    // 0x14118ff83: xor rsi, rax
    rsi = v9033;

    // 0x14118ff8a: mov rcx, rsi
    rcx = v9046;

    // 0x14118ff91: mov r9, rsi
    r9 = v9046;

    // 0x14118ffa5: mov r8, rdx
    r8 = v9035;

    // 0x14118ffa8: mov r12, rdx
    r12 = v9035;

    // 0x14118ffab: xor r8, rdi
    r8 = v9075;

    // 0x14118ffb2: mov rcx, r8
    rcx = v9088;

    // 0x14118ffb9: mov rdx, r8
    rdx = v9088;

    // 0x14118ffdb: mov rsi, r12
    rsi = v9079;

    // 0x14118ffde: xor rsi, rax
    rsi = v9139;

    // 0x14118ffe5: mov rcx, rsi
    rcx = v9150;

    // 0x14118ffec: mov r8, rsi
    r8 = v9150;

    // 0x141190002: add r10, r11
    r10 = v9010;

    // 0x141190041: mov r8, r12
    r8 = v9079;

    // 0x141190044: xor r8, rsi
    r8 = v9261;

    // 0x14119004b: mov rcx, r8
    rcx = v9272;

    // 0x141190052: mov r9, r8
    r9 = v9272;

    // 0x14119008a: mov r8, r12
    r8 = v9079;

    // 0x14119008d: xor r8, rdi
    r8 = v9348;

    // 0x141190094: mov rcx, r8
    rcx = v9359;

    // 0x14119009b: mov r9, r8
    r9 = v9359;

    // 0x1411900ca: mov r10, rcx
    r10 = v9424;

    // 0x1411900de: mov rdi, r12
    rdi = v9079;

    // 0x1411900e1: xor rdi, rsi
    rdi = v9444;

    // 0x1411900e8: mov rcx, rdi
    rcx = v9455;

    // 0x1411900ef: mov rdx, rdi
    rdx = v9455;

    // 0x141190106: mov r9, r12
    r9 = v9079;

    // 0x141190109: xor r9, r8
    r9 = v9491;

    // 0x141190110: mov rcx, r9
    rcx = v9502;

    // 0x141190117: mov rdi, r9
    rdi = v9502;

    // 0x141190139: mov r8, r12
    r8 = v9079;

    // 0x14119013c: xor r8, rsi
    r8 = v9553;

    // 0x141190143: mov rcx, r8
    rcx = v9564;

    // 0x14119014a: mov r9, r8
    r9 = v9564;

    // 0x14119017f: mov r11, r14
    r11 = v8985;

    // 0x141190196: sub rsi, rax
    rsi = v9657;

    // 0x1411901b2: mov r10, r12
    r10 = v9079;

    // 0x1411901b5: xor r10, r9
    r10 = v9691;

    // 0x1411901bc: mov rcx, r10
    rcx = v9702;

    // 0x1411901c3: mov r14, r10
    r14 = v9702;

    // 0x1411901f0: mov r14, rcx
    r14 = v9783;

    // 0x1411901fd: mov r9, r12
    r9 = v9079;

    // 0x141190200: xor r9, rdi
    r9 = v9787;

    // 0x141190207: mov rcx, r9
    rcx = v9798;

    // 0x14119020e: mov r10, r9
    r10 = v9798;

    // 0x14119022c: add rsi, rax
    rsi = v9629;

    // 0x14119022f: sub r10, rsi
    r10 = v9858;

    // 0x141190243: add rax, rsi
    rax = v9865;

    // 0x141190246: mov rdx, qword ptr [r15 + 0x50]
    rdx = v7315;

    // 0x141190254: mov rbx, rdx
    rbx = v9903;

    // 0x141190257: xor rbx, rdi
    rbx = t162;

    // 0x14119025a: imul rbx, rdi
    rbx = t163;

    // 0x14119025e: mov rcx, rbx
    rcx = v9916;

    // 0x141190261: shr rcx, 0x3c
    rcx = t164;

    // 0x141190265: mov r9, rbx
    r9 = v9916;

    // 0x141190268: shr r9, 0x20
    r9 = t165;

    // 0x14119026c: shr r9, cl
    r9 = t166;

    // 0x141190279: mov r14, rdx
    r14 = v9903;

    // 0x14119027c: xor r14, r10
    r14 = t167;

    // 0x14119027f: imul r14, r10
    r14 = t168;

    // 0x141190283: mov rcx, r14
    rcx = v9956;

    // 0x141190286: shr rcx, 0x3c
    rcx = t169;

    // 0x14119028a: mov rsi, r14
    rsi = v9956;

    // 0x14119028d: shr rsi, 0x20
    rsi = t170;

    // 0x141190291: shr rsi, cl
    rsi = t171;

    // 0x141190294: xor r9, rbx
    r9 = t172;

    // 0x141190297: imul r9, rdi
    r9 = t173;

    // 0x14119029b: xor rsi, r14
    rsi = t174;

    // 0x14119029e: imul rsi, r10
    rsi = t175;

    // 0x1411902a2: xor r9, rsi
    r9 = t176;

    // 0x1411902af: xor rdi, r9
    rdi = t177;

    // 0x1411902bc: mov r10, rdx
    r10 = v9903;

    // 0x1411902bf: xor r10, r9
    r10 = t178;

    // 0x1411902c2: imul r10, r9
    r10 = t179;

    // 0x1411902c6: mov rcx, r10
    rcx = v10034;

    // 0x1411902c9: shr rcx, 0x3c
    rcx = t180;

    // 0x1411902cd: mov rbx, r10
    rbx = v10034;

    // 0x1411902d0: shr rbx, 0x20
    rbx = t181;

    // 0x1411902d4: shr rbx, cl
    rbx = t182;

    // 0x1411902d7: xor rbx, r10
    rbx = t183;

    // 0x1411902da: imul rbx, r9
    rbx = t184;

    // 0x1411902de: xor rbx, rsi
    rbx = t185;

    // 0x1411902eb: xor r14, rbx
    r14 = t186;

    // 0x1411902f8: mov r10, rdx
    r10 = v9903;

    // 0x1411902fb: xor r10, r9
    r10 = t187;

    // 0x1411902fe: imul r10, r9
    r10 = t188;

    // 0x141190302: mov rcx, r10
    rcx = v10101;

    // 0x141190305: shr rcx, 0x3c
    rcx = t189;

    // 0x141190309: mov rbx, r10
    rbx = v10101;

    // 0x14119030c: shr rbx, 0x20
    rbx = t190;

    // 0x141190310: shr rbx, cl
    rbx = t191;

    // 0x141190313: or r14, rdi
    r14 = t192;

    // 0x141190316: xor rbx, r10
    rbx = t193;

    // 0x141190319: imul rbx, r9
    rbx = t194;

    // 0x14119031d: xor rbx, rsi
    rbx = t195;

    // 0x14119032a: xor rcx, rbx
    rcx = t196;

    // 0x141190330: mov r8, qword ptr [rbp - 0x48]
    r8 = v8260;

    // 0x141190337: mov r9, rax
    r9 = v9895;

    // 0x141190344: mov rbx, r9
    rbx = v10177;

    // 0x14119034d: or rcx, r14
    rcx = t197;

    // 0x141190350: sete dil
    rdi = t198;

    // 0x141190361: xor rdx, rdi
    rdx = t199;

    // 0x141190364: imul rdx, rdi
    rdx = t200;

    // 0x141190368: mov rcx, rdx
    rcx = v10236;

    // 0x14119036b: shr rcx, 0x3c
    rcx = t201;

    // 0x14119036f: mov r10, rdx
    r10 = v10236;

    // 0x141190372: shr r10, 0x20
    r10 = t202;

    // 0x141190376: shr r10, cl
    r10 = t203;

    // 0x141190379: xor r10, rdx
    r10 = t204;

    // 0x14119037c: imul r10, rdi
    r10 = t205;

    // 0x141190380: xor r10, rsi
    r10 = t206;

    // 0x141190383: sub r10, rax
    r10 = v10276;

    // 0x141190386: sub r10, rbx
    r10 = v10283;

    // 0x141190393: add rdx, r10
    rdx = t207;

    // 0x1411903a2: sub r9, rsi
    r9 = v10177;

    // 0x1411903af: add rdi, r9
    rdi = v10334;

    // 0x1411903bc: mov r11, r12
    r11 = v9079;

    // 0x1411903bf: xor r12, r15
    r12 = v10344;

    // 0x1411903c6: mov rcx, r12
    rcx = v10355;

    // 0x1411903cd: mov r14, r12
    r14 = v10355;

    // 0x1411903e1: mov r13, r11
    r13 = v10346;

    // 0x1411903e4: xor r13, r10
    r13 = v10384;

    // 0x1411903eb: mov rcx, r13
    rcx = v10395;

    // 0x1411903f2: mov r9, r13
    r9 = v10395;

    // 0x141190424: mov r14, r11
    r14 = v10346;

    // 0x141190427: xor r14, r10
    r14 = v10462;

    // 0x14119042e: mov rcx, r14
    rcx = v10473;

    // 0x141190435: mov r12, r14
    r12 = v10473;

    // 0x141190456: mov r13, qword ptr [rbp - 0x10]
    r13 = v8232;

    // 0x14119045d: mov r14, qword ptr [rbp - 0x18]
    r14 = v8379;

    // 0x141190484: mov r15, r11
    r15 = v10346;

    // 0x141190487: xor r15, r14
    r15 = v10575;

    // 0x14119048e: mov rcx, r15
    rcx = v10586;

    // 0x141190495: mov r12, r15
    r12 = v10586;

    // 0x1411904c7: mov r15, r14
    r15 = v10649;

    // 0x1411904d4: mov r14, r11
    r14 = v10346;

    // 0x1411904d7: xor r14, r10
    r14 = v10658;

    // 0x1411904de: mov rcx, r14
    rcx = v10669;

    // 0x1411904e5: mov r12, r14
    r12 = v10669;

    // 0x1411904fd: mov rcx, r12
    rcx = v10709;

    // 0x141190500: sub rcx, rax
    rcx = v10727;

    // 0x141190503: sub rcx, rbx
    rcx = v10729;

    // 0x141190506: sub rcx, rdx
    rcx = v10737;

    // 0x141190509: sub rcx, rdi
    rcx = v10745;

    // 0x141190519: mov r9, qword ptr [rbp - 0x60]
    r9 = v8228;

    // 0x14119051d: mov rcx, qword ptr [r9]
    rcx = v8146;

    // 0x141190527: add rax, rcx
    rax = v10773;

    // 0x14119052a: add rax, rsi
    rax = v10786;

    // 0x14119052d: add rax, rdi
    rax = v10794;

    // 0x141190548: add rcx, rdx
    rcx = v10812;

    // 0x141190552: mov rdi, r13
    rdi = v10529;

    // 0x141190559: mov rdx, qword ptr [r9 + 8]
    rdx = v7276;

    // 0x14119055d: mov r10, qword ptr [rbp - 0x38]
    r10 = v8554;

    // 0x141190561: sub rdx, r10
    rdx = v10860;

    // 0x141190564: mov rax, r8
    rax = v10220;

    // 0x141190567: or rax, qword ptr [rbp - 0x70]
    rax = v10185;

    // 0x141190572: mov r8, qword ptr [rbp - 0x20]
    r8 = v9765;

    // 0x141190585: mov rsi, rax
    rsi = v10874;

    // 0x141190588: or rsi, rcx
    rsi = v10915;

    // 0x14119058b: imul rsi, rdx
    rsi = v10864;

    // 0x14119059c: sub rdx, r10
    rdx = v10932;

    // 0x14119059f: lea rdi, [rsi + r10]
    rdi = v10926;

    // 0x1411905a3: sub rdx, rsi
    rdx = t208;

    // 0x1411905b0: add rsi, rdx
    rsi = t209;

    // 0x1411905b3: or r15, qword ptr [rbp - 0x68]
    r15 = v10542;

    // 0x1411905bb: add rsi, rdi
    rsi = v10947;

    // 0x1411905cf: mov rsi, qword ptr [r9 + 0x30]
    rsi = v7289;

    // 0x1411905d3: sub rdx, rsi
    rdx = t210;

    // 0x1411905e0: add r8, rdx
    r8 = t211;

    // 0x1411905e7: add r8, rsi
    r8 = v11006;

    // 0x1411905ee: mov rsi, qword ptr [r9 + 0x88]
    rsi = v7328;

    // 0x1411905f5: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x1411905fc: mov r12, r9
    r12 = v10771;

    // 0x1411905ff: sub rsi, rdx
    rsi = t212;

    // 0x14119060a: add rsi, rdx
    rsi = v11051;

    // 0x141190611: or rax, r15
    rax = v10967;

    // 0x141190614: or rax, rcx
    rax = v10915;

    // 0x141190617: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8976;

    // 0x14119061e: imul r11, rax
    r11 = v11113;

    // 0x141190629: mov r14, qword ptr [r9 + 0x100]
    r14 = v7187;

    // 0x14119063a: mov rax, r14
    rax = v11144;

    // 0x14119063d: imul rax, r10
    rax = t213;

    // 0x141190641: mov r11, qword ptr [rbp - 0x88]
    r11 = v9424;

    // 0x141190648: or r11, qword ptr [rbp - 0x80]
    r11 = v9644;

    // 0x14119064c: or r11, qword ptr [rbp - 0x78]
    r11 = v9829;

    // 0x14119066e: add r11, rax
    r11 = v11150;

    // 0x141190675: imul rax, r14
    rax = t214;

    // 0x141190679: add rax, rcx
    rax = v11207;

    // 0x141190683: mov rsi, qword ptr [r9 + 0x48]
    rsi = v7302;

    // 0x1411906af: mov rdx, rsi
    rdx = v11230;

    // 0x1411906c0: mov rdi, rsi
    rdi = v11230;

    // 0x1411906d7: mov r15, qword ptr [r12 + 0x158]
    r15 = v7522;

    // 0x1411906e6: mov r15, qword ptr [r12 + 0x170]
    r15 = v7659;

    // 0x1411906ff: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8449;

    // 0x141190706: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9194;

    // 0x141190733: mov rcx, rsi
    rcx = v11230;

    // 0x141190761: mov r15, qword ptr [rbp - 0x60]
    r15 = v8228;

    // 0x141190765: mov r13, qword ptr [rbp - 0xa8]
    r13 = v10835;

    // 0x14119076f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10978;

    // 0x141190777: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11030;

    // 0x14119077f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11078;

    // 0x14119078a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11125;

    // 0x1411907b9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11211;

    // 0x1411907c0: add r10, rcx
    r10 = t215;

    // 0x1411907c3: add rax, rcx
    rax = t216;

    // 0x1411907c6: imul rbx, r14
    rbx = t217;

    // 0x1411907ca: add rbx, qword ptr [rbp - 0x30]
    rbx = v11690;

    // 0x1411907ce: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10185;

    // 0x1411907d6: add r11, r10
    r11 = v11197;

    // 0x1411907d9: sub rax, r10
    rax = v11682;

    // 0x1411907dc: sub rbx, r10
    rbx = v11694;

    // 0x1411907df: mov r12, qword ptr [rbp - 0x48]
    r12 = v10220;

    // 0x1411907e7: add r11, rax
    r11 = v11708;

    // 0x1411907ea: sub rbx, rax
    rbx = v11724;

    // 0x1411907ed: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10967;

    // 0x1411907f5: add rbx, r11
    rbx = v11738;

    // 0x1411907ff: mov rax, qword ptr [rbp - 0x58]
    rax = v8273;

    // 0x141190803: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11360;

    // 0x14119080a: sub rax, rdx
    rax = t218;

    // 0x141190811: add rax, rdx
    rax = v11781;

    // 0x14119081b: mov rax, qword ptr [rbp - 0xa0]
    rax = v11373;

    // 0x141190822: sub r14, rax
    r14 = t219;

    // 0x141190829: add r14, rax
    r14 = v11814;

    // 0x14119083d: mov r10, qword ptr [rbp - 0x88]
    r10 = v9424;

    // 0x141190852: add rax, rcx
    rax = v11855;

    // 0x14119085a: sub rcx, rax
    rcx = v11851;

    // 0x141190867: add rdx, rcx
    rdx = v11877;

    // 0x14119086f: sub rcx, rdx
    rcx = v11869;

    // 0x141190872: mov rdi, rcx
    rdi = v11891;

    // 0x141190895: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9213;

    // 0x1411908a3: imul r8, rsi
    r8 = v11936;

    // 0x1411908a7: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8918;

    // 0x1411908ae: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10709;

    // 0x1411908bb: mov rbx, rsi
    rbx = v11970;

    // 0x1411908e2: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10656;

    // 0x1411908ed: add r8, rsi
    r8 = v12008;

    // 0x141190905: sub rcx, rdi
    rcx = v11891;

    // 0x141190912: add r8, rcx
    r8 = v12055;

    // 0x141190919: sub rcx, r8
    rcx = v12047;

    // 0x141190926: add r9, rcx
    r9 = v12077;

    // 0x14119092e: sub rcx, r9
    rcx = v12069;

    // 0x14119093b: add r10, rcx
    r10 = v12099;

    // 0x141190942: add rsi, r11
    rsi = v11950;

    // 0x141190945: add rsi, rax
    rsi = v12113;

    // 0x141190948: add rsi, rdx
    rsi = v12121;

    // 0x14119094b: add rsi, rdi
    rsi = v12129;

    // 0x14119094e: add rsi, r8
    rsi = v12137;

    // 0x141190951: add rsi, r9
    rsi = v12145;

    // 0x141190954: add rsi, r10
    rsi = v12153;

    // 0x141190967: mov r12, r15
    r12 = v11554;

    // 0x141190971: pop rbp
    rbp = v8137;

    // 0x141434dab: mov rbp, rsp
    rbp = v12202;

    // 0x141434db5: mov r15, r12
    r15 = v12187;

    // 0x141434db8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141434dc0: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141434dcf: mov r13, qword ptr [r12 + 0xf0]
    r13 = v11608;

    // 0x141434dd7: mov r14, qword ptr [r12 + 0x198]
    r14 = v12022;

    // 0x141434e29: imul rsi, rax
    rsi = v12307;

    // 0x141434e65: add rbx, rsi
    rbx = v12315;

    // 0x141434e7a: mov r12, rdx
    r12 = v12402;

    // 0x141434ebf: add rdx, rsi
    rdx = v12467;

    // 0x141434ed0: mov rsi, r13
    rsi = v12241;

    // 0x141434ed3: xor rsi, rdx
    rsi = v12494;

    // 0x141434eda: mov rcx, rsi
    rcx = v12505;

    // 0x141434ee1: mov r8, rsi
    r8 = v12505;

    // 0x141434ef5: mov r9, r13
    r9 = v12241;

    // 0x141434ef8: xor r9, rdi
    r9 = v12534;

    // 0x141434eff: mov rcx, r9
    rcx = v12545;

    // 0x141434f06: mov r10, r9
    r10 = v12545;

    // 0x141434f66: mov rsi, r13
    rsi = v12241;

    // 0x141434f69: xor rsi, rdx
    rsi = v12687;

    // 0x141434f70: mov rcx, rsi
    rcx = v12709;

    // 0x141434f77: mov rdi, rsi
    rdi = v12709;

    // 0x141434faf: mov rdi, r13
    rdi = v12241;

    // 0x141434fb2: xor rdi, rsi
    rdi = v12796;

    // 0x141434fb9: mov rcx, rdi
    rcx = v12807;

    // 0x141434fc0: mov rdx, rdi
    rdx = v12807;

    // 0x141434fd1: mov rcx, qword ptr [r15 + 0x50]
    rcx = v7315;

    // 0x141434fdf: mov r10, rcx
    r10 = v12847;

    // 0x141434fe2: mov rdi, rcx
    rdi = v12847;

    // 0x141434fe5: xor r10, rsi
    r10 = t220;

    // 0x141434fe8: imul r10, rsi
    r10 = t221;

    // 0x141434fec: mov rcx, r10
    rcx = v12862;

    // 0x141434fef: shr rcx, 0x3c
    rcx = t222;

    // 0x141434ff3: mov r9, r10
    r9 = v12862;

    // 0x141434ff6: shr r9, 0x20
    r9 = t223;

    // 0x141434ffa: shr r9, cl
    r9 = t224;

    // 0x141434ffd: xor r9, r10
    r9 = t225;

    // 0x14143500a: mov r13, rdi
    r13 = v12853;

    // 0x14143500d: xor r13, rbx
    r13 = t226;

    // 0x141435010: imul r13, rbx
    r13 = t227;

    // 0x141435014: mov rcx, r13
    rcx = v12909;

    // 0x141435017: shr rcx, 0x3c
    rcx = t228;

    // 0x14143501b: mov r10, r13
    r10 = v12909;

    // 0x14143501e: shr r10, 0x20
    r10 = t229;

    // 0x141435022: shr r10, cl
    r10 = t230;

    // 0x141435025: imul r9, rsi
    r9 = t231;

    // 0x141435029: xor r10, r13
    r10 = t232;

    // 0x14143502c: imul r10, rbx
    r10 = t233;

    // 0x141435030: xor r10, r9
    r10 = t234;

    // 0x14143503d: mov rbx, rdi
    rbx = v12853;

    // 0x141435044: xor rbx, rsi
    rbx = t235;

    // 0x141435047: imul rbx, rsi
    rbx = t236;

    // 0x14143504b: mov rcx, rbx
    rcx = v12982;

    // 0x14143504e: shr rcx, 0x3c
    rcx = t237;

    // 0x141435052: mov r13, rbx
    r13 = v12982;

    // 0x141435055: shr r13, 0x20
    r13 = t238;

    // 0x141435059: shr r13, cl
    r13 = t239;

    // 0x141435066: xor rcx, r10
    rcx = t240;

    // 0x141435069: xor r13, rbx
    r13 = t241;

    // 0x14143506c: imul r13, rsi
    r13 = t242;

    // 0x141435070: xor r13, r9
    r13 = t243;

    // 0x14143507d: xor rsi, r13
    rsi = t244;

    // 0x141435080: or rsi, rcx
    rsi = t245;

    // 0x14143508d: mov rbx, rdi
    rbx = v12853;

    // 0x141435090: xor rbx, r10
    rbx = t246;

    // 0x141435093: imul rbx, r10
    rbx = t247;

    // 0x141435097: mov rcx, rbx
    rcx = v13065;

    // 0x14143509a: shr rcx, 0x3c
    rcx = t248;

    // 0x14143509e: mov r13, rbx
    r13 = v13065;

    // 0x1414350a1: shr r13, 0x20
    r13 = t249;

    // 0x1414350a5: shr r13, cl
    r13 = t250;

    // 0x1414350a8: xor r13, rbx
    r13 = t251;

    // 0x1414350ab: imul r13, r10
    r13 = t252;

    // 0x1414350af: xor r13, r9
    r13 = t253;

    // 0x1414350bc: xor rcx, r13
    rcx = t254;

    // 0x1414350c5: or rcx, rsi
    rcx = t255;

    // 0x1414350c8: sete r10b
    r10 = t256;

    // 0x1414350cc: mov rsi, r10
    rsi = v13142;

    // 0x1414350f5: mov r10, r14
    r10 = v12243;

    // 0x141435101: and esi, eax
    rsi = t257;

    // 0x141435107: mov rax, qword ptr [r15 + 0x88]
    rax = v7328;

    // 0x141435118: mov r13, rax
    r13 = v13241;

    // 0x14143511b: mov r15, rax
    r15 = v13241;

    // 0x14143511e: xor r13, rbx
    r13 = t258;

    // 0x141435121: imul r13, rbx
    r13 = t259;

    // 0x141435125: mov rcx, r13
    rcx = v13256;

    // 0x141435128: shr rcx, 0x3c
    rcx = t260;

    // 0x14143512c: mov rax, r13
    rax = v13256;

    // 0x14143512f: shr rax, 0x20
    rax = t261;

    // 0x141435133: shr rax, cl
    rax = t262;

    // 0x141435140: mov rsi, r15
    rsi = v13247;

    // 0x141435143: xor rsi, rdx
    rsi = t263;

    // 0x141435146: imul rsi, rdx
    rsi = t264;

    // 0x14143514a: mov rcx, rsi
    rcx = v13296;

    // 0x14143514d: shr rcx, 0x3c
    rcx = t265;

    // 0x141435151: mov r14, rsi
    r14 = v13296;

    // 0x141435154: shr r14, 0x20
    r14 = t266;

    // 0x141435158: shr r14, cl
    r14 = t267;

    // 0x14143515b: xor rax, r13
    rax = t268;

    // 0x14143515e: imul rax, rbx
    rax = t269;

    // 0x141435162: xor r14, rsi
    r14 = t270;

    // 0x141435165: imul r14, rdx
    r14 = t271;

    // 0x141435169: xor rax, r14
    rax = t272;

    // 0x141435176: xor rdx, rax
    rdx = t273;

    // 0x141435183: mov rdi, r15
    rdi = v13247;

    // 0x14143518a: mov rsi, r15
    rsi = v13247;

    // 0x14143518d: xor rsi, rax
    rsi = t274;

    // 0x141435190: imul rsi, rax
    rsi = t275;

    // 0x141435194: mov rcx, rsi
    rcx = v13387;

    // 0x141435197: shr rcx, 0x3c
    rcx = t276;

    // 0x14143519b: mov rbx, rsi
    rbx = v13387;

    // 0x14143519e: shr rbx, 0x20
    rbx = t277;

    // 0x1414351a2: shr rbx, cl
    rbx = t278;

    // 0x1414351a5: xor rbx, rsi
    rbx = t279;

    // 0x1414351a8: imul rbx, rax
    rbx = t280;

    // 0x1414351ac: xor rbx, r14
    rbx = t281;

    // 0x1414351b9: xor rax, rbx
    rax = t282;

    // 0x1414351bf: mov rbx, r10
    rbx = v13200;

    // 0x1414351cc: or rax, rdx
    rax = t283;

    // 0x1414351cf: sete al
    rax = t284;

    // 0x1414351dc: mov rsi, rdi
    rsi = v13365;

    // 0x1414351df: xor rsi, rdx
    rsi = t285;

    // 0x1414351e2: imul rsi, rdx
    rsi = t286;

    // 0x1414351e6: mov rcx, rsi
    rcx = v13485;

    // 0x1414351e9: shr rcx, 0x3c
    rcx = t287;

    // 0x1414351ed: mov r13, rsi
    r13 = v13485;

    // 0x1414351f0: shr r13, 0x20
    r13 = t288;

    // 0x1414351f4: shr r13, cl
    r13 = t289;

    // 0x1414351f7: and al, r11b
    rax = t290;

    // 0x1414351fa: xor r13, rsi
    r13 = t291;

    // 0x1414351fd: imul r13, rdx
    r13 = t292;

    // 0x141435201: xor r13, r14
    r13 = t293;

    // 0x141435216: sete cl
    rcx = t294;

    // 0x14143522c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12241;

    // 0x141435230: mov rdx, rdi
    rdx = v13575;

    // 0x141435233: xor rdx, r11
    rdx = v13573;

    // 0x14143523a: mov rcx, rdx
    rcx = v13586;

    // 0x141435241: mov r10, rdx
    r10 = v13586;

    // 0x141435258: mov rsi, rdi
    rsi = v13575;

    // 0x14143525b: xor rsi, rdx
    rsi = v13622;

    // 0x141435262: mov rcx, rsi
    rcx = v13633;

    // 0x141435269: mov r13, rsi
    r13 = v13633;

    // 0x14143528b: mov rsi, rdi
    rsi = v13575;

    // 0x14143528e: xor rsi, rdx
    rsi = v13684;

    // 0x141435295: mov rcx, rsi
    rcx = v13695;

    // 0x14143529c: mov r11, rsi
    r11 = v13695;

    // 0x1414352ca: mov rax, qword ptr [rbp - 0x10]
    rax = v12402;

    // 0x1414352e6: mov rax, rdi
    rax = v13575;

    // 0x1414352e9: xor rax, rsi
    rax = v13787;

    // 0x1414352f0: mov rcx, rax
    rcx = v13798;

    // 0x1414352f7: mov r13, rax
    r13 = v13798;

    // 0x14143532a: mov rax, qword ptr [rbp - 0x40]
    rax = v12674;

    // 0x141435332: or r12, rax
    r12 = v13198;

    // 0x141435335: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13223;

    // 0x141435339: mov r13, qword ptr [rbp - 0x30]
    r13 = v13204;

    // 0x14143533d: or rdx, r13
    rdx = t295;

    // 0x141435353: mov rcx, rbx
    rcx = v13917;

    // 0x141435356: mov r11, rbx
    r11 = v13917;

    // 0x14143535d: or rcx, rax
    rcx = v13919;

    // 0x141435360: or rcx, qword ptr [rbp - 0x58]
    rcx = v13555;

    // 0x14143536b: mov rax, rdx
    rax = v13899;

    // 0x14143536e: or rax, rcx
    rax = v13972;

    // 0x141435371: or rax, r12
    rax = t296;

    // 0x14143537b: or rax, rsi
    rax = v13981;

    // 0x141435388: imul rcx, rax
    rcx = t297;

    // 0x141435396: add rax, rcx
    rax = t298;

    // 0x141435399: mov r15, rax
    r15 = v14014;

    // 0x1414353a6: xor rdi, rax
    rdi = v14024;

    // 0x1414353ad: mov rcx, rdi
    rcx = v14033;

    // 0x1414353b4: mov rbx, rdi
    rbx = v14033;

    // 0x1414353cf: mov rax, qword ptr [rbp - 0x18]
    rax = v12224;

    // 0x1414353d3: imul r15, qword ptr [rax + 0x48]
    r15 = t299;

    // 0x1414353ee: mov rax, qword ptr [rbp - 0x20]
    rax = v12765;

    // 0x141435403: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12853;

    // 0x141435407: xor rsi, rax
    rsi = t300;

    // 0x14143540a: imul rsi, rax
    rsi = t301;

    // 0x14143540e: mov rcx, rsi
    rcx = v14147;

    // 0x141435411: shr rcx, 0x3c
    rcx = t302;

    // 0x141435415: mov rdx, rsi
    rdx = v14147;

    // 0x141435418: shr rdx, 0x20
    rdx = t303;

    // 0x14143541c: shr rdx, cl
    rdx = t304;

    // 0x14143541f: mov r15, qword ptr [rbp - 0x50]
    r15 = v13185;

    // 0x141435426: xor rdx, rsi
    rdx = t305;

    // 0x141435429: imul rdx, rax
    rdx = t306;

    // 0x14143542d: xor rdx, r9
    rdx = t307;

    // 0x141435442: sub r9, r8
    r9 = v14218;

    // 0x141435445: imul r9, r13
    r9 = v14220;

    // 0x141435449: add r9, r8
    r9 = v14228;

    // 0x14143544c: sub rdx, r9
    rdx = t308;

    // 0x141435459: add rdi, rdx
    rdi = t309;

    // 0x141435466: mov rbx, qword ptr [rbp - 0x60]
    rbx = v13247;

    // 0x14143546a: mov rdx, rbx
    rdx = v14260;

    // 0x14143546d: xor rdx, rax
    rdx = t310;

    // 0x141435470: imul rdx, rax
    rdx = t311;

    // 0x141435474: mov rcx, rdx
    rcx = v14271;

    // 0x141435477: shr rcx, 0x3c
    rcx = t312;

    // 0x14143547b: mov r8, rdx
    r8 = v14271;

    // 0x14143547e: shr r8, 0x20
    r8 = t313;

    // 0x141435482: shr r8, cl
    r8 = t314;

    // 0x141435485: imul rdi, qword ptr [rbp - 0x80]
    rdi = t315;

    // 0x14143548a: add rdi, r9
    rdi = t316;

    // 0x14143548d: xor r8, rdx
    r8 = t317;

    // 0x141435490: imul r8, rax
    r8 = t318;

    // 0x141435494: xor r8, r14
    r8 = t319;

    // 0x1414354a8: sub rdx, rdi
    rdx = t320;

    // 0x1414354af: sub r8, rdi
    r8 = t321;

    // 0x1414354b2: sub r8, rdx
    r8 = v14355;

    // 0x1414354bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12241;

    // 0x1414354c3: xor rsi, rax
    rsi = v14371;

    // 0x1414354ca: mov rcx, rsi
    rcx = v14382;

    // 0x1414354d1: mov r9, rsi
    r9 = v14382;

    // 0x1414354e5: add rcx, r8
    rcx = t322;

    // 0x1414354ff: add rax, rdi
    rax = v14304;

    // 0x141435502: mov rsi, r9
    rsi = v14432;

    // 0x141435505: sub rsi, rdi
    rsi = t323;

    // 0x141435508: sub rsi, rdx
    rsi = v14466;

    // 0x14143550b: sub rsi, rcx
    rsi = v14474;

    // 0x141435518: sub rcx, rax
    rcx = t324;

    // 0x14143551b: mov r13, qword ptr [rbp - 0x90]
    r13 = v13919;

    // 0x141435526: sub rsi, rcx
    rsi = v14482;

    // 0x141435533: add rdx, rsi
    rdx = t325;

    // 0x141435536: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12224;

    // 0x14143553a: mov rsi, qword ptr [rdi]
    rsi = v11556;

    // 0x141435544: add rax, rsi
    rax = t326;

    // 0x141435547: add rax, rcx
    rax = v14539;

    // 0x141435554: add rcx, rax
    rcx = t327;

    // 0x14143555c: add rcx, rdx
    rcx = v14557;

    // 0x14143556d: mov r14, rbx
    r14 = v14260;

    // 0x141435570: and rcx, rbx
    rcx = t328;

    // 0x141435573: add rcx, rcx
    rcx = t329;

    // 0x141435580: add rax, rbx
    rax = t330;

    // 0x141435583: mov r9, rax
    r9 = v14609;

    // 0x141435586: sub rax, rcx
    rax = t331;

    // 0x141435589: mov rsi, rdi
    rsi = v14524;

    // 0x14143558c: mov r8, qword ptr [rdi + 8]
    r8 = v11569;

    // 0x141435590: mov rdi, r15
    rdi = v14178;

    // 0x1414355a1: mov r11, rdi
    r11 = v14633;

    // 0x1414355ac: imul rdx, r8
    rdx = t332;

    // 0x1414355c2: imul r10, r8
    r10 = t333;

    // 0x1414355c6: mov rbx, qword ptr [rsi + 0x100]
    rbx = v11760;

    // 0x1414355db: imul rsi, rbx
    rsi = t334;

    // 0x1414355e6: lea rbx, [r10 + rsi]
    rbx = t335;

    // 0x1414355ea: add rbx, rdi
    rbx = v14693;

    // 0x1414355ed: imul rbx, qword ptr [rbp - 0x40]
    rbx = t336;

    // 0x1414355fc: mov r15, r14
    r15 = v14590;

    // 0x1414355ff: and r15, rsi
    r15 = t337;

    // 0x141435602: and r9, rsi
    r9 = t338;

    // 0x141435605: mov r12, r14
    r12 = v14590;

    // 0x141435608: shr r12, 0x25
    r12 = t339;

    // 0x14143560c: shr r14, 0x24
    r14 = t340;

    // 0x141435610: and r14d, 0x255e001
    r14 = t341;

    // 0x14143561a: adc r12d, 0
    r12 = t342;

    // 0x14143561e: and rax, rsi
    rax = t343;

    // 0x141435624: sbb r12d, r14d
    r12 = t344;

    // 0x141435627: add rax, r10
    rax = t345;

    // 0x14143562a: add r12d, 0x52af000
    r12 = t346;

    // 0x141435631: shl r12, 0x25
    r12 = t347;

    // 0x141435635: add rax, r12
    rax = t348;

    // 0x141435638: sub rdi, rbx
    rdi = t349;

    // 0x14143563b: add rax, rdi
    rax = t350;

    // 0x141435643: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13555;

    // 0x141435647: or rsi, r13
    rsi = v14500;

    // 0x14143564a: imul rcx, r8
    rcx = t351;

    // 0x14143564e: add rcx, rdi
    rcx = t352;

    // 0x141435651: sub rcx, rax
    rcx = v14855;

    // 0x141435662: imul rsi, r8
    rsi = t353;

    // 0x141435666: add rsi, rdi
    rsi = t354;

    // 0x141435669: add r11, rdx
    r11 = v14647;

    // 0x14143566c: add r11, rbx
    r11 = t355;

    // 0x14143566f: sub rsi, rax
    rsi = v14881;

    // 0x141435672: add r11, rax
    r11 = v14897;

    // 0x141435675: sub rsi, rcx
    rsi = v14905;

    // 0x141435678: add r11, rcx
    r11 = v14913;

    // 0x14143567b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13861;

    // 0x141435683: add r11, rsi
    r11 = v14929;

    // 0x14143568a: mov rax, qword ptr [rbp - 0x18]
    rax = v12224;

    // 0x14143568e: mov rax, qword ptr [rax + 0xe8]
    rax = v11595;

    // 0x14143569f: imul rdx, rax
    rdx = t356;

    // 0x1414356a7: add rdx, rax
    rdx = v14964;

    // 0x1414356b6: mov r9, qword ptr [rbp - 0x48]
    r9 = v12241;

    // 0x1414356ba: mov r12, r9
    r12 = v14997;

    // 0x1414356c0: mov rax, r9
    rax = v14997;

    // 0x1414356d1: mov rdi, rcx
    rdi = v15024;

    // 0x1414356df: add rdi, r15
    rdi = v15037;

    // 0x1414356e9: mov r8, rdx
    r8 = v15049;

    // 0x1414356f0: add r8, rdi
    r8 = v15041;

    // 0x141435700: mov rsi, r8
    rsi = v15062;

    // 0x141435770: mov rcx, rsi
    rcx = v15081;

    // 0x1414357c3: mov r10, rdi
    r10 = v15371;

    // 0x141435846: mov r12, qword ptr [rbp - 0x20]
    r12 = v14663;

    // 0x14143584a: sub r12, r10
    r12 = t357;

    // 0x14143586b: mov r14, r9
    r14 = v15567;

    // 0x1414358e3: mov rsi, r14
    rsi = v15793;

    // 0x1414358ed: mov rcx, rsi
    rcx = v15811;

    // 0x1414358f4: mov rdx, rsi
    rdx = v15811;

    // 0x14143590f: mov rdi, r14
    rdi = v15793;

    // 0x141435919: mov rcx, rdi
    rcx = v15862;

    // 0x141435920: mov rax, rdi
    rax = v15862;

    // 0x14143594b: mov rdi, r14
    rdi = v15793;

    // 0x141435955: mov rcx, rdi
    rcx = v15929;

    // 0x14143595c: mov r8, rdi
    r8 = v15929;

    // 0x141435996: mov rcx, r14
    rcx = v16010;

    // 0x14143599d: mov rdi, r14
    rdi = v16010;

    // 0x1414359a4: shr rdi, cl
    rdi = v16025;

    // 0x1414359a7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12224;

    // 0x1414359ab: mov rcx, qword ptr [rbx + 0x150]
    rcx = v7456;

    // 0x1414359b9: mov r8, qword ptr [rbp - 0x78]
    r8 = v12475;

    // 0x1414359bd: mov r9, qword ptr [rbp - 0x70]
    r9 = v12598;

    // 0x1414359c1: mov r11, qword ptr [rbp - 0xe8]
    r11 = v12625;

    // 0x1414359e6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14569;

    // 0x1414359ed: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14943;

    // 0x1414359f5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14093;

    // 0x141435a00: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14976;

    // 0x141435a19: add r8, r10
    r8 = v15531;

    // 0x141435a1c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12228;

    // 0x141435a23: mov rax, qword ptr [rbp - 0xc8]
    rax = v14073;

    // 0x141435a3a: mov rax, qword ptr [rbp - 0x50]
    rax = v14178;

    // 0x141435a46: add rdx, rcx
    rdx = v16179;

    // 0x141435a4d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14323;

    // 0x141435a54: sub rcx, rdx
    rcx = t358;

    // 0x141435a61: add rdi, rcx
    rdi = t359;

    // 0x141435a72: mov rcx, rax
    rcx = v16201;

    // 0x141435a7f: add rax, r9
    rax = v16265;

    // 0x141435a82: imul rax, qword ptr [rbp - 0x30]
    rax = v16267;

    // 0x141435a9b: imul r10, qword ptr [rbp - 0x80]
    r10 = t360;

    // 0x141435aa0: mov r11, qword ptr [rbp - 0x58]
    r11 = v13555;

    // 0x141435aa8: sub r9, r10
    r9 = t361;

    // 0x141435ab5: add r14, r9
    r14 = t362;

    // 0x141435ab8: mov rax, qword ptr [rbp - 0x28]
    rax = v13917;

    // 0x141435ac0: sub r9, r14
    r9 = v16318;

    // 0x141435acd: add r15, r9
    r15 = t363;

    // 0x141435ad4: or r11, rax
    r11 = v16336;

    // 0x141435af3: mov r13, qword ptr [rbp - 0x48]
    r13 = v12241;

    // 0x141435afe: sub r13, rbx
    r13 = v16389;

    // 0x141435b01: mov rax, qword ptr [rbp - 0x40]
    rax = v13899;

    // 0x141435b05: imul rax, r13
    rax = t364;

    // 0x141435b0c: sub r12, rbx
    r12 = v16411;

    // 0x141435b0f: sub r12, rax
    r12 = t365;

    // 0x141435b20: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13200;

    // 0x141435b2d: add r8, rbx
    r8 = v16171;

    // 0x141435b30: sub r11, rbx
    r11 = v16450;

    // 0x141435b33: sub r11, rax
    r11 = t366;

    // 0x141435b36: lea rbx, [rax + r12]
    rbx = v16407;

    // 0x141435b3a: sub r11, r12
    r11 = v16474;

    // 0x141435b47: add r12, r11
    r12 = t367;

    // 0x141435b4a: add r8, rbx
    r8 = t368;

    // 0x141435b4d: sub r13, rbx
    r13 = t369;

    // 0x141435b50: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13919;

    // 0x141435b5b: add r8, r12
    r8 = v16502;

    // 0x141435b5e: sub r13, r12
    r13 = v16510;

    // 0x141435b61: mov r12, qword ptr [rbp - 0x10]
    r12 = v13861;

    // 0x141435b69: add r13, r8
    r13 = v16524;

    // 0x141435b6c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12224;

    // 0x141435b7b: mov r8b, byte ptr [rbp - 2]
    r8 = t370;

    // 0x141435b82: mov al, byte ptr [rbp - 1]
    rax = t371;

    // 0x141435b85: or al, r8b
    rax = t371;

    // 0x141435b88: and al, bl
    rax = t372;

    // 0x141435b8a: movzx r8d, al
    r8 = t373;

    // 0x141435b8e: or r8, qword ptr [rbp - 0xd8]
    r8 = v16598;

    // 0x141435b9f: imul r11, qword ptr [rbp - 0x20]
    r11 = t374;

    // 0x141435ba4: or r8, r12
    r8 = v16600;

    // 0x141435ba7: imul r11, r8
    r11 = t375;

    // 0x141435bab: add r11, qword ptr [rbp - 0xb8]
    r11 = t376;

    // 0x141435bc7: mov r13, qword ptr [rbp - 0xa0]
    r13 = v16041;

    // 0x141435bce: imul r11, r13
    r11 = t377;

    // 0x141435bd2: mov rax, qword ptr [rbp - 0xe0]
    rax = v13981;

    // 0x141435bd9: imul rax, r13
    rax = t378;

    // 0x141435be7: imul rbx, rax
    rbx = t379;

    // 0x141435beb: add rbx, r11
    rbx = t380;

    // 0x141435bf8: imul r11, r13
    r11 = t381;

    // 0x141435bfc: imul rax, r8
    rax = t382;

    // 0x141435c00: add rax, r11
    rax = t383;

    // 0x141435c07: add rax, rbx
    rax = v16665;

    // 0x141435c11: mov rbx, rcx
    rbx = v16554;

    // 0x141435c14: mov rdx, qword ptr [rbp - 0x70]
    rdx = v16203;

    // 0x141435c1f: sub r8, rdx
    r8 = v16718;

    // 0x141435c22: sub r8, rdi
    r8 = v16720;

    // 0x141435c25: mov rax, qword ptr [rbp - 0x68]
    rax = v14432;

    // 0x141435c2d: mov r11, rsi
    r11 = v16518;

    // 0x141435c34: sub rax, rdi
    rax = v16738;

    // 0x141435c37: sub rax, r8
    rax = v16752;

    // 0x141435c47: mov rax, qword ptr [rbp - 0xd0]
    rax = v14526;

    // 0x141435c4e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12228;

    // 0x141435c58: add rax, rdx
    rax = v16782;

    // 0x141435c5b: add rax, rdi
    rax = v16790;

    // 0x141435c5e: add rax, r8
    rax = v16798;

    // 0x141435c61: mov rdx, rax
    rdx = v16806;

    // 0x141435c75: add rax, rcx
    rax = v16818;

    // 0x141435c8e: sub r9, r15
    r9 = v16342;

    // 0x141435c9b: add rcx, r9
    rcx = t384;

    // 0x141435ca2: sub r9, rcx
    r9 = v16855;

    // 0x141435caf: add rdx, r9
    rdx = t385;

    // 0x141435cb6: add rax, rsi
    rax = v16780;

    // 0x141435cbd: add rax, r10
    rax = t386;

    // 0x141435cc0: add rax, r14
    rax = v16915;

    // 0x141435cc3: add rax, r15
    rax = v16923;

    // 0x141435cc6: add rax, rcx
    rax = v16931;

    // 0x141435cc9: add rax, rdx
    rax = v16939;

    // 0x141435cd6: add rcx, rax
    rcx = t387;

    // 0x141435cd9: add rcx, qword ptr [rbp - 0x38]
    rcx = t388;

    // 0x141435cdd: mov r12, rbx
    r12 = v16714;

    // 0x141435ce7: pop rbp
    rbp = v12197;

    // 0x140414d98: mov rsp, r12
    rsp = v16973;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16119;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11582;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16132;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7315;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7328;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16145;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16546;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7352;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16624;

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
    rbx = v16695;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11795;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11828;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v17033;

    // 0x14038d313: pop rax
    rax = v17301;

    // 0x14038d3d5: pop rbx
    rbx = v17051;

    // 0x14038d3d6: pop rax
    rax = v17348;

    // 0x14267f63f: mov rax, qword ptr [r12 + 0xb8]
    rax = v17410;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v17726;

    // 0x14038efcd: mov rsp, r12
    rsp = v17693;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t389;
    zmm0 = t390;
    zmm0 = t391;
    zmm0 = t392;
    zmm0 = t393;
    zmm0 = t394;
    zmm0 = t395;
    zmm0 = t396;
    zmm0 = t397;
    zmm0 = t398;
    zmm0 = 0x0;

    // 0x14038effb: add rdi, 0x10
    rdi = 0x190;

    // 0x14038f004: mov r12, rsp
    r12 = v17766;

    // 0x14038f00b: sub rsp, 8
    rsp = 0x7fff001fedf8;

    // 0x1417a450b: mov rdx, qword ptr [r12 + 0x118]
    rdx = v17043;

    // 0x1417a4517: lea rdx, [rax - 0x10]
    rdx = 0x7fff001fefe8;

    // 0x1417a453e: lea rax, [rcx + 0x42211c]
    rax = 0x140425edf;

    // 0x1417a454d: add rcx, 0x3ff830
    rcx = 0x1404035f3;

    // 0x1404035f3: mov rbp, qword ptr [r12 + 0x190]
    rbp = v18831;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140414dc3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141422576: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141422587: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140671ad9: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140671af4: lea ecx, [r14 + 8]
    *(bytes<0>*)<sym> = t483;

    // 0x140671af8: and ecx, 0xfffffff
    *(bytes<0>*)<sym> = t484;

    // 0x140671b07: cmp ecx, 8
    *(bytes<0>*)<sym> = t485;

    // 0x140671b0d: add eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x140671b20: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t487;

    // 0x140671b2d: movzx edx, dl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x140671b47: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t490;
    *(uint8_t*)0x7fff001fee1e = t491;
    *(uint8_t*)0x7fff001fee1d = t492;
    *(uint8_t*)0x7fff001fee1c = t493;
    *(uint8_t*)0x7fff001fee1b = t494;
    *(uint8_t*)0x7fff001fee1a = t495;
    *(uint8_t*)0x7fff001fee19 = t496;
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x140671b57: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140671b5b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xad1fa33976929e29;

    // 0x140671b61: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2959;

    // 0x140671b72: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xad1fa33976929e2a;

    // 0x140671b85: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xee6ea162d293d822;

    // 0x140671b8b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3008;

    // 0x140671b9e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xee6ea162d293d821;

    // 0x140671c0b: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3041;

    // 0x140671c5e: mov ecx, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x140671c63: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140671c7a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3289;

    // 0x140671c82: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3090;

    // 0x140671c9e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5eedb632aa26fba7;

    // 0x140671ca5: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3362;

    // 0x140671cc1: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3393;

    // 0x140671cdc: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3422;

    // 0x140671d55: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t498;
    *(uint8_t*)0x7fff001fedb6 = t499;
    *(uint8_t*)0x7fff001fedb5 = t500;
    *(uint8_t*)0x7fff001fedb4 = t501;
    *(uint8_t*)0x7fff001fedb3 = t502;
    *(uint8_t*)0x7fff001fedb2 = t503;
    *(uint8_t*)0x7fff001fedb1 = t504;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140671d88: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t505;
    *(uint8_t*)0x7fff001fed5e = t506;
    *(uint8_t*)0x7fff001fed5d = t507;
    *(uint8_t*)0x7fff001fed5c = t508;
    *(uint8_t*)0x7fff001fed5b = t509;
    *(uint8_t*)0x7fff001fed5a = t510;
    *(uint8_t*)0x7fff001fed59 = t511;
    *(uint64_t*)0x7fff001fed58 = v3505;

    // 0x140671da6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2989;

    // 0x140671db3: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3691;

    // 0x140671dfa: cmp r11, rcx
    *(bytes<0>*)<sym> = t512;

    // 0x140671e0b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3801;

    // 0x140671e19: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x140671e20: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3839;

    // 0x140671e72: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t513;
    *(uint8_t*)0x7fff001fed06 = t514;
    *(uint8_t*)0x7fff001fed05 = t515;
    *(uint8_t*)0x7fff001fed04 = t516;
    *(uint8_t*)0x7fff001fed03 = t517;
    *(uint8_t*)0x7fff001fed02 = t518;
    *(uint8_t*)0x7fff001fed01 = t519;
    *(uint64_t*)0x7fff001fed00 = v3907;

    // 0x140671e81: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t520;
    *(uint8_t*)0x7fff001fecfe = t521;
    *(uint8_t*)0x7fff001fecfd = t522;
    *(uint8_t*)0x7fff001fecfc = t523;
    *(uint8_t*)0x7fff001fecfb = t524;
    *(uint8_t*)0x7fff001fecfa = t525;
    *(uint8_t*)0x7fff001fecf9 = t526;
    *(uint64_t*)0x7fff001fecf8 = v3922;

    // 0x140671e8b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3937;

    // 0x140671e96: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t527;
    *(uint8_t*)0x7fff001fed66 = t528;
    *(uint8_t*)0x7fff001fed65 = t529;
    *(uint8_t*)0x7fff001fed64 = t530;
    *(uint8_t*)0x7fff001fed63 = t531;
    *(uint8_t*)0x7fff001fed62 = t532;
    *(uint8_t*)0x7fff001fed61 = t533;
    *(uint64_t*)0x7fff001fed60 = v3950;

    // 0x140671ea1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t534;
    *(uint8_t*)0x7fff001fed56 = t535;
    *(uint8_t*)0x7fff001fed55 = t536;
    *(uint8_t*)0x7fff001fed54 = t537;
    *(uint8_t*)0x7fff001fed53 = t538;
    *(uint8_t*)0x7fff001fed52 = t539;
    *(uint8_t*)0x7fff001fed51 = t540;
    *(uint64_t*)0x7fff001fed50 = v3963;

    // 0x140671eaf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t541;
    *(uint8_t*)0x7fff001fed3e = t542;
    *(uint8_t*)0x7fff001fed3d = t543;
    *(uint8_t*)0x7fff001fed3c = t544;
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint64_t*)0x7fff001fed38 = v3976;

    // 0x140671ecb: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v3993;

    // 0x140671ed9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t548;
    *(uint8_t*)0x7fff001fed1e = t549;
    *(uint8_t*)0x7fff001fed1d = t550;
    *(uint8_t*)0x7fff001fed1c = t551;
    *(uint8_t*)0x7fff001fed1b = t552;
    *(uint8_t*)0x7fff001fed1a = t553;
    *(uint8_t*)0x7fff001fed19 = t554;
    *(uint64_t*)0x7fff001fed18 = v4006;

    // 0x140671ee7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t555;
    *(uint8_t*)0x7fff001fed0e = t556;
    *(uint8_t*)0x7fff001fed0d = t557;
    *(uint8_t*)0x7fff001fed0c = t558;
    *(uint8_t*)0x7fff001fed0b = t559;
    *(uint8_t*)0x7fff001fed0a = t560;
    *(uint8_t*)0x7fff001fed09 = t561;
    *(uint64_t*)0x7fff001fed08 = v4019;

    // 0x140671ef5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t562;
    *(uint8_t*)0x7fff001fecee = t563;
    *(uint8_t*)0x7fff001feced = t564;
    *(uint8_t*)0x7fff001fecec = t565;
    *(uint8_t*)0x7fff001feceb = t566;
    *(uint8_t*)0x7fff001fecea = t567;
    *(uint8_t*)0x7fff001fece9 = t568;
    *(uint64_t*)0x7fff001fece8 = v4032;

    // 0x140671f04: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4047;

    // 0x140671f49: mov qword ptr [rdi + rcx], r11
    *(uint64_t*)0x7fff001fecd8 = v4047;

    // 0x140671fc4: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3991;

    // 0x140672005: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fecdf = 0x29;
    *(uint8_t*)0x7fff001fecde = 0x42;
    *(uint8_t*)0x7fff001fecdd = 0x18;
    *(uint8_t*)0x7fff001fecdc = 0xe;
    *(uint8_t*)0x7fff001fecdb = 0x4d;
    *(uint8_t*)0x7fff001fecda = 0x32;
    *(uint8_t*)0x7fff001fecd9 = 0x7;
    *(uint64_t*)0x7fff001fecd8 = v4305;

    // 0x1406720d5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xc3;
    *(uint8_t*)0x7fff001fed2e = 0x71;
    *(uint8_t*)0x7fff001fed2d = 0x8c;
    *(uint8_t*)0x7fff001fed2c = 0x50;
    *(uint8_t*)0x7fff001fed2b = 0xf1;
    *(uint8_t*)0x7fff001fed2a = 0x94;
    *(uint8_t*)0x7fff001fed29 = 0x1c;
    *(uint64_t*)0x7fff001fed28 = v4554;

    // 0x1406720f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0x20;
    *(uint8_t*)0x7fff001fed35 = 0xe9;
    *(uint8_t*)0x7fff001fed34 = 0xc9;
    *(uint8_t*)0x7fff001fed33 = 0x8b;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x21;
    *(uint64_t*)0x7fff001fed30 = v4594;

    // 0x140672141: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xf6;
    *(uint8_t*)0x7fff001fed46 = 0x44;
    *(uint8_t*)0x7fff001fed45 = 0x78;
    *(uint8_t*)0x7fff001fed44 = 0x1d;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x8c;
    *(uint8_t*)0x7fff001fed41 = 0x64;
    *(uint64_t*)0x7fff001fed40 = v4696;

    // 0x140672152: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4718;

    // 0x14067218c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4798;

    // 0x140672249: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5026;

    // 0x14067229e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406722ac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5145;

    // 0x1406722e4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5204;

    // 0x14067232a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5294;

    // 0x140672351: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t569;
    *(uint8_t*)0x7fff001fed7e = t570;
    *(uint8_t*)0x7fff001fed7d = t571;
    *(uint8_t*)0x7fff001fed7c = t572;
    *(uint8_t*)0x7fff001fed7b = t573;
    *(uint8_t*)0x7fff001fed7a = t574;
    *(uint8_t*)0x7fff001fed79 = t575;
    *(uint64_t*)0x7fff001fed78 = v5342;

    // 0x14067239e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t576;
    *(uint8_t*)0x7fff001fed86 = t577;
    *(uint8_t*)0x7fff001fed85 = t578;
    *(uint8_t*)0x7fff001fed84 = t579;
    *(uint8_t*)0x7fff001fed83 = t580;
    *(uint8_t*)0x7fff001fed82 = t581;
    *(uint8_t*)0x7fff001fed81 = t582;
    *(uint64_t*)0x7fff001fed80 = v5436;

    // 0x1406723f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t583;
    *(uint8_t*)0x7fff001fed8e = t584;
    *(uint8_t*)0x7fff001fed8d = t585;
    *(uint8_t*)0x7fff001fed8c = t586;
    *(uint8_t*)0x7fff001fed8b = t587;
    *(uint8_t*)0x7fff001fed8a = t588;
    *(uint8_t*)0x7fff001fed89 = t589;
    *(uint64_t*)0x7fff001fed88 = v5533;

    // 0x14067242a: and r9d, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x14067243a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t591;
    *(uint8_t*)0x7fff001fedde = t592;
    *(uint8_t*)0x7fff001feddd = t593;
    *(uint8_t*)0x7fff001feddc = t594;
    *(uint8_t*)0x7fff001feddb = t595;
    *(uint8_t*)0x7fff001fedda = t596;
    *(uint8_t*)0x7fff001fedd9 = t597;
    *(uint64_t*)0x7fff001fedd8 = v5621;

    // 0x140672488: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5725;

    // 0x140672496: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5603;

    // 0x1406724ef: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5707;

    // 0x140672507: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5884;

    // 0x1406725a4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6083;

    // 0x14067265a: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t598;
    *(uint8_t*)0x7fff001fedd6 = t599;
    *(uint8_t*)0x7fff001fedd5 = t600;
    *(uint8_t*)0x7fff001fedd4 = t601;
    *(uint8_t*)0x7fff001fedd3 = t602;
    *(uint8_t*)0x7fff001fedd2 = t603;
    *(uint8_t*)0x7fff001fedd1 = t604;
    *(uint64_t*)0x7fff001fedd0 = v6304;

    // 0x140672698: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6370;

    // 0x1406726b0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t605;
    *(uint8_t*)0x7fff001fee0e = t606;
    *(uint8_t*)0x7fff001fee0d = t607;
    *(uint8_t*)0x7fff001fee0c = t608;
    *(uint8_t*)0x7fff001fee0b = t609;
    *(uint8_t*)0x7fff001fee0a = t610;
    *(uint8_t*)0x7fff001fee09 = t611;
    *(uint64_t*)0x7fff001fee08 = v6402;

    // 0x140672788: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6633;

    // 0x1406727ec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t612;
    *(uint8_t*)0x7fff001fedce = t613;
    *(uint8_t*)0x7fff001fedcd = t614;
    *(uint8_t*)0x7fff001fedcc = t615;
    *(uint8_t*)0x7fff001fedcb = t616;
    *(uint8_t*)0x7fff001fedca = t617;
    *(uint8_t*)0x7fff001fedc9 = t618;
    *(uint64_t*)0x7fff001fedc8 = v6749;

    // 0x1406729a7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fee40 = v7263;

    // 0x1406729ae: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t619;
    *(uint8_t*)0x7fff001fee4e = t620;
    *(uint8_t*)0x7fff001fee4d = t621;
    *(uint8_t*)0x7fff001fee4c = t622;
    *(uint8_t*)0x7fff001fee4b = t623;
    *(uint8_t*)0x7fff001fee4a = t624;
    *(uint8_t*)0x7fff001fee49 = t625;
    *(uint64_t*)0x7fff001fee48 = v7276;

    // 0x1406729b6: mov qword ptr [rsi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t626;
    *(uint8_t*)0x7fff001fee76 = t627;
    *(uint8_t*)0x7fff001fee75 = t628;
    *(uint8_t*)0x7fff001fee74 = t629;
    *(uint8_t*)0x7fff001fee73 = t630;
    *(uint8_t*)0x7fff001fee72 = t631;
    *(uint8_t*)0x7fff001fee71 = t632;
    *(uint64_t*)0x7fff001fee70 = v7289;

    // 0x1406729be: mov qword ptr [rsi + 0x48], r9
    *(uint64_t*)0x7fff001fee88 = v7302;

    // 0x1406729c9: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t633;
    *(uint8_t*)0x7fff001fee96 = t634;
    *(uint8_t*)0x7fff001fee95 = t635;
    *(uint8_t*)0x7fff001fee94 = t636;
    *(uint8_t*)0x7fff001fee93 = t637;
    *(uint8_t*)0x7fff001fee92 = t638;
    *(uint8_t*)0x7fff001fee91 = t639;
    *(uint64_t*)0x7fff001fee90 = v7315;

    // 0x1406729d1: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t640;
    *(uint8_t*)0x7fff001feece = t641;
    *(uint8_t*)0x7fff001feecd = t642;
    *(uint8_t*)0x7fff001feecc = t643;
    *(uint8_t*)0x7fff001feecb = t644;
    *(uint8_t*)0x7fff001feeca = t645;
    *(uint8_t*)0x7fff001feec9 = t646;
    *(uint64_t*)0x7fff001feec8 = v7328;

    // 0x1406729d8: mov qword ptr [rsi + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v7043;

    // 0x1406729e6: mov qword ptr [rsi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t647;
    *(uint8_t*)0x7fff001fef3e = t648;
    *(uint8_t*)0x7fff001fef3d = t649;
    *(uint8_t*)0x7fff001fef3c = t650;
    *(uint8_t*)0x7fff001fef3b = t651;
    *(uint8_t*)0x7fff001fef3a = t652;
    *(uint8_t*)0x7fff001fef39 = t653;
    *(uint64_t*)0x7fff001fef38 = v7352;

    // 0x1406729ed: mov qword ptr [rsi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t654;
    *(uint8_t*)0x7fff001fef46 = t655;
    *(uint8_t*)0x7fff001fef45 = t656;
    *(uint8_t*)0x7fff001fef44 = t657;
    *(uint8_t*)0x7fff001fef43 = t658;
    *(uint8_t*)0x7fff001fef42 = t659;
    *(uint8_t*)0x7fff001fef41 = t660;
    *(uint64_t*)0x7fff001fef40 = v7187;

    // 0x1406729ff: movzx eax, al
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x140672a02: and eax, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x140672a08: and ecx, eax
    *(bytes<0>*)<sym> = t664;

    // 0x140672a32: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t665;
    *(uint8_t*)0x7fff001fef96 = t666;
    *(uint8_t*)0x7fff001fef95 = t667;
    *(uint8_t*)0x7fff001fef94 = t668;
    *(uint8_t*)0x7fff001fef93 = t669;
    *(uint8_t*)0x7fff001fef92 = t670;
    *(uint8_t*)0x7fff001fef91 = t671;
    *(uint64_t*)0x7fff001fef90 = v7456;

    // 0x140672a73: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t672;
    *(uint8_t*)0x7fff001fef9e = t673;
    *(uint8_t*)0x7fff001fef9d = t674;
    *(uint8_t*)0x7fff001fef9c = t675;
    *(uint8_t*)0x7fff001fef9b = t676;
    *(uint8_t*)0x7fff001fef9a = t677;
    *(uint8_t*)0x7fff001fef99 = t678;
    *(uint64_t*)0x7fff001fef98 = v7522;

    // 0x140672ae1: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t679;
    *(uint8_t*)0x7fff001fefb6 = t680;
    *(uint8_t*)0x7fff001fefb5 = t681;
    *(uint8_t*)0x7fff001fefb4 = t682;
    *(uint8_t*)0x7fff001fefb3 = t683;
    *(uint8_t*)0x7fff001fefb2 = t684;
    *(uint8_t*)0x7fff001fefb1 = t685;
    *(uint64_t*)0x7fff001fefb0 = v7659;

    // 0x140672bba: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7902;

    // 0x141251df5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8146;

    // 0x141251e06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8167;

    // 0x14118fd10: push rbp
    *(uint64_t*)0x7fff001fee30 = v8137;

    // 0x14118fd47: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb7ec9e3bf7b99f4e;

    // 0x14118fd4d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8260;

    // 0x14118fd65: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe61d0ef13d4989c8;

    // 0x14118fd75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe61d0ef13d4989c7;

    // 0x14118fdad: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8232;

    // 0x14118fdb1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6b05596d86a01f4e;

    // 0x14118fdba: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8379;

    // 0x14118fdeb: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v8449;

    // 0x14118fe19: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8273;

    // 0x14118fe86: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fe8e: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118febf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8554;

    // 0x14118feda: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fee9: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fef9: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118ff07: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118ff20: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v8228;

    // 0x14118ff24: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v8918;

    // 0x14118ff61: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8976;

    // 0x141190005: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v9194;

    // 0x14119000f: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v9213;

    // 0x1411900b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb8df818dd678b862;

    // 0x1411900cd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v9424;

    // 0x141190188: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9644;

    // 0x1411901a0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9671;

    // 0x1411901e9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9765;

    // 0x14119021e: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v9829;

    // 0x141190340: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10185;

    // 0x14119039a: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v10220;

    // 0x141190468: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v10542;

    // 0x1411904b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0ee7bd83e6a74bd;

    // 0x1411904f9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v10709;

    // 0x141190520: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10773;

    // 0x14119053d: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v10656;

    // 0x14119054b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10835;

    // 0x1411905be: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t686;
    *(uint8_t*)0x7fff001fedfe = t687;
    *(uint8_t*)0x7fff001fedfd = t688;
    *(uint8_t*)0x7fff001fedfc = t689;
    *(uint8_t*)0x7fff001fedfb = t690;
    *(uint8_t*)0x7fff001fedfa = t691;
    *(uint8_t*)0x7fff001fedf9 = t692;
    *(uint64_t*)0x7fff001fedf8 = v10978;

    // 0x1411905ea: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t693;
    *(uint8_t*)0x7fff001fee26 = t694;
    *(uint8_t*)0x7fff001fee25 = t695;
    *(uint8_t*)0x7fff001fee24 = t696;
    *(uint8_t*)0x7fff001fee23 = t697;
    *(uint8_t*)0x7fff001fee22 = t698;
    *(uint8_t*)0x7fff001fee21 = t699;
    *(uint64_t*)0x7fff001fee20 = v11030;

    // 0x141190602: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10967;

    // 0x14119060d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t700;
    *(uint8_t*)0x7fff001fee0e = t701;
    *(uint8_t*)0x7fff001fee0d = t702;
    *(uint8_t*)0x7fff001fee0c = t703;
    *(uint8_t*)0x7fff001fee0b = t704;
    *(uint8_t*)0x7fff001fee0a = t705;
    *(uint8_t*)0x7fff001fee09 = t706;
    *(uint64_t*)0x7fff001fee08 = v11078;

    // 0x141190625: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v11125;

    // 0x14119065c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11176;

    // 0x14119067c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t707;
    *(uint8_t*)0x7fff001fed9e = t708;
    *(uint8_t*)0x7fff001fed9d = t709;
    *(uint8_t*)0x7fff001fed9c = t710;
    *(uint8_t*)0x7fff001fed9b = t711;
    *(uint8_t*)0x7fff001fed9a = t712;
    *(uint8_t*)0x7fff001fed99 = t713;
    *(uint64_t*)0x7fff001fed98 = v11211;

    // 0x1411906bc: mov dword ptr [rbp - 0x4c], r8d
    *(uint32_t*)0x7fff001fede4 = 0x600000;

    // 0x1411906d0: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1411906df: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t714;
    *(uint8_t*)0x7fff001feda6 = t715;
    *(uint8_t*)0x7fff001feda5 = t716;
    *(uint8_t*)0x7fff001feda4 = t717;
    *(uint8_t*)0x7fff001feda3 = t718;
    *(uint8_t*)0x7fff001feda2 = t719;
    *(uint8_t*)0x7fff001feda1 = t720;
    *(uint64_t*)0x7fff001feda0 = v11360;

    // 0x1411906ee: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t721;
    *(uint8_t*)0x7fff001fed96 = t722;
    *(uint8_t*)0x7fff001fed95 = t723;
    *(uint8_t*)0x7fff001fed94 = t724;
    *(uint8_t*)0x7fff001fed93 = t725;
    *(uint8_t*)0x7fff001fed92 = t726;
    *(uint8_t*)0x7fff001fed91 = t727;
    *(uint64_t*)0x7fff001fed90 = v11373;

    // 0x14119070d: mov qword ptr [r13 + r12], r15
    *(uint64_t*)0x7fff001fed50 = v11390;

    // 0x141190712: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x59c5b0;

    // 0x141190753: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119075e: cmp edx, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = 0x12fce;

    // 0x14119076c: mov qword ptr [r15], r13
    *(uint64_t*)0x7fff001fee40 = v11556;

    // 0x141190773: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t728;
    *(uint8_t*)0x7fff001fee4e = t729;
    *(uint8_t*)0x7fff001fee4d = t730;
    *(uint8_t*)0x7fff001fee4c = t731;
    *(uint8_t*)0x7fff001fee4b = t732;
    *(uint8_t*)0x7fff001fee4a = t733;
    *(uint8_t*)0x7fff001fee49 = t734;
    *(uint64_t*)0x7fff001fee48 = v11569;

    // 0x14119077b: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t735;
    *(uint8_t*)0x7fff001fee76 = t736;
    *(uint8_t*)0x7fff001fee75 = t737;
    *(uint8_t*)0x7fff001fee74 = t738;
    *(uint8_t*)0x7fff001fee73 = t739;
    *(uint8_t*)0x7fff001fee72 = t740;
    *(uint8_t*)0x7fff001fee71 = t741;
    *(uint64_t*)0x7fff001fee70 = v11582;

    // 0x141190783: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t742;
    *(uint8_t*)0x7fff001fef2e = t743;
    *(uint8_t*)0x7fff001fef2d = t744;
    *(uint8_t*)0x7fff001fef2c = t745;
    *(uint8_t*)0x7fff001fef2b = t746;
    *(uint8_t*)0x7fff001fef2a = t747;
    *(uint8_t*)0x7fff001fef29 = t748;
    *(uint64_t*)0x7fff001fef28 = v11595;

    // 0x14119078e: mov qword ptr [r15 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11608;

    // 0x1411907f8: mov qword ptr [r15 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t749;
    *(uint8_t*)0x7fff001fef46 = t750;
    *(uint8_t*)0x7fff001fef45 = t751;
    *(uint8_t*)0x7fff001fef44 = t752;
    *(uint8_t*)0x7fff001fef43 = t753;
    *(uint8_t*)0x7fff001fef42 = t754;
    *(uint8_t*)0x7fff001fef41 = t755;
    *(uint64_t*)0x7fff001fef40 = v11760;

    // 0x141190814: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t756;
    *(uint8_t*)0x7fff001fef9e = t757;
    *(uint8_t*)0x7fff001fef9d = t758;
    *(uint8_t*)0x7fff001fef9c = t759;
    *(uint8_t*)0x7fff001fef9b = t760;
    *(uint8_t*)0x7fff001fef9a = t761;
    *(uint8_t*)0x7fff001fef99 = t762;
    *(uint64_t*)0x7fff001fef98 = v11795;

    // 0x14119082c: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v11828;

    // 0x1411908f0: mov qword ptr [r15 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v12022;

    // 0x141434daa: push rbp
    *(uint64_t*)0x7fff001fee30 = v12197;

    // 0x141434dc8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v12228;

    // 0x141434de9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x25ea6f4e81ed9d5f;

    // 0x141434dfc: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x25ea6f4e81ed9d60;

    // 0x141434e3a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe3666d6a1d594af4;

    // 0x141434e74: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb64ab235fbf414c8;

    // 0x141434e7d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12402;

    // 0x141434ec2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v12475;

    // 0x141434f29: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12598;

    // 0x141434f34: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12625;

    // 0x141434f4d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12656;

    // 0x141434f54: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v12674;

    // 0x141434f62: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12241;

    // 0x141434f9a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12765;

    // 0x141434fa1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12783;

    // 0x141435040: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t770;
    *(uint8_t*)0x7fff001fedce = t771;
    *(uint8_t*)0x7fff001fedcd = t772;
    *(uint8_t*)0x7fff001fedcc = t773;
    *(uint8_t*)0x7fff001fedcb = t774;
    *(uint8_t*)0x7fff001fedca = t775;
    *(uint8_t*)0x7fff001fedc9 = t776;
    *(uint64_t*)0x7fff001fedc8 = v12853;

    // 0x1414350cf: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t777;
    *(uint8_t*)0x7fff001fee2f = t777;

    // 0x1414350df: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v12224;

    // 0x1414350e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x54e22a16a068339;

    // 0x1414350ed: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v13185;

    // 0x1414350fd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13204;

    // 0x141435101: and esi, eax
    *(bytes<0>*)<sym> = t778;

    // 0x141435103: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t779;
    *(uint8_t*)0x7fff001fedb6 = t780;
    *(uint8_t*)0x7fff001fedb5 = t781;
    *(uint8_t*)0x7fff001fedb4 = t782;
    *(uint8_t*)0x7fff001fedb3 = t783;
    *(uint8_t*)0x7fff001fedb2 = t784;
    *(uint8_t*)0x7fff001fedb1 = t785;
    *(uint64_t*)0x7fff001fedb0 = v13223;

    // 0x141435186: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t786;
    *(uint8_t*)0x7fff001fedd6 = t787;
    *(uint8_t*)0x7fff001fedd5 = t788;
    *(uint8_t*)0x7fff001fedd4 = t789;
    *(uint8_t*)0x7fff001fedd3 = t790;
    *(uint8_t*)0x7fff001fedd2 = t791;
    *(uint8_t*)0x7fff001fedd1 = t792;
    *(uint64_t*)0x7fff001fedd0 = v13247;

    // 0x1414351c2: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x69;
    *(uint8_t*)0x7fff001fed9e = 0xcc;
    *(uint8_t*)0x7fff001fed9d = 0xfd;
    *(uint8_t*)0x7fff001fed9c = 0x55;
    *(uint8_t*)0x7fff001fed9b = 0x8;
    *(uint8_t*)0x7fff001fed9a = 0xf;
    *(uint8_t*)0x7fff001fed99 = 0x68;
    *(uint64_t*)0x7fff001fed98 = v13200;

    // 0x14143520e: cmp r13, rcx
    *(bytes<0>*)<sym> = t793;

    // 0x14143521e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13555;

    // 0x141435315: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd8c8a0e2ec71b229;

    // 0x141435326: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13861;

    // 0x141435340: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t794;
    *(uint8_t*)0x7fff001fedf6 = t795;
    *(uint8_t*)0x7fff001fedf5 = t796;
    *(uint8_t*)0x7fff001fedf4 = t797;
    *(uint8_t*)0x7fff001fedf3 = t798;
    *(uint8_t*)0x7fff001fedf2 = t799;
    *(uint8_t*)0x7fff001fedf1 = t800;
    *(uint64_t*)0x7fff001fedf0 = v13899;

    // 0x14143534c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13919;

    // 0x141435359: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v13917;

    // 0x141435364: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13954;

    // 0x141435374: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t801;
    *(uint8_t*)0x7fff001fed56 = t802;
    *(uint8_t*)0x7fff001fed55 = t803;
    *(uint8_t*)0x7fff001fed54 = t804;
    *(uint8_t*)0x7fff001fed53 = t805;
    *(uint8_t*)0x7fff001fed52 = t806;
    *(uint8_t*)0x7fff001fed51 = t807;
    *(uint64_t*)0x7fff001fed50 = v13981;

    // 0x1414353c8: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xa;
    *(uint8_t*)0x7fff001fed6e = 0x22;
    *(uint8_t*)0x7fff001fed6d = 0xcc;
    *(uint8_t*)0x7fff001fed6c = 0xd2;
    *(uint8_t*)0x7fff001fed6b = 0x8f;
    *(uint8_t*)0x7fff001fed6a = 0xfc;
    *(uint8_t*)0x7fff001fed69 = 0xea;
    *(uint64_t*)0x7fff001fed68 = v14073;

    // 0x1414353d8: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t808;
    *(uint8_t*)0x7fff001fed86 = t809;
    *(uint8_t*)0x7fff001fed85 = t810;
    *(uint8_t*)0x7fff001fed84 = t811;
    *(uint8_t*)0x7fff001fed83 = t812;
    *(uint8_t*)0x7fff001fed82 = t813;
    *(uint8_t*)0x7fff001fed81 = t814;
    *(uint64_t*)0x7fff001fed80 = v14093;

    // 0x141435434: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14178;

    // 0x141435497: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t815;
    *(uint8_t*)0x7fff001fed76 = t816;
    *(uint8_t*)0x7fff001fed75 = t817;
    *(uint8_t*)0x7fff001fed74 = t818;
    *(uint8_t*)0x7fff001fed73 = t819;
    *(uint8_t*)0x7fff001fed72 = t820;
    *(uint8_t*)0x7fff001fed71 = t821;
    *(uint64_t*)0x7fff001fed70 = v14323;

    // 0x1414354f2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x8d;
    *(uint8_t*)0x7fff001fedce = 0x19;
    *(uint8_t*)0x7fff001fedcd = 0x6d;
    *(uint8_t*)0x7fff001fedcc = 0x5f;
    *(uint8_t*)0x7fff001fedcb = 0x96;
    *(uint8_t*)0x7fff001fedca = 0x7;
    *(uint8_t*)0x7fff001fedc9 = 0xb4;
    *(uint64_t*)0x7fff001fedc8 = v14432;

    // 0x14143553d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xb;
    *(uint8_t*)0x7fff001fed66 = 0xd2;
    *(uint8_t*)0x7fff001fed65 = 0x12;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0x42;
    *(uint8_t*)0x7fff001fed62 = 0x8e;
    *(uint8_t*)0x7fff001fed61 = 0x73;
    *(uint64_t*)0x7fff001fed60 = v14526;

    // 0x14143555f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t822;
    *(uint8_t*)0x7fff001fedfe = t823;
    *(uint8_t*)0x7fff001fedfd = t824;
    *(uint8_t*)0x7fff001fedfc = t825;
    *(uint8_t*)0x7fff001fedfb = t826;
    *(uint8_t*)0x7fff001fedfa = t827;
    *(uint8_t*)0x7fff001fedf9 = t828;
    *(uint64_t*)0x7fff001fedf8 = v14569;

    // 0x1414355cd: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t829;
    *(uint8_t*)0x7fff001fee16 = t830;
    *(uint8_t*)0x7fff001fee15 = t831;
    *(uint8_t*)0x7fff001fee14 = t832;
    *(uint8_t*)0x7fff001fee13 = t833;
    *(uint8_t*)0x7fff001fee12 = t834;
    *(uint8_t*)0x7fff001fee11 = t835;
    *(uint64_t*)0x7fff001fee10 = v14663;

    // 0x1414355df: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t836;
    *(uint8_t*)0x7fff001fed7e = t837;
    *(uint8_t*)0x7fff001fed7d = t838;
    *(uint8_t*)0x7fff001fed7c = t839;
    *(uint8_t*)0x7fff001fed7b = t840;
    *(uint8_t*)0x7fff001fed7a = t841;
    *(uint8_t*)0x7fff001fed79 = t842;
    *(uint64_t*)0x7fff001fed78 = v14678;

    // 0x141435610: and r14d, 0x255e001
    *(bytes<0>*)<sym> = t843;

    // 0x141435617: cmp r9, r15
    *(bytes<0>*)<sym> = t844;

    // 0x14143561a: adc r12d, 0
    *(bytes<0>*)<sym> = t845;

    // 0x141435621: cmp r9, rax
    *(bytes<0>*)<sym> = t846;

    // 0x141435624: sbb r12d, r14d
    *(bytes<0>*)<sym> = t847;

    // 0x14143562a: add r12d, 0x52af000
    *(bytes<0>*)<sym> = t848;

    // 0x141435686: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t849;
    *(uint8_t*)0x7fff001fedd6 = t850;
    *(uint8_t*)0x7fff001fedd5 = t851;
    *(uint8_t*)0x7fff001fedd4 = t852;
    *(uint8_t*)0x7fff001fedd3 = t853;
    *(uint8_t*)0x7fff001fedd2 = t854;
    *(uint8_t*)0x7fff001fedd1 = t855;
    *(uint64_t*)0x7fff001fedd0 = v14943;

    // 0x1414356aa: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t856;
    *(uint8_t*)0x7fff001fed8e = t857;
    *(uint8_t*)0x7fff001fed8d = t858;
    *(uint8_t*)0x7fff001fed8c = t859;
    *(uint8_t*)0x7fff001fed8b = t860;
    *(uint8_t*)0x7fff001fed8a = t861;
    *(uint8_t*)0x7fff001fed89 = t862;
    *(uint64_t*)0x7fff001fed88 = v14976;

    // 0x141435740: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143577a: cmp r15, rdi
    *(bytes<0>*)<sym> = v15037;

    // 0x141435781: cmp rsi, rdi
    *(bytes<0>*)<sym> = v15081;

    // 0x1414357b3: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x5ab3d10;

    // 0x1414357e9: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414357f7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141435803: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x7b0ff5c;

    // 0x14143587b: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xfa54c2f0;

    // 0x1414358a3: cmp edx, 0x4f00a4
    *(bytes<0>*)<sym> = 0xffb0ff5c;

    // 0x1414358b1: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x4f00a4;

    // 0x1414359b2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t863;
    *(uint8_t*)0x7fff001fed96 = t864;
    *(uint8_t*)0x7fff001fed95 = t865;
    *(uint8_t*)0x7fff001fed94 = t866;
    *(uint8_t*)0x7fff001fed93 = t867;
    *(uint8_t*)0x7fff001fed92 = t868;
    *(uint8_t*)0x7fff001fed91 = t869;
    *(uint64_t*)0x7fff001fed90 = v16041;

    // 0x1414359c8: mov qword ptr [r11 + r9], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x28;
    *(uint64_t*)0x7fff001ff008 = v16054;

    // 0x1414359e3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1bf446927fb9fe4f;

    // 0x1414359ea: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t870;
    *(uint8_t*)0x7fff001fee46 = t871;
    *(uint8_t*)0x7fff001fee45 = t872;
    *(uint8_t*)0x7fff001fee44 = t873;
    *(uint8_t*)0x7fff001fee43 = t874;
    *(uint8_t*)0x7fff001fee42 = t875;
    *(uint8_t*)0x7fff001fee41 = t876;
    *(uint64_t*)0x7fff001fee40 = v16106;

    // 0x1414359f1: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t877;
    *(uint8_t*)0x7fff001fee4e = t878;
    *(uint8_t*)0x7fff001fee4d = t879;
    *(uint8_t*)0x7fff001fee4c = t880;
    *(uint8_t*)0x7fff001fee4b = t881;
    *(uint8_t*)0x7fff001fee4a = t882;
    *(uint8_t*)0x7fff001fee49 = t883;
    *(uint64_t*)0x7fff001fee48 = v16119;

    // 0x1414359fc: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t884;
    *(uint8_t*)0x7fff001fee8e = t885;
    *(uint8_t*)0x7fff001fee8d = t886;
    *(uint8_t*)0x7fff001fee8c = t887;
    *(uint8_t*)0x7fff001fee8b = t888;
    *(uint8_t*)0x7fff001fee8a = t889;
    *(uint8_t*)0x7fff001fee89 = t890;
    *(uint64_t*)0x7fff001fee88 = v16132;

    // 0x141435a07: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t891;
    *(uint8_t*)0x7fff001fef2e = t892;
    *(uint8_t*)0x7fff001fef2d = t893;
    *(uint8_t*)0x7fff001fef2c = t894;
    *(uint8_t*)0x7fff001fef2b = t895;
    *(uint8_t*)0x7fff001fef2a = t896;
    *(uint8_t*)0x7fff001fef29 = t897;
    *(uint64_t*)0x7fff001fef28 = v16145;

    // 0x141435a42: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16203;

    // 0x141435a49: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v16218;

    // 0x141435a87: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x5c;
    *(uint8_t*)0x7fff001fee06 = 0x1a;
    *(uint8_t*)0x7fff001fee05 = 0x2c;
    *(uint8_t*)0x7fff001fee04 = 0x17;
    *(uint8_t*)0x7fff001fee03 = 0x44;
    *(uint8_t*)0x7fff001fee02 = 0x89;
    *(uint8_t*)0x7fff001fee01 = 0x51;
    *(uint64_t*)0x7fff001fee00 = v16275;

    // 0x141435b70: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t898;
    *(uint8_t*)0x7fff001fef36 = t899;
    *(uint8_t*)0x7fff001fef35 = t900;
    *(uint8_t*)0x7fff001fef34 = t901;
    *(uint8_t*)0x7fff001fef33 = t902;
    *(uint8_t*)0x7fff001fef32 = t903;
    *(uint8_t*)0x7fff001fef31 = t904;
    *(uint64_t*)0x7fff001fef30 = v16546;

    // 0x141435b8a: movzx r8d, al
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x141435bb2: mov qword ptr [rcx + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t907;
    *(uint8_t*)0x7fff001fef46 = t908;
    *(uint8_t*)0x7fff001fef45 = t909;
    *(uint8_t*)0x7fff001fef44 = t910;
    *(uint8_t*)0x7fff001fef43 = t911;
    *(uint8_t*)0x7fff001fef42 = t912;
    *(uint8_t*)0x7fff001fef41 = t913;
    *(uint64_t*)0x7fff001fef40 = v16624;

    // 0x141435c0a: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t914;
    *(uint8_t*)0x7fff001fef96 = t915;
    *(uint8_t*)0x7fff001fef95 = t916;
    *(uint8_t*)0x7fff001fef94 = t917;
    *(uint8_t*)0x7fff001fef93 = t918;
    *(uint8_t*)0x7fff001fef92 = t919;
    *(uint8_t*)0x7fff001fef91 = t920;
    *(uint64_t*)0x7fff001fef90 = v16695;

    // 0x141435c78: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x49;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v16830;

    // 0x140414da8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x140414dac;

    // 0x140478022: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140478027;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t921;
    *(uint8_t*)0x7fff001fee3e = t922;
    *(uint8_t*)0x7fff001fee3d = t923;
    *(uint8_t*)0x7fff001fee3c = t924;
    *(uint8_t*)0x7fff001fee3b = t925;
    *(uint8_t*)0x7fff001fee3a = t926;
    *(uint8_t*)0x7fff001fee39 = t927;
    *(uint64_t*)0x7fff001fee38 = v17001;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t928;
    *(uint8_t*)0x7fff001fee66 = t929;
    *(uint8_t*)0x7fff001fee65 = t930;
    *(uint8_t*)0x7fff001fee64 = t931;
    *(uint8_t*)0x7fff001fee63 = t932;
    *(uint8_t*)0x7fff001fee62 = t933;
    *(uint8_t*)0x7fff001fee61 = t934;
    *(uint64_t*)0x7fff001fee60 = v17007;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t935;
    *(uint8_t*)0x7fff001fee7e = t936;
    *(uint8_t*)0x7fff001fee7d = t937;
    *(uint8_t*)0x7fff001fee7c = t938;
    *(uint8_t*)0x7fff001fee7b = t939;
    *(uint8_t*)0x7fff001fee7a = t940;
    *(uint8_t*)0x7fff001fee79 = t941;
    *(uint64_t*)0x7fff001fee78 = v17011;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t942;
    *(uint8_t*)0x7fff001fee86 = t943;
    *(uint8_t*)0x7fff001fee85 = t944;
    *(uint8_t*)0x7fff001fee84 = t945;
    *(uint8_t*)0x7fff001fee83 = t946;
    *(uint8_t*)0x7fff001fee82 = t947;
    *(uint8_t*)0x7fff001fee81 = t948;
    *(uint64_t*)0x7fff001fee80 = v17013;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t949;
    *(uint8_t*)0x7fff001feebe = t950;
    *(uint8_t*)0x7fff001feebd = t951;
    *(uint8_t*)0x7fff001feebc = t952;
    *(uint8_t*)0x7fff001feebb = t953;
    *(uint8_t*)0x7fff001feeba = t954;
    *(uint8_t*)0x7fff001feeb9 = t955;
    *(uint64_t*)0x7fff001feeb8 = v17021;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t956;
    *(uint8_t*)0x7fff001fee2e = t957;
    *(uint8_t*)0x7fff001fee2d = t958;
    *(uint8_t*)0x7fff001fee2c = t959;
    *(uint8_t*)0x7fff001fee2b = t960;
    *(uint8_t*)0x7fff001fee2a = t961;
    *(uint8_t*)0x7fff001fee29 = t962;
    *(uint64_t*)0x7fff001fee28 = v17033;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v17287;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t963;
    *(uint8_t*)0x7fff001fee2e = t964;
    *(uint8_t*)0x7fff001fee2d = t965;
    *(uint8_t*)0x7fff001fee2c = t966;
    *(uint8_t*)0x7fff001fee2b = t967;
    *(uint8_t*)0x7fff001fee2a = t968;
    *(uint8_t*)0x7fff001fee29 = t969;
    *(uint64_t*)0x7fff001fee28 = v17301;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v17335;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t970;
    *(uint8_t*)0x7fff001fee26 = t971;
    *(uint8_t*)0x7fff001fee25 = t972;
    *(uint8_t*)0x7fff001fee24 = t973;
    *(uint8_t*)0x7fff001fee23 = t974;
    *(uint8_t*)0x7fff001fee22 = t975;
    *(uint8_t*)0x7fff001fee21 = t976;
    *(uint64_t*)0x7fff001fee20 = v17348;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t977;
    *(uint8_t*)0x7fff001fee1e = t978;
    *(uint8_t*)0x7fff001fee1d = t979;
    *(uint8_t*)0x7fff001fee1c = t980;
    *(uint8_t*)0x7fff001fee1b = t981;
    *(uint8_t*)0x7fff001fee1a = t982;
    *(uint8_t*)0x7fff001fee19 = t983;
    *(uint64_t*)0x7fff001fee18 = v17051;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v17410;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t984;
    *(uint8_t*)0x7fff001fef1e = t985;
    *(uint8_t*)0x7fff001fef1d = t986;
    *(uint8_t*)0x7fff001fef1c = t987;
    *(uint8_t*)0x7fff001fef1b = t988;
    *(uint8_t*)0x7fff001fef1a = t989;
    *(uint8_t*)0x7fff001fef19 = t990;
    *(uint64_t*)0x7fff001fef18 = v17031;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t991;
    *(uint8_t*)0x7fff001fef26 = t992;
    *(uint8_t*)0x7fff001fef25 = t993;
    *(uint8_t*)0x7fff001fef24 = t994;
    *(uint8_t*)0x7fff001fef23 = t995;
    *(uint8_t*)0x7fff001fef22 = t996;
    *(uint8_t*)0x7fff001fef21 = t997;
    *(uint64_t*)0x7fff001fef20 = v17426;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t998;
    *(uint8_t*)0x7fff001fef2e = t999;
    *(uint8_t*)0x7fff001fef2d = t1000;
    *(uint8_t*)0x7fff001fef2c = t1001;
    *(uint8_t*)0x7fff001fef2b = t1002;
    *(uint8_t*)0x7fff001fef2a = t1003;
    *(uint8_t*)0x7fff001fef29 = t1004;
    *(uint64_t*)0x7fff001fef28 = v17035;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1005;
    *(uint8_t*)0x7fff001fef36 = t1006;
    *(uint8_t*)0x7fff001fef35 = t1007;
    *(uint8_t*)0x7fff001fef34 = t1008;
    *(uint8_t*)0x7fff001fef33 = t1009;
    *(uint8_t*)0x7fff001fef32 = t1010;
    *(uint8_t*)0x7fff001fef31 = t1011;
    *(uint64_t*)0x7fff001fef30 = v17037;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v17039;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1012;
    *(uint8_t*)0x7fff001fef56 = t1013;
    *(uint8_t*)0x7fff001fef55 = t1014;
    *(uint8_t*)0x7fff001fef54 = t1015;
    *(uint8_t*)0x7fff001fef53 = t1016;
    *(uint8_t*)0x7fff001fef52 = t1017;
    *(uint8_t*)0x7fff001fef51 = t1018;
    *(uint64_t*)0x7fff001fef50 = v17043;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v17045;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1019;
    *(uint8_t*)0x7fff001fef86 = t1020;
    *(uint8_t*)0x7fff001fef85 = t1021;
    *(uint8_t*)0x7fff001fef84 = t1022;
    *(uint8_t*)0x7fff001fef83 = t1023;
    *(uint8_t*)0x7fff001fef82 = t1024;
    *(uint8_t*)0x7fff001fef81 = t1025;
    *(uint64_t*)0x7fff001fef80 = v17423;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1026;
    *(uint8_t*)0x7fff001fef8e = t1027;
    *(uint8_t*)0x7fff001fef8d = t1028;
    *(uint8_t*)0x7fff001fef8c = t1029;
    *(uint8_t*)0x7fff001fef8b = t1030;
    *(uint8_t*)0x7fff001fef8a = t1031;
    *(uint8_t*)0x7fff001fef89 = t1032;
    *(uint64_t*)0x7fff001fef88 = v17053;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t1033;
    *(uint8_t*)0x7fff001fefa6 = t1034;
    *(uint8_t*)0x7fff001fefa5 = t1035;
    *(uint8_t*)0x7fff001fefa4 = t1036;
    *(uint8_t*)0x7fff001fefa3 = t1037;
    *(uint8_t*)0x7fff001fefa2 = t1038;
    *(uint8_t*)0x7fff001fefa1 = t1039;
    *(uint64_t*)0x7fff001fefa0 = v17057;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14267f647: mov qword ptr [r12 + 0x190], 0xffffffffffffffd0
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffd0;

    // 0x14267f65a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x41;
    *(uint8_t*)0x7fff001fefd1 = 0x9a;
    *(uint64_t*)0x7fff001fefd0 = v17726;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v17748;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1040;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v17114;
    *(uint8_t*)0x7fff001fee16 = v17115;
    *(uint8_t*)0x7fff001fee15 = v17116;
    *(uint8_t*)0x7fff001fee14 = v17117;
    *(uint8_t*)0x7fff001fee13 = v17118;
    *(uint8_t*)0x7fff001fee12 = v17119;
    *(uint8_t*)0x7fff001fee11 = v17120;
    *(uint8_t*)0x7fff001fee0f = v17095;
    *(uint8_t*)0x7fff001fee0e = v17096;
    *(uint8_t*)0x7fff001fee0d = v17097;
    *(uint8_t*)0x7fff001fee0c = v17098;
    *(uint8_t*)0x7fff001fee0b = v17099;
    *(uint8_t*)0x7fff001fee0a = v17100;
    *(uint8_t*)0x7fff001fee09 = v17101;
    *(uint128_t*)0x7fff001fee08 = v17781;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1041;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v17144;
    *(uint8_t*)0x7fff001fee36 = v17145;
    *(uint8_t*)0x7fff001fee35 = v17146;
    *(uint8_t*)0x7fff001fee34 = v17147;
    *(uint8_t*)0x7fff001fee33 = v17148;
    *(uint8_t*)0x7fff001fee32 = v17149;
    *(uint8_t*)0x7fff001fee31 = v17150;
    *(uint8_t*)0x7fff001fee2f = v17125;
    *(uint8_t*)0x7fff001fee2e = v17126;
    *(uint8_t*)0x7fff001fee2d = v17127;
    *(uint8_t*)0x7fff001fee2c = v17128;
    *(uint8_t*)0x7fff001fee2b = v17129;
    *(uint8_t*)0x7fff001fee2a = v17130;
    *(uint8_t*)0x7fff001fee29 = v17131;
    *(uint128_t*)0x7fff001fee28 = v17858;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1042;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v17185;
    *(uint8_t*)0x7fff001fee56 = v17186;
    *(uint8_t*)0x7fff001fee55 = v17187;
    *(uint8_t*)0x7fff001fee54 = v17188;
    *(uint8_t*)0x7fff001fee53 = v17189;
    *(uint8_t*)0x7fff001fee52 = v17190;
    *(uint8_t*)0x7fff001fee51 = v17191;
    *(uint8_t*)0x7fff001fee4f = v17174;
    *(uint8_t*)0x7fff001fee4e = v17175;
    *(uint8_t*)0x7fff001fee4d = v17176;
    *(uint8_t*)0x7fff001fee4c = v17177;
    *(uint8_t*)0x7fff001fee4b = v17178;
    *(uint8_t*)0x7fff001fee4a = v17179;
    *(uint8_t*)0x7fff001fee49 = v17180;
    *(uint128_t*)0x7fff001fee48 = v17935;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1043;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v17291;
    *(uint8_t*)0x7fff001fee96 = v17292;
    *(uint8_t*)0x7fff001fee95 = v17293;
    *(uint8_t*)0x7fff001fee94 = v17294;
    *(uint8_t*)0x7fff001fee93 = v17295;
    *(uint8_t*)0x7fff001fee92 = v17296;
    *(uint8_t*)0x7fff001fee91 = v17297;
    *(uint8_t*)0x7fff001fee8f = v17253;
    *(uint8_t*)0x7fff001fee8e = v17254;
    *(uint8_t*)0x7fff001fee8d = v17255;
    *(uint8_t*)0x7fff001fee8c = v17256;
    *(uint8_t*)0x7fff001fee8b = v17257;
    *(uint8_t*)0x7fff001fee8a = v17258;
    *(uint8_t*)0x7fff001fee89 = v17259;
    *(uint128_t*)0x7fff001fee88 = v18088;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3d;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1044;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v17481;
    *(uint8_t*)0x7fff001feef6 = v17482;
    *(uint8_t*)0x7fff001feef5 = v17483;
    *(uint8_t*)0x7fff001feef4 = v17484;
    *(uint8_t*)0x7fff001feef3 = v17485;
    *(uint8_t*)0x7fff001feef2 = v17486;
    *(uint8_t*)0x7fff001feef1 = v17487;
    *(uint8_t*)0x7fff001feeef = v17470;
    *(uint8_t*)0x7fff001feeee = v17471;
    *(uint8_t*)0x7fff001feeed = v17472;
    *(uint8_t*)0x7fff001feeec = v17473;
    *(uint8_t*)0x7fff001feeeb = v17474;
    *(uint8_t*)0x7fff001feeea = v17475;
    *(uint8_t*)0x7fff001feee9 = v17476;
    *(uint128_t*)0x7fff001feee8 = v18317;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1045;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v17503;
    *(uint8_t*)0x7fff001fef06 = v17504;
    *(uint8_t*)0x7fff001fef05 = v17505;
    *(uint8_t*)0x7fff001fef04 = v17506;
    *(uint8_t*)0x7fff001fef03 = v17507;
    *(uint8_t*)0x7fff001fef02 = v17508;
    *(uint8_t*)0x7fff001fef01 = v17509;
    *(uint8_t*)0x7fff001feeff = v17492;
    *(uint8_t*)0x7fff001feefe = v17493;
    *(uint8_t*)0x7fff001feefd = v17494;
    *(uint8_t*)0x7fff001feefc = v17495;
    *(uint8_t*)0x7fff001feefb = v17496;
    *(uint8_t*)0x7fff001feefa = v17497;
    *(uint8_t*)0x7fff001feef9 = v17498;
    *(uint128_t*)0x7fff001feef8 = v18356;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1046;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v17544;
    *(uint8_t*)0x7fff001fef26 = v17545;
    *(uint8_t*)0x7fff001fef25 = v17546;
    *(uint8_t*)0x7fff001fef24 = v17547;
    *(uint8_t*)0x7fff001fef23 = v17548;
    *(uint8_t*)0x7fff001fef22 = v17549;
    *(uint8_t*)0x7fff001fef21 = v17550;
    *(uint8_t*)0x7fff001fef1f = v17525;
    *(uint8_t*)0x7fff001fef1e = v17526;
    *(uint8_t*)0x7fff001fef1d = v17527;
    *(uint8_t*)0x7fff001fef1c = v17528;
    *(uint8_t*)0x7fff001fef1b = v17529;
    *(uint8_t*)0x7fff001fef1a = v17530;
    *(uint8_t*)0x7fff001fef19 = v17531;
    *(uint128_t*)0x7fff001fef18 = v18433;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1047;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v17604;
    *(uint8_t*)0x7fff001fef56 = v17605;
    *(uint8_t*)0x7fff001fef55 = v17606;
    *(uint8_t*)0x7fff001fef54 = v17607;
    *(uint8_t*)0x7fff001fef53 = v17608;
    *(uint8_t*)0x7fff001fef52 = v17609;
    *(uint8_t*)0x7fff001fef51 = v17610;
    *(uint8_t*)0x7fff001fef4f = v17585;
    *(uint8_t*)0x7fff001fef4e = v17586;
    *(uint8_t*)0x7fff001fef4d = v17587;
    *(uint8_t*)0x7fff001fef4c = v17588;
    *(uint8_t*)0x7fff001fef4b = v17589;
    *(uint8_t*)0x7fff001fef4a = v17590;
    *(uint8_t*)0x7fff001fef49 = v17591;
    *(uint128_t*)0x7fff001fef48 = v18548;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1048;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v17634;
    *(uint8_t*)0x7fff001fef66 = v17635;
    *(uint8_t*)0x7fff001fef65 = v17636;
    *(uint8_t*)0x7fff001fef64 = v17637;
    *(uint8_t*)0x7fff001fef63 = v17638;
    *(uint8_t*)0x7fff001fef62 = v17639;
    *(uint8_t*)0x7fff001fef61 = v17640;
    *(uint8_t*)0x7fff001fef5f = v17615;
    *(uint8_t*)0x7fff001fef5e = v17616;
    *(uint8_t*)0x7fff001fef5d = v17617;
    *(uint8_t*)0x7fff001fef5c = v17618;
    *(uint8_t*)0x7fff001fef5b = v17619;
    *(uint8_t*)0x7fff001fef5a = v17620;
    *(uint8_t*)0x7fff001fef59 = v17621;
    *(uint128_t*)0x7fff001fef58 = v18587;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1049;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v17645;
    *(uint8_t*)0x7fff001fef76 = v17646;
    *(uint8_t*)0x7fff001fef75 = v17647;
    *(uint8_t*)0x7fff001fef74 = v17648;
    *(uint8_t*)0x7fff001fef73 = v17649;
    *(uint8_t*)0x7fff001fef72 = v17650;
    *(uint8_t*)0x7fff001fef71 = v17651;
    *(uint8_t*)0x7fff001fef6f = v17626;
    *(uint8_t*)0x7fff001fef6e = v17627;
    *(uint8_t*)0x7fff001fef6d = v17628;
    *(uint8_t*)0x7fff001fef6c = v17629;
    *(uint8_t*)0x7fff001fef6b = v17630;
    *(uint8_t*)0x7fff001fef6a = v17631;
    *(uint8_t*)0x7fff001fef69 = v17632;
    *(uint128_t*)0x7fff001fef68 = v18626;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417a4513: mov qword ptr [rax - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t1050;
    *(uint8_t*)0x7fff001feff6 = t1051;
    *(uint8_t*)0x7fff001feff5 = t1052;
    *(uint8_t*)0x7fff001feff4 = t1053;
    *(uint8_t*)0x7fff001feff3 = t1054;
    *(uint8_t*)0x7fff001feff2 = t1055;
    *(uint8_t*)0x7fff001feff1 = t1056;
    *(uint64_t*)0x7fff001feff0 = v18764;

    // 0x1417a451b: mov qword ptr [rax - 0x10], 0xeac13b3
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0xe;
    *(uint8_t*)0x7fff001fefea = 0xac;
    *(uint8_t*)0x7fff001fefe9 = 0x13;
    *(uint64_t*)0x7fff001fefe8 = 0xeac13b3;

    // 0x1417a4523: mov qword ptr [rcx + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v18777;

    // 0x1417a452e: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v18801;

    // 0x1417a4536: mov qword ptr [r12 + 0x118], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v18777;

    // 0x1417a4545: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x42;
    *(uint8_t*)0x7fff001fef99 = 0x5e;
    *(uint64_t*)0x7fff001fef98 = v18831;
```
