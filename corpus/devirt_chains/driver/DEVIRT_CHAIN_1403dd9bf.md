# Devirtualized pseudocode — chain driver_1403dd9bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd9bf` |
| seed | `0x9de410b95a42d12c` |
| insns_emulated | `1906` |
| expected_insns | `1775` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1748 |
| raw mem_writes | 1542 |
| stmts after lifting | 3290 |
| constant-only writes before fold | 2162 |
| constant-only writes after fold  | 2162 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1523 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v5867 * v2057)
    t2 = (v6861 & v6859)
    t3 = (0x30 + v6842)
    t4 = (v6870 & v6859)
    t5 = (v6879 >> 0x25)
    t6 = zext<?>(v6896)
    t7 = zext<?>(v6899)
    t8 = (v6900 << 0x25)
    t9 = (v6908 | v6872)
   t10 = concat(extract<63:8>(v6872), 0x0)
   t11 = (v6979 - v6915)
   t12 = (v7021 * v6844)
   t13 = (v7038 >> 0x25)
   t14 = (v7023 + 0x14)
   t15 = (v7047 & v6859)
   t16 = zext<?>(v7070)
   t17 = (v7071 << 0x25)
   t18 = (v7079 | v7055)
   t19 = (v7093 - v7086)
   t20 = (v6842 + 0x38)
   t21 = (v7118 & v6859)
   t22 = zext<?>(v7141)
   t23 = (v7142 << 0x25)
   t24 = (v7150 | v7126)
   t25 = (v7305 - v7157)
   t26 = (v8970 ^ v8966)
   t27 = (v8972 * v8966)
   t28 = (v8983 >> 0x3c)
   t29 = (v9009 >> 0x20)
   t30 = zext<?>(v9020)
   t31 = (v9013 >> (zext<64>(extract<7:0>(v8985)) & 0x3f))
   t32 = (v9042 ^ v9040)
   t33 = (v9044 * v9040)
   t34 = (v9055 >> 0x3c)
   t35 = (v9064 >> 0x20)
   t36 = zext<?>(v9075)
   t37 = (v9068 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
   t38 = (v9023 ^ v8979)
   t39 = (v9085 * v8966)
   t40 = (v9078 ^ v9051)
   t41 = (v9096 * v9040)
   t42 = (v9092 ^ v9103)
   t43 = (v9116 ^ v9114)
   t44 = (v9118 * v9114)
   t45 = (v9129 >> 0x3c)
   t46 = (v9138 >> 0x20)
   t47 = zext<?>(v9149)
   t48 = (v9142 >> (zext<64>(extract<7:0>(v9131)) & 0x3f))
   t49 = (v9159 ^ v9107)
   t50 = (v9152 ^ v9125)
   t51 = (v9168 * v9114)
   t52 = (v9175 ^ v9103)
   t53 = (v9186 ^ v9179)
   t54 = concat(extract<63:8>(v9179), 0x1)
   t55 = (v9195 | v9161)
   t56 = concat(extract<63:8>(v9051), ((v9270 == 1) ? 0x1 : 0x0))
   t57 = (v9287 ^ v9285)
   t58 = (v9289 * v9285)
   t59 = (v9300 >> 0x3c)
   t60 = (v9309 >> 0x20)
   t61 = zext<?>(v9320)
   t62 = (v9313 >> (zext<64>(extract<7:0>(v9302)) & 0x3f))
   t63 = (v9323 ^ v9296)
   t64 = (v9330 * v9285)
   t65 = concat(extract<63:8>(v9051), (((v9270 == 1) ? 0x1 : 0x0) & 0x1))
   t66 = (v9337 ^ v9103)
   t67 = (v9355 ^ v9348)
   t68 = concat(0x0, ((v9369 == 1) ? 0x1 : 0x0))
   t69 = (v9388 ^ v9386)
   t70 = (v9390 * v9386)
   t71 = (v9401 >> 0x3c)
   t72 = (v9410 >> 0x20)
   t73 = zext<?>(v9421)
   t74 = (v9414 >> (zext<64>(extract<7:0>(v9403)) & 0x3f))
   t75 = zext<?>(v9432)
   t76 = zext<?>(v9435)
   t77 = (v9424 ^ v9397)
   t78 = (v9456 * v9386)
   t79 = (v9463 ^ v9103)
   t80 = (v9485 - v9233)
   t81 = (v9487 - v9252)
   t82 = (v9516 + v9508)
   t83 = (v9518 * v9443)
   t84 = concat(extract<63:8>(v9443), 0x0)
   t85 = zext<?>(v9750)
   t86 = concat(extract<63:8>(v9751), 0x0)
   t87 = (v9760 + v9744)
   t88 = (v9762 + v9495)
   t89 = (v9778 - v9770)
   t90 = (v9996 - v9744)
   t91 = (v10020 + v10012)
   t92 = (v9770 + v7809)
   t93 = (v10046 + v10038)
   t94 = (v10118 * v10177)
   t95 = (v10207 - v10083)
   t96 = (v10217 + v10209)
   t97 = (v10219 * v10177)
   t98 = (v10229 + v10237)
   t99 = (v10256 | v9265)
  t100 = concat(0x7b567b3d614329, ((v10263 == 0) ? 0x1 : 0x0))
  t101 = concat(0x7b567b3d614329, (((v10263 == 0) ? 0x1 : 0x0) & 0x5a))
  t102 = zext<?>(v10282)
  t103 = (v10294 * v10285)
  t104 = (v10298 + v7345)
  t105 = (v10371 * v10177)
  t106 = (v10632 * v6844)
  t107 = (v10634 * v10285)
  t108 = (v10638 + v7023)
  t109 = (v10652 * v10177)
  t110 = (v10940 + v9467)
  t111 = (v10948 - v10968)
  t112 = (v10988 + v10980)
  t113 = (v10990 * v10998)
  t114 = (v11000 + v10972)
  t115 = (v10910 - v11004)
  t116 = (v11318 * v10998)
  t117 = (v11308 - v11326)
  t118 = (v11338 + v11330)
  t119 = (v11358 + v11352)
  t120 = (v11394 + v11326)
  t121 = (v11426 + v11418)
  t122 = (v11428 + v10783)
  t123 = (v11612 * v11610)
  t124 = (v11618 >> 0x20)
  t125 = (v11627 >> 0x3c)
  t126 = (v11620 >> (zext<64>(extract<7:0>(v11629)) & 0x3f))
  t127 = (v11636 ^ v11614)
  t128 = (v11645 * v11610)
  t129 = (v11652 ^ v11606)
  t130 = (v11608 << 0x30)
  t131 = (v11663 | v11502)
  t132 = (v11677 * v11656)
  t133 = -(v11679)
  t134 = (v11695 * v11656)
  t135 = (v11701 ^ v11606)
  t136 = (v11703 ^ v11697)
  t137 = (v11717 * v11656)
  t138 = (v11723 - v11719)
  t139 = (v11789 * v11787)
  t140 = (v11795 >> 0x20)
  t141 = (v11804 >> 0x3c)
  t142 = (v11797 >> (zext<64>(extract<7:0>(v11806)) & 0x3f))
  t143 = (v11813 ^ v11791)
  t144 = (v11820 * v11787)
  t145 = (v11827 ^ v11785)
  t146 = (v11838 * v11831)
  t147 = (v11844 ^ v11840)
  t148 = (v11853 * v11831)
  t149 = (v11859 ^ v11855)
  t150 = (v11868 * v11831)
  t151 = (v11874 ^ v11870)
  t152 = (v11893 * v11783)
  t153 = extract<127:64>((zext<?>(v11893) * zext<?>(v11783)))
  t154 = extract<63:0>(bvudiv(concat(v11896, v11895), 0x0))
  t155 = extract<63:0>(bvurem(concat(v11896, v11895), 0x0))
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v5875)
  t241 = extract<55:48>(v5875)
  t242 = extract<47:40>(v5875)
  t243 = extract<39:32>(v5875)
  t244 = extract<31:24>(v5875)
  t245 = extract<23:16>(v5875)
  t246 = extract<15:8>(v5875)
  t247 = extract<63:56>(v6815)
  t248 = extract<55:48>(v6815)
  t249 = extract<47:40>(v6815)
  t250 = extract<39:32>(v6815)
  t251 = extract<31:24>(v6815)
  t252 = extract<23:16>(v6815)
  t253 = extract<15:8>(v6815)
  t254 = extract<63:56>(v6844)
  t255 = extract<55:48>(v6844)
  t256 = extract<47:40>(v6844)
  t257 = extract<39:32>(v6844)
  t258 = extract<31:24>(v6844)
  t259 = extract<23:16>(v6844)
  t260 = extract<15:8>(v6844)
  t261 = (v6872 - v6863)
  t262 = extract<31:0>(v6881)
  t263 = (v6896 + zext<?>(v6890))
  t264 = extract<63:56>(v7023)
  t265 = extract<55:48>(v7023)
  t266 = extract<47:40>(v7023)
  t267 = extract<39:32>(v7023)
  t268 = extract<31:24>(v7023)
  t269 = extract<23:16>(v7023)
  t270 = extract<15:8>(v7023)
  t271 = (v7055 - 0x14)
  t272 = (extract<31:0>(v7040) + zext<?>(v7064))
  t273 = (v7126 - 0x38)
  t274 = (extract<31:0>(v6881) + zext<?>(v7135))
  t275 = extract<63:56>(v7822)
  t276 = extract<55:48>(v7822)
  t277 = extract<47:40>(v7822)
  t278 = extract<39:32>(v7822)
  t279 = extract<31:24>(v7822)
  t280 = extract<23:16>(v7822)
  t281 = extract<15:8>(v7822)
  t282 = extract<63:56>(v7835)
  t283 = extract<55:48>(v7835)
  t284 = extract<47:40>(v7835)
  t285 = extract<39:32>(v7835)
  t286 = extract<31:24>(v7835)
  t287 = extract<23:16>(v7835)
  t288 = extract<15:8>(v7835)
  t289 = extract<63:56>(v7848)
  t290 = extract<55:48>(v7848)
  t291 = extract<47:40>(v7848)
  t292 = extract<39:32>(v7848)
  t293 = extract<31:24>(v7848)
  t294 = extract<23:16>(v7848)
  t295 = extract<15:8>(v7848)
  t296 = extract<63:56>(v7874)
  t297 = extract<55:48>(v7874)
  t298 = extract<47:40>(v7874)
  t299 = extract<39:32>(v7874)
  t300 = extract<31:24>(v7874)
  t301 = extract<23:16>(v7874)
  t302 = extract<15:8>(v7874)
  t303 = extract<31:0>(v8985)
  t304 = extract<31:0>(v9057)
  t305 = extract<31:0>(v9131)
  t306 = extract<63:56>(v9265)
  t307 = extract<55:48>(v9265)
  t308 = extract<47:40>(v9265)
  t309 = extract<39:32>(v9265)
  t310 = extract<31:24>(v9265)
  t311 = extract<23:16>(v9265)
  t312 = extract<15:8>(v9265)
  t313 = extract<31:0>(v9302)
  t314 = extract<63:56>(v9364)
  t315 = extract<55:48>(v9364)
  t316 = extract<47:40>(v9364)
  t317 = extract<39:32>(v9364)
  t318 = extract<31:24>(v9364)
  t319 = extract<23:16>(v9364)
  t320 = extract<15:8>(v9364)
  t321 = extract<31:0>(v9403)
  t322 = (((v9270 == 1) ? 0x1 : 0x0) & 0x1)
  t323 = zext<?>(v9431)
  t324 = (extract<31:0>(v9384) & v9432)
  t325 = extract<63:56>(v9436)
  t326 = extract<55:48>(v9436)
  t327 = extract<47:40>(v9436)
  t328 = extract<39:32>(v9436)
  t329 = extract<31:24>(v9435)
  t330 = extract<23:16>(v9435)
  t331 = extract<15:8>(v9435)
  t332 = extract<63:56>(v9467)
  t333 = extract<55:48>(v9467)
  t334 = extract<47:40>(v9467)
  t335 = extract<39:32>(v9467)
  t336 = extract<31:24>(v9467)
  t337 = extract<23:16>(v9467)
  t338 = extract<15:8>(v9467)
  t339 = extract<31:0>(v9748)
  t340 = extract<63:56>(v10060)
  t341 = extract<55:48>(v10060)
  t342 = extract<47:40>(v10060)
  t343 = extract<39:32>(v10060)
  t344 = extract<31:24>(v10060)
  t345 = extract<23:16>(v10060)
  t346 = extract<15:8>(v10060)
  t347 = extract<63:56>(v10188)
  t348 = extract<55:48>(v10188)
  t349 = extract<47:40>(v10188)
  t350 = extract<39:32>(v10188)
  t351 = extract<31:24>(v10188)
  t352 = extract<23:16>(v10188)
  t353 = extract<15:8>(v10188)
  t354 = (((v10263 == 0) ? 0x1 : 0x0) & 0x5a)
  t355 = zext<?>(v10281)
  t356 = extract<63:56>(v10383)
  t357 = extract<55:48>(v10383)
  t358 = extract<47:40>(v10383)
  t359 = extract<39:32>(v10383)
  t360 = extract<31:24>(v10383)
  t361 = extract<23:16>(v10383)
  t362 = extract<15:8>(v10383)
  t363 = extract<63:56>(v10783)
  t364 = extract<55:48>(v10783)
  t365 = extract<47:40>(v10783)
  t366 = extract<39:32>(v10783)
  t367 = extract<31:24>(v10783)
  t368 = extract<23:16>(v10783)
  t369 = extract<15:8>(v10783)
  t370 = extract<63:56>(v10796)
  t371 = extract<55:48>(v10796)
  t372 = extract<47:40>(v10796)
  t373 = extract<39:32>(v10796)
  t374 = extract<31:24>(v10796)
  t375 = extract<23:16>(v10796)
  t376 = extract<15:8>(v10796)
  t377 = extract<63:56>(v10241)
  t378 = extract<55:48>(v10241)
  t379 = extract<47:40>(v10241)
  t380 = extract<39:32>(v10241)
  t381 = extract<31:24>(v10241)
  t382 = extract<23:16>(v10241)
  t383 = extract<15:8>(v10241)
  t384 = extract<63:56>(v10302)
  t385 = extract<55:48>(v10302)
  t386 = extract<47:40>(v10302)
  t387 = extract<39:32>(v10302)
  t388 = extract<31:24>(v10302)
  t389 = extract<23:16>(v10302)
  t390 = extract<15:8>(v10302)
  t391 = extract<63:56>(v10831)
  t392 = extract<55:48>(v10831)
  t393 = extract<47:40>(v10831)
  t394 = extract<39:32>(v10831)
  t395 = extract<31:24>(v10831)
  t396 = extract<23:16>(v10831)
  t397 = extract<15:8>(v10831)
  t398 = extract<63:56>(v10642)
  t399 = extract<55:48>(v10642)
  t400 = extract<47:40>(v10642)
  t401 = extract<39:32>(v10642)
  t402 = extract<31:24>(v10642)
  t403 = extract<23:16>(v10642)
  t404 = extract<15:8>(v10642)
  t405 = extract<63:56>(v10664)
  t406 = extract<55:48>(v10664)
  t407 = extract<47:40>(v10664)
  t408 = extract<39:32>(v10664)
  t409 = extract<31:24>(v10664)
  t410 = extract<23:16>(v10664)
  t411 = extract<15:8>(v10664)
  t412 = extract<63:56>(v11026)
  t413 = extract<55:48>(v11026)
  t414 = extract<47:40>(v11026)
  t415 = extract<39:32>(v11026)
  t416 = extract<31:24>(v11026)
  t417 = extract<23:16>(v11026)
  t418 = extract<15:8>(v11026)
  t419 = extract<63:56>(v11484)
  t420 = extract<55:48>(v11484)
  t421 = extract<47:40>(v11484)
  t422 = extract<39:32>(v11484)
  t423 = extract<31:24>(v11484)
  t424 = extract<23:16>(v11484)
  t425 = extract<15:8>(v11484)
  t426 = extract<63:56>(v11492)
  t427 = extract<55:48>(v11492)
  t428 = extract<47:40>(v11492)
  t429 = extract<39:32>(v11492)
  t430 = extract<31:24>(v11492)
  t431 = extract<23:16>(v11492)
  t432 = extract<15:8>(v11492)
  t433 = extract<63:56>(v11524)
  t434 = extract<55:48>(v11524)
  t435 = extract<47:40>(v11524)
  t436 = extract<39:32>(v11524)
  t437 = extract<31:24>(v11524)
  t438 = extract<23:16>(v11524)
  t439 = extract<15:8>(v11524)
  t440 = extract<63:56>(v11522)
  t441 = extract<55:48>(v11522)
  t442 = extract<47:40>(v11522)
  t443 = extract<39:32>(v11522)
  t444 = extract<31:24>(v11522)
  t445 = extract<23:16>(v11522)
  t446 = extract<15:8>(v11522)
  t447 = extract<63:56>(v11606)
  t448 = extract<55:48>(v11606)
  t449 = extract<47:40>(v11606)
  t450 = extract<39:32>(v11606)
  t451 = extract<31:24>(v11606)
  t452 = extract<23:16>(v11606)
  t453 = extract<15:8>(v11606)
  t454 = extract<63:56>(v11643)
  t455 = extract<55:48>(v11643)
  t456 = extract<47:40>(v11643)
  t457 = extract<39:32>(v11643)
  t458 = extract<31:24>(v11643)
  t459 = extract<23:16>(v11643)
  t460 = extract<15:8>(v11643)
  t461 = extract<63:56>(v11656)
  t462 = extract<55:48>(v11656)
  t463 = extract<47:40>(v11656)
  t464 = extract<39:32>(v11656)
  t465 = extract<31:24>(v11656)
  t466 = extract<23:16>(v11656)
  t467 = extract<15:8>(v11656)
  t468 = (v11861 & v11846)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427e2387: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141245efb: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x141245f03: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x141245f15: mov r9, rax
    r9 = v2829;

    // 0x141245f18: mov rbx, rax
    rbx = v2829;

    // 0x141245f22: mov rsi, r9
    rsi = v2846;

    // 0x141245f32: mov rax, r9
    rax = v2846;

    // 0x141245f49: mov r11, rbx
    r11 = v2837;

    // 0x141245f53: mov rsi, r11
    rsi = v2907;

    // 0x141245f5a: mov r8, r11
    r8 = v2907;

    // 0x141245f8a: mov r10, rbx
    r10 = v2837;

    // 0x141245f94: mov rsi, r10
    rsi = v2991;

    // 0x141245f9b: mov r11, r10
    r11 = v2991;

    // 0x141245fe0: mov rax, rbx
    rax = v2837;

    // 0x141245feb: mov r11, rbx
    r11 = v2837;

    // 0x141245ff5: mov rsi, r11
    rsi = v3105;

    // 0x141245ffc: mov rbx, r11
    rbx = v3105;

    // 0x141246009: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141246045: mov r9, rax
    r9 = v3083;

    // 0x14124604f: mov rax, rcx
    rax = v3203;

    // 0x141246052: mov rsi, r9
    rsi = v3214;

    // 0x141246059: mov r10, r9
    r10 = v3214;

    // 0x1412460cb: mov rax, r15
    rax = v3138;

    // 0x1412460ce: mov r9, r15
    r9 = v3138;

    // 0x1412460d1: xor r9, r10
    r9 = v3356;

    // 0x1412460d8: mov rsi, r9
    rsi = v3369;

    // 0x1412460e8: mov r8, r9
    r8 = v3369;

    // 0x141246102: xor r15, r11
    r15 = v3426;

    // 0x141246109: mov rsi, r15
    rsi = v3435;

    // 0x141246110: mov r9, r15
    r9 = v3435;

    // 0x14124611a: shr r9, cl
    r9 = v3452;

    // 0x141246135: mov r11, rax
    r11 = v3358;

    // 0x141246138: mov r13, rax
    r13 = v3358;

    // 0x14124613b: xor r11, r10
    r11 = v3490;

    // 0x141246142: mov rsi, r11
    rsi = v3503;

    // 0x141246149: mov r15, r11
    r15 = v3503;

    // 0x14124618e: sub r8, rdi
    r8 = v3592;

    // 0x141246191: imul r8, rax
    r8 = v3594;

    // 0x1412461a6: mov r15, r13
    r15 = v3494;

    // 0x1412461a9: mov rbp, r13
    rbp = v3494;

    // 0x1412461b1: xor r15, r11
    r15 = v3615;

    // 0x1412461b8: mov rsi, r15
    rsi = v3639;

    // 0x1412461bf: mov r13, r12
    r13 = v2673;

    // 0x1412461c7: mov r12, r15
    r12 = v3639;

    // 0x1412461d1: shr r12, cl
    r12 = v3669;

    // 0x1412461fd: mov r11, rbp
    r11 = v3619;

    // 0x141246200: xor r11, r10
    r11 = v3729;

    // 0x141246207: mov rsi, r11
    rsi = v3740;

    // 0x14124620e: mov r15, r11
    r15 = v3740;

    // 0x141246237: add r8, rdi
    r8 = v3602;

    // 0x14124623a: mov rcx, r15
    rcx = v3804;

    // 0x141246263: mov rdi, qword ptr [r13 + 0x1a8]
    rdi = v2755;

    // 0x141246274: mov rbx, rdi
    rbx = v3873;

    // 0x14124627e: mov rsi, rbx
    rsi = v3886;

    // 0x14124628e: mov r10, rbx
    r10 = v3886;

    // 0x14124629b: add r9, r8
    r9 = v3822;

    // 0x1412462af: mov r11, rdi
    r11 = v3873;

    // 0x1412462b9: mov rsi, r11
    rsi = v3966;

    // 0x1412462c0: mov rbx, r11
    rbx = v3966;

    // 0x1412462ee: mov rbx, rdi
    rbx = v3873;

    // 0x1412462f8: mov rsi, rbx
    rsi = v4037;

    // 0x1412462ff: mov r15, rbx
    r15 = v4037;

    // 0x141246330: mov rbx, rdi
    rbx = v3873;

    // 0x14124633a: mov rsi, rbx
    rsi = v4115;

    // 0x141246341: mov r15, rbx
    r15 = v4115;

    // 0x14124639d: mov r8, rdi
    r8 = v3873;

    // 0x1412463a7: mov rsi, r8
    rsi = v4253;

    // 0x1412463ae: mov r11, r8
    r11 = v4253;

    // 0x1412463c8: mov r13, rdi
    r13 = v3873;

    // 0x1412463d2: mov rsi, r13
    rsi = v4304;

    // 0x1412463d9: mov r8, r13
    r8 = v4304;

    // 0x1412463fe: mov r13, rdi
    r13 = v3873;

    // 0x141246408: mov rsi, r13
    rsi = v4370;

    // 0x14124640f: mov r15, r13
    r15 = v4370;

    // 0x14124643d: mov r12, rdi
    r12 = v3873;

    // 0x141246447: mov rsi, r12
    rsi = v4441;

    // 0x14124644e: mov r13, r12
    r13 = v4441;

    // 0x14124649d: mov rsi, rdi
    rsi = v4542;

    // 0x1412464a4: mov r8, rdi
    r8 = v4542;

    // 0x1412464cb: mov rcx, r8
    rcx = v4606;

    // 0x1412464d1: mov r8, qword ptr [rsp + 0x18]
    r8 = v4218;

    // 0x1412464d6: sub rcx, r8
    rcx = v4626;

    // 0x141246506: mov rax, qword ptr [rsp + 0x38]
    rax = v3494;

    // 0x14124650b: mov r10, rax
    r10 = v4679;

    // 0x14124650e: xor r10, r15
    r10 = v4677;

    // 0x141246515: mov rdx, r10
    rdx = v4690;

    // 0x14124652c: mov r11, r10
    r11 = v4690;

    // 0x141246537: shr r11, cl
    r11 = v4728;

    // 0x141246547: mov r13, rax
    r13 = v4679;

    // 0x14124654a: xor r13, r12
    r13 = v4751;

    // 0x141246551: mov rdx, r13
    rdx = v4762;

    // 0x141246558: mov r10, r13
    r10 = v4762;

    // 0x14124656a: xor r10, r13
    r10 = v4762;

    // 0x14124657e: mov r13, rax
    r13 = v4679;

    // 0x141246581: xor r13, r12
    r13 = v4817;

    // 0x141246588: mov rdx, r13
    rdx = v4828;

    // 0x14124658f: mov r15, r13
    r15 = v4828;

    // 0x1412465aa: xor r15, r13
    r15 = v4828;

    // 0x1412465be: mov r12, rax
    r12 = v4679;

    // 0x1412465c1: xor r12, r11
    r12 = v4888;

    // 0x1412465c8: mov rdx, r12
    rdx = v4899;

    // 0x1412465cf: mov r13, r12
    r13 = v4899;

    // 0x1412465ed: xor r13, r12
    r13 = v4899;

    // 0x14124660b: add r11, qword ptr [rsp + 8]
    r11 = v3936;

    // 0x141246632: mov rax, qword ptr [rsp + 0x40]
    rax = v2673;

    // 0x141246637: mov rdi, qword ptr [rax + 0x198]
    rdi = v2729;

    // 0x141246648: mov rdx, rdi
    rdx = v5032;

    // 0x141246652: mov r13, rdx
    r13 = v5045;

    // 0x141246659: mov r12, rdx
    r12 = v5045;

    // 0x141246672: mov rbp, rdi
    rbp = v5032;

    // 0x14124667c: mov r10, rbp
    r10 = v5089;

    // 0x141246683: mov r13, rbp
    r13 = v5089;

    // 0x141246699: xor r13, rbp
    r13 = v5089;

    // 0x1412466ad: mov rsi, rdi
    rsi = v5032;

    // 0x1412466b7: mov rdx, rsi
    rdx = v5162;

    // 0x1412466be: mov r10, rsi
    r10 = v5162;

    // 0x1412466d9: xor r10, rsi
    r10 = v5162;

    // 0x1412466e3: mov rax, rdi
    rax = v5032;

    // 0x1412466f7: mov rdx, rax
    rdx = v5233;

    // 0x1412466fe: mov rsi, rax
    rsi = v5233;

    // 0x14124671c: xor rsi, rax
    rsi = v5233;

    // 0x14124674c: mov rsi, rdi
    rsi = v5032;

    // 0x141246756: mov rdx, rsi
    rdx = v5345;

    // 0x14124675d: mov r10, rsi
    r10 = v5345;

    // 0x14124676b: xor r10, rsi
    r10 = v5345;

    // 0x141246775: mov rax, r10
    rax = v5389;

    // 0x14124677d: sub rax, r8
    rax = v5398;

    // 0x141246780: sub rax, r9
    rax = v5406;

    // 0x141246783: sub rax, r15
    rax = v5414;

    // 0x141246793: mov r12, qword ptr [rsp + 0x40]
    r12 = v2673;

    // 0x141246798: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412467a4: add r11, r15
    r11 = v5455;

    // 0x1412467b4: mov rax, rbx
    rax = v5327;

    // 0x1412467c0: add rdx, rcx
    rdx = v5473;

    // 0x1412467c3: mov r11, rdx
    r11 = v5498;

    // 0x1412467d7: mov r14, qword ptr [rsp + 0x20]
    r14 = v4205;

    // 0x1412467e1: mov rdx, qword ptr [rsp + 0x28]
    rdx = v5002;

    // 0x1412467f0: mov r8, qword ptr [rsp + 0x60]
    r8 = v3775;

    // 0x1412467f5: or rsi, r8
    rsi = v5563;

    // 0x1412467f8: or rsi, rax
    rsi = v5481;

    // 0x1412467fb: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4577;

    // 0x141246800: or rsi, rdx
    rsi = v5579;

    // 0x14124681b: add r9, rcx
    r9 = v5594;

    // 0x14124681e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141246840: mov rbx, qword ptr [rsp + 0x70]
    rbx = v3174;

    // 0x14124684a: mov rcx, qword ptr [rsp + 0x78]
    rcx = v3068;

    // 0x14124684f: mov rax, qword ptr [rsp + 0x48]
    rax = v3574;

    // 0x141246854: or rcx, rax
    rcx = v5652;

    // 0x141246864: mov r11, rdi
    r11 = v5032;

    // 0x14124686b: or rbx, r8
    rbx = v5663;

    // 0x14124686e: mov r13, qword ptr [rsp + 0x38]
    r13 = v3494;

    // 0x141246873: lea r9, [r11 + r13]
    r9 = v5674;

    // 0x141246877: imul rbx, r9
    rbx = v5687;

    // 0x141246889: add r15, rbx
    r15 = v5689;

    // 0x141246896: mov rbx, rdi
    rbx = v5032;

    // 0x1412468a6: mov r15, qword ptr [rsp + 0x80]
    r15 = v2837;

    // 0x1412468b6: add r15, r11
    r15 = v5758;

    // 0x1412468b9: add r13, r11
    r13 = v5740;

    // 0x1412468c0: add rbx, r15
    rbx = v5782;

    // 0x1412468c3: sub r9, r15
    r9 = v5748;

    // 0x1412468c6: sub r13, r15
    r13 = v5774;

    // 0x1412468c9: mov r11, r13
    r11 = v5802;

    // 0x1412468cc: mov rbp, qword ptr [rsp + 0x28]
    rbp = v5002;

    // 0x1412468d5: add rbx, r9
    rbx = v5814;

    // 0x1412468d8: sub r11, r9
    r11 = v5810;

    // 0x1412468db: mov rdx, qword ptr [rsp + 0x50]
    rdx = v5327;

    // 0x1412468e4: add r11, rbx
    r11 = v5818;

    // 0x141246907: add rsi, r9
    rsi = v5865;

    // 0x14124690a: imul rsi, qword ptr [r12 + 0x120]
    rsi = t1;

    // 0x141246925: imul r11, rax
    r11 = v5890;

    // 0x141246933: imul rsi, rax
    rsi = v5896;

    // 0x141246951: mov r14, rdi
    r14 = v5032;

    // 0x141246965: mov r13, r14
    r13 = v5951;

    // 0x1412469a8: sub rsi, r9
    rsi = v5898;

    // 0x1412469ab: add r9, r11
    r9 = v5892;

    // 0x1412469b1: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4205;

    // 0x1412469ba: sub rsi, rbx
    rsi = v6047;

    // 0x1412469bd: add r9, rbx
    r9 = v6055;

    // 0x1412469c0: mov rdi, rsi
    rdi = v6077;

    // 0x1412469c3: mov rax, qword ptr [rsp + 0x30]
    rax = v4577;

    // 0x1412469cc: sub rsi, rdi
    rsi = v6077;

    // 0x1412469cf: add r9, rdi
    r9 = v6085;

    // 0x1412469df: mov r15, rbp
    r15 = v5812;

    // 0x1412469e6: sub rsi, rdi
    rsi = v6101;

    // 0x1412469e9: add r9, rdi
    r9 = v6109;

    // 0x1412469f9: mov r13, rdx
    r13 = v5834;

    // 0x141246a00: add rdi, rsi
    rdi = v6151;

    // 0x141246a0b: mov rdx, qword ptr [rsp + 0x10]
    rdx = v5442;

    // 0x141246a10: mov rsi, qword ptr [rsp + 8]
    rsi = v5604;

    // 0x141246a2f: mov rbp, qword ptr [rsp + 0x48]
    rbp = v3574;

    // 0x141246a34: imul r11, rbp
    r11 = v6206;

    // 0x141246a42: imul rsi, rbp
    rsi = v6214;

    // 0x141246a57: sub rsi, rdi
    rsi = v6216;

    // 0x141246a5a: add rdi, r11
    rdi = v6210;

    // 0x141246a64: sub rsi, r9
    rsi = v6234;

    // 0x141246a67: add rdi, r9
    rdi = v6242;

    // 0x141246a6a: mov r9, rsi
    r9 = v6262;

    // 0x141246a71: sub rsi, r9
    rsi = v6262;

    // 0x141246a74: add rdi, r9
    rdi = v6270;

    // 0x141246a88: sub rsi, r9
    rsi = v6284;

    // 0x141246a8b: add rdi, r9
    rdi = v6292;

    // 0x141246a9f: add r9, rsi
    r9 = v6332;

    // 0x141246aaa: mov r11, qword ptr [rsp + 0x98]
    r11 = v2962;

    // 0x141246ac3: imul rsi, rbp
    rsi = v6369;

    // 0x141246aca: mov rcx, qword ptr [rsp + 0x88]
    rcx = v3804;

    // 0x141246ae6: mov r14, r8
    r14 = v5563;

    // 0x141246ae9: mov rcx, qword ptr [rsp + 0x58]
    rcx = v4606;

    // 0x141246af1: mov rbx, r11
    rbx = v6381;

    // 0x141246af4: sub rcx, rdi
    rcx = v6417;

    // 0x141246b0e: add rsi, rdi
    rsi = v6445;

    // 0x141246b11: add rsi, r11
    rsi = v6465;

    // 0x141246b14: sub r10, rdi
    r10 = v6453;

    // 0x141246b28: sub r10, r11
    r10 = v6481;

    // 0x141246b2b: sub r10, rdi
    r10 = v6503;

    // 0x141246b3b: add rdi, rsi
    rdi = v6473;

    // 0x141246b4f: add rsi, r8
    rsi = v6539;

    // 0x141246b75: add rdi, rsi
    rdi = v6578;

    // 0x141246b94: mov rbx, qword ptr [rsp + 0x90]
    rbx = v3301;

    // 0x141246baa: add rdi, rdx
    rdi = v6615;

    // 0x141246bad: imul rdi, rbp
    rdi = v6617;

    // 0x141246bc5: sub rdx, r8
    rdx = v6629;

    // 0x141246bdb: sub rdx, r9
    rdx = v6651;

    // 0x141246be6: sub rdx, r10
    rdx = v6673;

    // 0x141246bfe: sub rdx, r11
    rdx = v6687;

    // 0x141246c08: add rbx, qword ptr [rsp + 8]
    rbx = v5604;

    // 0x141246c10: add rbx, r8
    rbx = v6741;

    // 0x141246c13: add rbx, r9
    rbx = v6749;

    // 0x141246c16: add rbx, r10
    rbx = v6757;

    // 0x141246c19: add rbx, r11
    rbx = v6765;

    // 0x141246c1c: add rbx, rdx
    rbx = v6773;

    // 0x141246c38: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6820;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5875;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6586;

    // 0x1418a23a5: mov rax, rcx
    rax = v6842;

    // 0x1418a23a8: and rax, r10
    rax = t2;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t3;

    // 0x1418a23af: and rdx, r10
    rdx = t4;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6842;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t5;

    // 0x1418a23bc: mov esi, r13d
    rsi = t6;

    // 0x1418a23bf: adc esi, 0
    rsi = t7;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t8;

    // 0x1418a23c6: or rsi, rdx
    rsi = t9;

    // 0x1418a23d6: seta dl
    rdx = t10;

    // 0x1418a240c: mov rdx, r9
    rdx = v6977;

    // 0x1418a240f: sub rdx, rsi
    rdx = t11;

    // 0x1418a2433: imul rdx, rdi
    rdx = t12;

    // 0x1418a243e: mov r11, rdx
    r11 = v7023;

    // 0x1418a2441: shr r11, 0x25
    r11 = t13;

    // 0x1418a2445: add rdx, 0x14
    rdx = t14;

    // 0x1418a2449: and rdx, r10
    rdx = t15;

    // 0x1418a2450: adc r11d, 0
    r11 = t16;

    // 0x1418a2454: shl r11, 0x25
    r11 = t17;

    // 0x1418a2458: or r11, rdx
    r11 = t18;

    // 0x1418a245b: mov rdx, r9
    rdx = v6977;

    // 0x1418a245e: sub rdx, r11
    rdx = t19;

    // 0x1418a2469: add rcx, 0x38
    rcx = t20;

    // 0x1418a246d: and rcx, r10
    rcx = t21;

    // 0x1418a2474: adc r13d, 0
    r13 = t22;

    // 0x1418a2478: shl r13, 0x25
    r13 = t23;

    // 0x1418a247c: or r13, rcx
    r13 = t24;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6977;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7177;

    // 0x1418a24b4: add r14, r8
    r14 = v7209;

    // 0x1418a24e9: add r8, rdx
    r8 = v7267;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6977;

    // 0x1418a24f6: sub rcx, r13
    rcx = t25;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5628;

    // 0x1418a2525: mov rdx, r8
    rdx = v7345;

    // 0x1418a2574: mov rdi, rax
    rdi = v7464;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6551;

    // 0x1418a258d: mov r12, r14
    r12 = v7474;

    // 0x1418a2597: mov rdx, r12
    rdx = v7498;

    // 0x1418a25a5: mov r15, r12
    r15 = v7498;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7474;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7578;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7578;

    // 0x1418a25fd: mov r8, r14
    r8 = v7474;

    // 0x1418a2607: mov rdx, r8
    rdx = v7644;

    // 0x1418a260e: mov r9, r8
    r9 = v7644;

    // 0x1418a2663: mov rdx, r14
    rdx = v7474;

    // 0x1418a266d: mov r8, rdx
    r8 = v7774;

    // 0x1418a2674: mov r9, rdx
    r9 = v7774;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5440;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5506;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5840;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6165;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6344;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6989;

    // 0x1418a2714: mov rdx, r14
    rdx = v7974;

    // 0x1418a271b: mov r8, r14
    r8 = v7974;

    // 0x1418a275d: mov rsi, r10
    rsi = v7900;

    // 0x1418a2760: mov r15, r10
    r15 = v7900;

    // 0x1418a276a: mov rdx, r15
    rdx = v8083;

    // 0x1418a2771: mov r10, r15
    r10 = v8083;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7103;

    // 0x1418a2797: mov r8, rsi
    r8 = v8072;

    // 0x1418a279a: mov r12, rsi
    r12 = v8072;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8144;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8144;

    // 0x1418a27d3: mov r8, r12
    r8 = v8135;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8217;

    // 0x1418a27e4: mov r9, r8
    r9 = v8217;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8252;

    // 0x1418a2835: mov r8, r12
    r8 = v8135;

    // 0x1418a283f: mov rdx, r8
    rdx = v8330;

    // 0x1418a2846: mov r9, r8
    r9 = v8330;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7708;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6857;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7315;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7861;

    // 0x1418a28b9: mov r8, r10
    r8 = v8484;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8482;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8495;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8495;

    // 0x1418a28ef: mov r9, r10
    r9 = v8484;

    // 0x1418a28f2: xor r9, r8
    r9 = v8556;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8567;

    // 0x1418a2900: mov rsi, r9
    rsi = v8567;

    // 0x1418a292e: mov r8, r10
    r8 = v8484;

    // 0x1418a2931: mov r11, r10
    r11 = v8484;

    // 0x1418a2934: xor r8, rdi
    r8 = v8627;

    // 0x1418a293b: mov rdx, r8
    rdx = v8640;

    // 0x1418a2942: mov r10, r8
    r10 = v8640;

    // 0x1418a297c: mov r13, r14
    r13 = v8444;

    // 0x1418a297f: sub rdi, r14
    rdi = v8722;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8726;

    // 0x1418a2997: mov r10, r11
    r10 = v8631;

    // 0x1418a299a: mov r14, r11
    r14 = v8631;

    // 0x1418a299d: xor r10, r9
    r10 = v8747;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8760;

    // 0x1418a29ab: mov r11, r10
    r11 = v8760;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8835;

    // 0x1418a29e7: mov r9, r14
    r9 = v8751;

    // 0x1418a29ea: xor r9, r8
    r9 = v8841;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8852;

    // 0x1418a29f8: mov r11, r9
    r11 = v8852;

    // 0x1418a2a1d: add rdi, r13
    rdi = v8734;

    // 0x1418a2a20: mov rax, r11
    rax = v8914;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8960;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7835;

    // 0x1418a2a48: mov r9, r14
    r9 = v8968;

    // 0x1418a2a4b: xor r9, r8
    r9 = t26;

    // 0x1418a2a4e: imul r9, r8
    r9 = t27;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8979;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t28;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8979;

    // 0x1418a2a65: shr rsi, cl
    rsi = t29;

    // 0x1418a2a68: mov ecx, edx
    rcx = t30;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t31;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8932;

    // 0x1418a2a70: mov r11, r10
    r11 = v9030;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8968;

    // 0x1418a2a80: xor rbx, r10
    rbx = t32;

    // 0x1418a2a83: imul rbx, r10
    rbx = t33;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9051;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t34;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9051;

    // 0x1418a2a93: shr rdi, cl
    rdi = t35;

    // 0x1418a2a96: mov ecx, edx
    rcx = t36;

    // 0x1418a2a98: shr rdi, cl
    rdi = t37;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t38;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t39;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t40;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t41;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t42;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8968;

    // 0x1418a2ab9: xor r9, r8
    r9 = t43;

    // 0x1418a2abc: imul r9, r8
    r9 = t44;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9125;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t45;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9125;

    // 0x1418a2acc: shr r10, cl
    r10 = t46;

    // 0x1418a2acf: mov ecx, edx
    rcx = t47;

    // 0x1418a2ad1: shr r10, cl
    r10 = t48;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t49;

    // 0x1418a2ae1: xor r10, r9
    r10 = t50;

    // 0x1418a2ae4: imul r10, r8
    r10 = t51;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t52;

    // 0x1418a2af5: xor rdx, r10
    rdx = t53;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9188;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8457;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t54;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9038;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9225;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9248;

    // 0x1418a2b31: or r8, rcx
    r8 = t55;

    // 0x1418a2b3b: sete bl
    rbx = t56;

    // 0x1418a2b48: mov r8, r14
    r8 = v8968;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t57;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t58;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9296;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t59;

    // 0x1418a2b59: mov r9, r8
    r9 = v9296;

    // 0x1418a2b5e: shr r9, cl
    r9 = t60;

    // 0x1418a2b61: mov ecx, edx
    rcx = t61;

    // 0x1418a2b63: shr r9, cl
    r9 = t62;

    // 0x1418a2b66: xor r9, r8
    r9 = t63;

    // 0x1418a2b69: imul r9, rsi
    r9 = t64;

    // 0x1418a2b6d: and bl, r10b
    rbx = t65;

    // 0x1418a2b70: xor r9, rdi
    r9 = t66;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t67;

    // 0x1418a2b89: sete cl
    rcx = t68;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9382;

    // 0x1418a2b99: mov r8, r14
    r8 = v8968;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t69;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t70;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9397;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t71;

    // 0x1418a2baa: mov r11, r8
    r11 = v9397;

    // 0x1418a2baf: shr r11, cl
    r11 = t72;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t73;

    // 0x1418a2bb4: shr r11, cl
    r11 = t74;

    // 0x1418a2bb7: movzx eax, bl
    rax = t75;

    // 0x1418a2bba: and r9d, eax
    r9 = t76;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9436;

    // 0x1418a2bc4: xor r11, r8
    r11 = t77;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t78;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t79;

    // 0x1418a2bd5: mov rax, r11
    rax = v9467;

    // 0x1418a2bd8: sub rax, r15
    rax = t80;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9233;

    // 0x1418a2be2: sub rax, r13
    rax = t81;

    // 0x1418a2bef: add r13, rax
    r13 = t82;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8135;

    // 0x1418a2bff: mov r8, r12
    r8 = v8135;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9539;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6857;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9539;

    // 0x1418a2c39: mov r8, r12
    r8 = v8135;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9613;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9613;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8135;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9684;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9684;

    // 0x1418a2cad: imul r13, r10
    r13 = t83;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t84;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t85;

    // 0x1418a2cb8: and dl, r15b
    rdx = t86;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9248;

    // 0x1418a2cbf: add rsi, r13
    rsi = t87;

    // 0x1418a2cc2: add rsi, r14
    rsi = t88;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t89;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9834;

    // 0x1418a2d02: mov r15, r12
    r15 = v9834;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7217;

    // 0x1418a2d56: mov r8, r11
    r8 = v9926;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9926;

    // 0x1418a2d7b: mov rax, r12
    rax = v9979;

    // 0x1418a2d86: sub rax, r13
    rax = t90;

    // 0x1418a2d89: sub rax, rdi
    rax = v10004;

    // 0x1418a2d96: add rcx, rax
    rcx = t91;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t92;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10030;

    // 0x1418a2daa: add rax, rsi
    rax = t93;

    // 0x1418a2db1: add rax, rcx
    rax = v10048;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6857;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9913;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7822;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10116;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9788;

    // 0x1418a2e00: or r9, r14
    r9 = v9961;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9436;

    // 0x1418a2e07: imul rax, r9
    rax = t94;

    // 0x1418a2e0b: add rax, rsi
    rax = v10184;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7835;

    // 0x1418a2e16: sub rax, rdx
    rax = t95;

    // 0x1418a2e23: add rsi, rax
    rsi = t96;

    // 0x1418a2e33: imul rsi, r9
    rsi = t97;

    // 0x1418a2e37: add r13, rsi
    r13 = t98;

    // 0x1418a2e3a: or r14, r8
    r14 = v10137;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9364;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t99;

    // 0x1418a2e4b: setne bl
    rbx = t100;

    // 0x1418a2e4e: or bl, dil
    rbx = t100;

    // 0x1418a2e51: and bl, r10b
    rbx = t101;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t102;

    // 0x1418a2e58: or r8, r14
    r8 = v10283;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t103;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t104;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9913;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10355;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7848;

    // 0x1418a2ea4: sub rax, r15
    rax = v10369;

    // 0x1418a2ea7: imul rax, r9
    rax = t105;

    // 0x1418a2eab: add rax, r15
    rax = v10379;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8135;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7861;

    // 0x1418a2ed9: add r15, r14
    r15 = v10406;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8383;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7286;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8306;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7945;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10461;

    // 0x1418a2f22: or rcx, rax
    rcx = v10468;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8709;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10482;

    // 0x1418a2f31: or rcx, rax
    rcx = v10475;

    // 0x1418a2f34: mov rax, r15
    rax = v10418;

    // 0x1418a2f37: imul rcx, r15
    rcx = v10418;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8118;

    // 0x1418a2f45: add rbx, r14
    rbx = v10515;

    // 0x1418a2f50: sub rax, rbx
    rax = v10537;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9436;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10553;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7887;

    // 0x1418a2f6a: add rsi, r14
    rsi = v10568;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v10572;

    // 0x1418a2f73: add rcx, rbx
    rcx = v10533;

    // 0x1418a2f76: sub rsi, rax
    rsi = v10588;

    // 0x1418a2f79: add rcx, rax
    rcx = v10562;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10620;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t106;

    // 0x1418a2f96: imul rsi, r8
    rsi = t107;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t108;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7874;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10650;

    // 0x1418a2fab: imul rax, r9
    rax = t109;

    // 0x1418a2faf: add rax, rdi
    rax = v10660;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10566;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10566;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7401;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7427;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7548;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v5440;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10060;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10188;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10383;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10910;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8424;

    // 0x1418a307a: add rdx, rsi
    rdx = v10903;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7809;

    // 0x1418a3081: mov rsi, r8
    rsi = v10936;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t110;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10484;

    // 0x1418a309f: imul rdi, r9
    rdi = v10958;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t111;

    // 0x1418a30b3: add rdi, rsi
    rdi = t112;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9436;

    // 0x1418a30ba: imul rdi, rax
    rdi = t113;

    // 0x1418a30be: add rdi, rdx
    rdi = t114;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t115;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9961;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11004;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7173;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10936;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11051;

    // 0x1418a30f8: add rsi, rcx
    rsi = v11047;

    // 0x1418a3108: imul rcx, r9
    rcx = v11077;

    // 0x1418a3123: add rsi, rdx
    rsi = v11107;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7688;

    // 0x1418a3155: imul rsi, r9
    rsi = v11162;

    // 0x1418a317d: add rdx, rdi
    rdx = v11202;

    // 0x1418a319d: add rcx, rdx
    rcx = v11140;

    // 0x1418a31bf: add rdx, rcx
    rdx = v11272;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11274;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11296;

    // 0x1418a31eb: imul rdi, rax
    rdi = t116;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t117;

    // 0x1418a31fc: add r8, rcx
    r8 = t118;

    // 0x1418a3212: sub rcx, r8
    rcx = v11330;

    // 0x1418a3215: add rcx, r9
    rcx = t119;

    // 0x1418a321c: add r10, rbx
    r10 = v11045;

    // 0x1418a3225: add r10, rdi
    r10 = t120;

    // 0x1418a3228: add r10, r8
    r10 = v11402;

    // 0x1418a322b: add r10, rcx
    r10 = v11410;

    // 0x1418a3238: add rcx, r10
    rcx = t121;

    // 0x1418a323b: add rcx, r14
    rcx = t122;

    // 0x1418a323e: mov r12, r11
    r12 = v10781;

    // 0x1418a3248: pop rbp
    rbp = v6815;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11444;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10796;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10241;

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
    r9 = v10831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10624;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10642;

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
    rdx = v10664;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11478;

    // 0x14014ff7b: mov rax, rcx
    rax = v11472;

    // 0x14014ff88: mov r10, rsi
    r10 = v11606;

    // 0x14014ff8b: imul r10, r8
    r10 = t123;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11614;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t124;

    // 0x14014ff96: mov rcx, r10
    rcx = v11614;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t125;

    // 0x14014ff9d: shr rbx, cl
    rbx = t126;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11528;

    // 0x14014ffa3: xor rbx, r10
    rbx = t127;

    // 0x14014ffa6: imul rbx, r8
    rbx = t128;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t129;

    // 0x14014ffad: shl rax, 0x30
    rax = t130;

    // 0x14014ffb1: or rax, r9
    rax = t131;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t132;

    // 0x14014ffc9: neg rcx
    rcx = t133;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t134;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t135;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t136;

    // 0x14014fff8: imul rdx, rbx
    rdx = t137;

    // 0x140150003: sub r9, rdx
    r9 = t138;

    // 0x140150006: mov rdx, rax
    rdx = v11670;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11733;

    // 0x140097d94: mov rax, rcx
    rax = v11710;

    // 0x140097da1: mov r10, rcx
    r10 = v11710;

    // 0x140097da4: imul r10, rdx
    r10 = t139;

    // 0x140097da8: mov rsi, r10
    rsi = v11791;

    // 0x140097dab: shr rsi, 0x20
    rsi = t140;

    // 0x140097daf: mov rcx, r10
    rcx = v11791;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t141;

    // 0x140097db6: shr rsi, cl
    rsi = t142;

    // 0x140097db9: xor rsi, r10
    rsi = t143;

    // 0x140097dbc: imul rsi, rdx
    rsi = t144;

    // 0x140097dc0: xor rsi, rax
    rsi = t145;

    // 0x140097dcd: imul rax, rsi
    rax = t146;

    // 0x140097ddb: xor rcx, rax
    rcx = t147;

    // 0x140097de8: imul rax, rsi
    rax = t148;

    // 0x140097df6: xor r11, rax
    r11 = t149;

    // 0x140097e03: imul rax, rsi
    rax = t150;

    // 0x140097e11: xor rsi, rax
    rsi = t151;

    // 0x140097e14: mov r10, rcx
    r10 = v11846;

    // 0x140097e1c: mov rax, r10
    rax = v11883;

    // 0x140097e1f: mul r9
    rax = t152;
    rdx = t153;

    // 0x140097e22: div r8
    rax = t154;
    rdx = t155;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x1403dd9d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427e2398: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427e23a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427e23b8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1427e23ca: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1427e23df: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141245ef3: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141245f78: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fee2d = 0x8d;
    *(uint8_t*)0x7fff001fee2c = 0xc3;
    *(uint8_t*)0x7fff001fee2b = 0x8e;
    *(uint8_t*)0x7fff001fee2a = 0x4a;
    *(uint8_t*)0x7fff001fee29 = 0x62;
    *(uint64_t*)0x7fff001fee28 = v2962;

    // 0x141245fd1: mov qword ptr [rsp + 0x78], rax
    *(uint64_t*)0x7fff001fee08 = v3068;

    // 0x141245fe3: mov qword ptr [rsp + 0x80], rbx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x14124602e: mov qword ptr [rsp + 0x70], rsi
    *(uint64_t*)0x7fff001fee00 = v3174;

    // 0x14124607c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe395c265dab32ed4;

    // 0x141246082: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fedf8 = v3284;

    // 0x141246091: mov qword ptr [rsp + 0x90], rax
    *(uint64_t*)0x7fff001fee20 = v3301;

    // 0x1412460a7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11e8d7897c146349;

    // 0x1412460bb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11e8d7897c14634a;

    // 0x14124617f: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fedd8 = v3574;

    // 0x1412461ac: mov qword ptr [rsp + 0x38], r13
    *(uint64_t*)0x7fff001fedc8 = v3494;

    // 0x1412461c2: mov qword ptr [rsp + 0x40], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1412461ed: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb334d4e47e51c35e;

    // 0x141246220: mov qword ptr [rsp + 0x60], rax
    *(uint64_t*)0x7fff001fedf0 = v3775;

    // 0x14124622f: mov qword ptr [rsp + 0x88], r15
    *(uint64_t*)0x7fff001fee18 = v3804;

    // 0x14124625d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf2d4395b3a90ce0;

    // 0x141246377: mov qword ptr [rsp + 8], r9
    *(uint64_t*)0x7fff001fed98 = v3936;

    // 0x14124637f: mov qword ptr [rsp + 0x20], rsi
    *(uint64_t*)0x7fff001fedb0 = v4205;

    // 0x141246388: mov qword ptr [rsp + 0x18], r11
    *(uint64_t*)0x7fff001feda8 = v4218;

    // 0x1412464b7: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v4577;

    // 0x1412464c6: mov qword ptr [rsp + 0x58], r8
    *(uint64_t*)0x7fff001fede8 = v4606;

    // 0x1412464f6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb0a058ba3187ef00;

    // 0x141246621: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fedb8 = v5002;

    // 0x14124679c: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001feda0 = v5442;

    // 0x1412467b7: mov qword ptr [rsp + 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5327;

    // 0x1412467c6: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001feda8 = v5498;

    // 0x141246826: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed98 = v5604;

    // 0x14124682b: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v5506;

    // 0x141246838: mov qword ptr [r12 + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v5628;

    // 0x1412468e7: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v5840;

    // 0x141246913: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
    *(uint64_t*)0x7fff001fef60 = v5875;

    // 0x14124695b: cmp ebx, 4
    *(bytes<0>*)<sym> = 0x21393;

    // 0x141246976: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1b7302;

    // 0x141246a03: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6165;

    // 0x141246aa2: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v6344;

    // 0x141246b52: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6551;

    // 0x141246b78: mov qword ptr [r12 + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v6586;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v6815;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t254;
    *(uint8_t*)0x7fff001fece6 = t255;
    *(uint8_t*)0x7fff001fece5 = t256;
    *(uint8_t*)0x7fff001fece4 = t257;
    *(uint8_t*)0x7fff001fece3 = t258;
    *(uint8_t*)0x7fff001fece2 = t259;
    *(uint8_t*)0x7fff001fece1 = t260;
    *(uint64_t*)0x7fff001fece0 = v6844;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t261;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t262;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t263;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6989;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t264;
    *(uint8_t*)0x7fff001fecee = t265;
    *(uint8_t*)0x7fff001feced = t266;
    *(uint8_t*)0x7fff001fecec = t267;
    *(uint8_t*)0x7fff001feceb = t268;
    *(uint8_t*)0x7fff001fecea = t269;
    *(uint8_t*)0x7fff001fece9 = t270;
    *(uint64_t*)0x7fff001fece8 = v7023;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t271;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t272;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7103;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t273;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t274;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7217;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7173;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7286;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7315;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v7330;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v7345;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v7401;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7427;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6857;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v5440;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7548;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v7688;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7708;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7750;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v7809;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t275;
    *(uint8_t*)0x7fff001fede6 = t276;
    *(uint8_t*)0x7fff001fede5 = t277;
    *(uint8_t*)0x7fff001fede4 = t278;
    *(uint8_t*)0x7fff001fede3 = t279;
    *(uint8_t*)0x7fff001fede2 = t280;
    *(uint8_t*)0x7fff001fede1 = t281;
    *(uint64_t*)0x7fff001fede0 = v7822;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t282;
    *(uint8_t*)0x7fff001fedd6 = t283;
    *(uint8_t*)0x7fff001fedd5 = t284;
    *(uint8_t*)0x7fff001fedd4 = t285;
    *(uint8_t*)0x7fff001fedd3 = t286;
    *(uint8_t*)0x7fff001fedd2 = t287;
    *(uint8_t*)0x7fff001fedd1 = t288;
    *(uint64_t*)0x7fff001fedd0 = v7835;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v7848;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7861;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t296;
    *(uint8_t*)0x7fff001fed36 = t297;
    *(uint8_t*)0x7fff001fed35 = t298;
    *(uint8_t*)0x7fff001fed34 = t299;
    *(uint8_t*)0x7fff001fed33 = t300;
    *(uint8_t*)0x7fff001fed32 = t301;
    *(uint8_t*)0x7fff001fed31 = t302;
    *(uint64_t*)0x7fff001fed30 = v7874;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v7887;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7945;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8041;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8118;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v8252;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8306;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8383;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8424;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8118;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8709;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8885;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8914;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t304;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t305;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9235;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9248;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t306;
    *(uint8_t*)0x7fff001fed9e = t307;
    *(uint8_t*)0x7fff001fed9d = t308;
    *(uint8_t*)0x7fff001fed9c = t309;
    *(uint8_t*)0x7fff001fed9b = t310;
    *(uint8_t*)0x7fff001fed9a = t311;
    *(uint8_t*)0x7fff001fed99 = t312;
    *(uint64_t*)0x7fff001fed98 = v9265;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t314;
    *(uint8_t*)0x7fff001feda6 = t315;
    *(uint8_t*)0x7fff001feda5 = t316;
    *(uint8_t*)0x7fff001feda4 = t317;
    *(uint8_t*)0x7fff001feda3 = t318;
    *(uint8_t*)0x7fff001feda2 = t319;
    *(uint8_t*)0x7fff001feda1 = t320;
    *(uint64_t*)0x7fff001feda0 = v9364;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t321;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t324;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t325;
    *(uint8_t*)0x7fff001fee1e = t326;
    *(uint8_t*)0x7fff001fee1d = t327;
    *(uint8_t*)0x7fff001fee1c = t328;
    *(uint8_t*)0x7fff001fee1b = t329;
    *(uint8_t*)0x7fff001fee1a = t330;
    *(uint8_t*)0x7fff001fee19 = t331;
    *(uint64_t*)0x7fff001fee18 = v9436;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t332;
    *(uint8_t*)0x7fff001fed96 = t333;
    *(uint8_t*)0x7fff001fed95 = t334;
    *(uint8_t*)0x7fff001fed94 = t335;
    *(uint8_t*)0x7fff001fed93 = t336;
    *(uint8_t*)0x7fff001fed92 = t337;
    *(uint8_t*)0x7fff001fed91 = t338;
    *(uint64_t*)0x7fff001fed90 = v9467;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v9233;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t339;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9788;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8135;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v10060;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9961;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t347;
    *(uint8_t*)0x7fff001fede6 = t348;
    *(uint8_t*)0x7fff001fede5 = t349;
    *(uint8_t*)0x7fff001fede4 = t350;
    *(uint8_t*)0x7fff001fede3 = t351;
    *(uint8_t*)0x7fff001fede2 = t352;
    *(uint8_t*)0x7fff001fede1 = t353;
    *(uint64_t*)0x7fff001fede0 = v10188;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t356;
    *(uint8_t*)0x7fff001fedde = t357;
    *(uint8_t*)0x7fff001feddd = t358;
    *(uint8_t*)0x7fff001feddc = t359;
    *(uint8_t*)0x7fff001feddb = t360;
    *(uint8_t*)0x7fff001fedda = t361;
    *(uint8_t*)0x7fff001fedd9 = t362;
    *(uint64_t*)0x7fff001fedd8 = v10383;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10484;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10732;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t363;
    *(uint8_t*)0x7fff001fee46 = t364;
    *(uint8_t*)0x7fff001fee45 = t365;
    *(uint8_t*)0x7fff001fee44 = t366;
    *(uint8_t*)0x7fff001fee43 = t367;
    *(uint8_t*)0x7fff001fee42 = t368;
    *(uint8_t*)0x7fff001fee41 = t369;
    *(uint64_t*)0x7fff001fee40 = v10783;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v10796;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v10241;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t384;
    *(uint8_t*)0x7fff001feeee = t385;
    *(uint8_t*)0x7fff001feeed = t386;
    *(uint8_t*)0x7fff001feeec = t387;
    *(uint8_t*)0x7fff001feeeb = t388;
    *(uint8_t*)0x7fff001feeea = t389;
    *(uint8_t*)0x7fff001feee9 = t390;
    *(uint64_t*)0x7fff001feee8 = v10302;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v10831;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10624;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
    *(uint64_t*)0x7fff001fef60 = v10642;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
    *(uint64_t*)0x7fff001fefb0 = v10664;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t412;
    *(uint8_t*)0x7fff001fefde = t413;
    *(uint8_t*)0x7fff001fefdd = t414;
    *(uint8_t*)0x7fff001fefdc = t415;
    *(uint8_t*)0x7fff001fefdb = t416;
    *(uint8_t*)0x7fff001fefda = t417;
    *(uint8_t*)0x7fff001fefd9 = t418;
    *(uint64_t*)0x7fff001fefd8 = v11026;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11119;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11214;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v11247;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t419;
    *(uint8_t*)0x7fff001feff6 = t420;
    *(uint8_t*)0x7fff001feff5 = t421;
    *(uint8_t*)0x7fff001feff4 = t422;
    *(uint8_t*)0x7fff001feff3 = t423;
    *(uint8_t*)0x7fff001feff2 = t424;
    *(uint8_t*)0x7fff001feff1 = t425;
    *(uint64_t*)0x7fff001feff0 = v11484;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t426;
    *(uint8_t*)0x7fff001fefee = t427;
    *(uint8_t*)0x7fff001fefed = t428;
    *(uint8_t*)0x7fff001fefec = t429;
    *(uint8_t*)0x7fff001fefeb = t430;
    *(uint8_t*)0x7fff001fefea = t431;
    *(uint8_t*)0x7fff001fefe9 = t432;
    *(uint64_t*)0x7fff001fefe8 = v11492;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t433;
    *(uint8_t*)0x7fff001fefe6 = t434;
    *(uint8_t*)0x7fff001fefe5 = t435;
    *(uint8_t*)0x7fff001fefe4 = t436;
    *(uint8_t*)0x7fff001fefe3 = t437;
    *(uint8_t*)0x7fff001fefe2 = t438;
    *(uint8_t*)0x7fff001fefe1 = t439;
    *(uint64_t*)0x7fff001fefe0 = v11524;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t440;
    *(uint8_t*)0x7fff001fefde = t441;
    *(uint8_t*)0x7fff001fefdd = t442;
    *(uint8_t*)0x7fff001fefdc = t443;
    *(uint8_t*)0x7fff001fefdb = t444;
    *(uint8_t*)0x7fff001fefda = t445;
    *(uint8_t*)0x7fff001fefd9 = t446;
    *(uint64_t*)0x7fff001fefd8 = v11522;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t447;
    *(uint8_t*)0x7fff001fefa6 = t448;
    *(uint8_t*)0x7fff001fefa5 = t449;
    *(uint8_t*)0x7fff001fefa4 = t450;
    *(uint8_t*)0x7fff001fefa3 = t451;
    *(uint8_t*)0x7fff001fefa2 = t452;
    *(uint8_t*)0x7fff001fefa1 = t453;
    *(uint64_t*)0x7fff001fefa0 = v11606;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t454;
    *(uint8_t*)0x7fff001fef9e = t455;
    *(uint8_t*)0x7fff001fef9d = t456;
    *(uint8_t*)0x7fff001fef9c = t457;
    *(uint8_t*)0x7fff001fef9b = t458;
    *(uint8_t*)0x7fff001fef9a = t459;
    *(uint8_t*)0x7fff001fef99 = t460;
    *(uint64_t*)0x7fff001fef98 = v11643;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v11656;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t468;
```
