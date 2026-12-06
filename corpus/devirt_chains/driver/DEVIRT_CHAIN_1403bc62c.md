# Devirtualized pseudocode — chain driver_1403bc62c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc62c` |
| seed | `0x6d661688b2334187` |
| insns_emulated | `3461` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x129c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 957 |
| raw mem_writes | 5943 |
| stmts after lifting | 2220 |
| constant-only writes before fold | 1222 |
| constant-only writes after fold  | 1222 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x129e
```

## CSE common sub-expressions

```
    t1 = (v3742 & v3727)
    t2 = (v3740 >> 0x1e)
    t3 = (v3778 & v3727)
    t4 = (v3919 >> 0x3c)
    t5 = (v3905 & v3969)
    t6 = (v3996 >> 0x24)
    t7 = (v3884 >> 0x23)
    t8 = zext<?>(v4145)
    t9 = (v3907 & v4162)
   t10 = (v4179 << 0x24)
   t11 = (v4187 | v4164)
   t12 = (v4194 - v4214)
   t13 = (v4230 + v4222)
   t14 = (v4251 - v4259)
   t15 = (v4271 + v4263)
   t16 = (v4259 + v4214)
   t17 = (v4289 + v4281)
   t18 = (v5328 ^ v5326)
   t19 = (v5330 * v5326)
   t20 = (v5341 >> 0x3c)
   t21 = (v5350 >> 0x20)
   t22 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t23 = (v5359 ^ v5337)
   t24 = (v5375 ^ v5373)
   t25 = (v5377 * v5373)
   t26 = (v5388 >> 0x3c)
   t27 = (v5397 >> 0x20)
   t28 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t29 = (v5366 * v5326)
   t30 = (v5406 ^ v5384)
   t31 = (v5417 * v5373)
   t32 = (v5424 ^ v5413)
   t33 = (v5437 ^ v5435)
   t34 = (v5439 * v5435)
   t35 = (v5450 >> 0x3c)
   t36 = (v5459 >> 0x20)
   t37 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t38 = (v5475 ^ v5428)
   t39 = (v5468 ^ v5446)
   t40 = (v5484 * v5435)
   t41 = (v5491 ^ v5413)
   t42 = (v5502 ^ v5495)
   t43 = (v5504 | v5477)
   t44 = (v5520 ^ v5518)
   t45 = (v5522 * v5518)
   t46 = (v5533 >> 0x3c)
   t47 = (v5542 >> 0x20)
   t48 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t49 = (v5551 ^ v5529)
   t50 = (v5558 * v5518)
   t51 = (v5565 ^ v5413)
   t52 = (v5576 ^ v5569)
   t53 = (v5578 | v5511)
   t54 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
   t55 = (v4711 ^ v5641)
   t56 = (v5643 * v5641)
   t57 = (v5654 >> 0x3c)
   t58 = (v5663 >> 0x20)
   t59 = (v5665 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
   t60 = zext<?>(v5679)
   t61 = (v5672 ^ v5650)
   t62 = (v5700 * v5641)
   t63 = (v5707 ^ v5413)
   t64 = (v5729 - v5318)
   t65 = (v5731 - v5619)
   t66 = (v5789 + v5739)
   t67 = (v5791 * v5687)
   t68 = (v5619 + v6018)
   t69 = (v6035 + v5318)
   t70 = (v6045 - v6037)
   t71 = (v6158 - v6018)
   t72 = (v6182 + v6174)
   t73 = (v6037 + v4683)
   t74 = (v6200 + v6214)
   t75 = (v6351 - v6343)
   t76 = (v6339 + v6363)
   t77 = (v6273 - v6367)
   t78 = (v6385 * v6387)
   t79 = (v6395 - v6343)
   t80 = (v6402 - v6375)
   t81 = (v6410 - v6389)
   t82 = (v6426 + v6418)
   t83 = (v6375 + v6343)
   t84 = (v6377 - v6389)
   t85 = (v6436 + v6389)
   t86 = (v6527 - v6525)
   t87 = (v6539 | v6387)
   t88 = (v6546 | v6308)
   t89 = (v6560 * v6529)
   t90 = -(v6525)
   t91 = (v6525 + v6578)
   t92 = (v6584 - v6578)
   t93 = (v6529 - v6578)
   t94 = zext<?>(v6667)
   t95 = zext<?>(v6675)
   t96 = zext<?>(v6690)
   t97 = zext<?>(v6693)
   t98 = zext<?>(v6701)
   t99 = (v6725 >> 0x15)
  t100 = zext<?>(v6734)
  t101 = zext<?>(v6737)
  t102 = zext<?>(v6745)
  t103 = zext<?>(v6748)
  t104 = concat(0x0, (((~(v6782) & ~(v6786)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6815)
  t106 = (v6816 << 0x15)
  t107 = zext<?>(v6840)
  t108 = zext<?>(v6848)
  t109 = (v6665 >> 0x2a)
  t110 = zext<?>(v6863)
  t111 = zext<?>(v6866)
  t112 = zext<?>(v6888)
  t113 = zext<?>(v6891)
  t114 = concat(0x0, (((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6997)
  t116 = zext<?>(v7000)
  t117 = zext<?>(v7009)
  t118 = concat(0x0, ((v7030 == 1) ? 0x1 : 0x0))
  t119 = (v7034 & v6833)
  t120 = zext<?>(v7043)
  t121 = zext<?>(v7046)
  t122 = zext<?>(v7054)
  t123 = zext<?>(v7072)
  t124 = zext<?>(v7088)
  t125 = zext<?>(v7097)
  t126 = (v7089 << 0x2a)
  t127 = (v7036 | v7105)
  t128 = (v7128 >> 0x3f)
  t129 = zext<?>(v7137)
  t130 = concat(extract<63:8>(v7138), extract<7:0>(v7130))
  t131 = concat(extract<63:8>(v7147), (extract<7:0>(v7147) ^ extract<7:0>(v7130)))
  t132 = concat(extract<63:8>(v7147), 0x0)
  t133 = concat(extract<63:8>(v7138), 0x1)
  t134 = concat(extract<63:8>(v7138), 0x0)
  t135 = concat(extract<63:8>(v7138), (extract<7:0>(v7147) ^ extract<7:0>(v7130)))
  t136 = concat(0x0, (((~(v7227) & ~(v7231)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v7030 == 1) ? 0x1 : 0x0) & v6794))
  t138 = concat(0x0, ((((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0) | (((v7030 == 1) ? 0x1 : 0x0) & v6794)))
  t139 = zext<?>(v7290)
  t140 = zext<?>(v7299)
  t141 = concat(extract<63:8>(v7261), ((v7313 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v7261), (((v7313 == 1) ? 0x1 : 0x0) & ((((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0) | (((v7030 == 1) ? 0x1 : 0x0) & v6794))))
  t143 = concat(extract<63:8>(v7261), ((((v7313 == 1) ? 0x1 : 0x0) & ((((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0) | (((v7030 == 1) ? 0x1 : 0x0) & v6794))) | (((~(v7227) & ~(v7231)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v7261), (((((v7313 == 1) ? 0x1 : 0x0) & ((((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0) | (((v7030 == 1) ? 0x1 : 0x0) & v6794))) | (((~(v7227) & ~(v7231)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7147) ^ extract<7:0>(v7130))))
  t145 = zext<?>(v7339)
  t146 = (v7340 << 0x3f)
  t147 = ((extract<0:0>((v7112 >> 0x3f)) == 0) ? v7112 : (v7112 & (v7112 - 0x8000000000000000)))
  t148 = (v7350 | v7342)
  t149 = (v7386 * v7394)
  t150 = (v7462 * v7394)
  t151 = (v7485 | v7476)
  t152 = (v7492 | v7420)
  t153 = (v7522 - v7359)
  t154 = (v7524 * v7515)
  t155 = (v7532 + v7359)
  t156 = -(v7600)
  t157 = (v7602 * v7591)
  t158 = (v7610 + v7600)
  t159 = (v7635 - v7633)
  t160 = (v7499 | v7410)
  t161 = (v7645 * v7637)
  t162 = (v7652 + v7633)
  t163 = (v7687 * v7679)
  t164 = (v7693 - v7689)
  t165 = (v7709 + v7701)
  t166 = (v7679 - v7689)
  t167 = (v7784 - v7396)
  t168 = (v7800 + v7792)
  t169 = (v7396 + v7365)
  t170 = (v7818 + v7810)
  t171 = (v7853 + v5711)
  t172 = (v7450 - v7470)
  t173 = (v7894 + v7886)
  t174 = (v7908 + v7916)
  t175 = (v7946 + v7470)
  t176 = (v7978 + v7970)
  t177 = (v7980 + v6224)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3740)
  t263 = extract<55:48>(v3740)
  t264 = extract<47:40>(v3740)
  t265 = extract<39:32>(v3740)
  t266 = extract<31:24>(v3740)
  t267 = extract<23:16>(v3740)
  t268 = extract<15:8>(v3740)
  t269 = (extract<31:0>(v3998) + zext<?>(v4139))
  t270 = extract<63:56>(v4194)
  t271 = extract<55:48>(v4194)
  t272 = extract<47:40>(v4194)
  t273 = extract<39:32>(v4194)
  t274 = extract<31:24>(v4194)
  t275 = extract<23:16>(v4194)
  t276 = extract<15:8>(v4194)
  t277 = extract<63:56>(v4303)
  t278 = extract<55:48>(v4303)
  t279 = extract<47:40>(v4303)
  t280 = extract<39:32>(v4303)
  t281 = extract<31:24>(v4303)
  t282 = extract<23:16>(v4303)
  t283 = extract<15:8>(v4303)
  t284 = extract<63:56>(v4698)
  t285 = extract<55:48>(v4698)
  t286 = extract<47:40>(v4698)
  t287 = extract<39:32>(v4698)
  t288 = extract<31:24>(v4698)
  t289 = extract<23:16>(v4698)
  t290 = extract<15:8>(v4698)
  t291 = extract<63:56>(v4713)
  t292 = extract<55:48>(v4713)
  t293 = extract<47:40>(v4713)
  t294 = extract<39:32>(v4713)
  t295 = extract<31:24>(v4713)
  t296 = extract<23:16>(v4713)
  t297 = extract<15:8>(v4713)
  t298 = extract<63:56>(v4726)
  t299 = extract<55:48>(v4726)
  t300 = extract<47:40>(v4726)
  t301 = extract<39:32>(v4726)
  t302 = extract<31:24>(v4726)
  t303 = extract<23:16>(v4726)
  t304 = extract<15:8>(v4726)
  t305 = extract<63:56>(v4739)
  t306 = extract<55:48>(v4739)
  t307 = extract<47:40>(v4739)
  t308 = extract<39:32>(v4739)
  t309 = extract<31:24>(v4739)
  t310 = extract<23:16>(v4739)
  t311 = extract<15:8>(v4739)
  t312 = extract<63:56>(v4752)
  t313 = extract<55:48>(v4752)
  t314 = extract<47:40>(v4752)
  t315 = extract<39:32>(v4752)
  t316 = extract<31:24>(v4752)
  t317 = extract<23:16>(v4752)
  t318 = extract<15:8>(v4752)
  t319 = extract<63:56>(v4765)
  t320 = extract<55:48>(v4765)
  t321 = extract<47:40>(v4765)
  t322 = extract<39:32>(v4765)
  t323 = extract<31:24>(v4765)
  t324 = extract<23:16>(v4765)
  t325 = extract<15:8>(v4765)
  t326 = extract<63:56>(v4778)
  t327 = extract<55:48>(v4778)
  t328 = extract<47:40>(v4778)
  t329 = extract<39:32>(v4778)
  t330 = extract<31:24>(v4778)
  t331 = extract<23:16>(v4778)
  t332 = extract<15:8>(v4778)
  t333 = (extract<31:0>(v5639) & 0x1)
  t334 = extract<63:56>(v5680)
  t335 = extract<55:48>(v5680)
  t336 = extract<47:40>(v5680)
  t337 = extract<39:32>(v5680)
  t338 = extract<31:24>(v5679)
  t339 = extract<23:16>(v5679)
  t340 = extract<15:8>(v5679)
  t341 = extract<63:56>(v5711)
  t342 = extract<55:48>(v5711)
  t343 = extract<47:40>(v5711)
  t344 = extract<39:32>(v5711)
  t345 = extract<31:24>(v5711)
  t346 = extract<23:16>(v5711)
  t347 = extract<15:8>(v5711)
  t348 = extract<63:56>(v6224)
  t349 = extract<55:48>(v6224)
  t350 = extract<47:40>(v6224)
  t351 = extract<39:32>(v6224)
  t352 = extract<31:24>(v6224)
  t353 = extract<23:16>(v6224)
  t354 = extract<15:8>(v6224)
  t355 = extract<63:56>(v6506)
  t356 = extract<55:48>(v6506)
  t357 = extract<47:40>(v6506)
  t358 = extract<39:32>(v6506)
  t359 = extract<31:24>(v6506)
  t360 = extract<23:16>(v6506)
  t361 = extract<15:8>(v6506)
  t362 = extract<63:56>(v6560)
  t363 = extract<55:48>(v6560)
  t364 = extract<47:40>(v6560)
  t365 = extract<39:32>(v6560)
  t366 = extract<31:24>(v6560)
  t367 = extract<23:16>(v6560)
  t368 = extract<15:8>(v6560)
  t369 = extract<63:56>(v6642)
  t370 = extract<55:48>(v6642)
  t371 = extract<47:40>(v6642)
  t372 = extract<39:32>(v6642)
  t373 = extract<31:24>(v6642)
  t374 = extract<23:16>(v6642)
  t375 = extract<15:8>(v6642)
  t376 = extract<31:0>(v6665)
  t377 = (v6690 & 0x1fffff)
  t378 = (v6675 & 0x1fffff)
  t379 = extract<31:0>(v6727)
  t380 = (v6734 & 0x1fffff)
  t381 = -(v6701)
  t382 = extract<31:0>(v6788)
  t383 = -(extract<31:0>(v6788))
  t384 = (v6745 & 0x1fffff)
  t385 = (v6815 & 0x1fffff)
  t386 = extract<31:0>(v6856)
  t387 = (v6863 & 0x1fffff)
  t388 = extract<31:24>(v6866)
  t389 = extract<23:16>(v6866)
  t390 = extract<15:8>(v6866)
  t391 = (v6848 - v6840)
  t392 = extract<63:56>(v6984)
  t393 = extract<55:48>(v6984)
  t394 = extract<47:40>(v6984)
  t395 = extract<39:32>(v6984)
  t396 = extract<31:24>(v6984)
  t397 = extract<23:16>(v6984)
  t398 = extract<15:8>(v6984)
  t399 = (v6748 + v6997)
  t400 = -(v7000)
  t401 = (v7009 & 0x1fffff)
  t402 = extract<31:0>(v7032)
  t403 = (v7043 & v6997)
  t404 = (v7046 | extract<31:0>(v6978))
  t405 = (v6888 & 0x1fffff)
  t406 = -(v7054)
  t407 = (0x1fffff & v7088)
  t408 = extract<31:0>(v7130)
  t409 = (v7097 - v7072)
  t410 = extract<63:56>(v7235)
  t411 = extract<55:48>(v7235)
  t412 = extract<47:40>(v7235)
  t413 = extract<39:32>(v7235)
  t414 = extract<31:24>(v7235)
  t415 = extract<23:16>(v7235)
  t416 = extract<15:8>(v7235)
  t417 = extract<63:56>(v7248)
  t418 = extract<55:48>(v7248)
  t419 = extract<47:40>(v7248)
  t420 = extract<39:32>(v7248)
  t421 = extract<31:24>(v7248)
  t422 = extract<23:16>(v7248)
  t423 = extract<15:8>(v7248)
  t424 = extract<63:56>(v7261)
  t425 = extract<55:48>(v7261)
  t426 = extract<47:40>(v7261)
  t427 = extract<39:32>(v7261)
  t428 = extract<31:24>(v7261)
  t429 = extract<23:16>(v7261)
  t430 = extract<15:8>(v7261)
  t431 = (v7054 + v6891)
  t432 = -(v7290)
  t433 = (v7299 & 0x1fffff)
  t434 = (((((v7313 == 1) ? 0x1 : 0x0) & ((((~(v6972) & ~(v6976)) == 1) ? 0x1 : 0x0) | (((v7030 == 1) ? 0x1 : 0x0) & v6794))) | (((~(v7227) & ~(v7231)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7147) ^ extract<7:0>(v7130)))
  t435 = zext<?>(v7338)
  t436 = extract<63:56>(v7536)
  t437 = extract<55:48>(v7536)
  t438 = extract<47:40>(v7536)
  t439 = extract<39:32>(v7536)
  t440 = extract<31:24>(v7536)
  t441 = extract<23:16>(v7536)
  t442 = extract<15:8>(v7536)
  t443 = extract<63:56>(v7614)
  t444 = extract<55:48>(v7614)
  t445 = extract<47:40>(v7614)
  t446 = extract<39:32>(v7614)
  t447 = extract<31:24>(v7614)
  t448 = extract<23:16>(v7614)
  t449 = extract<15:8>(v7614)
  t450 = extract<63:56>(v7656)
  t451 = extract<55:48>(v7656)
  t452 = extract<47:40>(v7656)
  t453 = extract<39:32>(v7656)
  t454 = extract<31:24>(v7656)
  t455 = extract<23:16>(v7656)
  t456 = extract<15:8>(v7656)
  t457 = extract<63:56>(v7763)
  t458 = extract<55:48>(v7763)
  t459 = extract<47:40>(v7763)
  t460 = extract<39:32>(v7763)
  t461 = extract<31:24>(v7763)
  t462 = extract<23:16>(v7763)
  t463 = extract<15:8>(v7763)
  t464 = extract<63:56>(v7832)
  t465 = extract<55:48>(v7832)
  t466 = extract<47:40>(v7832)
  t467 = extract<39:32>(v7832)
  t468 = extract<31:24>(v7832)
  t469 = extract<23:16>(v7832)
  t470 = extract<15:8>(v7832)
  t471 = extract<63:56>(v7861)
  t472 = extract<55:48>(v7861)
  t473 = extract<47:40>(v7861)
  t474 = extract<39:32>(v7861)
  t475 = extract<31:24>(v7861)
  t476 = extract<23:16>(v7861)
  t477 = extract<15:8>(v7861)
  t478 = extract<7:0>(v8054)
  t479 = (0x2 * extract<7:0>(v8054))
  t480 = (0x3 * extract<7:0>(v8054))
  t481 = (0x4 * extract<7:0>(v8054))
  t482 = (0x5 * extract<7:0>(v8054))
  t483 = (0x6 * extract<7:0>(v8054))
  t484 = (0x7 * extract<7:0>(v8054))
  t485 = (0x8 * extract<7:0>(v8054))
  t486 = (0x9 * extract<7:0>(v8054))
  t487 = (0xa * extract<7:0>(v8054))
  t488 = (0xb * extract<7:0>(v8054))
  t489 = (0xc * extract<7:0>(v8054))
  t490 = (0xd * extract<7:0>(v8054))
  t491 = (0xe * extract<7:0>(v8054))
  t492 = (0xf * extract<7:0>(v8054))
  t493 = (0x10 * extract<7:0>(v8054))
  t494 = (0x11 * extract<7:0>(v8054))
  t495 = (0x12 * extract<7:0>(v8054))
  t496 = (0x13 * extract<7:0>(v8054))
  t497 = (0x14 * extract<7:0>(v8054))
  t498 = (0x15 * extract<7:0>(v8054))
  t499 = (0x16 * extract<7:0>(v8054))
  t500 = (0x17 * extract<7:0>(v8054))
  t501 = (0x18 * extract<7:0>(v8054))
  t502 = (0x19 * extract<7:0>(v8054))
  t503 = (0x1a * extract<7:0>(v8054))
  t504 = (0x1b * extract<7:0>(v8054))
  t505 = (0x1c * extract<7:0>(v8054))
  t506 = (0x1d * extract<7:0>(v8054))
  t507 = (0x1e * extract<7:0>(v8054))
  t508 = (0x1f * extract<7:0>(v8054))
  t509 = (0x20 * extract<7:0>(v8054))
  t510 = (0x21 * extract<7:0>(v8054))
  t511 = (0x22 * extract<7:0>(v8054))
  t512 = (0x23 * extract<7:0>(v8054))
  t513 = (0x24 * extract<7:0>(v8054))
  t514 = (0x25 * extract<7:0>(v8054))
  t515 = (0x26 * extract<7:0>(v8054))
  t516 = (0x27 * extract<7:0>(v8054))
  t517 = (0x28 * extract<7:0>(v8054))
  t518 = (0x29 * extract<7:0>(v8054))
  t519 = (0x2a * extract<7:0>(v8054))
  t520 = (0x2b * extract<7:0>(v8054))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ea2b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141755694: mov rbp, rsp
    rbp = v2783;

    // 0x14175569e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1417556a6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417556b2: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1417556e8: mov rsi, rax
    rsi = v2843;

    // 0x1417556eb: mov r9, rax
    r9 = v2843;

    // 0x1417556ee: xor rsi, rdx
    rsi = v2845;

    // 0x1417556f5: mov rcx, rsi
    rcx = v2858;

    // 0x1417556fc: mov rax, rsi
    rax = v2858;

    // 0x14175571a: mov rsi, r9
    rsi = v2849;

    // 0x14175571d: mov r15, r9
    r15 = v2849;

    // 0x141755720: xor rsi, rdx
    rsi = v2906;

    // 0x141755727: mov rcx, rsi
    rcx = v2919;

    // 0x14175572e: mov r9, rsi
    r9 = v2919;

    // 0x141755742: mov r14, r9
    r14 = v2955;

    // 0x14175575c: mov rdx, r15
    rdx = v2910;

    // 0x141755763: xor rdx, rax
    rdx = v2977;

    // 0x14175576a: mov rcx, rdx
    rcx = v2999;

    // 0x141755771: mov r9, rdx
    r9 = v2999;

    // 0x141755798: or rax, rsi
    rax = v2970;

    // 0x1417557a8: mov rsi, r15
    rsi = v2910;

    // 0x1417557ab: xor rsi, rax
    rsi = v3082;

    // 0x1417557b2: mov rcx, rsi
    rcx = v3093;

    // 0x1417557b9: mov r9, rsi
    r9 = v3093;

    // 0x1417557e8: imul rax, rcx
    rax = v3150;

    // 0x1417557ec: mov r15, rcx
    r15 = v3156;

    // 0x14175581a: mov rsi, rdx
    rsi = v3216;

    // 0x141755855: mov rcx, r11
    rcx = v3280;

    // 0x14175586e: mov rax, rdx
    rax = v3267;

    // 0x141755871: or rax, rsi
    rax = v3218;

    // 0x141755874: mov r14, rsi
    r14 = v3218;

    // 0x14175587b: imul rdi, rax
    rdi = v3300;

    // 0x1417558aa: imul r8, r15
    r8 = v3399;

    // 0x1417558b1: imul rdx, rax
    rdx = v3430;

    // 0x1417558d3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14175590c: imul rsi, r15
    rsi = v3527;

    // 0x141755913: imul rcx, r9
    rcx = v3565;

    // 0x14175593a: imul rsi, r14
    rsi = v3604;

    // 0x14175598b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x14175598f: mov r8, rdx
    r8 = v3729;

    // 0x141755995: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x14175599d: mov rdi, r15
    rdi = v3740;

    // 0x1417559a4: and rdi, rcx
    rdi = t1;

    // 0x1417559a7: mov r11, rdx
    r11 = v3729;

    // 0x1417559b1: shr r15, 0x1e
    r15 = t2;

    // 0x1417559b5: and r15, rcx
    r15 = t3;

    // 0x1417559b8: mov rcx, rdx
    rcx = v3729;

    // 0x1417559c2: mov r13, rdi
    r13 = v3755;

    // 0x1417559cd: mov rsi, r13
    rsi = v3811;

    // 0x1417559d4: add rsi, rdi
    rsi = v3807;

    // 0x1417559d7: mov r10, r15
    r10 = v3785;

    // 0x1417559de: mov r9, r12
    r9 = v2673;

    // 0x1417559e8: mov r12, r10
    r12 = v3834;

    // 0x1417559ef: add r12, rsi
    r12 = v3824;

    // 0x141755a02: mov r9, qword ptr [r9 + 0x120]
    r9 = v2057;

    // 0x141755a09: mov rax, r12
    rax = v3860;

    // 0x141755a0c: lea rdx, [r12 + r9]
    rdx = v3884;

    // 0x141755a13: add r12, r12
    r12 = v3890;

    // 0x141755a16: mov r14, rdx
    r14 = v3888;

    // 0x141755a19: sub rdx, r12
    rdx = v3888;

    // 0x141755a20: mov r11, qword ptr [rbp - 8]
    r11 = v3740;

    // 0x141755a24: shr r11, 0x3c
    r11 = t4;

    // 0x141755a30: mov r8, qword ptr [rbp - 0x30]
    r8 = v3708;

    // 0x141755a5c: and r14, r8
    r14 = t5;

    // 0x141755a5f: mov r11, r9
    r11 = v3884;

    // 0x141755a62: shr r11, 0x24
    r11 = t6;

    // 0x141755a66: mov r8, rbx
    r8 = v3877;

    // 0x141755a9a: shr r9, 0x23
    r9 = t7;

    // 0x141755aa8: adc r8d, r11d
    r8 = t8;

    // 0x141755aab: add r8d, ecx
    r8 = t8;

    // 0x141755ab8: and rdx, rcx
    rdx = t9;

    // 0x141755abe: sbb r8d, ebx
    r8 = t8;

    // 0x141755ac1: shl r8, 0x24
    r8 = t10;

    // 0x141755ac5: or r8, rdx
    r8 = t11;

    // 0x141755acf: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x141755ad9: sub r8, rax
    r8 = t12;

    // 0x141755ae6: add rdx, r8
    rdx = t13;

    // 0x141755af3: mov r15, qword ptr [rbp - 0x80]
    r15 = v2820;

    // 0x141755afd: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4232;

    // 0x141755b02: sub rcx, rdx
    rcx = t14;

    // 0x141755b0f: add rsi, rcx
    rsi = t15;

    // 0x141755b12: add rdx, rax
    rdx = t16;

    // 0x141755b1f: add rax, rdx
    rax = t17;

    // 0x141755b27: add rax, rsi
    rax = v4291;

    // 0x141755b31: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141755b38: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141755b4a: mov rsi, rax
    rsi = v4324;

    // 0x141755b4d: mov r11, rax
    r11 = v4324;

    // 0x141755b57: mov rcx, rsi
    rcx = v4339;

    // 0x141755b5e: mov rax, rsi
    rax = v4339;

    // 0x141755b72: mov r9, r11
    r9 = v4330;

    // 0x141755b7c: mov rcx, r9
    rcx = v4379;

    // 0x141755b83: mov r8, r9
    r8 = v4379;

    // 0x141755bb5: mov rdx, r11
    rdx = v4330;

    // 0x141755bbf: mov rcx, rdx
    rcx = v4458;

    // 0x141755bc6: mov rsi, rdx
    rsi = v4458;

    // 0x141755bf1: mov rsi, r11
    rsi = v4330;

    // 0x141755c02: mov rcx, rsi
    rcx = v4536;

    // 0x141755c09: mov rdi, rsi
    rdi = v4536;

    // 0x141755c3c: mov rsi, r11
    rsi = v4330;

    // 0x141755c46: mov rcx, rsi
    rcx = v4619;

    // 0x141755c4d: mov rdi, rsi
    rdi = v4619;

    // 0x141755c70: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141755c78: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x141755c7d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141755c86: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141755c8b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141755c9a: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141755ca9: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141755cb8: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141755cc7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141755cd3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141755cec: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3361;

    // 0x141755d05: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3458;

    // 0x141755d20: mov rsi, rcx
    rsi = v4812;

    // 0x141755d23: mov rdi, rcx
    rdi = v4812;

    // 0x141755d26: xor rsi, rax
    rsi = v4827;

    // 0x141755d2d: mov rcx, rsi
    rcx = v4840;

    // 0x141755d34: mov rdx, rsi
    rdx = v4840;

    // 0x141755d4b: mov r9, rdi
    r9 = v4831;

    // 0x141755d4e: mov r10, rdi
    r10 = v4831;

    // 0x141755d51: xor r9, rsi
    r9 = v4876;

    // 0x141755d58: mov rcx, r9
    rcx = v4889;

    // 0x141755d5f: mov rdi, r9
    rdi = v4889;

    // 0x141755d97: mov rsi, r10
    rsi = v4880;

    // 0x141755d9e: xor rsi, rdx
    rsi = v4969;

    // 0x141755da5: mov rcx, rsi
    rcx = v4991;

    // 0x141755dac: mov r9, rsi
    r9 = v4991;

    // 0x141755dcd: mov r8, rcx
    r8 = v5040;

    // 0x141755dde: mov rsi, r10
    rsi = v4880;

    // 0x141755de1: xor rsi, rdx
    rsi = v5060;

    // 0x141755de8: mov rcx, rsi
    rcx = v5071;

    // 0x141755def: mov r9, rsi
    r9 = v5071;

    // 0x141755e1f: mov r10, qword ptr [rbp - 0x70]
    r10 = v3237;

    // 0x141755e26: mov rdi, rcx
    rdi = v5163;

    // 0x141755e3a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2910;

    // 0x141755e3e: xor rsi, rax
    rsi = v5183;

    // 0x141755e45: mov rcx, rsi
    rcx = v5194;

    // 0x141755e4c: mov rdx, rsi
    rdx = v5194;

    // 0x141755e4f: mov r9, rsi
    r9 = v5194;

    // 0x141755e59: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3167;

    // 0x141755e7d: sub rcx, rbx
    rcx = v5274;

    // 0x141755e80: imul rcx, rdi
    rcx = v5276;

    // 0x141755e84: add rcx, rbx
    rcx = v5284;

    // 0x141755e97: imul r14, rsi
    r14 = v5306;

    // 0x141755ea8: mov rdi, r11
    rdi = v4711;

    // 0x141755eab: xor rdi, rsi
    rdi = t18;

    // 0x141755eae: imul rdi, rsi
    rdi = t19;

    // 0x141755eb2: mov rcx, rdi
    rcx = v5337;

    // 0x141755eb5: shr rcx, 0x3c
    rcx = t20;

    // 0x141755eb9: mov rdx, rdi
    rdx = v5337;

    // 0x141755ebc: shr rdx, 0x20
    rdx = t21;

    // 0x141755ec0: shr rdx, cl
    rdx = t22;

    // 0x141755ec3: xor rdx, rdi
    rdx = t23;

    // 0x141755ed0: mov r10, r11
    r10 = v4711;

    // 0x141755ed3: xor r10, r9
    r10 = t24;

    // 0x141755ed6: imul r10, r9
    r10 = t25;

    // 0x141755eda: mov rcx, r10
    rcx = v5384;

    // 0x141755edd: shr rcx, 0x3c
    rcx = t26;

    // 0x141755ee1: mov rdi, r10
    rdi = v5384;

    // 0x141755ee4: shr rdi, 0x20
    rdi = t27;

    // 0x141755ee8: shr rdi, cl
    rdi = t28;

    // 0x141755eeb: imul rdx, rsi
    rdx = t29;

    // 0x141755eef: xor rdi, r10
    rdi = t30;

    // 0x141755ef2: imul rdi, r9
    rdi = t31;

    // 0x141755ef6: xor rdi, rdx
    rdi = t32;

    // 0x141755f03: mov r9, r11
    r9 = v4711;

    // 0x141755f06: xor r9, rsi
    r9 = t33;

    // 0x141755f09: imul r9, rsi
    r9 = t34;

    // 0x141755f0d: mov rcx, r9
    rcx = v5446;

    // 0x141755f10: shr rcx, 0x3c
    rcx = t35;

    // 0x141755f14: mov r10, r9
    r10 = v5446;

    // 0x141755f17: shr r10, 0x20
    r10 = t36;

    // 0x141755f1b: shr r10, cl
    r10 = t37;

    // 0x141755f28: xor rcx, rdi
    rcx = t38;

    // 0x141755f2b: xor r10, r9
    r10 = t39;

    // 0x141755f2e: imul r10, rsi
    r10 = t40;

    // 0x141755f32: xor r10, rdx
    r10 = t41;

    // 0x141755f3f: xor rsi, r10
    rsi = t42;

    // 0x141755f42: or rsi, rcx
    rsi = t43;

    // 0x141755f4f: mov r9, r11
    r9 = v4711;

    // 0x141755f52: xor r9, rdi
    r9 = t44;

    // 0x141755f55: imul r9, rdi
    r9 = t45;

    // 0x141755f59: mov rcx, r9
    rcx = v5529;

    // 0x141755f5c: shr rcx, 0x3c
    rcx = t46;

    // 0x141755f60: mov r10, r9
    r10 = v5529;

    // 0x141755f63: shr r10, 0x20
    r10 = t47;

    // 0x141755f67: shr r10, cl
    r10 = t48;

    // 0x141755f6a: xor r10, r9
    r10 = t49;

    // 0x141755f6d: imul r10, rdi
    r10 = t50;

    // 0x141755f71: xor r10, rdx
    r10 = t51;

    // 0x141755f7e: xor rcx, r10
    rcx = t52;

    // 0x141755f84: mov r12, r15
    r12 = v4242;

    // 0x141755f87: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3218;

    // 0x141755f9e: imul r9, rax
    r9 = v5611;

    // 0x141755fa5: or rcx, rsi
    rcx = t53;

    // 0x141755fa8: sete r10b
    r10 = t54;

    // 0x141755fac: mov rbx, r10
    rbx = v5637;

    // 0x141755fb9: xor r11, rsi
    r11 = t55;

    // 0x141755fbc: imul r11, rsi
    r11 = t56;

    // 0x141755fc0: mov rcx, r11
    rcx = v5650;

    // 0x141755fc3: shr rcx, 0x3c
    rcx = t57;

    // 0x141755fc7: mov r10, r11
    r10 = v5650;

    // 0x141755fca: shr r10, 0x20
    r10 = t58;

    // 0x141755fce: shr r10, cl
    r10 = t59;

    // 0x141755fd1: and ebx, edi
    rbx = t60;

    // 0x141755fd3: mov r8, rbx
    r8 = v5680;

    // 0x141755fda: xor r10, r11
    r10 = t61;

    // 0x141755fdd: imul r10, rsi
    r10 = t62;

    // 0x141755fe1: xor r10, rdx
    r10 = t63;

    // 0x141755fe8: mov rsi, r10
    rsi = v5711;

    // 0x141755feb: sub rsi, r14
    rsi = t64;

    // 0x141755fee: sub rsi, r9
    rsi = t65;

    // 0x141755ffb: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x141755fff: mov r10, rax
    r10 = v5749;

    // 0x141756002: xor r10, rdi
    r10 = v5747;

    // 0x141756009: mov rcx, r10
    rcx = v5760;

    // 0x141756010: mov r15, r10
    r15 = v5760;

    // 0x141756024: add rdx, rsi
    rdx = t66;

    // 0x141756038: mov rdi, rax
    rdi = v5749;

    // 0x14175603b: xor rdi, rsi
    rdi = v5810;

    // 0x141756042: mov rcx, rdi
    rcx = v5821;

    // 0x141756049: mov r10, rdi
    r10 = v5821;

    // 0x141756074: mov r11, rax
    r11 = v5749;

    // 0x141756077: xor r11, r10
    r11 = v5877;

    // 0x14175607e: mov rcx, r11
    rcx = v5888;

    // 0x141756085: mov rdi, r11
    rdi = v5888;

    // 0x1417560a3: mov r11, rax
    r11 = v5749;

    // 0x1417560a6: xor r11, r10
    r11 = v5935;

    // 0x1417560ad: mov rcx, r11
    rcx = v5946;

    // 0x1417560b4: mov rbx, r11
    rbx = v5946;

    // 0x1417560e5: imul rdx, r8
    rdx = t67;

    // 0x1417560e9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3660;

    // 0x1417560f0: mov r11, r12
    r11 = v5587;

    // 0x1417560f6: lea r12, [r9 + rdx]
    r12 = t68;

    // 0x1417560fa: add r12, r14
    r12 = t69;

    // 0x141756107: sub rsi, r12
    rsi = t70;

    // 0x14175612b: mov r10, rax
    r10 = v5749;

    // 0x14175612e: xor r10, rdi
    r10 = v6079;

    // 0x141756135: mov rcx, r10
    rcx = v6090;

    // 0x14175613c: mov rax, r10
    rax = v6090;

    // 0x141756157: mov rcx, rax
    rcx = v6130;

    // 0x141756160: sub rcx, rdx
    rcx = t71;

    // 0x141756163: sub rcx, rsi
    rcx = v6166;

    // 0x141756170: add rax, rcx
    rax = t72;

    // 0x141756173: add r12, qword ptr [rbp - 8]
    r12 = t73;

    // 0x141756177: add r12, rsi
    r12 = v6192;

    // 0x14175617e: mov r15, r8
    r15 = v6072;

    // 0x14175618b: add r12, rcx
    r12 = t74;

    // 0x14175618e: add r12, rax
    r12 = v6216;

    // 0x141756195: mov rsi, r11
    rsi = v6026;

    // 0x1417561a0: mov r11, qword ptr [rbp - 0x98]
    r11 = v4795;

    // 0x1417561a7: mov rax, r11
    rax = v6262;

    // 0x1417561ad: sub r13, rax
    r13 = v4696;

    // 0x1417561b2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5120;

    // 0x1417561bd: mov r12, qword ptr [rbp - 0x20]
    r12 = v4956;

    // 0x1417561c4: mov r9, qword ptr [rbp - 0x50]
    r9 = v5227;

    // 0x1417561c8: mov rcx, r9
    rcx = v6308;

    // 0x1417561cb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3267;

    // 0x1417561d2: or rcx, rdi
    rcx = v6310;

    // 0x1417561d5: or rcx, r12
    rcx = v6314;

    // 0x1417561dc: imul rcx, r13
    rcx = v6273;

    // 0x1417561e0: add rax, rcx
    rax = v6339;

    // 0x1417561e3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4713;

    // 0x1417561ea: sub rdx, rax
    rdx = t75;

    // 0x1417561ed: mov r8, qword ptr [rbp - 0x40]
    r8 = v5591;

    // 0x1417561f1: imul rdx, r8
    rdx = v6353;

    // 0x1417561f5: add rcx, rdx
    rcx = t76;

    // 0x1417561f8: mov r10, rdx
    r10 = v6363;

    // 0x1417561fb: sub r13, rcx
    r13 = t77;

    // 0x1417561fe: mov rcx, r13
    rcx = v6377;

    // 0x141756201: mov r14, qword ptr [rbp - 0x18]
    r14 = v5680;

    // 0x141756205: imul rcx, r14
    rcx = t78;

    // 0x141756216: sub rdx, rax
    rdx = t79;

    // 0x141756219: sub rdx, r10
    rdx = t80;

    // 0x14175621c: sub rdx, rcx
    rdx = t81;

    // 0x141756229: add rsi, rdx
    rsi = t82;

    // 0x14175622c: add r10, rax
    r10 = t83;

    // 0x14175622f: sub r13, rcx
    r13 = t84;

    // 0x141756232: add r10, rcx
    r10 = t85;

    // 0x141756240: sub r13, rsi
    r13 = v6444;

    // 0x141756243: add r10, rsi
    r10 = v6452;

    // 0x141756251: add r10, r13
    r10 = v6483;

    // 0x14175625b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4765;

    // 0x14175625f: mov r13, qword ptr [rbp - 0x28]
    r13 = v4698;

    // 0x141756263: sub r13, rdx
    r13 = t86;

    // 0x141756266: mov rax, r8
    rax = v6361;

    // 0x141756269: or rax, rdi
    rax = v6537;

    // 0x14175626c: or rax, r14
    rax = t87;

    // 0x14175626f: or rax, r9
    rax = t88;

    // 0x141756272: or rax, r12
    rax = v6553;

    // 0x141756279: imul rax, r13
    rax = t89;

    // 0x14175627d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2807;

    // 0x141756281: sub rcx, rdx
    rcx = t90;

    // 0x141756284: add rdx, rax
    rdx = t91;

    // 0x141756287: sub rcx, rax
    rcx = t92;

    // 0x14175628a: sub r13, rax
    r13 = t93;

    // 0x141756291: add rdx, rcx
    rdx = v6592;

    // 0x141756294: mov rax, r13
    rax = v6608;

    // 0x141756297: sub rax, rcx
    rax = v6628;

    // 0x14175629e: add rax, rdx
    rax = v6620;

    // 0x1417562a5: mov r14, r11
    r14 = v6262;

    // 0x1417562ab: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4752;

    // 0x1417562b2: or eax, r15d
    rax = t94;

    // 0x1417562b5: lea r13d, [r11 + r15]
    r13 = t95;

    // 0x1417562b9: mov esi, r13d
    rsi = t95;

    // 0x1417562c5: mov eax, r15d
    rax = t96;

    // 0x1417562c8: and eax, r8d
    rax = t97;

    // 0x1417562cb: and esi, r8d
    rsi = t98;

    // 0x1417562d1: mov rcx, r11
    rcx = v6262;

    // 0x1417562d8: mov r10, r15
    r10 = v6665;

    // 0x1417562db: shr r10, 0x15
    r10 = t99;

    // 0x1417562df: mov edx, r10d
    rdx = t100;

    // 0x1417562e2: and edx, r8d
    rdx = t101;

    // 0x1417562e5: lea r9d, [rcx + r10]
    r9 = t102;

    // 0x1417562e9: or r10d, ecx
    r10 = t103;

    // 0x1417562fa: seta al
    rax = t104;

    // 0x141756300: add r9d, r11d
    r9 = t102;

    // 0x141756303: mov esi, r9d
    rsi = t102;

    // 0x141756309: sub r9d, eax
    r9 = t105;

    // 0x14175630c: mov edi, r9d
    rdi = t105;

    // 0x14175630f: shl r9, 0x15
    r9 = t106;

    // 0x141756313: or r13, r9
    r13 = v6826;

    // 0x141756316: and esi, r8d
    rsi = t107;

    // 0x141756319: and edi, r8d
    rdi = t108;

    // 0x14175631c: shr r15, 0x2a
    r15 = t109;

    // 0x141756320: mov eax, r15d
    rax = t110;

    // 0x141756323: and eax, r8d
    rax = t111;

    // 0x14175632d: lea eax, [r14 + r15]
    rax = t112;

    // 0x141756331: or r15d, r14d
    r15 = t113;

    // 0x14175635c: seta r11b
    r11 = t114;

    // 0x141756360: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3624;

    // 0x141756367: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3945;

    // 0x14175636b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4303;

    // 0x141756376: mov edi, dword ptr [rbp - 0x38]
    rdi = t115;

    // 0x141756379: add r10d, edi
    r10 = t116;

    // 0x14175637c: neg r10d
    r10 = t117;

    // 0x141756388: sete sil
    rsi = t118;

    // 0x141756396: and r9, r13
    r9 = t119;

    // 0x141756399: mov r13d, esi
    r13 = t120;

    // 0x14175639c: and r13d, edi
    r13 = t121;

    // 0x14175639f: or r13d, r11d
    r13 = t122;

    // 0x1417563a2: add eax, ecx
    rax = t112;

    // 0x1417563a4: mov edi, eax
    rdi = t112;

    // 0x1417563a6: and edi, r8d
    rdi = t123;

    // 0x1417563ac: sub eax, r13d
    rax = t124;

    // 0x1417563af: and r8d, eax
    r8 = t125;

    // 0x1417563b2: shl rax, 0x2a
    rax = t126;

    // 0x1417563b6: or r9, rax
    r9 = t127;

    // 0x1417563b9: mov r12, qword ptr [rbp - 0x98]
    r12 = v4795;

    // 0x1417563c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4752;

    // 0x1417563cb: shr r10, 0x3f
    r10 = t128;

    // 0x1417563cf: mov eax, r10d
    rax = t129;

    // 0x1417563d2: xor al, r12b
    rax = t130;

    // 0x1417563d5: or r10b, r12b
    r10 = v7130;

    // 0x1417563d8: xor r10b, al
    r10 = t131;

    // 0x1417563db: mov r12, r10
    r12 = v7154;

    // 0x1417563e1: seta r10b
    r10 = t132;

    // 0x1417563f6: sete al
    rax = t133;

    // 0x1417563f9: and al, bl
    rax = t134;

    // 0x1417563fb: or al, r10b
    rax = t134;

    // 0x1417563fe: xor al, r12b
    rax = t135;

    // 0x141756404: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14175640b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6224;

    // 0x141756413: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6506;

    // 0x14175641f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6642;

    // 0x141756428: seta cl
    rcx = t136;

    // 0x14175642b: and sil, byte ptr [rbp - 0x38]
    rsi = t137;

    // 0x14175642f: or r11b, sil
    r11 = t138;

    // 0x141756432: add r13d, r15d
    r13 = t139;

    // 0x141756435: neg r13d
    r13 = t140;

    // 0x14175643f: sete dl
    rdx = t141;

    // 0x141756442: and dl, r11b
    rdx = t142;

    // 0x141756445: or dl, cl
    rdx = t143;

    // 0x141756447: xor dl, al
    rdx = t144;

    // 0x141756449: movzx eax, dl
    rax = t145;

    // 0x14175644c: shl rax, 0x3f
    rax = t146;

    // 0x141756450: btr r9, 0x3f
    r9 = t147;

    // 0x141756455: or r9, rax
    r9 = t148;

    // 0x141756458: mov r14, r9
    r14 = v7352;

    // 0x14175645b: mov rax, qword ptr [rbp - 0x48]
    rax = v5256;

    // 0x14175645f: mov rcx, qword ptr [rbp - 8]
    rcx = v4683;

    // 0x141756477: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5680;

    // 0x14175647b: imul rax, rdi
    rax = t149;

    // 0x141756490: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5163;

    // 0x141756497: imul rcx, r13
    rcx = v7402;

    // 0x1417564a9: mov r11, qword ptr [rbp - 0x50]
    r11 = v5227;

    // 0x1417564ad: imul r15, r11
    r15 = v7418;

    // 0x1417564c1: mov r10, qword ptr [rbp - 0x40]
    r10 = v5591;

    // 0x1417564c5: imul rdx, r10
    rdx = v7436;

    // 0x1417564e1: imul r9, rdi
    r9 = t150;

    // 0x1417564e5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6055;

    // 0x1417564ec: or rdi, r8
    rdi = v7394;

    // 0x1417564ef: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6212;

    // 0x1417564f6: or r10, rsi
    r10 = v7444;

    // 0x1417564f9: or r10, rdi
    r10 = t151;

    // 0x1417564fc: or r10, r11
    r10 = t152;

    // 0x1417564ff: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3267;

    // 0x141756506: or r11, r10
    r11 = v7499;

    // 0x141756509: or r11, qword ptr [rbp - 0x20]
    r11 = v7508;

    // 0x14175650d: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4726;

    // 0x141756514: sub rbx, r14
    rbx = t153;

    // 0x141756517: imul rbx, r11
    rbx = t154;

    // 0x14175651b: add rbx, r14
    rbx = t155;

    // 0x141756530: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2820;

    // 0x14175653f: or rbx, qword ptr [rbp - 0x118]
    rbx = v3186;

    // 0x141756546: or rbx, rsi
    rbx = v7483;

    // 0x141756549: or rbx, rdi
    rbx = v7476;

    // 0x14175654c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2807;

    // 0x141756550: mov r14, qword ptr [rbp - 0x110]
    r14 = v4194;

    // 0x141756557: sub rdi, r14
    rdi = t156;

    // 0x14175655a: imul rdi, rbx
    rdi = t157;

    // 0x14175655e: add rdi, r14
    rdi = t158;

    // 0x141756569: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4330;

    // 0x141756570: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4739;

    // 0x141756577: sub rbx, rdi
    rbx = t159;

    // 0x14175657a: or r10, r13
    r10 = t160;

    // 0x14175657d: imul r10, rbx
    r10 = t161;

    // 0x141756581: add r10, rdi
    r10 = t162;

    // 0x14175658c: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4778;

    // 0x141756593: mov r10, qword ptr [rbp - 0x78]
    r10 = v4880;

    // 0x141756597: sub rbx, r10
    rbx = v7675;

    // 0x14175659a: mov r14, qword ptr [rbp - 0x68]
    r14 = v6560;

    // 0x14175659e: imul r14, rbx
    r14 = t163;

    // 0x1417565a2: sub r11, r10
    r11 = v7559;

    // 0x1417565a5: sub r11, r14
    r11 = t164;

    // 0x1417565b2: add rdi, r11
    rdi = t165;

    // 0x1417565b5: add r10, r14
    r10 = v7689;

    // 0x1417565b8: sub rbx, r14
    rbx = t166;

    // 0x1417565bb: mov r14, r8
    r14 = v7474;

    // 0x1417565c2: add r10, rdi
    r10 = v7719;

    // 0x1417565c5: sub rbx, rdi
    rbx = v7727;

    // 0x1417565c8: mov r11, rsi
    r11 = v7483;

    // 0x1417565cf: add rbx, r10
    rbx = v7741;

    // 0x1417565da: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6130;

    // 0x1417565e5: sub rsi, rax
    rsi = t167;

    // 0x1417565f2: add rdi, rsi
    rdi = t168;

    // 0x1417565f5: add rax, qword ptr [rbp - 0x30]
    rax = t169;

    // 0x141756603: add r8, rax
    r8 = t170;

    // 0x14175660a: add r8, rdi
    r8 = v7820;

    // 0x141756623: add rax, qword ptr [rbp - 0x70]
    rax = t171;

    // 0x141756639: imul rax, r13
    rax = v7880;

    // 0x14175663d: sub rcx, r9
    rcx = t172;

    // 0x14175664a: add rdi, rcx
    rdi = t173;

    // 0x141756651: sub rcx, rdi
    rcx = v7886;

    // 0x14175665e: add rcx, rsi
    rcx = t174;

    // 0x141756672: add rax, r9
    rax = t175;

    // 0x141756675: add rax, rdi
    rax = v7954;

    // 0x141756678: add rax, rcx
    rax = v7962;

    // 0x141756685: add rcx, rax
    rcx = t176;

    // 0x141756688: add rcx, qword ptr [rbp - 0x10]
    rcx = t177;

    // 0x141756693: pop rbp
    rbp = v2057;

    // 0x1403f6592: mov rsp, r12
    rsp = v7233;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7248;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7261;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7536;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7614;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7656;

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
    rdx = v7763;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f65a2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x1403bc643: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ea2c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ea2cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400ea2e4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141755693: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417556ae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x14175575f: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x141755785: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2966;

    // 0x1417557d7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417557fb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e74975ab81c7ab5;

    // 0x141755801: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3186;

    // 0x141755814: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e74975ab81c7ab6;

    // 0x14175582a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6525bce846119d8e;

    // 0x141755831: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3237;

    // 0x141755841: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6525bce846119d8d;

    // 0x141755847: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3267;

    // 0x141755864: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141755877: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3218;

    // 0x141755882: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3361;

    // 0x1417558a6: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3167;

    // 0x1417558be: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3458;

    // 0x1417558cf: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x85;
    *(uint8_t*)0x7fff001fedb6 = 0x5c;
    *(uint8_t*)0x7fff001fedb5 = 0x96;
    *(uint8_t*)0x7fff001fedb4 = 0x1f;
    *(uint8_t*)0x7fff001fedb3 = 0x1b;
    *(uint8_t*)0x7fff001fedb2 = 0x8c;
    *(uint8_t*)0x7fff001fedb1 = 0x87;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x141755941: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3624;

    // 0x141755954: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf16471355792ad3e;

    // 0x14175595b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3660;

    // 0x141755982: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3708;

    // 0x1417559a0: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t262;
    *(uint8_t*)0x7fff001fee2e = t263;
    *(uint8_t*)0x7fff001fee2d = t264;
    *(uint8_t*)0x7fff001fee2c = t265;
    *(uint8_t*)0x7fff001fee2b = t266;
    *(uint8_t*)0x7fff001fee2a = t267;
    *(uint8_t*)0x7fff001fee29 = t268;
    *(uint64_t*)0x7fff001fee28 = v3740;

    // 0x1417559e1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141755a2c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3928;

    // 0x141755a39: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3945;

    // 0x141755a58: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3971;

    // 0x141755a77: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3807;

    // 0x141755a89: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3877;

    // 0x141755aa4: cmp r14, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v3989;

    // 0x141755aa8: adc r8d, r11d
    *(bytes<0>*)<sym> = t269;

    // 0x141755abb: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141755ac8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v4194;

    // 0x141755b2a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t277;
    *(uint8_t*)0x7fff001fed56 = t278;
    *(uint8_t*)0x7fff001fed55 = t279;
    *(uint8_t*)0x7fff001fed54 = t280;
    *(uint8_t*)0x7fff001fed53 = t281;
    *(uint8_t*)0x7fff001fed52 = t282;
    *(uint8_t*)0x7fff001fed51 = t283;
    *(uint64_t*)0x7fff001fed50 = v4303;

    // 0x141755bf4: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xaa;
    *(uint8_t*)0x7fff001fed36 = 0xe0;
    *(uint8_t*)0x7fff001fed35 = 0x54;
    *(uint8_t*)0x7fff001fed34 = 0x2;
    *(uint8_t*)0x7fff001fed33 = 0xa3;
    *(uint8_t*)0x7fff001fed32 = 0x5e;
    *(uint8_t*)0x7fff001fed31 = 0x8e;
    *(uint64_t*)0x7fff001fed30 = v4330;

    // 0x141755c6d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfa4687bc6cbe48d9;

    // 0x141755c74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xc9;
    *(uint8_t*)0x7fff001fee2e = 0x58;
    *(uint8_t*)0x7fff001fee2d = 0x7d;
    *(uint8_t*)0x7fff001fee2c = 0xf6;
    *(uint8_t*)0x7fff001fee2b = 0x35;
    *(uint8_t*)0x7fff001fee2a = 0xd9;
    *(uint8_t*)0x7fff001fee29 = 0x2b;
    *(uint64_t*)0x7fff001fee28 = v4683;

    // 0x141755c82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t284;
    *(uint8_t*)0x7fff001fee0e = t285;
    *(uint8_t*)0x7fff001fee0d = t286;
    *(uint8_t*)0x7fff001fee0c = t287;
    *(uint8_t*)0x7fff001fee0b = t288;
    *(uint8_t*)0x7fff001fee0a = t289;
    *(uint8_t*)0x7fff001fee09 = t290;
    *(uint64_t*)0x7fff001fee08 = v4698;

    // 0x141755c93: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t291;
    *(uint8_t*)0x7fff001fedae = t292;
    *(uint8_t*)0x7fff001fedad = t293;
    *(uint8_t*)0x7fff001fedac = t294;
    *(uint8_t*)0x7fff001fedab = t295;
    *(uint8_t*)0x7fff001fedaa = t296;
    *(uint8_t*)0x7fff001feda9 = t297;
    *(uint64_t*)0x7fff001feda8 = v4713;

    // 0x141755ca2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t298;
    *(uint8_t*)0x7fff001fed4e = t299;
    *(uint8_t*)0x7fff001fed4d = t300;
    *(uint8_t*)0x7fff001fed4c = t301;
    *(uint8_t*)0x7fff001fed4b = t302;
    *(uint8_t*)0x7fff001fed4a = t303;
    *(uint8_t*)0x7fff001fed49 = t304;
    *(uint64_t*)0x7fff001fed48 = v4726;

    // 0x141755cb1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t305;
    *(uint8_t*)0x7fff001fed46 = t306;
    *(uint8_t*)0x7fff001fed45 = t307;
    *(uint8_t*)0x7fff001fed44 = t308;
    *(uint8_t*)0x7fff001fed43 = t309;
    *(uint8_t*)0x7fff001fed42 = t310;
    *(uint8_t*)0x7fff001fed41 = t311;
    *(uint64_t*)0x7fff001fed40 = v4739;

    // 0x141755cc0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t312;
    *(uint8_t*)0x7fff001fed96 = t313;
    *(uint8_t*)0x7fff001fed95 = t314;
    *(uint8_t*)0x7fff001fed94 = t315;
    *(uint8_t*)0x7fff001fed93 = t316;
    *(uint8_t*)0x7fff001fed92 = t317;
    *(uint8_t*)0x7fff001fed91 = t318;
    *(uint64_t*)0x7fff001fed90 = v4752;

    // 0x141755ccf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v4765;

    // 0x141755cdb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t326;
    *(uint8_t*)0x7fff001fed3e = t327;
    *(uint8_t*)0x7fff001fed3d = t328;
    *(uint8_t*)0x7fff001fed3c = t329;
    *(uint8_t*)0x7fff001fed3b = t330;
    *(uint8_t*)0x7fff001fed3a = t331;
    *(uint8_t*)0x7fff001fed39 = t332;
    *(uint64_t*)0x7fff001fed38 = v4778;

    // 0x141755cf4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4795;

    // 0x141755d89: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4956;

    // 0x141755d9a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4880;

    // 0x141755dd0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5040;

    // 0x141755e10: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd0;
    *(uint8_t*)0x7fff001fedd6 = 0xa2;
    *(uint8_t*)0x7fff001fedd5 = 0xbe;
    *(uint8_t*)0x7fff001fedd4 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v5120;

    // 0x141755e29: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5163;

    // 0x141755e60: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5227;

    // 0x141755e6f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x6;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x9f;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x6d;
    *(uint8_t*)0x7fff001fedea = 0xf5;
    *(uint8_t*)0x7fff001fede9 = 0x4a;
    *(uint64_t*)0x7fff001fede8 = v5256;

    // 0x141755f8d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5591;

    // 0x141755fd1: and ebx, edi
    *(bytes<0>*)<sym> = t333;

    // 0x141755fd6: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t334;
    *(uint8_t*)0x7fff001fee1e = t335;
    *(uint8_t*)0x7fff001fee1d = t336;
    *(uint8_t*)0x7fff001fee1c = t337;
    *(uint8_t*)0x7fff001fee1b = t338;
    *(uint8_t*)0x7fff001fee1a = t339;
    *(uint8_t*)0x7fff001fee19 = t340;
    *(uint64_t*)0x7fff001fee18 = v5680;

    // 0x141755fe4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v5711;

    // 0x141756150: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0xb9;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x60;
    *(uint8_t*)0x7fff001fed63 = 0xe7;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0x80;
    *(uint64_t*)0x7fff001fed60 = v6130;

    // 0x141756191: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
    *(uint64_t*)0x7fff001fee20 = v6224;

    // 0x1417561d8: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6301;

    // 0x141756235: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6055;

    // 0x141756246: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6212;

    // 0x141756254: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t355;
    *(uint8_t*)0x7fff001fedae = t356;
    *(uint8_t*)0x7fff001fedad = t357;
    *(uint8_t*)0x7fff001fedac = t358;
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint64_t*)0x7fff001feda8 = v6506;

    // 0x141756275: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t362;
    *(uint8_t*)0x7fff001fedce = t363;
    *(uint8_t*)0x7fff001fedcd = t364;
    *(uint8_t*)0x7fff001fedcc = t365;
    *(uint8_t*)0x7fff001fedcb = t366;
    *(uint8_t*)0x7fff001fedca = t367;
    *(uint8_t*)0x7fff001fedc9 = t368;
    *(uint64_t*)0x7fff001fedc8 = v6560;

    // 0x1417562a1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t369;
    *(uint8_t*)0x7fff001fee0e = t370;
    *(uint8_t*)0x7fff001fee0d = t371;
    *(uint8_t*)0x7fff001fee0c = t372;
    *(uint8_t*)0x7fff001fee0b = t373;
    *(uint8_t*)0x7fff001fee0a = t374;
    *(uint8_t*)0x7fff001fee09 = t375;
    *(uint64_t*)0x7fff001fee08 = v6642;

    // 0x1417562b2: or eax, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x1417562b5: lea r13d, [r11 + r15]
    *(bytes<0>*)<sym> = t376;

    // 0x1417562c5: mov eax, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x1417562c8: and eax, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1417562cb: and esi, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1417562df: mov edx, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x1417562e2: and edx, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x1417562e5: lea r9d, [rcx + r10]
    *(bytes<0>*)<sym> = t379;

    // 0x1417562e9: or r10d, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1417562ef: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417562f7: cmp r13d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x1417562fd: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t382;

    // 0x141756309: sub r9d, eax
    *(bytes<0>*)<sym> = t383;

    // 0x141756316: and esi, r8d
    *(bytes<0>*)<sym> = t384;

    // 0x141756319: and edi, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x141756320: mov eax, r15d
    *(bytes<0>*)<sym> = t386;

    // 0x141756323: and eax, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x141756326: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint32_t*)0x7fff001fedd0 = v6866;

    // 0x14175632d: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t386;

    // 0x141756331: or r15d, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x141756336: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175633b: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141756347: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175635a: cmp edi, esi
    *(bytes<0>*)<sym> = t391;

    // 0x141756372: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001ff00f = t392;
    *(uint8_t*)0x7fff001ff00e = t393;
    *(uint8_t*)0x7fff001ff00d = t394;
    *(uint8_t*)0x7fff001ff00c = t395;
    *(uint8_t*)0x7fff001ff00b = t396;
    *(uint8_t*)0x7fff001ff00a = t397;
    *(uint8_t*)0x7fff001ff009 = t398;
    *(uint64_t*)0x7fff001ff008 = v6984;

    // 0x141756376: mov edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t382;

    // 0x141756379: add r10d, edi
    *(bytes<0>*)<sym> = t399;

    // 0x14175637c: neg r10d
    *(bytes<0>*)<sym> = t400;

    // 0x141756381: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t401;

    // 0x141756399: mov r13d, esi
    *(bytes<0>*)<sym> = t402;

    // 0x14175639c: and r13d, edi
    *(bytes<0>*)<sym> = t403;

    // 0x14175639f: or r13d, r11d
    *(bytes<0>*)<sym> = t404;

    // 0x1417563a6: and edi, r8d
    *(bytes<0>*)<sym> = t405;

    // 0x1417563ac: sub eax, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x1417563af: and r8d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x1417563cf: mov eax, r10d
    *(bytes<0>*)<sym> = t408;

    // 0x1417563de: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417563f0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141756401: cmp r8d, edi
    *(bytes<0>*)<sym> = t409;

    // 0x14175640f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t410;
    *(uint8_t*)0x7fff001fee46 = t411;
    *(uint8_t*)0x7fff001fee45 = t412;
    *(uint8_t*)0x7fff001fee44 = t413;
    *(uint8_t*)0x7fff001fee43 = t414;
    *(uint8_t*)0x7fff001fee42 = t415;
    *(uint8_t*)0x7fff001fee41 = t416;
    *(uint64_t*)0x7fff001fee40 = v7235;

    // 0x14175641a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
    *(uint64_t*)0x7fff001fee48 = v7248;

    // 0x141756423: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
    *(uint64_t*)0x7fff001fee70 = v7261;

    // 0x141756432: add r13d, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x141756435: neg r13d
    *(bytes<0>*)<sym> = t432;

    // 0x141756438: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t433;

    // 0x141756449: movzx eax, dl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x141756466: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xcf;
    *(uint8_t*)0x7fff001fee06 = 0x8e;
    *(uint8_t*)0x7fff001fee05 = 0x1d;
    *(uint8_t*)0x7fff001fee04 = 0x1c;
    *(uint8_t*)0x7fff001fee03 = 0xa3;
    *(uint8_t*)0x7fff001fee02 = 0xce;
    *(uint8_t*)0x7fff001fee01 = 0x76;
    *(uint64_t*)0x7fff001fee00 = v7365;

    // 0x14175651e: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v7536;

    // 0x141756561: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v7614;

    // 0x141756584: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t450;
    *(uint8_t*)0x7fff001fef46 = t451;
    *(uint8_t*)0x7fff001fef45 = t452;
    *(uint8_t*)0x7fff001fef44 = t453;
    *(uint8_t*)0x7fff001fef43 = t454;
    *(uint8_t*)0x7fff001fef42 = t455;
    *(uint8_t*)0x7fff001fef41 = t456;
    *(uint64_t*)0x7fff001fef40 = v7656;

    // 0x1417565d2: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v7763;

    // 0x14175660d: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v7832;

    // 0x141756627: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v7861;

    // 0x1403f6595: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403f659a;

    // 0x1403f65a2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403f65a6;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;
```
