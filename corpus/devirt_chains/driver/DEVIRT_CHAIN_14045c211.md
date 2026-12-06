# Devirtualized pseudocode — chain driver_14045c211

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c211` |
| seed | `0xb88f7e88117f33d0` |
| insns_emulated | `3335` |
| expected_insns | `1200` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140438ff3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2962 |
| raw mem_writes | 2993 |
| stmts after lifting | 5955 |
| constant-only writes before fold | 4013 |
| constant-only writes after fold  | 4013 |
| byte-stores coalesced | 324 |
| stmts killed by DCE | 3104 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3299 ^ v2403)
    t2 = zext<?>(v5134)
    t3 = zext<?>(v5137)
    t4 = zext<?>(v5145)
    t5 = zext<?>(v5153)
    t6 = zext<?>(v5156)
    t7 = zext<?>(v5164)
    t8 = zext<?>(v5172)
    t9 = zext<?>(v5180)
   t10 = zext<?>(v5196)
   t11 = zext<?>(v5207)
   t12 = zext<?>(v5215)
   t13 = zext<?>(v5231)
   t14 = zext<?>(v5257)
   t15 = zext<?>(v5265)
   t16 = concat(0x0, (((~(v5282) & ~(v5286)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5290)
   t18 = zext<?>(v5307)
   t19 = (v5299 << 0x1e)
   t20 = (v5232 | v5315)
   t21 = concat(extract<63:8>(v5308), (((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v5291), ((v5351 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, ((((~(v5282) & ~(v5286)) == 1) ? 0x1 : 0x0) & ((v5351 == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, (((((~(v5282) & ~(v5286)) == 1) ? 0x1 : 0x0) & ((v5351 == 1) ? 0x1 : 0x0)) | (((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0)))
   t25 = (v5377 & v5322)
   t26 = zext<?>(v5387)
   t27 = (v5388 << 0x3c)
   t28 = (v5379 | v5390)
   t29 = (v5998 - v6000)
   t30 = (v6852 * v3444)
   t31 = (v6860 ^ v6858)
   t32 = (v6862 * v6858)
   t33 = (v6873 >> 0x3c)
   t34 = (v6882 >> 0x20)
   t35 = (v6884 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
   t36 = (v6891 ^ v6869)
   t37 = (v6908 * v6858)
   t38 = (v6921 ^ v6919)
   t39 = (v6923 * v6919)
   t40 = (v6934 >> 0x3c)
   t41 = (v6943 >> 0x20)
   t42 = (v6945 >> (zext<64>(extract<7:0>(v6936)) & 0x3f))
   t43 = (v6952 ^ v6930)
   t44 = (v6959 * v6919)
   t45 = (v6915 ^ v6966)
   t46 = (v6977 ^ v6970)
   t47 = (v6988 ^ v6986)
   t48 = (v6990 * v6986)
   t49 = (v7001 >> 0x3c)
   t50 = (v7010 >> 0x20)
   t51 = (v7012 >> (zext<64>(extract<7:0>(v7003)) & 0x3f))
   t52 = (v7019 ^ v6997)
   t53 = (v7026 * v6986)
   t54 = (v7033 ^ v6966)
   t55 = (v7044 ^ v7037)
   t56 = (v7046 | v6979)
   t57 = concat(extract<63:8>(v7081), ((v7086 == 1) ? 0x1 : 0x0))
   t58 = (v7092 ^ v7090)
   t59 = (v7107 * v7090)
   t60 = (v7118 >> 0x3c)
   t61 = (v7127 >> 0x20)
   t62 = (v7129 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
   t63 = concat(extract<63:8>(v7081), 0x0)
   t64 = (v7136 ^ v7114)
   t65 = (v7167 * v7090)
   t66 = (v7174 ^ v6966)
   t67 = concat(0x0, ((v7193 == 1) ? 0x1 : 0x0))
   t68 = (v7094 ^ v7210)
   t69 = (v7212 * v7210)
   t70 = (v7223 >> 0x3c)
   t71 = (v7232 >> 0x20)
   t72 = (v7234 >> (zext<64>(extract<7:0>(v7225)) & 0x3f))
   t73 = (v7241 ^ v7219)
   t74 = (v7248 * v7210)
   t75 = (v7255 ^ v6966)
   t76 = (v7259 - v6295)
   t77 = (v7306 + v7298)
   t78 = (v7420 - v7418)
   t79 = (v7510 * v3457)
   t80 = (v7512 - v7418)
   t81 = (v7418 + v7506)
   t82 = (v7516 - v7506)
   t83 = (v7561 - v7398)
   t84 = (v7563 + v7571)
   t85 = (v7398 + v7581)
   t86 = (v7407 - v7585)
   t87 = (v7595 + v7587)
   t88 = (v7625 - v7581)
   t89 = (v7661 + v7669)
   t90 = (v7695 + v7687)
   t91 = (v7759 * v7761)
   t92 = concat(extract<63:8>(v7553), 0x0)
   t93 = concat(extract<63:8>(v7553), 0x1)
   t94 = (v7846 * v7842)
   t95 = (v7848 + v7763)
   t96 = (v7860 * v7761)
   t97 = (v7842 * v7757)
   t98 = (v7866 + v7862)
   t99 = (v8110 * v8112)
  t100 = (v8112 - v8118)
  t101 = (v8118 + v8128)
  t102 = (v8114 - v8132)
  t103 = (v8120 - v8165)
  t104 = zext<?>(v8181)
  t105 = (v8184 - v8182)
  t106 = (v8276 + v8182)
  t107 = (v8380 - v8382)
  t108 = (v8451 * v8453)
  t109 = (v8465 * v8461)
  t110 = (v8467 + v8455)
  t111 = (v8461 * v8449)
  t112 = (v8483 * v8453)
  t113 = (v8479 + v8485)
  t114 = (v8522 * v8524)
  t115 = (v8534 * v8530)
  t116 = (v8536 + v8526)
  t117 = (v8548 * v8524)
  t118 = (v8530 * v8520)
  t119 = (v8554 + v8550)
  t120 = (v8589 - v8453)
  t121 = (v8378 - v8453)
  t122 = (v8603 - v8599)
  t123 = (v8623 + v8453)
  t124 = (v12446 ^ v12442)
  t125 = (v12448 * v12442)
  t126 = (v12459 >> 0x3c)
  t127 = (v12468 >> 0x20)
  t128 = (v12470 >> (zext<64>(extract<7:0>(v12461)) & 0x3f))
  t129 = (v12477 ^ v12455)
  t130 = (v12493 ^ v12491)
  t131 = (v12495 * v12491)
  t132 = (v12506 >> 0x3c)
  t133 = (v12515 >> 0x20)
  t134 = (v12517 >> (zext<64>(extract<7:0>(v12508)) & 0x3f))
  t135 = (v12484 * v12442)
  t136 = (v12524 ^ v12502)
  t137 = (v12535 * v12491)
  t138 = (v12542 ^ v12531)
  t139 = (v12555 ^ v12553)
  t140 = (v12557 * v12553)
  t141 = (v12568 >> 0x3c)
  t142 = (v12577 >> 0x20)
  t143 = (v12579 >> (zext<64>(extract<7:0>(v12570)) & 0x3f))
  t144 = (v12593 ^ v12546)
  t145 = (v12586 ^ v12564)
  t146 = (v12602 * v12553)
  t147 = (v12609 ^ v12531)
  t148 = (v12620 ^ v12613)
  t149 = (v12622 | v12595)
  t150 = (v12638 ^ v12636)
  t151 = (v12640 * v12636)
  t152 = (v12651 >> 0x3c)
  t153 = (v12660 >> 0x20)
  t154 = (v12662 >> (zext<64>(extract<7:0>(v12653)) & 0x3f))
  t155 = (v12669 ^ v12647)
  t156 = (v12676 * v12636)
  t157 = (v12683 ^ v12531)
  t158 = (v12694 ^ v12687)
  t159 = (v12696 | v12629)
  t160 = concat(0x0, ((v12753 == 1) ? 0x1 : 0x0))
  t161 = (v12777 ^ v12775)
  t162 = (v12779 * v12775)
  t163 = (v12790 >> 0x3c)
  t164 = (v12799 >> 0x20)
  t165 = (v12801 >> (zext<64>(extract<7:0>(v12792)) & 0x3f))
  t166 = (v12808 ^ v12786)
  t167 = (v12815 * v12775)
  t168 = (v12822 ^ v12531)
  t169 = (v12434 + v12826)
  t170 = (v12854 + v12846)
  t171 = (v13107 - v13105)
  t172 = concat(extract<63:8>(v12444), 0x32)
  t173 = (v13144 + v13105)
  t174 = (v13165 - v13158)
  t175 = (v13175 + v13167)
  t176 = (v13187 + v13195)
  t177 = zext<?>(v13291)
  t178 = (v13456 * v13458)
  t179 = zext<?>(v13599)
  t180 = (v13602 - v13600)
  t181 = (v13612 + v13600)
  t182 = (v13849 * v13851)
  t183 = (v13920 * v13922)
  t184 = (v13951 * v13953)
  t185 = (v14090 - v13922)
  t186 = (v14100 + v13922)
  t187 = (v14284 + v12826)
  t188 = (v14322 + v14314)
  t189 = zext<?>(v14604)
  t190 = zext<?>(v14815)
  t191 = zext<?>(v14876)
  t192 = zext<?>(v15207)
  t193 = zext<?>(v15298)
  t194 = (v18602 & v18431)
  t195 = (v18613 & v18431)
  t196 = (v18600 >> 0x25)
  t197 = zext<?>(v18643)
  t198 = (v18644 << 0x25)
  t199 = (v18652 | v18621)
  t200 = (v18666 * v18659)
  t201 = (v18694 * v18678)
  t202 = (v18722 + v18686)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v3335)
  t288 = extract<55:48>(v3335)
  t289 = extract<47:40>(v3335)
  t290 = extract<39:32>(v3335)
  t291 = extract<31:24>(v3335)
  t292 = extract<23:16>(v3335)
  t293 = extract<15:8>(v3335)
  t294 = extract<63:56>(v3366)
  t295 = extract<55:48>(v3366)
  t296 = extract<47:40>(v3366)
  t297 = extract<39:32>(v3366)
  t298 = extract<31:24>(v3366)
  t299 = extract<23:16>(v3366)
  t300 = extract<15:8>(v3366)
  t301 = extract<63:56>(v3379)
  t302 = extract<55:48>(v3379)
  t303 = extract<47:40>(v3379)
  t304 = extract<39:32>(v3379)
  t305 = extract<31:24>(v3379)
  t306 = extract<23:16>(v3379)
  t307 = extract<15:8>(v3379)
  t308 = extract<63:56>(v3405)
  t309 = extract<55:48>(v3405)
  t310 = extract<47:40>(v3405)
  t311 = extract<39:32>(v3405)
  t312 = extract<31:24>(v3405)
  t313 = extract<23:16>(v3405)
  t314 = extract<15:8>(v3405)
  t315 = extract<63:56>(v3431)
  t316 = extract<55:48>(v3431)
  t317 = extract<47:40>(v3431)
  t318 = extract<39:32>(v3431)
  t319 = extract<31:24>(v3431)
  t320 = extract<23:16>(v3431)
  t321 = extract<15:8>(v3431)
  t322 = extract<63:56>(v3444)
  t323 = extract<55:48>(v3444)
  t324 = extract<47:40>(v3444)
  t325 = extract<39:32>(v3444)
  t326 = extract<31:24>(v3444)
  t327 = extract<23:16>(v3444)
  t328 = extract<15:8>(v3444)
  t329 = extract<63:56>(v3457)
  t330 = extract<55:48>(v3457)
  t331 = extract<47:40>(v3457)
  t332 = extract<39:32>(v3457)
  t333 = extract<31:24>(v3457)
  t334 = extract<23:16>(v3457)
  t335 = extract<15:8>(v3457)
  t336 = extract<63:56>(v3470)
  t337 = extract<55:48>(v3470)
  t338 = extract<47:40>(v3470)
  t339 = extract<39:32>(v3470)
  t340 = extract<31:24>(v3470)
  t341 = extract<23:16>(v3470)
  t342 = extract<15:8>(v3470)
  t343 = extract<63:56>(v3483)
  t344 = extract<55:48>(v3483)
  t345 = extract<47:40>(v3483)
  t346 = extract<39:32>(v3483)
  t347 = extract<31:24>(v3483)
  t348 = extract<23:16>(v3483)
  t349 = extract<15:8>(v3483)
  t350 = extract<31:0>(v5132)
  t351 = (v5134 & 0x1ff)
  t352 = (v5137 << 0x4)
  t353 = (v5153 << 0x4)
  t354 = (v5156 & 0x3e000)
  t355 = (v5164 | v5145)
  t356 = (extract<31:0>(v5132) >> 0xe)
  t357 = (v5172 - v5145)
  t358 = (v5180 + zext<?>(v5190))
  t359 = (v5196 << 0x12)
  t360 = (v5207 | v5172)
  t361 = (v5215 & 0x3fffffff)
  t362 = (v5196 >> 0xc)
  t363 = (v5257 & 0x3)
  t364 = -(v5231)
  t365 = (v5265 + extract<31:0>(v5288))
  t366 = (0x3fffffff & v5290)
  t367 = -(v5307)
  t368 = (((((~(v5282) & ~(v5286)) == 1) ? 0x1 : 0x0) & ((v5351 == 1) ? 0x1 : 0x0)) | (((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v5386)
  t370 = extract<63:56>(v5397)
  t371 = extract<55:48>(v5397)
  t372 = extract<47:40>(v5397)
  t373 = extract<39:32>(v5397)
  t374 = extract<31:24>(v5397)
  t375 = extract<23:16>(v5397)
  t376 = extract<15:8>(v5397)
  t377 = extract<63:56>(v6014)
  t378 = extract<55:48>(v6014)
  t379 = extract<47:40>(v6014)
  t380 = extract<39:32>(v6014)
  t381 = extract<31:24>(v6014)
  t382 = extract<23:16>(v6014)
  t383 = extract<15:8>(v6014)
  t384 = extract<63:56>(v6854)
  t385 = extract<55:48>(v6854)
  t386 = extract<47:40>(v6854)
  t387 = extract<39:32>(v6854)
  t388 = extract<31:24>(v6854)
  t389 = extract<23:16>(v6854)
  t390 = extract<15:8>(v6854)
  t391 = (v7178 - v7185)
  t392 = extract<63:56>(v7553)
  t393 = extract<55:48>(v7553)
  t394 = extract<47:40>(v7553)
  t395 = extract<39:32>(v7553)
  t396 = extract<31:24>(v7553)
  t397 = extract<23:16>(v7553)
  t398 = extract<15:8>(v7553)
  t399 = extract<63:56>(v7709)
  t400 = extract<55:48>(v7709)
  t401 = extract<47:40>(v7709)
  t402 = extract<39:32>(v7709)
  t403 = extract<31:24>(v7709)
  t404 = extract<23:16>(v7709)
  t405 = extract<15:8>(v7709)
  t406 = extract<63:56>(v7882)
  t407 = extract<55:48>(v7882)
  t408 = extract<47:40>(v7882)
  t409 = extract<39:32>(v7882)
  t410 = extract<31:24>(v7882)
  t411 = extract<23:16>(v7882)
  t412 = extract<15:8>(v7882)
  t413 = extract<63:56>(v8132)
  t414 = extract<55:48>(v8132)
  t415 = extract<47:40>(v8132)
  t416 = extract<39:32>(v8132)
  t417 = extract<31:24>(v8132)
  t418 = extract<23:16>(v8132)
  t419 = extract<15:8>(v8132)
  t420 = extract<31:0>(v3470)
  t421 = extract<63:56>(v8280)
  t422 = extract<55:48>(v8280)
  t423 = extract<47:40>(v8280)
  t424 = extract<39:32>(v8280)
  t425 = extract<31:24>(v8280)
  t426 = extract<23:16>(v8280)
  t427 = extract<15:8>(v8280)
  t428 = extract<63:56>(v8430)
  t429 = extract<55:48>(v8430)
  t430 = extract<47:40>(v8430)
  t431 = extract<39:32>(v8430)
  t432 = extract<31:24>(v8430)
  t433 = extract<23:16>(v8430)
  t434 = extract<15:8>(v8430)
  t435 = extract<63:56>(v8501)
  t436 = extract<55:48>(v8501)
  t437 = extract<47:40>(v8501)
  t438 = extract<39:32>(v8501)
  t439 = extract<31:24>(v8501)
  t440 = extract<23:16>(v8501)
  t441 = extract<15:8>(v8501)
  t442 = extract<63:56>(v8570)
  t443 = extract<55:48>(v8570)
  t444 = extract<47:40>(v8570)
  t445 = extract<39:32>(v8570)
  t446 = extract<31:24>(v8570)
  t447 = extract<23:16>(v8570)
  t448 = extract<15:8>(v8570)
  t449 = extract<63:56>(v8631)
  t450 = extract<55:48>(v8631)
  t451 = extract<47:40>(v8631)
  t452 = extract<39:32>(v8631)
  t453 = extract<31:24>(v8631)
  t454 = extract<23:16>(v8631)
  t455 = extract<15:8>(v8631)
  t456 = extract<63:56>(v8879)
  t457 = extract<55:48>(v8879)
  t458 = extract<47:40>(v8879)
  t459 = extract<39:32>(v8879)
  t460 = extract<31:24>(v8879)
  t461 = extract<23:16>(v8879)
  t462 = extract<15:8>(v8879)
  t463 = extract<63:56>(v9220)
  t464 = extract<55:48>(v9220)
  t465 = extract<47:40>(v9220)
  t466 = extract<39:32>(v9220)
  t467 = extract<31:24>(v9220)
  t468 = extract<23:16>(v9220)
  t469 = extract<15:8>(v9220)
  t470 = extract<63:56>(v9233)
  t471 = extract<55:48>(v9233)
  t472 = extract<47:40>(v9233)
  t473 = extract<39:32>(v9233)
  t474 = extract<31:24>(v9233)
  t475 = extract<23:16>(v9233)
  t476 = extract<15:8>(v9233)
  t477 = extract<63:56>(v9259)
  t478 = extract<55:48>(v9259)
  t479 = extract<47:40>(v9259)
  t480 = extract<39:32>(v9259)
  t481 = extract<31:24>(v9259)
  t482 = extract<23:16>(v9259)
  t483 = extract<15:8>(v9259)
  t484 = extract<63:56>(v9272)
  t485 = extract<55:48>(v9272)
  t486 = extract<47:40>(v9272)
  t487 = extract<39:32>(v9272)
  t488 = extract<31:24>(v9272)
  t489 = extract<23:16>(v9272)
  t490 = extract<15:8>(v9272)
  t491 = extract<63:56>(v9298)
  t492 = extract<55:48>(v9298)
  t493 = extract<47:40>(v9298)
  t494 = extract<39:32>(v9298)
  t495 = extract<31:24>(v9298)
  t496 = extract<23:16>(v9298)
  t497 = extract<15:8>(v9298)
  t498 = extract<63:56>(v9324)
  t499 = extract<55:48>(v9324)
  t500 = extract<47:40>(v9324)
  t501 = extract<39:32>(v9324)
  t502 = extract<31:24>(v9324)
  t503 = extract<23:16>(v9324)
  t504 = extract<15:8>(v9324)
  t505 = extract<63:56>(v9337)
  t506 = extract<55:48>(v9337)
  t507 = extract<47:40>(v9337)
  t508 = extract<39:32>(v9337)
  t509 = extract<31:24>(v9337)
  t510 = extract<23:16>(v9337)
  t511 = extract<15:8>(v9337)
  t512 = extract<63:56>(v9350)
  t513 = extract<55:48>(v9350)
  t514 = extract<47:40>(v9350)
  t515 = extract<39:32>(v9350)
  t516 = extract<31:24>(v9350)
  t517 = extract<23:16>(v9350)
  t518 = extract<15:8>(v9350)
  t519 = extract<63:56>(v9363)
  t520 = extract<55:48>(v9363)
  t521 = extract<47:40>(v9363)
  t522 = extract<39:32>(v9363)
  t523 = extract<31:24>(v9363)
  t524 = extract<23:16>(v9363)
  t525 = extract<15:8>(v9363)
  t526 = extract<63:56>(v9376)
  t527 = extract<55:48>(v9376)
  t528 = extract<47:40>(v9376)
  t529 = extract<39:32>(v9376)
  t530 = extract<31:24>(v9376)
  t531 = extract<23:16>(v9376)
  t532 = extract<15:8>(v9376)
  t533 = extract<63:56>(v9389)
  t534 = extract<55:48>(v9389)
  t535 = extract<47:40>(v9389)
  t536 = extract<39:32>(v9389)
  t537 = extract<31:24>(v9389)
  t538 = extract<23:16>(v9389)
  t539 = extract<15:8>(v9389)
  t540 = extract<63:56>(v11366)
  t541 = extract<55:48>(v11366)
  t542 = extract<47:40>(v11366)
  t543 = extract<39:32>(v11366)
  t544 = extract<31:24>(v11366)
  t545 = extract<23:16>(v11366)
  t546 = extract<15:8>(v11366)
  t547 = extract<63:56>(v12826)
  t548 = extract<55:48>(v12826)
  t549 = extract<47:40>(v12826)
  t550 = extract<39:32>(v12826)
  t551 = extract<31:24>(v12826)
  t552 = extract<23:16>(v12826)
  t553 = extract<15:8>(v12826)
  t554 = extract<31:0>(v13284)
  t555 = extract<63:56>(v13148)
  t556 = extract<55:48>(v13148)
  t557 = extract<47:40>(v13148)
  t558 = extract<39:32>(v13148)
  t559 = extract<31:24>(v13148)
  t560 = extract<23:16>(v13148)
  t561 = extract<15:8>(v13148)
  t562 = extract<63:56>(v13210)
  t563 = extract<55:48>(v13210)
  t564 = extract<47:40>(v13210)
  t565 = extract<39:32>(v13210)
  t566 = extract<31:24>(v13210)
  t567 = extract<23:16>(v13210)
  t568 = extract<15:8>(v13210)
  t569 = extract<31:0>(v9350)
  t570 = extract<63:56>(v13616)
  t571 = extract<55:48>(v13616)
  t572 = extract<47:40>(v13616)
  t573 = extract<39:32>(v13616)
  t574 = extract<31:24>(v13616)
  t575 = extract<23:16>(v13616)
  t576 = extract<15:8>(v13616)
  t577 = extract<63:56>(v13932)
  t578 = extract<55:48>(v13932)
  t579 = extract<47:40>(v13932)
  t580 = extract<39:32>(v13932)
  t581 = extract<31:24>(v13932)
  t582 = extract<23:16>(v13932)
  t583 = extract<15:8>(v13932)
  t584 = extract<63:56>(v14104)
  t585 = extract<55:48>(v14104)
  t586 = extract<47:40>(v14104)
  t587 = extract<39:32>(v14104)
  t588 = extract<31:24>(v14104)
  t589 = extract<23:16>(v14104)
  t590 = extract<15:8>(v14104)
  t591 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14113, v14114, v14115, v14116, v14117, v14118, v14119, v14120)
  t592 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v13941, v13942, v13943, v13944, v13945, v13946, v13947, v13948)
  t593 = concat(v13625, v13626, v13627, v13628, v13629, v13630, v13631, v13632, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t594 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13326, v13327, v13328, v13329, v13330, v13331, v13332, v13333)
  t595 = concat(v13315, v13316, v13317, v13318, v13319, v13320, v13321, v13322, v13304, v13305, v13306, v13307, v13308, v13309, v13310, v13311)
  t596 = extract<63:56>(v14514)
  t597 = extract<55:48>(v14514)
  t598 = extract<47:40>(v14514)
  t599 = extract<39:32>(v14514)
  t600 = extract<31:24>(v14514)
  t601 = extract<23:16>(v14514)
  t602 = extract<15:8>(v14514)
  t603 = extract<63:56>(v16064)
  t604 = extract<55:48>(v16064)
  t605 = extract<47:40>(v16064)
  t606 = extract<39:32>(v16064)
  t607 = extract<31:24>(v16064)
  t608 = extract<23:16>(v16064)
  t609 = extract<15:8>(v16064)
  t610 = extract<31:0>(v18628)
  t611 = extract<63:56>(v18726)
  t612 = extract<55:48>(v18726)
  t613 = extract<47:40>(v18726)
  t614 = extract<39:32>(v18726)
  t615 = extract<31:24>(v18726)
  t616 = extract<23:16>(v18726)
  t617 = extract<15:8>(v18726)
  t618 = extract<63:56>(v19414)
  t619 = extract<55:48>(v19414)
  t620 = extract<47:40>(v19414)
  t621 = extract<39:32>(v19414)
  t622 = extract<31:24>(v19414)
  t623 = extract<23:16>(v19414)
  t624 = extract<15:8>(v19414)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016f7a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a7f260: mov rbp, rsp
    rbp = v2770;

    // 0x142a7f26a: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142a7f272: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142a7f27a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142a7f2b0: mov rdi, rcx
    rdi = v2794;

    // 0x142a7f2b3: mov r11, rcx
    r11 = v2794;

    // 0x142a7f2b6: xor rdi, rax
    rdi = v2827;

    // 0x142a7f2bd: mov rcx, rdi
    rcx = v2840;

    // 0x142a7f2c4: mov r9, rdi
    r9 = v2840;

    // 0x142a7f2db: mov r10, r11
    r10 = v2831;

    // 0x142a7f2de: xor r10, rdi
    r10 = v2876;

    // 0x142a7f2e5: mov rcx, r10
    rcx = v2887;

    // 0x142a7f2ec: mov rbx, r10
    rbx = v2887;

    // 0x142a7f327: mov r10, r11
    r10 = v2831;

    // 0x142a7f32e: xor r10, rax
    r10 = v2967;

    // 0x142a7f335: mov rcx, r10
    rcx = v2989;

    // 0x142a7f33c: mov rbx, r10
    rbx = v2989;

    // 0x142a7f343: shr rbx, cl
    rbx = v3004;

    // 0x142a7f36f: or rcx, rdi
    rcx = v2947;

    // 0x142a7f37f: mov r10, r11
    r10 = v2831;

    // 0x142a7f382: xor r10, rdi
    r10 = v3092;

    // 0x142a7f389: mov rcx, r10
    rcx = v3103;

    // 0x142a7f390: mov rbx, r10
    rbx = v3103;

    // 0x142a7f3cd: imul rcx, rdi
    rcx = v3191;

    // 0x142a7f3d1: mov r14, rdi
    r14 = v3184;

    // 0x142a7f400: mov r9, r15
    r9 = v2792;

    // 0x142a7f416: add rdx, r8
    rdx = v3268;

    // 0x142a7f444: xor r8, qword ptr [r12 + 0x150]
    r8 = t1;

    // 0x142a7f450: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a7f45b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a7f464: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a7f47c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142a7f488: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a7f497: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a7f4a6: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142a7f4b2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a7f4c1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a7f4d0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a7f51b: imul r8, r14
    r8 = v3539;

    // 0x142a7f51f: mov r12, rax
    r12 = v3236;

    // 0x142a7f560: imul r10, r14
    r10 = v3616;

    // 0x142a7f574: add rdx, r8
    rdx = v3646;

    // 0x142a7f5a3: imul r8, r14
    r8 = v3691;

    // 0x142a7f5b7: add rdx, rdi
    rdx = v3721;

    // 0x142a7f5f5: imul r8, r14
    r8 = v3784;

    // 0x142a7f609: add rdx, rdi
    rdx = v3814;

    // 0x142a7f63f: imul r8, r14
    r8 = v3876;

    // 0x142a7f653: add rdx, rdi
    rdx = v3906;

    // 0x142a7f691: imul r8, r14
    r8 = v3969;

    // 0x142a7f695: mov rax, r14
    rax = v3197;

    // 0x142a7f6ac: add rdx, rdi
    rdx = v4012;

    // 0x142a7f6cb: mov rdi, rcx
    rdi = v4045;

    // 0x142a7f6ce: mov rbx, rcx
    rbx = v4045;

    // 0x142a7f6d1: xor rdi, rdx
    rdi = v4047;

    // 0x142a7f6d8: mov rcx, rdi
    rcx = v4060;

    // 0x142a7f6df: mov r14, rdi
    r14 = v4060;

    // 0x142a7f6f3: mov r10, rbx
    r10 = v4051;

    // 0x142a7f6f6: mov r15, rbx
    r15 = v4051;

    // 0x142a7f6f9: xor r10, r8
    r10 = v4089;

    // 0x142a7f700: mov rcx, r10
    rcx = v4102;

    // 0x142a7f707: mov rbx, r10
    rbx = v4102;

    // 0x142a7f72f: mov r10, rcx
    r10 = v4162;

    // 0x142a7f743: mov rdi, r15
    rdi = v4093;

    // 0x142a7f74a: xor rdi, rdx
    rdi = v4182;

    // 0x142a7f751: mov rcx, rdi
    rcx = v4204;

    // 0x142a7f758: mov r8, rdi
    r8 = v4204;

    // 0x142a7f7a0: or rcx, r10
    rcx = v4169;

    // 0x142a7f7b0: mov r10, r15
    r10 = v4093;

    // 0x142a7f7b3: xor r10, r8
    r10 = v4317;

    // 0x142a7f7ba: mov rcx, r10
    rcx = v4328;

    // 0x142a7f7c1: mov r15, r10
    r15 = v4328;

    // 0x142a7f7fa: imul rcx, r8
    rcx = v4406;

    // 0x142a7f7fe: mov r15, r8
    r15 = v4399;

    // 0x142a7f829: imul rdi, r8
    rdi = v4461;

    // 0x142a7f855: mov rdx, r13
    rdx = v2809;

    // 0x142a7f868: imul r8, r15
    r8 = v4535;

    // 0x142a7f897: imul rbx, rax
    rbx = v4576;

    // 0x142a7f8a7: mov rcx, r12
    rcx = v3545;

    // 0x142a7f8b5: sub r8, r10
    r8 = v4627;

    // 0x142a7f8bb: add rdx, r10
    rdx = v4647;

    // 0x142a7f8be: mov rax, r14
    rax = v4442;

    // 0x142a7f8c5: add rdx, r8
    rdx = v4655;

    // 0x142a7f8d5: mov r8, r9
    r8 = v3234;

    // 0x142a7f8d8: mov r15, r9
    r15 = v3234;

    // 0x142a7f8db: mov r9, qword ptr [rbp - 0x38]
    r9 = v2831;

    // 0x142a7f8df: sub r8, r9
    r8 = v4686;

    // 0x142a7f8f6: mov r12, r11
    r12 = v3230;

    // 0x142a7f8f9: add rdi, r9
    rdi = v4690;

    // 0x142a7f8fc: mov r11, r9
    r11 = v4690;

    // 0x142a7f91a: mov rdx, r13
    rdx = v2809;

    // 0x142a7f92d: mov r14, qword ptr [rbp - 0x40]
    r14 = v4399;

    // 0x142a7f931: imul r8, r14
    r8 = v4768;

    // 0x142a7f960: mov r9, qword ptr [rbp - 0x78]
    r9 = v3197;

    // 0x142a7f964: imul rbx, r9
    rbx = v4811;

    // 0x142a7f97b: sub r8, r10
    r8 = v4851;

    // 0x142a7f97e: mov rbx, r15
    rbx = v4688;

    // 0x142a7f984: add rdx, r10
    rdx = v4873;

    // 0x142a7f98f: add rdx, r8
    rdx = v4881;

    // 0x142a7f992: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3444;

    // 0x142a7f996: sub rdi, r11
    rdi = v4912;

    // 0x142a7f9a1: add rdi, r11
    rdi = v4732;

    // 0x142a7f9bf: mov rdi, r13
    rdi = v2809;

    // 0x142a7f9d2: imul r8, r14
    r8 = v4979;

    // 0x142a7fa01: imul r10, r9
    r10 = v5020;

    // 0x142a7fa19: sub r8, rdi
    r8 = v5058;

    // 0x142a7fa1f: mov r11, rbx
    r11 = v4871;

    // 0x142a7fa29: add r15, rdi
    r15 = v5078;

    // 0x142a7fa30: add r15, r8
    r15 = v5099;

    // 0x142a7fa38: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4501;

    // 0x142a7fa42: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3405;

    // 0x142a7fa49: mov edx, edi
    rdx = t2;

    // 0x142a7fa4b: and edx, 0x1ff
    rdx = t3;

    // 0x142a7fa51: shl edx, 4
    rdx = t4;

    // 0x142a7fa54: mov ebx, edi
    rbx = t5;

    // 0x142a7fa56: shl ebx, 4
    rbx = t6;

    // 0x142a7fa59: and ebx, 0x3e000
    rbx = t7;

    // 0x142a7fa5f: or ebx, edx
    rbx = t8;

    // 0x142a7fa61: shr edi, 0xe
    rdi = t9;

    // 0x142a7fa66: adc edi, 0
    rdi = t10;

    // 0x142a7fa69: mov edx, edi
    rdx = t10;

    // 0x142a7fa6b: shl edx, 0x12
    rdx = t11;

    // 0x142a7fa6e: or edx, ebx
    rdx = t12;

    // 0x142a7fa70: add edx, ecx
    rdx = t12;

    // 0x142a7fa72: and edx, eax
    rdx = t13;

    // 0x142a7fa74: mov r8, rcx
    r8 = v5121;

    // 0x142a7fa81: shr edi, 0xc
    rdi = t14;

    // 0x142a7fa84: and edi, 3
    rdi = t15;

    // 0x142a7fa8c: seta bl
    rbx = t16;

    // 0x142a7fa8f: add edi, ebx
    rdi = t17;

    // 0x142a7fa91: add r8d, edi
    r8 = t17;

    // 0x142a7fa94: and eax, r8d
    rax = t18;

    // 0x142a7fa97: shl r8, 0x1e
    r8 = t19;

    // 0x142a7fa9b: or rdx, r8
    rdx = t20;

    // 0x142a7faa5: seta al
    rax = t21;

    // 0x142a7faaa: sete dil
    rdi = t22;

    // 0x142a7faae: and bl, dil
    rbx = t23;

    // 0x142a7fab1: or bl, al
    rbx = t24;

    // 0x142a7fab3: add bl, cl
    rbx = t24;

    // 0x142a7fabf: and rcx, rdx
    rcx = t25;

    // 0x142a7fac2: movzx eax, bl
    rax = t26;

    // 0x142a7fac5: shl rax, 0x3c
    rax = t27;

    // 0x142a7fac9: or rcx, rax
    rcx = t28;

    // 0x142a7facc: mov rbx, rcx
    rbx = v5397;

    // 0x142a7fae3: mov rcx, r13
    rcx = v2809;

    // 0x142a7fb13: imul rdi, r9
    rdi = v5438;

    // 0x142a7fb1a: imul rdx, r14
    rdx = v5465;

    // 0x142a7fb31: mov r14, qword ptr [rbp - 0x48]
    r14 = v4722;

    // 0x142a7fb49: sub rcx, rax
    rcx = v5530;

    // 0x142a7fb59: mov rcx, rdi
    rcx = v5477;

    // 0x142a7fb5f: add rcx, rax
    rcx = v5558;

    // 0x142a7fb62: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4663;

    // 0x142a7fb6a: add rcx, rdx
    rcx = v5566;

    // 0x142a7fbac: mov r12, rsi
    r12 = v2796;

    // 0x142a7fbb6: sub rcx, rdx
    rcx = v5661;

    // 0x142a7fbcd: add rax, rdx
    rax = v5687;

    // 0x142a7fbe1: add rcx, rsi
    rcx = v5705;

    // 0x142a7fbf5: mov r10, qword ptr [rbp - 0x38]
    r10 = v2831;

    // 0x142a7fbf9: mov rax, r10
    rax = v5738;

    // 0x142a7fbfc: xor rax, rdx
    rax = v5736;

    // 0x142a7fc03: mov rcx, rax
    rcx = v5749;

    // 0x142a7fc0a: mov rsi, rax
    rsi = v5749;

    // 0x142a7fc17: mov r11, rsi
    r11 = v5778;

    // 0x142a7fc24: mov r8, qword ptr [rbp - 0x90]
    r8 = v3392;

    // 0x142a7fc2b: mov rdi, r8
    rdi = v5789;

    // 0x142a7fc35: mov rcx, rdi
    rcx = v5800;

    // 0x142a7fc3c: mov rax, rdi
    rax = v5800;

    // 0x142a7fc63: mov rdi, r8
    rdi = v5789;

    // 0x142a7fc6d: mov rcx, rdi
    rcx = v5873;

    // 0x142a7fc74: mov rdx, rdi
    rdx = v5873;

    // 0x142a7fc92: mov rdi, r8
    rdi = v5789;

    // 0x142a7fc95: mov r13, r8
    r13 = v5789;

    // 0x142a7fc9f: mov rcx, rdi
    rcx = v5933;

    // 0x142a7fca6: mov r8, rdi
    r8 = v5933;

    // 0x142a7fcd4: mov rsi, rbx
    rsi = v5404;

    // 0x142a7fcd7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3335;

    // 0x142a7fcdb: sub rsi, rdx
    rsi = t29;

    // 0x142a7fce2: add rsi, rdx
    rsi = v6000;

    // 0x142a7fcf2: imul rdx, r9
    rdx = v6024;

    // 0x142a7fd0a: mov r8, r13
    r8 = v5924;

    // 0x142a7fd14: mov rcx, r8
    rcx = v6063;

    // 0x142a7fd1b: mov rbx, r8
    rbx = v6063;

    // 0x142a7fd42: mov r11, rdi
    r11 = v6127;

    // 0x142a7fd4f: mov r8, r13
    r8 = v5924;

    // 0x142a7fd59: mov rcx, r8
    rcx = v6142;

    // 0x142a7fd60: mov rbx, r8
    rbx = v6142;

    // 0x142a7fd90: mov rax, rbx
    rax = v6213;

    // 0x142a7fdad: mov rdi, qword ptr [rbp - 8]
    rdi = v4093;

    // 0x142a7fdb1: xor rdi, rax
    rdi = v6251;

    // 0x142a7fdb8: mov rcx, rdi
    rcx = v6262;

    // 0x142a7fdbf: mov rsi, rdi
    rsi = v6262;

    // 0x142a7fdcd: add r8, rdx
    r8 = v6032;

    // 0x142a7fdfd: mov rax, rsi
    rax = v6314;

    // 0x142a7fe03: sub rax, r15
    rax = v6368;

    // 0x142a7fe13: mov r9, rcx
    r9 = v6386;

    // 0x142a7fe20: mov rsi, r10
    rsi = v5738;

    // 0x142a7fe23: xor rsi, rax
    rsi = v6396;

    // 0x142a7fe2a: mov rcx, rsi
    rcx = v6407;

    // 0x142a7fe31: mov rdx, rsi
    rdx = v6407;

    // 0x142a7fe48: mov rbx, r10
    rbx = v5738;

    // 0x142a7fe4b: xor rbx, rsi
    rbx = v6443;

    // 0x142a7fe52: mov rcx, rbx
    rcx = v6454;

    // 0x142a7fe59: mov rdi, rbx
    rdi = v6454;

    // 0x142a7fe7b: mov rsi, r10
    rsi = v5738;

    // 0x142a7fe7e: xor rsi, rax
    rsi = v6505;

    // 0x142a7fe85: mov rcx, rsi
    rcx = v6516;

    // 0x142a7fe8c: mov rbx, rsi
    rbx = v6516;

    // 0x142a7feba: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4399;

    // 0x142a7fed9: mov rdi, r10
    rdi = v5738;

    // 0x142a7fedc: xor rdi, rsi
    rdi = v6614;

    // 0x142a7fee3: mov rcx, rdi
    rcx = v6625;

    // 0x142a7feea: mov rbx, rdi
    rbx = v6625;

    // 0x142a7fefb: mov rcx, r14
    rcx = v5515;

    // 0x142a7ff16: mov r14, rsi
    r14 = v6698;

    // 0x142a7ff26: mov rdi, r10
    rdi = v5738;

    // 0x142a7ff29: xor rdi, rsi
    rdi = v6704;

    // 0x142a7ff30: mov rcx, rdi
    rcx = v6715;

    // 0x142a7ff37: mov rbx, rdi
    rbx = v6715;

    // 0x142a7ff55: sub rbx, r15
    rbx = v6780;

    // 0x142a7ff5f: sub rbx, r9
    rbx = v6788;

    // 0x142a7ff7b: lea rdx, [rax + r8]
    rdx = v6295;

    // 0x142a7ff7f: add rdx, r13
    rdx = v6842;

    // 0x142a7ff8c: imul r9, qword ptr [rbp - 0x80]
    r9 = t30;

    // 0x142a7ff9b: mov rbx, r9
    rbx = v6854;

    // 0x142a7ff9e: xor rbx, rsi
    rbx = t31;

    // 0x142a7ffa1: imul rbx, rsi
    rbx = t32;

    // 0x142a7ffa5: mov rcx, rbx
    rcx = v6869;

    // 0x142a7ffa8: shr rcx, 0x3c
    rcx = t33;

    // 0x142a7ffac: mov rax, rbx
    rax = v6869;

    // 0x142a7ffaf: shr rax, 0x20
    rax = t34;

    // 0x142a7ffb3: shr rax, cl
    rax = t35;

    // 0x142a7ffc3: xor rax, rbx
    rax = t36;

    // 0x142a7ffc6: imul rax, rsi
    rax = t37;

    // 0x142a7ffd4: mov rbx, r9
    rbx = v6854;

    // 0x142a7ffd7: xor rbx, rsi
    rbx = t38;

    // 0x142a7ffda: imul rbx, rsi
    rbx = t39;

    // 0x142a7ffde: mov rcx, rbx
    rcx = v6930;

    // 0x142a7ffe1: shr rcx, 0x3c
    rcx = t40;

    // 0x142a7ffe5: mov rdx, rbx
    rdx = v6930;

    // 0x142a7ffe8: shr rdx, 0x20
    rdx = t41;

    // 0x142a7ffec: shr rdx, cl
    rdx = t42;

    // 0x142a7ffef: xor rdx, rbx
    rdx = t43;

    // 0x142a7fff2: imul rdx, rsi
    rdx = t44;

    // 0x142a7fff6: xor rax, rdx
    rax = t45;

    // 0x142a80003: xor rsi, rax
    rsi = t46;

    // 0x142a80010: mov r14, r9
    r14 = v6854;

    // 0x142a80013: xor r14, rax
    r14 = t47;

    // 0x142a80016: imul r14, rax
    r14 = t48;

    // 0x142a8001a: mov rcx, r14
    rcx = v6997;

    // 0x142a8001d: shr rcx, 0x3c
    rcx = t49;

    // 0x142a80021: mov rbx, r14
    rbx = v6997;

    // 0x142a80024: shr rbx, 0x20
    rbx = t50;

    // 0x142a80028: shr rbx, cl
    rbx = t51;

    // 0x142a8002b: xor rbx, r14
    rbx = t52;

    // 0x142a8002e: imul rbx, rax
    rbx = t53;

    // 0x142a80032: xor rbx, rdx
    rbx = t54;

    // 0x142a8003f: xor rax, rbx
    rax = t55;

    // 0x142a80042: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x142a80046: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4663;

    // 0x142a80058: or rax, rsi
    rax = t56;

    // 0x142a8005b: sete al
    rax = t57;

    // 0x142a80068: mov rbx, r9
    rbx = v6854;

    // 0x142a8006b: mov rsi, r9
    rsi = v6854;

    // 0x142a80075: xor rbx, r10
    rbx = t58;

    // 0x142a80078: imul rbx, r10
    rbx = t59;

    // 0x142a8007c: mov rcx, rbx
    rcx = v7114;

    // 0x142a8007f: shr rcx, 0x3c
    rcx = t60;

    // 0x142a80083: mov r14, rbx
    r14 = v7114;

    // 0x142a80086: shr r14, 0x20
    r14 = t61;

    // 0x142a8008a: shr r14, cl
    r14 = t62;

    // 0x142a80097: mov r9, qword ptr [rbp - 0x60]
    r9 = v5580;

    // 0x142a8009b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5717;

    // 0x142a800a6: and al, dil
    rax = t63;

    // 0x142a800a9: xor r14, rbx
    r14 = t64;

    // 0x142a800ac: imul r14, r10
    r14 = t65;

    // 0x142a800b0: xor r14, rdx
    r14 = t66;

    // 0x142a800c5: sete cl
    rcx = t67;

    // 0x142a800cd: mov rbx, rcx
    rbx = v7201;

    // 0x142a800da: xor rsi, rax
    rsi = t68;

    // 0x142a800dd: imul rsi, rax
    rsi = t69;

    // 0x142a800e1: mov rcx, rsi
    rcx = v7219;

    // 0x142a800e4: shr rcx, 0x3c
    rcx = t70;

    // 0x142a800e8: mov r10, rsi
    r10 = v7219;

    // 0x142a800eb: shr r10, 0x20
    r10 = t71;

    // 0x142a800ef: shr r10, cl
    r10 = t72;

    // 0x142a800f2: xor r10, rsi
    r10 = t73;

    // 0x142a800f5: imul r10, rax
    r10 = t74;

    // 0x142a800f9: xor r10, rdx
    r10 = t75;

    // 0x142a800fc: sub r10, r8
    r10 = t76;

    // 0x142a800ff: sub r10, r15
    r10 = v7266;

    // 0x142a80102: sub r10, qword ptr [rbp - 0xc8]
    r10 = v7274;

    // 0x142a80109: sub r10, r13
    r10 = v7282;

    // 0x142a8010c: sub r10, r11
    r10 = v7290;

    // 0x142a80119: add rax, r10
    rax = t77;

    // 0x142a80123: add r8, qword ptr [rbp - 8]
    r8 = v7316;

    // 0x142a80127: add r8, r13
    r8 = v7324;

    // 0x142a8012a: add r8, r11
    r8 = v7332;

    // 0x142a8013e: mov r10, rbx
    r10 = v7208;

    // 0x142a80145: add rcx, rax
    rcx = v7350;

    // 0x142a80156: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x142a8016c: mov r9, qword ptr [rbp - 0x90]
    r9 = v3392;

    // 0x142a80176: mov r8, qword ptr [rbp - 0x70]
    r8 = v3366;

    // 0x142a8017a: sub r8, rdi
    r8 = t78;

    // 0x142a80180: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3197;

    // 0x142a80184: or rcx, qword ptr [rbp - 0x28]
    rcx = v7437;

    // 0x142a8018d: mov r14, rcx
    r14 = v7439;

    // 0x142a80197: mov rax, qword ptr [rbp - 0x40]
    rax = v6583;

    // 0x142a8019b: mov r13, qword ptr [rbp - 0x48]
    r13 = v6744;

    // 0x142a8019f: or rax, r13
    rax = v7477;

    // 0x142a801a2: mov rcx, rax
    rcx = v7479;

    // 0x142a801a5: or rcx, rbx
    rcx = v7468;

    // 0x142a801ac: imul r8, rcx
    r8 = v7422;

    // 0x142a801ba: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t79;

    // 0x142a801c2: sub rcx, rdi
    rcx = t80;

    // 0x142a801c5: add rdi, r8
    rdi = t81;

    // 0x142a801c8: sub rcx, r8
    rcx = t82;

    // 0x142a801cb: mov r12, qword ptr [rbp - 0x20]
    r12 = v7064;

    // 0x142a801cf: or r10, r12
    r10 = v7540;

    // 0x142a801d6: add rcx, rdi
    rcx = v7524;

    // 0x142a801d9: mov r15, qword ptr [rbp - 0x118]
    r15 = v3379;

    // 0x142a801e0: sub r15, rsi
    r15 = t83;

    // 0x142a801ed: add r15, rdi
    r15 = t84;

    // 0x142a801f0: imul r14, r15
    r14 = v7573;

    // 0x142a801f4: lea r11, [rsi + r14]
    r11 = t85;

    // 0x142a801f8: sub rdx, r11
    rdx = t86;

    // 0x142a80205: add r8, rdx
    r8 = t87;

    // 0x142a8021f: sub rdx, r8
    rdx = v7613;

    // 0x142a80225: sub r15, r8
    r15 = v7573;

    // 0x142a8022b: sub rdx, r14
    rdx = t88;

    // 0x142a80232: sub rdx, r15
    rdx = v7649;

    // 0x142a8023f: add rdx, rsi
    rdx = t89;

    // 0x142a80242: add r8, r11
    r8 = v7585;

    // 0x142a80245: add r8, r15
    r8 = v7679;

    // 0x142a80252: add rsi, r8
    rsi = t90;

    // 0x142a80259: add rsi, rdx
    rsi = v7697;

    // 0x142a8025c: mov rdx, r9
    rdx = v7416;

    // 0x142a80267: mov r9, r10
    r9 = v7542;

    // 0x142a8026e: add rdi, rdx
    rdi = v7717;

    // 0x142a80271: mov r10, qword ptr [rbp - 0x100]
    r10 = v4377;

    // 0x142a80278: or r10, qword ptr [rbp - 0x108]
    r10 = v4264;

    // 0x142a8028d: mov r11, qword ptr [rbp - 0x98]
    r11 = v3405;

    // 0x142a80294: imul r8, r11
    r8 = t91;

    // 0x142a80298: or r10, qword ptr [rbp - 0x110]
    r10 = v4162;

    // 0x142a8029f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x142a802a6: mov r14, qword ptr [rbp - 8]
    r14 = v7375;

    // 0x142a802b9: setne cl
    rcx = t92;

    // 0x142a802bc: or cl, byte ptr [rbp - 0x30]
    rcx = t93;

    // 0x142a802c3: or r15, r13
    r15 = v7831;

    // 0x142a802c6: mov rcx, r15
    rcx = v7833;

    // 0x142a802c9: imul rcx, r11
    rcx = v7761;

    // 0x142a802d7: imul rsi, rcx
    rsi = t94;

    // 0x142a802db: add rsi, r8
    rsi = t95;

    // 0x142a802e8: imul rdi, r11
    rdi = t96;

    // 0x142a802ec: imul rcx, rdx
    rcx = t97;

    // 0x142a802f0: add rcx, rdi
    rcx = t98;

    // 0x142a802f7: add rcx, rsi
    rcx = v7852;

    // 0x142a802fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6184;

    // 0x142a80302: mov rcx, rdi
    rcx = v7901;

    // 0x142a80305: or rcx, r12
    rcx = v7540;

    // 0x142a80308: mov r8, qword ptr [rbp - 0x50]
    r8 = v6334;

    // 0x142a8030c: or rcx, r8
    rcx = v7912;

    // 0x142a8030f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3167;

    // 0x142a80316: or rcx, rsi
    rcx = v7921;

    // 0x142a80319: or rcx, rax
    rcx = v7479;

    // 0x142a8031c: mov rax, qword ptr [rbp - 0x128]
    rax = v2954;

    // 0x142a80323: or rsi, rax
    rsi = v7937;

    // 0x142a80326: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3063;

    // 0x142a8032d: or rax, rdx
    rax = v7946;

    // 0x142a80330: or rax, rcx
    rax = v7930;

    // 0x142a80333: or rax, qword ptr [rbp - 0x10]
    rax = v7208;

    // 0x142a8034f: add rax, rcx
    rax = v7975;

    // 0x142a80361: mov rax, rsi
    rax = v7939;

    // 0x142a80364: or rax, rdx
    rax = v7946;

    // 0x142a80367: or rax, rdi
    rax = v7901;

    // 0x142a8036a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2831;

    // 0x142a8038e: mov r12, rax
    r12 = v8018;

    // 0x142a8039c: add r13, rax
    r13 = v8034;

    // 0x142a8039f: add r13, qword ptr [rbp - 0xe0]
    r13 = v5397;

    // 0x142a803aa: mov rcx, r8
    rcx = v7912;

    // 0x142a803b7: imul r11, qword ptr [rbp - 0x18]
    r11 = v8071;

    // 0x142a803d2: or rcx, rdi
    rcx = v7901;

    // 0x142a803d5: or rcx, qword ptr [rbp - 0x78]
    rcx = v3197;

    // 0x142a803e3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3444;

    // 0x142a803e7: imul rdi, rdx
    rdi = t99;

    // 0x142a803eb: mov rax, qword ptr [rbp - 0x58]
    rax = v3335;

    // 0x142a803ef: sub rdx, rax
    rdx = t100;

    // 0x142a803f2: imul rcx, rdx
    rcx = v8120;

    // 0x142a803f6: add rax, rcx
    rax = t101;

    // 0x142a803fd: sub rdi, rax
    rdi = t102;

    // 0x142a80400: mov rax, qword ptr [rbp - 0x40]
    rax = v6583;

    // 0x142a80408: add rcx, rdi
    rcx = v8128;

    // 0x142a8040b: sub rdx, rcx
    rdx = t103;

    // 0x142a8040e: mov r14d, dword ptr [rbp - 0xa8]
    r14 = t104;

    // 0x142a80415: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3431;

    // 0x142a8041c: sub rsi, r14
    rsi = t105;

    // 0x142a8041f: mov r8, qword ptr [rbp - 0x48]
    r8 = v6744;

    // 0x142a80427: sub r11, r9
    r11 = v8073;

    // 0x142a8043b: mov rcx, rax
    rcx = v8159;

    // 0x142a8043e: sub r11, r9
    r11 = v8200;

    // 0x142a80448: mov rax, r8
    rax = v8194;

    // 0x142a8044b: or rax, qword ptr [rbp - 0x20]
    rax = v7064;

    // 0x142a8044f: or rax, rcx
    rax = v8222;

    // 0x142a80452: mov r8, rcx
    r8 = v8222;

    // 0x142a80455: or rax, qword ptr [rbp - 0x10]
    rax = v7208;

    // 0x142a80459: or rbx, rax
    rbx = v7468;

    // 0x142a8045c: imul rbx, rsi
    rbx = v8186;

    // 0x142a80460: add rbx, r14
    rbx = t106;

    // 0x142a80463: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x142a8047f: mov r14, qword ptr [rbp - 0x38]
    r14 = v2831;

    // 0x142a80495: add r12, rbx
    r12 = v8307;

    // 0x142a8049c: add r14, qword ptr [rbp - 0x88]
    r14 = v8034;

    // 0x142a804a3: add r12, r13
    r12 = v8065;

    // 0x142a804a6: sub r14, r13
    r14 = v8329;

    // 0x142a804ad: add r14, r12
    r14 = v8337;

    // 0x142a804b0: mov r12, rcx
    r12 = v8288;

    // 0x142a804ba: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6854;

    // 0x142a804c1: mov rax, rcx
    rax = v8378;

    // 0x142a804c4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8132;

    // 0x142a804c8: sub rax, rsi
    rax = t107;

    // 0x142a804cb: add rsi, rdi
    rsi = v8382;

    // 0x142a804ce: sub rax, rdi
    rax = v8384;

    // 0x142a804d1: add rsi, rdx
    rsi = v8392;

    // 0x142a804d4: sub rax, rdx
    rax = v8400;

    // 0x142a804d7: mov r14, qword ptr [rbp - 0x60]
    r14 = v7542;

    // 0x142a804df: add rax, rsi
    rax = v8408;

    // 0x142a804f8: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3457;

    // 0x142a804ff: imul rdx, rbx
    rdx = t108;

    // 0x142a80503: mov rsi, r15
    rsi = v7833;

    // 0x142a80506: imul rsi, rbx
    rsi = v8453;

    // 0x142a80514: imul rdi, rsi
    rdi = t109;

    // 0x142a80518: add rdi, rdx
    rdi = t110;

    // 0x142a8051b: imul rsi, rax
    rsi = t111;

    // 0x142a80529: imul rax, rbx
    rax = t112;

    // 0x142a8052d: add rsi, rax
    rsi = t113;

    // 0x142a80534: add rsi, rdi
    rsi = v8471;

    // 0x142a8054d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3470;

    // 0x142a80554: imul rdx, rdi
    rdx = t114;

    // 0x142a80558: imul r15, rdi
    r15 = v8524;

    // 0x142a80566: imul rsi, r15
    rsi = t115;

    // 0x142a8056a: add rsi, rdx
    rsi = t116;

    // 0x142a80577: imul rdx, rdi
    rdx = t117;

    // 0x142a8057b: imul r15, rax
    r15 = t118;

    // 0x142a8057f: add r15, rdx
    r15 = t119;

    // 0x142a80586: add r15, rsi
    r15 = v8540;

    // 0x142a80591: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3483;

    // 0x142a80598: sub rdx, rbx
    rdx = t120;

    // 0x142a8059b: imul rdx, qword ptr [rbp - 0x70]
    rdx = v8591;

    // 0x142a805a0: sub rcx, rbx
    rcx = t121;

    // 0x142a805a3: sub rcx, rdx
    rcx = t122;

    // 0x142a805aa: add rcx, rdx
    rcx = v8599;

    // 0x142a805ad: add rcx, rbx
    rcx = t123;

    // 0x142a805b8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5833;

    // 0x142a805bc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6213;

    // 0x142a805d8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6314;

    // 0x142a805e2: sub rdx, rax
    rdx = v8678;

    // 0x142a805e5: mov rsi, rdx
    rsi = v8686;

    // 0x142a80600: add rcx, rax
    rcx = v8710;

    // 0x142a80610: add rax, rdx
    rax = v8728;

    // 0x142a80625: imul rax, qword ptr [rbp - 0x18]
    rax = v8755;

    // 0x142a8062a: sub r11, r10
    r11 = v8224;

    // 0x142a8063f: sub r11, rdx
    r11 = v8761;

    // 0x142a8065b: add rax, qword ptr [rbp - 0x30]
    rax = v8805;

    // 0x142a8065f: add rax, r9
    rax = v8813;

    // 0x142a80662: add rax, r10
    rax = v8821;

    // 0x142a80665: add rax, rdx
    rax = v8829;

    // 0x142a80668: add rax, rsi
    rax = v8837;

    // 0x142a80683: pop rbp
    rbp = v2057;

    // 0x140f7c9ad: mov rbp, rsp
    rbp = v8884;

    // 0x140f7c9b7: mov rax, qword ptr [r12 + 0xa8]
    rax = v7985;

    // 0x140f7c9c3: mov r8, qword ptr [r12 + 0x198]
    r8 = v8736;

    // 0x140f7c9e2: mov rcx, rdi
    rcx = v8923;

    // 0x140f7c9e5: mov rdx, rdi
    rdx = v8923;

    // 0x140f7ca33: or rax, rsi
    rax = v9053;

    // 0x140f7caa1: mov r9, r12
    r9 = v8365;

    // 0x140f7caac: mov r12, r10
    r12 = v9188;

    // 0x140f7cab6: mov r10, qword ptr [r9]
    r10 = v7776;

    // 0x140f7cac0: mov r10, qword ptr [r9 + 8]
    r10 = v7553;

    // 0x140f7cacb: mov r10, qword ptr [r9 + 0x30]
    r10 = v7709;

    // 0x140f7cad6: mov r10, qword ptr [r9 + 0x48]
    r10 = v7740;

    // 0x140f7cade: mov r10, qword ptr [r9 + 0x50]
    r10 = v7882;

    // 0x140f7cae9: mov r10, qword ptr [r9 + 0x88]
    r10 = v2058;

    // 0x140f7caf7: mov r10, qword ptr [r9 + 0xc0]
    r10 = v2390;

    // 0x140f7cb05: mov r10, qword ptr [r9 + 0xe8]
    r10 = v8280;

    // 0x140f7cb13: mov r10, qword ptr [r9 + 0xf0]
    r10 = v8357;

    // 0x140f7cb21: mov r10, qword ptr [r9 + 0xf8]
    r10 = v8430;

    // 0x140f7cb2f: mov r10, qword ptr [r9 + 0x100]
    r10 = v8501;

    // 0x140f7cb3d: mov r10, qword ptr [r9 + 0x120]
    r10 = v8570;

    // 0x140f7cb4b: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x140f7cb59: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x140f7cb67: mov r10, qword ptr [r9 + 0x170]
    r10 = v8631;

    // 0x140f7cb8c: mov r8, rsi
    r8 = v9439;

    // 0x140f7cbaa: mov rbx, r14
    rbx = v9051;

    // 0x140f7cbb0: or r9, rax
    r9 = v9492;

    // 0x140f7cbbe: mov rax, r10
    rax = v9517;

    // 0x140f7cbfb: or r8, rax
    r8 = v9621;

    // 0x140f7cc05: mov rax, r10
    rax = v9517;

    // 0x140f7cc08: mov r15, r10
    r15 = v9517;

    // 0x140f7cc12: mov r10, r12
    r10 = v9194;

    // 0x140f7cc34: mov r8, rax
    r8 = v9703;

    // 0x140f7cc57: or r9, rax
    r9 = v9754;

    // 0x140f7cc61: mov rax, r15
    rax = v9648;

    // 0x140f7cc8a: mov r8, rax
    r8 = v9832;

    // 0x140f7ccad: or r9, rax
    r9 = v9883;

    // 0x140f7ccb4: mov rax, r15
    rax = v9648;

    // 0x140f7ccda: mov r8, rax
    r8 = v9961;

    // 0x140f7ccfd: or r12, rax
    r12 = v10012;

    // 0x140f7cd00: mov rax, r15
    rax = v9648;

    // 0x140f7cd26: mov r9, rax
    r9 = v10079;

    // 0x140f7cd46: mov r8, rbx
    r8 = v9490;

    // 0x140f7cd4c: or r14, rax
    r14 = v10132;

    // 0x140f7cd4f: mov rax, r15
    rax = v9648;

    // 0x140f7cd91: or r11, rax
    r11 = v10250;

    // 0x140f7cda0: mov rsi, r15
    rsi = v9648;

    // 0x140f7cdb9: mov rax, rcx
    rax = v10317;

    // 0x140f7cddd: or r13, rax
    r13 = v10365;

    // 0x140f7cdf1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8919;

    // 0x140f7ce43: mov rax, r8
    rax = v10484;

    // 0x140f7ce46: xor rax, r9
    rax = v10486;

    // 0x140f7ce4d: mov rcx, rax
    rcx = v10497;

    // 0x140f7ce54: mov r10, rax
    r10 = v10497;

    // 0x140f7ce5b: shr r10, cl
    r10 = v10512;

    // 0x140f7ce7c: mov rdx, r8
    rdx = v10484;

    // 0x140f7ce7f: xor rdx, rax
    rdx = v10547;

    // 0x140f7ce86: mov rcx, rdx
    rcx = v10558;

    // 0x140f7ce8d: mov r9, rdx
    r9 = v10558;

    // 0x140f7cea1: mov rdi, r10
    rdi = v10543;

    // 0x140f7cebb: mov rax, r8
    rax = v10484;

    // 0x140f7cec5: xor rax, r10
    rax = v10616;

    // 0x140f7cecc: mov rcx, rax
    rcx = v10638;

    // 0x140f7ced3: mov r9, rax
    r9 = v10638;

    // 0x140f7cefa: or rcx, rdx
    rcx = v10609;

    // 0x140f7cf0a: xor r8, rdx
    r8 = v10721;

    // 0x140f7cf11: mov rcx, r8
    rcx = v10730;

    // 0x140f7cf18: mov r10, r8
    r10 = v10730;

    // 0x140f7cf39: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9499;

    // 0x140f7cf3d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9529;

    // 0x140f7cf4c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9628;

    // 0x140f7cf53: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9658;

    // 0x140f7cf65: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9761;

    // 0x140f7cf6c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9789;

    // 0x140f7cf7e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9890;

    // 0x140f7cf82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9918;

    // 0x140f7cf8e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10036;

    // 0x140f7cf9d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10156;

    // 0x140f7cfac: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10285;

    // 0x140f7cfc2: imul rbx, rcx
    rbx = v10528;

    // 0x140f7cfc6: mov rdi, rcx
    rdi = v10904;

    // 0x140f7cfc9: mov r8, qword ptr [rbp - 0x28]
    r8 = v8906;

    // 0x140f7cfd6: lea rax, [r15 + r13]
    rax = v10381;

    // 0x140f7cfda: sub rsi, r15
    rsi = v10935;

    // 0x140f7cfea: mov r11, qword ptr [rbp - 0x10]
    r11 = v10433;

    // 0x140f7d000: mov r9, qword ptr [rbp - 0x30]
    r9 = v8919;

    // 0x140f7d007: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10457;

    // 0x140f7d00b: mov rax, rbx
    rax = v10982;

    // 0x140f7d01e: mov rax, r8
    rax = v10917;

    // 0x140f7d03b: imul rdx, rdi
    rdx = v10996;

    // 0x140f7d074: mov r15, rbx
    r15 = v10982;

    // 0x140f7d077: mov rdx, rbx
    rdx = v10982;

    // 0x140f7d09a: mov r8, rdi
    r8 = v10915;

    // 0x140f7d09d: imul rsi, rdi
    rsi = v11111;

    // 0x140f7d0b1: mov rcx, rbx
    rcx = v10982;

    // 0x140f7d0d4: imul rdi, r8
    rdi = v11172;

    // 0x140f7d0d8: mov r12, r8
    r12 = v11137;

    // 0x140f7d0ed: mov r13, r11
    r13 = v10963;

    // 0x140f7d0fb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9246;

    // 0x140f7d105: mov r9, r10
    r9 = v10969;

    // 0x140f7d108: mov r14, r10
    r14 = v10969;

    // 0x140f7d136: or rsi, r9
    rsi = v11248;

    // 0x140f7d139: mov r8, r14
    r8 = v11257;

    // 0x140f7d143: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9324;

    // 0x140f7d17c: or r8, rdx
    r8 = v11416;

    // 0x140f7d194: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8919;

    // 0x140f7d1bb: imul rdx, r12
    rdx = v11482;

    // 0x140f7d1f5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9311;

    // 0x140f7d1fc: mov rax, r9
    rax = v11564;

    // 0x140f7d1ff: xor rax, rsi
    rax = v11562;

    // 0x140f7d206: mov rcx, rax
    rcx = v11575;

    // 0x140f7d20d: mov rdx, rax
    rdx = v11575;

    // 0x140f7d224: mov r8, r9
    r8 = v11564;

    // 0x140f7d227: xor r8, rdi
    r8 = v11611;

    // 0x140f7d22e: mov rcx, r8
    rcx = v11622;

    // 0x140f7d235: mov rax, r8
    rax = v11622;

    // 0x140f7d257: mov r8, r9
    r8 = v11564;

    // 0x140f7d25a: mov r10, r9
    r10 = v11564;

    // 0x140f7d25d: xor r8, rdi
    r8 = v11673;

    // 0x140f7d264: mov rcx, r8
    rcx = v11686;

    // 0x140f7d26b: mov r9, r8
    r9 = v11686;

    // 0x140f7d2a3: mov r8, r10
    r8 = v11677;

    // 0x140f7d2a6: xor r8, rdi
    r8 = v11752;

    // 0x140f7d2ad: mov rcx, r8
    rcx = v11763;

    // 0x140f7d2b4: mov r9, r8
    r9 = v11763;

    // 0x140f7d2e8: mov r8, r10
    r8 = v11677;

    // 0x140f7d2eb: xor r8, rdx
    r8 = v11835;

    // 0x140f7d2f2: mov rcx, r8
    rcx = v11846;

    // 0x140f7d2f9: mov r9, r8
    r9 = v11846;

    // 0x140f7d337: mov r10, rdx
    r10 = v11914;

    // 0x140f7d33a: xor r10, r8
    r10 = v11918;

    // 0x140f7d341: mov rcx, r10
    rcx = v11929;

    // 0x140f7d348: mov r9, r10
    r9 = v11929;

    // 0x140f7d369: mov r8, rdx
    r8 = v11914;

    // 0x140f7d36c: xor r8, rdi
    r8 = v11980;

    // 0x140f7d373: mov rcx, r8
    rcx = v11991;

    // 0x140f7d37a: mov rsi, r8
    rsi = v11991;

    // 0x140f7d398: mov r8, rdx
    r8 = v11914;

    // 0x140f7d39b: xor r8, rdi
    r8 = v12038;

    // 0x140f7d3a2: mov rcx, r8
    rcx = v12049;

    // 0x140f7d3a9: mov r10, r8
    r10 = v12049;

    // 0x140f7d3c0: mov r11, rcx
    r11 = v12080;

    // 0x140f7d3e1: mov r10, rcx
    r10 = v12120;

    // 0x140f7d3eb: mov rcx, rbx
    rcx = v11463;

    // 0x140f7d3f6: mov r13, rcx
    r13 = v12140;

    // 0x140f7d402: mov rcx, rax
    rcx = v11965;

    // 0x140f7d408: mov r14, rcx
    r14 = v12179;

    // 0x140f7d419: sub r8, rax
    r8 = v12200;

    // 0x140f7d41c: imul r8, rsi
    r8 = v12202;

    // 0x140f7d420: mov rcx, r11
    rcx = v12087;

    // 0x140f7d433: mov r10, rdx
    r10 = v11914;

    // 0x140f7d436: xor r10, rsi
    r10 = v12225;

    // 0x140f7d43d: mov rcx, r10
    rcx = v12236;

    // 0x140f7d444: mov r11, r10
    r11 = v12236;

    // 0x140f7d477: mov rdi, rsi
    rdi = v12307;

    // 0x140f7d488: xor rdx, rsi
    rdx = v12327;

    // 0x140f7d48f: mov rcx, rdx
    rcx = v12336;

    // 0x140f7d496: mov r10, rdx
    r10 = v12336;

    // 0x140f7d4ae: mov r11, r14
    r11 = v12187;

    // 0x140f7d4c8: add r8, rcx
    r8 = v12210;

    // 0x140f7d4cb: sub r11, rcx
    r11 = v12396;

    // 0x140f7d4d8: mov r12, qword ptr [rbp - 0x90]
    r12 = v9220;

    // 0x140f7d4df: mov rsi, r12
    rsi = v12444;

    // 0x140f7d4e2: xor rsi, rdx
    rsi = t124;

    // 0x140f7d4e5: imul rsi, rdx
    rsi = t125;

    // 0x140f7d4e9: mov rcx, rsi
    rcx = v12455;

    // 0x140f7d4ec: shr rcx, 0x3c
    rcx = t126;

    // 0x140f7d4f0: mov r9, rsi
    r9 = v12455;

    // 0x140f7d4f3: shr r9, 0x20
    r9 = t127;

    // 0x140f7d4f7: shr r9, cl
    r9 = t128;

    // 0x140f7d4fa: xor r9, rsi
    r9 = t129;

    // 0x140f7d507: mov rbx, r12
    rbx = v12444;

    // 0x140f7d50a: xor rbx, r10
    rbx = t130;

    // 0x140f7d50d: imul rbx, r10
    rbx = t131;

    // 0x140f7d511: mov rcx, rbx
    rcx = v12502;

    // 0x140f7d514: shr rcx, 0x3c
    rcx = t132;

    // 0x140f7d518: mov rsi, rbx
    rsi = v12502;

    // 0x140f7d51b: shr rsi, 0x20
    rsi = t133;

    // 0x140f7d51f: shr rsi, cl
    rsi = t134;

    // 0x140f7d522: imul r9, rdx
    r9 = t135;

    // 0x140f7d526: xor rsi, rbx
    rsi = t136;

    // 0x140f7d529: imul rsi, r10
    rsi = t137;

    // 0x140f7d52d: xor rsi, r9
    rsi = t138;

    // 0x140f7d53a: mov r10, r12
    r10 = v12444;

    // 0x140f7d53d: xor r10, rdx
    r10 = t139;

    // 0x140f7d540: imul r10, rdx
    r10 = t140;

    // 0x140f7d544: mov rcx, r10
    rcx = v12564;

    // 0x140f7d547: shr rcx, 0x3c
    rcx = t141;

    // 0x140f7d54b: mov rbx, r10
    rbx = v12564;

    // 0x140f7d54e: shr rbx, 0x20
    rbx = t142;

    // 0x140f7d552: shr rbx, cl
    rbx = t143;

    // 0x140f7d55f: xor rcx, rsi
    rcx = t144;

    // 0x140f7d562: xor rbx, r10
    rbx = t145;

    // 0x140f7d565: imul rbx, rdx
    rbx = t146;

    // 0x140f7d569: xor rbx, r9
    rbx = t147;

    // 0x140f7d576: xor rdx, rbx
    rdx = t148;

    // 0x140f7d579: or rdx, rcx
    rdx = t149;

    // 0x140f7d586: mov r10, r12
    r10 = v12444;

    // 0x140f7d589: xor r10, rsi
    r10 = t150;

    // 0x140f7d58c: imul r10, rsi
    r10 = t151;

    // 0x140f7d590: mov rcx, r10
    rcx = v12647;

    // 0x140f7d593: shr rcx, 0x3c
    rcx = t152;

    // 0x140f7d597: mov rbx, r10
    rbx = v12647;

    // 0x140f7d59a: shr rbx, 0x20
    rbx = t153;

    // 0x140f7d59e: shr rbx, cl
    rbx = t154;

    // 0x140f7d5a1: xor rbx, r10
    rbx = t155;

    // 0x140f7d5a4: imul rbx, rsi
    rbx = t156;

    // 0x140f7d5a8: xor rbx, r9
    rbx = t157;

    // 0x140f7d5b5: xor rcx, rbx
    rcx = t158;

    // 0x140f7d5bb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9084;

    // 0x140f7d5dc: or rcx, rdx
    rcx = t159;

    // 0x140f7d5df: sete sil
    rsi = t160;

    // 0x140f7d5f3: mov rbx, r12
    rbx = v12444;

    // 0x140f7d5f6: xor rbx, rsi
    rbx = t161;

    // 0x140f7d5f9: imul rbx, rsi
    rbx = t162;

    // 0x140f7d5fd: mov rcx, rbx
    rcx = v12786;

    // 0x140f7d600: shr rcx, 0x3c
    rcx = t163;

    // 0x140f7d604: mov rdx, rbx
    rdx = v12786;

    // 0x140f7d607: shr rdx, 0x20
    rdx = t164;

    // 0x140f7d60b: shr rdx, cl
    rdx = t165;

    // 0x140f7d60e: xor rdx, rbx
    rdx = t166;

    // 0x140f7d611: imul rdx, rsi
    rdx = t167;

    // 0x140f7d615: xor rdx, r9
    rdx = t168;

    // 0x140f7d61f: lea rcx, [r11 + rdx]
    rcx = t169;

    // 0x140f7d623: sub rcx, r10
    rcx = v12844;

    // 0x140f7d630: add r13, rcx
    r13 = t170;

    // 0x140f7d637: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9207;

    // 0x140f7d63e: add rcx, rax
    rcx = v12868;

    // 0x140f7d64d: add rbx, rcx
    rbx = v12889;

    // 0x140f7d650: sub r11, rcx
    r11 = v12434;

    // 0x140f7d65d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10484;

    // 0x140f7d664: xor rdx, rsi
    rdx = v12909;

    // 0x140f7d66b: mov rcx, rdx
    rcx = v12920;

    // 0x140f7d672: mov r14, rdx
    r14 = v12920;

    // 0x140f7d694: sub r14, rax
    r14 = v12970;

    // 0x140f7d697: mov rax, r14
    rax = v12977;

    // 0x140f7d69d: sub rax, r10
    rax = v12987;

    // 0x140f7d6a0: sub rax, r13
    rax = v12995;

    // 0x140f7d6a3: mov r9, qword ptr [rbp - 0x100]
    r9 = v11137;

    // 0x140f7d6aa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10433;

    // 0x140f7d6b3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8919;

    // 0x140f7d6c2: mov r13, rdx
    r13 = v13033;

    // 0x140f7d6c9: add rbx, rcx
    rbx = v12893;

    // 0x140f7d6cc: sub rax, rcx
    rax = v13003;

    // 0x140f7d6e0: add rcx, rbx
    rcx = v13052;

    // 0x140f7d6e3: mov r10, rcx
    r10 = v13082;

    // 0x140f7d6ea: mov r11, qword ptr [rbp - 0x18]
    r11 = v9246;

    // 0x140f7d6f1: mov rcx, r12
    rcx = v12444;

    // 0x140f7d6f4: sub rcx, rax
    rcx = t171;

    // 0x140f7d6fa: mov r12b, byte ptr [rbp - 1]
    r12 = t172;

    // 0x140f7d707: or rbx, r9
    rbx = v13130;

    // 0x140f7d70a: imul rcx, rbx
    rcx = v13109;

    // 0x140f7d70e: add rcx, rax
    rcx = t173;

    // 0x140f7d71e: mov rax, qword ptr [rbp - 0xb0]
    rax = v9233;

    // 0x140f7d725: sub rax, rsi
    rax = t174;

    // 0x140f7d732: add r8, rax
    r8 = t175;

    // 0x140f7d742: imul r8, rbx
    r8 = v13177;

    // 0x140f7d74d: add rax, r8
    rax = t176;

    // 0x140f7d757: mov r8, qword ptr [rbp - 0x110]
    r8 = v10857;

    // 0x140f7d75e: sub r11, r8
    r11 = v13103;

    // 0x140f7d765: mov r11, qword ptr [rbp - 0x48]
    r11 = v12757;

    // 0x140f7d769: or r11, qword ptr [rbp - 0x38]
    r11 = v12724;

    // 0x140f7d774: or r11, r13
    r11 = v13039;

    // 0x140f7d777: mov rsi, r9
    rsi = v13015;

    // 0x140f7d77a: or rsi, r11
    rsi = v13266;

    // 0x140f7d780: or r12b, dl
    r12 = t172;

    // 0x140f7d783: mov r13d, r12d
    r13 = t177;

    // 0x140f7d78d: mov r12, qword ptr [rbp - 0x120]
    r12 = v9186;

    // 0x140f7d7a6: mov r15, qword ptr [rbp - 0x20]
    r15 = v12159;

    // 0x140f7d7aa: or r15, qword ptr [rbp - 0x40]
    r15 = v13338;

    // 0x140f7d7b2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8906;

    // 0x140f7d7b6: imul r15, rdi
    r15 = v13358;

    // 0x140f7d7e3: mov r13, rsi
    r13 = v13275;

    // 0x140f7d7ea: or r13, rcx
    r13 = v13404;

    // 0x140f7d7ed: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13227;

    // 0x140f7d7f5: add rdx, r8
    rdx = v13225;

    // 0x140f7d7fd: or r11, rcx
    r11 = v13404;

    // 0x140f7d80e: mov r10, qword ptr [rbp - 0x128]
    r10 = v9259;

    // 0x140f7d815: imul rcx, r10
    rcx = t178;

    // 0x140f7d819: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10887;

    // 0x140f7d81d: sub r10, rdx
    r10 = v13458;

    // 0x140f7d824: sub rcx, rdx
    rcx = v13460;

    // 0x140f7d827: add rdx, r10
    rdx = v13474;

    // 0x140f7d82a: sub rcx, r10
    rcx = v13478;

    // 0x140f7d831: add rcx, rdx
    rcx = v13486;

    // 0x140f7d839: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9272;

    // 0x140f7d840: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10842;

    // 0x140f7d844: sub rcx, rdx
    rcx = v13525;

    // 0x140f7d84b: add rcx, rdx
    rcx = v13527;

    // 0x140f7d875: add rax, rdx
    rax = v13572;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    rax = t179;

    // 0x140f7d886: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9298;

    // 0x140f7d88d: sub rcx, rax
    rcx = t180;

    // 0x140f7d890: imul rcx, rbx
    rcx = v13604;

    // 0x140f7d894: add rcx, rax
    rcx = t181;

    // 0x140f7d89f: mov r8, qword ptr [rbp - 0x50]
    r8 = v12179;

    // 0x140f7d8b7: add r15, qword ptr [rbp - 0x78]
    r15 = v13647;

    // 0x140f7d8bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13340;

    // 0x140f7d8bf: imul r15, rcx
    r15 = v13655;

    // 0x140f7d8cd: imul rsi, rcx
    rsi = v13669;

    // 0x140f7d8e1: imul rax, rcx
    rax = v13677;

    // 0x140f7d8e9: mov rax, rcx
    rax = v13663;

    // 0x140f7d8f6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9311;

    // 0x140f7d913: add r10, rdx
    r10 = v13706;

    // 0x140f7d93a: add rax, rdx
    rax = v13730;

    // 0x140f7d93d: add rcx, rdx
    rcx = v13730;

    // 0x140f7d940: mov rdx, rax
    rdx = v13746;

    // 0x140f7d943: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13248;

    // 0x140f7d94e: sub rcx, rdx
    rcx = v13754;

    // 0x140f7d951: add rcx, qword ptr [rbp - 0x88]
    rcx = v11432;

    // 0x140f7d958: add r10, rdx
    r10 = v13766;

    // 0x140f7d95b: sub rax, rdx
    rax = v13746;

    // 0x140f7d95e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13033;

    // 0x140f7d966: add r10, rcx
    r10 = v13804;

    // 0x140f7d969: sub rax, rcx
    rax = v13794;

    // 0x140f7d96c: mov r11, r9
    r11 = v13015;

    // 0x140f7d973: add rax, r10
    rax = v13808;

    // 0x140f7d988: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9324;

    // 0x140f7d98f: imul rax, rcx
    rax = t182;

    // 0x140f7d993: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10872;

    // 0x140f7d99a: sub rcx, rdx
    rcx = v13851;

    // 0x140f7d99d: mov r9, qword ptr [rbp - 0x18]
    r9 = v13438;

    // 0x140f7d9a5: sub rax, rdx
    rax = v13853;

    // 0x140f7d9a8: add rdx, rcx
    rdx = v13869;

    // 0x140f7d9ab: sub rax, rcx
    rax = v13873;

    // 0x140f7d9b2: add rax, rdx
    rax = v13881;

    // 0x140f7d9c7: mov r10, qword ptr [rbp - 0x140]
    r10 = v9337;

    // 0x140f7d9ce: imul rax, r10
    rax = t183;

    // 0x140f7d9d6: add rax, r10
    rax = v13922;

    // 0x140f7d9eb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9350;

    // 0x140f7d9f2: imul rax, rcx
    rax = t184;

    // 0x140f7d9f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10808;

    // 0x140f7d9fd: sub rcx, rdx
    rcx = v13953;

    // 0x140f7da04: sub rax, rdx
    rax = v13955;

    // 0x140f7da07: add rdx, rcx
    rdx = v13969;

    // 0x140f7da0a: sub rax, rcx
    rax = v13973;

    // 0x140f7da11: add rax, rdx
    rax = v13981;

    // 0x140f7da1c: mov rax, qword ptr [rbp - 0x148]
    rax = v9363;

    // 0x140f7da23: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10791;

    // 0x140f7da2a: sub rax, rcx
    rax = v14020;

    // 0x140f7da31: add rax, rcx
    rax = v14022;

    // 0x140f7da3c: mov rax, qword ptr [rbp - 0x150]
    rax = v9376;

    // 0x140f7da43: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10825;

    // 0x140f7da4a: sub rax, rcx
    rax = v14055;

    // 0x140f7da51: add rax, rcx
    rax = v14057;

    // 0x140f7da5c: mov rax, qword ptr [rbp - 0x158]
    rax = v9389;

    // 0x140f7da63: sub rax, r10
    rax = t185;

    // 0x140f7da66: imul rax, qword ptr [rbp - 0x90]
    rax = v14092;

    // 0x140f7da6e: add rax, r10
    rax = t186;

    // 0x140f7da83: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8919;

    // 0x140f7daa1: mov r10, rdi
    r10 = v13764;

    // 0x140f7daa7: sub r14, rcx
    r14 = v14166;

    // 0x140f7dabb: add r15, rcx
    r15 = v14192;

    // 0x140f7dacf: add rcx, rax
    rcx = v14218;

    // 0x140f7dafa: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9285;

    // 0x140f7db01: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9207;

    // 0x140f7db0b: add rcx, rdx
    rcx = v14268;

    // 0x140f7db23: add rdx, qword ptr [rbp - 0xf8]
    rdx = t187;

    // 0x140f7db2a: sub rdx, r8
    rdx = v14306;

    // 0x140f7db37: add rdi, rdx
    rdi = t188;

    // 0x140f7db3f: add r8, rax
    r8 = v14243;

    // 0x140f7db4f: add rax, rdi
    rax = v14346;

    // 0x140f7db80: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13685;

    // 0x140f7db8b: sub rdi, rax
    rdi = v14398;

    // 0x140f7db9f: sub rdi, rcx
    rdi = v14412;

    // 0x140f7dba2: mov r8, rdi
    r8 = v14434;

    // 0x140f7dbb9: add rsi, rax
    rsi = v14458;

    // 0x140f7dbbc: add rsi, rcx
    rsi = v14466;

    // 0x140f7dbbf: add rsi, rdi
    rsi = v14474;

    // 0x140f7dbd0: pop rbp
    rbp = v8879;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14354;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14377;

    // 0x14038d65a: mov rsp, r12
    rsp = v13301;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;

    // 0x14038d691: mov r12, rsp
    r12 = v15321;

    // 0x140541ee8: mov rbp, rsp
    rbp = v15413;

    // 0x140541f0c: mov rsi, r13
    rsi = v15437;

    // 0x140541f16: mov r9, r12
    r9 = v15330;

    // 0x140541f19: mov r12, r13
    r12 = v15437;

    // 0x140541f38: mov rbx, r10
    rbx = v15435;

    // 0x140541f3b: xor rbx, r11
    rbx = v15488;

    // 0x140541f42: mov rcx, rbx
    rcx = v15499;

    // 0x140541f49: mov rax, rbx
    rax = v15499;

    // 0x140541f57: or r8, rdi
    r8 = v15463;

    // 0x140541f6b: mov r11, r10
    r11 = v15435;

    // 0x140541f6e: xor r11, rdi
    r11 = v15553;

    // 0x140541f75: mov rcx, r11
    rcx = v15564;

    // 0x140541f7c: mov rdx, r11
    rdx = v15564;

    // 0x140541f9a: mov rdi, r10
    rdi = v15435;

    // 0x140541f9d: mov r15, r10
    r15 = v15435;

    // 0x140541fa4: xor rdi, r11
    rdi = v15611;

    // 0x140541fab: mov rcx, rdi
    rcx = v15635;

    // 0x140541fb2: mov rbx, rdi
    rbx = v15635;

    // 0x140541fd3: mov rdi, r10
    rdi = v15673;

    // 0x140541ff3: or rcx, r14
    rcx = v15666;

    // 0x140542007: mov r14, r15
    r14 = v15615;

    // 0x14054200a: xor r14, r11
    r14 = v15750;

    // 0x140542011: mov rcx, r14
    rcx = v15761;

    // 0x140542018: mov r15, r14
    r15 = v15761;

    // 0x140542047: imul rdi, rcx
    rdi = v15684;

    // 0x14054204b: mov rbx, rcx
    rbx = v15832;

    // 0x14054204e: mov rdx, qword ptr [r9 + 0x1a0]
    rdx = v15374;

    // 0x140542069: mov rax, r11
    rax = v15864;

    // 0x140542079: imul r11, rax
    r11 = v15886;

    // 0x1405420c9: mov rcx, qword ptr [r9]
    rcx = v15353;

    // 0x1405420fe: mov rdi, qword ptr [r9 + 0x100]
    rdi = v13932;

    // 0x140542139: or rsi, rdi
    rsi = v16101;

    // 0x14054213c: mov rdi, r10
    rdi = v15673;

    // 0x140542149: imul rdi, rbx
    rdi = v16142;

    // 0x140542151: mov r8, r15
    r8 = v16165;

    // 0x140542161: imul r8, rax
    r8 = v16185;

    // 0x14054217e: mov rsi, r14
    rsi = v15926;

    // 0x14054218b: mov r8, r14
    r8 = v15926;

    // 0x1405421a0: or rcx, rdi
    rcx = v16255;

    // 0x1405421a3: mov rsi, r10
    rsi = v15673;

    // 0x1405421a6: sub rsi, rcx
    rsi = v16308;

    // 0x1405421a9: imul rsi, rbx
    rsi = v16310;

    // 0x1405421ad: mov rdi, r15
    rdi = v16165;

    // 0x1405421b0: sub rdi, rcx
    rdi = v16322;

    // 0x1405421b3: add rcx, rsi
    rcx = v16318;

    // 0x1405421b9: imul rdi, rax
    rdi = v16340;

    // 0x1405421da: mov r11, rcx
    r11 = v16352;

    // 0x1405421dd: mov rsi, rcx
    rsi = v16352;

    // 0x1405421e7: mov rcx, r11
    rcx = v16398;

    // 0x1405421ee: mov r8, r11
    r8 = v16398;

    // 0x1405421fc: or r12, r13
    r12 = v16362;

    // 0x140542210: mov rdi, rsi
    rdi = v16389;

    // 0x14054221a: mov rcx, rdi
    rcx = v16463;

    // 0x140542221: mov r11, rdi
    r11 = v16463;

    // 0x14054225c: mov rbx, rsi
    rbx = v16389;

    // 0x14054225f: mov r14, rsi
    r14 = v16389;

    // 0x14054226d: mov rcx, rbx
    rcx = v16582;

    // 0x140542274: mov r11, rbx
    r11 = v16582;

    // 0x140542299: mov rcx, r14
    rcx = v16638;

    // 0x1405422a0: mov r15, r14
    r15 = v16638;

    // 0x1405422e0: mov r15, qword ptr [rbp - 0x90]
    r15 = v15843;

    // 0x1405422f4: mov r14, qword ptr [rbp - 0x88]
    r14 = v15926;

    // 0x1405422fb: mov rbx, r14
    rbx = v16748;

    // 0x1405422fe: xor rbx, rdx
    rbx = v16746;

    // 0x140542305: mov rcx, rbx
    rcx = v16759;

    // 0x14054230c: mov rsi, rbx
    rsi = v16759;

    // 0x140542316: imul rax, r10
    rax = v16503;

    // 0x14054231a: mov r13, rax
    r13 = v16788;

    // 0x140542335: mov rbx, r14
    rbx = v16748;

    // 0x140542338: mov r10, r14
    r10 = v16748;

    // 0x14054233b: xor rbx, rdi
    rbx = v16816;

    // 0x140542342: mov rcx, rbx
    rcx = v16829;

    // 0x140542349: mov rdx, rbx
    rdx = v16829;

    // 0x140542360: mov rax, r10
    rax = v16820;

    // 0x140542363: xor rax, r14
    rax = v16865;

    // 0x14054236a: mov rcx, rax
    rcx = v16876;

    // 0x140542371: mov rbx, rax
    rbx = v16876;

    // 0x140542393: mov rdi, r10
    rdi = v16820;

    // 0x140542396: xor rdi, rax
    rdi = v16927;

    // 0x14054239d: mov rcx, rdi
    rcx = v16938;

    // 0x1405423a4: mov r14, rdi
    r14 = v16938;

    // 0x1405423dc: imul rdi, qword ptr [rbp - 0x18]
    rdi = v17013;

    // 0x1405423f8: mov r13, rsi
    r13 = v17036;

    // 0x14054240d: mov rax, r10
    rax = v16820;

    // 0x140542410: xor rax, rsi
    rax = v17071;

    // 0x140542417: mov rcx, rax
    rcx = v17082;

    // 0x14054241e: mov rdi, rax
    rdi = v17082;

    // 0x14054244d: mov rbx, rax
    rbx = v17143;

    // 0x140542462: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16389;

    // 0x14054246d: mov rcx, rsi
    rcx = v17183;

    // 0x140542474: mov rdi, rsi
    rdi = v17183;

    // 0x14054247e: mov r9, qword ptr [rbp - 0x70]
    r9 = v16545;

    // 0x14054248f: mov r12, qword ptr [rbp - 8]
    r12 = v15845;

    // 0x1405424a7: mov rdx, r13
    rdx = v17053;

    // 0x1405424cd: sub rsi, r14
    rsi = v17279;

    // 0x1405424d8: add rsi, r14
    rsi = v17150;

    // 0x1405424db: sub rdx, rsi
    rdx = v17298;

    // 0x1405424e8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15435;

    // 0x1405424ec: xor rdi, r8
    rdi = v17356;

    // 0x1405424f3: mov rcx, rdi
    rcx = v17367;

    // 0x1405424fa: mov r14, rdi
    r14 = v17367;

    // 0x1405424fd: mov r10, rdi
    r10 = v17367;

    // 0x14054251f: mov rcx, r14
    rcx = v17419;

    // 0x140542525: mov r14, rbx
    r14 = v17154;

    // 0x140542537: add rdi, rsi
    rdi = v17340;

    // 0x140542541: mov r9, rcx
    r9 = v17426;

    // 0x140542544: sub r9, rdi
    r9 = v17484;

    // 0x140542554: mov rbx, r15
    rbx = v16737;

    // 0x14054255b: mov rdx, rcx
    rdx = v17426;

    // 0x140542571: sub rdx, rsi
    rdx = v17518;

    // 0x14054257e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v16077;

    // 0x140542585: mov r10, r15
    r10 = v17549;

    // 0x140542588: xor r10, r8
    r10 = v17547;

    // 0x14054258f: mov rcx, r10
    rcx = v17560;

    // 0x140542596: mov rax, r10
    rax = v17560;

    // 0x1405425be: mov r8, r15
    r8 = v17549;

    // 0x1405425c1: xor r8, rdx
    r8 = v17610;

    // 0x1405425c8: mov rcx, r8
    rcx = v17621;

    // 0x1405425cf: mov r10, r8
    r10 = v17621;

    // 0x1405425d6: shr r10, cl
    r10 = v17636;

    // 0x1405425fa: mov r8, r15
    r8 = v17549;

    // 0x1405425fd: xor r8, rdx
    r8 = v17677;

    // 0x140542604: mov rcx, r8
    rcx = v17688;

    // 0x14054260b: mov r10, r8
    r10 = v17688;

    // 0x140542612: shr r10, cl
    r10 = v17703;

    // 0x140542637: mov r8, r12
    r8 = v17239;

    // 0x14054263a: mov r12, qword ptr [rbp - 0x18]
    r12 = v15866;

    // 0x140542645: add rsi, r13
    rsi = v17762;

    // 0x140542652: sub rdx, rsi
    rdx = v17796;

    // 0x140542655: imul rdx, r8
    rdx = v17798;

    // 0x14054265c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16434;

    // 0x140542660: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16788;

    // 0x140542679: mov r11, r15
    r11 = v17549;

    // 0x14054267c: xor r11, r10
    r11 = v17827;

    // 0x140542683: mov rcx, r11
    rcx = v17838;

    // 0x14054268a: mov r14, r11
    r14 = v17838;

    // 0x140542697: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v17021;

    // 0x1405426a9: mov r10, r12
    r10 = v17768;

    // 0x1405426d1: mov rbx, r8
    rbx = v17918;

    // 0x1405426de: mov r10, r15
    r10 = v17549;

    // 0x1405426e1: mov r12, r15
    r12 = v17549;

    // 0x1405426e4: xor r10, r8
    r10 = v17927;

    // 0x1405426eb: mov rcx, r10
    rcx = v17940;

    // 0x1405426f2: mov r11, r10
    r11 = v17940;

    // 0x140542706: sub r11, rdi
    r11 = v17980;

    // 0x140542709: sub r11, r9
    r11 = v17987;

    // 0x14054270c: sub r11, r13
    r11 = v17995;

    // 0x14054271f: add rsi, qword ptr [rbp - 0xa0]
    rsi = v16010;

    // 0x14054273a: add rcx, rax
    rcx = v18047;

    // 0x14054273d: mov rdx, rcx
    rdx = v18059;

    // 0x140542744: or rbx, qword ptr [rbp - 8]
    rbx = v17770;

    // 0x140542748: mov rcx, rbx
    rcx = v18080;

    // 0x14054274d: mov rax, qword ptr [rbp - 0x48]
    rax = v15810;

    // 0x140542751: or rax, qword ptr [rbp - 0x50]
    rax = v15730;

    // 0x140542759: mov rbx, qword ptr [rbp - 0x80]
    rbx = v17154;

    // 0x14054276d: mov rax, rsi
    rax = v18132;

    // 0x140542770: mov r15, rsi
    r15 = v18132;

    // 0x140542773: or rax, rcx
    rax = v18087;

    // 0x140542776: mov r14, rcx
    r14 = v18087;

    // 0x140542783: imul rcx, rax
    rcx = v18152;

    // 0x140542794: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15452;

    // 0x14054279e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v16023;

    // 0x1405427b7: mov r9, qword ptr [rbp - 0x88]
    r9 = v15926;

    // 0x1405427be: mov rsi, r9
    rsi = v18200;

    // 0x1405427c1: xor rsi, rax
    rsi = v18198;

    // 0x1405427c8: mov rcx, rsi
    rcx = v18211;

    // 0x1405427cf: mov rdx, rsi
    rdx = v18211;

    // 0x1405427e3: mov r8, r9
    r8 = v18200;

    // 0x1405427e6: mov r11, r9
    r11 = v18200;

    // 0x1405427e9: xor r8, rdi
    r8 = v18240;

    // 0x1405427f0: mov rcx, r8
    rcx = v18253;

    // 0x1405427f7: mov r9, r8
    r9 = v18253;

    // 0x140542845: add rdi, rax
    rdi = v18332;

    // 0x140542861: sub rcx, rdi
    rcx = v18358;

    // 0x140542864: add rcx, rax
    rcx = v18354;

    // 0x140542871: mov rdx, r11
    rdx = v18244;

    // 0x140542874: mov r9, r11
    r9 = v18244;

    // 0x14054287b: add rdi, rdx
    rdi = v18384;

    // 0x14054287e: add rdi, rax
    rdi = v18378;

    // 0x140542881: imul rcx, r14
    rcx = v18370;

    // 0x14054288c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v16051;

    // 0x140542890: mov rcx, rdi
    rcx = v18427;

    // 0x1405428a0: mov r8, r10
    r8 = v18181;

    // 0x1405428aa: mov rsi, rdi
    rsi = v18427;

    // 0x1405428ad: mov r10, rdi
    r10 = v18427;

    // 0x1405428b4: mov rax, r8
    rax = v18440;

    // 0x1405428c4: or rsi, rdx
    rsi = v18444;

    // 0x1405428d5: mov rdx, r15
    rdx = v18141;

    // 0x1405428ee: add rdi, rcx
    rdi = v18503;

    // 0x1405428ff: add rcx, r10
    rcx = v18453;

    // 0x140542910: add rsi, rcx
    rsi = v18544;

    // 0x14054291b: add rsi, rdi
    rsi = v18530;

    // 0x140542922: mov rdx, qword ptr [rbp - 0x60]
    rdx = v16064;

    // 0x140542926: mov rcx, rdx
    rcx = v18600;

    // 0x140542929: and rcx, r11
    rcx = t194;

    // 0x14054292c: mov rsi, r8
    rsi = v18440;

    // 0x14054292f: add rsi, rdx
    rsi = v18600;

    // 0x140542932: and rsi, r11
    rsi = t195;

    // 0x140542935: shr rdx, 0x25
    rdx = t196;

    // 0x14054293c: adc edx, eax
    rdx = t197;

    // 0x14054293e: shl rdx, 0x25
    rdx = t198;

    // 0x140542942: or rdx, rsi
    rdx = t199;

    // 0x14054294f: imul rax, rdx
    rax = t200;

    // 0x140542953: mov rcx, r15
    rcx = v18141;

    // 0x14054295a: mov rsi, rdx
    rsi = v18659;

    // 0x14054296b: add rdx, rax
    rdx = v18668;

    // 0x140542978: imul rax, rsi
    rax = t201;

    // 0x14054297c: add rax, r12
    rax = v18696;

    // 0x14054298d: add rsi, rax
    rsi = v18700;

    // 0x140542990: imul rsi, r14
    rsi = v18714;

    // 0x140542994: add rsi, rdx
    rsi = t202;

    // 0x1405429a5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v15992;

    // 0x1405429ad: mov rax, rcx
    rax = v18747;

    // 0x1405429d0: add rsi, rcx
    rsi = v18757;

    // 0x1405429ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v16389;

    // 0x1405429f3: mov rsi, r10
    rsi = v18798;

    // 0x1405429fd: mov rcx, rsi
    rcx = v18809;

    // 0x140542a04: mov rdi, rsi
    rdi = v18809;

    // 0x140542a0e: add r12, rdx
    r12 = v18749;

    // 0x140542a22: mov rcx, r10
    rcx = v18855;

    // 0x140542a29: mov r8, r10
    r8 = v18855;

    // 0x140542b15: mov r13, qword ptr [rbp - 0x98]
    r13 = v15452;

    // 0x140542b1c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18408;

    // 0x140542b4a: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15979;

    // 0x140542b54: lea rdx, [rdi + rax]
    rdx = v19338;

    // 0x140542b5b: mov rcx, rdx
    rcx = v19349;

    // 0x140542b5e: sub rcx, rdi
    rcx = v19358;

    // 0x140542b6a: mov rax, qword ptr [rbp - 0x58]
    rax = v18581;

    // 0x140542b7b: mov rax, qword ptr [rbp - 0x60]
    rax = v18726;

    // 0x140542b97: or rcx, rsi
    rcx = v19429;

    // 0x140542b9a: mov rdx, rcx
    rdx = v19443;

    // 0x140542bc3: add r11, r12
    r11 = v18838;

    // 0x140542bca: add rax, r12
    rax = v18838;

    // 0x140542bcd: add r12, r8
    r12 = v18838;

    // 0x140542bd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v17214;

    // 0x140542bd8: mov r10, qword ptr [rbp - 0x68]
    r10 = v18771;

    // 0x140542bdc: add r10, rdx
    r10 = v19518;

    // 0x140542bdf: sub rcx, rdx
    rcx = v19472;

    // 0x140542be2: sub r11, rdx
    r11 = v19484;

    // 0x140542be5: sub rax, rdx
    rax = v19496;

    // 0x140542be8: sub r12, rdx
    r12 = v19504;

    // 0x140542beb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17443;

    // 0x140542bf3: add r10, rcx
    r10 = v19520;

    // 0x140542bf6: mov rdx, r11
    rdx = v19536;

    // 0x140542bf9: sub rdx, rcx
    rdx = v19574;

    // 0x140542bfc: sub rax, rcx
    rax = v19544;

    // 0x140542bff: sub r12, rcx
    r12 = v19552;

    // 0x140542c02: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15843;

    // 0x140542c09: imul rdx, rcx
    rdx = v19576;

    // 0x140542c16: mov r8, qword ptr [rbp - 0x20]
    r8 = v17744;

    // 0x140542c1e: add r10, rax
    r10 = v19632;

    // 0x140542c21: mov rdx, r10
    rdx = v19636;

    // 0x140542c24: sub r12, rax
    r12 = v19622;

    // 0x140542c27: mov r10, qword ptr [rbp - 0x40]
    r10 = v18150;

    // 0x140542c2f: add r12, rdx
    r12 = v19644;

    // 0x140542c4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v17279;

    // 0x140542c56: sub rdx, rax
    rdx = v19693;

    // 0x140542c5d: add rdx, rax
    rdx = v19689;

    // 0x140542c60: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v17298;

    // 0x140542c67: sub rsi, rdx
    rsi = v19715;

    // 0x140542c7b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17426;

    // 0x140542c82: sub rsi, rdx
    rsi = v19739;

    // 0x140542c85: sub rsi, rax
    rsi = v19741;

    // 0x140542c99: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v17518;

    // 0x140542ca0: sub rcx, rdx
    rcx = v19771;

    // 0x140542ca3: sub rcx, rax
    rcx = v19773;

    // 0x140542ca6: sub rcx, rsi
    rcx = v19781;

    // 0x140542ca9: mov rdi, rcx
    rdi = v19789;

    // 0x140542cbd: add rdx, qword ptr [rbp - 0xa0]
    rdx = v16010;

    // 0x140542cc4: add rdx, rax
    rdx = v19813;

    // 0x140542cc7: add rdx, rsi
    rdx = v19821;

    // 0x140542cd7: add rax, rcx
    rax = v19839;

    // 0x140542ceb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v18141;

    // 0x140542cf3: add rax, qword ptr [rbp - 0x100]
    rax = v16038;

    // 0x140542d12: add rdx, rcx
    rdx = v19888;

    // 0x140542d15: imul rdx, r10
    rdx = v19890;

    // 0x140542d2d: mov r12, r13
    r12 = v19229;

    // 0x140542d37: pop rbp
    rbp = v14514;

    // 0x140438fe3: mov rsp, r12
    rsp = v19928;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13148;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13210;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18183;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19231;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13616;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v19385;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19414;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19660;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14104;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140438ff3: ret
    rsp = 0x7fff001ff0c0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045c228: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016f7b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016f7ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a7f25f: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a7f316: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v2954;

    // 0x142a7f32a: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x142a7f350: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x142a7f366: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3063;

    // 0x142a7f3b0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a7f3b7: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3167;

    // 0x142a7f3de: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd389428acf7e2cc1;

    // 0x142a7f3f2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd389428acf7e2cc2;

    // 0x142a7f43d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x142a7f44c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v3335;

    // 0x142a7f454: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3353;

    // 0x142a7f460: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t294;
    *(uint8_t*)0x7fff001fedc6 = t295;
    *(uint8_t*)0x7fff001fedc5 = t296;
    *(uint8_t*)0x7fff001fedc4 = t297;
    *(uint8_t*)0x7fff001fedc3 = t298;
    *(uint8_t*)0x7fff001fedc2 = t299;
    *(uint8_t*)0x7fff001fedc1 = t300;
    *(uint64_t*)0x7fff001fedc0 = v3366;

    // 0x142a7f469: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t301;
    *(uint8_t*)0x7fff001fed1e = t302;
    *(uint8_t*)0x7fff001fed1d = t303;
    *(uint8_t*)0x7fff001fed1c = t304;
    *(uint8_t*)0x7fff001fed1b = t305;
    *(uint8_t*)0x7fff001fed1a = t306;
    *(uint8_t*)0x7fff001fed19 = t307;
    *(uint64_t*)0x7fff001fed18 = v3379;

    // 0x142a7f475: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3392;

    // 0x142a7f481: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t308;
    *(uint8_t*)0x7fff001fed9e = t309;
    *(uint8_t*)0x7fff001fed9d = t310;
    *(uint8_t*)0x7fff001fed9c = t311;
    *(uint8_t*)0x7fff001fed9b = t312;
    *(uint8_t*)0x7fff001fed9a = t313;
    *(uint8_t*)0x7fff001fed99 = t314;
    *(uint64_t*)0x7fff001fed98 = v3405;

    // 0x142a7f490: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3418;

    // 0x142a7f49f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t315;
    *(uint8_t*)0x7fff001fed06 = t316;
    *(uint8_t*)0x7fff001fed05 = t317;
    *(uint8_t*)0x7fff001fed04 = t318;
    *(uint8_t*)0x7fff001fed03 = t319;
    *(uint8_t*)0x7fff001fed02 = t320;
    *(uint8_t*)0x7fff001fed01 = t321;
    *(uint64_t*)0x7fff001fed00 = v3431;

    // 0x142a7f4ae: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t322;
    *(uint8_t*)0x7fff001fedb6 = t323;
    *(uint8_t*)0x7fff001fedb5 = t324;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint8_t*)0x7fff001fedb3 = t326;
    *(uint8_t*)0x7fff001fedb2 = t327;
    *(uint8_t*)0x7fff001fedb1 = t328;
    *(uint64_t*)0x7fff001fedb0 = v3444;

    // 0x142a7f4ba: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v3457;

    // 0x142a7f4c9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v3470;

    // 0x142a7f4d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t343;
    *(uint8_t*)0x7fff001fecfe = t344;
    *(uint8_t*)0x7fff001fecfd = t345;
    *(uint8_t*)0x7fff001fecfc = t346;
    *(uint8_t*)0x7fff001fecfb = t347;
    *(uint8_t*)0x7fff001fecfa = t348;
    *(uint8_t*)0x7fff001fecf9 = t349;
    *(uint64_t*)0x7fff001fecf8 = v3483;

    // 0x142a7f66e: mov word ptr [r8 + rdx], di
    *(uint16_t*)0x7fff001fecf0 = 0x0;

    // 0x142a7f698: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3197;

    // 0x142a7f6b9: mov qword ptr [rdi + rdx], rcx
    *(uint64_t*)0x7fff001fecf0 = v3531;

    // 0x142a7f732: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4162;

    // 0x142a7f746: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v4093;

    // 0x142a7f76c: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4138;

    // 0x142a7f77d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4264;

    // 0x142a7f7e2: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4377;

    // 0x142a7f801: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4399;

    // 0x142a7f812: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xb8b461d910cc3c36;

    // 0x142a7f844: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4501;

    // 0x142a7f8aa: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x142a7f909: mov qword ptr [r8 + rdx], rdi
    *(uint64_t*)0x7fff001fecf0 = v4724;

    // 0x142a7f98b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4663;

    // 0x142a7f99d: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4722;

    // 0x142a7f9ae: mov qword ptr [r8 + rdx], rdi
    *(uint64_t*)0x7fff001fecf0 = v4937;

    // 0x142a7fa22: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v4871;

    // 0x142a7fa49: mov edx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x142a7fa4b: and edx, 0x1ff
    *(bytes<0>*)<sym> = t351;

    // 0x142a7fa51: shl edx, 4
    *(bytes<0>*)<sym> = t352;

    // 0x142a7fa54: mov ebx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x142a7fa56: shl ebx, 4
    *(bytes<0>*)<sym> = t353;

    // 0x142a7fa59: and ebx, 0x3e000
    *(bytes<0>*)<sym> = t354;

    // 0x142a7fa5f: or ebx, edx
    *(bytes<0>*)<sym> = t355;

    // 0x142a7fa61: shr edi, 0xe
    *(bytes<0>*)<sym> = t356;

    // 0x142a7fa64: cmp ebx, edx
    *(bytes<0>*)<sym> = t357;

    // 0x142a7fa66: adc edi, 0
    *(bytes<0>*)<sym> = t358;

    // 0x142a7fa6b: shl edx, 0x12
    *(bytes<0>*)<sym> = t359;

    // 0x142a7fa6e: or edx, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x142a7fa72: and edx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x142a7fa81: shr edi, 0xc
    *(bytes<0>*)<sym> = t362;

    // 0x142a7fa84: and edi, 3
    *(bytes<0>*)<sym> = t363;

    // 0x142a7fa89: cmp r12d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x142a7fa8f: add edi, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x142a7fa94: and eax, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x142a7faa2: cmp r10d, eax
    *(bytes<0>*)<sym> = t367;

    // 0x142a7faa8: test edi, edi
    *(bytes<0>*)<sym> = v5290;

    // 0x142a7fac2: movzx eax, bl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x142a7facf: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t370;
    *(uint8_t*)0x7fff001fed56 = t371;
    *(uint8_t*)0x7fff001fed55 = t372;
    *(uint8_t*)0x7fff001fed54 = t373;
    *(uint8_t*)0x7fff001fed53 = t374;
    *(uint8_t*)0x7fff001fed52 = t375;
    *(uint8_t*)0x7fff001fed51 = t376;
    *(uint64_t*)0x7fff001fed50 = v5397;

    // 0x142a7fb6d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5580;

    // 0x142a7fbaf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x142a7fbe4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5717;

    // 0x142a7fc4e: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5833;

    // 0x142a7fd3b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x263418479991f93d;

    // 0x142a7fd74: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fecf7 = t377;
    *(uint8_t*)0x7fff001fecf6 = t378;
    *(uint8_t*)0x7fff001fecf5 = t379;
    *(uint8_t*)0x7fff001fecf4 = t380;
    *(uint8_t*)0x7fff001fecf3 = t381;
    *(uint8_t*)0x7fff001fecf2 = t382;
    *(uint8_t*)0x7fff001fecf1 = t383;
    *(uint64_t*)0x7fff001fecf0 = v6014;

    // 0x142a7fd7b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6184;

    // 0x142a7fd89: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v6213;

    // 0x142a7fddb: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6314;

    // 0x142a7fde8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6334;

    // 0x142a7fec1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6583;

    // 0x142a7ff0f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcfabcbc72e43c820;

    // 0x142a7ff44: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6744;

    // 0x142a7ff58: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v6601;

    // 0x142a7ff77: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6829;

    // 0x142a80050: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7064;

    // 0x142a8006e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t384;
    *(uint8_t*)0x7fff001fed5e = t385;
    *(uint8_t*)0x7fff001fed5d = t386;
    *(uint8_t*)0x7fff001fed5c = t387;
    *(uint8_t*)0x7fff001fed5b = t388;
    *(uint8_t*)0x7fff001fed5a = t389;
    *(uint8_t*)0x7fff001fed59 = t390;
    *(uint64_t*)0x7fff001fed58 = v6854;

    // 0x142a800a2: mov qword ptr [rcx + r9], r12
    *(uint64_t*)0x7fff001fecf0 = v7147;

    // 0x142a800bd: cmp r14, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x142a80141: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7208;

    // 0x142a80148: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7375;

    // 0x142a80190: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7439;

    // 0x142a801a8: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7488;

    // 0x142a8026a: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v7542;

    // 0x142a802aa: mov qword ptr [r10], r14
    *(uint64_t*)0x7fff001fee40 = v7776;

    // 0x142a802ad: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v7553;

    // 0x142a802b1: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v7709;

    // 0x142a802b5: mov qword ptr [r10 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v7740;

    // 0x142a802fa: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t406;
    *(uint8_t*)0x7fff001fee96 = t407;
    *(uint8_t*)0x7fff001fee95 = t408;
    *(uint8_t*)0x7fff001fee94 = t409;
    *(uint8_t*)0x7fff001fee93 = t410;
    *(uint8_t*)0x7fff001fee92 = t411;
    *(uint8_t*)0x7fff001fee91 = t412;
    *(uint64_t*)0x7fff001fee90 = v7882;

    // 0x142a8035a: mov qword ptr [r10 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v7985;

    // 0x142a80395: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8034;

    // 0x142a803ce: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8081;

    // 0x142a803f9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t413;
    *(uint8_t*)0x7fff001fedde = t414;
    *(uint8_t*)0x7fff001feddd = t415;
    *(uint8_t*)0x7fff001feddc = t416;
    *(uint8_t*)0x7fff001feddb = t417;
    *(uint8_t*)0x7fff001fedda = t418;
    *(uint8_t*)0x7fff001fedd9 = t419;
    *(uint64_t*)0x7fff001fedd8 = v8132;

    // 0x142a8040e: mov r14d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t420;

    // 0x142a8046a: mov qword ptr [rcx + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v8280;

    // 0x142a804b3: mov qword ptr [rcx + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v8357;

    // 0x142a804e2: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v8430;

    // 0x142a80537: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v8501;

    // 0x142a80589: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
    *(uint64_t*)0x7fff001fef60 = v8570;

    // 0x142a805b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v8631;

    // 0x142a80613: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8736;

    // 0x140f7c9ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t456;
    *(uint8_t*)0x7fff001fee36 = t457;
    *(uint8_t*)0x7fff001fee35 = t458;
    *(uint8_t*)0x7fff001fee34 = t459;
    *(uint8_t*)0x7fff001fee33 = t460;
    *(uint8_t*)0x7fff001fee32 = t461;
    *(uint8_t*)0x7fff001fee31 = t462;
    *(uint64_t*)0x7fff001fee30 = v8879;

    // 0x140f7c9bf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8906;

    // 0x140f7c9fa: cmp eax, esi
    *(bytes<0>*)<sym> = 0x70;

    // 0x140f7c9ff: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1ff000;

    // 0x140f7ca17: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7ca43: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xc1ff106cfe1e9bb8;

    // 0x140f7ca4a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9084;

    // 0x140f7ca5a: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2023e761d5bbf118;

    // 0x140f7ca60: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140f7ca6d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2023e761d5bbf117;

    // 0x140f7ca70: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8919;

    // 0x140f7caaf: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v9186;

    // 0x140f7cab9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xb9;
    *(uint8_t*)0x7fff001fed76 = 0x4f;
    *(uint8_t*)0x7fff001fed75 = 0x98;
    *(uint8_t*)0x7fff001fed74 = 0x87;
    *(uint8_t*)0x7fff001fed73 = 0x57;
    *(uint8_t*)0x7fff001fed72 = 0xa5;
    *(uint8_t*)0x7fff001fed71 = 0xc4;
    *(uint64_t*)0x7fff001fed70 = v9207;

    // 0x140f7cac4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t463;
    *(uint8_t*)0x7fff001feda6 = t464;
    *(uint8_t*)0x7fff001feda5 = t465;
    *(uint8_t*)0x7fff001feda4 = t466;
    *(uint8_t*)0x7fff001feda3 = t467;
    *(uint8_t*)0x7fff001feda2 = t468;
    *(uint8_t*)0x7fff001feda1 = t469;
    *(uint64_t*)0x7fff001feda0 = v9220;

    // 0x140f7cacf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t470;
    *(uint8_t*)0x7fff001fed86 = t471;
    *(uint8_t*)0x7fff001fed85 = t472;
    *(uint8_t*)0x7fff001fed84 = t473;
    *(uint8_t*)0x7fff001fed83 = t474;
    *(uint8_t*)0x7fff001fed82 = t475;
    *(uint8_t*)0x7fff001fed81 = t476;
    *(uint64_t*)0x7fff001fed80 = v9233;

    // 0x140f7cada: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9246;

    // 0x140f7cae2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t477;
    *(uint8_t*)0x7fff001fed0e = t478;
    *(uint8_t*)0x7fff001fed0d = t479;
    *(uint8_t*)0x7fff001fed0c = t480;
    *(uint8_t*)0x7fff001fed0b = t481;
    *(uint8_t*)0x7fff001fed0a = t482;
    *(uint8_t*)0x7fff001fed09 = t483;
    *(uint64_t*)0x7fff001fed08 = v9259;

    // 0x140f7caf0: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t484;
    *(uint8_t*)0x7fff001fed06 = t485;
    *(uint8_t*)0x7fff001fed05 = t486;
    *(uint8_t*)0x7fff001fed04 = t487;
    *(uint8_t*)0x7fff001fed03 = t488;
    *(uint8_t*)0x7fff001fed02 = t489;
    *(uint8_t*)0x7fff001fed01 = t490;
    *(uint64_t*)0x7fff001fed00 = v9272;

    // 0x140f7cafe: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v9285;

    // 0x140f7cb0c: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t491;
    *(uint8_t*)0x7fff001fecfe = t492;
    *(uint8_t*)0x7fff001fecfd = t493;
    *(uint8_t*)0x7fff001fecfc = t494;
    *(uint8_t*)0x7fff001fecfb = t495;
    *(uint8_t*)0x7fff001fecfa = t496;
    *(uint8_t*)0x7fff001fecf9 = t497;
    *(uint64_t*)0x7fff001fecf8 = v9298;

    // 0x140f7cb1a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9311;

    // 0x140f7cb28: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t498;
    *(uint8_t*)0x7fff001fed66 = t499;
    *(uint8_t*)0x7fff001fed65 = t500;
    *(uint8_t*)0x7fff001fed64 = t501;
    *(uint8_t*)0x7fff001fed63 = t502;
    *(uint8_t*)0x7fff001fed62 = t503;
    *(uint8_t*)0x7fff001fed61 = t504;
    *(uint64_t*)0x7fff001fed60 = v9324;

    // 0x140f7cb36: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t505;
    *(uint8_t*)0x7fff001fecf6 = t506;
    *(uint8_t*)0x7fff001fecf5 = t507;
    *(uint8_t*)0x7fff001fecf4 = t508;
    *(uint8_t*)0x7fff001fecf3 = t509;
    *(uint8_t*)0x7fff001fecf2 = t510;
    *(uint8_t*)0x7fff001fecf1 = t511;
    *(uint64_t*)0x7fff001fecf0 = v9337;

    // 0x140f7cb44: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t512;
    *(uint8_t*)0x7fff001fed5e = t513;
    *(uint8_t*)0x7fff001fed5d = t514;
    *(uint8_t*)0x7fff001fed5c = t515;
    *(uint8_t*)0x7fff001fed5b = t516;
    *(uint8_t*)0x7fff001fed5a = t517;
    *(uint8_t*)0x7fff001fed59 = t518;
    *(uint64_t*)0x7fff001fed58 = v9350;

    // 0x140f7cb52: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t519;
    *(uint8_t*)0x7fff001fecee = t520;
    *(uint8_t*)0x7fff001feced = t521;
    *(uint8_t*)0x7fff001fecec = t522;
    *(uint8_t*)0x7fff001feceb = t523;
    *(uint8_t*)0x7fff001fecea = t524;
    *(uint8_t*)0x7fff001fece9 = t525;
    *(uint64_t*)0x7fff001fece8 = v9363;

    // 0x140f7cb60: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t526;
    *(uint8_t*)0x7fff001fece6 = t527;
    *(uint8_t*)0x7fff001fece5 = t528;
    *(uint8_t*)0x7fff001fece4 = t529;
    *(uint8_t*)0x7fff001fece3 = t530;
    *(uint8_t*)0x7fff001fece2 = t531;
    *(uint8_t*)0x7fff001fece1 = t532;
    *(uint64_t*)0x7fff001fece0 = v9376;

    // 0x140f7cb6e: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t533;
    *(uint8_t*)0x7fff001fecde = t534;
    *(uint8_t*)0x7fff001fecdd = t535;
    *(uint8_t*)0x7fff001fecdc = t536;
    *(uint8_t*)0x7fff001fecdb = t537;
    *(uint8_t*)0x7fff001fecda = t538;
    *(uint8_t*)0x7fff001fecd9 = t539;
    *(uint64_t*)0x7fff001fecd8 = v9389;

    // 0x140f7cb75: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001ff070 = v9161;

    // 0x140f7cb82: cmp r9d, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cb96: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cbb3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9499;

    // 0x140f7cbc8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9529;

    // 0x140f7cbd6: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x80;

    // 0x140f7cbea: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cbfe: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v9628;

    // 0x140f7cc15: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9658;

    // 0x140f7cc2a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cc3e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cc5a: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9761;

    // 0x140f7cc6b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9789;

    // 0x140f7cc80: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cc94: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7ccb0: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9890;

    // 0x140f7ccbe: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9918;

    // 0x140f7ccd0: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cce4: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cd0a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10036;

    // 0x140f7cd1c: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cd30: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cd59: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10156;

    // 0x140f7cd6c: cmp r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xa8;

    // 0x140f7cd80: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cdaa: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10285;

    // 0x140f7cdb0: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x140f7cdc3: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x140f7cdf5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8eb9d1d08582e391;

    // 0x140f7ce08: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8eb9d1d08582e392;

    // 0x140f7ce0e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10433;

    // 0x140f7ce2a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10457;

    // 0x140f7cebe: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10484;

    // 0x140f7cee7: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10605;

    // 0x140f7cf36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7cf45: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10791;

    // 0x140f7cf5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10808;

    // 0x140f7cf77: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10825;

    // 0x140f7cf8a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10842;

    // 0x140f7cf96: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10857;

    // 0x140f7cfa5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10872;

    // 0x140f7cfb4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10887;

    // 0x140f7d063: mov qword ptr [rsi + r14], rdx
    *(uint64_t*)0x7fff001fed68 = v11065;

    // 0x140f7d0db: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11137;

    // 0x140f7d10b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10969;

    // 0x140f7d122: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x140f7d140: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d151: mov qword ptr [rdx + r10], r9
    *(uint8_t*)0x7fff001fed6f = t540;
    *(uint8_t*)0x7fff001fed6e = t541;
    *(uint8_t*)0x7fff001fed6d = t542;
    *(uint8_t*)0x7fff001fed6c = t543;
    *(uint8_t*)0x7fff001fed6b = t544;
    *(uint8_t*)0x7fff001fed6a = t545;
    *(uint8_t*)0x7fff001fed69 = t546;
    *(uint64_t*)0x7fff001fed68 = v11366;

    // 0x140f7d158: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f7d17f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v11432;

    // 0x140f7d186: mov qword ptr [rcx + r10], r8
    *(uint64_t*)0x7fff001fed68 = v11432;

    // 0x140f7d1e7: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001fed6f = 0x90;
    *(uint8_t*)0x7fff001fed6e = 0xba;
    *(uint8_t*)0x7fff001fed6d = 0x8e;
    *(uint8_t*)0x7fff001fed6c = 0xf6;
    *(uint8_t*)0x7fff001fed6b = 0x7c;
    *(uint8_t*)0x7fff001fed6a = 0x3d;
    *(uint8_t*)0x7fff001fed69 = 0xf7;
    *(uint64_t*)0x7fff001fed68 = v11539;

    // 0x140f7d319: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0d9796ef920d7c3;

    // 0x140f7d3c3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5d;
    *(uint8_t*)0x7fff001fed46 = 0x67;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0x67;
    *(uint8_t*)0x7fff001fed42 = 0xf6;
    *(uint8_t*)0x7fff001fed41 = 0x2b;
    *(uint64_t*)0x7fff001fed40 = v12080;

    // 0x140f7d3e4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x80;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0xe2;
    *(uint8_t*)0x7fff001fed4c = 0xa6;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0xcf;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v12120;

    // 0x140f7d3fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12159;

    // 0x140f7d40b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12179;

    // 0x140f7d47a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v12307;

    // 0x140f7d4aa: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xa8;
    *(uint8_t*)0x7fff001fedd6 = 0xbb;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x25;
    *(uint8_t*)0x7fff001fedd3 = 0x9;
    *(uint8_t*)0x7fff001fedd2 = 0xb4;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v12376;

    // 0x140f7d5d2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12724;

    // 0x140f7d5e5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12757;

    // 0x140f7d618: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t547;
    *(uint8_t*)0x7fff001fed3e = t548;
    *(uint8_t*)0x7fff001fed3d = t549;
    *(uint8_t*)0x7fff001fed3c = t550;
    *(uint8_t*)0x7fff001fed3b = t551;
    *(uint8_t*)0x7fff001fed3a = t552;
    *(uint8_t*)0x7fff001fed39 = t553;
    *(uint64_t*)0x7fff001fed38 = v12826;

    // 0x140f7d641: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb9;
    *(uint8_t*)0x7fff001fedde = 0x4f;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0x87;
    *(uint8_t*)0x7fff001feddb = 0x57;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0xc4;
    *(uint64_t*)0x7fff001fedd8 = v12870;

    // 0x140f7d6c5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13033;

    // 0x140f7d6e6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13082;

    // 0x140f7d746: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13137;

    // 0x140f7d761: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v13227;

    // 0x140f7d76d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13248;

    // 0x140f7d783: mov r13d, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x140f7d794: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v13090;

    // 0x140f7d798: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v13148;

    // 0x140f7d79d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v13210;

    // 0x140f7d7ae: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13340;

    // 0x140f7d7f8: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v13419;

    // 0x140f7d800: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v13438;

    // 0x140f7d834: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v13506;

    // 0x140f7d84e: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v13541;

    // 0x140f7d878: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13580;

    // 0x140f7d880: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t569;

    // 0x140f7d897: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t570;
    *(uint8_t*)0x7fff001fef2e = t571;
    *(uint8_t*)0x7fff001fef2d = t572;
    *(uint8_t*)0x7fff001fef2c = t573;
    *(uint8_t*)0x7fff001fef2b = t574;
    *(uint8_t*)0x7fff001fef2a = t575;
    *(uint8_t*)0x7fff001fef29 = t576;
    *(uint64_t*)0x7fff001fef28 = v13616;

    // 0x140f7d8e5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13685;

    // 0x140f7d976: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v13830;

    // 0x140f7d9b5: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v13901;

    // 0x140f7d9d9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t577;
    *(uint8_t*)0x7fff001fef46 = t578;
    *(uint8_t*)0x7fff001fef45 = t579;
    *(uint8_t*)0x7fff001fef44 = t580;
    *(uint8_t*)0x7fff001fef43 = t581;
    *(uint8_t*)0x7fff001fef42 = t582;
    *(uint8_t*)0x7fff001fef41 = t583;
    *(uint64_t*)0x7fff001fef40 = v13932;

    // 0x140f7da14: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v14001;

    // 0x140f7da34: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14036;

    // 0x140f7da54: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v14071;

    // 0x140f7da71: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
    *(uint64_t*)0x7fff001fefb0 = v14104;

    // 0x140f7dad2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14222;

    // 0x140f7db52: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14354;

    // 0x140f7db6e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14377;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14518;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2644;
    *(uint8_t*)0x7fff001ff076 = v2645;
    *(uint8_t*)0x7fff001ff075 = v2646;
    *(uint8_t*)0x7fff001ff074 = v2647;
    *(uint8_t*)0x7fff001ff073 = v2648;
    *(uint8_t*)0x7fff001ff072 = v2649;
    *(uint8_t*)0x7fff001ff071 = v2650;
    *(uint8_t*)0x7fff001ff06f = v14113;
    *(uint8_t*)0x7fff001ff06e = v14114;
    *(uint8_t*)0x7fff001ff06d = v14115;
    *(uint8_t*)0x7fff001ff06c = v14116;
    *(uint8_t*)0x7fff001ff06b = v14117;
    *(uint8_t*)0x7fff001ff06a = v14118;
    *(uint8_t*)0x7fff001ff069 = v14119;
    *(uint128_t*)0x7fff001ff068 = v14604;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2494;
    *(uint8_t*)0x7fff001ff006 = v2495;
    *(uint8_t*)0x7fff001ff005 = v2496;
    *(uint8_t*)0x7fff001ff004 = v2497;
    *(uint8_t*)0x7fff001ff003 = v2498;
    *(uint8_t*)0x7fff001ff002 = v2499;
    *(uint8_t*)0x7fff001ff001 = v2500;
    *(uint8_t*)0x7fff001ff000 = v2501;
    *(uint8_t*)0x7fff001fefff = v13941;
    *(uint8_t*)0x7fff001feffe = v13942;
    *(uint8_t*)0x7fff001feffd = v13943;
    *(uint8_t*)0x7fff001feffc = v13944;
    *(uint8_t*)0x7fff001feffb = v13945;
    *(uint8_t*)0x7fff001feffa = v13946;
    *(uint8_t*)0x7fff001feff9 = v13947;
    *(uint128_t*)0x7fff001feff8 = v14815;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t593;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v13625;
    *(uint8_t*)0x7fff001fefe6 = v13626;
    *(uint8_t*)0x7fff001fefe5 = v13627;
    *(uint8_t*)0x7fff001fefe4 = v13628;
    *(uint8_t*)0x7fff001fefe3 = v13629;
    *(uint8_t*)0x7fff001fefe2 = v13630;
    *(uint8_t*)0x7fff001fefe1 = v13631;
    *(uint8_t*)0x7fff001fefdf = v2431;
    *(uint8_t*)0x7fff001fefde = v2432;
    *(uint8_t*)0x7fff001fefdd = v2433;
    *(uint8_t*)0x7fff001fefdc = v2434;
    *(uint8_t*)0x7fff001fefdb = v2435;
    *(uint8_t*)0x7fff001fefda = v2436;
    *(uint8_t*)0x7fff001fefd9 = v2437;
    *(uint128_t*)0x7fff001fefd8 = v14876;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint128_t*)0x7fff001fefb8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x2;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2143;
    *(uint8_t*)0x7fff001fef36 = v2144;
    *(uint8_t*)0x7fff001fef35 = v2145;
    *(uint8_t*)0x7fff001fef34 = v2146;
    *(uint8_t*)0x7fff001fef33 = v2147;
    *(uint8_t*)0x7fff001fef32 = v2148;
    *(uint8_t*)0x7fff001fef31 = v2149;
    *(uint8_t*)0x7fff001fef2f = v13326;
    *(uint8_t*)0x7fff001fef2e = v13327;
    *(uint8_t*)0x7fff001fef2d = v13328;
    *(uint8_t*)0x7fff001fef2c = v13329;
    *(uint8_t*)0x7fff001fef2b = v13330;
    *(uint8_t*)0x7fff001fef2a = v13331;
    *(uint8_t*)0x7fff001fef29 = v13332;
    *(uint128_t*)0x7fff001fef28 = v15207;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v13315;
    *(uint8_t*)0x7fff001fef06 = v13316;
    *(uint8_t*)0x7fff001fef05 = v13317;
    *(uint8_t*)0x7fff001fef04 = v13318;
    *(uint8_t*)0x7fff001fef03 = v13319;
    *(uint8_t*)0x7fff001fef02 = v13320;
    *(uint8_t*)0x7fff001fef01 = v13321;
    *(uint8_t*)0x7fff001feeff = v13304;
    *(uint8_t*)0x7fff001feefe = v13305;
    *(uint8_t*)0x7fff001feefd = v13306;
    *(uint8_t*)0x7fff001feefc = v13307;
    *(uint8_t*)0x7fff001feefb = v13308;
    *(uint8_t*)0x7fff001feefa = v13309;
    *(uint8_t*)0x7fff001feef9 = v13310;
    *(uint128_t*)0x7fff001feef8 = v15298;

    // 0x141c0de30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feef8 = v15353;

    // 0x141c0de41: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = 0xec;
    *(uint8_t*)0x7fff001ff09e = 0xee;
    *(uint8_t*)0x7fff001ff09d = 0x2b;
    *(uint8_t*)0x7fff001ff09c = 0x43;
    *(uint8_t*)0x7fff001ff09b = 0xc3;
    *(uint8_t*)0x7fff001ff09a = 0xd5;
    *(uint8_t*)0x7fff001ff099 = 0x6d;
    *(uint64_t*)0x7fff001ff098 = v15374;

    // 0x140541ee7: push rbp
    *(uint8_t*)0x7fff001feee7 = t596;
    *(uint8_t*)0x7fff001feee6 = t597;
    *(uint8_t*)0x7fff001feee5 = t598;
    *(uint8_t*)0x7fff001feee4 = t599;
    *(uint8_t*)0x7fff001feee3 = t600;
    *(uint8_t*)0x7fff001feee2 = t601;
    *(uint8_t*)0x7fff001feee1 = t602;
    *(uint64_t*)0x7fff001feee0 = v14514;

    // 0x140541f23: cmp rdi, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541fa0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001feec0 = v15435;

    // 0x140541fdd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001feeb0 = v15600;

    // 0x140541ff6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v15730;

    // 0x140542039: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fee98 = v15810;

    // 0x140542062: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1ed64da5a219fdb6;

    // 0x14054208b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v15452;

    // 0x14054209b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001feed8 = v15845;

    // 0x1405420ab: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fee6f = 0x9c;
    *(uint8_t*)0x7fff001fee6e = 0xb;
    *(uint8_t*)0x7fff001fee6d = 0xed;
    *(uint8_t*)0x7fff001fee6c = 0x2b;
    *(uint32_t*)0x7fff001fee6c = 0x9c0bed2b;

    // 0x1405420bb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15979;

    // 0x1405420c5: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fee78 = v15992;

    // 0x1405420cc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0x26;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0xc4;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v16010;

    // 0x1405420d7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16023;

    // 0x1405420ec: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v16038;

    // 0x1405420fa: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fee88 = v16051;

    // 0x140542105: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fee87 = t603;
    *(uint8_t*)0x7fff001fee86 = t604;
    *(uint8_t*)0x7fff001fee85 = t605;
    *(uint8_t*)0x7fff001fee84 = t606;
    *(uint8_t*)0x7fff001fee83 = t607;
    *(uint8_t*)0x7fff001fee82 = t608;
    *(uint8_t*)0x7fff001fee81 = t609;
    *(uint64_t*)0x7fff001fee80 = v16064;

    // 0x140542110: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16077;

    // 0x140542117: mov dword ptr [r11 + r8], r15d
    *(uint8_t*)0x7fff001feed7 = 0x9c;
    *(uint8_t*)0x7fff001feed6 = 0xb;
    *(uint8_t*)0x7fff001feed5 = 0xed;
    *(uint32_t*)0x7fff001feed4 = 0x9c0bed2b;

    // 0x14054212c: cmp rdi, rsi
    *(bytes<0>*)<sym> = v16101;

    // 0x140542142: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15843;

    // 0x14054215d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001feec8 = v15866;

    // 0x140542177: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v15926;

    // 0x140542196: cmp rdi, rsi
    *(bytes<0>*)<sym> = v16255;

    // 0x1405421c8: cmp r13, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140542235: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v16434;

    // 0x14054224e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fee70 = v16545;

    // 0x140542262: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v16389;

    // 0x1405422d9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16724;

    // 0x14054231d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = v16788;

    // 0x1405423e1: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v17021;

    // 0x14054243c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3beba7716c5b31f0;

    // 0x1405424a0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fee17 = 0x2c;
    *(uint8_t*)0x7fff001fee16 = 0xe6;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0x66;
    *(uint8_t*)0x7fff001fee13 = 0xa9;
    *(uint8_t*)0x7fff001fee12 = 0x6a;
    *(uint8_t*)0x7fff001fee11 = 0xa8;
    *(uint64_t*)0x7fff001fee10 = v17053;

    // 0x1405424bc: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fedff = 0x92;
    *(uint8_t*)0x7fff001fedfe = 0x6f;
    *(uint8_t*)0x7fff001fedfd = 0x31;
    *(uint8_t*)0x7fff001fedfc = 0x38;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xdc;
    *(uint8_t*)0x7fff001fedf9 = 0xa;
    *(uint64_t*)0x7fff001fedf8 = v17279;

    // 0x1405424c6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x3b;
    *(uint8_t*)0x7fff001fedf6 = 0x22;
    *(uint8_t*)0x7fff001fedf5 = 0xac;
    *(uint8_t*)0x7fff001fedf4 = 0x43;
    *(uint8_t*)0x7fff001fedf3 = 0x78;
    *(uint8_t*)0x7fff001fedf2 = 0x49;
    *(uint8_t*)0x7fff001fedf1 = 0x89;
    *(uint64_t*)0x7fff001fedf0 = v17298;

    // 0x1405424d4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v17214;

    // 0x140542528: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17154;

    // 0x14054252f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v17443;

    // 0x14054253a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fee0f = 0x5c;
    *(uint8_t*)0x7fff001fee0e = 0x7b;
    *(uint8_t*)0x7fff001fee0d = 0x4e;
    *(uint8_t*)0x7fff001fee0c = 0xdd;
    *(uint8_t*)0x7fff001fee0b = 0x9;
    *(uint8_t*)0x7fff001fee0a = 0x9c;
    *(uint8_t*)0x7fff001fee09 = 0x5f;
    *(uint64_t*)0x7fff001fee08 = v17426;

    // 0x140542566: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fee07 = 0x9b;
    *(uint8_t*)0x7fff001fee06 = 0x6b;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x77;
    *(uint8_t*)0x7fff001fee02 = 0x98;
    *(uint8_t*)0x7fff001fee01 = 0xe6;
    *(uint64_t*)0x7fff001fee00 = v17518;

    // 0x14054262f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v17744;

    // 0x140542641: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint64_t*)0x7fff001feed8 = v17770;

    // 0x14054269e: mov byte ptr [rbx + r8], cl
    *(uint8_t*)0x7fff001feed4 = 0xd7;

    // 0x1405426bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2cb1e3c29fd01046;

    // 0x140542740: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feecf = 0x61;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x3b;
    *(uint8_t*)0x7fff001feecc = 0x18;
    *(uint8_t*)0x7fff001feecb = 0xc1;
    *(uint8_t*)0x7fff001feeca = 0xd5;
    *(uint8_t*)0x7fff001feec9 = 0xd3;
    *(uint64_t*)0x7fff001feec8 = v18059;

    // 0x14054279b: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001feeff = 0x61;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x3b;
    *(uint8_t*)0x7fff001feefc = 0x18;
    *(uint8_t*)0x7fff001feefb = 0xc1;
    *(uint8_t*)0x7fff001feefa = 0xd5;
    *(uint8_t*)0x7fff001feef9 = 0xd3;
    *(uint64_t*)0x7fff001feef8 = v18067;

    // 0x1405427a9: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v18183;

    // 0x140542888: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v18408;

    // 0x1405428bb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v18444;

    // 0x1405428d8: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v18141;

    // 0x140542917: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v18150;

    // 0x14054291e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v18581;

    // 0x140542939: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054293c: adc edx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x140542997: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee87 = t611;
    *(uint8_t*)0x7fff001fee86 = t612;
    *(uint8_t*)0x7fff001fee85 = t613;
    *(uint8_t*)0x7fff001fee84 = t614;
    *(uint8_t*)0x7fff001fee83 = t615;
    *(uint8_t*)0x7fff001fee82 = t616;
    *(uint8_t*)0x7fff001fee81 = t617;
    *(uint64_t*)0x7fff001fee80 = v18726;

    // 0x1405429d3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee7f = 0x49;
    *(uint8_t*)0x7fff001fee7e = 0xf3;
    *(uint8_t*)0x7fff001fee7d = 0x41;
    *(uint8_t*)0x7fff001fee7c = 0x80;
    *(uint8_t*)0x7fff001fee7b = 0x2c;
    *(uint8_t*)0x7fff001fee7a = 0xd0;
    *(uint8_t*)0x7fff001fee79 = 0xb5;
    *(uint64_t*)0x7fff001fee78 = v18771;

    // 0x140542a8a: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001feebb = 0xd4;
    *(uint8_t*)0x7fff001feeba = 0x23;
    *(uint8_t*)0x7fff001feeb9 = 0xc7;
    *(uint32_t*)0x7fff001feeb8 = 0xd423c781;

    // 0x140542b00: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x7;
    *(uint8_t*)0x7fff001feed9 = 0x67;
    *(uint32_t*)0x7fff001feed8 = 0x76794;

    // 0x140542b10: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfff4b000;

    // 0x140542b20: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19231;

    // 0x140542b3e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff35000;

    // 0x140542b63: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffff7b8ec3ec;

    // 0x140542b6e: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v19385;

    // 0x140542b75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140542b7f: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fefff = t618;
    *(uint8_t*)0x7fff001feffe = t619;
    *(uint8_t*)0x7fff001feffd = t620;
    *(uint8_t*)0x7fff001feffc = t621;
    *(uint8_t*)0x7fff001feffb = t622;
    *(uint8_t*)0x7fff001feffa = t623;
    *(uint8_t*)0x7fff001feff9 = t624;
    *(uint64_t*)0x7fff001feff8 = v19414;

    // 0x140542c32: mov qword ptr [r13 + 0x120], r12
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v19660;

    // 0x140542cda: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff097 = 0xef;
    *(uint8_t*)0x7fff001ff096 = 0xd4;
    *(uint8_t*)0x7fff001ff095 = 0x2d;
    *(uint8_t*)0x7fff001ff094 = 0x25;
    *(uint8_t*)0x7fff001ff093 = 0x3e;
    *(uint8_t*)0x7fff001ff092 = 0x3b;
    *(uint8_t*)0x7fff001ff091 = 0xf7;
    *(uint64_t*)0x7fff001ff090 = v19847;

    // 0x140438fe6: call 0x14038d18e
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x43;
    *(uint8_t*)0x7fff001feef1 = 0x8f;
    *(uint64_t*)0x7fff001feef0 = 0x140438feb;
```
