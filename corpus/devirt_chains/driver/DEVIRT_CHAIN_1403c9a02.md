# Devirtualized pseudocode — chain driver_1403c9a02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9a02` |
| seed | `0xcdfa9715ef17781` |
| insns_emulated | `3793` |
| expected_insns | `1295` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1308` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1198 |
| raw mem_writes | 6322 |
| stmts after lifting | 2732 |
| constant-only writes before fold | 1380 |
| constant-only writes after fold  | 1380 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x130a
```

## CSE common sub-expressions

```
    t1 = (v4219 & v4570)
    t2 = (v4572 >> 0x18)
    t3 = (v4628 & v4570)
    t4 = (v4751 & v4780)
    t5 = (v4732 >> 0x29)
    t6 = (v4837 >> 0x30)
    t7 = (v4944 >> 0x28)
    t8 = zext<?>(v4975)
    t9 = (v4753 & v4992)
   t10 = (v5009 << 0x29)
   t11 = (v5017 | v4994)
   t12 = (v5024 - v5054)
   t13 = (v5072 + v5064)
   t14 = (v5093 - v5103)
   t15 = (v5115 + v5107)
   t16 = (v5103 + v5054)
   t17 = (v5133 + v5125)
   t18 = (v5757 ^ v5753)
   t19 = (v5759 * v5753)
   t20 = (v5770 >> 0x3c)
   t21 = (v5779 >> 0x20)
   t22 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t23 = (v5788 ^ v5766)
   t24 = (v5804 ^ v5802)
   t25 = (v5806 * v5802)
   t26 = (v5817 >> 0x3c)
   t27 = (v5826 >> 0x20)
   t28 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
   t29 = (v5795 * v5753)
   t30 = (v5835 ^ v5813)
   t31 = (v5846 * v5802)
   t32 = (v5842 ^ v5853)
   t33 = (v5866 ^ v5864)
   t34 = (v5868 * v5864)
   t35 = (v5879 >> 0x3c)
   t36 = (v5888 >> 0x20)
   t37 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
   t38 = (v5904 ^ v5857)
   t39 = (v5897 ^ v5875)
   t40 = (v5913 * v5864)
   t41 = (v5920 ^ v5853)
   t42 = (v5931 ^ v5924)
   t43 = (v5933 | v5906)
   t44 = (v5949 ^ v5947)
   t45 = (v5953 * v5947)
   t46 = (v5964 >> 0x3c)
   t47 = (v5973 >> 0x20)
   t48 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
   t49 = (v5982 ^ v5960)
   t50 = (v5989 * v5947)
   t51 = (v5996 ^ v5853)
   t52 = (v6007 ^ v6000)
   t53 = (v6009 | v5940)
   t54 = concat(0x0, ((v6059 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6065)
   t56 = (v6088 ^ v6086)
   t57 = (v6090 * v6086)
   t58 = (v6101 >> 0x3c)
   t59 = (v6110 >> 0x20)
   t60 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
   t61 = (v6119 ^ v6097)
   t62 = (v6126 * v6086)
   t63 = (v6133 ^ v5853)
   t64 = (v6155 - v5745)
   t65 = (v6157 - v6050)
   t66 = (v6173 + v6165)
   t67 = (v6175 * v6073)
   t68 = (v6209 + v6205)
   t69 = (v6219 - v6211)
   t70 = (v6254 - v6246)
   t71 = (v6272 + v6205)
   t72 = (v6296 + v6288)
   t73 = zext<?>(v6344)
   t74 = zext<?>(v6347)
   t75 = zext<?>(v6355)
   t76 = zext<?>(v6366)
   t77 = zext<?>(v6371)
   t78 = zext<?>(v6379)
   t79 = zext<?>(v6388)
   t80 = zext<?>(v6397)
   t81 = zext<?>(v6406)
   t82 = (v6414 >> 0x19)
   t83 = (v6434 >> 0x18)
   t84 = zext<?>(v6456)
   t85 = zext<?>(v6459)
   t86 = concat(0x0, ((v6476 == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, (((~(v6493) & ~(v6497)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6501)
   t89 = zext<?>(v6506)
   t90 = zext<?>(v6511)
   t91 = zext<?>(v6520)
   t92 = (v6521 << 0x19)
   t93 = (v6407 | v6531)
   t94 = zext<?>(v6545)
   t95 = zext<?>(v6553)
   t96 = (v6561 >> 0x32)
   t97 = (v6581 >> 0x31)
   t98 = zext<?>(v6590)
   t99 = zext<?>(v6593)
  t100 = concat(0x0, ((v6610 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, ((v6630 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6634)
  t103 = zext<?>(v6642)
  t104 = zext<?>(v6650)
  t105 = zext<?>(v6659)
  t106 = concat(0x0, ((v6680 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v6684)
  t108 = concat(0x0, (((~(v6701) & ~(v6705)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6709)
  t110 = zext<?>(v6717)
  t111 = zext<?>(v6726)
  t112 = zext<?>(v6735)
  t113 = zext<?>(v6744)
  t114 = (v6745 << 0x32)
  t115 = (v6538 & v6760)
  t116 = (v6762 | v6753)
  t117 = (v6776 * v6778)
  t118 = (v6780 - v6769)
  t119 = (v6792 + v6769)
  t120 = (v6821 & 0xffffffffffff0000)
  t121 = (v6825 - v6796)
  t122 = (v6834 + v6832)
  t123 = zext<?>(v6852)
  t124 = zext<?>(v6855)
  t125 = zext<?>(v6863)
  t126 = zext<?>(v6866)
  t127 = zext<?>(v6877)
  t128 = (v6850 >> 0x18)
  t129 = zext<?>(v6897)
  t130 = -(v6796)
  t131 = (v6842 - v6959)
  t132 = (v6796 + v6959)
  t133 = (v6975 + v6971)
  t134 = (v6985 - v6796)
  t135 = (v6987 - v6959)
  t136 = (v6995 - v6971)
  t137 = (v7003 * v6066)
  t138 = (v6977 + v7011)
  t139 = zext<?>(v7034)
  t140 = zext<?>(v7039)
  t141 = zext<?>(v7047)
  t142 = zext<?>(v7055)
  t143 = (v7063 >> 0x19)
  t144 = zext<?>(v7072)
  t145 = zext<?>(v7075)
  t146 = zext<?>(v7083)
  t147 = concat(0x0, (((~(v7101) & ~(v7105)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7126)
  t150 = zext<?>(v7137)
  t151 = zext<?>(v7145)
  t152 = zext<?>(v7154)
  t153 = zext<?>(v7163)
  t154 = (v7155 << 0x19)
  t155 = (v7056 | v7178)
  t156 = (v7203 >> 0x31)
  t157 = zext<?>(v7212)
  t158 = (v7220 >> 0x32)
  t159 = concat(0x0, (((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7265)
  t161 = concat(0x0, ((v7286 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7290)
  t163 = zext<?>(v7298)
  t164 = concat(0x0, (((~(v7315) & ~(v7319)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7323)
  t166 = zext<?>(v7332)
  t167 = concat(0x0, ((v7353 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7357)
  t169 = zext<?>(v7365)
  t170 = zext<?>(v7373)
  t171 = zext<?>(v7382)
  t172 = zext<?>(v7391)
  t173 = zext<?>(v7400)
  t174 = (v7409 & v7411)
  t175 = (v7401 << 0x32)
  t176 = (v7413 | v7420)
  t177 = (v7445 * v4115)
  t178 = (v7427 - v6796)
  t179 = (v7447 - v6796)
  t180 = (v7451 - v6959)
  t181 = (v7459 - v6959)
  t182 = (v7467 - v6971)
  t183 = (v7475 - v6971)
  t184 = (v7483 - v7011)
  t185 = (v7491 - v7011)
  t186 = (v7562 - v7564)
  t187 = (v7592 | v7574)
  t188 = concat(extract<63:8>(v7374), 0x10)
  t189 = zext<?>(v7616)
  t190 = concat(extract<63:8>(v7523), 0x0)
  t191 = concat(extract<63:8>(v7617), 0x10)
  t192 = (v7684 * v7566)
  t193 = (v7691 + v7564)
  t194 = zext<?>(v7781)
  t195 = concat(extract<63:8>(v7782), 0x11)
  t196 = (v7865 * v7861)
  t197 = (v7873 * v7861)
  t198 = zext<?>(v7885)
  t199 = zext<?>(v7893)
  t200 = (v7871 + v7859)
  t201 = zext<?>(v7971)
  t202 = zext<?>(v7974)
  t203 = zext<?>(v7982)
  t204 = (v7997 >> 0x16)
  t205 = zext<?>(v8008)
  t206 = zext<?>(v8011)
  t207 = zext<?>(v8028)
  t208 = zext<?>(v8031)
  t209 = concat(0x0, (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v8083)
  t211 = zext<?>(v8099)
  t212 = zext<?>(v8108)
  t213 = (v8100 << 0x16)
  t214 = (v8130 >> 0x2c)
  t215 = zext<?>(v8159)
  t216 = concat(0x0, (((~(v8255) & ~(v8259)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v8328)
  t218 = zext<?>(v8337)
  t219 = concat(0x0, ((v8358 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8362)
  t221 = zext<?>(v8370)
  t222 = zext<?>(v8378)
  t223 = zext<?>(v8389)
  t224 = zext<?>(v8406)
  t225 = (v8417 & v8123)
  t226 = (v8426 - v4180)
  t227 = (v8428 + v8419)
  t228 = (v8415 << 0x2c)
  t229 = (v8436 + v8444)
  t230 = (v8465 + v8461)
  t231 = (v7875 - v8461)
  t232 = (v8475 * v7653)
  t233 = (v8483 + v8467)
  t234 = (v8677 * v8679)
  t235 = -(v8761)
  t236 = (v8789 * v8791)
  t237 = (v8765 + v8793)
  t238 = (v8781 - v8793)
  t239 = (v8773 - v8793)
  t240 = (v8866 - v8705)
  t241 = (v8874 * v7594)
  t242 = (v8895 - v8705)
  t243 = (v8903 - v8882)
  t244 = (v8919 + v8911)
  t245 = (v8705 + v8669)
  t246 = (v8929 + v8882)
  t247 = (v8945 + v8937)
  t248 = (v8980 - v8982)
  t249 = (v8992 + v8982)
  t250 = (v9047 | v8791)
  t251 = (v9054 | v8663)
  t252 = (v9090 * v9035)
  t253 = (v9134 + v4234)
  t254 = (v9136 + v9130)
  t255 = (v9161 * v9144)
  t256 = (v9203 - v9201)
  t257 = (v9213 + v9205)
  t258 = (v9215 * v9061)
  t259 = (v9307 * v9267)
  t260 = (v9267 | v9291)
  t261 = (v9333 * v9335)
  t262 = (v9326 * v9343)
  t263 = (v9363 - v9355)
  t264 = (v9337 - v9355)
  t265 = (v9269 + v9201)
  t266 = (v9436 - v9428)
  t267 = (v9428 + v4102)
  t268 = (v9454 + v9446)
  t269 = (v9297 - v9315)
  t270 = (v9501 + v9493)
  t271 = (v9523 + v9515)
  t272 = (v9561 + v9315)
  t273 = (v9585 + v6323)
  t274 = (v9601 + v9593)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v4115)
  t360 = extract<55:48>(v4115)
  t361 = extract<47:40>(v4115)
  t362 = extract<39:32>(v4115)
  t363 = extract<31:24>(v4115)
  t364 = extract<23:16>(v4115)
  t365 = extract<15:8>(v4115)
  t366 = extract<63:56>(v4128)
  t367 = extract<55:48>(v4128)
  t368 = extract<47:40>(v4128)
  t369 = extract<39:32>(v4128)
  t370 = extract<31:24>(v4128)
  t371 = extract<23:16>(v4128)
  t372 = extract<15:8>(v4128)
  t373 = extract<63:56>(v4154)
  t374 = extract<55:48>(v4154)
  t375 = extract<47:40>(v4154)
  t376 = extract<39:32>(v4154)
  t377 = extract<31:24>(v4154)
  t378 = extract<23:16>(v4154)
  t379 = extract<15:8>(v4154)
  t380 = extract<63:56>(v4167)
  t381 = extract<55:48>(v4167)
  t382 = extract<47:40>(v4167)
  t383 = extract<39:32>(v4167)
  t384 = extract<31:24>(v4167)
  t385 = extract<23:16>(v4167)
  t386 = extract<15:8>(v4167)
  t387 = extract<63:56>(v4180)
  t388 = extract<55:48>(v4180)
  t389 = extract<47:40>(v4180)
  t390 = extract<39:32>(v4180)
  t391 = extract<31:24>(v4180)
  t392 = extract<23:16>(v4180)
  t393 = extract<15:8>(v4180)
  t394 = extract<63:56>(v4193)
  t395 = extract<55:48>(v4193)
  t396 = extract<47:40>(v4193)
  t397 = extract<39:32>(v4193)
  t398 = extract<31:24>(v4193)
  t399 = extract<23:16>(v4193)
  t400 = extract<15:8>(v4193)
  t401 = extract<63:56>(v4206)
  t402 = extract<55:48>(v4206)
  t403 = extract<47:40>(v4206)
  t404 = extract<39:32>(v4206)
  t405 = extract<31:24>(v4206)
  t406 = extract<23:16>(v4206)
  t407 = extract<15:8>(v4206)
  t408 = extract<63:56>(v4221)
  t409 = extract<55:48>(v4221)
  t410 = extract<47:40>(v4221)
  t411 = extract<39:32>(v4221)
  t412 = extract<31:24>(v4221)
  t413 = extract<23:16>(v4221)
  t414 = extract<15:8>(v4221)
  t415 = extract<63:56>(v4234)
  t416 = extract<55:48>(v4234)
  t417 = extract<47:40>(v4234)
  t418 = extract<39:32>(v4234)
  t419 = extract<31:24>(v4234)
  t420 = extract<23:16>(v4234)
  t421 = extract<15:8>(v4234)
  t422 = extract<63:56>(v4247)
  t423 = extract<55:48>(v4247)
  t424 = extract<47:40>(v4247)
  t425 = extract<39:32>(v4247)
  t426 = extract<31:24>(v4247)
  t427 = extract<23:16>(v4247)
  t428 = extract<15:8>(v4247)
  t429 = extract<63:56>(v4219)
  t430 = extract<55:48>(v4219)
  t431 = extract<47:40>(v4219)
  t432 = extract<39:32>(v4219)
  t433 = extract<31:24>(v4219)
  t434 = extract<23:16>(v4219)
  t435 = extract<15:8>(v4219)
  t436 = (extract<31:0>(v4807) + zext<?>(v4969))
  t437 = extract<63:56>(v5024)
  t438 = extract<55:48>(v5024)
  t439 = extract<47:40>(v5024)
  t440 = extract<39:32>(v5024)
  t441 = extract<31:24>(v5024)
  t442 = extract<23:16>(v5024)
  t443 = extract<15:8>(v5024)
  t444 = extract<63:56>(v5149)
  t445 = extract<55:48>(v5149)
  t446 = extract<47:40>(v5149)
  t447 = extract<39:32>(v5149)
  t448 = extract<31:24>(v5149)
  t449 = extract<23:16>(v5149)
  t450 = extract<15:8>(v5149)
  t451 = (extract<31:0>(v6063) & 0x1)
  t452 = extract<63:56>(v6066)
  t453 = extract<55:48>(v6066)
  t454 = extract<47:40>(v6066)
  t455 = extract<39:32>(v6066)
  t456 = extract<31:24>(v6065)
  t457 = extract<23:16>(v6065)
  t458 = extract<15:8>(v6065)
  t459 = extract<63:56>(v6137)
  t460 = extract<55:48>(v6137)
  t461 = extract<47:40>(v6137)
  t462 = extract<39:32>(v6137)
  t463 = extract<31:24>(v6137)
  t464 = extract<23:16>(v6137)
  t465 = extract<15:8>(v6137)
  t466 = extract<63:56>(v6323)
  t467 = extract<55:48>(v6323)
  t468 = extract<47:40>(v6323)
  t469 = extract<39:32>(v6323)
  t470 = extract<31:24>(v6323)
  t471 = extract<23:16>(v6323)
  t472 = extract<15:8>(v6323)
  t473 = extract<31:0>(v6342)
  t474 = (v6344 & 0x101ac5)
  t475 = (v6347 + v6347)
  t476 = extract<31:0>((v6342 + v6364))
  t477 = (v6366 & 0x1ffffff)
  t478 = -(v6355)
  t479 = (v6379 + extract<31:0>(v6342))
  t480 = (v6388 + 0x1101ac5)
  t481 = (v6397 & 0x1ffffff)
  t482 = extract<63:56>(v6416)
  t483 = extract<55:48>(v6416)
  t484 = extract<47:40>(v6416)
  t485 = extract<39:32>(v6416)
  t486 = extract<31:24>(v6416)
  t487 = extract<23:16>(v6416)
  t488 = extract<15:8>(v6416)
  t489 = extract<63:56>(v6438)
  t490 = extract<55:48>(v6438)
  t491 = extract<47:40>(v6438)
  t492 = extract<39:32>(v6438)
  t493 = extract<31:24>(v6438)
  t494 = extract<23:16>(v6438)
  t495 = extract<15:8>(v6438)
  t496 = extract<31:0>(v6438)
  t497 = (v6456 & 0x1825b59)
  t498 = (v6371 - 0x1101ac5)
  t499 = (v6406 - v6371)
  t500 = extract<31:0>((v6482 + v6416))
  t501 = extract<31:0>((v6502 + v6504))
  t502 = (v6506 - v6459)
  t503 = (v6511 - extract<31:0>(v6499))
  t504 = (v6506 & 0x1ffffff)
  t505 = (v6520 & 0x1ffffff)
  t506 = extract<63:56>(v6563)
  t507 = extract<55:48>(v6563)
  t508 = extract<47:40>(v6563)
  t509 = extract<39:32>(v6563)
  t510 = extract<31:24>(v6563)
  t511 = extract<23:16>(v6563)
  t512 = extract<15:8>(v6563)
  t513 = extract<31:0>(v6583)
  t514 = (v6590 & 0x16dd)
  t515 = (v6545 - 0x1c12dac)
  t516 = (v6501 & 0x1ffffff)
  t517 = (extract<31:0>(v6632) & extract<31:0>(v6482))
  t518 = (v6634 | extract<31:0>(v6616))
  t519 = (v6459 + extract<31:0>(v6499))
  t520 = -(v6650)
  t521 = (v6659 & 0x1ffffff)
  t522 = (extract<31:0>(v6682) & extract<31:0>(v6499))
  t523 = (v6553 - v6545)
  t524 = (extract<31:0>(v6707) | v6684)
  t525 = (v6709 + v6593)
  t526 = (v6642 + extract<31:0>(v6563))
  t527 = (v6726 - v6717)
  t528 = (v6735 + 0x2b6e)
  t529 = extract<31:0>(v6850)
  t530 = (v6852 & extract<31:0>(v6436))
  t531 = extract<31:0>((v6850 + v6436))
  t532 = (v6855 + v6855)
  t533 = (v6863 - v6866)
  t534 = (extract<31:0>(v6890) & extract<31:0>(v6438))
  t535 = extract<63:56>(v7015)
  t536 = extract<55:48>(v7015)
  t537 = extract<47:40>(v7015)
  t538 = extract<39:32>(v7015)
  t539 = extract<31:24>(v7015)
  t540 = extract<23:16>(v7015)
  t541 = extract<15:8>(v7015)
  t542 = extract<31:0>(v6888)
  t543 = (v7034 & 0x1ffffff)
  t544 = (v6863 & 0x1ffffff)
  t545 = (v6877 & 0x1ffffff)
  t546 = extract<31:0>(v7065)
  t547 = (v7072 & 0x1ffffff)
  t548 = (extract<31:0>(v7065) + extract<31:0>(v6416))
  t549 = (v7039 - v7047)
  t550 = (v7055 - v7047)
  t551 = (v7083 + extract<31:0>(v7107))
  t552 = (v7126 & 0x1ffffff)
  t553 = (v7126 - v6897)
  t554 = (v7145 - extract<31:0>(v7124))
  t555 = (0x1ffffff & v7154)
  t556 = extract<31:24>(v7163)
  t557 = extract<23:16>(v7163)
  t558 = extract<15:8>(v7163)
  t559 = extract<7:0>(v7163)
  t560 = extract<63:56>(v7185)
  t561 = extract<55:48>(v7185)
  t562 = extract<47:40>(v7185)
  t563 = extract<39:32>(v7185)
  t564 = extract<31:24>(v7185)
  t565 = extract<23:16>(v7185)
  t566 = extract<15:8>(v7185)
  t567 = (extract<31:0>(v7205) & extract<31:0>(v6583))
  t568 = (v7075 - v7137)
  t569 = (extract<31:0>(v7263) + extract<31:0>(v7107))
  t570 = (v7265 & 0x1ffffff)
  t571 = (extract<31:0>(v7288) & extract<31:0>(v7107))
  t572 = (v7290 | extract<31:0>(v7244))
  t573 = (v7163 - v7137)
  t574 = (v6897 + extract<31:0>(v7124))
  t575 = -(v7323)
  t576 = (v7332 & 0x1ffffff)
  t577 = (extract<31:0>(v7355) & extract<31:0>(v7124))
  t578 = (v7357 | extract<31:0>(v7321))
  t579 = (v7365 + v7212)
  t580 = (extract<31:0>(v7222) + extract<31:0>(v6563))
  t581 = (v7382 + v7298)
  t582 = (v7391 - v7373)
  t583 = extract<63:56>(v7427)
  t584 = extract<55:48>(v7427)
  t585 = extract<47:40>(v7427)
  t586 = extract<39:32>(v7427)
  t587 = extract<31:24>(v7427)
  t588 = extract<23:16>(v7427)
  t589 = extract<15:8>(v7427)
  t590 = extract<63:56>(v7594)
  t591 = extract<55:48>(v7594)
  t592 = extract<47:40>(v7594)
  t593 = extract<39:32>(v7594)
  t594 = extract<31:24>(v7594)
  t595 = extract<23:16>(v7594)
  t596 = extract<15:8>(v7594)
  t597 = extract<31:0>(v7614)
  t598 = extract<63:56>(v7653)
  t599 = extract<55:48>(v7653)
  t600 = extract<47:40>(v7653)
  t601 = extract<39:32>(v7653)
  t602 = extract<31:24>(v7653)
  t603 = extract<23:16>(v7653)
  t604 = extract<15:8>(v7653)
  t605 = extract<63:56>(v7695)
  t606 = extract<55:48>(v7695)
  t607 = extract<47:40>(v7695)
  t608 = extract<39:32>(v7695)
  t609 = extract<31:24>(v7695)
  t610 = extract<23:16>(v7695)
  t611 = extract<15:8>(v7695)
  t612 = extract<63:56>(v7838)
  t613 = extract<55:48>(v7838)
  t614 = extract<47:40>(v7838)
  t615 = extract<39:32>(v7838)
  t616 = extract<31:24>(v7838)
  t617 = extract<23:16>(v7838)
  t618 = extract<15:8>(v7838)
  t619 = extract<31:0>(v7883)
  t620 = extract<63:56>(v7950)
  t621 = extract<55:48>(v7950)
  t622 = extract<47:40>(v7950)
  t623 = extract<39:32>(v7950)
  t624 = extract<31:24>(v7950)
  t625 = extract<23:16>(v7950)
  t626 = extract<15:8>(v7950)
  t627 = (v7971 & 0x3fffff)
  t628 = (v7893 & 0x3fffff)
  t629 = extract<31:0>(v8001)
  t630 = (v8008 & 0x3fffff)
  t631 = -(v7982)
  t632 = (v8028 & 0x3fffff)
  t633 = -(extract<31:0>(v8071))
  t634 = (0x3fffff & v8099)
  t635 = extract<31:0>(v8132)
  t636 = extract<31:24>(v8132)
  t637 = extract<23:16>(v8132)
  t638 = extract<15:8>(v8132)
  t639 = extract<7:0>(v8132)
  t640 = extract<63:56>(v8195)
  t641 = extract<55:48>(v8195)
  t642 = extract<47:40>(v8195)
  t643 = extract<39:32>(v8195)
  t644 = extract<31:24>(v8195)
  t645 = extract<23:16>(v8195)
  t646 = extract<15:8>(v8195)
  t647 = (v8108 - v8083)
  t648 = extract<63:56>(v8263)
  t649 = extract<55:48>(v8263)
  t650 = extract<47:40>(v8263)
  t651 = extract<39:32>(v8263)
  t652 = extract<31:24>(v8263)
  t653 = extract<23:16>(v8263)
  t654 = extract<15:8>(v8263)
  t655 = extract<63:56>(v7545)
  t656 = extract<55:48>(v7545)
  t657 = extract<47:40>(v7545)
  t658 = extract<39:32>(v7545)
  t659 = extract<31:24>(v7545)
  t660 = extract<23:16>(v7545)
  t661 = extract<15:8>(v7545)
  t662 = extract<63:56>(v8287)
  t663 = extract<55:48>(v8287)
  t664 = extract<47:40>(v8287)
  t665 = extract<39:32>(v8287)
  t666 = extract<31:24>(v8287)
  t667 = extract<23:16>(v8287)
  t668 = extract<15:8>(v8287)
  t669 = extract<63:56>(v8313)
  t670 = extract<55:48>(v8313)
  t671 = extract<47:40>(v8313)
  t672 = extract<39:32>(v8313)
  t673 = extract<31:24>(v8313)
  t674 = extract<23:16>(v8313)
  t675 = extract<15:8>(v8313)
  t676 = (v8031 + extract<31:0>(v8071))
  t677 = -(v8328)
  t678 = (v8337 & 0x3fffff)
  t679 = (extract<31:0>(v8360) & extract<31:0>(v8071))
  t680 = (v8362 | extract<31:0>(v8326))
  t681 = (v8370 + v8159)
  t682 = (v8389 - v8378)
  t683 = extract<63:56>(v8487)
  t684 = extract<55:48>(v8487)
  t685 = extract<47:40>(v8487)
  t686 = extract<39:32>(v8487)
  t687 = extract<31:24>(v8487)
  t688 = extract<23:16>(v8487)
  t689 = extract<15:8>(v8487)
  t690 = extract<63:56>(v8847)
  t691 = extract<55:48>(v8847)
  t692 = extract<47:40>(v8847)
  t693 = extract<39:32>(v8847)
  t694 = extract<31:24>(v8847)
  t695 = extract<23:16>(v8847)
  t696 = extract<15:8>(v8847)
  t697 = extract<63:56>(v8961)
  t698 = extract<55:48>(v8961)
  t699 = extract<47:40>(v8961)
  t700 = extract<39:32>(v8961)
  t701 = extract<31:24>(v8961)
  t702 = extract<23:16>(v8961)
  t703 = extract<15:8>(v8961)
  t704 = extract<63:56>(v8996)
  t705 = extract<55:48>(v8996)
  t706 = extract<47:40>(v8996)
  t707 = extract<39:32>(v8996)
  t708 = extract<31:24>(v8996)
  t709 = extract<23:16>(v8996)
  t710 = extract<15:8>(v8996)
  t711 = extract<63:56>(v9101)
  t712 = extract<55:48>(v9101)
  t713 = extract<47:40>(v9101)
  t714 = extract<39:32>(v9101)
  t715 = extract<31:24>(v9101)
  t716 = extract<23:16>(v9101)
  t717 = extract<15:8>(v9101)
  t718 = extract<63:56>(v9182)
  t719 = extract<55:48>(v9182)
  t720 = extract<47:40>(v9182)
  t721 = extract<39:32>(v9182)
  t722 = extract<31:24>(v9182)
  t723 = extract<23:16>(v9182)
  t724 = extract<15:8>(v9182)
  t725 = extract<63:56>(v9409)
  t726 = extract<55:48>(v9409)
  t727 = extract<47:40>(v9409)
  t728 = extract<39:32>(v9409)
  t729 = extract<31:24>(v9409)
  t730 = extract<23:16>(v9409)
  t731 = extract<15:8>(v9409)
  t732 = extract<63:56>(v9468)
  t733 = extract<55:48>(v9468)
  t734 = extract<47:40>(v9468)
  t735 = extract<39:32>(v9468)
  t736 = extract<31:24>(v9468)
  t737 = extract<23:16>(v9468)
  t738 = extract<15:8>(v9468)
  t739 = extract<7:0>(v9669)
  t740 = (0x2 * extract<7:0>(v9669))
  t741 = (0x3 * extract<7:0>(v9669))
  t742 = (0x4 * extract<7:0>(v9669))
  t743 = (0x5 * extract<7:0>(v9669))
  t744 = (0x6 * extract<7:0>(v9669))
  t745 = (0x7 * extract<7:0>(v9669))
  t746 = (0x8 * extract<7:0>(v9669))
  t747 = (0x9 * extract<7:0>(v9669))
  t748 = (0xa * extract<7:0>(v9669))
  t749 = (0xb * extract<7:0>(v9669))
  t750 = (0xc * extract<7:0>(v9669))
  t751 = (0xd * extract<7:0>(v9669))
  t752 = (0xe * extract<7:0>(v9669))
  t753 = (0xf * extract<7:0>(v9669))
  t754 = (0x10 * extract<7:0>(v9669))
  t755 = (0x11 * extract<7:0>(v9669))
  t756 = (0x12 * extract<7:0>(v9669))
  t757 = (0x13 * extract<7:0>(v9669))
  t758 = (0x14 * extract<7:0>(v9669))
  t759 = (0x15 * extract<7:0>(v9669))
  t760 = (0x16 * extract<7:0>(v9669))
  t761 = (0x17 * extract<7:0>(v9669))
  t762 = (0x18 * extract<7:0>(v9669))
  t763 = (0x19 * extract<7:0>(v9669))
  t764 = (0x1a * extract<7:0>(v9669))
  t765 = (0x1b * extract<7:0>(v9669))
  t766 = (0x1c * extract<7:0>(v9669))
  t767 = (0x1d * extract<7:0>(v9669))
  t768 = (0x1e * extract<7:0>(v9669))
  t769 = (0x1f * extract<7:0>(v9669))
  t770 = (0x20 * extract<7:0>(v9669))
  t771 = (0x21 * extract<7:0>(v9669))
  t772 = (0x22 * extract<7:0>(v9669))
  t773 = (0x23 * extract<7:0>(v9669))
  t774 = (0x24 * extract<7:0>(v9669))
  t775 = (0x25 * extract<7:0>(v9669))
  t776 = (0x26 * extract<7:0>(v9669))
  t777 = (0x27 * extract<7:0>(v9669))
  t778 = (0x28 * extract<7:0>(v9669))
  t779 = (0x29 * extract<7:0>(v9669))
  t780 = (0x2a * extract<7:0>(v9669))
  t781 = (0x2b * extract<7:0>(v9669))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022697b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a860ee: mov rbp, rsp
    rbp = v2770;

    // 0x141a860f8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141a86100: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141a86126: mov rcx, rax
    rcx = v2807;

    // 0x141a86185: imul rdx, rcx
    rdx = v2838;

    // 0x141a861ac: imul rdx, rcx
    rdx = v2970;

    // 0x141a861e4: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a8620b: mov rcx, rax
    rcx = v3077;

    // 0x141a8621e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a86232: mov r10, rcx
    r10 = v3118;

    // 0x141a86235: mov r15, rcx
    r15 = v3118;

    // 0x141a86238: xor r10, rdi
    r10 = v3120;

    // 0x141a8623f: mov rcx, r10
    rcx = v3133;

    // 0x141a86246: mov rdx, r10
    rdx = v3133;

    // 0x141a8625d: mov rbx, r15
    rbx = v3124;

    // 0x141a86260: xor rbx, r11
    rbx = v3169;

    // 0x141a86267: mov rcx, rbx
    rcx = v3180;

    // 0x141a8626e: mov r10, rbx
    r10 = v3180;

    // 0x141a86290: mov r11, r15
    r11 = v3124;

    // 0x141a86297: xor r11, rdi
    r11 = v3231;

    // 0x141a8629e: mov rcx, r11
    rcx = v3253;

    // 0x141a862a5: mov rbx, r11
    rbx = v3253;

    // 0x141a862e0: mov r11, r15
    r11 = v3124;

    // 0x141a862e3: xor r11, rdi
    r11 = v3325;

    // 0x141a862ea: mov rcx, r11
    rcx = v3336;

    // 0x141a862f1: mov rbx, r11
    rbx = v3336;

    // 0x141a86385: mov r15, rax
    r15 = v3116;

    // 0x141a86396: mov rdi, qword ptr [rbp - 8]
    rdi = v3053;

    // 0x141a863c4: imul r8, rax
    r8 = v3108;

    // 0x141a863cb: mov rbx, r9
    rbx = v3700;

    // 0x141a863db: mov rax, qword ptr [rbp - 0x28]
    rax = v3077;

    // 0x141a863df: mov rdi, rax
    rdi = v3719;

    // 0x141a863ef: mov r10, r15
    r10 = v3598;

    // 0x141a863f2: xor r10, r9
    r10 = v3731;

    // 0x141a863f9: mov rcx, r10
    rcx = v3742;

    // 0x141a86400: mov rdx, r10
    rdx = v3742;

    // 0x141a86428: mov r9, r15
    r9 = v3598;

    // 0x141a8642b: xor r9, rdi
    r9 = v3792;

    // 0x141a86432: mov rcx, r9
    rcx = v3803;

    // 0x141a86439: mov r10, r9
    r10 = v3803;

    // 0x141a8644a: mov r14, qword ptr [rbp - 0x30]
    r14 = v3040;

    // 0x141a8645c: mov rbx, r10
    rbx = v3839;

    // 0x141a86491: mov r9, r15
    r9 = v3598;

    // 0x141a86494: xor r9, rdx
    r9 = v3913;

    // 0x141a8649b: mov rcx, r9
    rcx = v3924;

    // 0x141a864a2: mov r10, r9
    r10 = v3924;

    // 0x141a864d5: or rcx, rdi
    rcx = v3893;

    // 0x141a864e5: mov r9, r15
    r9 = v3598;

    // 0x141a864e8: xor r9, rdi
    r9 = v4027;

    // 0x141a864ef: mov rcx, r9
    rcx = v4038;

    // 0x141a864f6: mov r10, r9
    r10 = v4038;

    // 0x141a86519: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141a86524: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141a8652d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141a86545: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141a8654e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141a8655a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141a86569: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141a86578: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141a86587: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141a8658f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141a8659e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141a865ad: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141a865e7: imul r11, rcx
    r11 = v3773;

    // 0x141a8660b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4341;

    // 0x141a8664d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v4407;

    // 0x141a8665f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4380;

    // 0x141a8667e: add r11, r8
    r11 = v4481;

    // 0x141a866c2: mov r8, r9
    r8 = v4219;

    // 0x141a866cc: and r9, rax
    r9 = t1;

    // 0x141a866cf: mov rsi, r15
    rsi = v3598;

    // 0x141a866d5: mov r10, r15
    r10 = v3598;

    // 0x141a866e6: shr r8, 0x18
    r8 = t2;

    // 0x141a866ea: and r8, rax
    r8 = t3;

    // 0x141a866ed: mov rdx, r15
    rdx = v3598;

    // 0x141a866ff: mov r12, r9
    r12 = v4585;

    // 0x141a8670a: mov rdi, r12
    rdi = v4672;

    // 0x141a86711: add rdi, r9
    rdi = v4668;

    // 0x141a86718: mov rax, rsi
    rax = v4693;

    // 0x141a8671f: add rax, rdi
    rax = v4685;

    // 0x141a86732: mov r14, rax
    r14 = v4706;

    // 0x141a86735: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4193;

    // 0x141a8673c: lea rbx, [rax + r11]
    rbx = v4732;

    // 0x141a86743: add rax, rax
    rax = v4736;

    // 0x141a86746: mov r15, rbx
    r15 = v4734;

    // 0x141a86749: sub rbx, rax
    rbx = v4734;

    // 0x141a86750: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4562;

    // 0x141a8676a: and r15, rax
    r15 = t4;

    // 0x141a8676d: shr r11, 0x29
    r11 = t5;

    // 0x141a86771: mov r10, r13
    r10 = v4723;

    // 0x141a86780: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4219;

    // 0x141a86787: shr rcx, 0x30
    rcx = t6;

    // 0x141a867a4: mov r14, qword ptr [rbp - 0x58]
    r14 = v2990;

    // 0x141a867c8: mov rax, qword ptr [rbp - 0xc8]
    rax = v4193;

    // 0x141a867cf: shr rax, 0x28
    rax = t7;

    // 0x141a867dd: adc r10d, r11d
    r10 = t8;

    // 0x141a867e0: add r10d, ecx
    r10 = t8;

    // 0x141a867ed: and rbx, rax
    rbx = t9;

    // 0x141a867f3: sbb r10d, r13d
    r10 = t8;

    // 0x141a867f6: shl r10, 0x29
    r10 = t10;

    // 0x141a867fa: or r10, rbx
    r10 = t11;

    // 0x141a86804: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4765;

    // 0x141a8680c: mov rax, qword ptr [rbp - 0x108]
    rax = v2792;

    // 0x141a86816: mov rsi, rcx
    rsi = v5044;

    // 0x141a86819: sub r10, rax
    r10 = t12;

    // 0x141a86826: add rdx, r10
    rdx = t13;

    // 0x141a86833: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2794;

    // 0x141a86840: mov r14, qword ptr [rbp - 0x40]
    r14 = v2863;

    // 0x141a86844: imul rdx, r14
    rdx = v5074;

    // 0x141a86848: sub rcx, rdx
    rcx = t14;

    // 0x141a86855: add rsi, rcx
    rsi = t15;

    // 0x141a86858: add rdx, rax
    rdx = t16;

    // 0x141a86865: add rax, rdx
    rax = t17;

    // 0x141a86868: mov r12, qword ptr [rbp - 0x30]
    r12 = v3040;

    // 0x141a86870: add rax, rsi
    rax = v5135;

    // 0x141a86884: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3598;

    // 0x141a8688b: xor rdx, rax
    rdx = v5168;

    // 0x141a86892: mov rcx, rdx
    rcx = v5179;

    // 0x141a86899: mov rsi, rdx
    rsi = v5179;

    // 0x141a868ae: mov r11, rsi
    r11 = v5219;

    // 0x141a868c2: mov rax, r9
    rax = v4871;

    // 0x141a868c5: xor rax, rsi
    rax = v5239;

    // 0x141a868cc: mov rcx, rax
    rcx = v5250;

    // 0x141a868d3: mov rdx, rax
    rdx = v5250;

    // 0x141a868ea: mov r8, r9
    r8 = v4871;

    // 0x141a868ed: xor r8, rdi
    r8 = v5286;

    // 0x141a868f4: mov rcx, r8
    rcx = v5297;

    // 0x141a868fb: mov rax, r8
    rax = v5297;

    // 0x141a8691d: mov rdi, r9
    rdi = v4871;

    // 0x141a86920: mov r10, r9
    r10 = v4871;

    // 0x141a86923: xor rdi, rsi
    rdi = v5348;

    // 0x141a8692a: mov rcx, rdi
    rcx = v5361;

    // 0x141a86931: mov r8, rdi
    r8 = v5361;

    // 0x141a86948: mov r9, rcx
    r9 = v5392;

    // 0x141a86969: mov rdi, rcx
    rdi = v5432;

    // 0x141a86980: imul r8, qword ptr [rbp - 0x78]
    r8 = v5454;

    // 0x141a86985: mov rcx, rbx
    rcx = v5084;

    // 0x141a86992: mov r15, qword ptr [rbp - 0x10]
    r15 = v2893;

    // 0x141a869aa: imul rsi, rdx
    rsi = v5505;

    // 0x141a869ae: mov rcx, r9
    rcx = v5399;

    // 0x141a869c1: mov r9, r10
    r9 = v5352;

    // 0x141a869c4: mov r11, r10
    r11 = v5352;

    // 0x141a869ce: xor r9, rdi
    r9 = v5528;

    // 0x141a869d5: mov rcx, r9
    rcx = v5552;

    // 0x141a869dc: mov r10, r9
    r10 = v5552;

    // 0x141a86a0c: mov r10, rcx
    r10 = v5633;

    // 0x141a86a19: mov rdi, r11
    rdi = v5532;

    // 0x141a86a1c: xor rdi, rdx
    rdi = v5637;

    // 0x141a86a23: mov rcx, rdi
    rcx = v5648;

    // 0x141a86a2a: mov r9, rdi
    r9 = v5648;

    // 0x141a86a31: shr r9, cl
    r9 = v5663;

    // 0x141a86a60: add rax, rsi
    rax = v5715;

    // 0x141a86a6d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4154;

    // 0x141a86a71: mov rsi, r10
    rsi = v5755;

    // 0x141a86a74: xor rsi, rdi
    rsi = t18;

    // 0x141a86a77: imul rsi, rdi
    rsi = t19;

    // 0x141a86a7b: mov rcx, rsi
    rcx = v5766;

    // 0x141a86a7e: shr rcx, 0x3c
    rcx = t20;

    // 0x141a86a82: mov rdx, rsi
    rdx = v5766;

    // 0x141a86a85: shr rdx, 0x20
    rdx = t21;

    // 0x141a86a89: shr rdx, cl
    rdx = t22;

    // 0x141a86a8c: xor rdx, rsi
    rdx = t23;

    // 0x141a86a99: mov r9, r10
    r9 = v5755;

    // 0x141a86a9c: xor r9, r8
    r9 = t24;

    // 0x141a86a9f: imul r9, r8
    r9 = t25;

    // 0x141a86aa3: mov rcx, r9
    rcx = v5813;

    // 0x141a86aa6: shr rcx, 0x3c
    rcx = t26;

    // 0x141a86aaa: mov rsi, r9
    rsi = v5813;

    // 0x141a86aad: shr rsi, 0x20
    rsi = t27;

    // 0x141a86ab1: shr rsi, cl
    rsi = t28;

    // 0x141a86ab4: imul rdx, rdi
    rdx = t29;

    // 0x141a86ab8: xor rsi, r9
    rsi = t30;

    // 0x141a86abb: imul rsi, r8
    rsi = t31;

    // 0x141a86abf: xor rdx, rsi
    rdx = t32;

    // 0x141a86acc: mov r8, r10
    r8 = v5755;

    // 0x141a86acf: xor r8, rdi
    r8 = t33;

    // 0x141a86ad2: imul r8, rdi
    r8 = t34;

    // 0x141a86ad6: mov rcx, r8
    rcx = v5875;

    // 0x141a86ad9: shr rcx, 0x3c
    rcx = t35;

    // 0x141a86add: mov r9, r8
    r9 = v5875;

    // 0x141a86ae0: shr r9, 0x20
    r9 = t36;

    // 0x141a86ae4: shr r9, cl
    r9 = t37;

    // 0x141a86af1: xor rcx, rdx
    rcx = t38;

    // 0x141a86af4: xor r9, r8
    r9 = t39;

    // 0x141a86af7: imul r9, rdi
    r9 = t40;

    // 0x141a86afb: xor r9, rsi
    r9 = t41;

    // 0x141a86b08: xor rdx, r9
    rdx = t42;

    // 0x141a86b0b: or rdx, rcx
    rdx = t43;

    // 0x141a86b18: mov r8, r10
    r8 = v5755;

    // 0x141a86b1b: mov r11, r10
    r11 = v5755;

    // 0x141a86b1e: xor r8, rdi
    r8 = t44;

    // 0x141a86b21: imul r8, rdi
    r8 = t45;

    // 0x141a86b25: mov rcx, r8
    rcx = v5960;

    // 0x141a86b28: shr rcx, 0x3c
    rcx = t46;

    // 0x141a86b2c: mov r9, r8
    r9 = v5960;

    // 0x141a86b2f: shr r9, 0x20
    r9 = t47;

    // 0x141a86b33: shr r9, cl
    r9 = t48;

    // 0x141a86b36: xor r9, r8
    r9 = t49;

    // 0x141a86b39: imul r9, rdi
    r9 = t50;

    // 0x141a86b3d: xor r9, rsi
    r9 = t51;

    // 0x141a86b4a: xor rcx, r9
    rcx = t52;

    // 0x141a86b4d: mov r9, rbx
    r9 = v5084;

    // 0x141a86b50: mov r10, r14
    r10 = v5101;

    // 0x141a86b6b: imul rdi, r8
    rdi = v6029;

    // 0x141a86b6f: or rcx, rdx
    rcx = t53;

    // 0x141a86b77: sete cl
    rcx = t54;

    // 0x141a86b7a: and ecx, r10d
    rcx = t55;

    // 0x141a86b7d: mov r10, rcx
    r10 = v6066;

    // 0x141a86b8e: mov r8, r11
    r8 = v5951;

    // 0x141a86b91: xor r8, rdx
    r8 = t56;

    // 0x141a86b94: imul r8, rdx
    r8 = t57;

    // 0x141a86b98: mov rcx, r8
    rcx = v6097;

    // 0x141a86b9b: shr rcx, 0x3c
    rcx = t58;

    // 0x141a86b9f: mov r11, r8
    r11 = v6097;

    // 0x141a86ba2: shr r11, 0x20
    r11 = t59;

    // 0x141a86ba6: shr r11, cl
    r11 = t60;

    // 0x141a86ba9: xor r11, r8
    r11 = t61;

    // 0x141a86bac: imul r11, rdx
    r11 = t62;

    // 0x141a86bb0: xor r11, rsi
    r11 = t63;

    // 0x141a86bba: mov rdx, r11
    rdx = v6137;

    // 0x141a86bbd: sub rdx, rax
    rdx = t64;

    // 0x141a86bc0: sub rdx, rdi
    rdx = t65;

    // 0x141a86bcd: add rcx, rdx
    rcx = t66;

    // 0x141a86bd3: mov rbx, r9
    rbx = v6016;

    // 0x141a86bd6: mov rsi, r12
    rsi = v5143;

    // 0x141a86bdc: mov r9, qword ptr [rbp - 0x38]
    r9 = v3683;

    // 0x141a86be3: imul rcx, r10
    rcx = t67;

    // 0x141a86beb: add rsi, rcx
    rsi = t68;

    // 0x141a86bf8: sub r8, rsi
    r8 = t69;

    // 0x141a86c06: add rsi, r8
    rsi = v6211;

    // 0x141a86c13: sub rdx, rsi
    rdx = t70;

    // 0x141a86c20: add rax, rcx
    rax = t71;

    // 0x141a86c23: add rax, r8
    rax = v6280;

    // 0x141a86c30: add rcx, rax
    rcx = t72;

    // 0x141a86c3f: add rcx, rdx
    rcx = v6298;

    // 0x141a86c46: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4167;

    // 0x141a86c4a: mov eax, edx
    rax = t73;

    // 0x141a86c4c: and eax, 0x101ac5
    rax = t74;

    // 0x141a86c51: add eax, eax
    rax = t75;

    // 0x141a86c58: lea edi, [rdx + rsi]
    rdi = t76;

    // 0x141a86c61: and edi, r8d
    rdi = t77;

    // 0x141a86c64: neg eax
    rax = t78;

    // 0x141a86c66: add eax, edx
    rax = t79;

    // 0x141a86c68: add eax, 0x1101ac5
    rax = t80;

    // 0x141a86c6d: and eax, r8d
    rax = t81;

    // 0x141a86c70: mov rcx, rdx
    rcx = v6342;

    // 0x141a86c73: shr rcx, 0x19
    rcx = t82;

    // 0x141a86c7b: mov r9, rdx
    r9 = v6342;

    // 0x141a86c7e: mov r10, rdx
    r10 = v6342;

    // 0x141a86c81: shr r9, 0x18
    r9 = t83;

    // 0x141a86c89: mov edx, r9d
    rdx = t84;

    // 0x141a86c8c: and edx, 0x1825b59
    rdx = t85;

    // 0x141a86c97: setb r9b
    r9 = t86;

    // 0x141a86c9f: seta sil
    rsi = t87;

    // 0x141a86ca3: lea r12d, [r9 + rcx]
    r12 = t88;

    // 0x141a86cad: lea edi, [r12 + r15]
    rdi = t89;

    // 0x141a86cb1: mov r11d, edi
    r11 = t89;

    // 0x141a86cb4: sub edi, edx
    rdi = t90;

    // 0x141a86cb6: sub edi, esi
    rdi = t91;

    // 0x141a86cb8: mov r14d, edi
    r14 = t91;

    // 0x141a86cbb: shl rdi, 0x19
    rdi = t92;

    // 0x141a86cbf: or rax, rdi
    rax = t93;

    // 0x141a86cc2: and r11d, r8d
    r11 = t94;

    // 0x141a86cc5: and r14d, r8d
    r14 = t95;

    // 0x141a86cc8: mov rcx, r10
    rcx = v6436;

    // 0x141a86ccb: shr rcx, 0x32
    rcx = t96;

    // 0x141a86cd6: mov r8, r10
    r8 = v6436;

    // 0x141a86cd9: shr r8, 0x31
    r8 = t97;

    // 0x141a86cdd: mov edi, r8d
    rdi = t98;

    // 0x141a86ce0: and edi, 0x16dd
    rdi = t99;

    // 0x141a86cec: setb r13b
    r13 = t100;

    // 0x141a86cfa: sete r15b
    r15 = t101;

    // 0x141a86cfe: and r15d, r9d
    r15 = t102;

    // 0x141a86d01: or r15d, r13d
    r15 = t103;

    // 0x141a86d04: add edx, esi
    rdx = t104;

    // 0x141a86d06: neg edx
    rdx = t105;

    // 0x141a86d11: sete r9b
    r9 = t106;

    // 0x141a86d15: and r9d, esi
    r9 = t107;

    // 0x141a86d1d: seta dl
    rdx = t108;

    // 0x141a86d20: or edx, r9d
    rdx = t109;

    // 0x141a86d23: add edx, edi
    rdx = t110;

    // 0x141a86d25: add r15d, ecx
    r15 = t111;

    // 0x141a86d28: sub r15d, edx
    r15 = t112;

    // 0x141a86d2b: add r15d, 0x2b6e
    r15 = t113;

    // 0x141a86d32: shl r15, 0x32
    r15 = t114;

    // 0x141a86d40: and rax, rcx
    rax = t115;

    // 0x141a86d43: or rax, r15
    rax = t116;

    // 0x141a86d50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4115;

    // 0x141a86d54: imul r9, rdx
    r9 = t117;

    // 0x141a86d58: sub r9, rax
    r9 = t118;

    // 0x141a86d5b: imul r9, qword ptr [rbp - 0x78]
    r9 = v6784;

    // 0x141a86d60: add r9, rax
    r9 = t119;

    // 0x141a86d6f: mov rsi, rdx
    rsi = v6778;

    // 0x141a86d72: mov r14, rdx
    r14 = v6778;

    // 0x141a86d75: and rsi, 0xffffffffffff0000
    rsi = t120;

    // 0x141a86d7f: sub rsi, r9
    rsi = t121;

    // 0x141a86d82: add rsi, rax
    rsi = t122;

    // 0x141a86d85: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4206;

    // 0x141a86d8c: mov eax, edx
    rax = t123;

    // 0x141a86d8e: and eax, r10d
    rax = t124;

    // 0x141a86d91: lea edi, [rdx + r10]
    rdi = t125;

    // 0x141a86d95: add eax, eax
    rax = t126;

    // 0x141a86d97: mov r13d, edi
    r13 = t125;

    // 0x141a86d9a: sub edi, eax
    rdi = t127;

    // 0x141a86d9c: mov r10, rdi
    r10 = v6878;

    // 0x141a86d9f: mov rax, rdx
    rax = v6850;

    // 0x141a86da2: shr rdx, 0x18
    rdx = t128;

    // 0x141a86da6: and edx, dword ptr [rbp - 8]
    rdx = t129;

    // 0x141a86db1: mov r11, qword ptr [rbp - 0x70]
    r11 = v4262;

    // 0x141a86db8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5679;

    // 0x141a86dbc: or rcx, qword ptr [rbp - 0x58]
    rcx = v5485;

    // 0x141a86dc4: sub r11, r9
    r11 = t130;

    // 0x141a86dc7: imul r11, rcx
    r11 = v6951;

    // 0x141a86dcb: sub rsi, r11
    rsi = t131;

    // 0x141a86dce: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6963;

    // 0x141a86dd3: lea rdi, [r9 + r11]
    rdi = t132;

    // 0x141a86dd7: add rdi, rsi
    rdi = t133;

    // 0x141a86dda: mov rcx, r14
    rcx = v6823;

    // 0x141a86ddd: sub rcx, r9
    rcx = t134;

    // 0x141a86de0: sub rcx, r11
    rcx = t135;

    // 0x141a86de3: sub rcx, rsi
    rcx = t136;

    // 0x141a86de6: imul rcx, qword ptr [rbp - 0x40]
    rcx = t137;

    // 0x141a86deb: add rdi, rcx
    rdi = t138;

    // 0x141a86df5: mov r15d, eax
    r15 = t139;

    // 0x141a86dfd: and r15d, ebx
    r15 = t140;

    // 0x141a86e00: and r13d, ebx
    r13 = t141;

    // 0x141a86e03: and r10d, ebx
    r10 = t142;

    // 0x141a86e06: mov r12, rax
    r12 = v6888;

    // 0x141a86e09: shr r12, 0x19
    r12 = t143;

    // 0x141a86e0d: mov edi, r12d
    rdi = t144;

    // 0x141a86e10: and edi, ebx
    rdi = t145;

    // 0x141a86e12: add r12d, dword ptr [rbp - 0x20]
    r12 = t146;

    // 0x141a86e1c: seta r14b
    r14 = t147;

    // 0x141a86e26: seta r15b
    r15 = t148;

    // 0x141a86e2a: add r12d, r14d
    r12 = t149;

    // 0x141a86e2d: mov r13d, r12d
    r13 = t149;

    // 0x141a86e30: and r13d, ebx
    r13 = t150;

    // 0x141a86e33: sub r12d, edx
    r12 = t151;

    // 0x141a86e36: sub r12d, r15d
    r12 = t152;

    // 0x141a86e39: and ebx, r12d
    rbx = t153;

    // 0x141a86e42: shl r12, 0x19
    r12 = t154;

    // 0x141a86e46: or r10, r12
    r10 = t155;

    // 0x141a86e4d: mov r12, rax
    r12 = v6888;

    // 0x141a86e50: shr r12, 0x31
    r12 = t156;

    // 0x141a86e54: and r12d, r8d
    r12 = t157;

    // 0x141a86e57: mov r8, rax
    r8 = v6888;

    // 0x141a86e5a: shr r8, 0x32
    r8 = t158;

    // 0x141a86e63: seta al
    rax = t159;

    // 0x141a86e6d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3869;

    // 0x141a86e74: mov r10, qword ptr [rbp - 0x88]
    r10 = v3845;

    // 0x141a86e7f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6416;

    // 0x141a86e83: add r10d, r14d
    r10 = t160;

    // 0x141a86e8f: sete dil
    rdi = t161;

    // 0x141a86e93: and edi, r14d
    rdi = t162;

    // 0x141a86e96: or edi, eax
    rdi = t163;

    // 0x141a86ea1: seta al
    rax = t164;

    // 0x141a86ea4: add edx, r15d
    rdx = t165;

    // 0x141a86ea7: neg edx
    rdx = t166;

    // 0x141a86eb1: sete bl
    rbx = t167;

    // 0x141a86eb4: and ebx, r15d
    rbx = t168;

    // 0x141a86eb7: or ebx, eax
    rbx = t169;

    // 0x141a86eb9: add ebx, r12d
    rbx = t170;

    // 0x141a86ebc: add r8d, dword ptr [rbp - 0x120]
    r8 = t171;

    // 0x141a86ec3: add r8d, edi
    r8 = t172;

    // 0x141a86ec6: sub r8d, ebx
    r8 = t173;

    // 0x141a86ec9: mov rax, qword ptr [rbp - 8]
    rax = v7185;

    // 0x141a86ed7: and rax, rdx
    rax = t174;

    // 0x141a86eda: shl r8, 0x32
    r8 = t175;

    // 0x141a86ede: or rax, r8
    rax = t176;

    // 0x141a86eef: imul r8, qword ptr [rbp - 0x48]
    r8 = t177;

    // 0x141a86ef4: sub rax, r9
    rax = t178;

    // 0x141a86ef7: sub r8, r9
    r8 = t179;

    // 0x141a86efa: sub rax, r11
    rax = t180;

    // 0x141a86efd: sub r8, r11
    r8 = t181;

    // 0x141a86f00: sub rax, rsi
    rax = t182;

    // 0x141a86f03: sub r8, rsi
    r8 = t183;

    // 0x141a86f06: sub rax, rcx
    rax = t184;

    // 0x141a86f09: sub r8, rcx
    r8 = t185;

    // 0x141a86f0c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6229;

    // 0x141a86f14: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7015;

    // 0x141a86f1b: add rdx, rax
    rdx = v7521;

    // 0x141a86f1e: sub r8, rax
    r8 = v7507;

    // 0x141a86f21: mov r9, qword ptr [rbp - 0x30]
    r9 = v6306;

    // 0x141a86f29: add r8, rdx
    r8 = v7523;

    // 0x141a86f2c: mov r10, qword ptr [rbp - 0x128]
    r10 = v5615;

    // 0x141a86f3a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4128;

    // 0x141a86f41: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4221;

    // 0x141a86f48: sub rsi, rdi
    rsi = t186;

    // 0x141a86f4b: or rcx, qword ptr [rbp - 0x10]
    rcx = v6037;

    // 0x141a86f56: mov rax, qword ptr [rbp - 0x40]
    rax = v6066;

    // 0x141a86f5a: or rax, rcx
    rax = t187;

    // 0x141a86f5d: mov r11, rax
    r11 = v7594;

    // 0x141a86f67: mov bl, byte ptr [rbp - 0x14]
    rbx = t188;

    // 0x141a86f6a: mov eax, ebx
    rax = t189;

    // 0x141a86f6c: mov dl, byte ptr [rbp - 0xa0]
    rdx = t190;

    // 0x141a86f72: or al, dl
    rax = t191;

    // 0x141a86f82: mov rdx, r9
    rdx = v7539;

    // 0x141a86f85: or rdx, r11
    rdx = v7601;

    // 0x141a86f96: or rdx, rax
    rdx = v7653;

    // 0x141a86f99: imul rdx, rsi
    rdx = t192;

    // 0x141a86f9d: add rdx, rdi
    rdx = t193;

    // 0x141a86fac: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3869;

    // 0x141a86fd2: mov rsi, rcx
    rsi = v7772;

    // 0x141a86fd5: mov ecx, ebx
    rcx = t194;

    // 0x141a86fd7: or cl, byte ptr [rbp - 0xa8]
    rcx = t195;

    // 0x141a86fe8: mov rax, qword ptr [rbp - 0x60]
    rax = v3124;

    // 0x141a86fec: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4154;

    // 0x141a86ff0: sub rcx, rax
    rcx = v7811;

    // 0x141a86ff3: imul rcx, rdx
    rcx = v7813;

    // 0x141a86ff7: mov rdi, rdx
    rdi = v7802;

    // 0x141a87001: add rcx, rax
    rcx = v7821;

    // 0x141a87008: mov rax, qword ptr [rbp - 0x78]
    rax = v4292;

    // 0x141a8700c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4180;

    // 0x141a87013: imul rax, rdx
    rax = v7859;

    // 0x141a87021: imul rcx, rax
    rcx = t196;

    // 0x141a87025: mov r9, rcx
    r9 = v7867;

    // 0x141a87032: imul r12, rax
    r12 = t197;

    // 0x141a87036: mov r13, qword ptr [rbp - 0x70]
    r13 = v4262;

    // 0x141a8703d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4234;

    // 0x141a87044: or eax, ecx
    rax = t198;

    // 0x141a87046: lea r10d, [rcx + r13]
    r10 = t199;

    // 0x141a8704a: mov ebx, r10d
    rbx = t199;

    // 0x141a87050: mov rax, qword ptr [rbp - 0xb8]
    rax = v4141;

    // 0x141a8705e: imul rax, rdi
    rax = v7919;

    // 0x141a8706c: add r9, rdx
    r9 = t200;

    // 0x141a87078: mov r9d, ecx
    r9 = t201;

    // 0x141a8707b: and r9d, esi
    r9 = t202;

    // 0x141a8707e: and ebx, esi
    rbx = t203;

    // 0x141a87083: mov rax, rcx
    rax = v7883;

    // 0x141a87086: mov rdx, rcx
    rdx = v7883;

    // 0x141a87089: shr rax, 0x16
    rax = t204;

    // 0x141a8708d: mov r15d, eax
    r15 = t205;

    // 0x141a87090: and r15d, esi
    r15 = t206;

    // 0x141a87093: mov rcx, r13
    rcx = v7879;

    // 0x141a8709a: lea r14d, [rcx + rax]
    r14 = t207;

    // 0x141a8709e: or eax, ecx
    rax = t208;

    // 0x141a870af: seta r11b
    r11 = t209;

    // 0x141a870b3: add r14d, edi
    r14 = t207;

    // 0x141a870b6: mov ebx, r14d
    rbx = t207;

    // 0x141a870b9: and ebx, esi
    rbx = t210;

    // 0x141a870be: sub r14d, r11d
    r14 = t211;

    // 0x141a870c1: and esi, r14d
    rsi = t212;

    // 0x141a870c4: shl r14, 0x16
    r14 = t213;

    // 0x141a870c8: or r10, r14
    r10 = v8116;

    // 0x141a870cb: mov r9, rdx
    r9 = v7999;

    // 0x141a870ce: shr r9, 0x2c
    r9 = t214;

    // 0x141a870dd: or edx, r9d
    rdx = t215;

    // 0x141a870f5: mov r13, qword ptr [rbp - 0x158]
    r13 = v4493;

    // 0x141a870fc: mov r14, qword ptr [rbp - 0x140]
    r14 = v5149;

    // 0x141a87120: mov r13, qword ptr [rbp - 0x150]
    r13 = v2673;

    // 0x141a87127: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6323;

    // 0x141a87133: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7695;

    // 0x141a8713e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7931;

    // 0x141a87149: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7838;

    // 0x141a87151: seta cl
    rcx = t216;

    // 0x141a87154: add eax, r11d
    rax = t217;

    // 0x141a87157: neg eax
    rax = t218;

    // 0x141a87160: sete dl
    rdx = t219;

    // 0x141a87163: and edx, r11d
    rdx = t220;

    // 0x141a87166: or edx, ecx
    rdx = t221;

    // 0x141a87168: add edx, dword ptr [rbp - 0x14]
    rdx = t222;

    // 0x141a8716b: mov rax, qword ptr [rbp - 0x70]
    rax = v8139;

    // 0x141a8716f: add eax, r9d
    rax = t223;

    // 0x141a87172: add eax, r15d
    rax = t223;

    // 0x141a87175: sub eax, edx
    rax = t224;

    // 0x141a87177: mov rdx, rax
    rdx = v8407;

    // 0x141a87184: and rax, r10
    rax = t225;

    // 0x141a87187: mov rcx, r12
    rcx = v7875;

    // 0x141a8718a: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t226;

    // 0x141a87191: add rcx, rax
    rcx = t227;

    // 0x141a87194: shl rdx, 0x2c
    rdx = t228;

    // 0x141a87198: add rcx, rdx
    rcx = t229;

    // 0x141a8719b: mov r10, qword ptr [rbp - 0x80]
    r10 = v6933;

    // 0x141a8719f: imul rcx, r10
    rcx = v8451;

    // 0x141a871a3: mov rax, qword ptr [rbp - 0x60]
    rax = v7950;

    // 0x141a871a7: add rax, rcx
    rax = t230;

    // 0x141a871aa: sub r12, rcx
    r12 = t231;

    // 0x141a871ad: imul r12, qword ptr [rbp - 0xa0]
    r12 = t232;

    // 0x141a871b5: add r12, rax
    r12 = t233;

    // 0x141a871c9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3598;

    // 0x141a871d0: mov rsi, r9
    rsi = v8508;

    // 0x141a871d3: xor rsi, rax
    rsi = v8506;

    // 0x141a871da: mov rcx, rsi
    rcx = v8519;

    // 0x141a871e1: mov rdx, rsi
    rdx = v8519;

    // 0x141a871f5: mov r8, r9
    r8 = v8508;

    // 0x141a871f8: mov rbx, r9
    rbx = v8508;

    // 0x141a871fb: xor r8, rdi
    r8 = v8548;

    // 0x141a87202: mov rcx, r8
    rcx = v8561;

    // 0x141a87209: mov r9, r8
    r9 = v8561;

    // 0x141a8723b: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2794;

    // 0x141a87263: mov r11, qword ptr [rbp - 0x78]
    r11 = v4292;

    // 0x141a87267: imul rcx, r11
    rcx = v8655;

    // 0x141a87278: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4193;

    // 0x141a8727f: imul rdx, r14
    rdx = t234;

    // 0x141a87290: add rdx, rsi
    rdx = v8681;

    // 0x141a87293: mov rdi, r10
    rdi = v8459;

    // 0x141a87296: imul rdx, r10
    rdx = v8695;

    // 0x141a872ba: mov rdi, r9
    rdi = v8721;

    // 0x141a872bd: sub rdi, rbx
    rdi = v8725;

    // 0x141a872c0: mov r10, qword ptr [rbp - 0x160]
    r10 = v5024;

    // 0x141a872c7: add r10, rdi
    r10 = v8735;

    // 0x141a872ca: add rdi, qword ptr [rbp - 0xb0]
    rdi = v3869;

    // 0x141a872d1: add r8, rbx
    r8 = v8552;

    // 0x141a872d4: imul r10, qword ptr [rbp - 0x10]
    r10 = v8737;

    // 0x141a872d9: add r8, r10
    r8 = v8761;

    // 0x141a872dc: sub r9, r10
    r9 = t235;

    // 0x141a872df: sub rdi, r10
    rdi = t235;

    // 0x141a872e2: mov r10, r9
    r10 = v8773;

    // 0x141a872e5: mov r15, qword ptr [rbp - 0x40]
    r15 = v6066;

    // 0x141a872e9: imul r10, r15
    r10 = t236;

    // 0x141a872ed: add r8, r10
    r8 = t237;

    // 0x141a872f0: sub rdi, r10
    rdi = t238;

    // 0x141a872f3: sub r9, r10
    r9 = t239;

    // 0x141a872fb: add r8, rdi
    r8 = v8797;

    // 0x141a872fe: sub r9, rdi
    r9 = v8813;

    // 0x141a87301: mov r10, qword ptr [rbp - 0x30]
    r10 = v6306;

    // 0x141a87309: add r9, r8
    r9 = v8825;

    // 0x141a87313: add rsi, r14
    rsi = v8679;

    // 0x141a87316: sub rsi, rdx
    rsi = t240;

    // 0x141a87319: imul rsi, qword ptr [rbp - 0x88]
    rsi = t241;

    // 0x141a87331: sub rdi, rdx
    rdi = t242;

    // 0x141a87334: sub rdi, rsi
    rdi = t243;

    // 0x141a87341: add r8, rdi
    r8 = t244;

    // 0x141a87344: add rdx, rcx
    rdx = t245;

    // 0x141a87347: add rdx, rsi
    rdx = t246;

    // 0x141a87354: add rcx, rdx
    rcx = t247;

    // 0x141a8735b: mov r12, r10
    r12 = v8841;

    // 0x141a8735e: add rcx, r8
    rcx = v8947;

    // 0x141a87368: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4206;

    // 0x141a8736f: mov rdx, qword ptr [rbp - 8]
    rdx = v7427;

    // 0x141a87373: sub rcx, rdx
    rcx = t248;

    // 0x141a87376: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v8984;

    // 0x141a8737e: add rcx, rdx
    rcx = t249;

    // 0x141a87388: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4275;

    // 0x141a8738f: or rcx, qword ptr [rbp - 0x188]
    rcx = v3900;

    // 0x141a87396: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3998;

    // 0x141a8739d: or rdi, rcx
    rdi = v9017;

    // 0x141a873a0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4219;

    // 0x141a873a7: sub rdx, rbx
    rdx = v9033;

    // 0x141a873aa: mov r8, qword ptr [rbp - 0x58]
    r8 = v5485;

    // 0x141a873ae: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7574;

    // 0x141a873b8: or rcx, r15
    rcx = t250;

    // 0x141a873bb: mov r10, r15
    r10 = v8791;

    // 0x141a873be: or rdi, rcx
    rdi = v9054;

    // 0x141a873c1: mov rsi, r11
    rsi = v8663;

    // 0x141a873c4: or rcx, r11
    rcx = t251;

    // 0x141a873c7: mov r11, r12
    r11 = v8959;

    // 0x141a873ca: or rcx, r12
    rcx = v9072;

    // 0x141a873cd: mov r9, qword ptr [rbp - 0x50]
    r9 = v5679;

    // 0x141a873d1: or rcx, r9
    rcx = v9081;

    // 0x141a873d4: imul rcx, rdx
    rcx = t252;

    // 0x141a873d8: add rcx, rbx
    rcx = v9097;

    // 0x141a873db: mov r12, r13
    r12 = v8261;

    // 0x141a8740b: add rax, qword ptr [rbp - 0xf0]
    rax = t253;

    // 0x141a87412: add rax, rdx
    rax = t254;

    // 0x141a87415: mov rdx, rdi
    rdx = v9063;

    // 0x141a87418: or rdx, r11
    rdx = v9152;

    // 0x141a8741b: or rdx, r9
    rdx = v9154;

    // 0x141a8741e: imul rdx, rax
    rdx = t255;

    // 0x141a8742f: add rax, rdx
    rax = v9168;

    // 0x141a87439: mov r15, qword ptr [rbp - 0x168]
    r15 = v5219;

    // 0x141a87440: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6137;

    // 0x141a87447: sub rcx, r15
    rcx = t256;

    // 0x141a87454: add rax, rcx
    rax = t257;

    // 0x141a87461: imul rdx, rsi
    rdx = v9223;

    // 0x141a87465: mov rbx, rsi
    rbx = v9070;

    // 0x141a87475: imul rcx, r8
    rcx = v9233;

    // 0x141a8748d: mov r9, r10
    r9 = v9061;

    // 0x141a87490: imul rax, r10
    rax = t258;

    // 0x141a87494: sub rdx, rsi
    rdx = v9245;

    // 0x141a874a4: mov r10, qword ptr [rbp - 0x10]
    r10 = v6037;

    // 0x141a874a8: imul rdi, r10
    rdi = v9283;

    // 0x141a874bc: imul r8, r9
    r8 = t259;

    // 0x141a874c0: or r9, r10
    r9 = t260;

    // 0x141a874c3: or r9, qword ptr [rbp - 0x48]
    r9 = v9319;

    // 0x141a874d1: mov r11, qword ptr [rbp - 0x190]
    r11 = v4247;

    // 0x141a874d8: imul r10, r11
    r10 = t261;

    // 0x141a874dc: mov r14, qword ptr [rbp - 0x170]
    r14 = v5352;

    // 0x141a874e3: sub r11, r14
    r11 = v9335;

    // 0x141a874e6: imul r9, r11
    r9 = t262;

    // 0x141a874ea: add r9, r14
    r9 = v9351;

    // 0x141a874ed: mov r13, qword ptr [rbp - 0x20]
    r13 = v7779;

    // 0x141a874f1: sub r13, r9
    r13 = t263;

    // 0x141a874f4: mov r14, qword ptr [rbp - 0x38]
    r14 = v6229;

    // 0x141a874fc: sub r10, r9
    r10 = t264;

    // 0x141a874ff: sub r10, r13
    r10 = v9379;

    // 0x141a87502: add r13, r9
    r13 = v9355;

    // 0x141a87505: mov r11, qword ptr [rbp - 0x30]
    r11 = v6306;

    // 0x141a8750d: add r13, r10
    r13 = v9395;

    // 0x141a87518: add rax, r15
    rax = t265;

    // 0x141a87525: sub r9, rax
    r9 = t266;

    // 0x141a87528: add rax, qword ptr [rbp - 0x100]
    rax = t267;

    // 0x141a87539: add r10, rax
    r10 = t268;

    // 0x141a87540: add r10, r9
    r10 = v9456;

    // 0x141a87555: imul rax, rbx
    rax = v9487;

    // 0x141a87559: sub rdx, r8
    rdx = t269;

    // 0x141a87566: add r9, rdx
    r9 = t270;

    // 0x141a8756d: sub rdx, r9
    rdx = v9493;

    // 0x141a8757a: add r10, rdx
    r10 = t271;

    // 0x141a8758b: add rax, rsi
    rax = v9545;

    // 0x141a87591: add rax, r8
    rax = t272;

    // 0x141a87594: add rax, r9
    rax = v9569;

    // 0x141a87597: add rax, r10
    rax = v9577;

    // 0x141a8759a: add rax, qword ptr [rbp - 0x28]
    rax = t273;

    // 0x141a875a8: add rcx, rax
    rcx = t274;

    // 0x141a875b2: pop rbp
    rbp = v2057;

    // 0x14049472d: mov rsp, r12
    rsp = v9109;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7545;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8287;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8300;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8313;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8487;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8847;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8961;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8996;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9101;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9182;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9409;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049473d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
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
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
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

    // 0x1403c9a19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022698c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022699d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a860ed: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a8611f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x141a86146: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x20cb0a1b4e454358;

    // 0x141a8614d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x141a8615e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3f0332ed6961ce4a;

    // 0x141a86165: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x141a86173: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3f0332ed6961ce49;

    // 0x141a861b6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2990;

    // 0x141a861c4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe68d48115e8cfbbd;

    // 0x141a861da: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe68d48115e8cfbbe;

    // 0x141a861e0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3040;

    // 0x141a861ec: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3053;

    // 0x141a86207: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3077;

    // 0x141a86293: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3124;

    // 0x141a8633f: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a86351: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x2;

    // 0x141a8635e: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a86372: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a863c0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3683;

    // 0x141a86452: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3845;

    // 0x141a86467: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3869;

    // 0x141a86480: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3900;

    // 0x141a864b6: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3867;

    // 0x141a864cc: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3998;

    // 0x141a86516: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8651d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x87;
    *(uint8_t*)0x7fff001fed36 = 0x96;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xdb;
    *(uint8_t*)0x7fff001fed33 = 0xd1;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0x7b;
    *(uint64_t*)0x7fff001fed30 = v4102;

    // 0x141a86529: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t359;
    *(uint8_t*)0x7fff001fedee = t360;
    *(uint8_t*)0x7fff001feded = t361;
    *(uint8_t*)0x7fff001fedec = t362;
    *(uint8_t*)0x7fff001fedeb = t363;
    *(uint8_t*)0x7fff001fedea = t364;
    *(uint8_t*)0x7fff001fede9 = t365;
    *(uint64_t*)0x7fff001fede8 = v4115;

    // 0x141a86532: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t366;
    *(uint8_t*)0x7fff001fed9e = t367;
    *(uint8_t*)0x7fff001fed9d = t368;
    *(uint8_t*)0x7fff001fed9c = t369;
    *(uint8_t*)0x7fff001fed9b = t370;
    *(uint8_t*)0x7fff001fed9a = t371;
    *(uint8_t*)0x7fff001fed99 = t372;
    *(uint64_t*)0x7fff001fed98 = v4128;

    // 0x141a8653e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4141;

    // 0x141a8654a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t373;
    *(uint8_t*)0x7fff001fedce = t374;
    *(uint8_t*)0x7fff001fedcd = t375;
    *(uint8_t*)0x7fff001fedcc = t376;
    *(uint8_t*)0x7fff001fedcb = t377;
    *(uint8_t*)0x7fff001fedca = t378;
    *(uint8_t*)0x7fff001fedc9 = t379;
    *(uint64_t*)0x7fff001fedc8 = v4154;

    // 0x141a86556: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t380;
    *(uint8_t*)0x7fff001fedb6 = t381;
    *(uint8_t*)0x7fff001fedb5 = t382;
    *(uint8_t*)0x7fff001fedb4 = t383;
    *(uint8_t*)0x7fff001fedb3 = t384;
    *(uint8_t*)0x7fff001fedb2 = t385;
    *(uint8_t*)0x7fff001fedb1 = t386;
    *(uint64_t*)0x7fff001fedb0 = v4167;

    // 0x141a86562: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t387;
    *(uint8_t*)0x7fff001fed4e = t388;
    *(uint8_t*)0x7fff001fed4d = t389;
    *(uint8_t*)0x7fff001fed4c = t390;
    *(uint8_t*)0x7fff001fed4b = t391;
    *(uint8_t*)0x7fff001fed4a = t392;
    *(uint8_t*)0x7fff001fed49 = t393;
    *(uint64_t*)0x7fff001fed48 = v4180;

    // 0x141a86571: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t394;
    *(uint8_t*)0x7fff001fed6e = t395;
    *(uint8_t*)0x7fff001fed6d = t396;
    *(uint8_t*)0x7fff001fed6c = t397;
    *(uint8_t*)0x7fff001fed6b = t398;
    *(uint8_t*)0x7fff001fed6a = t399;
    *(uint8_t*)0x7fff001fed69 = t400;
    *(uint64_t*)0x7fff001fed68 = v4193;

    // 0x141a86580: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t401;
    *(uint8_t*)0x7fff001fed56 = t402;
    *(uint8_t*)0x7fff001fed55 = t403;
    *(uint8_t*)0x7fff001fed54 = t404;
    *(uint8_t*)0x7fff001fed53 = t405;
    *(uint8_t*)0x7fff001fed52 = t406;
    *(uint8_t*)0x7fff001fed51 = t407;
    *(uint64_t*)0x7fff001fed50 = v4206;

    // 0x141a86597: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t408;
    *(uint8_t*)0x7fff001feda6 = t409;
    *(uint8_t*)0x7fff001feda5 = t410;
    *(uint8_t*)0x7fff001feda4 = t411;
    *(uint8_t*)0x7fff001feda3 = t412;
    *(uint8_t*)0x7fff001feda2 = t413;
    *(uint8_t*)0x7fff001feda1 = t414;
    *(uint64_t*)0x7fff001feda0 = v4221;

    // 0x141a865a6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t415;
    *(uint8_t*)0x7fff001fed46 = t416;
    *(uint8_t*)0x7fff001fed45 = t417;
    *(uint8_t*)0x7fff001fed44 = t418;
    *(uint8_t*)0x7fff001fed43 = t419;
    *(uint8_t*)0x7fff001fed42 = t420;
    *(uint8_t*)0x7fff001fed41 = t421;
    *(uint64_t*)0x7fff001fed40 = v4234;

    // 0x141a865b5: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t422;
    *(uint8_t*)0x7fff001feca6 = t423;
    *(uint8_t*)0x7fff001feca5 = t424;
    *(uint8_t*)0x7fff001feca4 = t425;
    *(uint8_t*)0x7fff001feca3 = t426;
    *(uint8_t*)0x7fff001feca2 = t427;
    *(uint8_t*)0x7fff001feca1 = t428;
    *(uint64_t*)0x7fff001feca0 = v4247;

    // 0x141a865ca: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4262;

    // 0x141a865d2: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4275;

    // 0x141a865e3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4292;

    // 0x141a86681: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x8a;
    *(uint8_t*)0x7fff001fecde = 0x41;
    *(uint8_t*)0x7fff001fecdd = 0x42;
    *(uint8_t*)0x7fff001fecdc = 0x3a;
    *(uint8_t*)0x7fff001fecdb = 0x61;
    *(uint8_t*)0x7fff001fecda = 0x8b;
    *(uint8_t*)0x7fff001fecd9 = 0x15;
    *(uint64_t*)0x7fff001fecd8 = v4493;

    // 0x141a86692: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0xbb;
    *(uint8_t*)0x7fff001fed5e = 0x76;
    *(uint8_t*)0x7fff001fed5d = 0x72;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0x1f;
    *(uint8_t*)0x7fff001fed5a = 0x3c;
    *(uint8_t*)0x7fff001fed59 = 0xb4;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x141a8669c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4525;

    // 0x141a866c5: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t429;
    *(uint8_t*)0x7fff001fed3e = t430;
    *(uint8_t*)0x7fff001fed3d = t431;
    *(uint8_t*)0x7fff001fed3c = t432;
    *(uint8_t*)0x7fff001fed3b = t433;
    *(uint8_t*)0x7fff001fed3a = t434;
    *(uint8_t*)0x7fff001fed39 = t435;
    *(uint64_t*)0x7fff001fed38 = v4219;

    // 0x141a866d8: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3598;

    // 0x141a866f8: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x141a86755: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4765;

    // 0x141a86766: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4782;

    // 0x141a86794: cmp r9, rdi
    *(bytes<0>*)<sym> = v4668;

    // 0x141a867b7: cmp r13, rdi
    *(bytes<0>*)<sym> = v4723;

    // 0x141a867d9: cmp r15, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v4800;

    // 0x141a867dd: adc r10d, r11d
    *(bytes<0>*)<sym> = t436;

    // 0x141a867f0: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a867fd: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t437;
    *(uint8_t*)0x7fff001fecd6 = t438;
    *(uint8_t*)0x7fff001fecd5 = t439;
    *(uint8_t*)0x7fff001fecd4 = t440;
    *(uint8_t*)0x7fff001fecd3 = t441;
    *(uint8_t*)0x7fff001fecd2 = t442;
    *(uint8_t*)0x7fff001fecd1 = t443;
    *(uint64_t*)0x7fff001fecd0 = v5024;

    // 0x141a86873: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t444;
    *(uint8_t*)0x7fff001fecf6 = t445;
    *(uint8_t*)0x7fff001fecf5 = t446;
    *(uint8_t*)0x7fff001fecf4 = t447;
    *(uint8_t*)0x7fff001fecf3 = t448;
    *(uint8_t*)0x7fff001fecf2 = t449;
    *(uint8_t*)0x7fff001fecf1 = t450;
    *(uint64_t*)0x7fff001fecf0 = v5149;

    // 0x141a868b1: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xec;
    *(uint8_t*)0x7fff001fecce = 0x88;
    *(uint8_t*)0x7fff001feccd = 0x77;
    *(uint8_t*)0x7fff001feccc = 0x3a;
    *(uint8_t*)0x7fff001feccb = 0x95;
    *(uint8_t*)0x7fff001fecca = 0xaf;
    *(uint8_t*)0x7fff001fecc9 = 0x4a;
    *(uint64_t*)0x7fff001fecc8 = v5219;

    // 0x141a8694b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb7;
    *(uint8_t*)0x7fff001fed06 = 0x7c;
    *(uint8_t*)0x7fff001fed05 = 0xaf;
    *(uint8_t*)0x7fff001fed04 = 0xee;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x35;
    *(uint8_t*)0x7fff001fed01 = 0x3a;
    *(uint64_t*)0x7fff001fed00 = v5392;

    // 0x141a8696c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x7e;
    *(uint8_t*)0x7fff001fecfe = 0x2;
    *(uint8_t*)0x7fff001fecfd = 0x38;
    *(uint8_t*)0x7fff001fecfc = 0xdb;
    *(uint8_t*)0x7fff001fecfb = 0xcc;
    *(uint8_t*)0x7fff001fecfa = 0xd2;
    *(uint8_t*)0x7fff001fecf9 = 0x90;
    *(uint64_t*)0x7fff001fecf8 = v5432;

    // 0x141a86999: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x141a869c7: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5352;

    // 0x141a86a02: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xdc;
    *(uint8_t*)0x7fff001fed0e = 0xec;
    *(uint8_t*)0x7fff001fed0d = 0xfd;
    *(uint8_t*)0x7fff001fed0c = 0x2;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0xab;
    *(uint8_t*)0x7fff001fed09 = 0x11;
    *(uint64_t*)0x7fff001fed08 = v5615;

    // 0x141a86a3b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5679;

    // 0x141a86b67: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6037;

    // 0x141a86b7a: and ecx, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x141a86b80: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v6066;

    // 0x141a86bb3: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t459;
    *(uint8_t*)0x7fff001fecee = t460;
    *(uint8_t*)0x7fff001feced = t461;
    *(uint8_t*)0x7fff001fecec = t462;
    *(uint8_t*)0x7fff001feceb = t463;
    *(uint8_t*)0x7fff001fecea = t464;
    *(uint8_t*)0x7fff001fece9 = t465;
    *(uint64_t*)0x7fff001fece8 = v6137;

    // 0x141a86bfe: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6229;

    // 0x141a86c37: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6306;

    // 0x141a86c42: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v6323;

    // 0x141a86c4a: mov eax, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141a86c4c: and eax, 0x101ac5
    *(bytes<0>*)<sym> = t474;

    // 0x141a86c51: add eax, eax
    *(bytes<0>*)<sym> = t475;

    // 0x141a86c58: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t476;

    // 0x141a86c61: and edi, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x141a86c64: neg eax
    *(bytes<0>*)<sym> = t478;

    // 0x141a86c66: add eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x141a86c68: add eax, 0x1101ac5
    *(bytes<0>*)<sym> = t480;

    // 0x141a86c6d: and eax, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x141a86c77: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v6416;

    // 0x141a86c85: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t489;
    *(uint8_t*)0x7fff001fee2e = t490;
    *(uint8_t*)0x7fff001fee2d = t491;
    *(uint8_t*)0x7fff001fee2c = t492;
    *(uint8_t*)0x7fff001fee2b = t493;
    *(uint8_t*)0x7fff001fee2a = t494;
    *(uint8_t*)0x7fff001fee29 = t495;
    *(uint64_t*)0x7fff001fee28 = v6438;

    // 0x141a86c89: mov edx, r9d
    *(bytes<0>*)<sym> = t496;

    // 0x141a86c8c: and edx, 0x1825b59
    *(bytes<0>*)<sym> = t497;

    // 0x141a86c95: cmp edi, esi
    *(bytes<0>*)<sym> = t498;

    // 0x141a86c9d: cmp eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x141a86ca3: lea r12d, [r9 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x141a86cad: lea edi, [r12 + r15]
    *(bytes<0>*)<sym> = t501;

    // 0x141a86cb4: sub edi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141a86cb6: sub edi, esi
    *(bytes<0>*)<sym> = t503;

    // 0x141a86cc2: and r11d, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x141a86cc5: and r14d, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x141a86ccf: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t506;
    *(uint8_t*)0x7fff001fed16 = t507;
    *(uint8_t*)0x7fff001fed15 = t508;
    *(uint8_t*)0x7fff001fed14 = t509;
    *(uint8_t*)0x7fff001fed13 = t510;
    *(uint8_t*)0x7fff001fed12 = t511;
    *(uint8_t*)0x7fff001fed11 = t512;
    *(uint64_t*)0x7fff001fed10 = v6563;

    // 0x141a86cdd: mov edi, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x141a86ce0: and edi, 0x16dd
    *(bytes<0>*)<sym> = t514;

    // 0x141a86ce9: cmp r11d, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141a86cf3: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = t516;

    // 0x141a86cfe: and r15d, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x141a86d01: or r15d, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x141a86d04: add edx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x141a86d06: neg edx
    *(bytes<0>*)<sym> = t520;

    // 0x141a86d0b: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t521;

    // 0x141a86d15: and r9d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x141a86d1a: cmp r14d, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x141a86d20: or edx, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x141a86d23: add edx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x141a86d25: add r15d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x141a86d28: sub r15d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x141a86d2b: add r15d, 0x2b6e
    *(bytes<0>*)<sym> = t528;

    // 0x141a86d8c: mov eax, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141a86d8e: and eax, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x141a86d91: lea edi, [rdx + r10]
    *(bytes<0>*)<sym> = t531;

    // 0x141a86d95: add eax, eax
    *(bytes<0>*)<sym> = t532;

    // 0x141a86d9a: sub edi, eax
    *(bytes<0>*)<sym> = t533;

    // 0x141a86da6: and edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t534;

    // 0x141a86dc0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6933;

    // 0x141a86dee: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t535;
    *(uint8_t*)0x7fff001fed1e = t536;
    *(uint8_t*)0x7fff001fed1d = t537;
    *(uint8_t*)0x7fff001fed1c = t538;
    *(uint8_t*)0x7fff001fed1b = t539;
    *(uint8_t*)0x7fff001fed1a = t540;
    *(uint8_t*)0x7fff001fed19 = t541;
    *(uint64_t*)0x7fff001fed18 = v7015;

    // 0x141a86df5: mov r15d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141a86dfd: and r15d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x141a86e00: and r13d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x141a86e03: and r10d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141a86e0d: mov edi, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x141a86e10: and edi, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x141a86e12: add r12d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t548;

    // 0x141a86e19: cmp r15d, r13d
    *(bytes<0>*)<sym> = t549;

    // 0x141a86e23: cmp r10d, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x141a86e2a: add r12d, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x141a86e30: and r13d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x141a86e33: sub r12d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x141a86e36: sub r12d, r15d
    *(bytes<0>*)<sym> = t554;

    // 0x141a86e39: and ebx, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x141a86e3c: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = t556;
    *(uint8_t*)0x7fff001fed66 = t557;
    *(uint8_t*)0x7fff001fed65 = t558;
    *(uint8_t*)0x7fff001fed64 = t559;
    *(uint32_t*)0x7fff001fed64 = v7163;

    // 0x141a86e49: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t560;
    *(uint8_t*)0x7fff001fee2e = t561;
    *(uint8_t*)0x7fff001fee2d = t562;
    *(uint8_t*)0x7fff001fee2c = t563;
    *(uint8_t*)0x7fff001fee2b = t564;
    *(uint8_t*)0x7fff001fee2a = t565;
    *(uint8_t*)0x7fff001fee29 = t566;
    *(uint64_t*)0x7fff001fee28 = v7185;

    // 0x141a86e54: and r12d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x141a86e60: cmp edi, r13d
    *(bytes<0>*)<sym> = t568;

    // 0x141a86e7b: mov qword ptr [r10 + rdi], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7248;

    // 0x141a86e83: add r10d, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x141a86e88: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t570;

    // 0x141a86e93: and edi, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x141a86e96: or edi, eax
    *(bytes<0>*)<sym> = t572;

    // 0x141a86e9a: cmp dword ptr [rbp - 0xcc], r13d
    *(bytes<0>*)<sym> = t573;

    // 0x141a86ea4: add edx, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x141a86ea7: neg edx
    *(bytes<0>*)<sym> = t575;

    // 0x141a86eab: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t576;

    // 0x141a86eb4: and ebx, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x141a86eb7: or ebx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x141a86eb9: add ebx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x141a86ebc: add r8d, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t580;

    // 0x141a86ec3: add r8d, edi
    *(bytes<0>*)<sym> = t581;

    // 0x141a86ec6: sub r8d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x141a86ee1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t583;
    *(uint8_t*)0x7fff001fee2e = t584;
    *(uint8_t*)0x7fff001fee2d = t585;
    *(uint8_t*)0x7fff001fee2c = t586;
    *(uint8_t*)0x7fff001fee2b = t587;
    *(uint8_t*)0x7fff001fee2a = t588;
    *(uint8_t*)0x7fff001fee29 = t589;
    *(uint64_t*)0x7fff001fee28 = v7427;

    // 0x141a86f4f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7574;

    // 0x141a86f60: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t594;
    *(uint8_t*)0x7fff001fedaa = t595;
    *(uint8_t*)0x7fff001feda9 = t596;
    *(uint64_t*)0x7fff001feda8 = v7594;

    // 0x141a86f6a: mov eax, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x141a86f88: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t598;
    *(uint8_t*)0x7fff001fed96 = t599;
    *(uint8_t*)0x7fff001fed95 = t600;
    *(uint8_t*)0x7fff001fed94 = t601;
    *(uint8_t*)0x7fff001fed93 = t602;
    *(uint8_t*)0x7fff001fed92 = t603;
    *(uint8_t*)0x7fff001fed91 = t604;
    *(uint64_t*)0x7fff001fed90 = v7653;

    // 0x141a86f92: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7671;

    // 0x141a86fa0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t605;
    *(uint8_t*)0x7fff001feda6 = t606;
    *(uint8_t*)0x7fff001feda5 = t607;
    *(uint8_t*)0x7fff001feda4 = t608;
    *(uint8_t*)0x7fff001feda3 = t609;
    *(uint8_t*)0x7fff001feda2 = t610;
    *(uint8_t*)0x7fff001feda1 = t611;
    *(uint64_t*)0x7fff001feda0 = v7695;

    // 0x141a86fc1: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffffffd8;

    // 0x141a86fd5: mov ecx, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x141a86ffa: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7802;

    // 0x141a87004: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t612;
    *(uint8_t*)0x7fff001fedce = t613;
    *(uint8_t*)0x7fff001fedcd = t614;
    *(uint8_t*)0x7fff001fedcc = t615;
    *(uint8_t*)0x7fff001fedcb = t616;
    *(uint8_t*)0x7fff001fedca = t617;
    *(uint8_t*)0x7fff001fedc9 = t618;
    *(uint64_t*)0x7fff001fedc8 = v7838;

    // 0x141a87044: or eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141a87046: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t619;

    // 0x141a87057: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7779;

    // 0x141a87065: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v7931;

    // 0x141a8706f: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t620;
    *(uint8_t*)0x7fff001fedd6 = t621;
    *(uint8_t*)0x7fff001fedd5 = t622;
    *(uint8_t*)0x7fff001fedd4 = t623;
    *(uint8_t*)0x7fff001fedd3 = t624;
    *(uint8_t*)0x7fff001fedd2 = t625;
    *(uint8_t*)0x7fff001fedd1 = t626;
    *(uint64_t*)0x7fff001fedd0 = v7950;

    // 0x141a87078: mov r9d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141a8707b: and r9d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x141a8707e: and ebx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x141a8708d: mov r15d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141a87090: and r15d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x141a8709a: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t629;

    // 0x141a8709e: or eax, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x141a870a2: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a870ac: cmp r10d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x141a870b9: and ebx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x141a870be: sub r14d, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x141a870c1: and esi, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x141a870d6: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8139;

    // 0x141a870dd: or edx, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x141a870e0: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint32_t*)0x7fff001fee1c = v8159;

    // 0x141a870e5: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a87103: mov qword ptr [r15 + r13], r14
    *(uint8_t*)0x7fff001ff00f = t640;
    *(uint8_t*)0x7fff001ff00e = t641;
    *(uint8_t*)0x7fff001ff00d = t642;
    *(uint8_t*)0x7fff001ff00c = t643;
    *(uint8_t*)0x7fff001ff00b = t644;
    *(uint8_t*)0x7fff001ff00a = t645;
    *(uint8_t*)0x7fff001ff009 = t646;
    *(uint64_t*)0x7fff001ff008 = v8195;

    // 0x141a8710c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a8711e: cmp esi, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x141a8712b: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v8263;

    // 0x141a8712f: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t655;
    *(uint8_t*)0x7fff001fee4e = t656;
    *(uint8_t*)0x7fff001fee4d = t657;
    *(uint8_t*)0x7fff001fee4c = t658;
    *(uint8_t*)0x7fff001fee4b = t659;
    *(uint8_t*)0x7fff001fee4a = t660;
    *(uint8_t*)0x7fff001fee49 = t661;
    *(uint64_t*)0x7fff001fee48 = v7545;

    // 0x141a8713a: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t662;
    *(uint8_t*)0x7fff001fee76 = t663;
    *(uint8_t*)0x7fff001fee75 = t664;
    *(uint8_t*)0x7fff001fee74 = t665;
    *(uint8_t*)0x7fff001fee73 = t666;
    *(uint8_t*)0x7fff001fee72 = t667;
    *(uint8_t*)0x7fff001fee71 = t668;
    *(uint64_t*)0x7fff001fee70 = v8287;

    // 0x141a87145: mov qword ptr [r13 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8300;

    // 0x141a8714d: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t669;
    *(uint8_t*)0x7fff001fee96 = t670;
    *(uint8_t*)0x7fff001fee95 = t671;
    *(uint8_t*)0x7fff001fee94 = t672;
    *(uint8_t*)0x7fff001fee93 = t673;
    *(uint8_t*)0x7fff001fee92 = t674;
    *(uint8_t*)0x7fff001fee91 = t675;
    *(uint64_t*)0x7fff001fee90 = v8313;

    // 0x141a87154: add eax, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x141a87157: neg eax
    *(bytes<0>*)<sym> = t677;

    // 0x141a8715b: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t678;

    // 0x141a87163: and edx, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x141a87166: or edx, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x141a87168: add edx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t681;

    // 0x141a8716f: add eax, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x141a87175: sub eax, edx
    *(bytes<0>*)<sym> = t682;

    // 0x141a871b8: mov qword ptr [r13 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v8487;

    // 0x141a8730c: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t690;
    *(uint8_t*)0x7fff001fef36 = t691;
    *(uint8_t*)0x7fff001fef35 = t692;
    *(uint8_t*)0x7fff001fef34 = t693;
    *(uint8_t*)0x7fff001fef33 = t694;
    *(uint8_t*)0x7fff001fef32 = t695;
    *(uint8_t*)0x7fff001fef31 = t696;
    *(uint64_t*)0x7fff001fef30 = v8847;

    // 0x141a87361: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t697;
    *(uint8_t*)0x7fff001fef3e = t698;
    *(uint8_t*)0x7fff001fef3d = t699;
    *(uint8_t*)0x7fff001fef3c = t700;
    *(uint8_t*)0x7fff001fef3b = t701;
    *(uint8_t*)0x7fff001fef3a = t702;
    *(uint8_t*)0x7fff001fef39 = t703;
    *(uint64_t*)0x7fff001fef38 = v8961;

    // 0x141a87381: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t704;
    *(uint8_t*)0x7fff001fef46 = t705;
    *(uint8_t*)0x7fff001fef45 = t706;
    *(uint8_t*)0x7fff001fef44 = t707;
    *(uint8_t*)0x7fff001fef43 = t708;
    *(uint8_t*)0x7fff001fef42 = t709;
    *(uint8_t*)0x7fff001fef41 = t710;
    *(uint64_t*)0x7fff001fef40 = v8996;

    // 0x141a873de: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t711;
    *(uint8_t*)0x7fff001fef66 = t712;
    *(uint8_t*)0x7fff001fef65 = t713;
    *(uint8_t*)0x7fff001fef64 = t714;
    *(uint8_t*)0x7fff001fef63 = t715;
    *(uint8_t*)0x7fff001fef62 = t716;
    *(uint8_t*)0x7fff001fef61 = t717;
    *(uint64_t*)0x7fff001fef60 = v9101;

    // 0x141a87432: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t718;
    *(uint8_t*)0x7fff001fef9e = t719;
    *(uint8_t*)0x7fff001fef9d = t720;
    *(uint8_t*)0x7fff001fef9c = t721;
    *(uint8_t*)0x7fff001fef9b = t722;
    *(uint8_t*)0x7fff001fef9a = t723;
    *(uint8_t*)0x7fff001fef99 = t724;
    *(uint64_t*)0x7fff001fef98 = v9182;

    // 0x141a87510: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t725;
    *(uint8_t*)0x7fff001fefb6 = t726;
    *(uint8_t*)0x7fff001fefb5 = t727;
    *(uint8_t*)0x7fff001fefb4 = t728;
    *(uint8_t*)0x7fff001fefb3 = t729;
    *(uint8_t*)0x7fff001fefb2 = t730;
    *(uint8_t*)0x7fff001fefb1 = t731;
    *(uint64_t*)0x7fff001fefb0 = v9409;

    // 0x141a87543: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t732;
    *(uint8_t*)0x7fff001fefde = t733;
    *(uint8_t*)0x7fff001fefdd = t734;
    *(uint8_t*)0x7fff001fefdc = t735;
    *(uint8_t*)0x7fff001fefdb = t736;
    *(uint8_t*)0x7fff001fefda = t737;
    *(uint8_t*)0x7fff001fefd9 = t738;
    *(uint64_t*)0x7fff001fefd8 = v9468;

    // 0x140494730: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x140494735;

    // 0x14049473d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x140494741;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;
```
