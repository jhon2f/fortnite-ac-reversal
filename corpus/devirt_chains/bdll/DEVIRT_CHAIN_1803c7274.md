# Devirtualized pseudocode — chain bdll_1803c7274

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7274` |
| seed | `0xe876ecaf06eb0724` |
| insns_emulated | `4000` |
| expected_insns | `1810` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18054338e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3525 |
| raw mem_writes | 3176 |
| stmts after lifting | 6701 |
| constant-only writes before fold | 4786 |
| constant-only writes after fold  | 4786 |
| byte-stores coalesced | 334 |
| stmts killed by DCE | 3582 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xaf227a8
   rcx = 0x2
   rdx = 0x2a4755a5dcc94d77
   r12 = 0x7a8694c1a8b05aff
   r13 = 0x1
   rsp = 0x7fff001fece0
   rip = 0x180543391
```

## CSE common sub-expressions

```
    t1 = (v5618 - v5620)
    t2 = (v5804 - v5620)
    t3 = (v5819 - v5630)
    t4 = (v5837 + v5620)
    t5 = (v5845 + v5630)
    t6 = (v5867 - v5614)
    t7 = zext<?>(v5917)
    t8 = zext<?>(v5922)
    t9 = (v5930 >> 0x1f)
   t10 = concat(0x0, ((v5950 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5958)
   t12 = (v5967 << 0x1f)
   t13 = (v5923 | v5969)
   t14 = (v5932 >> 0x3e)
   t15 = concat(extract<63:8>(v5959), ((v5995 == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, (((v5950 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)))
   t17 = concat(0x0, ((((v5950 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983)))
   t18 = zext<?>(v6015)
   t19 = (v6016 << 0x3e)
   t20 = (v5976 & v5802)
   t21 = (v6025 | v6018)
   t22 = (v6041 - v6032)
   t23 = (v6032 - v6051)
   t24 = (v6061 + v6053)
   t25 = (v9303 * v3721)
   t26 = -(v9928)
   t27 = (v9916 - v9968)
   t28 = (v10018 - v9928)
   t29 = -(v10150)
   t30 = (v10166 * v10150)
   t31 = (v10168 - v10162)
   t32 = (v10180 + v10162)
   t33 = (v10152 - v10184)
   t34 = (v10184 + v10150)
   t35 = -(v10184)
   t36 = (v10202 - v10150)
   t37 = concat(extract<63:8>(v10127), 0x1)
   t38 = (v10480 - v10426)
   t39 = (v10482 - v10529)
   t40 = (v10671 - v10555)
   t41 = (v10545 + v10693)
   t42 = (v10537 - v10693)
   t43 = (v10719 - v10555)
   t44 = (v10792 - v10799)
   t45 = (v10809 + v10801)
   t46 = (v10941 - v10951)
   t47 = (v10969 + v10959)
   t48 = -(v10967)
   t49 = concat(extract<63:8>(v10799), 0x0)
   t50 = -(v11391)
   t51 = (v11361 - v11391)
   t52 = (v11550 * v3825)
   t53 = (v12400 + v12759)
   t54 = (v13295 - v12361)
   t55 = (v15182 + v13488)
   t56 = (v15204 & v15200)
   t57 = (0x8 + v15202)
   t58 = (v15213 & v15200)
   t59 = (v15222 >> 0x27)
   t60 = zext<?>(v15241)
   t61 = (v15242 << 0x27)
   t62 = (v15250 | v15215)
   t63 = (v15297 - v15257)
   t64 = (v15313 + v15305)
   t65 = (v15315 + v15323)
   t66 = (v19739 * v19741)
   t67 = (v19747 + v19741)
   t68 = (v20198 + v12165)
   t69 = (v20508 - v20222)
   t70 = (v20554 + v20536)
   t71 = (v20577 * v20579)
   t72 = (v20585 + v20579)
   t73 = (v20581 + v20585)
   t74 = (v20632 - v20618)
   t75 = (v20622 - v20618)
   t76 = (v20652 - v20648)
   t77 = (v20618 + v19907)
   t78 = (v20668 + v20648)
   t79 = (v20676 + v20684)
   t80 = (v21210 - v12281)
   t81 = (v21763 & v21765)
   t82 = (v21767 | v21620)
   t83 = (v21781 * v21774)
   t84 = (v21759 - v21803)
   t85 = (v21783 - v21817)
   t86 = (v21967 - v21817)
   t87 = (v22007 - v21817)
   t88 = (v22025 - v22049)
   t89 = (v22041 + v22049)
   t90 = (v22061 + v22079)
   t91 = (v22069 + v22079)
   t92 = -(v22083)
   t93 = (v22091 + v22107)
   t94 = (v22384 - v22360)
   t95 = (v22416 + v22398)
   t96 = (v22461 - v22443)
   t97 = (v22479 + v22477)
   t98 = (v22459 + v22443)
   t99 = (v22491 - v22495)
  t100 = (v22503 - v22511)
  t101 = (v22523 + v22515)
  t102 = -(v22511)
  t103 = (v22443 + v22551)
  t104 = (v22553 + v22511)
  t105 = (v22543 - v22569)
  t106 = (v22561 + v22569)
  t107 = (v22654 * v22656)
  t108 = (v22662 + v22656)
  t109 = (v23789 & v23787)
  t110 = (0x1c + v23774)
  t111 = (v23798 & v23787)
  t112 = (v23774 >> 0x27)
  t113 = zext<?>(v23822)
  t114 = zext<?>(v23825)
  t115 = (v23826 << 0x27)
  t116 = (v23836 | v23800)
  t117 = extract<63:56>(v2059)
  t118 = extract<55:48>(v2059)
  t119 = extract<47:40>(v2059)
  t120 = extract<39:32>(v2059)
  t121 = extract<31:24>(v2059)
  t122 = extract<23:16>(v2059)
  t123 = extract<15:8>(v2059)
  t124 = extract<63:56>(v2050)
  t125 = extract<55:48>(v2050)
  t126 = extract<47:40>(v2050)
  t127 = extract<39:32>(v2050)
  t128 = extract<31:24>(v2050)
  t129 = extract<23:16>(v2050)
  t130 = extract<15:8>(v2050)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2049)
  t146 = extract<55:48>(v2049)
  t147 = extract<47:40>(v2049)
  t148 = extract<39:32>(v2049)
  t149 = extract<31:24>(v2049)
  t150 = extract<23:16>(v2049)
  t151 = extract<15:8>(v2049)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2247)
  t174 = extract<55:48>(v2247)
  t175 = extract<47:40>(v2247)
  t176 = extract<39:32>(v2247)
  t177 = extract<31:24>(v2247)
  t178 = extract<23:16>(v2247)
  t179 = extract<15:8>(v2247)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v3721)
  t202 = extract<55:48>(v3721)
  t203 = extract<47:40>(v3721)
  t204 = extract<39:32>(v3721)
  t205 = extract<31:24>(v3721)
  t206 = extract<23:16>(v3721)
  t207 = extract<15:8>(v3721)
  t208 = extract<63:56>(v3734)
  t209 = extract<55:48>(v3734)
  t210 = extract<47:40>(v3734)
  t211 = extract<39:32>(v3734)
  t212 = extract<31:24>(v3734)
  t213 = extract<23:16>(v3734)
  t214 = extract<15:8>(v3734)
  t215 = extract<63:56>(v3760)
  t216 = extract<55:48>(v3760)
  t217 = extract<47:40>(v3760)
  t218 = extract<39:32>(v3760)
  t219 = extract<31:24>(v3760)
  t220 = extract<23:16>(v3760)
  t221 = extract<15:8>(v3760)
  t222 = extract<63:56>(v3773)
  t223 = extract<55:48>(v3773)
  t224 = extract<47:40>(v3773)
  t225 = extract<39:32>(v3773)
  t226 = extract<31:24>(v3773)
  t227 = extract<23:16>(v3773)
  t228 = extract<15:8>(v3773)
  t229 = extract<63:56>(v3786)
  t230 = extract<55:48>(v3786)
  t231 = extract<47:40>(v3786)
  t232 = extract<39:32>(v3786)
  t233 = extract<31:24>(v3786)
  t234 = extract<23:16>(v3786)
  t235 = extract<15:8>(v3786)
  t236 = extract<63:56>(v3799)
  t237 = extract<55:48>(v3799)
  t238 = extract<47:40>(v3799)
  t239 = extract<39:32>(v3799)
  t240 = extract<31:24>(v3799)
  t241 = extract<23:16>(v3799)
  t242 = extract<15:8>(v3799)
  t243 = extract<63:56>(v3825)
  t244 = extract<55:48>(v3825)
  t245 = extract<47:40>(v3825)
  t246 = extract<39:32>(v3825)
  t247 = extract<31:24>(v3825)
  t248 = extract<23:16>(v3825)
  t249 = extract<15:8>(v3825)
  t250 = extract<63:56>(v3838)
  t251 = extract<55:48>(v3838)
  t252 = extract<47:40>(v3838)
  t253 = extract<39:32>(v3838)
  t254 = extract<31:24>(v3838)
  t255 = extract<23:16>(v3838)
  t256 = extract<15:8>(v3838)
  t257 = extract<63:56>(v3851)
  t258 = extract<55:48>(v3851)
  t259 = extract<47:40>(v3851)
  t260 = extract<39:32>(v3851)
  t261 = extract<31:24>(v3851)
  t262 = extract<23:16>(v3851)
  t263 = extract<15:8>(v3851)
  t264 = extract<31:0>((0x8 + v5853))
  t265 = (v5917 & 0x7fffffff)
  t266 = (v5922 - 0x8)
  t267 = (extract<31:0>(v5934) + extract<31:0>(v5956))
  t268 = (v5958 & 0x7fffffff)
  t269 = ((((v5950 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5983))
  t270 = zext<?>(v6014)
  t271 = extract<63:56>(v9311)
  t272 = extract<55:48>(v9311)
  t273 = extract<47:40>(v9311)
  t274 = extract<39:32>(v9311)
  t275 = extract<31:24>(v9311)
  t276 = extract<23:16>(v9311)
  t277 = extract<15:8>(v9311)
  t278 = extract<63:56>(v10127)
  t279 = extract<55:48>(v10127)
  t280 = extract<47:40>(v10127)
  t281 = extract<39:32>(v10127)
  t282 = extract<31:24>(v10127)
  t283 = extract<23:16>(v10127)
  t284 = extract<15:8>(v10127)
  t285 = extract<63:56>(v10300)
  t286 = extract<55:48>(v10300)
  t287 = extract<47:40>(v10300)
  t288 = extract<39:32>(v10300)
  t289 = extract<31:24>(v10300)
  t290 = extract<23:16>(v10300)
  t291 = extract<15:8>(v10300)
  t292 = extract<63:56>(v10769)
  t293 = extract<55:48>(v10769)
  t294 = extract<47:40>(v10769)
  t295 = extract<39:32>(v10769)
  t296 = extract<31:24>(v10769)
  t297 = extract<23:16>(v10769)
  t298 = extract<15:8>(v10769)
  t299 = extract<63:56>(v11049)
  t300 = extract<55:48>(v11049)
  t301 = extract<47:40>(v11049)
  t302 = extract<39:32>(v11049)
  t303 = extract<31:24>(v11049)
  t304 = extract<23:16>(v11049)
  t305 = extract<15:8>(v11049)
  t306 = extract<63:56>(v11443)
  t307 = extract<55:48>(v11443)
  t308 = extract<47:40>(v11443)
  t309 = extract<39:32>(v11443)
  t310 = extract<31:24>(v11443)
  t311 = extract<23:16>(v11443)
  t312 = extract<15:8>(v11443)
  t313 = extract<63:56>(v11558)
  t314 = extract<55:48>(v11558)
  t315 = extract<47:40>(v11558)
  t316 = extract<39:32>(v11558)
  t317 = extract<31:24>(v11558)
  t318 = extract<23:16>(v11558)
  t319 = extract<15:8>(v11558)
  t320 = extract<63:56>(v11818)
  t321 = extract<55:48>(v11818)
  t322 = extract<47:40>(v11818)
  t323 = extract<39:32>(v11818)
  t324 = extract<31:24>(v11818)
  t325 = extract<23:16>(v11818)
  t326 = extract<15:8>(v11818)
  t327 = extract<63:56>(v12112)
  t328 = extract<55:48>(v12112)
  t329 = extract<47:40>(v12112)
  t330 = extract<39:32>(v12112)
  t331 = extract<31:24>(v12112)
  t332 = extract<23:16>(v12112)
  t333 = extract<15:8>(v12112)
  t334 = extract<63:56>(v12152)
  t335 = extract<55:48>(v12152)
  t336 = extract<47:40>(v12152)
  t337 = extract<39:32>(v12152)
  t338 = extract<31:24>(v12152)
  t339 = extract<23:16>(v12152)
  t340 = extract<15:8>(v12152)
  t341 = extract<63:56>(v12165)
  t342 = extract<55:48>(v12165)
  t343 = extract<47:40>(v12165)
  t344 = extract<39:32>(v12165)
  t345 = extract<31:24>(v12165)
  t346 = extract<23:16>(v12165)
  t347 = extract<15:8>(v12165)
  t348 = extract<63:56>(v12191)
  t349 = extract<55:48>(v12191)
  t350 = extract<47:40>(v12191)
  t351 = extract<39:32>(v12191)
  t352 = extract<31:24>(v12191)
  t353 = extract<23:16>(v12191)
  t354 = extract<15:8>(v12191)
  t355 = extract<63:56>(v12281)
  t356 = extract<55:48>(v12281)
  t357 = extract<47:40>(v12281)
  t358 = extract<39:32>(v12281)
  t359 = extract<31:24>(v12281)
  t360 = extract<23:16>(v12281)
  t361 = extract<15:8>(v12281)
  t362 = extract<63:56>(v12322)
  t363 = extract<55:48>(v12322)
  t364 = extract<47:40>(v12322)
  t365 = extract<39:32>(v12322)
  t366 = extract<31:24>(v12322)
  t367 = extract<23:16>(v12322)
  t368 = extract<15:8>(v12322)
  t369 = extract<63:56>(v12335)
  t370 = extract<55:48>(v12335)
  t371 = extract<47:40>(v12335)
  t372 = extract<39:32>(v12335)
  t373 = extract<31:24>(v12335)
  t374 = extract<23:16>(v12335)
  t375 = extract<15:8>(v12335)
  t376 = extract<63:56>(v12361)
  t377 = extract<55:48>(v12361)
  t378 = extract<47:40>(v12361)
  t379 = extract<39:32>(v12361)
  t380 = extract<31:24>(v12361)
  t381 = extract<23:16>(v12361)
  t382 = extract<15:8>(v12361)
  t383 = extract<63:56>(v12778)
  t384 = extract<55:48>(v12778)
  t385 = extract<47:40>(v12778)
  t386 = extract<39:32>(v12778)
  t387 = extract<31:24>(v12778)
  t388 = extract<23:16>(v12778)
  t389 = extract<15:8>(v12778)
  t390 = extract<63:56>(v13488)
  t391 = extract<55:48>(v13488)
  t392 = extract<47:40>(v13488)
  t393 = extract<39:32>(v13488)
  t394 = extract<31:24>(v13488)
  t395 = extract<23:16>(v13488)
  t396 = extract<15:8>(v13488)
  t397 = (v15215 - v15206)
  t398 = (extract<31:0>(v15226) + zext<?>(v15235))
  t399 = extract<63:56>(v19751)
  t400 = extract<55:48>(v19751)
  t401 = extract<47:40>(v19751)
  t402 = extract<39:32>(v19751)
  t403 = extract<31:24>(v19751)
  t404 = extract<23:16>(v19751)
  t405 = extract<15:8>(v19751)
  t406 = extract<63:56>(v20558)
  t407 = extract<55:48>(v20558)
  t408 = extract<47:40>(v20558)
  t409 = extract<39:32>(v20558)
  t410 = extract<31:24>(v20558)
  t411 = extract<23:16>(v20558)
  t412 = extract<15:8>(v20558)
  t413 = extract<63:56>(v20688)
  t414 = extract<55:48>(v20688)
  t415 = extract<47:40>(v20688)
  t416 = extract<39:32>(v20688)
  t417 = extract<31:24>(v20688)
  t418 = extract<23:16>(v20688)
  t419 = extract<15:8>(v20688)
  t420 = extract<63:56>(v22420)
  t421 = extract<55:48>(v22420)
  t422 = extract<47:40>(v22420)
  t423 = extract<39:32>(v22420)
  t424 = extract<31:24>(v22420)
  t425 = extract<23:16>(v22420)
  t426 = extract<15:8>(v22420)
  t427 = extract<63:56>(v22917)
  t428 = extract<55:48>(v22917)
  t429 = extract<47:40>(v22917)
  t430 = extract<39:32>(v22917)
  t431 = extract<31:24>(v22917)
  t432 = extract<23:16>(v22917)
  t433 = extract<15:8>(v22917)
  t434 = extract<63:56>(v22930)
  t435 = extract<55:48>(v22930)
  t436 = extract<47:40>(v22930)
  t437 = extract<39:32>(v22930)
  t438 = extract<31:24>(v22930)
  t439 = extract<23:16>(v22930)
  t440 = extract<15:8>(v22930)
  t441 = extract<63:56>(v22943)
  t442 = extract<55:48>(v22943)
  t443 = extract<47:40>(v22943)
  t444 = extract<39:32>(v22943)
  t445 = extract<31:24>(v22943)
  t446 = extract<23:16>(v22943)
  t447 = extract<15:8>(v22943)
  t448 = extract<63:56>(v22111)
  t449 = extract<55:48>(v22111)
  t450 = extract<47:40>(v22111)
  t451 = extract<39:32>(v22111)
  t452 = extract<31:24>(v22111)
  t453 = extract<23:16>(v22111)
  t454 = extract<15:8>(v22111)
  t455 = extract<63:56>(v22213)
  t456 = extract<55:48>(v22213)
  t457 = extract<47:40>(v22213)
  t458 = extract<39:32>(v22213)
  t459 = extract<31:24>(v22213)
  t460 = extract<23:16>(v22213)
  t461 = extract<15:8>(v22213)
  t462 = extract<63:56>(v22991)
  t463 = extract<55:48>(v22991)
  t464 = extract<47:40>(v22991)
  t465 = extract<39:32>(v22991)
  t466 = extract<31:24>(v22991)
  t467 = extract<23:16>(v22991)
  t468 = extract<15:8>(v22991)
  t469 = extract<63:56>(v22593)
  t470 = extract<55:48>(v22593)
  t471 = extract<47:40>(v22593)
  t472 = extract<39:32>(v22593)
  t473 = extract<31:24>(v22593)
  t474 = extract<23:16>(v22593)
  t475 = extract<15:8>(v22593)
  t476 = extract<63:56>(v22666)
  t477 = extract<55:48>(v22666)
  t478 = extract<47:40>(v22666)
  t479 = extract<39:32>(v22666)
  t480 = extract<31:24>(v22666)
  t481 = extract<23:16>(v22666)
  t482 = extract<15:8>(v22666)
  t483 = extract<63:56>(v23745)
  t484 = extract<55:48>(v23745)
  t485 = extract<47:40>(v23745)
  t486 = extract<39:32>(v23745)
  t487 = extract<31:24>(v23745)
  t488 = extract<23:16>(v23745)
  t489 = extract<15:8>(v23745)
  t490 = extract<63:56>(v23774)
  t491 = extract<55:48>(v23774)
  t492 = extract<47:40>(v23774)
  t493 = extract<39:32>(v23774)
  t494 = extract<31:24>(v23774)
  t495 = extract<23:16>(v23774)
  t496 = extract<15:8>(v23774)
  t497 = (v23800 - v23791)
  t498 = extract<31:0>(v23807)
  t499 = (v23822 + zext<?>(v23816))
  t500 = extract<63:56>(v23843)
  t501 = extract<55:48>(v23843)
  t502 = extract<47:40>(v23843)
  t503 = extract<39:32>(v23843)
  t504 = extract<31:24>(v23843)
  t505 = extract<23:16>(v23843)
  t506 = extract<15:8>(v23843)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f0546c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eefe9f: mov rbp, rsp
    rbp = v2770;

    // 0x180eefeb0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180eefeea: mov rbx, rcx
    rbx = v2863;

    // 0x180eefeed: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180eefef5: mov r10, r12
    r10 = v2673;

    // 0x180eeff0e: mov r14, rdx
    r14 = v2867;

    // 0x180eeff11: mov r8, rdx
    r8 = v2867;

    // 0x180eeff2b: mov rsi, rcx
    rsi = v2944;

    // 0x180eeff35: mov r15, r8
    r15 = v2902;

    // 0x180eeff38: mov r12, r8
    r12 = v2902;

    // 0x180eeff61: or rax, rcx
    rax = v3008;

    // 0x180eeff64: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2411;

    // 0x180eeff6b: mov r13, r10
    r13 = v2869;

    // 0x180eeff73: mov rdi, rdx
    rdi = v3028;

    // 0x180eeff8b: mov r11, rdi
    r11 = v3035;

    // 0x180eeff8e: add rdx, rax
    rdx = v3049;

    // 0x180eeff9b: mov rsi, rcx
    rsi = v3022;

    // 0x180eeff9e: mov r8, rcx
    r8 = v3022;

    // 0x180eeffa8: xor rsi, rax
    rsi = v3071;

    // 0x180eeffaf: mov rcx, rsi
    rcx = v3095;

    // 0x180eeffb6: mov rdi, rsi
    rdi = v3095;

    // 0x180eeffc3: mov r10, rdi
    r10 = v3124;

    // 0x180eeffd0: mov rdi, r8
    rdi = v3075;

    // 0x180eeffd3: xor rdi, rsi
    rdi = v3133;

    // 0x180eeffda: mov rcx, rdi
    rcx = v3144;

    // 0x180eeffe1: mov r8, rdi
    r8 = v3144;

    // 0x180ef000b: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180ef001e: mov r10, r12
    r10 = v2964;

    // 0x180ef003a: mov rdi, rcx
    rdi = v3274;

    // 0x180ef0068: or rax, rcx
    rax = v3327;

    // 0x180ef0072: mov rcx, r12
    rcx = v3341;

    // 0x180ef0087: add rcx, rax
    rcx = v3355;

    // 0x180ef008a: mov rdi, rbx
    rdi = v2865;

    // 0x180ef00c6: mov r9, rsi
    r9 = v3451;

    // 0x180ef00f1: or rcx, rsi
    rcx = v3524;

    // 0x180ef0112: add r8, r12
    r8 = v3575;

    // 0x180ef0119: add r8, rax
    r8 = v3557;

    // 0x180ef0143: mov rsi, rax
    rsi = v3650;

    // 0x180ef016e: or r9, rax
    r9 = v3703;

    // 0x180ef0171: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x180ef0178: movups xmm0, xmmword ptr [r13 + 0x150]
    zmm0 = 0x0;

    // 0x180ef0180: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x180ef018b: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x180ef0196: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x180ef01a1: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x180ef01ac: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x180ef01ba: mov rax, qword ptr [r13 + 0xa0]
    rax = v2055;

    // 0x180ef01c8: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180ef01e4: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180ef01f2: mov rax, qword ptr [r13 + 0x138]
    rax = v2053;

    // 0x180ef01fd: mov rax, qword ptr [r13 + 0x178]
    rax = v2057;

    // 0x180ef021d: mov rdx, rcx
    rdx = v3866;

    // 0x180ef0220: mov r11, rcx
    r11 = v3866;

    // 0x180ef0223: xor rdx, rax
    rdx = v3868;

    // 0x180ef022a: mov rcx, rdx
    rcx = v3881;

    // 0x180ef0231: mov r12, rdx
    r12 = v3881;

    // 0x180ef0245: mov r10, r11
    r10 = v3872;

    // 0x180ef0248: mov rbx, r11
    rbx = v3872;

    // 0x180ef024b: xor r10, rsi
    r10 = v3910;

    // 0x180ef0252: mov rcx, r10
    rcx = v3923;

    // 0x180ef0259: mov r11, r10
    r11 = v3923;

    // 0x180ef026a: mov rax, r12
    rax = v3959;

    // 0x180ef027b: mov r12, rdi
    r12 = v3976;

    // 0x180ef0287: mov rsi, rax
    rsi = v3963;

    // 0x180ef02b4: mov r10, rbx
    r10 = v3914;

    // 0x180ef02b7: xor r10, rax
    r10 = v4034;

    // 0x180ef02be: mov rcx, r10
    rcx = v4056;

    // 0x180ef02c5: mov r11, r10
    r11 = v4056;

    // 0x180ef02fb: or rcx, rdx
    rcx = v4014;

    // 0x180ef030b: mov r10, rbx
    r10 = v3914;

    // 0x180ef030e: xor r10, rdx
    r10 = v4159;

    // 0x180ef0315: mov rcx, r10
    rcx = v4170;

    // 0x180ef031c: mov r11, r10
    r11 = v4170;

    // 0x180ef0357: mov rax, rcx
    rax = v4251;

    // 0x180ef035a: or rax, qword ptr [rbp - 0x10]
    rax = v4269;

    // 0x180ef035e: imul r12, rax
    r12 = v3980;

    // 0x180ef0362: mov rbx, rax
    rbx = v4271;

    // 0x180ef0368: mov r14, qword ptr [rbp - 0x50]
    r14 = v2865;

    // 0x180ef0379: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3244;

    // 0x180ef038a: mov r15, qword ptr [rbp - 0x108]
    r15 = v2904;

    // 0x180ef0395: mov r9, rcx
    r9 = v4341;

    // 0x180ef03aa: mov r13, qword ptr [rbp - 0x110]
    r13 = v2966;

    // 0x180ef03c8: or rax, rcx
    rax = v4396;

    // 0x180ef03cb: mov r11, rdi
    r11 = v3976;

    // 0x180ef03ce: mov r12, rdi
    r12 = v3976;

    // 0x180ef03db: imul r12, rbx
    r12 = v4414;

    // 0x180ef03df: mov r8, rbx
    r8 = v4282;

    // 0x180ef03ef: mov rdi, rsi
    rdi = v4311;

    // 0x180ef0424: or rax, rcx
    rax = v4535;

    // 0x180ef0427: mov r10, r11
    r10 = v4410;

    // 0x180ef0430: mov r11, r8
    r11 = v4436;

    // 0x180ef0433: imul r10, r8
    r10 = v4551;

    // 0x180ef043e: mov r8, rdi
    r8 = v4452;

    // 0x180ef0463: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3399;

    // 0x180ef0467: mov rdi, r9
    rdi = v4422;

    // 0x180ef0485: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3599;

    // 0x180ef04a1: or rax, rcx
    rax = v4691;

    // 0x180ef04ab: mov rdx, rbx
    rdx = v4705;

    // 0x180ef04b4: imul rdx, r11
    rdx = v4709;

    // 0x180ef04df: mov r8, rcx
    r8 = v4782;

    // 0x180ef0503: or rax, rcx
    rax = v4833;

    // 0x180ef0506: mov r14, rbx
    r14 = v4705;

    // 0x180ef0509: mov r13, rbx
    r13 = v4705;

    // 0x180ef0516: imul r14, r11
    r14 = v4851;

    // 0x180ef0527: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2803;

    // 0x180ef053b: mov rbx, rsi
    rbx = v4678;

    // 0x180ef053e: xor rbx, r11
    rbx = v4892;

    // 0x180ef0545: mov rcx, rbx
    rcx = v4903;

    // 0x180ef054c: mov rdi, rbx
    rdi = v4903;

    // 0x180ef0578: mov rbx, rsi
    rbx = v4678;

    // 0x180ef057b: xor rbx, r11
    rbx = v4964;

    // 0x180ef0582: mov rcx, rbx
    rcx = v4975;

    // 0x180ef0589: mov rax, rbx
    rax = v4975;

    // 0x180ef0590: shr rax, cl
    rax = v4990;

    // 0x180ef05a7: mov rbx, rsi
    rbx = v4678;

    // 0x180ef05aa: xor rbx, r11
    rbx = v5022;

    // 0x180ef05b1: mov rcx, rbx
    rcx = v5033;

    // 0x180ef05b8: mov r15, rbx
    r15 = v5033;

    // 0x180ef05f3: mov rbx, rsi
    rbx = v4678;

    // 0x180ef05f6: xor rbx, r11
    rbx = v5105;

    // 0x180ef05fd: mov rcx, rbx
    rcx = v5116;

    // 0x180ef0604: mov r15, rbx
    r15 = v5116;

    // 0x180ef0637: mov r8, r13
    r8 = v4849;

    // 0x180ef0659: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4294;

    // 0x180ef0672: mov rdx, rsi
    rdx = v4678;

    // 0x180ef0675: mov rax, rsi
    rax = v4678;

    // 0x180ef067c: mov r15, rax
    r15 = v5309;

    // 0x180ef0686: mov rax, rsi
    rax = v4678;

    // 0x180ef068d: mov r10, rax
    r10 = v5331;

    // 0x180ef0727: imul r15, rax
    r15 = v5612;

    // 0x180ef0732: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3838;

    // 0x180ef0736: sub r13, rbx
    r13 = t1;

    // 0x180ef0739: imul r13, qword ptr [rbp - 0x38]
    r13 = v5622;

    // 0x180ef073e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3747;

    // 0x180ef0759: mov r8, rdx
    r8 = v5634;

    // 0x180ef0780: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4934;

    // 0x180ef079a: mov rsi, rdx
    rsi = v5634;

    // 0x180ef07c1: sub rax, rbx
    rax = t2;

    // 0x180ef07c4: add rax, rsi
    rax = v5811;

    // 0x180ef07c7: sub rax, r13
    rax = t3;

    // 0x180ef07ca: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3244;

    // 0x180ef07d1: add r11, rbx
    r11 = t4;

    // 0x180ef07d4: mov rsi, rbx
    rsi = v5620;

    // 0x180ef07d7: add r11, r13
    r11 = t5;

    // 0x180ef07df: add r11, rax
    r11 = v5855;

    // 0x180ef07e2: sub r11, r15
    r11 = t6;

    // 0x180ef07eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2865;

    // 0x180ef07f3: add r9, r11
    r9 = v5891;

    // 0x180ef0804: lea eax, [rsi + 8]
    rax = t7;

    // 0x180ef080c: and eax, ecx
    rax = t8;

    // 0x180ef080e: mov rcx, rsi
    rcx = v5853;

    // 0x180ef0811: mov r10, rsi
    r10 = v5853;

    // 0x180ef0814: shr rcx, 0x1f
    rcx = t9;

    // 0x180ef081d: setb sil
    rsi = t10;

    // 0x180ef0821: add ecx, esi
    rcx = t11;

    // 0x180ef0823: mov r8, rcx
    r8 = v5959;

    // 0x180ef0826: shl r8, 0x1f
    r8 = t12;

    // 0x180ef082a: or rax, r8
    rax = t13;

    // 0x180ef082d: shr r10, 0x3e
    r10 = t14;

    // 0x180ef0837: sete cl
    rcx = t15;

    // 0x180ef083a: and sil, cl
    rsi = t16;

    // 0x180ef083d: add sil, r10b
    rsi = t17;

    // 0x180ef0840: movzx ecx, sil
    rcx = t18;

    // 0x180ef0844: shl rcx, 0x3e
    rcx = t19;

    // 0x180ef0848: and rax, r14
    rax = t20;

    // 0x180ef084b: or rax, rcx
    rax = t21;

    // 0x180ef0855: mov r14, r15
    r14 = v6039;

    // 0x180ef0858: sub r14, rax
    r14 = t22;

    // 0x180ef085f: sub rax, rcx
    rax = t23;

    // 0x180ef0862: imul r14, qword ptr [rbp - 0x48]
    r14 = v6043;

    // 0x180ef0867: add r14, rax
    r14 = t24;

    // 0x180ef086e: mov rax, rdx
    rax = v5915;

    // 0x180ef088e: mov r10, rax
    r10 = v6077;

    // 0x180ef08ae: mov r11, r8
    r11 = v6158;

    // 0x180ef08b8: mov r11, rax
    r11 = v6077;

    // 0x180ef08f3: mov r9, qword ptr [rbp - 0x58]
    r9 = v4678;

    // 0x180ef08f7: mov r13, r9
    r13 = v6251;

    // 0x180ef08fa: xor r13, r11
    r13 = v6249;

    // 0x180ef0901: mov rcx, r13
    rcx = v6262;

    // 0x180ef0908: mov r8, r13
    r8 = v6262;

    // 0x180ef0933: mov r13, r9
    r13 = v6251;

    // 0x180ef0936: xor r13, rsi
    r13 = v6318;

    // 0x180ef093d: mov rcx, r13
    rcx = v6329;

    // 0x180ef0944: mov r11, r13
    r11 = v6329;

    // 0x180ef0962: mov rax, r9
    rax = v6251;

    // 0x180ef0965: xor rax, rsi
    rax = v6376;

    // 0x180ef096c: mov rcx, rax
    rcx = v6387;

    // 0x180ef0973: mov r13, rax
    r13 = v6387;

    // 0x180ef09ae: mov rsi, r9
    rsi = v6251;

    // 0x180ef09b1: xor rsi, rax
    rsi = v6459;

    // 0x180ef09b8: mov rcx, rsi
    rcx = v6470;

    // 0x180ef09bf: mov r13, rsi
    r13 = v6470;

    // 0x180ef09e0: mov r13, r15
    r13 = v6039;

    // 0x180ef09e3: mov r8, r15
    r8 = v6039;

    // 0x180ef09f4: mov rsi, r9
    rsi = v6251;

    // 0x180ef0a37: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5331;

    // 0x180ef0a50: mov rax, qword ptr [rbp - 0x140]
    rax = v5309;

    // 0x180ef0a7a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5599;

    // 0x180ef0a84: imul rcx, r8
    rcx = v6530;

    // 0x180ef0a88: mov r10, qword ptr [rbp - 0x68]
    r10 = v3244;

    // 0x180ef0a9d: mov r15, qword ptr [rbp - 0x108]
    r15 = v2904;

    // 0x180ef0ab8: mov r12, qword ptr [rbp - 0x110]
    r12 = v2966;

    // 0x180ef0ad8: or rdi, rax
    rdi = v6881;

    // 0x180ef0adb: mov r8, r13
    r8 = v6526;

    // 0x180ef0ae1: imul r8, qword ptr [rbp - 0x38]
    r8 = v6897;

    // 0x180ef0ae6: mov rax, qword ptr [rbp - 0xc8]
    rax = v3747;

    // 0x180ef0afb: mov rax, qword ptr [rbp - 0x90]
    rax = v5665;

    // 0x180ef0b16: mov rax, qword ptr [rbp - 0x40]
    rax = v5759;

    // 0x180ef0b26: mov r13, r11
    r13 = v6879;

    // 0x180ef0b29: or r9, rax
    r9 = v6988;

    // 0x180ef0b3a: add r8, r9
    r8 = v7020;

    // 0x180ef0b53: mov r11, qword ptr [rbp - 0x50]
    r11 = v2865;

    // 0x180ef0b63: mov r14, r10
    r14 = v6794;

    // 0x180ef0b7f: mov r8, r15
    r8 = v6815;

    // 0x180ef0b86: mov rsi, rdx
    rsi = v7126;

    // 0x180ef0b9b: mov rdi, r12
    rdi = v6858;

    // 0x180ef0bab: or rax, rcx
    rax = v7179;

    // 0x180ef0bb5: mov rcx, r9
    rcx = v7193;

    // 0x180ef0bbe: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7197;

    // 0x180ef0bd1: mov r15, r11
    r15 = v7073;

    // 0x180ef0bd8: mov r12, r14
    r12 = v7092;

    // 0x180ef0bea: mov rsi, rdx
    rsi = v7270;

    // 0x180ef0c02: mov r11, rdi
    r11 = v7160;

    // 0x180ef0c0f: or rax, rcx
    rax = v7323;

    // 0x180ef0c12: mov rcx, rax
    rcx = v7330;

    // 0x180ef0c18: mov rdx, r9
    rdx = v7193;

    // 0x180ef0c1e: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7349;

    // 0x180ef0c3e: mov r9, r8
    r9 = v7124;

    // 0x180ef0c41: mov r8, rsi
    r8 = v7403;

    // 0x180ef0c65: or r14, rsi
    r14 = v7456;

    // 0x180ef0c6e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3061;

    // 0x180ef0c76: add r14, rcx
    r14 = v7361;

    // 0x180ef0c79: mov rdi, r15
    rdi = v7240;

    // 0x180ef0c87: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7079;

    // 0x180ef0c8b: mov rax, qword ptr [rbp - 0x58]
    rax = v4678;

    // 0x180ef0c8f: sub rcx, rax
    rcx = v7517;

    // 0x180ef0c96: add rcx, rax
    rcx = v7519;

    // 0x180ef0cb4: mov r15, r9
    r15 = v7405;

    // 0x180ef0cb7: mov rsi, rdx
    rsi = v7578;

    // 0x180ef0cd9: or rax, rcx
    rax = v7631;

    // 0x180ef0ce3: mov rcx, r8
    rcx = v7645;

    // 0x180ef0ce9: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7649;

    // 0x180ef0cfc: mov r14, rdi
    r14 = v7500;

    // 0x180ef0d0b: mov r9, qword ptr [rbp - 0x60]
    r9 = v7060;

    // 0x180ef0d14: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6077;

    // 0x180ef0d66: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5187;

    // 0x180ef0d70: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5599;

    // 0x180ef0d77: imul r10, rbx
    r10 = v7845;

    // 0x180ef0dbb: or rcx, rdx
    rcx = v7940;

    // 0x180ef0dc1: imul r8, qword ptr [rbp - 0x38]
    r8 = v7954;

    // 0x180ef0dcb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3747;

    // 0x180ef0dde: mov r11, qword ptr [rbp - 0x90]
    r11 = v5665;

    // 0x180ef0de8: mov rsi, r11
    rsi = v8004;

    // 0x180ef0e0f: or rdx, rsi
    rdx = v8061;

    // 0x180ef0e26: add rax, rdx
    rax = v8107;

    // 0x180ef0e36: add r13, rax
    r13 = v8143;

    // 0x180ef0e47: mov r8, qword ptr [rbp - 0x120]
    r8 = v3022;

    // 0x180ef0e4e: mov rdx, r8
    rdx = v8176;

    // 0x180ef0e51: xor rdx, rax
    rdx = v8174;

    // 0x180ef0e58: mov rcx, rdx
    rcx = v8187;

    // 0x180ef0e5f: mov rsi, rdx
    rsi = v8187;

    // 0x180ef0e7a: mov r10, qword ptr [rbp - 0x118]
    r10 = v3203;

    // 0x180ef0e84: mov r11, qword ptr [rbp - 0x100]
    r11 = v3173;

    // 0x180ef0eae: mov rdi, r8
    rdi = v8176;

    // 0x180ef0eb1: mov rax, r8
    rax = v8176;

    // 0x180ef0eb4: xor rdi, rsi
    rdi = v8277;

    // 0x180ef0ebb: mov rcx, rdi
    rcx = v8290;

    // 0x180ef0ec2: mov r8, rdi
    r8 = v8290;

    // 0x180ef0ee3: mov r15, rcx
    r15 = v8339;

    // 0x180ef0ef7: xor rax, rsi
    rax = v8359;

    // 0x180ef0efe: mov rcx, rax
    rcx = v8368;

    // 0x180ef0f05: mov r8, rax
    r8 = v8368;

    // 0x180ef0f40: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3914;

    // 0x180ef0f47: xor rdi, rsi
    rdi = v8451;

    // 0x180ef0f4e: mov rcx, rdi
    rcx = v8462;

    // 0x180ef0f55: mov r8, rdi
    r8 = v8462;

    // 0x180ef0f5c: shr r8, cl
    r8 = v8477;

    // 0x180ef0f6d: mov rsi, r8
    rsi = v8502;

    // 0x180ef0f70: mov rax, qword ptr [rbp - 0x98]
    rax = v6768;

    // 0x180ef0f85: imul r9, rax
    r9 = v8231;

    // 0x180ef0f9a: imul rdi, rbx
    rdi = v8543;

    // 0x180ef0fa4: mov rax, qword ptr [rbp - 0xa0]
    rax = v2803;

    // 0x180ef0fab: mov r15, r14
    r15 = v7683;

    // 0x180ef0fd0: mov rax, rsi
    rax = v8607;

    // 0x180ef0fd6: sub rax, r14
    rax = v8628;

    // 0x180ef0ff0: mov r9, qword ptr [rbp - 0x20]
    r9 = v6077;

    // 0x180ef0ff4: mov rdx, r9
    rdx = v8656;

    // 0x180ef0ff7: xor rdx, rbx
    rdx = v8654;

    // 0x180ef0ffe: mov rcx, rdx
    rcx = v8667;

    // 0x180ef1005: mov rax, rdx
    rax = v8667;

    // 0x180ef101c: mov rdx, r9
    rdx = v8656;

    // 0x180ef101f: xor rdx, r10
    rdx = v8703;

    // 0x180ef1026: mov rcx, rdx
    rcx = v8714;

    // 0x180ef102d: mov rsi, rdx
    rsi = v8714;

    // 0x180ef104f: mov r10, r9
    r10 = v8656;

    // 0x180ef1052: xor r10, rdx
    r10 = v8765;

    // 0x180ef1059: mov rcx, r10
    rcx = v8776;

    // 0x180ef1060: mov rbx, r10
    rbx = v8776;

    // 0x180ef1091: mov r13, qword ptr [rbp - 0x38]
    r13 = v4251;

    // 0x180ef10ac: mov r10, r9
    r10 = v8656;

    // 0x180ef10af: xor r10, rdx
    r10 = v8871;

    // 0x180ef10b6: mov rcx, r10
    rcx = v8882;

    // 0x180ef10bd: mov rbx, r10
    rbx = v8882;

    // 0x180ef10e1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7225;

    // 0x180ef10ec: mov r12, qword ptr [rbp - 0x30]
    r12 = v7079;

    // 0x180ef1101: mov r10, rcx
    r10 = v8969;

    // 0x180ef110e: xor r9, rax
    r9 = v8978;

    // 0x180ef1115: mov rcx, r9
    rcx = v8987;

    // 0x180ef111c: mov rbx, r9
    rbx = v8987;

    // 0x180ef113e: mov rax, rbx
    rax = v9034;

    // 0x180ef1144: sub rax, r14
    rax = v9055;

    // 0x180ef1147: sub rax, r11
    rax = v9063;

    // 0x180ef1157: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3061;

    // 0x180ef115e: add r11, r14
    r11 = v8603;

    // 0x180ef1169: sub r8, r11
    r8 = v8841;

    // 0x180ef116c: sub r8, rcx
    r8 = v9121;

    // 0x180ef1183: add rdi, r11
    rdi = v9147;

    // 0x180ef1186: add rdi, rcx
    rdi = v9155;

    // 0x180ef11a1: add rcx, rax
    rcx = v9173;

    // 0x180ef11a8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5599;

    // 0x180ef11b4: mov rcx, r10
    rcx = v8976;

    // 0x180ef11b7: or rcx, rdx
    rcx = v9181;

    // 0x180ef11c1: mov rdx, rcx
    rdx = v9230;

    // 0x180ef11c4: or rdx, r13
    rdx = v8851;

    // 0x180ef11d1: or rcx, qword ptr [rbp - 0x18]
    rcx = v8575;

    // 0x180ef11d5: or rcx, rdx
    rcx = v9250;

    // 0x180ef11f7: add rdx, rax
    rdx = v9301;

    // 0x180ef11fa: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t25;

    // 0x180ef1202: mov rsi, r12
    rsi = v8950;

    // 0x180ef1242: mov r9, qword ptr [rbp - 0x168]
    r9 = v7533;

    // 0x180ef1249: mov r10, qword ptr [rbp - 0x150]
    r10 = v7502;

    // 0x180ef125a: mov r10, r9
    r10 = v9432;

    // 0x180ef1261: or rax, r10
    rax = v9442;

    // 0x180ef12a2: or rax, rdi
    rax = v9535;

    // 0x180ef12a7: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8417;

    // 0x180ef12b9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8264;

    // 0x180ef12c3: mov r14, qword ptr [rbp - 0x190]
    r14 = v3734;

    // 0x180ef12ca: sub r14, rax
    r14 = v9596;

    // 0x180ef12cd: mov r8, r14
    r8 = v9598;

    // 0x180ef12d4: add rax, r8
    rax = v9608;

    // 0x180ef12d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6077;

    // 0x180ef130d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7806;

    // 0x180ef1311: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7679;

    // 0x180ef1322: mov r11, rcx
    r11 = v9726;

    // 0x180ef1329: or rdi, r11
    rdi = v9736;

    // 0x180ef132c: mov rsi, qword ptr [rbp - 0x180]
    rsi = v6121;

    // 0x180ef135a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8155;

    // 0x180ef1366: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x180ef136d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9198;

    // 0x180ef138a: sub rdi, rax
    rdi = v9879;

    // 0x180ef138d: add rdi, rdx
    rdi = v9872;

    // 0x180ef1390: mov r12, qword ptr [rbp - 0x98]
    r12 = v6768;

    // 0x180ef139b: add r8, rdi
    r8 = v9904;

    // 0x180ef139e: sub r14, r8
    r14 = v9598;

    // 0x180ef13a1: mov r9, r14
    r9 = v9916;

    // 0x180ef13a4: mov r11, r15
    r11 = v9217;

    // 0x180ef13a7: imul r9, r15
    r9 = v9924;

    // 0x180ef13ab: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3914;

    // 0x180ef13b2: mov r8, rcx
    r8 = v9932;

    // 0x180ef13b5: sub r8, rax
    r8 = v9934;

    // 0x180ef13b8: sub r8, rdi
    r8 = v9936;

    // 0x180ef13bb: sub r8, r9
    r8 = t26;

    // 0x180ef13be: mov r15, qword ptr [rbp - 0x18]
    r15 = v8575;

    // 0x180ef13ca: lea r10, [r9 + r8]
    r10 = v9928;

    // 0x180ef13ce: add rdx, r10
    rdx = v9968;

    // 0x180ef13d1: sub r14, r10
    r14 = t27;

    // 0x180ef13e2: sub r10, rax
    r10 = v9988;

    // 0x180ef13e5: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3721;

    // 0x180ef13ec: sub rbx, rax
    rbx = v10000;

    // 0x180ef13ef: sub r10, rdi
    r10 = v9992;

    // 0x180ef13f2: sub rbx, rdi
    rbx = v10002;

    // 0x180ef13f5: sub r10, r9
    r10 = t26;

    // 0x180ef13f8: sub rbx, r9
    rbx = t28;

    // 0x180ef13fb: sub r10, r8
    r10 = v10026;

    // 0x180ef13fe: sub rbx, r8
    rbx = v10034;

    // 0x180ef1409: add rdx, r10
    rdx = v9970;

    // 0x180ef140c: mov rax, r14
    rax = v9978;

    // 0x180ef140f: sub rax, r10
    rax = v10081;

    // 0x180ef1412: sub rbx, r10
    rbx = v10050;

    // 0x180ef1415: mov r10, qword ptr [rbp - 0x48]
    r10 = v8976;

    // 0x180ef141d: add rdx, rax
    rdx = v10073;

    // 0x180ef1420: sub rbx, rax
    rbx = v10091;

    // 0x180ef1423: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9181;

    // 0x180ef142b: add rbx, rdx
    rbx = v10105;

    // 0x180ef142e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x180ef1439: mov rax, qword ptr [rbp - 0x40]
    rax = v9815;

    // 0x180ef143d: mov r9, qword ptr [rbp - 0x198]
    r9 = v3760;

    // 0x180ef1444: sub rax, r9
    rax = t29;

    // 0x180ef1447: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8522;

    // 0x180ef144e: imul rdi, rax
    rdi = v10152;

    // 0x180ef145c: imul rdx, r9
    rdx = t30;

    // 0x180ef1460: sub rdx, rdi
    rdx = t31;

    // 0x180ef1463: imul rdx, r11
    rdx = v10172;

    // 0x180ef1467: add rdx, rdi
    rdx = t32;

    // 0x180ef146a: sub rax, rdx
    rax = t33;

    // 0x180ef146d: lea rdi, [rdx + r9]
    rdi = t34;

    // 0x180ef1471: neg rdx
    rdx = t35;

    // 0x180ef1474: mov r8, rdx
    r8 = v10202;

    // 0x180ef1477: sub rdx, r9
    rdx = t36;

    // 0x180ef147e: add rdi, rax
    rdi = v10200;

    // 0x180ef1481: sub r8, rax
    r8 = v10210;

    // 0x180ef1484: add rdx, qword ptr [rbp - 0x20]
    rdx = v10212;

    // 0x180ef1488: sub rdx, rax
    rdx = v10240;

    // 0x180ef148b: mov r15, r10
    r15 = v10099;

    // 0x180ef148e: or r15, r13
    r15 = v8851;

    // 0x180ef149c: add rdi, r8
    rdi = v10224;

    // 0x180ef149f: sub rdx, r8
    rdx = v10248;

    // 0x180ef14a6: add rdx, rdi
    rdx = v10280;

    // 0x180ef14ad: mov r13, r14
    r13 = v10135;

    // 0x180ef14b0: mov rax, qword ptr [rbp - 0x58]
    rax = v4678;

    // 0x180ef14c7: mov rax, qword ptr [rbp - 0xa8]
    rax = v5331;

    // 0x180ef14d0: mov r8, rax
    r8 = v10353;

    // 0x180ef14d7: or rcx, r8
    rcx = v10327;

    // 0x180ef14df: sete bl
    rbx = t37;

    // 0x180ef1501: or rcx, rdi
    rcx = v10412;

    // 0x180ef1504: mov rsi, rcx
    rsi = v10419;

    // 0x180ef1507: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6662;

    // 0x180ef1512: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6634;

    // 0x180ef1519: or rcx, rdx
    rcx = v10437;

    // 0x180ef1527: add rcx, rdi
    rcx = v10446;

    // 0x180ef152a: mov rdi, rsi
    rdi = v10426;

    // 0x180ef1530: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3773;

    // 0x180ef1537: sub rax, rsi
    rax = t38;

    // 0x180ef1541: mov r8, rax
    r8 = v10482;

    // 0x180ef1549: mov r9, rdi
    r9 = v10472;

    // 0x180ef154c: sub r9, r8
    r9 = v10507;

    // 0x180ef1552: imul rcx, r12
    rcx = v10517;

    // 0x180ef1556: add r8, rcx
    r8 = v10525;

    // 0x180ef1559: sub rax, r8
    rax = t39;

    // 0x180ef155f: mov r10, r11
    r10 = v9926;

    // 0x180ef1562: imul r10, rax
    r10 = v10537;

    // 0x180ef156c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3244;

    // 0x180ef1585: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2904;

    // 0x180ef1590: mov r12, r11
    r12 = v10593;

    // 0x180ef15a8: mov r12, qword ptr [rbp - 0x110]
    r12 = v2966;

    // 0x180ef15c7: add rbx, r11
    rbx = v10648;

    // 0x180ef15d0: sub rbx, r10
    rbx = t40;

    // 0x180ef15d3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8575;

    // 0x180ef15db: lea r11, [r10 + rbx]
    r11 = v10555;

    // 0x180ef15df: add r8, r11
    r8 = t41;

    // 0x180ef15e2: sub rax, r11
    rax = t42;

    // 0x180ef15e5: add r9, qword ptr [rbp - 0x40]
    r9 = v10509;

    // 0x180ef15ec: sub r9, r10
    r9 = t43;

    // 0x180ef15ef: sub r9, rbx
    r9 = v10727;

    // 0x180ef15f6: add r8, rax
    r8 = v10695;

    // 0x180ef15f9: sub r9, rax
    r9 = v10735;

    // 0x180ef15fc: mov rax, qword ptr [rbp - 0x10]
    rax = v9181;

    // 0x180ef1604: add r9, r8
    r9 = v10747;

    // 0x180ef1607: mov r15, r13
    r15 = v10319;

    // 0x180ef1622: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3786;

    // 0x180ef1629: sub rcx, rbx
    rcx = t44;

    // 0x180ef1636: add r8, rcx
    r8 = t45;

    // 0x180ef1643: mov r14, qword ptr [rbp - 0x128]
    r14 = v3914;

    // 0x180ef164a: mov r10, r14
    r10 = v10821;

    // 0x180ef164d: xor r10, r9
    r10 = v10819;

    // 0x180ef1654: mov rcx, r10
    rcx = v10832;

    // 0x180ef165b: mov r11, r10
    r11 = v10832;

    // 0x180ef1676: mov r10, r14
    r10 = v10821;

    // 0x180ef1679: xor r10, r9
    r10 = v10872;

    // 0x180ef1680: mov rcx, r10
    rcx = v10883;

    // 0x180ef1683: mov r14, r10
    r14 = v10883;

    // 0x180ef16ba: mov rcx, rbx
    rcx = v10799;

    // 0x180ef16bd: add rcx, r8
    rcx = v10949;

    // 0x180ef16c0: sub r9, rcx
    r9 = t46;

    // 0x180ef16c3: mov r10, rcx
    r10 = v10951;

    // 0x180ef16d0: add rcx, r9
    rcx = t47;

    // 0x180ef16df: sub r9, r10
    r9 = t48;

    // 0x180ef16e2: add r10, rcx
    r10 = v10967;

    // 0x180ef16e5: add r8, rcx
    r8 = v10979;

    // 0x180ef16e8: sub r9, rcx
    r9 = v10985;

    // 0x180ef16f3: add r10, r8
    r10 = v10993;

    // 0x180ef16f6: sub r9, r8
    r9 = v11009;

    // 0x180ef16fd: add r9, r10
    r9 = v11029;

    // 0x180ef1707: mov r11, qword ptr [rbp - 0x68]
    r11 = v3244;

    // 0x180ef1722: mov r8, rdx
    r8 = v11098;

    // 0x180ef1732: sete bl
    rbx = t49;

    // 0x180ef174e: or r9, rcx
    r9 = v11148;

    // 0x180ef1770: mov rax, qword ptr [rbp - 0x130]
    rax = v4234;

    // 0x180ef1777: mov r9, rax
    r9 = v11191;

    // 0x180ef177a: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v4021;

    // 0x180ef178b: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v2822;

    // 0x180ef1792: or r10, r11
    r10 = v11215;

    // 0x180ef1795: or r9, r10
    r9 = v11217;

    // 0x180ef1798: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4130;

    // 0x180ef179f: mov r10, r12
    r10 = v11231;

    // 0x180ef17a2: or r10, r9
    r10 = v11224;

    // 0x180ef17a5: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9230;

    // 0x180ef17ac: or r10, rdx
    r10 = v11235;

    // 0x180ef17af: imul r10, rcx
    r10 = v11183;

    // 0x180ef17b3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2803;

    // 0x180ef17c2: mov r9, qword ptr [rbp - 0x30]
    r9 = v7079;

    // 0x180ef17d3: mov r14, qword ptr [rbp - 0x1c8]
    r14 = v3799;

    // 0x180ef17da: sub r14, r9
    r14 = v11302;

    // 0x180ef17dd: mov r8, r14
    r8 = v11304;

    // 0x180ef17e0: mov r13, qword ptr [rbp - 0x28]
    r13 = v9578;

    // 0x180ef17e8: add r9, r8
    r9 = v11316;

    // 0x180ef17eb: mov rax, qword ptr [rbp - 0x20]
    rax = v6077;

    // 0x180ef17ef: mov r10, rax
    r10 = v11328;

    // 0x180ef17f5: sub r10, r9
    r10 = v11332;

    // 0x180ef17f8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6768;

    // 0x180ef1803: add r8, r10
    r8 = v11349;

    // 0x180ef1806: sub r14, r8
    r14 = v11304;

    // 0x180ef1809: sub rax, r9
    rax = v11328;

    // 0x180ef1810: sub rax, r10
    rax = v11369;

    // 0x180ef1813: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5599;

    // 0x180ef181a: mov r8, r10
    r8 = v11387;

    // 0x180ef181d: imul r8, r14
    r8 = v11361;

    // 0x180ef1821: add rcx, r8
    rcx = v11391;

    // 0x180ef1824: sub rax, r8
    rax = t50;

    // 0x180ef1827: sub r14, r8
    r14 = t51;

    // 0x180ef182f: add rcx, rax
    rcx = v11395;

    // 0x180ef1832: sub r14, rax
    r14 = v11411;

    // 0x180ef183d: add r14, rcx
    r14 = v11423;

    // 0x180ef1847: mov rcx, rbx
    rcx = v11255;

    // 0x180ef184c: mov r8, r11
    r8 = v11215;

    // 0x180ef1852: mov r9, r12
    r9 = v11231;

    // 0x180ef1866: or rcx, rdx
    rcx = v11498;

    // 0x180ef1869: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3812;

    // 0x180ef1870: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v4651;

    // 0x180ef1877: sub r8, r9
    r8 = v11507;

    // 0x180ef187a: imul r8, rcx
    r8 = v11511;

    // 0x180ef187e: add r8, r9
    r8 = v11519;

    // 0x180ef18a4: add r9, r8
    r9 = v11548;

    // 0x180ef18a7: imul r9, qword ptr [rbp - 0x1d8]
    r9 = t52;

    // 0x180ef18b6: mov r12, qword ptr [rbp - 0x120]
    r12 = v3022;

    // 0x180ef18bd: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10426;

    // 0x180ef18c7: mov rax, r13
    rax = v11314;

    // 0x180ef18ce: sub rdi, rax
    rdi = v10472;

    // 0x180ef18d1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4678;

    // 0x180ef18d5: lea r8, [rdi + rdx]
    r8 = v11591;

    // 0x180ef18d9: imul r8, rsi
    r8 = v11601;

    // 0x180ef18dd: add rax, r8
    rax = v11603;

    // 0x180ef18e3: mov r13, r9
    r13 = v11615;

    // 0x180ef18fa: mov r11, r10
    r11 = v11387;

    // 0x180ef18fd: imul r9, r10
    r9 = v11635;

    // 0x180ef190b: mov r15, qword ptr [rbp - 0x90]
    r15 = v8522;

    // 0x180ef1912: imul rbx, r15
    rbx = v11649;

    // 0x180ef1923: imul r10, r11
    r10 = v11659;

    // 0x180ef192b: mov rax, qword ptr [rbp - 0x60]
    rax = v7806;

    // 0x180ef1935: sub rax, r11
    rax = v11685;

    // 0x180ef1938: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8575;

    // 0x180ef1944: add r13, r14
    r13 = v11707;

    // 0x180ef1947: sub r12, r14
    r12 = v11625;

    // 0x180ef1952: add rdi, qword ptr [rbp - 0x30]
    rdi = v11591;

    // 0x180ef1959: sub rdi, r11
    rdi = v11737;

    // 0x180ef195c: sub rdi, rax
    rdi = v11745;

    // 0x180ef195f: add r13, r12
    r13 = v11725;

    // 0x180ef1962: sub rdi, r12
    rdi = v11753;

    // 0x180ef1965: mov r11, qword ptr [rbp - 0x10]
    r11 = v9181;

    // 0x180ef196d: add rdi, r13
    rdi = v11761;

    // 0x180ef1970: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180ef197f: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3851;

    // 0x180ef1986: sub rax, rdx
    rax = v11804;

    // 0x180ef1989: imul rax, rcx
    rax = v11806;

    // 0x180ef198d: add rax, rdx
    rax = v11814;

    // 0x180ef1998: mov rcx, qword ptr [rbp - 0x100]
    rcx = v8607;

    // 0x180ef19af: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8851;

    // 0x180ef19b7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9034;

    // 0x180ef19c1: sub rcx, rax
    rcx = v11865;

    // 0x180ef19c4: mov rdx, rcx
    rdx = v11873;

    // 0x180ef19db: add r9, rax
    r9 = v11893;

    // 0x180ef19eb: mov r8, qword ptr [rbp - 0x48]
    r8 = v8976;

    // 0x180ef19f3: add rax, rcx
    rax = v11911;

    // 0x180ef1a08: imul rax, r15
    rax = v11944;

    // 0x180ef1a20: sub rbx, rcx
    rbx = v11950;

    // 0x180ef1a34: sub rbx, rdx
    rbx = v11972;

    // 0x180ef1a48: sub rbx, rdi
    rbx = v11994;

    // 0x180ef1a66: add rax, rcx
    rax = v12046;

    // 0x180ef1a69: add rax, rdx
    rax = v12054;

    // 0x180ef1a6c: add rax, rdi
    rax = v12062;

    // 0x180ef1a6f: add rax, r8
    rax = v12070;

    // 0x180ef1a8a: pop rbp
    rbp = v2057;

    // 0x18165c017: mov rbp, rsp
    rbp = v12117;

    // 0x18165c021: mov rax, qword ptr [r12]
    rax = v9830;

    // 0x18165c02c: mov rax, qword ptr [r12 + 8]
    rax = v9311;

    // 0x18165c038: mov rax, qword ptr [r12 + 0x38]
    rax = v10127;

    // 0x18165c044: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18165c050: mov rax, qword ptr [r12 + 0x78]
    rax = v10300;

    // 0x18165c05c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v11283;

    // 0x18165c064: mov r9, qword ptr [r12 + 0x198]
    r9 = v11925;

    // 0x18165c094: mov rdx, rdi
    rdx = v12204;

    // 0x18165c097: mov r8, rdi
    r8 = v12204;

    // 0x18165c0a4: mov rdi, rcx
    rdi = v12236;

    // 0x18165c0b7: mov rax, qword ptr [r12 + 0x80]
    rax = v10769;

    // 0x18165c0c6: imul rcx, r13
    rcx = v12273;

    // 0x18165c0dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v11049;

    // 0x18165c0ec: mov rax, qword ptr [r12 + 0xc8]
    rax = v11443;

    // 0x18165c0fb: mov rax, qword ptr [r12 + 0xf8]
    rax = v11523;

    // 0x18165c10a: mov rax, qword ptr [r12 + 0x120]
    rax = v11558;

    // 0x18165c119: mov rax, qword ptr [r12 + 0x170]
    rax = v11783;

    // 0x18165c137: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x18165c150: mov r15, r9
    r15 = v12206;

    // 0x18165c16e: mov r14, rax
    r14 = v12406;

    // 0x18165c182: mov r9, r11
    r9 = v12402;

    // 0x18165c185: xor r9, r8
    r9 = v12468;

    // 0x18165c18c: mov rcx, r9
    rcx = v12479;

    // 0x18165c193: mov rsi, r9
    rsi = v12479;

    // 0x18165c1bb: mov r9, r11
    r9 = v12402;

    // 0x18165c1be: xor r9, r8
    r9 = v12529;

    // 0x18165c1c5: mov rcx, r9
    rcx = v12540;

    // 0x18165c1cc: mov rdi, r9
    rdi = v12540;

    // 0x18165c1ea: mov r9, r11
    r9 = v12402;

    // 0x18165c1ed: xor r9, r8
    r9 = v12587;

    // 0x18165c1f4: mov rcx, r9
    rcx = v12598;

    // 0x18165c1fb: mov r10, r9
    r10 = v12598;

    // 0x18165c236: mov r9, r11
    r9 = v12402;

    // 0x18165c239: xor r9, r8
    r9 = v12670;

    // 0x18165c240: mov rcx, r9
    rcx = v12681;

    // 0x18165c247: mov r10, r9
    r10 = v12681;

    // 0x18165c290: add rbx, r8
    rbx = t53;

    // 0x18165c2a0: mov rsi, r11
    rsi = v12402;

    // 0x18165c2a7: mov r8, r11
    r8 = v12402;

    // 0x18165c30d: mov rsi, r11
    rsi = v12402;

    // 0x18165c342: imul rax, rcx
    rax = v12510;

    // 0x18165c349: imul rdi, r13
    rdi = v13091;

    // 0x18165c354: mov rax, qword ptr [rdi + rax]
    rax = v2673;

    // 0x18165c373: mov rsi, rax
    rsi = v13105;

    // 0x18165c376: mov r8, rax
    r8 = v13105;

    // 0x18165c3ab: mov rdx, r8
    rdx = v13138;

    // 0x18165c3d1: or r9, rax
    r9 = v13288;

    // 0x18165c3d4: mov rcx, r11
    rcx = v12402;

    // 0x18165c3f3: mov rax, r11
    rax = v12402;

    // 0x18165c422: mov rsi, rax
    rsi = v13420;

    // 0x18165c448: sub r9, qword ptr [rbp - 0x140]
    r9 = t54;

    // 0x18165c46e: mov rax, rcx
    rax = v13337;

    // 0x18165c480: mov r8, rcx
    r8 = v13337;

    // 0x18165c495: mov rcx, rax
    rcx = v13596;

    // 0x18165c554: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13315;

    // 0x18165c5cc: mov rax, qword ptr [rbp - 0x30]
    rax = v13315;

    // 0x18165c613: mov r14, qword ptr [rbp - 0x78]
    r14 = v13832;

    // 0x18165c66d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13398;

    // 0x18165c677: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13346;

    // 0x18165c67e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13420;

    // 0x18165c685: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13337;

    // 0x18165c6a3: mov r8, qword ptr [rbp - 0x68]
    r8 = v13596;

    // 0x18165c6ab: mov r11, qword ptr [rbp - 0x30]
    r11 = v13315;

    // 0x18165c6b3: mov r8, qword ptr [rbp - 0x138]
    r8 = v13535;

    // 0x18165c704: mov rcx, rdx
    rcx = v14663;

    // 0x18165c75b: or r10, r12
    r10 = v14809;

    // 0x18165c76f: or rdx, r14
    rdx = v14832;

    // 0x18165c77c: mov r8, rdx
    r8 = v14839;

    // 0x18165c77f: xor r8, rdi
    r8 = v14846;

    // 0x18165c786: mov rcx, r8
    rcx = v14857;

    // 0x18165c78d: mov rsi, r8
    rsi = v14857;

    // 0x18165c7a4: mov r10, rdx
    r10 = v14839;

    // 0x18165c7a7: xor r10, r9
    r10 = v14893;

    // 0x18165c7ae: mov rcx, r10
    rcx = v14904;

    // 0x18165c7b5: mov r8, r10
    r8 = v14904;

    // 0x18165c7d7: mov r9, rdx
    r9 = v14839;

    // 0x18165c7da: xor r9, rdi
    r9 = v14955;

    // 0x18165c7e1: mov rcx, r9
    rcx = v14966;

    // 0x18165c7e8: mov r10, r9
    r10 = v14966;

    // 0x18165c7ef: shr r10, cl
    r10 = v14981;

    // 0x18165c823: xor rdx, r8
    rdx = v15038;

    // 0x18165c82a: mov rcx, rdx
    rcx = v15047;

    // 0x18165c831: mov r9, rdx
    r9 = v15047;

    // 0x18165c870: mov r10, qword ptr [rbp - 0x98]
    r10 = v13074;

    // 0x18165c87d: imul rax, qword ptr [rbp - 0x10]
    rax = v13469;

    // 0x18165c882: add rax, qword ptr [rbp - 0x18]
    rax = t55;

    // 0x18165c886: mov r13, qword ptr [rbp - 0x50]
    r13 = v12225;

    // 0x18165c88a: imul rax, r13
    rax = v15186;

    // 0x18165c898: mov rdi, qword ptr [rbp - 0x140]
    rdi = v12361;

    // 0x18165c89f: mov rdx, rdi
    rdx = v15202;

    // 0x18165c8a2: and rdx, rbx
    rdx = t56;

    // 0x18165c8a5: lea rsi, [rdi + 8]
    rsi = t57;

    // 0x18165c8a9: and rsi, rbx
    rsi = t58;

    // 0x18165c8ac: mov rcx, rdi
    rcx = v15202;

    // 0x18165c8af: mov r9, rdi
    r9 = v15202;

    // 0x18165c8b2: shr rcx, 0x27
    rcx = t59;

    // 0x18165c8b9: adc ecx, 0
    rcx = t60;

    // 0x18165c8bc: shl rcx, 0x27
    rcx = t61;

    // 0x18165c8c0: or rcx, rsi
    rcx = t62;

    // 0x18165c8cd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12206;

    // 0x18165c8d7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12428;

    // 0x18165c8ee: mov r11, qword ptr [rbp - 0x168]
    r11 = v12204;

    // 0x18165c8f8: sub rdx, rcx
    rdx = t63;

    // 0x18165c905: add rdi, rdx
    rdi = t64;

    // 0x18165c908: imul rsi, r10
    rsi = v15287;

    // 0x18165c90c: add rdi, rsi
    rdi = t65;

    // 0x18165c90f: mov rsi, qword ptr [rax + r9]
    rsi = v2673;

    // 0x18165c913: imul rdi, r13
    rdi = v15327;

    // 0x18165c917: mov r9, qword ptr [rdi + rcx]
    r9 = v2673;

    // 0x18165c94d: mov r8, r9
    r8 = v15341;

    // 0x18165c954: mov rcx, rsi
    rcx = v15335;

    // 0x18165c95b: mov rax, rsi
    rax = v15335;

    // 0x18165c962: mov rsi, r9
    rsi = v15341;

    // 0x18165c968: mov rdi, rcx
    rdi = v15411;

    // 0x18165c97b: mov rcx, r9
    rcx = v15470;

    // 0x18165c9a1: add rax, r9
    rax = v15538;

    // 0x18165c9ad: mov rdi, r8
    rdi = v15530;

    // 0x18165c9b9: or rdi, rcx
    rdi = v15491;

    // 0x18165c9d6: mov r9, rdi
    r9 = v15584;

    // 0x18165c9d9: mov r10, rdi
    r10 = v15584;

    // 0x18165c9dc: xor r9, r8
    r9 = v15628;

    // 0x18165c9e3: mov rcx, r9
    rcx = v15641;

    // 0x18165c9ea: mov rdi, r9
    rdi = v15641;

    // 0x18165ca0a: mov r9, r10
    r9 = v15632;

    // 0x18165ca0d: xor r9, r8
    r9 = v15695;

    // 0x18165ca14: mov rcx, r9
    rcx = v15706;

    // 0x18165ca1b: mov rax, r9
    rax = v15706;

    // 0x18165ca39: mov r9, r10
    r9 = v15632;

    // 0x18165ca3c: mov r14, r10
    r14 = v15632;

    // 0x18165ca46: xor r9, r8
    r9 = v15753;

    // 0x18165ca4d: mov rcx, r9
    rcx = v15777;

    // 0x18165ca54: mov r10, r9
    r10 = v15777;

    // 0x18165ca5b: shr r10, cl
    r10 = v15792;

    // 0x18165ca8f: mov r9, r14
    r9 = v15757;

    // 0x18165ca92: xor r9, r8
    r9 = v15849;

    // 0x18165ca99: mov rcx, r9
    rcx = v15860;

    // 0x18165caa0: mov r10, r9
    r10 = v15860;

    // 0x18165cae6: mov rax, rsi
    rax = v15965;

    // 0x18165cae9: mov r9, rsi
    r9 = v15965;

    // 0x18165caec: sub rax, rdx
    rax = v15973;

    // 0x18165caef: add rdx, r12
    rdx = v15392;

    // 0x18165caf2: mov r14, r12
    r14 = v15392;

    // 0x18165caf5: imul rax, r13
    rax = v15977;

    // 0x18165caf9: mov rsi, r15
    rsi = v15266;

    // 0x18165cb35: mov rax, r9
    rax = v15975;

    // 0x18165cb38: sub rax, rcx
    rax = v16067;

    // 0x18165cb3b: add rcx, r12
    rcx = v15392;

    // 0x18165cb3e: imul rax, r13
    rax = v16069;

    // 0x18165cb66: mov rax, r9
    rax = v15975;

    // 0x18165cb69: sub rax, rcx
    rax = v16122;

    // 0x18165cb6c: add rcx, r12
    rcx = v15392;

    // 0x18165cb6f: imul rax, r13
    rax = v16124;

    // 0x18165ccaf: mov rcx, r8
    rcx = v15957;

    // 0x18165ccb6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15975;

    // 0x18165ccbd: mov r11, r8
    r11 = v16539;

    // 0x18165ccc0: sub r11, r13
    r11 = v16541;

    // 0x18165ccc3: add r13, r14
    r13 = v15993;

    // 0x18165ccca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12225;

    // 0x18165ccce: imul r11, rdx
    r11 = v16543;

    // 0x18165ccd2: mov rax, qword ptr [rbp - 0x10]
    rax = v16192;

    // 0x18165ccda: mov rsi, r8
    rsi = v16539;

    // 0x18165ccdd: sub rsi, rax
    rsi = v16582;

    // 0x18165cce0: add rax, r14
    rax = v15993;

    // 0x18165cce7: imul rsi, rdx
    rsi = v16584;

    // 0x18165ccef: mov rax, qword ptr [rbp - 0x28]
    rax = v16230;

    // 0x18165ccf7: mov rsi, r8
    rsi = v16539;

    // 0x18165ccfa: sub rsi, rax
    rsi = v16632;

    // 0x18165ccfd: add rax, r14
    rax = v15993;

    // 0x18165cd04: imul rsi, rdx
    rsi = v16634;

    // 0x18165cd0c: mov rax, qword ptr [rbp - 0x18]
    rax = v16268;

    // 0x18165cd14: mov rsi, r8
    rsi = v16539;

    // 0x18165cd17: sub rsi, rax
    rsi = v16682;

    // 0x18165cd1a: add rax, r14
    rax = v15993;

    // 0x18165cd21: imul rsi, rdx
    rsi = v16684;

    // 0x18165cd2c: mov rsi, r12
    rsi = v16306;

    // 0x18165cd36: mov rax, r8
    rax = v16539;

    // 0x18165cd39: sub rax, rsi
    rax = v16740;

    // 0x18165cd3c: add rsi, r14
    rsi = v15993;

    // 0x18165cd46: imul rax, rdx
    rax = v16742;

    // 0x18165cd59: mov rsi, r8
    rsi = v16539;

    // 0x18165cd5c: sub rsi, r10
    rsi = v16799;

    // 0x18165cd5f: add r10, r14
    r10 = v15993;

    // 0x18165cd69: imul rsi, rdx
    rsi = v16801;

    // 0x18165cd74: mov r13, qword ptr [rbp - 0xa8]
    r13 = v12206;

    // 0x18165cd92: mov rax, r8
    rax = v16539;

    // 0x18165cd95: sub rax, r9
    rax = v16873;

    // 0x18165cd98: add r9, r14
    r9 = v15993;

    // 0x18165cda2: imul rax, rdx
    rax = v16875;

    // 0x18165cda6: mov r10, rdx
    r10 = v16570;

    // 0x18165cddb: mov r9, qword ptr [rbp - 0x20]
    r9 = v16514;

    // 0x18165ce15: mov rax, qword ptr [rbp - 0x60]
    rax = v16551;

    // 0x18165ce50: mov r11, r13
    r11 = v16843;

    // 0x18165ce80: mov rdi, rcx
    rdi = v17092;

    // 0x18165ce92: mov r13, qword ptr [rbp - 0x30]
    r13 = v16533;

    // 0x18165ce9a: mov rcx, r8
    rcx = v16539;

    // 0x18165ce9d: sub rcx, rdx
    rcx = v17248;

    // 0x18165cea7: add rdx, r8
    rdx = v17258;

    // 0x18165ceb1: imul rcx, r10
    rcx = v17250;

    // 0x18165cebf: mov rcx, rdi
    rcx = v17204;

    // 0x18165cf0c: mov r8, rsi
    r8 = v17423;

    // 0x18165cf28: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16592;

    // 0x18165cf2c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16611;

    // 0x18165cf33: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16642;

    // 0x18165cf37: mov rdi, qword ptr [rbp - 0x78]
    rdi = v16661;

    // 0x18165cf56: mov r12, qword ptr [rbp - 0x48]
    r12 = v16344;

    // 0x18165cf6a: mov rcx, rdi
    rcx = v17495;

    // 0x18165cf75: mov r11, rdi
    r11 = v17495;

    // 0x18165cf94: mov r13, qword ptr [rbp - 0xa0]
    r13 = v15975;

    // 0x18165cf9b: mov rcx, r13
    rcx = v17610;

    // 0x18165cf9e: sub rcx, rdx
    rcx = v17612;

    // 0x18165cfa8: add rdx, rdi
    rdx = v17622;

    // 0x18165cfb2: imul rcx, r10
    rcx = v17614;

    // 0x18165cfbf: mov r15, rsi
    r15 = v17489;

    // 0x18165d00a: mov rdx, r11
    rdx = v17743;

    // 0x18165d015: mov rdi, rdx
    rdi = v17793;

    // 0x18165d031: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16692;

    // 0x18165d035: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16711;

    // 0x18165d048: mov r8, rdi
    r8 = v17871;

    // 0x18165d06c: mov rax, qword ptr [rbp - 0x68]
    rax = v15373;

    // 0x18165d085: mov r9, rsi
    r9 = v17859;

    // 0x18165d08f: mov rbx, rdx
    rbx = v17919;

    // 0x18165d0b5: mov r11, r9
    r11 = v18011;

    // 0x18165d0c3: mov r9, qword ptr [rbp - 0x30]
    r9 = v16533;

    // 0x18165d0cb: mov rcx, r13
    rcx = v17610;

    // 0x18165d0ce: sub rcx, rdi
    rcx = v18045;

    // 0x18165d0d8: add rdi, r10
    rdi = v18055;

    // 0x18165d0e2: mov r8, qword ptr [rbp - 0x50]
    r8 = v12225;

    // 0x18165d0e6: imul rcx, r8
    rcx = v18047;

    // 0x18165d15f: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12206;

    // 0x18165d17d: mov r12, r9
    r12 = v18039;

    // 0x18165d180: add r10, rcx
    r10 = v18055;

    // 0x18165d18a: sub r13, rcx
    r13 = v17610;

    // 0x18165d1b9: imul r13, r8
    r13 = v18318;

    // 0x18165d1c4: mov rax, qword ptr [rbp - 0x40]
    rax = v15470;

    // 0x18165d222: mov r9, qword ptr [rbp - 0x60]
    r9 = v17204;

    // 0x18165d226: mov rdi, r9
    rdi = v18546;

    // 0x18165d230: mov rcx, rdi
    rcx = v18557;

    // 0x18165d237: mov r8, rdi
    r8 = v18557;

    // 0x18165d254: mov rdi, r9
    rdi = v18546;

    // 0x18165d25e: mov rcx, rdi
    rcx = v18616;

    // 0x18165d265: mov rax, rdi
    rax = v18616;

    // 0x18165d26c: shr rax, cl
    rax = v18631;

    // 0x18165d286: mov rdi, rcx
    rdi = v18658;

    // 0x18165d289: mov r10, rcx
    r10 = v18658;

    // 0x18165d2ba: mov r8, r9
    r8 = v18546;

    // 0x18165d2bd: mov r11, r9
    r11 = v18546;

    // 0x18165d2c7: mov rcx, r8
    rcx = v18735;

    // 0x18165d2ce: mov r9, r8
    r9 = v18735;

    // 0x18165d2d5: shr r9, cl
    r9 = v18750;

    // 0x18165d30f: mov r8, r11
    r8 = v18726;

    // 0x18165d319: mov rcx, r8
    rcx = v18838;

    // 0x18165d320: mov r9, r8
    r9 = v18838;

    // 0x18165d354: mov r9, rdx
    r9 = v18922;

    // 0x18165d361: mov r8, r11
    r8 = v18726;

    // 0x18165d36b: mov rcx, r8
    rcx = v18937;

    // 0x18165d372: mov r11, r8
    r11 = v18937;

    // 0x18165d3b5: add rax, r8
    rax = v19023;

    // 0x18165d3bf: sub r8, rax
    r8 = v19019;

    // 0x18165d3cc: add r13, r8
    r13 = v19053;

    // 0x18165d3d3: mov rcx, r8
    rcx = v19045;

    // 0x18165d3d6: sub rcx, r13
    rcx = v19067;

    // 0x18165d3e3: add r10, rcx
    r10 = v19077;

    // 0x18165d3e9: mov r15, qword ptr [rbp - 0x50]
    r15 = v12225;

    // 0x18165d401: or rdx, rsi
    rdx = v19118;

    // 0x18165d408: imul r10, rdx
    r10 = v19079;

    // 0x18165d426: mov r12, qword ptr [rbp - 0x70]
    r12 = v15335;

    // 0x18165d42a: mov r9, r12
    r9 = v19173;

    // 0x18165d434: mov rcx, r9
    rcx = v19184;

    // 0x18165d43b: mov rsi, r9
    rsi = v19184;

    // 0x18165d452: mov r14, r12
    r14 = v19173;

    // 0x18165d45c: mov rcx, r14
    rcx = v19231;

    // 0x18165d463: mov r9, r14
    r9 = v19231;

    // 0x18165d485: mov r11, r12
    r11 = v19173;

    // 0x18165d48f: mov rcx, r11
    rcx = v19293;

    // 0x18165d496: mov r14, r11
    r14 = v19293;

    // 0x18165d4c4: mov r9, qword ptr [rbp - 0x98]
    r9 = v13074;

    // 0x18165d4d9: imul rbx, r9
    rbx = v19163;

    // 0x18165d4ee: mov r11, r12
    r11 = v19173;

    // 0x18165d4f8: mov rcx, r11
    rcx = v19404;

    // 0x18165d4ff: mov r14, r11
    r14 = v19404;

    // 0x18165d506: shr r14, cl
    r14 = v19419;

    // 0x18165d53b: mov rcx, r12
    rcx = v19486;

    // 0x18165d542: mov r14, r12
    r14 = v19486;

    // 0x18165d564: add r8, r14
    r8 = v19535;

    // 0x18165d567: sub r8, r13
    r8 = v19553;

    // 0x18165d57d: add rdi, qword ptr [rbp - 0x188]
    rdi = v12139;

    // 0x18165d584: add rdi, rax
    rdi = v19595;

    // 0x18165d587: add rdi, r13
    rdi = v19603;

    // 0x18165d5a8: add rax, rcx
    rax = v19637;

    // 0x18165d5b2: mov r12, qword ptr [rbp - 0x98]
    r12 = v19367;

    // 0x18165d5b9: or r12, r15
    r12 = v19679;

    // 0x18165d5c0: mov rcx, r12
    rcx = v19681;

    // 0x18165d5c3: mov r15, qword ptr [rbp - 0x68]
    r15 = v19091;

    // 0x18165d5d1: or rcx, qword ptr [rbp - 0x18]
    rcx = v19703;

    // 0x18165d5e3: mov rax, qword ptr [rbp - 0x120]
    rax = v12152;

    // 0x18165d5ea: imul rdx, rax
    rdx = t66;

    // 0x18165d5ee: imul rdx, rcx
    rdx = v19743;

    // 0x18165d5f2: add rdx, rax
    rdx = t67;

    // 0x18165d604: mov rdx, rax
    rdx = v19770;

    // 0x18165d63a: or rdi, rdx
    rdi = v19851;

    // 0x18165d64f: mov r12, qword ptr [rbp - 0x10]
    r12 = v18658;

    // 0x18165d653: mov r13, r12
    r13 = v19873;

    // 0x18165d66c: add rax, rdx
    rax = v19869;

    // 0x18165d68f: add rcx, r13
    rcx = v19926;

    // 0x18165d692: mov rdx, qword ptr [rbp - 0x30]
    rdx = v16533;

    // 0x18165d696: or rdx, qword ptr [rbp - 0x48]
    rdx = v18966;

    // 0x18165d6a2: add rax, rcx
    rax = v19889;

    // 0x18165d6ab: mov r10, qword ptr [rbp - 0x70]
    r10 = v15335;

    // 0x18165d6ce: mov r14, r10
    r14 = v19976;

    // 0x18165d6e4: mov r9, qword ptr [rbp - 0xf8]
    r9 = v16325;

    // 0x18165d6eb: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v16750;

    // 0x18165d6f2: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v16769;

    // 0x18165d703: mov r10, r9
    r10 = v20078;

    // 0x18165d70a: or rsi, r10
    rsi = v20018;

    // 0x18165d74b: add rsi, rdx
    rsi = v20183;

    // 0x18165d74e: add r13, rdi
    r13 = v19897;

    // 0x18165d754: sub rsi, rcx
    rsi = v20206;

    // 0x18165d757: imul rsi, r15
    rsi = v20214;

    // 0x18165d75e: mov rdi, qword ptr [rbp - 0x170]
    rdi = v13105;

    // 0x18165d797: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16809;

    // 0x18165d79e: mov r9, qword ptr [rbp - 0x208]
    r9 = v16828;

    // 0x18165d7b6: mov r9, r8
    r9 = v20342;

    // 0x18165d7bd: or rdi, r9
    rdi = v20286;

    // 0x18165d7c0: mov r11, qword ptr [rbp - 0x110]
    r11 = v13151;

    // 0x18165d7e8: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v17048;

    // 0x18165d7ef: mov r8, qword ptr [rbp - 0x20]
    r8 = v17224;

    // 0x18165d7fe: mov r8, qword ptr [rbp - 0xf0]
    r8 = v16883;

    // 0x18165d805: mov r9, qword ptr [rbp - 0xe8]
    r9 = v16902;

    // 0x18165d81c: add rdi, rdx
    rdi = v20469;

    // 0x18165d822: add r13, qword ptr [rbp - 0xc8]
    r13 = t68;

    // 0x18165d829: sub rdi, rcx
    rdi = v20484;

    // 0x18165d82c: sub r13, rcx
    r13 = v20492;

    // 0x18165d832: sub r13, rsi
    r13 = t69;

    // 0x18165d83a: add rax, rdi
    rax = v20226;

    // 0x18165d83d: sub r13, rdi
    r13 = v20524;

    // 0x18165d840: mov rsi, qword ptr [rbp - 0x58]
    rsi = v19681;

    // 0x18165d844: imul r13, rsi
    r13 = v20544;

    // 0x18165d848: add r13, rax
    r13 = t70;

    // 0x18165d85c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12191;

    // 0x18165d863: imul rax, rcx
    rax = t71;

    // 0x18165d867: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12759;

    // 0x18165d86e: lea rdi, [rdx + rcx]
    rdi = t72;

    // 0x18165d87b: or rcx, qword ptr [rbp - 0x40]
    rcx = v20598;

    // 0x18165d886: imul rdi, rcx
    rdi = v20587;

    // 0x18165d88a: add rax, rdx
    rax = t73;

    // 0x18165d88d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15341;

    // 0x18165d897: sub rcx, rdi
    rcx = t74;

    // 0x18165d89a: imul rcx, qword ptr [rbp - 0x28]
    rcx = v20640;

    // 0x18165d89f: sub rax, rdi
    rax = t75;

    // 0x18165d8a2: sub rax, rcx
    rax = t76;

    // 0x18165d8a5: add rdi, qword ptr [rbp - 0x50]
    rdi = t77;

    // 0x18165d8a9: add rdi, rcx
    rdi = t78;

    // 0x18165d8ac: imul rax, rsi
    rax = v20660;

    // 0x18165d8b0: add rdi, rax
    rdi = t79;

    // 0x18165d8ba: mov r10, qword ptr [rbp - 0xb8]
    r10 = v16089;

    // 0x18165d8c1: mov r11, qword ptr [rbp - 0xd8]
    r11 = v16144;

    // 0x18165d8d3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v17489;

    // 0x18165d8d7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17204;

    // 0x18165d8e2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v17495;

    // 0x18165d8e6: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v17859;

    // 0x18165d8f3: mov rax, rsi
    rax = v20726;

    // 0x18165d907: mov r9, rax
    r9 = v20758;

    // 0x18165d912: mov rcx, r8
    rcx = v20776;

    // 0x18165d921: mov r13, rsi
    r13 = v20768;

    // 0x18165d92b: mov r9, r13
    r9 = v20838;

    // 0x18165d92e: sub r9, r8
    r9 = v20848;

    // 0x18165d941: lea rdx, [r9 + rcx*2]
    rdx = v20876;

    // 0x18165d945: mov rcx, r11
    rcx = v20709;

    // 0x18165d951: sub rsi, r8
    rsi = v20912;

    // 0x18165d954: mov r8, rsi
    r8 = v20920;

    // 0x18165d960: mov r15, r8
    r15 = v20930;

    // 0x18165d966: add r8, r8
    r8 = v20956;

    // 0x18165d970: sub rcx, r8
    rcx = v20946;

    // 0x18165d980: mov rax, qword ptr [rbp - 0x1a8]
    rax = v17919;

    // 0x18165d991: sub rdi, r8
    rdi = v21022;

    // 0x18165d994: mov rbx, rdi
    rbx = v21030;

    // 0x18165d9a0: mov r12, qword ptr [rbp - 0x100]
    r12 = v17178;

    // 0x18165d9b0: sub rax, r8
    rax = v21078;

    // 0x18165d9b3: mov r11, rdi
    r11 = v21030;

    // 0x18165d9bf: add rbx, rbx
    rbx = v21059;

    // 0x18165d9c2: sub rax, rbx
    rax = v21104;

    // 0x18165d9c5: mov r9, rdi
    r9 = v21112;

    // 0x18165d9c8: sub r9, rbx
    r9 = v21136;

    // 0x18165d9d4: mov r10, rax
    r10 = v21128;

    // 0x18165d9ee: mov r14, r12
    r14 = v21192;

    // 0x18165d9f4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19907;

    // 0x18165d9f8: sub rcx, qword ptr [rbp - 0x178]
    rcx = t80;

    // 0x18165da0b: mov rdx, rsi
    rdx = v20920;

    // 0x18165da2f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21040;

    // 0x18165da43: mov r8, rax
    r8 = v21165;

    // 0x18165da9d: mov rdx, r14
    rdx = v21342;

    // 0x18165daab: mov r8, qword ptr [rbp - 0x248]
    r8 = v17442;

    // 0x18165dab2: mov r10, qword ptr [rbp - 0x230]
    r10 = v17588;

    // 0x18165dac3: mov r11, qword ptr [rbp - 0xf0]
    r11 = v20776;

    // 0x18165dad4: mov r10, qword ptr [rbp - 0x260]
    r10 = v17260;

    // 0x18165dadb: mov r15, qword ptr [rbp - 0x258]
    r15 = v17279;

    // 0x18165daf7: mov r8, qword ptr [rbp - 0x228]
    r8 = v17812;

    // 0x18165dafe: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v18021;

    // 0x18165db26: mov rcx, qword ptr [rbp - 0x240]
    rcx = v17624;

    // 0x18165db2d: mov r9, qword ptr [rbp - 0x238]
    r9 = v17643;

    // 0x18165db46: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v18206;

    // 0x18165db4d: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v18356;

    // 0x18165db5f: mov r8, qword ptr [rbp - 0x218]
    r8 = v18057;

    // 0x18165db66: mov r9, qword ptr [rbp - 0x210]
    r9 = v18078;

    // 0x18165db8b: or rax, r12
    rax = v21620;

    // 0x18165dba6: mov rdi, qword ptr [rbp - 0x178]
    rdi = v12281;

    // 0x18165dbad: and rsi, rdi
    rsi = t81;

    // 0x18165dbb0: or rsi, r12
    rsi = t82;

    // 0x18165dbbd: imul rax, rsi
    rax = t83;

    // 0x18165dbc1: mov rdx, qword ptr [rbp - 0x280]
    rdx = v14556;

    // 0x18165dbc8: mov rsi, qword ptr [rbp - 0x138]
    rsi = v14606;

    // 0x18165dbd7: mov r14, qword ptr [rbp - 0x100]
    r14 = v21220;

    // 0x18165dbde: lea rdx, [r14 + rdi]
    rdx = v21765;

    // 0x18165dbe2: sub rcx, rdx
    rcx = t84;

    // 0x18165dbea: add rdx, rcx
    rdx = v21803;

    // 0x18165dbed: sub rax, rdx
    rax = t85;

    // 0x18165dbf0: mov r8, qword ptr [rbp - 0x30]
    r8 = v16533;

    // 0x18165dc07: mov rsi, qword ptr [rbp - 0x278]
    rsi = v14699;

    // 0x18165dc11: mov r10, qword ptr [rbp - 0x200]
    r10 = v18299;

    // 0x18165dc18: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v18337;

    // 0x18165dc1f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v18374;

    // 0x18165dc30: or r9, rsi
    r9 = v21841;

    // 0x18165dc58: or r9, rsi
    r9 = v21924;

    // 0x18165dc5b: mov rsi, qword ptr [rbp - 0x288]
    rsi = v14759;

    // 0x18165dc66: mov rdi, qword ptr [rbp - 0x118]
    rdi = v14663;

    // 0x18165dc6d: or rdi, rsi
    rdi = v21956;

    // 0x18165dc85: sub rsi, rdx
    rsi = t86;

    // 0x18165dc88: add rsi, rdi
    rsi = v21983;

    // 0x18165dc8b: add rcx, r14
    rcx = v21801;

    // 0x18165dc8e: mov rdi, r9
    rdi = v21940;

    // 0x18165dc91: sub rdi, rdx
    rdi = t87;

    // 0x18165dc94: sub rdi, rax
    rdi = v22009;

    // 0x18165dc97: sub rsi, rax
    rsi = v21991;

    // 0x18165dc9a: add rcx, rax
    rcx = v21835;

    // 0x18165dc9d: add rax, rdx
    rax = v21817;

    // 0x18165dca0: imul rdi, qword ptr [rbp - 0x68]
    rdi = v22017;

    // 0x18165dca5: sub rsi, rdi
    rsi = t88;

    // 0x18165dca8: add rcx, rdi
    rcx = v22049;

    // 0x18165dcab: add rax, rdi
    rax = t89;

    // 0x18165dcae: mov r12, qword ptr [rbp - 0x18]
    r12 = v19118;

    // 0x18165dcb2: imul rsi, r12
    rsi = v22053;

    // 0x18165dcb6: add rcx, rsi
    rcx = t90;

    // 0x18165dcb9: add rax, rsi
    rax = t91;

    // 0x18165dcbc: neg rcx
    rcx = t92;

    // 0x18165dcbf: imul rcx, qword ptr [rbp - 0x58]
    rcx = v22099;

    // 0x18165dcc4: add rax, rcx
    rax = t93;

    // 0x18165dcc7: mov rdx, qword ptr [rbp - 0x148]
    rdx = v12309;

    // 0x18165dcce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15341;

    // 0x18165dcd8: imul rdx, qword ptr [rbp - 0x78]
    rdx = v22123;

    // 0x18165dce7: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v18909;

    // 0x18165dcf5: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v18798;

    // 0x18165dd03: or rcx, rdx
    rcx = v22165;

    // 0x18165dd06: mov rdx, rcx
    rdx = v22172;

    // 0x18165dd09: mov rcx, r8
    rcx = v21833;

    // 0x18165dd0c: or rcx, r12
    rcx = v22077;

    // 0x18165dd0f: or rcx, rdx
    rcx = v22183;

    // 0x18165dd1c: imul rsi, rcx
    rsi = v22197;

    // 0x18165dd2d: imul rdx, qword ptr [rbp - 0x2b0]
    rdx = v12322;

    // 0x18165dd43: mov r11, qword ptr [rbp - 0x270]
    r11 = v15632;

    // 0x18165dd4e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18658;

    // 0x18165dd52: mov rdi, rbx
    rdi = v22227;

    // 0x18165dd6b: add rsi, r8
    rsi = v22223;

    // 0x18165dd76: add rdi, r11
    rdi = v22251;

    // 0x18165dd79: mov r15, qword ptr [rbp - 0x150]
    r15 = v12335;

    // 0x18165dd80: add r15, rdi
    r15 = v22267;

    // 0x18165dd83: mov r13, qword ptr [rbp - 0xa8]
    r13 = v12206;

    // 0x18165dd93: mov r8, qword ptr [rbp - 0x70]
    r8 = v15335;

    // 0x18165dd9a: add r8, rdi
    r8 = v22298;

    // 0x18165dd9d: mov r10, qword ptr [rbp - 0x170]
    r10 = v13105;

    // 0x18165dda7: add r10, rdi
    r10 = v22315;

    // 0x18165ddaa: mov r11, qword ptr [rbp - 0x40]
    r11 = v19944;

    // 0x18165ddae: mov rcx, r11
    rcx = v22330;

    // 0x18165ddb5: sub r8, rcx
    r8 = v22305;

    // 0x18165ddb8: mov r14, qword ptr [rbp - 0x68]
    r14 = v19091;

    // 0x18165ddbc: imul r8, r14
    r8 = v22338;

    // 0x18165ddc0: sub r10, rcx
    r10 = v22322;

    // 0x18165ddc3: add rcx, r8
    rcx = v22348;

    // 0x18165ddc9: add rsi, rcx
    rsi = v22360;

    // 0x18165ddcc: mov rdi, r15
    rdi = v22269;

    // 0x18165ddcf: sub rdi, rcx
    rdi = t94;

    // 0x18165ddd6: add rsi, r10
    rsi = v22376;

    // 0x18165ddd9: sub rdi, r10
    rdi = v22386;

    // 0x18165dddc: mov r12, qword ptr [rbp - 0x58]
    r12 = v19681;

    // 0x18165dde0: imul rdi, r12
    rdi = v22406;

    // 0x18165dde4: add rdi, rsi
    rdi = t95;

    // 0x18165ddee: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v12778;

    // 0x18165ddf5: mov r15, qword ptr [rbp - 0xf8]
    r15 = v20600;

    // 0x18165ddfc: imul r15, r8
    r15 = v22439;

    // 0x18165de00: mov rcx, qword ptr [rbp - 0x298]
    rcx = v12406;

    // 0x18165de07: mov r10, qword ptr [rbp - 0x168]
    r10 = v12204;

    // 0x18165de11: mov rdi, qword ptr [rbp - 0x180]
    rdi = v12739;

    // 0x18165de1b: sub rcx, r15
    rcx = t96;

    // 0x18165de1e: mov rsi, rcx
    rsi = v22469;

    // 0x18165de2b: add rcx, rsi
    rcx = t97;

    // 0x18165de3c: add rdi, r15
    rdi = t98;

    // 0x18165de3f: sub rsi, rdi
    rsi = t99;

    // 0x18165de42: imul rcx, qword ptr [rbp - 0x28]
    rcx = v22481;

    // 0x18165de47: sub rsi, rcx
    rsi = t100;

    // 0x18165de54: add rdi, rsi
    rdi = t101;

    // 0x18165de57: mov rsi, r8
    rsi = v22439;

    // 0x18165de5d: sub rsi, rcx
    rsi = t102;

    // 0x18165de60: mov r10, qword ptr [rbp - 0x50]
    r10 = v19907;

    // 0x18165de64: add r15, r10
    r15 = t103;

    // 0x18165de67: add r15, rcx
    r15 = t104;

    // 0x18165de6a: imul rdi, qword ptr [rbp - 0x98]
    rdi = v22525;

    // 0x18165de72: sub rsi, rdi
    rsi = t105;

    // 0x18165de75: add r15, rdi
    r15 = t106;

    // 0x18165de80: add r15, rsi
    r15 = v22581;

    // 0x18165de90: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v12348;

    // 0x18165deb4: mov r13, qword ptr [rbp - 0x78]
    r13 = v19721;

    // 0x18165deb8: imul rdi, r13
    rdi = v22622;

    // 0x18165dec9: mov rdi, qword ptr [rbp - 0x140]
    rdi = v12361;

    // 0x18165ded0: imul rsi, rdi
    rsi = t107;

    // 0x18165ded4: imul rsi, r13
    rsi = v22658;

    // 0x18165ded8: add rsi, rdi
    rsi = t108;

    // 0x18165dedb: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v12374;

    // 0x18165dee2: sub r10, rdi
    r10 = v22551;

    // 0x18165dee5: mov r8, r11
    r8 = v22330;

    // 0x18165dee8: or r8, rbx
    r8 = v22227;

    // 0x18165deef: add rdi, r8
    rdi = v22693;

    // 0x18165def2: mov r10, r8
    r10 = v22693;

    // 0x18165def5: sub r9, rdi
    r9 = v21940;

    // 0x18165def8: imul r9, r14
    r9 = v22707;

    // 0x18165defc: mov r8, qword ptr [rbp - 0x290]
    r8 = v12402;

    // 0x18165df03: sub r8, rdi
    r8 = v22719;

    // 0x18165df09: imul r8, qword ptr [rbp - 0x18]
    r8 = v22729;

    // 0x18165df0e: add rdi, r9
    rdi = v22715;

    // 0x18165df11: add r9, r10
    r9 = v22715;

    // 0x18165df21: add r9, rdi
    r9 = v22757;

    // 0x18165df24: mov rdi, qword ptr [rbp - 0x268]
    rdi = v16419;

    // 0x18165df2e: mov r14, qword ptr [rbp - 0x108]
    r14 = v20711;

    // 0x18165df35: mov r10, r14
    r10 = v22803;

    // 0x18165df4f: mov rdi, r11
    rdi = v22832;

    // 0x18165df52: sub rdi, r8
    rdi = v22834;

    // 0x18165df75: mov r12, qword ptr [rbp - 0x2a0]
    r12 = v11791;

    // 0x18165df7c: mov r10, qword ptr [rbp - 0x90]
    r10 = v19660;

    // 0x18165df87: mov r10, qword ptr [rbp - 0x120]
    r10 = v19751;

    // 0x18165df93: mov r10, qword ptr [rbp - 0x110]
    r10 = v20558;

    // 0x18165df9f: mov r10, qword ptr [rbp - 0x130]
    r10 = v20688;

    // 0x18165dfb3: mov rax, qword ptr [rbp - 0x148]
    rax = v22135;

    // 0x18165dfca: mov rax, qword ptr [rbp - 0x150]
    rax = v22420;

    // 0x18165e00d: or rdi, r8
    rdi = v23058;

    // 0x18165e02c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15335;

    // 0x18165e033: mov r14, qword ptr [rbp - 0x48]
    r14 = v18966;

    // 0x18165e03b: add rdx, rax
    rdx = v23091;

    // 0x18165e03e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v15444;

    // 0x18165e045: sub rsi, rax
    rsi = v23115;

    // 0x18165e04b: add rsi, qword ptr [rbp - 0x2c8]
    rsi = v23117;

    // 0x18165e052: mov r11, qword ptr [rbp - 0x30]
    r11 = v16533;

    // 0x18165e05a: add rdx, rcx
    rdx = v23107;

    // 0x18165e05d: sub rsi, rcx
    rsi = v23133;

    // 0x18165e060: imul rsi, r13
    rsi = v23155;

    // 0x18165e080: mov r10, qword ptr [rbp - 0x2d0]
    r10 = v12178;

    // 0x18165e087: mov rcx, r10
    rcx = v23195;

    // 0x18165e08a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v12139;

    // 0x18165e0a4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18658;

    // 0x18165e0ac: mov rcx, qword ptr [rbp - 0x250]
    rcx = v18995;

    // 0x18165e0b3: sub rcx, rdx
    rcx = v23233;

    // 0x18165e0c7: add rax, rdx
    rax = v23229;

    // 0x18165e0ca: mov rcx, rsi
    rcx = v23199;

    // 0x18165e0cd: mov r9, rsi
    r9 = v23199;

    // 0x18165e0dd: sub rdx, rax
    rdx = v23277;

    // 0x18165e0e4: mov rsi, rcx
    rsi = v23269;

    // 0x18165e0e7: sub rsi, rax
    rsi = v23291;

    // 0x18165e0ea: sub rsi, rdx
    rsi = v23293;

    // 0x18165e0fa: mov r15, qword ptr [rbp - 0x98]
    r15 = v19367;

    // 0x18165e101: imul rdi, r15
    rdi = v23311;

    // 0x18165e115: add rax, r9
    rax = v23267;

    // 0x18165e118: add rax, rdx
    rax = v23343;

    // 0x18165e12b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v19517;

    // 0x18165e136: add rdx, r8
    rdx = v23369;

    // 0x18165e141: mov rdx, r10
    rdx = v23195;

    // 0x18165e154: mov rcx, qword ptr [rbp - 0x220]
    rcx = v19535;

    // 0x18165e15e: imul rax, r15
    rax = v23414;

    // 0x18165e162: mov r8, r15
    r8 = v23319;

    // 0x18165e168: mov rdi, rcx
    rdi = v23438;

    // 0x18165e186: add r10, rdx
    r10 = v23402;

    // 0x18165e19c: mov r15, rsi
    r15 = v23377;

    // 0x18165e1a3: add rdx, rcx
    rdx = v23490;

    // 0x18165e1f5: add rax, rdi
    rax = v23573;

    // 0x18165e1fc: sub rdi, rax
    rdi = v23569;

    // 0x18165e209: add rcx, rdi
    rcx = v23595;

    // 0x18165e210: sub rdi, rcx
    rdi = v23587;

    // 0x18165e21d: add rdx, rdi
    rdx = v23617;

    // 0x18165e220: imul rdx, qword ptr [rbp - 0x28]
    rdx = v23619;

    // 0x18165e235: imul rsi, r8
    rsi = v23641;

    // 0x18165e23c: mov r8, rdi
    r8 = v23653;

    // 0x18165e250: mov r8, r10
    r8 = v23464;

    // 0x18165e253: add r8, rax
    r8 = v23677;

    // 0x18165e256: add r8, rcx
    r8 = v23679;

    // 0x18165e25f: add r8, rdi
    r8 = v23703;

    // 0x18165e27d: pop rbp
    rbp = v12112;

    // 0x180543275: mov rbp, rsp
    rbp = v23750;

    // 0x180543278: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x18054327f: mov r10, r12
    r10 = v22902;

    // 0x180543282: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x180543298: mov rax, r14
    rax = v23774;

    // 0x18054329b: and rax, rsi
    rax = t109;

    // 0x18054329e: lea rcx, [r14 + 0x1c]
    rcx = t110;

    // 0x1805432a2: and rcx, rsi
    rcx = t111;

    // 0x1805432a5: shr r14, 0x27
    r14 = t112;

    // 0x1805432ac: mov eax, r14d
    rax = t113;

    // 0x1805432af: adc eax, 0
    rax = t114;

    // 0x1805432b2: mov r12, qword ptr [r12 + 0x1b0]
    r12 = v23538;

    // 0x1805432ba: shl rax, 0x27
    rax = t115;

    // 0x1805432be: or rax, rcx
    rax = t116;

    // 0x1805432ed: seta sil
    rsi = 0x0;

    // 0x1805432f1: mov rcx, qword ptr [r10 + 0x170]
    rcx = v22785;

    // 0x18054332a: mov r13, rdx
    r13 = v23977;

    // 0x18054334b: mov r11, rdx
    r11 = v24003;

    // 0x180543358: imul r15, rcx
    r15 = 0x0;

    // 0x18054335c: movabs rdi, 0x23a95b15d6a76eb7
    rdi = 0x23a95b15d6a76eb7;

    // 0x180543366: mov r8, r15
    r8 = v24015;

    // 0x180543369: xor r8, rdi
    r8 = v24019;

    // 0x18054336c: imul r8, rdi
    r8 = 0x2bc89ea196a3c6d1;

    // 0x180543370: mov rcx, r8
    rcx = v24030;

    // 0x180543373: shr rcx, 0x3c
    rcx = 0x2;

    // 0x180543377: mov rax, r8
    rax = v24030;

    // 0x18054337e: shr rax, cl
    rax = 0xaf227a8;

    // 0x180543381: movabs rdx, 0x2a4755a5dcc94d77
    rdx = 0x2a4755a5dcc94d77;

    // 0x18054338b: mov r9, r15
    r9 = v24015;

    // 0x18054338e: xor r9, rdx
    r9 = v24059;

    // 0x1803c727c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7281;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t117;
    *(uint8_t*)0x7fff001fee4e = t118;
    *(uint8_t*)0x7fff001fee4d = t119;
    *(uint8_t*)0x7fff001fee4c = t120;
    *(uint8_t*)0x7fff001fee4b = t121;
    *(uint8_t*)0x7fff001fee4a = t122;
    *(uint8_t*)0x7fff001fee49 = t123;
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
    *(uint8_t*)0x7fff001fee7f = t124;
    *(uint8_t*)0x7fff001fee7e = t125;
    *(uint8_t*)0x7fff001fee7d = t126;
    *(uint8_t*)0x7fff001fee7c = t127;
    *(uint8_t*)0x7fff001fee7b = t128;
    *(uint8_t*)0x7fff001fee7a = t129;
    *(uint8_t*)0x7fff001fee79 = t130;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001feebf = t138;
    *(uint8_t*)0x7fff001feebe = t139;
    *(uint8_t*)0x7fff001feebd = t140;
    *(uint8_t*)0x7fff001feebc = t141;
    *(uint8_t*)0x7fff001feebb = t142;
    *(uint8_t*)0x7fff001feeba = t143;
    *(uint8_t*)0x7fff001feeb9 = t144;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t145;
    *(uint8_t*)0x7fff001feec6 = t146;
    *(uint8_t*)0x7fff001feec5 = t147;
    *(uint8_t*)0x7fff001feec4 = t148;
    *(uint8_t*)0x7fff001feec3 = t149;
    *(uint8_t*)0x7fff001feec2 = t150;
    *(uint8_t*)0x7fff001feec1 = t151;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t152;
    *(uint8_t*)0x7fff001feee6 = t153;
    *(uint8_t*)0x7fff001feee5 = t154;
    *(uint8_t*)0x7fff001feee4 = t155;
    *(uint8_t*)0x7fff001feee3 = t156;
    *(uint8_t*)0x7fff001feee2 = t157;
    *(uint8_t*)0x7fff001feee1 = t158;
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
    *(uint8_t*)0x7fff001feeff = t159;
    *(uint8_t*)0x7fff001feefe = t160;
    *(uint8_t*)0x7fff001feefd = t161;
    *(uint8_t*)0x7fff001feefc = t162;
    *(uint8_t*)0x7fff001feefb = t163;
    *(uint8_t*)0x7fff001feefa = t164;
    *(uint8_t*)0x7fff001feef9 = t165;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t166;
    *(uint8_t*)0x7fff001fef0e = t167;
    *(uint8_t*)0x7fff001fef0d = t168;
    *(uint8_t*)0x7fff001fef0c = t169;
    *(uint8_t*)0x7fff001fef0b = t170;
    *(uint8_t*)0x7fff001fef0a = t171;
    *(uint8_t*)0x7fff001fef09 = t172;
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
    *(uint8_t*)0x7fff001fef37 = t173;
    *(uint8_t*)0x7fff001fef36 = t174;
    *(uint8_t*)0x7fff001fef35 = t175;
    *(uint8_t*)0x7fff001fef34 = t176;
    *(uint8_t*)0x7fff001fef33 = t177;
    *(uint8_t*)0x7fff001fef32 = t178;
    *(uint8_t*)0x7fff001fef31 = t179;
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
    *(uint8_t*)0x7fff001fef67 = t180;
    *(uint8_t*)0x7fff001fef66 = t181;
    *(uint8_t*)0x7fff001fef65 = t182;
    *(uint8_t*)0x7fff001fef64 = t183;
    *(uint8_t*)0x7fff001fef63 = t184;
    *(uint8_t*)0x7fff001fef62 = t185;
    *(uint8_t*)0x7fff001fef61 = t186;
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
    *(uint8_t*)0x7fff001fef7f = t187;
    *(uint8_t*)0x7fff001fef7e = t188;
    *(uint8_t*)0x7fff001fef7d = t189;
    *(uint8_t*)0x7fff001fef7c = t190;
    *(uint8_t*)0x7fff001fef7b = t191;
    *(uint8_t*)0x7fff001fef7a = t192;
    *(uint8_t*)0x7fff001fef79 = t193;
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
    *(uint8_t*)0x7fff001fefbf = t194;
    *(uint8_t*)0x7fff001fefbe = t195;
    *(uint8_t*)0x7fff001fefbd = t196;
    *(uint8_t*)0x7fff001fefbc = t197;
    *(uint8_t*)0x7fff001fefbb = t198;
    *(uint8_t*)0x7fff001fefba = t199;
    *(uint8_t*)0x7fff001fefb9 = t200;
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

    // 0x1803c728b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f0547d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f0548e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eefe9e: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eefea9: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180eefec4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed35b150a8aacb63;

    // 0x180eefeca: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v2822;

    // 0x180eefedd: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed35b150a8aacb64;

    // 0x180eefee0: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2803;

    // 0x180eeff01: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1ff000;

    // 0x180eeff1d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0xfffe;

    // 0x180eeff22: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180eeff3f: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180eeffa1: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3022;

    // 0x180eeffef: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v3173;

    // 0x180ef0004: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v3203;

    // 0x180ef0012: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3223;

    // 0x180ef0030: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef0044: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef007f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3061;

    // 0x180ef008d: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2865;

    // 0x180ef0095: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3399;

    // 0x180ef00b5: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef00bf: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v2904;

    // 0x180ef00d0: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef00dc: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v2966;

    // 0x180ef00f7: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3244;

    // 0x180ef011c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3599;

    // 0x180ef0139: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef014d: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0184: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t201;
    *(uint8_t*)0x7fff001fed86 = t202;
    *(uint8_t*)0x7fff001fed85 = t203;
    *(uint8_t*)0x7fff001fed84 = t204;
    *(uint8_t*)0x7fff001fed83 = t205;
    *(uint8_t*)0x7fff001fed82 = t206;
    *(uint8_t*)0x7fff001fed81 = t207;
    *(uint64_t*)0x7fff001fed80 = v3721;

    // 0x180ef018f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t208;
    *(uint8_t*)0x7fff001feca6 = t209;
    *(uint8_t*)0x7fff001feca5 = t210;
    *(uint8_t*)0x7fff001feca4 = t211;
    *(uint8_t*)0x7fff001feca3 = t212;
    *(uint8_t*)0x7fff001feca2 = t213;
    *(uint8_t*)0x7fff001feca1 = t214;
    *(uint64_t*)0x7fff001feca0 = v3734;

    // 0x180ef019a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3747;

    // 0x180ef01a5: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t215;
    *(uint8_t*)0x7fff001fec9e = t216;
    *(uint8_t*)0x7fff001fec9d = t217;
    *(uint8_t*)0x7fff001fec9c = t218;
    *(uint8_t*)0x7fff001fec9b = t219;
    *(uint8_t*)0x7fff001fec9a = t220;
    *(uint8_t*)0x7fff001fec99 = t221;
    *(uint64_t*)0x7fff001fec98 = v3760;

    // 0x180ef01b3: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t222;
    *(uint8_t*)0x7fff001fec96 = t223;
    *(uint8_t*)0x7fff001fec95 = t224;
    *(uint8_t*)0x7fff001fec94 = t225;
    *(uint8_t*)0x7fff001fec93 = t226;
    *(uint8_t*)0x7fff001fec92 = t227;
    *(uint8_t*)0x7fff001fec91 = t228;
    *(uint64_t*)0x7fff001fec90 = v3773;

    // 0x180ef01c1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t229;
    *(uint8_t*)0x7fff001fec8e = t230;
    *(uint8_t*)0x7fff001fec8d = t231;
    *(uint8_t*)0x7fff001fec8c = t232;
    *(uint8_t*)0x7fff001fec8b = t233;
    *(uint8_t*)0x7fff001fec8a = t234;
    *(uint8_t*)0x7fff001fec89 = t235;
    *(uint64_t*)0x7fff001fec88 = v3786;

    // 0x180ef01cf: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t236;
    *(uint8_t*)0x7fff001fec6e = t237;
    *(uint8_t*)0x7fff001fec6d = t238;
    *(uint8_t*)0x7fff001fec6c = t239;
    *(uint8_t*)0x7fff001fec6b = t240;
    *(uint8_t*)0x7fff001fec6a = t241;
    *(uint8_t*)0x7fff001fec69 = t242;
    *(uint64_t*)0x7fff001fec68 = v3799;

    // 0x180ef01dd: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v3812;

    // 0x180ef01eb: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t243;
    *(uint8_t*)0x7fff001fec5e = t244;
    *(uint8_t*)0x7fff001fec5d = t245;
    *(uint8_t*)0x7fff001fec5c = t246;
    *(uint8_t*)0x7fff001fec5b = t247;
    *(uint8_t*)0x7fff001fec5a = t248;
    *(uint8_t*)0x7fff001fec59 = t249;
    *(uint64_t*)0x7fff001fec58 = v3825;

    // 0x180ef01f9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t250;
    *(uint8_t*)0x7fff001fedd6 = t251;
    *(uint8_t*)0x7fff001fedd5 = t252;
    *(uint8_t*)0x7fff001fedd4 = t253;
    *(uint8_t*)0x7fff001fedd3 = t254;
    *(uint8_t*)0x7fff001fedd2 = t255;
    *(uint8_t*)0x7fff001fedd1 = t256;
    *(uint64_t*)0x7fff001fedd0 = v3838;

    // 0x180ef0204: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t257;
    *(uint8_t*)0x7fff001fec56 = t258;
    *(uint8_t*)0x7fff001fec55 = t259;
    *(uint8_t*)0x7fff001fec54 = t260;
    *(uint8_t*)0x7fff001fec53 = t261;
    *(uint8_t*)0x7fff001fec52 = t262;
    *(uint8_t*)0x7fff001fec51 = t263;
    *(uint64_t*)0x7fff001fec50 = v3851;

    // 0x180ef029c: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v4021;

    // 0x180ef02ad: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v3914;

    // 0x180ef02d9: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4003;

    // 0x180ef02f2: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v4130;

    // 0x180ef033c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0342: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v4234;

    // 0x180ef0353: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4251;

    // 0x180ef0370: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v4294;

    // 0x180ef0385: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef039f: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef03fc: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x230;

    // 0x180ef0412: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef044e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x220;

    // 0x180ef0461: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef046e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v4651;

    // 0x180ef04b8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4567;

    // 0x180ef04d5: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef04e9: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0563: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4934;

    // 0x180ef063e: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5187;

    // 0x180ef066b: movups xmmword ptr [rdx + rax], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x180ef067f: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5309;

    // 0x180ef0690: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5331;

    // 0x180ef06ab: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4678;

    // 0x180ef06b4: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef06b8: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180ef06ce: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180ef06d4: cmp eax, esi
    *(bytes<0>*)<sym> = 0x10;

    // 0x180ef06e1: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef06f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef071c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5599;

    // 0x180ef074e: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x7fffb669;

    // 0x180ef0760: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5665;

    // 0x180ef0774: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8033571f;

    // 0x180ef0784: mov qword ptr [r14 + r8], rcx
    *(uint64_t*)0x7fff001fedb0 = v5719;

    // 0x180ef07a1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5759;

    // 0x180ef07a5: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ef0804: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t264;

    // 0x180ef080c: and eax, ecx
    *(bytes<0>*)<sym> = t265;

    // 0x180ef081a: cmp eax, 8
    *(bytes<0>*)<sym> = t266;

    // 0x180ef0821: add ecx, esi
    *(bytes<0>*)<sym> = t267;

    // 0x180ef0831: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t268;

    // 0x180ef0840: movzx ecx, sil
    *(bytes<0>*)<sym> = t269;
    *(bytes<0>*)<sym> = t270;

    // 0x180ef0878: mov dword ptr [rbp - 0x134], edx
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x180ef0891: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6077;

    // 0x180ef0899: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v6121;

    // 0x180ef08a2: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef08c2: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef08cd: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0a02: cmp eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0xfff;

    // 0x180ef0a12: cmp r12d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0a2d: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6634;

    // 0x180ef0a34: cmp esi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0a41: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v6662;

    // 0x180ef0a4d: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0a73: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6768;

    // 0x180ef0a9a: cmp edi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1b0;

    // 0x180ef0ab5: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0af7: cmp r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x80335727;

    // 0x180ef0b10: cmp esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180ef0b4f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7060;

    // 0x180ef0b5f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7079;

    // 0x180ef0b79: cmp eax, 0x60
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef0b90: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0bca: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7225;

    // 0x180ef0be0: cmp eax, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef0bf4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0c33: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef0c4b: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0c80: mov qword ptr [rbp - 0x150], r14
    *(uint64_t*)0x7fff001fece0 = v7502;

    // 0x180ef0c99: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v7533;

    // 0x180ef0caa: cmp eax, 0x50
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef0cc1: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef0cff: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v7679;

    // 0x180ef0d2a: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180ef0d33: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0d44: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v7806;

    // 0x180ef0d8a: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0xe0;

    // 0x180ef0d9e: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef0dd8: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180ef0df2: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x180ef0e39: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v8155;

    // 0x180ef0ea0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8264;

    // 0x180ef0ee6: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8339;

    // 0x180ef0f26: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v8417;

    // 0x180ef0f7e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8522;

    // 0x180ef0fb1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8575;

    // 0x180ef0fc9: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v8607;

    // 0x180ef10de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1b4f1a4add50db0a;

    // 0x180ef10f0: mov qword ptr [rcx + rdx], r12
    *(uint64_t*)0x7fff001fedb0 = v8950;

    // 0x180ef1137: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v9034;

    // 0x180ef1161: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v8976;

    // 0x180ef119d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9181;

    // 0x180ef11a4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9198;

    // 0x180ef11ba: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v9230;

    // 0x180ef11c7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9250;

    // 0x180ef11d8: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9277;

    // 0x180ef1230: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ef1238: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ef1250: mov qword ptr [r10 + r11], r9
    *(uint64_t*)0x7fff001fedb0 = v9415;

    // 0x180ef126c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef1283: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef12bf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9578;

    // 0x180ef12fa: cmp dword ptr [rbp - 0x134], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ef1307: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ef1339: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef134d: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef1362: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9815;

    // 0x180ef1371: mov qword ptr [rsi], rcx
    *(uint64_t*)0x7fff001fee40 = v9830;

    // 0x180ef1374: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
    *(uint64_t*)0x7fff001fee48 = v9311;

    // 0x180ef1401: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v8851;

    // 0x180ef1435: mov qword ptr [r14 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
    *(uint64_t*)0x7fff001fee78 = v10127;

    // 0x180ef1495: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v10258;

    // 0x180ef14a9: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t285;
    *(uint8_t*)0x7fff001feebe = t286;
    *(uint8_t*)0x7fff001feebd = t287;
    *(uint8_t*)0x7fff001feebc = t288;
    *(uint8_t*)0x7fff001feebb = t289;
    *(uint8_t*)0x7fff001feeba = t290;
    *(uint8_t*)0x7fff001feeb9 = t291;
    *(uint64_t*)0x7fff001feeb8 = v10300;

    // 0x180ef14c0: cmp ecx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef14da: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ef153a: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v10426;

    // 0x180ef157e: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef159a: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef160a: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t292;
    *(uint8_t*)0x7fff001feec6 = t293;
    *(uint8_t*)0x7fff001feec5 = t294;
    *(uint8_t*)0x7fff001feec4 = t295;
    *(uint8_t*)0x7fff001feec3 = t296;
    *(uint8_t*)0x7fff001feec2 = t297;
    *(uint8_t*)0x7fff001feec1 = t298;
    *(uint64_t*)0x7fff001feec0 = v10769;

    // 0x180ef1700: mov qword ptr [r13 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
    *(uint64_t*)0x7fff001feee0 = v11049;

    // 0x180ef1719: cmp r9d, 0x30
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180ef172c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180ef1784: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v11197;

    // 0x180ef17cc: mov qword ptr [r13 + 0xc0], r10
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11283;

    // 0x180ef1840: mov qword ptr [r15 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t306;
    *(uint8_t*)0x7fff001fef0e = t307;
    *(uint8_t*)0x7fff001fef0d = t308;
    *(uint8_t*)0x7fff001fef0c = t309;
    *(uint8_t*)0x7fff001fef0b = t310;
    *(uint8_t*)0x7fff001fef0a = t311;
    *(uint8_t*)0x7fff001fef09 = t312;
    *(uint64_t*)0x7fff001fef08 = v11443;

    // 0x180ef1881: mov qword ptr [r15 + 0xf8], r8
    *(uint64_t*)0x7fff001fef38 = v11523;

    // 0x180ef18af: mov qword ptr [r15 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
    *(uint64_t*)0x7fff001fef60 = v11558;

    // 0x180ef1977: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v11783;

    // 0x180ef1990: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t320;
    *(uint8_t*)0x7fff001fefbe = t321;
    *(uint8_t*)0x7fff001fefbd = t322;
    *(uint8_t*)0x7fff001fefbc = t323;
    *(uint8_t*)0x7fff001fefbb = t324;
    *(uint8_t*)0x7fff001fefba = t325;
    *(uint8_t*)0x7fff001fefb9 = t326;
    *(uint64_t*)0x7fff001fefb8 = v11818;

    // 0x180ef19f6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11925;

    // 0x18165c016: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v12112;

    // 0x18165c025: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x61;
    *(uint8_t*)0x7fff001fecae = 0xa;
    *(uint8_t*)0x7fff001fecad = 0x5c;
    *(uint8_t*)0x7fff001fecac = 0xa7;
    *(uint8_t*)0x7fff001fecab = 0xad;
    *(uint8_t*)0x7fff001fecaa = 0xd8;
    *(uint8_t*)0x7fff001feca9 = 0x3b;
    *(uint64_t*)0x7fff001feca8 = v12139;

    // 0x18165c031: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t334;
    *(uint8_t*)0x7fff001fed16 = t335;
    *(uint8_t*)0x7fff001fed15 = t336;
    *(uint8_t*)0x7fff001fed14 = t337;
    *(uint8_t*)0x7fff001fed13 = t338;
    *(uint8_t*)0x7fff001fed12 = t339;
    *(uint8_t*)0x7fff001fed11 = t340;
    *(uint64_t*)0x7fff001fed10 = v12152;

    // 0x18165c03d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t341;
    *(uint8_t*)0x7fff001fed6e = t342;
    *(uint8_t*)0x7fff001fed6d = t343;
    *(uint8_t*)0x7fff001fed6c = t344;
    *(uint8_t*)0x7fff001fed6b = t345;
    *(uint8_t*)0x7fff001fed6a = t346;
    *(uint8_t*)0x7fff001fed69 = t347;
    *(uint64_t*)0x7fff001fed68 = v12165;

    // 0x18165c049: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint8_t*)0x7fff001feb63 = 0x7f;
    *(uint8_t*)0x7fff001feb62 = 0xff;
    *(uint8_t*)0x7fff001feb61 = 0xb6;
    *(uint64_t*)0x7fff001feb60 = v12178;

    // 0x18165c055: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t348;
    *(uint8_t*)0x7fff001fed66 = t349;
    *(uint8_t*)0x7fff001fed65 = t350;
    *(uint8_t*)0x7fff001fed64 = t351;
    *(uint8_t*)0x7fff001fed63 = t352;
    *(uint8_t*)0x7fff001fed62 = t353;
    *(uint8_t*)0x7fff001fed61 = t354;
    *(uint64_t*)0x7fff001fed60 = v12191;

    // 0x18165c079: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8cd5b0c16039dd8;

    // 0x18165c09a: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v12204;

    // 0x18165c0bf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t355;
    *(uint8_t*)0x7fff001fecbe = t356;
    *(uint8_t*)0x7fff001fecbd = t357;
    *(uint8_t*)0x7fff001fecbc = t358;
    *(uint8_t*)0x7fff001fecbb = t359;
    *(uint8_t*)0x7fff001fecba = t360;
    *(uint8_t*)0x7fff001fecb9 = t361;
    *(uint64_t*)0x7fff001fecb8 = v12281;

    // 0x18165c0ca: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v12225;

    // 0x18165c0d6: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v12309;

    // 0x18165c0e5: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t362;
    *(uint8_t*)0x7fff001feb86 = t363;
    *(uint8_t*)0x7fff001feb85 = t364;
    *(uint8_t*)0x7fff001feb84 = t365;
    *(uint8_t*)0x7fff001feb83 = t366;
    *(uint8_t*)0x7fff001feb82 = t367;
    *(uint8_t*)0x7fff001feb81 = t368;
    *(uint64_t*)0x7fff001feb80 = v12322;

    // 0x18165c0f4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t369;
    *(uint8_t*)0x7fff001fece6 = t370;
    *(uint8_t*)0x7fff001fece5 = t371;
    *(uint8_t*)0x7fff001fece4 = t372;
    *(uint8_t*)0x7fff001fece3 = t373;
    *(uint8_t*)0x7fff001fece2 = t374;
    *(uint8_t*)0x7fff001fece1 = t375;
    *(uint64_t*)0x7fff001fece0 = v12335;

    // 0x18165c103: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x60;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x4;
    *(uint64_t*)0x7fff001feb78 = v12348;

    // 0x18165c112: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t376;
    *(uint8_t*)0x7fff001fecf6 = t377;
    *(uint8_t*)0x7fff001fecf5 = t378;
    *(uint8_t*)0x7fff001fecf4 = t379;
    *(uint8_t*)0x7fff001fecf3 = t380;
    *(uint8_t*)0x7fff001fecf2 = t381;
    *(uint8_t*)0x7fff001fecf1 = t382;
    *(uint64_t*)0x7fff001fecf0 = v12361;

    // 0x18165c121: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12374;

    // 0x18165c130: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v12387;

    // 0x18165c153: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xb3;
    *(uint8_t*)0x7fff001fed8e = 0x60;
    *(uint8_t*)0x7fff001fed8d = 0xc4;
    *(uint8_t*)0x7fff001fed8c = 0x31;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x75;
    *(uint8_t*)0x7fff001fed89 = 0x22;
    *(uint64_t*)0x7fff001fed88 = v12206;

    // 0x18165c164: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v12428;

    // 0x18165c171: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0xfe;
    *(uint8_t*)0x7fff001feb9e = 0x99;
    *(uint8_t*)0x7fff001feb9d = 0x94;
    *(uint8_t*)0x7fff001feb9c = 0x36;
    *(uint8_t*)0x7fff001feb9b = 0x73;
    *(uint8_t*)0x7fff001feb9a = 0x9d;
    *(uint8_t*)0x7fff001feb99 = 0x70;
    *(uint64_t*)0x7fff001feb98 = v12406;

    // 0x18165c275: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xf2;
    *(uint8_t*)0x7fff001fecb6 = 0xd6;
    *(uint8_t*)0x7fff001fecb5 = 0x79;
    *(uint8_t*)0x7fff001fecb4 = 0x4f;
    *(uint8_t*)0x7fff001fecb3 = 0x2c;
    *(uint8_t*)0x7fff001fecb2 = 0xde;
    *(uint8_t*)0x7fff001fecb1 = 0xbd;
    *(uint64_t*)0x7fff001fecb0 = v12739;

    // 0x18165c289: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v12759;

    // 0x18165c293: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = t383;
    *(uint8_t*)0x7fff001feb8e = t384;
    *(uint8_t*)0x7fff001feb8d = t385;
    *(uint8_t*)0x7fff001feb8c = t386;
    *(uint8_t*)0x7fff001feb8b = t387;
    *(uint8_t*)0x7fff001feb8a = t388;
    *(uint8_t*)0x7fff001feb89 = t389;
    *(uint64_t*)0x7fff001feb88 = v12778;

    // 0x18165c2ca: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c2dc: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18165c2e9: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c2fc: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c33b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v13074;

    // 0x18165c363: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x1fee40;

    // 0x18165c379: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v13105;

    // 0x18165c386: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v13151;

    // 0x18165c391: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18165c3b2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c3e7: mov qword ptr [rbp - 0x2a0], r12
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x7f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xee;
    *(uint64_t*)0x7fff001feb90 = v11791;

    // 0x18165c3fa: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13346;

    // 0x18165c407: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18165c416: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v13398;

    // 0x18165c425: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13420;

    // 0x18165c444: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13469;

    // 0x18165c44f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t390;
    *(uint8_t*)0x7fff001fee1e = t391;
    *(uint8_t*)0x7fff001fee1d = t392;
    *(uint8_t*)0x7fff001fee1c = t393;
    *(uint8_t*)0x7fff001fee1b = t394;
    *(uint8_t*)0x7fff001fee1a = t395;
    *(uint8_t*)0x7fff001fee19 = t396;
    *(uint64_t*)0x7fff001fee18 = v13488;

    // 0x18165c455: mov dword ptr [rbp - 0xe0], ebx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18165c45b: mov qword ptr [rbp - 0x290], r11
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v12402;

    // 0x18165c467: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v13535;

    // 0x18165c483: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13337;

    // 0x18165c498: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13596;

    // 0x18165c4a2: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18165c4ad: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18165c4b6: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18165c4b9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v13315;

    // 0x18165c4d1: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18165c4db: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18165c4fc: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13780;

    // 0x18165c513: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c519: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v13832;

    // 0x18165c52c: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c533: mov dword ptr [rbp - 0x128], r9d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18165c55a: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18165c56f: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c582: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c5a1: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c610: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c61a: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c624: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c661: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffe;

    // 0x18165c669: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c69c: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c6c4: cmp r11d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c6d4: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c6df: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14606;

    // 0x18165c6e6: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14556;

    // 0x18165c6f5: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18165c707: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14663;

    // 0x18165c71a: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v14699;

    // 0x18165c724: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x18165c734: mov dword ptr [rbp - 0x15c], ebx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x18165c73a: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2;

    // 0x18165c742: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14759;

    // 0x18165c74b: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165c754: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18165c8b6: cmp rsi, rdx
    *(bytes<0>*)<sym> = t397;

    // 0x18165c8b9: adc ecx, 0
    *(bytes<0>*)<sym> = t398;

    // 0x18165c91b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v15341;

    // 0x18165c93f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v15373;

    // 0x18165c957: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v15335;

    // 0x18165c96e: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0x80;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xe0;
    *(uint8_t*)0x7fff001fed09 = 0x11;
    *(uint64_t*)0x7fff001fed08 = v15444;

    // 0x18165c97e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v15470;

    // 0x18165c985: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffff80ffe011c0;

    // 0x18165c98c: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffe011bf;

    // 0x18165c9a7: cmp rax, rcx
    *(bytes<0>*)<sym> = v15548;

    // 0x18165ca3f: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15632;

    // 0x18165cb2e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v15975;

    // 0x18165cbb0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v16192;

    // 0x18165cbd1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v16230;

    // 0x18165cbf2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v16268;

    // 0x18165cc2d: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v16325;

    // 0x18165cc47: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v16344;

    // 0x18165cc7c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x19;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0xda;
    *(uint64_t*)0x7fff001fed78 = v16089;

    // 0x18165cc86: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x19;
    *(uint8_t*)0x7fff001febca = 0x83;
    *(uint8_t*)0x7fff001febc9 = 0xda;
    *(uint64_t*)0x7fff001febc8 = v16419;

    // 0x18165cc98: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0xda;
    *(uint64_t*)0x7fff001fed58 = v16144;

    // 0x18165ccab: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16514;

    // 0x18165ccc6: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v16551;

    // 0x18165cce3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16592;

    // 0x18165cceb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v16611;

    // 0x18165cd00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16642;

    // 0x18165cd08: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v16661;

    // 0x18165cd1d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16692;

    // 0x18165cd25: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v16711;

    // 0x18165cd3f: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xed;
    *(uint64_t*)0x7fff001fec68 = v16750;

    // 0x18165cd4a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0xff;
    *(uint8_t*)0x7fff001fec75 = 0xff;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v16769;

    // 0x18165cd55: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16533;

    // 0x18165cd62: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v16809;

    // 0x18165cd6d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint64_t*)0x7fff001fec28 = v16828;

    // 0x18165cd88: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x6;
    *(uint8_t*)0x7fff001fecde = 0xd3;
    *(uint8_t*)0x7fff001fecdd = 0x69;
    *(uint8_t*)0x7fff001fecdc = 0xc8;
    *(uint32_t*)0x7fff001fecdc = 0x6d369c8;

    // 0x18165cd9b: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v16883;

    // 0x18165cda9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v16902;

    // 0x18165cdd8: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x3da20;

    // 0x18165cde9: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x7b440;

    // 0x18165ce06: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x8;
    *(uint8_t*)0x7fff001fec41 = 0xac;
    *(uint64_t*)0x7fff001fec40 = v17048;

    // 0x18165ce0d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165ce13: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8ac09;

    // 0x18165ce60: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v17150;

    // 0x18165ce79: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v17178;

    // 0x18165ce8e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v17224;

    // 0x18165ceaa: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xed;
    *(uint64_t*)0x7fff001febd0 = v17260;

    // 0x18165ceb5: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0xff;
    *(uint8_t*)0x7fff001febde = 0xff;
    *(uint8_t*)0x7fff001febdd = 0xff;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0xff;
    *(uint8_t*)0x7fff001febda = 0xff;
    *(uint8_t*)0x7fff001febd9 = 0xff;
    *(uint64_t*)0x7fff001febd8 = v17279;

    // 0x18165cec2: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x19;
    *(uint8_t*)0x7fff001fedd2 = 0x83;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v17204;

    // 0x18165cef3: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xfff2b000;

    // 0x18165cefa: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xfffd5dd5;

    // 0x18165cf17: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0xd;
    *(uint8_t*)0x7fff001febe9 = 0x61;
    *(uint64_t*)0x7fff001febe8 = v17442;

    // 0x18165cf20: cmp edi, edx
    *(bytes<0>*)<sym> = 0xaf3b6;

    // 0x18165cf25: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xfffe87f5;

    // 0x18165cf78: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17495;

    // 0x18165cf89: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0xce;
    *(uint8_t*)0x7fff001fec02 = 0x80;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v17588;

    // 0x18165cfab: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xed;
    *(uint64_t*)0x7fff001febf0 = v17624;

    // 0x18165cfb6: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0xff;
    *(uint8_t*)0x7fff001febfe = 0xff;
    *(uint8_t*)0x7fff001febfd = 0xff;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0xff;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xff;
    *(uint64_t*)0x7fff001febf8 = v17643;

    // 0x18165cfc2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v17489;

    // 0x18165cffa: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x7b440;

    // 0x18165d000: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x3da20;

    // 0x18165d020: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x2;
    *(uint8_t*)0x7fff001fec09 = 0xd5;
    *(uint64_t*)0x7fff001fec08 = v17812;

    // 0x18165d029: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165d02e: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165d088: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x19;
    *(uint8_t*)0x7fff001fec92 = 0x83;
    *(uint8_t*)0x7fff001fec91 = 0xda;
    *(uint64_t*)0x7fff001fec90 = v17859;

    // 0x18165d092: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0xb9;
    *(uint8_t*)0x7fff001fec8e = 0x38;
    *(uint8_t*)0x7fff001fec8d = 0xa6;
    *(uint8_t*)0x7fff001fec8c = 0x44;
    *(uint8_t*)0x7fff001fec8b = 0x76;
    *(uint8_t*)0x7fff001fec8a = 0xd;
    *(uint8_t*)0x7fff001fec89 = 0xa8;
    *(uint64_t*)0x7fff001fec88 = v17919;

    // 0x18165d0bc: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v18021;

    // 0x18165d0db: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xed;
    *(uint64_t*)0x7fff001fec18 = v18057;

    // 0x18165d0ea: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0xff;
    *(uint8_t*)0x7fff001fec26 = 0xff;
    *(uint8_t*)0x7fff001fec25 = 0xff;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0xff;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xff;
    *(uint64_t*)0x7fff001fec20 = v18078;

    // 0x18165d117: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfff3da20;

    // 0x18165d123: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfff31000;

    // 0x18165d13d: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x5;
    *(uint8_t*)0x7fff001fec59 = 0xa2;
    *(uint64_t*)0x7fff001fec58 = v18206;

    // 0x18165d144: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x4a162;

    // 0x18165d14a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xfffe72b5;

    // 0x18165d183: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xed;
    *(uint64_t*)0x7fff001fec30 = v18299;

    // 0x18165d1a7: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0xd;
    *(uint8_t*)0x7fff001fec4e = 0x46;
    *(uint8_t*)0x7fff001fec4d = 0x41;
    *(uint8_t*)0x7fff001fec4c = 0x22;
    *(uint8_t*)0x7fff001fec4b = 0x91;
    *(uint8_t*)0x7fff001fec4a = 0xba;
    *(uint8_t*)0x7fff001fec49 = 0x6;
    *(uint64_t*)0x7fff001fec48 = v18337;

    // 0x18165d1b2: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x9f;
    *(uint8_t*)0x7fff001fec7a = 0x80;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18356;

    // 0x18165d1bd: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v18374;

    // 0x18165d1cc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18391;

    // 0x18165d205: cmp edx, edi
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x18165d20b: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x18165d211: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfff00201;

    // 0x18165d28c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18658;

    // 0x18165d2a9: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18709;

    // 0x18165d2f5: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18798;

    // 0x18165d343: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1bd03eb4cb0eb06d;

    // 0x18165d34a: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18909;

    // 0x18165d37f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18966;

    // 0x18165d38d: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = 0x31;
    *(uint8_t*)0x7fff001febe6 = 0xc5;
    *(uint8_t*)0x7fff001febe5 = 0x45;
    *(uint8_t*)0x7fff001febe4 = 0x41;
    *(uint8_t*)0x7fff001febe3 = 0xa5;
    *(uint8_t*)0x7fff001febe2 = 0xb9;
    *(uint8_t*)0x7fff001febe1 = 0xfc;
    *(uint64_t*)0x7fff001febe0 = v18995;

    // 0x18165d3f0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19091;

    // 0x18165d3fd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19118;

    // 0x18165d404: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v19131;

    // 0x18165d4d2: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19367;

    // 0x18165d523: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x28f90420a1308b84;

    // 0x18165d55d: mov qword ptr [rbp - 0x220], r14
    *(uint8_t*)0x7fff001fec17 = 0x87;
    *(uint8_t*)0x7fff001fec16 = 0xcc;
    *(uint8_t*)0x7fff001fec15 = 0x27;
    *(uint8_t*)0x7fff001fec14 = 0xca;
    *(uint8_t*)0x7fff001fec13 = 0x46;
    *(uint8_t*)0x7fff001fec12 = 0x6d;
    *(uint8_t*)0x7fff001fec11 = 0xfc;
    *(uint64_t*)0x7fff001fec10 = v19535;

    // 0x18165d59d: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19517;

    // 0x18165d5ab: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x71;
    *(uint8_t*)0x7fff001feda6 = 0x28;
    *(uint8_t*)0x7fff001feda5 = 0x1;
    *(uint8_t*)0x7fff001feda4 = 0x74;
    *(uint8_t*)0x7fff001feda3 = 0x33;
    *(uint8_t*)0x7fff001feda2 = 0x9a;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v19660;

    // 0x18165d5bc: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19681;

    // 0x18165d5ca: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v19703;

    // 0x18165d5d5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19721;

    // 0x18165d5f5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t399;
    *(uint8_t*)0x7fff001fed16 = t400;
    *(uint8_t*)0x7fff001fed15 = t401;
    *(uint8_t*)0x7fff001fed14 = t402;
    *(uint8_t*)0x7fff001fed13 = t403;
    *(uint8_t*)0x7fff001fed12 = t404;
    *(uint8_t*)0x7fff001fed11 = t405;
    *(uint64_t*)0x7fff001fed10 = v19751;

    // 0x18165d61d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x63;

    // 0x18165d623: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x18165d688: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe8;
    *(uint8_t*)0x7fff001fede6 = 0x93;
    *(uint8_t*)0x7fff001fede5 = 0x6f;
    *(uint8_t*)0x7fff001fede4 = 0x13;
    *(uint8_t*)0x7fff001fede3 = 0xe5;
    *(uint8_t*)0x7fff001fede2 = 0x83;
    *(uint8_t*)0x7fff001fede1 = 0xd8;
    *(uint64_t*)0x7fff001fede0 = v19907;

    // 0x18165d69a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v19944;

    // 0x18165d6d6: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x1fee40;

    // 0x18165d6de: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xffe01001;

    // 0x18165d6f9: mov qword ptr [r11 + r10], r9
    *(uint64_t*)0x7fff001feca0 = v20059;

    // 0x18165d721: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165d785: cmp dword ptr [rbp - 0x108], r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18165d791: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe01001;

    // 0x18165d7ce: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165d7e5: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165d84b: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t406;
    *(uint8_t*)0x7fff001fed26 = t407;
    *(uint8_t*)0x7fff001fed25 = t408;
    *(uint8_t*)0x7fff001fed24 = t409;
    *(uint8_t*)0x7fff001fed23 = t410;
    *(uint8_t*)0x7fff001fed22 = t411;
    *(uint8_t*)0x7fff001fed21 = t412;
    *(uint64_t*)0x7fff001fed20 = v20558;

    // 0x18165d87f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20600;

    // 0x18165d8b3: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t413;
    *(uint8_t*)0x7fff001fed06 = t414;
    *(uint8_t*)0x7fff001fed05 = t415;
    *(uint8_t*)0x7fff001fed04 = t416;
    *(uint8_t*)0x7fff001fed03 = t417;
    *(uint8_t*)0x7fff001fed02 = t418;
    *(uint8_t*)0x7fff001fed01 = t419;
    *(uint64_t*)0x7fff001fed00 = v20688;

    // 0x18165d8cc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x33;
    *(uint8_t*)0x7fff001fed2a = 0x7;
    *(uint8_t*)0x7fff001fed29 = 0xb4;
    *(uint64_t*)0x7fff001fed28 = v20711;

    // 0x18165d900: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x33;
    *(uint8_t*)0x7fff001fed42 = 0x7;
    *(uint8_t*)0x7fff001fed41 = 0xb4;
    *(uint64_t*)0x7fff001fed40 = v20776;

    // 0x18165d918: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20810;

    // 0x18165d931: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20850;

    // 0x18165d969: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v20946;

    // 0x18165d973: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v20982;

    // 0x18165d99a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v21040;

    // 0x18165da04: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21220;

    // 0x18165da1e: and qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x19;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0xda;
    *(uint64_t*)0x7fff001fed60 = 0x1983da20;

    // 0x18165da25: and qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x19;
    *(uint8_t*)0x7fff001fed6a = 0x83;
    *(uint8_t*)0x7fff001fed69 = 0xda;
    *(uint64_t*)0x7fff001fed68 = 0x1983da20;

    // 0x18165da36: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21294;

    // 0x18165da4e: cmp qword ptr [rbp - 0x38], r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165da57: cmp qword ptr [rbp - 0x80], rsi
    *(bytes<0>*)<sym> = 0xffffffffe67c25e0;

    // 0x18165da5e: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18165da63: cmp qword ptr [rbp - 0xb0], r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165da71: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xffffffffccf84bc0;

    // 0x18165da7a: cmp qword ptr [rbp - 0xb8], r11
    *(bytes<0>*)<sym> = 0xffffffffe67c25e0;

    // 0x18165da84: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18165da89: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xffffffffccf84bc0;

    // 0x18165da91: cmp r9, r10
    *(bytes<0>*)<sym> = 0xffffffff17f2a22b;

    // 0x18165da97: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18165daa5: cmp r8, r10
    *(bytes<0>*)<sym> = 0xffffffff3fe5eed6;

    // 0x18165daca: cmp r11, qword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = v21535;

    // 0x18165daed: cmp r15, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165db0f: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165db21: cmp r14, r12
    *(bytes<0>*)<sym> = 0x12c018200;

    // 0x18165db38: cmp r11, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x1983da20;

    // 0x18165db3f: cmp r15, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165db6d: mov dword ptr [r9 + r8], ecx
    *(uint32_t*)0x7fff001feca0 = 0x7b5a20c;

    // 0x18165db71: cmp rdi, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v21319;

    // 0x18165db78: cmp rdx, 0x5b3ee59f
    *(bytes<0>*)<sym> = 0x4f007aa0;

    // 0x18165dc00: cmp r9d, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = 0x29;

    // 0x18165dc26: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x7fff001feca7 = 0xd;
    *(uint8_t*)0x7fff001feca6 = 0x46;
    *(uint8_t*)0x7fff001feca5 = 0x41;
    *(uint8_t*)0x7fff001feca4 = 0x22;
    *(uint8_t*)0x7fff001feca3 = 0x91;
    *(uint8_t*)0x7fff001feca2 = 0xba;
    *(uint8_t*)0x7fff001feca1 = 0x6;
    *(uint64_t*)0x7fff001feca0 = v21868;

    // 0x18165dc33: cmp edi, dword ptr [rbp - 0x15c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165dce0: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v22135;

    // 0x18165dde7: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t420;
    *(uint8_t*)0x7fff001fece6 = t421;
    *(uint8_t*)0x7fff001fece5 = t422;
    *(uint8_t*)0x7fff001fece4 = t423;
    *(uint8_t*)0x7fff001fece3 = t424;
    *(uint8_t*)0x7fff001fece2 = t425;
    *(uint8_t*)0x7fff001fece1 = t426;
    *(uint64_t*)0x7fff001fece0 = v22420;

    // 0x18165df58: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffffffffc89753f7;

    // 0x18165df61: cmp rdi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165df67: cmp r14, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x1983da20;

    // 0x18165df72: cmp r14, r10
    *(bytes<0>*)<sym> = v22803;

    // 0x18165df83: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x71;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0x74;
    *(uint8_t*)0x7fff001fee43 = 0x33;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0x16;
    *(uint64_t*)0x7fff001fee40 = v22904;

    // 0x18165df8e: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v22917;

    // 0x18165df9a: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t434;
    *(uint8_t*)0x7fff001fee7e = t435;
    *(uint8_t*)0x7fff001fee7d = t436;
    *(uint8_t*)0x7fff001fee7c = t437;
    *(uint8_t*)0x7fff001fee7b = t438;
    *(uint8_t*)0x7fff001fee7a = t439;
    *(uint8_t*)0x7fff001fee79 = t440;
    *(uint64_t*)0x7fff001fee78 = v22930;

    // 0x18165dfa6: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v22943;

    // 0x18165dfab: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
    *(uint64_t*)0x7fff001feec0 = v22111;

    // 0x18165dfba: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v22967;

    // 0x18165dfc2: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
    *(uint64_t*)0x7fff001feee0 = v22213;

    // 0x18165dfd1: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t462;
    *(uint8_t*)0x7fff001fef0e = t463;
    *(uint8_t*)0x7fff001fef0d = t464;
    *(uint8_t*)0x7fff001fef0c = t465;
    *(uint8_t*)0x7fff001fef0b = t466;
    *(uint8_t*)0x7fff001fef0a = t467;
    *(uint8_t*)0x7fff001fef09 = t468;
    *(uint64_t*)0x7fff001fef08 = v22991;

    // 0x18165dfd9: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t469;
    *(uint8_t*)0x7fff001fef36 = t470;
    *(uint8_t*)0x7fff001fef35 = t471;
    *(uint8_t*)0x7fff001fef34 = t472;
    *(uint8_t*)0x7fff001fef33 = t473;
    *(uint8_t*)0x7fff001fef32 = t474;
    *(uint8_t*)0x7fff001fef31 = t475;
    *(uint64_t*)0x7fff001fef30 = v22593;

    // 0x18165dfe1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v22646;

    // 0x18165dfe9: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
    *(uint64_t*)0x7fff001fef60 = v22666;

    // 0x18165dff1: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v22785;

    // 0x18165e067: mov qword ptr [r12 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v23167;

    // 0x18165e139: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb5;
    *(uint8_t*)0x7fff001fefde = 0x2f;
    *(uint8_t*)0x7fff001fefdd = 0x56;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0x10;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0xfc;
    *(uint64_t*)0x7fff001fefd8 = v23383;

    // 0x18165e1a6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xeb;
    *(uint8_t*)0x7fff001fefe6 = 0x40;
    *(uint8_t*)0x7fff001fefe5 = 0x6a;
    *(uint8_t*)0x7fff001fefe4 = 0xd0;
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0x78;
    *(uint8_t*)0x7fff001fefe1 = 0x55;
    *(uint64_t*)0x7fff001fefe0 = v23504;

    // 0x18165e1b8: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x1;
    *(uint8_t*)0x7fff001fefee = 0x21;
    *(uint8_t*)0x7fff001fefed = 0xa4;
    *(uint8_t*)0x7fff001fefec = 0xab;
    *(uint8_t*)0x7fff001fefeb = 0x33;
    *(uint8_t*)0x7fff001fefea = 0xee;
    *(uint8_t*)0x7fff001fefe9 = 0x9e;
    *(uint64_t*)0x7fff001fefe8 = v23523;

    // 0x18165e1cd: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x7a;
    *(uint8_t*)0x7fff001feff6 = 0x86;
    *(uint8_t*)0x7fff001feff5 = 0x94;
    *(uint8_t*)0x7fff001feff4 = 0xc1;
    *(uint8_t*)0x7fff001feff3 = 0xa8;
    *(uint8_t*)0x7fff001feff2 = 0xb0;
    *(uint8_t*)0x7fff001feff1 = 0x5a;
    *(uint64_t*)0x7fff001feff0 = v23538;

    // 0x180543274: push rbp
    *(uint8_t*)0x7fff001fee37 = t483;
    *(uint8_t*)0x7fff001fee36 = t484;
    *(uint8_t*)0x7fff001fee35 = t485;
    *(uint8_t*)0x7fff001fee34 = t486;
    *(uint8_t*)0x7fff001fee33 = t487;
    *(uint8_t*)0x7fff001fee32 = t488;
    *(uint8_t*)0x7fff001fee31 = t489;
    *(uint64_t*)0x7fff001fee30 = v23745;

    // 0x18054328a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v23774;

    // 0x1805432a9: cmp rcx, rax
    *(bytes<0>*)<sym> = t497;

    // 0x1805432ac: mov eax, r14d
    *(bytes<0>*)<sym> = t498;

    // 0x1805432af: adc eax, 0
    *(bytes<0>*)<sym> = t499;

    // 0x1805432c1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v23843;

    // 0x1805432d1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdb9b521a39664d61;

    // 0x1805432d7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23878;

    // 0x1805432ea: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdb9b521a39664d62;

    // 0x1805432f8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v23772;

    // 0x1805432fc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v23910;

    // 0x18054330f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xff2d6747cefa3e0a;

    // 0x180543315: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180543324: cmp r12, rax
    *(bytes<0>*)<sym> = 0xff2d6747cefa3e09;

    // 0x18054332d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23977;
```
