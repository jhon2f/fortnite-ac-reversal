# Devirtualized pseudocode — chain bdll_1803c69fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c69fc` |
| seed | `0xb46a1893af11f0f3` |
| insns_emulated | `4000` |
| expected_insns | `1435` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc8fe612bfac3efcf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1374 |
| raw mem_writes | 6527 |
| stmts after lifting | 3063 |
| constant-only writes before fold | 1737 |
| constant-only writes after fold  | 1737 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1076 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0xc431ce2d3f674838
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc8fe612bfac3efd1
```

## CSE common sub-expressions

```
    t1 = (v4222 - v4205)
    t2 = (v4224 - v2792)
    t3 = (v4243 - v4154)
    t4 = (v4251 + v4193)
    t5 = -(v4291)
    t6 = (v4283 + v4291)
    t7 = (v4303 + v4311)
    t8 = zext<?>(v4362)
    t9 = zext<?>(v4365)
   t10 = zext<?>(v4373)
   t11 = zext<?>(v4382)
   t12 = (v4390 >> 0x16)
   t13 = zext<?>(v4399)
   t14 = zext<?>(v4402)
   t15 = zext<?>(v4418)
   t16 = (v4419 << 0x16)
   t17 = (v4383 | v4429)
   t18 = zext<?>(v4443)
   t19 = (v4360 >> 0x2c)
   t20 = zext<?>(v4526)
   t21 = (v4527 << 0x2c)
   t22 = (v4436 & v4546)
   t23 = (v4548 | v4539)
   t24 = (v4564 + v4555)
   t25 = (v4572 - v4325)
   t26 = (v4580 + v4588)
   t27 = -(v4622)
   t28 = (v4614 + v4622)
   t29 = (v4634 + v4642)
   t30 = (v4658 - v4555)
   t31 = (v5285 - v4555)
   t32 = (v5281 + v4555)
   t33 = (v5287 - v5281)
   t34 = (v5361 - v5357)
   t35 = (v5363 - v5371)
   t36 = (v5373 - v5324)
   t37 = (v5381 + v5343)
   t38 = -(v5423)
   t39 = (v5413 + v5423)
   t40 = (v5435 + v5445)
   t41 = (v6565 ^ v6561)
   t42 = (v6567 * v6561)
   t43 = (v6578 >> 0x3c)
   t44 = (v6587 >> 0x20)
   t45 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
   t46 = (v6596 ^ v6574)
   t47 = (v6612 ^ v6610)
   t48 = (v6614 * v6610)
   t49 = (v6625 >> 0x3c)
   t50 = (v6634 >> 0x20)
   t51 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
   t52 = (v6603 * v6561)
   t53 = (v6643 ^ v6621)
   t54 = (v6654 * v6610)
   t55 = (v6650 ^ v6661)
   t56 = (v6674 ^ v6672)
   t57 = (v6676 * v6672)
   t58 = (v6687 >> 0x3c)
   t59 = (v6696 >> 0x20)
   t60 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
   t61 = (v6712 ^ v6665)
   t62 = (v6705 ^ v6683)
   t63 = (v6721 * v6672)
   t64 = (v6728 ^ v6661)
   t65 = (v6739 ^ v6732)
   t66 = (v6741 | v6714)
   t67 = (v6563 ^ v6755)
   t68 = (v6757 * v6755)
   t69 = (v6768 >> 0x3c)
   t70 = (v6777 >> 0x20)
   t71 = (v6779 >> (zext<64>(extract<7:0>(v6770)) & 0x3f))
   t72 = (v6786 ^ v6764)
   t73 = (v6793 * v6755)
   t74 = (v6800 ^ v6661)
   t75 = (v6811 ^ v6804)
   t76 = (v6813 | v6748)
   t77 = concat(extract<63:8>(v6820), ((v6825 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, (0x1 & ((v6825 == 0) ? 0x1 : 0x0)))
   t79 = (v8196 >> 0x2c)
   t80 = zext<?>(v8207)
   t81 = zext<?>(v8210)
   t82 = zext<?>(v8218)
   t83 = zext<?>(v8227)
   t84 = (v8236 - v8194)
   t85 = (v8228 << 0x2c)
   t86 = (v8259 & v8194)
   t87 = (v8261 - v8268)
   t88 = (v8281 + v8252)
   t89 = zext<?>(v8350)
   t90 = zext<?>(v8358)
   t91 = zext<?>(v8361)
   t92 = zext<?>(v8370)
   t93 = zext<?>(v8373)
   t94 = (v8500 * v8346)
   t95 = (v8160 ^ v8532)
   t96 = (v8186 ^ v8532)
   t97 = (v8532 - v4513)
   t98 = -(v8374)
   t99 = (v8614 + v8595)
  t100 = (v8517 - v4483)
  t101 = (v8868 - v8870)
  t102 = (v8903 >> 0x2b)
  t103 = (v8905 - v8912)
  t104 = -(v8939)
  t105 = (v8552 - v8912)
  t106 = (v8974 - v8935)
  t107 = (v9002 - v8998)
  t108 = (v9043 - v8901)
  t109 = (v9045 - v9026)
  t110 = -(v9069)
  t111 = (v9112 - v9106)
  t112 = (v9134 - v9136)
  t113 = (v9181 - v9177)
  t114 = (v9138 - v9177)
  t115 = (v9212 - v9197)
  t116 = (v9298 - v9300)
  t117 = (v9316 - v9300)
  t118 = (v9300 + v9312)
  t119 = (v9318 - v9312)
  t120 = (v9302 - v9312)
  t121 = (v9326 + v9350)
  t122 = (v9342 - v9350)
  t123 = (v9442 + v9354)
  t124 = (v9482 - v9374)
  t125 = (v9492 + v9484)
  t126 = (v9515 + v9509)
  t127 = (v8935 + v8912)
  t128 = (v9552 + v8998)
  t129 = (v9587 + v8268)
  t130 = (v9597 + v9106)
  t131 = (v9650 - v9652)
  t132 = (v9662 + v9652)
  t133 = (v9685 + v9177)
  t134 = (v9687 + v9197)
  t135 = (v9744 - v9728)
  t136 = (v9746 - v9740)
  t137 = (v9754 + v9780)
  t138 = -(v9780)
  t139 = (v9800 + v9784)
  t140 = (v9823 + v9825)
  t141 = (v9835 - v9827)
  t142 = (v9849 - v9827)
  t143 = (v9883 - v9875)
  t144 = (v9859 + v9893)
  t145 = (v9885 - v9893)
  t146 = (v9913 + v9897)
  t147 = (v9936 - v9938)
  t148 = (v9948 + v9938)
  t149 = (v9971 - v9973)
  t150 = (v9975 - v9983)
  t151 = (v9973 + v9997)
  t152 = (v10013 - v9997)
  t153 = (v10023 - v10005)
  t154 = (v10005 + v10033)
  t155 = (v10015 - v10033)
  t156 = (v10053 + v10037)
  t157 = (v10078 - v10076)
  t158 = (v10080 - v10088)
  t159 = (v10076 + v10088)
  t160 = (v10117 - v10088)
  t161 = (v10143 + v10127)
  t162 = (v10491 * v10489)
  t163 = (v10497 >> 0x20)
  t164 = (v10506 >> 0x3c)
  t165 = (v10499 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t166 = (v10515 ^ v10493)
  t167 = (v10524 * v10489)
  t168 = (v10531 ^ v10487)
  t169 = (v10542 * v10535)
  t170 = -(v10544)
  t171 = (v10560 * v10535)
  t172 = -(v10562)
  t173 = (v10578 * v10535)
  t174 = -(v10580)
  t175 = (v10596 * v10535)
  t176 = (v10602 ^ v10487)
  t177 = (v10604 ^ v10598)
  t178 = (v10618 * v10535)
  t179 = (v10624 - v10620)
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2056)
  t195 = extract<55:48>(v2056)
  t196 = extract<47:40>(v2056)
  t197 = extract<39:32>(v2056)
  t198 = extract<31:24>(v2056)
  t199 = extract<23:16>(v2056)
  t200 = extract<15:8>(v2056)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2055)
  t216 = extract<55:48>(v2055)
  t217 = extract<47:40>(v2055)
  t218 = extract<39:32>(v2055)
  t219 = extract<31:24>(v2055)
  t220 = extract<23:16>(v2055)
  t221 = extract<15:8>(v2055)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2247)
  t237 = extract<55:48>(v2247)
  t238 = extract<47:40>(v2247)
  t239 = extract<39:32>(v2247)
  t240 = extract<31:24>(v2247)
  t241 = extract<23:16>(v2247)
  t242 = extract<15:8>(v2247)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2988)
  t265 = extract<55:48>(v2988)
  t266 = extract<47:40>(v2988)
  t267 = extract<39:32>(v2988)
  t268 = extract<31:24>(v2988)
  t269 = extract<23:16>(v2988)
  t270 = extract<15:8>(v2988)
  t271 = extract<63:56>(v3001)
  t272 = extract<55:48>(v3001)
  t273 = extract<47:40>(v3001)
  t274 = extract<39:32>(v3001)
  t275 = extract<31:24>(v3001)
  t276 = extract<23:16>(v3001)
  t277 = extract<15:8>(v3001)
  t278 = extract<63:56>(v3027)
  t279 = extract<55:48>(v3027)
  t280 = extract<47:40>(v3027)
  t281 = extract<39:32>(v3027)
  t282 = extract<31:24>(v3027)
  t283 = extract<23:16>(v3027)
  t284 = extract<15:8>(v3027)
  t285 = extract<63:56>(v3040)
  t286 = extract<55:48>(v3040)
  t287 = extract<47:40>(v3040)
  t288 = extract<39:32>(v3040)
  t289 = extract<31:24>(v3040)
  t290 = extract<23:16>(v3040)
  t291 = extract<15:8>(v3040)
  t292 = extract<63:56>(v3053)
  t293 = extract<55:48>(v3053)
  t294 = extract<47:40>(v3053)
  t295 = extract<39:32>(v3053)
  t296 = extract<31:24>(v3053)
  t297 = extract<23:16>(v3053)
  t298 = extract<15:8>(v3053)
  t299 = extract<63:56>(v3066)
  t300 = extract<55:48>(v3066)
  t301 = extract<47:40>(v3066)
  t302 = extract<39:32>(v3066)
  t303 = extract<31:24>(v3066)
  t304 = extract<23:16>(v3066)
  t305 = extract<15:8>(v3066)
  t306 = extract<63:56>(v3079)
  t307 = extract<55:48>(v3079)
  t308 = extract<47:40>(v3079)
  t309 = extract<39:32>(v3079)
  t310 = extract<31:24>(v3079)
  t311 = extract<23:16>(v3079)
  t312 = extract<15:8>(v3079)
  t313 = extract<63:56>(v3105)
  t314 = extract<55:48>(v3105)
  t315 = extract<47:40>(v3105)
  t316 = extract<39:32>(v3105)
  t317 = extract<31:24>(v3105)
  t318 = extract<23:16>(v3105)
  t319 = extract<15:8>(v3105)
  t320 = extract<63:56>(v3118)
  t321 = extract<55:48>(v3118)
  t322 = extract<47:40>(v3118)
  t323 = extract<39:32>(v3118)
  t324 = extract<31:24>(v3118)
  t325 = extract<23:16>(v3118)
  t326 = extract<15:8>(v3118)
  t327 = extract<63:56>(v3144)
  t328 = extract<55:48>(v3144)
  t329 = extract<47:40>(v3144)
  t330 = extract<39:32>(v3144)
  t331 = extract<31:24>(v3144)
  t332 = extract<23:16>(v3144)
  t333 = extract<15:8>(v3144)
  t334 = extract<63:56>(v3606)
  t335 = extract<55:48>(v3606)
  t336 = extract<47:40>(v3606)
  t337 = extract<39:32>(v3606)
  t338 = extract<31:24>(v3606)
  t339 = extract<23:16>(v3606)
  t340 = extract<15:8>(v3606)
  t341 = extract<31:0>(v4360)
  t342 = (v4362 & 0x3fffff)
  t343 = (extract<31:0>(v4220) + 0x8)
  t344 = (v4373 & 0x3fffff)
  t345 = extract<31:0>(v4392)
  t346 = (v4399 & 0x3fffff)
  t347 = (v4382 - v4365)
  t348 = (extract<31:0>(v4392) + zext<?>(v4412))
  t349 = (v4418 & 0x3fffff)
  t350 = (v4443 - v4402)
  t351 = (extract<31:0>(v4451) + zext<?>(v4460))
  t352 = extract<31:0>(v8198)
  t353 = (v8207 | 0x1ffff)
  t354 = (extract<31:0>(v8198) - v8210)
  t355 = (v8218 + 0x1ffff)
  t356 = extract<63:56>(v8268)
  t357 = extract<55:48>(v8268)
  t358 = extract<47:40>(v8268)
  t359 = extract<39:32>(v8268)
  t360 = extract<31:24>(v8268)
  t361 = extract<23:16>(v8268)
  t362 = extract<15:8>(v8268)
  t363 = extract<63:56>(v8289)
  t364 = extract<55:48>(v8289)
  t365 = extract<47:40>(v8289)
  t366 = extract<39:32>(v8289)
  t367 = extract<31:24>(v8289)
  t368 = extract<23:16>(v8289)
  t369 = extract<15:8>(v8289)
  t370 = (extract<31:0>(v8348) & extract<31:0>(v8346))
  t371 = extract<31:0>(v8346)
  t372 = (v8358 & 0xffffff00)
  t373 = extract<7:0>(v8350)
  t374 = zext<?>(v8369)
  t375 = (v8370 | v8361)
  t376 = extract<63:56>(v8374)
  t377 = extract<55:48>(v8374)
  t378 = extract<47:40>(v8374)
  t379 = extract<39:32>(v8374)
  t380 = extract<31:24>(v8373)
  t381 = extract<23:16>(v8373)
  t382 = extract<15:8>(v8373)
  t383 = extract<63:56>(v8502)
  t384 = extract<55:48>(v8502)
  t385 = extract<47:40>(v8502)
  t386 = extract<39:32>(v8502)
  t387 = extract<31:24>(v8502)
  t388 = extract<23:16>(v8502)
  t389 = extract<15:8>(v8502)
  t390 = extract<63:56>(v8534)
  t391 = extract<55:48>(v8534)
  t392 = extract<47:40>(v8534)
  t393 = extract<39:32>(v8534)
  t394 = extract<31:24>(v8534)
  t395 = extract<23:16>(v8534)
  t396 = extract<15:8>(v8534)
  t397 = extract<63:56>(v8559)
  t398 = extract<55:48>(v8559)
  t399 = extract<47:40>(v8559)
  t400 = extract<39:32>(v8559)
  t401 = extract<31:24>(v8559)
  t402 = extract<23:16>(v8559)
  t403 = extract<15:8>(v8559)
  t404 = extract<63:56>(v8578)
  t405 = extract<55:48>(v8578)
  t406 = extract<47:40>(v8578)
  t407 = extract<39:32>(v8578)
  t408 = extract<31:24>(v8578)
  t409 = extract<23:16>(v8578)
  t410 = extract<15:8>(v8578)
  t411 = extract<63:56>(v8595)
  t412 = extract<55:48>(v8595)
  t413 = extract<47:40>(v8595)
  t414 = extract<39:32>(v8595)
  t415 = extract<31:24>(v8595)
  t416 = extract<23:16>(v8595)
  t417 = extract<15:8>(v8595)
  t418 = extract<63:56>(v8626)
  t419 = extract<55:48>(v8626)
  t420 = extract<47:40>(v8626)
  t421 = extract<39:32>(v8626)
  t422 = extract<31:24>(v8626)
  t423 = extract<23:16>(v8626)
  t424 = extract<15:8>(v8626)
  t425 = extract<63:56>(v8641)
  t426 = extract<55:48>(v8641)
  t427 = extract<47:40>(v8641)
  t428 = extract<39:32>(v8641)
  t429 = extract<31:24>(v8641)
  t430 = extract<23:16>(v8641)
  t431 = extract<15:8>(v8641)
  t432 = extract<63:56>(v8660)
  t433 = extract<55:48>(v8660)
  t434 = extract<47:40>(v8660)
  t435 = extract<39:32>(v8660)
  t436 = extract<31:24>(v8660)
  t437 = extract<23:16>(v8660)
  t438 = extract<15:8>(v8660)
  t439 = extract<63:56>(v8912)
  t440 = extract<55:48>(v8912)
  t441 = extract<47:40>(v8912)
  t442 = extract<39:32>(v8912)
  t443 = extract<31:24>(v8912)
  t444 = extract<23:16>(v8912)
  t445 = extract<15:8>(v8912)
  t446 = extract<63:56>(v9026)
  t447 = extract<55:48>(v9026)
  t448 = extract<47:40>(v9026)
  t449 = extract<39:32>(v9026)
  t450 = extract<31:24>(v9026)
  t451 = extract<23:16>(v9026)
  t452 = extract<15:8>(v9026)
  t453 = extract<63:56>(v9197)
  t454 = extract<55:48>(v9197)
  t455 = extract<47:40>(v9197)
  t456 = extract<39:32>(v9197)
  t457 = extract<31:24>(v9197)
  t458 = extract<23:16>(v9197)
  t459 = extract<15:8>(v9197)
  t460 = extract<63:56>(v9446)
  t461 = extract<55:48>(v9446)
  t462 = extract<47:40>(v9446)
  t463 = extract<39:32>(v9446)
  t464 = extract<31:24>(v9446)
  t465 = extract<23:16>(v9446)
  t466 = extract<15:8>(v9446)
  t467 = extract<63:56>(v9523)
  t468 = extract<55:48>(v9523)
  t469 = extract<47:40>(v9523)
  t470 = extract<39:32>(v9523)
  t471 = extract<31:24>(v9523)
  t472 = extract<23:16>(v9523)
  t473 = extract<15:8>(v9523)
  t474 = extract<63:56>(v9568)
  t475 = extract<55:48>(v9568)
  t476 = extract<47:40>(v9568)
  t477 = extract<39:32>(v9568)
  t478 = extract<31:24>(v9568)
  t479 = extract<23:16>(v9568)
  t480 = extract<15:8>(v9568)
  t481 = extract<63:56>(v9613)
  t482 = extract<55:48>(v9613)
  t483 = extract<47:40>(v9613)
  t484 = extract<39:32>(v9613)
  t485 = extract<31:24>(v9613)
  t486 = extract<23:16>(v9613)
  t487 = extract<15:8>(v9613)
  t488 = extract<63:56>(v9666)
  t489 = extract<55:48>(v9666)
  t490 = extract<47:40>(v9666)
  t491 = extract<39:32>(v9666)
  t492 = extract<31:24>(v9666)
  t493 = extract<23:16>(v9666)
  t494 = extract<15:8>(v9666)
  t495 = extract<63:56>(v9705)
  t496 = extract<55:48>(v9705)
  t497 = extract<47:40>(v9705)
  t498 = extract<39:32>(v9705)
  t499 = extract<31:24>(v9705)
  t500 = extract<23:16>(v9705)
  t501 = extract<15:8>(v9705)
  t502 = extract<63:56>(v9804)
  t503 = extract<55:48>(v9804)
  t504 = extract<47:40>(v9804)
  t505 = extract<39:32>(v9804)
  t506 = extract<31:24>(v9804)
  t507 = extract<23:16>(v9804)
  t508 = extract<15:8>(v9804)
  t509 = extract<63:56>(v9917)
  t510 = extract<55:48>(v9917)
  t511 = extract<47:40>(v9917)
  t512 = extract<39:32>(v9917)
  t513 = extract<31:24>(v9917)
  t514 = extract<23:16>(v9917)
  t515 = extract<15:8>(v9917)
  t516 = extract<63:56>(v9952)
  t517 = extract<55:48>(v9952)
  t518 = extract<47:40>(v9952)
  t519 = extract<39:32>(v9952)
  t520 = extract<31:24>(v9952)
  t521 = extract<23:16>(v9952)
  t522 = extract<15:8>(v9952)
  t523 = extract<63:56>(v10057)
  t524 = extract<55:48>(v10057)
  t525 = extract<47:40>(v10057)
  t526 = extract<39:32>(v10057)
  t527 = extract<31:24>(v10057)
  t528 = extract<23:16>(v10057)
  t529 = extract<15:8>(v10057)
  t530 = extract<63:56>(v10147)
  t531 = extract<55:48>(v10147)
  t532 = extract<47:40>(v10147)
  t533 = extract<39:32>(v10147)
  t534 = extract<31:24>(v10147)
  t535 = extract<23:16>(v10147)
  t536 = extract<15:8>(v10147)
  t537 = extract<63:56>(v10363)
  t538 = extract<55:48>(v10363)
  t539 = extract<47:40>(v10363)
  t540 = extract<39:32>(v10363)
  t541 = extract<31:24>(v10363)
  t542 = extract<23:16>(v10363)
  t543 = extract<15:8>(v10363)
  t544 = extract<63:56>(v10367)
  t545 = extract<55:48>(v10367)
  t546 = extract<47:40>(v10367)
  t547 = extract<39:32>(v10367)
  t548 = extract<31:24>(v10367)
  t549 = extract<23:16>(v10367)
  t550 = extract<15:8>(v10367)
  t551 = extract<63:56>(v10383)
  t552 = extract<55:48>(v10383)
  t553 = extract<47:40>(v10383)
  t554 = extract<39:32>(v10383)
  t555 = extract<31:24>(v10383)
  t556 = extract<23:16>(v10383)
  t557 = extract<15:8>(v10383)
  t558 = extract<63:56>(v10341)
  t559 = extract<55:48>(v10341)
  t560 = extract<47:40>(v10341)
  t561 = extract<39:32>(v10341)
  t562 = extract<31:24>(v10341)
  t563 = extract<23:16>(v10341)
  t564 = extract<15:8>(v10341)
  t565 = extract<63:56>(v10375)
  t566 = extract<55:48>(v10375)
  t567 = extract<47:40>(v10375)
  t568 = extract<39:32>(v10375)
  t569 = extract<31:24>(v10375)
  t570 = extract<23:16>(v10375)
  t571 = extract<15:8>(v10375)
  t572 = extract<7:0>(v10620)
  t573 = (0x2 * extract<7:0>(v10620))
  t574 = (0x3 * extract<7:0>(v10620))
  t575 = (0x4 * extract<7:0>(v10620))
  t576 = (0x5 * extract<7:0>(v10620))
  t577 = (0x6 * extract<7:0>(v10620))
  t578 = (0x7 * extract<7:0>(v10620))
  t579 = (0x8 * extract<7:0>(v10620))
  t580 = (0x9 * extract<7:0>(v10620))
  t581 = (0xa * extract<7:0>(v10620))
  t582 = (0xb * extract<7:0>(v10620))
  t583 = (0xc * extract<7:0>(v10620))
  t584 = (0xd * extract<7:0>(v10620))
  t585 = (0xe * extract<7:0>(v10620))
  t586 = (0xf * extract<7:0>(v10620))
  t587 = (0x10 * extract<7:0>(v10620))
  t588 = (0x11 * extract<7:0>(v10620))
  t589 = (0x12 * extract<7:0>(v10620))
  t590 = (0x13 * extract<7:0>(v10620))
  t591 = (0x14 * extract<7:0>(v10620))
  t592 = (0x15 * extract<7:0>(v10620))
  t593 = (0x16 * extract<7:0>(v10620))
  t594 = (0x17 * extract<7:0>(v10620))
  t595 = (0x18 * extract<7:0>(v10620))
  t596 = (0x19 * extract<7:0>(v10620))
  t597 = (0x1a * extract<7:0>(v10620))
  t598 = (0x1b * extract<7:0>(v10620))
  t599 = (0x1c * extract<7:0>(v10620))
  t600 = (0x1d * extract<7:0>(v10620))
  t601 = (0x1e * extract<7:0>(v10620))
  t602 = (0x1f * extract<7:0>(v10620))
  t603 = (0x20 * extract<7:0>(v10620))
  t604 = (0x21 * extract<7:0>(v10620))
  t605 = (0x22 * extract<7:0>(v10620))
  t606 = (0x23 * extract<7:0>(v10620))
  t607 = (0x24 * extract<7:0>(v10620))
  t608 = (0x25 * extract<7:0>(v10620))
  t609 = (0x26 * extract<7:0>(v10620))
  t610 = (0x27 * extract<7:0>(v10620))
  t611 = (0x28 * extract<7:0>(v10620))
  t612 = (0x29 * extract<7:0>(v10620))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800501e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181657fbd: mov rbp, rsp
    rbp = v2770;

    // 0x181657fc7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181657fcf: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181657fe4: mov rdx, rbx
    rdx = v2792;

    // 0x181657ff8: mov rdx, r9
    rdx = v2828;

    // 0x18165801e: mov r8, rsi
    r8 = v2873;

    // 0x18165803c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18165805e: or rsi, r8
    rsi = v2875;

    // 0x181658061: imul rcx, rsi
    rcx = v2848;

    // 0x18165806b: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x181658077: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181658083: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18165808f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18165809b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816580a7: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816580b3: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x1816580c2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816580dd: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x1816580ec: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1816580fb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181658107: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x181658131: mov rcx, r9
    rcx = v2828;

    // 0x181658144: imul rdx, rsi
    rdx = v3191;

    // 0x181658169: mov rcx, r9
    rcx = v2828;

    // 0x18165817c: imul rdx, rsi
    rdx = v3253;

    // 0x1816581a1: mov rcx, r9
    rcx = v2828;

    // 0x1816581b4: imul rdx, rsi
    rdx = v3315;

    // 0x1816581d9: mov rcx, r9
    rcx = v2828;

    // 0x1816581ec: imul rdx, rsi
    rdx = v3377;

    // 0x181658211: mov rcx, r9
    rcx = v2828;

    // 0x181658224: imul rdx, rsi
    rdx = v3439;

    // 0x181658249: mov rcx, r9
    rcx = v2828;

    // 0x18165825c: imul rdx, rsi
    rdx = v3501;

    // 0x181658281: mov rcx, r9
    rcx = v2828;

    // 0x181658294: imul rdx, rsi
    rdx = v3563;

    // 0x181658298: mov r8, rsi
    r8 = v2961;

    // 0x1816582af: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3079;

    // 0x1816582c4: mov rax, r9
    rax = v2828;

    // 0x1816582f4: imul rdx, r8
    rdx = v3640;

    // 0x181658337: mov r14, rdi
    r14 = v2794;

    // 0x18165833e: mov rsi, r9
    rsi = v2828;

    // 0x18165835e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3014;

    // 0x18165836b: mov rsi, rdx
    rsi = v3756;

    // 0x18165836e: imul rsi, r8
    rsi = v3791;

    // 0x18165838e: mov rdi, qword ptr [rbp - 8]
    rdi = v2905;

    // 0x181658392: imul r11, rdi
    r11 = v3815;

    // 0x18165839c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3853;

    // 0x1816583ce: imul rsi, rdi
    rsi = v3900;

    // 0x1816583ed: mov rdi, r14
    rdi = v3740;

    // 0x1816583f3: mov rax, r9
    rax = v2828;

    // 0x181658406: imul rcx, r8
    rcx = v3966;

    // 0x18165841d: mov rax, r9
    rax = v2828;

    // 0x181658430: imul rcx, r8
    rcx = v4015;

    // 0x18165844e: mov rax, r9
    rax = v2828;

    // 0x181658461: imul rcx, r8
    rcx = v4075;

    // 0x181658478: mov rax, r9
    rax = v2828;

    // 0x18165848b: imul rcx, r8
    rcx = v4124;

    // 0x1816584a6: mov rax, r9
    rax = v2828;

    // 0x1816584bd: mov rsi, rax
    rsi = v4195;

    // 0x1816584c0: imul rsi, r8
    rsi = v4203;

    // 0x1816584c8: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3001;

    // 0x1816584cf: mov r11, r15
    r11 = v4220;

    // 0x1816584d2: sub r11, rsi
    r11 = t1;

    // 0x1816584d9: sub r11, rbx
    r11 = t2;

    // 0x1816584dc: sub r11, rdx
    r11 = t3;

    // 0x1816584df: add r11, rcx
    r11 = t4;

    // 0x1816584eb: imul r11, qword ptr [rbp - 8]
    r11 = v4259;

    // 0x1816584f0: sub rax, r11
    rax = t5;

    // 0x1816584f3: add rdx, r11
    rdx = t6;

    // 0x1816584f6: imul rax, qword ptr [rbp - 0x10]
    rax = v4295;

    // 0x1816584fb: add rdx, rax
    rdx = t7;

    // 0x18165850b: mov rsi, r9
    rsi = v2828;

    // 0x18165851e: mov r9, rsi
    r9 = v4344;

    // 0x181658521: imul r9, r8
    r9 = v4352;

    // 0x18165852b: mov r8, r15
    r8 = v4220;

    // 0x18165852e: mov edi, r8d
    rdi = t8;

    // 0x181658531: and edi, r11d
    rdi = t9;

    // 0x181658534: add r15d, 8
    r15 = t10;

    // 0x181658538: and r15d, r11d
    r15 = t11;

    // 0x18165853b: mov rax, r8
    rax = v4360;

    // 0x18165853e: shr rax, 0x16
    rax = t12;

    // 0x181658542: mov ebx, eax
    rbx = t13;

    // 0x181658544: and ebx, r11d
    rbx = t14;

    // 0x18165854a: adc eax, 0
    rax = t15;

    // 0x18165854d: mov edi, eax
    rdi = t15;

    // 0x18165854f: shl rax, 0x16
    rax = t16;

    // 0x181658553: or r15, rax
    r15 = t17;

    // 0x181658556: and edi, r11d
    rdi = t18;

    // 0x181658559: shr r8, 0x2c
    r8 = t19;

    // 0x181658569: mov rdi, qword ptr [rdi + r10]
    rdi = v3922;

    // 0x18165857e: mov rdi, qword ptr [rdi + r14]
    rdi = v3922;

    // 0x181658593: mov rdi, qword ptr [rdi + r12]
    rdi = v3922;

    // 0x1816585a8: mov rdi, qword ptr [rdi + r13]
    rdi = v3922;

    // 0x1816585b3: adc r8d, 0
    r8 = t20;

    // 0x1816585c1: mov rdx, qword ptr [rdi + rdx]
    rdx = v3922;

    // 0x1816585c5: shl r8, 0x2c
    r8 = t21;

    // 0x1816585d3: and r15, r10
    r15 = t22;

    // 0x1816585d6: or r15, r8
    r15 = t23;

    // 0x1816585d9: mov rax, qword ptr [rbp - 0x30]
    rax = v2807;

    // 0x1816585e0: add rax, r15
    rax = t24;

    // 0x1816585e3: sub rax, rcx
    rax = t25;

    // 0x1816585f0: add rax, rdi
    rax = t26;

    // 0x1816585fd: imul rax, qword ptr [rbp - 8]
    rax = v4590;

    // 0x181658602: sub rsi, rax
    rsi = t27;

    // 0x181658605: add rcx, rax
    rcx = t28;

    // 0x181658608: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4626;

    // 0x18165860d: add rcx, rsi
    rcx = t29;

    // 0x18165861a: mov rdi, qword ptr [rax + rcx]
    rdi = v3922;

    // 0x181658625: sub r14, r15
    r14 = t30;

    // 0x181658628: mov rax, rdx
    rax = v4537;

    // 0x18165863b: mov rsi, rax
    rsi = v4668;

    // 0x18165863e: mov r9, rax
    r9 = v4668;

    // 0x181658645: mov rcx, rdi
    rcx = v4656;

    // 0x181658673: or r12, rdx
    r12 = v4796;

    // 0x181658679: mov rdx, r9
    rdx = v4706;

    // 0x1816586d0: or r12, rsi
    r12 = v4977;

    // 0x1816586dd: mov rsi, r12
    rsi = v4991;

    // 0x1816586e0: xor rsi, rdx
    rsi = v4998;

    // 0x1816586e7: mov rcx, rsi
    rcx = v5009;

    // 0x1816586ee: mov rax, rsi
    rax = v5009;

    // 0x181658709: mov rsi, r12
    rsi = v4991;

    // 0x18165870c: xor rsi, rdx
    rsi = v5049;

    // 0x181658713: mov rcx, rsi
    rcx = v5060;

    // 0x18165871a: mov rdi, rsi
    rdi = v5060;

    // 0x181658745: mov rdi, r12
    rdi = v4991;

    // 0x181658748: xor rdi, rdx
    rdi = v5116;

    // 0x18165874f: mov rcx, rdi
    rcx = v5127;

    // 0x181658756: mov r8, rdi
    r8 = v5127;

    // 0x181658779: or rcx, rsi
    rcx = v5109;

    // 0x181658789: xor r12, rsi
    r12 = v5199;

    // 0x181658790: mov rcx, r12
    rcx = v5208;

    // 0x181658797: mov rdi, r12
    rdi = v5208;

    // 0x1816587bf: imul rcx, r14
    rcx = v4660;

    // 0x1816587ca: sub rdx, r15
    rdx = t31;

    // 0x1816587cd: lea rax, [rcx + r15]
    rax = t32;

    // 0x1816587d1: sub rdx, rcx
    rdx = t33;

    // 0x1816587d4: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5297;

    // 0x1816587e7: mov r8, qword ptr [rbp - 0x40]
    r8 = v3945;

    // 0x1816587ee: mov r13, qword ptr [rbp - 0x68]
    r13 = v2828;

    // 0x1816587f2: mov rcx, r13
    rcx = v5331;

    // 0x181658805: mov rsi, rcx
    rsi = v5345;

    // 0x181658808: mov r10, qword ptr [rbp - 0x20]
    r10 = v3742;

    // 0x18165880c: imul rsi, r10
    rsi = v5353;

    // 0x181658810: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3040;

    // 0x181658814: sub rdi, rsi
    rdi = t34;

    // 0x181658817: mov r12, qword ptr [rbp - 0x28]
    r12 = v2792;

    // 0x18165881b: sub rdi, r12
    rdi = t35;

    // 0x18165881e: sub rdi, rax
    rdi = t36;

    // 0x181658821: add rdi, rdx
    rdi = t37;

    // 0x18165882d: mov rsi, qword ptr [rbp - 8]
    rsi = v2905;

    // 0x181658831: imul rdi, rsi
    rdi = v5389;

    // 0x181658835: sub rcx, rdi
    rcx = t38;

    // 0x181658838: add rax, rdi
    rax = t39;

    // 0x18165883b: mov r14, qword ptr [rbp - 0x10]
    r14 = v2873;

    // 0x18165883f: imul rcx, r14
    rcx = v5427;

    // 0x181658843: add rax, rcx
    rax = t40;

    // 0x181658850: mov r9, qword ptr [rcx + rax]
    r9 = v4706;

    // 0x181658861: mov rcx, r13
    rcx = v5331;

    // 0x181658874: mov rdx, rcx
    rdx = v5482;

    // 0x181658877: imul rdx, r10
    rdx = v5490;

    // 0x181658888: mov r8, r9
    r8 = v5459;

    // 0x18165888b: mov r10, r9
    r10 = v5459;

    // 0x1816588af: mov r8, r10
    r8 = v5516;

    // 0x1816588ca: mov r9, qword ptr [rbp - 0x30]
    r9 = v2807;

    // 0x1816588ea: mov rdx, rsi
    rdx = v5421;

    // 0x1816588ed: imul r9, rsi
    r9 = v5657;

    // 0x1816588f7: imul rcx, r14
    rcx = v5695;

    // 0x181658908: mov r10, qword ptr [rcx + rax]
    r10 = v4706;

    // 0x181658916: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3131;

    // 0x18165891e: add rax, r13
    rax = v5331;

    // 0x18165892b: mov r15, qword ptr [rbp - 0x40]
    r15 = v3945;

    // 0x18165894a: imul rcx, rax
    rcx = v5764;

    // 0x18165895f: add rsi, rax
    rsi = v5787;

    // 0x181658962: mov r8, rax
    r8 = v5797;

    // 0x181658976: mov rsi, r10
    rsi = v5725;

    // 0x181658980: mov rcx, rsi
    rcx = v5841;

    // 0x181658987: mov rdx, rsi
    rdx = v5841;

    // 0x18165899b: mov r9, r10
    r9 = v5725;

    // 0x18165899e: mov r11, r10
    r11 = v5725;

    // 0x1816589a8: mov rcx, r9
    rcx = v5883;

    // 0x1816589af: mov r10, r9
    r10 = v5883;

    // 0x1816589e1: mov rsi, r11
    rsi = v5874;

    // 0x1816589eb: mov rcx, rsi
    rcx = v5962;

    // 0x1816589f2: mov r9, rsi
    r9 = v5962;

    // 0x181658a1d: mov r9, r11
    r9 = v5874;

    // 0x181658a2b: mov rcx, r9
    rcx = v6040;

    // 0x181658a32: mov r10, r9
    r10 = v6040;

    // 0x181658a6f: mov r9, r11
    r9 = v5874;

    // 0x181658a79: mov rcx, r9
    rcx = v6144;

    // 0x181658a80: mov r10, r9
    r10 = v6144;

    // 0x181658ab9: mov rsi, r8
    rsi = v5809;

    // 0x181658abc: mov r11, r8
    r11 = v5809;

    // 0x181658abf: xor r11, rdi
    r11 = v6221;

    // 0x181658ac6: mov rcx, r11
    rcx = v6234;

    // 0x181658acd: mov rdx, r11
    rdx = v6234;

    // 0x181658ae1: mov r10, r8
    r10 = v5809;

    // 0x181658ae4: xor r10, r9
    r10 = v6263;

    // 0x181658aeb: mov rcx, r10
    rcx = v6274;

    // 0x181658af2: mov rbx, r10
    rbx = v6274;

    // 0x181658b0d: mov r13, qword ptr [rbp - 0x20]
    r13 = v3742;

    // 0x181658b25: sub r8, r12
    r8 = v6347;

    // 0x181658b30: imul r8, rcx
    r8 = v6359;

    // 0x181658b56: mov r9, rsi
    r9 = v6223;

    // 0x181658b59: xor r9, rdi
    r9 = v6403;

    // 0x181658b60: mov rcx, r9
    rcx = v6414;

    // 0x181658b67: mov r10, r9
    r10 = v6414;

    // 0x181658b95: mov r10, rsi
    r10 = v6223;

    // 0x181658b9f: xor r10, r9
    r10 = v6473;

    // 0x181658ba6: mov rcx, r10
    rcx = v6495;

    // 0x181658bad: mov r11, r10
    r11 = v6495;

    // 0x181658bde: mov rax, qword ptr [rbp - 0xc0]
    rax = v2988;

    // 0x181658be5: mov r9, rax
    r9 = v6563;

    // 0x181658be8: xor r9, r15
    r9 = t41;

    // 0x181658beb: imul r9, r15
    r9 = t42;

    // 0x181658bef: mov rcx, r9
    rcx = v6574;

    // 0x181658bf2: shr rcx, 0x3c
    rcx = t43;

    // 0x181658bf6: mov r14, r9
    r14 = v6574;

    // 0x181658bf9: shr r14, 0x20
    r14 = t44;

    // 0x181658bfd: shr r14, cl
    r14 = t45;

    // 0x181658c00: xor r14, r9
    r14 = t46;

    // 0x181658c0d: mov r10, rax
    r10 = v6563;

    // 0x181658c10: xor r10, r9
    r10 = t47;

    // 0x181658c13: imul r10, r9
    r10 = t48;

    // 0x181658c17: mov rcx, r10
    rcx = v6621;

    // 0x181658c1a: shr rcx, 0x3c
    rcx = t49;

    // 0x181658c1e: mov r11, r10
    r11 = v6621;

    // 0x181658c21: shr r11, 0x20
    r11 = t50;

    // 0x181658c25: shr r11, cl
    r11 = t51;

    // 0x181658c28: imul r14, r15
    r14 = t52;

    // 0x181658c2c: xor r11, r10
    r11 = t53;

    // 0x181658c2f: imul r11, r9
    r11 = t54;

    // 0x181658c33: xor r14, r11
    r14 = t55;

    // 0x181658c40: mov r10, rax
    r10 = v6563;

    // 0x181658c43: xor r10, r9
    r10 = t56;

    // 0x181658c46: imul r10, r9
    r10 = t57;

    // 0x181658c4a: mov rcx, r10
    rcx = v6683;

    // 0x181658c4d: shr rcx, 0x3c
    rcx = t58;

    // 0x181658c51: mov r15, r10
    r15 = v6683;

    // 0x181658c54: shr r15, 0x20
    r15 = t59;

    // 0x181658c58: shr r15, cl
    r15 = t60;

    // 0x181658c65: xor rcx, r14
    rcx = t61;

    // 0x181658c68: xor r15, r10
    r15 = t62;

    // 0x181658c6b: imul r15, r9
    r15 = t63;

    // 0x181658c6f: xor r15, r11
    r15 = t64;

    // 0x181658c7c: xor r9, r15
    r9 = t65;

    // 0x181658c7f: or r9, rcx
    r9 = t66;

    // 0x181658c8c: xor rax, r10
    rax = t67;

    // 0x181658c8f: imul rax, r10
    rax = t68;

    // 0x181658c93: mov rcx, rax
    rcx = v6764;

    // 0x181658c96: shr rcx, 0x3c
    rcx = t69;

    // 0x181658c9a: mov r15, rax
    r15 = v6764;

    // 0x181658c9d: shr r15, 0x20
    r15 = t70;

    // 0x181658ca1: shr r15, cl
    r15 = t71;

    // 0x181658ca4: xor r15, rax
    r15 = t72;

    // 0x181658ca7: imul r15, r10
    r15 = t73;

    // 0x181658cab: xor r15, r11
    r15 = t74;

    // 0x181658cb8: xor rcx, r15
    rcx = t75;

    // 0x181658cbb: or rcx, r9
    rcx = t76;

    // 0x181658cbe: setne cl
    rcx = t77;

    // 0x181658cc1: mov rax, r13
    rax = v6327;

    // 0x181658cc4: and al, cl
    rax = t78;

    // 0x181658cce: mov rax, rdi
    rax = v6559;

    // 0x181658ce1: xor rsi, rdi
    rsi = v6874;

    // 0x181658ce8: mov rcx, rsi
    rcx = v6883;

    // 0x181658cef: mov r10, rsi
    r10 = v6883;

    // 0x181658cf6: shr r10, cl
    r10 = v6898;

    // 0x181658d03: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x181658d07: add rcx, r12
    rcx = v6930;

    // 0x181658d0e: add r12, r8
    r12 = v6367;

    // 0x181658d2b: mov r13, qword ptr [rbp - 0x18]
    r13 = v5874;

    // 0x181658d2f: mov r11, r13
    r11 = v6979;

    // 0x181658d39: mov rcx, r11
    rcx = v6990;

    // 0x181658d40: mov r10, r11
    r10 = v6990;

    // 0x181658d54: mov rbx, r13
    rbx = v6979;

    // 0x181658d57: mov r14, r13
    r14 = v6979;

    // 0x181658d61: mov rcx, rbx
    rcx = v7032;

    // 0x181658d68: mov rdx, rbx
    rdx = v7032;

    // 0x181658d9a: mov r10, r13
    r10 = v6979;

    // 0x181658da4: mov rcx, r10
    rcx = v7110;

    // 0x181658dab: mov r11, r10
    r11 = v7110;

    // 0x181658dd4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3945;

    // 0x181658ddb: mov rax, qword ptr [rbp - 8]
    rax = v2905;

    // 0x181658de1: add r12, rsi
    r12 = v6951;

    // 0x181658df8: imul r13, rsi
    r13 = v7204;

    // 0x181658e0e: mov r9, r14
    r9 = v7023;

    // 0x181658e18: mov rcx, r9
    rcx = v7256;

    // 0x181658e1f: mov r10, r9
    r10 = v7256;

    // 0x181658e5e: mov r9, r14
    r9 = v7023;

    // 0x181658e68: mov rcx, r9
    rcx = v7348;

    // 0x181658e6f: mov r14, r9
    r14 = v7348;

    // 0x181658e83: mov rcx, r14
    rcx = v7388;

    // 0x181658ea3: mov r10, qword ptr [rbp - 0x48]
    r10 = v3131;

    // 0x181658ea7: mov r9, r10
    r9 = v7425;

    // 0x181658eaa: xor r9, rdx
    r9 = v7423;

    // 0x181658eb1: mov rcx, r9
    rcx = v7436;

    // 0x181658eb8: mov rdi, r9
    rdi = v7436;

    // 0x181658ecd: lea rax, [rsi + r13]
    rax = v7225;

    // 0x181658ef6: mov r11, r10
    r11 = v7425;

    // 0x181658ef9: mov rsi, r10
    rsi = v7425;

    // 0x181658efc: xor r11, r9
    r11 = v7522;

    // 0x181658f03: mov rcx, r11
    rcx = v7535;

    // 0x181658f0a: mov rdx, r11
    rdx = v7535;

    // 0x181658f35: mov r9, r10
    r9 = v7425;

    // 0x181658f38: xor r9, rdi
    r9 = v7591;

    // 0x181658f3f: mov rcx, r9
    rcx = v7602;

    // 0x181658f46: mov rbx, r9
    rbx = v7602;

    // 0x181658f6a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2873;

    // 0x181658f7b: imul r15, rax
    r15 = v7503;

    // 0x181658f8f: mov r9, rsi
    r9 = v7526;

    // 0x181658f92: xor r9, rdi
    r9 = v7695;

    // 0x181658f99: mov rcx, r9
    rcx = v7706;

    // 0x181658fa0: mov r11, r9
    r11 = v7706;

    // 0x181658fb4: mov rax, qword ptr [rbp - 0x58]
    rax = v5811;

    // 0x181658ff5: xor rsi, rax
    rsi = v7804;

    // 0x181658ffc: mov rcx, rsi
    rcx = v7813;

    // 0x181659003: mov r9, rsi
    r9 = v7813;

    // 0x181659021: mov r10, qword ptr [rbp - 0x40]
    r10 = v3945;

    // 0x18165902c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x181659030: mov rax, rcx
    rax = v7882;

    // 0x181659050: sub r9, qword ptr [rbp - 0x88]
    r9 = v7931;

    // 0x181659067: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6367;

    // 0x18165906f: add rdx, qword ptr [rbp - 0x20]
    rdx = v7967;

    // 0x18165908c: add rdx, rcx
    rdx = v8005;

    // 0x18165909d: mov r8, qword ptr [rbp - 0x90]
    r8 = v6223;

    // 0x1816590a4: mov rsi, r8
    rsi = v8034;

    // 0x1816590a7: xor rsi, rdx
    rsi = v8032;

    // 0x1816590ae: mov rcx, rsi
    rcx = v8045;

    // 0x1816590b5: mov rdi, rsi
    rdi = v8045;

    // 0x1816590cc: xor r8, rsi
    r8 = v8081;

    // 0x1816590d3: mov rcx, r8
    rcx = v8090;

    // 0x1816590da: mov r9, r8
    r9 = v8090;

    // 0x18165910c: mov r13, rdx
    r13 = v8152;

    // 0x181659120: mov r12, r10
    r12 = v7862;

    // 0x181659133: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3040;

    // 0x181659137: mov rcx, rdx
    rcx = v8194;

    // 0x18165913a: shr rcx, 0x2c
    rcx = t79;

    // 0x181659143: mov edi, ecx
    rdi = t80;

    // 0x181659145: or edi, esi
    rdi = t81;

    // 0x181659147: sub ecx, edi
    rcx = t82;

    // 0x181659149: add ecx, esi
    rcx = t83;

    // 0x18165914b: mov r11, qword ptr [rbp - 0x50]
    r11 = v3079;

    // 0x18165914f: sub r11, rdx
    r11 = t84;

    // 0x181659152: mov r10, qword ptr [rbp - 0x68]
    r10 = v6856;

    // 0x18165915a: shl rcx, 0x2c
    rcx = t85;

    // 0x181659168: and rsi, rdx
    rsi = t86;

    // 0x18165916b: lea rdi, [rdx + r11]
    rdi = v8194;

    // 0x181659176: sub rsi, rdi
    rsi = t87;

    // 0x181659179: add rsi, rcx
    rsi = t88;

    // 0x1816591a5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3144;

    // 0x1816591ac: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3053;

    // 0x1816591b0: and esi, edx
    rsi = t89;

    // 0x1816591b2: mov ecx, edx
    rcx = t90;

    // 0x1816591b4: and ecx, 0xffffff00
    rcx = t91;

    // 0x1816591ba: movzx r8d, sil
    r8 = t92;

    // 0x1816591be: or r8d, ecx
    r8 = t93;

    // 0x1816591c8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5874;

    // 0x1816591dc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6329;

    // 0x1816591e3: imul rcx, rdi
    rcx = v8404;

    // 0x181659204: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7319;

    // 0x18165920f: add rcx, rsi
    rcx = v8429;

    // 0x18165921b: mov rsi, rbx
    rsi = v8003;

    // 0x18165922b: imul rax, rdx
    rax = t94;

    // 0x181659236: mov r14, rdx
    r14 = v8346;

    // 0x181659239: mov rax, r10
    rax = v8246;

    // 0x18165923c: mov rdx, rdi
    rdx = v8412;

    // 0x18165923f: or rax, rdi
    rax = v8412;

    // 0x181659242: mov rbx, rax
    rbx = v8523;

    // 0x181659245: mov rax, qword ptr [rbp - 0xb0]
    rax = v3105;

    // 0x18165924c: xor r13, rax
    r13 = t95;

    // 0x181659256: xor r15, rax
    r15 = t96;

    // 0x181659259: sub rax, qword ptr [rbp - 0xd0]
    rax = t97;

    // 0x181659267: imul rax, rdi
    rax = v8559;

    // 0x181659272: mov rax, qword ptr [rbp - 0x48]
    rax = v3131;

    // 0x181659276: sub rax, r8
    rax = t98;

    // 0x181659287: add rdi, rax
    rdi = t99;

    // 0x18165928a: mov rax, rdx
    rax = v8521;

    // 0x18165928d: imul rdi, rdx
    rdi = v8616;

    // 0x181659298: sub r14, qword ptr [rbp - 0xd8]
    r14 = t100;

    // 0x1816592a6: imul r14, rdx
    r14 = v8641;

    // 0x1816592b1: imul rsi, rdx
    rsi = v8492;

    // 0x1816592ca: imul rax, rdx
    rax = v8701;

    // 0x1816592e6: mov rsi, r10
    rsi = v8246;

    // 0x1816592e9: sub rax, rdx
    rax = v8703;

    // 0x1816592f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7212;

    // 0x1816592fd: imul rcx, rdx
    rcx = v8744;

    // 0x181659318: mov rdi, r9
    rdi = v8463;

    // 0x181659326: sub rax, rcx
    rax = v8769;

    // 0x181659336: mov r10, qword ptr [rbp - 0x170]
    r10 = v7669;

    // 0x18165933d: imul rcx, r10
    rcx = v8814;

    // 0x18165935c: mov r9, r13
    r9 = v8534;

    // 0x18165935f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3027;

    // 0x181659366: sub r9, rax
    r9 = t101;

    // 0x181659376: mov r8, qword ptr [rbp - 0x78]
    r8 = v3040;

    // 0x18165937a: mov rsi, r8
    rsi = v8901;

    // 0x18165937d: shr rsi, cl
    rsi = t102;

    // 0x181659380: lea r14, [rax + r9]
    r14 = v8870;

    // 0x18165938b: sub rsi, r14
    rsi = t103;

    // 0x18165938e: mov rax, rdx
    rax = v8752;

    // 0x181659391: imul rsi, rdx
    rsi = v8925;

    // 0x181659395: add r9, rsi
    r9 = v8935;

    // 0x181659398: neg r9
    r9 = t104;

    // 0x18165939b: mov rcx, rdi
    rcx = v8787;

    // 0x18165939e: mov rdx, rdi
    rdx = v8787;

    // 0x1816593ac: sub r15, r14
    r15 = t105;

    // 0x1816593af: sub r15, rsi
    r15 = t106;

    // 0x1816593b2: sub r15, rdx
    r15 = v8982;

    // 0x1816593b5: imul r15, r10
    r15 = v8990;

    // 0x1816593b9: sub r9, rdx
    r9 = v8947;

    // 0x1816593bc: sub r9, r15
    r9 = t107;

    // 0x1816593bf: mov r13, qword ptr [rbp - 0x58]
    r13 = v7786;

    // 0x1816593c7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8289;

    // 0x1816593cb: imul rdx, rax
    rdx = v9024;

    // 0x1816593d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v8327;

    // 0x1816593d7: mov r12, r14
    r12 = v9041;

    // 0x1816593da: sub r12, r8
    r12 = t108;

    // 0x1816593dd: sub r12, rdx
    r12 = t109;

    // 0x1816593e0: sub r12, r11
    r12 = v9053;

    // 0x1816593e3: lea rdi, [r11 + rdx]
    rdi = v9026;

    // 0x1816593e7: neg rdi
    rdi = t110;

    // 0x1816593ea: mov rax, rcx
    rax = v8955;

    // 0x1816593ed: mov r8, rcx
    r8 = v8955;

    // 0x1816593fb: sub r12, rax
    r12 = v9061;

    // 0x1816593fe: imul r12, r10
    r12 = v9098;

    // 0x181659402: mov rdx, r10
    rdx = v8822;

    // 0x181659405: sub rdi, rax
    rdi = v9071;

    // 0x181659408: sub rdi, r12
    rdi = t111;

    // 0x18165940f: mov r11, r13
    r11 = v9018;

    // 0x181659412: mov rax, qword ptr [rbp - 0x50]
    rax = v3079;

    // 0x181659416: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4468;

    // 0x18165941d: sub rax, rcx
    rax = t112;

    // 0x181659420: mov r10, rbx
    r10 = v8530;

    // 0x18165942a: mov r13, rbx
    r13 = v8530;

    // 0x18165942d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7212;

    // 0x181659434: or r13, r8
    r13 = v9163;

    // 0x181659437: imul r13, rax
    r13 = v9138;

    // 0x18165943e: sub r14, r13
    r14 = t113;

    // 0x181659441: imul r14, rdx
    r14 = v9189;

    // 0x181659449: sub rax, r13
    rax = t114;

    // 0x18165944c: sub rax, r14
    rax = t115;

    // 0x181659469: mov rax, qword ptr [rbp - 0x10]
    rax = v7904;

    // 0x181659475: mov rax, qword ptr [rbp - 8]
    rax = v8849;

    // 0x181659481: or r11, rdx
    r11 = v9110;

    // 0x181659484: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2988;

    // 0x18165948b: mov r8, qword ptr [rbp - 0x190]
    r8 = v4498;

    // 0x181659492: sub rdx, r8
    rdx = t116;

    // 0x181659495: mov rcx, rdx
    rcx = v9302;

    // 0x181659498: imul rcx, r10
    rcx = v9310;

    // 0x18165949c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3001;

    // 0x1816594a3: sub rax, r8
    rax = t117;

    // 0x1816594a6: add r8, rcx
    r8 = t118;

    // 0x1816594a9: sub rax, rcx
    rax = t119;

    // 0x1816594ac: sub rdx, rcx
    rdx = t120;

    // 0x1816594af: imul rax, rbx
    rax = v9334;

    // 0x1816594b3: add r8, rax
    r8 = t121;

    // 0x1816594b6: sub rdx, rax
    rdx = t122;

    // 0x1816594c3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3945;

    // 0x1816594d2: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v2948;

    // 0x1816594d9: or rcx, r11
    rcx = v9291;

    // 0x1816594dc: mov rax, qword ptr [rbp - 0x18]
    rax = v8521;

    // 0x1816594ea: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7319;

    // 0x1816594f1: or r11, rbx
    r11 = v9291;

    // 0x1816594f4: imul rdx, r11
    rdx = v9362;

    // 0x1816594f8: add rdx, r8
    rdx = t123;

    // 0x1816594fb: mov r8, qword ptr [rbp - 0x198]
    r8 = v2673;

    // 0x181659502: mov rax, qword ptr [rbp - 0x30]
    rax = v8013;

    // 0x18165950d: mov rdx, r8
    rdx = v9454;

    // 0x181659510: mov rax, qword ptr [rbp - 0xa8]
    rax = v3001;

    // 0x181659517: sub rax, r10
    rax = t124;

    // 0x181659524: add r8, rax
    r8 = t125;

    // 0x181659527: or rcx, rbx
    rcx = v9399;

    // 0x18165952a: imul rcx, r8
    rcx = v9494;

    // 0x18165953b: add r8, rcx
    r8 = t126;

    // 0x18165953e: mov rcx, rdx
    rcx = v9480;

    // 0x181659545: add rsi, qword ptr [rbp - 0x110]
    rsi = t127;

    // 0x18165954c: add rsi, qword ptr [rbp - 0x108]
    rsi = v9544;

    // 0x181659553: add rsi, r15
    rsi = t128;

    // 0x181659556: add rsi, r9
    rsi = v9560;

    // 0x18165955d: mov rax, qword ptr [rbp - 0x38]
    rax = v9026;

    // 0x181659561: add rax, qword ptr [rbp - 0x148]
    rax = t129;

    // 0x181659568: add rax, qword ptr [rbp - 0x100]
    rax = v9589;

    // 0x18165956f: add rax, r12
    rax = t130;

    // 0x181659572: add rax, rdi
    rax = v9605;

    // 0x18165957c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9415;

    // 0x181659580: mov r8, qword ptr [rbp - 0x68]
    r8 = v6856;

    // 0x181659584: or rdi, r8
    rdi = v9632;

    // 0x181659587: or rdi, rbx
    rdi = v9636;

    // 0x18165958a: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3066;

    // 0x181659591: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5459;

    // 0x181659598: sub rax, rdx
    rax = t131;

    // 0x18165959b: imul rax, rdi
    rax = v9654;

    // 0x18165959f: add rax, rdx
    rax = t132;

    // 0x1816595a9: mov rax, qword ptr [rbp - 0xc8]
    rax = v4468;

    // 0x1816595b0: add rax, r13
    rax = t133;

    // 0x1816595b3: add rax, qword ptr [rbp - 0x20]
    rax = t134;

    // 0x1816595b7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9228;

    // 0x1816595bb: add rdx, rax
    rdx = v9695;

    // 0x1816595c5: mov r12, rcx
    r12 = v9531;

    // 0x1816595c8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3092;

    // 0x1816595cf: mov rax, qword ptr [rbp - 0x180]
    rax = v4706;

    // 0x1816595d9: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8530;

    // 0x1816595e0: imul rsi, rdx
    rsi = v9730;

    // 0x1816595e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3040;

    // 0x1816595e8: sub rcx, rax
    rcx = t135;

    // 0x1816595ee: sub rcx, rsi
    rcx = t136;

    // 0x1816595f4: mov r9, qword ptr [rbp - 0x28]
    r9 = v7212;

    // 0x1816595f8: imul rcx, r9
    rcx = v9762;

    // 0x1816595fc: add rax, rcx
    rax = t137;

    // 0x1816595ff: sub rdx, rcx
    rdx = t138;

    // 0x181659602: imul rdx, r11
    rdx = v9792;

    // 0x181659606: add rdx, rax
    rdx = t139;

    // 0x181659611: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4513;

    // 0x181659618: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8578;

    // 0x18165961f: add rcx, rsi
    rcx = t140;

    // 0x181659622: mov r10, qword ptr [rbp - 0x118]
    r10 = v8534;

    // 0x181659629: sub r10, rcx
    r10 = t141;

    // 0x181659630: mov rax, qword ptr [rbp - 0xe8]
    rax = v3027;

    // 0x181659637: sub rax, rcx
    rax = t142;

    // 0x18165963a: add rcx, r10
    rcx = v9827;

    // 0x18165963d: sub rax, r10
    rax = v9851;

    // 0x181659640: add r10, rsi
    r10 = v9825;

    // 0x181659643: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8559;

    // 0x18165964a: sub rsi, r10
    rsi = t143;

    // 0x18165964d: imul rax, r9
    rax = v9867;

    // 0x181659651: add rcx, rax
    rcx = t144;

    // 0x181659654: sub rsi, rax
    rsi = t145;

    // 0x181659657: imul rsi, r11
    rsi = v9905;

    // 0x18165965b: add rsi, rcx
    rsi = t146;

    // 0x181659666: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3118;

    // 0x18165966d: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4656;

    // 0x181659674: sub rax, rcx
    rax = t147;

    // 0x181659677: imul rax, rdi
    rax = v9940;

    // 0x18165967b: add rax, rcx
    rax = t148;

    // 0x181659686: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8152;

    // 0x18165968d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8374;

    // 0x181659694: sub rcx, rsi
    rcx = t149;

    // 0x181659697: mov rax, qword ptr [rbp - 0x128]
    rax = v8626;

    // 0x18165969e: sub rcx, rax
    rcx = t150;

    // 0x1816596a5: add rcx, rax
    rcx = v9983;

    // 0x1816596a8: add rsi, rcx
    rsi = t151;

    // 0x1816596ab: mov rax, qword ptr [rbp - 0x48]
    rax = v8595;

    // 0x1816596af: sub rax, rcx
    rax = t152;

    // 0x1816596b2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8392;

    // 0x1816596b9: sub rcx, rsi
    rcx = t153;

    // 0x1816596bc: imul rcx, r9
    rcx = v10025;

    // 0x1816596c0: add rsi, rcx
    rsi = t154;

    // 0x1816596c3: sub rax, rcx
    rax = t155;

    // 0x1816596c6: imul rax, r11
    rax = v10045;

    // 0x1816596ca: add rax, rsi
    rax = t156;

    // 0x1816596d5: mov rax, qword ptr [rbp - 0xd8]
    rax = v4483;

    // 0x1816596dc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8502;

    // 0x1816596e3: sub rsi, rax
    rsi = t157;

    // 0x1816596e6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v8660;

    // 0x1816596ed: sub rsi, rdi
    rsi = t158;

    // 0x1816596f7: add rax, rdi
    rax = t159;

    // 0x1816596fa: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8641;

    // 0x181659701: sub rcx, rdi
    rcx = t160;

    // 0x181659704: add rax, rsi
    rax = v10109;

    // 0x181659707: sub rcx, rsi
    rcx = v10119;

    // 0x18165970a: imul rcx, r11
    rcx = v10135;

    // 0x18165970e: add rcx, rax
    rcx = t161;

    // 0x181659719: add r14, qword ptr [rbp - 0x60]
    r14 = v8469;

    // 0x181659733: add rax, qword ptr [rbp - 0x10]
    rax = v10187;

    // 0x181659749: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3014;

    // 0x18165975f: mov rax, qword ptr [rbp - 0xa0]
    rax = v8675;

    // 0x181659769: add rax, qword ptr [rbp - 0x98]
    rax = v10247;

    // 0x181659777: add rax, qword ptr [rbp - 0x158]
    rax = v10263;

    // 0x181659785: add rax, qword ptr [rbp - 8]
    rax = v10279;

    // 0x181659789: mov rcx, rax
    rcx = v10287;

    // 0x1816597a4: pop rbp
    rbp = v2057;

    // 0x180406c6e: mov rsp, r12
    rsp = v9724;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9446;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9523;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9568;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9613;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9666;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9705;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9804;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9917;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9952;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10057;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10147;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v10355;

    // 0x180198803: mov r8, rcx
    r8 = v10355;

    // 0x180198806: imul r8, rax
    r8 = t162;

    // 0x18019880a: mov r14, r8
    r14 = v10493;

    // 0x18019880d: shr r14, 0x20
    r14 = t163;

    // 0x180198811: mov rcx, r8
    rcx = v10493;

    // 0x180198814: shr rcx, 0x3c
    rcx = t164;

    // 0x180198818: shr r14, cl
    r14 = t165;

    // 0x18019881b: mov rsi, rdx
    rsi = v10357;

    // 0x18019881e: xor r14, r8
    r14 = t166;

    // 0x180198821: imul r14, rax
    r14 = t167;

    // 0x180198825: xor r14, rdi
    r14 = t168;

    // 0x180198832: imul rax, r14
    rax = t169;

    // 0x18019883d: neg rax
    rax = t170;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t171;

    // 0x180198859: neg rax
    rax = t172;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t173;

    // 0x180198875: neg rax
    rax = t174;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t175;

    // 0x180198894: xor r8, rdi
    r8 = t176;

    // 0x180198897: xor r8, rax
    r8 = t177;

    // 0x1801988a4: imul rax, r14
    rax = t178;

    // 0x1801988af: sub r9, rax
    r9 = t179;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee7f = t187;
    *(uint8_t*)0x7fff001fee7e = t188;
    *(uint8_t*)0x7fff001fee7d = t189;
    *(uint8_t*)0x7fff001fee7c = t190;
    *(uint8_t*)0x7fff001fee7b = t191;
    *(uint8_t*)0x7fff001fee7a = t192;
    *(uint8_t*)0x7fff001fee79 = t193;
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
    *(uint8_t*)0x7fff001fee27 = t194;
    *(uint8_t*)0x7fff001fee26 = t195;
    *(uint8_t*)0x7fff001fee25 = t196;
    *(uint8_t*)0x7fff001fee24 = t197;
    *(uint8_t*)0x7fff001fee23 = t198;
    *(uint8_t*)0x7fff001fee22 = t199;
    *(uint8_t*)0x7fff001fee21 = t200;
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
    *(uint8_t*)0x7fff001feebf = t201;
    *(uint8_t*)0x7fff001feebe = t202;
    *(uint8_t*)0x7fff001feebd = t203;
    *(uint8_t*)0x7fff001feebc = t204;
    *(uint8_t*)0x7fff001feebb = t205;
    *(uint8_t*)0x7fff001feeba = t206;
    *(uint8_t*)0x7fff001feeb9 = t207;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t208;
    *(uint8_t*)0x7fff001feec6 = t209;
    *(uint8_t*)0x7fff001feec5 = t210;
    *(uint8_t*)0x7fff001feec4 = t211;
    *(uint8_t*)0x7fff001feec3 = t212;
    *(uint8_t*)0x7fff001feec2 = t213;
    *(uint8_t*)0x7fff001feec1 = t214;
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
    *(uint8_t*)0x7fff001feee7 = t215;
    *(uint8_t*)0x7fff001feee6 = t216;
    *(uint8_t*)0x7fff001feee5 = t217;
    *(uint8_t*)0x7fff001feee4 = t218;
    *(uint8_t*)0x7fff001feee3 = t219;
    *(uint8_t*)0x7fff001feee2 = t220;
    *(uint8_t*)0x7fff001feee1 = t221;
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
    *(uint8_t*)0x7fff001feeff = t222;
    *(uint8_t*)0x7fff001feefe = t223;
    *(uint8_t*)0x7fff001feefd = t224;
    *(uint8_t*)0x7fff001feefc = t225;
    *(uint8_t*)0x7fff001feefb = t226;
    *(uint8_t*)0x7fff001feefa = t227;
    *(uint8_t*)0x7fff001feef9 = t228;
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
    *(uint8_t*)0x7fff001fef0f = t229;
    *(uint8_t*)0x7fff001fef0e = t230;
    *(uint8_t*)0x7fff001fef0d = t231;
    *(uint8_t*)0x7fff001fef0c = t232;
    *(uint8_t*)0x7fff001fef0b = t233;
    *(uint8_t*)0x7fff001fef0a = t234;
    *(uint8_t*)0x7fff001fef09 = t235;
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
    *(uint8_t*)0x7fff001fef37 = t236;
    *(uint8_t*)0x7fff001fef36 = t237;
    *(uint8_t*)0x7fff001fef35 = t238;
    *(uint8_t*)0x7fff001fef34 = t239;
    *(uint8_t*)0x7fff001fef33 = t240;
    *(uint8_t*)0x7fff001fef32 = t241;
    *(uint8_t*)0x7fff001fef31 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef7f = t250;
    *(uint8_t*)0x7fff001fef7e = t251;
    *(uint8_t*)0x7fff001fef7d = t252;
    *(uint8_t*)0x7fff001fef7c = t253;
    *(uint8_t*)0x7fff001fef7b = t254;
    *(uint8_t*)0x7fff001fef7a = t255;
    *(uint8_t*)0x7fff001fef79 = t256;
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
    *(uint8_t*)0x7fff001fefbf = t257;
    *(uint8_t*)0x7fff001fefbe = t258;
    *(uint8_t*)0x7fff001fefbd = t259;
    *(uint8_t*)0x7fff001fefbc = t260;
    *(uint8_t*)0x7fff001fefbb = t261;
    *(uint8_t*)0x7fff001fefba = t262;
    *(uint8_t*)0x7fff001fefb9 = t263;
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

    // 0x1803c6a13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800501f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005020a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181657fbc: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181657fea: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x181658017: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x16c54250ead4a54a;

    // 0x181658021: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x181658031: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3aa02ca78052f456;

    // 0x181658038: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2905;

    // 0x181658040: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x181658050: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3aa02ca78052f455;

    // 0x181658057: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2948;

    // 0x181658070: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t264;
    *(uint8_t*)0x7fff001fed76 = t265;
    *(uint8_t*)0x7fff001fed75 = t266;
    *(uint8_t*)0x7fff001fed74 = t267;
    *(uint8_t*)0x7fff001fed73 = t268;
    *(uint8_t*)0x7fff001fed72 = t269;
    *(uint8_t*)0x7fff001fed71 = t270;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x18165807c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t271;
    *(uint8_t*)0x7fff001fed8e = t272;
    *(uint8_t*)0x7fff001fed8d = t273;
    *(uint8_t*)0x7fff001fed8c = t274;
    *(uint8_t*)0x7fff001fed8b = t275;
    *(uint8_t*)0x7fff001fed8a = t276;
    *(uint8_t*)0x7fff001fed89 = t277;
    *(uint64_t*)0x7fff001fed88 = v3001;

    // 0x181658088: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3014;

    // 0x181658094: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t278;
    *(uint8_t*)0x7fff001fed4e = t279;
    *(uint8_t*)0x7fff001fed4d = t280;
    *(uint8_t*)0x7fff001fed4c = t281;
    *(uint8_t*)0x7fff001fed4b = t282;
    *(uint8_t*)0x7fff001fed4a = t283;
    *(uint8_t*)0x7fff001fed49 = t284;
    *(uint64_t*)0x7fff001fed48 = v3027;

    // 0x1816580a3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t285;
    *(uint8_t*)0x7fff001fedbe = t286;
    *(uint8_t*)0x7fff001fedbd = t287;
    *(uint8_t*)0x7fff001fedbc = t288;
    *(uint8_t*)0x7fff001fedbb = t289;
    *(uint8_t*)0x7fff001fedba = t290;
    *(uint8_t*)0x7fff001fedb9 = t291;
    *(uint64_t*)0x7fff001fedb8 = v3040;

    // 0x1816580af: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t292;
    *(uint8_t*)0x7fff001fedd6 = t293;
    *(uint8_t*)0x7fff001fedd5 = t294;
    *(uint8_t*)0x7fff001fedd4 = t295;
    *(uint8_t*)0x7fff001fedd3 = t296;
    *(uint8_t*)0x7fff001fedd2 = t297;
    *(uint8_t*)0x7fff001fedd1 = t298;
    *(uint64_t*)0x7fff001fedd0 = v3053;

    // 0x1816580bb: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = t299;
    *(uint8_t*)0x7fff001fec96 = t300;
    *(uint8_t*)0x7fff001fec95 = t301;
    *(uint8_t*)0x7fff001fec94 = t302;
    *(uint8_t*)0x7fff001fec93 = t303;
    *(uint8_t*)0x7fff001fec92 = t304;
    *(uint8_t*)0x7fff001fec91 = t305;
    *(uint64_t*)0x7fff001fec90 = v3066;

    // 0x1816580ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t306;
    *(uint8_t*)0x7fff001fede6 = t307;
    *(uint8_t*)0x7fff001fede5 = t308;
    *(uint8_t*)0x7fff001fede4 = t309;
    *(uint8_t*)0x7fff001fede3 = t310;
    *(uint8_t*)0x7fff001fede2 = t311;
    *(uint8_t*)0x7fff001fede1 = t312;
    *(uint64_t*)0x7fff001fede0 = v3079;

    // 0x1816580d6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3092;

    // 0x1816580e5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t313;
    *(uint8_t*)0x7fff001fed86 = t314;
    *(uint8_t*)0x7fff001fed85 = t315;
    *(uint8_t*)0x7fff001fed84 = t316;
    *(uint8_t*)0x7fff001fed83 = t317;
    *(uint8_t*)0x7fff001fed82 = t318;
    *(uint8_t*)0x7fff001fed81 = t319;
    *(uint64_t*)0x7fff001fed80 = v3105;

    // 0x1816580f4: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t320;
    *(uint8_t*)0x7fff001fec86 = t321;
    *(uint8_t*)0x7fff001fec85 = t322;
    *(uint8_t*)0x7fff001fec84 = t323;
    *(uint8_t*)0x7fff001fec83 = t324;
    *(uint8_t*)0x7fff001fec82 = t325;
    *(uint8_t*)0x7fff001fec81 = t326;
    *(uint64_t*)0x7fff001fec80 = v3118;

    // 0x181658103: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3131;

    // 0x18165810f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t327;
    *(uint8_t*)0x7fff001fed96 = t328;
    *(uint8_t*)0x7fff001fed95 = t329;
    *(uint8_t*)0x7fff001fed94 = t330;
    *(uint8_t*)0x7fff001fed93 = t331;
    *(uint8_t*)0x7fff001fed92 = t332;
    *(uint8_t*)0x7fff001fed91 = t333;
    *(uint64_t*)0x7fff001fed90 = v3144;

    // 0x181658120: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec7f = t292;
    *(uint8_t*)0x7fff001fec7e = t293;
    *(uint8_t*)0x7fff001fec7d = t294;
    *(uint8_t*)0x7fff001fec7c = t295;
    *(uint8_t*)0x7fff001fec7b = t296;
    *(uint8_t*)0x7fff001fec7a = t297;
    *(uint8_t*)0x7fff001fec79 = t298;
    *(uint64_t*)0x7fff001fec78 = v3053;

    // 0x181658158: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fec7f = t299;
    *(uint8_t*)0x7fff001fec7e = t300;
    *(uint8_t*)0x7fff001fec7d = t301;
    *(uint8_t*)0x7fff001fec7c = t302;
    *(uint8_t*)0x7fff001fec7b = t303;
    *(uint8_t*)0x7fff001fec7a = t304;
    *(uint8_t*)0x7fff001fec79 = t305;
    *(uint64_t*)0x7fff001fec78 = v3066;

    // 0x181658190: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fec7f = t320;
    *(uint8_t*)0x7fff001fec7e = t321;
    *(uint8_t*)0x7fff001fec7d = t322;
    *(uint8_t*)0x7fff001fec7c = t323;
    *(uint8_t*)0x7fff001fec7b = t324;
    *(uint8_t*)0x7fff001fec7a = t325;
    *(uint8_t*)0x7fff001fec79 = t326;
    *(uint64_t*)0x7fff001fec78 = v3118;

    // 0x1816581c8: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fec78 = v3092;

    // 0x181658200: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fec7f = t313;
    *(uint8_t*)0x7fff001fec7e = t314;
    *(uint8_t*)0x7fff001fec7d = t315;
    *(uint8_t*)0x7fff001fec7c = t316;
    *(uint8_t*)0x7fff001fec7b = t317;
    *(uint8_t*)0x7fff001fec7a = t318;
    *(uint8_t*)0x7fff001fec79 = t319;
    *(uint64_t*)0x7fff001fec78 = v3105;

    // 0x181658238: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fec7f = t264;
    *(uint8_t*)0x7fff001fec7e = t265;
    *(uint8_t*)0x7fff001fec7d = t266;
    *(uint8_t*)0x7fff001fec7c = t267;
    *(uint8_t*)0x7fff001fec7b = t268;
    *(uint8_t*)0x7fff001fec7a = t269;
    *(uint8_t*)0x7fff001fec79 = t270;
    *(uint64_t*)0x7fff001fec78 = v2988;

    // 0x181658270: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fec7f = t327;
    *(uint8_t*)0x7fff001fec7e = t328;
    *(uint8_t*)0x7fff001fec7d = t329;
    *(uint8_t*)0x7fff001fec7c = t330;
    *(uint8_t*)0x7fff001fec7b = t331;
    *(uint8_t*)0x7fff001fec7a = t332;
    *(uint8_t*)0x7fff001fec79 = t333;
    *(uint64_t*)0x7fff001fec78 = v3144;

    // 0x18165829b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x1816582b3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec7f = t334;
    *(uint8_t*)0x7fff001fec7e = t335;
    *(uint8_t*)0x7fff001fec7d = t336;
    *(uint8_t*)0x7fff001fec7c = t337;
    *(uint8_t*)0x7fff001fec7b = t338;
    *(uint8_t*)0x7fff001fec7a = t339;
    *(uint8_t*)0x7fff001fec79 = t340;
    *(uint64_t*)0x7fff001fec78 = v3606;

    // 0x181658305: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fec78 = v3659;

    // 0x181658320: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9628471338209933;

    // 0x181658334: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9628471338209934;

    // 0x1816583df: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fec78 = v3922;

    // 0x18165843a: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1816584a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xf1;
    *(uint8_t*)0x7fff001fedf6 = 0x53;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0xaa;
    *(uint8_t*)0x7fff001fedf3 = 0xbc;
    *(uint8_t*)0x7fff001fedf2 = 0x67;
    *(uint8_t*)0x7fff001fedf1 = 0x99;
    *(uint64_t*)0x7fff001fedf0 = v3945;

    // 0x1816584a9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2828;

    // 0x1816584c4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3742;

    // 0x1816584d5: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x18165852e: mov edi, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x181658531: and edi, r11d
    *(bytes<0>*)<sym> = t342;

    // 0x181658534: add r15d, 8
    *(bytes<0>*)<sym> = t343;

    // 0x181658538: and r15d, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x181658542: mov ebx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x181658544: and ebx, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x181658547: cmp r15d, edi
    *(bytes<0>*)<sym> = t347;

    // 0x18165854a: adc eax, 0
    *(bytes<0>*)<sym> = t348;

    // 0x181658556: and edi, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x18165855d: cmp edi, ebx
    *(bytes<0>*)<sym> = t350;

    // 0x18165856d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xb8;
    *(uint8_t*)0x7fff001fed6e = 0x38;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0xa9;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0x15;
    *(uint64_t*)0x7fff001fed68 = v4468;

    // 0x181658582: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xb8;
    *(uint8_t*)0x7fff001fed5e = 0x38;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0xa9;
    *(uint8_t*)0x7fff001fed5b = 0xc6;
    *(uint8_t*)0x7fff001fed5a = 0x23;
    *(uint8_t*)0x7fff001fed59 = 0x15;
    *(uint64_t*)0x7fff001fed58 = v4483;

    // 0x181658597: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0xb8;
    *(uint8_t*)0x7fff001feca6 = 0x38;
    *(uint8_t*)0x7fff001feca5 = 0x79;
    *(uint8_t*)0x7fff001feca4 = 0xa9;
    *(uint8_t*)0x7fff001feca3 = 0xc6;
    *(uint8_t*)0x7fff001feca2 = 0x23;
    *(uint8_t*)0x7fff001feca1 = 0x15;
    *(uint64_t*)0x7fff001feca0 = v4498;

    // 0x1816585ac: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xb8;
    *(uint8_t*)0x7fff001fed66 = 0x38;
    *(uint8_t*)0x7fff001fed65 = 0x79;
    *(uint8_t*)0x7fff001fed64 = 0xa9;
    *(uint8_t*)0x7fff001fed63 = 0xc6;
    *(uint8_t*)0x7fff001fed62 = 0x23;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint64_t*)0x7fff001fed60 = v4513;

    // 0x1816585b3: adc r8d, 0
    *(bytes<0>*)<sym> = t351;

    // 0x181658648: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xb8;
    *(uint8_t*)0x7fff001fecae = 0x38;
    *(uint8_t*)0x7fff001fecad = 0x79;
    *(uint8_t*)0x7fff001fecac = 0xa9;
    *(uint8_t*)0x7fff001fecab = 0xc6;
    *(uint8_t*)0x7fff001fecaa = 0x23;
    *(uint8_t*)0x7fff001feca9 = 0x15;
    *(uint64_t*)0x7fff001feca8 = v4656;

    // 0x181658655: test edx, edx
    *(bytes<0>*)<sym> = 0x1ceae6;

    // 0x18165865d: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x1ceae6;

    // 0x18165867c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0xb8;
    *(uint8_t*)0x7fff001fecb6 = 0x38;
    *(uint8_t*)0x7fff001fecb5 = 0x79;
    *(uint8_t*)0x7fff001fecb4 = 0xa9;
    *(uint8_t*)0x7fff001fecb3 = 0xc6;
    *(uint8_t*)0x7fff001fecb2 = 0x23;
    *(uint8_t*)0x7fff001fecb1 = 0x15;
    *(uint64_t*)0x7fff001fecb0 = v4706;

    // 0x18165868e: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x26a719;

    // 0x1816586a4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1958e7;

    // 0x1816586b2: test ecx, ecx
    *(bytes<0>*)<sym> = 0x1958e7;

    // 0x1816587b7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816587d9: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fec7f = 0xb8;
    *(uint8_t*)0x7fff001fec7e = 0x38;
    *(uint8_t*)0x7fff001fec7d = 0x79;
    *(uint8_t*)0x7fff001fec7c = 0xa9;
    *(uint8_t*)0x7fff001fec7b = 0xc6;
    *(uint8_t*)0x7fff001fec7a = 0x23;
    *(uint8_t*)0x7fff001fec79 = 0x15;
    *(uint64_t*)0x7fff001fec78 = v4706;

    // 0x18165888e: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xb8;
    *(uint8_t*)0x7fff001fecbe = 0x38;
    *(uint8_t*)0x7fff001fecbd = 0x79;
    *(uint8_t*)0x7fff001fecbc = 0xa9;
    *(uint8_t*)0x7fff001fecbb = 0xc6;
    *(uint8_t*)0x7fff001fecba = 0x23;
    *(uint8_t*)0x7fff001fecb9 = 0x15;
    *(uint64_t*)0x7fff001fecb8 = v5459;

    // 0x18165889f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x78;

    // 0x1816588b6: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181658968: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5811;

    // 0x181658a20: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5874;

    // 0x181658aa1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20b2a00b40b5d57;

    // 0x181658b14: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6329;

    // 0x181658b34: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6367;

    // 0x181658b45: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9016fa345b4f6a22;

    // 0x181658b85: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f8d28089e642b75;

    // 0x181658b98: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6223;

    // 0x181658bcd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x239898db9a18d4c8;

    // 0x181658cd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6856;

    // 0x181658d0a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x9d;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x3a;
    *(uint8_t*)0x7fff001fedc3 = 0x97;
    *(uint8_t*)0x7fff001fedc2 = 0x54;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v6932;

    // 0x181658dd0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7166;

    // 0x181658df4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7212;

    // 0x181658e3d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29fb498cfb9668fb;

    // 0x181658e4d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7319;

    // 0x181658ec6: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7465;

    // 0x181658ed1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7480;

    // 0x181658f74: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7669;

    // 0x181658fd7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1acf5ce5a0c8758d;

    // 0x181658fe7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7786;

    // 0x181659028: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0x46;
    *(uint8_t*)0x7fff001fedb5 = 0xf4;
    *(uint8_t*)0x7fff001fedb4 = 0x12;
    *(uint8_t*)0x7fff001fedb3 = 0x82;
    *(uint8_t*)0x7fff001fedb2 = 0xe7;
    *(uint8_t*)0x7fff001fedb1 = 0x59;
    *(uint64_t*)0x7fff001fedb0 = v7864;

    // 0x181659046: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7904;

    // 0x18165908f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xfc;
    *(uint8_t*)0x7fff001fee06 = 0x15;
    *(uint8_t*)0x7fff001fee05 = 0x69;
    *(uint8_t*)0x7fff001fee04 = 0xaa;
    *(uint8_t*)0x7fff001fee03 = 0x8b;
    *(uint8_t*)0x7fff001fee02 = 0x21;
    *(uint8_t*)0x7fff001fee01 = 0xd2;
    *(uint64_t*)0x7fff001fee00 = v8013;

    // 0x18165910f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xca;
    *(uint8_t*)0x7fff001fecf6 = 0x44;
    *(uint8_t*)0x7fff001fecf5 = 0xaa;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0xfc;
    *(uint8_t*)0x7fff001fecf2 = 0x4;
    *(uint8_t*)0x7fff001fecf1 = 0x1c;
    *(uint64_t*)0x7fff001fecf0 = v8152;

    // 0x181659143: mov edi, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x181659145: or edi, esi
    *(bytes<0>*)<sym> = t353;

    // 0x181659147: sub ecx, edi
    *(bytes<0>*)<sym> = t354;

    // 0x181659149: add ecx, esi
    *(bytes<0>*)<sym> = t355;

    // 0x18165916f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t356;
    *(uint8_t*)0x7fff001fecee = t357;
    *(uint8_t*)0x7fff001feced = t358;
    *(uint8_t*)0x7fff001fecec = t359;
    *(uint8_t*)0x7fff001feceb = t360;
    *(uint8_t*)0x7fff001fecea = t361;
    *(uint8_t*)0x7fff001fece9 = t362;
    *(uint64_t*)0x7fff001fece8 = v8268;

    // 0x18165917c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v8289;

    // 0x1816591a1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8327;

    // 0x1816591b0: and esi, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1816591b2: mov ecx, edx
    *(bytes<0>*)<sym> = t371;

    // 0x1816591b4: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t372;

    // 0x1816591ba: movzx r8d, sil
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x1816591be: or r8d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x1816591c1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t376;
    *(uint8_t*)0x7fff001fed06 = t377;
    *(uint8_t*)0x7fff001fed05 = t378;
    *(uint8_t*)0x7fff001fed04 = t379;
    *(uint8_t*)0x7fff001fed03 = t380;
    *(uint8_t*)0x7fff001fed02 = t381;
    *(uint8_t*)0x7fff001fed01 = t382;
    *(uint64_t*)0x7fff001fed00 = v8374;

    // 0x1816591e7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xb8;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0xa9;
    *(uint8_t*)0x7fff001feda3 = 0xc6;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0x15;
    *(uint64_t*)0x7fff001feda0 = v8392;

    // 0x181659212: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb5;
    *(uint8_t*)0x7fff001fedd6 = 0xaa;
    *(uint8_t*)0x7fff001fedd5 = 0xc;
    *(uint8_t*)0x7fff001fedd4 = 0xe;
    *(uint8_t*)0x7fff001fedd3 = 0xcc;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0x2c;
    *(uint64_t*)0x7fff001fedd0 = v8469;

    // 0x18165922f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v8502;

    // 0x18165924f: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t390;
    *(uint8_t*)0x7fff001fed1e = t391;
    *(uint8_t*)0x7fff001fed1d = t392;
    *(uint8_t*)0x7fff001fed1c = t393;
    *(uint8_t*)0x7fff001fed1b = t394;
    *(uint8_t*)0x7fff001fed1a = t395;
    *(uint8_t*)0x7fff001fed19 = t396;
    *(uint64_t*)0x7fff001fed18 = v8534;

    // 0x181659260: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t397;
    *(uint8_t*)0x7fff001fed86 = t398;
    *(uint8_t*)0x7fff001fed85 = t399;
    *(uint8_t*)0x7fff001fed84 = t400;
    *(uint8_t*)0x7fff001fed83 = t401;
    *(uint8_t*)0x7fff001fed82 = t402;
    *(uint8_t*)0x7fff001fed81 = t403;
    *(uint64_t*)0x7fff001fed80 = v8559;

    // 0x18165926b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t404;
    *(uint8_t*)0x7fff001fed16 = t405;
    *(uint8_t*)0x7fff001fed15 = t406;
    *(uint8_t*)0x7fff001fed14 = t407;
    *(uint8_t*)0x7fff001fed13 = t408;
    *(uint8_t*)0x7fff001fed12 = t409;
    *(uint8_t*)0x7fff001fed11 = t410;
    *(uint64_t*)0x7fff001fed10 = v8578;

    // 0x181659279: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t411;
    *(uint8_t*)0x7fff001fedee = t412;
    *(uint8_t*)0x7fff001feded = t413;
    *(uint8_t*)0x7fff001fedec = t414;
    *(uint8_t*)0x7fff001fedeb = t415;
    *(uint8_t*)0x7fff001fedea = t416;
    *(uint8_t*)0x7fff001fede9 = t417;
    *(uint64_t*)0x7fff001fede8 = v8595;

    // 0x181659291: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t418;
    *(uint8_t*)0x7fff001fed0e = t419;
    *(uint8_t*)0x7fff001fed0d = t420;
    *(uint8_t*)0x7fff001fed0c = t421;
    *(uint8_t*)0x7fff001fed0b = t422;
    *(uint8_t*)0x7fff001fed0a = t423;
    *(uint8_t*)0x7fff001fed09 = t424;
    *(uint64_t*)0x7fff001fed08 = v8626;

    // 0x18165929f: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t425;
    *(uint8_t*)0x7fff001fecd6 = t426;
    *(uint8_t*)0x7fff001fecd5 = t427;
    *(uint8_t*)0x7fff001fecd4 = t428;
    *(uint8_t*)0x7fff001fecd3 = t429;
    *(uint8_t*)0x7fff001fecd2 = t430;
    *(uint8_t*)0x7fff001fecd1 = t431;
    *(uint64_t*)0x7fff001fecd0 = v8641;

    // 0x1816592aa: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t432;
    *(uint8_t*)0x7fff001fece6 = t433;
    *(uint8_t*)0x7fff001fece5 = t434;
    *(uint8_t*)0x7fff001fece4 = t435;
    *(uint8_t*)0x7fff001fece3 = t436;
    *(uint8_t*)0x7fff001fece2 = t437;
    *(uint8_t*)0x7fff001fece1 = t438;
    *(uint64_t*)0x7fff001fece0 = v8660;

    // 0x1816592b5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x2a;
    *(uint8_t*)0x7fff001fed96 = 0x45;
    *(uint8_t*)0x7fff001fed95 = 0x66;
    *(uint8_t*)0x7fff001fed94 = 0x2d;
    *(uint8_t*)0x7fff001fed93 = 0x53;
    *(uint8_t*)0x7fff001fed92 = 0xdc;
    *(uint8_t*)0x7fff001fed91 = 0x3c;
    *(uint64_t*)0x7fff001fed90 = v8675;

    // 0x1816592bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8521;

    // 0x1816592df: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8717;

    // 0x181659301: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xe7;
    *(uint8_t*)0x7fff001fecce = 0xa8;
    *(uint8_t*)0x7fff001feccd = 0x94;
    *(uint8_t*)0x7fff001feccc = 0xe6;
    *(uint8_t*)0x7fff001feccb = 0x3d;
    *(uint8_t*)0x7fff001fecca = 0x99;
    *(uint8_t*)0x7fff001fecc9 = 0x6;
    *(uint64_t*)0x7fff001fecc8 = v8754;

    // 0x18165931f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8789;

    // 0x181659341: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xb9;
    *(uint8_t*)0x7fff001fecfe = 0x5c;
    *(uint8_t*)0x7fff001fecfd = 0x33;
    *(uint8_t*)0x7fff001fecfc = 0xa9;
    *(uint8_t*)0x7fff001fecfb = 0xce;
    *(uint8_t*)0x7fff001fecfa = 0x99;
    *(uint8_t*)0x7fff001fecf9 = 0xf9;
    *(uint64_t*)0x7fff001fecf8 = v8824;

    // 0x181659358: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8849;

    // 0x181659384: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t439;
    *(uint8_t*)0x7fff001fed26 = t440;
    *(uint8_t*)0x7fff001fed25 = t441;
    *(uint8_t*)0x7fff001fed24 = t442;
    *(uint8_t*)0x7fff001fed23 = t443;
    *(uint8_t*)0x7fff001fed22 = t444;
    *(uint8_t*)0x7fff001fed21 = t445;
    *(uint64_t*)0x7fff001fed20 = v8912;

    // 0x1816593a5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8959;

    // 0x1816593cf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t446;
    *(uint8_t*)0x7fff001fedfe = t447;
    *(uint8_t*)0x7fff001fedfd = t448;
    *(uint8_t*)0x7fff001fedfc = t449;
    *(uint8_t*)0x7fff001fedfb = t450;
    *(uint8_t*)0x7fff001fedfa = t451;
    *(uint8_t*)0x7fff001fedf9 = t452;
    *(uint64_t*)0x7fff001fedf8 = v9026;

    // 0x1816593f4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9083;

    // 0x181659423: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8530;

    // 0x181659445: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t453;
    *(uint8_t*)0x7fff001fee16 = t454;
    *(uint8_t*)0x7fff001fee15 = t455;
    *(uint8_t*)0x7fff001fee14 = t456;
    *(uint8_t*)0x7fff001fee13 = t457;
    *(uint8_t*)0x7fff001fee12 = t458;
    *(uint8_t*)0x7fff001fee11 = t459;
    *(uint64_t*)0x7fff001fee10 = v9197;

    // 0x181659453: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9228;

    // 0x181659471: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9259;

    // 0x18165947d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9276;

    // 0x1816594e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9415;

    // 0x181659506: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x15;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0xaa;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0xd2;
    *(uint64_t*)0x7fff001fee40 = v9456;

    // 0x181659509: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v9446;

    // 0x181659541: mov qword ptr [rdx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t467;
    *(uint8_t*)0x7fff001fee7e = t468;
    *(uint8_t*)0x7fff001fee7d = t469;
    *(uint8_t*)0x7fff001fee7c = t470;
    *(uint8_t*)0x7fff001fee7b = t471;
    *(uint8_t*)0x7fff001fee7a = t472;
    *(uint8_t*)0x7fff001fee79 = t473;
    *(uint64_t*)0x7fff001fee78 = v9523;

    // 0x181659559: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t474;
    *(uint8_t*)0x7fff001feebe = t475;
    *(uint8_t*)0x7fff001feebd = t476;
    *(uint8_t*)0x7fff001feebc = t477;
    *(uint8_t*)0x7fff001feebb = t478;
    *(uint8_t*)0x7fff001feeba = t479;
    *(uint8_t*)0x7fff001feeb9 = t480;
    *(uint64_t*)0x7fff001feeb8 = v9568;

    // 0x181659575: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t481;
    *(uint8_t*)0x7fff001feec6 = t482;
    *(uint8_t*)0x7fff001feec5 = t483;
    *(uint8_t*)0x7fff001feec4 = t484;
    *(uint8_t*)0x7fff001feec3 = t485;
    *(uint8_t*)0x7fff001feec2 = t486;
    *(uint8_t*)0x7fff001feec1 = t487;
    *(uint64_t*)0x7fff001feec0 = v9613;

    // 0x1816595a2: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t488;
    *(uint8_t*)0x7fff001feefe = t489;
    *(uint8_t*)0x7fff001feefd = t490;
    *(uint8_t*)0x7fff001feefc = t491;
    *(uint8_t*)0x7fff001feefb = t492;
    *(uint8_t*)0x7fff001feefa = t493;
    *(uint8_t*)0x7fff001feef9 = t494;
    *(uint64_t*)0x7fff001feef8 = v9666;

    // 0x1816595be: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
    *(uint64_t*)0x7fff001fef30 = v9705;

    // 0x181659609: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t502;
    *(uint8_t*)0x7fff001fef3e = t503;
    *(uint8_t*)0x7fff001fef3d = t504;
    *(uint8_t*)0x7fff001fef3c = t505;
    *(uint8_t*)0x7fff001fef3b = t506;
    *(uint8_t*)0x7fff001fef3a = t507;
    *(uint8_t*)0x7fff001fef39 = t508;
    *(uint64_t*)0x7fff001fef38 = v9804;

    // 0x18165965e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v9917;

    // 0x18165967e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t516;
    *(uint8_t*)0x7fff001fef7e = t517;
    *(uint8_t*)0x7fff001fef7d = t518;
    *(uint8_t*)0x7fff001fef7c = t519;
    *(uint8_t*)0x7fff001fef7b = t520;
    *(uint8_t*)0x7fff001fef7a = t521;
    *(uint8_t*)0x7fff001fef79 = t522;
    *(uint64_t*)0x7fff001fef78 = v9952;

    // 0x1816596cd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
    *(uint64_t*)0x7fff001fefb0 = v10057;

    // 0x181659711: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t530;
    *(uint8_t*)0x7fff001fefbe = t531;
    *(uint8_t*)0x7fff001fefbd = t532;
    *(uint8_t*)0x7fff001fefbc = t533;
    *(uint8_t*)0x7fff001fefbb = t534;
    *(uint8_t*)0x7fff001fefba = t535;
    *(uint8_t*)0x7fff001fefb9 = t536;
    *(uint64_t*)0x7fff001fefb8 = v10147;

    // 0x18165971d: mov qword ptr [r12 + 0x198], r14
    *(uint64_t*)0x7fff001fefd8 = v10166;

    // 0x181659737: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10195;

    // 0x181659757: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10226;

    // 0x180406c71: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x180406c76;

    // 0x180406c7e: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x180406c83;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t537;
    *(uint8_t*)0x7fff001feff6 = t538;
    *(uint8_t*)0x7fff001feff5 = t539;
    *(uint8_t*)0x7fff001feff4 = t540;
    *(uint8_t*)0x7fff001feff3 = t541;
    *(uint8_t*)0x7fff001feff2 = t542;
    *(uint8_t*)0x7fff001feff1 = t543;
    *(uint64_t*)0x7fff001feff0 = v10363;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v10367;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v10383;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v10341;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t565;
    *(uint8_t*)0x7fff001fefd6 = t566;
    *(uint8_t*)0x7fff001fefd5 = t567;
    *(uint8_t*)0x7fff001fefd4 = t568;
    *(uint8_t*)0x7fff001fefd3 = t569;
    *(uint8_t*)0x7fff001fefd2 = t570;
    *(uint8_t*)0x7fff001fefd1 = t571;
    *(uint64_t*)0x7fff001fefd0 = v10375;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0xc8fe612bfac3dc99: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t572;
    *(uint8_t*)0xc431ce2d3f674838 = t572;

    // 0xc8fe612bfac3dc9b: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t573;
    *(uint8_t*)0xc431ce2d3f674838 = t573;

    // 0xc8fe612bfac3dc9d: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t574;
    *(uint8_t*)0xc431ce2d3f674838 = t574;

    // 0xc8fe612bfac3dc9f: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t575;
    *(uint8_t*)0xc431ce2d3f674838 = t575;

    // 0xc8fe612bfac3dca1: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t576;
    *(uint8_t*)0xc431ce2d3f674838 = t576;

    // 0xc8fe612bfac3dca3: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t577;
    *(uint8_t*)0xc431ce2d3f674838 = t577;

    // 0xc8fe612bfac3dca5: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t578;
    *(uint8_t*)0xc431ce2d3f674838 = t578;

    // 0xc8fe612bfac3dca7: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t579;
    *(uint8_t*)0xc431ce2d3f674838 = t579;

    // 0xc8fe612bfac3dca9: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t580;
    *(uint8_t*)0xc431ce2d3f674838 = t580;

    // 0xc8fe612bfac3dcab: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t581;
    *(uint8_t*)0xc431ce2d3f674838 = t581;

    // 0xc8fe612bfac3dcad: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t582;
    *(uint8_t*)0xc431ce2d3f674838 = t582;

    // 0xc8fe612bfac3dcaf: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t583;
    *(uint8_t*)0xc431ce2d3f674838 = t583;

    // 0xc8fe612bfac3dcb1: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t584;
    *(uint8_t*)0xc431ce2d3f674838 = t584;

    // 0xc8fe612bfac3dcb3: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t585;
    *(uint8_t*)0xc431ce2d3f674838 = t585;

    // 0xc8fe612bfac3dcb5: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t586;
    *(uint8_t*)0xc431ce2d3f674838 = t586;

    // 0xc8fe612bfac3dcb7: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t587;
    *(uint8_t*)0xc431ce2d3f674838 = t587;

    // 0xc8fe612bfac3dcb9: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t588;
    *(uint8_t*)0xc431ce2d3f674838 = t588;

    // 0xc8fe612bfac3dcbb: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t589;
    *(uint8_t*)0xc431ce2d3f674838 = t589;

    // 0xc8fe612bfac3dcbd: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t590;
    *(uint8_t*)0xc431ce2d3f674838 = t590;

    // 0xc8fe612bfac3dcbf: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t591;
    *(uint8_t*)0xc431ce2d3f674838 = t591;

    // 0xc8fe612bfac3dcc1: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t592;
    *(uint8_t*)0xc431ce2d3f674838 = t592;

    // 0xc8fe612bfac3dcc3: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t593;
    *(uint8_t*)0xc431ce2d3f674838 = t593;

    // 0xc8fe612bfac3dcc5: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t594;
    *(uint8_t*)0xc431ce2d3f674838 = t594;

    // 0xc8fe612bfac3dcc7: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t595;
    *(uint8_t*)0xc431ce2d3f674838 = t595;

    // 0xc8fe612bfac3dcc9: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t596;
    *(uint8_t*)0xc431ce2d3f674838 = t596;

    // 0xc8fe612bfac3dccb: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t597;
    *(uint8_t*)0xc431ce2d3f674838 = t597;

    // 0xc8fe612bfac3dccd: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t598;
    *(uint8_t*)0xc431ce2d3f674838 = t598;

    // 0xc8fe612bfac3dccf: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t599;
    *(uint8_t*)0xc431ce2d3f674838 = t599;

    // 0xc8fe612bfac3dcd1: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t600;
    *(uint8_t*)0xc431ce2d3f674838 = t600;

    // 0xc8fe612bfac3dcd3: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t601;
    *(uint8_t*)0xc431ce2d3f674838 = t601;

    // 0xc8fe612bfac3dcd5: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t602;
    *(uint8_t*)0xc431ce2d3f674838 = t602;

    // 0xc8fe612bfac3dcd7: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t603;
    *(uint8_t*)0xc431ce2d3f674838 = t603;

    // 0xc8fe612bfac3dcd9: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t604;
    *(uint8_t*)0xc431ce2d3f674838 = t604;

    // 0xc8fe612bfac3dcdb: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t605;
    *(uint8_t*)0xc431ce2d3f674838 = t605;

    // 0xc8fe612bfac3dcdd: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t606;
    *(uint8_t*)0xc431ce2d3f674838 = t606;

    // 0xc8fe612bfac3dcdf: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t607;
    *(uint8_t*)0xc431ce2d3f674838 = t607;

    // 0xc8fe612bfac3dce1: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t608;
    *(uint8_t*)0xc431ce2d3f674838 = t608;

    // 0xc8fe612bfac3dce3: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t609;
    *(uint8_t*)0xc431ce2d3f674838 = t609;

    // 0xc8fe612bfac3dce5: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t610;
    *(uint8_t*)0xc431ce2d3f674838 = t610;

    // 0xc8fe612bfac3dce7: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t611;
    *(uint8_t*)0xc431ce2d3f674838 = t611;

    // 0xc8fe612bfac3dce9: add byte ptr [rax], al
    *(uint8_t*)0xc431ce2d3f674838 = t612;
    *(uint8_t*)0xc431ce2d3f674838 = t612;
```
