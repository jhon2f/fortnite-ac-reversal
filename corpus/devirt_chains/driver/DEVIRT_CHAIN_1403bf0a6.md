# Devirtualized pseudocode — chain driver_1403bf0a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bf0a6` |
| seed | `0x93be1b402135d7f` |
| insns_emulated | `4000` |
| expected_insns | `4919` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1419e2294` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3706 |
| raw mem_writes | 2209 |
| stmts after lifting | 5915 |
| constant-only writes before fold | 4161 |
| constant-only writes after fold  | 4161 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 3174 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x7fff001fed88
   r12 = 0x0
   r13 = 0x7fff001fec98
   rsp = 0x7fff001fec98
   rip = 0x1419e2298
```

## CSE common sub-expressions

```
    t1 = (v9681 ^ v9677)
    t2 = (v9683 * v9677)
    t3 = (v9694 >> 0x3c)
    t4 = (v9703 >> 0x20)
    t5 = (v9705 >> (zext<64>(extract<7:0>(v9696)) & 0x3f))
    t6 = (v9721 ^ v9719)
    t7 = (v9723 * v9719)
    t8 = (v9734 >> 0x3c)
    t9 = (v9743 >> 0x20)
   t10 = (v9745 >> (zext<64>(extract<7:0>(v9736)) & 0x3f))
   t11 = (v9712 ^ v9690)
   t12 = (v9759 * v9677)
   t13 = (v9752 ^ v9730)
   t14 = (v9770 * v9719)
   t15 = (v9766 ^ v9777)
   t16 = (v9788 ^ v9781)
   t17 = (v9799 ^ v9797)
   t18 = (v9801 * v9797)
   t19 = (v9812 >> 0x3c)
   t20 = (v9821 >> 0x20)
   t21 = (v9823 >> (zext<64>(extract<7:0>(v9814)) & 0x3f))
   t22 = (v9830 ^ v9808)
   t23 = (v9837 * v9797)
   t24 = (v9844 ^ v9777)
   t25 = (v9855 ^ v9848)
   t26 = (v9866 ^ v9864)
   t27 = (v9868 * v9864)
   t28 = (v9879 >> 0x3c)
   t29 = (v9888 >> 0x20)
   t30 = (v9890 >> (zext<64>(extract<7:0>(v9881)) & 0x3f))
   t31 = (v9857 | v9790)
   t32 = (v9897 ^ v9875)
   t33 = (v9911 * v9864)
   t34 = (v9918 ^ v9777)
   t35 = (v9929 ^ v9922)
   t36 = (v9931 | v9904)
   t37 = concat(0x0, ((v9980 == 1) ? 0x1 : 0x0))
   t38 = (v9679 ^ v9984)
   t39 = (v9986 * v9984)
   t40 = (v9997 >> 0x3c)
   t41 = (v10006 >> 0x20)
   t42 = (v10008 >> (zext<64>(extract<7:0>(v9999)) & 0x3f))
   t43 = (v10015 ^ v9993)
   t44 = (v10022 * v9984)
   t45 = (v10029 ^ v9777)
   t46 = (v10051 - v8764)
   t47 = (v10053 - v8868)
   t48 = (v10061 - v9312)
   t49 = (v10077 - v9951)
   t50 = (v10093 + v10085)
   t51 = zext<?>(v10145)
   t52 = (v10095 * v10146)
   t53 = (v10137 + v10153)
   t54 = (v10189 - v10187)
   t55 = (v10203 * v10187)
   t56 = (v10205 - v10199)
   t57 = (v10217 + v10199)
   t58 = (v10187 + v10229)
   t59 = (v10278 | v10146)
   t60 = -(v10229)
   t61 = (v10303 * v10296)
   t62 = (v10353 + v10248)
   t63 = (v12078 | v12085)
   t64 = (v12087 | v12012)
   t65 = (v12141 * v12094)
   t66 = (v12133 * v12094)
   t67 = extract<127:64>((0xacdc96fc00000001 * zext<?>(v12094)))
   t68 = (v12154 + v12149)
   t69 = (v12153 + v11937)
   t70 = ((v12158 + v11945) + zext<?>(v12168))
   t71 = (v12204 - v12206)
   t72 = (v12220 * v12206)
   t73 = (v12222 - v12216)
   t74 = (v12234 + v12216)
   t75 = (v12246 * v12206)
   t76 = (v12238 + v12206)
   t77 = (v12248 - v12238)
   t78 = -(v12238)
   t79 = (v12252 + v12270)
   t80 = (v12254 - v12270)
   t81 = (v12282 * v12085)
   t82 = (v12290 + v12274)
   t83 = (v12404 | v12085)
   t84 = (v12411 | v10258)
   t85 = (v12425 * v12418)
   t86 = (v12480 + v12427)
   t87 = (v12482 * v3010)
   t88 = (v17733 * v12418)
   t89 = (v20497 & 0xffffffffffffff00)
   t90 = (v20506 | v20499)
   t91 = (v20515 * v20508)
   t92 = (v20517 - v20495)
   t93 = (v20508 - v20495)
   t94 = (v20541 * v20495)
   t95 = (v20549 * v20547)
   t96 = (v20555 * v20547)
   t97 = (v20543 - v20581)
   t98 = (v20581 + v20597)
   t99 = (v20551 - v20601)
  t100 = (v20557 - v20601)
  t101 = -(v20601)
  t102 = (v20577 + v20561)
  t103 = (v20637 + v20597)
  t104 = (v20609 - v20633)
  t105 = (v20617 - v20633)
  t106 = (v20645 + v20633)
  t107 = (v20661 - v20677)
  t108 = (v20669 + v20677)
  t109 = (v20681 * v20428)
  t110 = (v20689 + v20697)
  t111 = (v21532 - v21474)
  t112 = (v21534 - v21504)
  t113 = (v21542 - v21528)
  t114 = (v21560 + v21558)
  t115 = (v21562 * v21392)
  t116 = (v21596 + v21604)
  t117 = (v21751 * v21392)
  t118 = (v21803 + v21759)
  t119 = (v21811 + v10168)
  t120 = (v21827 + v21819)
  t121 = (v21937 * v21924)
  t122 = (v21943 * v21924)
  t123 = (v21945 + v21949)
  t124 = concat(0x0, ((v21972 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v21995) & ~(v21999)) == 1) ? 0x1 : 0x0))
  t126 = (v21951 * v22003)
  t127 = concat(0x0, (((~(v22213) & ~(v22217)) == 1) ? 0x1 : 0x0))
  t128 = (v22233 ^ v21959)
  t129 = (v22225 + v22235)
  t130 = (v22250 + v22242)
  t131 = (v22235 + v22070)
  t132 = -(v22260)
  t133 = (v22268 + v21862)
  t134 = (v22276 + 0xffffffffffffff58)
  t135 = (v22286 + v22278)
  t136 = (v22296 * v22221)
  t137 = (v22720 * v22302)
  t138 = zext<?>(v22941)
  t139 = concat(extract<63:8>(v22942), (extract<7:0>(v21959) ^ 0x39))
  t140 = concat(extract<63:8>(v22942), ((extract<7:0>(v21959) ^ 0x39) + 0x57))
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2805)
  t226 = extract<55:48>(v2805)
  t227 = extract<47:40>(v2805)
  t228 = extract<39:32>(v2805)
  t229 = extract<31:24>(v2805)
  t230 = extract<23:16>(v2805)
  t231 = extract<15:8>(v2805)
  t232 = extract<63:56>(v2958)
  t233 = extract<55:48>(v2958)
  t234 = extract<47:40>(v2958)
  t235 = extract<39:32>(v2958)
  t236 = extract<31:24>(v2958)
  t237 = extract<23:16>(v2958)
  t238 = extract<15:8>(v2958)
  t239 = extract<63:56>(v2984)
  t240 = extract<55:48>(v2984)
  t241 = extract<47:40>(v2984)
  t242 = extract<39:32>(v2984)
  t243 = extract<31:24>(v2984)
  t244 = extract<23:16>(v2984)
  t245 = extract<15:8>(v2984)
  t246 = extract<63:56>(v3010)
  t247 = extract<55:48>(v3010)
  t248 = extract<47:40>(v3010)
  t249 = extract<39:32>(v3010)
  t250 = extract<31:24>(v3010)
  t251 = extract<23:16>(v3010)
  t252 = extract<15:8>(v3010)
  t253 = extract<63:56>(v3036)
  t254 = extract<55:48>(v3036)
  t255 = extract<47:40>(v3036)
  t256 = extract<39:32>(v3036)
  t257 = extract<31:24>(v3036)
  t258 = extract<23:16>(v3036)
  t259 = extract<15:8>(v3036)
  t260 = extract<63:56>(v3101)
  t261 = extract<55:48>(v3101)
  t262 = extract<47:40>(v3101)
  t263 = extract<39:32>(v3101)
  t264 = extract<31:24>(v3101)
  t265 = extract<23:16>(v3101)
  t266 = extract<15:8>(v3101)
  t267 = extract<63:56>(v10033)
  t268 = extract<55:48>(v10033)
  t269 = extract<47:40>(v10033)
  t270 = extract<39:32>(v10033)
  t271 = extract<31:24>(v10033)
  t272 = extract<23:16>(v10033)
  t273 = extract<15:8>(v10033)
  t274 = (extract<31:0>(v9982) & 0x1)
  t275 = extract<63:56>(v10146)
  t276 = extract<55:48>(v10146)
  t277 = extract<47:40>(v10146)
  t278 = extract<39:32>(v10146)
  t279 = extract<31:24>(v10145)
  t280 = extract<23:16>(v10145)
  t281 = extract<15:8>(v10145)
  t282 = extract<63:56>(v10168)
  t283 = extract<55:48>(v10168)
  t284 = extract<47:40>(v10168)
  t285 = extract<39:32>(v10168)
  t286 = extract<31:24>(v10168)
  t287 = extract<23:16>(v10168)
  t288 = extract<15:8>(v10168)
  t289 = extract<63:56>(v10357)
  t290 = extract<55:48>(v10357)
  t291 = extract<47:40>(v10357)
  t292 = extract<39:32>(v10357)
  t293 = extract<31:24>(v10357)
  t294 = extract<23:16>(v10357)
  t295 = extract<15:8>(v10357)
  t296 = extract<63:56>(v12166)
  t297 = extract<55:48>(v12166)
  t298 = extract<47:40>(v12166)
  t299 = extract<39:32>(v12166)
  t300 = extract<31:24>(v12166)
  t301 = extract<23:16>(v12166)
  t302 = extract<15:8>(v12166)
  t303 = extract<63:56>(v12185)
  t304 = extract<55:48>(v12185)
  t305 = extract<47:40>(v12185)
  t306 = extract<39:32>(v12185)
  t307 = extract<31:24>(v12185)
  t308 = extract<23:16>(v12185)
  t309 = extract<15:8>(v12185)
  t310 = extract<63:56>(v12294)
  t311 = extract<55:48>(v12294)
  t312 = extract<47:40>(v12294)
  t313 = extract<39:32>(v12294)
  t314 = extract<31:24>(v12294)
  t315 = extract<23:16>(v12294)
  t316 = extract<15:8>(v12294)
  t317 = extract<63:56>(v12490)
  t318 = extract<55:48>(v12490)
  t319 = extract<47:40>(v12490)
  t320 = extract<39:32>(v12490)
  t321 = extract<31:24>(v12490)
  t322 = extract<23:16>(v12490)
  t323 = extract<15:8>(v12490)
  t324 = extract<63:56>(v17745)
  t325 = extract<55:48>(v17745)
  t326 = extract<47:40>(v17745)
  t327 = extract<39:32>(v17745)
  t328 = extract<31:24>(v17745)
  t329 = extract<23:16>(v17745)
  t330 = extract<15:8>(v17745)
  t331 = extract<63:56>(v19638)
  t332 = extract<55:48>(v19638)
  t333 = extract<47:40>(v19638)
  t334 = extract<39:32>(v19638)
  t335 = extract<31:24>(v19638)
  t336 = extract<23:16>(v19638)
  t337 = extract<15:8>(v19638)
  t338 = extract<63:56>(v19651)
  t339 = extract<55:48>(v19651)
  t340 = extract<47:40>(v19651)
  t341 = extract<39:32>(v19651)
  t342 = extract<31:24>(v19651)
  t343 = extract<23:16>(v19651)
  t344 = extract<15:8>(v19651)
  t345 = extract<63:56>(v19664)
  t346 = extract<55:48>(v19664)
  t347 = extract<47:40>(v19664)
  t348 = extract<39:32>(v19664)
  t349 = extract<31:24>(v19664)
  t350 = extract<23:16>(v19664)
  t351 = extract<15:8>(v19664)
  t352 = extract<63:56>(v19959)
  t353 = extract<55:48>(v19959)
  t354 = extract<47:40>(v19959)
  t355 = extract<39:32>(v19959)
  t356 = extract<31:24>(v19959)
  t357 = extract<23:16>(v19959)
  t358 = extract<15:8>(v19959)
  t359 = extract<63:56>(v20151)
  t360 = extract<55:48>(v20151)
  t361 = extract<47:40>(v20151)
  t362 = extract<39:32>(v20151)
  t363 = extract<31:24>(v20151)
  t364 = extract<23:16>(v20151)
  t365 = extract<15:8>(v20151)
  t366 = extract<63:56>(v20292)
  t367 = extract<55:48>(v20292)
  t368 = extract<47:40>(v20292)
  t369 = extract<39:32>(v20292)
  t370 = extract<31:24>(v20292)
  t371 = extract<23:16>(v20292)
  t372 = extract<15:8>(v20292)
  t373 = extract<63:56>(v20800)
  t374 = extract<55:48>(v20800)
  t375 = extract<47:40>(v20800)
  t376 = extract<39:32>(v20800)
  t377 = extract<31:24>(v20800)
  t378 = extract<23:16>(v20800)
  t379 = extract<15:8>(v20800)
  t380 = extract<63:56>(v20701)
  t381 = extract<55:48>(v20701)
  t382 = extract<47:40>(v20701)
  t383 = extract<39:32>(v20701)
  t384 = extract<31:24>(v20701)
  t385 = extract<23:16>(v20701)
  t386 = extract<15:8>(v20701)
  t387 = extract<63:56>(v21608)
  t388 = extract<55:48>(v21608)
  t389 = extract<47:40>(v21608)
  t390 = extract<39:32>(v21608)
  t391 = extract<31:24>(v21608)
  t392 = extract<23:16>(v21608)
  t393 = extract<15:8>(v21608)
  t394 = extract<63:56>(v21845)
  t395 = extract<55:48>(v21845)
  t396 = extract<47:40>(v21845)
  t397 = extract<39:32>(v21845)
  t398 = extract<31:24>(v21845)
  t399 = extract<23:16>(v21845)
  t400 = extract<15:8>(v21845)
  t401 = extract<63:56>(v21872)
  t402 = extract<55:48>(v21872)
  t403 = extract<47:40>(v21872)
  t404 = extract<39:32>(v21872)
  t405 = extract<31:24>(v21872)
  t406 = extract<23:16>(v21872)
  t407 = extract<15:8>(v21872)
  t408 = extract<63:56>(v21885)
  t409 = extract<55:48>(v21885)
  t410 = extract<47:40>(v21885)
  t411 = extract<39:32>(v21885)
  t412 = extract<31:24>(v21885)
  t413 = extract<23:16>(v21885)
  t414 = extract<15:8>(v21885)
  t415 = extract<63:56>(v21898)
  t416 = extract<55:48>(v21898)
  t417 = extract<47:40>(v21898)
  t418 = extract<39:32>(v21898)
  t419 = extract<31:24>(v21898)
  t420 = extract<23:16>(v21898)
  t421 = extract<15:8>(v21898)
  t422 = extract<63:56>(v21924)
  t423 = extract<55:48>(v21924)
  t424 = extract<47:40>(v21924)
  t425 = extract<39:32>(v21924)
  t426 = extract<31:24>(v21924)
  t427 = extract<23:16>(v21924)
  t428 = extract<15:8>(v21924)
  t429 = (v21959 - v21961)
  t430 = (v21959 - v21991)
  t431 = extract<63:56>(v22016)
  t432 = extract<55:48>(v22016)
  t433 = extract<47:40>(v22016)
  t434 = extract<39:32>(v22016)
  t435 = extract<31:24>(v22016)
  t436 = extract<23:16>(v22016)
  t437 = extract<15:8>(v22016)
  t438 = extract<63:56>(v22033)
  t439 = extract<55:48>(v22033)
  t440 = extract<47:40>(v22033)
  t441 = extract<39:32>(v22033)
  t442 = extract<31:24>(v22033)
  t443 = extract<23:16>(v22033)
  t444 = extract<15:8>(v22033)
  t445 = extract<63:56>(v22096)
  t446 = extract<55:48>(v22096)
  t447 = extract<47:40>(v22096)
  t448 = extract<39:32>(v22096)
  t449 = extract<31:24>(v22096)
  t450 = extract<23:16>(v22096)
  t451 = extract<15:8>(v22096)
  t452 = extract<63:56>(v22135)
  t453 = extract<55:48>(v22135)
  t454 = extract<47:40>(v22135)
  t455 = extract<39:32>(v22135)
  t456 = extract<31:24>(v22135)
  t457 = extract<23:16>(v22135)
  t458 = extract<15:8>(v22135)
  t459 = (v21959 - v22202)
  t460 = extract<31:0>(v21959)
  t461 = ((extract<7:0>(v21959) ^ 0x39) + 0x57)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422e1f0e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414c66ee: mov rbp, rsp
    rbp = v2770;

    // 0x1414c66f8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414c6703: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414c671b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1414c6723: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1414c6765: mov r9, rdi
    r9 = v2891;

    // 0x1414c6772: mov rsi, rcx
    rsi = v2897;

    // 0x1414c6791: imul rdi, r9
    rdi = v2917;

    // 0x1414c679b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1414c67b3: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414c67bc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1414c67cb: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1414c67da: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1414c67e9: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1414c6831: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1414c6868: movdqu xmm0, xmmword ptr [rsi + rdx]
    zmm0 = 0x0;

    // 0x1414c687a: mov rsi, rcx
    rsi = v2897;

    // 0x1414c688d: imul rdi, r9
    rdi = v3165;

    // 0x1414c6891: mov r10, r9
    r10 = v2893;

    // 0x1414c68c8: mov r9, r8
    r9 = v2833;

    // 0x1414c68db: imul rdi, r10
    rdi = v3240;

    // 0x1414c68df: mov r11, r10
    r11 = v3177;

    // 0x1414c68fa: mov r10, r8
    r10 = v3282;

    // 0x1414c6904: mov rsi, rcx
    rsi = v2897;

    // 0x1414c6920: imul r8, r10
    r8 = v3317;

    // 0x1414c6958: imul rsi, r11
    rsi = v3387;

    // 0x1414c696c: movdqu xmm1, xmmword ptr [rcx + rdx]
    zmm1 = 0x0;

    // 0x1414c69a0: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1414c69a5: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1414c69af: mov rcx, rax
    rcx = v3482;

    // 0x1414c69b2: mov rdi, rax
    rdi = v3482;

    // 0x1414c69c2: mov rdx, rax
    rdx = v3506;

    // 0x1414c69c5: mov r14, rax
    r14 = v3506;

    // 0x1414c69d5: mov rax, r11
    rax = v3530;

    // 0x1414c69e1: mov r8, r13
    r8 = v3541;

    // 0x1414c69fa: mov r10, r11
    r10 = v3530;

    // 0x1414c6a01: mov rbx, r13
    rbx = v3541;

    // 0x1414c6a83: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3506;

    // 0x1414c6a98: mov rsi, rdx
    rsi = v3859;

    // 0x1414c6ac0: mov r14, qword ptr [rbp - 0x50]
    r14 = v3482;

    // 0x1414c6ad5: mov r12, r11
    r12 = v3530;

    // 0x1414c6ae0: mov rax, r14
    rax = v3933;

    // 0x1414c6aeb: mov r8, rbx
    r8 = v3838;

    // 0x1414c6b1e: mov r13, qword ptr [rbp - 0x170]
    r13 = v3197;

    // 0x1414c6b28: mov r11, qword ptr [rbp - 0x88]
    r11 = v3355;

    // 0x1414c6b37: mov rbx, rdx
    rbx = v4106;

    // 0x1414c6b60: mov rsi, r13
    rsi = v4092;

    // 0x1414c6b95: mov r10, r15
    r10 = v4139;

    // 0x1414c6ba8: mov rdx, r10
    rdx = v4262;

    // 0x1414c6bab: mov rax, r10
    rax = v4262;

    // 0x1414c6bae: xor rdx, r8
    rdx = v4269;

    // 0x1414c6bb5: mov rcx, rdx
    rcx = v4282;

    // 0x1414c6bbc: mov r10, rdx
    r10 = v4282;

    // 0x1414c6bd0: mov rbx, rax
    rbx = v4273;

    // 0x1414c6bd3: xor rbx, r13
    rbx = v4311;

    // 0x1414c6bda: mov rcx, rbx
    rcx = v4322;

    // 0x1414c6be1: mov r15, rbx
    r15 = v4322;

    // 0x1414c6bfc: mov r13, r15
    r13 = v4369;

    // 0x1414c6c1c: mov r15, rax
    r15 = v4273;

    // 0x1414c6c26: mov r8, rax
    r8 = v4273;

    // 0x1414c6c29: xor r8, rdx
    r8 = v4398;

    // 0x1414c6c30: mov rcx, r8
    rcx = v4422;

    // 0x1414c6c37: mov r10, r8
    r10 = v4422;

    // 0x1414c6c4b: mov rax, r13
    rax = v4380;

    // 0x1414c6c74: mov r8, r15
    r8 = v4400;

    // 0x1414c6c77: xor r8, rdx
    r8 = v4498;

    // 0x1414c6c7e: mov rcx, r8
    rcx = v4509;

    // 0x1414c6c85: mov r10, r8
    r10 = v4509;

    // 0x1414c6cf3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3530;

    // 0x1414c6cf7: mov r8, rsi
    r8 = v4711;

    // 0x1414c6d04: mov r10, r14
    r10 = v3933;

    // 0x1414c6d2d: mov rcx, rsi
    rcx = v4711;

    // 0x1414c6d34: mov r8, r14
    r8 = v3933;

    // 0x1414c6d69: mov r13, qword ptr [rbp - 0x28]
    r13 = v3541;

    // 0x1414c6d73: mov r9, qword ptr [rbp - 0x10]
    r9 = v3506;

    // 0x1414c6d9b: mov rax, rsi
    rax = v4711;

    // 0x1414c6e56: mov rdi, r9
    rdi = v4903;

    // 0x1414c6e59: mov rax, r9
    rax = v4903;

    // 0x1414c6e60: mov rcx, r13
    rcx = v4892;

    // 0x1414c6e6c: mov rax, rdx
    rax = v5296;

    // 0x1414c6e6f: mov r10, rdx
    r10 = v5296;

    // 0x1414c6e76: or r15, rax
    r15 = v5302;

    // 0x1414c6e79: mov r9, r14
    r9 = v3933;

    // 0x1414c6e80: mov r11, rsi
    r11 = v4711;

    // 0x1414c6e8c: mov rax, r14
    rax = v3933;

    // 0x1414c6e94: mov rdi, r14
    rdi = v3933;

    // 0x1414c6e97: mov rbx, r14
    rbx = v3933;

    // 0x1414c6ea2: mov rdx, r13
    rdx = v4892;

    // 0x1414c6ea9: mov r12, rsi
    r12 = v4711;

    // 0x1414c6ee6: or r15, rax
    r15 = v5465;

    // 0x1414c6ee9: mov rax, rsi
    rax = v4711;

    // 0x1414c6ef0: mov rdi, r14
    rdi = v3933;

    // 0x1414c6ef3: mov rdx, rbx
    rdx = v5360;

    // 0x1414c6f01: mov rax, rbx
    rax = v5518;

    // 0x1414c6f15: or r15, rax
    r15 = v5522;

    // 0x1414c6f20: mov rax, rsi
    rax = v4711;

    // 0x1414c6f27: mov r10, r14
    r10 = v3933;

    // 0x1414c6f5d: or r15, rax
    r15 = v5648;

    // 0x1414c6f60: mov r8, rsi
    r8 = v4711;

    // 0x1414c6f76: mov rax, r14
    rax = v5701;

    // 0x1414c6f8a: or r15, rax
    r15 = v5705;

    // 0x1414c6fd0: or r15, rax
    r15 = v5831;

    // 0x1414c6fd3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3541;

    // 0x1414c6fd9: mov r14, qword ptr [rbp - 0x10]
    r14 = v3506;

    // 0x1414c6fe3: mov rax, rbx
    rax = v5868;

    // 0x1414c6ff7: or r15, rax
    r15 = v5872;

    // 0x1414c7055: or r15, rax
    r15 = v6027;

    // 0x1414c7062: mov rbx, r15
    rbx = v6043;

    // 0x1414c7065: xor rbx, rdx
    rbx = v6050;

    // 0x1414c706c: mov rcx, rbx
    rcx = v6061;

    // 0x1414c7073: mov rax, rbx
    rax = v6061;

    // 0x1414c708a: mov r13, r15
    r13 = v6043;

    // 0x1414c708d: xor r13, rbx
    r13 = v6097;

    // 0x1414c7094: mov rcx, r13
    rcx = v6108;

    // 0x1414c709b: mov rsi, r13
    rsi = v6108;

    // 0x1414c70dc: mov rdx, r15
    rdx = v6043;

    // 0x1414c70df: xor rdx, rax
    rdx = v6198;

    // 0x1414c70e6: mov rcx, rdx
    rcx = v6209;

    // 0x1414c70ed: mov rbx, rdx
    rbx = v6209;

    // 0x1414c7140: mov r8, qword ptr [rbp - 0x170]
    r8 = v3197;

    // 0x1414c7152: mov r13, qword ptr [rbp - 0x88]
    r13 = v3355;

    // 0x1414c71b4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3541;

    // 0x1414c71b8: mov rdx, r10
    rdx = v6550;

    // 0x1414c71bf: mov rcx, r14
    rcx = v5858;

    // 0x1414c71de: mov rdx, r10
    rdx = v6550;

    // 0x1414c71e5: mov rdi, r14
    rdi = v5858;

    // 0x1414c7278: mov rdx, r10
    rdx = v6550;

    // 0x1414c727f: mov rdi, r14
    rdi = v5858;

    // 0x1414c728e: mov rdx, rbx
    rdx = v6917;

    // 0x1414c7295: or rsi, rdx
    rsi = v6921;

    // 0x1414c72a2: mov rdx, r10
    rdx = v6550;

    // 0x1414c72a9: mov r8, r14
    r8 = v5858;

    // 0x1414c72e0: or rsi, rcx
    rsi = v7047;

    // 0x1414c72f6: mov rdx, rdi
    rdx = v7089;

    // 0x1414c72f9: mov r8, rdi
    r8 = v7089;

    // 0x1414c7314: or rsi, rdx
    rsi = v7106;

    // 0x1414c7355: or rsi, rcx
    rsi = v7232;

    // 0x1414c7358: mov rax, qword ptr [rbp - 0x50]
    rax = v3482;

    // 0x1414c735c: mov r8, qword ptr [rbp - 0x20]
    r8 = v3530;

    // 0x1414c7366: mov rcx, rdi
    rcx = v7258;

    // 0x1414c737a: or rsi, rcx
    rsi = v7262;

    // 0x1414c737d: mov rax, r8
    rax = v7248;

    // 0x1414c73bf: or rsi, rcx
    rsi = v7376;

    // 0x1414c73d3: mov rdx, r8
    rdx = v7404;

    // 0x1414c73e7: or rsi, rdx
    rsi = v7408;

    // 0x1414c742c: or rsi, rcx
    rsi = v7518;

    // 0x1414c7439: mov rdi, rsi
    rdi = v7534;

    // 0x1414c743c: xor rdi, rdx
    rdi = v7541;

    // 0x1414c7443: mov rcx, rdi
    rcx = v7552;

    // 0x1414c744a: mov rbx, rdi
    rbx = v7552;

    // 0x1414c7461: mov r8, rsi
    r8 = v7534;

    // 0x1414c7464: xor r8, rdi
    r8 = v7588;

    // 0x1414c746b: mov rcx, r8
    rcx = v7599;

    // 0x1414c7472: mov r9, r8
    r9 = v7599;

    // 0x1414c74a9: mov rdi, rsi
    rdi = v7534;

    // 0x1414c74ac: xor rdi, rdx
    rdi = v7676;

    // 0x1414c74b3: mov rcx, rdi
    rcx = v7687;

    // 0x1414c74ba: mov r8, rdi
    r8 = v7687;

    // 0x1414c74ee: mov rdi, rsi
    rdi = v7534;

    // 0x1414c74f1: xor rdi, rdx
    rdi = v7764;

    // 0x1414c74f8: mov rcx, rdi
    rcx = v7775;

    // 0x1414c74ff: mov r8, rdi
    r8 = v7775;

    // 0x1414c7535: mov rdi, r15
    rdi = v6043;

    // 0x1414c7538: xor rdi, rdx
    rdi = v7848;

    // 0x1414c753f: mov rcx, rdi
    rcx = v7859;

    // 0x1414c7546: mov r8, rdi
    r8 = v7859;

    // 0x1414c754d: shr r8, cl
    r8 = v7874;

    // 0x1414c758e: mov r8, r13
    r8 = v6387;

    // 0x1414c7591: xor r8, rdi
    r8 = v7941;

    // 0x1414c7598: mov rcx, r8
    rcx = v7952;

    // 0x1414c759f: mov r14, r8
    r14 = v7952;

    // 0x1414c75d5: mov r9, r13
    r9 = v6387;

    // 0x1414c75d8: xor r9, r8
    r9 = v8021;

    // 0x1414c75df: mov rcx, r9
    rcx = v8032;

    // 0x1414c75e6: mov rdi, r9
    rdi = v8032;

    // 0x1414c75fa: mov r11, r13
    r11 = v6387;

    // 0x1414c75fd: xor r11, rdx
    r11 = v8061;

    // 0x1414c7604: mov rcx, r11
    rcx = v8072;

    // 0x1414c760b: mov r10, r11
    r10 = v8072;

    // 0x1414c7640: mov r8, qword ptr [rbp - 0x48]
    r8 = v3459;

    // 0x1414c7644: imul r8, rcx
    r8 = v8175;

    // 0x1414c7660: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8204;

    // 0x1414c76a6: mov r9, r13
    r9 = v6387;

    // 0x1414c76a9: xor r9, rdx
    r9 = v8292;

    // 0x1414c76b0: mov rcx, r9
    rcx = v8303;

    // 0x1414c76b7: mov r10, r9
    r10 = v8303;

    // 0x1414c76ea: mov r9, r13
    r9 = v6387;

    // 0x1414c76ed: xor r9, rdx
    r9 = v8366;

    // 0x1414c76f4: mov rcx, r9
    rcx = v8377;

    // 0x1414c76fb: mov r10, r9
    r10 = v8377;

    // 0x1414c773a: xor rsi, r10
    rsi = v8461;

    // 0x1414c7741: mov rcx, rsi
    rcx = v8470;

    // 0x1414c7748: mov r9, rsi
    r9 = v8470;

    // 0x1414c775c: mov rax, qword ptr [rbp - 0x98]
    rax = v4273;

    // 0x1414c7763: xor rax, rdx
    rax = v8499;

    // 0x1414c776a: mov rcx, rax
    rcx = v8510;

    // 0x1414c7771: mov r11, rax
    r11 = v8510;

    // 0x1414c778c: mov r14, qword ptr [rbp - 0x40]
    r14 = v3228;

    // 0x1414c77b0: xor r15, rdx
    r15 = v8593;

    // 0x1414c77b7: mov rcx, r15
    rcx = v8602;

    // 0x1414c77be: mov r10, r15
    r10 = v8602;

    // 0x1414c77eb: sub r9, r8
    r9 = v8631;

    // 0x1414c780d: mov rsi, r13
    rsi = v6387;

    // 0x1414c7810: xor rsi, rax
    rsi = v8720;

    // 0x1414c7817: mov rcx, rsi
    rcx = v8731;

    // 0x1414c781e: mov rdi, rsi
    rdi = v8731;

    // 0x1414c7828: imul r12, qword ptr [rbp - 0x28]
    r12 = v8712;

    // 0x1414c782d: add r12, r8
    r12 = v8760;

    // 0x1414c7841: mov r8, r13
    r8 = v6387;

    // 0x1414c7844: mov r11, r13
    r11 = v6387;

    // 0x1414c7847: xor r8, rax
    r8 = v8783;

    // 0x1414c784e: mov rcx, r8
    rcx = v8796;

    // 0x1414c7855: mov rsi, r8
    rsi = v8796;

    // 0x1414c7869: mov r10, qword ptr [rbp - 0x18]
    r10 = v3177;

    // 0x1414c7881: imul r13, rax
    r13 = v8860;

    // 0x1414c78aa: mov r8, r11
    r8 = v8787;

    // 0x1414c78ad: xor r8, rdi
    r8 = v8905;

    // 0x1414c78b4: mov rcx, r8
    rcx = v8916;

    // 0x1414c78bb: mov r9, r8
    r9 = v8916;

    // 0x1414c78f1: mov r8, r11
    r8 = v8787;

    // 0x1414c78f4: xor r8, rdi
    r8 = v8989;

    // 0x1414c78fb: mov rcx, r8
    rcx = v9000;

    // 0x1414c7902: mov r9, r8
    r9 = v9000;

    // 0x1414c7941: mov r9, r11
    r9 = v8787;

    // 0x1414c7944: xor r9, rdi
    r9 = v9089;

    // 0x1414c794b: mov rcx, r9
    rcx = v9100;

    // 0x1414c7952: mov rax, r9
    rax = v9100;

    // 0x1414c796d: mov rcx, rax
    rcx = v9140;

    // 0x1414c798d: mov rax, r11
    rax = v8787;

    // 0x1414c7990: mov r10, r11
    r10 = v8787;

    // 0x1414c7993: xor r10, r9
    r10 = v9186;

    // 0x1414c799a: mov rcx, r10
    rcx = v9199;

    // 0x1414c79a1: mov rdi, r10
    rdi = v9199;

    // 0x1414c79b5: mov rbx, rax
    rbx = v9188;

    // 0x1414c79b8: mov r15, rax
    r15 = v9188;

    // 0x1414c79bb: xor rbx, r11
    rbx = v9228;

    // 0x1414c79c2: mov rcx, rbx
    rcx = v9241;

    // 0x1414c79c9: mov r14, rbx
    r14 = v9241;

    // 0x1414c79ee: imul rsi, rax
    rsi = v9178;

    // 0x1414c7a15: mov r9, r15
    r9 = v9232;

    // 0x1414c7a18: xor r9, r8
    r9 = v9353;

    // 0x1414c7a1f: mov rcx, r9
    rcx = v9364;

    // 0x1414c7a26: mov r10, r9
    r10 = v9364;

    // 0x1414c7a5c: mov r9, r15
    r9 = v9232;

    // 0x1414c7a5f: xor r9, r8
    r9 = v9437;

    // 0x1414c7a66: mov rcx, r9
    rcx = v9448;

    // 0x1414c7a6d: mov r10, r9
    r10 = v9448;

    // 0x1414c7aaf: mov r10, r15
    r10 = v9232;

    // 0x1414c7ab2: xor r10, r9
    r10 = v9539;

    // 0x1414c7ab9: mov rcx, r10
    rcx = v9550;

    // 0x1414c7ac0: mov r11, r10
    r11 = v9550;

    // 0x1414c7b03: add rcx, r9
    rcx = v9657;

    // 0x1414c7b1d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2984;

    // 0x1414c7b21: mov rbx, rdx
    rbx = v9679;

    // 0x1414c7b24: xor rbx, r8
    rbx = t1;

    // 0x1414c7b27: imul rbx, r8
    rbx = t2;

    // 0x1414c7b2b: mov rcx, rbx
    rcx = v9690;

    // 0x1414c7b2e: shr rcx, 0x3c
    rcx = t3;

    // 0x1414c7b32: mov r14, rbx
    r14 = v9690;

    // 0x1414c7b35: shr r14, 0x20
    r14 = t4;

    // 0x1414c7b39: shr r14, cl
    r14 = t5;

    // 0x1414c7b46: mov rdi, rdx
    rdi = v9679;

    // 0x1414c7b49: xor rdi, r15
    rdi = t6;

    // 0x1414c7b4c: imul rdi, r15
    rdi = t7;

    // 0x1414c7b50: mov rcx, rdi
    rcx = v9730;

    // 0x1414c7b53: shr rcx, 0x3c
    rcx = t8;

    // 0x1414c7b57: mov rax, rdi
    rax = v9730;

    // 0x1414c7b5a: shr rax, 0x20
    rax = t9;

    // 0x1414c7b5e: shr rax, cl
    rax = t10;

    // 0x1414c7b61: xor r14, rbx
    r14 = t11;

    // 0x1414c7b64: imul r14, r8
    r14 = t12;

    // 0x1414c7b68: xor rax, rdi
    rax = t13;

    // 0x1414c7b6b: imul rax, r15
    rax = t14;

    // 0x1414c7b6f: xor r14, rax
    r14 = t15;

    // 0x1414c7b7c: xor r8, r14
    r8 = t16;

    // 0x1414c7b89: mov rbx, rdx
    rbx = v9679;

    // 0x1414c7b8c: xor rbx, rdi
    rbx = t17;

    // 0x1414c7b8f: imul rbx, rdi
    rbx = t18;

    // 0x1414c7b93: mov rcx, rbx
    rcx = v9808;

    // 0x1414c7b96: shr rcx, 0x3c
    rcx = t19;

    // 0x1414c7b9a: mov r15, rbx
    r15 = v9808;

    // 0x1414c7b9d: shr r15, 0x20
    r15 = t20;

    // 0x1414c7ba1: shr r15, cl
    r15 = t21;

    // 0x1414c7ba4: xor r15, rbx
    r15 = t22;

    // 0x1414c7ba7: imul r15, rdi
    r15 = t23;

    // 0x1414c7bab: xor r15, rax
    r15 = t24;

    // 0x1414c7bb8: xor r14, r15
    r14 = t25;

    // 0x1414c7bc5: mov rbx, rdx
    rbx = v9679;

    // 0x1414c7bc8: xor rbx, rdi
    rbx = t26;

    // 0x1414c7bcb: imul rbx, rdi
    rbx = t27;

    // 0x1414c7bcf: mov rcx, rbx
    rcx = v9875;

    // 0x1414c7bd2: shr rcx, 0x3c
    rcx = t28;

    // 0x1414c7bd6: mov r15, rbx
    r15 = v9875;

    // 0x1414c7bd9: shr r15, 0x20
    r15 = t29;

    // 0x1414c7bdd: shr r15, cl
    r15 = t30;

    // 0x1414c7be0: or r14, r8
    r14 = t31;

    // 0x1414c7be3: xor r15, rbx
    r15 = t32;

    // 0x1414c7be6: imul r15, rdi
    r15 = t33;

    // 0x1414c7bea: xor r15, rax
    r15 = t34;

    // 0x1414c7bf7: xor rcx, r15
    rcx = t35;

    // 0x1414c7bfa: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3282;

    // 0x1414c7c0a: imul r11, rdi
    r11 = v9669;

    // 0x1414c7c0e: mov rbx, rdi
    rbx = v9949;

    // 0x1414c7c18: or rcx, r14
    rcx = t36;

    // 0x1414c7c1b: sete r8b
    r8 = t37;

    // 0x1414c7c29: xor rdx, rdi
    rdx = t38;

    // 0x1414c7c2c: imul rdx, rdi
    rdx = t39;

    // 0x1414c7c30: mov rcx, rdx
    rcx = v9993;

    // 0x1414c7c33: shr rcx, 0x3c
    rcx = t40;

    // 0x1414c7c37: mov r14, rdx
    r14 = v9993;

    // 0x1414c7c3a: shr r14, 0x20
    r14 = t41;

    // 0x1414c7c3e: shr r14, cl
    r14 = t42;

    // 0x1414c7c41: xor r14, rdx
    r14 = t43;

    // 0x1414c7c44: imul r14, rdi
    r14 = t44;

    // 0x1414c7c48: xor r14, rax
    r14 = t45;

    // 0x1414c7c52: mov rax, r14
    rax = v10033;

    // 0x1414c7c55: sub rax, r12
    rax = t46;

    // 0x1414c7c58: sub rax, r13
    rax = t47;

    // 0x1414c7c5b: sub rax, rsi
    rax = t48;

    // 0x1414c7c5e: sub rax, r9
    rax = v10069;

    // 0x1414c7c61: sub rax, r11
    rax = t49;

    // 0x1414c7c6e: add rcx, rax
    rcx = t50;

    // 0x1414c7c7b: add r12, r9
    r12 = v10111;

    // 0x1414c7c8e: and r8d, r15d
    r8 = t51;

    // 0x1414c7c91: imul rcx, r8
    rcx = t52;

    // 0x1414c7c99: add rax, rcx
    rax = t53;

    // 0x1414c7ca3: mov r10, qword ptr [rbp - 0x90]
    r10 = v2805;

    // 0x1414c7caa: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2971;

    // 0x1414c7cb1: sub rcx, r10
    rcx = t54;

    // 0x1414c7cb4: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10191;

    // 0x1414c7cc3: imul rax, r10
    rax = t55;

    // 0x1414c7cc7: sub rax, rcx
    rax = t56;

    // 0x1414c7cca: imul rax, qword ptr [rbp - 0x10]
    rax = v10209;

    // 0x1414c7ccf: add rax, rcx
    rax = t57;

    // 0x1414c7cd2: mov r9, rax
    r9 = v10221;

    // 0x1414c7ce4: add r10, r9
    r10 = t58;

    // 0x1414c7ce7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9633;

    // 0x1414c7cee: or r13, qword ptr [rbp - 0xd0]
    r13 = v9294;

    // 0x1414c7cfc: mov rsi, r13
    rsi = v10258;

    // 0x1414c7d09: or rsi, r8
    rsi = t59;

    // 0x1414c7d0c: neg r9
    r9 = t60;

    // 0x1414c7d1c: mov r8, rax
    r8 = v10311;

    // 0x1414c7d1f: xor r8, rdi
    r8 = v10313;

    // 0x1414c7d26: mov rcx, r8
    rcx = v10324;

    // 0x1414c7d2d: mov rdx, r8
    rdx = v10324;

    // 0x1414c7d37: imul r9, rsi
    r9 = t61;

    // 0x1414c7d3b: add r9, r10
    r9 = t62;

    // 0x1414c7d56: mov r8, rax
    r8 = v10311;

    // 0x1414c7d59: xor r8, rsi
    r8 = v10387;

    // 0x1414c7d60: mov rcx, r8
    rcx = v10398;

    // 0x1414c7d67: mov rdi, r8
    rdi = v10398;

    // 0x1414c7d85: mov r9, rax
    r9 = v10311;

    // 0x1414c7d88: xor r9, r8
    r9 = v10445;

    // 0x1414c7d8f: mov rcx, r9
    rcx = v10456;

    // 0x1414c7d96: mov rsi, r9
    rsi = v10456;

    // 0x1414c7d9d: shr rsi, cl
    rsi = v10471;

    // 0x1414c7dc1: xor rax, rdi
    rax = v10512;

    // 0x1414c7dc8: mov rcx, rax
    rcx = v10521;

    // 0x1414c7dcf: mov r8, rax
    r8 = v10521;

    // 0x1414c7dd6: shr r8, cl
    r8 = v10536;

    // 0x1414c7de6: or rcx, r10
    rcx = v10487;

    // 0x1414c7e00: or rax, rcx
    rax = v10559;

    // 0x1414c7e22: mov rdi, rcx
    rdi = v10619;

    // 0x1414c7e25: mov r8, rcx
    r8 = v10619;

    // 0x1414c7e28: xor rdi, rsi
    rdi = v10621;

    // 0x1414c7e2f: mov rcx, rdi
    rcx = v10634;

    // 0x1414c7e36: mov rdx, rdi
    rdx = v10634;

    // 0x1414c7e51: mov rdi, r8
    rdi = v10625;

    // 0x1414c7e54: mov r9, r8
    r9 = v10625;

    // 0x1414c7e57: xor rdi, rsi
    rdi = v10674;

    // 0x1414c7e5e: mov rcx, rdi
    rcx = v10687;

    // 0x1414c7e65: mov r8, rdi
    r8 = v10687;

    // 0x1414c7e90: mov r10, r9
    r10 = v10678;

    // 0x1414c7e9a: xor r10, r8
    r10 = v10743;

    // 0x1414c7ea1: mov rcx, r10
    rcx = v10765;

    // 0x1414c7ea8: mov rdi, r10
    rdi = v10765;

    // 0x1414c7ec6: mov r10, r9
    r10 = v10678;

    // 0x1414c7ec9: xor r10, r8
    r10 = v10812;

    // 0x1414c7ed0: mov rcx, r10
    rcx = v10823;

    // 0x1414c7ed7: mov r11, r10
    r11 = v10823;

    // 0x1414c7eee: or rcx, rsi
    rcx = v10736;

    // 0x1414c7f0c: or rdx, rcx
    rdx = v10861;

    // 0x1414c7f20: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4774;

    // 0x1414c7f27: mov r8, r13
    r8 = v10928;

    // 0x1414c7f2a: xor r8, rdi
    r8 = v10926;

    // 0x1414c7f31: mov rcx, r8
    rcx = v10939;

    // 0x1414c7f38: mov rdx, r8
    rdx = v10939;

    // 0x1414c7f5a: mov rdi, r13
    rdi = v10928;

    // 0x1414c7f5d: xor rdi, rsi
    rdi = v10989;

    // 0x1414c7f64: mov rcx, rdi
    rcx = v11000;

    // 0x1414c7f6b: mov rax, rdi
    rax = v11000;

    // 0x1414c7f89: mov rdi, r13
    rdi = v10928;

    // 0x1414c7f8c: xor rdi, rsi
    rdi = v11047;

    // 0x1414c7f93: mov rcx, rdi
    rcx = v11058;

    // 0x1414c7f9a: mov r8, rdi
    r8 = v11058;

    // 0x1414c7fc8: or rsi, rcx
    rsi = v11089;

    // 0x1414c7fd5: mov rdi, r13
    rdi = v10928;

    // 0x1414c7fd8: xor rdi, rax
    rdi = v11130;

    // 0x1414c7fdf: mov rcx, rdi
    rcx = v11141;

    // 0x1414c7fe6: mov r8, rdi
    r8 = v11141;

    // 0x1414c8009: or rcx, rsi
    rcx = v11123;

    // 0x1414c8039: mov rdi, r13
    rdi = v11248;

    // 0x1414c803c: xor rdi, rdx
    rdi = v11250;

    // 0x1414c8043: mov rcx, rdi
    rcx = v11261;

    // 0x1414c804a: mov rsi, rdi
    rsi = v11261;

    // 0x1414c8068: mov rdi, r13
    rdi = v11248;

    // 0x1414c806b: xor rdi, rdx
    rdi = v11309;

    // 0x1414c8072: mov rcx, rdi
    rcx = v11320;

    // 0x1414c8079: mov rax, rdi
    rax = v11320;

    // 0x1414c80a4: mov r8, r13
    r8 = v11248;

    // 0x1414c80a7: xor r8, rdi
    r8 = v11376;

    // 0x1414c80ae: mov rcx, r8
    rcx = v11387;

    // 0x1414c80b5: mov rsi, r8
    rsi = v11387;

    // 0x1414c80d3: mov r8, r13
    r8 = v11248;

    // 0x1414c80d6: xor r8, rdi
    r8 = v11434;

    // 0x1414c80dd: mov rcx, r8
    rcx = v11445;

    // 0x1414c80e4: mov r10, r8
    r10 = v11445;

    // 0x1414c80fb: or rcx, rdx
    rcx = v11369;

    // 0x1414c8117: or rax, rcx
    rax = v11483;

    // 0x1414c813c: mov r12, qword ptr [rbp - 0x40]
    r12 = v3228;

    // 0x1414c816d: mov rax, rsi
    rax = v11618;

    // 0x1414c8173: mov r10, rax
    r10 = v11629;

    // 0x1414c819a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8279;

    // 0x1414c81a4: mov rbx, rsi
    rbx = v11618;

    // 0x1414c81ab: mov rdi, r14
    rdi = v11604;

    // 0x1414c81bc: mov rax, rbx
    rax = v11695;

    // 0x1414c81c2: mov r11, rax
    r11 = v11709;

    // 0x1414c81c9: add r15, rdx
    r15 = v11710;

    // 0x1414c81da: add r15, rax
    r15 = v11730;

    // 0x1414c81dd: add r11, r10
    r11 = v11634;

    // 0x1414c81e0: adc r15, rcx
    r15 = v11654;

    // 0x1414c81ed: mov rax, rsi
    rax = v11618;

    // 0x1414c81f3: mov r10, rax
    r10 = v11762;

    // 0x1414c8219: mov rax, rbx
    rax = v11695;

    // 0x1414c821f: mov rbx, rax
    rbx = v11795;

    // 0x1414c8222: add rdi, rdx
    rdi = v11796;

    // 0x1414c8225: add rdi, r8
    rdi = v11783;

    // 0x1414c8239: add r10, rax
    r10 = v11767;

    // 0x1414c823c: adc rcx, rdi
    rcx = v11824;

    // 0x1414c826e: mov rax, qword ptr [rbp - 0x20]
    rax = v7751;

    // 0x1414c827b: imul rcx, rax
    rcx = v11840;

    // 0x1414c827f: imul r10, rax
    r10 = v11832;

    // 0x1414c8297: mov rax, qword ptr [rbp - 0x18]
    rax = v3177;

    // 0x1414c82ae: mov rax, qword ptr [rbp - 0x38]
    rax = v9340;

    // 0x1414c82bd: mov r8, rax
    r8 = v12005;

    // 0x1414c82d2: mov rax, rsi
    rax = v11618;

    // 0x1414c82de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3282;

    // 0x1414c82e5: mov r9, r12
    r9 = v11570;

    // 0x1414c82f2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8840;

    // 0x1414c82f9: mov r12, qword ptr [rbp - 0x70]
    r12 = v10146;

    // 0x1414c82fd: or rdx, r12
    rdx = t63;

    // 0x1414c8300: or rdx, r8
    rdx = t64;

    // 0x1414c8303: add rax, qword ptr [rbp - 0x248]
    rax = v12033;

    // 0x1414c830a: adc r14, qword ptr [rbp - 0x268]
    r14 = v12046;

    // 0x1414c8311: add rax, rbx
    rax = v12101;

    // 0x1414c8314: adc r14, rdi
    r14 = v12109;

    // 0x1414c831d: imul r14, rdx
    r14 = t65;

    // 0x1414c8321: mul rdx
    rax = t66;
    rdx = t67;

    // 0x1414c8324: add rdx, r14
    rdx = t68;

    // 0x1414c8327: add rax, r11
    rax = t69;

    // 0x1414c832e: adc rdx, r15
    rdx = t70;

    // 0x1414c8338: mov rax, qword ptr [rbp - 0x78]
    rax = v3036;

    // 0x1414c833c: mov rdx, qword ptr [rbp - 0x260]
    rdx = v2958;

    // 0x1414c8343: sub rax, rdx
    rax = t71;

    // 0x1414c8346: imul rax, qword ptr [rbp - 0x28]
    rax = v12208;

    // 0x1414c8355: imul rcx, rdx
    rcx = t72;

    // 0x1414c8359: sub rcx, rax
    rcx = t73;

    // 0x1414c835c: imul rcx, rsi
    rcx = v12226;

    // 0x1414c8360: add rcx, rax
    rcx = t74;

    // 0x1414c836d: imul rsi, rdx
    rsi = t75;

    // 0x1414c8371: lea rax, [rcx + rdx]
    rax = t76;

    // 0x1414c8375: sub rsi, rcx
    rsi = t77;

    // 0x1414c8378: neg rcx
    rcx = t78;

    // 0x1414c837b: imul rcx, qword ptr [rbp - 0x1f8]
    rcx = v12262;

    // 0x1414c8383: add rax, rcx
    rax = t79;

    // 0x1414c8386: sub rsi, rcx
    rsi = t80;

    // 0x1414c8389: imul rsi, r12
    rsi = t81;

    // 0x1414c838d: add rsi, rax
    rsi = t82;

    // 0x1414c83a1: or r11, qword ptr [rbp - 0xf8]
    r11 = v2861;

    // 0x1414c83a8: mov rax, qword ptr [rbp - 0x208]
    rax = v6014;

    // 0x1414c83b8: mov r9, qword ptr [rbp - 0x228]
    r9 = v4106;

    // 0x1414c83e5: or r11, qword ptr [rbp - 0x30]
    r11 = v9949;

    // 0x1414c83e9: or r11, r12
    r11 = t83;

    // 0x1414c83ec: or r11, qword ptr [rbp - 0x90]
    r11 = t84;

    // 0x1414c83fd: imul rax, r11
    rax = t85;

    // 0x1414c8414: mov rdi, r9
    rdi = v12433;

    // 0x1414c8417: xor rdi, rsi
    rdi = v12440;

    // 0x1414c841e: mov rcx, rdi
    rcx = v12451;

    // 0x1414c8425: mov rdx, rdi
    rdx = v12451;

    // 0x1414c8439: add rcx, rax
    rcx = t86;

    // 0x1414c843c: imul rcx, qword ptr [rbp - 0x100]
    rcx = t87;

    // 0x1414c845c: mov rdi, r9
    rdi = v12433;

    // 0x1414c845f: xor rdi, rsi
    rdi = v12516;

    // 0x1414c8466: mov rcx, rdi
    rcx = v12527;

    // 0x1414c846d: mov rax, rdi
    rax = v12527;

    // 0x1414c848b: mov r8, r9
    r8 = v12433;

    // 0x1414c848e: xor r8, rdi
    r8 = v12574;

    // 0x1414c8495: mov rcx, r8
    rcx = v12585;

    // 0x1414c849c: mov rsi, r8
    rsi = v12585;

    // 0x1414c84c7: mov r8, r9
    r8 = v12433;

    // 0x1414c84ca: xor r8, rdx
    r8 = v12641;

    // 0x1414c84d1: mov rcx, r8
    rcx = v12652;

    // 0x1414c84d8: mov rdi, r8
    rdi = v12652;

    // 0x1414c84ef: or rcx, rbx
    rcx = v12616;

    // 0x1414c8509: or rax, rcx
    rax = v12690;

    // 0x1414c850f: mov rcx, qword ptr [rbp - 0x200]
    rcx = v7089;

    // 0x1414c851f: mov rax, qword ptr [rbp - 0x68]
    rax = v7219;

    // 0x1414c8544: mov rdi, rcx
    rdi = v12775;

    // 0x1414c8547: mov r10, rcx
    r10 = v12775;

    // 0x1414c854a: xor rdi, rsi
    rdi = v12784;

    // 0x1414c8551: mov rcx, rdi
    rcx = v12797;

    // 0x1414c8558: mov rax, rdi
    rax = v12797;

    // 0x1414c8573: mov r8, r10
    r8 = v12788;

    // 0x1414c8576: xor r8, rsi
    r8 = v12837;

    // 0x1414c857d: mov rcx, r8
    rcx = v12848;

    // 0x1414c8584: mov rdi, r8
    rdi = v12848;

    // 0x1414c85a2: mov r9, r10
    r9 = v12788;

    // 0x1414c85a5: xor r9, r8
    r9 = v12895;

    // 0x1414c85ac: mov rcx, r9
    rcx = v12906;

    // 0x1414c85b3: mov rsi, r9
    rsi = v12906;

    // 0x1414c85de: xor r10, rdi
    r10 = v12962;

    // 0x1414c85e5: mov rcx, r10
    rcx = v12971;

    // 0x1414c85ec: mov r8, r10
    r8 = v12971;

    // 0x1414c8603: or rcx, rbx
    rcx = v12937;

    // 0x1414c861d: or rax, rcx
    rax = v13009;

    // 0x1414c8623: mov r10, qword ptr [rbp - 0x230]
    r10 = v4922;

    // 0x1414c8657: mov r9, r10
    r9 = v13092;

    // 0x1414c865a: xor r9, r8
    r9 = v13101;

    // 0x1414c8661: mov rcx, r9
    rcx = v13112;

    // 0x1414c8668: mov rdi, r9
    rdi = v13112;

    // 0x1414c867c: mov r14, r10
    r14 = v13092;

    // 0x1414c867f: xor r14, rbx
    r14 = v13141;

    // 0x1414c8686: mov rcx, r14
    rcx = v13152;

    // 0x1414c868d: mov rsi, r14
    rsi = v13152;

    // 0x1414c8694: shr rsi, cl
    rsi = v13167;

    // 0x1414c86bf: mov r9, r10
    r9 = v13092;

    // 0x1414c86c2: xor r9, rdi
    r9 = v13219;

    // 0x1414c86c9: mov rcx, r9
    rcx = v13230;

    // 0x1414c86d0: mov rbx, r9
    rbx = v13230;

    // 0x1414c86d7: shr rbx, cl
    rbx = v13245;

    // 0x1414c86f1: or rdi, r8
    rdi = v13212;

    // 0x1414c86fe: xor r10, r8
    r10 = v13293;

    // 0x1414c8705: mov rcx, r10
    rcx = v13302;

    // 0x1414c870c: mov r9, r10
    r9 = v13302;

    // 0x1414c8731: or rcx, rdi
    rcx = v13286;

    // 0x1414c8737: mov r10, qword ptr [rbp - 0x108]
    r10 = v3859;

    // 0x1414c8761: mov r9, r10
    r9 = v13421;

    // 0x1414c8764: xor r9, r8
    r9 = v13428;

    // 0x1414c876b: mov rcx, r9
    rcx = v13439;

    // 0x1414c8772: mov rdi, r9
    rdi = v13439;

    // 0x1414c8779: shr rdi, cl
    rdi = v13454;

    // 0x1414c8786: mov r14, r10
    r14 = v13421;

    // 0x1414c8789: xor r14, rbx
    r14 = v13468;

    // 0x1414c8790: mov rcx, r14
    rcx = v13479;

    // 0x1414c8797: mov rsi, r14
    rsi = v13479;

    // 0x1414c87c9: mov r9, r10
    r9 = v13421;

    // 0x1414c87cc: xor r9, rdi
    r9 = v13546;

    // 0x1414c87d3: mov rcx, r9
    rcx = v13557;

    // 0x1414c87da: mov rbx, r9
    rbx = v13557;

    // 0x1414c87fb: or rdi, r8
    rdi = v13539;

    // 0x1414c8808: xor r10, r8
    r10 = v13620;

    // 0x1414c880f: mov rcx, r10
    rcx = v13629;

    // 0x1414c8816: mov r9, r10
    r9 = v13629;

    // 0x1414c883c: or rcx, rdi
    rcx = v13613;

    // 0x1414c885e: mov rdi, rsi
    rdi = v13725;

    // 0x1414c8861: xor rdi, rax
    rdi = v13727;

    // 0x1414c8868: mov rcx, rdi
    rcx = v13738;

    // 0x1414c886f: mov r8, rdi
    r8 = v13738;

    // 0x1414c888a: mov r9, rsi
    r9 = v13725;

    // 0x1414c888d: xor r9, rax
    r9 = v13778;

    // 0x1414c8894: mov rcx, r9
    rcx = v13789;

    // 0x1414c889b: mov rdi, r9
    rdi = v13789;

    // 0x1414c88b9: mov r14, rsi
    r14 = v13725;

    // 0x1414c88bc: xor r14, rax
    r14 = v13836;

    // 0x1414c88c3: mov rcx, r14
    rcx = v13847;

    // 0x1414c88ca: mov r9, r14
    r9 = v13847;

    // 0x1414c88d1: shr r9, cl
    r9 = v13862;

    // 0x1414c88f5: xor rsi, r8
    rsi = v13903;

    // 0x1414c88fc: mov rcx, rsi
    rcx = v13912;

    // 0x1414c8903: mov r14, rsi
    r14 = v13912;

    // 0x1414c891a: or rcx, r15
    rcx = v13878;

    // 0x1414c893b: or rsi, rcx
    rsi = v13950;

    // 0x1414c8941: mov r15, rdx
    r15 = v14012;

    // 0x1414c8955: mov r10, qword ptr [rbp - 0x130]
    r10 = v3720;

    // 0x1414c895c: mov rdi, r10
    rdi = v14029;

    // 0x1414c895f: xor rdi, rdx
    rdi = v14027;

    // 0x1414c8966: mov rcx, rdi
    rcx = v14040;

    // 0x1414c896d: mov rsi, rdi
    rsi = v14040;

    // 0x1414c8988: mov r8, r10
    r8 = v14029;

    // 0x1414c898b: xor r8, rdi
    r8 = v14080;

    // 0x1414c8992: mov rcx, r8
    rcx = v14091;

    // 0x1414c8999: mov rdx, r8
    rdx = v14091;

    // 0x1414c89b7: mov r9, r10
    r9 = v14029;

    // 0x1414c89ba: xor r9, r8
    r9 = v14138;

    // 0x1414c89c1: mov rcx, r9
    rcx = v14149;

    // 0x1414c89c8: mov rdi, r9
    rdi = v14149;

    // 0x1414c89f3: mov r9, r10
    r9 = v14029;

    // 0x1414c89f6: xor r9, rsi
    r9 = v14205;

    // 0x1414c89fd: mov rcx, r9
    rcx = v14216;

    // 0x1414c8a04: mov r8, r9
    r8 = v14216;

    // 0x1414c8a0b: shr r8, cl
    r8 = v14231;

    // 0x1414c8a1b: or rcx, r14
    rcx = v14180;

    // 0x1414c8a41: or rdx, rcx
    rdx = v14254;

    // 0x1414c8a48: mov r10, rdi
    r10 = v14318;

    // 0x1414c8a52: mov rcx, qword ptr [rbp - 0x218]
    rcx = v7034;

    // 0x1414c8a6f: mov r9, rdx
    r9 = v14350;

    // 0x1414c8a72: xor r9, rdi
    r9 = v14352;

    // 0x1414c8a79: mov rcx, r9
    rcx = v14363;

    // 0x1414c8a80: mov r8, r9
    r8 = v14363;

    // 0x1414c8a9b: mov rbx, rdx
    rbx = v14350;

    // 0x1414c8a9e: xor rbx, r9
    rbx = v14403;

    // 0x1414c8aa5: mov rcx, rbx
    rcx = v14414;

    // 0x1414c8aac: mov rdi, rbx
    rdi = v14414;

    // 0x1414c8aca: mov r14, rdx
    r14 = v14350;

    // 0x1414c8acd: xor r14, rbx
    r14 = v14461;

    // 0x1414c8ad4: mov rcx, r14
    rcx = v14472;

    // 0x1414c8adb: mov r9, r14
    r9 = v14472;

    // 0x1414c8b06: xor rdx, r8
    rdx = v14528;

    // 0x1414c8b0d: mov rcx, rdx
    rcx = v14537;

    // 0x1414c8b14: mov rbx, rdx
    rbx = v14537;

    // 0x1414c8b2b: or rcx, r15
    rcx = v14503;

    // 0x1414c8b50: or rdi, rcx
    rdi = v14575;

    // 0x1414c8b57: mov r8, rsi
    r8 = v14639;

    // 0x1414c8b61: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5452;

    // 0x1414c8b7e: mov rbx, rsi
    rbx = v14671;

    // 0x1414c8b81: xor rbx, rdi
    rbx = v14673;

    // 0x1414c8b88: mov rcx, rbx
    rcx = v14684;

    // 0x1414c8b8f: mov r9, rbx
    r9 = v14684;

    // 0x1414c8baa: mov r14, rsi
    r14 = v14671;

    // 0x1414c8bad: xor r14, rbx
    r14 = v14724;

    // 0x1414c8bb4: mov rcx, r14
    rcx = v14735;

    // 0x1414c8bbb: mov rdi, r14
    rdi = v14735;

    // 0x1414c8bd9: mov r15, rsi
    r15 = v14671;

    // 0x1414c8bdc: xor r15, r14
    r15 = v14782;

    // 0x1414c8be3: mov rcx, r15
    rcx = v14793;

    // 0x1414c8bea: mov rbx, r15
    rbx = v14793;

    // 0x1414c8c15: xor rsi, r9
    rsi = v14849;

    // 0x1414c8c1c: mov rcx, rsi
    rcx = v14858;

    // 0x1414c8c23: mov r14, rsi
    r14 = v14858;

    // 0x1414c8c3a: or rcx, r12
    rcx = v14824;

    // 0x1414c8c5c: or rsi, rcx
    rsi = v14896;

    // 0x1414c8c6c: mov rcx, qword ptr [rbp - 0x238]
    rcx = v7363;

    // 0x1414c8c89: mov r14, rsi
    r14 = v14981;

    // 0x1414c8c8c: xor r14, rdi
    r14 = v14983;

    // 0x1414c8c93: mov rcx, r14
    rcx = v14994;

    // 0x1414c8c9a: mov r9, r14
    r9 = v14994;

    // 0x1414c8cab: mov r14, rsi
    r14 = v14981;

    // 0x1414c8cae: xor r14, rax
    r14 = v13836;

    // 0x1414c8cb5: mov rcx, r14
    rcx = v15043;

    // 0x1414c8cbc: mov rdi, r14
    rdi = v15043;

    // 0x1414c8cc3: shr rdi, cl
    rdi = v15058;

    // 0x1414c8cda: mov r15, rsi
    r15 = v14981;

    // 0x1414c8cdd: xor r15, r14
    r15 = v15090;

    // 0x1414c8ce4: mov rcx, r15
    rcx = v15101;

    // 0x1414c8ceb: mov rax, r15
    rax = v15101;

    // 0x1414c8d16: xor rsi, r9
    rsi = v15157;

    // 0x1414c8d1d: mov rcx, rsi
    rcx = v15166;

    // 0x1414c8d24: mov r14, rsi
    r14 = v15166;

    // 0x1414c8d3b: or rcx, r12
    rcx = v15132;

    // 0x1414c8d64: or rax, rcx
    rax = v15204;

    // 0x1414c8d70: mov rax, qword ptr [rbp - 0x120]
    rax = v5818;

    // 0x1414c8d90: mov r14, rax
    r14 = v15308;

    // 0x1414c8d93: xor r14, rbx
    r14 = v15310;

    // 0x1414c8d9a: mov rcx, r14
    rcx = v15321;

    // 0x1414c8da1: mov r9, r14
    r9 = v15321;

    // 0x1414c8dc8: mov rbx, rax
    rbx = v15308;

    // 0x1414c8dcb: xor rbx, rsi
    rbx = v15377;

    // 0x1414c8dd2: mov rcx, rbx
    rcx = v15388;

    // 0x1414c8dd9: mov rdx, rbx
    rdx = v15388;

    // 0x1414c8e04: mov rbx, rax
    rbx = v15308;

    // 0x1414c8e07: xor rbx, r9
    rbx = v15444;

    // 0x1414c8e0e: mov rcx, rbx
    rcx = v15455;

    // 0x1414c8e15: mov r14, rbx
    r14 = v15455;

    // 0x1414c8e40: xor rax, rbx
    rax = v15511;

    // 0x1414c8e47: mov rcx, rax
    rcx = v15520;

    // 0x1414c8e4e: mov r14, rax
    r14 = v15520;

    // 0x1414c8e58: or r9, rsi
    r9 = v15437;

    // 0x1414c8e74: or rax, r9
    rax = v15549;

    // 0x1414c8e82: mov rax, qword ptr [rbp - 0x250]
    rax = v7505;

    // 0x1414c8e9f: mov rbx, rax
    rbx = v15625;

    // 0x1414c8ea2: xor rbx, r9
    rbx = v15627;

    // 0x1414c8ea9: mov rcx, rbx
    rcx = v15638;

    // 0x1414c8eb0: mov rsi, rbx
    rsi = v15638;

    // 0x1414c8ec4: mov r15, rax
    r15 = v15625;

    // 0x1414c8ec7: xor r15, r14
    r15 = v15667;

    // 0x1414c8ece: mov rcx, r15
    rcx = v15678;

    // 0x1414c8ed5: mov rdx, r15
    rdx = v15678;

    // 0x1414c8f07: mov rbx, rax
    rbx = v15625;

    // 0x1414c8f0a: xor rbx, rsi
    rbx = v15745;

    // 0x1414c8f11: mov rcx, rbx
    rcx = v15756;

    // 0x1414c8f18: mov r14, rbx
    r14 = v15756;

    // 0x1414c8f39: or rsi, r9
    rsi = v15738;

    // 0x1414c8f46: xor rax, r9
    rax = v15819;

    // 0x1414c8f4d: mov rcx, rax
    rcx = v15828;

    // 0x1414c8f54: mov rbx, rax
    rbx = v15828;

    // 0x1414c8f7a: or rax, rsi
    rax = v15812;

    // 0x1414c8fac: mov r14, rdx
    r14 = v15942;

    // 0x1414c8faf: xor r14, rbx
    r14 = v15944;

    // 0x1414c8fb6: mov rcx, r14
    rcx = v15955;

    // 0x1414c8fbd: mov r9, r14
    r9 = v15955;

    // 0x1414c8fd1: mov r12, rdx
    r12 = v15942;

    // 0x1414c8fd4: xor r12, r15
    r12 = v15984;

    // 0x1414c8fdb: mov rcx, r12
    rcx = v15995;

    // 0x1414c8fe2: mov rsi, r12
    rsi = v15995;

    // 0x1414c9014: mov r14, rdx
    r14 = v15942;

    // 0x1414c9017: xor r14, r9
    r14 = v16062;

    // 0x1414c901e: mov rcx, r14
    rcx = v16073;

    // 0x1414c9025: mov r15, r14
    r15 = v16073;

    // 0x1414c9046: or r9, rbx
    r9 = v16055;

    // 0x1414c9053: xor rdx, rbx
    rdx = v16136;

    // 0x1414c905a: mov rcx, rdx
    rcx = v16145;

    // 0x1414c9061: mov r14, rdx
    r14 = v16145;

    // 0x1414c9085: or rcx, r9
    rcx = v16129;

    // 0x1414c908c: mov rcx, qword ptr [rbp - 0x270]
    rcx = v5635;

    // 0x1414c90a9: mov rbx, rsi
    rbx = v16234;

    // 0x1414c90ac: xor rbx, r9
    rbx = v16236;

    // 0x1414c90b3: mov rcx, rbx
    rcx = v16247;

    // 0x1414c90ba: mov r14, rbx
    r14 = v16247;

    // 0x1414c90dd: mov rbx, rsi
    rbx = v16234;

    // 0x1414c90e0: xor rbx, rax
    rbx = v16303;

    // 0x1414c90e7: mov rcx, rbx
    rcx = v16314;

    // 0x1414c90ee: mov r9, rbx
    r9 = v16314;

    // 0x1414c910c: mov r15, rsi
    r15 = v16234;

    // 0x1414c910f: xor r15, rbx
    r15 = v16361;

    // 0x1414c9116: mov rcx, r15
    rcx = v16372;

    // 0x1414c911d: mov rax, r15
    rax = v16372;

    // 0x1414c9148: xor rsi, r9
    rsi = v16428;

    // 0x1414c914f: mov rcx, rsi
    rcx = v16437;

    // 0x1414c9156: mov rbx, rsi
    rbx = v16437;

    // 0x1414c916d: or rcx, r12
    rcx = v16403;

    // 0x1414c918a: or rax, rcx
    rax = v16475;

    // 0x1414c91b2: mov rbx, rax
    rbx = v16558;

    // 0x1414c91b5: xor rbx, r9
    rbx = v16560;

    // 0x1414c91bc: mov rcx, rbx
    rcx = v16571;

    // 0x1414c91c3: mov rsi, rbx
    rsi = v16571;

    // 0x1414c91d7: mov rdx, rax
    rdx = v16558;

    // 0x1414c91da: xor rdx, r15
    rdx = v16600;

    // 0x1414c91e1: mov rcx, rdx
    rcx = v16611;

    // 0x1414c91e8: mov r12, rdx
    r12 = v16611;

    // 0x1414c921a: mov rbx, rax
    rbx = v16558;

    // 0x1414c921d: xor rbx, r9
    rbx = v16678;

    // 0x1414c9224: mov rcx, rbx
    rcx = v16689;

    // 0x1414c922b: mov r15, rbx
    r15 = v16689;

    // 0x1414c924c: or r9, rdx
    r9 = v16671;

    // 0x1414c9259: xor rax, rdx
    rax = v16752;

    // 0x1414c9260: mov rcx, rax
    rcx = v16761;

    // 0x1414c9267: mov rbx, rax
    rbx = v16761;

    // 0x1414c928b: or rax, r9
    rax = v16745;

    // 0x1414c92ae: mov rbx, rdx
    rbx = v16850;

    // 0x1414c92b1: xor rbx, rax
    rbx = v16852;

    // 0x1414c92b8: mov rcx, rbx
    rcx = v16863;

    // 0x1414c92bf: mov r9, rbx
    r9 = v16863;

    // 0x1414c92e4: mov rbx, rdx
    rbx = v16850;

    // 0x1414c92e7: xor rbx, rdi
    rbx = v16919;

    // 0x1414c92ee: mov rcx, rbx
    rcx = v16930;

    // 0x1414c92f5: mov rax, rbx
    rax = v16930;

    // 0x1414c9313: mov r12, rdx
    r12 = v16850;

    // 0x1414c9316: xor r12, rdi
    r12 = v16977;

    // 0x1414c931d: mov rcx, r12
    rcx = v16988;

    // 0x1414c9324: mov rbx, r12
    rbx = v16988;

    // 0x1414c934f: xor rdx, rdi
    rdx = v17044;

    // 0x1414c9356: mov rcx, rdx
    rcx = v17053;

    // 0x1414c935d: mov r9, rdx
    r9 = v17053;

    // 0x1414c9374: or rcx, rsi
    rcx = v17019;

    // 0x1414c9391: or rax, rcx
    rax = v17091;

    // 0x1414c93a8: mov r9, qword ptr [rbp - 0x280]
    r9 = v6432;

    // 0x1414c93af: mov rsi, r9
    rsi = v17152;

    // 0x1414c93b2: xor rsi, rdx
    rsi = v17150;

    // 0x1414c93b9: mov rcx, rsi
    rcx = v17163;

    // 0x1414c93c0: mov r12, rsi
    r12 = v17163;

    // 0x1414c93de: mov rsi, r9
    rsi = v17152;

    // 0x1414c93e1: xor rsi, rdx
    rsi = v17210;

    // 0x1414c93e8: mov rcx, rsi
    rcx = v17221;

    // 0x1414c93ef: mov rdi, rsi
    rdi = v17221;

    // 0x1414c941a: mov rdi, r9
    rdi = v17152;

    // 0x1414c941d: xor rdi, rsi
    rdi = v17277;

    // 0x1414c9424: mov rcx, rdi
    rcx = v17288;

    // 0x1414c942b: mov r8, rdi
    r8 = v17288;

    // 0x1414c9456: mov r8, r9
    r8 = v17152;

    // 0x1414c9459: xor r8, rdi
    r8 = v17344;

    // 0x1414c9460: mov rcx, r8
    rcx = v17355;

    // 0x1414c9463: mov r9, r8
    r9 = v17355;

    // 0x1414c9471: or rsi, rdx
    rsi = v17270;

    // 0x1414c948b: or rcx, rsi
    rcx = v17384;

    // 0x1414c94b9: mov rsi, rcx
    rsi = v17459;

    // 0x1414c94d2: add rax, rdx
    rax = v17468;

    // 0x1414c950b: add r12, rdi
    r12 = v17508;

    // 0x1414c950e: add rcx, rdi
    rcx = v17512;

    // 0x1414c9511: imul r12, qword ptr [rbp - 0x28]
    r12 = v17516;

    // 0x1414c9519: add rdx, rcx
    rdx = v17524;

    // 0x1414c9529: mov rdi, qword ptr [rbp - 0x298]
    rdi = v3023;

    // 0x1414c9534: add rsi, rcx
    rsi = v17524;

    // 0x1414c9545: add r8, rcx
    r8 = v17524;

    // 0x1414c9548: add rcx, rdi
    rcx = v17524;

    // 0x1414c9554: imul rdx, qword ptr [rbp - 0x10]
    rdx = v17552;

    // 0x1414c956d: add rax, rcx
    rax = v17658;

    // 0x1414c9570: sub rsi, rcx
    rsi = v17642;

    // 0x1414c9573: sub r8, rcx
    r8 = v17650;

    // 0x1414c957b: add rax, rsi
    rax = v17686;

    // 0x1414c957e: sub r8, rsi
    r8 = v17678;

    // 0x1414c9581: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10146;

    // 0x1414c9589: add r8, rax
    r8 = v17690;

    // 0x1414c9593: mov rax, qword ptr [rbp - 0x78]
    rax = v3036;

    // 0x1414c9597: sub rax, rdi
    rax = v17731;

    // 0x1414c959a: imul rax, r11
    rax = t88;

    // 0x1414c959e: add rax, rdi
    rax = v17741;

    // 0x1414c95af: mov rax, qword ptr [rbp - 0x160]
    rax = v3049;

    // 0x1414c95be: add rdx, rax
    rdx = v17766;

    // 0x1414c95d2: mov rax, qword ptr [rbp - 0x168]
    rax = v3062;

    // 0x1414c95e1: add rdx, rax
    rdx = v17797;

    // 0x1414c9606: mov r9, qword ptr [rbp - 0xf8]
    r9 = v12359;

    // 0x1414c960d: mov rdi, r9
    rdi = v17837;

    // 0x1414c9610: xor rdi, rsi
    rdi = v17835;

    // 0x1414c9617: mov rcx, rdi
    rcx = v17848;

    // 0x1414c961e: mov rdx, rdi
    rdx = v17848;

    // 0x1414c9632: mov r12, r9
    r12 = v17837;

    // 0x1414c9635: xor r12, r8
    r12 = v17877;

    // 0x1414c963c: mov rcx, r12
    rcx = v17888;

    // 0x1414c9643: mov rax, r12
    rax = v17888;

    // 0x1414c9675: mov rdi, r9
    rdi = v17837;

    // 0x1414c9678: xor rdi, rdx
    rdi = v17955;

    // 0x1414c967f: mov rcx, rdi
    rcx = v17966;

    // 0x1414c9686: mov r8, rdi
    r8 = v17966;

    // 0x1414c96a7: or rdx, rsi
    rdx = v17948;

    // 0x1414c96b4: mov r8, r9
    r8 = v17837;

    // 0x1414c96b7: xor r8, rsi
    r8 = v18029;

    // 0x1414c96be: mov rcx, r8
    rcx = v18040;

    // 0x1414c96c5: mov rdi, r8
    rdi = v18040;

    // 0x1414c96e6: mov rsi, r11
    rsi = v17828;

    // 0x1414c96fd: or rax, rdx
    rax = v18022;

    // 0x1414c9703: mov rax, qword ptr [rbp - 0x68]
    rax = v7219;

    // 0x1414c971a: mov rsi, rax
    rsi = v18144;

    // 0x1414c971d: xor rsi, rdx
    rsi = v18146;

    // 0x1414c9724: mov rcx, rsi
    rcx = v18157;

    // 0x1414c972b: mov rdi, rsi
    rdi = v18157;

    // 0x1414c9746: mov r8, rax
    r8 = v18144;

    // 0x1414c9749: xor r8, rsi
    r8 = v18197;

    // 0x1414c9750: mov rcx, r8
    rcx = v18208;

    // 0x1414c9757: mov rdx, r8
    rdx = v18208;

    // 0x1414c9782: mov r12, rax
    r12 = v18144;

    // 0x1414c9785: xor r12, rdi
    r12 = v18264;

    // 0x1414c978c: mov rcx, r12
    rcx = v18275;

    // 0x1414c9793: mov r8, r12
    r8 = v18275;

    // 0x1414c97be: xor rax, r8
    rax = v18331;

    // 0x1414c97c5: mov rcx, rax
    rcx = v18340;

    // 0x1414c97cc: mov r12, rax
    r12 = v18340;

    // 0x1414c97d6: or rdi, rsi
    rdi = v18257;

    // 0x1414c97f4: or rax, rdi
    rax = v18369;

    // 0x1414c981d: mov rsi, rdi
    rsi = v18461;

    // 0x1414c9820: xor rsi, r9
    rsi = v18463;

    // 0x1414c9827: mov rcx, rsi
    rcx = v18474;

    // 0x1414c982e: mov rax, rsi
    rax = v18474;

    // 0x1414c9842: mov r12, rdi
    r12 = v18461;

    // 0x1414c9845: xor r12, rdx
    r12 = v18503;

    // 0x1414c984c: mov rcx, r12
    rcx = v18514;

    // 0x1414c9853: mov rbx, r12
    rbx = v18514;

    // 0x1414c9885: mov r9, rdi
    r9 = v18461;

    // 0x1414c9888: xor r9, rdx
    r9 = v18581;

    // 0x1414c988f: mov rcx, r9
    rcx = v18592;

    // 0x1414c9896: mov rbx, r9
    rbx = v18592;

    // 0x1414c98b7: or rdx, rsi
    rdx = v18574;

    // 0x1414c98c4: xor rdi, rsi
    rdi = v18655;

    // 0x1414c98cb: mov rcx, rdi
    rcx = v18664;

    // 0x1414c98d2: mov r9, rdi
    r9 = v18664;

    // 0x1414c98f5: or rcx, rdx
    rcx = v18648;

    // 0x1414c991d: mov rdi, r12
    rdi = v18762;

    // 0x1414c9920: xor rdi, rsi
    rdi = v18764;

    // 0x1414c9927: mov rcx, rdi
    rcx = v18775;

    // 0x1414c992e: mov rdx, rdi
    rdx = v18775;

    // 0x1414c994f: mov rdi, r12
    rdi = v18762;

    // 0x1414c9952: xor rdi, rax
    rdi = v18830;

    // 0x1414c9959: mov rcx, rdi
    rcx = v18841;

    // 0x1414c9960: mov rsi, rdi
    rsi = v18841;

    // 0x1414c997e: mov r9, r12
    r9 = v18762;

    // 0x1414c9981: xor r9, rdi
    r9 = v18888;

    // 0x1414c9988: mov rcx, r9
    rcx = v18899;

    // 0x1414c998f: mov rax, r9
    rax = v18899;

    // 0x1414c99ba: xor r12, rdx
    r12 = v18955;

    // 0x1414c99c1: mov rcx, r12
    rcx = v18964;

    // 0x1414c99c8: mov rdi, r12
    rdi = v18964;

    // 0x1414c99df: or rcx, rbx
    rcx = v18930;

    // 0x1414c99fb: or rax, rcx
    rax = v19002;

    // 0x1414c9a05: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8177;

    // 0x1414c9a1e: mov rax, qword ptr [rbp - 0xb0]
    rax = v14012;

    // 0x1414c9a38: and r8, rax
    r8 = v19106;

    // 0x1414c9a3b: mov rax, qword ptr [rbp - 0x130]
    rax = v14318;

    // 0x1414c9a55: and r8, rax
    r8 = v19139;

    // 0x1414c9a58: mov rax, qword ptr [rbp - 0x108]
    rax = v14639;

    // 0x1414c9a72: and r8, rax
    r8 = v19172;

    // 0x1414c9a8d: mov r11, rdi
    r11 = v19207;

    // 0x1414c9af8: and rax, rdx
    rax = v19370;

    // 0x1414c9b0f: and rsi, rax
    rsi = v19401;

    // 0x1414c9b26: and rdx, rsi
    rdx = v19432;

    // 0x1414c9b53: and rdi, r10
    rdi = v19218;

    // 0x1414c9b5e: mov r8, qword ptr [rbp - 0x140]
    r8 = v7991;

    // 0x1414c9b65: mov r9, qword ptr [rbp - 0x288]
    r9 = v8212;

    // 0x1414c9b74: mov r11, r8
    r11 = v19532;

    // 0x1414c9b7a: mov r9, r11
    r9 = v19536;

    // 0x1414c9b7d: mov rcx, r11
    rcx = v19536;

    // 0x1414c9b87: and r9, r10
    r9 = v19467;

    // 0x1414c9b9f: and rdx, r10
    rdx = v19467;

    // 0x1414c9bb2: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1414c9bb6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10168;

    // 0x1414c9bc1: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10357;

    // 0x1414c9bcd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12166;

    // 0x1414c9c0e: mov rax, r11
    rax = v19555;

    // 0x1414c9c14: mov r15, rax
    r15 = v19729;

    // 0x1414c9c21: mov r14, r11
    r14 = v19555;

    // 0x1414c9c24: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11675;

    // 0x1414c9c44: mov rax, r14
    rax = v19760;

    // 0x1414c9c4a: mov r13, rax
    r13 = v19774;

    // 0x1414c9c4d: add rdx, rsi
    rdx = v19766;

    // 0x1414c9c50: mov rsi, r9
    rsi = v19712;

    // 0x1414c9c5b: add r8, rdx
    r8 = v19781;

    // 0x1414c9c5e: add r13, r15
    r13 = v19734;

    // 0x1414c9c61: adc r8, r10
    r8 = v19748;

    // 0x1414c9c6e: mov rax, r11
    rax = v19555;

    // 0x1414c9c74: mov rcx, rax
    rcx = v19827;

    // 0x1414c9cab: mov rax, r14
    rax = v19760;

    // 0x1414c9cb8: add rdx, rdi
    rdx = v19873;

    // 0x1414c9cbf: add rsi, rdx
    rsi = v19897;

    // 0x1414c9cc2: add rcx, rax
    rcx = v19832;

    // 0x1414c9cc5: adc r15, rsi
    r15 = v19863;

    // 0x1414c9cc8: mov rax, qword ptr [rbp - 0x20]
    rax = v11911;

    // 0x1414c9ccc: imul r15, rax
    r15 = v19925;

    // 0x1414c9cd0: imul rcx, rax
    rcx = v19917;

    // 0x1414c9cda: mov rax, qword ptr [rbp - 0xa8]
    rax = v12185;

    // 0x1414c9cf0: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3088;

    // 0x1414c9d08: mov r10, rax
    r10 = v19982;

    // 0x1414c9d0b: add rdx, rdi
    rdx = v19976;

    // 0x1414c9d0e: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v3075;

    // 0x1414c9d19: add r12, rdx
    r12 = v19989;

    // 0x1414c9d26: mov rax, r11
    rax = v19555;

    // 0x1414c9d2c: mov rbx, rax
    rbx = v20015;

    // 0x1414c9d3a: add rbx, qword ptr [rbp - 0xe0]
    rbx = v20020;

    // 0x1414c9d41: adc r9, rsi
    r9 = v20034;

    // 0x1414c9d44: add r10, rbx
    r10 = v20042;

    // 0x1414c9d47: adc r12, r9
    r12 = v20050;

    // 0x1414c9d4a: mov rdi, rcx
    rdi = v19939;

    // 0x1414c9d5a: mov rax, qword ptr [rbp - 0x10]
    rax = v8840;

    // 0x1414c9d62: imul r10, rax
    r10 = v20103;

    // 0x1414c9d6c: mov r11, rbx
    r11 = v20042;

    // 0x1414c9d6f: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3088;

    // 0x1414c9d76: add r11, rcx
    r11 = v20129;

    // 0x1414c9d79: mov rdx, r9
    rdx = v20050;

    // 0x1414c9d7c: adc rdx, r14
    rdx = v20141;

    // 0x1414c9d7f: mov rax, qword ptr [rbp - 0x18]
    rax = v12294;

    // 0x1414c9d83: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1414c9d94: sbb rdx, r12
    rdx = v20174;

    // 0x1414c9d9b: mov rsi, rdx
    rsi = v20190;

    // 0x1414c9d9e: mov rax, qword ptr [rbp - 0x38]
    rax = v12005;

    // 0x1414c9da6: mov r14, r11
    r14 = v20182;

    // 0x1414c9dad: add r13, r14
    r13 = v20219;

    // 0x1414c9dbd: mov rax, rcx
    rax = v20131;

    // 0x1414c9dd1: add rdx, rdi
    rdx = v20243;

    // 0x1414c9dd4: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3075;

    // 0x1414c9ddf: add rdi, rdx
    rdi = v20254;

    // 0x1414c9de2: add rax, rbx
    rax = v20042;

    // 0x1414c9de5: adc rdi, r9
    rdi = v20050;

    // 0x1414c9de8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12490;

    // 0x1414c9def: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1414c9e04: mov rdx, qword ptr [rbp - 0x148]
    rdx = v17712;

    // 0x1414c9e15: sbb rdi, r12
    rdi = v20315;

    // 0x1414c9e18: sub rax, r14
    rax = v20336;

    // 0x1414c9e1b: sbb rdi, rsi
    rdi = v20344;

    // 0x1414c9e1e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12058;

    // 0x1414c9e2d: add r13, rax
    r13 = v20374;

    // 0x1414c9e33: sub r11, r14
    r11 = v20182;

    // 0x1414c9e36: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20190;

    // 0x1414c9e3a: sbb rcx, rsi
    rcx = v20402;

    // 0x1414c9e3d: sub r11, rax
    r11 = v20394;

    // 0x1414c9e40: sbb rcx, rdi
    rcx = v20404;

    // 0x1414c9e43: mov r9, qword ptr [rbp - 0x70]
    r9 = v10146;

    // 0x1414c9e4f: add r11, r13
    r11 = v20378;

    // 0x1414c9e5d: mov rax, qword ptr [rbp - 0x40]
    rax = v3228;

    // 0x1414c9e65: mov rcx, rax
    rcx = v20485;

    // 0x1414c9e68: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v3101;

    // 0x1414c9e6f: mov rax, rdx
    rax = v20495;

    // 0x1414c9e72: and rax, 0xffffffffffffff00
    rax = t89;

    // 0x1414c9e7c: or r15, rax
    r15 = t90;

    // 0x1414c9e89: imul rax, r15
    rax = t91;

    // 0x1414c9e8d: sub rax, rdx
    rax = t92;

    // 0x1414c9e98: sub r15, rdx
    r15 = t93;

    // 0x1414c9ea5: imul rcx, rdx
    rcx = t94;

    // 0x1414c9ea9: mov rdi, rdx
    rdi = v20495;

    // 0x1414c9eb6: imul rdx, rdi
    rdx = t95;

    // 0x1414c9ec4: imul rsi, rdi
    rsi = t96;

    // 0x1414c9ec8: add rdi, rax
    rdi = v20547;

    // 0x1414c9ecb: sub r15, rax
    r15 = v20533;

    // 0x1414c9ece: imul r15, qword ptr [rbp - 0x28]
    r15 = v20569;

    // 0x1414c9ed3: add rax, r15
    rax = v20577;

    // 0x1414c9ed6: sub rcx, rax
    rcx = t97;

    // 0x1414c9ed9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v20589;

    // 0x1414c9ede: add rax, rcx
    rax = t98;

    // 0x1414c9ee1: sub rdx, rax
    rdx = t99;

    // 0x1414c9ee4: sub rsi, rax
    rsi = t100;

    // 0x1414c9ee7: neg rax
    rax = t101;

    // 0x1414c9eea: imul rax, qword ptr [rbp - 0x90]
    rax = v20625;

    // 0x1414c9ef2: add r15, rdi
    r15 = t102;

    // 0x1414c9ef5: add r15, rcx
    r15 = t103;

    // 0x1414c9ef8: sub rdx, rax
    rdx = t104;

    // 0x1414c9efb: sub rsi, rax
    rsi = t105;

    // 0x1414c9efe: add r15, rax
    r15 = t106;

    // 0x1414c9f01: imul rdx, qword ptr [rbp - 0x30]
    rdx = v20653;

    // 0x1414c9f06: sub rsi, rdx
    rsi = t107;

    // 0x1414c9f09: add r15, rdx
    r15 = t108;

    // 0x1414c9f0c: imul rsi, r9
    rsi = t109;

    // 0x1414c9f10: add r15, rsi
    r15 = t110;

    // 0x1414c9f1d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3197;

    // 0x1414c9f32: mov rax, rsi
    rax = v20711;

    // 0x1414c9f38: mov r10, rax
    r10 = v20721;

    // 0x1414c9f3b: mov r11, rdx
    r11 = v20722;

    // 0x1414c9f3e: add r11, rcx
    r11 = v20713;

    // 0x1414c9f41: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11675;

    // 0x1414c9f61: mov rax, rdi
    rax = v20740;

    // 0x1414c9f67: mov rbx, rdx
    rbx = v20755;

    // 0x1414c9f6a: add rbx, rcx
    rbx = v20746;

    // 0x1414c9f6d: add rax, r10
    rax = v20726;

    // 0x1414c9f70: mov r9, rax
    r9 = v20769;

    // 0x1414c9f80: mov rax, rsi
    rax = v20711;

    // 0x1414c9f86: mov r8, rax
    r8 = v20791;

    // 0x1414c9f89: mov r10, rdx
    r10 = v20792;

    // 0x1414c9f8c: mov rax, qword ptr [rbp - 0x78]
    rax = v17745;

    // 0x1414c9f90: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1414c9fa5: mov rax, rdi
    rax = v20740;

    // 0x1414c9faf: mov r14, rdx
    r14 = v20820;

    // 0x1414c9fc0: add r14, rcx
    r14 = v20839;

    // 0x1414c9fd1: add r10, rdi
    r10 = v20853;

    // 0x1414c9fd4: add r8, rax
    r8 = v20819;

    // 0x1414c9fda: mov rax, qword ptr [rbp - 0x20]
    rax = v11911;

    // 0x1414c9fea: add r9, r8
    r9 = v20887;

    // 0x1414c9fed: mov r13, r9
    r13 = v20902;

    // 0x1414c9ffd: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3127;

    // 0x1414ca004: mov rax, rcx
    rax = v20922;

    // 0x1414ca00a: mov r9, rax
    r9 = v20926;

    // 0x1414ca01b: add rdx, rax
    rdx = v20935;

    // 0x1414ca01e: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3114;

    // 0x1414ca029: add r12, rdx
    r12 = v20939;

    // 0x1414ca036: mov rax, rsi
    rax = v20711;

    // 0x1414ca03c: mov r11, rax
    r11 = v20965;

    // 0x1414ca03f: mov rsi, rdx
    rsi = v20966;

    // 0x1414ca042: add rsi, rdi
    rsi = v20853;

    // 0x1414ca045: add r11, qword ptr [rbp - 0x78]
    r11 = v20819;

    // 0x1414ca04c: add r9, r11
    r9 = v20982;

    // 0x1414ca052: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20887;

    // 0x1414ca056: sub r9, rdx
    r9 = v20998;

    // 0x1414ca059: sbb r12, r10
    r12 = v21006;

    // 0x1414ca05c: mov rax, qword ptr [rbp - 0x10]
    rax = v8840;

    // 0x1414ca068: add r13, r9
    r13 = v21038;

    // 0x1414ca06e: mov r14, r11
    r14 = v20982;

    // 0x1414ca071: add r14, rcx
    r14 = v20922;

    // 0x1414ca074: mov rdi, rsi
    rdi = v20990;

    // 0x1414ca07a: mov rax, qword ptr [rbp - 0x88]
    rax = v17776;

    // 0x1414ca081: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x1414ca08c: sub r14, rdx
    r14 = v21060;

    // 0x1414ca08f: sbb rdi, r10
    rdi = v21070;

    // 0x1414ca092: mov rax, qword ptr [rbp - 0x168]
    rax = v17807;

    // 0x1414ca0a0: sub r14, r9
    r14 = v21093;

    // 0x1414ca0a3: sbb rdi, r12
    rdi = v21101;

    // 0x1414ca0a6: mov r8, rdi
    r8 = v21130;

    // 0x1414ca0a9: mov rax, qword ptr [rbp - 0x38]
    rax = v12005;

    // 0x1414ca0b9: add r13, rax
    r13 = v21146;

    // 0x1414ca0cd: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3127;

    // 0x1414ca0e5: add rdx, rcx
    rdx = v21192;

    // 0x1414ca0e8: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3114;

    // 0x1414ca0fd: add rcx, rdx
    rcx = v21203;

    // 0x1414ca100: add rax, r11
    rax = v20982;

    // 0x1414ca106: mov rdx, qword ptr [rbp - 0x48]
    rdx = v20438;

    // 0x1414ca10a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1414ca115: sub rax, qword ptr [rbp - 0x40]
    rax = v21227;

    // 0x1414ca119: sbb rcx, r10
    rcx = v21235;

    // 0x1414ca11c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20457;

    // 0x1414ca127: sub rax, r9
    rax = v21258;

    // 0x1414ca12a: sbb rcx, r12
    rcx = v21266;

    // 0x1414ca12d: mov r9, qword ptr [rbp - 0x38]
    r9 = v21146;

    // 0x1414ca131: sub rax, r9
    rax = v21287;

    // 0x1414ca134: sbb rcx, r8
    rcx = v21295;

    // 0x1414ca137: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12058;

    // 0x1414ca146: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21161;

    // 0x1414ca14a: add rdx, rax
    rdx = v21327;

    // 0x1414ca157: sub r14, r9
    r14 = v21122;

    // 0x1414ca15a: sbb rdi, r8
    rdi = v21130;

    // 0x1414ca15d: sub r14, rax
    r14 = v21360;

    // 0x1414ca160: sbb rdi, rcx
    rdi = v21368;

    // 0x1414ca163: mov r11, qword ptr [rbp - 0x70]
    r11 = v10146;

    // 0x1414ca16f: add r14, rdx
    r14 = v21333;

    // 0x1414ca175: mov r12, rsi
    r12 = v21245;

    // 0x1414ca197: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8666;

    // 0x1414ca1ac: sub rax, rcx
    rax = v21458;

    // 0x1414ca1af: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8840;

    // 0x1414ca1b3: imul rax, rbx
    rax = v21460;

    // 0x1414ca1b7: add rax, rcx
    rax = v21470;

    // 0x1414ca1ba: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9140;

    // 0x1414ca1d1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9294;

    // 0x1414ca1d8: imul rcx, r8
    rcx = v21494;

    // 0x1414ca1ec: mov r10, qword ptr [rbp - 0x30]
    r10 = v9949;

    // 0x1414ca1f0: imul rsi, r10
    rsi = v21518;

    // 0x1414ca1f4: mov rdx, qword ptr [rbp - 0x290]
    rdx = v10033;

    // 0x1414ca1fb: sub rdx, rax
    rdx = t111;

    // 0x1414ca1fe: sub rdx, rcx
    rdx = t112;

    // 0x1414ca201: sub rdx, rsi
    rdx = t113;

    // 0x1414ca204: mov r9, rdx
    r9 = v21550;

    // 0x1414ca211: add rdx, r9
    rdx = t114;

    // 0x1414ca22e: imul rdx, r11
    rdx = t115;

    // 0x1414ca232: add rcx, rdx
    rcx = t116;

    // 0x1414ca263: add rcx, rdx
    rcx = v21639;

    // 0x1414ca266: imul rcx, qword ptr [rbp - 0x28]
    rcx = v21641;

    // 0x1414ca27b: imul rsi, rbx
    rsi = v21663;

    // 0x1414ca28f: imul rdi, r8
    rdi = v21685;

    // 0x1414ca2ab: sub rdx, r8
    rdx = v21697;

    // 0x1414ca2bb: imul r9, r10
    r9 = v21729;

    // 0x1414ca2cf: imul r10, r11
    r10 = t117;

    // 0x1414ca2d3: add rax, qword ptr [rbp - 0x1e8]
    rax = v2997;

    // 0x1414ca2e3: add rax, r8
    rax = v21787;

    // 0x1414ca2e9: add rax, r10
    rax = t118;

    // 0x1414ca2ec: add rax, qword ptr [rbp - 0xc8]
    rax = t119;

    // 0x1414ca2fd: add rcx, rax
    rcx = t120;

    // 0x1414ca307: pop rbp
    rbp = v2057;

    // 0x1419e1e59: mov rbp, rsp
    rbp = v21850;

    // 0x1419e1e5c: sub rsp, 0x198
    rsp = 0x7fff001fec98;

    // 0x1419e1e63: mov rax, qword ptr [r12]
    rax = v19638;

    // 0x1419e1e6e: mov rax, qword ptr [r12 + 8]
    rax = v19651;

    // 0x1419e1e77: mov rax, qword ptr [r12 + 0x30]
    rax = v20151;

    // 0x1419e1e8c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v20701;

    // 0x1419e1ea5: imul rax, rdx
    rax = t121;

    // 0x1419e1eb3: imul rcx, rdx
    rcx = t122;

    // 0x1419e1ebe: add rcx, r9
    rcx = t123;

    // 0x1419e1ec1: mov r14, qword ptr [r12 + 0x198]
    r14 = v21608;

    // 0x1419e1ed8: setb dil
    rdi = t124;

    // 0x1419e1ef5: seta sil
    rsi = t125;

    // 0x1419e1efd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1419e1f09: imul rcx, rsi
    rcx = t126;

    // 0x1419e1f0d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1419e1f23: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419e1f2f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1419e1f3e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v20323;

    // 0x1419e1f4a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v20800;

    // 0x1419e1f59: mov rsi, qword ptr [r12 + 0x108]
    rsi = v21078;

    // 0x1419e1f68: mov rsi, qword ptr [r12 + 0x128]
    rsi = v21109;

    // 0x1419e1f77: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1419e1f86: mov rsi, qword ptr [r12 + 0x160]
    rsi = v21243;

    // 0x1419e1f95: mov rsi, qword ptr [r12 + 0x168]
    rsi = v21274;

    // 0x1419e1fa4: mov rsi, qword ptr [r12 + 0x178]
    rsi = v21402;

    // 0x1419e1fb3: mov rsi, qword ptr [r12 + 0x180]
    rsi = v21410;

    // 0x1419e1fd5: seta cl
    rcx = t127;

    // 0x1419e1fd8: mov r8, rcx
    r8 = v22219;

    // 0x1419e1fdb: mov rcx, rdx
    rcx = v22070;

    // 0x1419e1feb: xor rsi, r14
    rsi = t128;

    // 0x1419e1fee: add rcx, rsi
    rcx = t129;

    // 0x1419e1ffb: add rax, rcx
    rax = t130;

    // 0x1419e1ffe: add rsi, rdx
    rsi = t131;

    // 0x1419e2001: neg rsi
    rsi = t132;

    // 0x1419e2004: lea rcx, [rsi + rbp]
    rcx = t133;

    // 0x1419e2008: add rcx, -0xa8
    rcx = t134;

    // 0x1419e2019: add rdi, rcx
    rdi = t135;

    // 0x1419e201c: mov rcx, rax
    rcx = v22252;

    // 0x1419e201f: imul rcx, r8
    rcx = t136;

    // 0x1419e2023: mov rdx, r8
    rdx = v22221;

    // 0x1419e2039: mov r8, rcx
    r8 = v22315;

    // 0x1419e203c: mov r10, rcx
    r10 = v22315;

    // 0x1419e203f: xor r8, rsi
    r8 = v22317;

    // 0x1419e2046: mov rcx, r8
    rcx = v22330;

    // 0x1419e204d: mov r9, r8
    r9 = v22330;

    // 0x1419e205a: mov rbx, r9
    rbx = v22359;

    // 0x1419e2067: mov r9, r10
    r9 = v22321;

    // 0x1419e206a: mov r15, r10
    r15 = v22321;

    // 0x1419e206d: xor r9, r8
    r9 = v22368;

    // 0x1419e2074: mov rcx, r9
    rcx = v22381;

    // 0x1419e207b: mov r10, r9
    r10 = v22381;

    // 0x1419e2093: mov r13, rbx
    r13 = v22410;

    // 0x1419e20b8: mov r8, r15
    r8 = v22372;

    // 0x1419e20c2: xor r8, rsi
    r8 = v22462;

    // 0x1419e20c9: mov rcx, r8
    rcx = v22484;

    // 0x1419e20d0: mov r9, r8
    r9 = v22484;

    // 0x1419e210e: mov r8, r15
    r8 = v22372;

    // 0x1419e2111: xor r8, rsi
    r8 = v22570;

    // 0x1419e2118: mov rcx, r8
    rcx = v22581;

    // 0x1419e211f: mov r9, r8
    r9 = v22581;

    // 0x1419e2159: and r8d, ecx
    r8 = 0x0;

    // 0x1419e2166: mov r10, r11
    r10 = v22200;

    // 0x1419e2169: xor r10, rsi
    r10 = v22676;

    // 0x1419e2170: mov rcx, r10
    rcx = v22687;

    // 0x1419e2177: mov r9, r10
    r9 = v22687;

    // 0x1419e2185: add rdi, rax
    rdi = v22252;

    // 0x1419e2199: mov r10, r11
    r10 = v22200;

    // 0x1419e219c: mov r15, r11
    r15 = v22200;

    // 0x1419e219f: xor r10, rax
    r10 = v22739;

    // 0x1419e21a6: mov rcx, r10
    rcx = v22752;

    // 0x1419e21ad: mov rsi, r10
    rsi = v22752;

    // 0x1419e21ba: imul rsi, rax
    rsi = 0xe282e1ece6663a8a;

    // 0x1419e21cb: mov rbx, r15
    rbx = v22743;

    // 0x1419e21d2: xor rbx, r11
    rbx = v22799;

    // 0x1419e21d9: mov rcx, rbx
    rcx = v22821;

    // 0x1419e21e0: mov rax, rbx
    rax = v22821;

    // 0x1419e21f4: xor r10, r9
    r10 = 0x0;

    // 0x1419e220b: mov r11, r15
    r11 = v22743;

    // 0x1419e220e: xor r11, r9
    r11 = v22877;

    // 0x1419e2215: mov rcx, r11
    rcx = v22888;

    // 0x1419e221c: mov rbx, r11
    rbx = v22888;

    // 0x1419e223a: imul rdi, rdx
    rdi = t137;

    // 0x1419e223e: mov r11d, r14d
    r11 = t138;

    // 0x1419e2241: xor r11b, 0x39
    r11 = t139;

    // 0x1419e2245: add r11b, 0x57
    r11 = t140;

    // 0x1419e2249: lea rdx, [rbp - 0xa8]
    rdx = 0x7fff001fed88;

    // 0x1419e2250: mov r12, qword ptr [rbp - 0x48]
    r12 = v22083;

    // 0x1419e2254: mov r9, r12
    r9 = v22961;

    // 0x1419e2257: sub r9, rdx
    r9 = 0xffff8000ffe01278;

    // 0x1419e227b: or r15, r10
    r15 = v22852;

    // 0x1419e227e: lea r13, [rbp - 0x198]
    r13 = 0x7fff001fec98;

    // 0x1419e2289: sete bl
    rbx = 0x1;

    // 0x1419e228c: setne al
    rax = 0x0;

    // 0x1419e2292: and ecx, ebx
    rcx = 0x1;

    // 0x1403bf0ae: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf0b3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x1403bf0bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422e1f1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422e1f30: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414c66ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414c66fc: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x1d;
    *(uint8_t*)0x7fff001fec56 = 0x3a;
    *(uint8_t*)0x7fff001fec55 = 0x27;
    *(uint8_t*)0x7fff001fec54 = 0xd9;
    *(uint8_t*)0x7fff001fec53 = 0xb8;
    *(uint8_t*)0x7fff001fec52 = 0xb;
    *(uint8_t*)0x7fff001fec51 = 0x79;
    *(uint64_t*)0x7fff001fec50 = v2792;

    // 0x1414c6708: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t225;
    *(uint8_t*)0x7fff001feda6 = t226;
    *(uint8_t*)0x7fff001feda5 = t227;
    *(uint8_t*)0x7fff001feda4 = t228;
    *(uint8_t*)0x7fff001feda3 = t229;
    *(uint8_t*)0x7fff001feda2 = t230;
    *(uint8_t*)0x7fff001feda1 = t231;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1414c6714: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2818;

    // 0x1414c6744: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x544e1ccf41a2ab2d;

    // 0x1414c674b: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2861;

    // 0x1414c675e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x544e1ccf41a2ab2e;

    // 0x1414c678a: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v2925;

    // 0x1414c67a0: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = t232;
    *(uint8_t*)0x7fff001febd6 = t233;
    *(uint8_t*)0x7fff001febd5 = t234;
    *(uint8_t*)0x7fff001febd4 = t235;
    *(uint8_t*)0x7fff001febd3 = t236;
    *(uint8_t*)0x7fff001febd2 = t237;
    *(uint8_t*)0x7fff001febd1 = t238;
    *(uint64_t*)0x7fff001febd0 = v2958;

    // 0x1414c67ac: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v2971;

    // 0x1414c67b8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t239;
    *(uint8_t*)0x7fff001fedc6 = t240;
    *(uint8_t*)0x7fff001fedc5 = t241;
    *(uint8_t*)0x7fff001fedc4 = t242;
    *(uint8_t*)0x7fff001fedc3 = t243;
    *(uint8_t*)0x7fff001fedc2 = t244;
    *(uint8_t*)0x7fff001fedc1 = t245;
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x1414c67c4: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v2997;

    // 0x1414c67d3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t246;
    *(uint8_t*)0x7fff001fed36 = t247;
    *(uint8_t*)0x7fff001fed35 = t248;
    *(uint8_t*)0x7fff001fed34 = t249;
    *(uint8_t*)0x7fff001fed33 = t250;
    *(uint8_t*)0x7fff001fed32 = t251;
    *(uint8_t*)0x7fff001fed31 = t252;
    *(uint64_t*)0x7fff001fed30 = v3010;

    // 0x1414c67e2: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3023;

    // 0x1414c67f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t253;
    *(uint8_t*)0x7fff001fedbe = t254;
    *(uint8_t*)0x7fff001fedbd = t255;
    *(uint8_t*)0x7fff001fedbc = t256;
    *(uint8_t*)0x7fff001fedbb = t257;
    *(uint8_t*)0x7fff001fedba = t258;
    *(uint8_t*)0x7fff001fedb9 = t259;
    *(uint64_t*)0x7fff001fedb8 = v3036;

    // 0x1414c67fd: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v3049;

    // 0x1414c680c: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v3062;

    // 0x1414c681b: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3075;

    // 0x1414c682a: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3088;

    // 0x1414c6839: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = t260;
    *(uint8_t*)0x7fff001feb96 = t261;
    *(uint8_t*)0x7fff001feb95 = t262;
    *(uint8_t*)0x7fff001feb94 = t263;
    *(uint8_t*)0x7fff001feb93 = t264;
    *(uint8_t*)0x7fff001feb92 = t265;
    *(uint8_t*)0x7fff001feb91 = t266;
    *(uint64_t*)0x7fff001feb90 = v3101;

    // 0x1414c6848: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3114;

    // 0x1414c6857: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3127;

    // 0x1414c68a7: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v3197;

    // 0x1414c68e2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3177;

    // 0x1414c68f3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x2bdf81cae20b275a;

    // 0x1414c68fd: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3282;

    // 0x1414c6934: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3355;

    // 0x1414c697e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3228;

    // 0x1414c699c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3459;

    // 0x1414c69b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3482;

    // 0x1414c69c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3506;

    // 0x1414c6a1a: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6a21: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6a45: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3720;

    // 0x1414c6a52: mov dword ptr [rbp - 0x148], ecx
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1414c6a58: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6a5e: cmp sil, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6a79: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3541;

    // 0x1414c6a9b: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3859;

    // 0x1414c6ab0: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3530;

    // 0x1414c6ad1: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1414c6ae7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3988;

    // 0x1414c6af2: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6afd: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1414c6b00: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6b0a: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1414c6b3a: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4106;

    // 0x1414c6b77: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6b7d: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6b87: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1414c6c09: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6c0f: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1414c6c1f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4273;

    // 0x1414c6c4e: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v4380;

    // 0x1414c6c5f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6c66: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1414c6ca6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6cac: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414c6ce1: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6ce7: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6d23: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4774;

    // 0x1414c6d3b: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6d47: mov dword ptr [rbp - 0x1b8], ebx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1414c6d4d: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6d55: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1414c6d86: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4922;

    // 0x1414c6dac: mov dword ptr [rbp - 0x158], edx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1414c6dbc: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1414c6dce: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1414c6dda: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6de5: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1414c6de8: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6df0: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1414c6e24: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6e31: mov dword ptr [rbp - 0x1b0], ebx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1414c6e37: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6e42: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1414c6e9e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5362;

    // 0x1414c6eb4: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v5398;

    // 0x1414c6ebb: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6ec0: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6ece: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5452;

    // 0x1414c6f2e: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6f37: mov qword ptr [rbp - 0x278], rbx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5601;

    // 0x1414c6f3e: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6f45: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v5635;

    // 0x1414c6fa0: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c6fa9: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5784;

    // 0x1414c6fb0: cmp r14b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c6fb8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5818;

    // 0x1414c7007: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1414c7017: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1414c7026: cmp r13b, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c702e: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5980;

    // 0x1414c7035: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c703d: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6014;

    // 0x1414c70b3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6148;

    // 0x1414c70c3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c70cc: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x1;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x1414c7111: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7117: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1414c7127: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c7132: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7172: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v6432;

    // 0x1414c7189: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1414c718f: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7198: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c71a2: mov dword ptr [rbp - 0x194], ecx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1414c71ec: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c71f5: mov dword ptr [rbp - 0x1a8], ebx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1414c71fb: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c720a: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1414c7250: mov dword ptr [rbp - 0x19c], r12d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1414c7257: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c725d: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c726d: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1414c72b0: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c72b9: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6991;

    // 0x1414c72c0: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c72d5: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7034;

    // 0x1414c72fc: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7089;

    // 0x1414c732d: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1414c7330: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7336: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c734d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7219;

    // 0x1414c7388: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7302;

    // 0x1414c738f: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c739b: cmp r9b, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c73b4: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v7363;

    // 0x1414c73f5: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v7453;

    // 0x1414c73fc: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7408: cmp r9b, al
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414c7414: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v7505;

    // 0x1414c7496: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c74da: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c74e0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7751;

    // 0x1414c751f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7525: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x1;

    // 0x1414c7568: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c756f: mov dword ptr [rbp - 0x18c], r12d
    *(uint32_t*)0x7fff001feca4 = 0x1;

    // 0x1414c75bd: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7991;

    // 0x1414c763c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8157;

    // 0x1414c7648: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8177;

    // 0x1414c7665: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x2a;
    *(uint8_t*)0x7fff001febae = 0x63;
    *(uint8_t*)0x7fff001febad = 0x5f;
    *(uint8_t*)0x7fff001febac = 0x90;
    *(uint8_t*)0x7fff001febab = 0x2c;
    *(uint8_t*)0x7fff001febaa = 0x55;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8212;

    // 0x1414c766f: mov qword ptr [rbp - 0x158], r14
    *(uint64_t*)0x7fff001fecd8 = v8227;

    // 0x1414c7692: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2a58a41b1d513d98;

    // 0x1414c7698: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8279;

    // 0x1414c76d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7375bee83a968841;

    // 0x1414c76dc: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414c7721: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2205d64cc100e36e;

    // 0x1414c772a: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1414c77e0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8666;

    // 0x1414c7870: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8840;

    // 0x1414c7894: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c789a: mov dword ptr [rbp - 0x188], eax
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x1414c78db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c78e1: mov dword ptr [rbp - 0x184], edx
    *(uint32_t*)0x7fff001fecac = 0x1;

    // 0x1414c792b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c7931: mov dword ptr [rbp - 0x17c], edx
    *(uint32_t*)0x7fff001fecb4 = 0x1;

    // 0x1414c7966: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9140;

    // 0x1414c79e7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9294;

    // 0x1414c7a01: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf638d5c36303fc2e;

    // 0x1414c7a07: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9340;

    // 0x1414c7a46: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf946c736f2fa854b;

    // 0x1414c7a4c: mov dword ptr [rbp - 0x178], edx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1414c7a97: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x28cc36117b7b6682;

    // 0x1414c7a9f: mov dword ptr [rbp - 0x174], eax
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1414c7af0: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9633;

    // 0x1414c7c11: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v9949;

    // 0x1414c7c4b: mov qword ptr [rbp - 0x290], r14
    *(uint8_t*)0x7fff001feba7 = t267;
    *(uint8_t*)0x7fff001feba6 = t268;
    *(uint8_t*)0x7fff001feba5 = t269;
    *(uint8_t*)0x7fff001feba4 = t270;
    *(uint8_t*)0x7fff001feba3 = t271;
    *(uint8_t*)0x7fff001feba2 = t272;
    *(uint8_t*)0x7fff001feba1 = t273;
    *(uint64_t*)0x7fff001feba0 = v10033;

    // 0x1414c7c8e: and r8d, r15d
    *(bytes<0>*)<sym> = t274;

    // 0x1414c7c95: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t275;
    *(uint8_t*)0x7fff001fedc6 = t276;
    *(uint8_t*)0x7fff001fedc5 = t277;
    *(uint8_t*)0x7fff001fedc4 = t278;
    *(uint8_t*)0x7fff001fedc3 = t279;
    *(uint8_t*)0x7fff001fedc2 = t280;
    *(uint8_t*)0x7fff001fedc1 = t281;
    *(uint64_t*)0x7fff001fedc0 = v10146;

    // 0x1414c7c9c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v10168;

    // 0x1414c7cf5: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v10258;

    // 0x1414c7d02: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10278;

    // 0x1414c7d3e: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t289;
    *(uint8_t*)0x7fff001fecfe = t290;
    *(uint8_t*)0x7fff001fecfd = t291;
    *(uint8_t*)0x7fff001fecfc = t292;
    *(uint8_t*)0x7fff001fecfb = t293;
    *(uint8_t*)0x7fff001fecfa = t294;
    *(uint8_t*)0x7fff001fecf9 = t295;
    *(uint64_t*)0x7fff001fecf8 = v10357;

    // 0x1414c7e93: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10678;

    // 0x1414c812b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v11549;

    // 0x1414c81a0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v11675;

    // 0x1414c8277: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11911;

    // 0x1414c82c0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12005;

    // 0x1414c82eb: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v12058;

    // 0x1414c832a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t296;
    *(uint8_t*)0x7fff001fedd6 = t297;
    *(uint8_t*)0x7fff001fedd5 = t298;
    *(uint8_t*)0x7fff001fedd4 = t299;
    *(uint8_t*)0x7fff001fedd3 = t300;
    *(uint8_t*)0x7fff001fedd2 = t301;
    *(uint8_t*)0x7fff001fedd1 = t302;
    *(uint64_t*)0x7fff001fedd0 = v12166;

    // 0x1414c8331: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v12185;

    // 0x1414c8390: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t310;
    *(uint8_t*)0x7fff001fee1e = t311;
    *(uint8_t*)0x7fff001fee1d = t312;
    *(uint8_t*)0x7fff001fee1c = t313;
    *(uint8_t*)0x7fff001fee1b = t314;
    *(uint8_t*)0x7fff001fee1a = t315;
    *(uint8_t*)0x7fff001fee19 = t316;
    *(uint64_t*)0x7fff001fee18 = v12294;

    // 0x1414c83c6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12359;

    // 0x1414c8444: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t317;
    *(uint8_t*)0x7fff001fed7e = t318;
    *(uint8_t*)0x7fff001fed7d = t319;
    *(uint8_t*)0x7fff001fed7c = t320;
    *(uint8_t*)0x7fff001fed7b = t321;
    *(uint8_t*)0x7fff001fed7a = t322;
    *(uint8_t*)0x7fff001fed79 = t323;
    *(uint64_t*)0x7fff001fed78 = v12490;

    // 0x1414c8944: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14012;

    // 0x1414c8a4b: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v14318;

    // 0x1414c8b5a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14639;

    // 0x1414c8c66: mov dword ptr [rbp - 0x118], edi
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x1414c8d6a: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x1414c8db1: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x1;
    *(uint32_t*)0x7fff001fed30 = 0x1ff;

    // 0x1414c8e7c: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x1414c8f85: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x1414c9496: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1414c958c: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v17712;

    // 0x1414c95a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t324;
    *(uint8_t*)0x7fff001fedbe = t325;
    *(uint8_t*)0x7fff001fedbd = t326;
    *(uint8_t*)0x7fff001fedbc = t327;
    *(uint8_t*)0x7fff001fedbb = t328;
    *(uint8_t*)0x7fff001fedba = t329;
    *(uint8_t*)0x7fff001fedb9 = t330;
    *(uint64_t*)0x7fff001fedb8 = v17745;

    // 0x1414c95c1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17776;

    // 0x1414c95e4: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v17807;

    // 0x1414c96f6: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v18100;

    // 0x1414c9b48: cmp qword ptr [rbp - 0x160], r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414c9b58: cmp rdi, r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414c9b6c: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001feb87 = 0x73;
    *(uint8_t*)0x7fff001feb86 = 0xa2;
    *(uint8_t*)0x7fff001feb85 = 0x60;
    *(uint8_t*)0x7fff001feb84 = 0x50;
    *(uint8_t*)0x7fff001feb83 = 0x8b;
    *(uint8_t*)0x7fff001feb82 = 0xd8;
    *(uint8_t*)0x7fff001feb81 = 0xb5;
    *(uint64_t*)0x7fff001feb80 = v19517;

    // 0x1414c9b8e: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c9ba2: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c9baf: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414c9bbd: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t331;
    *(uint8_t*)0x7fff001fee46 = t332;
    *(uint8_t*)0x7fff001fee45 = t333;
    *(uint8_t*)0x7fff001fee44 = t334;
    *(uint8_t*)0x7fff001fee43 = t335;
    *(uint8_t*)0x7fff001fee42 = t336;
    *(uint8_t*)0x7fff001fee41 = t337;
    *(uint64_t*)0x7fff001fee40 = v19638;

    // 0x1414c9bc8: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v19651;

    // 0x1414c9bd1: mov qword ptr [r12 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t345;
    *(uint8_t*)0x7fff001fee56 = t346;
    *(uint8_t*)0x7fff001fee55 = t347;
    *(uint8_t*)0x7fff001fee54 = t348;
    *(uint8_t*)0x7fff001fee53 = t349;
    *(uint8_t*)0x7fff001fee52 = t350;
    *(uint8_t*)0x7fff001fee51 = t351;
    *(uint64_t*)0x7fff001fee50 = v19664;

    // 0x1414c9c85: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v19836;

    // 0x1414c9cb1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19881;

    // 0x1414c9ce1: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t352;
    *(uint8_t*)0x7fff001fee5e = t353;
    *(uint8_t*)0x7fff001fee5d = t354;
    *(uint8_t*)0x7fff001fee5c = t355;
    *(uint8_t*)0x7fff001fee5b = t356;
    *(uint8_t*)0x7fff001fee5a = t357;
    *(uint8_t*)0x7fff001fee59 = t358;
    *(uint64_t*)0x7fff001fee58 = v19959;

    // 0x1414c9d4d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfa;
    *(uint8_t*)0x7fff001fed5e = 0x77;
    *(uint8_t*)0x7fff001fed5d = 0xac;
    *(uint8_t*)0x7fff001fed5c = 0x3e;
    *(uint8_t*)0x7fff001fed5b = 0xd6;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x78;
    *(uint64_t*)0x7fff001fed58 = v19939;

    // 0x1414c9d87: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
    *(uint64_t*)0x7fff001fee70 = v20151;

    // 0x1414c9d97: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v20190;

    // 0x1414c9df3: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v20292;

    // 0x1414c9e0b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v20323;

    // 0x1414c9e52: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v20438;

    // 0x1414c9e59: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v20457;

    // 0x1414c9f94: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t373;
    *(uint8_t*)0x7fff001fef3e = t374;
    *(uint8_t*)0x7fff001fef3d = t375;
    *(uint8_t*)0x7fff001fef3c = t376;
    *(uint8_t*)0x7fff001fef3b = t377;
    *(uint8_t*)0x7fff001fef3a = t378;
    *(uint8_t*)0x7fff001fef39 = t379;
    *(uint64_t*)0x7fff001fef38 = v20800;

    // 0x1414c9fab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20819;

    // 0x1414c9fe6: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v20887;

    // 0x1414ca085: mov qword ptr [rcx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21078;

    // 0x1414ca099: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21109;

    // 0x1414ca0b5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21146;

    // 0x1414ca0bc: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v21161;

    // 0x1414ca10e: mov qword ptr [rsi + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v21243;

    // 0x1414ca120: mov qword ptr [rsi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v21274;

    // 0x1414ca150: mov qword ptr [rsi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
    *(uint64_t*)0x7fff001fefb0 = v20701;

    // 0x1414ca178: mov qword ptr [rsi + 0x178], r14
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v21402;

    // 0x1414ca17f: mov qword ptr [rsi + 0x180], rdi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21410;

    // 0x1414ca235: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t387;
    *(uint8_t*)0x7fff001fefde = t388;
    *(uint8_t*)0x7fff001fefdd = t389;
    *(uint8_t*)0x7fff001fefdc = t390;
    *(uint8_t*)0x7fff001fefdb = t391;
    *(uint8_t*)0x7fff001fefda = t392;
    *(uint8_t*)0x7fff001fefd9 = t393;
    *(uint64_t*)0x7fff001fefd8 = v21608;

    // 0x1419e1e58: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v21845;

    // 0x1419e1e67: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t401;
    *(uint8_t*)0x7fff001fed96 = t402;
    *(uint8_t*)0x7fff001fed95 = t403;
    *(uint8_t*)0x7fff001fed94 = t404;
    *(uint8_t*)0x7fff001fed93 = t405;
    *(uint8_t*)0x7fff001fed92 = t406;
    *(uint8_t*)0x7fff001fed91 = t407;
    *(uint64_t*)0x7fff001fed90 = v21872;

    // 0x1419e1e73: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v21885;

    // 0x1419e1e7c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t415;
    *(uint8_t*)0x7fff001fed06 = t416;
    *(uint8_t*)0x7fff001fed05 = t417;
    *(uint8_t*)0x7fff001fed04 = t418;
    *(uint8_t*)0x7fff001fed03 = t419;
    *(uint8_t*)0x7fff001fed02 = t420;
    *(uint8_t*)0x7fff001fed01 = t421;
    *(uint64_t*)0x7fff001fed00 = v21898;

    // 0x1419e1e88: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v21911;

    // 0x1419e1e94: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t422;
    *(uint8_t*)0x7fff001fecb6 = t423;
    *(uint8_t*)0x7fff001fecb5 = t424;
    *(uint8_t*)0x7fff001fecb4 = t425;
    *(uint8_t*)0x7fff001fecb3 = t426;
    *(uint8_t*)0x7fff001fecb2 = t427;
    *(uint8_t*)0x7fff001fecb1 = t428;
    *(uint64_t*)0x7fff001fecb0 = v21924;

    // 0x1419e1ed5: cmp r14, rdx
    *(bytes<0>*)<sym> = t429;

    // 0x1419e1edc: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21978;

    // 0x1419e1eed: cmp r14, rdx
    *(bytes<0>*)<sym> = t430;

    // 0x1419e1ef9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22003;

    // 0x1419e1f02: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t431;
    *(uint8_t*)0x7fff001fecfe = t432;
    *(uint8_t*)0x7fff001fecfd = t433;
    *(uint8_t*)0x7fff001fecfc = t434;
    *(uint8_t*)0x7fff001fecfb = t435;
    *(uint8_t*)0x7fff001fecfa = t436;
    *(uint8_t*)0x7fff001fecf9 = t437;
    *(uint64_t*)0x7fff001fecf8 = v22016;

    // 0x1419e1f15: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t438;
    *(uint8_t*)0x7fff001fecf6 = t439;
    *(uint8_t*)0x7fff001fecf5 = t440;
    *(uint8_t*)0x7fff001fecf4 = t441;
    *(uint8_t*)0x7fff001fecf3 = t442;
    *(uint8_t*)0x7fff001fecf2 = t443;
    *(uint8_t*)0x7fff001fecf1 = t444;
    *(uint64_t*)0x7fff001fecf0 = v22033;

    // 0x1419e1f1c: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v21418;

    // 0x1419e1f2b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v22057;

    // 0x1419e1f37: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v22070;

    // 0x1419e1f46: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22083;

    // 0x1419e1f52: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t445;
    *(uint8_t*)0x7fff001fecee = t446;
    *(uint8_t*)0x7fff001feced = t447;
    *(uint8_t*)0x7fff001fecec = t448;
    *(uint8_t*)0x7fff001feceb = t449;
    *(uint8_t*)0x7fff001fecea = t450;
    *(uint8_t*)0x7fff001fece9 = t451;
    *(uint64_t*)0x7fff001fece8 = v22096;

    // 0x1419e1f61: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v22109;

    // 0x1419e1f70: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v22122;

    // 0x1419e1f7f: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t452;
    *(uint8_t*)0x7fff001fecce = t453;
    *(uint8_t*)0x7fff001feccd = t454;
    *(uint8_t*)0x7fff001feccc = t455;
    *(uint8_t*)0x7fff001feccb = t456;
    *(uint8_t*)0x7fff001fecca = t457;
    *(uint8_t*)0x7fff001fecc9 = t458;
    *(uint64_t*)0x7fff001fecc8 = v22135;

    // 0x1419e1f8e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22148;

    // 0x1419e1f9d: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22161;

    // 0x1419e1fac: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v22174;

    // 0x1419e1fbb: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22187;

    // 0x1419e1fd2: cmp r14, rax
    *(bytes<0>*)<sym> = t459;

    // 0x1419e2026: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22221;

    // 0x1419e20a2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x57f19bfb16d3e680;

    // 0x1419e20ab: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1419e20bb: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22372;

    // 0x1419e20e1: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x68;
    *(uint8_t*)0x7fff001fed26 = 0x2c;
    *(uint8_t*)0x7fff001fed25 = 0xf8;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xfe;
    *(uint8_t*)0x7fff001fed22 = 0xa1;
    *(uint8_t*)0x7fff001fed21 = 0xf5;
    *(uint64_t*)0x7fff001fed20 = v22432;

    // 0x1419e20f7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe370e0e15e63ce7b;

    // 0x1419e2101: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1419e2133: mov dword ptr [rbp - 0x38], r10d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1419e2144: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb3b2302fe57725d8;

    // 0x1419e214f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22654;

    // 0x1419e21ce: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22743;

    // 0x1419e223e: mov r11d, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x1419e226b: cmp rbx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419e2271: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1419e2285: mov byte ptr [rdi + r13], r11b
    *(uint8_t*)0x14032bf78 = t461;
    *(uint8_t*)0x14032bf78 = t461;

    // 0x1419e228f: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1419e2294: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23053;
```
