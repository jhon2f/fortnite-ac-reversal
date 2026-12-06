# Devirtualized pseudocode — chain bdll_180397bc1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397bc1` |
| seed | `0x74a337c5333d5163` |
| insns_emulated | `4692` |
| expected_insns | `2369` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd420` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2216 |
| raw mem_writes | 6677 |
| stmts after lifting | 4551 |
| constant-only writes before fold | 2788 |
| constant-only writes after fold  | 2788 |
| byte-stores coalesced | 332 |
| stmts killed by DCE | 2085 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd422
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2978)
    t2 = -(v3573)
    t3 = (v3841 + v3573)
    t4 = (v4637 - v4600)
    t5 = (v4628 + v4639)
    t6 = (v4647 - v4622)
    t7 = (v4663 + v4655)
    t8 = (v4675 + v4639)
    t9 = (v4682 - v4622)
   t10 = (v4696 - v4692)
   t11 = (v4712 + v4704)
   t12 = (v4724 + v4692)
   t13 = (v4836 + v4635)
   t14 = (v4843 - v4810)
   t15 = (v4862 - v4830)
   t16 = (v4878 + v4870)
   t17 = (v5026 - v4612)
   t18 = (v5019 + v5028)
   t19 = (v5044 + v5036)
   t20 = (v5097 + v5028)
   t21 = (v5112 + v5104)
   t22 = (v5154 + v5028)
   t23 = (v5169 + v5161)
   t24 = (v5211 + v5028)
   t25 = (v5226 + v5218)
   t26 = (v7413 - v7411)
   t27 = (v7423 + v7415)
   t28 = (v7478 - v7480)
   t29 = (v7523 - v7480)
   t30 = (v7480 + v7515)
   t31 = (v7530 - v7515)
   t32 = (v7554 + v7546)
   t33 = (v7595 - v7587)
   t34 = (v7587 + v2945)
   t35 = (v7621 + v7613)
   t36 = (v7656 - v7663)
   t37 = (v7673 + v7665)
   t38 = -(v9092)
   t39 = (v10302 - v10251)
   t40 = (v10304 + v10291)
   t41 = (v10340 + v10332)
   t42 = zext<?>(v10389)
   t43 = zext<?>(v10392)
   t44 = (v10400 >> 0x1b)
   t45 = concat(0x0, ((v10418 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v10426)
   t47 = (v10435 << 0x1b)
   t48 = (v10393 | v10437)
   t49 = (v10451 >> 0x36)
   t50 = concat(0x0, ((v10472 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v10476)
   t52 = zext<?>(v10484)
   t53 = (v10493 & v10444)
   t54 = (v10485 << 0x36)
   t55 = (v10495 | v10502)
   t56 = -(v10516)
   t57 = -((v10300 + zext<?>(v10520)))
   t58 = (v10518 + v9924)
   t59 = (v10526 + zext<?>(v10536))
   t60 = (v10300 + zext<?>(v10586))
   t61 = (v10641 - v10592)
   t62 = (v10689 - (v10615 + zext<?>(v10683)))
   t63 = (v10691 - zext<?>(v10850))
   t64 = (v10607 + zext<?>(v10891))
   t65 = (v10931 ^ v10927)
   t66 = (v10933 * v10927)
   t67 = (v10944 >> 0x3c)
   t68 = (v10970 >> 0x20)
   t69 = zext<?>(v10981)
   t70 = (v10974 >> (zext<64>(extract<7:0>(v10946)) & 0x3f))
   t71 = (v10984 ^ v10940)
   t72 = (v11000 ^ v10998)
   t73 = (v11004 * v10998)
   t74 = (v11015 >> 0x3c)
   t75 = (v11024 >> 0x20)
   t76 = zext<?>(v11035)
   t77 = (v11028 >> (zext<64>(extract<7:0>(v11017)) & 0x3f))
   t78 = (v10991 * v10927)
   t79 = (v11051 ^ v11049)
   t80 = (v11053 * v11049)
   t81 = (v11064 >> 0x3c)
   t82 = (v11073 >> 0x20)
   t83 = zext<?>(v11084)
   t84 = (v11077 >> (zext<64>(extract<7:0>(v11066)) & 0x3f))
   t85 = (v11038 ^ v11011)
   t86 = (v11094 * v10998)
   t87 = (v11087 ^ v11060)
   t88 = (v11105 * v11049)
   t89 = (v11045 ^ v11101)
   t90 = (v11134 + v11116)
   t91 = (v11112 ^ v11101)
   t92 = concat(0x0, ((v11166 == 1) ? 0x1 : 0x0))
   t93 = (v11196 ^ v11183)
   t94 = (v11198 * v11183)
   t95 = (v11209 >> 0x3c)
   t96 = (v11218 >> 0x20)
   t97 = zext<?>(v11229)
   t98 = (v11222 >> (zext<64>(extract<7:0>(v11211)) & 0x3f))
   t99 = concat(extract<63:8>(v11211), 0x20)
  t100 = (v11232 ^ v11205)
  t101 = (v11247 * v11183)
  t102 = (v11254 ^ v11101)
  t103 = concat(0x0, ((v11280 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v11284)
  t105 = (v11296 ^ v11294)
  t106 = (v11298 * v11294)
  t107 = (v11309 >> 0x3c)
  t108 = (v11318 >> 0x20)
  t109 = zext<?>(v11329)
  t110 = (v11322 >> (zext<64>(extract<7:0>(v11311)) & 0x3f))
  t111 = (v11332 ^ v11305)
  t112 = (v11339 * v11294)
  t113 = (v11346 ^ v11101)
  t114 = zext<?>(v11357)
  t115 = concat(0x0, ((v11389 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v11393)
  t117 = concat(extract<63:8>(v11002), 0x80)
  t118 = zext<?>(v11433)
  t119 = zext<?>(v11489)
  t120 = zext<?>(v11521)
  t121 = (v11136 * v11522)
  t122 = (v11555 - v11540)
  t123 = zext<?>(v11653)
  t124 = zext<?>(v11760)
  t125 = zext<?>(v11867)
  t126 = (v11897 - v11904)
  t127 = (v11920 + v11912)
  t128 = (v12206 - v12019)
  t129 = zext<?>(v12255)
  t130 = zext<?>(v12258)
  t131 = zext<?>(v12261)
  t132 = (v12434 - v12208)
  t133 = (v12468 + v12449)
  t134 = (v12741 - v12733)
  t135 = (v12944 - v12731)
  t136 = (v12978 + v12970)
  t137 = (v12733 + v10701)
  t138 = (v13004 + v12996)
  t139 = zext<?>(v13065)
  t140 = zext<?>(v13073)
  t141 = (v13083 - v13081)
  t142 = zext<?>(v13155)
  t143 = zext<?>(v13163)
  t144 = (v13171 * v13085)
  t145 = (v13178 + v13081)
  t146 = (v13225 - v13218)
  t147 = (v13235 + v13227)
  t148 = (v13247 * v13237)
  t149 = (v13218 + v13249)
  t150 = (v13255 - v13262)
  t151 = (v13278 + v13270)
  t152 = (v13237 - v13294)
  t153 = (v13320 - v13262)
  t154 = (v13351 + v13343)
  t155 = (v13367 - v13262)
  t156 = (v13436 + v13428)
  t157 = (v13500 + v13492)
  t158 = (v13526 - v13528)
  t159 = (v13568 * v13530)
  t160 = zext<?>(v13579)
  t161 = concat(extract<63:8>(v13580), (((v11280 == 1) ? 0x1 : 0x0) & v11180))
  t162 = zext<?>(v13590)
  t163 = zext<?>(v13593)
  t164 = (v13575 + v13528)
  t165 = -(v13528)
  t166 = -((v13524 + zext<?>(v13633)))
  t167 = (v13660 * v13641)
  t168 = (v13594 * v13631)
  t169 = (v13528 + v13666)
  t170 = ((v13678 + v13524) + zext<?>(v13672))
  t171 = (v13708 - v13666)
  t172 = (v13718 - (v13662 + zext<?>(v13712)))
  t173 = (v13680 + zext<?>(v13749))
  t174 = (v13631 - v13666)
  t175 = (v13879 - (v13662 + zext<?>(v13873)))
  t176 = (v13881 - zext<?>(v13891))
  t177 = (v13755 + zext<?>(v13928))
  t178 = -(v14124)
  t179 = -(zext<?>(v14128))
  t180 = -(v14122)
  t181 = -(zext<?>(v14159))
  t182 = (v14190 * v14169)
  t183 = (v14188 * v14157)
  t184 = -(v14215)
  t185 = -((v14192 + zext<?>(v14219)))
  t186 = (v14126 - v14198)
  t187 = (v14136 - (v14192 + zext<?>(v14235)))
  t188 = (v14257 + zext<?>(v14251))
  t189 = (v14225 - zext<?>(v14277))
  t190 = (v14275 + v14213)
  t191 = ((v14283 + v14196) + zext<?>(v14293))
  t192 = (v14309 + v14233)
  t193 = ((v14336 + v14241) + zext<?>(v14330))
  t194 = (v14338 - zext<?>(v14348))
  t195 = (v14354 - zext<?>(v14364))
  t196 = (v14378 + v14362)
  t197 = ((v14388 + v14370) + zext<?>(v14382))
  t198 = (v14414 - zext<?>(v14408))
  t199 = (v14416 - zext<?>(v14426))
  t200 = zext<?>(v14462)
  t201 = (v14460 + v14198)
  t202 = ((v14468 + v14192) + zext<?>(v14489))
  t203 = (v14495 + zext<?>(v14505))
  t204 = (v14511 + zext<?>(v14521))
  t205 = (v14527 + zext<?>(v14537))
  t206 = (v14575 - v14577)
  t207 = (v14593 - v14577)
  t208 = (v14613 + v14611)
  t209 = (v14577 + v10701)
  t210 = (v14639 + v14631)
  t211 = (v14674 * v14676)
  t212 = (v14682 * v14676)
  t213 = (v14688 + v14684)
  t214 = (v14710 + v14702)
  t215 = (v14732 + v14724)
  t216 = (v14754 + v14746)
  t217 = (v14776 + v14768)
  t218 = (v14798 + v14790)
  t219 = (v14678 + v9245)
  t220 = (v14868 + v14860)
  t221 = (v14870 + v13031)
  t222 = zext<?>(v14960)
  t223 = zext<?>(v14971)
  t224 = (v15078 * v15076)
  t225 = (v15084 >> 0x20)
  t226 = (v15093 >> 0x3c)
  t227 = (v15086 >> (zext<64>(extract<7:0>(v15095)) & 0x3f))
  t228 = (v15102 ^ v15080)
  t229 = (v15109 * v15076)
  t230 = (v15116 ^ v15074)
  t231 = (v15127 * v15120)
  t232 = -(v15129)
  t233 = (v15145 * v15120)
  t234 = -(v15147)
  t235 = (v15163 * v15120)
  t236 = -(v15165)
  t237 = (v15181 * v15120)
  t238 = -(v15183)
  t239 = (v15199 * v15120)
  t240 = (v15205 ^ v15074)
  t241 = (v15207 ^ v15201)
  t242 = (v15221 * v15120)
  t243 = (v15227 - v15223)
  t244 = extract<63:56>(v2059)
  t245 = extract<55:48>(v2059)
  t246 = extract<47:40>(v2059)
  t247 = extract<39:32>(v2059)
  t248 = extract<31:24>(v2059)
  t249 = extract<23:16>(v2059)
  t250 = extract<15:8>(v2059)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2051)
  t294 = extract<55:48>(v2051)
  t295 = extract<47:40>(v2051)
  t296 = extract<39:32>(v2051)
  t297 = extract<31:24>(v2051)
  t298 = extract<23:16>(v2051)
  t299 = extract<15:8>(v2051)
  t300 = extract<63:56>(v2247)
  t301 = extract<55:48>(v2247)
  t302 = extract<47:40>(v2247)
  t303 = extract<39:32>(v2247)
  t304 = extract<31:24>(v2247)
  t305 = extract<23:16>(v2247)
  t306 = extract<15:8>(v2247)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2999)
  t329 = extract<55:48>(v2999)
  t330 = extract<47:40>(v2999)
  t331 = extract<39:32>(v2999)
  t332 = extract<31:24>(v2999)
  t333 = extract<23:16>(v2999)
  t334 = extract<15:8>(v2999)
  t335 = extract<63:56>(v3443)
  t336 = extract<55:48>(v3443)
  t337 = extract<47:40>(v3443)
  t338 = extract<39:32>(v3443)
  t339 = extract<31:24>(v3443)
  t340 = extract<23:16>(v3443)
  t341 = extract<15:8>(v3443)
  t342 = extract<63:56>(v3469)
  t343 = extract<55:48>(v3469)
  t344 = extract<47:40>(v3469)
  t345 = extract<39:32>(v3469)
  t346 = extract<31:24>(v3469)
  t347 = extract<23:16>(v3469)
  t348 = extract<15:8>(v3469)
  t349 = extract<63:56>(v3482)
  t350 = extract<55:48>(v3482)
  t351 = extract<47:40>(v3482)
  t352 = extract<39:32>(v3482)
  t353 = extract<31:24>(v3482)
  t354 = extract<23:16>(v3482)
  t355 = extract<15:8>(v3482)
  t356 = extract<63:56>(v3495)
  t357 = extract<55:48>(v3495)
  t358 = extract<47:40>(v3495)
  t359 = extract<39:32>(v3495)
  t360 = extract<31:24>(v3495)
  t361 = extract<23:16>(v3495)
  t362 = extract<15:8>(v3495)
  t363 = extract<63:56>(v3508)
  t364 = extract<55:48>(v3508)
  t365 = extract<47:40>(v3508)
  t366 = extract<39:32>(v3508)
  t367 = extract<31:24>(v3508)
  t368 = extract<23:16>(v3508)
  t369 = extract<15:8>(v3508)
  t370 = extract<63:56>(v3845)
  t371 = extract<55:48>(v3845)
  t372 = extract<47:40>(v3845)
  t373 = extract<39:32>(v3845)
  t374 = extract<31:24>(v3845)
  t375 = extract<23:16>(v3845)
  t376 = extract<15:8>(v3845)
  t377 = extract<63:56>(v4843)
  t378 = extract<55:48>(v4843)
  t379 = extract<47:40>(v4843)
  t380 = extract<39:32>(v4843)
  t381 = extract<31:24>(v4843)
  t382 = extract<23:16>(v4843)
  t383 = extract<15:8>(v4843)
  t384 = extract<63:56>(v5046)
  t385 = extract<55:48>(v5046)
  t386 = extract<47:40>(v5046)
  t387 = extract<39:32>(v5046)
  t388 = extract<31:24>(v5046)
  t389 = extract<23:16>(v5046)
  t390 = extract<15:8>(v5046)
  t391 = extract<63:56>(v7446)
  t392 = extract<55:48>(v7446)
  t393 = extract<47:40>(v7446)
  t394 = extract<39:32>(v7446)
  t395 = extract<31:24>(v7446)
  t396 = extract<23:16>(v7446)
  t397 = extract<15:8>(v7446)
  t398 = extract<63:56>(v7568)
  t399 = extract<55:48>(v7568)
  t400 = extract<47:40>(v7568)
  t401 = extract<39:32>(v7568)
  t402 = extract<31:24>(v7568)
  t403 = extract<23:16>(v7568)
  t404 = extract<15:8>(v7568)
  t405 = extract<63:56>(v7635)
  t406 = extract<55:48>(v7635)
  t407 = extract<47:40>(v7635)
  t408 = extract<39:32>(v7635)
  t409 = extract<31:24>(v7635)
  t410 = extract<23:16>(v7635)
  t411 = extract<15:8>(v7635)
  t412 = extract<63:56>(v7687)
  t413 = extract<55:48>(v7687)
  t414 = extract<47:40>(v7687)
  t415 = extract<39:32>(v7687)
  t416 = extract<31:24>(v7687)
  t417 = extract<23:16>(v7687)
  t418 = extract<15:8>(v7687)
  t419 = extract<63:56>(v8306)
  t420 = extract<55:48>(v8306)
  t421 = extract<47:40>(v8306)
  t422 = extract<39:32>(v8306)
  t423 = extract<31:24>(v8306)
  t424 = extract<23:16>(v8306)
  t425 = extract<15:8>(v8306)
  t426 = extract<63:56>(v9121)
  t427 = extract<55:48>(v9121)
  t428 = extract<47:40>(v9121)
  t429 = extract<39:32>(v9121)
  t430 = extract<31:24>(v9121)
  t431 = extract<23:16>(v9121)
  t432 = extract<15:8>(v9121)
  t433 = extract<31:0>((0x10 + v10300))
  t434 = (v10389 & 0x7ffffff)
  t435 = (v10392 - 0x10)
  t436 = (extract<31:0>(v10402) + extract<31:0>(v10424))
  t437 = (v10426 & 0x7ffffff)
  t438 = (extract<31:0>(v10474) & extract<31:0>(v10424))
  t439 = (v10476 + extract<31:0>(v10453))
  t440 = extract<63:56>(v10534)
  t441 = extract<55:48>(v10534)
  t442 = extract<47:40>(v10534)
  t443 = extract<39:32>(v10534)
  t444 = extract<31:24>(v10534)
  t445 = extract<23:16>(v10534)
  t446 = extract<15:8>(v10534)
  t447 = extract<63:56>(v10553)
  t448 = extract<55:48>(v10553)
  t449 = extract<47:40>(v10553)
  t450 = extract<39:32>(v10553)
  t451 = extract<31:24>(v10553)
  t452 = extract<23:16>(v10553)
  t453 = extract<15:8>(v10553)
  t454 = extract<63:56>(v10509)
  t455 = extract<55:48>(v10509)
  t456 = extract<47:40>(v10509)
  t457 = extract<39:32>(v10509)
  t458 = extract<31:24>(v10509)
  t459 = extract<23:16>(v10509)
  t460 = extract<15:8>(v10509)
  t461 = extract<63:56>(v10714)
  t462 = extract<55:48>(v10714)
  t463 = extract<47:40>(v10714)
  t464 = extract<39:32>(v10714)
  t465 = extract<31:24>(v10714)
  t466 = extract<23:16>(v10714)
  t467 = extract<15:8>(v10714)
  t468 = extract<63:56>(v10727)
  t469 = extract<55:48>(v10727)
  t470 = extract<47:40>(v10727)
  t471 = extract<39:32>(v10727)
  t472 = extract<31:24>(v10727)
  t473 = extract<23:16>(v10727)
  t474 = extract<15:8>(v10727)
  t475 = extract<63:56>(v10740)
  t476 = extract<55:48>(v10740)
  t477 = extract<47:40>(v10740)
  t478 = extract<39:32>(v10740)
  t479 = extract<31:24>(v10740)
  t480 = extract<23:16>(v10740)
  t481 = extract<15:8>(v10740)
  t482 = extract<63:56>(v10831)
  t483 = extract<55:48>(v10831)
  t484 = extract<47:40>(v10831)
  t485 = extract<39:32>(v10831)
  t486 = extract<31:24>(v10831)
  t487 = extract<23:16>(v10831)
  t488 = extract<15:8>(v10831)
  t489 = extract<63:56>(v10889)
  t490 = extract<55:48>(v10889)
  t491 = extract<47:40>(v10889)
  t492 = extract<39:32>(v10889)
  t493 = extract<31:24>(v10889)
  t494 = extract<23:16>(v10889)
  t495 = extract<15:8>(v10889)
  t496 = extract<63:56>(v10908)
  t497 = extract<55:48>(v10908)
  t498 = extract<47:40>(v10908)
  t499 = extract<39:32>(v10908)
  t500 = extract<31:24>(v10908)
  t501 = extract<23:16>(v10908)
  t502 = extract<15:8>(v10908)
  t503 = extract<31:0>(v10946)
  t504 = extract<31:0>(v11017)
  t505 = extract<31:0>(v11066)
  t506 = extract<63:56>(v11116)
  t507 = extract<55:48>(v11116)
  t508 = extract<47:40>(v11116)
  t509 = extract<39:32>(v11116)
  t510 = extract<31:24>(v11116)
  t511 = extract<23:16>(v11116)
  t512 = extract<15:8>(v11116)
  t513 = (v11144 - v11151)
  t514 = extract<31:0>(v11174)
  t515 = extract<63:56>(v11002)
  t516 = extract<55:48>(v11002)
  t517 = extract<47:40>(v11002)
  t518 = extract<39:32>(v11002)
  t519 = extract<31:24>(v11002)
  t520 = extract<23:16>(v11002)
  t521 = extract<15:8>(v11002)
  t522 = extract<31:0>(v11211)
  t523 = (v11258 - v11265)
  t524 = extract<31:0>(v11282)
  t525 = extract<31:0>(v11311)
  t526 = (v11284 & extract<31:0>(v11174))
  t527 = extract<31:24>(v11357)
  t528 = extract<23:16>(v11357)
  t529 = extract<15:8>(v11357)
  t530 = (v11350 - v11374)
  t531 = extract<31:0>(v11391)
  t532 = extract<31:0>(v11431)
  t533 = (v11357 & v11393)
  t534 = extract<63:56>(v11522)
  t535 = extract<55:48>(v11522)
  t536 = extract<47:40>(v11522)
  t537 = extract<39:32>(v11522)
  t538 = extract<31:24>(v11521)
  t539 = extract<23:16>(v11521)
  t540 = extract<15:8>(v11521)
  t541 = extract<63:56>(v12019)
  t542 = extract<55:48>(v12019)
  t543 = extract<47:40>(v12019)
  t544 = extract<39:32>(v12019)
  t545 = extract<31:24>(v12019)
  t546 = extract<23:16>(v12019)
  t547 = extract<15:8>(v12019)
  t548 = concat(0x0, v10908)
  t549 = concat(0x0, v10889)
  t550 = concat(v10908, v10889)
  t551 = extract<7:0>(v10908)
  t552 = extract<63:56>(v13031)
  t553 = extract<55:48>(v13031)
  t554 = extract<47:40>(v13031)
  t555 = extract<39:32>(v13031)
  t556 = extract<31:24>(v13031)
  t557 = extract<23:16>(v13031)
  t558 = extract<15:8>(v13031)
  t559 = (0x87 & extract<31:0>(v11391))
  t560 = (v13065 & v11357)
  t561 = (v13073 & 0x87)
  t562 = (v13155 & 0x1)
  t563 = extract<63:56>(v13039)
  t564 = extract<55:48>(v13039)
  t565 = extract<47:40>(v13039)
  t566 = extract<39:32>(v13039)
  t567 = extract<31:24>(v13039)
  t568 = extract<23:16>(v13039)
  t569 = extract<15:8>(v13039)
  t570 = extract<63:56>(v13182)
  t571 = extract<55:48>(v13182)
  t572 = extract<47:40>(v13182)
  t573 = extract<39:32>(v13182)
  t574 = extract<31:24>(v13182)
  t575 = extract<23:16>(v13182)
  t576 = extract<15:8>(v13182)
  t577 = (((v11280 == 1) ? 0x1 : 0x0) & v11180)
  t578 = zext<?>(v13589)
  t579 = (v13590 & extract<31:0>(v11391))
  t580 = extract<63:56>(v13594)
  t581 = extract<55:48>(v13594)
  t582 = extract<47:40>(v13594)
  t583 = extract<39:32>(v13594)
  t584 = extract<31:24>(v13593)
  t585 = extract<23:16>(v13593)
  t586 = extract<15:8>(v13593)
  t587 = extract<63:56>(v13641)
  t588 = extract<55:48>(v13641)
  t589 = extract<47:40>(v13641)
  t590 = extract<39:32>(v13641)
  t591 = extract<31:24>(v13641)
  t592 = extract<23:16>(v13641)
  t593 = extract<15:8>(v13641)
  t594 = extract<63:56>(v13516)
  t595 = extract<55:48>(v13516)
  t596 = extract<47:40>(v13516)
  t597 = extract<39:32>(v13516)
  t598 = extract<31:24>(v13516)
  t599 = extract<23:16>(v13516)
  t600 = extract<15:8>(v13516)
  t601 = extract<63:56>(v13621)
  t602 = extract<55:48>(v13621)
  t603 = extract<47:40>(v13621)
  t604 = extract<39:32>(v13621)
  t605 = extract<31:24>(v13621)
  t606 = extract<23:16>(v13621)
  t607 = extract<15:8>(v13621)
  t608 = extract<63:56>(v13934)
  t609 = extract<55:48>(v13934)
  t610 = extract<47:40>(v13934)
  t611 = extract<39:32>(v13934)
  t612 = extract<31:24>(v13934)
  t613 = extract<23:16>(v13934)
  t614 = extract<15:8>(v13934)
  t615 = extract<63:56>(v13926)
  t616 = extract<55:48>(v13926)
  t617 = extract<47:40>(v13926)
  t618 = extract<39:32>(v13926)
  t619 = extract<31:24>(v13926)
  t620 = extract<23:16>(v13926)
  t621 = extract<15:8>(v13926)
  t622 = extract<63:56>(v14198)
  t623 = extract<55:48>(v14198)
  t624 = extract<47:40>(v14198)
  t625 = extract<39:32>(v14198)
  t626 = extract<31:24>(v14198)
  t627 = extract<23:16>(v14198)
  t628 = extract<15:8>(v14198)
  t629 = extract<63:56>(v14543)
  t630 = extract<55:48>(v14543)
  t631 = extract<47:40>(v14543)
  t632 = extract<39:32>(v14543)
  t633 = extract<31:24>(v14543)
  t634 = extract<23:16>(v14543)
  t635 = extract<15:8>(v14543)
  t636 = extract<63:56>(v14535)
  t637 = extract<55:48>(v14535)
  t638 = extract<47:40>(v14535)
  t639 = extract<39:32>(v14535)
  t640 = extract<31:24>(v14535)
  t641 = extract<23:16>(v14535)
  t642 = extract<15:8>(v14535)
  t643 = extract<63:56>(v14655)
  t644 = extract<55:48>(v14655)
  t645 = extract<47:40>(v14655)
  t646 = extract<39:32>(v14655)
  t647 = extract<31:24>(v14655)
  t648 = extract<23:16>(v14655)
  t649 = extract<15:8>(v14655)
  t650 = concat(v13954, v13955, v13956, v13957, v13958, v13959, v13960, v13961, v13965, v13966, v13967, v13968, v13969, v13970, v13971, v13972)
  t651 = concat(v14552, v14553, v14554, v14555, v14556, v14557, v14558, v14559, v14563, v14564, v14565, v14566, v14567, v14568, v14569, v14570)
  t652 = extract<63:56>(v14934)
  t653 = extract<55:48>(v14934)
  t654 = extract<47:40>(v14934)
  t655 = extract<39:32>(v14934)
  t656 = extract<31:24>(v14934)
  t657 = extract<23:16>(v14934)
  t658 = extract<15:8>(v14934)
  t659 = extract<63:56>(v14938)
  t660 = extract<55:48>(v14938)
  t661 = extract<47:40>(v14938)
  t662 = extract<39:32>(v14938)
  t663 = extract<31:24>(v14938)
  t664 = extract<23:16>(v14938)
  t665 = extract<15:8>(v14938)
  t666 = extract<63:56>(v14954)
  t667 = extract<55:48>(v14954)
  t668 = extract<47:40>(v14954)
  t669 = extract<39:32>(v14954)
  t670 = extract<31:24>(v14954)
  t671 = extract<23:16>(v14954)
  t672 = extract<15:8>(v14954)
  t673 = extract<63:56>(v14912)
  t674 = extract<55:48>(v14912)
  t675 = extract<47:40>(v14912)
  t676 = extract<39:32>(v14912)
  t677 = extract<31:24>(v14912)
  t678 = extract<23:16>(v14912)
  t679 = extract<15:8>(v14912)
  t680 = extract<63:56>(v14946)
  t681 = extract<55:48>(v14946)
  t682 = extract<47:40>(v14946)
  t683 = extract<39:32>(v14946)
  t684 = extract<31:24>(v14946)
  t685 = extract<23:16>(v14946)
  t686 = extract<15:8>(v14946)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a75d1b: mov rax, qword ptr [r12]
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

    // 0x1811bd166: or rdx, rcx
    rdx = v3287;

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

    // 0x1811bd26e: imul r11, rcx
    r11 = v3323;

    // 0x1811bd272: mov r9, rcx
    r9 = v3616;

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
    rax = v3759;

    // 0x1811bd2e0: mov rcx, rsi
    rcx = v3020;

    // 0x1811bd2ec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2866;

    // 0x1811bd2f0: imul rax, rdx
    rax = v3775;

    // 0x1811bd2fa: mov rax, rsi
    rax = v3020;

    // 0x1811bd2fd: sub rax, r12
    rax = t2;

    // 0x1811bd300: imul rax, rdx
    rax = v3833;

    // 0x1811bd304: add rax, r12
    rax = t3;

    // 0x1811bd307: mov r15, qword ptr [rbp - 0x48]
    r15 = v2836;

    // 0x1811bd31a: sub rdi, rsi
    rdi = v3870;

    // 0x1811bd31d: imul rdi, r9
    rdi = v3872;

    // 0x1811bd321: mov r8, qword ptr [rbp - 0x40]
    r8 = v2796;

    // 0x1811bd328: add rdi, rsi
    rdi = v3880;

    // 0x1811bd32b: imul r8, r14
    r8 = v3886;

    // 0x1811bd34a: add r12, rax
    r12 = v3951;

    // 0x1811bd350: imul r12, rdx
    r12 = v3967;

    // 0x1811bd354: mov r14, rdx
    r14 = v3809;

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

    // 0x1811bd3b0: add rax, rcx
    rax = v4101;

    // 0x1811bd3c3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2817;

    // 0x1811bd3ca: mov r9, rdx
    r9 = v3991;

    // 0x1811bd3cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3456;

    // 0x1811bd3d7: mov rsi, r9
    rsi = v4155;

    // 0x1811bd3fa: imul r8, r14
    r8 = v4175;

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

    // 0x1811bd450: imul rax, rdx
    rax = v4292;

    // 0x1811bd45b: mov rsi, r11
    rsi = v4306;

    // 0x1811bd467: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd46e: imul rsi, r15
    rsi = v4326;

    // 0x1811bd491: or rcx, rax
    rcx = v4363;

    // 0x1811bd494: mov rax, rbx
    rax = v4288;

    // 0x1811bd49a: imul rax, rdx
    rax = v4404;

    // 0x1811bd49e: mov rsi, r11
    rsi = v4306;

    // 0x1811bd4aa: imul rsi, r15
    rsi = v4434;

    // 0x1811bd4d7: or r10, r8
    r10 = v4472;

    // 0x1811bd4da: mov rax, r11
    rax = v4306;

    // 0x1811bd4f9: mov rax, qword ptr [rbp - 0x40]
    rax = v3906;

    // 0x1811bd504: mov rcx, rax
    rcx = v4547;

    // 0x1811bd507: mov rax, r14
    rax = v4262;

    // 0x1811bd511: or rax, rcx
    rax = v4562;

    // 0x1811bd517: imul rbx, rdx
    rbx = v4588;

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
    rcx = t4;

    // 0x1811bd548: add rax, rcx
    rax = t5;

    // 0x1811bd54b: sub rax, r10
    rax = t6;

    // 0x1811bd558: add rdx, rax
    rdx = t7;

    // 0x1811bd568: add rax, rcx
    rax = t8;

    // 0x1811bd56b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2866;

    // 0x1811bd56f: imul rdx, rsi
    rdx = v4665;

    // 0x1811bd573: sub rax, r10
    rax = t9;

    // 0x1811bd576: sub rax, rdx
    rax = t10;

    // 0x1811bd583: add rcx, rax
    rcx = t11;

    // 0x1811bd586: mov r11, rcx
    r11 = v4714;

    // 0x1811bd58c: add r10, rdx
    r10 = t12;

    // 0x1811bd5c0: imul rcx, rsi
    rcx = v4759;

    // 0x1811bd5cb: mov rax, r12
    rax = v4612;

    // 0x1811bd5ce: mov rdx, qword ptr [rbp - 8]
    rdx = v2924;

    // 0x1811bd5e2: imul rsi, r15
    rsi = v4822;

    // 0x1811bd5f3: add rax, rdi
    rax = t13;

    // 0x1811bd5fa: sub rax, rdx
    rax = t14;

    // 0x1811bd5fd: sub rax, rsi
    rax = t15;

    // 0x1811bd60a: add rcx, rax
    rcx = t16;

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
    rsi = t17;

    // 0x1811bd66f: add rax, rsi
    rax = t18;

    // 0x1811bd67c: add rdx, rax
    rdx = t19;

    // 0x1811bd6ae: add rax, rsi
    rax = t20;

    // 0x1811bd6bb: add r15, rax
    r15 = t21;

    // 0x1811bd6e9: add rax, rsi
    rax = t22;

    // 0x1811bd6f6: add r11, rax
    r11 = t23;

    // 0x1811bd724: add rax, rsi
    rax = t24;

    // 0x1811bd731: add rdi, rax
    rdi = t25;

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

    // 0x1811bdb33: imul rdx, rcx
    rdx = v6458;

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

    // 0x1811bdd36: lea r11, [rax + r15]
    r11 = v6839;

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
    rsi = t26;

    // 0x1811bde50: add rax, rsi
    rax = t27;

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
    r8 = t28;

    // 0x1811bde82: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5866;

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
    rdx = t29;

    // 0x1811bdead: add rsi, r8
    rsi = t30;

    // 0x1811bdeb0: sub rdx, r8
    rdx = t31;

    // 0x1811bdebd: add r8, rdx
    r8 = t32;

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
    rdx = t33;

    // 0x1811bdee8: mov rsi, rdx
    rsi = v7603;

    // 0x1811bdeeb: add rax, qword ptr [rbp - 0x148]
    rax = t34;

    // 0x1811bdefc: add rdx, rax
    rdx = t35;

    // 0x1811bdf03: add rdx, rsi
    rdx = v7623;

    // 0x1811bdf1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3495;

    // 0x1811bdf22: sub rax, rsi
    rax = t36;

    // 0x1811bdf2f: add rdx, rax
    rdx = t37;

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

    // 0x1811be051: imul rdx, rcx
    rdx = v8035;

    // 0x1811be06a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5772;

    // 0x1811be08d: add rdx, rsi
    rdx = v8100;

    // 0x1811be090: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8102;

    // 0x1811be0a9: sub rsi, rdi
    rsi = v8114;

    // 0x1811be0b9: imul r9, rcx
    r9 = v8146;

    // 0x1811be0d2: sub rsi, r8
    rsi = v8158;

    // 0x1811be0e7: sub rsi, r10
    rsi = v8180;

    // 0x1811be0fb: add rax, qword ptr [rbp - 0xa8]
    rax = v3456;

    // 0x1811be105: add rax, rdi
    rax = v8232;

    // 0x1811be10b: add rax, r8
    rax = v8248;

    // 0x1811be10e: add rax, r10
    rax = v8256;

    // 0x1811be111: add rax, r11
    rax = v8264;

    // 0x1811be12b: pop rbp
    rbp = v2057;

    // 0x18126442b: mov rbp, rsp
    rbp = v8311;

    // 0x181264435: mov rdx, qword ptr [r12 + 0x170]
    rdx = v7929;

    // 0x18126443d: mov r13, qword ptr [r12 + 0x198]
    r13 = v8067;

    // 0x18126447c: mov rax, rdx
    rax = v8333;

    // 0x18126448b: mov rcx, rax
    rcx = v8399;

    // 0x18126448e: mov r14, rax
    r14 = v8399;

    // 0x1812644aa: mov rdi, rcx
    rdi = v8487;

    // 0x1812644b1: or rdx, rdi
    rdx = v8425;

    // 0x1812644b4: mov rsi, r14
    rsi = v8434;

    // 0x1812644ed: mov r11, r14
    r11 = v8434;

    // 0x1812644f0: xor r11, r10
    r11 = v8578;

    // 0x1812644f7: mov rax, r11
    rax = v8589;

    // 0x181264509: mov r9, r11
    r9 = v8589;

    // 0x18126450f: shr r9, cl
    r9 = v8619;

    // 0x181264517: or rdx, rdi
    rdx = v8571;

    // 0x181264524: mov r15, r14
    r15 = v8434;

    // 0x181264527: xor r15, rbx
    r15 = v8646;

    // 0x18126452e: mov rax, r15
    rax = v8657;

    // 0x181264535: mov rdi, r15
    rdi = v8657;

    // 0x18126453b: shr rdi, cl
    rdi = v8670;

    // 0x18126455e: mov r11, r14
    r11 = v8434;

    // 0x181264561: xor r11, r10
    r11 = v8719;

    // 0x181264568: mov rax, r11
    rax = v8730;

    // 0x18126456f: mov rbx, r11
    rbx = v8730;

    // 0x181264579: shr rbx, cl
    rbx = v8743;

    // 0x1812645ac: mov r10, rdx
    r10 = v8639;

    // 0x1812645c4: mov r15, r14
    r15 = v8434;

    // 0x1812645c7: xor r15, r11
    r15 = v8831;

    // 0x1812645ce: mov rax, r15
    rax = v8842;

    // 0x1812645d5: mov rsi, r12
    rsi = v7454;

    // 0x1812645d8: mov r12, r15
    r12 = v8842;

    // 0x1812645de: shr r12, cl
    r12 = v8857;

    // 0x18126460e: mov rdi, rax
    rdi = v8916;

    // 0x181264618: mov r9, rcx
    r9 = v8909;

    // 0x181264622: add rdi, r10
    rdi = v8807;

    // 0x181264625: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8384;

    // 0x181264644: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2398;

    // 0x18126466d: sub r10, rdi
    r10 = v9010;

    // 0x181264681: add rdx, rdi
    rdx = v8955;

    // 0x1812646aa: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1812646b1: mov r15, rsi
    r15 = v8855;

    // 0x1812646bb: mov rsi, r14
    rsi = v8434;

    // 0x1812646be: sub rsi, rdi
    rsi = t38;

    // 0x1812646c5: add rsi, rdi
    rsi = v9092;

    // 0x1812646cc: mov rdi, r14
    rdi = v8434;

    // 0x1812646d2: mov r10, rax
    r10 = v8916;

    // 0x1812646d5: sub r10, r14
    r10 = v9150;

    // 0x1812646dc: add r10, rdi
    r10 = v9142;

    // 0x1812646fa: sub rdi, r10
    rdi = v9196;

    // 0x18126470e: mov r9, r8
    r9 = v8976;

    // 0x181264711: add rbx, r10
    rbx = v9172;

    // 0x181264721: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2234;

    // 0x18126472c: mov r10, r14
    r10 = v8434;

    // 0x18126475d: add rsi, r15
    rsi = v9296;

    // 0x181264767: lea rsi, [rdx + rbp]
    rsi = v8323;

    // 0x181264785: lea rsi, [rbx + rbp]
    rsi = v8323;

    // 0x1812647b3: mov r13, qword ptr [rbp - 0x10]
    r13 = v8436;

    // 0x1812647bb: mov r12, r15
    r12 = v9456;

    // 0x1812647c2: or rsi, r12
    rsi = v9430;

    // 0x1812647d6: mov r10, qword ptr [rbp - 0x88]
    r10 = v8513;

    // 0x1812647f1: or rsi, r12
    rsi = v9516;

    // 0x1812647f4: mov rcx, rax
    rcx = v8916;

    // 0x181264801: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8909;

    // 0x18126480c: mov rdi, rcx
    rdi = v9553;

    // 0x181264816: mov r15, qword ptr [rbp - 0xf8]
    r15 = v8354;

    // 0x18126481d: or r15, r9
    r15 = v9570;

    // 0x181264827: mov rcx, r9
    rcx = v9579;

    // 0x18126482d: sub rcx, rdi
    rcx = v9583;

    // 0x181264830: imul rcx, r15
    rcx = v9591;

    // 0x181264838: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8335;

    // 0x18126485b: mov rcx, r13
    rcx = v9454;

    // 0x181264869: or rdi, r12
    rdi = v9641;

    // 0x181264876: mov r13, r10
    r13 = v9497;

    // 0x181264889: or rdi, r12
    rdi = v9720;

    // 0x181264890: mov r12, rax
    r12 = v8916;

    // 0x18126489e: mov r10, r9
    r10 = v9579;

    // 0x1812648a4: sub r10, r12
    r10 = v9772;

    // 0x1812648a7: imul r10, r15
    r10 = v9780;

    // 0x1812648d7: mov r12, rcx
    r12 = v9853;

    // 0x1812648de: or rdi, r12
    rdi = v9805;

    // 0x1812648f4: mov rcx, rdi
    rcx = v9870;

    // 0x1812648fe: or rcx, r12
    rcx = v9910;

    // 0x181264912: add rax, rcx
    rax = v9954;

    // 0x181264926: mov r10, qword ptr [rbp - 0x98]
    r10 = v8384;

    // 0x181264931: sub rcx, rax
    rcx = v9979;

    // 0x181264941: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8976;

    // 0x18126494c: add rdi, rax
    rdi = v9989;

    // 0x181264954: mov r15, r14
    r15 = v8434;

    // 0x181264957: lea rcx, [r14 + rax]
    rcx = v10025;

    // 0x181264968: lea rcx, [rdi + rbp]
    rcx = v8323;

    // 0x18126497d: mov r13, qword ptr [rbp - 0x28]
    r13 = v9090;

    // 0x181264999: mov r11, r14
    r11 = v8434;

    // 0x1812649ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9245;

    // 0x1812649cc: add rax, r11
    rax = v10151;

    // 0x1812649e3: add rsi, rax
    rsi = v10184;

    // 0x181264a22: sub r9, rax
    r9 = v10263;

    // 0x181264a3f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8855;

    // 0x181264a46: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x181264a4e: mov r9, rdi
    r9 = v10300;

    // 0x181264a51: sub r9, r11
    r9 = t39;

    // 0x181264a54: add r9, rsi
    r9 = t40;

    // 0x181264a5b: sub r9, rax
    r9 = v10312;

    // 0x181264a5e: sub r9, rcx
    r9 = v10324;

    // 0x181264a6b: add rsi, r9
    rsi = t41;

    // 0x181264a6e: add r11, rax
    r11 = v10251;

    // 0x181264a71: add r11, rcx
    r11 = v10350;

    // 0x181264a78: add r11, rsi
    r11 = v10358;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    rax = t42;

    // 0x181264a82: and eax, 0x7ffffff
    rax = t43;

    // 0x181264a87: mov rcx, rdi
    rcx = v10300;

    // 0x181264a8a: shr rcx, 0x1b
    rcx = t44;

    // 0x181264a93: setb sil
    rsi = t45;

    // 0x181264a97: add ecx, esi
    rcx = t46;

    // 0x181264a99: mov r9, rcx
    r9 = v10427;

    // 0x181264a9c: shl r9, 0x1b
    r9 = t47;

    // 0x181264aa0: or rax, r9
    rax = t48;

    // 0x181264aa3: mov r9, rdi
    r9 = v10300;

    // 0x181264aa6: shr r9, 0x36
    r9 = t49;

    // 0x181264ab3: sete r11b
    r11 = t50;

    // 0x181264ab7: and r11d, esi
    r11 = t51;

    // 0x181264aba: add r11d, r9d
    r11 = t52;

    // 0x181264ac7: and rcx, rax
    rcx = t53;

    // 0x181264aca: shl r11, 0x36
    r11 = t54;

    // 0x181264ace: or rcx, r11
    rcx = t55;

    // 0x181264ad1: mov r11, rcx
    r11 = v10509;

    // 0x181264ad4: neg r11
    r11 = t56;

    // 0x181264ad7: sbb r15, rdi
    r15 = t57;

    // 0x181264ada: add r11, qword ptr [rbp - 0x120]
    r11 = t58;

    // 0x181264ae8: adc r15, 0
    r15 = t59;

    // 0x181264af0: mov rsi, r15
    rsi = v10553;

    // 0x181264afb: mov rax, r11
    rax = v10578;

    // 0x181264afe: add rax, rcx
    rax = v10509;

    // 0x181264b01: mov r8, rcx
    r8 = v10509;

    // 0x181264b0b: mov rcx, rsi
    rcx = v10574;

    // 0x181264b0e: adc rcx, rdi
    rcx = t60;

    // 0x181264b11: mov r9, rdi
    r9 = v10300;

    // 0x181264b21: mov r10, rdx
    r10 = v9614;

    // 0x181264b50: sub r15, r8
    r15 = t61;

    // 0x181264b53: mov r13, r14
    r13 = v10662;

    // 0x181264b56: sbb r13, r9
    r13 = t62;

    // 0x181264b59: mov rdi, r12
    rdi = v10298;

    // 0x181264b5c: mov r12, qword ptr [r12]
    r12 = v7403;

    // 0x181264b67: mov r8, qword ptr [rdi + 0x78]
    r8 = v7568;

    // 0x181264b6f: mov r8, qword ptr [rdi + 0x80]
    r8 = v7635;

    // 0x181264b7d: mov r8, qword ptr [rdi + 0x120]
    r8 = v2058;

    // 0x181264b8b: mov r14, qword ptr [rdi + 0x148]
    r14 = v7869;

    // 0x181264b96: mov r14, qword ptr [rdi + 0x140]
    r14 = v7861;

    // 0x181264bc0: mov r12, qword ptr [rdi + 0x188]
    r12 = v7978;

    // 0x181264bce: mov r12, qword ptr [rdi + 0x180]
    r12 = v7970;

    // 0x181264bdc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9121;

    // 0x181264be0: mov r8, qword ptr [rbp - 0x38]
    r8 = v9340;

    // 0x181264be4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9378;

    // 0x181264bec: sub r15, r11
    r15 = v10681;

    // 0x181264bef: sbb r13, rsi
    r13 = t63;

    // 0x181264bf2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9319;

    // 0x181264bf9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9395;

    // 0x181264c04: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9090;

    // 0x181264c10: add r15, rax
    r15 = v10584;

    // 0x181264c17: adc r13, rcx
    r13 = t64;

    // 0x181264c28: mov rdi, r9
    rdi = v10615;

    // 0x181264c2b: mov rax, r9
    rax = v10615;

    // 0x181264c2e: xor rax, r12
    rax = t65;

    // 0x181264c31: imul rax, r12
    rax = t66;

    // 0x181264c35: mov rsi, rax
    rsi = v10940;

    // 0x181264c38: shr rsi, 0x3c
    rsi = t67;

    // 0x181264c45: mov r8, rax
    r8 = v10940;

    // 0x181264c4a: shr r8, cl
    r8 = t68;

    // 0x181264c4d: mov ecx, esi
    rcx = t69;

    // 0x181264c4f: shr r8, cl
    r8 = t70;

    // 0x181264c52: xor r8, rax
    r8 = t71;

    // 0x181264c5f: mov r11, rdi
    r11 = v10929;

    // 0x181264c62: mov r14, rdi
    r14 = v10929;

    // 0x181264c65: xor r11, r9
    r11 = t72;

    // 0x181264c68: imul r11, r9
    r11 = t73;

    // 0x181264c6c: mov rsi, r11
    rsi = v11011;

    // 0x181264c6f: shr rsi, 0x3c
    rsi = t74;

    // 0x181264c73: mov rdx, r11
    rdx = v11011;

    // 0x181264c78: shr rdx, cl
    rdx = t75;

    // 0x181264c7b: mov ecx, esi
    rcx = t76;

    // 0x181264c7d: shr rdx, cl
    rdx = t77;

    // 0x181264c80: imul r8, r12
    r8 = t78;

    // 0x181264c8e: mov rax, rdi
    rax = v10929;

    // 0x181264c91: xor rax, r12
    rax = t79;

    // 0x181264c94: imul rax, r12
    rax = t80;

    // 0x181264c98: mov rdi, rax
    rdi = v11060;

    // 0x181264c9b: shr rdi, 0x3c
    rdi = t81;

    // 0x181264c9f: mov rsi, rax
    rsi = v11060;

    // 0x181264ca4: shr rsi, cl
    rsi = t82;

    // 0x181264ca7: mov ecx, edi
    rcx = t83;

    // 0x181264ca9: shr rsi, cl
    rsi = t84;

    // 0x181264cac: xor rdx, r11
    rdx = t85;

    // 0x181264caf: imul rdx, r9
    rdx = t86;

    // 0x181264cb3: xor rsi, rax
    rsi = t87;

    // 0x181264cb6: imul rsi, r12
    rsi = t88;

    // 0x181264cba: xor r8, rdx
    r8 = t89;

    // 0x181264cce: add r15, r8
    r15 = t90;

    // 0x181264cd1: xor rsi, rdx
    rsi = t91;

    // 0x181264ce3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9523;

    // 0x181264cea: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9553;

    // 0x181264cf1: lea rdi, [rsi + rcx]
    rdi = v11168;

    // 0x181264cf5: sete al
    rax = t92;

    // 0x181264d0c: mov r11, r14
    r11 = v11002;

    // 0x181264d0f: xor r11, r8
    r11 = t93;

    // 0x181264d12: imul r11, r8
    r11 = t94;

    // 0x181264d16: mov rsi, r11
    rsi = v11205;

    // 0x181264d19: shr rsi, 0x3c
    rsi = t95;

    // 0x181264d1d: mov r12, r11
    r12 = v11205;

    // 0x181264d22: shr r12, cl
    r12 = t96;

    // 0x181264d25: mov ecx, esi
    rcx = t97;

    // 0x181264d27: shr r12, cl
    r12 = t98;

    // 0x181264d2a: mov rcx, qword ptr [rbp - 8]
    rcx = v9599;

    // 0x181264d2e: mov sil, byte ptr [rbp - 0x80]
    rsi = t99;

    // 0x181264d36: xor r12, r11
    r12 = t100;

    // 0x181264d39: imul r12, r8
    r12 = t101;

    // 0x181264d3d: xor r12, rdx
    r12 = t102;

    // 0x181264d4f: sete sil
    rsi = t103;

    // 0x181264d53: mov r9d, esi
    r9 = t104;

    // 0x181264d66: mov r8, r14
    r8 = v11002;

    // 0x181264d69: xor r8, rdi
    r8 = t105;

    // 0x181264d6c: imul r8, rdi
    r8 = t106;

    // 0x181264d70: mov rsi, r8
    rsi = v11305;

    // 0x181264d73: shr rsi, 0x3c
    rsi = t107;

    // 0x181264d77: mov r11, r8
    r11 = v11305;

    // 0x181264d7c: shr r11, cl
    r11 = t108;

    // 0x181264d7f: mov ecx, esi
    rcx = t109;

    // 0x181264d81: shr r11, cl
    r11 = t110;

    // 0x181264d84: xor r11, r8
    r11 = t111;

    // 0x181264d87: imul r11, rdi
    r11 = t112;

    // 0x181264d8b: xor r11, rdx
    r11 = t113;

    // 0x181264d8e: and r9d, eax
    r9 = t114;

    // 0x181264d91: mov r12d, r9d
    r12 = t114;

    // 0x181264daa: sete al
    rax = t115;

    // 0x181264dad: mov r9d, eax
    r9 = t116;

    // 0x181264dbd: mov r13, qword ptr [rbp - 0x118]
    r13 = v8434;

    // 0x181264dc4: mov rdi, r13
    rdi = v11405;

    // 0x181264dc7: xor rdi, rdx
    rdi = v11403;

    // 0x181264dce: mov rsi, rdi
    rsi = v11416;

    // 0x181264dd5: mov r11, rdi
    r11 = v11416;

    // 0x181264dd8: mov r14b, byte ptr [rbp - 0x20]
    r14 = t117;

    // 0x181264ddc: mov ecx, r14d
    rcx = t118;

    // 0x181264ddf: shr r11, cl
    r11 = v11429;

    // 0x181264df8: mov r8, r13
    r8 = v11405;

    // 0x181264dfb: xor r8, rdi
    r8 = v11463;

    // 0x181264e02: mov rsi, r8
    rsi = v11474;

    // 0x181264e09: mov rdx, r8
    rdx = v11474;

    // 0x181264e0c: mov ecx, r14d
    rcx = t119;

    // 0x181264e0f: shr rdx, cl
    rdx = v11487;

    // 0x181264e1e: mov eax, r12d
    rax = t114;

    // 0x181264e21: and eax, r9d
    rax = t120;

    // 0x181264e28: imul r15, rax
    r15 = t121;

    // 0x181264e2c: mov r9, qword ptr [rbp - 0x98]
    r9 = v8384;

    // 0x181264e43: sub rdi, r15
    rdi = t122;

    // 0x181264e63: mov rax, qword ptr [rbp - 0x50]
    rax = v9727;

    // 0x181264e67: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9755;

    // 0x181264e6b: lea r8, [rcx + rax]
    r8 = v11606;

    // 0x181264e73: mov rax, rsi
    rax = v11612;

    // 0x181264e84: mov rbx, r13
    rbx = v11405;

    // 0x181264e87: xor rbx, r11
    rbx = v11627;

    // 0x181264e8e: mov rsi, rbx
    rsi = v11638;

    // 0x181264e95: mov r12, rbx
    r12 = v11638;

    // 0x181264e98: mov ecx, r14d
    rcx = t123;

    // 0x181264e9b: shr r12, cl
    r12 = v11651;

    // 0x181264ea3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9788;

    // 0x181264eae: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10042;

    // 0x181264eb5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10196;

    // 0x181264ebc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10071;

    // 0x181264ef3: mov r10, r13
    r10 = v11405;

    // 0x181264ef6: xor r10, r8
    r10 = v11734;

    // 0x181264efd: mov rsi, r10
    rsi = v11745;

    // 0x181264f04: mov r11, r10
    r11 = v11745;

    // 0x181264f07: mov ecx, r14d
    rcx = t124;

    // 0x181264f0a: shr r11, cl
    r11 = v11758;

    // 0x181264f49: mov r10, r13
    r10 = v11405;

    // 0x181264f4c: xor r10, r8
    r10 = v11841;

    // 0x181264f53: mov rsi, r10
    rsi = v11852;

    // 0x181264f5a: mov r12, r10
    r12 = v11852;

    // 0x181264f5d: mov ecx, r14d
    rcx = t125;

    // 0x181264f60: shr r12, cl
    r12 = v11865;

    // 0x181264f72: add rdi, r15
    rdi = v11540;

    // 0x181264f75: sub r12, rdi
    r12 = t126;

    // 0x181264f82: add rcx, r12
    rcx = t127;

    // 0x181264f93: mov r11, rcx
    r11 = v11950;

    // 0x181264fa0: mov r10, r13
    r10 = v11405;

    // 0x181264fa3: xor r10, r8
    r10 = v11956;

    // 0x181264faa: mov rsi, r10
    rsi = v11967;

    // 0x181264fb1: mov r9, qword ptr [rbp - 0x90]
    r9 = v8335;

    // 0x181264fc1: mov rax, r10
    rax = v11967;

    // 0x181264fce: add r11, rdi
    r11 = v11904;

    // 0x181264fdb: mov r12, r13
    r12 = v11405;

    // 0x181264fde: xor r12, rbx
    r12 = v12027;

    // 0x181264fe5: mov rsi, r12
    rsi = v12038;

    // 0x181264fec: mov rdi, r12
    rdi = v12038;

    // 0x181265000: xor rdi, r12
    rdi = v12038;

    // 0x181265014: mov r10, r13
    r10 = v11405;

    // 0x181265017: xor r10, r8
    r10 = v12100;

    // 0x18126501e: mov rsi, r10
    rsi = v12111;

    // 0x181265025: mov rbx, r10
    rbx = v12111;

    // 0x181265056: mov rax, r9
    rax = v11980;

    // 0x181265066: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8976;

    // 0x18126507a: mov r12, r11
    r12 = v12019;

    // 0x181265084: sub r9, r11
    r9 = t128;

    // 0x181265093: mov r11, r9
    r11 = v12242;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    zmm0 = t129;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    zmm1 = t130;

    // 0x1812650a3: movlhps xmm1, xmm0
    zmm1 = t131;

    // 0x1812650b3: mov r9, r13
    r9 = v11405;

    // 0x1812650b6: xor r9, r8
    r9 = v12266;

    // 0x1812650bd: mov rsi, r9
    rsi = v12277;

    // 0x1812650c4: mov r10, r9
    r10 = v12277;

    // 0x1812650db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10370;

    // 0x1812650e3: xor r10, r9
    r10 = v12277;

    // 0x181265103: mov r15, rsi
    r15 = v12375;

    // 0x181265110: mov r9, r13
    r9 = v11405;

    // 0x181265113: xor r9, r8
    r9 = v12379;

    // 0x18126511a: mov rsi, r9
    rsi = v12390;

    // 0x181265121: mov r10, r9
    r10 = v12390;

    // 0x18126512b: shr r10, cl
    r10 = v12407;

    // 0x181265138: sub r10, r12
    r10 = t132;

    // 0x18126513b: sub r10, r11
    r10 = v12441;

    // 0x18126514f: add r9, r10
    r9 = t133;

    // 0x181265158: mov r12, r15
    r12 = v12480;

    // 0x181265169: mov r8, r13
    r8 = v11405;

    // 0x18126516c: xor r8, rdi
    r8 = v12500;

    // 0x181265173: mov rsi, r8
    rsi = v12511;

    // 0x181265182: mov r15, r8
    r15 = v12511;

    // 0x1812651a0: mov r8, r13
    r8 = v11405;

    // 0x1812651a3: xor r8, rdi
    r8 = v12572;

    // 0x1812651aa: mov rsi, r8
    rsi = v12583;

    // 0x1812651b1: mov r10, r8
    r10 = v12583;

    // 0x1812651bb: shr r10, cl
    r10 = v12600;

    // 0x1812651df: mov r10, r13
    r10 = v11405;

    // 0x1812651e2: xor r10, rdi
    r10 = v12643;

    // 0x1812651e9: mov rsi, r10
    rsi = v12654;

    // 0x1812651f0: mov rbx, r10
    rbx = v12654;

    // 0x181265218: mov r14, qword ptr [rbp - 0x28]
    r14 = v9090;

    // 0x181265225: mov r11, qword ptr [rbp - 0x138]
    r11 = v12019;

    // 0x18126522c: add rdi, r11
    rdi = v12731;

    // 0x181265239: sub r12, rdi
    r12 = t134;

    // 0x181265258: mov rbx, r13
    rbx = v11405;

    // 0x18126525b: mov rax, r13
    rax = v11405;

    // 0x18126525e: xor rbx, r10
    rbx = v12777;

    // 0x181265265: mov rsi, rbx
    rsi = v12790;

    // 0x18126526c: mov r13, rbx
    r13 = v12790;

    // 0x1812652a2: mov rbx, rsi
    rbx = v12864;

    // 0x1812652af: xor rax, r8
    rax = v12873;

    // 0x1812652b6: mov rsi, rax
    rsi = v12882;

    // 0x1812652bd: mov r10, rax
    r10 = v12882;

    // 0x1812652d8: mov rcx, r10
    rcx = v12926;

    // 0x1812652db: sub rcx, r11
    rcx = t135;

    // 0x1812652de: sub rcx, qword ptr [rbp - 0x130]
    rcx = v12946;

    // 0x1812652e5: sub rcx, r9
    rcx = v12954;

    // 0x1812652e8: sub rcx, r12
    rcx = v12962;

    // 0x1812652f5: add rax, rcx
    rax = t136;

    // 0x1812652f8: add rdi, qword ptr [rbp - 0x88]
    rdi = t137;

    // 0x1812652ff: add rdi, r12
    rdi = v12988;

    // 0x18126530c: add rcx, rdi
    rcx = t138;

    // 0x18126530f: mov r9, rbx
    r9 = v12871;

    // 0x18126531a: add rcx, rax
    rcx = v13006;

    // 0x18126531d: mov rdi, rcx
    rdi = v13031;

    // 0x18126532c: mov rax, qword ptr [rbp - 0xf8]
    rax = v8354;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    rax = t139;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    rax = t140;

    // 0x181265342: mov rdx, qword ptr [rbp - 0x140]
    rdx = v10740;

    // 0x181265349: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10714;

    // 0x18126534d: sub rsi, rdx
    rsi = t141;

    // 0x181265350: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12480;

    // 0x181265354: mov rcx, rbx
    rcx = v13093;

    // 0x181265357: mov r11, qword ptr [rbp - 0x70]
    r11 = v12229;

    // 0x18126535b: or rcx, r11
    rcx = v13097;

    // 0x181265362: mov r8, qword ptr [rbp - 0x48]
    r8 = v11932;

    // 0x181265366: or eax, r8d
    rax = t140;

    // 0x181265369: or eax, ecx
    rax = t140;

    // 0x18126537e: and eax, ecx
    rax = t142;

    // 0x181265380: and eax, 1
    rax = t143;

    // 0x181265383: or eax, r9d
    rax = t143;

    // 0x181265386: imul rax, rsi
    rax = t144;

    // 0x18126538a: add rax, rdx
    rax = t145;

    // 0x18126538d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8855;

    // 0x1812653a5: mov r14, qword ptr [rbp - 0x90]
    r14 = v8335;

    // 0x1812653af: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10727;

    // 0x1812653b6: sub rdx, rcx
    rdx = t146;

    // 0x1812653c3: add rax, rdx
    rax = t147;

    // 0x1812653c6: mov r15, qword ptr [rbp - 0x78]
    r15 = v11522;

    // 0x1812653ca: mov rsi, r15
    rsi = v13245;

    // 0x1812653cd: imul rsi, rax
    rsi = t148;

    // 0x1812653de: add rcx, rsi
    rcx = t149;

    // 0x1812653e1: sub rdi, rcx
    rdi = t150;

    // 0x1812653ee: add rdx, rdi
    rdx = t151;

    // 0x1812653f1: mov r10, qword ptr [rbp - 0x80]
    r10 = v11565;

    // 0x1812653f9: add rsi, rdx
    rsi = v13249;

    // 0x1812653fc: sub rax, rsi
    rax = t152;

    // 0x1812653ff: mov rsi, rax
    rsi = v13302;

    // 0x181265406: mov r13, r8
    r13 = v13117;

    // 0x181265416: sub rdi, rcx
    rdi = t153;

    // 0x181265419: sub rdi, rdx
    rdi = v13327;

    // 0x18126541c: sub rdi, rsi
    rdi = v13335;

    // 0x181265429: add r8, rdi
    r8 = t154;

    // 0x18126543d: sub rdi, rcx
    rdi = t155;

    // 0x181265440: sub rdi, rdx
    rdi = v13374;

    // 0x181265443: sub rdi, rsi
    rdi = v13382;

    // 0x181265446: add rsi, r8
    rsi = v13361;

    // 0x181265449: sub rdi, r8
    rdi = v13390;

    // 0x18126544c: sub rax, rsi
    rax = v13302;

    // 0x18126544f: mov r8, rax
    r8 = v13414;

    // 0x181265456: sub rdi, r8
    rdi = v13406;

    // 0x181265463: add r11, rdi
    r11 = t156;

    // 0x181265466: add rdx, rcx
    rdx = v13262;

    // 0x181265469: add rdx, rsi
    rdx = v13446;

    // 0x18126546c: sub rax, r8
    rax = v13414;

    // 0x18126546f: add rdx, r8
    rdx = v13454;

    // 0x181265472: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12751;

    // 0x18126547a: sub rax, r11
    rax = v13462;

    // 0x18126547d: add rdx, r11
    rdx = v13470;

    // 0x18126548a: add rsi, rdx
    rsi = t157;

    // 0x18126548d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12871;

    // 0x181265495: add rsi, rax
    rsi = v13502;

    // 0x181265498: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11002;

    // 0x18126549c: mov rax, rbx
    rax = v13524;

    // 0x18126549f: mov r11, qword ptr [rbp - 0x150]
    r11 = v10509;

    // 0x1812654a6: sub rax, r11
    rax = t158;

    // 0x1812654a9: mov rcx, r10
    rcx = v13288;

    // 0x1812654ac: or rcx, rdi
    rcx = v13478;

    // 0x1812654af: or rcx, r15
    rcx = v13245;

    // 0x1812654b2: or rcx, rdx
    rcx = v13547;

    // 0x1812654b5: or rcx, qword ptr [rbp - 0x18]
    rcx = v13554;

    // 0x1812654b9: or rcx, r13
    rcx = v13561;

    // 0x1812654bc: imul rcx, rax
    rcx = t159;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    rax = t160;

    // 0x1812654c6: and al, byte ptr [rbp - 0xc0]
    rax = t161;

    // 0x1812654cc: movzx r8d, al
    r8 = t162;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    r8 = t163;

    // 0x1812654df: add rcx, r11
    rcx = t164;

    // 0x1812654e2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10766;

    // 0x1812654e9: sub rdi, r11
    rdi = t165;

    // 0x1812654ec: mov rax, qword ptr [rbp - 0x60]
    rax = v10753;

    // 0x1812654f0: sbb rax, rbx
    rax = t166;

    // 0x1812654f7: mov r9, r8
    r9 = v13594;

    // 0x1812654fa: imul r9, rax
    r9 = t167;

    // 0x1812654fe: imul r8, rdi
    r8 = t168;

    // 0x181265502: add r11, r8
    r11 = t169;

    // 0x181265505: mov r10, r9
    r10 = v13662;

    // 0x181265508: adc r10, rbx
    r10 = t170;

    // 0x181265512: mov rax, qword ptr [rbp - 0x98]
    rax = v8384;

    // 0x18126551f: mov rbx, qword ptr [rbp - 0x160]
    rbx = v10534;

    // 0x181265526: sub rbx, r8
    rbx = t171;

    // 0x181265529: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10553;

    // 0x18126552d: sbb rdx, r9
    rdx = t172;

    // 0x18126553c: add r11, rbx
    r11 = v13670;

    // 0x18126553f: adc r10, rdx
    r10 = t173;

    // 0x181265542: mov r13, qword ptr [rbp - 0xf0]
    r13 = v8855;

    // 0x181265550: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9090;

    // 0x181265572: mov rax, qword ptr [rbp - 0x50]
    rax = v11612;

    // 0x181265586: mov rsi, r12
    rsi = v13785;

    // 0x181265589: or rsi, rax
    rsi = v13812;

    // 0x18126558c: or rsi, rdx
    rsi = v13837;

    // 0x18126558f: sub rdi, r8
    rdi = t174;

    // 0x181265592: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13641;

    // 0x181265596: sbb rdx, r9
    rdx = t175;

    // 0x181265599: sub rdi, rbx
    rdi = v13871;

    // 0x18126559c: sbb rdx, qword ptr [rbp - 0x68]
    rdx = t176;

    // 0x1812655a4: mov rbx, rdx
    rbx = v13905;

    // 0x1812655a7: mov rax, rdi
    rax = v13889;

    // 0x1812655ad: add rdx, rbx
    rdx = v13909;

    // 0x1812655b0: add rax, r11
    rax = v13747;

    // 0x1812655b3: adc rdx, r10
    rdx = t177;

    // 0x1812655cb: mov r10, r13
    r10 = v13763;

    // 0x1812655ce: mov rsi, qword ptr [rbp - 0x168]
    rsi = v10792;

    // 0x1812655e6: mov rdx, qword ptr [rbp - 0x170]
    rdx = v10779;

    // 0x181265600: mov r8, qword ptr [rbp - 0xe0]
    r8 = v13142;

    // 0x18126560b: mov rax, qword ptr [rbp - 0x20]
    rax = v12871;

    // 0x18126560f: or r8, rax
    r8 = v14019;

    // 0x181265616: imul r8, rcx
    r8 = v14001;

    // 0x181265628: mov rsi, rdx
    rsi = v14051;

    // 0x18126562b: or r15, qword ptr [rbp - 0xf8]
    r15 = v8354;

    // 0x181265632: or r15, qword ptr [rbp - 0x40]
    r15 = v14061;

    // 0x181265636: or r15, rax
    r15 = v14068;

    // 0x181265639: or r15, qword ptr [rbp - 0x18]
    r15 = v14075;

    // 0x18126563d: mov rbx, qword ptr [rbp - 0x118]
    rbx = v8434;

    // 0x181265644: mov rax, rbx
    rax = v14089;

    // 0x181265647: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9924;

    // 0x181265651: or r15, qword ptr [rbp - 0x48]
    r15 = v14082;

    // 0x181265655: imul r15, rax
    r15 = v14095;

    // 0x18126565c: mov rax, qword ptr [rbp - 0x58]
    rax = v11002;

    // 0x181265660: mov r13, rax
    r13 = v14122;

    // 0x181265663: neg r13
    r13 = t178;

    // 0x18126566b: sbb rdx, rdx
    rdx = t179;

    // 0x181265675: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10818;

    // 0x18126567c: sub rdi, rax
    rdi = t180;

    // 0x181265684: mov rax, qword ptr [rbp - 0xd0]
    rax = v10805;

    // 0x18126568b: sbb rax, rsi
    rax = t181;

    // 0x181265695: mov r8, qword ptr [rbp - 8]
    r8 = v13594;

    // 0x181265699: mov r11, r8
    r11 = v14188;

    // 0x18126569c: imul r11, rax
    r11 = t182;

    // 0x1812656a0: mov rcx, rax
    rcx = v14169;

    // 0x1812656a3: imul r8, rdi
    r8 = t183;

    // 0x1812656ab: mov r9, rdi
    r9 = v14157;

    // 0x1812656ae: mov rax, r8
    rax = v14198;

    // 0x1812656b1: neg rax
    rax = t184;

    // 0x1812656b4: sbb rsi, r11
    rsi = t185;

    // 0x1812656b7: sub r13, r8
    r13 = t186;

    // 0x1812656ba: sbb rdx, r11
    rdx = t187;

    // 0x1812656bd: add rbx, r13
    rbx = v14233;

    // 0x1812656c0: mov rdi, rdx
    rdi = v14241;

    // 0x1812656c3: adc rdi, 0
    rdi = t188;

    // 0x1812656cf: sub rax, rbx
    rax = v14217;

    // 0x1812656d2: sbb rsi, rdi
    rsi = t189;

    // 0x1812656d5: add rax, r9
    rax = t190;

    // 0x1812656d8: adc rsi, rcx
    rsi = t191;

    // 0x1812656ec: mov rcx, rsi
    rcx = v14299;

    // 0x1812656ef: mov r14, qword ptr [rbp - 0x50]
    r14 = v13812;

    // 0x1812656fb: add r9, r13
    r9 = t192;

    // 0x181265708: adc r13, rdx
    r13 = t193;

    // 0x18126570b: sub r9, rbx
    r9 = v14328;

    // 0x18126570e: sbb r13, rdi
    r13 = t194;

    // 0x181265711: sub r9, r14
    r9 = v14346;

    // 0x181265714: sbb r13, rcx
    r13 = t195;

    // 0x181265721: add r8, r9
    r8 = t196;

    // 0x18126572e: adc r9, r13
    r9 = t197;

    // 0x181265739: sub rax, r14
    rax = v14291;

    // 0x18126573c: mov rdx, rsi
    rdx = v14299;

    // 0x18126573f: sbb rdx, rcx
    rdx = t198;

    // 0x181265742: sub rax, r8
    rax = v14406;

    // 0x181265745: sbb rdx, r9
    rdx = t199;

    // 0x181265748: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13837;

    // 0x181265750: mov r12, rdx
    r12 = v14442;

    // 0x181265756: or rdx, r12
    rdx = v14446;

    // 0x181265759: add rbx, qword ptr [rbp - 0x58]
    rbx = v11002;

    // 0x18126575d: adc rdi, 0
    rdi = t200;

    // 0x181265768: add rbx, qword ptr [rbp - 8]
    rbx = t201;

    // 0x18126576c: adc rdi, r11
    rdi = t202;

    // 0x18126576f: add rbx, r14
    rbx = v14487;

    // 0x181265772: adc rdi, rcx
    rdi = t203;

    // 0x181265775: add rbx, r8
    rbx = v14503;

    // 0x181265778: adc rdi, r9
    rdi = t204;

    // 0x18126577b: add rbx, rax
    rbx = v14519;

    // 0x18126577e: adc rdi, rdx
    rdi = t205;

    // 0x18126578f: mov r12, r10
    r12 = v13975;

    // 0x18126579c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11116;

    // 0x1812657a3: sub rax, rdx
    rax = t206;

    // 0x1812657a6: mov r8, qword ptr [rbp - 0x70]
    r8 = v12229;

    // 0x1812657ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12926;

    // 0x1812657b2: sub rcx, rdx
    rcx = t207;

    // 0x1812657b5: sub rcx, rax
    rcx = v14595;

    // 0x1812657b8: mov rsi, rcx
    rsi = v14603;

    // 0x1812657c5: add rcx, rsi
    rcx = t208;

    // 0x1812657c8: add rdx, qword ptr [rbp - 0x88]
    rdx = t209;

    // 0x1812657cf: add rdx, rax
    rdx = v14623;

    // 0x1812657dc: add rax, rdx
    rax = t210;

    // 0x1812657df: mov r11, qword ptr [rbp - 0x20]
    r11 = v12871;

    // 0x1812657e7: add rax, rcx
    rax = v14641;

    // 0x1812657fb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11522;

    // 0x1812657ff: imul rax, rcx
    rax = t211;

    // 0x18126580d: imul rdx, rcx
    rdx = t212;

    // 0x18126581b: add rcx, rdx
    rcx = t213;

    // 0x181265823: sub rdx, rcx
    rdx = v14684;

    // 0x181265830: add rsi, rdx
    rsi = t214;

    // 0x181265838: sub rdx, rsi
    rdx = v14702;

    // 0x181265845: add rdi, rdx
    rdi = t215;

    // 0x18126584c: sub rdx, rdi
    rdx = v14724;

    // 0x181265859: add r8, rdx
    r8 = t216;

    // 0x181265861: sub rdx, r8
    rdx = v14746;

    // 0x18126586e: add r9, rdx
    r9 = t217;

    // 0x181265876: sub rdx, r9
    rdx = v14768;

    // 0x181265883: add r10, rdx
    r10 = t218;

    // 0x18126588a: add rax, qword ptr [rbp - 0x128]
    rax = t219;

    // 0x181265891: add rax, rcx
    rax = v14812;

    // 0x181265894: add rax, rsi
    rax = v14820;

    // 0x181265897: add rax, rdi
    rax = v14828;

    // 0x18126589a: add rax, r8
    rax = v14836;

    // 0x18126589d: add rax, r9
    rax = v14844;

    // 0x1812658a0: add rax, r10
    rax = v14852;

    // 0x1812658ad: add rcx, rax
    rcx = t220;

    // 0x1812658b0: add rcx, qword ptr [rbp - 0x38]
    rcx = t221;

    // 0x1812658bb: pop rbp
    rbp = v8306;

    // 0x1803f1310: mov rsp, r12
    rsp = v14573;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7446;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13182;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13516;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13621;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7687;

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
    zmm1 = t222;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14114;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t223;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14928;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14926;

    // 0x180185aad: mov rdx, rcx
    rdx = v14926;

    // 0x180185ab0: imul rdx, rax
    rdx = t224;

    // 0x180185ab4: mov r15, rdx
    r15 = v15080;

    // 0x180185ab7: shr r15, 0x20
    r15 = t225;

    // 0x180185abb: mov rcx, rdx
    rcx = v15080;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t226;

    // 0x180185ac2: shr r15, cl
    r15 = t227;

    // 0x180185ac5: xor r15, rdx
    r15 = t228;

    // 0x180185ac8: imul r15, rax
    r15 = t229;

    // 0x180185acc: xor r15, rbx
    r15 = t230;

    // 0x180185ad9: imul rax, r15
    rax = t231;

    // 0x180185ae4: neg rax
    rax = t232;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t233;

    // 0x180185b00: neg rax
    rax = t234;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t235;

    // 0x180185b1c: neg rax
    rax = t236;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t237;

    // 0x180185b38: neg rax
    rax = t238;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t239;

    // 0x180185b57: xor r8, rbx
    r8 = t240;

    // 0x180185b5a: xor r8, rax
    r8 = t241;

    // 0x180185b67: imul rax, r15
    rax = t242;

    // 0x180185b72: sub r9, rax
    r9 = t243;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee7f = t251;
    *(uint8_t*)0x7fff001fee7e = t252;
    *(uint8_t*)0x7fff001fee7d = t253;
    *(uint8_t*)0x7fff001fee7c = t254;
    *(uint8_t*)0x7fff001fee7b = t255;
    *(uint8_t*)0x7fff001fee7a = t256;
    *(uint8_t*)0x7fff001fee79 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001feebf = t265;
    *(uint8_t*)0x7fff001feebe = t266;
    *(uint8_t*)0x7fff001feebd = t267;
    *(uint8_t*)0x7fff001feebc = t268;
    *(uint8_t*)0x7fff001feebb = t269;
    *(uint8_t*)0x7fff001feeba = t270;
    *(uint8_t*)0x7fff001feeb9 = t271;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t272;
    *(uint8_t*)0x7fff001feec6 = t273;
    *(uint8_t*)0x7fff001feec5 = t274;
    *(uint8_t*)0x7fff001feec4 = t275;
    *(uint8_t*)0x7fff001feec3 = t276;
    *(uint8_t*)0x7fff001feec2 = t277;
    *(uint8_t*)0x7fff001feec1 = t278;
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
    *(uint8_t*)0x7fff001feee7 = t279;
    *(uint8_t*)0x7fff001feee6 = t280;
    *(uint8_t*)0x7fff001feee5 = t281;
    *(uint8_t*)0x7fff001feee4 = t282;
    *(uint8_t*)0x7fff001feee3 = t283;
    *(uint8_t*)0x7fff001feee2 = t284;
    *(uint8_t*)0x7fff001feee1 = t285;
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
    *(uint8_t*)0x7fff001feeff = t286;
    *(uint8_t*)0x7fff001feefe = t287;
    *(uint8_t*)0x7fff001feefd = t288;
    *(uint8_t*)0x7fff001feefc = t289;
    *(uint8_t*)0x7fff001feefb = t290;
    *(uint8_t*)0x7fff001feefa = t291;
    *(uint8_t*)0x7fff001feef9 = t292;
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
    *(uint8_t*)0x7fff001fef0f = t293;
    *(uint8_t*)0x7fff001fef0e = t294;
    *(uint8_t*)0x7fff001fef0d = t295;
    *(uint8_t*)0x7fff001fef0c = t296;
    *(uint8_t*)0x7fff001fef0b = t297;
    *(uint8_t*)0x7fff001fef0a = t298;
    *(uint8_t*)0x7fff001fef09 = t299;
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
    *(uint8_t*)0x7fff001fef37 = t300;
    *(uint8_t*)0x7fff001fef36 = t301;
    *(uint8_t*)0x7fff001fef35 = t302;
    *(uint8_t*)0x7fff001fef34 = t303;
    *(uint8_t*)0x7fff001fef33 = t304;
    *(uint8_t*)0x7fff001fef32 = t305;
    *(uint8_t*)0x7fff001fef31 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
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
    *(uint8_t*)0x7fff001fef7f = t314;
    *(uint8_t*)0x7fff001fef7e = t315;
    *(uint8_t*)0x7fff001fef7d = t316;
    *(uint8_t*)0x7fff001fef7c = t317;
    *(uint8_t*)0x7fff001fef7b = t318;
    *(uint8_t*)0x7fff001fef7a = t319;
    *(uint8_t*)0x7fff001fef79 = t320;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t321;
    *(uint8_t*)0x7fff001fefbe = t322;
    *(uint8_t*)0x7fff001fefbd = t323;
    *(uint8_t*)0x7fff001fefbc = t324;
    *(uint8_t*)0x7fff001fefbb = t325;
    *(uint8_t*)0x7fff001fefba = t326;
    *(uint8_t*)0x7fff001fefb9 = t327;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397bd8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a75d2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a75d3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811bcf89: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811bcfa9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1811bcfc1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xda6dba6efd92d9ee;

    // 0x1811bcfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2836;

    // 0x1811bcfd9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x13445b5891430a3e;

    // 0x1811bcfe0: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2866;

    // 0x1811bcfee: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x13445b5891430a3d;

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
    *(uint8_t*)0x7fff001fecff = t328;
    *(uint8_t*)0x7fff001fecfe = t329;
    *(uint8_t*)0x7fff001fecfd = t330;
    *(uint8_t*)0x7fff001fecfc = t331;
    *(uint8_t*)0x7fff001fecfb = t332;
    *(uint8_t*)0x7fff001fecfa = t333;
    *(uint8_t*)0x7fff001fecf9 = t334;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1811bd070: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3024;

    // 0x1811bd07b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3044;

    // 0x1811bd08c: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1ad: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3162;

    // 0x1811bd1b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3430;

    // 0x1811bd1c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t335;
    *(uint8_t*)0x7fff001fed3e = t336;
    *(uint8_t*)0x7fff001fed3d = t337;
    *(uint8_t*)0x7fff001fed3c = t338;
    *(uint8_t*)0x7fff001fed3b = t339;
    *(uint8_t*)0x7fff001fed3a = t340;
    *(uint8_t*)0x7fff001fed39 = t341;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x1811bd1cd: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3456;

    // 0x1811bd1d8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t342;
    *(uint8_t*)0x7fff001fed2e = t343;
    *(uint8_t*)0x7fff001fed2d = t344;
    *(uint8_t*)0x7fff001fed2c = t345;
    *(uint8_t*)0x7fff001fed2b = t346;
    *(uint8_t*)0x7fff001fed2a = t347;
    *(uint8_t*)0x7fff001fed29 = t348;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x1811bd1e6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t349;
    *(uint8_t*)0x7fff001fedae = t350;
    *(uint8_t*)0x7fff001fedad = t351;
    *(uint8_t*)0x7fff001fedac = t352;
    *(uint8_t*)0x7fff001fedab = t353;
    *(uint8_t*)0x7fff001fedaa = t354;
    *(uint8_t*)0x7fff001feda9 = t355;
    *(uint64_t*)0x7fff001feda8 = v3482;

    // 0x1811bd1f4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t356;
    *(uint8_t*)0x7fff001fed26 = t357;
    *(uint8_t*)0x7fff001fed25 = t358;
    *(uint8_t*)0x7fff001fed24 = t359;
    *(uint8_t*)0x7fff001fed23 = t360;
    *(uint8_t*)0x7fff001fed22 = t361;
    *(uint8_t*)0x7fff001fed21 = t362;
    *(uint64_t*)0x7fff001fed20 = v3495;

    // 0x1811bd202: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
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
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3020;

    // 0x1811bd275: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3616;

    // 0x1811bd286: cmp qword ptr [rbp - 0x30], rcx
    *(bytes<0>*)<sym> = 0x1b9672c36fb7729a;

    // 0x1811bd2a2: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x1811bd2c3: cmp rax, rdx
    *(bytes<0>*)<sym> = v3705;

    // 0x1811bd2c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x1811bd30f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0xf = t370;
    *(uint8_t*)0xe = t371;
    *(uint8_t*)0xd = t372;
    *(uint8_t*)0xc = t373;
    *(uint8_t*)0xb = t374;
    *(uint8_t*)0xa = t375;
    *(uint8_t*)0x9 = t376;
    *(uint64_t*)0x8 = v3845;

    // 0x1811bd333: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3906;

    // 0x1811bd33a: cmp r12, r13
    *(bytes<0>*)<sym> = v3919;

    // 0x1811bd373: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd38f: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd405: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4205;

    // 0x1811bd410: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3991;

    // 0x1811bd427: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd483: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd4cb: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4472;

    // 0x1811bd4f4: mov word ptr [rax + r10], cx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x1811bd500: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4547;

    // 0x1811bd5c7: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4789;

    // 0x1811bd5f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x1811bd61b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4902;

    // 0x1811bd623: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4921;

    // 0x1811bd627: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1811bd64e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x1811bd655: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x1811bd67f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t384;
    *(uint8_t*)0x7fff001fee2e = t385;
    *(uint8_t*)0x7fff001fee2d = t386;
    *(uint8_t*)0x7fff001fee2c = t387;
    *(uint8_t*)0x7fff001fee2b = t388;
    *(uint8_t*)0x7fff001fee2a = t389;
    *(uint8_t*)0x7fff001fee29 = t390;
    *(uint64_t*)0x7fff001fee28 = v5046;

    // 0x1811bd69d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5076;

    // 0x1811bd6d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x1811bd713: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x1811bd82f: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5511;

    // 0x1811bd837: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5526;

    // 0x1811bd83f: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5541;

    // 0x1811bd84a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5556;

    // 0x1811bd8ad: cmp r13, rax
    *(bytes<0>*)<sym> = 0x51f0830984fc18be;

    // 0x1811bd8ec: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v5757;

    // 0x1811bd8f3: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v5772;

    // 0x1811bd943: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x1811bd967: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xed22e268ad8ab941;

    // 0x1811bd96f: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811bd9b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2c6c8f395533d2;

    // 0x1811bd9c8: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811bda01: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x10;

    // 0x1811bda25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x51b27f476e11e6d;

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
    *(bytes<0>*)<sym> = 0xe6e161fbb1a2e540;

    // 0x1811bdb85: mov qword ptr [rdx + r15], rcx
    *(uint64_t*)0x7fff001fed60 = v6566;

    // 0x1811bdb9f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66f653df5267fd75;

    // 0x1811bdba8: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6616;

    // 0x1811bdbf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d3fa27b7a1e0b5c;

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
    *(uint32_t*)0x7fff001fed60 = 0x8cc50f94;

    // 0x1811bddbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78bb478d8b7d6aa;

    // 0x1811bde68: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x1811bde6c: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
    *(uint64_t*)0x7fff001fee78 = v7446;

    // 0x1811bdec7: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v7568;

    // 0x1811bdf06: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v7635;

    // 0x1811bdf39: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t412;
    *(uint8_t*)0x7fff001fef0e = t413;
    *(uint8_t*)0x7fff001fef0d = t414;
    *(uint8_t*)0x7fff001fef0c = t415;
    *(uint8_t*)0x7fff001fef0b = t416;
    *(uint8_t*)0x7fff001fef0a = t417;
    *(uint8_t*)0x7fff001fef09 = t418;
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

    // 0x18126442a: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v8306;

    // 0x181264451: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed951b4b647a02c7;

    // 0x181264457: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8354;

    // 0x18126446a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed951b4b647a02c8;

    // 0x181264470: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8384;

    // 0x181264483: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181264497: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8436;

    // 0x18126449d: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812644a2: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812644bb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8513;

    // 0x1812644c4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812645fa: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfe7654c593444b1d;

    // 0x18126461b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8909;

    // 0x18126463d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe76034e384527c9e;

    // 0x18126464b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8978;

    // 0x181264669: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8993;

    // 0x18126468e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa9a010546007c623;

    // 0x1812646a4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa9a010546007c624;

    // 0x1812646b4: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8855;

    // 0x1812646c8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v9121;

    // 0x1812646ed: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x7e;
    *(uint8_t*)0x7fff001feda6 = 0x4;
    *(uint8_t*)0x7fff001feda5 = 0xb;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0xc1;
    *(uint8_t*)0x7fff001feda2 = 0x9a;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v8335;

    // 0x181264725: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v9245;

    // 0x181264756: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8976;

    // 0x181264760: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v9319;

    // 0x181264772: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9340;

    // 0x181264779: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9090;

    // 0x181264781: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9378;

    // 0x181264790: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint64_t*)0x7fff001fed88 = v9395;

    // 0x1812647ac: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647c8: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812647fa: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9523;

    // 0x18126480f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9553;

    // 0x181264834: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9599;

    // 0x181264855: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18126486f: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126488c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9727;

    // 0x18126489a: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v9755;

    // 0x1812648ab: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v9788;

    // 0x1812648c6: mov dword ptr [rbp - 0x40], r10d
    *(uint32_t*)0x7fff001fedf0 = 0x1d3d31f0;

    // 0x1812648cd: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812648e4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181264901: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9924;

    // 0x181264973: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v10042;

    // 0x181264985: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10071;

    // 0x18126499c: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8434;

    // 0x1812649a7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812649e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x1d;
    *(uint8_t*)0x7fff001fed86 = 0x4b;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10196;

    // 0x181264a7b: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10370;

    // 0x181264a7f: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t433;

    // 0x181264a82: and eax, 0x7ffffff
    *(bytes<0>*)<sym> = t434;

    // 0x181264a90: cmp eax, 0x10
    *(bytes<0>*)<sym> = t435;

    // 0x181264a97: add ecx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x181264aad: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t437;

    // 0x181264ab7: and r11d, esi
    *(bytes<0>*)<sym> = t438;

    // 0x181264aba: add r11d, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x181264ae1: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t440;
    *(uint8_t*)0x7fff001fecd6 = t441;
    *(uint8_t*)0x7fff001fecd5 = t442;
    *(uint8_t*)0x7fff001fecd4 = t443;
    *(uint8_t*)0x7fff001fecd3 = t444;
    *(uint8_t*)0x7fff001fecd2 = t445;
    *(uint8_t*)0x7fff001fecd1 = t446;
    *(uint64_t*)0x7fff001fecd0 = v10534;

    // 0x181264aec: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v10553;

    // 0x181264b04: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t454;
    *(uint8_t*)0x7fff001fece6 = t455;
    *(uint8_t*)0x7fff001fece5 = t456;
    *(uint8_t*)0x7fff001fece4 = t457;
    *(uint8_t*)0x7fff001fece3 = t458;
    *(uint8_t*)0x7fff001fece2 = t459;
    *(uint8_t*)0x7fff001fece1 = t460;
    *(uint64_t*)0x7fff001fece0 = v10509;

    // 0x181264b24: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x29;
    *(uint8_t*)0x7fff001fecbe = 0xe0;
    *(uint8_t*)0x7fff001fecbd = 0xa;
    *(uint8_t*)0x7fff001fecbc = 0x86;
    *(uint8_t*)0x7fff001fecbb = 0xee;
    *(uint8_t*)0x7fff001fecba = 0x7;
    *(uint8_t*)0x7fff001fecb9 = 0xa8;
    *(uint64_t*)0x7fff001fecb8 = v10619;

    // 0x181264b38: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x9c;
    *(uint8_t*)0x7fff001fecae = 0xef;
    *(uint8_t*)0x7fff001fecad = 0x76;
    *(uint8_t*)0x7fff001fecac = 0x1c;
    *(uint8_t*)0x7fff001fecab = 0xf1;
    *(uint8_t*)0x7fff001fecaa = 0xc5;
    *(uint8_t*)0x7fff001feca9 = 0xde;
    *(uint64_t*)0x7fff001feca8 = v10641;

    // 0x181264b49: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v10662;

    // 0x181264b60: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x22;
    *(uint8_t*)0x7fff001fedae = 0x15;
    *(uint8_t*)0x7fff001fedad = 0x37;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0x7a;
    *(uint8_t*)0x7fff001fedaa = 0xd;
    *(uint8_t*)0x7fff001feda9 = 0x7f;
    *(uint64_t*)0x7fff001feda8 = v10701;

    // 0x181264b6b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v10714;

    // 0x181264b76: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t468;
    *(uint8_t*)0x7fff001fecee = t469;
    *(uint8_t*)0x7fff001feced = t470;
    *(uint8_t*)0x7fff001fecec = t471;
    *(uint8_t*)0x7fff001feceb = t472;
    *(uint8_t*)0x7fff001fecea = t473;
    *(uint8_t*)0x7fff001fece9 = t474;
    *(uint64_t*)0x7fff001fece8 = v10727;

    // 0x181264b84: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t475;
    *(uint8_t*)0x7fff001fecf6 = t476;
    *(uint8_t*)0x7fff001fecf5 = t477;
    *(uint8_t*)0x7fff001fecf4 = t478;
    *(uint8_t*)0x7fff001fecf3 = t479;
    *(uint8_t*)0x7fff001fecf2 = t480;
    *(uint8_t*)0x7fff001fecf1 = t481;
    *(uint64_t*)0x7fff001fecf0 = v10740;

    // 0x181264b92: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v10753;

    // 0x181264b9d: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10766;

    // 0x181264bab: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10779;

    // 0x181264bb9: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10792;

    // 0x181264bc7: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10805;

    // 0x181264bd5: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10818;

    // 0x181264be8: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001fed27 = t482;
    *(uint8_t*)0x7fff001fed26 = t483;
    *(uint8_t*)0x7fff001fed25 = t484;
    *(uint8_t*)0x7fff001fed24 = t485;
    *(uint8_t*)0x7fff001fed23 = t486;
    *(uint8_t*)0x7fff001fed22 = t487;
    *(uint8_t*)0x7fff001fed21 = t488;
    *(uint64_t*)0x7fff001fed20 = v10831;

    // 0x181264c00: mov qword ptr [rbx + rsi], rdx
    *(uint64_t*)0x7fff001fed20 = v10864;

    // 0x181264c13: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v10889;

    // 0x181264c1a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v10908;

    // 0x181264c4d: mov ecx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x181264c7b: mov ecx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x181264ca7: mov ecx, edi
    *(bytes<0>*)<sym> = t505;

    // 0x181264cbd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v11116;

    // 0x181264ce0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x181264cf8: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t514;

    // 0x181264d08: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t515;
    *(uint8_t*)0x7fff001fedde = t516;
    *(uint8_t*)0x7fff001feddd = t517;
    *(uint8_t*)0x7fff001feddc = t518;
    *(uint8_t*)0x7fff001feddb = t519;
    *(uint8_t*)0x7fff001fedda = t520;
    *(uint8_t*)0x7fff001fedd9 = t521;
    *(uint64_t*)0x7fff001fedd8 = v11002;

    // 0x181264d25: mov ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x181264d4c: cmp r12, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x181264d53: mov r9d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x181264d56: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t524;

    // 0x181264d7f: mov ecx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x181264d8e: and r9d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x181264d94: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = t527;
    *(uint8_t*)0x7fff001fed8a = t528;
    *(uint8_t*)0x7fff001fed89 = t529;
    *(uint32_t*)0x7fff001fed88 = v11357;

    // 0x181264da7: cmp r11, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x181264dad: mov r9d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x181264db0: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t531;

    // 0x181264ddc: mov ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x181264e0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x181264e21: and eax, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x181264e24: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t534;
    *(uint8_t*)0x7fff001fedbe = t535;
    *(uint8_t*)0x7fff001fedbd = t536;
    *(uint8_t*)0x7fff001fedbc = t537;
    *(uint8_t*)0x7fff001fedbb = t538;
    *(uint8_t*)0x7fff001fedba = t539;
    *(uint8_t*)0x7fff001fedb9 = t540;
    *(uint64_t*)0x7fff001fedb8 = v11522;

    // 0x181264e49: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11565;

    // 0x181264e60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4cd914542c9cadc;

    // 0x181264e76: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v11612;

    // 0x181264e98: mov ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x181264eaa: mov dword ptr [rcx + r8], esi
    *(uint32_t*)0x7fff001fed20 = 0x1d3d31f0;

    // 0x181264ec3: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x1d;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0x2b;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x74;
    *(uint8_t*)0x7fff001fed22 = 0xf3;
    *(uint8_t*)0x7fff001fed21 = 0xd9;
    *(uint64_t*)0x7fff001fed20 = v11685;

    // 0x181264edb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa95a330318c023f;

    // 0x181264f07: mov ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x181264f30: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4ccc0eebd059e4e1;

    // 0x181264f39: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181264f5d: mov ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x181264f8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11932;

    // 0x18126507d: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t541;
    *(uint8_t*)0x7fff001fecfe = t542;
    *(uint8_t*)0x7fff001fecfd = t543;
    *(uint8_t*)0x7fff001fecfc = t544;
    *(uint8_t*)0x7fff001fecfb = t545;
    *(uint8_t*)0x7fff001fecfa = t546;
    *(uint8_t*)0x7fff001fecf9 = t547;
    *(uint64_t*)0x7fff001fecf8 = v12019;

    // 0x18126508b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12229;

    // 0x181265099: movsd xmm0, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t548;

    // 0x18126509e: movsd xmm1, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t549;

    // 0x1812650a3: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t550;

    // 0x1812650df: movups xmmword ptr [rcx + rsi], xmm1
    *(uint8_t*)0x7fff001ff17f = t496;
    *(uint8_t*)0x7fff001ff17e = t497;
    *(uint8_t*)0x7fff001ff17d = t498;
    *(uint8_t*)0x7fff001ff17c = t499;
    *(uint8_t*)0x7fff001ff17b = t500;
    *(uint8_t*)0x7fff001ff17a = t501;
    *(uint8_t*)0x7fff001ff179 = t502;
    *(uint8_t*)0x7fff001ff178 = t551;
    *(uint8_t*)0x7fff001ff177 = t489;
    *(uint8_t*)0x7fff001ff176 = t490;
    *(uint8_t*)0x7fff001ff175 = t491;
    *(uint8_t*)0x7fff001ff174 = t492;
    *(uint8_t*)0x7fff001ff173 = t493;
    *(uint8_t*)0x7fff001ff172 = t494;
    *(uint8_t*)0x7fff001ff171 = t495;
    *(uint128_t*)0x7fff001ff170 = v12261;

    // 0x1812650fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbdc2f2dba5fd4eab;

    // 0x18126513e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12246;

    // 0x18126515b: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12480;

    // 0x18126523f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12751;

    // 0x181265290: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x810d0ac62ba905bc;

    // 0x1812652d4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0xe8;
    *(uint8_t*)0x7fff001fee05 = 0xeb;
    *(uint8_t*)0x7fff001fee04 = 0x68;
    *(uint8_t*)0x7fff001fee03 = 0x67;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0x7;
    *(uint64_t*)0x7fff001fee00 = v12926;

    // 0x181265312: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12871;

    // 0x181265320: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v13031;

    // 0x181265339: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t559;

    // 0x18126533c: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t560;

    // 0x18126535e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13099;

    // 0x181265377: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13142;

    // 0x18126537e: and eax, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x181265380: and eax, 1
    *(bytes<0>*)<sym> = t562;

    // 0x181265394: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v13039;

    // 0x181265397: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t570;
    *(uint8_t*)0x7fff001feebe = t571;
    *(uint8_t*)0x7fff001feebd = t572;
    *(uint8_t*)0x7fff001feebc = t573;
    *(uint8_t*)0x7fff001feebb = t574;
    *(uint8_t*)0x7fff001feeba = t575;
    *(uint8_t*)0x7fff001feeb9 = t576;
    *(uint64_t*)0x7fff001feeb8 = v13182;

    // 0x1812654c0: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t524;

    // 0x1812654cc: movzx r8d, al
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x1812654d0: and r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t579;

    // 0x1812654d4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t580;
    *(uint8_t*)0x7fff001fee2e = t581;
    *(uint8_t*)0x7fff001fee2d = t582;
    *(uint8_t*)0x7fff001fee2c = t583;
    *(uint8_t*)0x7fff001fee2b = t584;
    *(uint8_t*)0x7fff001fee2a = t585;
    *(uint8_t*)0x7fff001fee29 = t586;
    *(uint64_t*)0x7fff001fee28 = v13594;

    // 0x1812654f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t587;
    *(uint8_t*)0x7fff001fedd6 = t588;
    *(uint8_t*)0x7fff001fedd5 = t589;
    *(uint8_t*)0x7fff001fedd4 = t590;
    *(uint8_t*)0x7fff001fedd3 = t591;
    *(uint8_t*)0x7fff001fedd2 = t592;
    *(uint8_t*)0x7fff001fedd1 = t593;
    *(uint64_t*)0x7fff001fedd0 = v13641;

    // 0x181265534: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13728;

    // 0x181265549: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t594;
    *(uint8_t*)0x7fff001feec6 = t595;
    *(uint8_t*)0x7fff001feec5 = t596;
    *(uint8_t*)0x7fff001feec4 = t597;
    *(uint8_t*)0x7fff001feec3 = t598;
    *(uint8_t*)0x7fff001feec2 = t599;
    *(uint8_t*)0x7fff001feec1 = t600;
    *(uint64_t*)0x7fff001feec0 = v13516;

    // 0x181265578: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13812;

    // 0x181265582: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13837;

    // 0x1812655b6: mov qword ptr [r13 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t601;
    *(uint8_t*)0x7fff001feefe = t602;
    *(uint8_t*)0x7fff001feefd = t603;
    *(uint8_t*)0x7fff001feefc = t604;
    *(uint8_t*)0x7fff001feefb = t605;
    *(uint8_t*)0x7fff001feefa = t606;
    *(uint8_t*)0x7fff001feef9 = t607;
    *(uint64_t*)0x7fff001feef8 = v13621;

    // 0x1812655bd: mov qword ptr [r13 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t608;
    *(uint8_t*)0x7fff001fef8e = t609;
    *(uint8_t*)0x7fff001fef8d = t610;
    *(uint8_t*)0x7fff001fef8c = t611;
    *(uint8_t*)0x7fff001fef8b = t612;
    *(uint8_t*)0x7fff001fef8a = t613;
    *(uint8_t*)0x7fff001fef89 = t614;
    *(uint64_t*)0x7fff001fef88 = v13934;

    // 0x1812655c4: mov qword ptr [r13 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t615;
    *(uint8_t*)0x7fff001fef86 = t616;
    *(uint8_t*)0x7fff001fef85 = t617;
    *(uint8_t*)0x7fff001fef84 = t618;
    *(uint8_t*)0x7fff001fef83 = t619;
    *(uint8_t*)0x7fff001fef82 = t620;
    *(uint8_t*)0x7fff001fef81 = t621;
    *(uint64_t*)0x7fff001fef80 = v13926;

    // 0x18126566e: mov qword ptr [r10 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v14059;

    // 0x18126568e: mov qword ptr [r10 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14043;

    // 0x1812656a7: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t622;
    *(uint8_t*)0x7fff001fee2e = t623;
    *(uint8_t*)0x7fff001fee2d = t624;
    *(uint8_t*)0x7fff001fee2c = t625;
    *(uint8_t*)0x7fff001fee2b = t626;
    *(uint8_t*)0x7fff001fee2a = t627;
    *(uint8_t*)0x7fff001fee29 = t628;
    *(uint64_t*)0x7fff001fee28 = v14198;

    // 0x181265761: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14114;

    // 0x181265781: mov qword ptr [r10 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t629;
    *(uint8_t*)0x7fff001fefce = t630;
    *(uint8_t*)0x7fff001fefcd = t631;
    *(uint8_t*)0x7fff001fefcc = t632;
    *(uint8_t*)0x7fff001fefcb = t633;
    *(uint8_t*)0x7fff001fefca = t634;
    *(uint8_t*)0x7fff001fefc9 = t635;
    *(uint64_t*)0x7fff001fefc8 = v14543;

    // 0x181265788: mov qword ptr [r10 + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = t636;
    *(uint8_t*)0x7fff001fefc6 = t637;
    *(uint8_t*)0x7fff001fefc5 = t638;
    *(uint8_t*)0x7fff001fefc4 = t639;
    *(uint8_t*)0x7fff001fefc3 = t640;
    *(uint8_t*)0x7fff001fefc2 = t641;
    *(uint8_t*)0x7fff001fefc1 = t642;
    *(uint64_t*)0x7fff001fefc0 = v14535;

    // 0x1812657ea: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v14655;

    // 0x1803f1313: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1318;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t650;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t651;

    // 0x1803f1320: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1803f1325;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v14934;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v14938;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14948;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v14954;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t673;
    *(uint8_t*)0x7fff001fefd6 = t674;
    *(uint8_t*)0x7fff001fefd5 = t675;
    *(uint8_t*)0x7fff001fefd4 = t676;
    *(uint8_t*)0x7fff001fefd3 = t677;
    *(uint8_t*)0x7fff001fefd2 = t678;
    *(uint8_t*)0x7fff001fefd1 = t679;
    *(uint64_t*)0x7fff001fefd0 = v14912;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t680;
    *(uint8_t*)0x7fff001fefce = t681;
    *(uint8_t*)0x7fff001fefcd = t682;
    *(uint8_t*)0x7fff001fefcc = t683;
    *(uint8_t*)0x7fff001fefcb = t684;
    *(uint8_t*)0x7fff001fefca = t685;
    *(uint8_t*)0x7fff001fefc9 = t686;
    *(uint64_t*)0x7fff001fefc8 = v14946;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
