# Devirtualized pseudocode — chain bdll_180400419

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400419` |
| seed | `0x3255794708d9d205` |
| insns_emulated | `4000` |
| expected_insns | `1944` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4fee53` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1875 |
| raw mem_writes | 5534 |
| stmts after lifting | 3588 |
| constant-only writes before fold | 2259 |
| constant-only writes after fold  | 2259 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1631 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4fee55
```

## CSE common sub-expressions

```
    t1 = (v7127 - v7125)
    t2 = (v7129 - v7118)
    t3 = (v7145 + v7137)
    t4 = (v7199 + v7207)
    t5 = (v7285 - v7278)
    t6 = (v7295 + v7287)
    t7 = (v7307 + v7315)
    t8 = (v7327 - v7329)
    t9 = (v7339 + v7329)
   t10 = (v8830 + v2054)
   t11 = (v9725 - v9721)
   t12 = (v9741 + v9733)
   t13 = zext<?>(v9852)
   t14 = zext<?>(v9859)
   t15 = zext<?>(v9867)
   t16 = zext<?>(v9870)
   t17 = zext<?>(v9875)
   t18 = zext<?>(v9899)
   t19 = zext<?>(v9907)
   t20 = zext<?>(v9915)
   t21 = zext<?>(v9936)
   t22 = zext<?>(v9944)
   t23 = concat(extract<63:16>(v9945), (extract<15:0>(v9944) + zext<?>(v9954)))
   t24 = concat(extract<63:16>(v9937), ((extract<15:0>(v9936) + 0x1133) + zext<?>(v9970)))
   t25 = zext<?>(v9984)
   t26 = zext<?>(v9993)
   t27 = zext<?>(v10001)
   t28 = zext<?>(v10018)
   t29 = zext<?>(v10027)
   t30 = (v10736 ^ v10732)
   t31 = (v10738 * v10732)
   t32 = (v10749 >> 0x3c)
   t33 = (v10758 >> 0x20)
   t34 = (v10760 >> (zext<64>(extract<7:0>(v10751)) & 0x3f))
   t35 = (v10776 ^ v10774)
   t36 = (v10778 * v10774)
   t37 = (v10789 >> 0x3c)
   t38 = (v10798 >> 0x20)
   t39 = (v10800 >> (zext<64>(extract<7:0>(v10791)) & 0x3f))
   t40 = (v10767 ^ v10745)
   t41 = (v10814 * v10732)
   t42 = (v10807 ^ v10785)
   t43 = (v10825 * v10774)
   t44 = (v10832 ^ v10821)
   t45 = (v10843 ^ v10836)
   t46 = (v10854 ^ v10852)
   t47 = (v10856 * v10852)
   t48 = (v10867 >> 0x3c)
   t49 = (v10876 >> 0x20)
   t50 = (v10878 >> (zext<64>(extract<7:0>(v10869)) & 0x3f))
   t51 = (v10885 ^ v10863)
   t52 = (v10892 * v10852)
   t53 = (v10899 ^ v10821)
   t54 = (v10910 ^ v10903)
   t55 = (v10912 | v10845)
   t56 = concat(0xd6686f, ((v10962 == 1) ? 0x1 : 0x0))
   t57 = (v10968 ^ v10966)
   t58 = (v10970 * v10966)
   t59 = (v10981 >> 0x3c)
   t60 = (v10990 >> 0x20)
   t61 = (v10992 >> (zext<64>(extract<7:0>(v10983)) & 0x3f))
   t62 = (v10999 ^ v10977)
   t63 = (v11024 * v10966)
   t64 = (v11031 ^ v10821)
   t65 = concat(0x0, ((v11057 == 1) ? 0x1 : 0x0))
   t66 = (v11065 ^ v11063)
   t67 = (v11067 * v11063)
   t68 = (v11078 >> 0x3c)
   t69 = (v11087 >> 0x20)
   t70 = (v11089 >> (zext<64>(extract<7:0>(v11080)) & 0x3f))
   t71 = (v11096 ^ v11074)
   t72 = (v11125 * v11063)
   t73 = (v11132 ^ v10821)
   t74 = (v11136 - v10724)
   t75 = (v11201 + v11151)
   t76 = (v11655 - v11648)
   t77 = (v11665 + v11657)
   t78 = zext<?>(v11754)
   t79 = (v11700 + v11762)
   t80 = zext<?>(v11774)
   t81 = zext<?>(v11803)
   t82 = zext<?>(v11811)
   t83 = zext<?>(v11867)
   t84 = zext<?>(v11875)
   t85 = zext<?>(v11896)
   t86 = (v11912 * v11897)
   t87 = (v11918 * v11897)
   t88 = (v11926 + v11920)
   t89 = (v11974 + v11956)
   t90 = (v11956 + v9016)
   t91 = (v11948 + v11994)
   t92 = (v11976 - v11994)
   t93 = (v11984 - v11994)
   t94 = (v12145 - v12147)
   t95 = (v12269 - v12147)
   t96 = (v12299 - v12147)
   t97 = (v12319 + v12317)
   t98 = (v12905 * v12903)
   t99 = (v12911 >> 0x20)
  t100 = (v12920 >> 0x3c)
  t101 = (v12913 >> (zext<64>(extract<7:0>(v12922)) & 0x3f))
  t102 = (v12929 ^ v12907)
  t103 = (v12938 * v12903)
  t104 = (v12945 ^ v12901)
  t105 = (v12956 * v12949)
  t106 = -(v12958)
  t107 = (v12974 * v12949)
  t108 = -(v12976)
  t109 = (v12992 * v12949)
  t110 = -(v12994)
  t111 = (v13010 * v12949)
  t112 = (v13016 ^ v12901)
  t113 = (v13018 ^ v13012)
  t114 = (v13032 * v12949)
  t115 = (v13038 - v13034)
  t116 = extract<63:56>(v2059)
  t117 = extract<55:48>(v2059)
  t118 = extract<47:40>(v2059)
  t119 = extract<39:32>(v2059)
  t120 = extract<31:24>(v2059)
  t121 = extract<23:16>(v2059)
  t122 = extract<15:8>(v2059)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2056)
  t131 = extract<55:48>(v2056)
  t132 = extract<47:40>(v2056)
  t133 = extract<39:32>(v2056)
  t134 = extract<31:24>(v2056)
  t135 = extract<23:16>(v2056)
  t136 = extract<15:8>(v2056)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v2055)
  t152 = extract<55:48>(v2055)
  t153 = extract<47:40>(v2055)
  t154 = extract<39:32>(v2055)
  t155 = extract<31:24>(v2055)
  t156 = extract<23:16>(v2055)
  t157 = extract<15:8>(v2055)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2247)
  t173 = extract<55:48>(v2247)
  t174 = extract<47:40>(v2247)
  t175 = extract<39:32>(v2247)
  t176 = extract<31:24>(v2247)
  t177 = extract<23:16>(v2247)
  t178 = extract<15:8>(v2247)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v3295)
  t201 = extract<55:48>(v3295)
  t202 = extract<47:40>(v3295)
  t203 = extract<39:32>(v3295)
  t204 = extract<31:24>(v3295)
  t205 = extract<23:16>(v3295)
  t206 = extract<15:8>(v3295)
  t207 = extract<63:56>(v3308)
  t208 = extract<55:48>(v3308)
  t209 = extract<47:40>(v3308)
  t210 = extract<39:32>(v3308)
  t211 = extract<31:24>(v3308)
  t212 = extract<23:16>(v3308)
  t213 = extract<15:8>(v3308)
  t214 = extract<63:56>(v3334)
  t215 = extract<55:48>(v3334)
  t216 = extract<47:40>(v3334)
  t217 = extract<39:32>(v3334)
  t218 = extract<31:24>(v3334)
  t219 = extract<23:16>(v3334)
  t220 = extract<15:8>(v3334)
  t221 = extract<63:56>(v3347)
  t222 = extract<55:48>(v3347)
  t223 = extract<47:40>(v3347)
  t224 = extract<39:32>(v3347)
  t225 = extract<31:24>(v3347)
  t226 = extract<23:16>(v3347)
  t227 = extract<15:8>(v3347)
  t228 = extract<63:56>(v3360)
  t229 = extract<55:48>(v3360)
  t230 = extract<47:40>(v3360)
  t231 = extract<39:32>(v3360)
  t232 = extract<31:24>(v3360)
  t233 = extract<23:16>(v3360)
  t234 = extract<15:8>(v3360)
  t235 = extract<63:56>(v7211)
  t236 = extract<55:48>(v7211)
  t237 = extract<47:40>(v7211)
  t238 = extract<39:32>(v7211)
  t239 = extract<31:24>(v7211)
  t240 = extract<23:16>(v7211)
  t241 = extract<15:8>(v7211)
  t242 = extract<63:56>(v7257)
  t243 = extract<55:48>(v7257)
  t244 = extract<47:40>(v7257)
  t245 = extract<39:32>(v7257)
  t246 = extract<31:24>(v7257)
  t247 = extract<23:16>(v7257)
  t248 = extract<15:8>(v7257)
  t249 = extract<63:56>(v7343)
  t250 = extract<55:48>(v7343)
  t251 = extract<47:40>(v7343)
  t252 = extract<39:32>(v7343)
  t253 = extract<31:24>(v7343)
  t254 = extract<23:16>(v7343)
  t255 = extract<15:8>(v7343)
  t256 = extract<63:56>(v7319)
  t257 = extract<55:48>(v7319)
  t258 = extract<47:40>(v7319)
  t259 = extract<39:32>(v7319)
  t260 = extract<31:24>(v7319)
  t261 = extract<23:16>(v7319)
  t262 = extract<15:8>(v7319)
  t263 = extract<63:56>(v7714)
  t264 = extract<55:48>(v7714)
  t265 = extract<47:40>(v7714)
  t266 = extract<39:32>(v7714)
  t267 = extract<31:24>(v7714)
  t268 = extract<23:16>(v7714)
  t269 = extract<15:8>(v7714)
  t270 = extract<63:56>(v8465)
  t271 = extract<55:48>(v8465)
  t272 = extract<47:40>(v8465)
  t273 = extract<39:32>(v8465)
  t274 = extract<31:24>(v8465)
  t275 = extract<23:16>(v8465)
  t276 = extract<15:8>(v8465)
  t277 = extract<63:56>(v9016)
  t278 = extract<55:48>(v9016)
  t279 = extract<47:40>(v9016)
  t280 = extract<39:32>(v9016)
  t281 = extract<31:24>(v9016)
  t282 = extract<23:16>(v9016)
  t283 = extract<15:8>(v9016)
  t284 = extract<63:56>(v9029)
  t285 = extract<55:48>(v9029)
  t286 = extract<47:40>(v9029)
  t287 = extract<39:32>(v9029)
  t288 = extract<31:24>(v9029)
  t289 = extract<23:16>(v9029)
  t290 = extract<15:8>(v9029)
  t291 = extract<63:56>(v9042)
  t292 = extract<55:48>(v9042)
  t293 = extract<47:40>(v9042)
  t294 = extract<39:32>(v9042)
  t295 = extract<31:24>(v9042)
  t296 = extract<23:16>(v9042)
  t297 = extract<15:8>(v9042)
  t298 = extract<63:56>(v9055)
  t299 = extract<55:48>(v9055)
  t300 = extract<47:40>(v9055)
  t301 = extract<39:32>(v9055)
  t302 = extract<31:24>(v9055)
  t303 = extract<23:16>(v9055)
  t304 = extract<15:8>(v9055)
  t305 = extract<63:56>(v9068)
  t306 = extract<55:48>(v9068)
  t307 = extract<47:40>(v9068)
  t308 = extract<39:32>(v9068)
  t309 = extract<31:24>(v9068)
  t310 = extract<23:16>(v9068)
  t311 = extract<15:8>(v9068)
  t312 = extract<63:56>(v9081)
  t313 = extract<55:48>(v9081)
  t314 = extract<47:40>(v9081)
  t315 = extract<39:32>(v9081)
  t316 = extract<31:24>(v9081)
  t317 = extract<23:16>(v9081)
  t318 = extract<15:8>(v9081)
  t319 = extract<63:56>(v9094)
  t320 = extract<55:48>(v9094)
  t321 = extract<47:40>(v9094)
  t322 = extract<39:32>(v9094)
  t323 = extract<31:24>(v9094)
  t324 = extract<23:16>(v9094)
  t325 = extract<15:8>(v9094)
  t326 = (extract<31:0>(v9042) * 0x67ed8559)
  t327 = (0x44ce0973 & v9852)
  t328 = extract<31:0>((v9860 * 0x2))
  t329 = extract<31:0>((v9467 + v9853))
  t330 = (v9870 - v9867)
  t331 = extract<63:56>(v9853)
  t332 = extract<55:48>(v9853)
  t333 = extract<47:40>(v9853)
  t334 = extract<39:32>(v9853)
  t335 = extract<31:24>(v9852)
  t336 = extract<23:16>(v9852)
  t337 = extract<15:8>(v9852)
  t338 = (v9852 & 0x3ffff)
  t339 = (v9870 & 0x3ffff)
  t340 = (v9875 & 0x3ffff)
  t341 = (v9852 >> 0x12)
  t342 = (v9859 >> 0x11)
  t343 = (v9907 - v9915)
  t344 = (v9907 - v9899)
  t345 = (extract<31:0>(v9976) - extract<31:0>(v9960))
  t346 = (v9984 << 0x12)
  t347 = (v9993 | v9915)
  t348 = (0x54aada37 - v10001)
  t349 = (v10018 + 0xa609c00b)
  t350 = extract<31:24>(v10001)
  t351 = extract<23:16>(v10001)
  t352 = extract<15:8>(v10001)
  t353 = extract<63:56>(v10136)
  t354 = extract<55:48>(v10136)
  t355 = extract<47:40>(v10136)
  t356 = extract<39:32>(v10136)
  t357 = extract<31:24>(v10136)
  t358 = extract<23:16>(v10136)
  t359 = extract<15:8>(v10136)
  t360 = (v11035 - v11042)
  t361 = (v9852 << 0x1b)
  t362 = (v11754 ^ v9852)
  t363 = (v11774 >> 0x1f)
  t364 = (v11803 ^ v11774)
  t365 = (v11811 << 0x13)
  t366 = (v11867 ^ v11811)
  t367 = extract<63:56>(v11766)
  t368 = extract<55:48>(v11766)
  t369 = extract<47:40>(v11766)
  t370 = extract<39:32>(v11766)
  t371 = extract<31:24>(v11766)
  t372 = extract<23:16>(v11766)
  t373 = extract<15:8>(v11766)
  t374 = extract<63:56>(v12239)
  t375 = extract<55:48>(v12239)
  t376 = extract<47:40>(v12239)
  t377 = extract<39:32>(v12239)
  t378 = extract<31:24>(v12239)
  t379 = extract<23:16>(v12239)
  t380 = extract<15:8>(v12239)
  t381 = extract<63:56>(v12371)
  t382 = extract<55:48>(v12371)
  t383 = extract<47:40>(v12371)
  t384 = extract<39:32>(v12371)
  t385 = extract<31:24>(v12371)
  t386 = extract<23:16>(v12371)
  t387 = extract<15:8>(v12371)
  t388 = extract<63:56>(v12392)
  t389 = extract<55:48>(v12392)
  t390 = extract<47:40>(v12392)
  t391 = extract<39:32>(v12392)
  t392 = extract<31:24>(v12392)
  t393 = extract<23:16>(v12392)
  t394 = extract<15:8>(v12392)
  t395 = extract<63:56>(v12469)
  t396 = extract<55:48>(v12469)
  t397 = extract<47:40>(v12469)
  t398 = extract<39:32>(v12469)
  t399 = extract<31:24>(v12469)
  t400 = extract<23:16>(v12469)
  t401 = extract<15:8>(v12469)
  t402 = extract<63:56>(v12781)
  t403 = extract<55:48>(v12781)
  t404 = extract<47:40>(v12781)
  t405 = extract<39:32>(v12781)
  t406 = extract<31:24>(v12781)
  t407 = extract<23:16>(v12781)
  t408 = extract<15:8>(v12781)
  t409 = extract<63:56>(v12797)
  t410 = extract<55:48>(v12797)
  t411 = extract<47:40>(v12797)
  t412 = extract<39:32>(v12797)
  t413 = extract<31:24>(v12797)
  t414 = extract<23:16>(v12797)
  t415 = extract<15:8>(v12797)
  t416 = extract<63:56>(v12755)
  t417 = extract<55:48>(v12755)
  t418 = extract<47:40>(v12755)
  t419 = extract<39:32>(v12755)
  t420 = extract<31:24>(v12755)
  t421 = extract<23:16>(v12755)
  t422 = extract<15:8>(v12755)
  t423 = extract<63:56>(v12811)
  t424 = extract<55:48>(v12811)
  t425 = extract<47:40>(v12811)
  t426 = extract<39:32>(v12811)
  t427 = extract<31:24>(v12811)
  t428 = extract<23:16>(v12811)
  t429 = extract<15:8>(v12811)
  t430 = extract<63:56>(v12789)
  t431 = extract<55:48>(v12789)
  t432 = extract<47:40>(v12789)
  t433 = extract<39:32>(v12789)
  t434 = extract<31:24>(v12789)
  t435 = extract<23:16>(v12789)
  t436 = extract<15:8>(v12789)
  t437 = extract<7:0>(v13034)
  t438 = (0x2 * extract<7:0>(v13034))
  t439 = (0x3 * extract<7:0>(v13034))
  t440 = (0x4 * extract<7:0>(v13034))
  t441 = (0x5 * extract<7:0>(v13034))
  t442 = (0x6 * extract<7:0>(v13034))
  t443 = (0x7 * extract<7:0>(v13034))
  t444 = (0x8 * extract<7:0>(v13034))
  t445 = (0x9 * extract<7:0>(v13034))
  t446 = (0xa * extract<7:0>(v13034))
  t447 = (0xb * extract<7:0>(v13034))
  t448 = (0xc * extract<7:0>(v13034))
  t449 = (0xd * extract<7:0>(v13034))
  t450 = (0xe * extract<7:0>(v13034))
  t451 = (0xf * extract<7:0>(v13034))
  t452 = (0x10 * extract<7:0>(v13034))
  t453 = (0x11 * extract<7:0>(v13034))
  t454 = (0x12 * extract<7:0>(v13034))
  t455 = (0x13 * extract<7:0>(v13034))
  t456 = (0x14 * extract<7:0>(v13034))
  t457 = (0x15 * extract<7:0>(v13034))
  t458 = (0x16 * extract<7:0>(v13034))
  t459 = (0x17 * extract<7:0>(v13034))
  t460 = (0x18 * extract<7:0>(v13034))
  t461 = (0x19 * extract<7:0>(v13034))
  t462 = (0x1a * extract<7:0>(v13034))
  t463 = (0x1b * extract<7:0>(v13034))
  t464 = (0x1c * extract<7:0>(v13034))
  t465 = (0x1d * extract<7:0>(v13034))
  t466 = (0x1e * extract<7:0>(v13034))
  t467 = (0x1f * extract<7:0>(v13034))
  t468 = (0x20 * extract<7:0>(v13034))
  t469 = (0x21 * extract<7:0>(v13034))
  t470 = (0x22 * extract<7:0>(v13034))
  t471 = (0x23 * extract<7:0>(v13034))
  t472 = (0x24 * extract<7:0>(v13034))
  t473 = (0x25 * extract<7:0>(v13034))
  t474 = (0x26 * extract<7:0>(v13034))
  t475 = (0x27 * extract<7:0>(v13034))
  t476 = (0x28 * extract<7:0>(v13034))
  t477 = (0x29 * extract<7:0>(v13034))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e6aa42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804b5d6b: mov rbp, rsp
    rbp = v2770;

    // 0x1804b5d75: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1804b5d7d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1804b5d89: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1804b5da8: mov r15, rcx
    r15 = v2820;

    // 0x1804b5dc1: mov r8, rax
    r8 = v2832;

    // 0x1804b5dc4: mov r9, rax
    r9 = v2832;

    // 0x1804b5dc7: xor r8, rdi
    r8 = v2834;

    // 0x1804b5dce: mov rcx, r8
    rcx = v2847;

    // 0x1804b5dd5: mov rax, r8
    rax = v2847;

    // 0x1804b5df3: mov r8, r9
    r8 = v2838;

    // 0x1804b5df6: xor r8, rdi
    r8 = v2895;

    // 0x1804b5dfd: mov rcx, r8
    rcx = v2906;

    // 0x1804b5e04: mov r11, r8
    r11 = v2906;

    // 0x1804b5e18: mov r14, r11
    r14 = v2942;

    // 0x1804b5e32: mov r8, r9
    r8 = v2838;

    // 0x1804b5e35: mov r11, r9
    r11 = v2838;

    // 0x1804b5e3f: xor r8, rax
    r8 = v2964;

    // 0x1804b5e46: mov rcx, r8
    rcx = v2988;

    // 0x1804b5e4d: mov r9, r8
    r9 = v2988;

    // 0x1804b5e74: or rcx, rdi
    rcx = v2957;

    // 0x1804b5e84: mov r8, r11
    r8 = v2968;

    // 0x1804b5e87: xor r8, rdi
    r8 = v3071;

    // 0x1804b5e8e: mov rcx, r8
    rcx = v3082;

    // 0x1804b5e95: mov r9, r8
    r9 = v3082;

    // 0x1804b5eba: mov r13, r15
    r13 = v2828;

    // 0x1804b5ece: imul rcx, r15
    rcx = v3139;

    // 0x1804b5efd: mov r9, rbx
    r9 = v2792;

    // 0x1804b5f13: imul rsi, rdi
    rsi = v3222;

    // 0x1804b5f17: mov rax, rdi
    rax = v3200;

    // 0x1804b5f21: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1804b5f2c: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1804b5f38: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1804b5f44: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1804b5f50: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1804b5f5c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1804b5f6b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1804b5f92: mov rdi, rcx
    rdi = v3375;

    // 0x1804b5f95: mov rbx, rcx
    rbx = v3375;

    // 0x1804b5f98: xor rdi, rsi
    rdi = v3377;

    // 0x1804b5f9f: mov rcx, rdi
    rcx = v3390;

    // 0x1804b5fa6: mov rdx, rdi
    rdx = v3390;

    // 0x1804b5fbd: mov r8, rbx
    r8 = v3381;

    // 0x1804b5fc0: mov r14, rbx
    r14 = v3381;

    // 0x1804b5fc3: xor r8, rdi
    r8 = v3426;

    // 0x1804b5fca: mov rcx, r8
    rcx = v3439;

    // 0x1804b5fd1: mov rbx, r8
    rbx = v3439;

    // 0x1804b5ff3: mov rdi, r14
    rdi = v3430;

    // 0x1804b5ffa: xor rdi, rsi
    rdi = v3490;

    // 0x1804b6001: mov rcx, rdi
    rcx = v3512;

    // 0x1804b6008: mov r8, rdi
    r8 = v3512;

    // 0x1804b603a: or rsi, rcx
    rsi = v3543;

    // 0x1804b6047: mov rdi, r14
    rdi = v3430;

    // 0x1804b604a: xor rdi, rdx
    rdi = v3595;

    // 0x1804b6051: mov rcx, rdi
    rcx = v3606;

    // 0x1804b6058: mov r8, rdi
    r8 = v3606;

    // 0x1804b6083: mov rbx, r10
    rbx = v2807;

    // 0x1804b6098: or r14, rsi
    r14 = v3588;

    // 0x1804b60a2: mov rsi, rdx
    rsi = v3708;

    // 0x1804b60a5: or rsi, r15
    rsi = v3158;

    // 0x1804b60b3: imul rsi, r8
    rsi = v3730;

    // 0x1804b60c3: imul rdi, rax
    rdi = v3744;

    // 0x1804b60e2: mov rdi, rax
    rdi = v3782;

    // 0x1804b60e5: xor rdi, rsi
    rdi = v3784;

    // 0x1804b60ec: mov rcx, rdi
    rcx = v3795;

    // 0x1804b60f3: mov r14, rdi
    r14 = v3795;

    // 0x1804b6107: mov r9, rax
    r9 = v3782;

    // 0x1804b610a: mov r13, rax
    r13 = v3782;

    // 0x1804b610d: xor r9, r8
    r9 = v3824;

    // 0x1804b6114: mov rcx, r9
    rcx = v3837;

    // 0x1804b611b: mov r10, r9
    r10 = v3837;

    // 0x1804b6140: mov rax, rbx
    rax = v3664;

    // 0x1804b6172: mov r10, r13
    r10 = v3828;

    // 0x1804b617c: xor r10, r9
    r10 = v3938;

    // 0x1804b6183: mov rcx, r10
    rcx = v3960;

    // 0x1804b6191: mov r12, r10
    r12 = v3960;

    // 0x1804b61cb: xor r13, r10
    r13 = v4051;

    // 0x1804b61d2: mov rcx, r13
    rcx = v4060;

    // 0x1804b61d9: mov r12, r13
    r12 = v4060;

    // 0x1804b6213: or rcx, r15
    rcx = v3158;

    // 0x1804b6216: mov r9, qword ptr [rbp - 0x10]
    r9 = v2828;

    // 0x1804b621e: imul rcx, rdx
    rcx = v4172;

    // 0x1804b6228: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x1804b6232: imul r8, qword ptr [rbp - 0x18]
    r8 = v4186;

    // 0x1804b6247: mov r15, rax
    r15 = v3897;

    // 0x1804b625b: mov r12, rax
    r12 = v4243;

    // 0x1804b625e: xor r12, r10
    r12 = v4245;

    // 0x1804b6265: mov rcx, r12
    rcx = v4256;

    // 0x1804b626c: mov r8, r12
    r8 = v4256;

    // 0x1804b6294: mov r10, rax
    r10 = v4243;

    // 0x1804b6297: xor r10, r9
    r10 = v4306;

    // 0x1804b629e: mov rcx, r10
    rcx = v4317;

    // 0x1804b62a5: mov rdi, r10
    rdi = v4317;

    // 0x1804b62d0: mov r10, rax
    r10 = v4243;

    // 0x1804b62da: xor r10, r8
    r10 = v4373;

    // 0x1804b62e1: mov rcx, r10
    rcx = v4395;

    // 0x1804b62e8: mov r12, r10
    r12 = v4395;

    // 0x1804b6313: or rcx, r9
    rcx = v4366;

    // 0x1804b6324: xor rax, r9
    rax = v4478;

    // 0x1804b632b: mov rcx, rax
    rcx = v4487;

    // 0x1804b6332: mov r12, rax
    r12 = v4487;

    // 0x1804b638a: imul rdx, rcx
    rdx = v4287;

    // 0x1804b63a2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2828;

    // 0x1804b63a6: mov rdx, r11
    rdx = v4630;

    // 0x1804b63b6: mov r12, r14
    r12 = v4546;

    // 0x1804b63b9: xor r12, r8
    r12 = v4642;

    // 0x1804b63c0: mov rcx, r12
    rcx = v4653;

    // 0x1804b63c7: mov r9, r12
    r9 = v4653;

    // 0x1804b63ce: shr r9, cl
    r9 = v4668;

    // 0x1804b63f3: mov r8, r14
    r8 = v4546;

    // 0x1804b63f6: xor r8, rdx
    r8 = v4714;

    // 0x1804b63fd: mov rcx, r8
    rcx = v4725;

    // 0x1804b6404: mov r12, r8
    r12 = v4725;

    // 0x1804b6415: imul rax, qword ptr [rbp - 0x18]
    rax = v4602;

    // 0x1804b6440: mov r10, r14
    r10 = v4546;

    // 0x1804b6443: xor r10, r8
    r10 = v4808;

    // 0x1804b644a: mov rcx, r10
    rcx = v4819;

    // 0x1804b6451: mov r12, r10
    r12 = v4819;

    // 0x1804b6490: mov r10, r14
    r10 = v4546;

    // 0x1804b6493: xor r10, r8
    r10 = v4901;

    // 0x1804b649a: mov rcx, r10
    rcx = v4912;

    // 0x1804b64a1: mov r12, r10
    r12 = v4912;

    // 0x1804b64cd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4150;

    // 0x1804b64e6: mov rax, r11
    rax = v4630;

    // 0x1804b6505: mov r8, rbx
    r8 = v5033;

    // 0x1804b6508: xor r8, r15
    r8 = v5040;

    // 0x1804b650f: mov rcx, r8
    rcx = v5051;

    // 0x1804b6516: mov rdx, r8
    rdx = v5051;

    // 0x1804b652d: mov rax, rbx
    rax = v5033;

    // 0x1804b6530: xor rax, r10
    rax = v5087;

    // 0x1804b6537: mov rcx, rax
    rcx = v5098;

    // 0x1804b653e: mov rdi, rax
    rdi = v5098;

    // 0x1804b6560: mov r10, rbx
    r10 = v5033;

    // 0x1804b656a: xor r10, r8
    r10 = v5149;

    // 0x1804b6571: mov rcx, r10
    rcx = v5171;

    // 0x1804b6578: mov r15, r10
    r15 = v5171;

    // 0x1804b658f: mov rdx, rax
    rdx = v5202;

    // 0x1804b65a7: or rax, qword ptr [rbp - 0x88]
    rax = v3158;

    // 0x1804b65b2: mov r12, qword ptr [rbp - 0x58]
    r12 = v4684;

    // 0x1804b65b6: imul r12, rax
    r12 = v5260;

    // 0x1804b65e2: mov r15, rcx
    r15 = v5327;

    // 0x1804b65f6: xor rbx, rax
    rbx = v5342;

    // 0x1804b65fd: mov rcx, rbx
    rcx = v5351;

    // 0x1804b6604: mov r10, rbx
    r10 = v5351;

    // 0x1804b6631: mov rax, qword ptr [rbp - 0x20]
    rax = v4552;

    // 0x1804b663b: imul rax, r11
    rax = v5025;

    // 0x1804b666b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3430;

    // 0x1804b666f: xor rdx, rdi
    rdx = v5496;

    // 0x1804b6676: mov rcx, rdx
    rcx = v5507;

    // 0x1804b667d: mov rax, rdx
    rax = v5507;

    // 0x1804b6680: mov r10, rdx
    r10 = v5507;

    // 0x1804b668a: add r13, r8
    r13 = v5484;

    // 0x1804b669e: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3828;

    // 0x1804b66a5: xor r11, r8
    r11 = v5557;

    // 0x1804b66ac: mov rcx, r11
    rcx = v5568;

    // 0x1804b66b3: mov rdx, r11
    rdx = v5568;

    // 0x1804b66d5: mov r8, r14
    r8 = v4546;

    // 0x1804b66d8: xor r8, rdi
    r8 = v5619;

    // 0x1804b66df: mov rcx, r8
    rcx = v5630;

    // 0x1804b66e6: mov r10, r8
    r10 = v5630;

    // 0x1804b6701: mov r9, qword ptr [rbp - 0x70]
    r9 = v4233;

    // 0x1804b6725: mov rax, qword ptr [rbp - 0x48]
    rax = v4031;

    // 0x1804b6729: or rax, qword ptr [rbp - 0x60]
    rax = v3690;

    // 0x1804b672d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4109;

    // 0x1804b6734: or rcx, qword ptr [rbp - 0x50]
    rcx = v3918;

    // 0x1804b6738: or rcx, rax
    rcx = v5747;

    // 0x1804b673b: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4881;

    // 0x1804b6742: mov rdx, rcx
    rdx = v5770;

    // 0x1804b6754: or rdx, qword ptr [rbp - 0xc8]
    rdx = v4961;

    // 0x1804b675e: mov r11, qword ptr [rbp - 0x78]
    r11 = v4793;

    // 0x1804b6773: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2838;

    // 0x1804b677a: xor rdi, rsi
    rdi = v5825;

    // 0x1804b6781: mov rcx, rdi
    rcx = v5836;

    // 0x1804b6788: mov rdx, rdi
    rdx = v5836;

    // 0x1804b67a7: mov r8, r14
    r8 = v4546;

    // 0x1804b67aa: xor r8, rsi
    r8 = v5883;

    // 0x1804b67b1: mov rcx, r8
    rcx = v5894;

    // 0x1804b67b8: mov rdi, r8
    rdi = v5894;

    // 0x1804b67e4: mov rsi, r14
    rsi = v4546;

    // 0x1804b67e7: xor rsi, rdx
    rsi = v5955;

    // 0x1804b67ee: mov rcx, rsi
    rcx = v5966;

    // 0x1804b67f5: mov r8, rsi
    r8 = v5966;

    // 0x1804b6820: mov r8, r14
    r8 = v4546;

    // 0x1804b6823: xor r8, rsi
    r8 = v6022;

    // 0x1804b682a: mov rcx, r8
    rcx = v6033;

    // 0x1804b6831: mov r10, r8
    r10 = v6033;

    // 0x1804b6852: imul rax, r11
    rax = v5781;

    // 0x1804b6859: imul r13, qword ptr [rbp - 0x88]
    r13 = v6093;

    // 0x1804b6874: mov r8, r14
    r8 = v4546;

    // 0x1804b6877: xor r8, rdx
    r8 = v6121;

    // 0x1804b687e: mov rcx, r8
    rcx = v6132;

    // 0x1804b6885: mov r10, r8
    r10 = v6132;

    // 0x1804b68b5: xor r14, r8
    r14 = v6198;

    // 0x1804b68bc: mov rcx, r14
    rcx = v6207;

    // 0x1804b68c3: mov r10, r14
    r10 = v6207;

    // 0x1804b68e4: mov rax, r10
    rax = v6265;

    // 0x1804b68e7: sub rax, r13
    rax = v6291;

    // 0x1804b6905: sub r11, r13
    r11 = v6315;

    // 0x1804b6908: sub r11, rdi
    r11 = v6317;

    // 0x1804b690e: mov r10, qword ptr [rbp - 0x18]
    r10 = v3200;

    // 0x1804b6919: imul r11, rcx
    r11 = v6325;

    // 0x1804b6935: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5033;

    // 0x1804b693c: xor r9, r8
    r9 = v6375;

    // 0x1804b6943: mov rcx, r9
    rcx = v6386;

    // 0x1804b694a: mov rax, r9
    rax = v6386;

    // 0x1804b6958: mov r14, qword ptr [rbp - 0x10]
    r14 = v5300;

    // 0x1804b6971: sub rax, r13
    rax = v6448;

    // 0x1804b6974: sub rax, rdi
    rax = v6455;

    // 0x1804b6984: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2794;

    // 0x1804b6988: mov r9, rdx
    r9 = v6481;

    // 0x1804b698b: xor r9, r8
    r9 = v6479;

    // 0x1804b6992: mov rcx, r9
    rcx = v6492;

    // 0x1804b6999: mov rsi, r9
    rsi = v6492;

    // 0x1804b69c1: mov r9, rdx
    r9 = v6481;

    // 0x1804b69c4: xor r9, r8
    r9 = v6542;

    // 0x1804b69cb: mov rcx, r9
    rcx = v6553;

    // 0x1804b69d2: mov rax, r9
    rax = v6553;

    // 0x1804b69fd: mov r9, rdx
    r9 = v6481;

    // 0x1804b6a00: xor r9, rsi
    r9 = v6609;

    // 0x1804b6a07: mov rcx, r9
    rcx = v6620;

    // 0x1804b6a0e: mov rbx, r9
    rbx = v6620;

    // 0x1804b6a43: mov r14, rdx
    r14 = v6481;

    // 0x1804b6a46: mov r8, rdx
    r8 = v6481;

    // 0x1804b6a49: xor r8, rsi
    r8 = v6689;

    // 0x1804b6a50: mov rcx, r8
    rcx = v6702;

    // 0x1804b6a57: mov r9, r8
    r9 = v6702;

    // 0x1804b6a87: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5538;

    // 0x1804b6a9a: mov rsi, rdx
    rsi = v6783;

    // 0x1804b6aa7: mov rbx, r14
    rbx = v6691;

    // 0x1804b6aaa: xor rbx, r8
    rbx = v6792;

    // 0x1804b6ab1: mov rcx, rbx
    rcx = v6803;

    // 0x1804b6ab8: mov r14, rbx
    r14 = v6803;

    // 0x1804b6acc: sub r14, r13
    r14 = v6843;

    // 0x1804b6acf: sub r14, rdi
    r14 = v6850;

    // 0x1804b6ad5: sub r14, r12
    r14 = v6866;

    // 0x1804b6aef: mov rax, qword ptr [rbp - 0x110]
    rax = v4243;

    // 0x1804b6af6: xor rax, r8
    rax = v6892;

    // 0x1804b6afd: mov rcx, rax
    rcx = v6903;

    // 0x1804b6b04: mov r15, rax
    r15 = v6903;

    // 0x1804b6b0e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4552;

    // 0x1804b6b2b: mov rcx, r15
    rcx = v6952;

    // 0x1804b6b2e: sub rcx, r13
    rcx = v6974;

    // 0x1804b6b31: sub rcx, rdi
    rcx = v6976;

    // 0x1804b6b37: sub rcx, r12
    rcx = v6992;

    // 0x1804b6b3a: sub rcx, rbx
    rcx = v7000;

    // 0x1804b6b4a: add r13, qword ptr [rbp - 0x98]
    r13 = v3282;

    // 0x1804b6b51: add r13, rdi
    r13 = v7026;

    // 0x1804b6b57: add r13, r12
    r13 = v7042;

    // 0x1804b6b5a: add r13, rbx
    r13 = v7050;

    // 0x1804b6b6a: mov rdi, rdx
    rdi = v6934;

    // 0x1804b6b75: add rax, r8
    rax = v7068;

    // 0x1804b6b78: mov r14, rax
    r14 = v7093;

    // 0x1804b6b89: mov rax, qword ptr [rbp - 0x70]
    rax = v4233;

    // 0x1804b6b90: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x1804b6b94: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3308;

    // 0x1804b6b9b: sub rcx, rdx
    rcx = t1;

    // 0x1804b6b9e: sub rcx, r8
    rcx = t2;

    // 0x1804b6bab: add r11, rcx
    r11 = t3;

    // 0x1804b6bae: mov rcx, rsi
    rcx = v6790;

    // 0x1804b6bb1: or rcx, rdi
    rcx = v7076;

    // 0x1804b6bb8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5327;

    // 0x1804b6bc7: or rcx, rbx
    rcx = v7164;

    // 0x1804b6bda: imul r11, rcx
    r11 = v7147;

    // 0x1804b6bde: add rbx, r11
    rbx = t4;

    // 0x1804b6be1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2673;

    // 0x1804b6bef: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3334;

    // 0x1804b6bf6: sub rdi, r9
    rdi = v7243;

    // 0x1804b6bf9: imul rdi, rcx
    rdi = v7245;

    // 0x1804b6bfd: add rdi, r9
    rdi = v7253;

    // 0x1804b6c11: mov rax, qword ptr [rbp - 0x130]
    rax = v3347;

    // 0x1804b6c18: sub rax, r11
    rax = t5;

    // 0x1804b6c25: add rbx, rax
    rbx = t6;

    // 0x1804b6c35: imul rbx, rcx
    rbx = v7297;

    // 0x1804b6c39: add r8, rbx
    r8 = t7;

    // 0x1804b6c3c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3360;

    // 0x1804b6c43: mov rax, qword ptr [rbp - 0x138]
    rax = v3295;

    // 0x1804b6c4a: sub rdx, rax
    rdx = t8;

    // 0x1804b6c4d: imul rdx, rcx
    rdx = v7331;

    // 0x1804b6c51: add rdx, rax
    rdx = t9;

    // 0x1804b6c60: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4848;

    // 0x1804b6c67: mov r11, rdi
    r11 = v7364;

    // 0x1804b6c6a: or r11, rcx
    r11 = v7362;

    // 0x1804b6c6d: add rcx, rdi
    rcx = v7362;

    // 0x1804b6c70: mov rbx, rcx
    rbx = v7375;

    // 0x1804b6c76: mov r11, qword ptr [rbp - 0x40]
    r11 = v2794;

    // 0x1804b6c7a: sub r11, r9
    r11 = v7393;

    // 0x1804b6c7d: mov r14, qword ptr [rbp - 0x38]
    r14 = v5242;

    // 0x1804b6c81: or r14, qword ptr [rbp - 0x30]
    r14 = v7403;

    // 0x1804b6cb2: or rbx, r13
    rbx = v7460;

    // 0x1804b6cbf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5033;

    // 0x1804b6cc6: mov r13, rsi
    r13 = v7485;

    // 0x1804b6cc9: xor r13, r8
    r13 = v7483;

    // 0x1804b6cd0: mov rcx, r13
    rcx = v7496;

    // 0x1804b6cd7: mov rdx, r13
    rdx = v7496;

    // 0x1804b6cee: xor rsi, r13
    rsi = v7532;

    // 0x1804b6cf5: mov rcx, rsi
    rcx = v7541;

    // 0x1804b6cfc: mov rax, rsi
    rax = v7541;

    // 0x1804b6d2e: mov rdx, rax
    rdx = v7603;

    // 0x1804b6d31: lea rcx, [rax + rdi]
    rcx = v7603;

    // 0x1804b6d35: or rax, rdi
    rax = v7603;

    // 0x1804b6d38: mov r13, rcx
    r13 = v7613;

    // 0x1804b6d4c: add r9, r14
    r9 = v7412;

    // 0x1804b6d4f: sub rbx, r9
    rbx = v7634;

    // 0x1804b6d52: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6337;

    // 0x1804b6d71: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7343;

    // 0x1804b6d83: add r9, rbx
    r9 = v7656;

    // 0x1804b6d86: sub rcx, r9
    rcx = v7691;

    // 0x1804b6d89: add rcx, rax
    rcx = v7727;

    // 0x1804b6d8c: add rbx, r14
    rbx = v7412;

    // 0x1804b6d8f: sub r11, rbx
    r11 = v7395;

    // 0x1804b6d92: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x1804b6d9f: sub r11, rcx
    r11 = v7766;

    // 0x1804b6da2: sub rax, r9
    rax = v7776;

    // 0x1804b6da5: sub rax, rcx
    rax = v7792;

    // 0x1804b6da8: add rcx, r9
    rcx = v7734;

    // 0x1804b6db0: sub rax, r11
    rax = v7800;

    // 0x1804b6db3: add rcx, r11
    rcx = v7816;

    // 0x1804b6dbb: add rcx, rax
    rcx = v7836;

    // 0x1804b6dcf: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2838;

    // 0x1804b6dd6: mov rbx, rdi
    rbx = v7861;

    // 0x1804b6dd9: xor rbx, r9
    rbx = v7859;

    // 0x1804b6de0: mov rcx, rbx
    rcx = v7872;

    // 0x1804b6de7: mov r11, rbx
    r11 = v7872;

    // 0x1804b6e09: xor rdi, rax
    rdi = v7910;

    // 0x1804b6e10: mov rcx, rdi
    rcx = v7919;

    // 0x1804b6e17: mov rdx, rdi
    rdx = v7919;

    // 0x1804b6e4f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3158;

    // 0x1804b6e56: imul rcx, rdi
    rcx = v7996;

    // 0x1804b6e5d: mov rax, qword ptr [rbp - 0x98]
    rax = v3282;

    // 0x1804b6e86: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8048;

    // 0x1804b6e8b: mov r13, qword ptr [rbp - 0x60]
    r13 = v5925;

    // 0x1804b6e92: imul r13, rdi
    r13 = v8062;

    // 0x1804b6e96: mov rax, qword ptr [rbp - 0xb8]
    rax = v3321;

    // 0x1804b6eb3: mov rdi, rsi
    rdi = v7654;

    // 0x1804b6eb6: imul r8, rsi
    r8 = v8094;

    // 0x1804b6ecd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6236;

    // 0x1804b6edf: mov r10, qword ptr [rbp - 0x38]
    r10 = v5242;

    // 0x1804b6ee3: imul rax, r10
    rax = v8148;

    // 0x1804b6ef8: sub rax, rbx
    rax = v8152;

    // 0x1804b6f09: imul r14, rdi
    r14 = v8180;

    // 0x1804b6f22: sub rax, r15
    rax = v8186;

    // 0x1804b6f37: sub rax, r12
    rax = v8208;

    // 0x1804b6f3d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6934;

    // 0x1804b6f4c: add r9, rcx
    r9 = v8010;

    // 0x1804b6f5c: imul rcx, rsi
    rcx = v8273;

    // 0x1804b6f70: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x1804b6f7e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3321;

    // 0x1804b6f85: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3282;

    // 0x1804b6f98: mov rdx, rcx
    rdx = v8344;

    // 0x1804b6fa8: add rcx, r11
    rcx = v8356;

    // 0x1804b6fbc: imul rcx, r10
    rcx = v8383;

    // 0x1804b6fc3: add rcx, rbx
    rcx = v8389;

    // 0x1804b6fc9: add rcx, r15
    rcx = v8405;

    // 0x1804b6fcc: add rcx, r12
    rcx = v8413;

    // 0x1804b6fcf: add rcx, rax
    rcx = v8421;

    // 0x1804b6fe3: mov r12, rdi
    r12 = v8303;

    // 0x1804b6fed: pop rbp
    rbp = v2057;

    // 0x1809a7f12: mov rbp, rsp
    rbp = v8470;

    // 0x1809a7f1c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809a7f28: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v8364;

    // 0x1809a7f64: mov r8, rdx
    r8 = v8558;

    // 0x1809a7f6b: mov r9, qword ptr [r12 + 0x170]
    r9 = v7840;

    // 0x1809a7f7d: mov rax, r15
    rax = v8577;

    // 0x1809a7f90: imul rdx, r8
    rdx = v8597;

    // 0x1809a7fb3: mov r8, rax
    r8 = v8619;

    // 0x1809a7fb6: mov r10, rax
    r10 = v8619;

    // 0x1809a7fb9: xor r8, rsi
    r8 = v8634;

    // 0x1809a7fc0: mov rcx, r8
    rcx = v8647;

    // 0x1809a7fc7: mov rax, r8
    rax = v8647;

    // 0x1809a7fe5: mov rsi, r10
    rsi = v8638;

    // 0x1809a7fe8: mov r11, r10
    r11 = v8638;

    // 0x1809a7feb: xor rsi, rdx
    rsi = v8695;

    // 0x1809a7ff2: mov rcx, rsi
    rcx = v8708;

    // 0x1809a7ff9: mov r8, rsi
    r8 = v8708;

    // 0x1809a800d: mov r10, r8
    r10 = v8744;

    // 0x1809a8027: mov rsi, r11
    rsi = v8699;

    // 0x1809a802e: xor rsi, rax
    rsi = v8766;

    // 0x1809a8035: mov rcx, rsi
    rcx = v8788;

    // 0x1809a803c: mov r8, rsi
    r8 = v8788;

    // 0x1809a805a: add r14, qword ptr [r12 + 0xb8]
    r14 = t10;

    // 0x1809a8088: mov rsi, r11
    rsi = v8699;

    // 0x1809a808b: xor rsi, rdx
    rsi = v8888;

    // 0x1809a8092: mov rcx, rsi
    rcx = v8899;

    // 0x1809a8099: mov r8, rsi
    r8 = v8899;

    // 0x1809a80d6: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1809a80e2: mov rax, qword ptr [r12]
    rax = v7101;

    // 0x1809a80ed: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809a80f6: mov rax, qword ptr [r12 + 0x38]
    rax = v7211;

    // 0x1809a80ff: mov rax, qword ptr [r12 + 0x78]
    rax = v7257;

    // 0x1809a8108: mov rax, qword ptr [r12 + 0x80]
    rax = v7319;

    // 0x1809a8117: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1809a8126: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809a8135: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1809a8141: mov rax, qword ptr [r12 + 0x198]
    rax = v8295;

    // 0x1809a815a: mov rdi, qword ptr [rax + rdi]
    rdi = v3282;

    // 0x1809a8186: mov rax, rdi
    rax = v9122;

    // 0x1809a818d: mov r13, r10
    r13 = v9126;

    // 0x1809a81bf: mov r9, r10
    r9 = v9126;

    // 0x1809a8200: mov r8, qword ptr [rbp - 0x70]
    r8 = v8505;

    // 0x1809a822e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8558;

    // 0x1809a8232: imul rsi, rdi
    rsi = v9389;

    // 0x1809a8236: imul rcx, rdi
    rcx = v9379;

    // 0x1809a8287: add rax, rsi
    rax = v9503;

    // 0x1809a829f: mov rsi, rax
    rsi = v9525;

    // 0x1809a82a2: mov rdi, rax
    rdi = v9525;

    // 0x1809a82c1: or rcx, r13
    rcx = v9598;

    // 0x1809a82fa: or rcx, r8
    rcx = v9691;

    // 0x1809a8304: mov rax, r15
    rax = v9705;

    // 0x1809a8307: sub rax, rcx
    rax = v9707;

    // 0x1809a830a: mov rsi, rax
    rsi = v9709;

    // 0x1809a830d: mov r12, qword ptr [rbp - 0x18]
    r12 = v8558;

    // 0x1809a8311: imul rsi, r12
    rsi = v9717;

    // 0x1809a8315: sub r14, rcx
    r14 = v8837;

    // 0x1809a8318: sub r14, rsi
    r14 = t11;

    // 0x1809a8325: add rdi, r14
    rdi = t12;

    // 0x1809a8328: add rcx, rsi
    rcx = v9721;

    // 0x1809a832b: mov r14, qword ptr [rbp - 0x10]
    r14 = v9454;

    // 0x1809a8333: add rcx, rdi
    rcx = v9751;

    // 0x1809a8343: mov r13, qword ptr [rbp - 0x70]
    r13 = v8505;

    // 0x1809a834e: mov r11, r9
    r11 = v9792;

    // 0x1809a835b: sub rax, rdi
    rax = v9807;

    // 0x1809a836e: imul r10d, dword ptr [rbp - 0x38], 0x67ed8559
    r10 = t13;

    // 0x1809a8378: and esi, r10d
    rsi = t14;

    // 0x1809a837b: lea ebx, [rdi + rsi*2]
    rbx = t15;

    // 0x1809a837e: lea edi, [rdx + r10]
    rdi = t16;

    // 0x1809a8382: mov r8d, edi
    r8 = t16;

    // 0x1809a8385: sub edi, ebx
    rdi = t17;

    // 0x1809a838c: mov r9d, r10d
    r9 = t13;

    // 0x1809a8396: and r9d, ebx
    r9 = t18;

    // 0x1809a8399: and r8d, ebx
    r8 = t19;

    // 0x1809a839c: and edi, ebx
    rdi = t20;

    // 0x1809a83a5: mov ebx, r10d
    rbx = t13;

    // 0x1809a83a8: shr ebx, 0x12
    rbx = t21;

    // 0x1809a83ab: shr esi, 0x11
    rsi = t22;

    // 0x1809a83b1: adc si, 0
    rsi = t23;

    // 0x1809a83b8: adc bx, dx
    rbx = t24;

    // 0x1809a83bb: sub ebx, esi
    rbx = t25;

    // 0x1809a83bd: shl ebx, 0x12
    rbx = t26;

    // 0x1809a83c0: or ebx, edi
    rbx = t27;

    // 0x1809a83cb: sub edx, ebx
    rdx = t28;

    // 0x1809a83cd: add edx, 0xa609c00b
    rdx = t29;

    // 0x1809a83d7: add edx, ebx
    rdx = t27;

    // 0x1809a83f0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8492;

    // 0x1809a83fa: mov r8, rcx
    r8 = v10068;

    // 0x1809a840a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8960;

    // 0x1809a8412: mov rdx, r15
    rdx = v9705;

    // 0x1809a8418: mov rax, rdx
    rax = v10104;

    // 0x1809a841b: mov r15, rdx
    r15 = v10104;

    // 0x1809a841e: sub rax, rcx
    rax = v10112;

    // 0x1809a8421: add rcx, rdi
    rcx = v10064;

    // 0x1809a8424: imul rax, r12
    rax = v10116;

    // 0x1809a8428: mov r11, qword ptr [rbp - 0x78]
    r11 = v9016;

    // 0x1809a845b: mov r8, qword ptr [rbp - 0x48]
    r8 = v8699;

    // 0x1809a845f: xor r8, rax
    r8 = v10180;

    // 0x1809a8466: mov rcx, r8
    rcx = v10191;

    // 0x1809a846d: mov rsi, r8
    rsi = v10191;

    // 0x1809a8477: add rdi, rdx
    rdi = v10064;

    // 0x1809a847a: sub r15, rdx
    r15 = v10114;

    // 0x1809a8484: mov r8, rsi
    r8 = v10243;

    // 0x1809a8491: mov r14, qword ptr [rbp - 0x28]
    r14 = v9525;

    // 0x1809a8495: mov rsi, r14
    rsi = v10251;

    // 0x1809a8498: xor rsi, rax
    rsi = v10249;

    // 0x1809a849f: mov rcx, rsi
    rcx = v10262;

    // 0x1809a84a6: mov rdx, rsi
    rdx = v10262;

    // 0x1809a84b4: mov r10, r8
    r10 = v10291;

    // 0x1809a84cc: mov r8, r14
    r8 = v10251;

    // 0x1809a84cf: xor r8, rsi
    r8 = v10322;

    // 0x1809a84d6: mov rcx, r8
    rcx = v10333;

    // 0x1809a84dd: mov rax, r8
    rax = v10333;

    // 0x1809a8508: mov rsi, r14
    rsi = v10251;

    // 0x1809a850b: xor rsi, rdx
    rsi = v10389;

    // 0x1809a8512: mov rcx, rsi
    rcx = v10400;

    // 0x1809a8519: mov r9, rsi
    r9 = v10400;

    // 0x1809a853a: imul r15, r12
    r15 = v10228;

    // 0x1809a8563: sub rdx, rsi
    rdx = v10494;

    // 0x1809a8566: imul rdx, r9
    rdx = v10496;

    // 0x1809a857a: mov r9, r14
    r9 = v10251;

    // 0x1809a857d: xor r9, r8
    r9 = v10517;

    // 0x1809a8584: mov rcx, r9
    rcx = v10528;

    // 0x1809a858b: mov r10, r9
    r10 = v10528;

    // 0x1809a85b6: mov r10, r8
    r10 = v10599;

    // 0x1809a85c3: mov r9, r14
    r9 = v10251;

    // 0x1809a85c6: xor r9, r8
    r9 = v10603;

    // 0x1809a85cd: mov rcx, r9
    rcx = v10614;

    // 0x1809a85d4: mov rbx, r9
    rbx = v10614;

    // 0x1809a85fa: add rdx, rsi
    rdx = v10504;

    // 0x1809a85fd: mov rcx, rbx
    rcx = v10674;

    // 0x1809a8614: add r12, rdx
    r12 = v10692;

    // 0x1809a8621: mov r14, qword ptr [rbp - 0x40]
    r14 = v9094;

    // 0x1809a8625: mov rsi, r14
    rsi = v10734;

    // 0x1809a8628: xor rsi, rdx
    rsi = t30;

    // 0x1809a862b: imul rsi, rdx
    rsi = t31;

    // 0x1809a862f: mov rcx, rsi
    rcx = v10745;

    // 0x1809a8632: shr rcx, 0x3c
    rcx = t32;

    // 0x1809a8636: mov r9, rsi
    r9 = v10745;

    // 0x1809a8639: shr r9, 0x20
    r9 = t33;

    // 0x1809a863d: shr r9, cl
    r9 = t34;

    // 0x1809a864a: mov r10, r14
    r10 = v10734;

    // 0x1809a864d: xor r10, r8
    r10 = t35;

    // 0x1809a8650: imul r10, r8
    r10 = t36;

    // 0x1809a8654: mov rcx, r10
    rcx = v10785;

    // 0x1809a8657: shr rcx, 0x3c
    rcx = t37;

    // 0x1809a865b: mov rbx, r10
    rbx = v10785;

    // 0x1809a865e: shr rbx, 0x20
    rbx = t38;

    // 0x1809a8662: shr rbx, cl
    rbx = t39;

    // 0x1809a8665: xor r9, rsi
    r9 = t40;

    // 0x1809a8668: imul r9, rdx
    r9 = t41;

    // 0x1809a866c: xor rbx, r10
    rbx = t42;

    // 0x1809a866f: imul rbx, r8
    rbx = t43;

    // 0x1809a8673: xor rbx, r9
    rbx = t44;

    // 0x1809a8680: xor rsi, rbx
    rsi = t45;

    // 0x1809a868d: mov r8, r14
    r8 = v10734;

    // 0x1809a8690: xor r8, rdx
    r8 = t46;

    // 0x1809a8693: imul r8, rdx
    r8 = t47;

    // 0x1809a8697: mov rcx, r8
    rcx = v10863;

    // 0x1809a869a: shr rcx, 0x3c
    rcx = t48;

    // 0x1809a869e: mov r10, r8
    r10 = v10863;

    // 0x1809a86a1: shr r10, 0x20
    r10 = t49;

    // 0x1809a86a5: shr r10, cl
    r10 = t50;

    // 0x1809a86a8: xor r10, r8
    r10 = t51;

    // 0x1809a86ab: imul r10, rdx
    r10 = t52;

    // 0x1809a86af: xor r10, r9
    r10 = t53;

    // 0x1809a86bc: xor rcx, r10
    rcx = t54;

    // 0x1809a86c2: mov rax, qword ptr [rbp - 0x10]
    rax = v9454;

    // 0x1809a86e1: or rcx, rsi
    rcx = t55;

    // 0x1809a86e4: sete bl
    rbx = t56;

    // 0x1809a86f1: mov r8, r14
    r8 = v10734;

    // 0x1809a86f4: xor r8, rsi
    r8 = t57;

    // 0x1809a86f7: imul r8, rsi
    r8 = t58;

    // 0x1809a86fb: mov rcx, r8
    rcx = v10977;

    // 0x1809a86fe: shr rcx, 0x3c
    rcx = t59;

    // 0x1809a8702: mov r10, r8
    r10 = v10977;

    // 0x1809a8705: shr r10, 0x20
    r10 = t60;

    // 0x1809a8709: shr r10, cl
    r10 = t61;

    // 0x1809a8712: xor r10, r8
    r10 = t62;

    // 0x1809a8715: imul r10, rsi
    r10 = t63;

    // 0x1809a8719: xor r10, r9
    r10 = t64;

    // 0x1809a872b: sete sil
    rsi = t65;

    // 0x1809a872f: mov r10, rsi
    r10 = v11059;

    // 0x1809a873c: mov r8, r14
    r8 = v10734;

    // 0x1809a873f: xor r8, rdi
    r8 = t66;

    // 0x1809a8742: imul r8, rdi
    r8 = t67;

    // 0x1809a8746: mov rcx, r8
    rcx = v11074;

    // 0x1809a8749: shr rcx, 0x3c
    rcx = t68;

    // 0x1809a874d: mov rsi, r8
    rsi = v11074;

    // 0x1809a8750: shr rsi, 0x20
    rsi = t69;

    // 0x1809a8754: shr rsi, cl
    rsi = t70;

    // 0x1809a875d: mov rax, r10
    rax = v11105;

    // 0x1809a8764: xor rsi, r8
    rsi = t71;

    // 0x1809a8767: imul rsi, rdi
    rsi = t72;

    // 0x1809a876b: xor rsi, r9
    rsi = t73;

    // 0x1809a876e: sub rsi, r12
    rsi = t74;

    // 0x1809a8771: sub rsi, rdx
    rsi = v11143;

    // 0x1809a877e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8573;

    // 0x1809a8782: mov r10, rbx
    r10 = v11161;

    // 0x1809a8785: xor r10, r8
    r10 = v11159;

    // 0x1809a878c: mov rcx, r10
    rcx = v11172;

    // 0x1809a8793: mov r9, r10
    r9 = v11172;

    // 0x1809a87a7: add rdi, rsi
    rdi = t75;

    // 0x1809a87bb: mov r8, rbx
    r8 = v11161;

    // 0x1809a87be: mov r14, rbx
    r14 = v11161;

    // 0x1809a87c1: xor r8, rsi
    r8 = v11222;

    // 0x1809a87c8: mov rcx, r8
    rcx = v11235;

    // 0x1809a87cf: mov r10, r8
    r10 = v11235;

    // 0x1809a87fa: mov r9, rbx
    r9 = v11161;

    // 0x1809a87fd: xor r9, rsi
    r9 = v11291;

    // 0x1809a8804: mov rcx, r9
    rcx = v11302;

    // 0x1809a880b: mov rbx, r9
    rbx = v11302;

    // 0x1809a8834: add rsi, r12
    rsi = v10724;

    // 0x1809a8837: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9792;

    // 0x1809a8841: mov rax, r13
    rax = v9782;

    // 0x1809a8863: add rsi, rbx
    rsi = v11395;

    // 0x1809a887a: mov r11, r14
    r11 = v11226;

    // 0x1809a887d: xor r14, r9
    r14 = v11433;

    // 0x1809a8884: mov rcx, r14
    rcx = v11444;

    // 0x1809a888b: mov r15, r14
    r15 = v11444;

    // 0x1809a88c4: mov r14, r11
    r14 = v11435;

    // 0x1809a88c7: xor r14, r8
    r14 = v11519;

    // 0x1809a88ce: mov rcx, r14
    rcx = v11530;

    // 0x1809a88d5: mov r15, r14
    r15 = v11530;

    // 0x1809a88ec: sub r15, rdx
    r15 = v11577;

    // 0x1809a88ef: sub r15, rdi
    r15 = v11585;

    // 0x1809a88f2: sub r15, rbx
    r15 = v11593;

    // 0x1809a8906: add rcx, rsi
    rcx = v11409;

    // 0x1809a8909: mov r11, rcx
    r11 = v11623;

    // 0x1809a891a: mov r8, rax
    r8 = v11376;

    // 0x1809a8920: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9029;

    // 0x1809a8924: sub rdx, rcx
    rdx = t76;

    // 0x1809a8931: add rax, rdx
    rax = t77;

    // 0x1809a8934: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9832;

    // 0x1809a893b: or rbx, qword ptr [rbp - 0x50]
    rbx = v9424;

    // 0x1809a893f: or r9, r13
    r9 = v11403;

    // 0x1809a894f: or rbx, qword ptr [rbp - 0x10]
    rbx = v11684;

    // 0x1809a8953: or rbx, r9
    rbx = v11708;

    // 0x1809a8963: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9853;

    // 0x1809a896a: mov esi, edi
    rsi = t13;

    // 0x1809a896c: shl esi, cl
    rsi = t78;

    // 0x1809a896e: imul rax, rbx
    rax = v11667;

    // 0x1809a8972: add rdx, rax
    rdx = t79;

    // 0x1809a8975: xor esi, edi
    rsi = t80;

    // 0x1809a897a: mov rdi, r8
    rdi = v11646;

    // 0x1809a8983: mov r10d, esi
    r10 = t80;

    // 0x1809a8986: shr r10d, cl
    r10 = t81;

    // 0x1809a8989: xor r10d, esi
    r10 = t82;

    // 0x1809a89b2: mov esi, r10d
    rsi = t82;

    // 0x1809a89b5: shl esi, cl
    rsi = t83;

    // 0x1809a89b7: xor esi, r10d
    rsi = t84;

    // 0x1809a89ba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8455;

    // 0x1809a89c4: rol esi, 3
    rsi = t85;

    // 0x1809a89d5: imul rbx, rsi
    rbx = t86;

    // 0x1809a89e3: imul rdx, rsi
    rdx = t87;

    // 0x1809a89f4: add rsi, rdx
    rsi = t88;

    // 0x1809a89f7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8960;

    // 0x1809a89ff: add rbx, rsi
    rbx = v11914;

    // 0x1809a8a02: sub rdx, rsi
    rdx = v11920;

    // 0x1809a8a05: mov rax, qword ptr [rbp - 0x28]
    rax = v9525;

    // 0x1809a8a09: add rax, rdx
    rax = v11956;

    // 0x1809a8a0c: mov r13, qword ptr [rbp - 0x38]
    r13 = v9042;

    // 0x1809a8a10: add r13, rdx
    r13 = t89;

    // 0x1809a8a13: add rdx, qword ptr [rbp - 0x78]
    rdx = t90;

    // 0x1809a8a17: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10476;

    // 0x1809a8a1b: imul rax, rsi
    rax = v11966;

    // 0x1809a8a1f: add rbx, rax
    rbx = t91;

    // 0x1809a8a22: sub r13, rax
    r13 = t92;

    // 0x1809a8a25: sub rdx, rax
    rdx = t93;

    // 0x1809a8a40: add r8, rax
    r8 = v12028;

    // 0x1809a8a43: imul r8, rsi
    r8 = v12030;

    // 0x1809a8a57: mov r11, qword ptr [rbp - 0xb0]
    r11 = v10645;

    // 0x1809a8a66: sub rax, rcx
    rax = v12042;

    // 0x1809a8a76: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10940;

    // 0x1809a8a7e: sub rax, r15
    rax = v12077;

    // 0x1809a8a8e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11105;

    // 0x1809a8a96: sub rax, r12
    rax = v12101;

    // 0x1809a8aa6: mov rax, rsi
    rax = v12135;

    // 0x1809a8aa9: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9107;

    // 0x1809a8ab0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v9068;

    // 0x1809a8ab7: sub r14, r10
    r14 = t94;

    // 0x1809a8ac6: or r9, rcx
    r9 = v12119;

    // 0x1809a8ac9: mov rax, r13
    rax = v12006;

    // 0x1809a8ad0: add rbx, rax
    rbx = v11998;

    // 0x1809a8ad3: sub rdx, rax
    rdx = v12014;

    // 0x1809a8ad6: sub r13, rax
    r13 = v12006;

    // 0x1809a8add: mov rsi, rdi
    rsi = v12095;

    // 0x1809a8ae0: add rbx, rdx
    rbx = v12189;

    // 0x1809a8ae3: sub r13, rdx
    r13 = v12205;

    // 0x1809a8aea: add r13, rbx
    r13 = v12219;

    // 0x1809a8aed: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8455;

    // 0x1809a8af8: mov rax, qword ptr [rbp - 0x30]
    rax = v9832;

    // 0x1809a8aff: mov r13, qword ptr [rbp - 0xc8]
    r13 = v9055;

    // 0x1809a8b06: sub r13, r10
    r13 = t95;

    // 0x1809a8b0f: or rax, r11
    rax = v12060;

    // 0x1809a8b16: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11830;

    // 0x1809a8b1a: sub rcx, r10
    rcx = t96;

    // 0x1809a8b1d: sub rcx, rax
    rcx = v12301;

    // 0x1809a8b20: mov rdi, rcx
    rdi = v12309;

    // 0x1809a8b2d: add rcx, rdi
    rcx = t97;

    // 0x1809a8b30: sub r13, rax
    r13 = v12271;

    // 0x1809a8b33: add rax, r10
    rax = v12147;

    // 0x1809a8b36: mov rdx, r10
    rdx = v12147;

    // 0x1809a8b3d: add rax, rcx
    rax = v12337;

    // 0x1809a8b40: sub r13, rcx
    r13 = v12329;

    // 0x1809a8b47: add r13, rax
    r13 = v12351;

    // 0x1809a8b4a: mov r10, rbx
    r10 = v12247;

    // 0x1809a8b54: add r14, rdx
    r14 = v12345;

    // 0x1809a8b68: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8573;

    // 0x1809a8b6c: sub rax, rdi
    rax = v12411;

    // 0x1809a8b7d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8960;

    // 0x1809a8b8f: sub rdx, rax
    rdx = v12435;

    // 0x1809a8b92: add rax, rdi
    rax = v12413;

    // 0x1809a8b97: mov r13, qword ptr [rbp - 0xd0]
    r13 = v9081;

    // 0x1809a8b9e: sub r13, rdi
    r13 = v12455;

    // 0x1809a8ba1: imul r13, qword ptr [rbp - 0x60]
    r13 = v12457;

    // 0x1809a8ba6: add r13, rdi
    r13 = v12465;

    // 0x1809a8bba: mov r13, qword ptr [rbp - 0x90]
    r13 = v9003;

    // 0x1809a8bcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10674;

    // 0x1809a8bd3: sub rsi, rdi
    rsi = v12514;

    // 0x1809a8be7: or r11, qword ptr [rbp - 0x20]
    r11 = v10476;

    // 0x1809a8beb: add rcx, rdx
    rcx = v12437;

    // 0x1809a8bee: imul rcx, r11
    rcx = v12551;

    // 0x1809a8bf2: or r9, qword ptr [rbp - 0x18]
    r9 = v10940;

    // 0x1809a8bfd: add rax, rcx
    rax = v12559;

    // 0x1809a8c0d: add rcx, rdx
    rcx = v12578;

    // 0x1809a8c21: add rax, rdi
    rax = v12619;

    // 0x1809a8c24: add rax, rbx
    rax = v12621;

    // 0x1809a8c49: add r8, qword ptr [rbp - 0x28]
    r8 = v12669;

    // 0x1809a8c4d: add r8, r15
    r8 = v12677;

    // 0x1809a8c50: add r8, r12
    r8 = v12685;

    // 0x1809a8c53: add r8, qword ptr [rbp - 0x38]
    r8 = v12693;

    // 0x1809a8c68: mov r12, r10
    r12 = v12379;

    // 0x1809a8c72: pop rbp
    rbp = v8465;

    // 0x1803c1d96: mov rsp, r12
    rsp = v12727;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11766;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12239;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12371;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12392;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7714;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12469;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12600;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v12769;

    // 0x18019f210: mov r8, rcx
    r8 = v12769;

    // 0x18019f213: imul r8, rax
    r8 = t98;

    // 0x18019f217: mov r14, r8
    r14 = v12907;

    // 0x18019f21a: shr r14, 0x20
    r14 = t99;

    // 0x18019f21e: mov rcx, r8
    rcx = v12907;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t100;

    // 0x18019f225: shr r14, cl
    r14 = t101;

    // 0x18019f228: mov rsi, rdx
    rsi = v12771;

    // 0x18019f22b: xor r14, r8
    r14 = t102;

    // 0x18019f22e: imul r14, rax
    r14 = t103;

    // 0x18019f232: xor r14, rdi
    r14 = t104;

    // 0x18019f23f: imul rax, r14
    rax = t105;

    // 0x18019f24a: neg rax
    rax = t106;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t107;

    // 0x18019f266: neg rax
    rax = t108;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t109;

    // 0x18019f282: neg rax
    rax = t110;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t111;

    // 0x18019f2a1: xor r8, rdi
    r8 = t112;

    // 0x18019f2a4: xor r8, rax
    r8 = t113;

    // 0x18019f2b1: imul rax, r14
    rax = t114;

    // 0x18019f2bc: sub r9, rax
    r9 = t115;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee7f = t123;
    *(uint8_t*)0x7fff001fee7e = t124;
    *(uint8_t*)0x7fff001fee7d = t125;
    *(uint8_t*)0x7fff001fee7c = t126;
    *(uint8_t*)0x7fff001fee7b = t127;
    *(uint8_t*)0x7fff001fee7a = t128;
    *(uint8_t*)0x7fff001fee79 = t129;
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
    *(uint8_t*)0x7fff001fee27 = t130;
    *(uint8_t*)0x7fff001fee26 = t131;
    *(uint8_t*)0x7fff001fee25 = t132;
    *(uint8_t*)0x7fff001fee24 = t133;
    *(uint8_t*)0x7fff001fee23 = t134;
    *(uint8_t*)0x7fff001fee22 = t135;
    *(uint8_t*)0x7fff001fee21 = t136;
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
    *(uint8_t*)0x7fff001feebf = t137;
    *(uint8_t*)0x7fff001feebe = t138;
    *(uint8_t*)0x7fff001feebd = t139;
    *(uint8_t*)0x7fff001feebc = t140;
    *(uint8_t*)0x7fff001feebb = t141;
    *(uint8_t*)0x7fff001feeba = t142;
    *(uint8_t*)0x7fff001feeb9 = t143;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t144;
    *(uint8_t*)0x7fff001feec6 = t145;
    *(uint8_t*)0x7fff001feec5 = t146;
    *(uint8_t*)0x7fff001feec4 = t147;
    *(uint8_t*)0x7fff001feec3 = t148;
    *(uint8_t*)0x7fff001feec2 = t149;
    *(uint8_t*)0x7fff001feec1 = t150;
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
    *(uint8_t*)0x7fff001feee7 = t151;
    *(uint8_t*)0x7fff001feee6 = t152;
    *(uint8_t*)0x7fff001feee5 = t153;
    *(uint8_t*)0x7fff001feee4 = t154;
    *(uint8_t*)0x7fff001feee3 = t155;
    *(uint8_t*)0x7fff001feee2 = t156;
    *(uint8_t*)0x7fff001feee1 = t157;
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
    *(uint8_t*)0x7fff001feeff = t158;
    *(uint8_t*)0x7fff001feefe = t159;
    *(uint8_t*)0x7fff001feefd = t160;
    *(uint8_t*)0x7fff001feefc = t161;
    *(uint8_t*)0x7fff001feefb = t162;
    *(uint8_t*)0x7fff001feefa = t163;
    *(uint8_t*)0x7fff001feef9 = t164;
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
    *(uint8_t*)0x7fff001fef0f = t165;
    *(uint8_t*)0x7fff001fef0e = t166;
    *(uint8_t*)0x7fff001fef0d = t167;
    *(uint8_t*)0x7fff001fef0c = t168;
    *(uint8_t*)0x7fff001fef0b = t169;
    *(uint8_t*)0x7fff001fef0a = t170;
    *(uint8_t*)0x7fff001fef09 = t171;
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
    *(uint8_t*)0x7fff001fef37 = t172;
    *(uint8_t*)0x7fff001fef36 = t173;
    *(uint8_t*)0x7fff001fef35 = t174;
    *(uint8_t*)0x7fff001fef34 = t175;
    *(uint8_t*)0x7fff001fef33 = t176;
    *(uint8_t*)0x7fff001fef32 = t177;
    *(uint8_t*)0x7fff001fef31 = t178;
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
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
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
    *(uint8_t*)0x7fff001fef7f = t186;
    *(uint8_t*)0x7fff001fef7e = t187;
    *(uint8_t*)0x7fff001fef7d = t188;
    *(uint8_t*)0x7fff001fef7c = t189;
    *(uint8_t*)0x7fff001fef7b = t190;
    *(uint8_t*)0x7fff001fef7a = t191;
    *(uint8_t*)0x7fff001fef79 = t192;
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
    *(uint8_t*)0x7fff001fefbf = t193;
    *(uint8_t*)0x7fff001fefbe = t194;
    *(uint8_t*)0x7fff001fefbd = t195;
    *(uint8_t*)0x7fff001fefbc = t196;
    *(uint8_t*)0x7fff001fefbb = t197;
    *(uint8_t*)0x7fff001fefba = t198;
    *(uint8_t*)0x7fff001fefb9 = t199;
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

    // 0x180400430: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e6aa53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e6aa64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804b5d6a: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804b5d85: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x1804b5e38: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v2838;

    // 0x1804b5e61: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2953;

    // 0x1804b5eb3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b5ebd: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2828;

    // 0x1804b5edc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8e5f338389e03d57;

    // 0x1804b5eef: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8e5f338389e03d58;

    // 0x1804b5f0c: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1804b5f1a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3200;

    // 0x1804b5f25: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3282;

    // 0x1804b5f31: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t200;
    *(uint8_t*)0x7fff001fecfe = t201;
    *(uint8_t*)0x7fff001fecfd = t202;
    *(uint8_t*)0x7fff001fecfc = t203;
    *(uint8_t*)0x7fff001fecfb = t204;
    *(uint8_t*)0x7fff001fecfa = t205;
    *(uint8_t*)0x7fff001fecf9 = t206;
    *(uint64_t*)0x7fff001fecf8 = v3295;

    // 0x1804b5f3d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t207;
    *(uint8_t*)0x7fff001fed16 = t208;
    *(uint8_t*)0x7fff001fed15 = t209;
    *(uint8_t*)0x7fff001fed14 = t210;
    *(uint8_t*)0x7fff001fed13 = t211;
    *(uint8_t*)0x7fff001fed12 = t212;
    *(uint8_t*)0x7fff001fed11 = t213;
    *(uint64_t*)0x7fff001fed10 = v3308;

    // 0x1804b5f49: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3321;

    // 0x1804b5f55: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t214;
    *(uint8_t*)0x7fff001fed0e = t215;
    *(uint8_t*)0x7fff001fed0d = t216;
    *(uint8_t*)0x7fff001fed0c = t217;
    *(uint8_t*)0x7fff001fed0b = t218;
    *(uint8_t*)0x7fff001fed0a = t219;
    *(uint8_t*)0x7fff001fed09 = t220;
    *(uint64_t*)0x7fff001fed08 = v3334;

    // 0x1804b5f64: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t221;
    *(uint8_t*)0x7fff001fed06 = t222;
    *(uint8_t*)0x7fff001fed05 = t223;
    *(uint8_t*)0x7fff001fed04 = t224;
    *(uint8_t*)0x7fff001fed03 = t225;
    *(uint8_t*)0x7fff001fed02 = t226;
    *(uint8_t*)0x7fff001fed01 = t227;
    *(uint64_t*)0x7fff001fed00 = v3347;

    // 0x1804b5f73: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t228;
    *(uint8_t*)0x7fff001feda6 = t229;
    *(uint8_t*)0x7fff001feda5 = t230;
    *(uint8_t*)0x7fff001feda4 = t231;
    *(uint8_t*)0x7fff001feda3 = t232;
    *(uint8_t*)0x7fff001feda2 = t233;
    *(uint8_t*)0x7fff001feda1 = t234;
    *(uint64_t*)0x7fff001feda0 = v3360;

    // 0x1804b5ff6: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3430;

    // 0x1804b6029: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3479;

    // 0x1804b609b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3690;

    // 0x1804b60a8: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3158;

    // 0x1804b6160: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3918;

    // 0x1804b6175: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3828;

    // 0x1804b618a: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1804b61a5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xfe;
    *(uint8_t*)0x7fff001fed4e = 0x67;
    *(uint8_t*)0x7fff001fed4d = 0x2e;
    *(uint8_t*)0x7fff001fed4c = 0xed;
    *(uint8_t*)0x7fff001fed4b = 0xd2;
    *(uint8_t*)0x7fff001fed4a = 0xf9;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v3873;

    // 0x1804b61b9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4031;

    // 0x1804b61fa: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4109;

    // 0x1804b620f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4150;

    // 0x1804b62d3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4243;

    // 0x1804b62f9: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x9d;
    *(uint8_t*)0x7fff001fed1e = 0x34;
    *(uint8_t*)0x7fff001fed1d = 0xbc;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x71;
    *(uint8_t*)0x7fff001fed19 = 0x18;
    *(uint64_t*)0x7fff001fed18 = v4353;

    // 0x1804b6350: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b636c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4552;

    // 0x1804b639e: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4233;

    // 0x1804b63de: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4684;

    // 0x1804b6429: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b642f: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4793;

    // 0x1804b645e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4848;

    // 0x1804b647c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4881;

    // 0x1804b64c2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4961;

    // 0x1804b6563: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5033;

    // 0x1804b6592: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5202;

    // 0x1804b65ae: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5242;

    // 0x1804b65ba: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xe9;
    *(uint8_t*)0x7fff001fed56 = 0xb7;
    *(uint8_t*)0x7fff001fed55 = 0x13;
    *(uint8_t*)0x7fff001fed54 = 0xf5;
    *(uint8_t*)0x7fff001fed53 = 0xd4;
    *(uint8_t*)0x7fff001fed52 = 0x33;
    *(uint8_t*)0x7fff001fed51 = 0xc8;
    *(uint64_t*)0x7fff001fed50 = v5138;

    // 0x1804b65d6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5300;

    // 0x1804b65e5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5327;

    // 0x1804b662d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5409;

    // 0x1804b668d: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5538;

    // 0x1804b6721: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5726;

    // 0x1804b6765: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5807;

    // 0x1804b67cf: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v5925;

    // 0x1804b68a5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe1dcece3c3bbedb5;

    // 0x1804b68cf: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6236;

    // 0x1804b68dd: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6265;

    // 0x1804b6915: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6337;

    // 0x1804b695f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6419;

    // 0x1804b6a7a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd01a6ef2fe0371d3;

    // 0x1804b6b23: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6790;

    // 0x1804b6b6d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6934;

    // 0x1804b6b7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7093;

    // 0x1804b6be8: mov qword ptr [r10], r14
    *(uint64_t*)0x7fff001fee40 = v7101;

    // 0x1804b6beb: mov qword ptr [r10 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
    *(uint64_t*)0x7fff001fee78 = v7211;

    // 0x1804b6c00: mov qword ptr [r10 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t242;
    *(uint8_t*)0x7fff001feebe = t243;
    *(uint8_t*)0x7fff001feebd = t244;
    *(uint8_t*)0x7fff001feebc = t245;
    *(uint8_t*)0x7fff001feebb = t246;
    *(uint8_t*)0x7fff001feeba = t247;
    *(uint8_t*)0x7fff001feeb9 = t248;
    *(uint64_t*)0x7fff001feeb8 = v7257;

    // 0x1804b6c54: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t249;
    *(uint8_t*)0x7fff001feda6 = t250;
    *(uint8_t*)0x7fff001feda5 = t251;
    *(uint8_t*)0x7fff001feda4 = t252;
    *(uint8_t*)0x7fff001feda3 = t253;
    *(uint8_t*)0x7fff001feda2 = t254;
    *(uint8_t*)0x7fff001feda1 = t255;
    *(uint64_t*)0x7fff001feda0 = v7343;

    // 0x1804b6c8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffff00000002;

    // 0x1804b6c93: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t256;
    *(uint8_t*)0x7fff001feec6 = t257;
    *(uint8_t*)0x7fff001feec5 = t258;
    *(uint8_t*)0x7fff001feec4 = t259;
    *(uint8_t*)0x7fff001feec3 = t260;
    *(uint8_t*)0x7fff001feec2 = t261;
    *(uint8_t*)0x7fff001feec1 = t262;
    *(uint64_t*)0x7fff001feec0 = v7319;

    // 0x1804b6c9a: cmp rcx, rbx
    *(bytes<0>*)<sym> = v7375;

    // 0x1804b6d62: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b6d6b: cmp r13, rcx
    *(bytes<0>*)<sym> = v7667;

    // 0x1804b6d78: mov qword ptr [r10 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
    *(uint64_t*)0x7fff001fef08 = v7714;

    // 0x1804b6dbe: mov qword ptr [r10 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7840;

    // 0x1804b6f77: mov qword ptr [rdi + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8295;

    // 0x1804b6fab: mov qword ptr [rdi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8364;

    // 0x1809a7f11: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v8465;

    // 0x1809a7f24: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8492;

    // 0x1809a7f47: cmp r13, rax
    *(bytes<0>*)<sym> = 0x720f59518fba8b8f;

    // 0x1809a7f4a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1809a7f5a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x720f59518fba8b90;

    // 0x1809a7f5d: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x96;
    *(uint8_t*)0x7fff001fedc6 = 0x55;
    *(uint8_t*)0x7fff001fedc5 = 0x9f;
    *(uint8_t*)0x7fff001fedc4 = 0x22;
    *(uint8_t*)0x7fff001fedc3 = 0xd6;
    *(uint8_t*)0x7fff001fedc2 = 0x68;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v8505;

    // 0x1809a7f67: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8558;

    // 0x1809a7fa5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8573;

    // 0x1809a802a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8699;

    // 0x1809a8065: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v8755;

    // 0x1809a80b7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2d39fc8397b675c9;

    // 0x1809a80c4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8960;

    // 0x1809a80db: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v8984;

    // 0x1809a80e6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0xfa;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint8_t*)0x7fff001feda3 = 0x43;
    *(uint8_t*)0x7fff001feda2 = 0xc3;
    *(uint8_t*)0x7fff001feda1 = 0x42;
    *(uint64_t*)0x7fff001feda0 = v9003;

    // 0x1809a80f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t277;
    *(uint8_t*)0x7fff001fedbe = t278;
    *(uint8_t*)0x7fff001fedbd = t279;
    *(uint8_t*)0x7fff001fedbc = t280;
    *(uint8_t*)0x7fff001fedbb = t281;
    *(uint8_t*)0x7fff001fedba = t282;
    *(uint8_t*)0x7fff001fedb9 = t283;
    *(uint64_t*)0x7fff001fedb8 = v9016;

    // 0x1809a80fb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t284;
    *(uint8_t*)0x7fff001fedd6 = t285;
    *(uint8_t*)0x7fff001fedd5 = t286;
    *(uint8_t*)0x7fff001fedd4 = t287;
    *(uint8_t*)0x7fff001fedd3 = t288;
    *(uint8_t*)0x7fff001fedd2 = t289;
    *(uint8_t*)0x7fff001fedd1 = t290;
    *(uint64_t*)0x7fff001fedd0 = v9029;

    // 0x1809a8104: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v9042;

    // 0x1809a8110: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t298;
    *(uint8_t*)0x7fff001fed6e = t299;
    *(uint8_t*)0x7fff001fed6d = t300;
    *(uint8_t*)0x7fff001fed6c = t301;
    *(uint8_t*)0x7fff001fed6b = t302;
    *(uint8_t*)0x7fff001fed6a = t303;
    *(uint8_t*)0x7fff001fed69 = t304;
    *(uint64_t*)0x7fff001fed68 = v9055;

    // 0x1809a811f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t305;
    *(uint8_t*)0x7fff001fed76 = t306;
    *(uint8_t*)0x7fff001fed75 = t307;
    *(uint8_t*)0x7fff001fed74 = t308;
    *(uint8_t*)0x7fff001fed73 = t309;
    *(uint8_t*)0x7fff001fed72 = t310;
    *(uint8_t*)0x7fff001fed71 = t311;
    *(uint64_t*)0x7fff001fed70 = v9068;

    // 0x1809a812e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t312;
    *(uint8_t*)0x7fff001fed66 = t313;
    *(uint8_t*)0x7fff001fed65 = t314;
    *(uint8_t*)0x7fff001fed64 = t315;
    *(uint8_t*)0x7fff001fed63 = t316;
    *(uint8_t*)0x7fff001fed62 = t317;
    *(uint8_t*)0x7fff001fed61 = t318;
    *(uint64_t*)0x7fff001fed60 = v9081;

    // 0x1809a813d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v9094;

    // 0x1809a8149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe4;
    *(uint8_t*)0x7fff001fed7e = 0x59;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x4c;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0xd5;
    *(uint64_t*)0x7fff001fed78 = v9107;

    // 0x1809a8176: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1809a8194: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v8455;

    // 0x1809a81a3: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xff31f68d;

    // 0x1809a81cb: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xff4247de;

    // 0x1809a81d3: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0xbdb822;

    // 0x1809a8246: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe878c5009f96f42d;

    // 0x1809a824c: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v9424;

    // 0x1809a825c: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe878c5009f96f42e;

    // 0x1809a8262: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9454;

    // 0x1809a82a5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9525;

    // 0x1809a82af: cmp dword ptr [rbp - 0x30], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a82cd: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a82d6: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a8347: cmp r13, r8
    *(bytes<0>*)<sym> = 0xcb86adb38aa98698;

    // 0x1809a8351: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9792;

    // 0x1809a8367: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9832;

    // 0x1809a836e: imul r10d, dword ptr [rbp - 0x38], 0x67ed8559
    *(bytes<0>*)<sym> = t326;

    // 0x1809a8378: and esi, r10d
    *(bytes<0>*)<sym> = t327;

    // 0x1809a837b: lea ebx, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t328;

    // 0x1809a837e: lea edi, [rdx + r10]
    *(bytes<0>*)<sym> = t329;

    // 0x1809a8385: sub edi, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x1809a838f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t331;
    *(uint8_t*)0x7fff001fed8e = t332;
    *(uint8_t*)0x7fff001fed8d = t333;
    *(uint8_t*)0x7fff001fed8c = t334;
    *(uint8_t*)0x7fff001fed8b = t335;
    *(uint8_t*)0x7fff001fed8a = t336;
    *(uint8_t*)0x7fff001fed89 = t337;
    *(uint64_t*)0x7fff001fed88 = v9853;

    // 0x1809a8396: and r9d, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x1809a8399: and r8d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x1809a839c: and edi, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x1809a83a8: shr ebx, 0x12
    *(bytes<0>*)<sym> = t341;

    // 0x1809a83ab: shr esi, 0x11
    *(bytes<0>*)<sym> = t342;

    // 0x1809a83ae: cmp r8d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x1809a83b5: cmp r8d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x1809a83bb: sub ebx, esi
    *(bytes<0>*)<sym> = t345;

    // 0x1809a83bd: shl ebx, 0x12
    *(bytes<0>*)<sym> = t346;

    // 0x1809a83c0: or ebx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1809a83cb: sub edx, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x1809a83cd: add edx, 0xa609c00b
    *(bytes<0>*)<sym> = t349;

    // 0x1809a83d9: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint32_t*)0x7fff001fed98 = v10001;

    // 0x1809a842c: mov qword ptr [rax + rcx], r11
    *(uint8_t*)0x7fff001fed9f = t353;
    *(uint8_t*)0x7fff001fed9e = t354;
    *(uint8_t*)0x7fff001fed9d = t355;
    *(uint8_t*)0x7fff001fed9c = t356;
    *(uint8_t*)0x7fff001fed9b = t357;
    *(uint8_t*)0x7fff001fed9a = t358;
    *(uint8_t*)0x7fff001fed99 = t359;
    *(uint64_t*)0x7fff001fed98 = v10136;

    // 0x1809a84b7: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x7;
    *(uint8_t*)0x7fff001fedde = 0xc6;
    *(uint8_t*)0x7fff001feddd = 0xa0;
    *(uint8_t*)0x7fff001feddc = 0x57;
    *(uint8_t*)0x7fff001feddb = 0x16;
    *(uint8_t*)0x7fff001fedda = 0xde;
    *(uint8_t*)0x7fff001fedd9 = 0xa9;
    *(uint64_t*)0x7fff001fedd8 = v10291;

    // 0x1809a8555: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10476;

    // 0x1809a85af: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x246311973c00d461;

    // 0x1809a85e5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10645;

    // 0x1809a85f6: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x6e;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x66;
    *(uint8_t*)0x7fff001fedeb = 0xdb;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0xd1;
    *(uint64_t*)0x7fff001fede8 = v10674;

    // 0x1809a86d9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10940;

    // 0x1809a870c: mov qword ptr [r15 + rdi], r11
    *(uint8_t*)0x7fff001fed9f = t353;
    *(uint8_t*)0x7fff001fed9e = t354;
    *(uint8_t*)0x7fff001fed9d = t355;
    *(uint8_t*)0x7fff001fed9c = t356;
    *(uint8_t*)0x7fff001fed9b = t357;
    *(uint8_t*)0x7fff001fed9a = t358;
    *(uint8_t*)0x7fff001fed99 = t359;
    *(uint64_t*)0x7fff001fed98 = v10136;

    // 0x1809a8728: cmp r10, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x1809a8760: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11105;

    // 0x1809a88ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x64c59930f727b8e9;

    // 0x1809a890c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xbb;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0x9b;
    *(uint8_t*)0x7fff001fedf4 = 0x14;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0x89;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v11623;

    // 0x1809a8956: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11715;

    // 0x1809a896c: shl esi, cl
    *(bytes<0>*)<sym> = t361;

    // 0x1809a8975: xor esi, edi
    *(bytes<0>*)<sym> = t362;

    // 0x1809a8986: shr r10d, cl
    *(bytes<0>*)<sym> = t363;

    // 0x1809a8989: xor r10d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x1809a89a6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x4a;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0xe3;
    *(uint8_t*)0x7fff001fede4 = 0x80;
    *(uint8_t*)0x7fff001fede3 = 0x3;
    *(uint8_t*)0x7fff001fede2 = 0xa4;
    *(uint8_t*)0x7fff001fede1 = 0xb1;
    *(uint64_t*)0x7fff001fede0 = v11830;

    // 0x1809a89b5: shl esi, cl
    *(bytes<0>*)<sym> = t365;

    // 0x1809a89b7: xor esi, r10d
    *(bytes<0>*)<sym> = t366;

    // 0x1809a89c1: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0x9b;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x98;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v11631;

    // 0x1809a89c7: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t367;
    *(uint8_t*)0x7fff001fee7e = t368;
    *(uint8_t*)0x7fff001fee7d = t369;
    *(uint8_t*)0x7fff001fee7c = t370;
    *(uint8_t*)0x7fff001fee7b = t371;
    *(uint8_t*)0x7fff001fee7a = t372;
    *(uint8_t*)0x7fff001fee79 = t373;
    *(uint64_t*)0x7fff001fee78 = v11766;

    // 0x1809a8a62: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12062;

    // 0x1809a8ac2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12161;

    // 0x1809a8af4: mov qword ptr [rbx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t374;
    *(uint8_t*)0x7fff001feebe = t375;
    *(uint8_t*)0x7fff001feebd = t376;
    *(uint8_t*)0x7fff001feebc = t377;
    *(uint8_t*)0x7fff001feebb = t378;
    *(uint8_t*)0x7fff001feeba = t379;
    *(uint8_t*)0x7fff001feeb9 = t380;
    *(uint64_t*)0x7fff001feeb8 = v12239;

    // 0x1809a8b4d: mov qword ptr [rbx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t381;
    *(uint8_t*)0x7fff001feec6 = t382;
    *(uint8_t*)0x7fff001feec5 = t383;
    *(uint8_t*)0x7fff001feec4 = t384;
    *(uint8_t*)0x7fff001feec3 = t385;
    *(uint8_t*)0x7fff001feec2 = t386;
    *(uint8_t*)0x7fff001feec1 = t387;
    *(uint64_t*)0x7fff001feec0 = v12371;

    // 0x1809a8b57: mov qword ptr [rbx + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t388;
    *(uint8_t*)0x7fff001feee6 = t389;
    *(uint8_t*)0x7fff001feee5 = t390;
    *(uint8_t*)0x7fff001feee4 = t391;
    *(uint8_t*)0x7fff001feee3 = t392;
    *(uint8_t*)0x7fff001feee2 = t393;
    *(uint8_t*)0x7fff001feee1 = t394;
    *(uint64_t*)0x7fff001feee0 = v12392;

    // 0x1809a8ba9: mov qword ptr [rbx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v12469;

    // 0x1809a8c10: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12600;

    // 0x1809a8c27: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12629;

    // 0x1809a8c3b: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12650;

    // 0x1803c1d99: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1d9e;

    // 0x1803c1da6: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1dab;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t402;
    *(uint8_t*)0x7fff001feff6 = t403;
    *(uint8_t*)0x7fff001feff5 = t404;
    *(uint8_t*)0x7fff001feff4 = t405;
    *(uint8_t*)0x7fff001feff3 = t406;
    *(uint8_t*)0x7fff001feff2 = t407;
    *(uint8_t*)0x7fff001feff1 = t408;
    *(uint64_t*)0x7fff001feff0 = v12781;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t409;
    *(uint8_t*)0x7fff001fefee = t410;
    *(uint8_t*)0x7fff001fefed = t411;
    *(uint8_t*)0x7fff001fefec = t412;
    *(uint8_t*)0x7fff001fefeb = t413;
    *(uint8_t*)0x7fff001fefea = t414;
    *(uint8_t*)0x7fff001fefe9 = t415;
    *(uint64_t*)0x7fff001fefe8 = v12797;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t416;
    *(uint8_t*)0x7fff001fefe6 = t417;
    *(uint8_t*)0x7fff001fefe5 = t418;
    *(uint8_t*)0x7fff001fefe4 = t419;
    *(uint8_t*)0x7fff001fefe3 = t420;
    *(uint8_t*)0x7fff001fefe2 = t421;
    *(uint8_t*)0x7fff001fefe1 = t422;
    *(uint64_t*)0x7fff001fefe0 = v12755;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t423;
    *(uint8_t*)0x7fff001fefde = t424;
    *(uint8_t*)0x7fff001fefdd = t425;
    *(uint8_t*)0x7fff001fefdc = t426;
    *(uint8_t*)0x7fff001fefdb = t427;
    *(uint8_t*)0x7fff001fefda = t428;
    *(uint8_t*)0x7fff001fefd9 = t429;
    *(uint64_t*)0x7fff001fefd8 = v12811;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t430;
    *(uint8_t*)0x7fff001fefd6 = t431;
    *(uint8_t*)0x7fff001fefd5 = t432;
    *(uint8_t*)0x7fff001fefd4 = t433;
    *(uint8_t*)0x7fff001fefd3 = t434;
    *(uint8_t*)0x7fff001fefd2 = t435;
    *(uint8_t*)0x7fff001fefd1 = t436;
    *(uint64_t*)0x7fff001fefd0 = v12789;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;
```
