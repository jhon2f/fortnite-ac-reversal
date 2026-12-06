# Devirtualized pseudocode — chain bdll_1803f7e87

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7e87` |
| seed | `0x65eea5cafb4c77e6` |
| insns_emulated | `4000` |
| expected_insns | `2554` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802928e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2629 |
| raw mem_writes | 17560 |
| stmts after lifting | 20189 |
| constant-only writes before fold | 18000 |
| constant-only writes after fold  | 18000 |
| byte-stores coalesced | 1196 |
| stmts killed by DCE | 2904 |
| CSE duplicate RHS avoided | 129 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.42 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fece8
   rcx = 0x7fff002023f0
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fea78
   rip = 0x1802928ee
```

## CSE common sub-expressions

```
    t1 = (v2920 - v2820)
    t2 = (v2949 + v2053)
    t3 = (v3152 >> 0x21)
    t4 = (0x34 + v2805)
    t5 = (v3161 & v3163)
    t6 = zext<?>(v3180)
    t7 = zext<?>(v3183)
    t8 = (v3184 << 0x21)
    t9 = (v3192 | v3165)
   t10 = (v3225 - v3199)
   t11 = (v3217 + v3227)
   t12 = (v3247 - v3199)
   t13 = (v3812 + 0x30)
   t14 = (v3814 & v3822)
   t15 = zext<?>(v3839)
   t16 = (v3840 << 0x21)
   t17 = (v3848 | v3824)
   t18 = (v3914 - v3855)
   t19 = (v3966 - v3855)
   t20 = (v4457 - v4459)
   t21 = (v4631 + v4459)
   t22 = -(v4651)
   t23 = (v4688 - v4651)
   t24 = (v4690 + v4679)
   t25 = (v4718 + v4710)
   t26 = (v4804 * v2807)
   t27 = (v4794 * v4811)
   t28 = zext<?>(v4836)
   t29 = zext<?>(v4839)
   t30 = zext<?>(v4847)
   t31 = zext<?>(v4850)
   t32 = (v4867 >> 0x1c)
   t33 = zext<?>(v4876)
   t34 = zext<?>(v4879)
   t35 = zext<?>(v4912)
   t36 = zext<?>(v4921)
   t37 = (v4913 << 0x1c)
   t38 = (v4851 | v4929)
   t39 = (v4815 >> 0x38)
   t40 = concat(0x0, extract<7:0>(v4959))
   t41 = (v5008 & v4936)
   t42 = zext<?>(v5018)
   t43 = (v5019 << 0x38)
   t44 = (v5010 | v5021)
   t45 = (v6735 - v6742)
   t46 = (v6752 + v6744)
   t47 = (v6853 * v6851)
   t48 = (v6881 * v6855)
   t49 = (v6895 * v6855)
   t50 = -(v6958)
   t51 = (v7010 * v6958)
   t52 = -(v7141)
   t53 = (v7165 * v7135)
   t54 = (v7171 * v7135)
   t55 = (v7177 * v7135)
   t56 = (v7167 - v7157)
   t57 = (v7173 - v7157)
   t58 = (v7137 - v7157)
   t59 = (v7179 - v7157)
   t60 = (v7687 * v2807)
   t61 = (v7750 & v7752)
   t62 = (v7853 & v7863)
   t63 = (v7855 & v7863)
   t64 = (v7694 >> 0x28)
   t65 = zext<?>(v8169)
   t66 = zext<?>(v8186)
   t67 = (v8195 << 0x28)
   t68 = (v8203 | v7872)
   t69 = (v8217 * v8210)
   t70 = (v8219 - v8223)
   t71 = (v8239 * v8223)
   t72 = (v8267 * v8223)
   t73 = (v8273 * v8223)
   t74 = (v8441 * v8421)
   t75 = (v8519 + v8486)
   t76 = (v9736 ^ v9732)
   t77 = (v9738 * v9732)
   t78 = (v9766 >> 0x3c)
   t79 = (v9794 >> 0x20)
   t80 = zext<?>(v9805)
   t81 = (v9798 >> (zext<64>(extract<7:0>(v9770)) & 0x3f))
   t82 = (v9817 ^ v9815)
   t83 = (v9819 * v9815)
   t84 = (v9830 >> 0x3c)
   t85 = (v9808 ^ v9745)
   t86 = (v9841 * v9732)
   t87 = (v9852 >> 0x20)
   t88 = zext<?>(v9863)
   t89 = (v9856 >> (zext<64>(extract<7:0>(v9834)) & 0x3f))
   t90 = (v9866 ^ v9826)
   t91 = (v9873 * v9815)
   t92 = (v9880 ^ v9848)
   t93 = (v9893 ^ v9891)
   t94 = (v9906 * v9891)
   t95 = (v9917 >> 0x3c)
   t96 = (v9934 >> 0x20)
   t97 = zext<?>(v9949)
   t98 = (v9942 >> (zext<64>(extract<7:0>(v9927)) & 0x3f))
   t99 = (v9959 ^ v9884)
  t100 = (v9952 ^ v9913)
  t101 = (v9968 * v9891)
  t102 = (v9975 ^ v9848)
  t103 = (v9986 ^ v9979)
  t104 = (v9988 | v9961)
  t105 = concat(0x0, ((v10011 == 1) ? 0x1 : 0x0))
  t106 = (v9734 ^ v10015)
  t107 = (v10017 * v10015)
  t108 = (v10028 >> 0x3c)
  t109 = (v10039 >> 0x20)
  t110 = zext<?>(v10050)
  t111 = (v10043 >> (zext<64>(extract<7:0>(v10032)) & 0x3f))
  t112 = (v10053 ^ v10024)
  t113 = (v10060 * v10015)
  t114 = (v10067 ^ v9848)
  t115 = concat(0x0, ((v10086 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v10092)
  t117 = (v10111 * v10093)
  t118 = (v10113 + v2234)
  t119 = (v10374 & v10376)
  t120 = (v11044 - v11042)
  t121 = (v10559 - v11042)
  t122 = (v11103 + v11069)
  t123 = (v11111 - v11063)
  t124 = (v11127 + v11119)
  t125 = (v11063 + v11042)
  t126 = (v11183 ^ v11181)
  t127 = (v11185 * v11181)
  t128 = concat(extract<63:8>(v11137), 0x3c)
  t129 = (v11196 >> 0x3c)
  t130 = concat(extract<63:8>(v11137), 0x20)
  t131 = (v11230 >> 0x20)
  t132 = zext<?>(v11241)
  t133 = (v11234 >> (zext<64>(extract<7:0>(v11200)) & 0x3f))
  t134 = (v11244 ^ v11192)
  t135 = (v11258 * v11181)
  t136 = (v11340 ^ v9848)
  t137 = (v11521 + v11344)
  t138 = (v11523 * v10093)
  t139 = (v11546 - v11531)
  t140 = (v11789 - v11796)
  t141 = (v11812 + v11804)
  t142 = (v12017 - v11906)
  t143 = (v12290 - v12288)
  t144 = (v12409 - v12315)
  t145 = (v12797 - v11906)
  t146 = (v12851 + v12843)
  t147 = (v11906 + v10138)
  t148 = (v12893 + v12885)
  t149 = zext<?>(v13080)
  t150 = zext<?>(v13083)
  t151 = zext<?>(v13091)
  t152 = zext<?>(v13096)
  t153 = zext<?>(v13104)
  t154 = zext<?>(v13113)
  t155 = zext<?>(v13116)
  t156 = zext<?>(v13125)
  t157 = (v13154 - v13156)
  t158 = (v13168 * v13158)
  t159 = (v13156 + v13170)
  t160 = concat(0x0, ((v13191 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, (((~(v13208) & ~(v13212)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v13216)
  t163 = zext<?>(v13219)
  t164 = (v13228 << 0x16)
  t165 = (v13126 | v13230)
  t166 = zext<?>(v13244)
  t167 = zext<?>(v13247)
  t168 = zext<?>(v13262)
  t169 = zext<?>(v13265)
  t170 = concat(0x0, ((v13272 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v13276)
  t172 = concat(0x0, (((~(v13293) & ~(v13297)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v13308)
  t174 = concat(0x0, ((v13315 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v13319)
  t176 = zext<?>(v13327)
  t177 = zext<?>(v13335)
  t178 = (v13344 & v13237)
  t179 = (v13336 << 0x2c)
  t180 = (v13346 - v13174)
  t181 = (v13360 + v13353)
  t182 = (v13158 - v13382)
  t183 = (v13398 * v13152)
  t184 = (v13404 * v13152)
  t185 = (v13400 - v13174)
  t186 = (v13406 - v13174)
  t187 = (v13548 * v13550)
  t188 = (v13556 * v13550)
  t189 = (v13550 - v13562)
  t190 = (v13572 * v13564)
  t191 = (v13578 * v10242)
  t192 = (v13562 + v13574)
  t193 = (v13599 - v13595)
  t194 = (v13564 - v13613)
  t195 = (v13552 - v13629)
  t196 = (v13558 - v13629)
  t197 = -(v13629)
  t198 = (v13765 - v13772)
  t199 = (v13782 + v13774)
  t200 = (v13825 * v13827)
  t201 = (v13833 * v13827)
  t202 = (v13827 - v13796)
  t203 = (v13829 - v13796)
  t204 = (v13835 - v13796)
  t205 = (v13867 - v13796)
  t206 = (v14080 * v14082)
  t207 = (v14088 * v14082)
  t208 = (v14094 >> 0x2d)
  t209 = (v14128 * v14096)
  t210 = (v14121 - v14134)
  t211 = (v14096 - v14154)
  t212 = (v14084 - v14134)
  t213 = (v14090 - v14134)
  t214 = (v14559 * v10242)
  t215 = (v14565 + v13580)
  t216 = (v14872 * v14880)
  t217 = (v14901 - v14882)
  t218 = (v14921 - v14882)
  t219 = (v14929 - v14882)
  t220 = (v14987 - v14882)
  t221 = (v14882 + v10975)
  t222 = (v15085 - v15078)
  t223 = (v15095 + v15087)
  t224 = (v15145 + v15139)
  t225 = (v15324 - v15322)
  t226 = (v15322 + v15308)
  t227 = (v15444 + v15326)
  t228 = (v15454 + v15342)
  t229 = (v15487 * v14880)
  t230 = (v15493 + v15489)
  t231 = (v15515 + v15507)
  t232 = (v15537 + v15529)
  t233 = (v15559 + v15551)
  t234 = (v15581 + v15573)
  t235 = (v15603 + v15595)
  t236 = (v15657 + v12927)
  t237 = (v15673 + v15665)
  t238 = (v16045 * v16043)
  t239 = (v16051 >> 0x20)
  t240 = (v16060 >> 0x3c)
  t241 = (v16053 >> (zext<64>(extract<7:0>(v16062)) & 0x3f))
  t242 = (v16069 ^ v16047)
  t243 = (v16076 * v16043)
  t244 = (v16083 ^ v16041)
  t245 = (v16107 * v16098)
  t246 = (v16113 ^ v16109)
  t247 = (v16115 + v16225)
  t248 = (v16249 - 0x80)
  t249 = (v16427 - 0x80)
  t250 = (v16604 - 0x80)
  t251 = (v16781 - 0x80)
  t252 = (v16958 - 0x80)
  t253 = (v17135 - 0x80)
  t254 = (v17312 - 0x80)
  t255 = (v17489 - 0x80)
  t256 = (v17666 - 0x80)
  t257 = (v17843 - 0x80)
  t258 = (v18020 - 0x80)
  t259 = (v18197 - 0x80)
  t260 = (v18374 - 0x80)
  t261 = (v18551 - 0x80)
  t262 = (v18728 - 0x80)
  t263 = (v18905 - 0x80)
  t264 = (v19082 - 0x80)
  t265 = (v19259 - 0x80)
  t266 = (v19436 - 0x80)
  t267 = (v19613 - 0x80)
  t268 = (v19790 - 0x80)
  t269 = (v19967 - 0x80)
  t270 = (v20144 - 0x80)
  t271 = (v20321 - 0x80)
  t272 = (v20498 - 0x80)
  t273 = (v20675 - 0x80)
  t274 = (v20852 - 0x80)
  t275 = (v21029 - 0x80)
  t276 = (v21206 - 0x80)
  t277 = (v21383 - 0x80)
  t278 = (v21560 - 0x80)
  t279 = (v21737 - 0x80)
  t280 = (v21914 - 0x80)
  t281 = (v22091 - 0x80)
  t282 = (v22268 - 0x80)
  t283 = (v22445 - 0x80)
  t284 = (v22622 - 0x80)
  t285 = (v22799 - 0x80)
  t286 = (v22976 - 0x80)
  t287 = (v23153 - 0x80)
  t288 = (v23330 - 0x80)
  t289 = (v23507 - 0x80)
  t290 = (v23684 - 0x80)
  t291 = (v23861 - 0x80)
  t292 = (v24038 - 0x80)
  t293 = (v24215 - 0x80)
  t294 = (v24392 - 0x80)
  t295 = (v24569 - 0x80)
  t296 = (v24746 - 0x80)
  t297 = (v24923 - 0x80)
  t298 = (v25100 - 0x80)
  t299 = (v25277 - 0x80)
  t300 = (v25454 - 0x80)
  t301 = (v25631 - 0x80)
  t302 = (v25808 - 0x80)
  t303 = (v25985 - 0x80)
  t304 = (v26162 - 0x80)
  t305 = (v26339 - 0x80)
  t306 = (v26516 - 0x80)
  t307 = (v26693 - 0x80)
  t308 = (v26870 - 0x80)
  t309 = (v27047 - 0x80)
  t310 = (v27224 - 0x80)
  t311 = (v27401 - 0x80)
  t312 = (v27578 - 0x80)
  t313 = (v27755 - 0x80)
  t314 = (v27932 - 0x80)
  t315 = (v28109 - 0x80)
  t316 = (v28286 - 0x80)
  t317 = (v28463 - 0x80)
  t318 = (v28640 - 0x80)
  t319 = (v28817 - 0x80)
  t320 = (v28994 - 0x80)
  t321 = (v29171 - 0x80)
  t322 = (v29348 - 0x80)
  t323 = (v29525 - 0x80)
  t324 = (v29702 - 0x80)
  t325 = (v29879 - 0x80)
  t326 = (v30056 - 0x80)
  t327 = (v30233 - 0x80)
  t328 = (v30410 - 0x80)
  t329 = (v30587 - 0x80)
  t330 = (v30764 - 0x80)
  t331 = (v30941 - 0x80)
  t332 = (v31118 - 0x80)
  t333 = (v31295 - 0x80)
  t334 = (v31472 - 0x80)
  t335 = (v31649 - 0x80)
  t336 = (v31826 - 0x80)
  t337 = (v32003 - 0x80)
  t338 = (v32180 - 0x80)
  t339 = (v32357 - 0x80)
  t340 = (v32534 - 0x80)
  t341 = (v32711 - 0x80)
  t342 = (v32888 - 0x80)
  t343 = (v33065 - 0x80)
  t344 = (v33242 - 0x80)
  t345 = (v33419 - 0x80)
  t346 = (v33596 - 0x80)
  t347 = (v33773 - 0x80)
  t348 = (v33950 - 0x80)
  t349 = (v34127 - 0x80)
  t350 = (v34304 - 0x80)
  t351 = (v34481 - 0x80)
  t352 = (v34658 - 0x80)
  t353 = (v34835 - 0x80)
  t354 = (v35012 - 0x80)
  t355 = (v35189 - 0x80)
  t356 = (v35366 - 0x80)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2048)
  t379 = extract<55:48>(v2048)
  t380 = extract<47:40>(v2048)
  t381 = extract<39:32>(v2048)
  t382 = extract<31:24>(v2048)
  t383 = extract<23:16>(v2048)
  t384 = extract<15:8>(v2048)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2054)
  t400 = extract<55:48>(v2054)
  t401 = extract<47:40>(v2054)
  t402 = extract<39:32>(v2054)
  t403 = extract<31:24>(v2054)
  t404 = extract<23:16>(v2054)
  t405 = extract<15:8>(v2054)
  t406 = extract<63:56>(v2051)
  t407 = extract<55:48>(v2051)
  t408 = extract<47:40>(v2051)
  t409 = extract<39:32>(v2051)
  t410 = extract<31:24>(v2051)
  t411 = extract<23:16>(v2051)
  t412 = extract<15:8>(v2051)
  t413 = extract<63:56>(v2247)
  t414 = extract<55:48>(v2247)
  t415 = extract<47:40>(v2247)
  t416 = extract<39:32>(v2247)
  t417 = extract<31:24>(v2247)
  t418 = extract<23:16>(v2247)
  t419 = extract<15:8>(v2247)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2053)
  t428 = extract<55:48>(v2053)
  t429 = extract<47:40>(v2053)
  t430 = extract<39:32>(v2053)
  t431 = extract<31:24>(v2053)
  t432 = extract<23:16>(v2053)
  t433 = extract<15:8>(v2053)
  t434 = extract<63:56>(v2057)
  t435 = extract<55:48>(v2057)
  t436 = extract<47:40>(v2057)
  t437 = extract<39:32>(v2057)
  t438 = extract<31:24>(v2057)
  t439 = extract<23:16>(v2057)
  t440 = extract<15:8>(v2057)
  t441 = extract<63:56>(v2807)
  t442 = extract<55:48>(v2807)
  t443 = extract<47:40>(v2807)
  t444 = extract<39:32>(v2807)
  t445 = extract<31:24>(v2807)
  t446 = extract<23:16>(v2807)
  t447 = extract<15:8>(v2807)
  t448 = extract<63:56>(v2953)
  t449 = extract<55:48>(v2953)
  t450 = extract<47:40>(v2953)
  t451 = extract<39:32>(v2953)
  t452 = extract<31:24>(v2953)
  t453 = extract<23:16>(v2953)
  t454 = extract<15:8>(v2953)
  t455 = extract<63:56>(v2985)
  t456 = extract<55:48>(v2985)
  t457 = extract<47:40>(v2985)
  t458 = extract<39:32>(v2985)
  t459 = extract<31:24>(v2985)
  t460 = extract<23:16>(v2985)
  t461 = extract<15:8>(v2985)
  t462 = extract<63:56>(v2998)
  t463 = extract<55:48>(v2998)
  t464 = extract<47:40>(v2998)
  t465 = extract<39:32>(v2998)
  t466 = extract<31:24>(v2998)
  t467 = extract<23:16>(v2998)
  t468 = extract<15:8>(v2998)
  t469 = extract<63:56>(v3024)
  t470 = extract<55:48>(v3024)
  t471 = extract<47:40>(v3024)
  t472 = extract<39:32>(v3024)
  t473 = extract<31:24>(v3024)
  t474 = extract<23:16>(v3024)
  t475 = extract<15:8>(v3024)
  t476 = extract<63:56>(v3037)
  t477 = extract<55:48>(v3037)
  t478 = extract<47:40>(v3037)
  t479 = extract<39:32>(v3037)
  t480 = extract<31:24>(v3037)
  t481 = extract<23:16>(v3037)
  t482 = extract<15:8>(v3037)
  t483 = extract<63:56>(v3063)
  t484 = extract<55:48>(v3063)
  t485 = extract<47:40>(v3063)
  t486 = extract<39:32>(v3063)
  t487 = extract<31:24>(v3063)
  t488 = extract<23:16>(v3063)
  t489 = extract<15:8>(v3063)
  t490 = extract<63:56>(v3076)
  t491 = extract<55:48>(v3076)
  t492 = extract<47:40>(v3076)
  t493 = extract<39:32>(v3076)
  t494 = extract<31:24>(v3076)
  t495 = extract<23:16>(v3076)
  t496 = extract<15:8>(v3076)
  t497 = extract<63:56>(v3102)
  t498 = extract<55:48>(v3102)
  t499 = extract<47:40>(v3102)
  t500 = extract<39:32>(v3102)
  t501 = extract<31:24>(v3102)
  t502 = extract<23:16>(v3102)
  t503 = extract<15:8>(v3102)
  t504 = extract<63:56>(v2805)
  t505 = extract<55:48>(v2805)
  t506 = extract<47:40>(v2805)
  t507 = extract<39:32>(v2805)
  t508 = extract<31:24>(v2805)
  t509 = extract<23:16>(v2805)
  t510 = extract<15:8>(v2805)
  t511 = (v3165 - 0x34)
  t512 = extract<31:0>(v3154)
  t513 = (v3180 + zext<?>(v3174))
  t514 = (v3824 - 0x30)
  t515 = (extract<31:0>(v3154) + zext<?>(v3833))
  t516 = extract<31:0>(v4815)
  t517 = (v4836 & 0xfffffff)
  t518 = (v4847 & 0xfffffff)
  t519 = extract<31:0>(v4869)
  t520 = (v4876 & 0xfffffff)
  t521 = (0xfffffff & v4912)
  t522 = extract<7:0>(v4959)
  t523 = zext<?>(v5017)
  t524 = extract<63:56>(v5028)
  t525 = extract<55:48>(v5028)
  t526 = extract<47:40>(v5028)
  t527 = extract<39:32>(v5028)
  t528 = extract<31:24>(v5028)
  t529 = extract<23:16>(v5028)
  t530 = extract<15:8>(v5028)
  t531 = extract<63:56>(v6937)
  t532 = extract<55:48>(v6937)
  t533 = extract<47:40>(v6937)
  t534 = extract<39:32>(v6937)
  t535 = extract<31:24>(v6937)
  t536 = extract<23:16>(v6937)
  t537 = extract<15:8>(v6937)
  t538 = extract<63:56>(v7089)
  t539 = extract<55:48>(v7089)
  t540 = extract<47:40>(v7089)
  t541 = extract<39:32>(v7089)
  t542 = extract<31:24>(v7089)
  t543 = extract<23:16>(v7089)
  t544 = extract<15:8>(v7089)
  t545 = extract<63:56>(v7348)
  t546 = extract<55:48>(v7348)
  t547 = extract<47:40>(v7348)
  t548 = extract<39:32>(v7348)
  t549 = extract<31:24>(v7348)
  t550 = extract<23:16>(v7348)
  t551 = extract<15:8>(v7348)
  t552 = extract<63:56>(v7601)
  t553 = extract<55:48>(v7601)
  t554 = extract<47:40>(v7601)
  t555 = extract<39:32>(v7601)
  t556 = extract<31:24>(v7601)
  t557 = extract<23:16>(v7601)
  t558 = extract<15:8>(v7601)
  t559 = extract<63:56>(v7670)
  t560 = extract<55:48>(v7670)
  t561 = extract<47:40>(v7670)
  t562 = extract<39:32>(v7670)
  t563 = extract<31:24>(v7670)
  t564 = extract<23:16>(v7670)
  t565 = extract<15:8>(v7670)
  t566 = extract<63:56>(v7754)
  t567 = extract<55:48>(v7754)
  t568 = extract<47:40>(v7754)
  t569 = extract<39:32>(v7754)
  t570 = extract<31:24>(v7754)
  t571 = extract<23:16>(v7754)
  t572 = extract<15:8>(v7754)
  t573 = extract<63:56>(v7938)
  t574 = extract<55:48>(v7938)
  t575 = extract<47:40>(v7938)
  t576 = extract<39:32>(v7938)
  t577 = extract<31:24>(v7938)
  t578 = extract<23:16>(v7938)
  t579 = extract<15:8>(v7938)
  t580 = extract<63:56>(v8000)
  t581 = extract<55:48>(v8000)
  t582 = extract<47:40>(v8000)
  t583 = extract<39:32>(v8000)
  t584 = extract<31:24>(v8000)
  t585 = extract<23:16>(v8000)
  t586 = extract<15:8>(v8000)
  t587 = extract<63:56>(v8068)
  t588 = extract<55:48>(v8068)
  t589 = extract<47:40>(v8068)
  t590 = extract<39:32>(v8068)
  t591 = extract<31:24>(v8068)
  t592 = extract<23:16>(v8068)
  t593 = extract<15:8>(v8068)
  t594 = extract<63:56>(v8081)
  t595 = extract<55:48>(v8081)
  t596 = extract<47:40>(v8081)
  t597 = extract<39:32>(v8081)
  t598 = extract<31:24>(v8081)
  t599 = extract<23:16>(v8081)
  t600 = extract<15:8>(v8081)
  t601 = extract<63:56>(v8094)
  t602 = extract<55:48>(v8094)
  t603 = extract<47:40>(v8094)
  t604 = extract<39:32>(v8094)
  t605 = extract<31:24>(v8094)
  t606 = extract<23:16>(v8094)
  t607 = extract<15:8>(v8094)
  t608 = extract<63:56>(v8118)
  t609 = extract<55:48>(v8118)
  t610 = extract<47:40>(v8118)
  t611 = extract<39:32>(v8118)
  t612 = extract<31:24>(v8118)
  t613 = extract<23:16>(v8118)
  t614 = extract<15:8>(v8118)
  t615 = extract<63:56>(v8131)
  t616 = extract<55:48>(v8131)
  t617 = extract<47:40>(v8131)
  t618 = extract<39:32>(v8131)
  t619 = extract<31:24>(v8131)
  t620 = extract<23:16>(v8131)
  t621 = extract<15:8>(v8131)
  t622 = extract<31:0>(v8167)
  t623 = (v7872 - v7865)
  t624 = (v8169 + zext<?>(v8180))
  t625 = extract<63:56>(v8365)
  t626 = extract<55:48>(v8365)
  t627 = extract<47:40>(v8365)
  t628 = extract<39:32>(v8365)
  t629 = extract<31:24>(v8365)
  t630 = extract<23:16>(v8365)
  t631 = extract<15:8>(v8365)
  t632 = extract<63:56>(v8465)
  t633 = extract<55:48>(v8465)
  t634 = extract<47:40>(v8465)
  t635 = extract<39:32>(v8465)
  t636 = extract<31:24>(v8465)
  t637 = extract<23:16>(v8465)
  t638 = extract<15:8>(v8465)
  t639 = extract<63:56>(v8523)
  t640 = extract<55:48>(v8523)
  t641 = extract<47:40>(v8523)
  t642 = extract<39:32>(v8523)
  t643 = extract<31:24>(v8523)
  t644 = extract<23:16>(v8523)
  t645 = extract<15:8>(v8523)
  t646 = extract<63:56>(v8817)
  t647 = extract<55:48>(v8817)
  t648 = extract<47:40>(v8817)
  t649 = extract<39:32>(v8817)
  t650 = extract<31:24>(v8817)
  t651 = extract<23:16>(v8817)
  t652 = extract<15:8>(v8817)
  t653 = extract<63:56>(v9545)
  t654 = extract<55:48>(v9545)
  t655 = extract<47:40>(v9545)
  t656 = extract<39:32>(v9545)
  t657 = extract<31:24>(v9545)
  t658 = extract<23:16>(v9545)
  t659 = extract<15:8>(v9545)
  t660 = extract<31:0>(v9770)
  t661 = extract<31:0>(v9834)
  t662 = extract<63:56>(v9734)
  t663 = extract<55:48>(v9734)
  t664 = extract<47:40>(v9734)
  t665 = extract<39:32>(v9734)
  t666 = extract<31:24>(v9734)
  t667 = extract<23:16>(v9734)
  t668 = extract<15:8>(v9734)
  t669 = extract<31:0>(v9927)
  t670 = extract<31:0>(v10032)
  t671 = (v10071 - v10078)
  t672 = (extract<31:0>(v10090) & extract<31:0>(v10013))
  t673 = extract<63:56>(v10093)
  t674 = extract<55:48>(v10093)
  t675 = extract<47:40>(v10093)
  t676 = extract<39:32>(v10093)
  t677 = extract<31:24>(v10092)
  t678 = extract<23:16>(v10092)
  t679 = extract<15:8>(v10092)
  t680 = extract<63:56>(v10119)
  t681 = extract<55:48>(v10119)
  t682 = extract<47:40>(v10119)
  t683 = extract<39:32>(v10119)
  t684 = extract<31:24>(v10119)
  t685 = extract<23:16>(v10119)
  t686 = extract<15:8>(v10119)
  t687 = extract<63:56>(v10151)
  t688 = extract<55:48>(v10151)
  t689 = extract<47:40>(v10151)
  t690 = extract<39:32>(v10151)
  t691 = extract<31:24>(v10151)
  t692 = extract<23:16>(v10151)
  t693 = extract<15:8>(v10151)
  t694 = extract<63:56>(v10164)
  t695 = extract<55:48>(v10164)
  t696 = extract<47:40>(v10164)
  t697 = extract<39:32>(v10164)
  t698 = extract<31:24>(v10164)
  t699 = extract<23:16>(v10164)
  t700 = extract<15:8>(v10164)
  t701 = extract<63:56>(v10177)
  t702 = extract<55:48>(v10177)
  t703 = extract<47:40>(v10177)
  t704 = extract<39:32>(v10177)
  t705 = extract<31:24>(v10177)
  t706 = extract<23:16>(v10177)
  t707 = extract<15:8>(v10177)
  t708 = extract<63:56>(v10203)
  t709 = extract<55:48>(v10203)
  t710 = extract<47:40>(v10203)
  t711 = extract<39:32>(v10203)
  t712 = extract<31:24>(v10203)
  t713 = extract<23:16>(v10203)
  t714 = extract<15:8>(v10203)
  t715 = extract<63:56>(v10216)
  t716 = extract<55:48>(v10216)
  t717 = extract<47:40>(v10216)
  t718 = extract<39:32>(v10216)
  t719 = extract<31:24>(v10216)
  t720 = extract<23:16>(v10216)
  t721 = extract<15:8>(v10216)
  t722 = extract<63:56>(v10242)
  t723 = extract<55:48>(v10242)
  t724 = extract<47:40>(v10242)
  t725 = extract<39:32>(v10242)
  t726 = extract<31:24>(v10242)
  t727 = extract<23:16>(v10242)
  t728 = extract<15:8>(v10242)
  t729 = extract<63:56>(v10255)
  t730 = extract<55:48>(v10255)
  t731 = extract<47:40>(v10255)
  t732 = extract<39:32>(v10255)
  t733 = extract<31:24>(v10255)
  t734 = extract<23:16>(v10255)
  t735 = extract<15:8>(v10255)
  t736 = extract<63:56>(v10322)
  t737 = extract<55:48>(v10322)
  t738 = extract<47:40>(v10322)
  t739 = extract<39:32>(v10322)
  t740 = extract<31:24>(v10322)
  t741 = extract<23:16>(v10322)
  t742 = extract<15:8>(v10322)
  t743 = extract<63:56>(v10418)
  t744 = extract<55:48>(v10418)
  t745 = extract<47:40>(v10418)
  t746 = extract<39:32>(v10418)
  t747 = extract<31:24>(v10418)
  t748 = extract<23:16>(v10418)
  t749 = extract<15:8>(v10418)
  t750 = extract<63:56>(v10826)
  t751 = extract<55:48>(v10826)
  t752 = extract<47:40>(v10826)
  t753 = extract<39:32>(v10826)
  t754 = extract<31:24>(v10826)
  t755 = extract<23:16>(v10826)
  t756 = extract<15:8>(v10826)
  t757 = extract<31:0>(v11200)
  t758 = extract<63:56>(v11344)
  t759 = extract<55:48>(v11344)
  t760 = extract<47:40>(v11344)
  t761 = extract<39:32>(v11344)
  t762 = extract<31:24>(v11344)
  t763 = extract<23:16>(v11344)
  t764 = extract<15:8>(v11344)
  t765 = extract<63:56>(v12927)
  t766 = extract<55:48>(v12927)
  t767 = extract<47:40>(v12927)
  t768 = extract<39:32>(v12927)
  t769 = extract<31:24>(v12927)
  t770 = extract<23:16>(v12927)
  t771 = extract<15:8>(v12927)
  t772 = extract<31:0>(v13078)
  t773 = (v13080 | 0x1ff)
  t774 = extract<31:0>((v13078 + v13076))
  t775 = (v13091 & 0x3fffff)
  t776 = -(v13083)
  t777 = extract<31:0>((v13078 + v13105))
  t778 = (v13113 + 0x1ff)
  t779 = (v13116 & 0x3fffff)
  t780 = extract<63:56>(v13133)
  t781 = extract<55:48>(v13133)
  t782 = extract<47:40>(v13133)
  t783 = extract<39:32>(v13133)
  t784 = extract<31:24>(v13133)
  t785 = extract<23:16>(v13133)
  t786 = extract<15:8>(v13133)
  t787 = (v13096 - 0x1ff)
  t788 = (v13125 - v13096)
  t789 = extract<31:0>(v13197)
  t790 = (v13216 - extract<31:0>(v13214))
  t791 = (v13244 >> 0x16)
  t792 = (v13262 + v13247)
  t793 = (extract<31:0>(v13274) & extract<31:0>(v13197))
  t794 = (v13219 - v13265)
  t795 = (v13247 + extract<31:0>(v13214))
  t796 = (extract<31:0>(v13317) & extract<31:0>(v13214))
  t797 = (v13319 | extract<31:0>(v13299))
  t798 = (v13276 - v13327)
  t799 = extract<63:56>(v13580)
  t800 = extract<55:48>(v13580)
  t801 = extract<47:40>(v13580)
  t802 = extract<39:32>(v13580)
  t803 = extract<31:24>(v13580)
  t804 = extract<23:16>(v13580)
  t805 = extract<15:8>(v13580)
  t806 = extract<63:56>(v14425)
  t807 = extract<55:48>(v14425)
  t808 = extract<47:40>(v14425)
  t809 = extract<39:32>(v14425)
  t810 = extract<31:24>(v14425)
  t811 = extract<23:16>(v14425)
  t812 = extract<15:8>(v14425)
  t813 = extract<63:56>(v14438)
  t814 = extract<55:48>(v14438)
  t815 = extract<47:40>(v14438)
  t816 = extract<39:32>(v14438)
  t817 = extract<31:24>(v14438)
  t818 = extract<23:16>(v14438)
  t819 = extract<15:8>(v14438)
  t820 = extract<63:56>(v13540)
  t821 = extract<55:48>(v13540)
  t822 = extract<47:40>(v13540)
  t823 = extract<39:32>(v13540)
  t824 = extract<31:24>(v13540)
  t825 = extract<23:16>(v13540)
  t826 = extract<15:8>(v13540)
  t827 = extract<63:56>(v13753)
  t828 = extract<55:48>(v13753)
  t829 = extract<47:40>(v13753)
  t830 = extract<39:32>(v13753)
  t831 = extract<31:24>(v13753)
  t832 = extract<23:16>(v13753)
  t833 = extract<15:8>(v13753)
  t834 = extract<63:56>(v13968)
  t835 = extract<55:48>(v13968)
  t836 = extract<47:40>(v13968)
  t837 = extract<39:32>(v13968)
  t838 = extract<31:24>(v13968)
  t839 = extract<23:16>(v13968)
  t840 = extract<15:8>(v13968)
  t841 = extract<63:56>(v14292)
  t842 = extract<55:48>(v14292)
  t843 = extract<47:40>(v14292)
  t844 = extract<39:32>(v14292)
  t845 = extract<31:24>(v14292)
  t846 = extract<23:16>(v14292)
  t847 = extract<15:8>(v14292)
  t848 = extract<63:56>(v14569)
  t849 = extract<55:48>(v14569)
  t850 = extract<47:40>(v14569)
  t851 = extract<39:32>(v14569)
  t852 = extract<31:24>(v14569)
  t853 = extract<23:16>(v14569)
  t854 = extract<15:8>(v14569)
  t855 = extract<63:56>(v15057)
  t856 = extract<55:48>(v15057)
  t857 = extract<47:40>(v15057)
  t858 = extract<39:32>(v15057)
  t859 = extract<31:24>(v15057)
  t860 = extract<23:16>(v15057)
  t861 = extract<15:8>(v15057)
  t862 = extract<63:56>(v15153)
  t863 = extract<55:48>(v15153)
  t864 = extract<47:40>(v15153)
  t865 = extract<39:32>(v15153)
  t866 = extract<31:24>(v15153)
  t867 = extract<23:16>(v15153)
  t868 = extract<15:8>(v15153)
  t869 = extract<63:56>(v15468)
  t870 = extract<55:48>(v15468)
  t871 = extract<47:40>(v15468)
  t872 = extract<39:32>(v15468)
  t873 = extract<31:24>(v15468)
  t874 = extract<23:16>(v15468)
  t875 = extract<15:8>(v15468)
  t876 = extract<63:56>(v15733)
  t877 = extract<55:48>(v15733)
  t878 = extract<47:40>(v15733)
  t879 = extract<39:32>(v15733)
  t880 = extract<31:24>(v15733)
  t881 = extract<23:16>(v15733)
  t882 = extract<15:8>(v15733)
  t883 = extract<63:56>(v15737)
  t884 = extract<55:48>(v15737)
  t885 = extract<47:40>(v15737)
  t886 = extract<39:32>(v15737)
  t887 = extract<31:24>(v15737)
  t888 = extract<23:16>(v15737)
  t889 = extract<15:8>(v15737)
  t890 = extract<63:56>(v15757)
  t891 = extract<55:48>(v15757)
  t892 = extract<47:40>(v15757)
  t893 = extract<39:32>(v15757)
  t894 = extract<31:24>(v15757)
  t895 = extract<23:16>(v15757)
  t896 = extract<15:8>(v15757)
  t897 = extract<63:56>(v15753)
  t898 = extract<55:48>(v15753)
  t899 = extract<47:40>(v15753)
  t900 = extract<39:32>(v15753)
  t901 = extract<31:24>(v15753)
  t902 = extract<23:16>(v15753)
  t903 = extract<15:8>(v15753)
  t904 = extract<63:56>(v15711)
  t905 = extract<55:48>(v15711)
  t906 = extract<47:40>(v15711)
  t907 = extract<39:32>(v15711)
  t908 = extract<31:24>(v15711)
  t909 = extract<23:16>(v15711)
  t910 = extract<15:8>(v15711)
  t911 = extract<63:56>(v15767)
  t912 = extract<55:48>(v15767)
  t913 = extract<47:40>(v15767)
  t914 = extract<39:32>(v15767)
  t915 = extract<31:24>(v15767)
  t916 = extract<23:16>(v15767)
  t917 = extract<15:8>(v15767)
  t918 = extract<63:56>(v15745)
  t919 = extract<55:48>(v15745)
  t920 = extract<47:40>(v15745)
  t921 = extract<39:32>(v15745)
  t922 = extract<31:24>(v15745)
  t923 = extract<23:16>(v15745)
  t924 = extract<15:8>(v15745)
  t925 = extract<63:56>(v15727)
  t926 = extract<55:48>(v15727)
  t927 = extract<47:40>(v15727)
  t928 = extract<39:32>(v15727)
  t929 = extract<31:24>(v15727)
  t930 = extract<23:16>(v15727)
  t931 = extract<15:8>(v15727)
  t932 = extract<63:56>(v16041)
  t933 = extract<55:48>(v16041)
  t934 = extract<47:40>(v16041)
  t935 = extract<39:32>(v16041)
  t936 = extract<31:24>(v16041)
  t937 = extract<23:16>(v16041)
  t938 = extract<15:8>(v16041)
  t939 = extract<63:56>(v16115)
  t940 = extract<55:48>(v16115)
  t941 = extract<47:40>(v16115)
  t942 = extract<39:32>(v16115)
  t943 = extract<31:24>(v16115)
  t944 = extract<23:16>(v16115)
  t945 = extract<15:8>(v16115)
  t946 = (v16115 - 0xf)
  t947 = (v16115 - 0x20)
  t948 = (v16115 - 0x80000)
  t949 = (v35543 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c3deb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809e7402: mov rbp, rsp
    rbp = v2770;

    // 0x1809e740c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809e7417: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1809e741c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809e7425: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809e742d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1809e745d: mov r10, rdx
    r10 = v2871;

    // 0x1809e748a: mov rcx, rsi
    rcx = v2918;

    // 0x1809e748d: mov rbx, rsi
    rbx = v2918;

    // 0x1809e7490: sub rcx, rax
    rcx = t1;

    // 0x1809e74a9: add rsi, qword ptr [r12 + 0x138]
    rsi = t2;

    // 0x1809e74b8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1809e74c4: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1809e74d0: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1809e74ee: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1809e74fd: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1809e7509: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809e7515: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1809e7524: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809e7533: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1809e7542: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1809e756e: mov r11, r9
    r11 = v2805;

    // 0x1809e7571: shr r11, 0x21
    r11 = t3;

    // 0x1809e7575: lea rax, [r9 + 0x34]
    rax = t4;

    // 0x1809e7583: and rax, rcx
    rax = t5;

    // 0x1809e758a: mov ecx, r11d
    rcx = t6;

    // 0x1809e758d: adc ecx, 0
    rcx = t7;

    // 0x1809e7590: shl rcx, 0x21
    rcx = t8;

    // 0x1809e7594: or rcx, rax
    rcx = t9;

    // 0x1809e75b1: mov rax, rsi
    rax = v3050;

    // 0x1809e75b4: sub rax, rcx
    rax = t10;

    // 0x1809e75b7: add rdx, rax
    rdx = t11;

    // 0x1809e75be: mov rax, rbx
    rax = v2922;

    // 0x1809e75c1: sub rax, rcx
    rax = t12;

    // 0x1809e75c4: add rcx, rdx
    rcx = v3199;

    // 0x1809e75c7: sub rax, rdx
    rax = v3249;

    // 0x1809e75dc: mov r14, r13
    r14 = v3277;

    // 0x1809e75df: xor r14, r9
    r14 = v3279;

    // 0x1809e75f5: mov rsi, r14
    rsi = v3290;

    // 0x1809e7605: mov r10, r14
    r10 = v3290;

    // 0x1809e7624: mov rax, r13
    rax = v3277;

    // 0x1809e7627: xor rax, r12
    rax = v3379;

    // 0x1809e762e: mov rsi, rax
    rsi = v3390;

    // 0x1809e763a: mov r15, rax
    r15 = v3390;

    // 0x1809e765c: mov r9, r13
    r9 = v3277;

    // 0x1809e765f: xor r9, rax
    r9 = v3447;

    // 0x1809e7666: mov rsi, r9
    rsi = v3458;

    // 0x1809e7675: mov r14, r9
    r14 = v3458;

    // 0x1809e76ab: mov rdx, rax
    rdx = v3537;

    // 0x1809e76c3: mov r9, qword ptr [rbp - 0x40]
    r9 = v3050;

    // 0x1809e76d7: mov rsi, r13
    rsi = v3277;

    // 0x1809e7702: mov rdx, rsi
    rdx = v3577;

    // 0x1809e7705: xor rdx, r13
    rdx = v3633;

    // 0x1809e770c: mov rdi, rdx
    rdi = v3644;

    // 0x1809e7715: mov rsi, rdx
    rsi = v3644;

    // 0x1809e7755: mov rbx, rcx
    rbx = v3728;

    // 0x1809e7762: sub r12, rax
    r12 = v3753;

    // 0x1809e7768: add r15, rax
    r15 = v3769;

    // 0x1809e776b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2841;

    // 0x1809e776f: mov r13, qword ptr [rbp - 0x28]
    r13 = v2871;

    // 0x1809e7773: or rsi, r13
    rsi = v3785;

    // 0x1809e7776: imul r12, rsi
    r12 = v3761;

    // 0x1809e778b: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x1809e778f: add rax, 0x30
    rax = t13;

    // 0x1809e779d: and rax, rdx
    rax = t14;

    // 0x1809e77a4: adc r11d, 0
    r11 = t15;

    // 0x1809e77a8: shl r11, 0x21
    r11 = t16;

    // 0x1809e77ac: or r11, rax
    r11 = t17;

    // 0x1809e77b9: mov rax, r10
    rax = v3810;

    // 0x1809e77c6: mov rdi, r10
    rdi = v3810;

    // 0x1809e77d7: or rdi, rdx
    rdi = v3875;

    // 0x1809e77e4: sub rdi, r11
    rdi = t18;

    // 0x1809e77ef: add rax, rdi
    rax = v3931;

    // 0x1809e77fb: sub rdx, r11
    rdx = t19;

    // 0x1809e77fe: lea rdi, [rax + r11]
    rdi = v3855;

    // 0x1809e7802: sub rdx, rax
    rdx = v3968;

    // 0x1809e7817: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2822;

    // 0x1809e7835: sub rax, r14
    rax = v4021;

    // 0x1809e7838: imul rax, rsi
    rax = v4033;

    // 0x1809e783f: add r11, r14
    r11 = v4045;

    // 0x1809e7845: mov rbx, rdi
    rbx = v3994;

    // 0x1809e7854: mov rdi, rdx
    rdi = v3990;

    // 0x1809e7868: mov r8, qword ptr [rbp - 0x10]
    r8 = v3277;

    // 0x1809e7891: mov rax, rdi
    rax = v4184;

    // 0x1809e7894: mov r12, rdi
    r12 = v4184;

    // 0x1809e7897: xor rax, r15
    rax = v4192;

    // 0x1809e789e: mov rdx, rbx
    rdx = v4069;

    // 0x1809e78a7: mov rdi, rax
    rdi = v4205;

    // 0x1809e78ba: mov r14, rax
    r14 = v4205;

    // 0x1809e78d2: mov r8, r12
    r8 = v4196;

    // 0x1809e78d5: xor r8, rdx
    r8 = v4274;

    // 0x1809e78dc: mov rdi, r8
    rdi = v4285;

    // 0x1809e78eb: mov rax, r8
    rax = v4285;

    // 0x1809e790d: mov r8, r12
    r8 = v4196;

    // 0x1809e7910: xor r8, rdx
    r8 = v4349;

    // 0x1809e7917: mov rdi, r8
    rdi = v4360;

    // 0x1809e7922: mov r15, r8
    r15 = v4360;

    // 0x1809e7969: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3037;

    // 0x1809e796d: sub r15, rsi
    r15 = t20;

    // 0x1809e7970: mov rdx, r12
    rdx = v4196;

    // 0x1809e798b: mov rax, rdi
    rax = v4439;

    // 0x1809e798e: or rax, rcx
    rax = v4401;

    // 0x1809e799f: xor rdx, rax
    rdx = v4516;

    // 0x1809e79a6: mov rdi, rdx
    rdi = v4525;

    // 0x1809e79c0: mov r8, rdx
    r8 = v4525;

    // 0x1809e79fa: imul r15, rax
    r15 = v4461;

    // 0x1809e79fe: mov r14, rax
    r14 = v4624;

    // 0x1809e7a08: sub rax, r10
    rax = v4637;

    // 0x1809e7a10: add r15, rsi
    r15 = t21;

    // 0x1809e7a13: sub r10, r15
    r10 = t22;

    // 0x1809e7a16: add r10, rax
    r10 = v4659;

    // 0x1809e7a23: mov r8, qword ptr [rbp - 0x20]
    r8 = v2822;

    // 0x1809e7a2a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3050;

    // 0x1809e7a2e: mov rcx, rdi
    rcx = v4686;

    // 0x1809e7a31: sub rcx, r15
    rcx = t23;

    // 0x1809e7a34: add rcx, rax
    rcx = t24;

    // 0x1809e7a3c: sub rcx, r10
    rcx = v4698;

    // 0x1809e7a49: add rax, rcx
    rax = t25;

    // 0x1809e7a4c: add r10, r15
    r10 = v4651;

    // 0x1809e7a4f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2871;

    // 0x1809e7a7f: mov rdi, rax
    rdi = v4773;

    // 0x1809e7aa9: imul rax, qword ptr [rbp - 0x48]
    rax = t26;

    // 0x1809e7aae: imul rcx, rax
    rcx = t27;

    // 0x1809e7ac3: mov edx, ecx
    rdx = t28;

    // 0x1809e7ac5: and edx, r9d
    rdx = t29;

    // 0x1809e7ac8: lea edi, [rsi + rcx]
    rdi = t30;

    // 0x1809e7acb: and edi, r9d
    rdi = t31;

    // 0x1809e7ace: mov rax, rsi
    rax = v4742;

    // 0x1809e7ad5: mov r10, rcx
    r10 = v4815;

    // 0x1809e7ad8: shr r10, 0x1c
    r10 = t32;

    // 0x1809e7adc: mov r11d, r10d
    r11 = t33;

    // 0x1809e7adf: and r11d, r9d
    r11 = t34;

    // 0x1809e7aee: add r10d, eax
    r10 = t35;

    // 0x1809e7af1: and r9d, r10d
    r9 = t36;

    // 0x1809e7af4: shl r10, 0x1c
    r10 = t37;

    // 0x1809e7af8: or rdi, r10
    rdi = t38;

    // 0x1809e7afb: mov rdx, rsi
    rdx = v4742;

    // 0x1809e7b02: shr rcx, 0x38
    rcx = t39;

    // 0x1809e7b06: add cl, dl
    rcx = v4952;

    // 0x1809e7b1c: add r8b, cl
    r8 = t40;

    // 0x1809e7b29: and rcx, rdi
    rcx = t41;

    // 0x1809e7b2c: movzx eax, r8b
    rax = t42;

    // 0x1809e7b30: shl rax, 0x38
    rax = t43;

    // 0x1809e7b34: or rcx, rax
    rcx = t44;

    // 0x1809e7b48: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3277;

    // 0x1809e7b4c: mov rdx, rbx
    rdx = v5048;

    // 0x1809e7b4f: xor rdx, rax
    rdx = v5046;

    // 0x1809e7b56: mov rdi, rdx
    rdi = v5059;

    // 0x1809e7b63: mov r9, rdx
    r9 = v5059;

    // 0x1809e7b82: mov rdx, rbx
    rdx = v5048;

    // 0x1809e7b85: xor rdx, rax
    rdx = v5107;

    // 0x1809e7b8c: mov rdi, rdx
    rdi = v5118;

    // 0x1809e7b95: mov r8, rdx
    r8 = v5118;

    // 0x1809e7bb7: mov rdx, rbx
    rdx = v5048;

    // 0x1809e7bba: xor rdx, rax
    rdx = v5171;

    // 0x1809e7bc1: mov rdi, rdx
    rdi = v5182;

    // 0x1809e7bd7: mov r8, rdx
    r8 = v5182;

    // 0x1809e7c0d: mov rdx, r14
    rdx = v4635;

    // 0x1809e7c10: imul rdx, rcx
    rdx = v5253;

    // 0x1809e7c2f: mov rdx, rbx
    rdx = v5048;

    // 0x1809e7c32: xor rdx, rax
    rdx = v5299;

    // 0x1809e7c39: mov rdi, rdx
    rdi = v5310;

    // 0x1809e7c42: mov r10, rdx
    r10 = v5310;

    // 0x1809e7c78: mov rdx, rbx
    rdx = v5048;

    // 0x1809e7c7b: xor rdx, r11
    rdx = v5382;

    // 0x1809e7c82: mov rdi, rdx
    rdi = v5393;

    // 0x1809e7c8b: mov r10, rdx
    r10 = v5393;

    // 0x1809e7cad: mov r14, rsi
    r14 = v4742;

    // 0x1809e7cb0: mov rax, rsi
    rax = v4742;

    // 0x1809e7cb3: xor rax, rdi
    rax = v5453;

    // 0x1809e7cba: mov rsi, rax
    rsi = v5466;

    // 0x1809e7cce: mov r9, rax
    r9 = v5466;

    // 0x1809e7cfa: mov rdx, r14
    rdx = v5455;

    // 0x1809e7cfd: xor rdx, rax
    rdx = v5533;

    // 0x1809e7d04: mov rsi, rdx
    rsi = v5544;

    // 0x1809e7d0d: mov r11, rdx
    r11 = v5544;

    // 0x1809e7d36: mov r10, rax
    r10 = v5603;

    // 0x1809e7d4a: mov rdx, r14
    rdx = v5455;

    // 0x1809e7d4d: xor rdx, rax
    rdx = v5623;

    // 0x1809e7d54: mov rsi, rdx
    rsi = v5634;

    // 0x1809e7d5d: mov rdi, rdx
    rdi = v5634;

    // 0x1809e7d6b: xor rdi, rdx
    rdi = v5634;

    // 0x1809e7d82: mov rdx, rax
    rdx = v5689;

    // 0x1809e7d9f: imul r9, qword ptr [rbp - 0xd8]
    r9 = v5713;

    // 0x1809e7db5: mov rax, qword ptr [rbp - 0x20]
    rax = v2822;

    // 0x1809e7db9: mov r15, qword ptr [rbp - 0x38]
    r15 = v2916;

    // 0x1809e7dc4: sub r9, r13
    r9 = v5715;

    // 0x1809e7ddc: mov rax, qword ptr [rbp - 0x50]
    rax = v3741;

    // 0x1809e7de7: mov r13, r9
    r13 = v5764;

    // 0x1809e7dea: sub r13, rcx
    r13 = v5817;

    // 0x1809e7e02: mov rax, r10
    rax = v5610;

    // 0x1809e7e15: mov rbx, r14
    rbx = v5455;

    // 0x1809e7e18: mov r12, r14
    r12 = v5455;

    // 0x1809e7e1b: xor rbx, rdx
    rbx = v5863;

    // 0x1809e7e22: mov rsi, rbx
    rsi = v5876;

    // 0x1809e7e2e: mov r14, rbx
    r14 = v5876;

    // 0x1809e7e3f: xor r14, rbx
    r14 = v5876;

    // 0x1809e7e73: mov rbx, r12
    rbx = v5867;

    // 0x1809e7e76: xor rbx, rdx
    rbx = v5971;

    // 0x1809e7e7d: mov rsi, rbx
    rsi = v5982;

    // 0x1809e7e85: mov r14, rbx
    r14 = v5982;

    // 0x1809e7e93: mov r10, rax
    r10 = v5967;

    // 0x1809e7e9d: xor r14, rbx
    r14 = v5982;

    // 0x1809e7eb2: sub rax, qword ptr [rbp - 0x10]
    rax = v6066;

    // 0x1809e7eb6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5837;

    // 0x1809e7eba: sub rax, rcx
    rax = v6068;

    // 0x1809e7ed9: sub r13, rax
    r13 = v5819;

    // 0x1809e7ee6: mov r8, r12
    r8 = v5867;

    // 0x1809e7ee9: xor r12, rdi
    r12 = v6121;

    // 0x1809e7ef0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2822;

    // 0x1809e7efa: mov rsi, r12
    rsi = v6132;

    // 0x1809e7eff: shr rsi, cl
    rsi = v6155;

    // 0x1809e7f08: mov r15, r12
    r15 = v6132;

    // 0x1809e7f2c: mov rsi, r8
    rsi = v6123;

    // 0x1809e7f2f: xor rsi, r13
    rsi = v6211;

    // 0x1809e7f36: mov r10, rsi
    r10 = v6222;

    // 0x1809e7f3b: shr r10, cl
    r10 = v6226;

    // 0x1809e7f3e: mov r14, rsi
    r14 = v6222;

    // 0x1809e7f60: mov r12, r8
    r12 = v6123;

    // 0x1809e7f63: mov rdi, r8
    rdi = v6123;

    // 0x1809e7f66: xor r12, r10
    r12 = v6275;

    // 0x1809e7f6d: mov rsi, r12
    rsi = v6288;

    // 0x1809e7f72: shr rsi, cl
    rsi = v6292;

    // 0x1809e7f7c: mov r13, r12
    r13 = v6288;

    // 0x1809e7f96: xor r13, r12
    r13 = v6288;

    // 0x1809e7fad: mov r10, qword ptr [rbp - 0x20]
    r10 = v2822;

    // 0x1809e7fbc: mov r8, qword ptr [rbp - 0x28]
    r8 = v2871;

    // 0x1809e7fe0: mov r12, rdi
    r12 = v6279;

    // 0x1809e7fe3: xor r12, r10
    r12 = v6420;

    // 0x1809e7fea: mov rsi, r12
    rsi = v6431;

    // 0x1809e7fef: shr rsi, cl
    rsi = v6435;

    // 0x1809e7ff2: mov r13, r12
    r13 = v6431;

    // 0x1809e8028: mov r12, rsi
    r12 = v6507;

    // 0x1809e8035: mov r13, rdi
    r13 = v6279;

    // 0x1809e803f: mov r15, rdi
    r15 = v6279;

    // 0x1809e8042: xor r15, r10
    r15 = v6516;

    // 0x1809e8049: mov rsi, r15
    rsi = v6540;

    // 0x1809e804e: shr rsi, cl
    rsi = v6544;

    // 0x1809e8051: mov rax, r15
    rax = v6540;

    // 0x1809e805e: xor rax, r15
    rax = v6540;

    // 0x1809e8072: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5782;

    // 0x1809e8076: sub r9, rdx
    r9 = v6604;

    // 0x1809e8079: sub r9, qword ptr [rbp - 0x58]
    r9 = v6614;

    // 0x1809e807d: sub r9, r11
    r9 = v6622;

    // 0x1809e8080: sub r9, rbx
    r9 = v6630;

    // 0x1809e8090: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5268;

    // 0x1809e809e: add rcx, qword ptr [rbp - 0x108]
    rcx = v6658;

    // 0x1809e80a5: add rcx, rdx
    rcx = v6666;

    // 0x1809e80a8: add rcx, qword ptr [rbp - 0x100]
    rcx = v6674;

    // 0x1809e80af: add rcx, rbx
    rcx = v6682;

    // 0x1809e80b2: mov rdx, rcx
    rdx = v6690;

    // 0x1809e80c6: add rcx, rax
    rcx = v6702;

    // 0x1809e80db: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x1809e80df: sub rax, rsi
    rax = t45;

    // 0x1809e80ec: add rcx, rax
    rcx = t46;

    // 0x1809e80ef: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4595;

    // 0x1809e80f6: or rdi, qword ptr [rbp - 0x90]
    rdi = v4401;

    // 0x1809e8107: or rdi, qword ptr [rbp - 0x98]
    rdi = v4439;

    // 0x1809e8116: mov r8, qword ptr [rbp - 0x40]
    r8 = v5428;

    // 0x1809e8121: mov r10, qword ptr [rbp - 0x50]
    r10 = v5799;

    // 0x1809e8125: mov rbx, r10
    rbx = v6818;

    // 0x1809e8128: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5746;

    // 0x1809e812c: or rbx, rdi
    rbx = v6822;

    // 0x1809e812f: mov r11, qword ptr [rbp - 0x38]
    r11 = v6019;

    // 0x1809e8133: or rbx, r11
    rbx = v6831;

    // 0x1809e8147: mov rdx, rsi
    rdx = v6742;

    // 0x1809e814a: mov r9, rsi
    r9 = v6742;

    // 0x1809e814d: imul rdx, r14
    rdx = t47;

    // 0x1809e8151: sub rdx, rcx
    rdx = v6857;

    // 0x1809e8158: add rdx, rcx
    rdx = v6814;

    // 0x1809e8165: imul rsi, r9
    rsi = t48;

    // 0x1809e8169: sub rsi, rdx
    rsi = v6883;

    // 0x1809e8176: imul rbx, r9
    rbx = t49;

    // 0x1809e817a: sub rbx, rdx
    rbx = v6897;

    // 0x1809e817d: lea rcx, [rdx + r9]
    rcx = v6855;

    // 0x1809e8181: mov r9, qword ptr [rbp - 0x30]
    r9 = v6394;

    // 0x1809e8189: add rcx, rsi
    rcx = v6909;

    // 0x1809e818c: sub rbx, rsi
    rbx = v6901;

    // 0x1809e8193: add rbx, rcx
    rbx = v6917;

    // 0x1809e819d: mov rcx, r13
    rcx = v6518;

    // 0x1809e81a0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2985;

    // 0x1809e81a7: sub rcx, rdx
    rcx = t50;

    // 0x1809e81b8: mov r15, qword ptr [rbp - 0x18]
    r15 = v4542;

    // 0x1809e81c0: sub rax, rdx
    rax = t50;

    // 0x1809e81c3: sub rax, rcx
    rax = v6980;

    // 0x1809e81ca: mov rbx, rdi
    rbx = v6822;

    // 0x1809e81cd: add rax, rcx
    rax = v6968;

    // 0x1809e81da: imul rsi, rdx
    rsi = t51;

    // 0x1809e81de: lea rcx, [rax + rdx]
    rcx = v6958;

    // 0x1809e81e2: or r11, r9
    r11 = v6911;

    // 0x1809e81e5: mov rdx, r11
    rdx = v7018;

    // 0x1809e81e8: mov r14, r11
    r14 = v7018;

    // 0x1809e81eb: or rdx, r10
    rdx = v6818;

    // 0x1809e81f5: mov r13, r10
    r13 = v6818;

    // 0x1809e81f8: sub rsi, rax
    rsi = v7012;

    // 0x1809e8202: add rcx, rax
    rcx = v7016;

    // 0x1809e8205: sub rsi, rax
    rsi = v7049;

    // 0x1809e820c: add rsi, rcx
    rsi = v7069;

    // 0x1809e8220: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4196;

    // 0x1809e8235: mov rdx, rcx
    rdx = v7110;

    // 0x1809e8243: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2998;

    // 0x1809e824a: lea rcx, [rdx + r11]
    rcx = v7135;

    // 0x1809e824e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4635;

    // 0x1809e8255: imul rdi, rcx
    rdi = v7137;

    // 0x1809e8259: sub rsi, rdi
    rsi = t52;

    // 0x1809e8260: add rsi, rdi
    rsi = v7141;

    // 0x1809e826d: imul rdi, r11
    rdi = t53;

    // 0x1809e827b: imul r8, r11
    r8 = t54;

    // 0x1809e8289: imul r10, r11
    r10 = t55;

    // 0x1809e828d: add rax, rsi
    rax = v7157;

    // 0x1809e8290: sub rdi, rsi
    rdi = t56;

    // 0x1809e8293: sub r8, rsi
    r8 = t57;

    // 0x1809e8296: sub rcx, rsi
    rcx = t58;

    // 0x1809e8299: sub r10, rsi
    r10 = t59;

    // 0x1809e829c: add rdi, rdx
    rdi = v7191;

    // 0x1809e829f: add r8, rdx
    r8 = v7199;

    // 0x1809e82a2: add r10, rdx
    r10 = v7215;

    // 0x1809e82a9: add rax, rdi
    rax = v7183;

    // 0x1809e82ac: sub r8, rdi
    r8 = v7231;

    // 0x1809e82af: sub rcx, rdi
    rcx = v7207;

    // 0x1809e82b2: sub r10, rdi
    r10 = v7239;

    // 0x1809e82b9: add rax, r8
    rax = v7251;

    // 0x1809e82bc: sub rcx, r8
    rcx = v7267;

    // 0x1809e82bf: sub r10, r8
    r10 = v7275;

    // 0x1809e82c6: mov r13, r14
    r13 = v7027;

    // 0x1809e82cd: add rax, rcx
    rax = v7287;

    // 0x1809e82d0: sub r10, rcx
    r10 = v7303;

    // 0x1809e82d7: add r10, rax
    r10 = v7328;

    // 0x1809e82e1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5949;

    // 0x1809e82fd: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3011;

    // 0x1809e8308: mov r8, qword ptr [rbp - 0x78]
    r8 = v2841;

    // 0x1809e8336: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3699;

    // 0x1809e8359: mov r14, rbx
    r14 = v7489;

    // 0x1809e835c: or r14, r9
    r14 = v7496;

    // 0x1809e8371: add rsi, rdx
    rsi = v7382;

    // 0x1809e8386: add r14, rdx
    r14 = v7525;

    // 0x1809e838d: add r14, rsi
    r14 = v7515;

    // 0x1809e8393: or rcx, r12
    rcx = v7553;

    // 0x1809e839a: or rcx, r13
    rcx = v7560;

    // 0x1809e83a7: imul rax, rcx
    rax = v7585;

    // 0x1809e83b8: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v3024;

    // 0x1809e83c7: mov rax, r12
    rax = v6514;

    // 0x1809e83ca: or rax, r9
    rax = v6911;

    // 0x1809e83d1: or rbx, rax
    rbx = v7489;

    // 0x1809e83e5: imul rax, rbx
    rax = v7654;

    // 0x1809e83f6: imul rcx, qword ptr [rbp - 0x70]
    rcx = v3037;

    // 0x1809e840c: imul r9, qword ptr [rbp - 0x48]
    r9 = t60;

    // 0x1809e8416: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3990;

    // 0x1809e841d: mov r11, rsi
    r11 = v7700;

    // 0x1809e8423: mov rdx, r15
    rdx = v6974;

    // 0x1809e8426: mov r12, r15
    r12 = v6974;

    // 0x1809e843a: mov rdi, r9
    rdi = v7694;

    // 0x1809e8447: and rdi, rax
    rdi = t61;

    // 0x1809e844e: mov rax, r12
    rax = v7715;

    // 0x1809e845c: mov r8, r12
    r8 = v7715;

    // 0x1809e8463: mov rbx, r8
    rbx = v7791;

    // 0x1809e846a: add rbx, rax
    rbx = v7774;

    // 0x1809e846d: mov rcx, rdx
    rcx = v7743;

    // 0x1809e8474: mov rdi, rcx
    rdi = v7814;

    // 0x1809e847b: add rdi, rbx
    rdi = v7804;

    // 0x1809e848e: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6279;

    // 0x1809e8495: lea rax, [r9 + r13]
    rax = v7694;

    // 0x1809e8499: add rdi, rax
    rdi = v7853;

    // 0x1809e84a6: and rax, r15
    rax = t62;

    // 0x1809e84a9: and rdi, r15
    rdi = t63;

    // 0x1809e84af: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4542;

    // 0x1809e84bf: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3990;

    // 0x1809e84d8: shr r9, 0x28
    r9 = t64;

    // 0x1809e84e3: mov rsi, r10
    rsi = v7844;

    // 0x1809e8504: mov r15, qword ptr [rbp - 0x148]
    r15 = v4819;

    // 0x1809e850b: mov r13, qword ptr [rbp - 0x140]
    r13 = v5028;

    // 0x1809e8525: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x1809e852c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6714;

    // 0x1809e8534: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6937;

    // 0x1809e8540: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7089;

    // 0x1809e854c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7348;

    // 0x1809e8563: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7601;

    // 0x1809e8572: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7670;

    // 0x1809e8589: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7938;

    // 0x1809e8590: adc ecx, dword ptr [rbp - 0xd0]
    rcx = t65;

    // 0x1809e8599: adc esi, ecx
    rsi = t66;

    // 0x1809e859b: add esi, r9d
    rsi = t66;

    // 0x1809e859e: shl rsi, 0x28
    rsi = t67;

    // 0x1809e85a2: or rsi, rdi
    rsi = t68;

    // 0x1809e85af: imul rcx, rsi
    rcx = t69;

    // 0x1809e85b3: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3063;

    // 0x1809e85ba: sub rcx, rsi
    rcx = t70;

    // 0x1809e85bd: mov r14, qword ptr [rbp - 0x68]
    r14 = v5746;

    // 0x1809e85cf: imul rax, rsi
    rax = t71;

    // 0x1809e85d3: sub rax, rcx
    rax = v8241;

    // 0x1809e85d6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5799;

    // 0x1809e85de: add rax, rcx
    rax = v8235;

    // 0x1809e85eb: imul rcx, rsi
    rcx = t72;

    // 0x1809e85f9: imul rdx, rsi
    rdx = t73;

    // 0x1809e85fd: add rsi, rax
    rsi = v8223;

    // 0x1809e8600: sub rcx, rax
    rcx = v8269;

    // 0x1809e8603: sub rdx, rax
    rdx = v8275;

    // 0x1809e860e: add rsi, rax
    rsi = v8279;

    // 0x1809e8611: sub rcx, rax
    rcx = v8287;

    // 0x1809e8614: sub rdx, rax
    rdx = v8295;

    // 0x1809e861c: add rsi, rcx
    rsi = v8315;

    // 0x1809e861f: sub rdx, rcx
    rdx = v8331;

    // 0x1809e8622: mov r8, qword ptr [rbp - 0x60]
    r8 = v6514;

    // 0x1809e862a: add rdx, rsi
    rdx = v8343;

    // 0x1809e863f: imul rax, qword ptr [rbp - 0xc8]
    rax = v8384;

    // 0x1809e8654: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2886;

    // 0x1809e865b: imul rcx, rdi
    rcx = v8400;

    // 0x1809e8667: mov r15, qword ptr [rbp - 0x98]
    r15 = v6833;

    // 0x1809e866e: mov rax, r15
    rax = v8417;

    // 0x1809e8671: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3076;

    // 0x1809e868a: add rcx, rsi
    rcx = v8421;

    // 0x1809e8697: imul rdx, rsi
    rdx = t74;

    // 0x1809e86a9: add rsi, rdx
    rsi = v8443;

    // 0x1809e86b1: add rsi, rcx
    rsi = v8433;

    // 0x1809e86ca: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7401;

    // 0x1809e86ce: or rdx, r8
    rdx = v8490;

    // 0x1809e86d1: or rdx, qword ptr [rbp - 0xb0]
    rdx = v8492;

    // 0x1809e86dc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2953;

    // 0x1809e86e3: imul rcx, rdx
    rcx = v8517;

    // 0x1809e86e7: add rcx, rax
    rcx = t75;

    // 0x1809e870e: mov r9, qword ptr [rbp - 0x180]
    r9 = v3128;

    // 0x1809e8723: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2792;

    // 0x1809e872d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4635;

    // 0x1809e8734: imul rax, rsi
    rax = v8566;

    // 0x1809e8742: imul r11, rsi
    r11 = v8580;

    // 0x1809e8746: imul rcx, rsi
    rcx = v8546;

    // 0x1809e8760: add rcx, rdx
    rcx = v8558;

    // 0x1809e8787: add rdi, rdx
    rdi = v8621;

    // 0x1809e878a: add r9, rdx
    r9 = v8621;

    // 0x1809e8797: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3089;

    // 0x1809e87a2: add rsi, r9
    rsi = v8645;

    // 0x1809e87a5: add rdx, r9
    rdx = v8645;

    // 0x1809e87a8: mov r13, qword ptr [rbp - 0x40]
    r13 = v5428;

    // 0x1809e87b0: add rcx, rdi
    rcx = v8679;

    // 0x1809e87b3: sub rsi, rdi
    rsi = v8661;

    // 0x1809e87b6: sub rdx, rdi
    rdx = v8669;

    // 0x1809e87b9: mov rdi, rsi
    rdi = v8691;

    // 0x1809e87c0: add rcx, rdi
    rcx = v8709;

    // 0x1809e87c3: sub rdx, rdi
    rdx = v8699;

    // 0x1809e87c6: sub rsi, rdi
    rsi = v8691;

    // 0x1809e87cd: add rcx, rdx
    rcx = v8737;

    // 0x1809e87d0: sub rsi, rdx
    rsi = v8729;

    // 0x1809e87d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7027;

    // 0x1809e87d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v6514;

    // 0x1809e87db: or rdx, r10
    rdx = v8759;

    // 0x1809e87e2: add rsi, rcx
    rsi = v8741;

    // 0x1809e87f7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3990;

    // 0x1809e8810: add rdx, qword ptr [rbp - 0x190]
    rdx = v3102;

    // 0x1809e8817: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8805;

    // 0x1809e881c: add rdx, rcx
    rdx = v8813;

    // 0x1809e8835: mov r9, qword ptr [rbp - 0x198]
    r9 = v3115;

    // 0x1809e883c: mov rsi, r15
    rsi = v8417;

    // 0x1809e8851: mov rdi, rsi
    rdi = v8849;

    // 0x1809e8862: sub rcx, r9
    rcx = v8838;

    // 0x1809e8872: add rdx, r9
    rdx = v8845;

    // 0x1809e8883: add rdi, rsi
    rdi = v8877;

    // 0x1809e8886: add rcx, rsi
    rcx = v8863;

    // 0x1809e8889: mov r15, qword ptr [rbp - 0x30]
    r15 = v6394;

    // 0x1809e8891: add rdx, rdi
    rdx = v8917;

    // 0x1809e8894: sub rcx, rdi
    rcx = v8907;

    // 0x1809e889b: add rcx, rdx
    rcx = v8921;

    // 0x1809e88b3: mov r9, r14
    r9 = v8233;

    // 0x1809e88ba: add rcx, rax
    rcx = v8576;

    // 0x1809e88bd: mov rax, r8
    rax = v8564;

    // 0x1809e88db: add rcx, rdx
    rcx = v8976;

    // 0x1809e88de: sub rax, rdx
    rax = v8994;

    // 0x1809e88ee: mov r14, qword ptr [rbp - 0x38]
    r14 = v6019;

    // 0x1809e88f6: add rcx, rdx
    rcx = v9016;

    // 0x1809e88f9: sub rax, rdx
    rax = v9024;

    // 0x1809e890d: sub rax, rdx
    rax = v9056;

    // 0x1809e891d: add rdx, rcx
    rdx = v9048;

    // 0x1809e8931: add rax, rsi
    rax = v9106;

    // 0x1809e894a: add rax, r8
    rax = v8564;

    // 0x1809e895b: lea rdx, [rcx + r8]
    rdx = v8564;

    // 0x1809e896c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6048;

    // 0x1809e897a: sub rdi, rsi
    rdi = v9171;

    // 0x1809e898e: sub rcx, rsi
    rcx = v9153;

    // 0x1809e8991: sub rcx, rdx
    rcx = v9205;

    // 0x1809e899e: add rdi, rcx
    rdi = v9221;

    // 0x1809e89af: add rsi, rcx
    rsi = v9233;

    // 0x1809e89b2: add rsi, rdx
    rsi = v9201;

    // 0x1809e89bf: add rcx, rsi
    rcx = v9253;

    // 0x1809e89c6: add rcx, rdi
    rcx = v9255;

    // 0x1809e89e9: add rdx, rcx
    rdx = v9292;

    // 0x1809e89fd: add rcx, rdx
    rcx = v9304;

    // 0x1809e8a19: mov r8, qword ptr [rbp - 0x18]
    r8 = v8586;

    // 0x1809e8a24: sub r8, rax
    r8 = v9345;

    // 0x1809e8a38: sub r8, rcx
    r8 = v9359;

    // 0x1809e8a4c: sub r8, rdx
    r8 = v9381;

    // 0x1809e8a60: sub r8, rsi
    r8 = v9403;

    // 0x1809e8a74: sub r8, rdi
    r8 = v9425;

    // 0x1809e8a77: mov r9, r8
    r9 = v9447;

    // 0x1809e8a8b: add rax, r11
    rax = v9335;

    // 0x1809e8a8e: add rax, rcx
    rax = v9471;

    // 0x1809e8a91: add rax, rdx
    rax = v9479;

    // 0x1809e8a94: add rax, rsi
    rax = v9487;

    // 0x1809e8a97: add rax, rdi
    rax = v9495;

    // 0x1809e8a9a: add rax, r8
    rax = v9503;

    // 0x1809e8ab5: pop rbp
    rbp = v2057;

    // 0x180bf83fe: mov rbp, rsp
    rbp = v9550;

    // 0x180bf8408: mov r10, qword ptr [r12 + 0x78]
    r10 = v8081;

    // 0x180bf840d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9118;

    // 0x180bf8449: mov rcx, r12
    rcx = v8053;

    // 0x180bf8453: mov r12, rdx
    r12 = v9574;

    // 0x180bf845e: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2398;

    // 0x180bf8473: mov rcx, r14
    rcx = v9675;

    // 0x180bf84a7: mov rdx, r10
    rdx = v9572;

    // 0x180bf84aa: mov rbx, r10
    rbx = v9572;

    // 0x180bf84ad: xor rbx, r8
    rbx = t76;

    // 0x180bf84b0: imul rbx, r8
    rbx = t77;

    // 0x180bf84bf: mov rsi, rbx
    rsi = v9745;

    // 0x180bf84c5: shr rsi, cl
    rsi = t78;

    // 0x180bf84d3: mov r11, rbx
    r11 = v9745;

    // 0x180bf84d9: shr r11, cl
    r11 = t79;

    // 0x180bf84dc: mov ecx, esi
    rcx = t80;

    // 0x180bf84de: shr r11, cl
    r11 = t81;

    // 0x180bf84eb: mov rsi, rdx
    rsi = v9734;

    // 0x180bf84ee: xor rsi, rdi
    rsi = t82;

    // 0x180bf84f1: imul rsi, rdi
    rsi = t83;

    // 0x180bf84f5: mov rax, rsi
    rax = v9826;

    // 0x180bf84fb: shr rax, cl
    rax = t84;

    // 0x180bf84fe: xor r11, rbx
    r11 = t85;

    // 0x180bf8501: imul r11, r8
    r11 = t86;

    // 0x180bf8505: mov r8, rsi
    r8 = v9826;

    // 0x180bf850b: shr r8, cl
    r8 = t87;

    // 0x180bf850e: mov ecx, eax
    rcx = t88;

    // 0x180bf8510: shr r8, cl
    r8 = t89;

    // 0x180bf8513: xor r8, rsi
    r8 = t90;

    // 0x180bf8516: imul r8, rdi
    r8 = t91;

    // 0x180bf851a: xor r8, r11
    r8 = t92;

    // 0x180bf8527: mov rbx, rdx
    rbx = v9734;

    // 0x180bf852e: xor rbx, rax
    rbx = t93;

    // 0x180bf8531: imul rbx, rax
    rbx = t94;

    // 0x180bf8535: mov rsi, rbx
    rsi = v9913;

    // 0x180bf8542: shr rsi, cl
    rsi = t95;

    // 0x180bf8545: mov r13, rbx
    r13 = v9913;

    // 0x180bf854f: shr r13, cl
    r13 = t96;

    // 0x180bf8552: mov ecx, esi
    rcx = t97;

    // 0x180bf8554: shr r13, cl
    r13 = t98;

    // 0x180bf8561: xor rcx, r8
    rcx = t99;

    // 0x180bf8564: xor r13, rbx
    r13 = t100;

    // 0x180bf8567: imul r13, rax
    r13 = t101;

    // 0x180bf856b: xor r13, r11
    r13 = t102;

    // 0x180bf8578: xor rax, r13
    rax = t103;

    // 0x180bf8581: or rax, rcx
    rax = t104;

    // 0x180bf8584: sete bl
    rbx = t105;

    // 0x180bf8591: xor rdx, rax
    rdx = t106;

    // 0x180bf8594: imul rdx, rax
    rdx = t107;

    // 0x180bf8598: mov rsi, rdx
    rsi = v10024;

    // 0x180bf859d: shr rsi, cl
    rsi = t108;

    // 0x180bf85a0: mov r13, rdx
    r13 = v10024;

    // 0x180bf85a6: shr r13, cl
    r13 = t109;

    // 0x180bf85a9: mov ecx, esi
    rcx = t110;

    // 0x180bf85ab: shr r13, cl
    r13 = t111;

    // 0x180bf85ae: xor r13, rdx
    r13 = t112;

    // 0x180bf85b1: imul r13, rax
    r13 = t113;

    // 0x180bf85b5: xor r13, r11
    r13 = t114;

    // 0x180bf85ca: sete cl
    rcx = t115;

    // 0x180bf85cd: and ecx, ebx
    rcx = t116;

    // 0x180bf85dd: imul rax, rcx
    rax = t117;

    // 0x180bf85e1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8053;

    // 0x180bf85e8: add rax, qword ptr [r15 + 0x50]
    rax = t118;

    // 0x180bf85f3: mov rax, qword ptr [r15]
    rax = v8055;

    // 0x180bf85fd: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x180bf8605: mov rax, qword ptr [r15 + 0x38]
    rax = v8068;

    // 0x180bf8610: mov rax, qword ptr [r15 + 0x80]
    rax = v8094;

    // 0x180bf861e: mov rax, qword ptr [r15 + 0x88]
    rax = v7545;

    // 0x180bf862c: mov rax, qword ptr [r15 + 0xb8]
    rax = v8131;

    // 0x180bf863a: mov rax, qword ptr [r15 + 0xc8]
    rax = v8365;

    // 0x180bf8645: mov rax, qword ptr [r15 + 0xf8]
    rax = v8402;

    // 0x180bf8653: mov rsi, qword ptr [r15 + 0x120]
    rsi = v8465;

    // 0x180bf8661: mov rax, qword ptr [r15 + 0x138]
    rax = v8523;

    // 0x180bf86a4: mov rcx, qword ptr [r15 + 0x170]
    rcx = v8772;

    // 0x180bf86ab: mov rax, qword ptr [r15 + 0x178]
    rax = v8817;

    // 0x180bf86d5: mov rax, qword ptr [r15 + 0x190]
    rax = v8941;

    // 0x180bf86e3: mov rdx, qword ptr [r15 + 0xa0]
    rdx = v8118;

    // 0x180bf86ea: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9713;

    // 0x180bf8702: mov rax, r14
    rax = v9675;

    // 0x180bf8715: and rdx, rbx
    rdx = t119;

    // 0x180bf871f: mov rbx, r8
    rbx = v10410;

    // 0x180bf8722: mov r10, qword ptr [rbp - 0x18]
    r10 = v9647;

    // 0x180bf8764: sub rax, rbx
    rax = v10502;

    // 0x180bf878c: sub r8, rbx
    r8 = v10410;

    // 0x180bf878f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9660;

    // 0x180bf8796: add rsi, rbx
    rsi = v10561;

    // 0x180bf8799: sub r8, r13
    r8 = v10551;

    // 0x180bf879c: add rsi, r13
    rsi = v10569;

    // 0x180bf87a3: add rsi, r8
    rsi = v10585;

    // 0x180bf87d0: mov r15, rcx
    r15 = v10320;

    // 0x180bf87e0: mov r13, rdx
    r13 = v10491;

    // 0x180bf8805: mov rsi, r14
    rsi = v9675;

    // 0x180bf881f: add rax, r8
    rax = v10727;

    // 0x180bf8857: mov rsi, r14
    rsi = v9675;

    // 0x180bf8871: add rax, r8
    rax = v10808;

    // 0x180bf887e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10255;

    // 0x180bf8893: mov rax, r14
    rax = v9675;

    // 0x180bf88ba: sub rax, rsi
    rax = v10881;

    // 0x180bf88cd: add rcx, rsi
    rcx = v10907;

    // 0x180bf88d4: add rcx, r8
    rcx = v10915;

    // 0x180bf8912: add r8, rbx
    r8 = v10954;

    // 0x180bf891c: mov rax, r9
    rax = v10549;

    // 0x180bf8923: add rax, rsi
    rax = v10975;

    // 0x180bf8934: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10216;

    // 0x180bf893f: sub rax, rdx
    rax = t120;

    // 0x180bf8942: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9602;

    // 0x180bf8946: or rcx, r13
    rcx = v11054;

    // 0x180bf8949: imul rcx, rax
    rcx = v11046;

    // 0x180bf896d: mov r10, rax
    r10 = v11093;

    // 0x180bf8970: sub rdi, rdx
    rdi = t121;

    // 0x180bf8973: add rdi, rsi
    rdi = t122;

    // 0x180bf8976: sub rdi, rcx
    rdi = t123;

    // 0x180bf8983: add rax, rdi
    rax = t124;

    // 0x180bf8986: add rcx, rdx
    rcx = t125;

    // 0x180bf89a5: mov r8, qword ptr [rbp - 0x78]
    r8 = v10461;

    // 0x180bf89a9: or r8, r9
    r8 = v11172;

    // 0x180bf89b6: mov r14, qword ptr [rbp - 0x50]
    r14 = v9734;

    // 0x180bf89ba: xor r14, rdi
    r14 = t126;

    // 0x180bf89bd: imul r14, rdi
    r14 = t127;

    // 0x180bf89c1: mov rsi, r14
    rsi = v11192;

    // 0x180bf89c4: mov cl, byte ptr [rbp - 0x30]
    rcx = t128;

    // 0x180bf89c7: shr rsi, cl
    rsi = t129;

    // 0x180bf89ca: imul r8, rax
    r8 = v11164;

    // 0x180bf89d5: mov rax, r14
    rax = v11192;

    // 0x180bf89d8: mov cl, byte ptr [rbp - 0x48]
    rcx = t130;

    // 0x180bf89db: shr rax, cl
    rax = t131;

    // 0x180bf89de: mov ecx, esi
    rcx = t132;

    // 0x180bf89e0: shr rax, cl
    rax = t133;

    // 0x180bf89e3: xor rax, r14
    rax = t134;

    // 0x180bf89e6: mov r9, rax
    r9 = v11251;

    // 0x180bf89f3: mov r13, rbx
    r13 = v11160;

    // 0x180bf89f6: xor r13, r14
    r13 = v11260;

    // 0x180bf8a04: mov rsi, r13
    rsi = v11271;

    // 0x180bf8a15: mov r8, r13
    r8 = v11271;

    // 0x180bf8a22: imul r9, rdi
    r9 = t135;

    // 0x180bf8a26: xor r9, r11
    r9 = t136;

    // 0x180bf8a3a: mov r10, rbx
    r10 = v11160;

    // 0x180bf8a3d: xor r10, rdi
    r10 = v11362;

    // 0x180bf8a44: mov rsi, r10
    rsi = v11373;

    // 0x180bf8a4c: mov r11, r10
    r11 = v11373;

    // 0x180bf8a6d: mov r14, rbx
    r14 = v11160;

    // 0x180bf8a70: xor r14, r10
    r14 = v11426;

    // 0x180bf8a77: mov rsi, r14
    rsi = v11437;

    // 0x180bf8a86: mov rdi, r14
    rdi = v11437;

    // 0x180bf8ab7: mov r10, rsi
    r10 = v11512;

    // 0x180bf8ac4: add r8, r9
    r8 = t137;

    // 0x180bf8ac7: imul r8, qword ptr [rbp - 0x58]
    r8 = t138;

    // 0x180bf8acc: mov r9, qword ptr [rbp - 0x18]
    r9 = v9647;

    // 0x180bf8ae0: sub rdi, r8
    rdi = t139;

    // 0x180bf8b0a: mov rsi, rbx
    rsi = v11160;

    // 0x180bf8b0d: mov r9, rbx
    r9 = v11160;

    // 0x180bf8b14: xor rsi, r15
    rsi = v11600;

    // 0x180bf8b1b: mov r10, rsi
    r10 = v11624;

    // 0x180bf8b23: mov r13, rsi
    r13 = v11624;

    // 0x180bf8b54: mov rbx, rcx
    rbx = v11704;

    // 0x180bf8b61: xor r9, r15
    r9 = v11708;

    // 0x180bf8b68: mov rsi, r9
    rsi = v11717;

    // 0x180bf8b7a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11211;

    // 0x180bf8b82: mov rax, r9
    rax = v11717;

    // 0x180bf8ba6: add rdi, r8
    rdi = v11531;

    // 0x180bf8ba9: sub rax, rdi
    rax = t140;

    // 0x180bf8bb6: add r14, rax
    r14 = t141;

    // 0x180bf8bc3: mov r15, r10
    r15 = v11736;

    // 0x180bf8bc6: xor r15, r11
    r15 = v11822;

    // 0x180bf8bd4: mov rsi, r15
    rsi = v11833;

    // 0x180bf8be5: mov r8, r15
    r8 = v11833;

    // 0x180bf8bf6: add r14, rdi
    r14 = v11796;

    // 0x180bf8c03: mov r13, r10
    r13 = v11736;

    // 0x180bf8c06: xor r13, r9
    r13 = v11914;

    // 0x180bf8c0d: mov rsi, r13
    rsi = v11925;

    // 0x180bf8c15: mov rdi, r13
    rdi = v11925;

    // 0x180bf8c22: xor r8, r15
    r8 = v11833;

    // 0x180bf8c29: xor rdi, r13
    rdi = v11925;

    // 0x180bf8c3d: mov r13, qword ptr [rbp - 0x28]
    r13 = v10491;

    // 0x180bf8c51: sub r12, r14
    r12 = t142;

    // 0x180bf8c8f: mov r9, r10
    r9 = v11736;

    // 0x180bf8c92: xor r9, r8
    r9 = v12093;

    // 0x180bf8c99: mov rsi, r9
    rsi = v12104;

    // 0x180bf8ca1: mov r15, r9
    r15 = v12104;

    // 0x180bf8cae: xor r15, r9
    r15 = v12104;

    // 0x180bf8cd3: xor r10, r9
    r10 = v12170;

    // 0x180bf8cda: mov rsi, r10
    rsi = v12179;

    // 0x180bf8ce5: mov rax, r10
    rax = v12179;

    // 0x180bf8cf2: xor rax, r10
    rax = v12179;

    // 0x180bf8d21: lea r10, [r14 + r12]
    r10 = v11906;

    // 0x180bf8d2f: sub rcx, r10
    rcx = t143;

    // 0x180bf8d3a: add r10, rcx
    r10 = v12288;

    // 0x180bf8d47: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10320;

    // 0x180bf8d4e: mov rsi, r11
    rsi = v12325;

    // 0x180bf8d51: xor rsi, rbx
    rsi = v12323;

    // 0x180bf8d58: mov r12, qword ptr [rbp - 0x70]
    r12 = v9645;

    // 0x180bf8d63: mov rdi, rsi
    rdi = v12336;

    // 0x180bf8d6e: mov r13, r12
    r13 = v12340;

    // 0x180bf8d77: mov r15, rsi
    r15 = v12336;

    // 0x180bf8d8e: sub r9, r10
    r9 = t144;

    // 0x180bf8d9e: mov r8, r11
    r8 = v12325;

    // 0x180bf8da1: mov r12, r11
    r12 = v12325;

    // 0x180bf8da4: xor r8, r10
    r8 = v12426;

    // 0x180bf8dab: mov r11, r8
    r11 = v12439;

    // 0x180bf8db3: mov rsi, r8
    rsi = v12439;

    // 0x180bf8dc5: xor rsi, r8
    rsi = v12439;

    // 0x180bf8dcc: mov rbx, qword ptr [rbp - 0x98]
    rbx = v10549;

    // 0x180bf8e05: mov r10, r12
    r10 = v12430;

    // 0x180bf8e08: xor r10, r8
    r10 = v12540;

    // 0x180bf8e0f: mov rsi, r10
    rsi = v12551;

    // 0x180bf8e17: mov r11, r10
    r11 = v12551;

    // 0x180bf8e24: xor r11, r10
    r11 = v12551;

    // 0x180bf8e52: mov r10, r12
    r10 = v12430;

    // 0x180bf8e55: xor r10, r8
    r10 = v12634;

    // 0x180bf8e5c: mov rsi, r10
    rsi = v12645;

    // 0x180bf8e64: mov r11, r10
    r11 = v12645;

    // 0x180bf8ea6: mov r11, r12
    r11 = v12430;

    // 0x180bf8ea9: xor r11, r10
    r11 = v12740;

    // 0x180bf8eb0: mov rsi, r11
    rsi = v12751;

    // 0x180bf8eb8: mov rax, r11
    rax = v12751;

    // 0x180bf8ed6: sub rax, r14
    rax = t145;

    // 0x180bf8ed9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12040;

    // 0x180bf8edd: sub rax, rdx
    rax = v12815;

    // 0x180bf8ee0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12300;

    // 0x180bf8ee4: sub rax, rsi
    rax = v12825;

    // 0x180bf8ee7: sub rax, r9
    rax = v12835;

    // 0x180bf8ef4: add rcx, rax
    rcx = t146;

    // 0x180bf8ef7: add r14, qword ptr [rbp - 0xc8]
    r14 = t147;

    // 0x180bf8efe: add r14, rdx
    r14 = v12861;

    // 0x180bf8f01: add r14, rsi
    r14 = v12869;

    // 0x180bf8f04: add r14, r9
    r14 = v12877;

    // 0x180bf8f11: add rax, r14
    rax = t148;

    // 0x180bf8f22: add rax, rcx
    rax = v12895;

    // 0x180bf8f29: mov rax, qword ptr [rbp - 0x20]
    rax = v10151;

    // 0x180bf8f2d: mov r8, qword ptr [rbp - 0x40]
    r8 = v11160;

    // 0x180bf8f31: sub rax, r8
    rax = v12946;

    // 0x180bf8f46: mov rsi, rcx
    rsi = v12971;

    // 0x180bf8f49: or rsi, qword ptr [rbp - 0x80]
    rsi = v9602;

    // 0x180bf8f54: or rdx, qword ptr [rbp - 0x48]
    rdx = v12500;

    // 0x180bf8f5c: mov rcx, rdx
    rcx = v13009;

    // 0x180bf8f5f: or rcx, qword ptr [rbp - 0x18]
    rcx = v12027;

    // 0x180bf8f6a: or rcx, rsi
    rcx = v12991;

    // 0x180bf8f6d: or rcx, qword ptr [rbp - 0x28]
    rcx = v13047;

    // 0x180bf8f71: mov r15, qword ptr [rbp - 0x90]
    r15 = v11760;

    // 0x180bf8f78: or rcx, r15
    rcx = v13054;

    // 0x180bf8f7b: imul rcx, rax
    rcx = v12950;

    // 0x180bf8f7f: mov r9, rcx
    r9 = v13070;

    // 0x180bf8f87: mov r12, qword ptr [rbp - 0x38]
    r12 = v10216;

    // 0x180bf8f8b: mov eax, r12d
    rax = t149;

    // 0x180bf8f8e: or eax, esi
    rax = t150;

    // 0x180bf8f90: lea edi, [r12 + rsi]
    rdi = t151;

    // 0x180bf8f99: and edi, ecx
    rdi = t152;

    // 0x180bf8f9b: neg eax
    rax = t153;

    // 0x180bf8f9d: lea edx, [r12 + rax]
    rdx = t154;

    // 0x180bf8fa1: add edx, 0x1ff
    rdx = t155;

    // 0x180bf8fa7: and edx, ecx
    rdx = t156;

    // 0x180bf8fa9: add r9, r8
    r9 = v13074;

    // 0x180bf8fb3: mov r14, qword ptr [rbp - 0x108]
    r14 = v10164;

    // 0x180bf8fba: mov rax, r14
    rax = v13152;

    // 0x180bf8fbd: mov r10, qword ptr [rbp - 0x100]
    r10 = v10203;

    // 0x180bf8fc4: sub rax, r10
    rax = t157;

    // 0x180bf8fc7: mov r13, qword ptr [rbp - 0x58]
    r13 = v10093;

    // 0x180bf8fcb: mov rcx, r13
    rcx = v13166;

    // 0x180bf8fce: imul rcx, rax
    rcx = t158;

    // 0x180bf8fd2: add r10, rcx
    r10 = t159;

    // 0x180bf8fd9: setb bl
    rbx = t160;

    // 0x180bf8fe0: seta sil
    rsi = t161;

    // 0x180bf8fe4: mov r8d, ebx
    r8 = t162;

    // 0x180bf8fe7: sub r8d, esi
    r8 = t163;

    // 0x180bf8fea: mov rdi, r8
    rdi = v13220;

    // 0x180bf8fed: shl rdi, 0x16
    rdi = t164;

    // 0x180bf8ff1: or rdx, rdi
    rdx = t165;

    // 0x180bf8ff4: mov r9d, r12d
    r9 = t166;

    // 0x180bf8ff7: shr r9d, 0x16
    r9 = t167;

    // 0x180bf8ffd: mov r11d, ebx
    r11 = t168;

    // 0x180bf9000: add r11d, r9d
    r11 = t169;

    // 0x180bf9003: sete dil
    rdi = t170;

    // 0x180bf9007: and edi, ebx
    rdi = t171;

    // 0x180bf900e: seta bl
    rbx = t172;

    // 0x180bf9014: add r9d, esi
    r9 = t173;

    // 0x180bf9017: sete r8b
    r8 = t174;

    // 0x180bf901b: and r8d, esi
    r8 = t175;

    // 0x180bf901e: or r8d, ebx
    r8 = t176;

    // 0x180bf9021: sub edi, r8d
    rdi = t177;

    // 0x180bf902e: and r9, rdx
    r9 = t178;

    // 0x180bf9031: shl rdi, 0x2c
    rdi = t179;

    // 0x180bf9035: sub r9, r10
    r9 = t180;

    // 0x180bf9038: add r9, rdi
    r9 = t181;

    // 0x180bf903b: mov r11, qword ptr [rbp - 0x30]
    r11 = v11556;

    // 0x180bf9043: add rcx, r9
    rcx = v13170;

    // 0x180bf9046: sub rax, rcx
    rax = t182;

    // 0x180bf9053: imul rcx, r14
    rcx = t183;

    // 0x180bf9061: imul rdx, r14
    rdx = t184;

    // 0x180bf9065: mov rbx, r15
    rbx = v13061;

    // 0x180bf9068: mov rsi, r15
    rsi = v13061;

    // 0x180bf906f: sub rcx, r10
    rcx = t185;

    // 0x180bf9072: sub rcx, r9
    rcx = v13418;

    // 0x180bf9075: sub rcx, rsi
    rcx = v13426;

    // 0x180bf9078: mov r14, qword ptr [rbp - 0x18]
    r14 = v12027;

    // 0x180bf9080: sub rdx, r10
    rdx = t186;

    // 0x180bf9083: sub rdx, r9
    rdx = v13448;

    // 0x180bf9086: sub rdx, rsi
    rdx = v13456;

    // 0x180bf9089: sub rdx, rcx
    rdx = v13464;

    // 0x180bf908c: add rcx, rsi
    rcx = v13414;

    // 0x180bf908f: add r9, r10
    r9 = v13174;

    // 0x180bf9092: sub rax, rcx
    rax = v13390;

    // 0x180bf9095: add r9, rcx
    r9 = v13488;

    // 0x180bf9098: mov r10, qword ptr [rbp - 0x28]
    r10 = v12270;

    // 0x180bf90a0: sub rax, rdx
    rax = v13496;

    // 0x180bf90a3: add r9, rdx
    r9 = v13504;

    // 0x180bf90a6: mov r15, qword ptr [rbp - 0x20]
    r15 = v13009;

    // 0x180bf90ae: add r9, rax
    r9 = v13526;

    // 0x180bf90bb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9734;

    // 0x180bf90bf: imul rax, rdx
    rax = t187;

    // 0x180bf90cd: imul rcx, rdx
    rcx = t188;

    // 0x180bf90d1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10229;

    // 0x180bf90d8: sub rdx, rdi
    rdx = t189;

    // 0x180bf90db: mov rsi, r13
    rsi = v13166;

    // 0x180bf90de: imul rsi, rdx
    rsi = t190;

    // 0x180bf90ec: imul r12, qword ptr [rbp - 0xc0]
    r12 = t191;

    // 0x180bf90f8: lea r8, [rdi + rsi]
    r8 = t192;

    // 0x180bf90fc: mov r13, rdi
    r13 = v13562;

    // 0x180bf90ff: mov rdi, r12
    rdi = v13580;

    // 0x180bf9102: sub rdi, r8
    rdi = t193;

    // 0x180bf9109: add rsi, rdi
    rsi = v13574;

    // 0x180bf910c: sub rdx, rsi
    rdx = t194;

    // 0x180bf910f: add rdi, r8
    rdi = v13595;

    // 0x180bf9116: mov r12, rbx
    r12 = v13410;

    // 0x180bf9119: sub rax, rdi
    rax = t195;

    // 0x180bf911c: sub rax, rdx
    rax = v13643;

    // 0x180bf911f: sub rcx, rdi
    rcx = t196;

    // 0x180bf9122: sub rcx, rdx
    rcx = v13659;

    // 0x180bf9125: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11160;

    // 0x180bf9129: sub rsi, rdi
    rsi = t197;

    // 0x180bf912c: sub rsi, rdx
    rsi = v13677;

    // 0x180bf912f: add rdi, rdx
    rdi = v13629;

    // 0x180bf9136: sub rcx, rax
    rcx = v13667;

    // 0x180bf9139: sub rsi, rax
    rsi = v13685;

    // 0x180bf913c: add rdi, rax
    rdi = v13693;

    // 0x180bf9143: sub rsi, rcx
    rsi = v13713;

    // 0x180bf9146: add rdi, rcx
    rdi = v13721;

    // 0x180bf914d: add rdi, rsi
    rdi = v13741;

    // 0x180bf915a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9645;

    // 0x180bf9161: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10418;

    // 0x180bf9168: sub rcx, rdx
    rcx = t198;

    // 0x180bf9175: add rax, rcx
    rax = t199;

    // 0x180bf917c: add rax, rdx
    rax = v13772;

    // 0x180bf918c: mov r11, rsi
    r11 = v13763;

    // 0x180bf91a6: mov r8, qword ptr [rbp - 0x128]
    r8 = v10177;

    // 0x180bf91ad: imul rcx, r8
    rcx = t200;

    // 0x180bf91bb: imul rdx, r8
    rdx = t201;

    // 0x180bf91bf: sub r8, rax
    r8 = t202;

    // 0x180bf91c6: sub rcx, rax
    rcx = t203;

    // 0x180bf91c9: sub rdx, rax
    rdx = t204;

    // 0x180bf91cf: sub rsi, rax
    rsi = t205;

    // 0x180bf91d2: add rax, r8
    rax = v13796;

    // 0x180bf91d5: sub rcx, r8
    rcx = v13851;

    // 0x180bf91d8: sub rdx, r8
    rdx = v13859;

    // 0x180bf91db: sub rsi, r8
    rsi = v13874;

    // 0x180bf91e2: add rax, rcx
    rax = v13882;

    // 0x180bf91e5: sub rdx, rcx
    rdx = v13898;

    // 0x180bf91e8: sub rsi, rcx
    rsi = v13906;

    // 0x180bf91ef: add rax, rdx
    rax = v13918;

    // 0x180bf91f2: sub rsi, rdx
    rsi = v13934;

    // 0x180bf91f9: mov rbx, r15
    rbx = v13534;

    // 0x180bf91fc: add rsi, rax
    rsi = v13946;

    // 0x180bf91ff: mov rcx, r14
    rcx = v13442;

    // 0x180bf9202: mov r8, qword ptr [rbp - 0x130]
    r8 = v10190;

    // 0x180bf921b: add rax, r8
    rax = v13978;

    // 0x180bf923a: add rdx, r8
    rdx = v14006;

    // 0x180bf9241: mov r15, r10
    r15 = v13512;

    // 0x180bf9244: add rax, rdx
    rax = v14018;

    // 0x180bf9247: sub r8, rdx
    r8 = v14006;

    // 0x180bf924a: mov r10, r11
    r10 = v13813;

    // 0x180bf9256: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9713;

    // 0x180bf9264: add r8, rax
    r8 = v14024;

    // 0x180bf9271: mov rax, qword ptr [rbp - 0x38]
    rax = v10216;

    // 0x180bf9275: imul rbx, rax
    rbx = t206;

    // 0x180bf9283: imul r13, rax
    r13 = t207;

    // 0x180bf9287: mov rdx, rax
    rdx = v14082;

    // 0x180bf928a: sub rax, r11
    rax = v14082;

    // 0x180bf9296: shr rdx, cl
    rdx = t208;

    // 0x180bf9299: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10093;

    // 0x180bf929d: imul rcx, rax
    rcx = t209;

    // 0x180bf92a1: add r11, rcx
    r11 = v14130;

    // 0x180bf92a4: sub rdx, r11
    rdx = t210;

    // 0x180bf92ac: add rcx, rdx
    rcx = v14130;

    // 0x180bf92af: sub rax, rcx
    rax = t211;

    // 0x180bf92b6: sub rbx, r11
    rbx = t212;

    // 0x180bf92b9: sub rbx, rdx
    rbx = v14174;

    // 0x180bf92bc: sub rbx, r12
    rbx = v14182;

    // 0x180bf92c3: sub r13, r11
    r13 = t213;

    // 0x180bf92c6: sub r13, rdx
    r13 = v14202;

    // 0x180bf92c9: sub r13, r12
    r13 = v14210;

    // 0x180bf92cc: sub r13, rbx
    r13 = v14218;

    // 0x180bf92cf: add rbx, r12
    rbx = v14170;

    // 0x180bf92d2: add rdx, r11
    rdx = v14134;

    // 0x180bf92d5: sub rax, rbx
    rax = v14162;

    // 0x180bf92d8: add rdx, rbx
    rdx = v14242;

    // 0x180bf92df: sub rax, r13
    rax = v14250;

    // 0x180bf92e2: add rdx, r13
    rdx = v14258;

    // 0x180bf92e5: mov r10, qword ptr [rbp - 0x20]
    r10 = v13009;

    // 0x180bf92ed: add rdx, rax
    rdx = v14278;

    // 0x180bf931a: mov r12, qword ptr [rbp - 0x78]
    r12 = v10461;

    // 0x180bf9321: mov r11, qword ptr [rbp - 0xd8]
    r11 = v12958;

    // 0x180bf9334: or rax, r10
    rax = v14380;

    // 0x180bf9341: imul r11, rax
    r11 = v14394;

    // 0x180bf9352: imul rax, qword ptr [rbp - 0xa8]
    rax = v10229;

    // 0x180bf935a: mov r10, qword ptr [rbp - 0x110]
    r10 = v11686;

    // 0x180bf9368: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8053;

    // 0x180bf936f: mov r10, qword ptr [rbp - 0x10]
    r10 = v12927;

    // 0x180bf9376: mov r10, qword ptr [rbp - 0xd0]
    r10 = v13133;

    // 0x180bf93a8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9602;

    // 0x180bf93b1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12991;

    // 0x180bf93ba: mov rax, qword ptr [rbp - 0xe8]
    rax = v13029;

    // 0x180bf93c1: mov r9, qword ptr [rbp - 0x28]
    r9 = v12270;

    // 0x180bf93c5: or rax, r9
    rax = v14541;

    // 0x180bf93c8: or rax, rdx
    rax = v14532;

    // 0x180bf93cb: mov rdx, rax
    rdx = v14550;

    // 0x180bf93d8: imul rax, qword ptr [rbp - 0xc0]
    rax = t214;

    // 0x180bf93e0: imul rax, rdx
    rax = v14561;

    // 0x180bf93e4: add rax, qword ptr [rbp - 0x50]
    rax = t215;

    // 0x180bf9401: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12621;

    // 0x180bf9418: mov r14, qword ptr [rbp - 0x48]
    r14 = v12500;

    // 0x180bf941c: mov rax, rdx
    rax = v14608;

    // 0x180bf941f: or rax, r14
    rax = v14650;

    // 0x180bf9425: or rcx, rax
    rcx = v14661;

    // 0x180bf9432: imul rsi, rcx
    rsi = v14670;

    // 0x180bf9440: mov rax, rcx
    rax = v14663;

    // 0x180bf9443: mul rdx
    rax = v14676;

    // 0x180bf9446: or rdx, rsi
    rdx = v14672;

    // 0x180bf9463: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10281;

    // 0x180bf946e: mov rdi, qword ptr [rbp - 0x170]
    rdi = v10268;

    // 0x180bf947c: add rdx, rdi
    rdx = v14720;

    // 0x180bf947f: add rdx, rsi
    rdx = v14714;

    // 0x180bf949a: imul rdi, rcx
    rdi = v14767;

    // 0x180bf94a8: mov rax, rcx
    rax = v14663;

    // 0x180bf94ab: mul rdx
    rax = v14773;

    // 0x180bf94ae: mov rsi, rax
    rsi = v14777;

    // 0x180bf94b1: or rdx, rdi
    rdx = v14769;

    // 0x180bf94ce: mov rdx, qword ptr [rbp - 0x178]
    rdx = v10307;

    // 0x180bf94d9: mov rax, rsi
    rax = v14793;

    // 0x180bf94df: mov r8, qword ptr [rbp - 0x180]
    r8 = v10294;

    // 0x180bf94ea: add rdx, r8
    rdx = v14826;

    // 0x180bf94ed: add rdx, rdi
    rdx = v14813;

    // 0x180bf94fe: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10607;

    // 0x180bf9505: mov r8, qword ptr [rbp - 0x140]
    r8 = v10954;

    // 0x180bf950c: add rsi, r8
    rsi = v14870;

    // 0x180bf950f: mov r15, qword ptr [rbp - 0x58]
    r15 = v10093;

    // 0x180bf9513: imul rsi, r15
    rsi = t216;

    // 0x180bf9517: mov r12, qword ptr [rbp - 0x90]
    r12 = v11760;

    // 0x180bf951e: mov rdx, r12
    rdx = v14886;

    // 0x180bf9521: mov r13, qword ptr [rbp - 0x30]
    r13 = v11556;

    // 0x180bf9525: or rdx, r13
    rdx = v14890;

    // 0x180bf9528: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10320;

    // 0x180bf952f: lea rax, [r8 + rdi]
    rax = v14870;

    // 0x180bf9533: sub rax, rsi
    rax = t217;

    // 0x180bf9548: add rdx, r8
    rdx = v14870;

    // 0x180bf954b: add r8, qword ptr [rbp - 0x168]
    r8 = v14870;

    // 0x180bf9552: sub rdx, rsi
    rdx = t218;

    // 0x180bf9555: sub rdx, rax
    rdx = v14937;

    // 0x180bf9558: mov r10, qword ptr [rbp - 0x18]
    r10 = v12027;

    // 0x180bf9560: sub r8, rsi
    r8 = t219;

    // 0x180bf9563: sub r8, rax
    r8 = v14959;

    // 0x180bf9566: sub r8, rdx
    r8 = v14967;

    // 0x180bf956d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v10996;

    // 0x180bf9574: sub rdi, rsi
    rdi = t220;

    // 0x180bf9577: sub rdi, rax
    rdi = v14989;

    // 0x180bf957a: sub rdi, rdx
    rdi = v14997;

    // 0x180bf957d: sub rdi, r8
    rdi = v15005;

    // 0x180bf9585: add rsi, qword ptr [rbp - 0x150]
    rsi = t221;

    // 0x180bf958c: add rsi, rax
    rsi = v15025;

    // 0x180bf958f: add rsi, rdx
    rsi = v15033;

    // 0x180bf9592: add rsi, r8
    rsi = v15041;

    // 0x180bf9595: add rsi, rdi
    rsi = v15049;

    // 0x180bf95ad: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10322;

    // 0x180bf95b4: sub rsi, rax
    rsi = t222;

    // 0x180bf95c1: add rdx, rsi
    rdx = t223;

    // 0x180bf95c4: mov rsi, r14
    rsi = v14650;

    // 0x180bf95c7: or rsi, qword ptr [rbp - 0x78]
    rsi = v10461;

    // 0x180bf95cb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v12905;

    // 0x180bf95cf: mov rdi, qword ptr [rbp - 0x68]
    rdi = v12971;

    // 0x180bf95d3: or rdi, rbx
    rdi = v15114;

    // 0x180bf95d6: or rdi, rsi
    rdi = v15107;

    // 0x180bf95d9: or rdi, r9
    rdi = v15125;

    // 0x180bf95dc: imul rdi, rdx
    rdi = v15097;

    // 0x180bf95ed: add rdx, rdi
    rdx = t224;

    // 0x180bf9601: imul rax, rcx
    rax = v15172;

    // 0x180bf960f: imul rdx, rcx
    rdx = v15178;

    // 0x180bf962d: mov rdx, qword ptr [rbp - 0x190]
    rdx = v10348;

    // 0x180bf9638: mov rax, rcx
    rax = v15186;

    // 0x180bf963e: mov r8, qword ptr [rbp - 0x198]
    r8 = v10335;

    // 0x180bf9649: add rdx, r8
    rdx = v15219;

    // 0x180bf964c: add rdx, rdi
    rdx = v15206;

    // 0x180bf965d: or rsi, rbx
    rsi = v15107;

    // 0x180bf966e: imul rax, rsi
    rax = v15275;

    // 0x180bf9698: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10138;

    // 0x180bf96a6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11344;

    // 0x180bf96ad: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v12797;

    // 0x180bf96b4: sub rdi, rdx
    rdi = t225;

    // 0x180bf96b7: add rdx, rcx
    rdx = t226;

    // 0x180bf96ba: mov rsi, rdx
    rsi = v15334;

    // 0x180bf96bd: sub rcx, rax
    rcx = v15308;

    // 0x180bf96d1: add rdx, rax
    rdx = v15318;

    // 0x180bf96de: sub rax, rdx
    rax = v15374;

    // 0x180bf96eb: add rcx, rdx
    rcx = v15384;

    // 0x180bf96f2: add rcx, rax
    rcx = v15386;

    // 0x180bf9714: add rcx, rax
    rcx = v15423;

    // 0x180bf9728: add rax, rdi
    rax = t227;

    // 0x180bf9735: add rcx, rsi
    rcx = t228;

    // 0x180bf973c: add rcx, rax
    rcx = v15456;

    // 0x180bf9750: imul rcx, r15
    rcx = t229;

    // 0x180bf975e: add rax, rcx
    rax = t230;

    // 0x180bf9765: sub rcx, rax
    rcx = v15489;

    // 0x180bf9772: add rdx, rcx
    rdx = t231;

    // 0x180bf9779: sub rcx, rdx
    rcx = v15507;

    // 0x180bf9786: add rsi, rcx
    rsi = t232;

    // 0x180bf978d: sub rcx, rsi
    rcx = v15529;

    // 0x180bf979a: add rdi, rcx
    rdi = t233;

    // 0x180bf97a1: sub rcx, rdi
    rcx = v15551;

    // 0x180bf97ae: add r8, rcx
    r8 = t234;

    // 0x180bf97b5: sub rcx, r8
    rcx = v15573;

    // 0x180bf97c2: add r9, rcx
    r9 = t235;

    // 0x180bf97c9: add rax, qword ptr [rbp - 0x1a8]
    rax = v10119;

    // 0x180bf97d0: add rax, rdx
    rax = v15617;

    // 0x180bf97d3: add rax, rsi
    rax = v15625;

    // 0x180bf97d6: add rax, rdi
    rax = v15633;

    // 0x180bf97d9: add rax, r8
    rax = v15641;

    // 0x180bf97dc: add rax, r9
    rax = v15649;

    // 0x180bf97df: add rax, qword ptr [rbp - 0x10]
    rax = t236;

    // 0x180bf97ed: add rcx, rax
    rcx = t237;

    // 0x180bf97f0: mov r12, r11
    r12 = v14423;

    // 0x180bf97fa: pop rbp
    rbp = v9545;

    // 0x1803e2033: mov rsp, r12
    rsp = v15683;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14438;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13540;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13753;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13968;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14072;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8118;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8131;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14292;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14410;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14569;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8523;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15057;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15153;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15291;

    // 0x18017cb56: mov r14, r9
    r14 = v15739;

    // 0x18017cb59: mov rsi, r8
    rsi = v15717;

    // 0x18017cb64: mov r8, rcx
    r8 = v15725;

    // 0x18017cb71: mov rdx, rcx
    rdx = v15725;

    // 0x18017cb74: imul rdx, rax
    rdx = t238;

    // 0x18017cb78: mov rdi, rdx
    rdi = v16047;

    // 0x18017cb7b: shr rdi, 0x20
    rdi = t239;

    // 0x18017cb7f: mov rcx, rdx
    rcx = v16047;

    // 0x18017cb82: shr rcx, 0x3c
    rcx = t240;

    // 0x18017cb86: shr rdi, cl
    rdi = t241;

    // 0x18017cb89: xor rdi, rdx
    rdi = t242;

    // 0x18017cb8c: imul rdi, rax
    rdi = t243;

    // 0x18017cb98: xor rdi, r8
    rdi = t244;

    // 0x18017cb9b: lea rbx, [rsp + 0x268]
    rbx = 0x7fff001fece8;

    // 0x18017cbad: imul rax, rdi
    rax = t245;

    // 0x18017cbbb: xor r8, rax
    r8 = t246;

    // 0x18017cbc6: mov rcx, rbx
    rcx = v16105;

    // 0x18017cbcb: call 0x1802925d0
    rsp = 0x7fff001fea78;

    // 0x1802925d0: mov rax, rcx
    rax = v16133;

    // 0x1802925d3: mov r9, rcx
    r9 = v16133;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925ea: imul r11, rdx
    r11 = 0x0;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180292896: mov r9, rcx
    r9 = v16133;

    // 0x18029289d: sub r9, 0x10
    r9 = 0xfffffffffffffff8;

    // 0x1802928a4: sub rdx, r9
    rdx = 0x8;

    // 0x1802928a7: add r8, r9
    r8 = t247;

    // 0x1802928ee: sub r8, 0x80
    r8 = t248;
    r8 = t249;
    r8 = t250;
    r8 = t251;
    r8 = t252;
    r8 = t253;
    r8 = t254;
    r8 = t255;
    r8 = t256;
    r8 = t257;
    r8 = t258;
    r8 = t259;
    r8 = t260;
    r8 = t261;
    r8 = t262;
    r8 = t263;
    r8 = t264;
    r8 = t265;
    r8 = t266;
    r8 = t267;
    r8 = t268;
    r8 = t269;
    r8 = t270;
    r8 = t271;
    r8 = t272;
    r8 = t273;
    r8 = t274;
    r8 = t275;
    r8 = t276;
    r8 = t277;
    r8 = t278;
    r8 = t279;
    r8 = t280;
    r8 = t281;
    r8 = t282;
    r8 = t283;
    r8 = t284;
    r8 = t285;
    r8 = t286;
    r8 = t287;
    r8 = t288;
    r8 = t289;
    r8 = t290;
    r8 = t291;
    r8 = t292;
    r8 = t293;
    r8 = t294;
    r8 = t295;
    r8 = t296;
    r8 = t297;
    r8 = t298;
    r8 = t299;
    r8 = t300;
    r8 = t301;
    r8 = t302;
    r8 = t303;
    r8 = t304;
    r8 = t305;
    r8 = t306;
    r8 = t307;
    r8 = t308;
    r8 = t309;
    r8 = t310;
    r8 = t311;
    r8 = t312;
    r8 = t313;
    r8 = t314;
    r8 = t315;
    r8 = t316;
    r8 = t317;
    r8 = t318;
    r8 = t319;
    r8 = t320;
    r8 = t321;
    r8 = t322;
    r8 = t323;
    r8 = t324;
    r8 = t325;
    r8 = t326;
    r8 = t327;
    r8 = t328;
    r8 = t329;
    r8 = t330;
    r8 = t331;
    r8 = t332;
    r8 = t333;
    r8 = t334;
    r8 = t335;
    r8 = t336;
    r8 = t337;
    r8 = t338;
    r8 = t339;
    r8 = t340;
    r8 = t341;
    r8 = t342;
    r8 = t343;
    r8 = t344;
    r8 = t345;
    r8 = t346;
    r8 = t347;
    r8 = t348;
    r8 = t349;
    r8 = t350;
    r8 = t351;
    r8 = t352;
    r8 = t353;
    r8 = t354;
    r8 = t355;
    r8 = t356;

    // 0x1802928e7: add rcx, 0x80
    rcx = 0x7fff002023f0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t364;
    *(uint8_t*)0x7fff001fee7e = t365;
    *(uint8_t*)0x7fff001fee7d = t366;
    *(uint8_t*)0x7fff001fee7c = t367;
    *(uint8_t*)0x7fff001fee7b = t368;
    *(uint8_t*)0x7fff001fee7a = t369;
    *(uint8_t*)0x7fff001fee79 = t370;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t378;
    *(uint8_t*)0x7fff001feebe = t379;
    *(uint8_t*)0x7fff001feebd = t380;
    *(uint8_t*)0x7fff001feebc = t381;
    *(uint8_t*)0x7fff001feebb = t382;
    *(uint8_t*)0x7fff001feeba = t383;
    *(uint8_t*)0x7fff001feeb9 = t384;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t385;
    *(uint8_t*)0x7fff001feec6 = t386;
    *(uint8_t*)0x7fff001feec5 = t387;
    *(uint8_t*)0x7fff001feec4 = t388;
    *(uint8_t*)0x7fff001feec3 = t389;
    *(uint8_t*)0x7fff001feec2 = t390;
    *(uint8_t*)0x7fff001feec1 = t391;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t392;
    *(uint8_t*)0x7fff001feee6 = t393;
    *(uint8_t*)0x7fff001feee5 = t394;
    *(uint8_t*)0x7fff001feee4 = t395;
    *(uint8_t*)0x7fff001feee3 = t396;
    *(uint8_t*)0x7fff001feee2 = t397;
    *(uint8_t*)0x7fff001feee1 = t398;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t399;
    *(uint8_t*)0x7fff001feefe = t400;
    *(uint8_t*)0x7fff001feefd = t401;
    *(uint8_t*)0x7fff001feefc = t402;
    *(uint8_t*)0x7fff001feefb = t403;
    *(uint8_t*)0x7fff001feefa = t404;
    *(uint8_t*)0x7fff001feef9 = t405;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t406;
    *(uint8_t*)0x7fff001fef0e = t407;
    *(uint8_t*)0x7fff001fef0d = t408;
    *(uint8_t*)0x7fff001fef0c = t409;
    *(uint8_t*)0x7fff001fef0b = t410;
    *(uint8_t*)0x7fff001fef0a = t411;
    *(uint8_t*)0x7fff001fef09 = t412;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t413;
    *(uint8_t*)0x7fff001fef36 = t414;
    *(uint8_t*)0x7fff001fef35 = t415;
    *(uint8_t*)0x7fff001fef34 = t416;
    *(uint8_t*)0x7fff001fef33 = t417;
    *(uint8_t*)0x7fff001fef32 = t418;
    *(uint8_t*)0x7fff001fef31 = t419;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t427;
    *(uint8_t*)0x7fff001fef7e = t428;
    *(uint8_t*)0x7fff001fef7d = t429;
    *(uint8_t*)0x7fff001fef7c = t430;
    *(uint8_t*)0x7fff001fef7b = t431;
    *(uint8_t*)0x7fff001fef7a = t432;
    *(uint8_t*)0x7fff001fef79 = t433;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t434;
    *(uint8_t*)0x7fff001fefbe = t435;
    *(uint8_t*)0x7fff001fefbd = t436;
    *(uint8_t*)0x7fff001fefbc = t437;
    *(uint8_t*)0x7fff001fefbb = t438;
    *(uint8_t*)0x7fff001fefba = t439;
    *(uint8_t*)0x7fff001fefb9 = t440;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f7e9e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c3dfc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c3e0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809e7401: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809e7410: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1809e7421: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1809e7441: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd968fb1f26d2ec77;

    // 0x1809e7447: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2841;

    // 0x1809e7457: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbad2b8ebc4135088;

    // 0x1809e7460: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x1809e746c: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v2886;

    // 0x1809e747f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd968fb1f26d2ec78;

    // 0x1809e7497: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2916;

    // 0x1809e74b1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t448;
    *(uint8_t*)0x7fff001fecbe = t449;
    *(uint8_t*)0x7fff001fecbd = t450;
    *(uint8_t*)0x7fff001fecbc = t451;
    *(uint8_t*)0x7fff001fecbb = t452;
    *(uint8_t*)0x7fff001fecba = t453;
    *(uint8_t*)0x7fff001fecb9 = t454;
    *(uint64_t*)0x7fff001fecb8 = v2953;

    // 0x1809e74bd: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v2972;

    // 0x1809e74c9: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t455;
    *(uint8_t*)0x7fff001fed86 = t456;
    *(uint8_t*)0x7fff001fed85 = t457;
    *(uint8_t*)0x7fff001fed84 = t458;
    *(uint8_t*)0x7fff001fed83 = t459;
    *(uint8_t*)0x7fff001fed82 = t460;
    *(uint8_t*)0x7fff001fed81 = t461;
    *(uint64_t*)0x7fff001fed80 = v2985;

    // 0x1809e74d8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x1809e74e7: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3011;

    // 0x1809e74f6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t469;
    *(uint8_t*)0x7fff001fed6e = t470;
    *(uint8_t*)0x7fff001fed6d = t471;
    *(uint8_t*)0x7fff001fed6c = t472;
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint64_t*)0x7fff001fed68 = v3024;

    // 0x1809e7505: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t476;
    *(uint8_t*)0x7fff001fedc6 = t477;
    *(uint8_t*)0x7fff001fedc5 = t478;
    *(uint8_t*)0x7fff001fedc4 = t479;
    *(uint8_t*)0x7fff001fedc3 = t480;
    *(uint8_t*)0x7fff001fedc2 = t481;
    *(uint8_t*)0x7fff001fedc1 = t482;
    *(uint64_t*)0x7fff001fedc0 = v3037;

    // 0x1809e7511: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3050;

    // 0x1809e751d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t483;
    *(uint8_t*)0x7fff001fecd6 = t484;
    *(uint8_t*)0x7fff001fecd5 = t485;
    *(uint8_t*)0x7fff001fecd4 = t486;
    *(uint8_t*)0x7fff001fecd3 = t487;
    *(uint8_t*)0x7fff001fecd2 = t488;
    *(uint8_t*)0x7fff001fecd1 = t489;
    *(uint64_t*)0x7fff001fecd0 = v3063;

    // 0x1809e752c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t490;
    *(uint8_t*)0x7fff001fecce = t491;
    *(uint8_t*)0x7fff001feccd = t492;
    *(uint8_t*)0x7fff001feccc = t493;
    *(uint8_t*)0x7fff001feccb = t494;
    *(uint8_t*)0x7fff001fecca = t495;
    *(uint8_t*)0x7fff001fecc9 = t496;
    *(uint64_t*)0x7fff001fecc8 = v3076;

    // 0x1809e753b: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v3089;

    // 0x1809e754a: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t497;
    *(uint8_t*)0x7fff001feca6 = t498;
    *(uint8_t*)0x7fff001feca5 = t499;
    *(uint8_t*)0x7fff001feca4 = t500;
    *(uint8_t*)0x7fff001feca3 = t501;
    *(uint8_t*)0x7fff001feca2 = t502;
    *(uint8_t*)0x7fff001feca1 = t503;
    *(uint64_t*)0x7fff001feca0 = v3102;

    // 0x1809e7559: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v3115;

    // 0x1809e7563: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3128;

    // 0x1809e756a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1809e7586: cmp rax, 0x34
    *(bytes<0>*)<sym> = t511;

    // 0x1809e758a: mov ecx, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x1809e758d: adc ecx, 0
    *(bytes<0>*)<sym> = t513;

    // 0x1809e75e6: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x1809e7613: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1809e76da: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3277;

    // 0x1809e76e3: mov dword ptr [rbp - 0xf0], ebx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1809e76ee: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3613;

    // 0x1809e773a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3699;

    // 0x1809e77a0: cmp rax, 0x30
    *(bytes<0>*)<sym> = t514;

    // 0x1809e77a4: adc r11d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x1809e77cd: cmp rdx, rax
    *(bytes<0>*)<sym> = v3875;

    // 0x1809e77e7: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3741;

    // 0x1809e7857: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3990;

    // 0x1809e793d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4401;

    // 0x1809e795b: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4439;

    // 0x1809e7973: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v4196;

    // 0x1809e7981: mov dword ptr [rbp - 0xec], r9d
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1809e79bc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4542;

    // 0x1809e79e5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4595;

    // 0x1809e7ab6: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v4819;

    // 0x1809e7ac3: mov edx, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1809e7ac5: and edx, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x1809e7ac8: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t516;

    // 0x1809e7acb: and edi, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x1809e7adc: mov r11d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1809e7adf: and r11d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x1809e7ae5: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e7aee: add r10d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1809e7af1: and r9d, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1809e7b08: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e7b0e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e7b2c: movzx eax, r8b
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1809e7b37: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t524;
    *(uint8_t*)0x7fff001fecf6 = t525;
    *(uint8_t*)0x7fff001fecf5 = t526;
    *(uint8_t*)0x7fff001fecf4 = t527;
    *(uint8_t*)0x7fff001fecf3 = t528;
    *(uint8_t*)0x7fff001fecf2 = t529;
    *(uint8_t*)0x7fff001fecf1 = t530;
    *(uint64_t*)0x7fff001fecf0 = v5028;

    // 0x1809e7c06: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4635;

    // 0x1809e7c14: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5268;

    // 0x1809e7c67: cmp r10, rax
    *(bytes<0>*)<sym> = 0x84bb7935266ecff6;

    // 0x1809e7c9c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5428;

    // 0x1809e7d39: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5603;

    // 0x1809e7d85: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5689;

    // 0x1809e7dae: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v5727;

    // 0x1809e7dc0: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5746;

    // 0x1809e7dd8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5782;

    // 0x1809e7de3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5799;

    // 0x1809e7dfe: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5837;

    // 0x1809e7e5b: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5949;

    // 0x1809e7e99: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6019;

    // 0x1809e7ea7: mov qword ptr [rbp - 0x150], r14
    *(uint64_t*)0x7fff001fece0 = v6048;

    // 0x1809e7ed2: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6100;

    // 0x1809e7fc7: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6394;

    // 0x1809e8016: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3451d951f39af416;

    // 0x1809e8038: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v6279;

    // 0x1809e8068: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6586;

    // 0x1809e80c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6714;

    // 0x1809e8136: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6833;

    // 0x1809e8196: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t531;
    *(uint8_t*)0x7fff001feda6 = t532;
    *(uint8_t*)0x7fff001feda5 = t533;
    *(uint8_t*)0x7fff001feda4 = t534;
    *(uint8_t*)0x7fff001feda3 = t535;
    *(uint8_t*)0x7fff001feda2 = t536;
    *(uint8_t*)0x7fff001feda1 = t537;
    *(uint64_t*)0x7fff001feda0 = v6937;

    // 0x1809e81ee: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7029;

    // 0x1809e820f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t538;
    *(uint8_t*)0x7fff001fedae = t539;
    *(uint8_t*)0x7fff001fedad = t540;
    *(uint8_t*)0x7fff001fedac = t541;
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint64_t*)0x7fff001feda8 = v7089;

    // 0x1809e82c9: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v7027;

    // 0x1809e82da: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t545;
    *(uint8_t*)0x7fff001fed7e = t546;
    *(uint8_t*)0x7fff001fed7d = t547;
    *(uint8_t*)0x7fff001fed7c = t548;
    *(uint8_t*)0x7fff001fed7b = t549;
    *(uint8_t*)0x7fff001fed7a = t550;
    *(uint8_t*)0x7fff001fed79 = t551;
    *(uint64_t*)0x7fff001fed78 = v7348;

    // 0x1809e831a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7401;

    // 0x1809e8396: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6514;

    // 0x1809e83c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v7601;

    // 0x1809e83cd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7618;

    // 0x1809e83d4: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v7636;

    // 0x1809e83fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t559;
    *(uint8_t*)0x7fff001fedc6 = t560;
    *(uint8_t*)0x7fff001fedc5 = t561;
    *(uint8_t*)0x7fff001fedc4 = t562;
    *(uint8_t*)0x7fff001fedc3 = t563;
    *(uint8_t*)0x7fff001fedc2 = t564;
    *(uint8_t*)0x7fff001fedc1 = t565;
    *(uint64_t*)0x7fff001fedc0 = v7670;

    // 0x1809e844a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v7754;

    // 0x1809e8455: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7774;

    // 0x1809e84bb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7892;

    // 0x1809e84d1: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v7920;

    // 0x1809e84dc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t573;
    *(uint8_t*)0x7fff001fed96 = t574;
    *(uint8_t*)0x7fff001fed95 = t575;
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint8_t*)0x7fff001fed93 = t577;
    *(uint8_t*)0x7fff001fed92 = t578;
    *(uint8_t*)0x7fff001fed91 = t579;
    *(uint64_t*)0x7fff001fed90 = v7938;

    // 0x1809e84f5: cmp qword ptr [rbp - 0xa8], rbx
    *(bytes<0>*)<sym> = v7774;

    // 0x1809e8512: mov qword ptr [r15 + r11], r13
    *(uint8_t*)0x7fff001fedb7 = t580;
    *(uint8_t*)0x7fff001fedb6 = t581;
    *(uint8_t*)0x7fff001fedb5 = t582;
    *(uint8_t*)0x7fff001fedb4 = t583;
    *(uint8_t*)0x7fff001fedb3 = t584;
    *(uint8_t*)0x7fff001fedb2 = t585;
    *(uint8_t*)0x7fff001fedb1 = t586;
    *(uint64_t*)0x7fff001fedb0 = v8000;

    // 0x1809e8522: cmp r10, rbx
    *(bytes<0>*)<sym> = v7844;

    // 0x1809e8530: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8055;

    // 0x1809e853b: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v8068;

    // 0x1809e8547: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v8081;

    // 0x1809e8553: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v8094;

    // 0x1809e855b: mov qword ptr [r12 + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v7545;

    // 0x1809e856a: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t608;
    *(uint8_t*)0x7fff001feee6 = t609;
    *(uint8_t*)0x7fff001feee5 = t610;
    *(uint8_t*)0x7fff001feee4 = t611;
    *(uint8_t*)0x7fff001feee3 = t612;
    *(uint8_t*)0x7fff001feee2 = t613;
    *(uint8_t*)0x7fff001feee1 = t614;
    *(uint64_t*)0x7fff001feee0 = v8118;

    // 0x1809e8576: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t615;
    *(uint8_t*)0x7fff001feefe = t616;
    *(uint8_t*)0x7fff001feefd = t617;
    *(uint8_t*)0x7fff001feefc = t618;
    *(uint8_t*)0x7fff001feefb = t619;
    *(uint8_t*)0x7fff001feefa = t620;
    *(uint8_t*)0x7fff001feef9 = t621;
    *(uint64_t*)0x7fff001feef8 = v8131;

    // 0x1809e8585: cmp rax, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e8590: adc ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t622;

    // 0x1809e8596: cmp rdi, rax
    *(bytes<0>*)<sym> = t623;

    // 0x1809e8599: adc esi, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1809e862d: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t625;
    *(uint8_t*)0x7fff001fef0e = t626;
    *(uint8_t*)0x7fff001fef0d = t627;
    *(uint8_t*)0x7fff001fef0c = t628;
    *(uint8_t*)0x7fff001fef0b = t629;
    *(uint8_t*)0x7fff001fef0a = t630;
    *(uint8_t*)0x7fff001fef09 = t631;
    *(uint64_t*)0x7fff001fef08 = v8365;

    // 0x1809e865f: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v8402;

    // 0x1809e86b4: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t632;
    *(uint8_t*)0x7fff001fef66 = t633;
    *(uint8_t*)0x7fff001fef65 = t634;
    *(uint8_t*)0x7fff001fef64 = t635;
    *(uint8_t*)0x7fff001fef63 = t636;
    *(uint8_t*)0x7fff001fef62 = t637;
    *(uint8_t*)0x7fff001fef61 = t638;
    *(uint64_t*)0x7fff001fef60 = v8465;

    // 0x1809e86d8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8499;

    // 0x1809e86ea: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t639;
    *(uint8_t*)0x7fff001fef7e = t640;
    *(uint8_t*)0x7fff001fef7d = t641;
    *(uint8_t*)0x7fff001fef7c = t642;
    *(uint8_t*)0x7fff001fef7b = t643;
    *(uint8_t*)0x7fff001fef7a = t644;
    *(uint8_t*)0x7fff001fef79 = t645;
    *(uint64_t*)0x7fff001fef78 = v8523;

    // 0x1809e874a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8586;

    // 0x1809e87e5: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8772;

    // 0x1809e881f: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t646;
    *(uint8_t*)0x7fff001fefbe = t647;
    *(uint8_t*)0x7fff001fefbd = t648;
    *(uint8_t*)0x7fff001fefbc = t649;
    *(uint8_t*)0x7fff001fefbb = t650;
    *(uint8_t*)0x7fff001fefba = t651;
    *(uint8_t*)0x7fff001fefb9 = t652;
    *(uint64_t*)0x7fff001fefb8 = v8817;

    // 0x1809e889e: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8941;

    // 0x1809e8934: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9118;

    // 0x1809e89c9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9267;

    // 0x1809e8a00: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9316;

    // 0x180bf83fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t653;
    *(uint8_t*)0x7fff001fee36 = t654;
    *(uint8_t*)0x7fff001fee35 = t655;
    *(uint8_t*)0x7fff001fee34 = t656;
    *(uint8_t*)0x7fff001fee33 = t657;
    *(uint8_t*)0x7fff001fee32 = t658;
    *(uint8_t*)0x7fff001fee31 = t659;
    *(uint64_t*)0x7fff001fee30 = v9545;

    // 0x180bf842e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xea09ee748804df69;

    // 0x180bf8435: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v9602;

    // 0x180bf8446: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xea09ee748804df6a;

    // 0x180bf844c: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v8053;

    // 0x180bf845a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9647;

    // 0x180bf8465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9660;

    // 0x180bf8496: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9713;

    // 0x180bf84dc: mov ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x180bf850e: mov ecx, eax
    *(bytes<0>*)<sym> = t661;

    // 0x180bf852a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t662;
    *(uint8_t*)0x7fff001fede6 = t663;
    *(uint8_t*)0x7fff001fede5 = t664;
    *(uint8_t*)0x7fff001fede4 = t665;
    *(uint8_t*)0x7fff001fede3 = t666;
    *(uint8_t*)0x7fff001fede2 = t667;
    *(uint8_t*)0x7fff001fede1 = t668;
    *(uint64_t*)0x7fff001fede0 = v9734;

    // 0x180bf8552: mov ecx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x180bf85a9: mov ecx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x180bf85c2: cmp r13, rax
    *(bytes<0>*)<sym> = t671;

    // 0x180bf85cd: and ecx, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x180bf85cf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t673;
    *(uint8_t*)0x7fff001fedde = t674;
    *(uint8_t*)0x7fff001feddd = t675;
    *(uint8_t*)0x7fff001feddc = t676;
    *(uint8_t*)0x7fff001feddb = t677;
    *(uint8_t*)0x7fff001fedda = t678;
    *(uint8_t*)0x7fff001fedd9 = t679;
    *(uint64_t*)0x7fff001fedd8 = v10093;

    // 0x180bf85ec: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t680;
    *(uint8_t*)0x7fff001fec8e = t681;
    *(uint8_t*)0x7fff001fec8d = t682;
    *(uint8_t*)0x7fff001fec8c = t683;
    *(uint8_t*)0x7fff001fec8b = t684;
    *(uint8_t*)0x7fff001fec8a = t685;
    *(uint8_t*)0x7fff001fec89 = t686;
    *(uint64_t*)0x7fff001fec88 = v10119;

    // 0x180bf85f6: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v10138;

    // 0x180bf8601: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t687;
    *(uint8_t*)0x7fff001fee16 = t688;
    *(uint8_t*)0x7fff001fee15 = t689;
    *(uint8_t*)0x7fff001fee14 = t690;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v10151;

    // 0x180bf8609: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t694;
    *(uint8_t*)0x7fff001fed2e = t695;
    *(uint8_t*)0x7fff001fed2d = t696;
    *(uint8_t*)0x7fff001fed2c = t697;
    *(uint8_t*)0x7fff001fed2b = t698;
    *(uint8_t*)0x7fff001fed2a = t699;
    *(uint8_t*)0x7fff001fed29 = t700;
    *(uint64_t*)0x7fff001fed28 = v10164;

    // 0x180bf8617: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t701;
    *(uint8_t*)0x7fff001fed0e = t702;
    *(uint8_t*)0x7fff001fed0d = t703;
    *(uint8_t*)0x7fff001fed0c = t704;
    *(uint8_t*)0x7fff001fed0b = t705;
    *(uint8_t*)0x7fff001fed0a = t706;
    *(uint8_t*)0x7fff001fed09 = t707;
    *(uint64_t*)0x7fff001fed08 = v10177;

    // 0x180bf8625: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v10190;

    // 0x180bf8633: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t708;
    *(uint8_t*)0x7fff001fed36 = t709;
    *(uint8_t*)0x7fff001fed35 = t710;
    *(uint8_t*)0x7fff001fed34 = t711;
    *(uint8_t*)0x7fff001fed33 = t712;
    *(uint8_t*)0x7fff001fed32 = t713;
    *(uint8_t*)0x7fff001fed31 = t714;
    *(uint64_t*)0x7fff001fed30 = v10203;

    // 0x180bf8641: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t715;
    *(uint8_t*)0x7fff001fedfe = t716;
    *(uint8_t*)0x7fff001fedfd = t717;
    *(uint8_t*)0x7fff001fedfc = t718;
    *(uint8_t*)0x7fff001fedfb = t719;
    *(uint8_t*)0x7fff001fedfa = t720;
    *(uint8_t*)0x7fff001fedf9 = t721;
    *(uint64_t*)0x7fff001fedf8 = v10216;

    // 0x180bf864c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v10229;

    // 0x180bf865a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t722;
    *(uint8_t*)0x7fff001fed76 = t723;
    *(uint8_t*)0x7fff001fed75 = t724;
    *(uint8_t*)0x7fff001fed74 = t725;
    *(uint8_t*)0x7fff001fed73 = t726;
    *(uint8_t*)0x7fff001fed72 = t727;
    *(uint8_t*)0x7fff001fed71 = t728;
    *(uint64_t*)0x7fff001fed70 = v10242;

    // 0x180bf8668: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t729;
    *(uint8_t*)0x7fff001fedf6 = t730;
    *(uint8_t*)0x7fff001fedf5 = t731;
    *(uint8_t*)0x7fff001fedf4 = t732;
    *(uint8_t*)0x7fff001fedf3 = t733;
    *(uint8_t*)0x7fff001fedf2 = t734;
    *(uint8_t*)0x7fff001fedf1 = t735;
    *(uint64_t*)0x7fff001fedf0 = v10255;

    // 0x180bf8673: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10268;

    // 0x180bf8681: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10281;

    // 0x180bf868f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10294;

    // 0x180bf869d: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v10307;

    // 0x180bf86b2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t736;
    *(uint8_t*)0x7fff001fecae = t737;
    *(uint8_t*)0x7fff001fecad = t738;
    *(uint8_t*)0x7fff001fecac = t739;
    *(uint8_t*)0x7fff001fecab = t740;
    *(uint8_t*)0x7fff001fecaa = t741;
    *(uint8_t*)0x7fff001feca9 = t742;
    *(uint64_t*)0x7fff001feca8 = v10322;

    // 0x180bf86c0: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10335;

    // 0x180bf86ce: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10348;

    // 0x180bf86dc: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10361;

    // 0x180bf86f1: mov qword ptr [r9 + rbx], rsi
    *(uint8_t*)0x7fff001ff28f = t722;
    *(uint8_t*)0x7fff001ff28e = t723;
    *(uint8_t*)0x7fff001ff28d = t724;
    *(uint8_t*)0x7fff001ff28c = t725;
    *(uint8_t*)0x7fff001ff28b = t726;
    *(uint8_t*)0x7fff001ff28a = t727;
    *(uint8_t*)0x7fff001ff289 = t728;
    *(uint64_t*)0x7fff001ff288 = v10242;

    // 0x180bf8718: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t743;
    *(uint8_t*)0x7fff001fed16 = t744;
    *(uint8_t*)0x7fff001fed15 = t745;
    *(uint8_t*)0x7fff001fed14 = t746;
    *(uint8_t*)0x7fff001fed13 = t747;
    *(uint8_t*)0x7fff001fed12 = t748;
    *(uint8_t*)0x7fff001fed11 = t749;
    *(uint64_t*)0x7fff001fed10 = v10418;

    // 0x180bf8737: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc42caf6db8050bf3;

    // 0x180bf873e: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v10461;

    // 0x180bf874e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc42caf6db8050bf4;

    // 0x180bf8785: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7092b1bd10b2cea6;

    // 0x180bf87b4: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10607;

    // 0x180bf87c9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10624;

    // 0x180bf87d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10320;

    // 0x180bf87e3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10491;

    // 0x180bf87f4: mov dword ptr [r8 + rsi], eax
    *(uint32_t*)0x7fff001ff290 = 0x0;

    // 0x180bf8846: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001ff294 = v10754;

    // 0x180bf8882: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001ff02f = t750;
    *(uint8_t*)0x7fff001ff02e = t751;
    *(uint8_t*)0x7fff001ff02d = t752;
    *(uint8_t*)0x7fff001ff02c = t753;
    *(uint8_t*)0x7fff001ff02b = t754;
    *(uint8_t*)0x7fff001ff02a = t755;
    *(uint8_t*)0x7fff001ff029 = t756;
    *(uint64_t*)0x7fff001ff028 = v10826;

    // 0x180bf88f4: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v10954;

    // 0x180bf8908: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf1;
    *(uint64_t*)0x7fff001fece0 = v10975;

    // 0x180bf8915: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0x80;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xe0;
    *(uint8_t*)0x7fff001fece9 = 0xe;
    *(uint64_t*)0x7fff001fece8 = v10996;

    // 0x180bf8930: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001ff020 = v11021;

    // 0x180bf8989: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v10549;

    // 0x180bf89d1: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11211;

    // 0x180bf89de: mov ecx, esi
    *(bytes<0>*)<sym> = t757;

    // 0x180bf8a29: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t758;
    *(uint8_t*)0x7fff001fecfe = t759;
    *(uint8_t*)0x7fff001fecfd = t760;
    *(uint8_t*)0x7fff001fecfc = t761;
    *(uint8_t*)0x7fff001fecfb = t762;
    *(uint8_t*)0x7fff001fecfa = t763;
    *(uint8_t*)0x7fff001fecf9 = t764;
    *(uint64_t*)0x7fff001fecf8 = v11344;

    // 0x180bf8ae7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11556;

    // 0x180bf8af2: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v11573;

    // 0x180bf8b10: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v11160;

    // 0x180bf8b4a: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v11686;

    // 0x180bf8b95: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v11760;

    // 0x180bf8c30: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v9645;

    // 0x180bf8c57: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12027;

    // 0x180bf8c5f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v12040;

    // 0x180bf8c6b: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180bf8d1d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12270;

    // 0x180bf8d36: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12300;

    // 0x180bf8ddb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12500;

    // 0x180bf8df0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xaca286c6d11dd74c;

    // 0x180bf8e3a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7fdd704e0b9a163e;

    // 0x180bf8e41: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v12621;

    // 0x180bf8e8d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46f2eec52f4a81c;

    // 0x180bf8e96: mov dword ptr [rbp - 0x84], esi
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180bf8ecf: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v12797;

    // 0x180bf8f1e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v12905;

    // 0x180bf8f25: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t765;
    *(uint8_t*)0x7fff001fee26 = t766;
    *(uint8_t*)0x7fff001fee25 = t767;
    *(uint8_t*)0x7fff001fee24 = t768;
    *(uint8_t*)0x7fff001fee23 = t769;
    *(uint8_t*)0x7fff001fee22 = t770;
    *(uint8_t*)0x7fff001fee21 = t771;
    *(uint64_t*)0x7fff001fee20 = v12927;

    // 0x180bf8f38: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v12958;

    // 0x180bf8f42: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v12971;

    // 0x180bf8f4d: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v12991;

    // 0x180bf8f58: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13009;

    // 0x180bf8f63: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v13029;

    // 0x180bf8f8b: mov eax, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x180bf8f8e: or eax, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180bf8f90: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t774;

    // 0x180bf8f99: and edi, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x180bf8f9b: neg eax
    *(bytes<0>*)<sym> = t776;

    // 0x180bf8f9d: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t777;

    // 0x180bf8fa1: add edx, 0x1ff
    *(bytes<0>*)<sym> = t778;

    // 0x180bf8fa7: and edx, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x180bf8fac: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t780;
    *(uint8_t*)0x7fff001fed66 = t781;
    *(uint8_t*)0x7fff001fed65 = t782;
    *(uint8_t*)0x7fff001fed64 = t783;
    *(uint8_t*)0x7fff001fed63 = t784;
    *(uint8_t*)0x7fff001fed62 = t785;
    *(uint8_t*)0x7fff001fed61 = t786;
    *(uint64_t*)0x7fff001fed60 = v13133;

    // 0x180bf8fd7: cmp edi, esi
    *(bytes<0>*)<sym> = t787;

    // 0x180bf8fde: cmp edx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x180bf8fe4: mov r8d, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x180bf8fe7: sub r8d, esi
    *(bytes<0>*)<sym> = t790;

    // 0x180bf8ff4: mov r9d, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x180bf8ff7: shr r9d, 0x16
    *(bytes<0>*)<sym> = t791;

    // 0x180bf8ffd: mov r11d, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x180bf9000: add r11d, r9d
    *(bytes<0>*)<sym> = t792;

    // 0x180bf9007: and edi, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x180bf900b: cmp r8d, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x180bf9014: add r9d, esi
    *(bytes<0>*)<sym> = t795;

    // 0x180bf901b: and r8d, esi
    *(bytes<0>*)<sym> = t796;

    // 0x180bf901e: or r8d, ebx
    *(bytes<0>*)<sym> = t797;

    // 0x180bf9021: sub edi, r8d
    *(bytes<0>*)<sym> = t798;

    // 0x180bf90f4: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t799;
    *(uint8_t*)0x7fff001fede6 = t800;
    *(uint8_t*)0x7fff001fede5 = t801;
    *(uint8_t*)0x7fff001fede4 = t802;
    *(uint8_t*)0x7fff001fede3 = t803;
    *(uint8_t*)0x7fff001fede2 = t804;
    *(uint8_t*)0x7fff001fede1 = t805;
    *(uint64_t*)0x7fff001fede0 = v13580;

    // 0x180bf9316: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14335;

    // 0x180bf9373: mov qword ptr [r11], r10
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v14425;

    // 0x180bf937d: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v14438;

    // 0x180bf9381: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t820;
    *(uint8_t*)0x7fff001fee7e = t821;
    *(uint8_t*)0x7fff001fee7d = t822;
    *(uint8_t*)0x7fff001fee7c = t823;
    *(uint8_t*)0x7fff001fee7b = t824;
    *(uint8_t*)0x7fff001fee7a = t825;
    *(uint8_t*)0x7fff001fee79 = t826;
    *(uint64_t*)0x7fff001fee78 = v13540;

    // 0x180bf9385: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t827;
    *(uint8_t*)0x7fff001feebe = t828;
    *(uint8_t*)0x7fff001feebd = t829;
    *(uint8_t*)0x7fff001feebc = t830;
    *(uint8_t*)0x7fff001feebb = t831;
    *(uint8_t*)0x7fff001feeba = t832;
    *(uint8_t*)0x7fff001feeb9 = t833;
    *(uint64_t*)0x7fff001feeb8 = v13753;

    // 0x180bf9389: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t834;
    *(uint8_t*)0x7fff001feec6 = t835;
    *(uint8_t*)0x7fff001feec5 = t836;
    *(uint8_t*)0x7fff001feec4 = t837;
    *(uint8_t*)0x7fff001feec3 = t838;
    *(uint8_t*)0x7fff001feec2 = t839;
    *(uint8_t*)0x7fff001feec1 = t840;
    *(uint64_t*)0x7fff001feec0 = v13968;

    // 0x180bf9390: mov qword ptr [r11 + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v14072;

    // 0x180bf9397: mov qword ptr [r11 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t841;
    *(uint8_t*)0x7fff001fef0e = t842;
    *(uint8_t*)0x7fff001fef0d = t843;
    *(uint8_t*)0x7fff001fef0c = t844;
    *(uint8_t*)0x7fff001fef0b = t845;
    *(uint8_t*)0x7fff001fef0a = t846;
    *(uint8_t*)0x7fff001fef09 = t847;
    *(uint64_t*)0x7fff001fef08 = v14292;

    // 0x180bf939e: mov qword ptr [r11 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v14410;

    // 0x180bf93e8: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t848;
    *(uint8_t*)0x7fff001fef66 = t849;
    *(uint8_t*)0x7fff001fef65 = t850;
    *(uint8_t*)0x7fff001fef64 = t851;
    *(uint8_t*)0x7fff001fef63 = t852;
    *(uint8_t*)0x7fff001fef62 = t853;
    *(uint8_t*)0x7fff001fef61 = t854;
    *(uint64_t*)0x7fff001fef60 = v14569;

    // 0x180bf9482: mov qword ptr [r11 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v14724;

    // 0x180bf9489: mov qword ptr [r11 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v14737;

    // 0x180bf94f0: mov qword ptr [r11 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14819;

    // 0x180bf94f7: mov qword ptr [r11 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v14838;

    // 0x180bf9598: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t855;
    *(uint8_t*)0x7fff001fefb6 = t856;
    *(uint8_t*)0x7fff001fefb5 = t857;
    *(uint8_t*)0x7fff001fefb4 = t858;
    *(uint8_t*)0x7fff001fefb3 = t859;
    *(uint8_t*)0x7fff001fefb2 = t860;
    *(uint8_t*)0x7fff001fefb1 = t861;
    *(uint64_t*)0x7fff001fefb0 = v15057;

    // 0x180bf95f0: mov qword ptr [r11 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t862;
    *(uint8_t*)0x7fff001fefbe = t863;
    *(uint8_t*)0x7fff001fefbd = t864;
    *(uint8_t*)0x7fff001fefbc = t865;
    *(uint8_t*)0x7fff001fefbb = t866;
    *(uint8_t*)0x7fff001fefba = t867;
    *(uint8_t*)0x7fff001fefb9 = t868;
    *(uint64_t*)0x7fff001fefb8 = v15153;

    // 0x180bf964f: mov qword ptr [r11 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15212;

    // 0x180bf9656: mov qword ptr [r11 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15231;

    // 0x180bf9687: mov qword ptr [r11 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v15291;

    // 0x180bf96f5: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15398;

    // 0x180bf9717: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v15425;

    // 0x180bf973f: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t869;
    *(uint8_t*)0x7fff001fefee = t870;
    *(uint8_t*)0x7fff001fefed = t871;
    *(uint8_t*)0x7fff001fefec = t872;
    *(uint8_t*)0x7fff001fefeb = t873;
    *(uint8_t*)0x7fff001fefea = t874;
    *(uint8_t*)0x7fff001fefe9 = t875;
    *(uint64_t*)0x7fff001fefe8 = v15468;

    // 0x1803e2036: call 0x180390039
    *(uint64_t*)0x7fff001fee38 = 0x1803e203b;

    // 0x1803e2043: call 0x18017cb02
    *(uint64_t*)0x7fff001feff8 = 0x1803e2048;

    // 0x18017cb02: push r15
    *(uint8_t*)0x7fff001feff7 = t876;
    *(uint8_t*)0x7fff001feff6 = t877;
    *(uint8_t*)0x7fff001feff5 = t878;
    *(uint8_t*)0x7fff001feff4 = t879;
    *(uint8_t*)0x7fff001feff3 = t880;
    *(uint8_t*)0x7fff001feff2 = t881;
    *(uint8_t*)0x7fff001feff1 = t882;
    *(uint64_t*)0x7fff001feff0 = v15733;

    // 0x18017cb04: push r14
    *(uint8_t*)0x7fff001fefef = t883;
    *(uint8_t*)0x7fff001fefee = t884;
    *(uint8_t*)0x7fff001fefed = t885;
    *(uint8_t*)0x7fff001fefec = t886;
    *(uint8_t*)0x7fff001fefeb = t887;
    *(uint8_t*)0x7fff001fefea = t888;
    *(uint8_t*)0x7fff001fefe9 = t889;
    *(uint64_t*)0x7fff001fefe8 = v15737;

    // 0x18017cb06: push r13
    *(uint8_t*)0x7fff001fefe7 = t890;
    *(uint8_t*)0x7fff001fefe6 = t891;
    *(uint8_t*)0x7fff001fefe5 = t892;
    *(uint8_t*)0x7fff001fefe4 = t893;
    *(uint8_t*)0x7fff001fefe3 = t894;
    *(uint8_t*)0x7fff001fefe2 = t895;
    *(uint8_t*)0x7fff001fefe1 = t896;
    *(uint64_t*)0x7fff001fefe0 = v15757;

    // 0x18017cb08: push r12
    *(uint64_t*)0x7fff001fefd8 = v15747;

    // 0x18017cb0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t897;
    *(uint8_t*)0x7fff001fefd6 = t898;
    *(uint8_t*)0x7fff001fefd5 = t899;
    *(uint8_t*)0x7fff001fefd4 = t900;
    *(uint8_t*)0x7fff001fefd3 = t901;
    *(uint8_t*)0x7fff001fefd2 = t902;
    *(uint8_t*)0x7fff001fefd1 = t903;
    *(uint64_t*)0x7fff001fefd0 = v15753;

    // 0x18017cb0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t904;
    *(uint8_t*)0x7fff001fefce = t905;
    *(uint8_t*)0x7fff001fefcd = t906;
    *(uint8_t*)0x7fff001fefcc = t907;
    *(uint8_t*)0x7fff001fefcb = t908;
    *(uint8_t*)0x7fff001fefca = t909;
    *(uint8_t*)0x7fff001fefc9 = t910;
    *(uint64_t*)0x7fff001fefc8 = v15711;

    // 0x18017cb0c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t911;
    *(uint8_t*)0x7fff001fefc6 = t912;
    *(uint8_t*)0x7fff001fefc5 = t913;
    *(uint8_t*)0x7fff001fefc4 = t914;
    *(uint8_t*)0x7fff001fefc3 = t915;
    *(uint8_t*)0x7fff001fefc2 = t916;
    *(uint8_t*)0x7fff001fefc1 = t917;
    *(uint64_t*)0x7fff001fefc0 = v15767;

    // 0x18017cb0d: push rbx
    *(uint8_t*)0x7fff001fefbf = t918;
    *(uint8_t*)0x7fff001fefbe = t919;
    *(uint8_t*)0x7fff001fefbd = t920;
    *(uint8_t*)0x7fff001fefbc = t921;
    *(uint8_t*)0x7fff001fefbb = t922;
    *(uint8_t*)0x7fff001fefba = t923;
    *(uint8_t*)0x7fff001fefb9 = t924;
    *(uint64_t*)0x7fff001fefb8 = v15745;

    // 0x18017cb5c: mov qword ptr [rsp + 0x238], rdx
    *(uint8_t*)0x7fff001fecbf = t925;
    *(uint8_t*)0x7fff001fecbe = t926;
    *(uint8_t*)0x7fff001fecbd = t927;
    *(uint8_t*)0x7fff001fecbc = t928;
    *(uint8_t*)0x7fff001fecbb = t929;
    *(uint8_t*)0x7fff001fecba = t930;
    *(uint8_t*)0x7fff001fecb9 = t931;
    *(uint64_t*)0x7fff001fecb8 = v15727;

    // 0x18017cb90: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001feb2f = t932;
    *(uint8_t*)0x7fff001feb2e = t933;
    *(uint8_t*)0x7fff001feb2d = t934;
    *(uint8_t*)0x7fff001feb2c = t935;
    *(uint8_t*)0x7fff001feb2b = t936;
    *(uint8_t*)0x7fff001feb2a = t937;
    *(uint8_t*)0x7fff001feb29 = t938;
    *(uint64_t*)0x7fff001feb28 = v16041;

    // 0x18017cbbe: mov qword ptr [rsp + 0x250], r8
    *(uint8_t*)0x7fff001fecd7 = t939;
    *(uint8_t*)0x7fff001fecd6 = t940;
    *(uint8_t*)0x7fff001fecd5 = t941;
    *(uint8_t*)0x7fff001fecd4 = t942;
    *(uint8_t*)0x7fff001fecd3 = t943;
    *(uint8_t*)0x7fff001fecd2 = t944;
    *(uint8_t*)0x7fff001fecd1 = t945;
    *(uint64_t*)0x7fff001fecd0 = v16115;

    // 0x18017cbcb: call 0x1802925d0
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x1;
    *(uint8_t*)0x7fff001fea7b = 0x80;
    *(uint8_t*)0x7fff001fea7a = 0x17;
    *(uint8_t*)0x7fff001fea79 = 0xcb;
    *(uint64_t*)0x7fff001fea78 = 0x18017cbd0;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t946;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t947;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t948;

    // 0x180292889: test byte ptr [rip + 0x77944], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t248;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t249;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t250;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t251;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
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

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t252;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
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

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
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

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t253;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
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

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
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

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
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

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint128_t*)0x7fff001fefd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint128_t*)0x7fff001fefe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t254;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint128_t*)0x7fff001feff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint8_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint128_t*)0x7fff001ff000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint8_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint128_t*)0x7fff001ff010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t255;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t256;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint8_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint128_t*)0x7fff001ff160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t257;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint128_t*)0x7fff001ff170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint128_t*)0x7fff001ff190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint8_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint128_t*)0x7fff001ff1b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint8_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint128_t*)0x7fff001ff1c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint128_t*)0x7fff001ff1d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t258;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint8_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint128_t*)0x7fff001ff220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint128_t*)0x7fff001ff230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint8_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint128_t*)0x7fff001ff240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint8_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint128_t*)0x7fff001ff250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint8_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint128_t*)0x7fff001ff260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t259;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint8_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint128_t*)0x7fff001ff270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint128_t*)0x7fff001ff280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint8_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint128_t*)0x7fff001ff290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint8_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint128_t*)0x7fff001ff2a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint8_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint128_t*)0x7fff001ff2b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint8_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint128_t*)0x7fff001ff2c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint8_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint128_t*)0x7fff001ff2d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint8_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint128_t*)0x7fff001ff2e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t260;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint8_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint128_t*)0x7fff001ff2f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint8_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint128_t*)0x7fff001ff300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint8_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint128_t*)0x7fff001ff320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint8_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint128_t*)0x7fff001ff330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint8_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint128_t*)0x7fff001ff340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint8_t*)0x7fff001ff358 = 0x0;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint128_t*)0x7fff001ff350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint8_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint128_t*)0x7fff001ff360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t261;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff37f = 0x0;
    *(uint8_t*)0x7fff001ff37e = 0x0;
    *(uint8_t*)0x7fff001ff37d = 0x0;
    *(uint8_t*)0x7fff001ff37c = 0x0;
    *(uint8_t*)0x7fff001ff37b = 0x0;
    *(uint8_t*)0x7fff001ff37a = 0x0;
    *(uint8_t*)0x7fff001ff379 = 0x0;
    *(uint8_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint128_t*)0x7fff001ff370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint8_t*)0x7fff001ff388 = 0x0;
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint128_t*)0x7fff001ff380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint8_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint128_t*)0x7fff001ff390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint8_t*)0x7fff001ff3a8 = 0x0;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint128_t*)0x7fff001ff3a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint8_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint128_t*)0x7fff001ff3b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint8_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint128_t*)0x7fff001ff3c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint8_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint128_t*)0x7fff001ff3d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint8_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint128_t*)0x7fff001ff3e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t262;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint8_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint128_t*)0x7fff001ff3f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint8_t*)0x7fff001ff408 = 0x0;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint128_t*)0x7fff001ff400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint8_t*)0x7fff001ff418 = 0x0;
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint128_t*)0x7fff001ff410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint8_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint128_t*)0x7fff001ff420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint8_t*)0x7fff001ff438 = 0x0;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint128_t*)0x7fff001ff430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint8_t*)0x7fff001ff448 = 0x0;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint128_t*)0x7fff001ff440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff45f = 0x0;
    *(uint8_t*)0x7fff001ff45e = 0x0;
    *(uint8_t*)0x7fff001ff45d = 0x0;
    *(uint8_t*)0x7fff001ff45c = 0x0;
    *(uint8_t*)0x7fff001ff45b = 0x0;
    *(uint8_t*)0x7fff001ff45a = 0x0;
    *(uint8_t*)0x7fff001ff459 = 0x0;
    *(uint8_t*)0x7fff001ff458 = 0x0;
    *(uint8_t*)0x7fff001ff457 = 0x0;
    *(uint8_t*)0x7fff001ff456 = 0x0;
    *(uint8_t*)0x7fff001ff455 = 0x0;
    *(uint8_t*)0x7fff001ff454 = 0x0;
    *(uint8_t*)0x7fff001ff453 = 0x0;
    *(uint8_t*)0x7fff001ff452 = 0x0;
    *(uint8_t*)0x7fff001ff451 = 0x0;
    *(uint128_t*)0x7fff001ff450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff46f = 0x0;
    *(uint8_t*)0x7fff001ff46e = 0x0;
    *(uint8_t*)0x7fff001ff46d = 0x0;
    *(uint8_t*)0x7fff001ff46c = 0x0;
    *(uint8_t*)0x7fff001ff46b = 0x0;
    *(uint8_t*)0x7fff001ff46a = 0x0;
    *(uint8_t*)0x7fff001ff469 = 0x0;
    *(uint8_t*)0x7fff001ff468 = 0x0;
    *(uint8_t*)0x7fff001ff467 = 0x0;
    *(uint8_t*)0x7fff001ff466 = 0x0;
    *(uint8_t*)0x7fff001ff465 = 0x0;
    *(uint8_t*)0x7fff001ff464 = 0x0;
    *(uint8_t*)0x7fff001ff463 = 0x0;
    *(uint8_t*)0x7fff001ff462 = 0x0;
    *(uint8_t*)0x7fff001ff461 = 0x0;
    *(uint128_t*)0x7fff001ff460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t263;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint8_t*)0x7fff001ff478 = 0x0;
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint128_t*)0x7fff001ff470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff48f = 0x0;
    *(uint8_t*)0x7fff001ff48e = 0x0;
    *(uint8_t*)0x7fff001ff48d = 0x0;
    *(uint8_t*)0x7fff001ff48c = 0x0;
    *(uint8_t*)0x7fff001ff48b = 0x0;
    *(uint8_t*)0x7fff001ff48a = 0x0;
    *(uint8_t*)0x7fff001ff489 = 0x0;
    *(uint8_t*)0x7fff001ff488 = 0x0;
    *(uint8_t*)0x7fff001ff487 = 0x0;
    *(uint8_t*)0x7fff001ff486 = 0x0;
    *(uint8_t*)0x7fff001ff485 = 0x0;
    *(uint8_t*)0x7fff001ff484 = 0x0;
    *(uint8_t*)0x7fff001ff483 = 0x0;
    *(uint8_t*)0x7fff001ff482 = 0x0;
    *(uint8_t*)0x7fff001ff481 = 0x0;
    *(uint128_t*)0x7fff001ff480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff49f = 0x0;
    *(uint8_t*)0x7fff001ff49e = 0x0;
    *(uint8_t*)0x7fff001ff49d = 0x0;
    *(uint8_t*)0x7fff001ff49c = 0x0;
    *(uint8_t*)0x7fff001ff49b = 0x0;
    *(uint8_t*)0x7fff001ff49a = 0x0;
    *(uint8_t*)0x7fff001ff499 = 0x0;
    *(uint8_t*)0x7fff001ff498 = 0x0;
    *(uint8_t*)0x7fff001ff497 = 0x0;
    *(uint8_t*)0x7fff001ff496 = 0x0;
    *(uint8_t*)0x7fff001ff495 = 0x0;
    *(uint8_t*)0x7fff001ff494 = 0x0;
    *(uint8_t*)0x7fff001ff493 = 0x0;
    *(uint8_t*)0x7fff001ff492 = 0x0;
    *(uint8_t*)0x7fff001ff491 = 0x0;
    *(uint128_t*)0x7fff001ff490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff4af = 0x0;
    *(uint8_t*)0x7fff001ff4ae = 0x0;
    *(uint8_t*)0x7fff001ff4ad = 0x0;
    *(uint8_t*)0x7fff001ff4ac = 0x0;
    *(uint8_t*)0x7fff001ff4ab = 0x0;
    *(uint8_t*)0x7fff001ff4aa = 0x0;
    *(uint8_t*)0x7fff001ff4a9 = 0x0;
    *(uint8_t*)0x7fff001ff4a8 = 0x0;
    *(uint8_t*)0x7fff001ff4a7 = 0x0;
    *(uint8_t*)0x7fff001ff4a6 = 0x0;
    *(uint8_t*)0x7fff001ff4a5 = 0x0;
    *(uint8_t*)0x7fff001ff4a4 = 0x0;
    *(uint8_t*)0x7fff001ff4a3 = 0x0;
    *(uint8_t*)0x7fff001ff4a2 = 0x0;
    *(uint8_t*)0x7fff001ff4a1 = 0x0;
    *(uint128_t*)0x7fff001ff4a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff4bf = 0x0;
    *(uint8_t*)0x7fff001ff4be = 0x0;
    *(uint8_t*)0x7fff001ff4bd = 0x0;
    *(uint8_t*)0x7fff001ff4bc = 0x0;
    *(uint8_t*)0x7fff001ff4bb = 0x0;
    *(uint8_t*)0x7fff001ff4ba = 0x0;
    *(uint8_t*)0x7fff001ff4b9 = 0x0;
    *(uint8_t*)0x7fff001ff4b8 = 0x0;
    *(uint8_t*)0x7fff001ff4b7 = 0x0;
    *(uint8_t*)0x7fff001ff4b6 = 0x0;
    *(uint8_t*)0x7fff001ff4b5 = 0x0;
    *(uint8_t*)0x7fff001ff4b4 = 0x0;
    *(uint8_t*)0x7fff001ff4b3 = 0x0;
    *(uint8_t*)0x7fff001ff4b2 = 0x0;
    *(uint8_t*)0x7fff001ff4b1 = 0x0;
    *(uint128_t*)0x7fff001ff4b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff4cf = 0x0;
    *(uint8_t*)0x7fff001ff4ce = 0x0;
    *(uint8_t*)0x7fff001ff4cd = 0x0;
    *(uint8_t*)0x7fff001ff4cc = 0x0;
    *(uint8_t*)0x7fff001ff4cb = 0x0;
    *(uint8_t*)0x7fff001ff4ca = 0x0;
    *(uint8_t*)0x7fff001ff4c9 = 0x0;
    *(uint8_t*)0x7fff001ff4c8 = 0x0;
    *(uint8_t*)0x7fff001ff4c7 = 0x0;
    *(uint8_t*)0x7fff001ff4c6 = 0x0;
    *(uint8_t*)0x7fff001ff4c5 = 0x0;
    *(uint8_t*)0x7fff001ff4c4 = 0x0;
    *(uint8_t*)0x7fff001ff4c3 = 0x0;
    *(uint8_t*)0x7fff001ff4c2 = 0x0;
    *(uint8_t*)0x7fff001ff4c1 = 0x0;
    *(uint128_t*)0x7fff001ff4c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff4df = 0x0;
    *(uint8_t*)0x7fff001ff4de = 0x0;
    *(uint8_t*)0x7fff001ff4dd = 0x0;
    *(uint8_t*)0x7fff001ff4dc = 0x0;
    *(uint8_t*)0x7fff001ff4db = 0x0;
    *(uint8_t*)0x7fff001ff4da = 0x0;
    *(uint8_t*)0x7fff001ff4d9 = 0x0;
    *(uint8_t*)0x7fff001ff4d8 = 0x0;
    *(uint8_t*)0x7fff001ff4d7 = 0x0;
    *(uint8_t*)0x7fff001ff4d6 = 0x0;
    *(uint8_t*)0x7fff001ff4d5 = 0x0;
    *(uint8_t*)0x7fff001ff4d4 = 0x0;
    *(uint8_t*)0x7fff001ff4d3 = 0x0;
    *(uint8_t*)0x7fff001ff4d2 = 0x0;
    *(uint8_t*)0x7fff001ff4d1 = 0x0;
    *(uint128_t*)0x7fff001ff4d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff4ef = 0x0;
    *(uint8_t*)0x7fff001ff4ee = 0x0;
    *(uint8_t*)0x7fff001ff4ed = 0x0;
    *(uint8_t*)0x7fff001ff4ec = 0x0;
    *(uint8_t*)0x7fff001ff4eb = 0x0;
    *(uint8_t*)0x7fff001ff4ea = 0x0;
    *(uint8_t*)0x7fff001ff4e9 = 0x0;
    *(uint8_t*)0x7fff001ff4e8 = 0x0;
    *(uint8_t*)0x7fff001ff4e7 = 0x0;
    *(uint8_t*)0x7fff001ff4e6 = 0x0;
    *(uint8_t*)0x7fff001ff4e5 = 0x0;
    *(uint8_t*)0x7fff001ff4e4 = 0x0;
    *(uint8_t*)0x7fff001ff4e3 = 0x0;
    *(uint8_t*)0x7fff001ff4e2 = 0x0;
    *(uint8_t*)0x7fff001ff4e1 = 0x0;
    *(uint128_t*)0x7fff001ff4e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t264;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff4ff = 0x0;
    *(uint8_t*)0x7fff001ff4fe = 0x0;
    *(uint8_t*)0x7fff001ff4fd = 0x0;
    *(uint8_t*)0x7fff001ff4fc = 0x0;
    *(uint8_t*)0x7fff001ff4fb = 0x0;
    *(uint8_t*)0x7fff001ff4fa = 0x0;
    *(uint8_t*)0x7fff001ff4f9 = 0x0;
    *(uint8_t*)0x7fff001ff4f8 = 0x0;
    *(uint8_t*)0x7fff001ff4f7 = 0x0;
    *(uint8_t*)0x7fff001ff4f6 = 0x0;
    *(uint8_t*)0x7fff001ff4f5 = 0x0;
    *(uint8_t*)0x7fff001ff4f4 = 0x0;
    *(uint8_t*)0x7fff001ff4f3 = 0x0;
    *(uint8_t*)0x7fff001ff4f2 = 0x0;
    *(uint8_t*)0x7fff001ff4f1 = 0x0;
    *(uint128_t*)0x7fff001ff4f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff50f = 0x0;
    *(uint8_t*)0x7fff001ff50e = 0x0;
    *(uint8_t*)0x7fff001ff50d = 0x0;
    *(uint8_t*)0x7fff001ff50c = 0x0;
    *(uint8_t*)0x7fff001ff50b = 0x0;
    *(uint8_t*)0x7fff001ff50a = 0x0;
    *(uint8_t*)0x7fff001ff509 = 0x0;
    *(uint8_t*)0x7fff001ff508 = 0x0;
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint128_t*)0x7fff001ff500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff51f = 0x0;
    *(uint8_t*)0x7fff001ff51e = 0x0;
    *(uint8_t*)0x7fff001ff51d = 0x0;
    *(uint8_t*)0x7fff001ff51c = 0x0;
    *(uint8_t*)0x7fff001ff51b = 0x0;
    *(uint8_t*)0x7fff001ff51a = 0x0;
    *(uint8_t*)0x7fff001ff519 = 0x0;
    *(uint8_t*)0x7fff001ff518 = 0x0;
    *(uint8_t*)0x7fff001ff517 = 0x0;
    *(uint8_t*)0x7fff001ff516 = 0x0;
    *(uint8_t*)0x7fff001ff515 = 0x0;
    *(uint8_t*)0x7fff001ff514 = 0x0;
    *(uint8_t*)0x7fff001ff513 = 0x0;
    *(uint8_t*)0x7fff001ff512 = 0x0;
    *(uint8_t*)0x7fff001ff511 = 0x0;
    *(uint128_t*)0x7fff001ff510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff52f = 0x0;
    *(uint8_t*)0x7fff001ff52e = 0x0;
    *(uint8_t*)0x7fff001ff52d = 0x0;
    *(uint8_t*)0x7fff001ff52c = 0x0;
    *(uint8_t*)0x7fff001ff52b = 0x0;
    *(uint8_t*)0x7fff001ff52a = 0x0;
    *(uint8_t*)0x7fff001ff529 = 0x0;
    *(uint8_t*)0x7fff001ff528 = 0x0;
    *(uint8_t*)0x7fff001ff527 = 0x0;
    *(uint8_t*)0x7fff001ff526 = 0x0;
    *(uint8_t*)0x7fff001ff525 = 0x0;
    *(uint8_t*)0x7fff001ff524 = 0x0;
    *(uint8_t*)0x7fff001ff523 = 0x0;
    *(uint8_t*)0x7fff001ff522 = 0x0;
    *(uint8_t*)0x7fff001ff521 = 0x0;
    *(uint128_t*)0x7fff001ff520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff53f = 0x0;
    *(uint8_t*)0x7fff001ff53e = 0x0;
    *(uint8_t*)0x7fff001ff53d = 0x0;
    *(uint8_t*)0x7fff001ff53c = 0x0;
    *(uint8_t*)0x7fff001ff53b = 0x0;
    *(uint8_t*)0x7fff001ff53a = 0x0;
    *(uint8_t*)0x7fff001ff539 = 0x0;
    *(uint8_t*)0x7fff001ff538 = 0x0;
    *(uint8_t*)0x7fff001ff537 = 0x0;
    *(uint8_t*)0x7fff001ff536 = 0x0;
    *(uint8_t*)0x7fff001ff535 = 0x0;
    *(uint8_t*)0x7fff001ff534 = 0x0;
    *(uint8_t*)0x7fff001ff533 = 0x0;
    *(uint8_t*)0x7fff001ff532 = 0x0;
    *(uint8_t*)0x7fff001ff531 = 0x0;
    *(uint128_t*)0x7fff001ff530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff54f = 0x0;
    *(uint8_t*)0x7fff001ff54e = 0x0;
    *(uint8_t*)0x7fff001ff54d = 0x0;
    *(uint8_t*)0x7fff001ff54c = 0x0;
    *(uint8_t*)0x7fff001ff54b = 0x0;
    *(uint8_t*)0x7fff001ff54a = 0x0;
    *(uint8_t*)0x7fff001ff549 = 0x0;
    *(uint8_t*)0x7fff001ff548 = 0x0;
    *(uint8_t*)0x7fff001ff547 = 0x0;
    *(uint8_t*)0x7fff001ff546 = 0x0;
    *(uint8_t*)0x7fff001ff545 = 0x0;
    *(uint8_t*)0x7fff001ff544 = 0x0;
    *(uint8_t*)0x7fff001ff543 = 0x0;
    *(uint8_t*)0x7fff001ff542 = 0x0;
    *(uint8_t*)0x7fff001ff541 = 0x0;
    *(uint128_t*)0x7fff001ff540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff55f = 0x0;
    *(uint8_t*)0x7fff001ff55e = 0x0;
    *(uint8_t*)0x7fff001ff55d = 0x0;
    *(uint8_t*)0x7fff001ff55c = 0x0;
    *(uint8_t*)0x7fff001ff55b = 0x0;
    *(uint8_t*)0x7fff001ff55a = 0x0;
    *(uint8_t*)0x7fff001ff559 = 0x0;
    *(uint8_t*)0x7fff001ff558 = 0x0;
    *(uint8_t*)0x7fff001ff557 = 0x0;
    *(uint8_t*)0x7fff001ff556 = 0x0;
    *(uint8_t*)0x7fff001ff555 = 0x0;
    *(uint8_t*)0x7fff001ff554 = 0x0;
    *(uint8_t*)0x7fff001ff553 = 0x0;
    *(uint8_t*)0x7fff001ff552 = 0x0;
    *(uint8_t*)0x7fff001ff551 = 0x0;
    *(uint128_t*)0x7fff001ff550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff56f = 0x0;
    *(uint8_t*)0x7fff001ff56e = 0x0;
    *(uint8_t*)0x7fff001ff56d = 0x0;
    *(uint8_t*)0x7fff001ff56c = 0x0;
    *(uint8_t*)0x7fff001ff56b = 0x0;
    *(uint8_t*)0x7fff001ff56a = 0x0;
    *(uint8_t*)0x7fff001ff569 = 0x0;
    *(uint8_t*)0x7fff001ff568 = 0x0;
    *(uint8_t*)0x7fff001ff567 = 0x0;
    *(uint8_t*)0x7fff001ff566 = 0x0;
    *(uint8_t*)0x7fff001ff565 = 0x0;
    *(uint8_t*)0x7fff001ff564 = 0x0;
    *(uint8_t*)0x7fff001ff563 = 0x0;
    *(uint8_t*)0x7fff001ff562 = 0x0;
    *(uint8_t*)0x7fff001ff561 = 0x0;
    *(uint128_t*)0x7fff001ff560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t265;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff57f = 0x0;
    *(uint8_t*)0x7fff001ff57e = 0x0;
    *(uint8_t*)0x7fff001ff57d = 0x0;
    *(uint8_t*)0x7fff001ff57c = 0x0;
    *(uint8_t*)0x7fff001ff57b = 0x0;
    *(uint8_t*)0x7fff001ff57a = 0x0;
    *(uint8_t*)0x7fff001ff579 = 0x0;
    *(uint8_t*)0x7fff001ff578 = 0x0;
    *(uint8_t*)0x7fff001ff577 = 0x0;
    *(uint8_t*)0x7fff001ff576 = 0x0;
    *(uint8_t*)0x7fff001ff575 = 0x0;
    *(uint8_t*)0x7fff001ff574 = 0x0;
    *(uint8_t*)0x7fff001ff573 = 0x0;
    *(uint8_t*)0x7fff001ff572 = 0x0;
    *(uint8_t*)0x7fff001ff571 = 0x0;
    *(uint128_t*)0x7fff001ff570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff58f = 0x0;
    *(uint8_t*)0x7fff001ff58e = 0x0;
    *(uint8_t*)0x7fff001ff58d = 0x0;
    *(uint8_t*)0x7fff001ff58c = 0x0;
    *(uint8_t*)0x7fff001ff58b = 0x0;
    *(uint8_t*)0x7fff001ff58a = 0x0;
    *(uint8_t*)0x7fff001ff589 = 0x0;
    *(uint8_t*)0x7fff001ff588 = 0x0;
    *(uint8_t*)0x7fff001ff587 = 0x0;
    *(uint8_t*)0x7fff001ff586 = 0x0;
    *(uint8_t*)0x7fff001ff585 = 0x0;
    *(uint8_t*)0x7fff001ff584 = 0x0;
    *(uint8_t*)0x7fff001ff583 = 0x0;
    *(uint8_t*)0x7fff001ff582 = 0x0;
    *(uint8_t*)0x7fff001ff581 = 0x0;
    *(uint128_t*)0x7fff001ff580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff59f = 0x0;
    *(uint8_t*)0x7fff001ff59e = 0x0;
    *(uint8_t*)0x7fff001ff59d = 0x0;
    *(uint8_t*)0x7fff001ff59c = 0x0;
    *(uint8_t*)0x7fff001ff59b = 0x0;
    *(uint8_t*)0x7fff001ff59a = 0x0;
    *(uint8_t*)0x7fff001ff599 = 0x0;
    *(uint8_t*)0x7fff001ff598 = 0x0;
    *(uint8_t*)0x7fff001ff597 = 0x0;
    *(uint8_t*)0x7fff001ff596 = 0x0;
    *(uint8_t*)0x7fff001ff595 = 0x0;
    *(uint8_t*)0x7fff001ff594 = 0x0;
    *(uint8_t*)0x7fff001ff593 = 0x0;
    *(uint8_t*)0x7fff001ff592 = 0x0;
    *(uint8_t*)0x7fff001ff591 = 0x0;
    *(uint128_t*)0x7fff001ff590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff5af = 0x0;
    *(uint8_t*)0x7fff001ff5ae = 0x0;
    *(uint8_t*)0x7fff001ff5ad = 0x0;
    *(uint8_t*)0x7fff001ff5ac = 0x0;
    *(uint8_t*)0x7fff001ff5ab = 0x0;
    *(uint8_t*)0x7fff001ff5aa = 0x0;
    *(uint8_t*)0x7fff001ff5a9 = 0x0;
    *(uint8_t*)0x7fff001ff5a8 = 0x0;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint128_t*)0x7fff001ff5a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff5bf = 0x0;
    *(uint8_t*)0x7fff001ff5be = 0x0;
    *(uint8_t*)0x7fff001ff5bd = 0x0;
    *(uint8_t*)0x7fff001ff5bc = 0x0;
    *(uint8_t*)0x7fff001ff5bb = 0x0;
    *(uint8_t*)0x7fff001ff5ba = 0x0;
    *(uint8_t*)0x7fff001ff5b9 = 0x0;
    *(uint8_t*)0x7fff001ff5b8 = 0x0;
    *(uint8_t*)0x7fff001ff5b7 = 0x0;
    *(uint8_t*)0x7fff001ff5b6 = 0x0;
    *(uint8_t*)0x7fff001ff5b5 = 0x0;
    *(uint8_t*)0x7fff001ff5b4 = 0x0;
    *(uint8_t*)0x7fff001ff5b3 = 0x0;
    *(uint8_t*)0x7fff001ff5b2 = 0x0;
    *(uint8_t*)0x7fff001ff5b1 = 0x0;
    *(uint128_t*)0x7fff001ff5b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff5cf = 0x0;
    *(uint8_t*)0x7fff001ff5ce = 0x0;
    *(uint8_t*)0x7fff001ff5cd = 0x0;
    *(uint8_t*)0x7fff001ff5cc = 0x0;
    *(uint8_t*)0x7fff001ff5cb = 0x0;
    *(uint8_t*)0x7fff001ff5ca = 0x0;
    *(uint8_t*)0x7fff001ff5c9 = 0x0;
    *(uint8_t*)0x7fff001ff5c8 = 0x0;
    *(uint8_t*)0x7fff001ff5c7 = 0x0;
    *(uint8_t*)0x7fff001ff5c6 = 0x0;
    *(uint8_t*)0x7fff001ff5c5 = 0x0;
    *(uint8_t*)0x7fff001ff5c4 = 0x0;
    *(uint8_t*)0x7fff001ff5c3 = 0x0;
    *(uint8_t*)0x7fff001ff5c2 = 0x0;
    *(uint8_t*)0x7fff001ff5c1 = 0x0;
    *(uint128_t*)0x7fff001ff5c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff5df = 0x0;
    *(uint8_t*)0x7fff001ff5de = 0x0;
    *(uint8_t*)0x7fff001ff5dd = 0x0;
    *(uint8_t*)0x7fff001ff5dc = 0x0;
    *(uint8_t*)0x7fff001ff5db = 0x0;
    *(uint8_t*)0x7fff001ff5da = 0x0;
    *(uint8_t*)0x7fff001ff5d9 = 0x0;
    *(uint8_t*)0x7fff001ff5d8 = 0x0;
    *(uint8_t*)0x7fff001ff5d7 = 0x0;
    *(uint8_t*)0x7fff001ff5d6 = 0x0;
    *(uint8_t*)0x7fff001ff5d5 = 0x0;
    *(uint8_t*)0x7fff001ff5d4 = 0x0;
    *(uint8_t*)0x7fff001ff5d3 = 0x0;
    *(uint8_t*)0x7fff001ff5d2 = 0x0;
    *(uint8_t*)0x7fff001ff5d1 = 0x0;
    *(uint128_t*)0x7fff001ff5d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint8_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint128_t*)0x7fff001ff5e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t266;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff5ff = 0x0;
    *(uint8_t*)0x7fff001ff5fe = 0x0;
    *(uint8_t*)0x7fff001ff5fd = 0x0;
    *(uint8_t*)0x7fff001ff5fc = 0x0;
    *(uint8_t*)0x7fff001ff5fb = 0x0;
    *(uint8_t*)0x7fff001ff5fa = 0x0;
    *(uint8_t*)0x7fff001ff5f9 = 0x0;
    *(uint8_t*)0x7fff001ff5f8 = 0x0;
    *(uint8_t*)0x7fff001ff5f7 = 0x0;
    *(uint8_t*)0x7fff001ff5f6 = 0x0;
    *(uint8_t*)0x7fff001ff5f5 = 0x0;
    *(uint8_t*)0x7fff001ff5f4 = 0x0;
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint128_t*)0x7fff001ff5f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff60f = 0x0;
    *(uint8_t*)0x7fff001ff60e = 0x0;
    *(uint8_t*)0x7fff001ff60d = 0x0;
    *(uint8_t*)0x7fff001ff60c = 0x0;
    *(uint8_t*)0x7fff001ff60b = 0x0;
    *(uint8_t*)0x7fff001ff60a = 0x0;
    *(uint8_t*)0x7fff001ff609 = 0x0;
    *(uint8_t*)0x7fff001ff608 = 0x0;
    *(uint8_t*)0x7fff001ff607 = 0x0;
    *(uint8_t*)0x7fff001ff606 = 0x0;
    *(uint8_t*)0x7fff001ff605 = 0x0;
    *(uint8_t*)0x7fff001ff604 = 0x0;
    *(uint8_t*)0x7fff001ff603 = 0x0;
    *(uint8_t*)0x7fff001ff602 = 0x0;
    *(uint8_t*)0x7fff001ff601 = 0x0;
    *(uint128_t*)0x7fff001ff600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff61f = 0x0;
    *(uint8_t*)0x7fff001ff61e = 0x0;
    *(uint8_t*)0x7fff001ff61d = 0x0;
    *(uint8_t*)0x7fff001ff61c = 0x0;
    *(uint8_t*)0x7fff001ff61b = 0x0;
    *(uint8_t*)0x7fff001ff61a = 0x0;
    *(uint8_t*)0x7fff001ff619 = 0x0;
    *(uint8_t*)0x7fff001ff618 = 0x0;
    *(uint8_t*)0x7fff001ff617 = 0x0;
    *(uint8_t*)0x7fff001ff616 = 0x0;
    *(uint8_t*)0x7fff001ff615 = 0x0;
    *(uint8_t*)0x7fff001ff614 = 0x0;
    *(uint8_t*)0x7fff001ff613 = 0x0;
    *(uint8_t*)0x7fff001ff612 = 0x0;
    *(uint8_t*)0x7fff001ff611 = 0x0;
    *(uint128_t*)0x7fff001ff610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff62f = 0x0;
    *(uint8_t*)0x7fff001ff62e = 0x0;
    *(uint8_t*)0x7fff001ff62d = 0x0;
    *(uint8_t*)0x7fff001ff62c = 0x0;
    *(uint8_t*)0x7fff001ff62b = 0x0;
    *(uint8_t*)0x7fff001ff62a = 0x0;
    *(uint8_t*)0x7fff001ff629 = 0x0;
    *(uint8_t*)0x7fff001ff628 = 0x0;
    *(uint8_t*)0x7fff001ff627 = 0x0;
    *(uint8_t*)0x7fff001ff626 = 0x0;
    *(uint8_t*)0x7fff001ff625 = 0x0;
    *(uint8_t*)0x7fff001ff624 = 0x0;
    *(uint8_t*)0x7fff001ff623 = 0x0;
    *(uint8_t*)0x7fff001ff622 = 0x0;
    *(uint8_t*)0x7fff001ff621 = 0x0;
    *(uint128_t*)0x7fff001ff620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff63f = 0x0;
    *(uint8_t*)0x7fff001ff63e = 0x0;
    *(uint8_t*)0x7fff001ff63d = 0x0;
    *(uint8_t*)0x7fff001ff63c = 0x0;
    *(uint8_t*)0x7fff001ff63b = 0x0;
    *(uint8_t*)0x7fff001ff63a = 0x0;
    *(uint8_t*)0x7fff001ff639 = 0x0;
    *(uint8_t*)0x7fff001ff638 = 0x0;
    *(uint8_t*)0x7fff001ff637 = 0x0;
    *(uint8_t*)0x7fff001ff636 = 0x0;
    *(uint8_t*)0x7fff001ff635 = 0x0;
    *(uint8_t*)0x7fff001ff634 = 0x0;
    *(uint8_t*)0x7fff001ff633 = 0x0;
    *(uint8_t*)0x7fff001ff632 = 0x0;
    *(uint8_t*)0x7fff001ff631 = 0x0;
    *(uint128_t*)0x7fff001ff630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff64f = 0x0;
    *(uint8_t*)0x7fff001ff64e = 0x0;
    *(uint8_t*)0x7fff001ff64d = 0x0;
    *(uint8_t*)0x7fff001ff64c = 0x0;
    *(uint8_t*)0x7fff001ff64b = 0x0;
    *(uint8_t*)0x7fff001ff64a = 0x0;
    *(uint8_t*)0x7fff001ff649 = 0x0;
    *(uint8_t*)0x7fff001ff648 = 0x0;
    *(uint8_t*)0x7fff001ff647 = 0x0;
    *(uint8_t*)0x7fff001ff646 = 0x0;
    *(uint8_t*)0x7fff001ff645 = 0x0;
    *(uint8_t*)0x7fff001ff644 = 0x0;
    *(uint8_t*)0x7fff001ff643 = 0x0;
    *(uint8_t*)0x7fff001ff642 = 0x0;
    *(uint8_t*)0x7fff001ff641 = 0x0;
    *(uint128_t*)0x7fff001ff640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff65f = 0x0;
    *(uint8_t*)0x7fff001ff65e = 0x0;
    *(uint8_t*)0x7fff001ff65d = 0x0;
    *(uint8_t*)0x7fff001ff65c = 0x0;
    *(uint8_t*)0x7fff001ff65b = 0x0;
    *(uint8_t*)0x7fff001ff65a = 0x0;
    *(uint8_t*)0x7fff001ff659 = 0x0;
    *(uint8_t*)0x7fff001ff658 = 0x0;
    *(uint8_t*)0x7fff001ff657 = 0x0;
    *(uint8_t*)0x7fff001ff656 = 0x0;
    *(uint8_t*)0x7fff001ff655 = 0x0;
    *(uint8_t*)0x7fff001ff654 = 0x0;
    *(uint8_t*)0x7fff001ff653 = 0x0;
    *(uint8_t*)0x7fff001ff652 = 0x0;
    *(uint8_t*)0x7fff001ff651 = 0x0;
    *(uint128_t*)0x7fff001ff650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff66f = 0x0;
    *(uint8_t*)0x7fff001ff66e = 0x0;
    *(uint8_t*)0x7fff001ff66d = 0x0;
    *(uint8_t*)0x7fff001ff66c = 0x0;
    *(uint8_t*)0x7fff001ff66b = 0x0;
    *(uint8_t*)0x7fff001ff66a = 0x0;
    *(uint8_t*)0x7fff001ff669 = 0x0;
    *(uint8_t*)0x7fff001ff668 = 0x0;
    *(uint8_t*)0x7fff001ff667 = 0x0;
    *(uint8_t*)0x7fff001ff666 = 0x0;
    *(uint8_t*)0x7fff001ff665 = 0x0;
    *(uint8_t*)0x7fff001ff664 = 0x0;
    *(uint8_t*)0x7fff001ff663 = 0x0;
    *(uint8_t*)0x7fff001ff662 = 0x0;
    *(uint8_t*)0x7fff001ff661 = 0x0;
    *(uint128_t*)0x7fff001ff660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t267;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff67f = 0x0;
    *(uint8_t*)0x7fff001ff67e = 0x0;
    *(uint8_t*)0x7fff001ff67d = 0x0;
    *(uint8_t*)0x7fff001ff67c = 0x0;
    *(uint8_t*)0x7fff001ff67b = 0x0;
    *(uint8_t*)0x7fff001ff67a = 0x0;
    *(uint8_t*)0x7fff001ff679 = 0x0;
    *(uint8_t*)0x7fff001ff678 = 0x0;
    *(uint8_t*)0x7fff001ff677 = 0x0;
    *(uint8_t*)0x7fff001ff676 = 0x0;
    *(uint8_t*)0x7fff001ff675 = 0x0;
    *(uint8_t*)0x7fff001ff674 = 0x0;
    *(uint8_t*)0x7fff001ff673 = 0x0;
    *(uint8_t*)0x7fff001ff672 = 0x0;
    *(uint8_t*)0x7fff001ff671 = 0x0;
    *(uint128_t*)0x7fff001ff670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff68f = 0x0;
    *(uint8_t*)0x7fff001ff68e = 0x0;
    *(uint8_t*)0x7fff001ff68d = 0x0;
    *(uint8_t*)0x7fff001ff68c = 0x0;
    *(uint8_t*)0x7fff001ff68b = 0x0;
    *(uint8_t*)0x7fff001ff68a = 0x0;
    *(uint8_t*)0x7fff001ff689 = 0x0;
    *(uint8_t*)0x7fff001ff688 = 0x0;
    *(uint8_t*)0x7fff001ff687 = 0x0;
    *(uint8_t*)0x7fff001ff686 = 0x0;
    *(uint8_t*)0x7fff001ff685 = 0x0;
    *(uint8_t*)0x7fff001ff684 = 0x0;
    *(uint8_t*)0x7fff001ff683 = 0x0;
    *(uint8_t*)0x7fff001ff682 = 0x0;
    *(uint8_t*)0x7fff001ff681 = 0x0;
    *(uint128_t*)0x7fff001ff680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff69f = 0x0;
    *(uint8_t*)0x7fff001ff69e = 0x0;
    *(uint8_t*)0x7fff001ff69d = 0x0;
    *(uint8_t*)0x7fff001ff69c = 0x0;
    *(uint8_t*)0x7fff001ff69b = 0x0;
    *(uint8_t*)0x7fff001ff69a = 0x0;
    *(uint8_t*)0x7fff001ff699 = 0x0;
    *(uint8_t*)0x7fff001ff698 = 0x0;
    *(uint8_t*)0x7fff001ff697 = 0x0;
    *(uint8_t*)0x7fff001ff696 = 0x0;
    *(uint8_t*)0x7fff001ff695 = 0x0;
    *(uint8_t*)0x7fff001ff694 = 0x0;
    *(uint8_t*)0x7fff001ff693 = 0x0;
    *(uint8_t*)0x7fff001ff692 = 0x0;
    *(uint8_t*)0x7fff001ff691 = 0x0;
    *(uint128_t*)0x7fff001ff690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff6af = 0x0;
    *(uint8_t*)0x7fff001ff6ae = 0x0;
    *(uint8_t*)0x7fff001ff6ad = 0x0;
    *(uint8_t*)0x7fff001ff6ac = 0x0;
    *(uint8_t*)0x7fff001ff6ab = 0x0;
    *(uint8_t*)0x7fff001ff6aa = 0x0;
    *(uint8_t*)0x7fff001ff6a9 = 0x0;
    *(uint8_t*)0x7fff001ff6a8 = 0x0;
    *(uint8_t*)0x7fff001ff6a7 = 0x0;
    *(uint8_t*)0x7fff001ff6a6 = 0x0;
    *(uint8_t*)0x7fff001ff6a5 = 0x0;
    *(uint8_t*)0x7fff001ff6a4 = 0x0;
    *(uint8_t*)0x7fff001ff6a3 = 0x0;
    *(uint8_t*)0x7fff001ff6a2 = 0x0;
    *(uint8_t*)0x7fff001ff6a1 = 0x0;
    *(uint128_t*)0x7fff001ff6a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff6bf = 0x0;
    *(uint8_t*)0x7fff001ff6be = 0x0;
    *(uint8_t*)0x7fff001ff6bd = 0x0;
    *(uint8_t*)0x7fff001ff6bc = 0x0;
    *(uint8_t*)0x7fff001ff6bb = 0x0;
    *(uint8_t*)0x7fff001ff6ba = 0x0;
    *(uint8_t*)0x7fff001ff6b9 = 0x0;
    *(uint8_t*)0x7fff001ff6b8 = 0x0;
    *(uint8_t*)0x7fff001ff6b7 = 0x0;
    *(uint8_t*)0x7fff001ff6b6 = 0x0;
    *(uint8_t*)0x7fff001ff6b5 = 0x0;
    *(uint8_t*)0x7fff001ff6b4 = 0x0;
    *(uint8_t*)0x7fff001ff6b3 = 0x0;
    *(uint8_t*)0x7fff001ff6b2 = 0x0;
    *(uint8_t*)0x7fff001ff6b1 = 0x0;
    *(uint128_t*)0x7fff001ff6b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff6cf = 0x0;
    *(uint8_t*)0x7fff001ff6ce = 0x0;
    *(uint8_t*)0x7fff001ff6cd = 0x0;
    *(uint8_t*)0x7fff001ff6cc = 0x0;
    *(uint8_t*)0x7fff001ff6cb = 0x0;
    *(uint8_t*)0x7fff001ff6ca = 0x0;
    *(uint8_t*)0x7fff001ff6c9 = 0x0;
    *(uint8_t*)0x7fff001ff6c8 = 0x0;
    *(uint8_t*)0x7fff001ff6c7 = 0x0;
    *(uint8_t*)0x7fff001ff6c6 = 0x0;
    *(uint8_t*)0x7fff001ff6c5 = 0x0;
    *(uint8_t*)0x7fff001ff6c4 = 0x0;
    *(uint8_t*)0x7fff001ff6c3 = 0x0;
    *(uint8_t*)0x7fff001ff6c2 = 0x0;
    *(uint8_t*)0x7fff001ff6c1 = 0x0;
    *(uint128_t*)0x7fff001ff6c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff6df = 0x0;
    *(uint8_t*)0x7fff001ff6de = 0x0;
    *(uint8_t*)0x7fff001ff6dd = 0x0;
    *(uint8_t*)0x7fff001ff6dc = 0x0;
    *(uint8_t*)0x7fff001ff6db = 0x0;
    *(uint8_t*)0x7fff001ff6da = 0x0;
    *(uint8_t*)0x7fff001ff6d9 = 0x0;
    *(uint8_t*)0x7fff001ff6d8 = 0x0;
    *(uint8_t*)0x7fff001ff6d7 = 0x0;
    *(uint8_t*)0x7fff001ff6d6 = 0x0;
    *(uint8_t*)0x7fff001ff6d5 = 0x0;
    *(uint8_t*)0x7fff001ff6d4 = 0x0;
    *(uint8_t*)0x7fff001ff6d3 = 0x0;
    *(uint8_t*)0x7fff001ff6d2 = 0x0;
    *(uint8_t*)0x7fff001ff6d1 = 0x0;
    *(uint128_t*)0x7fff001ff6d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff6ef = 0x0;
    *(uint8_t*)0x7fff001ff6ee = 0x0;
    *(uint8_t*)0x7fff001ff6ed = 0x0;
    *(uint8_t*)0x7fff001ff6ec = 0x0;
    *(uint8_t*)0x7fff001ff6eb = 0x0;
    *(uint8_t*)0x7fff001ff6ea = 0x0;
    *(uint8_t*)0x7fff001ff6e9 = 0x0;
    *(uint8_t*)0x7fff001ff6e8 = 0x0;
    *(uint8_t*)0x7fff001ff6e7 = 0x0;
    *(uint8_t*)0x7fff001ff6e6 = 0x0;
    *(uint8_t*)0x7fff001ff6e5 = 0x0;
    *(uint8_t*)0x7fff001ff6e4 = 0x0;
    *(uint8_t*)0x7fff001ff6e3 = 0x0;
    *(uint8_t*)0x7fff001ff6e2 = 0x0;
    *(uint8_t*)0x7fff001ff6e1 = 0x0;
    *(uint128_t*)0x7fff001ff6e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t268;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff6ff = 0x0;
    *(uint8_t*)0x7fff001ff6fe = 0x0;
    *(uint8_t*)0x7fff001ff6fd = 0x0;
    *(uint8_t*)0x7fff001ff6fc = 0x0;
    *(uint8_t*)0x7fff001ff6fb = 0x0;
    *(uint8_t*)0x7fff001ff6fa = 0x0;
    *(uint8_t*)0x7fff001ff6f9 = 0x0;
    *(uint8_t*)0x7fff001ff6f8 = 0x0;
    *(uint8_t*)0x7fff001ff6f7 = 0x0;
    *(uint8_t*)0x7fff001ff6f6 = 0x0;
    *(uint8_t*)0x7fff001ff6f5 = 0x0;
    *(uint8_t*)0x7fff001ff6f4 = 0x0;
    *(uint8_t*)0x7fff001ff6f3 = 0x0;
    *(uint8_t*)0x7fff001ff6f2 = 0x0;
    *(uint8_t*)0x7fff001ff6f1 = 0x0;
    *(uint128_t*)0x7fff001ff6f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff70f = 0x0;
    *(uint8_t*)0x7fff001ff70e = 0x0;
    *(uint8_t*)0x7fff001ff70d = 0x0;
    *(uint8_t*)0x7fff001ff70c = 0x0;
    *(uint8_t*)0x7fff001ff70b = 0x0;
    *(uint8_t*)0x7fff001ff70a = 0x0;
    *(uint8_t*)0x7fff001ff709 = 0x0;
    *(uint8_t*)0x7fff001ff708 = 0x0;
    *(uint8_t*)0x7fff001ff707 = 0x0;
    *(uint8_t*)0x7fff001ff706 = 0x0;
    *(uint8_t*)0x7fff001ff705 = 0x0;
    *(uint8_t*)0x7fff001ff704 = 0x0;
    *(uint8_t*)0x7fff001ff703 = 0x0;
    *(uint8_t*)0x7fff001ff702 = 0x0;
    *(uint8_t*)0x7fff001ff701 = 0x0;
    *(uint128_t*)0x7fff001ff700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff71f = 0x0;
    *(uint8_t*)0x7fff001ff71e = 0x0;
    *(uint8_t*)0x7fff001ff71d = 0x0;
    *(uint8_t*)0x7fff001ff71c = 0x0;
    *(uint8_t*)0x7fff001ff71b = 0x0;
    *(uint8_t*)0x7fff001ff71a = 0x0;
    *(uint8_t*)0x7fff001ff719 = 0x0;
    *(uint8_t*)0x7fff001ff718 = 0x0;
    *(uint8_t*)0x7fff001ff717 = 0x0;
    *(uint8_t*)0x7fff001ff716 = 0x0;
    *(uint8_t*)0x7fff001ff715 = 0x0;
    *(uint8_t*)0x7fff001ff714 = 0x0;
    *(uint8_t*)0x7fff001ff713 = 0x0;
    *(uint8_t*)0x7fff001ff712 = 0x0;
    *(uint8_t*)0x7fff001ff711 = 0x0;
    *(uint128_t*)0x7fff001ff710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff72f = 0x0;
    *(uint8_t*)0x7fff001ff72e = 0x0;
    *(uint8_t*)0x7fff001ff72d = 0x0;
    *(uint8_t*)0x7fff001ff72c = 0x0;
    *(uint8_t*)0x7fff001ff72b = 0x0;
    *(uint8_t*)0x7fff001ff72a = 0x0;
    *(uint8_t*)0x7fff001ff729 = 0x0;
    *(uint8_t*)0x7fff001ff728 = 0x0;
    *(uint8_t*)0x7fff001ff727 = 0x0;
    *(uint8_t*)0x7fff001ff726 = 0x0;
    *(uint8_t*)0x7fff001ff725 = 0x0;
    *(uint8_t*)0x7fff001ff724 = 0x0;
    *(uint8_t*)0x7fff001ff723 = 0x0;
    *(uint8_t*)0x7fff001ff722 = 0x0;
    *(uint8_t*)0x7fff001ff721 = 0x0;
    *(uint128_t*)0x7fff001ff720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff73f = 0x0;
    *(uint8_t*)0x7fff001ff73e = 0x0;
    *(uint8_t*)0x7fff001ff73d = 0x0;
    *(uint8_t*)0x7fff001ff73c = 0x0;
    *(uint8_t*)0x7fff001ff73b = 0x0;
    *(uint8_t*)0x7fff001ff73a = 0x0;
    *(uint8_t*)0x7fff001ff739 = 0x0;
    *(uint8_t*)0x7fff001ff738 = 0x0;
    *(uint8_t*)0x7fff001ff737 = 0x0;
    *(uint8_t*)0x7fff001ff736 = 0x0;
    *(uint8_t*)0x7fff001ff735 = 0x0;
    *(uint8_t*)0x7fff001ff734 = 0x0;
    *(uint8_t*)0x7fff001ff733 = 0x0;
    *(uint8_t*)0x7fff001ff732 = 0x0;
    *(uint8_t*)0x7fff001ff731 = 0x0;
    *(uint128_t*)0x7fff001ff730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff74f = 0x0;
    *(uint8_t*)0x7fff001ff74e = 0x0;
    *(uint8_t*)0x7fff001ff74d = 0x0;
    *(uint8_t*)0x7fff001ff74c = 0x0;
    *(uint8_t*)0x7fff001ff74b = 0x0;
    *(uint8_t*)0x7fff001ff74a = 0x0;
    *(uint8_t*)0x7fff001ff749 = 0x0;
    *(uint8_t*)0x7fff001ff748 = 0x0;
    *(uint8_t*)0x7fff001ff747 = 0x0;
    *(uint8_t*)0x7fff001ff746 = 0x0;
    *(uint8_t*)0x7fff001ff745 = 0x0;
    *(uint8_t*)0x7fff001ff744 = 0x0;
    *(uint8_t*)0x7fff001ff743 = 0x0;
    *(uint8_t*)0x7fff001ff742 = 0x0;
    *(uint8_t*)0x7fff001ff741 = 0x0;
    *(uint128_t*)0x7fff001ff740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff75f = 0x0;
    *(uint8_t*)0x7fff001ff75e = 0x0;
    *(uint8_t*)0x7fff001ff75d = 0x0;
    *(uint8_t*)0x7fff001ff75c = 0x0;
    *(uint8_t*)0x7fff001ff75b = 0x0;
    *(uint8_t*)0x7fff001ff75a = 0x0;
    *(uint8_t*)0x7fff001ff759 = 0x0;
    *(uint8_t*)0x7fff001ff758 = 0x0;
    *(uint8_t*)0x7fff001ff757 = 0x0;
    *(uint8_t*)0x7fff001ff756 = 0x0;
    *(uint8_t*)0x7fff001ff755 = 0x0;
    *(uint8_t*)0x7fff001ff754 = 0x0;
    *(uint8_t*)0x7fff001ff753 = 0x0;
    *(uint8_t*)0x7fff001ff752 = 0x0;
    *(uint8_t*)0x7fff001ff751 = 0x0;
    *(uint128_t*)0x7fff001ff750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff76f = 0x0;
    *(uint8_t*)0x7fff001ff76e = 0x0;
    *(uint8_t*)0x7fff001ff76d = 0x0;
    *(uint8_t*)0x7fff001ff76c = 0x0;
    *(uint8_t*)0x7fff001ff76b = 0x0;
    *(uint8_t*)0x7fff001ff76a = 0x0;
    *(uint8_t*)0x7fff001ff769 = 0x0;
    *(uint8_t*)0x7fff001ff768 = 0x0;
    *(uint8_t*)0x7fff001ff767 = 0x0;
    *(uint8_t*)0x7fff001ff766 = 0x0;
    *(uint8_t*)0x7fff001ff765 = 0x0;
    *(uint8_t*)0x7fff001ff764 = 0x0;
    *(uint8_t*)0x7fff001ff763 = 0x0;
    *(uint8_t*)0x7fff001ff762 = 0x0;
    *(uint8_t*)0x7fff001ff761 = 0x0;
    *(uint128_t*)0x7fff001ff760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t269;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff77f = 0x0;
    *(uint8_t*)0x7fff001ff77e = 0x0;
    *(uint8_t*)0x7fff001ff77d = 0x0;
    *(uint8_t*)0x7fff001ff77c = 0x0;
    *(uint8_t*)0x7fff001ff77b = 0x0;
    *(uint8_t*)0x7fff001ff77a = 0x0;
    *(uint8_t*)0x7fff001ff779 = 0x0;
    *(uint8_t*)0x7fff001ff778 = 0x0;
    *(uint8_t*)0x7fff001ff777 = 0x0;
    *(uint8_t*)0x7fff001ff776 = 0x0;
    *(uint8_t*)0x7fff001ff775 = 0x0;
    *(uint8_t*)0x7fff001ff774 = 0x0;
    *(uint8_t*)0x7fff001ff773 = 0x0;
    *(uint8_t*)0x7fff001ff772 = 0x0;
    *(uint8_t*)0x7fff001ff771 = 0x0;
    *(uint128_t*)0x7fff001ff770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff78f = 0x0;
    *(uint8_t*)0x7fff001ff78e = 0x0;
    *(uint8_t*)0x7fff001ff78d = 0x0;
    *(uint8_t*)0x7fff001ff78c = 0x0;
    *(uint8_t*)0x7fff001ff78b = 0x0;
    *(uint8_t*)0x7fff001ff78a = 0x0;
    *(uint8_t*)0x7fff001ff789 = 0x0;
    *(uint8_t*)0x7fff001ff788 = 0x0;
    *(uint8_t*)0x7fff001ff787 = 0x0;
    *(uint8_t*)0x7fff001ff786 = 0x0;
    *(uint8_t*)0x7fff001ff785 = 0x0;
    *(uint8_t*)0x7fff001ff784 = 0x0;
    *(uint8_t*)0x7fff001ff783 = 0x0;
    *(uint8_t*)0x7fff001ff782 = 0x0;
    *(uint8_t*)0x7fff001ff781 = 0x0;
    *(uint128_t*)0x7fff001ff780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff79f = 0x0;
    *(uint8_t*)0x7fff001ff79e = 0x0;
    *(uint8_t*)0x7fff001ff79d = 0x0;
    *(uint8_t*)0x7fff001ff79c = 0x0;
    *(uint8_t*)0x7fff001ff79b = 0x0;
    *(uint8_t*)0x7fff001ff79a = 0x0;
    *(uint8_t*)0x7fff001ff799 = 0x0;
    *(uint8_t*)0x7fff001ff798 = 0x0;
    *(uint8_t*)0x7fff001ff797 = 0x0;
    *(uint8_t*)0x7fff001ff796 = 0x0;
    *(uint8_t*)0x7fff001ff795 = 0x0;
    *(uint8_t*)0x7fff001ff794 = 0x0;
    *(uint8_t*)0x7fff001ff793 = 0x0;
    *(uint8_t*)0x7fff001ff792 = 0x0;
    *(uint8_t*)0x7fff001ff791 = 0x0;
    *(uint128_t*)0x7fff001ff790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff7af = 0x0;
    *(uint8_t*)0x7fff001ff7ae = 0x0;
    *(uint8_t*)0x7fff001ff7ad = 0x0;
    *(uint8_t*)0x7fff001ff7ac = 0x0;
    *(uint8_t*)0x7fff001ff7ab = 0x0;
    *(uint8_t*)0x7fff001ff7aa = 0x0;
    *(uint8_t*)0x7fff001ff7a9 = 0x0;
    *(uint8_t*)0x7fff001ff7a8 = 0x0;
    *(uint8_t*)0x7fff001ff7a7 = 0x0;
    *(uint8_t*)0x7fff001ff7a6 = 0x0;
    *(uint8_t*)0x7fff001ff7a5 = 0x0;
    *(uint8_t*)0x7fff001ff7a4 = 0x0;
    *(uint8_t*)0x7fff001ff7a3 = 0x0;
    *(uint8_t*)0x7fff001ff7a2 = 0x0;
    *(uint8_t*)0x7fff001ff7a1 = 0x0;
    *(uint128_t*)0x7fff001ff7a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff7bf = 0x0;
    *(uint8_t*)0x7fff001ff7be = 0x0;
    *(uint8_t*)0x7fff001ff7bd = 0x0;
    *(uint8_t*)0x7fff001ff7bc = 0x0;
    *(uint8_t*)0x7fff001ff7bb = 0x0;
    *(uint8_t*)0x7fff001ff7ba = 0x0;
    *(uint8_t*)0x7fff001ff7b9 = 0x0;
    *(uint8_t*)0x7fff001ff7b8 = 0x0;
    *(uint8_t*)0x7fff001ff7b7 = 0x0;
    *(uint8_t*)0x7fff001ff7b6 = 0x0;
    *(uint8_t*)0x7fff001ff7b5 = 0x0;
    *(uint8_t*)0x7fff001ff7b4 = 0x0;
    *(uint8_t*)0x7fff001ff7b3 = 0x0;
    *(uint8_t*)0x7fff001ff7b2 = 0x0;
    *(uint8_t*)0x7fff001ff7b1 = 0x0;
    *(uint128_t*)0x7fff001ff7b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff7cf = 0x0;
    *(uint8_t*)0x7fff001ff7ce = 0x0;
    *(uint8_t*)0x7fff001ff7cd = 0x0;
    *(uint8_t*)0x7fff001ff7cc = 0x0;
    *(uint8_t*)0x7fff001ff7cb = 0x0;
    *(uint8_t*)0x7fff001ff7ca = 0x0;
    *(uint8_t*)0x7fff001ff7c9 = 0x0;
    *(uint8_t*)0x7fff001ff7c8 = 0x0;
    *(uint8_t*)0x7fff001ff7c7 = 0x0;
    *(uint8_t*)0x7fff001ff7c6 = 0x0;
    *(uint8_t*)0x7fff001ff7c5 = 0x0;
    *(uint8_t*)0x7fff001ff7c4 = 0x0;
    *(uint8_t*)0x7fff001ff7c3 = 0x0;
    *(uint8_t*)0x7fff001ff7c2 = 0x0;
    *(uint8_t*)0x7fff001ff7c1 = 0x0;
    *(uint128_t*)0x7fff001ff7c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff7df = 0x0;
    *(uint8_t*)0x7fff001ff7de = 0x0;
    *(uint8_t*)0x7fff001ff7dd = 0x0;
    *(uint8_t*)0x7fff001ff7dc = 0x0;
    *(uint8_t*)0x7fff001ff7db = 0x0;
    *(uint8_t*)0x7fff001ff7da = 0x0;
    *(uint8_t*)0x7fff001ff7d9 = 0x0;
    *(uint8_t*)0x7fff001ff7d8 = 0x0;
    *(uint8_t*)0x7fff001ff7d7 = 0x0;
    *(uint8_t*)0x7fff001ff7d6 = 0x0;
    *(uint8_t*)0x7fff001ff7d5 = 0x0;
    *(uint8_t*)0x7fff001ff7d4 = 0x0;
    *(uint8_t*)0x7fff001ff7d3 = 0x0;
    *(uint8_t*)0x7fff001ff7d2 = 0x0;
    *(uint8_t*)0x7fff001ff7d1 = 0x0;
    *(uint128_t*)0x7fff001ff7d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff7ef = 0x0;
    *(uint8_t*)0x7fff001ff7ee = 0x0;
    *(uint8_t*)0x7fff001ff7ed = 0x0;
    *(uint8_t*)0x7fff001ff7ec = 0x0;
    *(uint8_t*)0x7fff001ff7eb = 0x0;
    *(uint8_t*)0x7fff001ff7ea = 0x0;
    *(uint8_t*)0x7fff001ff7e9 = 0x0;
    *(uint8_t*)0x7fff001ff7e8 = 0x0;
    *(uint8_t*)0x7fff001ff7e7 = 0x0;
    *(uint8_t*)0x7fff001ff7e6 = 0x0;
    *(uint8_t*)0x7fff001ff7e5 = 0x0;
    *(uint8_t*)0x7fff001ff7e4 = 0x0;
    *(uint8_t*)0x7fff001ff7e3 = 0x0;
    *(uint8_t*)0x7fff001ff7e2 = 0x0;
    *(uint8_t*)0x7fff001ff7e1 = 0x0;
    *(uint128_t*)0x7fff001ff7e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t270;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff7ff = 0x0;
    *(uint8_t*)0x7fff001ff7fe = 0x0;
    *(uint8_t*)0x7fff001ff7fd = 0x0;
    *(uint8_t*)0x7fff001ff7fc = 0x0;
    *(uint8_t*)0x7fff001ff7fb = 0x0;
    *(uint8_t*)0x7fff001ff7fa = 0x0;
    *(uint8_t*)0x7fff001ff7f9 = 0x0;
    *(uint8_t*)0x7fff001ff7f8 = 0x0;
    *(uint8_t*)0x7fff001ff7f7 = 0x0;
    *(uint8_t*)0x7fff001ff7f6 = 0x0;
    *(uint8_t*)0x7fff001ff7f5 = 0x0;
    *(uint8_t*)0x7fff001ff7f4 = 0x0;
    *(uint8_t*)0x7fff001ff7f3 = 0x0;
    *(uint8_t*)0x7fff001ff7f2 = 0x0;
    *(uint8_t*)0x7fff001ff7f1 = 0x0;
    *(uint128_t*)0x7fff001ff7f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff80f = 0x0;
    *(uint8_t*)0x7fff001ff80e = 0x0;
    *(uint8_t*)0x7fff001ff80d = 0x0;
    *(uint8_t*)0x7fff001ff80c = 0x0;
    *(uint8_t*)0x7fff001ff80b = 0x0;
    *(uint8_t*)0x7fff001ff80a = 0x0;
    *(uint8_t*)0x7fff001ff809 = 0x0;
    *(uint8_t*)0x7fff001ff808 = 0x0;
    *(uint8_t*)0x7fff001ff807 = 0x0;
    *(uint8_t*)0x7fff001ff806 = 0x0;
    *(uint8_t*)0x7fff001ff805 = 0x0;
    *(uint8_t*)0x7fff001ff804 = 0x0;
    *(uint8_t*)0x7fff001ff803 = 0x0;
    *(uint8_t*)0x7fff001ff802 = 0x0;
    *(uint8_t*)0x7fff001ff801 = 0x0;
    *(uint128_t*)0x7fff001ff800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff81f = 0x0;
    *(uint8_t*)0x7fff001ff81e = 0x0;
    *(uint8_t*)0x7fff001ff81d = 0x0;
    *(uint8_t*)0x7fff001ff81c = 0x0;
    *(uint8_t*)0x7fff001ff81b = 0x0;
    *(uint8_t*)0x7fff001ff81a = 0x0;
    *(uint8_t*)0x7fff001ff819 = 0x0;
    *(uint8_t*)0x7fff001ff818 = 0x0;
    *(uint8_t*)0x7fff001ff817 = 0x0;
    *(uint8_t*)0x7fff001ff816 = 0x0;
    *(uint8_t*)0x7fff001ff815 = 0x0;
    *(uint8_t*)0x7fff001ff814 = 0x0;
    *(uint8_t*)0x7fff001ff813 = 0x0;
    *(uint8_t*)0x7fff001ff812 = 0x0;
    *(uint8_t*)0x7fff001ff811 = 0x0;
    *(uint128_t*)0x7fff001ff810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff82f = 0x0;
    *(uint8_t*)0x7fff001ff82e = 0x0;
    *(uint8_t*)0x7fff001ff82d = 0x0;
    *(uint8_t*)0x7fff001ff82c = 0x0;
    *(uint8_t*)0x7fff001ff82b = 0x0;
    *(uint8_t*)0x7fff001ff82a = 0x0;
    *(uint8_t*)0x7fff001ff829 = 0x0;
    *(uint8_t*)0x7fff001ff828 = 0x0;
    *(uint8_t*)0x7fff001ff827 = 0x0;
    *(uint8_t*)0x7fff001ff826 = 0x0;
    *(uint8_t*)0x7fff001ff825 = 0x0;
    *(uint8_t*)0x7fff001ff824 = 0x0;
    *(uint8_t*)0x7fff001ff823 = 0x0;
    *(uint8_t*)0x7fff001ff822 = 0x0;
    *(uint8_t*)0x7fff001ff821 = 0x0;
    *(uint128_t*)0x7fff001ff820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff83f = 0x0;
    *(uint8_t*)0x7fff001ff83e = 0x0;
    *(uint8_t*)0x7fff001ff83d = 0x0;
    *(uint8_t*)0x7fff001ff83c = 0x0;
    *(uint8_t*)0x7fff001ff83b = 0x0;
    *(uint8_t*)0x7fff001ff83a = 0x0;
    *(uint8_t*)0x7fff001ff839 = 0x0;
    *(uint8_t*)0x7fff001ff838 = 0x0;
    *(uint8_t*)0x7fff001ff837 = 0x0;
    *(uint8_t*)0x7fff001ff836 = 0x0;
    *(uint8_t*)0x7fff001ff835 = 0x0;
    *(uint8_t*)0x7fff001ff834 = 0x0;
    *(uint8_t*)0x7fff001ff833 = 0x0;
    *(uint8_t*)0x7fff001ff832 = 0x0;
    *(uint8_t*)0x7fff001ff831 = 0x0;
    *(uint128_t*)0x7fff001ff830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff84f = 0x0;
    *(uint8_t*)0x7fff001ff84e = 0x0;
    *(uint8_t*)0x7fff001ff84d = 0x0;
    *(uint8_t*)0x7fff001ff84c = 0x0;
    *(uint8_t*)0x7fff001ff84b = 0x0;
    *(uint8_t*)0x7fff001ff84a = 0x0;
    *(uint8_t*)0x7fff001ff849 = 0x0;
    *(uint8_t*)0x7fff001ff848 = 0x0;
    *(uint8_t*)0x7fff001ff847 = 0x0;
    *(uint8_t*)0x7fff001ff846 = 0x0;
    *(uint8_t*)0x7fff001ff845 = 0x0;
    *(uint8_t*)0x7fff001ff844 = 0x0;
    *(uint8_t*)0x7fff001ff843 = 0x0;
    *(uint8_t*)0x7fff001ff842 = 0x0;
    *(uint8_t*)0x7fff001ff841 = 0x0;
    *(uint128_t*)0x7fff001ff840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff85f = 0x0;
    *(uint8_t*)0x7fff001ff85e = 0x0;
    *(uint8_t*)0x7fff001ff85d = 0x0;
    *(uint8_t*)0x7fff001ff85c = 0x0;
    *(uint8_t*)0x7fff001ff85b = 0x0;
    *(uint8_t*)0x7fff001ff85a = 0x0;
    *(uint8_t*)0x7fff001ff859 = 0x0;
    *(uint8_t*)0x7fff001ff858 = 0x0;
    *(uint8_t*)0x7fff001ff857 = 0x0;
    *(uint8_t*)0x7fff001ff856 = 0x0;
    *(uint8_t*)0x7fff001ff855 = 0x0;
    *(uint8_t*)0x7fff001ff854 = 0x0;
    *(uint8_t*)0x7fff001ff853 = 0x0;
    *(uint8_t*)0x7fff001ff852 = 0x0;
    *(uint8_t*)0x7fff001ff851 = 0x0;
    *(uint128_t*)0x7fff001ff850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff86f = 0x0;
    *(uint8_t*)0x7fff001ff86e = 0x0;
    *(uint8_t*)0x7fff001ff86d = 0x0;
    *(uint8_t*)0x7fff001ff86c = 0x0;
    *(uint8_t*)0x7fff001ff86b = 0x0;
    *(uint8_t*)0x7fff001ff86a = 0x0;
    *(uint8_t*)0x7fff001ff869 = 0x0;
    *(uint8_t*)0x7fff001ff868 = 0x0;
    *(uint8_t*)0x7fff001ff867 = 0x0;
    *(uint8_t*)0x7fff001ff866 = 0x0;
    *(uint8_t*)0x7fff001ff865 = 0x0;
    *(uint8_t*)0x7fff001ff864 = 0x0;
    *(uint8_t*)0x7fff001ff863 = 0x0;
    *(uint8_t*)0x7fff001ff862 = 0x0;
    *(uint8_t*)0x7fff001ff861 = 0x0;
    *(uint128_t*)0x7fff001ff860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t271;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff87f = 0x0;
    *(uint8_t*)0x7fff001ff87e = 0x0;
    *(uint8_t*)0x7fff001ff87d = 0x0;
    *(uint8_t*)0x7fff001ff87c = 0x0;
    *(uint8_t*)0x7fff001ff87b = 0x0;
    *(uint8_t*)0x7fff001ff87a = 0x0;
    *(uint8_t*)0x7fff001ff879 = 0x0;
    *(uint8_t*)0x7fff001ff878 = 0x0;
    *(uint8_t*)0x7fff001ff877 = 0x0;
    *(uint8_t*)0x7fff001ff876 = 0x0;
    *(uint8_t*)0x7fff001ff875 = 0x0;
    *(uint8_t*)0x7fff001ff874 = 0x0;
    *(uint8_t*)0x7fff001ff873 = 0x0;
    *(uint8_t*)0x7fff001ff872 = 0x0;
    *(uint8_t*)0x7fff001ff871 = 0x0;
    *(uint128_t*)0x7fff001ff870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff88f = 0x0;
    *(uint8_t*)0x7fff001ff88e = 0x0;
    *(uint8_t*)0x7fff001ff88d = 0x0;
    *(uint8_t*)0x7fff001ff88c = 0x0;
    *(uint8_t*)0x7fff001ff88b = 0x0;
    *(uint8_t*)0x7fff001ff88a = 0x0;
    *(uint8_t*)0x7fff001ff889 = 0x0;
    *(uint8_t*)0x7fff001ff888 = 0x0;
    *(uint8_t*)0x7fff001ff887 = 0x0;
    *(uint8_t*)0x7fff001ff886 = 0x0;
    *(uint8_t*)0x7fff001ff885 = 0x0;
    *(uint8_t*)0x7fff001ff884 = 0x0;
    *(uint8_t*)0x7fff001ff883 = 0x0;
    *(uint8_t*)0x7fff001ff882 = 0x0;
    *(uint8_t*)0x7fff001ff881 = 0x0;
    *(uint128_t*)0x7fff001ff880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff89f = 0x0;
    *(uint8_t*)0x7fff001ff89e = 0x0;
    *(uint8_t*)0x7fff001ff89d = 0x0;
    *(uint8_t*)0x7fff001ff89c = 0x0;
    *(uint8_t*)0x7fff001ff89b = 0x0;
    *(uint8_t*)0x7fff001ff89a = 0x0;
    *(uint8_t*)0x7fff001ff899 = 0x0;
    *(uint8_t*)0x7fff001ff898 = 0x0;
    *(uint8_t*)0x7fff001ff897 = 0x0;
    *(uint8_t*)0x7fff001ff896 = 0x0;
    *(uint8_t*)0x7fff001ff895 = 0x0;
    *(uint8_t*)0x7fff001ff894 = 0x0;
    *(uint8_t*)0x7fff001ff893 = 0x0;
    *(uint8_t*)0x7fff001ff892 = 0x0;
    *(uint8_t*)0x7fff001ff891 = 0x0;
    *(uint128_t*)0x7fff001ff890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff8af = 0x0;
    *(uint8_t*)0x7fff001ff8ae = 0x0;
    *(uint8_t*)0x7fff001ff8ad = 0x0;
    *(uint8_t*)0x7fff001ff8ac = 0x0;
    *(uint8_t*)0x7fff001ff8ab = 0x0;
    *(uint8_t*)0x7fff001ff8aa = 0x0;
    *(uint8_t*)0x7fff001ff8a9 = 0x0;
    *(uint8_t*)0x7fff001ff8a8 = 0x0;
    *(uint8_t*)0x7fff001ff8a7 = 0x0;
    *(uint8_t*)0x7fff001ff8a6 = 0x0;
    *(uint8_t*)0x7fff001ff8a5 = 0x0;
    *(uint8_t*)0x7fff001ff8a4 = 0x0;
    *(uint8_t*)0x7fff001ff8a3 = 0x0;
    *(uint8_t*)0x7fff001ff8a2 = 0x0;
    *(uint8_t*)0x7fff001ff8a1 = 0x0;
    *(uint128_t*)0x7fff001ff8a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff8bf = 0x0;
    *(uint8_t*)0x7fff001ff8be = 0x0;
    *(uint8_t*)0x7fff001ff8bd = 0x0;
    *(uint8_t*)0x7fff001ff8bc = 0x0;
    *(uint8_t*)0x7fff001ff8bb = 0x0;
    *(uint8_t*)0x7fff001ff8ba = 0x0;
    *(uint8_t*)0x7fff001ff8b9 = 0x0;
    *(uint8_t*)0x7fff001ff8b8 = 0x0;
    *(uint8_t*)0x7fff001ff8b7 = 0x0;
    *(uint8_t*)0x7fff001ff8b6 = 0x0;
    *(uint8_t*)0x7fff001ff8b5 = 0x0;
    *(uint8_t*)0x7fff001ff8b4 = 0x0;
    *(uint8_t*)0x7fff001ff8b3 = 0x0;
    *(uint8_t*)0x7fff001ff8b2 = 0x0;
    *(uint8_t*)0x7fff001ff8b1 = 0x0;
    *(uint128_t*)0x7fff001ff8b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff8cf = 0x0;
    *(uint8_t*)0x7fff001ff8ce = 0x0;
    *(uint8_t*)0x7fff001ff8cd = 0x0;
    *(uint8_t*)0x7fff001ff8cc = 0x0;
    *(uint8_t*)0x7fff001ff8cb = 0x0;
    *(uint8_t*)0x7fff001ff8ca = 0x0;
    *(uint8_t*)0x7fff001ff8c9 = 0x0;
    *(uint8_t*)0x7fff001ff8c8 = 0x0;
    *(uint8_t*)0x7fff001ff8c7 = 0x0;
    *(uint8_t*)0x7fff001ff8c6 = 0x0;
    *(uint8_t*)0x7fff001ff8c5 = 0x0;
    *(uint8_t*)0x7fff001ff8c4 = 0x0;
    *(uint8_t*)0x7fff001ff8c3 = 0x0;
    *(uint8_t*)0x7fff001ff8c2 = 0x0;
    *(uint8_t*)0x7fff001ff8c1 = 0x0;
    *(uint128_t*)0x7fff001ff8c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff8df = 0x0;
    *(uint8_t*)0x7fff001ff8de = 0x0;
    *(uint8_t*)0x7fff001ff8dd = 0x0;
    *(uint8_t*)0x7fff001ff8dc = 0x0;
    *(uint8_t*)0x7fff001ff8db = 0x0;
    *(uint8_t*)0x7fff001ff8da = 0x0;
    *(uint8_t*)0x7fff001ff8d9 = 0x0;
    *(uint8_t*)0x7fff001ff8d8 = 0x0;
    *(uint8_t*)0x7fff001ff8d7 = 0x0;
    *(uint8_t*)0x7fff001ff8d6 = 0x0;
    *(uint8_t*)0x7fff001ff8d5 = 0x0;
    *(uint8_t*)0x7fff001ff8d4 = 0x0;
    *(uint8_t*)0x7fff001ff8d3 = 0x0;
    *(uint8_t*)0x7fff001ff8d2 = 0x0;
    *(uint8_t*)0x7fff001ff8d1 = 0x0;
    *(uint128_t*)0x7fff001ff8d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff8ef = 0x0;
    *(uint8_t*)0x7fff001ff8ee = 0x0;
    *(uint8_t*)0x7fff001ff8ed = 0x0;
    *(uint8_t*)0x7fff001ff8ec = 0x0;
    *(uint8_t*)0x7fff001ff8eb = 0x0;
    *(uint8_t*)0x7fff001ff8ea = 0x0;
    *(uint8_t*)0x7fff001ff8e9 = 0x0;
    *(uint8_t*)0x7fff001ff8e8 = 0x0;
    *(uint8_t*)0x7fff001ff8e7 = 0x0;
    *(uint8_t*)0x7fff001ff8e6 = 0x0;
    *(uint8_t*)0x7fff001ff8e5 = 0x0;
    *(uint8_t*)0x7fff001ff8e4 = 0x0;
    *(uint8_t*)0x7fff001ff8e3 = 0x0;
    *(uint8_t*)0x7fff001ff8e2 = 0x0;
    *(uint8_t*)0x7fff001ff8e1 = 0x0;
    *(uint128_t*)0x7fff001ff8e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t272;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff8ff = 0x0;
    *(uint8_t*)0x7fff001ff8fe = 0x0;
    *(uint8_t*)0x7fff001ff8fd = 0x0;
    *(uint8_t*)0x7fff001ff8fc = 0x0;
    *(uint8_t*)0x7fff001ff8fb = 0x0;
    *(uint8_t*)0x7fff001ff8fa = 0x0;
    *(uint8_t*)0x7fff001ff8f9 = 0x0;
    *(uint8_t*)0x7fff001ff8f8 = 0x0;
    *(uint8_t*)0x7fff001ff8f7 = 0x0;
    *(uint8_t*)0x7fff001ff8f6 = 0x0;
    *(uint8_t*)0x7fff001ff8f5 = 0x0;
    *(uint8_t*)0x7fff001ff8f4 = 0x0;
    *(uint8_t*)0x7fff001ff8f3 = 0x0;
    *(uint8_t*)0x7fff001ff8f2 = 0x0;
    *(uint8_t*)0x7fff001ff8f1 = 0x0;
    *(uint128_t*)0x7fff001ff8f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff90f = 0x0;
    *(uint8_t*)0x7fff001ff90e = 0x0;
    *(uint8_t*)0x7fff001ff90d = 0x0;
    *(uint8_t*)0x7fff001ff90c = 0x0;
    *(uint8_t*)0x7fff001ff90b = 0x0;
    *(uint8_t*)0x7fff001ff90a = 0x0;
    *(uint8_t*)0x7fff001ff909 = 0x0;
    *(uint8_t*)0x7fff001ff908 = 0x0;
    *(uint8_t*)0x7fff001ff907 = 0x0;
    *(uint8_t*)0x7fff001ff906 = 0x0;
    *(uint8_t*)0x7fff001ff905 = 0x0;
    *(uint8_t*)0x7fff001ff904 = 0x0;
    *(uint8_t*)0x7fff001ff903 = 0x0;
    *(uint8_t*)0x7fff001ff902 = 0x0;
    *(uint8_t*)0x7fff001ff901 = 0x0;
    *(uint128_t*)0x7fff001ff900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff91f = 0x0;
    *(uint8_t*)0x7fff001ff91e = 0x0;
    *(uint8_t*)0x7fff001ff91d = 0x0;
    *(uint8_t*)0x7fff001ff91c = 0x0;
    *(uint8_t*)0x7fff001ff91b = 0x0;
    *(uint8_t*)0x7fff001ff91a = 0x0;
    *(uint8_t*)0x7fff001ff919 = 0x0;
    *(uint8_t*)0x7fff001ff918 = 0x0;
    *(uint8_t*)0x7fff001ff917 = 0x0;
    *(uint8_t*)0x7fff001ff916 = 0x0;
    *(uint8_t*)0x7fff001ff915 = 0x0;
    *(uint8_t*)0x7fff001ff914 = 0x0;
    *(uint8_t*)0x7fff001ff913 = 0x0;
    *(uint8_t*)0x7fff001ff912 = 0x0;
    *(uint8_t*)0x7fff001ff911 = 0x0;
    *(uint128_t*)0x7fff001ff910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff92f = 0x0;
    *(uint8_t*)0x7fff001ff92e = 0x0;
    *(uint8_t*)0x7fff001ff92d = 0x0;
    *(uint8_t*)0x7fff001ff92c = 0x0;
    *(uint8_t*)0x7fff001ff92b = 0x0;
    *(uint8_t*)0x7fff001ff92a = 0x0;
    *(uint8_t*)0x7fff001ff929 = 0x0;
    *(uint8_t*)0x7fff001ff928 = 0x0;
    *(uint8_t*)0x7fff001ff927 = 0x0;
    *(uint8_t*)0x7fff001ff926 = 0x0;
    *(uint8_t*)0x7fff001ff925 = 0x0;
    *(uint8_t*)0x7fff001ff924 = 0x0;
    *(uint8_t*)0x7fff001ff923 = 0x0;
    *(uint8_t*)0x7fff001ff922 = 0x0;
    *(uint8_t*)0x7fff001ff921 = 0x0;
    *(uint128_t*)0x7fff001ff920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff93f = 0x0;
    *(uint8_t*)0x7fff001ff93e = 0x0;
    *(uint8_t*)0x7fff001ff93d = 0x0;
    *(uint8_t*)0x7fff001ff93c = 0x0;
    *(uint8_t*)0x7fff001ff93b = 0x0;
    *(uint8_t*)0x7fff001ff93a = 0x0;
    *(uint8_t*)0x7fff001ff939 = 0x0;
    *(uint8_t*)0x7fff001ff938 = 0x0;
    *(uint8_t*)0x7fff001ff937 = 0x0;
    *(uint8_t*)0x7fff001ff936 = 0x0;
    *(uint8_t*)0x7fff001ff935 = 0x0;
    *(uint8_t*)0x7fff001ff934 = 0x0;
    *(uint8_t*)0x7fff001ff933 = 0x0;
    *(uint8_t*)0x7fff001ff932 = 0x0;
    *(uint8_t*)0x7fff001ff931 = 0x0;
    *(uint128_t*)0x7fff001ff930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff94f = 0x0;
    *(uint8_t*)0x7fff001ff94e = 0x0;
    *(uint8_t*)0x7fff001ff94d = 0x0;
    *(uint8_t*)0x7fff001ff94c = 0x0;
    *(uint8_t*)0x7fff001ff94b = 0x0;
    *(uint8_t*)0x7fff001ff94a = 0x0;
    *(uint8_t*)0x7fff001ff949 = 0x0;
    *(uint8_t*)0x7fff001ff948 = 0x0;
    *(uint8_t*)0x7fff001ff947 = 0x0;
    *(uint8_t*)0x7fff001ff946 = 0x0;
    *(uint8_t*)0x7fff001ff945 = 0x0;
    *(uint8_t*)0x7fff001ff944 = 0x0;
    *(uint8_t*)0x7fff001ff943 = 0x0;
    *(uint8_t*)0x7fff001ff942 = 0x0;
    *(uint8_t*)0x7fff001ff941 = 0x0;
    *(uint128_t*)0x7fff001ff940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff95f = 0x0;
    *(uint8_t*)0x7fff001ff95e = 0x0;
    *(uint8_t*)0x7fff001ff95d = 0x0;
    *(uint8_t*)0x7fff001ff95c = 0x0;
    *(uint8_t*)0x7fff001ff95b = 0x0;
    *(uint8_t*)0x7fff001ff95a = 0x0;
    *(uint8_t*)0x7fff001ff959 = 0x0;
    *(uint8_t*)0x7fff001ff958 = 0x0;
    *(uint8_t*)0x7fff001ff957 = 0x0;
    *(uint8_t*)0x7fff001ff956 = 0x0;
    *(uint8_t*)0x7fff001ff955 = 0x0;
    *(uint8_t*)0x7fff001ff954 = 0x0;
    *(uint8_t*)0x7fff001ff953 = 0x0;
    *(uint8_t*)0x7fff001ff952 = 0x0;
    *(uint8_t*)0x7fff001ff951 = 0x0;
    *(uint128_t*)0x7fff001ff950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff96f = 0x0;
    *(uint8_t*)0x7fff001ff96e = 0x0;
    *(uint8_t*)0x7fff001ff96d = 0x0;
    *(uint8_t*)0x7fff001ff96c = 0x0;
    *(uint8_t*)0x7fff001ff96b = 0x0;
    *(uint8_t*)0x7fff001ff96a = 0x0;
    *(uint8_t*)0x7fff001ff969 = 0x0;
    *(uint8_t*)0x7fff001ff968 = 0x0;
    *(uint8_t*)0x7fff001ff967 = 0x0;
    *(uint8_t*)0x7fff001ff966 = 0x0;
    *(uint8_t*)0x7fff001ff965 = 0x0;
    *(uint8_t*)0x7fff001ff964 = 0x0;
    *(uint8_t*)0x7fff001ff963 = 0x0;
    *(uint8_t*)0x7fff001ff962 = 0x0;
    *(uint8_t*)0x7fff001ff961 = 0x0;
    *(uint128_t*)0x7fff001ff960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t273;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff97f = 0x0;
    *(uint8_t*)0x7fff001ff97e = 0x0;
    *(uint8_t*)0x7fff001ff97d = 0x0;
    *(uint8_t*)0x7fff001ff97c = 0x0;
    *(uint8_t*)0x7fff001ff97b = 0x0;
    *(uint8_t*)0x7fff001ff97a = 0x0;
    *(uint8_t*)0x7fff001ff979 = 0x0;
    *(uint8_t*)0x7fff001ff978 = 0x0;
    *(uint8_t*)0x7fff001ff977 = 0x0;
    *(uint8_t*)0x7fff001ff976 = 0x0;
    *(uint8_t*)0x7fff001ff975 = 0x0;
    *(uint8_t*)0x7fff001ff974 = 0x0;
    *(uint8_t*)0x7fff001ff973 = 0x0;
    *(uint8_t*)0x7fff001ff972 = 0x0;
    *(uint8_t*)0x7fff001ff971 = 0x0;
    *(uint128_t*)0x7fff001ff970 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff98f = 0x0;
    *(uint8_t*)0x7fff001ff98e = 0x0;
    *(uint8_t*)0x7fff001ff98d = 0x0;
    *(uint8_t*)0x7fff001ff98c = 0x0;
    *(uint8_t*)0x7fff001ff98b = 0x0;
    *(uint8_t*)0x7fff001ff98a = 0x0;
    *(uint8_t*)0x7fff001ff989 = 0x0;
    *(uint8_t*)0x7fff001ff988 = 0x0;
    *(uint8_t*)0x7fff001ff987 = 0x0;
    *(uint8_t*)0x7fff001ff986 = 0x0;
    *(uint8_t*)0x7fff001ff985 = 0x0;
    *(uint8_t*)0x7fff001ff984 = 0x0;
    *(uint8_t*)0x7fff001ff983 = 0x0;
    *(uint8_t*)0x7fff001ff982 = 0x0;
    *(uint8_t*)0x7fff001ff981 = 0x0;
    *(uint128_t*)0x7fff001ff980 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff99f = 0x0;
    *(uint8_t*)0x7fff001ff99e = 0x0;
    *(uint8_t*)0x7fff001ff99d = 0x0;
    *(uint8_t*)0x7fff001ff99c = 0x0;
    *(uint8_t*)0x7fff001ff99b = 0x0;
    *(uint8_t*)0x7fff001ff99a = 0x0;
    *(uint8_t*)0x7fff001ff999 = 0x0;
    *(uint8_t*)0x7fff001ff998 = 0x0;
    *(uint8_t*)0x7fff001ff997 = 0x0;
    *(uint8_t*)0x7fff001ff996 = 0x0;
    *(uint8_t*)0x7fff001ff995 = 0x0;
    *(uint8_t*)0x7fff001ff994 = 0x0;
    *(uint8_t*)0x7fff001ff993 = 0x0;
    *(uint8_t*)0x7fff001ff992 = 0x0;
    *(uint8_t*)0x7fff001ff991 = 0x0;
    *(uint128_t*)0x7fff001ff990 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff9af = 0x0;
    *(uint8_t*)0x7fff001ff9ae = 0x0;
    *(uint8_t*)0x7fff001ff9ad = 0x0;
    *(uint8_t*)0x7fff001ff9ac = 0x0;
    *(uint8_t*)0x7fff001ff9ab = 0x0;
    *(uint8_t*)0x7fff001ff9aa = 0x0;
    *(uint8_t*)0x7fff001ff9a9 = 0x0;
    *(uint8_t*)0x7fff001ff9a8 = 0x0;
    *(uint8_t*)0x7fff001ff9a7 = 0x0;
    *(uint8_t*)0x7fff001ff9a6 = 0x0;
    *(uint8_t*)0x7fff001ff9a5 = 0x0;
    *(uint8_t*)0x7fff001ff9a4 = 0x0;
    *(uint8_t*)0x7fff001ff9a3 = 0x0;
    *(uint8_t*)0x7fff001ff9a2 = 0x0;
    *(uint8_t*)0x7fff001ff9a1 = 0x0;
    *(uint128_t*)0x7fff001ff9a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff9bf = 0x0;
    *(uint8_t*)0x7fff001ff9be = 0x0;
    *(uint8_t*)0x7fff001ff9bd = 0x0;
    *(uint8_t*)0x7fff001ff9bc = 0x0;
    *(uint8_t*)0x7fff001ff9bb = 0x0;
    *(uint8_t*)0x7fff001ff9ba = 0x0;
    *(uint8_t*)0x7fff001ff9b9 = 0x0;
    *(uint8_t*)0x7fff001ff9b8 = 0x0;
    *(uint8_t*)0x7fff001ff9b7 = 0x0;
    *(uint8_t*)0x7fff001ff9b6 = 0x0;
    *(uint8_t*)0x7fff001ff9b5 = 0x0;
    *(uint8_t*)0x7fff001ff9b4 = 0x0;
    *(uint8_t*)0x7fff001ff9b3 = 0x0;
    *(uint8_t*)0x7fff001ff9b2 = 0x0;
    *(uint8_t*)0x7fff001ff9b1 = 0x0;
    *(uint128_t*)0x7fff001ff9b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff9cf = 0x0;
    *(uint8_t*)0x7fff001ff9ce = 0x0;
    *(uint8_t*)0x7fff001ff9cd = 0x0;
    *(uint8_t*)0x7fff001ff9cc = 0x0;
    *(uint8_t*)0x7fff001ff9cb = 0x0;
    *(uint8_t*)0x7fff001ff9ca = 0x0;
    *(uint8_t*)0x7fff001ff9c9 = 0x0;
    *(uint8_t*)0x7fff001ff9c8 = 0x0;
    *(uint8_t*)0x7fff001ff9c7 = 0x0;
    *(uint8_t*)0x7fff001ff9c6 = 0x0;
    *(uint8_t*)0x7fff001ff9c5 = 0x0;
    *(uint8_t*)0x7fff001ff9c4 = 0x0;
    *(uint8_t*)0x7fff001ff9c3 = 0x0;
    *(uint8_t*)0x7fff001ff9c2 = 0x0;
    *(uint8_t*)0x7fff001ff9c1 = 0x0;
    *(uint128_t*)0x7fff001ff9c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff9df = 0x0;
    *(uint8_t*)0x7fff001ff9de = 0x0;
    *(uint8_t*)0x7fff001ff9dd = 0x0;
    *(uint8_t*)0x7fff001ff9dc = 0x0;
    *(uint8_t*)0x7fff001ff9db = 0x0;
    *(uint8_t*)0x7fff001ff9da = 0x0;
    *(uint8_t*)0x7fff001ff9d9 = 0x0;
    *(uint8_t*)0x7fff001ff9d8 = 0x0;
    *(uint8_t*)0x7fff001ff9d7 = 0x0;
    *(uint8_t*)0x7fff001ff9d6 = 0x0;
    *(uint8_t*)0x7fff001ff9d5 = 0x0;
    *(uint8_t*)0x7fff001ff9d4 = 0x0;
    *(uint8_t*)0x7fff001ff9d3 = 0x0;
    *(uint8_t*)0x7fff001ff9d2 = 0x0;
    *(uint8_t*)0x7fff001ff9d1 = 0x0;
    *(uint128_t*)0x7fff001ff9d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff9ef = 0x0;
    *(uint8_t*)0x7fff001ff9ee = 0x0;
    *(uint8_t*)0x7fff001ff9ed = 0x0;
    *(uint8_t*)0x7fff001ff9ec = 0x0;
    *(uint8_t*)0x7fff001ff9eb = 0x0;
    *(uint8_t*)0x7fff001ff9ea = 0x0;
    *(uint8_t*)0x7fff001ff9e9 = 0x0;
    *(uint8_t*)0x7fff001ff9e8 = 0x0;
    *(uint8_t*)0x7fff001ff9e7 = 0x0;
    *(uint8_t*)0x7fff001ff9e6 = 0x0;
    *(uint8_t*)0x7fff001ff9e5 = 0x0;
    *(uint8_t*)0x7fff001ff9e4 = 0x0;
    *(uint8_t*)0x7fff001ff9e3 = 0x0;
    *(uint8_t*)0x7fff001ff9e2 = 0x0;
    *(uint8_t*)0x7fff001ff9e1 = 0x0;
    *(uint128_t*)0x7fff001ff9e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t274;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff9ff = 0x0;
    *(uint8_t*)0x7fff001ff9fe = 0x0;
    *(uint8_t*)0x7fff001ff9fd = 0x0;
    *(uint8_t*)0x7fff001ff9fc = 0x0;
    *(uint8_t*)0x7fff001ff9fb = 0x0;
    *(uint8_t*)0x7fff001ff9fa = 0x0;
    *(uint8_t*)0x7fff001ff9f9 = 0x0;
    *(uint8_t*)0x7fff001ff9f8 = 0x0;
    *(uint8_t*)0x7fff001ff9f7 = 0x0;
    *(uint8_t*)0x7fff001ff9f6 = 0x0;
    *(uint8_t*)0x7fff001ff9f5 = 0x0;
    *(uint8_t*)0x7fff001ff9f4 = 0x0;
    *(uint8_t*)0x7fff001ff9f3 = 0x0;
    *(uint8_t*)0x7fff001ff9f2 = 0x0;
    *(uint8_t*)0x7fff001ff9f1 = 0x0;
    *(uint128_t*)0x7fff001ff9f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa0f = 0x0;
    *(uint8_t*)0x7fff001ffa0e = 0x0;
    *(uint8_t*)0x7fff001ffa0d = 0x0;
    *(uint8_t*)0x7fff001ffa0c = 0x0;
    *(uint8_t*)0x7fff001ffa0b = 0x0;
    *(uint8_t*)0x7fff001ffa0a = 0x0;
    *(uint8_t*)0x7fff001ffa09 = 0x0;
    *(uint8_t*)0x7fff001ffa08 = 0x0;
    *(uint8_t*)0x7fff001ffa07 = 0x0;
    *(uint8_t*)0x7fff001ffa06 = 0x0;
    *(uint8_t*)0x7fff001ffa05 = 0x0;
    *(uint8_t*)0x7fff001ffa04 = 0x0;
    *(uint8_t*)0x7fff001ffa03 = 0x0;
    *(uint8_t*)0x7fff001ffa02 = 0x0;
    *(uint8_t*)0x7fff001ffa01 = 0x0;
    *(uint128_t*)0x7fff001ffa00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa1f = 0x0;
    *(uint8_t*)0x7fff001ffa1e = 0x0;
    *(uint8_t*)0x7fff001ffa1d = 0x0;
    *(uint8_t*)0x7fff001ffa1c = 0x0;
    *(uint8_t*)0x7fff001ffa1b = 0x0;
    *(uint8_t*)0x7fff001ffa1a = 0x0;
    *(uint8_t*)0x7fff001ffa19 = 0x0;
    *(uint8_t*)0x7fff001ffa18 = 0x0;
    *(uint8_t*)0x7fff001ffa17 = 0x0;
    *(uint8_t*)0x7fff001ffa16 = 0x0;
    *(uint8_t*)0x7fff001ffa15 = 0x0;
    *(uint8_t*)0x7fff001ffa14 = 0x0;
    *(uint8_t*)0x7fff001ffa13 = 0x0;
    *(uint8_t*)0x7fff001ffa12 = 0x0;
    *(uint8_t*)0x7fff001ffa11 = 0x0;
    *(uint128_t*)0x7fff001ffa10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffa2f = 0x0;
    *(uint8_t*)0x7fff001ffa2e = 0x0;
    *(uint8_t*)0x7fff001ffa2d = 0x0;
    *(uint8_t*)0x7fff001ffa2c = 0x0;
    *(uint8_t*)0x7fff001ffa2b = 0x0;
    *(uint8_t*)0x7fff001ffa2a = 0x0;
    *(uint8_t*)0x7fff001ffa29 = 0x0;
    *(uint8_t*)0x7fff001ffa28 = 0x0;
    *(uint8_t*)0x7fff001ffa27 = 0x0;
    *(uint8_t*)0x7fff001ffa26 = 0x0;
    *(uint8_t*)0x7fff001ffa25 = 0x0;
    *(uint8_t*)0x7fff001ffa24 = 0x0;
    *(uint8_t*)0x7fff001ffa23 = 0x0;
    *(uint8_t*)0x7fff001ffa22 = 0x0;
    *(uint8_t*)0x7fff001ffa21 = 0x0;
    *(uint128_t*)0x7fff001ffa20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffa3f = 0x0;
    *(uint8_t*)0x7fff001ffa3e = 0x0;
    *(uint8_t*)0x7fff001ffa3d = 0x0;
    *(uint8_t*)0x7fff001ffa3c = 0x0;
    *(uint8_t*)0x7fff001ffa3b = 0x0;
    *(uint8_t*)0x7fff001ffa3a = 0x0;
    *(uint8_t*)0x7fff001ffa39 = 0x0;
    *(uint8_t*)0x7fff001ffa38 = 0x0;
    *(uint8_t*)0x7fff001ffa37 = 0x0;
    *(uint8_t*)0x7fff001ffa36 = 0x0;
    *(uint8_t*)0x7fff001ffa35 = 0x0;
    *(uint8_t*)0x7fff001ffa34 = 0x0;
    *(uint8_t*)0x7fff001ffa33 = 0x0;
    *(uint8_t*)0x7fff001ffa32 = 0x0;
    *(uint8_t*)0x7fff001ffa31 = 0x0;
    *(uint128_t*)0x7fff001ffa30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffa4f = 0x0;
    *(uint8_t*)0x7fff001ffa4e = 0x0;
    *(uint8_t*)0x7fff001ffa4d = 0x0;
    *(uint8_t*)0x7fff001ffa4c = 0x0;
    *(uint8_t*)0x7fff001ffa4b = 0x0;
    *(uint8_t*)0x7fff001ffa4a = 0x0;
    *(uint8_t*)0x7fff001ffa49 = 0x0;
    *(uint8_t*)0x7fff001ffa48 = 0x0;
    *(uint8_t*)0x7fff001ffa47 = 0x0;
    *(uint8_t*)0x7fff001ffa46 = 0x0;
    *(uint8_t*)0x7fff001ffa45 = 0x0;
    *(uint8_t*)0x7fff001ffa44 = 0x0;
    *(uint8_t*)0x7fff001ffa43 = 0x0;
    *(uint8_t*)0x7fff001ffa42 = 0x0;
    *(uint8_t*)0x7fff001ffa41 = 0x0;
    *(uint128_t*)0x7fff001ffa40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffa5f = 0x0;
    *(uint8_t*)0x7fff001ffa5e = 0x0;
    *(uint8_t*)0x7fff001ffa5d = 0x0;
    *(uint8_t*)0x7fff001ffa5c = 0x0;
    *(uint8_t*)0x7fff001ffa5b = 0x0;
    *(uint8_t*)0x7fff001ffa5a = 0x0;
    *(uint8_t*)0x7fff001ffa59 = 0x0;
    *(uint8_t*)0x7fff001ffa58 = 0x0;
    *(uint8_t*)0x7fff001ffa57 = 0x0;
    *(uint8_t*)0x7fff001ffa56 = 0x0;
    *(uint8_t*)0x7fff001ffa55 = 0x0;
    *(uint8_t*)0x7fff001ffa54 = 0x0;
    *(uint8_t*)0x7fff001ffa53 = 0x0;
    *(uint8_t*)0x7fff001ffa52 = 0x0;
    *(uint8_t*)0x7fff001ffa51 = 0x0;
    *(uint128_t*)0x7fff001ffa50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffa6f = 0x0;
    *(uint8_t*)0x7fff001ffa6e = 0x0;
    *(uint8_t*)0x7fff001ffa6d = 0x0;
    *(uint8_t*)0x7fff001ffa6c = 0x0;
    *(uint8_t*)0x7fff001ffa6b = 0x0;
    *(uint8_t*)0x7fff001ffa6a = 0x0;
    *(uint8_t*)0x7fff001ffa69 = 0x0;
    *(uint8_t*)0x7fff001ffa68 = 0x0;
    *(uint8_t*)0x7fff001ffa67 = 0x0;
    *(uint8_t*)0x7fff001ffa66 = 0x0;
    *(uint8_t*)0x7fff001ffa65 = 0x0;
    *(uint8_t*)0x7fff001ffa64 = 0x0;
    *(uint8_t*)0x7fff001ffa63 = 0x0;
    *(uint8_t*)0x7fff001ffa62 = 0x0;
    *(uint8_t*)0x7fff001ffa61 = 0x0;
    *(uint128_t*)0x7fff001ffa60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t275;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffa7f = 0x0;
    *(uint8_t*)0x7fff001ffa7e = 0x0;
    *(uint8_t*)0x7fff001ffa7d = 0x0;
    *(uint8_t*)0x7fff001ffa7c = 0x0;
    *(uint8_t*)0x7fff001ffa7b = 0x0;
    *(uint8_t*)0x7fff001ffa7a = 0x0;
    *(uint8_t*)0x7fff001ffa79 = 0x0;
    *(uint8_t*)0x7fff001ffa78 = 0x0;
    *(uint8_t*)0x7fff001ffa77 = 0x0;
    *(uint8_t*)0x7fff001ffa76 = 0x0;
    *(uint8_t*)0x7fff001ffa75 = 0x0;
    *(uint8_t*)0x7fff001ffa74 = 0x0;
    *(uint8_t*)0x7fff001ffa73 = 0x0;
    *(uint8_t*)0x7fff001ffa72 = 0x0;
    *(uint8_t*)0x7fff001ffa71 = 0x0;
    *(uint128_t*)0x7fff001ffa70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa8f = 0x0;
    *(uint8_t*)0x7fff001ffa8e = 0x0;
    *(uint8_t*)0x7fff001ffa8d = 0x0;
    *(uint8_t*)0x7fff001ffa8c = 0x0;
    *(uint8_t*)0x7fff001ffa8b = 0x0;
    *(uint8_t*)0x7fff001ffa8a = 0x0;
    *(uint8_t*)0x7fff001ffa89 = 0x0;
    *(uint8_t*)0x7fff001ffa88 = 0x0;
    *(uint8_t*)0x7fff001ffa87 = 0x0;
    *(uint8_t*)0x7fff001ffa86 = 0x0;
    *(uint8_t*)0x7fff001ffa85 = 0x0;
    *(uint8_t*)0x7fff001ffa84 = 0x0;
    *(uint8_t*)0x7fff001ffa83 = 0x0;
    *(uint8_t*)0x7fff001ffa82 = 0x0;
    *(uint8_t*)0x7fff001ffa81 = 0x0;
    *(uint128_t*)0x7fff001ffa80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa9f = 0x0;
    *(uint8_t*)0x7fff001ffa9e = 0x0;
    *(uint8_t*)0x7fff001ffa9d = 0x0;
    *(uint8_t*)0x7fff001ffa9c = 0x0;
    *(uint8_t*)0x7fff001ffa9b = 0x0;
    *(uint8_t*)0x7fff001ffa9a = 0x0;
    *(uint8_t*)0x7fff001ffa99 = 0x0;
    *(uint8_t*)0x7fff001ffa98 = 0x0;
    *(uint8_t*)0x7fff001ffa97 = 0x0;
    *(uint8_t*)0x7fff001ffa96 = 0x0;
    *(uint8_t*)0x7fff001ffa95 = 0x0;
    *(uint8_t*)0x7fff001ffa94 = 0x0;
    *(uint8_t*)0x7fff001ffa93 = 0x0;
    *(uint8_t*)0x7fff001ffa92 = 0x0;
    *(uint8_t*)0x7fff001ffa91 = 0x0;
    *(uint128_t*)0x7fff001ffa90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffaaf = 0x0;
    *(uint8_t*)0x7fff001ffaae = 0x0;
    *(uint8_t*)0x7fff001ffaad = 0x0;
    *(uint8_t*)0x7fff001ffaac = 0x0;
    *(uint8_t*)0x7fff001ffaab = 0x0;
    *(uint8_t*)0x7fff001ffaaa = 0x0;
    *(uint8_t*)0x7fff001ffaa9 = 0x0;
    *(uint8_t*)0x7fff001ffaa8 = 0x0;
    *(uint8_t*)0x7fff001ffaa7 = 0x0;
    *(uint8_t*)0x7fff001ffaa6 = 0x0;
    *(uint8_t*)0x7fff001ffaa5 = 0x0;
    *(uint8_t*)0x7fff001ffaa4 = 0x0;
    *(uint8_t*)0x7fff001ffaa3 = 0x0;
    *(uint8_t*)0x7fff001ffaa2 = 0x0;
    *(uint8_t*)0x7fff001ffaa1 = 0x0;
    *(uint128_t*)0x7fff001ffaa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffabf = 0x0;
    *(uint8_t*)0x7fff001ffabe = 0x0;
    *(uint8_t*)0x7fff001ffabd = 0x0;
    *(uint8_t*)0x7fff001ffabc = 0x0;
    *(uint8_t*)0x7fff001ffabb = 0x0;
    *(uint8_t*)0x7fff001ffaba = 0x0;
    *(uint8_t*)0x7fff001ffab9 = 0x0;
    *(uint8_t*)0x7fff001ffab8 = 0x0;
    *(uint8_t*)0x7fff001ffab7 = 0x0;
    *(uint8_t*)0x7fff001ffab6 = 0x0;
    *(uint8_t*)0x7fff001ffab5 = 0x0;
    *(uint8_t*)0x7fff001ffab4 = 0x0;
    *(uint8_t*)0x7fff001ffab3 = 0x0;
    *(uint8_t*)0x7fff001ffab2 = 0x0;
    *(uint8_t*)0x7fff001ffab1 = 0x0;
    *(uint128_t*)0x7fff001ffab0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffacf = 0x0;
    *(uint8_t*)0x7fff001fface = 0x0;
    *(uint8_t*)0x7fff001ffacd = 0x0;
    *(uint8_t*)0x7fff001ffacc = 0x0;
    *(uint8_t*)0x7fff001ffacb = 0x0;
    *(uint8_t*)0x7fff001ffaca = 0x0;
    *(uint8_t*)0x7fff001ffac9 = 0x0;
    *(uint8_t*)0x7fff001ffac8 = 0x0;
    *(uint8_t*)0x7fff001ffac7 = 0x0;
    *(uint8_t*)0x7fff001ffac6 = 0x0;
    *(uint8_t*)0x7fff001ffac5 = 0x0;
    *(uint8_t*)0x7fff001ffac4 = 0x0;
    *(uint8_t*)0x7fff001ffac3 = 0x0;
    *(uint8_t*)0x7fff001ffac2 = 0x0;
    *(uint8_t*)0x7fff001ffac1 = 0x0;
    *(uint128_t*)0x7fff001ffac0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffadf = 0x0;
    *(uint8_t*)0x7fff001ffade = 0x0;
    *(uint8_t*)0x7fff001ffadd = 0x0;
    *(uint8_t*)0x7fff001ffadc = 0x0;
    *(uint8_t*)0x7fff001ffadb = 0x0;
    *(uint8_t*)0x7fff001ffada = 0x0;
    *(uint8_t*)0x7fff001ffad9 = 0x0;
    *(uint8_t*)0x7fff001ffad8 = 0x0;
    *(uint8_t*)0x7fff001ffad7 = 0x0;
    *(uint8_t*)0x7fff001ffad6 = 0x0;
    *(uint8_t*)0x7fff001ffad5 = 0x0;
    *(uint8_t*)0x7fff001ffad4 = 0x0;
    *(uint8_t*)0x7fff001ffad3 = 0x0;
    *(uint8_t*)0x7fff001ffad2 = 0x0;
    *(uint8_t*)0x7fff001ffad1 = 0x0;
    *(uint128_t*)0x7fff001ffad0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffaef = 0x0;
    *(uint8_t*)0x7fff001ffaee = 0x0;
    *(uint8_t*)0x7fff001ffaed = 0x0;
    *(uint8_t*)0x7fff001ffaec = 0x0;
    *(uint8_t*)0x7fff001ffaeb = 0x0;
    *(uint8_t*)0x7fff001ffaea = 0x0;
    *(uint8_t*)0x7fff001ffae9 = 0x0;
    *(uint8_t*)0x7fff001ffae8 = 0x0;
    *(uint8_t*)0x7fff001ffae7 = 0x0;
    *(uint8_t*)0x7fff001ffae6 = 0x0;
    *(uint8_t*)0x7fff001ffae5 = 0x0;
    *(uint8_t*)0x7fff001ffae4 = 0x0;
    *(uint8_t*)0x7fff001ffae3 = 0x0;
    *(uint8_t*)0x7fff001ffae2 = 0x0;
    *(uint8_t*)0x7fff001ffae1 = 0x0;
    *(uint128_t*)0x7fff001ffae0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t276;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffaff = 0x0;
    *(uint8_t*)0x7fff001ffafe = 0x0;
    *(uint8_t*)0x7fff001ffafd = 0x0;
    *(uint8_t*)0x7fff001ffafc = 0x0;
    *(uint8_t*)0x7fff001ffafb = 0x0;
    *(uint8_t*)0x7fff001ffafa = 0x0;
    *(uint8_t*)0x7fff001ffaf9 = 0x0;
    *(uint8_t*)0x7fff001ffaf8 = 0x0;
    *(uint8_t*)0x7fff001ffaf7 = 0x0;
    *(uint8_t*)0x7fff001ffaf6 = 0x0;
    *(uint8_t*)0x7fff001ffaf5 = 0x0;
    *(uint8_t*)0x7fff001ffaf4 = 0x0;
    *(uint8_t*)0x7fff001ffaf3 = 0x0;
    *(uint8_t*)0x7fff001ffaf2 = 0x0;
    *(uint8_t*)0x7fff001ffaf1 = 0x0;
    *(uint128_t*)0x7fff001ffaf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb0f = 0x0;
    *(uint8_t*)0x7fff001ffb0e = 0x0;
    *(uint8_t*)0x7fff001ffb0d = 0x0;
    *(uint8_t*)0x7fff001ffb0c = 0x0;
    *(uint8_t*)0x7fff001ffb0b = 0x0;
    *(uint8_t*)0x7fff001ffb0a = 0x0;
    *(uint8_t*)0x7fff001ffb09 = 0x0;
    *(uint8_t*)0x7fff001ffb08 = 0x0;
    *(uint8_t*)0x7fff001ffb07 = 0x0;
    *(uint8_t*)0x7fff001ffb06 = 0x0;
    *(uint8_t*)0x7fff001ffb05 = 0x0;
    *(uint8_t*)0x7fff001ffb04 = 0x0;
    *(uint8_t*)0x7fff001ffb03 = 0x0;
    *(uint8_t*)0x7fff001ffb02 = 0x0;
    *(uint8_t*)0x7fff001ffb01 = 0x0;
    *(uint128_t*)0x7fff001ffb00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb1f = 0x0;
    *(uint8_t*)0x7fff001ffb1e = 0x0;
    *(uint8_t*)0x7fff001ffb1d = 0x0;
    *(uint8_t*)0x7fff001ffb1c = 0x0;
    *(uint8_t*)0x7fff001ffb1b = 0x0;
    *(uint8_t*)0x7fff001ffb1a = 0x0;
    *(uint8_t*)0x7fff001ffb19 = 0x0;
    *(uint8_t*)0x7fff001ffb18 = 0x0;
    *(uint8_t*)0x7fff001ffb17 = 0x0;
    *(uint8_t*)0x7fff001ffb16 = 0x0;
    *(uint8_t*)0x7fff001ffb15 = 0x0;
    *(uint8_t*)0x7fff001ffb14 = 0x0;
    *(uint8_t*)0x7fff001ffb13 = 0x0;
    *(uint8_t*)0x7fff001ffb12 = 0x0;
    *(uint8_t*)0x7fff001ffb11 = 0x0;
    *(uint128_t*)0x7fff001ffb10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffb2f = 0x0;
    *(uint8_t*)0x7fff001ffb2e = 0x0;
    *(uint8_t*)0x7fff001ffb2d = 0x0;
    *(uint8_t*)0x7fff001ffb2c = 0x0;
    *(uint8_t*)0x7fff001ffb2b = 0x0;
    *(uint8_t*)0x7fff001ffb2a = 0x0;
    *(uint8_t*)0x7fff001ffb29 = 0x0;
    *(uint8_t*)0x7fff001ffb28 = 0x0;
    *(uint8_t*)0x7fff001ffb27 = 0x0;
    *(uint8_t*)0x7fff001ffb26 = 0x0;
    *(uint8_t*)0x7fff001ffb25 = 0x0;
    *(uint8_t*)0x7fff001ffb24 = 0x0;
    *(uint8_t*)0x7fff001ffb23 = 0x0;
    *(uint8_t*)0x7fff001ffb22 = 0x0;
    *(uint8_t*)0x7fff001ffb21 = 0x0;
    *(uint128_t*)0x7fff001ffb20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffb3f = 0x0;
    *(uint8_t*)0x7fff001ffb3e = 0x0;
    *(uint8_t*)0x7fff001ffb3d = 0x0;
    *(uint8_t*)0x7fff001ffb3c = 0x0;
    *(uint8_t*)0x7fff001ffb3b = 0x0;
    *(uint8_t*)0x7fff001ffb3a = 0x0;
    *(uint8_t*)0x7fff001ffb39 = 0x0;
    *(uint8_t*)0x7fff001ffb38 = 0x0;
    *(uint8_t*)0x7fff001ffb37 = 0x0;
    *(uint8_t*)0x7fff001ffb36 = 0x0;
    *(uint8_t*)0x7fff001ffb35 = 0x0;
    *(uint8_t*)0x7fff001ffb34 = 0x0;
    *(uint8_t*)0x7fff001ffb33 = 0x0;
    *(uint8_t*)0x7fff001ffb32 = 0x0;
    *(uint8_t*)0x7fff001ffb31 = 0x0;
    *(uint128_t*)0x7fff001ffb30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffb4f = 0x0;
    *(uint8_t*)0x7fff001ffb4e = 0x0;
    *(uint8_t*)0x7fff001ffb4d = 0x0;
    *(uint8_t*)0x7fff001ffb4c = 0x0;
    *(uint8_t*)0x7fff001ffb4b = 0x0;
    *(uint8_t*)0x7fff001ffb4a = 0x0;
    *(uint8_t*)0x7fff001ffb49 = 0x0;
    *(uint8_t*)0x7fff001ffb48 = 0x0;
    *(uint8_t*)0x7fff001ffb47 = 0x0;
    *(uint8_t*)0x7fff001ffb46 = 0x0;
    *(uint8_t*)0x7fff001ffb45 = 0x0;
    *(uint8_t*)0x7fff001ffb44 = 0x0;
    *(uint8_t*)0x7fff001ffb43 = 0x0;
    *(uint8_t*)0x7fff001ffb42 = 0x0;
    *(uint8_t*)0x7fff001ffb41 = 0x0;
    *(uint128_t*)0x7fff001ffb40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffb5f = 0x0;
    *(uint8_t*)0x7fff001ffb5e = 0x0;
    *(uint8_t*)0x7fff001ffb5d = 0x0;
    *(uint8_t*)0x7fff001ffb5c = 0x0;
    *(uint8_t*)0x7fff001ffb5b = 0x0;
    *(uint8_t*)0x7fff001ffb5a = 0x0;
    *(uint8_t*)0x7fff001ffb59 = 0x0;
    *(uint8_t*)0x7fff001ffb58 = 0x0;
    *(uint8_t*)0x7fff001ffb57 = 0x0;
    *(uint8_t*)0x7fff001ffb56 = 0x0;
    *(uint8_t*)0x7fff001ffb55 = 0x0;
    *(uint8_t*)0x7fff001ffb54 = 0x0;
    *(uint8_t*)0x7fff001ffb53 = 0x0;
    *(uint8_t*)0x7fff001ffb52 = 0x0;
    *(uint8_t*)0x7fff001ffb51 = 0x0;
    *(uint128_t*)0x7fff001ffb50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffb6f = 0x0;
    *(uint8_t*)0x7fff001ffb6e = 0x0;
    *(uint8_t*)0x7fff001ffb6d = 0x0;
    *(uint8_t*)0x7fff001ffb6c = 0x0;
    *(uint8_t*)0x7fff001ffb6b = 0x0;
    *(uint8_t*)0x7fff001ffb6a = 0x0;
    *(uint8_t*)0x7fff001ffb69 = 0x0;
    *(uint8_t*)0x7fff001ffb68 = 0x0;
    *(uint8_t*)0x7fff001ffb67 = 0x0;
    *(uint8_t*)0x7fff001ffb66 = 0x0;
    *(uint8_t*)0x7fff001ffb65 = 0x0;
    *(uint8_t*)0x7fff001ffb64 = 0x0;
    *(uint8_t*)0x7fff001ffb63 = 0x0;
    *(uint8_t*)0x7fff001ffb62 = 0x0;
    *(uint8_t*)0x7fff001ffb61 = 0x0;
    *(uint128_t*)0x7fff001ffb60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t277;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffb7f = 0x0;
    *(uint8_t*)0x7fff001ffb7e = 0x0;
    *(uint8_t*)0x7fff001ffb7d = 0x0;
    *(uint8_t*)0x7fff001ffb7c = 0x0;
    *(uint8_t*)0x7fff001ffb7b = 0x0;
    *(uint8_t*)0x7fff001ffb7a = 0x0;
    *(uint8_t*)0x7fff001ffb79 = 0x0;
    *(uint8_t*)0x7fff001ffb78 = 0x0;
    *(uint8_t*)0x7fff001ffb77 = 0x0;
    *(uint8_t*)0x7fff001ffb76 = 0x0;
    *(uint8_t*)0x7fff001ffb75 = 0x0;
    *(uint8_t*)0x7fff001ffb74 = 0x0;
    *(uint8_t*)0x7fff001ffb73 = 0x0;
    *(uint8_t*)0x7fff001ffb72 = 0x0;
    *(uint8_t*)0x7fff001ffb71 = 0x0;
    *(uint128_t*)0x7fff001ffb70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb8f = 0x0;
    *(uint8_t*)0x7fff001ffb8e = 0x0;
    *(uint8_t*)0x7fff001ffb8d = 0x0;
    *(uint8_t*)0x7fff001ffb8c = 0x0;
    *(uint8_t*)0x7fff001ffb8b = 0x0;
    *(uint8_t*)0x7fff001ffb8a = 0x0;
    *(uint8_t*)0x7fff001ffb89 = 0x0;
    *(uint8_t*)0x7fff001ffb88 = 0x0;
    *(uint8_t*)0x7fff001ffb87 = 0x0;
    *(uint8_t*)0x7fff001ffb86 = 0x0;
    *(uint8_t*)0x7fff001ffb85 = 0x0;
    *(uint8_t*)0x7fff001ffb84 = 0x0;
    *(uint8_t*)0x7fff001ffb83 = 0x0;
    *(uint8_t*)0x7fff001ffb82 = 0x0;
    *(uint8_t*)0x7fff001ffb81 = 0x0;
    *(uint128_t*)0x7fff001ffb80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb9f = 0x0;
    *(uint8_t*)0x7fff001ffb9e = 0x0;
    *(uint8_t*)0x7fff001ffb9d = 0x0;
    *(uint8_t*)0x7fff001ffb9c = 0x0;
    *(uint8_t*)0x7fff001ffb9b = 0x0;
    *(uint8_t*)0x7fff001ffb9a = 0x0;
    *(uint8_t*)0x7fff001ffb99 = 0x0;
    *(uint8_t*)0x7fff001ffb98 = 0x0;
    *(uint8_t*)0x7fff001ffb97 = 0x0;
    *(uint8_t*)0x7fff001ffb96 = 0x0;
    *(uint8_t*)0x7fff001ffb95 = 0x0;
    *(uint8_t*)0x7fff001ffb94 = 0x0;
    *(uint8_t*)0x7fff001ffb93 = 0x0;
    *(uint8_t*)0x7fff001ffb92 = 0x0;
    *(uint8_t*)0x7fff001ffb91 = 0x0;
    *(uint128_t*)0x7fff001ffb90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffbaf = 0x0;
    *(uint8_t*)0x7fff001ffbae = 0x0;
    *(uint8_t*)0x7fff001ffbad = 0x0;
    *(uint8_t*)0x7fff001ffbac = 0x0;
    *(uint8_t*)0x7fff001ffbab = 0x0;
    *(uint8_t*)0x7fff001ffbaa = 0x0;
    *(uint8_t*)0x7fff001ffba9 = 0x0;
    *(uint8_t*)0x7fff001ffba8 = 0x0;
    *(uint8_t*)0x7fff001ffba7 = 0x0;
    *(uint8_t*)0x7fff001ffba6 = 0x0;
    *(uint8_t*)0x7fff001ffba5 = 0x0;
    *(uint8_t*)0x7fff001ffba4 = 0x0;
    *(uint8_t*)0x7fff001ffba3 = 0x0;
    *(uint8_t*)0x7fff001ffba2 = 0x0;
    *(uint8_t*)0x7fff001ffba1 = 0x0;
    *(uint128_t*)0x7fff001ffba0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffbbf = 0x0;
    *(uint8_t*)0x7fff001ffbbe = 0x0;
    *(uint8_t*)0x7fff001ffbbd = 0x0;
    *(uint8_t*)0x7fff001ffbbc = 0x0;
    *(uint8_t*)0x7fff001ffbbb = 0x0;
    *(uint8_t*)0x7fff001ffbba = 0x0;
    *(uint8_t*)0x7fff001ffbb9 = 0x0;
    *(uint8_t*)0x7fff001ffbb8 = 0x0;
    *(uint8_t*)0x7fff001ffbb7 = 0x0;
    *(uint8_t*)0x7fff001ffbb6 = 0x0;
    *(uint8_t*)0x7fff001ffbb5 = 0x0;
    *(uint8_t*)0x7fff001ffbb4 = 0x0;
    *(uint8_t*)0x7fff001ffbb3 = 0x0;
    *(uint8_t*)0x7fff001ffbb2 = 0x0;
    *(uint8_t*)0x7fff001ffbb1 = 0x0;
    *(uint128_t*)0x7fff001ffbb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffbcf = 0x0;
    *(uint8_t*)0x7fff001ffbce = 0x0;
    *(uint8_t*)0x7fff001ffbcd = 0x0;
    *(uint8_t*)0x7fff001ffbcc = 0x0;
    *(uint8_t*)0x7fff001ffbcb = 0x0;
    *(uint8_t*)0x7fff001ffbca = 0x0;
    *(uint8_t*)0x7fff001ffbc9 = 0x0;
    *(uint8_t*)0x7fff001ffbc8 = 0x0;
    *(uint8_t*)0x7fff001ffbc7 = 0x0;
    *(uint8_t*)0x7fff001ffbc6 = 0x0;
    *(uint8_t*)0x7fff001ffbc5 = 0x0;
    *(uint8_t*)0x7fff001ffbc4 = 0x0;
    *(uint8_t*)0x7fff001ffbc3 = 0x0;
    *(uint8_t*)0x7fff001ffbc2 = 0x0;
    *(uint8_t*)0x7fff001ffbc1 = 0x0;
    *(uint128_t*)0x7fff001ffbc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffbdf = 0x0;
    *(uint8_t*)0x7fff001ffbde = 0x0;
    *(uint8_t*)0x7fff001ffbdd = 0x0;
    *(uint8_t*)0x7fff001ffbdc = 0x0;
    *(uint8_t*)0x7fff001ffbdb = 0x0;
    *(uint8_t*)0x7fff001ffbda = 0x0;
    *(uint8_t*)0x7fff001ffbd9 = 0x0;
    *(uint8_t*)0x7fff001ffbd8 = 0x0;
    *(uint8_t*)0x7fff001ffbd7 = 0x0;
    *(uint8_t*)0x7fff001ffbd6 = 0x0;
    *(uint8_t*)0x7fff001ffbd5 = 0x0;
    *(uint8_t*)0x7fff001ffbd4 = 0x0;
    *(uint8_t*)0x7fff001ffbd3 = 0x0;
    *(uint8_t*)0x7fff001ffbd2 = 0x0;
    *(uint8_t*)0x7fff001ffbd1 = 0x0;
    *(uint128_t*)0x7fff001ffbd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffbef = 0x0;
    *(uint8_t*)0x7fff001ffbee = 0x0;
    *(uint8_t*)0x7fff001ffbed = 0x0;
    *(uint8_t*)0x7fff001ffbec = 0x0;
    *(uint8_t*)0x7fff001ffbeb = 0x0;
    *(uint8_t*)0x7fff001ffbea = 0x0;
    *(uint8_t*)0x7fff001ffbe9 = 0x0;
    *(uint8_t*)0x7fff001ffbe8 = 0x0;
    *(uint8_t*)0x7fff001ffbe7 = 0x0;
    *(uint8_t*)0x7fff001ffbe6 = 0x0;
    *(uint8_t*)0x7fff001ffbe5 = 0x0;
    *(uint8_t*)0x7fff001ffbe4 = 0x0;
    *(uint8_t*)0x7fff001ffbe3 = 0x0;
    *(uint8_t*)0x7fff001ffbe2 = 0x0;
    *(uint8_t*)0x7fff001ffbe1 = 0x0;
    *(uint128_t*)0x7fff001ffbe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t278;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffbff = 0x0;
    *(uint8_t*)0x7fff001ffbfe = 0x0;
    *(uint8_t*)0x7fff001ffbfd = 0x0;
    *(uint8_t*)0x7fff001ffbfc = 0x0;
    *(uint8_t*)0x7fff001ffbfb = 0x0;
    *(uint8_t*)0x7fff001ffbfa = 0x0;
    *(uint8_t*)0x7fff001ffbf9 = 0x0;
    *(uint8_t*)0x7fff001ffbf8 = 0x0;
    *(uint8_t*)0x7fff001ffbf7 = 0x0;
    *(uint8_t*)0x7fff001ffbf6 = 0x0;
    *(uint8_t*)0x7fff001ffbf5 = 0x0;
    *(uint8_t*)0x7fff001ffbf4 = 0x0;
    *(uint8_t*)0x7fff001ffbf3 = 0x0;
    *(uint8_t*)0x7fff001ffbf2 = 0x0;
    *(uint8_t*)0x7fff001ffbf1 = 0x0;
    *(uint128_t*)0x7fff001ffbf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc0f = 0x0;
    *(uint8_t*)0x7fff001ffc0e = 0x0;
    *(uint8_t*)0x7fff001ffc0d = 0x0;
    *(uint8_t*)0x7fff001ffc0c = 0x0;
    *(uint8_t*)0x7fff001ffc0b = 0x0;
    *(uint8_t*)0x7fff001ffc0a = 0x0;
    *(uint8_t*)0x7fff001ffc09 = 0x0;
    *(uint8_t*)0x7fff001ffc08 = 0x0;
    *(uint8_t*)0x7fff001ffc07 = 0x0;
    *(uint8_t*)0x7fff001ffc06 = 0x0;
    *(uint8_t*)0x7fff001ffc05 = 0x0;
    *(uint8_t*)0x7fff001ffc04 = 0x0;
    *(uint8_t*)0x7fff001ffc03 = 0x0;
    *(uint8_t*)0x7fff001ffc02 = 0x0;
    *(uint8_t*)0x7fff001ffc01 = 0x0;
    *(uint128_t*)0x7fff001ffc00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc1f = 0x0;
    *(uint8_t*)0x7fff001ffc1e = 0x0;
    *(uint8_t*)0x7fff001ffc1d = 0x0;
    *(uint8_t*)0x7fff001ffc1c = 0x0;
    *(uint8_t*)0x7fff001ffc1b = 0x0;
    *(uint8_t*)0x7fff001ffc1a = 0x0;
    *(uint8_t*)0x7fff001ffc19 = 0x0;
    *(uint8_t*)0x7fff001ffc18 = 0x0;
    *(uint8_t*)0x7fff001ffc17 = 0x0;
    *(uint8_t*)0x7fff001ffc16 = 0x0;
    *(uint8_t*)0x7fff001ffc15 = 0x0;
    *(uint8_t*)0x7fff001ffc14 = 0x0;
    *(uint8_t*)0x7fff001ffc13 = 0x0;
    *(uint8_t*)0x7fff001ffc12 = 0x0;
    *(uint8_t*)0x7fff001ffc11 = 0x0;
    *(uint128_t*)0x7fff001ffc10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffc2f = 0x0;
    *(uint8_t*)0x7fff001ffc2e = 0x0;
    *(uint8_t*)0x7fff001ffc2d = 0x0;
    *(uint8_t*)0x7fff001ffc2c = 0x0;
    *(uint8_t*)0x7fff001ffc2b = 0x0;
    *(uint8_t*)0x7fff001ffc2a = 0x0;
    *(uint8_t*)0x7fff001ffc29 = 0x0;
    *(uint8_t*)0x7fff001ffc28 = 0x0;
    *(uint8_t*)0x7fff001ffc27 = 0x0;
    *(uint8_t*)0x7fff001ffc26 = 0x0;
    *(uint8_t*)0x7fff001ffc25 = 0x0;
    *(uint8_t*)0x7fff001ffc24 = 0x0;
    *(uint8_t*)0x7fff001ffc23 = 0x0;
    *(uint8_t*)0x7fff001ffc22 = 0x0;
    *(uint8_t*)0x7fff001ffc21 = 0x0;
    *(uint128_t*)0x7fff001ffc20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffc3f = 0x0;
    *(uint8_t*)0x7fff001ffc3e = 0x0;
    *(uint8_t*)0x7fff001ffc3d = 0x0;
    *(uint8_t*)0x7fff001ffc3c = 0x0;
    *(uint8_t*)0x7fff001ffc3b = 0x0;
    *(uint8_t*)0x7fff001ffc3a = 0x0;
    *(uint8_t*)0x7fff001ffc39 = 0x0;
    *(uint8_t*)0x7fff001ffc38 = 0x0;
    *(uint8_t*)0x7fff001ffc37 = 0x0;
    *(uint8_t*)0x7fff001ffc36 = 0x0;
    *(uint8_t*)0x7fff001ffc35 = 0x0;
    *(uint8_t*)0x7fff001ffc34 = 0x0;
    *(uint8_t*)0x7fff001ffc33 = 0x0;
    *(uint8_t*)0x7fff001ffc32 = 0x0;
    *(uint8_t*)0x7fff001ffc31 = 0x0;
    *(uint128_t*)0x7fff001ffc30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffc4f = 0x0;
    *(uint8_t*)0x7fff001ffc4e = 0x0;
    *(uint8_t*)0x7fff001ffc4d = 0x0;
    *(uint8_t*)0x7fff001ffc4c = 0x0;
    *(uint8_t*)0x7fff001ffc4b = 0x0;
    *(uint8_t*)0x7fff001ffc4a = 0x0;
    *(uint8_t*)0x7fff001ffc49 = 0x0;
    *(uint8_t*)0x7fff001ffc48 = 0x0;
    *(uint8_t*)0x7fff001ffc47 = 0x0;
    *(uint8_t*)0x7fff001ffc46 = 0x0;
    *(uint8_t*)0x7fff001ffc45 = 0x0;
    *(uint8_t*)0x7fff001ffc44 = 0x0;
    *(uint8_t*)0x7fff001ffc43 = 0x0;
    *(uint8_t*)0x7fff001ffc42 = 0x0;
    *(uint8_t*)0x7fff001ffc41 = 0x0;
    *(uint128_t*)0x7fff001ffc40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffc5f = 0x0;
    *(uint8_t*)0x7fff001ffc5e = 0x0;
    *(uint8_t*)0x7fff001ffc5d = 0x0;
    *(uint8_t*)0x7fff001ffc5c = 0x0;
    *(uint8_t*)0x7fff001ffc5b = 0x0;
    *(uint8_t*)0x7fff001ffc5a = 0x0;
    *(uint8_t*)0x7fff001ffc59 = 0x0;
    *(uint8_t*)0x7fff001ffc58 = 0x0;
    *(uint8_t*)0x7fff001ffc57 = 0x0;
    *(uint8_t*)0x7fff001ffc56 = 0x0;
    *(uint8_t*)0x7fff001ffc55 = 0x0;
    *(uint8_t*)0x7fff001ffc54 = 0x0;
    *(uint8_t*)0x7fff001ffc53 = 0x0;
    *(uint8_t*)0x7fff001ffc52 = 0x0;
    *(uint8_t*)0x7fff001ffc51 = 0x0;
    *(uint128_t*)0x7fff001ffc50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffc6f = 0x0;
    *(uint8_t*)0x7fff001ffc6e = 0x0;
    *(uint8_t*)0x7fff001ffc6d = 0x0;
    *(uint8_t*)0x7fff001ffc6c = 0x0;
    *(uint8_t*)0x7fff001ffc6b = 0x0;
    *(uint8_t*)0x7fff001ffc6a = 0x0;
    *(uint8_t*)0x7fff001ffc69 = 0x0;
    *(uint8_t*)0x7fff001ffc68 = 0x0;
    *(uint8_t*)0x7fff001ffc67 = 0x0;
    *(uint8_t*)0x7fff001ffc66 = 0x0;
    *(uint8_t*)0x7fff001ffc65 = 0x0;
    *(uint8_t*)0x7fff001ffc64 = 0x0;
    *(uint8_t*)0x7fff001ffc63 = 0x0;
    *(uint8_t*)0x7fff001ffc62 = 0x0;
    *(uint8_t*)0x7fff001ffc61 = 0x0;
    *(uint128_t*)0x7fff001ffc60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t279;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffc7f = 0x0;
    *(uint8_t*)0x7fff001ffc7e = 0x0;
    *(uint8_t*)0x7fff001ffc7d = 0x0;
    *(uint8_t*)0x7fff001ffc7c = 0x0;
    *(uint8_t*)0x7fff001ffc7b = 0x0;
    *(uint8_t*)0x7fff001ffc7a = 0x0;
    *(uint8_t*)0x7fff001ffc79 = 0x0;
    *(uint8_t*)0x7fff001ffc78 = 0x0;
    *(uint8_t*)0x7fff001ffc77 = 0x0;
    *(uint8_t*)0x7fff001ffc76 = 0x0;
    *(uint8_t*)0x7fff001ffc75 = 0x0;
    *(uint8_t*)0x7fff001ffc74 = 0x0;
    *(uint8_t*)0x7fff001ffc73 = 0x0;
    *(uint8_t*)0x7fff001ffc72 = 0x0;
    *(uint8_t*)0x7fff001ffc71 = 0x0;
    *(uint128_t*)0x7fff001ffc70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc8f = 0x0;
    *(uint8_t*)0x7fff001ffc8e = 0x0;
    *(uint8_t*)0x7fff001ffc8d = 0x0;
    *(uint8_t*)0x7fff001ffc8c = 0x0;
    *(uint8_t*)0x7fff001ffc8b = 0x0;
    *(uint8_t*)0x7fff001ffc8a = 0x0;
    *(uint8_t*)0x7fff001ffc89 = 0x0;
    *(uint8_t*)0x7fff001ffc88 = 0x0;
    *(uint8_t*)0x7fff001ffc87 = 0x0;
    *(uint8_t*)0x7fff001ffc86 = 0x0;
    *(uint8_t*)0x7fff001ffc85 = 0x0;
    *(uint8_t*)0x7fff001ffc84 = 0x0;
    *(uint8_t*)0x7fff001ffc83 = 0x0;
    *(uint8_t*)0x7fff001ffc82 = 0x0;
    *(uint8_t*)0x7fff001ffc81 = 0x0;
    *(uint128_t*)0x7fff001ffc80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc9f = 0x0;
    *(uint8_t*)0x7fff001ffc9e = 0x0;
    *(uint8_t*)0x7fff001ffc9d = 0x0;
    *(uint8_t*)0x7fff001ffc9c = 0x0;
    *(uint8_t*)0x7fff001ffc9b = 0x0;
    *(uint8_t*)0x7fff001ffc9a = 0x0;
    *(uint8_t*)0x7fff001ffc99 = 0x0;
    *(uint8_t*)0x7fff001ffc98 = 0x0;
    *(uint8_t*)0x7fff001ffc97 = 0x0;
    *(uint8_t*)0x7fff001ffc96 = 0x0;
    *(uint8_t*)0x7fff001ffc95 = 0x0;
    *(uint8_t*)0x7fff001ffc94 = 0x0;
    *(uint8_t*)0x7fff001ffc93 = 0x0;
    *(uint8_t*)0x7fff001ffc92 = 0x0;
    *(uint8_t*)0x7fff001ffc91 = 0x0;
    *(uint128_t*)0x7fff001ffc90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffcaf = 0x0;
    *(uint8_t*)0x7fff001ffcae = 0x0;
    *(uint8_t*)0x7fff001ffcad = 0x0;
    *(uint8_t*)0x7fff001ffcac = 0x0;
    *(uint8_t*)0x7fff001ffcab = 0x0;
    *(uint8_t*)0x7fff001ffcaa = 0x0;
    *(uint8_t*)0x7fff001ffca9 = 0x0;
    *(uint8_t*)0x7fff001ffca8 = 0x0;
    *(uint8_t*)0x7fff001ffca7 = 0x0;
    *(uint8_t*)0x7fff001ffca6 = 0x0;
    *(uint8_t*)0x7fff001ffca5 = 0x0;
    *(uint8_t*)0x7fff001ffca4 = 0x0;
    *(uint8_t*)0x7fff001ffca3 = 0x0;
    *(uint8_t*)0x7fff001ffca2 = 0x0;
    *(uint8_t*)0x7fff001ffca1 = 0x0;
    *(uint128_t*)0x7fff001ffca0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffcbf = 0x0;
    *(uint8_t*)0x7fff001ffcbe = 0x0;
    *(uint8_t*)0x7fff001ffcbd = 0x0;
    *(uint8_t*)0x7fff001ffcbc = 0x0;
    *(uint8_t*)0x7fff001ffcbb = 0x0;
    *(uint8_t*)0x7fff001ffcba = 0x0;
    *(uint8_t*)0x7fff001ffcb9 = 0x0;
    *(uint8_t*)0x7fff001ffcb8 = 0x0;
    *(uint8_t*)0x7fff001ffcb7 = 0x0;
    *(uint8_t*)0x7fff001ffcb6 = 0x0;
    *(uint8_t*)0x7fff001ffcb5 = 0x0;
    *(uint8_t*)0x7fff001ffcb4 = 0x0;
    *(uint8_t*)0x7fff001ffcb3 = 0x0;
    *(uint8_t*)0x7fff001ffcb2 = 0x0;
    *(uint8_t*)0x7fff001ffcb1 = 0x0;
    *(uint128_t*)0x7fff001ffcb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffccf = 0x0;
    *(uint8_t*)0x7fff001ffcce = 0x0;
    *(uint8_t*)0x7fff001ffccd = 0x0;
    *(uint8_t*)0x7fff001ffccc = 0x0;
    *(uint8_t*)0x7fff001ffccb = 0x0;
    *(uint8_t*)0x7fff001ffcca = 0x0;
    *(uint8_t*)0x7fff001ffcc9 = 0x0;
    *(uint8_t*)0x7fff001ffcc8 = 0x0;
    *(uint8_t*)0x7fff001ffcc7 = 0x0;
    *(uint8_t*)0x7fff001ffcc6 = 0x0;
    *(uint8_t*)0x7fff001ffcc5 = 0x0;
    *(uint8_t*)0x7fff001ffcc4 = 0x0;
    *(uint8_t*)0x7fff001ffcc3 = 0x0;
    *(uint8_t*)0x7fff001ffcc2 = 0x0;
    *(uint8_t*)0x7fff001ffcc1 = 0x0;
    *(uint128_t*)0x7fff001ffcc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffcdf = 0x0;
    *(uint8_t*)0x7fff001ffcde = 0x0;
    *(uint8_t*)0x7fff001ffcdd = 0x0;
    *(uint8_t*)0x7fff001ffcdc = 0x0;
    *(uint8_t*)0x7fff001ffcdb = 0x0;
    *(uint8_t*)0x7fff001ffcda = 0x0;
    *(uint8_t*)0x7fff001ffcd9 = 0x0;
    *(uint8_t*)0x7fff001ffcd8 = 0x0;
    *(uint8_t*)0x7fff001ffcd7 = 0x0;
    *(uint8_t*)0x7fff001ffcd6 = 0x0;
    *(uint8_t*)0x7fff001ffcd5 = 0x0;
    *(uint8_t*)0x7fff001ffcd4 = 0x0;
    *(uint8_t*)0x7fff001ffcd3 = 0x0;
    *(uint8_t*)0x7fff001ffcd2 = 0x0;
    *(uint8_t*)0x7fff001ffcd1 = 0x0;
    *(uint128_t*)0x7fff001ffcd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffcef = 0x0;
    *(uint8_t*)0x7fff001ffcee = 0x0;
    *(uint8_t*)0x7fff001ffced = 0x0;
    *(uint8_t*)0x7fff001ffcec = 0x0;
    *(uint8_t*)0x7fff001ffceb = 0x0;
    *(uint8_t*)0x7fff001ffcea = 0x0;
    *(uint8_t*)0x7fff001ffce9 = 0x0;
    *(uint8_t*)0x7fff001ffce8 = 0x0;
    *(uint8_t*)0x7fff001ffce7 = 0x0;
    *(uint8_t*)0x7fff001ffce6 = 0x0;
    *(uint8_t*)0x7fff001ffce5 = 0x0;
    *(uint8_t*)0x7fff001ffce4 = 0x0;
    *(uint8_t*)0x7fff001ffce3 = 0x0;
    *(uint8_t*)0x7fff001ffce2 = 0x0;
    *(uint8_t*)0x7fff001ffce1 = 0x0;
    *(uint128_t*)0x7fff001ffce0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t280;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffcff = 0x0;
    *(uint8_t*)0x7fff001ffcfe = 0x0;
    *(uint8_t*)0x7fff001ffcfd = 0x0;
    *(uint8_t*)0x7fff001ffcfc = 0x0;
    *(uint8_t*)0x7fff001ffcfb = 0x0;
    *(uint8_t*)0x7fff001ffcfa = 0x0;
    *(uint8_t*)0x7fff001ffcf9 = 0x0;
    *(uint8_t*)0x7fff001ffcf8 = 0x0;
    *(uint8_t*)0x7fff001ffcf7 = 0x0;
    *(uint8_t*)0x7fff001ffcf6 = 0x0;
    *(uint8_t*)0x7fff001ffcf5 = 0x0;
    *(uint8_t*)0x7fff001ffcf4 = 0x0;
    *(uint8_t*)0x7fff001ffcf3 = 0x0;
    *(uint8_t*)0x7fff001ffcf2 = 0x0;
    *(uint8_t*)0x7fff001ffcf1 = 0x0;
    *(uint128_t*)0x7fff001ffcf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd0f = 0x0;
    *(uint8_t*)0x7fff001ffd0e = 0x0;
    *(uint8_t*)0x7fff001ffd0d = 0x0;
    *(uint8_t*)0x7fff001ffd0c = 0x0;
    *(uint8_t*)0x7fff001ffd0b = 0x0;
    *(uint8_t*)0x7fff001ffd0a = 0x0;
    *(uint8_t*)0x7fff001ffd09 = 0x0;
    *(uint8_t*)0x7fff001ffd08 = 0x0;
    *(uint8_t*)0x7fff001ffd07 = 0x0;
    *(uint8_t*)0x7fff001ffd06 = 0x0;
    *(uint8_t*)0x7fff001ffd05 = 0x0;
    *(uint8_t*)0x7fff001ffd04 = 0x0;
    *(uint8_t*)0x7fff001ffd03 = 0x0;
    *(uint8_t*)0x7fff001ffd02 = 0x0;
    *(uint8_t*)0x7fff001ffd01 = 0x0;
    *(uint128_t*)0x7fff001ffd00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd1f = 0x0;
    *(uint8_t*)0x7fff001ffd1e = 0x0;
    *(uint8_t*)0x7fff001ffd1d = 0x0;
    *(uint8_t*)0x7fff001ffd1c = 0x0;
    *(uint8_t*)0x7fff001ffd1b = 0x0;
    *(uint8_t*)0x7fff001ffd1a = 0x0;
    *(uint8_t*)0x7fff001ffd19 = 0x0;
    *(uint8_t*)0x7fff001ffd18 = 0x0;
    *(uint8_t*)0x7fff001ffd17 = 0x0;
    *(uint8_t*)0x7fff001ffd16 = 0x0;
    *(uint8_t*)0x7fff001ffd15 = 0x0;
    *(uint8_t*)0x7fff001ffd14 = 0x0;
    *(uint8_t*)0x7fff001ffd13 = 0x0;
    *(uint8_t*)0x7fff001ffd12 = 0x0;
    *(uint8_t*)0x7fff001ffd11 = 0x0;
    *(uint128_t*)0x7fff001ffd10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffd2f = 0x0;
    *(uint8_t*)0x7fff001ffd2e = 0x0;
    *(uint8_t*)0x7fff001ffd2d = 0x0;
    *(uint8_t*)0x7fff001ffd2c = 0x0;
    *(uint8_t*)0x7fff001ffd2b = 0x0;
    *(uint8_t*)0x7fff001ffd2a = 0x0;
    *(uint8_t*)0x7fff001ffd29 = 0x0;
    *(uint8_t*)0x7fff001ffd28 = 0x0;
    *(uint8_t*)0x7fff001ffd27 = 0x0;
    *(uint8_t*)0x7fff001ffd26 = 0x0;
    *(uint8_t*)0x7fff001ffd25 = 0x0;
    *(uint8_t*)0x7fff001ffd24 = 0x0;
    *(uint8_t*)0x7fff001ffd23 = 0x0;
    *(uint8_t*)0x7fff001ffd22 = 0x0;
    *(uint8_t*)0x7fff001ffd21 = 0x0;
    *(uint128_t*)0x7fff001ffd20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffd3f = 0x0;
    *(uint8_t*)0x7fff001ffd3e = 0x0;
    *(uint8_t*)0x7fff001ffd3d = 0x0;
    *(uint8_t*)0x7fff001ffd3c = 0x0;
    *(uint8_t*)0x7fff001ffd3b = 0x0;
    *(uint8_t*)0x7fff001ffd3a = 0x0;
    *(uint8_t*)0x7fff001ffd39 = 0x0;
    *(uint8_t*)0x7fff001ffd38 = 0x0;
    *(uint8_t*)0x7fff001ffd37 = 0x0;
    *(uint8_t*)0x7fff001ffd36 = 0x0;
    *(uint8_t*)0x7fff001ffd35 = 0x0;
    *(uint8_t*)0x7fff001ffd34 = 0x0;
    *(uint8_t*)0x7fff001ffd33 = 0x0;
    *(uint8_t*)0x7fff001ffd32 = 0x0;
    *(uint8_t*)0x7fff001ffd31 = 0x0;
    *(uint128_t*)0x7fff001ffd30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffd4f = 0x0;
    *(uint8_t*)0x7fff001ffd4e = 0x0;
    *(uint8_t*)0x7fff001ffd4d = 0x0;
    *(uint8_t*)0x7fff001ffd4c = 0x0;
    *(uint8_t*)0x7fff001ffd4b = 0x0;
    *(uint8_t*)0x7fff001ffd4a = 0x0;
    *(uint8_t*)0x7fff001ffd49 = 0x0;
    *(uint8_t*)0x7fff001ffd48 = 0x0;
    *(uint8_t*)0x7fff001ffd47 = 0x0;
    *(uint8_t*)0x7fff001ffd46 = 0x0;
    *(uint8_t*)0x7fff001ffd45 = 0x0;
    *(uint8_t*)0x7fff001ffd44 = 0x0;
    *(uint8_t*)0x7fff001ffd43 = 0x0;
    *(uint8_t*)0x7fff001ffd42 = 0x0;
    *(uint8_t*)0x7fff001ffd41 = 0x0;
    *(uint128_t*)0x7fff001ffd40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffd5f = 0x0;
    *(uint8_t*)0x7fff001ffd5e = 0x0;
    *(uint8_t*)0x7fff001ffd5d = 0x0;
    *(uint8_t*)0x7fff001ffd5c = 0x0;
    *(uint8_t*)0x7fff001ffd5b = 0x0;
    *(uint8_t*)0x7fff001ffd5a = 0x0;
    *(uint8_t*)0x7fff001ffd59 = 0x0;
    *(uint8_t*)0x7fff001ffd58 = 0x0;
    *(uint8_t*)0x7fff001ffd57 = 0x0;
    *(uint8_t*)0x7fff001ffd56 = 0x0;
    *(uint8_t*)0x7fff001ffd55 = 0x0;
    *(uint8_t*)0x7fff001ffd54 = 0x0;
    *(uint8_t*)0x7fff001ffd53 = 0x0;
    *(uint8_t*)0x7fff001ffd52 = 0x0;
    *(uint8_t*)0x7fff001ffd51 = 0x0;
    *(uint128_t*)0x7fff001ffd50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffd6f = 0x0;
    *(uint8_t*)0x7fff001ffd6e = 0x0;
    *(uint8_t*)0x7fff001ffd6d = 0x0;
    *(uint8_t*)0x7fff001ffd6c = 0x0;
    *(uint8_t*)0x7fff001ffd6b = 0x0;
    *(uint8_t*)0x7fff001ffd6a = 0x0;
    *(uint8_t*)0x7fff001ffd69 = 0x0;
    *(uint8_t*)0x7fff001ffd68 = 0x0;
    *(uint8_t*)0x7fff001ffd67 = 0x0;
    *(uint8_t*)0x7fff001ffd66 = 0x0;
    *(uint8_t*)0x7fff001ffd65 = 0x0;
    *(uint8_t*)0x7fff001ffd64 = 0x0;
    *(uint8_t*)0x7fff001ffd63 = 0x0;
    *(uint8_t*)0x7fff001ffd62 = 0x0;
    *(uint8_t*)0x7fff001ffd61 = 0x0;
    *(uint128_t*)0x7fff001ffd60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t281;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffd7f = 0x0;
    *(uint8_t*)0x7fff001ffd7e = 0x0;
    *(uint8_t*)0x7fff001ffd7d = 0x0;
    *(uint8_t*)0x7fff001ffd7c = 0x0;
    *(uint8_t*)0x7fff001ffd7b = 0x0;
    *(uint8_t*)0x7fff001ffd7a = 0x0;
    *(uint8_t*)0x7fff001ffd79 = 0x0;
    *(uint8_t*)0x7fff001ffd78 = 0x0;
    *(uint8_t*)0x7fff001ffd77 = 0x0;
    *(uint8_t*)0x7fff001ffd76 = 0x0;
    *(uint8_t*)0x7fff001ffd75 = 0x0;
    *(uint8_t*)0x7fff001ffd74 = 0x0;
    *(uint8_t*)0x7fff001ffd73 = 0x0;
    *(uint8_t*)0x7fff001ffd72 = 0x0;
    *(uint8_t*)0x7fff001ffd71 = 0x0;
    *(uint128_t*)0x7fff001ffd70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd8f = 0x0;
    *(uint8_t*)0x7fff001ffd8e = 0x0;
    *(uint8_t*)0x7fff001ffd8d = 0x0;
    *(uint8_t*)0x7fff001ffd8c = 0x0;
    *(uint8_t*)0x7fff001ffd8b = 0x0;
    *(uint8_t*)0x7fff001ffd8a = 0x0;
    *(uint8_t*)0x7fff001ffd89 = 0x0;
    *(uint8_t*)0x7fff001ffd88 = 0x0;
    *(uint8_t*)0x7fff001ffd87 = 0x0;
    *(uint8_t*)0x7fff001ffd86 = 0x0;
    *(uint8_t*)0x7fff001ffd85 = 0x0;
    *(uint8_t*)0x7fff001ffd84 = 0x0;
    *(uint8_t*)0x7fff001ffd83 = 0x0;
    *(uint8_t*)0x7fff001ffd82 = 0x0;
    *(uint8_t*)0x7fff001ffd81 = 0x0;
    *(uint128_t*)0x7fff001ffd80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd9f = 0x0;
    *(uint8_t*)0x7fff001ffd9e = 0x0;
    *(uint8_t*)0x7fff001ffd9d = 0x0;
    *(uint8_t*)0x7fff001ffd9c = 0x0;
    *(uint8_t*)0x7fff001ffd9b = 0x0;
    *(uint8_t*)0x7fff001ffd9a = 0x0;
    *(uint8_t*)0x7fff001ffd99 = 0x0;
    *(uint8_t*)0x7fff001ffd98 = 0x0;
    *(uint8_t*)0x7fff001ffd97 = 0x0;
    *(uint8_t*)0x7fff001ffd96 = 0x0;
    *(uint8_t*)0x7fff001ffd95 = 0x0;
    *(uint8_t*)0x7fff001ffd94 = 0x0;
    *(uint8_t*)0x7fff001ffd93 = 0x0;
    *(uint8_t*)0x7fff001ffd92 = 0x0;
    *(uint8_t*)0x7fff001ffd91 = 0x0;
    *(uint128_t*)0x7fff001ffd90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffdaf = 0x0;
    *(uint8_t*)0x7fff001ffdae = 0x0;
    *(uint8_t*)0x7fff001ffdad = 0x0;
    *(uint8_t*)0x7fff001ffdac = 0x0;
    *(uint8_t*)0x7fff001ffdab = 0x0;
    *(uint8_t*)0x7fff001ffdaa = 0x0;
    *(uint8_t*)0x7fff001ffda9 = 0x0;
    *(uint8_t*)0x7fff001ffda8 = 0x0;
    *(uint8_t*)0x7fff001ffda7 = 0x0;
    *(uint8_t*)0x7fff001ffda6 = 0x0;
    *(uint8_t*)0x7fff001ffda5 = 0x0;
    *(uint8_t*)0x7fff001ffda4 = 0x0;
    *(uint8_t*)0x7fff001ffda3 = 0x0;
    *(uint8_t*)0x7fff001ffda2 = 0x0;
    *(uint8_t*)0x7fff001ffda1 = 0x0;
    *(uint128_t*)0x7fff001ffda0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffdbf = 0x0;
    *(uint8_t*)0x7fff001ffdbe = 0x0;
    *(uint8_t*)0x7fff001ffdbd = 0x0;
    *(uint8_t*)0x7fff001ffdbc = 0x0;
    *(uint8_t*)0x7fff001ffdbb = 0x0;
    *(uint8_t*)0x7fff001ffdba = 0x0;
    *(uint8_t*)0x7fff001ffdb9 = 0x0;
    *(uint8_t*)0x7fff001ffdb8 = 0x0;
    *(uint8_t*)0x7fff001ffdb7 = 0x0;
    *(uint8_t*)0x7fff001ffdb6 = 0x0;
    *(uint8_t*)0x7fff001ffdb5 = 0x0;
    *(uint8_t*)0x7fff001ffdb4 = 0x0;
    *(uint8_t*)0x7fff001ffdb3 = 0x0;
    *(uint8_t*)0x7fff001ffdb2 = 0x0;
    *(uint8_t*)0x7fff001ffdb1 = 0x0;
    *(uint128_t*)0x7fff001ffdb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffdcf = 0x0;
    *(uint8_t*)0x7fff001ffdce = 0x0;
    *(uint8_t*)0x7fff001ffdcd = 0x0;
    *(uint8_t*)0x7fff001ffdcc = 0x0;
    *(uint8_t*)0x7fff001ffdcb = 0x0;
    *(uint8_t*)0x7fff001ffdca = 0x0;
    *(uint8_t*)0x7fff001ffdc9 = 0x0;
    *(uint8_t*)0x7fff001ffdc8 = 0x0;
    *(uint8_t*)0x7fff001ffdc7 = 0x0;
    *(uint8_t*)0x7fff001ffdc6 = 0x0;
    *(uint8_t*)0x7fff001ffdc5 = 0x0;
    *(uint8_t*)0x7fff001ffdc4 = 0x0;
    *(uint8_t*)0x7fff001ffdc3 = 0x0;
    *(uint8_t*)0x7fff001ffdc2 = 0x0;
    *(uint8_t*)0x7fff001ffdc1 = 0x0;
    *(uint128_t*)0x7fff001ffdc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffddf = 0x0;
    *(uint8_t*)0x7fff001ffdde = 0x0;
    *(uint8_t*)0x7fff001ffddd = 0x0;
    *(uint8_t*)0x7fff001ffddc = 0x0;
    *(uint8_t*)0x7fff001ffddb = 0x0;
    *(uint8_t*)0x7fff001ffdda = 0x0;
    *(uint8_t*)0x7fff001ffdd9 = 0x0;
    *(uint8_t*)0x7fff001ffdd8 = 0x0;
    *(uint8_t*)0x7fff001ffdd7 = 0x0;
    *(uint8_t*)0x7fff001ffdd6 = 0x0;
    *(uint8_t*)0x7fff001ffdd5 = 0x0;
    *(uint8_t*)0x7fff001ffdd4 = 0x0;
    *(uint8_t*)0x7fff001ffdd3 = 0x0;
    *(uint8_t*)0x7fff001ffdd2 = 0x0;
    *(uint8_t*)0x7fff001ffdd1 = 0x0;
    *(uint128_t*)0x7fff001ffdd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffdef = 0x0;
    *(uint8_t*)0x7fff001ffdee = 0x0;
    *(uint8_t*)0x7fff001ffded = 0x0;
    *(uint8_t*)0x7fff001ffdec = 0x0;
    *(uint8_t*)0x7fff001ffdeb = 0x0;
    *(uint8_t*)0x7fff001ffdea = 0x0;
    *(uint8_t*)0x7fff001ffde9 = 0x0;
    *(uint8_t*)0x7fff001ffde8 = 0x0;
    *(uint8_t*)0x7fff001ffde7 = 0x0;
    *(uint8_t*)0x7fff001ffde6 = 0x0;
    *(uint8_t*)0x7fff001ffde5 = 0x0;
    *(uint8_t*)0x7fff001ffde4 = 0x0;
    *(uint8_t*)0x7fff001ffde3 = 0x0;
    *(uint8_t*)0x7fff001ffde2 = 0x0;
    *(uint8_t*)0x7fff001ffde1 = 0x0;
    *(uint128_t*)0x7fff001ffde0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t282;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffdff = 0x0;
    *(uint8_t*)0x7fff001ffdfe = 0x0;
    *(uint8_t*)0x7fff001ffdfd = 0x0;
    *(uint8_t*)0x7fff001ffdfc = 0x0;
    *(uint8_t*)0x7fff001ffdfb = 0x0;
    *(uint8_t*)0x7fff001ffdfa = 0x0;
    *(uint8_t*)0x7fff001ffdf9 = 0x0;
    *(uint8_t*)0x7fff001ffdf8 = 0x0;
    *(uint8_t*)0x7fff001ffdf7 = 0x0;
    *(uint8_t*)0x7fff001ffdf6 = 0x0;
    *(uint8_t*)0x7fff001ffdf5 = 0x0;
    *(uint8_t*)0x7fff001ffdf4 = 0x0;
    *(uint8_t*)0x7fff001ffdf3 = 0x0;
    *(uint8_t*)0x7fff001ffdf2 = 0x0;
    *(uint8_t*)0x7fff001ffdf1 = 0x0;
    *(uint128_t*)0x7fff001ffdf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe0f = 0x0;
    *(uint8_t*)0x7fff001ffe0e = 0x0;
    *(uint8_t*)0x7fff001ffe0d = 0x0;
    *(uint8_t*)0x7fff001ffe0c = 0x0;
    *(uint8_t*)0x7fff001ffe0b = 0x0;
    *(uint8_t*)0x7fff001ffe0a = 0x0;
    *(uint8_t*)0x7fff001ffe09 = 0x0;
    *(uint8_t*)0x7fff001ffe08 = 0x0;
    *(uint8_t*)0x7fff001ffe07 = 0x0;
    *(uint8_t*)0x7fff001ffe06 = 0x0;
    *(uint8_t*)0x7fff001ffe05 = 0x0;
    *(uint8_t*)0x7fff001ffe04 = 0x0;
    *(uint8_t*)0x7fff001ffe03 = 0x0;
    *(uint8_t*)0x7fff001ffe02 = 0x0;
    *(uint8_t*)0x7fff001ffe01 = 0x0;
    *(uint128_t*)0x7fff001ffe00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe1f = 0x0;
    *(uint8_t*)0x7fff001ffe1e = 0x0;
    *(uint8_t*)0x7fff001ffe1d = 0x0;
    *(uint8_t*)0x7fff001ffe1c = 0x0;
    *(uint8_t*)0x7fff001ffe1b = 0x0;
    *(uint8_t*)0x7fff001ffe1a = 0x0;
    *(uint8_t*)0x7fff001ffe19 = 0x0;
    *(uint8_t*)0x7fff001ffe18 = 0x0;
    *(uint8_t*)0x7fff001ffe17 = 0x0;
    *(uint8_t*)0x7fff001ffe16 = 0x0;
    *(uint8_t*)0x7fff001ffe15 = 0x0;
    *(uint8_t*)0x7fff001ffe14 = 0x0;
    *(uint8_t*)0x7fff001ffe13 = 0x0;
    *(uint8_t*)0x7fff001ffe12 = 0x0;
    *(uint8_t*)0x7fff001ffe11 = 0x0;
    *(uint128_t*)0x7fff001ffe10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffe2f = 0x0;
    *(uint8_t*)0x7fff001ffe2e = 0x0;
    *(uint8_t*)0x7fff001ffe2d = 0x0;
    *(uint8_t*)0x7fff001ffe2c = 0x0;
    *(uint8_t*)0x7fff001ffe2b = 0x0;
    *(uint8_t*)0x7fff001ffe2a = 0x0;
    *(uint8_t*)0x7fff001ffe29 = 0x0;
    *(uint8_t*)0x7fff001ffe28 = 0x0;
    *(uint8_t*)0x7fff001ffe27 = 0x0;
    *(uint8_t*)0x7fff001ffe26 = 0x0;
    *(uint8_t*)0x7fff001ffe25 = 0x0;
    *(uint8_t*)0x7fff001ffe24 = 0x0;
    *(uint8_t*)0x7fff001ffe23 = 0x0;
    *(uint8_t*)0x7fff001ffe22 = 0x0;
    *(uint8_t*)0x7fff001ffe21 = 0x0;
    *(uint128_t*)0x7fff001ffe20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffe3f = 0x0;
    *(uint8_t*)0x7fff001ffe3e = 0x0;
    *(uint8_t*)0x7fff001ffe3d = 0x0;
    *(uint8_t*)0x7fff001ffe3c = 0x0;
    *(uint8_t*)0x7fff001ffe3b = 0x0;
    *(uint8_t*)0x7fff001ffe3a = 0x0;
    *(uint8_t*)0x7fff001ffe39 = 0x0;
    *(uint8_t*)0x7fff001ffe38 = 0x0;
    *(uint8_t*)0x7fff001ffe37 = 0x0;
    *(uint8_t*)0x7fff001ffe36 = 0x0;
    *(uint8_t*)0x7fff001ffe35 = 0x0;
    *(uint8_t*)0x7fff001ffe34 = 0x0;
    *(uint8_t*)0x7fff001ffe33 = 0x0;
    *(uint8_t*)0x7fff001ffe32 = 0x0;
    *(uint8_t*)0x7fff001ffe31 = 0x0;
    *(uint128_t*)0x7fff001ffe30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffe4f = 0x0;
    *(uint8_t*)0x7fff001ffe4e = 0x0;
    *(uint8_t*)0x7fff001ffe4d = 0x0;
    *(uint8_t*)0x7fff001ffe4c = 0x0;
    *(uint8_t*)0x7fff001ffe4b = 0x0;
    *(uint8_t*)0x7fff001ffe4a = 0x0;
    *(uint8_t*)0x7fff001ffe49 = 0x0;
    *(uint8_t*)0x7fff001ffe48 = 0x0;
    *(uint8_t*)0x7fff001ffe47 = 0x0;
    *(uint8_t*)0x7fff001ffe46 = 0x0;
    *(uint8_t*)0x7fff001ffe45 = 0x0;
    *(uint8_t*)0x7fff001ffe44 = 0x0;
    *(uint8_t*)0x7fff001ffe43 = 0x0;
    *(uint8_t*)0x7fff001ffe42 = 0x0;
    *(uint8_t*)0x7fff001ffe41 = 0x0;
    *(uint128_t*)0x7fff001ffe40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffe5f = 0x0;
    *(uint8_t*)0x7fff001ffe5e = 0x0;
    *(uint8_t*)0x7fff001ffe5d = 0x0;
    *(uint8_t*)0x7fff001ffe5c = 0x0;
    *(uint8_t*)0x7fff001ffe5b = 0x0;
    *(uint8_t*)0x7fff001ffe5a = 0x0;
    *(uint8_t*)0x7fff001ffe59 = 0x0;
    *(uint8_t*)0x7fff001ffe58 = 0x0;
    *(uint8_t*)0x7fff001ffe57 = 0x0;
    *(uint8_t*)0x7fff001ffe56 = 0x0;
    *(uint8_t*)0x7fff001ffe55 = 0x0;
    *(uint8_t*)0x7fff001ffe54 = 0x0;
    *(uint8_t*)0x7fff001ffe53 = 0x0;
    *(uint8_t*)0x7fff001ffe52 = 0x0;
    *(uint8_t*)0x7fff001ffe51 = 0x0;
    *(uint128_t*)0x7fff001ffe50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffe6f = 0x0;
    *(uint8_t*)0x7fff001ffe6e = 0x0;
    *(uint8_t*)0x7fff001ffe6d = 0x0;
    *(uint8_t*)0x7fff001ffe6c = 0x0;
    *(uint8_t*)0x7fff001ffe6b = 0x0;
    *(uint8_t*)0x7fff001ffe6a = 0x0;
    *(uint8_t*)0x7fff001ffe69 = 0x0;
    *(uint8_t*)0x7fff001ffe68 = 0x0;
    *(uint8_t*)0x7fff001ffe67 = 0x0;
    *(uint8_t*)0x7fff001ffe66 = 0x0;
    *(uint8_t*)0x7fff001ffe65 = 0x0;
    *(uint8_t*)0x7fff001ffe64 = 0x0;
    *(uint8_t*)0x7fff001ffe63 = 0x0;
    *(uint8_t*)0x7fff001ffe62 = 0x0;
    *(uint8_t*)0x7fff001ffe61 = 0x0;
    *(uint128_t*)0x7fff001ffe60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t283;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe7f = 0x0;
    *(uint8_t*)0x7fff001ffe7e = 0x0;
    *(uint8_t*)0x7fff001ffe7d = 0x0;
    *(uint8_t*)0x7fff001ffe7c = 0x0;
    *(uint8_t*)0x7fff001ffe7b = 0x0;
    *(uint8_t*)0x7fff001ffe7a = 0x0;
    *(uint8_t*)0x7fff001ffe79 = 0x0;
    *(uint8_t*)0x7fff001ffe78 = 0x0;
    *(uint8_t*)0x7fff001ffe77 = 0x0;
    *(uint8_t*)0x7fff001ffe76 = 0x0;
    *(uint8_t*)0x7fff001ffe75 = 0x0;
    *(uint8_t*)0x7fff001ffe74 = 0x0;
    *(uint8_t*)0x7fff001ffe73 = 0x0;
    *(uint8_t*)0x7fff001ffe72 = 0x0;
    *(uint8_t*)0x7fff001ffe71 = 0x0;
    *(uint128_t*)0x7fff001ffe70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe8f = 0x0;
    *(uint8_t*)0x7fff001ffe8e = 0x0;
    *(uint8_t*)0x7fff001ffe8d = 0x0;
    *(uint8_t*)0x7fff001ffe8c = 0x0;
    *(uint8_t*)0x7fff001ffe8b = 0x0;
    *(uint8_t*)0x7fff001ffe8a = 0x0;
    *(uint8_t*)0x7fff001ffe89 = 0x0;
    *(uint8_t*)0x7fff001ffe88 = 0x0;
    *(uint8_t*)0x7fff001ffe87 = 0x0;
    *(uint8_t*)0x7fff001ffe86 = 0x0;
    *(uint8_t*)0x7fff001ffe85 = 0x0;
    *(uint8_t*)0x7fff001ffe84 = 0x0;
    *(uint8_t*)0x7fff001ffe83 = 0x0;
    *(uint8_t*)0x7fff001ffe82 = 0x0;
    *(uint8_t*)0x7fff001ffe81 = 0x0;
    *(uint128_t*)0x7fff001ffe80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe9f = 0x0;
    *(uint8_t*)0x7fff001ffe9e = 0x0;
    *(uint8_t*)0x7fff001ffe9d = 0x0;
    *(uint8_t*)0x7fff001ffe9c = 0x0;
    *(uint8_t*)0x7fff001ffe9b = 0x0;
    *(uint8_t*)0x7fff001ffe9a = 0x0;
    *(uint8_t*)0x7fff001ffe99 = 0x0;
    *(uint8_t*)0x7fff001ffe98 = 0x0;
    *(uint8_t*)0x7fff001ffe97 = 0x0;
    *(uint8_t*)0x7fff001ffe96 = 0x0;
    *(uint8_t*)0x7fff001ffe95 = 0x0;
    *(uint8_t*)0x7fff001ffe94 = 0x0;
    *(uint8_t*)0x7fff001ffe93 = 0x0;
    *(uint8_t*)0x7fff001ffe92 = 0x0;
    *(uint8_t*)0x7fff001ffe91 = 0x0;
    *(uint128_t*)0x7fff001ffe90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffeaf = 0x0;
    *(uint8_t*)0x7fff001ffeae = 0x0;
    *(uint8_t*)0x7fff001ffead = 0x0;
    *(uint8_t*)0x7fff001ffeac = 0x0;
    *(uint8_t*)0x7fff001ffeab = 0x0;
    *(uint8_t*)0x7fff001ffeaa = 0x0;
    *(uint8_t*)0x7fff001ffea9 = 0x0;
    *(uint8_t*)0x7fff001ffea8 = 0x0;
    *(uint8_t*)0x7fff001ffea7 = 0x0;
    *(uint8_t*)0x7fff001ffea6 = 0x0;
    *(uint8_t*)0x7fff001ffea5 = 0x0;
    *(uint8_t*)0x7fff001ffea4 = 0x0;
    *(uint8_t*)0x7fff001ffea3 = 0x0;
    *(uint8_t*)0x7fff001ffea2 = 0x0;
    *(uint8_t*)0x7fff001ffea1 = 0x0;
    *(uint128_t*)0x7fff001ffea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffebf = 0x0;
    *(uint8_t*)0x7fff001ffebe = 0x0;
    *(uint8_t*)0x7fff001ffebd = 0x0;
    *(uint8_t*)0x7fff001ffebc = 0x0;
    *(uint8_t*)0x7fff001ffebb = 0x0;
    *(uint8_t*)0x7fff001ffeba = 0x0;
    *(uint8_t*)0x7fff001ffeb9 = 0x0;
    *(uint8_t*)0x7fff001ffeb8 = 0x0;
    *(uint8_t*)0x7fff001ffeb7 = 0x0;
    *(uint8_t*)0x7fff001ffeb6 = 0x0;
    *(uint8_t*)0x7fff001ffeb5 = 0x0;
    *(uint8_t*)0x7fff001ffeb4 = 0x0;
    *(uint8_t*)0x7fff001ffeb3 = 0x0;
    *(uint8_t*)0x7fff001ffeb2 = 0x0;
    *(uint8_t*)0x7fff001ffeb1 = 0x0;
    *(uint128_t*)0x7fff001ffeb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffecf = 0x0;
    *(uint8_t*)0x7fff001ffece = 0x0;
    *(uint8_t*)0x7fff001ffecd = 0x0;
    *(uint8_t*)0x7fff001ffecc = 0x0;
    *(uint8_t*)0x7fff001ffecb = 0x0;
    *(uint8_t*)0x7fff001ffeca = 0x0;
    *(uint8_t*)0x7fff001ffec9 = 0x0;
    *(uint8_t*)0x7fff001ffec8 = 0x0;
    *(uint8_t*)0x7fff001ffec7 = 0x0;
    *(uint8_t*)0x7fff001ffec6 = 0x0;
    *(uint8_t*)0x7fff001ffec5 = 0x0;
    *(uint8_t*)0x7fff001ffec4 = 0x0;
    *(uint8_t*)0x7fff001ffec3 = 0x0;
    *(uint8_t*)0x7fff001ffec2 = 0x0;
    *(uint8_t*)0x7fff001ffec1 = 0x0;
    *(uint128_t*)0x7fff001ffec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffedf = 0x0;
    *(uint8_t*)0x7fff001ffede = 0x0;
    *(uint8_t*)0x7fff001ffedd = 0x0;
    *(uint8_t*)0x7fff001ffedc = 0x0;
    *(uint8_t*)0x7fff001ffedb = 0x0;
    *(uint8_t*)0x7fff001ffeda = 0x0;
    *(uint8_t*)0x7fff001ffed9 = 0x0;
    *(uint8_t*)0x7fff001ffed8 = 0x0;
    *(uint8_t*)0x7fff001ffed7 = 0x0;
    *(uint8_t*)0x7fff001ffed6 = 0x0;
    *(uint8_t*)0x7fff001ffed5 = 0x0;
    *(uint8_t*)0x7fff001ffed4 = 0x0;
    *(uint8_t*)0x7fff001ffed3 = 0x0;
    *(uint8_t*)0x7fff001ffed2 = 0x0;
    *(uint8_t*)0x7fff001ffed1 = 0x0;
    *(uint128_t*)0x7fff001ffed0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffeef = 0x0;
    *(uint8_t*)0x7fff001ffeee = 0x0;
    *(uint8_t*)0x7fff001ffeed = 0x0;
    *(uint8_t*)0x7fff001ffeec = 0x0;
    *(uint8_t*)0x7fff001ffeeb = 0x0;
    *(uint8_t*)0x7fff001ffeea = 0x0;
    *(uint8_t*)0x7fff001ffee9 = 0x0;
    *(uint8_t*)0x7fff001ffee8 = 0x0;
    *(uint8_t*)0x7fff001ffee7 = 0x0;
    *(uint8_t*)0x7fff001ffee6 = 0x0;
    *(uint8_t*)0x7fff001ffee5 = 0x0;
    *(uint8_t*)0x7fff001ffee4 = 0x0;
    *(uint8_t*)0x7fff001ffee3 = 0x0;
    *(uint8_t*)0x7fff001ffee2 = 0x0;
    *(uint8_t*)0x7fff001ffee1 = 0x0;
    *(uint128_t*)0x7fff001ffee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t284;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffeff = 0x0;
    *(uint8_t*)0x7fff001ffefe = 0x0;
    *(uint8_t*)0x7fff001ffefd = 0x0;
    *(uint8_t*)0x7fff001ffefc = 0x0;
    *(uint8_t*)0x7fff001ffefb = 0x0;
    *(uint8_t*)0x7fff001ffefa = 0x0;
    *(uint8_t*)0x7fff001ffef9 = 0x0;
    *(uint8_t*)0x7fff001ffef8 = 0x0;
    *(uint8_t*)0x7fff001ffef7 = 0x0;
    *(uint8_t*)0x7fff001ffef6 = 0x0;
    *(uint8_t*)0x7fff001ffef5 = 0x0;
    *(uint8_t*)0x7fff001ffef4 = 0x0;
    *(uint8_t*)0x7fff001ffef3 = 0x0;
    *(uint8_t*)0x7fff001ffef2 = 0x0;
    *(uint8_t*)0x7fff001ffef1 = 0x0;
    *(uint128_t*)0x7fff001ffef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff0f = 0x0;
    *(uint8_t*)0x7fff001fff0e = 0x0;
    *(uint8_t*)0x7fff001fff0d = 0x0;
    *(uint8_t*)0x7fff001fff0c = 0x0;
    *(uint8_t*)0x7fff001fff0b = 0x0;
    *(uint8_t*)0x7fff001fff0a = 0x0;
    *(uint8_t*)0x7fff001fff09 = 0x0;
    *(uint8_t*)0x7fff001fff08 = 0x0;
    *(uint8_t*)0x7fff001fff07 = 0x0;
    *(uint8_t*)0x7fff001fff06 = 0x0;
    *(uint8_t*)0x7fff001fff05 = 0x0;
    *(uint8_t*)0x7fff001fff04 = 0x0;
    *(uint8_t*)0x7fff001fff03 = 0x0;
    *(uint8_t*)0x7fff001fff02 = 0x0;
    *(uint8_t*)0x7fff001fff01 = 0x0;
    *(uint128_t*)0x7fff001fff00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff1f = 0x0;
    *(uint8_t*)0x7fff001fff1e = 0x0;
    *(uint8_t*)0x7fff001fff1d = 0x0;
    *(uint8_t*)0x7fff001fff1c = 0x0;
    *(uint8_t*)0x7fff001fff1b = 0x0;
    *(uint8_t*)0x7fff001fff1a = 0x0;
    *(uint8_t*)0x7fff001fff19 = 0x0;
    *(uint8_t*)0x7fff001fff18 = 0x0;
    *(uint8_t*)0x7fff001fff17 = 0x0;
    *(uint8_t*)0x7fff001fff16 = 0x0;
    *(uint8_t*)0x7fff001fff15 = 0x0;
    *(uint8_t*)0x7fff001fff14 = 0x0;
    *(uint8_t*)0x7fff001fff13 = 0x0;
    *(uint8_t*)0x7fff001fff12 = 0x0;
    *(uint8_t*)0x7fff001fff11 = 0x0;
    *(uint128_t*)0x7fff001fff10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fff2f = 0x0;
    *(uint8_t*)0x7fff001fff2e = 0x0;
    *(uint8_t*)0x7fff001fff2d = 0x0;
    *(uint8_t*)0x7fff001fff2c = 0x0;
    *(uint8_t*)0x7fff001fff2b = 0x0;
    *(uint8_t*)0x7fff001fff2a = 0x0;
    *(uint8_t*)0x7fff001fff29 = 0x0;
    *(uint8_t*)0x7fff001fff28 = 0x0;
    *(uint8_t*)0x7fff001fff27 = 0x0;
    *(uint8_t*)0x7fff001fff26 = 0x0;
    *(uint8_t*)0x7fff001fff25 = 0x0;
    *(uint8_t*)0x7fff001fff24 = 0x0;
    *(uint8_t*)0x7fff001fff23 = 0x0;
    *(uint8_t*)0x7fff001fff22 = 0x0;
    *(uint8_t*)0x7fff001fff21 = 0x0;
    *(uint128_t*)0x7fff001fff20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fff3f = 0x0;
    *(uint8_t*)0x7fff001fff3e = 0x0;
    *(uint8_t*)0x7fff001fff3d = 0x0;
    *(uint8_t*)0x7fff001fff3c = 0x0;
    *(uint8_t*)0x7fff001fff3b = 0x0;
    *(uint8_t*)0x7fff001fff3a = 0x0;
    *(uint8_t*)0x7fff001fff39 = 0x0;
    *(uint8_t*)0x7fff001fff38 = 0x0;
    *(uint8_t*)0x7fff001fff37 = 0x0;
    *(uint8_t*)0x7fff001fff36 = 0x0;
    *(uint8_t*)0x7fff001fff35 = 0x0;
    *(uint8_t*)0x7fff001fff34 = 0x0;
    *(uint8_t*)0x7fff001fff33 = 0x0;
    *(uint8_t*)0x7fff001fff32 = 0x0;
    *(uint8_t*)0x7fff001fff31 = 0x0;
    *(uint128_t*)0x7fff001fff30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fff4f = 0x0;
    *(uint8_t*)0x7fff001fff4e = 0x0;
    *(uint8_t*)0x7fff001fff4d = 0x0;
    *(uint8_t*)0x7fff001fff4c = 0x0;
    *(uint8_t*)0x7fff001fff4b = 0x0;
    *(uint8_t*)0x7fff001fff4a = 0x0;
    *(uint8_t*)0x7fff001fff49 = 0x0;
    *(uint8_t*)0x7fff001fff48 = 0x0;
    *(uint8_t*)0x7fff001fff47 = 0x0;
    *(uint8_t*)0x7fff001fff46 = 0x0;
    *(uint8_t*)0x7fff001fff45 = 0x0;
    *(uint8_t*)0x7fff001fff44 = 0x0;
    *(uint8_t*)0x7fff001fff43 = 0x0;
    *(uint8_t*)0x7fff001fff42 = 0x0;
    *(uint8_t*)0x7fff001fff41 = 0x0;
    *(uint128_t*)0x7fff001fff40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fff5f = 0x0;
    *(uint8_t*)0x7fff001fff5e = 0x0;
    *(uint8_t*)0x7fff001fff5d = 0x0;
    *(uint8_t*)0x7fff001fff5c = 0x0;
    *(uint8_t*)0x7fff001fff5b = 0x0;
    *(uint8_t*)0x7fff001fff5a = 0x0;
    *(uint8_t*)0x7fff001fff59 = 0x0;
    *(uint8_t*)0x7fff001fff58 = 0x0;
    *(uint8_t*)0x7fff001fff57 = 0x0;
    *(uint8_t*)0x7fff001fff56 = 0x0;
    *(uint8_t*)0x7fff001fff55 = 0x0;
    *(uint8_t*)0x7fff001fff54 = 0x0;
    *(uint8_t*)0x7fff001fff53 = 0x0;
    *(uint8_t*)0x7fff001fff52 = 0x0;
    *(uint8_t*)0x7fff001fff51 = 0x0;
    *(uint128_t*)0x7fff001fff50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fff6f = 0x0;
    *(uint8_t*)0x7fff001fff6e = 0x0;
    *(uint8_t*)0x7fff001fff6d = 0x0;
    *(uint8_t*)0x7fff001fff6c = 0x0;
    *(uint8_t*)0x7fff001fff6b = 0x0;
    *(uint8_t*)0x7fff001fff6a = 0x0;
    *(uint8_t*)0x7fff001fff69 = 0x0;
    *(uint8_t*)0x7fff001fff68 = 0x0;
    *(uint8_t*)0x7fff001fff67 = 0x0;
    *(uint8_t*)0x7fff001fff66 = 0x0;
    *(uint8_t*)0x7fff001fff65 = 0x0;
    *(uint8_t*)0x7fff001fff64 = 0x0;
    *(uint8_t*)0x7fff001fff63 = 0x0;
    *(uint8_t*)0x7fff001fff62 = 0x0;
    *(uint8_t*)0x7fff001fff61 = 0x0;
    *(uint128_t*)0x7fff001fff60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t285;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fff7f = 0x0;
    *(uint8_t*)0x7fff001fff7e = 0x0;
    *(uint8_t*)0x7fff001fff7d = 0x0;
    *(uint8_t*)0x7fff001fff7c = 0x0;
    *(uint8_t*)0x7fff001fff7b = 0x0;
    *(uint8_t*)0x7fff001fff7a = 0x0;
    *(uint8_t*)0x7fff001fff79 = 0x0;
    *(uint8_t*)0x7fff001fff78 = 0x0;
    *(uint8_t*)0x7fff001fff77 = 0x0;
    *(uint8_t*)0x7fff001fff76 = 0x0;
    *(uint8_t*)0x7fff001fff75 = 0x0;
    *(uint8_t*)0x7fff001fff74 = 0x0;
    *(uint8_t*)0x7fff001fff73 = 0x0;
    *(uint8_t*)0x7fff001fff72 = 0x0;
    *(uint8_t*)0x7fff001fff71 = 0x0;
    *(uint128_t*)0x7fff001fff70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff8f = 0x0;
    *(uint8_t*)0x7fff001fff8e = 0x0;
    *(uint8_t*)0x7fff001fff8d = 0x0;
    *(uint8_t*)0x7fff001fff8c = 0x0;
    *(uint8_t*)0x7fff001fff8b = 0x0;
    *(uint8_t*)0x7fff001fff8a = 0x0;
    *(uint8_t*)0x7fff001fff89 = 0x0;
    *(uint8_t*)0x7fff001fff88 = 0x0;
    *(uint8_t*)0x7fff001fff87 = 0x0;
    *(uint8_t*)0x7fff001fff86 = 0x0;
    *(uint8_t*)0x7fff001fff85 = 0x0;
    *(uint8_t*)0x7fff001fff84 = 0x0;
    *(uint8_t*)0x7fff001fff83 = 0x0;
    *(uint8_t*)0x7fff001fff82 = 0x0;
    *(uint8_t*)0x7fff001fff81 = 0x0;
    *(uint128_t*)0x7fff001fff80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff9f = 0x0;
    *(uint8_t*)0x7fff001fff9e = 0x0;
    *(uint8_t*)0x7fff001fff9d = 0x0;
    *(uint8_t*)0x7fff001fff9c = 0x0;
    *(uint8_t*)0x7fff001fff9b = 0x0;
    *(uint8_t*)0x7fff001fff9a = 0x0;
    *(uint8_t*)0x7fff001fff99 = 0x0;
    *(uint8_t*)0x7fff001fff98 = 0x0;
    *(uint8_t*)0x7fff001fff97 = 0x0;
    *(uint8_t*)0x7fff001fff96 = 0x0;
    *(uint8_t*)0x7fff001fff95 = 0x0;
    *(uint8_t*)0x7fff001fff94 = 0x0;
    *(uint8_t*)0x7fff001fff93 = 0x0;
    *(uint8_t*)0x7fff001fff92 = 0x0;
    *(uint8_t*)0x7fff001fff91 = 0x0;
    *(uint128_t*)0x7fff001fff90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fffaf = 0x0;
    *(uint8_t*)0x7fff001fffae = 0x0;
    *(uint8_t*)0x7fff001fffad = 0x0;
    *(uint8_t*)0x7fff001fffac = 0x0;
    *(uint8_t*)0x7fff001fffab = 0x0;
    *(uint8_t*)0x7fff001fffaa = 0x0;
    *(uint8_t*)0x7fff001fffa9 = 0x0;
    *(uint8_t*)0x7fff001fffa8 = 0x0;
    *(uint8_t*)0x7fff001fffa7 = 0x0;
    *(uint8_t*)0x7fff001fffa6 = 0x0;
    *(uint8_t*)0x7fff001fffa5 = 0x0;
    *(uint8_t*)0x7fff001fffa4 = 0x0;
    *(uint8_t*)0x7fff001fffa3 = 0x0;
    *(uint8_t*)0x7fff001fffa2 = 0x0;
    *(uint8_t*)0x7fff001fffa1 = 0x0;
    *(uint128_t*)0x7fff001fffa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fffbf = 0x0;
    *(uint8_t*)0x7fff001fffbe = 0x0;
    *(uint8_t*)0x7fff001fffbd = 0x0;
    *(uint8_t*)0x7fff001fffbc = 0x0;
    *(uint8_t*)0x7fff001fffbb = 0x0;
    *(uint8_t*)0x7fff001fffba = 0x0;
    *(uint8_t*)0x7fff001fffb9 = 0x0;
    *(uint8_t*)0x7fff001fffb8 = 0x0;
    *(uint8_t*)0x7fff001fffb7 = 0x0;
    *(uint8_t*)0x7fff001fffb6 = 0x0;
    *(uint8_t*)0x7fff001fffb5 = 0x0;
    *(uint8_t*)0x7fff001fffb4 = 0x0;
    *(uint8_t*)0x7fff001fffb3 = 0x0;
    *(uint8_t*)0x7fff001fffb2 = 0x0;
    *(uint8_t*)0x7fff001fffb1 = 0x0;
    *(uint128_t*)0x7fff001fffb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fffcf = 0x0;
    *(uint8_t*)0x7fff001fffce = 0x0;
    *(uint8_t*)0x7fff001fffcd = 0x0;
    *(uint8_t*)0x7fff001fffcc = 0x0;
    *(uint8_t*)0x7fff001fffcb = 0x0;
    *(uint8_t*)0x7fff001fffca = 0x0;
    *(uint8_t*)0x7fff001fffc9 = 0x0;
    *(uint8_t*)0x7fff001fffc8 = 0x0;
    *(uint8_t*)0x7fff001fffc7 = 0x0;
    *(uint8_t*)0x7fff001fffc6 = 0x0;
    *(uint8_t*)0x7fff001fffc5 = 0x0;
    *(uint8_t*)0x7fff001fffc4 = 0x0;
    *(uint8_t*)0x7fff001fffc3 = 0x0;
    *(uint8_t*)0x7fff001fffc2 = 0x0;
    *(uint8_t*)0x7fff001fffc1 = 0x0;
    *(uint128_t*)0x7fff001fffc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fffdf = 0x0;
    *(uint8_t*)0x7fff001fffde = 0x0;
    *(uint8_t*)0x7fff001fffdd = 0x0;
    *(uint8_t*)0x7fff001fffdc = 0x0;
    *(uint8_t*)0x7fff001fffdb = 0x0;
    *(uint8_t*)0x7fff001fffda = 0x0;
    *(uint8_t*)0x7fff001fffd9 = 0x0;
    *(uint8_t*)0x7fff001fffd8 = 0x0;
    *(uint8_t*)0x7fff001fffd7 = 0x0;
    *(uint8_t*)0x7fff001fffd6 = 0x0;
    *(uint8_t*)0x7fff001fffd5 = 0x0;
    *(uint8_t*)0x7fff001fffd4 = 0x0;
    *(uint8_t*)0x7fff001fffd3 = 0x0;
    *(uint8_t*)0x7fff001fffd2 = 0x0;
    *(uint8_t*)0x7fff001fffd1 = 0x0;
    *(uint128_t*)0x7fff001fffd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fffef = 0x0;
    *(uint8_t*)0x7fff001fffee = 0x0;
    *(uint8_t*)0x7fff001fffed = 0x0;
    *(uint8_t*)0x7fff001fffec = 0x0;
    *(uint8_t*)0x7fff001fffeb = 0x0;
    *(uint8_t*)0x7fff001fffea = 0x0;
    *(uint8_t*)0x7fff001fffe9 = 0x0;
    *(uint8_t*)0x7fff001fffe8 = 0x0;
    *(uint8_t*)0x7fff001fffe7 = 0x0;
    *(uint8_t*)0x7fff001fffe6 = 0x0;
    *(uint8_t*)0x7fff001fffe5 = 0x0;
    *(uint8_t*)0x7fff001fffe4 = 0x0;
    *(uint8_t*)0x7fff001fffe3 = 0x0;
    *(uint8_t*)0x7fff001fffe2 = 0x0;
    *(uint8_t*)0x7fff001fffe1 = 0x0;
    *(uint128_t*)0x7fff001fffe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t286;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fffff = 0x0;
    *(uint8_t*)0x7fff001ffffe = 0x0;
    *(uint8_t*)0x7fff001ffffd = 0x0;
    *(uint8_t*)0x7fff001ffffc = 0x0;
    *(uint8_t*)0x7fff001ffffb = 0x0;
    *(uint8_t*)0x7fff001ffffa = 0x0;
    *(uint8_t*)0x7fff001ffff9 = 0x0;
    *(uint8_t*)0x7fff001ffff8 = 0x0;
    *(uint8_t*)0x7fff001ffff7 = 0x0;
    *(uint8_t*)0x7fff001ffff6 = 0x0;
    *(uint8_t*)0x7fff001ffff5 = 0x0;
    *(uint8_t*)0x7fff001ffff4 = 0x0;
    *(uint8_t*)0x7fff001ffff3 = 0x0;
    *(uint8_t*)0x7fff001ffff2 = 0x0;
    *(uint8_t*)0x7fff001ffff1 = 0x0;
    *(uint128_t*)0x7fff001ffff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020000f = 0x0;
    *(uint8_t*)0x7fff0020000e = 0x0;
    *(uint8_t*)0x7fff0020000d = 0x0;
    *(uint8_t*)0x7fff0020000c = 0x0;
    *(uint8_t*)0x7fff0020000b = 0x0;
    *(uint8_t*)0x7fff0020000a = 0x0;
    *(uint8_t*)0x7fff00200009 = 0x0;
    *(uint8_t*)0x7fff00200008 = 0x0;
    *(uint8_t*)0x7fff00200007 = 0x0;
    *(uint8_t*)0x7fff00200006 = 0x0;
    *(uint8_t*)0x7fff00200005 = 0x0;
    *(uint8_t*)0x7fff00200004 = 0x0;
    *(uint8_t*)0x7fff00200003 = 0x0;
    *(uint8_t*)0x7fff00200002 = 0x0;
    *(uint8_t*)0x7fff00200001 = 0x0;
    *(uint128_t*)0x7fff00200000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020001f = 0x0;
    *(uint8_t*)0x7fff0020001e = 0x0;
    *(uint8_t*)0x7fff0020001d = 0x0;
    *(uint8_t*)0x7fff0020001c = 0x0;
    *(uint8_t*)0x7fff0020001b = 0x0;
    *(uint8_t*)0x7fff0020001a = 0x0;
    *(uint8_t*)0x7fff00200019 = 0x0;
    *(uint8_t*)0x7fff00200018 = 0x0;
    *(uint8_t*)0x7fff00200017 = 0x0;
    *(uint8_t*)0x7fff00200016 = 0x0;
    *(uint8_t*)0x7fff00200015 = 0x0;
    *(uint8_t*)0x7fff00200014 = 0x0;
    *(uint8_t*)0x7fff00200013 = 0x0;
    *(uint8_t*)0x7fff00200012 = 0x0;
    *(uint8_t*)0x7fff00200011 = 0x0;
    *(uint128_t*)0x7fff00200010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020002f = 0x0;
    *(uint8_t*)0x7fff0020002e = 0x0;
    *(uint8_t*)0x7fff0020002d = 0x0;
    *(uint8_t*)0x7fff0020002c = 0x0;
    *(uint8_t*)0x7fff0020002b = 0x0;
    *(uint8_t*)0x7fff0020002a = 0x0;
    *(uint8_t*)0x7fff00200029 = 0x0;
    *(uint8_t*)0x7fff00200028 = 0x0;
    *(uint8_t*)0x7fff00200027 = 0x0;
    *(uint8_t*)0x7fff00200026 = 0x0;
    *(uint8_t*)0x7fff00200025 = 0x0;
    *(uint8_t*)0x7fff00200024 = 0x0;
    *(uint8_t*)0x7fff00200023 = 0x0;
    *(uint8_t*)0x7fff00200022 = 0x0;
    *(uint8_t*)0x7fff00200021 = 0x0;
    *(uint128_t*)0x7fff00200020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020003f = 0x0;
    *(uint8_t*)0x7fff0020003e = 0x0;
    *(uint8_t*)0x7fff0020003d = 0x0;
    *(uint8_t*)0x7fff0020003c = 0x0;
    *(uint8_t*)0x7fff0020003b = 0x0;
    *(uint8_t*)0x7fff0020003a = 0x0;
    *(uint8_t*)0x7fff00200039 = 0x0;
    *(uint8_t*)0x7fff00200038 = 0x0;
    *(uint8_t*)0x7fff00200037 = 0x0;
    *(uint8_t*)0x7fff00200036 = 0x0;
    *(uint8_t*)0x7fff00200035 = 0x0;
    *(uint8_t*)0x7fff00200034 = 0x0;
    *(uint8_t*)0x7fff00200033 = 0x0;
    *(uint8_t*)0x7fff00200032 = 0x0;
    *(uint8_t*)0x7fff00200031 = 0x0;
    *(uint128_t*)0x7fff00200030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020004f = 0x0;
    *(uint8_t*)0x7fff0020004e = 0x0;
    *(uint8_t*)0x7fff0020004d = 0x0;
    *(uint8_t*)0x7fff0020004c = 0x0;
    *(uint8_t*)0x7fff0020004b = 0x0;
    *(uint8_t*)0x7fff0020004a = 0x0;
    *(uint8_t*)0x7fff00200049 = 0x0;
    *(uint8_t*)0x7fff00200048 = 0x0;
    *(uint8_t*)0x7fff00200047 = 0x0;
    *(uint8_t*)0x7fff00200046 = 0x0;
    *(uint8_t*)0x7fff00200045 = 0x0;
    *(uint8_t*)0x7fff00200044 = 0x0;
    *(uint8_t*)0x7fff00200043 = 0x0;
    *(uint8_t*)0x7fff00200042 = 0x0;
    *(uint8_t*)0x7fff00200041 = 0x0;
    *(uint128_t*)0x7fff00200040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020005f = 0x0;
    *(uint8_t*)0x7fff0020005e = 0x0;
    *(uint8_t*)0x7fff0020005d = 0x0;
    *(uint8_t*)0x7fff0020005c = 0x0;
    *(uint8_t*)0x7fff0020005b = 0x0;
    *(uint8_t*)0x7fff0020005a = 0x0;
    *(uint8_t*)0x7fff00200059 = 0x0;
    *(uint8_t*)0x7fff00200058 = 0x0;
    *(uint8_t*)0x7fff00200057 = 0x0;
    *(uint8_t*)0x7fff00200056 = 0x0;
    *(uint8_t*)0x7fff00200055 = 0x0;
    *(uint8_t*)0x7fff00200054 = 0x0;
    *(uint8_t*)0x7fff00200053 = 0x0;
    *(uint8_t*)0x7fff00200052 = 0x0;
    *(uint8_t*)0x7fff00200051 = 0x0;
    *(uint128_t*)0x7fff00200050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020006f = 0x0;
    *(uint8_t*)0x7fff0020006e = 0x0;
    *(uint8_t*)0x7fff0020006d = 0x0;
    *(uint8_t*)0x7fff0020006c = 0x0;
    *(uint8_t*)0x7fff0020006b = 0x0;
    *(uint8_t*)0x7fff0020006a = 0x0;
    *(uint8_t*)0x7fff00200069 = 0x0;
    *(uint8_t*)0x7fff00200068 = 0x0;
    *(uint8_t*)0x7fff00200067 = 0x0;
    *(uint8_t*)0x7fff00200066 = 0x0;
    *(uint8_t*)0x7fff00200065 = 0x0;
    *(uint8_t*)0x7fff00200064 = 0x0;
    *(uint8_t*)0x7fff00200063 = 0x0;
    *(uint8_t*)0x7fff00200062 = 0x0;
    *(uint8_t*)0x7fff00200061 = 0x0;
    *(uint128_t*)0x7fff00200060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t287;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020007f = 0x0;
    *(uint8_t*)0x7fff0020007e = 0x0;
    *(uint8_t*)0x7fff0020007d = 0x0;
    *(uint8_t*)0x7fff0020007c = 0x0;
    *(uint8_t*)0x7fff0020007b = 0x0;
    *(uint8_t*)0x7fff0020007a = 0x0;
    *(uint8_t*)0x7fff00200079 = 0x0;
    *(uint8_t*)0x7fff00200078 = 0x0;
    *(uint8_t*)0x7fff00200077 = 0x0;
    *(uint8_t*)0x7fff00200076 = 0x0;
    *(uint8_t*)0x7fff00200075 = 0x0;
    *(uint8_t*)0x7fff00200074 = 0x0;
    *(uint8_t*)0x7fff00200073 = 0x0;
    *(uint8_t*)0x7fff00200072 = 0x0;
    *(uint8_t*)0x7fff00200071 = 0x0;
    *(uint128_t*)0x7fff00200070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020008f = 0x0;
    *(uint8_t*)0x7fff0020008e = 0x0;
    *(uint8_t*)0x7fff0020008d = 0x0;
    *(uint8_t*)0x7fff0020008c = 0x0;
    *(uint8_t*)0x7fff0020008b = 0x0;
    *(uint8_t*)0x7fff0020008a = 0x0;
    *(uint8_t*)0x7fff00200089 = 0x0;
    *(uint8_t*)0x7fff00200088 = 0x0;
    *(uint8_t*)0x7fff00200087 = 0x0;
    *(uint8_t*)0x7fff00200086 = 0x0;
    *(uint8_t*)0x7fff00200085 = 0x0;
    *(uint8_t*)0x7fff00200084 = 0x0;
    *(uint8_t*)0x7fff00200083 = 0x0;
    *(uint8_t*)0x7fff00200082 = 0x0;
    *(uint8_t*)0x7fff00200081 = 0x0;
    *(uint128_t*)0x7fff00200080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020009f = 0x0;
    *(uint8_t*)0x7fff0020009e = 0x0;
    *(uint8_t*)0x7fff0020009d = 0x0;
    *(uint8_t*)0x7fff0020009c = 0x0;
    *(uint8_t*)0x7fff0020009b = 0x0;
    *(uint8_t*)0x7fff0020009a = 0x0;
    *(uint8_t*)0x7fff00200099 = 0x0;
    *(uint8_t*)0x7fff00200098 = 0x0;
    *(uint8_t*)0x7fff00200097 = 0x0;
    *(uint8_t*)0x7fff00200096 = 0x0;
    *(uint8_t*)0x7fff00200095 = 0x0;
    *(uint8_t*)0x7fff00200094 = 0x0;
    *(uint8_t*)0x7fff00200093 = 0x0;
    *(uint8_t*)0x7fff00200092 = 0x0;
    *(uint8_t*)0x7fff00200091 = 0x0;
    *(uint128_t*)0x7fff00200090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002000af = 0x0;
    *(uint8_t*)0x7fff002000ae = 0x0;
    *(uint8_t*)0x7fff002000ad = 0x0;
    *(uint8_t*)0x7fff002000ac = 0x0;
    *(uint8_t*)0x7fff002000ab = 0x0;
    *(uint8_t*)0x7fff002000aa = 0x0;
    *(uint8_t*)0x7fff002000a9 = 0x0;
    *(uint8_t*)0x7fff002000a8 = 0x0;
    *(uint8_t*)0x7fff002000a7 = 0x0;
    *(uint8_t*)0x7fff002000a6 = 0x0;
    *(uint8_t*)0x7fff002000a5 = 0x0;
    *(uint8_t*)0x7fff002000a4 = 0x0;
    *(uint8_t*)0x7fff002000a3 = 0x0;
    *(uint8_t*)0x7fff002000a2 = 0x0;
    *(uint8_t*)0x7fff002000a1 = 0x0;
    *(uint128_t*)0x7fff002000a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002000bf = 0x0;
    *(uint8_t*)0x7fff002000be = 0x0;
    *(uint8_t*)0x7fff002000bd = 0x0;
    *(uint8_t*)0x7fff002000bc = 0x0;
    *(uint8_t*)0x7fff002000bb = 0x0;
    *(uint8_t*)0x7fff002000ba = 0x0;
    *(uint8_t*)0x7fff002000b9 = 0x0;
    *(uint8_t*)0x7fff002000b8 = 0x0;
    *(uint8_t*)0x7fff002000b7 = 0x0;
    *(uint8_t*)0x7fff002000b6 = 0x0;
    *(uint8_t*)0x7fff002000b5 = 0x0;
    *(uint8_t*)0x7fff002000b4 = 0x0;
    *(uint8_t*)0x7fff002000b3 = 0x0;
    *(uint8_t*)0x7fff002000b2 = 0x0;
    *(uint8_t*)0x7fff002000b1 = 0x0;
    *(uint128_t*)0x7fff002000b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002000cf = 0x0;
    *(uint8_t*)0x7fff002000ce = 0x0;
    *(uint8_t*)0x7fff002000cd = 0x0;
    *(uint8_t*)0x7fff002000cc = 0x0;
    *(uint8_t*)0x7fff002000cb = 0x0;
    *(uint8_t*)0x7fff002000ca = 0x0;
    *(uint8_t*)0x7fff002000c9 = 0x0;
    *(uint8_t*)0x7fff002000c8 = 0x0;
    *(uint8_t*)0x7fff002000c7 = 0x0;
    *(uint8_t*)0x7fff002000c6 = 0x0;
    *(uint8_t*)0x7fff002000c5 = 0x0;
    *(uint8_t*)0x7fff002000c4 = 0x0;
    *(uint8_t*)0x7fff002000c3 = 0x0;
    *(uint8_t*)0x7fff002000c2 = 0x0;
    *(uint8_t*)0x7fff002000c1 = 0x0;
    *(uint128_t*)0x7fff002000c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002000df = 0x0;
    *(uint8_t*)0x7fff002000de = 0x0;
    *(uint8_t*)0x7fff002000dd = 0x0;
    *(uint8_t*)0x7fff002000dc = 0x0;
    *(uint8_t*)0x7fff002000db = 0x0;
    *(uint8_t*)0x7fff002000da = 0x0;
    *(uint8_t*)0x7fff002000d9 = 0x0;
    *(uint8_t*)0x7fff002000d8 = 0x0;
    *(uint8_t*)0x7fff002000d7 = 0x0;
    *(uint8_t*)0x7fff002000d6 = 0x0;
    *(uint8_t*)0x7fff002000d5 = 0x0;
    *(uint8_t*)0x7fff002000d4 = 0x0;
    *(uint8_t*)0x7fff002000d3 = 0x0;
    *(uint8_t*)0x7fff002000d2 = 0x0;
    *(uint8_t*)0x7fff002000d1 = 0x0;
    *(uint128_t*)0x7fff002000d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002000ef = 0x0;
    *(uint8_t*)0x7fff002000ee = 0x0;
    *(uint8_t*)0x7fff002000ed = 0x0;
    *(uint8_t*)0x7fff002000ec = 0x0;
    *(uint8_t*)0x7fff002000eb = 0x0;
    *(uint8_t*)0x7fff002000ea = 0x0;
    *(uint8_t*)0x7fff002000e9 = 0x0;
    *(uint8_t*)0x7fff002000e8 = 0x0;
    *(uint8_t*)0x7fff002000e7 = 0x0;
    *(uint8_t*)0x7fff002000e6 = 0x0;
    *(uint8_t*)0x7fff002000e5 = 0x0;
    *(uint8_t*)0x7fff002000e4 = 0x0;
    *(uint8_t*)0x7fff002000e3 = 0x0;
    *(uint8_t*)0x7fff002000e2 = 0x0;
    *(uint8_t*)0x7fff002000e1 = 0x0;
    *(uint128_t*)0x7fff002000e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t288;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002000ff = 0x0;
    *(uint8_t*)0x7fff002000fe = 0x0;
    *(uint8_t*)0x7fff002000fd = 0x0;
    *(uint8_t*)0x7fff002000fc = 0x0;
    *(uint8_t*)0x7fff002000fb = 0x0;
    *(uint8_t*)0x7fff002000fa = 0x0;
    *(uint8_t*)0x7fff002000f9 = 0x0;
    *(uint8_t*)0x7fff002000f8 = 0x0;
    *(uint8_t*)0x7fff002000f7 = 0x0;
    *(uint8_t*)0x7fff002000f6 = 0x0;
    *(uint8_t*)0x7fff002000f5 = 0x0;
    *(uint8_t*)0x7fff002000f4 = 0x0;
    *(uint8_t*)0x7fff002000f3 = 0x0;
    *(uint8_t*)0x7fff002000f2 = 0x0;
    *(uint8_t*)0x7fff002000f1 = 0x0;
    *(uint128_t*)0x7fff002000f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020010f = 0x0;
    *(uint8_t*)0x7fff0020010e = 0x0;
    *(uint8_t*)0x7fff0020010d = 0x0;
    *(uint8_t*)0x7fff0020010c = 0x0;
    *(uint8_t*)0x7fff0020010b = 0x0;
    *(uint8_t*)0x7fff0020010a = 0x0;
    *(uint8_t*)0x7fff00200109 = 0x0;
    *(uint8_t*)0x7fff00200108 = 0x0;
    *(uint8_t*)0x7fff00200107 = 0x0;
    *(uint8_t*)0x7fff00200106 = 0x0;
    *(uint8_t*)0x7fff00200105 = 0x0;
    *(uint8_t*)0x7fff00200104 = 0x0;
    *(uint8_t*)0x7fff00200103 = 0x0;
    *(uint8_t*)0x7fff00200102 = 0x0;
    *(uint8_t*)0x7fff00200101 = 0x0;
    *(uint128_t*)0x7fff00200100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020011f = 0x0;
    *(uint8_t*)0x7fff0020011e = 0x0;
    *(uint8_t*)0x7fff0020011d = 0x0;
    *(uint8_t*)0x7fff0020011c = 0x0;
    *(uint8_t*)0x7fff0020011b = 0x0;
    *(uint8_t*)0x7fff0020011a = 0x0;
    *(uint8_t*)0x7fff00200119 = 0x0;
    *(uint8_t*)0x7fff00200118 = 0x0;
    *(uint8_t*)0x7fff00200117 = 0x0;
    *(uint8_t*)0x7fff00200116 = 0x0;
    *(uint8_t*)0x7fff00200115 = 0x0;
    *(uint8_t*)0x7fff00200114 = 0x0;
    *(uint8_t*)0x7fff00200113 = 0x0;
    *(uint8_t*)0x7fff00200112 = 0x0;
    *(uint8_t*)0x7fff00200111 = 0x0;
    *(uint128_t*)0x7fff00200110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020012f = 0x0;
    *(uint8_t*)0x7fff0020012e = 0x0;
    *(uint8_t*)0x7fff0020012d = 0x0;
    *(uint8_t*)0x7fff0020012c = 0x0;
    *(uint8_t*)0x7fff0020012b = 0x0;
    *(uint8_t*)0x7fff0020012a = 0x0;
    *(uint8_t*)0x7fff00200129 = 0x0;
    *(uint8_t*)0x7fff00200128 = 0x0;
    *(uint8_t*)0x7fff00200127 = 0x0;
    *(uint8_t*)0x7fff00200126 = 0x0;
    *(uint8_t*)0x7fff00200125 = 0x0;
    *(uint8_t*)0x7fff00200124 = 0x0;
    *(uint8_t*)0x7fff00200123 = 0x0;
    *(uint8_t*)0x7fff00200122 = 0x0;
    *(uint8_t*)0x7fff00200121 = 0x0;
    *(uint128_t*)0x7fff00200120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020013f = 0x0;
    *(uint8_t*)0x7fff0020013e = 0x0;
    *(uint8_t*)0x7fff0020013d = 0x0;
    *(uint8_t*)0x7fff0020013c = 0x0;
    *(uint8_t*)0x7fff0020013b = 0x0;
    *(uint8_t*)0x7fff0020013a = 0x0;
    *(uint8_t*)0x7fff00200139 = 0x0;
    *(uint8_t*)0x7fff00200138 = 0x0;
    *(uint8_t*)0x7fff00200137 = 0x0;
    *(uint8_t*)0x7fff00200136 = 0x0;
    *(uint8_t*)0x7fff00200135 = 0x0;
    *(uint8_t*)0x7fff00200134 = 0x0;
    *(uint8_t*)0x7fff00200133 = 0x0;
    *(uint8_t*)0x7fff00200132 = 0x0;
    *(uint8_t*)0x7fff00200131 = 0x0;
    *(uint128_t*)0x7fff00200130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020014f = 0x0;
    *(uint8_t*)0x7fff0020014e = 0x0;
    *(uint8_t*)0x7fff0020014d = 0x0;
    *(uint8_t*)0x7fff0020014c = 0x0;
    *(uint8_t*)0x7fff0020014b = 0x0;
    *(uint8_t*)0x7fff0020014a = 0x0;
    *(uint8_t*)0x7fff00200149 = 0x0;
    *(uint8_t*)0x7fff00200148 = 0x0;
    *(uint8_t*)0x7fff00200147 = 0x0;
    *(uint8_t*)0x7fff00200146 = 0x0;
    *(uint8_t*)0x7fff00200145 = 0x0;
    *(uint8_t*)0x7fff00200144 = 0x0;
    *(uint8_t*)0x7fff00200143 = 0x0;
    *(uint8_t*)0x7fff00200142 = 0x0;
    *(uint8_t*)0x7fff00200141 = 0x0;
    *(uint128_t*)0x7fff00200140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020015f = 0x0;
    *(uint8_t*)0x7fff0020015e = 0x0;
    *(uint8_t*)0x7fff0020015d = 0x0;
    *(uint8_t*)0x7fff0020015c = 0x0;
    *(uint8_t*)0x7fff0020015b = 0x0;
    *(uint8_t*)0x7fff0020015a = 0x0;
    *(uint8_t*)0x7fff00200159 = 0x0;
    *(uint8_t*)0x7fff00200158 = 0x0;
    *(uint8_t*)0x7fff00200157 = 0x0;
    *(uint8_t*)0x7fff00200156 = 0x0;
    *(uint8_t*)0x7fff00200155 = 0x0;
    *(uint8_t*)0x7fff00200154 = 0x0;
    *(uint8_t*)0x7fff00200153 = 0x0;
    *(uint8_t*)0x7fff00200152 = 0x0;
    *(uint8_t*)0x7fff00200151 = 0x0;
    *(uint128_t*)0x7fff00200150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020016f = 0x0;
    *(uint8_t*)0x7fff0020016e = 0x0;
    *(uint8_t*)0x7fff0020016d = 0x0;
    *(uint8_t*)0x7fff0020016c = 0x0;
    *(uint8_t*)0x7fff0020016b = 0x0;
    *(uint8_t*)0x7fff0020016a = 0x0;
    *(uint8_t*)0x7fff00200169 = 0x0;
    *(uint8_t*)0x7fff00200168 = 0x0;
    *(uint8_t*)0x7fff00200167 = 0x0;
    *(uint8_t*)0x7fff00200166 = 0x0;
    *(uint8_t*)0x7fff00200165 = 0x0;
    *(uint8_t*)0x7fff00200164 = 0x0;
    *(uint8_t*)0x7fff00200163 = 0x0;
    *(uint8_t*)0x7fff00200162 = 0x0;
    *(uint8_t*)0x7fff00200161 = 0x0;
    *(uint128_t*)0x7fff00200160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t289;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020017f = 0x0;
    *(uint8_t*)0x7fff0020017e = 0x0;
    *(uint8_t*)0x7fff0020017d = 0x0;
    *(uint8_t*)0x7fff0020017c = 0x0;
    *(uint8_t*)0x7fff0020017b = 0x0;
    *(uint8_t*)0x7fff0020017a = 0x0;
    *(uint8_t*)0x7fff00200179 = 0x0;
    *(uint8_t*)0x7fff00200178 = 0x0;
    *(uint8_t*)0x7fff00200177 = 0x0;
    *(uint8_t*)0x7fff00200176 = 0x0;
    *(uint8_t*)0x7fff00200175 = 0x0;
    *(uint8_t*)0x7fff00200174 = 0x0;
    *(uint8_t*)0x7fff00200173 = 0x0;
    *(uint8_t*)0x7fff00200172 = 0x0;
    *(uint8_t*)0x7fff00200171 = 0x0;
    *(uint128_t*)0x7fff00200170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020018f = 0x0;
    *(uint8_t*)0x7fff0020018e = 0x0;
    *(uint8_t*)0x7fff0020018d = 0x0;
    *(uint8_t*)0x7fff0020018c = 0x0;
    *(uint8_t*)0x7fff0020018b = 0x0;
    *(uint8_t*)0x7fff0020018a = 0x0;
    *(uint8_t*)0x7fff00200189 = 0x0;
    *(uint8_t*)0x7fff00200188 = 0x0;
    *(uint8_t*)0x7fff00200187 = 0x0;
    *(uint8_t*)0x7fff00200186 = 0x0;
    *(uint8_t*)0x7fff00200185 = 0x0;
    *(uint8_t*)0x7fff00200184 = 0x0;
    *(uint8_t*)0x7fff00200183 = 0x0;
    *(uint8_t*)0x7fff00200182 = 0x0;
    *(uint8_t*)0x7fff00200181 = 0x0;
    *(uint128_t*)0x7fff00200180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020019f = 0x0;
    *(uint8_t*)0x7fff0020019e = 0x0;
    *(uint8_t*)0x7fff0020019d = 0x0;
    *(uint8_t*)0x7fff0020019c = 0x0;
    *(uint8_t*)0x7fff0020019b = 0x0;
    *(uint8_t*)0x7fff0020019a = 0x0;
    *(uint8_t*)0x7fff00200199 = 0x0;
    *(uint8_t*)0x7fff00200198 = 0x0;
    *(uint8_t*)0x7fff00200197 = 0x0;
    *(uint8_t*)0x7fff00200196 = 0x0;
    *(uint8_t*)0x7fff00200195 = 0x0;
    *(uint8_t*)0x7fff00200194 = 0x0;
    *(uint8_t*)0x7fff00200193 = 0x0;
    *(uint8_t*)0x7fff00200192 = 0x0;
    *(uint8_t*)0x7fff00200191 = 0x0;
    *(uint128_t*)0x7fff00200190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002001af = 0x0;
    *(uint8_t*)0x7fff002001ae = 0x0;
    *(uint8_t*)0x7fff002001ad = 0x0;
    *(uint8_t*)0x7fff002001ac = 0x0;
    *(uint8_t*)0x7fff002001ab = 0x0;
    *(uint8_t*)0x7fff002001aa = 0x0;
    *(uint8_t*)0x7fff002001a9 = 0x0;
    *(uint8_t*)0x7fff002001a8 = 0x0;
    *(uint8_t*)0x7fff002001a7 = 0x0;
    *(uint8_t*)0x7fff002001a6 = 0x0;
    *(uint8_t*)0x7fff002001a5 = 0x0;
    *(uint8_t*)0x7fff002001a4 = 0x0;
    *(uint8_t*)0x7fff002001a3 = 0x0;
    *(uint8_t*)0x7fff002001a2 = 0x0;
    *(uint8_t*)0x7fff002001a1 = 0x0;
    *(uint128_t*)0x7fff002001a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002001bf = 0x0;
    *(uint8_t*)0x7fff002001be = 0x0;
    *(uint8_t*)0x7fff002001bd = 0x0;
    *(uint8_t*)0x7fff002001bc = 0x0;
    *(uint8_t*)0x7fff002001bb = 0x0;
    *(uint8_t*)0x7fff002001ba = 0x0;
    *(uint8_t*)0x7fff002001b9 = 0x0;
    *(uint8_t*)0x7fff002001b8 = 0x0;
    *(uint8_t*)0x7fff002001b7 = 0x0;
    *(uint8_t*)0x7fff002001b6 = 0x0;
    *(uint8_t*)0x7fff002001b5 = 0x0;
    *(uint8_t*)0x7fff002001b4 = 0x0;
    *(uint8_t*)0x7fff002001b3 = 0x0;
    *(uint8_t*)0x7fff002001b2 = 0x0;
    *(uint8_t*)0x7fff002001b1 = 0x0;
    *(uint128_t*)0x7fff002001b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002001cf = 0x0;
    *(uint8_t*)0x7fff002001ce = 0x0;
    *(uint8_t*)0x7fff002001cd = 0x0;
    *(uint8_t*)0x7fff002001cc = 0x0;
    *(uint8_t*)0x7fff002001cb = 0x0;
    *(uint8_t*)0x7fff002001ca = 0x0;
    *(uint8_t*)0x7fff002001c9 = 0x0;
    *(uint8_t*)0x7fff002001c8 = 0x0;
    *(uint8_t*)0x7fff002001c7 = 0x0;
    *(uint8_t*)0x7fff002001c6 = 0x0;
    *(uint8_t*)0x7fff002001c5 = 0x0;
    *(uint8_t*)0x7fff002001c4 = 0x0;
    *(uint8_t*)0x7fff002001c3 = 0x0;
    *(uint8_t*)0x7fff002001c2 = 0x0;
    *(uint8_t*)0x7fff002001c1 = 0x0;
    *(uint128_t*)0x7fff002001c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002001df = 0x0;
    *(uint8_t*)0x7fff002001de = 0x0;
    *(uint8_t*)0x7fff002001dd = 0x0;
    *(uint8_t*)0x7fff002001dc = 0x0;
    *(uint8_t*)0x7fff002001db = 0x0;
    *(uint8_t*)0x7fff002001da = 0x0;
    *(uint8_t*)0x7fff002001d9 = 0x0;
    *(uint8_t*)0x7fff002001d8 = 0x0;
    *(uint8_t*)0x7fff002001d7 = 0x0;
    *(uint8_t*)0x7fff002001d6 = 0x0;
    *(uint8_t*)0x7fff002001d5 = 0x0;
    *(uint8_t*)0x7fff002001d4 = 0x0;
    *(uint8_t*)0x7fff002001d3 = 0x0;
    *(uint8_t*)0x7fff002001d2 = 0x0;
    *(uint8_t*)0x7fff002001d1 = 0x0;
    *(uint128_t*)0x7fff002001d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002001ef = 0x0;
    *(uint8_t*)0x7fff002001ee = 0x0;
    *(uint8_t*)0x7fff002001ed = 0x0;
    *(uint8_t*)0x7fff002001ec = 0x0;
    *(uint8_t*)0x7fff002001eb = 0x0;
    *(uint8_t*)0x7fff002001ea = 0x0;
    *(uint8_t*)0x7fff002001e9 = 0x0;
    *(uint8_t*)0x7fff002001e8 = 0x0;
    *(uint8_t*)0x7fff002001e7 = 0x0;
    *(uint8_t*)0x7fff002001e6 = 0x0;
    *(uint8_t*)0x7fff002001e5 = 0x0;
    *(uint8_t*)0x7fff002001e4 = 0x0;
    *(uint8_t*)0x7fff002001e3 = 0x0;
    *(uint8_t*)0x7fff002001e2 = 0x0;
    *(uint8_t*)0x7fff002001e1 = 0x0;
    *(uint128_t*)0x7fff002001e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t290;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002001ff = 0x0;
    *(uint8_t*)0x7fff002001fe = 0x0;
    *(uint8_t*)0x7fff002001fd = 0x0;
    *(uint8_t*)0x7fff002001fc = 0x0;
    *(uint8_t*)0x7fff002001fb = 0x0;
    *(uint8_t*)0x7fff002001fa = 0x0;
    *(uint8_t*)0x7fff002001f9 = 0x0;
    *(uint8_t*)0x7fff002001f8 = 0x0;
    *(uint8_t*)0x7fff002001f7 = 0x0;
    *(uint8_t*)0x7fff002001f6 = 0x0;
    *(uint8_t*)0x7fff002001f5 = 0x0;
    *(uint8_t*)0x7fff002001f4 = 0x0;
    *(uint8_t*)0x7fff002001f3 = 0x0;
    *(uint8_t*)0x7fff002001f2 = 0x0;
    *(uint8_t*)0x7fff002001f1 = 0x0;
    *(uint128_t*)0x7fff002001f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020020f = 0x0;
    *(uint8_t*)0x7fff0020020e = 0x0;
    *(uint8_t*)0x7fff0020020d = 0x0;
    *(uint8_t*)0x7fff0020020c = 0x0;
    *(uint8_t*)0x7fff0020020b = 0x0;
    *(uint8_t*)0x7fff0020020a = 0x0;
    *(uint8_t*)0x7fff00200209 = 0x0;
    *(uint8_t*)0x7fff00200208 = 0x0;
    *(uint8_t*)0x7fff00200207 = 0x0;
    *(uint8_t*)0x7fff00200206 = 0x0;
    *(uint8_t*)0x7fff00200205 = 0x0;
    *(uint8_t*)0x7fff00200204 = 0x0;
    *(uint8_t*)0x7fff00200203 = 0x0;
    *(uint8_t*)0x7fff00200202 = 0x0;
    *(uint8_t*)0x7fff00200201 = 0x0;
    *(uint128_t*)0x7fff00200200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020021f = 0x0;
    *(uint8_t*)0x7fff0020021e = 0x0;
    *(uint8_t*)0x7fff0020021d = 0x0;
    *(uint8_t*)0x7fff0020021c = 0x0;
    *(uint8_t*)0x7fff0020021b = 0x0;
    *(uint8_t*)0x7fff0020021a = 0x0;
    *(uint8_t*)0x7fff00200219 = 0x0;
    *(uint8_t*)0x7fff00200218 = 0x0;
    *(uint8_t*)0x7fff00200217 = 0x0;
    *(uint8_t*)0x7fff00200216 = 0x0;
    *(uint8_t*)0x7fff00200215 = 0x0;
    *(uint8_t*)0x7fff00200214 = 0x0;
    *(uint8_t*)0x7fff00200213 = 0x0;
    *(uint8_t*)0x7fff00200212 = 0x0;
    *(uint8_t*)0x7fff00200211 = 0x0;
    *(uint128_t*)0x7fff00200210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020022f = 0x0;
    *(uint8_t*)0x7fff0020022e = 0x0;
    *(uint8_t*)0x7fff0020022d = 0x0;
    *(uint8_t*)0x7fff0020022c = 0x0;
    *(uint8_t*)0x7fff0020022b = 0x0;
    *(uint8_t*)0x7fff0020022a = 0x0;
    *(uint8_t*)0x7fff00200229 = 0x0;
    *(uint8_t*)0x7fff00200228 = 0x0;
    *(uint8_t*)0x7fff00200227 = 0x0;
    *(uint8_t*)0x7fff00200226 = 0x0;
    *(uint8_t*)0x7fff00200225 = 0x0;
    *(uint8_t*)0x7fff00200224 = 0x0;
    *(uint8_t*)0x7fff00200223 = 0x0;
    *(uint8_t*)0x7fff00200222 = 0x0;
    *(uint8_t*)0x7fff00200221 = 0x0;
    *(uint128_t*)0x7fff00200220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020023f = 0x0;
    *(uint8_t*)0x7fff0020023e = 0x0;
    *(uint8_t*)0x7fff0020023d = 0x0;
    *(uint8_t*)0x7fff0020023c = 0x0;
    *(uint8_t*)0x7fff0020023b = 0x0;
    *(uint8_t*)0x7fff0020023a = 0x0;
    *(uint8_t*)0x7fff00200239 = 0x0;
    *(uint8_t*)0x7fff00200238 = 0x0;
    *(uint8_t*)0x7fff00200237 = 0x0;
    *(uint8_t*)0x7fff00200236 = 0x0;
    *(uint8_t*)0x7fff00200235 = 0x0;
    *(uint8_t*)0x7fff00200234 = 0x0;
    *(uint8_t*)0x7fff00200233 = 0x0;
    *(uint8_t*)0x7fff00200232 = 0x0;
    *(uint8_t*)0x7fff00200231 = 0x0;
    *(uint128_t*)0x7fff00200230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020024f = 0x0;
    *(uint8_t*)0x7fff0020024e = 0x0;
    *(uint8_t*)0x7fff0020024d = 0x0;
    *(uint8_t*)0x7fff0020024c = 0x0;
    *(uint8_t*)0x7fff0020024b = 0x0;
    *(uint8_t*)0x7fff0020024a = 0x0;
    *(uint8_t*)0x7fff00200249 = 0x0;
    *(uint8_t*)0x7fff00200248 = 0x0;
    *(uint8_t*)0x7fff00200247 = 0x0;
    *(uint8_t*)0x7fff00200246 = 0x0;
    *(uint8_t*)0x7fff00200245 = 0x0;
    *(uint8_t*)0x7fff00200244 = 0x0;
    *(uint8_t*)0x7fff00200243 = 0x0;
    *(uint8_t*)0x7fff00200242 = 0x0;
    *(uint8_t*)0x7fff00200241 = 0x0;
    *(uint128_t*)0x7fff00200240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020025f = 0x0;
    *(uint8_t*)0x7fff0020025e = 0x0;
    *(uint8_t*)0x7fff0020025d = 0x0;
    *(uint8_t*)0x7fff0020025c = 0x0;
    *(uint8_t*)0x7fff0020025b = 0x0;
    *(uint8_t*)0x7fff0020025a = 0x0;
    *(uint8_t*)0x7fff00200259 = 0x0;
    *(uint8_t*)0x7fff00200258 = 0x0;
    *(uint8_t*)0x7fff00200257 = 0x0;
    *(uint8_t*)0x7fff00200256 = 0x0;
    *(uint8_t*)0x7fff00200255 = 0x0;
    *(uint8_t*)0x7fff00200254 = 0x0;
    *(uint8_t*)0x7fff00200253 = 0x0;
    *(uint8_t*)0x7fff00200252 = 0x0;
    *(uint8_t*)0x7fff00200251 = 0x0;
    *(uint128_t*)0x7fff00200250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020026f = 0x0;
    *(uint8_t*)0x7fff0020026e = 0x0;
    *(uint8_t*)0x7fff0020026d = 0x0;
    *(uint8_t*)0x7fff0020026c = 0x0;
    *(uint8_t*)0x7fff0020026b = 0x0;
    *(uint8_t*)0x7fff0020026a = 0x0;
    *(uint8_t*)0x7fff00200269 = 0x0;
    *(uint8_t*)0x7fff00200268 = 0x0;
    *(uint8_t*)0x7fff00200267 = 0x0;
    *(uint8_t*)0x7fff00200266 = 0x0;
    *(uint8_t*)0x7fff00200265 = 0x0;
    *(uint8_t*)0x7fff00200264 = 0x0;
    *(uint8_t*)0x7fff00200263 = 0x0;
    *(uint8_t*)0x7fff00200262 = 0x0;
    *(uint8_t*)0x7fff00200261 = 0x0;
    *(uint128_t*)0x7fff00200260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t291;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020027f = 0x0;
    *(uint8_t*)0x7fff0020027e = 0x0;
    *(uint8_t*)0x7fff0020027d = 0x0;
    *(uint8_t*)0x7fff0020027c = 0x0;
    *(uint8_t*)0x7fff0020027b = 0x0;
    *(uint8_t*)0x7fff0020027a = 0x0;
    *(uint8_t*)0x7fff00200279 = 0x0;
    *(uint8_t*)0x7fff00200278 = 0x0;
    *(uint8_t*)0x7fff00200277 = 0x0;
    *(uint8_t*)0x7fff00200276 = 0x0;
    *(uint8_t*)0x7fff00200275 = 0x0;
    *(uint8_t*)0x7fff00200274 = 0x0;
    *(uint8_t*)0x7fff00200273 = 0x0;
    *(uint8_t*)0x7fff00200272 = 0x0;
    *(uint8_t*)0x7fff00200271 = 0x0;
    *(uint128_t*)0x7fff00200270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020028f = 0x0;
    *(uint8_t*)0x7fff0020028e = 0x0;
    *(uint8_t*)0x7fff0020028d = 0x0;
    *(uint8_t*)0x7fff0020028c = 0x0;
    *(uint8_t*)0x7fff0020028b = 0x0;
    *(uint8_t*)0x7fff0020028a = 0x0;
    *(uint8_t*)0x7fff00200289 = 0x0;
    *(uint8_t*)0x7fff00200288 = 0x0;
    *(uint8_t*)0x7fff00200287 = 0x0;
    *(uint8_t*)0x7fff00200286 = 0x0;
    *(uint8_t*)0x7fff00200285 = 0x0;
    *(uint8_t*)0x7fff00200284 = 0x0;
    *(uint8_t*)0x7fff00200283 = 0x0;
    *(uint8_t*)0x7fff00200282 = 0x0;
    *(uint8_t*)0x7fff00200281 = 0x0;
    *(uint128_t*)0x7fff00200280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020029f = 0x0;
    *(uint8_t*)0x7fff0020029e = 0x0;
    *(uint8_t*)0x7fff0020029d = 0x0;
    *(uint8_t*)0x7fff0020029c = 0x0;
    *(uint8_t*)0x7fff0020029b = 0x0;
    *(uint8_t*)0x7fff0020029a = 0x0;
    *(uint8_t*)0x7fff00200299 = 0x0;
    *(uint8_t*)0x7fff00200298 = 0x0;
    *(uint8_t*)0x7fff00200297 = 0x0;
    *(uint8_t*)0x7fff00200296 = 0x0;
    *(uint8_t*)0x7fff00200295 = 0x0;
    *(uint8_t*)0x7fff00200294 = 0x0;
    *(uint8_t*)0x7fff00200293 = 0x0;
    *(uint8_t*)0x7fff00200292 = 0x0;
    *(uint8_t*)0x7fff00200291 = 0x0;
    *(uint128_t*)0x7fff00200290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002002af = 0x0;
    *(uint8_t*)0x7fff002002ae = 0x0;
    *(uint8_t*)0x7fff002002ad = 0x0;
    *(uint8_t*)0x7fff002002ac = 0x0;
    *(uint8_t*)0x7fff002002ab = 0x0;
    *(uint8_t*)0x7fff002002aa = 0x0;
    *(uint8_t*)0x7fff002002a9 = 0x0;
    *(uint8_t*)0x7fff002002a8 = 0x0;
    *(uint8_t*)0x7fff002002a7 = 0x0;
    *(uint8_t*)0x7fff002002a6 = 0x0;
    *(uint8_t*)0x7fff002002a5 = 0x0;
    *(uint8_t*)0x7fff002002a4 = 0x0;
    *(uint8_t*)0x7fff002002a3 = 0x0;
    *(uint8_t*)0x7fff002002a2 = 0x0;
    *(uint8_t*)0x7fff002002a1 = 0x0;
    *(uint128_t*)0x7fff002002a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002002bf = 0x0;
    *(uint8_t*)0x7fff002002be = 0x0;
    *(uint8_t*)0x7fff002002bd = 0x0;
    *(uint8_t*)0x7fff002002bc = 0x0;
    *(uint8_t*)0x7fff002002bb = 0x0;
    *(uint8_t*)0x7fff002002ba = 0x0;
    *(uint8_t*)0x7fff002002b9 = 0x0;
    *(uint8_t*)0x7fff002002b8 = 0x0;
    *(uint8_t*)0x7fff002002b7 = 0x0;
    *(uint8_t*)0x7fff002002b6 = 0x0;
    *(uint8_t*)0x7fff002002b5 = 0x0;
    *(uint8_t*)0x7fff002002b4 = 0x0;
    *(uint8_t*)0x7fff002002b3 = 0x0;
    *(uint8_t*)0x7fff002002b2 = 0x0;
    *(uint8_t*)0x7fff002002b1 = 0x0;
    *(uint128_t*)0x7fff002002b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002002cf = 0x0;
    *(uint8_t*)0x7fff002002ce = 0x0;
    *(uint8_t*)0x7fff002002cd = 0x0;
    *(uint8_t*)0x7fff002002cc = 0x0;
    *(uint8_t*)0x7fff002002cb = 0x0;
    *(uint8_t*)0x7fff002002ca = 0x0;
    *(uint8_t*)0x7fff002002c9 = 0x0;
    *(uint8_t*)0x7fff002002c8 = 0x0;
    *(uint8_t*)0x7fff002002c7 = 0x0;
    *(uint8_t*)0x7fff002002c6 = 0x0;
    *(uint8_t*)0x7fff002002c5 = 0x0;
    *(uint8_t*)0x7fff002002c4 = 0x0;
    *(uint8_t*)0x7fff002002c3 = 0x0;
    *(uint8_t*)0x7fff002002c2 = 0x0;
    *(uint8_t*)0x7fff002002c1 = 0x0;
    *(uint128_t*)0x7fff002002c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002002df = 0x0;
    *(uint8_t*)0x7fff002002de = 0x0;
    *(uint8_t*)0x7fff002002dd = 0x0;
    *(uint8_t*)0x7fff002002dc = 0x0;
    *(uint8_t*)0x7fff002002db = 0x0;
    *(uint8_t*)0x7fff002002da = 0x0;
    *(uint8_t*)0x7fff002002d9 = 0x0;
    *(uint8_t*)0x7fff002002d8 = 0x0;
    *(uint8_t*)0x7fff002002d7 = 0x0;
    *(uint8_t*)0x7fff002002d6 = 0x0;
    *(uint8_t*)0x7fff002002d5 = 0x0;
    *(uint8_t*)0x7fff002002d4 = 0x0;
    *(uint8_t*)0x7fff002002d3 = 0x0;
    *(uint8_t*)0x7fff002002d2 = 0x0;
    *(uint8_t*)0x7fff002002d1 = 0x0;
    *(uint128_t*)0x7fff002002d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002002ef = 0x0;
    *(uint8_t*)0x7fff002002ee = 0x0;
    *(uint8_t*)0x7fff002002ed = 0x0;
    *(uint8_t*)0x7fff002002ec = 0x0;
    *(uint8_t*)0x7fff002002eb = 0x0;
    *(uint8_t*)0x7fff002002ea = 0x0;
    *(uint8_t*)0x7fff002002e9 = 0x0;
    *(uint8_t*)0x7fff002002e8 = 0x0;
    *(uint8_t*)0x7fff002002e7 = 0x0;
    *(uint8_t*)0x7fff002002e6 = 0x0;
    *(uint8_t*)0x7fff002002e5 = 0x0;
    *(uint8_t*)0x7fff002002e4 = 0x0;
    *(uint8_t*)0x7fff002002e3 = 0x0;
    *(uint8_t*)0x7fff002002e2 = 0x0;
    *(uint8_t*)0x7fff002002e1 = 0x0;
    *(uint128_t*)0x7fff002002e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t292;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002002ff = 0x0;
    *(uint8_t*)0x7fff002002fe = 0x0;
    *(uint8_t*)0x7fff002002fd = 0x0;
    *(uint8_t*)0x7fff002002fc = 0x0;
    *(uint8_t*)0x7fff002002fb = 0x0;
    *(uint8_t*)0x7fff002002fa = 0x0;
    *(uint8_t*)0x7fff002002f9 = 0x0;
    *(uint8_t*)0x7fff002002f8 = 0x0;
    *(uint8_t*)0x7fff002002f7 = 0x0;
    *(uint8_t*)0x7fff002002f6 = 0x0;
    *(uint8_t*)0x7fff002002f5 = 0x0;
    *(uint8_t*)0x7fff002002f4 = 0x0;
    *(uint8_t*)0x7fff002002f3 = 0x0;
    *(uint8_t*)0x7fff002002f2 = 0x0;
    *(uint8_t*)0x7fff002002f1 = 0x0;
    *(uint128_t*)0x7fff002002f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020030f = 0x0;
    *(uint8_t*)0x7fff0020030e = 0x0;
    *(uint8_t*)0x7fff0020030d = 0x0;
    *(uint8_t*)0x7fff0020030c = 0x0;
    *(uint8_t*)0x7fff0020030b = 0x0;
    *(uint8_t*)0x7fff0020030a = 0x0;
    *(uint8_t*)0x7fff00200309 = 0x0;
    *(uint8_t*)0x7fff00200308 = 0x0;
    *(uint8_t*)0x7fff00200307 = 0x0;
    *(uint8_t*)0x7fff00200306 = 0x0;
    *(uint8_t*)0x7fff00200305 = 0x0;
    *(uint8_t*)0x7fff00200304 = 0x0;
    *(uint8_t*)0x7fff00200303 = 0x0;
    *(uint8_t*)0x7fff00200302 = 0x0;
    *(uint8_t*)0x7fff00200301 = 0x0;
    *(uint128_t*)0x7fff00200300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020031f = 0x0;
    *(uint8_t*)0x7fff0020031e = 0x0;
    *(uint8_t*)0x7fff0020031d = 0x0;
    *(uint8_t*)0x7fff0020031c = 0x0;
    *(uint8_t*)0x7fff0020031b = 0x0;
    *(uint8_t*)0x7fff0020031a = 0x0;
    *(uint8_t*)0x7fff00200319 = 0x0;
    *(uint8_t*)0x7fff00200318 = 0x0;
    *(uint8_t*)0x7fff00200317 = 0x0;
    *(uint8_t*)0x7fff00200316 = 0x0;
    *(uint8_t*)0x7fff00200315 = 0x0;
    *(uint8_t*)0x7fff00200314 = 0x0;
    *(uint8_t*)0x7fff00200313 = 0x0;
    *(uint8_t*)0x7fff00200312 = 0x0;
    *(uint8_t*)0x7fff00200311 = 0x0;
    *(uint128_t*)0x7fff00200310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020032f = 0x0;
    *(uint8_t*)0x7fff0020032e = 0x0;
    *(uint8_t*)0x7fff0020032d = 0x0;
    *(uint8_t*)0x7fff0020032c = 0x0;
    *(uint8_t*)0x7fff0020032b = 0x0;
    *(uint8_t*)0x7fff0020032a = 0x0;
    *(uint8_t*)0x7fff00200329 = 0x0;
    *(uint8_t*)0x7fff00200328 = 0x0;
    *(uint8_t*)0x7fff00200327 = 0x0;
    *(uint8_t*)0x7fff00200326 = 0x0;
    *(uint8_t*)0x7fff00200325 = 0x0;
    *(uint8_t*)0x7fff00200324 = 0x0;
    *(uint8_t*)0x7fff00200323 = 0x0;
    *(uint8_t*)0x7fff00200322 = 0x0;
    *(uint8_t*)0x7fff00200321 = 0x0;
    *(uint128_t*)0x7fff00200320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020033f = 0x0;
    *(uint8_t*)0x7fff0020033e = 0x0;
    *(uint8_t*)0x7fff0020033d = 0x0;
    *(uint8_t*)0x7fff0020033c = 0x0;
    *(uint8_t*)0x7fff0020033b = 0x0;
    *(uint8_t*)0x7fff0020033a = 0x0;
    *(uint8_t*)0x7fff00200339 = 0x0;
    *(uint8_t*)0x7fff00200338 = 0x0;
    *(uint8_t*)0x7fff00200337 = 0x0;
    *(uint8_t*)0x7fff00200336 = 0x0;
    *(uint8_t*)0x7fff00200335 = 0x0;
    *(uint8_t*)0x7fff00200334 = 0x0;
    *(uint8_t*)0x7fff00200333 = 0x0;
    *(uint8_t*)0x7fff00200332 = 0x0;
    *(uint8_t*)0x7fff00200331 = 0x0;
    *(uint128_t*)0x7fff00200330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020034f = 0x0;
    *(uint8_t*)0x7fff0020034e = 0x0;
    *(uint8_t*)0x7fff0020034d = 0x0;
    *(uint8_t*)0x7fff0020034c = 0x0;
    *(uint8_t*)0x7fff0020034b = 0x0;
    *(uint8_t*)0x7fff0020034a = 0x0;
    *(uint8_t*)0x7fff00200349 = 0x0;
    *(uint8_t*)0x7fff00200348 = 0x0;
    *(uint8_t*)0x7fff00200347 = 0x0;
    *(uint8_t*)0x7fff00200346 = 0x0;
    *(uint8_t*)0x7fff00200345 = 0x0;
    *(uint8_t*)0x7fff00200344 = 0x0;
    *(uint8_t*)0x7fff00200343 = 0x0;
    *(uint8_t*)0x7fff00200342 = 0x0;
    *(uint8_t*)0x7fff00200341 = 0x0;
    *(uint128_t*)0x7fff00200340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020035f = 0x0;
    *(uint8_t*)0x7fff0020035e = 0x0;
    *(uint8_t*)0x7fff0020035d = 0x0;
    *(uint8_t*)0x7fff0020035c = 0x0;
    *(uint8_t*)0x7fff0020035b = 0x0;
    *(uint8_t*)0x7fff0020035a = 0x0;
    *(uint8_t*)0x7fff00200359 = 0x0;
    *(uint8_t*)0x7fff00200358 = 0x0;
    *(uint8_t*)0x7fff00200357 = 0x0;
    *(uint8_t*)0x7fff00200356 = 0x0;
    *(uint8_t*)0x7fff00200355 = 0x0;
    *(uint8_t*)0x7fff00200354 = 0x0;
    *(uint8_t*)0x7fff00200353 = 0x0;
    *(uint8_t*)0x7fff00200352 = 0x0;
    *(uint8_t*)0x7fff00200351 = 0x0;
    *(uint128_t*)0x7fff00200350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020036f = 0x0;
    *(uint8_t*)0x7fff0020036e = 0x0;
    *(uint8_t*)0x7fff0020036d = 0x0;
    *(uint8_t*)0x7fff0020036c = 0x0;
    *(uint8_t*)0x7fff0020036b = 0x0;
    *(uint8_t*)0x7fff0020036a = 0x0;
    *(uint8_t*)0x7fff00200369 = 0x0;
    *(uint8_t*)0x7fff00200368 = 0x0;
    *(uint8_t*)0x7fff00200367 = 0x0;
    *(uint8_t*)0x7fff00200366 = 0x0;
    *(uint8_t*)0x7fff00200365 = 0x0;
    *(uint8_t*)0x7fff00200364 = 0x0;
    *(uint8_t*)0x7fff00200363 = 0x0;
    *(uint8_t*)0x7fff00200362 = 0x0;
    *(uint8_t*)0x7fff00200361 = 0x0;
    *(uint128_t*)0x7fff00200360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t293;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020037f = 0x0;
    *(uint8_t*)0x7fff0020037e = 0x0;
    *(uint8_t*)0x7fff0020037d = 0x0;
    *(uint8_t*)0x7fff0020037c = 0x0;
    *(uint8_t*)0x7fff0020037b = 0x0;
    *(uint8_t*)0x7fff0020037a = 0x0;
    *(uint8_t*)0x7fff00200379 = 0x0;
    *(uint8_t*)0x7fff00200378 = 0x0;
    *(uint8_t*)0x7fff00200377 = 0x0;
    *(uint8_t*)0x7fff00200376 = 0x0;
    *(uint8_t*)0x7fff00200375 = 0x0;
    *(uint8_t*)0x7fff00200374 = 0x0;
    *(uint8_t*)0x7fff00200373 = 0x0;
    *(uint8_t*)0x7fff00200372 = 0x0;
    *(uint8_t*)0x7fff00200371 = 0x0;
    *(uint128_t*)0x7fff00200370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020038f = 0x0;
    *(uint8_t*)0x7fff0020038e = 0x0;
    *(uint8_t*)0x7fff0020038d = 0x0;
    *(uint8_t*)0x7fff0020038c = 0x0;
    *(uint8_t*)0x7fff0020038b = 0x0;
    *(uint8_t*)0x7fff0020038a = 0x0;
    *(uint8_t*)0x7fff00200389 = 0x0;
    *(uint8_t*)0x7fff00200388 = 0x0;
    *(uint8_t*)0x7fff00200387 = 0x0;
    *(uint8_t*)0x7fff00200386 = 0x0;
    *(uint8_t*)0x7fff00200385 = 0x0;
    *(uint8_t*)0x7fff00200384 = 0x0;
    *(uint8_t*)0x7fff00200383 = 0x0;
    *(uint8_t*)0x7fff00200382 = 0x0;
    *(uint8_t*)0x7fff00200381 = 0x0;
    *(uint128_t*)0x7fff00200380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020039f = 0x0;
    *(uint8_t*)0x7fff0020039e = 0x0;
    *(uint8_t*)0x7fff0020039d = 0x0;
    *(uint8_t*)0x7fff0020039c = 0x0;
    *(uint8_t*)0x7fff0020039b = 0x0;
    *(uint8_t*)0x7fff0020039a = 0x0;
    *(uint8_t*)0x7fff00200399 = 0x0;
    *(uint8_t*)0x7fff00200398 = 0x0;
    *(uint8_t*)0x7fff00200397 = 0x0;
    *(uint8_t*)0x7fff00200396 = 0x0;
    *(uint8_t*)0x7fff00200395 = 0x0;
    *(uint8_t*)0x7fff00200394 = 0x0;
    *(uint8_t*)0x7fff00200393 = 0x0;
    *(uint8_t*)0x7fff00200392 = 0x0;
    *(uint8_t*)0x7fff00200391 = 0x0;
    *(uint128_t*)0x7fff00200390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002003af = 0x0;
    *(uint8_t*)0x7fff002003ae = 0x0;
    *(uint8_t*)0x7fff002003ad = 0x0;
    *(uint8_t*)0x7fff002003ac = 0x0;
    *(uint8_t*)0x7fff002003ab = 0x0;
    *(uint8_t*)0x7fff002003aa = 0x0;
    *(uint8_t*)0x7fff002003a9 = 0x0;
    *(uint8_t*)0x7fff002003a8 = 0x0;
    *(uint8_t*)0x7fff002003a7 = 0x0;
    *(uint8_t*)0x7fff002003a6 = 0x0;
    *(uint8_t*)0x7fff002003a5 = 0x0;
    *(uint8_t*)0x7fff002003a4 = 0x0;
    *(uint8_t*)0x7fff002003a3 = 0x0;
    *(uint8_t*)0x7fff002003a2 = 0x0;
    *(uint8_t*)0x7fff002003a1 = 0x0;
    *(uint128_t*)0x7fff002003a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002003bf = 0x0;
    *(uint8_t*)0x7fff002003be = 0x0;
    *(uint8_t*)0x7fff002003bd = 0x0;
    *(uint8_t*)0x7fff002003bc = 0x0;
    *(uint8_t*)0x7fff002003bb = 0x0;
    *(uint8_t*)0x7fff002003ba = 0x0;
    *(uint8_t*)0x7fff002003b9 = 0x0;
    *(uint8_t*)0x7fff002003b8 = 0x0;
    *(uint8_t*)0x7fff002003b7 = 0x0;
    *(uint8_t*)0x7fff002003b6 = 0x0;
    *(uint8_t*)0x7fff002003b5 = 0x0;
    *(uint8_t*)0x7fff002003b4 = 0x0;
    *(uint8_t*)0x7fff002003b3 = 0x0;
    *(uint8_t*)0x7fff002003b2 = 0x0;
    *(uint8_t*)0x7fff002003b1 = 0x0;
    *(uint128_t*)0x7fff002003b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002003cf = 0x0;
    *(uint8_t*)0x7fff002003ce = 0x0;
    *(uint8_t*)0x7fff002003cd = 0x0;
    *(uint8_t*)0x7fff002003cc = 0x0;
    *(uint8_t*)0x7fff002003cb = 0x0;
    *(uint8_t*)0x7fff002003ca = 0x0;
    *(uint8_t*)0x7fff002003c9 = 0x0;
    *(uint8_t*)0x7fff002003c8 = 0x0;
    *(uint8_t*)0x7fff002003c7 = 0x0;
    *(uint8_t*)0x7fff002003c6 = 0x0;
    *(uint8_t*)0x7fff002003c5 = 0x0;
    *(uint8_t*)0x7fff002003c4 = 0x0;
    *(uint8_t*)0x7fff002003c3 = 0x0;
    *(uint8_t*)0x7fff002003c2 = 0x0;
    *(uint8_t*)0x7fff002003c1 = 0x0;
    *(uint128_t*)0x7fff002003c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002003df = 0x0;
    *(uint8_t*)0x7fff002003de = 0x0;
    *(uint8_t*)0x7fff002003dd = 0x0;
    *(uint8_t*)0x7fff002003dc = 0x0;
    *(uint8_t*)0x7fff002003db = 0x0;
    *(uint8_t*)0x7fff002003da = 0x0;
    *(uint8_t*)0x7fff002003d9 = 0x0;
    *(uint8_t*)0x7fff002003d8 = 0x0;
    *(uint8_t*)0x7fff002003d7 = 0x0;
    *(uint8_t*)0x7fff002003d6 = 0x0;
    *(uint8_t*)0x7fff002003d5 = 0x0;
    *(uint8_t*)0x7fff002003d4 = 0x0;
    *(uint8_t*)0x7fff002003d3 = 0x0;
    *(uint8_t*)0x7fff002003d2 = 0x0;
    *(uint8_t*)0x7fff002003d1 = 0x0;
    *(uint128_t*)0x7fff002003d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002003ef = 0x0;
    *(uint8_t*)0x7fff002003ee = 0x0;
    *(uint8_t*)0x7fff002003ed = 0x0;
    *(uint8_t*)0x7fff002003ec = 0x0;
    *(uint8_t*)0x7fff002003eb = 0x0;
    *(uint8_t*)0x7fff002003ea = 0x0;
    *(uint8_t*)0x7fff002003e9 = 0x0;
    *(uint8_t*)0x7fff002003e8 = 0x0;
    *(uint8_t*)0x7fff002003e7 = 0x0;
    *(uint8_t*)0x7fff002003e6 = 0x0;
    *(uint8_t*)0x7fff002003e5 = 0x0;
    *(uint8_t*)0x7fff002003e4 = 0x0;
    *(uint8_t*)0x7fff002003e3 = 0x0;
    *(uint8_t*)0x7fff002003e2 = 0x0;
    *(uint8_t*)0x7fff002003e1 = 0x0;
    *(uint128_t*)0x7fff002003e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t294;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002003ff = 0x0;
    *(uint8_t*)0x7fff002003fe = 0x0;
    *(uint8_t*)0x7fff002003fd = 0x0;
    *(uint8_t*)0x7fff002003fc = 0x0;
    *(uint8_t*)0x7fff002003fb = 0x0;
    *(uint8_t*)0x7fff002003fa = 0x0;
    *(uint8_t*)0x7fff002003f9 = 0x0;
    *(uint8_t*)0x7fff002003f8 = 0x0;
    *(uint8_t*)0x7fff002003f7 = 0x0;
    *(uint8_t*)0x7fff002003f6 = 0x0;
    *(uint8_t*)0x7fff002003f5 = 0x0;
    *(uint8_t*)0x7fff002003f4 = 0x0;
    *(uint8_t*)0x7fff002003f3 = 0x0;
    *(uint8_t*)0x7fff002003f2 = 0x0;
    *(uint8_t*)0x7fff002003f1 = 0x0;
    *(uint128_t*)0x7fff002003f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020040f = 0x0;
    *(uint8_t*)0x7fff0020040e = 0x0;
    *(uint8_t*)0x7fff0020040d = 0x0;
    *(uint8_t*)0x7fff0020040c = 0x0;
    *(uint8_t*)0x7fff0020040b = 0x0;
    *(uint8_t*)0x7fff0020040a = 0x0;
    *(uint8_t*)0x7fff00200409 = 0x0;
    *(uint8_t*)0x7fff00200408 = 0x0;
    *(uint8_t*)0x7fff00200407 = 0x0;
    *(uint8_t*)0x7fff00200406 = 0x0;
    *(uint8_t*)0x7fff00200405 = 0x0;
    *(uint8_t*)0x7fff00200404 = 0x0;
    *(uint8_t*)0x7fff00200403 = 0x0;
    *(uint8_t*)0x7fff00200402 = 0x0;
    *(uint8_t*)0x7fff00200401 = 0x0;
    *(uint128_t*)0x7fff00200400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020041f = 0x0;
    *(uint8_t*)0x7fff0020041e = 0x0;
    *(uint8_t*)0x7fff0020041d = 0x0;
    *(uint8_t*)0x7fff0020041c = 0x0;
    *(uint8_t*)0x7fff0020041b = 0x0;
    *(uint8_t*)0x7fff0020041a = 0x0;
    *(uint8_t*)0x7fff00200419 = 0x0;
    *(uint8_t*)0x7fff00200418 = 0x0;
    *(uint8_t*)0x7fff00200417 = 0x0;
    *(uint8_t*)0x7fff00200416 = 0x0;
    *(uint8_t*)0x7fff00200415 = 0x0;
    *(uint8_t*)0x7fff00200414 = 0x0;
    *(uint8_t*)0x7fff00200413 = 0x0;
    *(uint8_t*)0x7fff00200412 = 0x0;
    *(uint8_t*)0x7fff00200411 = 0x0;
    *(uint128_t*)0x7fff00200410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020042f = 0x0;
    *(uint8_t*)0x7fff0020042e = 0x0;
    *(uint8_t*)0x7fff0020042d = 0x0;
    *(uint8_t*)0x7fff0020042c = 0x0;
    *(uint8_t*)0x7fff0020042b = 0x0;
    *(uint8_t*)0x7fff0020042a = 0x0;
    *(uint8_t*)0x7fff00200429 = 0x0;
    *(uint8_t*)0x7fff00200428 = 0x0;
    *(uint8_t*)0x7fff00200427 = 0x0;
    *(uint8_t*)0x7fff00200426 = 0x0;
    *(uint8_t*)0x7fff00200425 = 0x0;
    *(uint8_t*)0x7fff00200424 = 0x0;
    *(uint8_t*)0x7fff00200423 = 0x0;
    *(uint8_t*)0x7fff00200422 = 0x0;
    *(uint8_t*)0x7fff00200421 = 0x0;
    *(uint128_t*)0x7fff00200420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020043f = 0x0;
    *(uint8_t*)0x7fff0020043e = 0x0;
    *(uint8_t*)0x7fff0020043d = 0x0;
    *(uint8_t*)0x7fff0020043c = 0x0;
    *(uint8_t*)0x7fff0020043b = 0x0;
    *(uint8_t*)0x7fff0020043a = 0x0;
    *(uint8_t*)0x7fff00200439 = 0x0;
    *(uint8_t*)0x7fff00200438 = 0x0;
    *(uint8_t*)0x7fff00200437 = 0x0;
    *(uint8_t*)0x7fff00200436 = 0x0;
    *(uint8_t*)0x7fff00200435 = 0x0;
    *(uint8_t*)0x7fff00200434 = 0x0;
    *(uint8_t*)0x7fff00200433 = 0x0;
    *(uint8_t*)0x7fff00200432 = 0x0;
    *(uint8_t*)0x7fff00200431 = 0x0;
    *(uint128_t*)0x7fff00200430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020044f = 0x0;
    *(uint8_t*)0x7fff0020044e = 0x0;
    *(uint8_t*)0x7fff0020044d = 0x0;
    *(uint8_t*)0x7fff0020044c = 0x0;
    *(uint8_t*)0x7fff0020044b = 0x0;
    *(uint8_t*)0x7fff0020044a = 0x0;
    *(uint8_t*)0x7fff00200449 = 0x0;
    *(uint8_t*)0x7fff00200448 = 0x0;
    *(uint8_t*)0x7fff00200447 = 0x0;
    *(uint8_t*)0x7fff00200446 = 0x0;
    *(uint8_t*)0x7fff00200445 = 0x0;
    *(uint8_t*)0x7fff00200444 = 0x0;
    *(uint8_t*)0x7fff00200443 = 0x0;
    *(uint8_t*)0x7fff00200442 = 0x0;
    *(uint8_t*)0x7fff00200441 = 0x0;
    *(uint128_t*)0x7fff00200440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020045f = 0x0;
    *(uint8_t*)0x7fff0020045e = 0x0;
    *(uint8_t*)0x7fff0020045d = 0x0;
    *(uint8_t*)0x7fff0020045c = 0x0;
    *(uint8_t*)0x7fff0020045b = 0x0;
    *(uint8_t*)0x7fff0020045a = 0x0;
    *(uint8_t*)0x7fff00200459 = 0x0;
    *(uint8_t*)0x7fff00200458 = 0x0;
    *(uint8_t*)0x7fff00200457 = 0x0;
    *(uint8_t*)0x7fff00200456 = 0x0;
    *(uint8_t*)0x7fff00200455 = 0x0;
    *(uint8_t*)0x7fff00200454 = 0x0;
    *(uint8_t*)0x7fff00200453 = 0x0;
    *(uint8_t*)0x7fff00200452 = 0x0;
    *(uint8_t*)0x7fff00200451 = 0x0;
    *(uint128_t*)0x7fff00200450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020046f = 0x0;
    *(uint8_t*)0x7fff0020046e = 0x0;
    *(uint8_t*)0x7fff0020046d = 0x0;
    *(uint8_t*)0x7fff0020046c = 0x0;
    *(uint8_t*)0x7fff0020046b = 0x0;
    *(uint8_t*)0x7fff0020046a = 0x0;
    *(uint8_t*)0x7fff00200469 = 0x0;
    *(uint8_t*)0x7fff00200468 = 0x0;
    *(uint8_t*)0x7fff00200467 = 0x0;
    *(uint8_t*)0x7fff00200466 = 0x0;
    *(uint8_t*)0x7fff00200465 = 0x0;
    *(uint8_t*)0x7fff00200464 = 0x0;
    *(uint8_t*)0x7fff00200463 = 0x0;
    *(uint8_t*)0x7fff00200462 = 0x0;
    *(uint8_t*)0x7fff00200461 = 0x0;
    *(uint128_t*)0x7fff00200460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t295;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020047f = 0x0;
    *(uint8_t*)0x7fff0020047e = 0x0;
    *(uint8_t*)0x7fff0020047d = 0x0;
    *(uint8_t*)0x7fff0020047c = 0x0;
    *(uint8_t*)0x7fff0020047b = 0x0;
    *(uint8_t*)0x7fff0020047a = 0x0;
    *(uint8_t*)0x7fff00200479 = 0x0;
    *(uint8_t*)0x7fff00200478 = 0x0;
    *(uint8_t*)0x7fff00200477 = 0x0;
    *(uint8_t*)0x7fff00200476 = 0x0;
    *(uint8_t*)0x7fff00200475 = 0x0;
    *(uint8_t*)0x7fff00200474 = 0x0;
    *(uint8_t*)0x7fff00200473 = 0x0;
    *(uint8_t*)0x7fff00200472 = 0x0;
    *(uint8_t*)0x7fff00200471 = 0x0;
    *(uint128_t*)0x7fff00200470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020048f = 0x0;
    *(uint8_t*)0x7fff0020048e = 0x0;
    *(uint8_t*)0x7fff0020048d = 0x0;
    *(uint8_t*)0x7fff0020048c = 0x0;
    *(uint8_t*)0x7fff0020048b = 0x0;
    *(uint8_t*)0x7fff0020048a = 0x0;
    *(uint8_t*)0x7fff00200489 = 0x0;
    *(uint8_t*)0x7fff00200488 = 0x0;
    *(uint8_t*)0x7fff00200487 = 0x0;
    *(uint8_t*)0x7fff00200486 = 0x0;
    *(uint8_t*)0x7fff00200485 = 0x0;
    *(uint8_t*)0x7fff00200484 = 0x0;
    *(uint8_t*)0x7fff00200483 = 0x0;
    *(uint8_t*)0x7fff00200482 = 0x0;
    *(uint8_t*)0x7fff00200481 = 0x0;
    *(uint128_t*)0x7fff00200480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020049f = 0x0;
    *(uint8_t*)0x7fff0020049e = 0x0;
    *(uint8_t*)0x7fff0020049d = 0x0;
    *(uint8_t*)0x7fff0020049c = 0x0;
    *(uint8_t*)0x7fff0020049b = 0x0;
    *(uint8_t*)0x7fff0020049a = 0x0;
    *(uint8_t*)0x7fff00200499 = 0x0;
    *(uint8_t*)0x7fff00200498 = 0x0;
    *(uint8_t*)0x7fff00200497 = 0x0;
    *(uint8_t*)0x7fff00200496 = 0x0;
    *(uint8_t*)0x7fff00200495 = 0x0;
    *(uint8_t*)0x7fff00200494 = 0x0;
    *(uint8_t*)0x7fff00200493 = 0x0;
    *(uint8_t*)0x7fff00200492 = 0x0;
    *(uint8_t*)0x7fff00200491 = 0x0;
    *(uint128_t*)0x7fff00200490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002004af = 0x0;
    *(uint8_t*)0x7fff002004ae = 0x0;
    *(uint8_t*)0x7fff002004ad = 0x0;
    *(uint8_t*)0x7fff002004ac = 0x0;
    *(uint8_t*)0x7fff002004ab = 0x0;
    *(uint8_t*)0x7fff002004aa = 0x0;
    *(uint8_t*)0x7fff002004a9 = 0x0;
    *(uint8_t*)0x7fff002004a8 = 0x0;
    *(uint8_t*)0x7fff002004a7 = 0x0;
    *(uint8_t*)0x7fff002004a6 = 0x0;
    *(uint8_t*)0x7fff002004a5 = 0x0;
    *(uint8_t*)0x7fff002004a4 = 0x0;
    *(uint8_t*)0x7fff002004a3 = 0x0;
    *(uint8_t*)0x7fff002004a2 = 0x0;
    *(uint8_t*)0x7fff002004a1 = 0x0;
    *(uint128_t*)0x7fff002004a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002004bf = 0x0;
    *(uint8_t*)0x7fff002004be = 0x0;
    *(uint8_t*)0x7fff002004bd = 0x0;
    *(uint8_t*)0x7fff002004bc = 0x0;
    *(uint8_t*)0x7fff002004bb = 0x0;
    *(uint8_t*)0x7fff002004ba = 0x0;
    *(uint8_t*)0x7fff002004b9 = 0x0;
    *(uint8_t*)0x7fff002004b8 = 0x0;
    *(uint8_t*)0x7fff002004b7 = 0x0;
    *(uint8_t*)0x7fff002004b6 = 0x0;
    *(uint8_t*)0x7fff002004b5 = 0x0;
    *(uint8_t*)0x7fff002004b4 = 0x0;
    *(uint8_t*)0x7fff002004b3 = 0x0;
    *(uint8_t*)0x7fff002004b2 = 0x0;
    *(uint8_t*)0x7fff002004b1 = 0x0;
    *(uint128_t*)0x7fff002004b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002004cf = 0x0;
    *(uint8_t*)0x7fff002004ce = 0x0;
    *(uint8_t*)0x7fff002004cd = 0x0;
    *(uint8_t*)0x7fff002004cc = 0x0;
    *(uint8_t*)0x7fff002004cb = 0x0;
    *(uint8_t*)0x7fff002004ca = 0x0;
    *(uint8_t*)0x7fff002004c9 = 0x0;
    *(uint8_t*)0x7fff002004c8 = 0x0;
    *(uint8_t*)0x7fff002004c7 = 0x0;
    *(uint8_t*)0x7fff002004c6 = 0x0;
    *(uint8_t*)0x7fff002004c5 = 0x0;
    *(uint8_t*)0x7fff002004c4 = 0x0;
    *(uint8_t*)0x7fff002004c3 = 0x0;
    *(uint8_t*)0x7fff002004c2 = 0x0;
    *(uint8_t*)0x7fff002004c1 = 0x0;
    *(uint128_t*)0x7fff002004c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002004df = 0x0;
    *(uint8_t*)0x7fff002004de = 0x0;
    *(uint8_t*)0x7fff002004dd = 0x0;
    *(uint8_t*)0x7fff002004dc = 0x0;
    *(uint8_t*)0x7fff002004db = 0x0;
    *(uint8_t*)0x7fff002004da = 0x0;
    *(uint8_t*)0x7fff002004d9 = 0x0;
    *(uint8_t*)0x7fff002004d8 = 0x0;
    *(uint8_t*)0x7fff002004d7 = 0x0;
    *(uint8_t*)0x7fff002004d6 = 0x0;
    *(uint8_t*)0x7fff002004d5 = 0x0;
    *(uint8_t*)0x7fff002004d4 = 0x0;
    *(uint8_t*)0x7fff002004d3 = 0x0;
    *(uint8_t*)0x7fff002004d2 = 0x0;
    *(uint8_t*)0x7fff002004d1 = 0x0;
    *(uint128_t*)0x7fff002004d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002004ef = 0x0;
    *(uint8_t*)0x7fff002004ee = 0x0;
    *(uint8_t*)0x7fff002004ed = 0x0;
    *(uint8_t*)0x7fff002004ec = 0x0;
    *(uint8_t*)0x7fff002004eb = 0x0;
    *(uint8_t*)0x7fff002004ea = 0x0;
    *(uint8_t*)0x7fff002004e9 = 0x0;
    *(uint8_t*)0x7fff002004e8 = 0x0;
    *(uint8_t*)0x7fff002004e7 = 0x0;
    *(uint8_t*)0x7fff002004e6 = 0x0;
    *(uint8_t*)0x7fff002004e5 = 0x0;
    *(uint8_t*)0x7fff002004e4 = 0x0;
    *(uint8_t*)0x7fff002004e3 = 0x0;
    *(uint8_t*)0x7fff002004e2 = 0x0;
    *(uint8_t*)0x7fff002004e1 = 0x0;
    *(uint128_t*)0x7fff002004e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t296;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002004ff = 0x0;
    *(uint8_t*)0x7fff002004fe = 0x0;
    *(uint8_t*)0x7fff002004fd = 0x0;
    *(uint8_t*)0x7fff002004fc = 0x0;
    *(uint8_t*)0x7fff002004fb = 0x0;
    *(uint8_t*)0x7fff002004fa = 0x0;
    *(uint8_t*)0x7fff002004f9 = 0x0;
    *(uint8_t*)0x7fff002004f8 = 0x0;
    *(uint8_t*)0x7fff002004f7 = 0x0;
    *(uint8_t*)0x7fff002004f6 = 0x0;
    *(uint8_t*)0x7fff002004f5 = 0x0;
    *(uint8_t*)0x7fff002004f4 = 0x0;
    *(uint8_t*)0x7fff002004f3 = 0x0;
    *(uint8_t*)0x7fff002004f2 = 0x0;
    *(uint8_t*)0x7fff002004f1 = 0x0;
    *(uint128_t*)0x7fff002004f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020050f = 0x0;
    *(uint8_t*)0x7fff0020050e = 0x0;
    *(uint8_t*)0x7fff0020050d = 0x0;
    *(uint8_t*)0x7fff0020050c = 0x0;
    *(uint8_t*)0x7fff0020050b = 0x0;
    *(uint8_t*)0x7fff0020050a = 0x0;
    *(uint8_t*)0x7fff00200509 = 0x0;
    *(uint8_t*)0x7fff00200508 = 0x0;
    *(uint8_t*)0x7fff00200507 = 0x0;
    *(uint8_t*)0x7fff00200506 = 0x0;
    *(uint8_t*)0x7fff00200505 = 0x0;
    *(uint8_t*)0x7fff00200504 = 0x0;
    *(uint8_t*)0x7fff00200503 = 0x0;
    *(uint8_t*)0x7fff00200502 = 0x0;
    *(uint8_t*)0x7fff00200501 = 0x0;
    *(uint128_t*)0x7fff00200500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020051f = 0x0;
    *(uint8_t*)0x7fff0020051e = 0x0;
    *(uint8_t*)0x7fff0020051d = 0x0;
    *(uint8_t*)0x7fff0020051c = 0x0;
    *(uint8_t*)0x7fff0020051b = 0x0;
    *(uint8_t*)0x7fff0020051a = 0x0;
    *(uint8_t*)0x7fff00200519 = 0x0;
    *(uint8_t*)0x7fff00200518 = 0x0;
    *(uint8_t*)0x7fff00200517 = 0x0;
    *(uint8_t*)0x7fff00200516 = 0x0;
    *(uint8_t*)0x7fff00200515 = 0x0;
    *(uint8_t*)0x7fff00200514 = 0x0;
    *(uint8_t*)0x7fff00200513 = 0x0;
    *(uint8_t*)0x7fff00200512 = 0x0;
    *(uint8_t*)0x7fff00200511 = 0x0;
    *(uint128_t*)0x7fff00200510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020052f = 0x0;
    *(uint8_t*)0x7fff0020052e = 0x0;
    *(uint8_t*)0x7fff0020052d = 0x0;
    *(uint8_t*)0x7fff0020052c = 0x0;
    *(uint8_t*)0x7fff0020052b = 0x0;
    *(uint8_t*)0x7fff0020052a = 0x0;
    *(uint8_t*)0x7fff00200529 = 0x0;
    *(uint8_t*)0x7fff00200528 = 0x0;
    *(uint8_t*)0x7fff00200527 = 0x0;
    *(uint8_t*)0x7fff00200526 = 0x0;
    *(uint8_t*)0x7fff00200525 = 0x0;
    *(uint8_t*)0x7fff00200524 = 0x0;
    *(uint8_t*)0x7fff00200523 = 0x0;
    *(uint8_t*)0x7fff00200522 = 0x0;
    *(uint8_t*)0x7fff00200521 = 0x0;
    *(uint128_t*)0x7fff00200520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020053f = 0x0;
    *(uint8_t*)0x7fff0020053e = 0x0;
    *(uint8_t*)0x7fff0020053d = 0x0;
    *(uint8_t*)0x7fff0020053c = 0x0;
    *(uint8_t*)0x7fff0020053b = 0x0;
    *(uint8_t*)0x7fff0020053a = 0x0;
    *(uint8_t*)0x7fff00200539 = 0x0;
    *(uint8_t*)0x7fff00200538 = 0x0;
    *(uint8_t*)0x7fff00200537 = 0x0;
    *(uint8_t*)0x7fff00200536 = 0x0;
    *(uint8_t*)0x7fff00200535 = 0x0;
    *(uint8_t*)0x7fff00200534 = 0x0;
    *(uint8_t*)0x7fff00200533 = 0x0;
    *(uint8_t*)0x7fff00200532 = 0x0;
    *(uint8_t*)0x7fff00200531 = 0x0;
    *(uint128_t*)0x7fff00200530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020054f = 0x0;
    *(uint8_t*)0x7fff0020054e = 0x0;
    *(uint8_t*)0x7fff0020054d = 0x0;
    *(uint8_t*)0x7fff0020054c = 0x0;
    *(uint8_t*)0x7fff0020054b = 0x0;
    *(uint8_t*)0x7fff0020054a = 0x0;
    *(uint8_t*)0x7fff00200549 = 0x0;
    *(uint8_t*)0x7fff00200548 = 0x0;
    *(uint8_t*)0x7fff00200547 = 0x0;
    *(uint8_t*)0x7fff00200546 = 0x0;
    *(uint8_t*)0x7fff00200545 = 0x0;
    *(uint8_t*)0x7fff00200544 = 0x0;
    *(uint8_t*)0x7fff00200543 = 0x0;
    *(uint8_t*)0x7fff00200542 = 0x0;
    *(uint8_t*)0x7fff00200541 = 0x0;
    *(uint128_t*)0x7fff00200540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020055f = 0x0;
    *(uint8_t*)0x7fff0020055e = 0x0;
    *(uint8_t*)0x7fff0020055d = 0x0;
    *(uint8_t*)0x7fff0020055c = 0x0;
    *(uint8_t*)0x7fff0020055b = 0x0;
    *(uint8_t*)0x7fff0020055a = 0x0;
    *(uint8_t*)0x7fff00200559 = 0x0;
    *(uint8_t*)0x7fff00200558 = 0x0;
    *(uint8_t*)0x7fff00200557 = 0x0;
    *(uint8_t*)0x7fff00200556 = 0x0;
    *(uint8_t*)0x7fff00200555 = 0x0;
    *(uint8_t*)0x7fff00200554 = 0x0;
    *(uint8_t*)0x7fff00200553 = 0x0;
    *(uint8_t*)0x7fff00200552 = 0x0;
    *(uint8_t*)0x7fff00200551 = 0x0;
    *(uint128_t*)0x7fff00200550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020056f = 0x0;
    *(uint8_t*)0x7fff0020056e = 0x0;
    *(uint8_t*)0x7fff0020056d = 0x0;
    *(uint8_t*)0x7fff0020056c = 0x0;
    *(uint8_t*)0x7fff0020056b = 0x0;
    *(uint8_t*)0x7fff0020056a = 0x0;
    *(uint8_t*)0x7fff00200569 = 0x0;
    *(uint8_t*)0x7fff00200568 = 0x0;
    *(uint8_t*)0x7fff00200567 = 0x0;
    *(uint8_t*)0x7fff00200566 = 0x0;
    *(uint8_t*)0x7fff00200565 = 0x0;
    *(uint8_t*)0x7fff00200564 = 0x0;
    *(uint8_t*)0x7fff00200563 = 0x0;
    *(uint8_t*)0x7fff00200562 = 0x0;
    *(uint8_t*)0x7fff00200561 = 0x0;
    *(uint128_t*)0x7fff00200560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t297;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020057f = 0x0;
    *(uint8_t*)0x7fff0020057e = 0x0;
    *(uint8_t*)0x7fff0020057d = 0x0;
    *(uint8_t*)0x7fff0020057c = 0x0;
    *(uint8_t*)0x7fff0020057b = 0x0;
    *(uint8_t*)0x7fff0020057a = 0x0;
    *(uint8_t*)0x7fff00200579 = 0x0;
    *(uint8_t*)0x7fff00200578 = 0x0;
    *(uint8_t*)0x7fff00200577 = 0x0;
    *(uint8_t*)0x7fff00200576 = 0x0;
    *(uint8_t*)0x7fff00200575 = 0x0;
    *(uint8_t*)0x7fff00200574 = 0x0;
    *(uint8_t*)0x7fff00200573 = 0x0;
    *(uint8_t*)0x7fff00200572 = 0x0;
    *(uint8_t*)0x7fff00200571 = 0x0;
    *(uint128_t*)0x7fff00200570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020058f = 0x0;
    *(uint8_t*)0x7fff0020058e = 0x0;
    *(uint8_t*)0x7fff0020058d = 0x0;
    *(uint8_t*)0x7fff0020058c = 0x0;
    *(uint8_t*)0x7fff0020058b = 0x0;
    *(uint8_t*)0x7fff0020058a = 0x0;
    *(uint8_t*)0x7fff00200589 = 0x0;
    *(uint8_t*)0x7fff00200588 = 0x0;
    *(uint8_t*)0x7fff00200587 = 0x0;
    *(uint8_t*)0x7fff00200586 = 0x0;
    *(uint8_t*)0x7fff00200585 = 0x0;
    *(uint8_t*)0x7fff00200584 = 0x0;
    *(uint8_t*)0x7fff00200583 = 0x0;
    *(uint8_t*)0x7fff00200582 = 0x0;
    *(uint8_t*)0x7fff00200581 = 0x0;
    *(uint128_t*)0x7fff00200580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020059f = 0x0;
    *(uint8_t*)0x7fff0020059e = 0x0;
    *(uint8_t*)0x7fff0020059d = 0x0;
    *(uint8_t*)0x7fff0020059c = 0x0;
    *(uint8_t*)0x7fff0020059b = 0x0;
    *(uint8_t*)0x7fff0020059a = 0x0;
    *(uint8_t*)0x7fff00200599 = 0x0;
    *(uint8_t*)0x7fff00200598 = 0x0;
    *(uint8_t*)0x7fff00200597 = 0x0;
    *(uint8_t*)0x7fff00200596 = 0x0;
    *(uint8_t*)0x7fff00200595 = 0x0;
    *(uint8_t*)0x7fff00200594 = 0x0;
    *(uint8_t*)0x7fff00200593 = 0x0;
    *(uint8_t*)0x7fff00200592 = 0x0;
    *(uint8_t*)0x7fff00200591 = 0x0;
    *(uint128_t*)0x7fff00200590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002005af = 0x0;
    *(uint8_t*)0x7fff002005ae = 0x0;
    *(uint8_t*)0x7fff002005ad = 0x0;
    *(uint8_t*)0x7fff002005ac = 0x0;
    *(uint8_t*)0x7fff002005ab = 0x0;
    *(uint8_t*)0x7fff002005aa = 0x0;
    *(uint8_t*)0x7fff002005a9 = 0x0;
    *(uint8_t*)0x7fff002005a8 = 0x0;
    *(uint8_t*)0x7fff002005a7 = 0x0;
    *(uint8_t*)0x7fff002005a6 = 0x0;
    *(uint8_t*)0x7fff002005a5 = 0x0;
    *(uint8_t*)0x7fff002005a4 = 0x0;
    *(uint8_t*)0x7fff002005a3 = 0x0;
    *(uint8_t*)0x7fff002005a2 = 0x0;
    *(uint8_t*)0x7fff002005a1 = 0x0;
    *(uint128_t*)0x7fff002005a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002005bf = 0x0;
    *(uint8_t*)0x7fff002005be = 0x0;
    *(uint8_t*)0x7fff002005bd = 0x0;
    *(uint8_t*)0x7fff002005bc = 0x0;
    *(uint8_t*)0x7fff002005bb = 0x0;
    *(uint8_t*)0x7fff002005ba = 0x0;
    *(uint8_t*)0x7fff002005b9 = 0x0;
    *(uint8_t*)0x7fff002005b8 = 0x0;
    *(uint8_t*)0x7fff002005b7 = 0x0;
    *(uint8_t*)0x7fff002005b6 = 0x0;
    *(uint8_t*)0x7fff002005b5 = 0x0;
    *(uint8_t*)0x7fff002005b4 = 0x0;
    *(uint8_t*)0x7fff002005b3 = 0x0;
    *(uint8_t*)0x7fff002005b2 = 0x0;
    *(uint8_t*)0x7fff002005b1 = 0x0;
    *(uint128_t*)0x7fff002005b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002005cf = 0x0;
    *(uint8_t*)0x7fff002005ce = 0x0;
    *(uint8_t*)0x7fff002005cd = 0x0;
    *(uint8_t*)0x7fff002005cc = 0x0;
    *(uint8_t*)0x7fff002005cb = 0x0;
    *(uint8_t*)0x7fff002005ca = 0x0;
    *(uint8_t*)0x7fff002005c9 = 0x0;
    *(uint8_t*)0x7fff002005c8 = 0x0;
    *(uint8_t*)0x7fff002005c7 = 0x0;
    *(uint8_t*)0x7fff002005c6 = 0x0;
    *(uint8_t*)0x7fff002005c5 = 0x0;
    *(uint8_t*)0x7fff002005c4 = 0x0;
    *(uint8_t*)0x7fff002005c3 = 0x0;
    *(uint8_t*)0x7fff002005c2 = 0x0;
    *(uint8_t*)0x7fff002005c1 = 0x0;
    *(uint128_t*)0x7fff002005c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002005df = 0x0;
    *(uint8_t*)0x7fff002005de = 0x0;
    *(uint8_t*)0x7fff002005dd = 0x0;
    *(uint8_t*)0x7fff002005dc = 0x0;
    *(uint8_t*)0x7fff002005db = 0x0;
    *(uint8_t*)0x7fff002005da = 0x0;
    *(uint8_t*)0x7fff002005d9 = 0x0;
    *(uint8_t*)0x7fff002005d8 = 0x0;
    *(uint8_t*)0x7fff002005d7 = 0x0;
    *(uint8_t*)0x7fff002005d6 = 0x0;
    *(uint8_t*)0x7fff002005d5 = 0x0;
    *(uint8_t*)0x7fff002005d4 = 0x0;
    *(uint8_t*)0x7fff002005d3 = 0x0;
    *(uint8_t*)0x7fff002005d2 = 0x0;
    *(uint8_t*)0x7fff002005d1 = 0x0;
    *(uint128_t*)0x7fff002005d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002005ef = 0x0;
    *(uint8_t*)0x7fff002005ee = 0x0;
    *(uint8_t*)0x7fff002005ed = 0x0;
    *(uint8_t*)0x7fff002005ec = 0x0;
    *(uint8_t*)0x7fff002005eb = 0x0;
    *(uint8_t*)0x7fff002005ea = 0x0;
    *(uint8_t*)0x7fff002005e9 = 0x0;
    *(uint8_t*)0x7fff002005e8 = 0x0;
    *(uint8_t*)0x7fff002005e7 = 0x0;
    *(uint8_t*)0x7fff002005e6 = 0x0;
    *(uint8_t*)0x7fff002005e5 = 0x0;
    *(uint8_t*)0x7fff002005e4 = 0x0;
    *(uint8_t*)0x7fff002005e3 = 0x0;
    *(uint8_t*)0x7fff002005e2 = 0x0;
    *(uint8_t*)0x7fff002005e1 = 0x0;
    *(uint128_t*)0x7fff002005e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t298;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002005ff = 0x0;
    *(uint8_t*)0x7fff002005fe = 0x0;
    *(uint8_t*)0x7fff002005fd = 0x0;
    *(uint8_t*)0x7fff002005fc = 0x0;
    *(uint8_t*)0x7fff002005fb = 0x0;
    *(uint8_t*)0x7fff002005fa = 0x0;
    *(uint8_t*)0x7fff002005f9 = 0x0;
    *(uint8_t*)0x7fff002005f8 = 0x0;
    *(uint8_t*)0x7fff002005f7 = 0x0;
    *(uint8_t*)0x7fff002005f6 = 0x0;
    *(uint8_t*)0x7fff002005f5 = 0x0;
    *(uint8_t*)0x7fff002005f4 = 0x0;
    *(uint8_t*)0x7fff002005f3 = 0x0;
    *(uint8_t*)0x7fff002005f2 = 0x0;
    *(uint8_t*)0x7fff002005f1 = 0x0;
    *(uint128_t*)0x7fff002005f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020060f = 0x0;
    *(uint8_t*)0x7fff0020060e = 0x0;
    *(uint8_t*)0x7fff0020060d = 0x0;
    *(uint8_t*)0x7fff0020060c = 0x0;
    *(uint8_t*)0x7fff0020060b = 0x0;
    *(uint8_t*)0x7fff0020060a = 0x0;
    *(uint8_t*)0x7fff00200609 = 0x0;
    *(uint8_t*)0x7fff00200608 = 0x0;
    *(uint8_t*)0x7fff00200607 = 0x0;
    *(uint8_t*)0x7fff00200606 = 0x0;
    *(uint8_t*)0x7fff00200605 = 0x0;
    *(uint8_t*)0x7fff00200604 = 0x0;
    *(uint8_t*)0x7fff00200603 = 0x0;
    *(uint8_t*)0x7fff00200602 = 0x0;
    *(uint8_t*)0x7fff00200601 = 0x0;
    *(uint128_t*)0x7fff00200600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020061f = 0x0;
    *(uint8_t*)0x7fff0020061e = 0x0;
    *(uint8_t*)0x7fff0020061d = 0x0;
    *(uint8_t*)0x7fff0020061c = 0x0;
    *(uint8_t*)0x7fff0020061b = 0x0;
    *(uint8_t*)0x7fff0020061a = 0x0;
    *(uint8_t*)0x7fff00200619 = 0x0;
    *(uint8_t*)0x7fff00200618 = 0x0;
    *(uint8_t*)0x7fff00200617 = 0x0;
    *(uint8_t*)0x7fff00200616 = 0x0;
    *(uint8_t*)0x7fff00200615 = 0x0;
    *(uint8_t*)0x7fff00200614 = 0x0;
    *(uint8_t*)0x7fff00200613 = 0x0;
    *(uint8_t*)0x7fff00200612 = 0x0;
    *(uint8_t*)0x7fff00200611 = 0x0;
    *(uint128_t*)0x7fff00200610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020062f = 0x0;
    *(uint8_t*)0x7fff0020062e = 0x0;
    *(uint8_t*)0x7fff0020062d = 0x0;
    *(uint8_t*)0x7fff0020062c = 0x0;
    *(uint8_t*)0x7fff0020062b = 0x0;
    *(uint8_t*)0x7fff0020062a = 0x0;
    *(uint8_t*)0x7fff00200629 = 0x0;
    *(uint8_t*)0x7fff00200628 = 0x0;
    *(uint8_t*)0x7fff00200627 = 0x0;
    *(uint8_t*)0x7fff00200626 = 0x0;
    *(uint8_t*)0x7fff00200625 = 0x0;
    *(uint8_t*)0x7fff00200624 = 0x0;
    *(uint8_t*)0x7fff00200623 = 0x0;
    *(uint8_t*)0x7fff00200622 = 0x0;
    *(uint8_t*)0x7fff00200621 = 0x0;
    *(uint128_t*)0x7fff00200620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020063f = 0x0;
    *(uint8_t*)0x7fff0020063e = 0x0;
    *(uint8_t*)0x7fff0020063d = 0x0;
    *(uint8_t*)0x7fff0020063c = 0x0;
    *(uint8_t*)0x7fff0020063b = 0x0;
    *(uint8_t*)0x7fff0020063a = 0x0;
    *(uint8_t*)0x7fff00200639 = 0x0;
    *(uint8_t*)0x7fff00200638 = 0x0;
    *(uint8_t*)0x7fff00200637 = 0x0;
    *(uint8_t*)0x7fff00200636 = 0x0;
    *(uint8_t*)0x7fff00200635 = 0x0;
    *(uint8_t*)0x7fff00200634 = 0x0;
    *(uint8_t*)0x7fff00200633 = 0x0;
    *(uint8_t*)0x7fff00200632 = 0x0;
    *(uint8_t*)0x7fff00200631 = 0x0;
    *(uint128_t*)0x7fff00200630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020064f = 0x0;
    *(uint8_t*)0x7fff0020064e = 0x0;
    *(uint8_t*)0x7fff0020064d = 0x0;
    *(uint8_t*)0x7fff0020064c = 0x0;
    *(uint8_t*)0x7fff0020064b = 0x0;
    *(uint8_t*)0x7fff0020064a = 0x0;
    *(uint8_t*)0x7fff00200649 = 0x0;
    *(uint8_t*)0x7fff00200648 = 0x0;
    *(uint8_t*)0x7fff00200647 = 0x0;
    *(uint8_t*)0x7fff00200646 = 0x0;
    *(uint8_t*)0x7fff00200645 = 0x0;
    *(uint8_t*)0x7fff00200644 = 0x0;
    *(uint8_t*)0x7fff00200643 = 0x0;
    *(uint8_t*)0x7fff00200642 = 0x0;
    *(uint8_t*)0x7fff00200641 = 0x0;
    *(uint128_t*)0x7fff00200640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020065f = 0x0;
    *(uint8_t*)0x7fff0020065e = 0x0;
    *(uint8_t*)0x7fff0020065d = 0x0;
    *(uint8_t*)0x7fff0020065c = 0x0;
    *(uint8_t*)0x7fff0020065b = 0x0;
    *(uint8_t*)0x7fff0020065a = 0x0;
    *(uint8_t*)0x7fff00200659 = 0x0;
    *(uint8_t*)0x7fff00200658 = 0x0;
    *(uint8_t*)0x7fff00200657 = 0x0;
    *(uint8_t*)0x7fff00200656 = 0x0;
    *(uint8_t*)0x7fff00200655 = 0x0;
    *(uint8_t*)0x7fff00200654 = 0x0;
    *(uint8_t*)0x7fff00200653 = 0x0;
    *(uint8_t*)0x7fff00200652 = 0x0;
    *(uint8_t*)0x7fff00200651 = 0x0;
    *(uint128_t*)0x7fff00200650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020066f = 0x0;
    *(uint8_t*)0x7fff0020066e = 0x0;
    *(uint8_t*)0x7fff0020066d = 0x0;
    *(uint8_t*)0x7fff0020066c = 0x0;
    *(uint8_t*)0x7fff0020066b = 0x0;
    *(uint8_t*)0x7fff0020066a = 0x0;
    *(uint8_t*)0x7fff00200669 = 0x0;
    *(uint8_t*)0x7fff00200668 = 0x0;
    *(uint8_t*)0x7fff00200667 = 0x0;
    *(uint8_t*)0x7fff00200666 = 0x0;
    *(uint8_t*)0x7fff00200665 = 0x0;
    *(uint8_t*)0x7fff00200664 = 0x0;
    *(uint8_t*)0x7fff00200663 = 0x0;
    *(uint8_t*)0x7fff00200662 = 0x0;
    *(uint8_t*)0x7fff00200661 = 0x0;
    *(uint128_t*)0x7fff00200660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t299;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020067f = 0x0;
    *(uint8_t*)0x7fff0020067e = 0x0;
    *(uint8_t*)0x7fff0020067d = 0x0;
    *(uint8_t*)0x7fff0020067c = 0x0;
    *(uint8_t*)0x7fff0020067b = 0x0;
    *(uint8_t*)0x7fff0020067a = 0x0;
    *(uint8_t*)0x7fff00200679 = 0x0;
    *(uint8_t*)0x7fff00200678 = 0x0;
    *(uint8_t*)0x7fff00200677 = 0x0;
    *(uint8_t*)0x7fff00200676 = 0x0;
    *(uint8_t*)0x7fff00200675 = 0x0;
    *(uint8_t*)0x7fff00200674 = 0x0;
    *(uint8_t*)0x7fff00200673 = 0x0;
    *(uint8_t*)0x7fff00200672 = 0x0;
    *(uint8_t*)0x7fff00200671 = 0x0;
    *(uint128_t*)0x7fff00200670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020068f = 0x0;
    *(uint8_t*)0x7fff0020068e = 0x0;
    *(uint8_t*)0x7fff0020068d = 0x0;
    *(uint8_t*)0x7fff0020068c = 0x0;
    *(uint8_t*)0x7fff0020068b = 0x0;
    *(uint8_t*)0x7fff0020068a = 0x0;
    *(uint8_t*)0x7fff00200689 = 0x0;
    *(uint8_t*)0x7fff00200688 = 0x0;
    *(uint8_t*)0x7fff00200687 = 0x0;
    *(uint8_t*)0x7fff00200686 = 0x0;
    *(uint8_t*)0x7fff00200685 = 0x0;
    *(uint8_t*)0x7fff00200684 = 0x0;
    *(uint8_t*)0x7fff00200683 = 0x0;
    *(uint8_t*)0x7fff00200682 = 0x0;
    *(uint8_t*)0x7fff00200681 = 0x0;
    *(uint128_t*)0x7fff00200680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020069f = 0x0;
    *(uint8_t*)0x7fff0020069e = 0x0;
    *(uint8_t*)0x7fff0020069d = 0x0;
    *(uint8_t*)0x7fff0020069c = 0x0;
    *(uint8_t*)0x7fff0020069b = 0x0;
    *(uint8_t*)0x7fff0020069a = 0x0;
    *(uint8_t*)0x7fff00200699 = 0x0;
    *(uint8_t*)0x7fff00200698 = 0x0;
    *(uint8_t*)0x7fff00200697 = 0x0;
    *(uint8_t*)0x7fff00200696 = 0x0;
    *(uint8_t*)0x7fff00200695 = 0x0;
    *(uint8_t*)0x7fff00200694 = 0x0;
    *(uint8_t*)0x7fff00200693 = 0x0;
    *(uint8_t*)0x7fff00200692 = 0x0;
    *(uint8_t*)0x7fff00200691 = 0x0;
    *(uint128_t*)0x7fff00200690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002006af = 0x0;
    *(uint8_t*)0x7fff002006ae = 0x0;
    *(uint8_t*)0x7fff002006ad = 0x0;
    *(uint8_t*)0x7fff002006ac = 0x0;
    *(uint8_t*)0x7fff002006ab = 0x0;
    *(uint8_t*)0x7fff002006aa = 0x0;
    *(uint8_t*)0x7fff002006a9 = 0x0;
    *(uint8_t*)0x7fff002006a8 = 0x0;
    *(uint8_t*)0x7fff002006a7 = 0x0;
    *(uint8_t*)0x7fff002006a6 = 0x0;
    *(uint8_t*)0x7fff002006a5 = 0x0;
    *(uint8_t*)0x7fff002006a4 = 0x0;
    *(uint8_t*)0x7fff002006a3 = 0x0;
    *(uint8_t*)0x7fff002006a2 = 0x0;
    *(uint8_t*)0x7fff002006a1 = 0x0;
    *(uint128_t*)0x7fff002006a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002006bf = 0x0;
    *(uint8_t*)0x7fff002006be = 0x0;
    *(uint8_t*)0x7fff002006bd = 0x0;
    *(uint8_t*)0x7fff002006bc = 0x0;
    *(uint8_t*)0x7fff002006bb = 0x0;
    *(uint8_t*)0x7fff002006ba = 0x0;
    *(uint8_t*)0x7fff002006b9 = 0x0;
    *(uint8_t*)0x7fff002006b8 = 0x0;
    *(uint8_t*)0x7fff002006b7 = 0x0;
    *(uint8_t*)0x7fff002006b6 = 0x0;
    *(uint8_t*)0x7fff002006b5 = 0x0;
    *(uint8_t*)0x7fff002006b4 = 0x0;
    *(uint8_t*)0x7fff002006b3 = 0x0;
    *(uint8_t*)0x7fff002006b2 = 0x0;
    *(uint8_t*)0x7fff002006b1 = 0x0;
    *(uint128_t*)0x7fff002006b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002006cf = 0x0;
    *(uint8_t*)0x7fff002006ce = 0x0;
    *(uint8_t*)0x7fff002006cd = 0x0;
    *(uint8_t*)0x7fff002006cc = 0x0;
    *(uint8_t*)0x7fff002006cb = 0x0;
    *(uint8_t*)0x7fff002006ca = 0x0;
    *(uint8_t*)0x7fff002006c9 = 0x0;
    *(uint8_t*)0x7fff002006c8 = 0x0;
    *(uint8_t*)0x7fff002006c7 = 0x0;
    *(uint8_t*)0x7fff002006c6 = 0x0;
    *(uint8_t*)0x7fff002006c5 = 0x0;
    *(uint8_t*)0x7fff002006c4 = 0x0;
    *(uint8_t*)0x7fff002006c3 = 0x0;
    *(uint8_t*)0x7fff002006c2 = 0x0;
    *(uint8_t*)0x7fff002006c1 = 0x0;
    *(uint128_t*)0x7fff002006c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002006df = 0x0;
    *(uint8_t*)0x7fff002006de = 0x0;
    *(uint8_t*)0x7fff002006dd = 0x0;
    *(uint8_t*)0x7fff002006dc = 0x0;
    *(uint8_t*)0x7fff002006db = 0x0;
    *(uint8_t*)0x7fff002006da = 0x0;
    *(uint8_t*)0x7fff002006d9 = 0x0;
    *(uint8_t*)0x7fff002006d8 = 0x0;
    *(uint8_t*)0x7fff002006d7 = 0x0;
    *(uint8_t*)0x7fff002006d6 = 0x0;
    *(uint8_t*)0x7fff002006d5 = 0x0;
    *(uint8_t*)0x7fff002006d4 = 0x0;
    *(uint8_t*)0x7fff002006d3 = 0x0;
    *(uint8_t*)0x7fff002006d2 = 0x0;
    *(uint8_t*)0x7fff002006d1 = 0x0;
    *(uint128_t*)0x7fff002006d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002006ef = 0x0;
    *(uint8_t*)0x7fff002006ee = 0x0;
    *(uint8_t*)0x7fff002006ed = 0x0;
    *(uint8_t*)0x7fff002006ec = 0x0;
    *(uint8_t*)0x7fff002006eb = 0x0;
    *(uint8_t*)0x7fff002006ea = 0x0;
    *(uint8_t*)0x7fff002006e9 = 0x0;
    *(uint8_t*)0x7fff002006e8 = 0x0;
    *(uint8_t*)0x7fff002006e7 = 0x0;
    *(uint8_t*)0x7fff002006e6 = 0x0;
    *(uint8_t*)0x7fff002006e5 = 0x0;
    *(uint8_t*)0x7fff002006e4 = 0x0;
    *(uint8_t*)0x7fff002006e3 = 0x0;
    *(uint8_t*)0x7fff002006e2 = 0x0;
    *(uint8_t*)0x7fff002006e1 = 0x0;
    *(uint128_t*)0x7fff002006e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t300;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002006ff = 0x0;
    *(uint8_t*)0x7fff002006fe = 0x0;
    *(uint8_t*)0x7fff002006fd = 0x0;
    *(uint8_t*)0x7fff002006fc = 0x0;
    *(uint8_t*)0x7fff002006fb = 0x0;
    *(uint8_t*)0x7fff002006fa = 0x0;
    *(uint8_t*)0x7fff002006f9 = 0x0;
    *(uint8_t*)0x7fff002006f8 = 0x0;
    *(uint8_t*)0x7fff002006f7 = 0x0;
    *(uint8_t*)0x7fff002006f6 = 0x0;
    *(uint8_t*)0x7fff002006f5 = 0x0;
    *(uint8_t*)0x7fff002006f4 = 0x0;
    *(uint8_t*)0x7fff002006f3 = 0x0;
    *(uint8_t*)0x7fff002006f2 = 0x0;
    *(uint8_t*)0x7fff002006f1 = 0x0;
    *(uint128_t*)0x7fff002006f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020070f = 0x0;
    *(uint8_t*)0x7fff0020070e = 0x0;
    *(uint8_t*)0x7fff0020070d = 0x0;
    *(uint8_t*)0x7fff0020070c = 0x0;
    *(uint8_t*)0x7fff0020070b = 0x0;
    *(uint8_t*)0x7fff0020070a = 0x0;
    *(uint8_t*)0x7fff00200709 = 0x0;
    *(uint8_t*)0x7fff00200708 = 0x0;
    *(uint8_t*)0x7fff00200707 = 0x0;
    *(uint8_t*)0x7fff00200706 = 0x0;
    *(uint8_t*)0x7fff00200705 = 0x0;
    *(uint8_t*)0x7fff00200704 = 0x0;
    *(uint8_t*)0x7fff00200703 = 0x0;
    *(uint8_t*)0x7fff00200702 = 0x0;
    *(uint8_t*)0x7fff00200701 = 0x0;
    *(uint128_t*)0x7fff00200700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020071f = 0x0;
    *(uint8_t*)0x7fff0020071e = 0x0;
    *(uint8_t*)0x7fff0020071d = 0x0;
    *(uint8_t*)0x7fff0020071c = 0x0;
    *(uint8_t*)0x7fff0020071b = 0x0;
    *(uint8_t*)0x7fff0020071a = 0x0;
    *(uint8_t*)0x7fff00200719 = 0x0;
    *(uint8_t*)0x7fff00200718 = 0x0;
    *(uint8_t*)0x7fff00200717 = 0x0;
    *(uint8_t*)0x7fff00200716 = 0x0;
    *(uint8_t*)0x7fff00200715 = 0x0;
    *(uint8_t*)0x7fff00200714 = 0x0;
    *(uint8_t*)0x7fff00200713 = 0x0;
    *(uint8_t*)0x7fff00200712 = 0x0;
    *(uint8_t*)0x7fff00200711 = 0x0;
    *(uint128_t*)0x7fff00200710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020072f = 0x0;
    *(uint8_t*)0x7fff0020072e = 0x0;
    *(uint8_t*)0x7fff0020072d = 0x0;
    *(uint8_t*)0x7fff0020072c = 0x0;
    *(uint8_t*)0x7fff0020072b = 0x0;
    *(uint8_t*)0x7fff0020072a = 0x0;
    *(uint8_t*)0x7fff00200729 = 0x0;
    *(uint8_t*)0x7fff00200728 = 0x0;
    *(uint8_t*)0x7fff00200727 = 0x0;
    *(uint8_t*)0x7fff00200726 = 0x0;
    *(uint8_t*)0x7fff00200725 = 0x0;
    *(uint8_t*)0x7fff00200724 = 0x0;
    *(uint8_t*)0x7fff00200723 = 0x0;
    *(uint8_t*)0x7fff00200722 = 0x0;
    *(uint8_t*)0x7fff00200721 = 0x0;
    *(uint128_t*)0x7fff00200720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020073f = 0x0;
    *(uint8_t*)0x7fff0020073e = 0x0;
    *(uint8_t*)0x7fff0020073d = 0x0;
    *(uint8_t*)0x7fff0020073c = 0x0;
    *(uint8_t*)0x7fff0020073b = 0x0;
    *(uint8_t*)0x7fff0020073a = 0x0;
    *(uint8_t*)0x7fff00200739 = 0x0;
    *(uint8_t*)0x7fff00200738 = 0x0;
    *(uint8_t*)0x7fff00200737 = 0x0;
    *(uint8_t*)0x7fff00200736 = 0x0;
    *(uint8_t*)0x7fff00200735 = 0x0;
    *(uint8_t*)0x7fff00200734 = 0x0;
    *(uint8_t*)0x7fff00200733 = 0x0;
    *(uint8_t*)0x7fff00200732 = 0x0;
    *(uint8_t*)0x7fff00200731 = 0x0;
    *(uint128_t*)0x7fff00200730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020074f = 0x0;
    *(uint8_t*)0x7fff0020074e = 0x0;
    *(uint8_t*)0x7fff0020074d = 0x0;
    *(uint8_t*)0x7fff0020074c = 0x0;
    *(uint8_t*)0x7fff0020074b = 0x0;
    *(uint8_t*)0x7fff0020074a = 0x0;
    *(uint8_t*)0x7fff00200749 = 0x0;
    *(uint8_t*)0x7fff00200748 = 0x0;
    *(uint8_t*)0x7fff00200747 = 0x0;
    *(uint8_t*)0x7fff00200746 = 0x0;
    *(uint8_t*)0x7fff00200745 = 0x0;
    *(uint8_t*)0x7fff00200744 = 0x0;
    *(uint8_t*)0x7fff00200743 = 0x0;
    *(uint8_t*)0x7fff00200742 = 0x0;
    *(uint8_t*)0x7fff00200741 = 0x0;
    *(uint128_t*)0x7fff00200740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020075f = 0x0;
    *(uint8_t*)0x7fff0020075e = 0x0;
    *(uint8_t*)0x7fff0020075d = 0x0;
    *(uint8_t*)0x7fff0020075c = 0x0;
    *(uint8_t*)0x7fff0020075b = 0x0;
    *(uint8_t*)0x7fff0020075a = 0x0;
    *(uint8_t*)0x7fff00200759 = 0x0;
    *(uint8_t*)0x7fff00200758 = 0x0;
    *(uint8_t*)0x7fff00200757 = 0x0;
    *(uint8_t*)0x7fff00200756 = 0x0;
    *(uint8_t*)0x7fff00200755 = 0x0;
    *(uint8_t*)0x7fff00200754 = 0x0;
    *(uint8_t*)0x7fff00200753 = 0x0;
    *(uint8_t*)0x7fff00200752 = 0x0;
    *(uint8_t*)0x7fff00200751 = 0x0;
    *(uint128_t*)0x7fff00200750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020076f = 0x0;
    *(uint8_t*)0x7fff0020076e = 0x0;
    *(uint8_t*)0x7fff0020076d = 0x0;
    *(uint8_t*)0x7fff0020076c = 0x0;
    *(uint8_t*)0x7fff0020076b = 0x0;
    *(uint8_t*)0x7fff0020076a = 0x0;
    *(uint8_t*)0x7fff00200769 = 0x0;
    *(uint8_t*)0x7fff00200768 = 0x0;
    *(uint8_t*)0x7fff00200767 = 0x0;
    *(uint8_t*)0x7fff00200766 = 0x0;
    *(uint8_t*)0x7fff00200765 = 0x0;
    *(uint8_t*)0x7fff00200764 = 0x0;
    *(uint8_t*)0x7fff00200763 = 0x0;
    *(uint8_t*)0x7fff00200762 = 0x0;
    *(uint8_t*)0x7fff00200761 = 0x0;
    *(uint128_t*)0x7fff00200760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t301;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020077f = 0x0;
    *(uint8_t*)0x7fff0020077e = 0x0;
    *(uint8_t*)0x7fff0020077d = 0x0;
    *(uint8_t*)0x7fff0020077c = 0x0;
    *(uint8_t*)0x7fff0020077b = 0x0;
    *(uint8_t*)0x7fff0020077a = 0x0;
    *(uint8_t*)0x7fff00200779 = 0x0;
    *(uint8_t*)0x7fff00200778 = 0x0;
    *(uint8_t*)0x7fff00200777 = 0x0;
    *(uint8_t*)0x7fff00200776 = 0x0;
    *(uint8_t*)0x7fff00200775 = 0x0;
    *(uint8_t*)0x7fff00200774 = 0x0;
    *(uint8_t*)0x7fff00200773 = 0x0;
    *(uint8_t*)0x7fff00200772 = 0x0;
    *(uint8_t*)0x7fff00200771 = 0x0;
    *(uint128_t*)0x7fff00200770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020078f = 0x0;
    *(uint8_t*)0x7fff0020078e = 0x0;
    *(uint8_t*)0x7fff0020078d = 0x0;
    *(uint8_t*)0x7fff0020078c = 0x0;
    *(uint8_t*)0x7fff0020078b = 0x0;
    *(uint8_t*)0x7fff0020078a = 0x0;
    *(uint8_t*)0x7fff00200789 = 0x0;
    *(uint8_t*)0x7fff00200788 = 0x0;
    *(uint8_t*)0x7fff00200787 = 0x0;
    *(uint8_t*)0x7fff00200786 = 0x0;
    *(uint8_t*)0x7fff00200785 = 0x0;
    *(uint8_t*)0x7fff00200784 = 0x0;
    *(uint8_t*)0x7fff00200783 = 0x0;
    *(uint8_t*)0x7fff00200782 = 0x0;
    *(uint8_t*)0x7fff00200781 = 0x0;
    *(uint128_t*)0x7fff00200780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020079f = 0x0;
    *(uint8_t*)0x7fff0020079e = 0x0;
    *(uint8_t*)0x7fff0020079d = 0x0;
    *(uint8_t*)0x7fff0020079c = 0x0;
    *(uint8_t*)0x7fff0020079b = 0x0;
    *(uint8_t*)0x7fff0020079a = 0x0;
    *(uint8_t*)0x7fff00200799 = 0x0;
    *(uint8_t*)0x7fff00200798 = 0x0;
    *(uint8_t*)0x7fff00200797 = 0x0;
    *(uint8_t*)0x7fff00200796 = 0x0;
    *(uint8_t*)0x7fff00200795 = 0x0;
    *(uint8_t*)0x7fff00200794 = 0x0;
    *(uint8_t*)0x7fff00200793 = 0x0;
    *(uint8_t*)0x7fff00200792 = 0x0;
    *(uint8_t*)0x7fff00200791 = 0x0;
    *(uint128_t*)0x7fff00200790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002007af = 0x0;
    *(uint8_t*)0x7fff002007ae = 0x0;
    *(uint8_t*)0x7fff002007ad = 0x0;
    *(uint8_t*)0x7fff002007ac = 0x0;
    *(uint8_t*)0x7fff002007ab = 0x0;
    *(uint8_t*)0x7fff002007aa = 0x0;
    *(uint8_t*)0x7fff002007a9 = 0x0;
    *(uint8_t*)0x7fff002007a8 = 0x0;
    *(uint8_t*)0x7fff002007a7 = 0x0;
    *(uint8_t*)0x7fff002007a6 = 0x0;
    *(uint8_t*)0x7fff002007a5 = 0x0;
    *(uint8_t*)0x7fff002007a4 = 0x0;
    *(uint8_t*)0x7fff002007a3 = 0x0;
    *(uint8_t*)0x7fff002007a2 = 0x0;
    *(uint8_t*)0x7fff002007a1 = 0x0;
    *(uint128_t*)0x7fff002007a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002007bf = 0x0;
    *(uint8_t*)0x7fff002007be = 0x0;
    *(uint8_t*)0x7fff002007bd = 0x0;
    *(uint8_t*)0x7fff002007bc = 0x0;
    *(uint8_t*)0x7fff002007bb = 0x0;
    *(uint8_t*)0x7fff002007ba = 0x0;
    *(uint8_t*)0x7fff002007b9 = 0x0;
    *(uint8_t*)0x7fff002007b8 = 0x0;
    *(uint8_t*)0x7fff002007b7 = 0x0;
    *(uint8_t*)0x7fff002007b6 = 0x0;
    *(uint8_t*)0x7fff002007b5 = 0x0;
    *(uint8_t*)0x7fff002007b4 = 0x0;
    *(uint8_t*)0x7fff002007b3 = 0x0;
    *(uint8_t*)0x7fff002007b2 = 0x0;
    *(uint8_t*)0x7fff002007b1 = 0x0;
    *(uint128_t*)0x7fff002007b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002007cf = 0x0;
    *(uint8_t*)0x7fff002007ce = 0x0;
    *(uint8_t*)0x7fff002007cd = 0x0;
    *(uint8_t*)0x7fff002007cc = 0x0;
    *(uint8_t*)0x7fff002007cb = 0x0;
    *(uint8_t*)0x7fff002007ca = 0x0;
    *(uint8_t*)0x7fff002007c9 = 0x0;
    *(uint8_t*)0x7fff002007c8 = 0x0;
    *(uint8_t*)0x7fff002007c7 = 0x0;
    *(uint8_t*)0x7fff002007c6 = 0x0;
    *(uint8_t*)0x7fff002007c5 = 0x0;
    *(uint8_t*)0x7fff002007c4 = 0x0;
    *(uint8_t*)0x7fff002007c3 = 0x0;
    *(uint8_t*)0x7fff002007c2 = 0x0;
    *(uint8_t*)0x7fff002007c1 = 0x0;
    *(uint128_t*)0x7fff002007c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002007df = 0x0;
    *(uint8_t*)0x7fff002007de = 0x0;
    *(uint8_t*)0x7fff002007dd = 0x0;
    *(uint8_t*)0x7fff002007dc = 0x0;
    *(uint8_t*)0x7fff002007db = 0x0;
    *(uint8_t*)0x7fff002007da = 0x0;
    *(uint8_t*)0x7fff002007d9 = 0x0;
    *(uint8_t*)0x7fff002007d8 = 0x0;
    *(uint8_t*)0x7fff002007d7 = 0x0;
    *(uint8_t*)0x7fff002007d6 = 0x0;
    *(uint8_t*)0x7fff002007d5 = 0x0;
    *(uint8_t*)0x7fff002007d4 = 0x0;
    *(uint8_t*)0x7fff002007d3 = 0x0;
    *(uint8_t*)0x7fff002007d2 = 0x0;
    *(uint8_t*)0x7fff002007d1 = 0x0;
    *(uint128_t*)0x7fff002007d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002007ef = 0x0;
    *(uint8_t*)0x7fff002007ee = 0x0;
    *(uint8_t*)0x7fff002007ed = 0x0;
    *(uint8_t*)0x7fff002007ec = 0x0;
    *(uint8_t*)0x7fff002007eb = 0x0;
    *(uint8_t*)0x7fff002007ea = 0x0;
    *(uint8_t*)0x7fff002007e9 = 0x0;
    *(uint8_t*)0x7fff002007e8 = 0x0;
    *(uint8_t*)0x7fff002007e7 = 0x0;
    *(uint8_t*)0x7fff002007e6 = 0x0;
    *(uint8_t*)0x7fff002007e5 = 0x0;
    *(uint8_t*)0x7fff002007e4 = 0x0;
    *(uint8_t*)0x7fff002007e3 = 0x0;
    *(uint8_t*)0x7fff002007e2 = 0x0;
    *(uint8_t*)0x7fff002007e1 = 0x0;
    *(uint128_t*)0x7fff002007e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t302;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002007ff = 0x0;
    *(uint8_t*)0x7fff002007fe = 0x0;
    *(uint8_t*)0x7fff002007fd = 0x0;
    *(uint8_t*)0x7fff002007fc = 0x0;
    *(uint8_t*)0x7fff002007fb = 0x0;
    *(uint8_t*)0x7fff002007fa = 0x0;
    *(uint8_t*)0x7fff002007f9 = 0x0;
    *(uint8_t*)0x7fff002007f8 = 0x0;
    *(uint8_t*)0x7fff002007f7 = 0x0;
    *(uint8_t*)0x7fff002007f6 = 0x0;
    *(uint8_t*)0x7fff002007f5 = 0x0;
    *(uint8_t*)0x7fff002007f4 = 0x0;
    *(uint8_t*)0x7fff002007f3 = 0x0;
    *(uint8_t*)0x7fff002007f2 = 0x0;
    *(uint8_t*)0x7fff002007f1 = 0x0;
    *(uint128_t*)0x7fff002007f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020080f = 0x0;
    *(uint8_t*)0x7fff0020080e = 0x0;
    *(uint8_t*)0x7fff0020080d = 0x0;
    *(uint8_t*)0x7fff0020080c = 0x0;
    *(uint8_t*)0x7fff0020080b = 0x0;
    *(uint8_t*)0x7fff0020080a = 0x0;
    *(uint8_t*)0x7fff00200809 = 0x0;
    *(uint8_t*)0x7fff00200808 = 0x0;
    *(uint8_t*)0x7fff00200807 = 0x0;
    *(uint8_t*)0x7fff00200806 = 0x0;
    *(uint8_t*)0x7fff00200805 = 0x0;
    *(uint8_t*)0x7fff00200804 = 0x0;
    *(uint8_t*)0x7fff00200803 = 0x0;
    *(uint8_t*)0x7fff00200802 = 0x0;
    *(uint8_t*)0x7fff00200801 = 0x0;
    *(uint128_t*)0x7fff00200800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020081f = 0x0;
    *(uint8_t*)0x7fff0020081e = 0x0;
    *(uint8_t*)0x7fff0020081d = 0x0;
    *(uint8_t*)0x7fff0020081c = 0x0;
    *(uint8_t*)0x7fff0020081b = 0x0;
    *(uint8_t*)0x7fff0020081a = 0x0;
    *(uint8_t*)0x7fff00200819 = 0x0;
    *(uint8_t*)0x7fff00200818 = 0x0;
    *(uint8_t*)0x7fff00200817 = 0x0;
    *(uint8_t*)0x7fff00200816 = 0x0;
    *(uint8_t*)0x7fff00200815 = 0x0;
    *(uint8_t*)0x7fff00200814 = 0x0;
    *(uint8_t*)0x7fff00200813 = 0x0;
    *(uint8_t*)0x7fff00200812 = 0x0;
    *(uint8_t*)0x7fff00200811 = 0x0;
    *(uint128_t*)0x7fff00200810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020082f = 0x0;
    *(uint8_t*)0x7fff0020082e = 0x0;
    *(uint8_t*)0x7fff0020082d = 0x0;
    *(uint8_t*)0x7fff0020082c = 0x0;
    *(uint8_t*)0x7fff0020082b = 0x0;
    *(uint8_t*)0x7fff0020082a = 0x0;
    *(uint8_t*)0x7fff00200829 = 0x0;
    *(uint8_t*)0x7fff00200828 = 0x0;
    *(uint8_t*)0x7fff00200827 = 0x0;
    *(uint8_t*)0x7fff00200826 = 0x0;
    *(uint8_t*)0x7fff00200825 = 0x0;
    *(uint8_t*)0x7fff00200824 = 0x0;
    *(uint8_t*)0x7fff00200823 = 0x0;
    *(uint8_t*)0x7fff00200822 = 0x0;
    *(uint8_t*)0x7fff00200821 = 0x0;
    *(uint128_t*)0x7fff00200820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020083f = 0x0;
    *(uint8_t*)0x7fff0020083e = 0x0;
    *(uint8_t*)0x7fff0020083d = 0x0;
    *(uint8_t*)0x7fff0020083c = 0x0;
    *(uint8_t*)0x7fff0020083b = 0x0;
    *(uint8_t*)0x7fff0020083a = 0x0;
    *(uint8_t*)0x7fff00200839 = 0x0;
    *(uint8_t*)0x7fff00200838 = 0x0;
    *(uint8_t*)0x7fff00200837 = 0x0;
    *(uint8_t*)0x7fff00200836 = 0x0;
    *(uint8_t*)0x7fff00200835 = 0x0;
    *(uint8_t*)0x7fff00200834 = 0x0;
    *(uint8_t*)0x7fff00200833 = 0x0;
    *(uint8_t*)0x7fff00200832 = 0x0;
    *(uint8_t*)0x7fff00200831 = 0x0;
    *(uint128_t*)0x7fff00200830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020084f = 0x0;
    *(uint8_t*)0x7fff0020084e = 0x0;
    *(uint8_t*)0x7fff0020084d = 0x0;
    *(uint8_t*)0x7fff0020084c = 0x0;
    *(uint8_t*)0x7fff0020084b = 0x0;
    *(uint8_t*)0x7fff0020084a = 0x0;
    *(uint8_t*)0x7fff00200849 = 0x0;
    *(uint8_t*)0x7fff00200848 = 0x0;
    *(uint8_t*)0x7fff00200847 = 0x0;
    *(uint8_t*)0x7fff00200846 = 0x0;
    *(uint8_t*)0x7fff00200845 = 0x0;
    *(uint8_t*)0x7fff00200844 = 0x0;
    *(uint8_t*)0x7fff00200843 = 0x0;
    *(uint8_t*)0x7fff00200842 = 0x0;
    *(uint8_t*)0x7fff00200841 = 0x0;
    *(uint128_t*)0x7fff00200840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020085f = 0x0;
    *(uint8_t*)0x7fff0020085e = 0x0;
    *(uint8_t*)0x7fff0020085d = 0x0;
    *(uint8_t*)0x7fff0020085c = 0x0;
    *(uint8_t*)0x7fff0020085b = 0x0;
    *(uint8_t*)0x7fff0020085a = 0x0;
    *(uint8_t*)0x7fff00200859 = 0x0;
    *(uint8_t*)0x7fff00200858 = 0x0;
    *(uint8_t*)0x7fff00200857 = 0x0;
    *(uint8_t*)0x7fff00200856 = 0x0;
    *(uint8_t*)0x7fff00200855 = 0x0;
    *(uint8_t*)0x7fff00200854 = 0x0;
    *(uint8_t*)0x7fff00200853 = 0x0;
    *(uint8_t*)0x7fff00200852 = 0x0;
    *(uint8_t*)0x7fff00200851 = 0x0;
    *(uint128_t*)0x7fff00200850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020086f = 0x0;
    *(uint8_t*)0x7fff0020086e = 0x0;
    *(uint8_t*)0x7fff0020086d = 0x0;
    *(uint8_t*)0x7fff0020086c = 0x0;
    *(uint8_t*)0x7fff0020086b = 0x0;
    *(uint8_t*)0x7fff0020086a = 0x0;
    *(uint8_t*)0x7fff00200869 = 0x0;
    *(uint8_t*)0x7fff00200868 = 0x0;
    *(uint8_t*)0x7fff00200867 = 0x0;
    *(uint8_t*)0x7fff00200866 = 0x0;
    *(uint8_t*)0x7fff00200865 = 0x0;
    *(uint8_t*)0x7fff00200864 = 0x0;
    *(uint8_t*)0x7fff00200863 = 0x0;
    *(uint8_t*)0x7fff00200862 = 0x0;
    *(uint8_t*)0x7fff00200861 = 0x0;
    *(uint128_t*)0x7fff00200860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t303;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020087f = 0x0;
    *(uint8_t*)0x7fff0020087e = 0x0;
    *(uint8_t*)0x7fff0020087d = 0x0;
    *(uint8_t*)0x7fff0020087c = 0x0;
    *(uint8_t*)0x7fff0020087b = 0x0;
    *(uint8_t*)0x7fff0020087a = 0x0;
    *(uint8_t*)0x7fff00200879 = 0x0;
    *(uint8_t*)0x7fff00200878 = 0x0;
    *(uint8_t*)0x7fff00200877 = 0x0;
    *(uint8_t*)0x7fff00200876 = 0x0;
    *(uint8_t*)0x7fff00200875 = 0x0;
    *(uint8_t*)0x7fff00200874 = 0x0;
    *(uint8_t*)0x7fff00200873 = 0x0;
    *(uint8_t*)0x7fff00200872 = 0x0;
    *(uint8_t*)0x7fff00200871 = 0x0;
    *(uint128_t*)0x7fff00200870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020088f = 0x0;
    *(uint8_t*)0x7fff0020088e = 0x0;
    *(uint8_t*)0x7fff0020088d = 0x0;
    *(uint8_t*)0x7fff0020088c = 0x0;
    *(uint8_t*)0x7fff0020088b = 0x0;
    *(uint8_t*)0x7fff0020088a = 0x0;
    *(uint8_t*)0x7fff00200889 = 0x0;
    *(uint8_t*)0x7fff00200888 = 0x0;
    *(uint8_t*)0x7fff00200887 = 0x0;
    *(uint8_t*)0x7fff00200886 = 0x0;
    *(uint8_t*)0x7fff00200885 = 0x0;
    *(uint8_t*)0x7fff00200884 = 0x0;
    *(uint8_t*)0x7fff00200883 = 0x0;
    *(uint8_t*)0x7fff00200882 = 0x0;
    *(uint8_t*)0x7fff00200881 = 0x0;
    *(uint128_t*)0x7fff00200880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020089f = 0x0;
    *(uint8_t*)0x7fff0020089e = 0x0;
    *(uint8_t*)0x7fff0020089d = 0x0;
    *(uint8_t*)0x7fff0020089c = 0x0;
    *(uint8_t*)0x7fff0020089b = 0x0;
    *(uint8_t*)0x7fff0020089a = 0x0;
    *(uint8_t*)0x7fff00200899 = 0x0;
    *(uint8_t*)0x7fff00200898 = 0x0;
    *(uint8_t*)0x7fff00200897 = 0x0;
    *(uint8_t*)0x7fff00200896 = 0x0;
    *(uint8_t*)0x7fff00200895 = 0x0;
    *(uint8_t*)0x7fff00200894 = 0x0;
    *(uint8_t*)0x7fff00200893 = 0x0;
    *(uint8_t*)0x7fff00200892 = 0x0;
    *(uint8_t*)0x7fff00200891 = 0x0;
    *(uint128_t*)0x7fff00200890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002008af = 0x0;
    *(uint8_t*)0x7fff002008ae = 0x0;
    *(uint8_t*)0x7fff002008ad = 0x0;
    *(uint8_t*)0x7fff002008ac = 0x0;
    *(uint8_t*)0x7fff002008ab = 0x0;
    *(uint8_t*)0x7fff002008aa = 0x0;
    *(uint8_t*)0x7fff002008a9 = 0x0;
    *(uint8_t*)0x7fff002008a8 = 0x0;
    *(uint8_t*)0x7fff002008a7 = 0x0;
    *(uint8_t*)0x7fff002008a6 = 0x0;
    *(uint8_t*)0x7fff002008a5 = 0x0;
    *(uint8_t*)0x7fff002008a4 = 0x0;
    *(uint8_t*)0x7fff002008a3 = 0x0;
    *(uint8_t*)0x7fff002008a2 = 0x0;
    *(uint8_t*)0x7fff002008a1 = 0x0;
    *(uint128_t*)0x7fff002008a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002008bf = 0x0;
    *(uint8_t*)0x7fff002008be = 0x0;
    *(uint8_t*)0x7fff002008bd = 0x0;
    *(uint8_t*)0x7fff002008bc = 0x0;
    *(uint8_t*)0x7fff002008bb = 0x0;
    *(uint8_t*)0x7fff002008ba = 0x0;
    *(uint8_t*)0x7fff002008b9 = 0x0;
    *(uint8_t*)0x7fff002008b8 = 0x0;
    *(uint8_t*)0x7fff002008b7 = 0x0;
    *(uint8_t*)0x7fff002008b6 = 0x0;
    *(uint8_t*)0x7fff002008b5 = 0x0;
    *(uint8_t*)0x7fff002008b4 = 0x0;
    *(uint8_t*)0x7fff002008b3 = 0x0;
    *(uint8_t*)0x7fff002008b2 = 0x0;
    *(uint8_t*)0x7fff002008b1 = 0x0;
    *(uint128_t*)0x7fff002008b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002008cf = 0x0;
    *(uint8_t*)0x7fff002008ce = 0x0;
    *(uint8_t*)0x7fff002008cd = 0x0;
    *(uint8_t*)0x7fff002008cc = 0x0;
    *(uint8_t*)0x7fff002008cb = 0x0;
    *(uint8_t*)0x7fff002008ca = 0x0;
    *(uint8_t*)0x7fff002008c9 = 0x0;
    *(uint8_t*)0x7fff002008c8 = 0x0;
    *(uint8_t*)0x7fff002008c7 = 0x0;
    *(uint8_t*)0x7fff002008c6 = 0x0;
    *(uint8_t*)0x7fff002008c5 = 0x0;
    *(uint8_t*)0x7fff002008c4 = 0x0;
    *(uint8_t*)0x7fff002008c3 = 0x0;
    *(uint8_t*)0x7fff002008c2 = 0x0;
    *(uint8_t*)0x7fff002008c1 = 0x0;
    *(uint128_t*)0x7fff002008c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002008df = 0x0;
    *(uint8_t*)0x7fff002008de = 0x0;
    *(uint8_t*)0x7fff002008dd = 0x0;
    *(uint8_t*)0x7fff002008dc = 0x0;
    *(uint8_t*)0x7fff002008db = 0x0;
    *(uint8_t*)0x7fff002008da = 0x0;
    *(uint8_t*)0x7fff002008d9 = 0x0;
    *(uint8_t*)0x7fff002008d8 = 0x0;
    *(uint8_t*)0x7fff002008d7 = 0x0;
    *(uint8_t*)0x7fff002008d6 = 0x0;
    *(uint8_t*)0x7fff002008d5 = 0x0;
    *(uint8_t*)0x7fff002008d4 = 0x0;
    *(uint8_t*)0x7fff002008d3 = 0x0;
    *(uint8_t*)0x7fff002008d2 = 0x0;
    *(uint8_t*)0x7fff002008d1 = 0x0;
    *(uint128_t*)0x7fff002008d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002008ef = 0x0;
    *(uint8_t*)0x7fff002008ee = 0x0;
    *(uint8_t*)0x7fff002008ed = 0x0;
    *(uint8_t*)0x7fff002008ec = 0x0;
    *(uint8_t*)0x7fff002008eb = 0x0;
    *(uint8_t*)0x7fff002008ea = 0x0;
    *(uint8_t*)0x7fff002008e9 = 0x0;
    *(uint8_t*)0x7fff002008e8 = 0x0;
    *(uint8_t*)0x7fff002008e7 = 0x0;
    *(uint8_t*)0x7fff002008e6 = 0x0;
    *(uint8_t*)0x7fff002008e5 = 0x0;
    *(uint8_t*)0x7fff002008e4 = 0x0;
    *(uint8_t*)0x7fff002008e3 = 0x0;
    *(uint8_t*)0x7fff002008e2 = 0x0;
    *(uint8_t*)0x7fff002008e1 = 0x0;
    *(uint128_t*)0x7fff002008e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t304;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002008ff = 0x0;
    *(uint8_t*)0x7fff002008fe = 0x0;
    *(uint8_t*)0x7fff002008fd = 0x0;
    *(uint8_t*)0x7fff002008fc = 0x0;
    *(uint8_t*)0x7fff002008fb = 0x0;
    *(uint8_t*)0x7fff002008fa = 0x0;
    *(uint8_t*)0x7fff002008f9 = 0x0;
    *(uint8_t*)0x7fff002008f8 = 0x0;
    *(uint8_t*)0x7fff002008f7 = 0x0;
    *(uint8_t*)0x7fff002008f6 = 0x0;
    *(uint8_t*)0x7fff002008f5 = 0x0;
    *(uint8_t*)0x7fff002008f4 = 0x0;
    *(uint8_t*)0x7fff002008f3 = 0x0;
    *(uint8_t*)0x7fff002008f2 = 0x0;
    *(uint8_t*)0x7fff002008f1 = 0x0;
    *(uint128_t*)0x7fff002008f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020090f = 0x0;
    *(uint8_t*)0x7fff0020090e = 0x0;
    *(uint8_t*)0x7fff0020090d = 0x0;
    *(uint8_t*)0x7fff0020090c = 0x0;
    *(uint8_t*)0x7fff0020090b = 0x0;
    *(uint8_t*)0x7fff0020090a = 0x0;
    *(uint8_t*)0x7fff00200909 = 0x0;
    *(uint8_t*)0x7fff00200908 = 0x0;
    *(uint8_t*)0x7fff00200907 = 0x0;
    *(uint8_t*)0x7fff00200906 = 0x0;
    *(uint8_t*)0x7fff00200905 = 0x0;
    *(uint8_t*)0x7fff00200904 = 0x0;
    *(uint8_t*)0x7fff00200903 = 0x0;
    *(uint8_t*)0x7fff00200902 = 0x0;
    *(uint8_t*)0x7fff00200901 = 0x0;
    *(uint128_t*)0x7fff00200900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020091f = 0x0;
    *(uint8_t*)0x7fff0020091e = 0x0;
    *(uint8_t*)0x7fff0020091d = 0x0;
    *(uint8_t*)0x7fff0020091c = 0x0;
    *(uint8_t*)0x7fff0020091b = 0x0;
    *(uint8_t*)0x7fff0020091a = 0x0;
    *(uint8_t*)0x7fff00200919 = 0x0;
    *(uint8_t*)0x7fff00200918 = 0x0;
    *(uint8_t*)0x7fff00200917 = 0x0;
    *(uint8_t*)0x7fff00200916 = 0x0;
    *(uint8_t*)0x7fff00200915 = 0x0;
    *(uint8_t*)0x7fff00200914 = 0x0;
    *(uint8_t*)0x7fff00200913 = 0x0;
    *(uint8_t*)0x7fff00200912 = 0x0;
    *(uint8_t*)0x7fff00200911 = 0x0;
    *(uint128_t*)0x7fff00200910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020092f = 0x0;
    *(uint8_t*)0x7fff0020092e = 0x0;
    *(uint8_t*)0x7fff0020092d = 0x0;
    *(uint8_t*)0x7fff0020092c = 0x0;
    *(uint8_t*)0x7fff0020092b = 0x0;
    *(uint8_t*)0x7fff0020092a = 0x0;
    *(uint8_t*)0x7fff00200929 = 0x0;
    *(uint8_t*)0x7fff00200928 = 0x0;
    *(uint8_t*)0x7fff00200927 = 0x0;
    *(uint8_t*)0x7fff00200926 = 0x0;
    *(uint8_t*)0x7fff00200925 = 0x0;
    *(uint8_t*)0x7fff00200924 = 0x0;
    *(uint8_t*)0x7fff00200923 = 0x0;
    *(uint8_t*)0x7fff00200922 = 0x0;
    *(uint8_t*)0x7fff00200921 = 0x0;
    *(uint128_t*)0x7fff00200920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020093f = 0x0;
    *(uint8_t*)0x7fff0020093e = 0x0;
    *(uint8_t*)0x7fff0020093d = 0x0;
    *(uint8_t*)0x7fff0020093c = 0x0;
    *(uint8_t*)0x7fff0020093b = 0x0;
    *(uint8_t*)0x7fff0020093a = 0x0;
    *(uint8_t*)0x7fff00200939 = 0x0;
    *(uint8_t*)0x7fff00200938 = 0x0;
    *(uint8_t*)0x7fff00200937 = 0x0;
    *(uint8_t*)0x7fff00200936 = 0x0;
    *(uint8_t*)0x7fff00200935 = 0x0;
    *(uint8_t*)0x7fff00200934 = 0x0;
    *(uint8_t*)0x7fff00200933 = 0x0;
    *(uint8_t*)0x7fff00200932 = 0x0;
    *(uint8_t*)0x7fff00200931 = 0x0;
    *(uint128_t*)0x7fff00200930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020094f = 0x0;
    *(uint8_t*)0x7fff0020094e = 0x0;
    *(uint8_t*)0x7fff0020094d = 0x0;
    *(uint8_t*)0x7fff0020094c = 0x0;
    *(uint8_t*)0x7fff0020094b = 0x0;
    *(uint8_t*)0x7fff0020094a = 0x0;
    *(uint8_t*)0x7fff00200949 = 0x0;
    *(uint8_t*)0x7fff00200948 = 0x0;
    *(uint8_t*)0x7fff00200947 = 0x0;
    *(uint8_t*)0x7fff00200946 = 0x0;
    *(uint8_t*)0x7fff00200945 = 0x0;
    *(uint8_t*)0x7fff00200944 = 0x0;
    *(uint8_t*)0x7fff00200943 = 0x0;
    *(uint8_t*)0x7fff00200942 = 0x0;
    *(uint8_t*)0x7fff00200941 = 0x0;
    *(uint128_t*)0x7fff00200940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020095f = 0x0;
    *(uint8_t*)0x7fff0020095e = 0x0;
    *(uint8_t*)0x7fff0020095d = 0x0;
    *(uint8_t*)0x7fff0020095c = 0x0;
    *(uint8_t*)0x7fff0020095b = 0x0;
    *(uint8_t*)0x7fff0020095a = 0x0;
    *(uint8_t*)0x7fff00200959 = 0x0;
    *(uint8_t*)0x7fff00200958 = 0x0;
    *(uint8_t*)0x7fff00200957 = 0x0;
    *(uint8_t*)0x7fff00200956 = 0x0;
    *(uint8_t*)0x7fff00200955 = 0x0;
    *(uint8_t*)0x7fff00200954 = 0x0;
    *(uint8_t*)0x7fff00200953 = 0x0;
    *(uint8_t*)0x7fff00200952 = 0x0;
    *(uint8_t*)0x7fff00200951 = 0x0;
    *(uint128_t*)0x7fff00200950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020096f = 0x0;
    *(uint8_t*)0x7fff0020096e = 0x0;
    *(uint8_t*)0x7fff0020096d = 0x0;
    *(uint8_t*)0x7fff0020096c = 0x0;
    *(uint8_t*)0x7fff0020096b = 0x0;
    *(uint8_t*)0x7fff0020096a = 0x0;
    *(uint8_t*)0x7fff00200969 = 0x0;
    *(uint8_t*)0x7fff00200968 = 0x0;
    *(uint8_t*)0x7fff00200967 = 0x0;
    *(uint8_t*)0x7fff00200966 = 0x0;
    *(uint8_t*)0x7fff00200965 = 0x0;
    *(uint8_t*)0x7fff00200964 = 0x0;
    *(uint8_t*)0x7fff00200963 = 0x0;
    *(uint8_t*)0x7fff00200962 = 0x0;
    *(uint8_t*)0x7fff00200961 = 0x0;
    *(uint128_t*)0x7fff00200960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t305;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020097f = 0x0;
    *(uint8_t*)0x7fff0020097e = 0x0;
    *(uint8_t*)0x7fff0020097d = 0x0;
    *(uint8_t*)0x7fff0020097c = 0x0;
    *(uint8_t*)0x7fff0020097b = 0x0;
    *(uint8_t*)0x7fff0020097a = 0x0;
    *(uint8_t*)0x7fff00200979 = 0x0;
    *(uint8_t*)0x7fff00200978 = 0x0;
    *(uint8_t*)0x7fff00200977 = 0x0;
    *(uint8_t*)0x7fff00200976 = 0x0;
    *(uint8_t*)0x7fff00200975 = 0x0;
    *(uint8_t*)0x7fff00200974 = 0x0;
    *(uint8_t*)0x7fff00200973 = 0x0;
    *(uint8_t*)0x7fff00200972 = 0x0;
    *(uint8_t*)0x7fff00200971 = 0x0;
    *(uint128_t*)0x7fff00200970 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020098f = 0x0;
    *(uint8_t*)0x7fff0020098e = 0x0;
    *(uint8_t*)0x7fff0020098d = 0x0;
    *(uint8_t*)0x7fff0020098c = 0x0;
    *(uint8_t*)0x7fff0020098b = 0x0;
    *(uint8_t*)0x7fff0020098a = 0x0;
    *(uint8_t*)0x7fff00200989 = 0x0;
    *(uint8_t*)0x7fff00200988 = 0x0;
    *(uint8_t*)0x7fff00200987 = 0x0;
    *(uint8_t*)0x7fff00200986 = 0x0;
    *(uint8_t*)0x7fff00200985 = 0x0;
    *(uint8_t*)0x7fff00200984 = 0x0;
    *(uint8_t*)0x7fff00200983 = 0x0;
    *(uint8_t*)0x7fff00200982 = 0x0;
    *(uint8_t*)0x7fff00200981 = 0x0;
    *(uint128_t*)0x7fff00200980 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020099f = 0x0;
    *(uint8_t*)0x7fff0020099e = 0x0;
    *(uint8_t*)0x7fff0020099d = 0x0;
    *(uint8_t*)0x7fff0020099c = 0x0;
    *(uint8_t*)0x7fff0020099b = 0x0;
    *(uint8_t*)0x7fff0020099a = 0x0;
    *(uint8_t*)0x7fff00200999 = 0x0;
    *(uint8_t*)0x7fff00200998 = 0x0;
    *(uint8_t*)0x7fff00200997 = 0x0;
    *(uint8_t*)0x7fff00200996 = 0x0;
    *(uint8_t*)0x7fff00200995 = 0x0;
    *(uint8_t*)0x7fff00200994 = 0x0;
    *(uint8_t*)0x7fff00200993 = 0x0;
    *(uint8_t*)0x7fff00200992 = 0x0;
    *(uint8_t*)0x7fff00200991 = 0x0;
    *(uint128_t*)0x7fff00200990 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002009af = 0x0;
    *(uint8_t*)0x7fff002009ae = 0x0;
    *(uint8_t*)0x7fff002009ad = 0x0;
    *(uint8_t*)0x7fff002009ac = 0x0;
    *(uint8_t*)0x7fff002009ab = 0x0;
    *(uint8_t*)0x7fff002009aa = 0x0;
    *(uint8_t*)0x7fff002009a9 = 0x0;
    *(uint8_t*)0x7fff002009a8 = 0x0;
    *(uint8_t*)0x7fff002009a7 = 0x0;
    *(uint8_t*)0x7fff002009a6 = 0x0;
    *(uint8_t*)0x7fff002009a5 = 0x0;
    *(uint8_t*)0x7fff002009a4 = 0x0;
    *(uint8_t*)0x7fff002009a3 = 0x0;
    *(uint8_t*)0x7fff002009a2 = 0x0;
    *(uint8_t*)0x7fff002009a1 = 0x0;
    *(uint128_t*)0x7fff002009a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002009bf = 0x0;
    *(uint8_t*)0x7fff002009be = 0x0;
    *(uint8_t*)0x7fff002009bd = 0x0;
    *(uint8_t*)0x7fff002009bc = 0x0;
    *(uint8_t*)0x7fff002009bb = 0x0;
    *(uint8_t*)0x7fff002009ba = 0x0;
    *(uint8_t*)0x7fff002009b9 = 0x0;
    *(uint8_t*)0x7fff002009b8 = 0x0;
    *(uint8_t*)0x7fff002009b7 = 0x0;
    *(uint8_t*)0x7fff002009b6 = 0x0;
    *(uint8_t*)0x7fff002009b5 = 0x0;
    *(uint8_t*)0x7fff002009b4 = 0x0;
    *(uint8_t*)0x7fff002009b3 = 0x0;
    *(uint8_t*)0x7fff002009b2 = 0x0;
    *(uint8_t*)0x7fff002009b1 = 0x0;
    *(uint128_t*)0x7fff002009b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002009cf = 0x0;
    *(uint8_t*)0x7fff002009ce = 0x0;
    *(uint8_t*)0x7fff002009cd = 0x0;
    *(uint8_t*)0x7fff002009cc = 0x0;
    *(uint8_t*)0x7fff002009cb = 0x0;
    *(uint8_t*)0x7fff002009ca = 0x0;
    *(uint8_t*)0x7fff002009c9 = 0x0;
    *(uint8_t*)0x7fff002009c8 = 0x0;
    *(uint8_t*)0x7fff002009c7 = 0x0;
    *(uint8_t*)0x7fff002009c6 = 0x0;
    *(uint8_t*)0x7fff002009c5 = 0x0;
    *(uint8_t*)0x7fff002009c4 = 0x0;
    *(uint8_t*)0x7fff002009c3 = 0x0;
    *(uint8_t*)0x7fff002009c2 = 0x0;
    *(uint8_t*)0x7fff002009c1 = 0x0;
    *(uint128_t*)0x7fff002009c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002009df = 0x0;
    *(uint8_t*)0x7fff002009de = 0x0;
    *(uint8_t*)0x7fff002009dd = 0x0;
    *(uint8_t*)0x7fff002009dc = 0x0;
    *(uint8_t*)0x7fff002009db = 0x0;
    *(uint8_t*)0x7fff002009da = 0x0;
    *(uint8_t*)0x7fff002009d9 = 0x0;
    *(uint8_t*)0x7fff002009d8 = 0x0;
    *(uint8_t*)0x7fff002009d7 = 0x0;
    *(uint8_t*)0x7fff002009d6 = 0x0;
    *(uint8_t*)0x7fff002009d5 = 0x0;
    *(uint8_t*)0x7fff002009d4 = 0x0;
    *(uint8_t*)0x7fff002009d3 = 0x0;
    *(uint8_t*)0x7fff002009d2 = 0x0;
    *(uint8_t*)0x7fff002009d1 = 0x0;
    *(uint128_t*)0x7fff002009d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002009ef = 0x0;
    *(uint8_t*)0x7fff002009ee = 0x0;
    *(uint8_t*)0x7fff002009ed = 0x0;
    *(uint8_t*)0x7fff002009ec = 0x0;
    *(uint8_t*)0x7fff002009eb = 0x0;
    *(uint8_t*)0x7fff002009ea = 0x0;
    *(uint8_t*)0x7fff002009e9 = 0x0;
    *(uint8_t*)0x7fff002009e8 = 0x0;
    *(uint8_t*)0x7fff002009e7 = 0x0;
    *(uint8_t*)0x7fff002009e6 = 0x0;
    *(uint8_t*)0x7fff002009e5 = 0x0;
    *(uint8_t*)0x7fff002009e4 = 0x0;
    *(uint8_t*)0x7fff002009e3 = 0x0;
    *(uint8_t*)0x7fff002009e2 = 0x0;
    *(uint8_t*)0x7fff002009e1 = 0x0;
    *(uint128_t*)0x7fff002009e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t306;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002009ff = 0x0;
    *(uint8_t*)0x7fff002009fe = 0x0;
    *(uint8_t*)0x7fff002009fd = 0x0;
    *(uint8_t*)0x7fff002009fc = 0x0;
    *(uint8_t*)0x7fff002009fb = 0x0;
    *(uint8_t*)0x7fff002009fa = 0x0;
    *(uint8_t*)0x7fff002009f9 = 0x0;
    *(uint8_t*)0x7fff002009f8 = 0x0;
    *(uint8_t*)0x7fff002009f7 = 0x0;
    *(uint8_t*)0x7fff002009f6 = 0x0;
    *(uint8_t*)0x7fff002009f5 = 0x0;
    *(uint8_t*)0x7fff002009f4 = 0x0;
    *(uint8_t*)0x7fff002009f3 = 0x0;
    *(uint8_t*)0x7fff002009f2 = 0x0;
    *(uint8_t*)0x7fff002009f1 = 0x0;
    *(uint128_t*)0x7fff002009f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a0f = 0x0;
    *(uint8_t*)0x7fff00200a0e = 0x0;
    *(uint8_t*)0x7fff00200a0d = 0x0;
    *(uint8_t*)0x7fff00200a0c = 0x0;
    *(uint8_t*)0x7fff00200a0b = 0x0;
    *(uint8_t*)0x7fff00200a0a = 0x0;
    *(uint8_t*)0x7fff00200a09 = 0x0;
    *(uint8_t*)0x7fff00200a08 = 0x0;
    *(uint8_t*)0x7fff00200a07 = 0x0;
    *(uint8_t*)0x7fff00200a06 = 0x0;
    *(uint8_t*)0x7fff00200a05 = 0x0;
    *(uint8_t*)0x7fff00200a04 = 0x0;
    *(uint8_t*)0x7fff00200a03 = 0x0;
    *(uint8_t*)0x7fff00200a02 = 0x0;
    *(uint8_t*)0x7fff00200a01 = 0x0;
    *(uint128_t*)0x7fff00200a00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a1f = 0x0;
    *(uint8_t*)0x7fff00200a1e = 0x0;
    *(uint8_t*)0x7fff00200a1d = 0x0;
    *(uint8_t*)0x7fff00200a1c = 0x0;
    *(uint8_t*)0x7fff00200a1b = 0x0;
    *(uint8_t*)0x7fff00200a1a = 0x0;
    *(uint8_t*)0x7fff00200a19 = 0x0;
    *(uint8_t*)0x7fff00200a18 = 0x0;
    *(uint8_t*)0x7fff00200a17 = 0x0;
    *(uint8_t*)0x7fff00200a16 = 0x0;
    *(uint8_t*)0x7fff00200a15 = 0x0;
    *(uint8_t*)0x7fff00200a14 = 0x0;
    *(uint8_t*)0x7fff00200a13 = 0x0;
    *(uint8_t*)0x7fff00200a12 = 0x0;
    *(uint8_t*)0x7fff00200a11 = 0x0;
    *(uint128_t*)0x7fff00200a10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200a2f = 0x0;
    *(uint8_t*)0x7fff00200a2e = 0x0;
    *(uint8_t*)0x7fff00200a2d = 0x0;
    *(uint8_t*)0x7fff00200a2c = 0x0;
    *(uint8_t*)0x7fff00200a2b = 0x0;
    *(uint8_t*)0x7fff00200a2a = 0x0;
    *(uint8_t*)0x7fff00200a29 = 0x0;
    *(uint8_t*)0x7fff00200a28 = 0x0;
    *(uint8_t*)0x7fff00200a27 = 0x0;
    *(uint8_t*)0x7fff00200a26 = 0x0;
    *(uint8_t*)0x7fff00200a25 = 0x0;
    *(uint8_t*)0x7fff00200a24 = 0x0;
    *(uint8_t*)0x7fff00200a23 = 0x0;
    *(uint8_t*)0x7fff00200a22 = 0x0;
    *(uint8_t*)0x7fff00200a21 = 0x0;
    *(uint128_t*)0x7fff00200a20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200a3f = 0x0;
    *(uint8_t*)0x7fff00200a3e = 0x0;
    *(uint8_t*)0x7fff00200a3d = 0x0;
    *(uint8_t*)0x7fff00200a3c = 0x0;
    *(uint8_t*)0x7fff00200a3b = 0x0;
    *(uint8_t*)0x7fff00200a3a = 0x0;
    *(uint8_t*)0x7fff00200a39 = 0x0;
    *(uint8_t*)0x7fff00200a38 = 0x0;
    *(uint8_t*)0x7fff00200a37 = 0x0;
    *(uint8_t*)0x7fff00200a36 = 0x0;
    *(uint8_t*)0x7fff00200a35 = 0x0;
    *(uint8_t*)0x7fff00200a34 = 0x0;
    *(uint8_t*)0x7fff00200a33 = 0x0;
    *(uint8_t*)0x7fff00200a32 = 0x0;
    *(uint8_t*)0x7fff00200a31 = 0x0;
    *(uint128_t*)0x7fff00200a30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200a4f = 0x0;
    *(uint8_t*)0x7fff00200a4e = 0x0;
    *(uint8_t*)0x7fff00200a4d = 0x0;
    *(uint8_t*)0x7fff00200a4c = 0x0;
    *(uint8_t*)0x7fff00200a4b = 0x0;
    *(uint8_t*)0x7fff00200a4a = 0x0;
    *(uint8_t*)0x7fff00200a49 = 0x0;
    *(uint8_t*)0x7fff00200a48 = 0x0;
    *(uint8_t*)0x7fff00200a47 = 0x0;
    *(uint8_t*)0x7fff00200a46 = 0x0;
    *(uint8_t*)0x7fff00200a45 = 0x0;
    *(uint8_t*)0x7fff00200a44 = 0x0;
    *(uint8_t*)0x7fff00200a43 = 0x0;
    *(uint8_t*)0x7fff00200a42 = 0x0;
    *(uint8_t*)0x7fff00200a41 = 0x0;
    *(uint128_t*)0x7fff00200a40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200a5f = 0x0;
    *(uint8_t*)0x7fff00200a5e = 0x0;
    *(uint8_t*)0x7fff00200a5d = 0x0;
    *(uint8_t*)0x7fff00200a5c = 0x0;
    *(uint8_t*)0x7fff00200a5b = 0x0;
    *(uint8_t*)0x7fff00200a5a = 0x0;
    *(uint8_t*)0x7fff00200a59 = 0x0;
    *(uint8_t*)0x7fff00200a58 = 0x0;
    *(uint8_t*)0x7fff00200a57 = 0x0;
    *(uint8_t*)0x7fff00200a56 = 0x0;
    *(uint8_t*)0x7fff00200a55 = 0x0;
    *(uint8_t*)0x7fff00200a54 = 0x0;
    *(uint8_t*)0x7fff00200a53 = 0x0;
    *(uint8_t*)0x7fff00200a52 = 0x0;
    *(uint8_t*)0x7fff00200a51 = 0x0;
    *(uint128_t*)0x7fff00200a50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200a6f = 0x0;
    *(uint8_t*)0x7fff00200a6e = 0x0;
    *(uint8_t*)0x7fff00200a6d = 0x0;
    *(uint8_t*)0x7fff00200a6c = 0x0;
    *(uint8_t*)0x7fff00200a6b = 0x0;
    *(uint8_t*)0x7fff00200a6a = 0x0;
    *(uint8_t*)0x7fff00200a69 = 0x0;
    *(uint8_t*)0x7fff00200a68 = 0x0;
    *(uint8_t*)0x7fff00200a67 = 0x0;
    *(uint8_t*)0x7fff00200a66 = 0x0;
    *(uint8_t*)0x7fff00200a65 = 0x0;
    *(uint8_t*)0x7fff00200a64 = 0x0;
    *(uint8_t*)0x7fff00200a63 = 0x0;
    *(uint8_t*)0x7fff00200a62 = 0x0;
    *(uint8_t*)0x7fff00200a61 = 0x0;
    *(uint128_t*)0x7fff00200a60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t307;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200a7f = 0x0;
    *(uint8_t*)0x7fff00200a7e = 0x0;
    *(uint8_t*)0x7fff00200a7d = 0x0;
    *(uint8_t*)0x7fff00200a7c = 0x0;
    *(uint8_t*)0x7fff00200a7b = 0x0;
    *(uint8_t*)0x7fff00200a7a = 0x0;
    *(uint8_t*)0x7fff00200a79 = 0x0;
    *(uint8_t*)0x7fff00200a78 = 0x0;
    *(uint8_t*)0x7fff00200a77 = 0x0;
    *(uint8_t*)0x7fff00200a76 = 0x0;
    *(uint8_t*)0x7fff00200a75 = 0x0;
    *(uint8_t*)0x7fff00200a74 = 0x0;
    *(uint8_t*)0x7fff00200a73 = 0x0;
    *(uint8_t*)0x7fff00200a72 = 0x0;
    *(uint8_t*)0x7fff00200a71 = 0x0;
    *(uint128_t*)0x7fff00200a70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a8f = 0x0;
    *(uint8_t*)0x7fff00200a8e = 0x0;
    *(uint8_t*)0x7fff00200a8d = 0x0;
    *(uint8_t*)0x7fff00200a8c = 0x0;
    *(uint8_t*)0x7fff00200a8b = 0x0;
    *(uint8_t*)0x7fff00200a8a = 0x0;
    *(uint8_t*)0x7fff00200a89 = 0x0;
    *(uint8_t*)0x7fff00200a88 = 0x0;
    *(uint8_t*)0x7fff00200a87 = 0x0;
    *(uint8_t*)0x7fff00200a86 = 0x0;
    *(uint8_t*)0x7fff00200a85 = 0x0;
    *(uint8_t*)0x7fff00200a84 = 0x0;
    *(uint8_t*)0x7fff00200a83 = 0x0;
    *(uint8_t*)0x7fff00200a82 = 0x0;
    *(uint8_t*)0x7fff00200a81 = 0x0;
    *(uint128_t*)0x7fff00200a80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a9f = 0x0;
    *(uint8_t*)0x7fff00200a9e = 0x0;
    *(uint8_t*)0x7fff00200a9d = 0x0;
    *(uint8_t*)0x7fff00200a9c = 0x0;
    *(uint8_t*)0x7fff00200a9b = 0x0;
    *(uint8_t*)0x7fff00200a9a = 0x0;
    *(uint8_t*)0x7fff00200a99 = 0x0;
    *(uint8_t*)0x7fff00200a98 = 0x0;
    *(uint8_t*)0x7fff00200a97 = 0x0;
    *(uint8_t*)0x7fff00200a96 = 0x0;
    *(uint8_t*)0x7fff00200a95 = 0x0;
    *(uint8_t*)0x7fff00200a94 = 0x0;
    *(uint8_t*)0x7fff00200a93 = 0x0;
    *(uint8_t*)0x7fff00200a92 = 0x0;
    *(uint8_t*)0x7fff00200a91 = 0x0;
    *(uint128_t*)0x7fff00200a90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200aaf = 0x0;
    *(uint8_t*)0x7fff00200aae = 0x0;
    *(uint8_t*)0x7fff00200aad = 0x0;
    *(uint8_t*)0x7fff00200aac = 0x0;
    *(uint8_t*)0x7fff00200aab = 0x0;
    *(uint8_t*)0x7fff00200aaa = 0x0;
    *(uint8_t*)0x7fff00200aa9 = 0x0;
    *(uint8_t*)0x7fff00200aa8 = 0x0;
    *(uint8_t*)0x7fff00200aa7 = 0x0;
    *(uint8_t*)0x7fff00200aa6 = 0x0;
    *(uint8_t*)0x7fff00200aa5 = 0x0;
    *(uint8_t*)0x7fff00200aa4 = 0x0;
    *(uint8_t*)0x7fff00200aa3 = 0x0;
    *(uint8_t*)0x7fff00200aa2 = 0x0;
    *(uint8_t*)0x7fff00200aa1 = 0x0;
    *(uint128_t*)0x7fff00200aa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200abf = 0x0;
    *(uint8_t*)0x7fff00200abe = 0x0;
    *(uint8_t*)0x7fff00200abd = 0x0;
    *(uint8_t*)0x7fff00200abc = 0x0;
    *(uint8_t*)0x7fff00200abb = 0x0;
    *(uint8_t*)0x7fff00200aba = 0x0;
    *(uint8_t*)0x7fff00200ab9 = 0x0;
    *(uint8_t*)0x7fff00200ab8 = 0x0;
    *(uint8_t*)0x7fff00200ab7 = 0x0;
    *(uint8_t*)0x7fff00200ab6 = 0x0;
    *(uint8_t*)0x7fff00200ab5 = 0x0;
    *(uint8_t*)0x7fff00200ab4 = 0x0;
    *(uint8_t*)0x7fff00200ab3 = 0x0;
    *(uint8_t*)0x7fff00200ab2 = 0x0;
    *(uint8_t*)0x7fff00200ab1 = 0x0;
    *(uint128_t*)0x7fff00200ab0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200acf = 0x0;
    *(uint8_t*)0x7fff00200ace = 0x0;
    *(uint8_t*)0x7fff00200acd = 0x0;
    *(uint8_t*)0x7fff00200acc = 0x0;
    *(uint8_t*)0x7fff00200acb = 0x0;
    *(uint8_t*)0x7fff00200aca = 0x0;
    *(uint8_t*)0x7fff00200ac9 = 0x0;
    *(uint8_t*)0x7fff00200ac8 = 0x0;
    *(uint8_t*)0x7fff00200ac7 = 0x0;
    *(uint8_t*)0x7fff00200ac6 = 0x0;
    *(uint8_t*)0x7fff00200ac5 = 0x0;
    *(uint8_t*)0x7fff00200ac4 = 0x0;
    *(uint8_t*)0x7fff00200ac3 = 0x0;
    *(uint8_t*)0x7fff00200ac2 = 0x0;
    *(uint8_t*)0x7fff00200ac1 = 0x0;
    *(uint128_t*)0x7fff00200ac0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200adf = 0x0;
    *(uint8_t*)0x7fff00200ade = 0x0;
    *(uint8_t*)0x7fff00200add = 0x0;
    *(uint8_t*)0x7fff00200adc = 0x0;
    *(uint8_t*)0x7fff00200adb = 0x0;
    *(uint8_t*)0x7fff00200ada = 0x0;
    *(uint8_t*)0x7fff00200ad9 = 0x0;
    *(uint8_t*)0x7fff00200ad8 = 0x0;
    *(uint8_t*)0x7fff00200ad7 = 0x0;
    *(uint8_t*)0x7fff00200ad6 = 0x0;
    *(uint8_t*)0x7fff00200ad5 = 0x0;
    *(uint8_t*)0x7fff00200ad4 = 0x0;
    *(uint8_t*)0x7fff00200ad3 = 0x0;
    *(uint8_t*)0x7fff00200ad2 = 0x0;
    *(uint8_t*)0x7fff00200ad1 = 0x0;
    *(uint128_t*)0x7fff00200ad0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200aef = 0x0;
    *(uint8_t*)0x7fff00200aee = 0x0;
    *(uint8_t*)0x7fff00200aed = 0x0;
    *(uint8_t*)0x7fff00200aec = 0x0;
    *(uint8_t*)0x7fff00200aeb = 0x0;
    *(uint8_t*)0x7fff00200aea = 0x0;
    *(uint8_t*)0x7fff00200ae9 = 0x0;
    *(uint8_t*)0x7fff00200ae8 = 0x0;
    *(uint8_t*)0x7fff00200ae7 = 0x0;
    *(uint8_t*)0x7fff00200ae6 = 0x0;
    *(uint8_t*)0x7fff00200ae5 = 0x0;
    *(uint8_t*)0x7fff00200ae4 = 0x0;
    *(uint8_t*)0x7fff00200ae3 = 0x0;
    *(uint8_t*)0x7fff00200ae2 = 0x0;
    *(uint8_t*)0x7fff00200ae1 = 0x0;
    *(uint128_t*)0x7fff00200ae0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t308;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200aff = 0x0;
    *(uint8_t*)0x7fff00200afe = 0x0;
    *(uint8_t*)0x7fff00200afd = 0x0;
    *(uint8_t*)0x7fff00200afc = 0x0;
    *(uint8_t*)0x7fff00200afb = 0x0;
    *(uint8_t*)0x7fff00200afa = 0x0;
    *(uint8_t*)0x7fff00200af9 = 0x0;
    *(uint8_t*)0x7fff00200af8 = 0x0;
    *(uint8_t*)0x7fff00200af7 = 0x0;
    *(uint8_t*)0x7fff00200af6 = 0x0;
    *(uint8_t*)0x7fff00200af5 = 0x0;
    *(uint8_t*)0x7fff00200af4 = 0x0;
    *(uint8_t*)0x7fff00200af3 = 0x0;
    *(uint8_t*)0x7fff00200af2 = 0x0;
    *(uint8_t*)0x7fff00200af1 = 0x0;
    *(uint128_t*)0x7fff00200af0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b0f = 0x0;
    *(uint8_t*)0x7fff00200b0e = 0x0;
    *(uint8_t*)0x7fff00200b0d = 0x0;
    *(uint8_t*)0x7fff00200b0c = 0x0;
    *(uint8_t*)0x7fff00200b0b = 0x0;
    *(uint8_t*)0x7fff00200b0a = 0x0;
    *(uint8_t*)0x7fff00200b09 = 0x0;
    *(uint8_t*)0x7fff00200b08 = 0x0;
    *(uint8_t*)0x7fff00200b07 = 0x0;
    *(uint8_t*)0x7fff00200b06 = 0x0;
    *(uint8_t*)0x7fff00200b05 = 0x0;
    *(uint8_t*)0x7fff00200b04 = 0x0;
    *(uint8_t*)0x7fff00200b03 = 0x0;
    *(uint8_t*)0x7fff00200b02 = 0x0;
    *(uint8_t*)0x7fff00200b01 = 0x0;
    *(uint128_t*)0x7fff00200b00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b1f = 0x0;
    *(uint8_t*)0x7fff00200b1e = 0x0;
    *(uint8_t*)0x7fff00200b1d = 0x0;
    *(uint8_t*)0x7fff00200b1c = 0x0;
    *(uint8_t*)0x7fff00200b1b = 0x0;
    *(uint8_t*)0x7fff00200b1a = 0x0;
    *(uint8_t*)0x7fff00200b19 = 0x0;
    *(uint8_t*)0x7fff00200b18 = 0x0;
    *(uint8_t*)0x7fff00200b17 = 0x0;
    *(uint8_t*)0x7fff00200b16 = 0x0;
    *(uint8_t*)0x7fff00200b15 = 0x0;
    *(uint8_t*)0x7fff00200b14 = 0x0;
    *(uint8_t*)0x7fff00200b13 = 0x0;
    *(uint8_t*)0x7fff00200b12 = 0x0;
    *(uint8_t*)0x7fff00200b11 = 0x0;
    *(uint128_t*)0x7fff00200b10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200b2f = 0x0;
    *(uint8_t*)0x7fff00200b2e = 0x0;
    *(uint8_t*)0x7fff00200b2d = 0x0;
    *(uint8_t*)0x7fff00200b2c = 0x0;
    *(uint8_t*)0x7fff00200b2b = 0x0;
    *(uint8_t*)0x7fff00200b2a = 0x0;
    *(uint8_t*)0x7fff00200b29 = 0x0;
    *(uint8_t*)0x7fff00200b28 = 0x0;
    *(uint8_t*)0x7fff00200b27 = 0x0;
    *(uint8_t*)0x7fff00200b26 = 0x0;
    *(uint8_t*)0x7fff00200b25 = 0x0;
    *(uint8_t*)0x7fff00200b24 = 0x0;
    *(uint8_t*)0x7fff00200b23 = 0x0;
    *(uint8_t*)0x7fff00200b22 = 0x0;
    *(uint8_t*)0x7fff00200b21 = 0x0;
    *(uint128_t*)0x7fff00200b20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200b3f = 0x0;
    *(uint8_t*)0x7fff00200b3e = 0x0;
    *(uint8_t*)0x7fff00200b3d = 0x0;
    *(uint8_t*)0x7fff00200b3c = 0x0;
    *(uint8_t*)0x7fff00200b3b = 0x0;
    *(uint8_t*)0x7fff00200b3a = 0x0;
    *(uint8_t*)0x7fff00200b39 = 0x0;
    *(uint8_t*)0x7fff00200b38 = 0x0;
    *(uint8_t*)0x7fff00200b37 = 0x0;
    *(uint8_t*)0x7fff00200b36 = 0x0;
    *(uint8_t*)0x7fff00200b35 = 0x0;
    *(uint8_t*)0x7fff00200b34 = 0x0;
    *(uint8_t*)0x7fff00200b33 = 0x0;
    *(uint8_t*)0x7fff00200b32 = 0x0;
    *(uint8_t*)0x7fff00200b31 = 0x0;
    *(uint128_t*)0x7fff00200b30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200b4f = 0x0;
    *(uint8_t*)0x7fff00200b4e = 0x0;
    *(uint8_t*)0x7fff00200b4d = 0x0;
    *(uint8_t*)0x7fff00200b4c = 0x0;
    *(uint8_t*)0x7fff00200b4b = 0x0;
    *(uint8_t*)0x7fff00200b4a = 0x0;
    *(uint8_t*)0x7fff00200b49 = 0x0;
    *(uint8_t*)0x7fff00200b48 = 0x0;
    *(uint8_t*)0x7fff00200b47 = 0x0;
    *(uint8_t*)0x7fff00200b46 = 0x0;
    *(uint8_t*)0x7fff00200b45 = 0x0;
    *(uint8_t*)0x7fff00200b44 = 0x0;
    *(uint8_t*)0x7fff00200b43 = 0x0;
    *(uint8_t*)0x7fff00200b42 = 0x0;
    *(uint8_t*)0x7fff00200b41 = 0x0;
    *(uint128_t*)0x7fff00200b40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200b5f = 0x0;
    *(uint8_t*)0x7fff00200b5e = 0x0;
    *(uint8_t*)0x7fff00200b5d = 0x0;
    *(uint8_t*)0x7fff00200b5c = 0x0;
    *(uint8_t*)0x7fff00200b5b = 0x0;
    *(uint8_t*)0x7fff00200b5a = 0x0;
    *(uint8_t*)0x7fff00200b59 = 0x0;
    *(uint8_t*)0x7fff00200b58 = 0x0;
    *(uint8_t*)0x7fff00200b57 = 0x0;
    *(uint8_t*)0x7fff00200b56 = 0x0;
    *(uint8_t*)0x7fff00200b55 = 0x0;
    *(uint8_t*)0x7fff00200b54 = 0x0;
    *(uint8_t*)0x7fff00200b53 = 0x0;
    *(uint8_t*)0x7fff00200b52 = 0x0;
    *(uint8_t*)0x7fff00200b51 = 0x0;
    *(uint128_t*)0x7fff00200b50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200b6f = 0x0;
    *(uint8_t*)0x7fff00200b6e = 0x0;
    *(uint8_t*)0x7fff00200b6d = 0x0;
    *(uint8_t*)0x7fff00200b6c = 0x0;
    *(uint8_t*)0x7fff00200b6b = 0x0;
    *(uint8_t*)0x7fff00200b6a = 0x0;
    *(uint8_t*)0x7fff00200b69 = 0x0;
    *(uint8_t*)0x7fff00200b68 = 0x0;
    *(uint8_t*)0x7fff00200b67 = 0x0;
    *(uint8_t*)0x7fff00200b66 = 0x0;
    *(uint8_t*)0x7fff00200b65 = 0x0;
    *(uint8_t*)0x7fff00200b64 = 0x0;
    *(uint8_t*)0x7fff00200b63 = 0x0;
    *(uint8_t*)0x7fff00200b62 = 0x0;
    *(uint8_t*)0x7fff00200b61 = 0x0;
    *(uint128_t*)0x7fff00200b60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t309;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200b7f = 0x0;
    *(uint8_t*)0x7fff00200b7e = 0x0;
    *(uint8_t*)0x7fff00200b7d = 0x0;
    *(uint8_t*)0x7fff00200b7c = 0x0;
    *(uint8_t*)0x7fff00200b7b = 0x0;
    *(uint8_t*)0x7fff00200b7a = 0x0;
    *(uint8_t*)0x7fff00200b79 = 0x0;
    *(uint8_t*)0x7fff00200b78 = 0x0;
    *(uint8_t*)0x7fff00200b77 = 0x0;
    *(uint8_t*)0x7fff00200b76 = 0x0;
    *(uint8_t*)0x7fff00200b75 = 0x0;
    *(uint8_t*)0x7fff00200b74 = 0x0;
    *(uint8_t*)0x7fff00200b73 = 0x0;
    *(uint8_t*)0x7fff00200b72 = 0x0;
    *(uint8_t*)0x7fff00200b71 = 0x0;
    *(uint128_t*)0x7fff00200b70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b8f = 0x0;
    *(uint8_t*)0x7fff00200b8e = 0x0;
    *(uint8_t*)0x7fff00200b8d = 0x0;
    *(uint8_t*)0x7fff00200b8c = 0x0;
    *(uint8_t*)0x7fff00200b8b = 0x0;
    *(uint8_t*)0x7fff00200b8a = 0x0;
    *(uint8_t*)0x7fff00200b89 = 0x0;
    *(uint8_t*)0x7fff00200b88 = 0x0;
    *(uint8_t*)0x7fff00200b87 = 0x0;
    *(uint8_t*)0x7fff00200b86 = 0x0;
    *(uint8_t*)0x7fff00200b85 = 0x0;
    *(uint8_t*)0x7fff00200b84 = 0x0;
    *(uint8_t*)0x7fff00200b83 = 0x0;
    *(uint8_t*)0x7fff00200b82 = 0x0;
    *(uint8_t*)0x7fff00200b81 = 0x0;
    *(uint128_t*)0x7fff00200b80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b9f = 0x0;
    *(uint8_t*)0x7fff00200b9e = 0x0;
    *(uint8_t*)0x7fff00200b9d = 0x0;
    *(uint8_t*)0x7fff00200b9c = 0x0;
    *(uint8_t*)0x7fff00200b9b = 0x0;
    *(uint8_t*)0x7fff00200b9a = 0x0;
    *(uint8_t*)0x7fff00200b99 = 0x0;
    *(uint8_t*)0x7fff00200b98 = 0x0;
    *(uint8_t*)0x7fff00200b97 = 0x0;
    *(uint8_t*)0x7fff00200b96 = 0x0;
    *(uint8_t*)0x7fff00200b95 = 0x0;
    *(uint8_t*)0x7fff00200b94 = 0x0;
    *(uint8_t*)0x7fff00200b93 = 0x0;
    *(uint8_t*)0x7fff00200b92 = 0x0;
    *(uint8_t*)0x7fff00200b91 = 0x0;
    *(uint128_t*)0x7fff00200b90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200baf = 0x0;
    *(uint8_t*)0x7fff00200bae = 0x0;
    *(uint8_t*)0x7fff00200bad = 0x0;
    *(uint8_t*)0x7fff00200bac = 0x0;
    *(uint8_t*)0x7fff00200bab = 0x0;
    *(uint8_t*)0x7fff00200baa = 0x0;
    *(uint8_t*)0x7fff00200ba9 = 0x0;
    *(uint8_t*)0x7fff00200ba8 = 0x0;
    *(uint8_t*)0x7fff00200ba7 = 0x0;
    *(uint8_t*)0x7fff00200ba6 = 0x0;
    *(uint8_t*)0x7fff00200ba5 = 0x0;
    *(uint8_t*)0x7fff00200ba4 = 0x0;
    *(uint8_t*)0x7fff00200ba3 = 0x0;
    *(uint8_t*)0x7fff00200ba2 = 0x0;
    *(uint8_t*)0x7fff00200ba1 = 0x0;
    *(uint128_t*)0x7fff00200ba0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200bbf = 0x0;
    *(uint8_t*)0x7fff00200bbe = 0x0;
    *(uint8_t*)0x7fff00200bbd = 0x0;
    *(uint8_t*)0x7fff00200bbc = 0x0;
    *(uint8_t*)0x7fff00200bbb = 0x0;
    *(uint8_t*)0x7fff00200bba = 0x0;
    *(uint8_t*)0x7fff00200bb9 = 0x0;
    *(uint8_t*)0x7fff00200bb8 = 0x0;
    *(uint8_t*)0x7fff00200bb7 = 0x0;
    *(uint8_t*)0x7fff00200bb6 = 0x0;
    *(uint8_t*)0x7fff00200bb5 = 0x0;
    *(uint8_t*)0x7fff00200bb4 = 0x0;
    *(uint8_t*)0x7fff00200bb3 = 0x0;
    *(uint8_t*)0x7fff00200bb2 = 0x0;
    *(uint8_t*)0x7fff00200bb1 = 0x0;
    *(uint128_t*)0x7fff00200bb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200bcf = 0x0;
    *(uint8_t*)0x7fff00200bce = 0x0;
    *(uint8_t*)0x7fff00200bcd = 0x0;
    *(uint8_t*)0x7fff00200bcc = 0x0;
    *(uint8_t*)0x7fff00200bcb = 0x0;
    *(uint8_t*)0x7fff00200bca = 0x0;
    *(uint8_t*)0x7fff00200bc9 = 0x0;
    *(uint8_t*)0x7fff00200bc8 = 0x0;
    *(uint8_t*)0x7fff00200bc7 = 0x0;
    *(uint8_t*)0x7fff00200bc6 = 0x0;
    *(uint8_t*)0x7fff00200bc5 = 0x0;
    *(uint8_t*)0x7fff00200bc4 = 0x0;
    *(uint8_t*)0x7fff00200bc3 = 0x0;
    *(uint8_t*)0x7fff00200bc2 = 0x0;
    *(uint8_t*)0x7fff00200bc1 = 0x0;
    *(uint128_t*)0x7fff00200bc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200bdf = 0x0;
    *(uint8_t*)0x7fff00200bde = 0x0;
    *(uint8_t*)0x7fff00200bdd = 0x0;
    *(uint8_t*)0x7fff00200bdc = 0x0;
    *(uint8_t*)0x7fff00200bdb = 0x0;
    *(uint8_t*)0x7fff00200bda = 0x0;
    *(uint8_t*)0x7fff00200bd9 = 0x0;
    *(uint8_t*)0x7fff00200bd8 = 0x0;
    *(uint8_t*)0x7fff00200bd7 = 0x0;
    *(uint8_t*)0x7fff00200bd6 = 0x0;
    *(uint8_t*)0x7fff00200bd5 = 0x0;
    *(uint8_t*)0x7fff00200bd4 = 0x0;
    *(uint8_t*)0x7fff00200bd3 = 0x0;
    *(uint8_t*)0x7fff00200bd2 = 0x0;
    *(uint8_t*)0x7fff00200bd1 = 0x0;
    *(uint128_t*)0x7fff00200bd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200bef = 0x0;
    *(uint8_t*)0x7fff00200bee = 0x0;
    *(uint8_t*)0x7fff00200bed = 0x0;
    *(uint8_t*)0x7fff00200bec = 0x0;
    *(uint8_t*)0x7fff00200beb = 0x0;
    *(uint8_t*)0x7fff00200bea = 0x0;
    *(uint8_t*)0x7fff00200be9 = 0x0;
    *(uint8_t*)0x7fff00200be8 = 0x0;
    *(uint8_t*)0x7fff00200be7 = 0x0;
    *(uint8_t*)0x7fff00200be6 = 0x0;
    *(uint8_t*)0x7fff00200be5 = 0x0;
    *(uint8_t*)0x7fff00200be4 = 0x0;
    *(uint8_t*)0x7fff00200be3 = 0x0;
    *(uint8_t*)0x7fff00200be2 = 0x0;
    *(uint8_t*)0x7fff00200be1 = 0x0;
    *(uint128_t*)0x7fff00200be0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t310;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200bff = 0x0;
    *(uint8_t*)0x7fff00200bfe = 0x0;
    *(uint8_t*)0x7fff00200bfd = 0x0;
    *(uint8_t*)0x7fff00200bfc = 0x0;
    *(uint8_t*)0x7fff00200bfb = 0x0;
    *(uint8_t*)0x7fff00200bfa = 0x0;
    *(uint8_t*)0x7fff00200bf9 = 0x0;
    *(uint8_t*)0x7fff00200bf8 = 0x0;
    *(uint8_t*)0x7fff00200bf7 = 0x0;
    *(uint8_t*)0x7fff00200bf6 = 0x0;
    *(uint8_t*)0x7fff00200bf5 = 0x0;
    *(uint8_t*)0x7fff00200bf4 = 0x0;
    *(uint8_t*)0x7fff00200bf3 = 0x0;
    *(uint8_t*)0x7fff00200bf2 = 0x0;
    *(uint8_t*)0x7fff00200bf1 = 0x0;
    *(uint128_t*)0x7fff00200bf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c0f = 0x0;
    *(uint8_t*)0x7fff00200c0e = 0x0;
    *(uint8_t*)0x7fff00200c0d = 0x0;
    *(uint8_t*)0x7fff00200c0c = 0x0;
    *(uint8_t*)0x7fff00200c0b = 0x0;
    *(uint8_t*)0x7fff00200c0a = 0x0;
    *(uint8_t*)0x7fff00200c09 = 0x0;
    *(uint8_t*)0x7fff00200c08 = 0x0;
    *(uint8_t*)0x7fff00200c07 = 0x0;
    *(uint8_t*)0x7fff00200c06 = 0x0;
    *(uint8_t*)0x7fff00200c05 = 0x0;
    *(uint8_t*)0x7fff00200c04 = 0x0;
    *(uint8_t*)0x7fff00200c03 = 0x0;
    *(uint8_t*)0x7fff00200c02 = 0x0;
    *(uint8_t*)0x7fff00200c01 = 0x0;
    *(uint128_t*)0x7fff00200c00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c1f = 0x0;
    *(uint8_t*)0x7fff00200c1e = 0x0;
    *(uint8_t*)0x7fff00200c1d = 0x0;
    *(uint8_t*)0x7fff00200c1c = 0x0;
    *(uint8_t*)0x7fff00200c1b = 0x0;
    *(uint8_t*)0x7fff00200c1a = 0x0;
    *(uint8_t*)0x7fff00200c19 = 0x0;
    *(uint8_t*)0x7fff00200c18 = 0x0;
    *(uint8_t*)0x7fff00200c17 = 0x0;
    *(uint8_t*)0x7fff00200c16 = 0x0;
    *(uint8_t*)0x7fff00200c15 = 0x0;
    *(uint8_t*)0x7fff00200c14 = 0x0;
    *(uint8_t*)0x7fff00200c13 = 0x0;
    *(uint8_t*)0x7fff00200c12 = 0x0;
    *(uint8_t*)0x7fff00200c11 = 0x0;
    *(uint128_t*)0x7fff00200c10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200c2f = 0x0;
    *(uint8_t*)0x7fff00200c2e = 0x0;
    *(uint8_t*)0x7fff00200c2d = 0x0;
    *(uint8_t*)0x7fff00200c2c = 0x0;
    *(uint8_t*)0x7fff00200c2b = 0x0;
    *(uint8_t*)0x7fff00200c2a = 0x0;
    *(uint8_t*)0x7fff00200c29 = 0x0;
    *(uint8_t*)0x7fff00200c28 = 0x0;
    *(uint8_t*)0x7fff00200c27 = 0x0;
    *(uint8_t*)0x7fff00200c26 = 0x0;
    *(uint8_t*)0x7fff00200c25 = 0x0;
    *(uint8_t*)0x7fff00200c24 = 0x0;
    *(uint8_t*)0x7fff00200c23 = 0x0;
    *(uint8_t*)0x7fff00200c22 = 0x0;
    *(uint8_t*)0x7fff00200c21 = 0x0;
    *(uint128_t*)0x7fff00200c20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200c3f = 0x0;
    *(uint8_t*)0x7fff00200c3e = 0x0;
    *(uint8_t*)0x7fff00200c3d = 0x0;
    *(uint8_t*)0x7fff00200c3c = 0x0;
    *(uint8_t*)0x7fff00200c3b = 0x0;
    *(uint8_t*)0x7fff00200c3a = 0x0;
    *(uint8_t*)0x7fff00200c39 = 0x0;
    *(uint8_t*)0x7fff00200c38 = 0x0;
    *(uint8_t*)0x7fff00200c37 = 0x0;
    *(uint8_t*)0x7fff00200c36 = 0x0;
    *(uint8_t*)0x7fff00200c35 = 0x0;
    *(uint8_t*)0x7fff00200c34 = 0x0;
    *(uint8_t*)0x7fff00200c33 = 0x0;
    *(uint8_t*)0x7fff00200c32 = 0x0;
    *(uint8_t*)0x7fff00200c31 = 0x0;
    *(uint128_t*)0x7fff00200c30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200c4f = 0x0;
    *(uint8_t*)0x7fff00200c4e = 0x0;
    *(uint8_t*)0x7fff00200c4d = 0x0;
    *(uint8_t*)0x7fff00200c4c = 0x0;
    *(uint8_t*)0x7fff00200c4b = 0x0;
    *(uint8_t*)0x7fff00200c4a = 0x0;
    *(uint8_t*)0x7fff00200c49 = 0x0;
    *(uint8_t*)0x7fff00200c48 = 0x0;
    *(uint8_t*)0x7fff00200c47 = 0x0;
    *(uint8_t*)0x7fff00200c46 = 0x0;
    *(uint8_t*)0x7fff00200c45 = 0x0;
    *(uint8_t*)0x7fff00200c44 = 0x0;
    *(uint8_t*)0x7fff00200c43 = 0x0;
    *(uint8_t*)0x7fff00200c42 = 0x0;
    *(uint8_t*)0x7fff00200c41 = 0x0;
    *(uint128_t*)0x7fff00200c40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200c5f = 0x0;
    *(uint8_t*)0x7fff00200c5e = 0x0;
    *(uint8_t*)0x7fff00200c5d = 0x0;
    *(uint8_t*)0x7fff00200c5c = 0x0;
    *(uint8_t*)0x7fff00200c5b = 0x0;
    *(uint8_t*)0x7fff00200c5a = 0x0;
    *(uint8_t*)0x7fff00200c59 = 0x0;
    *(uint8_t*)0x7fff00200c58 = 0x0;
    *(uint8_t*)0x7fff00200c57 = 0x0;
    *(uint8_t*)0x7fff00200c56 = 0x0;
    *(uint8_t*)0x7fff00200c55 = 0x0;
    *(uint8_t*)0x7fff00200c54 = 0x0;
    *(uint8_t*)0x7fff00200c53 = 0x0;
    *(uint8_t*)0x7fff00200c52 = 0x0;
    *(uint8_t*)0x7fff00200c51 = 0x0;
    *(uint128_t*)0x7fff00200c50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200c6f = 0x0;
    *(uint8_t*)0x7fff00200c6e = 0x0;
    *(uint8_t*)0x7fff00200c6d = 0x0;
    *(uint8_t*)0x7fff00200c6c = 0x0;
    *(uint8_t*)0x7fff00200c6b = 0x0;
    *(uint8_t*)0x7fff00200c6a = 0x0;
    *(uint8_t*)0x7fff00200c69 = 0x0;
    *(uint8_t*)0x7fff00200c68 = 0x0;
    *(uint8_t*)0x7fff00200c67 = 0x0;
    *(uint8_t*)0x7fff00200c66 = 0x0;
    *(uint8_t*)0x7fff00200c65 = 0x0;
    *(uint8_t*)0x7fff00200c64 = 0x0;
    *(uint8_t*)0x7fff00200c63 = 0x0;
    *(uint8_t*)0x7fff00200c62 = 0x0;
    *(uint8_t*)0x7fff00200c61 = 0x0;
    *(uint128_t*)0x7fff00200c60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t311;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200c7f = 0x0;
    *(uint8_t*)0x7fff00200c7e = 0x0;
    *(uint8_t*)0x7fff00200c7d = 0x0;
    *(uint8_t*)0x7fff00200c7c = 0x0;
    *(uint8_t*)0x7fff00200c7b = 0x0;
    *(uint8_t*)0x7fff00200c7a = 0x0;
    *(uint8_t*)0x7fff00200c79 = 0x0;
    *(uint8_t*)0x7fff00200c78 = 0x0;
    *(uint8_t*)0x7fff00200c77 = 0x0;
    *(uint8_t*)0x7fff00200c76 = 0x0;
    *(uint8_t*)0x7fff00200c75 = 0x0;
    *(uint8_t*)0x7fff00200c74 = 0x0;
    *(uint8_t*)0x7fff00200c73 = 0x0;
    *(uint8_t*)0x7fff00200c72 = 0x0;
    *(uint8_t*)0x7fff00200c71 = 0x0;
    *(uint128_t*)0x7fff00200c70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c8f = 0x0;
    *(uint8_t*)0x7fff00200c8e = 0x0;
    *(uint8_t*)0x7fff00200c8d = 0x0;
    *(uint8_t*)0x7fff00200c8c = 0x0;
    *(uint8_t*)0x7fff00200c8b = 0x0;
    *(uint8_t*)0x7fff00200c8a = 0x0;
    *(uint8_t*)0x7fff00200c89 = 0x0;
    *(uint8_t*)0x7fff00200c88 = 0x0;
    *(uint8_t*)0x7fff00200c87 = 0x0;
    *(uint8_t*)0x7fff00200c86 = 0x0;
    *(uint8_t*)0x7fff00200c85 = 0x0;
    *(uint8_t*)0x7fff00200c84 = 0x0;
    *(uint8_t*)0x7fff00200c83 = 0x0;
    *(uint8_t*)0x7fff00200c82 = 0x0;
    *(uint8_t*)0x7fff00200c81 = 0x0;
    *(uint128_t*)0x7fff00200c80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c9f = 0x0;
    *(uint8_t*)0x7fff00200c9e = 0x0;
    *(uint8_t*)0x7fff00200c9d = 0x0;
    *(uint8_t*)0x7fff00200c9c = 0x0;
    *(uint8_t*)0x7fff00200c9b = 0x0;
    *(uint8_t*)0x7fff00200c9a = 0x0;
    *(uint8_t*)0x7fff00200c99 = 0x0;
    *(uint8_t*)0x7fff00200c98 = 0x0;
    *(uint8_t*)0x7fff00200c97 = 0x0;
    *(uint8_t*)0x7fff00200c96 = 0x0;
    *(uint8_t*)0x7fff00200c95 = 0x0;
    *(uint8_t*)0x7fff00200c94 = 0x0;
    *(uint8_t*)0x7fff00200c93 = 0x0;
    *(uint8_t*)0x7fff00200c92 = 0x0;
    *(uint8_t*)0x7fff00200c91 = 0x0;
    *(uint128_t*)0x7fff00200c90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200caf = 0x0;
    *(uint8_t*)0x7fff00200cae = 0x0;
    *(uint8_t*)0x7fff00200cad = 0x0;
    *(uint8_t*)0x7fff00200cac = 0x0;
    *(uint8_t*)0x7fff00200cab = 0x0;
    *(uint8_t*)0x7fff00200caa = 0x0;
    *(uint8_t*)0x7fff00200ca9 = 0x0;
    *(uint8_t*)0x7fff00200ca8 = 0x0;
    *(uint8_t*)0x7fff00200ca7 = 0x0;
    *(uint8_t*)0x7fff00200ca6 = 0x0;
    *(uint8_t*)0x7fff00200ca5 = 0x0;
    *(uint8_t*)0x7fff00200ca4 = 0x0;
    *(uint8_t*)0x7fff00200ca3 = 0x0;
    *(uint8_t*)0x7fff00200ca2 = 0x0;
    *(uint8_t*)0x7fff00200ca1 = 0x0;
    *(uint128_t*)0x7fff00200ca0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200cbf = 0x0;
    *(uint8_t*)0x7fff00200cbe = 0x0;
    *(uint8_t*)0x7fff00200cbd = 0x0;
    *(uint8_t*)0x7fff00200cbc = 0x0;
    *(uint8_t*)0x7fff00200cbb = 0x0;
    *(uint8_t*)0x7fff00200cba = 0x0;
    *(uint8_t*)0x7fff00200cb9 = 0x0;
    *(uint8_t*)0x7fff00200cb8 = 0x0;
    *(uint8_t*)0x7fff00200cb7 = 0x0;
    *(uint8_t*)0x7fff00200cb6 = 0x0;
    *(uint8_t*)0x7fff00200cb5 = 0x0;
    *(uint8_t*)0x7fff00200cb4 = 0x0;
    *(uint8_t*)0x7fff00200cb3 = 0x0;
    *(uint8_t*)0x7fff00200cb2 = 0x0;
    *(uint8_t*)0x7fff00200cb1 = 0x0;
    *(uint128_t*)0x7fff00200cb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200ccf = 0x0;
    *(uint8_t*)0x7fff00200cce = 0x0;
    *(uint8_t*)0x7fff00200ccd = 0x0;
    *(uint8_t*)0x7fff00200ccc = 0x0;
    *(uint8_t*)0x7fff00200ccb = 0x0;
    *(uint8_t*)0x7fff00200cca = 0x0;
    *(uint8_t*)0x7fff00200cc9 = 0x0;
    *(uint8_t*)0x7fff00200cc8 = 0x0;
    *(uint8_t*)0x7fff00200cc7 = 0x0;
    *(uint8_t*)0x7fff00200cc6 = 0x0;
    *(uint8_t*)0x7fff00200cc5 = 0x0;
    *(uint8_t*)0x7fff00200cc4 = 0x0;
    *(uint8_t*)0x7fff00200cc3 = 0x0;
    *(uint8_t*)0x7fff00200cc2 = 0x0;
    *(uint8_t*)0x7fff00200cc1 = 0x0;
    *(uint128_t*)0x7fff00200cc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200cdf = 0x0;
    *(uint8_t*)0x7fff00200cde = 0x0;
    *(uint8_t*)0x7fff00200cdd = 0x0;
    *(uint8_t*)0x7fff00200cdc = 0x0;
    *(uint8_t*)0x7fff00200cdb = 0x0;
    *(uint8_t*)0x7fff00200cda = 0x0;
    *(uint8_t*)0x7fff00200cd9 = 0x0;
    *(uint8_t*)0x7fff00200cd8 = 0x0;
    *(uint8_t*)0x7fff00200cd7 = 0x0;
    *(uint8_t*)0x7fff00200cd6 = 0x0;
    *(uint8_t*)0x7fff00200cd5 = 0x0;
    *(uint8_t*)0x7fff00200cd4 = 0x0;
    *(uint8_t*)0x7fff00200cd3 = 0x0;
    *(uint8_t*)0x7fff00200cd2 = 0x0;
    *(uint8_t*)0x7fff00200cd1 = 0x0;
    *(uint128_t*)0x7fff00200cd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200cef = 0x0;
    *(uint8_t*)0x7fff00200cee = 0x0;
    *(uint8_t*)0x7fff00200ced = 0x0;
    *(uint8_t*)0x7fff00200cec = 0x0;
    *(uint8_t*)0x7fff00200ceb = 0x0;
    *(uint8_t*)0x7fff00200cea = 0x0;
    *(uint8_t*)0x7fff00200ce9 = 0x0;
    *(uint8_t*)0x7fff00200ce8 = 0x0;
    *(uint8_t*)0x7fff00200ce7 = 0x0;
    *(uint8_t*)0x7fff00200ce6 = 0x0;
    *(uint8_t*)0x7fff00200ce5 = 0x0;
    *(uint8_t*)0x7fff00200ce4 = 0x0;
    *(uint8_t*)0x7fff00200ce3 = 0x0;
    *(uint8_t*)0x7fff00200ce2 = 0x0;
    *(uint8_t*)0x7fff00200ce1 = 0x0;
    *(uint128_t*)0x7fff00200ce0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t312;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200cff = 0x0;
    *(uint8_t*)0x7fff00200cfe = 0x0;
    *(uint8_t*)0x7fff00200cfd = 0x0;
    *(uint8_t*)0x7fff00200cfc = 0x0;
    *(uint8_t*)0x7fff00200cfb = 0x0;
    *(uint8_t*)0x7fff00200cfa = 0x0;
    *(uint8_t*)0x7fff00200cf9 = 0x0;
    *(uint8_t*)0x7fff00200cf8 = 0x0;
    *(uint8_t*)0x7fff00200cf7 = 0x0;
    *(uint8_t*)0x7fff00200cf6 = 0x0;
    *(uint8_t*)0x7fff00200cf5 = 0x0;
    *(uint8_t*)0x7fff00200cf4 = 0x0;
    *(uint8_t*)0x7fff00200cf3 = 0x0;
    *(uint8_t*)0x7fff00200cf2 = 0x0;
    *(uint8_t*)0x7fff00200cf1 = 0x0;
    *(uint128_t*)0x7fff00200cf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d0f = 0x0;
    *(uint8_t*)0x7fff00200d0e = 0x0;
    *(uint8_t*)0x7fff00200d0d = 0x0;
    *(uint8_t*)0x7fff00200d0c = 0x0;
    *(uint8_t*)0x7fff00200d0b = 0x0;
    *(uint8_t*)0x7fff00200d0a = 0x0;
    *(uint8_t*)0x7fff00200d09 = 0x0;
    *(uint8_t*)0x7fff00200d08 = 0x0;
    *(uint8_t*)0x7fff00200d07 = 0x0;
    *(uint8_t*)0x7fff00200d06 = 0x0;
    *(uint8_t*)0x7fff00200d05 = 0x0;
    *(uint8_t*)0x7fff00200d04 = 0x0;
    *(uint8_t*)0x7fff00200d03 = 0x0;
    *(uint8_t*)0x7fff00200d02 = 0x0;
    *(uint8_t*)0x7fff00200d01 = 0x0;
    *(uint128_t*)0x7fff00200d00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d1f = 0x0;
    *(uint8_t*)0x7fff00200d1e = 0x0;
    *(uint8_t*)0x7fff00200d1d = 0x0;
    *(uint8_t*)0x7fff00200d1c = 0x0;
    *(uint8_t*)0x7fff00200d1b = 0x0;
    *(uint8_t*)0x7fff00200d1a = 0x0;
    *(uint8_t*)0x7fff00200d19 = 0x0;
    *(uint8_t*)0x7fff00200d18 = 0x0;
    *(uint8_t*)0x7fff00200d17 = 0x0;
    *(uint8_t*)0x7fff00200d16 = 0x0;
    *(uint8_t*)0x7fff00200d15 = 0x0;
    *(uint8_t*)0x7fff00200d14 = 0x0;
    *(uint8_t*)0x7fff00200d13 = 0x0;
    *(uint8_t*)0x7fff00200d12 = 0x0;
    *(uint8_t*)0x7fff00200d11 = 0x0;
    *(uint128_t*)0x7fff00200d10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200d2f = 0x0;
    *(uint8_t*)0x7fff00200d2e = 0x0;
    *(uint8_t*)0x7fff00200d2d = 0x0;
    *(uint8_t*)0x7fff00200d2c = 0x0;
    *(uint8_t*)0x7fff00200d2b = 0x0;
    *(uint8_t*)0x7fff00200d2a = 0x0;
    *(uint8_t*)0x7fff00200d29 = 0x0;
    *(uint8_t*)0x7fff00200d28 = 0x0;
    *(uint8_t*)0x7fff00200d27 = 0x0;
    *(uint8_t*)0x7fff00200d26 = 0x0;
    *(uint8_t*)0x7fff00200d25 = 0x0;
    *(uint8_t*)0x7fff00200d24 = 0x0;
    *(uint8_t*)0x7fff00200d23 = 0x0;
    *(uint8_t*)0x7fff00200d22 = 0x0;
    *(uint8_t*)0x7fff00200d21 = 0x0;
    *(uint128_t*)0x7fff00200d20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200d3f = 0x0;
    *(uint8_t*)0x7fff00200d3e = 0x0;
    *(uint8_t*)0x7fff00200d3d = 0x0;
    *(uint8_t*)0x7fff00200d3c = 0x0;
    *(uint8_t*)0x7fff00200d3b = 0x0;
    *(uint8_t*)0x7fff00200d3a = 0x0;
    *(uint8_t*)0x7fff00200d39 = 0x0;
    *(uint8_t*)0x7fff00200d38 = 0x0;
    *(uint8_t*)0x7fff00200d37 = 0x0;
    *(uint8_t*)0x7fff00200d36 = 0x0;
    *(uint8_t*)0x7fff00200d35 = 0x0;
    *(uint8_t*)0x7fff00200d34 = 0x0;
    *(uint8_t*)0x7fff00200d33 = 0x0;
    *(uint8_t*)0x7fff00200d32 = 0x0;
    *(uint8_t*)0x7fff00200d31 = 0x0;
    *(uint128_t*)0x7fff00200d30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200d4f = 0x0;
    *(uint8_t*)0x7fff00200d4e = 0x0;
    *(uint8_t*)0x7fff00200d4d = 0x0;
    *(uint8_t*)0x7fff00200d4c = 0x0;
    *(uint8_t*)0x7fff00200d4b = 0x0;
    *(uint8_t*)0x7fff00200d4a = 0x0;
    *(uint8_t*)0x7fff00200d49 = 0x0;
    *(uint8_t*)0x7fff00200d48 = 0x0;
    *(uint8_t*)0x7fff00200d47 = 0x0;
    *(uint8_t*)0x7fff00200d46 = 0x0;
    *(uint8_t*)0x7fff00200d45 = 0x0;
    *(uint8_t*)0x7fff00200d44 = 0x0;
    *(uint8_t*)0x7fff00200d43 = 0x0;
    *(uint8_t*)0x7fff00200d42 = 0x0;
    *(uint8_t*)0x7fff00200d41 = 0x0;
    *(uint128_t*)0x7fff00200d40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200d5f = 0x0;
    *(uint8_t*)0x7fff00200d5e = 0x0;
    *(uint8_t*)0x7fff00200d5d = 0x0;
    *(uint8_t*)0x7fff00200d5c = 0x0;
    *(uint8_t*)0x7fff00200d5b = 0x0;
    *(uint8_t*)0x7fff00200d5a = 0x0;
    *(uint8_t*)0x7fff00200d59 = 0x0;
    *(uint8_t*)0x7fff00200d58 = 0x0;
    *(uint8_t*)0x7fff00200d57 = 0x0;
    *(uint8_t*)0x7fff00200d56 = 0x0;
    *(uint8_t*)0x7fff00200d55 = 0x0;
    *(uint8_t*)0x7fff00200d54 = 0x0;
    *(uint8_t*)0x7fff00200d53 = 0x0;
    *(uint8_t*)0x7fff00200d52 = 0x0;
    *(uint8_t*)0x7fff00200d51 = 0x0;
    *(uint128_t*)0x7fff00200d50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200d6f = 0x0;
    *(uint8_t*)0x7fff00200d6e = 0x0;
    *(uint8_t*)0x7fff00200d6d = 0x0;
    *(uint8_t*)0x7fff00200d6c = 0x0;
    *(uint8_t*)0x7fff00200d6b = 0x0;
    *(uint8_t*)0x7fff00200d6a = 0x0;
    *(uint8_t*)0x7fff00200d69 = 0x0;
    *(uint8_t*)0x7fff00200d68 = 0x0;
    *(uint8_t*)0x7fff00200d67 = 0x0;
    *(uint8_t*)0x7fff00200d66 = 0x0;
    *(uint8_t*)0x7fff00200d65 = 0x0;
    *(uint8_t*)0x7fff00200d64 = 0x0;
    *(uint8_t*)0x7fff00200d63 = 0x0;
    *(uint8_t*)0x7fff00200d62 = 0x0;
    *(uint8_t*)0x7fff00200d61 = 0x0;
    *(uint128_t*)0x7fff00200d60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t313;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200d7f = 0x0;
    *(uint8_t*)0x7fff00200d7e = 0x0;
    *(uint8_t*)0x7fff00200d7d = 0x0;
    *(uint8_t*)0x7fff00200d7c = 0x0;
    *(uint8_t*)0x7fff00200d7b = 0x0;
    *(uint8_t*)0x7fff00200d7a = 0x0;
    *(uint8_t*)0x7fff00200d79 = 0x0;
    *(uint8_t*)0x7fff00200d78 = 0x0;
    *(uint8_t*)0x7fff00200d77 = 0x0;
    *(uint8_t*)0x7fff00200d76 = 0x0;
    *(uint8_t*)0x7fff00200d75 = 0x0;
    *(uint8_t*)0x7fff00200d74 = 0x0;
    *(uint8_t*)0x7fff00200d73 = 0x0;
    *(uint8_t*)0x7fff00200d72 = 0x0;
    *(uint8_t*)0x7fff00200d71 = 0x0;
    *(uint128_t*)0x7fff00200d70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d8f = 0x0;
    *(uint8_t*)0x7fff00200d8e = 0x0;
    *(uint8_t*)0x7fff00200d8d = 0x0;
    *(uint8_t*)0x7fff00200d8c = 0x0;
    *(uint8_t*)0x7fff00200d8b = 0x0;
    *(uint8_t*)0x7fff00200d8a = 0x0;
    *(uint8_t*)0x7fff00200d89 = 0x0;
    *(uint8_t*)0x7fff00200d88 = 0x0;
    *(uint8_t*)0x7fff00200d87 = 0x0;
    *(uint8_t*)0x7fff00200d86 = 0x0;
    *(uint8_t*)0x7fff00200d85 = 0x0;
    *(uint8_t*)0x7fff00200d84 = 0x0;
    *(uint8_t*)0x7fff00200d83 = 0x0;
    *(uint8_t*)0x7fff00200d82 = 0x0;
    *(uint8_t*)0x7fff00200d81 = 0x0;
    *(uint128_t*)0x7fff00200d80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d9f = 0x0;
    *(uint8_t*)0x7fff00200d9e = 0x0;
    *(uint8_t*)0x7fff00200d9d = 0x0;
    *(uint8_t*)0x7fff00200d9c = 0x0;
    *(uint8_t*)0x7fff00200d9b = 0x0;
    *(uint8_t*)0x7fff00200d9a = 0x0;
    *(uint8_t*)0x7fff00200d99 = 0x0;
    *(uint8_t*)0x7fff00200d98 = 0x0;
    *(uint8_t*)0x7fff00200d97 = 0x0;
    *(uint8_t*)0x7fff00200d96 = 0x0;
    *(uint8_t*)0x7fff00200d95 = 0x0;
    *(uint8_t*)0x7fff00200d94 = 0x0;
    *(uint8_t*)0x7fff00200d93 = 0x0;
    *(uint8_t*)0x7fff00200d92 = 0x0;
    *(uint8_t*)0x7fff00200d91 = 0x0;
    *(uint128_t*)0x7fff00200d90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200daf = 0x0;
    *(uint8_t*)0x7fff00200dae = 0x0;
    *(uint8_t*)0x7fff00200dad = 0x0;
    *(uint8_t*)0x7fff00200dac = 0x0;
    *(uint8_t*)0x7fff00200dab = 0x0;
    *(uint8_t*)0x7fff00200daa = 0x0;
    *(uint8_t*)0x7fff00200da9 = 0x0;
    *(uint8_t*)0x7fff00200da8 = 0x0;
    *(uint8_t*)0x7fff00200da7 = 0x0;
    *(uint8_t*)0x7fff00200da6 = 0x0;
    *(uint8_t*)0x7fff00200da5 = 0x0;
    *(uint8_t*)0x7fff00200da4 = 0x0;
    *(uint8_t*)0x7fff00200da3 = 0x0;
    *(uint8_t*)0x7fff00200da2 = 0x0;
    *(uint8_t*)0x7fff00200da1 = 0x0;
    *(uint128_t*)0x7fff00200da0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200dbf = 0x0;
    *(uint8_t*)0x7fff00200dbe = 0x0;
    *(uint8_t*)0x7fff00200dbd = 0x0;
    *(uint8_t*)0x7fff00200dbc = 0x0;
    *(uint8_t*)0x7fff00200dbb = 0x0;
    *(uint8_t*)0x7fff00200dba = 0x0;
    *(uint8_t*)0x7fff00200db9 = 0x0;
    *(uint8_t*)0x7fff00200db8 = 0x0;
    *(uint8_t*)0x7fff00200db7 = 0x0;
    *(uint8_t*)0x7fff00200db6 = 0x0;
    *(uint8_t*)0x7fff00200db5 = 0x0;
    *(uint8_t*)0x7fff00200db4 = 0x0;
    *(uint8_t*)0x7fff00200db3 = 0x0;
    *(uint8_t*)0x7fff00200db2 = 0x0;
    *(uint8_t*)0x7fff00200db1 = 0x0;
    *(uint128_t*)0x7fff00200db0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200dcf = 0x0;
    *(uint8_t*)0x7fff00200dce = 0x0;
    *(uint8_t*)0x7fff00200dcd = 0x0;
    *(uint8_t*)0x7fff00200dcc = 0x0;
    *(uint8_t*)0x7fff00200dcb = 0x0;
    *(uint8_t*)0x7fff00200dca = 0x0;
    *(uint8_t*)0x7fff00200dc9 = 0x0;
    *(uint8_t*)0x7fff00200dc8 = 0x0;
    *(uint8_t*)0x7fff00200dc7 = 0x0;
    *(uint8_t*)0x7fff00200dc6 = 0x0;
    *(uint8_t*)0x7fff00200dc5 = 0x0;
    *(uint8_t*)0x7fff00200dc4 = 0x0;
    *(uint8_t*)0x7fff00200dc3 = 0x0;
    *(uint8_t*)0x7fff00200dc2 = 0x0;
    *(uint8_t*)0x7fff00200dc1 = 0x0;
    *(uint128_t*)0x7fff00200dc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200ddf = 0x0;
    *(uint8_t*)0x7fff00200dde = 0x0;
    *(uint8_t*)0x7fff00200ddd = 0x0;
    *(uint8_t*)0x7fff00200ddc = 0x0;
    *(uint8_t*)0x7fff00200ddb = 0x0;
    *(uint8_t*)0x7fff00200dda = 0x0;
    *(uint8_t*)0x7fff00200dd9 = 0x0;
    *(uint8_t*)0x7fff00200dd8 = 0x0;
    *(uint8_t*)0x7fff00200dd7 = 0x0;
    *(uint8_t*)0x7fff00200dd6 = 0x0;
    *(uint8_t*)0x7fff00200dd5 = 0x0;
    *(uint8_t*)0x7fff00200dd4 = 0x0;
    *(uint8_t*)0x7fff00200dd3 = 0x0;
    *(uint8_t*)0x7fff00200dd2 = 0x0;
    *(uint8_t*)0x7fff00200dd1 = 0x0;
    *(uint128_t*)0x7fff00200dd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200def = 0x0;
    *(uint8_t*)0x7fff00200dee = 0x0;
    *(uint8_t*)0x7fff00200ded = 0x0;
    *(uint8_t*)0x7fff00200dec = 0x0;
    *(uint8_t*)0x7fff00200deb = 0x0;
    *(uint8_t*)0x7fff00200dea = 0x0;
    *(uint8_t*)0x7fff00200de9 = 0x0;
    *(uint8_t*)0x7fff00200de8 = 0x0;
    *(uint8_t*)0x7fff00200de7 = 0x0;
    *(uint8_t*)0x7fff00200de6 = 0x0;
    *(uint8_t*)0x7fff00200de5 = 0x0;
    *(uint8_t*)0x7fff00200de4 = 0x0;
    *(uint8_t*)0x7fff00200de3 = 0x0;
    *(uint8_t*)0x7fff00200de2 = 0x0;
    *(uint8_t*)0x7fff00200de1 = 0x0;
    *(uint128_t*)0x7fff00200de0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t314;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200dff = 0x0;
    *(uint8_t*)0x7fff00200dfe = 0x0;
    *(uint8_t*)0x7fff00200dfd = 0x0;
    *(uint8_t*)0x7fff00200dfc = 0x0;
    *(uint8_t*)0x7fff00200dfb = 0x0;
    *(uint8_t*)0x7fff00200dfa = 0x0;
    *(uint8_t*)0x7fff00200df9 = 0x0;
    *(uint8_t*)0x7fff00200df8 = 0x0;
    *(uint8_t*)0x7fff00200df7 = 0x0;
    *(uint8_t*)0x7fff00200df6 = 0x0;
    *(uint8_t*)0x7fff00200df5 = 0x0;
    *(uint8_t*)0x7fff00200df4 = 0x0;
    *(uint8_t*)0x7fff00200df3 = 0x0;
    *(uint8_t*)0x7fff00200df2 = 0x0;
    *(uint8_t*)0x7fff00200df1 = 0x0;
    *(uint128_t*)0x7fff00200df0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e0f = 0x0;
    *(uint8_t*)0x7fff00200e0e = 0x0;
    *(uint8_t*)0x7fff00200e0d = 0x0;
    *(uint8_t*)0x7fff00200e0c = 0x0;
    *(uint8_t*)0x7fff00200e0b = 0x0;
    *(uint8_t*)0x7fff00200e0a = 0x0;
    *(uint8_t*)0x7fff00200e09 = 0x0;
    *(uint8_t*)0x7fff00200e08 = 0x0;
    *(uint8_t*)0x7fff00200e07 = 0x0;
    *(uint8_t*)0x7fff00200e06 = 0x0;
    *(uint8_t*)0x7fff00200e05 = 0x0;
    *(uint8_t*)0x7fff00200e04 = 0x0;
    *(uint8_t*)0x7fff00200e03 = 0x0;
    *(uint8_t*)0x7fff00200e02 = 0x0;
    *(uint8_t*)0x7fff00200e01 = 0x0;
    *(uint128_t*)0x7fff00200e00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e1f = 0x0;
    *(uint8_t*)0x7fff00200e1e = 0x0;
    *(uint8_t*)0x7fff00200e1d = 0x0;
    *(uint8_t*)0x7fff00200e1c = 0x0;
    *(uint8_t*)0x7fff00200e1b = 0x0;
    *(uint8_t*)0x7fff00200e1a = 0x0;
    *(uint8_t*)0x7fff00200e19 = 0x0;
    *(uint8_t*)0x7fff00200e18 = 0x0;
    *(uint8_t*)0x7fff00200e17 = 0x0;
    *(uint8_t*)0x7fff00200e16 = 0x0;
    *(uint8_t*)0x7fff00200e15 = 0x0;
    *(uint8_t*)0x7fff00200e14 = 0x0;
    *(uint8_t*)0x7fff00200e13 = 0x0;
    *(uint8_t*)0x7fff00200e12 = 0x0;
    *(uint8_t*)0x7fff00200e11 = 0x0;
    *(uint128_t*)0x7fff00200e10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200e2f = 0x0;
    *(uint8_t*)0x7fff00200e2e = 0x0;
    *(uint8_t*)0x7fff00200e2d = 0x0;
    *(uint8_t*)0x7fff00200e2c = 0x0;
    *(uint8_t*)0x7fff00200e2b = 0x0;
    *(uint8_t*)0x7fff00200e2a = 0x0;
    *(uint8_t*)0x7fff00200e29 = 0x0;
    *(uint8_t*)0x7fff00200e28 = 0x0;
    *(uint8_t*)0x7fff00200e27 = 0x0;
    *(uint8_t*)0x7fff00200e26 = 0x0;
    *(uint8_t*)0x7fff00200e25 = 0x0;
    *(uint8_t*)0x7fff00200e24 = 0x0;
    *(uint8_t*)0x7fff00200e23 = 0x0;
    *(uint8_t*)0x7fff00200e22 = 0x0;
    *(uint8_t*)0x7fff00200e21 = 0x0;
    *(uint128_t*)0x7fff00200e20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200e3f = 0x0;
    *(uint8_t*)0x7fff00200e3e = 0x0;
    *(uint8_t*)0x7fff00200e3d = 0x0;
    *(uint8_t*)0x7fff00200e3c = 0x0;
    *(uint8_t*)0x7fff00200e3b = 0x0;
    *(uint8_t*)0x7fff00200e3a = 0x0;
    *(uint8_t*)0x7fff00200e39 = 0x0;
    *(uint8_t*)0x7fff00200e38 = 0x0;
    *(uint8_t*)0x7fff00200e37 = 0x0;
    *(uint8_t*)0x7fff00200e36 = 0x0;
    *(uint8_t*)0x7fff00200e35 = 0x0;
    *(uint8_t*)0x7fff00200e34 = 0x0;
    *(uint8_t*)0x7fff00200e33 = 0x0;
    *(uint8_t*)0x7fff00200e32 = 0x0;
    *(uint8_t*)0x7fff00200e31 = 0x0;
    *(uint128_t*)0x7fff00200e30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200e4f = 0x0;
    *(uint8_t*)0x7fff00200e4e = 0x0;
    *(uint8_t*)0x7fff00200e4d = 0x0;
    *(uint8_t*)0x7fff00200e4c = 0x0;
    *(uint8_t*)0x7fff00200e4b = 0x0;
    *(uint8_t*)0x7fff00200e4a = 0x0;
    *(uint8_t*)0x7fff00200e49 = 0x0;
    *(uint8_t*)0x7fff00200e48 = 0x0;
    *(uint8_t*)0x7fff00200e47 = 0x0;
    *(uint8_t*)0x7fff00200e46 = 0x0;
    *(uint8_t*)0x7fff00200e45 = 0x0;
    *(uint8_t*)0x7fff00200e44 = 0x0;
    *(uint8_t*)0x7fff00200e43 = 0x0;
    *(uint8_t*)0x7fff00200e42 = 0x0;
    *(uint8_t*)0x7fff00200e41 = 0x0;
    *(uint128_t*)0x7fff00200e40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200e5f = 0x0;
    *(uint8_t*)0x7fff00200e5e = 0x0;
    *(uint8_t*)0x7fff00200e5d = 0x0;
    *(uint8_t*)0x7fff00200e5c = 0x0;
    *(uint8_t*)0x7fff00200e5b = 0x0;
    *(uint8_t*)0x7fff00200e5a = 0x0;
    *(uint8_t*)0x7fff00200e59 = 0x0;
    *(uint8_t*)0x7fff00200e58 = 0x0;
    *(uint8_t*)0x7fff00200e57 = 0x0;
    *(uint8_t*)0x7fff00200e56 = 0x0;
    *(uint8_t*)0x7fff00200e55 = 0x0;
    *(uint8_t*)0x7fff00200e54 = 0x0;
    *(uint8_t*)0x7fff00200e53 = 0x0;
    *(uint8_t*)0x7fff00200e52 = 0x0;
    *(uint8_t*)0x7fff00200e51 = 0x0;
    *(uint128_t*)0x7fff00200e50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200e6f = 0x0;
    *(uint8_t*)0x7fff00200e6e = 0x0;
    *(uint8_t*)0x7fff00200e6d = 0x0;
    *(uint8_t*)0x7fff00200e6c = 0x0;
    *(uint8_t*)0x7fff00200e6b = 0x0;
    *(uint8_t*)0x7fff00200e6a = 0x0;
    *(uint8_t*)0x7fff00200e69 = 0x0;
    *(uint8_t*)0x7fff00200e68 = 0x0;
    *(uint8_t*)0x7fff00200e67 = 0x0;
    *(uint8_t*)0x7fff00200e66 = 0x0;
    *(uint8_t*)0x7fff00200e65 = 0x0;
    *(uint8_t*)0x7fff00200e64 = 0x0;
    *(uint8_t*)0x7fff00200e63 = 0x0;
    *(uint8_t*)0x7fff00200e62 = 0x0;
    *(uint8_t*)0x7fff00200e61 = 0x0;
    *(uint128_t*)0x7fff00200e60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t315;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200e7f = 0x0;
    *(uint8_t*)0x7fff00200e7e = 0x0;
    *(uint8_t*)0x7fff00200e7d = 0x0;
    *(uint8_t*)0x7fff00200e7c = 0x0;
    *(uint8_t*)0x7fff00200e7b = 0x0;
    *(uint8_t*)0x7fff00200e7a = 0x0;
    *(uint8_t*)0x7fff00200e79 = 0x0;
    *(uint8_t*)0x7fff00200e78 = 0x0;
    *(uint8_t*)0x7fff00200e77 = 0x0;
    *(uint8_t*)0x7fff00200e76 = 0x0;
    *(uint8_t*)0x7fff00200e75 = 0x0;
    *(uint8_t*)0x7fff00200e74 = 0x0;
    *(uint8_t*)0x7fff00200e73 = 0x0;
    *(uint8_t*)0x7fff00200e72 = 0x0;
    *(uint8_t*)0x7fff00200e71 = 0x0;
    *(uint128_t*)0x7fff00200e70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e8f = 0x0;
    *(uint8_t*)0x7fff00200e8e = 0x0;
    *(uint8_t*)0x7fff00200e8d = 0x0;
    *(uint8_t*)0x7fff00200e8c = 0x0;
    *(uint8_t*)0x7fff00200e8b = 0x0;
    *(uint8_t*)0x7fff00200e8a = 0x0;
    *(uint8_t*)0x7fff00200e89 = 0x0;
    *(uint8_t*)0x7fff00200e88 = 0x0;
    *(uint8_t*)0x7fff00200e87 = 0x0;
    *(uint8_t*)0x7fff00200e86 = 0x0;
    *(uint8_t*)0x7fff00200e85 = 0x0;
    *(uint8_t*)0x7fff00200e84 = 0x0;
    *(uint8_t*)0x7fff00200e83 = 0x0;
    *(uint8_t*)0x7fff00200e82 = 0x0;
    *(uint8_t*)0x7fff00200e81 = 0x0;
    *(uint128_t*)0x7fff00200e80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e9f = 0x0;
    *(uint8_t*)0x7fff00200e9e = 0x0;
    *(uint8_t*)0x7fff00200e9d = 0x0;
    *(uint8_t*)0x7fff00200e9c = 0x0;
    *(uint8_t*)0x7fff00200e9b = 0x0;
    *(uint8_t*)0x7fff00200e9a = 0x0;
    *(uint8_t*)0x7fff00200e99 = 0x0;
    *(uint8_t*)0x7fff00200e98 = 0x0;
    *(uint8_t*)0x7fff00200e97 = 0x0;
    *(uint8_t*)0x7fff00200e96 = 0x0;
    *(uint8_t*)0x7fff00200e95 = 0x0;
    *(uint8_t*)0x7fff00200e94 = 0x0;
    *(uint8_t*)0x7fff00200e93 = 0x0;
    *(uint8_t*)0x7fff00200e92 = 0x0;
    *(uint8_t*)0x7fff00200e91 = 0x0;
    *(uint128_t*)0x7fff00200e90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200eaf = 0x0;
    *(uint8_t*)0x7fff00200eae = 0x0;
    *(uint8_t*)0x7fff00200ead = 0x0;
    *(uint8_t*)0x7fff00200eac = 0x0;
    *(uint8_t*)0x7fff00200eab = 0x0;
    *(uint8_t*)0x7fff00200eaa = 0x0;
    *(uint8_t*)0x7fff00200ea9 = 0x0;
    *(uint8_t*)0x7fff00200ea8 = 0x0;
    *(uint8_t*)0x7fff00200ea7 = 0x0;
    *(uint8_t*)0x7fff00200ea6 = 0x0;
    *(uint8_t*)0x7fff00200ea5 = 0x0;
    *(uint8_t*)0x7fff00200ea4 = 0x0;
    *(uint8_t*)0x7fff00200ea3 = 0x0;
    *(uint8_t*)0x7fff00200ea2 = 0x0;
    *(uint8_t*)0x7fff00200ea1 = 0x0;
    *(uint128_t*)0x7fff00200ea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200ebf = 0x0;
    *(uint8_t*)0x7fff00200ebe = 0x0;
    *(uint8_t*)0x7fff00200ebd = 0x0;
    *(uint8_t*)0x7fff00200ebc = 0x0;
    *(uint8_t*)0x7fff00200ebb = 0x0;
    *(uint8_t*)0x7fff00200eba = 0x0;
    *(uint8_t*)0x7fff00200eb9 = 0x0;
    *(uint8_t*)0x7fff00200eb8 = 0x0;
    *(uint8_t*)0x7fff00200eb7 = 0x0;
    *(uint8_t*)0x7fff00200eb6 = 0x0;
    *(uint8_t*)0x7fff00200eb5 = 0x0;
    *(uint8_t*)0x7fff00200eb4 = 0x0;
    *(uint8_t*)0x7fff00200eb3 = 0x0;
    *(uint8_t*)0x7fff00200eb2 = 0x0;
    *(uint8_t*)0x7fff00200eb1 = 0x0;
    *(uint128_t*)0x7fff00200eb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200ecf = 0x0;
    *(uint8_t*)0x7fff00200ece = 0x0;
    *(uint8_t*)0x7fff00200ecd = 0x0;
    *(uint8_t*)0x7fff00200ecc = 0x0;
    *(uint8_t*)0x7fff00200ecb = 0x0;
    *(uint8_t*)0x7fff00200eca = 0x0;
    *(uint8_t*)0x7fff00200ec9 = 0x0;
    *(uint8_t*)0x7fff00200ec8 = 0x0;
    *(uint8_t*)0x7fff00200ec7 = 0x0;
    *(uint8_t*)0x7fff00200ec6 = 0x0;
    *(uint8_t*)0x7fff00200ec5 = 0x0;
    *(uint8_t*)0x7fff00200ec4 = 0x0;
    *(uint8_t*)0x7fff00200ec3 = 0x0;
    *(uint8_t*)0x7fff00200ec2 = 0x0;
    *(uint8_t*)0x7fff00200ec1 = 0x0;
    *(uint128_t*)0x7fff00200ec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200edf = 0x0;
    *(uint8_t*)0x7fff00200ede = 0x0;
    *(uint8_t*)0x7fff00200edd = 0x0;
    *(uint8_t*)0x7fff00200edc = 0x0;
    *(uint8_t*)0x7fff00200edb = 0x0;
    *(uint8_t*)0x7fff00200eda = 0x0;
    *(uint8_t*)0x7fff00200ed9 = 0x0;
    *(uint8_t*)0x7fff00200ed8 = 0x0;
    *(uint8_t*)0x7fff00200ed7 = 0x0;
    *(uint8_t*)0x7fff00200ed6 = 0x0;
    *(uint8_t*)0x7fff00200ed5 = 0x0;
    *(uint8_t*)0x7fff00200ed4 = 0x0;
    *(uint8_t*)0x7fff00200ed3 = 0x0;
    *(uint8_t*)0x7fff00200ed2 = 0x0;
    *(uint8_t*)0x7fff00200ed1 = 0x0;
    *(uint128_t*)0x7fff00200ed0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200eef = 0x0;
    *(uint8_t*)0x7fff00200eee = 0x0;
    *(uint8_t*)0x7fff00200eed = 0x0;
    *(uint8_t*)0x7fff00200eec = 0x0;
    *(uint8_t*)0x7fff00200eeb = 0x0;
    *(uint8_t*)0x7fff00200eea = 0x0;
    *(uint8_t*)0x7fff00200ee9 = 0x0;
    *(uint8_t*)0x7fff00200ee8 = 0x0;
    *(uint8_t*)0x7fff00200ee7 = 0x0;
    *(uint8_t*)0x7fff00200ee6 = 0x0;
    *(uint8_t*)0x7fff00200ee5 = 0x0;
    *(uint8_t*)0x7fff00200ee4 = 0x0;
    *(uint8_t*)0x7fff00200ee3 = 0x0;
    *(uint8_t*)0x7fff00200ee2 = 0x0;
    *(uint8_t*)0x7fff00200ee1 = 0x0;
    *(uint128_t*)0x7fff00200ee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t316;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200eff = 0x0;
    *(uint8_t*)0x7fff00200efe = 0x0;
    *(uint8_t*)0x7fff00200efd = 0x0;
    *(uint8_t*)0x7fff00200efc = 0x0;
    *(uint8_t*)0x7fff00200efb = 0x0;
    *(uint8_t*)0x7fff00200efa = 0x0;
    *(uint8_t*)0x7fff00200ef9 = 0x0;
    *(uint8_t*)0x7fff00200ef8 = 0x0;
    *(uint8_t*)0x7fff00200ef7 = 0x0;
    *(uint8_t*)0x7fff00200ef6 = 0x0;
    *(uint8_t*)0x7fff00200ef5 = 0x0;
    *(uint8_t*)0x7fff00200ef4 = 0x0;
    *(uint8_t*)0x7fff00200ef3 = 0x0;
    *(uint8_t*)0x7fff00200ef2 = 0x0;
    *(uint8_t*)0x7fff00200ef1 = 0x0;
    *(uint128_t*)0x7fff00200ef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f0f = 0x0;
    *(uint8_t*)0x7fff00200f0e = 0x0;
    *(uint8_t*)0x7fff00200f0d = 0x0;
    *(uint8_t*)0x7fff00200f0c = 0x0;
    *(uint8_t*)0x7fff00200f0b = 0x0;
    *(uint8_t*)0x7fff00200f0a = 0x0;
    *(uint8_t*)0x7fff00200f09 = 0x0;
    *(uint8_t*)0x7fff00200f08 = 0x0;
    *(uint8_t*)0x7fff00200f07 = 0x0;
    *(uint8_t*)0x7fff00200f06 = 0x0;
    *(uint8_t*)0x7fff00200f05 = 0x0;
    *(uint8_t*)0x7fff00200f04 = 0x0;
    *(uint8_t*)0x7fff00200f03 = 0x0;
    *(uint8_t*)0x7fff00200f02 = 0x0;
    *(uint8_t*)0x7fff00200f01 = 0x0;
    *(uint128_t*)0x7fff00200f00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f1f = 0x0;
    *(uint8_t*)0x7fff00200f1e = 0x0;
    *(uint8_t*)0x7fff00200f1d = 0x0;
    *(uint8_t*)0x7fff00200f1c = 0x0;
    *(uint8_t*)0x7fff00200f1b = 0x0;
    *(uint8_t*)0x7fff00200f1a = 0x0;
    *(uint8_t*)0x7fff00200f19 = 0x0;
    *(uint8_t*)0x7fff00200f18 = 0x0;
    *(uint8_t*)0x7fff00200f17 = 0x0;
    *(uint8_t*)0x7fff00200f16 = 0x0;
    *(uint8_t*)0x7fff00200f15 = 0x0;
    *(uint8_t*)0x7fff00200f14 = 0x0;
    *(uint8_t*)0x7fff00200f13 = 0x0;
    *(uint8_t*)0x7fff00200f12 = 0x0;
    *(uint8_t*)0x7fff00200f11 = 0x0;
    *(uint128_t*)0x7fff00200f10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200f2f = 0x0;
    *(uint8_t*)0x7fff00200f2e = 0x0;
    *(uint8_t*)0x7fff00200f2d = 0x0;
    *(uint8_t*)0x7fff00200f2c = 0x0;
    *(uint8_t*)0x7fff00200f2b = 0x0;
    *(uint8_t*)0x7fff00200f2a = 0x0;
    *(uint8_t*)0x7fff00200f29 = 0x0;
    *(uint8_t*)0x7fff00200f28 = 0x0;
    *(uint8_t*)0x7fff00200f27 = 0x0;
    *(uint8_t*)0x7fff00200f26 = 0x0;
    *(uint8_t*)0x7fff00200f25 = 0x0;
    *(uint8_t*)0x7fff00200f24 = 0x0;
    *(uint8_t*)0x7fff00200f23 = 0x0;
    *(uint8_t*)0x7fff00200f22 = 0x0;
    *(uint8_t*)0x7fff00200f21 = 0x0;
    *(uint128_t*)0x7fff00200f20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200f3f = 0x0;
    *(uint8_t*)0x7fff00200f3e = 0x0;
    *(uint8_t*)0x7fff00200f3d = 0x0;
    *(uint8_t*)0x7fff00200f3c = 0x0;
    *(uint8_t*)0x7fff00200f3b = 0x0;
    *(uint8_t*)0x7fff00200f3a = 0x0;
    *(uint8_t*)0x7fff00200f39 = 0x0;
    *(uint8_t*)0x7fff00200f38 = 0x0;
    *(uint8_t*)0x7fff00200f37 = 0x0;
    *(uint8_t*)0x7fff00200f36 = 0x0;
    *(uint8_t*)0x7fff00200f35 = 0x0;
    *(uint8_t*)0x7fff00200f34 = 0x0;
    *(uint8_t*)0x7fff00200f33 = 0x0;
    *(uint8_t*)0x7fff00200f32 = 0x0;
    *(uint8_t*)0x7fff00200f31 = 0x0;
    *(uint128_t*)0x7fff00200f30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200f4f = 0x0;
    *(uint8_t*)0x7fff00200f4e = 0x0;
    *(uint8_t*)0x7fff00200f4d = 0x0;
    *(uint8_t*)0x7fff00200f4c = 0x0;
    *(uint8_t*)0x7fff00200f4b = 0x0;
    *(uint8_t*)0x7fff00200f4a = 0x0;
    *(uint8_t*)0x7fff00200f49 = 0x0;
    *(uint8_t*)0x7fff00200f48 = 0x0;
    *(uint8_t*)0x7fff00200f47 = 0x0;
    *(uint8_t*)0x7fff00200f46 = 0x0;
    *(uint8_t*)0x7fff00200f45 = 0x0;
    *(uint8_t*)0x7fff00200f44 = 0x0;
    *(uint8_t*)0x7fff00200f43 = 0x0;
    *(uint8_t*)0x7fff00200f42 = 0x0;
    *(uint8_t*)0x7fff00200f41 = 0x0;
    *(uint128_t*)0x7fff00200f40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200f5f = 0x0;
    *(uint8_t*)0x7fff00200f5e = 0x0;
    *(uint8_t*)0x7fff00200f5d = 0x0;
    *(uint8_t*)0x7fff00200f5c = 0x0;
    *(uint8_t*)0x7fff00200f5b = 0x0;
    *(uint8_t*)0x7fff00200f5a = 0x0;
    *(uint8_t*)0x7fff00200f59 = 0x0;
    *(uint8_t*)0x7fff00200f58 = 0x0;
    *(uint8_t*)0x7fff00200f57 = 0x0;
    *(uint8_t*)0x7fff00200f56 = 0x0;
    *(uint8_t*)0x7fff00200f55 = 0x0;
    *(uint8_t*)0x7fff00200f54 = 0x0;
    *(uint8_t*)0x7fff00200f53 = 0x0;
    *(uint8_t*)0x7fff00200f52 = 0x0;
    *(uint8_t*)0x7fff00200f51 = 0x0;
    *(uint128_t*)0x7fff00200f50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200f6f = 0x0;
    *(uint8_t*)0x7fff00200f6e = 0x0;
    *(uint8_t*)0x7fff00200f6d = 0x0;
    *(uint8_t*)0x7fff00200f6c = 0x0;
    *(uint8_t*)0x7fff00200f6b = 0x0;
    *(uint8_t*)0x7fff00200f6a = 0x0;
    *(uint8_t*)0x7fff00200f69 = 0x0;
    *(uint8_t*)0x7fff00200f68 = 0x0;
    *(uint8_t*)0x7fff00200f67 = 0x0;
    *(uint8_t*)0x7fff00200f66 = 0x0;
    *(uint8_t*)0x7fff00200f65 = 0x0;
    *(uint8_t*)0x7fff00200f64 = 0x0;
    *(uint8_t*)0x7fff00200f63 = 0x0;
    *(uint8_t*)0x7fff00200f62 = 0x0;
    *(uint8_t*)0x7fff00200f61 = 0x0;
    *(uint128_t*)0x7fff00200f60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t317;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200f7f = 0x0;
    *(uint8_t*)0x7fff00200f7e = 0x0;
    *(uint8_t*)0x7fff00200f7d = 0x0;
    *(uint8_t*)0x7fff00200f7c = 0x0;
    *(uint8_t*)0x7fff00200f7b = 0x0;
    *(uint8_t*)0x7fff00200f7a = 0x0;
    *(uint8_t*)0x7fff00200f79 = 0x0;
    *(uint8_t*)0x7fff00200f78 = 0x0;
    *(uint8_t*)0x7fff00200f77 = 0x0;
    *(uint8_t*)0x7fff00200f76 = 0x0;
    *(uint8_t*)0x7fff00200f75 = 0x0;
    *(uint8_t*)0x7fff00200f74 = 0x0;
    *(uint8_t*)0x7fff00200f73 = 0x0;
    *(uint8_t*)0x7fff00200f72 = 0x0;
    *(uint8_t*)0x7fff00200f71 = 0x0;
    *(uint128_t*)0x7fff00200f70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f8f = 0x0;
    *(uint8_t*)0x7fff00200f8e = 0x0;
    *(uint8_t*)0x7fff00200f8d = 0x0;
    *(uint8_t*)0x7fff00200f8c = 0x0;
    *(uint8_t*)0x7fff00200f8b = 0x0;
    *(uint8_t*)0x7fff00200f8a = 0x0;
    *(uint8_t*)0x7fff00200f89 = 0x0;
    *(uint8_t*)0x7fff00200f88 = 0x0;
    *(uint8_t*)0x7fff00200f87 = 0x0;
    *(uint8_t*)0x7fff00200f86 = 0x0;
    *(uint8_t*)0x7fff00200f85 = 0x0;
    *(uint8_t*)0x7fff00200f84 = 0x0;
    *(uint8_t*)0x7fff00200f83 = 0x0;
    *(uint8_t*)0x7fff00200f82 = 0x0;
    *(uint8_t*)0x7fff00200f81 = 0x0;
    *(uint128_t*)0x7fff00200f80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f9f = 0x0;
    *(uint8_t*)0x7fff00200f9e = 0x0;
    *(uint8_t*)0x7fff00200f9d = 0x0;
    *(uint8_t*)0x7fff00200f9c = 0x0;
    *(uint8_t*)0x7fff00200f9b = 0x0;
    *(uint8_t*)0x7fff00200f9a = 0x0;
    *(uint8_t*)0x7fff00200f99 = 0x0;
    *(uint8_t*)0x7fff00200f98 = 0x0;
    *(uint8_t*)0x7fff00200f97 = 0x0;
    *(uint8_t*)0x7fff00200f96 = 0x0;
    *(uint8_t*)0x7fff00200f95 = 0x0;
    *(uint8_t*)0x7fff00200f94 = 0x0;
    *(uint8_t*)0x7fff00200f93 = 0x0;
    *(uint8_t*)0x7fff00200f92 = 0x0;
    *(uint8_t*)0x7fff00200f91 = 0x0;
    *(uint128_t*)0x7fff00200f90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200faf = 0x0;
    *(uint8_t*)0x7fff00200fae = 0x0;
    *(uint8_t*)0x7fff00200fad = 0x0;
    *(uint8_t*)0x7fff00200fac = 0x0;
    *(uint8_t*)0x7fff00200fab = 0x0;
    *(uint8_t*)0x7fff00200faa = 0x0;
    *(uint8_t*)0x7fff00200fa9 = 0x0;
    *(uint8_t*)0x7fff00200fa8 = 0x0;
    *(uint8_t*)0x7fff00200fa7 = 0x0;
    *(uint8_t*)0x7fff00200fa6 = 0x0;
    *(uint8_t*)0x7fff00200fa5 = 0x0;
    *(uint8_t*)0x7fff00200fa4 = 0x0;
    *(uint8_t*)0x7fff00200fa3 = 0x0;
    *(uint8_t*)0x7fff00200fa2 = 0x0;
    *(uint8_t*)0x7fff00200fa1 = 0x0;
    *(uint128_t*)0x7fff00200fa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200fbf = 0x0;
    *(uint8_t*)0x7fff00200fbe = 0x0;
    *(uint8_t*)0x7fff00200fbd = 0x0;
    *(uint8_t*)0x7fff00200fbc = 0x0;
    *(uint8_t*)0x7fff00200fbb = 0x0;
    *(uint8_t*)0x7fff00200fba = 0x0;
    *(uint8_t*)0x7fff00200fb9 = 0x0;
    *(uint8_t*)0x7fff00200fb8 = 0x0;
    *(uint8_t*)0x7fff00200fb7 = 0x0;
    *(uint8_t*)0x7fff00200fb6 = 0x0;
    *(uint8_t*)0x7fff00200fb5 = 0x0;
    *(uint8_t*)0x7fff00200fb4 = 0x0;
    *(uint8_t*)0x7fff00200fb3 = 0x0;
    *(uint8_t*)0x7fff00200fb2 = 0x0;
    *(uint8_t*)0x7fff00200fb1 = 0x0;
    *(uint128_t*)0x7fff00200fb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200fcf = 0x0;
    *(uint8_t*)0x7fff00200fce = 0x0;
    *(uint8_t*)0x7fff00200fcd = 0x0;
    *(uint8_t*)0x7fff00200fcc = 0x0;
    *(uint8_t*)0x7fff00200fcb = 0x0;
    *(uint8_t*)0x7fff00200fca = 0x0;
    *(uint8_t*)0x7fff00200fc9 = 0x0;
    *(uint8_t*)0x7fff00200fc8 = 0x0;
    *(uint8_t*)0x7fff00200fc7 = 0x0;
    *(uint8_t*)0x7fff00200fc6 = 0x0;
    *(uint8_t*)0x7fff00200fc5 = 0x0;
    *(uint8_t*)0x7fff00200fc4 = 0x0;
    *(uint8_t*)0x7fff00200fc3 = 0x0;
    *(uint8_t*)0x7fff00200fc2 = 0x0;
    *(uint8_t*)0x7fff00200fc1 = 0x0;
    *(uint128_t*)0x7fff00200fc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200fdf = 0x0;
    *(uint8_t*)0x7fff00200fde = 0x0;
    *(uint8_t*)0x7fff00200fdd = 0x0;
    *(uint8_t*)0x7fff00200fdc = 0x0;
    *(uint8_t*)0x7fff00200fdb = 0x0;
    *(uint8_t*)0x7fff00200fda = 0x0;
    *(uint8_t*)0x7fff00200fd9 = 0x0;
    *(uint8_t*)0x7fff00200fd8 = 0x0;
    *(uint8_t*)0x7fff00200fd7 = 0x0;
    *(uint8_t*)0x7fff00200fd6 = 0x0;
    *(uint8_t*)0x7fff00200fd5 = 0x0;
    *(uint8_t*)0x7fff00200fd4 = 0x0;
    *(uint8_t*)0x7fff00200fd3 = 0x0;
    *(uint8_t*)0x7fff00200fd2 = 0x0;
    *(uint8_t*)0x7fff00200fd1 = 0x0;
    *(uint128_t*)0x7fff00200fd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200fef = 0x0;
    *(uint8_t*)0x7fff00200fee = 0x0;
    *(uint8_t*)0x7fff00200fed = 0x0;
    *(uint8_t*)0x7fff00200fec = 0x0;
    *(uint8_t*)0x7fff00200feb = 0x0;
    *(uint8_t*)0x7fff00200fea = 0x0;
    *(uint8_t*)0x7fff00200fe9 = 0x0;
    *(uint8_t*)0x7fff00200fe8 = 0x0;
    *(uint8_t*)0x7fff00200fe7 = 0x0;
    *(uint8_t*)0x7fff00200fe6 = 0x0;
    *(uint8_t*)0x7fff00200fe5 = 0x0;
    *(uint8_t*)0x7fff00200fe4 = 0x0;
    *(uint8_t*)0x7fff00200fe3 = 0x0;
    *(uint8_t*)0x7fff00200fe2 = 0x0;
    *(uint8_t*)0x7fff00200fe1 = 0x0;
    *(uint128_t*)0x7fff00200fe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t318;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200fff = 0x0;
    *(uint8_t*)0x7fff00200ffe = 0x0;
    *(uint8_t*)0x7fff00200ffd = 0x0;
    *(uint8_t*)0x7fff00200ffc = 0x0;
    *(uint8_t*)0x7fff00200ffb = 0x0;
    *(uint8_t*)0x7fff00200ffa = 0x0;
    *(uint8_t*)0x7fff00200ff9 = 0x0;
    *(uint8_t*)0x7fff00200ff8 = 0x0;
    *(uint8_t*)0x7fff00200ff7 = 0x0;
    *(uint8_t*)0x7fff00200ff6 = 0x0;
    *(uint8_t*)0x7fff00200ff5 = 0x0;
    *(uint8_t*)0x7fff00200ff4 = 0x0;
    *(uint8_t*)0x7fff00200ff3 = 0x0;
    *(uint8_t*)0x7fff00200ff2 = 0x0;
    *(uint8_t*)0x7fff00200ff1 = 0x0;
    *(uint128_t*)0x7fff00200ff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020100f = 0x0;
    *(uint8_t*)0x7fff0020100e = 0x0;
    *(uint8_t*)0x7fff0020100d = 0x0;
    *(uint8_t*)0x7fff0020100c = 0x0;
    *(uint8_t*)0x7fff0020100b = 0x0;
    *(uint8_t*)0x7fff0020100a = 0x0;
    *(uint8_t*)0x7fff00201009 = 0x0;
    *(uint8_t*)0x7fff00201008 = 0x0;
    *(uint8_t*)0x7fff00201007 = 0x0;
    *(uint8_t*)0x7fff00201006 = 0x0;
    *(uint8_t*)0x7fff00201005 = 0x0;
    *(uint8_t*)0x7fff00201004 = 0x0;
    *(uint8_t*)0x7fff00201003 = 0x0;
    *(uint8_t*)0x7fff00201002 = 0x0;
    *(uint8_t*)0x7fff00201001 = 0x0;
    *(uint128_t*)0x7fff00201000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020101f = 0x0;
    *(uint8_t*)0x7fff0020101e = 0x0;
    *(uint8_t*)0x7fff0020101d = 0x0;
    *(uint8_t*)0x7fff0020101c = 0x0;
    *(uint8_t*)0x7fff0020101b = 0x0;
    *(uint8_t*)0x7fff0020101a = 0x0;
    *(uint8_t*)0x7fff00201019 = 0x0;
    *(uint8_t*)0x7fff00201018 = 0x0;
    *(uint8_t*)0x7fff00201017 = 0x0;
    *(uint8_t*)0x7fff00201016 = 0x0;
    *(uint8_t*)0x7fff00201015 = 0x0;
    *(uint8_t*)0x7fff00201014 = 0x0;
    *(uint8_t*)0x7fff00201013 = 0x0;
    *(uint8_t*)0x7fff00201012 = 0x0;
    *(uint8_t*)0x7fff00201011 = 0x0;
    *(uint128_t*)0x7fff00201010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020102f = 0x0;
    *(uint8_t*)0x7fff0020102e = 0x0;
    *(uint8_t*)0x7fff0020102d = 0x0;
    *(uint8_t*)0x7fff0020102c = 0x0;
    *(uint8_t*)0x7fff0020102b = 0x0;
    *(uint8_t*)0x7fff0020102a = 0x0;
    *(uint8_t*)0x7fff00201029 = 0x0;
    *(uint8_t*)0x7fff00201028 = 0x0;
    *(uint8_t*)0x7fff00201027 = 0x0;
    *(uint8_t*)0x7fff00201026 = 0x0;
    *(uint8_t*)0x7fff00201025 = 0x0;
    *(uint8_t*)0x7fff00201024 = 0x0;
    *(uint8_t*)0x7fff00201023 = 0x0;
    *(uint8_t*)0x7fff00201022 = 0x0;
    *(uint8_t*)0x7fff00201021 = 0x0;
    *(uint128_t*)0x7fff00201020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020103f = 0x0;
    *(uint8_t*)0x7fff0020103e = 0x0;
    *(uint8_t*)0x7fff0020103d = 0x0;
    *(uint8_t*)0x7fff0020103c = 0x0;
    *(uint8_t*)0x7fff0020103b = 0x0;
    *(uint8_t*)0x7fff0020103a = 0x0;
    *(uint8_t*)0x7fff00201039 = 0x0;
    *(uint8_t*)0x7fff00201038 = 0x0;
    *(uint8_t*)0x7fff00201037 = 0x0;
    *(uint8_t*)0x7fff00201036 = 0x0;
    *(uint8_t*)0x7fff00201035 = 0x0;
    *(uint8_t*)0x7fff00201034 = 0x0;
    *(uint8_t*)0x7fff00201033 = 0x0;
    *(uint8_t*)0x7fff00201032 = 0x0;
    *(uint8_t*)0x7fff00201031 = 0x0;
    *(uint128_t*)0x7fff00201030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020104f = 0x0;
    *(uint8_t*)0x7fff0020104e = 0x0;
    *(uint8_t*)0x7fff0020104d = 0x0;
    *(uint8_t*)0x7fff0020104c = 0x0;
    *(uint8_t*)0x7fff0020104b = 0x0;
    *(uint8_t*)0x7fff0020104a = 0x0;
    *(uint8_t*)0x7fff00201049 = 0x0;
    *(uint8_t*)0x7fff00201048 = 0x0;
    *(uint8_t*)0x7fff00201047 = 0x0;
    *(uint8_t*)0x7fff00201046 = 0x0;
    *(uint8_t*)0x7fff00201045 = 0x0;
    *(uint8_t*)0x7fff00201044 = 0x0;
    *(uint8_t*)0x7fff00201043 = 0x0;
    *(uint8_t*)0x7fff00201042 = 0x0;
    *(uint8_t*)0x7fff00201041 = 0x0;
    *(uint128_t*)0x7fff00201040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020105f = 0x0;
    *(uint8_t*)0x7fff0020105e = 0x0;
    *(uint8_t*)0x7fff0020105d = 0x0;
    *(uint8_t*)0x7fff0020105c = 0x0;
    *(uint8_t*)0x7fff0020105b = 0x0;
    *(uint8_t*)0x7fff0020105a = 0x0;
    *(uint8_t*)0x7fff00201059 = 0x0;
    *(uint8_t*)0x7fff00201058 = 0x0;
    *(uint8_t*)0x7fff00201057 = 0x0;
    *(uint8_t*)0x7fff00201056 = 0x0;
    *(uint8_t*)0x7fff00201055 = 0x0;
    *(uint8_t*)0x7fff00201054 = 0x0;
    *(uint8_t*)0x7fff00201053 = 0x0;
    *(uint8_t*)0x7fff00201052 = 0x0;
    *(uint8_t*)0x7fff00201051 = 0x0;
    *(uint128_t*)0x7fff00201050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020106f = 0x0;
    *(uint8_t*)0x7fff0020106e = 0x0;
    *(uint8_t*)0x7fff0020106d = 0x0;
    *(uint8_t*)0x7fff0020106c = 0x0;
    *(uint8_t*)0x7fff0020106b = 0x0;
    *(uint8_t*)0x7fff0020106a = 0x0;
    *(uint8_t*)0x7fff00201069 = 0x0;
    *(uint8_t*)0x7fff00201068 = 0x0;
    *(uint8_t*)0x7fff00201067 = 0x0;
    *(uint8_t*)0x7fff00201066 = 0x0;
    *(uint8_t*)0x7fff00201065 = 0x0;
    *(uint8_t*)0x7fff00201064 = 0x0;
    *(uint8_t*)0x7fff00201063 = 0x0;
    *(uint8_t*)0x7fff00201062 = 0x0;
    *(uint8_t*)0x7fff00201061 = 0x0;
    *(uint128_t*)0x7fff00201060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t319;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020107f = 0x0;
    *(uint8_t*)0x7fff0020107e = 0x0;
    *(uint8_t*)0x7fff0020107d = 0x0;
    *(uint8_t*)0x7fff0020107c = 0x0;
    *(uint8_t*)0x7fff0020107b = 0x0;
    *(uint8_t*)0x7fff0020107a = 0x0;
    *(uint8_t*)0x7fff00201079 = 0x0;
    *(uint8_t*)0x7fff00201078 = 0x0;
    *(uint8_t*)0x7fff00201077 = 0x0;
    *(uint8_t*)0x7fff00201076 = 0x0;
    *(uint8_t*)0x7fff00201075 = 0x0;
    *(uint8_t*)0x7fff00201074 = 0x0;
    *(uint8_t*)0x7fff00201073 = 0x0;
    *(uint8_t*)0x7fff00201072 = 0x0;
    *(uint8_t*)0x7fff00201071 = 0x0;
    *(uint128_t*)0x7fff00201070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020108f = 0x0;
    *(uint8_t*)0x7fff0020108e = 0x0;
    *(uint8_t*)0x7fff0020108d = 0x0;
    *(uint8_t*)0x7fff0020108c = 0x0;
    *(uint8_t*)0x7fff0020108b = 0x0;
    *(uint8_t*)0x7fff0020108a = 0x0;
    *(uint8_t*)0x7fff00201089 = 0x0;
    *(uint8_t*)0x7fff00201088 = 0x0;
    *(uint8_t*)0x7fff00201087 = 0x0;
    *(uint8_t*)0x7fff00201086 = 0x0;
    *(uint8_t*)0x7fff00201085 = 0x0;
    *(uint8_t*)0x7fff00201084 = 0x0;
    *(uint8_t*)0x7fff00201083 = 0x0;
    *(uint8_t*)0x7fff00201082 = 0x0;
    *(uint8_t*)0x7fff00201081 = 0x0;
    *(uint128_t*)0x7fff00201080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020109f = 0x0;
    *(uint8_t*)0x7fff0020109e = 0x0;
    *(uint8_t*)0x7fff0020109d = 0x0;
    *(uint8_t*)0x7fff0020109c = 0x0;
    *(uint8_t*)0x7fff0020109b = 0x0;
    *(uint8_t*)0x7fff0020109a = 0x0;
    *(uint8_t*)0x7fff00201099 = 0x0;
    *(uint8_t*)0x7fff00201098 = 0x0;
    *(uint8_t*)0x7fff00201097 = 0x0;
    *(uint8_t*)0x7fff00201096 = 0x0;
    *(uint8_t*)0x7fff00201095 = 0x0;
    *(uint8_t*)0x7fff00201094 = 0x0;
    *(uint8_t*)0x7fff00201093 = 0x0;
    *(uint8_t*)0x7fff00201092 = 0x0;
    *(uint8_t*)0x7fff00201091 = 0x0;
    *(uint128_t*)0x7fff00201090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002010af = 0x0;
    *(uint8_t*)0x7fff002010ae = 0x0;
    *(uint8_t*)0x7fff002010ad = 0x0;
    *(uint8_t*)0x7fff002010ac = 0x0;
    *(uint8_t*)0x7fff002010ab = 0x0;
    *(uint8_t*)0x7fff002010aa = 0x0;
    *(uint8_t*)0x7fff002010a9 = 0x0;
    *(uint8_t*)0x7fff002010a8 = 0x0;
    *(uint8_t*)0x7fff002010a7 = 0x0;
    *(uint8_t*)0x7fff002010a6 = 0x0;
    *(uint8_t*)0x7fff002010a5 = 0x0;
    *(uint8_t*)0x7fff002010a4 = 0x0;
    *(uint8_t*)0x7fff002010a3 = 0x0;
    *(uint8_t*)0x7fff002010a2 = 0x0;
    *(uint8_t*)0x7fff002010a1 = 0x0;
    *(uint128_t*)0x7fff002010a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002010bf = 0x0;
    *(uint8_t*)0x7fff002010be = 0x0;
    *(uint8_t*)0x7fff002010bd = 0x0;
    *(uint8_t*)0x7fff002010bc = 0x0;
    *(uint8_t*)0x7fff002010bb = 0x0;
    *(uint8_t*)0x7fff002010ba = 0x0;
    *(uint8_t*)0x7fff002010b9 = 0x0;
    *(uint8_t*)0x7fff002010b8 = 0x0;
    *(uint8_t*)0x7fff002010b7 = 0x0;
    *(uint8_t*)0x7fff002010b6 = 0x0;
    *(uint8_t*)0x7fff002010b5 = 0x0;
    *(uint8_t*)0x7fff002010b4 = 0x0;
    *(uint8_t*)0x7fff002010b3 = 0x0;
    *(uint8_t*)0x7fff002010b2 = 0x0;
    *(uint8_t*)0x7fff002010b1 = 0x0;
    *(uint128_t*)0x7fff002010b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002010cf = 0x0;
    *(uint8_t*)0x7fff002010ce = 0x0;
    *(uint8_t*)0x7fff002010cd = 0x0;
    *(uint8_t*)0x7fff002010cc = 0x0;
    *(uint8_t*)0x7fff002010cb = 0x0;
    *(uint8_t*)0x7fff002010ca = 0x0;
    *(uint8_t*)0x7fff002010c9 = 0x0;
    *(uint8_t*)0x7fff002010c8 = 0x0;
    *(uint8_t*)0x7fff002010c7 = 0x0;
    *(uint8_t*)0x7fff002010c6 = 0x0;
    *(uint8_t*)0x7fff002010c5 = 0x0;
    *(uint8_t*)0x7fff002010c4 = 0x0;
    *(uint8_t*)0x7fff002010c3 = 0x0;
    *(uint8_t*)0x7fff002010c2 = 0x0;
    *(uint8_t*)0x7fff002010c1 = 0x0;
    *(uint128_t*)0x7fff002010c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002010df = 0x0;
    *(uint8_t*)0x7fff002010de = 0x0;
    *(uint8_t*)0x7fff002010dd = 0x0;
    *(uint8_t*)0x7fff002010dc = 0x0;
    *(uint8_t*)0x7fff002010db = 0x0;
    *(uint8_t*)0x7fff002010da = 0x0;
    *(uint8_t*)0x7fff002010d9 = 0x0;
    *(uint8_t*)0x7fff002010d8 = 0x0;
    *(uint8_t*)0x7fff002010d7 = 0x0;
    *(uint8_t*)0x7fff002010d6 = 0x0;
    *(uint8_t*)0x7fff002010d5 = 0x0;
    *(uint8_t*)0x7fff002010d4 = 0x0;
    *(uint8_t*)0x7fff002010d3 = 0x0;
    *(uint8_t*)0x7fff002010d2 = 0x0;
    *(uint8_t*)0x7fff002010d1 = 0x0;
    *(uint128_t*)0x7fff002010d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002010ef = 0x0;
    *(uint8_t*)0x7fff002010ee = 0x0;
    *(uint8_t*)0x7fff002010ed = 0x0;
    *(uint8_t*)0x7fff002010ec = 0x0;
    *(uint8_t*)0x7fff002010eb = 0x0;
    *(uint8_t*)0x7fff002010ea = 0x0;
    *(uint8_t*)0x7fff002010e9 = 0x0;
    *(uint8_t*)0x7fff002010e8 = 0x0;
    *(uint8_t*)0x7fff002010e7 = 0x0;
    *(uint8_t*)0x7fff002010e6 = 0x0;
    *(uint8_t*)0x7fff002010e5 = 0x0;
    *(uint8_t*)0x7fff002010e4 = 0x0;
    *(uint8_t*)0x7fff002010e3 = 0x0;
    *(uint8_t*)0x7fff002010e2 = 0x0;
    *(uint8_t*)0x7fff002010e1 = 0x0;
    *(uint128_t*)0x7fff002010e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t320;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002010ff = 0x0;
    *(uint8_t*)0x7fff002010fe = 0x0;
    *(uint8_t*)0x7fff002010fd = 0x0;
    *(uint8_t*)0x7fff002010fc = 0x0;
    *(uint8_t*)0x7fff002010fb = 0x0;
    *(uint8_t*)0x7fff002010fa = 0x0;
    *(uint8_t*)0x7fff002010f9 = 0x0;
    *(uint8_t*)0x7fff002010f8 = 0x0;
    *(uint8_t*)0x7fff002010f7 = 0x0;
    *(uint8_t*)0x7fff002010f6 = 0x0;
    *(uint8_t*)0x7fff002010f5 = 0x0;
    *(uint8_t*)0x7fff002010f4 = 0x0;
    *(uint8_t*)0x7fff002010f3 = 0x0;
    *(uint8_t*)0x7fff002010f2 = 0x0;
    *(uint8_t*)0x7fff002010f1 = 0x0;
    *(uint128_t*)0x7fff002010f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020110f = 0x0;
    *(uint8_t*)0x7fff0020110e = 0x0;
    *(uint8_t*)0x7fff0020110d = 0x0;
    *(uint8_t*)0x7fff0020110c = 0x0;
    *(uint8_t*)0x7fff0020110b = 0x0;
    *(uint8_t*)0x7fff0020110a = 0x0;
    *(uint8_t*)0x7fff00201109 = 0x0;
    *(uint8_t*)0x7fff00201108 = 0x0;
    *(uint8_t*)0x7fff00201107 = 0x0;
    *(uint8_t*)0x7fff00201106 = 0x0;
    *(uint8_t*)0x7fff00201105 = 0x0;
    *(uint8_t*)0x7fff00201104 = 0x0;
    *(uint8_t*)0x7fff00201103 = 0x0;
    *(uint8_t*)0x7fff00201102 = 0x0;
    *(uint8_t*)0x7fff00201101 = 0x0;
    *(uint128_t*)0x7fff00201100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020111f = 0x0;
    *(uint8_t*)0x7fff0020111e = 0x0;
    *(uint8_t*)0x7fff0020111d = 0x0;
    *(uint8_t*)0x7fff0020111c = 0x0;
    *(uint8_t*)0x7fff0020111b = 0x0;
    *(uint8_t*)0x7fff0020111a = 0x0;
    *(uint8_t*)0x7fff00201119 = 0x0;
    *(uint8_t*)0x7fff00201118 = 0x0;
    *(uint8_t*)0x7fff00201117 = 0x0;
    *(uint8_t*)0x7fff00201116 = 0x0;
    *(uint8_t*)0x7fff00201115 = 0x0;
    *(uint8_t*)0x7fff00201114 = 0x0;
    *(uint8_t*)0x7fff00201113 = 0x0;
    *(uint8_t*)0x7fff00201112 = 0x0;
    *(uint8_t*)0x7fff00201111 = 0x0;
    *(uint128_t*)0x7fff00201110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020112f = 0x0;
    *(uint8_t*)0x7fff0020112e = 0x0;
    *(uint8_t*)0x7fff0020112d = 0x0;
    *(uint8_t*)0x7fff0020112c = 0x0;
    *(uint8_t*)0x7fff0020112b = 0x0;
    *(uint8_t*)0x7fff0020112a = 0x0;
    *(uint8_t*)0x7fff00201129 = 0x0;
    *(uint8_t*)0x7fff00201128 = 0x0;
    *(uint8_t*)0x7fff00201127 = 0x0;
    *(uint8_t*)0x7fff00201126 = 0x0;
    *(uint8_t*)0x7fff00201125 = 0x0;
    *(uint8_t*)0x7fff00201124 = 0x0;
    *(uint8_t*)0x7fff00201123 = 0x0;
    *(uint8_t*)0x7fff00201122 = 0x0;
    *(uint8_t*)0x7fff00201121 = 0x0;
    *(uint128_t*)0x7fff00201120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020113f = 0x0;
    *(uint8_t*)0x7fff0020113e = 0x0;
    *(uint8_t*)0x7fff0020113d = 0x0;
    *(uint8_t*)0x7fff0020113c = 0x0;
    *(uint8_t*)0x7fff0020113b = 0x0;
    *(uint8_t*)0x7fff0020113a = 0x0;
    *(uint8_t*)0x7fff00201139 = 0x0;
    *(uint8_t*)0x7fff00201138 = 0x0;
    *(uint8_t*)0x7fff00201137 = 0x0;
    *(uint8_t*)0x7fff00201136 = 0x0;
    *(uint8_t*)0x7fff00201135 = 0x0;
    *(uint8_t*)0x7fff00201134 = 0x0;
    *(uint8_t*)0x7fff00201133 = 0x0;
    *(uint8_t*)0x7fff00201132 = 0x0;
    *(uint8_t*)0x7fff00201131 = 0x0;
    *(uint128_t*)0x7fff00201130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020114f = 0x0;
    *(uint8_t*)0x7fff0020114e = 0x0;
    *(uint8_t*)0x7fff0020114d = 0x0;
    *(uint8_t*)0x7fff0020114c = 0x0;
    *(uint8_t*)0x7fff0020114b = 0x0;
    *(uint8_t*)0x7fff0020114a = 0x0;
    *(uint8_t*)0x7fff00201149 = 0x0;
    *(uint8_t*)0x7fff00201148 = 0x0;
    *(uint8_t*)0x7fff00201147 = 0x0;
    *(uint8_t*)0x7fff00201146 = 0x0;
    *(uint8_t*)0x7fff00201145 = 0x0;
    *(uint8_t*)0x7fff00201144 = 0x0;
    *(uint8_t*)0x7fff00201143 = 0x0;
    *(uint8_t*)0x7fff00201142 = 0x0;
    *(uint8_t*)0x7fff00201141 = 0x0;
    *(uint128_t*)0x7fff00201140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020115f = 0x0;
    *(uint8_t*)0x7fff0020115e = 0x0;
    *(uint8_t*)0x7fff0020115d = 0x0;
    *(uint8_t*)0x7fff0020115c = 0x0;
    *(uint8_t*)0x7fff0020115b = 0x0;
    *(uint8_t*)0x7fff0020115a = 0x0;
    *(uint8_t*)0x7fff00201159 = 0x0;
    *(uint8_t*)0x7fff00201158 = 0x0;
    *(uint8_t*)0x7fff00201157 = 0x0;
    *(uint8_t*)0x7fff00201156 = 0x0;
    *(uint8_t*)0x7fff00201155 = 0x0;
    *(uint8_t*)0x7fff00201154 = 0x0;
    *(uint8_t*)0x7fff00201153 = 0x0;
    *(uint8_t*)0x7fff00201152 = 0x0;
    *(uint8_t*)0x7fff00201151 = 0x0;
    *(uint128_t*)0x7fff00201150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020116f = 0x0;
    *(uint8_t*)0x7fff0020116e = 0x0;
    *(uint8_t*)0x7fff0020116d = 0x0;
    *(uint8_t*)0x7fff0020116c = 0x0;
    *(uint8_t*)0x7fff0020116b = 0x0;
    *(uint8_t*)0x7fff0020116a = 0x0;
    *(uint8_t*)0x7fff00201169 = 0x0;
    *(uint8_t*)0x7fff00201168 = 0x0;
    *(uint8_t*)0x7fff00201167 = 0x0;
    *(uint8_t*)0x7fff00201166 = 0x0;
    *(uint8_t*)0x7fff00201165 = 0x0;
    *(uint8_t*)0x7fff00201164 = 0x0;
    *(uint8_t*)0x7fff00201163 = 0x0;
    *(uint8_t*)0x7fff00201162 = 0x0;
    *(uint8_t*)0x7fff00201161 = 0x0;
    *(uint128_t*)0x7fff00201160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t321;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020117f = 0x0;
    *(uint8_t*)0x7fff0020117e = 0x0;
    *(uint8_t*)0x7fff0020117d = 0x0;
    *(uint8_t*)0x7fff0020117c = 0x0;
    *(uint8_t*)0x7fff0020117b = 0x0;
    *(uint8_t*)0x7fff0020117a = 0x0;
    *(uint8_t*)0x7fff00201179 = 0x0;
    *(uint8_t*)0x7fff00201178 = 0x0;
    *(uint8_t*)0x7fff00201177 = 0x0;
    *(uint8_t*)0x7fff00201176 = 0x0;
    *(uint8_t*)0x7fff00201175 = 0x0;
    *(uint8_t*)0x7fff00201174 = 0x0;
    *(uint8_t*)0x7fff00201173 = 0x0;
    *(uint8_t*)0x7fff00201172 = 0x0;
    *(uint8_t*)0x7fff00201171 = 0x0;
    *(uint128_t*)0x7fff00201170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020118f = 0x0;
    *(uint8_t*)0x7fff0020118e = 0x0;
    *(uint8_t*)0x7fff0020118d = 0x0;
    *(uint8_t*)0x7fff0020118c = 0x0;
    *(uint8_t*)0x7fff0020118b = 0x0;
    *(uint8_t*)0x7fff0020118a = 0x0;
    *(uint8_t*)0x7fff00201189 = 0x0;
    *(uint8_t*)0x7fff00201188 = 0x0;
    *(uint8_t*)0x7fff00201187 = 0x0;
    *(uint8_t*)0x7fff00201186 = 0x0;
    *(uint8_t*)0x7fff00201185 = 0x0;
    *(uint8_t*)0x7fff00201184 = 0x0;
    *(uint8_t*)0x7fff00201183 = 0x0;
    *(uint8_t*)0x7fff00201182 = 0x0;
    *(uint8_t*)0x7fff00201181 = 0x0;
    *(uint128_t*)0x7fff00201180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020119f = 0x0;
    *(uint8_t*)0x7fff0020119e = 0x0;
    *(uint8_t*)0x7fff0020119d = 0x0;
    *(uint8_t*)0x7fff0020119c = 0x0;
    *(uint8_t*)0x7fff0020119b = 0x0;
    *(uint8_t*)0x7fff0020119a = 0x0;
    *(uint8_t*)0x7fff00201199 = 0x0;
    *(uint8_t*)0x7fff00201198 = 0x0;
    *(uint8_t*)0x7fff00201197 = 0x0;
    *(uint8_t*)0x7fff00201196 = 0x0;
    *(uint8_t*)0x7fff00201195 = 0x0;
    *(uint8_t*)0x7fff00201194 = 0x0;
    *(uint8_t*)0x7fff00201193 = 0x0;
    *(uint8_t*)0x7fff00201192 = 0x0;
    *(uint8_t*)0x7fff00201191 = 0x0;
    *(uint128_t*)0x7fff00201190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002011af = 0x0;
    *(uint8_t*)0x7fff002011ae = 0x0;
    *(uint8_t*)0x7fff002011ad = 0x0;
    *(uint8_t*)0x7fff002011ac = 0x0;
    *(uint8_t*)0x7fff002011ab = 0x0;
    *(uint8_t*)0x7fff002011aa = 0x0;
    *(uint8_t*)0x7fff002011a9 = 0x0;
    *(uint8_t*)0x7fff002011a8 = 0x0;
    *(uint8_t*)0x7fff002011a7 = 0x0;
    *(uint8_t*)0x7fff002011a6 = 0x0;
    *(uint8_t*)0x7fff002011a5 = 0x0;
    *(uint8_t*)0x7fff002011a4 = 0x0;
    *(uint8_t*)0x7fff002011a3 = 0x0;
    *(uint8_t*)0x7fff002011a2 = 0x0;
    *(uint8_t*)0x7fff002011a1 = 0x0;
    *(uint128_t*)0x7fff002011a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002011bf = 0x0;
    *(uint8_t*)0x7fff002011be = 0x0;
    *(uint8_t*)0x7fff002011bd = 0x0;
    *(uint8_t*)0x7fff002011bc = 0x0;
    *(uint8_t*)0x7fff002011bb = 0x0;
    *(uint8_t*)0x7fff002011ba = 0x0;
    *(uint8_t*)0x7fff002011b9 = 0x0;
    *(uint8_t*)0x7fff002011b8 = 0x0;
    *(uint8_t*)0x7fff002011b7 = 0x0;
    *(uint8_t*)0x7fff002011b6 = 0x0;
    *(uint8_t*)0x7fff002011b5 = 0x0;
    *(uint8_t*)0x7fff002011b4 = 0x0;
    *(uint8_t*)0x7fff002011b3 = 0x0;
    *(uint8_t*)0x7fff002011b2 = 0x0;
    *(uint8_t*)0x7fff002011b1 = 0x0;
    *(uint128_t*)0x7fff002011b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002011cf = 0x0;
    *(uint8_t*)0x7fff002011ce = 0x0;
    *(uint8_t*)0x7fff002011cd = 0x0;
    *(uint8_t*)0x7fff002011cc = 0x0;
    *(uint8_t*)0x7fff002011cb = 0x0;
    *(uint8_t*)0x7fff002011ca = 0x0;
    *(uint8_t*)0x7fff002011c9 = 0x0;
    *(uint8_t*)0x7fff002011c8 = 0x0;
    *(uint8_t*)0x7fff002011c7 = 0x0;
    *(uint8_t*)0x7fff002011c6 = 0x0;
    *(uint8_t*)0x7fff002011c5 = 0x0;
    *(uint8_t*)0x7fff002011c4 = 0x0;
    *(uint8_t*)0x7fff002011c3 = 0x0;
    *(uint8_t*)0x7fff002011c2 = 0x0;
    *(uint8_t*)0x7fff002011c1 = 0x0;
    *(uint128_t*)0x7fff002011c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002011df = 0x0;
    *(uint8_t*)0x7fff002011de = 0x0;
    *(uint8_t*)0x7fff002011dd = 0x0;
    *(uint8_t*)0x7fff002011dc = 0x0;
    *(uint8_t*)0x7fff002011db = 0x0;
    *(uint8_t*)0x7fff002011da = 0x0;
    *(uint8_t*)0x7fff002011d9 = 0x0;
    *(uint8_t*)0x7fff002011d8 = 0x0;
    *(uint8_t*)0x7fff002011d7 = 0x0;
    *(uint8_t*)0x7fff002011d6 = 0x0;
    *(uint8_t*)0x7fff002011d5 = 0x0;
    *(uint8_t*)0x7fff002011d4 = 0x0;
    *(uint8_t*)0x7fff002011d3 = 0x0;
    *(uint8_t*)0x7fff002011d2 = 0x0;
    *(uint8_t*)0x7fff002011d1 = 0x0;
    *(uint128_t*)0x7fff002011d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002011ef = 0x0;
    *(uint8_t*)0x7fff002011ee = 0x0;
    *(uint8_t*)0x7fff002011ed = 0x0;
    *(uint8_t*)0x7fff002011ec = 0x0;
    *(uint8_t*)0x7fff002011eb = 0x0;
    *(uint8_t*)0x7fff002011ea = 0x0;
    *(uint8_t*)0x7fff002011e9 = 0x0;
    *(uint8_t*)0x7fff002011e8 = 0x0;
    *(uint8_t*)0x7fff002011e7 = 0x0;
    *(uint8_t*)0x7fff002011e6 = 0x0;
    *(uint8_t*)0x7fff002011e5 = 0x0;
    *(uint8_t*)0x7fff002011e4 = 0x0;
    *(uint8_t*)0x7fff002011e3 = 0x0;
    *(uint8_t*)0x7fff002011e2 = 0x0;
    *(uint8_t*)0x7fff002011e1 = 0x0;
    *(uint128_t*)0x7fff002011e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t322;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002011ff = 0x0;
    *(uint8_t*)0x7fff002011fe = 0x0;
    *(uint8_t*)0x7fff002011fd = 0x0;
    *(uint8_t*)0x7fff002011fc = 0x0;
    *(uint8_t*)0x7fff002011fb = 0x0;
    *(uint8_t*)0x7fff002011fa = 0x0;
    *(uint8_t*)0x7fff002011f9 = 0x0;
    *(uint8_t*)0x7fff002011f8 = 0x0;
    *(uint8_t*)0x7fff002011f7 = 0x0;
    *(uint8_t*)0x7fff002011f6 = 0x0;
    *(uint8_t*)0x7fff002011f5 = 0x0;
    *(uint8_t*)0x7fff002011f4 = 0x0;
    *(uint8_t*)0x7fff002011f3 = 0x0;
    *(uint8_t*)0x7fff002011f2 = 0x0;
    *(uint8_t*)0x7fff002011f1 = 0x0;
    *(uint128_t*)0x7fff002011f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020120f = 0x0;
    *(uint8_t*)0x7fff0020120e = 0x0;
    *(uint8_t*)0x7fff0020120d = 0x0;
    *(uint8_t*)0x7fff0020120c = 0x0;
    *(uint8_t*)0x7fff0020120b = 0x0;
    *(uint8_t*)0x7fff0020120a = 0x0;
    *(uint8_t*)0x7fff00201209 = 0x0;
    *(uint8_t*)0x7fff00201208 = 0x0;
    *(uint8_t*)0x7fff00201207 = 0x0;
    *(uint8_t*)0x7fff00201206 = 0x0;
    *(uint8_t*)0x7fff00201205 = 0x0;
    *(uint8_t*)0x7fff00201204 = 0x0;
    *(uint8_t*)0x7fff00201203 = 0x0;
    *(uint8_t*)0x7fff00201202 = 0x0;
    *(uint8_t*)0x7fff00201201 = 0x0;
    *(uint128_t*)0x7fff00201200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020121f = 0x0;
    *(uint8_t*)0x7fff0020121e = 0x0;
    *(uint8_t*)0x7fff0020121d = 0x0;
    *(uint8_t*)0x7fff0020121c = 0x0;
    *(uint8_t*)0x7fff0020121b = 0x0;
    *(uint8_t*)0x7fff0020121a = 0x0;
    *(uint8_t*)0x7fff00201219 = 0x0;
    *(uint8_t*)0x7fff00201218 = 0x0;
    *(uint8_t*)0x7fff00201217 = 0x0;
    *(uint8_t*)0x7fff00201216 = 0x0;
    *(uint8_t*)0x7fff00201215 = 0x0;
    *(uint8_t*)0x7fff00201214 = 0x0;
    *(uint8_t*)0x7fff00201213 = 0x0;
    *(uint8_t*)0x7fff00201212 = 0x0;
    *(uint8_t*)0x7fff00201211 = 0x0;
    *(uint128_t*)0x7fff00201210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020122f = 0x0;
    *(uint8_t*)0x7fff0020122e = 0x0;
    *(uint8_t*)0x7fff0020122d = 0x0;
    *(uint8_t*)0x7fff0020122c = 0x0;
    *(uint8_t*)0x7fff0020122b = 0x0;
    *(uint8_t*)0x7fff0020122a = 0x0;
    *(uint8_t*)0x7fff00201229 = 0x0;
    *(uint8_t*)0x7fff00201228 = 0x0;
    *(uint8_t*)0x7fff00201227 = 0x0;
    *(uint8_t*)0x7fff00201226 = 0x0;
    *(uint8_t*)0x7fff00201225 = 0x0;
    *(uint8_t*)0x7fff00201224 = 0x0;
    *(uint8_t*)0x7fff00201223 = 0x0;
    *(uint8_t*)0x7fff00201222 = 0x0;
    *(uint8_t*)0x7fff00201221 = 0x0;
    *(uint128_t*)0x7fff00201220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020123f = 0x0;
    *(uint8_t*)0x7fff0020123e = 0x0;
    *(uint8_t*)0x7fff0020123d = 0x0;
    *(uint8_t*)0x7fff0020123c = 0x0;
    *(uint8_t*)0x7fff0020123b = 0x0;
    *(uint8_t*)0x7fff0020123a = 0x0;
    *(uint8_t*)0x7fff00201239 = 0x0;
    *(uint8_t*)0x7fff00201238 = 0x0;
    *(uint8_t*)0x7fff00201237 = 0x0;
    *(uint8_t*)0x7fff00201236 = 0x0;
    *(uint8_t*)0x7fff00201235 = 0x0;
    *(uint8_t*)0x7fff00201234 = 0x0;
    *(uint8_t*)0x7fff00201233 = 0x0;
    *(uint8_t*)0x7fff00201232 = 0x0;
    *(uint8_t*)0x7fff00201231 = 0x0;
    *(uint128_t*)0x7fff00201230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020124f = 0x0;
    *(uint8_t*)0x7fff0020124e = 0x0;
    *(uint8_t*)0x7fff0020124d = 0x0;
    *(uint8_t*)0x7fff0020124c = 0x0;
    *(uint8_t*)0x7fff0020124b = 0x0;
    *(uint8_t*)0x7fff0020124a = 0x0;
    *(uint8_t*)0x7fff00201249 = 0x0;
    *(uint8_t*)0x7fff00201248 = 0x0;
    *(uint8_t*)0x7fff00201247 = 0x0;
    *(uint8_t*)0x7fff00201246 = 0x0;
    *(uint8_t*)0x7fff00201245 = 0x0;
    *(uint8_t*)0x7fff00201244 = 0x0;
    *(uint8_t*)0x7fff00201243 = 0x0;
    *(uint8_t*)0x7fff00201242 = 0x0;
    *(uint8_t*)0x7fff00201241 = 0x0;
    *(uint128_t*)0x7fff00201240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020125f = 0x0;
    *(uint8_t*)0x7fff0020125e = 0x0;
    *(uint8_t*)0x7fff0020125d = 0x0;
    *(uint8_t*)0x7fff0020125c = 0x0;
    *(uint8_t*)0x7fff0020125b = 0x0;
    *(uint8_t*)0x7fff0020125a = 0x0;
    *(uint8_t*)0x7fff00201259 = 0x0;
    *(uint8_t*)0x7fff00201258 = 0x0;
    *(uint8_t*)0x7fff00201257 = 0x0;
    *(uint8_t*)0x7fff00201256 = 0x0;
    *(uint8_t*)0x7fff00201255 = 0x0;
    *(uint8_t*)0x7fff00201254 = 0x0;
    *(uint8_t*)0x7fff00201253 = 0x0;
    *(uint8_t*)0x7fff00201252 = 0x0;
    *(uint8_t*)0x7fff00201251 = 0x0;
    *(uint128_t*)0x7fff00201250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020126f = 0x0;
    *(uint8_t*)0x7fff0020126e = 0x0;
    *(uint8_t*)0x7fff0020126d = 0x0;
    *(uint8_t*)0x7fff0020126c = 0x0;
    *(uint8_t*)0x7fff0020126b = 0x0;
    *(uint8_t*)0x7fff0020126a = 0x0;
    *(uint8_t*)0x7fff00201269 = 0x0;
    *(uint8_t*)0x7fff00201268 = 0x0;
    *(uint8_t*)0x7fff00201267 = 0x0;
    *(uint8_t*)0x7fff00201266 = 0x0;
    *(uint8_t*)0x7fff00201265 = 0x0;
    *(uint8_t*)0x7fff00201264 = 0x0;
    *(uint8_t*)0x7fff00201263 = 0x0;
    *(uint8_t*)0x7fff00201262 = 0x0;
    *(uint8_t*)0x7fff00201261 = 0x0;
    *(uint128_t*)0x7fff00201260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t323;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020127f = 0x0;
    *(uint8_t*)0x7fff0020127e = 0x0;
    *(uint8_t*)0x7fff0020127d = 0x0;
    *(uint8_t*)0x7fff0020127c = 0x0;
    *(uint8_t*)0x7fff0020127b = 0x0;
    *(uint8_t*)0x7fff0020127a = 0x0;
    *(uint8_t*)0x7fff00201279 = 0x0;
    *(uint8_t*)0x7fff00201278 = 0x0;
    *(uint8_t*)0x7fff00201277 = 0x0;
    *(uint8_t*)0x7fff00201276 = 0x0;
    *(uint8_t*)0x7fff00201275 = 0x0;
    *(uint8_t*)0x7fff00201274 = 0x0;
    *(uint8_t*)0x7fff00201273 = 0x0;
    *(uint8_t*)0x7fff00201272 = 0x0;
    *(uint8_t*)0x7fff00201271 = 0x0;
    *(uint128_t*)0x7fff00201270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020128f = 0x0;
    *(uint8_t*)0x7fff0020128e = 0x0;
    *(uint8_t*)0x7fff0020128d = 0x0;
    *(uint8_t*)0x7fff0020128c = 0x0;
    *(uint8_t*)0x7fff0020128b = 0x0;
    *(uint8_t*)0x7fff0020128a = 0x0;
    *(uint8_t*)0x7fff00201289 = 0x0;
    *(uint8_t*)0x7fff00201288 = 0x0;
    *(uint8_t*)0x7fff00201287 = 0x0;
    *(uint8_t*)0x7fff00201286 = 0x0;
    *(uint8_t*)0x7fff00201285 = 0x0;
    *(uint8_t*)0x7fff00201284 = 0x0;
    *(uint8_t*)0x7fff00201283 = 0x0;
    *(uint8_t*)0x7fff00201282 = 0x0;
    *(uint8_t*)0x7fff00201281 = 0x0;
    *(uint128_t*)0x7fff00201280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020129f = 0x0;
    *(uint8_t*)0x7fff0020129e = 0x0;
    *(uint8_t*)0x7fff0020129d = 0x0;
    *(uint8_t*)0x7fff0020129c = 0x0;
    *(uint8_t*)0x7fff0020129b = 0x0;
    *(uint8_t*)0x7fff0020129a = 0x0;
    *(uint8_t*)0x7fff00201299 = 0x0;
    *(uint8_t*)0x7fff00201298 = 0x0;
    *(uint8_t*)0x7fff00201297 = 0x0;
    *(uint8_t*)0x7fff00201296 = 0x0;
    *(uint8_t*)0x7fff00201295 = 0x0;
    *(uint8_t*)0x7fff00201294 = 0x0;
    *(uint8_t*)0x7fff00201293 = 0x0;
    *(uint8_t*)0x7fff00201292 = 0x0;
    *(uint8_t*)0x7fff00201291 = 0x0;
    *(uint128_t*)0x7fff00201290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002012af = 0x0;
    *(uint8_t*)0x7fff002012ae = 0x0;
    *(uint8_t*)0x7fff002012ad = 0x0;
    *(uint8_t*)0x7fff002012ac = 0x0;
    *(uint8_t*)0x7fff002012ab = 0x0;
    *(uint8_t*)0x7fff002012aa = 0x0;
    *(uint8_t*)0x7fff002012a9 = 0x0;
    *(uint8_t*)0x7fff002012a8 = 0x0;
    *(uint8_t*)0x7fff002012a7 = 0x0;
    *(uint8_t*)0x7fff002012a6 = 0x0;
    *(uint8_t*)0x7fff002012a5 = 0x0;
    *(uint8_t*)0x7fff002012a4 = 0x0;
    *(uint8_t*)0x7fff002012a3 = 0x0;
    *(uint8_t*)0x7fff002012a2 = 0x0;
    *(uint8_t*)0x7fff002012a1 = 0x0;
    *(uint128_t*)0x7fff002012a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002012bf = 0x0;
    *(uint8_t*)0x7fff002012be = 0x0;
    *(uint8_t*)0x7fff002012bd = 0x0;
    *(uint8_t*)0x7fff002012bc = 0x0;
    *(uint8_t*)0x7fff002012bb = 0x0;
    *(uint8_t*)0x7fff002012ba = 0x0;
    *(uint8_t*)0x7fff002012b9 = 0x0;
    *(uint8_t*)0x7fff002012b8 = 0x0;
    *(uint8_t*)0x7fff002012b7 = 0x0;
    *(uint8_t*)0x7fff002012b6 = 0x0;
    *(uint8_t*)0x7fff002012b5 = 0x0;
    *(uint8_t*)0x7fff002012b4 = 0x0;
    *(uint8_t*)0x7fff002012b3 = 0x0;
    *(uint8_t*)0x7fff002012b2 = 0x0;
    *(uint8_t*)0x7fff002012b1 = 0x0;
    *(uint128_t*)0x7fff002012b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002012cf = 0x0;
    *(uint8_t*)0x7fff002012ce = 0x0;
    *(uint8_t*)0x7fff002012cd = 0x0;
    *(uint8_t*)0x7fff002012cc = 0x0;
    *(uint8_t*)0x7fff002012cb = 0x0;
    *(uint8_t*)0x7fff002012ca = 0x0;
    *(uint8_t*)0x7fff002012c9 = 0x0;
    *(uint8_t*)0x7fff002012c8 = 0x0;
    *(uint8_t*)0x7fff002012c7 = 0x0;
    *(uint8_t*)0x7fff002012c6 = 0x0;
    *(uint8_t*)0x7fff002012c5 = 0x0;
    *(uint8_t*)0x7fff002012c4 = 0x0;
    *(uint8_t*)0x7fff002012c3 = 0x0;
    *(uint8_t*)0x7fff002012c2 = 0x0;
    *(uint8_t*)0x7fff002012c1 = 0x0;
    *(uint128_t*)0x7fff002012c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002012df = 0x0;
    *(uint8_t*)0x7fff002012de = 0x0;
    *(uint8_t*)0x7fff002012dd = 0x0;
    *(uint8_t*)0x7fff002012dc = 0x0;
    *(uint8_t*)0x7fff002012db = 0x0;
    *(uint8_t*)0x7fff002012da = 0x0;
    *(uint8_t*)0x7fff002012d9 = 0x0;
    *(uint8_t*)0x7fff002012d8 = 0x0;
    *(uint8_t*)0x7fff002012d7 = 0x0;
    *(uint8_t*)0x7fff002012d6 = 0x0;
    *(uint8_t*)0x7fff002012d5 = 0x0;
    *(uint8_t*)0x7fff002012d4 = 0x0;
    *(uint8_t*)0x7fff002012d3 = 0x0;
    *(uint8_t*)0x7fff002012d2 = 0x0;
    *(uint8_t*)0x7fff002012d1 = 0x0;
    *(uint128_t*)0x7fff002012d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002012ef = 0x0;
    *(uint8_t*)0x7fff002012ee = 0x0;
    *(uint8_t*)0x7fff002012ed = 0x0;
    *(uint8_t*)0x7fff002012ec = 0x0;
    *(uint8_t*)0x7fff002012eb = 0x0;
    *(uint8_t*)0x7fff002012ea = 0x0;
    *(uint8_t*)0x7fff002012e9 = 0x0;
    *(uint8_t*)0x7fff002012e8 = 0x0;
    *(uint8_t*)0x7fff002012e7 = 0x0;
    *(uint8_t*)0x7fff002012e6 = 0x0;
    *(uint8_t*)0x7fff002012e5 = 0x0;
    *(uint8_t*)0x7fff002012e4 = 0x0;
    *(uint8_t*)0x7fff002012e3 = 0x0;
    *(uint8_t*)0x7fff002012e2 = 0x0;
    *(uint8_t*)0x7fff002012e1 = 0x0;
    *(uint128_t*)0x7fff002012e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t324;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002012ff = 0x0;
    *(uint8_t*)0x7fff002012fe = 0x0;
    *(uint8_t*)0x7fff002012fd = 0x0;
    *(uint8_t*)0x7fff002012fc = 0x0;
    *(uint8_t*)0x7fff002012fb = 0x0;
    *(uint8_t*)0x7fff002012fa = 0x0;
    *(uint8_t*)0x7fff002012f9 = 0x0;
    *(uint8_t*)0x7fff002012f8 = 0x0;
    *(uint8_t*)0x7fff002012f7 = 0x0;
    *(uint8_t*)0x7fff002012f6 = 0x0;
    *(uint8_t*)0x7fff002012f5 = 0x0;
    *(uint8_t*)0x7fff002012f4 = 0x0;
    *(uint8_t*)0x7fff002012f3 = 0x0;
    *(uint8_t*)0x7fff002012f2 = 0x0;
    *(uint8_t*)0x7fff002012f1 = 0x0;
    *(uint128_t*)0x7fff002012f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020130f = 0x0;
    *(uint8_t*)0x7fff0020130e = 0x0;
    *(uint8_t*)0x7fff0020130d = 0x0;
    *(uint8_t*)0x7fff0020130c = 0x0;
    *(uint8_t*)0x7fff0020130b = 0x0;
    *(uint8_t*)0x7fff0020130a = 0x0;
    *(uint8_t*)0x7fff00201309 = 0x0;
    *(uint8_t*)0x7fff00201308 = 0x0;
    *(uint8_t*)0x7fff00201307 = 0x0;
    *(uint8_t*)0x7fff00201306 = 0x0;
    *(uint8_t*)0x7fff00201305 = 0x0;
    *(uint8_t*)0x7fff00201304 = 0x0;
    *(uint8_t*)0x7fff00201303 = 0x0;
    *(uint8_t*)0x7fff00201302 = 0x0;
    *(uint8_t*)0x7fff00201301 = 0x0;
    *(uint128_t*)0x7fff00201300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020131f = 0x0;
    *(uint8_t*)0x7fff0020131e = 0x0;
    *(uint8_t*)0x7fff0020131d = 0x0;
    *(uint8_t*)0x7fff0020131c = 0x0;
    *(uint8_t*)0x7fff0020131b = 0x0;
    *(uint8_t*)0x7fff0020131a = 0x0;
    *(uint8_t*)0x7fff00201319 = 0x0;
    *(uint8_t*)0x7fff00201318 = 0x0;
    *(uint8_t*)0x7fff00201317 = 0x0;
    *(uint8_t*)0x7fff00201316 = 0x0;
    *(uint8_t*)0x7fff00201315 = 0x0;
    *(uint8_t*)0x7fff00201314 = 0x0;
    *(uint8_t*)0x7fff00201313 = 0x0;
    *(uint8_t*)0x7fff00201312 = 0x0;
    *(uint8_t*)0x7fff00201311 = 0x0;
    *(uint128_t*)0x7fff00201310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020132f = 0x0;
    *(uint8_t*)0x7fff0020132e = 0x0;
    *(uint8_t*)0x7fff0020132d = 0x0;
    *(uint8_t*)0x7fff0020132c = 0x0;
    *(uint8_t*)0x7fff0020132b = 0x0;
    *(uint8_t*)0x7fff0020132a = 0x0;
    *(uint8_t*)0x7fff00201329 = 0x0;
    *(uint8_t*)0x7fff00201328 = 0x0;
    *(uint8_t*)0x7fff00201327 = 0x0;
    *(uint8_t*)0x7fff00201326 = 0x0;
    *(uint8_t*)0x7fff00201325 = 0x0;
    *(uint8_t*)0x7fff00201324 = 0x0;
    *(uint8_t*)0x7fff00201323 = 0x0;
    *(uint8_t*)0x7fff00201322 = 0x0;
    *(uint8_t*)0x7fff00201321 = 0x0;
    *(uint128_t*)0x7fff00201320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020133f = 0x0;
    *(uint8_t*)0x7fff0020133e = 0x0;
    *(uint8_t*)0x7fff0020133d = 0x0;
    *(uint8_t*)0x7fff0020133c = 0x0;
    *(uint8_t*)0x7fff0020133b = 0x0;
    *(uint8_t*)0x7fff0020133a = 0x0;
    *(uint8_t*)0x7fff00201339 = 0x0;
    *(uint8_t*)0x7fff00201338 = 0x0;
    *(uint8_t*)0x7fff00201337 = 0x0;
    *(uint8_t*)0x7fff00201336 = 0x0;
    *(uint8_t*)0x7fff00201335 = 0x0;
    *(uint8_t*)0x7fff00201334 = 0x0;
    *(uint8_t*)0x7fff00201333 = 0x0;
    *(uint8_t*)0x7fff00201332 = 0x0;
    *(uint8_t*)0x7fff00201331 = 0x0;
    *(uint128_t*)0x7fff00201330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020134f = 0x0;
    *(uint8_t*)0x7fff0020134e = 0x0;
    *(uint8_t*)0x7fff0020134d = 0x0;
    *(uint8_t*)0x7fff0020134c = 0x0;
    *(uint8_t*)0x7fff0020134b = 0x0;
    *(uint8_t*)0x7fff0020134a = 0x0;
    *(uint8_t*)0x7fff00201349 = 0x0;
    *(uint8_t*)0x7fff00201348 = 0x0;
    *(uint8_t*)0x7fff00201347 = 0x0;
    *(uint8_t*)0x7fff00201346 = 0x0;
    *(uint8_t*)0x7fff00201345 = 0x0;
    *(uint8_t*)0x7fff00201344 = 0x0;
    *(uint8_t*)0x7fff00201343 = 0x0;
    *(uint8_t*)0x7fff00201342 = 0x0;
    *(uint8_t*)0x7fff00201341 = 0x0;
    *(uint128_t*)0x7fff00201340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020135f = 0x0;
    *(uint8_t*)0x7fff0020135e = 0x0;
    *(uint8_t*)0x7fff0020135d = 0x0;
    *(uint8_t*)0x7fff0020135c = 0x0;
    *(uint8_t*)0x7fff0020135b = 0x0;
    *(uint8_t*)0x7fff0020135a = 0x0;
    *(uint8_t*)0x7fff00201359 = 0x0;
    *(uint8_t*)0x7fff00201358 = 0x0;
    *(uint8_t*)0x7fff00201357 = 0x0;
    *(uint8_t*)0x7fff00201356 = 0x0;
    *(uint8_t*)0x7fff00201355 = 0x0;
    *(uint8_t*)0x7fff00201354 = 0x0;
    *(uint8_t*)0x7fff00201353 = 0x0;
    *(uint8_t*)0x7fff00201352 = 0x0;
    *(uint8_t*)0x7fff00201351 = 0x0;
    *(uint128_t*)0x7fff00201350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020136f = 0x0;
    *(uint8_t*)0x7fff0020136e = 0x0;
    *(uint8_t*)0x7fff0020136d = 0x0;
    *(uint8_t*)0x7fff0020136c = 0x0;
    *(uint8_t*)0x7fff0020136b = 0x0;
    *(uint8_t*)0x7fff0020136a = 0x0;
    *(uint8_t*)0x7fff00201369 = 0x0;
    *(uint8_t*)0x7fff00201368 = 0x0;
    *(uint8_t*)0x7fff00201367 = 0x0;
    *(uint8_t*)0x7fff00201366 = 0x0;
    *(uint8_t*)0x7fff00201365 = 0x0;
    *(uint8_t*)0x7fff00201364 = 0x0;
    *(uint8_t*)0x7fff00201363 = 0x0;
    *(uint8_t*)0x7fff00201362 = 0x0;
    *(uint8_t*)0x7fff00201361 = 0x0;
    *(uint128_t*)0x7fff00201360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t325;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020137f = 0x0;
    *(uint8_t*)0x7fff0020137e = 0x0;
    *(uint8_t*)0x7fff0020137d = 0x0;
    *(uint8_t*)0x7fff0020137c = 0x0;
    *(uint8_t*)0x7fff0020137b = 0x0;
    *(uint8_t*)0x7fff0020137a = 0x0;
    *(uint8_t*)0x7fff00201379 = 0x0;
    *(uint8_t*)0x7fff00201378 = 0x0;
    *(uint8_t*)0x7fff00201377 = 0x0;
    *(uint8_t*)0x7fff00201376 = 0x0;
    *(uint8_t*)0x7fff00201375 = 0x0;
    *(uint8_t*)0x7fff00201374 = 0x0;
    *(uint8_t*)0x7fff00201373 = 0x0;
    *(uint8_t*)0x7fff00201372 = 0x0;
    *(uint8_t*)0x7fff00201371 = 0x0;
    *(uint128_t*)0x7fff00201370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020138f = 0x0;
    *(uint8_t*)0x7fff0020138e = 0x0;
    *(uint8_t*)0x7fff0020138d = 0x0;
    *(uint8_t*)0x7fff0020138c = 0x0;
    *(uint8_t*)0x7fff0020138b = 0x0;
    *(uint8_t*)0x7fff0020138a = 0x0;
    *(uint8_t*)0x7fff00201389 = 0x0;
    *(uint8_t*)0x7fff00201388 = 0x0;
    *(uint8_t*)0x7fff00201387 = 0x0;
    *(uint8_t*)0x7fff00201386 = 0x0;
    *(uint8_t*)0x7fff00201385 = 0x0;
    *(uint8_t*)0x7fff00201384 = 0x0;
    *(uint8_t*)0x7fff00201383 = 0x0;
    *(uint8_t*)0x7fff00201382 = 0x0;
    *(uint8_t*)0x7fff00201381 = 0x0;
    *(uint128_t*)0x7fff00201380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020139f = 0x0;
    *(uint8_t*)0x7fff0020139e = 0x0;
    *(uint8_t*)0x7fff0020139d = 0x0;
    *(uint8_t*)0x7fff0020139c = 0x0;
    *(uint8_t*)0x7fff0020139b = 0x0;
    *(uint8_t*)0x7fff0020139a = 0x0;
    *(uint8_t*)0x7fff00201399 = 0x0;
    *(uint8_t*)0x7fff00201398 = 0x0;
    *(uint8_t*)0x7fff00201397 = 0x0;
    *(uint8_t*)0x7fff00201396 = 0x0;
    *(uint8_t*)0x7fff00201395 = 0x0;
    *(uint8_t*)0x7fff00201394 = 0x0;
    *(uint8_t*)0x7fff00201393 = 0x0;
    *(uint8_t*)0x7fff00201392 = 0x0;
    *(uint8_t*)0x7fff00201391 = 0x0;
    *(uint128_t*)0x7fff00201390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002013af = 0x0;
    *(uint8_t*)0x7fff002013ae = 0x0;
    *(uint8_t*)0x7fff002013ad = 0x0;
    *(uint8_t*)0x7fff002013ac = 0x0;
    *(uint8_t*)0x7fff002013ab = 0x0;
    *(uint8_t*)0x7fff002013aa = 0x0;
    *(uint8_t*)0x7fff002013a9 = 0x0;
    *(uint8_t*)0x7fff002013a8 = 0x0;
    *(uint8_t*)0x7fff002013a7 = 0x0;
    *(uint8_t*)0x7fff002013a6 = 0x0;
    *(uint8_t*)0x7fff002013a5 = 0x0;
    *(uint8_t*)0x7fff002013a4 = 0x0;
    *(uint8_t*)0x7fff002013a3 = 0x0;
    *(uint8_t*)0x7fff002013a2 = 0x0;
    *(uint8_t*)0x7fff002013a1 = 0x0;
    *(uint128_t*)0x7fff002013a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002013bf = 0x0;
    *(uint8_t*)0x7fff002013be = 0x0;
    *(uint8_t*)0x7fff002013bd = 0x0;
    *(uint8_t*)0x7fff002013bc = 0x0;
    *(uint8_t*)0x7fff002013bb = 0x0;
    *(uint8_t*)0x7fff002013ba = 0x0;
    *(uint8_t*)0x7fff002013b9 = 0x0;
    *(uint8_t*)0x7fff002013b8 = 0x0;
    *(uint8_t*)0x7fff002013b7 = 0x0;
    *(uint8_t*)0x7fff002013b6 = 0x0;
    *(uint8_t*)0x7fff002013b5 = 0x0;
    *(uint8_t*)0x7fff002013b4 = 0x0;
    *(uint8_t*)0x7fff002013b3 = 0x0;
    *(uint8_t*)0x7fff002013b2 = 0x0;
    *(uint8_t*)0x7fff002013b1 = 0x0;
    *(uint128_t*)0x7fff002013b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002013cf = 0x0;
    *(uint8_t*)0x7fff002013ce = 0x0;
    *(uint8_t*)0x7fff002013cd = 0x0;
    *(uint8_t*)0x7fff002013cc = 0x0;
    *(uint8_t*)0x7fff002013cb = 0x0;
    *(uint8_t*)0x7fff002013ca = 0x0;
    *(uint8_t*)0x7fff002013c9 = 0x0;
    *(uint8_t*)0x7fff002013c8 = 0x0;
    *(uint8_t*)0x7fff002013c7 = 0x0;
    *(uint8_t*)0x7fff002013c6 = 0x0;
    *(uint8_t*)0x7fff002013c5 = 0x0;
    *(uint8_t*)0x7fff002013c4 = 0x0;
    *(uint8_t*)0x7fff002013c3 = 0x0;
    *(uint8_t*)0x7fff002013c2 = 0x0;
    *(uint8_t*)0x7fff002013c1 = 0x0;
    *(uint128_t*)0x7fff002013c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002013df = 0x0;
    *(uint8_t*)0x7fff002013de = 0x0;
    *(uint8_t*)0x7fff002013dd = 0x0;
    *(uint8_t*)0x7fff002013dc = 0x0;
    *(uint8_t*)0x7fff002013db = 0x0;
    *(uint8_t*)0x7fff002013da = 0x0;
    *(uint8_t*)0x7fff002013d9 = 0x0;
    *(uint8_t*)0x7fff002013d8 = 0x0;
    *(uint8_t*)0x7fff002013d7 = 0x0;
    *(uint8_t*)0x7fff002013d6 = 0x0;
    *(uint8_t*)0x7fff002013d5 = 0x0;
    *(uint8_t*)0x7fff002013d4 = 0x0;
    *(uint8_t*)0x7fff002013d3 = 0x0;
    *(uint8_t*)0x7fff002013d2 = 0x0;
    *(uint8_t*)0x7fff002013d1 = 0x0;
    *(uint128_t*)0x7fff002013d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002013ef = 0x0;
    *(uint8_t*)0x7fff002013ee = 0x0;
    *(uint8_t*)0x7fff002013ed = 0x0;
    *(uint8_t*)0x7fff002013ec = 0x0;
    *(uint8_t*)0x7fff002013eb = 0x0;
    *(uint8_t*)0x7fff002013ea = 0x0;
    *(uint8_t*)0x7fff002013e9 = 0x0;
    *(uint8_t*)0x7fff002013e8 = 0x0;
    *(uint8_t*)0x7fff002013e7 = 0x0;
    *(uint8_t*)0x7fff002013e6 = 0x0;
    *(uint8_t*)0x7fff002013e5 = 0x0;
    *(uint8_t*)0x7fff002013e4 = 0x0;
    *(uint8_t*)0x7fff002013e3 = 0x0;
    *(uint8_t*)0x7fff002013e2 = 0x0;
    *(uint8_t*)0x7fff002013e1 = 0x0;
    *(uint128_t*)0x7fff002013e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t326;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002013ff = 0x0;
    *(uint8_t*)0x7fff002013fe = 0x0;
    *(uint8_t*)0x7fff002013fd = 0x0;
    *(uint8_t*)0x7fff002013fc = 0x0;
    *(uint8_t*)0x7fff002013fb = 0x0;
    *(uint8_t*)0x7fff002013fa = 0x0;
    *(uint8_t*)0x7fff002013f9 = 0x0;
    *(uint8_t*)0x7fff002013f8 = 0x0;
    *(uint8_t*)0x7fff002013f7 = 0x0;
    *(uint8_t*)0x7fff002013f6 = 0x0;
    *(uint8_t*)0x7fff002013f5 = 0x0;
    *(uint8_t*)0x7fff002013f4 = 0x0;
    *(uint8_t*)0x7fff002013f3 = 0x0;
    *(uint8_t*)0x7fff002013f2 = 0x0;
    *(uint8_t*)0x7fff002013f1 = 0x0;
    *(uint128_t*)0x7fff002013f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020140f = 0x0;
    *(uint8_t*)0x7fff0020140e = 0x0;
    *(uint8_t*)0x7fff0020140d = 0x0;
    *(uint8_t*)0x7fff0020140c = 0x0;
    *(uint8_t*)0x7fff0020140b = 0x0;
    *(uint8_t*)0x7fff0020140a = 0x0;
    *(uint8_t*)0x7fff00201409 = 0x0;
    *(uint8_t*)0x7fff00201408 = 0x0;
    *(uint8_t*)0x7fff00201407 = 0x0;
    *(uint8_t*)0x7fff00201406 = 0x0;
    *(uint8_t*)0x7fff00201405 = 0x0;
    *(uint8_t*)0x7fff00201404 = 0x0;
    *(uint8_t*)0x7fff00201403 = 0x0;
    *(uint8_t*)0x7fff00201402 = 0x0;
    *(uint8_t*)0x7fff00201401 = 0x0;
    *(uint128_t*)0x7fff00201400 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020141f = 0x0;
    *(uint8_t*)0x7fff0020141e = 0x0;
    *(uint8_t*)0x7fff0020141d = 0x0;
    *(uint8_t*)0x7fff0020141c = 0x0;
    *(uint8_t*)0x7fff0020141b = 0x0;
    *(uint8_t*)0x7fff0020141a = 0x0;
    *(uint8_t*)0x7fff00201419 = 0x0;
    *(uint8_t*)0x7fff00201418 = 0x0;
    *(uint8_t*)0x7fff00201417 = 0x0;
    *(uint8_t*)0x7fff00201416 = 0x0;
    *(uint8_t*)0x7fff00201415 = 0x0;
    *(uint8_t*)0x7fff00201414 = 0x0;
    *(uint8_t*)0x7fff00201413 = 0x0;
    *(uint8_t*)0x7fff00201412 = 0x0;
    *(uint8_t*)0x7fff00201411 = 0x0;
    *(uint128_t*)0x7fff00201410 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020142f = 0x0;
    *(uint8_t*)0x7fff0020142e = 0x0;
    *(uint8_t*)0x7fff0020142d = 0x0;
    *(uint8_t*)0x7fff0020142c = 0x0;
    *(uint8_t*)0x7fff0020142b = 0x0;
    *(uint8_t*)0x7fff0020142a = 0x0;
    *(uint8_t*)0x7fff00201429 = 0x0;
    *(uint8_t*)0x7fff00201428 = 0x0;
    *(uint8_t*)0x7fff00201427 = 0x0;
    *(uint8_t*)0x7fff00201426 = 0x0;
    *(uint8_t*)0x7fff00201425 = 0x0;
    *(uint8_t*)0x7fff00201424 = 0x0;
    *(uint8_t*)0x7fff00201423 = 0x0;
    *(uint8_t*)0x7fff00201422 = 0x0;
    *(uint8_t*)0x7fff00201421 = 0x0;
    *(uint128_t*)0x7fff00201420 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020143f = 0x0;
    *(uint8_t*)0x7fff0020143e = 0x0;
    *(uint8_t*)0x7fff0020143d = 0x0;
    *(uint8_t*)0x7fff0020143c = 0x0;
    *(uint8_t*)0x7fff0020143b = 0x0;
    *(uint8_t*)0x7fff0020143a = 0x0;
    *(uint8_t*)0x7fff00201439 = 0x0;
    *(uint8_t*)0x7fff00201438 = 0x0;
    *(uint8_t*)0x7fff00201437 = 0x0;
    *(uint8_t*)0x7fff00201436 = 0x0;
    *(uint8_t*)0x7fff00201435 = 0x0;
    *(uint8_t*)0x7fff00201434 = 0x0;
    *(uint8_t*)0x7fff00201433 = 0x0;
    *(uint8_t*)0x7fff00201432 = 0x0;
    *(uint8_t*)0x7fff00201431 = 0x0;
    *(uint128_t*)0x7fff00201430 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020144f = 0x0;
    *(uint8_t*)0x7fff0020144e = 0x0;
    *(uint8_t*)0x7fff0020144d = 0x0;
    *(uint8_t*)0x7fff0020144c = 0x0;
    *(uint8_t*)0x7fff0020144b = 0x0;
    *(uint8_t*)0x7fff0020144a = 0x0;
    *(uint8_t*)0x7fff00201449 = 0x0;
    *(uint8_t*)0x7fff00201448 = 0x0;
    *(uint8_t*)0x7fff00201447 = 0x0;
    *(uint8_t*)0x7fff00201446 = 0x0;
    *(uint8_t*)0x7fff00201445 = 0x0;
    *(uint8_t*)0x7fff00201444 = 0x0;
    *(uint8_t*)0x7fff00201443 = 0x0;
    *(uint8_t*)0x7fff00201442 = 0x0;
    *(uint8_t*)0x7fff00201441 = 0x0;
    *(uint128_t*)0x7fff00201440 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020145f = 0x0;
    *(uint8_t*)0x7fff0020145e = 0x0;
    *(uint8_t*)0x7fff0020145d = 0x0;
    *(uint8_t*)0x7fff0020145c = 0x0;
    *(uint8_t*)0x7fff0020145b = 0x0;
    *(uint8_t*)0x7fff0020145a = 0x0;
    *(uint8_t*)0x7fff00201459 = 0x0;
    *(uint8_t*)0x7fff00201458 = 0x0;
    *(uint8_t*)0x7fff00201457 = 0x0;
    *(uint8_t*)0x7fff00201456 = 0x0;
    *(uint8_t*)0x7fff00201455 = 0x0;
    *(uint8_t*)0x7fff00201454 = 0x0;
    *(uint8_t*)0x7fff00201453 = 0x0;
    *(uint8_t*)0x7fff00201452 = 0x0;
    *(uint8_t*)0x7fff00201451 = 0x0;
    *(uint128_t*)0x7fff00201450 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020146f = 0x0;
    *(uint8_t*)0x7fff0020146e = 0x0;
    *(uint8_t*)0x7fff0020146d = 0x0;
    *(uint8_t*)0x7fff0020146c = 0x0;
    *(uint8_t*)0x7fff0020146b = 0x0;
    *(uint8_t*)0x7fff0020146a = 0x0;
    *(uint8_t*)0x7fff00201469 = 0x0;
    *(uint8_t*)0x7fff00201468 = 0x0;
    *(uint8_t*)0x7fff00201467 = 0x0;
    *(uint8_t*)0x7fff00201466 = 0x0;
    *(uint8_t*)0x7fff00201465 = 0x0;
    *(uint8_t*)0x7fff00201464 = 0x0;
    *(uint8_t*)0x7fff00201463 = 0x0;
    *(uint8_t*)0x7fff00201462 = 0x0;
    *(uint8_t*)0x7fff00201461 = 0x0;
    *(uint128_t*)0x7fff00201460 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t327;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020147f = 0x0;
    *(uint8_t*)0x7fff0020147e = 0x0;
    *(uint8_t*)0x7fff0020147d = 0x0;
    *(uint8_t*)0x7fff0020147c = 0x0;
    *(uint8_t*)0x7fff0020147b = 0x0;
    *(uint8_t*)0x7fff0020147a = 0x0;
    *(uint8_t*)0x7fff00201479 = 0x0;
    *(uint8_t*)0x7fff00201478 = 0x0;
    *(uint8_t*)0x7fff00201477 = 0x0;
    *(uint8_t*)0x7fff00201476 = 0x0;
    *(uint8_t*)0x7fff00201475 = 0x0;
    *(uint8_t*)0x7fff00201474 = 0x0;
    *(uint8_t*)0x7fff00201473 = 0x0;
    *(uint8_t*)0x7fff00201472 = 0x0;
    *(uint8_t*)0x7fff00201471 = 0x0;
    *(uint128_t*)0x7fff00201470 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020148f = 0x0;
    *(uint8_t*)0x7fff0020148e = 0x0;
    *(uint8_t*)0x7fff0020148d = 0x0;
    *(uint8_t*)0x7fff0020148c = 0x0;
    *(uint8_t*)0x7fff0020148b = 0x0;
    *(uint8_t*)0x7fff0020148a = 0x0;
    *(uint8_t*)0x7fff00201489 = 0x0;
    *(uint8_t*)0x7fff00201488 = 0x0;
    *(uint8_t*)0x7fff00201487 = 0x0;
    *(uint8_t*)0x7fff00201486 = 0x0;
    *(uint8_t*)0x7fff00201485 = 0x0;
    *(uint8_t*)0x7fff00201484 = 0x0;
    *(uint8_t*)0x7fff00201483 = 0x0;
    *(uint8_t*)0x7fff00201482 = 0x0;
    *(uint8_t*)0x7fff00201481 = 0x0;
    *(uint128_t*)0x7fff00201480 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020149f = 0x0;
    *(uint8_t*)0x7fff0020149e = 0x0;
    *(uint8_t*)0x7fff0020149d = 0x0;
    *(uint8_t*)0x7fff0020149c = 0x0;
    *(uint8_t*)0x7fff0020149b = 0x0;
    *(uint8_t*)0x7fff0020149a = 0x0;
    *(uint8_t*)0x7fff00201499 = 0x0;
    *(uint8_t*)0x7fff00201498 = 0x0;
    *(uint8_t*)0x7fff00201497 = 0x0;
    *(uint8_t*)0x7fff00201496 = 0x0;
    *(uint8_t*)0x7fff00201495 = 0x0;
    *(uint8_t*)0x7fff00201494 = 0x0;
    *(uint8_t*)0x7fff00201493 = 0x0;
    *(uint8_t*)0x7fff00201492 = 0x0;
    *(uint8_t*)0x7fff00201491 = 0x0;
    *(uint128_t*)0x7fff00201490 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002014af = 0x0;
    *(uint8_t*)0x7fff002014ae = 0x0;
    *(uint8_t*)0x7fff002014ad = 0x0;
    *(uint8_t*)0x7fff002014ac = 0x0;
    *(uint8_t*)0x7fff002014ab = 0x0;
    *(uint8_t*)0x7fff002014aa = 0x0;
    *(uint8_t*)0x7fff002014a9 = 0x0;
    *(uint8_t*)0x7fff002014a8 = 0x0;
    *(uint8_t*)0x7fff002014a7 = 0x0;
    *(uint8_t*)0x7fff002014a6 = 0x0;
    *(uint8_t*)0x7fff002014a5 = 0x0;
    *(uint8_t*)0x7fff002014a4 = 0x0;
    *(uint8_t*)0x7fff002014a3 = 0x0;
    *(uint8_t*)0x7fff002014a2 = 0x0;
    *(uint8_t*)0x7fff002014a1 = 0x0;
    *(uint128_t*)0x7fff002014a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002014bf = 0x0;
    *(uint8_t*)0x7fff002014be = 0x0;
    *(uint8_t*)0x7fff002014bd = 0x0;
    *(uint8_t*)0x7fff002014bc = 0x0;
    *(uint8_t*)0x7fff002014bb = 0x0;
    *(uint8_t*)0x7fff002014ba = 0x0;
    *(uint8_t*)0x7fff002014b9 = 0x0;
    *(uint8_t*)0x7fff002014b8 = 0x0;
    *(uint8_t*)0x7fff002014b7 = 0x0;
    *(uint8_t*)0x7fff002014b6 = 0x0;
    *(uint8_t*)0x7fff002014b5 = 0x0;
    *(uint8_t*)0x7fff002014b4 = 0x0;
    *(uint8_t*)0x7fff002014b3 = 0x0;
    *(uint8_t*)0x7fff002014b2 = 0x0;
    *(uint8_t*)0x7fff002014b1 = 0x0;
    *(uint128_t*)0x7fff002014b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002014cf = 0x0;
    *(uint8_t*)0x7fff002014ce = 0x0;
    *(uint8_t*)0x7fff002014cd = 0x0;
    *(uint8_t*)0x7fff002014cc = 0x0;
    *(uint8_t*)0x7fff002014cb = 0x0;
    *(uint8_t*)0x7fff002014ca = 0x0;
    *(uint8_t*)0x7fff002014c9 = 0x0;
    *(uint8_t*)0x7fff002014c8 = 0x0;
    *(uint8_t*)0x7fff002014c7 = 0x0;
    *(uint8_t*)0x7fff002014c6 = 0x0;
    *(uint8_t*)0x7fff002014c5 = 0x0;
    *(uint8_t*)0x7fff002014c4 = 0x0;
    *(uint8_t*)0x7fff002014c3 = 0x0;
    *(uint8_t*)0x7fff002014c2 = 0x0;
    *(uint8_t*)0x7fff002014c1 = 0x0;
    *(uint128_t*)0x7fff002014c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002014df = 0x0;
    *(uint8_t*)0x7fff002014de = 0x0;
    *(uint8_t*)0x7fff002014dd = 0x0;
    *(uint8_t*)0x7fff002014dc = 0x0;
    *(uint8_t*)0x7fff002014db = 0x0;
    *(uint8_t*)0x7fff002014da = 0x0;
    *(uint8_t*)0x7fff002014d9 = 0x0;
    *(uint8_t*)0x7fff002014d8 = 0x0;
    *(uint8_t*)0x7fff002014d7 = 0x0;
    *(uint8_t*)0x7fff002014d6 = 0x0;
    *(uint8_t*)0x7fff002014d5 = 0x0;
    *(uint8_t*)0x7fff002014d4 = 0x0;
    *(uint8_t*)0x7fff002014d3 = 0x0;
    *(uint8_t*)0x7fff002014d2 = 0x0;
    *(uint8_t*)0x7fff002014d1 = 0x0;
    *(uint128_t*)0x7fff002014d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002014ef = 0x0;
    *(uint8_t*)0x7fff002014ee = 0x0;
    *(uint8_t*)0x7fff002014ed = 0x0;
    *(uint8_t*)0x7fff002014ec = 0x0;
    *(uint8_t*)0x7fff002014eb = 0x0;
    *(uint8_t*)0x7fff002014ea = 0x0;
    *(uint8_t*)0x7fff002014e9 = 0x0;
    *(uint8_t*)0x7fff002014e8 = 0x0;
    *(uint8_t*)0x7fff002014e7 = 0x0;
    *(uint8_t*)0x7fff002014e6 = 0x0;
    *(uint8_t*)0x7fff002014e5 = 0x0;
    *(uint8_t*)0x7fff002014e4 = 0x0;
    *(uint8_t*)0x7fff002014e3 = 0x0;
    *(uint8_t*)0x7fff002014e2 = 0x0;
    *(uint8_t*)0x7fff002014e1 = 0x0;
    *(uint128_t*)0x7fff002014e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t328;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002014ff = 0x0;
    *(uint8_t*)0x7fff002014fe = 0x0;
    *(uint8_t*)0x7fff002014fd = 0x0;
    *(uint8_t*)0x7fff002014fc = 0x0;
    *(uint8_t*)0x7fff002014fb = 0x0;
    *(uint8_t*)0x7fff002014fa = 0x0;
    *(uint8_t*)0x7fff002014f9 = 0x0;
    *(uint8_t*)0x7fff002014f8 = 0x0;
    *(uint8_t*)0x7fff002014f7 = 0x0;
    *(uint8_t*)0x7fff002014f6 = 0x0;
    *(uint8_t*)0x7fff002014f5 = 0x0;
    *(uint8_t*)0x7fff002014f4 = 0x0;
    *(uint8_t*)0x7fff002014f3 = 0x0;
    *(uint8_t*)0x7fff002014f2 = 0x0;
    *(uint8_t*)0x7fff002014f1 = 0x0;
    *(uint128_t*)0x7fff002014f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020150f = 0x0;
    *(uint8_t*)0x7fff0020150e = 0x0;
    *(uint8_t*)0x7fff0020150d = 0x0;
    *(uint8_t*)0x7fff0020150c = 0x0;
    *(uint8_t*)0x7fff0020150b = 0x0;
    *(uint8_t*)0x7fff0020150a = 0x0;
    *(uint8_t*)0x7fff00201509 = 0x0;
    *(uint8_t*)0x7fff00201508 = 0x0;
    *(uint8_t*)0x7fff00201507 = 0x0;
    *(uint8_t*)0x7fff00201506 = 0x0;
    *(uint8_t*)0x7fff00201505 = 0x0;
    *(uint8_t*)0x7fff00201504 = 0x0;
    *(uint8_t*)0x7fff00201503 = 0x0;
    *(uint8_t*)0x7fff00201502 = 0x0;
    *(uint8_t*)0x7fff00201501 = 0x0;
    *(uint128_t*)0x7fff00201500 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020151f = 0x0;
    *(uint8_t*)0x7fff0020151e = 0x0;
    *(uint8_t*)0x7fff0020151d = 0x0;
    *(uint8_t*)0x7fff0020151c = 0x0;
    *(uint8_t*)0x7fff0020151b = 0x0;
    *(uint8_t*)0x7fff0020151a = 0x0;
    *(uint8_t*)0x7fff00201519 = 0x0;
    *(uint8_t*)0x7fff00201518 = 0x0;
    *(uint8_t*)0x7fff00201517 = 0x0;
    *(uint8_t*)0x7fff00201516 = 0x0;
    *(uint8_t*)0x7fff00201515 = 0x0;
    *(uint8_t*)0x7fff00201514 = 0x0;
    *(uint8_t*)0x7fff00201513 = 0x0;
    *(uint8_t*)0x7fff00201512 = 0x0;
    *(uint8_t*)0x7fff00201511 = 0x0;
    *(uint128_t*)0x7fff00201510 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020152f = 0x0;
    *(uint8_t*)0x7fff0020152e = 0x0;
    *(uint8_t*)0x7fff0020152d = 0x0;
    *(uint8_t*)0x7fff0020152c = 0x0;
    *(uint8_t*)0x7fff0020152b = 0x0;
    *(uint8_t*)0x7fff0020152a = 0x0;
    *(uint8_t*)0x7fff00201529 = 0x0;
    *(uint8_t*)0x7fff00201528 = 0x0;
    *(uint8_t*)0x7fff00201527 = 0x0;
    *(uint8_t*)0x7fff00201526 = 0x0;
    *(uint8_t*)0x7fff00201525 = 0x0;
    *(uint8_t*)0x7fff00201524 = 0x0;
    *(uint8_t*)0x7fff00201523 = 0x0;
    *(uint8_t*)0x7fff00201522 = 0x0;
    *(uint8_t*)0x7fff00201521 = 0x0;
    *(uint128_t*)0x7fff00201520 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020153f = 0x0;
    *(uint8_t*)0x7fff0020153e = 0x0;
    *(uint8_t*)0x7fff0020153d = 0x0;
    *(uint8_t*)0x7fff0020153c = 0x0;
    *(uint8_t*)0x7fff0020153b = 0x0;
    *(uint8_t*)0x7fff0020153a = 0x0;
    *(uint8_t*)0x7fff00201539 = 0x0;
    *(uint8_t*)0x7fff00201538 = 0x0;
    *(uint8_t*)0x7fff00201537 = 0x0;
    *(uint8_t*)0x7fff00201536 = 0x0;
    *(uint8_t*)0x7fff00201535 = 0x0;
    *(uint8_t*)0x7fff00201534 = 0x0;
    *(uint8_t*)0x7fff00201533 = 0x0;
    *(uint8_t*)0x7fff00201532 = 0x0;
    *(uint8_t*)0x7fff00201531 = 0x0;
    *(uint128_t*)0x7fff00201530 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020154f = 0x0;
    *(uint8_t*)0x7fff0020154e = 0x0;
    *(uint8_t*)0x7fff0020154d = 0x0;
    *(uint8_t*)0x7fff0020154c = 0x0;
    *(uint8_t*)0x7fff0020154b = 0x0;
    *(uint8_t*)0x7fff0020154a = 0x0;
    *(uint8_t*)0x7fff00201549 = 0x0;
    *(uint8_t*)0x7fff00201548 = 0x0;
    *(uint8_t*)0x7fff00201547 = 0x0;
    *(uint8_t*)0x7fff00201546 = 0x0;
    *(uint8_t*)0x7fff00201545 = 0x0;
    *(uint8_t*)0x7fff00201544 = 0x0;
    *(uint8_t*)0x7fff00201543 = 0x0;
    *(uint8_t*)0x7fff00201542 = 0x0;
    *(uint8_t*)0x7fff00201541 = 0x0;
    *(uint128_t*)0x7fff00201540 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020155f = 0x0;
    *(uint8_t*)0x7fff0020155e = 0x0;
    *(uint8_t*)0x7fff0020155d = 0x0;
    *(uint8_t*)0x7fff0020155c = 0x0;
    *(uint8_t*)0x7fff0020155b = 0x0;
    *(uint8_t*)0x7fff0020155a = 0x0;
    *(uint8_t*)0x7fff00201559 = 0x0;
    *(uint8_t*)0x7fff00201558 = 0x0;
    *(uint8_t*)0x7fff00201557 = 0x0;
    *(uint8_t*)0x7fff00201556 = 0x0;
    *(uint8_t*)0x7fff00201555 = 0x0;
    *(uint8_t*)0x7fff00201554 = 0x0;
    *(uint8_t*)0x7fff00201553 = 0x0;
    *(uint8_t*)0x7fff00201552 = 0x0;
    *(uint8_t*)0x7fff00201551 = 0x0;
    *(uint128_t*)0x7fff00201550 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020156f = 0x0;
    *(uint8_t*)0x7fff0020156e = 0x0;
    *(uint8_t*)0x7fff0020156d = 0x0;
    *(uint8_t*)0x7fff0020156c = 0x0;
    *(uint8_t*)0x7fff0020156b = 0x0;
    *(uint8_t*)0x7fff0020156a = 0x0;
    *(uint8_t*)0x7fff00201569 = 0x0;
    *(uint8_t*)0x7fff00201568 = 0x0;
    *(uint8_t*)0x7fff00201567 = 0x0;
    *(uint8_t*)0x7fff00201566 = 0x0;
    *(uint8_t*)0x7fff00201565 = 0x0;
    *(uint8_t*)0x7fff00201564 = 0x0;
    *(uint8_t*)0x7fff00201563 = 0x0;
    *(uint8_t*)0x7fff00201562 = 0x0;
    *(uint8_t*)0x7fff00201561 = 0x0;
    *(uint128_t*)0x7fff00201560 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t329;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020157f = 0x0;
    *(uint8_t*)0x7fff0020157e = 0x0;
    *(uint8_t*)0x7fff0020157d = 0x0;
    *(uint8_t*)0x7fff0020157c = 0x0;
    *(uint8_t*)0x7fff0020157b = 0x0;
    *(uint8_t*)0x7fff0020157a = 0x0;
    *(uint8_t*)0x7fff00201579 = 0x0;
    *(uint8_t*)0x7fff00201578 = 0x0;
    *(uint8_t*)0x7fff00201577 = 0x0;
    *(uint8_t*)0x7fff00201576 = 0x0;
    *(uint8_t*)0x7fff00201575 = 0x0;
    *(uint8_t*)0x7fff00201574 = 0x0;
    *(uint8_t*)0x7fff00201573 = 0x0;
    *(uint8_t*)0x7fff00201572 = 0x0;
    *(uint8_t*)0x7fff00201571 = 0x0;
    *(uint128_t*)0x7fff00201570 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020158f = 0x0;
    *(uint8_t*)0x7fff0020158e = 0x0;
    *(uint8_t*)0x7fff0020158d = 0x0;
    *(uint8_t*)0x7fff0020158c = 0x0;
    *(uint8_t*)0x7fff0020158b = 0x0;
    *(uint8_t*)0x7fff0020158a = 0x0;
    *(uint8_t*)0x7fff00201589 = 0x0;
    *(uint8_t*)0x7fff00201588 = 0x0;
    *(uint8_t*)0x7fff00201587 = 0x0;
    *(uint8_t*)0x7fff00201586 = 0x0;
    *(uint8_t*)0x7fff00201585 = 0x0;
    *(uint8_t*)0x7fff00201584 = 0x0;
    *(uint8_t*)0x7fff00201583 = 0x0;
    *(uint8_t*)0x7fff00201582 = 0x0;
    *(uint8_t*)0x7fff00201581 = 0x0;
    *(uint128_t*)0x7fff00201580 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020159f = 0x0;
    *(uint8_t*)0x7fff0020159e = 0x0;
    *(uint8_t*)0x7fff0020159d = 0x0;
    *(uint8_t*)0x7fff0020159c = 0x0;
    *(uint8_t*)0x7fff0020159b = 0x0;
    *(uint8_t*)0x7fff0020159a = 0x0;
    *(uint8_t*)0x7fff00201599 = 0x0;
    *(uint8_t*)0x7fff00201598 = 0x0;
    *(uint8_t*)0x7fff00201597 = 0x0;
    *(uint8_t*)0x7fff00201596 = 0x0;
    *(uint8_t*)0x7fff00201595 = 0x0;
    *(uint8_t*)0x7fff00201594 = 0x0;
    *(uint8_t*)0x7fff00201593 = 0x0;
    *(uint8_t*)0x7fff00201592 = 0x0;
    *(uint8_t*)0x7fff00201591 = 0x0;
    *(uint128_t*)0x7fff00201590 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002015af = 0x0;
    *(uint8_t*)0x7fff002015ae = 0x0;
    *(uint8_t*)0x7fff002015ad = 0x0;
    *(uint8_t*)0x7fff002015ac = 0x0;
    *(uint8_t*)0x7fff002015ab = 0x0;
    *(uint8_t*)0x7fff002015aa = 0x0;
    *(uint8_t*)0x7fff002015a9 = 0x0;
    *(uint8_t*)0x7fff002015a8 = 0x0;
    *(uint8_t*)0x7fff002015a7 = 0x0;
    *(uint8_t*)0x7fff002015a6 = 0x0;
    *(uint8_t*)0x7fff002015a5 = 0x0;
    *(uint8_t*)0x7fff002015a4 = 0x0;
    *(uint8_t*)0x7fff002015a3 = 0x0;
    *(uint8_t*)0x7fff002015a2 = 0x0;
    *(uint8_t*)0x7fff002015a1 = 0x0;
    *(uint128_t*)0x7fff002015a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002015bf = 0x0;
    *(uint8_t*)0x7fff002015be = 0x0;
    *(uint8_t*)0x7fff002015bd = 0x0;
    *(uint8_t*)0x7fff002015bc = 0x0;
    *(uint8_t*)0x7fff002015bb = 0x0;
    *(uint8_t*)0x7fff002015ba = 0x0;
    *(uint8_t*)0x7fff002015b9 = 0x0;
    *(uint8_t*)0x7fff002015b8 = 0x0;
    *(uint8_t*)0x7fff002015b7 = 0x0;
    *(uint8_t*)0x7fff002015b6 = 0x0;
    *(uint8_t*)0x7fff002015b5 = 0x0;
    *(uint8_t*)0x7fff002015b4 = 0x0;
    *(uint8_t*)0x7fff002015b3 = 0x0;
    *(uint8_t*)0x7fff002015b2 = 0x0;
    *(uint8_t*)0x7fff002015b1 = 0x0;
    *(uint128_t*)0x7fff002015b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002015cf = 0x0;
    *(uint8_t*)0x7fff002015ce = 0x0;
    *(uint8_t*)0x7fff002015cd = 0x0;
    *(uint8_t*)0x7fff002015cc = 0x0;
    *(uint8_t*)0x7fff002015cb = 0x0;
    *(uint8_t*)0x7fff002015ca = 0x0;
    *(uint8_t*)0x7fff002015c9 = 0x0;
    *(uint8_t*)0x7fff002015c8 = 0x0;
    *(uint8_t*)0x7fff002015c7 = 0x0;
    *(uint8_t*)0x7fff002015c6 = 0x0;
    *(uint8_t*)0x7fff002015c5 = 0x0;
    *(uint8_t*)0x7fff002015c4 = 0x0;
    *(uint8_t*)0x7fff002015c3 = 0x0;
    *(uint8_t*)0x7fff002015c2 = 0x0;
    *(uint8_t*)0x7fff002015c1 = 0x0;
    *(uint128_t*)0x7fff002015c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002015df = 0x0;
    *(uint8_t*)0x7fff002015de = 0x0;
    *(uint8_t*)0x7fff002015dd = 0x0;
    *(uint8_t*)0x7fff002015dc = 0x0;
    *(uint8_t*)0x7fff002015db = 0x0;
    *(uint8_t*)0x7fff002015da = 0x0;
    *(uint8_t*)0x7fff002015d9 = 0x0;
    *(uint8_t*)0x7fff002015d8 = 0x0;
    *(uint8_t*)0x7fff002015d7 = 0x0;
    *(uint8_t*)0x7fff002015d6 = 0x0;
    *(uint8_t*)0x7fff002015d5 = 0x0;
    *(uint8_t*)0x7fff002015d4 = 0x0;
    *(uint8_t*)0x7fff002015d3 = 0x0;
    *(uint8_t*)0x7fff002015d2 = 0x0;
    *(uint8_t*)0x7fff002015d1 = 0x0;
    *(uint128_t*)0x7fff002015d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002015ef = 0x0;
    *(uint8_t*)0x7fff002015ee = 0x0;
    *(uint8_t*)0x7fff002015ed = 0x0;
    *(uint8_t*)0x7fff002015ec = 0x0;
    *(uint8_t*)0x7fff002015eb = 0x0;
    *(uint8_t*)0x7fff002015ea = 0x0;
    *(uint8_t*)0x7fff002015e9 = 0x0;
    *(uint8_t*)0x7fff002015e8 = 0x0;
    *(uint8_t*)0x7fff002015e7 = 0x0;
    *(uint8_t*)0x7fff002015e6 = 0x0;
    *(uint8_t*)0x7fff002015e5 = 0x0;
    *(uint8_t*)0x7fff002015e4 = 0x0;
    *(uint8_t*)0x7fff002015e3 = 0x0;
    *(uint8_t*)0x7fff002015e2 = 0x0;
    *(uint8_t*)0x7fff002015e1 = 0x0;
    *(uint128_t*)0x7fff002015e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t330;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002015ff = 0x0;
    *(uint8_t*)0x7fff002015fe = 0x0;
    *(uint8_t*)0x7fff002015fd = 0x0;
    *(uint8_t*)0x7fff002015fc = 0x0;
    *(uint8_t*)0x7fff002015fb = 0x0;
    *(uint8_t*)0x7fff002015fa = 0x0;
    *(uint8_t*)0x7fff002015f9 = 0x0;
    *(uint8_t*)0x7fff002015f8 = 0x0;
    *(uint8_t*)0x7fff002015f7 = 0x0;
    *(uint8_t*)0x7fff002015f6 = 0x0;
    *(uint8_t*)0x7fff002015f5 = 0x0;
    *(uint8_t*)0x7fff002015f4 = 0x0;
    *(uint8_t*)0x7fff002015f3 = 0x0;
    *(uint8_t*)0x7fff002015f2 = 0x0;
    *(uint8_t*)0x7fff002015f1 = 0x0;
    *(uint128_t*)0x7fff002015f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020160f = 0x0;
    *(uint8_t*)0x7fff0020160e = 0x0;
    *(uint8_t*)0x7fff0020160d = 0x0;
    *(uint8_t*)0x7fff0020160c = 0x0;
    *(uint8_t*)0x7fff0020160b = 0x0;
    *(uint8_t*)0x7fff0020160a = 0x0;
    *(uint8_t*)0x7fff00201609 = 0x0;
    *(uint8_t*)0x7fff00201608 = 0x0;
    *(uint8_t*)0x7fff00201607 = 0x0;
    *(uint8_t*)0x7fff00201606 = 0x0;
    *(uint8_t*)0x7fff00201605 = 0x0;
    *(uint8_t*)0x7fff00201604 = 0x0;
    *(uint8_t*)0x7fff00201603 = 0x0;
    *(uint8_t*)0x7fff00201602 = 0x0;
    *(uint8_t*)0x7fff00201601 = 0x0;
    *(uint128_t*)0x7fff00201600 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020161f = 0x0;
    *(uint8_t*)0x7fff0020161e = 0x0;
    *(uint8_t*)0x7fff0020161d = 0x0;
    *(uint8_t*)0x7fff0020161c = 0x0;
    *(uint8_t*)0x7fff0020161b = 0x0;
    *(uint8_t*)0x7fff0020161a = 0x0;
    *(uint8_t*)0x7fff00201619 = 0x0;
    *(uint8_t*)0x7fff00201618 = 0x0;
    *(uint8_t*)0x7fff00201617 = 0x0;
    *(uint8_t*)0x7fff00201616 = 0x0;
    *(uint8_t*)0x7fff00201615 = 0x0;
    *(uint8_t*)0x7fff00201614 = 0x0;
    *(uint8_t*)0x7fff00201613 = 0x0;
    *(uint8_t*)0x7fff00201612 = 0x0;
    *(uint8_t*)0x7fff00201611 = 0x0;
    *(uint128_t*)0x7fff00201610 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020162f = 0x0;
    *(uint8_t*)0x7fff0020162e = 0x0;
    *(uint8_t*)0x7fff0020162d = 0x0;
    *(uint8_t*)0x7fff0020162c = 0x0;
    *(uint8_t*)0x7fff0020162b = 0x0;
    *(uint8_t*)0x7fff0020162a = 0x0;
    *(uint8_t*)0x7fff00201629 = 0x0;
    *(uint8_t*)0x7fff00201628 = 0x0;
    *(uint8_t*)0x7fff00201627 = 0x0;
    *(uint8_t*)0x7fff00201626 = 0x0;
    *(uint8_t*)0x7fff00201625 = 0x0;
    *(uint8_t*)0x7fff00201624 = 0x0;
    *(uint8_t*)0x7fff00201623 = 0x0;
    *(uint8_t*)0x7fff00201622 = 0x0;
    *(uint8_t*)0x7fff00201621 = 0x0;
    *(uint128_t*)0x7fff00201620 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020163f = 0x0;
    *(uint8_t*)0x7fff0020163e = 0x0;
    *(uint8_t*)0x7fff0020163d = 0x0;
    *(uint8_t*)0x7fff0020163c = 0x0;
    *(uint8_t*)0x7fff0020163b = 0x0;
    *(uint8_t*)0x7fff0020163a = 0x0;
    *(uint8_t*)0x7fff00201639 = 0x0;
    *(uint8_t*)0x7fff00201638 = 0x0;
    *(uint8_t*)0x7fff00201637 = 0x0;
    *(uint8_t*)0x7fff00201636 = 0x0;
    *(uint8_t*)0x7fff00201635 = 0x0;
    *(uint8_t*)0x7fff00201634 = 0x0;
    *(uint8_t*)0x7fff00201633 = 0x0;
    *(uint8_t*)0x7fff00201632 = 0x0;
    *(uint8_t*)0x7fff00201631 = 0x0;
    *(uint128_t*)0x7fff00201630 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020164f = 0x0;
    *(uint8_t*)0x7fff0020164e = 0x0;
    *(uint8_t*)0x7fff0020164d = 0x0;
    *(uint8_t*)0x7fff0020164c = 0x0;
    *(uint8_t*)0x7fff0020164b = 0x0;
    *(uint8_t*)0x7fff0020164a = 0x0;
    *(uint8_t*)0x7fff00201649 = 0x0;
    *(uint8_t*)0x7fff00201648 = 0x0;
    *(uint8_t*)0x7fff00201647 = 0x0;
    *(uint8_t*)0x7fff00201646 = 0x0;
    *(uint8_t*)0x7fff00201645 = 0x0;
    *(uint8_t*)0x7fff00201644 = 0x0;
    *(uint8_t*)0x7fff00201643 = 0x0;
    *(uint8_t*)0x7fff00201642 = 0x0;
    *(uint8_t*)0x7fff00201641 = 0x0;
    *(uint128_t*)0x7fff00201640 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020165f = 0x0;
    *(uint8_t*)0x7fff0020165e = 0x0;
    *(uint8_t*)0x7fff0020165d = 0x0;
    *(uint8_t*)0x7fff0020165c = 0x0;
    *(uint8_t*)0x7fff0020165b = 0x0;
    *(uint8_t*)0x7fff0020165a = 0x0;
    *(uint8_t*)0x7fff00201659 = 0x0;
    *(uint8_t*)0x7fff00201658 = 0x0;
    *(uint8_t*)0x7fff00201657 = 0x0;
    *(uint8_t*)0x7fff00201656 = 0x0;
    *(uint8_t*)0x7fff00201655 = 0x0;
    *(uint8_t*)0x7fff00201654 = 0x0;
    *(uint8_t*)0x7fff00201653 = 0x0;
    *(uint8_t*)0x7fff00201652 = 0x0;
    *(uint8_t*)0x7fff00201651 = 0x0;
    *(uint128_t*)0x7fff00201650 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020166f = 0x0;
    *(uint8_t*)0x7fff0020166e = 0x0;
    *(uint8_t*)0x7fff0020166d = 0x0;
    *(uint8_t*)0x7fff0020166c = 0x0;
    *(uint8_t*)0x7fff0020166b = 0x0;
    *(uint8_t*)0x7fff0020166a = 0x0;
    *(uint8_t*)0x7fff00201669 = 0x0;
    *(uint8_t*)0x7fff00201668 = 0x0;
    *(uint8_t*)0x7fff00201667 = 0x0;
    *(uint8_t*)0x7fff00201666 = 0x0;
    *(uint8_t*)0x7fff00201665 = 0x0;
    *(uint8_t*)0x7fff00201664 = 0x0;
    *(uint8_t*)0x7fff00201663 = 0x0;
    *(uint8_t*)0x7fff00201662 = 0x0;
    *(uint8_t*)0x7fff00201661 = 0x0;
    *(uint128_t*)0x7fff00201660 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t331;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020167f = 0x0;
    *(uint8_t*)0x7fff0020167e = 0x0;
    *(uint8_t*)0x7fff0020167d = 0x0;
    *(uint8_t*)0x7fff0020167c = 0x0;
    *(uint8_t*)0x7fff0020167b = 0x0;
    *(uint8_t*)0x7fff0020167a = 0x0;
    *(uint8_t*)0x7fff00201679 = 0x0;
    *(uint8_t*)0x7fff00201678 = 0x0;
    *(uint8_t*)0x7fff00201677 = 0x0;
    *(uint8_t*)0x7fff00201676 = 0x0;
    *(uint8_t*)0x7fff00201675 = 0x0;
    *(uint8_t*)0x7fff00201674 = 0x0;
    *(uint8_t*)0x7fff00201673 = 0x0;
    *(uint8_t*)0x7fff00201672 = 0x0;
    *(uint8_t*)0x7fff00201671 = 0x0;
    *(uint128_t*)0x7fff00201670 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020168f = 0x0;
    *(uint8_t*)0x7fff0020168e = 0x0;
    *(uint8_t*)0x7fff0020168d = 0x0;
    *(uint8_t*)0x7fff0020168c = 0x0;
    *(uint8_t*)0x7fff0020168b = 0x0;
    *(uint8_t*)0x7fff0020168a = 0x0;
    *(uint8_t*)0x7fff00201689 = 0x0;
    *(uint8_t*)0x7fff00201688 = 0x0;
    *(uint8_t*)0x7fff00201687 = 0x0;
    *(uint8_t*)0x7fff00201686 = 0x0;
    *(uint8_t*)0x7fff00201685 = 0x0;
    *(uint8_t*)0x7fff00201684 = 0x0;
    *(uint8_t*)0x7fff00201683 = 0x0;
    *(uint8_t*)0x7fff00201682 = 0x0;
    *(uint8_t*)0x7fff00201681 = 0x0;
    *(uint128_t*)0x7fff00201680 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020169f = 0x0;
    *(uint8_t*)0x7fff0020169e = 0x0;
    *(uint8_t*)0x7fff0020169d = 0x0;
    *(uint8_t*)0x7fff0020169c = 0x0;
    *(uint8_t*)0x7fff0020169b = 0x0;
    *(uint8_t*)0x7fff0020169a = 0x0;
    *(uint8_t*)0x7fff00201699 = 0x0;
    *(uint8_t*)0x7fff00201698 = 0x0;
    *(uint8_t*)0x7fff00201697 = 0x0;
    *(uint8_t*)0x7fff00201696 = 0x0;
    *(uint8_t*)0x7fff00201695 = 0x0;
    *(uint8_t*)0x7fff00201694 = 0x0;
    *(uint8_t*)0x7fff00201693 = 0x0;
    *(uint8_t*)0x7fff00201692 = 0x0;
    *(uint8_t*)0x7fff00201691 = 0x0;
    *(uint128_t*)0x7fff00201690 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002016af = 0x0;
    *(uint8_t*)0x7fff002016ae = 0x0;
    *(uint8_t*)0x7fff002016ad = 0x0;
    *(uint8_t*)0x7fff002016ac = 0x0;
    *(uint8_t*)0x7fff002016ab = 0x0;
    *(uint8_t*)0x7fff002016aa = 0x0;
    *(uint8_t*)0x7fff002016a9 = 0x0;
    *(uint8_t*)0x7fff002016a8 = 0x0;
    *(uint8_t*)0x7fff002016a7 = 0x0;
    *(uint8_t*)0x7fff002016a6 = 0x0;
    *(uint8_t*)0x7fff002016a5 = 0x0;
    *(uint8_t*)0x7fff002016a4 = 0x0;
    *(uint8_t*)0x7fff002016a3 = 0x0;
    *(uint8_t*)0x7fff002016a2 = 0x0;
    *(uint8_t*)0x7fff002016a1 = 0x0;
    *(uint128_t*)0x7fff002016a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002016bf = 0x0;
    *(uint8_t*)0x7fff002016be = 0x0;
    *(uint8_t*)0x7fff002016bd = 0x0;
    *(uint8_t*)0x7fff002016bc = 0x0;
    *(uint8_t*)0x7fff002016bb = 0x0;
    *(uint8_t*)0x7fff002016ba = 0x0;
    *(uint8_t*)0x7fff002016b9 = 0x0;
    *(uint8_t*)0x7fff002016b8 = 0x0;
    *(uint8_t*)0x7fff002016b7 = 0x0;
    *(uint8_t*)0x7fff002016b6 = 0x0;
    *(uint8_t*)0x7fff002016b5 = 0x0;
    *(uint8_t*)0x7fff002016b4 = 0x0;
    *(uint8_t*)0x7fff002016b3 = 0x0;
    *(uint8_t*)0x7fff002016b2 = 0x0;
    *(uint8_t*)0x7fff002016b1 = 0x0;
    *(uint128_t*)0x7fff002016b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002016cf = 0x0;
    *(uint8_t*)0x7fff002016ce = 0x0;
    *(uint8_t*)0x7fff002016cd = 0x0;
    *(uint8_t*)0x7fff002016cc = 0x0;
    *(uint8_t*)0x7fff002016cb = 0x0;
    *(uint8_t*)0x7fff002016ca = 0x0;
    *(uint8_t*)0x7fff002016c9 = 0x0;
    *(uint8_t*)0x7fff002016c8 = 0x0;
    *(uint8_t*)0x7fff002016c7 = 0x0;
    *(uint8_t*)0x7fff002016c6 = 0x0;
    *(uint8_t*)0x7fff002016c5 = 0x0;
    *(uint8_t*)0x7fff002016c4 = 0x0;
    *(uint8_t*)0x7fff002016c3 = 0x0;
    *(uint8_t*)0x7fff002016c2 = 0x0;
    *(uint8_t*)0x7fff002016c1 = 0x0;
    *(uint128_t*)0x7fff002016c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002016df = 0x0;
    *(uint8_t*)0x7fff002016de = 0x0;
    *(uint8_t*)0x7fff002016dd = 0x0;
    *(uint8_t*)0x7fff002016dc = 0x0;
    *(uint8_t*)0x7fff002016db = 0x0;
    *(uint8_t*)0x7fff002016da = 0x0;
    *(uint8_t*)0x7fff002016d9 = 0x0;
    *(uint8_t*)0x7fff002016d8 = 0x0;
    *(uint8_t*)0x7fff002016d7 = 0x0;
    *(uint8_t*)0x7fff002016d6 = 0x0;
    *(uint8_t*)0x7fff002016d5 = 0x0;
    *(uint8_t*)0x7fff002016d4 = 0x0;
    *(uint8_t*)0x7fff002016d3 = 0x0;
    *(uint8_t*)0x7fff002016d2 = 0x0;
    *(uint8_t*)0x7fff002016d1 = 0x0;
    *(uint128_t*)0x7fff002016d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002016ef = 0x0;
    *(uint8_t*)0x7fff002016ee = 0x0;
    *(uint8_t*)0x7fff002016ed = 0x0;
    *(uint8_t*)0x7fff002016ec = 0x0;
    *(uint8_t*)0x7fff002016eb = 0x0;
    *(uint8_t*)0x7fff002016ea = 0x0;
    *(uint8_t*)0x7fff002016e9 = 0x0;
    *(uint8_t*)0x7fff002016e8 = 0x0;
    *(uint8_t*)0x7fff002016e7 = 0x0;
    *(uint8_t*)0x7fff002016e6 = 0x0;
    *(uint8_t*)0x7fff002016e5 = 0x0;
    *(uint8_t*)0x7fff002016e4 = 0x0;
    *(uint8_t*)0x7fff002016e3 = 0x0;
    *(uint8_t*)0x7fff002016e2 = 0x0;
    *(uint8_t*)0x7fff002016e1 = 0x0;
    *(uint128_t*)0x7fff002016e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t332;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002016ff = 0x0;
    *(uint8_t*)0x7fff002016fe = 0x0;
    *(uint8_t*)0x7fff002016fd = 0x0;
    *(uint8_t*)0x7fff002016fc = 0x0;
    *(uint8_t*)0x7fff002016fb = 0x0;
    *(uint8_t*)0x7fff002016fa = 0x0;
    *(uint8_t*)0x7fff002016f9 = 0x0;
    *(uint8_t*)0x7fff002016f8 = 0x0;
    *(uint8_t*)0x7fff002016f7 = 0x0;
    *(uint8_t*)0x7fff002016f6 = 0x0;
    *(uint8_t*)0x7fff002016f5 = 0x0;
    *(uint8_t*)0x7fff002016f4 = 0x0;
    *(uint8_t*)0x7fff002016f3 = 0x0;
    *(uint8_t*)0x7fff002016f2 = 0x0;
    *(uint8_t*)0x7fff002016f1 = 0x0;
    *(uint128_t*)0x7fff002016f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020170f = 0x0;
    *(uint8_t*)0x7fff0020170e = 0x0;
    *(uint8_t*)0x7fff0020170d = 0x0;
    *(uint8_t*)0x7fff0020170c = 0x0;
    *(uint8_t*)0x7fff0020170b = 0x0;
    *(uint8_t*)0x7fff0020170a = 0x0;
    *(uint8_t*)0x7fff00201709 = 0x0;
    *(uint8_t*)0x7fff00201708 = 0x0;
    *(uint8_t*)0x7fff00201707 = 0x0;
    *(uint8_t*)0x7fff00201706 = 0x0;
    *(uint8_t*)0x7fff00201705 = 0x0;
    *(uint8_t*)0x7fff00201704 = 0x0;
    *(uint8_t*)0x7fff00201703 = 0x0;
    *(uint8_t*)0x7fff00201702 = 0x0;
    *(uint8_t*)0x7fff00201701 = 0x0;
    *(uint128_t*)0x7fff00201700 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020171f = 0x0;
    *(uint8_t*)0x7fff0020171e = 0x0;
    *(uint8_t*)0x7fff0020171d = 0x0;
    *(uint8_t*)0x7fff0020171c = 0x0;
    *(uint8_t*)0x7fff0020171b = 0x0;
    *(uint8_t*)0x7fff0020171a = 0x0;
    *(uint8_t*)0x7fff00201719 = 0x0;
    *(uint8_t*)0x7fff00201718 = 0x0;
    *(uint8_t*)0x7fff00201717 = 0x0;
    *(uint8_t*)0x7fff00201716 = 0x0;
    *(uint8_t*)0x7fff00201715 = 0x0;
    *(uint8_t*)0x7fff00201714 = 0x0;
    *(uint8_t*)0x7fff00201713 = 0x0;
    *(uint8_t*)0x7fff00201712 = 0x0;
    *(uint8_t*)0x7fff00201711 = 0x0;
    *(uint128_t*)0x7fff00201710 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020172f = 0x0;
    *(uint8_t*)0x7fff0020172e = 0x0;
    *(uint8_t*)0x7fff0020172d = 0x0;
    *(uint8_t*)0x7fff0020172c = 0x0;
    *(uint8_t*)0x7fff0020172b = 0x0;
    *(uint8_t*)0x7fff0020172a = 0x0;
    *(uint8_t*)0x7fff00201729 = 0x0;
    *(uint8_t*)0x7fff00201728 = 0x0;
    *(uint8_t*)0x7fff00201727 = 0x0;
    *(uint8_t*)0x7fff00201726 = 0x0;
    *(uint8_t*)0x7fff00201725 = 0x0;
    *(uint8_t*)0x7fff00201724 = 0x0;
    *(uint8_t*)0x7fff00201723 = 0x0;
    *(uint8_t*)0x7fff00201722 = 0x0;
    *(uint8_t*)0x7fff00201721 = 0x0;
    *(uint128_t*)0x7fff00201720 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020173f = 0x0;
    *(uint8_t*)0x7fff0020173e = 0x0;
    *(uint8_t*)0x7fff0020173d = 0x0;
    *(uint8_t*)0x7fff0020173c = 0x0;
    *(uint8_t*)0x7fff0020173b = 0x0;
    *(uint8_t*)0x7fff0020173a = 0x0;
    *(uint8_t*)0x7fff00201739 = 0x0;
    *(uint8_t*)0x7fff00201738 = 0x0;
    *(uint8_t*)0x7fff00201737 = 0x0;
    *(uint8_t*)0x7fff00201736 = 0x0;
    *(uint8_t*)0x7fff00201735 = 0x0;
    *(uint8_t*)0x7fff00201734 = 0x0;
    *(uint8_t*)0x7fff00201733 = 0x0;
    *(uint8_t*)0x7fff00201732 = 0x0;
    *(uint8_t*)0x7fff00201731 = 0x0;
    *(uint128_t*)0x7fff00201730 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020174f = 0x0;
    *(uint8_t*)0x7fff0020174e = 0x0;
    *(uint8_t*)0x7fff0020174d = 0x0;
    *(uint8_t*)0x7fff0020174c = 0x0;
    *(uint8_t*)0x7fff0020174b = 0x0;
    *(uint8_t*)0x7fff0020174a = 0x0;
    *(uint8_t*)0x7fff00201749 = 0x0;
    *(uint8_t*)0x7fff00201748 = 0x0;
    *(uint8_t*)0x7fff00201747 = 0x0;
    *(uint8_t*)0x7fff00201746 = 0x0;
    *(uint8_t*)0x7fff00201745 = 0x0;
    *(uint8_t*)0x7fff00201744 = 0x0;
    *(uint8_t*)0x7fff00201743 = 0x0;
    *(uint8_t*)0x7fff00201742 = 0x0;
    *(uint8_t*)0x7fff00201741 = 0x0;
    *(uint128_t*)0x7fff00201740 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020175f = 0x0;
    *(uint8_t*)0x7fff0020175e = 0x0;
    *(uint8_t*)0x7fff0020175d = 0x0;
    *(uint8_t*)0x7fff0020175c = 0x0;
    *(uint8_t*)0x7fff0020175b = 0x0;
    *(uint8_t*)0x7fff0020175a = 0x0;
    *(uint8_t*)0x7fff00201759 = 0x0;
    *(uint8_t*)0x7fff00201758 = 0x0;
    *(uint8_t*)0x7fff00201757 = 0x0;
    *(uint8_t*)0x7fff00201756 = 0x0;
    *(uint8_t*)0x7fff00201755 = 0x0;
    *(uint8_t*)0x7fff00201754 = 0x0;
    *(uint8_t*)0x7fff00201753 = 0x0;
    *(uint8_t*)0x7fff00201752 = 0x0;
    *(uint8_t*)0x7fff00201751 = 0x0;
    *(uint128_t*)0x7fff00201750 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020176f = 0x0;
    *(uint8_t*)0x7fff0020176e = 0x0;
    *(uint8_t*)0x7fff0020176d = 0x0;
    *(uint8_t*)0x7fff0020176c = 0x0;
    *(uint8_t*)0x7fff0020176b = 0x0;
    *(uint8_t*)0x7fff0020176a = 0x0;
    *(uint8_t*)0x7fff00201769 = 0x0;
    *(uint8_t*)0x7fff00201768 = 0x0;
    *(uint8_t*)0x7fff00201767 = 0x0;
    *(uint8_t*)0x7fff00201766 = 0x0;
    *(uint8_t*)0x7fff00201765 = 0x0;
    *(uint8_t*)0x7fff00201764 = 0x0;
    *(uint8_t*)0x7fff00201763 = 0x0;
    *(uint8_t*)0x7fff00201762 = 0x0;
    *(uint8_t*)0x7fff00201761 = 0x0;
    *(uint128_t*)0x7fff00201760 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t333;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020177f = 0x0;
    *(uint8_t*)0x7fff0020177e = 0x0;
    *(uint8_t*)0x7fff0020177d = 0x0;
    *(uint8_t*)0x7fff0020177c = 0x0;
    *(uint8_t*)0x7fff0020177b = 0x0;
    *(uint8_t*)0x7fff0020177a = 0x0;
    *(uint8_t*)0x7fff00201779 = 0x0;
    *(uint8_t*)0x7fff00201778 = 0x0;
    *(uint8_t*)0x7fff00201777 = 0x0;
    *(uint8_t*)0x7fff00201776 = 0x0;
    *(uint8_t*)0x7fff00201775 = 0x0;
    *(uint8_t*)0x7fff00201774 = 0x0;
    *(uint8_t*)0x7fff00201773 = 0x0;
    *(uint8_t*)0x7fff00201772 = 0x0;
    *(uint8_t*)0x7fff00201771 = 0x0;
    *(uint128_t*)0x7fff00201770 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020178f = 0x0;
    *(uint8_t*)0x7fff0020178e = 0x0;
    *(uint8_t*)0x7fff0020178d = 0x0;
    *(uint8_t*)0x7fff0020178c = 0x0;
    *(uint8_t*)0x7fff0020178b = 0x0;
    *(uint8_t*)0x7fff0020178a = 0x0;
    *(uint8_t*)0x7fff00201789 = 0x0;
    *(uint8_t*)0x7fff00201788 = 0x0;
    *(uint8_t*)0x7fff00201787 = 0x0;
    *(uint8_t*)0x7fff00201786 = 0x0;
    *(uint8_t*)0x7fff00201785 = 0x0;
    *(uint8_t*)0x7fff00201784 = 0x0;
    *(uint8_t*)0x7fff00201783 = 0x0;
    *(uint8_t*)0x7fff00201782 = 0x0;
    *(uint8_t*)0x7fff00201781 = 0x0;
    *(uint128_t*)0x7fff00201780 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020179f = 0x0;
    *(uint8_t*)0x7fff0020179e = 0x0;
    *(uint8_t*)0x7fff0020179d = 0x0;
    *(uint8_t*)0x7fff0020179c = 0x0;
    *(uint8_t*)0x7fff0020179b = 0x0;
    *(uint8_t*)0x7fff0020179a = 0x0;
    *(uint8_t*)0x7fff00201799 = 0x0;
    *(uint8_t*)0x7fff00201798 = 0x0;
    *(uint8_t*)0x7fff00201797 = 0x0;
    *(uint8_t*)0x7fff00201796 = 0x0;
    *(uint8_t*)0x7fff00201795 = 0x0;
    *(uint8_t*)0x7fff00201794 = 0x0;
    *(uint8_t*)0x7fff00201793 = 0x0;
    *(uint8_t*)0x7fff00201792 = 0x0;
    *(uint8_t*)0x7fff00201791 = 0x0;
    *(uint128_t*)0x7fff00201790 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002017af = 0x0;
    *(uint8_t*)0x7fff002017ae = 0x0;
    *(uint8_t*)0x7fff002017ad = 0x0;
    *(uint8_t*)0x7fff002017ac = 0x0;
    *(uint8_t*)0x7fff002017ab = 0x0;
    *(uint8_t*)0x7fff002017aa = 0x0;
    *(uint8_t*)0x7fff002017a9 = 0x0;
    *(uint8_t*)0x7fff002017a8 = 0x0;
    *(uint8_t*)0x7fff002017a7 = 0x0;
    *(uint8_t*)0x7fff002017a6 = 0x0;
    *(uint8_t*)0x7fff002017a5 = 0x0;
    *(uint8_t*)0x7fff002017a4 = 0x0;
    *(uint8_t*)0x7fff002017a3 = 0x0;
    *(uint8_t*)0x7fff002017a2 = 0x0;
    *(uint8_t*)0x7fff002017a1 = 0x0;
    *(uint128_t*)0x7fff002017a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002017bf = 0x0;
    *(uint8_t*)0x7fff002017be = 0x0;
    *(uint8_t*)0x7fff002017bd = 0x0;
    *(uint8_t*)0x7fff002017bc = 0x0;
    *(uint8_t*)0x7fff002017bb = 0x0;
    *(uint8_t*)0x7fff002017ba = 0x0;
    *(uint8_t*)0x7fff002017b9 = 0x0;
    *(uint8_t*)0x7fff002017b8 = 0x0;
    *(uint8_t*)0x7fff002017b7 = 0x0;
    *(uint8_t*)0x7fff002017b6 = 0x0;
    *(uint8_t*)0x7fff002017b5 = 0x0;
    *(uint8_t*)0x7fff002017b4 = 0x0;
    *(uint8_t*)0x7fff002017b3 = 0x0;
    *(uint8_t*)0x7fff002017b2 = 0x0;
    *(uint8_t*)0x7fff002017b1 = 0x0;
    *(uint128_t*)0x7fff002017b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002017cf = 0x0;
    *(uint8_t*)0x7fff002017ce = 0x0;
    *(uint8_t*)0x7fff002017cd = 0x0;
    *(uint8_t*)0x7fff002017cc = 0x0;
    *(uint8_t*)0x7fff002017cb = 0x0;
    *(uint8_t*)0x7fff002017ca = 0x0;
    *(uint8_t*)0x7fff002017c9 = 0x0;
    *(uint8_t*)0x7fff002017c8 = 0x0;
    *(uint8_t*)0x7fff002017c7 = 0x0;
    *(uint8_t*)0x7fff002017c6 = 0x0;
    *(uint8_t*)0x7fff002017c5 = 0x0;
    *(uint8_t*)0x7fff002017c4 = 0x0;
    *(uint8_t*)0x7fff002017c3 = 0x0;
    *(uint8_t*)0x7fff002017c2 = 0x0;
    *(uint8_t*)0x7fff002017c1 = 0x0;
    *(uint128_t*)0x7fff002017c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002017df = 0x0;
    *(uint8_t*)0x7fff002017de = 0x0;
    *(uint8_t*)0x7fff002017dd = 0x0;
    *(uint8_t*)0x7fff002017dc = 0x0;
    *(uint8_t*)0x7fff002017db = 0x0;
    *(uint8_t*)0x7fff002017da = 0x0;
    *(uint8_t*)0x7fff002017d9 = 0x0;
    *(uint8_t*)0x7fff002017d8 = 0x0;
    *(uint8_t*)0x7fff002017d7 = 0x0;
    *(uint8_t*)0x7fff002017d6 = 0x0;
    *(uint8_t*)0x7fff002017d5 = 0x0;
    *(uint8_t*)0x7fff002017d4 = 0x0;
    *(uint8_t*)0x7fff002017d3 = 0x0;
    *(uint8_t*)0x7fff002017d2 = 0x0;
    *(uint8_t*)0x7fff002017d1 = 0x0;
    *(uint128_t*)0x7fff002017d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002017ef = 0x0;
    *(uint8_t*)0x7fff002017ee = 0x0;
    *(uint8_t*)0x7fff002017ed = 0x0;
    *(uint8_t*)0x7fff002017ec = 0x0;
    *(uint8_t*)0x7fff002017eb = 0x0;
    *(uint8_t*)0x7fff002017ea = 0x0;
    *(uint8_t*)0x7fff002017e9 = 0x0;
    *(uint8_t*)0x7fff002017e8 = 0x0;
    *(uint8_t*)0x7fff002017e7 = 0x0;
    *(uint8_t*)0x7fff002017e6 = 0x0;
    *(uint8_t*)0x7fff002017e5 = 0x0;
    *(uint8_t*)0x7fff002017e4 = 0x0;
    *(uint8_t*)0x7fff002017e3 = 0x0;
    *(uint8_t*)0x7fff002017e2 = 0x0;
    *(uint8_t*)0x7fff002017e1 = 0x0;
    *(uint128_t*)0x7fff002017e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t334;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002017ff = 0x0;
    *(uint8_t*)0x7fff002017fe = 0x0;
    *(uint8_t*)0x7fff002017fd = 0x0;
    *(uint8_t*)0x7fff002017fc = 0x0;
    *(uint8_t*)0x7fff002017fb = 0x0;
    *(uint8_t*)0x7fff002017fa = 0x0;
    *(uint8_t*)0x7fff002017f9 = 0x0;
    *(uint8_t*)0x7fff002017f8 = 0x0;
    *(uint8_t*)0x7fff002017f7 = 0x0;
    *(uint8_t*)0x7fff002017f6 = 0x0;
    *(uint8_t*)0x7fff002017f5 = 0x0;
    *(uint8_t*)0x7fff002017f4 = 0x0;
    *(uint8_t*)0x7fff002017f3 = 0x0;
    *(uint8_t*)0x7fff002017f2 = 0x0;
    *(uint8_t*)0x7fff002017f1 = 0x0;
    *(uint128_t*)0x7fff002017f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020180f = 0x0;
    *(uint8_t*)0x7fff0020180e = 0x0;
    *(uint8_t*)0x7fff0020180d = 0x0;
    *(uint8_t*)0x7fff0020180c = 0x0;
    *(uint8_t*)0x7fff0020180b = 0x0;
    *(uint8_t*)0x7fff0020180a = 0x0;
    *(uint8_t*)0x7fff00201809 = 0x0;
    *(uint8_t*)0x7fff00201808 = 0x0;
    *(uint8_t*)0x7fff00201807 = 0x0;
    *(uint8_t*)0x7fff00201806 = 0x0;
    *(uint8_t*)0x7fff00201805 = 0x0;
    *(uint8_t*)0x7fff00201804 = 0x0;
    *(uint8_t*)0x7fff00201803 = 0x0;
    *(uint8_t*)0x7fff00201802 = 0x0;
    *(uint8_t*)0x7fff00201801 = 0x0;
    *(uint128_t*)0x7fff00201800 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020181f = 0x0;
    *(uint8_t*)0x7fff0020181e = 0x0;
    *(uint8_t*)0x7fff0020181d = 0x0;
    *(uint8_t*)0x7fff0020181c = 0x0;
    *(uint8_t*)0x7fff0020181b = 0x0;
    *(uint8_t*)0x7fff0020181a = 0x0;
    *(uint8_t*)0x7fff00201819 = 0x0;
    *(uint8_t*)0x7fff00201818 = 0x0;
    *(uint8_t*)0x7fff00201817 = 0x0;
    *(uint8_t*)0x7fff00201816 = 0x0;
    *(uint8_t*)0x7fff00201815 = 0x0;
    *(uint8_t*)0x7fff00201814 = 0x0;
    *(uint8_t*)0x7fff00201813 = 0x0;
    *(uint8_t*)0x7fff00201812 = 0x0;
    *(uint8_t*)0x7fff00201811 = 0x0;
    *(uint128_t*)0x7fff00201810 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020182f = 0x0;
    *(uint8_t*)0x7fff0020182e = 0x0;
    *(uint8_t*)0x7fff0020182d = 0x0;
    *(uint8_t*)0x7fff0020182c = 0x0;
    *(uint8_t*)0x7fff0020182b = 0x0;
    *(uint8_t*)0x7fff0020182a = 0x0;
    *(uint8_t*)0x7fff00201829 = 0x0;
    *(uint8_t*)0x7fff00201828 = 0x0;
    *(uint8_t*)0x7fff00201827 = 0x0;
    *(uint8_t*)0x7fff00201826 = 0x0;
    *(uint8_t*)0x7fff00201825 = 0x0;
    *(uint8_t*)0x7fff00201824 = 0x0;
    *(uint8_t*)0x7fff00201823 = 0x0;
    *(uint8_t*)0x7fff00201822 = 0x0;
    *(uint8_t*)0x7fff00201821 = 0x0;
    *(uint128_t*)0x7fff00201820 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020183f = 0x0;
    *(uint8_t*)0x7fff0020183e = 0x0;
    *(uint8_t*)0x7fff0020183d = 0x0;
    *(uint8_t*)0x7fff0020183c = 0x0;
    *(uint8_t*)0x7fff0020183b = 0x0;
    *(uint8_t*)0x7fff0020183a = 0x0;
    *(uint8_t*)0x7fff00201839 = 0x0;
    *(uint8_t*)0x7fff00201838 = 0x0;
    *(uint8_t*)0x7fff00201837 = 0x0;
    *(uint8_t*)0x7fff00201836 = 0x0;
    *(uint8_t*)0x7fff00201835 = 0x0;
    *(uint8_t*)0x7fff00201834 = 0x0;
    *(uint8_t*)0x7fff00201833 = 0x0;
    *(uint8_t*)0x7fff00201832 = 0x0;
    *(uint8_t*)0x7fff00201831 = 0x0;
    *(uint128_t*)0x7fff00201830 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020184f = 0x0;
    *(uint8_t*)0x7fff0020184e = 0x0;
    *(uint8_t*)0x7fff0020184d = 0x0;
    *(uint8_t*)0x7fff0020184c = 0x0;
    *(uint8_t*)0x7fff0020184b = 0x0;
    *(uint8_t*)0x7fff0020184a = 0x0;
    *(uint8_t*)0x7fff00201849 = 0x0;
    *(uint8_t*)0x7fff00201848 = 0x0;
    *(uint8_t*)0x7fff00201847 = 0x0;
    *(uint8_t*)0x7fff00201846 = 0x0;
    *(uint8_t*)0x7fff00201845 = 0x0;
    *(uint8_t*)0x7fff00201844 = 0x0;
    *(uint8_t*)0x7fff00201843 = 0x0;
    *(uint8_t*)0x7fff00201842 = 0x0;
    *(uint8_t*)0x7fff00201841 = 0x0;
    *(uint128_t*)0x7fff00201840 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020185f = 0x0;
    *(uint8_t*)0x7fff0020185e = 0x0;
    *(uint8_t*)0x7fff0020185d = 0x0;
    *(uint8_t*)0x7fff0020185c = 0x0;
    *(uint8_t*)0x7fff0020185b = 0x0;
    *(uint8_t*)0x7fff0020185a = 0x0;
    *(uint8_t*)0x7fff00201859 = 0x0;
    *(uint8_t*)0x7fff00201858 = 0x0;
    *(uint8_t*)0x7fff00201857 = 0x0;
    *(uint8_t*)0x7fff00201856 = 0x0;
    *(uint8_t*)0x7fff00201855 = 0x0;
    *(uint8_t*)0x7fff00201854 = 0x0;
    *(uint8_t*)0x7fff00201853 = 0x0;
    *(uint8_t*)0x7fff00201852 = 0x0;
    *(uint8_t*)0x7fff00201851 = 0x0;
    *(uint128_t*)0x7fff00201850 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020186f = 0x0;
    *(uint8_t*)0x7fff0020186e = 0x0;
    *(uint8_t*)0x7fff0020186d = 0x0;
    *(uint8_t*)0x7fff0020186c = 0x0;
    *(uint8_t*)0x7fff0020186b = 0x0;
    *(uint8_t*)0x7fff0020186a = 0x0;
    *(uint8_t*)0x7fff00201869 = 0x0;
    *(uint8_t*)0x7fff00201868 = 0x0;
    *(uint8_t*)0x7fff00201867 = 0x0;
    *(uint8_t*)0x7fff00201866 = 0x0;
    *(uint8_t*)0x7fff00201865 = 0x0;
    *(uint8_t*)0x7fff00201864 = 0x0;
    *(uint8_t*)0x7fff00201863 = 0x0;
    *(uint8_t*)0x7fff00201862 = 0x0;
    *(uint8_t*)0x7fff00201861 = 0x0;
    *(uint128_t*)0x7fff00201860 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t335;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020187f = 0x0;
    *(uint8_t*)0x7fff0020187e = 0x0;
    *(uint8_t*)0x7fff0020187d = 0x0;
    *(uint8_t*)0x7fff0020187c = 0x0;
    *(uint8_t*)0x7fff0020187b = 0x0;
    *(uint8_t*)0x7fff0020187a = 0x0;
    *(uint8_t*)0x7fff00201879 = 0x0;
    *(uint8_t*)0x7fff00201878 = 0x0;
    *(uint8_t*)0x7fff00201877 = 0x0;
    *(uint8_t*)0x7fff00201876 = 0x0;
    *(uint8_t*)0x7fff00201875 = 0x0;
    *(uint8_t*)0x7fff00201874 = 0x0;
    *(uint8_t*)0x7fff00201873 = 0x0;
    *(uint8_t*)0x7fff00201872 = 0x0;
    *(uint8_t*)0x7fff00201871 = 0x0;
    *(uint128_t*)0x7fff00201870 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020188f = 0x0;
    *(uint8_t*)0x7fff0020188e = 0x0;
    *(uint8_t*)0x7fff0020188d = 0x0;
    *(uint8_t*)0x7fff0020188c = 0x0;
    *(uint8_t*)0x7fff0020188b = 0x0;
    *(uint8_t*)0x7fff0020188a = 0x0;
    *(uint8_t*)0x7fff00201889 = 0x0;
    *(uint8_t*)0x7fff00201888 = 0x0;
    *(uint8_t*)0x7fff00201887 = 0x0;
    *(uint8_t*)0x7fff00201886 = 0x0;
    *(uint8_t*)0x7fff00201885 = 0x0;
    *(uint8_t*)0x7fff00201884 = 0x0;
    *(uint8_t*)0x7fff00201883 = 0x0;
    *(uint8_t*)0x7fff00201882 = 0x0;
    *(uint8_t*)0x7fff00201881 = 0x0;
    *(uint128_t*)0x7fff00201880 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020189f = 0x0;
    *(uint8_t*)0x7fff0020189e = 0x0;
    *(uint8_t*)0x7fff0020189d = 0x0;
    *(uint8_t*)0x7fff0020189c = 0x0;
    *(uint8_t*)0x7fff0020189b = 0x0;
    *(uint8_t*)0x7fff0020189a = 0x0;
    *(uint8_t*)0x7fff00201899 = 0x0;
    *(uint8_t*)0x7fff00201898 = 0x0;
    *(uint8_t*)0x7fff00201897 = 0x0;
    *(uint8_t*)0x7fff00201896 = 0x0;
    *(uint8_t*)0x7fff00201895 = 0x0;
    *(uint8_t*)0x7fff00201894 = 0x0;
    *(uint8_t*)0x7fff00201893 = 0x0;
    *(uint8_t*)0x7fff00201892 = 0x0;
    *(uint8_t*)0x7fff00201891 = 0x0;
    *(uint128_t*)0x7fff00201890 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002018af = 0x0;
    *(uint8_t*)0x7fff002018ae = 0x0;
    *(uint8_t*)0x7fff002018ad = 0x0;
    *(uint8_t*)0x7fff002018ac = 0x0;
    *(uint8_t*)0x7fff002018ab = 0x0;
    *(uint8_t*)0x7fff002018aa = 0x0;
    *(uint8_t*)0x7fff002018a9 = 0x0;
    *(uint8_t*)0x7fff002018a8 = 0x0;
    *(uint8_t*)0x7fff002018a7 = 0x0;
    *(uint8_t*)0x7fff002018a6 = 0x0;
    *(uint8_t*)0x7fff002018a5 = 0x0;
    *(uint8_t*)0x7fff002018a4 = 0x0;
    *(uint8_t*)0x7fff002018a3 = 0x0;
    *(uint8_t*)0x7fff002018a2 = 0x0;
    *(uint8_t*)0x7fff002018a1 = 0x0;
    *(uint128_t*)0x7fff002018a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002018bf = 0x0;
    *(uint8_t*)0x7fff002018be = 0x0;
    *(uint8_t*)0x7fff002018bd = 0x0;
    *(uint8_t*)0x7fff002018bc = 0x0;
    *(uint8_t*)0x7fff002018bb = 0x0;
    *(uint8_t*)0x7fff002018ba = 0x0;
    *(uint8_t*)0x7fff002018b9 = 0x0;
    *(uint8_t*)0x7fff002018b8 = 0x0;
    *(uint8_t*)0x7fff002018b7 = 0x0;
    *(uint8_t*)0x7fff002018b6 = 0x0;
    *(uint8_t*)0x7fff002018b5 = 0x0;
    *(uint8_t*)0x7fff002018b4 = 0x0;
    *(uint8_t*)0x7fff002018b3 = 0x0;
    *(uint8_t*)0x7fff002018b2 = 0x0;
    *(uint8_t*)0x7fff002018b1 = 0x0;
    *(uint128_t*)0x7fff002018b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002018cf = 0x0;
    *(uint8_t*)0x7fff002018ce = 0x0;
    *(uint8_t*)0x7fff002018cd = 0x0;
    *(uint8_t*)0x7fff002018cc = 0x0;
    *(uint8_t*)0x7fff002018cb = 0x0;
    *(uint8_t*)0x7fff002018ca = 0x0;
    *(uint8_t*)0x7fff002018c9 = 0x0;
    *(uint8_t*)0x7fff002018c8 = 0x0;
    *(uint8_t*)0x7fff002018c7 = 0x0;
    *(uint8_t*)0x7fff002018c6 = 0x0;
    *(uint8_t*)0x7fff002018c5 = 0x0;
    *(uint8_t*)0x7fff002018c4 = 0x0;
    *(uint8_t*)0x7fff002018c3 = 0x0;
    *(uint8_t*)0x7fff002018c2 = 0x0;
    *(uint8_t*)0x7fff002018c1 = 0x0;
    *(uint128_t*)0x7fff002018c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002018df = 0x0;
    *(uint8_t*)0x7fff002018de = 0x0;
    *(uint8_t*)0x7fff002018dd = 0x0;
    *(uint8_t*)0x7fff002018dc = 0x0;
    *(uint8_t*)0x7fff002018db = 0x0;
    *(uint8_t*)0x7fff002018da = 0x0;
    *(uint8_t*)0x7fff002018d9 = 0x0;
    *(uint8_t*)0x7fff002018d8 = 0x0;
    *(uint8_t*)0x7fff002018d7 = 0x0;
    *(uint8_t*)0x7fff002018d6 = 0x0;
    *(uint8_t*)0x7fff002018d5 = 0x0;
    *(uint8_t*)0x7fff002018d4 = 0x0;
    *(uint8_t*)0x7fff002018d3 = 0x0;
    *(uint8_t*)0x7fff002018d2 = 0x0;
    *(uint8_t*)0x7fff002018d1 = 0x0;
    *(uint128_t*)0x7fff002018d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002018ef = 0x0;
    *(uint8_t*)0x7fff002018ee = 0x0;
    *(uint8_t*)0x7fff002018ed = 0x0;
    *(uint8_t*)0x7fff002018ec = 0x0;
    *(uint8_t*)0x7fff002018eb = 0x0;
    *(uint8_t*)0x7fff002018ea = 0x0;
    *(uint8_t*)0x7fff002018e9 = 0x0;
    *(uint8_t*)0x7fff002018e8 = 0x0;
    *(uint8_t*)0x7fff002018e7 = 0x0;
    *(uint8_t*)0x7fff002018e6 = 0x0;
    *(uint8_t*)0x7fff002018e5 = 0x0;
    *(uint8_t*)0x7fff002018e4 = 0x0;
    *(uint8_t*)0x7fff002018e3 = 0x0;
    *(uint8_t*)0x7fff002018e2 = 0x0;
    *(uint8_t*)0x7fff002018e1 = 0x0;
    *(uint128_t*)0x7fff002018e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t336;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002018ff = 0x0;
    *(uint8_t*)0x7fff002018fe = 0x0;
    *(uint8_t*)0x7fff002018fd = 0x0;
    *(uint8_t*)0x7fff002018fc = 0x0;
    *(uint8_t*)0x7fff002018fb = 0x0;
    *(uint8_t*)0x7fff002018fa = 0x0;
    *(uint8_t*)0x7fff002018f9 = 0x0;
    *(uint8_t*)0x7fff002018f8 = 0x0;
    *(uint8_t*)0x7fff002018f7 = 0x0;
    *(uint8_t*)0x7fff002018f6 = 0x0;
    *(uint8_t*)0x7fff002018f5 = 0x0;
    *(uint8_t*)0x7fff002018f4 = 0x0;
    *(uint8_t*)0x7fff002018f3 = 0x0;
    *(uint8_t*)0x7fff002018f2 = 0x0;
    *(uint8_t*)0x7fff002018f1 = 0x0;
    *(uint128_t*)0x7fff002018f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020190f = 0x0;
    *(uint8_t*)0x7fff0020190e = 0x0;
    *(uint8_t*)0x7fff0020190d = 0x0;
    *(uint8_t*)0x7fff0020190c = 0x0;
    *(uint8_t*)0x7fff0020190b = 0x0;
    *(uint8_t*)0x7fff0020190a = 0x0;
    *(uint8_t*)0x7fff00201909 = 0x0;
    *(uint8_t*)0x7fff00201908 = 0x0;
    *(uint8_t*)0x7fff00201907 = 0x0;
    *(uint8_t*)0x7fff00201906 = 0x0;
    *(uint8_t*)0x7fff00201905 = 0x0;
    *(uint8_t*)0x7fff00201904 = 0x0;
    *(uint8_t*)0x7fff00201903 = 0x0;
    *(uint8_t*)0x7fff00201902 = 0x0;
    *(uint8_t*)0x7fff00201901 = 0x0;
    *(uint128_t*)0x7fff00201900 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020191f = 0x0;
    *(uint8_t*)0x7fff0020191e = 0x0;
    *(uint8_t*)0x7fff0020191d = 0x0;
    *(uint8_t*)0x7fff0020191c = 0x0;
    *(uint8_t*)0x7fff0020191b = 0x0;
    *(uint8_t*)0x7fff0020191a = 0x0;
    *(uint8_t*)0x7fff00201919 = 0x0;
    *(uint8_t*)0x7fff00201918 = 0x0;
    *(uint8_t*)0x7fff00201917 = 0x0;
    *(uint8_t*)0x7fff00201916 = 0x0;
    *(uint8_t*)0x7fff00201915 = 0x0;
    *(uint8_t*)0x7fff00201914 = 0x0;
    *(uint8_t*)0x7fff00201913 = 0x0;
    *(uint8_t*)0x7fff00201912 = 0x0;
    *(uint8_t*)0x7fff00201911 = 0x0;
    *(uint128_t*)0x7fff00201910 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020192f = 0x0;
    *(uint8_t*)0x7fff0020192e = 0x0;
    *(uint8_t*)0x7fff0020192d = 0x0;
    *(uint8_t*)0x7fff0020192c = 0x0;
    *(uint8_t*)0x7fff0020192b = 0x0;
    *(uint8_t*)0x7fff0020192a = 0x0;
    *(uint8_t*)0x7fff00201929 = 0x0;
    *(uint8_t*)0x7fff00201928 = 0x0;
    *(uint8_t*)0x7fff00201927 = 0x0;
    *(uint8_t*)0x7fff00201926 = 0x0;
    *(uint8_t*)0x7fff00201925 = 0x0;
    *(uint8_t*)0x7fff00201924 = 0x0;
    *(uint8_t*)0x7fff00201923 = 0x0;
    *(uint8_t*)0x7fff00201922 = 0x0;
    *(uint8_t*)0x7fff00201921 = 0x0;
    *(uint128_t*)0x7fff00201920 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020193f = 0x0;
    *(uint8_t*)0x7fff0020193e = 0x0;
    *(uint8_t*)0x7fff0020193d = 0x0;
    *(uint8_t*)0x7fff0020193c = 0x0;
    *(uint8_t*)0x7fff0020193b = 0x0;
    *(uint8_t*)0x7fff0020193a = 0x0;
    *(uint8_t*)0x7fff00201939 = 0x0;
    *(uint8_t*)0x7fff00201938 = 0x0;
    *(uint8_t*)0x7fff00201937 = 0x0;
    *(uint8_t*)0x7fff00201936 = 0x0;
    *(uint8_t*)0x7fff00201935 = 0x0;
    *(uint8_t*)0x7fff00201934 = 0x0;
    *(uint8_t*)0x7fff00201933 = 0x0;
    *(uint8_t*)0x7fff00201932 = 0x0;
    *(uint8_t*)0x7fff00201931 = 0x0;
    *(uint128_t*)0x7fff00201930 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020194f = 0x0;
    *(uint8_t*)0x7fff0020194e = 0x0;
    *(uint8_t*)0x7fff0020194d = 0x0;
    *(uint8_t*)0x7fff0020194c = 0x0;
    *(uint8_t*)0x7fff0020194b = 0x0;
    *(uint8_t*)0x7fff0020194a = 0x0;
    *(uint8_t*)0x7fff00201949 = 0x0;
    *(uint8_t*)0x7fff00201948 = 0x0;
    *(uint8_t*)0x7fff00201947 = 0x0;
    *(uint8_t*)0x7fff00201946 = 0x0;
    *(uint8_t*)0x7fff00201945 = 0x0;
    *(uint8_t*)0x7fff00201944 = 0x0;
    *(uint8_t*)0x7fff00201943 = 0x0;
    *(uint8_t*)0x7fff00201942 = 0x0;
    *(uint8_t*)0x7fff00201941 = 0x0;
    *(uint128_t*)0x7fff00201940 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020195f = 0x0;
    *(uint8_t*)0x7fff0020195e = 0x0;
    *(uint8_t*)0x7fff0020195d = 0x0;
    *(uint8_t*)0x7fff0020195c = 0x0;
    *(uint8_t*)0x7fff0020195b = 0x0;
    *(uint8_t*)0x7fff0020195a = 0x0;
    *(uint8_t*)0x7fff00201959 = 0x0;
    *(uint8_t*)0x7fff00201958 = 0x0;
    *(uint8_t*)0x7fff00201957 = 0x0;
    *(uint8_t*)0x7fff00201956 = 0x0;
    *(uint8_t*)0x7fff00201955 = 0x0;
    *(uint8_t*)0x7fff00201954 = 0x0;
    *(uint8_t*)0x7fff00201953 = 0x0;
    *(uint8_t*)0x7fff00201952 = 0x0;
    *(uint8_t*)0x7fff00201951 = 0x0;
    *(uint128_t*)0x7fff00201950 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020196f = 0x0;
    *(uint8_t*)0x7fff0020196e = 0x0;
    *(uint8_t*)0x7fff0020196d = 0x0;
    *(uint8_t*)0x7fff0020196c = 0x0;
    *(uint8_t*)0x7fff0020196b = 0x0;
    *(uint8_t*)0x7fff0020196a = 0x0;
    *(uint8_t*)0x7fff00201969 = 0x0;
    *(uint8_t*)0x7fff00201968 = 0x0;
    *(uint8_t*)0x7fff00201967 = 0x0;
    *(uint8_t*)0x7fff00201966 = 0x0;
    *(uint8_t*)0x7fff00201965 = 0x0;
    *(uint8_t*)0x7fff00201964 = 0x0;
    *(uint8_t*)0x7fff00201963 = 0x0;
    *(uint8_t*)0x7fff00201962 = 0x0;
    *(uint8_t*)0x7fff00201961 = 0x0;
    *(uint128_t*)0x7fff00201960 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t337;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020197f = 0x0;
    *(uint8_t*)0x7fff0020197e = 0x0;
    *(uint8_t*)0x7fff0020197d = 0x0;
    *(uint8_t*)0x7fff0020197c = 0x0;
    *(uint8_t*)0x7fff0020197b = 0x0;
    *(uint8_t*)0x7fff0020197a = 0x0;
    *(uint8_t*)0x7fff00201979 = 0x0;
    *(uint8_t*)0x7fff00201978 = 0x0;
    *(uint8_t*)0x7fff00201977 = 0x0;
    *(uint8_t*)0x7fff00201976 = 0x0;
    *(uint8_t*)0x7fff00201975 = 0x0;
    *(uint8_t*)0x7fff00201974 = 0x0;
    *(uint8_t*)0x7fff00201973 = 0x0;
    *(uint8_t*)0x7fff00201972 = 0x0;
    *(uint8_t*)0x7fff00201971 = 0x0;
    *(uint128_t*)0x7fff00201970 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020198f = 0x0;
    *(uint8_t*)0x7fff0020198e = 0x0;
    *(uint8_t*)0x7fff0020198d = 0x0;
    *(uint8_t*)0x7fff0020198c = 0x0;
    *(uint8_t*)0x7fff0020198b = 0x0;
    *(uint8_t*)0x7fff0020198a = 0x0;
    *(uint8_t*)0x7fff00201989 = 0x0;
    *(uint8_t*)0x7fff00201988 = 0x0;
    *(uint8_t*)0x7fff00201987 = 0x0;
    *(uint8_t*)0x7fff00201986 = 0x0;
    *(uint8_t*)0x7fff00201985 = 0x0;
    *(uint8_t*)0x7fff00201984 = 0x0;
    *(uint8_t*)0x7fff00201983 = 0x0;
    *(uint8_t*)0x7fff00201982 = 0x0;
    *(uint8_t*)0x7fff00201981 = 0x0;
    *(uint128_t*)0x7fff00201980 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020199f = 0x0;
    *(uint8_t*)0x7fff0020199e = 0x0;
    *(uint8_t*)0x7fff0020199d = 0x0;
    *(uint8_t*)0x7fff0020199c = 0x0;
    *(uint8_t*)0x7fff0020199b = 0x0;
    *(uint8_t*)0x7fff0020199a = 0x0;
    *(uint8_t*)0x7fff00201999 = 0x0;
    *(uint8_t*)0x7fff00201998 = 0x0;
    *(uint8_t*)0x7fff00201997 = 0x0;
    *(uint8_t*)0x7fff00201996 = 0x0;
    *(uint8_t*)0x7fff00201995 = 0x0;
    *(uint8_t*)0x7fff00201994 = 0x0;
    *(uint8_t*)0x7fff00201993 = 0x0;
    *(uint8_t*)0x7fff00201992 = 0x0;
    *(uint8_t*)0x7fff00201991 = 0x0;
    *(uint128_t*)0x7fff00201990 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002019af = 0x0;
    *(uint8_t*)0x7fff002019ae = 0x0;
    *(uint8_t*)0x7fff002019ad = 0x0;
    *(uint8_t*)0x7fff002019ac = 0x0;
    *(uint8_t*)0x7fff002019ab = 0x0;
    *(uint8_t*)0x7fff002019aa = 0x0;
    *(uint8_t*)0x7fff002019a9 = 0x0;
    *(uint8_t*)0x7fff002019a8 = 0x0;
    *(uint8_t*)0x7fff002019a7 = 0x0;
    *(uint8_t*)0x7fff002019a6 = 0x0;
    *(uint8_t*)0x7fff002019a5 = 0x0;
    *(uint8_t*)0x7fff002019a4 = 0x0;
    *(uint8_t*)0x7fff002019a3 = 0x0;
    *(uint8_t*)0x7fff002019a2 = 0x0;
    *(uint8_t*)0x7fff002019a1 = 0x0;
    *(uint128_t*)0x7fff002019a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002019bf = 0x0;
    *(uint8_t*)0x7fff002019be = 0x0;
    *(uint8_t*)0x7fff002019bd = 0x0;
    *(uint8_t*)0x7fff002019bc = 0x0;
    *(uint8_t*)0x7fff002019bb = 0x0;
    *(uint8_t*)0x7fff002019ba = 0x0;
    *(uint8_t*)0x7fff002019b9 = 0x0;
    *(uint8_t*)0x7fff002019b8 = 0x0;
    *(uint8_t*)0x7fff002019b7 = 0x0;
    *(uint8_t*)0x7fff002019b6 = 0x0;
    *(uint8_t*)0x7fff002019b5 = 0x0;
    *(uint8_t*)0x7fff002019b4 = 0x0;
    *(uint8_t*)0x7fff002019b3 = 0x0;
    *(uint8_t*)0x7fff002019b2 = 0x0;
    *(uint8_t*)0x7fff002019b1 = 0x0;
    *(uint128_t*)0x7fff002019b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002019cf = 0x0;
    *(uint8_t*)0x7fff002019ce = 0x0;
    *(uint8_t*)0x7fff002019cd = 0x0;
    *(uint8_t*)0x7fff002019cc = 0x0;
    *(uint8_t*)0x7fff002019cb = 0x0;
    *(uint8_t*)0x7fff002019ca = 0x0;
    *(uint8_t*)0x7fff002019c9 = 0x0;
    *(uint8_t*)0x7fff002019c8 = 0x0;
    *(uint8_t*)0x7fff002019c7 = 0x0;
    *(uint8_t*)0x7fff002019c6 = 0x0;
    *(uint8_t*)0x7fff002019c5 = 0x0;
    *(uint8_t*)0x7fff002019c4 = 0x0;
    *(uint8_t*)0x7fff002019c3 = 0x0;
    *(uint8_t*)0x7fff002019c2 = 0x0;
    *(uint8_t*)0x7fff002019c1 = 0x0;
    *(uint128_t*)0x7fff002019c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002019df = 0x0;
    *(uint8_t*)0x7fff002019de = 0x0;
    *(uint8_t*)0x7fff002019dd = 0x0;
    *(uint8_t*)0x7fff002019dc = 0x0;
    *(uint8_t*)0x7fff002019db = 0x0;
    *(uint8_t*)0x7fff002019da = 0x0;
    *(uint8_t*)0x7fff002019d9 = 0x0;
    *(uint8_t*)0x7fff002019d8 = 0x0;
    *(uint8_t*)0x7fff002019d7 = 0x0;
    *(uint8_t*)0x7fff002019d6 = 0x0;
    *(uint8_t*)0x7fff002019d5 = 0x0;
    *(uint8_t*)0x7fff002019d4 = 0x0;
    *(uint8_t*)0x7fff002019d3 = 0x0;
    *(uint8_t*)0x7fff002019d2 = 0x0;
    *(uint8_t*)0x7fff002019d1 = 0x0;
    *(uint128_t*)0x7fff002019d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002019ef = 0x0;
    *(uint8_t*)0x7fff002019ee = 0x0;
    *(uint8_t*)0x7fff002019ed = 0x0;
    *(uint8_t*)0x7fff002019ec = 0x0;
    *(uint8_t*)0x7fff002019eb = 0x0;
    *(uint8_t*)0x7fff002019ea = 0x0;
    *(uint8_t*)0x7fff002019e9 = 0x0;
    *(uint8_t*)0x7fff002019e8 = 0x0;
    *(uint8_t*)0x7fff002019e7 = 0x0;
    *(uint8_t*)0x7fff002019e6 = 0x0;
    *(uint8_t*)0x7fff002019e5 = 0x0;
    *(uint8_t*)0x7fff002019e4 = 0x0;
    *(uint8_t*)0x7fff002019e3 = 0x0;
    *(uint8_t*)0x7fff002019e2 = 0x0;
    *(uint8_t*)0x7fff002019e1 = 0x0;
    *(uint128_t*)0x7fff002019e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t338;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002019ff = 0x0;
    *(uint8_t*)0x7fff002019fe = 0x0;
    *(uint8_t*)0x7fff002019fd = 0x0;
    *(uint8_t*)0x7fff002019fc = 0x0;
    *(uint8_t*)0x7fff002019fb = 0x0;
    *(uint8_t*)0x7fff002019fa = 0x0;
    *(uint8_t*)0x7fff002019f9 = 0x0;
    *(uint8_t*)0x7fff002019f8 = 0x0;
    *(uint8_t*)0x7fff002019f7 = 0x0;
    *(uint8_t*)0x7fff002019f6 = 0x0;
    *(uint8_t*)0x7fff002019f5 = 0x0;
    *(uint8_t*)0x7fff002019f4 = 0x0;
    *(uint8_t*)0x7fff002019f3 = 0x0;
    *(uint8_t*)0x7fff002019f2 = 0x0;
    *(uint8_t*)0x7fff002019f1 = 0x0;
    *(uint128_t*)0x7fff002019f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201a0f = 0x0;
    *(uint8_t*)0x7fff00201a0e = 0x0;
    *(uint8_t*)0x7fff00201a0d = 0x0;
    *(uint8_t*)0x7fff00201a0c = 0x0;
    *(uint8_t*)0x7fff00201a0b = 0x0;
    *(uint8_t*)0x7fff00201a0a = 0x0;
    *(uint8_t*)0x7fff00201a09 = 0x0;
    *(uint8_t*)0x7fff00201a08 = 0x0;
    *(uint8_t*)0x7fff00201a07 = 0x0;
    *(uint8_t*)0x7fff00201a06 = 0x0;
    *(uint8_t*)0x7fff00201a05 = 0x0;
    *(uint8_t*)0x7fff00201a04 = 0x0;
    *(uint8_t*)0x7fff00201a03 = 0x0;
    *(uint8_t*)0x7fff00201a02 = 0x0;
    *(uint8_t*)0x7fff00201a01 = 0x0;
    *(uint128_t*)0x7fff00201a00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201a1f = 0x0;
    *(uint8_t*)0x7fff00201a1e = 0x0;
    *(uint8_t*)0x7fff00201a1d = 0x0;
    *(uint8_t*)0x7fff00201a1c = 0x0;
    *(uint8_t*)0x7fff00201a1b = 0x0;
    *(uint8_t*)0x7fff00201a1a = 0x0;
    *(uint8_t*)0x7fff00201a19 = 0x0;
    *(uint8_t*)0x7fff00201a18 = 0x0;
    *(uint8_t*)0x7fff00201a17 = 0x0;
    *(uint8_t*)0x7fff00201a16 = 0x0;
    *(uint8_t*)0x7fff00201a15 = 0x0;
    *(uint8_t*)0x7fff00201a14 = 0x0;
    *(uint8_t*)0x7fff00201a13 = 0x0;
    *(uint8_t*)0x7fff00201a12 = 0x0;
    *(uint8_t*)0x7fff00201a11 = 0x0;
    *(uint128_t*)0x7fff00201a10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201a2f = 0x0;
    *(uint8_t*)0x7fff00201a2e = 0x0;
    *(uint8_t*)0x7fff00201a2d = 0x0;
    *(uint8_t*)0x7fff00201a2c = 0x0;
    *(uint8_t*)0x7fff00201a2b = 0x0;
    *(uint8_t*)0x7fff00201a2a = 0x0;
    *(uint8_t*)0x7fff00201a29 = 0x0;
    *(uint8_t*)0x7fff00201a28 = 0x0;
    *(uint8_t*)0x7fff00201a27 = 0x0;
    *(uint8_t*)0x7fff00201a26 = 0x0;
    *(uint8_t*)0x7fff00201a25 = 0x0;
    *(uint8_t*)0x7fff00201a24 = 0x0;
    *(uint8_t*)0x7fff00201a23 = 0x0;
    *(uint8_t*)0x7fff00201a22 = 0x0;
    *(uint8_t*)0x7fff00201a21 = 0x0;
    *(uint128_t*)0x7fff00201a20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201a3f = 0x0;
    *(uint8_t*)0x7fff00201a3e = 0x0;
    *(uint8_t*)0x7fff00201a3d = 0x0;
    *(uint8_t*)0x7fff00201a3c = 0x0;
    *(uint8_t*)0x7fff00201a3b = 0x0;
    *(uint8_t*)0x7fff00201a3a = 0x0;
    *(uint8_t*)0x7fff00201a39 = 0x0;
    *(uint8_t*)0x7fff00201a38 = 0x0;
    *(uint8_t*)0x7fff00201a37 = 0x0;
    *(uint8_t*)0x7fff00201a36 = 0x0;
    *(uint8_t*)0x7fff00201a35 = 0x0;
    *(uint8_t*)0x7fff00201a34 = 0x0;
    *(uint8_t*)0x7fff00201a33 = 0x0;
    *(uint8_t*)0x7fff00201a32 = 0x0;
    *(uint8_t*)0x7fff00201a31 = 0x0;
    *(uint128_t*)0x7fff00201a30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201a4f = 0x0;
    *(uint8_t*)0x7fff00201a4e = 0x0;
    *(uint8_t*)0x7fff00201a4d = 0x0;
    *(uint8_t*)0x7fff00201a4c = 0x0;
    *(uint8_t*)0x7fff00201a4b = 0x0;
    *(uint8_t*)0x7fff00201a4a = 0x0;
    *(uint8_t*)0x7fff00201a49 = 0x0;
    *(uint8_t*)0x7fff00201a48 = 0x0;
    *(uint8_t*)0x7fff00201a47 = 0x0;
    *(uint8_t*)0x7fff00201a46 = 0x0;
    *(uint8_t*)0x7fff00201a45 = 0x0;
    *(uint8_t*)0x7fff00201a44 = 0x0;
    *(uint8_t*)0x7fff00201a43 = 0x0;
    *(uint8_t*)0x7fff00201a42 = 0x0;
    *(uint8_t*)0x7fff00201a41 = 0x0;
    *(uint128_t*)0x7fff00201a40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201a5f = 0x0;
    *(uint8_t*)0x7fff00201a5e = 0x0;
    *(uint8_t*)0x7fff00201a5d = 0x0;
    *(uint8_t*)0x7fff00201a5c = 0x0;
    *(uint8_t*)0x7fff00201a5b = 0x0;
    *(uint8_t*)0x7fff00201a5a = 0x0;
    *(uint8_t*)0x7fff00201a59 = 0x0;
    *(uint8_t*)0x7fff00201a58 = 0x0;
    *(uint8_t*)0x7fff00201a57 = 0x0;
    *(uint8_t*)0x7fff00201a56 = 0x0;
    *(uint8_t*)0x7fff00201a55 = 0x0;
    *(uint8_t*)0x7fff00201a54 = 0x0;
    *(uint8_t*)0x7fff00201a53 = 0x0;
    *(uint8_t*)0x7fff00201a52 = 0x0;
    *(uint8_t*)0x7fff00201a51 = 0x0;
    *(uint128_t*)0x7fff00201a50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201a6f = 0x0;
    *(uint8_t*)0x7fff00201a6e = 0x0;
    *(uint8_t*)0x7fff00201a6d = 0x0;
    *(uint8_t*)0x7fff00201a6c = 0x0;
    *(uint8_t*)0x7fff00201a6b = 0x0;
    *(uint8_t*)0x7fff00201a6a = 0x0;
    *(uint8_t*)0x7fff00201a69 = 0x0;
    *(uint8_t*)0x7fff00201a68 = 0x0;
    *(uint8_t*)0x7fff00201a67 = 0x0;
    *(uint8_t*)0x7fff00201a66 = 0x0;
    *(uint8_t*)0x7fff00201a65 = 0x0;
    *(uint8_t*)0x7fff00201a64 = 0x0;
    *(uint8_t*)0x7fff00201a63 = 0x0;
    *(uint8_t*)0x7fff00201a62 = 0x0;
    *(uint8_t*)0x7fff00201a61 = 0x0;
    *(uint128_t*)0x7fff00201a60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t339;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201a7f = 0x0;
    *(uint8_t*)0x7fff00201a7e = 0x0;
    *(uint8_t*)0x7fff00201a7d = 0x0;
    *(uint8_t*)0x7fff00201a7c = 0x0;
    *(uint8_t*)0x7fff00201a7b = 0x0;
    *(uint8_t*)0x7fff00201a7a = 0x0;
    *(uint8_t*)0x7fff00201a79 = 0x0;
    *(uint8_t*)0x7fff00201a78 = 0x0;
    *(uint8_t*)0x7fff00201a77 = 0x0;
    *(uint8_t*)0x7fff00201a76 = 0x0;
    *(uint8_t*)0x7fff00201a75 = 0x0;
    *(uint8_t*)0x7fff00201a74 = 0x0;
    *(uint8_t*)0x7fff00201a73 = 0x0;
    *(uint8_t*)0x7fff00201a72 = 0x0;
    *(uint8_t*)0x7fff00201a71 = 0x0;
    *(uint128_t*)0x7fff00201a70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201a8f = 0x0;
    *(uint8_t*)0x7fff00201a8e = 0x0;
    *(uint8_t*)0x7fff00201a8d = 0x0;
    *(uint8_t*)0x7fff00201a8c = 0x0;
    *(uint8_t*)0x7fff00201a8b = 0x0;
    *(uint8_t*)0x7fff00201a8a = 0x0;
    *(uint8_t*)0x7fff00201a89 = 0x0;
    *(uint8_t*)0x7fff00201a88 = 0x0;
    *(uint8_t*)0x7fff00201a87 = 0x0;
    *(uint8_t*)0x7fff00201a86 = 0x0;
    *(uint8_t*)0x7fff00201a85 = 0x0;
    *(uint8_t*)0x7fff00201a84 = 0x0;
    *(uint8_t*)0x7fff00201a83 = 0x0;
    *(uint8_t*)0x7fff00201a82 = 0x0;
    *(uint8_t*)0x7fff00201a81 = 0x0;
    *(uint128_t*)0x7fff00201a80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201a9f = 0x0;
    *(uint8_t*)0x7fff00201a9e = 0x0;
    *(uint8_t*)0x7fff00201a9d = 0x0;
    *(uint8_t*)0x7fff00201a9c = 0x0;
    *(uint8_t*)0x7fff00201a9b = 0x0;
    *(uint8_t*)0x7fff00201a9a = 0x0;
    *(uint8_t*)0x7fff00201a99 = 0x0;
    *(uint8_t*)0x7fff00201a98 = 0x0;
    *(uint8_t*)0x7fff00201a97 = 0x0;
    *(uint8_t*)0x7fff00201a96 = 0x0;
    *(uint8_t*)0x7fff00201a95 = 0x0;
    *(uint8_t*)0x7fff00201a94 = 0x0;
    *(uint8_t*)0x7fff00201a93 = 0x0;
    *(uint8_t*)0x7fff00201a92 = 0x0;
    *(uint8_t*)0x7fff00201a91 = 0x0;
    *(uint128_t*)0x7fff00201a90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201aaf = 0x0;
    *(uint8_t*)0x7fff00201aae = 0x0;
    *(uint8_t*)0x7fff00201aad = 0x0;
    *(uint8_t*)0x7fff00201aac = 0x0;
    *(uint8_t*)0x7fff00201aab = 0x0;
    *(uint8_t*)0x7fff00201aaa = 0x0;
    *(uint8_t*)0x7fff00201aa9 = 0x0;
    *(uint8_t*)0x7fff00201aa8 = 0x0;
    *(uint8_t*)0x7fff00201aa7 = 0x0;
    *(uint8_t*)0x7fff00201aa6 = 0x0;
    *(uint8_t*)0x7fff00201aa5 = 0x0;
    *(uint8_t*)0x7fff00201aa4 = 0x0;
    *(uint8_t*)0x7fff00201aa3 = 0x0;
    *(uint8_t*)0x7fff00201aa2 = 0x0;
    *(uint8_t*)0x7fff00201aa1 = 0x0;
    *(uint128_t*)0x7fff00201aa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201abf = 0x0;
    *(uint8_t*)0x7fff00201abe = 0x0;
    *(uint8_t*)0x7fff00201abd = 0x0;
    *(uint8_t*)0x7fff00201abc = 0x0;
    *(uint8_t*)0x7fff00201abb = 0x0;
    *(uint8_t*)0x7fff00201aba = 0x0;
    *(uint8_t*)0x7fff00201ab9 = 0x0;
    *(uint8_t*)0x7fff00201ab8 = 0x0;
    *(uint8_t*)0x7fff00201ab7 = 0x0;
    *(uint8_t*)0x7fff00201ab6 = 0x0;
    *(uint8_t*)0x7fff00201ab5 = 0x0;
    *(uint8_t*)0x7fff00201ab4 = 0x0;
    *(uint8_t*)0x7fff00201ab3 = 0x0;
    *(uint8_t*)0x7fff00201ab2 = 0x0;
    *(uint8_t*)0x7fff00201ab1 = 0x0;
    *(uint128_t*)0x7fff00201ab0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201acf = 0x0;
    *(uint8_t*)0x7fff00201ace = 0x0;
    *(uint8_t*)0x7fff00201acd = 0x0;
    *(uint8_t*)0x7fff00201acc = 0x0;
    *(uint8_t*)0x7fff00201acb = 0x0;
    *(uint8_t*)0x7fff00201aca = 0x0;
    *(uint8_t*)0x7fff00201ac9 = 0x0;
    *(uint8_t*)0x7fff00201ac8 = 0x0;
    *(uint8_t*)0x7fff00201ac7 = 0x0;
    *(uint8_t*)0x7fff00201ac6 = 0x0;
    *(uint8_t*)0x7fff00201ac5 = 0x0;
    *(uint8_t*)0x7fff00201ac4 = 0x0;
    *(uint8_t*)0x7fff00201ac3 = 0x0;
    *(uint8_t*)0x7fff00201ac2 = 0x0;
    *(uint8_t*)0x7fff00201ac1 = 0x0;
    *(uint128_t*)0x7fff00201ac0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201adf = 0x0;
    *(uint8_t*)0x7fff00201ade = 0x0;
    *(uint8_t*)0x7fff00201add = 0x0;
    *(uint8_t*)0x7fff00201adc = 0x0;
    *(uint8_t*)0x7fff00201adb = 0x0;
    *(uint8_t*)0x7fff00201ada = 0x0;
    *(uint8_t*)0x7fff00201ad9 = 0x0;
    *(uint8_t*)0x7fff00201ad8 = 0x0;
    *(uint8_t*)0x7fff00201ad7 = 0x0;
    *(uint8_t*)0x7fff00201ad6 = 0x0;
    *(uint8_t*)0x7fff00201ad5 = 0x0;
    *(uint8_t*)0x7fff00201ad4 = 0x0;
    *(uint8_t*)0x7fff00201ad3 = 0x0;
    *(uint8_t*)0x7fff00201ad2 = 0x0;
    *(uint8_t*)0x7fff00201ad1 = 0x0;
    *(uint128_t*)0x7fff00201ad0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201aef = 0x0;
    *(uint8_t*)0x7fff00201aee = 0x0;
    *(uint8_t*)0x7fff00201aed = 0x0;
    *(uint8_t*)0x7fff00201aec = 0x0;
    *(uint8_t*)0x7fff00201aeb = 0x0;
    *(uint8_t*)0x7fff00201aea = 0x0;
    *(uint8_t*)0x7fff00201ae9 = 0x0;
    *(uint8_t*)0x7fff00201ae8 = 0x0;
    *(uint8_t*)0x7fff00201ae7 = 0x0;
    *(uint8_t*)0x7fff00201ae6 = 0x0;
    *(uint8_t*)0x7fff00201ae5 = 0x0;
    *(uint8_t*)0x7fff00201ae4 = 0x0;
    *(uint8_t*)0x7fff00201ae3 = 0x0;
    *(uint8_t*)0x7fff00201ae2 = 0x0;
    *(uint8_t*)0x7fff00201ae1 = 0x0;
    *(uint128_t*)0x7fff00201ae0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t340;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201aff = 0x0;
    *(uint8_t*)0x7fff00201afe = 0x0;
    *(uint8_t*)0x7fff00201afd = 0x0;
    *(uint8_t*)0x7fff00201afc = 0x0;
    *(uint8_t*)0x7fff00201afb = 0x0;
    *(uint8_t*)0x7fff00201afa = 0x0;
    *(uint8_t*)0x7fff00201af9 = 0x0;
    *(uint8_t*)0x7fff00201af8 = 0x0;
    *(uint8_t*)0x7fff00201af7 = 0x0;
    *(uint8_t*)0x7fff00201af6 = 0x0;
    *(uint8_t*)0x7fff00201af5 = 0x0;
    *(uint8_t*)0x7fff00201af4 = 0x0;
    *(uint8_t*)0x7fff00201af3 = 0x0;
    *(uint8_t*)0x7fff00201af2 = 0x0;
    *(uint8_t*)0x7fff00201af1 = 0x0;
    *(uint128_t*)0x7fff00201af0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201b0f = 0x0;
    *(uint8_t*)0x7fff00201b0e = 0x0;
    *(uint8_t*)0x7fff00201b0d = 0x0;
    *(uint8_t*)0x7fff00201b0c = 0x0;
    *(uint8_t*)0x7fff00201b0b = 0x0;
    *(uint8_t*)0x7fff00201b0a = 0x0;
    *(uint8_t*)0x7fff00201b09 = 0x0;
    *(uint8_t*)0x7fff00201b08 = 0x0;
    *(uint8_t*)0x7fff00201b07 = 0x0;
    *(uint8_t*)0x7fff00201b06 = 0x0;
    *(uint8_t*)0x7fff00201b05 = 0x0;
    *(uint8_t*)0x7fff00201b04 = 0x0;
    *(uint8_t*)0x7fff00201b03 = 0x0;
    *(uint8_t*)0x7fff00201b02 = 0x0;
    *(uint8_t*)0x7fff00201b01 = 0x0;
    *(uint128_t*)0x7fff00201b00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201b1f = 0x0;
    *(uint8_t*)0x7fff00201b1e = 0x0;
    *(uint8_t*)0x7fff00201b1d = 0x0;
    *(uint8_t*)0x7fff00201b1c = 0x0;
    *(uint8_t*)0x7fff00201b1b = 0x0;
    *(uint8_t*)0x7fff00201b1a = 0x0;
    *(uint8_t*)0x7fff00201b19 = 0x0;
    *(uint8_t*)0x7fff00201b18 = 0x0;
    *(uint8_t*)0x7fff00201b17 = 0x0;
    *(uint8_t*)0x7fff00201b16 = 0x0;
    *(uint8_t*)0x7fff00201b15 = 0x0;
    *(uint8_t*)0x7fff00201b14 = 0x0;
    *(uint8_t*)0x7fff00201b13 = 0x0;
    *(uint8_t*)0x7fff00201b12 = 0x0;
    *(uint8_t*)0x7fff00201b11 = 0x0;
    *(uint128_t*)0x7fff00201b10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201b2f = 0x0;
    *(uint8_t*)0x7fff00201b2e = 0x0;
    *(uint8_t*)0x7fff00201b2d = 0x0;
    *(uint8_t*)0x7fff00201b2c = 0x0;
    *(uint8_t*)0x7fff00201b2b = 0x0;
    *(uint8_t*)0x7fff00201b2a = 0x0;
    *(uint8_t*)0x7fff00201b29 = 0x0;
    *(uint8_t*)0x7fff00201b28 = 0x0;
    *(uint8_t*)0x7fff00201b27 = 0x0;
    *(uint8_t*)0x7fff00201b26 = 0x0;
    *(uint8_t*)0x7fff00201b25 = 0x0;
    *(uint8_t*)0x7fff00201b24 = 0x0;
    *(uint8_t*)0x7fff00201b23 = 0x0;
    *(uint8_t*)0x7fff00201b22 = 0x0;
    *(uint8_t*)0x7fff00201b21 = 0x0;
    *(uint128_t*)0x7fff00201b20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201b3f = 0x0;
    *(uint8_t*)0x7fff00201b3e = 0x0;
    *(uint8_t*)0x7fff00201b3d = 0x0;
    *(uint8_t*)0x7fff00201b3c = 0x0;
    *(uint8_t*)0x7fff00201b3b = 0x0;
    *(uint8_t*)0x7fff00201b3a = 0x0;
    *(uint8_t*)0x7fff00201b39 = 0x0;
    *(uint8_t*)0x7fff00201b38 = 0x0;
    *(uint8_t*)0x7fff00201b37 = 0x0;
    *(uint8_t*)0x7fff00201b36 = 0x0;
    *(uint8_t*)0x7fff00201b35 = 0x0;
    *(uint8_t*)0x7fff00201b34 = 0x0;
    *(uint8_t*)0x7fff00201b33 = 0x0;
    *(uint8_t*)0x7fff00201b32 = 0x0;
    *(uint8_t*)0x7fff00201b31 = 0x0;
    *(uint128_t*)0x7fff00201b30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201b4f = 0x0;
    *(uint8_t*)0x7fff00201b4e = 0x0;
    *(uint8_t*)0x7fff00201b4d = 0x0;
    *(uint8_t*)0x7fff00201b4c = 0x0;
    *(uint8_t*)0x7fff00201b4b = 0x0;
    *(uint8_t*)0x7fff00201b4a = 0x0;
    *(uint8_t*)0x7fff00201b49 = 0x0;
    *(uint8_t*)0x7fff00201b48 = 0x0;
    *(uint8_t*)0x7fff00201b47 = 0x0;
    *(uint8_t*)0x7fff00201b46 = 0x0;
    *(uint8_t*)0x7fff00201b45 = 0x0;
    *(uint8_t*)0x7fff00201b44 = 0x0;
    *(uint8_t*)0x7fff00201b43 = 0x0;
    *(uint8_t*)0x7fff00201b42 = 0x0;
    *(uint8_t*)0x7fff00201b41 = 0x0;
    *(uint128_t*)0x7fff00201b40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201b5f = 0x0;
    *(uint8_t*)0x7fff00201b5e = 0x0;
    *(uint8_t*)0x7fff00201b5d = 0x0;
    *(uint8_t*)0x7fff00201b5c = 0x0;
    *(uint8_t*)0x7fff00201b5b = 0x0;
    *(uint8_t*)0x7fff00201b5a = 0x0;
    *(uint8_t*)0x7fff00201b59 = 0x0;
    *(uint8_t*)0x7fff00201b58 = 0x0;
    *(uint8_t*)0x7fff00201b57 = 0x0;
    *(uint8_t*)0x7fff00201b56 = 0x0;
    *(uint8_t*)0x7fff00201b55 = 0x0;
    *(uint8_t*)0x7fff00201b54 = 0x0;
    *(uint8_t*)0x7fff00201b53 = 0x0;
    *(uint8_t*)0x7fff00201b52 = 0x0;
    *(uint8_t*)0x7fff00201b51 = 0x0;
    *(uint128_t*)0x7fff00201b50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201b6f = 0x0;
    *(uint8_t*)0x7fff00201b6e = 0x0;
    *(uint8_t*)0x7fff00201b6d = 0x0;
    *(uint8_t*)0x7fff00201b6c = 0x0;
    *(uint8_t*)0x7fff00201b6b = 0x0;
    *(uint8_t*)0x7fff00201b6a = 0x0;
    *(uint8_t*)0x7fff00201b69 = 0x0;
    *(uint8_t*)0x7fff00201b68 = 0x0;
    *(uint8_t*)0x7fff00201b67 = 0x0;
    *(uint8_t*)0x7fff00201b66 = 0x0;
    *(uint8_t*)0x7fff00201b65 = 0x0;
    *(uint8_t*)0x7fff00201b64 = 0x0;
    *(uint8_t*)0x7fff00201b63 = 0x0;
    *(uint8_t*)0x7fff00201b62 = 0x0;
    *(uint8_t*)0x7fff00201b61 = 0x0;
    *(uint128_t*)0x7fff00201b60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t341;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201b7f = 0x0;
    *(uint8_t*)0x7fff00201b7e = 0x0;
    *(uint8_t*)0x7fff00201b7d = 0x0;
    *(uint8_t*)0x7fff00201b7c = 0x0;
    *(uint8_t*)0x7fff00201b7b = 0x0;
    *(uint8_t*)0x7fff00201b7a = 0x0;
    *(uint8_t*)0x7fff00201b79 = 0x0;
    *(uint8_t*)0x7fff00201b78 = 0x0;
    *(uint8_t*)0x7fff00201b77 = 0x0;
    *(uint8_t*)0x7fff00201b76 = 0x0;
    *(uint8_t*)0x7fff00201b75 = 0x0;
    *(uint8_t*)0x7fff00201b74 = 0x0;
    *(uint8_t*)0x7fff00201b73 = 0x0;
    *(uint8_t*)0x7fff00201b72 = 0x0;
    *(uint8_t*)0x7fff00201b71 = 0x0;
    *(uint128_t*)0x7fff00201b70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201b8f = 0x0;
    *(uint8_t*)0x7fff00201b8e = 0x0;
    *(uint8_t*)0x7fff00201b8d = 0x0;
    *(uint8_t*)0x7fff00201b8c = 0x0;
    *(uint8_t*)0x7fff00201b8b = 0x0;
    *(uint8_t*)0x7fff00201b8a = 0x0;
    *(uint8_t*)0x7fff00201b89 = 0x0;
    *(uint8_t*)0x7fff00201b88 = 0x0;
    *(uint8_t*)0x7fff00201b87 = 0x0;
    *(uint8_t*)0x7fff00201b86 = 0x0;
    *(uint8_t*)0x7fff00201b85 = 0x0;
    *(uint8_t*)0x7fff00201b84 = 0x0;
    *(uint8_t*)0x7fff00201b83 = 0x0;
    *(uint8_t*)0x7fff00201b82 = 0x0;
    *(uint8_t*)0x7fff00201b81 = 0x0;
    *(uint128_t*)0x7fff00201b80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201b9f = 0x0;
    *(uint8_t*)0x7fff00201b9e = 0x0;
    *(uint8_t*)0x7fff00201b9d = 0x0;
    *(uint8_t*)0x7fff00201b9c = 0x0;
    *(uint8_t*)0x7fff00201b9b = 0x0;
    *(uint8_t*)0x7fff00201b9a = 0x0;
    *(uint8_t*)0x7fff00201b99 = 0x0;
    *(uint8_t*)0x7fff00201b98 = 0x0;
    *(uint8_t*)0x7fff00201b97 = 0x0;
    *(uint8_t*)0x7fff00201b96 = 0x0;
    *(uint8_t*)0x7fff00201b95 = 0x0;
    *(uint8_t*)0x7fff00201b94 = 0x0;
    *(uint8_t*)0x7fff00201b93 = 0x0;
    *(uint8_t*)0x7fff00201b92 = 0x0;
    *(uint8_t*)0x7fff00201b91 = 0x0;
    *(uint128_t*)0x7fff00201b90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201baf = 0x0;
    *(uint8_t*)0x7fff00201bae = 0x0;
    *(uint8_t*)0x7fff00201bad = 0x0;
    *(uint8_t*)0x7fff00201bac = 0x0;
    *(uint8_t*)0x7fff00201bab = 0x0;
    *(uint8_t*)0x7fff00201baa = 0x0;
    *(uint8_t*)0x7fff00201ba9 = 0x0;
    *(uint8_t*)0x7fff00201ba8 = 0x0;
    *(uint8_t*)0x7fff00201ba7 = 0x0;
    *(uint8_t*)0x7fff00201ba6 = 0x0;
    *(uint8_t*)0x7fff00201ba5 = 0x0;
    *(uint8_t*)0x7fff00201ba4 = 0x0;
    *(uint8_t*)0x7fff00201ba3 = 0x0;
    *(uint8_t*)0x7fff00201ba2 = 0x0;
    *(uint8_t*)0x7fff00201ba1 = 0x0;
    *(uint128_t*)0x7fff00201ba0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201bbf = 0x0;
    *(uint8_t*)0x7fff00201bbe = 0x0;
    *(uint8_t*)0x7fff00201bbd = 0x0;
    *(uint8_t*)0x7fff00201bbc = 0x0;
    *(uint8_t*)0x7fff00201bbb = 0x0;
    *(uint8_t*)0x7fff00201bba = 0x0;
    *(uint8_t*)0x7fff00201bb9 = 0x0;
    *(uint8_t*)0x7fff00201bb8 = 0x0;
    *(uint8_t*)0x7fff00201bb7 = 0x0;
    *(uint8_t*)0x7fff00201bb6 = 0x0;
    *(uint8_t*)0x7fff00201bb5 = 0x0;
    *(uint8_t*)0x7fff00201bb4 = 0x0;
    *(uint8_t*)0x7fff00201bb3 = 0x0;
    *(uint8_t*)0x7fff00201bb2 = 0x0;
    *(uint8_t*)0x7fff00201bb1 = 0x0;
    *(uint128_t*)0x7fff00201bb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201bcf = 0x0;
    *(uint8_t*)0x7fff00201bce = 0x0;
    *(uint8_t*)0x7fff00201bcd = 0x0;
    *(uint8_t*)0x7fff00201bcc = 0x0;
    *(uint8_t*)0x7fff00201bcb = 0x0;
    *(uint8_t*)0x7fff00201bca = 0x0;
    *(uint8_t*)0x7fff00201bc9 = 0x0;
    *(uint8_t*)0x7fff00201bc8 = 0x0;
    *(uint8_t*)0x7fff00201bc7 = 0x0;
    *(uint8_t*)0x7fff00201bc6 = 0x0;
    *(uint8_t*)0x7fff00201bc5 = 0x0;
    *(uint8_t*)0x7fff00201bc4 = 0x0;
    *(uint8_t*)0x7fff00201bc3 = 0x0;
    *(uint8_t*)0x7fff00201bc2 = 0x0;
    *(uint8_t*)0x7fff00201bc1 = 0x0;
    *(uint128_t*)0x7fff00201bc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201bdf = 0x0;
    *(uint8_t*)0x7fff00201bde = 0x0;
    *(uint8_t*)0x7fff00201bdd = 0x0;
    *(uint8_t*)0x7fff00201bdc = 0x0;
    *(uint8_t*)0x7fff00201bdb = 0x0;
    *(uint8_t*)0x7fff00201bda = 0x0;
    *(uint8_t*)0x7fff00201bd9 = 0x0;
    *(uint8_t*)0x7fff00201bd8 = 0x0;
    *(uint8_t*)0x7fff00201bd7 = 0x0;
    *(uint8_t*)0x7fff00201bd6 = 0x0;
    *(uint8_t*)0x7fff00201bd5 = 0x0;
    *(uint8_t*)0x7fff00201bd4 = 0x0;
    *(uint8_t*)0x7fff00201bd3 = 0x0;
    *(uint8_t*)0x7fff00201bd2 = 0x0;
    *(uint8_t*)0x7fff00201bd1 = 0x0;
    *(uint128_t*)0x7fff00201bd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201bef = 0x0;
    *(uint8_t*)0x7fff00201bee = 0x0;
    *(uint8_t*)0x7fff00201bed = 0x0;
    *(uint8_t*)0x7fff00201bec = 0x0;
    *(uint8_t*)0x7fff00201beb = 0x0;
    *(uint8_t*)0x7fff00201bea = 0x0;
    *(uint8_t*)0x7fff00201be9 = 0x0;
    *(uint8_t*)0x7fff00201be8 = 0x0;
    *(uint8_t*)0x7fff00201be7 = 0x0;
    *(uint8_t*)0x7fff00201be6 = 0x0;
    *(uint8_t*)0x7fff00201be5 = 0x0;
    *(uint8_t*)0x7fff00201be4 = 0x0;
    *(uint8_t*)0x7fff00201be3 = 0x0;
    *(uint8_t*)0x7fff00201be2 = 0x0;
    *(uint8_t*)0x7fff00201be1 = 0x0;
    *(uint128_t*)0x7fff00201be0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t342;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201bff = 0x0;
    *(uint8_t*)0x7fff00201bfe = 0x0;
    *(uint8_t*)0x7fff00201bfd = 0x0;
    *(uint8_t*)0x7fff00201bfc = 0x0;
    *(uint8_t*)0x7fff00201bfb = 0x0;
    *(uint8_t*)0x7fff00201bfa = 0x0;
    *(uint8_t*)0x7fff00201bf9 = 0x0;
    *(uint8_t*)0x7fff00201bf8 = 0x0;
    *(uint8_t*)0x7fff00201bf7 = 0x0;
    *(uint8_t*)0x7fff00201bf6 = 0x0;
    *(uint8_t*)0x7fff00201bf5 = 0x0;
    *(uint8_t*)0x7fff00201bf4 = 0x0;
    *(uint8_t*)0x7fff00201bf3 = 0x0;
    *(uint8_t*)0x7fff00201bf2 = 0x0;
    *(uint8_t*)0x7fff00201bf1 = 0x0;
    *(uint128_t*)0x7fff00201bf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201c0f = 0x0;
    *(uint8_t*)0x7fff00201c0e = 0x0;
    *(uint8_t*)0x7fff00201c0d = 0x0;
    *(uint8_t*)0x7fff00201c0c = 0x0;
    *(uint8_t*)0x7fff00201c0b = 0x0;
    *(uint8_t*)0x7fff00201c0a = 0x0;
    *(uint8_t*)0x7fff00201c09 = 0x0;
    *(uint8_t*)0x7fff00201c08 = 0x0;
    *(uint8_t*)0x7fff00201c07 = 0x0;
    *(uint8_t*)0x7fff00201c06 = 0x0;
    *(uint8_t*)0x7fff00201c05 = 0x0;
    *(uint8_t*)0x7fff00201c04 = 0x0;
    *(uint8_t*)0x7fff00201c03 = 0x0;
    *(uint8_t*)0x7fff00201c02 = 0x0;
    *(uint8_t*)0x7fff00201c01 = 0x0;
    *(uint128_t*)0x7fff00201c00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201c1f = 0x0;
    *(uint8_t*)0x7fff00201c1e = 0x0;
    *(uint8_t*)0x7fff00201c1d = 0x0;
    *(uint8_t*)0x7fff00201c1c = 0x0;
    *(uint8_t*)0x7fff00201c1b = 0x0;
    *(uint8_t*)0x7fff00201c1a = 0x0;
    *(uint8_t*)0x7fff00201c19 = 0x0;
    *(uint8_t*)0x7fff00201c18 = 0x0;
    *(uint8_t*)0x7fff00201c17 = 0x0;
    *(uint8_t*)0x7fff00201c16 = 0x0;
    *(uint8_t*)0x7fff00201c15 = 0x0;
    *(uint8_t*)0x7fff00201c14 = 0x0;
    *(uint8_t*)0x7fff00201c13 = 0x0;
    *(uint8_t*)0x7fff00201c12 = 0x0;
    *(uint8_t*)0x7fff00201c11 = 0x0;
    *(uint128_t*)0x7fff00201c10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201c2f = 0x0;
    *(uint8_t*)0x7fff00201c2e = 0x0;
    *(uint8_t*)0x7fff00201c2d = 0x0;
    *(uint8_t*)0x7fff00201c2c = 0x0;
    *(uint8_t*)0x7fff00201c2b = 0x0;
    *(uint8_t*)0x7fff00201c2a = 0x0;
    *(uint8_t*)0x7fff00201c29 = 0x0;
    *(uint8_t*)0x7fff00201c28 = 0x0;
    *(uint8_t*)0x7fff00201c27 = 0x0;
    *(uint8_t*)0x7fff00201c26 = 0x0;
    *(uint8_t*)0x7fff00201c25 = 0x0;
    *(uint8_t*)0x7fff00201c24 = 0x0;
    *(uint8_t*)0x7fff00201c23 = 0x0;
    *(uint8_t*)0x7fff00201c22 = 0x0;
    *(uint8_t*)0x7fff00201c21 = 0x0;
    *(uint128_t*)0x7fff00201c20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201c3f = 0x0;
    *(uint8_t*)0x7fff00201c3e = 0x0;
    *(uint8_t*)0x7fff00201c3d = 0x0;
    *(uint8_t*)0x7fff00201c3c = 0x0;
    *(uint8_t*)0x7fff00201c3b = 0x0;
    *(uint8_t*)0x7fff00201c3a = 0x0;
    *(uint8_t*)0x7fff00201c39 = 0x0;
    *(uint8_t*)0x7fff00201c38 = 0x0;
    *(uint8_t*)0x7fff00201c37 = 0x0;
    *(uint8_t*)0x7fff00201c36 = 0x0;
    *(uint8_t*)0x7fff00201c35 = 0x0;
    *(uint8_t*)0x7fff00201c34 = 0x0;
    *(uint8_t*)0x7fff00201c33 = 0x0;
    *(uint8_t*)0x7fff00201c32 = 0x0;
    *(uint8_t*)0x7fff00201c31 = 0x0;
    *(uint128_t*)0x7fff00201c30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201c4f = 0x0;
    *(uint8_t*)0x7fff00201c4e = 0x0;
    *(uint8_t*)0x7fff00201c4d = 0x0;
    *(uint8_t*)0x7fff00201c4c = 0x0;
    *(uint8_t*)0x7fff00201c4b = 0x0;
    *(uint8_t*)0x7fff00201c4a = 0x0;
    *(uint8_t*)0x7fff00201c49 = 0x0;
    *(uint8_t*)0x7fff00201c48 = 0x0;
    *(uint8_t*)0x7fff00201c47 = 0x0;
    *(uint8_t*)0x7fff00201c46 = 0x0;
    *(uint8_t*)0x7fff00201c45 = 0x0;
    *(uint8_t*)0x7fff00201c44 = 0x0;
    *(uint8_t*)0x7fff00201c43 = 0x0;
    *(uint8_t*)0x7fff00201c42 = 0x0;
    *(uint8_t*)0x7fff00201c41 = 0x0;
    *(uint128_t*)0x7fff00201c40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201c5f = 0x0;
    *(uint8_t*)0x7fff00201c5e = 0x0;
    *(uint8_t*)0x7fff00201c5d = 0x0;
    *(uint8_t*)0x7fff00201c5c = 0x0;
    *(uint8_t*)0x7fff00201c5b = 0x0;
    *(uint8_t*)0x7fff00201c5a = 0x0;
    *(uint8_t*)0x7fff00201c59 = 0x0;
    *(uint8_t*)0x7fff00201c58 = 0x0;
    *(uint8_t*)0x7fff00201c57 = 0x0;
    *(uint8_t*)0x7fff00201c56 = 0x0;
    *(uint8_t*)0x7fff00201c55 = 0x0;
    *(uint8_t*)0x7fff00201c54 = 0x0;
    *(uint8_t*)0x7fff00201c53 = 0x0;
    *(uint8_t*)0x7fff00201c52 = 0x0;
    *(uint8_t*)0x7fff00201c51 = 0x0;
    *(uint128_t*)0x7fff00201c50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201c6f = 0x0;
    *(uint8_t*)0x7fff00201c6e = 0x0;
    *(uint8_t*)0x7fff00201c6d = 0x0;
    *(uint8_t*)0x7fff00201c6c = 0x0;
    *(uint8_t*)0x7fff00201c6b = 0x0;
    *(uint8_t*)0x7fff00201c6a = 0x0;
    *(uint8_t*)0x7fff00201c69 = 0x0;
    *(uint8_t*)0x7fff00201c68 = 0x0;
    *(uint8_t*)0x7fff00201c67 = 0x0;
    *(uint8_t*)0x7fff00201c66 = 0x0;
    *(uint8_t*)0x7fff00201c65 = 0x0;
    *(uint8_t*)0x7fff00201c64 = 0x0;
    *(uint8_t*)0x7fff00201c63 = 0x0;
    *(uint8_t*)0x7fff00201c62 = 0x0;
    *(uint8_t*)0x7fff00201c61 = 0x0;
    *(uint128_t*)0x7fff00201c60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t343;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201c7f = 0x0;
    *(uint8_t*)0x7fff00201c7e = 0x0;
    *(uint8_t*)0x7fff00201c7d = 0x0;
    *(uint8_t*)0x7fff00201c7c = 0x0;
    *(uint8_t*)0x7fff00201c7b = 0x0;
    *(uint8_t*)0x7fff00201c7a = 0x0;
    *(uint8_t*)0x7fff00201c79 = 0x0;
    *(uint8_t*)0x7fff00201c78 = 0x0;
    *(uint8_t*)0x7fff00201c77 = 0x0;
    *(uint8_t*)0x7fff00201c76 = 0x0;
    *(uint8_t*)0x7fff00201c75 = 0x0;
    *(uint8_t*)0x7fff00201c74 = 0x0;
    *(uint8_t*)0x7fff00201c73 = 0x0;
    *(uint8_t*)0x7fff00201c72 = 0x0;
    *(uint8_t*)0x7fff00201c71 = 0x0;
    *(uint128_t*)0x7fff00201c70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201c8f = 0x0;
    *(uint8_t*)0x7fff00201c8e = 0x0;
    *(uint8_t*)0x7fff00201c8d = 0x0;
    *(uint8_t*)0x7fff00201c8c = 0x0;
    *(uint8_t*)0x7fff00201c8b = 0x0;
    *(uint8_t*)0x7fff00201c8a = 0x0;
    *(uint8_t*)0x7fff00201c89 = 0x0;
    *(uint8_t*)0x7fff00201c88 = 0x0;
    *(uint8_t*)0x7fff00201c87 = 0x0;
    *(uint8_t*)0x7fff00201c86 = 0x0;
    *(uint8_t*)0x7fff00201c85 = 0x0;
    *(uint8_t*)0x7fff00201c84 = 0x0;
    *(uint8_t*)0x7fff00201c83 = 0x0;
    *(uint8_t*)0x7fff00201c82 = 0x0;
    *(uint8_t*)0x7fff00201c81 = 0x0;
    *(uint128_t*)0x7fff00201c80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201c9f = 0x0;
    *(uint8_t*)0x7fff00201c9e = 0x0;
    *(uint8_t*)0x7fff00201c9d = 0x0;
    *(uint8_t*)0x7fff00201c9c = 0x0;
    *(uint8_t*)0x7fff00201c9b = 0x0;
    *(uint8_t*)0x7fff00201c9a = 0x0;
    *(uint8_t*)0x7fff00201c99 = 0x0;
    *(uint8_t*)0x7fff00201c98 = 0x0;
    *(uint8_t*)0x7fff00201c97 = 0x0;
    *(uint8_t*)0x7fff00201c96 = 0x0;
    *(uint8_t*)0x7fff00201c95 = 0x0;
    *(uint8_t*)0x7fff00201c94 = 0x0;
    *(uint8_t*)0x7fff00201c93 = 0x0;
    *(uint8_t*)0x7fff00201c92 = 0x0;
    *(uint8_t*)0x7fff00201c91 = 0x0;
    *(uint128_t*)0x7fff00201c90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201caf = 0x0;
    *(uint8_t*)0x7fff00201cae = 0x0;
    *(uint8_t*)0x7fff00201cad = 0x0;
    *(uint8_t*)0x7fff00201cac = 0x0;
    *(uint8_t*)0x7fff00201cab = 0x0;
    *(uint8_t*)0x7fff00201caa = 0x0;
    *(uint8_t*)0x7fff00201ca9 = 0x0;
    *(uint8_t*)0x7fff00201ca8 = 0x0;
    *(uint8_t*)0x7fff00201ca7 = 0x0;
    *(uint8_t*)0x7fff00201ca6 = 0x0;
    *(uint8_t*)0x7fff00201ca5 = 0x0;
    *(uint8_t*)0x7fff00201ca4 = 0x0;
    *(uint8_t*)0x7fff00201ca3 = 0x0;
    *(uint8_t*)0x7fff00201ca2 = 0x0;
    *(uint8_t*)0x7fff00201ca1 = 0x0;
    *(uint128_t*)0x7fff00201ca0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201cbf = 0x0;
    *(uint8_t*)0x7fff00201cbe = 0x0;
    *(uint8_t*)0x7fff00201cbd = 0x0;
    *(uint8_t*)0x7fff00201cbc = 0x0;
    *(uint8_t*)0x7fff00201cbb = 0x0;
    *(uint8_t*)0x7fff00201cba = 0x0;
    *(uint8_t*)0x7fff00201cb9 = 0x0;
    *(uint8_t*)0x7fff00201cb8 = 0x0;
    *(uint8_t*)0x7fff00201cb7 = 0x0;
    *(uint8_t*)0x7fff00201cb6 = 0x0;
    *(uint8_t*)0x7fff00201cb5 = 0x0;
    *(uint8_t*)0x7fff00201cb4 = 0x0;
    *(uint8_t*)0x7fff00201cb3 = 0x0;
    *(uint8_t*)0x7fff00201cb2 = 0x0;
    *(uint8_t*)0x7fff00201cb1 = 0x0;
    *(uint128_t*)0x7fff00201cb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201ccf = 0x0;
    *(uint8_t*)0x7fff00201cce = 0x0;
    *(uint8_t*)0x7fff00201ccd = 0x0;
    *(uint8_t*)0x7fff00201ccc = 0x0;
    *(uint8_t*)0x7fff00201ccb = 0x0;
    *(uint8_t*)0x7fff00201cca = 0x0;
    *(uint8_t*)0x7fff00201cc9 = 0x0;
    *(uint8_t*)0x7fff00201cc8 = 0x0;
    *(uint8_t*)0x7fff00201cc7 = 0x0;
    *(uint8_t*)0x7fff00201cc6 = 0x0;
    *(uint8_t*)0x7fff00201cc5 = 0x0;
    *(uint8_t*)0x7fff00201cc4 = 0x0;
    *(uint8_t*)0x7fff00201cc3 = 0x0;
    *(uint8_t*)0x7fff00201cc2 = 0x0;
    *(uint8_t*)0x7fff00201cc1 = 0x0;
    *(uint128_t*)0x7fff00201cc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201cdf = 0x0;
    *(uint8_t*)0x7fff00201cde = 0x0;
    *(uint8_t*)0x7fff00201cdd = 0x0;
    *(uint8_t*)0x7fff00201cdc = 0x0;
    *(uint8_t*)0x7fff00201cdb = 0x0;
    *(uint8_t*)0x7fff00201cda = 0x0;
    *(uint8_t*)0x7fff00201cd9 = 0x0;
    *(uint8_t*)0x7fff00201cd8 = 0x0;
    *(uint8_t*)0x7fff00201cd7 = 0x0;
    *(uint8_t*)0x7fff00201cd6 = 0x0;
    *(uint8_t*)0x7fff00201cd5 = 0x0;
    *(uint8_t*)0x7fff00201cd4 = 0x0;
    *(uint8_t*)0x7fff00201cd3 = 0x0;
    *(uint8_t*)0x7fff00201cd2 = 0x0;
    *(uint8_t*)0x7fff00201cd1 = 0x0;
    *(uint128_t*)0x7fff00201cd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201cef = 0x0;
    *(uint8_t*)0x7fff00201cee = 0x0;
    *(uint8_t*)0x7fff00201ced = 0x0;
    *(uint8_t*)0x7fff00201cec = 0x0;
    *(uint8_t*)0x7fff00201ceb = 0x0;
    *(uint8_t*)0x7fff00201cea = 0x0;
    *(uint8_t*)0x7fff00201ce9 = 0x0;
    *(uint8_t*)0x7fff00201ce8 = 0x0;
    *(uint8_t*)0x7fff00201ce7 = 0x0;
    *(uint8_t*)0x7fff00201ce6 = 0x0;
    *(uint8_t*)0x7fff00201ce5 = 0x0;
    *(uint8_t*)0x7fff00201ce4 = 0x0;
    *(uint8_t*)0x7fff00201ce3 = 0x0;
    *(uint8_t*)0x7fff00201ce2 = 0x0;
    *(uint8_t*)0x7fff00201ce1 = 0x0;
    *(uint128_t*)0x7fff00201ce0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t344;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201cff = 0x0;
    *(uint8_t*)0x7fff00201cfe = 0x0;
    *(uint8_t*)0x7fff00201cfd = 0x0;
    *(uint8_t*)0x7fff00201cfc = 0x0;
    *(uint8_t*)0x7fff00201cfb = 0x0;
    *(uint8_t*)0x7fff00201cfa = 0x0;
    *(uint8_t*)0x7fff00201cf9 = 0x0;
    *(uint8_t*)0x7fff00201cf8 = 0x0;
    *(uint8_t*)0x7fff00201cf7 = 0x0;
    *(uint8_t*)0x7fff00201cf6 = 0x0;
    *(uint8_t*)0x7fff00201cf5 = 0x0;
    *(uint8_t*)0x7fff00201cf4 = 0x0;
    *(uint8_t*)0x7fff00201cf3 = 0x0;
    *(uint8_t*)0x7fff00201cf2 = 0x0;
    *(uint8_t*)0x7fff00201cf1 = 0x0;
    *(uint128_t*)0x7fff00201cf0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201d0f = 0x0;
    *(uint8_t*)0x7fff00201d0e = 0x0;
    *(uint8_t*)0x7fff00201d0d = 0x0;
    *(uint8_t*)0x7fff00201d0c = 0x0;
    *(uint8_t*)0x7fff00201d0b = 0x0;
    *(uint8_t*)0x7fff00201d0a = 0x0;
    *(uint8_t*)0x7fff00201d09 = 0x0;
    *(uint8_t*)0x7fff00201d08 = 0x0;
    *(uint8_t*)0x7fff00201d07 = 0x0;
    *(uint8_t*)0x7fff00201d06 = 0x0;
    *(uint8_t*)0x7fff00201d05 = 0x0;
    *(uint8_t*)0x7fff00201d04 = 0x0;
    *(uint8_t*)0x7fff00201d03 = 0x0;
    *(uint8_t*)0x7fff00201d02 = 0x0;
    *(uint8_t*)0x7fff00201d01 = 0x0;
    *(uint128_t*)0x7fff00201d00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201d1f = 0x0;
    *(uint8_t*)0x7fff00201d1e = 0x0;
    *(uint8_t*)0x7fff00201d1d = 0x0;
    *(uint8_t*)0x7fff00201d1c = 0x0;
    *(uint8_t*)0x7fff00201d1b = 0x0;
    *(uint8_t*)0x7fff00201d1a = 0x0;
    *(uint8_t*)0x7fff00201d19 = 0x0;
    *(uint8_t*)0x7fff00201d18 = 0x0;
    *(uint8_t*)0x7fff00201d17 = 0x0;
    *(uint8_t*)0x7fff00201d16 = 0x0;
    *(uint8_t*)0x7fff00201d15 = 0x0;
    *(uint8_t*)0x7fff00201d14 = 0x0;
    *(uint8_t*)0x7fff00201d13 = 0x0;
    *(uint8_t*)0x7fff00201d12 = 0x0;
    *(uint8_t*)0x7fff00201d11 = 0x0;
    *(uint128_t*)0x7fff00201d10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201d2f = 0x0;
    *(uint8_t*)0x7fff00201d2e = 0x0;
    *(uint8_t*)0x7fff00201d2d = 0x0;
    *(uint8_t*)0x7fff00201d2c = 0x0;
    *(uint8_t*)0x7fff00201d2b = 0x0;
    *(uint8_t*)0x7fff00201d2a = 0x0;
    *(uint8_t*)0x7fff00201d29 = 0x0;
    *(uint8_t*)0x7fff00201d28 = 0x0;
    *(uint8_t*)0x7fff00201d27 = 0x0;
    *(uint8_t*)0x7fff00201d26 = 0x0;
    *(uint8_t*)0x7fff00201d25 = 0x0;
    *(uint8_t*)0x7fff00201d24 = 0x0;
    *(uint8_t*)0x7fff00201d23 = 0x0;
    *(uint8_t*)0x7fff00201d22 = 0x0;
    *(uint8_t*)0x7fff00201d21 = 0x0;
    *(uint128_t*)0x7fff00201d20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201d3f = 0x0;
    *(uint8_t*)0x7fff00201d3e = 0x0;
    *(uint8_t*)0x7fff00201d3d = 0x0;
    *(uint8_t*)0x7fff00201d3c = 0x0;
    *(uint8_t*)0x7fff00201d3b = 0x0;
    *(uint8_t*)0x7fff00201d3a = 0x0;
    *(uint8_t*)0x7fff00201d39 = 0x0;
    *(uint8_t*)0x7fff00201d38 = 0x0;
    *(uint8_t*)0x7fff00201d37 = 0x0;
    *(uint8_t*)0x7fff00201d36 = 0x0;
    *(uint8_t*)0x7fff00201d35 = 0x0;
    *(uint8_t*)0x7fff00201d34 = 0x0;
    *(uint8_t*)0x7fff00201d33 = 0x0;
    *(uint8_t*)0x7fff00201d32 = 0x0;
    *(uint8_t*)0x7fff00201d31 = 0x0;
    *(uint128_t*)0x7fff00201d30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201d4f = 0x0;
    *(uint8_t*)0x7fff00201d4e = 0x0;
    *(uint8_t*)0x7fff00201d4d = 0x0;
    *(uint8_t*)0x7fff00201d4c = 0x0;
    *(uint8_t*)0x7fff00201d4b = 0x0;
    *(uint8_t*)0x7fff00201d4a = 0x0;
    *(uint8_t*)0x7fff00201d49 = 0x0;
    *(uint8_t*)0x7fff00201d48 = 0x0;
    *(uint8_t*)0x7fff00201d47 = 0x0;
    *(uint8_t*)0x7fff00201d46 = 0x0;
    *(uint8_t*)0x7fff00201d45 = 0x0;
    *(uint8_t*)0x7fff00201d44 = 0x0;
    *(uint8_t*)0x7fff00201d43 = 0x0;
    *(uint8_t*)0x7fff00201d42 = 0x0;
    *(uint8_t*)0x7fff00201d41 = 0x0;
    *(uint128_t*)0x7fff00201d40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201d5f = 0x0;
    *(uint8_t*)0x7fff00201d5e = 0x0;
    *(uint8_t*)0x7fff00201d5d = 0x0;
    *(uint8_t*)0x7fff00201d5c = 0x0;
    *(uint8_t*)0x7fff00201d5b = 0x0;
    *(uint8_t*)0x7fff00201d5a = 0x0;
    *(uint8_t*)0x7fff00201d59 = 0x0;
    *(uint8_t*)0x7fff00201d58 = 0x0;
    *(uint8_t*)0x7fff00201d57 = 0x0;
    *(uint8_t*)0x7fff00201d56 = 0x0;
    *(uint8_t*)0x7fff00201d55 = 0x0;
    *(uint8_t*)0x7fff00201d54 = 0x0;
    *(uint8_t*)0x7fff00201d53 = 0x0;
    *(uint8_t*)0x7fff00201d52 = 0x0;
    *(uint8_t*)0x7fff00201d51 = 0x0;
    *(uint128_t*)0x7fff00201d50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201d6f = 0x0;
    *(uint8_t*)0x7fff00201d6e = 0x0;
    *(uint8_t*)0x7fff00201d6d = 0x0;
    *(uint8_t*)0x7fff00201d6c = 0x0;
    *(uint8_t*)0x7fff00201d6b = 0x0;
    *(uint8_t*)0x7fff00201d6a = 0x0;
    *(uint8_t*)0x7fff00201d69 = 0x0;
    *(uint8_t*)0x7fff00201d68 = 0x0;
    *(uint8_t*)0x7fff00201d67 = 0x0;
    *(uint8_t*)0x7fff00201d66 = 0x0;
    *(uint8_t*)0x7fff00201d65 = 0x0;
    *(uint8_t*)0x7fff00201d64 = 0x0;
    *(uint8_t*)0x7fff00201d63 = 0x0;
    *(uint8_t*)0x7fff00201d62 = 0x0;
    *(uint8_t*)0x7fff00201d61 = 0x0;
    *(uint128_t*)0x7fff00201d60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t345;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201d7f = 0x0;
    *(uint8_t*)0x7fff00201d7e = 0x0;
    *(uint8_t*)0x7fff00201d7d = 0x0;
    *(uint8_t*)0x7fff00201d7c = 0x0;
    *(uint8_t*)0x7fff00201d7b = 0x0;
    *(uint8_t*)0x7fff00201d7a = 0x0;
    *(uint8_t*)0x7fff00201d79 = 0x0;
    *(uint8_t*)0x7fff00201d78 = 0x0;
    *(uint8_t*)0x7fff00201d77 = 0x0;
    *(uint8_t*)0x7fff00201d76 = 0x0;
    *(uint8_t*)0x7fff00201d75 = 0x0;
    *(uint8_t*)0x7fff00201d74 = 0x0;
    *(uint8_t*)0x7fff00201d73 = 0x0;
    *(uint8_t*)0x7fff00201d72 = 0x0;
    *(uint8_t*)0x7fff00201d71 = 0x0;
    *(uint128_t*)0x7fff00201d70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201d8f = 0x0;
    *(uint8_t*)0x7fff00201d8e = 0x0;
    *(uint8_t*)0x7fff00201d8d = 0x0;
    *(uint8_t*)0x7fff00201d8c = 0x0;
    *(uint8_t*)0x7fff00201d8b = 0x0;
    *(uint8_t*)0x7fff00201d8a = 0x0;
    *(uint8_t*)0x7fff00201d89 = 0x0;
    *(uint8_t*)0x7fff00201d88 = 0x0;
    *(uint8_t*)0x7fff00201d87 = 0x0;
    *(uint8_t*)0x7fff00201d86 = 0x0;
    *(uint8_t*)0x7fff00201d85 = 0x0;
    *(uint8_t*)0x7fff00201d84 = 0x0;
    *(uint8_t*)0x7fff00201d83 = 0x0;
    *(uint8_t*)0x7fff00201d82 = 0x0;
    *(uint8_t*)0x7fff00201d81 = 0x0;
    *(uint128_t*)0x7fff00201d80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201d9f = 0x0;
    *(uint8_t*)0x7fff00201d9e = 0x0;
    *(uint8_t*)0x7fff00201d9d = 0x0;
    *(uint8_t*)0x7fff00201d9c = 0x0;
    *(uint8_t*)0x7fff00201d9b = 0x0;
    *(uint8_t*)0x7fff00201d9a = 0x0;
    *(uint8_t*)0x7fff00201d99 = 0x0;
    *(uint8_t*)0x7fff00201d98 = 0x0;
    *(uint8_t*)0x7fff00201d97 = 0x0;
    *(uint8_t*)0x7fff00201d96 = 0x0;
    *(uint8_t*)0x7fff00201d95 = 0x0;
    *(uint8_t*)0x7fff00201d94 = 0x0;
    *(uint8_t*)0x7fff00201d93 = 0x0;
    *(uint8_t*)0x7fff00201d92 = 0x0;
    *(uint8_t*)0x7fff00201d91 = 0x0;
    *(uint128_t*)0x7fff00201d90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201daf = 0x0;
    *(uint8_t*)0x7fff00201dae = 0x0;
    *(uint8_t*)0x7fff00201dad = 0x0;
    *(uint8_t*)0x7fff00201dac = 0x0;
    *(uint8_t*)0x7fff00201dab = 0x0;
    *(uint8_t*)0x7fff00201daa = 0x0;
    *(uint8_t*)0x7fff00201da9 = 0x0;
    *(uint8_t*)0x7fff00201da8 = 0x0;
    *(uint8_t*)0x7fff00201da7 = 0x0;
    *(uint8_t*)0x7fff00201da6 = 0x0;
    *(uint8_t*)0x7fff00201da5 = 0x0;
    *(uint8_t*)0x7fff00201da4 = 0x0;
    *(uint8_t*)0x7fff00201da3 = 0x0;
    *(uint8_t*)0x7fff00201da2 = 0x0;
    *(uint8_t*)0x7fff00201da1 = 0x0;
    *(uint128_t*)0x7fff00201da0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201dbf = 0x0;
    *(uint8_t*)0x7fff00201dbe = 0x0;
    *(uint8_t*)0x7fff00201dbd = 0x0;
    *(uint8_t*)0x7fff00201dbc = 0x0;
    *(uint8_t*)0x7fff00201dbb = 0x0;
    *(uint8_t*)0x7fff00201dba = 0x0;
    *(uint8_t*)0x7fff00201db9 = 0x0;
    *(uint8_t*)0x7fff00201db8 = 0x0;
    *(uint8_t*)0x7fff00201db7 = 0x0;
    *(uint8_t*)0x7fff00201db6 = 0x0;
    *(uint8_t*)0x7fff00201db5 = 0x0;
    *(uint8_t*)0x7fff00201db4 = 0x0;
    *(uint8_t*)0x7fff00201db3 = 0x0;
    *(uint8_t*)0x7fff00201db2 = 0x0;
    *(uint8_t*)0x7fff00201db1 = 0x0;
    *(uint128_t*)0x7fff00201db0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201dcf = 0x0;
    *(uint8_t*)0x7fff00201dce = 0x0;
    *(uint8_t*)0x7fff00201dcd = 0x0;
    *(uint8_t*)0x7fff00201dcc = 0x0;
    *(uint8_t*)0x7fff00201dcb = 0x0;
    *(uint8_t*)0x7fff00201dca = 0x0;
    *(uint8_t*)0x7fff00201dc9 = 0x0;
    *(uint8_t*)0x7fff00201dc8 = 0x0;
    *(uint8_t*)0x7fff00201dc7 = 0x0;
    *(uint8_t*)0x7fff00201dc6 = 0x0;
    *(uint8_t*)0x7fff00201dc5 = 0x0;
    *(uint8_t*)0x7fff00201dc4 = 0x0;
    *(uint8_t*)0x7fff00201dc3 = 0x0;
    *(uint8_t*)0x7fff00201dc2 = 0x0;
    *(uint8_t*)0x7fff00201dc1 = 0x0;
    *(uint128_t*)0x7fff00201dc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201ddf = 0x0;
    *(uint8_t*)0x7fff00201dde = 0x0;
    *(uint8_t*)0x7fff00201ddd = 0x0;
    *(uint8_t*)0x7fff00201ddc = 0x0;
    *(uint8_t*)0x7fff00201ddb = 0x0;
    *(uint8_t*)0x7fff00201dda = 0x0;
    *(uint8_t*)0x7fff00201dd9 = 0x0;
    *(uint8_t*)0x7fff00201dd8 = 0x0;
    *(uint8_t*)0x7fff00201dd7 = 0x0;
    *(uint8_t*)0x7fff00201dd6 = 0x0;
    *(uint8_t*)0x7fff00201dd5 = 0x0;
    *(uint8_t*)0x7fff00201dd4 = 0x0;
    *(uint8_t*)0x7fff00201dd3 = 0x0;
    *(uint8_t*)0x7fff00201dd2 = 0x0;
    *(uint8_t*)0x7fff00201dd1 = 0x0;
    *(uint128_t*)0x7fff00201dd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201def = 0x0;
    *(uint8_t*)0x7fff00201dee = 0x0;
    *(uint8_t*)0x7fff00201ded = 0x0;
    *(uint8_t*)0x7fff00201dec = 0x0;
    *(uint8_t*)0x7fff00201deb = 0x0;
    *(uint8_t*)0x7fff00201dea = 0x0;
    *(uint8_t*)0x7fff00201de9 = 0x0;
    *(uint8_t*)0x7fff00201de8 = 0x0;
    *(uint8_t*)0x7fff00201de7 = 0x0;
    *(uint8_t*)0x7fff00201de6 = 0x0;
    *(uint8_t*)0x7fff00201de5 = 0x0;
    *(uint8_t*)0x7fff00201de4 = 0x0;
    *(uint8_t*)0x7fff00201de3 = 0x0;
    *(uint8_t*)0x7fff00201de2 = 0x0;
    *(uint8_t*)0x7fff00201de1 = 0x0;
    *(uint128_t*)0x7fff00201de0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t346;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201dff = 0x0;
    *(uint8_t*)0x7fff00201dfe = 0x0;
    *(uint8_t*)0x7fff00201dfd = 0x0;
    *(uint8_t*)0x7fff00201dfc = 0x0;
    *(uint8_t*)0x7fff00201dfb = 0x0;
    *(uint8_t*)0x7fff00201dfa = 0x0;
    *(uint8_t*)0x7fff00201df9 = 0x0;
    *(uint8_t*)0x7fff00201df8 = 0x0;
    *(uint8_t*)0x7fff00201df7 = 0x0;
    *(uint8_t*)0x7fff00201df6 = 0x0;
    *(uint8_t*)0x7fff00201df5 = 0x0;
    *(uint8_t*)0x7fff00201df4 = 0x0;
    *(uint8_t*)0x7fff00201df3 = 0x0;
    *(uint8_t*)0x7fff00201df2 = 0x0;
    *(uint8_t*)0x7fff00201df1 = 0x0;
    *(uint128_t*)0x7fff00201df0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201e0f = 0x0;
    *(uint8_t*)0x7fff00201e0e = 0x0;
    *(uint8_t*)0x7fff00201e0d = 0x0;
    *(uint8_t*)0x7fff00201e0c = 0x0;
    *(uint8_t*)0x7fff00201e0b = 0x0;
    *(uint8_t*)0x7fff00201e0a = 0x0;
    *(uint8_t*)0x7fff00201e09 = 0x0;
    *(uint8_t*)0x7fff00201e08 = 0x0;
    *(uint8_t*)0x7fff00201e07 = 0x0;
    *(uint8_t*)0x7fff00201e06 = 0x0;
    *(uint8_t*)0x7fff00201e05 = 0x0;
    *(uint8_t*)0x7fff00201e04 = 0x0;
    *(uint8_t*)0x7fff00201e03 = 0x0;
    *(uint8_t*)0x7fff00201e02 = 0x0;
    *(uint8_t*)0x7fff00201e01 = 0x0;
    *(uint128_t*)0x7fff00201e00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201e1f = 0x0;
    *(uint8_t*)0x7fff00201e1e = 0x0;
    *(uint8_t*)0x7fff00201e1d = 0x0;
    *(uint8_t*)0x7fff00201e1c = 0x0;
    *(uint8_t*)0x7fff00201e1b = 0x0;
    *(uint8_t*)0x7fff00201e1a = 0x0;
    *(uint8_t*)0x7fff00201e19 = 0x0;
    *(uint8_t*)0x7fff00201e18 = 0x0;
    *(uint8_t*)0x7fff00201e17 = 0x0;
    *(uint8_t*)0x7fff00201e16 = 0x0;
    *(uint8_t*)0x7fff00201e15 = 0x0;
    *(uint8_t*)0x7fff00201e14 = 0x0;
    *(uint8_t*)0x7fff00201e13 = 0x0;
    *(uint8_t*)0x7fff00201e12 = 0x0;
    *(uint8_t*)0x7fff00201e11 = 0x0;
    *(uint128_t*)0x7fff00201e10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201e2f = 0x0;
    *(uint8_t*)0x7fff00201e2e = 0x0;
    *(uint8_t*)0x7fff00201e2d = 0x0;
    *(uint8_t*)0x7fff00201e2c = 0x0;
    *(uint8_t*)0x7fff00201e2b = 0x0;
    *(uint8_t*)0x7fff00201e2a = 0x0;
    *(uint8_t*)0x7fff00201e29 = 0x0;
    *(uint8_t*)0x7fff00201e28 = 0x0;
    *(uint8_t*)0x7fff00201e27 = 0x0;
    *(uint8_t*)0x7fff00201e26 = 0x0;
    *(uint8_t*)0x7fff00201e25 = 0x0;
    *(uint8_t*)0x7fff00201e24 = 0x0;
    *(uint8_t*)0x7fff00201e23 = 0x0;
    *(uint8_t*)0x7fff00201e22 = 0x0;
    *(uint8_t*)0x7fff00201e21 = 0x0;
    *(uint128_t*)0x7fff00201e20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201e3f = 0x0;
    *(uint8_t*)0x7fff00201e3e = 0x0;
    *(uint8_t*)0x7fff00201e3d = 0x0;
    *(uint8_t*)0x7fff00201e3c = 0x0;
    *(uint8_t*)0x7fff00201e3b = 0x0;
    *(uint8_t*)0x7fff00201e3a = 0x0;
    *(uint8_t*)0x7fff00201e39 = 0x0;
    *(uint8_t*)0x7fff00201e38 = 0x0;
    *(uint8_t*)0x7fff00201e37 = 0x0;
    *(uint8_t*)0x7fff00201e36 = 0x0;
    *(uint8_t*)0x7fff00201e35 = 0x0;
    *(uint8_t*)0x7fff00201e34 = 0x0;
    *(uint8_t*)0x7fff00201e33 = 0x0;
    *(uint8_t*)0x7fff00201e32 = 0x0;
    *(uint8_t*)0x7fff00201e31 = 0x0;
    *(uint128_t*)0x7fff00201e30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201e4f = 0x0;
    *(uint8_t*)0x7fff00201e4e = 0x0;
    *(uint8_t*)0x7fff00201e4d = 0x0;
    *(uint8_t*)0x7fff00201e4c = 0x0;
    *(uint8_t*)0x7fff00201e4b = 0x0;
    *(uint8_t*)0x7fff00201e4a = 0x0;
    *(uint8_t*)0x7fff00201e49 = 0x0;
    *(uint8_t*)0x7fff00201e48 = 0x0;
    *(uint8_t*)0x7fff00201e47 = 0x0;
    *(uint8_t*)0x7fff00201e46 = 0x0;
    *(uint8_t*)0x7fff00201e45 = 0x0;
    *(uint8_t*)0x7fff00201e44 = 0x0;
    *(uint8_t*)0x7fff00201e43 = 0x0;
    *(uint8_t*)0x7fff00201e42 = 0x0;
    *(uint8_t*)0x7fff00201e41 = 0x0;
    *(uint128_t*)0x7fff00201e40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201e5f = 0x0;
    *(uint8_t*)0x7fff00201e5e = 0x0;
    *(uint8_t*)0x7fff00201e5d = 0x0;
    *(uint8_t*)0x7fff00201e5c = 0x0;
    *(uint8_t*)0x7fff00201e5b = 0x0;
    *(uint8_t*)0x7fff00201e5a = 0x0;
    *(uint8_t*)0x7fff00201e59 = 0x0;
    *(uint8_t*)0x7fff00201e58 = 0x0;
    *(uint8_t*)0x7fff00201e57 = 0x0;
    *(uint8_t*)0x7fff00201e56 = 0x0;
    *(uint8_t*)0x7fff00201e55 = 0x0;
    *(uint8_t*)0x7fff00201e54 = 0x0;
    *(uint8_t*)0x7fff00201e53 = 0x0;
    *(uint8_t*)0x7fff00201e52 = 0x0;
    *(uint8_t*)0x7fff00201e51 = 0x0;
    *(uint128_t*)0x7fff00201e50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201e6f = 0x0;
    *(uint8_t*)0x7fff00201e6e = 0x0;
    *(uint8_t*)0x7fff00201e6d = 0x0;
    *(uint8_t*)0x7fff00201e6c = 0x0;
    *(uint8_t*)0x7fff00201e6b = 0x0;
    *(uint8_t*)0x7fff00201e6a = 0x0;
    *(uint8_t*)0x7fff00201e69 = 0x0;
    *(uint8_t*)0x7fff00201e68 = 0x0;
    *(uint8_t*)0x7fff00201e67 = 0x0;
    *(uint8_t*)0x7fff00201e66 = 0x0;
    *(uint8_t*)0x7fff00201e65 = 0x0;
    *(uint8_t*)0x7fff00201e64 = 0x0;
    *(uint8_t*)0x7fff00201e63 = 0x0;
    *(uint8_t*)0x7fff00201e62 = 0x0;
    *(uint8_t*)0x7fff00201e61 = 0x0;
    *(uint128_t*)0x7fff00201e60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t347;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201e7f = 0x0;
    *(uint8_t*)0x7fff00201e7e = 0x0;
    *(uint8_t*)0x7fff00201e7d = 0x0;
    *(uint8_t*)0x7fff00201e7c = 0x0;
    *(uint8_t*)0x7fff00201e7b = 0x0;
    *(uint8_t*)0x7fff00201e7a = 0x0;
    *(uint8_t*)0x7fff00201e79 = 0x0;
    *(uint8_t*)0x7fff00201e78 = 0x0;
    *(uint8_t*)0x7fff00201e77 = 0x0;
    *(uint8_t*)0x7fff00201e76 = 0x0;
    *(uint8_t*)0x7fff00201e75 = 0x0;
    *(uint8_t*)0x7fff00201e74 = 0x0;
    *(uint8_t*)0x7fff00201e73 = 0x0;
    *(uint8_t*)0x7fff00201e72 = 0x0;
    *(uint8_t*)0x7fff00201e71 = 0x0;
    *(uint128_t*)0x7fff00201e70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201e8f = 0x0;
    *(uint8_t*)0x7fff00201e8e = 0x0;
    *(uint8_t*)0x7fff00201e8d = 0x0;
    *(uint8_t*)0x7fff00201e8c = 0x0;
    *(uint8_t*)0x7fff00201e8b = 0x0;
    *(uint8_t*)0x7fff00201e8a = 0x0;
    *(uint8_t*)0x7fff00201e89 = 0x0;
    *(uint8_t*)0x7fff00201e88 = 0x0;
    *(uint8_t*)0x7fff00201e87 = 0x0;
    *(uint8_t*)0x7fff00201e86 = 0x0;
    *(uint8_t*)0x7fff00201e85 = 0x0;
    *(uint8_t*)0x7fff00201e84 = 0x0;
    *(uint8_t*)0x7fff00201e83 = 0x0;
    *(uint8_t*)0x7fff00201e82 = 0x0;
    *(uint8_t*)0x7fff00201e81 = 0x0;
    *(uint128_t*)0x7fff00201e80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201e9f = 0x0;
    *(uint8_t*)0x7fff00201e9e = 0x0;
    *(uint8_t*)0x7fff00201e9d = 0x0;
    *(uint8_t*)0x7fff00201e9c = 0x0;
    *(uint8_t*)0x7fff00201e9b = 0x0;
    *(uint8_t*)0x7fff00201e9a = 0x0;
    *(uint8_t*)0x7fff00201e99 = 0x0;
    *(uint8_t*)0x7fff00201e98 = 0x0;
    *(uint8_t*)0x7fff00201e97 = 0x0;
    *(uint8_t*)0x7fff00201e96 = 0x0;
    *(uint8_t*)0x7fff00201e95 = 0x0;
    *(uint8_t*)0x7fff00201e94 = 0x0;
    *(uint8_t*)0x7fff00201e93 = 0x0;
    *(uint8_t*)0x7fff00201e92 = 0x0;
    *(uint8_t*)0x7fff00201e91 = 0x0;
    *(uint128_t*)0x7fff00201e90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201eaf = 0x0;
    *(uint8_t*)0x7fff00201eae = 0x0;
    *(uint8_t*)0x7fff00201ead = 0x0;
    *(uint8_t*)0x7fff00201eac = 0x0;
    *(uint8_t*)0x7fff00201eab = 0x0;
    *(uint8_t*)0x7fff00201eaa = 0x0;
    *(uint8_t*)0x7fff00201ea9 = 0x0;
    *(uint8_t*)0x7fff00201ea8 = 0x0;
    *(uint8_t*)0x7fff00201ea7 = 0x0;
    *(uint8_t*)0x7fff00201ea6 = 0x0;
    *(uint8_t*)0x7fff00201ea5 = 0x0;
    *(uint8_t*)0x7fff00201ea4 = 0x0;
    *(uint8_t*)0x7fff00201ea3 = 0x0;
    *(uint8_t*)0x7fff00201ea2 = 0x0;
    *(uint8_t*)0x7fff00201ea1 = 0x0;
    *(uint128_t*)0x7fff00201ea0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201ebf = 0x0;
    *(uint8_t*)0x7fff00201ebe = 0x0;
    *(uint8_t*)0x7fff00201ebd = 0x0;
    *(uint8_t*)0x7fff00201ebc = 0x0;
    *(uint8_t*)0x7fff00201ebb = 0x0;
    *(uint8_t*)0x7fff00201eba = 0x0;
    *(uint8_t*)0x7fff00201eb9 = 0x0;
    *(uint8_t*)0x7fff00201eb8 = 0x0;
    *(uint8_t*)0x7fff00201eb7 = 0x0;
    *(uint8_t*)0x7fff00201eb6 = 0x0;
    *(uint8_t*)0x7fff00201eb5 = 0x0;
    *(uint8_t*)0x7fff00201eb4 = 0x0;
    *(uint8_t*)0x7fff00201eb3 = 0x0;
    *(uint8_t*)0x7fff00201eb2 = 0x0;
    *(uint8_t*)0x7fff00201eb1 = 0x0;
    *(uint128_t*)0x7fff00201eb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201ecf = 0x0;
    *(uint8_t*)0x7fff00201ece = 0x0;
    *(uint8_t*)0x7fff00201ecd = 0x0;
    *(uint8_t*)0x7fff00201ecc = 0x0;
    *(uint8_t*)0x7fff00201ecb = 0x0;
    *(uint8_t*)0x7fff00201eca = 0x0;
    *(uint8_t*)0x7fff00201ec9 = 0x0;
    *(uint8_t*)0x7fff00201ec8 = 0x0;
    *(uint8_t*)0x7fff00201ec7 = 0x0;
    *(uint8_t*)0x7fff00201ec6 = 0x0;
    *(uint8_t*)0x7fff00201ec5 = 0x0;
    *(uint8_t*)0x7fff00201ec4 = 0x0;
    *(uint8_t*)0x7fff00201ec3 = 0x0;
    *(uint8_t*)0x7fff00201ec2 = 0x0;
    *(uint8_t*)0x7fff00201ec1 = 0x0;
    *(uint128_t*)0x7fff00201ec0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201edf = 0x0;
    *(uint8_t*)0x7fff00201ede = 0x0;
    *(uint8_t*)0x7fff00201edd = 0x0;
    *(uint8_t*)0x7fff00201edc = 0x0;
    *(uint8_t*)0x7fff00201edb = 0x0;
    *(uint8_t*)0x7fff00201eda = 0x0;
    *(uint8_t*)0x7fff00201ed9 = 0x0;
    *(uint8_t*)0x7fff00201ed8 = 0x0;
    *(uint8_t*)0x7fff00201ed7 = 0x0;
    *(uint8_t*)0x7fff00201ed6 = 0x0;
    *(uint8_t*)0x7fff00201ed5 = 0x0;
    *(uint8_t*)0x7fff00201ed4 = 0x0;
    *(uint8_t*)0x7fff00201ed3 = 0x0;
    *(uint8_t*)0x7fff00201ed2 = 0x0;
    *(uint8_t*)0x7fff00201ed1 = 0x0;
    *(uint128_t*)0x7fff00201ed0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201eef = 0x0;
    *(uint8_t*)0x7fff00201eee = 0x0;
    *(uint8_t*)0x7fff00201eed = 0x0;
    *(uint8_t*)0x7fff00201eec = 0x0;
    *(uint8_t*)0x7fff00201eeb = 0x0;
    *(uint8_t*)0x7fff00201eea = 0x0;
    *(uint8_t*)0x7fff00201ee9 = 0x0;
    *(uint8_t*)0x7fff00201ee8 = 0x0;
    *(uint8_t*)0x7fff00201ee7 = 0x0;
    *(uint8_t*)0x7fff00201ee6 = 0x0;
    *(uint8_t*)0x7fff00201ee5 = 0x0;
    *(uint8_t*)0x7fff00201ee4 = 0x0;
    *(uint8_t*)0x7fff00201ee3 = 0x0;
    *(uint8_t*)0x7fff00201ee2 = 0x0;
    *(uint8_t*)0x7fff00201ee1 = 0x0;
    *(uint128_t*)0x7fff00201ee0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t348;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201eff = 0x0;
    *(uint8_t*)0x7fff00201efe = 0x0;
    *(uint8_t*)0x7fff00201efd = 0x0;
    *(uint8_t*)0x7fff00201efc = 0x0;
    *(uint8_t*)0x7fff00201efb = 0x0;
    *(uint8_t*)0x7fff00201efa = 0x0;
    *(uint8_t*)0x7fff00201ef9 = 0x0;
    *(uint8_t*)0x7fff00201ef8 = 0x0;
    *(uint8_t*)0x7fff00201ef7 = 0x0;
    *(uint8_t*)0x7fff00201ef6 = 0x0;
    *(uint8_t*)0x7fff00201ef5 = 0x0;
    *(uint8_t*)0x7fff00201ef4 = 0x0;
    *(uint8_t*)0x7fff00201ef3 = 0x0;
    *(uint8_t*)0x7fff00201ef2 = 0x0;
    *(uint8_t*)0x7fff00201ef1 = 0x0;
    *(uint128_t*)0x7fff00201ef0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201f0f = 0x0;
    *(uint8_t*)0x7fff00201f0e = 0x0;
    *(uint8_t*)0x7fff00201f0d = 0x0;
    *(uint8_t*)0x7fff00201f0c = 0x0;
    *(uint8_t*)0x7fff00201f0b = 0x0;
    *(uint8_t*)0x7fff00201f0a = 0x0;
    *(uint8_t*)0x7fff00201f09 = 0x0;
    *(uint8_t*)0x7fff00201f08 = 0x0;
    *(uint8_t*)0x7fff00201f07 = 0x0;
    *(uint8_t*)0x7fff00201f06 = 0x0;
    *(uint8_t*)0x7fff00201f05 = 0x0;
    *(uint8_t*)0x7fff00201f04 = 0x0;
    *(uint8_t*)0x7fff00201f03 = 0x0;
    *(uint8_t*)0x7fff00201f02 = 0x0;
    *(uint8_t*)0x7fff00201f01 = 0x0;
    *(uint128_t*)0x7fff00201f00 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201f1f = 0x0;
    *(uint8_t*)0x7fff00201f1e = 0x0;
    *(uint8_t*)0x7fff00201f1d = 0x0;
    *(uint8_t*)0x7fff00201f1c = 0x0;
    *(uint8_t*)0x7fff00201f1b = 0x0;
    *(uint8_t*)0x7fff00201f1a = 0x0;
    *(uint8_t*)0x7fff00201f19 = 0x0;
    *(uint8_t*)0x7fff00201f18 = 0x0;
    *(uint8_t*)0x7fff00201f17 = 0x0;
    *(uint8_t*)0x7fff00201f16 = 0x0;
    *(uint8_t*)0x7fff00201f15 = 0x0;
    *(uint8_t*)0x7fff00201f14 = 0x0;
    *(uint8_t*)0x7fff00201f13 = 0x0;
    *(uint8_t*)0x7fff00201f12 = 0x0;
    *(uint8_t*)0x7fff00201f11 = 0x0;
    *(uint128_t*)0x7fff00201f10 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201f2f = 0x0;
    *(uint8_t*)0x7fff00201f2e = 0x0;
    *(uint8_t*)0x7fff00201f2d = 0x0;
    *(uint8_t*)0x7fff00201f2c = 0x0;
    *(uint8_t*)0x7fff00201f2b = 0x0;
    *(uint8_t*)0x7fff00201f2a = 0x0;
    *(uint8_t*)0x7fff00201f29 = 0x0;
    *(uint8_t*)0x7fff00201f28 = 0x0;
    *(uint8_t*)0x7fff00201f27 = 0x0;
    *(uint8_t*)0x7fff00201f26 = 0x0;
    *(uint8_t*)0x7fff00201f25 = 0x0;
    *(uint8_t*)0x7fff00201f24 = 0x0;
    *(uint8_t*)0x7fff00201f23 = 0x0;
    *(uint8_t*)0x7fff00201f22 = 0x0;
    *(uint8_t*)0x7fff00201f21 = 0x0;
    *(uint128_t*)0x7fff00201f20 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201f3f = 0x0;
    *(uint8_t*)0x7fff00201f3e = 0x0;
    *(uint8_t*)0x7fff00201f3d = 0x0;
    *(uint8_t*)0x7fff00201f3c = 0x0;
    *(uint8_t*)0x7fff00201f3b = 0x0;
    *(uint8_t*)0x7fff00201f3a = 0x0;
    *(uint8_t*)0x7fff00201f39 = 0x0;
    *(uint8_t*)0x7fff00201f38 = 0x0;
    *(uint8_t*)0x7fff00201f37 = 0x0;
    *(uint8_t*)0x7fff00201f36 = 0x0;
    *(uint8_t*)0x7fff00201f35 = 0x0;
    *(uint8_t*)0x7fff00201f34 = 0x0;
    *(uint8_t*)0x7fff00201f33 = 0x0;
    *(uint8_t*)0x7fff00201f32 = 0x0;
    *(uint8_t*)0x7fff00201f31 = 0x0;
    *(uint128_t*)0x7fff00201f30 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201f4f = 0x0;
    *(uint8_t*)0x7fff00201f4e = 0x0;
    *(uint8_t*)0x7fff00201f4d = 0x0;
    *(uint8_t*)0x7fff00201f4c = 0x0;
    *(uint8_t*)0x7fff00201f4b = 0x0;
    *(uint8_t*)0x7fff00201f4a = 0x0;
    *(uint8_t*)0x7fff00201f49 = 0x0;
    *(uint8_t*)0x7fff00201f48 = 0x0;
    *(uint8_t*)0x7fff00201f47 = 0x0;
    *(uint8_t*)0x7fff00201f46 = 0x0;
    *(uint8_t*)0x7fff00201f45 = 0x0;
    *(uint8_t*)0x7fff00201f44 = 0x0;
    *(uint8_t*)0x7fff00201f43 = 0x0;
    *(uint8_t*)0x7fff00201f42 = 0x0;
    *(uint8_t*)0x7fff00201f41 = 0x0;
    *(uint128_t*)0x7fff00201f40 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201f5f = 0x0;
    *(uint8_t*)0x7fff00201f5e = 0x0;
    *(uint8_t*)0x7fff00201f5d = 0x0;
    *(uint8_t*)0x7fff00201f5c = 0x0;
    *(uint8_t*)0x7fff00201f5b = 0x0;
    *(uint8_t*)0x7fff00201f5a = 0x0;
    *(uint8_t*)0x7fff00201f59 = 0x0;
    *(uint8_t*)0x7fff00201f58 = 0x0;
    *(uint8_t*)0x7fff00201f57 = 0x0;
    *(uint8_t*)0x7fff00201f56 = 0x0;
    *(uint8_t*)0x7fff00201f55 = 0x0;
    *(uint8_t*)0x7fff00201f54 = 0x0;
    *(uint8_t*)0x7fff00201f53 = 0x0;
    *(uint8_t*)0x7fff00201f52 = 0x0;
    *(uint8_t*)0x7fff00201f51 = 0x0;
    *(uint128_t*)0x7fff00201f50 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201f6f = 0x0;
    *(uint8_t*)0x7fff00201f6e = 0x0;
    *(uint8_t*)0x7fff00201f6d = 0x0;
    *(uint8_t*)0x7fff00201f6c = 0x0;
    *(uint8_t*)0x7fff00201f6b = 0x0;
    *(uint8_t*)0x7fff00201f6a = 0x0;
    *(uint8_t*)0x7fff00201f69 = 0x0;
    *(uint8_t*)0x7fff00201f68 = 0x0;
    *(uint8_t*)0x7fff00201f67 = 0x0;
    *(uint8_t*)0x7fff00201f66 = 0x0;
    *(uint8_t*)0x7fff00201f65 = 0x0;
    *(uint8_t*)0x7fff00201f64 = 0x0;
    *(uint8_t*)0x7fff00201f63 = 0x0;
    *(uint8_t*)0x7fff00201f62 = 0x0;
    *(uint8_t*)0x7fff00201f61 = 0x0;
    *(uint128_t*)0x7fff00201f60 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t349;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201f7f = 0x0;
    *(uint8_t*)0x7fff00201f7e = 0x0;
    *(uint8_t*)0x7fff00201f7d = 0x0;
    *(uint8_t*)0x7fff00201f7c = 0x0;
    *(uint8_t*)0x7fff00201f7b = 0x0;
    *(uint8_t*)0x7fff00201f7a = 0x0;
    *(uint8_t*)0x7fff00201f79 = 0x0;
    *(uint8_t*)0x7fff00201f78 = 0x0;
    *(uint8_t*)0x7fff00201f77 = 0x0;
    *(uint8_t*)0x7fff00201f76 = 0x0;
    *(uint8_t*)0x7fff00201f75 = 0x0;
    *(uint8_t*)0x7fff00201f74 = 0x0;
    *(uint8_t*)0x7fff00201f73 = 0x0;
    *(uint8_t*)0x7fff00201f72 = 0x0;
    *(uint8_t*)0x7fff00201f71 = 0x0;
    *(uint128_t*)0x7fff00201f70 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201f8f = 0x0;
    *(uint8_t*)0x7fff00201f8e = 0x0;
    *(uint8_t*)0x7fff00201f8d = 0x0;
    *(uint8_t*)0x7fff00201f8c = 0x0;
    *(uint8_t*)0x7fff00201f8b = 0x0;
    *(uint8_t*)0x7fff00201f8a = 0x0;
    *(uint8_t*)0x7fff00201f89 = 0x0;
    *(uint8_t*)0x7fff00201f88 = 0x0;
    *(uint8_t*)0x7fff00201f87 = 0x0;
    *(uint8_t*)0x7fff00201f86 = 0x0;
    *(uint8_t*)0x7fff00201f85 = 0x0;
    *(uint8_t*)0x7fff00201f84 = 0x0;
    *(uint8_t*)0x7fff00201f83 = 0x0;
    *(uint8_t*)0x7fff00201f82 = 0x0;
    *(uint8_t*)0x7fff00201f81 = 0x0;
    *(uint128_t*)0x7fff00201f80 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201f9f = 0x0;
    *(uint8_t*)0x7fff00201f9e = 0x0;
    *(uint8_t*)0x7fff00201f9d = 0x0;
    *(uint8_t*)0x7fff00201f9c = 0x0;
    *(uint8_t*)0x7fff00201f9b = 0x0;
    *(uint8_t*)0x7fff00201f9a = 0x0;
    *(uint8_t*)0x7fff00201f99 = 0x0;
    *(uint8_t*)0x7fff00201f98 = 0x0;
    *(uint8_t*)0x7fff00201f97 = 0x0;
    *(uint8_t*)0x7fff00201f96 = 0x0;
    *(uint8_t*)0x7fff00201f95 = 0x0;
    *(uint8_t*)0x7fff00201f94 = 0x0;
    *(uint8_t*)0x7fff00201f93 = 0x0;
    *(uint8_t*)0x7fff00201f92 = 0x0;
    *(uint8_t*)0x7fff00201f91 = 0x0;
    *(uint128_t*)0x7fff00201f90 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201faf = 0x0;
    *(uint8_t*)0x7fff00201fae = 0x0;
    *(uint8_t*)0x7fff00201fad = 0x0;
    *(uint8_t*)0x7fff00201fac = 0x0;
    *(uint8_t*)0x7fff00201fab = 0x0;
    *(uint8_t*)0x7fff00201faa = 0x0;
    *(uint8_t*)0x7fff00201fa9 = 0x0;
    *(uint8_t*)0x7fff00201fa8 = 0x0;
    *(uint8_t*)0x7fff00201fa7 = 0x0;
    *(uint8_t*)0x7fff00201fa6 = 0x0;
    *(uint8_t*)0x7fff00201fa5 = 0x0;
    *(uint8_t*)0x7fff00201fa4 = 0x0;
    *(uint8_t*)0x7fff00201fa3 = 0x0;
    *(uint8_t*)0x7fff00201fa2 = 0x0;
    *(uint8_t*)0x7fff00201fa1 = 0x0;
    *(uint128_t*)0x7fff00201fa0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201fbf = 0x0;
    *(uint8_t*)0x7fff00201fbe = 0x0;
    *(uint8_t*)0x7fff00201fbd = 0x0;
    *(uint8_t*)0x7fff00201fbc = 0x0;
    *(uint8_t*)0x7fff00201fbb = 0x0;
    *(uint8_t*)0x7fff00201fba = 0x0;
    *(uint8_t*)0x7fff00201fb9 = 0x0;
    *(uint8_t*)0x7fff00201fb8 = 0x0;
    *(uint8_t*)0x7fff00201fb7 = 0x0;
    *(uint8_t*)0x7fff00201fb6 = 0x0;
    *(uint8_t*)0x7fff00201fb5 = 0x0;
    *(uint8_t*)0x7fff00201fb4 = 0x0;
    *(uint8_t*)0x7fff00201fb3 = 0x0;
    *(uint8_t*)0x7fff00201fb2 = 0x0;
    *(uint8_t*)0x7fff00201fb1 = 0x0;
    *(uint128_t*)0x7fff00201fb0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201fcf = 0x0;
    *(uint8_t*)0x7fff00201fce = 0x0;
    *(uint8_t*)0x7fff00201fcd = 0x0;
    *(uint8_t*)0x7fff00201fcc = 0x0;
    *(uint8_t*)0x7fff00201fcb = 0x0;
    *(uint8_t*)0x7fff00201fca = 0x0;
    *(uint8_t*)0x7fff00201fc9 = 0x0;
    *(uint8_t*)0x7fff00201fc8 = 0x0;
    *(uint8_t*)0x7fff00201fc7 = 0x0;
    *(uint8_t*)0x7fff00201fc6 = 0x0;
    *(uint8_t*)0x7fff00201fc5 = 0x0;
    *(uint8_t*)0x7fff00201fc4 = 0x0;
    *(uint8_t*)0x7fff00201fc3 = 0x0;
    *(uint8_t*)0x7fff00201fc2 = 0x0;
    *(uint8_t*)0x7fff00201fc1 = 0x0;
    *(uint128_t*)0x7fff00201fc0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201fdf = 0x0;
    *(uint8_t*)0x7fff00201fde = 0x0;
    *(uint8_t*)0x7fff00201fdd = 0x0;
    *(uint8_t*)0x7fff00201fdc = 0x0;
    *(uint8_t*)0x7fff00201fdb = 0x0;
    *(uint8_t*)0x7fff00201fda = 0x0;
    *(uint8_t*)0x7fff00201fd9 = 0x0;
    *(uint8_t*)0x7fff00201fd8 = 0x0;
    *(uint8_t*)0x7fff00201fd7 = 0x0;
    *(uint8_t*)0x7fff00201fd6 = 0x0;
    *(uint8_t*)0x7fff00201fd5 = 0x0;
    *(uint8_t*)0x7fff00201fd4 = 0x0;
    *(uint8_t*)0x7fff00201fd3 = 0x0;
    *(uint8_t*)0x7fff00201fd2 = 0x0;
    *(uint8_t*)0x7fff00201fd1 = 0x0;
    *(uint128_t*)0x7fff00201fd0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201fef = 0x0;
    *(uint8_t*)0x7fff00201fee = 0x0;
    *(uint8_t*)0x7fff00201fed = 0x0;
    *(uint8_t*)0x7fff00201fec = 0x0;
    *(uint8_t*)0x7fff00201feb = 0x0;
    *(uint8_t*)0x7fff00201fea = 0x0;
    *(uint8_t*)0x7fff00201fe9 = 0x0;
    *(uint8_t*)0x7fff00201fe8 = 0x0;
    *(uint8_t*)0x7fff00201fe7 = 0x0;
    *(uint8_t*)0x7fff00201fe6 = 0x0;
    *(uint8_t*)0x7fff00201fe5 = 0x0;
    *(uint8_t*)0x7fff00201fe4 = 0x0;
    *(uint8_t*)0x7fff00201fe3 = 0x0;
    *(uint8_t*)0x7fff00201fe2 = 0x0;
    *(uint8_t*)0x7fff00201fe1 = 0x0;
    *(uint128_t*)0x7fff00201fe0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t350;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201fff = 0x0;
    *(uint8_t*)0x7fff00201ffe = 0x0;
    *(uint8_t*)0x7fff00201ffd = 0x0;
    *(uint8_t*)0x7fff00201ffc = 0x0;
    *(uint8_t*)0x7fff00201ffb = 0x0;
    *(uint8_t*)0x7fff00201ffa = 0x0;
    *(uint8_t*)0x7fff00201ff9 = 0x0;
    *(uint8_t*)0x7fff00201ff8 = 0x0;
    *(uint8_t*)0x7fff00201ff7 = 0x0;
    *(uint8_t*)0x7fff00201ff6 = 0x0;
    *(uint8_t*)0x7fff00201ff5 = 0x0;
    *(uint8_t*)0x7fff00201ff4 = 0x0;
    *(uint8_t*)0x7fff00201ff3 = 0x0;
    *(uint8_t*)0x7fff00201ff2 = 0x0;
    *(uint8_t*)0x7fff00201ff1 = 0x0;
    *(uint128_t*)0x7fff00201ff0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020200f = 0x0;
    *(uint8_t*)0x7fff0020200e = 0x0;
    *(uint8_t*)0x7fff0020200d = 0x0;
    *(uint8_t*)0x7fff0020200c = 0x0;
    *(uint8_t*)0x7fff0020200b = 0x0;
    *(uint8_t*)0x7fff0020200a = 0x0;
    *(uint8_t*)0x7fff00202009 = 0x0;
    *(uint8_t*)0x7fff00202008 = 0x0;
    *(uint8_t*)0x7fff00202007 = 0x0;
    *(uint8_t*)0x7fff00202006 = 0x0;
    *(uint8_t*)0x7fff00202005 = 0x0;
    *(uint8_t*)0x7fff00202004 = 0x0;
    *(uint8_t*)0x7fff00202003 = 0x0;
    *(uint8_t*)0x7fff00202002 = 0x0;
    *(uint8_t*)0x7fff00202001 = 0x0;
    *(uint128_t*)0x7fff00202000 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020201f = 0x0;
    *(uint8_t*)0x7fff0020201e = 0x0;
    *(uint8_t*)0x7fff0020201d = 0x0;
    *(uint8_t*)0x7fff0020201c = 0x0;
    *(uint8_t*)0x7fff0020201b = 0x0;
    *(uint8_t*)0x7fff0020201a = 0x0;
    *(uint8_t*)0x7fff00202019 = 0x0;
    *(uint8_t*)0x7fff00202018 = 0x0;
    *(uint8_t*)0x7fff00202017 = 0x0;
    *(uint8_t*)0x7fff00202016 = 0x0;
    *(uint8_t*)0x7fff00202015 = 0x0;
    *(uint8_t*)0x7fff00202014 = 0x0;
    *(uint8_t*)0x7fff00202013 = 0x0;
    *(uint8_t*)0x7fff00202012 = 0x0;
    *(uint8_t*)0x7fff00202011 = 0x0;
    *(uint128_t*)0x7fff00202010 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020202f = 0x0;
    *(uint8_t*)0x7fff0020202e = 0x0;
    *(uint8_t*)0x7fff0020202d = 0x0;
    *(uint8_t*)0x7fff0020202c = 0x0;
    *(uint8_t*)0x7fff0020202b = 0x0;
    *(uint8_t*)0x7fff0020202a = 0x0;
    *(uint8_t*)0x7fff00202029 = 0x0;
    *(uint8_t*)0x7fff00202028 = 0x0;
    *(uint8_t*)0x7fff00202027 = 0x0;
    *(uint8_t*)0x7fff00202026 = 0x0;
    *(uint8_t*)0x7fff00202025 = 0x0;
    *(uint8_t*)0x7fff00202024 = 0x0;
    *(uint8_t*)0x7fff00202023 = 0x0;
    *(uint8_t*)0x7fff00202022 = 0x0;
    *(uint8_t*)0x7fff00202021 = 0x0;
    *(uint128_t*)0x7fff00202020 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020203f = 0x0;
    *(uint8_t*)0x7fff0020203e = 0x0;
    *(uint8_t*)0x7fff0020203d = 0x0;
    *(uint8_t*)0x7fff0020203c = 0x0;
    *(uint8_t*)0x7fff0020203b = 0x0;
    *(uint8_t*)0x7fff0020203a = 0x0;
    *(uint8_t*)0x7fff00202039 = 0x0;
    *(uint8_t*)0x7fff00202038 = 0x0;
    *(uint8_t*)0x7fff00202037 = 0x0;
    *(uint8_t*)0x7fff00202036 = 0x0;
    *(uint8_t*)0x7fff00202035 = 0x0;
    *(uint8_t*)0x7fff00202034 = 0x0;
    *(uint8_t*)0x7fff00202033 = 0x0;
    *(uint8_t*)0x7fff00202032 = 0x0;
    *(uint8_t*)0x7fff00202031 = 0x0;
    *(uint128_t*)0x7fff00202030 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020204f = 0x0;
    *(uint8_t*)0x7fff0020204e = 0x0;
    *(uint8_t*)0x7fff0020204d = 0x0;
    *(uint8_t*)0x7fff0020204c = 0x0;
    *(uint8_t*)0x7fff0020204b = 0x0;
    *(uint8_t*)0x7fff0020204a = 0x0;
    *(uint8_t*)0x7fff00202049 = 0x0;
    *(uint8_t*)0x7fff00202048 = 0x0;
    *(uint8_t*)0x7fff00202047 = 0x0;
    *(uint8_t*)0x7fff00202046 = 0x0;
    *(uint8_t*)0x7fff00202045 = 0x0;
    *(uint8_t*)0x7fff00202044 = 0x0;
    *(uint8_t*)0x7fff00202043 = 0x0;
    *(uint8_t*)0x7fff00202042 = 0x0;
    *(uint8_t*)0x7fff00202041 = 0x0;
    *(uint128_t*)0x7fff00202040 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020205f = 0x0;
    *(uint8_t*)0x7fff0020205e = 0x0;
    *(uint8_t*)0x7fff0020205d = 0x0;
    *(uint8_t*)0x7fff0020205c = 0x0;
    *(uint8_t*)0x7fff0020205b = 0x0;
    *(uint8_t*)0x7fff0020205a = 0x0;
    *(uint8_t*)0x7fff00202059 = 0x0;
    *(uint8_t*)0x7fff00202058 = 0x0;
    *(uint8_t*)0x7fff00202057 = 0x0;
    *(uint8_t*)0x7fff00202056 = 0x0;
    *(uint8_t*)0x7fff00202055 = 0x0;
    *(uint8_t*)0x7fff00202054 = 0x0;
    *(uint8_t*)0x7fff00202053 = 0x0;
    *(uint8_t*)0x7fff00202052 = 0x0;
    *(uint8_t*)0x7fff00202051 = 0x0;
    *(uint128_t*)0x7fff00202050 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020206f = 0x0;
    *(uint8_t*)0x7fff0020206e = 0x0;
    *(uint8_t*)0x7fff0020206d = 0x0;
    *(uint8_t*)0x7fff0020206c = 0x0;
    *(uint8_t*)0x7fff0020206b = 0x0;
    *(uint8_t*)0x7fff0020206a = 0x0;
    *(uint8_t*)0x7fff00202069 = 0x0;
    *(uint8_t*)0x7fff00202068 = 0x0;
    *(uint8_t*)0x7fff00202067 = 0x0;
    *(uint8_t*)0x7fff00202066 = 0x0;
    *(uint8_t*)0x7fff00202065 = 0x0;
    *(uint8_t*)0x7fff00202064 = 0x0;
    *(uint8_t*)0x7fff00202063 = 0x0;
    *(uint8_t*)0x7fff00202062 = 0x0;
    *(uint8_t*)0x7fff00202061 = 0x0;
    *(uint128_t*)0x7fff00202060 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t351;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020207f = 0x0;
    *(uint8_t*)0x7fff0020207e = 0x0;
    *(uint8_t*)0x7fff0020207d = 0x0;
    *(uint8_t*)0x7fff0020207c = 0x0;
    *(uint8_t*)0x7fff0020207b = 0x0;
    *(uint8_t*)0x7fff0020207a = 0x0;
    *(uint8_t*)0x7fff00202079 = 0x0;
    *(uint8_t*)0x7fff00202078 = 0x0;
    *(uint8_t*)0x7fff00202077 = 0x0;
    *(uint8_t*)0x7fff00202076 = 0x0;
    *(uint8_t*)0x7fff00202075 = 0x0;
    *(uint8_t*)0x7fff00202074 = 0x0;
    *(uint8_t*)0x7fff00202073 = 0x0;
    *(uint8_t*)0x7fff00202072 = 0x0;
    *(uint8_t*)0x7fff00202071 = 0x0;
    *(uint128_t*)0x7fff00202070 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020208f = 0x0;
    *(uint8_t*)0x7fff0020208e = 0x0;
    *(uint8_t*)0x7fff0020208d = 0x0;
    *(uint8_t*)0x7fff0020208c = 0x0;
    *(uint8_t*)0x7fff0020208b = 0x0;
    *(uint8_t*)0x7fff0020208a = 0x0;
    *(uint8_t*)0x7fff00202089 = 0x0;
    *(uint8_t*)0x7fff00202088 = 0x0;
    *(uint8_t*)0x7fff00202087 = 0x0;
    *(uint8_t*)0x7fff00202086 = 0x0;
    *(uint8_t*)0x7fff00202085 = 0x0;
    *(uint8_t*)0x7fff00202084 = 0x0;
    *(uint8_t*)0x7fff00202083 = 0x0;
    *(uint8_t*)0x7fff00202082 = 0x0;
    *(uint8_t*)0x7fff00202081 = 0x0;
    *(uint128_t*)0x7fff00202080 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020209f = 0x0;
    *(uint8_t*)0x7fff0020209e = 0x0;
    *(uint8_t*)0x7fff0020209d = 0x0;
    *(uint8_t*)0x7fff0020209c = 0x0;
    *(uint8_t*)0x7fff0020209b = 0x0;
    *(uint8_t*)0x7fff0020209a = 0x0;
    *(uint8_t*)0x7fff00202099 = 0x0;
    *(uint8_t*)0x7fff00202098 = 0x0;
    *(uint8_t*)0x7fff00202097 = 0x0;
    *(uint8_t*)0x7fff00202096 = 0x0;
    *(uint8_t*)0x7fff00202095 = 0x0;
    *(uint8_t*)0x7fff00202094 = 0x0;
    *(uint8_t*)0x7fff00202093 = 0x0;
    *(uint8_t*)0x7fff00202092 = 0x0;
    *(uint8_t*)0x7fff00202091 = 0x0;
    *(uint128_t*)0x7fff00202090 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002020af = 0x0;
    *(uint8_t*)0x7fff002020ae = 0x0;
    *(uint8_t*)0x7fff002020ad = 0x0;
    *(uint8_t*)0x7fff002020ac = 0x0;
    *(uint8_t*)0x7fff002020ab = 0x0;
    *(uint8_t*)0x7fff002020aa = 0x0;
    *(uint8_t*)0x7fff002020a9 = 0x0;
    *(uint8_t*)0x7fff002020a8 = 0x0;
    *(uint8_t*)0x7fff002020a7 = 0x0;
    *(uint8_t*)0x7fff002020a6 = 0x0;
    *(uint8_t*)0x7fff002020a5 = 0x0;
    *(uint8_t*)0x7fff002020a4 = 0x0;
    *(uint8_t*)0x7fff002020a3 = 0x0;
    *(uint8_t*)0x7fff002020a2 = 0x0;
    *(uint8_t*)0x7fff002020a1 = 0x0;
    *(uint128_t*)0x7fff002020a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002020bf = 0x0;
    *(uint8_t*)0x7fff002020be = 0x0;
    *(uint8_t*)0x7fff002020bd = 0x0;
    *(uint8_t*)0x7fff002020bc = 0x0;
    *(uint8_t*)0x7fff002020bb = 0x0;
    *(uint8_t*)0x7fff002020ba = 0x0;
    *(uint8_t*)0x7fff002020b9 = 0x0;
    *(uint8_t*)0x7fff002020b8 = 0x0;
    *(uint8_t*)0x7fff002020b7 = 0x0;
    *(uint8_t*)0x7fff002020b6 = 0x0;
    *(uint8_t*)0x7fff002020b5 = 0x0;
    *(uint8_t*)0x7fff002020b4 = 0x0;
    *(uint8_t*)0x7fff002020b3 = 0x0;
    *(uint8_t*)0x7fff002020b2 = 0x0;
    *(uint8_t*)0x7fff002020b1 = 0x0;
    *(uint128_t*)0x7fff002020b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002020cf = 0x0;
    *(uint8_t*)0x7fff002020ce = 0x0;
    *(uint8_t*)0x7fff002020cd = 0x0;
    *(uint8_t*)0x7fff002020cc = 0x0;
    *(uint8_t*)0x7fff002020cb = 0x0;
    *(uint8_t*)0x7fff002020ca = 0x0;
    *(uint8_t*)0x7fff002020c9 = 0x0;
    *(uint8_t*)0x7fff002020c8 = 0x0;
    *(uint8_t*)0x7fff002020c7 = 0x0;
    *(uint8_t*)0x7fff002020c6 = 0x0;
    *(uint8_t*)0x7fff002020c5 = 0x0;
    *(uint8_t*)0x7fff002020c4 = 0x0;
    *(uint8_t*)0x7fff002020c3 = 0x0;
    *(uint8_t*)0x7fff002020c2 = 0x0;
    *(uint8_t*)0x7fff002020c1 = 0x0;
    *(uint128_t*)0x7fff002020c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002020df = 0x0;
    *(uint8_t*)0x7fff002020de = 0x0;
    *(uint8_t*)0x7fff002020dd = 0x0;
    *(uint8_t*)0x7fff002020dc = 0x0;
    *(uint8_t*)0x7fff002020db = 0x0;
    *(uint8_t*)0x7fff002020da = 0x0;
    *(uint8_t*)0x7fff002020d9 = 0x0;
    *(uint8_t*)0x7fff002020d8 = 0x0;
    *(uint8_t*)0x7fff002020d7 = 0x0;
    *(uint8_t*)0x7fff002020d6 = 0x0;
    *(uint8_t*)0x7fff002020d5 = 0x0;
    *(uint8_t*)0x7fff002020d4 = 0x0;
    *(uint8_t*)0x7fff002020d3 = 0x0;
    *(uint8_t*)0x7fff002020d2 = 0x0;
    *(uint8_t*)0x7fff002020d1 = 0x0;
    *(uint128_t*)0x7fff002020d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002020ef = 0x0;
    *(uint8_t*)0x7fff002020ee = 0x0;
    *(uint8_t*)0x7fff002020ed = 0x0;
    *(uint8_t*)0x7fff002020ec = 0x0;
    *(uint8_t*)0x7fff002020eb = 0x0;
    *(uint8_t*)0x7fff002020ea = 0x0;
    *(uint8_t*)0x7fff002020e9 = 0x0;
    *(uint8_t*)0x7fff002020e8 = 0x0;
    *(uint8_t*)0x7fff002020e7 = 0x0;
    *(uint8_t*)0x7fff002020e6 = 0x0;
    *(uint8_t*)0x7fff002020e5 = 0x0;
    *(uint8_t*)0x7fff002020e4 = 0x0;
    *(uint8_t*)0x7fff002020e3 = 0x0;
    *(uint8_t*)0x7fff002020e2 = 0x0;
    *(uint8_t*)0x7fff002020e1 = 0x0;
    *(uint128_t*)0x7fff002020e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t352;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002020ff = 0x0;
    *(uint8_t*)0x7fff002020fe = 0x0;
    *(uint8_t*)0x7fff002020fd = 0x0;
    *(uint8_t*)0x7fff002020fc = 0x0;
    *(uint8_t*)0x7fff002020fb = 0x0;
    *(uint8_t*)0x7fff002020fa = 0x0;
    *(uint8_t*)0x7fff002020f9 = 0x0;
    *(uint8_t*)0x7fff002020f8 = 0x0;
    *(uint8_t*)0x7fff002020f7 = 0x0;
    *(uint8_t*)0x7fff002020f6 = 0x0;
    *(uint8_t*)0x7fff002020f5 = 0x0;
    *(uint8_t*)0x7fff002020f4 = 0x0;
    *(uint8_t*)0x7fff002020f3 = 0x0;
    *(uint8_t*)0x7fff002020f2 = 0x0;
    *(uint8_t*)0x7fff002020f1 = 0x0;
    *(uint128_t*)0x7fff002020f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020210f = 0x0;
    *(uint8_t*)0x7fff0020210e = 0x0;
    *(uint8_t*)0x7fff0020210d = 0x0;
    *(uint8_t*)0x7fff0020210c = 0x0;
    *(uint8_t*)0x7fff0020210b = 0x0;
    *(uint8_t*)0x7fff0020210a = 0x0;
    *(uint8_t*)0x7fff00202109 = 0x0;
    *(uint8_t*)0x7fff00202108 = 0x0;
    *(uint8_t*)0x7fff00202107 = 0x0;
    *(uint8_t*)0x7fff00202106 = 0x0;
    *(uint8_t*)0x7fff00202105 = 0x0;
    *(uint8_t*)0x7fff00202104 = 0x0;
    *(uint8_t*)0x7fff00202103 = 0x0;
    *(uint8_t*)0x7fff00202102 = 0x0;
    *(uint8_t*)0x7fff00202101 = 0x0;
    *(uint128_t*)0x7fff00202100 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020211f = 0x0;
    *(uint8_t*)0x7fff0020211e = 0x0;
    *(uint8_t*)0x7fff0020211d = 0x0;
    *(uint8_t*)0x7fff0020211c = 0x0;
    *(uint8_t*)0x7fff0020211b = 0x0;
    *(uint8_t*)0x7fff0020211a = 0x0;
    *(uint8_t*)0x7fff00202119 = 0x0;
    *(uint8_t*)0x7fff00202118 = 0x0;
    *(uint8_t*)0x7fff00202117 = 0x0;
    *(uint8_t*)0x7fff00202116 = 0x0;
    *(uint8_t*)0x7fff00202115 = 0x0;
    *(uint8_t*)0x7fff00202114 = 0x0;
    *(uint8_t*)0x7fff00202113 = 0x0;
    *(uint8_t*)0x7fff00202112 = 0x0;
    *(uint8_t*)0x7fff00202111 = 0x0;
    *(uint128_t*)0x7fff00202110 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020212f = 0x0;
    *(uint8_t*)0x7fff0020212e = 0x0;
    *(uint8_t*)0x7fff0020212d = 0x0;
    *(uint8_t*)0x7fff0020212c = 0x0;
    *(uint8_t*)0x7fff0020212b = 0x0;
    *(uint8_t*)0x7fff0020212a = 0x0;
    *(uint8_t*)0x7fff00202129 = 0x0;
    *(uint8_t*)0x7fff00202128 = 0x0;
    *(uint8_t*)0x7fff00202127 = 0x0;
    *(uint8_t*)0x7fff00202126 = 0x0;
    *(uint8_t*)0x7fff00202125 = 0x0;
    *(uint8_t*)0x7fff00202124 = 0x0;
    *(uint8_t*)0x7fff00202123 = 0x0;
    *(uint8_t*)0x7fff00202122 = 0x0;
    *(uint8_t*)0x7fff00202121 = 0x0;
    *(uint128_t*)0x7fff00202120 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020213f = 0x0;
    *(uint8_t*)0x7fff0020213e = 0x0;
    *(uint8_t*)0x7fff0020213d = 0x0;
    *(uint8_t*)0x7fff0020213c = 0x0;
    *(uint8_t*)0x7fff0020213b = 0x0;
    *(uint8_t*)0x7fff0020213a = 0x0;
    *(uint8_t*)0x7fff00202139 = 0x0;
    *(uint8_t*)0x7fff00202138 = 0x0;
    *(uint8_t*)0x7fff00202137 = 0x0;
    *(uint8_t*)0x7fff00202136 = 0x0;
    *(uint8_t*)0x7fff00202135 = 0x0;
    *(uint8_t*)0x7fff00202134 = 0x0;
    *(uint8_t*)0x7fff00202133 = 0x0;
    *(uint8_t*)0x7fff00202132 = 0x0;
    *(uint8_t*)0x7fff00202131 = 0x0;
    *(uint128_t*)0x7fff00202130 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020214f = 0x0;
    *(uint8_t*)0x7fff0020214e = 0x0;
    *(uint8_t*)0x7fff0020214d = 0x0;
    *(uint8_t*)0x7fff0020214c = 0x0;
    *(uint8_t*)0x7fff0020214b = 0x0;
    *(uint8_t*)0x7fff0020214a = 0x0;
    *(uint8_t*)0x7fff00202149 = 0x0;
    *(uint8_t*)0x7fff00202148 = 0x0;
    *(uint8_t*)0x7fff00202147 = 0x0;
    *(uint8_t*)0x7fff00202146 = 0x0;
    *(uint8_t*)0x7fff00202145 = 0x0;
    *(uint8_t*)0x7fff00202144 = 0x0;
    *(uint8_t*)0x7fff00202143 = 0x0;
    *(uint8_t*)0x7fff00202142 = 0x0;
    *(uint8_t*)0x7fff00202141 = 0x0;
    *(uint128_t*)0x7fff00202140 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020215f = 0x0;
    *(uint8_t*)0x7fff0020215e = 0x0;
    *(uint8_t*)0x7fff0020215d = 0x0;
    *(uint8_t*)0x7fff0020215c = 0x0;
    *(uint8_t*)0x7fff0020215b = 0x0;
    *(uint8_t*)0x7fff0020215a = 0x0;
    *(uint8_t*)0x7fff00202159 = 0x0;
    *(uint8_t*)0x7fff00202158 = 0x0;
    *(uint8_t*)0x7fff00202157 = 0x0;
    *(uint8_t*)0x7fff00202156 = 0x0;
    *(uint8_t*)0x7fff00202155 = 0x0;
    *(uint8_t*)0x7fff00202154 = 0x0;
    *(uint8_t*)0x7fff00202153 = 0x0;
    *(uint8_t*)0x7fff00202152 = 0x0;
    *(uint8_t*)0x7fff00202151 = 0x0;
    *(uint128_t*)0x7fff00202150 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020216f = 0x0;
    *(uint8_t*)0x7fff0020216e = 0x0;
    *(uint8_t*)0x7fff0020216d = 0x0;
    *(uint8_t*)0x7fff0020216c = 0x0;
    *(uint8_t*)0x7fff0020216b = 0x0;
    *(uint8_t*)0x7fff0020216a = 0x0;
    *(uint8_t*)0x7fff00202169 = 0x0;
    *(uint8_t*)0x7fff00202168 = 0x0;
    *(uint8_t*)0x7fff00202167 = 0x0;
    *(uint8_t*)0x7fff00202166 = 0x0;
    *(uint8_t*)0x7fff00202165 = 0x0;
    *(uint8_t*)0x7fff00202164 = 0x0;
    *(uint8_t*)0x7fff00202163 = 0x0;
    *(uint8_t*)0x7fff00202162 = 0x0;
    *(uint8_t*)0x7fff00202161 = 0x0;
    *(uint128_t*)0x7fff00202160 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t353;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020217f = 0x0;
    *(uint8_t*)0x7fff0020217e = 0x0;
    *(uint8_t*)0x7fff0020217d = 0x0;
    *(uint8_t*)0x7fff0020217c = 0x0;
    *(uint8_t*)0x7fff0020217b = 0x0;
    *(uint8_t*)0x7fff0020217a = 0x0;
    *(uint8_t*)0x7fff00202179 = 0x0;
    *(uint8_t*)0x7fff00202178 = 0x0;
    *(uint8_t*)0x7fff00202177 = 0x0;
    *(uint8_t*)0x7fff00202176 = 0x0;
    *(uint8_t*)0x7fff00202175 = 0x0;
    *(uint8_t*)0x7fff00202174 = 0x0;
    *(uint8_t*)0x7fff00202173 = 0x0;
    *(uint8_t*)0x7fff00202172 = 0x0;
    *(uint8_t*)0x7fff00202171 = 0x0;
    *(uint128_t*)0x7fff00202170 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020218f = 0x0;
    *(uint8_t*)0x7fff0020218e = 0x0;
    *(uint8_t*)0x7fff0020218d = 0x0;
    *(uint8_t*)0x7fff0020218c = 0x0;
    *(uint8_t*)0x7fff0020218b = 0x0;
    *(uint8_t*)0x7fff0020218a = 0x0;
    *(uint8_t*)0x7fff00202189 = 0x0;
    *(uint8_t*)0x7fff00202188 = 0x0;
    *(uint8_t*)0x7fff00202187 = 0x0;
    *(uint8_t*)0x7fff00202186 = 0x0;
    *(uint8_t*)0x7fff00202185 = 0x0;
    *(uint8_t*)0x7fff00202184 = 0x0;
    *(uint8_t*)0x7fff00202183 = 0x0;
    *(uint8_t*)0x7fff00202182 = 0x0;
    *(uint8_t*)0x7fff00202181 = 0x0;
    *(uint128_t*)0x7fff00202180 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020219f = 0x0;
    *(uint8_t*)0x7fff0020219e = 0x0;
    *(uint8_t*)0x7fff0020219d = 0x0;
    *(uint8_t*)0x7fff0020219c = 0x0;
    *(uint8_t*)0x7fff0020219b = 0x0;
    *(uint8_t*)0x7fff0020219a = 0x0;
    *(uint8_t*)0x7fff00202199 = 0x0;
    *(uint8_t*)0x7fff00202198 = 0x0;
    *(uint8_t*)0x7fff00202197 = 0x0;
    *(uint8_t*)0x7fff00202196 = 0x0;
    *(uint8_t*)0x7fff00202195 = 0x0;
    *(uint8_t*)0x7fff00202194 = 0x0;
    *(uint8_t*)0x7fff00202193 = 0x0;
    *(uint8_t*)0x7fff00202192 = 0x0;
    *(uint8_t*)0x7fff00202191 = 0x0;
    *(uint128_t*)0x7fff00202190 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002021af = 0x0;
    *(uint8_t*)0x7fff002021ae = 0x0;
    *(uint8_t*)0x7fff002021ad = 0x0;
    *(uint8_t*)0x7fff002021ac = 0x0;
    *(uint8_t*)0x7fff002021ab = 0x0;
    *(uint8_t*)0x7fff002021aa = 0x0;
    *(uint8_t*)0x7fff002021a9 = 0x0;
    *(uint8_t*)0x7fff002021a8 = 0x0;
    *(uint8_t*)0x7fff002021a7 = 0x0;
    *(uint8_t*)0x7fff002021a6 = 0x0;
    *(uint8_t*)0x7fff002021a5 = 0x0;
    *(uint8_t*)0x7fff002021a4 = 0x0;
    *(uint8_t*)0x7fff002021a3 = 0x0;
    *(uint8_t*)0x7fff002021a2 = 0x0;
    *(uint8_t*)0x7fff002021a1 = 0x0;
    *(uint128_t*)0x7fff002021a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002021bf = 0x0;
    *(uint8_t*)0x7fff002021be = 0x0;
    *(uint8_t*)0x7fff002021bd = 0x0;
    *(uint8_t*)0x7fff002021bc = 0x0;
    *(uint8_t*)0x7fff002021bb = 0x0;
    *(uint8_t*)0x7fff002021ba = 0x0;
    *(uint8_t*)0x7fff002021b9 = 0x0;
    *(uint8_t*)0x7fff002021b8 = 0x0;
    *(uint8_t*)0x7fff002021b7 = 0x0;
    *(uint8_t*)0x7fff002021b6 = 0x0;
    *(uint8_t*)0x7fff002021b5 = 0x0;
    *(uint8_t*)0x7fff002021b4 = 0x0;
    *(uint8_t*)0x7fff002021b3 = 0x0;
    *(uint8_t*)0x7fff002021b2 = 0x0;
    *(uint8_t*)0x7fff002021b1 = 0x0;
    *(uint128_t*)0x7fff002021b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002021cf = 0x0;
    *(uint8_t*)0x7fff002021ce = 0x0;
    *(uint8_t*)0x7fff002021cd = 0x0;
    *(uint8_t*)0x7fff002021cc = 0x0;
    *(uint8_t*)0x7fff002021cb = 0x0;
    *(uint8_t*)0x7fff002021ca = 0x0;
    *(uint8_t*)0x7fff002021c9 = 0x0;
    *(uint8_t*)0x7fff002021c8 = 0x0;
    *(uint8_t*)0x7fff002021c7 = 0x0;
    *(uint8_t*)0x7fff002021c6 = 0x0;
    *(uint8_t*)0x7fff002021c5 = 0x0;
    *(uint8_t*)0x7fff002021c4 = 0x0;
    *(uint8_t*)0x7fff002021c3 = 0x0;
    *(uint8_t*)0x7fff002021c2 = 0x0;
    *(uint8_t*)0x7fff002021c1 = 0x0;
    *(uint128_t*)0x7fff002021c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002021df = 0x0;
    *(uint8_t*)0x7fff002021de = 0x0;
    *(uint8_t*)0x7fff002021dd = 0x0;
    *(uint8_t*)0x7fff002021dc = 0x0;
    *(uint8_t*)0x7fff002021db = 0x0;
    *(uint8_t*)0x7fff002021da = 0x0;
    *(uint8_t*)0x7fff002021d9 = 0x0;
    *(uint8_t*)0x7fff002021d8 = 0x0;
    *(uint8_t*)0x7fff002021d7 = 0x0;
    *(uint8_t*)0x7fff002021d6 = 0x0;
    *(uint8_t*)0x7fff002021d5 = 0x0;
    *(uint8_t*)0x7fff002021d4 = 0x0;
    *(uint8_t*)0x7fff002021d3 = 0x0;
    *(uint8_t*)0x7fff002021d2 = 0x0;
    *(uint8_t*)0x7fff002021d1 = 0x0;
    *(uint128_t*)0x7fff002021d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002021ef = 0x0;
    *(uint8_t*)0x7fff002021ee = 0x0;
    *(uint8_t*)0x7fff002021ed = 0x0;
    *(uint8_t*)0x7fff002021ec = 0x0;
    *(uint8_t*)0x7fff002021eb = 0x0;
    *(uint8_t*)0x7fff002021ea = 0x0;
    *(uint8_t*)0x7fff002021e9 = 0x0;
    *(uint8_t*)0x7fff002021e8 = 0x0;
    *(uint8_t*)0x7fff002021e7 = 0x0;
    *(uint8_t*)0x7fff002021e6 = 0x0;
    *(uint8_t*)0x7fff002021e5 = 0x0;
    *(uint8_t*)0x7fff002021e4 = 0x0;
    *(uint8_t*)0x7fff002021e3 = 0x0;
    *(uint8_t*)0x7fff002021e2 = 0x0;
    *(uint8_t*)0x7fff002021e1 = 0x0;
    *(uint128_t*)0x7fff002021e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t354;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002021ff = 0x0;
    *(uint8_t*)0x7fff002021fe = 0x0;
    *(uint8_t*)0x7fff002021fd = 0x0;
    *(uint8_t*)0x7fff002021fc = 0x0;
    *(uint8_t*)0x7fff002021fb = 0x0;
    *(uint8_t*)0x7fff002021fa = 0x0;
    *(uint8_t*)0x7fff002021f9 = 0x0;
    *(uint8_t*)0x7fff002021f8 = 0x0;
    *(uint8_t*)0x7fff002021f7 = 0x0;
    *(uint8_t*)0x7fff002021f6 = 0x0;
    *(uint8_t*)0x7fff002021f5 = 0x0;
    *(uint8_t*)0x7fff002021f4 = 0x0;
    *(uint8_t*)0x7fff002021f3 = 0x0;
    *(uint8_t*)0x7fff002021f2 = 0x0;
    *(uint8_t*)0x7fff002021f1 = 0x0;
    *(uint128_t*)0x7fff002021f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020220f = 0x0;
    *(uint8_t*)0x7fff0020220e = 0x0;
    *(uint8_t*)0x7fff0020220d = 0x0;
    *(uint8_t*)0x7fff0020220c = 0x0;
    *(uint8_t*)0x7fff0020220b = 0x0;
    *(uint8_t*)0x7fff0020220a = 0x0;
    *(uint8_t*)0x7fff00202209 = 0x0;
    *(uint8_t*)0x7fff00202208 = 0x0;
    *(uint8_t*)0x7fff00202207 = 0x0;
    *(uint8_t*)0x7fff00202206 = 0x0;
    *(uint8_t*)0x7fff00202205 = 0x0;
    *(uint8_t*)0x7fff00202204 = 0x0;
    *(uint8_t*)0x7fff00202203 = 0x0;
    *(uint8_t*)0x7fff00202202 = 0x0;
    *(uint8_t*)0x7fff00202201 = 0x0;
    *(uint128_t*)0x7fff00202200 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020221f = 0x0;
    *(uint8_t*)0x7fff0020221e = 0x0;
    *(uint8_t*)0x7fff0020221d = 0x0;
    *(uint8_t*)0x7fff0020221c = 0x0;
    *(uint8_t*)0x7fff0020221b = 0x0;
    *(uint8_t*)0x7fff0020221a = 0x0;
    *(uint8_t*)0x7fff00202219 = 0x0;
    *(uint8_t*)0x7fff00202218 = 0x0;
    *(uint8_t*)0x7fff00202217 = 0x0;
    *(uint8_t*)0x7fff00202216 = 0x0;
    *(uint8_t*)0x7fff00202215 = 0x0;
    *(uint8_t*)0x7fff00202214 = 0x0;
    *(uint8_t*)0x7fff00202213 = 0x0;
    *(uint8_t*)0x7fff00202212 = 0x0;
    *(uint8_t*)0x7fff00202211 = 0x0;
    *(uint128_t*)0x7fff00202210 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020222f = 0x0;
    *(uint8_t*)0x7fff0020222e = 0x0;
    *(uint8_t*)0x7fff0020222d = 0x0;
    *(uint8_t*)0x7fff0020222c = 0x0;
    *(uint8_t*)0x7fff0020222b = 0x0;
    *(uint8_t*)0x7fff0020222a = 0x0;
    *(uint8_t*)0x7fff00202229 = 0x0;
    *(uint8_t*)0x7fff00202228 = 0x0;
    *(uint8_t*)0x7fff00202227 = 0x0;
    *(uint8_t*)0x7fff00202226 = 0x0;
    *(uint8_t*)0x7fff00202225 = 0x0;
    *(uint8_t*)0x7fff00202224 = 0x0;
    *(uint8_t*)0x7fff00202223 = 0x0;
    *(uint8_t*)0x7fff00202222 = 0x0;
    *(uint8_t*)0x7fff00202221 = 0x0;
    *(uint128_t*)0x7fff00202220 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020223f = 0x0;
    *(uint8_t*)0x7fff0020223e = 0x0;
    *(uint8_t*)0x7fff0020223d = 0x0;
    *(uint8_t*)0x7fff0020223c = 0x0;
    *(uint8_t*)0x7fff0020223b = 0x0;
    *(uint8_t*)0x7fff0020223a = 0x0;
    *(uint8_t*)0x7fff00202239 = 0x0;
    *(uint8_t*)0x7fff00202238 = 0x0;
    *(uint8_t*)0x7fff00202237 = 0x0;
    *(uint8_t*)0x7fff00202236 = 0x0;
    *(uint8_t*)0x7fff00202235 = 0x0;
    *(uint8_t*)0x7fff00202234 = 0x0;
    *(uint8_t*)0x7fff00202233 = 0x0;
    *(uint8_t*)0x7fff00202232 = 0x0;
    *(uint8_t*)0x7fff00202231 = 0x0;
    *(uint128_t*)0x7fff00202230 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020224f = 0x0;
    *(uint8_t*)0x7fff0020224e = 0x0;
    *(uint8_t*)0x7fff0020224d = 0x0;
    *(uint8_t*)0x7fff0020224c = 0x0;
    *(uint8_t*)0x7fff0020224b = 0x0;
    *(uint8_t*)0x7fff0020224a = 0x0;
    *(uint8_t*)0x7fff00202249 = 0x0;
    *(uint8_t*)0x7fff00202248 = 0x0;
    *(uint8_t*)0x7fff00202247 = 0x0;
    *(uint8_t*)0x7fff00202246 = 0x0;
    *(uint8_t*)0x7fff00202245 = 0x0;
    *(uint8_t*)0x7fff00202244 = 0x0;
    *(uint8_t*)0x7fff00202243 = 0x0;
    *(uint8_t*)0x7fff00202242 = 0x0;
    *(uint8_t*)0x7fff00202241 = 0x0;
    *(uint128_t*)0x7fff00202240 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020225f = 0x0;
    *(uint8_t*)0x7fff0020225e = 0x0;
    *(uint8_t*)0x7fff0020225d = 0x0;
    *(uint8_t*)0x7fff0020225c = 0x0;
    *(uint8_t*)0x7fff0020225b = 0x0;
    *(uint8_t*)0x7fff0020225a = 0x0;
    *(uint8_t*)0x7fff00202259 = 0x0;
    *(uint8_t*)0x7fff00202258 = 0x0;
    *(uint8_t*)0x7fff00202257 = 0x0;
    *(uint8_t*)0x7fff00202256 = 0x0;
    *(uint8_t*)0x7fff00202255 = 0x0;
    *(uint8_t*)0x7fff00202254 = 0x0;
    *(uint8_t*)0x7fff00202253 = 0x0;
    *(uint8_t*)0x7fff00202252 = 0x0;
    *(uint8_t*)0x7fff00202251 = 0x0;
    *(uint128_t*)0x7fff00202250 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020226f = 0x0;
    *(uint8_t*)0x7fff0020226e = 0x0;
    *(uint8_t*)0x7fff0020226d = 0x0;
    *(uint8_t*)0x7fff0020226c = 0x0;
    *(uint8_t*)0x7fff0020226b = 0x0;
    *(uint8_t*)0x7fff0020226a = 0x0;
    *(uint8_t*)0x7fff00202269 = 0x0;
    *(uint8_t*)0x7fff00202268 = 0x0;
    *(uint8_t*)0x7fff00202267 = 0x0;
    *(uint8_t*)0x7fff00202266 = 0x0;
    *(uint8_t*)0x7fff00202265 = 0x0;
    *(uint8_t*)0x7fff00202264 = 0x0;
    *(uint8_t*)0x7fff00202263 = 0x0;
    *(uint8_t*)0x7fff00202262 = 0x0;
    *(uint8_t*)0x7fff00202261 = 0x0;
    *(uint128_t*)0x7fff00202260 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t355;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020227f = 0x0;
    *(uint8_t*)0x7fff0020227e = 0x0;
    *(uint8_t*)0x7fff0020227d = 0x0;
    *(uint8_t*)0x7fff0020227c = 0x0;
    *(uint8_t*)0x7fff0020227b = 0x0;
    *(uint8_t*)0x7fff0020227a = 0x0;
    *(uint8_t*)0x7fff00202279 = 0x0;
    *(uint8_t*)0x7fff00202278 = 0x0;
    *(uint8_t*)0x7fff00202277 = 0x0;
    *(uint8_t*)0x7fff00202276 = 0x0;
    *(uint8_t*)0x7fff00202275 = 0x0;
    *(uint8_t*)0x7fff00202274 = 0x0;
    *(uint8_t*)0x7fff00202273 = 0x0;
    *(uint8_t*)0x7fff00202272 = 0x0;
    *(uint8_t*)0x7fff00202271 = 0x0;
    *(uint128_t*)0x7fff00202270 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020228f = 0x0;
    *(uint8_t*)0x7fff0020228e = 0x0;
    *(uint8_t*)0x7fff0020228d = 0x0;
    *(uint8_t*)0x7fff0020228c = 0x0;
    *(uint8_t*)0x7fff0020228b = 0x0;
    *(uint8_t*)0x7fff0020228a = 0x0;
    *(uint8_t*)0x7fff00202289 = 0x0;
    *(uint8_t*)0x7fff00202288 = 0x0;
    *(uint8_t*)0x7fff00202287 = 0x0;
    *(uint8_t*)0x7fff00202286 = 0x0;
    *(uint8_t*)0x7fff00202285 = 0x0;
    *(uint8_t*)0x7fff00202284 = 0x0;
    *(uint8_t*)0x7fff00202283 = 0x0;
    *(uint8_t*)0x7fff00202282 = 0x0;
    *(uint8_t*)0x7fff00202281 = 0x0;
    *(uint128_t*)0x7fff00202280 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020229f = 0x0;
    *(uint8_t*)0x7fff0020229e = 0x0;
    *(uint8_t*)0x7fff0020229d = 0x0;
    *(uint8_t*)0x7fff0020229c = 0x0;
    *(uint8_t*)0x7fff0020229b = 0x0;
    *(uint8_t*)0x7fff0020229a = 0x0;
    *(uint8_t*)0x7fff00202299 = 0x0;
    *(uint8_t*)0x7fff00202298 = 0x0;
    *(uint8_t*)0x7fff00202297 = 0x0;
    *(uint8_t*)0x7fff00202296 = 0x0;
    *(uint8_t*)0x7fff00202295 = 0x0;
    *(uint8_t*)0x7fff00202294 = 0x0;
    *(uint8_t*)0x7fff00202293 = 0x0;
    *(uint8_t*)0x7fff00202292 = 0x0;
    *(uint8_t*)0x7fff00202291 = 0x0;
    *(uint128_t*)0x7fff00202290 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002022af = 0x0;
    *(uint8_t*)0x7fff002022ae = 0x0;
    *(uint8_t*)0x7fff002022ad = 0x0;
    *(uint8_t*)0x7fff002022ac = 0x0;
    *(uint8_t*)0x7fff002022ab = 0x0;
    *(uint8_t*)0x7fff002022aa = 0x0;
    *(uint8_t*)0x7fff002022a9 = 0x0;
    *(uint8_t*)0x7fff002022a8 = 0x0;
    *(uint8_t*)0x7fff002022a7 = 0x0;
    *(uint8_t*)0x7fff002022a6 = 0x0;
    *(uint8_t*)0x7fff002022a5 = 0x0;
    *(uint8_t*)0x7fff002022a4 = 0x0;
    *(uint8_t*)0x7fff002022a3 = 0x0;
    *(uint8_t*)0x7fff002022a2 = 0x0;
    *(uint8_t*)0x7fff002022a1 = 0x0;
    *(uint128_t*)0x7fff002022a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002022bf = 0x0;
    *(uint8_t*)0x7fff002022be = 0x0;
    *(uint8_t*)0x7fff002022bd = 0x0;
    *(uint8_t*)0x7fff002022bc = 0x0;
    *(uint8_t*)0x7fff002022bb = 0x0;
    *(uint8_t*)0x7fff002022ba = 0x0;
    *(uint8_t*)0x7fff002022b9 = 0x0;
    *(uint8_t*)0x7fff002022b8 = 0x0;
    *(uint8_t*)0x7fff002022b7 = 0x0;
    *(uint8_t*)0x7fff002022b6 = 0x0;
    *(uint8_t*)0x7fff002022b5 = 0x0;
    *(uint8_t*)0x7fff002022b4 = 0x0;
    *(uint8_t*)0x7fff002022b3 = 0x0;
    *(uint8_t*)0x7fff002022b2 = 0x0;
    *(uint8_t*)0x7fff002022b1 = 0x0;
    *(uint128_t*)0x7fff002022b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002022cf = 0x0;
    *(uint8_t*)0x7fff002022ce = 0x0;
    *(uint8_t*)0x7fff002022cd = 0x0;
    *(uint8_t*)0x7fff002022cc = 0x0;
    *(uint8_t*)0x7fff002022cb = 0x0;
    *(uint8_t*)0x7fff002022ca = 0x0;
    *(uint8_t*)0x7fff002022c9 = 0x0;
    *(uint8_t*)0x7fff002022c8 = 0x0;
    *(uint8_t*)0x7fff002022c7 = 0x0;
    *(uint8_t*)0x7fff002022c6 = 0x0;
    *(uint8_t*)0x7fff002022c5 = 0x0;
    *(uint8_t*)0x7fff002022c4 = 0x0;
    *(uint8_t*)0x7fff002022c3 = 0x0;
    *(uint8_t*)0x7fff002022c2 = 0x0;
    *(uint8_t*)0x7fff002022c1 = 0x0;
    *(uint128_t*)0x7fff002022c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002022df = 0x0;
    *(uint8_t*)0x7fff002022de = 0x0;
    *(uint8_t*)0x7fff002022dd = 0x0;
    *(uint8_t*)0x7fff002022dc = 0x0;
    *(uint8_t*)0x7fff002022db = 0x0;
    *(uint8_t*)0x7fff002022da = 0x0;
    *(uint8_t*)0x7fff002022d9 = 0x0;
    *(uint8_t*)0x7fff002022d8 = 0x0;
    *(uint8_t*)0x7fff002022d7 = 0x0;
    *(uint8_t*)0x7fff002022d6 = 0x0;
    *(uint8_t*)0x7fff002022d5 = 0x0;
    *(uint8_t*)0x7fff002022d4 = 0x0;
    *(uint8_t*)0x7fff002022d3 = 0x0;
    *(uint8_t*)0x7fff002022d2 = 0x0;
    *(uint8_t*)0x7fff002022d1 = 0x0;
    *(uint128_t*)0x7fff002022d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002022ef = 0x0;
    *(uint8_t*)0x7fff002022ee = 0x0;
    *(uint8_t*)0x7fff002022ed = 0x0;
    *(uint8_t*)0x7fff002022ec = 0x0;
    *(uint8_t*)0x7fff002022eb = 0x0;
    *(uint8_t*)0x7fff002022ea = 0x0;
    *(uint8_t*)0x7fff002022e9 = 0x0;
    *(uint8_t*)0x7fff002022e8 = 0x0;
    *(uint8_t*)0x7fff002022e7 = 0x0;
    *(uint8_t*)0x7fff002022e6 = 0x0;
    *(uint8_t*)0x7fff002022e5 = 0x0;
    *(uint8_t*)0x7fff002022e4 = 0x0;
    *(uint8_t*)0x7fff002022e3 = 0x0;
    *(uint8_t*)0x7fff002022e2 = 0x0;
    *(uint8_t*)0x7fff002022e1 = 0x0;
    *(uint128_t*)0x7fff002022e0 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t356;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002022ff = 0x0;
    *(uint8_t*)0x7fff002022fe = 0x0;
    *(uint8_t*)0x7fff002022fd = 0x0;
    *(uint8_t*)0x7fff002022fc = 0x0;
    *(uint8_t*)0x7fff002022fb = 0x0;
    *(uint8_t*)0x7fff002022fa = 0x0;
    *(uint8_t*)0x7fff002022f9 = 0x0;
    *(uint8_t*)0x7fff002022f8 = 0x0;
    *(uint8_t*)0x7fff002022f7 = 0x0;
    *(uint8_t*)0x7fff002022f6 = 0x0;
    *(uint8_t*)0x7fff002022f5 = 0x0;
    *(uint8_t*)0x7fff002022f4 = 0x0;
    *(uint8_t*)0x7fff002022f3 = 0x0;
    *(uint8_t*)0x7fff002022f2 = 0x0;
    *(uint8_t*)0x7fff002022f1 = 0x0;
    *(uint128_t*)0x7fff002022f0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020230f = 0x0;
    *(uint8_t*)0x7fff0020230e = 0x0;
    *(uint8_t*)0x7fff0020230d = 0x0;
    *(uint8_t*)0x7fff0020230c = 0x0;
    *(uint8_t*)0x7fff0020230b = 0x0;
    *(uint8_t*)0x7fff0020230a = 0x0;
    *(uint8_t*)0x7fff00202309 = 0x0;
    *(uint8_t*)0x7fff00202308 = 0x0;
    *(uint8_t*)0x7fff00202307 = 0x0;
    *(uint8_t*)0x7fff00202306 = 0x0;
    *(uint8_t*)0x7fff00202305 = 0x0;
    *(uint8_t*)0x7fff00202304 = 0x0;
    *(uint8_t*)0x7fff00202303 = 0x0;
    *(uint8_t*)0x7fff00202302 = 0x0;
    *(uint8_t*)0x7fff00202301 = 0x0;
    *(uint128_t*)0x7fff00202300 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020231f = 0x0;
    *(uint8_t*)0x7fff0020231e = 0x0;
    *(uint8_t*)0x7fff0020231d = 0x0;
    *(uint8_t*)0x7fff0020231c = 0x0;
    *(uint8_t*)0x7fff0020231b = 0x0;
    *(uint8_t*)0x7fff0020231a = 0x0;
    *(uint8_t*)0x7fff00202319 = 0x0;
    *(uint8_t*)0x7fff00202318 = 0x0;
    *(uint8_t*)0x7fff00202317 = 0x0;
    *(uint8_t*)0x7fff00202316 = 0x0;
    *(uint8_t*)0x7fff00202315 = 0x0;
    *(uint8_t*)0x7fff00202314 = 0x0;
    *(uint8_t*)0x7fff00202313 = 0x0;
    *(uint8_t*)0x7fff00202312 = 0x0;
    *(uint8_t*)0x7fff00202311 = 0x0;
    *(uint128_t*)0x7fff00202310 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020232f = 0x0;
    *(uint8_t*)0x7fff0020232e = 0x0;
    *(uint8_t*)0x7fff0020232d = 0x0;
    *(uint8_t*)0x7fff0020232c = 0x0;
    *(uint8_t*)0x7fff0020232b = 0x0;
    *(uint8_t*)0x7fff0020232a = 0x0;
    *(uint8_t*)0x7fff00202329 = 0x0;
    *(uint8_t*)0x7fff00202328 = 0x0;
    *(uint8_t*)0x7fff00202327 = 0x0;
    *(uint8_t*)0x7fff00202326 = 0x0;
    *(uint8_t*)0x7fff00202325 = 0x0;
    *(uint8_t*)0x7fff00202324 = 0x0;
    *(uint8_t*)0x7fff00202323 = 0x0;
    *(uint8_t*)0x7fff00202322 = 0x0;
    *(uint8_t*)0x7fff00202321 = 0x0;
    *(uint128_t*)0x7fff00202320 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020233f = 0x0;
    *(uint8_t*)0x7fff0020233e = 0x0;
    *(uint8_t*)0x7fff0020233d = 0x0;
    *(uint8_t*)0x7fff0020233c = 0x0;
    *(uint8_t*)0x7fff0020233b = 0x0;
    *(uint8_t*)0x7fff0020233a = 0x0;
    *(uint8_t*)0x7fff00202339 = 0x0;
    *(uint8_t*)0x7fff00202338 = 0x0;
    *(uint8_t*)0x7fff00202337 = 0x0;
    *(uint8_t*)0x7fff00202336 = 0x0;
    *(uint8_t*)0x7fff00202335 = 0x0;
    *(uint8_t*)0x7fff00202334 = 0x0;
    *(uint8_t*)0x7fff00202333 = 0x0;
    *(uint8_t*)0x7fff00202332 = 0x0;
    *(uint8_t*)0x7fff00202331 = 0x0;
    *(uint128_t*)0x7fff00202330 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020234f = 0x0;
    *(uint8_t*)0x7fff0020234e = 0x0;
    *(uint8_t*)0x7fff0020234d = 0x0;
    *(uint8_t*)0x7fff0020234c = 0x0;
    *(uint8_t*)0x7fff0020234b = 0x0;
    *(uint8_t*)0x7fff0020234a = 0x0;
    *(uint8_t*)0x7fff00202349 = 0x0;
    *(uint8_t*)0x7fff00202348 = 0x0;
    *(uint8_t*)0x7fff00202347 = 0x0;
    *(uint8_t*)0x7fff00202346 = 0x0;
    *(uint8_t*)0x7fff00202345 = 0x0;
    *(uint8_t*)0x7fff00202344 = 0x0;
    *(uint8_t*)0x7fff00202343 = 0x0;
    *(uint8_t*)0x7fff00202342 = 0x0;
    *(uint8_t*)0x7fff00202341 = 0x0;
    *(uint128_t*)0x7fff00202340 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020235f = 0x0;
    *(uint8_t*)0x7fff0020235e = 0x0;
    *(uint8_t*)0x7fff0020235d = 0x0;
    *(uint8_t*)0x7fff0020235c = 0x0;
    *(uint8_t*)0x7fff0020235b = 0x0;
    *(uint8_t*)0x7fff0020235a = 0x0;
    *(uint8_t*)0x7fff00202359 = 0x0;
    *(uint8_t*)0x7fff00202358 = 0x0;
    *(uint8_t*)0x7fff00202357 = 0x0;
    *(uint8_t*)0x7fff00202356 = 0x0;
    *(uint8_t*)0x7fff00202355 = 0x0;
    *(uint8_t*)0x7fff00202354 = 0x0;
    *(uint8_t*)0x7fff00202353 = 0x0;
    *(uint8_t*)0x7fff00202352 = 0x0;
    *(uint8_t*)0x7fff00202351 = 0x0;
    *(uint128_t*)0x7fff00202350 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020236f = 0x0;
    *(uint8_t*)0x7fff0020236e = 0x0;
    *(uint8_t*)0x7fff0020236d = 0x0;
    *(uint8_t*)0x7fff0020236c = 0x0;
    *(uint8_t*)0x7fff0020236b = 0x0;
    *(uint8_t*)0x7fff0020236a = 0x0;
    *(uint8_t*)0x7fff00202369 = 0x0;
    *(uint8_t*)0x7fff00202368 = 0x0;
    *(uint8_t*)0x7fff00202367 = 0x0;
    *(uint8_t*)0x7fff00202366 = 0x0;
    *(uint8_t*)0x7fff00202365 = 0x0;
    *(uint8_t*)0x7fff00202364 = 0x0;
    *(uint8_t*)0x7fff00202363 = 0x0;
    *(uint8_t*)0x7fff00202362 = 0x0;
    *(uint8_t*)0x7fff00202361 = 0x0;
    *(uint128_t*)0x7fff00202360 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t949;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020237f = 0x0;
    *(uint8_t*)0x7fff0020237e = 0x0;
    *(uint8_t*)0x7fff0020237d = 0x0;
    *(uint8_t*)0x7fff0020237c = 0x0;
    *(uint8_t*)0x7fff0020237b = 0x0;
    *(uint8_t*)0x7fff0020237a = 0x0;
    *(uint8_t*)0x7fff00202379 = 0x0;
    *(uint8_t*)0x7fff00202378 = 0x0;
    *(uint8_t*)0x7fff00202377 = 0x0;
    *(uint8_t*)0x7fff00202376 = 0x0;
    *(uint8_t*)0x7fff00202375 = 0x0;
    *(uint8_t*)0x7fff00202374 = 0x0;
    *(uint8_t*)0x7fff00202373 = 0x0;
    *(uint8_t*)0x7fff00202372 = 0x0;
    *(uint8_t*)0x7fff00202371 = 0x0;
    *(uint128_t*)0x7fff00202370 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020238f = 0x0;
    *(uint8_t*)0x7fff0020238e = 0x0;
    *(uint8_t*)0x7fff0020238d = 0x0;
    *(uint8_t*)0x7fff0020238c = 0x0;
    *(uint8_t*)0x7fff0020238b = 0x0;
    *(uint8_t*)0x7fff0020238a = 0x0;
    *(uint8_t*)0x7fff00202389 = 0x0;
    *(uint8_t*)0x7fff00202388 = 0x0;
    *(uint8_t*)0x7fff00202387 = 0x0;
    *(uint8_t*)0x7fff00202386 = 0x0;
    *(uint8_t*)0x7fff00202385 = 0x0;
    *(uint8_t*)0x7fff00202384 = 0x0;
    *(uint8_t*)0x7fff00202383 = 0x0;
    *(uint8_t*)0x7fff00202382 = 0x0;
    *(uint8_t*)0x7fff00202381 = 0x0;
    *(uint128_t*)0x7fff00202380 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020239f = 0x0;
    *(uint8_t*)0x7fff0020239e = 0x0;
    *(uint8_t*)0x7fff0020239d = 0x0;
    *(uint8_t*)0x7fff0020239c = 0x0;
    *(uint8_t*)0x7fff0020239b = 0x0;
    *(uint8_t*)0x7fff0020239a = 0x0;
    *(uint8_t*)0x7fff00202399 = 0x0;
    *(uint8_t*)0x7fff00202398 = 0x0;
    *(uint8_t*)0x7fff00202397 = 0x0;
    *(uint8_t*)0x7fff00202396 = 0x0;
    *(uint8_t*)0x7fff00202395 = 0x0;
    *(uint8_t*)0x7fff00202394 = 0x0;
    *(uint8_t*)0x7fff00202393 = 0x0;
    *(uint8_t*)0x7fff00202392 = 0x0;
    *(uint8_t*)0x7fff00202391 = 0x0;
    *(uint128_t*)0x7fff00202390 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002023af = 0x0;
    *(uint8_t*)0x7fff002023ae = 0x0;
    *(uint8_t*)0x7fff002023ad = 0x0;
    *(uint8_t*)0x7fff002023ac = 0x0;
    *(uint8_t*)0x7fff002023ab = 0x0;
    *(uint8_t*)0x7fff002023aa = 0x0;
    *(uint8_t*)0x7fff002023a9 = 0x0;
    *(uint8_t*)0x7fff002023a8 = 0x0;
    *(uint8_t*)0x7fff002023a7 = 0x0;
    *(uint8_t*)0x7fff002023a6 = 0x0;
    *(uint8_t*)0x7fff002023a5 = 0x0;
    *(uint8_t*)0x7fff002023a4 = 0x0;
    *(uint8_t*)0x7fff002023a3 = 0x0;
    *(uint8_t*)0x7fff002023a2 = 0x0;
    *(uint8_t*)0x7fff002023a1 = 0x0;
    *(uint128_t*)0x7fff002023a0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002023bf = 0x0;
    *(uint8_t*)0x7fff002023be = 0x0;
    *(uint8_t*)0x7fff002023bd = 0x0;
    *(uint8_t*)0x7fff002023bc = 0x0;
    *(uint8_t*)0x7fff002023bb = 0x0;
    *(uint8_t*)0x7fff002023ba = 0x0;
    *(uint8_t*)0x7fff002023b9 = 0x0;
    *(uint8_t*)0x7fff002023b8 = 0x0;
    *(uint8_t*)0x7fff002023b7 = 0x0;
    *(uint8_t*)0x7fff002023b6 = 0x0;
    *(uint8_t*)0x7fff002023b5 = 0x0;
    *(uint8_t*)0x7fff002023b4 = 0x0;
    *(uint8_t*)0x7fff002023b3 = 0x0;
    *(uint8_t*)0x7fff002023b2 = 0x0;
    *(uint8_t*)0x7fff002023b1 = 0x0;
    *(uint128_t*)0x7fff002023b0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002023cf = 0x0;
    *(uint8_t*)0x7fff002023ce = 0x0;
    *(uint8_t*)0x7fff002023cd = 0x0;
    *(uint8_t*)0x7fff002023cc = 0x0;
    *(uint8_t*)0x7fff002023cb = 0x0;
    *(uint8_t*)0x7fff002023ca = 0x0;
    *(uint8_t*)0x7fff002023c9 = 0x0;
    *(uint8_t*)0x7fff002023c8 = 0x0;
    *(uint8_t*)0x7fff002023c7 = 0x0;
    *(uint8_t*)0x7fff002023c6 = 0x0;
    *(uint8_t*)0x7fff002023c5 = 0x0;
    *(uint8_t*)0x7fff002023c4 = 0x0;
    *(uint8_t*)0x7fff002023c3 = 0x0;
    *(uint8_t*)0x7fff002023c2 = 0x0;
    *(uint8_t*)0x7fff002023c1 = 0x0;
    *(uint128_t*)0x7fff002023c0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002023df = 0x0;
    *(uint8_t*)0x7fff002023de = 0x0;
    *(uint8_t*)0x7fff002023dd = 0x0;
    *(uint8_t*)0x7fff002023dc = 0x0;
    *(uint8_t*)0x7fff002023db = 0x0;
    *(uint8_t*)0x7fff002023da = 0x0;
    *(uint8_t*)0x7fff002023d9 = 0x0;
    *(uint8_t*)0x7fff002023d8 = 0x0;
    *(uint8_t*)0x7fff002023d7 = 0x0;
    *(uint8_t*)0x7fff002023d6 = 0x0;
    *(uint8_t*)0x7fff002023d5 = 0x0;
    *(uint8_t*)0x7fff002023d4 = 0x0;
    *(uint8_t*)0x7fff002023d3 = 0x0;
    *(uint8_t*)0x7fff002023d2 = 0x0;
    *(uint8_t*)0x7fff002023d1 = 0x0;
    *(uint128_t*)0x7fff002023d0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002023ef = 0x0;
    *(uint8_t*)0x7fff002023ee = 0x0;
    *(uint8_t*)0x7fff002023ed = 0x0;
    *(uint8_t*)0x7fff002023ec = 0x0;
    *(uint8_t*)0x7fff002023eb = 0x0;
    *(uint8_t*)0x7fff002023ea = 0x0;
    *(uint8_t*)0x7fff002023e9 = 0x0;
    *(uint8_t*)0x7fff002023e8 = 0x0;
    *(uint8_t*)0x7fff002023e7 = 0x0;
    *(uint8_t*)0x7fff002023e6 = 0x0;
    *(uint8_t*)0x7fff002023e5 = 0x0;
    *(uint8_t*)0x7fff002023e4 = 0x0;
    *(uint8_t*)0x7fff002023e3 = 0x0;
    *(uint8_t*)0x7fff002023e2 = 0x0;
    *(uint8_t*)0x7fff002023e1 = 0x0;
    *(uint128_t*)0x7fff002023e0 = 0x0;
```
