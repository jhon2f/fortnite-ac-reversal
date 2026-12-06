# Devirtualized pseudocode — chain bdll_1803ff73e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff73e` |
| seed | `0x2b9802e8f4ae1ca5` |
| insns_emulated | `4000` |
| expected_insns | `13998` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180904601` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3573 |
| raw mem_writes | 2923 |
| stmts after lifting | 6494 |
| constant-only writes before fold | 4564 |
| constant-only writes after fold  | 4564 |
| byte-stores coalesced | 313 |
| stmts killed by DCE | 3352 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xffee218348b3dedb
   r13 = 0x25b34b248b4d19d9
   rsp = 0x7fff001feaa0
   rip = 0x180904605
```

## CSE common sub-expressions

```
    t1 = (v2910 + v2805)
    t2 = (v2918 - v2818)
    t3 = (v2942 - v2928)
    t4 = (v2958 + v2928)
    t5 = (v2966 + v2987)
    t6 = zext<?>(v3066)
    t7 = (v3141 ^ v3076)
    t8 = (v3051 - v3309)
    t9 = (v3456 + v3311)
   t10 = (v3471 + v3463)
   t11 = (v3494 + v3311)
   t12 = (v3509 + v3501)
   t13 = (v3532 + v3311)
   t14 = (v3547 + v3539)
   t15 = (v3644 + v3311)
   t16 = (v3651 - v3627)
   t17 = (v3667 + v3659)
   t18 = zext<?>(v3710)
   t19 = zext<?>(v3719)
   t20 = zext<?>(v3732)
   t21 = (v3840 + v3311)
   t22 = (v3855 + v3847)
   t23 = (v3422 + v3311)
   t24 = (v4133 + v3311)
   t25 = (v4236 - v4159)
   t26 = (v4123 + v4238)
   t27 = (v4133 + v4238)
   t28 = (v4303 - v4299)
   t29 = zext<?>(v4720)
   t30 = zext<?>(v4723)
   t31 = zext<?>(v4731)
   t32 = zext<?>(v4734)
   t33 = (v4742 >> 0x15)
   t34 = zext<?>(v4751)
   t35 = zext<?>(v4754)
   t36 = zext<?>(v4770)
   t37 = (v4771 << 0x15)
   t38 = (v4735 | v4781)
   t39 = zext<?>(v4795)
   t40 = (v4803 >> 0x2a)
   t41 = zext<?>(v4814)
   t42 = zext<?>(v4817)
   t43 = zext<?>(v4833)
   t44 = (v4834 << 0x2a)
   t45 = (v4788 & v4868)
   t46 = (v4870 | v4861)
   t47 = zext<?>(v4884)
   t48 = (v4892 >> 0x3f)
   t49 = concat(0x3ffffffff, (((~(v4903) & ~(v4907)) == 1) ? 0x1 : 0x0))
   t50 = concat(0x3ffffffff, ((((~(v4903) & ~(v4907)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4894)))
   t51 = ((extract<0:0>((v4877 >> 0x3f)) == 0) ? v4877 : (v4877 & (v4877 - 0x8000000000000000)))
   t52 = (v4985 + v4438)
   t53 = zext<?>(v4996)
   t54 = (v4997 << 0x3f)
   t55 = (v4987 + v4999)
   t56 = (v5006 - v4712)
   t57 = (v5030 - v5054)
   t58 = (v5046 + v5054)
   t59 = (v5066 + v5074)
   t60 = (v6335 - v6327)
   t61 = (v6351 - v6345)
   t62 = (v6345 + v6327)
   t63 = (v6377 + v4238)
   t64 = (v6432 + v6384)
   t65 = concat(extract<63:8>(v6666), 0x0)
   t66 = (v9290 - v9253)
   t67 = (v9308 - v9253)
   t68 = (v9310 - v9304)
   t69 = (v9282 - v9304)
   t70 = (v9304 + v9328)
   t71 = (v9332 - v9328)
   t72 = (v9292 - v9340)
   t73 = (v9381 + v9373)
   t74 = (v9253 + v9340)
   t75 = (v9399 - v9417)
   t76 = (v9407 + v9417)
   t77 = (v9429 + v9450)
   t78 = (v9486 - v9488)
   t79 = (v9488 + v9502)
   t80 = (v9508 - v9515)
   t81 = (v9533 + v9523)
   t82 = (v9502 + v9543)
   t83 = (v9490 - v9547)
   t84 = (v9563 ^ v2805)
   t85 = (v9572 - v9531)
   t86 = (v9574 - v9543)
   t87 = (v9543 + v9531)
   t88 = (v9612 - v9628)
   t89 = (v9620 + v9628)
   t90 = (v9642 + v9650)
   t91 = (v9848 - v9840)
   t92 = (v9875 - v9860)
   t93 = (v9891 + v9883)
   t94 = (v9920 - v9860)
   t95 = (v9860 + v9928)
   t96 = (v9932 - v9928)
   t97 = (v9850 - v9940)
   t98 = (v9976 + v9968)
   t99 = (v9840 + v9940)
  t100 = (v9996 - v10012)
  t101 = (v10004 + v10012)
  t102 = (v10024 + v10034)
  t103 = concat(extract<63:8>(v10038), 0x3e)
  t104 = (v10068 - v9565)
  t105 = (v10096 + v9565)
  t106 = (v10187 ^ v3076)
  t107 = (v10230 - v10175)
  t108 = (v10195 - v10175)
  t109 = (v10248 - v10244)
  t110 = (v10242 - v10244)
  t111 = (v10368 - v10266)
  t112 = (v10244 + v10183)
  t113 = (v10388 + v10266)
  t114 = (v10396 + v10384)
  t115 = (v11958 ^ v2058)
  t116 = (v12216 + v12396)
  t117 = zext<?>(v13444)
  t118 = zext<?>(v13449)
  t119 = zext<?>(v13454)
  t120 = zext<?>(v13463)
  t121 = zext<?>(v13487)
  t122 = zext<?>(v13504)
  t123 = zext<?>(v13507)
  t124 = zext<?>(v13531)
  t125 = zext<?>(v13536)
  t126 = zext<?>(v13558)
  t127 = zext<?>(v13563)
  t128 = zext<?>(v13580)
  t129 = zext<?>(v13588)
  t130 = zext<?>(v13605)
  t131 = zext<?>(v13615)
  t132 = concat(extract<63:16>(v13564), (extract<15:0>(v13563) + zext<?>(v13625)))
  t133 = zext<?>(v13639)
  t134 = concat(extract<63:16>(v13640), ((extract<15:0>(v13639) + extract<15:0>(v13615)) + zext<?>(v13650)))
  t135 = zext<?>(v13664)
  t136 = zext<?>(v13673)
  t137 = zext<?>(v13681)
  t138 = (v14107 ^ v14103)
  t139 = (v14109 * v14103)
  t140 = (v14120 >> 0x3c)
  t141 = (v14129 >> 0x20)
  t142 = (v14131 >> (zext<64>(extract<7:0>(v14122)) & 0x3f))
  t143 = (v14138 ^ v14116)
  t144 = (v14170 * v14103)
  t145 = (v14183 ^ v14181)
  t146 = (v14187 * v14181)
  t147 = (v14198 >> 0x3c)
  t148 = (v14207 >> 0x20)
  t149 = (v14209 >> (zext<64>(extract<7:0>(v14200)) & 0x3f))
  t150 = (v14216 ^ v14194)
  t151 = (v14223 * v14181)
  t152 = (v14230 ^ v14177)
  t153 = (v14243 ^ v14241)
  t154 = (v14245 * v14241)
  t155 = (v14256 >> 0x3c)
  t156 = (v14265 >> 0x20)
  t157 = (v14267 >> (zext<64>(extract<7:0>(v14258)) & 0x3f))
  t158 = (v14281 ^ v14234)
  t159 = (v14274 ^ v14252)
  t160 = (v14290 * v14241)
  t161 = (v14297 ^ v14177)
  t162 = (v14308 ^ v14301)
  t163 = (v14310 | v14283)
  t164 = (v14326 ^ v14324)
  t165 = (v14328 * v14324)
  t166 = (v14339 >> 0x3c)
  t167 = (v14348 >> 0x20)
  t168 = (v14350 >> (zext<64>(extract<7:0>(v14341)) & 0x3f))
  t169 = (v14357 ^ v14335)
  t170 = (v14364 * v14324)
  t171 = (v14371 ^ v14177)
  t172 = (v14382 ^ v14375)
  t173 = (v14384 | v14317)
  t174 = concat(0x0, ((v14445 == 1) ? 0x1 : 0x0))
  t175 = (v14451 ^ v14449)
  t176 = (v14453 * v14449)
  t177 = (v14464 >> 0x3c)
  t178 = (v14473 >> 0x20)
  t179 = (v14475 >> (zext<64>(extract<7:0>(v14466)) & 0x3f))
  t180 = (v14482 ^ v14460)
  t181 = (v14529 * v14449)
  t182 = (v14536 ^ v14177)
  t183 = (v14567 ^ v14563)
  t184 = (v14569 * v14563)
  t185 = (v14580 >> 0x3c)
  t186 = (v14589 >> 0x20)
  t187 = (v14591 >> (zext<64>(extract<7:0>(v14582)) & 0x3f))
  t188 = (v14605 + v14555)
  t189 = (v14598 ^ v14576)
  t190 = (v14615 * v14563)
  t191 = (v14628 ^ v14626)
  t192 = (v14630 * v14626)
  t193 = (v14641 >> 0x3c)
  t194 = (v14650 >> 0x20)
  t195 = (v14652 >> (zext<64>(extract<7:0>(v14643)) & 0x3f))
  t196 = (v14659 ^ v14637)
  t197 = (v14666 * v14626)
  t198 = (v14673 ^ v14622)
  t199 = (v14684 ^ v14677)
  t200 = (v14695 ^ v14693)
  t201 = (v14697 * v14693)
  t202 = (v14708 >> 0x3c)
  t203 = (v14717 >> 0x20)
  t204 = (v14719 >> (zext<64>(extract<7:0>(v14710)) & 0x3f))
  t205 = (v14726 ^ v14704)
  t206 = (v14733 * v14693)
  t207 = (v14740 ^ v14622)
  t208 = (v14753 ^ v14751)
  t209 = (v14755 * v14751)
  t210 = (v14766 >> 0x3c)
  t211 = (v14775 >> 0x20)
  t212 = (v14777 >> (zext<64>(extract<7:0>(v14768)) & 0x3f))
  t213 = (v14791 ^ v14744)
  t214 = (v14793 | v14686)
  t215 = (v14784 ^ v14762)
  t216 = (v14807 * v14751)
  t217 = (v14814 ^ v14622)
  t218 = (v14825 ^ v14818)
  t219 = (v14827 | v14800)
  t220 = concat(0x0, ((v14868 == 0) ? 0x1 : 0x0))
  t221 = (v15319 - v15312)
  t222 = (v15329 + v15321)
  t223 = (v15341 + v15351)
  t224 = zext<?>(v15418)
  t225 = (v15423 * v15419)
  t226 = (v15429 + v15431)
  t227 = (v15425 + v15431)
  t228 = (v15694 - v15677)
  t229 = (v15704 + v15696)
  t230 = (v15729 - v15727)
  t231 = (v15714 + v15686)
  t232 = (v15686 - v15727)
  t233 = (v15762 + v15727)
  t234 = (v15774 - v15762)
  t235 = (v15731 - v15762)
  t236 = (v17227 ^ v2058)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2247)
  t294 = extract<55:48>(v2247)
  t295 = extract<47:40>(v2247)
  t296 = extract<39:32>(v2247)
  t297 = extract<31:24>(v2247)
  t298 = extract<23:16>(v2247)
  t299 = extract<15:8>(v2247)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2805)
  t322 = extract<55:48>(v2805)
  t323 = extract<47:40>(v2805)
  t324 = extract<39:32>(v2805)
  t325 = extract<31:24>(v2805)
  t326 = extract<23:16>(v2805)
  t327 = extract<15:8>(v2805)
  t328 = extract<63:56>(v2974)
  t329 = extract<55:48>(v2974)
  t330 = extract<47:40>(v2974)
  t331 = extract<39:32>(v2974)
  t332 = extract<31:24>(v2974)
  t333 = extract<23:16>(v2974)
  t334 = extract<15:8>(v2974)
  t335 = extract<63:56>(v2999)
  t336 = extract<55:48>(v2999)
  t337 = extract<47:40>(v2999)
  t338 = extract<39:32>(v2999)
  t339 = extract<31:24>(v2999)
  t340 = extract<23:16>(v2999)
  t341 = extract<15:8>(v2999)
  t342 = extract<63:56>(v3025)
  t343 = extract<55:48>(v3025)
  t344 = extract<47:40>(v3025)
  t345 = extract<39:32>(v3025)
  t346 = extract<31:24>(v3025)
  t347 = extract<23:16>(v3025)
  t348 = extract<15:8>(v3025)
  t349 = extract<63:56>(v3038)
  t350 = extract<55:48>(v3038)
  t351 = extract<47:40>(v3038)
  t352 = extract<39:32>(v3038)
  t353 = extract<31:24>(v3038)
  t354 = extract<23:16>(v3038)
  t355 = extract<15:8>(v3038)
  t356 = extract<63:56>(v3053)
  t357 = extract<55:48>(v3053)
  t358 = extract<47:40>(v3053)
  t359 = extract<39:32>(v3053)
  t360 = extract<31:24>(v3053)
  t361 = extract<23:16>(v3053)
  t362 = extract<15:8>(v3053)
  t363 = extract<31:0>(v2247)
  t364 = extract<63:56>(v3076)
  t365 = extract<55:48>(v3076)
  t366 = extract<47:40>(v3076)
  t367 = extract<39:32>(v3076)
  t368 = extract<31:24>(v3076)
  t369 = extract<23:16>(v3076)
  t370 = extract<15:8>(v3076)
  t371 = extract<63:56>(v3089)
  t372 = extract<55:48>(v3089)
  t373 = extract<47:40>(v3089)
  t374 = extract<39:32>(v3089)
  t375 = extract<31:24>(v3089)
  t376 = extract<23:16>(v3089)
  t377 = extract<15:8>(v3089)
  t378 = extract<63:56>(v3291)
  t379 = extract<55:48>(v3291)
  t380 = extract<47:40>(v3291)
  t381 = extract<39:32>(v3291)
  t382 = extract<31:24>(v3291)
  t383 = extract<23:16>(v3291)
  t384 = extract<15:8>(v3291)
  t385 = extract<63:56>(v3321)
  t386 = extract<55:48>(v3321)
  t387 = extract<47:40>(v3321)
  t388 = extract<39:32>(v3321)
  t389 = extract<31:24>(v3321)
  t390 = extract<23:16>(v3321)
  t391 = extract<15:8>(v3321)
  t392 = extract<63:56>(v3473)
  t393 = extract<55:48>(v3473)
  t394 = extract<47:40>(v3473)
  t395 = extract<39:32>(v3473)
  t396 = extract<31:24>(v3473)
  t397 = extract<23:16>(v3473)
  t398 = extract<15:8>(v3473)
  t399 = extract<63:56>(v3511)
  t400 = extract<55:48>(v3511)
  t401 = extract<47:40>(v3511)
  t402 = extract<39:32>(v3511)
  t403 = extract<31:24>(v3511)
  t404 = extract<23:16>(v3511)
  t405 = extract<15:8>(v3511)
  t406 = extract<63:56>(v3549)
  t407 = extract<55:48>(v3549)
  t408 = extract<47:40>(v3549)
  t409 = extract<39:32>(v3549)
  t410 = extract<31:24>(v3549)
  t411 = extract<23:16>(v3549)
  t412 = extract<15:8>(v3549)
  t413 = extract<63:56>(v3669)
  t414 = extract<55:48>(v3669)
  t415 = extract<47:40>(v3669)
  t416 = extract<39:32>(v3669)
  t417 = extract<31:24>(v3669)
  t418 = extract<23:16>(v3669)
  t419 = extract<15:8>(v3669)
  t420 = (0x24103d4f - v3066)
  t421 = (v3710 + 0xdbefc2b1)
  t422 = (v3719 + v3066)
  t423 = extract<31:24>(v3732)
  t424 = extract<23:16>(v3732)
  t425 = extract<15:8>(v3732)
  t426 = extract<63:56>(v3857)
  t427 = extract<55:48>(v3857)
  t428 = extract<47:40>(v3857)
  t429 = extract<39:32>(v3857)
  t430 = extract<31:24>(v3857)
  t431 = extract<23:16>(v3857)
  t432 = extract<15:8>(v3857)
  t433 = extract<63:56>(v4180)
  t434 = extract<55:48>(v4180)
  t435 = extract<47:40>(v4180)
  t436 = extract<39:32>(v4180)
  t437 = extract<31:24>(v4180)
  t438 = extract<23:16>(v4180)
  t439 = extract<15:8>(v4180)
  t440 = extract<63:56>(v4197)
  t441 = extract<55:48>(v4197)
  t442 = extract<47:40>(v4197)
  t443 = extract<39:32>(v4197)
  t444 = extract<31:24>(v4197)
  t445 = extract<23:16>(v4197)
  t446 = extract<15:8>(v4197)
  t447 = extract<63:56>(v4238)
  t448 = extract<55:48>(v4238)
  t449 = extract<47:40>(v4238)
  t450 = extract<39:32>(v4238)
  t451 = extract<31:24>(v4238)
  t452 = extract<23:16>(v4238)
  t453 = extract<15:8>(v4238)
  t454 = extract<63:56>(v4257)
  t455 = extract<55:48>(v4257)
  t456 = extract<47:40>(v4257)
  t457 = extract<39:32>(v4257)
  t458 = extract<31:24>(v4257)
  t459 = extract<23:16>(v4257)
  t460 = extract<15:8>(v4257)
  t461 = extract<63:56>(v4280)
  t462 = extract<55:48>(v4280)
  t463 = extract<47:40>(v4280)
  t464 = extract<39:32>(v4280)
  t465 = extract<31:24>(v4280)
  t466 = extract<23:16>(v4280)
  t467 = extract<15:8>(v4280)
  t468 = extract<63:56>(v4349)
  t469 = extract<55:48>(v4349)
  t470 = extract<47:40>(v4349)
  t471 = extract<39:32>(v4349)
  t472 = extract<31:24>(v4349)
  t473 = extract<23:16>(v4349)
  t474 = extract<15:8>(v4349)
  t475 = extract<7:0>(v3732)
  t476 = extract<31:0>(v4718)
  t477 = (v4720 & 0x1fffff)
  t478 = extract<31:0>((0x10 + v4718))
  t479 = (v4731 & 0x1fffff)
  t480 = extract<31:0>(v4744)
  t481 = (v4751 & 0x1fffff)
  t482 = (v4734 - v4723)
  t483 = (extract<31:0>(v4744) + zext<?>(v4764))
  t484 = (v4770 & 0x1fffff)
  t485 = extract<31:0>(v4807)
  t486 = (v4814 & 0x1fffff)
  t487 = (v4795 - v4754)
  t488 = (extract<31:0>(v4807) + zext<?>(v4827))
  t489 = (v4833 & 0x1fffff)
  t490 = (v4817 - v4884)
  t491 = ((((~(v4903) & ~(v4907)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4894))
  t492 = zext<?>(v4995)
  t493 = extract<63:56>(v6666)
  t494 = extract<55:48>(v6666)
  t495 = extract<47:40>(v6666)
  t496 = extract<39:32>(v6666)
  t497 = extract<31:24>(v6666)
  t498 = extract<23:16>(v6666)
  t499 = extract<15:8>(v6666)
  t500 = extract<63:56>(v9454)
  t501 = extract<55:48>(v9454)
  t502 = extract<47:40>(v9454)
  t503 = extract<39:32>(v9454)
  t504 = extract<31:24>(v9454)
  t505 = extract<23:16>(v9454)
  t506 = extract<15:8>(v9454)
  t507 = extract<63:56>(v9654)
  t508 = extract<55:48>(v9654)
  t509 = extract<47:40>(v9654)
  t510 = extract<39:32>(v9654)
  t511 = extract<31:24>(v9654)
  t512 = extract<23:16>(v9654)
  t513 = extract<15:8>(v9654)
  t514 = extract<63:56>(v10038)
  t515 = extract<55:48>(v10038)
  t516 = extract<47:40>(v10038)
  t517 = extract<39:32>(v10038)
  t518 = extract<31:24>(v10038)
  t519 = extract<23:16>(v10038)
  t520 = extract<15:8>(v10038)
  t521 = extract<63:56>(v10100)
  t522 = extract<55:48>(v10100)
  t523 = extract<47:40>(v10100)
  t524 = extract<39:32>(v10100)
  t525 = extract<31:24>(v10100)
  t526 = extract<23:16>(v10100)
  t527 = extract<15:8>(v10100)
  t528 = extract<63:56>(v10404)
  t529 = extract<55:48>(v10404)
  t530 = extract<47:40>(v10404)
  t531 = extract<39:32>(v10404)
  t532 = extract<31:24>(v10404)
  t533 = extract<23:16>(v10404)
  t534 = extract<15:8>(v10404)
  t535 = extract<63:56>(v10916)
  t536 = extract<55:48>(v10916)
  t537 = extract<47:40>(v10916)
  t538 = extract<39:32>(v10916)
  t539 = extract<31:24>(v10916)
  t540 = extract<23:16>(v10916)
  t541 = extract<15:8>(v10916)
  t542 = extract<63:56>(v12051)
  t543 = extract<55:48>(v12051)
  t544 = extract<47:40>(v12051)
  t545 = extract<39:32>(v12051)
  t546 = extract<31:24>(v12051)
  t547 = extract<23:16>(v12051)
  t548 = extract<15:8>(v12051)
  t549 = extract<63:56>(v12069)
  t550 = extract<55:48>(v12069)
  t551 = extract<47:40>(v12069)
  t552 = extract<39:32>(v12069)
  t553 = extract<31:24>(v12069)
  t554 = extract<23:16>(v12069)
  t555 = extract<15:8>(v12069)
  t556 = extract<63:56>(v12097)
  t557 = extract<55:48>(v12097)
  t558 = extract<47:40>(v12097)
  t559 = extract<39:32>(v12097)
  t560 = extract<31:24>(v12097)
  t561 = extract<23:16>(v12097)
  t562 = extract<15:8>(v12097)
  t563 = extract<63:56>(v12110)
  t564 = extract<55:48>(v12110)
  t565 = extract<47:40>(v12110)
  t566 = extract<39:32>(v12110)
  t567 = extract<31:24>(v12110)
  t568 = extract<23:16>(v12110)
  t569 = extract<15:8>(v12110)
  t570 = extract<63:56>(v12125)
  t571 = extract<55:48>(v12125)
  t572 = extract<47:40>(v12125)
  t573 = extract<39:32>(v12125)
  t574 = extract<31:24>(v12125)
  t575 = extract<23:16>(v12125)
  t576 = extract<15:8>(v12125)
  t577 = extract<63:56>(v12138)
  t578 = extract<55:48>(v12138)
  t579 = extract<47:40>(v12138)
  t580 = extract<39:32>(v12138)
  t581 = extract<31:24>(v12138)
  t582 = extract<23:16>(v12138)
  t583 = extract<15:8>(v12138)
  t584 = extract<63:56>(v12151)
  t585 = extract<55:48>(v12151)
  t586 = extract<47:40>(v12151)
  t587 = extract<39:32>(v12151)
  t588 = extract<31:24>(v12151)
  t589 = extract<23:16>(v12151)
  t590 = extract<15:8>(v12151)
  t591 = extract<63:56>(v12511)
  t592 = extract<55:48>(v12511)
  t593 = extract<47:40>(v12511)
  t594 = extract<39:32>(v12511)
  t595 = extract<31:24>(v12511)
  t596 = extract<23:16>(v12511)
  t597 = extract<15:8>(v12511)
  t598 = (0x3d9e1bf1 * extract<31:0>(v12125))
  t599 = (v13444 * 0x619eb4d9)
  t600 = (0xd16060d4 + v13449)
  t601 = (v13454 + 0xed6195eb)
  t602 = extract<63:56>(v13464)
  t603 = extract<55:48>(v13464)
  t604 = extract<47:40>(v13464)
  t605 = extract<39:32>(v13464)
  t606 = extract<31:24>(v13463)
  t607 = extract<23:16>(v13463)
  t608 = extract<15:8>(v13463)
  t609 = (v13463 >> 0x3)
  t610 = extract<31:0>((v13488 + v13001))
  t611 = (v13487 & 0x77704501)
  t612 = extract<31:0>((v13508 * 0x2))
  t613 = (v13504 - v13531)
  t614 = (v13558 & 0x7770)
  t615 = (v13504 & 0x1ffff)
  t616 = (v13536 & 0x1ffff)
  t617 = (v13463 << 0xc)
  t618 = (v13463 >> 0x14)
  t619 = (v13580 - v13588)
  t620 = (v13605 + 0x3bb8)
  t621 = (v13580 - 0x4501)
  t622 = (extract<31:0>(v13656) - extract<31:0>(v13631))
  t623 = (v13664 << 0x11)
  t624 = (v13673 | v13588)
  t625 = extract<31:24>(v13681)
  t626 = extract<23:16>(v13681)
  t627 = extract<15:8>(v13681)
  t628 = extract<63:56>(v15355)
  t629 = extract<55:48>(v15355)
  t630 = extract<47:40>(v15355)
  t631 = extract<39:32>(v15355)
  t632 = extract<31:24>(v15355)
  t633 = extract<23:16>(v15355)
  t634 = extract<15:8>(v15355)
  t635 = extract<63:56>(v15824)
  t636 = extract<55:48>(v15824)
  t637 = extract<47:40>(v15824)
  t638 = extract<39:32>(v15824)
  t639 = extract<31:24>(v15824)
  t640 = extract<23:16>(v15824)
  t641 = extract<15:8>(v15824)
  t642 = extract<63:56>(v15766)
  t643 = extract<55:48>(v15766)
  t644 = extract<47:40>(v15766)
  t645 = extract<39:32>(v15766)
  t646 = extract<31:24>(v15766)
  t647 = extract<23:16>(v15766)
  t648 = extract<15:8>(v15766)
  t649 = extract<63:56>(v16002)
  t650 = extract<55:48>(v16002)
  t651 = extract<47:40>(v16002)
  t652 = extract<39:32>(v16002)
  t653 = extract<31:24>(v16002)
  t654 = extract<23:16>(v16002)
  t655 = extract<15:8>(v16002)
  t656 = extract<63:56>(v16665)
  t657 = extract<55:48>(v16665)
  t658 = extract<47:40>(v16665)
  t659 = extract<39:32>(v16665)
  t660 = extract<31:24>(v16665)
  t661 = extract<23:16>(v16665)
  t662 = extract<15:8>(v16665)
  t663 = extract<63:56>(v17235)
  t664 = extract<55:48>(v17235)
  t665 = extract<47:40>(v17235)
  t666 = extract<39:32>(v17235)
  t667 = extract<31:24>(v17235)
  t668 = extract<23:16>(v17235)
  t669 = extract<15:8>(v17235)
  t670 = extract<63:56>(v17291)
  t671 = extract<55:48>(v17291)
  t672 = extract<47:40>(v17291)
  t673 = extract<39:32>(v17291)
  t674 = extract<31:24>(v17291)
  t675 = extract<23:16>(v17291)
  t676 = extract<15:8>(v17291)
  t677 = extract<63:56>(v17330)
  t678 = extract<55:48>(v17330)
  t679 = extract<47:40>(v17330)
  t680 = extract<39:32>(v17330)
  t681 = extract<31:24>(v17330)
  t682 = extract<23:16>(v17330)
  t683 = extract<15:8>(v17330)
  t684 = extract<63:56>(v17343)
  t685 = extract<55:48>(v17343)
  t686 = extract<47:40>(v17343)
  t687 = extract<39:32>(v17343)
  t688 = extract<31:24>(v17343)
  t689 = extract<23:16>(v17343)
  t690 = extract<15:8>(v17343)
  t691 = extract<63:56>(v17356)
  t692 = extract<55:48>(v17356)
  t693 = extract<47:40>(v17356)
  t694 = extract<39:32>(v17356)
  t695 = extract<31:24>(v17356)
  t696 = extract<23:16>(v17356)
  t697 = extract<15:8>(v17356)
  t698 = extract<63:56>(v17369)
  t699 = extract<55:48>(v17369)
  t700 = extract<47:40>(v17369)
  t701 = extract<39:32>(v17369)
  t702 = extract<31:24>(v17369)
  t703 = extract<23:16>(v17369)
  t704 = extract<15:8>(v17369)
  t705 = extract<63:56>(v17395)
  t706 = extract<55:48>(v17395)
  t707 = extract<47:40>(v17395)
  t708 = extract<39:32>(v17395)
  t709 = extract<31:24>(v17395)
  t710 = extract<23:16>(v17395)
  t711 = extract<15:8>(v17395)
  t712 = extract<63:56>(v17408)
  t713 = extract<55:48>(v17408)
  t714 = extract<47:40>(v17408)
  t715 = extract<39:32>(v17408)
  t716 = extract<31:24>(v17408)
  t717 = extract<23:16>(v17408)
  t718 = extract<15:8>(v17408)
  t719 = extract<63:56>(v17447)
  t720 = extract<55:48>(v17447)
  t721 = extract<47:40>(v17447)
  t722 = extract<39:32>(v17447)
  t723 = extract<31:24>(v17447)
  t724 = extract<23:16>(v17447)
  t725 = extract<15:8>(v17447)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18088d56d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805d8228: mov rbp, rsp
    rbp = v2770;

    // 0x1805d8232: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805d823d: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805d824c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805d8254: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805d82a3: mov r9, rdx
    r9 = v2884;

    // 0x1805d82c4: lea rsi, [rax + rdi]
    rsi = t1;

    // 0x1805d82c8: sub rsi, r10
    rsi = t2;

    // 0x1805d82cb: imul rsi, r9
    rsi = v2920;

    // 0x1805d82dc: sub rax, rsi
    rax = t3;

    // 0x1805d82e2: add rdx, rsi
    rdx = t4;

    // 0x1805d82e5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805d82f1: imul rax, r11
    rax = v2950;

    // 0x1805d82f5: add rdx, rax
    rdx = t5;

    // 0x1805d82f8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805d8304: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805d8310: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805d831c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805d832b: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x1805d8333: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805d8342: mov eax, dword ptr [r12 + 0xf0]
    rax = t6;

    // 0x1805d834d: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1805d835c: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1805d8368: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1805d83b8: mov r8, rdi
    r8 = v2934;

    // 0x1805d83bb: mov rsi, rdi
    rsi = v2934;

    // 0x1805d83d4: imul rdi, rcx
    rdi = v3170;

    // 0x1805d83f9: mov rsi, r8
    rsi = v3156;

    // 0x1805d8410: imul rdi, rcx
    rdi = v3248;

    // 0x1805d8428: mov r13, rax
    r13 = v3145;

    // 0x1805d842b: xor rbx, r9
    rbx = t7;

    // 0x1805d843c: sub r15, r9
    r15 = t8;

    // 0x1805d843f: mov rdx, r11
    rdx = v2865;

    // 0x1805d8442: imul rdx, r15
    rdx = v3311;

    // 0x1805d8499: mov rbx, rsi
    rbx = v3414;

    // 0x1805d84c7: add rdx, r15
    rdx = t9;

    // 0x1805d84d4: add rax, rdx
    rax = t10;

    // 0x1805d84e8: add rdx, r15
    rdx = t11;

    // 0x1805d84f5: add rax, rdx
    rax = t12;

    // 0x1805d8509: add rdx, r15
    rdx = t13;

    // 0x1805d8516: add rax, rdx
    rax = t14;

    // 0x1805d8524: mov rdx, r10
    rdx = v2818;

    // 0x1805d854e: imul rax, qword ptr [rbp - 0x18]
    rax = v3619;

    // 0x1805d8564: add rsi, r15
    rsi = t15;

    // 0x1805d8567: sub rsi, rax
    rsi = t16;

    // 0x1805d8574: add rax, rsi
    rax = t17;

    // 0x1805d8587: mov esi, dword ptr [rbp - 0x20]
    rsi = t6;

    // 0x1805d858a: sub eax, esi
    rax = t18;

    // 0x1805d858c: add eax, 0xdbefc2b1
    rax = t19;

    // 0x1805d8591: imul eax, r11d
    rax = t19;

    // 0x1805d8595: add eax, esi
    rax = t20;

    // 0x1805d85aa: mov rax, r8
    rax = v3156;

    // 0x1805d85bd: imul rsi, rcx
    rsi = v3769;

    // 0x1805d85fc: add rax, r15
    rax = t21;

    // 0x1805d8609: add rcx, rax
    rcx = t22;

    // 0x1805d862a: mov rsi, r13
    rsi = v3289;

    // 0x1805d862d: xor rsi, rdx
    rsi = v3893;

    // 0x1805d8634: mov rcx, rsi
    rcx = v3904;

    // 0x1805d863b: mov rdi, rsi
    rdi = v3904;

    // 0x1805d8667: mov rdx, r13
    rdx = v3289;

    // 0x1805d866e: xor rdx, rax
    rdx = v3965;

    // 0x1805d8675: mov rcx, rdx
    rcx = v3987;

    // 0x1805d867c: mov rsi, rdx
    rsi = v3987;

    // 0x1805d8690: mov rax, rsi
    rax = v4023;

    // 0x1805d86a1: mov rdx, r13
    rdx = v3289;

    // 0x1805d86a4: xor rdx, r8
    rdx = v4047;

    // 0x1805d86ab: mov rcx, rdx
    rcx = v4058;

    // 0x1805d86b2: mov rsi, rdx
    rsi = v4058;

    // 0x1805d86e0: mov r8, rbx
    r8 = v3422;

    // 0x1805d86e3: lea r13, [rbx + r15]
    r13 = t23;

    // 0x1805d86e7: mov rax, r11
    rax = v2865;

    // 0x1805d86ea: imul r13, r11
    r13 = v4125;

    // 0x1805d86ee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3435;

    // 0x1805d86f2: lea r12, [rdx + r15]
    r12 = t24;

    // 0x1805d86f6: imul r12, r11
    r12 = v4135;

    // 0x1805d86fa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3473;

    // 0x1805d86fe: imul rdi, r11
    rdi = v4141;

    // 0x1805d8702: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3511;

    // 0x1805d8706: imul rbx, r11
    rbx = v4147;

    // 0x1805d870a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3549;

    // 0x1805d870e: imul r10, r11
    r10 = v4153;

    // 0x1805d871d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3669;

    // 0x1805d8721: imul rsi, r11
    rsi = v4178;

    // 0x1805d8729: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3857;

    // 0x1805d872d: imul rsi, r11
    rsi = v4195;

    // 0x1805d8744: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3089;

    // 0x1805d8748: sub rsi, r15
    rsi = t25;

    // 0x1805d874f: imul r11, rsi
    r11 = v4238;

    // 0x1805d8757: add r8, rsi
    r8 = t26;

    // 0x1805d875a: imul r8, rax
    r8 = v4272;

    // 0x1805d8762: mov r11, rax
    r11 = v4127;

    // 0x1805d8765: mov rax, qword ptr [rbp - 0x50]
    rax = v3935;

    // 0x1805d8769: imul rax, qword ptr [rbp - 0x18]
    rax = v4297;

    // 0x1805d876e: add rdx, rsi
    rdx = t27;

    // 0x1805d8771: sub rdx, rax
    rdx = t28;

    // 0x1805d8782: imul rdx, r11
    rdx = v4311;

    // 0x1805d879b: mov rax, qword ptr [rbp - 0x58]
    rax = v3690;

    // 0x1805d87c9: mov r14, r11
    r14 = v4428;

    // 0x1805d87d5: or rcx, r9
    rcx = v4089;

    // 0x1805d87f2: mov r9, qword ptr [rbp - 0x30]
    r9 = v3321;

    // 0x1805d8813: mov r13, rax
    r13 = v4466;

    // 0x1805d8824: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3289;

    // 0x1805d8828: xor rdx, rax
    rdx = v4588;

    // 0x1805d882f: mov rcx, rdx
    rcx = v4599;

    // 0x1805d8836: mov r9, rdx
    r9 = v4599;

    // 0x1805d8844: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4180;

    // 0x1805d8848: mov ebx, dword ptr [rbp - 0xa8]
    rbx = t20;

    // 0x1805d8885: imul rcx, rax
    rcx = v4704;

    // 0x1805d888e: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2974;

    // 0x1805d8895: mov eax, r9d
    rax = t29;

    // 0x1805d8898: and eax, edi
    rax = t30;

    // 0x1805d889a: lea esi, [r9 + 0x10]
    rsi = t31;

    // 0x1805d889e: and esi, edi
    rsi = t32;

    // 0x1805d88a0: mov rdx, r9
    rdx = v4718;

    // 0x1805d88a3: shr rdx, 0x15
    rdx = t33;

    // 0x1805d88a7: mov ebx, edx
    rbx = t34;

    // 0x1805d88a9: and ebx, edi
    rbx = t35;

    // 0x1805d88ad: adc edx, 0
    rdx = t36;

    // 0x1805d88b0: mov eax, edx
    rax = t36;

    // 0x1805d88b2: shl rdx, 0x15
    rdx = t37;

    // 0x1805d88b6: or rsi, rdx
    rsi = t38;

    // 0x1805d88b9: and eax, edi
    rax = t39;

    // 0x1805d88bb: mov rdx, r9
    rdx = v4718;

    // 0x1805d88be: mov r12, r9
    r12 = v4718;

    // 0x1805d88c1: shr rdx, 0x2a
    rdx = t40;

    // 0x1805d88c5: mov r9d, edx
    r9 = t41;

    // 0x1805d88c8: and r9d, edi
    r9 = t42;

    // 0x1805d88cd: adc edx, 0
    rdx = t43;

    // 0x1805d88da: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3789;

    // 0x1805d88e1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3819;

    // 0x1805d88ec: mov eax, edx
    rax = t43;

    // 0x1805d88ee: shl rdx, 0x2a
    rdx = t44;

    // 0x1805d88fc: and rsi, rbx
    rsi = t45;

    // 0x1805d88ff: or rsi, rdx
    rsi = t46;

    // 0x1805d8902: and eax, edi
    rax = t47;

    // 0x1805d8904: mov rdx, r12
    rdx = v4805;

    // 0x1805d8907: shr rdx, 0x3f
    rdx = t48;

    // 0x1805d8911: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4197;

    // 0x1805d891a: mov rax, qword ptr [rbp - 0x70]
    rax = v4257;

    // 0x1805d8923: mov rax, qword ptr [rbp - 0x68]
    rax = v4280;

    // 0x1805d892c: mov rax, qword ptr [rbp - 0x58]
    rax = v4402;

    // 0x1805d8938: seta bl
    rbx = t49;

    // 0x1805d893b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4319;

    // 0x1805d893f: mov r9, qword ptr [rbp - 0x10]
    r9 = v4349;

    // 0x1805d8947: xor bl, dl
    rbx = t50;

    // 0x1805d8949: btr rsi, 0x3f
    rsi = t51;

    // 0x1805d894e: add rsi, r14
    rsi = t52;

    // 0x1805d8951: movzx eax, bl
    rax = t53;

    // 0x1805d8954: shl rax, 0x3f
    rax = t54;

    // 0x1805d8958: add rsi, rax
    rsi = t55;

    // 0x1805d895f: sub rsi, rcx
    rsi = t56;

    // 0x1805d896f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v5022;

    // 0x1805d8974: sub r11, rsi
    r11 = t57;

    // 0x1805d8977: add r8, rsi
    r8 = t58;

    // 0x1805d897a: imul r11, qword ptr [rbp - 0x88]
    r11 = v5058;

    // 0x1805d8982: add r8, r11
    r8 = t59;

    // 0x1805d898a: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d89a1: mov rsi, rax
    rsi = v5088;

    // 0x1805d89a4: mov r11, rax
    r11 = v5088;

    // 0x1805d89b9: mov r10, rsi
    r10 = v5121;

    // 0x1805d89d4: mov r15, r11
    r15 = v5119;

    // 0x1805d89e7: mov rsi, qword ptr [rdx + r8]
    rsi = v4846;

    // 0x1805d8a10: mov rax, rsi
    rax = v5227;

    // 0x1805d8a17: mov rcx, rsi
    rcx = v5227;

    // 0x1805d8a27: mov rcx, rax
    rcx = v5295;

    // 0x1805d8ac7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3289;

    // 0x1805d8ad9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5227;

    // 0x1805d8b16: mov r10, qword ptr [rbp - 0x58]
    r10 = v5121;

    // 0x1805d8b54: mov r15, qword ptr [rbp - 0x20]
    r15 = v5310;

    // 0x1805d8b96: mov rsi, rdx
    rsi = v5951;

    // 0x1805d8ba0: mov rcx, rsi
    rcx = v5994;

    // 0x1805d8ba7: mov r11, rsi
    r11 = v5994;

    // 0x1805d8bc5: mov rsi, rdx
    rsi = v5951;

    // 0x1805d8bcf: mov rcx, rsi
    rcx = v6052;

    // 0x1805d8bd6: mov r10, rsi
    r10 = v6052;

    // 0x1805d8c01: mov r10, rdx
    r10 = v5951;

    // 0x1805d8c0b: mov rcx, r10
    rcx = v6119;

    // 0x1805d8c12: mov rbx, r10
    rbx = v6119;

    // 0x1805d8c44: mov rcx, rdx
    rcx = v6184;

    // 0x1805d8c4b: mov rbx, rdx
    rbx = v6184;

    // 0x1805d8c52: shr rbx, cl
    rbx = v6199;

    // 0x1805d8c7b: mov r13, qword ptr [rbp - 0x90]
    r13 = v2820;

    // 0x1805d8c99: mov r12, qword ptr [rbp - 0x40]
    r12 = v4673;

    // 0x1805d8c9d: or rax, r12
    rax = v6314;

    // 0x1805d8ca8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2974;

    // 0x1805d8caf: sub rdx, rax
    rdx = t60;

    // 0x1805d8cb2: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6337;

    // 0x1805d8cc1: sub rdi, rdx
    rdi = t61;

    // 0x1805d8cc4: add rdx, rax
    rdx = t62;

    // 0x1805d8cd4: add rax, qword ptr [rbp - 0x28]
    rax = t63;

    // 0x1805d8ce2: mov r8, qword ptr [rbp - 0x60]
    r8 = v3289;

    // 0x1805d8ce6: xor r8, rsi
    r8 = v6392;

    // 0x1805d8ced: mov rcx, r8
    rcx = v6403;

    // 0x1805d8cf4: mov r9, r8
    r9 = v6403;

    // 0x1805d8d08: add rbx, rax
    rbx = t64;

    // 0x1805d8d16: mov r14, r9
    r14 = v6453;

    // 0x1805d8d2a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3102;

    // 0x1805d8d31: mov r8, r15
    r8 = v6475;

    // 0x1805d8d34: xor r8, rsi
    r8 = v6473;

    // 0x1805d8d3b: mov rcx, r8
    rcx = v6486;

    // 0x1805d8d42: mov rax, r8
    rax = v6486;

    // 0x1805d8d56: mov r11, r15
    r11 = v6475;

    // 0x1805d8d59: xor r11, r10
    r11 = v6515;

    // 0x1805d8d60: mov rcx, r11
    rcx = v6526;

    // 0x1805d8d67: mov r9, r11
    r9 = v6526;

    // 0x1805d8d99: mov r8, r15
    r8 = v6475;

    // 0x1805d8d9c: xor r8, rax
    r8 = v6593;

    // 0x1805d8da3: mov rcx, r8
    rcx = v6604;

    // 0x1805d8daa: mov r10, r8
    r10 = v6604;

    // 0x1805d8dcb: mov rax, qword ptr [rbp - 0x88]
    rax = v4295;

    // 0x1805d8dd2: imul rdi, rax
    rdi = v6359;

    // 0x1805d8dd6: imul rbx, rax
    rbx = v6434;

    // 0x1805d8dee: imul rax, r12
    rax = v6683;

    // 0x1805d8df5: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x1805d8e0d: imul r11, r8
    r11 = v6719;

    // 0x1805d8e14: sete bl
    rbx = t65;

    // 0x1805d8e21: mov r8, r15
    r8 = v6475;

    // 0x1805d8e24: xor r8, rsi
    r8 = v6740;

    // 0x1805d8e2b: mov rcx, r8
    rcx = v6751;

    // 0x1805d8e32: mov r10, r8
    r10 = v6751;

    // 0x1805d8e58: mov r10, qword ptr [rdi + rdx]
    r10 = v4846;

    // 0x1805d8e69: mov r8, rdx
    r8 = v6825;

    // 0x1805d8e7a: mov rsi, r15
    rsi = v6475;

    // 0x1805d8e7d: xor rsi, rdx
    rsi = v6845;

    // 0x1805d8e84: mov rcx, rsi
    rcx = v6856;

    // 0x1805d8e8b: mov rdi, rsi
    rdi = v6856;

    // 0x1805d8ea9: mov rax, rdi
    rax = v6896;

    // 0x1805d8ec0: add rcx, r11
    rcx = v6914;

    // 0x1805d8ec3: mov rsi, rcx
    rsi = v6946;

    // 0x1805d8eca: mov rdx, r10
    rdx = v6817;

    // 0x1805d8ecd: mov rcx, r10
    rcx = v6817;

    // 0x1805d8ed4: mov r9, qword ptr [rbp - 0x38]
    r9 = v5227;

    // 0x1805d8ed8: mov rax, r9
    rax = v6978;

    // 0x1805d8ef5: mov rsi, r10
    rsi = v6817;

    // 0x1805d8efc: mov r8, r10
    r8 = v6817;

    // 0x1805d8f05: mov r14, r10
    r14 = v6817;

    // 0x1805d8f65: mov r10, r9
    r10 = v6978;

    // 0x1805d8f76: mov r11, r9
    r11 = v6978;

    // 0x1805d9044: or r14, r11
    r14 = v7588;

    // 0x1805d9058: or r14, r10
    r14 = v7611;

    // 0x1805d905f: mov rcx, r11
    rcx = v7625;

    // 0x1805d9066: btr r14, 0x3f
    r14 = v7618;

    // 0x1805d906b: or r14, rcx
    r14 = v7629;

    // 0x1805d9078: mov rsi, r14
    rsi = v7639;

    // 0x1805d907b: xor rsi, rdx
    rsi = v7646;

    // 0x1805d9082: mov rcx, rsi
    rcx = v7657;

    // 0x1805d9089: mov rbx, rsi
    rbx = v7657;

    // 0x1805d90a0: mov r8, r14
    r8 = v7639;

    // 0x1805d90a3: xor r8, rdi
    r8 = v7693;

    // 0x1805d90aa: mov rcx, r8
    rcx = v7704;

    // 0x1805d90b1: mov rsi, r8
    rsi = v7704;

    // 0x1805d90d3: mov rdi, r14
    rdi = v7639;

    // 0x1805d90dd: xor rdi, rdx
    rdi = v7755;

    // 0x1805d90e4: mov rcx, rdi
    rcx = v7777;

    // 0x1805d90eb: mov r8, rdi
    r8 = v7777;

    // 0x1805d9126: xor r14, rsi
    r14 = v7849;

    // 0x1805d912d: mov rcx, r14
    rcx = v7858;

    // 0x1805d9134: mov r8, r14
    r8 = v7858;

    // 0x1805d9173: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6998;

    // 0x1805d917e: mov rax, qword ptr [rbp - 0x10]
    rax = v6946;

    // 0x1805d9182: add rax, r15
    rax = v7981;

    // 0x1805d919c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3102;

    // 0x1805d91a3: mov rax, r10
    rax = v8003;

    // 0x1805d91a6: xor rax, rsi
    rax = v8001;

    // 0x1805d91ad: mov rcx, rax
    rcx = v8014;

    // 0x1805d91b4: mov rdx, rax
    rdx = v8014;

    // 0x1805d91cb: mov r8, r10
    r8 = v8003;

    // 0x1805d91ce: xor r8, rdi
    r8 = v8050;

    // 0x1805d91d5: mov rcx, r8
    rcx = v8061;

    // 0x1805d91dc: mov rax, r8
    rax = v8061;

    // 0x1805d91fe: mov rdi, r10
    rdi = v8003;

    // 0x1805d9201: xor rdi, rsi
    rdi = v8112;

    // 0x1805d9208: mov rcx, rdi
    rcx = v8123;

    // 0x1805d920f: mov r8, rdi
    r8 = v8123;

    // 0x1805d924a: mov rdi, r10
    rdi = v8003;

    // 0x1805d924d: xor rdi, rsi
    rdi = v8195;

    // 0x1805d9254: mov rcx, rdi
    rcx = v8206;

    // 0x1805d925b: mov r8, rdi
    r8 = v8206;

    // 0x1805d9262: shr r8, cl
    r8 = v8221;

    // 0x1805d927c: mov r9, qword ptr [rbp - 0x88]
    r9 = v4295;

    // 0x1805d9293: imul r11, rcx
    r11 = v7993;

    // 0x1805d92b0: mov rdx, r12
    rdx = v8303;

    // 0x1805d92b3: xor rdx, rax
    rdx = v8305;

    // 0x1805d92ba: mov rcx, rdx
    rcx = v8316;

    // 0x1805d92c1: mov r13, rdx
    r13 = v8316;

    // 0x1805d92d5: mov rdi, r12
    rdi = v8303;

    // 0x1805d92d8: xor rdi, rsi
    rdi = v8345;

    // 0x1805d92df: mov rcx, rdi
    rcx = v8356;

    // 0x1805d92e6: mov r8, rdi
    r8 = v8356;

    // 0x1805d931e: mov rdx, r12
    rdx = v8303;

    // 0x1805d9321: xor rdx, rax
    rdx = v8430;

    // 0x1805d9328: mov rcx, rdx
    rcx = v8441;

    // 0x1805d932f: mov rsi, rdx
    rsi = v8441;

    // 0x1805d9365: mov rdx, r12
    rdx = v8303;

    // 0x1805d9368: xor rdx, rax
    rdx = v8504;

    // 0x1805d936f: mov rcx, rdx
    rcx = v8515;

    // 0x1805d9376: mov rsi, rdx
    rsi = v8515;

    // 0x1805d93ac: xor r12, rdx
    r12 = v8585;

    // 0x1805d93b3: mov rcx, r12
    rcx = v8594;

    // 0x1805d93ba: mov rbx, r12
    rbx = v8594;

    // 0x1805d93ce: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6666;

    // 0x1805d93e3: mov rcx, rbx
    rcx = v8645;

    // 0x1805d93e6: mov rax, qword ptr [rbp - 0x10]
    rax = v6946;

    // 0x1805d93ed: sub rcx, r15
    rcx = v8656;

    // 0x1805d9407: add rax, r15
    rax = v8690;

    // 0x1805d940d: mov rcx, rax
    rcx = v8706;

    // 0x1805d942a: imul rdx, rcx
    rdx = v8682;

    // 0x1805d942e: mov r12, rcx
    r12 = v8742;

    // 0x1805d9434: mov r14, rax
    r14 = v8755;

    // 0x1805d943b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6817;

    // 0x1805d9464: mov rdi, rdx
    rdi = v8776;

    // 0x1805d9480: mov r9, r8
    r9 = v8878;

    // 0x1805d9487: or rcx, r9
    rcx = v8835;

    // 0x1805d94cc: or rcx, r8
    rcx = v9002;

    // 0x1805d94cf: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d950b: mov r10, r8
    r10 = v9105;

    // 0x1805d9512: or r9, r10
    r9 = v9115;

    // 0x1805d9515: mov rax, qword ptr [rbp - 0x58]
    rax = v5121;

    // 0x1805d954d: or r9, r8
    r9 = v9220;

    // 0x1805d9558: add r9, rcx
    r9 = v9009;

    // 0x1805d9565: mov r15, qword ptr [rbp - 0x90]
    r15 = v2820;

    // 0x1805d956f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2818;

    // 0x1805d957c: mov rax, qword ptr [rbp - 0x138]
    rax = v2999;

    // 0x1805d9583: sub rax, r9
    rax = t66;

    // 0x1805d9586: mov rcx, rax
    rcx = v9292;

    // 0x1805d9589: mov r13, qword ptr [rbp - 0x40]
    r13 = v4673;

    // 0x1805d958d: imul rcx, r13
    rcx = v9300;

    // 0x1805d9591: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2974;

    // 0x1805d9598: sub r8, r9
    r8 = t67;

    // 0x1805d959b: sub r8, rcx
    r8 = t68;

    // 0x1805d959e: mov r11, qword ptr [rbp - 0x28]
    r11 = v6699;

    // 0x1805d95a2: imul r8, r11
    r8 = v9318;

    // 0x1805d95a6: sub rdx, rcx
    rdx = t69;

    // 0x1805d95a9: lea rsi, [rcx + r8]
    rsi = t70;

    // 0x1805d95ad: sub rdx, r8
    rdx = t71;

    // 0x1805d95b0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7957;

    // 0x1805d95b4: or rdi, qword ptr [rbp - 0x80]
    rdi = v6825;

    // 0x1805d95b8: sub rax, rsi
    rax = t72;

    // 0x1805d95bb: mov r8, rdi
    r8 = v9352;

    // 0x1805d95c2: sub rdx, r8
    rdx = v9342;

    // 0x1805d95cf: add r10, rdx
    r10 = t73;

    // 0x1805d95d2: add r9, rsi
    r9 = t74;

    // 0x1805d95d5: sub rax, r8
    rax = v9359;

    // 0x1805d95d8: add r9, r8
    r9 = v9391;

    // 0x1805d95db: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8273;

    // 0x1805d95df: imul r10, rcx
    r10 = v9383;

    // 0x1805d95e3: sub rax, r10
    rax = t75;

    // 0x1805d95e6: add r9, r10
    r9 = t76;

    // 0x1805d95e9: mov r10, r12
    r10 = v8753;

    // 0x1805d95f0: imul rax, r12
    rax = v9421;

    // 0x1805d95f4: add r9, rax
    r9 = t77;

    // 0x1805d95f7: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1805d9607: mov rax, qword ptr [rbp - 0x140]
    rax = v3025;

    // 0x1805d960e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3291;

    // 0x1805d9615: sub rax, rdx
    rax = t78;

    // 0x1805d9618: mov rsi, r13
    rsi = v9302;

    // 0x1805d961b: mov r14, r13
    r14 = v9302;

    // 0x1805d961e: imul rsi, rax
    rsi = v9490;

    // 0x1805d962f: add rdx, rsi
    rdx = t79;

    // 0x1805d9632: sub r8, rdx
    r8 = t80;

    // 0x1805d9635: mov r15, rdx
    r15 = v9515;

    // 0x1805d9642: add rdx, r8
    rdx = t81;

    // 0x1805d9645: imul rdx, r11
    rdx = v9535;

    // 0x1805d9649: add rsi, rdx
    rsi = t82;

    // 0x1805d964c: sub rax, rsi
    rax = t83;

    // 0x1805d964f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3076;

    // 0x1805d9656: xor r9, qword ptr [rbp - 0x100]
    r9 = t84;

    // 0x1805d965d: mov rsi, r9
    rsi = v9565;

    // 0x1805d9660: sub rsi, r15
    rsi = t85;

    // 0x1805d9663: sub rsi, rdx
    rsi = t86;

    // 0x1805d9666: add rdx, r15
    rdx = t87;

    // 0x1805d9669: mov r8, rdi
    r8 = v9352;

    // 0x1805d9670: sub rsi, r8
    rsi = v9582;

    // 0x1805d9673: sub rax, r8
    rax = v9555;

    // 0x1805d9676: add rdx, r8
    rdx = v9590;

    // 0x1805d9679: imul rsi, rcx
    rsi = v9604;

    // 0x1805d967d: mov r13, rcx
    r13 = v9415;

    // 0x1805d9680: sub rax, rsi
    rax = t88;

    // 0x1805d9683: add rdx, rsi
    rdx = t89;

    // 0x1805d9686: imul rax, r10
    rax = v9634;

    // 0x1805d968a: add rdx, rax
    rdx = t90;

    // 0x1805d9692: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5663;

    // 0x1805d96ae: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5778;

    // 0x1805d96b5: mov r8, rsi
    r8 = v9711;

    // 0x1805d96cf: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5902;

    // 0x1805d96ea: mov rdx, rcx
    rdx = v9709;

    // 0x1805d96f1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5682;

    // 0x1805d96fe: mov rax, rsi
    rax = v9752;

    // 0x1805d970b: mov r11, qword ptr [rbp - 0x50]
    r11 = v6301;

    // 0x1805d9713: add rcx, r10
    rcx = v9778;

    // 0x1805d9716: mov r15, qword ptr [rbp - 0x148]
    r15 = v3038;

    // 0x1805d971d: sub r15, rcx
    r15 = t91;

    // 0x1805d9720: mov rdx, r15
    rdx = v9850;

    // 0x1805d9723: imul rdx, r14
    rdx = v9858;

    // 0x1805d9731: mov r10, qword ptr [rbp - 0x90]
    r10 = v2820;

    // 0x1805d973e: sub rsi, rdx
    rsi = t92;

    // 0x1805d974b: add r8, rsi
    r8 = t93;

    // 0x1805d975b: mov rax, qword ptr [rbp - 0x98]
    rax = v2818;

    // 0x1805d9768: imul r8, qword ptr [rbp - 0x28]
    r8 = v9893;

    // 0x1805d976d: sub rax, rdx
    rax = t94;

    // 0x1805d9770: add rdx, r8
    rdx = t95;

    // 0x1805d9773: sub rax, r8
    rax = t96;

    // 0x1805d9776: sub r15, rdx
    r15 = t97;

    // 0x1805d977d: sub rax, rdi
    rax = v9948;

    // 0x1805d978a: add rsi, rax
    rsi = t98;

    // 0x1805d978d: add rcx, rdx
    rcx = t99;

    // 0x1805d9790: mov rax, r15
    rax = v9956;

    // 0x1805d9793: sub rax, rdi
    rax = v9994;

    // 0x1805d9796: add rcx, rdi
    rcx = v9986;

    // 0x1805d9799: imul rsi, r13
    rsi = v9978;

    // 0x1805d979d: sub rax, rsi
    rax = t100;

    // 0x1805d97a0: add rcx, rsi
    rcx = t101;

    // 0x1805d97a3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8753;

    // 0x1805d97a7: imul rax, rsi
    rax = v10016;

    // 0x1805d97ab: add rcx, rax
    rcx = t102;

    // 0x1805d97ae: mov rdi, r12
    rdi = v9462;

    // 0x1805d97b9: mov cl, byte ptr [rbp - 0x78]
    rcx = t103;

    // 0x1805d97bc: or cl, byte ptr [rbp - 4]
    rcx = t103;

    // 0x1805d97bf: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x1805d97c6: sub rax, r9
    rax = t104;

    // 0x1805d97d1: mov rdx, r12
    rdx = v10080;

    // 0x1805d97d4: or rdx, rsi
    rdx = v10032;

    // 0x1805d97d7: imul rdx, rax
    rdx = v10070;

    // 0x1805d97db: add rdx, r9
    rdx = t105;

    // 0x1805d97f4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6817;

    // 0x1805d97fb: mov rax, qword ptr [rbp - 0x60]
    rax = v3289;

    // 0x1805d9810: add rax, rsi
    rax = v10136;

    // 0x1805d9813: mov rsi, rax
    rsi = v10175;

    // 0x1805d9823: xor rcx, qword ptr [rbp - 0xf0]
    rcx = t106;

    // 0x1805d9834: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3102;

    // 0x1805d983b: mov r10, r13
    r10 = v10204;

    // 0x1805d984c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7639;

    // 0x1805d985b: add rdx, r10
    rdx = v10208;

    // 0x1805d985e: mov r11, qword ptr [rbp - 0x158]
    r11 = v3053;

    // 0x1805d9865: sub r11, rax
    r11 = t107;

    // 0x1805d9868: mov r10, r11
    r10 = v10232;

    // 0x1805d986b: mov r15, r11
    r15 = v10232;

    // 0x1805d986e: imul r10, r14
    r10 = v10240;

    // 0x1805d9872: sub rcx, rax
    rcx = t108;

    // 0x1805d9875: sub rcx, r10
    rcx = t109;

    // 0x1805d9878: mov rax, qword ptr [rbp - 0x28]
    rax = v6699;

    // 0x1805d987c: imul rcx, rax
    rcx = v10256;

    // 0x1805d9880: mov r14, qword ptr [rbp - 0x10]
    r14 = v8753;

    // 0x1805d9893: mov rax, r13
    rax = v10204;

    // 0x1805d9896: sub r8, r9
    r8 = v10290;

    // 0x1805d9899: mov r11, r8
    r11 = v10296;

    // 0x1805d989c: mov r13, qword ptr [rbp - 0x80]
    r13 = v6825;

    // 0x1805d98a4: sub rdx, r9
    rdx = v10222;

    // 0x1805d98a7: sub rdx, r11
    rdx = v10312;

    // 0x1805d98aa: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7957;

    // 0x1805d98b2: sub r8, r11
    r8 = v10296;

    // 0x1805d98b5: sub r8, rdx
    r8 = v10334;

    // 0x1805d98bc: or r14, r13
    r14 = v10272;

    // 0x1805d98bf: or r14, rdi
    r14 = v10354;

    // 0x1805d98c2: sub r15, r10
    r15 = t110;

    // 0x1805d98c5: sub r15, rcx
    r15 = t111;

    // 0x1805d98c8: imul r15, r14
    r15 = v10376;

    // 0x1805d98cc: add r10, rsi
    r10 = t112;

    // 0x1805d98cf: add r10, rcx
    r10 = t113;

    // 0x1805d98d2: add r10, r15
    r10 = t114;

    // 0x1805d98d5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2673;

    // 0x1805d98f1: add rcx, r9
    rcx = v10279;

    // 0x1805d98f4: add rcx, r11
    rcx = v10308;

    // 0x1805d98f7: add rcx, rdx
    rcx = v10330;

    // 0x1805d98fa: add r8, rcx
    r8 = v10447;

    // 0x1805d9904: mov r9, qword ptr [rbp - 0x160]
    r9 = v3128;

    // 0x1805d991c: mov r8, qword ptr [rbp - 0x168]
    r8 = v3115;

    // 0x1805d994e: or rcx, r12
    rcx = v10539;

    // 0x1805d9959: add rcx, qword ptr [rbp - 0x110]
    rcx = v3365;

    // 0x1805d9967: mov r12, rsi
    r12 = v10412;

    // 0x1805d9978: mov rax, qword ptr [rbp - 0xa8]
    rax = v6453;

    // 0x1805d997f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6896;

    // 0x1805d999a: add rcx, rax
    rcx = v10601;

    // 0x1805d99b1: sub rbx, rdx
    rbx = v10649;

    // 0x1805d99c8: add rcx, rdx
    rcx = v10675;

    // 0x1805d99d8: mov r11, qword ptr [rbp - 0x10]
    r11 = v8753;

    // 0x1805d99dc: imul rsi, r11
    rsi = v10667;

    // 0x1805d99f5: mov rax, qword ptr [rbp - 0x40]
    rax = v4673;

    // 0x1805d99f9: imul rcx, rax
    rcx = v10726;

    // 0x1805d9a0e: imul rdx, rax
    rdx = v10742;

    // 0x1805d9a1f: imul rax, qword ptr [rbp - 0x28]
    rax = v10750;

    // 0x1805d9a38: sub rdx, rsi
    rdx = v10762;

    // 0x1805d9a4c: sub rdx, r8
    rdx = v10784;

    // 0x1805d9a5c: imul r9, qword ptr [rbp - 0x18]
    r9 = v10816;

    // 0x1805d9a71: imul r10, r11
    r10 = v10838;

    // 0x1805d9a78: add rax, rsi
    rax = v10850;

    // 0x1805d9a7b: add rax, r8
    rax = v10858;

    // 0x1805d9a9c: pop rbp
    rbp = v2057;

    // 0x1810085d3: mov rbp, rsp
    rbp = v10921;

    // 0x1810085dd: mov rsi, qword ptr [r12 + 0x198]
    rsi = v10707;

    // 0x181008615: mov rdi, rdx
    rdi = v10985;

    // 0x18100861c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18100864d: add r14, rdx
    r14 = v11056;

    // 0x1810086a1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10455;

    // 0x1810086cc: mov rdi, rcx
    rdi = v11188;

    // 0x1810086cf: mov r8, rcx
    r8 = v11188;

    // 0x1810086d2: xor rdi, rdx
    rdi = v11203;

    // 0x1810086d9: mov rcx, rdi
    rcx = v11216;

    // 0x1810086e0: mov rax, rdi
    rax = v11216;

    // 0x1810086fb: mov rdi, r8
    rdi = v11207;

    // 0x1810086fe: mov rbx, r8
    rbx = v11207;

    // 0x181008701: xor rdi, rdx
    rdi = v11256;

    // 0x181008708: mov rcx, rdi
    rcx = v11269;

    // 0x18100870f: mov r8, rdi
    r8 = v11269;

    // 0x181008716: shr r8, cl
    r8 = v11284;

    // 0x181008726: mov r10, rbx
    r10 = v11260;

    // 0x181008730: xor r10, r9
    r10 = v11305;

    // 0x181008737: mov rcx, r10
    rcx = v11327;

    // 0x18100873e: mov rdi, r10
    rdi = v11327;

    // 0x18100875d: mov r9, rbx
    r9 = v11260;

    // 0x181008760: xor r9, rdx
    r9 = v11371;

    // 0x181008767: mov rcx, r9
    rcx = v11382;

    // 0x18100876e: mov r10, r9
    r10 = v11382;

    // 0x1810087f9: mov r9, rcx
    r9 = v11572;

    // 0x1810087fc: mov r10, rcx
    r10 = v11572;

    // 0x1810087ff: xor r9, r8
    r9 = v11576;

    // 0x181008806: mov rcx, r9
    rcx = v11589;

    // 0x18100880d: mov rax, r9
    rax = v11589;

    // 0x181008828: mov r9, r10
    r9 = v11580;

    // 0x18100882b: mov r15, r10
    r15 = v11580;

    // 0x18100882e: xor r9, r8
    r9 = v11629;

    // 0x181008835: mov rcx, r9
    rcx = v11642;

    // 0x18100883c: mov r10, r9
    r10 = v11642;

    // 0x18100884d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10943;

    // 0x181008854: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11141;

    // 0x18100887b: mov r9, r15
    r9 = v11633;

    // 0x181008885: xor r9, r8
    r9 = v11718;

    // 0x18100888c: mov rcx, r9
    rcx = v11740;

    // 0x181008893: mov r10, r9
    r10 = v11740;

    // 0x1810088d0: mov r9, r15
    r9 = v11633;

    // 0x1810088d3: xor r9, rsi
    r9 = v11824;

    // 0x1810088da: mov rcx, r9
    rcx = v11835;

    // 0x1810088e1: mov r10, r9
    r10 = v11835;

    // 0x181008912: mov r15, qword ptr [rbp - 0x10]
    r15 = v11173;

    // 0x181008919: or r13, rdi
    r13 = v11924;

    // 0x18100892a: mov r8, qword ptr [rbp - 0x28]
    r8 = v10943;

    // 0x181008955: or rcx, rdx
    rcx = v11986;

    // 0x18100895f: or r13, rcx
    r13 = v11938;

    // 0x181008973: imul rcx, r13
    rcx = v12035;

    // 0x181008984: xor rdi, qword ptr [r12 + 0x120]
    rdi = t115;

    // 0x181008993: imul rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1810089a3: mov rcx, qword ptr [r12]
    rcx = v8763;

    // 0x1810089ae: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1810089b7: mov rax, qword ptr [r12 + 0x38]
    rax = v9454;

    // 0x1810089c3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1810089c8: mov rax, qword ptr [r12 + 0x78]
    rax = v9654;

    // 0x1810089d4: mov rax, qword ptr [r12 + 0x80]
    rax = v10038;

    // 0x1810089e3: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181008a10: mov rax, qword ptr [r12 + 0x188]
    rax = v10569;

    // 0x181008a1f: mov rax, qword ptr [r12 + 0x180]
    rax = v10561;

    // 0x181008a2e: mov rax, qword ptr [r12 + 0xb8]
    rax = v10100;

    // 0x181008a40: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11105;

    // 0x181008a55: mov r13, r8
    r13 = v11947;

    // 0x181008a65: mov rdx, rcx
    rdx = v12246;

    // 0x181008a78: mov r11, qword ptr [rbp - 0x58]
    r11 = v10985;

    // 0x181008a80: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11000;

    // 0x181008a84: mov rdx, rbx
    rdx = v12280;

    // 0x181008a9d: sub r8, rdi
    r8 = v12309;

    // 0x181008ab0: add rsi, rdi
    rsi = v12335;

    // 0x181008ab3: mov r14, qword ptr [rbp - 0x40]
    r14 = v11141;

    // 0x181008abb: add rsi, r9
    rsi = v12343;

    // 0x181008aec: mov r8, rdi
    r8 = v12388;

    // 0x181008b2a: sub rcx, rdi
    rcx = v12457;

    // 0x181008b3d: add rsi, rdi
    rsi = v12483;

    // 0x181008b44: add rsi, rdx
    rsi = v12491;

    // 0x181008b47: add rax, r8
    rax = t116;

    // 0x181008b83: mov rax, qword ptr [rbp - 0x20]
    rax = v11015;

    // 0x181008b97: mov rax, r15
    rax = v11922;

    // 0x181008b9a: or rax, r14
    rax = v12593;

    // 0x181008ba1: imul rdx, rax
    rdx = v12585;

    // 0x181008be0: mov r9, rdi
    r9 = v12635;

    // 0x181008be7: mov r15, r8
    r15 = v12639;

    // 0x181008c1b: mov rdx, rdi
    rdx = v12635;

    // 0x181008c22: mov r11, r8
    r11 = v12639;

    // 0x181008c78: mov r9, r8
    r9 = v12639;

    // 0x181008ca4: btr r10, 0x3f
    r10 = v12873;

    // 0x181008ca9: or r10, rax
    r10 = v12976;

    // 0x181008cb3: mov rax, rsi
    rax = v12985;

    // 0x181008cb9: imul rax, qword ptr [rbp - 0x10]
    rax = v12989;

    // 0x181008ccc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10943;

    // 0x181008cd3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12123;

    // 0x181008cef: mov r13, qword ptr [rbp - 0x30]
    r13 = v11000;

    // 0x181008d06: sub rdx, rax
    rdx = v13065;

    // 0x181008d1b: add rsi, rax
    rsi = v13042;

    // 0x181008d1e: lea rax, [rsi + rbp]
    rax = v10933;

    // 0x181008d3f: mov r8, r10
    r8 = v13125;

    // 0x181008d66: mov rdi, r10
    rdi = v13125;

    // 0x181008da7: mov r8, r10
    r8 = v13125;

    // 0x181008dd6: btr r15, 0x3f
    r15 = v13304;

    // 0x181008ddb: or r15, rax
    r15 = v13391;

    // 0x181008de8: imul r9, qword ptr [rbp - 0x10]
    r9 = v13402;

    // 0x181008ded: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10943;

    // 0x181008dfa: mov r8, rsi
    r8 = v13414;

    // 0x181008e09: imul edx, dword ptr [rbp - 0xb0]
    rdx = t117;

    // 0x181008e10: imul edx, edx, 0x619eb4d9
    rdx = t118;

    // 0x181008e16: add eax, edx
    rax = t119;

    // 0x181008e18: add eax, 0xed6195eb
    rax = t120;

    // 0x181008e1d: mov edx, eax
    rdx = t120;

    // 0x181008e1f: mov r14, rax
    r14 = v13464;

    // 0x181008e29: shr edx, 3
    rdx = t121;

    // 0x181008e32: lea eax, [rdx + rcx]
    rax = t122;

    // 0x181008e35: and edx, ecx
    rdx = t123;

    // 0x181008e40: lea esi, [rsi + rdx*2]
    rsi = t124;

    // 0x181008e43: mov edx, eax
    rdx = t122;

    // 0x181008e45: sub eax, esi
    rax = t125;

    // 0x181008e4e: mov ebx, r14d
    rbx = t120;

    // 0x181008e51: rol ebx, 0xd
    rbx = t126;

    // 0x181008e54: and ebx, ecx
    rbx = t127;

    // 0x181008e5d: and edx, ecx
    rdx = t128;

    // 0x181008e5f: and eax, ecx
    rax = t129;

    // 0x181008e64: mov r11d, r14d
    r11 = t120;

    // 0x181008e67: shl r11d, 0xc
    r11 = t130;

    // 0x181008e6b: mov ecx, r14d
    rcx = t120;

    // 0x181008e6e: shr ecx, 0x14
    rcx = t131;

    // 0x181008e73: adc bx, 0
    rbx = t132;

    // 0x181008e77: add r11d, edi
    r11 = t133;

    // 0x181008e7c: adc r11w, cx
    r11 = t134;

    // 0x181008e80: sub r11d, ebx
    r11 = t135;

    // 0x181008e83: shl r11d, 0x11
    r11 = t136;

    // 0x181008e87: or r11d, eax
    r11 = t137;

    // 0x181008ec1: mov r13, qword ptr [rbp - 0x78]
    r13 = v11171;

    // 0x181008ec5: mov rdi, r13
    rdi = v13735;

    // 0x181008ec8: xor rdi, rsi
    rdi = v13733;

    // 0x181008ecf: mov rcx, rdi
    rcx = v13746;

    // 0x181008ed6: mov rbx, rdi
    rbx = v13746;

    // 0x181008efe: mov rdi, r13
    rdi = v13735;

    // 0x181008f01: xor rdi, rax
    rdi = v13796;

    // 0x181008f08: mov rcx, rdi
    rcx = v13807;

    // 0x181008f0f: mov rsi, rdi
    rsi = v13807;

    // 0x181008f2d: mov r12, r13
    r12 = v13735;

    // 0x181008f30: xor r12, rdi
    r12 = v13854;

    // 0x181008f37: mov rcx, r12
    rcx = v13865;

    // 0x181008f3e: mov r14, r12
    r14 = v13865;

    // 0x181008f69: mov rbx, r13
    rbx = v13735;

    // 0x181008f6c: xor rbx, rdi
    rbx = v13922;

    // 0x181008f73: mov rcx, rbx
    rcx = v13933;

    // 0x181008f7a: mov r12, rbx
    r12 = v13933;

    // 0x181008fa8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11141;

    // 0x181008fc8: mov rbx, r13
    rbx = v13735;

    // 0x181008fcb: xor rbx, rdi
    rbx = v14024;

    // 0x181008fd2: mov rcx, rbx
    rcx = v14035;

    // 0x181008fd9: mov r12, rbx
    r12 = v14035;

    // 0x181009000: mov r13, rsi
    r13 = v14099;

    // 0x18100900d: mov r12, qword ptr [rbp - 0x60]
    r12 = v12097;

    // 0x181009011: mov rdi, r12
    rdi = v14105;

    // 0x181009014: xor rdi, rsi
    rdi = t138;

    // 0x181009017: imul rdi, rsi
    rdi = t139;

    // 0x18100901b: mov rcx, rdi
    rcx = v14116;

    // 0x18100901e: shr rcx, 0x3c
    rcx = t140;

    // 0x181009022: mov rbx, rdi
    rbx = v14116;

    // 0x181009025: shr rbx, 0x20
    rbx = t141;

    // 0x181009029: shr rbx, cl
    rbx = t142;

    // 0x181009037: xor rbx, rdi
    rbx = t143;

    // 0x18100903a: imul rbx, rsi
    rbx = t144;

    // 0x181009048: mov rdi, r12
    rdi = v14105;

    // 0x18100904b: mov r14, r12
    r14 = v14105;

    // 0x18100904e: xor rdi, rsi
    rdi = t145;

    // 0x181009051: imul rdi, rsi
    rdi = t146;

    // 0x181009055: mov rcx, rdi
    rcx = v14194;

    // 0x181009058: shr rcx, 0x3c
    rcx = t147;

    // 0x18100905c: mov r9, rdi
    r9 = v14194;

    // 0x18100905f: shr r9, 0x20
    r9 = t148;

    // 0x181009063: shr r9, cl
    r9 = t149;

    // 0x181009066: xor r9, rdi
    r9 = t150;

    // 0x181009069: imul r9, rsi
    r9 = t151;

    // 0x18100906d: xor r9, rbx
    r9 = t152;

    // 0x18100907a: mov rdi, r12
    rdi = v14105;

    // 0x18100907d: xor rdi, rsi
    rdi = t153;

    // 0x181009080: imul rdi, rsi
    rdi = t154;

    // 0x181009084: mov rcx, rdi
    rcx = v14252;

    // 0x181009087: shr rcx, 0x3c
    rcx = t155;

    // 0x18100908b: mov r11, rdi
    r11 = v14252;

    // 0x18100908e: shr r11, 0x20
    r11 = t156;

    // 0x181009092: shr r11, cl
    r11 = t157;

    // 0x18100909f: xor rcx, r9
    rcx = t158;

    // 0x1810090a2: xor r11, rdi
    r11 = t159;

    // 0x1810090a5: imul r11, rsi
    r11 = t160;

    // 0x1810090a9: xor r11, rbx
    r11 = t161;

    // 0x1810090b6: xor rdi, r11
    rdi = t162;

    // 0x1810090b9: or rdi, rcx
    rdi = t163;

    // 0x1810090c6: mov r9, r12
    r9 = v14105;

    // 0x1810090c9: xor r9, rsi
    r9 = t164;

    // 0x1810090cc: imul r9, rsi
    r9 = t165;

    // 0x1810090d0: mov rcx, r9
    rcx = v14335;

    // 0x1810090d3: shr rcx, 0x3c
    rcx = t166;

    // 0x1810090d7: mov r11, r9
    r11 = v14335;

    // 0x1810090da: shr r11, 0x20
    r11 = t167;

    // 0x1810090de: shr r11, cl
    r11 = t168;

    // 0x1810090e1: xor r11, r9
    r11 = t169;

    // 0x1810090e4: imul r11, rsi
    r11 = t170;

    // 0x1810090e8: xor r11, rbx
    r11 = t171;

    // 0x1810090f5: xor rcx, r11
    rcx = t172;

    // 0x1810090fc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10943;

    // 0x181009103: mov r15, qword ptr [rbp - 0x58]
    r15 = v10985;

    // 0x181009118: sub rsi, rax
    rsi = v14419;

    // 0x181009122: or rcx, rdi
    rcx = t173;

    // 0x181009125: sete r12b
    r12 = t174;

    // 0x181009133: mov r11, r14
    r11 = v14185;

    // 0x181009136: xor r11, r9
    r11 = t175;

    // 0x181009139: imul r11, r9
    r11 = t176;

    // 0x18100913d: mov rcx, r11
    rcx = v14460;

    // 0x181009140: shr rcx, 0x3c
    rcx = t177;

    // 0x181009144: mov rdi, r11
    rdi = v14460;

    // 0x181009147: shr rdi, 0x20
    rdi = t178;

    // 0x18100914b: shr rdi, cl
    rdi = t179;

    // 0x181009160: xor rdi, r11
    rdi = t180;

    // 0x181009163: imul rdi, r9
    rdi = t181;

    // 0x181009167: xor rdi, rbx
    rdi = t182;

    // 0x18100916a: add rsi, rax
    rsi = v14391;

    // 0x18100916d: sub rdi, rsi
    rdi = v14540;

    // 0x18100917a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12138;

    // 0x181009181: mov r9, r11
    r9 = v14565;

    // 0x181009184: xor r9, r8
    r9 = t183;

    // 0x181009187: imul r9, r8
    r9 = t184;

    // 0x18100918b: mov rcx, r9
    rcx = v14576;

    // 0x18100918e: shr rcx, 0x3c
    rcx = t185;

    // 0x181009192: mov rax, r9
    rax = v14576;

    // 0x181009195: shr rax, 0x20
    rax = t186;

    // 0x181009199: shr rax, cl
    rax = t187;

    // 0x1810091a6: add rdx, rdi
    rdx = t188;

    // 0x1810091a9: xor rax, r9
    rax = t189;

    // 0x1810091ac: imul rax, r8
    rax = t190;

    // 0x1810091ba: mov r8, r11
    r8 = v14565;

    // 0x1810091bd: xor r8, rdi
    r8 = t191;

    // 0x1810091c0: imul r8, rdi
    r8 = t192;

    // 0x1810091c4: mov rcx, r8
    rcx = v14637;

    // 0x1810091c7: shr rcx, 0x3c
    rcx = t193;

    // 0x1810091cb: mov r9, r8
    r9 = v14637;

    // 0x1810091ce: shr r9, 0x20
    r9 = t194;

    // 0x1810091d2: shr r9, cl
    r9 = t195;

    // 0x1810091d5: xor r9, r8
    r9 = t196;

    // 0x1810091d8: imul r9, rdi
    r9 = t197;

    // 0x1810091dc: xor r9, rax
    r9 = t198;

    // 0x1810091e9: xor rdi, r9
    rdi = t199;

    // 0x1810091f6: mov rbx, r11
    rbx = v14565;

    // 0x1810091f9: xor rbx, r9
    rbx = t200;

    // 0x1810091fc: imul rbx, r9
    rbx = t201;

    // 0x181009200: mov rcx, rbx
    rcx = v14704;

    // 0x181009203: shr rcx, 0x3c
    rcx = t202;

    // 0x181009207: mov r8, rbx
    r8 = v14704;

    // 0x18100920a: shr r8, 0x20
    r8 = t203;

    // 0x18100920e: shr r8, cl
    r8 = t204;

    // 0x181009211: xor r8, rbx
    r8 = t205;

    // 0x181009214: imul r8, r9
    r8 = t206;

    // 0x181009218: xor r8, rax
    r8 = t207;

    // 0x181009225: mov rbx, r11
    rbx = v14565;

    // 0x181009228: xor rbx, r9
    rbx = t208;

    // 0x18100922b: imul rbx, r9
    rbx = t209;

    // 0x18100922f: mov rcx, rbx
    rcx = v14762;

    // 0x181009232: shr rcx, 0x3c
    rcx = t210;

    // 0x181009236: mov r14, rbx
    r14 = v14762;

    // 0x181009239: shr r14, 0x20
    r14 = t211;

    // 0x18100923d: shr r14, cl
    r14 = t212;

    // 0x18100924a: xor rcx, r8
    rcx = t213;

    // 0x18100924d: or rcx, rdi
    rcx = t214;

    // 0x181009250: xor r14, rbx
    r14 = t215;

    // 0x181009253: imul r14, r9
    r14 = t216;

    // 0x181009257: xor r14, rax
    r14 = t217;

    // 0x181009264: xor rax, r14
    rax = t218;

    // 0x181009275: or rax, rcx
    rax = t219;

    // 0x181009278: setne r8b
    r8 = t220;

    // 0x181009286: mov r12, qword ptr [rbp - 0xb8]
    r12 = v11260;

    // 0x18100928d: mov rdi, r12
    rdi = v14874;

    // 0x181009290: xor rdi, rax
    rdi = v14872;

    // 0x181009297: mov rcx, rdi
    rcx = v14885;

    // 0x18100929e: mov r9, rdi
    r9 = v14885;

    // 0x1810092a8: add rdx, rsi
    rdx = v14547;

    // 0x1810092b6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12556;

    // 0x1810092cb: sub rax, rdx
    rax = v14960;

    // 0x1810092ce: mov rsi, rax
    rsi = v14962;

    // 0x1810092d5: sub r9, rdx
    r9 = v14933;

    // 0x1810092d8: sub r9, rsi
    r9 = v14976;

    // 0x1810092e5: mov r14, qword ptr [rbp - 0xe0]
    r14 = v11633;

    // 0x1810092ec: xor r14, rbx
    r14 = v14992;

    // 0x1810092f3: mov rcx, r14
    rcx = v15003;

    // 0x1810092fa: mov r13, r14
    r13 = v15003;

    // 0x181009333: mov r8, rdi
    r8 = v15080;

    // 0x181009336: sub rax, rsi
    rax = v14962;

    // 0x181009339: sub rax, rcx
    rax = v15093;

    // 0x181009344: mov r9, r13
    r9 = v15053;

    // 0x181009347: sub r9, rdx
    r9 = v15113;

    // 0x18100934a: sub r9, rsi
    r9 = v15115;

    // 0x18100934d: sub r9, rcx
    r9 = v15123;

    // 0x181009350: sub r9, rax
    r9 = v15131;

    // 0x181009360: add rdx, qword ptr [rbp - 0xd0]
    rdx = v12084;

    // 0x181009367: add rdx, rsi
    rdx = v15157;

    // 0x18100936a: add rdx, rcx
    rdx = v15165;

    // 0x18100936d: add rdx, rax
    rdx = v15173;

    // 0x181009378: add rdx, rbx
    rdx = v15181;

    // 0x181009385: mov r14, r12
    r14 = v14874;

    // 0x181009388: mov rsi, r12
    rsi = v14874;

    // 0x18100938b: xor rsi, rax
    rsi = v15201;

    // 0x181009392: mov rcx, rsi
    rcx = v15214;

    // 0x181009399: mov r9, rsi
    r9 = v15214;

    // 0x1810093b0: xor r14, rbx
    r14 = v15250;

    // 0x1810093b7: mov rcx, r14
    rcx = v15259;

    // 0x1810093be: mov r11, r14
    r11 = v15259;

    // 0x1810093e3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v12110;

    // 0x1810093ea: sub rsi, rax
    rsi = t221;

    // 0x1810093f7: add rcx, rsi
    rcx = t222;

    // 0x181009407: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12017;

    // 0x18100940e: imul rcx, rsi
    rcx = v15331;

    // 0x181009412: add rbx, rcx
    rbx = t223;

    // 0x18100942c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v10577;

    // 0x18100943a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13464;

    // 0x181009441: rol ecx, 0x1d
    rcx = t224;

    // 0x18100944e: imul rax, rcx
    rax = t225;

    // 0x181009452: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12125;

    // 0x181009459: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12388;

    // 0x181009460: add rdi, rcx
    rdi = t226;

    // 0x181009466: add rax, rcx
    rax = t227;

    // 0x181009469: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14152;

    // 0x181009471: sub r10, rcx
    r10 = v15441;

    // 0x181009479: sub rax, rcx
    rax = v15449;

    // 0x18100947c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v12511;

    // 0x181009483: sub rbx, rcx
    rbx = v15483;

    // 0x18100948a: sub rax, r10
    rax = v15475;

    // 0x18100948d: sub rbx, r10
    rbx = v15485;

    // 0x181009490: mov r10, rbx
    r10 = v15503;

    // 0x1810094a2: sub rdi, rdx
    rdi = v15433;

    // 0x1810094a5: add rcx, rdx
    rcx = v15515;

    // 0x1810094a8: mov rdx, rdi
    rdx = v15519;

    // 0x1810094ab: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14834;

    // 0x1810094b3: sub rax, rdx
    rax = v15495;

    // 0x1810094b6: sub r10, rdx
    r10 = v15511;

    // 0x1810094b9: sub rdi, rdx
    rdi = v15519;

    // 0x1810094bc: add rcx, rdx
    rcx = v15527;

    // 0x1810094bf: mov r15, qword ptr [rbp - 0x60]
    r15 = v14942;

    // 0x1810094c7: sub r10, rax
    r10 = v15551;

    // 0x1810094ca: mov rdx, rdi
    rdx = v15559;

    // 0x1810094cd: sub rdx, rax
    rdx = v15589;

    // 0x1810094d0: add rcx, rax
    rcx = v15567;

    // 0x1810094d3: mov rax, r10
    rax = v15581;

    // 0x1810094de: sub rdx, rax
    rdx = v15591;

    // 0x1810094e1: add rcx, rax
    rcx = v15599;

    // 0x1810094f1: mov r12, qword ptr [rbp - 0xc0]
    r12 = v11999;

    // 0x1810094fc: add rax, rdx
    rax = v15642;

    // 0x18100951d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12151;

    // 0x181009524: sub rdx, rcx
    rdx = t228;

    // 0x181009531: add rcx, rdx
    rcx = t229;

    // 0x181009534: imul rcx, rsi
    rcx = v15706;

    // 0x18100953e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12051;

    // 0x181009545: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12138;

    // 0x18100954c: sub rdi, rsi
    rdi = t230;

    // 0x181009555: or rdx, r15
    rdx = v15741;

    // 0x181009558: or rdx, rbx
    rdx = v15748;

    // 0x18100955b: imul rdx, rdi
    rdx = v15731;

    // 0x18100955f: add rcx, rax
    rcx = t231;

    // 0x181009562: sub rax, rsi
    rax = t232;

    // 0x181009565: lea r10, [rdx + rsi]
    r10 = t233;

    // 0x181009569: sub rax, rdx
    rax = t234;

    // 0x18100956c: sub rdi, rdx
    rdi = t235;

    // 0x181009573: add r10, rax
    r10 = v15782;

    // 0x181009576: sub rdi, rax
    rdi = v15792;

    // 0x18100957d: add rdi, r10
    rdi = v15804;

    // 0x181009580: mov r12, r14
    r12 = v15392;

    // 0x18100958a: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x181009594: mov r8, qword ptr [rbp - 0x130]
    r8 = v12177;

    // 0x1810095a3: mov r9, qword ptr [rbp - 0x138]
    r9 = v12164;

    // 0x1810095b4: mov rax, qword ptr [rbp - 0x58]
    rax = v10985;

    // 0x1810095b8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11141;

    // 0x1810095ed: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14834;

    // 0x1810095f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14152;

    // 0x181009600: mov rax, rcx
    rax = v15988;

    // 0x181009606: mov r14, qword ptr [rbp - 0x140]
    r14 = v12069;

    // 0x181009619: add r9, rdx
    r9 = v15998;

    // 0x18100961c: add rax, r10
    rax = v15847;

    // 0x181009632: mov r14, qword ptr [rbp - 0x158]
    r14 = v11085;

    // 0x181009639: mov rbx, qword ptr [rbp - 0x78]
    rbx = v11171;

    // 0x181009640: mov r8, qword ptr [rbp - 0x30]
    r8 = v14401;

    // 0x181009644: mov rax, r8
    rax = v16077;

    // 0x181009647: or rax, rdi
    rax = v15965;

    // 0x18100964a: or rax, rsi
    rax = v15961;

    // 0x18100965f: sub rbx, rax
    rbx = v16069;

    // 0x18100967c: add r14, rax
    r14 = v16065;

    // 0x18100967f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11260;

    // 0x181009690: sub rsi, r10
    rsi = v16148;

    // 0x181009693: mov rbx, rsi
    rbx = v16160;

    // 0x1810096a3: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v11633;

    // 0x1810096ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v15091;

    // 0x1810096b5: sub rbx, r10
    rbx = v16182;

    // 0x1810096b8: sub rbx, rsi
    rbx = v16196;

    // 0x1810096c6: add rax, qword ptr [rbp - 0xc8]
    rax = v11105;

    // 0x1810096cd: add rax, r10
    rax = v16156;

    // 0x1810096d0: add rax, rsi
    rax = v16192;

    // 0x1810096d3: add rax, rbx
    rax = v16220;

    // 0x1810096de: pshufd xmm1, xmm0, 0xee
    zmm1 = 0xff000000ff000000ff000000ff;

    // 0x1810096e8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v12203;

    // 0x1810096f7: mov rbx, qword ptr [rbp - 0x150]
    rbx = v12190;

    // 0x181009705: mov rax, rcx
    rax = v15988;

    // 0x18100970b: add rbx, rdx
    rbx = v16300;

    // 0x18100970e: add rax, rsi
    rax = v16269;

    // 0x181009711: adc rbx, r10
    rbx = v16281;

    // 0x18100973c: add rcx, rax
    rcx = v16356;

    // 0x18100973f: add rax, r13
    rax = v15053;

    // 0x181009742: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11986;

    // 0x18100974d: sub rax, rcx
    rax = v16366;

    // 0x18100976b: add rax, qword ptr [rbp - 0xd0]
    rax = v12084;

    // 0x181009772: add rax, rcx
    rax = v16404;

    // 0x181009782: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v11968;

    // 0x18100978d: add rcx, rdx
    rcx = v16422;

    // 0x1810097be: add rcx, rdx
    rcx = v16467;

    // 0x1810097c5: sub rdx, rcx
    rdx = v16463;

    // 0x1810097d2: add rsi, rdx
    rsi = v16489;

    // 0x1810097da: sub rdx, rsi
    rdx = v16481;

    // 0x1810097e7: lea rdi, [rdx + r11]
    rdi = v16511;

    // 0x1810097ef: sub rdx, rdi
    rdx = v16503;

    // 0x1810097fc: add r8, rdx
    r8 = v16527;

    // 0x181009803: sub rdx, r8
    rdx = v16519;

    // 0x181009806: add r11, rdx
    r11 = v16511;

    // 0x18100980d: sub rdx, r11
    rdx = v16541;

    // 0x18100981a: add r10, rdx
    r10 = v16569;

    // 0x181009821: add rax, qword ptr [rbp - 0x38]
    rax = v12123;

    // 0x181009825: add rax, rcx
    rax = v16583;

    // 0x181009828: add rax, rsi
    rax = v16591;

    // 0x18100982b: add rax, rdi
    rax = v16599;

    // 0x18100982e: add rax, r8
    rax = v16607;

    // 0x181009831: add rax, r11
    rax = v16615;

    // 0x181009834: add rax, r10
    rax = v16623;

    // 0x18100984f: pop rbp
    rbp = v10916;

    // 0x180903201: mov rbp, rsp
    rbp = v16670;

    // 0x180903204: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x18090320b: mov r9, qword ptr [r12 + 0x78]
    r9 = v15656;

    // 0x180903210: mov r8, qword ptr [r12 + 0x170]
    r8 = v16248;

    // 0x18090323b: mov r15, qword ptr [r12 + 0x198]
    r15 = v16436;

    // 0x1809032a5: add rsi, rdi
    rsi = v16794;

    // 0x1809032bc: add rax, rcx
    rax = v16704;

    // 0x1809032c2: add rax, rdi
    rax = v16840;

    // 0x1809032d3: mov r11, r8
    r11 = v16694;

    // 0x1809032e7: mov rdi, rcx
    rdi = v16858;

    // 0x1809032ea: mov r9, rcx
    r9 = v16858;

    // 0x1809032ed: xor rdi, rsi
    rdi = v16875;

    // 0x1809032f4: mov rcx, rdi
    rcx = v16888;

    // 0x1809032fb: mov rdx, rdi
    rdx = v16888;

    // 0x18090330f: mov r8, r9
    r8 = v16879;

    // 0x180903312: xor r8, rbx
    r8 = v16917;

    // 0x180903319: mov rcx, r8
    rcx = v16928;

    // 0x180903320: mov r14, r8
    r14 = v16928;

    // 0x18090333e: mov r8, r9
    r8 = v16879;

    // 0x180903345: xor r8, rdi
    r8 = v16975;

    // 0x18090334c: mov rcx, r8
    rcx = v16997;

    // 0x180903353: mov rsi, r8
    rsi = v16997;

    // 0x18090336a: xor r9, r8
    r9 = v17033;

    // 0x180903371: mov rcx, r9
    rcx = v17042;

    // 0x180903378: mov r10, r9
    r10 = v17042;

    // 0x180903409: xor rdx, qword ptr [r12 + 0x120]
    rdx = t236;

    // 0x180903426: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180903432: mov rcx, qword ptr [r12]
    rcx = v15373;

    // 0x18090343d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180903461: mov rcx, qword ptr [r12 + 0x38]
    rcx = v15355;

    // 0x18090346d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v15824;

    // 0x18090347c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v15766;

    // 0x18090348b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v10100;

    // 0x18090349a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809034a9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v10404;

    // 0x1809034b8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809034c7: mov rcx, qword ptr [r12 + 0x148]
    rcx = v16035;

    // 0x1809034d6: mov rdi, qword ptr [r12 + 0x140]
    rdi = v16027;

    // 0x1809034e5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809034f4: mov rcx, qword ptr [r12 + 0x188]
    rcx = v16320;

    // 0x180903500: mov r13, qword ptr [r12 + 0x180]
    r13 = v16312;

    // 0x180903543: add rcx, rdx
    rcx = v17490;

    // 0x180903556: mov rcx, rdx
    rcx = v17533;

    // 0x180903584: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1809035bf: mov r10, r8
    r10 = v17655;

    // 0x180903608: mov r14, r9
    r14 = v17779;

    // 0x18090366d: mov rsi, r14
    rsi = v17981;

    // 0x180903685: mov r8, rdx
    r8 = v18014;

    // 0x180903688: mov r14, qword ptr [rbp - 0x58]
    r14 = v16719;

    // 0x1809036a4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17655;

    // 0x180903730: mov r9, rdx
    r9 = v18288;

    // 0x180903733: xor r9, rdi
    r9 = v18295;

    // 0x18090373a: mov rcx, r9
    rcx = v18306;

    // 0x180903741: mov r8, r9
    r8 = v18306;

    // 0x180903748: shr r8, cl
    r8 = v18321;

    // 0x18090375f: mov r9, rdx
    r9 = v18288;

    // 0x180903762: xor r9, rdi
    r9 = v18353;

    // 0x180903769: mov rcx, r9
    rcx = v18364;

    // 0x180903770: mov rsi, r9
    rsi = v18364;

    // 0x180903777: shr rsi, cl
    rsi = v18379;

    // 0x18090379b: mov r9, rdx
    r9 = v18288;

    // 0x18090379e: xor r9, r8
    r9 = v18420;

    // 0x1809037a5: mov rcx, r9
    rcx = v18431;

    // 0x1809037ac: mov r10, r9
    r10 = v18431;

    // 0x1809037d7: xor rdx, r9
    rdx = v18487;

    // 0x1809037de: mov rcx, rdx
    rcx = v18496;

    // 0x1809037e5: mov r10, rdx
    r10 = v18496;

    // 0x18090383a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v17981;

    // 0x18090384c: mov r10, r13
    r10 = v17473;

    // 0x180903853: mov r9, r15
    r9 = v17572;

    // 0x18090385a: mov rdi, r15
    rdi = v17572;

    // 0x180903892: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17655;

    // 0x180903896: mov rcx, rdx
    rcx = v18804;

    // 0x180903914: mov rax, qword ptr [rbp - 0x30]
    rax = v17655;

    // 0x18090391e: mov rax, qword ptr [rbp - 0x10]
    rax = v17572;

    // 0x180903929: mov rax, qword ptr [rbp - 0x18]
    rax = v17473;

    // 0x18090399c: mov r12, qword ptr [rbp - 0x18]
    r12 = v17473;

    // 0x1809039a0: mov rsi, r12
    rsi = v19226;

    // 0x1809039a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17655;

    // 0x1809039b6: mov r11, qword ptr [rbp - 0x10]
    r11 = v17572;

    // 0x1809039ba: mov rcx, r11
    rcx = v19257;

    // 0x180903a13: mov rdx, r12
    rdx = v19226;

    // 0x180903a2a: mov r13, rdx
    r13 = v19422;

    // 0x180903a48: mov rsi, rdi
    rsi = v19472;

    // 0x180903a4b: xor rsi, rdx
    rsi = v19479;

    // 0x180903a52: mov rcx, rsi
    rcx = v19490;

    // 0x180903a59: mov r12, rsi
    r12 = v19490;

    // 0x180903a6d: mov r10, rdi
    r10 = v19472;

    // 0x180903a70: xor r10, r8
    r10 = v19519;

    // 0x180903a77: mov rcx, r10
    rcx = v19530;

    // 0x180903a7e: mov r11, r10
    r11 = v19530;

    // 0x180903ab0: mov r8, rdi
    r8 = v19472;

    // 0x180903ab3: xor r8, rsi
    r8 = v19597;

    // 0x180903aba: mov rcx, r8
    rcx = v19608;

    // 0x180903ac1: mov r10, r8
    r10 = v19608;

    // 0x180903aef: xor rdi, rdx
    rdi = v19671;

    // 0x180903af6: mov rcx, rdi
    rcx = v19680;

    // 0x180903afd: mov r8, rdi
    r8 = v19680;

    // 0x180903b40: mov r11, qword ptr [rbp - 0x58]
    r11 = v16719;

    // 0x180903bc8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18637;

    // 0x180903bfe: mov rsi, rdi
    rsi = v20086;

    // 0x180903c01: xor rsi, rdx
    rsi = v20093;

    // 0x180903c08: mov rcx, rsi
    rcx = v20104;

    // 0x180903c0f: mov rax, rsi
    rax = v20104;

    // 0x180903c26: mov r9, rdi
    r9 = v20086;

    // 0x180903c29: xor r9, r8
    r9 = v20140;

    // 0x180903c30: mov rcx, r9
    rcx = v20151;

    // 0x180903c37: mov rsi, r9
    rsi = v20151;

    // 0x180903c59: mov r8, rdi
    r8 = v20086;

    // 0x180903c5c: xor r8, rdx
    r8 = v20202;

    // 0x180903c63: mov rcx, r8
    rcx = v20213;

    // 0x180903c6a: mov r10, r8
    r10 = v20213;

    // 0x180903ca5: xor rdi, rdx
    rdi = v20285;

    // 0x180903cac: mov rcx, rdi
    rcx = v20294;

    // 0x180903cb3: mov rsi, rdi
    rsi = v20294;

    // 0x180903d46: mov rdi, qword ptr [rbp - 0x18]
    rdi = v17473;

    // 0x180903d4a: mov rax, rdi
    rax = v20564;

    // 0x180903d51: mov r14, qword ptr [rbp - 0x10]
    r14 = v17572;

    // 0x180903d55: mov rcx, r14
    rcx = v20575;

    // 0x180903d63: mov rax, rdi
    rax = v20564;

    // 0x180903d6a: mov rcx, r14
    rcx = v20575;

    // 0x180903d82: mov r13, rdi
    r13 = v20642;

    // 0x180903d94: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17655;

    // 0x180903d98: mov rsi, rdi
    rsi = v20667;

    // 0x180903dc2: mov rsi, rdi
    rsi = v20667;

    // 0x180903dc5: mov r15, rdi
    r15 = v20667;

    // 0x180903e2f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v19404;

    // 0x180903e3c: mov r11, rcx
    r11 = v20900;

    // 0x180903e52: mov r9, rdi
    r9 = v20920;

    // 0x180903e55: xor r9, r8
    r9 = v20927;

    // 0x180903e5c: mov rcx, r9
    rcx = v20938;

    // 0x180903e63: mov rsi, r9
    rsi = v20938;

    // 0x180903e83: mov r8, rdi
    r8 = v20920;

    // 0x180903e86: xor r8, rdx
    r8 = v20992;

    // 0x180903e8d: mov rcx, r8
    rcx = v21003;

    // 0x180903e94: mov r9, r8
    r9 = v21003;

    // 0x180903eb2: mov r8, rdi
    r8 = v20920;

    // 0x180903eb5: xor r8, rbx
    r8 = v21050;

    // 0x180903ebc: mov rcx, r8
    rcx = v21061;

    // 0x180903ec3: mov rdx, r8
    rdx = v21061;

    // 0x180903eee: xor rdi, r8
    rdi = v21117;

    // 0x180903ef5: mov rcx, rdi
    rcx = v21126;

    // 0x180903efc: mov r9, rdi
    r9 = v21126;

    // 0x180903f7e: mov rax, r14
    rax = v20575;

    // 0x180903f85: mov r10, qword ptr [rbp - 0x18]
    r10 = v17473;

    // 0x180903f89: mov rcx, r10
    rcx = v21344;

    // 0x180903fa9: mov rdx, r15
    rdx = v20721;

    // 0x180903fd5: mov rdx, r15
    rdx = v20721;

    // 0x180903fe3: mov rdx, r14
    rdx = v20575;

    // 0x180903fe6: mov rcx, r14
    rcx = v20575;

    // 0x180903ff3: mov rsi, r10
    rsi = v21344;

    // 0x180903ff6: mov r14, r10
    r14 = v21344;

    // 0x180904037: mov r8, r14
    r8 = v21496;

    // 0x18090403e: mov r12, r15
    r12 = v20721;

    // 0x180904049: mov r14, rcx
    r14 = v21476;

    // 0x1809040af: mov r8, r15
    r8 = v20721;

    // 0x1809040ba: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17460;

    // 0x1809040c3: mov r15, qword ptr [rbp - 0x18]
    r15 = v17473;

    // 0x1809040c7: mov rdi, r15
    rdi = v21844;

    // 0x1809040e5: mov rsi, r8
    rsi = v21815;

    // 0x1809040e8: mov r13, r8
    r13 = v21815;

    // 0x1809040f6: mov rcx, qword ptr [rbp - 0x150]
    rcx = v21348;

    // 0x18090416a: mov r11, r10
    r11 = v22063;

    // 0x18090416d: xor r11, rax
    r11 = v22070;

    // 0x180904174: mov rcx, r11
    rcx = v22081;

    // 0x18090417b: mov r12, r11
    r12 = v22081;

    // 0x18090418f: mov r8, r10
    r8 = v22063;

    // 0x180904192: xor r8, rax
    r8 = v22110;

    // 0x180904199: mov rcx, r8
    rcx = v22121;

    // 0x1809041a0: mov rdx, r8
    rdx = v22121;

    // 0x1809041b4: mov rdi, r10
    rdi = v22063;

    // 0x1809041b7: xor rdi, rax
    rdi = v22150;

    // 0x1809041be: mov rcx, rdi
    rcx = v22161;

    // 0x1809041c5: mov rsi, rdi
    rsi = v22161;

    // 0x1809041d9: xor r10, r14
    r10 = v22190;

    // 0x1809041e0: mov rcx, r10
    rcx = v22199;

    // 0x1809041e7: mov r9, r10
    r9 = v22199;

    // 0x1809041f1: mov rax, qword ptr [rbp - 0x50]
    rax = v17460;

    // 0x1809041fa: mov rcx, r13
    rcx = v21894;

    // 0x1809041fd: mov r13, qword ptr [rbp - 0x10]
    r13 = v17572;

    // 0x180904214: mov r15, rax
    r15 = v22248;

    // 0x1809042bb: mov r12, r15
    r12 = v22285;

    // 0x1809042cf: mov r15, qword ptr [rbp - 0x18]
    r15 = v17473;

    // 0x1809042d3: mov rax, r15
    rax = v22500;

    // 0x1809042e0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17655;

    // 0x1809042e4: mov rsi, rcx
    rsi = v22520;

    // 0x1809042f2: mov rbx, r13
    rbx = v22239;

    // 0x1809042f5: mov r8, r13
    r8 = v22239;

    // 0x1809043dd: mov r9, qword ptr [rbp - 0x58]
    r9 = v16719;

    // 0x180904434: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v19404;

    // 0x180904461: mov rax, qword ptr [rbp - 0x1e8]
    rax = v21552;

    // 0x180904471: mov rcx, qword ptr [rbp - 0x148]
    rcx = v21755;

    // 0x180904484: mov rdx, rax
    rdx = v23158;

    // 0x1809044bb: mov rdx, rsi
    rdx = v23241;

    // 0x1809044be: xor rdx, rax
    rdx = v23248;

    // 0x1809044c5: mov rcx, rdx
    rcx = v23259;

    // 0x1809044cc: mov rdi, rdx
    rdi = v23259;

    // 0x1809044d3: shr rdi, cl
    rdi = v23274;

    // 0x1809044e0: mov r11, rsi
    r11 = v23241;

    // 0x1809044e3: xor r11, r10
    r11 = v23288;

    // 0x1809044ea: mov rcx, r11
    rcx = v23299;

    // 0x1809044f1: mov r9, r11
    r9 = v23299;

    // 0x180904505: mov r15, rsi
    r15 = v23241;

    // 0x180904508: xor r15, r14
    r15 = v23328;

    // 0x18090450f: mov rcx, r15
    rcx = v23339;

    // 0x180904516: mov r12, r15
    r12 = v23339;

    // 0x180904520: movabs r13, 0x25b34b248b4d19d9
    r13 = 0x25b34b248b4d19d9;

    // 0x18090452a: xor rsi, r13
    rsi = v23368;

    // 0x18090452d: imul rsi, r13
    rsi = 0x86173c52352619f1;

    // 0x180904531: mov rcx, rsi
    rcx = v23377;

    // 0x180904538: mov rax, rsi
    rax = v23377;

    // 0x180904547: shr bl, 6
    rbx = 0x1;

    // 0x180904568: imul r9, r10
    r9 = 0x553d8c6fbb5a84e2;

    // 0x180904583: xor r12, r9
    r12 = 0xffee218348b3dedb;

    // 0x180904593: or rdi, rdx
    rdi = 0xeca77befd3feee6b;

    // 0x1809045ad: mov r15, qword ptr [rbp - 0x30]
    r15 = v17655;

    // 0x1809045b1: mov rax, r15
    rax = v23551;

    // 0x1809045d5: and r11b, 1
    r11 = 0x0;

    // 0x1809045d9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v21316;

    // 0x1809045ee: add cl, al
    rcx = 0x0;

    // 0x1809045f0: sub dl, al
    rdx = 0x0;

    // 0x1809045f2: mov rax, rdx
    rax = v23641;

    // 0x1809045f5: and r8b, 1
    r8 = 0x0;

    // 0x1809045fc: mov r14d, r8d
    r14 = 0x0;

    // 0x1809045ff: add al, cl
    rax = 0x0;

    // 0x180904601: movzx r10d, al
    r10 = 0x0;

    // 0x1803ff746: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff74b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee7f = t244;
    *(uint8_t*)0x7fff001fee7e = t245;
    *(uint8_t*)0x7fff001fee7d = t246;
    *(uint8_t*)0x7fff001fee7c = t247;
    *(uint8_t*)0x7fff001fee7b = t248;
    *(uint8_t*)0x7fff001fee7a = t249;
    *(uint8_t*)0x7fff001fee79 = t250;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001feebf = t258;
    *(uint8_t*)0x7fff001feebe = t259;
    *(uint8_t*)0x7fff001feebd = t260;
    *(uint8_t*)0x7fff001feebc = t261;
    *(uint8_t*)0x7fff001feebb = t262;
    *(uint8_t*)0x7fff001feeba = t263;
    *(uint8_t*)0x7fff001feeb9 = t264;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t265;
    *(uint8_t*)0x7fff001feec6 = t266;
    *(uint8_t*)0x7fff001feec5 = t267;
    *(uint8_t*)0x7fff001feec4 = t268;
    *(uint8_t*)0x7fff001feec3 = t269;
    *(uint8_t*)0x7fff001feec2 = t270;
    *(uint8_t*)0x7fff001feec1 = t271;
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
    *(uint8_t*)0x7fff001feee7 = t272;
    *(uint8_t*)0x7fff001feee6 = t273;
    *(uint8_t*)0x7fff001feee5 = t274;
    *(uint8_t*)0x7fff001feee4 = t275;
    *(uint8_t*)0x7fff001feee3 = t276;
    *(uint8_t*)0x7fff001feee2 = t277;
    *(uint8_t*)0x7fff001feee1 = t278;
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
    *(uint8_t*)0x7fff001feeff = t279;
    *(uint8_t*)0x7fff001feefe = t280;
    *(uint8_t*)0x7fff001feefd = t281;
    *(uint8_t*)0x7fff001feefc = t282;
    *(uint8_t*)0x7fff001feefb = t283;
    *(uint8_t*)0x7fff001feefa = t284;
    *(uint8_t*)0x7fff001feef9 = t285;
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
    *(uint8_t*)0x7fff001fef0f = t286;
    *(uint8_t*)0x7fff001fef0e = t287;
    *(uint8_t*)0x7fff001fef0d = t288;
    *(uint8_t*)0x7fff001fef0c = t289;
    *(uint8_t*)0x7fff001fef0b = t290;
    *(uint8_t*)0x7fff001fef0a = t291;
    *(uint8_t*)0x7fff001fef09 = t292;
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
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef7f = t307;
    *(uint8_t*)0x7fff001fef7e = t308;
    *(uint8_t*)0x7fff001fef7d = t309;
    *(uint8_t*)0x7fff001fef7c = t310;
    *(uint8_t*)0x7fff001fef7b = t311;
    *(uint8_t*)0x7fff001fef7a = t312;
    *(uint8_t*)0x7fff001fef79 = t313;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803ff755: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18088d57e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18088d58f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805d8227: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805d8236: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1805d8245: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t321;
    *(uint8_t*)0x7fff001fed36 = t322;
    *(uint8_t*)0x7fff001fed35 = t323;
    *(uint8_t*)0x7fff001fed34 = t324;
    *(uint8_t*)0x7fff001fed33 = t325;
    *(uint8_t*)0x7fff001fed32 = t326;
    *(uint8_t*)0x7fff001fed31 = t327;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1805d8266: cmp r14, rax
    *(bytes<0>*)<sym> = 0x16ddfac027f003b7;

    // 0x1805d8277: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2938e51ae96064fb;

    // 0x1805d828a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x16ddfac027f003b8;

    // 0x1805d829d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2938e51ae96064fc;

    // 0x1805d82a6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x1805d82ea: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t328;
    *(uint8_t*)0x7fff001fed6e = t329;
    *(uint8_t*)0x7fff001fed6d = t330;
    *(uint8_t*)0x7fff001fed6c = t331;
    *(uint8_t*)0x7fff001fed6b = t332;
    *(uint8_t*)0x7fff001fed6a = t333;
    *(uint8_t*)0x7fff001fed69 = t334;
    *(uint64_t*)0x7fff001fed68 = v2974;

    // 0x1805d82fd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t335;
    *(uint8_t*)0x7fff001fecfe = t336;
    *(uint8_t*)0x7fff001fecfd = t337;
    *(uint8_t*)0x7fff001fecfc = t338;
    *(uint8_t*)0x7fff001fecfb = t339;
    *(uint8_t*)0x7fff001fecfa = t340;
    *(uint8_t*)0x7fff001fecf9 = t341;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1805d8309: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v3012;

    // 0x1805d8315: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t342;
    *(uint8_t*)0x7fff001fecf6 = t343;
    *(uint8_t*)0x7fff001fecf5 = t344;
    *(uint8_t*)0x7fff001fecf4 = t345;
    *(uint8_t*)0x7fff001fecf3 = t346;
    *(uint8_t*)0x7fff001fecf2 = t347;
    *(uint8_t*)0x7fff001fecf1 = t348;
    *(uint64_t*)0x7fff001fecf0 = v3025;

    // 0x1805d8324: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t349;
    *(uint8_t*)0x7fff001fecee = t350;
    *(uint8_t*)0x7fff001feced = t351;
    *(uint8_t*)0x7fff001fecec = t352;
    *(uint8_t*)0x7fff001feceb = t353;
    *(uint8_t*)0x7fff001fecea = t354;
    *(uint8_t*)0x7fff001fece9 = t355;
    *(uint64_t*)0x7fff001fece8 = v3038;

    // 0x1805d833b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t356;
    *(uint8_t*)0x7fff001fecde = t357;
    *(uint8_t*)0x7fff001fecdd = t358;
    *(uint8_t*)0x7fff001fecdc = t359;
    *(uint8_t*)0x7fff001fecdb = t360;
    *(uint8_t*)0x7fff001fecda = t361;
    *(uint8_t*)0x7fff001fecd9 = t362;
    *(uint64_t*)0x7fff001fecd8 = v3053;

    // 0x1805d8342: mov eax, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t363;

    // 0x1805d834a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t297;
    *(uint8_t*)0x7fff001fee12 = t298;
    *(uint8_t*)0x7fff001fee11 = t299;
    *(uint32_t*)0x7fff001fee10 = v3066;

    // 0x1805d8355: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t364;
    *(uint8_t*)0x7fff001fed46 = t365;
    *(uint8_t*)0x7fff001fed45 = t366;
    *(uint8_t*)0x7fff001fed44 = t367;
    *(uint8_t*)0x7fff001fed43 = t368;
    *(uint8_t*)0x7fff001fed42 = t369;
    *(uint8_t*)0x7fff001fed41 = t370;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x1805d8364: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v3089;

    // 0x1805d8370: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v3102;

    // 0x1805d837f: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v3115;

    // 0x1805d838e: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v3128;

    // 0x1805d83e8: mov dword ptr [rsi + rdx], r13d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1805d83fc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3156;

    // 0x1805d8424: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fed50 = v3145;

    // 0x1805d842e: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3291;

    // 0x1805d8446: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v3321;

    // 0x1805d8457: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3338;

    // 0x1805d846d: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3365;

    // 0x1805d8478: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3384;

    // 0x1805d84b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3435;

    // 0x1805d84d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t392;
    *(uint8_t*)0x7fff001fedee = t393;
    *(uint8_t*)0x7fff001feded = t394;
    *(uint8_t*)0x7fff001fedec = t395;
    *(uint8_t*)0x7fff001fedeb = t396;
    *(uint8_t*)0x7fff001fedea = t397;
    *(uint8_t*)0x7fff001fede9 = t398;
    *(uint64_t*)0x7fff001fede8 = v3473;

    // 0x1805d84f8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v3511;

    // 0x1805d8519: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t406;
    *(uint8_t*)0x7fff001fedce = t407;
    *(uint8_t*)0x7fff001fedcd = t408;
    *(uint8_t*)0x7fff001fedcc = t409;
    *(uint8_t*)0x7fff001fedcb = t410;
    *(uint8_t*)0x7fff001fedca = t411;
    *(uint8_t*)0x7fff001fedc9 = t412;
    *(uint64_t*)0x7fff001fedc8 = v3549;

    // 0x1805d851d: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1805d853a: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1805d8553: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3627;

    // 0x1805d8577: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v3669;

    // 0x1805d8583: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3690;

    // 0x1805d858a: sub eax, esi
    *(bytes<0>*)<sym> = t420;

    // 0x1805d858c: add eax, 0xdbefc2b1
    *(bytes<0>*)<sym> = t421;

    // 0x1805d8595: add eax, esi
    *(bytes<0>*)<sym> = t422;

    // 0x1805d8597: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint32_t*)0x7fff001fed88 = v3732;

    // 0x1805d85c7: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3789;

    // 0x1805d85e8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3819;

    // 0x1805d860c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v3857;

    // 0x1805d8652: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3935;

    // 0x1805d866a: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3289;

    // 0x1805d8693: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4023;

    // 0x1805d8725: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t433;
    *(uint8_t*)0x7fff001fedf6 = t434;
    *(uint8_t*)0x7fff001fedf5 = t435;
    *(uint8_t*)0x7fff001fedf4 = t436;
    *(uint8_t*)0x7fff001fedf3 = t437;
    *(uint8_t*)0x7fff001fedf2 = t438;
    *(uint8_t*)0x7fff001fedf1 = t439;
    *(uint64_t*)0x7fff001fedf0 = v4180;

    // 0x1805d8731: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t440;
    *(uint8_t*)0x7fff001fee16 = t441;
    *(uint8_t*)0x7fff001fee15 = t442;
    *(uint8_t*)0x7fff001fee14 = t443;
    *(uint8_t*)0x7fff001fee13 = t444;
    *(uint8_t*)0x7fff001fee12 = t445;
    *(uint8_t*)0x7fff001fee11 = t446;
    *(uint64_t*)0x7fff001fee10 = v4197;

    // 0x1805d874b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v4238;

    // 0x1805d8753: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v4257;

    // 0x1805d875e: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t461;
    *(uint8_t*)0x7fff001fedce = t462;
    *(uint8_t*)0x7fff001fedcd = t463;
    *(uint8_t*)0x7fff001fedcc = t464;
    *(uint8_t*)0x7fff001fedcb = t465;
    *(uint8_t*)0x7fff001fedca = t466;
    *(uint8_t*)0x7fff001fedc9 = t467;
    *(uint64_t*)0x7fff001fedc8 = v4280;

    // 0x1805d8777: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4319;

    // 0x1805d877b: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4295;

    // 0x1805d8786: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t468;
    *(uint8_t*)0x7fff001fee26 = t469;
    *(uint8_t*)0x7fff001fee25 = t470;
    *(uint8_t*)0x7fff001fee24 = t471;
    *(uint8_t*)0x7fff001fee23 = t472;
    *(uint8_t*)0x7fff001fee22 = t473;
    *(uint8_t*)0x7fff001fee21 = t474;
    *(uint64_t*)0x7fff001fee20 = v4349;

    // 0x1805d878a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0xef;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x1805d87ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4402;

    // 0x1805d8801: movups xmmword ptr [r12 + rax], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x1805d8806: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1805d880a: movups xmmword ptr [rbx + rax], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x1805d880e: movups xmmword ptr [r10 + rax], xmm0
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x1805d884e: mov dword ptr [rdi + rcx], ebx
    *(uint8_t*)0x63 = t423;
    *(uint8_t*)0x62 = t424;
    *(uint8_t*)0x61 = t425;
    *(uint8_t*)0x60 = t475;
    *(uint32_t*)0x60 = v3732;

    // 0x1805d8866: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8873: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4673;

    // 0x1805d887e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4691;

    // 0x1805d8895: mov eax, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1805d8898: and eax, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1805d889a: lea esi, [r9 + 0x10]
    *(bytes<0>*)<sym> = t478;

    // 0x1805d889e: and esi, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1805d88a7: mov ebx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1805d88a9: and ebx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1805d88ab: cmp esi, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1805d88ad: adc edx, 0
    *(bytes<0>*)<sym> = t483;

    // 0x1805d88b9: and eax, edi
    *(bytes<0>*)<sym> = t484;

    // 0x1805d88c5: mov r9d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1805d88c8: and r9d, edi
    *(bytes<0>*)<sym> = t486;

    // 0x1805d88cb: cmp eax, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x1805d88cd: adc edx, 0
    *(bytes<0>*)<sym> = t488;

    // 0x1805d88e8: mov qword ptr [rax + rbx], r10
    *(uint64_t*)0x7fff001fed50 = v4846;

    // 0x1805d8902: and eax, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1805d890b: cmp r9d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1805d8915: mov word ptr [rdi + r13], ax
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint16_t*)0x64 = 0x0;

    // 0x1805d891e: movups xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1805d8927: movups xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x1805d8943: mov dword ptr [r9 + rdi], eax
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint32_t*)0x20 = 0x0;

    // 0x1805d8951: movzx eax, bl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1805d8994: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1805d89b1: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x1805d89bc: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5121;

    // 0x1805d89db: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1805d8a13: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5227;

    // 0x1805d8a1e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5310;

    // 0x1805d8a40: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8a47: test edi, edi
    *(bytes<0>*)<sym> = 0x216209;

    // 0x1805d8a68: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1805d8a82: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8a8c: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8aa2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x1740e3;

    // 0x1805d8ab8: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8adf: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5663;

    // 0x1805d8ae8: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5682;

    // 0x1805d8af7: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xffe16209;

    // 0x1805d8b03: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x28bf1c;

    // 0x1805d8b10: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b22: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5778;

    // 0x1805d8b34: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xffd740e4;

    // 0x1805d8b42: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d8b5e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5902;

    // 0x1805d8c95: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6301;

    // 0x1805d8d19: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v6453;

    // 0x1805d8dda: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t493;
    *(uint8_t*)0x7fff001fed1e = t494;
    *(uint8_t*)0x7fff001fed1d = t495;
    *(uint8_t*)0x7fff001fed1c = t496;
    *(uint8_t*)0x7fff001fed1b = t497;
    *(uint8_t*)0x7fff001fed1a = t498;
    *(uint8_t*)0x7fff001fed19 = t499;
    *(uint64_t*)0x7fff001fed18 = v6666;

    // 0x1805d8dfc: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6699;

    // 0x1805d8e55: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x1ee20fb1c24de1a9;

    // 0x1805d8e6c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6825;

    // 0x1805d8e9f: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v6896;

    // 0x1805d8ec6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x1805d8eee: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6998;

    // 0x1805d8f08: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6817;

    // 0x1805d8f10: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x16209;

    // 0x1805d8f27: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0xe81c7;

    // 0x1805d8f49: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1e6ed;

    // 0x1805d8f98: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x1e9df7;

    // 0x1805d8faf: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x117e38;

    // 0x1805d8fb7: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0xe81c8;

    // 0x1805d8fd7: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1e1912;

    // 0x1805d8fe3: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1e6ee;

    // 0x1805d9003: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0xffe003ff;

    // 0x1805d9012: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1805d9026: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x1805d90d6: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v7639;

    // 0x1805d916f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7957;

    // 0x1805d928f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8273;

    // 0x1805d930b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d934d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d9397: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d93d5: mov word ptr [rsi + rcx], ax
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint16_t*)0x24 = 0x0;

    // 0x1805d9437: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8755;

    // 0x1805d946b: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d9473: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xffe16201;

    // 0x1805d9497: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffce4;

    // 0x1805d94b1: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d94f5: cmp dword ptr [rbp - 0x68], r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d94fe: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1805d9523: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d953d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d95ec: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v8753;

    // 0x1805d95fe: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v8763;

    // 0x1805d9602: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t500;
    *(uint8_t*)0x7fff001fee7e = t501;
    *(uint8_t*)0x7fff001fee7d = t502;
    *(uint8_t*)0x7fff001fee7c = t503;
    *(uint8_t*)0x7fff001fee7b = t504;
    *(uint8_t*)0x7fff001fee7a = t505;
    *(uint8_t*)0x7fff001fee79 = t506;
    *(uint64_t*)0x7fff001fee78 = v9454;

    // 0x1805d968d: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t507;
    *(uint8_t*)0x7fff001feebe = t508;
    *(uint8_t*)0x7fff001feebd = t509;
    *(uint8_t*)0x7fff001feebc = t510;
    *(uint8_t*)0x7fff001feebb = t511;
    *(uint8_t*)0x7fff001feeba = t512;
    *(uint8_t*)0x7fff001feeb9 = t513;
    *(uint64_t*)0x7fff001feeb8 = v9654;

    // 0x1805d96a7: cmp r10d, 0x27
    *(bytes<0>*)<sym> = 0x1e9df7;

    // 0x1805d96c2: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x28bf1c;

    // 0x1805d97b1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t514;
    *(uint8_t*)0x7fff001feec6 = t515;
    *(uint8_t*)0x7fff001feec5 = t516;
    *(uint8_t*)0x7fff001feec4 = t517;
    *(uint8_t*)0x7fff001feec3 = t518;
    *(uint8_t*)0x7fff001feec2 = t519;
    *(uint8_t*)0x7fff001feec1 = t520;
    *(uint64_t*)0x7fff001feec0 = v10038;

    // 0x1805d9802: mov qword ptr [rdi + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t521;
    *(uint8_t*)0x7fff001feefe = t522;
    *(uint8_t*)0x7fff001feefd = t523;
    *(uint8_t*)0x7fff001feefc = t524;
    *(uint8_t*)0x7fff001feefb = t525;
    *(uint8_t*)0x7fff001feefa = t526;
    *(uint8_t*)0x7fff001feef9 = t527;
    *(uint64_t*)0x7fff001feef8 = v10100;

    // 0x1805d98dc: mov qword ptr [rsi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t528;
    *(uint8_t*)0x7fff001fef0e = t529;
    *(uint8_t*)0x7fff001fef0d = t530;
    *(uint8_t*)0x7fff001fef0c = t531;
    *(uint8_t*)0x7fff001fef0b = t532;
    *(uint8_t*)0x7fff001fef0a = t533;
    *(uint8_t*)0x7fff001fef09 = t534;
    *(uint64_t*)0x7fff001fef08 = v10404;

    // 0x1805d98fd: mov qword ptr [rsi + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v10455;

    // 0x1805d996a: mov qword ptr [rsi + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v10569;

    // 0x1805d9971: mov qword ptr [rsi + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v10561;

    // 0x1805d99e3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10707;

    // 0x1810085d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t535;
    *(uint8_t*)0x7fff001fee36 = t536;
    *(uint8_t*)0x7fff001fee35 = t537;
    *(uint8_t*)0x7fff001fee34 = t538;
    *(uint8_t*)0x7fff001fee33 = t539;
    *(uint8_t*)0x7fff001fee32 = t540;
    *(uint8_t*)0x7fff001fee31 = t541;
    *(uint64_t*)0x7fff001fee30 = v10916;

    // 0x1810085fc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdbb980e9ff8e8991;

    // 0x18100860f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdbb980e9ff8e8992;

    // 0x181008618: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10985;

    // 0x181008624: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11000;

    // 0x181008632: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11015;

    // 0x18100865a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x36;
    *(uint8_t*)0x7fff001fee0e = 0x94;
    *(uint8_t*)0x7fff001fee0d = 0xfd;
    *(uint8_t*)0x7fff001fee0b = 0x71;
    *(uint8_t*)0x7fff001fee0a = 0x85;
    *(uint8_t*)0x7fff001fee09 = 0x36;
    *(uint64_t*)0x7fff001fee08 = v10943;

    // 0x181008661: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v11085;

    // 0x181008675: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11105;

    // 0x181008688: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x869ff8b348b90062;

    // 0x18100868e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11141;

    // 0x18100869e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc0becfa2ac442263;

    // 0x1810086ac: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11173;

    // 0x1810086be: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11171;

    // 0x181008729: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11260;

    // 0x18100877f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11252;

    // 0x18100879a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65778921ea428db5;

    // 0x1810087a0: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1810087a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11487;

    // 0x1810087b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9dce172fa92cbb9;

    // 0x1810087bf: mov dword ptr [rbp - 0x4c], ebx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1810087d4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x46dc31a8ea21a672;

    // 0x181008868: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b89f5779401cab5;

    // 0x18100887e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11633;

    // 0x1810088a7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11625;

    // 0x1810088b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35a670ae89446206;

    // 0x1810088bf: mov dword ptr [rbp - 0x88], r8d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x181008906: cmp r10, r8
    *(bytes<0>*)<sym> = 0xfadb1f9aa491a22f;

    // 0x18100890c: mov dword ptr [rbp - 0x84], eax
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x181008943: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v11968;

    // 0x18100894e: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v11986;

    // 0x181008958: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v11999;

    // 0x181008962: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v12017;

    // 0x18100898c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t542;
    *(uint8_t*)0x7fff001fed0e = t543;
    *(uint8_t*)0x7fff001fed0d = t544;
    *(uint8_t*)0x7fff001fed0c = t545;
    *(uint8_t*)0x7fff001fed0b = t546;
    *(uint8_t*)0x7fff001fed0a = t547;
    *(uint8_t*)0x7fff001fed09 = t548;
    *(uint64_t*)0x7fff001fed08 = v12051;

    // 0x18100899c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t549;
    *(uint8_t*)0x7fff001fecf6 = t550;
    *(uint8_t*)0x7fff001fecf5 = t551;
    *(uint8_t*)0x7fff001fecf4 = t552;
    *(uint8_t*)0x7fff001fecf3 = t553;
    *(uint8_t*)0x7fff001fecf2 = t554;
    *(uint8_t*)0x7fff001fecf1 = t555;
    *(uint64_t*)0x7fff001fecf0 = v12069;

    // 0x1810089a7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0x61;
    *(uint8_t*)0x7fff001fed65 = 0x1e;
    *(uint8_t*)0x7fff001fed64 = 0x11;
    *(uint8_t*)0x7fff001fed63 = 0xd;
    *(uint8_t*)0x7fff001fed62 = 0xf3;
    *(uint8_t*)0x7fff001fed61 = 0xd0;
    *(uint64_t*)0x7fff001fed60 = v12084;

    // 0x1810089b3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t556;
    *(uint8_t*)0x7fff001fedd6 = t557;
    *(uint8_t*)0x7fff001fedd5 = t558;
    *(uint8_t*)0x7fff001fedd4 = t559;
    *(uint8_t*)0x7fff001fedd3 = t560;
    *(uint8_t*)0x7fff001fedd2 = t561;
    *(uint8_t*)0x7fff001fedd1 = t562;
    *(uint64_t*)0x7fff001fedd0 = v12097;

    // 0x1810089bc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t563;
    *(uint8_t*)0x7fff001fed26 = t564;
    *(uint8_t*)0x7fff001fed25 = t565;
    *(uint8_t*)0x7fff001fed24 = t566;
    *(uint8_t*)0x7fff001fed23 = t567;
    *(uint8_t*)0x7fff001fed22 = t568;
    *(uint8_t*)0x7fff001fed21 = t569;
    *(uint64_t*)0x7fff001fed20 = v12110;

    // 0x1810089cd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t570;
    *(uint8_t*)0x7fff001fed86 = t571;
    *(uint8_t*)0x7fff001fed85 = t572;
    *(uint8_t*)0x7fff001fed84 = t573;
    *(uint8_t*)0x7fff001fed83 = t574;
    *(uint8_t*)0x7fff001fed82 = t575;
    *(uint8_t*)0x7fff001fed81 = t576;
    *(uint64_t*)0x7fff001fed80 = v12125;

    // 0x1810089dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v12138;

    // 0x1810089eb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t584;
    *(uint8_t*)0x7fff001fed16 = t585;
    *(uint8_t*)0x7fff001fed15 = t586;
    *(uint8_t*)0x7fff001fed14 = t587;
    *(uint8_t*)0x7fff001fed13 = t588;
    *(uint8_t*)0x7fff001fed12 = t589;
    *(uint8_t*)0x7fff001fed11 = t590;
    *(uint64_t*)0x7fff001fed10 = v12151;

    // 0x1810089fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12164;

    // 0x181008a09: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12177;

    // 0x181008a18: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v12190;

    // 0x181008a27: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v12203;

    // 0x181008a47: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v12220;

    // 0x181008adb: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v12123;

    // 0x181008aef: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v12388;

    // 0x181008b4a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t591;
    *(uint8_t*)0x7fff001fed2e = t592;
    *(uint8_t*)0x7fff001fed2d = t593;
    *(uint8_t*)0x7fff001fed2c = t594;
    *(uint8_t*)0x7fff001fed2b = t595;
    *(uint8_t*)0x7fff001fed2a = t596;
    *(uint8_t*)0x7fff001fed29 = t597;
    *(uint64_t*)0x7fff001fed28 = v12511;

    // 0x181008b6a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xc0becfa2ac442264;

    // 0x181008b70: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12556;

    // 0x181008b9d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12595;

    // 0x181008bd2: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181008bee: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v10577;

    // 0x181008bfd: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffefbaff;

    // 0x181008c35: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xfffaec45;

    // 0x181008c3d: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x513bb;

    // 0x181008c82: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xfff01522;

    // 0x181008c8c: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0xfeade;

    // 0x181008d48: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0xffefbaff;

    // 0x181008d6f: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xfffaec45;

    // 0x181008d77: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x513bb;

    // 0x181008db1: cmp dword ptr [rbp - 0x14], edi
    *(bytes<0>*)<sym> = 0xfff01522;

    // 0x181008dbe: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0xfeade;

    // 0x181008e09: imul edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t598;

    // 0x181008e10: imul edx, edx, 0x619eb4d9
    *(bytes<0>*)<sym> = t599;

    // 0x181008e16: add eax, edx
    *(bytes<0>*)<sym> = t600;

    // 0x181008e18: add eax, 0xed6195eb
    *(bytes<0>*)<sym> = t601;

    // 0x181008e22: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t602;
    *(uint8_t*)0x7fff001fed46 = t603;
    *(uint8_t*)0x7fff001fed45 = t604;
    *(uint8_t*)0x7fff001fed44 = t605;
    *(uint8_t*)0x7fff001fed43 = t606;
    *(uint8_t*)0x7fff001fed42 = t607;
    *(uint8_t*)0x7fff001fed41 = t608;
    *(uint64_t*)0x7fff001fed40 = v13464;

    // 0x181008e29: shr edx, 3
    *(bytes<0>*)<sym> = t609;

    // 0x181008e32: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t610;

    // 0x181008e35: and edx, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x181008e3a: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0xc0;

    // 0x181008e40: lea esi, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t612;

    // 0x181008e45: sub eax, esi
    *(bytes<0>*)<sym> = t613;

    // 0x181008e54: and ebx, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x181008e5d: and edx, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x181008e5f: and eax, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x181008e67: shl r11d, 0xc
    *(bytes<0>*)<sym> = t617;

    // 0x181008e6e: shr ecx, 0x14
    *(bytes<0>*)<sym> = t618;

    // 0x181008e71: cmp edx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x181008e77: add r11d, edi
    *(bytes<0>*)<sym> = t620;

    // 0x181008e7a: cmp edx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x181008e80: sub r11d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x181008e83: shl r11d, 0x11
    *(bytes<0>*)<sym> = t623;

    // 0x181008e87: or r11d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x181008ff9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88b18246a81dedbb;

    // 0x18100902c: mov dword ptr [r9 + r15], r11d
    *(uint8_t*)0x7fff001fed93 = t625;
    *(uint8_t*)0x7fff001fed92 = t626;
    *(uint8_t*)0x7fff001fed91 = t627;
    *(uint32_t*)0x7fff001fed90 = v13681;

    // 0x181009033: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v14152;

    // 0x18100910a: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v14401;

    // 0x18100915a: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0xff000000ff000000ff000000ff;

    // 0x18100926a: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v14834;

    // 0x1810092bd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14942;

    // 0x181009428: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v15373;

    // 0x181009433: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0x85;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v15373;

    // 0x181009436: mov qword ptr [r14 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v15355;

    // 0x1810094d6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v15091;

    // 0x1810094ff: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x6c;
    *(uint8_t*)0x7fff001feebe = 0xcb;
    *(uint8_t*)0x7fff001feebd = 0x74;
    *(uint8_t*)0x7fff001feebc = 0x5e;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v15656;

    // 0x181009583: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t635;
    *(uint8_t*)0x7fff001feec6 = t636;
    *(uint8_t*)0x7fff001feec5 = t637;
    *(uint8_t*)0x7fff001feec4 = t638;
    *(uint8_t*)0x7fff001feec3 = t639;
    *(uint8_t*)0x7fff001feec2 = t640;
    *(uint8_t*)0x7fff001feec1 = t641;
    *(uint64_t*)0x7fff001feec0 = v15824;

    // 0x1810095ad: mov qword ptr [r14 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t642;
    *(uint8_t*)0x7fff001feee6 = t643;
    *(uint8_t*)0x7fff001feee5 = t644;
    *(uint8_t*)0x7fff001feee4 = t645;
    *(uint8_t*)0x7fff001feee3 = t646;
    *(uint8_t*)0x7fff001feee2 = t647;
    *(uint8_t*)0x7fff001feee1 = t648;
    *(uint64_t*)0x7fff001feee0 = v15766;

    // 0x18100960d: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v16002;

    // 0x181009622: mov qword ptr [r12 + 0x148], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16035;

    // 0x18100962a: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x90;
    *(uint8_t*)0x7fff001fef82 = 0x90;
    *(uint8_t*)0x7fff001fef81 = 0x90;
    *(uint64_t*)0x7fff001fef80 = v16027;

    // 0x1810096d6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16248;

    // 0x181009714: mov qword ptr [r12 + 0x188], rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16320;

    // 0x18100971c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16312;

    // 0x181009790: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x48;
    *(uint8_t*)0x7fff001fefde = 0x48;
    *(uint8_t*)0x7fff001fefdd = 0xd5;
    *(uint8_t*)0x7fff001fefdc = 0xe7;
    *(uint8_t*)0x7fff001fefdb = 0xf8;
    *(uint8_t*)0x7fff001fefda = 0xc9;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v16436;

    // 0x180903200: push rbp
    *(uint8_t*)0x7fff001fee37 = t656;
    *(uint8_t*)0x7fff001fee36 = t657;
    *(uint8_t*)0x7fff001fee35 = t658;
    *(uint8_t*)0x7fff001fee34 = t659;
    *(uint8_t*)0x7fff001fee33 = t660;
    *(uint8_t*)0x7fff001fee32 = t661;
    *(uint8_t*)0x7fff001fee31 = t662;
    *(uint64_t*)0x7fff001fee30 = v16665;

    // 0x180903234: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = 0x6c;
    *(uint8_t*)0x7fff001feb9e = 0xcb;
    *(uint8_t*)0x7fff001feb9d = 0x74;
    *(uint8_t*)0x7fff001feb9c = 0x5e;
    *(uint8_t*)0x7fff001feb9b = 0x80;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v16692;

    // 0x18090325a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe3680dc1f96750bf;

    // 0x18090325d: setb byte ptr [rbp - 0x1b8]
    *(uint8_t*)0x7fff001fec78 = 0x1;

    // 0x180903271: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe3680dc1f96750c0;

    // 0x180903278: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16761;

    // 0x1809032d6: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v16694;

    // 0x180903341: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16879;

    // 0x180903391: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0xdf;
    *(uint8_t*)0x7fff001fecce = 0xe7;
    *(uint8_t*)0x7fff001feccd = 0x5f;
    *(uint8_t*)0x7fff001feccc = 0x24;
    *(uint8_t*)0x7fff001feccb = 0x4d;
    *(uint8_t*)0x7fff001fecca = 0xb9;
    *(uint8_t*)0x7fff001fecc9 = 0x45;
    *(uint64_t*)0x7fff001fecc8 = v17086;

    // 0x1809033ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b6669e8bb791ab7;

    // 0x1809033b0: setne byte ptr [rbp - 0x79]
    *(uint8_t*)0x7fff001fedb7 = 0x1;

    // 0x1809033d6: setne byte ptr [rbp - 0x77]
    *(uint8_t*)0x7fff001fedb9 = 0x1;

    // 0x1809033e4: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17187;

    // 0x1809033f5: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x48;
    *(uint8_t*)0x7fff001fedde = 0x48;
    *(uint8_t*)0x7fff001feddd = 0xd5;
    *(uint8_t*)0x7fff001feddc = 0xe7;
    *(uint8_t*)0x7fff001feddb = 0xf8;
    *(uint8_t*)0x7fff001fedda = 0xc9;
    *(uint8_t*)0x7fff001fedd9 = 0x45;
    *(uint64_t*)0x7fff001fedd8 = v16719;

    // 0x180903411: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t663;
    *(uint8_t*)0x7fff001feace = t664;
    *(uint8_t*)0x7fff001feacd = t665;
    *(uint8_t*)0x7fff001feacc = t666;
    *(uint8_t*)0x7fff001feacb = t667;
    *(uint8_t*)0x7fff001feaca = t668;
    *(uint8_t*)0x7fff001feac9 = t669;
    *(uint64_t*)0x7fff001feac8 = v17235;

    // 0x18090342b: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x7f;
    *(uint8_t*)0x7fff001feab2 = 0xff;
    *(uint8_t*)0x7fff001feab1 = 0xb6;
    *(uint64_t*)0x7fff001feab0 = v17259;

    // 0x180903436: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x7c;
    *(uint8_t*)0x7fff001feb56 = 0x42;
    *(uint8_t*)0x7fff001feb55 = 0x85;
    *(uint8_t*)0x7fff001feb54 = 0x58;
    *(uint8_t*)0x7fff001feb53 = 0xef;
    *(uint8_t*)0x7fff001feb52 = 0xf1;
    *(uint8_t*)0x7fff001feb51 = 0x3a;
    *(uint64_t*)0x7fff001feb50 = v17278;

    // 0x180903442: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t670;
    *(uint8_t*)0x7fff001fec86 = t671;
    *(uint8_t*)0x7fff001fec85 = t672;
    *(uint8_t*)0x7fff001fec84 = t673;
    *(uint8_t*)0x7fff001fec83 = t674;
    *(uint8_t*)0x7fff001fec82 = t675;
    *(uint8_t*)0x7fff001fec81 = t676;
    *(uint64_t*)0x7fff001fec80 = v17291;

    // 0x18090344e: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v17304;

    // 0x18090345a: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v17317;

    // 0x180903466: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t677;
    *(uint8_t*)0x7fff001fead6 = t678;
    *(uint8_t*)0x7fff001fead5 = t679;
    *(uint8_t*)0x7fff001fead4 = t680;
    *(uint8_t*)0x7fff001fead3 = t681;
    *(uint8_t*)0x7fff001fead2 = t682;
    *(uint8_t*)0x7fff001fead1 = t683;
    *(uint64_t*)0x7fff001fead0 = v17330;

    // 0x180903475: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t684;
    *(uint8_t*)0x7fff001feb96 = t685;
    *(uint8_t*)0x7fff001feb95 = t686;
    *(uint8_t*)0x7fff001feb94 = t687;
    *(uint8_t*)0x7fff001feb93 = t688;
    *(uint8_t*)0x7fff001feb92 = t689;
    *(uint8_t*)0x7fff001feb91 = t690;
    *(uint64_t*)0x7fff001feb90 = v17343;

    // 0x180903484: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t691;
    *(uint8_t*)0x7fff001feac6 = t692;
    *(uint8_t*)0x7fff001feac5 = t693;
    *(uint8_t*)0x7fff001feac4 = t694;
    *(uint8_t*)0x7fff001feac3 = t695;
    *(uint8_t*)0x7fff001feac2 = t696;
    *(uint8_t*)0x7fff001feac1 = t697;
    *(uint64_t*)0x7fff001feac0 = v17356;

    // 0x180903493: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t698;
    *(uint8_t*)0x7fff001feb5e = t699;
    *(uint8_t*)0x7fff001feb5d = t700;
    *(uint8_t*)0x7fff001feb5c = t701;
    *(uint8_t*)0x7fff001feb5b = t702;
    *(uint8_t*)0x7fff001feb5a = t703;
    *(uint8_t*)0x7fff001feb59 = t704;
    *(uint64_t*)0x7fff001feb58 = v17369;

    // 0x1809034a2: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xf0;
    *(uint64_t*)0x7fff001fec20 = v17382;

    // 0x1809034b1: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = t705;
    *(uint8_t*)0x7fff001feba6 = t706;
    *(uint8_t*)0x7fff001feba5 = t707;
    *(uint8_t*)0x7fff001feba4 = t708;
    *(uint8_t*)0x7fff001feba3 = t709;
    *(uint8_t*)0x7fff001feba2 = t710;
    *(uint8_t*)0x7fff001feba1 = t711;
    *(uint64_t*)0x7fff001feba0 = v17395;

    // 0x1809034c0: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t712;
    *(uint8_t*)0x7fff001febae = t713;
    *(uint8_t*)0x7fff001febad = t714;
    *(uint8_t*)0x7fff001febac = t715;
    *(uint8_t*)0x7fff001febab = t716;
    *(uint8_t*)0x7fff001febaa = t717;
    *(uint8_t*)0x7fff001feba9 = t718;
    *(uint64_t*)0x7fff001feba8 = v17408;

    // 0x1809034cf: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v17421;

    // 0x1809034de: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x90;
    *(uint8_t*)0x7fff001fec1a = 0x90;
    *(uint8_t*)0x7fff001fec19 = 0x90;
    *(uint64_t*)0x7fff001fec18 = v17434;

    // 0x1809034ed: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = t719;
    *(uint8_t*)0x7fff001feabe = t720;
    *(uint8_t*)0x7fff001feabd = t721;
    *(uint8_t*)0x7fff001feabc = t722;
    *(uint8_t*)0x7fff001feabb = t723;
    *(uint8_t*)0x7fff001feaba = t724;
    *(uint8_t*)0x7fff001feab9 = t725;
    *(uint64_t*)0x7fff001feab8 = v17447;

    // 0x1809034fc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17460;

    // 0x18090352e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v17490;

    // 0x180903569: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf1;
    *(uint64_t*)0x7fff001fecd0 = v17553;

    // 0x180903591: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v17597;

    // 0x1809035a1: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x90;
    *(uint32_t*)0x7fff001fec68 = 0x90;

    // 0x1809035c2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17655;

    // 0x1809035c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17672;

    // 0x1809035e1: cmp dil, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1809035ec: cmp sil, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180903619: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18090362f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180903638: test cl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x180903643: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18090364d: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x180903670: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17981;

    // 0x180903697: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0xff;

    // 0x1809036ab: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1809036c4: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036ca: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18022;

    // 0x1809036d6: cmp cx, ax
    *(bytes<0>*)<sym> = 0xff;

    // 0x1809036e7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036ed: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180903706: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17473;

    // 0x180903819: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18090382e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180903836: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0xf8;
    *(uint8_t*)0x7fff001fee12 = 0xc9;
    *(uint8_t*)0x7fff001fee11 = 0x45;
    *(uint64_t*)0x7fff001fee10 = v18637;

    // 0x180903856: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v17572;

    // 0x180903870: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0xff0000;

    // 0x18090387d: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18090389d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18808;

    // 0x1809038bc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18859;

    // 0x1809038ca: mov qword ptr [rbp - 0x2c8], r12
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xee;
    *(uint64_t*)0x7fff001feb68 = v15832;

    // 0x1809038e6: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809038ed: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090391b: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180903935: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090393f: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090394d: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903959: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903992: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19199;

    // 0x1809039af: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19239;

    // 0x1809039d2: mov qword ptr [rbp - 0x340], r13
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v19137;

    // 0x1809039df: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809039e5: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809039e9: mov dword ptr [rbp - 0x2b8], r10d
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x1809039ff: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903a04: mov dword ptr [rbp - 0x2bc], esi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x180903a19: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v19404;

    // 0x180903b6a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19445;

    // 0x180903b78: mov byte ptr [rbp - 0x76], bl
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x180903ba5: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180903bcf: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0xf8;
    *(uint8_t*)0x7fff001fedd2 = 0xc9;
    *(uint8_t*)0x7fff001fedd1 = 0x45;
    *(uint32_t*)0x7fff001fedd0 = 0xf8c94500;

    // 0x180903cdd: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180903d9f: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v20671;

    // 0x180903dbf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180903dcc: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20723;

    // 0x180903de5: cmp di, si
    *(bytes<0>*)<sym> = 0xff;

    // 0x180903df0: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v20786;

    // 0x180903e0d: cmp di, cx
    *(bytes<0>*)<sym> = 0xff;

    // 0x180903e13: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903e19: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x180903f3f: mov qword ptr [rbp - 0x330], r11
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v20909;

    // 0x180903f4a: mov byte ptr [rbp - 0x24], al
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x180903f77: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21316;

    // 0x180903f90: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v21348;

    // 0x180903fa3: mov dword ptr [rbp - 0x1f0], esi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180903fb0: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21396;

    // 0x180903fcc: mov byte ptr [rbp - 0x1f8], dl
    *(uint8_t*)0x7fff001fec38 = 0x0;

    // 0x180903fdc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21456;

    // 0x180904004: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090400b: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090401d: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21552;

    // 0x180904045: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21605;

    // 0x180904056: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904060: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090406e: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904079: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904090: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21755;

    // 0x1809040a4: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21790;

    // 0x1809040ef: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v21896;

    // 0x18090410f: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090411a: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v21961;

    // 0x180904137: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090413d: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904143: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1809042b3: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1809042c9: mov byte ptr [rbp - 0x1a8], al
    *(uint8_t*)0x7fff001fec88 = 0x0;

    // 0x1809042eb: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v22524;

    // 0x180904309: cmp byte ptr [rbp - 0x1d0], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904317: cmp r11b, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180904336: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v22611;

    // 0x180904344: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22639;

    // 0x180904359: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904363: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090437c: cmp dil, r10b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180904388: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18090439e: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22807;

    // 0x1809043b6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22842;

    // 0x1809043fd: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v22479;

    // 0x180904428: cmp si, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x18090443f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23054;

    // 0x1809045b8: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v23555;
```
