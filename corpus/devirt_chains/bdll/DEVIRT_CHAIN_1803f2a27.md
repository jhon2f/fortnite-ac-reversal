# Devirtualized pseudocode — chain bdll_1803f2a27

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2a27` |
| seed | `0x8b8a8fe93b9674db` |
| insns_emulated | `4000` |
| expected_insns | `1346` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcb66` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2580 |
| raw mem_writes | 4784 |
| stmts after lifting | 5256 |
| constant-only writes before fold | 3598 |
| constant-only writes after fold  | 3598 |
| byte-stores coalesced | 287 |
| stmts killed by DCE | 2648 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcb68
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2935)
    t2 = (v2951 - v2945)
    t3 = (v2945 + v2935)
    t4 = (v8190 - v8192)
    t5 = (v8212 - v8192)
    t6 = (v8214 - v8206)
    t7 = (v8232 + v8206)
    t8 = (v8192 + v8236)
    t9 = (v8194 - v8236)
   t10 = -(v8236)
   t11 = (v8244 + v8279)
   t12 = (v8252 - v8279)
   t13 = (v8260 - v8279)
   t14 = (v8350 - v8348)
   t15 = (v8370 - v8348)
   t16 = (v8377 - v8364)
   t17 = (v8393 + v8385)
   t18 = (v8403 + v8364)
   t19 = (v8348 + v8407)
   t20 = -(v8407)
   t21 = (v8458 + v8415)
   t22 = -(v8508)
   t23 = zext<?>(v12382)
   t24 = zext<?>(v12385)
   t25 = (v12393 >> 0x1c)
   t26 = concat(0x0, ((v12411 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v12419)
   t28 = (v12428 << 0x1c)
   t29 = (v12386 | v12430)
   t30 = (v12444 >> 0x38)
   t31 = concat(extract<63:8>(v12420), ((v12469 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, (((v12411 == 1) ? 0x1 : 0x0) & ((v12469 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, ((((v12411 == 1) ? 0x1 : 0x0) & ((v12469 == 1) ? 0x1 : 0x0)) + extract<7:0>(v12457)))
   t34 = (v12488 & v12437)
   t35 = zext<?>(v12498)
   t36 = (v12499 << 0x38)
   t37 = (v12490 | v12501)
   t38 = (v12526 - v12301)
   t39 = (v12558 - zext<?>(v12541))
   t40 = (v12560 - zext<?>(v12581))
   t41 = (v13717 ^ v13713)
   t42 = (v13719 * v13713)
   t43 = (v13730 >> 0x3c)
   t44 = (v13758 >> 0x12)
   t45 = zext<?>(v13769)
   t46 = (v13762 >> (zext<64>(extract<7:0>(v13732)) & 0x3f))
   t47 = (v13802 ^ v13800)
   t48 = (v13806 * v13800)
   t49 = (v13817 >> 0x3c)
   t50 = (v13826 >> 0x12)
   t51 = zext<?>(v13837)
   t52 = (v13830 >> (zext<64>(extract<7:0>(v13819)) & 0x3f))
   t53 = (v13772 ^ v13726)
   t54 = (v13847 * v13713)
   t55 = (v13840 ^ v13813)
   t56 = (v13858 * v13800)
   t57 = (v13854 ^ v13865)
   t58 = (v13931 ^ v13924)
   t59 = concat(0x0, ((v13945 == 1) ? 0x1 : 0x0))
   t60 = (v13973 ^ v13971)
   t61 = (v13975 * v13971)
   t62 = (v13986 >> 0x3c)
   t63 = (v13995 >> 0x12)
   t64 = zext<?>(v14006)
   t65 = (v13999 >> (zext<64>(extract<7:0>(v13988)) & 0x3f))
   t66 = (v14009 ^ v13982)
   t67 = (v14128 * v13971)
   t68 = (v14135 ^ v13865)
   t69 = (v14146 ^ v14139)
   t70 = concat(0x7fff001fed, ((v14153 == 1) ? 0x1 : 0x0))
   t71 = (v14174 ^ v14172)
   t72 = (v14176 * v14172)
   t73 = (v14187 >> 0x3c)
   t74 = (v14196 >> 0x12)
   t75 = zext<?>(v14207)
   t76 = (v14200 >> (zext<64>(extract<7:0>(v14189)) & 0x3f))
   t77 = (v14210 ^ v14183)
   t78 = (v14217 * v14172)
   t79 = zext<?>(v14228)
   t80 = concat(extract<63:8>(v14229), (((v13945 == 1) ? 0x1 : 0x0) & ((v14153 == 1) ? 0x1 : 0x0)))
   t81 = concat(extract<63:8>(v14229), 0x0)
   t82 = (v14224 ^ v13865)
   t83 = (v14252 ^ v14245)
   t84 = concat(0x0, ((v14266 == 1) ? 0x1 : 0x0))
   t85 = (v14290 ^ v14288)
   t86 = (v14292 * v14288)
   t87 = (v14303 >> 0x3c)
   t88 = (v14312 >> 0x12)
   t89 = zext<?>(v14323)
   t90 = (v14316 >> (zext<64>(extract<7:0>(v14305)) & 0x3f))
   t91 = (v14326 ^ v14299)
   t92 = (v14360 * v14288)
   t93 = (v14367 ^ v13865)
   t94 = (v14468 + v14412)
   t95 = (v15115 - v15113)
   t96 = (v15173 * v14044)
   t97 = (v15175 - v15166)
   t98 = (v15179 + v15187)
   t99 = (v14044 - v15203)
  t100 = (v15250 + v15187)
  t101 = (v15491 | v13940)
  t102 = (v15520 - v15522)
  t103 = (v15493 | v14148)
  t104 = concat(extract<63:8>(v15565), ((v15570 == 0) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v15565), (((v15570 == 0) ? 0x1 : 0x0) | 0x1))
  t106 = concat(0x0, (0xd & (((v15570 == 0) ? 0x1 : 0x0) | 0x1)))
  t107 = zext<?>(v15589)
  t108 = (v15592 * v15524)
  t109 = (v15599 + v15522)
  t110 = zext<?>(v15962)
  t111 = concat(extract<63:8>(v15963), (((v14266 == 1) ? 0x1 : 0x0) & ((v14153 == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v15963), 0x0)
  t113 = (v16018 + zext<?>(v16012))
  t114 = (v16020 - zext<?>(v16050))
  t115 = zext<?>(v16657)
  t116 = (v16663 - zext<?>(v16684))
  t117 = (v16690 - zext<?>(v16700))
  t118 = (v16923 - v16921)
  t119 = (v16933 + v16925)
  t120 = (v17402 * v17400)
  t121 = (v17408 >> 0x20)
  t122 = (v17417 >> 0x3c)
  t123 = (v17410 >> (zext<64>(extract<7:0>(v17419)) & 0x3f))
  t124 = (v17426 ^ v17404)
  t125 = (v17433 * v17400)
  t126 = (v17440 ^ v17398)
  t127 = (v17451 * v17444)
  t128 = -(v17453)
  t129 = (v17469 * v17444)
  t130 = -(v17471)
  t131 = (v17487 * v17444)
  t132 = -(v17489)
  t133 = (v17505 * v17444)
  t134 = -(v17507)
  t135 = (v17523 * v17444)
  t136 = (v17529 ^ v17398)
  t137 = (v17531 ^ v17525)
  t138 = (v17545 * v17444)
  t139 = (v17551 - v17547)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2056)
  t155 = extract<55:48>(v2056)
  t156 = extract<47:40>(v2056)
  t157 = extract<39:32>(v2056)
  t158 = extract<31:24>(v2056)
  t159 = extract<23:16>(v2056)
  t160 = extract<15:8>(v2056)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v2055)
  t176 = extract<55:48>(v2055)
  t177 = extract<47:40>(v2055)
  t178 = extract<39:32>(v2055)
  t179 = extract<31:24>(v2055)
  t180 = extract<23:16>(v2055)
  t181 = extract<15:8>(v2055)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2247)
  t197 = extract<55:48>(v2247)
  t198 = extract<47:40>(v2247)
  t199 = extract<39:32>(v2247)
  t200 = extract<31:24>(v2247)
  t201 = extract<23:16>(v2247)
  t202 = extract<15:8>(v2247)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2805)
  t225 = extract<55:48>(v2805)
  t226 = extract<47:40>(v2805)
  t227 = extract<39:32>(v2805)
  t228 = extract<31:24>(v2805)
  t229 = extract<23:16>(v2805)
  t230 = extract<15:8>(v2805)
  t231 = extract<63:56>(v2975)
  t232 = extract<55:48>(v2975)
  t233 = extract<47:40>(v2975)
  t234 = extract<39:32>(v2975)
  t235 = extract<31:24>(v2975)
  t236 = extract<23:16>(v2975)
  t237 = extract<15:8>(v2975)
  t238 = extract<63:56>(v3033)
  t239 = extract<55:48>(v3033)
  t240 = extract<47:40>(v3033)
  t241 = extract<39:32>(v3033)
  t242 = extract<31:24>(v3033)
  t243 = extract<23:16>(v3033)
  t244 = extract<15:8>(v3033)
  t245 = extract<63:56>(v4155)
  t246 = extract<55:48>(v4155)
  t247 = extract<47:40>(v4155)
  t248 = extract<39:32>(v4155)
  t249 = extract<31:24>(v4155)
  t250 = extract<23:16>(v4155)
  t251 = extract<15:8>(v4155)
  t252 = extract<63:56>(v4168)
  t253 = extract<55:48>(v4168)
  t254 = extract<47:40>(v4168)
  t255 = extract<39:32>(v4168)
  t256 = extract<31:24>(v4168)
  t257 = extract<23:16>(v4168)
  t258 = extract<15:8>(v4168)
  t259 = extract<63:56>(v4194)
  t260 = extract<55:48>(v4194)
  t261 = extract<47:40>(v4194)
  t262 = extract<39:32>(v4194)
  t263 = extract<31:24>(v4194)
  t264 = extract<23:16>(v4194)
  t265 = extract<15:8>(v4194)
  t266 = extract<63:56>(v4207)
  t267 = extract<55:48>(v4207)
  t268 = extract<47:40>(v4207)
  t269 = extract<39:32>(v4207)
  t270 = extract<31:24>(v4207)
  t271 = extract<23:16>(v4207)
  t272 = extract<15:8>(v4207)
  t273 = extract<63:56>(v8340)
  t274 = extract<55:48>(v8340)
  t275 = extract<47:40>(v8340)
  t276 = extract<39:32>(v8340)
  t277 = extract<31:24>(v8340)
  t278 = extract<23:16>(v8340)
  t279 = extract<15:8>(v8340)
  t280 = extract<63:56>(v8462)
  t281 = extract<55:48>(v8462)
  t282 = extract<47:40>(v8462)
  t283 = extract<39:32>(v8462)
  t284 = extract<31:24>(v8462)
  t285 = extract<23:16>(v8462)
  t286 = extract<15:8>(v8462)
  t287 = extract<63:56>(v8553)
  t288 = extract<55:48>(v8553)
  t289 = extract<47:40>(v8553)
  t290 = extract<39:32>(v8553)
  t291 = extract<31:24>(v8553)
  t292 = extract<23:16>(v8553)
  t293 = extract<15:8>(v8553)
  t294 = extract<63:56>(v9615)
  t295 = extract<55:48>(v9615)
  t296 = extract<47:40>(v9615)
  t297 = extract<39:32>(v9615)
  t298 = extract<31:24>(v9615)
  t299 = extract<23:16>(v9615)
  t300 = extract<15:8>(v9615)
  t301 = extract<31:0>((0x10 + v12380))
  t302 = (v12382 & 0xfffffff)
  t303 = (v12385 - 0x10)
  t304 = (extract<31:0>(v12395) + extract<31:0>(v12417))
  t305 = extract<63:56>(v12380)
  t306 = extract<55:48>(v12380)
  t307 = extract<47:40>(v12380)
  t308 = extract<39:32>(v12380)
  t309 = extract<31:24>(v12380)
  t310 = extract<23:16>(v12380)
  t311 = extract<15:8>(v12380)
  t312 = (v12419 & 0xfffffff)
  t313 = ((((v12411 == 1) ? 0x1 : 0x0) & ((v12469 == 1) ? 0x1 : 0x0)) + extract<7:0>(v12457))
  t314 = zext<?>(v12497)
  t315 = extract<63:56>(v12508)
  t316 = extract<55:48>(v12508)
  t317 = extract<47:40>(v12508)
  t318 = extract<39:32>(v12508)
  t319 = extract<31:24>(v12508)
  t320 = extract<23:16>(v12508)
  t321 = extract<15:8>(v12508)
  t322 = extract<63:56>(v12539)
  t323 = extract<55:48>(v12539)
  t324 = extract<47:40>(v12539)
  t325 = extract<39:32>(v12539)
  t326 = extract<31:24>(v12539)
  t327 = extract<23:16>(v12539)
  t328 = extract<15:8>(v12539)
  t329 = extract<63:56>(v12560)
  t330 = extract<55:48>(v12560)
  t331 = extract<47:40>(v12560)
  t332 = extract<39:32>(v12560)
  t333 = extract<31:24>(v12560)
  t334 = extract<23:16>(v12560)
  t335 = extract<15:8>(v12560)
  t336 = extract<31:0>(v13732)
  t337 = extract<31:0>(v13819)
  t338 = extract<63:56>(v13940)
  t339 = extract<55:48>(v13940)
  t340 = extract<47:40>(v13940)
  t341 = extract<39:32>(v13940)
  t342 = extract<31:24>(v13940)
  t343 = extract<23:16>(v13940)
  t344 = extract<15:8>(v13940)
  t345 = extract<31:0>(v13988)
  t346 = extract<63:56>(v14031)
  t347 = extract<55:48>(v14031)
  t348 = extract<47:40>(v14031)
  t349 = extract<39:32>(v14031)
  t350 = extract<31:24>(v14031)
  t351 = extract<23:16>(v14031)
  t352 = extract<15:8>(v14031)
  t353 = extract<63:56>(v14046)
  t354 = extract<55:48>(v14046)
  t355 = extract<47:40>(v14046)
  t356 = extract<39:32>(v14046)
  t357 = extract<31:24>(v14046)
  t358 = extract<23:16>(v14046)
  t359 = extract<15:8>(v14046)
  t360 = extract<63:56>(v14085)
  t361 = extract<55:48>(v14085)
  t362 = extract<47:40>(v14085)
  t363 = extract<39:32>(v14085)
  t364 = extract<31:24>(v14085)
  t365 = extract<23:16>(v14085)
  t366 = extract<15:8>(v14085)
  t367 = extract<63:56>(v14148)
  t368 = extract<55:48>(v14148)
  t369 = extract<47:40>(v14148)
  t370 = extract<39:32>(v14148)
  t371 = extract<31:24>(v14148)
  t372 = extract<23:16>(v14148)
  t373 = extract<15:8>(v14148)
  t374 = ((v14153 == 1) ? 0x1 : 0x0)
  t375 = extract<31:0>(v14189)
  t376 = extract<31:0>(v13958)
  t377 = extract<63:56>(v14261)
  t378 = extract<55:48>(v14261)
  t379 = extract<47:40>(v14261)
  t380 = extract<39:32>(v14261)
  t381 = extract<31:24>(v14261)
  t382 = extract<23:16>(v14261)
  t383 = extract<15:8>(v14261)
  t384 = extract<31:0>(v14279)
  t385 = extract<31:0>(v14305)
  t386 = extract<63:56>(v14371)
  t387 = extract<55:48>(v14371)
  t388 = extract<47:40>(v14371)
  t389 = extract<39:32>(v14371)
  t390 = extract<31:24>(v14371)
  t391 = extract<23:16>(v14371)
  t392 = extract<15:8>(v14371)
  t393 = extract<63:56>(v15143)
  t394 = extract<55:48>(v15143)
  t395 = extract<47:40>(v15143)
  t396 = extract<39:32>(v15143)
  t397 = extract<31:24>(v15143)
  t398 = extract<23:16>(v15143)
  t399 = extract<15:8>(v15143)
  t400 = (0xd & (((v15570 == 0) ? 0x1 : 0x0) | 0x1))
  t401 = zext<?>(v15588)
  t402 = extract<63:56>(v15603)
  t403 = extract<55:48>(v15603)
  t404 = extract<47:40>(v15603)
  t405 = extract<39:32>(v15603)
  t406 = extract<31:24>(v15603)
  t407 = extract<23:16>(v15603)
  t408 = extract<15:8>(v15603)
  t409 = extract<63:56>(v16488)
  t410 = extract<55:48>(v16488)
  t411 = extract<47:40>(v16488)
  t412 = extract<39:32>(v16488)
  t413 = extract<31:24>(v16488)
  t414 = extract<23:16>(v16488)
  t415 = extract<15:8>(v16488)
  t416 = extract<63:56>(v16600)
  t417 = extract<55:48>(v16600)
  t418 = extract<47:40>(v16600)
  t419 = extract<39:32>(v16600)
  t420 = extract<31:24>(v16600)
  t421 = extract<23:16>(v16600)
  t422 = extract<15:8>(v16600)
  t423 = extract<63:56>(v17260)
  t424 = extract<55:48>(v17260)
  t425 = extract<47:40>(v17260)
  t426 = extract<39:32>(v17260)
  t427 = extract<31:24>(v17260)
  t428 = extract<23:16>(v17260)
  t429 = extract<15:8>(v17260)
  t430 = extract<63:56>(v17264)
  t431 = extract<55:48>(v17264)
  t432 = extract<47:40>(v17264)
  t433 = extract<39:32>(v17264)
  t434 = extract<31:24>(v17264)
  t435 = extract<23:16>(v17264)
  t436 = extract<15:8>(v17264)
  t437 = extract<63:56>(v17280)
  t438 = extract<55:48>(v17280)
  t439 = extract<47:40>(v17280)
  t440 = extract<39:32>(v17280)
  t441 = extract<31:24>(v17280)
  t442 = extract<23:16>(v17280)
  t443 = extract<15:8>(v17280)
  t444 = extract<63:56>(v17238)
  t445 = extract<55:48>(v17238)
  t446 = extract<47:40>(v17238)
  t447 = extract<39:32>(v17238)
  t448 = extract<31:24>(v17238)
  t449 = extract<23:16>(v17238)
  t450 = extract<15:8>(v17238)
  t451 = extract<7:0>(v17547)
  t452 = (0x2 * extract<7:0>(v17547))
  t453 = (0x3 * extract<7:0>(v17547))
  t454 = (0x4 * extract<7:0>(v17547))
  t455 = (0x5 * extract<7:0>(v17547))
  t456 = (0x6 * extract<7:0>(v17547))
  t457 = (0x7 * extract<7:0>(v17547))
  t458 = (0x8 * extract<7:0>(v17547))
  t459 = (0x9 * extract<7:0>(v17547))
  t460 = (0xa * extract<7:0>(v17547))
  t461 = (0xb * extract<7:0>(v17547))
  t462 = (0xc * extract<7:0>(v17547))
  t463 = (0xd * extract<7:0>(v17547))
  t464 = (0xe * extract<7:0>(v17547))
  t465 = (0xf * extract<7:0>(v17547))
  t466 = (0x10 * extract<7:0>(v17547))
  t467 = (0x11 * extract<7:0>(v17547))
  t468 = (0x12 * extract<7:0>(v17547))
  t469 = (0x13 * extract<7:0>(v17547))
  t470 = (0x14 * extract<7:0>(v17547))
  t471 = (0x15 * extract<7:0>(v17547))
  t472 = (0x16 * extract<7:0>(v17547))
  t473 = (0x17 * extract<7:0>(v17547))
  t474 = (0x18 * extract<7:0>(v17547))
  t475 = (0x19 * extract<7:0>(v17547))
  t476 = (0x1a * extract<7:0>(v17547))
  t477 = (0x1b * extract<7:0>(v17547))
  t478 = (0x1c * extract<7:0>(v17547))
  t479 = (0x1d * extract<7:0>(v17547))
  t480 = (0x1e * extract<7:0>(v17547))
  t481 = (0x1f * extract<7:0>(v17547))
  t482 = (0x20 * extract<7:0>(v17547))
  t483 = (0x21 * extract<7:0>(v17547))
  t484 = (0x22 * extract<7:0>(v17547))
  t485 = (0x23 * extract<7:0>(v17547))
  t486 = (0x24 * extract<7:0>(v17547))
  t487 = (0x25 * extract<7:0>(v17547))
  t488 = (0x26 * extract<7:0>(v17547))
  t489 = (0x27 * extract<7:0>(v17547))
  t490 = (0x28 * extract<7:0>(v17547))
  t491 = (0x29 * extract<7:0>(v17547))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f4b2b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804ee5b0: mov rbp, rsp
    rbp = v2783;

    // 0x1804ee5ba: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1804ee5c9: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1804ee63b: sub r10, rdx
    r10 = t1;

    // 0x1804ee63e: imul r10, rax
    r10 = v2937;

    // 0x1804ee64c: sub rdi, r10
    rdi = t2;

    // 0x1804ee64f: add r10, rdx
    r10 = t3;

    // 0x1804ee652: imul rdi, rcx
    rdi = v2959;

    // 0x1804ee682: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1804ee68a: add rcx, rax
    rcx = v3031;

    // 0x1804ee694: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1804ee6af: mov rax, r11
    rax = v3052;

    // 0x1804ee6b8: mov rsi, rax
    rsi = v3083;

    // 0x1804ee6cf: mov r8, rcx
    r8 = v3136;

    // 0x1804ee6d6: or rdx, r8
    rdx = v3074;

    // 0x1804ee6d9: mov rsi, r11
    rsi = v3052;

    // 0x1804ee712: mov r15, r11
    r15 = v3052;

    // 0x1804ee715: xor r15, rbx
    r15 = v3221;

    // 0x1804ee71c: mov rax, r15
    rax = v3232;

    // 0x1804ee732: mov rsi, r15
    rsi = v3232;

    // 0x1804ee73f: or rdx, r14
    rdx = v3214;

    // 0x1804ee753: mov r13, r11
    r13 = v3052;

    // 0x1804ee756: xor r13, r12
    r13 = v3311;

    // 0x1804ee75d: mov rax, r13
    rax = v3322;

    // 0x1804ee764: mov r14, r13
    r14 = v3322;

    // 0x1804ee78c: mov r15, r11
    r15 = v3052;

    // 0x1804ee78f: xor r15, rbx
    r15 = v3384;

    // 0x1804ee796: mov rax, r15
    rax = v3395;

    // 0x1804ee79d: mov r12, r15
    r12 = v3395;

    // 0x1804ee7bb: mov rcx, rax
    rcx = v3434;

    // 0x1804ee7e7: mov r14, rdx
    r14 = v3293;

    // 0x1804ee7f6: or rax, rcx
    rax = v3441;

    // 0x1804ee806: mov r12, r11
    r12 = v3052;

    // 0x1804ee809: xor r12, r15
    r12 = v3531;

    // 0x1804ee810: mov rax, r12
    rax = v3542;

    // 0x1804ee817: mov r13, r12
    r13 = v3542;

    // 0x1804ee857: mov rbx, r8
    rbx = v3635;

    // 0x1804ee85d: imul rbx, rax
    rbx = v3639;

    // 0x1804ee864: imul rbx, qword ptr [rbp - 0x40]
    rbx = v3651;

    // 0x1804ee873: mov rax, r11
    rax = v3052;

    // 0x1804ee87d: mov r14, r11
    r14 = v3052;

    // 0x1804ee8a1: mov rax, r11
    rax = v3052;

    // 0x1804ee8a4: xor rax, r13
    rax = v3730;

    // 0x1804ee8ab: mov rdx, rax
    rdx = v3741;

    // 0x1804ee8bd: mov r12, rax
    r12 = v3741;

    // 0x1804ee8ce: or r14, r15
    r14 = v3707;

    // 0x1804ee8e2: mov r15, r11
    r15 = v3052;

    // 0x1804ee8e5: mov r9, r11
    r9 = v3052;

    // 0x1804ee8e8: xor r15, rdx
    r15 = v3816;

    // 0x1804ee8ef: mov rax, r15
    rax = v3829;

    // 0x1804ee8f6: mov rsi, r15
    rsi = v3829;

    // 0x1804ee90a: mov r15, r8
    r15 = v3635;

    // 0x1804ee942: mov r12, r9
    r12 = v3820;

    // 0x1804ee94c: xor r12, rdx
    r12 = v3928;

    // 0x1804ee953: mov rax, r12
    rax = v3950;

    // 0x1804ee95a: mov r13, r12
    r13 = v3950;

    // 0x1804ee9a2: mov r12, r9
    r12 = v3820;

    // 0x1804ee9a5: xor r12, r8
    r12 = v4046;

    // 0x1804ee9ac: mov rax, r12
    rax = v4057;

    // 0x1804ee9b3: mov r13, r12
    r13 = v4057;

    // 0x1804ee9dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1804ee9e3: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1804ee9ed: mov r8, qword ptr [r9 + 0x50]
    r8 = v2234;

    // 0x1804ee9f8: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x1804eea03: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1804eea1f: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x1804eea2d: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x1804eea50: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2975;

    // 0x1804eea76: mov r10, rax
    r10 = v4263;

    // 0x1804eea7d: add r15, r14
    r15 = v3885;

    // 0x1804eea8e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2865;

    // 0x1804eea9a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3820;

    // 0x1804eeaa1: mov rdx, rbx
    rdx = v4324;

    // 0x1804eeaae: mov rax, r15
    rax = v4336;

    // 0x1804eeab1: sub rax, rbx
    rax = v4338;

    // 0x1804eeab4: mov r13, qword ptr [rbp - 0x48]
    r13 = v3617;

    // 0x1804eeab8: mov rcx, r13
    rcx = v4348;

    // 0x1804eeabb: imul rcx, rax
    rcx = v4340;

    // 0x1804eeac6: add rax, rdx
    rax = v4328;

    // 0x1804eead3: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x1804eeb07: mov rdx, rdi
    rdx = v4307;

    // 0x1804eeb0e: add rsi, r10
    rsi = v4424;

    // 0x1804eeb11: mov r8, qword ptr [rbp - 0x40]
    r8 = v2895;

    // 0x1804eeb15: imul rcx, r8
    rcx = v4356;

    // 0x1804eeb1c: mov rdi, r11
    rdi = v4303;

    // 0x1804eeb3c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3083;

    // 0x1804eeb44: mov rsi, rdx
    rsi = v4515;

    // 0x1804eeb4b: or rax, rsi
    rax = v4489;

    // 0x1804eeb5c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3156;

    // 0x1804eeb74: or rax, rsi
    rax = v4575;

    // 0x1804eeb77: mov rsi, r15
    rsi = v4336;

    // 0x1804eeb7a: mov rcx, r15
    rcx = v4336;

    // 0x1804eeb83: mov r14, rdi
    r14 = v4460;

    // 0x1804eeb86: mov r10, r13
    r10 = v4348;

    // 0x1804eeb89: imul rcx, r13
    rcx = v4593;

    // 0x1804eeb90: imul rcx, r8
    rcx = v4617;

    // 0x1804eeba5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3667;

    // 0x1804eebac: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3687;

    // 0x1804eebb7: or rdx, rax
    rdx = v4633;

    // 0x1804eebc0: mov r15, r14
    r15 = v4609;

    // 0x1804eebc3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4263;

    // 0x1804eebcb: add rsi, rdx
    rsi = v4682;

    // 0x1804eebdd: mov r14, qword ptr [rbp - 0x18]
    r14 = v2865;

    // 0x1804eec12: or rcx, rax
    rcx = v4790;

    // 0x1804eec39: or rcx, rax
    rcx = v4871;

    // 0x1804eec43: mov rax, r15
    rax = v4885;

    // 0x1804eec53: imul rax, r10
    rax = v4889;

    // 0x1804eec5a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2895;

    // 0x1804eec5e: imul rax, r10
    rax = v4911;

    // 0x1804eec76: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3687;

    // 0x1804eec83: or rdx, rcx
    rdx = v4929;

    // 0x1804eec86: mov rcx, r15
    rcx = v4885;

    // 0x1804eec8f: mov r12, rsi
    r12 = v4897;

    // 0x1804eec96: add rcx, rdx
    rcx = v4980;

    // 0x1804eecb3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x1804eece0: mov r15, qword ptr [rbp - 0x50]
    r15 = v3083;

    // 0x1804eecf0: or rcx, rax
    rcx = v5089;

    // 0x1804eed13: or rcx, rax
    rcx = v5170;

    // 0x1804eed1d: mov rax, rsi
    rax = v5184;

    // 0x1804eed2d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3617;

    // 0x1804eed31: imul rax, r13
    rax = v5188;

    // 0x1804eed38: imul rax, r10
    rax = v5212;

    // 0x1804eed5a: or rdx, rcx
    rdx = v5228;

    // 0x1804eed5d: mov rcx, rsi
    rcx = v5184;

    // 0x1804eed6a: add rcx, rdx
    rcx = v5277;

    // 0x1804eed87: mov r8, r9
    r8 = v4378;

    // 0x1804eeda4: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4142;

    // 0x1804eedbe: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x1804eedca: add r10, rsi
    r10 = v5347;

    // 0x1804eedde: mov rdi, r15
    rdi = v5106;

    // 0x1804eedec: or rax, rcx
    rax = v5415;

    // 0x1804eedf4: mov r12, qword ptr [rbp - 0x20]
    r12 = v3156;

    // 0x1804eee13: or rax, rcx
    rax = v5496;

    // 0x1804eee20: imul rcx, r13
    rcx = v5512;

    // 0x1804eee24: mov rdx, r11
    rdx = v5196;

    // 0x1804eee86: mov r14, rbx
    r14 = v4324;

    // 0x1804eee9d: mov r8, rdi
    r8 = v5430;

    // 0x1804eeea3: mov r10, rsi
    r10 = v5683;

    // 0x1804eeeaa: or rcx, r10
    rcx = v5657;

    // 0x1804eeec4: mov rdi, r15
    rdi = v5494;

    // 0x1804eeeca: or rcx, r10
    rcx = v5741;

    // 0x1804eeed4: mov rdx, rbx
    rdx = v5755;

    // 0x1804eeeda: imul rdx, r13
    rdx = v5759;

    // 0x1804eeede: mov rsi, r11
    rsi = v5196;

    // 0x1804eef0c: mov r10, rsi
    r10 = v5848;

    // 0x1804eef13: or rcx, r10
    rcx = v5822;

    // 0x1804eef30: or rcx, r10
    rcx = v5904;

    // 0x1804eef33: mov rdx, rbx
    rdx = v5755;

    // 0x1804eef36: mov r9, rbx
    r9 = v5755;

    // 0x1804eef3c: imul rdx, r13
    rdx = v5922;

    // 0x1804eef40: mov rsi, r11
    rsi = v5196;

    // 0x1804eef68: mov r10, rsi
    r10 = v6009;

    // 0x1804eef6f: or rcx, r10
    rcx = v5985;

    // 0x1804eef8c: or rcx, r10
    rcx = v6065;

    // 0x1804eef8f: mov rdx, rbx
    rdx = v5755;

    // 0x1804eef95: imul rdx, r13
    rdx = v6081;

    // 0x1804eef99: mov rsi, r11
    rsi = v5196;

    // 0x1804eefc8: or rcx, rdx
    rcx = v6146;

    // 0x1804eefe7: or rcx, rdx
    rcx = v6223;

    // 0x1804eefea: mov rdx, r9
    rdx = v5920;

    // 0x1804eeff0: imul rdx, r13
    rdx = v6239;

    // 0x1804eeff4: mov rsi, r11
    rsi = v5196;

    // 0x1804ef01e: mov rdx, r8
    rdx = v6329;

    // 0x1804ef025: or rax, rdx
    rax = v6305;

    // 0x1804ef040: or rax, rdx
    rax = v6384;

    // 0x1804ef043: mov rcx, r9
    rcx = v5920;

    // 0x1804ef04c: imul rcx, r13
    rcx = v6407;

    // 0x1804ef064: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6427;

    // 0x1804ef071: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3687;

    // 0x1804ef07c: or rcx, rax
    rcx = v6439;

    // 0x1804ef08a: add r9, rcx
    r9 = v6501;

    // 0x1804ef08d: mov r13, r9
    r13 = v6513;

    // 0x1804ef09a: mov r11, qword ptr [rbp - 0x60]
    r11 = v2818;

    // 0x1804ef0af: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2992;

    // 0x1804ef0e1: mov r8, r14
    r8 = v5651;

    // 0x1804ef0e4: xor r8, rdx
    r8 = v6594;

    // 0x1804ef0eb: mov rax, r8
    rax = v6605;

    // 0x1804ef0f2: mov rsi, r8
    rsi = v6605;

    // 0x1804ef10f: mov r10, r14
    r10 = v5651;

    // 0x1804ef112: xor r10, r8
    r10 = v6647;

    // 0x1804ef119: mov rax, r10
    rax = v6658;

    // 0x1804ef120: mov r15, r10
    r15 = v6658;

    // 0x1804ef14d: mov r8, r14
    r8 = v5651;

    // 0x1804ef150: xor r8, rdx
    r8 = v6724;

    // 0x1804ef157: mov rax, r8
    rax = v6735;

    // 0x1804ef15e: mov r10, r8
    r10 = v6735;

    // 0x1804ef176: mov rax, qword ptr [rbp - 0x18]
    rax = v2865;

    // 0x1804ef186: add r9, qword ptr [rbp - 0x58]
    r9 = v6575;

    // 0x1804ef1a4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2917;

    // 0x1804ef1ab: imul r12, r8
    r12 = v6831;

    // 0x1804ef1af: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2895;

    // 0x1804ef1c2: mov r11, r8
    r11 = v6833;

    // 0x1804ef1c5: imul r11, rdi
    r11 = v6850;

    // 0x1804ef1dd: imul rdi, rax
    rdi = v6860;

    // 0x1804ef1fb: mov rax, qword ptr [rbp - 0x48]
    rax = v3617;

    // 0x1804ef205: mov r9, rcx
    r9 = v6839;

    // 0x1804ef208: imul rdi, rax
    rdi = v6914;

    // 0x1804ef22c: mov r13, rax
    r13 = v6993;

    // 0x1804ef240: mov rdi, r14
    rdi = v5651;

    // 0x1804ef243: mov r10, r14
    r10 = v5651;

    // 0x1804ef246: xor r10, r8
    r10 = v7008;

    // 0x1804ef24d: mov rax, r10
    rax = v7021;

    // 0x1804ef254: mov r14, r10
    r14 = v7021;

    // 0x1804ef263: mov rax, qword ptr [rbp - 0x28]
    rax = v6261;

    // 0x1804ef267: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6288;

    // 0x1804ef2a2: mov r8, rdi
    r8 = v7010;

    // 0x1804ef2a5: mov r14, rdi
    r14 = v7010;

    // 0x1804ef2a8: xor r8, rsi
    r8 = v7135;

    // 0x1804ef2af: mov rax, r8
    rax = v7148;

    // 0x1804ef2b6: mov r10, r8
    r10 = v7148;

    // 0x1804ef301: mov r10, rdi
    r10 = v7010;

    // 0x1804ef304: xor r10, r8
    r10 = v7253;

    // 0x1804ef30b: mov rax, r10
    rax = v7264;

    // 0x1804ef312: mov rdi, r10
    rdi = v7264;

    // 0x1804ef34f: mov r8, r11
    r8 = v7346;

    // 0x1804ef352: sub r8, r15
    r8 = v7376;

    // 0x1804ef35f: mov rdx, r14
    rdx = v7139;

    // 0x1804ef362: mov rax, r14
    rax = v7139;

    // 0x1804ef365: xor rax, r9
    rax = v7386;

    // 0x1804ef36c: mov rsi, rax
    rsi = v7399;

    // 0x1804ef373: mov r10, rax
    r10 = v7399;

    // 0x1804ef39d: xor r14, r8
    r14 = v7444;

    // 0x1804ef3a4: mov rdi, r14
    rdi = v7453;

    // 0x1804ef3ab: mov rsi, r14
    rsi = v7453;

    // 0x1804ef3c6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x1804ef3fe: mov r14, rax
    r14 = v7581;

    // 0x1804ef40f: mov r8, rdx
    r8 = v7388;

    // 0x1804ef412: xor r8, rdi
    r8 = v7596;

    // 0x1804ef419: mov rax, r8
    rax = v7607;

    // 0x1804ef420: mov r10, r8
    r10 = v7607;

    // 0x1804ef430: mov rax, qword ptr [rbp - 0x20]
    rax = v6446;

    // 0x1804ef475: mov r8, rdx
    r8 = v7388;

    // 0x1804ef478: xor r8, rdi
    r8 = v7719;

    // 0x1804ef47f: mov rax, r8
    rax = v7730;

    // 0x1804ef486: mov r10, r8
    r10 = v7730;

    // 0x1804ef4d3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3820;

    // 0x1804ef4da: mov r10, r14
    r10 = v7837;

    // 0x1804ef4dd: xor r10, rdi
    r10 = v7835;

    // 0x1804ef4e4: mov rax, r10
    rax = v7848;

    // 0x1804ef4eb: mov r9, r10
    r9 = v7848;

    // 0x1804ef4fb: mov rax, qword ptr [rbp - 0x68]
    rax = v6789;

    // 0x1804ef4ff: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6808;

    // 0x1804ef506: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7646;

    // 0x1804ef523: sub rax, r15
    rax = v7929;

    // 0x1804ef526: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7532;

    // 0x1804ef52d: sub rax, rdx
    rax = v7931;

    // 0x1804ef547: xor r14, rsi
    r14 = v7959;

    // 0x1804ef54e: mov rax, r14
    rax = v7968;

    // 0x1804ef555: mov rdi, r14
    rdi = v7968;

    // 0x1804ef582: mov r13, rax
    r13 = v8032;

    // 0x1804ef58f: sub r11, r15
    r11 = v8056;

    // 0x1804ef592: sub r11, rdx
    r11 = v8064;

    // 0x1804ef595: sub r11, r10
    r11 = v8072;

    // 0x1804ef5b7: add r12, r15
    r12 = v8114;

    // 0x1804ef5ba: add r12, rdx
    r12 = v8122;

    // 0x1804ef5bd: add r12, r10
    r12 = v8130;

    // 0x1804ef5cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v4263;

    // 0x1804ef5d9: add rcx, rax
    rcx = v8148;

    // 0x1804ef5e0: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v2805;

    // 0x1804ef5e7: mov rcx, rsi
    rcx = v8188;

    // 0x1804ef5ea: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4155;

    // 0x1804ef5f1: sub rcx, rdx
    rcx = t4;

    // 0x1804ef5f4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2917;

    // 0x1804ef5fb: mov rax, rbx
    rax = v8202;

    // 0x1804ef5fe: imul rax, rcx
    rax = v8194;

    // 0x1804ef602: mov r11, qword ptr [rbp - 0x178]
    r11 = v4194;

    // 0x1804ef609: mov r15, r11
    r15 = v8210;

    // 0x1804ef60c: sub r15, rdx
    r15 = t5;

    // 0x1804ef60f: sub r15, rax
    r15 = t6;

    // 0x1804ef612: mov r14, qword ptr [rbp - 0x50]
    r14 = v6868;

    // 0x1804ef616: imul r15, r14
    r15 = v8222;

    // 0x1804ef61a: add r15, rax
    r15 = t7;

    // 0x1804ef61d: add rdx, r15
    rdx = t8;

    // 0x1804ef620: sub rcx, r15
    rcx = t9;

    // 0x1804ef623: neg r15
    r15 = t10;

    // 0x1804ef626: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6924;

    // 0x1804ef62a: or rdi, qword ptr [rbp - 0x38]
    rdi = v8268;

    // 0x1804ef62e: mov rax, rdi
    rax = v8270;

    // 0x1804ef631: imul rax, r15
    rax = v8260;

    // 0x1804ef635: add rdx, rax
    rdx = t11;

    // 0x1804ef638: sub rcx, rax
    rcx = t12;

    // 0x1804ef63b: sub r15, rax
    r15 = t13;

    // 0x1804ef63e: mov r10, r13
    r10 = v8043;

    // 0x1804ef641: or r10, qword ptr [rbp - 0x28]
    r10 = v7519;

    // 0x1804ef649: add rdx, rcx
    rdx = v8283;

    // 0x1804ef64c: sub r15, rcx
    r15 = v8299;

    // 0x1804ef653: add r15, rdx
    r15 = v8320;

    // 0x1804ef656: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4168;

    // 0x1804ef65d: mov rax, r11
    rax = v8210;

    // 0x1804ef660: sub rax, rdx
    rax = t14;

    // 0x1804ef663: imul rax, rbx
    rax = v8352;

    // 0x1804ef667: mov r11, rax
    r11 = v8360;

    // 0x1804ef674: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x1804ef67b: sub rax, rdx
    rax = t15;

    // 0x1804ef67e: sub rax, r11
    rax = t16;

    // 0x1804ef68b: add rcx, rax
    rcx = t17;

    // 0x1804ef68e: imul rcx, r14
    rcx = v8395;

    // 0x1804ef692: add rcx, r11
    rcx = t18;

    // 0x1804ef695: add rdx, rcx
    rdx = t19;

    // 0x1804ef698: neg rcx
    rcx = t20;

    // 0x1804ef69b: mov r12, rdi
    r12 = v8270;

    // 0x1804ef69e: or r12, r10
    r12 = v8431;

    // 0x1804ef6a1: or r12, r8
    r12 = v8433;

    // 0x1804ef6a8: imul r12, rcx
    r12 = v8423;

    // 0x1804ef6ac: add r12, rdx
    r12 = t21;

    // 0x1804ef6c8: or rdx, rdi
    rdx = v8270;

    // 0x1804ef6cb: imul rdx, qword ptr [rbp - 0x1d8]
    rdx = v3033;

    // 0x1804ef6d3: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3012;

    // 0x1804ef6da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3820;

    // 0x1804ef6e1: add rax, r11
    rax = v8514;

    // 0x1804ef6e4: sub rax, rdx
    rax = t22;

    // 0x1804ef6e7: add rdx, qword ptr [rbp - 0x58]
    rdx = v8508;

    // 0x1804ef6eb: mov r14, r10
    r14 = v8309;

    // 0x1804ef6ee: or r14, r8
    r14 = v8158;

    // 0x1804ef6f5: add rdx, rax
    rdx = v8532;

    // 0x1804ef6f8: mov rax, qword ptr [rbp - 0x138]
    rax = v7106;

    // 0x1804ef706: sub rsi, r11
    rsi = v8188;

    // 0x1804ef709: mov r8, r11
    r8 = v8514;

    // 0x1804ef716: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3595;

    // 0x1804ef71d: or rcx, qword ptr [rbp - 0x1c0]
    rcx = v3434;

    // 0x1804ef729: or rcx, qword ptr [rbp - 0x1c8]
    rcx = v3485;

    // 0x1804ef73d: or rax, r14
    rax = v8542;

    // 0x1804ef752: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4181;

    // 0x1804ef769: mov r11, qword ptr [rbp - 0x108]
    r11 = v7808;

    // 0x1804ef777: add rax, r8
    rax = v8578;

    // 0x1804ef788: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x1804ef78f: mov r11, qword ptr [rbp - 0x10]
    r11 = v8169;

    // 0x1804ef7af: mov r12, rbx
    r12 = v8712;

    // 0x1804ef7be: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8158;

    // 0x1804ef7c4: imul rax, rcx
    rax = v8671;

    // 0x1804ef7e0: mov rax, qword ptr [rbp - 0x198]
    rax = v4237;

    // 0x1804ef7e7: sub rax, r8
    rax = v8833;

    // 0x1804ef7ea: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2917;

    // 0x1804ef7f5: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5347;

    // 0x1804ef7fc: sub rdx, r8
    rdx = v8849;

    // 0x1804ef7ff: sub rdx, rax
    rdx = v8851;

    // 0x1804ef802: mov r15, qword ptr [rbp - 0x50]
    r15 = v6868;

    // 0x1804ef806: imul rdx, r15
    rdx = v8859;

    // 0x1804ef80a: add rdx, rax
    rdx = v8869;

    // 0x1804ef81e: lea rcx, [rdx + r8]
    rcx = v8873;

    // 0x1804ef825: imul rdi, rdx
    rdi = v8897;

    // 0x1804ef829: sub rdx, r8
    rdx = v8897;

    // 0x1804ef84d: add rcx, rsi
    rcx = v8943;

    // 0x1804ef850: sub rax, rsi
    rax = v8955;

    // 0x1804ef857: add rax, rcx
    rax = v8963;

    // 0x1804ef862: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4222;

    // 0x1804ef87a: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4209;

    // 0x1804ef89a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6993;

    // 0x1804ef8a9: mov rax, qword ptr [rbp - 0x78]
    rax = v7581;

    // 0x1804ef8b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2865;

    // 0x1804ef8c1: mov r10, rax
    r10 = v9087;

    // 0x1804ef8cc: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4033;

    // 0x1804ef8db: or rcx, r10
    rcx = v9094;

    // 0x1804ef8de: mov r11, qword ptr [rbp - 0x28]
    r11 = v7519;

    // 0x1804ef8ee: or rax, rdi
    rax = v9060;

    // 0x1804ef8f1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6924;

    // 0x1804ef8f5: or rax, rdi
    rax = v9155;

    // 0x1804ef8f8: or rax, rcx
    rax = v9157;

    // 0x1804ef902: add rdx, rsi
    rdx = v9171;

    // 0x1804ef905: add rax, qword ptr [rbp - 0x168]
    rax = v5588;

    // 0x1804ef934: imul rcx, rdi
    rcx = v9228;

    // 0x1804ef938: mov rsi, rdi
    rsi = v9155;

    // 0x1804ef93b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7308;

    // 0x1804ef94f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7328;

    // 0x1804ef957: add rax, rcx
    rax = v9236;

    // 0x1804ef95a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7911;

    // 0x1804ef96e: mov r13, qword ptr [rbp - 0x98]
    r13 = v8032;

    // 0x1804ef979: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8012;

    // 0x1804ef983: sub rdx, rcx
    rdx = v9304;

    // 0x1804ef986: mov r8, rdx
    r8 = v9312;

    // 0x1804ef99d: add rax, rcx
    rax = v9332;

    // 0x1804ef9b1: add rcx, rdx
    rcx = v9350;

    // 0x1804ef9ce: mov r8, r14
    r8 = v8843;

    // 0x1804ef9d1: imul r10, r14
    r10 = v9385;

    // 0x1804ef9df: imul r8, rax
    r8 = v9399;

    // 0x1804ef9f0: imul rax, r15
    rax = v9407;

    // 0x1804efa04: imul rcx, rsi
    rcx = v9429;

    // 0x1804efa1c: sub r8, rdx
    r8 = v9441;

    // 0x1804efa30: sub r8, rsi
    r8 = v9463;

    // 0x1804efa44: sub r8, rdi
    r8 = v9485;

    // 0x1804efa47: mov r9, r8
    r9 = v9507;

    // 0x1804efa5b: mov r9, r10
    r9 = v9395;

    // 0x1804efa6b: add r9, rdx
    r9 = v9549;

    // 0x1804efa6e: add r9, rsi
    r9 = v9557;

    // 0x1804efa71: add r9, rdi
    r9 = v9565;

    // 0x1804efa74: add r9, r8
    r9 = v9573;

    // 0x1804efa8f: pop rbp
    rbp = v2057;

    // 0x18103cf74: mov rbp, rsp
    rbp = v9620;

    // 0x18103cf7e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8983;

    // 0x18103cf99: mov rdx, rdi
    rdx = v9642;

    // 0x18103cfb7: mov rdx, rcx
    rdx = v9724;

    // 0x18103cfbe: or r9, rdx
    r9 = v9664;

    // 0x18103cfc1: mov rdx, rdi
    rdx = v9642;

    // 0x18103cfed: or r9, rax
    r9 = v9797;

    // 0x18103cffa: mov rsi, rdi
    rsi = v9642;

    // 0x18103cffd: xor rsi, rdx
    rsi = v9811;

    // 0x18103d004: mov rax, rsi
    rax = v9822;

    // 0x18103d00b: mov r15, qword ptr [r12 + 0x198]
    r15 = v9362;

    // 0x18103d01c: mov r10, rsi
    r10 = v9822;

    // 0x18103d021: shr r10, cl
    r10 = v9854;

    // 0x18103d03a: mov r11, rdi
    r11 = v9642;

    // 0x18103d03d: xor r11, rsi
    r11 = v9885;

    // 0x18103d044: mov rax, r11
    rax = v9896;

    // 0x18103d04b: mov rdx, r11
    rdx = v9896;

    // 0x18103d050: shr rdx, cl
    rdx = v9909;

    // 0x18103d079: mov r11, rdi
    r11 = v9642;

    // 0x18103d07c: xor r11, r10
    r11 = v9956;

    // 0x18103d083: mov rax, r11
    rax = v9967;

    // 0x18103d08a: mov r14, r11
    r14 = v9967;

    // 0x18103d095: shr r14, cl
    r14 = v9980;

    // 0x18103d0c8: mov r11, rdi
    r11 = v9642;

    // 0x18103d0cb: xor r11, rsi
    r11 = v10047;

    // 0x18103d0d2: mov rax, r11
    rax = v10058;

    // 0x18103d0d9: mov r14, r11
    r14 = v10058;

    // 0x18103d0de: shr r14, cl
    r14 = v10071;

    // 0x18103d116: mov rbx, rax
    rbx = v10141;

    // 0x18103d119: mov r14, rax
    r14 = v10141;

    // 0x18103d17f: add rbx, r9
    rbx = v9804;

    // 0x18103d195: imul rcx, rax
    rcx = v10266;

    // 0x18103d1d1: mov r9, rdi
    r9 = v9642;

    // 0x18103d1d4: mov rcx, rdi
    rcx = v9642;

    // 0x18103d1de: mov rsi, rdi
    rsi = v9642;

    // 0x18103d201: mov r13, rdi
    r13 = v9642;

    // 0x18103d204: xor r13, rdx
    r13 = v10415;

    // 0x18103d20b: mov rax, r13
    rax = v10426;

    // 0x18103d224: mov r12, r13
    r12 = v10426;

    // 0x18103d236: or rsi, r11
    rsi = v10392;

    // 0x18103d24a: mov r13, rdi
    r13 = v9642;

    // 0x18103d24d: xor r13, rdx
    r13 = v10512;

    // 0x18103d254: mov rax, r13
    rax = v10523;

    // 0x18103d25b: mov r11, r13
    r11 = v10523;

    // 0x18103d28a: mov rax, r9
    rax = v10348;

    // 0x18103d28d: xor rax, rdi
    rax = v10583;

    // 0x18103d294: mov r12, rax
    r12 = v10594;

    // 0x18103d29b: mov r13, rax
    r13 = v10594;

    // 0x18103d2c8: mov r12, r14
    r12 = v10145;

    // 0x18103d2e2: mov rax, r9
    rax = v10348;

    // 0x18103d2e5: xor rax, r8
    rax = v10684;

    // 0x18103d2ec: mov rdx, rax
    rdx = v10695;

    // 0x18103d2f3: mov rdi, rax
    rdi = v10695;

    // 0x18103d327: mov rdx, rax
    rdx = v10760;

    // 0x18103d331: add rsi, r12
    rsi = v10767;

    // 0x18103d334: mov rax, qword ptr [rbp - 0x20]
    rax = v10287;

    // 0x18103d33b: mov r11, rsi
    r11 = v10802;

    // 0x18103d377: add rcx, rax
    rcx = v10833;

    // 0x18103d37a: mov r8, rcx
    r8 = v10871;

    // 0x18103d388: sub rdi, r9
    rdi = v10892;

    // 0x18103d38b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v10123;

    // 0x18103d392: mov rax, r14
    rax = v10902;

    // 0x18103d3a0: sub rsi, r9
    rsi = v10910;

    // 0x18103d3a3: sub rsi, rax
    rsi = v10912;

    // 0x18103d3aa: sub rdi, rax
    rdi = v10928;

    // 0x18103d3ad: add rax, r9
    rax = v10348;

    // 0x18103d3b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10274;

    // 0x18103d3b4: imul rsi, rdx
    rsi = v10920;

    // 0x18103d3b8: add rax, rsi
    rax = v10950;

    // 0x18103d3c2: mov r10, rdi
    r10 = v10973;

    // 0x18103d3ef: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8771;

    // 0x18103d3f6: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x18103d411: mov rax, qword ptr [rbp - 0x30]
    rax = v10333;

    // 0x18103d419: add rsi, rdi
    rsi = v11044;

    // 0x18103d42e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2398;

    // 0x18103d45b: mov r10, qword ptr [rbp - 0x28]
    r10 = v9673;

    // 0x18103d463: mov r8, rdi
    r8 = v11158;

    // 0x18103d46a: or rax, r8
    rax = v11132;

    // 0x18103d47a: mov r11, qword ptr [rbp - 0x70]
    r11 = v9744;

    // 0x18103d496: or rax, rsi
    rax = v11213;

    // 0x18103d4a0: mov r12, r8
    r12 = v11227;

    // 0x18103d4aa: add r12, rax
    r12 = v11220;

    // 0x18103d4b7: imul rax, rdx
    rax = v11253;

    // 0x18103d4bb: mov rsi, rax
    rsi = v11261;

    // 0x18103d4d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10372;

    // 0x18103d4de: or rdi, rax
    rdi = v11271;

    // 0x18103d4e1: mov rax, r8
    rax = v11227;

    // 0x18103d4e4: mov rbx, r8
    rbx = v11227;

    // 0x18103d4f2: add rdi, rax
    rdi = v11322;

    // 0x18103d513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10333;

    // 0x18103d530: mov rdx, r9
    rdx = v10348;

    // 0x18103d549: mov r8, rdi
    r8 = v11474;

    // 0x18103d550: or r12, r8
    r12 = v11450;

    // 0x18103d56e: or r12, rsi
    r12 = v11525;

    // 0x18103d571: mov r13, rbx
    r13 = v11312;

    // 0x18103d57b: mov rcx, r14
    rcx = v10902;

    // 0x18103d57e: add r13, r12
    r13 = v11532;

    // 0x18103d58b: mov r9, qword ptr [rbp - 0x48]
    r9 = v10274;

    // 0x18103d58f: imul rsi, r9
    rsi = v11565;

    // 0x18103d593: mov rdi, rsi
    rdi = v11575;

    // 0x18103d596: mov r12, rdx
    r12 = v11446;

    // 0x18103d5aa: mov rax, qword ptr [rbp - 0x50]
    rax = v10352;

    // 0x18103d5b1: mov r10, qword ptr [rbp - 0x18]
    r10 = v10372;

    // 0x18103d5c0: or r8, rsi
    r8 = v11587;

    // 0x18103d5c3: mov rsi, rbx
    rsi = v11312;

    // 0x18103d5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v10760;

    // 0x18103d5d4: add r8, rsi
    r8 = v11642;

    // 0x18103d5e4: mov r13, qword ptr [rbp - 0x30]
    r13 = v10333;

    // 0x18103d606: mov rdx, r15
    rdx = v9835;

    // 0x18103d633: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9673;

    // 0x18103d641: or rdi, rsi
    rdi = v11772;

    // 0x18103d648: mov rsi, r11
    rsi = v11192;

    // 0x18103d664: or rdi, rsi
    rdi = v11838;

    // 0x18103d66e: mov rsi, r11
    rsi = v11861;

    // 0x18103d682: mov r8, rdi
    r8 = v11854;

    // 0x18103d685: sub rcx, rsi
    rcx = v11879;

    // 0x18103d688: imul rcx, r9
    rcx = v11889;

    // 0x18103d68c: mov r9, rcx
    r9 = v11897;

    // 0x18103d6a1: lea r15, [rsi + r8]
    r15 = v11887;

    // 0x18103d6a5: mov rbx, r8
    rbx = v11887;

    // 0x18103d6bd: or r10, rdi
    r10 = v11907;

    // 0x18103d6c4: mov rdi, r11
    rdi = v11861;

    // 0x18103d6dc: add rdi, r10
    rdi = v11992;

    // 0x18103d6df: sub rdi, rsi
    rdi = v12022;

    // 0x18103d6e5: mov r8, rdi
    r8 = v12038;

    // 0x18103d72a: add rsi, rdi
    rsi = v12094;

    // 0x18103d73e: mov rax, rdx
    rax = v11728;

    // 0x18103d74b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10871;

    // 0x18103d76f: mov r15, qword ptr [rbp - 0x110]
    r15 = v10190;

    // 0x18103d77a: sub rcx, rsi
    rcx = v12176;

    // 0x18103d78a: add rsi, qword ptr [rbp - 0x68]
    rsi = v11094;

    // 0x18103d792: add rsi, rdx
    rsi = v12208;

    // 0x18103d79c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8771;

    // 0x18103d7a3: mov r11, qword ptr [r9 + 0xf0]
    r11 = v8688;

    // 0x18103d7c6: mov r10, r11
    r10 = v12241;

    // 0x18103d7d9: or r10, rdx
    r10 = v12247;

    // 0x18103d7dc: mov rdi, rbx
    rdi = v11916;

    // 0x18103d7e9: mov rsi, r12
    rsi = v11581;

    // 0x18103d7ec: sbb rsi, r11
    rsi = v12329;

    // 0x18103d7f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v10220;

    // 0x18103d805: mov rcx, rdi
    rcx = v12356;

    // 0x18103d808: add rcx, r10
    rcx = v12301;

    // 0x18103d80b: mov rdx, rsi
    rdx = v12352;

    // 0x18103d811: mov rax, qword ptr [r9 + 0xb8]
    rax = v8553;

    // 0x18103d818: lea r8d, [rax + 0x10]
    r8 = t23;

    // 0x18103d81c: and r8d, 0xfffffff
    r8 = t24;

    // 0x18103d823: mov r9, rax
    r9 = v12380;

    // 0x18103d826: shr r9, 0x1c
    r9 = t25;

    // 0x18103d830: setb bl
    rbx = t26;

    // 0x18103d833: add r9d, ebx
    r9 = t27;

    // 0x18103d836: mov r14, r9
    r14 = v12420;

    // 0x18103d839: shl r14, 0x1c
    r14 = t28;

    // 0x18103d83d: or r8, r14
    r8 = t29;

    // 0x18103d840: mov r14, rax
    r14 = v12380;

    // 0x18103d847: shr r14, 0x38
    r14 = t30;

    // 0x18103d852: sete r9b
    r9 = t31;

    // 0x18103d856: and bl, r9b
    rbx = t32;

    // 0x18103d859: add bl, r14b
    rbx = t33;

    // 0x18103d866: and r9, r8
    r9 = t34;

    // 0x18103d869: movzx r8d, bl
    r8 = t35;

    // 0x18103d86d: shl r8, 0x38
    r8 = t36;

    // 0x18103d871: or r9, r8
    r9 = t37;

    // 0x18103d87b: mov r8, r9
    r8 = v12508;

    // 0x18103d885: sub r8, r10
    r8 = t38;

    // 0x18103d88f: mov r9, rax
    r9 = v12380;

    // 0x18103d892: sbb r9, r11
    r9 = t39;

    // 0x18103d89c: sub r8, rdi
    r8 = v12539;

    // 0x18103d89f: sbb r9, rsi
    r9 = t40;

    // 0x18103d8aa: add rcx, r8
    rcx = v12362;

    // 0x18103d8b0: mov r15, qword ptr [rbp - 0x18]
    r15 = v11960;

    // 0x18103d8bb: mov rbx, r12
    rbx = v11581;

    // 0x18103d8be: sbb rbx, r11
    rbx = v12640;

    // 0x18103d8c8: sub r15, rdi
    r15 = v12621;

    // 0x18103d8cb: mov rdi, rbx
    rdi = v12642;

    // 0x18103d8ce: sbb rdi, rsi
    rdi = v12669;

    // 0x18103d8d1: sub r15, r8
    r15 = v12661;

    // 0x18103d8d4: sbb rdi, r9
    rdi = v12671;

    // 0x18103d8df: add r15, rcx
    r15 = v12603;

    // 0x18103d8fd: mov r9, r11
    r9 = v12241;

    // 0x18103d900: xor r9, rdx
    r9 = v12741;

    // 0x18103d907: mov rdi, r9
    rdi = v12752;

    // 0x18103d90e: mov r13, qword ptr [rbp - 0x90]
    r13 = v11728;

    // 0x18103d920: mov r10, r9
    r10 = v12752;

    // 0x18103d937: mov r14, r11
    r14 = v12241;

    // 0x18103d93a: xor r14, rbx
    r14 = v12804;

    // 0x18103d941: mov rdi, r14
    rdi = v12815;

    // 0x18103d948: mov r8, r14
    r8 = v12815;

    // 0x18103d96d: mov r9, r11
    r9 = v12241;

    // 0x18103d970: xor r9, rdx
    r9 = v12870;

    // 0x18103d977: mov rdi, r9
    rdi = v12881;

    // 0x18103d97e: mov rbx, r9
    rbx = v12881;

    // 0x18103d9d2: mov rbx, r11
    rbx = v12241;

    // 0x18103d9d9: xor rbx, r9
    rbx = v12988;

    // 0x18103d9e0: mov rdi, rbx
    rdi = v13010;

    // 0x18103d9e7: mov r14, rbx
    r14 = v13010;

    // 0x18103d9f1: shr r14, cl
    r14 = v13027;

    // 0x18103da20: mov rbx, r11
    rbx = v12241;

    // 0x18103da23: xor rbx, r9
    rbx = v13087;

    // 0x18103da2a: mov rdi, rbx
    rdi = v13098;

    // 0x18103da31: mov r14, rbx
    r14 = v13098;

    // 0x18103da73: mov r9, r12
    r9 = v11581;

    // 0x18103da76: xor r9, rdi
    r9 = v13191;

    // 0x18103da7d: mov rsi, r9
    rsi = v13202;

    // 0x18103da84: mov r8, r9
    r8 = v13202;

    // 0x18103da91: shr r8, cl
    r8 = v13215;

    // 0x18103daa6: mov rbx, r12
    rbx = v11581;

    // 0x18103daa9: mov r15, r12
    r15 = v11581;

    // 0x18103daac: xor rbx, r9
    rbx = v13244;

    // 0x18103dab3: mov rsi, rbx
    rsi = v13257;

    // 0x18103daba: mov r14, rbx
    r14 = v13257;

    // 0x18103dac0: shr r14, cl
    r14 = v13270;

    // 0x18103dae3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10220;

    // 0x18103dafa: sub rdi, rdx
    rdi = v13340;

    // 0x18103db2b: mov rbx, r15
    rbx = v13248;

    // 0x18103db2e: xor rbx, r9
    rbx = v13404;

    // 0x18103db35: mov rsi, rbx
    rsi = v13415;

    // 0x18103db3c: mov r14, rbx
    r14 = v13415;

    // 0x18103db42: shr r14, cl
    r14 = v13428;

    // 0x18103db73: mov rbx, r15
    rbx = v13248;

    // 0x18103db7d: xor rbx, r9
    rbx = v13482;

    // 0x18103db84: mov rsi, rbx
    rsi = v13504;

    // 0x18103db8b: mov r14, rbx
    r14 = v13504;

    // 0x18103db91: shr r14, cl
    r14 = v13517;

    // 0x18103dbd1: mov r14, r15
    r14 = v13248;

    // 0x18103dbd4: xor r14, rbx
    r14 = v13599;

    // 0x18103dbdb: mov rsi, r14
    rsi = v13610;

    // 0x18103dbe2: mov r15, r14
    r15 = v13610;

    // 0x18103dbe8: shr r15, cl
    r15 = v13623;

    // 0x18103dbfa: add rdi, rdx
    rdi = v13325;

    // 0x18103dbfd: sub r15, rdi
    r15 = v13654;

    // 0x18103dc1f: mov rax, rcx
    rax = v13707;

    // 0x18103dc2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12380;

    // 0x18103dc30: mov r9, rdx
    r9 = v13715;

    // 0x18103dc33: xor r9, r8
    r9 = t41;

    // 0x18103dc36: imul r9, r8
    r9 = t42;

    // 0x18103dc3a: mov rsi, r9
    rsi = v13726;

    // 0x18103dc3d: shr rsi, 0x3c
    rsi = t43;

    // 0x18103dc41: mov r10, r13
    r10 = v12765;

    // 0x18103dc4d: mov r15, r9
    r15 = v13726;

    // 0x18103dc52: shr r15, cl
    r15 = t44;

    // 0x18103dc55: mov ecx, esi
    rcx = t45;

    // 0x18103dc57: shr r15, cl
    r15 = t46;

    // 0x18103dc5a: add rax, rdi
    rax = v13661;

    // 0x18103dc5d: mov r12, rax
    r12 = v13779;

    // 0x18103dc6e: mov r13, rdx
    r13 = v13715;

    // 0x18103dc71: mov r11, rdx
    r11 = v13715;

    // 0x18103dc74: xor r13, rdi
    r13 = t47;

    // 0x18103dc77: imul r13, rdi
    r13 = t48;

    // 0x18103dc7b: mov rsi, r13
    rsi = v13813;

    // 0x18103dc7e: shr rsi, 0x3c
    rsi = t49;

    // 0x18103dc82: mov r14, r13
    r14 = v13813;

    // 0x18103dc87: shr r14, cl
    r14 = t50;

    // 0x18103dc8a: mov ecx, esi
    rcx = t51;

    // 0x18103dc8c: shr r14, cl
    r14 = t52;

    // 0x18103dc8f: xor r15, r9
    r15 = t53;

    // 0x18103dc92: imul r15, r8
    r15 = t54;

    // 0x18103dc96: xor r14, r13
    r14 = t55;

    // 0x18103dc99: imul r14, rdi
    r14 = t56;

    // 0x18103dc9d: mov rax, r10
    rax = v13739;

    // 0x18103dcaa: mov rax, qword ptr [rbp - 0x110]
    rax = v10190;

    // 0x18103dcbd: sub rdx, r12
    rdx = v13895;

    // 0x18103dccb: mov r12, rdx
    r12 = v13918;

    // 0x18103dcce: xor r15, r14
    r15 = t57;

    // 0x18103dcde: xor rdx, r15
    rdx = t58;

    // 0x18103dce8: sete r9b
    r9 = t59;

    // 0x18103dcfa: mov rsi, r11
    rsi = v13804;

    // 0x18103dcfd: xor rsi, r15
    rsi = t60;

    // 0x18103dd00: imul rsi, r15
    rsi = t61;

    // 0x18103dd04: mov rdi, rsi
    rdi = v13982;

    // 0x18103dd07: shr rdi, 0x3c
    rdi = t62;

    // 0x18103dd0b: mov r13, rsi
    r13 = v13982;

    // 0x18103dd10: shr r13, cl
    r13 = t63;

    // 0x18103dd13: mov ecx, edi
    rcx = t64;

    // 0x18103dd15: shr r13, cl
    r13 = t65;

    // 0x18103dd18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8771;

    // 0x18103dd1f: mov rcx, qword ptr [rdx]
    rcx = v8714;

    // 0x18103dd29: mov rcx, qword ptr [rdx + 0x78]
    rcx = v8340;

    // 0x18103dd34: mov rdi, qword ptr [rdx + 0x80]
    rdi = v8462;

    // 0x18103dd3b: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x18103dd65: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18103dd6c: mov r8, qword ptr [rdx + 0x188]
    r8 = v9196;

    // 0x18103dd7a: mov r8, qword ptr [rdx + 0x180]
    r8 = v9188;

    // 0x18103dd85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10812;

    // 0x18103dd89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11077;

    // 0x18103dd94: xor r13, rsi
    r13 = t66;

    // 0x18103dd97: imul r13, r15
    r13 = t67;

    // 0x18103dd9b: xor r13, r14
    r13 = t68;

    // 0x18103dda8: xor rcx, r13
    rcx = t69;

    // 0x18103ddb2: sete dl
    rdx = t70;

    // 0x18103ddc2: mov r15, r11
    r15 = v13804;

    // 0x18103ddc5: xor r15, r10
    r15 = t71;

    // 0x18103ddc8: imul r15, r10
    r15 = t72;

    // 0x18103ddcc: mov rsi, r15
    rsi = v14183;

    // 0x18103ddcf: shr rsi, 0x3c
    rsi = t73;

    // 0x18103ddd3: mov r13, r15
    r13 = v14183;

    // 0x18103ddd8: shr r13, cl
    r13 = t74;

    // 0x18103dddb: mov ecx, esi
    rcx = t75;

    // 0x18103dddd: shr r13, cl
    r13 = t76;

    // 0x18103dde0: xor r13, r15
    r13 = t77;

    // 0x18103dde3: imul r13, r10
    r13 = t78;

    // 0x18103dde7: mov r10d, r9d
    r10 = t79;

    // 0x18103ddea: and r10b, dl
    r10 = t80;

    // 0x18103dded: and r10b, al
    r10 = t81;

    // 0x18103ddf0: xor r13, r14
    r13 = t82;

    // 0x18103ddff: xor rcx, r13
    rcx = t83;

    // 0x18103de09: sete al
    rax = t84;

    // 0x18103de1c: mov r13, r11
    r13 = v13804;

    // 0x18103de1f: xor r13, r15
    r13 = t85;

    // 0x18103de22: imul r13, r15
    r13 = t86;

    // 0x18103de26: mov rsi, r13
    rsi = v14299;

    // 0x18103de29: shr rsi, 0x3c
    rsi = t87;

    // 0x18103de2d: mov r11, r13
    r11 = v14299;

    // 0x18103de32: shr r11, cl
    r11 = t88;

    // 0x18103de35: mov ecx, esi
    rcx = t89;

    // 0x18103de37: shr r11, cl
    r11 = t90;

    // 0x18103de3a: mov rax, qword ptr [rbp - 0x60]
    rax = v10954;

    // 0x18103de3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11058;

    // 0x18103de45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v11113;

    // 0x18103de50: mov rax, qword ptr [rbp - 0xe0]
    rax = v11350;

    // 0x18103de57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11417;

    // 0x18103de64: xor r11, r13
    r11 = t91;

    // 0x18103de67: imul r11, r15
    r11 = t92;

    // 0x18103de6b: xor r11, r14
    r11 = t93;

    // 0x18103de75: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13779;

    // 0x18103de79: sub r11, rbx
    r11 = v14371;

    // 0x18103de7c: mov rsi, r12
    rsi = v13922;

    // 0x18103de86: sub r11, r12
    r11 = v14391;

    // 0x18103de93: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13248;

    // 0x18103de9a: mov r15, rdx
    r15 = v14422;

    // 0x18103de9d: xor r15, rax
    r15 = v14420;

    // 0x18103dea4: mov rax, r15
    rax = v14433;

    // 0x18103deab: mov r14, r15
    r14 = v14433;

    // 0x18103deca: add r12, r11
    r12 = t94;

    // 0x18103ded7: mov rax, rdx
    rax = v14422;

    // 0x18103deda: mov r9, rdx
    r9 = v14422;

    // 0x18103dedd: xor rax, r13
    rax = v14478;

    // 0x18103dee4: mov rdx, rax
    rdx = v14491;

    // 0x18103deeb: mov r11, rax
    r11 = v14491;

    // 0x18103df23: mov rax, qword ptr [rbp - 0x90]
    rax = v11728;

    // 0x18103df2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v10333;

    // 0x18103df35: add r10, rbx
    r10 = v14389;

    // 0x18103df42: sub rbx, r10
    rbx = v14593;

    // 0x18103df78: mov r14, r9
    r14 = v14482;

    // 0x18103df7b: xor r14, rsi
    r14 = v14653;

    // 0x18103df82: mov rax, r14
    rax = v14664;

    // 0x18103df89: mov r15, r14
    r15 = v14664;

    // 0x18103dfc8: mov r15, r9
    r15 = v14482;

    // 0x18103dfcb: xor r15, rdx
    r15 = v14752;

    // 0x18103dfd2: mov rax, r15
    rax = v14763;

    // 0x18103dfd9: mov r13, r15
    r13 = v14763;

    // 0x18103e013: mov r13, rax
    r13 = v14844;

    // 0x18103e020: mov r14, r9
    r14 = v14482;

    // 0x18103e023: xor r14, rdx
    r14 = v14853;

    // 0x18103e02a: mov rax, r14
    rax = v14864;

    // 0x18103e031: mov r9, r14
    r9 = v14864;

    // 0x18103e050: mov rax, r9
    rax = v14908;

    // 0x18103e053: sub rax, qword ptr [rbp - 0x58]
    rax = v14926;

    // 0x18103e057: sub rax, qword ptr [rbp - 0x158]
    rax = v14928;

    // 0x18103e05e: sub rax, r12
    rax = v14936;

    // 0x18103e061: sub rax, rbx
    rax = v14944;

    // 0x18103e071: add r10, qword ptr [rbp - 0xa8]
    r10 = v14018;

    // 0x18103e078: add r10, rbx
    r10 = v14970;

    // 0x18103e08c: add rax, rcx
    rax = v14988;

    // 0x18103e0c2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v13689;

    // 0x18103e0d0: mov r10, qword ptr [rbp - 0x60]
    r10 = v14550;

    // 0x18103e0dc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v14046;

    // 0x18103e0e3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v14031;

    // 0x18103e0ea: sub rsi, rcx
    rsi = t95;

    // 0x18103e0f7: add rdx, rcx
    rdx = v15113;

    // 0x18103e10b: mov r15, qword ptr [rbp - 0x90]
    r15 = v11728;

    // 0x18103e11f: imul rcx, rdi
    rcx = t96;

    // 0x18103e123: sub rcx, rdx
    rcx = t97;

    // 0x18103e130: add rcx, rsi
    rcx = t98;

    // 0x18103e133: mov r11, qword ptr [rbp - 0x130]
    r11 = v13307;

    // 0x18103e13e: add rcx, rdx
    rcx = v15166;

    // 0x18103e163: sub rdi, rcx
    rdi = t99;

    // 0x18103e166: sub rdi, rdx
    rdi = v15242;

    // 0x18103e169: add rdi, rsi
    rdi = t100;

    // 0x18103e16c: mov rsi, rdi
    rsi = v15258;

    // 0x18103e183: sub r8, rdx
    r8 = v15281;

    // 0x18103e186: sub r8, rsi
    r8 = v15289;

    // 0x18103e196: mov r14, qword ptr [rbp - 0x68]
    r14 = v13905;

    // 0x18103e1ae: sub r8, rdx
    r8 = v15330;

    // 0x18103e1b1: sub r8, rsi
    r8 = v15338;

    // 0x18103e1b4: add rsi, r9
    rsi = v15317;

    // 0x18103e1b7: sub r8, r9
    r8 = v15346;

    // 0x18103e1ba: sub rdi, rsi
    rdi = v15258;

    // 0x18103e1bd: mov r9, rdi
    r9 = v15370;

    // 0x18103e1c4: mov r15, r10
    r15 = v15095;

    // 0x18103e1c7: sub r8, r9
    r8 = v15362;

    // 0x18103e1d7: add rdx, rcx
    rdx = v15203;

    // 0x18103e1da: add rdx, rsi
    rdx = v15404;

    // 0x18103e1dd: sub rdi, r9
    rdi = v15370;

    // 0x18103e1e0: add rdx, r9
    rdx = v15412;

    // 0x18103e1e3: mov r8, qword ptr [rbp - 0x98]
    r8 = v14603;

    // 0x18103e1ee: sub rdi, r10
    rdi = v15420;

    // 0x18103e1f1: add rdx, r10
    rdx = v15428;

    // 0x18103e205: add rcx, rdi
    rcx = v15460;

    // 0x18103e20f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v14261;

    // 0x18103e216: or rdx, qword ptr [rbp - 0x188]
    rdx = t101;

    // 0x18103e21d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15041;

    // 0x18103e228: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12380;

    // 0x18103e22c: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v12508;

    // 0x18103e233: sub rcx, rsi
    rcx = t102;

    // 0x18103e236: mov rdi, r13
    rdi = v14851;

    // 0x18103e240: or rdi, r8
    rdi = v15436;

    // 0x18103e24a: mov r10, r8
    r10 = v15436;

    // 0x18103e24d: or rdx, qword ptr [rbp - 0x180]
    rdx = t103;

    // 0x18103e254: setne dl
    rdx = t104;

    // 0x18103e257: or dl, r12b
    rdx = t105;

    // 0x18103e25a: and al, dl
    rax = t106;

    // 0x18103e25c: movzx eax, al
    rax = t107;

    // 0x18103e25f: or rax, rdi
    rax = v15590;

    // 0x18103e262: imul rax, rcx
    rax = t108;

    // 0x18103e266: add rax, rsi
    rax = t109;

    // 0x18103e270: mov r12, qword ptr [rbp - 0x48]
    r12 = v12241;

    // 0x18103e274: mov rax, r12
    rax = v15622;

    // 0x18103e277: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v12301;

    // 0x18103e281: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13350;

    // 0x18103e285: or rcx, rbx
    rcx = v15077;

    // 0x18103e28c: or r10, r14
    r10 = v15315;

    // 0x18103e28f: or r10, r11
    r10 = v15197;

    // 0x18103e292: or r10, r13
    r10 = v14851;

    // 0x18103e295: or r10, rcx
    r10 = v15638;

    // 0x18103e298: or r10, r15
    r10 = v15384;

    // 0x18103e29f: mov r11, rdx
    r11 = v15626;

    // 0x18103e2a2: add r10, rdx
    r10 = v15626;

    // 0x18103e2a5: mov r13, qword ptr [rbp - 0x190]
    r13 = v14072;

    // 0x18103e2af: mov r15, qword ptr [rbp - 0x198]
    r15 = v14059;

    // 0x18103e2d1: mov rdi, r9
    rdi = v15736;

    // 0x18103e2dc: add r11, r9
    r11 = v15695;

    // 0x18103e2df: mov rdx, rdi
    rdx = v15756;

    // 0x18103e2e5: mov rax, qword ptr [rbp - 0x90]
    rax = v11728;

    // 0x18103e2ef: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10220;

    // 0x18103e2fb: mov r8, r9
    r8 = v15760;

    // 0x18103e306: sbb rsi, rdi
    rsi = v15812;

    // 0x18103e309: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v12310;

    // 0x18103e310: sub rbx, r9
    rbx = v15822;

    // 0x18103e313: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v12331;

    // 0x18103e31a: sbb r9, rdi
    r9 = v15832;

    // 0x18103e325: add r11, rbx
    r11 = v15764;

    // 0x18103e33c: mov r14, qword ptr [rbp - 0x40]
    r14 = v13391;

    // 0x18103e343: sub r8, rbx
    r8 = v15804;

    // 0x18103e346: sbb rsi, r9
    rsi = v15814;

    // 0x18103e349: add r13, r8
    r13 = v15707;

    // 0x18103e34c: adc r15, rsi
    r15 = v15717;

    // 0x18103e35b: add r11, r13
    r11 = v15850;

    // 0x18103e361: mov rbx, r15
    rbx = v15936;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t110;

    // 0x18103e36b: and r9b, byte ptr [rbp - 2]
    r9 = t111;

    // 0x18103e36f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10190;

    // 0x18103e378: and r9b, dil
    r9 = t112;

    // 0x18103e37f: mov r9, qword ptr [rbp - 0x70]
    r9 = v13958;

    // 0x18103e389: mov r15, r9
    r15 = v15999;

    // 0x18103e38c: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v12539;

    // 0x18103e393: add r14, r8
    r14 = v16008;

    // 0x18103e396: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v12560;

    // 0x18103e39d: adc r12, rsi
    r12 = t113;

    // 0x18103e3a0: mov rax, qword ptr [rbp - 0x220]
    rax = v11708;

    // 0x18103e3a7: mov rdi, qword ptr [rbp - 0x218]
    rdi = v11753;

    // 0x18103e3b5: sub r14, r13
    r14 = v16010;

    // 0x18103e3b8: sbb r12, rbx
    r12 = t114;

    // 0x18103e3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v11670;

    // 0x18103e3c2: mov r9, qword ptr [rbp - 0x228]
    r9 = v11691;

    // 0x18103e3d9: add r11, r14
    r11 = v15944;

    // 0x18103e3df: mov rax, qword ptr [rbp - 0x30]
    rax = v10333;

    // 0x18103e407: add r8, qword ptr [rbp - 0x18]
    r8 = v12621;

    // 0x18103e412: mov rax, qword ptr [rbp - 0x210]
    rax = v11918;

    // 0x18103e419: mov rdi, qword ptr [rbp - 0x208]
    rdi = v12106;

    // 0x18103e420: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v12254;

    // 0x18103e42b: sub r8, r13
    r8 = v16153;

    // 0x18103e42e: sbb rsi, rbx
    rsi = v16161;

    // 0x18103e439: sub r8, r14
    r8 = v16186;

    // 0x18103e43c: sbb rsi, r12
    rsi = v16194;

    // 0x18103e453: add r8, r11
    r8 = v16094;

    // 0x18103e466: mov rdx, qword ptr [rbp - 0x200]
    rdx = v12220;

    // 0x18103e471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15502;

    // 0x18103e475: or rdi, qword ptr [rbp - 0x68]
    rdi = v16282;

    // 0x18103e479: or rdi, qword ptr [rbp - 0x128]
    rdi = v16284;

    // 0x18103e480: mov r9, qword ptr [rbp - 0xb0]
    r9 = v13248;

    // 0x18103e487: mov rax, r9
    rax = v16298;

    // 0x18103e48a: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v11887;

    // 0x18103e494: or rdi, qword ptr [rbp - 0x60]
    rdi = v16291;

    // 0x18103e498: imul rdi, rax
    rdi = v16304;

    // 0x18103e49f: mov rax, qword ptr [rbp - 0x50]
    rax = v11992;

    // 0x18103e4ae: add rax, rdx
    rax = v16323;

    // 0x18103e4b5: mov rax, qword ptr [rbp - 0x48]
    rax = v12241;

    // 0x18103e4b9: mov rdx, rax
    rdx = v16364;

    // 0x18103e4c5: sbb r11, r11
    r11 = v16376;

    // 0x18103e4c8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8771;

    // 0x18103e4cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15000;

    // 0x18103e4d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14100;

    // 0x18103e4db: sub rdi, rax
    rdi = v16401;

    // 0x18103e4e2: mov rax, qword ptr [rbp - 0x88]
    rax = v14087;

    // 0x18103e4ef: sbb rax, r15
    rax = v16422;

    // 0x18103e4f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v15736;

    // 0x18103e4fd: mov rbx, r14
    rbx = v16445;

    // 0x18103e50c: mov r13, r14
    r13 = v16453;

    // 0x18103e517: sbb rax, rbx
    rax = v16478;

    // 0x18103e51a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v15143;

    // 0x18103e526: sub rdx, r14
    rdx = v16368;

    // 0x18103e529: sbb r11, rbx
    r11 = v16378;

    // 0x18103e52c: mov rdi, r9
    rdi = v16298;

    // 0x18103e52f: add rdi, rdx
    rdi = v16501;

    // 0x18103e539: mov r9, r11
    r9 = v16509;

    // 0x18103e540: mov r14, qword ptr [rbp - 0xf8]
    r14 = v15472;

    // 0x18103e54f: mov r14, rcx
    r14 = v15795;

    // 0x18103e55a: mov rdi, rcx
    rdi = v16567;

    // 0x18103e560: sbb r15, r14
    r15 = v16424;

    // 0x18103e567: mov r15, qword ptr [rbp - 0x108]
    r15 = v15603;

    // 0x18103e576: sub r13, rcx
    r13 = v16470;

    // 0x18103e579: sbb rax, r14
    rax = v16480;

    // 0x18103e57c: add r13, qword ptr [rbp - 0x80]
    r13 = v16403;

    // 0x18103e587: mov r15, qword ptr [rbp - 0x40]
    r15 = v15886;

    // 0x18103e593: add rdx, qword ptr [rbp - 0x78]
    rdx = v12380;

    // 0x18103e597: adc r11, 0
    r11 = t115;

    // 0x18103e5a3: sub rdx, rcx
    rdx = v16655;

    // 0x18103e5a6: sbb r11, r14
    r11 = t116;

    // 0x18103e5a9: sub rdx, r13
    rdx = v16682;

    // 0x18103e5ac: sbb r11, rax
    r11 = t117;

    // 0x18103e5af: mov r10, qword ptr [rbp - 0x70]
    r10 = v16006;

    // 0x18103e5bb: sub rdi, r13
    rdi = v16573;

    // 0x18103e5be: mov r10, qword ptr [rbp - 0x18]
    r10 = v16581;

    // 0x18103e5c2: sbb r10, rax
    r10 = v16732;

    // 0x18103e5cd: add rdi, qword ptr [rbp - 0xb0]
    rdi = v16519;

    // 0x18103e5d7: sub rdi, rdx
    rdi = v16753;

    // 0x18103e5da: sbb r10, r11
    r10 = v16761;

    // 0x18103e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16146;

    // 0x18103e5e9: add rcx, qword ptr [rbp - 0x48]
    rcx = v12241;

    // 0x18103e5f9: add rcx, qword ptr [rbp - 0x10]
    rcx = v16453;

    // 0x18103e600: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16345;

    // 0x18103e60c: add rcx, r13
    rcx = v16651;

    // 0x18103e612: add rcx, rdx
    rcx = v16720;

    // 0x18103e618: add rcx, rdi
    rcx = v16791;

    // 0x18103e62e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v12925;

    // 0x18103e635: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14371;

    // 0x18103e63c: sub rcx, rdx
    rcx = t118;

    // 0x18103e649: add rax, rcx
    rax = t119;

    // 0x18103e64c: mov r8, qword ptr [rbp - 0x60]
    r8 = v14550;

    // 0x18103e654: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14908;

    // 0x18103e65e: sub rcx, rax
    rcx = v16951;

    // 0x18103e661: mov rsi, rcx
    rsi = v16959;

    // 0x18103e678: add rdx, rax
    rdx = v16979;

    // 0x18103e688: mov r10, qword ptr [rbp - 0x170]
    r10 = v14851;

    // 0x18103e693: add rax, rcx
    rax = v16997;

    // 0x18103e6a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13307;

    // 0x18103e6cb: add rcx, rdx
    rcx = v17044;

    // 0x18103e6d3: sub rdx, rcx
    rdx = v17040;

    // 0x18103e6e0: add rsi, rdx
    rsi = v17066;

    // 0x18103e6e8: sub rdx, rsi
    rdx = v17058;

    // 0x18103e6f5: add rdi, rdx
    rdi = v17088;

    // 0x18103e6fc: sub rdx, rdi
    rdx = v17080;

    // 0x18103e709: add r8, rdx
    r8 = v17110;

    // 0x18103e714: sub rdx, r8
    rdx = v17102;

    // 0x18103e721: add r9, rdx
    r9 = v17132;

    // 0x18103e728: add rax, qword ptr [rbp - 0x138]
    rax = v11021;

    // 0x18103e72f: add rax, rcx
    rax = v17146;

    // 0x18103e732: add rax, rsi
    rax = v17154;

    // 0x18103e735: add rax, rdi
    rax = v17162;

    // 0x18103e738: add rax, r8
    rax = v17170;

    // 0x18103e73b: add rax, r9
    rax = v17178;

    // 0x18103e756: pop rbp
    rbp = v9615;

    // 0x1803aa309: mov rsp, r12
    rsp = v16386;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16488;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16548;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16600;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15697;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8814;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16838;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v17254;

    // 0x180185aa0: mov rbx, rcx
    rbx = v17252;

    // 0x180185aad: mov rdx, rcx
    rdx = v17252;

    // 0x180185ab0: imul rdx, rax
    rdx = t120;

    // 0x180185ab4: mov r15, rdx
    r15 = v17404;

    // 0x180185ab7: shr r15, 0x20
    r15 = t121;

    // 0x180185abb: mov rcx, rdx
    rcx = v17404;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t122;

    // 0x180185ac2: shr r15, cl
    r15 = t123;

    // 0x180185ac5: xor r15, rdx
    r15 = t124;

    // 0x180185ac8: imul r15, rax
    r15 = t125;

    // 0x180185acc: xor r15, rbx
    r15 = t126;

    // 0x180185ad9: imul rax, r15
    rax = t127;

    // 0x180185ae4: neg rax
    rax = t128;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t129;

    // 0x180185b00: neg rax
    rax = t130;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t131;

    // 0x180185b1c: neg rax
    rax = t132;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t133;

    // 0x180185b38: neg rax
    rax = t134;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t135;

    // 0x180185b57: xor r8, rbx
    r8 = t136;

    // 0x180185b5a: xor r8, rax
    r8 = t137;

    // 0x180185b67: imul rax, r15
    rax = t138;

    // 0x180185b72: sub r9, rax
    r9 = t139;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee7f = t147;
    *(uint8_t*)0x7fff001fee7e = t148;
    *(uint8_t*)0x7fff001fee7d = t149;
    *(uint8_t*)0x7fff001fee7c = t150;
    *(uint8_t*)0x7fff001fee7b = t151;
    *(uint8_t*)0x7fff001fee7a = t152;
    *(uint8_t*)0x7fff001fee79 = t153;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t154;
    *(uint8_t*)0x7fff001fee26 = t155;
    *(uint8_t*)0x7fff001fee25 = t156;
    *(uint8_t*)0x7fff001fee24 = t157;
    *(uint8_t*)0x7fff001fee23 = t158;
    *(uint8_t*)0x7fff001fee22 = t159;
    *(uint8_t*)0x7fff001fee21 = t160;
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
    *(uint8_t*)0x7fff001feebf = t161;
    *(uint8_t*)0x7fff001feebe = t162;
    *(uint8_t*)0x7fff001feebd = t163;
    *(uint8_t*)0x7fff001feebc = t164;
    *(uint8_t*)0x7fff001feebb = t165;
    *(uint8_t*)0x7fff001feeba = t166;
    *(uint8_t*)0x7fff001feeb9 = t167;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t168;
    *(uint8_t*)0x7fff001feec6 = t169;
    *(uint8_t*)0x7fff001feec5 = t170;
    *(uint8_t*)0x7fff001feec4 = t171;
    *(uint8_t*)0x7fff001feec3 = t172;
    *(uint8_t*)0x7fff001feec2 = t173;
    *(uint8_t*)0x7fff001feec1 = t174;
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
    *(uint8_t*)0x7fff001feee7 = t175;
    *(uint8_t*)0x7fff001feee6 = t176;
    *(uint8_t*)0x7fff001feee5 = t177;
    *(uint8_t*)0x7fff001feee4 = t178;
    *(uint8_t*)0x7fff001feee3 = t179;
    *(uint8_t*)0x7fff001feee2 = t180;
    *(uint8_t*)0x7fff001feee1 = t181;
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
    *(uint8_t*)0x7fff001feeff = t182;
    *(uint8_t*)0x7fff001feefe = t183;
    *(uint8_t*)0x7fff001feefd = t184;
    *(uint8_t*)0x7fff001feefc = t185;
    *(uint8_t*)0x7fff001feefb = t186;
    *(uint8_t*)0x7fff001feefa = t187;
    *(uint8_t*)0x7fff001feef9 = t188;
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
    *(uint8_t*)0x7fff001fef0f = t189;
    *(uint8_t*)0x7fff001fef0e = t190;
    *(uint8_t*)0x7fff001fef0d = t191;
    *(uint8_t*)0x7fff001fef0c = t192;
    *(uint8_t*)0x7fff001fef0b = t193;
    *(uint8_t*)0x7fff001fef0a = t194;
    *(uint8_t*)0x7fff001fef09 = t195;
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
    *(uint8_t*)0x7fff001fef37 = t196;
    *(uint8_t*)0x7fff001fef36 = t197;
    *(uint8_t*)0x7fff001fef35 = t198;
    *(uint8_t*)0x7fff001fef34 = t199;
    *(uint8_t*)0x7fff001fef33 = t200;
    *(uint8_t*)0x7fff001fef32 = t201;
    *(uint8_t*)0x7fff001fef31 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef7f = t210;
    *(uint8_t*)0x7fff001fef7e = t211;
    *(uint8_t*)0x7fff001fef7d = t212;
    *(uint8_t*)0x7fff001fef7c = t213;
    *(uint8_t*)0x7fff001fef7b = t214;
    *(uint8_t*)0x7fff001fef7a = t215;
    *(uint8_t*)0x7fff001fef79 = t216;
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
    *(uint8_t*)0x7fff001fefbf = t217;
    *(uint8_t*)0x7fff001fefbe = t218;
    *(uint8_t*)0x7fff001fefbd = t219;
    *(uint8_t*)0x7fff001fefbc = t220;
    *(uint8_t*)0x7fff001fefbb = t221;
    *(uint8_t*)0x7fff001fefba = t222;
    *(uint8_t*)0x7fff001fefb9 = t223;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f2a3e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f4b2c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f4b2d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180f4b2e8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1804ee5af: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804ee5c2: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = t224;
    *(uint8_t*)0x7fff001fec66 = t225;
    *(uint8_t*)0x7fff001fec65 = t226;
    *(uint8_t*)0x7fff001fec64 = t227;
    *(uint8_t*)0x7fff001fec63 = t228;
    *(uint8_t*)0x7fff001fec62 = t229;
    *(uint8_t*)0x7fff001fec61 = t230;
    *(uint64_t*)0x7fff001fec60 = v2805;

    // 0x1804ee5db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xefd6f0d20b846aaf;

    // 0x1804ee5ec: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2f1562c23b1ee71b;

    // 0x1804ee5ff: cmp r9, rax
    *(bytes<0>*)<sym> = 0xefd6f0d20b846ab0;

    // 0x1804ee605: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1804ee615: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2f1562c23b1ee71c;

    // 0x1804ee61b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2895;

    // 0x1804ee62d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2917;

    // 0x1804ee656: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t231;
    *(uint8_t*)0x7fff001fee06 = t232;
    *(uint8_t*)0x7fff001fee05 = t233;
    *(uint8_t*)0x7fff001fee04 = t234;
    *(uint8_t*)0x7fff001fee03 = t235;
    *(uint8_t*)0x7fff001fee02 = t236;
    *(uint8_t*)0x7fff001fee01 = t237;
    *(uint64_t*)0x7fff001fee00 = v2975;

    // 0x1804ee667: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2992;

    // 0x1804ee67b: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v3012;

    // 0x1804ee68d: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t238;
    *(uint8_t*)0x7fff001fec5e = t239;
    *(uint8_t*)0x7fff001fec5d = t240;
    *(uint8_t*)0x7fff001fec5c = t241;
    *(uint8_t*)0x7fff001fec5b = t242;
    *(uint8_t*)0x7fff001fec5a = t243;
    *(uint8_t*)0x7fff001fec59 = t244;
    *(uint64_t*)0x7fff001fec58 = v3033;

    // 0x1804ee6a6: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1804ee6bb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3083;

    // 0x1804ee6c1: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1804ee6c6: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee6e0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3156;

    // 0x1804ee6e7: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee726: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1804ee742: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1804ee7be: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v3434;

    // 0x1804ee7cf: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3362;

    // 0x1804ee7e0: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v3485;

    // 0x1804ee83b: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v3595;

    // 0x1804ee84c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3617;

    // 0x1804ee879: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3667;

    // 0x1804ee884: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3687;

    // 0x1804ee88f: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee929: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeaffa060e6891ff1;

    // 0x1804ee932: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1804ee945: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3820;

    // 0x1804ee978: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3869;

    // 0x1804ee98b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe19001b428a796b;

    // 0x1804ee991: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v4033;

    // 0x1804ee9d9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x61ab1657d68f3693;

    // 0x1804ee9e6: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4129;

    // 0x1804ee9f1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4142;

    // 0x1804ee9fc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t245;
    *(uint8_t*)0x7fff001fecb6 = t246;
    *(uint8_t*)0x7fff001fecb5 = t247;
    *(uint8_t*)0x7fff001fecb4 = t248;
    *(uint8_t*)0x7fff001fecb3 = t249;
    *(uint8_t*)0x7fff001fecb2 = t250;
    *(uint8_t*)0x7fff001fecb1 = t251;
    *(uint64_t*)0x7fff001fecb0 = v4155;

    // 0x1804eea0a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t252;
    *(uint8_t*)0x7fff001fecae = t253;
    *(uint8_t*)0x7fff001fecad = t254;
    *(uint8_t*)0x7fff001fecac = t255;
    *(uint8_t*)0x7fff001fecab = t256;
    *(uint8_t*)0x7fff001fecaa = t257;
    *(uint8_t*)0x7fff001feca9 = t258;
    *(uint64_t*)0x7fff001feca8 = v4168;

    // 0x1804eea18: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v4181;

    // 0x1804eea26: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t259;
    *(uint8_t*)0x7fff001fecbe = t260;
    *(uint8_t*)0x7fff001fecbd = t261;
    *(uint8_t*)0x7fff001fecbc = t262;
    *(uint8_t*)0x7fff001fecbb = t263;
    *(uint8_t*)0x7fff001fecba = t264;
    *(uint8_t*)0x7fff001fecb9 = t265;
    *(uint64_t*)0x7fff001fecb8 = v4194;

    // 0x1804eea3b: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v4209;

    // 0x1804eea49: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v4222;

    // 0x1804eea58: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v4237;

    // 0x1804eea67: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1804eea79: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4263;

    // 0x1804eea96: mov qword ptr [r15 + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t266;
    *(uint8_t*)0x7fff001fed66 = t267;
    *(uint8_t*)0x7fff001fed65 = t268;
    *(uint8_t*)0x7fff001fed64 = t269;
    *(uint8_t*)0x7fff001fed63 = t270;
    *(uint8_t*)0x7fff001fed62 = t271;
    *(uint8_t*)0x7fff001fed61 = t272;
    *(uint64_t*)0x7fff001fed60 = v4207;

    // 0x1804eeb26: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed60 = v4438;

    // 0x1804eeb36: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeb50: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeba9: cmp rax, rdi
    *(bytes<0>*)<sym> = v4633;

    // 0x1804eec03: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1804eec1b: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eec73: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4929;

    // 0x1804eecda: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1804eecf5: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eed4d: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eedb1: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v5347;

    // 0x1804eedcd: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fed60 = v5392;

    // 0x1804eeddb: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x20;

    // 0x1804eedf1: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eee4b: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v5561;

    // 0x1804eee61: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v5588;

    // 0x1804eee6c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v5607;

    // 0x1804eee97: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeeb0: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef02: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef19: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef5e: cmp ecx, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef75: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eefb9: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x60;

    // 0x1804eefd3: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeffd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6261;

    // 0x1804ef008: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6288;

    // 0x1804ef015: cmp eax, 0x70
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ef02a: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ef069: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6446;

    // 0x1804ef06d: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v6439;

    // 0x1804ef0a8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xae;
    *(uint8_t*)0x7fff001fece6 = 0x39;
    *(uint8_t*)0x7fff001fece5 = 0x19;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0x71;
    *(uint8_t*)0x7fff001fece2 = 0x1d;
    *(uint8_t*)0x7fff001fece1 = 0x23;
    *(uint64_t*)0x7fff001fece0 = v6534;

    // 0x1804ef0d3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6575;

    // 0x1804ef135: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6695;

    // 0x1804ef17e: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v6789;

    // 0x1804ef18a: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v6808;

    // 0x1804ef1d9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6868;

    // 0x1804ef1e1: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v6881;

    // 0x1804ef201: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6924;

    // 0x1804ef20c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6944;

    // 0x1804ef222: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x16;
    *(uint8_t*)0x7fff001fecf6 = 0xa9;
    *(uint8_t*)0x7fff001fecf5 = 0xc4;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0x26;
    *(uint8_t*)0x7fff001fecf2 = 0xa1;
    *(uint8_t*)0x7fff001fecf1 = 0x46;
    *(uint64_t*)0x7fff001fecf0 = v6975;

    // 0x1804ef22f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6993;

    // 0x1804ef26b: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1804ef289: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v7106;

    // 0x1804ef295: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1804ef2e5: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7224;

    // 0x1804ef2f1: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1804ef329: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7308;

    // 0x1804ef333: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7328;

    // 0x1804ef3d3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7519;

    // 0x1804ef3db: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v7532;

    // 0x1804ef3f4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0x1;
    *(uint8_t*)0x7fff001fed11 = 0xf2;
    *(uint64_t*)0x7fff001fed10 = v7563;

    // 0x1804ef401: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7581;

    // 0x1804ef43e: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7646;

    // 0x1804ef45e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7692;

    // 0x1804ef468: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1804ef4b9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v7808;

    // 0x1804ef4c3: mov dword ptr [rbp - 0xb4], ebx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1804ef50d: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed60 = v7885;

    // 0x1804ef51b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7911;

    // 0x1804ef571: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8012;

    // 0x1804ef585: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8032;

    // 0x1804ef5dc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8169;

    // 0x1804ef6a4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8158;

    // 0x1804ef793: mov qword ptr [rbx], r11
    *(uint64_t*)0x7fff001fee40 = v8714;

    // 0x1804ef796: mov qword ptr [rbx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v8340;

    // 0x1804ef79a: mov qword ptr [rbx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
    *(uint64_t*)0x7fff001feec0 = v8462;

    // 0x1804ef7a1: mov qword ptr [rbx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
    *(uint64_t*)0x7fff001feef8 = v8553;

    // 0x1804ef7a8: mov qword ptr [rbx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8688;

    // 0x1804ef7d8: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8814;

    // 0x1804ef85a: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8983;

    // 0x1804ef913: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9196;

    // 0x1804ef91b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9188;

    // 0x1804ef9b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9362;

    // 0x18103cf73: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v9615;

    // 0x18103cf8f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18103cfa2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9673;

    // 0x18103cfa8: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18103cfad: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103cfc8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9744;

    // 0x18103cfcc: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d0fa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbf2daee9cb623a0a;

    // 0x18103d108: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10123;

    // 0x18103d12d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e4b7ef0109e4b5;

    // 0x18103d143: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb5e4b7ef0109e4b6;

    // 0x18103d149: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10190;

    // 0x18103d15c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc329e84ef7094c16;

    // 0x18103d162: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10220;

    // 0x18103d173: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc329e84ef7094c15;

    // 0x18103d191: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10274;

    // 0x18103d199: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10287;

    // 0x18103d1a7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x56994dc052f6869d;

    // 0x18103d1bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x56994dc052f6869e;

    // 0x18103d1c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10333;

    // 0x18103d1da: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10352;

    // 0x18103d1e5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10372;

    // 0x18103d1f0: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d21d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8771;

    // 0x18103d315: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc5d6011bb8742e55;

    // 0x18103d32a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10760;

    // 0x18103d341: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10812;

    // 0x18103d37d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10871;

    // 0x18103d3bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10954;

    // 0x18103d3fa: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v11021;

    // 0x18103d41c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v11058;

    // 0x18103d427: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11077;

    // 0x18103d438: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11094;

    // 0x18103d440: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v11113;

    // 0x18103d454: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d46d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d4cf: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v11271;

    // 0x18103d4fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v11350;

    // 0x18103d520: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11417;

    // 0x18103d53d: cmp r12d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d553: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d5ae: cmp rsi, rax
    *(bytes<0>*)<sym> = v11587;

    // 0x18103d5dd: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xed;
    *(uint64_t*)0x7fff001fec00 = v11670;

    // 0x18103d5ec: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11691;

    // 0x18103d5fc: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xc0;
    *(uint8_t*)0x7fff001fec12 = 0x78;
    *(uint8_t*)0x7fff001fec11 = 0x92;
    *(uint64_t*)0x7fff001fec10 = v11708;

    // 0x18103d61b: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11753;

    // 0x18103d630: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18103d644: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d6ab: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xed;
    *(uint64_t*)0x7fff001fec20 = v11918;

    // 0x18103d6b2: cmp rdi, rax
    *(bytes<0>*)<sym> = v11907;

    // 0x18103d6c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11960;

    // 0x18103d6d1: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v11992;

    // 0x18103d6d5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v11887;

    // 0x18103d72d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0xa8;
    *(uint8_t*)0x7fff001fec2e = 0xac;
    *(uint8_t*)0x7fff001fec2d = 0x5d;
    *(uint8_t*)0x7fff001fec2c = 0x8;
    *(uint8_t*)0x7fff001fec2b = 0x7f;
    *(uint8_t*)0x7fff001fec2a = 0x2e;
    *(uint8_t*)0x7fff001fec29 = 0x48;
    *(uint64_t*)0x7fff001fec28 = v12106;

    // 0x18103d741: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x19;
    *(uint8_t*)0x7fff001feda6 = 0x26;
    *(uint8_t*)0x7fff001feda5 = 0x19;
    *(uint8_t*)0x7fff001feda4 = 0xde;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x52;
    *(uint8_t*)0x7fff001feda1 = 0x65;
    *(uint64_t*)0x7fff001feda0 = v11728;

    // 0x18103d795: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xa3;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0xbf;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xa7;
    *(uint8_t*)0x7fff001fec32 = 0xeb;
    *(uint8_t*)0x7fff001fec31 = 0x6e;
    *(uint64_t*)0x7fff001fec30 = v12220;

    // 0x18103d7bf: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v12254;

    // 0x18103d7cd: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d7e2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v12310;

    // 0x18103d7ef: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v12331;

    // 0x18103d818: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t301;

    // 0x18103d81c: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t302;

    // 0x18103d82c: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t303;

    // 0x18103d833: add r9d, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x18103d843: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t305;
    *(uint8_t*)0x7fff001fedbe = t306;
    *(uint8_t*)0x7fff001fedbd = t307;
    *(uint8_t*)0x7fff001fedbc = t308;
    *(uint8_t*)0x7fff001fedbb = t309;
    *(uint8_t*)0x7fff001fedba = t310;
    *(uint8_t*)0x7fff001fedb9 = t311;
    *(uint64_t*)0x7fff001fedb8 = v12380;

    // 0x18103d84b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t312;

    // 0x18103d869: movzx r8d, bl
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x18103d874: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t315;
    *(uint8_t*)0x7fff001fec96 = t316;
    *(uint8_t*)0x7fff001fec95 = t317;
    *(uint8_t*)0x7fff001fec94 = t318;
    *(uint8_t*)0x7fff001fec93 = t319;
    *(uint8_t*)0x7fff001fec92 = t320;
    *(uint8_t*)0x7fff001fec91 = t321;
    *(uint64_t*)0x7fff001fec90 = v12508;

    // 0x18103d87e: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12301;

    // 0x18103d888: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t322;
    *(uint8_t*)0x7fff001fec76 = t323;
    *(uint8_t*)0x7fff001fec75 = t324;
    *(uint8_t*)0x7fff001fec74 = t325;
    *(uint8_t*)0x7fff001fec73 = t326;
    *(uint8_t*)0x7fff001fec72 = t327;
    *(uint8_t*)0x7fff001fec71 = t328;
    *(uint64_t*)0x7fff001fec70 = v12539;

    // 0x18103d895: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t329;
    *(uint8_t*)0x7fff001fec7e = t330;
    *(uint8_t*)0x7fff001fec7d = t331;
    *(uint8_t*)0x7fff001fec7c = t332;
    *(uint8_t*)0x7fff001fec7b = t333;
    *(uint8_t*)0x7fff001fec7a = t334;
    *(uint8_t*)0x7fff001fec79 = t335;
    *(uint64_t*)0x7fff001fec78 = v12560;

    // 0x18103d8b7: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v12621;

    // 0x18103d8c1: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v12642;

    // 0x18103d8e2: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12703;

    // 0x18103d8ec: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12722;

    // 0x18103d995: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0xed;
    *(uint8_t*)0x7fff001fec4e = 0x60;
    *(uint8_t*)0x7fff001fec4d = 0x99;
    *(uint8_t*)0x7fff001fec4c = 0xfe;
    *(uint8_t*)0x7fff001fec4b = 0x1a;
    *(uint8_t*)0x7fff001fec4a = 0x79;
    *(uint8_t*)0x7fff001fec49 = 0xaf;
    *(uint64_t*)0x7fff001fec48 = v12925;

    // 0x18103d9b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x899c516e0cb69f4f;

    // 0x18103d9c2: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x18103d9d5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12241;

    // 0x18103da0a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9f6f26c9b228e724;

    // 0x18103da10: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18103da4e: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18103da60: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9e801f957036d8f8;

    // 0x18103da66: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18103dad8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13307;

    // 0x18103db00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13350;

    // 0x18103db17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x302d75e57c1b5796;

    // 0x18103db1d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13391;

    // 0x18103db5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5aab49880233c06e;

    // 0x18103db65: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18103db76: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v13248;

    // 0x18103dbb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x365a687a0f388999;

    // 0x18103dbc1: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18103dc14: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13689;

    // 0x18103dc55: mov ecx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x18103dc60: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13779;

    // 0x18103dc8a: mov ecx, esi
    *(bytes<0>*)<sym> = t337;

    // 0x18103dca5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc;

    // 0x18103dcc3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13905;

    // 0x18103dce1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t338;
    *(uint8_t*)0x7fff001fecae = t339;
    *(uint8_t*)0x7fff001fecad = t340;
    *(uint8_t*)0x7fff001fecac = t341;
    *(uint8_t*)0x7fff001fecab = t342;
    *(uint8_t*)0x7fff001fecaa = t343;
    *(uint8_t*)0x7fff001feca9 = t344;
    *(uint64_t*)0x7fff001feca8 = v13940;

    // 0x18103dcec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v13958;

    // 0x18103dd13: mov ecx, edi
    *(bytes<0>*)<sym> = t345;

    // 0x18103dd22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x12;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v14018;

    // 0x18103dd2d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t346;
    *(uint8_t*)0x7fff001fecce = t347;
    *(uint8_t*)0x7fff001feccd = t348;
    *(uint8_t*)0x7fff001feccc = t349;
    *(uint8_t*)0x7fff001feccb = t350;
    *(uint8_t*)0x7fff001fecca = t351;
    *(uint8_t*)0x7fff001fecc9 = t352;
    *(uint64_t*)0x7fff001fecc8 = v14031;

    // 0x18103dd42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t353;
    *(uint8_t*)0x7fff001fecd6 = t354;
    *(uint8_t*)0x7fff001fecd5 = t355;
    *(uint8_t*)0x7fff001fecd4 = t356;
    *(uint8_t*)0x7fff001fecd3 = t357;
    *(uint8_t*)0x7fff001fecd2 = t358;
    *(uint8_t*)0x7fff001fecd1 = t359;
    *(uint64_t*)0x7fff001fecd0 = v14046;

    // 0x18103dd50: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14059;

    // 0x18103dd5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14072;

    // 0x18103dd73: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v14087;

    // 0x18103dd81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v14100;

    // 0x18103dd90: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v14085;

    // 0x18103ddab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t367;
    *(uint8_t*)0x7fff001fecb6 = t368;
    *(uint8_t*)0x7fff001fecb5 = t369;
    *(uint8_t*)0x7fff001fecb4 = t370;
    *(uint8_t*)0x7fff001fecb3 = t371;
    *(uint8_t*)0x7fff001fecb2 = t372;
    *(uint8_t*)0x7fff001fecb1 = t373;
    *(uint64_t*)0x7fff001fecb0 = v14148;

    // 0x18103ddb5: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t374;
    *(uint8_t*)0x7fff001fee2e = t374;

    // 0x18103dddb: mov ecx, esi
    *(bytes<0>*)<sym> = t375;

    // 0x18103dde7: mov r10d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x18103de02: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t377;
    *(uint8_t*)0x7fff001fecbe = t378;
    *(uint8_t*)0x7fff001fecbd = t379;
    *(uint8_t*)0x7fff001fecbc = t380;
    *(uint8_t*)0x7fff001fecbb = t381;
    *(uint8_t*)0x7fff001fecba = t382;
    *(uint8_t*)0x7fff001fecb9 = t383;
    *(uint64_t*)0x7fff001fecb8 = v14261;

    // 0x18103de0c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t384;

    // 0x18103de35: mov ecx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x18103de4c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v14335;

    // 0x18103de6e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v14371;

    // 0x18103de7f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13922;

    // 0x18103df1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14550;

    // 0x18103df48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14603;

    // 0x18103df62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xea6d2f749b4dc8d5;

    // 0x18103df68: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18103dfb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdf1ff2c32c15b957;

    // 0x18103dfbb: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18103dffb: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd3921fafa14f9f4;

    // 0x18103e006: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18103e049: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x48;
    *(uint8_t*)0x7fff001fed46 = 0xe6;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0xd3;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0x83;
    *(uint8_t*)0x7fff001fed41 = 0xfe;
    *(uint64_t*)0x7fff001fed40 = v14908;

    // 0x18103e08f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x3a;
    *(uint8_t*)0x7fff001fedde = 0x67;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0x77;
    *(uint8_t*)0x7fff001fedda = 0xe6;
    *(uint8_t*)0x7fff001fedd9 = 0xd7;
    *(uint64_t*)0x7fff001fedd8 = v15000;

    // 0x18103e0ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15041;

    // 0x18103e0fa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t393;
    *(uint8_t*)0x7fff001fed36 = t394;
    *(uint8_t*)0x7fff001fed35 = t395;
    *(uint8_t*)0x7fff001fed34 = t396;
    *(uint8_t*)0x7fff001fed33 = t397;
    *(uint8_t*)0x7fff001fed32 = t398;
    *(uint8_t*)0x7fff001fed31 = t399;
    *(uint64_t*)0x7fff001fed30 = v15143;

    // 0x18103e208: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15472;

    // 0x18103e224: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15502;

    // 0x18103e239: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14851;

    // 0x18103e243: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15545;

    // 0x18103e25c: movzx eax, al
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x18103e269: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t402;
    *(uint8_t*)0x7fff001fed2e = t403;
    *(uint8_t*)0x7fff001fed2d = t404;
    *(uint8_t*)0x7fff001fed2c = t405;
    *(uint8_t*)0x7fff001fed2b = t406;
    *(uint8_t*)0x7fff001fed2a = t407;
    *(uint8_t*)0x7fff001fed29 = t408;
    *(uint64_t*)0x7fff001fed28 = v15603;

    // 0x18103e288: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15638;

    // 0x18103e2cd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v15736;

    // 0x18103e34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15886;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t384;

    // 0x18103e3c9: mov dword ptr [r9 + rdi], eax
    *(uint32_t*)0x7fff001fed68 = 0xfcfeeb7a;

    // 0x18103e3cd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16006;

    // 0x18103e427: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fed6f = 0xa8;
    *(uint8_t*)0x7fff001fed6e = 0xac;
    *(uint8_t*)0x7fff001fed6d = 0x5d;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0x2e;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v16171;

    // 0x18103e447: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16146;

    // 0x18103e46d: movups xmmword ptr [rax + rdx], xmm1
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
    *(uint128_t*)0x7fff001ff2f0 = 0x10;

    // 0x18103e4b1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16345;

    // 0x18103e4d3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0x11;
    *(uint8_t*)0x7fff001fee44 = 0x3f;
    *(uint8_t*)0x7fff001fee43 = 0x77;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0xd7;
    *(uint64_t*)0x7fff001fee40 = v16388;

    // 0x18103e4de: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16403;

    // 0x18103e4f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16426;

    // 0x18103e508: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16453;

    // 0x18103e521: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t409;
    *(uint8_t*)0x7fff001feebe = t410;
    *(uint8_t*)0x7fff001feebd = t411;
    *(uint8_t*)0x7fff001feebc = t412;
    *(uint8_t*)0x7fff001feebb = t413;
    *(uint8_t*)0x7fff001feeba = t414;
    *(uint8_t*)0x7fff001feeb9 = t415;
    *(uint64_t*)0x7fff001feeb8 = v16488;

    // 0x18103e532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16519;

    // 0x18103e547: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v16548;

    // 0x18103e563: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16581;

    // 0x18103e56e: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t416;
    *(uint8_t*)0x7fff001feefe = t417;
    *(uint8_t*)0x7fff001feefd = t418;
    *(uint8_t*)0x7fff001feefc = t419;
    *(uint8_t*)0x7fff001feefb = t420;
    *(uint8_t*)0x7fff001feefa = t421;
    *(uint8_t*)0x7fff001feef9 = t422;
    *(uint64_t*)0x7fff001feef8 = v16600;

    // 0x18103e59b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15697;

    // 0x18103e5c5: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16249;

    // 0x18103e5f1: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v16241;

    // 0x18103e604: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16838;

    // 0x18103e61e: mov qword ptr [r12 + 0x188], r14
    *(uint64_t*)0x7fff001fefc8 = v16891;

    // 0x18103e626: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16883;

    // 0x18103e696: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v17011;

    // 0x1803aa30c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa311;

    // 0x1803aa319: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa31e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t423;
    *(uint8_t*)0x7fff001feff6 = t424;
    *(uint8_t*)0x7fff001feff5 = t425;
    *(uint8_t*)0x7fff001feff4 = t426;
    *(uint8_t*)0x7fff001feff3 = t427;
    *(uint8_t*)0x7fff001feff2 = t428;
    *(uint8_t*)0x7fff001feff1 = t429;
    *(uint64_t*)0x7fff001feff0 = v17260;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t430;
    *(uint8_t*)0x7fff001fefee = t431;
    *(uint8_t*)0x7fff001fefed = t432;
    *(uint8_t*)0x7fff001fefec = t433;
    *(uint8_t*)0x7fff001fefeb = t434;
    *(uint8_t*)0x7fff001fefea = t435;
    *(uint8_t*)0x7fff001fefe9 = t436;
    *(uint64_t*)0x7fff001fefe8 = v17264;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v17274;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v17280;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t444;
    *(uint8_t*)0x7fff001fefd6 = t445;
    *(uint8_t*)0x7fff001fefd5 = t446;
    *(uint8_t*)0x7fff001fefd4 = t447;
    *(uint8_t*)0x7fff001fefd3 = t448;
    *(uint8_t*)0x7fff001fefd2 = t449;
    *(uint8_t*)0x7fff001fefd1 = t450;
    *(uint64_t*)0x7fff001fefd0 = v17238;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v17272;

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
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;
```
