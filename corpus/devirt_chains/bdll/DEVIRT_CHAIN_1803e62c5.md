# Devirtualized pseudocode — chain bdll_1803e62c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e62c5` |
| seed | `0x329f218d450db725` |
| insns_emulated | `1912` |
| expected_insns | `808` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1694 |
| raw mem_writes | 2131 |
| stmts after lifting | 3825 |
| constant-only writes before fold | 2464 |
| constant-only writes after fold  | 2464 |
| byte-stores coalesced | 207 |
| stmts killed by DCE | 1832 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = (v2916 + v2816)
    t5 = zext<?>(v3541)
    t6 = (v4816 - v3516)
    t7 = (v4826 + v4818)
    t8 = (v4990 - v4992)
    t9 = (v5012 - v5019)
   t10 = (v5029 + v5021)
   t11 = (v4994 - v5052)
   t12 = (v5068 - v5019)
   t13 = (v5019 + v5048)
   t14 = (v5070 - v5048)
   t15 = (v5078 + v5107)
   t16 = (v5086 - v5107)
   t17 = (v5060 - v5107)
   t18 = (v5180 ^ v4992)
   t19 = (v5195 - v5197)
   t20 = (v5188 - v5213)
   t21 = (v5235 - v5213)
   t22 = (v5242 - v5229)
   t23 = (v5258 + v5250)
   t24 = (v5199 - v5268)
   t25 = zext<?>(v5284)
   t26 = (v5285 - v5213)
   t27 = (v5213 + v5229)
   t28 = (v5287 - v5229)
   t29 = (v5295 + v5305)
   t30 = (v5276 - v5305)
   t31 = (v5297 - v5305)
   t32 = (v5406 - v5399)
   t33 = (v5416 + v5408)
   t34 = (v5581 ^ v5573)
   t35 = -(v5583)
   t36 = (v6414 - v6446)
   t37 = (v6448 + v6439)
   t38 = zext<?>(v8224)
   t39 = zext<?>(v8227)
   t40 = (v8248 * v8228)
   t41 = (v8256 + v8217)
   t42 = (v8307 - v8260)
   t43 = (v8453 - v8260)
   t44 = (v8546 * v8554)
   t45 = (v8556 + v8537)
   t46 = (v8568 - v8560)
   t47 = (v8696 - v8560)
   t48 = (v8798 * v8554)
   t49 = (v8806 + v8789)
   t50 = (v8835 - v8818)
   t51 = (v8938 - v8818)
   t52 = (v9819 * v8228)
   t53 = (v9932 - v9869)
   t54 = (v9945 + 0x41e00)
   t55 = (v9895 - v9869)
   t56 = (v9985 ^ v9981)
   t57 = (v9987 * v9981)
   t58 = (v9998 >> 0x3c)
   t59 = (v10007 >> 0x20)
   t60 = (v10009 >> (zext<64>(extract<7:0>(v10000)) & 0x3f))
   t61 = (v10023 + v9973)
   t62 = (v10016 ^ v9994)
   t63 = (v10035 * v9981)
   t64 = (v10048 ^ v10046)
   t65 = (v10050 * v10046)
   t66 = (v10061 >> 0x3c)
   t67 = (v10070 >> 0x20)
   t68 = (v10072 >> (zext<64>(extract<7:0>(v10063)) & 0x3f))
   t69 = (v10079 ^ v10057)
   t70 = (v10086 * v10046)
   t71 = (v10093 ^ v10042)
   t72 = concat(0x0, ((v10169 == 1) ? 0x1 : 0x0))
   t73 = (v10182 ^ v10180)
   t74 = (v10184 * v10180)
   t75 = (v10195 >> 0x3c)
   t76 = (v10204 >> 0x20)
   t77 = (v10206 >> (zext<64>(extract<7:0>(v10197)) & 0x3f))
   t78 = (v10213 ^ v10191)
   t79 = (v10220 * v10180)
   t80 = (v10227 ^ v10042)
   t81 = concat(0x0, ((v10253 == 1) ? 0x1 : 0x0))
   t82 = (v10320 ^ v10318)
   t83 = (v10324 * v10318)
   t84 = (v10335 >> 0x3c)
   t85 = (v10344 >> 0x20)
   t86 = (v10346 >> (zext<64>(extract<7:0>(v10337)) & 0x3f))
   t87 = (v10353 ^ v10331)
   t88 = (v10379 * v10318)
   t89 = (v10386 ^ v10042)
   t90 = concat(0x0, ((v10405 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v10411)
   t92 = (v10441 ^ v10439)
   t93 = (v10443 * v10439)
   t94 = (v10454 >> 0x3c)
   t95 = (v10463 >> 0x20)
   t96 = (v10465 >> (zext<64>(extract<7:0>(v10456)) & 0x3f))
   t97 = (v10472 ^ v10450)
   t98 = (v10479 * v10439)
   t99 = (v10486 ^ v10042)
  t100 = (v10497 - v9869)
  t101 = (v10525 + v10517)
  t102 = (v10757 - v10749)
  t103 = (v10957 - v10739)
  t104 = (v10999 + v10991)
  t105 = (v10749 + v11009)
  t106 = (v11019 + v11044)
  t107 = (v11075 - v11082)
  t108 = (v11092 + v11084)
  t109 = (v11224 - v11236)
  t110 = (v11257 + v11249)
  t111 = (v11284 * v11292)
  t112 = (v11267 + v11294)
  t113 = (v11306 - v11298)
  t114 = (v11322 - v11298)
  t115 = (v11366 + v11345)
  t116 = (v10490 - v11332)
  t117 = (v11417 + v11409)
  t118 = (v11497 - v11499)
  t119 = zext<?>(v11551)
  t120 = zext<?>(v11559)
  t121 = (v11501 * v11567)
  t122 = (v11574 + v11499)
  t123 = (v11616 * v11567)
  t124 = (v11651 * v11567)
  t125 = -(v7951)
  t126 = (v11747 * v11511)
  t127 = -(v11755)
  t128 = (v11778 + v11770)
  t129 = (v11811 + v11803)
  t130 = (v11841 * v11852)
  t131 = concat(extract<63:8>(v12034), (extract<7:0>(v8227) ^ 0x1))
  t132 = zext<?>(v12044)
  t133 = (v12056 * v12058)
  t134 = (v12047 * v12058)
  t135 = (v12068 * v12064)
  t136 = (v12070 + v12060)
  t137 = (v12082 * v12058)
  t138 = (v12064 * v12054)
  t139 = (v12088 + v12084)
  t140 = (v12123 - v11298)
  t141 = (v12165 + v12163)
  t142 = (v11294 + v11269)
  t143 = (v12207 + v12199)
  t144 = (v12267 + v12261)
  t145 = (v12287 + v11755)
  t146 = (v12327 + v12319)
  t147 = (v12329 + v11054)
  t148 = (v12493 * v12491)
  t149 = (v12499 >> 0x20)
  t150 = (v12508 >> 0x3c)
  t151 = (v12501 >> (zext<64>(extract<7:0>(v12510)) & 0x3f))
  t152 = (v12517 ^ v12495)
  t153 = (v12524 * v12491)
  t154 = (v12531 ^ v12379)
  t155 = (v12542 * v12535)
  t156 = (v12548 ^ v12544)
  t157 = (v12557 * v12535)
  t158 = (v12563 ^ v12559)
  t159 = (v12572 * v12535)
  t160 = (v12578 ^ v12574)
  t161 = (v12597 * v12489)
  t162 = extract<127:64>((zext<?>(v12597) * zext<?>(v12489)))
  t163 = extract<63:0>(bvudiv(concat(v12600, v12599), zext<?>(v12487)))
  t164 = extract<63:0>(bvurem(concat(v12600, v12599), zext<?>(v12487)))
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
  t249 = extract<63:56>(v2792)
  t250 = extract<55:48>(v2792)
  t251 = extract<47:40>(v2792)
  t252 = extract<39:32>(v2792)
  t253 = extract<31:24>(v2792)
  t254 = extract<23:16>(v2792)
  t255 = extract<15:8>(v2792)
  t256 = extract<63:56>(v2920)
  t257 = extract<55:48>(v2920)
  t258 = extract<47:40>(v2920)
  t259 = extract<39:32>(v2920)
  t260 = extract<31:24>(v2920)
  t261 = extract<23:16>(v2920)
  t262 = extract<15:8>(v2920)
  t263 = (0x539517a5 * extract<31:0>(v2057))
  t264 = extract<63:56>(v3542)
  t265 = extract<55:48>(v3542)
  t266 = extract<47:40>(v3542)
  t267 = extract<39:32>(v3542)
  t268 = extract<31:24>(v3541)
  t269 = extract<23:16>(v3541)
  t270 = extract<15:8>(v3541)
  t271 = extract<31:0>(v2792)
  t272 = extract<63:56>(v5660)
  t273 = extract<55:48>(v5660)
  t274 = extract<47:40>(v5660)
  t275 = extract<39:32>(v5660)
  t276 = extract<31:24>(v5660)
  t277 = extract<23:16>(v5660)
  t278 = extract<15:8>(v5660)
  t279 = extract<63:56>(v5159)
  t280 = extract<55:48>(v5159)
  t281 = extract<47:40>(v5159)
  t282 = extract<39:32>(v5159)
  t283 = extract<31:24>(v5159)
  t284 = extract<23:16>(v5159)
  t285 = extract<15:8>(v5159)
  t286 = extract<63:56>(v5389)
  t287 = extract<55:48>(v5389)
  t288 = extract<47:40>(v5389)
  t289 = extract<39:32>(v5389)
  t290 = extract<31:24>(v5389)
  t291 = extract<23:16>(v5389)
  t292 = extract<15:8>(v5389)
  t293 = extract<63:56>(v6500)
  t294 = extract<55:48>(v6500)
  t295 = extract<47:40>(v6500)
  t296 = extract<39:32>(v6500)
  t297 = extract<31:24>(v6500)
  t298 = extract<23:16>(v6500)
  t299 = extract<15:8>(v6500)
  t300 = extract<63:56>(v6832)
  t301 = extract<55:48>(v6832)
  t302 = extract<47:40>(v6832)
  t303 = extract<39:32>(v6832)
  t304 = extract<31:24>(v6832)
  t305 = extract<23:16>(v6832)
  t306 = extract<15:8>(v6832)
  t307 = extract<63:56>(v6886)
  t308 = extract<55:48>(v6886)
  t309 = extract<47:40>(v6886)
  t310 = extract<39:32>(v6886)
  t311 = extract<31:24>(v6886)
  t312 = extract<23:16>(v6886)
  t313 = extract<15:8>(v6886)
  t314 = extract<63:56>(v6964)
  t315 = extract<55:48>(v6964)
  t316 = extract<47:40>(v6964)
  t317 = extract<39:32>(v6964)
  t318 = extract<31:24>(v6964)
  t319 = extract<23:16>(v6964)
  t320 = extract<15:8>(v6964)
  t321 = extract<63:56>(v6866)
  t322 = extract<55:48>(v6866)
  t323 = extract<47:40>(v6866)
  t324 = extract<39:32>(v6866)
  t325 = extract<31:24>(v6866)
  t326 = extract<23:16>(v6866)
  t327 = extract<15:8>(v6866)
  t328 = extract<63:56>(v6848)
  t329 = extract<55:48>(v6848)
  t330 = extract<47:40>(v6848)
  t331 = extract<39:32>(v6848)
  t332 = extract<31:24>(v6848)
  t333 = extract<23:16>(v6848)
  t334 = extract<15:8>(v6848)
  t335 = extract<63:56>(v6854)
  t336 = extract<55:48>(v6854)
  t337 = extract<47:40>(v6854)
  t338 = extract<39:32>(v6854)
  t339 = extract<31:24>(v6854)
  t340 = extract<23:16>(v6854)
  t341 = extract<15:8>(v6854)
  t342 = extract<63:56>(v6858)
  t343 = extract<55:48>(v6858)
  t344 = extract<47:40>(v6858)
  t345 = extract<39:32>(v6858)
  t346 = extract<31:24>(v6858)
  t347 = extract<23:16>(v6858)
  t348 = extract<15:8>(v6858)
  t349 = extract<63:56>(v7091)
  t350 = extract<55:48>(v7091)
  t351 = extract<47:40>(v7091)
  t352 = extract<39:32>(v7091)
  t353 = extract<31:24>(v7091)
  t354 = extract<23:16>(v7091)
  t355 = extract<15:8>(v7091)
  t356 = extract<63:56>(v7088)
  t357 = extract<55:48>(v7088)
  t358 = extract<47:40>(v7088)
  t359 = extract<39:32>(v7088)
  t360 = extract<31:24>(v7088)
  t361 = extract<23:16>(v7088)
  t362 = extract<15:8>(v7088)
  t363 = extract<63:56>(v6874)
  t364 = extract<55:48>(v6874)
  t365 = extract<47:40>(v6874)
  t366 = extract<39:32>(v6874)
  t367 = extract<31:24>(v6874)
  t368 = extract<23:16>(v6874)
  t369 = extract<15:8>(v6874)
  t370 = extract<63:56>(v6878)
  t371 = extract<55:48>(v6878)
  t372 = extract<47:40>(v6878)
  t373 = extract<39:32>(v6878)
  t374 = extract<31:24>(v6878)
  t375 = extract<23:16>(v6878)
  t376 = extract<15:8>(v6878)
  t377 = extract<63:56>(v7252)
  t378 = extract<55:48>(v7252)
  t379 = extract<47:40>(v7252)
  t380 = extract<39:32>(v7252)
  t381 = extract<31:24>(v7252)
  t382 = extract<23:16>(v7252)
  t383 = extract<15:8>(v7252)
  t384 = extract<63:56>(v6888)
  t385 = extract<55:48>(v6888)
  t386 = extract<47:40>(v6888)
  t387 = extract<39:32>(v6888)
  t388 = extract<31:24>(v6888)
  t389 = extract<23:16>(v6888)
  t390 = extract<15:8>(v6888)
  t391 = extract<63:56>(v7659)
  t392 = extract<55:48>(v7659)
  t393 = extract<47:40>(v7659)
  t394 = extract<39:32>(v7659)
  t395 = extract<31:24>(v7659)
  t396 = extract<23:16>(v7659)
  t397 = extract<15:8>(v7659)
  t398 = extract<63:56>(v7886)
  t399 = extract<55:48>(v7886)
  t400 = extract<47:40>(v7886)
  t401 = extract<39:32>(v7886)
  t402 = extract<31:24>(v7886)
  t403 = extract<23:16>(v7886)
  t404 = extract<15:8>(v7886)
  t405 = extract<63:56>(v7899)
  t406 = extract<55:48>(v7899)
  t407 = extract<47:40>(v7899)
  t408 = extract<39:32>(v7899)
  t409 = extract<31:24>(v7899)
  t410 = extract<23:16>(v7899)
  t411 = extract<15:8>(v7899)
  t412 = extract<63:56>(v7912)
  t413 = extract<55:48>(v7912)
  t414 = extract<47:40>(v7912)
  t415 = extract<39:32>(v7912)
  t416 = extract<31:24>(v7912)
  t417 = extract<23:16>(v7912)
  t418 = extract<15:8>(v7912)
  t419 = extract<63:56>(v7938)
  t420 = extract<55:48>(v7938)
  t421 = extract<47:40>(v7938)
  t422 = extract<39:32>(v7938)
  t423 = extract<31:24>(v7938)
  t424 = extract<23:16>(v7938)
  t425 = extract<15:8>(v7938)
  t426 = extract<63:56>(v7951)
  t427 = extract<55:48>(v7951)
  t428 = extract<47:40>(v7951)
  t429 = extract<39:32>(v7951)
  t430 = extract<31:24>(v7951)
  t431 = extract<23:16>(v7951)
  t432 = extract<15:8>(v7951)
  t433 = extract<63:56>(v7964)
  t434 = extract<55:48>(v7964)
  t435 = extract<47:40>(v7964)
  t436 = extract<39:32>(v7964)
  t437 = extract<31:24>(v7964)
  t438 = extract<23:16>(v7964)
  t439 = extract<15:8>(v7964)
  t440 = extract<31:0>(v7951)
  t441 = (v8224 >> 0x1f)
  t442 = extract<63:56>(v8228)
  t443 = extract<55:48>(v8228)
  t444 = extract<47:40>(v8228)
  t445 = extract<39:32>(v8228)
  t446 = extract<31:24>(v8227)
  t447 = extract<23:16>(v8227)
  t448 = extract<15:8>(v8227)
  t449 = extract<63:56>(v8260)
  t450 = extract<55:48>(v8260)
  t451 = extract<47:40>(v8260)
  t452 = extract<39:32>(v8260)
  t453 = extract<31:24>(v8260)
  t454 = extract<23:16>(v8260)
  t455 = extract<15:8>(v8260)
  t456 = extract<63:56>(v8560)
  t457 = extract<55:48>(v8560)
  t458 = extract<47:40>(v8560)
  t459 = extract<39:32>(v8560)
  t460 = extract<31:24>(v8560)
  t461 = extract<23:16>(v8560)
  t462 = extract<15:8>(v8560)
  t463 = extract<63:56>(v8818)
  t464 = extract<55:48>(v8818)
  t465 = extract<47:40>(v8818)
  t466 = extract<39:32>(v8818)
  t467 = extract<31:24>(v8818)
  t468 = extract<23:16>(v8818)
  t469 = extract<15:8>(v8818)
  t470 = extract<63:56>(v9869)
  t471 = extract<55:48>(v9869)
  t472 = extract<47:40>(v9869)
  t473 = extract<39:32>(v9869)
  t474 = extract<31:24>(v9869)
  t475 = extract<23:16>(v9869)
  t476 = extract<15:8>(v9869)
  t477 = (v10147 - v10154)
  t478 = (v10231 - v10238)
  t479 = (v10390 - v10397)
  t480 = (extract<31:0>(v10409) & extract<31:0>(v10316))
  t481 = extract<63:56>(v11054)
  t482 = extract<55:48>(v11054)
  t483 = extract<47:40>(v11054)
  t484 = extract<39:32>(v11054)
  t485 = extract<31:24>(v11054)
  t486 = extract<23:16>(v11054)
  t487 = extract<15:8>(v11054)
  t488 = extract<63:56>(v11236)
  t489 = extract<55:48>(v11236)
  t490 = extract<47:40>(v11236)
  t491 = extract<39:32>(v11236)
  t492 = extract<31:24>(v11236)
  t493 = extract<23:16>(v11236)
  t494 = extract<15:8>(v11236)
  t495 = extract<63:56>(v11298)
  t496 = extract<55:48>(v11298)
  t497 = extract<47:40>(v11298)
  t498 = extract<39:32>(v11298)
  t499 = extract<31:24>(v11298)
  t500 = extract<23:16>(v11298)
  t501 = extract<15:8>(v11298)
  t502 = (v8227 & 0x51)
  t503 = (v11551 & 0x1)
  t504 = extract<63:56>(v11588)
  t505 = extract<55:48>(v11588)
  t506 = extract<47:40>(v11588)
  t507 = extract<39:32>(v11588)
  t508 = extract<31:24>(v11588)
  t509 = extract<23:16>(v11588)
  t510 = extract<15:8>(v11588)
  t511 = extract<63:56>(v11578)
  t512 = extract<55:48>(v11578)
  t513 = extract<47:40>(v11578)
  t514 = extract<39:32>(v11578)
  t515 = extract<31:24>(v11578)
  t516 = extract<23:16>(v11578)
  t517 = extract<15:8>(v11578)
  t518 = extract<63:56>(v11628)
  t519 = extract<55:48>(v11628)
  t520 = extract<47:40>(v11628)
  t521 = extract<39:32>(v11628)
  t522 = extract<31:24>(v11628)
  t523 = extract<23:16>(v11628)
  t524 = extract<15:8>(v11628)
  t525 = extract<63:56>(v11663)
  t526 = extract<55:48>(v11663)
  t527 = extract<47:40>(v11663)
  t528 = extract<39:32>(v11663)
  t529 = extract<31:24>(v11663)
  t530 = extract<23:16>(v11663)
  t531 = extract<15:8>(v11663)
  t532 = extract<63:56>(v11755)
  t533 = extract<55:48>(v11755)
  t534 = extract<47:40>(v11755)
  t535 = extract<39:32>(v11755)
  t536 = extract<31:24>(v11755)
  t537 = extract<23:16>(v11755)
  t538 = extract<15:8>(v11755)
  t539 = extract<63:56>(v11864)
  t540 = extract<55:48>(v11864)
  t541 = extract<47:40>(v11864)
  t542 = extract<39:32>(v11864)
  t543 = extract<31:24>(v11864)
  t544 = extract<23:16>(v11864)
  t545 = extract<15:8>(v11864)
  t546 = extract<63:56>(v11913)
  t547 = extract<55:48>(v11913)
  t548 = extract<47:40>(v11913)
  t549 = extract<39:32>(v11913)
  t550 = extract<31:24>(v11913)
  t551 = extract<23:16>(v11913)
  t552 = extract<15:8>(v11913)
  t553 = extract<63:56>(v11948)
  t554 = extract<55:48>(v11948)
  t555 = extract<47:40>(v11948)
  t556 = extract<39:32>(v11948)
  t557 = extract<31:24>(v11948)
  t558 = extract<23:16>(v11948)
  t559 = extract<15:8>(v11948)
  t560 = extract<63:56>(v12015)
  t561 = extract<55:48>(v12015)
  t562 = extract<47:40>(v12015)
  t563 = extract<39:32>(v12015)
  t564 = extract<31:24>(v12015)
  t565 = extract<23:16>(v12015)
  t566 = extract<15:8>(v12015)
  t567 = (extract<7:0>(v8227) ^ 0x1)
  t568 = zext<?>(v12043)
  t569 = extract<63:56>(v12104)
  t570 = extract<55:48>(v12104)
  t571 = extract<47:40>(v12104)
  t572 = extract<39:32>(v12104)
  t573 = extract<31:24>(v12104)
  t574 = extract<23:16>(v12104)
  t575 = extract<15:8>(v12104)
  t576 = extract<63:56>(v12221)
  t577 = extract<55:48>(v12221)
  t578 = extract<47:40>(v12221)
  t579 = extract<39:32>(v12221)
  t580 = extract<31:24>(v12221)
  t581 = extract<23:16>(v12221)
  t582 = extract<15:8>(v12221)
  t583 = extract<63:56>(v12415)
  t584 = extract<55:48>(v12415)
  t585 = extract<47:40>(v12415)
  t586 = extract<39:32>(v12415)
  t587 = extract<31:24>(v12415)
  t588 = extract<23:16>(v12415)
  t589 = extract<15:8>(v12415)
  t590 = extract<63:56>(v12373)
  t591 = extract<55:48>(v12373)
  t592 = extract<47:40>(v12373)
  t593 = extract<39:32>(v12373)
  t594 = extract<31:24>(v12373)
  t595 = extract<23:16>(v12373)
  t596 = extract<15:8>(v12373)
  t597 = extract<63:56>(v12407)
  t598 = extract<55:48>(v12407)
  t599 = extract<47:40>(v12407)
  t600 = extract<39:32>(v12407)
  t601 = extract<31:24>(v12407)
  t602 = extract<23:16>(v12407)
  t603 = extract<15:8>(v12407)
  t604 = (v12565 & v12550)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e59a93: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18070e9a1: mov rbp, rsp
    rbp = v2770;

    // 0x18070e9ab: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18070e9b7: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18070e9cc: add rcx, rax
    rcx = t1;

    // 0x18070e9d6: sub rax, rcx
    rax = t2;

    // 0x18070e9e3: add rdi, rax
    rdi = t3;

    // 0x18070ea0a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18070ea3c: imul rax, rdi
    rax = v2836;

    // 0x18070ea40: add rax, rcx
    rax = t4;

    // 0x18070ea6b: mov r11, rsi
    r11 = v2874;

    // 0x18070ea6e: xor r11, r10
    r11 = v2950;

    // 0x18070ea75: mov rcx, r11
    rcx = v2961;

    // 0x18070ea7c: mov rdi, r11
    rdi = v2961;

    // 0x18070eaa1: mov r10, rsi
    r10 = v2874;

    // 0x18070eaa4: xor r10, r9
    r10 = v3020;

    // 0x18070eaab: mov rcx, r10
    rcx = v3031;

    // 0x18070eab2: mov r11, r10
    r11 = v3031;

    // 0x18070eadd: mov r11, rsi
    r11 = v2874;

    // 0x18070eae0: xor r11, r9
    r11 = v3087;

    // 0x18070eae7: mov rcx, r11
    rcx = v3098;

    // 0x18070eaee: mov r14, r11
    r14 = v3098;

    // 0x18070eb23: mov r11, rsi
    r11 = v2874;

    // 0x18070eb26: xor r11, r10
    r11 = v3170;

    // 0x18070eb2d: mov rcx, r11
    rcx = v3181;

    // 0x18070eb34: mov r14, r11
    r14 = v3181;

    // 0x18070eb64: mov r11, rsi
    r11 = v2874;

    // 0x18070eb67: xor r11, r10
    r11 = v3247;

    // 0x18070eb6e: mov rcx, r11
    rcx = v3258;

    // 0x18070eb75: mov r14, r11
    r14 = v3258;

    // 0x18070eba3: mov r10, rsi
    r10 = v2874;

    // 0x18070eba6: xor r10, r11
    r10 = v3322;

    // 0x18070ebad: mov rcx, r10
    rcx = v3333;

    // 0x18070ebb4: mov rdi, r10
    rdi = v3333;

    // 0x18070ebcb: mov r15, rsi
    r15 = v2874;

    // 0x18070ebce: xor r15, r14
    r15 = v3369;

    // 0x18070ebd5: mov rcx, r15
    rcx = v3380;

    // 0x18070ebdc: mov r10, r15
    r10 = v3380;

    // 0x18070ebfe: mov r14, rsi
    r14 = v2874;

    // 0x18070ec01: xor r14, r11
    r14 = v3431;

    // 0x18070ec08: mov rcx, r14
    rcx = v3442;

    // 0x18070ec0f: mov r15, r14
    r15 = v3442;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    r11 = t5;

    // 0x18070ec82: add rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18070eca5: sub r11, r9
    r11 = v3617;

    // 0x18070eca8: imul r11, rax
    r11 = v3619;

    // 0x18070ecc1: mov r12, rsi
    r12 = v2874;

    // 0x18070ecc4: xor r12, r15
    r12 = v3640;

    // 0x18070eccb: mov rcx, r12
    rcx = v3662;

    // 0x18070ecd2: mov r13, r12
    r13 = v3662;

    // 0x18070ed05: mov r15, rsi
    r15 = v2874;

    // 0x18070ed08: xor r15, r14
    r15 = v3735;

    // 0x18070ed0f: mov rcx, r15
    rcx = v3746;

    // 0x18070ed16: mov rdx, r15
    rdx = v3746;

    // 0x18070ed3a: add r11, r9
    r11 = v3627;

    // 0x18070ed3d: mov rcx, rdx
    rcx = v3806;

    // 0x18070ed54: add r9, r11
    r9 = v3824;

    // 0x18070ed61: mov rbx, rsi
    rbx = v2874;

    // 0x18070ed64: xor rbx, r10
    rbx = v3864;

    // 0x18070ed6b: mov rcx, rbx
    rcx = v3875;

    // 0x18070ed72: mov r11, rbx
    r11 = v3875;

    // 0x18070ed86: mov r15, rsi
    r15 = v2874;

    // 0x18070ed89: xor r15, r14
    r15 = v3904;

    // 0x18070ed90: mov rcx, r15
    rcx = v3915;

    // 0x18070ed97: mov r12, r15
    r12 = v3915;

    // 0x18070edc9: mov r14, rsi
    r14 = v2874;

    // 0x18070edcc: xor r14, r10
    r14 = v3982;

    // 0x18070edd3: mov rcx, r14
    rcx = v3993;

    // 0x18070edda: mov r15, r14
    r15 = v3993;

    // 0x18070edfb: mov rdx, r8
    rdx = v2805;

    // 0x18070ee1d: imul r10, rax
    r10 = v4064;

    // 0x18070ee31: mov r15, rsi
    r15 = v2874;

    // 0x18070ee34: xor r15, r14
    r15 = v4098;

    // 0x18070ee3b: mov rcx, r15
    rcx = v4109;

    // 0x18070ee42: mov r12, r15
    r12 = v4109;

    // 0x18070ee49: shr r12, cl
    r12 = v4124;

    // 0x18070ee81: mov rbx, rsi
    rbx = v2874;

    // 0x18070ee84: xor rbx, r8
    rbx = v4197;

    // 0x18070ee8b: mov rcx, rbx
    rcx = v4208;

    // 0x18070ee92: mov r14, rbx
    r14 = v4208;

    // 0x18070eedb: mov r15, rsi
    r15 = v2874;

    // 0x18070eede: xor r15, r11
    r15 = v4308;

    // 0x18070eee5: mov rcx, r15
    rcx = v4319;

    // 0x18070eeec: mov r14, r15
    r14 = v4319;

    // 0x18070ef07: mov r12, rsi
    r12 = v2874;

    // 0x18070ef0a: xor r12, r15
    r12 = v4359;

    // 0x18070ef11: mov rcx, r12
    rcx = v4370;

    // 0x18070ef18: mov r11, r12
    r11 = v4370;

    // 0x18070ef36: mov r12, rsi
    r12 = v2874;

    // 0x18070ef39: xor r12, r15
    r12 = v4417;

    // 0x18070ef40: mov rcx, r12
    rcx = v4428;

    // 0x18070ef47: mov r13, r12
    r13 = v4428;

    // 0x18070ef7b: lea r14, [r10 + r8]
    r14 = v4085;

    // 0x18070efac: mov rdx, rsi
    rdx = v2874;

    // 0x18070efb3: xor rdx, r13
    rdx = v4548;

    // 0x18070efba: mov rcx, rdx
    rcx = v4570;

    // 0x18070efc1: mov rax, rdx
    rax = v4570;

    // 0x18070eff0: mov r12, rdx
    r12 = v4645;

    // 0x18070effd: xor rsi, rax
    rsi = v4654;

    // 0x18070f004: mov rcx, rsi
    rcx = v4663;

    // 0x18070f00b: mov rbx, rsi
    rbx = v4663;

    // 0x18070f025: sub rbx, r8
    rbx = v4718;

    // 0x18070f028: sub rbx, r15
    rbx = v4726;

    // 0x18070f038: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x18070f03c: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x18070f049: add r14, r15
    r14 = v4767;

    // 0x18070f05d: add rcx, rax
    rcx = v4785;

    // 0x18070f064: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x18070f068: sub rax, rdi
    rax = t6;

    // 0x18070f075: add rcx, rax
    rcx = t7;

    // 0x18070f078: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4049;

    // 0x18070f089: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4179;

    // 0x18070f08d: or rax, rbx
    rax = v4858;

    // 0x18070f0a5: mov r14, rsi
    r14 = v4836;

    // 0x18070f0ab: sub rdx, rax
    rdx = v4893;

    // 0x18070f0bb: sub rcx, rax
    rcx = v4828;

    // 0x18070f0be: add rax, rdi
    rax = v3516;

    // 0x18070f0c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v4522;

    // 0x18070f0c9: sub rcx, rsi
    rcx = v4919;

    // 0x18070f0cc: add rax, rsi
    rax = v4927;

    // 0x18070f0e0: add rdx, rcx
    rdx = v4959;

    // 0x18070f0e7: mov r15, qword ptr [r11 + 0x78]
    r15 = v2048;

    // 0x18070f0eb: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x18070f0f2: sub r15, rsi
    r15 = t8;

    // 0x18070f0f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3287;

    // 0x18070f0f9: mov rax, r9
    rax = v5002;

    // 0x18070f10d: lea rdx, [rax + rsi]
    rdx = v4992;

    // 0x18070f111: sub rcx, rdx
    rcx = t9;

    // 0x18070f11e: add r8, rcx
    r8 = t10;

    // 0x18070f121: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3777;

    // 0x18070f125: or rdi, qword ptr [rbp - 0x38]
    rdi = v3599;

    // 0x18070f129: imul r8, rdi
    r8 = v5031;

    // 0x18070f12d: add rax, r8
    rax = v5048;

    // 0x18070f130: sub r15, rax
    r15 = t11;

    // 0x18070f133: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x18070f13a: sub rax, rdx
    rax = t12;

    // 0x18070f13d: add rdx, r8
    rdx = t13;

    // 0x18070f140: sub rax, r8
    rax = t14;

    // 0x18070f143: mov rcx, rbx
    rcx = v4858;

    // 0x18070f146: mov r10, qword ptr [rbp - 0x50]
    r10 = v4072;

    // 0x18070f14a: or rcx, r10
    rcx = v5096;

    // 0x18070f14d: mov r8, r15
    r8 = v5060;

    // 0x18070f150: imul r8, rcx
    r8 = v5105;

    // 0x18070f154: add rdx, r8
    rdx = t15;

    // 0x18070f157: sub rax, r8
    rax = t16;

    // 0x18070f15a: sub r15, r8
    r15 = t17;

    // 0x18070f161: add rdx, rax
    rdx = v5111;

    // 0x18070f164: sub r15, rax
    r15 = v5127;

    // 0x18070f16b: add r15, rdx
    r15 = v5139;

    // 0x18070f178: mov r13, r14
    r13 = v4891;

    // 0x18070f18b: xor r8, rsi
    r8 = t18;

    // 0x18070f18e: mov r14, qword ptr [r11 + 0x80]
    r14 = v2049;

    // 0x18070f195: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v2247;

    // 0x18070f19c: sub r14, rsi
    r14 = t19;

    // 0x18070f19f: mov rax, r9
    rax = v5002;

    // 0x18070f1a6: add rsi, rax
    rsi = v5197;

    // 0x18070f1a9: sub r8, rsi
    r8 = t20;

    // 0x18070f1ac: imul r8, rdi
    r8 = v5221;

    // 0x18070f1bd: sub rdx, rsi
    rdx = t21;

    // 0x18070f1c0: sub rdx, r8
    rdx = t22;

    // 0x18070f1cd: add rdi, rdx
    rdi = t23;

    // 0x18070f1d0: add rax, r8
    rax = v5229;

    // 0x18070f1d3: sub r14, rax
    r14 = t24;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    rax = t25;

    // 0x18070f1d9: sub rax, rsi
    rax = t26;

    // 0x18070f1dc: lea rdx, [rsi + r8]
    rdx = t27;

    // 0x18070f1e0: sub rax, r8
    rax = t28;

    // 0x18070f1e3: imul rdi, r10
    rdi = v5260;

    // 0x18070f1e7: add rdx, rdi
    rdx = t29;

    // 0x18070f1ea: sub r14, rdi
    r14 = t30;

    // 0x18070f1ed: sub rax, rdi
    rax = t31;

    // 0x18070f1f0: mov rsi, r14
    rsi = v5317;

    // 0x18070f1f7: add rdx, rsi
    rdx = v5309;

    // 0x18070f1fa: sub rax, rsi
    rax = v5325;

    // 0x18070f1fd: sub r14, rsi
    r14 = v5317;

    // 0x18070f200: mov r10, qword ptr [rbp - 0x10]
    r10 = v4522;

    // 0x18070f208: add rdx, rax
    rdx = v5339;

    // 0x18070f20b: sub r14, rax
    r14 = v5355;

    // 0x18070f212: add r14, rdx
    r14 = v5369;

    // 0x18070f222: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v2051;

    // 0x18070f229: sub rdx, rax
    rdx = t32;

    // 0x18070f236: add rsi, rdx
    rsi = t33;

    // 0x18070f246: mov rdx, r10
    rdx = v5363;

    // 0x18070f249: or rdx, r12
    rdx = v4652;

    // 0x18070f250: mov rbx, qword ptr [rbp - 8]
    rbx = v4860;

    // 0x18070f254: or rdx, rbx
    rdx = v5456;

    // 0x18070f25f: add r8, rsi
    r8 = v5428;

    // 0x18070f266: or r10, qword ptr [rbp - 0x38]
    r10 = v3599;

    // 0x18070f26a: or r10, r9
    r10 = v5499;

    // 0x18070f26d: or r10, qword ptr [rbp - 0x30]
    r10 = v5506;

    // 0x18070f27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v2874;

    // 0x18070f282: mov rcx, rdx
    rcx = v5527;

    // 0x18070f285: sub rcx, rax
    rcx = v5533;

    // 0x18070f288: or r10, r12
    r10 = v5520;

    // 0x18070f28b: imul r10, rcx
    r10 = v5535;

    // 0x18070f28f: add r10, rax
    r10 = v5550;

    // 0x18070f2ac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3542;

    // 0x18070f2b0: xor rdi, rcx
    rdi = t34;

    // 0x18070f2b3: mov rax, r9
    rax = v5529;

    // 0x18070f2bd: mov r11, r9
    r11 = v5529;

    // 0x18070f2d1: mov rax, rdi
    rax = v5583;

    // 0x18070f2d4: sub r11, rdi
    r11 = t35;

    // 0x18070f2d7: mov rdi, rbx
    rdi = v5456;

    // 0x18070f2e2: add rax, rdi
    rax = v5633;

    // 0x18070f2fd: mov rax, rdx
    rax = v5527;

    // 0x18070f349: mov r8, r9
    r8 = v5740;

    // 0x18070f374: or rcx, rax
    rcx = v5901;

    // 0x18070f392: mov rax, rcx
    rax = v5924;

    // 0x18070f398: mov rdi, rax
    rdi = v5935;

    // 0x18070f39b: mov r8, rdx
    r8 = v5936;

    // 0x18070f3b6: mov rax, rsi
    rax = v5917;

    // 0x18070f3bc: mov r13, rax
    r13 = v5968;

    // 0x18070f3bf: mov r9, rdx
    r9 = v5969;

    // 0x18070f3cb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x18070f3e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2920;

    // 0x18070f3eb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2990;

    // 0x18070f41f: mov r8, r13
    r8 = v5985;

    // 0x18070f42b: mov rcx, r13
    rcx = v5985;

    // 0x18070f461: mov rax, r13
    rax = v5985;

    // 0x18070f49f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x18070f4a3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4797;

    // 0x18070f4ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4971;

    // 0x18070f4c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5480;

    // 0x18070f4ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5660;

    // 0x18070f4f3: sub rsi, rcx
    rsi = t36;

    // 0x18070f4f6: add rsi, rax
    rsi = t37;

    // 0x18070f4f9: sub r11, qword ptr [rbp - 8]
    r11 = v5635;

    // 0x18070f4fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4522;

    // 0x18070f505: add rcx, rsi
    rcx = v6446;

    // 0x18070f508: sub r11, rsi
    r11 = v6464;

    // 0x18070f50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4652;

    // 0x18070f513: add r11, rcx
    r11 = v6478;

    // 0x18070f52c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6003;

    // 0x18070f552: add rdx, rcx
    rdx = v6554;

    // 0x18070f596: add rax, rcx
    rax = v6616;

    // 0x18070f599: imul rax, qword ptr [rbp - 0x38]
    rax = v6618;

    // 0x18070f5b3: sub rcx, rdx
    rcx = v6630;

    // 0x18070f5c3: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6662;

    // 0x18070f5dd: sub rcx, rdi
    rcx = v6674;

    // 0x18070f5f1: sub rcx, r8
    rcx = v6696;

    // 0x18070f60c: add rax, rdx
    rax = v6740;

    // 0x18070f612: add rax, rdi
    rax = v6756;

    // 0x18070f615: add rax, r8
    rax = v6764;

    // 0x18070f618: add rax, r9
    rax = v6772;

    // 0x18070f632: pop rbp
    rbp = v2057;

    // 0x1803f4f42: mov rsp, r12
    rsp = v6330;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6345;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5159;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5389;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6380;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5554;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6562;

    // 0x180390143: pop rax
    rax = v6886;

    // 0x18039025e: pop rbx
    rbx = v6866;

    // 0x18039025f: pop rax
    rax = v6964;

    // 0x1803901b4: pop rax
    rax = v7091;

    // 0x181683f4b: mov rax, qword ptr [r12]
    rax = v7518;

    // 0x18133af16: mov rbp, rsp
    rbp = v7624;

    // 0x18133af20: mov rax, qword ptr [r12]
    rax = v7551;

    // 0x18133af2b: mov rax, qword ptr [r12 + 8]
    rax = v6832;

    // 0x18133af37: mov rax, qword ptr [r12 + 0x38]
    rax = v6838;

    // 0x18133af43: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v7239;

    // 0x18133af4b: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7585;

    // 0x18133af87: mov rcx, rdx
    rcx = v7685;

    // 0x18133af8a: mov r8, rdx
    r8 = v7685;

    // 0x18133afa2: mov rsi, rcx
    rsi = v7774;

    // 0x18133afac: mov rsi, r8
    rsi = v7737;

    // 0x18133afdf: add rax, rdx
    rax = v7851;

    // 0x18133afe2: mov r9, qword ptr [r12 + 0x50]
    r9 = v7075;

    // 0x18133afeb: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6898;

    // 0x18133aff7: mov rdx, qword ptr [r12 + 0x80]
    rdx = v6848;

    // 0x18133b006: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v6854;

    // 0x18133b015: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v6858;

    // 0x18133b024: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6868;

    // 0x18133b030: mov rsi, qword ptr [r12 + 0x120]
    rsi = v6874;

    // 0x18133b03f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7252;

    // 0x18133b04b: mov rsi, qword ptr [r12 + 0x178]
    rsi = v6888;

    // 0x18133b05a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7570;

    // 0x18133b06a: mov rcx, r8
    rcx = v7849;

    // 0x18133b072: mov rax, rsi
    rax = v7990;

    // 0x18133b075: mov r10, rsi
    r10 = v7990;

    // 0x18133b08e: mov r8, rax
    r8 = v8042;

    // 0x18133b095: or rdi, r8
    rdi = v7996;

    // 0x18133b098: mov r8, r10
    r8 = v8005;

    // 0x18133b0b8: mov rbx, r11
    rbx = v7840;

    // 0x18133b0be: mov r15, rcx
    r15 = v7992;

    // 0x18133b0c1: add rdi, rax
    rdi = v8117;

    // 0x18133b0da: mov r10, r9
    r10 = v7867;

    // 0x18133b0dd: mov r11, r9
    r11 = v7867;

    // 0x18133b0ed: mov rcx, r9
    rcx = v7867;

    // 0x18133b102: or r8, rsi
    r8 = v8176;

    // 0x18133b105: mov eax, edx
    rax = t38;

    // 0x18133b107: shr eax, 0x1f
    rax = t39;

    // 0x18133b118: imul rdx, rax
    rdx = t40;

    // 0x18133b11c: add rdx, r8
    rdx = t41;

    // 0x18133b14b: mov rdi, r15
    rdi = v8125;

    // 0x18133b14e: sub rdi, rdx
    rdi = t42;

    // 0x18133b172: mov r15, r10
    r15 = v8163;

    // 0x18133b186: mov r14, rsi
    r14 = v8382;

    // 0x18133b197: mov r12, r10
    r12 = v8163;

    // 0x18133b1b9: sub rax, rdx
    rax = t43;

    // 0x18133b1bc: add rax, rsi
    rax = v8460;

    // 0x18133b1bf: sub rax, rdi
    rax = v8468;

    // 0x18133b1ec: or rsi, r8
    rsi = v8505;

    // 0x18133b1f9: mov r8, qword ptr [rbp - 0x48]
    r8 = v8228;

    // 0x18133b1fd: imul rax, r8
    rax = t44;

    // 0x18133b201: add rax, rsi
    rax = t45;

    // 0x18133b20b: sub rdx, rax
    rdx = t46;

    // 0x18133b240: mov r13, rsi
    r13 = v8645;

    // 0x18133b265: sub rdi, rax
    rdi = t47;

    // 0x18133b268: add rdi, rsi
    rdi = v8703;

    // 0x18133b286: sub rdi, rdx
    rdi = v8711;

    // 0x18133b289: mov r14, qword ptr [rbp - 0x28]
    r14 = v7720;

    // 0x18133b29f: or rcx, rsi
    rcx = v8734;

    // 0x18133b2ac: imul rax, r8
    rax = t48;

    // 0x18133b2b0: add rax, rcx
    rax = t49;

    // 0x18133b2b3: mov rcx, rax
    rcx = v8810;

    // 0x18133b2ce: mov rdx, r8
    rdx = v8833;

    // 0x18133b2d1: sub rdx, rcx
    rdx = t50;

    // 0x18133b2ee: mov rax, r15
    rax = v8888;

    // 0x18133b31b: sub r13, rcx
    r13 = t51;

    // 0x18133b31e: add r13, rax
    r13 = v8954;

    // 0x18133b32b: mov r10, qword ptr [rbp - 0x40]
    r10 = v7977;

    // 0x18133b32f: mov rcx, r10
    rcx = v8972;

    // 0x18133b33c: sub r13, rdx
    r13 = v8962;

    // 0x18133b343: mov rdi, r14
    rdi = v8749;

    // 0x18133b346: mov r15, r10
    r15 = v8972;

    // 0x18133b365: mov r11, r10
    r11 = v8972;

    // 0x18133b36f: mov rcx, r11
    rcx = v9056;

    // 0x18133b376: mov rax, r11
    rax = v9056;

    // 0x18133b38d: mov r12, r10
    r12 = v8972;

    // 0x18133b397: mov rcx, r12
    rcx = v9103;

    // 0x18133b39e: mov r11, r12
    r11 = v9103;

    // 0x18133b3c0: mov r14, r10
    r14 = v8972;

    // 0x18133b3ca: mov rcx, r14
    rcx = v9165;

    // 0x18133b3d1: mov r12, r14
    r12 = v9165;

    // 0x18133b41b: mov r14, r10
    r14 = v8972;

    // 0x18133b425: mov rcx, r14
    rcx = v9267;

    // 0x18133b42c: mov r12, r14
    r12 = v9267;

    // 0x18133b45e: mov rax, qword ptr [rbp - 0x38]
    rax = v8135;

    // 0x18133b47f: mov rax, r8
    rax = v8833;

    // 0x18133b485: sub rax, rdx
    rax = v9387;

    // 0x18133b488: mov rdx, rax
    rdx = v9395;

    // 0x18133b495: mov r8, qword ptr [rbp - 0x18]
    r8 = v7925;

    // 0x18133b499: mov rbx, r8
    rbx = v9407;

    // 0x18133b4a3: mov rcx, rbx
    rcx = v9418;

    // 0x18133b4aa: mov rax, rbx
    rax = v9418;

    // 0x18133b4b8: imul rdx, rcx
    rdx = v9403;

    // 0x18133b4d4: mov r9, r8
    r9 = v9407;

    // 0x18133b4de: mov rcx, r9
    rcx = v9486;

    // 0x18133b4e5: mov rdx, r9
    rdx = v9486;

    // 0x18133b4f9: mov r14, r8
    r14 = v9407;

    // 0x18133b503: mov rcx, r14
    rcx = v9526;

    // 0x18133b50a: mov r12, r14
    r12 = v9526;

    // 0x18133b53c: mov rbx, r8
    rbx = v9407;

    // 0x18133b546: mov rcx, rbx
    rcx = v9604;

    // 0x18133b54d: mov r14, rbx
    r14 = v9604;

    // 0x18133b56e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7687;

    // 0x18133b5a8: mov rdx, r8
    rdx = v9407;

    // 0x18133b5b2: mov rcx, rdx
    rcx = v9734;

    // 0x18133b5b9: mov r12, rdx
    r12 = v9734;

    // 0x18133b5fa: sub r8, r9
    r8 = v9817;

    // 0x18133b60e: mov rcx, r10
    rcx = v9836;

    // 0x18133b615: mov rdi, r10
    rdi = v9836;

    // 0x18133b61f: imul r8, qword ptr [rbp - 0x48]
    r8 = t52;

    // 0x18133b624: add r8, r9
    r8 = v9865;

    // 0x18133b631: mov rdx, rdi
    rdx = v9888;

    // 0x18133b63a: mov r14, rsi
    r14 = v9660;

    // 0x18133b63d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8305;

    // 0x18133b65c: sub r12, r8
    r12 = t53;

    // 0x18133b65f: add r12, 0x41e00
    r12 = t54;

    // 0x18133b66a: sub rdx, r8
    rdx = t55;

    // 0x18133b66d: sub rdx, r12
    rdx = v9965;

    // 0x18133b67a: mov r8, qword ptr [rbp - 0x30]
    r8 = v7951;

    // 0x18133b67e: mov rax, r8
    rax = v9983;

    // 0x18133b681: xor rax, r9
    rax = t56;

    // 0x18133b684: imul rax, r9
    rax = t57;

    // 0x18133b688: mov rcx, rax
    rcx = v9994;

    // 0x18133b68b: shr rcx, 0x3c
    rcx = t58;

    // 0x18133b68f: mov rsi, rax
    rsi = v9994;

    // 0x18133b692: shr rsi, 0x20
    rsi = t59;

    // 0x18133b696: shr rsi, cl
    rsi = t60;

    // 0x18133b6a3: add rcx, rdx
    rcx = t61;

    // 0x18133b6a6: mov r11, rcx
    r11 = v10025;

    // 0x18133b6a9: xor rsi, rax
    rsi = t62;

    // 0x18133b6ac: imul rsi, r9
    rsi = t63;

    // 0x18133b6ba: mov r9, r8
    r9 = v9983;

    // 0x18133b6bd: xor r9, rax
    r9 = t64;

    // 0x18133b6c0: imul r9, rax
    r9 = t65;

    // 0x18133b6c4: mov rcx, r9
    rcx = v10057;

    // 0x18133b6c7: shr rcx, 0x3c
    rcx = t66;

    // 0x18133b6cb: mov rdx, r9
    rdx = v10057;

    // 0x18133b6ce: shr rdx, 0x20
    rdx = t67;

    // 0x18133b6d2: shr rdx, cl
    rdx = t68;

    // 0x18133b6d5: xor rdx, r9
    rdx = t69;

    // 0x18133b6d8: imul rdx, rax
    rdx = t70;

    // 0x18133b6e4: mov rax, qword ptr [rbp - 0xa8]
    rax = v9328;

    // 0x18133b6eb: mov rcx, r10
    rcx = v9912;

    // 0x18133b6ff: xor rdx, rsi
    rdx = t71;

    // 0x18133b712: sete r9b
    r9 = t72;

    // 0x18133b723: mov rax, r8
    rax = v9983;

    // 0x18133b726: xor rax, rdi
    rax = t73;

    // 0x18133b729: imul rax, rdi
    rax = t74;

    // 0x18133b72d: mov rcx, rax
    rcx = v10191;

    // 0x18133b730: shr rcx, 0x3c
    rcx = t75;

    // 0x18133b734: mov rdx, rax
    rdx = v10191;

    // 0x18133b737: shr rdx, 0x20
    rdx = t76;

    // 0x18133b73b: shr rdx, cl
    rdx = t77;

    // 0x18133b73e: xor rdx, rax
    rdx = t78;

    // 0x18133b741: imul rdx, rdi
    rdx = t79;

    // 0x18133b745: xor rdx, rsi
    rdx = t80;

    // 0x18133b757: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8260;

    // 0x18133b75e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8328;

    // 0x18133b762: lea rcx, [rcx + rdx]
    rcx = v10255;

    // 0x18133b766: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8484;

    // 0x18133b772: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8560;

    // 0x18133b776: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8600;

    // 0x18133b77a: lea rcx, [rcx + rdx]
    rcx = v10276;

    // 0x18133b77e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8751;

    // 0x18133b78d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8818;

    // 0x18133b791: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8856;

    // 0x18133b798: lea rcx, [rcx + rdx]
    rcx = v10297;

    // 0x18133b7a5: sete al
    rax = t81;

    // 0x18133b7b2: mov rdi, r8
    rdi = v9983;

    // 0x18133b7b5: mov r10, r8
    r10 = v9983;

    // 0x18133b7b8: xor rdi, rdx
    rdi = t82;

    // 0x18133b7bb: imul rdi, rdx
    rdi = t83;

    // 0x18133b7bf: mov rcx, rdi
    rcx = v10331;

    // 0x18133b7c2: shr rcx, 0x3c
    rcx = t84;

    // 0x18133b7c6: mov r8, rdi
    r8 = v10331;

    // 0x18133b7c9: shr r8, 0x20
    r8 = t85;

    // 0x18133b7cd: shr r8, cl
    r8 = t86;

    // 0x18133b7d0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9361;

    // 0x18133b7d7: add rcx, r15
    rcx = v9038;

    // 0x18133b7da: mov r11, qword ptr [rbp - 0xc8]
    r11 = v9449;

    // 0x18133b7e5: xor r8, rdi
    r8 = t87;

    // 0x18133b7e8: imul r8, rdx
    r8 = t88;

    // 0x18133b7ec: xor r8, rsi
    r8 = t89;

    // 0x18133b802: sete r14b
    r14 = t90;

    // 0x18133b806: and r14d, eax
    r14 = t91;

    // 0x18133b80c: mov rbx, r14
    rbx = v10419;

    // 0x18133b81d: mov rdx, r10
    rdx = v10322;

    // 0x18133b820: xor rdx, rax
    rdx = t92;

    // 0x18133b823: imul rdx, rax
    rdx = t93;

    // 0x18133b827: mov rcx, rdx
    rcx = v10450;

    // 0x18133b82a: shr rcx, 0x3c
    rcx = t94;

    // 0x18133b82e: mov r13, rdx
    r13 = v10450;

    // 0x18133b831: shr r13, 0x20
    r13 = t95;

    // 0x18133b835: shr r13, cl
    r13 = t96;

    // 0x18133b838: xor r13, rdx
    r13 = t97;

    // 0x18133b83b: imul r13, rax
    r13 = t98;

    // 0x18133b83f: xor r13, rsi
    r13 = t99;

    // 0x18133b842: mov rcx, r13
    rcx = v10490;

    // 0x18133b845: sub rcx, qword ptr [rbp - 0x18]
    rcx = t100;

    // 0x18133b849: sub rcx, r12
    rcx = v10499;

    // 0x18133b84c: mov r14, qword ptr [rbp - 0x10]
    r14 = v10132;

    // 0x18133b850: sub rcx, r14
    rcx = v10507;

    // 0x18133b85d: add r11, rcx
    r11 = t101;

    // 0x18133b86a: mov r15, qword ptr [rbp - 0x90]
    r15 = v7685;

    // 0x18133b871: mov r9, r15
    r9 = v10537;

    // 0x18133b87b: mov rcx, r9
    rcx = v10548;

    // 0x18133b882: mov r8, r9
    r8 = v10548;

    // 0x18133b896: mov r10, r15
    r10 = v10537;

    // 0x18133b8a0: mov rcx, r10
    rcx = v10588;

    // 0x18133b8a7: mov rdx, r10
    rdx = v10588;

    // 0x18133b8d9: mov r8, r15
    r8 = v10537;

    // 0x18133b8e3: mov rcx, r8
    rcx = v10666;

    // 0x18133b8ea: mov r9, r8
    r9 = v10666;

    // 0x18133b90f: mov r10, qword ptr [rbp - 0x28]
    r10 = v7720;

    // 0x18133b91d: mov r14, qword ptr [rbp - 0x18]
    r14 = v9869;

    // 0x18133b921: add rsi, r14
    rsi = v10739;

    // 0x18133b924: add rsi, r11
    rsi = v10741;

    // 0x18133b931: sub r8, rsi
    r8 = t102;

    // 0x18133b94f: mov rdi, r15
    rdi = v10537;

    // 0x18133b959: mov rcx, rdi
    rcx = v10804;

    // 0x18133b960: mov r9, rdi
    r9 = v10804;

    // 0x18133b989: mov r9, rax
    r9 = v10875;

    // 0x18133b996: mov rdi, r15
    rdi = v10537;

    // 0x18133b9a0: mov rcx, rdi
    rcx = v10890;

    // 0x18133b9a7: mov r10, rdi
    r10 = v10890;

    // 0x18133b9c8: mov rcx, r10
    rcx = v10939;

    // 0x18133b9cb: sub rcx, r14
    rcx = t103;

    // 0x18133b9ce: sub rcx, r12
    rcx = v10959;

    // 0x18133b9d1: sub rcx, qword ptr [rbp - 0x10]
    rcx = v10967;

    // 0x18133b9d5: sub rcx, r11
    rcx = v10975;

    // 0x18133b9d8: sub rcx, r8
    rcx = v10983;

    // 0x18133b9e5: add rax, rcx
    rax = t104;

    // 0x18133b9e8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7646;

    // 0x18133b9ef: add rsi, rdi
    rsi = t105;

    // 0x18133b9f2: add rsi, r8
    rsi = v11011;

    // 0x18133b9f9: mov r15, r9
    r15 = v10921;

    // 0x18133ba0a: add rsi, rcx
    rsi = t106;

    // 0x18133ba0d: add rsi, rax
    rsi = v11046;

    // 0x18133ba22: mov r9, qword ptr [rbp - 0x30]
    r9 = v7951;

    // 0x18133ba26: sub rax, r9
    rax = t107;

    // 0x18133ba33: add r14, rax
    r14 = t108;

    // 0x18133ba40: mov r8, qword ptr [rbp - 0x40]
    r8 = v7977;

    // 0x18133ba44: mov rdx, r8
    rdx = v11104;

    // 0x18133ba4e: mov rcx, rdx
    rcx = v11115;

    // 0x18133ba55: mov rsi, rdx
    rsi = v11115;

    // 0x18133ba70: mov rdx, r8
    rdx = v11104;

    // 0x18133ba7a: mov rcx, rdx
    rcx = v11166;

    // 0x18133ba7d: mov r8, rdx
    r8 = v11166;

    // 0x18133bab0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9914;

    // 0x18133bab7: mov r10, rdx
    r10 = v11228;

    // 0x18133babe: lea rax, [r10 + r9]
    rax = v11082;

    // 0x18133bac6: sub rcx, rax
    rcx = t109;

    // 0x18133bad3: add r11, rcx
    r11 = t110;

    // 0x18133bad6: mov rax, qword ptr [rbp - 0x38]
    rax = v9679;

    // 0x18133baef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8228;

    // 0x18133baf3: imul rbx, rcx
    rbx = t111;

    // 0x18133baf7: add rax, rbx
    rax = t112;

    // 0x18133bb04: sub rdi, rax
    rdi = t113;

    // 0x18133bb0b: mov rsi, rdx
    rsi = v11228;

    // 0x18133bb0e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9888;

    // 0x18133bb12: sub rdx, rax
    rdx = t114;

    // 0x18133bb15: mov r8, rax
    r8 = v11298;

    // 0x18133bb1c: sub rdx, rdi
    rdx = v11324;

    // 0x18133bb1f: mov r9, rdi
    r9 = v11316;

    // 0x18133bb30: add rdi, rdx
    rdi = t115;

    // 0x18133bb33: mov rax, qword ptr [rbp - 0xa8]
    rax = v10114;

    // 0x18133bb42: sub r13, r8
    r13 = t116;

    // 0x18133bb45: sub r13, r9
    r13 = v11393;

    // 0x18133bb48: sub r13, rdi
    r13 = v11401;

    // 0x18133bb55: add rdx, r13
    rdx = t117;

    // 0x18133bb5c: mov r13, rax
    r13 = v11376;

    // 0x18133bb5f: add r10, r11
    r10 = v11427;

    // 0x18133bb62: sub r14, r10
    r14 = v11094;

    // 0x18133bb65: mov r12, qword ptr [rbp - 0x60]
    r12 = v10419;

    // 0x18133bb79: or r12, rsi
    r12 = v11320;

    // 0x18133bb84: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7672;

    // 0x18133bb8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7659;

    // 0x18133bb92: sub rdx, rdi
    rdx = t118;

    // 0x18133bb95: mov rax, rcx
    rax = v11292;

    // 0x18133bb98: mov r14, rcx
    r14 = v11292;

    // 0x18133bb9b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v9795;

    // 0x18133bba2: or rax, r9
    rax = v11509;

    // 0x18133bba5: or rax, r12
    rax = v11515;

    // 0x18133bbab: or ecx, eax
    rcx = t39;

    // 0x18133bbb8: and ecx, esi
    rcx = t119;

    // 0x18133bbba: and ecx, 1
    rcx = t120;

    // 0x18133bbbd: or ecx, r15d
    rcx = t120;

    // 0x18133bbc0: imul rdx, rcx
    rdx = t121;

    // 0x18133bbc4: add rdx, rdi
    rdx = t122;

    // 0x18133bbc7: mov r15, qword ptr [rbp - 0x100]
    r15 = v7514;

    // 0x18133bbce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11054;

    // 0x18133bbd9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7873;

    // 0x18133bbe0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10263;

    // 0x18133bbe4: sub rdx, rsi
    rdx = v11612;

    // 0x18133bbe7: imul rdx, rcx
    rdx = t123;

    // 0x18133bbeb: add rdx, rsi
    rdx = v11624;

    // 0x18133bbf2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7886;

    // 0x18133bbf9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10303;

    // 0x18133bbfd: sub rdx, rsi
    rdx = v11647;

    // 0x18133bc00: imul rdx, rcx
    rdx = t124;

    // 0x18133bc04: add rdx, rsi
    rdx = v11659;

    // 0x18133bc11: mov rsi, r10
    rsi = v11682;

    // 0x18133bc14: sub rsi, qword ptr [rbp - 0x30]
    rsi = t125;

    // 0x18133bc18: add rsi, qword ptr [rbp - 0x110]
    rsi = v11692;

    // 0x18133bc1f: mov rdi, r9
    rdi = v11513;

    // 0x18133bc30: sub rsi, qword ptr [rbp - 0x20]
    rsi = v11700;

    // 0x18133bc34: mov r8, qword ptr [rbp - 0x68]
    r8 = v10767;

    // 0x18133bc3c: or r12, r13
    r12 = v11431;

    // 0x18133bc49: add rdx, r9
    rdx = v11737;

    // 0x18133bc53: imul rdx, r14
    rdx = t126;

    // 0x18133bc5b: sub r9, rdx
    r9 = t127;

    // 0x18133bc68: add rdx, r9
    rdx = t128;

    // 0x18133bc76: sub r9, rdx
    r9 = v11770;

    // 0x18133bc83: add r14, r9
    r14 = t129;

    // 0x18133bc8a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10921;

    // 0x18133bc8e: or r8, rdx
    r8 = v11825;

    // 0x18133bc91: or rax, r8
    rax = v11522;

    // 0x18133bc94: or rax, r13
    rax = v11834;

    // 0x18133bc97: mov r13, qword ptr [rbp - 0x128]
    r13 = v7899;

    // 0x18133bc9e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10284;

    // 0x18133bca5: sub r13, rcx
    r13 = v11848;

    // 0x18133bca8: imul rax, r13
    rax = t130;

    // 0x18133bcac: add rax, rcx
    rax = v11860;

    // 0x18133bcb6: mov rax, qword ptr [rbp - 0x98]
    rax = v11538;

    // 0x18133bcc0: mov r13, qword ptr [rbp - 0x130]
    r13 = v7912;

    // 0x18133bcc7: sub r13, rcx
    r13 = v11892;

    // 0x18133bcca: or rax, rdx
    rax = v11885;

    // 0x18133bccd: imul r13, rax
    r13 = v11894;

    // 0x18133bcd1: add r13, rcx
    r13 = v11909;

    // 0x18133bcdb: mov r13, qword ptr [rbp - 0x138]
    r13 = v7938;

    // 0x18133bce2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9348;

    // 0x18133bce9: sub r13, rcx
    r13 = v11932;

    // 0x18133bcec: imul r13, rax
    r13 = v11936;

    // 0x18133bcf0: add r13, rcx
    r13 = v11944;

    // 0x18133bcfa: add r11, qword ptr [rbp - 0x40]
    r11 = v11236;

    // 0x18133bcfe: mov rax, qword ptr [rbp - 0x20]
    rax = v11451;

    // 0x18133bd02: sub r10, rax
    r10 = v11682;

    // 0x18133bd05: add r11, rax
    r11 = v11967;

    // 0x18133bd08: sub r10, rsi
    r10 = v11977;

    // 0x18133bd0b: add r11, rsi
    r11 = v11985;

    // 0x18133bd12: mov r13, rdx
    r13 = v11825;

    // 0x18133bd15: add r11, r10
    r11 = v12001;

    // 0x18133bd1f: mov rax, qword ptr [rbp - 0x48]
    rax = v8228;

    // 0x18133bd23: xor al, 1
    rax = t131;

    // 0x18133bd25: movzx eax, al
    rax = t132;

    // 0x18133bd28: or rax, r12
    rax = v12045;

    // 0x18133bd39: mov r12, qword ptr [rbp - 0x140]
    r12 = v7964;

    // 0x18133bd40: imul rsi, r12
    rsi = t133;

    // 0x18133bd44: imul rax, r12
    rax = t134;

    // 0x18133bd52: imul r11, rax
    r11 = t135;

    // 0x18133bd56: add r11, rsi
    r11 = t136;

    // 0x18133bd63: imul rsi, r12
    rsi = t137;

    // 0x18133bd67: imul rax, rcx
    rax = t138;

    // 0x18133bd6b: add rax, rsi
    rax = t139;

    // 0x18133bd72: add rax, r11
    rax = v12074;

    // 0x18133bd7c: mov rax, qword ptr [rbp - 0x90]
    rax = v10939;

    // 0x18133bd83: sub rax, qword ptr [rbp - 0x38]
    rax = t140;

    // 0x18133bd87: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11316;

    // 0x18133bd8b: sub rax, rdx
    rax = v12125;

    // 0x18133bd8e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11378;

    // 0x18133bd92: sub rax, rsi
    rax = v12135;

    // 0x18133bd95: mov r8, qword ptr [rbp - 0x58]
    r8 = v11466;

    // 0x18133bd99: sub rax, r8
    rax = v12145;

    // 0x18133bd9c: mov rcx, rax
    rcx = v12155;

    // 0x18133bda9: add rax, rcx
    rax = t141;

    // 0x18133bdac: add rbx, qword ptr [rbp - 0x18]
    rbx = t142;

    // 0x18133bdb0: add rbx, rdx
    rbx = v12175;

    // 0x18133bdb3: add rbx, rsi
    rbx = v12183;

    // 0x18133bdb6: add rbx, r8
    rbx = v12191;

    // 0x18133bdc3: add rcx, rbx
    rcx = t143;

    // 0x18133bdca: add rcx, rax
    rcx = v12209;

    // 0x18133bdfa: sub r9, r14
    r9 = v11803;

    // 0x18133bdfd: add r9, rax
    r9 = t144;

    // 0x18133be04: add rdi, qword ptr [rbp - 0x108]
    rdi = v8163;

    // 0x18133be0b: add rdi, qword ptr [rbp - 0x30]
    rdi = t145;

    // 0x18133be0f: add rdi, qword ptr [rbp - 0xa0]
    rdi = v12295;

    // 0x18133be16: add rdi, r14
    rdi = v12303;

    // 0x18133be19: add rdi, r9
    rdi = v12311;

    // 0x18133be26: add rax, rdi
    rax = t146;

    // 0x18133be29: add rax, qword ptr [rbp - 0x28]
    rax = t147;

    // 0x18133be2d: mov r12, r15
    r12 = v11586;

    // 0x18133be37: pop rbp
    rbp = v6888;

    // 0x1803c67c4: mov rsp, r12
    rsp = v12345;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6832;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11578;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11628;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11663;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6899;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11864;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11913;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6860;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7088;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6868;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11948;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6878;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12015;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12104;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6892;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v12389;

    // 0x18000fb7c: mov r9, rcx
    r9 = v12387;

    // 0x18000fb89: mov rdx, r8
    rdx = v12379;

    // 0x18000fb8c: imul rdx, rax
    rdx = t148;

    // 0x18000fb90: mov r10, rdx
    r10 = v12495;

    // 0x18000fb93: shr r10, 0x20
    r10 = t149;

    // 0x18000fb97: mov rcx, rdx
    rcx = v12495;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t150;

    // 0x18000fb9e: shr r10, cl
    r10 = t151;

    // 0x18000fba1: xor r10, rdx
    r10 = t152;

    // 0x18000fba4: imul r10, rax
    r10 = t153;

    // 0x18000fba8: xor r10, r8
    r10 = t154;

    // 0x18000fbb5: imul rax, r10
    rax = t155;

    // 0x18000fbc3: xor rcx, rax
    rcx = t156;

    // 0x18000fbd0: imul rax, r10
    rax = t157;

    // 0x18000fbde: xor r8, rax
    r8 = t158;

    // 0x18000fbeb: imul rax, r10
    rax = t159;

    // 0x18000fbf9: xor rsi, rax
    rsi = t160;

    // 0x18000fbfc: mov r10, rcx
    r10 = v12550;

    // 0x18000fc04: mov rax, r10
    rax = v12587;

    // 0x18000fc07: mul r9
    rax = t161;
    rdx = t162;

    // 0x18000fc0a: div r11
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
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t172;
    *(uint8_t*)0x7fff001fee7e = t173;
    *(uint8_t*)0x7fff001fee7d = t174;
    *(uint8_t*)0x7fff001fee7c = t175;
    *(uint8_t*)0x7fff001fee7b = t176;
    *(uint8_t*)0x7fff001fee7a = t177;
    *(uint8_t*)0x7fff001fee79 = t178;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee90 = v2234;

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

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t200;
    *(uint8_t*)0x7fff001feee6 = t201;
    *(uint8_t*)0x7fff001feee5 = t202;
    *(uint8_t*)0x7fff001feee4 = t203;
    *(uint8_t*)0x7fff001feee3 = t204;
    *(uint8_t*)0x7fff001feee2 = t205;
    *(uint8_t*)0x7fff001feee1 = t206;
    *(uint64_t*)0x7fff001feee0 = v2055;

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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t221;
    *(uint8_t*)0x7fff001fef36 = t222;
    *(uint8_t*)0x7fff001fef35 = t223;
    *(uint8_t*)0x7fff001fef34 = t224;
    *(uint8_t*)0x7fff001fef33 = t225;
    *(uint8_t*)0x7fff001fef32 = t226;
    *(uint8_t*)0x7fff001fef31 = t227;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t235;
    *(uint8_t*)0x7fff001fef7e = t236;
    *(uint8_t*)0x7fff001fef7d = t237;
    *(uint8_t*)0x7fff001fef7c = t238;
    *(uint8_t*)0x7fff001fef7b = t239;
    *(uint8_t*)0x7fff001fef7a = t240;
    *(uint8_t*)0x7fff001fef79 = t241;
    *(uint64_t*)0x7fff001fef78 = v2053;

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

    // 0x1803e62dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e59aa4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e59ab5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18070e9a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18070e9b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t249;
    *(uint8_t*)0x7fff001fee16 = t250;
    *(uint8_t*)0x7fff001fee15 = t251;
    *(uint8_t*)0x7fff001fee14 = t252;
    *(uint8_t*)0x7fff001fee13 = t253;
    *(uint8_t*)0x7fff001fee12 = t254;
    *(uint8_t*)0x7fff001fee11 = t255;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18070e9f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x90046964181ddaf;

    // 0x18070ea01: cmp r8, rax
    *(bytes<0>*)<sym> = 0x90046964181ddb0;

    // 0x18070ea1e: cmp r8, r9
    *(bytes<0>*)<sym> = 0x3cbf1a014e6cec94;

    // 0x18070ea2e: cmp r8, r9
    *(bytes<0>*)<sym> = 0x3cbf1a014e6cec93;

    // 0x18070ea43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t256;
    *(uint8_t*)0x7fff001fed8e = t257;
    *(uint8_t*)0x7fff001fed8d = t258;
    *(uint8_t*)0x7fff001fed8c = t259;
    *(uint8_t*)0x7fff001fed8b = t260;
    *(uint8_t*)0x7fff001fed8a = t261;
    *(uint8_t*)0x7fff001fed89 = t262;
    *(uint64_t*)0x7fff001fed88 = v2920;

    // 0x18070ea89: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x18070eb54: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c652405431dd28e;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t263;

    // 0x18070ec6c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t264;
    *(uint8_t*)0x7fff001fedf6 = t265;
    *(uint8_t*)0x7fff001fedf5 = t266;
    *(uint8_t*)0x7fff001fedf4 = t267;
    *(uint8_t*)0x7fff001fedf3 = t268;
    *(uint8_t*)0x7fff001fedf2 = t269;
    *(uint8_t*)0x7fff001fedf1 = t270;
    *(uint64_t*)0x7fff001fedf0 = v3542;

    // 0x18070ec7a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x18070ec87: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3574;

    // 0x18070ec97: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3599;

    // 0x18070ecbd: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x18070ecf5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bf1d41320c4d2e5;

    // 0x18070ed25: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3777;

    // 0x18070ed33: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3806;

    // 0x18070ee19: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4072;

    // 0x18070ee63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7672ec7d85147a8;

    // 0x18070ee73: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4179;

    // 0x18070eec7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa0c4d81cd2c39d98;

    // 0x18070eeca: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x18070ef93: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x18070efaf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x18070efe4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf26af7030af4bcbe;

    // 0x18070f03f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4754;

    // 0x18070f060: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x18070f090: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4860;

    // 0x18070f0e3: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4971;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t271;

    // 0x18070f24c: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4652;

    // 0x18070f257: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5458;

    // 0x18070f262: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5480;

    // 0x18070f2de: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5645;

    // 0x18070f2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t272;
    *(uint8_t*)0x7fff001fedf6 = t273;
    *(uint8_t*)0x7fff001fedf5 = t274;
    *(uint8_t*)0x7fff001fedf4 = t275;
    *(uint8_t*)0x7fff001fedf3 = t276;
    *(uint8_t*)0x7fff001fedf2 = t277;
    *(uint8_t*)0x7fff001fedf1 = t278;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x18070f308: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f355: cmp edi, esi
    *(bytes<0>*)<sym> = 0x30000;

    // 0x18070f35a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f3d6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x18070f3f2: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3c;
    *(uint8_t*)0x7fff001fed86 = 0x51;
    *(uint8_t*)0x7fff001fed85 = 0xa6;
    *(uint8_t*)0x7fff001fed84 = 0xe0;
    *(uint8_t*)0x7fff001fed83 = 0xe7;
    *(uint8_t*)0x7fff001fed82 = 0x8;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x18070f43b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xf7e00000;

    // 0x18070f441: cmp edi, eax
    *(bytes<0>*)<sym> = 0x4710862;

    // 0x18070f484: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1eff1fe0;

    // 0x18070f490: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfeff1fe0;

    // 0x18070f49c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x18817874;

    // 0x18070f4a7: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6332;

    // 0x18070f4af: mov qword ptr [r12 + 0x38], rdx
    *(uint64_t*)0x7fff001fee78 = v6345;

    // 0x18070f4b4: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v5159;

    // 0x18070f4b9: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
    *(uint64_t*)0x7fff001feec0 = v5389;

    // 0x18070f4c5: mov qword ptr [r12 + 0xc8], rdx
    *(uint64_t*)0x7fff001fef08 = v6380;

    // 0x18070f4cf: mov qword ptr [r12 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v5554;

    // 0x18070f516: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x18070f555: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6562;

    // 0x18070f575: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6591;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v6832;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v6886;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6950;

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
    *(uint64_t*)0x7fff001fee78 = v6838;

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
    *(uint8_t*)0x7fff001fee2f = t314;
    *(uint8_t*)0x7fff001fee2e = t315;
    *(uint8_t*)0x7fff001fee2d = t316;
    *(uint8_t*)0x7fff001fee2c = t317;
    *(uint8_t*)0x7fff001fee2b = t318;
    *(uint8_t*)0x7fff001fee2a = t319;
    *(uint8_t*)0x7fff001fee29 = t320;
    *(uint64_t*)0x7fff001fee28 = v6964;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v6866;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7075;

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
    *(uint64_t*)0x7fff001feeb8 = v6898;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t328;
    *(uint8_t*)0x7fff001feec6 = t329;
    *(uint8_t*)0x7fff001feec5 = t330;
    *(uint8_t*)0x7fff001feec4 = t331;
    *(uint8_t*)0x7fff001feec3 = t332;
    *(uint8_t*)0x7fff001feec2 = t333;
    *(uint8_t*)0x7fff001feec1 = t334;
    *(uint64_t*)0x7fff001feec0 = v6848;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6899;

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
    *(uint8_t*)0x7fff001feee7 = t335;
    *(uint8_t*)0x7fff001feee6 = t336;
    *(uint8_t*)0x7fff001feee5 = t337;
    *(uint8_t*)0x7fff001feee4 = t338;
    *(uint8_t*)0x7fff001feee3 = t339;
    *(uint8_t*)0x7fff001feee2 = t340;
    *(uint8_t*)0x7fff001feee1 = t341;
    *(uint64_t*)0x7fff001feee0 = v6854;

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
    *(uint8_t*)0x7fff001feeff = t342;
    *(uint8_t*)0x7fff001feefe = t343;
    *(uint8_t*)0x7fff001feefd = t344;
    *(uint8_t*)0x7fff001feefc = t345;
    *(uint8_t*)0x7fff001feefb = t346;
    *(uint8_t*)0x7fff001feefa = t347;
    *(uint8_t*)0x7fff001feef9 = t348;
    *(uint64_t*)0x7fff001feef8 = v6858;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v7091;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7239;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6860;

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
    *(uint8_t*)0x7fff001fef37 = t356;
    *(uint8_t*)0x7fff001fef36 = t357;
    *(uint8_t*)0x7fff001fef35 = t358;
    *(uint8_t*)0x7fff001fef34 = t359;
    *(uint8_t*)0x7fff001fef33 = t360;
    *(uint8_t*)0x7fff001fef32 = t361;
    *(uint8_t*)0x7fff001fef31 = t362;
    *(uint64_t*)0x7fff001fef30 = v7088;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6868;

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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
    *(uint64_t*)0x7fff001fef60 = v6874;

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
    *(uint8_t*)0x7fff001fef7f = t370;
    *(uint8_t*)0x7fff001fef7e = t371;
    *(uint8_t*)0x7fff001fef7d = t372;
    *(uint8_t*)0x7fff001fef7c = t373;
    *(uint8_t*)0x7fff001fef7b = t374;
    *(uint8_t*)0x7fff001fef7a = t375;
    *(uint8_t*)0x7fff001fef79 = t376;
    *(uint64_t*)0x7fff001fef78 = v6878;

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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v7252;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t384;
    *(uint8_t*)0x7fff001fefbe = t385;
    *(uint8_t*)0x7fff001fefbd = t386;
    *(uint8_t*)0x7fff001fefbc = t387;
    *(uint8_t*)0x7fff001fefbb = t388;
    *(uint8_t*)0x7fff001fefba = t389;
    *(uint8_t*)0x7fff001fefb9 = t390;
    *(uint64_t*)0x7fff001fefb8 = v6888;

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
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6892;

    // 0x1803f4f6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7518;

    // 0x181683f5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7551;

    // 0x181683f6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7570;

    // 0x181683f7f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7585;

    // 0x18133af15: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v6888;

    // 0x18133af24: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd;
    *(uint8_t*)0x7fff001fed7e = 0x9f;
    *(uint8_t*)0x7fff001fed7d = 0x83;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0x26;
    *(uint8_t*)0x7fff001fed7a = 0xec;
    *(uint8_t*)0x7fff001fed79 = 0x30;
    *(uint64_t*)0x7fff001fed78 = v7646;

    // 0x18133af30: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t391;
    *(uint8_t*)0x7fff001fed96 = t392;
    *(uint8_t*)0x7fff001fed95 = t393;
    *(uint8_t*)0x7fff001fed94 = t394;
    *(uint8_t*)0x7fff001fed93 = t395;
    *(uint8_t*)0x7fff001fed92 = t396;
    *(uint8_t*)0x7fff001fed91 = t397;
    *(uint64_t*)0x7fff001fed90 = v7659;

    // 0x18133af3c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7672;

    // 0x18133af5d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x817df5fafa812b33;

    // 0x18133af60: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18133af71: cmp r14, rax
    *(bytes<0>*)<sym> = 0x817df5fafa812b34;

    // 0x18133af8d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7685;

    // 0x18133af9a: cmp eax, 0x28
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x18133afb3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x18133aff0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x80;
    *(uint8_t*)0x7fff001fed1a = 0x3f;
    *(uint8_t*)0x7fff001fed19 = 0x4f;
    *(uint64_t*)0x7fff001fed18 = v7873;

    // 0x18133afff: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t398;
    *(uint8_t*)0x7fff001fed16 = t399;
    *(uint8_t*)0x7fff001fed15 = t400;
    *(uint8_t*)0x7fff001fed14 = t401;
    *(uint8_t*)0x7fff001fed13 = t402;
    *(uint8_t*)0x7fff001fed12 = t403;
    *(uint8_t*)0x7fff001fed11 = t404;
    *(uint64_t*)0x7fff001fed10 = v7886;

    // 0x18133b00e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t405;
    *(uint8_t*)0x7fff001fed0e = t406;
    *(uint8_t*)0x7fff001fed0d = t407;
    *(uint8_t*)0x7fff001fed0c = t408;
    *(uint8_t*)0x7fff001fed0b = t409;
    *(uint8_t*)0x7fff001fed0a = t410;
    *(uint8_t*)0x7fff001fed09 = t411;
    *(uint64_t*)0x7fff001fed08 = v7899;

    // 0x18133b01d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t412;
    *(uint8_t*)0x7fff001fed06 = t413;
    *(uint8_t*)0x7fff001fed05 = t414;
    *(uint8_t*)0x7fff001fed04 = t415;
    *(uint8_t*)0x7fff001fed03 = t416;
    *(uint8_t*)0x7fff001fed02 = t417;
    *(uint8_t*)0x7fff001fed01 = t418;
    *(uint64_t*)0x7fff001fed00 = v7912;

    // 0x18133b02c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7925;

    // 0x18133b038: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t419;
    *(uint8_t*)0x7fff001fecfe = t420;
    *(uint8_t*)0x7fff001fecfd = t421;
    *(uint8_t*)0x7fff001fecfc = t422;
    *(uint8_t*)0x7fff001fecfb = t423;
    *(uint8_t*)0x7fff001fecfa = t424;
    *(uint8_t*)0x7fff001fecf9 = t425;
    *(uint64_t*)0x7fff001fecf8 = v7938;

    // 0x18133b047: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t426;
    *(uint8_t*)0x7fff001fee06 = t427;
    *(uint8_t*)0x7fff001fee05 = t428;
    *(uint8_t*)0x7fff001fee04 = t429;
    *(uint8_t*)0x7fff001fee03 = t430;
    *(uint8_t*)0x7fff001fee02 = t431;
    *(uint8_t*)0x7fff001fee01 = t432;
    *(uint64_t*)0x7fff001fee00 = v7951;

    // 0x18133b053: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t433;
    *(uint8_t*)0x7fff001fecf6 = t434;
    *(uint8_t*)0x7fff001fecf5 = t435;
    *(uint8_t*)0x7fff001fecf4 = t436;
    *(uint8_t*)0x7fff001fecf3 = t437;
    *(uint8_t*)0x7fff001fecf2 = t438;
    *(uint8_t*)0x7fff001fecf1 = t439;
    *(uint64_t*)0x7fff001fecf0 = v7964;

    // 0x18133b062: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7977;

    // 0x18133b078: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7990;

    // 0x18133b085: cmp edi, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b09f: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b0c8: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v7720;

    // 0x18133b0cc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8135;

    // 0x18133b0f4: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x32529f;

    // 0x18133b105: mov eax, edx
    *(bytes<0>*)<sym> = t440;

    // 0x18133b107: shr eax, 0x1f
    *(bytes<0>*)<sym> = t441;

    // 0x18133b10a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t442;
    *(uint8_t*)0x7fff001fedee = t443;
    *(uint8_t*)0x7fff001feded = t444;
    *(uint8_t*)0x7fff001fedec = t445;
    *(uint8_t*)0x7fff001fedeb = t446;
    *(uint8_t*)0x7fff001fedea = t447;
    *(uint8_t*)0x7fff001fede9 = t448;
    *(uint64_t*)0x7fff001fede8 = v8228;

    // 0x18133b129: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7687;

    // 0x18133b12d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcf487c1fec69bdb1;

    // 0x18133b13e: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcf487c1fec69bdb2;

    // 0x18133b151: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t449;
    *(uint8_t*)0x7fff001fedae = t450;
    *(uint8_t*)0x7fff001fedad = t451;
    *(uint8_t*)0x7fff001fedac = t452;
    *(uint8_t*)0x7fff001fedab = t453;
    *(uint8_t*)0x7fff001fedaa = t454;
    *(uint8_t*)0x7fff001feda9 = t455;
    *(uint64_t*)0x7fff001feda8 = v8260;

    // 0x18133b15c: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v8328;

    // 0x18133b17c: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b190: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v7514;

    // 0x18133b19e: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b1c6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8484;

    // 0x18133b1e0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x18133b20e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t456;
    *(uint8_t*)0x7fff001fedce = t457;
    *(uint8_t*)0x7fff001fedcd = t458;
    *(uint8_t*)0x7fff001fedcc = t459;
    *(uint8_t*)0x7fff001fedcb = t460;
    *(uint8_t*)0x7fff001fedca = t461;
    *(uint8_t*)0x7fff001fedc9 = t462;
    *(uint64_t*)0x7fff001fedc8 = v8560;

    // 0x18133b212: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8305;

    // 0x18133b21d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8600;

    // 0x18133b236: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b24a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b26b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v8163;

    // 0x18133b291: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8751;

    // 0x18133b295: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x18133b2d4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t463;
    *(uint8_t*)0x7fff001fede6 = t464;
    *(uint8_t*)0x7fff001fede5 = t465;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint8_t*)0x7fff001fede3 = t467;
    *(uint8_t*)0x7fff001fede2 = t468;
    *(uint8_t*)0x7fff001fede1 = t469;
    *(uint64_t*)0x7fff001fede0 = v8818;

    // 0x18133b2dc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8856;

    // 0x18133b2e5: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b2f8: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b34d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x18133b44a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xab0dbc3a4f7a3ba9;

    // 0x18133b457: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9328;

    // 0x18133b466: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9348;

    // 0x18133b471: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9361;

    // 0x18133b4bc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xf9;
    *(uint8_t*)0x7fff001fed6e = 0x5c;
    *(uint8_t*)0x7fff001fed6d = 0x44;
    *(uint8_t*)0x7fff001fed6c = 0x38;
    *(uint8_t*)0x7fff001fed6b = 0xe9;
    *(uint8_t*)0x7fff001fed6a = 0xca;
    *(uint8_t*)0x7fff001fed69 = 0x61;
    *(uint64_t*)0x7fff001fed68 = v9449;

    // 0x18133b583: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9679;

    // 0x18133b5d7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa7316f4f0d630b4d;

    // 0x18133b5e5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9795;

    // 0x18133b634: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9888;

    // 0x18133b647: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9914;

    // 0x18133b658: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t470;
    *(uint8_t*)0x7fff001fee1e = t471;
    *(uint8_t*)0x7fff001fee1d = t472;
    *(uint8_t*)0x7fff001fee1c = t473;
    *(uint8_t*)0x7fff001fee1b = t474;
    *(uint8_t*)0x7fff001fee1a = t475;
    *(uint8_t*)0x7fff001fee19 = t476;
    *(uint64_t*)0x7fff001fee18 = v9869;

    // 0x18133b6e1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x18133b6f0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10114;

    // 0x18133b6fb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10132;

    // 0x18133b70f: cmp rdx, rax
    *(bytes<0>*)<sym> = t477;

    // 0x18133b754: cmp rdx, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x18133b76e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10263;

    // 0x18133b786: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10284;

    // 0x18133b7a1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10303;

    // 0x18133b7e1: mov dword ptr [r11 + rcx], ebx
    *(uint8_t*)0x7fff001fed73 = 0xdd;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint8_t*)0x7fff001fed70 = 0xd9;
    *(uint32_t*)0x7fff001fed70 = 0xdd5e71d9;

    // 0x18133b7f9: cmp r8, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x18133b806: and r14d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x18133b80f: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10419;

    // 0x18133b937: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10767;

    // 0x18133b983: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x30d160d795c6bc1e;

    // 0x18133b9c1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0xda;
    *(uint8_t*)0x7fff001feda5 = 0xe6;
    *(uint8_t*)0x7fff001feda4 = 0x9d;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v10939;

    // 0x18133b9fc: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10921;

    // 0x18133ba10: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t481;
    *(uint8_t*)0x7fff001fee0e = t482;
    *(uint8_t*)0x7fff001fee0d = t483;
    *(uint8_t*)0x7fff001fee0c = t484;
    *(uint8_t*)0x7fff001fee0b = t485;
    *(uint8_t*)0x7fff001fee0a = t486;
    *(uint8_t*)0x7fff001fee09 = t487;
    *(uint64_t*)0x7fff001fee08 = v11054;

    // 0x18133bac2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t488;
    *(uint8_t*)0x7fff001fedf6 = t489;
    *(uint8_t*)0x7fff001fedf5 = t490;
    *(uint8_t*)0x7fff001fedf4 = t491;
    *(uint8_t*)0x7fff001fedf3 = t492;
    *(uint8_t*)0x7fff001fedf2 = t493;
    *(uint8_t*)0x7fff001fedf1 = t494;
    *(uint64_t*)0x7fff001fedf0 = v11236;

    // 0x18133bade: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xd1;
    *(uint8_t*)0x7fff001fee1e = 0x20;
    *(uint8_t*)0x7fff001fee1d = 0xac;
    *(uint8_t*)0x7fff001fee1c = 0xee;
    *(uint8_t*)0x7fff001fee1b = 0xb2;
    *(uint8_t*)0x7fff001fee1a = 0xcb;
    *(uint8_t*)0x7fff001fee19 = 0xfc;
    *(uint64_t*)0x7fff001fee18 = v11269;

    // 0x18133bb18: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v11298;

    // 0x18133bb22: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11316;

    // 0x18133bb3e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11378;

    // 0x18133bb6d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11451;

    // 0x18133bb75: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11466;

    // 0x18133bbb1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11538;

    // 0x18133bbb8: and ecx, esi
    *(bytes<0>*)<sym> = t502;

    // 0x18133bbba: and ecx, 1
    *(bytes<0>*)<sym> = t503;

    // 0x18133bbd2: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v11588;

    // 0x18133bbd5: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
    *(uint64_t*)0x7fff001fee78 = v11578;

    // 0x18133bbee: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t518;
    *(uint8_t*)0x7fff001feebe = t519;
    *(uint8_t*)0x7fff001feebd = t520;
    *(uint8_t*)0x7fff001feebc = t521;
    *(uint8_t*)0x7fff001feebb = t522;
    *(uint8_t*)0x7fff001feeba = t523;
    *(uint8_t*)0x7fff001feeb9 = t524;
    *(uint64_t*)0x7fff001feeb8 = v11628;

    // 0x18133bc07: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t525;
    *(uint8_t*)0x7fff001feec6 = t526;
    *(uint8_t*)0x7fff001feec5 = t527;
    *(uint8_t*)0x7fff001feec4 = t528;
    *(uint8_t*)0x7fff001feec3 = t529;
    *(uint8_t*)0x7fff001feec2 = t530;
    *(uint8_t*)0x7fff001feec1 = t531;
    *(uint64_t*)0x7fff001feec0 = v11663;

    // 0x18133bc57: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t532;
    *(uint8_t*)0x7fff001fee06 = t533;
    *(uint8_t*)0x7fff001fee05 = t534;
    *(uint8_t*)0x7fff001fee04 = t535;
    *(uint8_t*)0x7fff001fee03 = t536;
    *(uint8_t*)0x7fff001fee02 = t537;
    *(uint8_t*)0x7fff001fee01 = t538;
    *(uint64_t*)0x7fff001fee00 = v11755;

    // 0x18133bc6f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11788;

    // 0x18133bcaf: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t539;
    *(uint8_t*)0x7fff001feee6 = t540;
    *(uint8_t*)0x7fff001feee5 = t541;
    *(uint8_t*)0x7fff001feee4 = t542;
    *(uint8_t*)0x7fff001feee3 = t543;
    *(uint8_t*)0x7fff001feee2 = t544;
    *(uint8_t*)0x7fff001feee1 = t545;
    *(uint64_t*)0x7fff001feee0 = v11864;

    // 0x18133bcd4: mov qword ptr [r15 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t546;
    *(uint8_t*)0x7fff001feefe = t547;
    *(uint8_t*)0x7fff001feefd = t548;
    *(uint8_t*)0x7fff001feefc = t549;
    *(uint8_t*)0x7fff001feefb = t550;
    *(uint8_t*)0x7fff001feefa = t551;
    *(uint8_t*)0x7fff001feef9 = t552;
    *(uint64_t*)0x7fff001feef8 = v11913;

    // 0x18133bcf3: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v11948;

    // 0x18133bd18: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v12015;

    // 0x18133bd25: movzx eax, al
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x18133bd75: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t569;
    *(uint8_t*)0x7fff001fefbe = t570;
    *(uint8_t*)0x7fff001fefbd = t571;
    *(uint8_t*)0x7fff001fefbc = t572;
    *(uint8_t*)0x7fff001fefbb = t573;
    *(uint8_t*)0x7fff001fefba = t574;
    *(uint8_t*)0x7fff001fefb9 = t575;
    *(uint64_t*)0x7fff001fefb8 = v12104;

    // 0x18133bdcd: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v12221;

    // 0x18133bde5: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12242;

    // 0x1803c67c7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1803c67cc;

    // 0x1803c67d4: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1803c67d9;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v12415;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v12373;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t597;
    *(uint8_t*)0x7fff001fefe6 = t598;
    *(uint8_t*)0x7fff001fefe5 = t599;
    *(uint8_t*)0x7fff001fefe4 = t600;
    *(uint8_t*)0x7fff001fefe3 = t601;
    *(uint8_t*)0x7fff001fefe2 = t602;
    *(uint8_t*)0x7fff001fefe1 = t603;
    *(uint64_t*)0x7fff001fefe0 = v12407;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t604;
```
