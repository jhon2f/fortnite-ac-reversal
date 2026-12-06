# Devirtualized pseudocode — chain driver_14039851d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039851d` |
| seed | `0x98f478e34e35fa8e` |
| insns_emulated | `4801` |
| expected_insns | `1138` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5e642c864b9e42fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2159 |
| raw mem_writes | 7355 |
| stmts after lifting | 4846 |
| constant-only writes before fold | 3157 |
| constant-only writes after fold  | 3157 |
| byte-stores coalesced | 276 |
| stmts killed by DCE | 2518 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x5e642c864b9e3070
   rcx = 0x147c4fce02778f30
   rdx = 0x4126cc72e2550837
   r12 = 0xc9861530268ae440
   r13 = 0xde533e7153f92180
   rsp = 0x7fff001fef98
   rip = 0x5e642c864b9e42fe
```

## CSE common sub-expressions

```
    t1 = (v2838 - v2862)
    t2 = (v2864 + v2855)
    t3 = (v2880 + v2872)
    t4 = (v3336 - v3259)
    t5 = (v3259 + v3334)
    t6 = (v4477 - v4515)
    t7 = (v4527 + v4517)
    t8 = (v4295 - v4515)
    t9 = (v4527 + v4541)
   t10 = (v4549 - v4537)
   t11 = (v4508 + v4515)
   t12 = (v4565 + v4537)
   t13 = (v4775 + v4517)
   t14 = (v4775 + v4541)
   t15 = (v4766 + v4805)
   t16 = (v4517 + v4857)
   t17 = (v4857 + v4541)
   t18 = (v4848 + v4805)
   t19 = (v6890 ^ v6886)
   t20 = (v6892 * v6886)
   t21 = (v6903 >> 0x3c)
   t22 = (v6912 >> 0x20)
   t23 = (v6914 >> (zext<64>(extract<7:0>(v6905)) & 0x3f))
   t24 = (v6921 ^ v6899)
   t25 = (v6945 * v6886)
   t26 = (v6958 ^ v6956)
   t27 = (v6960 * v6956)
   t28 = (v6971 >> 0x3c)
   t29 = (v6980 >> 0x20)
   t30 = (v6982 >> (zext<64>(extract<7:0>(v6973)) & 0x3f))
   t31 = (v6989 ^ v6967)
   t32 = (v6996 * v6956)
   t33 = (v7003 ^ v6952)
   t34 = (v7014 ^ v7007)
   t35 = (v7025 ^ v7023)
   t36 = (v7027 * v7023)
   t37 = (v7038 >> 0x3c)
   t38 = (v7047 >> 0x20)
   t39 = (v7049 >> (zext<64>(extract<7:0>(v7040)) & 0x3f))
   t40 = (v7056 ^ v7034)
   t41 = (v7063 * v7023)
   t42 = (v7070 ^ v6952)
   t43 = (v7081 ^ v7074)
   t44 = (v6888 ^ v7090)
   t45 = (v7092 * v7090)
   t46 = (v7103 >> 0x3c)
   t47 = (v7112 >> 0x20)
   t48 = (v7114 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
   t49 = (v7083 | v7016)
   t50 = (v7121 ^ v7099)
   t51 = (v7135 * v7090)
   t52 = (v7142 ^ v6952)
   t53 = (v7153 ^ v7146)
   t54 = (v7155 | v7128)
   t55 = concat(extract<63:8>(v7128), ((v7167 == 0) ? 0x1 : 0x0))
   t56 = -(v7435)
   t57 = (v7449 - v7445)
   t58 = (v7435 + v7469)
   t59 = -(v7469)
   t60 = (v7684 - v7676)
   t61 = (v7705 + v7686)
   t62 = -(v8145)
   t63 = (v8163 - v8157)
   t64 = (v8145 + v8183)
   t65 = -(v8183)
   t66 = (v9795 - v9406)
   t67 = (v9788 + v9808)
   t68 = (v9877 + v9827)
   t69 = (v10114 * v10127)
   t70 = (v10144 + v10129)
   t71 = (v10165 + v10095)
   t72 = (v10313 + v10306)
   t73 = -(v10315)
   t74 = (v10323 + v9335)
   t75 = (v10331 + 0xfffffffffffffeb8)
   t76 = (v10347 + v10339)
   t77 = (v10306 + v9808)
   t78 = (v10835 + v10827)
   t79 = (v11052 + v9795)
   t80 = (v11054 + v11066)
   t81 = (v11302 >> 0x27)
   t82 = (v12694 * v12696)
   t83 = (v12704 * v12696)
   t84 = (v12719 + v10129)
   t85 = (v12756 - v12815)
   t86 = (v12827 + v12819)
   t87 = (v12740 + v12815)
   t88 = (v12837 + v12866)
   t89 = -(v12866)
   t90 = (v12933 & v11073)
   t91 = (v12948 - v12941)
   t92 = (v12991 - v12941)
   t93 = (v12998 - v12985)
   t94 = (v13014 + v13006)
   t95 = (v12941 + v12985)
   t96 = (v13024 + v13042)
   t97 = -(v13042)
   t98 = zext<?>(v13100)
   t99 = zext<?>(v13108)
  t100 = (v13169 * v13171)
  t101 = (v13171 * v13188)
  t102 = zext<?>(v13205)
  t103 = zext<?>(v13213)
  t104 = zext<?>(v13328)
  t105 = zext<?>(v13339)
  t106 = (v13355 << 0x1e)
  t107 = (v13214 | v13365)
  t108 = zext<?>(v13379)
  t109 = concat(0x0, zext<?>(v13507))
  t110 = zext<?>(v13574)
  t111 = (v13575 << 0x3c)
  t112 = (v13372 & v13584)
  t113 = (v13586 | v13577)
  t114 = (v13631 * v10420)
  t115 = (v13190 + v13593)
  t116 = (v13674 + v13658)
  t117 = zext<?>(v13810)
  t118 = zext<?>(v13813)
  t119 = zext<?>(v13838)
  t120 = (v13808 - v13839)
  t121 = (v13874 + v13839)
  t122 = (v13593 - v13931)
  t123 = -(v13931)
  t124 = (v14021 - v14014)
  t125 = (v14023 + v14031)
  t126 = -(v14057)
  t127 = (v14065 - v14014)
  t128 = (v14073 + v14031)
  t129 = (v14033 - v14057)
  t130 = (v14057 + v14014)
  t131 = (v14089 - v14105)
  t132 = (v14097 + v14105)
  t133 = (v14125 + v14117)
  t134 = (v14594 - v14596)
  t135 = (v14598 + v14587)
  t136 = (v14606 + v14622)
  t137 = (v14637 - v14596)
  t138 = (v14596 + v11179)
  t139 = (v14639 - v14657)
  t140 = (v14647 + v14657)
  t141 = (v15240 * v15360)
  t142 = (v15366 >> 0x20)
  t143 = (v15375 >> 0x3c)
  t144 = (v15368 >> (zext<64>(extract<7:0>(v15377)) & 0x3f))
  t145 = (v15384 ^ v15362)
  t146 = (v15393 * v15360)
  t147 = (v15400 ^ v15356)
  t148 = (v15411 * v15404)
  t149 = (v15417 ^ v15356)
  t150 = (v15419 ^ v15413)
  t151 = (v15433 * v15404)
  t152 = (v15439 ^ v15435)
  t153 = (v15391 * v15404)
  t154 = (v15452 - v15448)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v2838)
  t240 = extract<55:48>(v2838)
  t241 = extract<47:40>(v2838)
  t242 = extract<39:32>(v2838)
  t243 = extract<31:24>(v2838)
  t244 = extract<23:16>(v2838)
  t245 = extract<15:8>(v2838)
  t246 = extract<63:56>(v3485)
  t247 = extract<55:48>(v3485)
  t248 = extract<47:40>(v3485)
  t249 = extract<39:32>(v3485)
  t250 = extract<31:24>(v3485)
  t251 = extract<23:16>(v3485)
  t252 = extract<15:8>(v3485)
  t253 = extract<63:56>(v3498)
  t254 = extract<55:48>(v3498)
  t255 = extract<47:40>(v3498)
  t256 = extract<39:32>(v3498)
  t257 = extract<31:24>(v3498)
  t258 = extract<23:16>(v3498)
  t259 = extract<15:8>(v3498)
  t260 = extract<63:56>(v3513)
  t261 = extract<55:48>(v3513)
  t262 = extract<47:40>(v3513)
  t263 = extract<39:32>(v3513)
  t264 = extract<31:24>(v3513)
  t265 = extract<23:16>(v3513)
  t266 = extract<15:8>(v3513)
  t267 = extract<63:56>(v3526)
  t268 = extract<55:48>(v3526)
  t269 = extract<47:40>(v3526)
  t270 = extract<39:32>(v3526)
  t271 = extract<31:24>(v3526)
  t272 = extract<23:16>(v3526)
  t273 = extract<15:8>(v3526)
  t274 = extract<63:56>(v3539)
  t275 = extract<55:48>(v3539)
  t276 = extract<47:40>(v3539)
  t277 = extract<39:32>(v3539)
  t278 = extract<31:24>(v3539)
  t279 = extract<23:16>(v3539)
  t280 = extract<15:8>(v3539)
  t281 = extract<63:56>(v4585)
  t282 = extract<55:48>(v4585)
  t283 = extract<47:40>(v4585)
  t284 = extract<39:32>(v4585)
  t285 = extract<31:24>(v4585)
  t286 = extract<23:16>(v4585)
  t287 = extract<15:8>(v4585)
  t288 = extract<63:56>(v4827)
  t289 = extract<55:48>(v4827)
  t290 = extract<47:40>(v4827)
  t291 = extract<39:32>(v4827)
  t292 = extract<31:24>(v4827)
  t293 = extract<23:16>(v4827)
  t294 = extract<15:8>(v4827)
  t295 = extract<63:56>(v4915)
  t296 = extract<55:48>(v4915)
  t297 = extract<47:40>(v4915)
  t298 = extract<39:32>(v4915)
  t299 = extract<31:24>(v4915)
  t300 = extract<23:16>(v4915)
  t301 = extract<15:8>(v4915)
  t302 = extract<63:56>(v7537)
  t303 = extract<55:48>(v7537)
  t304 = extract<47:40>(v7537)
  t305 = extract<39:32>(v7537)
  t306 = extract<31:24>(v7537)
  t307 = extract<23:16>(v7537)
  t308 = extract<15:8>(v7537)
  t309 = extract<63:56>(v7777)
  t310 = extract<55:48>(v7777)
  t311 = extract<47:40>(v7777)
  t312 = extract<39:32>(v7777)
  t313 = extract<31:24>(v7777)
  t314 = extract<23:16>(v7777)
  t315 = extract<15:8>(v7777)
  t316 = extract<63:56>(v7869)
  t317 = extract<55:48>(v7869)
  t318 = extract<47:40>(v7869)
  t319 = extract<39:32>(v7869)
  t320 = extract<31:24>(v7869)
  t321 = extract<23:16>(v7869)
  t322 = extract<15:8>(v7869)
  t323 = extract<63:56>(v8211)
  t324 = extract<55:48>(v8211)
  t325 = extract<47:40>(v8211)
  t326 = extract<39:32>(v8211)
  t327 = extract<31:24>(v8211)
  t328 = extract<23:16>(v8211)
  t329 = extract<15:8>(v8211)
  t330 = extract<63:56>(v8518)
  t331 = extract<55:48>(v8518)
  t332 = extract<47:40>(v8518)
  t333 = extract<39:32>(v8518)
  t334 = extract<31:24>(v8518)
  t335 = extract<23:16>(v8518)
  t336 = extract<15:8>(v8518)
  t337 = extract<63:56>(v8524)
  t338 = extract<55:48>(v8524)
  t339 = extract<47:40>(v8524)
  t340 = extract<39:32>(v8524)
  t341 = extract<31:24>(v8524)
  t342 = extract<23:16>(v8524)
  t343 = extract<15:8>(v8524)
  t344 = extract<63:56>(v8530)
  t345 = extract<55:48>(v8530)
  t346 = extract<47:40>(v8530)
  t347 = extract<39:32>(v8530)
  t348 = extract<31:24>(v8530)
  t349 = extract<23:16>(v8530)
  t350 = extract<15:8>(v8530)
  t351 = extract<63:56>(v8538)
  t352 = extract<55:48>(v8538)
  t353 = extract<47:40>(v8538)
  t354 = extract<39:32>(v8538)
  t355 = extract<31:24>(v8538)
  t356 = extract<23:16>(v8538)
  t357 = extract<15:8>(v8538)
  t358 = extract<63:56>(v8568)
  t359 = extract<55:48>(v8568)
  t360 = extract<47:40>(v8568)
  t361 = extract<39:32>(v8568)
  t362 = extract<31:24>(v8568)
  t363 = extract<23:16>(v8568)
  t364 = extract<15:8>(v8568)
  t365 = extract<63:56>(v8548)
  t366 = extract<55:48>(v8548)
  t367 = extract<47:40>(v8548)
  t368 = extract<39:32>(v8548)
  t369 = extract<31:24>(v8548)
  t370 = extract<23:16>(v8548)
  t371 = extract<15:8>(v8548)
  t372 = extract<63:56>(v8552)
  t373 = extract<55:48>(v8552)
  t374 = extract<47:40>(v8552)
  t375 = extract<39:32>(v8552)
  t376 = extract<31:24>(v8552)
  t377 = extract<23:16>(v8552)
  t378 = extract<15:8>(v8552)
  t379 = extract<63:56>(v8554)
  t380 = extract<55:48>(v8554)
  t381 = extract<47:40>(v8554)
  t382 = extract<39:32>(v8554)
  t383 = extract<31:24>(v8554)
  t384 = extract<23:16>(v8554)
  t385 = extract<15:8>(v8554)
  t386 = extract<63:56>(v8560)
  t387 = extract<55:48>(v8560)
  t388 = extract<47:40>(v8560)
  t389 = extract<39:32>(v8560)
  t390 = extract<31:24>(v8560)
  t391 = extract<23:16>(v8560)
  t392 = extract<15:8>(v8560)
  t393 = extract<63:56>(v8956)
  t394 = extract<55:48>(v8956)
  t395 = extract<47:40>(v8956)
  t396 = extract<39:32>(v8956)
  t397 = extract<31:24>(v8956)
  t398 = extract<23:16>(v8956)
  t399 = extract<15:8>(v8956)
  t400 = extract<63:56>(v8570)
  t401 = extract<55:48>(v8570)
  t402 = extract<47:40>(v8570)
  t403 = extract<39:32>(v8570)
  t404 = extract<31:24>(v8570)
  t405 = extract<23:16>(v8570)
  t406 = extract<15:8>(v8570)
  t407 = extract<63:56>(v8574)
  t408 = extract<55:48>(v8574)
  t409 = extract<47:40>(v8574)
  t410 = extract<39:32>(v8574)
  t411 = extract<31:24>(v8574)
  t412 = extract<23:16>(v8574)
  t413 = extract<15:8>(v8574)
  t414 = extract<63:56>(v9795)
  t415 = extract<55:48>(v9795)
  t416 = extract<47:40>(v9795)
  t417 = extract<39:32>(v9795)
  t418 = extract<31:24>(v9795)
  t419 = extract<23:16>(v9795)
  t420 = extract<15:8>(v9795)
  t421 = extract<63:56>(v9808)
  t422 = extract<55:48>(v9808)
  t423 = extract<47:40>(v9808)
  t424 = extract<39:32>(v9808)
  t425 = extract<31:24>(v9808)
  t426 = extract<23:16>(v9808)
  t427 = extract<15:8>(v9808)
  t428 = extract<63:56>(v10114)
  t429 = extract<55:48>(v10114)
  t430 = extract<47:40>(v10114)
  t431 = extract<39:32>(v10114)
  t432 = extract<31:24>(v10114)
  t433 = extract<23:16>(v10114)
  t434 = extract<15:8>(v10114)
  t435 = extract<63:56>(v10129)
  t436 = extract<55:48>(v10129)
  t437 = extract<47:40>(v10129)
  t438 = extract<39:32>(v10129)
  t439 = extract<31:24>(v10129)
  t440 = extract<23:16>(v10129)
  t441 = extract<15:8>(v10129)
  t442 = extract<63:56>(v10146)
  t443 = extract<55:48>(v10146)
  t444 = extract<47:40>(v10146)
  t445 = extract<39:32>(v10146)
  t446 = extract<31:24>(v10146)
  t447 = extract<23:16>(v10146)
  t448 = extract<15:8>(v10146)
  t449 = extract<63:56>(v10167)
  t450 = extract<55:48>(v10167)
  t451 = extract<47:40>(v10167)
  t452 = extract<39:32>(v10167)
  t453 = extract<31:24>(v10167)
  t454 = extract<23:16>(v10167)
  t455 = extract<15:8>(v10167)
  t456 = extract<63:56>(v10381)
  t457 = extract<55:48>(v10381)
  t458 = extract<47:40>(v10381)
  t459 = extract<39:32>(v10381)
  t460 = extract<31:24>(v10381)
  t461 = extract<23:16>(v10381)
  t462 = extract<15:8>(v10381)
  t463 = extract<63:56>(v10420)
  t464 = extract<55:48>(v10420)
  t465 = extract<47:40>(v10420)
  t466 = extract<39:32>(v10420)
  t467 = extract<31:24>(v10420)
  t468 = extract<23:16>(v10420)
  t469 = extract<15:8>(v10420)
  t470 = extract<63:56>(v10433)
  t471 = extract<55:48>(v10433)
  t472 = extract<47:40>(v10433)
  t473 = extract<39:32>(v10433)
  t474 = extract<31:24>(v10433)
  t475 = extract<23:16>(v10433)
  t476 = extract<15:8>(v10433)
  t477 = extract<63:56>(v10446)
  t478 = extract<55:48>(v10446)
  t479 = extract<47:40>(v10446)
  t480 = extract<39:32>(v10446)
  t481 = extract<31:24>(v10446)
  t482 = extract<23:16>(v10446)
  t483 = extract<15:8>(v10446)
  t484 = extract<63:56>(v10459)
  t485 = extract<55:48>(v10459)
  t486 = extract<47:40>(v10459)
  t487 = extract<39:32>(v10459)
  t488 = extract<31:24>(v10459)
  t489 = extract<23:16>(v10459)
  t490 = extract<15:8>(v10459)
  t491 = extract<63:56>(v11073)
  t492 = extract<55:48>(v11073)
  t493 = extract<47:40>(v11073)
  t494 = extract<39:32>(v11073)
  t495 = extract<31:24>(v11073)
  t496 = extract<23:16>(v11073)
  t497 = extract<15:8>(v11073)
  t498 = extract<63:56>(v11304)
  t499 = extract<55:48>(v11304)
  t500 = extract<47:40>(v11304)
  t501 = extract<39:32>(v11304)
  t502 = extract<31:24>(v11304)
  t503 = extract<23:16>(v11304)
  t504 = extract<15:8>(v11304)
  t505 = extract<63:56>(v12901)
  t506 = extract<55:48>(v12901)
  t507 = extract<47:40>(v12901)
  t508 = extract<39:32>(v12901)
  t509 = extract<31:24>(v12901)
  t510 = extract<23:16>(v12901)
  t511 = extract<15:8>(v12901)
  t512 = extract<63:56>(v13066)
  t513 = extract<55:48>(v13066)
  t514 = extract<47:40>(v13066)
  t515 = extract<39:32>(v13066)
  t516 = extract<31:24>(v13066)
  t517 = extract<23:16>(v13066)
  t518 = extract<15:8>(v13066)
  t519 = (extract<31:0>(v13098) >> 0x9)
  t520 = (v13100 & 0xff8)
  t521 = extract<63:56>(v13173)
  t522 = extract<55:48>(v13173)
  t523 = extract<47:40>(v13173)
  t524 = extract<39:32>(v13173)
  t525 = extract<31:24>(v13173)
  t526 = extract<23:16>(v13173)
  t527 = extract<15:8>(v13173)
  t528 = (v13108 & 0x3fffffff)
  t529 = zext<?>(v13320)
  t530 = (v13328 & 0x3fffffff)
  t531 = extract<63:56>(v13527)
  t532 = extract<55:48>(v13527)
  t533 = extract<47:40>(v13527)
  t534 = extract<39:32>(v13527)
  t535 = extract<31:24>(v13527)
  t536 = extract<23:16>(v13527)
  t537 = extract<15:8>(v13527)
  t538 = zext<?>(v13507)
  t539 = zext<?>(v13573)
  t540 = extract<63:56>(v13678)
  t541 = extract<55:48>(v13678)
  t542 = extract<47:40>(v13678)
  t543 = extract<39:32>(v13678)
  t544 = extract<31:24>(v13678)
  t545 = extract<23:16>(v13678)
  t546 = extract<15:8>(v13678)
  t547 = extract<31:0>(v13808)
  t548 = (v13810 >> 0x1b)
  t549 = (v13813 & 0x25a9206a)
  t550 = extract<63:56>(v14149)
  t551 = extract<55:48>(v14149)
  t552 = extract<47:40>(v14149)
  t553 = extract<39:32>(v14149)
  t554 = extract<31:24>(v14149)
  t555 = extract<23:16>(v14149)
  t556 = extract<15:8>(v14149)
  t557 = extract<63:56>(v14486)
  t558 = extract<55:48>(v14486)
  t559 = extract<47:40>(v14486)
  t560 = extract<39:32>(v14486)
  t561 = extract<31:24>(v14486)
  t562 = extract<23:16>(v14486)
  t563 = extract<15:8>(v14486)
  t564 = extract<63:56>(v14499)
  t565 = extract<55:48>(v14499)
  t566 = extract<47:40>(v14499)
  t567 = extract<39:32>(v14499)
  t568 = extract<31:24>(v14499)
  t569 = extract<23:16>(v14499)
  t570 = extract<15:8>(v14499)
  t571 = extract<63:56>(v14512)
  t572 = extract<55:48>(v14512)
  t573 = extract<47:40>(v14512)
  t574 = extract<39:32>(v14512)
  t575 = extract<31:24>(v14512)
  t576 = extract<23:16>(v14512)
  t577 = extract<15:8>(v14512)
  t578 = extract<63:56>(v13878)
  t579 = extract<55:48>(v13878)
  t580 = extract<47:40>(v13878)
  t581 = extract<39:32>(v13878)
  t582 = extract<31:24>(v13878)
  t583 = extract<23:16>(v13878)
  t584 = extract<15:8>(v13878)
  t585 = extract<63:56>(v13993)
  t586 = extract<55:48>(v13993)
  t587 = extract<47:40>(v13993)
  t588 = extract<39:32>(v13993)
  t589 = extract<31:24>(v13993)
  t590 = extract<23:16>(v13993)
  t591 = extract<15:8>(v13993)
  t592 = extract<63:56>(v14139)
  t593 = extract<55:48>(v14139)
  t594 = extract<47:40>(v14139)
  t595 = extract<39:32>(v14139)
  t596 = extract<31:24>(v14139)
  t597 = extract<23:16>(v14139)
  t598 = extract<15:8>(v14139)
  t599 = extract<63:56>(v14683)
  t600 = extract<55:48>(v14683)
  t601 = extract<47:40>(v14683)
  t602 = extract<39:32>(v14683)
  t603 = extract<31:24>(v14683)
  t604 = extract<23:16>(v14683)
  t605 = extract<15:8>(v14683)
  t606 = extract<63:56>(v15220)
  t607 = extract<55:48>(v15220)
  t608 = extract<47:40>(v15220)
  t609 = extract<39:32>(v15220)
  t610 = extract<31:24>(v15220)
  t611 = extract<23:16>(v15220)
  t612 = extract<15:8>(v15220)
  t613 = extract<63:56>(v15196)
  t614 = extract<55:48>(v15196)
  t615 = extract<47:40>(v15196)
  t616 = extract<31:24>(v15196)
  t617 = extract<23:16>(v15196)
  t618 = extract<15:8>(v15196)
  t619 = extract<63:56>(v15218)
  t620 = extract<55:48>(v15218)
  t621 = extract<47:40>(v15218)
  t622 = extract<31:24>(v15218)
  t623 = extract<23:16>(v15218)
  t624 = extract<15:8>(v15218)
  t625 = extract<63:56>(v15204)
  t626 = extract<55:48>(v15204)
  t627 = extract<47:40>(v15204)
  t628 = extract<39:32>(v15204)
  t629 = extract<31:24>(v15204)
  t630 = extract<23:16>(v15204)
  t631 = extract<15:8>(v15204)
  t632 = extract<63:56>(v15236)
  t633 = extract<55:48>(v15236)
  t634 = extract<47:40>(v15236)
  t635 = extract<39:32>(v15236)
  t636 = extract<31:24>(v15236)
  t637 = extract<23:16>(v15236)
  t638 = extract<15:8>(v15236)
  t639 = extract<63:56>(v15234)
  t640 = extract<55:48>(v15234)
  t641 = extract<47:40>(v15234)
  t642 = extract<39:32>(v15234)
  t643 = extract<31:24>(v15234)
  t644 = extract<23:16>(v15234)
  t645 = extract<15:8>(v15234)
  t646 = extract<7:0>(v15454)
  t647 = (0x2 * extract<7:0>(v15454))
  t648 = (0x3 * extract<7:0>(v15454))
  t649 = (0x4 * extract<7:0>(v15454))
  t650 = (0x5 * extract<7:0>(v15454))
  t651 = (0x6 * extract<7:0>(v15454))
  t652 = (0x7 * extract<7:0>(v15454))
  t653 = (0x8 * extract<7:0>(v15454))
  t654 = (0x9 * extract<7:0>(v15454))
  t655 = (0xa * extract<7:0>(v15454))
  t656 = (0xb * extract<7:0>(v15454))
  t657 = (0xc * extract<7:0>(v15454))
  t658 = (0xd * extract<7:0>(v15454))
  t659 = (0xe * extract<7:0>(v15454))
  t660 = (0xf * extract<7:0>(v15454))
  t661 = (0x10 * extract<7:0>(v15454))
  t662 = (0x11 * extract<7:0>(v15454))
  t663 = (0x12 * extract<7:0>(v15454))
  t664 = (0x13 * extract<7:0>(v15454))
  t665 = (0x14 * extract<7:0>(v15454))
  t666 = (0x15 * extract<7:0>(v15454))
  t667 = (0x16 * extract<7:0>(v15454))
  t668 = (0x17 * extract<7:0>(v15454))
  t669 = (0x18 * extract<7:0>(v15454))
  t670 = (0x19 * extract<7:0>(v15454))
  t671 = (0x1a * extract<7:0>(v15454))
  t672 = (0x1b * extract<7:0>(v15454))
  t673 = (0x1c * extract<7:0>(v15454))
  t674 = (0x1d * extract<7:0>(v15454))
  t675 = (0x1e * extract<7:0>(v15454))
  t676 = (0x1f * extract<7:0>(v15454))
  t677 = (0x20 * extract<7:0>(v15454))
  t678 = (0x21 * extract<7:0>(v15454))
  t679 = (0x22 * extract<7:0>(v15454))
  t680 = (0x23 * extract<7:0>(v15454))
  t681 = (0x24 * extract<7:0>(v15454))
  t682 = (0x25 * extract<7:0>(v15454))
  t683 = (0x26 * extract<7:0>(v15454))
  t684 = (0x27 * extract<7:0>(v15454))
  t685 = (0x28 * extract<7:0>(v15454))
  t686 = (0x29 * extract<7:0>(v15454))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a593a5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e5766c: mov rbp, rsp
    rbp = v2803;

    // 0x141e57676: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141e57685: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e57694: mov r10, qword ptr [r12 + 0x1ac]
    r10 = v2764;

    // 0x141e576b0: sub rcx, r13
    rcx = t1;

    // 0x141e576b3: add rcx, rax
    rcx = t2;

    // 0x141e576c0: add rsi, rcx
    rsi = t3;

    // 0x141e576d0: mov rdi, rax
    rdi = v2890;

    // 0x141e576d3: mov r9, rax
    r9 = v2890;

    // 0x141e576d6: xor rdi, rdx
    rdi = v2892;

    // 0x141e576dd: mov rcx, rdi
    rcx = v2905;

    // 0x141e576e4: mov rax, rdi
    rax = v2905;

    // 0x141e576fb: mov r8, r9
    r8 = v2896;

    // 0x141e576fe: mov r11, r9
    r11 = v2896;

    // 0x141e57701: xor r8, rdi
    r8 = v2941;

    // 0x141e57708: mov rcx, r8
    rcx = v2954;

    // 0x141e5770f: mov r9, r8
    r9 = v2954;

    // 0x141e57727: mov r8, r9
    r8 = v2994;

    // 0x141e57746: mov rdi, r11
    rdi = v2945;

    // 0x141e57749: mov r14, r11
    r14 = v2945;

    // 0x141e57750: xor rdi, rax
    rdi = v3025;

    // 0x141e57757: mov rcx, rdi
    rcx = v3049;

    // 0x141e5775e: mov r9, rdi
    r9 = v3049;

    // 0x141e57772: mov r15, r8
    r15 = v3005;

    // 0x141e577a3: mov rdx, r14
    rdx = v3029;

    // 0x141e577a6: xor rdx, rax
    rdx = v3138;

    // 0x141e577ad: mov rcx, rdx
    rcx = v3149;

    // 0x141e577b4: mov rdi, rdx
    rdi = v3149;

    // 0x141e577da: mov rdx, rcx
    rdx = v3213;

    // 0x141e577fb: imul rsi, rcx
    rsi = v2882;

    // 0x141e57847: mov r9, r13
    r9 = v2862;

    // 0x141e5784d: sub rax, rsi
    rax = t4;

    // 0x141e5788c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141e5789b: mov rcx, r13
    rcx = v2862;

    // 0x141e578a1: mov r13, rcx
    r13 = v3443;

    // 0x141e578b1: or r11, rbx
    r11 = v3016;

    // 0x141e578b4: lea rcx, [rsi + r9]
    rcx = t5;

    // 0x141e578b8: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141e578c3: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e578cf: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141e578e0: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141e578ec: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e578fb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e57916: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v2736;

    // 0x141e57922: mov rsi, qword ptr [r12 + 0x1a4]
    rsi = v2749;

    // 0x141e579f0: mov rdi, rax
    rdi = v3899;

    // 0x141e579fa: mov rcx, rdi
    rcx = v3912;

    // 0x141e57a01: mov rsi, rdi
    rsi = v3912;

    // 0x141e57a22: mov rdi, rax
    rdi = v3899;

    // 0x141e57a2c: mov rcx, rdi
    rcx = v3972;

    // 0x141e57a33: mov r15, rdi
    r15 = v3972;

    // 0x141e57a5e: mov rdi, rax
    rdi = v3899;

    // 0x141e57a68: mov rcx, rdi
    rcx = v4039;

    // 0x141e57a6f: mov r9, rdi
    r9 = v4039;

    // 0x141e57aa1: mov rcx, rax
    rcx = v4104;

    // 0x141e57aa8: mov r9, rax
    r9 = v4104;

    // 0x141e57b0e: imul rax, rcx
    rax = v4287;

    // 0x141e57b12: mov r9, rcx
    r9 = v4274;

    // 0x141e57b1c: mov rbx, r14
    rbx = v4295;

    // 0x141e57b1f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3428;

    // 0x141e57b2f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3410;

    // 0x141e57b39: mov r12, qword ptr [rbp - 0x70]
    r12 = v3391;

    // 0x141e57b41: add rsi, r8
    rsi = v4335;

    // 0x141e57b52: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2851;

    // 0x141e57b6d: imul rdx, r9
    rdx = v4389;

    // 0x141e57b71: mov r13, r9
    r13 = v4293;

    // 0x141e57b88: add rsi, rax
    rsi = v4432;

    // 0x141e57b9c: mov r15, qword ptr [rbp - 0x48]
    r15 = v3372;

    // 0x141e57baa: mov r8, rax
    r8 = v4475;

    // 0x141e57bc4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2838;

    // 0x141e57bcb: sub r8, rsi
    r8 = t6;

    // 0x141e57bdb: lea rdx, [rax + r8]
    rdx = t7;

    // 0x141e57bdf: imul rdx, r13
    rdx = v4535;

    // 0x141e57be3: sub r14, rsi
    r14 = t8;

    // 0x141e57be6: add rax, r14
    rax = t9;

    // 0x141e57be9: sub rax, rdx
    rax = t10;

    // 0x141e57bec: add r10, rsi
    r10 = t11;

    // 0x141e57bef: add r10, rdx
    r10 = t12;

    // 0x141e57bf6: add r10, rax
    r10 = v4573;

    // 0x141e57c17: mov rsi, rcx
    rsi = v4370;

    // 0x141e57c4b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3451;

    // 0x141e57c5c: mov r10, qword ptr [rbp - 0x50]
    r10 = v3241;

    // 0x141e57c67: sub rax, rdx
    rax = v4683;

    // 0x141e57c6d: mov r11, rdi
    r11 = v4299;

    // 0x141e57c70: add r15, rdx
    r15 = v4721;

    // 0x141e57c77: add r15, rax
    r15 = v4731;

    // 0x141e57c88: mov rdx, rsi
    rdx = v4616;

    // 0x141e57c9b: lea rcx, [rax + r8]
    rcx = t13;

    // 0x141e57ca3: add rax, r14
    rax = t14;

    // 0x141e57ca6: sub rax, rcx
    rax = v4789;

    // 0x141e57ca9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2838;

    // 0x141e57cb0: add rdi, rsi
    rdi = t15;

    // 0x141e57cb3: add rdi, rcx
    rdi = v4807;

    // 0x141e57cba: add rdi, rax
    rdi = v4815;

    // 0x141e57cde: add r8, rax
    r8 = t16;

    // 0x141e57ce1: add rax, r14
    rax = t17;

    // 0x141e57ce8: sub rax, r8
    rax = v4873;

    // 0x141e57ceb: add rcx, rsi
    rcx = t18;

    // 0x141e57cee: add rcx, r8
    rcx = v4893;

    // 0x141e57cf1: mov rsi, r12
    rsi = v4343;

    // 0x141e57cf8: add rcx, rax
    rcx = v4901;

    // 0x141e57d02: mov rax, qword ptr [rbp - 0x28]
    rax = v4479;

    // 0x141e57d06: mov r12, qword ptr [rbp - 0x18]
    r12 = v4293;

    // 0x141e57d0a: imul r12, rax
    r12 = v4934;

    // 0x141e57d12: mov rcx, r9
    rcx = v4498;

    // 0x141e57d23: sub r9, rax
    r9 = v4498;

    // 0x141e57d38: add rax, r13
    rax = v4606;

    // 0x141e57d4c: mov r12, rdx
    r12 = v4764;

    // 0x141e57d4f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3565;

    // 0x141e57d53: mov rdx, r13
    rdx = v5043;

    // 0x141e57d68: mov rdi, rdx
    rdi = v5054;

    // 0x141e57d72: mov rcx, rdi
    rcx = v5073;

    // 0x141e57d79: mov r8, rdi
    r8 = v5073;

    // 0x141e57da1: mov r14, r8
    r14 = v5138;

    // 0x141e57dae: mov rsi, rdx
    rsi = v5054;

    // 0x141e57db8: mov rcx, rsi
    rcx = v5155;

    // 0x141e57dbf: mov rdi, rsi
    rdi = v5155;

    // 0x141e57dd3: mov r9, rdx
    r9 = v5054;

    // 0x141e57ddd: mov rcx, r9
    rcx = v5195;

    // 0x141e57de4: mov r10, r9
    r10 = v5195;

    // 0x141e57e16: mov r8, rdx
    r8 = v5054;

    // 0x141e57e20: mov rcx, r8
    rcx = v5273;

    // 0x141e57e27: mov r9, r8
    r9 = v5273;

    // 0x141e57e4b: mov r11, r12
    r11 = v5041;

    // 0x141e57e84: mov rcx, rdx
    rcx = v5405;

    // 0x141e57e8b: mov r9, rdx
    r9 = v5405;

    // 0x141e57eb7: mov r14, rcx
    r14 = v5466;

    // 0x141e57ebe: mov r15, qword ptr [rbp - 0x138]
    r15 = v3578;

    // 0x141e57ec5: mov r12, r13
    r12 = v5043;

    // 0x141e57ed7: mov rdi, r12
    rdi = v5490;

    // 0x141e57ee1: mov rcx, rdi
    rcx = v5508;

    // 0x141e57ee8: mov rdx, rdi
    rdx = v5508;

    // 0x141e57efc: mov r9, r12
    r9 = v5490;

    // 0x141e57f06: mov rcx, r9
    rcx = v5548;

    // 0x141e57f0d: mov r10, r9
    r10 = v5548;

    // 0x141e57f3f: mov r8, r12
    r8 = v5490;

    // 0x141e57f49: mov rcx, r8
    rcx = v5626;

    // 0x141e57f50: mov r9, r8
    r9 = v5626;

    // 0x141e57f57: shr r9, cl
    r9 = v5641;

    // 0x141e57f88: mov r8, r12
    r8 = v5490;

    // 0x141e57f92: mov rcx, r8
    rcx = v5713;

    // 0x141e57f99: mov r9, r8
    r9 = v5713;

    // 0x141e57fa0: shr r9, cl
    r9 = v5728;

    // 0x141e57fc4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4349;

    // 0x141e57fd6: mov rdi, rcx
    rdi = v5780;

    // 0x141e57fea: mov r8, r12
    r8 = v5490;

    // 0x141e57ff4: mov rcx, r8
    rcx = v5811;

    // 0x141e57ffb: mov r10, r8
    r10 = v5811;

    // 0x141e58013: mov rcx, r10
    rcx = v5851;

    // 0x141e58016: sub rcx, rax
    rcx = v5869;

    // 0x141e5802a: add r10, rax
    r10 = v5682;

    // 0x141e58037: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2945;

    // 0x141e5803b: xor rsi, rax
    rsi = v5901;

    // 0x141e58042: mov rcx, rsi
    rcx = v5912;

    // 0x141e58049: mov rdx, rsi
    rdx = v5912;

    // 0x141e58064: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3296;

    // 0x141e58078: sub rcx, r10
    rcx = v5981;

    // 0x141e5807b: imul rcx, rax
    rcx = v5983;

    // 0x141e5807f: sub rdx, r10
    rdx = v5952;

    // 0x141e58085: mov r12, rcx
    r12 = v5991;

    // 0x141e580a6: mov rsi, r9
    rsi = v5774;

    // 0x141e580a9: xor rsi, rdx
    rsi = v6034;

    // 0x141e580b0: mov rcx, rsi
    rcx = v6045;

    // 0x141e580b7: mov rax, rsi
    rax = v6045;

    // 0x141e580ce: mov r8, r9
    r8 = v5774;

    // 0x141e580d1: mov r14, r9
    r14 = v5774;

    // 0x141e580d4: xor r8, rsi
    r8 = v6081;

    // 0x141e580db: mov rcx, r8
    rcx = v6094;

    // 0x141e580e2: mov r9, r8
    r9 = v6094;

    // 0x141e5811a: mov r8, r14
    r8 = v6085;

    // 0x141e58121: xor r8, rsi
    r8 = v6174;

    // 0x141e58128: mov rcx, r8
    rcx = v6196;

    // 0x141e5812f: mov r9, r8
    r9 = v6196;

    // 0x141e5815a: mov r9, r14
    r9 = v6085;

    // 0x141e5815d: xor r9, r8
    r9 = v6252;

    // 0x141e58164: mov rcx, r9
    rcx = v6263;

    // 0x141e5816b: mov r14, r9
    r14 = v6263;

    // 0x141e5819e: mov rcx, rdi
    rcx = v5961;

    // 0x141e581c5: lea rcx, [r12 + r10]
    rcx = v6011;

    // 0x141e581c9: add rcx, rbx
    rcx = v6420;

    // 0x141e581e4: add rcx, r12
    rcx = v6422;

    // 0x141e581f4: mov r9, rax
    r9 = v6467;

    // 0x141e58201: mov r14, r15
    r14 = v5486;

    // 0x141e5820b: mov rcx, r14
    rcx = v6488;

    // 0x141e58212: mov rdx, r14
    rdx = v6488;

    // 0x141e58226: mov rsi, r15
    rsi = v5486;

    // 0x141e58230: mov rcx, rsi
    rcx = v6528;

    // 0x141e58237: mov rdi, rsi
    rdi = v6528;

    // 0x141e5823e: shr rdi, cl
    rdi = v6543;

    // 0x141e5824f: mov rax, qword ptr [rbp - 0x20]
    rax = v3552;

    // 0x141e58285: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4444;

    // 0x141e582a1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4585;

    // 0x141e582c0: mov rsi, r15
    rsi = v5486;

    // 0x141e582ca: mov rcx, rsi
    rcx = v6687;

    // 0x141e582d1: mov r8, rsi
    r8 = v6687;

    // 0x141e582db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4635;

    // 0x141e582df: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4956;

    // 0x141e582e6: mov r9, qword ptr [rbp - 0x18]
    r9 = v4994;

    // 0x141e58313: mov rsi, r15
    rsi = v5486;

    // 0x141e5831d: mov rcx, rsi
    rcx = v6776;

    // 0x141e58324: mov r8, rsi
    r8 = v6776;

    // 0x141e58338: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4743;

    // 0x141e58367: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4827;

    // 0x141e5837c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4915;

    // 0x141e5839f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3513;

    // 0x141e583a6: mov rsi, r9
    rsi = v6888;

    // 0x141e583a9: xor rsi, rax
    rsi = t19;

    // 0x141e583ac: imul rsi, rax
    rsi = t20;

    // 0x141e583b0: mov rcx, rsi
    rcx = v6899;

    // 0x141e583b3: shr rcx, 0x3c
    rcx = t21;

    // 0x141e583b7: mov r11, rsi
    r11 = v6899;

    // 0x141e583ba: shr r11, 0x20
    r11 = t22;

    // 0x141e583be: shr r11, cl
    r11 = t23;

    // 0x141e583c1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4979;

    // 0x141e583c8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5013;

    // 0x141e583cc: mov r8, qword ptr [rbp - 0x118]
    r8 = v5112;

    // 0x141e583d7: xor r11, rsi
    r11 = t24;

    // 0x141e583da: imul r11, rax
    r11 = t25;

    // 0x141e583e8: mov r14, r9
    r14 = v6888;

    // 0x141e583eb: xor r14, rax
    r14 = t26;

    // 0x141e583ee: imul r14, rax
    r14 = t27;

    // 0x141e583f2: mov rcx, r14
    rcx = v6967;

    // 0x141e583f5: shr rcx, 0x3c
    rcx = t28;

    // 0x141e583f9: mov rsi, r14
    rsi = v6967;

    // 0x141e583fc: shr rsi, 0x20
    rsi = t29;

    // 0x141e58400: shr rsi, cl
    rsi = t30;

    // 0x141e58403: xor rsi, r14
    rsi = t31;

    // 0x141e58406: imul rsi, rax
    rsi = t32;

    // 0x141e5840a: xor rsi, r11
    rsi = t33;

    // 0x141e58417: xor r14, rsi
    r14 = t34;

    // 0x141e58424: mov rax, r9
    rax = v6888;

    // 0x141e58427: xor rax, rdx
    rax = t35;

    // 0x141e5842a: imul rax, rdx
    rax = t36;

    // 0x141e5842e: mov rcx, rax
    rcx = v7034;

    // 0x141e58431: shr rcx, 0x3c
    rcx = t37;

    // 0x141e58435: mov rsi, rax
    rsi = v7034;

    // 0x141e58438: shr rsi, 0x20
    rsi = t38;

    // 0x141e5843c: shr rsi, cl
    rsi = t39;

    // 0x141e5843f: xor rsi, rax
    rsi = t40;

    // 0x141e58442: imul rsi, rdx
    rsi = t41;

    // 0x141e58446: xor rsi, r11
    rsi = t42;

    // 0x141e58453: xor rax, rsi
    rax = t43;

    // 0x141e58460: xor r9, r8
    r9 = t44;

    // 0x141e58463: imul r9, r8
    r9 = t45;

    // 0x141e58467: mov rcx, r9
    rcx = v7099;

    // 0x141e5846a: shr rcx, 0x3c
    rcx = t46;

    // 0x141e5846e: mov rsi, r9
    rsi = v7099;

    // 0x141e58471: shr rsi, 0x20
    rsi = t47;

    // 0x141e58475: shr rsi, cl
    rsi = t48;

    // 0x141e58478: or rax, r14
    rax = t49;

    // 0x141e5847b: xor rsi, r9
    rsi = t50;

    // 0x141e5847e: imul rsi, r8
    rsi = t51;

    // 0x141e58482: xor rsi, r11
    rsi = t52;

    // 0x141e5848f: xor rcx, rsi
    rcx = t53;

    // 0x141e58492: or rcx, rax
    rcx = t54;

    // 0x141e58495: setne al
    rax = t55;

    // 0x141e584a3: mov r11, qword ptr [rbp - 0x18]
    r11 = v6873;

    // 0x141e584b4: mov rdx, r15
    rdx = v5486;

    // 0x141e584be: mov rcx, rdx
    rcx = v7214;

    // 0x141e584c5: mov rsi, rdx
    rsi = v7214;

    // 0x141e584e0: mov rax, rsi
    rax = v7254;

    // 0x141e584e3: sub rax, r10
    rax = v7272;

    // 0x141e584e6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5991;

    // 0x141e584f0: sub rax, r12
    rax = v7284;

    // 0x141e584f3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6608;

    // 0x141e584fa: sub rax, r8
    rax = v7292;

    // 0x141e584fd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6394;

    // 0x141e58501: sub rax, rdi
    rax = v7302;

    // 0x141e58511: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3472;

    // 0x141e58518: add r10, rsi
    r10 = v7330;

    // 0x141e5851e: add r10, r12
    r10 = v7340;

    // 0x141e58521: add r10, rdi
    r10 = v7348;

    // 0x141e58524: add r10, r8
    r10 = v7356;

    // 0x141e58538: add rax, rcx
    rax = v7374;

    // 0x141e5853b: mov r8, rax
    r8 = v7386;

    // 0x141e58542: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2851;

    // 0x141e58552: mov rax, qword ptr [rbp - 0x30]
    rax = v6085;

    // 0x141e58559: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3485;

    // 0x141e58560: sub r13, rcx
    r13 = t56;

    // 0x141e58563: imul r13, qword ptr [rbp - 0x40]
    r13 = v7437;

    // 0x141e58568: sub rax, rcx
    rax = t56;

    // 0x141e5856b: sub rax, r13
    rax = t57;

    // 0x141e58573: add rax, r13
    rax = v7445;

    // 0x141e58576: add rcx, rax
    rcx = t58;

    // 0x141e58579: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6440;

    // 0x141e5857d: or rdx, qword ptr [rbp - 0x20]
    rdx = v6595;

    // 0x141e58581: mov r9, r11
    r9 = v7196;

    // 0x141e58588: or r9, rdx
    r9 = v7487;

    // 0x141e5858f: neg rax
    rax = t59;

    // 0x141e58596: add rax, rcx
    rax = v7477;

    // 0x141e58599: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x141e585a8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3498;

    // 0x141e585af: mov r12, qword ptr [rbp - 0x88]
    r12 = v6661;

    // 0x141e585b6: sub rcx, r12
    rcx = v7569;

    // 0x141e585c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6161;

    // 0x141e585d0: mov rax, qword ptr [rbp - 0x48]
    rax = v5352;

    // 0x141e585d4: mov r8, qword ptr [rbp - 0x70]
    r8 = v5851;

    // 0x141e585e8: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5780;

    // 0x141e585fa: add rax, r9
    rax = v7618;

    // 0x141e58607: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2838;

    // 0x141e5860e: sub rsi, rax
    rsi = t60;

    // 0x141e5862b: add r9, rsi
    r9 = t61;

    // 0x141e58638: or rdx, qword ptr [rbp - 0xe8]
    rdx = v3213;

    // 0x141e58643: or rdx, r14
    rdx = v7741;

    // 0x141e58646: or rdx, r11
    rdx = v7196;

    // 0x141e58649: or rdx, qword ptr [rbp - 0xe0]
    rdx = v4254;

    // 0x141e58650: or rdx, rdi
    rdx = v7757;

    // 0x141e58653: mov rax, rcx
    rax = v7573;

    // 0x141e58656: imul rax, rdx
    rax = v7771;

    // 0x141e5865a: add rax, r12
    rax = v7773;

    // 0x141e5866b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6085;

    // 0x141e58687: or rax, rcx
    rax = v7841;

    // 0x141e5868a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3526;

    // 0x141e58691: sub rcx, rax
    rcx = v7855;

    // 0x141e58694: imul rcx, rdx
    rcx = v7857;

    // 0x141e58698: add rcx, rax
    rcx = v7865;

    // 0x141e586af: mov rax, qword ptr [rbp - 0x158]
    rax = v2825;

    // 0x141e586df: lea r13, [rdx + rax]
    r13 = v7923;

    // 0x141e586e7: sub rdx, r13
    rdx = v7919;

    // 0x141e586f4: add r12, rdx
    r12 = v7939;

    // 0x141e586f7: mov r15, qword ptr [rbp - 0x40]
    r15 = v5963;

    // 0x141e586fb: imul r12, r15
    r12 = v7941;

    // 0x141e5870f: mov r11, qword ptr [rbp - 0x60]
    r11 = v6376;

    // 0x141e58717: sub rdx, rdi
    rdx = v7955;

    // 0x141e58727: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6440;

    // 0x141e5872f: or rbx, qword ptr [rbp - 0xe8]
    rbx = v3213;

    // 0x141e58736: or rbx, r14
    rbx = v7741;

    // 0x141e58739: or rbx, qword ptr [rbp - 0xe0]
    rbx = v4254;

    // 0x141e58740: or rbx, qword ptr [rbp - 0x10]
    rbx = v8017;

    // 0x141e58751: imul rbx, rcx
    rbx = v7909;

    // 0x141e5876e: mov r14, qword ptr [rbp - 0x20]
    r14 = v6595;

    // 0x141e58776: sub rcx, rax
    rcx = v8070;

    // 0x141e58779: add rbx, rax
    rbx = v8078;

    // 0x141e58789: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7196;

    // 0x141e58791: add rax, rcx
    rax = v8120;

    // 0x141e58794: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x141e587a2: mov rax, qword ptr [rbp - 0x150]
    rax = v3539;

    // 0x141e587a9: mov r8, qword ptr [rbp - 0x90]
    r8 = v6860;

    // 0x141e587b0: sub r8, rax
    r8 = t62;

    // 0x141e587b3: imul r8, r15
    r8 = v8149;

    // 0x141e587b7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6644;

    // 0x141e587be: sub rcx, rax
    rcx = t62;

    // 0x141e587c1: sub rcx, r8
    rcx = t63;

    // 0x141e587c8: add rcx, r8
    rcx = v8157;

    // 0x141e587cb: add rax, rcx
    rax = t64;

    // 0x141e587ce: neg rcx
    rcx = t65;

    // 0x141e587d6: add rcx, rax
    rcx = v8191;

    // 0x141e587e0: mov rax, qword ptr [rbp - 0xa0]
    rax = v7254;

    // 0x141e587ee: sub rax, r9
    rax = v8232;

    // 0x141e587f1: mov rcx, rax
    rcx = v8240;

    // 0x141e58801: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3472;

    // 0x141e58808: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5352;

    // 0x141e5880f: add rcx, qword ptr [rbp - 0xb0]
    rcx = v8264;

    // 0x141e58816: add rcx, r9
    rcx = v8272;

    // 0x141e58819: mov r9, rcx
    r9 = v8280;

    // 0x141e5882d: add rcx, rax
    rcx = v8292;

    // 0x141e58837: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3428;

    // 0x141e58855: add rax, rcx
    rax = v8335;

    // 0x141e5886e: sub rdx, rsi
    rdx = v7979;

    // 0x141e58882: sub rdx, rcx
    rdx = v8372;

    // 0x141e58896: add rax, r9
    rax = v8323;

    // 0x141e58899: add rax, r13
    rax = v8416;

    // 0x141e5889f: add rax, rdi
    rax = v8432;

    // 0x141e588a2: add rax, rsi
    rax = v8440;

    // 0x141e588a5: add rax, rcx
    rax = v8448;

    // 0x141e588a8: add rax, rdx
    rax = v8456;

    // 0x141e588bc: mov r12, r10
    r12 = v8132;

    // 0x141e588c6: pop rbp
    rbp = v2057;

    // 0x14049158a: mov rsp, r12
    rsp = v8490;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7537;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7777;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7869;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8124;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8211;

    // 0x14038d0ae: pop rax
    rax = v8604;

    // 0x14038d0c9: pop rax
    rax = v8834;

    // 0x14038d18b: pop rbx
    rbx = v8568;

    // 0x14038d18c: pop rax
    rax = v8881;

    // 0x142945e0f: mov rax, qword ptr [r12]
    rax = v9230;

    // 0x141846c9d: mov rbp, rsp
    rbp = v9323;

    // 0x141846ca7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8943;

    // 0x141846cb6: mov r14, qword ptr [r12 + 0x198]
    r14 = v9284;

    // 0x141846ce5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v8959;

    // 0x141846d15: mov rdi, rax
    rdi = v9433;

    // 0x141846d18: mov r9, rax
    r9 = v9433;

    // 0x141846d1b: xor rdi, rsi
    rdi = v9435;

    // 0x141846d22: mov rcx, rdi
    rcx = v9448;

    // 0x141846d29: mov rax, rdi
    rax = v9448;

    // 0x141846d51: mov rsi, r9
    rsi = v9439;

    // 0x141846d54: xor rsi, rdx
    rsi = v9498;

    // 0x141846d5b: mov rcx, rsi
    rcx = v9509;

    // 0x141846d62: mov rdi, rsi
    rdi = v9509;

    // 0x141846d76: mov r11, rdi
    r11 = v9545;

    // 0x141846d83: mov rsi, r9
    rsi = v9439;

    // 0x141846d8a: xor rsi, rdx
    rsi = v9558;

    // 0x141846d91: mov rcx, rsi
    rcx = v9580;

    // 0x141846d98: mov rdi, rsi
    rdi = v9580;

    // 0x141846dd1: mov rax, r13
    rax = v9406;

    // 0x141846dd9: or rsi, rcx
    rsi = v9611;

    // 0x141846de9: mov rdi, r9
    rdi = v9439;

    // 0x141846dec: xor rdi, rsi
    rdi = v9684;

    // 0x141846df3: mov rcx, rdi
    rcx = v9695;

    // 0x141846dfa: mov r9, rdi
    r9 = v9695;

    // 0x141846e29: imul r8, rcx
    r8 = v9479;

    // 0x141846e3d: mov rax, qword ptr [r12 + 0x120]
    rax = v8560;

    // 0x141846e49: sub rax, r13
    rax = t66;

    // 0x141846e50: add rdx, rax
    rdx = t67;

    // 0x141846e5d: mov r9, r10
    r9 = v9404;

    // 0x141846e60: mov rdi, r10
    rdi = v9404;

    // 0x141846e63: xor rdi, rsi
    rdi = v9835;

    // 0x141846e6a: mov rcx, rdi
    rcx = v9848;

    // 0x141846e71: mov rax, rdi
    rax = v9848;

    // 0x141846e85: add rbx, rdx
    rbx = t68;

    // 0x141846e99: mov rsi, r10
    rsi = v9404;

    // 0x141846e9c: xor rsi, rdx
    rsi = v9898;

    // 0x141846ea3: mov rcx, rsi
    rcx = v9909;

    // 0x141846eaa: mov r15, rsi
    r15 = v9909;

    // 0x141846ec8: mov rsi, r10
    rsi = v9404;

    // 0x141846ecb: xor rsi, rdx
    rsi = v9956;

    // 0x141846ed2: mov rcx, rsi
    rcx = v9967;

    // 0x141846ed9: mov rdi, rsi
    rdi = v9967;

    // 0x141846ef0: mov r10, rcx
    r10 = v9998;

    // 0x141846f11: mov rdi, rax
    rdi = v10038;

    // 0x141846f1b: imul r8, qword ptr [rbp - 0x18]
    r8 = v9778;

    // 0x141846f49: mov rax, qword ptr [r12 + 8]
    rax = v8518;

    // 0x141846f5c: imul rax, rsi
    rax = t69;

    // 0x141846f67: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8538;

    // 0x141846f6f: add rdx, rax
    rdx = t70;

    // 0x141846f79: mov rax, qword ptr [r12 + 0x170]
    rax = v8574;

    // 0x141846f81: add rax, rcx
    rax = t71;

    // 0x141846f8d: mov rcx, rdi
    rcx = v10045;

    // 0x141846fa0: mov rsi, r9
    rsi = v9837;

    // 0x141846faa: xor rsi, rdx
    rsi = v10204;

    // 0x141846fb1: mov rcx, rsi
    rcx = v10226;

    // 0x141846fb8: mov r10, rsi
    r10 = v10226;

    // 0x141846ff4: mov rax, qword ptr [rbp - 0x28]
    rax = v9795;

    // 0x141846ff8: add rax, rdx
    rax = t72;

    // 0x141846ffb: neg rax
    rax = t73;

    // 0x141846ffe: add rax, rbp
    rax = t74;

    // 0x141847001: add rax, -0x148
    rax = t75;

    // 0x141847011: add rdi, rax
    rdi = t76;

    // 0x14184701b: mov rax, qword ptr [r12]
    rax = v9263;

    // 0x141847026: mov rax, qword ptr [r12 + 0x30]
    rax = v8524;

    // 0x141847032: mov rax, qword ptr [r12 + 0x48]
    rax = v8528;

    // 0x14184703b: mov rax, qword ptr [r12 + 0xa8]
    rax = v8868;

    // 0x141847047: mov rax, qword ptr [r12 + 0xe8]
    rax = v8548;

    // 0x141847056: mov rax, qword ptr [r12 + 0xf8]
    rax = v8552;

    // 0x141847065: mov rax, qword ptr [r12 + 0x150]
    rax = v8956;

    // 0x141847074: mov rax, qword ptr [r12 + 0x158]
    rax = v8570;

    // 0x141847099: or r14, rax
    r14 = v10474;

    // 0x1418470a6: mov rax, r14
    rax = v10487;

    // 0x1418470a9: xor rax, r12
    rax = v10494;

    // 0x1418470b0: mov rcx, rax
    rcx = v10505;

    // 0x1418470b7: mov rsi, rax
    rsi = v10505;

    // 0x1418470c4: mov r8, rsi
    r8 = v10534;

    // 0x1418470d1: mov r10, r14
    r10 = v10487;

    // 0x1418470d4: xor r10, rsi
    r10 = v10543;

    // 0x1418470db: mov rcx, r10
    rcx = v10554;

    // 0x1418470e2: mov rax, r10
    rax = v10554;

    // 0x141847104: mov r10, r14
    r10 = v10487;

    // 0x141847107: xor r10, rsi
    r10 = v10605;

    // 0x14184710e: mov rcx, r10
    rcx = v10616;

    // 0x141847115: mov r12, r10
    r12 = v10616;

    // 0x14184714a: or rax, rcx
    rax = v10647;

    // 0x14184714d: mov r12, rax
    r12 = v10692;

    // 0x14184715e: mov rsi, r14
    rsi = v10487;

    // 0x141847161: xor rsi, rax
    rsi = v10712;

    // 0x141847168: mov rcx, rsi
    rcx = v10723;

    // 0x14184716f: mov r10, rsi
    r10 = v10723;

    // 0x1418471a1: or rax, r12
    rax = v10699;

    // 0x1418471a8: add rdx, qword ptr [rbp - 0x10]
    rdx = t77;

    // 0x1418471ac: sub rdx, rbx
    rdx = v10819;

    // 0x1418471b9: add rax, rdx
    rax = t78;

    // 0x1418471c0: add rax, rdi
    rax = v10837;

    // 0x1418471c3: lea rdx, [rbx + r13]
    rdx = v9406;

    // 0x1418471c7: mov r12, qword ptr [rbp - 0x18]
    r12 = v9391;

    // 0x1418471cb: imul rax, r12
    rax = v10849;

    // 0x1418471e8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9358;

    // 0x1418471ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10407;

    // 0x14184723d: imul rdi, rsi
    rdi = v10941;

    // 0x14184724a: mov r11, rcx
    r11 = v10896;

    // 0x141847250: imul rax, r12
    rax = v11003;

    // 0x141847268: add rdi, qword ptr [rbp - 0x28]
    rdi = t79;

    // 0x141847276: mov r10, rbx
    r10 = v10887;

    // 0x14184727c: add rdi, rax
    rdi = t80;

    // 0x14184727f: mov r9, rdi
    r9 = v11073;

    // 0x141847289: mov rax, qword ptr [rbp - 0xd0]
    rax = v10095;

    // 0x141847293: imul rax, rsi
    rax = v11096;

    // 0x1418472c2: add rcx, rdi
    rcx = v11139;

    // 0x1418472c5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10075;

    // 0x1418472d2: mov rbx, rcx
    rbx = v11167;

    // 0x1418472e9: mov rsi, r11
    rsi = v11019;

    // 0x141847310: mov rdi, r10
    rdi = v11064;

    // 0x141847337: mov r10, rsi
    r10 = v11275;

    // 0x141847342: mov rsi, r9
    rsi = v11081;

    // 0x141847345: shr rsi, cl
    rsi = t81;

    // 0x14184734f: imul rax, r12
    rax = v11257;

    // 0x14184735d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9837;

    // 0x141847364: mov rdi, r11
    rdi = v11328;

    // 0x141847367: xor rdi, rsi
    rdi = v11326;

    // 0x14184736e: mov rcx, rdi
    rcx = v11339;

    // 0x141847375: mov r9, rdi
    r9 = v11339;

    // 0x14184739a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10286;

    // 0x1418473a9: mov r15, rax
    r15 = v11438;

    // 0x1418473c1: mov rdx, r9
    rdx = v11398;

    // 0x1418473c4: sub rdx, rax
    rdx = v11472;

    // 0x1418473d1: mov r10, r11
    r10 = v11328;

    // 0x1418473d4: xor r10, r9
    r10 = v11482;

    // 0x1418473db: mov rcx, r10
    rcx = v11493;

    // 0x1418473e2: mov rdi, r10
    rdi = v11493;

    // 0x14184740a: mov r10, r11
    r10 = v11328;

    // 0x14184740d: xor r10, r9
    r10 = v11543;

    // 0x141847414: mov rcx, r10
    rcx = v11554;

    // 0x14184741b: mov rdx, r10
    rdx = v11554;

    // 0x141847439: mov r10, r11
    r10 = v11328;

    // 0x14184743c: mov r13, r11
    r13 = v11328;

    // 0x14184743f: xor r10, r9
    r10 = v11601;

    // 0x141847446: mov rcx, r10
    rcx = v11614;

    // 0x14184744d: mov r11, r10
    r11 = v11614;

    // 0x14184747b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10962;

    // 0x141847486: imul rbx, r12
    rbx = v11175;

    // 0x1418474a8: mov r10, r13
    r10 = v11605;

    // 0x1418474ab: xor r10, r9
    r10 = v11734;

    // 0x1418474b2: mov rcx, r10
    rcx = v11745;

    // 0x1418474b9: mov r11, r10
    r11 = v11745;

    // 0x1418474e4: mov r10, rcx
    r10 = v11806;

    // 0x1418474f5: mov r9, r13
    r9 = v11605;

    // 0x1418474f8: xor r9, rdi
    r9 = v11826;

    // 0x1418474ff: mov rcx, r9
    rcx = v11837;

    // 0x141847506: mov r11, r9
    r11 = v11837;

    // 0x14184750d: shr r11, cl
    r11 = v11852;

    // 0x141847521: add rsi, rax
    rsi = v11468;

    // 0x141847524: mov rax, r11
    rax = v11877;

    // 0x141847527: sub rax, rsi
    rax = v11903;

    // 0x141847541: mov r9, qword ptr [rbp - 0x58]
    r9 = v9439;

    // 0x141847545: xor r9, rax
    r9 = v11923;

    // 0x14184754c: mov rcx, r9
    rcx = v11934;

    // 0x141847553: mov rdi, r9
    rdi = v11934;

    // 0x141847568: mov rcx, rdi
    rcx = v11974;

    // 0x141847576: mov rax, qword ptr [rbp - 0x40]
    rax = v9358;

    // 0x14184757a: mov rdi, r12
    rdi = v10859;

    // 0x141847591: sub r13, rbx
    r13 = v12022;

    // 0x141847594: imul r13, rax
    r13 = v12024;

    // 0x141847598: sub rcx, rsi
    rcx = v11981;

    // 0x14184759b: sub rcx, rdx
    rcx = v12036;

    // 0x1418475ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9756;

    // 0x1418475b8: imul rax, rcx
    rax = v12062;

    // 0x1418475d1: xor r14, r9
    r14 = v12111;

    // 0x1418475d8: mov rcx, r14
    rcx = v12120;

    // 0x1418475df: mov r10, r14
    r10 = v12120;

    // 0x1418475ed: mov r15, qword ptr [rbp - 0x60]
    r15 = v10790;

    // 0x141847602: sub r10, rsi
    r10 = v12171;

    // 0x141847605: sub r10, rdx
    r10 = v12178;

    // 0x141847625: mov r12, qword ptr [rbp - 0x78]
    r12 = v10394;

    // 0x141847629: mov r10, r12
    r10 = v12222;

    // 0x141847633: mov rcx, r10
    rcx = v12233;

    // 0x14184763a: mov r8, r10
    r8 = v12233;

    // 0x141847651: mov r14, r12
    r14 = v12222;

    // 0x14184765b: mov rcx, r14
    rcx = v12280;

    // 0x141847662: mov r10, r14
    r10 = v12280;

    // 0x141847684: mov r11, r12
    r11 = v12222;

    // 0x14184768e: mov rcx, r11
    rcx = v12342;

    // 0x141847695: mov r14, r11
    r14 = v12342;

    // 0x14184769c: shr r14, cl
    r14 = v12357;

    // 0x1418476d0: mov r11, r12
    r11 = v12222;

    // 0x1418476da: mov rcx, r11
    rcx = v12425;

    // 0x1418476e1: mov r14, r11
    r14 = v12425;

    // 0x141847702: imul rdi, r15
    rdi = v12212;

    // 0x14184771a: mov r11, r12
    r11 = v12222;

    // 0x141847724: mov rcx, r11
    rcx = v12512;

    // 0x14184772b: mov r12, r11
    r12 = v12512;

    // 0x141847747: mov rcx, r12
    rcx = v12559;

    // 0x14184774a: sub rcx, rsi
    rcx = v12577;

    // 0x14184774d: sub rcx, rdx
    rcx = v12579;

    // 0x141847766: add rbx, qword ptr [rbp - 0xc8]
    rbx = v10368;

    // 0x141847787: add rax, rdx
    rax = v12663;

    // 0x141847798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10114;

    // 0x14184779c: imul rax, rcx
    rax = t82;

    // 0x1418477ad: imul rdi, rcx
    rdi = t83;

    // 0x1418477bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v9358;

    // 0x1418477c2: add rcx, qword ptr [rbp - 0x88]
    rcx = t84;

    // 0x1418477c9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10146;

    // 0x1418477d5: add rax, rdx
    rax = v12698;

    // 0x1418477d8: sub rdi, rdx
    rdi = v12711;

    // 0x1418477db: sub rcx, rdx
    rcx = v12726;

    // 0x1418477de: mov r11, qword ptr [rbp - 0x50]
    r11 = v11806;

    // 0x1418477e2: or r11, qword ptr [rbp - 0x58]
    r11 = v12002;

    // 0x1418477e6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11438;

    // 0x1418477ea: or rsi, qword ptr [rbp - 0x30]
    rsi = v12072;

    // 0x1418477ee: mov rdx, rsi
    rdx = v12775;

    // 0x1418477f1: mov r9, rsi
    r9 = v12775;

    // 0x141847802: imul rdx, rdi
    rdx = v12748;

    // 0x141847806: sub rcx, rdx
    rcx = t85;

    // 0x141847813: add rsi, rcx
    rsi = t86;

    // 0x141847816: add rax, rdx
    rax = t87;

    // 0x141847819: mov rcx, rdi
    rcx = v12748;

    // 0x141847823: imul rsi, r15
    rsi = v12829;

    // 0x141847827: add rax, rsi
    rax = t88;

    // 0x14184782a: sub rcx, rsi
    rcx = t89;

    // 0x141847835: add rcx, rax
    rcx = v12870;

    // 0x141847849: mov rsi, r8
    rsi = v12717;

    // 0x14184785c: and rcx, qword ptr [rbp - 0xf0]
    rcx = t90;

    // 0x141847863: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10381;

    // 0x14184786a: sub r8, rcx
    r8 = t91;

    // 0x14184786d: mov rax, qword ptr [rbp - 0x10]
    rax = v11681;

    // 0x141847871: or rax, r11
    rax = v12958;

    // 0x141847874: or rax, r9
    rax = v12960;

    // 0x14184787b: imul rax, r8
    rax = v12950;

    // 0x14184788c: sub rdx, rcx
    rdx = t92;

    // 0x14184788f: sub rdx, rax
    rdx = t93;

    // 0x14184789c: add rsi, rdx
    rsi = t94;

    // 0x14184789f: add rcx, rax
    rcx = t95;

    // 0x1418478a2: mov rdx, r8
    rdx = v12950;

    // 0x1418478a8: imul rsi, r15
    rsi = v13016;

    // 0x1418478ac: add rcx, rsi
    rcx = t96;

    // 0x1418478af: sub rdx, rsi
    rdx = t97;

    // 0x1418478b6: add rdx, rcx
    rdx = v13046;

    // 0x1418478c5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10865;

    // 0x1418478cd: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10433;

    // 0x1418478d4: shr r13d, 9
    r13 = t98;

    // 0x1418478d8: and r13d, 0xff8
    r13 = t99;

    // 0x1418478e9: mov rsi, rdx
    rsi = v13087;

    // 0x1418478ec: mov edx, r13d
    rdx = t99;

    // 0x1418478f1: add r13d, ecx
    r13 = t99;

    // 0x1418478f4: mov r10d, r13d
    r10 = t99;

    // 0x1418478f7: sub r13d, edx
    r13 = t99;

    // 0x141847904: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10420;

    // 0x14184790b: imul rdi, r11
    rdi = t100;

    // 0x14184791d: imul r11, rdx
    r11 = t101;

    // 0x14184792c: and r10d, ecx
    r10 = t102;

    // 0x14184792f: and r13d, ecx
    r13 = t103;

    // 0x141847932: mov rdi, rsi
    rdi = v13140;

    // 0x14184796e: adc r8d, r14d
    r8 = t104;

    // 0x141847971: mov esi, r8d
    rsi = t104;

    // 0x141847974: and esi, ecx
    rsi = t105;

    // 0x141847979: sbb r8d, 0
    r8 = t104;

    // 0x14184797d: mov r14d, r8d
    r14 = t104;

    // 0x141847980: shl r8, 0x1e
    r8 = t106;

    // 0x141847984: or r13, r8
    r13 = t107;

    // 0x141847987: and r14d, ecx
    r14 = t108;

    // 0x1418479d9: adc al, 0
    rax = t109;

    // 0x1418479e5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11033;

    // 0x1418479ec: mov rdi, qword ptr [rbp - 0x108]
    rdi = v11304;

    // 0x1418479fa: sbb al, 0
    rax = t109;

    // 0x1418479fc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11208;

    // 0x141847a00: mov rdx, qword ptr [rbp - 0x100]
    rdx = v11368;

    // 0x141847a07: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11699;

    // 0x141847a12: movzx eax, al
    rax = t110;

    // 0x141847a15: shl rax, 0x3c
    rax = t111;

    // 0x141847a23: and r13, rcx
    r13 = t112;

    // 0x141847a26: or r13, rax
    r13 = t113;

    // 0x141847a29: mov r10, qword ptr [rbp - 0x18]
    r10 = v12541;

    // 0x141847a2d: mov r12, qword ptr [rbp - 0x70]
    r12 = v12766;

    // 0x141847a31: or r12, r10
    r12 = v13602;

    // 0x141847a34: mov rax, r12
    rax = v13604;

    // 0x141847a37: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12153;

    // 0x141847a52: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t114;

    // 0x141847a5a: add r11, r13
    r11 = t115;

    // 0x141847a5d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11418;

    // 0x141847a65: mov r8, qword ptr [rbp - 0x80]
    r8 = v13173;

    // 0x141847a69: add r8, r11
    r8 = v13656;

    // 0x141847a6c: sub rdx, r11
    rdx = v13638;

    // 0x141847a6f: imul rdx, rax
    rdx = v13666;

    // 0x141847a73: add rdx, r8
    rdx = t116;

    // 0x141847a7a: mov rax, qword ptr [rbp - 0xb0]
    rax = v9837;

    // 0x141847a81: mov rdx, rdi
    rdx = v13527;

    // 0x141847a84: sub rdx, rax
    rdx = v13699;

    // 0x141847a8b: mov r14, qword ptr [rbp - 0x68]
    r14 = v10865;

    // 0x141847a8f: sub r14, rax
    r14 = v13713;

    // 0x141847a92: sub r14, rdx
    r14 = v13715;

    // 0x141847a95: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11438;

    // 0x141847a9d: add r14, rdx
    r14 = v13709;

    // 0x141847aa0: add rax, r14
    rax = v13737;

    // 0x141847aa7: mov rdx, rsi
    rdx = v13613;

    // 0x141847ab4: add r14, rax
    r14 = v13745;

    // 0x141847ab7: mov r8, qword ptr [rbp - 0x40]
    r8 = v9358;

    // 0x141847ac4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10433;

    // 0x141847acb: mov eax, esi
    rax = t117;

    // 0x141847acd: shr eax, cl
    rax = t118;

    // 0x141847ade: and eax, ecx
    rax = t119;

    // 0x141847ae0: sub rsi, rax
    rsi = t120;

    // 0x141847ae3: mov rcx, r10
    rcx = v13600;

    // 0x141847ae6: or rcx, rdx
    rcx = v13760;

    // 0x141847ae9: mov r10, rdx
    r10 = v13760;

    // 0x141847aec: mov r11, qword ptr [rbp - 0x10]
    r11 = v12967;

    // 0x141847af3: imul rcx, rsi
    rcx = v13846;

    // 0x141847af7: add rcx, rax
    rcx = t121;

    // 0x141847afe: or r15, r9
    r15 = v13886;

    // 0x141847b15: or r15, rax
    r15 = v13911;

    // 0x141847b26: mov rax, qword ptr [rbp - 0x128]
    rax = v10446;

    // 0x141847b2d: sub r13, rax
    r13 = t122;

    // 0x141847b35: sub rsi, rax
    rsi = t123;

    // 0x141847b38: sub rsi, r13
    rsi = v13945;

    // 0x141847b3f: add rsi, r13
    rsi = v13941;

    // 0x141847b42: add rax, rsi
    rax = v13931;

    // 0x141847b4c: add rsi, rax
    rsi = v13973;

    // 0x141847b64: mov r9, qword ptr [rbp - 0x130]
    r9 = v10459;

    // 0x141847b6b: sub r9, rax
    r9 = t124;

    // 0x141847b78: add r9, rdi
    r9 = t125;

    // 0x141847b81: or rdx, qword ptr [rbp - 0x30]
    rdx = v12072;

    // 0x141847b85: imul rdx, r9
    rdx = v14033;

    // 0x141847b89: mov r12, qword ptr [rbp - 0x68]
    r12 = v10865;

    // 0x141847b8d: mov r8, r12
    r8 = v14061;

    // 0x141847b90: sub r8, rdx
    r8 = t126;

    // 0x141847b93: sub r8, rax
    r8 = t127;

    // 0x141847b96: add r8, rdi
    r8 = t128;

    // 0x141847b99: sub r9, rdx
    r9 = t129;

    // 0x141847b9c: add rdx, rax
    rdx = t130;

    // 0x141847b9f: imul r8, r10
    r8 = v14081;

    // 0x141847ba3: sub r9, r8
    r9 = t131;

    // 0x141847ba6: add rdx, r8
    rdx = t132;

    // 0x141847bb3: add rax, rdx
    rax = t133;

    // 0x141847bbb: add rax, r9
    rax = v14127;

    // 0x141847bbe: mov r13, qword ptr [rbp - 0x138]
    r13 = v10167;

    // 0x141847bc5: imul r11, r13
    r11 = v14147;

    // 0x141847bfe: mov rdx, r12
    rdx = v14061;

    // 0x141847c0a: mov r11, r12
    r11 = v14061;

    // 0x141847c3e: mov r15, qword ptr [rbp - 0x40]
    r15 = v9358;

    // 0x141847c5b: mov r11, r12
    r11 = v14061;

    // 0x141847c5e: mov r9, r12
    r9 = v14061;

    // 0x141847c70: mov r12, r11
    r12 = v14399;

    // 0x141847c96: mov r12, qword ptr [rbp - 0x140]
    r12 = v9226;

    // 0x141847c9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12675;

    // 0x141847ca5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12901;

    // 0x141847cb1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v13066;

    // 0x141847cbd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13678;

    // 0x141847cfe: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10095;

    // 0x141847d05: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14149;

    // 0x141847d09: sub rcx, rdx
    rcx = t134;

    // 0x141847d0c: add rcx, rax
    rcx = t135;

    // 0x141847d1a: add rcx, r9
    rcx = t136;

    // 0x141847d1d: mov rax, r13
    rax = v14147;

    // 0x141847d20: sub rax, rdx
    rax = t137;

    // 0x141847d23: add rdx, qword ptr [rbp - 0xa0]
    rdx = t138;

    // 0x141847d2a: mov r15, qword ptr [rbp - 0x60]
    r15 = v12153;

    // 0x141847d2e: imul rcx, r15
    rcx = v14629;

    // 0x141847d32: sub rax, rcx
    rax = t139;

    // 0x141847d35: add rdx, rcx
    rdx = t140;

    // 0x141847d38: mov r14, qword ptr [rbp - 0x18]
    r14 = v12541;

    // 0x141847d40: add rdx, rax
    rdx = v14669;

    // 0x141847d5c: mov r13, qword ptr [rbp - 0x28]
    r13 = v11438;

    // 0x141847d64: mov rdx, qword ptr [rbp - 0x118]
    rdx = v11877;

    // 0x141847d6b: sub rdx, rax
    rdx = v14718;

    // 0x141847d7b: mov r11, qword ptr [rbp - 0x50]
    r11 = v11806;

    // 0x141847d91: sub rdx, rsi
    rdx = v14746;

    // 0x141847d94: mov r10, qword ptr [rbp - 0x58]
    r10 = v12002;

    // 0x141847d98: imul rdx, r10
    rdx = v14748;

    // 0x141847d9c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10368;

    // 0x141847da3: lea rdi, [rsi + r9]
    rdi = v14762;

    // 0x141847db7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12559;

    // 0x141847dbb: sub rdi, rsi
    rdi = v14784;

    // 0x141847dbe: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12072;

    // 0x141847dc2: imul r8, rbx
    r8 = v14776;

    // 0x141847dd9: add rax, r9
    rax = v14762;

    // 0x141847ddc: add rax, rcx
    rax = v14826;

    // 0x141847df6: add rcx, rsi
    rcx = v14860;

    // 0x141847e4b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11418;

    // 0x141847e6b: add rcx, rdx
    rcx = v14960;

    // 0x141847e72: sub rdx, rcx
    rdx = v14956;

    // 0x141847e7f: add rsi, rdx
    rsi = v14982;

    // 0x141847e86: sub rdx, rsi
    rdx = v14974;

    // 0x141847e93: add rdi, rdx
    rdi = v15004;

    // 0x141847e96: imul rdi, r10
    rdi = v15006;

    // 0x141847eaa: imul r8, rbx
    r8 = v15028;

    // 0x141847ebe: imul r9, r15
    r9 = v15050;

    // 0x141847ed6: add rax, qword ptr [rbp - 0xd8]
    rax = v9345;

    // 0x141847edd: add rax, rcx
    rax = v15084;

    // 0x141847ee0: add rax, rsi
    rax = v15092;

    // 0x141847eec: add rax, r10
    rax = v15124;

    // 0x141847f07: pop rbp
    rbp = v8560;

    // 0x1403cb122: mov rsp, r12
    rsp = v14471;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14499;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8528;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8530;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8538;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14512;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13781;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13878;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8554;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8556;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8560;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8562;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13993;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14139;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14683;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fc02: mov rbx, r8
    rbx = v15190;

    // 0x14015fc05: mov rsi, rdx
    rsi = v15240;

    // 0x14015fc08: mov rdi, rcx
    rdi = v15184;

    // 0x14015fc15: imul rdx, rax
    rdx = t141;

    // 0x14015fc19: mov r12, rdx
    r12 = v15362;

    // 0x14015fc1c: shr r12, 0x20
    r12 = t142;

    // 0x14015fc20: mov rcx, rdx
    rcx = v15362;

    // 0x14015fc23: shr rcx, 0x3c
    rcx = t143;

    // 0x14015fc27: shr r12, cl
    r12 = t144;

    // 0x14015fc34: xor r12, rdx
    r12 = t145;

    // 0x14015fc37: imul r12, rax
    r12 = t146;

    // 0x14015fc3b: xor r12, rsi
    r12 = t147;

    // 0x14015fc48: imul rax, r12
    rax = t148;

    // 0x14015fc56: xor r15, rsi
    r15 = t149;

    // 0x14015fc59: xor r15, rax
    r15 = t150;

    // 0x14015fc66: imul rax, r12
    rax = t151;

    // 0x14015fc74: xor rdx, rax
    rdx = t152;

    // 0x14015fc77: imul r13, r12
    r13 = t153;

    // 0x14015fc82: sub rax, r13
    rax = t154;

    // 0x14015fc85: mov rcx, r15
    rcx = v15426;

    // 0x14015fc88: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140398534: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a593b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a593ba: mov dword ptr [r12 + 0x198], 0x345571e7
    *(uint32_t*)0x7fff001fefd8 = 0x345571e7;

    // 0x142a593d0: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x142a593e2: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x142a593f7: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x141e5766b: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e5767e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2825;

    // 0x141e5768d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t239;
    *(uint8_t*)0x7fff001fed7e = t240;
    *(uint8_t*)0x7fff001fed7d = t241;
    *(uint8_t*)0x7fff001fed7c = t242;
    *(uint8_t*)0x7fff001fed7b = t243;
    *(uint8_t*)0x7fff001fed7a = t244;
    *(uint8_t*)0x7fff001fed79 = t245;
    *(uint64_t*)0x7fff001fed78 = v2838;

    // 0x141e5774c: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2945;

    // 0x141e57775: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x141e57796: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141e577d4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e577dd: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3213;

    // 0x141e577ec: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x141e577f7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3241;

    // 0x141e57809: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfaac41adf5066f2c;

    // 0x141e57820: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10ae245ebe7f9222;

    // 0x141e57826: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3296;

    // 0x141e57834: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10ae245ebe7f9221;

    // 0x141e5785a: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2851;

    // 0x141e5786c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3372;

    // 0x141e57873: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x141e57888: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3410;

    // 0x141e57894: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3428;

    // 0x141e578bc: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3472;

    // 0x141e578c8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t246;
    *(uint8_t*)0x7fff001fed8e = t247;
    *(uint8_t*)0x7fff001fed8d = t248;
    *(uint8_t*)0x7fff001fed8c = t249;
    *(uint8_t*)0x7fff001fed8b = t250;
    *(uint8_t*)0x7fff001fed8a = t251;
    *(uint8_t*)0x7fff001fed89 = t252;
    *(uint64_t*)0x7fff001fed88 = v3485;

    // 0x141e578d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t253;
    *(uint8_t*)0x7fff001fed86 = t254;
    *(uint8_t*)0x7fff001fed85 = t255;
    *(uint8_t*)0x7fff001fed84 = t256;
    *(uint8_t*)0x7fff001fed83 = t257;
    *(uint8_t*)0x7fff001fed82 = t258;
    *(uint8_t*)0x7fff001fed81 = t259;
    *(uint64_t*)0x7fff001fed80 = v3498;

    // 0x141e578e5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t260;
    *(uint8_t*)0x7fff001fed96 = t261;
    *(uint8_t*)0x7fff001fed95 = t262;
    *(uint8_t*)0x7fff001fed94 = t263;
    *(uint8_t*)0x7fff001fed93 = t264;
    *(uint8_t*)0x7fff001fed92 = t265;
    *(uint8_t*)0x7fff001fed91 = t266;
    *(uint64_t*)0x7fff001fed90 = v3513;

    // 0x141e578f4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t267;
    *(uint8_t*)0x7fff001fecee = t268;
    *(uint8_t*)0x7fff001feced = t269;
    *(uint8_t*)0x7fff001fecec = t270;
    *(uint8_t*)0x7fff001feceb = t271;
    *(uint8_t*)0x7fff001fecea = t272;
    *(uint8_t*)0x7fff001fece9 = t273;
    *(uint64_t*)0x7fff001fece8 = v3526;

    // 0x141e57903: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t274;
    *(uint8_t*)0x7fff001fece6 = t275;
    *(uint8_t*)0x7fff001fece5 = t276;
    *(uint8_t*)0x7fff001fece4 = t277;
    *(uint8_t*)0x7fff001fece3 = t278;
    *(uint8_t*)0x7fff001fece2 = t279;
    *(uint8_t*)0x7fff001fece1 = t280;
    *(uint64_t*)0x7fff001fece0 = v3539;

    // 0x141e57912: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3552;

    // 0x141e5791e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3565;

    // 0x141e5792a: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3578;

    // 0x141e57949: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141e5797a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e57994: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e5799b: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e579a6: test al, al
    *(bytes<0>*)<sym> = 0x78;

    // 0x141e57af9: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4254;

    // 0x141e57b06: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3451;

    // 0x141e57b44: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4349;

    // 0x141e57b74: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4293;

    // 0x141e57b8b: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v4444;

    // 0x141e57bb0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4479;

    // 0x141e57bf9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t281;
    *(uint8_t*)0x7fff001fedae = t282;
    *(uint8_t*)0x7fff001fedad = t283;
    *(uint8_t*)0x7fff001fedac = t284;
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint64_t*)0x7fff001feda8 = v4585;

    // 0x141e57c2d: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4635;

    // 0x141e57c59: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141e57c7a: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4743;

    // 0x141e57cbd: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t288;
    *(uint8_t*)0x7fff001fed06 = t289;
    *(uint8_t*)0x7fff001fed05 = t290;
    *(uint8_t*)0x7fff001fed04 = t291;
    *(uint8_t*)0x7fff001fed03 = t292;
    *(uint8_t*)0x7fff001fed02 = t293;
    *(uint8_t*)0x7fff001fed01 = t294;
    *(uint64_t*)0x7fff001fed00 = v4827;

    // 0x141e57cfb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t295;
    *(uint8_t*)0x7fff001fed16 = t296;
    *(uint8_t*)0x7fff001fed15 = t297;
    *(uint8_t*)0x7fff001fed14 = t298;
    *(uint8_t*)0x7fff001fed13 = t299;
    *(uint8_t*)0x7fff001fed12 = t300;
    *(uint8_t*)0x7fff001fed11 = t301;
    *(uint64_t*)0x7fff001fed10 = v4915;

    // 0x141e57d1c: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4956;

    // 0x141e57d2a: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v4979;

    // 0x141e57d34: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4994;

    // 0x141e57d3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5013;

    // 0x141e57d93: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5112;

    // 0x141e57e58: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5352;

    // 0x141e57ea9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa3ac90a59b18121b;

    // 0x141e57eba: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5466;

    // 0x141e57fb7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4acfb77e7b17be77;

    // 0x141e57fd9: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5780;

    // 0x141e5800f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5851;

    // 0x141e5806a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5963;

    // 0x141e58088: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5991;

    // 0x141e5810c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6161;

    // 0x141e5811d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6085;

    // 0x141e5818f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6319;

    // 0x141e581af: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6376;

    // 0x141e581b7: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v6394;

    // 0x141e581dc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6440;

    // 0x141e5825c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6595;

    // 0x141e58264: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v6608;

    // 0x141e58278: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdf4ab595d2a96621;

    // 0x141e58290: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6644;

    // 0x141e582ac: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6661;

    // 0x141e582ea: mov qword ptr [rdx + r9], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x14;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v6716;

    // 0x141e58302: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2136514574ffdb6;

    // 0x141e58340: mov byte ptr [rcx + rdx], r9b
    *(uint8_t*)0x14032d258 = 0x0;

    // 0x141e5835a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x69b545a7f4465ba1;

    // 0x141e58387: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6860;

    // 0x141e58391: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6873;

    // 0x141e583d3: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001ff008 = v6932;

    // 0x141e584d9: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7254;

    // 0x141e5853e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7386;

    // 0x141e58584: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7196;

    // 0x141e5858b: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7507;

    // 0x141e585a0: mov qword ptr [r13], r8
    *(uint64_t*)0x7fff001fee40 = v7394;

    // 0x141e585a4: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v7537;

    // 0x141e585bb: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v6319;

    // 0x141e585cc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7600;

    // 0x141e585f3: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v7642;

    // 0x141e585fd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7657;

    // 0x141e5865d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
    *(uint64_t*)0x7fff001fee70 = v7777;

    // 0x141e5869b: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v7869;

    // 0x141e5879b: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8124;

    // 0x141e587d9: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
    *(uint64_t*)0x7fff001fefb0 = v8211;

    // 0x141e58830: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8304;

    // 0x141e58858: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8347;

    // 0x1401c2658: test rcx, rcx
    *(bytes<0>*)<sym> = v8518;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v8518;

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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v8524;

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
    *(uint64_t*)0x7fff001fee88 = v8528;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
    *(uint64_t*)0x7fff001fee90 = v8530;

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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
    *(uint64_t*)0x7fff001feec8 = v8538;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8604;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8820;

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
    *(uint64_t*)0x7fff001fee30 = v8834;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8868;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8881;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
    *(uint64_t*)0x7fff001fee20 = v8568;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8943;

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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v8548;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8959;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v8552;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v8554;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8556;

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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
    *(uint64_t*)0x7fff001fef60 = v8560;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8562;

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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v8956;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
    *(uint64_t*)0x7fff001fef98 = v8570;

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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
    *(uint64_t*)0x7fff001fefb0 = v8574;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404915b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9230;

    // 0x142945e20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9263;

    // 0x142945e31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9284;

    // 0x141846c9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v8560;

    // 0x141846caf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v9345;

    // 0x141846cc8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ad;

    // 0x141846ccb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141846cdb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ae;

    // 0x141846ce1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9391;

    // 0x141846d86: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9439;

    // 0x141846db9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9556;

    // 0x141846e18: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141846e25: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9756;

    // 0x141846e45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v9795;

    // 0x141846e4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v9808;

    // 0x141846ef3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9998;

    // 0x141846f14: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10038;

    // 0x141846f2a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0xf7;
    *(uint8_t*)0x7fff001fedf4 = 0x86;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v9358;

    // 0x141846f31: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10075;

    // 0x141846f42: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0x81;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0xf;
    *(uint64_t*)0x7fff001fed60 = v10095;

    // 0x141846f4e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t428;
    *(uint8_t*)0x7fff001fedb6 = t429;
    *(uint8_t*)0x7fff001fedb5 = t430;
    *(uint8_t*)0x7fff001fedb4 = t431;
    *(uint8_t*)0x7fff001fedb3 = t432;
    *(uint8_t*)0x7fff001fedb2 = t433;
    *(uint8_t*)0x7fff001fedb1 = t434;
    *(uint64_t*)0x7fff001fedb0 = v10114;

    // 0x141846f60: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v10129;

    // 0x141846f72: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v10146;

    // 0x141846f84: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t449;
    *(uint8_t*)0x7fff001fecfe = t450;
    *(uint8_t*)0x7fff001fecfd = t451;
    *(uint8_t*)0x7fff001fecfc = t452;
    *(uint8_t*)0x7fff001fecfb = t453;
    *(uint8_t*)0x7fff001fecfa = t454;
    *(uint8_t*)0x7fff001fecf9 = t455;
    *(uint64_t*)0x7fff001fecf8 = v10167;

    // 0x141846fa3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9837;

    // 0x141846fe3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10286;

    // 0x141847014: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v9226;

    // 0x14184701f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0x59;
    *(uint8_t*)0x7fff001fed6d = 0x50;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x21;
    *(uint8_t*)0x7fff001fed6a = 0x80;
    *(uint8_t*)0x7fff001fed69 = 0x78;
    *(uint64_t*)0x7fff001fed68 = v10368;

    // 0x14184702b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v10381;

    // 0x141847037: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10394;

    // 0x141847043: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10407;

    // 0x14184704f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t463;
    *(uint8_t*)0x7fff001fed7e = t464;
    *(uint8_t*)0x7fff001fed7d = t465;
    *(uint8_t*)0x7fff001fed7c = t466;
    *(uint8_t*)0x7fff001fed7b = t467;
    *(uint8_t*)0x7fff001fed7a = t468;
    *(uint8_t*)0x7fff001fed79 = t469;
    *(uint64_t*)0x7fff001fed78 = v10420;

    // 0x14184705e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
    *(uint64_t*)0x7fff001fed70 = v10433;

    // 0x14184706d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t477;
    *(uint8_t*)0x7fff001fed0e = t478;
    *(uint8_t*)0x7fff001fed0d = t479;
    *(uint8_t*)0x7fff001fed0c = t480;
    *(uint8_t*)0x7fff001fed0b = t481;
    *(uint8_t*)0x7fff001fed0a = t482;
    *(uint8_t*)0x7fff001fed09 = t483;
    *(uint64_t*)0x7fff001fed08 = v10446;

    // 0x14184707c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t484;
    *(uint8_t*)0x7fff001fed06 = t485;
    *(uint8_t*)0x7fff001fed05 = t486;
    *(uint8_t*)0x7fff001fed04 = t487;
    *(uint8_t*)0x7fff001fed03 = t488;
    *(uint8_t*)0x7fff001fed02 = t489;
    *(uint8_t*)0x7fff001fed01 = t490;
    *(uint64_t*)0x7fff001fed00 = v10459;

    // 0x141847136: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0x44;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x96;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v10583;

    // 0x141847150: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10692;

    // 0x14184719a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10790;

    // 0x1418471d3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10865;

    // 0x14184722f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10962;

    // 0x141847257: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xb2;
    *(uint8_t*)0x7fff001fed26 = 0xd6;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0xb7;
    *(uint8_t*)0x7fff001fed23 = 0xfe;
    *(uint8_t*)0x7fff001fed22 = 0x5c;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v11033;

    // 0x141847282: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v11073;

    // 0x1418472e2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0x7e;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x54;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v11179;

    // 0x1418472f2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11208;

    // 0x141847348: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t498;
    *(uint8_t*)0x7fff001fed2e = t499;
    *(uint8_t*)0x7fff001fed2d = t500;
    *(uint8_t*)0x7fff001fed2c = t501;
    *(uint8_t*)0x7fff001fed2b = t502;
    *(uint8_t*)0x7fff001fed2a = t503;
    *(uint8_t*)0x7fff001fed29 = t504;
    *(uint64_t*)0x7fff001fed28 = v11304;

    // 0x141847382: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0xfb;
    *(uint64_t*)0x7fff001fed30 = v11368;

    // 0x141847393: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0xeb;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x5;
    *(uint8_t*)0x7fff001fed9b = 0x2f;
    *(uint8_t*)0x7fff001fed9a = 0x51;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v11398;

    // 0x1418473a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11418;

    // 0x1418473ac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11438;

    // 0x141847482: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11681;

    // 0x14184748a: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3;
    *(uint64_t*)0x7fff001fed38 = v11699;

    // 0x1418474d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c83491d0a7170b0;

    // 0x1418474e7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11806;

    // 0x14184751a: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xb6;
    *(uint8_t*)0x7fff001fed1e = 0x4e;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x67;
    *(uint8_t*)0x7fff001fed1b = 0xfe;
    *(uint8_t*)0x7fff001fed1a = 0x8d;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v11877;

    // 0x14184756b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0x14;
    *(uint8_t*)0x7fff001fed15 = 0xb4;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0xf8;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v11974;

    // 0x14184757f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12002;

    // 0x1418475b4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12072;

    // 0x1418475bc: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v10692;

    // 0x141847743: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xa2;
    *(uint8_t*)0x7fff001fedbe = 0xaf;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0x99;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x26;
    *(uint8_t*)0x7fff001fedb9 = 0xd8;
    *(uint64_t*)0x7fff001fedb8 = v12559;

    // 0x14184778a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x83;
    *(uint8_t*)0x7fff001fedee = 0x1a;
    *(uint8_t*)0x7fff001feded = 0x52;
    *(uint8_t*)0x7fff001fedec = 0x9;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xd2;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v12675;

    // 0x1418477f4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12775;

    // 0x1418477fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12766;

    // 0x14184781f: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12153;

    // 0x141847831: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12541;

    // 0x141847838: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t505;
    *(uint8_t*)0x7fff001feda6 = t506;
    *(uint8_t*)0x7fff001feda5 = t507;
    *(uint8_t*)0x7fff001feda4 = t508;
    *(uint8_t*)0x7fff001feda3 = t509;
    *(uint8_t*)0x7fff001feda2 = t510;
    *(uint8_t*)0x7fff001feda1 = t511;
    *(uint64_t*)0x7fff001feda0 = v12901;

    // 0x141847877: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12967;

    // 0x1418478b9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v13066;

    // 0x1418478d4: shr r13d, 9
    *(bytes<0>*)<sym> = t519;

    // 0x1418478d8: and r13d, 0xff8
    *(bytes<0>*)<sym> = t520;

    // 0x14184790f: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v13173;

    // 0x14184792c: and r10d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x14184792f: and r13d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x141847950: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184795f: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x141847968: cmp r10d, r15d
    *(bytes<0>*)<sym> = v13205;

    // 0x14184796e: adc r8d, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x141847974: and esi, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x141847976: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847987: and r14d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x141847997: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184799e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418479ba: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x1418479c5: test edx, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x1418479d5: cmp esi, ecx
    *(bytes<0>*)<sym> = v13339;

    // 0x1418479f3: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fed57 = t531;
    *(uint8_t*)0x7fff001fed56 = t532;
    *(uint8_t*)0x7fff001fed55 = t533;
    *(uint8_t*)0x7fff001fed54 = t534;
    *(uint8_t*)0x7fff001fed53 = t535;
    *(uint8_t*)0x7fff001fed52 = t536;
    *(uint8_t*)0x7fff001fed51 = t537;
    *(uint64_t*)0x7fff001fed50 = v13527;

    // 0x1418479f7: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847a0e: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v13558;

    // 0x141847a12: movzx eax, al
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x141847a76: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t540;
    *(uint8_t*)0x7fff001fedfe = t541;
    *(uint8_t*)0x7fff001fedfd = t542;
    *(uint8_t*)0x7fff001fedfc = t543;
    *(uint8_t*)0x7fff001fedfb = t544;
    *(uint8_t*)0x7fff001fedfa = t545;
    *(uint8_t*)0x7fff001fedf9 = t546;
    *(uint64_t*)0x7fff001fedf8 = v13678;

    // 0x141847acb: mov eax, esi
    *(bytes<0>*)<sym> = t547;

    // 0x141847acd: shr eax, cl
    *(bytes<0>*)<sym> = t548;

    // 0x141847ade: and eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x141847bc9: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
    *(uint64_t*)0x7fff001fee20 = v14149;

    // 0x141847c1b: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c22: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xec538f;

    // 0x141847c76: cmp r15d, 0x4bc158
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c87: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847c94: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x522bfc;

    // 0x141847ca1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x83;
    *(uint8_t*)0x7fff001fee46 = 0x1a;
    *(uint8_t*)0x7fff001fee45 = 0x52;
    *(uint8_t*)0x7fff001fee44 = 0x9;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v14473;

    // 0x141847cac: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v14486;

    // 0x141847cb8: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t564;
    *(uint8_t*)0x7fff001fee76 = t565;
    *(uint8_t*)0x7fff001fee75 = t566;
    *(uint8_t*)0x7fff001fee74 = t567;
    *(uint8_t*)0x7fff001fee73 = t568;
    *(uint8_t*)0x7fff001fee72 = t569;
    *(uint8_t*)0x7fff001fee71 = t570;
    *(uint64_t*)0x7fff001fee70 = v14499;

    // 0x141847cc1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t571;
    *(uint8_t*)0x7fff001fef2e = t572;
    *(uint8_t*)0x7fff001fef2d = t573;
    *(uint8_t*)0x7fff001fef2c = t574;
    *(uint8_t*)0x7fff001fef2b = t575;
    *(uint8_t*)0x7fff001fef2a = t576;
    *(uint8_t*)0x7fff001fef29 = t577;
    *(uint64_t*)0x7fff001fef28 = v14512;

    // 0x141847cc9: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13781;

    // 0x141847cd1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t578;
    *(uint8_t*)0x7fff001fef3e = t579;
    *(uint8_t*)0x7fff001fef3d = t580;
    *(uint8_t*)0x7fff001fef3c = t581;
    *(uint8_t*)0x7fff001fef3b = t582;
    *(uint8_t*)0x7fff001fef3a = t583;
    *(uint8_t*)0x7fff001fef39 = t584;
    *(uint64_t*)0x7fff001fef38 = v13878;

    // 0x141847cd9: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t585;
    *(uint8_t*)0x7fff001fef96 = t586;
    *(uint8_t*)0x7fff001fef95 = t587;
    *(uint8_t*)0x7fff001fef94 = t588;
    *(uint8_t*)0x7fff001fef93 = t589;
    *(uint8_t*)0x7fff001fef92 = t590;
    *(uint8_t*)0x7fff001fef91 = t591;
    *(uint64_t*)0x7fff001fef90 = v13993;

    // 0x141847ce1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t592;
    *(uint8_t*)0x7fff001fef9e = t593;
    *(uint8_t*)0x7fff001fef9d = t594;
    *(uint8_t*)0x7fff001fef9c = t595;
    *(uint8_t*)0x7fff001fef9b = t596;
    *(uint8_t*)0x7fff001fef9a = t597;
    *(uint8_t*)0x7fff001fef99 = t598;
    *(uint64_t*)0x7fff001fef98 = v14139;

    // 0x141847d43: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v14683;

    // 0x141847df9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14872;

    // 0x141847e0b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14891;

    // 0x141847e1d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14904;

    // 0x141847e39: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v14927;

    // 0x1403cb125: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb12a;

    // 0x1403cb132: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb136;

    // 0x14015fbf3: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v15220;

    // 0x14015fbf5: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefeb = t616;
    *(uint8_t*)0x7fff001fefea = t617;
    *(uint8_t*)0x7fff001fefe9 = t618;
    *(uint64_t*)0x7fff001fefe8 = v15196;

    // 0x14015fbf7: push r13
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v15218;

    // 0x14015fbf9: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15194;

    // 0x14015fbfb: push rsi
    *(uint8_t*)0x7fff001fefd7 = t625;
    *(uint8_t*)0x7fff001fefd6 = t626;
    *(uint8_t*)0x7fff001fefd5 = t627;
    *(uint8_t*)0x7fff001fefd4 = t628;
    *(uint8_t*)0x7fff001fefd3 = t629;
    *(uint8_t*)0x7fff001fefd2 = t630;
    *(uint8_t*)0x7fff001fefd1 = t631;
    *(uint64_t*)0x7fff001fefd0 = v15204;

    // 0x14015fbfc: push rdi
    *(uint8_t*)0x7fff001fefcf = t632;
    *(uint8_t*)0x7fff001fefce = t633;
    *(uint8_t*)0x7fff001fefcd = t634;
    *(uint8_t*)0x7fff001fefcc = t635;
    *(uint8_t*)0x7fff001fefcb = t636;
    *(uint8_t*)0x7fff001fefca = t637;
    *(uint8_t*)0x7fff001fefc9 = t638;
    *(uint64_t*)0x7fff001fefc8 = v15236;

    // 0x14015fbfd: push rbx
    *(uint8_t*)0x7fff001fefc7 = t639;
    *(uint8_t*)0x7fff001fefc6 = t640;
    *(uint8_t*)0x7fff001fefc5 = t641;
    *(uint8_t*)0x7fff001fefc4 = t642;
    *(uint8_t*)0x7fff001fefc3 = t643;
    *(uint8_t*)0x7fff001fefc2 = t644;
    *(uint8_t*)0x7fff001fefc1 = t645;
    *(uint64_t*)0x7fff001fefc0 = v15234;

    // 0x14015fc88: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0xfc;
    *(uint64_t*)0x7fff001fef98 = 0x14015fc8a;

    // 0x5e642c864b9e3070: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t646;
    *(uint8_t*)0x5e642c864b9e3070 = t646;

    // 0x5e642c864b9e3072: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t647;
    *(uint8_t*)0x5e642c864b9e3070 = t647;

    // 0x5e642c864b9e3074: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t648;
    *(uint8_t*)0x5e642c864b9e3070 = t648;

    // 0x5e642c864b9e3076: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t649;
    *(uint8_t*)0x5e642c864b9e3070 = t649;

    // 0x5e642c864b9e3078: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t650;
    *(uint8_t*)0x5e642c864b9e3070 = t650;

    // 0x5e642c864b9e307a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t651;
    *(uint8_t*)0x5e642c864b9e3070 = t651;

    // 0x5e642c864b9e307c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t652;
    *(uint8_t*)0x5e642c864b9e3070 = t652;

    // 0x5e642c864b9e307e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t653;
    *(uint8_t*)0x5e642c864b9e3070 = t653;

    // 0x5e642c864b9e3080: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t654;
    *(uint8_t*)0x5e642c864b9e3070 = t654;

    // 0x5e642c864b9e3082: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t655;
    *(uint8_t*)0x5e642c864b9e3070 = t655;

    // 0x5e642c864b9e3084: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t656;
    *(uint8_t*)0x5e642c864b9e3070 = t656;

    // 0x5e642c864b9e3086: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t657;
    *(uint8_t*)0x5e642c864b9e3070 = t657;

    // 0x5e642c864b9e3088: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t658;
    *(uint8_t*)0x5e642c864b9e3070 = t658;

    // 0x5e642c864b9e308a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t659;
    *(uint8_t*)0x5e642c864b9e3070 = t659;

    // 0x5e642c864b9e308c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t660;
    *(uint8_t*)0x5e642c864b9e3070 = t660;

    // 0x5e642c864b9e308e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t661;
    *(uint8_t*)0x5e642c864b9e3070 = t661;

    // 0x5e642c864b9e3090: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t662;
    *(uint8_t*)0x5e642c864b9e3070 = t662;

    // 0x5e642c864b9e3092: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t663;
    *(uint8_t*)0x5e642c864b9e3070 = t663;

    // 0x5e642c864b9e3094: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t664;
    *(uint8_t*)0x5e642c864b9e3070 = t664;

    // 0x5e642c864b9e3096: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t665;
    *(uint8_t*)0x5e642c864b9e3070 = t665;

    // 0x5e642c864b9e3098: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t666;
    *(uint8_t*)0x5e642c864b9e3070 = t666;

    // 0x5e642c864b9e309a: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t667;
    *(uint8_t*)0x5e642c864b9e3070 = t667;

    // 0x5e642c864b9e309c: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t668;
    *(uint8_t*)0x5e642c864b9e3070 = t668;

    // 0x5e642c864b9e309e: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t669;
    *(uint8_t*)0x5e642c864b9e3070 = t669;

    // 0x5e642c864b9e30a0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t670;
    *(uint8_t*)0x5e642c864b9e3070 = t670;

    // 0x5e642c864b9e30a2: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t671;
    *(uint8_t*)0x5e642c864b9e3070 = t671;

    // 0x5e642c864b9e30a4: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t672;
    *(uint8_t*)0x5e642c864b9e3070 = t672;

    // 0x5e642c864b9e30a6: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t673;
    *(uint8_t*)0x5e642c864b9e3070 = t673;

    // 0x5e642c864b9e30a8: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t674;
    *(uint8_t*)0x5e642c864b9e3070 = t674;

    // 0x5e642c864b9e30aa: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t675;
    *(uint8_t*)0x5e642c864b9e3070 = t675;

    // 0x5e642c864b9e30ac: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t676;
    *(uint8_t*)0x5e642c864b9e3070 = t676;

    // 0x5e642c864b9e30ae: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t677;
    *(uint8_t*)0x5e642c864b9e3070 = t677;

    // 0x5e642c864b9e30b0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t678;
    *(uint8_t*)0x5e642c864b9e3070 = t678;

    // 0x5e642c864b9e30b2: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t679;
    *(uint8_t*)0x5e642c864b9e3070 = t679;

    // 0x5e642c864b9e30b4: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t680;
    *(uint8_t*)0x5e642c864b9e3070 = t680;

    // 0x5e642c864b9e30b6: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t681;
    *(uint8_t*)0x5e642c864b9e3070 = t681;

    // 0x5e642c864b9e30b8: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t682;
    *(uint8_t*)0x5e642c864b9e3070 = t682;

    // 0x5e642c864b9e30ba: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t683;
    *(uint8_t*)0x5e642c864b9e3070 = t683;

    // 0x5e642c864b9e30bc: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t684;
    *(uint8_t*)0x5e642c864b9e3070 = t684;

    // 0x5e642c864b9e30be: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t685;
    *(uint8_t*)0x5e642c864b9e3070 = t685;

    // 0x5e642c864b9e30c0: add byte ptr [rax], al
    *(uint8_t*)0x5e642c864b9e3070 = t686;
    *(uint8_t*)0x5e642c864b9e3070 = t686;
```
