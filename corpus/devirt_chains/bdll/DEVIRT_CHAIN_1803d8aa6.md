# Devirtualized pseudocode — chain bdll_1803d8aa6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8aa6` |
| seed | `0x64d1b5a2f90262c4` |
| insns_emulated | `4000` |
| expected_insns | `2147` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd074` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5549 |
| stmts after lifting | 4174 |
| constant-only writes before fold | 2615 |
| constant-only writes after fold  | 2615 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1955 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd076
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2978)
    t2 = -(v3573)
    t3 = (v4637 - v4600)
    t4 = (v4628 + v4639)
    t5 = (v4647 - v4622)
    t6 = (v4663 + v4655)
    t7 = (v4675 + v4639)
    t8 = (v4682 - v4622)
    t9 = (v4712 + v4704)
   t10 = (v4836 + v4635)
   t11 = (v4843 - v4810)
   t12 = (v4862 - v4830)
   t13 = (v4878 + v4870)
   t14 = (v5026 - v4612)
   t15 = (v5019 + v5028)
   t16 = (v5044 + v5036)
   t17 = (v5097 + v5028)
   t18 = (v5112 + v5104)
   t19 = (v5154 + v5028)
   t20 = (v5169 + v5161)
   t21 = (v5211 + v5028)
   t22 = (v5226 + v5218)
   t23 = (v7413 - v7411)
   t24 = (v7423 + v7415)
   t25 = (v7478 - v7480)
   t26 = (v7523 - v7480)
   t27 = (v7480 + v7515)
   t28 = (v7530 - v7515)
   t29 = (v7554 + v7546)
   t30 = (v7595 - v7587)
   t31 = (v7587 + v2945)
   t32 = (v7621 + v7613)
   t33 = (v7656 - v7663)
   t34 = (v7673 + v7665)
   t35 = (0x28 + v8333)
   t36 = (v8337 >> 0x27)
   t37 = (v8359 & v8335)
   t38 = zext<?>(v8376)
   t39 = (v8377 << 0x27)
   t40 = (v8385 | v8361)
   t41 = (v8436 - v8392)
   t42 = (v8339 - v8434)
   t43 = (v8490 + v8480)
   t44 = (v8505 + v8497)
   t45 = (v8515 + v8472)
   t46 = (v8790 - v8536)
   t47 = (v8806 + v8536)
   t48 = (v8810 + v8323)
   t49 = (v8888 + 0xffffffffffffff80)
   t50 = -(v8810)
   t51 = (v8923 + v8480)
   t52 = (v8938 + v8930)
   t53 = (v8948 + v8434)
   t54 = (v9065 - v9081)
   t55 = (v9081 + v9099)
   t56 = (v9099 + v8948)
   t57 = -(v9111)
   t58 = (v9206 + v8480)
   t59 = (v9221 + v9213)
   t60 = (v9237 + v8480)
   t61 = (v9244 - v9231)
   t62 = (v9260 + v9252)
   t63 = (v9270 + v9231)
   t64 = (v9274 + v8323)
   t65 = (v9333 + 0xffffffffffffff80)
   t66 = -(v9274)
   t67 = (v9368 + v8480)
   t68 = (v9383 + v9375)
   t69 = (v9401 + v8480)
   t70 = (v9408 - v9393)
   t71 = (v9424 + v9416)
   t72 = (v9436 + v9393)
   t73 = (v9457 - v9450)
   t74 = (v9467 + v9459)
   t75 = (v9479 + v9487)
   t76 = (v9440 + v8323)
   t77 = (v9501 + 0xffffffffffffff80)
   t78 = -(v9440)
   t79 = (v8434 - v9534)
   t80 = (v8472 + v9536)
   t81 = (v9565 + v9534)
   t82 = (v9567 + v8452)
   t83 = (v9615 + v8480)
   t84 = (v9630 + v9622)
   t85 = (v9646 + v8480)
   t86 = (v9653 - v9640)
   t87 = (v9669 + v9661)
   t88 = (v9679 + v9640)
   t89 = (v9683 + v8323)
   t90 = (v9749 + 0xffffffffffffff80)
   t91 = -(v9683)
   t92 = (v9784 + v8480)
   t93 = (v9799 + v9791)
   t94 = (v9826 + v8480)
   t95 = (v9833 - v9809)
   t96 = (v9849 + v9841)
   t97 = (v9859 + v9809)
   t98 = (v9922 + v8480)
   t99 = (v9937 + v9929)
  t100 = (v9949 + v8480)
  t101 = (v9956 - v9964)
  t102 = (v9976 + v9968)
  t103 = (v9986 + v9964)
  t104 = (v9536 - v10000)
  t105 = (v10015 + v10007)
  t106 = (v10049 - v9534)
  t107 = (v10051 + v10042)
  t108 = (v10059 - v10000)
  t109 = (v10067 - v10036)
  t110 = (v10083 + v10075)
  t111 = (v10000 + v9534)
  t112 = (v10093 + v10036)
  t113 = (v10101 + v10109)
  t114 = (v9863 + v8323)
  t115 = (v10132 + 0xffffffffffffff80)
  t116 = -(v9863)
  t117 = (v9990 + v8323)
  t118 = (v10198 + 0xffffffffffffff80)
  t119 = -(v9990)
  t120 = zext<?>(v10291)
  t121 = zext<?>(v10294)
  t122 = (v10302 >> 0x1d)
  t123 = concat(0x0, ((v10320 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v10328)
  t125 = (v10337 << 0x1d)
  t126 = (v10295 | v10339)
  t127 = (v10353 >> 0x3a)
  t128 = concat(extract<63:8>(v10329), ((v10369 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((v10320 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, ((((v10320 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10357)))
  t131 = (v10388 & v10346)
  t132 = zext<?>(v10398)
  t133 = (v10399 << 0x3a)
  t134 = (v10390 | v10401)
  t135 = (v10355 - zext<?>(v10430))
  t136 = (v10457 + zext<?>(v10467))
  t137 = zext<?>(v11788)
  t138 = zext<?>(v11791)
  t139 = zext<?>(v11794)
  t140 = (v12585 - v12587)
  t141 = (v12620 + v9575)
  t142 = (v12634 - v12632)
  t143 = -(v12632)
  t144 = (v12659 - v12655)
  t145 = (v12677 + v12655)
  t146 = (v12632 + v12681)
  t147 = (v12636 - v12681)
  t148 = -(v12681)
  t149 = (v12733 + v12717)
  t150 = (v12760 - v12767)
  t151 = (v12777 + v12769)
  t152 = (v12767 + v12787)
  t153 = (v12793 - v12800)
  t154 = (v12816 + v12808)
  t155 = (v12787 + v12826)
  t156 = -(v12830)
  t157 = (v12852 - v12800)
  t158 = (v12859 - v12826)
  t159 = (v12883 + v12875)
  t160 = (v12826 + v12800)
  t161 = (v12901 + v12909)
  t162 = (v12954 - v12969)
  t163 = (v12981 + v12973)
  t164 = (v12937 - v12969)
  t165 = (v12991 + v13007)
  t166 = (v12999 - v13007)
  t167 = (v13029 - v12587)
  t168 = (v13054 + v13011)
  t169 = (v13041 + v13031)
  t170 = (v13084 - zext<?>(v13078))
  t171 = (v13112 + zext<?>(v13124))
  t172 = concat(extract<63:8>(v13019), 0x0)
  t173 = concat(extract<63:8>(v13213), 0x1)
  t174 = concat(extract<63:8>(v13213), 0x0)
  t175 = -(zext<?>(v13351))
  t176 = (v13367 + zext<?>(v13377))
  t177 = zext<?>(v13810)
  t178 = zext<?>(v13821)
  t179 = (v13928 * v13926)
  t180 = (v13934 >> 0x20)
  t181 = (v13943 >> 0x3c)
  t182 = (v13936 >> (zext<64>(extract<7:0>(v13945)) & 0x3f))
  t183 = (v13952 ^ v13930)
  t184 = (v13959 * v13926)
  t185 = (v13966 ^ v13924)
  t186 = (v13977 * v13970)
  t187 = -(v13979)
  t188 = (v13995 * v13970)
  t189 = -(v13997)
  t190 = (v14013 * v13970)
  t191 = -(v14015)
  t192 = (v14031 * v13970)
  t193 = -(v14033)
  t194 = (v14049 * v13970)
  t195 = (v14055 ^ v13924)
  t196 = (v14057 ^ v14051)
  t197 = (v14071 * v13970)
  t198 = (v14077 - v14073)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2247)
  t256 = extract<55:48>(v2247)
  t257 = extract<47:40>(v2247)
  t258 = extract<39:32>(v2247)
  t259 = extract<31:24>(v2247)
  t260 = extract<23:16>(v2247)
  t261 = extract<15:8>(v2247)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2999)
  t284 = extract<55:48>(v2999)
  t285 = extract<47:40>(v2999)
  t286 = extract<39:32>(v2999)
  t287 = extract<31:24>(v2999)
  t288 = extract<23:16>(v2999)
  t289 = extract<15:8>(v2999)
  t290 = extract<63:56>(v3443)
  t291 = extract<55:48>(v3443)
  t292 = extract<47:40>(v3443)
  t293 = extract<39:32>(v3443)
  t294 = extract<31:24>(v3443)
  t295 = extract<23:16>(v3443)
  t296 = extract<15:8>(v3443)
  t297 = extract<63:56>(v3469)
  t298 = extract<55:48>(v3469)
  t299 = extract<47:40>(v3469)
  t300 = extract<39:32>(v3469)
  t301 = extract<31:24>(v3469)
  t302 = extract<23:16>(v3469)
  t303 = extract<15:8>(v3469)
  t304 = extract<63:56>(v3482)
  t305 = extract<55:48>(v3482)
  t306 = extract<47:40>(v3482)
  t307 = extract<39:32>(v3482)
  t308 = extract<31:24>(v3482)
  t309 = extract<23:16>(v3482)
  t310 = extract<15:8>(v3482)
  t311 = extract<63:56>(v3495)
  t312 = extract<55:48>(v3495)
  t313 = extract<47:40>(v3495)
  t314 = extract<39:32>(v3495)
  t315 = extract<31:24>(v3495)
  t316 = extract<23:16>(v3495)
  t317 = extract<15:8>(v3495)
  t318 = extract<63:56>(v3508)
  t319 = extract<55:48>(v3508)
  t320 = extract<47:40>(v3508)
  t321 = extract<39:32>(v3508)
  t322 = extract<31:24>(v3508)
  t323 = extract<23:16>(v3508)
  t324 = extract<15:8>(v3508)
  t325 = extract<63:56>(v3845)
  t326 = extract<55:48>(v3845)
  t327 = extract<47:40>(v3845)
  t328 = extract<39:32>(v3845)
  t329 = extract<31:24>(v3845)
  t330 = extract<23:16>(v3845)
  t331 = extract<15:8>(v3845)
  t332 = extract<63:56>(v4843)
  t333 = extract<55:48>(v4843)
  t334 = extract<47:40>(v4843)
  t335 = extract<39:32>(v4843)
  t336 = extract<31:24>(v4843)
  t337 = extract<23:16>(v4843)
  t338 = extract<15:8>(v4843)
  t339 = extract<63:56>(v5046)
  t340 = extract<55:48>(v5046)
  t341 = extract<47:40>(v5046)
  t342 = extract<39:32>(v5046)
  t343 = extract<31:24>(v5046)
  t344 = extract<23:16>(v5046)
  t345 = extract<15:8>(v5046)
  t346 = extract<63:56>(v7446)
  t347 = extract<55:48>(v7446)
  t348 = extract<47:40>(v7446)
  t349 = extract<39:32>(v7446)
  t350 = extract<31:24>(v7446)
  t351 = extract<23:16>(v7446)
  t352 = extract<15:8>(v7446)
  t353 = extract<63:56>(v7568)
  t354 = extract<55:48>(v7568)
  t355 = extract<47:40>(v7568)
  t356 = extract<39:32>(v7568)
  t357 = extract<31:24>(v7568)
  t358 = extract<23:16>(v7568)
  t359 = extract<15:8>(v7568)
  t360 = extract<63:56>(v7635)
  t361 = extract<55:48>(v7635)
  t362 = extract<47:40>(v7635)
  t363 = extract<39:32>(v7635)
  t364 = extract<31:24>(v7635)
  t365 = extract<23:16>(v7635)
  t366 = extract<15:8>(v7635)
  t367 = extract<63:56>(v7687)
  t368 = extract<55:48>(v7687)
  t369 = extract<47:40>(v7687)
  t370 = extract<39:32>(v7687)
  t371 = extract<31:24>(v7687)
  t372 = extract<23:16>(v7687)
  t373 = extract<15:8>(v7687)
  t374 = extract<63:56>(v8306)
  t375 = extract<55:48>(v8306)
  t376 = extract<47:40>(v8306)
  t377 = extract<39:32>(v8306)
  t378 = extract<31:24>(v8306)
  t379 = extract<23:16>(v8306)
  t380 = extract<15:8>(v8306)
  t381 = extract<63:56>(v8333)
  t382 = extract<55:48>(v8333)
  t383 = extract<47:40>(v8333)
  t384 = extract<39:32>(v8333)
  t385 = extract<31:24>(v8333)
  t386 = extract<23:16>(v8333)
  t387 = extract<15:8>(v8333)
  t388 = (v8361 - 0x28)
  t389 = (extract<31:0>(v8352) + zext<?>(v8370))
  t390 = extract<63:56>(v8517)
  t391 = extract<55:48>(v8517)
  t392 = extract<47:40>(v8517)
  t393 = extract<39:32>(v8517)
  t394 = extract<31:24>(v8517)
  t395 = extract<23:16>(v8517)
  t396 = extract<15:8>(v8517)
  t397 = extract<63:56>(v8617)
  t398 = extract<55:48>(v8617)
  t399 = extract<47:40>(v8617)
  t400 = extract<39:32>(v8617)
  t401 = extract<31:24>(v8617)
  t402 = extract<23:16>(v8617)
  t403 = extract<15:8>(v8617)
  t404 = extract<63:56>(v8630)
  t405 = extract<55:48>(v8630)
  t406 = extract<47:40>(v8630)
  t407 = extract<39:32>(v8630)
  t408 = extract<31:24>(v8630)
  t409 = extract<23:16>(v8630)
  t410 = extract<15:8>(v8630)
  t411 = extract<63:56>(v8643)
  t412 = extract<55:48>(v8643)
  t413 = extract<47:40>(v8643)
  t414 = extract<39:32>(v8643)
  t415 = extract<31:24>(v8643)
  t416 = extract<23:16>(v8643)
  t417 = extract<15:8>(v8643)
  t418 = extract<63:56>(v8669)
  t419 = extract<55:48>(v8669)
  t420 = extract<47:40>(v8669)
  t421 = extract<39:32>(v8669)
  t422 = extract<31:24>(v8669)
  t423 = extract<23:16>(v8669)
  t424 = extract<15:8>(v8669)
  t425 = extract<63:56>(v8682)
  t426 = extract<55:48>(v8682)
  t427 = extract<47:40>(v8682)
  t428 = extract<39:32>(v8682)
  t429 = extract<31:24>(v8682)
  t430 = extract<23:16>(v8682)
  t431 = extract<15:8>(v8682)
  t432 = extract<63:56>(v9493)
  t433 = extract<55:48>(v9493)
  t434 = extract<47:40>(v9493)
  t435 = extract<39:32>(v9493)
  t436 = extract<31:24>(v9493)
  t437 = extract<23:16>(v9493)
  t438 = extract<15:8>(v9493)
  t439 = extract<63:56>(v9575)
  t440 = extract<55:48>(v9575)
  t441 = extract<47:40>(v9575)
  t442 = extract<39:32>(v9575)
  t443 = extract<31:24>(v9575)
  t444 = extract<23:16>(v9575)
  t445 = extract<15:8>(v9575)
  t446 = extract<63:56>(v10113)
  t447 = extract<55:48>(v10113)
  t448 = extract<47:40>(v10113)
  t449 = extract<39:32>(v10113)
  t450 = extract<31:24>(v10113)
  t451 = extract<23:16>(v10113)
  t452 = extract<15:8>(v10113)
  t453 = extract<63:56>(v10200)
  t454 = extract<55:48>(v10200)
  t455 = extract<47:40>(v10200)
  t456 = extract<39:32>(v10200)
  t457 = extract<31:24>(v10200)
  t458 = extract<23:16>(v10200)
  t459 = extract<15:8>(v10200)
  t460 = extract<31:0>((0x10 + v9534))
  t461 = (v10291 & 0x1fffffff)
  t462 = (v10294 - 0x10)
  t463 = (extract<31:0>(v10304) + extract<31:0>(v10326))
  t464 = (v10328 & 0x1fffffff)
  t465 = ((((v10320 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10357))
  t466 = zext<?>(v10397)
  t467 = extract<63:56>(v10408)
  t468 = extract<55:48>(v10408)
  t469 = extract<47:40>(v10408)
  t470 = extract<39:32>(v10408)
  t471 = extract<31:24>(v10408)
  t472 = extract<23:16>(v10408)
  t473 = extract<15:8>(v10408)
  t474 = extract<63:56>(v10465)
  t475 = extract<55:48>(v10465)
  t476 = extract<47:40>(v10465)
  t477 = extract<39:32>(v10465)
  t478 = extract<31:24>(v10465)
  t479 = extract<23:16>(v10465)
  t480 = extract<15:8>(v10465)
  t481 = extract<63:56>(v10484)
  t482 = extract<55:48>(v10484)
  t483 = extract<47:40>(v10484)
  t484 = extract<39:32>(v10484)
  t485 = extract<31:24>(v10484)
  t486 = extract<23:16>(v10484)
  t487 = extract<15:8>(v10484)
  t488 = concat(0x0, v10484)
  t489 = concat(0x0, v10465)
  t490 = concat(v10484, v10465)
  t491 = extract<7:0>(v10484)
  t492 = extract<63:56>(v12737)
  t493 = extract<55:48>(v12737)
  t494 = extract<47:40>(v12737)
  t495 = extract<39:32>(v12737)
  t496 = extract<31:24>(v12737)
  t497 = extract<23:16>(v12737)
  t498 = extract<15:8>(v12737)
  t499 = extract<63:56>(v12624)
  t500 = extract<55:48>(v12624)
  t501 = extract<47:40>(v12624)
  t502 = extract<39:32>(v12624)
  t503 = extract<31:24>(v12624)
  t504 = extract<23:16>(v12624)
  t505 = extract<15:8>(v12624)
  t506 = extract<63:56>(v13213)
  t507 = extract<55:48>(v13213)
  t508 = extract<47:40>(v13213)
  t509 = extract<39:32>(v13213)
  t510 = extract<31:24>(v13213)
  t511 = extract<23:16>(v13213)
  t512 = extract<15:8>(v13213)
  t513 = extract<63:56>(v12913)
  t514 = extract<55:48>(v12913)
  t515 = extract<47:40>(v12913)
  t516 = extract<39:32>(v12913)
  t517 = extract<31:24>(v12913)
  t518 = extract<23:16>(v12913)
  t519 = extract<15:8>(v12913)
  t520 = extract<63:56>(v13066)
  t521 = extract<55:48>(v13066)
  t522 = extract<47:40>(v13066)
  t523 = extract<39:32>(v13066)
  t524 = extract<31:24>(v13066)
  t525 = extract<23:16>(v13066)
  t526 = extract<15:8>(v13066)
  t527 = extract<63:56>(v13058)
  t528 = extract<55:48>(v13058)
  t529 = extract<47:40>(v13058)
  t530 = extract<39:32>(v13058)
  t531 = extract<31:24>(v13058)
  t532 = extract<23:16>(v13058)
  t533 = extract<15:8>(v13058)
  t534 = extract<63:56>(v13132)
  t535 = extract<55:48>(v13132)
  t536 = extract<47:40>(v13132)
  t537 = extract<39:32>(v13132)
  t538 = extract<31:24>(v13132)
  t539 = extract<23:16>(v13132)
  t540 = extract<15:8>(v13132)
  t541 = extract<63:56>(v13130)
  t542 = extract<55:48>(v13130)
  t543 = extract<47:40>(v13130)
  t544 = extract<39:32>(v13130)
  t545 = extract<31:24>(v13130)
  t546 = extract<23:16>(v13130)
  t547 = extract<15:8>(v13130)
  t548 = extract<63:56>(v13383)
  t549 = extract<55:48>(v13383)
  t550 = extract<47:40>(v13383)
  t551 = extract<39:32>(v13383)
  t552 = extract<31:24>(v13383)
  t553 = extract<23:16>(v13383)
  t554 = extract<15:8>(v13383)
  t555 = extract<63:56>(v13375)
  t556 = extract<55:48>(v13375)
  t557 = extract<47:40>(v13375)
  t558 = extract<39:32>(v13375)
  t559 = extract<31:24>(v13375)
  t560 = extract<23:16>(v13375)
  t561 = extract<15:8>(v13375)
  t562 = concat(v13260, v13261, v13262, v13263, v13264, v13265, v13266, v13267, v13271, v13272, v13273, v13274, v13275, v13276, v13277, v13278)
  t563 = concat(v13392, v13393, v13394, v13395, v13396, v13397, v13398, v13399, v13403, v13404, v13405, v13406, v13407, v13408, v13409, v13410)
  t564 = extract<63:56>(v13784)
  t565 = extract<55:48>(v13784)
  t566 = extract<47:40>(v13784)
  t567 = extract<39:32>(v13784)
  t568 = extract<31:24>(v13784)
  t569 = extract<23:16>(v13784)
  t570 = extract<15:8>(v13784)
  t571 = extract<63:56>(v13788)
  t572 = extract<55:48>(v13788)
  t573 = extract<47:40>(v13788)
  t574 = extract<39:32>(v13788)
  t575 = extract<31:24>(v13788)
  t576 = extract<23:16>(v13788)
  t577 = extract<15:8>(v13788)
  t578 = extract<63:56>(v13804)
  t579 = extract<55:48>(v13804)
  t580 = extract<47:40>(v13804)
  t581 = extract<39:32>(v13804)
  t582 = extract<31:24>(v13804)
  t583 = extract<23:16>(v13804)
  t584 = extract<15:8>(v13804)
  t585 = extract<63:56>(v13762)
  t586 = extract<55:48>(v13762)
  t587 = extract<47:40>(v13762)
  t588 = extract<39:32>(v13762)
  t589 = extract<31:24>(v13762)
  t590 = extract<23:16>(v13762)
  t591 = extract<15:8>(v13762)
  t592 = extract<63:56>(v13796)
  t593 = extract<55:48>(v13796)
  t594 = extract<47:40>(v13796)
  t595 = extract<39:32>(v13796)
  t596 = extract<31:24>(v13796)
  t597 = extract<23:16>(v13796)
  t598 = extract<15:8>(v13796)
  t599 = extract<7:0>(v14073)
  t600 = (0x2 * extract<7:0>(v14073))
  t601 = (0x3 * extract<7:0>(v14073))
  t602 = (0x4 * extract<7:0>(v14073))
  t603 = (0x5 * extract<7:0>(v14073))
  t604 = (0x6 * extract<7:0>(v14073))
  t605 = (0x7 * extract<7:0>(v14073))
  t606 = (0x8 * extract<7:0>(v14073))
  t607 = (0x9 * extract<7:0>(v14073))
  t608 = (0xa * extract<7:0>(v14073))
  t609 = (0xb * extract<7:0>(v14073))
  t610 = (0xc * extract<7:0>(v14073))
  t611 = (0xd * extract<7:0>(v14073))
  t612 = (0xe * extract<7:0>(v14073))
  t613 = (0xf * extract<7:0>(v14073))
  t614 = (0x10 * extract<7:0>(v14073))
  t615 = (0x11 * extract<7:0>(v14073))
  t616 = (0x12 * extract<7:0>(v14073))
  t617 = (0x13 * extract<7:0>(v14073))
  t618 = (0x14 * extract<7:0>(v14073))
  t619 = (0x15 * extract<7:0>(v14073))
  t620 = (0x16 * extract<7:0>(v14073))
  t621 = (0x17 * extract<7:0>(v14073))
  t622 = (0x18 * extract<7:0>(v14073))
  t623 = (0x19 * extract<7:0>(v14073))
  t624 = (0x1a * extract<7:0>(v14073))
  t625 = (0x1b * extract<7:0>(v14073))
  t626 = (0x1c * extract<7:0>(v14073))
  t627 = (0x1d * extract<7:0>(v14073))
  t628 = (0x1e * extract<7:0>(v14073))
  t629 = (0x1f * extract<7:0>(v14073))
  t630 = (0x20 * extract<7:0>(v14073))
  t631 = (0x21 * extract<7:0>(v14073))
  t632 = (0x22 * extract<7:0>(v14073))
  t633 = (0x23 * extract<7:0>(v14073))
  t634 = (0x24 * extract<7:0>(v14073))
  t635 = (0x25 * extract<7:0>(v14073))
  t636 = (0x26 * extract<7:0>(v14073))
  t637 = (0x27 * extract<7:0>(v14073))
  t638 = (0x28 * extract<7:0>(v14073))
  t639 = (0x29 * extract<7:0>(v14073))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181787150: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811bcf8a: mov rbp, rsp
    rbp = v2770;

    // 0x1811bcf94: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811bcfa3: sub rax, rcx
    rax = v2794;

    // 0x1811bcfa6: mov rdi, rax
    rdi = v2796;

    // 0x1811bcfad: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1811bcfff: imul r13, rdi
    r13 = v2804;

    // 0x1811bd030: mov r8, rdx
    r8 = v2817;

    // 0x1811bd04b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811bd053: add rax, rdx
    rax = t1;

    // 0x1811bd067: mov rsi, rcx
    rsi = v2792;

    // 0x1811bd06a: mov rax, rcx
    rax = v2792;

    // 0x1811bd074: mov rdi, rcx
    rdi = v2792;

    // 0x1811bd086: mov r11, rax
    r11 = v3062;

    // 0x1811bd0a1: mov r10, rcx
    r10 = v2792;

    // 0x1811bd0a4: xor r10, r9
    r10 = v3096;

    // 0x1811bd0ab: mov rdx, r10
    rdx = v3107;

    // 0x1811bd0ba: mov r14, r10
    r14 = v3107;

    // 0x1811bd0c5: shr r14, cl
    r14 = v3139;

    // 0x1811bd0c8: or rdi, r11
    rdi = v3066;

    // 0x1811bd0cb: mov r15, r12
    r15 = v2673;

    // 0x1811bd0d8: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd0db: xor rdx, r12
    rdx = v3164;

    // 0x1811bd0e2: mov rbx, rdx
    rbx = v3175;

    // 0x1811bd0e9: mov r11, rdx
    r11 = v3175;

    // 0x1811bd0f4: shr r11, cl
    r11 = v3192;

    // 0x1811bd112: mov r10, rsi
    r10 = v3020;

    // 0x1811bd115: xor r10, r9
    r10 = v3237;

    // 0x1811bd11c: mov rdx, r10
    rdx = v3248;

    // 0x1811bd123: mov rbx, r10
    rbx = v3248;

    // 0x1811bd177: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd17a: xor rdx, r9
    rdx = v3347;

    // 0x1811bd181: mov rbx, rdx
    rbx = v3358;

    // 0x1811bd188: mov r12, rdx
    r12 = v3358;

    // 0x1811bd1b4: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1811bd1be: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x1811bd1c9: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1811bd1d4: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1811bd1df: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1811bd1ed: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x1811bd1fb: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2058;

    // 0x1811bd23b: mov r12, qword ptr [r15 + 0x178]
    r12 = v2057;

    // 0x1811bd272: mov r9, rcx
    r9 = v3616;

    // 0x1811bd28e: add r11, rdi
    r11 = v3155;

    // 0x1811bd29b: imul rdi, r8
    rdi = v3669;

    // 0x1811bd29f: mov r14, r8
    r14 = v3657;

    // 0x1811bd2b3: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd2bc: mov r10, rsi
    r10 = v3020;

    // 0x1811bd2c6: mov r13, rdx
    r13 = v3698;

    // 0x1811bd2da: add rax, rcx
    rax = v3752;

    // 0x1811bd2e0: mov rcx, rsi
    rcx = v3020;

    // 0x1811bd2ec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2866;

    // 0x1811bd2f4: sub rcx, rax
    rcx = v3793;

    // 0x1811bd2f7: add rdi, rax
    rdi = v3801;

    // 0x1811bd2fa: mov rax, rsi
    rax = v3020;

    // 0x1811bd2fd: sub rax, r12
    rax = t2;

    // 0x1811bd304: add rax, r12
    rax = v3573;

    // 0x1811bd307: mov r15, qword ptr [rbp - 0x48]
    r15 = v2836;

    // 0x1811bd31a: sub rdi, rsi
    rdi = v3870;

    // 0x1811bd321: mov r8, qword ptr [rbp - 0x40]
    r8 = v2796;

    // 0x1811bd325: sub r8, rdi
    r8 = v3884;

    // 0x1811bd328: add rdi, rsi
    rdi = v3020;

    // 0x1811bd32b: imul r8, r14
    r8 = v3886;

    // 0x1811bd347: sub r12, rdi
    r12 = v3919;

    // 0x1811bd34a: add r12, rax
    r12 = v3951;

    // 0x1811bd354: mov r14, rdx
    r14 = v3809;

    // 0x1811bd357: lea r11, [rdi + r8]
    r11 = v3902;

    // 0x1811bd35b: add r11, r12
    r11 = v3981;

    // 0x1811bd35e: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd36a: mov rax, rsi
    rax = v3020;

    // 0x1811bd37c: mov r13, rax
    r13 = v4028;

    // 0x1811bd383: or rbx, r13
    rbx = v3995;

    // 0x1811bd386: mov r13, rdx
    r13 = v3991;

    // 0x1811bd3a9: sub rax, rdi
    rax = v4094;

    // 0x1811bd3b0: add rax, rcx
    rax = v4101;

    // 0x1811bd3b6: sub rax, r12
    rax = v4124;

    // 0x1811bd3c3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2817;

    // 0x1811bd3ca: mov r9, rdx
    r9 = v3991;

    // 0x1811bd3cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3456;

    // 0x1811bd3d7: mov rsi, r9
    rsi = v4155;

    // 0x1811bd3fe: add rsi, r8
    rsi = v4193;

    // 0x1811bd40d: mov rdi, rdx
    rdi = v3991;

    // 0x1811bd417: mov rax, r8
    rax = v4228;

    // 0x1811bd42b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3044;

    // 0x1811bd43c: or rcx, rax
    rcx = v4247;

    // 0x1811bd446: mov rax, rbx
    rax = v4288;

    // 0x1811bd44c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3616;

    // 0x1811bd45b: mov rsi, r11
    rsi = v4306;

    // 0x1811bd461: add rcx, rax
    rcx = v4281;

    // 0x1811bd464: sub rsi, rax
    rsi = v4310;

    // 0x1811bd467: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd46e: imul rsi, r15
    rsi = v4326;

    // 0x1811bd491: or rcx, rax
    rcx = v4363;

    // 0x1811bd494: mov rax, rbx
    rax = v4288;

    // 0x1811bd49e: mov rsi, r11
    rsi = v4306;

    // 0x1811bd4a4: add rcx, rax
    rcx = v4395;

    // 0x1811bd4a7: sub rsi, rax
    rsi = v4418;

    // 0x1811bd4aa: imul rsi, r15
    rsi = v4434;

    // 0x1811bd4d7: or r10, r8
    r10 = v4472;

    // 0x1811bd4da: mov rax, r11
    rax = v4306;

    // 0x1811bd4e0: imul rax, qword ptr [rbp - 0x18]
    rax = v4511;

    // 0x1811bd4f9: mov rax, qword ptr [rbp - 0x40]
    rax = v3906;

    // 0x1811bd504: mov rcx, rax
    rcx = v4547;

    // 0x1811bd507: mov rax, r14
    rax = v4262;

    // 0x1811bd511: or rax, rcx
    rax = v4562;

    // 0x1811bd51b: add rbx, rax
    rbx = v4581;

    // 0x1811bd51e: mov r14, rax
    r14 = v4581;

    // 0x1811bd521: mov r10, r11
    r10 = v4306;

    // 0x1811bd524: mov r12, r11
    r12 = v4306;

    // 0x1811bd52a: imul r10, r15
    r10 = v4614;

    // 0x1811bd53b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3482;

    // 0x1811bd542: mov rcx, rdi
    rcx = v4635;

    // 0x1811bd545: sub rcx, rbx
    rcx = t3;

    // 0x1811bd548: add rax, rcx
    rax = t4;

    // 0x1811bd54b: sub rax, r10
    rax = t5;

    // 0x1811bd558: add rdx, rax
    rdx = t6;

    // 0x1811bd568: add rax, rcx
    rax = t7;

    // 0x1811bd56b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2866;

    // 0x1811bd573: sub rax, r10
    rax = t8;

    // 0x1811bd576: sub rax, rdx
    rax = v4696;

    // 0x1811bd583: add rcx, rax
    rcx = t9;

    // 0x1811bd586: mov r11, rcx
    r11 = v4714;

    // 0x1811bd58c: add r10, rdx
    r10 = v4724;

    // 0x1811bd5c4: add rdx, rcx
    rdx = v4777;

    // 0x1811bd5cb: mov rax, r12
    rax = v4612;

    // 0x1811bd5ce: mov rdx, qword ptr [rbp - 8]
    rdx = v2924;

    // 0x1811bd5e2: imul rsi, r15
    rsi = v4822;

    // 0x1811bd5f3: add rax, rdi
    rax = t10;

    // 0x1811bd5fa: sub rax, rdx
    rax = t11;

    // 0x1811bd5fd: sub rax, rsi
    rax = t12;

    // 0x1811bd60a: add rcx, rax
    rcx = t13;

    // 0x1811bd610: mov r8, qword ptr [rbp - 0x48]
    r8 = v2836;

    // 0x1811bd618: add rsi, rcx
    rsi = v4888;

    // 0x1811bd62e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3560;

    // 0x1811bd635: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bd63c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3547;

    // 0x1811bd64b: add rdx, r14
    rdx = v4608;

    // 0x1811bd659: mov r8, rax
    r8 = v4957;

    // 0x1811bd669: mov rsi, rdi
    rsi = v4635;

    // 0x1811bd66c: sub rsi, r12
    rsi = t14;

    // 0x1811bd66f: add rax, rsi
    rax = t15;

    // 0x1811bd67c: add rdx, rax
    rdx = t16;

    // 0x1811bd6ae: add rax, rsi
    rax = t17;

    // 0x1811bd6bb: add r15, rax
    r15 = t18;

    // 0x1811bd6e9: add rax, rsi
    rax = t19;

    // 0x1811bd6f6: add r11, rax
    r11 = t20;

    // 0x1811bd724: add rax, rsi
    rax = t21;

    // 0x1811bd731: add rdi, rax
    rdi = t22;

    // 0x1811bd73e: mov r9, r8
    r9 = v5015;

    // 0x1811bd741: xor r9, rsi
    r9 = v5236;

    // 0x1811bd748: mov rdx, r9
    rdx = v5247;

    // 0x1811bd74f: mov rax, r9
    rax = v5247;

    // 0x1811bd76c: mov r14, r8
    r14 = v5015;

    // 0x1811bd76f: xor r14, r9
    r14 = v5289;

    // 0x1811bd776: mov rdx, r14
    rdx = v5300;

    // 0x1811bd77d: mov r12, r14
    r12 = v5300;

    // 0x1811bd7a2: mov r13, r8
    r13 = v5015;

    // 0x1811bd7a5: xor r13, r9
    r13 = v5355;

    // 0x1811bd7ac: mov rdx, r13
    rdx = v5366;

    // 0x1811bd7b3: mov rsi, r13
    rsi = v5366;

    // 0x1811bd7e1: mov r12, r8
    r12 = v5015;

    // 0x1811bd7e4: xor r12, r9
    r12 = v5427;

    // 0x1811bd7eb: mov rdx, r12
    rdx = v5438;

    // 0x1811bd7f2: mov r13, r12
    r13 = v5438;

    // 0x1811bd823: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2836;

    // 0x1811bd827: mov r9, qword ptr [rbp - 8]
    r9 = v5046;

    // 0x1811bd84e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2817;

    // 0x1811bd879: mov r12, r8
    r12 = v5015;

    // 0x1811bd87c: xor r12, r9
    r12 = v5613;

    // 0x1811bd883: mov rdx, r12
    rdx = v5624;

    // 0x1811bd88a: mov r13, r12
    r13 = v5624;

    // 0x1811bd8b3: mov r15, rcx
    r15 = v5692;

    // 0x1811bd8c0: mov r13, r8
    r13 = v5015;

    // 0x1811bd8c3: xor r13, r9
    r13 = v5696;

    // 0x1811bd8ca: mov rdx, r13
    rdx = v5707;

    // 0x1811bd8d7: mov r12, r13
    r12 = v5707;

    // 0x1811bd8e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4789;

    // 0x1811bd8e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4921;

    // 0x1811bd90b: mov r11, r8
    r11 = v5015;

    // 0x1811bd90e: mov r9, r8
    r9 = v5015;

    // 0x1811bd911: xor r9, rsi
    r9 = v5801;

    // 0x1811bd918: mov rdx, r9
    rdx = v5814;

    // 0x1811bd91f: mov r8, r9
    r8 = v5814;

    // 0x1811bd939: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd951: sub rsi, r14
    rsi = v5884;

    // 0x1811bd954: imul rsi, rcx
    rsi = v5886;

    // 0x1811bd97c: mov r10, r11
    r10 = v5803;

    // 0x1811bd97f: mov r12, r11
    r12 = v5803;

    // 0x1811bd982: xor r10, r9
    r10 = v5933;

    // 0x1811bd989: mov rdx, r10
    rdx = v5946;

    // 0x1811bd990: mov r11, r10
    r11 = v5946;

    // 0x1811bd9d5: mov r10, r12
    r10 = v5937;

    // 0x1811bd9d8: xor r10, r9
    r10 = v6031;

    // 0x1811bd9df: mov rdx, r10
    rdx = v6042;

    // 0x1811bd9e6: mov r11, r10
    r11 = v6042;

    // 0x1811bd9fd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4902;

    // 0x1811bda3d: mov r10, r12
    r10 = v5937;

    // 0x1811bda40: xor r10, r9
    r10 = v6162;

    // 0x1811bda47: mov rdx, r10
    rdx = v6173;

    // 0x1811bda4e: mov r11, r10
    r11 = v6173;

    // 0x1811bda62: mov rax, qword ptr [rbp - 0x68]
    rax = v5076;

    // 0x1811bda66: mov rcx, qword ptr [rbp - 8]
    rcx = v5511;

    // 0x1811bda7c: add rsi, r14
    rsi = v5894;

    // 0x1811bda7f: mov rax, r11
    rax = v6234;

    // 0x1811bdaa0: add rcx, rsi
    rcx = v6252;

    // 0x1811bdaa3: mov r11, rcx
    r11 = v6304;

    // 0x1811bdab0: mov rbx, r12
    rbx = v5937;

    // 0x1811bdab3: mov rdi, r12
    rdi = v5937;

    // 0x1811bdab6: xor rdi, rsi
    rdi = v6314;

    // 0x1811bdabd: mov rdx, rdi
    rdx = v6327;

    // 0x1811bdac4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2817;

    // 0x1811bdacf: mov r14, rdi
    r14 = v6327;

    // 0x1811bdaed: mov rdi, r12
    rdi = v5937;

    // 0x1811bdaf0: xor rdi, rsi
    rdi = v6390;

    // 0x1811bdaf7: mov rdx, rdi
    rdx = v6401;

    // 0x1811bdafe: mov r8, rdi
    r8 = v6401;

    // 0x1811bdb12: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdb29: mov r13, r11
    r13 = v6312;

    // 0x1811bdb37: mov r11, rdx
    r11 = v6481;

    // 0x1811bdb5f: mov rdi, rbx
    rdi = v6316;

    // 0x1811bdb62: xor rdi, rsi
    rdi = v6522;

    // 0x1811bdb69: mov rdx, rdi
    rdx = v6533;

    // 0x1811bdb70: mov r8, rdi
    r8 = v6533;

    // 0x1811bdb7d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5133;

    // 0x1811bdb81: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5526;

    // 0x1811bdba5: mov rsi, rdx
    rsi = v6616;

    // 0x1811bdbb6: mov r8, rbx
    r8 = v6316;

    // 0x1811bdbb9: xor r8, rdi
    r8 = v6631;

    // 0x1811bdbc0: mov rdx, r8
    rdx = v6642;

    // 0x1811bdbc7: mov r9, r8
    r9 = v6642;

    // 0x1811bdc06: mov r9, rbx
    r9 = v6316;

    // 0x1811bdc09: xor r9, rdi
    r9 = v6735;

    // 0x1811bdc10: mov rdx, r9
    rdx = v6746;

    // 0x1811bdc17: mov r10, r9
    r10 = v6746;

    // 0x1811bdc24: mov rax, qword ptr [rbp - 0x18]
    rax = v5190;

    // 0x1811bdc28: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5541;

    // 0x1811bdc47: sub r10, r11
    r10 = v6812;

    // 0x1811bdc4a: mov rax, r11
    rax = v6485;

    // 0x1811bdc5e: mov rsi, rbx
    rsi = v6316;

    // 0x1811bdc61: xor rbx, r9
    rbx = v6852;

    // 0x1811bdc68: mov rdx, rbx
    rdx = v6863;

    // 0x1811bdc6f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2817;

    // 0x1811bdc7e: mov r11, rbx
    r11 = v6863;

    // 0x1811bdca9: mov rbx, rsi
    rbx = v6854;

    // 0x1811bdcac: xor rbx, r9
    rbx = v6936;

    // 0x1811bdcb3: mov rdx, rbx
    rdx = v6947;

    // 0x1811bdcba: mov r10, rbx
    r10 = v6947;

    // 0x1811bdce8: mov r11, rsi
    r11 = v6854;

    // 0x1811bdceb: xor r11, r9
    r11 = v7007;

    // 0x1811bdcf2: mov rdx, r11
    rdx = v7018;

    // 0x1811bdcf9: mov rbx, r11
    rbx = v7018;

    // 0x1811bdd03: shr rbx, cl
    rbx = v7035;

    // 0x1811bdd2f: mov r14, qword ptr [rbp - 0x48]
    r14 = v2836;

    // 0x1811bdd3a: add r11, r13
    r11 = v6466;

    // 0x1811bdd66: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bdd6d: mov rdx, rax
    rdx = v7161;

    // 0x1811bdd70: xor rdx, rsi
    rdx = v7159;

    // 0x1811bdd77: mov r8, rdx
    r8 = v7172;

    // 0x1811bdd7e: mov r9, rdx
    r9 = v7172;

    // 0x1811bdd8c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5556;

    // 0x1811bddcd: xor rax, r8
    rax = v7262;

    // 0x1811bddd4: mov rsi, rax
    rsi = v7271;

    // 0x1811bdddb: mov r9, rax
    r9 = v7271;

    // 0x1811bddf9: sub r9, qword ptr [rbp - 0xe0]
    r9 = v7322;

    // 0x1811bde00: sub r9, r15
    r9 = v7330;

    // 0x1811bde03: sub r9, rbx
    r9 = v7338;

    // 0x1811bde21: add r11, rbx
    r11 = v7373;

    // 0x1811bde35: add rbx, rax
    rbx = v7391;

    // 0x1811bde38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3443;

    // 0x1811bde3f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4843;

    // 0x1811bde43: sub rsi, rdx
    rsi = t23;

    // 0x1811bde50: add rax, rsi
    rax = t24;

    // 0x1811bde53: mov r13, r14
    r13 = v7366;

    // 0x1811bde56: or r13, qword ptr [rbp - 0x10]
    r13 = v7133;

    // 0x1811bde5e: add rax, rdx
    rax = v7411;

    // 0x1811bde61: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3162;

    // 0x1811bde71: mov r8, qword ptr [rbp - 0x108]
    r8 = v3469;

    // 0x1811bde78: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3508;

    // 0x1811bde7f: sub r8, rsi
    r8 = t25;

    // 0x1811bde82: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5866;

    // 0x1811bde86: or rdi, qword ptr [rbp - 0x28]
    rdi = v7490;

    // 0x1811bde8a: or rdi, qword ptr [rbp - 0x18]
    rdi = v7492;

    // 0x1811bde8e: mov rax, rdi
    rax = v7499;

    // 0x1811bde91: or rax, qword ptr [rbp - 0x20]
    rax = v7506;

    // 0x1811bde95: imul r8, rax
    r8 = v7482;

    // 0x1811bdea3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2817;

    // 0x1811bdeaa: sub rdx, rsi
    rdx = t26;

    // 0x1811bdead: add rsi, r8
    rsi = t27;

    // 0x1811bdeb0: sub rdx, r8
    rdx = t28;

    // 0x1811bdebd: add r8, rdx
    r8 = t29;

    // 0x1811bdec4: add r8, rsi
    r8 = v7538;

    // 0x1811bdecc: imul rax, qword ptr [rbp - 0x138]
    rax = v2999;

    // 0x1811bded4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2978;

    // 0x1811bdedb: mov r9, qword ptr [rbp - 0x90]
    r9 = v3991;

    // 0x1811bdee2: add rdx, r9
    rdx = v7591;

    // 0x1811bdee5: sub rdx, rax
    rdx = t30;

    // 0x1811bdee8: mov rsi, rdx
    rsi = v7603;

    // 0x1811bdeeb: add rax, qword ptr [rbp - 0x148]
    rax = t31;

    // 0x1811bdefc: add rdx, rax
    rdx = t32;

    // 0x1811bdf03: add rdx, rsi
    rdx = v7623;

    // 0x1811bdf1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3495;

    // 0x1811bdf22: sub rax, rsi
    rax = t33;

    // 0x1811bdf2f: add rdx, rax
    rdx = t34;

    // 0x1811bdf36: add rdx, rsi
    rdx = v7663;

    // 0x1811bdf41: mov r8, qword ptr [rbp - 0x118]
    r8 = v3534;

    // 0x1811bdf48: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4608;

    // 0x1811bdf52: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3521;

    // 0x1811bdf5c: mov rdx, r10
    rdx = v7521;

    // 0x1811bdf62: mov rax, qword ptr [rbp - 0x98]
    rax = v3657;

    // 0x1811bdf6e: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdf8f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6616;

    // 0x1811bdf9d: imul rsi, rdx
    rsi = v7720;

    // 0x1811bdfa1: mov rax, rdx
    rax = v7833;

    // 0x1811bdfa4: mov rcx, rdx
    rcx = v7833;

    // 0x1811bdfa7: mul r8
    rax = v7710;

    // 0x1811bdfaa: add rdx, rsi
    rdx = v7840;

    // 0x1811bdfc3: or rdi, r13
    rdi = v7499;

    // 0x1811bdfc6: mov rax, r9
    rax = v7593;

    // 0x1811bdfcc: mov r8, qword ptr [rbp - 0x20]
    r8 = v6282;

    // 0x1811bdfd0: or rdi, r8
    rdi = v7899;

    // 0x1811bdfd3: imul rdi, rax
    rdi = v7908;

    // 0x1811bdfda: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3588;

    // 0x1811bdfe1: sub rdx, r9
    rdx = v7937;

    // 0x1811bdfe4: mov rax, qword ptr [rbp - 0x130]
    rax = v3575;

    // 0x1811bdfeb: sbb rax, 0
    rax = v7947;

    // 0x1811bdff3: mov rsi, rax
    rsi = v7957;

    // 0x1811bdff6: mov rax, rcx
    rax = v7846;

    // 0x1811bdffc: add rax, r9
    rax = v7593;

    // 0x1811be036: sub rdx, rax
    rdx = v8033;

    // 0x1811be039: add rax, qword ptr [rbp - 0xb8]
    rax = v3430;

    // 0x1811be04d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6468;

    // 0x1811be055: add rsi, rdx
    rsi = v8053;

    // 0x1811be06a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5772;

    // 0x1811be08d: add rdx, rsi
    rdx = v8100;

    // 0x1811be090: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8102;

    // 0x1811be0a9: sub rsi, rdi
    rsi = v8114;

    // 0x1811be0bd: sub rsi, r9
    rsi = v8136;

    // 0x1811be0d2: sub rsi, r8
    rsi = v8158;

    // 0x1811be0e7: sub rsi, r10
    rsi = v8180;

    // 0x1811be0fb: add rax, qword ptr [rbp - 0xa8]
    rax = v3456;

    // 0x1811be105: add rax, rdi
    rax = v8232;

    // 0x1811be108: add rax, r9
    rax = v8240;

    // 0x1811be10b: add rax, r8
    rax = v8248;

    // 0x1811be10e: add rax, r10
    rax = v8256;

    // 0x1811be111: add rax, r11
    rax = v8264;

    // 0x1811be12b: pop rbp
    rbp = v2057;

    // 0x180834017: mov rbp, rsp
    rbp = v8311;

    // 0x180834021: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180834029: lea rax, [rcx + 0x28]
    rax = t35;

    // 0x18083402d: mov r11, rcx
    r11 = v8333;

    // 0x180834030: mov r8, rcx
    r8 = v8333;

    // 0x180834037: shr r11, 0x27
    r11 = t36;

    // 0x180834045: and rcx, rax
    rcx = t37;

    // 0x18083404c: adc r11d, 0
    r11 = t38;

    // 0x180834050: shl r11, 0x27
    r11 = t39;

    // 0x180834054: or r11, rcx
    r11 = t40;

    // 0x180834057: mov rsi, qword ptr [r12 + 0x198]
    rsi = v8067;

    // 0x180834087: mov rbx, r10
    rbx = v8434;

    // 0x18083408a: sub rbx, r11
    rbx = t41;

    // 0x18083408d: imul rbx, rdi
    rbx = v8438;

    // 0x1808340af: sub r8, r10
    r8 = t42;

    // 0x1808340bf: add rax, r8
    rax = t43;

    // 0x1808340cc: add r15, rax
    r15 = t44;

    // 0x1808340cf: mov rax, qword ptr [r12 + 0x38]
    rax = v7446;

    // 0x1808340d4: add rax, r9
    rax = t45;

    // 0x1808340de: imul r15, rdi
    r15 = v8507;

    // 0x180834116: mov rax, qword ptr [r12]
    rax = v7403;

    // 0x180834121: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18083412d: mov rax, qword ptr [r12 + 0x78]
    rax = v7568;

    // 0x180834139: mov rax, qword ptr [r12 + 0x80]
    rax = v7635;

    // 0x180834148: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180834154: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180834160: mov rax, qword ptr [r12 + 0xc8]
    rax = v7687;

    // 0x18083416f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18083417b: mov rax, qword ptr [r12 + 0x148]
    rax = v7869;

    // 0x18083418a: mov rax, qword ptr [r12 + 0x140]
    rax = v7861;

    // 0x1808341b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7929;

    // 0x1808341b9: mov rax, qword ptr [r12 + 0x188]
    rax = v7978;

    // 0x1808341c8: mov rax, qword ptr [r12 + 0x180]
    rax = v7970;

    // 0x1808341d7: mov rax, qword ptr [rbx + r11]
    rax = v5556;

    // 0x1808341e2: mov r11, rcx
    r11 = v8747;

    // 0x1808341e8: sub r11, r15
    r11 = t46;

    // 0x1808341eb: imul r11, rdx
    r11 = v8798;

    // 0x1808341ef: add r11, r15
    r11 = t47;

    // 0x180834213: mov r14, rcx
    r14 = v8747;

    // 0x180834233: imul r15, rdx
    r15 = v8858;

    // 0x18083423a: lea rbx, [r11 + rbp]
    rbx = t48;

    // 0x18083423e: add rbx, -0x80
    rbx = t49;

    // 0x180834242: neg r11
    r11 = t50;

    // 0x180834245: imul r11, r13
    r11 = v8898;

    // 0x18083425a: add rbx, r8
    rbx = t51;

    // 0x180834267: add r11, rbx
    r11 = t52;

    // 0x18083426a: imul r11, rdi
    r11 = v8940;

    // 0x180834287: mov r12, rcx
    r12 = v8747;

    // 0x1808342a1: or r15, r12
    r15 = v8965;

    // 0x1808342a4: mov r14, rcx
    r14 = v8747;

    // 0x1808342c6: lea r15, [r11 + r10]
    r15 = t53;

    // 0x1808342ca: sub rbx, r15
    rbx = t54;

    // 0x1808342cd: add rbx, rax
    rbx = v9083;

    // 0x1808342d0: imul rbx, rdx
    rbx = v9091;

    // 0x1808342d4: add r15, rbx
    r15 = t55;

    // 0x1808342d7: add rbx, r11
    rbx = t56;

    // 0x1808342e7: mov r11, rcx
    r11 = v8747;

    // 0x18083430e: imul r14, rdx
    r14 = v9151;

    // 0x180834315: neg rbx
    rbx = t57;

    // 0x180834318: imul rbx, r13
    rbx = v9181;

    // 0x18083432d: add rax, r8
    rax = t58;

    // 0x18083433a: add rbx, rax
    rbx = t59;

    // 0x18083433d: imul rbx, rdi
    rbx = v9223;

    // 0x18083434e: add rax, r8
    rax = t60;

    // 0x180834351: sub rax, rbx
    rax = t61;

    // 0x18083435e: add r11, rax
    r11 = t62;

    // 0x180834361: imul r11, rdx
    r11 = v9262;

    // 0x180834365: add r11, rbx
    r11 = t63;

    // 0x180834392: imul r14, rdx
    r14 = v9301;

    // 0x180834396: mov rcx, rdx
    rcx = v8587;

    // 0x18083439c: lea rax, [r11 + rbp]
    rax = t64;

    // 0x1808343a0: add rax, -0x80
    rax = t65;

    // 0x1808343a4: neg r11
    r11 = t66;

    // 0x1808343a7: imul r11, r13
    r11 = v9343;

    // 0x1808343bc: add rax, r8
    rax = t67;

    // 0x1808343c9: add rbx, rax
    rbx = t68;

    // 0x1808343cc: imul rbx, rdi
    rbx = v9385;

    // 0x1808343d0: mov rdx, rdi
    rdx = v8432;

    // 0x1808343e0: add rax, r8
    rax = t69;

    // 0x1808343e3: sub rax, rbx
    rax = t70;

    // 0x1808343f0: add r11, rax
    r11 = t71;

    // 0x1808343f3: mov rdi, rcx
    rdi = v9323;

    // 0x1808343f6: imul r11, rcx
    r11 = v9426;

    // 0x1808343fa: add r11, rbx
    r11 = t72;

    // 0x18083440a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8643;

    // 0x18083440e: sub rcx, rax
    rcx = t73;

    // 0x18083441b: add rbx, rcx
    rbx = t74;

    // 0x18083442b: imul rbx, rdi
    rbx = v9469;

    // 0x18083442f: mov r14, rdi
    r14 = v9434;

    // 0x180834432: add rcx, rbx
    rcx = t75;

    // 0x180834435: lea rax, [r11 + rbp]
    rax = t76;

    // 0x180834439: add rax, -0x80
    rax = t77;

    // 0x18083443d: neg r11
    r11 = t78;

    // 0x180834440: imul r11, r13
    r11 = v9511;

    // 0x180834448: mov r12, qword ptr [rbp - 0x60]
    r12 = v8333;

    // 0x18083444c: sub r10, r12
    r10 = t79;

    // 0x18083444f: add r9, r10
    r9 = t80;

    // 0x180834452: mov rax, qword ptr [rbp - 0xa0]
    rax = v8557;

    // 0x180834459: or rax, r13
    rax = v8835;

    // 0x18083445c: imul rax, r9
    rax = v9544;

    // 0x18083446a: add rcx, r12
    rcx = t81;

    // 0x18083446d: add rcx, qword ptr [rbp - 0x18]
    rcx = t82;

    // 0x180834489: add rax, r8
    rax = t83;

    // 0x180834496: add rcx, rax
    rcx = t84;

    // 0x180834499: imul rcx, rdx
    rcx = v9632;

    // 0x1808344aa: add rdi, r8
    rdi = t85;

    // 0x1808344ad: sub rdi, rcx
    rdi = t86;

    // 0x1808344ba: add rax, rdi
    rax = t87;

    // 0x1808344bd: imul rax, r14
    rax = v9671;

    // 0x1808344c1: add rax, rcx
    rax = t88;

    // 0x1808344fb: imul r9, r14
    r9 = v9719;

    // 0x180834502: lea rcx, [rax + rbp]
    rcx = t89;

    // 0x180834506: add rcx, -0x80
    rcx = t90;

    // 0x18083450a: neg rax
    rax = t91;

    // 0x18083450d: imul rax, r13
    rax = v9759;

    // 0x180834522: add rax, r8
    rax = t92;

    // 0x18083452f: add rcx, rax
    rcx = t93;

    // 0x180834532: imul rcx, rdx
    rcx = v9801;

    // 0x180834547: add rax, r8
    rax = t94;

    // 0x18083454a: sub rax, rcx
    rax = t95;

    // 0x180834557: add rdi, rax
    rdi = t96;

    // 0x18083455a: imul rdi, r14
    rdi = v9851;

    // 0x18083455e: add rdi, rcx
    rdi = t97;

    // 0x18083457e: mov rbx, rax
    rbx = v9873;

    // 0x1808345a2: add rcx, r8
    rcx = t98;

    // 0x1808345af: add r11, rcx
    r11 = t99;

    // 0x1808345bf: add rcx, r8
    rcx = t100;

    // 0x1808345c2: imul r11, rdx
    r11 = v9939;

    // 0x1808345c6: sub rcx, r11
    rcx = t101;

    // 0x1808345d3: add r15, rcx
    r15 = t102;

    // 0x1808345d6: imul r15, r14
    r15 = v9978;

    // 0x1808345da: add r15, r11
    r15 = t103;

    // 0x1808345ea: sub r10, r8
    r10 = t104;

    // 0x1808345f7: add rcx, r10
    rcx = t105;

    // 0x180834603: imul rcx, rdx
    rcx = v10017;

    // 0x180834614: mov r9, qword ptr [rbp - 0x40]
    r9 = v8656;

    // 0x180834618: sub r9, r12
    r9 = t106;

    // 0x18083461b: add r9, rdx
    r9 = t107;

    // 0x18083461e: sub r9, r8
    r9 = t108;

    // 0x180834621: sub r9, rcx
    r9 = t109;

    // 0x18083462e: add rdx, r9
    rdx = t110;

    // 0x180834631: add r8, r12
    r8 = t111;

    // 0x180834634: add r8, rcx
    r8 = t112;

    // 0x180834637: imul rdx, r13
    rdx = v10085;

    // 0x18083463b: add r8, rdx
    r8 = t113;

    // 0x180834642: lea rdx, [rdi + rbp]
    rdx = t114;

    // 0x180834646: add rdx, -0x80
    rdx = t115;

    // 0x18083464a: neg rdi
    rdi = t116;

    // 0x18083464d: imul rdi, r13
    rdi = v10142;

    // 0x180834658: imul rax, r14
    rax = v9912;

    // 0x180834673: lea rcx, [r15 + rbp]
    rcx = t117;

    // 0x180834677: add rcx, -0x80
    rcx = t118;

    // 0x18083467f: neg r15
    r15 = t119;

    // 0x180834682: imul r15, r13
    r15 = v10219;

    // 0x180834686: mov r9, rsi
    r9 = v8399;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    rsi = t120;

    // 0x1808346b7: and esi, 0x1fffffff
    rsi = t121;

    // 0x1808346bd: mov rcx, r12
    rcx = v9534;

    // 0x1808346c0: shr rcx, 0x1d
    rcx = t122;

    // 0x1808346ca: setb r8b
    r8 = t123;

    // 0x1808346ce: add ecx, r8d
    rcx = t124;

    // 0x1808346d1: mov r11, rcx
    r11 = v10329;

    // 0x1808346d4: shl r11, 0x1d
    r11 = t125;

    // 0x1808346d8: or rsi, r11
    rsi = t126;

    // 0x1808346db: mov r11, r12
    r11 = v9534;

    // 0x1808346de: mov r14, r12
    r14 = v9534;

    // 0x1808346e1: shr r11, 0x3a
    r11 = t127;

    // 0x1808346eb: sete cl
    rcx = t128;

    // 0x1808346ee: and r8b, cl
    r8 = t129;

    // 0x1808346f1: add r8b, r11b
    r8 = t130;

    // 0x1808346fe: and r10, rsi
    r10 = t131;

    // 0x180834701: movzx ecx, r8b
    rcx = t132;

    // 0x180834705: shl rcx, 0x3a
    rcx = t133;

    // 0x180834709: or r10, rcx
    r10 = t134;

    // 0x180834713: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8721;

    // 0x180834717: sub r10, rsi
    r10 = v10408;

    // 0x18083471a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8734;

    // 0x18083471e: sbb r14, rcx
    r14 = t135;

    // 0x180834728: imul r14, r13
    r14 = v10438;

    // 0x18083472c: imul r10, r13
    r10 = v10428;

    // 0x180834730: add r10, rsi
    r10 = v10461;

    // 0x18083473a: adc r14, rcx
    r14 = t136;

    // 0x180834752: mov r10, qword ptr [rbp - 0x98]
    r10 = v8775;

    // 0x180834759: mov rdi, r10
    rdi = v10516;

    // 0x18083475c: xor rdi, rsi
    rdi = v10514;

    // 0x180834763: mov rdx, rdi
    rdx = v10527;

    // 0x180834771: mov r8, rdi
    r8 = v10527;

    // 0x180834785: mov r12, r8
    r12 = v10584;

    // 0x180834792: mov r8, r10
    r8 = v10516;

    // 0x180834795: xor r8, rsi
    r8 = v10590;

    // 0x18083479c: mov rdx, r8
    rdx = v10601;

    // 0x1808347a3: mov rdi, r8
    rdi = v10601;

    // 0x1808347ad: shr rdi, cl
    rdi = v10618;

    // 0x1808347bd: mov r14, r10
    r14 = v10516;

    // 0x1808347c0: xor r14, r11
    r14 = v10641;

    // 0x1808347c7: mov rdx, r14
    rdx = v10652;

    // 0x1808347ce: mov r8, r14
    r8 = v10652;

    // 0x1808347f3: mov r11, r10
    r11 = v10516;

    // 0x1808347f6: xor r11, rsi
    r11 = v10707;

    // 0x1808347fd: mov rdx, r11
    rdx = v10718;

    // 0x180834804: mov r14, r11
    r14 = v10718;

    // 0x180834860: mov r14, r10
    r14 = v10516;

    // 0x180834863: xor r14, r11
    r14 = v10831;

    // 0x18083486a: mov rdx, r14
    rdx = v10842;

    // 0x180834871: mov r12, r14
    r12 = v10842;

    // 0x1808348a0: mov r13, rax
    r13 = v10907;

    // 0x1808348b1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8747;

    // 0x1808348b8: mov rdi, rbx
    rdi = v10929;

    // 0x1808348bb: xor rdi, r11
    rdi = v10927;

    // 0x1808348c2: mov rdx, rdi
    rdx = v10940;

    // 0x1808348d2: mov r8, rdi
    r8 = v10940;

    // 0x1808348ec: mov r12, rbx
    r12 = v10929;

    // 0x1808348ef: xor r12, r14
    r12 = v11000;

    // 0x1808348f6: mov rdx, r12
    rdx = v11011;

    // 0x1808348fd: mov rdi, r12
    rdi = v11011;

    // 0x180834922: mov r14, rbx
    r14 = v10929;

    // 0x180834925: xor r14, r11
    r14 = v11066;

    // 0x18083492c: mov rdx, r14
    rdx = v11077;

    // 0x180834933: mov r12, r14
    r12 = v11077;

    // 0x18083494d: mov r10, rcx
    r10 = v11112;

    // 0x180834979: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9397;

    // 0x18083498c: sub r8, rsi
    r8 = v11185;

    // 0x180834996: imul r8, rcx
    r8 = v11187;

    // 0x18083499a: mov rcx, r10
    rcx = v11119;

    // 0x1808349b1: mov r12, rbx
    r12 = v10929;

    // 0x1808349b4: xor r12, r14
    r12 = v11230;

    // 0x1808349bb: mov rdx, r12
    rdx = v11241;

    // 0x1808349c2: mov r13, r12
    r13 = v11241;

    // 0x1808349fb: mov r10, rdx
    r10 = v11318;

    // 0x180834a0c: mov r14, rbx
    r14 = v10929;

    // 0x180834a0f: xor r14, r11
    r14 = v11338;

    // 0x180834a16: mov rdx, r14
    rdx = v11349;

    // 0x180834a1d: mov r12, r14
    r12 = v11349;

    // 0x180834a3b: add r8, rsi
    r8 = v11208;

    // 0x180834a3e: mov rax, r12
    rax = v11393;

    // 0x180834a55: add rcx, r8
    rcx = v11411;

    // 0x180834a58: mov r13, rcx
    r13 = v11443;

    // 0x180834a65: mov rdi, rbx
    rdi = v10929;

    // 0x180834a68: xor rdi, r8
    rdi = v11453;

    // 0x180834a6f: mov rdx, rdi
    rdx = v11464;

    // 0x180834a76: mov r10, qword ptr [rbp - 0x58]
    r10 = v10231;

    // 0x180834a81: mov r12, rdi
    r12 = v11464;

    // 0x180834a9b: mov r14, rbx
    r14 = v10929;

    // 0x180834a9e: mov rsi, rbx
    rsi = v10929;

    // 0x180834aa1: xor r14, r11
    r14 = v11523;

    // 0x180834aa8: mov rdx, r14
    rdx = v11536;

    // 0x180834aaf: mov rdi, r14
    rdi = v11536;

    // 0x180834ab9: shr rdi, cl
    rdi = v11553;

    // 0x180834ac7: mov rdx, r10
    rdx = v11477;

    // 0x180834ad4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9491;

    // 0x180834aeb: mov r10, r13
    r10 = v11451;

    // 0x180834af9: imul rdx, rcx
    rdx = v11612;

    // 0x180834b14: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10233;

    // 0x180834b18: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10276;

    // 0x180834b34: mov r12, rsi
    r12 = v11527;

    // 0x180834b37: xor r12, r11
    r12 = v11693;

    // 0x180834b3e: mov rdx, r12
    rdx = v11704;

    // 0x180834b45: mov r13, r12
    r13 = v11704;

    // 0x180834b4f: shr r13, cl
    r13 = v11721;

    // 0x180834b52: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10200;

    // 0x180834b76: movsd xmm0, qword ptr [rbp - 0xb8]
    zmm0 = t137;

    // 0x180834b7e: movsd xmm1, qword ptr [rbp - 0xc0]
    zmm1 = t138;

    // 0x180834b86: movlhps xmm1, xmm0
    zmm1 = t139;

    // 0x180834b96: mov r11, rsi
    r11 = v11527;

    // 0x180834b99: xor r11, r9
    r11 = v11799;

    // 0x180834ba0: mov rdx, r11
    rdx = v11810;

    // 0x180834ba7: mov r12, r11
    r12 = v11810;

    // 0x180834bbe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10113;

    // 0x180834be7: mov rbx, rcx
    rbx = v11898;

    // 0x180834bf4: mov r11, rsi
    r11 = v11527;

    // 0x180834bf7: xor r11, r9
    r11 = v11907;

    // 0x180834bfe: mov rdx, r11
    rdx = v11918;

    // 0x180834c05: mov r13, r11
    r13 = v11918;

    // 0x180834c15: mov r14, rbx
    r14 = v11951;

    // 0x180834c26: mov rax, r13
    rax = v11982;

    // 0x180834c2c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11646;

    // 0x180834c4a: mov r9, rsi
    r9 = v11527;

    // 0x180834c4d: xor r9, r8
    r9 = v12019;

    // 0x180834c54: mov rdx, r9
    rdx = v12030;

    // 0x180834c5b: mov r10, qword ptr [rbp - 0x58]
    r10 = v10231;

    // 0x180834c66: mov rdi, r9
    rdi = v12030;

    // 0x180834c84: mov r9, rsi
    r9 = v11527;

    // 0x180834c87: xor r9, r8
    r9 = v12093;

    // 0x180834c8e: mov rdx, r9
    rdx = v12104;

    // 0x180834c95: mov r11, r9
    r11 = v12104;

    // 0x180834cc3: mov r9, rsi
    r9 = v11527;

    // 0x180834cc6: xor r9, r8
    r9 = v12164;

    // 0x180834ccd: mov rdx, r9
    rdx = v12175;

    // 0x180834cd4: mov r11, r9
    r11 = v12175;

    // 0x180834cff: mov r10, qword ptr [rbp - 0x90]
    r10 = v8835;

    // 0x180834d09: lea r8, [rbx + r15]
    r8 = v11999;

    // 0x180834d25: imul r9, rdx
    r9 = v12262;

    // 0x180834d3a: mov r12, rsi
    r12 = v11527;

    // 0x180834d3d: mov rbx, rsi
    rbx = v11527;

    // 0x180834d40: xor r12, r14
    r12 = v12296;

    // 0x180834d47: mov rsi, r12
    rsi = v12309;

    // 0x180834d4e: mov rdx, r12
    rdx = v12309;

    // 0x180834d83: mov r12, rdx
    r12 = v12383;

    // 0x180834d90: mov r10, rbx
    r10 = v12300;

    // 0x180834d93: xor r10, rsi
    r10 = v12392;

    // 0x180834d9a: mov rdx, r10
    rdx = v12403;

    // 0x180834da1: mov r11, r10
    r11 = v12403;

    // 0x180834dc0: sub r11, r15
    r11 = v12462;

    // 0x180834dea: mov rdx, r12
    rdx = v12390;

    // 0x180834df5: add rax, rcx
    rax = v12514;

    // 0x180834e07: or rsi, qword ptr [rbp - 0xa0]
    rsi = v8557;

    // 0x180834e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v8517;

    // 0x180834e15: mov r12, qword ptr [rbp - 0x60]
    r12 = v8333;

    // 0x180834e19: sub rax, r12
    rax = t140;

    // 0x180834e1c: or rdx, qword ptr [rbp - 0x18]
    rdx = v12270;

    // 0x180834e20: mov r14, qword ptr [rbp - 0x28]
    r14 = v11951;

    // 0x180834e24: or rsi, r14
    rsi = v12604;

    // 0x180834e27: or rsi, rdx
    rsi = v12597;

    // 0x180834e2a: imul rsi, rax
    rsi = v12589;

    // 0x180834e2e: add rsi, qword ptr [rbp - 0x110]
    rsi = t141;

    // 0x180834e35: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8617;

    // 0x180834e3c: mov rax, qword ptr [rbp - 0x68]
    rax = v8682;

    // 0x180834e40: sub rax, rcx
    rax = t142;

    // 0x180834e43: mov r8, qword ptr [rbp - 0x40]
    r8 = v11318;

    // 0x180834e47: or r8, qword ptr [rbp - 0x50]
    r8 = v11195;

    // 0x180834e4b: mov rdi, r8
    rdi = v12646;

    // 0x180834e4e: imul rdi, rax
    rdi = v12636;

    // 0x180834e52: sub rbx, rcx
    rbx = t143;

    // 0x180834e55: sub rbx, rdi
    rbx = t144;

    // 0x180834e58: mov r15, qword ptr [rbp - 0x38]
    r15 = v11633;

    // 0x180834e5c: imul rbx, r15
    rbx = v12667;

    // 0x180834e60: add rbx, rdi
    rbx = t145;

    // 0x180834e63: add rcx, rbx
    rcx = t146;

    // 0x180834e66: sub rax, rbx
    rax = t147;

    // 0x180834e69: neg rbx
    rbx = t148;

    // 0x180834e70: add rcx, rbx
    rcx = v12689;

    // 0x180834e73: sub rax, rbx
    rax = v12697;

    // 0x180834e76: imul rax, rdx
    rax = v12725;

    // 0x180834e7a: add rax, rcx
    rax = t149;

    // 0x180834e8b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10231;

    // 0x180834e92: mov rax, qword ptr [rbp - 0x128]
    rax = v8630;

    // 0x180834e99: sub rdi, rax
    rdi = t150;

    // 0x180834ea6: add r9, rdi
    r9 = t151;

    // 0x180834ea9: imul r9, r8
    r9 = v12779;

    // 0x180834eba: add rax, r9
    rax = t152;

    // 0x180834ebd: sub r10, rax
    r10 = t153;

    // 0x180834eca: add rdi, r10
    rdi = t154;

    // 0x180834ecd: imul rdi, r15
    rdi = v12818;

    // 0x180834ed1: add r9, rdi
    r9 = t155;

    // 0x180834ed4: neg r9
    r9 = t156;

    // 0x180834ee8: sub r10, rax
    r10 = t157;

    // 0x180834eeb: sub r10, rdi
    r10 = t158;

    // 0x180834eee: sub r10, r9
    r10 = v12867;

    // 0x180834efb: add r11, r10
    r11 = t159;

    // 0x180834efe: add rdi, rax
    rdi = t160;

    // 0x180834f01: add rdi, r9
    rdi = v12893;

    // 0x180834f04: imul r11, rdx
    r11 = v12885;

    // 0x180834f08: add rdi, r11
    rdi = t161;

    // 0x180834f15: mov rax, qword ptr [rbp - 0x98]
    rax = v8775;

    // 0x180834f2e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8669;

    // 0x180834f35: add rcx, r10
    rcx = v12935;

    // 0x180834f45: add r11, r10
    r11 = v12947;

    // 0x180834f48: or r8, qword ptr [rbp - 0x48]
    r8 = v12646;

    // 0x180834f4c: imul r8, rcx
    r8 = v12937;

    // 0x180834f50: sub r11, r8
    r11 = t162;

    // 0x180834f5d: add r10, r11
    r10 = t163;

    // 0x180834f60: add r9, r8
    r9 = v12969;

    // 0x180834f63: sub rcx, r8
    rcx = t164;

    // 0x180834f66: imul r10, r15
    r10 = v12983;

    // 0x180834f6a: add r9, r10
    r9 = t165;

    // 0x180834f6d: sub rcx, r10
    rcx = t166;

    // 0x180834f70: mov r15, qword ptr [rbp - 0xf8]
    r15 = v10408;

    // 0x180834f77: mov r8, r15
    r8 = v13027;

    // 0x180834f7a: mov rax, r12
    rax = v12587;

    // 0x180834f7d: sub r8, r12
    r8 = t167;

    // 0x180834f80: imul r8, rdx
    r8 = v13033;

    // 0x180834f84: or rdx, r14
    rdx = v12597;

    // 0x180834f87: mov r12, rcx
    r12 = v13019;

    // 0x180834f8a: imul r12, rdx
    r12 = v13052;

    // 0x180834f8e: add r12, r9
    r12 = t168;

    // 0x180834f91: add r8, rax
    r8 = t169;

    // 0x180834f94: mov r10, qword ptr [rbp - 0x140]
    r10 = v8708;

    // 0x180834f9b: sub r15, r10
    r15 = v13027;

    // 0x180834f9e: mov r9, rax
    r9 = v13031;

    // 0x180834fa1: mov rax, qword ptr [rbp - 0x148]
    rax = v8695;

    // 0x180834fa8: sbb r9, rax
    r9 = t170;

    // 0x180834fab: mov r11, qword ptr [rbp - 0x90]
    r11 = v8835;

    // 0x180834fb9: imul r9, r11
    r9 = v13088;

    // 0x180834fbd: imul r15, r11
    r15 = v13076;

    // 0x180834fc1: mov rbx, r11
    rbx = v13105;

    // 0x180834fc4: add r15, r10
    r15 = v13116;

    // 0x180834fc7: mov r11, r15
    r11 = v13122;

    // 0x180834fca: adc r9, rax
    r9 = t171;

    // 0x180834fcd: mov rax, qword ptr [rbp - 0x88]
    rax = v8747;

    // 0x180834fe8: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11294;

    // 0x180834ff6: mov cl, byte ptr [rbp - 1]
    rcx = t172;

    // 0x180834ff9: mov rax, qword ptr [rbp - 0x20]
    rax = v12558;

    // 0x180835006: mov r15, qword ptr [rbp - 0x138]
    r15 = v7454;

    // 0x18083500d: mov r14, qword ptr [rbp - 0x30]
    r14 = v12539;

    // 0x180835018: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12737;

    // 0x180835043: setne sil
    rsi = t173;

    // 0x180835047: or sil, cl
    rsi = t173;

    // 0x18083504a: and sil, al
    rsi = t174;

    // 0x180835051: mov r11, qword ptr [rbp - 0x38]
    r11 = v11633;

    // 0x180835055: or rcx, r11
    rcx = v13299;

    // 0x180835058: or rcx, rdx
    rcx = v13301;

    // 0x18083505b: imul rcx, r10
    rcx = v13152;

    // 0x18083506f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8333;

    // 0x180835073: mov rsi, qword ptr [rbp - 0x150]
    rsi = v8762;

    // 0x18083507a: sub rdx, rsi
    rdx = v13345;

    // 0x18083507d: mov rax, qword ptr [rbp - 0x158]
    rax = v8749;

    // 0x180835084: sbb rcx, rax
    rcx = t175;

    // 0x180835087: imul rcx, rbx
    rcx = v13359;

    // 0x18083508b: imul rdx, rbx
    rdx = v13349;

    // 0x18083508f: add rdx, rsi
    rdx = v13371;

    // 0x180835092: adc rcx, rax
    rcx = t176;

    // 0x1808350b4: mov rax, qword ptr [rbp - 0x48]
    rax = v10907;

    // 0x1808350bc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11393;

    // 0x1808350c3: sub rsi, rcx
    rsi = v13429;

    // 0x1808350d3: mov r9, qword ptr [rbp - 0x40]
    r9 = v11318;

    // 0x1808350db: sub r13, rcx
    r13 = v11982;

    // 0x1808350de: sub r13, rdx
    r13 = v13455;

    // 0x1808350ee: add rcx, qword ptr [rbp - 0xa8]
    rcx = v8591;

    // 0x1808350f5: add rcx, rdx
    rcx = v13481;

    // 0x180835105: mov r10, qword ptr [rbp - 0x28]
    r10 = v11951;

    // 0x18083510d: add rdx, rsi
    rdx = v13499;

    // 0x180835125: add rdx, qword ptr [rbp - 0x160]
    rdx = v8604;

    // 0x180835144: add rcx, rsi
    rcx = v13552;

    // 0x180835147: imul rcx, qword ptr [rbp - 0x50]
    rcx = v13554;

    // 0x180835161: sub rsi, r8
    rsi = v13566;

    // 0x180835171: imul r9, r11
    r9 = v13592;

    // 0x18083517f: sub rsi, rdi
    rsi = v13604;

    // 0x18083518f: imul r10, qword ptr [rbp - 0x18]
    r10 = v13634;

    // 0x1808351ac: add rcx, r8
    rcx = v13668;

    // 0x1808351b2: add rcx, rdi
    rcx = v13684;

    // 0x1808351b8: add rcx, r11
    rcx = v13700;

    // 0x1808351cb: mov r12, r15
    r12 = v13187;

    // 0x1808351d5: pop rbp
    rbp = v8306;

    // 0x1803b01b1: mov rsp, r12
    rsp = v13734;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12624;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13213;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12913;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13066;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13058;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = t177;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13319;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t178;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v13778;

    // 0x180185aa0: mov rbx, rcx
    rbx = v13776;

    // 0x180185aad: mov rdx, rcx
    rdx = v13776;

    // 0x180185ab0: imul rdx, rax
    rdx = t179;

    // 0x180185ab4: mov r15, rdx
    r15 = v13930;

    // 0x180185ab7: shr r15, 0x20
    r15 = t180;

    // 0x180185abb: mov rcx, rdx
    rcx = v13930;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t181;

    // 0x180185ac2: shr r15, cl
    r15 = t182;

    // 0x180185ac5: xor r15, rdx
    r15 = t183;

    // 0x180185ac8: imul r15, rax
    r15 = t184;

    // 0x180185acc: xor r15, rbx
    r15 = t185;

    // 0x180185ad9: imul rax, r15
    rax = t186;

    // 0x180185ae4: neg rax
    rax = t187;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t188;

    // 0x180185b00: neg rax
    rax = t189;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t190;

    // 0x180185b1c: neg rax
    rax = t191;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t192;

    // 0x180185b38: neg rax
    rax = t193;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t194;

    // 0x180185b57: xor r8, rbx
    r8 = t195;

    // 0x180185b5a: xor r8, rax
    r8 = t196;

    // 0x180185b67: imul rax, r15
    rax = t197;

    // 0x180185b72: sub r9, rax
    r9 = t198;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee7f = t206;
    *(uint8_t*)0x7fff001fee7e = t207;
    *(uint8_t*)0x7fff001fee7d = t208;
    *(uint8_t*)0x7fff001fee7c = t209;
    *(uint8_t*)0x7fff001fee7b = t210;
    *(uint8_t*)0x7fff001fee7a = t211;
    *(uint8_t*)0x7fff001fee79 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t227;
    *(uint8_t*)0x7fff001feec6 = t228;
    *(uint8_t*)0x7fff001feec5 = t229;
    *(uint8_t*)0x7fff001feec4 = t230;
    *(uint8_t*)0x7fff001feec3 = t231;
    *(uint8_t*)0x7fff001feec2 = t232;
    *(uint8_t*)0x7fff001feec1 = t233;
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
    *(uint8_t*)0x7fff001feee7 = t234;
    *(uint8_t*)0x7fff001feee6 = t235;
    *(uint8_t*)0x7fff001feee5 = t236;
    *(uint8_t*)0x7fff001feee4 = t237;
    *(uint8_t*)0x7fff001feee3 = t238;
    *(uint8_t*)0x7fff001feee2 = t239;
    *(uint8_t*)0x7fff001feee1 = t240;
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
    *(uint8_t*)0x7fff001feeff = t241;
    *(uint8_t*)0x7fff001feefe = t242;
    *(uint8_t*)0x7fff001feefd = t243;
    *(uint8_t*)0x7fff001feefc = t244;
    *(uint8_t*)0x7fff001feefb = t245;
    *(uint8_t*)0x7fff001feefa = t246;
    *(uint8_t*)0x7fff001feef9 = t247;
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
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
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
    *(uint8_t*)0x7fff001fef37 = t255;
    *(uint8_t*)0x7fff001fef36 = t256;
    *(uint8_t*)0x7fff001fef35 = t257;
    *(uint8_t*)0x7fff001fef34 = t258;
    *(uint8_t*)0x7fff001fef33 = t259;
    *(uint8_t*)0x7fff001fef32 = t260;
    *(uint8_t*)0x7fff001fef31 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef7f = t269;
    *(uint8_t*)0x7fff001fef7e = t270;
    *(uint8_t*)0x7fff001fef7d = t271;
    *(uint8_t*)0x7fff001fef7c = t272;
    *(uint8_t*)0x7fff001fef7b = t273;
    *(uint8_t*)0x7fff001fef7a = t274;
    *(uint8_t*)0x7fff001fef79 = t275;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t276;
    *(uint8_t*)0x7fff001fefbe = t277;
    *(uint8_t*)0x7fff001fefbd = t278;
    *(uint8_t*)0x7fff001fefbc = t279;
    *(uint8_t*)0x7fff001fefbb = t280;
    *(uint8_t*)0x7fff001fefba = t281;
    *(uint8_t*)0x7fff001fefb9 = t282;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d8abd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181787161: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181787172: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811bcf89: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811bcfa9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1811bcfc1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc0ddefad98122f2c;

    // 0x1811bcfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2836;

    // 0x1811bcfd9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9b490972bc25f7c;

    // 0x1811bcfe0: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2866;

    // 0x1811bcfee: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9b490972bc25f7b;

    // 0x1811bcffb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1811bd018: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2924;

    // 0x1811bd029: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v2945;

    // 0x1811bd033: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2817;

    // 0x1811bd044: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x1811bd056: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t283;
    *(uint8_t*)0x7fff001fecfe = t284;
    *(uint8_t*)0x7fff001fecfd = t285;
    *(uint8_t*)0x7fff001fecfc = t286;
    *(uint8_t*)0x7fff001fecfb = t287;
    *(uint8_t*)0x7fff001fecfa = t288;
    *(uint8_t*)0x7fff001fecf9 = t289;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1811bd070: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3024;

    // 0x1811bd07b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3044;

    // 0x1811bd08c: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc300149cdbe84b33;

    // 0x1811bd1ad: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3162;

    // 0x1811bd1b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3430;

    // 0x1811bd1c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t290;
    *(uint8_t*)0x7fff001fed3e = t291;
    *(uint8_t*)0x7fff001fed3d = t292;
    *(uint8_t*)0x7fff001fed3c = t293;
    *(uint8_t*)0x7fff001fed3b = t294;
    *(uint8_t*)0x7fff001fed3a = t295;
    *(uint8_t*)0x7fff001fed39 = t296;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x1811bd1cd: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3456;

    // 0x1811bd1d8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t297;
    *(uint8_t*)0x7fff001fed2e = t298;
    *(uint8_t*)0x7fff001fed2d = t299;
    *(uint8_t*)0x7fff001fed2c = t300;
    *(uint8_t*)0x7fff001fed2b = t301;
    *(uint8_t*)0x7fff001fed2a = t302;
    *(uint8_t*)0x7fff001fed29 = t303;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x1811bd1e6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t304;
    *(uint8_t*)0x7fff001fedae = t305;
    *(uint8_t*)0x7fff001fedad = t306;
    *(uint8_t*)0x7fff001fedac = t307;
    *(uint8_t*)0x7fff001fedab = t308;
    *(uint8_t*)0x7fff001fedaa = t309;
    *(uint8_t*)0x7fff001feda9 = t310;
    *(uint64_t*)0x7fff001feda8 = v3482;

    // 0x1811bd1f4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v3495;

    // 0x1811bd202: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t318;
    *(uint8_t*)0x7fff001fed36 = t319;
    *(uint8_t*)0x7fff001fed35 = t320;
    *(uint8_t*)0x7fff001fed34 = t321;
    *(uint8_t*)0x7fff001fed33 = t322;
    *(uint8_t*)0x7fff001fed32 = t323;
    *(uint8_t*)0x7fff001fed31 = t324;
    *(uint64_t*)0x7fff001fed30 = v3508;

    // 0x1811bd210: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3521;

    // 0x1811bd21e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3534;

    // 0x1811bd22c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3547;

    // 0x1811bd237: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3560;

    // 0x1811bd249: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3575;

    // 0x1811bd257: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3588;

    // 0x1811bd25e: mov qword ptr [r13 + rsi], rsi
    *(uint64_t*)0x7fff001fed60 = v3020;

    // 0x1811bd275: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3616;

    // 0x1811bd286: cmp qword ptr [rbp - 0x30], rcx
    *(bytes<0>*)<sym> = 0x206a8020a36c7d8;

    // 0x1811bd2a2: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x1811bd2c3: cmp rax, rdx
    *(bytes<0>*)<sym> = v3705;

    // 0x1811bd2c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x1811bd30f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed67 = t325;
    *(uint8_t*)0x7fff001fed66 = t326;
    *(uint8_t*)0x7fff001fed65 = t327;
    *(uint8_t*)0x7fff001fed64 = t328;
    *(uint8_t*)0x7fff001fed63 = t329;
    *(uint8_t*)0x7fff001fed62 = t330;
    *(uint8_t*)0x7fff001fed61 = t331;
    *(uint64_t*)0x7fff001fed60 = v3845;

    // 0x1811bd333: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3906;

    // 0x1811bd33a: cmp r12, r13
    *(bytes<0>*)<sym> = v3919;

    // 0x1811bd373: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd38f: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd405: mov qword ptr [rax + r11], rsi
    *(uint64_t*)0x7fff001fed60 = v4205;

    // 0x1811bd410: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3991;

    // 0x1811bd427: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd483: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd4cb: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4472;

    // 0x1811bd4f4: mov word ptr [rax + r10], cx
    *(uint16_t*)0x7fff001fed60 = 0x59cb;

    // 0x1811bd500: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4547;

    // 0x1811bd5c7: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4789;

    // 0x1811bd5f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t332;
    *(uint8_t*)0x7fff001fedf6 = t333;
    *(uint8_t*)0x7fff001fedf5 = t334;
    *(uint8_t*)0x7fff001fedf4 = t335;
    *(uint8_t*)0x7fff001fedf3 = t336;
    *(uint8_t*)0x7fff001fedf2 = t337;
    *(uint8_t*)0x7fff001fedf1 = t338;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x1811bd61b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4902;

    // 0x1811bd623: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4921;

    // 0x1811bd627: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1811bd64e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x1811bd655: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x1811bd67f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t339;
    *(uint8_t*)0x7fff001fee2e = t340;
    *(uint8_t*)0x7fff001fee2d = t341;
    *(uint8_t*)0x7fff001fee2c = t342;
    *(uint8_t*)0x7fff001fee2b = t343;
    *(uint8_t*)0x7fff001fee2a = t344;
    *(uint8_t*)0x7fff001fee29 = t345;
    *(uint64_t*)0x7fff001fee28 = v5046;

    // 0x1811bd69d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5076;

    // 0x1811bd6d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x1811bd713: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x1811bd82f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5511;

    // 0x1811bd837: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5526;

    // 0x1811bd83f: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5541;

    // 0x1811bd84a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5556;

    // 0x1811bd860: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x2b466a56;

    // 0x1811bd8ad: cmp r13, rax
    *(bytes<0>*)<sym> = 0x62956dde70cb1cf0;

    // 0x1811bd8ec: mov qword ptr [rdx + r10], rcx
    *(uint64_t*)0x7fff001fed60 = v5757;

    // 0x1811bd8f3: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v5772;

    // 0x1811bd943: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x1811bd967: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x939a432f3455c594;

    // 0x1811bd96f: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811bd9b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x61136b46136c9e35;

    // 0x1811bd9c8: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811bda01: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x10;

    // 0x1811bda25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xca8466f9f6b6bb6c;

    // 0x1811bda2d: mov dword ptr [rbp - 0xac], edx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1811bda6a: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed60 = v6208;

    // 0x1811bda78: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x1811bda98: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6282;

    // 0x1811bdb2f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x1811bdb49: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66962edfe1f2053c;

    // 0x1811bdb52: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811bdb85: mov qword ptr [rdx + r15], rcx
    *(uint64_t*)0x7fff001fed60 = v6566;

    // 0x1811bdb9f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe792491367816ca9;

    // 0x1811bdba8: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6616;

    // 0x1811bdbf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x821a061a8e43b0c5;

    // 0x1811bdbf9: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1811bdc2f: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed60 = v6779;

    // 0x1811bdc40: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v6466;

    // 0x1811bdc4d: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v6485;

    // 0x1811bdd24: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7080;

    // 0x1811bdd4d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7133;

    // 0x1811bdd9e: mov dword ptr [rcx + r13], r8d
    *(uint32_t*)0x7fff001fed60 = 0x2b466a56;

    // 0x1811bddbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd17905c44a3be939;

    // 0x1811bde68: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x1811bde6c: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t346;
    *(uint8_t*)0x7fff001fee7e = t347;
    *(uint8_t*)0x7fff001fee7d = t348;
    *(uint8_t*)0x7fff001fee7c = t349;
    *(uint8_t*)0x7fff001fee7b = t350;
    *(uint8_t*)0x7fff001fee7a = t351;
    *(uint8_t*)0x7fff001fee79 = t352;
    *(uint64_t*)0x7fff001fee78 = v7446;

    // 0x1811bdec7: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t353;
    *(uint8_t*)0x7fff001feebe = t354;
    *(uint8_t*)0x7fff001feebd = t355;
    *(uint8_t*)0x7fff001feebc = t356;
    *(uint8_t*)0x7fff001feebb = t357;
    *(uint8_t*)0x7fff001feeba = t358;
    *(uint8_t*)0x7fff001feeb9 = t359;
    *(uint64_t*)0x7fff001feeb8 = v7568;

    // 0x1811bdf06: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t360;
    *(uint8_t*)0x7fff001feec6 = t361;
    *(uint8_t*)0x7fff001feec5 = t362;
    *(uint8_t*)0x7fff001feec4 = t363;
    *(uint8_t*)0x7fff001feec3 = t364;
    *(uint8_t*)0x7fff001feec2 = t365;
    *(uint8_t*)0x7fff001feec1 = t366;
    *(uint64_t*)0x7fff001feec0 = v7635;

    // 0x1811bdf39: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t367;
    *(uint8_t*)0x7fff001fef0e = t368;
    *(uint8_t*)0x7fff001fef0d = t369;
    *(uint8_t*)0x7fff001fef0c = t370;
    *(uint8_t*)0x7fff001fef0b = t371;
    *(uint8_t*)0x7fff001fef0a = t372;
    *(uint8_t*)0x7fff001fef09 = t373;
    *(uint64_t*)0x7fff001fef08 = v7687;

    // 0x1811bdfb3: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v7869;

    // 0x1811bdfbb: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v7861;

    // 0x1811be002: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7929;

    // 0x1811be00a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7978;

    // 0x1811be012: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7970;

    // 0x1811be058: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8067;

    // 0x180834016: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v8306;

    // 0x180834033: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t381;
    *(uint8_t*)0x7fff001fedd6 = t382;
    *(uint8_t*)0x7fff001fedd5 = t383;
    *(uint8_t*)0x7fff001fedd4 = t384;
    *(uint8_t*)0x7fff001fedd3 = t385;
    *(uint8_t*)0x7fff001fedd2 = t386;
    *(uint8_t*)0x7fff001fedd1 = t387;
    *(uint64_t*)0x7fff001fedd0 = v8333;

    // 0x180834048: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t388;

    // 0x18083404c: adc r11d, 0
    *(bytes<0>*)<sym> = t389;

    // 0x180834069: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc2df979dc9da0105;

    // 0x18083406c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18083407c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc2df979dc9da0106;

    // 0x18083409e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8452;

    // 0x1808340d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t390;
    *(uint8_t*)0x7fff001fed16 = t391;
    *(uint8_t*)0x7fff001fed15 = t392;
    *(uint8_t*)0x7fff001fed14 = t393;
    *(uint8_t*)0x7fff001fed13 = t394;
    *(uint8_t*)0x7fff001fed12 = t395;
    *(uint8_t*)0x7fff001fed11 = t396;
    *(uint64_t*)0x7fff001fed10 = v8517;

    // 0x1808340ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88a07945e6525e3d;

    // 0x1808340f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8557;

    // 0x180834107: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x88a07945e6525e3e;

    // 0x18083411a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0x91;
    *(uint8_t*)0x7fff001fed8c = 0xe5;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x6d;
    *(uint64_t*)0x7fff001fed88 = v8591;

    // 0x180834126: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v8604;

    // 0x180834132: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t397;
    *(uint8_t*)0x7fff001fed1e = t398;
    *(uint8_t*)0x7fff001fed1d = t399;
    *(uint8_t*)0x7fff001fed1c = t400;
    *(uint8_t*)0x7fff001fed1b = t401;
    *(uint8_t*)0x7fff001fed1a = t402;
    *(uint8_t*)0x7fff001fed19 = t403;
    *(uint64_t*)0x7fff001fed18 = v8617;

    // 0x180834141: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t404;
    *(uint8_t*)0x7fff001fed0e = t405;
    *(uint8_t*)0x7fff001fed0d = t406;
    *(uint8_t*)0x7fff001fed0c = t407;
    *(uint8_t*)0x7fff001fed0b = t408;
    *(uint8_t*)0x7fff001fed0a = t409;
    *(uint8_t*)0x7fff001fed09 = t410;
    *(uint64_t*)0x7fff001fed08 = v8630;

    // 0x180834150: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v8643;

    // 0x18083415c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8656;

    // 0x180834168: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t418;
    *(uint8_t*)0x7fff001fed06 = t419;
    *(uint8_t*)0x7fff001fed05 = t420;
    *(uint8_t*)0x7fff001fed04 = t421;
    *(uint8_t*)0x7fff001fed03 = t422;
    *(uint8_t*)0x7fff001fed02 = t423;
    *(uint8_t*)0x7fff001fed01 = t424;
    *(uint64_t*)0x7fff001fed00 = v8669;

    // 0x180834177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t425;
    *(uint8_t*)0x7fff001fedce = t426;
    *(uint8_t*)0x7fff001fedcd = t427;
    *(uint8_t*)0x7fff001fedcc = t428;
    *(uint8_t*)0x7fff001fedcb = t429;
    *(uint8_t*)0x7fff001fedca = t430;
    *(uint8_t*)0x7fff001fedc9 = t431;
    *(uint64_t*)0x7fff001fedc8 = v8682;

    // 0x180834183: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8695;

    // 0x180834192: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8708;

    // 0x1808341a1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8721;

    // 0x1808341ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8734;

    // 0x1808341c1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8749;

    // 0x1808341d0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8762;

    // 0x1808341db: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8775;

    // 0x1808341ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xd956db90afd0018;

    // 0x180834249: mov qword ptr [r11 + rbx], r14
    *(uint64_t*)0x7fff001fedb0 = v8880;

    // 0x180834280: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v7454;

    // 0x180834293: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808342ab: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808342ea: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8747;

    // 0x18083431c: mov qword ptr [rbx + r15], r11
    *(uint64_t*)0x7fff001fedb0 = v9173;

    // 0x1808343ab: mov qword ptr [r11 + rax], rbx
    *(uint64_t*)0x7fff001fedb0 = v9325;

    // 0x180834444: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fedb7 = t432;
    *(uint8_t*)0x7fff001fedb6 = t433;
    *(uint8_t*)0x7fff001fedb5 = t434;
    *(uint8_t*)0x7fff001fedb4 = t435;
    *(uint8_t*)0x7fff001fedb3 = t436;
    *(uint8_t*)0x7fff001fedb2 = t437;
    *(uint8_t*)0x7fff001fedb1 = t438;
    *(uint64_t*)0x7fff001fedb0 = v9493;

    // 0x180834471: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t439;
    *(uint8_t*)0x7fff001fed26 = t440;
    *(uint8_t*)0x7fff001fed25 = t441;
    *(uint8_t*)0x7fff001fed24 = t442;
    *(uint8_t*)0x7fff001fed23 = t443;
    *(uint8_t*)0x7fff001fed22 = t444;
    *(uint8_t*)0x7fff001fed21 = t445;
    *(uint64_t*)0x7fff001fed20 = v9575;

    // 0x180834478: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180834511: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fedb0 = v9741;

    // 0x180834536: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9397;

    // 0x180834581: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfe;
    *(uint8_t*)0x7fff001fed36 = 0xaa;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x30;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0x16;
    *(uint8_t*)0x7fff001fed31 = 0x16;
    *(uint64_t*)0x7fff001fed30 = v9873;

    // 0x18083463e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t446;
    *(uint8_t*)0x7fff001fee1e = t447;
    *(uint8_t*)0x7fff001fee1d = t448;
    *(uint8_t*)0x7fff001fee1c = t449;
    *(uint8_t*)0x7fff001fee1b = t450;
    *(uint8_t*)0x7fff001fee1a = t451;
    *(uint8_t*)0x7fff001fee19 = t452;
    *(uint64_t*)0x7fff001fee18 = v10113;

    // 0x180834651: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9491;

    // 0x180834669: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xe1;
    *(uint8_t*)0x7fff001fed2e = 0xab;
    *(uint8_t*)0x7fff001fed2d = 0x92;
    *(uint8_t*)0x7fff001fed2c = 0x8e;
    *(uint8_t*)0x7fff001fed2b = 0x20;
    *(uint8_t*)0x7fff001fed2a = 0xf4;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v10171;

    // 0x18083467b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v10200;

    // 0x18083468f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10233;

    // 0x1808346ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x24;
    *(uint8_t*)0x7fff001fed81 = 0x1e;
    *(uint64_t*)0x7fff001fed80 = v10276;

    // 0x1808346b2: lea esi, [r12 + 0x10]
    *(bytes<0>*)<sym> = t460;

    // 0x1808346b7: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t461;

    // 0x1808346c7: cmp esi, 0x10
    *(bytes<0>*)<sym> = t462;

    // 0x1808346ce: add ecx, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1808346e5: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t464;

    // 0x180834701: movzx ecx, r8b
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x18083470c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t467;
    *(uint8_t*)0x7fff001fed3e = t468;
    *(uint8_t*)0x7fff001fed3d = t469;
    *(uint8_t*)0x7fff001fed3c = t470;
    *(uint8_t*)0x7fff001fed3b = t471;
    *(uint8_t*)0x7fff001fed3a = t472;
    *(uint8_t*)0x7fff001fed39 = t473;
    *(uint64_t*)0x7fff001fed38 = v10408;

    // 0x180834721: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8835;

    // 0x180834733: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t474;
    *(uint8_t*)0x7fff001fed76 = t475;
    *(uint8_t*)0x7fff001fed75 = t476;
    *(uint8_t*)0x7fff001fed74 = t477;
    *(uint8_t*)0x7fff001fed73 = t478;
    *(uint8_t*)0x7fff001fed72 = t479;
    *(uint8_t*)0x7fff001fed71 = t480;
    *(uint64_t*)0x7fff001fed70 = v10465;

    // 0x18083473d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v10484;

    // 0x180834744: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fedb7 = 0x88;
    *(uint8_t*)0x7fff001fedb6 = 0xac;
    *(uint8_t*)0x7fff001fedb5 = 0xf3;
    *(uint8_t*)0x7fff001fedb4 = 0x1b;
    *(uint64_t*)0x7fff001fedb0 = v10190;

    // 0x180834838: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0xc1;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0x40;
    *(uint8_t*)0x7fff001fed43 = 0x97;
    *(uint8_t*)0x7fff001fed42 = 0x1a;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v10787;

    // 0x180834892: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3de15f790239e37a;

    // 0x1808348a3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10907;

    // 0x1808348c9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xf4;
    *(uint8_t*)0x7fff001fedde = 0x1;
    *(uint8_t*)0x7fff001feddd = 0xdd;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0x97;
    *(uint8_t*)0x7fff001fedd9 = 0xb3;
    *(uint64_t*)0x7fff001fedd8 = v10231;

    // 0x180834950: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x60;
    *(uint8_t*)0x7fff001fed4e = 0x1a;
    *(uint8_t*)0x7fff001fed4d = 0x45;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0x43;
    *(uint8_t*)0x7fff001fed4a = 0xe9;
    *(uint8_t*)0x7fff001fed49 = 0x14;
    *(uint64_t*)0x7fff001fed48 = v11112;

    // 0x18083496e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0x2d;
    *(uint8_t*)0x7fff001fed55 = 0x53;
    *(uint8_t*)0x7fff001fed54 = 0xf6;
    *(uint8_t*)0x7fff001fed53 = 0x8b;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0xf3;
    *(uint64_t*)0x7fff001fed50 = v11152;

    // 0x180834992: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11195;

    // 0x1808349e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x23;
    *(uint8_t*)0x7fff001fed66 = 0x50;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0x19;
    *(uint8_t*)0x7fff001fed63 = 0x21;
    *(uint8_t*)0x7fff001fed62 = 0xbe;
    *(uint8_t*)0x7fff001fed61 = 0x40;
    *(uint64_t*)0x7fff001fed60 = v11294;

    // 0x1808349fe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11318;

    // 0x180834a34: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x35;
    *(uint8_t*)0x7fff001fed5e = 0xda;
    *(uint8_t*)0x7fff001fed5d = 0x38;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x32;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v11393;

    // 0x180834acf: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6;

    // 0x180834aee: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v11451;

    // 0x180834af5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11633;

    // 0x180834afd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11646;

    // 0x180834b11: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf42bb8a8435f5e42;

    // 0x180834b56: mov dword ptr [r15 + rcx], ebx
    *(uint8_t*)0x7fff001fedb3 = 0xfd;
    *(uint8_t*)0x7fff001fedb2 = 0x29;
    *(uint8_t*)0x7fff001fedb1 = 0xc8;
    *(uint32_t*)0x7fff001fedb0 = 0xfd29c804;

    // 0x180834b73: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9b233dbe63409fbd;

    // 0x180834b76: movsd xmm0, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t488;

    // 0x180834b7e: movsd xmm1, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t489;

    // 0x180834b86: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t490;

    // 0x180834bc2: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff23f = t481;
    *(uint8_t*)0x7fff001ff23e = t482;
    *(uint8_t*)0x7fff001ff23d = t483;
    *(uint8_t*)0x7fff001ff23c = t484;
    *(uint8_t*)0x7fff001ff23b = t485;
    *(uint8_t*)0x7fff001ff23a = t486;
    *(uint8_t*)0x7fff001ff239 = t487;
    *(uint8_t*)0x7fff001ff238 = t491;
    *(uint8_t*)0x7fff001ff237 = t474;
    *(uint8_t*)0x7fff001ff236 = t475;
    *(uint8_t*)0x7fff001ff235 = t476;
    *(uint8_t*)0x7fff001ff234 = t477;
    *(uint8_t*)0x7fff001ff233 = t478;
    *(uint8_t*)0x7fff001ff232 = t479;
    *(uint8_t*)0x7fff001ff231 = t480;
    *(uint128_t*)0x7fff001ff230 = v11794;

    // 0x180834bda: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdc75dc3250802bc7;

    // 0x180834c18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11951;

    // 0x180834d21: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12270;

    // 0x180834d72: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x70e3c9e439a3e668;

    // 0x180834ded: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12390;

    // 0x180834df8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x54;
    *(uint8_t*)0x7fff001fee06 = 0xd;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0x11;
    *(uint8_t*)0x7fff001fee03 = 0x95;
    *(uint8_t*)0x7fff001fee02 = 0x7f;
    *(uint8_t*)0x7fff001fee01 = 0xc9;
    *(uint64_t*)0x7fff001fee00 = v12539;

    // 0x180834e00: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12558;

    // 0x180834e7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v12737;

    // 0x180835011: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0xd;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0x11;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0xc9;
    *(uint64_t*)0x7fff001fee40 = v13189;

    // 0x180835014: mov qword ptr [r15 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t499;
    *(uint8_t*)0x7fff001fee7e = t500;
    *(uint8_t*)0x7fff001fee7d = t501;
    *(uint8_t*)0x7fff001fee7c = t502;
    *(uint8_t*)0x7fff001fee7b = t503;
    *(uint8_t*)0x7fff001fee7a = t504;
    *(uint8_t*)0x7fff001fee79 = t505;
    *(uint64_t*)0x7fff001fee78 = v12624;

    // 0x18083501c: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v13213;

    // 0x180835020: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
    *(uint64_t*)0x7fff001feec0 = v12913;

    // 0x180835027: mov qword ptr [r15 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t520;
    *(uint8_t*)0x7fff001feefe = t521;
    *(uint8_t*)0x7fff001feefd = t522;
    *(uint8_t*)0x7fff001feefc = t523;
    *(uint8_t*)0x7fff001feefb = t524;
    *(uint8_t*)0x7fff001feefa = t525;
    *(uint8_t*)0x7fff001feef9 = t526;
    *(uint64_t*)0x7fff001feef8 = v13066;

    // 0x18083502e: mov qword ptr [r15 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t527;
    *(uint8_t*)0x7fff001fef0e = t528;
    *(uint8_t*)0x7fff001fef0d = t529;
    *(uint8_t*)0x7fff001fef0c = t530;
    *(uint8_t*)0x7fff001fef0b = t531;
    *(uint8_t*)0x7fff001fef0a = t532;
    *(uint8_t*)0x7fff001fef09 = t533;
    *(uint64_t*)0x7fff001fef08 = v13058;

    // 0x180835035: mov qword ptr [r15 + 0x148], r9
    *(uint8_t*)0x7fff001fef8f = t534;
    *(uint8_t*)0x7fff001fef8e = t535;
    *(uint8_t*)0x7fff001fef8d = t536;
    *(uint8_t*)0x7fff001fef8c = t537;
    *(uint8_t*)0x7fff001fef8b = t538;
    *(uint8_t*)0x7fff001fef8a = t539;
    *(uint8_t*)0x7fff001fef89 = t540;
    *(uint64_t*)0x7fff001fef88 = v13132;

    // 0x18083503c: mov qword ptr [r15 + 0x140], r11
    *(uint8_t*)0x7fff001fef87 = t541;
    *(uint8_t*)0x7fff001fef86 = t542;
    *(uint8_t*)0x7fff001fef85 = t543;
    *(uint8_t*)0x7fff001fef84 = t544;
    *(uint8_t*)0x7fff001fef83 = t545;
    *(uint8_t*)0x7fff001fef82 = t546;
    *(uint8_t*)0x7fff001fef81 = t547;
    *(uint64_t*)0x7fff001fef80 = v13130;

    // 0x180835066: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13319;

    // 0x180835095: mov qword ptr [r15 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t548;
    *(uint8_t*)0x7fff001fefce = t549;
    *(uint8_t*)0x7fff001fefcd = t550;
    *(uint8_t*)0x7fff001fefcc = t551;
    *(uint8_t*)0x7fff001fefcb = t552;
    *(uint8_t*)0x7fff001fefca = t553;
    *(uint8_t*)0x7fff001fefc9 = t554;
    *(uint64_t*)0x7fff001fefc8 = v13383;

    // 0x18083509c: mov qword ptr [r15 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t555;
    *(uint8_t*)0x7fff001fefc6 = t556;
    *(uint8_t*)0x7fff001fefc5 = t557;
    *(uint8_t*)0x7fff001fefc4 = t558;
    *(uint8_t*)0x7fff001fefc3 = t559;
    *(uint8_t*)0x7fff001fefc2 = t560;
    *(uint8_t*)0x7fff001fefc1 = t561;
    *(uint64_t*)0x7fff001fefc0 = v13375;

    // 0x180835110: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13513;

    // 0x1803b01b4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1803b01b9;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t562;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t563;

    // 0x1803b01c1: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1803b01c6;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v13784;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v13788;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13798;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v13804;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t585;
    *(uint8_t*)0x7fff001fefd6 = t586;
    *(uint8_t*)0x7fff001fefd5 = t587;
    *(uint8_t*)0x7fff001fefd4 = t588;
    *(uint8_t*)0x7fff001fefd3 = t589;
    *(uint8_t*)0x7fff001fefd2 = t590;
    *(uint8_t*)0x7fff001fefd1 = t591;
    *(uint64_t*)0x7fff001fefd0 = v13762;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t592;
    *(uint8_t*)0x7fff001fefce = t593;
    *(uint8_t*)0x7fff001fefcd = t594;
    *(uint8_t*)0x7fff001fefcc = t595;
    *(uint8_t*)0x7fff001fefcb = t596;
    *(uint8_t*)0x7fff001fefca = t597;
    *(uint8_t*)0x7fff001fefc9 = t598;
    *(uint64_t*)0x7fff001fefc8 = v13796;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;
```
