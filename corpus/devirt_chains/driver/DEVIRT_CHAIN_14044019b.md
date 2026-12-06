# Devirtualized pseudocode — chain driver_14044019b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044019b` |
| seed | `0x54e8e96e19677ee5` |
| insns_emulated | `4000` |
| expected_insns | `2399` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x41cfb7e41a45b1f3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2301 |
| raw mem_writes | 4684 |
| stmts after lifting | 4081 |
| constant-only writes before fold | 2490 |
| constant-only writes after fold  | 2490 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1870 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1e5310311f082be0
   rcx = 0xdc47088ae8da2716
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x41cfb7e41a45b1f5
```

## CSE common sub-expressions

```
    t1 = (v3038 + v3008)
    t2 = (v6748 * v6750)
    t3 = (v6752 + v6756)
    t4 = (v6786 * v6750)
    t5 = (v6750 - v6792)
    t6 = (v6802 - v6782)
    t7 = (v6810 + v6818)
    t8 = (v6788 + v6756)
    t9 = (v6844 - v6782)
   t10 = (v6852 - v6782)
   t11 = (v6860 + v6782)
   t12 = (v6945 - v6939)
   t13 = (v6916 - v6939)
   t14 = (v6924 + v6939)
   t15 = (v6991 + v6983)
   t16 = (v7026 * v7028)
   t17 = (v7051 * v7049)
   t18 = (v7053 + v7030)
   t19 = (v7045 * v7024)
   t20 = (v7069 * v7028)
   t21 = (v7083 * v7028)
   t22 = (v7085 + v7065)
   t23 = (v7057 + v7108)
   t24 = (v7065 - v7108)
   t25 = (v7128 * v7049)
   t26 = (v7075 + v7120)
   t27 = (v7130 + v7120)
   t28 = zext<?>(v7335)
   t29 = zext<?>(v7338)
   t30 = zext<?>(v7346)
   t31 = zext<?>(v7357)
   t32 = zext<?>(v7362)
   t33 = zext<?>(v7370)
   t34 = zext<?>(v7379)
   t35 = zext<?>(v7382)
   t36 = zext<?>(v7391)
   t37 = (v7399 >> 0x1a)
   t38 = (v7408 >> 0x19)
   t39 = zext<?>(v7417)
   t40 = concat(0x0, ((v7434 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((~(v7451) & ~(v7455)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v7459)
   t43 = zext<?>(v7470)
   t44 = zext<?>(v7475)
   t45 = zext<?>(v7483)
   t46 = zext<?>(v7492)
   t47 = zext<?>(v7501)
   t48 = (v7493 << 0x1a)
   t49 = (v7392 | v7509)
   t50 = (v7523 >> 0x34)
   t51 = (v7532 >> 0x33)
   t52 = zext<?>(v7541)
   t53 = concat(0x0, ((v7558 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v7582)
   t56 = zext<?>(v7590)
   t57 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v7615)
   t59 = zext<?>(v7624)
   t60 = concat(0x0, ((v7645 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v7649)
   t62 = zext<?>(v7657)
   t63 = zext<?>(v7665)
   t64 = zext<?>(v7673)
   t65 = zext<?>(v7682)
   t66 = (v7691 & v7516)
   t67 = zext<?>(v7700)
   t68 = (v7701 << 0x34)
   t69 = (v7693 | v7709)
   t70 = (v7775 - v7716)
   t71 = (v7791 * v7793)
   t72 = (v7807 * v7805)
   t73 = (v7809 + v7795)
   t74 = (v7801 * v7789)
   t75 = (v7825 * v7793)
   t76 = (v7793 * v7805)
   t77 = (v7827 + v7821)
   t78 = (v7831 + v7821)
   t79 = (v7813 + v7853)
   t80 = (v7843 - v7853)
   t81 = (v8143 * v8145)
   t82 = (v8159 * v8157)
   t83 = (v8161 + v8147)
   t84 = (v8153 * v8141)
   t85 = (v8177 * v8145)
   t86 = (v8145 * v8157)
   t87 = (v8179 + v8173)
   t88 = (v8183 + v8173)
   t89 = (v8165 + v8203)
   t90 = (v8195 - v8203)
   t91 = (v8237 * v8239)
   t92 = (v8241 - v7716)
   t93 = (v7785 + v7716)
   t94 = (v8275 & v8273)
   t95 = (v8277 + v8277)
   t96 = (v7333 + v8273)
   t97 = (v8292 - v8284)
   t98 = (v8294 & v8304)
   t99 = (v8296 & v8304)
  t100 = (v8320 * v8239)
  t101 = (v8322 - v8265)
  t102 = (v8324 - v8265)
  t103 = (v8340 - v8336)
  t104 = (v8360 >> 0x23)
  t105 = (v7333 >> 0x22)
  t106 = zext<?>(v8376)
  t107 = concat(0x0, (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v8401)
  t109 = zext<?>(v8517)
  t110 = zext<?>(v8526)
  t111 = zext<?>(v8535)
  t112 = (v8536 << 0x23)
  t113 = (v8313 - v8265)
  t114 = (v8551 + v8544)
  t115 = (v8559 - v8336)
  t116 = (v8356 + v8336)
  t117 = (v8567 - v8356)
  t118 = (v8265 + v8575)
  t119 = (v8328 - v8575)
  t120 = (v9156 + v9126)
  t121 = (v12866 * v12868)
  t122 = (v12870 + v12874)
  t123 = (v12904 * v12868)
  t124 = (v12868 - v12910)
  t125 = (v12928 + v12936)
  t126 = (v12906 + v12874)
  t127 = (v13144 * v13146)
  t128 = (v13187 * v13146)
  t129 = (v13189 + v9490)
  t130 = (v13201 * v13146)
  t131 = (v13246 * v13167)
  t132 = zext<?>(v13453)
  t133 = zext<?>(v13456)
  t134 = zext<?>(v13464)
  t135 = zext<?>(v13475)
  t136 = zext<?>(v13480)
  t137 = zext<?>(v13488)
  t138 = zext<?>(v13497)
  t139 = zext<?>(v13500)
  t140 = zext<?>(v13509)
  t141 = (v13517 >> 0x1a)
  t142 = (v13526 >> 0x19)
  t143 = zext<?>(v13535)
  t144 = concat(0x0, ((v13552 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v13569) & ~(v13573)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v13577)
  t147 = zext<?>(v13588)
  t148 = zext<?>(v13593)
  t149 = zext<?>(v13601)
  t150 = zext<?>(v13610)
  t151 = zext<?>(v13619)
  t152 = (v13611 << 0x1a)
  t153 = (v13510 | v13627)
  t154 = (v13641 >> 0x34)
  t155 = (v13650 >> 0x33)
  t156 = zext<?>(v13659)
  t157 = concat(0x0, ((v13676 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((v13696 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v13700)
  t160 = zext<?>(v13708)
  t161 = concat(0x0, (((~(v13725) & ~(v13729)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v13733)
  t163 = zext<?>(v13742)
  t164 = concat(0x0, ((v13763 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v13767)
  t166 = zext<?>(v13775)
  t167 = zext<?>(v13783)
  t168 = zext<?>(v13791)
  t169 = zext<?>(v13800)
  t170 = (v13809 & v13634)
  t171 = zext<?>(v13818)
  t172 = (v13819 << 0x34)
  t173 = (v13811 | v13827)
  t174 = (v13893 - v13834)
  t175 = (v13909 * v13911)
  t176 = (v13943 * v13911)
  t177 = (v13911 * v13923)
  t178 = (v14261 * v14263)
  t179 = (v14295 * v14263)
  t180 = (v14263 * v14275)
  t181 = (v14355 * v14357)
  t182 = (v14359 - v13834)
  t183 = (v14393 & v14391)
  t184 = (v14395 + v14395)
  t185 = (v13451 + v14391)
  t186 = (v14410 - v14402)
  t187 = (v14412 & v14422)
  t188 = (v14414 & v14422)
  t189 = (v14438 * v14357)
  t190 = (v14440 - v14383)
  t191 = (v14442 - v14383)
  t192 = (v14478 >> 0x23)
  t193 = (v13451 >> 0x22)
  t194 = zext<?>(v14494)
  t195 = concat(0x0, (((~(v14511) & ~(v14515)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v14519)
  t197 = zext<?>(v14635)
  t198 = zext<?>(v14644)
  t199 = zext<?>(v14653)
  t200 = (v14654 << 0x23)
  t201 = (v14431 - v14383)
  t202 = (v14669 + v14662)
  t203 = (v15075 * v15169)
  t204 = (v15175 >> 0x20)
  t205 = (v15184 >> 0x3c)
  t206 = (v15177 >> (zext<64>(extract<7:0>(v15186)) & 0x3f))
  t207 = (v15193 ^ v15171)
  t208 = (v15200 * v15169)
  t209 = (v15207 ^ v15165)
  t210 = (v15272 * v15211)
  t211 = (v15165 ^ v15278)
  t212 = (v15280 ^ v15274)
  t213 = (v15294 * v15211)
  t214 = (v15300 - v15296)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v3040)
  t300 = extract<55:48>(v3040)
  t301 = extract<47:40>(v3040)
  t302 = extract<39:32>(v3040)
  t303 = extract<31:24>(v3040)
  t304 = extract<23:16>(v3040)
  t305 = extract<15:8>(v3040)
  t306 = extract<63:56>(v3072)
  t307 = extract<55:48>(v3072)
  t308 = extract<47:40>(v3072)
  t309 = extract<39:32>(v3072)
  t310 = extract<31:24>(v3072)
  t311 = extract<23:16>(v3072)
  t312 = extract<15:8>(v3072)
  t313 = extract<63:56>(v3085)
  t314 = extract<55:48>(v3085)
  t315 = extract<47:40>(v3085)
  t316 = extract<39:32>(v3085)
  t317 = extract<31:24>(v3085)
  t318 = extract<23:16>(v3085)
  t319 = extract<15:8>(v3085)
  t320 = extract<63:56>(v3111)
  t321 = extract<55:48>(v3111)
  t322 = extract<47:40>(v3111)
  t323 = extract<39:32>(v3111)
  t324 = extract<31:24>(v3111)
  t325 = extract<23:16>(v3111)
  t326 = extract<15:8>(v3111)
  t327 = extract<63:56>(v3137)
  t328 = extract<55:48>(v3137)
  t329 = extract<47:40>(v3137)
  t330 = extract<39:32>(v3137)
  t331 = extract<31:24>(v3137)
  t332 = extract<23:16>(v3137)
  t333 = extract<15:8>(v3137)
  t334 = extract<63:56>(v3150)
  t335 = extract<55:48>(v3150)
  t336 = extract<47:40>(v3150)
  t337 = extract<39:32>(v3150)
  t338 = extract<31:24>(v3150)
  t339 = extract<23:16>(v3150)
  t340 = extract<15:8>(v3150)
  t341 = extract<63:56>(v3163)
  t342 = extract<55:48>(v3163)
  t343 = extract<47:40>(v3163)
  t344 = extract<39:32>(v3163)
  t345 = extract<31:24>(v3163)
  t346 = extract<23:16>(v3163)
  t347 = extract<15:8>(v3163)
  t348 = extract<63:56>(v7005)
  t349 = extract<55:48>(v7005)
  t350 = extract<47:40>(v7005)
  t351 = extract<39:32>(v7005)
  t352 = extract<31:24>(v7005)
  t353 = extract<23:16>(v7005)
  t354 = extract<15:8>(v7005)
  t355 = extract<63:56>(v7187)
  t356 = extract<55:48>(v7187)
  t357 = extract<47:40>(v7187)
  t358 = extract<39:32>(v7187)
  t359 = extract<31:24>(v7187)
  t360 = extract<23:16>(v7187)
  t361 = extract<15:8>(v7187)
  t362 = extract<31:0>(v7333)
  t363 = (v7335 & 0x1bd717e)
  t364 = (v7338 + v7338)
  t365 = extract<31:0>((v7333 + v7355))
  t366 = (v7357 & 0x3ffffff)
  t367 = -(v7346)
  t368 = extract<31:0>((v7333 + v7371))
  t369 = (v7379 + 0x3bd717e)
  t370 = (v7382 & 0x3ffffff)
  t371 = (extract<31:0>(v7410) & 0x182ecd7)
  t372 = (v7362 - 0x3bd717e)
  t373 = (v7391 - v7362)
  t374 = (extract<31:0>(v7401) + extract<31:0>(v7440))
  t375 = extract<31:0>((v7460 + v7468))
  t376 = (v7470 & 0x3ffffff)
  t377 = (v7470 - v7417)
  t378 = (v7483 - extract<31:0>(v7457))
  t379 = (0x3ffffff & v7492)
  t380 = (extract<31:0>(v7534) & 0x79e)
  t381 = (v7475 - 0xc1766b)
  t382 = (v7459 & 0x3ffffff)
  t383 = (extract<31:0>(v7580) & extract<31:0>(v7440))
  t384 = (v7582 | extract<31:0>(v7564))
  t385 = (v7501 - v7475)
  t386 = (v7417 + extract<31:0>(v7457))
  t387 = -(v7615)
  t388 = (v7624 & 0x3ffffff)
  t389 = (extract<31:0>(v7647) & extract<31:0>(v7457))
  t390 = (v7649 | extract<31:0>(v7613))
  t391 = (v7657 | v7541)
  t392 = (v7590 + extract<31:0>(v7525))
  t393 = (v7673 - v7665)
  t394 = (v7682 + 0xbcf)
  t395 = extract<63:56>(v7877)
  t396 = extract<55:48>(v7877)
  t397 = extract<47:40>(v7877)
  t398 = extract<39:32>(v7877)
  t399 = extract<31:24>(v7877)
  t400 = extract<23:16>(v7877)
  t401 = extract<15:8>(v7877)
  t402 = (extract<31:0>(v8369) & 0xef32b0)
  t403 = (v8313 - v8306)
  t404 = (extract<31:0>(v8399) | v8376)
  t405 = (v8306 - v8273)
  t406 = extract<63:56>(v8432)
  t407 = extract<55:48>(v8432)
  t408 = extract<47:40>(v8432)
  t409 = extract<39:32>(v8432)
  t410 = extract<31:24>(v8432)
  t411 = extract<23:16>(v8432)
  t412 = extract<15:8>(v8432)
  t413 = extract<63:56>(v8445)
  t414 = extract<55:48>(v8445)
  t415 = extract<47:40>(v8445)
  t416 = extract<39:32>(v8445)
  t417 = extract<31:24>(v8445)
  t418 = extract<23:16>(v8445)
  t419 = extract<15:8>(v8445)
  t420 = extract<63:56>(v8257)
  t421 = extract<55:48>(v8257)
  t422 = extract<47:40>(v8257)
  t423 = extract<39:32>(v8257)
  t424 = extract<31:24>(v8257)
  t425 = extract<23:16>(v8257)
  t426 = extract<15:8>(v8257)
  t427 = extract<63:56>(v8482)
  t428 = extract<55:48>(v8482)
  t429 = extract<47:40>(v8482)
  t430 = extract<39:32>(v8482)
  t431 = extract<31:24>(v8482)
  t432 = extract<23:16>(v8482)
  t433 = extract<15:8>(v8482)
  t434 = extract<63:56>(v8229)
  t435 = extract<55:48>(v8229)
  t436 = extract<47:40>(v8229)
  t437 = extract<39:32>(v8229)
  t438 = extract<31:24>(v8229)
  t439 = extract<23:16>(v8229)
  t440 = extract<15:8>(v8229)
  t441 = (extract<31:0>(v8362) + zext<?>(v8411))
  t442 = (v8517 - v8401)
  t443 = (v8526 + 0x10779958)
  t444 = extract<63:56>(v8629)
  t445 = extract<55:48>(v8629)
  t446 = extract<47:40>(v8629)
  t447 = extract<39:32>(v8629)
  t448 = extract<31:24>(v8629)
  t449 = extract<23:16>(v8629)
  t450 = extract<15:8>(v8629)
  t451 = extract<63:56>(v8883)
  t452 = extract<55:48>(v8883)
  t453 = extract<47:40>(v8883)
  t454 = extract<39:32>(v8883)
  t455 = extract<31:24>(v8883)
  t456 = extract<23:16>(v8883)
  t457 = extract<15:8>(v8883)
  t458 = extract<63:56>(v9158)
  t459 = extract<55:48>(v9158)
  t460 = extract<47:40>(v9158)
  t461 = extract<39:32>(v9158)
  t462 = extract<31:24>(v9158)
  t463 = extract<23:16>(v9158)
  t464 = extract<15:8>(v9158)
  t465 = extract<63:56>(v9190)
  t466 = extract<55:48>(v9190)
  t467 = extract<47:40>(v9190)
  t468 = extract<39:32>(v9190)
  t469 = extract<31:24>(v9190)
  t470 = extract<23:16>(v9190)
  t471 = extract<15:8>(v9190)
  t472 = extract<63:56>(v9203)
  t473 = extract<55:48>(v9203)
  t474 = extract<47:40>(v9203)
  t475 = extract<39:32>(v9203)
  t476 = extract<31:24>(v9203)
  t477 = extract<23:16>(v9203)
  t478 = extract<15:8>(v9203)
  t479 = extract<63:56>(v9229)
  t480 = extract<55:48>(v9229)
  t481 = extract<47:40>(v9229)
  t482 = extract<39:32>(v9229)
  t483 = extract<31:24>(v9229)
  t484 = extract<23:16>(v9229)
  t485 = extract<15:8>(v9229)
  t486 = extract<63:56>(v9255)
  t487 = extract<55:48>(v9255)
  t488 = extract<47:40>(v9255)
  t489 = extract<39:32>(v9255)
  t490 = extract<31:24>(v9255)
  t491 = extract<23:16>(v9255)
  t492 = extract<15:8>(v9255)
  t493 = extract<63:56>(v9268)
  t494 = extract<55:48>(v9268)
  t495 = extract<47:40>(v9268)
  t496 = extract<39:32>(v9268)
  t497 = extract<31:24>(v9268)
  t498 = extract<23:16>(v9268)
  t499 = extract<15:8>(v9268)
  t500 = extract<63:56>(v9281)
  t501 = extract<55:48>(v9281)
  t502 = extract<47:40>(v9281)
  t503 = extract<39:32>(v9281)
  t504 = extract<31:24>(v9281)
  t505 = extract<23:16>(v9281)
  t506 = extract<15:8>(v9281)
  t507 = extract<63:56>(v13305)
  t508 = extract<55:48>(v13305)
  t509 = extract<47:40>(v13305)
  t510 = extract<39:32>(v13305)
  t511 = extract<31:24>(v13305)
  t512 = extract<23:16>(v13305)
  t513 = extract<15:8>(v13305)
  t514 = extract<31:0>(v13451)
  t515 = (v13453 & 0x1bd717e)
  t516 = (v13456 + v13456)
  t517 = extract<31:0>((v13451 + v13473))
  t518 = (v13475 & 0x3ffffff)
  t519 = -(v13464)
  t520 = extract<31:0>((v13451 + v13489))
  t521 = (v13497 + 0x3bd717e)
  t522 = (v13500 & 0x3ffffff)
  t523 = (extract<31:0>(v13528) & 0x182ecd7)
  t524 = (v13480 - 0x3bd717e)
  t525 = (v13509 - v13480)
  t526 = (extract<31:0>(v13519) + extract<31:0>(v13558))
  t527 = extract<31:0>((v13578 + v13586))
  t528 = (v13588 & 0x3ffffff)
  t529 = (v13588 - v13535)
  t530 = (v13601 - extract<31:0>(v13575))
  t531 = (0x3ffffff & v13610)
  t532 = (extract<31:0>(v13652) & 0x79e)
  t533 = (v13593 - 0xc1766b)
  t534 = (v13577 & 0x3ffffff)
  t535 = (extract<31:0>(v13698) & extract<31:0>(v13558))
  t536 = (v13700 | extract<31:0>(v13682))
  t537 = (v13619 - v13593)
  t538 = (v13535 + extract<31:0>(v13575))
  t539 = -(v13733)
  t540 = (v13742 & 0x3ffffff)
  t541 = (extract<31:0>(v13765) & extract<31:0>(v13575))
  t542 = (v13767 | extract<31:0>(v13731))
  t543 = (v13775 | v13659)
  t544 = (v13708 + extract<31:0>(v13643))
  t545 = (v13791 - v13783)
  t546 = (v13800 + 0xbcf)
  t547 = extract<63:56>(v13995)
  t548 = extract<55:48>(v13995)
  t549 = extract<47:40>(v13995)
  t550 = extract<39:32>(v13995)
  t551 = extract<31:24>(v13995)
  t552 = extract<23:16>(v13995)
  t553 = extract<15:8>(v13995)
  t554 = (extract<31:0>(v14487) & 0xef32b0)
  t555 = (v14431 - v14424)
  t556 = (extract<31:0>(v14517) | v14494)
  t557 = (v14424 - v14391)
  t558 = extract<63:56>(v14563)
  t559 = extract<55:48>(v14563)
  t560 = extract<47:40>(v14563)
  t561 = extract<39:32>(v14563)
  t562 = extract<31:24>(v14563)
  t563 = extract<23:16>(v14563)
  t564 = extract<15:8>(v14563)
  t565 = extract<63:56>(v14375)
  t566 = extract<55:48>(v14375)
  t567 = extract<47:40>(v14375)
  t568 = extract<39:32>(v14375)
  t569 = extract<31:24>(v14375)
  t570 = extract<23:16>(v14375)
  t571 = extract<15:8>(v14375)
  t572 = extract<63:56>(v14600)
  t573 = extract<55:48>(v14600)
  t574 = extract<47:40>(v14600)
  t575 = extract<39:32>(v14600)
  t576 = extract<31:24>(v14600)
  t577 = extract<23:16>(v14600)
  t578 = extract<15:8>(v14600)
  t579 = extract<63:56>(v14347)
  t580 = extract<55:48>(v14347)
  t581 = extract<47:40>(v14347)
  t582 = extract<39:32>(v14347)
  t583 = extract<31:24>(v14347)
  t584 = extract<23:16>(v14347)
  t585 = extract<15:8>(v14347)
  t586 = (extract<31:0>(v14480) + zext<?>(v14529))
  t587 = (v14635 - v14519)
  t588 = (v14644 + 0x10779958)
  t589 = extract<63:56>(v14747)
  t590 = extract<55:48>(v14747)
  t591 = extract<47:40>(v14747)
  t592 = extract<39:32>(v14747)
  t593 = extract<31:24>(v14747)
  t594 = extract<23:16>(v14747)
  t595 = extract<15:8>(v14747)
  t596 = extract<63:56>(v15055)
  t597 = extract<55:48>(v15055)
  t598 = extract<47:40>(v15055)
  t599 = extract<39:32>(v15055)
  t600 = extract<31:24>(v15055)
  t601 = extract<23:16>(v15055)
  t602 = extract<15:8>(v15055)
  t603 = extract<63:56>(v15031)
  t604 = extract<55:48>(v15031)
  t605 = extract<47:40>(v15031)
  t606 = extract<39:32>(v15031)
  t607 = extract<31:24>(v15031)
  t608 = extract<23:16>(v15031)
  t609 = extract<15:8>(v15031)
  t610 = extract<63:56>(v15039)
  t611 = extract<55:48>(v15039)
  t612 = extract<47:40>(v15039)
  t613 = extract<39:32>(v15039)
  t614 = extract<31:24>(v15039)
  t615 = extract<23:16>(v15039)
  t616 = extract<15:8>(v15039)
  t617 = extract<63:56>(v15071)
  t618 = extract<55:48>(v15071)
  t619 = extract<47:40>(v15071)
  t620 = extract<39:32>(v15071)
  t621 = extract<31:24>(v15071)
  t622 = extract<23:16>(v15071)
  t623 = extract<15:8>(v15071)
  t624 = extract<63:56>(v15069)
  t625 = extract<55:48>(v15069)
  t626 = extract<47:40>(v15069)
  t627 = extract<39:32>(v15069)
  t628 = extract<31:24>(v15069)
  t629 = extract<23:16>(v15069)
  t630 = extract<15:8>(v15069)
  t631 = extract<7:0>(v15296)
  t632 = (0x2 * extract<7:0>(v15296))
  t633 = (0x3 * extract<7:0>(v15296))
  t634 = (0x4 * extract<7:0>(v15296))
  t635 = (0x5 * extract<7:0>(v15296))
  t636 = (0x6 * extract<7:0>(v15296))
  t637 = (0x7 * extract<7:0>(v15296))
  t638 = (0x8 * extract<7:0>(v15296))
  t639 = (0x9 * extract<7:0>(v15296))
  t640 = (0xa * extract<7:0>(v15296))
  t641 = (0xb * extract<7:0>(v15296))
  t642 = (0xc * extract<7:0>(v15296))
  t643 = (0xd * extract<7:0>(v15296))
  t644 = (0xe * extract<7:0>(v15296))
  t645 = (0xf * extract<7:0>(v15296))
  t646 = (0x10 * extract<7:0>(v15296))
  t647 = (0x11 * extract<7:0>(v15296))
  t648 = (0x12 * extract<7:0>(v15296))
  t649 = (0x13 * extract<7:0>(v15296))
  t650 = (0x14 * extract<7:0>(v15296))
  t651 = (0x15 * extract<7:0>(v15296))
  t652 = (0x16 * extract<7:0>(v15296))
  t653 = (0x17 * extract<7:0>(v15296))
  t654 = (0x18 * extract<7:0>(v15296))
  t655 = (0x19 * extract<7:0>(v15296))
  t656 = (0x1a * extract<7:0>(v15296))
  t657 = (0x1b * extract<7:0>(v15296))
  t658 = (0x1c * extract<7:0>(v15296))
  t659 = (0x1d * extract<7:0>(v15296))
  t660 = (0x1e * extract<7:0>(v15296))
  t661 = (0x1f * extract<7:0>(v15296))
  t662 = (0x20 * extract<7:0>(v15296))
  t663 = (0x21 * extract<7:0>(v15296))
  t664 = (0x22 * extract<7:0>(v15296))
  t665 = (0x23 * extract<7:0>(v15296))
  t666 = (0x24 * extract<7:0>(v15296))
  t667 = (0x25 * extract<7:0>(v15296))
  t668 = (0x26 * extract<7:0>(v15296))
  t669 = (0x27 * extract<7:0>(v15296))
  t670 = (0x28 * extract<7:0>(v15296))
  t671 = (0x29 * extract<7:0>(v15296))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a00c7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418ad12e: mov rbp, rsp
    rbp = v2770;

    // 0x1418ad138: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1418ad140: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1418ad15c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1418ad164: mov r10, r12
    r10 = v2673;

    // 0x1418ad16e: mov rdx, rcx
    rdx = v2792;

    // 0x1418ad187: mov r14, rax
    r14 = v2842;

    // 0x1418ad191: mov rax, r8
    rax = v2851;

    // 0x1418ad197: mov r13, rcx
    r13 = v2792;

    // 0x1418ad19a: mov rcx, rax
    rcx = v2855;

    // 0x1418ad1c1: add rcx, rdi
    rcx = v2899;

    // 0x1418ad1d1: mov rdi, rax
    rdi = v2855;

    // 0x1418ad1fc: add rdi, r9
    rdi = v2954;

    // 0x1418ad22e: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x1418ad235: add r9, rsi
    r9 = t1;

    // 0x1418ad23c: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x1418ad243: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x1418ad24e: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x1418ad25e: mov rsi, qword ptr [r10 + 0x88]
    rsi = v2058;

    // 0x1418ad26c: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x1418ad27a: mov rsi, qword ptr [r10 + 0xe8]
    rsi = v2051;

    // 0x1418ad285: mov rsi, qword ptr [r10 + 0x100]
    rsi = v2055;

    // 0x1418ad293: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2049;

    // 0x1418ad2ad: mov rdi, rcx
    rdi = v3182;

    // 0x1418ad2d0: or rdi, r9
    rdi = v3197;

    // 0x1418ad2d3: mov r9, r8
    r9 = v2851;

    // 0x1418ad2e0: add r9, rdi
    r9 = v3244;

    // 0x1418ad2eb: mov rsi, r8
    rsi = v2851;

    // 0x1418ad2ee: sub rsi, rcx
    rsi = v3279;

    // 0x1418ad2f8: add rsi, rcx
    rsi = v3289;

    // 0x1418ad308: mov rdi, rax
    rdi = v2855;

    // 0x1418ad32f: add rdx, r9
    rdx = v3348;

    // 0x1418ad345: mov rsi, qword ptr [rdx + r12]
    rsi = v3176;

    // 0x1418ad350: mov rcx, rsi
    rcx = v3389;

    // 0x1418ad36e: or rsi, rdx
    rsi = v3413;

    // 0x1418ad37f: add r8, rsi
    r8 = v3465;

    // 0x1418ad3cb: imul r10, rsi
    r10 = v3569;

    // 0x1418ad3f3: mov rdi, rsi
    rdi = v3612;

    // 0x1418ad3fd: mov rcx, qword ptr [r8 + r12]
    rcx = v3176;

    // 0x1418ad40f: mov rdx, r12
    rdx = v3659;

    // 0x1418ad44a: add rdx, rsi
    rdx = v3729;

    // 0x1418ad44d: imul rcx, rdi
    rcx = v3679;

    // 0x1418ad46b: add r10, rax
    r10 = v3775;

    // 0x1418ad473: mov r15, r11
    r15 = v2815;

    // 0x1418ad476: mov rax, r11
    rax = v2815;

    // 0x1418ad47c: mov rcx, r11
    rcx = v2815;

    // 0x1418ad4a2: mov rdi, rdx
    rdi = v3855;

    // 0x1418ad4b0: add rdi, r13
    rdi = v3868;

    // 0x1418ad4ba: mov rbx, rsi
    rbx = v3880;

    // 0x1418ad4c1: add rbx, rdi
    rbx = v3872;

    // 0x1418ad53f: mov rcx, r9
    rcx = v3910;

    // 0x1418ad602: mov rax, qword ptr [rbp - 0x88]
    rax = v3124;

    // 0x1418ad609: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3837;

    // 0x1418ad62a: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x1418ad634: imul rdx, qword ptr [rbp - 8]
    rdx = v4456;

    // 0x1418ad659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2813;

    // 0x1418ad661: add rax, rsi
    rax = v4515;

    // 0x1418ad69f: add rsi, rcx
    rsi = v4592;

    // 0x1418ad6a2: mov r13, qword ptr [rbp - 0x78]
    r13 = v2815;

    // 0x1418ad6b3: mov r8, rdi
    r8 = v4610;

    // 0x1418ad6b6: xor r8, r10
    r8 = v4612;

    // 0x1418ad6bd: mov rdx, r8
    rdx = v4623;

    // 0x1418ad6c7: mov rax, r9
    rax = v4466;

    // 0x1418ad6d2: mov r9, r8
    r9 = v4623;

    // 0x1418ad6ed: mov rbx, rdi
    rbx = v4610;

    // 0x1418ad6f0: xor rbx, r11
    rbx = v4682;

    // 0x1418ad6f7: mov rdx, rbx
    rdx = v4693;

    // 0x1418ad6fe: mov r8, rbx
    r8 = v4693;

    // 0x1418ad724: mov r11, rdi
    r11 = v4610;

    // 0x1418ad727: xor r11, r10
    r11 = v4748;

    // 0x1418ad72e: mov rdx, r11
    rdx = v4759;

    // 0x1418ad735: mov rbx, r11
    rbx = v4759;

    // 0x1418ad744: shr rbx, cl
    rbx = v4780;

    // 0x1418ad775: xor rdi, r10
    rdi = v4832;

    // 0x1418ad77c: mov rdx, rdi
    rdx = v4841;

    // 0x1418ad783: mov r11, rdi
    r11 = v4841;

    // 0x1418ad791: or r9, r14
    r9 = v4798;

    // 0x1418ad7ab: or rcx, r9
    rcx = v4874;

    // 0x1418ad7d4: mov r9, rcx
    r9 = v4923;

    // 0x1418ad7d7: mov r10, rcx
    r10 = v4923;

    // 0x1418ad7da: xor r9, rdi
    r9 = v4927;

    // 0x1418ad7e1: mov rsi, r9
    rsi = v4940;

    // 0x1418ad7f0: mov r8, r9
    r8 = v4940;

    // 0x1418ad80e: mov r9, r10
    r9 = v4931;

    // 0x1418ad811: mov r11, r10
    r11 = v4931;

    // 0x1418ad814: xor r9, rdi
    r9 = v5001;

    // 0x1418ad81b: mov rsi, r9
    rsi = v5014;

    // 0x1418ad822: mov r10, r9
    r10 = v5014;

    // 0x1418ad850: mov r10, r11
    r10 = v5005;

    // 0x1418ad853: mov rbx, r11
    rbx = v5005;

    // 0x1418ad856: xor r10, r9
    r10 = v5075;

    // 0x1418ad85d: mov rsi, r10
    rsi = v5088;

    // 0x1418ad864: mov r11, r10
    r11 = v5088;

    // 0x1418ad892: mov r11, rbx
    r11 = v5079;

    // 0x1418ad895: mov r14, rbx
    r14 = v5079;

    // 0x1418ad89f: xor r11, r10
    r11 = v5148;

    // 0x1418ad8a6: mov rsi, r11
    rsi = v5172;

    // 0x1418ad8ad: mov rbx, r11
    rbx = v5172;

    // 0x1418ad8e3: mov r10, r14
    r10 = v5152;

    // 0x1418ad8e6: xor r10, r9
    r10 = v5248;

    // 0x1418ad8ed: mov rsi, r10
    rsi = v5259;

    // 0x1418ad8f4: mov r11, r10
    r11 = v5259;

    // 0x1418ad91d: mov r14, rdx
    r14 = v5327;

    // 0x1418ad92a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3098;

    // 0x1418ad92e: mov r11, r8
    r11 = v5333;

    // 0x1418ad938: mov rsi, r11
    rsi = v5344;

    // 0x1418ad941: mov rdi, rax
    rdi = v4638;

    // 0x1418ad94a: mov r9, r11
    r9 = v5344;

    // 0x1418ad95a: mov r12, r14
    r12 = v5396;

    // 0x1418ad96b: mov r14, r8
    r14 = v5333;

    // 0x1418ad96e: mov rax, r8
    rax = v5333;

    // 0x1418ad978: mov rsi, r14
    rsi = v5429;

    // 0x1418ad97f: mov r8, r14
    r8 = v5429;

    // 0x1418ad9a7: mov r14, rax
    r14 = v5420;

    // 0x1418ad9aa: mov r11, rax
    r11 = v5420;

    // 0x1418ad9b4: mov rsi, r11
    rsi = v5504;

    // 0x1418ad9bb: mov rbx, r11
    rbx = v5504;

    // 0x1418ad9f2: mov r12, qword ptr [rbp - 8]
    r12 = v3537;

    // 0x1418ada07: sub r9, r15
    r9 = v5599;

    // 0x1418ada11: imul r9, rax
    r9 = v5609;

    // 0x1418ada25: mov r11, r14
    r11 = v5493;

    // 0x1418ada28: mov rax, r14
    rax = v5493;

    // 0x1418ada32: mov rsi, r11
    rsi = v5643;

    // 0x1418ada39: mov r14, r11
    r14 = v5643;

    // 0x1418ada4d: mov r10, r12
    r10 = v5579;

    // 0x1418ada72: mov r12, rsi
    r12 = v5719;

    // 0x1418ada83: mov r11, rax
    r11 = v5634;

    // 0x1418ada8d: mov rsi, r11
    rsi = v5750;

    // 0x1418ada94: mov rbx, r11
    rbx = v5750;

    // 0x1418adaab: add r9, r15
    r9 = v5617;

    // 0x1418adac2: add r14, r9
    r14 = v5801;

    // 0x1418adacf: mov r9, r13
    r9 = v4608;

    // 0x1418adad2: mov r8, r13
    r8 = v4608;

    // 0x1418adad5: xor r8, rdi
    r8 = v5839;

    // 0x1418adadc: mov rdx, r8
    rdx = v5852;

    // 0x1418adae3: mov rsi, r8
    rsi = v5852;

    // 0x1418adb06: mov r8, r9
    r8 = v5841;

    // 0x1418adb09: mov r10, r9
    r10 = v5841;

    // 0x1418adb0c: xor r8, rdi
    r8 = v5898;

    // 0x1418adb13: mov rdx, r8
    rdx = v5911;

    // 0x1418adb1a: mov r9, r8
    r9 = v5911;

    // 0x1418adb49: mov r9, r10
    r9 = v5902;

    // 0x1418adb4c: mov r12, r10
    r12 = v5902;

    // 0x1418adb4f: xor r9, r8
    r9 = v5971;

    // 0x1418adb56: mov rdx, r9
    rdx = v5984;

    // 0x1418adb5d: mov r10, r9
    r10 = v5984;

    // 0x1418adb82: mov r15, qword ptr [rbp - 0x60]
    r15 = v2794;

    // 0x1418adb89: mov r11, qword ptr [rbp - 0x38]
    r11 = v3612;

    // 0x1418adba4: imul r9, rax
    r9 = v6059;

    // 0x1418adbb8: mov r8, r12
    r8 = v5975;

    // 0x1418adbbb: xor r8, rdi
    r8 = v6093;

    // 0x1418adbc2: mov rdx, r8
    rdx = v6104;

    // 0x1418adbc9: mov r10, r8
    r10 = v6104;

    // 0x1418adbf6: mov r10, rdx
    r10 = v6179;

    // 0x1418adc03: mov r8, r12
    r8 = v5975;

    // 0x1418adc06: xor r8, rdi
    r8 = v6183;

    // 0x1418adc0d: mov rdx, r8
    rdx = v6194;

    // 0x1418adc14: mov r11, r8
    r11 = v6194;

    // 0x1418adc28: mov r13, r10
    r13 = v6229;

    // 0x1418adc3c: mov rax, r11
    rax = v6249;

    // 0x1418adc5c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3635;

    // 0x1418adc63: mov r8, r11
    r8 = v6297;

    // 0x1418adc66: xor r8, rdi
    r8 = v6295;

    // 0x1418adc6d: mov rdx, r8
    rdx = v6308;

    // 0x1418adc7b: mov r10, r8
    r10 = v6308;

    // 0x1418adc95: mov r15, r11
    r15 = v6297;

    // 0x1418adc98: xor r15, rbx
    r15 = v6365;

    // 0x1418adc9f: mov rdx, r15
    rdx = v6376;

    // 0x1418adca6: mov r8, r15
    r8 = v6376;

    // 0x1418adccb: mov r12, r11
    r12 = v6297;

    // 0x1418adcce: xor r12, r15
    r12 = v6431;

    // 0x1418adcd5: mov rdx, r12
    rdx = v6442;

    // 0x1418adcdc: mov rdi, r12
    rdi = v6442;

    // 0x1418add0a: mov r15, r11
    r15 = v6297;

    // 0x1418add0d: xor r15, r8
    r15 = v6502;

    // 0x1418add14: mov rdx, r15
    rdx = v6513;

    // 0x1418add1b: mov r12, r15
    r12 = v6513;

    // 0x1418add62: mov rax, qword ptr [rbp - 0x10]
    rax = v2813;

    // 0x1418add68: mov rdx, rcx
    rdx = v6617;

    // 0x1418add6b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2849;

    // 0x1418add76: add rax, rsi
    rax = v6635;

    // 0x1418add8a: mov rbx, rdx
    rbx = v6624;

    // 0x1418add8d: add rax, rcx
    rax = v6637;

    // 0x1418adda4: add r14, rsi
    r14 = v6687;

    // 0x1418adda7: add r14, rcx
    r14 = v6695;

    // 0x1418addb2: mov r15, rax
    r15 = v6711;

    // 0x1418addc2: add r14, rdx
    r14 = v6721;

    // 0x1418addd3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3072;

    // 0x1418addda: imul rax, rcx
    rax = t2;

    // 0x1418addde: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3008;

    // 0x1418adde5: add rax, rdi
    rax = t3;

    // 0x1418added: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3040;

    // 0x1418addf1: sub rsi, rax
    rsi = v6770;

    // 0x1418addf4: mov r10, qword ptr [rbp - 0x18]
    r10 = v5581;

    // 0x1418addf8: imul rsi, r10
    rsi = v6772;

    // 0x1418ade06: imul rdx, rcx
    rdx = t4;

    // 0x1418ade0a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2987;

    // 0x1418ade0e: sub rcx, r8
    rcx = t5;

    // 0x1418ade11: sub rcx, rax
    rcx = v6794;

    // 0x1418ade14: sub rcx, rsi
    rcx = t6;

    // 0x1418ade21: add rcx, r9
    rcx = t7;

    // 0x1418ade24: add rdx, rdi
    rdx = t8;

    // 0x1418ade27: add rdi, r11
    rdi = v6756;

    // 0x1418ade2a: sub rdx, rax
    rdx = v6828;

    // 0x1418ade2d: sub rdi, rax
    rdi = v6836;

    // 0x1418ade30: add rax, r8
    rax = v6792;

    // 0x1418ade33: sub rdx, rsi
    rdx = t9;

    // 0x1418ade36: sub rdi, rsi
    rdi = t10;

    // 0x1418ade39: add rax, rsi
    rax = t11;

    // 0x1418ade3c: mov rsi, rcx
    rsi = v6820;

    // 0x1418ade3f: mov r9, qword ptr [rbp - 8]
    r9 = v5719;

    // 0x1418ade47: sub rdx, rsi
    rdx = v6868;

    // 0x1418ade4a: sub rdi, rsi
    rdi = v6876;

    // 0x1418ade4d: sub rcx, rsi
    rcx = v6820;

    // 0x1418ade50: add rax, rsi
    rax = v6884;

    // 0x1418ade53: or r13, qword ptr [rbp - 0x30]
    r13 = v6067;

    // 0x1418ade57: imul rdx, r13
    rdx = v6900;

    // 0x1418ade5b: mov r11, r13
    r11 = v6932;

    // 0x1418ade5e: mov rsi, rdi
    rsi = v6908;

    // 0x1418ade61: sub rsi, rdx
    rsi = t12;

    // 0x1418ade64: sub rcx, rdx
    rcx = t13;

    // 0x1418ade67: add rax, rdx
    rax = t14;

    // 0x1418ade6e: sub rcx, rsi
    rcx = v6955;

    // 0x1418ade71: add rax, rsi
    rax = v6963;

    // 0x1418ade7e: add rdx, rax
    rdx = t15;

    // 0x1418ade85: add rdx, rcx
    rdx = v6993;

    // 0x1418ade9a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3085;

    // 0x1418ade9e: imul rdi, r8
    rdi = t16;

    // 0x1418adea2: mov r13, r9
    r13 = v6894;

    // 0x1418adea5: or r13, r10
    r13 = v6780;

    // 0x1418adea8: mov rcx, r13
    rcx = v7036;

    // 0x1418adeab: imul rcx, r8
    rcx = v7028;

    // 0x1418adeb9: mov rax, rcx
    rax = v7045;

    // 0x1418adebc: imul rax, rdx
    rax = t17;

    // 0x1418adec0: add rax, rdi
    rax = t18;

    // 0x1418adec3: imul rcx, rsi
    rcx = t19;

    // 0x1418adecb: imul rsi, r8
    rsi = t20;

    // 0x1418adecf: add rsi, qword ptr [rbp - 0xc8]
    rsi = v7071;

    // 0x1418adee0: imul rdi, r8
    rdi = t21;

    // 0x1418adee4: add rdi, rcx
    rdi = t22;

    // 0x1418adeeb: imul rdi, r11
    rdi = v7089;

    // 0x1418adeef: add rax, rdi
    rax = t23;

    // 0x1418adef2: sub rcx, rdi
    rcx = t24;

    // 0x1418adef5: mov rdi, r8
    rdi = v7028;

    // 0x1418adef8: imul rdi, rdx
    rdi = t25;

    // 0x1418adefc: add rsi, rcx
    rsi = t26;

    // 0x1418adeff: add rdi, rcx
    rdi = t27;

    // 0x1418adf0a: add rax, rsi
    rax = v7112;

    // 0x1418adf0d: sub rdi, rsi
    rdi = v7142;

    // 0x1418adf10: mov r14, r15
    r14 = v6717;

    // 0x1418adf17: add rdi, rax
    rdi = v7165;

    // 0x1418adf2c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3098;

    // 0x1418adf34: mov rsi, r13
    rsi = v7036;

    // 0x1418adf37: imul rsi, r8
    rsi = v7210;

    // 0x1418adf45: mov rax, rsi
    rax = v7218;

    // 0x1418adf5d: mov rdx, r8
    rdx = v7210;

    // 0x1418adf6e: imul rcx, r11
    rcx = v7254;

    // 0x1418adf78: mov rcx, rbx
    rcx = v6659;

    // 0x1418adf7b: or rcx, r15
    rcx = v6717;

    // 0x1418adf86: add rdx, rax
    rdx = v7274;

    // 0x1418adf8d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3111;

    // 0x1418adf94: mov eax, r15d
    rax = t28;

    // 0x1418adf97: and eax, 0x1bd717e
    rax = t29;

    // 0x1418adf9c: add eax, eax
    rax = t30;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    rdi = t31;

    // 0x1418adfac: and edi, ebx
    rdi = t32;

    // 0x1418adfae: neg eax
    rax = t33;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    r11 = t34;

    // 0x1418adfb4: add r11d, 0x3bd717e
    r11 = t35;

    // 0x1418adfbb: and r11d, ebx
    r11 = t36;

    // 0x1418adfbe: mov r8, r15
    r8 = v7333;

    // 0x1418adfc1: shr r8, 0x1a
    r8 = t37;

    // 0x1418adfc5: mov rsi, r15
    rsi = v7333;

    // 0x1418adfc8: shr rsi, 0x19
    rsi = t38;

    // 0x1418adfcc: and esi, 0x182ecd7
    rsi = t39;

    // 0x1418adfd7: setb r9b
    r9 = t40;

    // 0x1418adfe1: seta r12b
    r12 = t41;

    // 0x1418adfe5: add r8d, r9d
    r8 = t42;

    // 0x1418adfed: lea ecx, [r8 + rax]
    rcx = t43;

    // 0x1418adff1: mov edi, ecx
    rdi = t43;

    // 0x1418adff3: and edi, ebx
    rdi = t44;

    // 0x1418adff5: sub ecx, esi
    rcx = t45;

    // 0x1418adff7: sub ecx, r12d
    rcx = t46;

    // 0x1418adffa: and ebx, ecx
    rbx = t47;

    // 0x1418adffc: shl rcx, 0x1a
    rcx = t48;

    // 0x1418ae000: or r11, rcx
    r11 = t49;

    // 0x1418ae003: mov r10, r15
    r10 = v7333;

    // 0x1418ae006: shr r10, 0x34
    r10 = t50;

    // 0x1418ae00a: mov rdx, r15
    rdx = v7333;

    // 0x1418ae00d: shr rdx, 0x33
    rdx = t51;

    // 0x1418ae011: and edx, 0x79e
    rdx = t52;

    // 0x1418ae01b: setb cl
    rcx = t53;

    // 0x1418ae027: sete al
    rax = t54;

    // 0x1418ae02a: and eax, r9d
    rax = t55;

    // 0x1418ae02d: or eax, ecx
    rax = t56;

    // 0x1418ae033: seta cl
    rcx = t57;

    // 0x1418ae036: add esi, r12d
    rsi = t58;

    // 0x1418ae039: neg esi
    rsi = t59;

    // 0x1418ae043: sete dil
    rdi = t60;

    // 0x1418ae047: and edi, r12d
    rdi = t61;

    // 0x1418ae04a: or edi, ecx
    rdi = t62;

    // 0x1418ae04c: or edi, edx
    rdi = t63;

    // 0x1418ae04e: add eax, r10d
    rax = t64;

    // 0x1418ae051: sub eax, edi
    rax = t65;

    // 0x1418ae05d: and r12, r11
    r12 = t66;

    // 0x1418ae060: add eax, 0xbcf
    rax = t67;

    // 0x1418ae065: shl rax, 0x34
    rax = t68;

    // 0x1418ae069: or r12, rax
    r12 = t69;

    // 0x1418ae06c: mov rax, qword ptr [rbp - 0x30]
    rax = v6067;

    // 0x1418ae077: or rax, r14
    rax = v7723;

    // 0x1418ae07a: or rax, r13
    rax = v7736;

    // 0x1418ae07d: mov r10, qword ptr [rbp - 0x40]
    r10 = v5396;

    // 0x1418ae081: or rax, r10
    rax = v7743;

    // 0x1418ae084: or rax, qword ptr [rbp - 0x38]
    rax = v7752;

    // 0x1418ae088: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6659;

    // 0x1418ae08c: or rax, rbx
    rax = v7759;

    // 0x1418ae08f: mov rcx, r15
    rcx = v7333;

    // 0x1418ae092: sub rcx, r12
    rcx = t70;

    // 0x1418ae095: imul rcx, rax
    rcx = v7777;

    // 0x1418ae0a7: mov r9, qword ptr [rbp - 0x70]
    r9 = v3137;

    // 0x1418ae0ab: imul rsi, r9
    rsi = t71;

    // 0x1418ae0af: mov rdi, r13
    rdi = v7036;

    // 0x1418ae0b2: imul rdi, r9
    rdi = v7793;

    // 0x1418ae0c0: mov rax, rdi
    rax = v7801;

    // 0x1418ae0c3: imul rax, r8
    rax = t72;

    // 0x1418ae0c7: add rax, rsi
    rax = t73;

    // 0x1418ae0ca: imul rdi, rdx
    rdi = t74;

    // 0x1418ae0d8: imul rdx, r9
    rdx = t75;

    // 0x1418ae0dc: imul r9, r8
    r9 = t76;

    // 0x1418ae0e0: add rdx, rdi
    rdx = t77;

    // 0x1418ae0e3: add r9, rdi
    r9 = t78;

    // 0x1418ae0e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v6943;

    // 0x1418ae0ea: imul rdx, r11
    rdx = v7835;

    // 0x1418ae0ee: add rax, rdx
    rax = t79;

    // 0x1418ae0f1: sub r9, rdx
    r9 = t80;

    // 0x1418ae0f9: add r9, rax
    r9 = v7857;

    // 0x1418ae118: mov rsi, rax
    rsi = v7905;

    // 0x1418ae11e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5079;

    // 0x1418ae125: add r9, rsi
    r9 = v7909;

    // 0x1418ae12c: sub rsi, r9
    rsi = v7909;

    // 0x1418ae12f: add r9, rdx
    r9 = v7898;

    // 0x1418ae132: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4416;

    // 0x1418ae13c: imul r8, qword ptr [rbp - 0x18]
    r8 = v7949;

    // 0x1418ae14b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2815;

    // 0x1418ae15c: add rdx, rsi
    rdx = v7931;

    // 0x1418ae15f: add rsi, qword ptr [rbp - 0xd8]
    rsi = v7931;

    // 0x1418ae16f: mov rax, rdi
    rax = v7985;

    // 0x1418ae177: sub rdx, rax
    rdx = v8009;

    // 0x1418ae17a: sub rsi, rax
    rsi = v8017;

    // 0x1418ae17d: sub rdi, rax
    rdi = v7985;

    // 0x1418ae180: add r9, rax
    r9 = v8025;

    // 0x1418ae183: imul rdx, r11
    rdx = v8039;

    // 0x1418ae194: sub rdi, rsi
    rdi = v8083;

    // 0x1418ae197: add r9, rsi
    r9 = v8091;

    // 0x1418ae1ab: add rsi, rdi
    rsi = v8129;

    // 0x1418ae1bc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3150;

    // 0x1418ae1c3: imul rdi, r14
    rdi = t81;

    // 0x1418ae1c7: mov r8, r13
    r8 = v7036;

    // 0x1418ae1ca: imul r8, r14
    r8 = v8145;

    // 0x1418ae1d8: mov rax, r8
    rax = v8153;

    // 0x1418ae1db: imul rax, r9
    rax = t82;

    // 0x1418ae1df: add rax, rdi
    rax = t83;

    // 0x1418ae1e2: imul r8, rdx
    r8 = t84;

    // 0x1418ae1f0: imul rdx, r14
    rdx = t85;

    // 0x1418ae1f4: imul r14, r9
    r14 = t86;

    // 0x1418ae1f8: add rdx, r8
    rdx = t87;

    // 0x1418ae1fb: add r14, r8
    r14 = t88;

    // 0x1418ae1fe: imul rdx, r11
    rdx = v8187;

    // 0x1418ae202: mov rbx, r11
    rbx = v7851;

    // 0x1418ae205: add rax, rdx
    rax = t89;

    // 0x1418ae208: sub r14, rdx
    r14 = t90;

    // 0x1418ae210: add r14, rax
    r14 = v8209;

    // 0x1418ae21d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3163;

    // 0x1418ae224: imul rdx, r11
    rdx = t91;

    // 0x1418ae228: sub rdx, r12
    rdx = t92;

    // 0x1418ae22f: add rcx, r12
    rcx = t93;

    // 0x1418ae232: add rdx, r12
    rdx = v7716;

    // 0x1418ae23f: mov rdi, r15
    rdi = v7333;

    // 0x1418ae242: and rdi, r9
    rdi = t94;

    // 0x1418ae245: add rdi, rdi
    rdi = t95;

    // 0x1418ae248: lea rax, [r15 + r9]
    rax = t96;

    // 0x1418ae24c: mov r10, rax
    r10 = v8292;

    // 0x1418ae24f: sub rax, rdi
    rax = t97;

    // 0x1418ae25c: and r10, rdi
    r10 = t98;

    // 0x1418ae25f: and rax, rdi
    rax = t99;

    // 0x1418ae26c: mov rdi, r11
    rdi = v8239;

    // 0x1418ae26f: imul r8, r11
    r8 = t100;

    // 0x1418ae273: sub rdi, rdx
    rdi = t101;

    // 0x1418ae276: imul r13, rdi
    r13 = v8328;

    // 0x1418ae27a: sub r8, rdx
    r8 = t102;

    // 0x1418ae27d: sub r8, r13
    r8 = t103;

    // 0x1418ae280: imul r8, rbx
    r8 = v8348;

    // 0x1418ae284: mov r11, r15
    r11 = v7333;

    // 0x1418ae287: shr r11, 0x23
    r11 = t104;

    // 0x1418ae28b: shr r15, 0x22
    r15 = t105;

    // 0x1418ae28f: and r15d, 0xef32b0
    r15 = t106;

    // 0x1418ae29b: seta bl
    rbx = t107;

    // 0x1418ae29e: or ebx, r15d
    rbx = t108;

    // 0x1418ae2a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2817;

    // 0x1418ae2ab: mov r9, qword ptr [rbp - 0x50]
    r9 = v6729;

    // 0x1418ae2b3: mov r10, qword ptr [rbp - 0x58]
    r10 = v7005;

    // 0x1418ae2bc: mov r10, qword ptr [rbp - 0x68]
    r10 = v7187;

    // 0x1418ae2c5: mov r10, qword ptr [rbp - 0x48]
    r10 = v7314;

    // 0x1418ae2d6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7877;

    // 0x1418ae2f2: adc r11d, 0
    r11 = t109;

    // 0x1418ae2f6: sub r11d, ebx
    r11 = t110;

    // 0x1418ae2f9: add r11d, 0x10779958
    r11 = t111;

    // 0x1418ae300: shl r11, 0x23
    r11 = t112;

    // 0x1418ae304: sub rax, rdx
    rax = t113;

    // 0x1418ae307: add rax, r11
    rax = t114;

    // 0x1418ae30a: sub rax, r13
    rax = t115;

    // 0x1418ae30d: lea rcx, [r8 + r13]
    rcx = t116;

    // 0x1418ae311: sub rax, r8
    rax = t117;

    // 0x1418ae314: add rdx, rcx
    rdx = t118;

    // 0x1418ae317: sub rdi, rcx
    rdi = t119;

    // 0x1418ae31a: mov r8, qword ptr [rbp - 0x20]
    r8 = v6659;

    // 0x1418ae322: add rdx, rax
    rdx = v8585;

    // 0x1418ae325: sub rdi, rax
    rdi = v8593;

    // 0x1418ae328: mov r10, qword ptr [rbp - 0x90]
    r10 = v7181;

    // 0x1418ae333: add rdi, rdx
    rdi = v8607;

    // 0x1418ae35e: sub rcx, rax
    rcx = v8662;

    // 0x1418ae361: add rax, qword ptr [rbp - 0x80]
    rax = v3059;

    // 0x1418ae376: add rdx, rcx
    rdx = v8682;

    // 0x1418ae38b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5581;

    // 0x1418ae38f: imul rax, rdi
    rax = v8713;

    // 0x1418ae39d: imul rdi, rcx
    rdi = v8721;

    // 0x1418ae3b3: sub rdi, rcx
    rdi = v8723;

    // 0x1418ae3ca: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8759;

    // 0x1418ae3e3: sub rdi, rsi
    rdi = v8771;

    // 0x1418ae3e6: mov r8, rdi
    r8 = v8793;

    // 0x1418ae401: add rax, rcx
    rax = v8817;

    // 0x1418ae407: add rax, rsi
    rax = v8833;

    // 0x1418ae40a: add rax, rdi
    rax = v8841;

    // 0x1418ae424: pop rbp
    rbp = v2057;

    // 0x1418ad12e: mov rbp, rsp
    rbp = v8888;

    // 0x1418ad138: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1418ad140: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8694;

    // 0x1418ad15c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8133;

    // 0x1418ad164: mov r10, r12
    r10 = v8417;

    // 0x1418ad16e: mov rdx, rcx
    rdx = v8910;

    // 0x1418ad187: mov r14, rax
    r14 = v8960;

    // 0x1418ad191: mov rax, r8
    rax = v8969;

    // 0x1418ad197: mov r13, rcx
    r13 = v8910;

    // 0x1418ad19a: mov rcx, rax
    rcx = v8973;

    // 0x1418ad1c1: add rcx, rdi
    rcx = v9017;

    // 0x1418ad1d1: mov rdi, rax
    rdi = v8973;

    // 0x1418ad1fc: add rdi, r9
    rdi = v9072;

    // 0x1418ad22e: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x1418ad235: add r9, rsi
    r9 = t120;

    // 0x1418ad23c: mov rsi, qword ptr [r10]
    rsi = v8419;

    // 0x1418ad243: mov rsi, qword ptr [r10 + 8]
    rsi = v8432;

    // 0x1418ad24e: mov rsi, qword ptr [r10 + 0x30]
    rsi = v8445;

    // 0x1418ad256: mov rsi, qword ptr [r10 + 0x48]
    rsi = v8458;

    // 0x1418ad25e: mov rsi, qword ptr [r10 + 0x88]
    rsi = v8257;

    // 0x1418ad26c: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x1418ad27a: mov rsi, qword ptr [r10 + 0xe8]
    rsi = v8482;

    // 0x1418ad285: mov rsi, qword ptr [r10 + 0x100]
    rsi = v8229;

    // 0x1418ad293: mov rsi, qword ptr [r10 + 0x170]
    rsi = v8629;

    // 0x1418ad2a1: mov rsi, qword ptr [rcx + r12]
    rsi = v4529;

    // 0x1418ad2a9: mov rcx, qword ptr [rdi + r12]
    rcx = v4529;

    // 0x1418ad2ad: mov rdi, rcx
    rdi = v9300;

    // 0x1418ad2d3: mov r9, r8
    r9 = v8969;

    // 0x1418ad2e0: add r9, rdi
    r9 = v9362;

    // 0x1418ad2eb: mov rsi, r8
    rsi = v8969;

    // 0x1418ad2f8: add rsi, rcx
    rsi = v9407;

    // 0x1418ad308: mov rdi, rax
    rdi = v8973;

    // 0x1418ad32f: add rdx, r9
    rdx = v9466;

    // 0x1418ad345: mov rsi, qword ptr [rdx + r12]
    rsi = v9294;

    // 0x1418ad350: mov rcx, rsi
    rcx = v9507;

    // 0x1418ad37f: add r8, rsi
    r8 = v9583;

    // 0x1418ad3f3: mov rdi, rsi
    rdi = v9730;

    // 0x1418ad3fa: add r10, rcx
    r10 = v9631;

    // 0x1418ad3fd: mov rcx, qword ptr [r8 + r12]
    rcx = v9294;

    // 0x1418ad40f: mov rdx, r12
    rdx = v9777;

    // 0x1418ad44a: add rdx, rsi
    rdx = v9847;

    // 0x1418ad451: sub rdx, rcx
    rdx = v9855;

    // 0x1418ad464: add r10, rcx
    r10 = v9885;

    // 0x1418ad46b: add r10, rax
    r10 = v9893;

    // 0x1418ad473: mov r15, r11
    r15 = v8933;

    // 0x1418ad476: mov rax, r11
    rax = v8933;

    // 0x1418ad47c: mov rcx, r11
    rcx = v8933;

    // 0x1418ad4a2: mov rdi, rdx
    rdi = v9973;

    // 0x1418ad4b0: add rdi, r13
    rdi = v9986;

    // 0x1418ad4ba: mov rbx, rsi
    rbx = v9998;

    // 0x1418ad4c1: add rbx, rdi
    rbx = v9990;

    // 0x1418ad53f: mov rcx, r9
    rcx = v10028;

    // 0x1418ad602: mov rax, qword ptr [rbp - 0x88]
    rax = v9242;

    // 0x1418ad609: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9955;

    // 0x1418ad62a: mov r9, qword ptr [rbp - 0x60]
    r9 = v8912;

    // 0x1418ad639: sub rcx, rdx
    rcx = v10593;

    // 0x1418ad649: add rdx, rax
    rdx = v10556;

    // 0x1418ad659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8931;

    // 0x1418ad661: add rax, rsi
    rax = v10633;

    // 0x1418ad697: imul rcx, rax
    rcx = v10687;

    // 0x1418ad6a2: mov r13, qword ptr [rbp - 0x78]
    r13 = v8933;

    // 0x1418ad6b3: mov r8, rdi
    r8 = v10728;

    // 0x1418ad6b6: xor r8, r10
    r8 = v10730;

    // 0x1418ad6bd: mov rdx, r8
    rdx = v10741;

    // 0x1418ad6c7: mov rax, r9
    rax = v10584;

    // 0x1418ad6d2: mov r9, r8
    r9 = v10741;

    // 0x1418ad6ed: mov rbx, rdi
    rbx = v10728;

    // 0x1418ad6f0: xor rbx, r11
    rbx = v10800;

    // 0x1418ad6f7: mov rdx, rbx
    rdx = v10811;

    // 0x1418ad6fe: mov r8, rbx
    r8 = v10811;

    // 0x1418ad724: mov r11, rdi
    r11 = v10728;

    // 0x1418ad727: xor r11, r10
    r11 = v10866;

    // 0x1418ad72e: mov rdx, r11
    rdx = v10877;

    // 0x1418ad735: mov rbx, r11
    rbx = v10877;

    // 0x1418ad744: shr rbx, cl
    rbx = v10898;

    // 0x1418ad775: xor rdi, r10
    rdi = v10950;

    // 0x1418ad77c: mov rdx, rdi
    rdx = v10959;

    // 0x1418ad783: mov r11, rdi
    r11 = v10959;

    // 0x1418ad791: or r9, r14
    r9 = v10916;

    // 0x1418ad7ab: or rcx, r9
    rcx = v10992;

    // 0x1418ad7d4: mov r9, rcx
    r9 = v11041;

    // 0x1418ad7d7: mov r10, rcx
    r10 = v11041;

    // 0x1418ad7da: xor r9, rdi
    r9 = v11045;

    // 0x1418ad7e1: mov rsi, r9
    rsi = v11058;

    // 0x1418ad7f0: mov r8, r9
    r8 = v11058;

    // 0x1418ad80e: mov r9, r10
    r9 = v11049;

    // 0x1418ad811: mov r11, r10
    r11 = v11049;

    // 0x1418ad814: xor r9, rdi
    r9 = v11119;

    // 0x1418ad81b: mov rsi, r9
    rsi = v11132;

    // 0x1418ad822: mov r10, r9
    r10 = v11132;

    // 0x1418ad850: mov r10, r11
    r10 = v11123;

    // 0x1418ad853: mov rbx, r11
    rbx = v11123;

    // 0x1418ad856: xor r10, r9
    r10 = v11193;

    // 0x1418ad85d: mov rsi, r10
    rsi = v11206;

    // 0x1418ad864: mov r11, r10
    r11 = v11206;

    // 0x1418ad892: mov r11, rbx
    r11 = v11197;

    // 0x1418ad895: mov r14, rbx
    r14 = v11197;

    // 0x1418ad89f: xor r11, r10
    r11 = v11266;

    // 0x1418ad8a6: mov rsi, r11
    rsi = v11290;

    // 0x1418ad8ad: mov rbx, r11
    rbx = v11290;

    // 0x1418ad8e3: mov r10, r14
    r10 = v11270;

    // 0x1418ad8e6: xor r10, r9
    r10 = v11366;

    // 0x1418ad8ed: mov rsi, r10
    rsi = v11377;

    // 0x1418ad8f4: mov r11, r10
    r11 = v11377;

    // 0x1418ad91d: mov r14, rdx
    r14 = v11445;

    // 0x1418ad92a: mov r8, qword ptr [rbp - 0x48]
    r8 = v9216;

    // 0x1418ad92e: mov r11, r8
    r11 = v11451;

    // 0x1418ad938: mov rsi, r11
    rsi = v11462;

    // 0x1418ad941: mov rdi, rax
    rdi = v10756;

    // 0x1418ad94a: mov r9, r11
    r9 = v11462;

    // 0x1418ad95a: mov r12, r14
    r12 = v11514;

    // 0x1418ad96b: mov r14, r8
    r14 = v11451;

    // 0x1418ad96e: mov rax, r8
    rax = v11451;

    // 0x1418ad978: mov rsi, r14
    rsi = v11547;

    // 0x1418ad97f: mov r8, r14
    r8 = v11547;

    // 0x1418ad9a7: mov r14, rax
    r14 = v11538;

    // 0x1418ad9aa: mov r11, rax
    r11 = v11538;

    // 0x1418ad9b4: mov rsi, r11
    rsi = v11622;

    // 0x1418ad9bb: mov rbx, r11
    rbx = v11622;

    // 0x1418ad9f2: mov r12, qword ptr [rbp - 8]
    r12 = v9655;

    // 0x1418ada07: sub r9, r15
    r9 = v11717;

    // 0x1418ada25: mov r11, r14
    r11 = v11611;

    // 0x1418ada28: mov rax, r14
    rax = v11611;

    // 0x1418ada32: mov rsi, r11
    rsi = v11761;

    // 0x1418ada39: mov r14, r11
    r14 = v11761;

    // 0x1418ada4d: mov r10, r12
    r10 = v11697;

    // 0x1418ada72: mov r12, rsi
    r12 = v11837;

    // 0x1418ada83: mov r11, rax
    r11 = v11752;

    // 0x1418ada8d: mov rsi, r11
    rsi = v11868;

    // 0x1418ada94: mov rbx, r11
    rbx = v11868;

    // 0x1418adaab: add r9, r15
    r9 = v11691;

    // 0x1418adaae: sub rbx, r9
    rbx = v11912;

    // 0x1418adac2: add r14, r9
    r14 = v11919;

    // 0x1418adacf: mov r9, r13
    r9 = v10726;

    // 0x1418adad2: mov r8, r13
    r8 = v10726;

    // 0x1418adad5: xor r8, rdi
    r8 = v11957;

    // 0x1418adadc: mov rdx, r8
    rdx = v11970;

    // 0x1418adae3: mov rsi, r8
    rsi = v11970;

    // 0x1418adb06: mov r8, r9
    r8 = v11959;

    // 0x1418adb09: mov r10, r9
    r10 = v11959;

    // 0x1418adb0c: xor r8, rdi
    r8 = v12016;

    // 0x1418adb13: mov rdx, r8
    rdx = v12029;

    // 0x1418adb1a: mov r9, r8
    r9 = v12029;

    // 0x1418adb49: mov r9, r10
    r9 = v12020;

    // 0x1418adb4c: mov r12, r10
    r12 = v12020;

    // 0x1418adb4f: xor r9, r8
    r9 = v12089;

    // 0x1418adb56: mov rdx, r9
    rdx = v12102;

    // 0x1418adb5d: mov r10, r9
    r10 = v12102;

    // 0x1418adb82: mov r15, qword ptr [rbp - 0x60]
    r15 = v8912;

    // 0x1418adb89: mov r11, qword ptr [rbp - 0x38]
    r11 = v9730;

    // 0x1418adb9a: sub r9, r14
    r9 = v12175;

    // 0x1418adbb8: mov r8, r12
    r8 = v12093;

    // 0x1418adbbb: xor r8, rdi
    r8 = v12211;

    // 0x1418adbc2: mov rdx, r8
    rdx = v12222;

    // 0x1418adbc9: mov r10, r8
    r10 = v12222;

    // 0x1418adbf6: mov r10, rdx
    r10 = v12297;

    // 0x1418adc03: mov r8, r12
    r8 = v12093;

    // 0x1418adc06: xor r8, rdi
    r8 = v12301;

    // 0x1418adc0d: mov rdx, r8
    rdx = v12312;

    // 0x1418adc14: mov r11, r8
    r11 = v12312;

    // 0x1418adc28: mov r13, r10
    r13 = v12347;

    // 0x1418adc3c: mov rax, r11
    rax = v12367;

    // 0x1418adc3f: sub rax, r14
    rax = v12385;

    // 0x1418adc42: sub rax, r9
    rax = v12387;

    // 0x1418adc5c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9753;

    // 0x1418adc63: mov r8, r11
    r8 = v12415;

    // 0x1418adc6d: mov rdx, r8
    rdx = v12426;

    // 0x1418adc7b: mov r10, r8
    r10 = v12426;

    // 0x1418adc95: mov r15, r11
    r15 = v12415;

    // 0x1418adc9f: mov rdx, r15
    rdx = v12494;

    // 0x1418adca6: mov r8, r15
    r8 = v12494;

    // 0x1418adccb: mov r12, r11
    r12 = v12415;

    // 0x1418adcd5: mov rdx, r12
    rdx = v12560;

    // 0x1418adcdc: mov rdi, r12
    rdi = v12560;

    // 0x1418add0a: mov r15, r11
    r15 = v12415;

    // 0x1418add14: mov rdx, r15
    rdx = v12631;

    // 0x1418add1b: mov r12, r15
    r12 = v12631;

    // 0x1418add62: mov rax, qword ptr [rbp - 0x10]
    rax = v8931;

    // 0x1418add68: mov rdx, rcx
    rdx = v12735;

    // 0x1418add6b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8967;

    // 0x1418add76: add rax, rsi
    rax = v12718;

    // 0x1418add83: sub rcx, rax
    rcx = v12763;

    // 0x1418add8a: mov rbx, rdx
    rbx = v12742;

    // 0x1418add8d: add rax, rcx
    rax = v12773;

    // 0x1418add9a: sub rdx, rax
    rdx = v12787;

    // 0x1418add9d: add r14, qword ptr [rbp - 0x80]
    r14 = v9177;

    // 0x1418adda1: add r14, r9
    r14 = v12797;

    // 0x1418adda4: add r14, rsi
    r14 = v12805;

    // 0x1418adda7: add r14, rcx
    r14 = v12813;

    // 0x1418addb2: mov r15, rax
    r15 = v12829;

    // 0x1418addc2: add r14, rdx
    r14 = v12839;

    // 0x1418addd3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9190;

    // 0x1418addda: imul rax, rcx
    rax = t121;

    // 0x1418addde: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9126;

    // 0x1418adde5: add rax, rdi
    rax = t122;

    // 0x1418added: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9158;

    // 0x1418addf1: sub rsi, rax
    rsi = v12888;

    // 0x1418addf4: mov r10, qword ptr [rbp - 0x18]
    r10 = v11699;

    // 0x1418ade06: imul rdx, rcx
    rdx = t123;

    // 0x1418ade0a: mov r8, qword ptr [rbp - 0x28]
    r8 = v9105;

    // 0x1418ade0e: sub rcx, r8
    rcx = t124;

    // 0x1418ade11: sub rcx, rax
    rcx = v12912;

    // 0x1418ade14: sub rcx, rsi
    rcx = v12920;

    // 0x1418ade21: add rcx, r9
    rcx = t125;

    // 0x1418ade24: add rdx, rdi
    rdx = t126;

    // 0x1418ade2a: sub rdx, rax
    rdx = v12946;

    // 0x1418ade2d: sub rdi, rax
    rdi = v12954;

    // 0x1418ade30: add rax, r8
    rax = v12910;

    // 0x1418ade33: sub rdx, rsi
    rdx = v12962;

    // 0x1418ade36: sub rdi, rsi
    rdi = v12970;

    // 0x1418ade39: add rax, rsi
    rax = v12978;

    // 0x1418ade3c: mov rsi, rcx
    rsi = v12938;

    // 0x1418ade3f: mov r9, qword ptr [rbp - 8]
    r9 = v11837;

    // 0x1418ade47: sub rdx, rsi
    rdx = v12986;

    // 0x1418ade4a: sub rdi, rsi
    rdi = v12994;

    // 0x1418ade4d: sub rcx, rsi
    rcx = v12938;

    // 0x1418ade50: add rax, rsi
    rax = v13002;

    // 0x1418ade53: or r13, qword ptr [rbp - 0x30]
    r13 = v12185;

    // 0x1418ade5b: mov r11, r13
    r11 = v13050;

    // 0x1418ade5e: mov rsi, rdi
    rsi = v13026;

    // 0x1418ade61: sub rsi, rdx
    rsi = v13063;

    // 0x1418ade64: sub rcx, rdx
    rcx = v13034;

    // 0x1418ade67: add rax, rdx
    rax = v13042;

    // 0x1418ade6e: sub rcx, rsi
    rcx = v13073;

    // 0x1418ade71: add rax, rsi
    rax = v13081;

    // 0x1418ade85: add rdx, rcx
    rdx = v13111;

    // 0x1418ade9a: mov r8, qword ptr [rbp - 0x68]
    r8 = v9203;

    // 0x1418ade9e: imul rdi, r8
    rdi = t127;

    // 0x1418adea2: mov r13, r9
    r13 = v13012;

    // 0x1418adea5: or r13, r10
    r13 = v12898;

    // 0x1418adea8: mov rcx, r13
    rcx = v13154;

    // 0x1418adeb9: mov rax, rcx
    rax = v13163;

    // 0x1418adec0: add rax, rdi
    rax = v13148;

    // 0x1418adecb: imul rsi, r8
    rsi = t128;

    // 0x1418adecf: add rsi, qword ptr [rbp - 0xc8]
    rsi = t129;

    // 0x1418adee0: imul rdi, r8
    rdi = t130;

    // 0x1418adee4: add rdi, rcx
    rdi = v13203;

    // 0x1418adeef: add rax, rdi
    rax = v13175;

    // 0x1418adef2: sub rcx, rdi
    rcx = v13183;

    // 0x1418adef5: mov rdi, r8
    rdi = v13146;

    // 0x1418adef8: imul rdi, rdx
    rdi = t131;

    // 0x1418adefc: add rsi, rcx
    rsi = v13193;

    // 0x1418adeff: add rdi, rcx
    rdi = v13248;

    // 0x1418adf0a: add rax, rsi
    rax = v13230;

    // 0x1418adf0d: sub rdi, rsi
    rdi = v13260;

    // 0x1418adf10: mov r14, r15
    r14 = v12835;

    // 0x1418adf17: add rdi, rax
    rdi = v13283;

    // 0x1418adf2c: mov r8, qword ptr [rbp - 0x48]
    r8 = v9216;

    // 0x1418adf34: mov rsi, r13
    rsi = v13154;

    // 0x1418adf45: mov rax, rsi
    rax = v13336;

    // 0x1418adf4c: add rax, rdx
    rax = v13330;

    // 0x1418adf5d: mov rdx, r8
    rdx = v13328;

    // 0x1418adf68: add rcx, rsi
    rcx = v13364;

    // 0x1418adf6b: add rdx, rsi
    rdx = v13368;

    // 0x1418adf72: add rax, rcx
    rax = v13348;

    // 0x1418adf75: sub rdx, rcx
    rdx = v13380;

    // 0x1418adf78: mov rcx, rbx
    rcx = v12777;

    // 0x1418adf7b: or rcx, r15
    rcx = v12835;

    // 0x1418adf86: add rdx, rax
    rdx = v13392;

    // 0x1418adf8d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9229;

    // 0x1418adf94: mov eax, r15d
    rax = t132;

    // 0x1418adf97: and eax, 0x1bd717e
    rax = t133;

    // 0x1418adf9c: add eax, eax
    rax = t134;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    rdi = t135;

    // 0x1418adfac: and edi, ebx
    rdi = t136;

    // 0x1418adfae: neg eax
    rax = t137;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    r11 = t138;

    // 0x1418adfb4: add r11d, 0x3bd717e
    r11 = t139;

    // 0x1418adfbb: and r11d, ebx
    r11 = t140;

    // 0x1418adfbe: mov r8, r15
    r8 = v13451;

    // 0x1418adfc1: shr r8, 0x1a
    r8 = t141;

    // 0x1418adfc5: mov rsi, r15
    rsi = v13451;

    // 0x1418adfc8: shr rsi, 0x19
    rsi = t142;

    // 0x1418adfcc: and esi, 0x182ecd7
    rsi = t143;

    // 0x1418adfd7: setb r9b
    r9 = t144;

    // 0x1418adfe1: seta r12b
    r12 = t145;

    // 0x1418adfe5: add r8d, r9d
    r8 = t146;

    // 0x1418adfed: lea ecx, [r8 + rax]
    rcx = t147;

    // 0x1418adff1: mov edi, ecx
    rdi = t147;

    // 0x1418adff3: and edi, ebx
    rdi = t148;

    // 0x1418adff5: sub ecx, esi
    rcx = t149;

    // 0x1418adff7: sub ecx, r12d
    rcx = t150;

    // 0x1418adffa: and ebx, ecx
    rbx = t151;

    // 0x1418adffc: shl rcx, 0x1a
    rcx = t152;

    // 0x1418ae000: or r11, rcx
    r11 = t153;

    // 0x1418ae003: mov r10, r15
    r10 = v13451;

    // 0x1418ae006: shr r10, 0x34
    r10 = t154;

    // 0x1418ae00a: mov rdx, r15
    rdx = v13451;

    // 0x1418ae00d: shr rdx, 0x33
    rdx = t155;

    // 0x1418ae011: and edx, 0x79e
    rdx = t156;

    // 0x1418ae01b: setb cl
    rcx = t157;

    // 0x1418ae027: sete al
    rax = t158;

    // 0x1418ae02a: and eax, r9d
    rax = t159;

    // 0x1418ae02d: or eax, ecx
    rax = t160;

    // 0x1418ae033: seta cl
    rcx = t161;

    // 0x1418ae036: add esi, r12d
    rsi = t162;

    // 0x1418ae039: neg esi
    rsi = t163;

    // 0x1418ae043: sete dil
    rdi = t164;

    // 0x1418ae047: and edi, r12d
    rdi = t165;

    // 0x1418ae04a: or edi, ecx
    rdi = t166;

    // 0x1418ae04c: or edi, edx
    rdi = t167;

    // 0x1418ae04e: add eax, r10d
    rax = t168;

    // 0x1418ae051: sub eax, edi
    rax = t169;

    // 0x1418ae05d: and r12, r11
    r12 = t170;

    // 0x1418ae060: add eax, 0xbcf
    rax = t171;

    // 0x1418ae065: shl rax, 0x34
    rax = t172;

    // 0x1418ae069: or r12, rax
    r12 = t173;

    // 0x1418ae06c: mov rax, qword ptr [rbp - 0x30]
    rax = v12185;

    // 0x1418ae077: or rax, r14
    rax = v13299;

    // 0x1418ae07a: or rax, r13
    rax = v13154;

    // 0x1418ae07d: mov r10, qword ptr [rbp - 0x40]
    r10 = v11514;

    // 0x1418ae081: or rax, r10
    rax = v13868;

    // 0x1418ae084: or rax, qword ptr [rbp - 0x38]
    rax = v12354;

    // 0x1418ae088: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12777;

    // 0x1418ae08c: or rax, rbx
    rax = v13884;

    // 0x1418ae08f: mov rcx, r15
    rcx = v13451;

    // 0x1418ae092: sub rcx, r12
    rcx = t174;

    // 0x1418ae0a7: mov r9, qword ptr [rbp - 0x70]
    r9 = v9255;

    // 0x1418ae0ab: imul rsi, r9
    rsi = t175;

    // 0x1418ae0af: mov rdi, r13
    rdi = v13154;

    // 0x1418ae0c0: mov rax, rdi
    rax = v13919;

    // 0x1418ae0c7: add rax, rsi
    rax = v13913;

    // 0x1418ae0d8: imul rdx, r9
    rdx = t176;

    // 0x1418ae0dc: imul r9, r8
    r9 = t177;

    // 0x1418ae0e0: add rdx, rdi
    rdx = v13945;

    // 0x1418ae0e3: add r9, rdi
    r9 = v13949;

    // 0x1418ae0e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v13061;

    // 0x1418ae0ee: add rax, rdx
    rax = v13931;

    // 0x1418ae0f1: sub r9, rdx
    r9 = v13961;

    // 0x1418ae0f9: add r9, rax
    r9 = v13975;

    // 0x1418ae118: mov rsi, rax
    rsi = v14023;

    // 0x1418ae11e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11197;

    // 0x1418ae125: add r9, rsi
    r9 = v14027;

    // 0x1418ae12c: sub rsi, r9
    rsi = v14027;

    // 0x1418ae12f: add r9, rdx
    r9 = v14016;

    // 0x1418ae132: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10534;

    // 0x1418ae14b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8933;

    // 0x1418ae156: sub rdi, r8
    rdi = v14087;

    // 0x1418ae15c: add rdx, rsi
    rdx = v14049;

    // 0x1418ae166: sub rdx, r8
    rdx = v14111;

    // 0x1418ae169: sub rsi, r8
    rsi = v14119;

    // 0x1418ae16c: add r9, r8
    r9 = v14057;

    // 0x1418ae16f: mov rax, rdi
    rax = v14103;

    // 0x1418ae177: sub rdx, rax
    rdx = v14127;

    // 0x1418ae17a: sub rsi, rax
    rsi = v14135;

    // 0x1418ae17d: sub rdi, rax
    rdi = v14103;

    // 0x1418ae180: add r9, rax
    r9 = v14143;

    // 0x1418ae187: sub rsi, rdx
    rsi = v14165;

    // 0x1418ae18a: sub rdi, rdx
    rdi = v14173;

    // 0x1418ae18d: add r9, rdx
    r9 = v14181;

    // 0x1418ae194: sub rdi, rsi
    rdi = v14201;

    // 0x1418ae197: add r9, rsi
    r9 = v14209;

    // 0x1418ae1ab: add rsi, rdi
    rsi = v14239;

    // 0x1418ae1bc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9268;

    // 0x1418ae1c3: imul rdi, r14
    rdi = t178;

    // 0x1418ae1c7: mov r8, r13
    r8 = v13154;

    // 0x1418ae1d8: mov rax, r8
    rax = v14271;

    // 0x1418ae1df: add rax, rdi
    rax = v14265;

    // 0x1418ae1f0: imul rdx, r14
    rdx = t179;

    // 0x1418ae1f4: imul r14, r9
    r14 = t180;

    // 0x1418ae1f8: add rdx, r8
    rdx = v14297;

    // 0x1418ae1fb: add r14, r8
    r14 = v14301;

    // 0x1418ae202: mov rbx, r11
    rbx = v13969;

    // 0x1418ae205: add rax, rdx
    rax = v14283;

    // 0x1418ae208: sub r14, rdx
    r14 = v14313;

    // 0x1418ae210: add r14, rax
    r14 = v14327;

    // 0x1418ae21d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v9281;

    // 0x1418ae224: imul rdx, r11
    rdx = t181;

    // 0x1418ae228: sub rdx, r12
    rdx = t182;

    // 0x1418ae22f: add rcx, r12
    rcx = v13834;

    // 0x1418ae232: add rdx, r12
    rdx = v13834;

    // 0x1418ae23f: mov rdi, r15
    rdi = v13451;

    // 0x1418ae242: and rdi, r9
    rdi = t183;

    // 0x1418ae245: add rdi, rdi
    rdi = t184;

    // 0x1418ae248: lea rax, [r15 + r9]
    rax = t185;

    // 0x1418ae24c: mov r10, rax
    r10 = v14410;

    // 0x1418ae24f: sub rax, rdi
    rax = t186;

    // 0x1418ae25c: and r10, rdi
    r10 = t187;

    // 0x1418ae25f: and rax, rdi
    rax = t188;

    // 0x1418ae26c: mov rdi, r11
    rdi = v14357;

    // 0x1418ae26f: imul r8, r11
    r8 = t189;

    // 0x1418ae273: sub rdi, rdx
    rdi = t190;

    // 0x1418ae27a: sub r8, rdx
    r8 = t191;

    // 0x1418ae27d: sub r8, r13
    r8 = v14458;

    // 0x1418ae284: mov r11, r15
    r11 = v13451;

    // 0x1418ae287: shr r11, 0x23
    r11 = t192;

    // 0x1418ae28b: shr r15, 0x22
    r15 = t193;

    // 0x1418ae28f: and r15d, 0xef32b0
    r15 = t194;

    // 0x1418ae29b: seta bl
    rbx = t195;

    // 0x1418ae29e: or ebx, r15d
    rbx = t196;

    // 0x1418ae2a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8935;

    // 0x1418ae2ab: mov r9, qword ptr [rbp - 0x50]
    r9 = v12847;

    // 0x1418ae2b3: mov r10, qword ptr [rbp - 0x58]
    r10 = v13123;

    // 0x1418ae2bc: mov r10, qword ptr [rbp - 0x68]
    r10 = v13305;

    // 0x1418ae2c5: mov r10, qword ptr [rbp - 0x48]
    r10 = v13432;

    // 0x1418ae2d6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13995;

    // 0x1418ae2f2: adc r11d, 0
    r11 = t197;

    // 0x1418ae2f6: sub r11d, ebx
    r11 = t198;

    // 0x1418ae2f9: add r11d, 0x10779958
    r11 = t199;

    // 0x1418ae300: shl r11, 0x23
    r11 = t200;

    // 0x1418ae304: sub rax, rdx
    rax = t201;

    // 0x1418ae307: add rax, r11
    rax = t202;

    // 0x1418ae30a: sub rax, r13
    rax = v14677;

    // 0x1418ae311: sub rax, r8
    rax = v14685;

    // 0x1418ae314: add rdx, rcx
    rdx = v14383;

    // 0x1418ae317: sub rdi, rcx
    rdi = v14446;

    // 0x1418ae31a: mov r8, qword ptr [rbp - 0x20]
    r8 = v12777;

    // 0x1418ae322: add rdx, rax
    rdx = v14703;

    // 0x1418ae325: sub rdi, rax
    rdi = v14711;

    // 0x1418ae328: mov r10, qword ptr [rbp - 0x90]
    r10 = v13299;

    // 0x1418ae333: add rdi, rdx
    rdi = v14725;

    // 0x1418ae35e: sub rcx, rax
    rcx = v14780;

    // 0x1418ae361: add rax, qword ptr [rbp - 0x80]
    rax = v9177;

    // 0x1418ae376: add rdx, rcx
    rdx = v14800;

    // 0x1418ae38b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11699;

    // 0x1418ae3ab: add rcx, rdi
    rcx = v14845;

    // 0x1418ae3b3: sub rdi, rcx
    rdi = v14841;

    // 0x1418ae3c0: add rdx, rdi
    rdx = v14867;

    // 0x1418ae3cf: sub rdi, rdx
    rdi = v14859;

    // 0x1418ae3dc: add rsi, rdi
    rsi = v14897;

    // 0x1418ae3e3: sub rdi, rsi
    rdi = v14889;

    // 0x1418ae3e6: mov r8, rdi
    r8 = v14911;

    // 0x1418ae3f3: add rdi, r8
    rdi = v14921;

    // 0x1418ae3fa: add rax, qword ptr [rbp - 0x88]
    rax = v9242;

    // 0x1418ae401: add rax, rcx
    rax = v14935;

    // 0x1418ae404: add rax, rdx
    rax = v14943;

    // 0x1418ae407: add rax, rsi
    rax = v14951;

    // 0x1418ae40a: add rax, rdi
    rax = v14959;

    // 0x1418ae424: pop rbp
    rbp = v8883;

    // 0x1403d1987: mov rsp, r12
    rsp = v14535;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14550;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14563;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14576;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14375;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14600;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14251;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14347;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14747;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140131feb: mov rsi, rdx
    rsi = v15075;

    // 0x140131fee: mov rdi, rcx
    rdi = v15019;

    // 0x140131ffb: imul rdx, rax
    rdx = t203;

    // 0x140131fff: mov r15, rdx
    r15 = v15171;

    // 0x140132002: shr r15, 0x20
    r15 = t204;

    // 0x140132006: mov rcx, rdx
    rcx = v15171;

    // 0x140132009: shr rcx, 0x3c
    rcx = t205;

    // 0x14013200d: shr r15, cl
    r15 = t206;

    // 0x140132010: xor r15, rdx
    r15 = t207;

    // 0x140132013: imul r15, rax
    r15 = t208;

    // 0x140132017: xor r15, rsi
    r15 = t209;

    // 0x14013214b: mov rbx, qword ptr [rax]
    rbx = 0x0;

    // 0x1401320fb: mov rdx, qword ptr [rax]
    rdx = 0x0;

    // 0x140132108: imul rax, r15
    rax = t210;

    // 0x140132116: xor rsi, rcx
    rsi = t211;

    // 0x140132119: xor rsi, rax
    rsi = t212;

    // 0x140132126: imul rax, r15
    rax = t213;

    // 0x140132131: sub r8, rax
    r8 = t214;

    // 0x140132134: mov rcx, rsi
    rcx = v15287;

    // 0x140132137: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404401b2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a00c8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a00ca0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418ad12d: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418ad155: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbbe8e2af9c411246;

    // 0x1418ad20f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x1418ad220: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x1418ad227: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v2817;

    // 0x1418ad238: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t299;
    *(uint8_t*)0x7fff001fedde = t300;
    *(uint8_t*)0x7fff001feddd = t301;
    *(uint8_t*)0x7fff001feddc = t302;
    *(uint8_t*)0x7fff001feddb = t303;
    *(uint8_t*)0x7fff001fedda = t304;
    *(uint8_t*)0x7fff001fedd9 = t305;
    *(uint64_t*)0x7fff001fedd8 = v3040;

    // 0x1418ad23f: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3059;

    // 0x1418ad247: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t306;
    *(uint8_t*)0x7fff001fed86 = t307;
    *(uint8_t*)0x7fff001fed85 = t308;
    *(uint8_t*)0x7fff001fed84 = t309;
    *(uint8_t*)0x7fff001fed83 = t310;
    *(uint8_t*)0x7fff001fed82 = t311;
    *(uint8_t*)0x7fff001fed81 = t312;
    *(uint64_t*)0x7fff001fed80 = v3072;

    // 0x1418ad252: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v3085;

    // 0x1418ad25a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3098;

    // 0x1418ad265: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3111;

    // 0x1418ad273: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3124;

    // 0x1418ad281: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t327;
    *(uint8_t*)0x7fff001fedc6 = t328;
    *(uint8_t*)0x7fff001fedc5 = t329;
    *(uint8_t*)0x7fff001fedc4 = t330;
    *(uint8_t*)0x7fff001fedc3 = t331;
    *(uint8_t*)0x7fff001fedc2 = t332;
    *(uint8_t*)0x7fff001fedc1 = t333;
    *(uint64_t*)0x7fff001fedc0 = v3137;

    // 0x1418ad28c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t334;
    *(uint8_t*)0x7fff001fed56 = t335;
    *(uint8_t*)0x7fff001fed55 = t336;
    *(uint8_t*)0x7fff001fed54 = t337;
    *(uint8_t*)0x7fff001fed53 = t338;
    *(uint8_t*)0x7fff001fed52 = t339;
    *(uint8_t*)0x7fff001fed51 = t340;
    *(uint64_t*)0x7fff001fed50 = v3150;

    // 0x1418ad29a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t341;
    *(uint8_t*)0x7fff001fed4e = t342;
    *(uint8_t*)0x7fff001fed4d = t343;
    *(uint8_t*)0x7fff001fed4c = t344;
    *(uint8_t*)0x7fff001fed4b = t345;
    *(uint8_t*)0x7fff001fed4a = t346;
    *(uint8_t*)0x7fff001fed49 = t347;
    *(uint64_t*)0x7fff001fed48 = v3163;

    // 0x1418ad2c5: cmp r9, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad2e7: mov qword ptr [r9 + r12], rsi
    *(uint64_t*)0x7fff001fed30 = v3176;

    // 0x1418ad33a: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3372;

    // 0x1418ad349: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3389;

    // 0x1418ad364: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3413;

    // 0x1418ad37b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2849;

    // 0x1418ad386: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x1418ad3a3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x2f955df980660d7e;

    // 0x1418ad3aa: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3537;

    // 0x1418ad3d9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xae6c5ab8d664bd;

    // 0x1418ad3ec: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xae6c5ab8d664be;

    // 0x1418ad3f6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3612;

    // 0x1418ad401: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3635;

    // 0x1418ad408: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x1418ad42f: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1418ad47f: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2815;

    // 0x1418ad497: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3837;

    // 0x1418ad507: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad511: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad548: cmp r13, rdi
    *(bytes<0>*)<sym> = v3868;

    // 0x1418ad54e: cmp r9, rdi
    *(bytes<0>*)<sym> = v3910;

    // 0x1418ad5ab: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5b3: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5c4: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5d3: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5fb: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4416;

    // 0x1418ad66e: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001fed30 = v4529;

    // 0x1418ad7b8: sete byte ptr [rcx + rsi]
    *(uint8_t*)0x7fff001ff05f = 0x1;

    // 0x1418ad898: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5079;

    // 0x1418ad917: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb8f8a789a9a8025;

    // 0x1418ad95d: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v5396;

    // 0x1418ad9f9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5581;

    // 0x1418ada60: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb4ac2cd410f047c0;

    // 0x1418ada75: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5719;

    // 0x1418adba0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6067;

    // 0x1418adbf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6f52a61b3bafd32;

    // 0x1418adc35: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6249;

    // 0x1418add4f: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6236;

    // 0x1418addc5: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6729;

    // 0x1418ade88: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t348;
    *(uint8_t*)0x7fff001fedde = t349;
    *(uint8_t*)0x7fff001feddd = t350;
    *(uint8_t*)0x7fff001feddc = t351;
    *(uint8_t*)0x7fff001feddb = t352;
    *(uint8_t*)0x7fff001fedda = t353;
    *(uint8_t*)0x7fff001fedd9 = t354;
    *(uint64_t*)0x7fff001fedd8 = v7005;

    // 0x1418adee7: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6943;

    // 0x1418adf02: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6659;

    // 0x1418adf1a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t355;
    *(uint8_t*)0x7fff001fedce = t356;
    *(uint8_t*)0x7fff001fedcd = t357;
    *(uint8_t*)0x7fff001fedcc = t358;
    *(uint8_t*)0x7fff001fedcb = t359;
    *(uint8_t*)0x7fff001fedca = t360;
    *(uint8_t*)0x7fff001fedc9 = t361;
    *(uint64_t*)0x7fff001fedc8 = v7187;

    // 0x1418adf7e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7292;

    // 0x1418adf89: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7314;

    // 0x1418adf94: mov eax, r15d
    *(bytes<0>*)<sym> = t362;

    // 0x1418adf97: and eax, 0x1bd717e
    *(bytes<0>*)<sym> = t363;

    // 0x1418adf9c: add eax, eax
    *(bytes<0>*)<sym> = t364;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    *(bytes<0>*)<sym> = t365;

    // 0x1418adfac: and edi, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x1418adfae: neg eax
    *(bytes<0>*)<sym> = t367;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t368;

    // 0x1418adfb4: add r11d, 0x3bd717e
    *(bytes<0>*)<sym> = t369;

    // 0x1418adfbb: and r11d, ebx
    *(bytes<0>*)<sym> = t370;

    // 0x1418adfcc: and esi, 0x182ecd7
    *(bytes<0>*)<sym> = t371;

    // 0x1418adfd5: cmp edi, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1418adfde: cmp r11d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x1418adfe5: add r8d, r9d
    *(bytes<0>*)<sym> = t374;

    // 0x1418adfed: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t375;

    // 0x1418adff3: and edi, ebx
    *(bytes<0>*)<sym> = t376;

    // 0x1418adff5: sub ecx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x1418adff7: sub ecx, r12d
    *(bytes<0>*)<sym> = t378;

    // 0x1418adffa: and ebx, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1418ae011: and edx, 0x79e
    *(bytes<0>*)<sym> = t380;

    // 0x1418ae019: cmp edi, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1418ae020: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t382;

    // 0x1418ae02a: and eax, r9d
    *(bytes<0>*)<sym> = t383;

    // 0x1418ae02d: or eax, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1418ae031: cmp ebx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x1418ae036: add esi, r12d
    *(bytes<0>*)<sym> = t386;

    // 0x1418ae039: neg esi
    *(bytes<0>*)<sym> = t387;

    // 0x1418ae03d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t388;

    // 0x1418ae047: and edi, r12d
    *(bytes<0>*)<sym> = t389;

    // 0x1418ae04a: or edi, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x1418ae04c: or edi, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1418ae04e: add eax, r10d
    *(bytes<0>*)<sym> = t392;

    // 0x1418ae051: sub eax, edi
    *(bytes<0>*)<sym> = t393;

    // 0x1418ae060: add eax, 0xbcf
    *(bytes<0>*)<sym> = t394;

    // 0x1418ae070: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v7181;

    // 0x1418ae0fc: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v7877;

    // 0x1418ae28f: and r15d, 0xef32b0
    *(bytes<0>*)<sym> = t402;

    // 0x1418ae298: cmp rax, r10
    *(bytes<0>*)<sym> = t403;

    // 0x1418ae29e: or ebx, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x1418ae2a1: cmp r10, r9
    *(bytes<0>*)<sym> = t405;

    // 0x1418ae2af: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v8419;

    // 0x1418ae2b7: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v8432;

    // 0x1418ae2c0: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v8445;

    // 0x1418ae2c9: mov qword ptr [r12 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v8458;

    // 0x1418ae2ce: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v8257;

    // 0x1418ae2da: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v8482;

    // 0x1418ae2e2: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8133;

    // 0x1418ae2ea: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t434;
    *(uint8_t*)0x7fff001fef46 = t435;
    *(uint8_t*)0x7fff001fef45 = t436;
    *(uint8_t*)0x7fff001fef44 = t437;
    *(uint8_t*)0x7fff001fef43 = t438;
    *(uint8_t*)0x7fff001fef42 = t439;
    *(uint8_t*)0x7fff001fef41 = t440;
    *(uint64_t*)0x7fff001fef40 = v8229;

    // 0x1418ae2f2: adc r11d, 0
    *(bytes<0>*)<sym> = t441;

    // 0x1418ae2f6: sub r11d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1418ae2f9: add r11d, 0x10779958
    *(bytes<0>*)<sym> = t443;

    // 0x1418ae336: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v8629;

    // 0x1418ae379: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8694;

    // 0x1418ad12d: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v8883;

    // 0x1418ad155: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7ac1e51382567346;

    // 0x1418ad20f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9105;

    // 0x1418ad220: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xe0;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v9126;

    // 0x1418ad227: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8935;

    // 0x1418ad238: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t458;
    *(uint8_t*)0x7fff001fedde = t459;
    *(uint8_t*)0x7fff001feddd = t460;
    *(uint8_t*)0x7fff001feddc = t461;
    *(uint8_t*)0x7fff001feddb = t462;
    *(uint8_t*)0x7fff001fedda = t463;
    *(uint8_t*)0x7fff001fedd9 = t464;
    *(uint64_t*)0x7fff001fedd8 = v9158;

    // 0x1418ad23f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x55;
    *(uint8_t*)0x7fff001fedb6 = 0xb1;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0xca;
    *(uint8_t*)0x7fff001fedb3 = 0xce;
    *(uint8_t*)0x7fff001fedb2 = 0x1b;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v9177;

    // 0x1418ad247: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t465;
    *(uint8_t*)0x7fff001fed86 = t466;
    *(uint8_t*)0x7fff001fed85 = t467;
    *(uint8_t*)0x7fff001fed84 = t468;
    *(uint8_t*)0x7fff001fed83 = t469;
    *(uint8_t*)0x7fff001fed82 = t470;
    *(uint8_t*)0x7fff001fed81 = t471;
    *(uint64_t*)0x7fff001fed80 = v9190;

    // 0x1418ad252: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t472;
    *(uint8_t*)0x7fff001fedce = t473;
    *(uint8_t*)0x7fff001fedcd = t474;
    *(uint8_t*)0x7fff001fedcc = t475;
    *(uint8_t*)0x7fff001fedcb = t476;
    *(uint8_t*)0x7fff001fedca = t477;
    *(uint8_t*)0x7fff001fedc9 = t478;
    *(uint64_t*)0x7fff001fedc8 = v9203;

    // 0x1418ad25a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9216;

    // 0x1418ad265: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t479;
    *(uint8_t*)0x7fff001fed66 = t480;
    *(uint8_t*)0x7fff001fed65 = t481;
    *(uint8_t*)0x7fff001fed64 = t482;
    *(uint8_t*)0x7fff001fed63 = t483;
    *(uint8_t*)0x7fff001fed62 = t484;
    *(uint8_t*)0x7fff001fed61 = t485;
    *(uint64_t*)0x7fff001fed60 = v9229;

    // 0x1418ad273: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9242;

    // 0x1418ad281: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t486;
    *(uint8_t*)0x7fff001fedc6 = t487;
    *(uint8_t*)0x7fff001fedc5 = t488;
    *(uint8_t*)0x7fff001fedc4 = t489;
    *(uint8_t*)0x7fff001fedc3 = t490;
    *(uint8_t*)0x7fff001fedc2 = t491;
    *(uint8_t*)0x7fff001fedc1 = t492;
    *(uint64_t*)0x7fff001fedc0 = v9255;

    // 0x1418ad28c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t493;
    *(uint8_t*)0x7fff001fed56 = t494;
    *(uint8_t*)0x7fff001fed55 = t495;
    *(uint8_t*)0x7fff001fed54 = t496;
    *(uint8_t*)0x7fff001fed53 = t497;
    *(uint8_t*)0x7fff001fed52 = t498;
    *(uint8_t*)0x7fff001fed51 = t499;
    *(uint64_t*)0x7fff001fed50 = v9268;

    // 0x1418ad29a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t500;
    *(uint8_t*)0x7fff001fed4e = t501;
    *(uint8_t*)0x7fff001fed4d = t502;
    *(uint8_t*)0x7fff001fed4c = t503;
    *(uint8_t*)0x7fff001fed4b = t504;
    *(uint8_t*)0x7fff001fed4a = t505;
    *(uint8_t*)0x7fff001fed49 = t506;
    *(uint64_t*)0x7fff001fed48 = v9281;

    // 0x1418ad2c5: cmp r9, 0x28
    *(bytes<0>*)<sym> = 0x7d80118b;

    // 0x1418ad2e7: mov qword ptr [r9 + r12], rsi
    *(uint8_t*)0x7fff001fed37 = 0xdd;
    *(uint8_t*)0x7fff001fed36 = 0xeb;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x48;
    *(uint8_t*)0x7fff001fed33 = 0x7d;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v9294;

    // 0x1418ad33a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x7d;
    *(uint8_t*)0x7fff001fed6a = 0x80;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v9490;

    // 0x1418ad349: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xdd;
    *(uint8_t*)0x7fff001fed5e = 0xeb;
    *(uint8_t*)0x7fff001fed5d = 0xbf;
    *(uint8_t*)0x7fff001fed5c = 0x48;
    *(uint8_t*)0x7fff001fed5b = 0x7d;
    *(uint8_t*)0x7fff001fed5a = 0x80;
    *(uint8_t*)0x7fff001fed59 = 0x11;
    *(uint64_t*)0x7fff001fed58 = v9507;

    // 0x1418ad364: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x418;

    // 0x1418ad37b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v8967;

    // 0x1418ad386: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8931;

    // 0x1418ad3a3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xee6e605d667b6e7e;

    // 0x1418ad3aa: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9655;

    // 0x1418ad3d9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xbf876ebe9eebc5bd;

    // 0x1418ad3ec: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xbf876ebe9eebc5be;

    // 0x1418ad3f6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9730;

    // 0x1418ad401: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xdd;
    *(uint8_t*)0x7fff001fed96 = 0xeb;
    *(uint8_t*)0x7fff001fed95 = 0xbf;
    *(uint8_t*)0x7fff001fed94 = 0x48;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0x80;
    *(uint8_t*)0x7fff001fed91 = 0x11;
    *(uint64_t*)0x7fff001fed90 = v9753;

    // 0x1418ad408: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v8981;

    // 0x1418ad42f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x23;
    *(uint8_t*)0x7fff001fedd6 = 0xc9;
    *(uint8_t*)0x7fff001fedd5 = 0x2b;
    *(uint8_t*)0x7fff001fedd4 = 0xfd;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0xe6;
    *(uint8_t*)0x7fff001fedd1 = 0x6;
    *(uint64_t*)0x7fff001fedd0 = v8912;

    // 0x1418ad47f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8933;

    // 0x1418ad497: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9955;

    // 0x1418ad507: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad511: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad548: cmp r13, rdi
    *(bytes<0>*)<sym> = v9986;

    // 0x1418ad54e: cmp r9, rdi
    *(bytes<0>*)<sym> = v10028;

    // 0x1418ad5ab: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5b3: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5c4: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5d3: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5fb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x48;
    *(uint8_t*)0x7fff001fed73 = 0x7d;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v10534;

    // 0x1418ad66e: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x13;
    *(uint8_t*)0x7fff001ff009 = 0x1f;
    *(uint64_t*)0x7fff001ff008 = v10647;

    // 0x1418ad898: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11197;

    // 0x1418ad917: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb8f8a789a9a8025;

    // 0x1418ad95d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11514;

    // 0x1418ad9f9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11699;

    // 0x1418ada60: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb7fcbf4f1031f3c6;

    // 0x1418ada75: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11837;

    // 0x1418adba0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12185;

    // 0x1418adbf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6f52a61b3bafd32;

    // 0x1418adc35: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x30;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0xd6;
    *(uint8_t*)0x7fff001fed9c = 0x75;
    *(uint8_t*)0x7fff001fed9b = 0x79;
    *(uint8_t*)0x7fff001fed9a = 0xc5;
    *(uint8_t*)0x7fff001fed99 = 0x12;
    *(uint64_t*)0x7fff001fed98 = v12367;

    // 0x1418add4f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12354;

    // 0x1418addc5: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xde;
    *(uint8_t*)0x7fff001fede6 = 0xcc;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0x82;
    *(uint8_t*)0x7fff001fede3 = 0xb1;
    *(uint8_t*)0x7fff001fede2 = 0x35;
    *(uint8_t*)0x7fff001fede1 = 0xeb;
    *(uint64_t*)0x7fff001fede0 = v12847;

    // 0x1418ade88: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v13123;

    // 0x1418adee7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13061;

    // 0x1418adf02: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12777;

    // 0x1418adf1a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v13305;

    // 0x1418adf7e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13410;

    // 0x1418adf89: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v13432;

    // 0x1418adf94: mov eax, r15d
    *(bytes<0>*)<sym> = t514;

    // 0x1418adf97: and eax, 0x1bd717e
    *(bytes<0>*)<sym> = t515;

    // 0x1418adf9c: add eax, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x1418adfac: and edi, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x1418adfae: neg eax
    *(bytes<0>*)<sym> = t519;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t520;

    // 0x1418adfb4: add r11d, 0x3bd717e
    *(bytes<0>*)<sym> = t521;

    // 0x1418adfbb: and r11d, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1418adfcc: and esi, 0x182ecd7
    *(bytes<0>*)<sym> = t523;

    // 0x1418adfd5: cmp edi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1418adfde: cmp r11d, edi
    *(bytes<0>*)<sym> = t525;

    // 0x1418adfe5: add r8d, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x1418adfed: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x1418adff3: and edi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1418adff5: sub ecx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1418adff7: sub ecx, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x1418adffa: and ebx, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1418ae011: and edx, 0x79e
    *(bytes<0>*)<sym> = t532;

    // 0x1418ae019: cmp edi, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1418ae020: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t534;

    // 0x1418ae02a: and eax, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x1418ae02d: or eax, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x1418ae031: cmp ebx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x1418ae036: add esi, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x1418ae039: neg esi
    *(bytes<0>*)<sym> = t539;

    // 0x1418ae03d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x1418ae047: and edi, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x1418ae04a: or edi, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1418ae04c: or edi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1418ae04e: add eax, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x1418ae051: sub eax, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1418ae060: add eax, 0xbcf
    *(bytes<0>*)<sym> = t546;

    // 0x1418ae070: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13299;

    // 0x1418ae0fc: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t547;
    *(uint8_t*)0x7fff001fedc6 = t548;
    *(uint8_t*)0x7fff001fedc5 = t549;
    *(uint8_t*)0x7fff001fedc4 = t550;
    *(uint8_t*)0x7fff001fedc3 = t551;
    *(uint8_t*)0x7fff001fedc2 = t552;
    *(uint8_t*)0x7fff001fedc1 = t553;
    *(uint64_t*)0x7fff001fedc0 = v13995;

    // 0x1418ae28f: and r15d, 0xef32b0
    *(bytes<0>*)<sym> = t554;

    // 0x1418ae298: cmp rax, r10
    *(bytes<0>*)<sym> = t555;

    // 0x1418ae29e: or ebx, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x1418ae2a1: cmp r10, r9
    *(bytes<0>*)<sym> = t557;

    // 0x1418ae2af: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xde;
    *(uint8_t*)0x7fff001fee46 = 0xcc;
    *(uint8_t*)0x7fff001fee45 = 0x2c;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0xb1;
    *(uint8_t*)0x7fff001fee42 = 0x35;
    *(uint8_t*)0x7fff001fee41 = 0xeb;
    *(uint64_t*)0x7fff001fee40 = v14537;

    // 0x1418ae2b7: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v14550;

    // 0x1418ae2c0: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t558;
    *(uint8_t*)0x7fff001fee76 = t559;
    *(uint8_t*)0x7fff001fee75 = t560;
    *(uint8_t*)0x7fff001fee74 = t561;
    *(uint8_t*)0x7fff001fee73 = t562;
    *(uint8_t*)0x7fff001fee72 = t563;
    *(uint8_t*)0x7fff001fee71 = t564;
    *(uint64_t*)0x7fff001fee70 = v14563;

    // 0x1418ae2c9: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14576;

    // 0x1418ae2ce: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t565;
    *(uint8_t*)0x7fff001feece = t566;
    *(uint8_t*)0x7fff001feecd = t567;
    *(uint8_t*)0x7fff001feecc = t568;
    *(uint8_t*)0x7fff001feecb = t569;
    *(uint8_t*)0x7fff001feeca = t570;
    *(uint8_t*)0x7fff001feec9 = t571;
    *(uint64_t*)0x7fff001feec8 = v14375;

    // 0x1418ae2da: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v14600;

    // 0x1418ae2e2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xbc;
    *(uint8_t*)0x7fff001fef36 = 0xf3;
    *(uint8_t*)0x7fff001fef35 = 0x5;
    *(uint8_t*)0x7fff001fef34 = 0xd9;
    *(uint8_t*)0x7fff001fef33 = 0xaf;
    *(uint8_t*)0x7fff001fef32 = 0xbd;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v14251;

    // 0x1418ae2ea: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t579;
    *(uint8_t*)0x7fff001fef46 = t580;
    *(uint8_t*)0x7fff001fef45 = t581;
    *(uint8_t*)0x7fff001fef44 = t582;
    *(uint8_t*)0x7fff001fef43 = t583;
    *(uint8_t*)0x7fff001fef42 = t584;
    *(uint8_t*)0x7fff001fef41 = t585;
    *(uint64_t*)0x7fff001fef40 = v14347;

    // 0x1418ae2f2: adc r11d, 0
    *(bytes<0>*)<sym> = t586;

    // 0x1418ae2f6: sub r11d, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x1418ae2f9: add r11d, 0x10779958
    *(bytes<0>*)<sym> = t588;

    // 0x1418ae336: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v14747;

    // 0x1418ae379: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14812;

    // 0x1403d198a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403d198f;

    // 0x1403d1997: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403d199b;

    // 0x140131fe0: push r15
    *(uint8_t*)0x7fff001feff7 = t596;
    *(uint8_t*)0x7fff001feff6 = t597;
    *(uint8_t*)0x7fff001feff5 = t598;
    *(uint8_t*)0x7fff001feff4 = t599;
    *(uint8_t*)0x7fff001feff3 = t600;
    *(uint8_t*)0x7fff001feff2 = t601;
    *(uint8_t*)0x7fff001feff1 = t602;
    *(uint64_t*)0x7fff001feff0 = v15055;

    // 0x140131fe2: push r14
    *(uint8_t*)0x7fff001fefef = t603;
    *(uint8_t*)0x7fff001fefee = t604;
    *(uint8_t*)0x7fff001fefed = t605;
    *(uint8_t*)0x7fff001fefec = t606;
    *(uint8_t*)0x7fff001fefeb = t607;
    *(uint8_t*)0x7fff001fefea = t608;
    *(uint8_t*)0x7fff001fefe9 = t609;
    *(uint64_t*)0x7fff001fefe8 = v15031;

    // 0x140131fe4: push rsi
    *(uint8_t*)0x7fff001fefe7 = t610;
    *(uint8_t*)0x7fff001fefe6 = t611;
    *(uint8_t*)0x7fff001fefe5 = t612;
    *(uint8_t*)0x7fff001fefe4 = t613;
    *(uint8_t*)0x7fff001fefe3 = t614;
    *(uint8_t*)0x7fff001fefe2 = t615;
    *(uint8_t*)0x7fff001fefe1 = t616;
    *(uint64_t*)0x7fff001fefe0 = v15039;

    // 0x140131fe5: push rdi
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v15071;

    // 0x140131fe6: push rbx
    *(uint8_t*)0x7fff001fefd7 = t624;
    *(uint8_t*)0x7fff001fefd6 = t625;
    *(uint8_t*)0x7fff001fefd5 = t626;
    *(uint8_t*)0x7fff001fefd4 = t627;
    *(uint8_t*)0x7fff001fefd3 = t628;
    *(uint8_t*)0x7fff001fefd2 = t629;
    *(uint8_t*)0x7fff001fefd1 = t630;
    *(uint64_t*)0x7fff001fefd0 = v15069;

    // 0x140132020: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401320f2: cmp byte ptr [rax], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140132152: cmp rax, 3
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1401322a5: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140132137: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x13;
    *(uint8_t*)0x7fff001fef89 = 0x21;
    *(uint64_t*)0x7fff001fef88 = 0x14013213a;

    // 0x41cfb7e41a45a64b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t631;
    *(uint8_t*)0x1e5310311f082be0 = t631;

    // 0x41cfb7e41a45a64d: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t632;
    *(uint8_t*)0x1e5310311f082be0 = t632;

    // 0x41cfb7e41a45a64f: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t633;
    *(uint8_t*)0x1e5310311f082be0 = t633;

    // 0x41cfb7e41a45a651: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t634;
    *(uint8_t*)0x1e5310311f082be0 = t634;

    // 0x41cfb7e41a45a653: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t635;
    *(uint8_t*)0x1e5310311f082be0 = t635;

    // 0x41cfb7e41a45a655: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t636;
    *(uint8_t*)0x1e5310311f082be0 = t636;

    // 0x41cfb7e41a45a657: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t637;
    *(uint8_t*)0x1e5310311f082be0 = t637;

    // 0x41cfb7e41a45a659: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t638;
    *(uint8_t*)0x1e5310311f082be0 = t638;

    // 0x41cfb7e41a45a65b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t639;
    *(uint8_t*)0x1e5310311f082be0 = t639;

    // 0x41cfb7e41a45a65d: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t640;
    *(uint8_t*)0x1e5310311f082be0 = t640;

    // 0x41cfb7e41a45a65f: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t641;
    *(uint8_t*)0x1e5310311f082be0 = t641;

    // 0x41cfb7e41a45a661: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t642;
    *(uint8_t*)0x1e5310311f082be0 = t642;

    // 0x41cfb7e41a45a663: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t643;
    *(uint8_t*)0x1e5310311f082be0 = t643;

    // 0x41cfb7e41a45a665: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t644;
    *(uint8_t*)0x1e5310311f082be0 = t644;

    // 0x41cfb7e41a45a667: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t645;
    *(uint8_t*)0x1e5310311f082be0 = t645;

    // 0x41cfb7e41a45a669: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t646;
    *(uint8_t*)0x1e5310311f082be0 = t646;

    // 0x41cfb7e41a45a66b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t647;
    *(uint8_t*)0x1e5310311f082be0 = t647;

    // 0x41cfb7e41a45a66d: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t648;
    *(uint8_t*)0x1e5310311f082be0 = t648;

    // 0x41cfb7e41a45a66f: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t649;
    *(uint8_t*)0x1e5310311f082be0 = t649;

    // 0x41cfb7e41a45a671: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t650;
    *(uint8_t*)0x1e5310311f082be0 = t650;

    // 0x41cfb7e41a45a673: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t651;
    *(uint8_t*)0x1e5310311f082be0 = t651;

    // 0x41cfb7e41a45a675: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t652;
    *(uint8_t*)0x1e5310311f082be0 = t652;

    // 0x41cfb7e41a45a677: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t653;
    *(uint8_t*)0x1e5310311f082be0 = t653;

    // 0x41cfb7e41a45a679: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t654;
    *(uint8_t*)0x1e5310311f082be0 = t654;

    // 0x41cfb7e41a45a67b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t655;
    *(uint8_t*)0x1e5310311f082be0 = t655;

    // 0x41cfb7e41a45a67d: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t656;
    *(uint8_t*)0x1e5310311f082be0 = t656;

    // 0x41cfb7e41a45a67f: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t657;
    *(uint8_t*)0x1e5310311f082be0 = t657;

    // 0x41cfb7e41a45a681: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t658;
    *(uint8_t*)0x1e5310311f082be0 = t658;

    // 0x41cfb7e41a45a683: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t659;
    *(uint8_t*)0x1e5310311f082be0 = t659;

    // 0x41cfb7e41a45a685: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t660;
    *(uint8_t*)0x1e5310311f082be0 = t660;

    // 0x41cfb7e41a45a687: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t661;
    *(uint8_t*)0x1e5310311f082be0 = t661;

    // 0x41cfb7e41a45a689: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t662;
    *(uint8_t*)0x1e5310311f082be0 = t662;

    // 0x41cfb7e41a45a68b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t663;
    *(uint8_t*)0x1e5310311f082be0 = t663;

    // 0x41cfb7e41a45a68d: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t664;
    *(uint8_t*)0x1e5310311f082be0 = t664;

    // 0x41cfb7e41a45a68f: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t665;
    *(uint8_t*)0x1e5310311f082be0 = t665;

    // 0x41cfb7e41a45a691: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t666;
    *(uint8_t*)0x1e5310311f082be0 = t666;

    // 0x41cfb7e41a45a693: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t667;
    *(uint8_t*)0x1e5310311f082be0 = t667;

    // 0x41cfb7e41a45a695: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t668;
    *(uint8_t*)0x1e5310311f082be0 = t668;

    // 0x41cfb7e41a45a697: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t669;
    *(uint8_t*)0x1e5310311f082be0 = t669;

    // 0x41cfb7e41a45a699: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t670;
    *(uint8_t*)0x1e5310311f082be0 = t670;

    // 0x41cfb7e41a45a69b: add byte ptr [rax], al
    *(uint8_t*)0x1e5310311f082be0 = t671;
    *(uint8_t*)0x1e5310311f082be0 = t671;
```
