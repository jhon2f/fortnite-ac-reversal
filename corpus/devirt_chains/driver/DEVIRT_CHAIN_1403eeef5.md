# Devirtualized pseudocode — chain driver_1403eeef5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eeef5` |
| seed | `0xd789f33e88f8c5ac` |
| insns_emulated | `1931` |
| expected_insns | `400` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1723 |
| raw mem_writes | 1991 |
| stmts after lifting | 3714 |
| constant-only writes before fold | 2334 |
| constant-only writes after fold  | 2334 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1413 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x1)
    t2 = (v2912 ^ v2910)
    t3 = (v2914 * v2910)
    t4 = (v2925 >> 0x3c)
    t5 = (v2934 >> 0x20)
    t6 = (v2936 >> (zext<64>(extract<7:0>(v2927)) & 0x3f))
    t7 = (v2943 ^ v2921)
    t8 = (v2959 ^ v2957)
    t9 = (v2961 * v2957)
   t10 = (v2972 >> 0x3c)
   t11 = (v2981 >> 0x20)
   t12 = (v2983 >> (zext<64>(extract<7:0>(v2974)) & 0x3f))
   t13 = (v2950 * v2910)
   t14 = (v2990 ^ v2968)
   t15 = (v3001 * v2957)
   t16 = (v2997 ^ v3008)
   t17 = (v3021 ^ v3019)
   t18 = (v3023 * v3019)
   t19 = (v3034 >> 0x3c)
   t20 = (v3043 >> 0x20)
   t21 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t22 = (v3059 ^ v3012)
   t23 = (v3052 ^ v3030)
   t24 = (v3068 * v3019)
   t25 = (v3075 ^ v3008)
   t26 = (v3086 ^ v3079)
   t27 = (v3088 | v3061)
   t28 = (v3104 ^ v3102)
   t29 = (v3106 * v3102)
   t30 = (v3117 >> 0x3c)
   t31 = (v3126 >> 0x20)
   t32 = (v3128 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t33 = (v3135 ^ v3113)
   t34 = (v3142 * v3102)
   t35 = (v3149 ^ v3008)
   t36 = (v3160 ^ v3153)
   t37 = (v3162 | v3095)
   t38 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t39 = (v3279 + v3271)
   t40 = (v3271 + v2054)
   t41 = (v3872 - v3864)
   t42 = (v3882 + v3874)
   t43 = (v2792 ^ v3978)
   t44 = (v3980 * v3978)
   t45 = (v3991 >> 0x3c)
   t46 = (v4000 >> 0x20)
   t47 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t48 = (v4009 ^ v3987)
   t49 = (v4023 * v3978)
   t50 = (v4030 ^ v3008)
   t51 = (v4034 - v4051)
   t52 = (v4096 + v4088)
   t53 = (v3281 - v4169)
   t54 = (v4200 + v4204)
   t55 = (v4242 - v4233)
   t56 = (v4252 + v4244)
   t57 = (v4264 + v4272)
   t58 = (v3289 - v4169)
   t59 = (v4336 + v4204)
   t60 = (v4950 + v5025)
   t61 = (v4952 + v5025)
   t62 = (v8504 ^ v8500)
   t63 = (v8506 * v8500)
   t64 = (v8517 >> 0x3c)
   t65 = (v8526 >> 0x20)
   t66 = (v8528 >> (zext<64>(extract<7:0>(v8519)) & 0x3f))
   t67 = (v8544 ^ v8542)
   t68 = (v8546 * v8542)
   t69 = (v8557 >> 0x3c)
   t70 = (v8566 >> 0x20)
   t71 = (v8568 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
   t72 = (v8535 ^ v8513)
   t73 = (v8582 * v8500)
   t74 = (v8575 ^ v8553)
   t75 = (v8593 * v8542)
   t76 = (v8600 ^ v8589)
   t77 = concat(0x0, ((v8684 == 1) ? 0x1 : 0x0))
   t78 = (v8694 ^ v8692)
   t79 = (v8696 * v8692)
   t80 = (v8707 >> 0x3c)
   t81 = (v8716 >> 0x20)
   t82 = (v8718 >> (zext<64>(extract<7:0>(v8709)) & 0x3f))
   t83 = (v8725 ^ v8703)
   t84 = (v8732 * v8692)
   t85 = (v8739 ^ v8589)
   t86 = concat(0x0, ((v8765 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v8769)
   t88 = (v8781 ^ v8779)
   t89 = (v8783 * v8779)
   t90 = (v8794 >> 0x3c)
   t91 = (v8803 >> 0x20)
   t92 = (v8805 >> (zext<64>(extract<7:0>(v8796)) & 0x3f))
   t93 = (v8812 ^ v8790)
   t94 = (v8819 * v8779)
   t95 = concat(extract<63:8>(v8830), (((v8765 == 1) ? 0x1 : 0x0) & ((v8684 == 1) ? 0x1 : 0x0)))
   t96 = (v8826 ^ v8589)
   t97 = concat(0x0, ((v8861 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v8865)
   t99 = (v8502 ^ v8875)
  t100 = (v8877 * v8875)
  t101 = (v8888 >> 0x3c)
  t102 = (v8897 >> 0x20)
  t103 = (v8899 >> (zext<64>(extract<7:0>(v8890)) & 0x3f))
  t104 = (v8906 ^ v8884)
  t105 = (v8932 * v8875)
  t106 = (v8939 ^ v8589)
  t107 = (v8943 - v8665)
  t108 = (v8958 + v8950)
  t109 = zext<?>(v8969)
  t110 = zext<?>(v8972)
  t111 = (v8960 * v8973)
  t112 = (v8991 + v8665)
  t113 = (v9129 - v8995)
  t114 = (v9474 - v8995)
  t115 = (v9492 + v9484)
  t116 = (v9530 - v8995)
  t117 = (v10004 - v8995)
  t118 = (v10078 + v10030)
  t119 = (v10099 - v8995)
  t120 = (v10172 + v10164)
  t121 = (v8995 + v4682)
  t122 = (v10214 + v10206)
  t123 = zext<?>(v10289)
  t124 = zext<?>(v10292)
  t125 = (v10293 + v10293)
  t126 = (v10287 + v10308)
  t127 = (v10310 - v10300)
  t128 = (v10365 * v10367)
  t129 = (v10373 + v10375)
  t130 = (v10377 - v10369)
  t131 = (v10367 - v10369)
  t132 = (v10312 & v10419)
  t133 = (v10430 >> 0x21)
  t134 = (v10428 >> 0x20)
  t135 = zext<?>(v10446)
  t136 = zext<?>(v10462)
  t137 = (v10314 & v10419)
  t138 = zext<?>(v10486)
  t139 = zext<?>(v10495)
  t140 = (v10496 << 0x21)
  t141 = (v10504 | v10471)
  t142 = (v10547 + v10511)
  t143 = (v10549 - v10369)
  t144 = (v10369 + v10528)
  t145 = (v10630 - v10623)
  t146 = (v10640 + v10632)
  t147 = (v10358 * v10642)
  t148 = (v10623 + v10650)
  t149 = (v10656 - v10663)
  t150 = (v10679 + v10671)
  t151 = (v10703 - v10650)
  t152 = (v10719 - v10695)
  t153 = (v10751 + v10743)
  t154 = (v10833 * v10798)
  t155 = (v10863 & 0xffffffffffffff00)
  t156 = (v10872 | v10865)
  t157 = (v10883 * v10874)
  t158 = (v10885 - v10861)
  t159 = (v10881 * v10861)
  t160 = (v10511 - v10988)
  t161 = (v11014 - v11021)
  t162 = (v11031 + v11023)
  t163 = (v11053 - v11045)
  t164 = (v11113 | v10333)
  t165 = (v11301 * v5279)
  t166 = (v11308 + v10528)
  t167 = (v11508 * v11510)
  t168 = (v11510 + v11516)
  t169 = (v11518 + v11500)
  t170 = (v11512 + v11500)
  t171 = (v11292 * v11526)
  t172 = (v11534 - v11542)
  t173 = (v11546 + v11516)
  t174 = (v11526 - v11542)
  t175 = (v11564 + v11542)
  t176 = zext<?>(v11711)
  t177 = concat(extract<63:8>(v11712), (((v8861 == 1) ? 0x1 : 0x0) & ((v8684 == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v11722)
  t179 = zext<?>(v11725)
  t180 = zext<?>(v11728)
  t181 = (v11901 * v11903)
  t182 = (v11911 * v11909)
  t183 = (v11917 * v11903)
  t184 = (v11913 + v7433)
  t185 = (v11905 + v11948)
  t186 = (v11924 - v11948)
  t187 = (v11938 - v11948)
  t188 = (v11976 * v11960)
  t189 = (v11952 + v11978)
  t190 = (v11968 - v11978)
  t191 = (v11960 - v11978)
  t192 = (v12178 * v8973)
  t193 = (v12172 - v12186)
  t194 = (v12205 + v12197)
  t195 = (v12227 + v12219)
  t196 = (v12249 + v12241)
  t197 = (v12271 + v12263)
  t198 = (v12285 + v12186)
  t199 = (v12325 + v10248)
  t200 = (v12341 + v12333)
  t201 = zext<?>(v12458)
  t202 = (v12459 * v12461)
  t203 = zext<?>(v12467)
  t204 = zext<?>(v12470)
  t205 = concat(extract<63:8>(v12383), 0x0)
  t206 = concat(extract<63:8>(v12383), 0x8)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2050)
  t215 = extract<55:48>(v2050)
  t216 = extract<47:40>(v2050)
  t217 = extract<39:32>(v2050)
  t218 = extract<31:24>(v2050)
  t219 = extract<23:16>(v2050)
  t220 = extract<15:8>(v2050)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2058)
  t229 = extract<55:48>(v2058)
  t230 = extract<47:40>(v2058)
  t231 = extract<39:32>(v2058)
  t232 = extract<31:24>(v2058)
  t233 = extract<23:16>(v2058)
  t234 = extract<15:8>(v2058)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2051)
  t243 = extract<55:48>(v2051)
  t244 = extract<47:40>(v2051)
  t245 = extract<39:32>(v2051)
  t246 = extract<31:24>(v2051)
  t247 = extract<23:16>(v2051)
  t248 = extract<15:8>(v2051)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2403)
  t271 = extract<55:48>(v2403)
  t272 = extract<47:40>(v2403)
  t273 = extract<39:32>(v2403)
  t274 = extract<31:24>(v2403)
  t275 = extract<23:16>(v2403)
  t276 = extract<15:8>(v2403)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2049)
  t285 = extract<55:48>(v2049)
  t286 = extract<47:40>(v2049)
  t287 = extract<39:32>(v2049)
  t288 = extract<31:24>(v2049)
  t289 = extract<23:16>(v2049)
  t290 = extract<15:8>(v2049)
  t291 = extract<63:56>(v3297)
  t292 = extract<55:48>(v3297)
  t293 = extract<47:40>(v3297)
  t294 = extract<39:32>(v3297)
  t295 = extract<31:24>(v3297)
  t296 = extract<23:16>(v3297)
  t297 = extract<15:8>(v3297)
  t298 = extract<63:56>(v3357)
  t299 = extract<55:48>(v3357)
  t300 = extract<47:40>(v3357)
  t301 = extract<39:32>(v3357)
  t302 = extract<31:24>(v3357)
  t303 = extract<23:16>(v3357)
  t304 = extract<15:8>(v3357)
  t305 = extract<63:56>(v3376)
  t306 = extract<55:48>(v3376)
  t307 = extract<47:40>(v3376)
  t308 = extract<39:32>(v3376)
  t309 = extract<31:24>(v3376)
  t310 = extract<23:16>(v3376)
  t311 = extract<15:8>(v3376)
  t312 = extract<63:56>(v3408)
  t313 = extract<55:48>(v3408)
  t314 = extract<47:40>(v3408)
  t315 = extract<39:32>(v3408)
  t316 = extract<31:24>(v3408)
  t317 = extract<23:16>(v3408)
  t318 = extract<15:8>(v3408)
  t319 = extract<63:56>(v3436)
  t320 = extract<55:48>(v3436)
  t321 = extract<47:40>(v3436)
  t322 = extract<39:32>(v3436)
  t323 = extract<31:24>(v3436)
  t324 = extract<23:16>(v3436)
  t325 = extract<15:8>(v3436)
  t326 = extract<63:56>(v4212)
  t327 = extract<55:48>(v4212)
  t328 = extract<47:40>(v4212)
  t329 = extract<39:32>(v4212)
  t330 = extract<31:24>(v4212)
  t331 = extract<23:16>(v4212)
  t332 = extract<15:8>(v4212)
  t333 = extract<63:56>(v4276)
  t334 = extract<55:48>(v4276)
  t335 = extract<47:40>(v4276)
  t336 = extract<39:32>(v4276)
  t337 = extract<31:24>(v4276)
  t338 = extract<23:16>(v4276)
  t339 = extract<15:8>(v4276)
  t340 = extract<63:56>(v4340)
  t341 = extract<55:48>(v4340)
  t342 = extract<47:40>(v4340)
  t343 = extract<39:32>(v4340)
  t344 = extract<31:24>(v4340)
  t345 = extract<23:16>(v4340)
  t346 = extract<15:8>(v4340)
  t347 = extract<63:56>(v4435)
  t348 = extract<55:48>(v4435)
  t349 = extract<47:40>(v4435)
  t350 = extract<39:32>(v4435)
  t351 = extract<31:24>(v4435)
  t352 = extract<23:16>(v4435)
  t353 = extract<15:8>(v4435)
  t354 = extract<63:56>(v4464)
  t355 = extract<55:48>(v4464)
  t356 = extract<47:40>(v4464)
  t357 = extract<39:32>(v4464)
  t358 = extract<31:24>(v4464)
  t359 = extract<23:16>(v4464)
  t360 = extract<15:8>(v4464)
  t361 = extract<63:56>(v4487)
  t362 = extract<55:48>(v4487)
  t363 = extract<47:40>(v4487)
  t364 = extract<39:32>(v4487)
  t365 = extract<31:24>(v4487)
  t366 = extract<23:16>(v4487)
  t367 = extract<15:8>(v4487)
  t368 = extract<63:56>(v4655)
  t369 = extract<55:48>(v4655)
  t370 = extract<47:40>(v4655)
  t371 = extract<39:32>(v4655)
  t372 = extract<31:24>(v4655)
  t373 = extract<23:16>(v4655)
  t374 = extract<15:8>(v4655)
  t375 = extract<63:56>(v4695)
  t376 = extract<55:48>(v4695)
  t377 = extract<47:40>(v4695)
  t378 = extract<39:32>(v4695)
  t379 = extract<31:24>(v4695)
  t380 = extract<23:16>(v4695)
  t381 = extract<15:8>(v4695)
  t382 = extract<63:56>(v4721)
  t383 = extract<55:48>(v4721)
  t384 = extract<47:40>(v4721)
  t385 = extract<39:32>(v4721)
  t386 = extract<31:24>(v4721)
  t387 = extract<23:16>(v4721)
  t388 = extract<15:8>(v4721)
  t389 = extract<63:56>(v4796)
  t390 = extract<55:48>(v4796)
  t391 = extract<47:40>(v4796)
  t392 = extract<39:32>(v4796)
  t393 = extract<31:24>(v4796)
  t394 = extract<23:16>(v4796)
  t395 = extract<15:8>(v4796)
  t396 = extract<63:56>(v4859)
  t397 = extract<55:48>(v4859)
  t398 = extract<47:40>(v4859)
  t399 = extract<39:32>(v4859)
  t400 = extract<31:24>(v4859)
  t401 = extract<23:16>(v4859)
  t402 = extract<15:8>(v4859)
  t403 = extract<63:56>(v4885)
  t404 = extract<55:48>(v4885)
  t405 = extract<47:40>(v4885)
  t406 = extract<39:32>(v4885)
  t407 = extract<31:24>(v4885)
  t408 = extract<23:16>(v4885)
  t409 = extract<15:8>(v4885)
  t410 = extract<63:56>(v4898)
  t411 = extract<55:48>(v4898)
  t412 = extract<47:40>(v4898)
  t413 = extract<39:32>(v4898)
  t414 = extract<31:24>(v4898)
  t415 = extract<23:16>(v4898)
  t416 = extract<15:8>(v4898)
  t417 = extract<63:56>(v4937)
  t418 = extract<55:48>(v4937)
  t419 = extract<47:40>(v4937)
  t420 = extract<39:32>(v4937)
  t421 = extract<31:24>(v4937)
  t422 = extract<23:16>(v4937)
  t423 = extract<15:8>(v4937)
  t424 = extract<63:56>(v5260)
  t425 = extract<55:48>(v5260)
  t426 = extract<47:40>(v5260)
  t427 = extract<39:32>(v5260)
  t428 = extract<31:24>(v5260)
  t429 = extract<23:16>(v5260)
  t430 = extract<15:8>(v5260)
  t431 = extract<63:56>(v5279)
  t432 = extract<55:48>(v5279)
  t433 = extract<47:40>(v5279)
  t434 = extract<39:32>(v5279)
  t435 = extract<31:24>(v5279)
  t436 = extract<23:16>(v5279)
  t437 = extract<15:8>(v5279)
  t438 = extract<63:56>(v7541)
  t439 = extract<55:48>(v7541)
  t440 = extract<47:40>(v7541)
  t441 = extract<39:32>(v7541)
  t442 = extract<31:24>(v7541)
  t443 = extract<23:16>(v7541)
  t444 = extract<15:8>(v7541)
  t445 = (v8669 - v8676)
  t446 = (v8743 - v8750)
  t447 = extract<31:0>(v8767)
  t448 = (v8839 - v8846)
  t449 = extract<31:0>(v8863)
  t450 = ((v8861 == 1) ? 0x1 : 0x0)
  t451 = (((v8765 == 1) ? 0x1 : 0x0) & ((v8684 == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v8968)
  t453 = (v8969 & v8865)
  t454 = extract<63:56>(v8973)
  t455 = extract<55:48>(v8973)
  t456 = extract<47:40>(v8973)
  t457 = extract<39:32>(v8973)
  t458 = extract<31:24>(v8972)
  t459 = extract<23:16>(v8972)
  t460 = extract<15:8>(v8972)
  t461 = extract<63:56>(v10248)
  t462 = extract<55:48>(v10248)
  t463 = extract<47:40>(v10248)
  t464 = extract<39:32>(v10248)
  t465 = extract<31:24>(v10248)
  t466 = extract<23:16>(v10248)
  t467 = extract<15:8>(v10248)
  t468 = extract<31:0>(v10287)
  t469 = (v10289 & 0x1346c551)
  t470 = extract<63:56>(v10333)
  t471 = extract<55:48>(v10333)
  t472 = extract<47:40>(v10333)
  t473 = extract<39:32>(v10333)
  t474 = (extract<31:0>(v10439) & 0xd8f8881)
  t475 = (v10421 - v10308)
  t476 = (extract<31:0>(v10432) + zext<?>(v10456))
  t477 = (v10421 - v10471)
  t478 = (v10462 - (v10446 + zext<?>(v10480)))
  t479 = (v10486 + 0x6c7c440)
  t480 = extract<63:56>(v10767)
  t481 = extract<55:48>(v10767)
  t482 = extract<47:40>(v10767)
  t483 = extract<39:32>(v10767)
  t484 = extract<31:24>(v10767)
  t485 = extract<23:16>(v10767)
  t486 = extract<15:8>(v10767)
  t487 = extract<63:56>(v11346)
  t488 = extract<55:48>(v11346)
  t489 = extract<47:40>(v11346)
  t490 = extract<39:32>(v11346)
  t491 = extract<31:24>(v11346)
  t492 = extract<23:16>(v11346)
  t493 = extract<15:8>(v11346)
  t494 = extract<63:56>(v10611)
  t495 = extract<55:48>(v10611)
  t496 = extract<47:40>(v10611)
  t497 = extract<39:32>(v10611)
  t498 = extract<31:24>(v10611)
  t499 = extract<23:16>(v10611)
  t500 = extract<15:8>(v10611)
  t501 = extract<63:56>(v11370)
  t502 = extract<55:48>(v11370)
  t503 = extract<47:40>(v11370)
  t504 = extract<39:32>(v11370)
  t505 = extract<31:24>(v11370)
  t506 = extract<23:16>(v11370)
  t507 = extract<15:8>(v11370)
  t508 = extract<63:56>(v11329)
  t509 = extract<55:48>(v11329)
  t510 = extract<47:40>(v11329)
  t511 = extract<39:32>(v11329)
  t512 = extract<31:24>(v11329)
  t513 = extract<23:16>(v11329)
  t514 = extract<15:8>(v11329)
  t515 = extract<63:56>(v10980)
  t516 = extract<55:48>(v10980)
  t517 = extract<47:40>(v10980)
  t518 = extract<39:32>(v10980)
  t519 = extract<31:24>(v10980)
  t520 = extract<23:16>(v10980)
  t521 = extract<15:8>(v10980)
  t522 = extract<63:56>(v11004)
  t523 = extract<55:48>(v11004)
  t524 = extract<47:40>(v11004)
  t525 = extract<39:32>(v11004)
  t526 = extract<31:24>(v11004)
  t527 = extract<23:16>(v11004)
  t528 = extract<15:8>(v11004)
  t529 = extract<63:56>(v11095)
  t530 = extract<55:48>(v11095)
  t531 = extract<47:40>(v11095)
  t532 = extract<39:32>(v11095)
  t533 = extract<31:24>(v11095)
  t534 = extract<23:16>(v11095)
  t535 = extract<15:8>(v11095)
  t536 = extract<63:56>(v11312)
  t537 = extract<55:48>(v11312)
  t538 = extract<47:40>(v11312)
  t539 = extract<39:32>(v11312)
  t540 = extract<31:24>(v11312)
  t541 = extract<23:16>(v11312)
  t542 = extract<15:8>(v11312)
  t543 = extract<63:56>(v11483)
  t544 = extract<55:48>(v11483)
  t545 = extract<47:40>(v11483)
  t546 = extract<39:32>(v11483)
  t547 = extract<31:24>(v11483)
  t548 = extract<23:16>(v11483)
  t549 = extract<15:8>(v11483)
  t550 = extract<63:56>(v11614)
  t551 = extract<55:48>(v11614)
  t552 = extract<47:40>(v11614)
  t553 = extract<39:32>(v11614)
  t554 = extract<31:24>(v11614)
  t555 = extract<23:16>(v11614)
  t556 = extract<15:8>(v11614)
  t557 = (((v8861 == 1) ? 0x1 : 0x0) & ((v8684 == 1) ? 0x1 : 0x0))
  t558 = zext<?>(v11721)
  t559 = (v11725 & v11722)
  t560 = extract<63:56>(v12032)
  t561 = extract<55:48>(v12032)
  t562 = extract<47:40>(v12032)
  t563 = extract<39:32>(v12032)
  t564 = extract<31:24>(v12032)
  t565 = extract<23:16>(v12032)
  t566 = extract<15:8>(v12032)
  t567 = extract<7:0>(v12433)
  t568 = zext<?>(v12457)
  t569 = zext<?>(v12463)
  t570 = concat(v12463, v12463)
  t571 = (v12383 - 0x40)
  t572 = (v12383 - 0x320)
  t573 = extract<63:56>(v12429)
  t574 = extract<55:48>(v12429)
  t575 = extract<47:40>(v12429)
  t576 = extract<39:32>(v12429)
  t577 = extract<31:24>(v12429)
  t578 = extract<23:16>(v12429)
  t579 = extract<15:8>(v12429)
  t580 = extract<63:56>(v12383)
  t581 = extract<55:48>(v12383)
  t582 = extract<47:40>(v12383)
  t583 = extract<39:32>(v12383)
  t584 = extract<31:24>(v12383)
  t585 = extract<23:16>(v12383)
  t586 = extract<15:8>(v12383)
  t587 = extract<63:56>(v12463)
  t588 = extract<55:48>(v12463)
  t589 = extract<47:40>(v12463)
  t590 = extract<39:32>(v12463)
  t591 = extract<31:24>(v12463)
  t592 = extract<23:16>(v12463)
  t593 = extract<15:8>(v12463)
  t594 = extract<63:56>(v12377)
  t595 = extract<55:48>(v12377)
  t596 = extract<47:40>(v12377)
  t597 = extract<39:32>(v12377)
  t598 = extract<31:24>(v12377)
  t599 = extract<23:16>(v12377)
  t600 = extract<15:8>(v12377)
  t601 = extract<63:56>(v12455)
  t602 = extract<55:48>(v12455)
  t603 = extract<47:40>(v12455)
  t604 = extract<39:32>(v12455)
  t605 = extract<31:24>(v12455)
  t606 = extract<23:16>(v12455)
  t607 = extract<15:8>(v12455)
  t608 = extract<63:56>(v12427)
  t609 = extract<55:48>(v12427)
  t610 = extract<47:40>(v12427)
  t611 = extract<39:32>(v12427)
  t612 = extract<31:24>(v12427)
  t613 = extract<23:16>(v12427)
  t614 = extract<15:8>(v12427)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141244967: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423a7a84: mov rbp, rsp
    rbp = v2770;

    // 0x1423a7a8b: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1423a7a93: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1423a7a9b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1423a7aa7: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1423a7abc: setb dil
    rdi = t1;

    // 0x1423a7ad2: mov rax, rcx
    rax = v2840;

    // 0x1423a7ae6: mov rsi, r15
    rsi = v2794;

    // 0x1423a7b23: mov r10, r11
    r10 = v2792;

    // 0x1423a7b26: xor r10, r9
    r10 = t2;

    // 0x1423a7b29: imul r10, r9
    r10 = t3;

    // 0x1423a7b2d: mov rcx, r10
    rcx = v2921;

    // 0x1423a7b30: shr rcx, 0x3c
    rcx = t4;

    // 0x1423a7b34: mov r8, r10
    r8 = v2921;

    // 0x1423a7b37: shr r8, 0x20
    r8 = t5;

    // 0x1423a7b3b: shr r8, cl
    r8 = t6;

    // 0x1423a7b3e: xor r8, r10
    r8 = t7;

    // 0x1423a7b4b: mov rbx, r11
    rbx = v2792;

    // 0x1423a7b4e: xor rbx, r10
    rbx = t8;

    // 0x1423a7b51: imul rbx, r10
    rbx = t9;

    // 0x1423a7b55: mov rcx, rbx
    rcx = v2968;

    // 0x1423a7b58: shr rcx, 0x3c
    rcx = t10;

    // 0x1423a7b5c: mov r13, rbx
    r13 = v2968;

    // 0x1423a7b5f: shr r13, 0x20
    r13 = t11;

    // 0x1423a7b63: shr r13, cl
    r13 = t12;

    // 0x1423a7b66: imul r8, r9
    r8 = t13;

    // 0x1423a7b6a: xor r13, rbx
    r13 = t14;

    // 0x1423a7b6d: imul r13, r10
    r13 = t15;

    // 0x1423a7b71: xor r8, r13
    r8 = t16;

    // 0x1423a7b7e: mov r10, r11
    r10 = v2792;

    // 0x1423a7b81: xor r10, r9
    r10 = t17;

    // 0x1423a7b84: imul r10, r9
    r10 = t18;

    // 0x1423a7b88: mov rcx, r10
    rcx = v3030;

    // 0x1423a7b8b: shr rcx, 0x3c
    rcx = t19;

    // 0x1423a7b8f: mov rbx, r10
    rbx = v3030;

    // 0x1423a7b92: shr rbx, 0x20
    rbx = t20;

    // 0x1423a7b96: shr rbx, cl
    rbx = t21;

    // 0x1423a7ba3: xor rcx, r8
    rcx = t22;

    // 0x1423a7ba6: xor rbx, r10
    rbx = t23;

    // 0x1423a7ba9: imul rbx, r9
    rbx = t24;

    // 0x1423a7bad: xor rbx, r13
    rbx = t25;

    // 0x1423a7bba: xor r8, rbx
    r8 = t26;

    // 0x1423a7bbd: or r8, rcx
    r8 = t27;

    // 0x1423a7bca: mov r10, r11
    r10 = v2792;

    // 0x1423a7bcd: xor r10, r9
    r10 = t28;

    // 0x1423a7bd0: imul r10, r9
    r10 = t29;

    // 0x1423a7bd4: mov rcx, r10
    rcx = v3113;

    // 0x1423a7bd7: shr rcx, 0x3c
    rcx = t30;

    // 0x1423a7bdb: mov rbx, r10
    rbx = v3113;

    // 0x1423a7bde: shr rbx, 0x20
    rbx = t31;

    // 0x1423a7be2: shr rbx, cl
    rbx = t32;

    // 0x1423a7be5: xor rbx, r10
    rbx = t33;

    // 0x1423a7be8: imul rbx, r9
    rbx = t34;

    // 0x1423a7bec: xor rbx, r13
    rbx = t35;

    // 0x1423a7bf9: xor rcx, rbx
    rcx = t36;

    // 0x1423a7c04: or rcx, r8
    rcx = t37;

    // 0x1423a7c12: sete r8b
    r8 = t38;

    // 0x1423a7c26: or rcx, r8
    rcx = v3226;

    // 0x1423a7c33: imul rdi, rcx
    rdi = v3240;

    // 0x1423a7c4e: mov rdi, r15
    rdi = v2794;

    // 0x1423a7c58: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x1423a7c5d: add r15, r8
    r15 = t39;

    // 0x1423a7c60: add r8, qword ptr [r12 + 0x50]
    r8 = t40;

    // 0x1423a7c65: imul rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1423a7c7c: mov rcx, r14
    rcx = v2809;

    // 0x1423a7c97: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1423a7c9f: add r9, rax
    r9 = v3355;

    // 0x1423a7ca6: add rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1423a7cb2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1423a7cba: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423a7ccc: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1423a7cd4: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1423a7d09: mov r10, r14
    r10 = v3434;

    // 0x1423a7d0c: xor r10, r9
    r10 = v3489;

    // 0x1423a7d13: mov rcx, r10
    rcx = v3500;

    // 0x1423a7d1a: mov rsi, r10
    rsi = v3500;

    // 0x1423a7d42: mov r9, r14
    r9 = v3434;

    // 0x1423a7d45: xor r9, rax
    r9 = v3550;

    // 0x1423a7d4c: mov rcx, r9
    rcx = v3561;

    // 0x1423a7d53: mov r10, r9
    r10 = v3561;

    // 0x1423a7d7e: mov rbx, r14
    rbx = v3434;

    // 0x1423a7d81: xor rbx, rax
    rbx = v3617;

    // 0x1423a7d88: mov rcx, rbx
    rcx = v3628;

    // 0x1423a7d8f: mov r10, rbx
    r10 = v3628;

    // 0x1423a7db2: or rcx, r9
    rcx = v3610;

    // 0x1423a7dc2: mov r10, r14
    r10 = v3434;

    // 0x1423a7dc5: xor r10, r9
    r10 = v3700;

    // 0x1423a7dcc: mov rcx, r10
    rcx = v3711;

    // 0x1423a7dd3: mov rbx, r10
    rbx = v3711;

    // 0x1423a7dfe: imul rdi, r9
    rdi = v3531;

    // 0x1423a7e0c: mov r10, qword ptr [rbp - 8]
    r10 = v2809;

    // 0x1423a7e2d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2842;

    // 0x1423a7e35: add rdx, rcx
    rdx = v3833;

    // 0x1423a7e49: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3436;

    // 0x1423a7e4d: sub rdi, rax
    rdi = t41;

    // 0x1423a7e5a: add rcx, rdi
    rcx = t42;

    // 0x1423a7e6e: add rdi, rcx
    rdi = v3894;

    // 0x1423a7e89: mov rdi, r14
    rdi = v3434;

    // 0x1423a7e8c: xor rdi, rdx
    rdi = v3927;

    // 0x1423a7e93: mov rcx, rdi
    rcx = v3938;

    // 0x1423a7e9a: mov rax, rdi
    rax = v3938;

    // 0x1423a7eb5: xor r11, rdx
    r11 = t43;

    // 0x1423a7eb8: imul r11, rdx
    r11 = t44;

    // 0x1423a7ebc: mov rcx, r11
    rcx = v3987;

    // 0x1423a7ebf: shr rcx, 0x3c
    rcx = t45;

    // 0x1423a7ec3: mov rdi, r11
    rdi = v3987;

    // 0x1423a7ec6: shr rdi, 0x20
    rdi = t46;

    // 0x1423a7eca: shr rdi, cl
    rdi = t47;

    // 0x1423a7ed0: xor rdi, r11
    rdi = t48;

    // 0x1423a7ed3: imul rdi, rdx
    rdi = t49;

    // 0x1423a7ed7: xor rdi, r13
    rdi = t50;

    // 0x1423a7ee7: imul rdx, r9
    rdx = v4043;

    // 0x1423a7eeb: mov r13, rbx
    r13 = v3841;

    // 0x1423a7eee: mov r10, qword ptr [rbp - 8]
    r10 = v2809;

    // 0x1423a7f06: sub rdi, rdx
    rdi = t51;

    // 0x1423a7f09: sub rdi, rcx
    rdi = v4080;

    // 0x1423a7f16: add rsi, rdi
    rsi = t52;

    // 0x1423a7f1d: add rdx, rcx
    rdx = v4106;

    // 0x1423a7f2d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3199;

    // 0x1423a7f35: add rcx, rsi
    rcx = v4124;

    // 0x1423a7f57: sub r15, r11
    r15 = t53;

    // 0x1423a7f5a: mov rdx, r13
    rdx = v4059;

    // 0x1423a7f5d: or rdx, r9
    rdx = v3777;

    // 0x1423a7f60: or rdx, rdi
    rdx = v4186;

    // 0x1423a7f63: imul r15, rdx
    r15 = v4176;

    // 0x1423a7f6a: add r15, rsi
    r15 = t54;

    // 0x1423a7f7f: mov r15, r10
    r15 = v4057;

    // 0x1423a7f82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3408;

    // 0x1423a7f86: sub rbx, rdi
    rbx = t55;

    // 0x1423a7f93: add r10, rbx
    r10 = t56;

    // 0x1423a7fa3: imul r10, rdx
    r10 = v4254;

    // 0x1423a7fa7: add rbx, r10
    rbx = t57;

    // 0x1423a7faf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3421;

    // 0x1423a7fb3: sub rdi, r14
    rdi = v4295;

    // 0x1423a7fb6: imul rdi, rdx
    rdi = v4297;

    // 0x1423a7fba: add rdi, r14
    rdi = v4305;

    // 0x1423a7fc2: sub r8, r11
    r8 = t58;

    // 0x1423a7fc5: imul r8, rdx
    r8 = v4328;

    // 0x1423a7fc9: add r8, rsi
    r8 = t59;

    // 0x1423a7fe8: sub rdi, r14
    rdi = v4368;

    // 0x1423a7feb: sub rsi, r14
    rsi = v4361;

    // 0x1423a7ff6: sub rsi, rdi
    rsi = v4378;

    // 0x1423a8006: mov r10, qword ptr [rbp - 0x18]
    r10 = v3199;

    // 0x1423a800e: add rdi, r8
    rdi = v4390;

    // 0x1423a8019: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3297;

    // 0x1423a8033: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3357;

    // 0x1423a8037: imul rdi, rdx
    rdi = v4458;

    // 0x1423a803b: add rdi, rsi
    rdi = v4460;

    // 0x1423a8046: imul rdx, qword ptr [rbp - 0x60]
    rdx = v3376;

    // 0x1423a804b: add rdx, rsi
    rdx = v4483;

    // 0x1423a8078: add rsi, rdx
    rsi = v4526;

    // 0x1423a808d: imul rax, r9
    rax = v4557;

    // 0x1423a809b: imul rdx, r9
    rdx = v4563;

    // 0x1423a80b0: sub rdx, rsi
    rdx = v4565;

    // 0x1423a80c8: add rax, rsi
    rax = v4605;

    // 0x1423a80cb: add rax, rdi
    rax = v4613;

    // 0x1423a80e2: pop rbp
    rbp = v2057;

    // 0x1414d99a4: mov rbp, rsp
    rbp = v4660;

    // 0x1414d99ae: mov rax, qword ptr [r12]
    rax = v4138;

    // 0x1414d99b9: mov rax, qword ptr [r12 + 0x30]
    rax = v4276;

    // 0x1414d99c5: mov rax, qword ptr [r12 + 0x48]
    rax = v4309;

    // 0x1414d99d1: mov rax, qword ptr [r12 + 0x50]
    rax = v4340;

    // 0x1414d99da: mov r10, qword ptr [r12 + 0x198]
    r10 = v4538;

    // 0x1414d9a03: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1414d9a15: mov rax, rcx
    rax = v4768;

    // 0x1414d9a28: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1414d9a45: add rdx, rsi
    rdx = v4813;

    // 0x1414d9a55: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414d9a5d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1414d9a6c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v4416;

    // 0x1414d9a7b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1414d9a8a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v4464;

    // 0x1414d9ab7: mov rsi, qword ptr [r12 + 0x170]
    rsi = v4487;

    // 0x1414d9ac6: mov rbx, qword ptr [r12 + 8]
    rbx = v4212;

    // 0x1414d9acb: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1414d9ae0: mov rdx, rdi
    rdx = v4857;

    // 0x1414d9b3c: add rdx, rsi
    rdx = v5064;

    // 0x1414d9b54: mov rsi, rdi
    rsi = v4857;

    // 0x1414d9b78: mov r9, rcx
    r9 = v5082;

    // 0x1414d9b7b: mov r13, rcx
    r13 = v5082;

    // 0x1414d9b7e: xor r9, r8
    r9 = v5124;

    // 0x1414d9b85: mov rcx, r9
    rcx = v5137;

    // 0x1414d9b93: mov r12, r9
    r12 = v5137;

    // 0x1414d9bbb: mov r8, r13
    r8 = v5128;

    // 0x1414d9bbe: xor r8, rdi
    r8 = v5198;

    // 0x1414d9bc5: mov rcx, r8
    rcx = v5209;

    // 0x1414d9bcc: mov r9, r8
    r9 = v5209;

    // 0x1414d9be4: add rbx, r14
    rbx = t60;

    // 0x1414d9bee: add r11, r14
    r11 = t61;

    // 0x1414d9c1e: mov r9, r13
    r9 = v5128;

    // 0x1414d9c25: xor r9, rdi
    r9 = v5334;

    // 0x1414d9c2c: mov rcx, r9
    rcx = v5356;

    // 0x1414d9c33: mov r11, r9
    r11 = v5356;

    // 0x1414d9c3a: shr r11, cl
    r11 = v5371;

    // 0x1414d9c64: or rcx, r8
    rcx = v5314;

    // 0x1414d9c75: mov r9, r13
    r9 = v5128;

    // 0x1414d9c78: xor r9, r8
    r9 = v5459;

    // 0x1414d9c7f: mov rcx, r9
    rcx = v5470;

    // 0x1414d9c86: mov r11, r9
    r11 = v5470;

    // 0x1414d9cbf: imul rsi, rcx
    rsi = v5179;

    // 0x1414d9cc3: mov r11, rcx
    r11 = v5551;

    // 0x1414d9ccd: mov r12, rdx
    r12 = v5084;

    // 0x1414d9cd3: mov rcx, rdi
    rcx = v5568;

    // 0x1414d9cd6: mov rbx, rdi
    rbx = v5568;

    // 0x1414d9cdf: mov rdx, r15
    rdx = v4762;

    // 0x1414d9d3b: mov r15, qword ptr [rbp - 0x20]
    r15 = v5088;

    // 0x1414d9d4f: imul rsi, r11
    rsi = v5715;

    // 0x1414d9d53: mov rcx, rbx
    rcx = v5578;

    // 0x1414d9d82: imul rsi, r11
    rsi = v5787;

    // 0x1414d9d86: mov rcx, rbx
    rcx = v5578;

    // 0x1414d9db5: imul rsi, r11
    rsi = v5859;

    // 0x1414d9db9: mov rcx, rbx
    rcx = v5578;

    // 0x1414d9df6: imul rcx, r11
    rcx = v5953;

    // 0x1414d9dfe: mov rsi, rbx
    rsi = v5578;

    // 0x1414d9e35: imul rsi, r11
    rsi = v6058;

    // 0x1414d9e39: mov rcx, rbx
    rcx = v5578;

    // 0x1414d9e6c: mov r8, rcx
    r8 = v6130;

    // 0x1414d9e8c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4872;

    // 0x1414d9e9f: mov r11, rsi
    r11 = v6163;

    // 0x1414d9ea2: xor r11, r9
    r11 = v6165;

    // 0x1414d9ea9: mov rcx, r11
    rcx = v6176;

    // 0x1414d9eb0: mov rdi, r11
    rdi = v6176;

    // 0x1414d9ec4: mov r15, rsi
    r15 = v6163;

    // 0x1414d9ec7: xor r15, r14
    r15 = v6205;

    // 0x1414d9ece: mov rcx, r15
    rcx = v6216;

    // 0x1414d9ed5: mov r13, r15
    r13 = v6216;

    // 0x1414d9f07: mov r11, rsi
    r11 = v6163;

    // 0x1414d9f0a: xor r11, r9
    r11 = v6283;

    // 0x1414d9f11: mov rcx, r11
    rcx = v6294;

    // 0x1414d9f18: mov r15, r11
    r15 = v6294;

    // 0x1414d9f39: mov r9, r12
    r9 = v5566;

    // 0x1414d9f49: or rcx, r14
    rcx = v6276;

    // 0x1414d9f5a: xor rsi, r14
    rsi = v6378;

    // 0x1414d9f61: mov rcx, rsi
    rcx = v6387;

    // 0x1414d9f68: mov r15, rsi
    r15 = v6387;

    // 0x1414d9f91: imul rcx, rax
    rcx = v6153;

    // 0x1414d9fa5: mov rdi, r12
    rdi = v5566;

    // 0x1414d9fa8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4857;

    // 0x1414d9fce: mov r15, r13
    r15 = v6352;

    // 0x1414d9fd8: mov rcx, rbx
    rcx = v6161;

    // 0x1414d9fdf: or rcx, rdi
    rcx = v6526;

    // 0x1414d9fec: mov r11, rcx
    r11 = v6550;

    // 0x1414d9fef: mov rbx, rcx
    rbx = v6550;

    // 0x1414d9ff2: xor r11, rdi
    r11 = v6557;

    // 0x1414d9ff9: mov rcx, r11
    rcx = v6570;

    // 0x1414da000: mov r9, r11
    r9 = v6570;

    // 0x1414da017: mov r14, rbx
    r14 = v6561;

    // 0x1414da01a: mov r13, rbx
    r13 = v6561;

    // 0x1414da01d: xor r14, r11
    r14 = v6606;

    // 0x1414da024: mov rcx, r14
    rcx = v6619;

    // 0x1414da02b: mov rbx, r14
    rbx = v6619;

    // 0x1414da062: mov r11, r13
    r11 = v6610;

    // 0x1414da06c: xor r11, r9
    r11 = v6695;

    // 0x1414da073: mov rcx, r11
    rcx = v6717;

    // 0x1414da07a: mov r14, r11
    r14 = v6717;

    // 0x1414da0b1: mov r14, r13
    r14 = v6610;

    // 0x1414da0b4: xor r14, r11
    r14 = v6800;

    // 0x1414da0bb: mov rcx, r14
    rcx = v6811;

    // 0x1414da0c2: mov r13, r14
    r13 = v6811;

    // 0x1414da0fa: mov r11, r15
    r11 = v6528;

    // 0x1414da103: mov r15, rdx
    r15 = v6908;

    // 0x1414da113: imul rsi, rdi
    rsi = v6514;

    // 0x1414da11a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4708;

    // 0x1414da121: mov rsi, rcx
    rsi = v6948;

    // 0x1414da127: mov rdx, r12
    rdx = v5566;

    // 0x1414da12a: mov rax, r12
    rax = v5566;

    // 0x1414da130: imul rax, rdi
    rax = v6964;

    // 0x1414da137: mov r12, r8
    r12 = v6132;

    // 0x1414da142: mov r13, r11
    r13 = v6906;

    // 0x1414da18d: mov r9, rdx
    r9 = v6960;

    // 0x1414da190: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4764;

    // 0x1414da1aa: mov r9, rdx
    r9 = v7097;

    // 0x1414da1ad: mov r14, rdx
    r14 = v7097;

    // 0x1414da1c3: imul r11, rdi
    r11 = v7117;

    // 0x1414da1d2: mov rdx, r13
    rdx = v6992;

    // 0x1414da1e2: mov r8, qword ptr [rbp - 0x10]
    r8 = v6485;

    // 0x1414da1e6: mov rax, r8
    rax = v7186;

    // 0x1414da217: imul rax, rsi
    rax = v7200;

    // 0x1414da254: mov r11, rdx
    r11 = v7175;

    // 0x1414da264: mov rdi, r8
    rdi = v7186;

    // 0x1414da29c: add rdi, rax
    rdi = v7375;

    // 0x1414da2d5: mov rcx, r8
    rcx = v7186;

    // 0x1414da2d8: mov rdi, r8
    rdi = v7186;

    // 0x1414da2ff: mov r8, rdx
    r8 = v7399;

    // 0x1414da306: add rdi, r9
    rdi = v7504;

    // 0x1414da30d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4885;

    // 0x1414da325: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5088;

    // 0x1414da346: mov r9, rcx
    r9 = v7472;

    // 0x1414da359: mov r15, qword ptr [rbp - 0x70]
    r15 = v5562;

    // 0x1414da35d: imul rsi, r15
    rsi = v7575;

    // 0x1414da361: mov r14, qword ptr [rbp - 0x18]
    r14 = v5578;

    // 0x1414da365: mov r9, r14
    r9 = v7618;

    // 0x1414da37b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5596;

    // 0x1414da383: add rsi, r9
    rsi = v7648;

    // 0x1414da386: sub rdi, r9
    rdi = v7638;

    // 0x1414da39a: add r9, r11
    r9 = v7680;

    // 0x1414da3e4: add rdi, rax
    rdi = v7759;

    // 0x1414da3f8: mov r8, rdx
    r8 = v7563;

    // 0x1414da40b: imul rsi, r15
    rsi = v7818;

    // 0x1414da40f: mov r12, r14
    r12 = v7618;

    // 0x1414da412: mov rax, r14
    rax = v7618;

    // 0x1414da422: mov rcx, rbx
    rcx = v7656;

    // 0x1414da43e: mov rbx, r8
    rbx = v7806;

    // 0x1414da44e: imul rsi, r15
    rsi = v7898;

    // 0x1414da452: mov r8, r15
    r8 = v7612;

    // 0x1414da455: mov rax, r14
    rax = v7618;

    // 0x1414da4ae: mov rax, qword ptr [rbp - 0x10]
    rax = v6485;

    // 0x1414da4d6: mov r11, qword ptr [rbp - 0x38]
    r11 = v7399;

    // 0x1414da4de: add rax, rdi
    rax = v8046;

    // 0x1414da502: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4764;

    // 0x1414da509: mov rsi, r15
    rsi = v8106;

    // 0x1414da51f: imul rcx, r8
    rcx = v8098;

    // 0x1414da536: imul r9, r8
    r9 = v7972;

    // 0x1414da53a: mov rbx, r12
    rbx = v7830;

    // 0x1414da543: imul r14, r8
    r14 = v7999;

    // 0x1414da54a: mov r8, r12
    r8 = v8191;

    // 0x1414da55b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5596;

    // 0x1414da563: add rax, rdi
    rax = v8220;

    // 0x1414da56d: sub r13, rdi
    r13 = v8222;

    // 0x1414da57d: mov rax, qword ptr [rbp - 0x98]
    rax = v7200;

    // 0x1414da588: add r13, rax
    r13 = v8265;

    // 0x1414da5d0: sub rsi, rdi
    rsi = v8355;

    // 0x1414da5e3: add rcx, rdi
    rcx = v8381;

    // 0x1414da5f3: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6984;

    // 0x1414da5fe: add rax, r11
    rax = v8399;

    // 0x1414da60f: mov rax, qword ptr [rbp - 0x68]
    rax = v5128;

    // 0x1414da613: xor rax, rsi
    rax = v8432;

    // 0x1414da61a: mov rcx, rax
    rcx = v8443;

    // 0x1414da621: mov r11, rax
    r11 = v8443;

    // 0x1414da64d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4898;

    // 0x1414da654: mov r11, rsi
    r11 = v8502;

    // 0x1414da657: xor r11, r10
    r11 = t62;

    // 0x1414da65a: imul r11, r10
    r11 = t63;

    // 0x1414da65e: mov rcx, r11
    rcx = v8513;

    // 0x1414da661: shr rcx, 0x3c
    rcx = t64;

    // 0x1414da665: mov r14, r11
    r14 = v8513;

    // 0x1414da668: shr r14, 0x20
    r14 = t65;

    // 0x1414da66c: shr r14, cl
    r14 = t66;

    // 0x1414da679: mov rdx, rsi
    rdx = v8502;

    // 0x1414da67c: xor rdx, r12
    rdx = t67;

    // 0x1414da67f: imul rdx, r12
    rdx = t68;

    // 0x1414da683: mov rcx, rdx
    rcx = v8553;

    // 0x1414da686: shr rcx, 0x3c
    rcx = t69;

    // 0x1414da68a: mov rax, rdx
    rax = v8553;

    // 0x1414da68d: shr rax, 0x20
    rax = t70;

    // 0x1414da691: shr rax, cl
    rax = t71;

    // 0x1414da694: xor r14, r11
    r14 = t72;

    // 0x1414da697: imul r14, r10
    r14 = t73;

    // 0x1414da69b: xor rax, rdx
    rax = t74;

    // 0x1414da69e: imul rax, r12
    rax = t75;

    // 0x1414da6a2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5596;

    // 0x1414da6b2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8060;

    // 0x1414da6be: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4734;

    // 0x1414da6d7: imul rdi, qword ptr [rbp - 0x70]
    rdi = v8492;

    // 0x1414da6dc: xor rax, r14
    rax = t76;

    // 0x1414da6ec: sete r15b
    r15 = t77;

    // 0x1414da701: mov rdx, rsi
    rdx = v8502;

    // 0x1414da704: xor rdx, rax
    rdx = t78;

    // 0x1414da707: imul rdx, rax
    rdx = t79;

    // 0x1414da70b: mov rcx, rdx
    rcx = v8703;

    // 0x1414da70e: shr rcx, 0x3c
    rcx = t80;

    // 0x1414da712: mov r11, rdx
    r11 = v8703;

    // 0x1414da715: shr r11, 0x20
    r11 = t81;

    // 0x1414da719: shr r11, cl
    r11 = t82;

    // 0x1414da71c: xor r11, rdx
    r11 = t83;

    // 0x1414da71f: imul r11, rax
    r11 = t84;

    // 0x1414da723: xor r11, r14
    r11 = t85;

    // 0x1414da735: sete cl
    rcx = t86;

    // 0x1414da738: mov eax, ecx
    rax = t87;

    // 0x1414da74a: mov rdx, rsi
    rdx = v8502;

    // 0x1414da74d: xor rdx, r11
    rdx = t88;

    // 0x1414da750: imul rdx, r11
    rdx = t89;

    // 0x1414da754: mov rcx, rdx
    rcx = v8790;

    // 0x1414da757: shr rcx, 0x3c
    rcx = t90;

    // 0x1414da75b: mov r12, rdx
    r12 = v8790;

    // 0x1414da75e: shr r12, 0x20
    r12 = t91;

    // 0x1414da762: shr r12, cl
    r12 = t92;

    // 0x1414da765: xor r12, rdx
    r12 = t93;

    // 0x1414da768: imul r12, r11
    r12 = t94;

    // 0x1414da76c: mov r11d, eax
    r11 = t87;

    // 0x1414da76f: and r11b, r15b
    r11 = t95;

    // 0x1414da772: xor r12, r14
    r12 = t96;

    // 0x1414da784: sete cl
    rcx = t97;

    // 0x1414da787: mov r15d, ecx
    r15 = t98;

    // 0x1414da79a: xor rsi, rax
    rsi = t99;

    // 0x1414da79d: imul rsi, rax
    rsi = t100;

    // 0x1414da7a1: mov rcx, rsi
    rcx = v8884;

    // 0x1414da7a4: shr rcx, 0x3c
    rcx = t101;

    // 0x1414da7a8: mov rdx, rsi
    rdx = v8884;

    // 0x1414da7ab: shr rdx, 0x20
    rdx = t102;

    // 0x1414da7af: shr rdx, cl
    rdx = t103;

    // 0x1414da7b8: xor rdx, rsi
    rdx = t104;

    // 0x1414da7bb: imul rdx, rax
    rdx = t105;

    // 0x1414da7bf: xor rdx, r14
    rdx = t106;

    // 0x1414da7c2: sub rdx, rdi
    rdx = t107;

    // 0x1414da7cf: add r12, rdx
    r12 = t108;

    // 0x1414da7d2: movzx eax, r11b
    rax = t109;

    // 0x1414da7d6: and eax, r15d
    rax = t110;

    // 0x1414da7dd: imul r12, rax
    r12 = t111;

    // 0x1414da7e1: add r12, rdi
    r12 = t112;

    // 0x1414da7ee: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4872;

    // 0x1414da7f5: mov rsi, r11
    rsi = v9005;

    // 0x1414da7f8: xor rsi, rdx
    rsi = v9003;

    // 0x1414da7ff: mov rcx, rsi
    rcx = v9016;

    // 0x1414da806: mov rax, rsi
    rax = v9016;

    // 0x1414da81d: mov r8, r11
    r8 = v9005;

    // 0x1414da820: xor r8, rsi
    r8 = v9052;

    // 0x1414da827: mov rcx, r8
    rcx = v9063;

    // 0x1414da82e: mov r9, r8
    r9 = v9063;

    // 0x1414da843: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4734;

    // 0x1414da847: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5596;

    // 0x1414da85b: sub r14, r12
    r14 = t113;

    // 0x1414da882: mov rsi, r11
    rsi = v9005;

    // 0x1414da885: xor rsi, rdx
    rsi = v9166;

    // 0x1414da88c: mov rcx, rsi
    rcx = v9177;

    // 0x1414da893: mov r8, rsi
    r8 = v9177;

    // 0x1414da89d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8201;

    // 0x1414da8a1: mov r9, qword ptr [rbp - 0x18]
    r9 = v8610;

    // 0x1414da8c7: mov r9, rdx
    r9 = v9264;

    // 0x1414da8d8: mov rsi, r11
    rsi = v9005;

    // 0x1414da8db: xor rsi, rdx
    rsi = v9279;

    // 0x1414da8e2: mov rcx, rsi
    rcx = v9290;

    // 0x1414da8e9: mov r8, rsi
    r8 = v9290;

    // 0x1414da8fa: mov r15, qword ptr [rbp - 0x10]
    r15 = v8627;

    // 0x1414da902: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8236;

    // 0x1414da909: mov r10, qword ptr [rbp - 0x78]
    r10 = v8413;

    // 0x1414da946: xor r11, rsi
    r11 = v9407;

    // 0x1414da94d: mov rcx, r11
    rcx = v9416;

    // 0x1414da954: mov r8, r11
    r8 = v9416;

    // 0x1414da96f: mov rax, r8
    rax = v9456;

    // 0x1414da972: sub rax, r12
    rax = t114;

    // 0x1414da975: sub rax, r14
    rax = v9476;

    // 0x1414da982: add r8, rax
    r8 = t115;

    // 0x1414da9a0: sub rdi, rax
    rdi = v9528;

    // 0x1414da9a3: sub rdi, r12
    rdi = t116;

    // 0x1414da9b0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6526;

    // 0x1414da9b7: mov r9, r11
    r9 = v9548;

    // 0x1414da9ba: xor r9, rsi
    r9 = v9546;

    // 0x1414da9c1: mov rcx, r9
    rcx = v9559;

    // 0x1414da9c8: mov rdx, r9
    rdx = v9559;

    // 0x1414da9df: mov r10, r11
    r10 = v9548;

    // 0x1414da9e2: xor r10, r9
    r10 = v9595;

    // 0x1414da9e9: mov rcx, r10
    rcx = v9606;

    // 0x1414da9f0: mov rbx, r10
    rbx = v9606;

    // 0x1414daa05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4734;

    // 0x1414daa09: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6984;

    // 0x1414daa4c: mov r9, r11
    r9 = v9548;

    // 0x1414daa4f: xor r9, rsi
    r9 = v9723;

    // 0x1414daa56: mov rcx, r9
    rcx = v9734;

    // 0x1414daa5d: mov r10, r9
    r10 = v9734;

    // 0x1414daa8a: mov r15, rcx
    r15 = v9808;

    // 0x1414daa9e: mov r9, r11
    r9 = v9548;

    // 0x1414daaa1: xor r9, rsi
    r9 = v9823;

    // 0x1414daaa8: mov rcx, r9
    rcx = v9834;

    // 0x1414daaaf: mov r10, r9
    r10 = v9834;

    // 0x1414daaf6: mov r10, r11
    r10 = v9548;

    // 0x1414daaf9: xor r10, r9
    r10 = v9935;

    // 0x1414dab00: mov rcx, r10
    rcx = v9946;

    // 0x1414dab07: mov r11, r10
    r11 = v9946;

    // 0x1414dab22: mov rdx, r11
    rdx = v9986;

    // 0x1414dab25: sub rdx, r12
    rdx = t117;

    // 0x1414dab28: sub rdx, r14
    rdx = v10006;

    // 0x1414dab2b: sub rdx, r8
    rdx = v10014;

    // 0x1414dab2e: sub rdx, rdi
    rdx = v10022;

    // 0x1414dab3b: mov r11, qword ptr [rbp - 0x170]
    r11 = v6610;

    // 0x1414dab42: xor r11, r10
    r11 = v10038;

    // 0x1414dab49: mov rcx, r11
    rcx = v10049;

    // 0x1414dab50: mov r9, r11
    r9 = v10049;

    // 0x1414dab64: add rcx, rdx
    rcx = t118;

    // 0x1414dab72: sub r9, r12
    r9 = t119;

    // 0x1414dab75: sub r9, r14
    r9 = v10106;

    // 0x1414dab78: sub r9, r8
    r9 = v10114;

    // 0x1414dab85: mov rbx, rdx
    rbx = v10132;

    // 0x1414dab8c: sub r9, rdi
    r9 = v10122;

    // 0x1414dab8f: sub r9, rcx
    r9 = v10156;

    // 0x1414dab9c: add rdx, r9
    rdx = t120;

    // 0x1414dab9f: add r12, qword ptr [rbp - 0x128]
    r12 = t121;

    // 0x1414daba6: add r12, rax
    r12 = v10182;

    // 0x1414daba9: add r12, rdi
    r12 = v10190;

    // 0x1414dabac: add r12, rcx
    r12 = v10198;

    // 0x1414dabb9: add rcx, r12
    rcx = t122;

    // 0x1414dabbc: mov rax, qword ptr [rbp - 0x38]
    rax = v7399;

    // 0x1414dabcb: add rcx, rdx
    rcx = v10216;

    // 0x1414dabd2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5534;

    // 0x1414dabd9: or rdx, qword ptr [rbp - 0x60]
    rdx = v5430;

    // 0x1414dabe4: mov r11, qword ptr [rbp - 0x110]
    r11 = v4796;

    // 0x1414dabeb: mov eax, r11d
    rax = t123;

    // 0x1414dabee: and eax, 0x1346c551
    rax = t124;

    // 0x1414dabf3: add rax, rax
    rax = t125;

    // 0x1414dac00: lea rsi, [r11 + r8]
    rsi = t126;

    // 0x1414dac04: mov rdi, rsi
    rdi = v10310;

    // 0x1414dac07: sub rsi, rax
    rsi = t127;

    // 0x1414dac0a: mov rax, qword ptr [rbp - 0x68]
    rax = v8973;

    // 0x1414dac0e: or rax, qword ptr [rbp - 0x18]
    rax = v10322;

    // 0x1414dac12: mov rcx, rax
    rcx = v10324;

    // 0x1414dac15: or rcx, qword ptr [rbp - 0x20]
    rcx = v10331;

    // 0x1414dac1d: or rcx, qword ptr [rbp - 0x118]
    rcx = v10333;

    // 0x1414dac24: or rcx, rdx
    rcx = v10351;

    // 0x1414dac27: mov r15, rcx
    r15 = v10358;

    // 0x1414dac2a: mov r10, qword ptr [rbp - 0x180]
    r10 = v5260;

    // 0x1414dac31: imul r15, r10
    r15 = t128;

    // 0x1414dac35: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4721;

    // 0x1414dac39: mov r13, qword ptr [rbp - 0x188]
    r13 = v5025;

    // 0x1414dac40: add rdx, r13
    rdx = t129;

    // 0x1414dac43: sub rdx, r15
    rdx = t130;

    // 0x1414dac46: mov r12, qword ptr [rbp - 0x58]
    r12 = v9661;

    // 0x1414dac4e: sub r10, r15
    r10 = t131;

    // 0x1414dac51: sub r10, rdx
    r10 = v10399;

    // 0x1414dac62: and rdi, r9
    rdi = t132;

    // 0x1414dac65: mov rbx, r11
    rbx = v10287;

    // 0x1414dac68: mov r14, r11
    r14 = v10287;

    // 0x1414dac6b: shr r14, 0x21
    r14 = t133;

    // 0x1414dac6f: shr rbx, 0x20
    rbx = t134;

    // 0x1414dac73: and ebx, 0xd8f8881
    rbx = t135;

    // 0x1414dac7c: adc r14d, 0
    r14 = t136;

    // 0x1414dac80: and rsi, r9
    rsi = t137;

    // 0x1414dac86: sbb r14d, ebx
    r14 = t138;

    // 0x1414dac89: add r14d, 0x6c7c440
    r14 = t139;

    // 0x1414dac90: shl r14, 0x21
    r14 = t140;

    // 0x1414dac94: or r14, rsi
    r14 = t141;

    // 0x1414dacb6: mov rsi, r13
    rsi = v10375;

    // 0x1414dacb9: add rsi, r14
    rsi = t142;

    // 0x1414dacbc: sub rsi, r15
    rsi = t143;

    // 0x1414dacbf: sub rsi, rdx
    rsi = v10557;

    // 0x1414dacc2: add r15, rdi
    r15 = t144;

    // 0x1414dacc5: add r15, rdx
    r15 = v10573;

    // 0x1414dacc8: sub rsi, r10
    rsi = v10565;

    // 0x1414daccb: add r15, r10
    r15 = v10581;

    // 0x1414dacce: mov r9, qword ptr [rbp - 0x38]
    r9 = v10226;

    // 0x1414dacd6: add r15, rsi
    r15 = v10597;

    // 0x1414dace3: mov r13, qword ptr [rbp - 0x30]
    r13 = v4734;

    // 0x1414dacea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4695;

    // 0x1414dacf1: sub rdi, rsi
    rdi = t145;

    // 0x1414dacfe: add rdx, rdi
    rdx = t146;

    // 0x1414dad01: imul rcx, rdx
    rcx = t147;

    // 0x1414dad12: add rsi, rcx
    rsi = t148;

    // 0x1414dad15: sub rdi, rsi
    rdi = t149;

    // 0x1414dad22: add r8, rdi
    r8 = t150;

    // 0x1414dad25: mov rbx, r12
    rbx = v10393;

    // 0x1414dad2c: add rsi, r8
    rsi = v10663;

    // 0x1414dad2f: sub rdx, r8
    rdx = v10642;

    // 0x1414dad32: sub rdx, rcx
    rdx = t151;

    // 0x1414dad3f: sub rcx, rsi
    rcx = t152;

    // 0x1414dad42: mov r8, qword ptr [rbp - 0x50]
    r8 = v10132;

    // 0x1414dad4a: sub rdx, rcx
    rdx = v10711;

    // 0x1414dad4d: add rcx, rsi
    rcx = v10695;

    // 0x1414dad5a: add rsi, rcx
    rsi = t153;

    // 0x1414dad61: mov r12, r9
    r12 = v10605;

    // 0x1414dad64: add rsi, rdx
    rsi = v10753;

    // 0x1414dad6e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4708;

    // 0x1414dad89: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9111;

    // 0x1414dad8d: mov r9, rsi
    r9 = v10806;

    // 0x1414dad90: or r9, rbx
    r9 = v10689;

    // 0x1414dad93: or r9, rax
    r9 = v10324;

    // 0x1414dad96: mov r10, r9
    r10 = v10817;

    // 0x1414dad99: or r10, r8
    r10 = v10824;

    // 0x1414dad9c: or r10, r12
    r10 = v10826;

    // 0x1414dad9f: imul r10, rcx
    r10 = t154;

    // 0x1414dadaa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4721;

    // 0x1414dadae: mov rcx, rdx
    rcx = v10861;

    // 0x1414dadb1: and rcx, 0xffffffffffffff00
    rcx = t155;

    // 0x1414dadbb: or rax, rcx
    rax = t156;

    // 0x1414dadcc: imul rcx, rax
    rcx = t157;

    // 0x1414dadd0: mov rax, rdx
    rax = v10861;

    // 0x1414dadd3: sub rcx, rdx
    rcx = t158;

    // 0x1414dadda: imul rdi, rdx
    rdi = t159;

    // 0x1414dadde: sub rdi, rcx
    rdi = v10903;

    // 0x1414dade6: add rdi, rcx
    rdi = v10899;

    // 0x1414dade9: add rax, rdi
    rax = v10889;

    // 0x1414dadec: mov rcx, rax
    rcx = v10927;

    // 0x1414dadef: mov rsi, r12
    rsi = v10765;

    // 0x1414dadf2: mov rax, r12
    rax = v10765;

    // 0x1414dadf5: or rax, r8
    rax = v10729;

    // 0x1414dadfc: mov r12, rbx
    r12 = v10689;

    // 0x1414dadff: or rax, rbx
    rax = v10689;

    // 0x1414dae09: add rdi, rcx
    rdi = v10935;

    // 0x1414dae0c: mov rax, qword ptr [rbp - 0x110]
    rax = v4796;

    // 0x1414dae13: sub r14, rax
    r14 = t160;

    // 0x1414dae1a: mov rbx, rsi
    rbx = v10937;

    // 0x1414dae1d: add r14, rax
    r14 = v10988;

    // 0x1414dae2d: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4859;

    // 0x1414dae34: sub rax, rsi
    rax = t161;

    // 0x1414dae41: add rcx, rax
    rcx = t162;

    // 0x1414dae48: add rsi, rcx
    rsi = v11021;

    // 0x1414dae55: sub rdx, rsi
    rdx = t163;

    // 0x1414dae5c: add rsi, rdx
    rsi = v11045;

    // 0x1414dae5f: add rdx, rcx
    rdx = v11041;

    // 0x1414dae69: add rdx, rsi
    rdx = v11067;

    // 0x1414dae7a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4872;

    // 0x1414dae85: mov rax, qword ptr [rbp - 0x70]
    rax = v5562;

    // 0x1414dae89: or rax, qword ptr [rbp - 0x60]
    rax = t164;

    // 0x1414dae9b: mov rcx, rax
    rcx = v11122;

    // 0x1414daea2: add rcx, rsi
    rcx = v11109;

    // 0x1414daec2: add r11, rsi
    r11 = v11158;

    // 0x1414daec5: mov rbx, qword ptr [rbp - 0x100]
    rbx = v7433;

    // 0x1414daecc: add rsi, rbx
    rsi = v11173;

    // 0x1414daecf: add rsi, rax
    rsi = v11175;

    // 0x1414daed6: add r11, rax
    r11 = v11165;

    // 0x1414daed9: sub rax, rsi
    rax = v11142;

    // 0x1414daedc: add rax, r8
    rax = v11152;

    // 0x1414daedf: add rcx, rsi
    rcx = v11191;

    // 0x1414daee2: sub r11, rsi
    r11 = v11195;

    // 0x1414daee5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10132;

    // 0x1414daeed: add rcx, rax
    rcx = v11237;

    // 0x1414daef0: sub r11, rax
    r11 = v11227;

    // 0x1414daf00: mov r8, qword ptr [rbp - 0x38]
    r8 = v10226;

    // 0x1414daf08: add rax, rcx
    rax = v11241;

    // 0x1414daf0b: mov r11, qword ptr [rbp - 0x118]
    r11 = v5321;

    // 0x1414daf12: or r9, r11
    r9 = v10817;

    // 0x1414daf15: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10269;

    // 0x1414daf1c: or r9, r13
    r9 = v11283;

    // 0x1414daf1f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10941;

    // 0x1414daf23: or rcx, r9
    rcx = v11292;

    // 0x1414daf26: imul rcx, qword ptr [rbp - 0x1a8]
    rcx = t165;

    // 0x1414daf2e: add rcx, qword ptr [rbp - 0xa8]
    rcx = t166;

    // 0x1414daf35: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9906;

    // 0x1414daf43: add r10, qword ptr [rbp - 0xf8]
    r10 = v10840;

    // 0x1414daf51: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x1414daf58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10248;

    // 0x1414daf65: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10767;

    // 0x1414dafa4: or rax, r8
    rax = v11458;

    // 0x1414dafb1: imul rcx, rax
    rcx = v11467;

    // 0x1414dafc2: imul rax, qword ptr [rbp - 0x120]
    rax = v4885;

    // 0x1414dafd2: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4976;

    // 0x1414dafea: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4898;

    // 0x1414daff1: imul rax, rdx
    rax = t167;

    // 0x1414dafff: add rdx, rcx
    rdx = t168;

    // 0x1414db002: add rdx, rsi
    rdx = t169;

    // 0x1414db005: add rax, rsi
    rax = t170;

    // 0x1414db008: imul r9, rdx
    r9 = t171;

    // 0x1414db00c: sub rax, r9
    rax = t172;

    // 0x1414db00f: add rax, rcx
    rax = t173;

    // 0x1414db012: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5934;

    // 0x1414db020: sub rdx, r9
    rdx = t174;

    // 0x1414db023: add rcx, r9
    rcx = t175;

    // 0x1414db02a: sub rdx, rax
    rdx = v11572;

    // 0x1414db02d: add rcx, rax
    rcx = v11580;

    // 0x1414db034: mov r14, r8
    r14 = v11267;

    // 0x1414db037: add rcx, rdx
    rcx = v11600;

    // 0x1414db042: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4924;

    // 0x1414db05a: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v4911;

    // 0x1414db07a: mov rax, qword ptr [rbp - 0x40]
    rax = v5596;

    // 0x1414db083: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6984;

    // 0x1414db093: mov edx, dword ptr [rbp - 0xe4]
    rdx = t176;

    // 0x1414db099: and dl, byte ptr [rbp - 0x90]
    rdx = t177;

    // 0x1414db09f: movzx edx, dl
    rdx = t178;

    // 0x1414db0a2: mov r9d, dword ptr [rbp - 0x98]
    r9 = t179;

    // 0x1414db0a9: and r9d, edx
    r9 = t180;

    // 0x1414db0ac: or r9d, eax
    r9 = t180;

    // 0x1414db0b3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9264;

    // 0x1414db0b9: or edx, r9d
    rdx = t180;

    // 0x1414db0bc: mov r9, qword ptr [rbp - 0x160]
    r9 = v9808;

    // 0x1414db0ca: mov rax, rdi
    rax = v11693;

    // 0x1414db0ea: or rdx, r11
    rdx = v11754;

    // 0x1414db0ed: or rdx, r13
    rdx = v11816;

    // 0x1414db0f0: or rdx, r9
    rdx = v11823;

    // 0x1414db0f3: or rdx, rax
    rdx = v11830;

    // 0x1414db0fa: mov rax, rdx
    rax = v11837;

    // 0x1414db100: add rdx, rsi
    rdx = v11844;

    // 0x1414db103: add rax, qword ptr [rbp - 0x1c0]
    rax = v5631;

    // 0x1414db12b: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v4937;

    // 0x1414db132: imul rax, rsi
    rax = t181;

    // 0x1414db140: mov rdx, rsi
    rdx = v11903;

    // 0x1414db143: imul rdx, rcx
    rdx = t182;

    // 0x1414db14a: imul rcx, rsi
    rcx = t183;

    // 0x1414db14e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7759;

    // 0x1414db155: add rsi, rdx
    rsi = v11913;

    // 0x1414db158: add rdx, qword ptr [rbp - 0x100]
    rdx = t184;

    // 0x1414db15f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5562;

    // 0x1414db163: imul rsi, rdi
    rsi = v11930;

    // 0x1414db167: add rax, rsi
    rax = t185;

    // 0x1414db16a: sub rcx, rsi
    rcx = t186;

    // 0x1414db16d: sub rdx, rsi
    rdx = t187;

    // 0x1414db170: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10333;

    // 0x1414db174: imul rsi, rcx
    rsi = t188;

    // 0x1414db178: add rax, rsi
    rax = t189;

    // 0x1414db17b: sub rdx, rsi
    rdx = t190;

    // 0x1414db17e: sub rcx, rsi
    rcx = t191;

    // 0x1414db181: mov r9, qword ptr [rbp - 0x58]
    r9 = v9661;

    // 0x1414db189: add rax, rdx
    rax = v11982;

    // 0x1414db18c: sub rcx, rdx
    rcx = v11998;

    // 0x1414db194: add rcx, rax
    rcx = v12012;

    // 0x1414db1a9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9111;

    // 0x1414db1bb: add rcx, rax
    rcx = v12059;

    // 0x1414db1c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v9504;

    // 0x1414db1cd: sub rax, rcx
    rax = v12055;

    // 0x1414db1da: add rdx, rax
    rdx = v12091;

    // 0x1414db1f2: add rax, qword ptr [rbp - 0x128]
    rax = v4682;

    // 0x1414db1f9: add rax, rcx
    rax = v12115;

    // 0x1414db20d: add rcx, rdx
    rcx = v12133;

    // 0x1414db222: imul rax, rdi
    rax = v12164;

    // 0x1414db230: imul rdx, rdi
    rdx = v12170;

    // 0x1414db241: imul rcx, qword ptr [rbp - 0x68]
    rcx = t192;

    // 0x1414db246: or r8, rsi
    r8 = v12053;

    // 0x1414db249: sub rdx, rcx
    rdx = t193;

    // 0x1414db256: add rsi, rdx
    rsi = t194;

    // 0x1414db25d: sub rdx, rsi
    rdx = v12197;

    // 0x1414db26a: add rdi, rdx
    rdi = t195;

    // 0x1414db271: sub rdx, rdi
    rdx = v12219;

    // 0x1414db27e: add r8, rdx
    r8 = t196;

    // 0x1414db285: sub rdx, r8
    rdx = v12241;

    // 0x1414db292: add r9, rdx
    r9 = t197;

    // 0x1414db2a0: add rax, rcx
    rax = t198;

    // 0x1414db2a3: add rax, rsi
    rax = v12293;

    // 0x1414db2a6: add rax, rdi
    rax = v12301;

    // 0x1414db2a9: add rax, r8
    rax = v12309;

    // 0x1414db2ac: add rax, r9
    rax = v12317;

    // 0x1414db2af: add rax, qword ptr [rbp - 0x10]
    rax = t199;

    // 0x1414db2bd: add rcx, rax
    rcx = t200;

    // 0x1414db2c7: pop rbp
    rbp = v4655;

    // 0x1403d42a7: mov rsp, r12
    rsp = v11344;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10611;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11370;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11329;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10980;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11004;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11095;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11273;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v4435;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11312;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11483;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11614;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12032;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v12377;

    // 0x14027c203: movzx edx, dl
    rdx = t201;

    // 0x14027c210: imul rdx, r9
    rdx = t202;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t203;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t204;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t205;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t206;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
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
    *(uint8_t*)0x7fff001fee77 = t214;
    *(uint8_t*)0x7fff001fee76 = t215;
    *(uint8_t*)0x7fff001fee75 = t216;
    *(uint8_t*)0x7fff001fee74 = t217;
    *(uint8_t*)0x7fff001fee73 = t218;
    *(uint8_t*)0x7fff001fee72 = t219;
    *(uint8_t*)0x7fff001fee71 = t220;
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
    *(uint8_t*)0x7fff001fee97 = t221;
    *(uint8_t*)0x7fff001fee96 = t222;
    *(uint8_t*)0x7fff001fee95 = t223;
    *(uint8_t*)0x7fff001fee94 = t224;
    *(uint8_t*)0x7fff001fee93 = t225;
    *(uint8_t*)0x7fff001fee92 = t226;
    *(uint8_t*)0x7fff001fee91 = t227;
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
    *(uint8_t*)0x7fff001feecf = t228;
    *(uint8_t*)0x7fff001feece = t229;
    *(uint8_t*)0x7fff001feecd = t230;
    *(uint8_t*)0x7fff001feecc = t231;
    *(uint8_t*)0x7fff001feecb = t232;
    *(uint8_t*)0x7fff001feeca = t233;
    *(uint8_t*)0x7fff001feec9 = t234;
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
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001fef2f = t242;
    *(uint8_t*)0x7fff001fef2e = t243;
    *(uint8_t*)0x7fff001fef2d = t244;
    *(uint8_t*)0x7fff001fef2c = t245;
    *(uint8_t*)0x7fff001fef2b = t246;
    *(uint8_t*)0x7fff001fef2a = t247;
    *(uint8_t*)0x7fff001fef29 = t248;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t249;
    *(uint8_t*)0x7fff001fef3e = t250;
    *(uint8_t*)0x7fff001fef3d = t251;
    *(uint8_t*)0x7fff001fef3c = t252;
    *(uint8_t*)0x7fff001fef3b = t253;
    *(uint8_t*)0x7fff001fef3a = t254;
    *(uint8_t*)0x7fff001fef39 = t255;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t256;
    *(uint8_t*)0x7fff001fef46 = t257;
    *(uint8_t*)0x7fff001fef45 = t258;
    *(uint8_t*)0x7fff001fef44 = t259;
    *(uint8_t*)0x7fff001fef43 = t260;
    *(uint8_t*)0x7fff001fef42 = t261;
    *(uint8_t*)0x7fff001fef41 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t270;
    *(uint8_t*)0x7fff001fef96 = t271;
    *(uint8_t*)0x7fff001fef95 = t272;
    *(uint8_t*)0x7fff001fef94 = t273;
    *(uint8_t*)0x7fff001fef93 = t274;
    *(uint8_t*)0x7fff001fef92 = t275;
    *(uint8_t*)0x7fff001fef91 = t276;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t277;
    *(uint8_t*)0x7fff001fef9e = t278;
    *(uint8_t*)0x7fff001fef9d = t279;
    *(uint8_t*)0x7fff001fef9c = t280;
    *(uint8_t*)0x7fff001fef9b = t281;
    *(uint8_t*)0x7fff001fef9a = t282;
    *(uint8_t*)0x7fff001fef99 = t283;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403eef0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141244978: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141244989: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423a7a83: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423a7aa3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x1423a7ab9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd517d536b3621d1d;

    // 0x1423a7acc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd517d536b3621d1e;

    // 0x1423a7bfc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x1423a7c19: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3199;

    // 0x1423a7c51: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1423a7c6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t291;
    *(uint8_t*)0x7fff001fedce = t292;
    *(uint8_t*)0x7fff001fedcd = t293;
    *(uint8_t*)0x7fff001fedcc = t294;
    *(uint8_t*)0x7fff001fedcb = t295;
    *(uint8_t*)0x7fff001fedca = t296;
    *(uint8_t*)0x7fff001fedc9 = t297;
    *(uint64_t*)0x7fff001fedc8 = v3297;

    // 0x1423a7c7f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2d = 0xaa;
    *(uint8_t*)0x7fff001fee2c = 0x2a;
    *(uint8_t*)0x7fff001fee2b = 0xb;
    *(uint8_t*)0x7fff001fee2a = 0xf6;
    *(uint8_t*)0x7fff001fee29 = 0x99;
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x1423a7c86: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3327;

    // 0x1423a7ca2: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v3357;

    // 0x1423a7cae: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t305;
    *(uint8_t*)0x7fff001fedd6 = t306;
    *(uint8_t*)0x7fff001fedd5 = t307;
    *(uint8_t*)0x7fff001fedd4 = t308;
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint64_t*)0x7fff001fedd0 = v3376;

    // 0x1423a7cb6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3395;

    // 0x1423a7cbf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t312;
    *(uint8_t*)0x7fff001fedf6 = t313;
    *(uint8_t*)0x7fff001fedf5 = t314;
    *(uint8_t*)0x7fff001fedf4 = t315;
    *(uint8_t*)0x7fff001fedf3 = t316;
    *(uint8_t*)0x7fff001fedf2 = t317;
    *(uint8_t*)0x7fff001fedf1 = t318;
    *(uint64_t*)0x7fff001fedf0 = v3408;

    // 0x1423a7cc8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3421;

    // 0x1423a7cdc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t319;
    *(uint8_t*)0x7fff001fee06 = t320;
    *(uint8_t*)0x7fff001fee05 = t321;
    *(uint8_t*)0x7fff001fee04 = t322;
    *(uint8_t*)0x7fff001fee03 = t323;
    *(uint8_t*)0x7fff001fee02 = t324;
    *(uint8_t*)0x7fff001fee01 = t325;
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x1423a7ce4: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fedc0 = v2902;

    // 0x1423a7df4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a7e7b: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fedb8 = v3906;

    // 0x1423a7f46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v4138;

    // 0x1423a7f6d: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v4212;

    // 0x1423a7faa: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v4276;

    // 0x1423a7fbd: mov qword ptr [r12 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v4309;

    // 0x1423a7fcc: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
    *(uint64_t*)0x7fff001fee90 = v4340;

    // 0x1423a8011: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v4416;

    // 0x1423a801d: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v4435;

    // 0x1423a803e: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
    *(uint64_t*)0x7fff001fef98 = v4464;

    // 0x1423a804e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v4487;

    // 0x1423a807b: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v4538;

    // 0x1414d99a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v4655;

    // 0x1414d99b2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xb0;
    *(uint8_t*)0x7fff001fed0e = 0xfc;
    *(uint8_t*)0x7fff001fed0d = 0xc3;
    *(uint8_t*)0x7fff001fed0c = 0x3a;
    *(uint8_t*)0x7fff001fed0b = 0x62;
    *(uint8_t*)0x7fff001fed0a = 0x4;
    *(uint8_t*)0x7fff001fed09 = 0x3;
    *(uint64_t*)0x7fff001fed08 = v4682;

    // 0x1414d99be: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t375;
    *(uint8_t*)0x7fff001fed86 = t376;
    *(uint8_t*)0x7fff001fed85 = t377;
    *(uint8_t*)0x7fff001fed84 = t378;
    *(uint8_t*)0x7fff001fed83 = t379;
    *(uint8_t*)0x7fff001fed82 = t380;
    *(uint8_t*)0x7fff001fed81 = t381;
    *(uint64_t*)0x7fff001fed80 = v4695;

    // 0x1414d99ca: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4708;

    // 0x1414d99d6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v4721;

    // 0x1414d99fc: cmp r10, rax
    *(bytes<0>*)<sym> = 0xec8e114fa39497e6;

    // 0x1414d9a30: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t389;
    *(uint8_t*)0x7fff001fed26 = t390;
    *(uint8_t*)0x7fff001fed25 = t391;
    *(uint8_t*)0x7fff001fed24 = t392;
    *(uint8_t*)0x7fff001fed23 = t393;
    *(uint8_t*)0x7fff001fed22 = t394;
    *(uint8_t*)0x7fff001fed21 = t395;
    *(uint64_t*)0x7fff001fed20 = v4796;

    // 0x1414d9a3e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4764;

    // 0x1414d9a65: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t396;
    *(uint8_t*)0x7fff001fec86 = t397;
    *(uint8_t*)0x7fff001fec85 = t398;
    *(uint8_t*)0x7fff001fec84 = t399;
    *(uint8_t*)0x7fff001fec83 = t400;
    *(uint8_t*)0x7fff001fec82 = t401;
    *(uint8_t*)0x7fff001fec81 = t402;
    *(uint64_t*)0x7fff001fec80 = v4859;

    // 0x1414d9a74: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4872;

    // 0x1414d9a83: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t403;
    *(uint8_t*)0x7fff001fed16 = t404;
    *(uint8_t*)0x7fff001fed15 = t405;
    *(uint8_t*)0x7fff001fed14 = t406;
    *(uint8_t*)0x7fff001fed13 = t407;
    *(uint8_t*)0x7fff001fed12 = t408;
    *(uint8_t*)0x7fff001fed11 = t409;
    *(uint64_t*)0x7fff001fed10 = v4885;

    // 0x1414d9a92: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t410;
    *(uint8_t*)0x7fff001fed46 = t411;
    *(uint8_t*)0x7fff001fed45 = t412;
    *(uint8_t*)0x7fff001fed44 = t413;
    *(uint8_t*)0x7fff001fed43 = t414;
    *(uint8_t*)0x7fff001fed42 = t415;
    *(uint8_t*)0x7fff001fed41 = t416;
    *(uint64_t*)0x7fff001fed40 = v4898;

    // 0x1414d9aa1: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4911;

    // 0x1414d9ab0: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4924;

    // 0x1414d9abf: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t417;
    *(uint8_t*)0x7fff001fec4e = t418;
    *(uint8_t*)0x7fff001fec4d = t419;
    *(uint8_t*)0x7fff001fec4c = t420;
    *(uint8_t*)0x7fff001fec4b = t421;
    *(uint8_t*)0x7fff001fec4a = t422;
    *(uint8_t*)0x7fff001fec49 = t423;
    *(uint64_t*)0x7fff001fec48 = v4937;

    // 0x1414d9add: mov dword ptr [rsi + rdx], eax
    *(uint8_t*)0x14032b9c3 = 0x0;
    *(uint8_t*)0x14032b9c2 = 0x0;
    *(uint8_t*)0x14032b9c1 = 0x0;
    *(uint8_t*)0x14032b9c0 = 0x0;
    *(uint32_t*)0x14032b9c0 = 0x0;

    // 0x1414d9ae3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v4857;

    // 0x1414d9aed: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xff;
    *(uint8_t*)0x7fff001fec66 = 0xff;
    *(uint8_t*)0x7fff001fec65 = 0x80;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xe0;
    *(uint8_t*)0x7fff001fec61 = 0x10;
    *(uint64_t*)0x7fff001fec60 = v4976;

    // 0x1414d9b01: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4997;

    // 0x1414d9b5a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5088;

    // 0x1414d9b8c: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x1414d9bdd: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0x80;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xe0;
    *(uint8_t*)0x7fff001feca9 = 0x1;
    *(uint64_t*)0x7fff001feca8 = v5025;

    // 0x1414d9be7: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t424;
    *(uint8_t*)0x7fff001fecb6 = t425;
    *(uint8_t*)0x7fff001fecb5 = t426;
    *(uint8_t*)0x7fff001fecb4 = t427;
    *(uint8_t*)0x7fff001fecb3 = t428;
    *(uint8_t*)0x7fff001fecb2 = t429;
    *(uint8_t*)0x7fff001fecb1 = t430;
    *(uint64_t*)0x7fff001fecb0 = v5260;

    // 0x1414d9bf1: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t431;
    *(uint8_t*)0x7fff001fec8e = t432;
    *(uint8_t*)0x7fff001fec8d = t433;
    *(uint8_t*)0x7fff001fec8c = t434;
    *(uint8_t*)0x7fff001fec8b = t435;
    *(uint8_t*)0x7fff001fec8a = t436;
    *(uint8_t*)0x7fff001fec89 = t437;
    *(uint64_t*)0x7fff001fec88 = v5279;

    // 0x1414d9c0d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5321;

    // 0x1414d9c21: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v5128;

    // 0x1414d9c47: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v5194;

    // 0x1414d9c5e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5430;

    // 0x1414d9ca7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d9cae: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v5534;

    // 0x1414d9cf3: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x3c;
    *(uint8_t*)0x7fff001fec96 = 0x19;
    *(uint8_t*)0x7fff001fec95 = 0x6a;
    *(uint8_t*)0x7fff001fec94 = 0xb6;
    *(uint8_t*)0x7fff001fec93 = 0xf9;
    *(uint8_t*)0x7fff001fec92 = 0xcb;
    *(uint8_t*)0x7fff001fec91 = 0x87;
    *(uint64_t*)0x7fff001fec90 = v5604;

    // 0x1414d9d09: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5631;

    // 0x1414d9d14: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5650;

    // 0x1414d9d29: movdqu xmmword ptr [rcx + rsi], xmm0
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

    // 0x1414d9d60: movdqu xmmword ptr [rcx + rsi], xmm0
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

    // 0x1414d9d93: movdqu xmmword ptr [rcx + rsi], xmm0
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

    // 0x1414d9dc6: movdqu xmmword ptr [rcx + rsi], xmm0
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

    // 0x1414d9dd8: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x4e;
    *(uint8_t*)0x7fff001feca6 = 0x43;
    *(uint8_t*)0x7fff001feca5 = 0x93;
    *(uint8_t*)0x7fff001feca4 = 0xd2;
    *(uint8_t*)0x7fff001feca3 = 0xe8;
    *(uint8_t*)0x7fff001feca2 = 0x5c;
    *(uint8_t*)0x7fff001feca1 = 0xcb;
    *(uint64_t*)0x7fff001feca0 = v5914;

    // 0x1414d9dec: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x8;
    *(uint64_t*)0x7fff001fec98 = v5934;

    // 0x1414d9dfa: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5562;

    // 0x1414d9e01: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5578;

    // 0x1414d9e0b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5596;

    // 0x1414d9e13: movdqu xmmword ptr [rsi + rcx], xmm0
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

    // 0x1414d9e46: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001ff883 = 0x0;
    *(uint8_t*)0x7fff001ff882 = 0x0;
    *(uint8_t*)0x7fff001ff881 = 0x0;
    *(uint8_t*)0x7fff001ff880 = 0x0;
    *(uint32_t*)0x7fff001ff880 = 0x0;

    // 0x1414d9e53: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67ea1d69c8b06b7d;

    // 0x1414d9e56: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414d9e66: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67ea1d69c8b06b7e;

    // 0x1414d9f88: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d9fb2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6485;

    // 0x1414d9fd1: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v6526;

    // 0x1414da055: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1414da065: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6610;

    // 0x1414da08e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6659;

    // 0x1414da0a4: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1414da0eb: mov dword ptr [rbp - 0xe8], ebx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1414da163: cmp sil, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414da16e: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414da1f9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xd0;
    *(uint8_t*)0x7fff001fed9e = 0x3b;
    *(uint8_t*)0x7fff001fed9d = 0x8b;
    *(uint8_t*)0x7fff001fed9c = 0x92;
    *(uint64_t*)0x7fff001fed98 = v7200;

    // 0x1414da204: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7219;

    // 0x1414da250: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fecf0 = v7300;

    // 0x1414da27a: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint64_t*)0x7fff001feda0 = v6924;

    // 0x1414da2bd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x10;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0x82;
    *(uint8_t*)0x7fff001fed34 = 0x71;
    *(uint8_t*)0x7fff001fed33 = 0xd1;
    *(uint8_t*)0x7fff001fed32 = 0x41;
    *(uint8_t*)0x7fff001fed31 = 0xd3;
    *(uint64_t*)0x7fff001fed30 = v7433;

    // 0x1414da2c4: mov qword ptr [rdi + r11], rcx
    *(uint64_t*)0x7fff001fecf0 = v7433;

    // 0x1414da302: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7399;

    // 0x1414da314: mov qword ptr [rdi + r11], rdx
    *(uint8_t*)0x7fff001fecf7 = t438;
    *(uint8_t*)0x7fff001fecf6 = t439;
    *(uint8_t*)0x7fff001fecf5 = t440;
    *(uint8_t*)0x7fff001fecf4 = t441;
    *(uint8_t*)0x7fff001fecf3 = t442;
    *(uint8_t*)0x7fff001fecf2 = t443;
    *(uint8_t*)0x7fff001fecf1 = t444;
    *(uint64_t*)0x7fff001fecf0 = v7541;

    // 0x1414da3ad: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x6e;
    *(uint8_t*)0x7fff001fecce = 0x7;
    *(uint8_t*)0x7fff001feccd = 0xe0;
    *(uint8_t*)0x7fff001feccc = 0x7a;
    *(uint8_t*)0x7fff001feccb = 0x6a;
    *(uint8_t*)0x7fff001fecca = 0x8;
    *(uint8_t*)0x7fff001fecc9 = 0x7c;
    *(uint64_t*)0x7fff001fecc8 = v7702;

    // 0x1414da3c1: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6984;

    // 0x1414da3dd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7759;

    // 0x1414da3e7: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint64_t*)0x7fff001ff21e = v7778;

    // 0x1414da429: movdqu xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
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

    // 0x1414da462: movdqu xmmword ptr [rax + rsi], xmm0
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

    // 0x1414da4e1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8060;

    // 0x1414da550: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v8201;

    // 0x1414da566: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8236;

    // 0x1414da5a5: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x5;
    *(uint8_t*)0x7fff001fee06 = 0xb9;
    *(uint8_t*)0x7fff001fee05 = 0x23;
    *(uint8_t*)0x7fff001fee04 = 0xcf;
    *(uint8_t*)0x7fff001fee03 = 0x2b;
    *(uint8_t*)0x7fff001fee02 = 0xb;
    *(uint8_t*)0x7fff001fee01 = 0x5b;
    *(uint64_t*)0x7fff001fee00 = v4734;

    // 0x1414da601: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v8413;

    // 0x1414da6ae: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8610;

    // 0x1414da6ba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8627;

    // 0x1414da6e9: cmp rax, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x1414da732: cmp r11, rax
    *(bytes<0>*)<sym> = t446;

    // 0x1414da738: mov eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1414da73a: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t447;

    // 0x1414da781: cmp r12, rax
    *(bytes<0>*)<sym> = t448;

    // 0x1414da787: mov r15d, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1414da78a: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t450;
    *(uint32_t*)0x7fff001fed4c = t449;

    // 0x1414da7b2: movdqu xmmword ptr [rbx + r9], xmm0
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

    // 0x1414da7d2: movzx eax, r11b
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x1414da7d6: and eax, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x1414da7d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t454;
    *(uint8_t*)0x7fff001fedce = t455;
    *(uint8_t*)0x7fff001fedcd = t456;
    *(uint8_t*)0x7fff001fedcc = t457;
    *(uint8_t*)0x7fff001fedcb = t458;
    *(uint8_t*)0x7fff001fedca = t459;
    *(uint8_t*)0x7fff001fedc9 = t460;
    *(uint64_t*)0x7fff001fedc8 = v8973;

    // 0x1414da84d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9111;

    // 0x1414da86f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe63cd085c2fe0679;

    // 0x1414da875: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414da8a5: movdqu xmmword ptr [r9 + rcx], xmm0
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

    // 0x1414da8c1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6310da2f045c9bff;

    // 0x1414da8ca: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9264;

    // 0x1414da8fe: mov dword ptr [r15 + rcx], r10d
    *(uint8_t*)0x7fff001fecf3 = 0xee;
    *(uint8_t*)0x7fff001fecf2 = 0x2d;
    *(uint8_t*)0x7fff001fecf1 = 0xf5;
    *(uint32_t*)0x7fff001fecf0 = 0xee2df51b;

    // 0x1414da90d: mov qword ptr [r13 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v9332;

    // 0x1414da930: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x938bb5fccf8cbcae;

    // 0x1414da939: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1414da968: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x26;
    *(uint8_t*)0x7fff001fedae = 0x19;
    *(uint8_t*)0x7fff001fedad = 0x92;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0x45;
    *(uint8_t*)0x7fff001fedaa = 0x9a;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v9456;

    // 0x1414da98a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9504;

    // 0x1414daa16: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9661;

    // 0x1414daa30: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x48;
    *(uint8_t*)0x7fff001fecde = 0x6f;
    *(uint8_t*)0x7fff001fecdd = 0x6;
    *(uint8_t*)0x7fff001fecdc = 0xde;
    *(uint8_t*)0x7fff001fecdb = 0x88;
    *(uint8_t*)0x7fff001fecda = 0xa;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9694;

    // 0x1414daa3c: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1414daa80: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x22;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xf5;
    *(uint8_t*)0x7fff001fece4 = 0x50;
    *(uint8_t*)0x7fff001fece3 = 0x69;
    *(uint8_t*)0x7fff001fece2 = 0xa9;
    *(uint8_t*)0x7fff001fece1 = 0xfb;
    *(uint64_t*)0x7fff001fece0 = v9790;

    // 0x1414daa8d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9808;

    // 0x1414daada: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x20;
    *(uint8_t*)0x7fff001fecee = 0x75;
    *(uint8_t*)0x7fff001feced = 0x2d;
    *(uint8_t*)0x7fff001fecec = 0x26;
    *(uint8_t*)0x7fff001feceb = 0x7a;
    *(uint8_t*)0x7fff001fecea = 0x21;
    *(uint8_t*)0x7fff001fece9 = 0xd7;
    *(uint64_t*)0x7fff001fece8 = v9906;

    // 0x1414daae6: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1414dab1b: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xeb;
    *(uint8_t*)0x7fff001fed96 = 0x72;
    *(uint8_t*)0x7fff001fed95 = 0x65;
    *(uint8_t*)0x7fff001fed94 = 0xd4;
    *(uint8_t*)0x7fff001fed93 = 0x3c;
    *(uint8_t*)0x7fff001fed92 = 0xb9;
    *(uint8_t*)0x7fff001fed91 = 0xf3;
    *(uint64_t*)0x7fff001fed90 = v9986;

    // 0x1414dab88: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10132;

    // 0x1414dabc3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10226;

    // 0x1414dabce: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v10248;

    // 0x1414dabdd: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10269;

    // 0x1414dabeb: mov eax, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x1414dabee: and eax, 0x1346c551
    *(bytes<0>*)<sym> = t469;

    // 0x1414dac19: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t470;
    *(uint8_t*)0x7fff001fedd6 = t471;
    *(uint8_t*)0x7fff001fedd5 = t472;
    *(uint8_t*)0x7fff001fedd4 = t473;
    *(uint8_t*)0x7fff001fedd3 = t458;
    *(uint8_t*)0x7fff001fedd2 = t459;
    *(uint8_t*)0x7fff001fedd1 = t460;
    *(uint64_t*)0x7fff001fedd0 = v10333;

    // 0x1414dac73: and ebx, 0xd8f8881
    *(bytes<0>*)<sym> = t474;

    // 0x1414dac79: cmp rdi, r8
    *(bytes<0>*)<sym> = t475;

    // 0x1414dac7c: adc r14d, 0
    *(bytes<0>*)<sym> = t476;

    // 0x1414dac83: cmp rdi, rsi
    *(bytes<0>*)<sym> = t477;

    // 0x1414dac86: sbb r14d, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1414dac89: add r14d, 0x6c7c440
    *(bytes<0>*)<sym> = t479;

    // 0x1414dacaf: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xfe;
    *(uint64_t*)0x7fff001fed88 = v10528;

    // 0x1414dad67: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v10767;

    // 0x1414dadf8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10941;

    // 0x1414daf5c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v11346;

    // 0x1414daf60: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v10611;

    // 0x1414daf6c: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
    *(uint64_t*)0x7fff001fee70 = v11370;

    // 0x1414daf71: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t508;
    *(uint8_t*)0x7fff001fee8e = t509;
    *(uint8_t*)0x7fff001fee8d = t510;
    *(uint8_t*)0x7fff001fee8c = t511;
    *(uint8_t*)0x7fff001fee8b = t512;
    *(uint8_t*)0x7fff001fee8a = t513;
    *(uint8_t*)0x7fff001fee89 = t514;
    *(uint64_t*)0x7fff001fee88 = v11329;

    // 0x1414daf76: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
    *(uint64_t*)0x7fff001fee90 = v10980;

    // 0x1414daf7b: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
    *(uint64_t*)0x7fff001feec8 = v11004;

    // 0x1414daf83: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v11095;

    // 0x1414daf8b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11273;

    // 0x1414daf93: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t536;
    *(uint8_t*)0x7fff001fef46 = t537;
    *(uint8_t*)0x7fff001fef45 = t538;
    *(uint8_t*)0x7fff001fef44 = t539;
    *(uint8_t*)0x7fff001fef43 = t540;
    *(uint8_t*)0x7fff001fef42 = t541;
    *(uint8_t*)0x7fff001fef41 = t542;
    *(uint64_t*)0x7fff001fef40 = v11312;

    // 0x1414dafca: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v11483;

    // 0x1414db03a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t550;
    *(uint8_t*)0x7fff001fef9e = t551;
    *(uint8_t*)0x7fff001fef9d = t552;
    *(uint8_t*)0x7fff001fef9c = t553;
    *(uint8_t*)0x7fff001fef9b = t554;
    *(uint8_t*)0x7fff001fef9a = t555;
    *(uint8_t*)0x7fff001fef99 = t556;
    *(uint64_t*)0x7fff001fef98 = v11614;

    // 0x1414db093: mov edx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t449;

    // 0x1414db09f: movzx edx, dl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x1414db0a2: mov r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t447;

    // 0x1414db0a9: and r9d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x1414db111: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11871;

    // 0x1414db119: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11863;

    // 0x1414db197: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v12032;

    // 0x1414db210: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12145;

    // 0x1403d42aa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403d42af;

    // 0x1403d42b7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403d42bb;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t569;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t570;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t571;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t572;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v12429;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v12461;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v12383;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t587;
    *(uint8_t*)0x7fff001fefd6 = t588;
    *(uint8_t*)0x7fff001fefd5 = t589;
    *(uint8_t*)0x7fff001fefd4 = t590;
    *(uint8_t*)0x7fff001fefd3 = t591;
    *(uint8_t*)0x7fff001fefd2 = t592;
    *(uint8_t*)0x7fff001fefd1 = t593;
    *(uint64_t*)0x7fff001fefd0 = v12463;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t594;
    *(uint8_t*)0x7fff001fefce = t595;
    *(uint8_t*)0x7fff001fefcd = t596;
    *(uint8_t*)0x7fff001fefcc = t597;
    *(uint8_t*)0x7fff001fefcb = t598;
    *(uint8_t*)0x7fff001fefca = t599;
    *(uint8_t*)0x7fff001fefc9 = t600;
    *(uint64_t*)0x7fff001fefc8 = v12377;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t601;
    *(uint8_t*)0x7fff001fefc6 = t602;
    *(uint8_t*)0x7fff001fefc5 = t603;
    *(uint8_t*)0x7fff001fefc4 = t604;
    *(uint8_t*)0x7fff001fefc3 = t605;
    *(uint8_t*)0x7fff001fefc2 = t606;
    *(uint8_t*)0x7fff001fefc1 = t607;
    *(uint64_t*)0x7fff001fefc0 = v12455;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t587;
    *(uint8_t*)0x7fff001fefbe = t588;
    *(uint8_t*)0x7fff001fefbd = t589;
    *(uint8_t*)0x7fff001fefbc = t590;
    *(uint8_t*)0x7fff001fefbb = t591;
    *(uint8_t*)0x7fff001fefba = t592;
    *(uint8_t*)0x7fff001fefb9 = t593;
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint128_t*)0x7fff001fefb0 = v12470;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t608;
    *(uint8_t*)0x7fff001fef86 = t609;
    *(uint8_t*)0x7fff001fef85 = t610;
    *(uint8_t*)0x7fff001fef84 = t611;
    *(uint8_t*)0x7fff001fef83 = t612;
    *(uint8_t*)0x7fff001fef82 = t613;
    *(uint8_t*)0x7fff001fef81 = t614;
    *(uint64_t*)0x7fff001fef80 = v12427;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
