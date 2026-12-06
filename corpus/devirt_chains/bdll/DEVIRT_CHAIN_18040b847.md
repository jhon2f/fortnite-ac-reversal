# Devirtualized pseudocode — chain bdll_18040b847

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040b847` |
| seed | `0xc31bad39b24c28fd` |
| insns_emulated | `4000` |
| expected_insns | `2991` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44e9da344ff8a398` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2020 |
| raw mem_writes | 5413 |
| stmts after lifting | 7433 |
| constant-only writes before fold | 6071 |
| constant-only writes after fold  | 6071 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 5297 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x44e9da344ff89606
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44e9da344ff8a39a
```

## CSE common sub-expressions

```
    t1 = (v3877 - v3870)
    t2 = (v3887 + v3879)
    t3 = (v3899 + v3907)
    t4 = (v4029 - v4022)
    t5 = (v4039 + v4031)
    t6 = (v4051 + v4059)
    t7 = (v8588 - v8347)
    t8 = (v8690 + v8598)
    t9 = zext<?>(v8715)
   t10 = zext<?>(v8720)
   t11 = zext<?>(v8730)
   t12 = zext<?>(v8733)
   t13 = zext<?>(v8741)
   t14 = zext<?>(v8750)
   t15 = zext<?>(v8759)
   t16 = zext<?>(v8767)
   t17 = zext<?>(v8776)
   t18 = zext<?>(v8779)
   t19 = zext<?>(v8788)
   t20 = (v8796 >> 0x18)
   t21 = zext<?>(v8805)
   t22 = zext<?>(v8808)
   t23 = (v8816 >> 0x17)
   t24 = zext<?>(v8827)
   t25 = concat(0x0, (((~(v8844) & ~(v8848)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v8860)
   t27 = zext<?>(v8871)
   t28 = zext<?>(v8880)
   t29 = (v8881 << 0x18)
   t30 = (v8789 | v8891)
   t31 = zext<?>(v8907)
   t32 = (v8915 >> 0x30)
   t33 = (v8818 >> 0x2f)
   t34 = zext<?>(v8931)
   t35 = zext<?>(v8939)
   t36 = concat(0x0, (((~(v8956) & ~(v8960)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v8971)
   t38 = concat(0x0, ((v8977 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v8981)
   t40 = zext<?>(v8989)
   t41 = zext<?>(v8997)
   t42 = concat(extract<63:16>(v8917), (extract<15:0>(v8917) + zext<?>(v9008)))
   t43 = zext<?>(v9022)
   t44 = zext<?>(v9031)
   t45 = (v9032 << 0x30)
   t46 = (v8898 & v9047)
   t47 = (v9049 | v9040)
   t48 = (v9081 * v9083)
   t49 = (v9083 - v9056)
   t50 = (v9085 - v9056)
   t51 = (v9101 - v9097)
   t52 = (v9123 + v9056)
   t53 = (v9312 - v9250)
   t54 = (v9340 + v9330)
   t55 = (v9417 * v9409)
   t56 = (v9423 - v9413)
   t57 = (v9413 + v9367)
   t58 = (v9447 + v9439)
   t59 = (v9556 * v9558)
   t60 = (v9609 - v9616)
   t61 = (v9626 + v9618)
   t62 = concat(extract<63:8>(v9579), 0x1)
   t63 = (v9808 * v9616)
   t64 = (v9810 - v9804)
   t65 = (v9824 + v9804)
   t66 = (v9836 * v9616)
   t67 = (v9842 * v9616)
   t68 = (v9616 + v9828)
   t69 = (v9838 - v9828)
   t70 = (v9848 + v9866)
   t71 = (v9866 + v9828)
   t72 = (v9844 - v9878)
   t73 = (v9870 + v9896)
   t74 = -(v9878)
   t75 = (v9908 - v9896)
   t76 = (v9951 * v9953)
   t77 = (v10128 & 0xffffffffffffff00)
   t78 = (v10137 | v10130)
   t79 = (v10146 * v10139)
   t80 = (v10152 * v10139)
   t81 = (v10154 + v10126)
   t82 = (v10173 + v10148)
   t83 = (v10723 ^ v10721)
   t84 = (v10725 * v10721)
   t85 = (v10736 >> 0x3c)
   t86 = (v10745 >> 0x20)
   t87 = (v10747 >> (zext<64>(extract<7:0>(v10738)) & 0x3f))
   t88 = (v10754 ^ v10732)
   t89 = (v10772 ^ v10770)
   t90 = (v10774 * v10770)
   t91 = (v10785 >> 0x3c)
   t92 = (v10794 >> 0x20)
   t93 = (v10796 >> (zext<64>(extract<7:0>(v10787)) & 0x3f))
   t94 = (v10768 * v10721)
   t95 = (v10803 ^ v10781)
   t96 = (v10814 * v10770)
   t97 = (v10821 ^ v10810)
   t98 = (v10834 ^ v10832)
   t99 = (v10847 * v10832)
  t100 = (v10858 >> 0x3c)
  t101 = (v10867 >> 0x20)
  t102 = (v10869 >> (zext<64>(extract<7:0>(v10860)) & 0x3f))
  t103 = (v10883 ^ v10825)
  t104 = (v10876 ^ v10854)
  t105 = (v10892 * v10832)
  t106 = (v10899 ^ v10810)
  t107 = (v10921 ^ v10903)
  t108 = (v10923 | v10885)
  t109 = (v10939 ^ v10937)
  t110 = (v10941 * v10937)
  t111 = (v10952 >> 0x3c)
  t112 = (v10961 >> 0x20)
  t113 = (v10963 >> (zext<64>(extract<7:0>(v10954)) & 0x3f))
  t114 = (v10970 ^ v10948)
  t115 = (v10977 * v10937)
  t116 = (v11015 ^ v10810)
  t117 = (v11026 ^ v11019)
  t118 = (v11028 | v10930)
  t119 = concat(0x0, ((v11040 == 1) ? 0x1 : 0x0))
  t120 = (v11444 ^ v11442)
  t121 = (v11446 * v11442)
  t122 = (v11457 >> 0x3c)
  t123 = (v11466 >> 0x20)
  t124 = (v11468 >> (zext<64>(extract<7:0>(v11459)) & 0x3f))
  t125 = (v11484 ^ v11482)
  t126 = (v11486 * v11482)
  t127 = (v11497 >> 0x3c)
  t128 = (v11506 >> 0x20)
  t129 = (v11508 >> (zext<64>(extract<7:0>(v11499)) & 0x3f))
  t130 = (v11475 ^ v11453)
  t131 = (v11522 * v11442)
  t132 = (v11515 ^ v11493)
  t133 = (v11533 * v11482)
  t134 = (v11529 ^ v11540)
  t135 = (v11551 ^ v11544)
  t136 = (v11573 ^ v11560)
  t137 = (v11575 * v11560)
  t138 = (v11586 >> 0x3c)
  t139 = (v11595 >> 0x20)
  t140 = (v11597 >> (zext<64>(extract<7:0>(v11588)) & 0x3f))
  t141 = (v11604 ^ v11582)
  t142 = (v11611 * v11560)
  t143 = (v11618 ^ v11540)
  t144 = (v11629 ^ v11622)
  t145 = (v11631 | v11553)
  t146 = concat(extract<63:8>(v11553), ((v11652 == 1) ? 0x1 : 0x0))
  t147 = (v11440 ^ v11656)
  t148 = (v11658 * v11656)
  t149 = (v11669 >> 0x3c)
  t150 = (v11678 >> 0x20)
  t151 = (v11680 >> (zext<64>(extract<7:0>(v11671)) & 0x3f))
  t152 = (v11687 ^ v11665)
  t153 = (v11694 * v11656)
  t154 = (v11701 ^ v11540)
  t155 = concat(0x0, ((v11727 == 1) ? 0x1 : 0x0))
  t156 = (v11850 * v9930)
  t157 = zext<?>(v11996)
  t158 = zext<?>(v11999)
  t159 = zext<?>(v12007)
  t160 = zext<?>(v12010)
  t161 = (v12018 >> 0x1d)
  t162 = zext<?>(v12027)
  t163 = zext<?>(v12030)
  t164 = zext<?>(v12046)
  t165 = (v12047 << 0x1d)
  t166 = (v12011 | v12057)
  t167 = zext<?>(v12071)
  t168 = (v11940 >> 0x3a)
  t169 = concat(extract<63:8>(v12079), (extract<7:0>(v12079) + zext<?>(v12088)))
  t170 = zext<?>(v12103)
  t171 = (v12104 << 0x3a)
  t172 = (v12064 & v12113)
  t173 = (v12115 | v12106)
  t174 = (v12129 - v12122)
  t175 = (v12561 ^ v12559)
  t176 = (v12563 * v12559)
  t177 = (v12574 >> 0x3c)
  t178 = (v12583 >> 0x20)
  t179 = (v12585 >> (zext<64>(extract<7:0>(v12576)) & 0x3f))
  t180 = (v12592 ^ v12570)
  t181 = (v12617 * v12559)
  t182 = (v12624 ^ v10810)
  t183 = (v12669 + v12661)
  t184 = (v12832 ^ v12828)
  t185 = (v12834 * v12828)
  t186 = (v12845 >> 0x3c)
  t187 = (v12854 >> 0x20)
  t188 = (v12856 >> (zext<64>(extract<7:0>(v12847)) & 0x3f))
  t189 = (v12863 ^ v12841)
  t190 = (v12880 * v12828)
  t191 = (v12887 ^ v11540)
  t192 = (v12962 + v12954)
  t193 = (v13034 - v13027)
  t194 = (v13044 + v13036)
  t195 = (v13275 - v13273)
  t196 = (v13289 - v13291)
  t197 = (v13285 + v13273)
  t198 = (v14014 - v14007)
  t199 = (v14024 + v14016)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2247)
  t257 = extract<55:48>(v2247)
  t258 = extract<47:40>(v2247)
  t259 = extract<39:32>(v2247)
  t260 = extract<31:24>(v2247)
  t261 = extract<23:16>(v2247)
  t262 = extract<15:8>(v2247)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v3309)
  t285 = extract<55:48>(v3309)
  t286 = extract<47:40>(v3309)
  t287 = extract<39:32>(v3309)
  t288 = extract<31:24>(v3309)
  t289 = extract<23:16>(v3309)
  t290 = extract<15:8>(v3309)
  t291 = extract<63:56>(v3335)
  t292 = extract<55:48>(v3335)
  t293 = extract<47:40>(v3335)
  t294 = extract<39:32>(v3335)
  t295 = extract<31:24>(v3335)
  t296 = extract<23:16>(v3335)
  t297 = extract<15:8>(v3335)
  t298 = extract<63:56>(v3348)
  t299 = extract<55:48>(v3348)
  t300 = extract<47:40>(v3348)
  t301 = extract<39:32>(v3348)
  t302 = extract<31:24>(v3348)
  t303 = extract<23:16>(v3348)
  t304 = extract<15:8>(v3348)
  t305 = extract<63:56>(v3361)
  t306 = extract<55:48>(v3361)
  t307 = extract<47:40>(v3361)
  t308 = extract<39:32>(v3361)
  t309 = extract<31:24>(v3361)
  t310 = extract<23:16>(v3361)
  t311 = extract<15:8>(v3361)
  t312 = extract<63:56>(v3374)
  t313 = extract<55:48>(v3374)
  t314 = extract<47:40>(v3374)
  t315 = extract<39:32>(v3374)
  t316 = extract<31:24>(v3374)
  t317 = extract<23:16>(v3374)
  t318 = extract<15:8>(v3374)
  t319 = extract<63:56>(v3387)
  t320 = extract<55:48>(v3387)
  t321 = extract<47:40>(v3387)
  t322 = extract<39:32>(v3387)
  t323 = extract<31:24>(v3387)
  t324 = extract<23:16>(v3387)
  t325 = extract<15:8>(v3387)
  t326 = extract<63:56>(v3413)
  t327 = extract<55:48>(v3413)
  t328 = extract<47:40>(v3413)
  t329 = extract<39:32>(v3413)
  t330 = extract<31:24>(v3413)
  t331 = extract<23:16>(v3413)
  t332 = extract<15:8>(v3413)
  t333 = extract<63:56>(v3426)
  t334 = extract<55:48>(v3426)
  t335 = extract<47:40>(v3426)
  t336 = extract<39:32>(v3426)
  t337 = extract<31:24>(v3426)
  t338 = extract<23:16>(v3426)
  t339 = extract<15:8>(v3426)
  t340 = extract<63:56>(v3439)
  t341 = extract<55:48>(v3439)
  t342 = extract<47:40>(v3439)
  t343 = extract<39:32>(v3439)
  t344 = extract<31:24>(v3439)
  t345 = extract<23:16>(v3439)
  t346 = extract<15:8>(v3439)
  t347 = extract<63:56>(v3911)
  t348 = extract<55:48>(v3911)
  t349 = extract<47:40>(v3911)
  t350 = extract<39:32>(v3911)
  t351 = extract<31:24>(v3911)
  t352 = extract<23:16>(v3911)
  t353 = extract<15:8>(v3911)
  t354 = extract<63:56>(v4063)
  t355 = extract<55:48>(v4063)
  t356 = extract<47:40>(v4063)
  t357 = extract<39:32>(v4063)
  t358 = extract<31:24>(v4063)
  t359 = extract<23:16>(v4063)
  t360 = extract<15:8>(v4063)
  t361 = extract<63:56>(v8694)
  t362 = extract<55:48>(v8694)
  t363 = extract<47:40>(v8694)
  t364 = extract<39:32>(v8694)
  t365 = extract<31:24>(v8694)
  t366 = extract<23:16>(v8694)
  t367 = extract<15:8>(v8694)
  t368 = extract<31:0>(v8713)
  t369 = (v8715 & 0xffffff)
  t370 = (v8730 & 0x50cc34)
  t371 = (v8733 + v8733)
  t372 = (0x50cc34 + extract<31:0>(v8713))
  t373 = (v8750 & 0xffffff)
  t374 = -(v8741)
  t375 = extract<31:0>((v8713 + v8768))
  t376 = (v8776 + 0x50cc34)
  t377 = (v8779 & 0xffffff)
  t378 = extract<31:0>(v8798)
  t379 = (v8805 & 0xffffff)
  t380 = (extract<31:0>(v8820) & 0x26371c)
  t381 = (v8788 - v8759)
  t382 = (v8759 - v8720)
  t383 = ((extract<31:0>(v8798) + 0xff931b8e) + zext<?>(v8854))
  t384 = (v8860 - v8827)
  t385 = (v8871 - extract<31:0>(v8850))
  t386 = (v8880 & 0xffffff)
  t387 = (extract<31:0>(v8924) & 0x94b)
  t388 = (v8860 & 0xffffff)
  t389 = (v8907 - v8939)
  t390 = (v8827 | extract<31:0>(v8850))
  t391 = (extract<31:0>(v8979) & extract<31:0>(v8850))
  t392 = (v8981 | extract<31:0>(v8962))
  t393 = (v8989 + v8931)
  t394 = (v8939 - v8808)
  t395 = (extract<31:0>(v9014) - v8997)
  t396 = (v9022 + 0xffff84a5)
  t397 = extract<63:56>(v9660)
  t398 = extract<55:48>(v9660)
  t399 = extract<47:40>(v9660)
  t400 = extract<39:32>(v9660)
  t401 = extract<31:24>(v9660)
  t402 = extract<23:16>(v9660)
  t403 = extract<15:8>(v9660)
  t404 = extract<63:56>(v9131)
  t405 = extract<55:48>(v9131)
  t406 = extract<47:40>(v9131)
  t407 = extract<39:32>(v9131)
  t408 = extract<31:24>(v9131)
  t409 = extract<23:16>(v9131)
  t410 = extract<15:8>(v9131)
  t411 = extract<63:56>(v9344)
  t412 = extract<55:48>(v9344)
  t413 = extract<47:40>(v9344)
  t414 = extract<39:32>(v9344)
  t415 = extract<31:24>(v9344)
  t416 = extract<23:16>(v9344)
  t417 = extract<15:8>(v9344)
  t418 = extract<63:56>(v9461)
  t419 = extract<55:48>(v9461)
  t420 = extract<47:40>(v9461)
  t421 = extract<39:32>(v9461)
  t422 = extract<31:24>(v9461)
  t423 = extract<23:16>(v9461)
  t424 = extract<15:8>(v9461)
  t425 = extract<63:56>(v9554)
  t426 = extract<55:48>(v9554)
  t427 = extract<47:40>(v9554)
  t428 = extract<39:32>(v9554)
  t429 = extract<31:24>(v9554)
  t430 = extract<23:16>(v9554)
  t431 = extract<15:8>(v9554)
  t432 = extract<63:56>(v9579)
  t433 = extract<55:48>(v9579)
  t434 = extract<47:40>(v9579)
  t435 = extract<39:32>(v9579)
  t436 = extract<31:24>(v9579)
  t437 = extract<23:16>(v9579)
  t438 = extract<15:8>(v9579)
  t439 = extract<63:56>(v9930)
  t440 = extract<55:48>(v9930)
  t441 = extract<47:40>(v9930)
  t442 = extract<39:32>(v9930)
  t443 = extract<31:24>(v9930)
  t444 = extract<23:16>(v9930)
  t445 = extract<15:8>(v9930)
  t446 = extract<63:56>(v9965)
  t447 = extract<55:48>(v9965)
  t448 = extract<47:40>(v9965)
  t449 = extract<39:32>(v9965)
  t450 = extract<31:24>(v9965)
  t451 = extract<23:16>(v9965)
  t452 = extract<15:8>(v9965)
  t453 = extract<63:56>(v10177)
  t454 = extract<55:48>(v10177)
  t455 = extract<47:40>(v10177)
  t456 = extract<39:32>(v10177)
  t457 = extract<31:24>(v10177)
  t458 = extract<23:16>(v10177)
  t459 = extract<15:8>(v10177)
  t460 = extract<63:56>(v10588)
  t461 = extract<55:48>(v10588)
  t462 = extract<47:40>(v10588)
  t463 = extract<39:32>(v10588)
  t464 = extract<31:24>(v10588)
  t465 = extract<23:16>(v10588)
  t466 = extract<15:8>(v10588)
  t467 = extract<63:56>(v10615)
  t468 = extract<55:48>(v10615)
  t469 = extract<47:40>(v10615)
  t470 = extract<39:32>(v10615)
  t471 = extract<31:24>(v10615)
  t472 = extract<23:16>(v10615)
  t473 = extract<15:8>(v10615)
  t474 = extract<63:56>(v10810)
  t475 = extract<55:48>(v10810)
  t476 = extract<47:40>(v10810)
  t477 = extract<39:32>(v10810)
  t478 = extract<31:24>(v10810)
  t479 = extract<23:16>(v10810)
  t480 = extract<15:8>(v10810)
  t481 = extract<63:56>(v11440)
  t482 = extract<55:48>(v11440)
  t483 = extract<47:40>(v11440)
  t484 = extract<39:32>(v11440)
  t485 = extract<31:24>(v11440)
  t486 = extract<23:16>(v11440)
  t487 = extract<15:8>(v11440)
  t488 = (v11712 - v11719)
  t489 = extract<63:56>(v11860)
  t490 = extract<55:48>(v11860)
  t491 = extract<47:40>(v11860)
  t492 = extract<39:32>(v11860)
  t493 = extract<31:24>(v11860)
  t494 = extract<23:16>(v11860)
  t495 = extract<15:8>(v11860)
  t496 = extract<63:56>(v11901)
  t497 = extract<55:48>(v11901)
  t498 = extract<47:40>(v11901)
  t499 = extract<39:32>(v11901)
  t500 = extract<31:24>(v11901)
  t501 = extract<23:16>(v11901)
  t502 = extract<15:8>(v11901)
  t503 = extract<63:56>(v11914)
  t504 = extract<55:48>(v11914)
  t505 = extract<47:40>(v11914)
  t506 = extract<39:32>(v11914)
  t507 = extract<31:24>(v11914)
  t508 = extract<23:16>(v11914)
  t509 = extract<15:8>(v11914)
  t510 = extract<63:56>(v11927)
  t511 = extract<55:48>(v11927)
  t512 = extract<47:40>(v11927)
  t513 = extract<39:32>(v11927)
  t514 = extract<31:24>(v11927)
  t515 = extract<23:16>(v11927)
  t516 = extract<15:8>(v11927)
  t517 = extract<63:56>(v11955)
  t518 = extract<55:48>(v11955)
  t519 = extract<47:40>(v11955)
  t520 = extract<39:32>(v11955)
  t521 = extract<31:24>(v11955)
  t522 = extract<23:16>(v11955)
  t523 = extract<15:8>(v11955)
  t524 = extract<31:0>(v11940)
  t525 = (v11996 & 0x1fffffff)
  t526 = extract<31:0>((0x10 + v11940))
  t527 = (v12007 & 0x1fffffff)
  t528 = extract<31:0>(v12020)
  t529 = (v12027 & 0x1fffffff)
  t530 = (v12010 - v11999)
  t531 = (extract<31:0>(v12020) + zext<?>(v12040))
  t532 = (v12046 & 0x1fffffff)
  t533 = (v12071 - v12030)
  t534 = (extract<7:0>(v12079) + zext<?>(v12088))
  t535 = zext<?>(v12102)
  t536 = extract<63:56>(v13338)
  t537 = extract<55:48>(v13338)
  t538 = extract<47:40>(v13338)
  t539 = extract<39:32>(v13338)
  t540 = extract<31:24>(v13338)
  t541 = extract<23:16>(v13338)
  t542 = extract<15:8>(v13338)
  t543 = extract<63:56>(v13379)
  t544 = extract<55:48>(v13379)
  t545 = extract<47:40>(v13379)
  t546 = extract<39:32>(v13379)
  t547 = extract<31:24>(v13379)
  t548 = extract<23:16>(v13379)
  t549 = extract<15:8>(v13379)
  t550 = extract<63:56>(v13860)
  t551 = extract<55:48>(v13860)
  t552 = extract<47:40>(v13860)
  t553 = extract<39:32>(v13860)
  t554 = extract<31:24>(v13860)
  t555 = extract<23:16>(v13860)
  t556 = extract<15:8>(v13860)
  t557 = extract<63:56>(v13873)
  t558 = extract<55:48>(v13873)
  t559 = extract<47:40>(v13873)
  t560 = extract<39:32>(v13873)
  t561 = extract<31:24>(v13873)
  t562 = extract<23:16>(v13873)
  t563 = extract<15:8>(v13873)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181333941: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18088b1fb: mov rbp, rsp
    rbp = v2770;

    // 0x18088b205: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18088b20d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18088b21c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18088b24f: mov r14, rsi
    r14 = v2851;

    // 0x18088b271: mov rdx, rax
    rdx = v2792;

    // 0x18088b278: mov r9, r13
    r9 = v2888;

    // 0x18088b28a: mov r11, rcx
    r11 = v2919;

    // 0x18088b28d: mov rbx, rcx
    rbx = v2919;

    // 0x18088b290: xor r11, r10
    r11 = v2921;

    // 0x18088b297: mov rcx, r11
    rcx = v2934;

    // 0x18088b29e: mov r8, r11
    r8 = v2934;

    // 0x18088b2c6: mov r10, rbx
    r10 = v2925;

    // 0x18088b2c9: xor r10, r9
    r10 = v2984;

    // 0x18088b2d0: mov rcx, r10
    rcx = v2995;

    // 0x18088b2d7: mov r11, r10
    r11 = v2995;

    // 0x18088b2eb: mov r15, r11
    r15 = v3031;

    // 0x18088b305: mov r10, rbx
    r10 = v2925;

    // 0x18088b308: mov rax, rbx
    rax = v2925;

    // 0x18088b312: xor r10, r8
    r10 = v3053;

    // 0x18088b319: mov rcx, r10
    rcx = v3077;

    // 0x18088b320: mov r11, r10
    r11 = v3077;

    // 0x18088b34a: or rcx, r9
    rcx = v3046;

    // 0x18088b35a: mov r9, rax
    r9 = v3057;

    // 0x18088b35d: xor r9, r8
    r9 = v3160;

    // 0x18088b364: mov rcx, r9
    rcx = v3171;

    // 0x18088b36b: mov r10, r9
    r10 = v3171;

    // 0x18088b3a0: mov rcx, rdx
    rcx = v2896;

    // 0x18088b3b6: imul rdi, r15
    rdi = v2965;

    // 0x18088b3c4: imul rsi, r14
    rsi = v3284;

    // 0x18088b3c8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18088b3d3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18088b3df: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18088b3eb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18088b3f7: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18088b406: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18088b415: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18088b424: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18088b442: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18088b451: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18088b460: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18088b47c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2807;

    // 0x18088b486: mov r9, r13
    r9 = v2888;

    // 0x18088b496: mov r11, rdx
    r11 = v3452;

    // 0x18088b499: xor r11, r10
    r11 = v3475;

    // 0x18088b4a0: mov rcx, r11
    rcx = v3486;

    // 0x18088b4a7: mov r8, r11
    r8 = v3486;

    // 0x18088b4cf: mov r10, rdx
    r10 = v3452;

    // 0x18088b4d2: xor r10, r9
    r10 = v3536;

    // 0x18088b4d9: mov rcx, r10
    rcx = v3547;

    // 0x18088b4e0: mov rax, r10
    rax = v3547;

    // 0x18088b4fe: mov r10, rdx
    r10 = v3452;

    // 0x18088b508: xor r10, r9
    r10 = v3594;

    // 0x18088b50f: mov rcx, r10
    rcx = v3616;

    // 0x18088b516: mov r11, r10
    r11 = v3616;

    // 0x18088b51d: shr r11, cl
    r11 = v3631;

    // 0x18088b55a: or r9, rcx
    r9 = v3647;

    // 0x18088b56a: xor rdx, r9
    rdx = v3717;

    // 0x18088b571: mov rcx, rdx
    rcx = v3726;

    // 0x18088b578: mov r11, rdx
    r11 = v3726;

    // 0x18088b5a3: mov rcx, rax
    rcx = v3787;

    // 0x18088b5bd: imul rdi, rcx
    rdi = v3517;

    // 0x18088b5c4: mov rax, qword ptr [rbp - 0x30]
    rax = v2851;

    // 0x18088b5c8: imul r9, rax
    r9 = v3836;

    // 0x18088b5cc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x18088b5e3: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3387;

    // 0x18088b5ea: sub rdi, rsi
    rdi = t1;

    // 0x18088b5f7: add r9, rdi
    r9 = t2;

    // 0x18088b607: imul r9, rax
    r9 = v3889;

    // 0x18088b60b: add rdi, r9
    rdi = t3;

    // 0x18088b629: mov rdi, r13
    rdi = v2888;

    // 0x18088b63c: imul r8, rcx
    r8 = v3953;

    // 0x18088b660: imul rdi, rax
    rdi = v3992;

    // 0x18088b677: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3361;

    // 0x18088b67e: sub rdi, rsi
    rdi = t4;

    // 0x18088b68b: add r8, rdi
    r8 = t5;

    // 0x18088b69b: imul r8, rax
    r8 = v4041;

    // 0x18088b69f: add rdi, r8
    rdi = t6;

    // 0x18088b6c7: mov rsi, r15
    rsi = v4095;

    // 0x18088b6da: imul rdi, rax
    rdi = v4115;

    // 0x18088b70e: mov r10, r14
    r10 = v3456;

    // 0x18088b711: mov rsi, r15
    rsi = v4095;

    // 0x18088b724: imul rdi, rax
    rdi = v4190;

    // 0x18088b746: mov r8, r14
    r8 = v4220;

    // 0x18088b750: mov rcx, r8
    rcx = v4233;

    // 0x18088b757: mov rsi, r8
    rsi = v4233;

    // 0x18088b76b: mov r11, r14
    r11 = v4220;

    // 0x18088b775: mov rcx, r11
    rcx = v4273;

    // 0x18088b77c: mov rbx, r11
    rbx = v4273;

    // 0x18088b7ae: mov r9, r14
    r9 = v4220;

    // 0x18088b7b8: mov rcx, r9
    rcx = v4351;

    // 0x18088b7bf: mov r11, r9
    r11 = v4351;

    // 0x18088b7ea: mov r11, r14
    r11 = v4220;

    // 0x18088b7f4: mov rcx, r11
    rcx = v4418;

    // 0x18088b7fb: mov rbx, r11
    rbx = v4418;

    // 0x18088b843: mov rbx, r14
    rbx = v4220;

    // 0x18088b846: mov r10, r14
    r10 = v4220;

    // 0x18088b854: mov rdx, r14
    rdx = v4220;

    // 0x18088b8ea: mov r10, rbx
    r10 = v4519;

    // 0x18088b8ed: mov r8, rbx
    r8 = v4519;

    // 0x18088b921: sub rsi, r13
    rsi = v4804;

    // 0x18088b924: add rcx, r13
    rcx = v4812;

    // 0x18088b927: imul rsi, qword ptr [rbp - 0x30]
    rsi = v4865;

    // 0x18088b953: mov rdx, rax
    rdx = v4895;

    // 0x18088b956: mov r8, rax
    r8 = v4895;

    // 0x18088b985: or rdi, rdx
    rdi = v4919;

    // 0x18088b98a: mov rdx, r8
    rdx = v4928;

    // 0x18088b9b0: or rdi, rax
    rdi = v5077;

    // 0x18088b9b7: mov rax, qword ptr [rbp - 0x98]
    rax = v4585;

    // 0x18088b9c1: mov r8, rax
    r8 = v5104;

    // 0x18088b9c9: mov rsi, r10
    rsi = v4777;

    // 0x18088b9da: mov r9, r8
    r9 = v5111;

    // 0x18088b9e7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4543;

    // 0x18088b9f4: mov rax, qword ptr [rbp - 0x48]
    rax = v4565;

    // 0x18088ba54: mov rax, rsi
    rax = v5312;

    // 0x18088ba91: mov r8, r11
    r8 = v5304;

    // 0x18088bade: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5285;

    // 0x18088baf0: mov rax, qword ptr [rbp - 0x78]
    rax = v5401;

    // 0x18088bb05: mov r8, qword ptr [rbp - 0x68]
    r8 = v5572;

    // 0x18088bb39: mov rax, qword ptr [rbp - 0x10]
    rax = v5172;

    // 0x18088bb5d: mov rax, qword ptr [rbp - 0x20]
    rax = v5319;

    // 0x18088bb6b: mov rax, qword ptr [rbp - 0x28]
    rax = v5304;

    // 0x18088bbc3: mov rax, qword ptr [rbp - 0x28]
    rax = v5304;

    // 0x18088bbca: mov r13, qword ptr [rbp - 0x138]
    r13 = v5432;

    // 0x18088bbdf: mov r8, qword ptr [rbp - 0x78]
    r8 = v5401;

    // 0x18088bc02: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5739;

    // 0x18088bc2e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4523;

    // 0x18088bc40: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5790;

    // 0x18088bc74: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5192;

    // 0x18088bc7e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5247;

    // 0x18088bc8e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4585;

    // 0x18088bc98: mov r8, qword ptr [rbp - 0x38]
    r8 = v5111;

    // 0x18088bca0: mov r9, qword ptr [rbp - 0x58]
    r9 = v5312;

    // 0x18088bcd0: mov r8, rdi
    r8 = v6304;

    // 0x18088bd04: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4565;

    // 0x18088bd22: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5672;

    // 0x18088bd60: mov r8, r11
    r8 = v6496;

    // 0x18088bd6a: mov rcx, r8
    rcx = v6549;

    // 0x18088bd71: mov rsi, r8
    rsi = v6549;

    // 0x18088bd92: mov r8, r11
    r8 = v6496;

    // 0x18088bd9c: mov rcx, r8
    rcx = v6616;

    // 0x18088bda3: mov rax, r8
    rax = v6616;

    // 0x18088bdc1: mov r9, r11
    r9 = v6496;

    // 0x18088bdcb: mov rcx, r9
    rcx = v6674;

    // 0x18088bdd2: mov r8, r9
    r8 = v6674;

    // 0x18088be04: mov rcx, r11
    rcx = v6739;

    // 0x18088be0b: mov rdi, r11
    rdi = v6739;

    // 0x18088be51: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4848;

    // 0x18088be58: or rdx, r11
    rdx = v6856;

    // 0x18088be65: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4895;

    // 0x18088be6c: mov rdi, r8
    rdi = v6867;

    // 0x18088be76: mov rcx, rdi
    rcx = v6878;

    // 0x18088be7d: mov rax, rdi
    rax = v6878;

    // 0x18088be9d: mov rdi, r8
    rdi = v6867;

    // 0x18088bea0: mov rbx, r8
    rbx = v6867;

    // 0x18088beaa: mov rcx, rdi
    rcx = v6935;

    // 0x18088beb1: mov r8, rdi
    r8 = v6935;

    // 0x18088beb8: shr r8, cl
    r8 = v6950;

    // 0x18088bebe: mov r10, r8
    r10 = v6964;

    // 0x18088becb: mov r9, rbx
    r9 = v6926;

    // 0x18088bed5: mov rcx, r9
    rcx = v6984;

    // 0x18088bedc: mov rdi, r9
    rdi = v6984;

    // 0x18088befe: mov r8, rbx
    r8 = v6926;

    // 0x18088bf01: mov r14, rbx
    r14 = v6926;

    // 0x18088bf0b: mov rcx, r8
    rcx = v7048;

    // 0x18088bf12: mov r9, r8
    r9 = v7048;

    // 0x18088bf4b: sub rsi, rdx
    rsi = v7115;

    // 0x18088bf4e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2851;

    // 0x18088bf52: imul rsi, rbx
    rsi = v7123;

    // 0x18088bf85: mov r9, r14
    r9 = v7039;

    // 0x18088bf8f: mov rcx, r9
    rcx = v7214;

    // 0x18088bf96: mov r10, r9
    r10 = v7214;

    // 0x18088bfd7: sub rax, rsi
    rax = v7307;

    // 0x18088bfe4: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3452;

    // 0x18088bfeb: mov r8, r15
    r8 = v7319;

    // 0x18088bfee: xor r8, rdi
    r8 = v7317;

    // 0x18088bff5: mov rcx, r8
    rcx = v7330;

    // 0x18088bffc: mov r9, r8
    r9 = v7330;

    // 0x18088c00a: add rax, rsi
    rax = v7303;

    // 0x18088c022: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2807;

    // 0x18088c029: mov r11, rbx
    r11 = v7131;

    // 0x18088c03d: sub rbx, rax
    rbx = v7422;

    // 0x18088c040: imul rbx, rcx
    rbx = v7424;

    // 0x18088c044: mov rsi, r9
    rsi = v7382;

    // 0x18088c047: sub rsi, rax
    rsi = v7436;

    // 0x18088c057: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2925;

    // 0x18088c05e: xor r8, rdi
    r8 = v7454;

    // 0x18088c065: mov rcx, r8
    rcx = v7465;

    // 0x18088c06c: mov r9, r8
    r9 = v7465;

    // 0x18088c098: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3787;

    // 0x18088c0a3: imul r14, rcx
    r14 = v7496;

    // 0x18088c0a7: mov rdi, r9
    rdi = v7515;

    // 0x18088c0aa: sub rdi, rax
    rdi = v7557;

    // 0x18088c0bd: mov r9, r15
    r9 = v7319;

    // 0x18088c0c0: xor r9, r8
    r9 = v7583;

    // 0x18088c0c7: mov rcx, r9
    rcx = v7594;

    // 0x18088c0ce: mov r13, r9
    r13 = v7594;

    // 0x18088c0f6: mov r8, r15
    r8 = v7319;

    // 0x18088c0f9: xor r8, rdi
    r8 = v7644;

    // 0x18088c100: mov rcx, r8
    rcx = v7655;

    // 0x18088c107: mov r9, r8
    r9 = v7655;

    // 0x18088c118: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3232;

    // 0x18088c129: imul rsi, rcx
    rsi = v7625;

    // 0x18088c14e: mov r8, r15
    r8 = v7319;

    // 0x18088c151: xor r8, rdi
    r8 = v7745;

    // 0x18088c158: mov rcx, r8
    rcx = v7756;

    // 0x18088c15f: mov r9, r8
    r9 = v7756;

    // 0x18088c193: mov r9, r15
    r9 = v7319;

    // 0x18088c196: xor r9, r8
    r9 = v7829;

    // 0x18088c19d: mov rcx, r9
    rcx = v7840;

    // 0x18088c1a4: mov r11, r9
    r11 = v7840;

    // 0x18088c1c5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5084;

    // 0x18088c1c9: lea rcx, [rdx + rcx]
    rcx = v7897;

    // 0x18088c1cd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7133;

    // 0x18088c1e2: mov r10, rcx
    r10 = v7916;

    // 0x18088c1ef: xor r15, rdx
    r15 = v7925;

    // 0x18088c1f6: mov rcx, r15
    rcx = v7934;

    // 0x18088c1fd: mov r8, r15
    r8 = v7934;

    // 0x18088c215: mov rcx, r8
    rcx = v7974;

    // 0x18088c218: sub rcx, rax
    rcx = v7992;

    // 0x18088c231: add rax, qword ptr [rbp - 0x128]
    rax = v3296;

    // 0x18088c252: mov r15, r10
    r15 = v7923;

    // 0x18088c255: add rcx, rdx
    rcx = v8070;

    // 0x18088c25c: mov r8, r9
    r8 = v7903;

    // 0x18088c2a5: mov r8, rdi
    r8 = v8216;

    // 0x18088c2ac: or rax, r8
    rax = v8171;

    // 0x18088c2ea: or rax, rdi
    rax = v8340;

    // 0x18088c2ed: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4895;

    // 0x18088c322: mov r8, rcx
    r8 = v8447;

    // 0x18088c329: or rdx, r8
    rdx = v8404;

    // 0x18088c35d: or rdx, rcx
    rdx = v8562;

    // 0x18088c368: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3309;

    // 0x18088c36f: sub rcx, rax
    rcx = t7;

    // 0x18088c372: add rax, rdx
    rax = v8347;

    // 0x18088c375: sub rcx, rdx
    rcx = v8590;

    // 0x18088c378: mov r9, qword ptr [rbp - 0x10]
    r9 = v7285;

    // 0x18088c37c: or r9, qword ptr [rbp - 0x48]
    r9 = v7404;

    // 0x18088c388: mov rdx, r15
    rdx = v8082;

    // 0x18088c38b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7697;

    // 0x18088c392: or rdx, r11
    rdx = v8643;

    // 0x18088c39c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4848;

    // 0x18088c3a3: or rdx, r10
    rdx = v8645;

    // 0x18088c3b0: imul rcx, rdx
    rcx = v8606;

    // 0x18088c3b4: add rcx, rax
    rcx = t8;

    // 0x18088c3be: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3439;

    // 0x18088c3c5: mov edx, edi
    rdx = t9;

    // 0x18088c3cd: and edx, r8d
    rdx = t10;

    // 0x18088c3d5: mov ecx, edi
    rcx = t11;

    // 0x18088c3d7: and ecx, eax
    rcx = t12;

    // 0x18088c3d9: add ecx, ecx
    rcx = t13;

    // 0x18088c3db: add eax, edi
    rax = t14;

    // 0x18088c3dd: and eax, r8d
    rax = t15;

    // 0x18088c3e0: neg ecx
    rcx = t16;

    // 0x18088c3e2: lea esi, [rdi + rcx]
    rsi = t17;

    // 0x18088c3e5: add esi, 0x50cc34
    rsi = t18;

    // 0x18088c3eb: and esi, r8d
    rsi = t19;

    // 0x18088c3ee: mov rbx, rdi
    rbx = v8713;

    // 0x18088c3f1: shr rbx, 0x18
    rbx = t20;

    // 0x18088c3f5: mov r14d, ebx
    r14 = t21;

    // 0x18088c3f8: and r14d, r8d
    r14 = t22;

    // 0x18088c3fb: mov r13, rdi
    r13 = v8713;

    // 0x18088c3fe: mov rcx, rdi
    rcx = v8713;

    // 0x18088c401: shr r13, 0x17
    r13 = t23;

    // 0x18088c405: and r13d, 0x26371c
    r13 = t24;

    // 0x18088c411: seta r8b
    r8 = t25;

    // 0x18088c417: adc ebx, 0xff931b8e
    rbx = t26;

    // 0x18088c41d: mov eax, ebx
    rax = t26;

    // 0x18088c41f: sub eax, r13d
    rax = t27;

    // 0x18088c422: sub eax, r8d
    rax = t28;

    // 0x18088c425: mov edi, eax
    rdi = t28;

    // 0x18088c427: shl rax, 0x18
    rax = t29;

    // 0x18088c42b: or rsi, rax
    rsi = t30;

    // 0x18088c433: and edi, edx
    rdi = t31;

    // 0x18088c435: mov rax, rcx
    rax = v8818;

    // 0x18088c438: shr rax, 0x30
    rax = t32;

    // 0x18088c43c: shr rcx, 0x2f
    rcx = t33;

    // 0x18088c440: and ecx, 0x94b
    rcx = t34;

    // 0x18088c446: and ebx, edx
    rbx = t35;

    // 0x18088c44c: seta dl
    rdx = t36;

    // 0x18088c451: or r13d, r8d
    r13 = t37;

    // 0x18088c454: sete dil
    rdi = t38;

    // 0x18088c458: and edi, r8d
    rdi = t39;

    // 0x18088c45b: or edi, edx
    rdi = t40;

    // 0x18088c45d: add edi, ecx
    rdi = t41;

    // 0x18088c462: adc ax, 0
    rax = t42;

    // 0x18088c466: sub eax, edi
    rax = t43;

    // 0x18088c468: add eax, 0xffff84a5
    rax = t44;

    // 0x18088c46d: shl rax, 0x30
    rax = t45;

    // 0x18088c47b: and rsi, r8
    rsi = t46;

    // 0x18088c47e: or rsi, rax
    rsi = t47;

    // 0x18088c481: mov rax, r11
    rax = v8643;

    // 0x18088c484: mov rdi, r11
    rdi = v8643;

    // 0x18088c487: or rax, r10
    rax = v9063;

    // 0x18088c497: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3335;

    // 0x18088c49e: imul rbx, rcx
    rbx = t48;

    // 0x18088c4a2: sub rcx, rsi
    rcx = t49;

    // 0x18088c4a5: imul rax, rcx
    rax = v9089;

    // 0x18088c4a9: sub rbx, rsi
    rbx = t50;

    // 0x18088c4ac: sub rbx, rax
    rbx = t51;

    // 0x18088c4af: mov r14, r15
    r14 = v8082;

    // 0x18088c4b6: add rbx, rax
    rbx = v9097;

    // 0x18088c4b9: add rbx, rsi
    rbx = t52;

    // 0x18088c4bc: mov rax, qword ptr [rbp - 0x38]
    rax = v6251;

    // 0x18088c4c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5312;

    // 0x18088c4dd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6304;

    // 0x18088c4e6: mov rcx, rdx
    rcx = v9181;

    // 0x18088c4ed: or r10, rcx
    r10 = v9155;

    // 0x18088c507: or r10, rcx
    r10 = v9236;

    // 0x18088c50a: mov rax, qword ptr [rbp - 0x80]
    rax = v6370;

    // 0x18088c512: or r12, rax
    r12 = v6322;

    // 0x18088c522: mov rax, qword ptr [rbp - 0x78]
    rax = v6503;

    // 0x18088c52a: or r12, rax
    r12 = v9275;

    // 0x18088c530: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6843;

    // 0x18088c538: mov r13, qword ptr [rbp - 0x178]
    r13 = v3348;

    // 0x18088c53f: sub r13, r10
    r13 = t53;

    // 0x18088c542: sub r13, r12
    r13 = v9314;

    // 0x18088c545: add r12, r10
    r12 = v9250;

    // 0x18088c548: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8672;

    // 0x18088c54f: imul r13, r11
    r13 = v9322;

    // 0x18088c553: add r13, r12
    r13 = t54;

    // 0x18088c556: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2807;

    // 0x18088c587: or r15, qword ptr [rbp - 0x60]
    r15 = v7535;

    // 0x18088c58b: mov rax, r15
    rax = v9393;

    // 0x18088c58e: or rax, rdi
    rax = v9400;

    // 0x18088c591: mov r8, qword ptr [rbp - 0x118]
    r8 = v3361;

    // 0x18088c598: lea rdi, [rdx + r8]
    rdi = v9409;

    // 0x18088c59c: imul rax, rdi
    rax = v9411;

    // 0x18088c5aa: imul rdi, r8
    rdi = t55;

    // 0x18088c5ae: add rdi, rdx
    rdi = v9419;

    // 0x18088c5b1: sub rdi, rax
    rdi = t56;

    // 0x18088c5b4: add rax, rcx
    rax = t57;

    // 0x18088c5c1: add r12, rax
    r12 = t58;

    // 0x18088c5c8: add r12, rdi
    r12 = v9449;

    // 0x18088c5d4: mov rax, qword ptr [rbp - 0xc0]
    rax = v7903;

    // 0x18088c5de: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4895;

    // 0x18088c5e8: sub rdx, rax
    rdx = v9497;

    // 0x18088c5ef: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3374;

    // 0x18088c5f6: sub rcx, rax
    rcx = v9516;

    // 0x18088c5f9: add rax, rdx
    rax = v9512;

    // 0x18088c5fc: sub rcx, rdx
    rcx = v9518;

    // 0x18088c5ff: imul rcx, r11
    rcx = v9534;

    // 0x18088c603: add rcx, rax
    rcx = v9542;

    // 0x18088c606: mov r11, rcx
    r11 = v9546;

    // 0x18088c613: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3387;

    // 0x18088c61a: imul rax, rcx
    rax = t59;

    // 0x18088c629: add rax, rcx
    rax = v9558;

    // 0x18088c636: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3400;

    // 0x18088c645: add rdx, rcx
    rdx = v9589;

    // 0x18088c655: mov r8, qword ptr [rbp - 0x190]
    r8 = v3413;

    // 0x18088c65c: sub rdi, r8
    rdi = t60;

    // 0x18088c669: add rcx, rdi
    rcx = t61;

    // 0x18088c66c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7263;

    // 0x18088c674: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2673;

    // 0x18088c67b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8084;

    // 0x18088c682: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8694;

    // 0x18088c6b4: mov r13, rdi
    r13 = v9645;

    // 0x18088c6b7: setne al
    rax = t62;

    // 0x18088c6ba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4848;

    // 0x18088c6f0: add rdi, r11
    rdi = v9781;

    // 0x18088c6fc: imul rax, rcx
    rax = v9628;

    // 0x18088c70a: imul rcx, r8
    rcx = t63;

    // 0x18088c70e: sub rcx, rax
    rcx = t64;

    // 0x18088c711: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7404;

    // 0x18088c715: imul rcx, rsi
    rcx = v9814;

    // 0x18088c719: add rcx, rax
    rcx = t65;

    // 0x18088c726: imul rax, r8
    rax = t66;

    // 0x18088c734: imul rdx, r8
    rdx = t67;

    // 0x18088c738: add r8, rcx
    r8 = t68;

    // 0x18088c73b: sub rax, rcx
    rax = t69;

    // 0x18088c73e: mov r14, qword ptr [rbp - 0x60]
    r14 = v7535;

    // 0x18088c742: imul rax, r14
    rax = v9856;

    // 0x18088c746: add r8, rax
    r8 = t70;

    // 0x18088c749: add rax, rcx
    rax = t71;

    // 0x18088c74c: sub rdx, rax
    rdx = t72;

    // 0x18088c74f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7697;

    // 0x18088c756: imul rdx, r9
    rdx = v9886;

    // 0x18088c75a: add r8, rdx
    r8 = t73;

    // 0x18088c75d: neg rax
    rax = t74;

    // 0x18088c760: sub rax, rdx
    rax = t75;

    // 0x18088c763: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9117;

    // 0x18088c76e: add rax, r8
    rax = v9900;

    // 0x18088c771: mov rdx, r13
    rdx = v9739;

    // 0x18088c785: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3426;

    // 0x18088c78c: imul rax, rcx
    rax = t76;

    // 0x18088c794: mov r13, r12
    r13 = v9924;

    // 0x18088c797: add rax, rcx
    rax = v9953;

    // 0x18088c7a1: mov r12, rdx
    r12 = v9938;

    // 0x18088c7a4: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4777;

    // 0x18088c7b3: add rdx, r10
    rdx = v9250;

    // 0x18088c7c0: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v2794;

    // 0x18088c7ce: mov r10, qword ptr [rbp - 0x40]
    r10 = v8616;

    // 0x18088c7d2: imul r10, rcx
    r10 = v10016;

    // 0x18088c7e6: sub rcx, rax
    rcx = v10046;

    // 0x18088c7e9: add r10, rax
    r10 = v10062;

    // 0x18088c7ec: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8645;

    // 0x18088c7f7: add r10, rcx
    r10 = v10084;

    // 0x18088c802: mov rax, qword ptr [rbp - 0xa8]
    rax = v2807;

    // 0x18088c80d: mov rcx, rax
    rcx = v10116;

    // 0x18088c810: mov r10, qword ptr [rbp - 0x110]
    r10 = v3439;

    // 0x18088c817: mov rax, r10
    rax = v10126;

    // 0x18088c81a: and rax, 0xffffffffffffff00
    rax = t77;

    // 0x18088c823: or rcx, rax
    rcx = t78;

    // 0x18088c830: imul rax, rcx
    rax = t79;

    // 0x18088c83e: imul rdx, rcx
    rdx = t80;

    // 0x18088c842: add rdx, r10
    rdx = t81;

    // 0x18088c848: imul r15, rdx
    r15 = v10158;

    // 0x18088c84c: add r15, rax
    r15 = t82;

    // 0x18088c857: add rbx, qword ptr [rbp - 0x50]
    rbx = v7148;

    // 0x18088c868: mov r8, rsi
    r8 = v9822;

    // 0x18088c86b: imul rax, rsi
    rax = v10206;

    // 0x18088c86f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7974;

    // 0x18088c876: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3296;

    // 0x18088c894: imul rax, r14
    rax = v10252;

    // 0x18088c8ab: imul rax, r9
    rax = v10282;

    // 0x18088c8b2: mov r10, rdx
    r10 = v10294;

    // 0x18088c8d6: add rcx, rdx
    rcx = v10324;

    // 0x18088c8e1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7382;

    // 0x18088c8e8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7515;

    // 0x18088c902: mov rdx, rcx
    rdx = v10377;

    // 0x18088c912: imul rax, r9
    rax = v10369;

    // 0x18088c930: add rax, qword ptr [rbp - 0x1a0]
    rax = v3322;

    // 0x18088c937: sub r11, rdi
    r11 = v9777;

    // 0x18088c944: add rcx, r11
    rcx = v10442;

    // 0x18088c947: imul rcx, r8
    rcx = v10444;

    // 0x18088c95b: imul rdx, r14
    rdx = v10466;

    // 0x18088c96f: imul rsi, r9
    rsi = v10488;

    // 0x18088c987: add rdi, rax
    rdi = v10426;

    // 0x18088c993: add rdi, r8
    rdi = v10546;

    // 0x18088c9ae: pop rbp
    rbp = v2057;

    // 0x1811d2253: mov rbp, rsp
    rbp = v10593;

    // 0x1811d225d: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x1811d2262: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v10401;

    // 0x1811d228a: mov r9, rsi
    r9 = v10645;

    // 0x1811d228d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811d22be: add r11, rcx
    r11 = v10705;

    // 0x1811d22cb: mov rdi, r14
    rdi = v10615;

    // 0x1811d22ce: xor rdi, rax
    rdi = t83;

    // 0x1811d22d1: imul rdi, rax
    rdi = t84;

    // 0x1811d22d5: mov rcx, rdi
    rcx = v10732;

    // 0x1811d22d8: shr rcx, 0x3c
    rcx = t85;

    // 0x1811d22dc: mov r8, rdi
    r8 = v10732;

    // 0x1811d22df: shr r8, 0x20
    r8 = t86;

    // 0x1811d22e3: shr r8, cl
    r8 = t87;

    // 0x1811d22e6: xor r8, rdi
    r8 = t88;

    // 0x1811d22e9: mov r15, r8
    r15 = v10761;

    // 0x1811d22f6: mov rbx, r14
    rbx = v10615;

    // 0x1811d22f9: xor rbx, r8
    rbx = t89;

    // 0x1811d22fc: imul rbx, r8
    rbx = t90;

    // 0x1811d2300: mov rcx, rbx
    rcx = v10781;

    // 0x1811d2303: shr rcx, 0x3c
    rcx = t91;

    // 0x1811d2307: mov rdi, rbx
    rdi = v10781;

    // 0x1811d230a: shr rdi, 0x20
    rdi = t92;

    // 0x1811d230e: shr rdi, cl
    rdi = t93;

    // 0x1811d2311: imul r15, rax
    r15 = t94;

    // 0x1811d2315: xor rdi, rbx
    rdi = t95;

    // 0x1811d2318: imul rdi, r8
    rdi = t96;

    // 0x1811d231c: xor rdi, r15
    rdi = t97;

    // 0x1811d2329: mov r8, r14
    r8 = v10615;

    // 0x1811d2330: xor r8, rax
    r8 = t98;

    // 0x1811d2333: imul r8, rax
    r8 = t99;

    // 0x1811d2337: mov rcx, r8
    rcx = v10854;

    // 0x1811d233a: shr rcx, 0x3c
    rcx = t100;

    // 0x1811d233e: mov rbx, r8
    rbx = v10854;

    // 0x1811d2341: shr rbx, 0x20
    rbx = t101;

    // 0x1811d2345: shr rbx, cl
    rbx = t102;

    // 0x1811d2352: xor rcx, rdi
    rcx = t103;

    // 0x1811d2355: xor rbx, r8
    rbx = t104;

    // 0x1811d2358: imul rbx, rax
    rbx = t105;

    // 0x1811d235c: xor rbx, r15
    rbx = t106;

    // 0x1811d236d: xor rax, rbx
    rax = t107;

    // 0x1811d2370: or rax, rcx
    rax = t108;

    // 0x1811d237d: mov r8, r14
    r8 = v10615;

    // 0x1811d2380: xor r8, rdi
    r8 = t109;

    // 0x1811d2383: imul r8, rdi
    r8 = t110;

    // 0x1811d2387: mov rcx, r8
    rcx = v10948;

    // 0x1811d238a: shr rcx, 0x3c
    rcx = t111;

    // 0x1811d238e: mov rbx, r8
    rbx = v10948;

    // 0x1811d2391: shr rbx, 0x20
    rbx = t112;

    // 0x1811d2395: shr rbx, cl
    rbx = t113;

    // 0x1811d2398: xor rbx, r8
    rbx = t114;

    // 0x1811d23a8: imul rbx, rdi
    rbx = t115;

    // 0x1811d23ac: xor rbx, r15
    rbx = t116;

    // 0x1811d23b9: xor rcx, rbx
    rcx = t117;

    // 0x1811d23bc: or rcx, rax
    rcx = t118;

    // 0x1811d23bf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10088;

    // 0x1811d23cc: sete al
    rax = t119;

    // 0x1811d23e3: mov r13, rdx
    r13 = v10617;

    // 0x1811d23f3: mov rdx, rcx
    rdx = v11042;

    // 0x1811d23f6: mov rbx, rcx
    rbx = v11042;

    // 0x1811d23f9: xor rbx, rdi
    rbx = v11080;

    // 0x1811d2400: mov rcx, rbx
    rcx = v11093;

    // 0x1811d2407: mov r8, rbx
    r8 = v11093;

    // 0x1811d241b: mov r15, rdx
    r15 = v11082;

    // 0x1811d241e: xor r15, r14
    r15 = v11122;

    // 0x1811d2425: mov rcx, r15
    rcx = v11133;

    // 0x1811d242c: mov rsi, r12
    rsi = v9984;

    // 0x1811d2433: mov r12, r15
    r12 = v11133;

    // 0x1811d246c: mov r14, rdx
    r14 = v11082;

    // 0x1811d246f: xor r14, rbx
    r14 = v11213;

    // 0x1811d2476: mov rcx, r14
    rcx = v11235;

    // 0x1811d247d: mov r15, r14
    r15 = v11235;

    // 0x1811d24b4: mov r15, rdx
    r15 = v11082;

    // 0x1811d24b7: xor r15, r14
    r15 = v11309;

    // 0x1811d24be: mov rcx, r15
    rcx = v11320;

    // 0x1811d24c5: mov r12, r15
    r12 = v11320;

    // 0x1811d24cc: shr r12, cl
    r12 = v11335;

    // 0x1811d250e: mov rdi, r13
    rdi = v11076;

    // 0x1811d2519: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v9579;

    // 0x1811d252a: mov r13, rsi
    r13 = v11440;

    // 0x1811d252d: xor r13, r12
    r13 = t120;

    // 0x1811d2530: imul r13, r12
    r13 = t121;

    // 0x1811d2534: mov rcx, r13
    rcx = v11453;

    // 0x1811d2537: shr rcx, 0x3c
    rcx = t122;

    // 0x1811d253b: mov r15, r13
    r15 = v11453;

    // 0x1811d253e: shr r15, 0x20
    r15 = t123;

    // 0x1811d2542: shr r15, cl
    r15 = t124;

    // 0x1811d254f: mov rdx, rsi
    rdx = v11440;

    // 0x1811d2552: xor rdx, rax
    rdx = t125;

    // 0x1811d2555: imul rdx, rax
    rdx = t126;

    // 0x1811d2559: mov rcx, rdx
    rcx = v11493;

    // 0x1811d255c: shr rcx, 0x3c
    rcx = t127;

    // 0x1811d2560: mov r9, rdx
    r9 = v11493;

    // 0x1811d2563: shr r9, 0x20
    r9 = t128;

    // 0x1811d2567: shr r9, cl
    r9 = t129;

    // 0x1811d256a: xor r15, r13
    r15 = t130;

    // 0x1811d256d: imul r15, r12
    r15 = t131;

    // 0x1811d2571: xor r9, rdx
    r9 = t132;

    // 0x1811d2574: imul r9, rax
    r9 = t133;

    // 0x1811d2578: xor r15, r9
    r15 = t134;

    // 0x1811d2585: xor rax, r15
    rax = t135;

    // 0x1811d2599: mov r15, rsi
    r15 = v11440;

    // 0x1811d259c: xor r15, rdx
    r15 = t136;

    // 0x1811d259f: imul r15, rdx
    r15 = t137;

    // 0x1811d25a3: mov rcx, r15
    rcx = v11582;

    // 0x1811d25a6: shr rcx, 0x3c
    rcx = t138;

    // 0x1811d25aa: mov r12, r15
    r12 = v11582;

    // 0x1811d25ad: shr r12, 0x20
    r12 = t139;

    // 0x1811d25b1: shr r12, cl
    r12 = t140;

    // 0x1811d25b4: xor r12, r15
    r12 = t141;

    // 0x1811d25b7: imul r12, rdx
    r12 = t142;

    // 0x1811d25bb: xor r12, r9
    r12 = t143;

    // 0x1811d25c8: xor rcx, r12
    rcx = t144;

    // 0x1811d25d1: or rcx, rax
    rcx = t145;

    // 0x1811d25d4: sete al
    rax = t146;

    // 0x1811d25e1: xor rsi, rdx
    rsi = t147;

    // 0x1811d25e4: imul rsi, rdx
    rsi = t148;

    // 0x1811d25e8: mov rcx, rsi
    rcx = v11665;

    // 0x1811d25eb: shr rcx, 0x3c
    rcx = t149;

    // 0x1811d25ef: mov r13, rsi
    r13 = v11665;

    // 0x1811d25f2: shr r13, 0x20
    r13 = t150;

    // 0x1811d25f6: shr r13, cl
    r13 = t151;

    // 0x1811d25f9: xor r13, rsi
    r13 = t152;

    // 0x1811d25fc: imul r13, rdx
    r13 = t153;

    // 0x1811d2603: xor r13, r9
    r13 = t154;

    // 0x1811d2618: sete cl
    rcx = t155;

    // 0x1811d2621: mov rsi, rcx
    rsi = v11735;

    // 0x1811d263a: mov rcx, rax
    rcx = v11768;

    // 0x1811d263d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10997;

    // 0x1811d2641: or rcx, rdi
    rcx = v11783;

    // 0x1811d2644: or rcx, rdx
    rcx = v11755;

    // 0x1811d2647: or r10, rsi
    r10 = v11742;

    // 0x1811d2651: or rcx, qword ptr [rbp - 0x58]
    rcx = v11048;

    // 0x1811d2655: or rcx, r10
    rcx = v11799;

    // 0x1811d2674: add rcx, rax
    rcx = v11848;

    // 0x1811d2677: mov rax, qword ptr [rbp - 0x80]
    rax = v9984;

    // 0x1811d267b: imul rcx, qword ptr [rax + 0x120]
    rcx = t156;

    // 0x1811d268a: mov rcx, qword ptr [rax]
    rcx = v9647;

    // 0x1811d2694: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1811d269f: mov rcx, qword ptr [rax + 0x78]
    rcx = v9131;

    // 0x1811d26a7: mov rcx, qword ptr [rax + 0x80]
    rcx = v9344;

    // 0x1811d26b5: mov rcx, qword ptr [rax + 0xa0]
    rcx = v9461;

    // 0x1811d26c3: mov rbx, qword ptr [rax + 0xb8]
    rbx = v2054;

    // 0x1811d26ca: mov rdx, qword ptr [rax + 0xf8]
    rdx = v9599;

    // 0x1811d26d8: mov rdx, qword ptr [rax + 0x178]
    rdx = v10177;

    // 0x1811d26e3: mov rax, qword ptr [rax + 0x198]
    rax = v10336;

    // 0x1811d2702: mov eax, ebx
    rax = t157;

    // 0x1811d2704: and eax, r12d
    rax = t158;

    // 0x1811d2707: lea ecx, [rbx + 0x10]
    rcx = t159;

    // 0x1811d270a: and ecx, r12d
    rcx = t160;

    // 0x1811d270d: mov rdx, rbx
    rdx = v11940;

    // 0x1811d2710: shr rdx, 0x1d
    rdx = t161;

    // 0x1811d2714: mov r11d, edx
    r11 = t162;

    // 0x1811d2717: and r11d, r12d
    r11 = t163;

    // 0x1811d271c: adc edx, 0
    rdx = t164;

    // 0x1811d271f: mov eax, edx
    rax = t164;

    // 0x1811d2721: shl rdx, 0x1d
    rdx = t165;

    // 0x1811d2725: or rcx, rdx
    rcx = t166;

    // 0x1811d2728: and eax, r12d
    rax = t167;

    // 0x1811d272b: shr rbx, 0x3a
    rbx = t168;

    // 0x1811d2732: adc bl, 0
    rbx = t169;

    // 0x1811d2735: movzx eax, bl
    rax = t170;

    // 0x1811d2738: shl rax, 0x3a
    rax = t171;

    // 0x1811d2746: and rcx, rdx
    rcx = t172;

    // 0x1811d2749: or rcx, rax
    rcx = t173;

    // 0x1811d2753: sub rax, rcx
    rax = t174;

    // 0x1811d2756: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10647;

    // 0x1811d2773: mov r13, qword ptr [rbp - 0x60]
    r13 = v11076;

    // 0x1811d277a: mov rdx, qword ptr [rbp - 8]
    rdx = v10664;

    // 0x1811d2796: add rax, rcx
    rax = v12193;

    // 0x1811d27b1: mov rbx, r14
    rbx = v12211;

    // 0x1811d27b4: xor rbx, rsi
    rbx = v12213;

    // 0x1811d27bb: mov rcx, rbx
    rcx = v12224;

    // 0x1811d27c2: mov r11, rbx
    r11 = v12224;

    // 0x1811d27c9: shr r11, cl
    r11 = v12239;

    // 0x1811d27d6: mov rdx, r14
    rdx = v12211;

    // 0x1811d27d9: xor rdx, rax
    rdx = v12253;

    // 0x1811d27e0: mov rcx, rdx
    rcx = v12264;

    // 0x1811d27e7: mov r10, rdx
    r10 = v12264;

    // 0x1811d27ee: shr r10, cl
    r10 = v12279;

    // 0x1811d2819: mov rdx, r14
    rdx = v12211;

    // 0x1811d281c: xor rdx, rax
    rdx = v12332;

    // 0x1811d2823: mov rcx, rdx
    rcx = v12343;

    // 0x1811d282a: mov r11, rdx
    r11 = v12343;

    // 0x1811d2855: mov r11, r14
    r11 = v12211;

    // 0x1811d2858: xor r11, rdx
    r11 = v12399;

    // 0x1811d285f: mov rcx, r11
    rcx = v12410;

    // 0x1811d2866: mov rbx, r11
    rbx = v12410;

    // 0x1811d2899: mov rdx, r14
    rdx = v12211;

    // 0x1811d289c: xor rdx, rax
    rdx = v12482;

    // 0x1811d28a3: mov rcx, rdx
    rcx = v12493;

    // 0x1811d28aa: mov r11, rdx
    r11 = v12493;

    // 0x1811d28dc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10615;

    // 0x1811d28e0: xor rdx, rax
    rdx = t175;

    // 0x1811d28e3: imul rdx, rax
    rdx = t176;

    // 0x1811d28e7: mov rcx, rdx
    rcx = v12570;

    // 0x1811d28ea: shr rcx, 0x3c
    rcx = t177;

    // 0x1811d28ee: mov r10, rdx
    r10 = v12570;

    // 0x1811d28f1: shr r10, 0x20
    r10 = t178;

    // 0x1811d28f5: shr r10, cl
    r10 = t179;

    // 0x1811d28ff: xor r10, rdx
    r10 = t180;

    // 0x1811d2902: imul r10, rax
    r10 = t181;

    // 0x1811d2906: xor r10, qword ptr [rbp - 0x28]
    r10 = t182;

    // 0x1811d2918: sub rcx, rsi
    rcx = v12639;

    // 0x1811d291f: add rcx, rsi
    rcx = v12635;

    // 0x1811d2922: sub r10, rcx
    r10 = v12628;

    // 0x1811d292f: add rsi, r10
    rsi = t183;

    // 0x1811d2932: mov r15, qword ptr [rbp - 0x58]
    r15 = v11048;

    // 0x1811d2946: mov r12, r13
    r12 = v12160;

    // 0x1811d2953: add rsi, rcx
    rsi = v12653;

    // 0x1811d2960: mov r10, qword ptr [rbp - 0x90]
    r10 = v11082;

    // 0x1811d2967: xor r10, rdx
    r10 = v12725;

    // 0x1811d296e: mov rcx, r10
    rcx = v12736;

    // 0x1811d2975: mov rax, r10
    rax = v12736;

    // 0x1811d2997: sub r8, rsi
    r8 = v12794;

    // 0x1811d299a: mov r13, qword ptr [rbp - 0x68]
    r13 = v11768;

    // 0x1811d29a2: mov r10, rax
    r10 = v12776;

    // 0x1811d29a5: sub r10, rsi
    r10 = v12810;

    // 0x1811d29a8: sub r10, r8
    r10 = v12812;

    // 0x1811d29b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v11440;

    // 0x1811d29bc: mov rbx, rax
    rbx = v12830;

    // 0x1811d29bf: xor rbx, rdx
    rbx = t184;

    // 0x1811d29c2: imul rbx, rdx
    rbx = t185;

    // 0x1811d29c6: mov rcx, rbx
    rcx = v12841;

    // 0x1811d29c9: shr rcx, 0x3c
    rcx = t186;

    // 0x1811d29cd: mov r11, rbx
    r11 = v12841;

    // 0x1811d29d0: shr r11, 0x20
    r11 = t187;

    // 0x1811d29d4: shr r11, cl
    r11 = t188;

    // 0x1811d29e4: xor r11, rbx
    r11 = t189;

    // 0x1811d29e7: imul r11, rdx
    r11 = t190;

    // 0x1811d29eb: xor r11, r9
    r11 = t191;

    // 0x1811d29ee: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11390;

    // 0x1811d29fa: add rdx, rsi
    rdx = v12717;

    // 0x1811d29fd: sub r11, rsi
    r11 = v12891;

    // 0x1811d2a00: sub r11, r8
    r11 = v12914;

    // 0x1811d2a03: sub r11, rcx
    r11 = v12922;

    // 0x1811d2a10: sub rcx, rdx
    rcx = v12938;

    // 0x1811d2a13: mov r9, qword ptr [rbp - 0x98]
    r9 = v11755;

    // 0x1811d2a1e: sub r11, rcx
    r11 = v12930;

    // 0x1811d2a2b: add rsi, r11
    rsi = t192;

    // 0x1811d2a2e: add rdx, qword ptr [rbp - 0x88]
    rdx = v11875;

    // 0x1811d2a35: add rdx, rcx
    rdx = v12972;

    // 0x1811d2a45: mov r11, qword ptr [rbp - 0x38]
    r11 = v11735;

    // 0x1811d2a4d: add rcx, rsi
    rcx = v12990;

    // 0x1811d2a5e: mov rsi, r12
    rsi = v12694;

    // 0x1811d2a64: mov r8, qword ptr [rbp - 0x10]
    r8 = v10615;

    // 0x1811d2a68: sub r8, rcx
    r8 = t193;

    // 0x1811d2a75: add rdx, r8
    rdx = t194;

    // 0x1811d2a85: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11824;

    // 0x1811d2a89: mov r8, qword ptr [rbp - 8]
    r8 = v12599;

    // 0x1811d2a8d: or rcx, r8
    rcx = v13066;

    // 0x1811d2a98: add rbx, rdx
    rbx = v13056;

    // 0x1811d2a9f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11901;

    // 0x1811d2aa3: sub rdx, r14
    rdx = v13109;

    // 0x1811d2aa6: mov rcx, r15
    rcx = v12679;

    // 0x1811d2aa9: or rcx, qword ptr [rbp - 0x50]
    rcx = v10997;

    // 0x1811d2aad: or rcx, r8
    rcx = v13066;

    // 0x1811d2ab4: mov r15, rdx
    r15 = v13111;

    // 0x1811d2ab7: sub rax, r14
    rax = v12830;

    // 0x1811d2abe: sub rax, rcx
    rax = v13141;

    // 0x1811d2ac1: sub r15, rcx
    r15 = v13139;

    // 0x1811d2ac8: add rdx, rax
    rdx = v13167;

    // 0x1811d2acb: sub r15, rax
    r15 = v13159;

    // 0x1811d2ace: mov r8, r11
    r8 = v12998;

    // 0x1811d2ad1: or r8, r9
    r8 = v12948;

    // 0x1811d2ad4: mov rcx, rdi
    rcx = v12898;

    // 0x1811d2ad7: or rcx, r8
    rcx = v13189;

    // 0x1811d2ae2: add r15, rdx
    r15 = v13171;

    // 0x1811d2af5: or r14, qword ptr [rbp - 0x18]
    r14 = v12704;

    // 0x1811d2af9: or r14, r9
    r14 = v13252;

    // 0x1811d2afc: or r14, qword ptr [rbp - 0xc0]
    r14 = v13259;

    // 0x1811d2b03: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11955;

    // 0x1811d2b07: mov rax, qword ptr [rbp - 0xb8]
    rax = v11914;

    // 0x1811d2b0e: sub rax, rsi
    rax = t195;

    // 0x1811d2b11: imul r14, rax
    r14 = v13277;

    // 0x1811d2b15: mov rax, qword ptr [rbp - 0x48]
    rax = v11968;

    // 0x1811d2b19: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11927;

    // 0x1811d2b20: sub rax, r9
    rax = t196;

    // 0x1811d2b27: mov r10, rax
    r10 = v13301;

    // 0x1811d2b34: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12145;

    // 0x1811d2b3b: mov rax, rbx
    rax = v13309;

    // 0x1811d2b41: mov r8, qword ptr [rbp - 0xc8]
    r8 = v11942;

    // 0x1811d2b4e: mov rdi, rax
    rdi = v13329;

    // 0x1811d2b51: mov r11, rdx
    r11 = v13330;

    // 0x1811d2b54: add r10, r9
    r10 = v13291;

    // 0x1811d2b5b: mov rcx, r8
    rcx = v13320;

    // 0x1811d2b5e: mov r10, r8
    r10 = v13320;

    // 0x1811d2b65: mov rax, rbx
    rax = v13309;

    // 0x1811d2b6b: mov r8, rax
    r8 = v13370;

    // 0x1811d2b6e: mov r9, rdx
    r9 = v13371;

    // 0x1811d2b71: add r14, rsi
    r14 = t197;

    // 0x1811d2b78: mov rax, rbx
    rax = v13387;

    // 0x1811d2b7e: mov rsi, rdx
    rsi = v13397;

    // 0x1811d2b81: mov rdx, rax
    rdx = v13396;

    // 0x1811d2b84: add rdx, r8
    rdx = v13375;

    // 0x1811d2b93: add rdx, rdi
    rdx = v13334;

    // 0x1811d2bd4: mov rcx, rdx
    rcx = v13435;

    // 0x1811d2c8f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9984;

    // 0x1811d2c93: mov r15, qword ptr [rbp - 0x20]
    r15 = v13004;

    // 0x1811d2c9a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13090;

    // 0x1811d2ca2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13220;

    // 0x1811d2cb1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13338;

    // 0x1811d2cbc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11860;

    // 0x1811d2cca: mov r14, rdx
    r14 = v13808;

    // 0x1811d2cfe: mov rax, qword ptr [rbp - 0x90]
    rax = v11082;

    // 0x1811d2d08: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13068;

    // 0x1811d2d10: add rax, r10
    rax = v13963;

    // 0x1811d2d28: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11955;

    // 0x1811d2d2c: sub rdx, rax
    rdx = t198;

    // 0x1811d2d39: add rcx, rdx
    rcx = t199;

    // 0x1811d2d4d: add rdx, rcx
    rdx = v14040;

    // 0x1811d2d76: mov r9, qword ptr [rbp - 0x70]
    r9 = v11390;

    // 0x1811d2d7e: add rcx, rax
    rcx = v14079;

    // 0x1811d2d92: mov rax, qword ptr [rbp - 8]
    rax = v12599;

    // 0x1811d2d9a: add rcx, qword ptr [rbp - 0xd8]
    rcx = v11888;

    // 0x1811d2db9: add rax, rdx
    rax = v14134;

    // 0x1811d2dc1: sub rdx, rax
    rdx = v14130;

    // 0x1811d2dce: add rsi, rdx
    rsi = v14156;

    // 0x1811d2dd6: sub rdx, rsi
    rdx = v14148;

    // 0x1811d2de3: add rdi, rdx
    rdi = v14178;

    // 0x1811d2deb: sub rdx, rdi
    rdx = v14170;

    // 0x1811d2df8: add r8, rdx
    r8 = v14200;

    // 0x1811d2dff: sub rdx, r8
    rdx = v14192;

    // 0x1811d2e0c: add r9, rdx
    r9 = v14222;

    // 0x1811d2e14: add rax, rcx
    rax = v14120;

    // 0x1811d2e17: add rax, rsi
    rax = v14236;

    // 0x1811d2e1a: add rax, rdi
    rax = v14244;

    // 0x1811d2e1d: add rax, r8
    rax = v14252;

    // 0x1811d2e20: add rax, r9
    rax = v14260;

    // 0x1811d2e33: mov r12, r14
    r12 = v13886;

    // 0x1811d2e3d: pop rbp
    rbp = v10588;

    // 0x1803e903b: mov rsp, r12
    rsp = v14294;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13823;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9660;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13836;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13379;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13860;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9554;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9579;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9599;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13873;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9965;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13986;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14048;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e904b: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001feebf = t221;
    *(uint8_t*)0x7fff001feebe = t222;
    *(uint8_t*)0x7fff001feebd = t223;
    *(uint8_t*)0x7fff001feebc = t224;
    *(uint8_t*)0x7fff001feebb = t225;
    *(uint8_t*)0x7fff001feeba = t226;
    *(uint8_t*)0x7fff001feeb9 = t227;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t228;
    *(uint8_t*)0x7fff001feec6 = t229;
    *(uint8_t*)0x7fff001feec5 = t230;
    *(uint8_t*)0x7fff001feec4 = t231;
    *(uint8_t*)0x7fff001feec3 = t232;
    *(uint8_t*)0x7fff001feec2 = t233;
    *(uint8_t*)0x7fff001feec1 = t234;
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
    *(uint8_t*)0x7fff001feee7 = t235;
    *(uint8_t*)0x7fff001feee6 = t236;
    *(uint8_t*)0x7fff001feee5 = t237;
    *(uint8_t*)0x7fff001feee4 = t238;
    *(uint8_t*)0x7fff001feee3 = t239;
    *(uint8_t*)0x7fff001feee2 = t240;
    *(uint8_t*)0x7fff001feee1 = t241;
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
    *(uint8_t*)0x7fff001feeff = t242;
    *(uint8_t*)0x7fff001feefe = t243;
    *(uint8_t*)0x7fff001feefd = t244;
    *(uint8_t*)0x7fff001feefc = t245;
    *(uint8_t*)0x7fff001feefb = t246;
    *(uint8_t*)0x7fff001feefa = t247;
    *(uint8_t*)0x7fff001feef9 = t248;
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
    *(uint8_t*)0x7fff001fef0f = t249;
    *(uint8_t*)0x7fff001fef0e = t250;
    *(uint8_t*)0x7fff001fef0d = t251;
    *(uint8_t*)0x7fff001fef0c = t252;
    *(uint8_t*)0x7fff001fef0b = t253;
    *(uint8_t*)0x7fff001fef0a = t254;
    *(uint8_t*)0x7fff001fef09 = t255;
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
    *(uint8_t*)0x7fff001fef37 = t256;
    *(uint8_t*)0x7fff001fef36 = t257;
    *(uint8_t*)0x7fff001fef35 = t258;
    *(uint8_t*)0x7fff001fef34 = t259;
    *(uint8_t*)0x7fff001fef33 = t260;
    *(uint8_t*)0x7fff001fef32 = t261;
    *(uint8_t*)0x7fff001fef31 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef7f = t270;
    *(uint8_t*)0x7fff001fef7e = t271;
    *(uint8_t*)0x7fff001fef7d = t272;
    *(uint8_t*)0x7fff001fef7c = t273;
    *(uint8_t*)0x7fff001fef7b = t274;
    *(uint8_t*)0x7fff001fef7a = t275;
    *(uint8_t*)0x7fff001fef79 = t276;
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
    *(uint8_t*)0x7fff001fefbf = t277;
    *(uint8_t*)0x7fff001fefbe = t278;
    *(uint8_t*)0x7fff001fefbd = t279;
    *(uint8_t*)0x7fff001fefbc = t280;
    *(uint8_t*)0x7fff001fefbb = t281;
    *(uint8_t*)0x7fff001fefba = t282;
    *(uint8_t*)0x7fff001fefb9 = t283;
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

    // 0x18040b85e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181333952: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181333963: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18088b1fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18088b215: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2794;

    // 0x18088b224: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x18088b235: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1d41702bd55a215;

    // 0x18088b248: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1d41702bd55a216;

    // 0x18088b252: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2851;

    // 0x18088b26a: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2875;

    // 0x18088b274: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x18088b30b: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v2925;

    // 0x18088b334: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3042;

    // 0x18088b389: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088b3ba: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3232;

    // 0x18088b3cc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x4f;
    *(uint8_t*)0x7fff001fed0e = 0x8f;
    *(uint8_t*)0x7fff001fed0d = 0xe2;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0x3e;
    *(uint8_t*)0x7fff001fed0a = 0x2e;
    *(uint8_t*)0x7fff001fed09 = 0x75;
    *(uint64_t*)0x7fff001fed08 = v3296;

    // 0x18088b3d8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t284;
    *(uint8_t*)0x7fff001fed56 = t285;
    *(uint8_t*)0x7fff001fed55 = t286;
    *(uint8_t*)0x7fff001fed54 = t287;
    *(uint8_t*)0x7fff001fed53 = t288;
    *(uint8_t*)0x7fff001fed52 = t289;
    *(uint8_t*)0x7fff001fed51 = t290;
    *(uint64_t*)0x7fff001fed50 = v3309;

    // 0x18088b3e4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3322;

    // 0x18088b3f0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t291;
    *(uint8_t*)0x7fff001fecc6 = t292;
    *(uint8_t*)0x7fff001fecc5 = t293;
    *(uint8_t*)0x7fff001fecc4 = t294;
    *(uint8_t*)0x7fff001fecc3 = t295;
    *(uint8_t*)0x7fff001fecc2 = t296;
    *(uint8_t*)0x7fff001fecc1 = t297;
    *(uint64_t*)0x7fff001fecc0 = v3335;

    // 0x18088b3ff: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t298;
    *(uint8_t*)0x7fff001fecbe = t299;
    *(uint8_t*)0x7fff001fecbd = t300;
    *(uint8_t*)0x7fff001fecbc = t301;
    *(uint8_t*)0x7fff001fecbb = t302;
    *(uint8_t*)0x7fff001fecba = t303;
    *(uint8_t*)0x7fff001fecb9 = t304;
    *(uint64_t*)0x7fff001fecb8 = v3348;

    // 0x18088b40e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t305;
    *(uint8_t*)0x7fff001fed1e = t306;
    *(uint8_t*)0x7fff001fed1d = t307;
    *(uint8_t*)0x7fff001fed1c = t308;
    *(uint8_t*)0x7fff001fed1b = t309;
    *(uint8_t*)0x7fff001fed1a = t310;
    *(uint8_t*)0x7fff001fed19 = t311;
    *(uint64_t*)0x7fff001fed18 = v3361;

    // 0x18088b41d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t312;
    *(uint8_t*)0x7fff001fecb6 = t313;
    *(uint8_t*)0x7fff001fecb5 = t314;
    *(uint8_t*)0x7fff001fecb4 = t315;
    *(uint8_t*)0x7fff001fecb3 = t316;
    *(uint8_t*)0x7fff001fecb2 = t317;
    *(uint8_t*)0x7fff001fecb1 = t318;
    *(uint64_t*)0x7fff001fecb0 = v3374;

    // 0x18088b42c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t319;
    *(uint8_t*)0x7fff001fed16 = t320;
    *(uint8_t*)0x7fff001fed15 = t321;
    *(uint8_t*)0x7fff001fed14 = t322;
    *(uint8_t*)0x7fff001fed13 = t323;
    *(uint8_t*)0x7fff001fed12 = t324;
    *(uint8_t*)0x7fff001fed11 = t325;
    *(uint64_t*)0x7fff001fed10 = v3387;

    // 0x18088b43b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3400;

    // 0x18088b44a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t326;
    *(uint8_t*)0x7fff001feca6 = t327;
    *(uint8_t*)0x7fff001feca5 = t328;
    *(uint8_t*)0x7fff001feca4 = t329;
    *(uint8_t*)0x7fff001feca3 = t330;
    *(uint8_t*)0x7fff001feca2 = t331;
    *(uint8_t*)0x7fff001feca1 = t332;
    *(uint64_t*)0x7fff001feca0 = v3413;

    // 0x18088b459: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t333;
    *(uint8_t*)0x7fff001fec9e = t334;
    *(uint8_t*)0x7fff001fec9d = t335;
    *(uint8_t*)0x7fff001fec9c = t336;
    *(uint8_t*)0x7fff001fec9b = t337;
    *(uint8_t*)0x7fff001fec9a = t338;
    *(uint8_t*)0x7fff001fec99 = t339;
    *(uint64_t*)0x7fff001fec98 = v3426;

    // 0x18088b468: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t340;
    *(uint8_t*)0x7fff001fed26 = t341;
    *(uint8_t*)0x7fff001fed25 = t342;
    *(uint8_t*)0x7fff001fed24 = t343;
    *(uint8_t*)0x7fff001fed23 = t344;
    *(uint8_t*)0x7fff001fed22 = t345;
    *(uint8_t*)0x7fff001fed21 = t346;
    *(uint64_t*)0x7fff001fed20 = v3439;

    // 0x18088b501: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3452;

    // 0x18088b537: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3583;

    // 0x18088b596: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088b5a6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3787;

    // 0x18088b618: mov qword ptr [rsi + r8], rdi
    *(uint8_t*)0x7fff001fec87 = t347;
    *(uint8_t*)0x7fff001fec86 = t348;
    *(uint8_t*)0x7fff001fec85 = t349;
    *(uint8_t*)0x7fff001fec84 = t350;
    *(uint8_t*)0x7fff001fec83 = t351;
    *(uint8_t*)0x7fff001fec82 = t352;
    *(uint8_t*)0x7fff001fec81 = t353;
    *(uint64_t*)0x7fff001fec80 = v3911;

    // 0x18088b6ac: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fec87 = t354;
    *(uint8_t*)0x7fff001fec86 = t355;
    *(uint8_t*)0x7fff001fec85 = t356;
    *(uint8_t*)0x7fff001fec84 = t357;
    *(uint8_t*)0x7fff001fec83 = t358;
    *(uint8_t*)0x7fff001fec82 = t359;
    *(uint8_t*)0x7fff001fec81 = t360;
    *(uint64_t*)0x7fff001fec80 = v4063;

    // 0x18088b6fd: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint8_t*)0x7fff001fed00 = 0xf6;
    *(uint16_t*)0x7fff001fed00 = 0xfcf6;

    // 0x18088b84d: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4523;

    // 0x18088b863: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4543;

    // 0x18088b86a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4565;

    // 0x18088b873: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4585;

    // 0x18088b88d: cmp r8d, 8
    *(bytes<0>*)<sym> = 0xff030a;

    // 0x18088b898: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0xff030a;

    // 0x18088b8b1: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x18088b8c5: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x18088b916: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4848;

    // 0x18088b948: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0xfc;
    *(uint8_t*)0x7fff001fed2c = 0xf6;
    *(uint32_t*)0x7fff001fed2c = 0xfcf6;

    // 0x18088b959: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4895;

    // 0x18088b966: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4941;

    // 0x18088b976: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18088b991: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088b9b3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5084;

    // 0x18088b9cc: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0xfc;
    *(uint64_t*)0x7fff001fecc8 = v4777;

    // 0x18088b9dd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5111;

    // 0x18088b9f0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5172;

    // 0x18088b9fb: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5192;

    // 0x18088ba1f: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5247;

    // 0x18088ba26: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18088ba30: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5285;

    // 0x18088ba3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5319;

    // 0x18088ba47: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x18088ba57: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5312;

    // 0x18088ba63: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18088ba6b: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5401;

    // 0x18088ba80: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v5432;

    // 0x18088ba94: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5304;

    // 0x18088ba9f: mov dword ptr [rbp - 0xfc], edi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x19;
    *(uint8_t*)0x7fff001fed34 = 0xec;
    *(uint32_t*)0x7fff001fed34 = 0x19ec;

    // 0x18088bab7: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1e000;

    // 0x18088bac9: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xffcf6000;

    // 0x18088bacf: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5572;

    // 0x18088bad7: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0x42;
    *(uint64_t*)0x7fff001fecf0 = v5585;

    // 0x18088bb0d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x4;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v5672;

    // 0x18088bb1d: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint32_t*)0x7fff001fed38 = 0xffffff;

    // 0x18088bb2c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0xffe;

    // 0x18088bb43: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5739;

    // 0x18088bb4b: mov dword ptr [rbp - 0xec], r10d
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x18088bb57: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18088bb67: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5790;

    // 0x18088bb72: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0xe;
    *(uint32_t*)0x7fff001fed4c = 0xe;

    // 0x18088bb94: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xf000;

    // 0x18088bb9a: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x18088bbb8: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffcf6000;

    // 0x18088bbbd: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18088bbf7: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffff030b;

    // 0x18088bc4a: cmp r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bc55: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bc65: cmp edx, r14d
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x18088bc6b: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bca8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6251;

    // 0x18088bcba: cmp esi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x1e000;

    // 0x18088bcd3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v6304;

    // 0x18088bce3: cmp r12d, 2
    *(bytes<0>*)<sym> = 0x1f9ec;

    // 0x18088bcef: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6370;

    // 0x18088bcf6: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bd12: cmp dword ptr [rbp - 0x100], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bd1b: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088bd1f: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x18088bd47: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6503;

    // 0x18088be4d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6843;

    // 0x18088bf56: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7133;

    // 0x18088bf5d: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7148;

    // 0x18088bf73: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7183;

    // 0x18088bfb7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7263;

    // 0x18088bfc5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7285;

    // 0x18088c01b: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v7382;

    // 0x18088c02f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7404;

    // 0x18088c091: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7515;

    // 0x18088c09f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7535;

    // 0x18088c122: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v7697;

    // 0x18088c13d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf47b6ad2303bb03;

    // 0x18088c182: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x841d9315d2f5841;

    // 0x18088c1c2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6dbc9213f6f588ee;

    // 0x18088c211: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7974;

    // 0x18088c258: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8084;

    // 0x18088c283: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v7903;

    // 0x18088c294: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18088c29b: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffff0201;

    // 0x18088c2ba: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088c2d1: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088c30c: cmp dword ptr [rbp - 0x104], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18088c318: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffff0201;

    // 0x18088c338: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088c34e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088c380: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8616;

    // 0x18088c395: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8645;

    // 0x18088c3a9: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8672;

    // 0x18088c3b7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t361;
    *(uint8_t*)0x7fff001fed56 = t362;
    *(uint8_t*)0x7fff001fed55 = t363;
    *(uint8_t*)0x7fff001fed54 = t364;
    *(uint8_t*)0x7fff001fed53 = t365;
    *(uint8_t*)0x7fff001fed52 = t366;
    *(uint8_t*)0x7fff001fed51 = t367;
    *(uint64_t*)0x7fff001fed50 = v8694;

    // 0x18088c3c5: mov edx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x18088c3cd: and edx, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x18088c3d5: mov ecx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x18088c3d7: and ecx, eax
    *(bytes<0>*)<sym> = t370;

    // 0x18088c3d9: add ecx, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x18088c3db: add eax, edi
    *(bytes<0>*)<sym> = t372;

    // 0x18088c3dd: and eax, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x18088c3e0: neg ecx
    *(bytes<0>*)<sym> = t374;

    // 0x18088c3e2: lea esi, [rdi + rcx]
    *(bytes<0>*)<sym> = t375;

    // 0x18088c3e5: add esi, 0x50cc34
    *(bytes<0>*)<sym> = t376;

    // 0x18088c3eb: and esi, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x18088c3f5: mov r14d, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x18088c3f8: and r14d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x18088c405: and r13d, 0x26371c
    *(bytes<0>*)<sym> = t380;

    // 0x18088c40f: cmp esi, eax
    *(bytes<0>*)<sym> = t381;

    // 0x18088c415: cmp eax, edx
    *(bytes<0>*)<sym> = t382;

    // 0x18088c417: adc ebx, 0xff931b8e
    *(bytes<0>*)<sym> = t383;

    // 0x18088c41f: sub eax, r13d
    *(bytes<0>*)<sym> = t384;

    // 0x18088c422: sub eax, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x18088c433: and edi, edx
    *(bytes<0>*)<sym> = t386;

    // 0x18088c440: and ecx, 0x94b
    *(bytes<0>*)<sym> = t387;

    // 0x18088c446: and ebx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x18088c44a: cmp edi, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x18088c451: or r13d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x18088c458: and edi, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x18088c45b: or edi, edx
    *(bytes<0>*)<sym> = t392;

    // 0x18088c45d: add edi, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x18088c45f: cmp ebx, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x18088c466: sub eax, edi
    *(bytes<0>*)<sym> = t395;

    // 0x18088c468: add eax, 0xffff84a5
    *(bytes<0>*)<sym> = t396;

    // 0x18088c4d6: cmp r10d, 0x29
    *(bytes<0>*)<sym> = 0x1f9ec;

    // 0x18088c4f2: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18088c61e: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v9117;

    // 0x18088c67f: mov qword ptr [rdi], rsi
    *(uint64_t*)0x7fff001fee40 = v9647;

    // 0x18088c689: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t397;
    *(uint8_t*)0x7fff001fee7e = t398;
    *(uint8_t*)0x7fff001fee7d = t399;
    *(uint8_t*)0x7fff001fee7c = t400;
    *(uint8_t*)0x7fff001fee7b = t401;
    *(uint8_t*)0x7fff001fee7a = t402;
    *(uint8_t*)0x7fff001fee79 = t403;
    *(uint64_t*)0x7fff001fee78 = v9660;

    // 0x18088c68d: mov qword ptr [rdi + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t404;
    *(uint8_t*)0x7fff001feebe = t405;
    *(uint8_t*)0x7fff001feebd = t406;
    *(uint8_t*)0x7fff001feebc = t407;
    *(uint8_t*)0x7fff001feebb = t408;
    *(uint8_t*)0x7fff001feeba = t409;
    *(uint8_t*)0x7fff001feeb9 = t410;
    *(uint64_t*)0x7fff001feeb8 = v9131;

    // 0x18088c691: mov qword ptr [rdi + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t411;
    *(uint8_t*)0x7fff001feec6 = t412;
    *(uint8_t*)0x7fff001feec5 = t413;
    *(uint8_t*)0x7fff001feec4 = t414;
    *(uint8_t*)0x7fff001feec3 = t415;
    *(uint8_t*)0x7fff001feec2 = t416;
    *(uint8_t*)0x7fff001feec1 = t417;
    *(uint64_t*)0x7fff001feec0 = v9344;

    // 0x18088c698: mov qword ptr [rdi + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t418;
    *(uint8_t*)0x7fff001feee6 = t419;
    *(uint8_t*)0x7fff001feee5 = t420;
    *(uint8_t*)0x7fff001feee4 = t421;
    *(uint8_t*)0x7fff001feee3 = t422;
    *(uint8_t*)0x7fff001feee2 = t423;
    *(uint8_t*)0x7fff001feee1 = t424;
    *(uint64_t*)0x7fff001feee0 = v9461;

    // 0x18088c69f: mov qword ptr [rdi + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t425;
    *(uint8_t*)0x7fff001fef0e = t426;
    *(uint8_t*)0x7fff001fef0d = t427;
    *(uint8_t*)0x7fff001fef0c = t428;
    *(uint8_t*)0x7fff001fef0b = t429;
    *(uint8_t*)0x7fff001fef0a = t430;
    *(uint8_t*)0x7fff001fef09 = t431;
    *(uint64_t*)0x7fff001fef08 = v9554;

    // 0x18088c6a6: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t432;
    *(uint8_t*)0x7fff001fef36 = t433;
    *(uint8_t*)0x7fff001fef35 = t434;
    *(uint8_t*)0x7fff001fef34 = t435;
    *(uint8_t*)0x7fff001fef33 = t436;
    *(uint8_t*)0x7fff001fef32 = t437;
    *(uint8_t*)0x7fff001fef31 = t438;
    *(uint64_t*)0x7fff001fef30 = v9579;

    // 0x18088c6ad: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9599;

    // 0x18088c6c1: or qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8616;

    // 0x18088c774: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
    *(uint64_t*)0x7fff001fef60 = v9930;

    // 0x18088c79a: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t446;
    *(uint8_t*)0x7fff001fef7e = t447;
    *(uint8_t*)0x7fff001fef7d = t448;
    *(uint8_t*)0x7fff001fef7c = t449;
    *(uint8_t*)0x7fff001fef7b = t450;
    *(uint8_t*)0x7fff001fef7a = t451;
    *(uint8_t*)0x7fff001fef79 = t452;
    *(uint64_t*)0x7fff001fef78 = v9965;

    // 0x18088c7fa: mov qword ptr [r12 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v10088;

    // 0x18088c84f: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t453;
    *(uint8_t*)0x7fff001fefbe = t454;
    *(uint8_t*)0x7fff001fefbd = t455;
    *(uint8_t*)0x7fff001fefbc = t456;
    *(uint8_t*)0x7fff001fefbb = t457;
    *(uint8_t*)0x7fff001fefba = t458;
    *(uint8_t*)0x7fff001fefb9 = t459;
    *(uint64_t*)0x7fff001fefb8 = v10177;

    // 0x18088c8d9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10336;

    // 0x18088c919: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x98;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0x54;
    *(uint8_t*)0x7fff001fefe4 = 0xb1;
    *(uint8_t*)0x7fff001fefe3 = 0xb7;
    *(uint8_t*)0x7fff001fefe2 = 0xf6;
    *(uint8_t*)0x7fff001fefe1 = 0x4b;
    *(uint64_t*)0x7fff001fefe0 = v10401;

    // 0x1811d2252: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v10588;

    // 0x1811d2283: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfff0458610a1da7e;

    // 0x1811d2295: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10649;

    // 0x1811d22a3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10664;

    // 0x1811d232c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v10615;

    // 0x1811d235f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t474;
    *(uint8_t*)0x7fff001fee0e = t475;
    *(uint8_t*)0x7fff001fee0d = t476;
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint8_t*)0x7fff001fee0b = t478;
    *(uint8_t*)0x7fff001fee0a = t479;
    *(uint8_t*)0x7fff001fee09 = t480;
    *(uint64_t*)0x7fff001fee08 = v10810;

    // 0x1811d239d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10647;

    // 0x1811d23a4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10997;

    // 0x1811d23d2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11048;

    // 0x1811d23e0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf6b231ed734fa410;

    // 0x1811d242f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v9984;

    // 0x1811d2465: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11082;

    // 0x1811d24e6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48a9056ec6f4741d;

    // 0x1811d24fa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11390;

    // 0x1811d250b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd68ef62ddadc9140;

    // 0x1811d2511: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x98;
    *(uint8_t*)0x7fff001fedd6 = 0x10;
    *(uint8_t*)0x7fff001fedd5 = 0x54;
    *(uint8_t*)0x7fff001fedd4 = 0xb1;
    *(uint8_t*)0x7fff001fedd3 = 0xb7;
    *(uint8_t*)0x7fff001fedd2 = 0xf6;
    *(uint8_t*)0x7fff001fedd1 = 0x4b;
    *(uint64_t*)0x7fff001fedd0 = v11076;

    // 0x1811d2592: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t481;
    *(uint8_t*)0x7fff001fed96 = t482;
    *(uint8_t*)0x7fff001fed95 = t483;
    *(uint8_t*)0x7fff001fed94 = t484;
    *(uint8_t*)0x7fff001fed93 = t485;
    *(uint8_t*)0x7fff001fed92 = t486;
    *(uint8_t*)0x7fff001fed91 = t487;
    *(uint64_t*)0x7fff001fed90 = v11440;

    // 0x1811d2610: cmp r13, rax
    *(bytes<0>*)<sym> = t488;

    // 0x1811d2624: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11735;

    // 0x1811d262c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11755;

    // 0x1811d2636: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11768;

    // 0x1811d264a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11799;

    // 0x1811d2658: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11824;

    // 0x1811d2683: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t489;
    *(uint8_t*)0x7fff001fed66 = t490;
    *(uint8_t*)0x7fff001fed65 = t491;
    *(uint8_t*)0x7fff001fed64 = t492;
    *(uint8_t*)0x7fff001fed63 = t493;
    *(uint8_t*)0x7fff001fed62 = t494;
    *(uint8_t*)0x7fff001fed61 = t495;
    *(uint64_t*)0x7fff001fed60 = v11860;

    // 0x1811d268d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x78;
    *(uint8_t*)0x7fff001fedae = 0x41;
    *(uint8_t*)0x7fff001fedad = 0x20;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0xc1;
    *(uint8_t*)0x7fff001fedaa = 0xbd;
    *(uint8_t*)0x7fff001feda9 = 0x3;
    *(uint64_t*)0x7fff001feda8 = v11875;

    // 0x1811d2698: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v11888;

    // 0x1811d26a3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v11901;

    // 0x1811d26ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t503;
    *(uint8_t*)0x7fff001fed7e = t504;
    *(uint8_t*)0x7fff001fed7d = t505;
    *(uint8_t*)0x7fff001fed7c = t506;
    *(uint8_t*)0x7fff001fed7b = t507;
    *(uint8_t*)0x7fff001fed7a = t508;
    *(uint8_t*)0x7fff001fed79 = t509;
    *(uint64_t*)0x7fff001fed78 = v11914;

    // 0x1811d26bc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t510;
    *(uint8_t*)0x7fff001fed86 = t511;
    *(uint8_t*)0x7fff001fed85 = t512;
    *(uint8_t*)0x7fff001fed84 = t513;
    *(uint8_t*)0x7fff001fed83 = t514;
    *(uint8_t*)0x7fff001fed82 = t515;
    *(uint8_t*)0x7fff001fed81 = t516;
    *(uint64_t*)0x7fff001fed80 = v11927;

    // 0x1811d26d1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v11942;

    // 0x1811d26df: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t517;
    *(uint8_t*)0x7fff001fedbe = t518;
    *(uint8_t*)0x7fff001fedbd = t519;
    *(uint8_t*)0x7fff001fedbc = t520;
    *(uint8_t*)0x7fff001fedbb = t521;
    *(uint8_t*)0x7fff001fedba = t522;
    *(uint8_t*)0x7fff001fedb9 = t523;
    *(uint64_t*)0x7fff001fedb8 = v11955;

    // 0x1811d26ea: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11968;

    // 0x1811d26f8: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff06f = t510;
    *(uint8_t*)0x7fff001ff06e = t511;
    *(uint8_t*)0x7fff001ff06d = t512;
    *(uint8_t*)0x7fff001ff06c = t513;
    *(uint8_t*)0x7fff001ff06b = t514;
    *(uint8_t*)0x7fff001ff06a = t515;
    *(uint8_t*)0x7fff001ff069 = t516;
    *(uint64_t*)0x7fff001ff068 = v11927;

    // 0x1811d2702: mov eax, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1811d2704: and eax, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x1811d2707: lea ecx, [rbx + 0x10]
    *(bytes<0>*)<sym> = t526;

    // 0x1811d270a: and ecx, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x1811d2714: mov r11d, edx
    *(bytes<0>*)<sym> = t528;

    // 0x1811d2717: and r11d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x1811d271a: cmp ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1811d271c: adc edx, 0
    *(bytes<0>*)<sym> = t531;

    // 0x1811d2728: and eax, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x1811d272f: cmp eax, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x1811d2735: movzx eax, bl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1811d2762: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12145;

    // 0x1811d28cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdf7d7a6165f62b8f;

    // 0x1811d28fb: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12599;

    // 0x1811d2949: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf6b231ed734fa40f;

    // 0x1811d294f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12704;

    // 0x1811d2989: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x9;
    *(uint8_t*)0x7fff001fee0e = 0x7d;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0xa;
    *(uint8_t*)0x7fff001fee0b = 0xa6;
    *(uint8_t*)0x7fff001fee0a = 0xbc;
    *(uint8_t*)0x7fff001fee09 = 0xfd;
    *(uint64_t*)0x7fff001fee08 = v12776;

    // 0x1811d2a50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xba;
    *(uint8_t*)0x7fff001fee16 = 0xf2;
    *(uint8_t*)0x7fff001fee15 = 0xf4;
    *(uint8_t*)0x7fff001fee14 = 0xd7;
    *(uint8_t*)0x7fff001fee13 = 0xd4;
    *(uint8_t*)0x7fff001fee12 = 0x45;
    *(uint8_t*)0x7fff001fee11 = 0xc9;
    *(uint64_t*)0x7fff001fee10 = v13004;

    // 0x1811d2a90: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13068;

    // 0x1811d2a9b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x20;
    *(uint8_t*)0x7fff001fee26 = 0x51;
    *(uint8_t*)0x7fff001fee25 = 0xa7;
    *(uint8_t*)0x7fff001fee24 = 0xdd;
    *(uint8_t*)0x7fff001fee23 = 0x9f;
    *(uint8_t*)0x7fff001fee22 = 0x80;
    *(uint8_t*)0x7fff001fee21 = 0xd4;
    *(uint64_t*)0x7fff001fee20 = v13090;

    // 0x1811d2ada: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13189;

    // 0x1811d2ae5: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13220;

    // 0x1811d2b57: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v13338;

    // 0x1811d2bdd: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2be9: cmp ebx, 0x1f80d4b9
    *(bytes<0>*)<sym> = 0xf07842bf;

    // 0x1811d2c1f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffff7e8e;

    // 0x1811d2c52: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2c58: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d2c6a: cmp r12d, 0x1a3c10b2
    *(bytes<0>*)<sym> = 0xe5c3ef4f;

    // 0x1811d2c77: cmp ebx, 0x28d3eec
    *(bytes<0>*)<sym> = 0x5c3ef4f;

    // 0x1811d2c8c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xfefda367;

    // 0x1811d2c97: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = 0xba;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0x45;
    *(uint8_t*)0x7fff001fee41 = 0xc9;
    *(uint64_t*)0x7fff001fee40 = v13810;

    // 0x1811d2c9e: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x20;
    *(uint8_t*)0x7fff001fee4e = 0x51;
    *(uint8_t*)0x7fff001fee4d = 0xa7;
    *(uint8_t*)0x7fff001fee4c = 0xdd;
    *(uint8_t*)0x7fff001fee4b = 0x9f;
    *(uint8_t*)0x7fff001fee4a = 0x80;
    *(uint8_t*)0x7fff001fee49 = 0xd4;
    *(uint64_t*)0x7fff001fee48 = v13823;

    // 0x1811d2ca6: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13836;

    // 0x1811d2caa: mov qword ptr [rdx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t543;
    *(uint8_t*)0x7fff001feec6 = t544;
    *(uint8_t*)0x7fff001feec5 = t545;
    *(uint8_t*)0x7fff001feec4 = t546;
    *(uint8_t*)0x7fff001feec3 = t547;
    *(uint8_t*)0x7fff001feec2 = t548;
    *(uint8_t*)0x7fff001feec1 = t549;
    *(uint64_t*)0x7fff001feec0 = v13379;

    // 0x1811d2cb5: mov qword ptr [rdx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t550;
    *(uint8_t*)0x7fff001feee6 = t551;
    *(uint8_t*)0x7fff001feee5 = t552;
    *(uint8_t*)0x7fff001feee4 = t553;
    *(uint8_t*)0x7fff001feee3 = t554;
    *(uint8_t*)0x7fff001feee2 = t555;
    *(uint8_t*)0x7fff001feee1 = t556;
    *(uint64_t*)0x7fff001feee0 = v13860;

    // 0x1811d2cc3: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v13873;

    // 0x1811d2d13: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x44;
    *(uint8_t*)0x7fff001fefb6 = 0xe9;
    *(uint8_t*)0x7fff001fefb5 = 0xda;
    *(uint8_t*)0x7fff001fefb4 = 0x34;
    *(uint8_t*)0x7fff001fefb3 = 0x4f;
    *(uint8_t*)0x7fff001fefb2 = 0xf8;
    *(uint8_t*)0x7fff001fefb1 = 0x96;
    *(uint64_t*)0x7fff001fefb0 = v13986;

    // 0x1811d2d50: mov qword ptr [r14 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = 0x64;
    *(uint8_t*)0x7fff001fefbe = 0xb8;
    *(uint8_t*)0x7fff001fefbd = 0x7d;
    *(uint8_t*)0x7fff001fefbc = 0xe9;
    *(uint8_t*)0x7fff001fefbb = 0xd0;
    *(uint8_t*)0x7fff001fefba = 0x78;
    *(uint8_t*)0x7fff001fefb9 = 0x42;
    *(uint64_t*)0x7fff001fefb8 = v14048;

    // 0x1811d2d81: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x79;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0x12;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0x3;
    *(uint8_t*)0x7fff001fefd9 = 0x24;
    *(uint64_t*)0x7fff001fefd8 = v14093;

    // 0x1803e903e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803e9043;

    // 0x1803e904b: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803e904d;

    // 0x44e9da344ff8a398: add byte ptr [rax], al
    *(uint8_t*)0x44e9da344ff89606 = 0xbc;
```
