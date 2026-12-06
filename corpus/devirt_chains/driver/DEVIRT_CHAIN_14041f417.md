# Devirtualized pseudocode — chain driver_14041f417

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f417` |
| seed | `0xafaaa33e3c266449` |
| insns_emulated | `2207` |
| expected_insns | `2063` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2009 |
| raw mem_writes | 1887 |
| stmts after lifting | 3896 |
| constant-only writes before fold | 2530 |
| constant-only writes after fold  | 2530 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1659 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v9428 ^ v9424)
    t2 = (v9430 * v9424)
    t3 = (v9441 >> 0x3c)
    t4 = (v9450 >> 0x20)
    t5 = (v9452 >> (zext<64>(extract<7:0>(v9443)) & 0x3f))
    t6 = (v9459 ^ v9437)
    t7 = (v9484 * v9424)
    t8 = (v9497 ^ v9495)
    t9 = (v9499 * v9495)
   t10 = (v9510 >> 0x3c)
   t11 = (v9519 >> 0x20)
   t12 = (v9521 >> (zext<64>(extract<7:0>(v9512)) & 0x3f))
   t13 = (v9528 ^ v9506)
   t14 = (v9535 * v9495)
   t15 = (v9542 ^ v9491)
   t16 = (v9553 ^ v9546)
   t17 = (v9564 ^ v9562)
   t18 = (v9566 * v9562)
   t19 = (v9577 >> 0x3c)
   t20 = (v9586 >> 0x20)
   t21 = (v9588 >> (zext<64>(extract<7:0>(v9579)) & 0x3f))
   t22 = (v9595 ^ v9573)
   t23 = (v9602 * v9562)
   t24 = (v9609 ^ v9491)
   t25 = (v9622 ^ v9620)
   t26 = (v9626 * v9620)
   t27 = (v9637 >> 0x3c)
   t28 = (v9646 >> 0x20)
   t29 = (v9648 >> (zext<64>(extract<7:0>(v9639)) & 0x3f))
   t30 = (v9662 ^ v9613)
   t31 = (v9664 | v9555)
   t32 = (v9655 ^ v9633)
   t33 = (v9678 * v9620)
   t34 = (v9685 ^ v9491)
   t35 = (v9696 ^ v9689)
   t36 = (v9698 | v9671)
   t37 = concat(0x0, ((v9829 == 1) ? 0x1 : 0x0))
   t38 = (v9835 ^ v9833)
   t39 = (v9837 * v9833)
   t40 = (v9848 >> 0x3c)
   t41 = (v9857 >> 0x20)
   t42 = (v9859 >> (zext<64>(extract<7:0>(v9850)) & 0x3f))
   t43 = (v9866 ^ v9844)
   t44 = (v9879 * v9833)
   t45 = (v9886 ^ v9491)
   t46 = (v9966 - v9813)
   t47 = (v9982 + v9974)
   t48 = zext<?>(v10018)
   t49 = (v9984 * v10019)
   t50 = (v10010 + v10028)
   t51 = (v10061 * v10053)
   t52 = (v10288 - v10266)
   t53 = (v10306 + v10304)
   t54 = (v10359 | v9777)
   t55 = (v10308 * v10361)
   t56 = (v10340 + v10379)
   t57 = concat(extract<63:8>(v10379), 0x1)
   t58 = concat(extract<63:8>(v10379), 0x0)
   t59 = (v10454 | v10032)
   t60 = concat(extract<63:8>(v10032), 0x1)
   t61 = concat(extract<63:8>(v10304), 0x1)
   t62 = concat(extract<63:8>(v10270), 0x0)
   t63 = (v10599 * v10581)
   t64 = (v10607 * v10605)
   t65 = extract<127:64>((zext<?>(v10607) * 0x2449036446c0494))
   t66 = (v10610 + v10601)
   t67 = (v10609 + v10622)
   t68 = ((v10632 + v10614) + zext<?>(v10626))
   t69 = (v10813 - v10807)
   t70 = (v10821 * v10837)
   t71 = (v10839 + v10829)
   t72 = (v10987 * v10980)
   t73 = (v10993 + v10989)
   t74 = (v10995 * v3384)
   t75 = (v11022 * v11018)
   t76 = (v11028 * v11020)
   t77 = (v11020 * v11039)
   t78 = (v11241 * v10837)
   t79 = (v11249 + v11259)
   t80 = (v11271 * v10980)
   t81 = (v11277 + v11273)
   t82 = (v11279 * v3410)
   t83 = (v11586 | v11257)
   t84 = (v11588 | v10780)
   t85 = (v11604 * v11595)
   t86 = (v11670 * v10980)
   t87 = (v11676 + v11672)
   t88 = (v11678 * v3449)
   t89 = (v12048 - v11862)
   t90 = (v12066 + v11838)
   t91 = (v12443 - v12461)
   t92 = (v12465 * v12491)
   t93 = (v12518 * v12520)
   t94 = (v12528 * v12526)
   t95 = extract<127:64>((zext<?>(v12528) * 0x7d23fb70c4dc656))
   t96 = (v12531 + v12522)
   t97 = (v12530 + v12543)
   t98 = ((v12553 + v12535) + zext<?>(v12547))
   t99 = (v12644 * v12646)
  t100 = (v12646 - v12668)
  t101 = -(v12684)
  t102 = (v12652 - v12684)
  t103 = (v12744 - v12740)
  t104 = (v12752 * v12491)
  t105 = (v12772 + v12740)
  t106 = (v12780 + v12760)
  t107 = (v12807 * v12520)
  t108 = (v12815 * v12813)
  t109 = extract<127:64>((zext<?>(v12815) * 0x6ff23faefd774066))
  t110 = (v12818 + v12809)
  t111 = (v12817 + v12830)
  t112 = ((v12840 + v12822) + zext<?>(v12834))
  t113 = (v13077 + v13075)
  t114 = (v13079 * v13111)
  t115 = (v13127 + v13113)
  t116 = (v13238 * v13111)
  t117 = (v13282 + v13246)
  t118 = (v13298 + v13290)
  t119 = (v13300 + v10034)
  t120 = (v13398 * v13613)
  t121 = (v13619 >> 0x20)
  t122 = (v13628 >> 0x3c)
  t123 = (v13621 >> (zext<64>(extract<7:0>(v13630)) & 0x3f))
  t124 = (v13637 ^ v13615)
  t125 = (v13646 * v13613)
  t126 = (v13653 ^ v13609)
  t127 = (v13664 * v13657)
  t128 = (v13670 ^ v13666)
  t129 = concat(extract<63:8>(v13672), 0x0)
  t130 = concat(extract<63:8>(v13672), 0x8)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v3332)
  t216 = extract<55:48>(v3332)
  t217 = extract<47:40>(v3332)
  t218 = extract<39:32>(v3332)
  t219 = extract<31:24>(v3332)
  t220 = extract<23:16>(v3332)
  t221 = extract<15:8>(v3332)
  t222 = extract<63:56>(v3371)
  t223 = extract<55:48>(v3371)
  t224 = extract<47:40>(v3371)
  t225 = extract<39:32>(v3371)
  t226 = extract<31:24>(v3371)
  t227 = extract<23:16>(v3371)
  t228 = extract<15:8>(v3371)
  t229 = extract<63:56>(v3397)
  t230 = extract<55:48>(v3397)
  t231 = extract<47:40>(v3397)
  t232 = extract<39:32>(v3397)
  t233 = extract<31:24>(v3397)
  t234 = extract<23:16>(v3397)
  t235 = extract<15:8>(v3397)
  t236 = extract<63:56>(v3410)
  t237 = extract<55:48>(v3410)
  t238 = extract<47:40>(v3410)
  t239 = extract<39:32>(v3410)
  t240 = extract<31:24>(v3410)
  t241 = extract<23:16>(v3410)
  t242 = extract<15:8>(v3410)
  t243 = extract<63:56>(v3436)
  t244 = extract<55:48>(v3436)
  t245 = extract<47:40>(v3436)
  t246 = extract<39:32>(v3436)
  t247 = extract<31:24>(v3436)
  t248 = extract<23:16>(v3436)
  t249 = extract<15:8>(v3436)
  t250 = extract<63:56>(v3449)
  t251 = extract<55:48>(v3449)
  t252 = extract<47:40>(v3449)
  t253 = extract<39:32>(v3449)
  t254 = extract<31:24>(v3449)
  t255 = extract<23:16>(v3449)
  t256 = extract<15:8>(v3449)
  t257 = extract<63:56>(v3462)
  t258 = extract<55:48>(v3462)
  t259 = extract<47:40>(v3462)
  t260 = extract<39:32>(v3462)
  t261 = extract<31:24>(v3462)
  t262 = extract<23:16>(v3462)
  t263 = extract<15:8>(v3462)
  t264 = extract<63:56>(v3501)
  t265 = extract<55:48>(v3501)
  t266 = extract<47:40>(v3501)
  t267 = extract<39:32>(v3501)
  t268 = extract<31:24>(v3501)
  t269 = extract<23:16>(v3501)
  t270 = extract<15:8>(v3501)
  t271 = extract<63:56>(v9890)
  t272 = extract<55:48>(v9890)
  t273 = extract<47:40>(v9890)
  t274 = extract<39:32>(v9890)
  t275 = extract<31:24>(v9890)
  t276 = extract<23:16>(v9890)
  t277 = extract<15:8>(v9890)
  t278 = (extract<31:0>(v9831) & 0x1)
  t279 = extract<63:56>(v10034)
  t280 = extract<55:48>(v10034)
  t281 = extract<47:40>(v10034)
  t282 = extract<39:32>(v10034)
  t283 = extract<31:24>(v10034)
  t284 = extract<23:16>(v10034)
  t285 = extract<15:8>(v10034)
  t286 = extract<63:56>(v10032)
  t287 = extract<55:48>(v10032)
  t288 = extract<47:40>(v10032)
  t289 = extract<39:32>(v10032)
  t290 = extract<31:24>(v10018)
  t291 = extract<23:16>(v10018)
  t292 = extract<15:8>(v10018)
  t293 = extract<63:56>(v10361)
  t294 = extract<55:48>(v10361)
  t295 = extract<47:40>(v10361)
  t296 = extract<39:32>(v10361)
  t297 = extract<31:24>(v10361)
  t298 = extract<23:16>(v10361)
  t299 = extract<15:8>(v10361)
  t300 = extract<63:56>(v10581)
  t301 = extract<55:48>(v10581)
  t302 = extract<47:40>(v10581)
  t303 = extract<39:32>(v10581)
  t304 = extract<31:24>(v10581)
  t305 = extract<23:16>(v10581)
  t306 = extract<15:8>(v10581)
  t307 = extract<63:56>(v11003)
  t308 = extract<55:48>(v11003)
  t309 = extract<47:40>(v11003)
  t310 = extract<39:32>(v11003)
  t311 = extract<31:24>(v11003)
  t312 = extract<23:16>(v11003)
  t313 = extract<15:8>(v11003)
  t314 = extract<63:56>(v11451)
  t315 = extract<55:48>(v11451)
  t316 = extract<47:40>(v11451)
  t317 = extract<39:32>(v11451)
  t318 = extract<31:24>(v11451)
  t319 = extract<23:16>(v11451)
  t320 = extract<15:8>(v11451)
  t321 = extract<63:56>(v10383)
  t322 = extract<55:48>(v10383)
  t323 = extract<47:40>(v10383)
  t324 = extract<39:32>(v10383)
  t325 = extract<31:24>(v10383)
  t326 = extract<23:16>(v10383)
  t327 = extract<15:8>(v10383)
  t328 = extract<63:56>(v10843)
  t329 = extract<55:48>(v10843)
  t330 = extract<47:40>(v10843)
  t331 = extract<39:32>(v10843)
  t332 = extract<31:24>(v10843)
  t333 = extract<23:16>(v10843)
  t334 = extract<15:8>(v10843)
  t335 = extract<63:56>(v11512)
  t336 = extract<55:48>(v11512)
  t337 = extract<47:40>(v11512)
  t338 = extract<39:32>(v11512)
  t339 = extract<31:24>(v11512)
  t340 = extract<23:16>(v11512)
  t341 = extract<15:8>(v11512)
  t342 = extract<63:56>(v11263)
  t343 = extract<55:48>(v11263)
  t344 = extract<47:40>(v11263)
  t345 = extract<39:32>(v11263)
  t346 = extract<31:24>(v11263)
  t347 = extract<23:16>(v11263)
  t348 = extract<15:8>(v11263)
  t349 = extract<63:56>(v11287)
  t350 = extract<55:48>(v11287)
  t351 = extract<47:40>(v11287)
  t352 = extract<39:32>(v11287)
  t353 = extract<31:24>(v11287)
  t354 = extract<23:16>(v11287)
  t355 = extract<15:8>(v11287)
  t356 = extract<63:56>(v11616)
  t357 = extract<55:48>(v11616)
  t358 = extract<47:40>(v11616)
  t359 = extract<39:32>(v11616)
  t360 = extract<31:24>(v11616)
  t361 = extract<23:16>(v11616)
  t362 = extract<15:8>(v11616)
  t363 = extract<63:56>(v11686)
  t364 = extract<55:48>(v11686)
  t365 = extract<47:40>(v11686)
  t366 = extract<39:32>(v11686)
  t367 = extract<31:24>(v11686)
  t368 = extract<23:16>(v11686)
  t369 = extract<15:8>(v11686)
  t370 = extract<63:56>(v12497)
  t371 = extract<55:48>(v12497)
  t372 = extract<47:40>(v12497)
  t373 = extract<39:32>(v12497)
  t374 = extract<31:24>(v12497)
  t375 = extract<23:16>(v12497)
  t376 = extract<15:8>(v12497)
  t377 = extract<63:56>(v12788)
  t378 = extract<55:48>(v12788)
  t379 = extract<47:40>(v12788)
  t380 = extract<39:32>(v12788)
  t381 = extract<31:24>(v12788)
  t382 = extract<23:16>(v12788)
  t383 = extract<15:8>(v12788)
  t384 = extract<63:56>(v13135)
  t385 = extract<55:48>(v13135)
  t386 = extract<47:40>(v13135)
  t387 = extract<39:32>(v13135)
  t388 = extract<31:24>(v13135)
  t389 = extract<23:16>(v13135)
  t390 = extract<15:8>(v13135)
  t391 = extract<63:56>(v13378)
  t392 = extract<55:48>(v13378)
  t393 = extract<47:40>(v13378)
  t394 = extract<39:32>(v13378)
  t395 = extract<31:24>(v13378)
  t396 = extract<23:16>(v13378)
  t397 = extract<15:8>(v13378)
  t398 = extract<63:56>(v13354)
  t399 = extract<55:48>(v13354)
  t400 = extract<47:40>(v13354)
  t401 = extract<39:32>(v13354)
  t402 = extract<31:24>(v13354)
  t403 = extract<23:16>(v13354)
  t404 = extract<15:8>(v13354)
  t405 = extract<63:56>(v13376)
  t406 = extract<55:48>(v13376)
  t407 = extract<47:40>(v13376)
  t408 = extract<39:32>(v13376)
  t409 = extract<31:24>(v13376)
  t410 = extract<23:16>(v13376)
  t411 = extract<15:8>(v13376)
  t412 = extract<63:56>(v13352)
  t413 = extract<55:48>(v13352)
  t414 = extract<47:40>(v13352)
  t415 = extract<39:32>(v13352)
  t416 = extract<31:24>(v13352)
  t417 = extract<23:16>(v13352)
  t418 = extract<15:8>(v13352)
  t419 = extract<63:56>(v13362)
  t420 = extract<55:48>(v13362)
  t421 = extract<47:40>(v13362)
  t422 = extract<39:32>(v13362)
  t423 = extract<31:24>(v13362)
  t424 = extract<23:16>(v13362)
  t425 = extract<15:8>(v13362)
  t426 = extract<63:56>(v13394)
  t427 = extract<55:48>(v13394)
  t428 = extract<47:40>(v13394)
  t429 = extract<39:32>(v13394)
  t430 = extract<31:24>(v13394)
  t431 = extract<23:16>(v13394)
  t432 = extract<15:8>(v13394)
  t433 = extract<63:56>(v13392)
  t434 = extract<55:48>(v13392)
  t435 = extract<47:40>(v13392)
  t436 = extract<39:32>(v13392)
  t437 = extract<31:24>(v13392)
  t438 = extract<23:16>(v13392)
  t439 = extract<15:8>(v13392)
  t440 = (v13672 - 0x40)
  t441 = (v13672 - 0x320)
  t442 = extract<63:56>(v13611)
  t443 = extract<55:48>(v13611)
  t444 = extract<47:40>(v13611)
  t445 = extract<39:32>(v13611)
  t446 = extract<31:24>(v13611)
  t447 = extract<23:16>(v13611)
  t448 = extract<15:8>(v13611)
  t449 = extract<63:56>(v13672)
  t450 = extract<55:48>(v13672)
  t451 = extract<47:40>(v13672)
  t452 = extract<39:32>(v13672)
  t453 = extract<31:24>(v13672)
  t454 = extract<23:16>(v13672)
  t455 = extract<15:8>(v13672)
  t456 = extract<63:56>(v13609)
  t457 = extract<55:48>(v13609)
  t458 = extract<47:40>(v13609)
  t459 = extract<39:32>(v13609)
  t460 = extract<31:24>(v13609)
  t461 = extract<23:16>(v13609)
  t462 = extract<15:8>(v13609)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142212208: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3f5d0: mov rbp, rsp
    rbp = v2770;

    // 0x141c3f5da: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141c3f5e2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c3f5f1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141c3f621: mov rsi, rcx
    rsi = v2831;

    // 0x141c3f624: mov r8, rcx
    r8 = v2831;

    // 0x141c3f627: xor rsi, rdx
    rsi = v2833;

    // 0x141c3f62e: mov rcx, rsi
    rcx = v2846;

    // 0x141c3f635: mov rdi, rsi
    rdi = v2846;

    // 0x141c3f642: mov r15, r9
    r15 = v2875;

    // 0x141c3f650: mov r10, rdi
    r10 = v2903;

    // 0x141c3f65d: mov rdi, r8
    rdi = v2837;

    // 0x141c3f660: mov r9, r8
    r9 = v2837;

    // 0x141c3f663: xor rdi, rsi
    rdi = v2909;

    // 0x141c3f66a: mov rcx, rdi
    rcx = v2922;

    // 0x141c3f671: mov r8, rdi
    r8 = v2922;

    // 0x141c3f692: mov rbx, r10
    rbx = v2907;

    // 0x141c3f6b3: mov r8, r9
    r8 = v2913;

    // 0x141c3f6b6: mov r10, r9
    r10 = v2913;

    // 0x141c3f6c0: xor r8, rsi
    r8 = v2994;

    // 0x141c3f6c7: mov rcx, r8
    rcx = v3018;

    // 0x141c3f6ce: mov r9, r8
    r9 = v3018;

    // 0x141c3f6fc: or rcx, rdi
    rcx = v2983;

    // 0x141c3f70d: mov r8, r10
    r8 = v2998;

    // 0x141c3f710: xor r8, rdi
    r8 = v3105;

    // 0x141c3f717: mov rcx, r8
    rcx = v3116;

    // 0x141c3f71e: mov r9, r8
    r9 = v3116;

    // 0x141c3f752: imul rcx, rdi
    rcx = v3188;

    // 0x141c3f756: mov r9, rdi
    r9 = v3181;

    // 0x141c3f777: mov rsi, r8
    rsi = v3226;

    // 0x141c3f77a: mov r10, r8
    r10 = v3226;

    // 0x141c3f794: imul rdx, rdi
    rdx = v3270;

    // 0x141c3f798: mov r8, rdi
    r8 = v3224;

    // 0x141c3f7a2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c3f7ad: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141c3f7d1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c3f7e9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c3f7f5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c3f804: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c3f813: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c3f822: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c3f831: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c3f85e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3f8aa: mov r13, rcx
    r13 = v3542;

    // 0x141c3f8ad: mov rdi, rcx
    rdi = v3542;

    // 0x141c3f8cc: mov rsi, rdx
    rsi = v3615;

    // 0x141c3f8d3: or rax, rsi
    rax = v3564;

    // 0x141c3f8d6: mov rsi, rdi
    rsi = v3573;

    // 0x141c3f8d9: mov r14, rdi
    r14 = v3573;

    // 0x141c3f8e7: mov rdi, rsi
    rdi = v3659;

    // 0x141c3f90f: or rax, rsi
    rax = v3719;

    // 0x141c3f919: mov rcx, r15
    rcx = v3733;

    // 0x141c3f91f: imul rcx, r9
    rcx = v3737;

    // 0x141c3f923: mov rdx, r10
    rdx = v3230;

    // 0x141c3f92f: imul rdx, r8
    rdx = v3767;

    // 0x141c3f941: mov rdx, rcx
    rdx = v3779;

    // 0x141c3f944: mov r11, rcx
    r11 = v3779;

    // 0x141c3f947: xor rdx, rax
    rdx = v3781;

    // 0x141c3f94e: mov rcx, rdx
    rcx = v3794;

    // 0x141c3f955: mov rsi, rdx
    rsi = v3794;

    // 0x141c3f966: mov rdi, rsi
    rdi = v3830;

    // 0x141c3f973: mov rdx, r11
    rdx = v3785;

    // 0x141c3f976: xor rdx, rax
    rdx = v3836;

    // 0x141c3f97d: mov rcx, rdx
    rcx = v3847;

    // 0x141c3f984: mov rsi, rdx
    rsi = v3847;

    // 0x141c3f998: mov r8, rdi
    r8 = v3834;

    // 0x141c3f9b2: mov rsi, r11
    rsi = v3785;

    // 0x141c3f9b5: xor rsi, rdx
    rsi = v3905;

    // 0x141c3f9bc: mov rcx, rsi
    rcx = v3916;

    // 0x141c3f9c3: mov rdi, rsi
    rdi = v3916;

    // 0x141c3fa09: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa0c: xor rdx, rax
    rdx = v4019;

    // 0x141c3fa13: mov rcx, rdx
    rcx = v4030;

    // 0x141c3fa1a: mov rsi, rdx
    rsi = v4030;

    // 0x141c3fa5a: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa5d: xor rdx, rax
    rdx = v4115;

    // 0x141c3fa64: mov rcx, rdx
    rcx = v4126;

    // 0x141c3fa6b: mov rsi, rdx
    rsi = v4126;

    // 0x141c3fa86: mov rdx, r11
    rdx = v3785;

    // 0x141c3fa89: xor rdx, rax
    rdx = v4166;

    // 0x141c3fa90: mov rcx, rdx
    rcx = v4177;

    // 0x141c3fa97: mov rdi, rdx
    rdi = v4177;

    // 0x141c3faca: mov r10, rax
    r10 = v4245;

    // 0x141c3faea: mov rdi, rdx
    rdi = v4235;

    // 0x141c3faed: mov r12, rdx
    r12 = v4235;

    // 0x141c3fb0c: mov r9, rsi
    r9 = v4278;

    // 0x141c3fb7b: mov rsi, r11
    rsi = v3785;

    // 0x141c3fb7e: xor rsi, rdx
    rsi = v4497;

    // 0x141c3fb85: mov rcx, rsi
    rcx = v4508;

    // 0x141c3fb8c: mov r9, rsi
    r9 = v4508;

    // 0x141c3fb99: mov rbx, r9
    rbx = v4537;

    // 0x141c3fba6: mov r9, r11
    r9 = v3785;

    // 0x141c3fba9: xor r11, rsi
    r11 = v4546;

    // 0x141c3fbb0: mov rcx, r11
    rcx = v4557;

    // 0x141c3fbb7: mov r13, r11
    r13 = v4557;

    // 0x141c3fbf9: mov rsi, r9
    rsi = v4548;

    // 0x141c3fbfc: xor rsi, rdx
    rsi = v4638;

    // 0x141c3fc03: mov rcx, rsi
    rcx = v4649;

    // 0x141c3fc0a: mov r11, rsi
    r11 = v4649;

    // 0x141c3fc1b: mov r13, rbx
    r13 = v4586;

    // 0x141c3fc50: mov rsi, r9
    rsi = v4548;

    // 0x141c3fc53: xor rsi, rdx
    rsi = v4747;

    // 0x141c3fc5a: mov rcx, rsi
    rcx = v4758;

    // 0x141c3fc61: mov r11, rsi
    r11 = v4758;

    // 0x141c3fcaa: mov r13, r9
    r13 = v4548;

    // 0x141c3fcad: xor r13, rsi
    r13 = v4852;

    // 0x141c3fcb4: mov rcx, r13
    rcx = v4874;

    // 0x141c3fcbb: mov r11, r13
    r11 = v4874;

    // 0x141c3fcd2: xor r9, r13
    r9 = v4910;

    // 0x141c3fcd9: mov rcx, r9
    rcx = v4919;

    // 0x141c3fce0: mov rax, r9
    rax = v4919;

    // 0x141c3fd18: mov r9, rax
    r9 = v4991;

    // 0x141c3fd1f: mov r10, qword ptr [rbp - 0x98]
    r10 = v3573;

    // 0x141c3fd33: mov r13, r15
    r13 = v4981;

    // 0x141c3fd45: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3575;

    // 0x141c3fd4c: mov rax, rsi
    rax = v5060;

    // 0x141c3fd5a: mov rax, r15
    rax = v4981;

    // 0x141c3fd82: mov rax, rsi
    rax = v5166;

    // 0x141c3fd9d: add rdx, rdi
    rdx = v5192;

    // 0x141c3fdb4: add rdx, rcx
    rdx = v5194;

    // 0x141c3fdb7: add rdi, rcx
    rdi = v5218;

    // 0x141c3fdba: sub r13, rcx
    r13 = v5224;

    // 0x141c3fdc5: add rdx, rdi
    rdx = v5232;

    // 0x141c3fdc8: sub r13, rdi
    r13 = v5248;

    // 0x141c3fdcb: mov rax, qword ptr [rbp - 0x38]
    rax = v4235;

    // 0x141c3fdd7: mov r11, r10
    r11 = v5011;

    // 0x141c3fdda: imul r13, qword ptr [rbp - 0x28]
    r13 = v5276;

    // 0x141c3fe0e: mov r14, rbx
    r14 = v5183;

    // 0x141c3fe16: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4086;

    // 0x141c3fe2c: mov r13, rax
    r13 = v5407;

    // 0x141c3fe3d: mov rdi, rcx
    rdi = v5405;

    // 0x141c3fe40: mov r10, rcx
    r10 = v5405;

    // 0x141c3fe43: xor rdi, rax
    rdi = v5422;

    // 0x141c3fe4a: mov rcx, rdi
    rcx = v5435;

    // 0x141c3fe51: mov rdx, rdi
    rdx = v5435;

    // 0x141c3fe6c: mov r8, r10
    r8 = v5426;

    // 0x141c3fe6f: xor r8, rdi
    r8 = v5475;

    // 0x141c3fe76: mov rcx, r8
    rcx = v5486;

    // 0x141c3fe7d: mov rax, r8
    rax = v5486;

    // 0x141c3fea8: mov r8, r10
    r8 = v5426;

    // 0x141c3feab: mov rbx, r10
    rbx = v5426;

    // 0x141c3feb2: xor r8, rdx
    r8 = v5542;

    // 0x141c3feb9: mov rcx, r8
    rcx = v5566;

    // 0x141c3fec0: mov r10, r8
    r10 = v5566;

    // 0x141c3fee3: or rcx, rdi
    rcx = v5535;

    // 0x141c3fef3: mov r8, rbx
    r8 = v5546;

    // 0x141c3fef6: xor r8, rdi
    r8 = v5638;

    // 0x141c3fefd: mov rcx, r8
    rcx = v5649;

    // 0x141c3ff04: mov rbx, r8
    rbx = v5649;

    // 0x141c3ff36: mov rdx, r10
    rdx = v5715;

    // 0x141c3ff39: or rdx, r13
    rdx = v5732;

    // 0x141c3ff47: mov rcx, rax
    rcx = v5752;

    // 0x141c3ff4d: mov r8, rcx
    r8 = v5756;

    // 0x141c3ff50: imul r8, rdx
    r8 = v5764;

    // 0x141c3ff66: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5060;

    // 0x141c3ff6c: mov r11, rbx
    r11 = v5806;

    // 0x141c3ff96: imul rax, r10
    rax = v5882;

    // 0x141c3ffa5: add r8, rdi
    r8 = v5766;

    // 0x141c3ffb5: lea rdx, [r9 + rdi]
    rdx = v5770;

    // 0x141c3ffb9: sub rax, rdi
    rax = v5932;

    // 0x141c3ffbc: mov r12, qword ptr [rbp - 0x58]
    r12 = v3181;

    // 0x141c3ffc4: add rdx, rcx
    rdx = v5940;

    // 0x141c3ffc7: sub rax, rcx
    rax = v5942;

    // 0x141c3ffca: imul rax, qword ptr [rbp - 0x28]
    rax = v5964;

    // 0x141c3ffdc: mov rdi, rcx
    rdi = v5976;

    // 0x141c3ffdf: mov r11, rcx
    r11 = v5976;

    // 0x141c3ffe2: xor rdi, rsi
    rdi = v5978;

    // 0x141c3ffe9: mov rcx, rdi
    rcx = v5991;

    // 0x141c3fff0: mov rdx, rdi
    rdx = v5991;

    // 0x141c40007: mov r9, r11
    r9 = v5982;

    // 0x141c4000a: xor r9, r8
    r9 = v6027;

    // 0x141c40011: mov rcx, r9
    rcx = v6038;

    // 0x141c40018: mov rdi, r9
    rdi = v6038;

    // 0x141c4003a: mov r8, r11
    r8 = v5982;

    // 0x141c4003d: mov rbx, r11
    rbx = v5982;

    // 0x141c40047: xor r8, rsi
    r8 = v6089;

    // 0x141c4004e: mov rcx, r8
    rcx = v6113;

    // 0x141c40055: mov r9, r8
    r9 = v6113;

    // 0x141c4008d: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141c40097: mov r13, qword ptr [rbp - 0x48]
    r13 = v2875;

    // 0x141c4009b: mov rdi, r13
    rdi = v6189;

    // 0x141c400a1: mov r15, rax
    r15 = v6182;

    // 0x141c400b3: or r11, rcx
    r11 = v6144;

    // 0x141c400c4: xor rbx, r11
    rbx = v6229;

    // 0x141c400cb: mov rcx, rbx
    rcx = v6238;

    // 0x141c400d2: mov r14, rbx
    r14 = v6238;

    // 0x141c400fa: mov rax, qword ptr [rbp - 0x10]
    rax = v5734;

    // 0x141c40101: or rcx, r10
    rcx = v6304;

    // 0x141c40104: mov rdx, rax
    rdx = v6313;

    // 0x141c4010b: imul rdx, rdi
    rdx = v6205;

    // 0x141c4010f: mov rsi, rcx
    rsi = v6320;

    // 0x141c40112: imul rsi, rdi
    rsi = v6205;

    // 0x141c40119: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4991;

    // 0x141c40124: sub rdi, rsi
    rdi = v6364;

    // 0x141c40127: mov r11, r12
    r11 = v5950;

    // 0x141c4012e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3243;

    // 0x141c40132: mov r10, r8
    r10 = v6386;

    // 0x141c4013b: sub r10, rsi
    r10 = v6398;

    // 0x141c4013e: sub r10, rdi
    r10 = v6406;

    // 0x141c4014e: mov r14, qword ptr [rbp - 0x70]
    r14 = v2792;

    // 0x141c40158: add r15, rsi
    r15 = v6442;

    // 0x141c4015b: add r15, rdi
    r15 = v6450;

    // 0x141c4015e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3224;

    // 0x141c40162: imul r10, r12
    r10 = v6424;

    // 0x141c4017a: mov rsi, r9
    rsi = v6180;

    // 0x141c4017d: mov rdx, r13
    rdx = v6189;

    // 0x141c40190: mov r15, rax
    r15 = v6313;

    // 0x141c40193: imul r15, rdx
    r15 = v6514;

    // 0x141c40197: mov r9, rcx
    r9 = v6320;

    // 0x141c4019a: imul r9, rdx
    r9 = v6514;

    // 0x141c401a8: sub rdx, r9
    rdx = v6546;

    // 0x141c401b5: sub r8, r9
    r8 = v6574;

    // 0x141c401b8: sub r8, rdx
    r8 = v6582;

    // 0x141c401c1: mov r13, r14
    r13 = v6432;

    // 0x141c401c7: add rdi, r9
    rdi = v6616;

    // 0x141c401ca: add rdi, rdx
    rdi = v6624;

    // 0x141c401cd: imul r8, r12
    r8 = v6598;

    // 0x141c401e2: mov r14, rsi
    r14 = v6500;

    // 0x141c401e8: mov r8, qword ptr [rbp - 0x48]
    r8 = v2875;

    // 0x141c401ec: mov rdi, r8
    rdi = v6674;

    // 0x141c401ff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6313;

    // 0x141c40203: mov r9, rsi
    r9 = v6696;

    // 0x141c40206: imul r9, rdx
    r9 = v6688;

    // 0x141c4020a: mov rdi, rcx
    rdi = v6320;

    // 0x141c4020d: imul rdi, rdx
    rdi = v6688;

    // 0x141c4021b: sub rdx, rdi
    rdx = v6722;

    // 0x141c4021e: add rdi, r9
    rdi = v6700;

    // 0x141c40238: sub r9, rdx
    r9 = v6767;

    // 0x141c4024e: add rax, rdx
    rax = v6801;

    // 0x141c40251: imul r10, r12
    r10 = v6785;

    // 0x141c4026c: mov rdi, r8
    rdi = v6674;

    // 0x141c4027f: mov rax, rsi
    rax = v6696;

    // 0x141c40282: imul rax, rdx
    rax = v6861;

    // 0x141c40286: imul rcx, rdx
    rcx = v6861;

    // 0x141c40294: sub rdx, rcx
    rdx = v6891;

    // 0x141c40297: add rcx, rax
    rcx = v6871;

    // 0x141c402b1: sub rax, rdx
    rax = v6936;

    // 0x141c402c1: mov rax, r9
    rax = v6842;

    // 0x141c402ca: add rax, rdx
    rax = v6972;

    // 0x141c402cd: imul rdi, r12
    rdi = v6954;

    // 0x141c40319: imul rdx, r12
    rdx = v7039;

    // 0x141c40331: mov r13, qword ptr [rbp - 0x68]
    r13 = v4548;

    // 0x141c40335: mov rdx, r13
    rdx = v7090;

    // 0x141c40338: xor rdx, rax
    rdx = v7088;

    // 0x141c4033f: mov rcx, rdx
    rcx = v7101;

    // 0x141c40346: mov rdi, rdx
    rdi = v7101;

    // 0x141c40368: mov rax, qword ptr [rbp - 0x88]
    rax = v5982;

    // 0x141c40373: or rax, r13
    rax = v7090;

    // 0x141c40380: mov r9, rax
    r9 = v7167;

    // 0x141c40383: xor r9, rdi
    r9 = v7174;

    // 0x141c4038a: mov rcx, r9
    rcx = v7185;

    // 0x141c40391: mov rdx, r9
    rdx = v7185;

    // 0x141c403a5: mov r11, rax
    r11 = v7167;

    // 0x141c403a8: xor r11, r10
    r11 = v7214;

    // 0x141c403af: mov rcx, r11
    rcx = v7225;

    // 0x141c403b6: mov rbx, r11
    rbx = v7225;

    // 0x141c403e8: mov r10, rax
    r10 = v7167;

    // 0x141c403eb: xor r10, rdi
    r10 = v7292;

    // 0x141c403f2: mov rcx, r10
    rcx = v7303;

    // 0x141c403f9: mov r11, r10
    r11 = v7303;

    // 0x141c4043c: mov r10, rax
    r10 = v7167;

    // 0x141c4043f: xor r10, r9
    r10 = v7390;

    // 0x141c40446: mov rcx, r10
    rcx = v7401;

    // 0x141c4044d: mov r11, r10
    r11 = v7401;

    // 0x141c4047a: mov r11, rcx
    r11 = v7475;

    // 0x141c40487: xor rax, r10
    rax = v7479;

    // 0x141c4048e: mov rcx, rax
    rcx = v7488;

    // 0x141c40495: mov r9, rax
    r9 = v7488;

    // 0x141c4049c: shr r9, cl
    r9 = v7503;

    // 0x141c404a2: mov rbx, r11
    rbx = v7517;

    // 0x141c404b3: mov r11, r13
    r11 = v7090;

    // 0x141c404ba: mov rax, qword ptr [rbp - 0x50]
    rax = v5426;

    // 0x141c404cc: mov r10, rdi
    r10 = v7566;

    // 0x141c404cf: xor r10, rdx
    r10 = v7568;

    // 0x141c404d6: mov rcx, r10
    rcx = v7579;

    // 0x141c404dd: mov rax, r10
    rax = v7579;

    // 0x141c404f4: mov r14, rcx
    r14 = v7610;

    // 0x141c4050f: mov r9, rdi
    r9 = v7566;

    // 0x141c40512: xor r9, rdx
    r9 = v7642;

    // 0x141c40519: mov rcx, r9
    rcx = v7653;

    // 0x141c40520: mov r10, r9
    r10 = v7653;

    // 0x141c40531: sub r14, rsi
    r14 = v7618;

    // 0x141c40564: mov r10, rdi
    r10 = v7566;

    // 0x141c40567: xor r10, rdx
    r10 = v7747;

    // 0x141c4056e: mov rcx, r10
    rcx = v7758;

    // 0x141c40575: mov rbx, r10
    rbx = v7758;

    // 0x141c405af: mov r10, rdi
    r10 = v7566;

    // 0x141c405b2: xor r10, r9
    r10 = v7834;

    // 0x141c405b9: mov rcx, r10
    rcx = v7845;

    // 0x141c405c0: mov rbx, r10
    rbx = v7845;

    // 0x141c405f2: mov r15, rcx
    r15 = v7910;

    // 0x141c40603: mov r9, rdi
    r9 = v7566;

    // 0x141c40606: xor r9, rdx
    r9 = v7930;

    // 0x141c4060d: mov rcx, r9
    rcx = v7941;

    // 0x141c40614: mov r10, r9
    r10 = v7941;

    // 0x141c40628: mov r12, r10
    r12 = v7981;

    // 0x141c4063c: mov r9, r13
    r9 = v7090;

    // 0x141c4063f: xor r9, rdx
    r9 = v8001;

    // 0x141c40646: mov rcx, r9
    rcx = v8012;

    // 0x141c4064d: mov rax, r9
    rax = v8012;

    // 0x141c40664: mov rbx, r13
    rbx = v7090;

    // 0x141c40667: xor rbx, r10
    rbx = v8048;

    // 0x141c4066e: mov rcx, rbx
    rcx = v8059;

    // 0x141c40675: mov r9, rbx
    r9 = v8059;

    // 0x141c40697: mov r10, r13
    r10 = v7090;

    // 0x141c4069a: xor r10, rdx
    r10 = v8110;

    // 0x141c406a1: mov rcx, r10
    rcx = v8121;

    // 0x141c406a8: mov rbx, r10
    rbx = v8121;

    // 0x141c406d6: add rsi, r14
    rsi = v7712;

    // 0x141c406d9: sub r12, rsi
    r12 = v7988;

    // 0x141c406ed: mov rdx, r12
    rdx = v8212;

    // 0x141c40709: mov r14, r13
    r14 = v7090;

    // 0x141c4070c: xor r14, r10
    r14 = v8245;

    // 0x141c40713: mov rcx, r14
    rcx = v8256;

    // 0x141c4071a: mov r15, r14
    r15 = v8256;

    // 0x141c40742: mov r12, r10
    r12 = v8320;

    // 0x141c4074f: mov r15, r13
    r15 = v7090;

    // 0x141c40752: xor r15, r14
    r15 = v8324;

    // 0x141c40759: mov rcx, r15
    rcx = v8335;

    // 0x141c40760: mov r10, r15
    r10 = v8335;

    // 0x141c4077b: add rsi, rdx
    rsi = v8216;

    // 0x141c4077e: sub r10, rsi
    r10 = v8393;

    // 0x141c4078b: mov r14, r13
    r14 = v7090;

    // 0x141c4078e: xor r14, rbx
    r14 = v8416;

    // 0x141c40795: mov rcx, r14
    rcx = v8427;

    // 0x141c4079c: mov r9, r14
    r9 = v8427;

    // 0x141c407c9: add rsi, rax
    rsi = v8484;

    // 0x141c407cc: sub r9, rsi
    r9 = v8477;

    // 0x141c407cf: add r11, qword ptr [rbp - 0x88]
    r11 = v5982;

    // 0x141c407e0: mov r14, r11
    r14 = v8515;

    // 0x141c407e3: xor r14, rbx
    r14 = v8523;

    // 0x141c407ea: mov rcx, r14
    rcx = v8534;

    // 0x141c407f1: mov r10, r14
    r10 = v8534;

    // 0x141c40819: mov r14, r11
    r14 = v8515;

    // 0x141c4081c: xor r14, rbx
    r14 = v8584;

    // 0x141c40823: mov rcx, r14
    rcx = v8595;

    // 0x141c4082a: mov r9, r14
    r9 = v8595;

    // 0x141c40840: mov r15, rax
    r15 = v8635;

    // 0x141c40868: mov rbx, r11
    rbx = v8515;

    // 0x141c4086b: xor rbx, r10
    rbx = v8672;

    // 0x141c40872: mov rcx, rbx
    rcx = v8683;

    // 0x141c40879: mov r13, rbx
    r13 = v8683;

    // 0x141c408b3: mov r14, r11
    r14 = v8515;

    // 0x141c408b6: xor r14, r10
    r14 = v8759;

    // 0x141c408bd: mov rcx, r14
    rcx = v8770;

    // 0x141c408c4: mov r13, r14
    r13 = v8770;

    // 0x141c408ef: mov rax, qword ptr [rbp - 0x38]
    rax = v6472;

    // 0x141c4090c: mov rax, rcx
    rax = v8852;

    // 0x141c4091d: xor r11, r10
    r11 = v8872;

    // 0x141c40924: mov rcx, r11
    rcx = v8881;

    // 0x141c4092b: mov r8, r11
    r8 = v8881;

    // 0x141c40938: mov r12, r8
    r12 = v8910;

    // 0x141c40945: mov rbx, rdi
    rbx = v7566;

    // 0x141c40948: xor rbx, r11
    rbx = v8919;

    // 0x141c4094f: mov rcx, rbx
    rcx = v8930;

    // 0x141c40956: mov r8, rbx
    r8 = v8930;

    // 0x141c4097f: mov r10, rdi
    r10 = v7566;

    // 0x141c40982: xor r10, r9
    r10 = v8992;

    // 0x141c40989: mov rcx, r10
    rcx = v9003;

    // 0x141c40990: mov rbx, r10
    rbx = v9003;

    // 0x141c409a1: mov r11, rsi
    r11 = v8499;

    // 0x141c409a4: add r11, r15
    r11 = v8639;

    // 0x141c409a7: sub r12, r11
    r12 = v8963;

    // 0x141c409e0: mov rbx, rdi
    rbx = v7566;

    // 0x141c409e3: xor rbx, r10
    rbx = v9106;

    // 0x141c409ea: mov rcx, rbx
    rcx = v9117;

    // 0x141c409f1: mov r14, rbx
    r14 = v9117;

    // 0x141c409f8: shr r14, cl
    r14 = v9132;

    // 0x141c40a05: mov rax, qword ptr [rbp - 0x40]
    rax = v6644;

    // 0x141c40a3b: mov r10, rdi
    r10 = v7566;

    // 0x141c40a3e: xor r10, r9
    r10 = v9208;

    // 0x141c40a45: mov rcx, r10
    rcx = v9219;

    // 0x141c40a4c: mov rbx, r10
    rbx = v9219;

    // 0x141c40a8c: xor rdi, rsi
    rdi = v9302;

    // 0x141c40a93: mov rcx, rdi
    rcx = v9311;

    // 0x141c40a9a: mov r9, rdi
    r9 = v9311;

    // 0x141c40aa1: shr r9, cl
    r9 = v9326;

    // 0x141c40aa7: mov r10, r9
    r10 = v9340;

    // 0x141c40ab4: mov r9, qword ptr [rbp - 0x130]
    r9 = v2913;

    // 0x141c40abb: xor r9, rdi
    r9 = v9349;

    // 0x141c40ac2: mov rcx, r9
    rcx = v9360;

    // 0x141c40ac9: mov rdx, r9
    rdx = v9360;

    // 0x141c40ada: mov rax, r10
    rax = v9393;

    // 0x141c40af5: mov r12, qword ptr [rbp - 0x118]
    r12 = v3397;

    // 0x141c40afc: mov r8, r12
    r8 = v9426;

    // 0x141c40aff: xor r8, rdi
    r8 = t1;

    // 0x141c40b02: imul r8, rdi
    r8 = t2;

    // 0x141c40b06: mov rcx, r8
    rcx = v9437;

    // 0x141c40b09: shr rcx, 0x3c
    rcx = t3;

    // 0x141c40b0d: mov rsi, r8
    rsi = v9437;

    // 0x141c40b10: shr rsi, 0x20
    rsi = t4;

    // 0x141c40b14: shr rsi, cl
    rsi = t5;

    // 0x141c40b25: xor rsi, r8
    rsi = t6;

    // 0x141c40b28: imul rsi, rdi
    rsi = t7;

    // 0x141c40b36: mov r8, r12
    r8 = v9426;

    // 0x141c40b39: xor r8, rdi
    r8 = t8;

    // 0x141c40b3c: imul r8, rdi
    r8 = t9;

    // 0x141c40b40: mov rcx, r8
    rcx = v9506;

    // 0x141c40b43: shr rcx, 0x3c
    rcx = t10;

    // 0x141c40b47: mov r9, r8
    r9 = v9506;

    // 0x141c40b4a: shr r9, 0x20
    r9 = t11;

    // 0x141c40b4e: shr r9, cl
    r9 = t12;

    // 0x141c40b51: xor r9, r8
    r9 = t13;

    // 0x141c40b54: imul r9, rdi
    r9 = t14;

    // 0x141c40b58: xor r9, rsi
    r9 = t15;

    // 0x141c40b65: xor rdi, r9
    rdi = t16;

    // 0x141c40b72: mov r10, r12
    r10 = v9426;

    // 0x141c40b75: xor r10, r9
    r10 = t17;

    // 0x141c40b78: imul r10, r9
    r10 = t18;

    // 0x141c40b7c: mov rcx, r10
    rcx = v9573;

    // 0x141c40b7f: shr rcx, 0x3c
    rcx = t19;

    // 0x141c40b83: mov r8, r10
    r8 = v9573;

    // 0x141c40b86: shr r8, 0x20
    r8 = t20;

    // 0x141c40b8a: shr r8, cl
    r8 = t21;

    // 0x141c40b8d: xor r8, r10
    r8 = t22;

    // 0x141c40b90: imul r8, r9
    r8 = t23;

    // 0x141c40b94: xor r8, rsi
    r8 = t24;

    // 0x141c40ba1: mov r10, r12
    r10 = v9426;

    // 0x141c40ba4: mov r15, r12
    r15 = v9426;

    // 0x141c40ba7: xor r10, r9
    r10 = t25;

    // 0x141c40baa: imul r10, r9
    r10 = t26;

    // 0x141c40bae: mov rcx, r10
    rcx = v9633;

    // 0x141c40bb1: shr rcx, 0x3c
    rcx = t27;

    // 0x141c40bb5: mov rbx, r10
    rbx = v9633;

    // 0x141c40bb8: shr rbx, 0x20
    rbx = t28;

    // 0x141c40bbc: shr rbx, cl
    rbx = t29;

    // 0x141c40bc9: xor rcx, r8
    rcx = t30;

    // 0x141c40bcc: or rcx, rdi
    rcx = t31;

    // 0x141c40bcf: xor rbx, r10
    rbx = t32;

    // 0x141c40bd2: imul rbx, r9
    rbx = t33;

    // 0x141c40bd6: xor rbx, rsi
    rbx = t34;

    // 0x141c40be3: xor r10, rbx
    r10 = t35;

    // 0x141c40be6: mov r14, qword ptr [rbp - 0x150]
    r14 = v9071;

    // 0x141c40bed: add r11, r14
    r11 = v9705;

    // 0x141c40bf0: mov rdi, rax
    rdi = v9400;

    // 0x141c40bf3: sub rdi, r11
    rdi = v9715;

    // 0x141c40c07: add r11, rdi
    r11 = v9735;

    // 0x141c40c0a: mov r9, rdx
    r9 = v9466;

    // 0x141c40c0d: sub r9, r11
    r9 = v9747;

    // 0x141c40c1d: mov r12, qword ptr [rbp - 0x58]
    r12 = v3181;

    // 0x141c40c25: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x141c40c2c: mov r13, qword ptr [rbp - 0x28]
    r13 = v3224;

    // 0x141c40c37: add r11, r9
    r11 = v9769;

    // 0x141c40c44: sub r8, r11
    r8 = v9803;

    // 0x141c40c47: imul r8, rax
    r8 = v9805;

    // 0x141c40c4d: or r10, rcx
    r10 = t36;

    // 0x141c40c50: sete al
    rax = t37;

    // 0x141c40c5d: mov rbx, r15
    rbx = v9624;

    // 0x141c40c60: xor rbx, r10
    rbx = t38;

    // 0x141c40c63: imul rbx, r10
    rbx = t39;

    // 0x141c40c67: mov rcx, rbx
    rcx = v9844;

    // 0x141c40c6a: shr rcx, 0x3c
    rcx = t40;

    // 0x141c40c6e: mov rdx, rbx
    rdx = v9844;

    // 0x141c40c71: shr rdx, 0x20
    rdx = t41;

    // 0x141c40c75: shr rdx, cl
    rdx = t42;

    // 0x141c40c82: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6821;

    // 0x141c40c8d: xor rdx, rbx
    rdx = t43;

    // 0x141c40c90: imul rdx, r10
    rdx = t44;

    // 0x141c40c94: xor rdx, rsi
    rdx = t45;

    // 0x141c40c9e: mov rcx, rdx
    rcx = v9890;

    // 0x141c40ca1: sub rcx, qword ptr [rbp - 0x170]
    rcx = v9908;

    // 0x141c40ca8: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v9910;

    // 0x141c40caf: sub rcx, qword ptr [rbp - 0x168]
    rcx = v9918;

    // 0x141c40cb6: sub rcx, qword ptr [rbp - 0x160]
    rcx = v9926;

    // 0x141c40cbd: sub rcx, qword ptr [rbp - 0x158]
    rcx = v9934;

    // 0x141c40cc4: sub rcx, r14
    rcx = v9942;

    // 0x141c40cc7: sub rcx, rdi
    rcx = v9950;

    // 0x141c40cca: sub rcx, r9
    rcx = v9958;

    // 0x141c40ccd: sub rcx, r8
    rcx = t46;

    // 0x141c40cda: add rdx, rcx
    rdx = t47;

    // 0x141c40cdd: add r11, qword ptr [rbp - 0x138]
    r11 = v3319;

    // 0x141c40cf4: and eax, r13d
    rax = t48;

    // 0x141c40cf7: mov r11, r13
    r11 = v9775;

    // 0x141c40cfa: imul rdx, rax
    rdx = t49;

    // 0x141c40cfe: mov rbx, rax
    rbx = v10019;

    // 0x141c40d01: add rcx, rdx
    rcx = t50;

    // 0x141c40d15: mov r8, qword ptr [rbp - 0x68]
    r8 = v4548;

    // 0x141c40d1d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3332;

    // 0x141c40d24: mov r14, rdi
    r14 = v10061;

    // 0x141c40d27: imul rdi, rax
    rdi = t51;

    // 0x141c40d2b: mov rdx, r15
    rdx = v9877;

    // 0x141c40d2e: sub r8, r15
    r8 = v10057;

    // 0x141c40d31: mov r15, qword ptr [rbp - 0x20]
    r15 = v7517;

    // 0x141c40d35: or r15, qword ptr [rbp - 0x10]
    r15 = v7910;

    // 0x141c40d39: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5407;

    // 0x141c40d3d: or rcx, r15
    rcx = v10088;

    // 0x141c40d4c: mov r13, rdx
    r13 = v10069;

    // 0x141c40d56: sub r14, rax
    r14 = v10063;

    // 0x141c40d59: mov r10, qword ptr [rbp - 0x78]
    r10 = v8364;

    // 0x141c40d61: add rcx, r14
    rcx = v10137;

    // 0x141c40d6e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141c40d78: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x141c40d7c: sub rsi, rcx
    rsi = v10160;

    // 0x141c40d82: mov rdx, rsi
    rdx = v10170;

    // 0x141c40d85: sub r8, rcx
    r8 = v10071;

    // 0x141c40d88: mov rsi, rdi
    rsi = v10065;

    // 0x141c40d8b: sub rsi, rcx
    rsi = v10188;

    // 0x141c40d96: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8852;

    // 0x141c40d9a: or rdi, qword ptr [rbp - 0x80]
    rdi = v9284;

    // 0x141c40da2: sub r8, rcx
    r8 = v10180;

    // 0x141c40da9: sub rsi, r13
    rsi = v10190;

    // 0x141c40dac: sub rsi, rcx
    rsi = v10242;

    // 0x141c40daf: sub rsi, r8
    rsi = v10250;

    // 0x141c40db2: imul rsi, r12
    rsi = v10258;

    // 0x141c40db6: mov rdi, rsi
    rdi = v10266;

    // 0x141c40db9: sub rdx, r13
    rdx = v10178;

    // 0x141c40dbc: sub rdx, rcx
    rdx = v10272;

    // 0x141c40dbf: sub rdx, r8
    rdx = v10280;

    // 0x141c40dc2: sub rdx, rsi
    rdx = t52;

    // 0x141c40dc5: mov rsi, rdx
    rsi = v10296;

    // 0x141c40dd2: add rdx, rsi
    rdx = t53;

    // 0x141c40dd5: add r14, rax
    r14 = v10112;

    // 0x141c40dd8: add r14, rcx
    r14 = v10206;

    // 0x141c40ddb: add r14, r8
    r14 = v10238;

    // 0x141c40dde: add r14, rdi
    r14 = v10270;

    // 0x141c40de8: mov rax, rbx
    rax = v10032;

    // 0x141c40deb: or rax, qword ptr [rbp - 0x40]
    rax = t54;

    // 0x141c40df3: imul rdx, rax
    rdx = t55;

    // 0x141c40df7: add r14, rdx
    r14 = t56;

    // 0x141c40e1a: mov dl, byte ptr [rbp - 0xb0]
    rdx = t57;

    // 0x141c40e24: or dl, r12b
    rdx = t57;

    // 0x141c40e27: or dl, byte ptr [rbp - 0xa8]
    rdx = t57;

    // 0x141c40e2d: and dl, al
    rdx = t58;

    // 0x141c40e2f: mov rax, r11
    rax = v10026;

    // 0x141c40e38: or rax, rbx
    rax = t59;

    // 0x141c40e3b: mov bl, byte ptr [rbp - 0x14]
    rbx = t60;

    // 0x141c40e3e: or bl, byte ptr [rbp - 0xa0]
    rbx = t60;

    // 0x141c40e44: or bl, byte ptr [rbp - 0x38]
    rbx = t60;

    // 0x141c40e47: mov sil, byte ptr [rbp - 3]
    rsi = t61;

    // 0x141c40e4b: or sil, byte ptr [rbp - 2]
    rsi = t61;

    // 0x141c40e4f: or sil, byte ptr [rbp - 1]
    rsi = t61;

    // 0x141c40e53: mov dil, byte ptr [rbp - 4]
    rdi = t62;

    // 0x141c40e57: or dil, byte ptr [rbp - 0xc0]
    rdi = t62;

    // 0x141c40e62: or dil, r13b
    rdi = t62;

    // 0x141c40e68: mov r8, r10
    r8 = v10135;

    // 0x141c40e70: mov r10, qword ptr [rbp - 0x188]
    r10 = v7457;

    // 0x141c40e89: and dil, sil
    rdi = t62;

    // 0x141c40e8c: and dil, bl
    rdi = t62;

    // 0x141c40e95: or rdi, rax
    rdi = v10456;

    // 0x141c40ea9: imul rsi, rdi
    rsi = t63;

    // 0x141c40eb7: mov rax, rdi
    rax = v10581;

    // 0x141c40eba: mul rdx
    rax = t64;
    rdx = t65;

    // 0x141c40ebd: add rdx, rsi
    rdx = t66;

    // 0x141c40eca: add rax, rsi
    rax = t67;

    // 0x141c40ed7: adc rsi, rdx
    rsi = t68;

    // 0x141c40ee4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v6992;

    // 0x141c40eeb: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v7069;

    // 0x141c40ef6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3358;

    // 0x141c40f01: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3345;

    // 0x141c40f16: add rdx, rdi
    rdx = v10667;

    // 0x141c40f19: add rdx, rsi
    rdx = v10661;

    // 0x141c40f23: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4823;

    // 0x141c40f31: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3573;

    // 0x141c40f38: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3371;

    // 0x141c40f3f: sub rsi, rdx
    rsi = v10725;

    // 0x141c40f42: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10212;

    // 0x141c40f46: or rdi, qword ptr [rbp - 0x58]
    rdi = v3181;

    // 0x141c40f5c: mov rax, qword ptr [rbp - 0x30]
    rax = v10090;

    // 0x141c40f6d: mov rax, r9
    rax = v10780;

    // 0x141c40f70: or rax, rdi
    rax = v10798;

    // 0x141c40f73: imul rax, rsi
    rax = v10727;

    // 0x141c40f77: mov r11, qword ptr [rbp - 0x128]
    r11 = v3449;

    // 0x141c40f7e: sub r11, rdx
    r11 = v10811;

    // 0x141c40f81: sub r11, rax
    r11 = t69;

    // 0x141c40f84: add rax, rdx
    rax = v10807;

    // 0x141c40f87: mov r9, qword ptr [rbp - 0x70]
    r9 = v10361;

    // 0x141c40f8b: imul r11, r9
    r11 = t70;

    // 0x141c40f8f: add r11, rax
    r11 = t71;

    // 0x141c40fa4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4245;

    // 0x141c40fb2: mov r12, r8
    r12 = v10520;

    // 0x141c40fb5: mov r10, qword ptr [rbp - 0x60]
    r10 = v4991;

    // 0x141c40fef: or r13, r9
    r13 = v10837;

    // 0x141c40ffc: imul rax, r13
    rax = t72;

    // 0x141c4100a: add rcx, rax
    rcx = t73;

    // 0x141c4100d: imul rcx, qword ptr [rbp - 0x1e8]
    rcx = t74;

    // 0x141c41026: mov r8, qword ptr [rbp - 0x118]
    r8 = v3397;

    // 0x141c4102d: mov rax, r8
    rax = v11020;

    // 0x141c41030: imul rax, rdx
    rax = t75;

    // 0x141c41037: imul rdx, r8
    rdx = t76;

    // 0x141c41045: imul r8, rcx
    r8 = t77;

    // 0x141c41049: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5426;

    // 0x141c41051: add rcx, rax
    rcx = v11024;

    // 0x141c41054: lea rsi, [rbx + rax]
    rsi = v11024;

    // 0x141c41058: mov rax, rdi
    rax = v10869;

    // 0x141c4105f: add r8, rax
    r8 = v11041;

    // 0x141c41062: sub rcx, rax
    rcx = v11051;

    // 0x141c41069: add rax, r15
    rax = v11083;

    // 0x141c4106c: sub rdx, rax
    rdx = v11035;

    // 0x141c4106f: mov rdi, rdx
    rdi = v11095;

    // 0x141c41076: sub rcx, r15
    rcx = v11075;

    // 0x141c41079: sub rcx, rdi
    rcx = v11109;

    // 0x141c4107c: add rax, rdi
    rax = v11105;

    // 0x141c4107f: sub rsi, rax
    rsi = v11059;

    // 0x141c41086: sub rcx, rsi
    rcx = v11117;

    // 0x141c4108e: sub rdx, rdi
    rdx = v11095;

    // 0x141c41091: sub rdx, rsi
    rdx = v11157;

    // 0x141c41094: add r15, r8
    r15 = v11067;

    // 0x141c41097: add r15, rdi
    r15 = v11173;

    // 0x141c4109d: sub rax, rsi
    rax = v11189;

    // 0x141c410a0: add r15, rsi
    r15 = v11181;

    // 0x141c410a3: sub rax, rcx
    rax = v11197;

    // 0x141c410a6: sub rdx, rcx
    rdx = v11165;

    // 0x141c410a9: add r15, rcx
    r15 = v11205;

    // 0x141c410b1: sub rdx, rax
    rdx = v11221;

    // 0x141c410b4: add r15, rax
    r15 = v11229;

    // 0x141c410b7: mov r10, r9
    r10 = v10837;

    // 0x141c410ba: imul rdx, r9
    rdx = t78;

    // 0x141c410be: add r15, rdx
    r15 = t79;

    // 0x141c410cb: imul rax, r13
    rax = t80;

    // 0x141c410d9: add r12, rax
    r12 = t81;

    // 0x141c410dc: imul r12, qword ptr [rbp - 0x1f0]
    r12 = t82;

    // 0x141c410e4: mov rax, rbx
    rax = v11045;

    // 0x141c410f6: mov rdi, rsi
    rdi = v11313;

    // 0x141c41105: or rcx, rdi
    rcx = v11323;

    // 0x141c41140: mov r8, qword ptr [rbp - 0x120]
    r8 = v2673;

    // 0x141c41147: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10034;

    // 0x141c41155: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10695;

    // 0x141c41160: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10671;

    // 0x141c4116f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11003;

    // 0x141c4119b: or rcx, rsi
    rcx = v11572;

    // 0x141c4119e: mov rax, qword ptr [rbp - 0x28]
    rax = v10737;

    // 0x141c411a2: or rax, r10
    rax = t83;

    // 0x141c411a5: or rax, qword ptr [rbp - 0xf0]
    rax = t84;

    // 0x141c411ac: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3436;

    // 0x141c411b3: sub rdx, rcx
    rdx = v11602;

    // 0x141c411b6: imul rdx, rax
    rdx = t85;

    // 0x141c411ba: add rdx, rcx
    rdx = v11612;

    // 0x141c411c4: mov rcx, qword ptr [rbp - 0x208]
    rcx = v2794;

    // 0x141c411cb: mov rdx, qword ptr [rbp - 0x180]
    rdx = v8831;

    // 0x141c411d2: sub rcx, rdx
    rcx = v11635;

    // 0x141c411d9: add rcx, rdx
    rcx = v11637;

    // 0x141c411ed: imul rax, r13
    rax = t86;

    // 0x141c411fb: add rdi, rax
    rdi = t87;

    // 0x141c411fe: imul rdi, qword ptr [rbp - 0x128]
    rdi = t88;

    // 0x141c41210: mov r9, qword ptr [rbp - 0x88]
    r9 = v5982;

    // 0x141c41217: mov rsi, r9
    rsi = v11692;

    // 0x141c4121a: xor rsi, rax
    rsi = v11690;

    // 0x141c41221: mov rcx, rsi
    rcx = v11703;

    // 0x141c41228: mov rdx, rsi
    rdx = v11703;

    // 0x141c41243: xor r9, rdi
    r9 = v11743;

    // 0x141c4124a: mov rcx, r9
    rcx = v11752;

    // 0x141c41251: mov r8, r9
    r8 = v11752;

    // 0x141c4128a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3573;

    // 0x141c412a1: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4245;

    // 0x141c412ac: mov r13, rdx
    r13 = v11840;

    // 0x141c412bd: add rax, r14
    rax = v11821;

    // 0x141c412da: mov r11, qword ptr [rbp - 0x50]
    r11 = v5426;

    // 0x141c412de: mov r10, r11
    r10 = v11890;

    // 0x141c412e1: xor r10, rdi
    r10 = v11888;

    // 0x141c412e8: mov rcx, r10
    rcx = v11901;

    // 0x141c412ef: mov r8, r10
    r8 = v11901;

    // 0x141c41306: xor r11, r10
    r11 = v11937;

    // 0x141c4130d: mov rcx, r11
    rcx = v11946;

    // 0x141c41314: mov rbx, r11
    rbx = v11946;

    // 0x141c41339: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7517;

    // 0x141c41348: sub rcx, rsi
    rcx = v12016;

    // 0x141c41358: mov r12, rdi
    r12 = v12034;

    // 0x141c41360: mov r15, qword ptr [rbp - 0x200]
    r15 = v3462;

    // 0x141c41367: sub r15, rax
    r15 = t89;

    // 0x141c4136a: sub r15, rsi
    r15 = v12050;

    // 0x141c4136d: sub r15, r12
    r15 = v12058;

    // 0x141c41370: add r15, r9
    r15 = t90;

    // 0x141c41373: add r14, rsi
    r14 = v12008;

    // 0x141c41376: sub r13, r14
    r13 = v11854;

    // 0x141c41380: mov r8, r15
    r8 = v12074;

    // 0x141c41392: mov r13, qword ptr [rbp - 0x130]
    r13 = v2913;

    // 0x141c41399: mov r11, r13
    r11 = v12117;

    // 0x141c4139c: xor r11, r9
    r11 = v12115;

    // 0x141c413a3: mov rcx, r11
    rcx = v12128;

    // 0x141c413aa: mov r10, r11
    r10 = v12128;

    // 0x141c413b4: sub rdi, r12
    rdi = v12034;

    // 0x141c413b7: sub rdi, r8
    rdi = v12157;

    // 0x141c413c4: xor r13, rbx
    r13 = v12173;

    // 0x141c413cb: mov rcx, r13
    rcx = v12182;

    // 0x141c413d2: mov r14, r13
    r14 = v12182;

    // 0x141c41408: mov r10, qword ptr [rbp - 0x98]
    r10 = v12090;

    // 0x141c4140f: sub r10, r12
    r10 = v12255;

    // 0x141c41415: sub r9, rsi
    r9 = v12265;

    // 0x141c4141c: sub r9, r12
    r9 = v12273;

    // 0x141c4141f: sub r10, r8
    r10 = v12257;

    // 0x141c41422: mov r11, qword ptr [rbp - 0x60]
    r11 = v4991;

    // 0x141c4142a: sub rdx, rcx
    rdx = v11880;

    // 0x141c4142d: sub rdx, r8
    rdx = v12305;

    // 0x141c41430: sub rdx, r10
    rdx = v12313;

    // 0x141c41438: sub rdi, r10
    rdi = v12165;

    // 0x141c4143b: sub rdi, rdx
    rdi = v12333;

    // 0x141c41443: sub r9, r8
    r9 = v12283;

    // 0x141c41446: sub r9, r10
    r9 = v12353;

    // 0x141c41449: sub r9, rdx
    r9 = v12361;

    // 0x141c4144c: sub r9, rdi
    r9 = v12369;

    // 0x141c4145c: add r10, r8
    r10 = v12111;

    // 0x141c4145f: add rax, rcx
    rax = v11862;

    // 0x141c41462: sub r15, r10
    r15 = v12074;

    // 0x141c41465: add rax, r10
    rax = v12403;

    // 0x141c41468: sub r15, rdx
    r15 = v12411;

    // 0x141c4146b: add rax, rdx
    rax = v12419;

    // 0x141c4146e: sub r15, rdi
    r15 = v12427;

    // 0x141c41471: add rax, rdi
    rax = v12435;

    // 0x141c41474: mov r14, qword ptr [rbp - 0x58]
    r14 = v3181;

    // 0x141c41478: imul rsi, r14
    rsi = v12387;

    // 0x141c4147c: sub r15, rsi
    r15 = t91;

    // 0x141c4148f: mov r9, qword ptr [rbp - 0x70]
    r9 = v10361;

    // 0x141c41493: imul r15, r9
    r15 = t92;

    // 0x141c41497: add rcx, r15
    rcx = v12493;

    // 0x141c4149a: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141c414b3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10581;

    // 0x141c414ba: imul rcx, r10
    rcx = t93;

    // 0x141c414c8: mov rax, r10
    rax = v12520;

    // 0x141c414cb: mul rdx
    rax = t94;
    rdx = t95;

    // 0x141c414ce: add rdx, rcx
    rdx = t96;

    // 0x141c414db: add rax, rcx
    rax = t97;

    // 0x141c414e8: adc rcx, rdx
    rcx = t98;

    // 0x141c414eb: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3488;

    // 0x141c414f6: mov rsi, qword ptr [rbp - 0x218]
    rsi = v3475;

    // 0x141c41504: add rdx, rsi
    rdx = v12571;

    // 0x141c41507: add rdx, rcx
    rdx = v12565;

    // 0x141c4151a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2807;

    // 0x141c41527: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5426;

    // 0x141c41537: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3501;

    // 0x141c4153e: imul rax, rsi
    rax = t99;

    // 0x141c41542: sub rax, rdi
    rax = v12648;

    // 0x141c41545: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10090;

    // 0x141c41549: mov rdx, rbx
    rdx = v12660;

    // 0x141c4154c: imul rdx, rax
    rdx = v12652;

    // 0x141c41550: lea rcx, [rdi + rdx]
    rcx = v12664;

    // 0x141c41554: sub rsi, rcx
    rsi = t100;

    // 0x141c41557: mov r13, qword ptr [rbp - 0x78]
    r13 = v8364;

    // 0x141c4155f: add rdx, rsi
    rdx = v12664;

    // 0x141c41562: mov r8, qword ptr [rbp - 0x178]
    r8 = v10069;

    // 0x141c41569: sub r8, rdx
    r8 = t101;

    // 0x141c4156c: sub r8, rdi
    r8 = v12694;

    // 0x141c4156f: sub rax, rdx
    rax = t102;

    // 0x141c41572: neg rdx
    rdx = t101;

    // 0x141c41579: sub rax, rdx
    rax = v12710;

    // 0x141c4157c: mov r15, qword ptr [rbp - 0x28]
    r15 = v10737;

    // 0x141c41580: imul rax, r15
    rax = v12730;

    // 0x141c41584: sub r8, rdx
    r8 = v12702;

    // 0x141c41587: sub r8, rax
    r8 = t103;

    // 0x141c4158a: imul r8, r9
    r8 = t104;

    // 0x141c4158e: add rsi, rcx
    rsi = v12668;

    // 0x141c41591: add rsi, rdx
    rsi = v12764;

    // 0x141c41594: add rsi, rax
    rsi = t105;

    // 0x141c41597: add rsi, r8
    rsi = t106;

    // 0x141c415ac: imul rcx, r10
    rcx = t107;

    // 0x141c415ba: mov rax, r10
    rax = v12520;

    // 0x141c415bd: mul rdx
    rax = t108;
    rdx = t109;

    // 0x141c415c0: add rdx, rcx
    rdx = t110;

    // 0x141c415cd: add rax, rcx
    rax = t111;

    // 0x141c415da: adc rcx, rdx
    rcx = t112;

    // 0x141c415dd: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3527;

    // 0x141c415e8: mov rsi, qword ptr [rbp - 0x230]
    rsi = v3514;

    // 0x141c415f6: add rdx, rsi
    rdx = v12858;

    // 0x141c415f9: add rdx, rcx
    rdx = v12852;

    // 0x141c4160c: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7610;

    // 0x141c41618: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v7981;

    // 0x141c4161f: sub rdx, rax
    rdx = v12911;

    // 0x141c41634: add rdx, rax
    rdx = v12907;

    // 0x141c41637: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v8963;

    // 0x141c4163e: sub rcx, rdx
    rcx = v12943;

    // 0x141c41653: mov rax, qword ptr [rbp - 0x198]
    rax = v9393;

    // 0x141c4165a: sub rax, rdx
    rax = v12967;

    // 0x141c4165d: sub rax, rcx
    rax = v12969;

    // 0x141c41672: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v9466;

    // 0x141c41679: sub rdi, rdx
    rdi = v12999;

    // 0x141c4167c: sub rdi, rcx
    rdi = v13001;

    // 0x141c4167f: sub rdi, rax
    rdi = v13009;

    // 0x141c41682: mov rsi, rax
    rsi = v12995;

    // 0x141c41696: mov rax, qword ptr [rbp - 0xd0]
    rax = v9890;

    // 0x141c4169d: sub rax, rdx
    rax = v13041;

    // 0x141c416a0: sub rax, rcx
    rax = v13043;

    // 0x141c416a3: sub rax, rsi
    rax = v13051;

    // 0x141c416a6: sub rax, rdi
    rax = v13059;

    // 0x141c416a9: mov r8, rax
    r8 = v13067;

    // 0x141c416b6: add rax, r8
    rax = t113;

    // 0x141c416b9: add rdx, qword ptr [rbp - 0x138]
    rdx = v3319;

    // 0x141c416c0: add rdx, rcx
    rdx = v13087;

    // 0x141c416c3: add rdx, rsi
    rdx = v13095;

    // 0x141c416c6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10032;

    // 0x141c416cd: imul rax, r10
    rax = t114;

    // 0x141c416d1: add rdx, rdi
    rdx = v13103;

    // 0x141c416e1: add rcx, rax
    rcx = t115;

    // 0x141c41700: imul rax, rbx
    rax = v13156;

    // 0x141c41715: sub rax, rdx
    rax = v13158;

    // 0x141c41718: mov rsi, rax
    rsi = v13176;

    // 0x141c4171f: sub rax, rsi
    rax = v13176;

    // 0x141c4172a: sub rax, rdi
    rax = v13190;

    // 0x141c4173a: imul r8, qword ptr [rbp - 0x40]
    r8 = v13214;

    // 0x141c4173f: imul rbx, rcx
    rbx = v13154;

    // 0x141c41749: imul rax, r10
    rax = t116;

    // 0x141c41754: add rbx, rdx
    rbx = v13250;

    // 0x141c41757: add rbx, rsi
    rbx = v13258;

    // 0x141c4175a: add rbx, rdi
    rbx = v13266;

    // 0x141c41760: add rbx, rax
    rbx = t117;

    // 0x141c4176d: add rax, rbx
    rax = t118;

    // 0x141c41770: add rax, qword ptr [rbp - 0xb8]
    rax = t119;

    // 0x141c4177e: pop rbp
    rbp = v2057;

    // 0x140419790: mov rsp, r12
    rsp = v12505;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10383;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10843;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11512;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11263;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11287;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11616;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11651;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11686;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v12497;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12788;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v13348;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v13398;

    // 0x14001ac30: mov rdi, rcx
    rdi = v13342;

    // 0x14001ac3d: imul rdx, rax
    rdx = t120;

    // 0x14001ac41: mov r15, rdx
    r15 = v13615;

    // 0x14001ac44: shr r15, 0x20
    r15 = t121;

    // 0x14001ac48: mov rcx, rdx
    rcx = v13615;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t122;

    // 0x14001ac4f: shr r15, cl
    r15 = t123;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t124;

    // 0x14001ac5f: imul r15, rax
    r15 = t125;

    // 0x14001ac63: xor r15, rbx
    r15 = t126;

    // 0x14001ac70: imul rax, r15
    rax = t127;

    // 0x14001ac7e: xor r8, rax
    r8 = t128;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v13686;

    // 0x14027c200: mov rax, rcx
    rax = v13688;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t129;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t130;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041f42e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142212219: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221222a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3f5cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3f5ea: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2794;

    // 0x141c3f606: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xea;
    *(uint8_t*)0x7fff001feda6 = 0x8d;
    *(uint8_t*)0x7fff001feda5 = 0x86;
    *(uint8_t*)0x7fff001feda4 = 0xe7;
    *(uint8_t*)0x7fff001feda3 = 0x9a;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0x40;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x141c3f645: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x141c3f6b9: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2913;

    // 0x141c3f6e2: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2979;

    // 0x141c3f73c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f759: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3181;

    // 0x141c3f769: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x3bee0387723bffa4;

    // 0x141c3f77d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x141c3f784: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3243;

    // 0x141c3f79b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x141c3f7a6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xfd;
    *(uint8_t*)0x7fff001fecfe = 0xfc;
    *(uint8_t*)0x7fff001fecfd = 0xeb;
    *(uint8_t*)0x7fff001fecfc = 0xf2;
    *(uint8_t*)0x7fff001fecfb = 0x5c;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v3319;

    // 0x141c3f7b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t215;
    *(uint8_t*)0x7fff001fed5e = t216;
    *(uint8_t*)0x7fff001fed5d = t217;
    *(uint8_t*)0x7fff001fed5c = t218;
    *(uint8_t*)0x7fff001fed5b = t219;
    *(uint8_t*)0x7fff001fed5a = t220;
    *(uint8_t*)0x7fff001fed59 = t221;
    *(uint64_t*)0x7fff001fed58 = v3332;

    // 0x141c3f7be: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3345;

    // 0x141c3f7ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3358;

    // 0x141c3f7d6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t222;
    *(uint8_t*)0x7fff001fed46 = t223;
    *(uint8_t*)0x7fff001fed45 = t224;
    *(uint8_t*)0x7fff001fed44 = t225;
    *(uint8_t*)0x7fff001fed43 = t226;
    *(uint8_t*)0x7fff001fed42 = t227;
    *(uint8_t*)0x7fff001fed41 = t228;
    *(uint64_t*)0x7fff001fed40 = v3371;

    // 0x141c3f7e2: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x60;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x4;
    *(uint64_t*)0x7fff001fec48 = v3384;

    // 0x141c3f7ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t229;
    *(uint8_t*)0x7fff001fed1e = t230;
    *(uint8_t*)0x7fff001fed1d = t231;
    *(uint8_t*)0x7fff001fed1c = t232;
    *(uint8_t*)0x7fff001fed1b = t233;
    *(uint8_t*)0x7fff001fed1a = t234;
    *(uint8_t*)0x7fff001fed19 = t235;
    *(uint64_t*)0x7fff001fed18 = v3397;

    // 0x141c3f7fd: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t236;
    *(uint8_t*)0x7fff001fec46 = t237;
    *(uint8_t*)0x7fff001fec45 = t238;
    *(uint8_t*)0x7fff001fec44 = t239;
    *(uint8_t*)0x7fff001fec43 = t240;
    *(uint8_t*)0x7fff001fec42 = t241;
    *(uint8_t*)0x7fff001fec41 = t242;
    *(uint64_t*)0x7fff001fec40 = v3410;

    // 0x141c3f80c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3423;

    // 0x141c3f81b: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t243;
    *(uint8_t*)0x7fff001fec3e = t244;
    *(uint8_t*)0x7fff001fec3d = t245;
    *(uint8_t*)0x7fff001fec3c = t246;
    *(uint8_t*)0x7fff001fec3b = t247;
    *(uint8_t*)0x7fff001fec3a = t248;
    *(uint8_t*)0x7fff001fec39 = t249;
    *(uint64_t*)0x7fff001fec38 = v3436;

    // 0x141c3f82a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t250;
    *(uint8_t*)0x7fff001fed0e = t251;
    *(uint8_t*)0x7fff001fed0d = t252;
    *(uint8_t*)0x7fff001fed0c = t253;
    *(uint8_t*)0x7fff001fed0b = t254;
    *(uint8_t*)0x7fff001fed0a = t255;
    *(uint8_t*)0x7fff001fed09 = t256;
    *(uint64_t*)0x7fff001fed08 = v3449;

    // 0x141c3f839: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t257;
    *(uint8_t*)0x7fff001fec36 = t258;
    *(uint8_t*)0x7fff001fec35 = t259;
    *(uint8_t*)0x7fff001fec34 = t260;
    *(uint8_t*)0x7fff001fec33 = t261;
    *(uint8_t*)0x7fff001fec32 = t262;
    *(uint8_t*)0x7fff001fec31 = t263;
    *(uint64_t*)0x7fff001fec30 = v3462;

    // 0x141c3f848: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3475;

    // 0x141c3f857: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3488;

    // 0x141c3f866: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t264;
    *(uint8_t*)0x7fff001fec16 = t265;
    *(uint8_t*)0x7fff001fec15 = t266;
    *(uint8_t*)0x7fff001fec14 = t267;
    *(uint8_t*)0x7fff001fec13 = t268;
    *(uint8_t*)0x7fff001fec12 = t269;
    *(uint8_t*)0x7fff001fec11 = t270;
    *(uint64_t*)0x7fff001fec10 = v3501;

    // 0x141c3f875: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3514;

    // 0x141c3f884: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3527;

    // 0x141c3f8a2: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141c3f8b9: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141c3f8be: cmp eax, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f8c8: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3575;

    // 0x141c3f8dc: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3573;

    // 0x141c3f8ea: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3659;

    // 0x141c3f8f0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3f9d7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3894;

    // 0x141c3f9ed: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3990;

    // 0x141c3f9f9: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141c3fa3d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc2;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0xc;
    *(uint8_t*)0x7fff001fed84 = 0xd2;
    *(uint8_t*)0x7fff001fed83 = 0x66;
    *(uint8_t*)0x7fff001fed82 = 0x64;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4086;

    // 0x141c3fa4a: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141c3facd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4245;

    // 0x141c3fae3: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141c3faf0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4235;

    // 0x141c3fafa: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x1;
    *(uint8_t*)0x7fff001fed8c = 0xa4;
    *(uint8_t*)0x7fff001fed8b = 0x8a;
    *(uint8_t*)0x7fff001fed8a = 0xed;
    *(uint8_t*)0x7fff001fed89 = 0xda;
    *(uint64_t*)0x7fff001fed88 = v4311;

    // 0x141c3fb0a: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fb0f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1a;
    *(uint8_t*)0x7fff001fed91 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v4278;

    // 0x141c3fb38: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fb41: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fbe0: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xc0;
    *(uint8_t*)0x7fff001fec56 = 0x31;
    *(uint8_t*)0x7fff001fec55 = 0x9c;
    *(uint8_t*)0x7fff001fec54 = 0x93;
    *(uint8_t*)0x7fff001fec53 = 0x8b;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xa1;
    *(uint64_t*)0x7fff001fec50 = v4614;

    // 0x141c3fc1e: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4586;

    // 0x141c3fc34: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0xac;
    *(uint8_t*)0x7fff001fec5e = 0x2;
    *(uint8_t*)0x7fff001fec5d = 0x46;
    *(uint8_t*)0x7fff001fec5c = 0xf3;
    *(uint8_t*)0x7fff001fec5b = 0x4f;
    *(uint8_t*)0x7fff001fec5a = 0x5a;
    *(uint8_t*)0x7fff001fec59 = 0x82;
    *(uint64_t*)0x7fff001fec58 = v4718;

    // 0x141c3fc40: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x141c3fc89: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0xb1;
    *(uint8_t*)0x7fff001fec66 = 0x87;
    *(uint8_t*)0x7fff001fec65 = 0x4e;
    *(uint8_t*)0x7fff001fec64 = 0x91;
    *(uint8_t*)0x7fff001fec63 = 0x93;
    *(uint8_t*)0x7fff001fec62 = 0x53;
    *(uint8_t*)0x7fff001fec61 = 0x8e;
    *(uint64_t*)0x7fff001fec60 = v4823;

    // 0x141c3fc96: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x141c3fca6: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4548;

    // 0x141c3fd1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4991;

    // 0x141c3fd3c: cmp dword ptr [rbp - 0x10], ecx
    *(bytes<0>*)<sym> = 0xff800042;

    // 0x141c3fd4f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5060;

    // 0x141c3fd69: cmp dword ptr [rbp - 0x50], esi
    *(bytes<0>*)<sym> = 0xfff16d2c;

    // 0x141c3fd71: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0xe92d4;

    // 0x141c3fde7: cmp r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x4;

    // 0x141c3fe01: cmp eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3fe2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5407;

    // 0x141c3feae: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5426;

    // 0x141c3ff25: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ff3c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5734;

    // 0x141c3ff60: cmp edi, 4
    *(bytes<0>*)<sym> = 0x7fffbe;

    // 0x141c3ff79: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0xe92d4;

    // 0x141c40040: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5982;

    // 0x141c400f2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c40107: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6313;

    // 0x141c40169: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xbe;
    *(uint8_t*)0x7fff001fedfd = 0xde;
    *(uint8_t*)0x7fff001fedfc = 0x4;
    *(uint8_t*)0x7fff001fedfb = 0x45;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x8f;
    *(uint64_t*)0x7fff001fedf8 = v6472;

    // 0x141c401d4: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6644;

    // 0x141c40258: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6821;

    // 0x141c402d4: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x7b;
    *(uint8_t*)0x7fff001fec86 = 0x3d;
    *(uint8_t*)0x7fff001fec85 = 0x1c;
    *(uint8_t*)0x7fff001fec84 = 0x8d;
    *(uint8_t*)0x7fff001fec83 = 0x80;
    *(uint8_t*)0x7fff001fec82 = 0x7e;
    *(uint8_t*)0x7fff001fec81 = 0x85;
    *(uint64_t*)0x7fff001fec80 = v6992;

    // 0x141c40320: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x1;
    *(uint8_t*)0x7fff001fec89 = 0xab;
    *(uint64_t*)0x7fff001fec88 = v7069;

    // 0x141c40427: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x6f;
    *(uint8_t*)0x7fff001feca6 = 0x5e;
    *(uint8_t*)0x7fff001feca5 = 0xb9;
    *(uint8_t*)0x7fff001feca4 = 0xfc;
    *(uint8_t*)0x7fff001feca3 = 0xdf;
    *(uint8_t*)0x7fff001feca2 = 0xcf;
    *(uint8_t*)0x7fff001feca1 = 0xea;
    *(uint64_t*)0x7fff001feca0 = v7370;

    // 0x141c40470: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xfd;
    *(uint8_t*)0x7fff001fecae = 0xf5;
    *(uint8_t*)0x7fff001fecad = 0xa1;
    *(uint8_t*)0x7fff001fecac = 0xbd;
    *(uint8_t*)0x7fff001fecab = 0x3d;
    *(uint8_t*)0x7fff001fecaa = 0xf;
    *(uint8_t*)0x7fff001feca9 = 0x47;
    *(uint64_t*)0x7fff001feca8 = v7457;

    // 0x141c404a5: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7517;

    // 0x141c404f7: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x8e;
    *(uint8_t*)0x7fff001fec6e = 0x5d;
    *(uint8_t*)0x7fff001fec6d = 0xe0;
    *(uint8_t*)0x7fff001fec6c = 0xb6;
    *(uint8_t*)0x7fff001fec6b = 0xd1;
    *(uint8_t*)0x7fff001fec6a = 0x67;
    *(uint8_t*)0x7fff001fec69 = 0xdd;
    *(uint64_t*)0x7fff001fec68 = v7610;

    // 0x141c40534: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7359;

    // 0x141c4053f: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v7712;

    // 0x141c405de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd04ca85cd85e4bb;

    // 0x141c405f5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7910;

    // 0x141c4062b: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x97;
    *(uint8_t*)0x7fff001fec76 = 0xe1;
    *(uint8_t*)0x7fff001fec75 = 0x8d;
    *(uint8_t*)0x7fff001fec74 = 0x56;
    *(uint8_t*)0x7fff001fec73 = 0x67;
    *(uint8_t*)0x7fff001fec72 = 0xb7;
    *(uint8_t*)0x7fff001fec71 = 0x5a;
    *(uint64_t*)0x7fff001fec70 = v7981;

    // 0x141c406f0: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8212;

    // 0x141c4073b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe3f11c3ce285a61f;

    // 0x141c4076d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8364;

    // 0x141c407c2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8484;

    // 0x141c40843: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8635;

    // 0x141c408e2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31eba3b1e0e6cddb;

    // 0x141c408f7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8831;

    // 0x141c4090f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8852;

    // 0x141c40967: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x8b;
    *(uint8_t*)0x7fff001fec7e = 0x25;
    *(uint8_t*)0x7fff001fec7d = 0x3;
    *(uint8_t*)0x7fff001fec7c = 0x10;
    *(uint8_t*)0x7fff001fec7b = 0xd3;
    *(uint8_t*)0x7fff001fec7a = 0xc1;
    *(uint8_t*)0x7fff001fec79 = 0x7c;
    *(uint64_t*)0x7fff001fec78 = v8963;

    // 0x141c409bb: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9071;

    // 0x141c40a09: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8831;

    // 0x141c40a6a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa19874ad773b88ca;

    // 0x141c40a7e: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9284;

    // 0x141c40add: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xd8;
    *(uint8_t*)0x7fff001fec9e = 0x45;
    *(uint8_t*)0x7fff001fec9d = 0x3c;
    *(uint8_t*)0x7fff001fec9c = 0xe6;
    *(uint8_t*)0x7fff001fec9b = 0x22;
    *(uint8_t*)0x7fff001fec9a = 0x95;
    *(uint8_t*)0x7fff001fec99 = 0x77;
    *(uint64_t*)0x7fff001fec98 = v9393;

    // 0x141c40b1e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xf2;
    *(uint8_t*)0x7fff001fec96 = 0x83;
    *(uint8_t*)0x7fff001fec95 = 0x96;
    *(uint8_t*)0x7fff001fec94 = 0x76;
    *(uint8_t*)0x7fff001fec93 = 0xe2;
    *(uint8_t*)0x7fff001fec92 = 0x2f;
    *(uint8_t*)0x7fff001fec91 = 0x7b;
    *(uint64_t*)0x7fff001fec90 = v9466;

    // 0x141c40c33: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9777;

    // 0x141c40c97: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v9890;

    // 0x141c40cf4: and eax, r13d
    *(bytes<0>*)<sym> = t278;

    // 0x141c40d04: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t279;
    *(uint8_t*)0x7fff001fed7e = t280;
    *(uint8_t*)0x7fff001fed7d = t281;
    *(uint8_t*)0x7fff001fed7c = t282;
    *(uint8_t*)0x7fff001fed7b = t283;
    *(uint8_t*)0x7fff001fed7a = t284;
    *(uint8_t*)0x7fff001fed79 = t285;
    *(uint64_t*)0x7fff001fed78 = v10034;

    // 0x141c40d40: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10090;

    // 0x141c40d4f: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10069;

    // 0x141c40d9e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10212;

    // 0x141c40de1: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t286;
    *(uint8_t*)0x7fff001fed6e = t287;
    *(uint8_t*)0x7fff001fed6d = t288;
    *(uint8_t*)0x7fff001fed6c = t289;
    *(uint8_t*)0x7fff001fed6b = t290;
    *(uint8_t*)0x7fff001fed6a = t291;
    *(uint8_t*)0x7fff001fed69 = t292;
    *(uint64_t*)0x7fff001fed68 = v10032;

    // 0x141c40def: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v10361;

    // 0x141c40e98: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t300;
    *(uint8_t*)0x7fff001fed5e = t301;
    *(uint8_t*)0x7fff001fed5d = t302;
    *(uint8_t*)0x7fff001fed5c = t303;
    *(uint8_t*)0x7fff001fed5b = t304;
    *(uint8_t*)0x7fff001fed5a = t305;
    *(uint8_t*)0x7fff001fed59 = t306;
    *(uint64_t*)0x7fff001fed58 = v10581;

    // 0x141c40ef2: mov qword ptr [rdx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v10646;

    // 0x141c40f0f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10671;

    // 0x141c40f1c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10695;

    // 0x141c40f4a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10737;

    // 0x141c40f66: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10780;

    // 0x141c41015: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t307;
    *(uint8_t*)0x7fff001fed76 = t308;
    *(uint8_t*)0x7fff001fed75 = t309;
    *(uint8_t*)0x7fff001fed74 = t310;
    *(uint8_t*)0x7fff001fed73 = t311;
    *(uint8_t*)0x7fff001fed72 = t312;
    *(uint8_t*)0x7fff001fed71 = t313;
    *(uint64_t*)0x7fff001fed70 = v11003;

    // 0x141c4111c: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141c4112b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x141c4113e: cmp edi, edx
    *(bytes<0>*)<sym> = 0xf;

    // 0x141c4114e: mov qword ptr [r8], rdx
    *(uint8_t*)0x7fff001fee47 = t314;
    *(uint8_t*)0x7fff001fee46 = t315;
    *(uint8_t*)0x7fff001fee45 = t316;
    *(uint8_t*)0x7fff001fee44 = t317;
    *(uint8_t*)0x7fff001fee43 = t318;
    *(uint8_t*)0x7fff001fee42 = t319;
    *(uint8_t*)0x7fff001fee41 = t320;
    *(uint64_t*)0x7fff001fee40 = v11451;

    // 0x141c41151: mov qword ptr [r8 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
    *(uint64_t*)0x7fff001fee48 = v10383;

    // 0x141c4115c: mov qword ptr [r8 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v11475;

    // 0x141c41167: mov qword ptr [r8 + 0x10], rdx
    *(uint64_t*)0x7fff001fee50 = v11488;

    // 0x141c4116b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v10843;

    // 0x141c41176: mov qword ptr [r8 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t335;
    *(uint8_t*)0x7fff001fee8e = t336;
    *(uint8_t*)0x7fff001fee8d = t337;
    *(uint8_t*)0x7fff001fee8c = t338;
    *(uint8_t*)0x7fff001fee8b = t339;
    *(uint8_t*)0x7fff001fee8a = t340;
    *(uint8_t*)0x7fff001fee89 = t341;
    *(uint64_t*)0x7fff001fee88 = v11512;

    // 0x141c4117a: mov qword ptr [r8 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
    *(uint64_t*)0x7fff001fee90 = v11263;

    // 0x141c4117e: mov qword ptr [r8 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
    *(uint64_t*)0x7fff001feec8 = v11287;

    // 0x141c411bd: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v11616;

    // 0x141c411dc: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11651;

    // 0x141c41232: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v11686;

    // 0x141c41379: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x89;
    *(uint8_t*)0x7fff001fed9e = 0xc6;
    *(uint8_t*)0x7fff001fed9d = 0x14;
    *(uint8_t*)0x7fff001fed9c = 0xe4;
    *(uint8_t*)0x7fff001fed9b = 0x8b;
    *(uint8_t*)0x7fff001fed9a = 0x1d;
    *(uint8_t*)0x7fff001fed99 = 0x75;
    *(uint64_t*)0x7fff001fed98 = v12090;

    // 0x141c414a1: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t370;
    *(uint8_t*)0x7fff001fef96 = t371;
    *(uint8_t*)0x7fff001fef95 = t372;
    *(uint8_t*)0x7fff001fef94 = t373;
    *(uint8_t*)0x7fff001fef93 = t374;
    *(uint8_t*)0x7fff001fef92 = t375;
    *(uint8_t*)0x7fff001fef91 = t376;
    *(uint64_t*)0x7fff001fef90 = v12497;

    // 0x141c4150a: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12588;

    // 0x141c41512: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12575;

    // 0x141c4159a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v12788;

    // 0x141c415fc: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v12875;

    // 0x141c41604: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v12862;

    // 0x141c416e4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v13135;

    // 0x140419793: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x140419798;

    // 0x1404197a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1404197a4;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t391;
    *(uint8_t*)0x7fff001feff6 = t392;
    *(uint8_t*)0x7fff001feff5 = t393;
    *(uint8_t*)0x7fff001feff4 = t394;
    *(uint8_t*)0x7fff001feff3 = t395;
    *(uint8_t*)0x7fff001feff2 = t396;
    *(uint8_t*)0x7fff001feff1 = t397;
    *(uint64_t*)0x7fff001feff0 = v13378;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t398;
    *(uint8_t*)0x7fff001fefee = t399;
    *(uint8_t*)0x7fff001fefed = t400;
    *(uint8_t*)0x7fff001fefec = t401;
    *(uint8_t*)0x7fff001fefeb = t402;
    *(uint8_t*)0x7fff001fefea = t403;
    *(uint8_t*)0x7fff001fefe9 = t404;
    *(uint64_t*)0x7fff001fefe8 = v13354;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t405;
    *(uint8_t*)0x7fff001fefe6 = t406;
    *(uint8_t*)0x7fff001fefe5 = t407;
    *(uint8_t*)0x7fff001fefe4 = t408;
    *(uint8_t*)0x7fff001fefe3 = t409;
    *(uint8_t*)0x7fff001fefe2 = t410;
    *(uint8_t*)0x7fff001fefe1 = t411;
    *(uint64_t*)0x7fff001fefe0 = v13376;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t412;
    *(uint8_t*)0x7fff001fefde = t413;
    *(uint8_t*)0x7fff001fefdd = t414;
    *(uint8_t*)0x7fff001fefdc = t415;
    *(uint8_t*)0x7fff001fefdb = t416;
    *(uint8_t*)0x7fff001fefda = t417;
    *(uint8_t*)0x7fff001fefd9 = t418;
    *(uint64_t*)0x7fff001fefd8 = v13352;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t419;
    *(uint8_t*)0x7fff001fefd6 = t420;
    *(uint8_t*)0x7fff001fefd5 = t421;
    *(uint8_t*)0x7fff001fefd4 = t422;
    *(uint8_t*)0x7fff001fefd3 = t423;
    *(uint8_t*)0x7fff001fefd2 = t424;
    *(uint8_t*)0x7fff001fefd1 = t425;
    *(uint64_t*)0x7fff001fefd0 = v13362;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t426;
    *(uint8_t*)0x7fff001fefce = t427;
    *(uint8_t*)0x7fff001fefcd = t428;
    *(uint8_t*)0x7fff001fefcc = t429;
    *(uint8_t*)0x7fff001fefcb = t430;
    *(uint8_t*)0x7fff001fefca = t431;
    *(uint8_t*)0x7fff001fefc9 = t432;
    *(uint64_t*)0x7fff001fefc8 = v13394;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t433;
    *(uint8_t*)0x7fff001fefc6 = t434;
    *(uint8_t*)0x7fff001fefc5 = t435;
    *(uint8_t*)0x7fff001fefc4 = t436;
    *(uint8_t*)0x7fff001fefc3 = t437;
    *(uint8_t*)0x7fff001fefc2 = t438;
    *(uint8_t*)0x7fff001fefc1 = t439;
    *(uint64_t*)0x7fff001fefc0 = v13392;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t440;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t441;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t442;
    *(uint8_t*)0x7fff001fee96 = t443;
    *(uint8_t*)0x7fff001fee95 = t444;
    *(uint8_t*)0x7fff001fee94 = t445;
    *(uint8_t*)0x7fff001fee93 = t446;
    *(uint8_t*)0x7fff001fee92 = t447;
    *(uint8_t*)0x7fff001fee91 = t448;
    *(uint64_t*)0x7fff001fee90 = v13611;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v13713;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t449;
    *(uint8_t*)0x7fff001fee7e = t450;
    *(uint8_t*)0x7fff001fee7d = t451;
    *(uint8_t*)0x7fff001fee7c = t452;
    *(uint8_t*)0x7fff001fee7b = t453;
    *(uint8_t*)0x7fff001fee7a = t454;
    *(uint8_t*)0x7fff001fee79 = t455;
    *(uint64_t*)0x7fff001fee78 = v13672;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v13715;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v13688;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v13709;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v13609;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint8_t*)0x7fff001fee18 = 0xff;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
