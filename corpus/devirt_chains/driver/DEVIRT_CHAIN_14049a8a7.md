# Devirtualized pseudocode — chain driver_14049a8a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a8a7` |
| seed | `0x778f02b54e75316c` |
| insns_emulated | `2347` |
| expected_insns | `2286` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140428b7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2064 |
| raw mem_writes | 2350 |
| stmts after lifting | 4414 |
| constant-only writes before fold | 2807 |
| constant-only writes after fold  | 2807 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 1484 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff320
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3342 >> 0x22)
    t2 = zext<?>(v3373)
    t3 = zext<?>(v3376)
    t4 = (v3348 & v3384)
    t5 = zext<?>(v3456)
    t6 = (v3480 >> 0x1e)
    t7 = zext<?>(v3514)
    t8 = zext<?>(v3522)
    t9 = (v3530 >> 0x1f)
   t10 = zext<?>(v3548)
   t11 = zext<?>(v3551)
   t12 = (v3791 << 0x1f)
   t13 = (v3523 | v3801)
   t14 = zext<?>(v3817)
   t15 = zext<?>(v3825)
   t16 = (v3835 >> 0x3e)
   t17 = concat(extract<63:8>(v3552), (((~(v3869) & ~(v3873)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3869) & ~(v3873)) == 1) ? 0x1 : 0x0))
   t19 = concat(extract<63:8>(v3826), 0x0)
   t20 = concat(0x0, extract<7:0>(v3837))
   t21 = concat(0x0, (extract<7:0>(v3837) + (((~(v3869) & ~(v3873)) == 1) ? 0x1 : 0x0)))
   t22 = zext<?>(v4092)
   t23 = (v4093 << 0x3e)
   t24 = (v3808 & v4102)
   t25 = (v4104 | v4095)
   t26 = (v4148 - v4111)
   t27 = (v4826 * v3747)
   t28 = (v4901 + v4837)
   t29 = (v5414 ^ v5410)
   t30 = (v5416 * v5410)
   t31 = (v5427 >> 0x3c)
   t32 = (v5436 >> 0x20)
   t33 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t34 = (v5445 ^ v5423)
   t35 = (v5461 ^ v5459)
   t36 = (v5463 * v5459)
   t37 = (v5474 >> 0x3c)
   t38 = (v5483 >> 0x20)
   t39 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t40 = (v5452 * v5410)
   t41 = (v5492 ^ v5470)
   t42 = (v5503 * v5459)
   t43 = (v5499 ^ v5510)
   t44 = (v5523 ^ v5521)
   t45 = (v5525 * v5521)
   t46 = (v5536 >> 0x3c)
   t47 = (v5545 >> 0x20)
   t48 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
   t49 = (v5561 ^ v5514)
   t50 = (v5554 ^ v5532)
   t51 = (v5570 * v5521)
   t52 = (v5577 ^ v5510)
   t53 = (v5599 ^ v5581)
   t54 = (v5601 | v5563)
   t55 = concat(0x0, ((v5645 == 1) ? 0x1 : 0x0))
   t56 = (v5683 ^ v5681)
   t57 = (v5685 * v5681)
   t58 = (v5696 >> 0x3c)
   t59 = (v5705 >> 0x20)
   t60 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t61 = (v5714 ^ v5692)
   t62 = (v5725 * v5681)
   t63 = (v5732 ^ v5510)
   t64 = concat(0x0, ((v5758 == 1) ? 0x1 : 0x0))
   t65 = (v5766 ^ v5764)
   t66 = (v5768 * v5764)
   t67 = (v5779 >> 0x3c)
   t68 = (v5788 >> 0x20)
   t69 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t70 = zext<?>(v5804)
   t71 = (v5797 ^ v5775)
   t72 = (v5823 * v5764)
   t73 = (v5836 ^ v5834)
   t74 = (v5838 * v5834)
   t75 = (v5849 >> 0x3c)
   t76 = (v5858 >> 0x20)
   t77 = (v5860 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
   t78 = (v5867 ^ v5845)
   t79 = (v5874 * v5834)
   t80 = zext<?>(v5885)
   t81 = zext<?>(v5888)
   t82 = (v5881 ^ v5830)
   t83 = (v5903 ^ v5896)
   t84 = (v5912 + v5905)
   t85 = zext<?>(v5924)
   t86 = zext<?>(v5934)
   t87 = zext<?>(v5986)
   t88 = (v5371 * v5805)
   t89 = (v6041 + v5620)
   t90 = zext<?>(v6068)
   t91 = zext<?>(v6080)
   t92 = zext<?>(v6091)
   t93 = zext<?>(v6094)
   t94 = zext<?>(v6102)
   t95 = zext<?>(v6113)
   t96 = zext<?>(v6133)
   t97 = zext<?>(v6184)
   t98 = zext<?>(v6192)
   t99 = zext<?>(v6200)
  t100 = zext<?>(v6235)
  t101 = concat(0x0, (((~(v6268) & ~(v6272)) == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, (((~(v6292) & ~(v6296)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6300)
  t104 = zext<?>(v6339)
  t105 = zext<?>(v6347)
  t106 = zext<?>(v6357)
  t107 = zext<?>(v6379)
  t108 = zext<?>(v6391)
  t109 = concat(0x0, (((~(v6410) & ~(v6414)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6425)
  t111 = zext<?>(v6434)
  t112 = zext<?>(v6443)
  t113 = zext<?>(v6458)
  t114 = zext<?>(v6466)
  t115 = concat(0x0, (((~(v6504) & ~(v6508)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v6524 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v6528)
  t118 = zext<?>(v6536)
  t119 = concat(0x0, (((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v6575 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6579)
  t122 = zext<?>(v6587)
  t123 = (v5914 >> 0x18)
  t124 = zext<?>(v6722)
  t125 = zext<?>(v6731)
  t126 = zext<?>(v6747)
  t127 = zext<?>(v6755)
  t128 = concat(0x0, (((~(v6785) & ~(v6789)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((v6805 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6809)
  t131 = zext<?>(v6817)
  t132 = zext<?>(v6841)
  t133 = zext<?>(v6850)
  t134 = zext<?>(v6859)
  t135 = zext<?>(v6869)
  t136 = zext<?>(v6877)
  t137 = (v6998 * v5805)
  t138 = (v7006 + v5612)
  t139 = (v7509 ^ v7505)
  t140 = (v7511 * v7505)
  t141 = (v7522 >> 0x3c)
  t142 = (v7531 >> 0x20)
  t143 = (v7533 >> (zext<64>(extract<7:0>(v7524)) & 0x3f))
  t144 = (v7549 ^ v7547)
  t145 = (v7553 * v7547)
  t146 = (v7564 >> 0x3c)
  t147 = (v7573 >> 0x20)
  t148 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
  t149 = (v7540 ^ v7518)
  t150 = (v7589 * v7505)
  t151 = (v7582 ^ v7560)
  t152 = (v7600 * v7547)
  t153 = (v7596 ^ v7607)
  t154 = concat(0x0, ((v7703 == 1) ? 0x1 : 0x0))
  t155 = (v7709 ^ v7707)
  t156 = (v7711 * v7707)
  t157 = (v7722 >> 0x3c)
  t158 = (v7731 >> 0x20)
  t159 = (v7733 >> (zext<64>(extract<7:0>(v7724)) & 0x3f))
  t160 = (v7740 ^ v7718)
  t161 = (v7747 * v7707)
  t162 = (v7754 ^ v7607)
  t163 = concat(0x0, ((v7787 == 1) ? 0x1 : 0x0))
  t164 = (v7793 ^ v7791)
  t165 = (v7795 * v7791)
  t166 = (v7806 >> 0x3c)
  t167 = (v7815 >> 0x20)
  t168 = (v7817 >> (zext<64>(extract<7:0>(v7808)) & 0x3f))
  t169 = (v7824 ^ v7802)
  t170 = (v7831 * v7791)
  t171 = (v7838 ^ v7607)
  t172 = concat(0x0, ((v7857 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7863)
  t174 = (v7875 ^ v7873)
  t175 = (v7877 * v7873)
  t176 = (v7888 >> 0x3c)
  t177 = (v7897 >> 0x20)
  t178 = (v7899 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
  t179 = (v7906 ^ v7884)
  t180 = (v7933 * v7873)
  t181 = (v7940 ^ v7607)
  t182 = (v7974 + v7966)
  t183 = (v8574 ^ v8572)
  t184 = (v8576 * v8572)
  t185 = (v8587 >> 0x3c)
  t186 = (v8596 >> 0x20)
  t187 = (v8598 >> (zext<64>(extract<7:0>(v8589)) & 0x3f))
  t188 = (v8605 ^ v8583)
  t189 = (v8612 * v8572)
  t190 = (v8619 ^ v5510)
  t191 = (v8666 + v8658)
  t192 = -(v8794)
  t193 = (v8810 * v8794)
  t194 = (v8849 * v8794)
  t195 = (v8879 + v8889)
  t196 = (v8948 + v8940)
  t197 = (v9005 - v9003)
  t198 = (v9042 - v9003)
  t199 = (v9049 - v9036)
  t200 = (v9065 + v9057)
  t201 = (v9036 + v9003)
  t202 = (v9217 * v9219)
  t203 = (v9225 * v9219)
  t204 = zext<?>(v9357)
  t205 = zext<?>(v9365)
  t206 = zext<?>(v9411)
  t207 = (v9446 >> 0x1f)
  t208 = zext<?>(v9455)
  t209 = zext<?>(v9458)
  t210 = concat(0x0, (((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9500)
  t213 = zext<?>(v9511)
  t214 = zext<?>(v9519)
  t215 = zext<?>(v9528)
  t216 = zext<?>(v9537)
  t217 = (v9529 << 0x1f)
  t218 = (v9355 >> 0x3e)
  t219 = concat(0x0, extract<7:0>(v9566))
  t220 = concat(0x0, (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9592)
  t222 = concat(extract<63:8>(v9593), ((v9606 == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, ((((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)))
  t224 = concat(0x0, (((((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0)))
  t225 = concat(0x6fe0c9a5d21374, (((~(v9626) & ~(v9630)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v9725)
  t227 = zext<?>(v9734)
  t228 = concat(extract<63:8>(v9735), ((v9748 == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (extract<7:0>(v9566) + (((((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0))))
  t230 = concat(0x0, ((((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0) & ((v9748 == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, (((((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0) & ((v9748 == 1) ? 0x1 : 0x0)) | (((~(v9626) & ~(v9630)) == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0) & ((v9748 == 1) ? 0x1 : 0x0)) | (((~(v9626) & ~(v9630)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9566)))
  t233 = concat(0x0, ((extract<7:0>(v9566) + (((((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0))) - ((((((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0) & ((v9748 == 1) ? 0x1 : 0x0)) | (((~(v9626) & ~(v9630)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9566))))
  t234 = (v9552 & v9798)
  t235 = zext<?>(v9808)
  t236 = (v9809 << 0x3e)
  t237 = (v9800 | v9811)
  t238 = (v9825 - v9818)
  t239 = (v9843 - v9818)
  t240 = (v9835 + v9818)
  t241 = (v9850 - v9835)
  t242 = (v9868 + v9860)
  t243 = (v9903 * v9905)
  t244 = zext<?>(v10032)
  t245 = zext<?>(v10040)
  t246 = zext<?>(v10051)
  t247 = zext<?>(v10061)
  t248 = zext<?>(v10069)
  t249 = (v10273 * v10275)
  t250 = (v10281 * v10275)
  t251 = -(v10404)
  t252 = (v10404 * v10418)
  t253 = (v10444 + v7944)
  t254 = (v10446 + v10524)
  t255 = (v10696 * v10698)
  t256 = (v10714 - v10698)
  t257 = (v10730 + v4852)
  t258 = zext<?>(v11281)
  t259 = zext<?>(v11492)
  t260 = zext<?>(v11553)
  t261 = zext<?>(v11884)
  t262 = zext<?>(v11975)
  t263 = (v14426 - v14305)
  t264 = (v14454 + v14303)
  t265 = (v14528 + v14510)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<31:0>(v3369)
  t351 = (v3373 & 0x7fffffff)
  t352 = extract<63:56>(v3369)
  t353 = extract<55:48>(v3369)
  t354 = extract<47:40>(v3369)
  t355 = extract<39:32>(v3369)
  t356 = extract<31:24>(v3369)
  t357 = extract<23:16>(v3369)
  t358 = extract<15:8>(v3369)
  t359 = (v3456 & 0x7fffffff)
  t360 = extract<31:0>(v3532)
  t361 = (extract<31:0>(v3532) & 0x7fffffff)
  t362 = extract<63:56>(v3617)
  t363 = extract<55:48>(v3617)
  t364 = extract<47:40>(v3617)
  t365 = extract<39:32>(v3617)
  t366 = extract<31:24>(v3617)
  t367 = extract<23:16>(v3617)
  t368 = extract<15:8>(v3617)
  t369 = extract<63:56>(v3630)
  t370 = extract<55:48>(v3630)
  t371 = extract<47:40>(v3630)
  t372 = extract<39:32>(v3630)
  t373 = extract<31:24>(v3630)
  t374 = extract<23:16>(v3630)
  t375 = extract<15:8>(v3630)
  t376 = extract<63:56>(v3656)
  t377 = extract<55:48>(v3656)
  t378 = extract<47:40>(v3656)
  t379 = extract<39:32>(v3656)
  t380 = extract<31:24>(v3656)
  t381 = extract<23:16>(v3656)
  t382 = extract<15:8>(v3656)
  t383 = extract<63:56>(v3682)
  t384 = extract<55:48>(v3682)
  t385 = extract<47:40>(v3682)
  t386 = extract<39:32>(v3682)
  t387 = extract<31:24>(v3682)
  t388 = extract<23:16>(v3682)
  t389 = extract<15:8>(v3682)
  t390 = extract<63:56>(v3695)
  t391 = extract<55:48>(v3695)
  t392 = extract<47:40>(v3695)
  t393 = extract<39:32>(v3695)
  t394 = extract<31:24>(v3695)
  t395 = extract<23:16>(v3695)
  t396 = extract<15:8>(v3695)
  t397 = extract<63:56>(v3708)
  t398 = extract<55:48>(v3708)
  t399 = extract<47:40>(v3708)
  t400 = extract<39:32>(v3708)
  t401 = extract<31:24>(v3708)
  t402 = extract<23:16>(v3708)
  t403 = extract<15:8>(v3708)
  t404 = extract<63:56>(v3721)
  t405 = extract<55:48>(v3721)
  t406 = extract<47:40>(v3721)
  t407 = extract<39:32>(v3721)
  t408 = extract<31:24>(v3721)
  t409 = extract<23:16>(v3721)
  t410 = extract<15:8>(v3721)
  t411 = extract<63:56>(v3734)
  t412 = extract<55:48>(v3734)
  t413 = extract<47:40>(v3734)
  t414 = extract<39:32>(v3734)
  t415 = extract<31:24>(v3734)
  t416 = extract<23:16>(v3734)
  t417 = extract<15:8>(v3734)
  t418 = extract<63:56>(v3747)
  t419 = extract<55:48>(v3747)
  t420 = extract<47:40>(v3747)
  t421 = extract<39:32>(v3747)
  t422 = extract<31:24>(v3747)
  t423 = extract<23:16>(v3747)
  t424 = extract<15:8>(v3747)
  t425 = (v3548 & 0x7fffffff)
  t426 = (v3551 - v3817)
  t427 = (extract<7:0>(v3837) + (((~(v3869) & ~(v3873)) == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v4091)
  t429 = extract<63:56>(v4111)
  t430 = extract<55:48>(v4111)
  t431 = extract<47:40>(v4111)
  t432 = extract<39:32>(v4111)
  t433 = extract<31:24>(v4111)
  t434 = extract<23:16>(v4111)
  t435 = extract<15:8>(v4111)
  t436 = extract<63:56>(v4833)
  t437 = extract<55:48>(v4833)
  t438 = extract<47:40>(v4833)
  t439 = extract<39:32>(v4833)
  t440 = extract<31:24>(v4833)
  t441 = extract<23:16>(v4833)
  t442 = extract<15:8>(v4833)
  t443 = extract<63:56>(v5510)
  t444 = extract<55:48>(v5510)
  t445 = extract<47:40>(v5510)
  t446 = extract<39:32>(v5510)
  t447 = extract<31:24>(v5510)
  t448 = extract<23:16>(v5510)
  t449 = extract<15:8>(v5510)
  t450 = (v5736 - v5743)
  t451 = (extract<31:0>(v5762) & extract<31:0>(v5679))
  t452 = extract<63:56>(v5805)
  t453 = extract<55:48>(v5805)
  t454 = extract<47:40>(v5805)
  t455 = extract<39:32>(v5805)
  t456 = extract<31:24>(v5804)
  t457 = extract<23:16>(v5804)
  t458 = extract<15:8>(v5804)
  t459 = extract<31:0>(v5881)
  t460 = (v5885 ^ extract<31:0>(v5830))
  t461 = (0xfff000 & extract<31:0>(v5914))
  t462 = (0xfff & extract<31:0>(v5914))
  t463 = extract<31:24>(v5934)
  t464 = extract<23:16>(v5934)
  t465 = extract<15:8>(v5934)
  t466 = extract<7:0>(v5934)
  t467 = (v5924 >> 0xc)
  t468 = extract<31:24>(v5986)
  t469 = extract<23:16>(v5986)
  t470 = extract<15:8>(v5986)
  t471 = extract<7:0>(v5986)
  t472 = (v5888 ^ 0x213d7e18)
  t473 = (v6068 + 0x3cbf044a)
  t474 = extract<31:0>((v6081 + v6076))
  t475 = (v6080 & 0x81)
  t476 = (v6094 + v6094)
  t477 = (v6091 - v6102)
  t478 = extract<31:0>((0x3cbf044a + v6069))
  t479 = extract<31:24>((0x3cbf044a + v6069))
  t480 = extract<23:16>((0x3cbf044a + v6069))
  t481 = extract<15:8>((0x3cbf044a + v6069))
  t482 = (v6080 & 0x7ff)
  t483 = (v6091 & 0x7ff)
  t484 = (v6113 & 0x7ff)
  t485 = (v6133 >> 0xb)
  t486 = -(extract<15:0>(v6184))
  t487 = extract<31:24>(v6184)
  t488 = extract<23:16>(v6184)
  t489 = extract<15:8>(v6184)
  t490 = extract<7:0>(v6184)
  t491 = (0x81 - extract<15:0>(v6192))
  t492 = (v6235 + extract<31:0>(v6281))
  t493 = extract<63:56>(v6309)
  t494 = extract<55:48>(v6309)
  t495 = extract<47:40>(v6309)
  t496 = extract<39:32>(v6309)
  t497 = extract<31:24>(v6300)
  t498 = extract<23:16>(v6300)
  t499 = extract<15:8>(v6300)
  t500 = (v6184 >> 0xa)
  t501 = extract<31:0>((v6340 + (v6309 * 0x2)))
  t502 = extract<31:0>((v6309 + v6298))
  t503 = extract<31:24>((v6309 + v6298))
  t504 = extract<23:16>((v6309 + v6298))
  t505 = extract<15:8>((v6309 + v6298))
  t506 = extract<7:0>((v6309 + v6298))
  t507 = (v6357 & 0x7ff)
  t508 = (v6300 & 0x7ff)
  t509 = (extract<15:0>(v6200) - extract<15:0>(v6192))
  t510 = (((~(v6410) & ~(v6414)) == 1) ? 0x1 : 0x0)
  t511 = extract<31:0>(v6416)
  t512 = (v6357 - v6425)
  t513 = (0x7ff & v6434)
  t514 = extract<31:24>(v6443)
  t515 = extract<23:16>(v6443)
  t516 = extract<15:8>(v6443)
  t517 = extract<7:0>(v6443)
  t518 = (v6434 << 0xb)
  t519 = (v6458 | v6200)
  t520 = extract<31:24>((v6133 >> 0x16))
  t521 = extract<23:16>((v6133 >> 0x16))
  t522 = extract<15:8>((v6133 >> 0x16))
  t523 = (v6133 >> 0x16)
  t524 = -(extract<15:0>(v6391))
  t525 = (extract<31:0>(v6526) & extract<31:0>(v6281))
  t526 = (v6528 | extract<31:0>(v6510))
  t527 = -(extract<15:0>(v6379))
  t528 = (extract<31:0>(v6577) & extract<31:0>(v6298))
  t529 = (v6579 | extract<31:0>(v6561))
  t530 = (v6722 + v6536)
  t531 = (v6391 >> 0xa)
  t532 = extract<31:0>((v6748 + (v6732 * 0x2)))
  t533 = extract<63:56>(v6732)
  t534 = extract<55:48>(v6732)
  t535 = extract<47:40>(v6732)
  t536 = extract<39:32>(v6732)
  t537 = extract<31:24>(v6731)
  t538 = extract<23:16>(v6731)
  t539 = extract<15:8>(v6731)
  t540 = (extract<15:0>(v6443) - extract<15:0>(v6379))
  t541 = (v6425 & 0x7ff)
  t542 = (extract<31:0>(v6807) & extract<31:0>(v6416))
  t543 = (v6809 | extract<31:0>(v6791))
  t544 = (v6731 + v6587)
  t545 = (v6841 - v6817)
  t546 = (v6850 << 0x16)
  t547 = (v6466 & 0x3fffff)
  t548 = (v6869 | v6859)
  t549 = extract<31:24>(v6877)
  t550 = extract<23:16>(v6877)
  t551 = extract<15:8>(v6877)
  t552 = (v7681 - v7688)
  t553 = (v7765 - v7772)
  t554 = (v7842 - v7849)
  t555 = (extract<31:0>(v7861) & extract<31:0>(v7789))
  t556 = extract<63:56>(v7944)
  t557 = extract<55:48>(v7944)
  t558 = extract<47:40>(v7944)
  t559 = extract<39:32>(v7944)
  t560 = extract<31:24>(v7944)
  t561 = extract<23:16>(v7944)
  t562 = extract<15:8>(v7944)
  t563 = extract<63:56>(v8962)
  t564 = extract<55:48>(v8962)
  t565 = extract<47:40>(v8962)
  t566 = extract<39:32>(v8962)
  t567 = extract<31:24>(v8962)
  t568 = extract<23:16>(v8962)
  t569 = extract<15:8>(v8962)
  t570 = extract<63:56>(v9087)
  t571 = extract<55:48>(v9087)
  t572 = extract<47:40>(v9087)
  t573 = extract<39:32>(v9087)
  t574 = extract<31:24>(v9087)
  t575 = extract<23:16>(v9087)
  t576 = extract<15:8>(v9087)
  t577 = extract<31:0>(v9355)
  t578 = (v9365 & 0x7fffffff)
  t579 = extract<31:0>(v9448)
  t580 = -(v9411)
  t581 = (v9455 + extract<31:0>(v9481))
  t582 = (v9500 & 0x7fffffff)
  t583 = (v9500 - v9458)
  t584 = (v9519 - extract<31:0>(v9498))
  t585 = (0x7fffffff & v9528)
  t586 = -(v9511)
  t587 = (extract<31:0>(v9448) + extract<31:0>(v9481))
  t588 = (v9592 & 0x7fffffff)
  t589 = (v9537 - v9511)
  t590 = extract<63:56>(v9662)
  t591 = extract<55:48>(v9662)
  t592 = extract<47:40>(v9662)
  t593 = extract<39:32>(v9662)
  t594 = extract<31:24>(v9662)
  t595 = extract<23:16>(v9662)
  t596 = extract<15:8>(v9662)
  t597 = extract<63:56>(v9675)
  t598 = extract<55:48>(v9675)
  t599 = extract<47:40>(v9675)
  t600 = extract<39:32>(v9675)
  t601 = extract<31:24>(v9675)
  t602 = extract<23:16>(v9675)
  t603 = extract<15:8>(v9675)
  t604 = (v9458 + extract<31:0>(v9498))
  t605 = -(v9725)
  t606 = (v9734 & 0x7fffffff)
  t607 = ((extract<7:0>(v9566) + (((((~(v9475) & ~(v9479)) == 1) ? 0x1 : 0x0) & ((v9606 == 1) ? 0x1 : 0x0)) | (((~(v9584) & ~(v9588)) == 1) ? 0x1 : 0x0))) - ((((((~(v9492) & ~(v9496)) == 1) ? 0x1 : 0x0) & ((v9748 == 1) ? 0x1 : 0x0)) | (((~(v9626) & ~(v9630)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9566)))
  t608 = zext<?>(v9807)
  t609 = extract<63:56>(v9884)
  t610 = extract<55:48>(v9884)
  t611 = extract<47:40>(v9884)
  t612 = extract<39:32>(v9884)
  t613 = extract<31:24>(v9884)
  t614 = extract<23:16>(v9884)
  t615 = extract<15:8>(v9884)
  t616 = (v6300 << 0xb)
  t617 = (v10032 + v6184)
  t618 = (v10040 & 0x3fffff)
  t619 = (v6731 << 0x16)
  t620 = (v10051 | v10061)
  t621 = extract<63:56>(v10826)
  t622 = extract<55:48>(v10826)
  t623 = extract<47:40>(v10826)
  t624 = extract<39:32>(v10826)
  t625 = extract<31:24>(v10826)
  t626 = extract<23:16>(v10826)
  t627 = extract<15:8>(v10826)
  t628 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10837, v10838, v10839, v10840, v10841, v10842, v10843, v10844)
  t629 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t630 = concat(v9893, v9894, v9895, v9896, v9897, v9898, v9899, v9900, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t631 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9678, v9679, v9680, v9681, v9682, v9683, v9684, v9685)
  t632 = concat(v9665, v9666, v9667, v9668, v9669, v9670, v9671, v9672, v9652, v9653, v9654, v9655, v9656, v9657, v9658, v9659)
  t633 = extract<63:56>(v11191)
  t634 = extract<55:48>(v11191)
  t635 = extract<47:40>(v11191)
  t636 = extract<39:32>(v11191)
  t637 = extract<31:24>(v11191)
  t638 = extract<23:16>(v11191)
  t639 = extract<15:8>(v11191)
  t640 = extract<63:56>(v14536)
  t641 = extract<55:48>(v14536)
  t642 = extract<47:40>(v14536)
  t643 = extract<39:32>(v14536)
  t644 = extract<31:24>(v14536)
  t645 = extract<23:16>(v14536)
  t646 = extract<15:8>(v14536)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f26fb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14137b61a: mov rbp, rsp
    rbp = v2770;

    // 0x14137b624: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14137b62c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14137b666: mov rdx, rcx
    rdx = v2794;

    // 0x14137b677: mov rax, rcx
    rax = v2858;

    // 0x14137b67a: mov r8, rcx
    r8 = v2858;

    // 0x14137b694: add r11, rcx
    r11 = v2892;

    // 0x14137b6be: mov rax, r8
    rax = v2868;

    // 0x14137b6d8: add r9, rcx
    r9 = v2960;

    // 0x14137b6ec: mov rax, r8
    rax = v2868;

    // 0x14137b706: add r9, rcx
    r9 = v3020;

    // 0x14137b71a: mov rax, r8
    rax = v2868;

    // 0x14137b734: add r9, rcx
    r9 = v3080;

    // 0x14137b748: mov rax, r8
    rax = v2868;

    // 0x14137b762: add r9, rcx
    r9 = v3140;

    // 0x14137b77a: mov rax, r8
    rax = v2868;

    // 0x14137b7a0: add r9, rcx
    r9 = v3233;

    // 0x14137b7b4: mov rax, r8
    rax = v2868;

    // 0x14137b7ce: add r15, rcx
    r15 = v3304;

    // 0x14137b7d1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14137b7dd: mov rcx, rdx
    rcx = v3320;

    // 0x14137b7e4: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x14137b7f0: mov rax, r14
    rax = v3342;

    // 0x14137b7f3: shr r14, 0x22
    r14 = t1;

    // 0x14137b7fb: add r14, rcx
    r14 = v3344;

    // 0x14137b7fe: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14137b80b: mov r13d, esi
    r13 = t2;

    // 0x14137b80e: and r13d, ecx
    r13 = t3;

    // 0x14137b81b: and rax, rcx
    rax = t4;

    // 0x14137b824: mov r9, r12
    r9 = v2673;

    // 0x14137b827: mov r12, r14
    r12 = v3361;

    // 0x14137b832: add r12, rax
    r12 = v3400;

    // 0x14137b83f: lea r10d, [r12 + rsi]
    r10 = t5;

    // 0x14137b84a: mov edi, r10d
    rdi = t5;

    // 0x14137b84d: sub r10d, eax
    r10 = t5;

    // 0x14137b850: mov rcx, rsi
    rcx = v3369;

    // 0x14137b853: shr rcx, 0x1e
    rcx = t6;

    // 0x14137b857: mov rax, r12
    rax = v3423;

    // 0x14137b869: and edi, edx
    rdi = t7;

    // 0x14137b86b: and r10d, edx
    r10 = t8;

    // 0x14137b86e: mov rcx, rsi
    rcx = v3369;

    // 0x14137b871: shr rcx, 0x1f
    rcx = t9;

    // 0x14137b875: mov rsi, r12
    rsi = v3423;

    // 0x14137b87c: lea r8d, [rsi + rcx]
    r8 = t10;

    // 0x14137b880: and ecx, edx
    rcx = t11;

    // 0x14137b89b: mov rdi, qword ptr [r9]
    rdi = v2710;

    // 0x14137b8a5: mov rdi, qword ptr [r9 + 8]
    rdi = v2048;

    // 0x14137b8b0: mov rdi, qword ptr [r9 + 0x30]
    rdi = v2050;

    // 0x14137b8c3: mov rdi, qword ptr [r9 + 0x50]
    rdi = v2054;

    // 0x14137b8ce: mov rdi, qword ptr [r9 + 0xc0]
    rdi = v2390;

    // 0x14137b8d9: mov rdi, qword ptr [r9 + 0xe8]
    rdi = v2051;

    // 0x14137b8e7: mov rdi, qword ptr [r9 + 0xf8]
    rdi = v2053;

    // 0x14137b8f5: mov rdi, qword ptr [r9 + 0x120]
    rdi = v2057;

    // 0x14137b903: mov rdi, qword ptr [r9 + 0x150]
    rdi = v2403;

    // 0x14137b911: mov rdi, qword ptr [r9 + 0x158]
    rdi = v2059;

    // 0x14137b91f: mov rdi, qword ptr [r9 + 0x170]
    rdi = v2049;

    // 0x14137b93b: add r8d, edx
    r8 = t10;

    // 0x14137b93e: mov edi, r8d
    rdi = t10;

    // 0x14137b941: sub r8d, eax
    r8 = t10;

    // 0x14137b944: sub r8d, r13d
    r8 = t10;

    // 0x14137b947: mov ebx, r8d
    rbx = t10;

    // 0x14137b94a: shl r8, 0x1f
    r8 = t12;

    // 0x14137b94e: or r10, r8
    r10 = t13;

    // 0x14137b957: and edi, r8d
    rdi = t14;

    // 0x14137b95a: and ebx, r8d
    rbx = t15;

    // 0x14137b95d: mov r9, qword ptr [rbp - 0x128]
    r9 = v3369;

    // 0x14137b964: mov r11, r9
    r11 = v3833;

    // 0x14137b967: shr r11, 0x3e
    r11 = t16;

    // 0x14137b96b: mov r8, r12
    r8 = v3423;

    // 0x14137b97b: seta cl
    rcx = t17;

    // 0x14137b98d: or dl, cl
    rdx = t18;

    // 0x14137b99b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2968;

    // 0x14137b9b4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3028;

    // 0x14137b9cd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3088;

    // 0x14137b9e6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3148;

    // 0x14137b9ff: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3252;

    // 0x14137ba27: seta bl
    rbx = t19;

    // 0x14137ba40: add cl, r11b
    rcx = t20;

    // 0x14137ba43: add cl, dl
    rcx = t21;

    // 0x14137ba45: sub cl, r13b
    rcx = t21;

    // 0x14137ba48: movzx eax, cl
    rax = t22;

    // 0x14137ba4b: shl rax, 0x3e
    rax = t23;

    // 0x14137ba59: and r10, rcx
    r10 = t24;

    // 0x14137ba5c: or r10, rax
    r10 = t25;

    // 0x14137ba6c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2852;

    // 0x14137ba77: mov rax, qword ptr [rbp - 0x70]
    rax = v2822;

    // 0x14137ba7b: or rax, r13
    rax = v4139;

    // 0x14137ba85: sub rcx, r10
    rcx = t26;

    // 0x14137ba8f: imul rcx, rax
    rcx = v4150;

    // 0x14137baa7: mov r11, qword ptr [rbp - 0x80]
    r11 = v3669;

    // 0x14137baae: mov rdi, rax
    rdi = v4186;

    // 0x14137bad0: mov r9, rcx
    r9 = v4214;

    // 0x14137bad3: mov r14, rcx
    r14 = v4214;

    // 0x14137bad6: xor r9, r8
    r9 = v4216;

    // 0x14137badd: mov rcx, r9
    rcx = v4229;

    // 0x14137bae4: mov rdi, r9
    rdi = v4229;

    // 0x14137bafb: mov r10, r14
    r10 = v4220;

    // 0x14137bafe: mov r15, r14
    r15 = v4220;

    // 0x14137bb01: xor r10, r9
    r10 = v4265;

    // 0x14137bb08: mov rcx, r10
    rcx = v4278;

    // 0x14137bb0f: mov r14, r10
    r14 = v4278;

    // 0x14137bb27: mov r12, r14
    r12 = v4318;

    // 0x14137bb34: mov r14, r15
    r14 = v4269;

    // 0x14137bb3e: mov r9, r15
    r9 = v4269;

    // 0x14137bb41: xor r9, r8
    r9 = v4331;

    // 0x14137bb48: mov rcx, r9
    rcx = v4355;

    // 0x14137bb4f: mov r10, r9
    r10 = v4355;

    // 0x14137bb70: mov r15, r12
    r15 = v4329;

    // 0x14137bb96: or r8, rcx
    r8 = v4386;

    // 0x14137bba7: mov r9, r14
    r9 = v4333;

    // 0x14137bbaa: xor r9, r8
    r9 = v4458;

    // 0x14137bbb1: mov rcx, r9
    rcx = v4469;

    // 0x14137bbb8: mov r10, r9
    r10 = v4469;

    // 0x14137bbbf: shr r10, cl
    r10 = v4484;

    // 0x14137bbe3: mov r8, rcx
    r8 = v4530;

    // 0x14137bbe6: mov rcx, r11
    rcx = v4184;

    // 0x14137bbe9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2792;

    // 0x14137bc03: imul rsi, r8
    rsi = v4206;

    // 0x14137bc07: mov r9, r8
    r9 = v4537;

    // 0x14137bc11: mov r8, qword ptr [rbp - 0x38]
    r8 = v2854;

    // 0x14137bc19: mov r11, qword ptr [rbp - 8]
    r11 = v2868;

    // 0x14137bc1d: mov rdx, r11
    rdx = v4608;

    // 0x14137bc23: sub rdx, rdi
    rdx = v4612;

    // 0x14137bc36: add r12, rdi
    r12 = v4638;

    // 0x14137bc3d: add r12, rsi
    r12 = v4646;

    // 0x14137bc81: imul rsi, r9
    rsi = v4696;

    // 0x14137bc8c: mov rdx, r11
    rdx = v4608;

    // 0x14137bc92: sub rdx, rcx
    rdx = v4757;

    // 0x14137bc95: mov rsi, rdx
    rsi = v4765;

    // 0x14137bca8: add rax, rcx
    rax = v4785;

    // 0x14137bcb3: add rax, rdx
    rax = v4793;

    // 0x14137bcc3: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t27;

    // 0x14137bccb: mov r8, rcx
    r8 = v4833;

    // 0x14137bd07: add r12, r8
    r12 = t28;

    // 0x14137be3c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x14137be76: mov r13, qword ptr [rbp - 0x50]
    r13 = v4833;

    // 0x14137be7a: mov r9, r13
    r9 = v5412;

    // 0x14137be7d: xor r9, r8
    r9 = t29;

    // 0x14137be80: imul r9, r8
    r9 = t30;

    // 0x14137be84: mov rcx, r9
    rcx = v5423;

    // 0x14137be87: shr rcx, 0x3c
    rcx = t31;

    // 0x14137be8b: mov rdi, r9
    rdi = v5423;

    // 0x14137be8e: shr rdi, 0x20
    rdi = t32;

    // 0x14137be92: shr rdi, cl
    rdi = t33;

    // 0x14137be95: xor rdi, r9
    rdi = t34;

    // 0x14137bea2: mov r10, r13
    r10 = v5412;

    // 0x14137bea5: xor r10, r9
    r10 = t35;

    // 0x14137bea8: imul r10, r9
    r10 = t36;

    // 0x14137beac: mov rcx, r10
    rcx = v5470;

    // 0x14137beaf: shr rcx, 0x3c
    rcx = t37;

    // 0x14137beb3: mov r11, r10
    r11 = v5470;

    // 0x14137beb6: shr r11, 0x20
    r11 = t38;

    // 0x14137beba: shr r11, cl
    r11 = t39;

    // 0x14137bebd: imul rdi, r8
    rdi = t40;

    // 0x14137bec1: xor r11, r10
    r11 = t41;

    // 0x14137bec4: imul r11, r9
    r11 = t42;

    // 0x14137bec8: xor rdi, r11
    rdi = t43;

    // 0x14137bed5: mov r9, r13
    r9 = v5412;

    // 0x14137bed8: xor r9, r8
    r9 = t44;

    // 0x14137bedb: imul r9, r8
    r9 = t45;

    // 0x14137bedf: mov rcx, r9
    rcx = v5532;

    // 0x14137bee2: shr rcx, 0x3c
    rcx = t46;

    // 0x14137bee6: mov r10, r9
    r10 = v5532;

    // 0x14137bee9: shr r10, 0x20
    r10 = t47;

    // 0x14137beed: shr r10, cl
    r10 = t48;

    // 0x14137befa: xor rcx, rdi
    rcx = t49;

    // 0x14137befd: xor r10, r9
    r10 = t50;

    // 0x14137bf00: imul r10, r8
    r10 = t51;

    // 0x14137bf04: xor r10, r11
    r10 = t52;

    // 0x14137bf18: xor r8, r10
    r8 = t53;

    // 0x14137bf1b: mov rdx, rbx
    rdx = v5340;

    // 0x14137bf28: mov rbx, rdx
    rbx = v5612;

    // 0x14137bf34: or r8, rcx
    r8 = t54;

    // 0x14137bf41: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4658;

    // 0x14137bf62: sete dil
    rdi = t55;

    // 0x14137bf70: mov r8, r13
    r8 = v5412;

    // 0x14137bf73: xor r8, rax
    r8 = t56;

    // 0x14137bf76: imul r8, rax
    r8 = t57;

    // 0x14137bf7a: mov rcx, r8
    rcx = v5692;

    // 0x14137bf7d: shr rcx, 0x3c
    rcx = t58;

    // 0x14137bf81: mov r9, r8
    r9 = v5692;

    // 0x14137bf84: shr r9, 0x20
    r9 = t59;

    // 0x14137bf88: shr r9, cl
    r9 = t60;

    // 0x14137bf8f: xor r9, r8
    r9 = t61;

    // 0x14137bf92: imul r9, rax
    r9 = t62;

    // 0x14137bf96: xor r9, r11
    r9 = t63;

    // 0x14137bfa8: sete cl
    rcx = t64;

    // 0x14137bfab: mov r8, rcx
    r8 = v5760;

    // 0x14137bfb8: mov rsi, r13
    rsi = v5412;

    // 0x14137bfbb: xor rsi, rax
    rsi = t65;

    // 0x14137bfbe: imul rsi, rax
    rsi = t66;

    // 0x14137bfc2: mov rcx, rsi
    rcx = v5775;

    // 0x14137bfc5: shr rcx, 0x3c
    rcx = t67;

    // 0x14137bfc9: mov rdx, rsi
    rdx = v5775;

    // 0x14137bfcc: shr rdx, 0x20
    rdx = t68;

    // 0x14137bfd0: shr rdx, cl
    rdx = t69;

    // 0x14137bfd3: and r8d, edi
    r8 = t70;

    // 0x14137bfda: xor rdx, rsi
    rdx = t71;

    // 0x14137bfdd: imul rdx, rax
    rdx = t72;

    // 0x14137bfeb: mov rsi, r13
    rsi = v5412;

    // 0x14137bfee: xor rsi, rax
    rsi = t73;

    // 0x14137bff1: imul rsi, rax
    rsi = t74;

    // 0x14137bff5: mov rcx, rsi
    rcx = v5845;

    // 0x14137bff8: shr rcx, 0x3c
    rcx = t75;

    // 0x14137bffc: mov rdi, rsi
    rdi = v5845;

    // 0x14137bfff: shr rdi, 0x20
    rdi = t76;

    // 0x14137c003: shr rdi, cl
    rdi = t77;

    // 0x14137c006: xor rdi, rsi
    rdi = t78;

    // 0x14137c009: imul rdi, rax
    rdi = t79;

    // 0x14137c00d: mov eax, edi
    rax = t80;

    // 0x14137c00f: xor eax, edx
    rax = t81;

    // 0x14137c011: xor rdi, rdx
    rdi = t82;

    // 0x14137c01e: xor rcx, rdi
    rcx = t83;

    // 0x14137c02b: add r12, rcx
    r12 = t84;

    // 0x14137c033: and edx, r12d
    rdx = t85;

    // 0x14137c03b: and ecx, r12d
    rcx = t86;

    // 0x14137c044: mov edi, ecx
    rdi = t86;

    // 0x14137c052: mov r9d, ecx
    r9 = t86;

    // 0x14137c067: shr edx, 0xc
    rdx = t87;

    // 0x14137c070: mov r9d, edx
    r9 = t87;

    // 0x14137c08b: imul r14, r8
    r14 = t88;

    // 0x14137c08f: add r14, rbx
    r14 = t89;

    // 0x14137c09e: xor eax, 0x213d7e18
    rax = t90;

    // 0x14137c0a7: lea edi, [rax + rdx]
    rdi = t90;

    // 0x14137c0aa: add edi, 0x3cbf044a
    rdi = t91;

    // 0x14137c0b0: mov ecx, edi
    rcx = t91;

    // 0x14137c0b2: lea esi, [rdi + r15]
    rsi = t92;

    // 0x14137c0b6: and edi, r15d
    rdi = t93;

    // 0x14137c0b9: add edi, edi
    rdi = t94;

    // 0x14137c0bb: mov r8d, esi
    r8 = t92;

    // 0x14137c0be: sub esi, edi
    rsi = t95;

    // 0x14137c0ca: lea r11d, [rax + 0x3cbf044a]
    r11 = t96;

    // 0x14137c0f1: mov eax, ecx
    rax = t91;

    // 0x14137c0f3: and eax, edi
    rax = t97;

    // 0x14137c0f5: and r8d, edi
    r8 = t98;

    // 0x14137c0f8: and esi, edi
    rsi = t99;

    // 0x14137c113: shr r11d, 0xb
    r11 = t100;

    // 0x14137c12d: seta r9b
    r9 = t101;

    // 0x14137c138: seta r14b
    r14 = t102;

    // 0x14137c13c: add r11d, r9d
    r11 = t103;

    // 0x14137c13f: add r10d, r11d
    r10 = t103;

    // 0x14137c14f: mov ebx, eax
    rbx = t97;

    // 0x14137c151: shr ebx, 0xa
    rbx = t104;

    // 0x14137c154: lea ebx, [rbx + r10*2]
    rbx = t105;

    // 0x14137c15a: lea eax, [r10 + r14]
    rax = t106;

    // 0x14137c164: add ecx, eax
    rcx = t106;

    // 0x14137c166: mov edx, ecx
    rdx = t106;

    // 0x14137c16d: and edx, eax
    rdx = t107;

    // 0x14137c16f: mov edi, edx
    rdi = t107;

    // 0x14137c171: mov edx, r10d
    rdx = t103;

    // 0x14137c174: and edx, eax
    rdx = t108;

    // 0x14137c182: seta al
    rax = t109;

    // 0x14137c18b: add ebx, eax
    rbx = t110;

    // 0x14137c18d: sub ecx, ebx
    rcx = t111;

    // 0x14137c18f: and r10d, ecx
    r10 = t112;

    // 0x14137c199: shl ecx, 0xb
    rcx = t113;

    // 0x14137c19c: or ecx, esi
    rcx = t114;

    // 0x14137c1af: seta al
    rax = t115;

    // 0x14137c1bb: sete sil
    rsi = t116;

    // 0x14137c1bf: and esi, r9d
    rsi = t117;

    // 0x14137c1c2: or esi, eax
    rsi = t118;

    // 0x14137c1cd: mov r13d, edi
    r13 = t107;

    // 0x14137c1d0: seta al
    rax = t119;

    // 0x14137c1e0: sete r10b
    r10 = t120;

    // 0x14137c1e4: and r10d, r14d
    r10 = t121;

    // 0x14137c1e7: or r10d, eax
    r10 = t122;

    // 0x14137c1ea: mov edi, dword ptr [rbp - 0xf4]
    rdi = t87;

    // 0x14137c1f4: shr r12, 0x18
    r12 = t123;

    // 0x14137c1fd: mov eax, dword ptr [rbp - 0xf8]
    rax = t86;

    // 0x14137c256: add edi, dword ptr [rbp - 0x58]
    rdi = t124;

    // 0x14137c259: add edi, esi
    rdi = t125;

    // 0x14137c25f: shr edx, 0xa
    rdx = t126;

    // 0x14137c262: lea eax, [rdx + rdi*2]
    rax = t127;

    // 0x14137c279: seta dl
    rdx = t128;

    // 0x14137c284: sete sil
    rsi = t129;

    // 0x14137c288: and esi, dword ptr [rbp - 0xe8]
    rsi = t130;

    // 0x14137c28e: or esi, edx
    rsi = t131;

    // 0x14137c290: add esi, eax
    rsi = t131;

    // 0x14137c292: add r8d, edi
    r8 = t125;

    // 0x14137c295: add r8d, r10d
    r8 = t132;

    // 0x14137c298: sub r8d, esi
    r8 = t133;

    // 0x14137c29b: shl r8d, 0x16
    r8 = t134;

    // 0x14137c2a4: and ecx, eax
    rcx = t135;

    // 0x14137c2a6: or ecx, r8d
    rcx = t136;

    // 0x14137c2b0: mov rax, qword ptr [rbp - 0x98]
    rax = v6053;

    // 0x14137c2c5: mov r13, qword ptr [rbp - 0x18]
    r13 = v2852;

    // 0x14137c2cc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x14137c2dd: mov rsi, rcx
    rsi = v6919;

    // 0x14137c2f0: mov rsi, r12
    rsi = v6885;

    // 0x14137c303: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6931;

    // 0x14137c329: imul r14, qword ptr [rbp - 8]
    r14 = t137;

    // 0x14137c32e: add r14, qword ptr [rbp - 0xa0]
    r14 = t138;

    // 0x14137c33a: add rsi, rax
    rsi = v6947;

    // 0x14137c341: sub r14, rax
    r14 = v7010;

    // 0x14137c35e: mov r12, r13
    r12 = v6898;

    // 0x14137c38c: mov r10, qword ptr [rbp - 0x110]
    r10 = v3937;

    // 0x14137c393: mov r9, r10
    r9 = v7107;

    // 0x14137c396: xor r9, r8
    r9 = v7105;

    // 0x14137c39d: mov rcx, r9
    rcx = v7118;

    // 0x14137c3a4: mov rsi, r9
    rsi = v7118;

    // 0x14137c3ab: shr rsi, cl
    rsi = v7133;

    // 0x14137c3ae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4137;

    // 0x14137c3b6: add rax, rdi
    rax = v7097;

    // 0x14137c3d1: mov r8, r10
    r8 = v7107;

    // 0x14137c3d4: mov rbx, r10
    rbx = v7107;

    // 0x14137c3d7: xor r8, rdi
    r8 = v7183;

    // 0x14137c3de: mov rcx, r8
    rcx = v7196;

    // 0x14137c3e5: mov r9, r8
    r9 = v7196;

    // 0x14137c403: mov r11, rbx
    r11 = v7187;

    // 0x14137c406: xor r11, r10
    r11 = v7243;

    // 0x14137c40d: mov rcx, r11
    rcx = v7254;

    // 0x14137c414: mov r8, r11
    r8 = v7254;

    // 0x14137c43f: mov r10, rbx
    r10 = v7187;

    // 0x14137c442: mov r15, rbx
    r15 = v7187;

    // 0x14137c445: xor r10, r9
    r10 = v7311;

    // 0x14137c44c: mov rcx, r10
    rcx = v7324;

    // 0x14137c453: mov r11, r10
    r11 = v7324;

    // 0x14137c49e: mov r9, r15
    r9 = v7315;

    // 0x14137c4a1: xor r9, r8
    r9 = v7420;

    // 0x14137c4a8: mov rcx, r9
    rcx = v7431;

    // 0x14137c4af: mov r10, r9
    r10 = v7431;

    // 0x14137c4de: mov rbx, rcx
    rbx = v7499;

    // 0x14137c4eb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3734;

    // 0x14137c4f2: mov r9, rsi
    r9 = v7507;

    // 0x14137c4f5: xor r9, rdi
    r9 = t139;

    // 0x14137c4f8: imul r9, rdi
    r9 = t140;

    // 0x14137c4fc: mov rcx, r9
    rcx = v7518;

    // 0x14137c4ff: shr rcx, 0x3c
    rcx = t141;

    // 0x14137c503: mov r8, r9
    r8 = v7518;

    // 0x14137c506: shr r8, 0x20
    r8 = t142;

    // 0x14137c50a: shr r8, cl
    r8 = t143;

    // 0x14137c517: mov r11, rsi
    r11 = v7507;

    // 0x14137c51a: mov r13, rsi
    r13 = v7507;

    // 0x14137c51d: xor r11, r10
    r11 = t144;

    // 0x14137c520: imul r11, r10
    r11 = t145;

    // 0x14137c524: mov rcx, r11
    rcx = v7560;

    // 0x14137c527: shr rcx, 0x3c
    rcx = t146;

    // 0x14137c52b: mov rsi, r11
    rsi = v7560;

    // 0x14137c52e: shr rsi, 0x20
    rsi = t147;

    // 0x14137c532: shr rsi, cl
    rsi = t148;

    // 0x14137c535: xor r8, r9
    r8 = t149;

    // 0x14137c538: imul r8, rdi
    r8 = t150;

    // 0x14137c53c: xor rsi, r11
    rsi = t151;

    // 0x14137c53f: imul rsi, r10
    rsi = t152;

    // 0x14137c546: mov r11, qword ptr [rbp - 0x38]
    r11 = v2854;

    // 0x14137c55b: sub rcx, rbx
    rcx = v7633;

    // 0x14137c55e: mov r15, rbx
    r15 = v7503;

    // 0x14137c570: mov rax, rcx
    rax = v7664;

    // 0x14137c577: xor r8, rsi
    r8 = t153;

    // 0x14137c589: sete dil
    rdi = t154;

    // 0x14137c597: mov r9, r13
    r9 = v7551;

    // 0x14137c59a: xor r9, r8
    r9 = t155;

    // 0x14137c59d: imul r9, r8
    r9 = t156;

    // 0x14137c5a1: mov rcx, r9
    rcx = v7718;

    // 0x14137c5a4: shr rcx, 0x3c
    rcx = t157;

    // 0x14137c5a8: mov r10, r9
    r10 = v7718;

    // 0x14137c5ab: shr r10, 0x20
    r10 = t158;

    // 0x14137c5af: shr r10, cl
    r10 = t159;

    // 0x14137c5b2: xor r10, r9
    r10 = t160;

    // 0x14137c5b5: imul r10, r8
    r10 = t161;

    // 0x14137c5bc: xor r10, rsi
    r10 = t162;

    // 0x14137c5ce: sete bl
    rbx = t163;

    // 0x14137c5db: mov r9, r13
    r9 = v7551;

    // 0x14137c5de: xor r9, r8
    r9 = t164;

    // 0x14137c5e1: imul r9, r8
    r9 = t165;

    // 0x14137c5e5: mov rcx, r9
    rcx = v7802;

    // 0x14137c5e8: shr rcx, 0x3c
    rcx = t166;

    // 0x14137c5ec: mov r10, r9
    r10 = v7802;

    // 0x14137c5ef: shr r10, 0x20
    r10 = t167;

    // 0x14137c5f3: shr r10, cl
    r10 = t168;

    // 0x14137c5f6: xor r10, r9
    r10 = t169;

    // 0x14137c5f9: imul r10, r8
    r10 = t170;

    // 0x14137c5fd: xor r10, rsi
    r10 = t171;

    // 0x14137c612: sete cl
    rcx = t172;

    // 0x14137c615: and ecx, ebx
    rcx = t173;

    // 0x14137c617: mov rbx, rcx
    rbx = v7864;

    // 0x14137c624: mov r9, r13
    r9 = v7551;

    // 0x14137c627: xor r9, r8
    r9 = t174;

    // 0x14137c62a: imul r9, r8
    r9 = t175;

    // 0x14137c62e: mov rcx, r9
    rcx = v7884;

    // 0x14137c631: shr rcx, 0x3c
    rcx = t176;

    // 0x14137c635: mov r10, r9
    r10 = v7884;

    // 0x14137c638: shr r10, 0x20
    r10 = t177;

    // 0x14137c63c: shr r10, cl
    r10 = t178;

    // 0x14137c641: mov r14, rbx
    r14 = v7913;

    // 0x14137c648: xor r10, r9
    r10 = t179;

    // 0x14137c64b: imul r10, r8
    r10 = t180;

    // 0x14137c64f: xor r10, rsi
    r10 = t181;

    // 0x14137c65d: mov rcx, r10
    rcx = v7944;

    // 0x14137c660: sub rcx, rbx
    rcx = v7964;

    // 0x14137c66d: add r12, rcx
    r12 = t182;

    // 0x14137c67a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4269;

    // 0x14137c681: xor rdi, rsi
    rdi = v7984;

    // 0x14137c688: mov rcx, rdi
    rcx = v7995;

    // 0x14137c68f: mov r8, rdi
    r8 = v7995;

    // 0x14137c692: mov r9, rdi
    r9 = v7995;

    // 0x14137c69c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4537;

    // 0x14137c6c0: add rbx, r12
    rbx = v8075;

    // 0x14137c6c3: mov rcx, r8
    rcx = v8057;

    // 0x14137c6c6: sub rcx, rbx
    rcx = v8087;

    // 0x14137c6e4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4925;

    // 0x14137c6eb: mov r10, r8
    r10 = v8113;

    // 0x14137c6ee: xor r10, rsi
    r10 = v8111;

    // 0x14137c6f5: mov rcx, r10
    rcx = v8124;

    // 0x14137c6fc: mov r9, r10
    r9 = v8124;

    // 0x14137c710: sub rdi, rbx
    rdi = v8153;

    // 0x14137c713: sub rdi, r14
    rdi = v8155;

    // 0x14137c727: mov r11, r8
    r11 = v8113;

    // 0x14137c72a: xor r11, r10
    r11 = v8182;

    // 0x14137c731: mov rcx, r11
    rcx = v8193;

    // 0x14137c738: mov rsi, r11
    rsi = v8193;

    // 0x14137c756: mov r11, r8
    r11 = v8113;

    // 0x14137c759: xor r11, r10
    r11 = v8240;

    // 0x14137c760: mov rcx, r11
    rcx = v8251;

    // 0x14137c767: mov r15, r11
    r15 = v8251;

    // 0x14137c7b9: mov r11, r8
    r11 = v8113;

    // 0x14137c7bc: xor r11, r10
    r11 = v8351;

    // 0x14137c7c3: mov rcx, r11
    rcx = v8362;

    // 0x14137c7ca: mov r15, r11
    r15 = v8362;

    // 0x14137c7d4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7022;

    // 0x14137c7d8: mov rax, qword ptr [rbp - 0x98]
    rax = v7389;

    // 0x14137c7df: mov r13, qword ptr [rbp - 0x90]
    r13 = v7153;

    // 0x14137c812: mov r11, rcx
    r11 = v8449;

    // 0x14137c81f: mov r9, r8
    r9 = v8113;

    // 0x14137c822: xor r9, rax
    r9 = v8458;

    // 0x14137c829: mov rcx, r9
    rcx = v8469;

    // 0x14137c830: mov r8, r9
    r8 = v8469;

    // 0x14137c84b: mov rcx, r8
    rcx = v8509;

    // 0x14137c84e: sub rcx, rbx
    rcx = v8527;

    // 0x14137c851: sub rcx, r14
    rcx = v8529;

    // 0x14137c854: sub rcx, rdi
    rcx = v8537;

    // 0x14137c864: mov r8, qword ptr [rbp - 8]
    r8 = v5805;

    // 0x14137c875: mov r9, qword ptr [rbp - 0x50]
    r9 = v4833;

    // 0x14137c879: xor r9, rdx
    r9 = t183;

    // 0x14137c87c: imul r9, rdx
    r9 = t184;

    // 0x14137c880: mov rcx, r9
    rcx = v8583;

    // 0x14137c883: shr rcx, 0x3c
    rcx = t185;

    // 0x14137c887: mov rsi, r9
    rsi = v8583;

    // 0x14137c88a: shr rsi, 0x20
    rsi = t186;

    // 0x14137c88e: shr rsi, cl
    rsi = t187;

    // 0x14137c891: xor rsi, r9
    rsi = t188;

    // 0x14137c894: imul rsi, rdx
    rsi = t189;

    // 0x14137c898: xor rsi, qword ptr [rbp - 0x148]
    rsi = t190;

    // 0x14137c89f: sub rsi, rbx
    rsi = v8623;

    // 0x14137c8a6: sub rsi, r14
    rsi = v8630;

    // 0x14137c8a9: sub rsi, rdi
    rsi = v8642;

    // 0x14137c8ac: sub rsi, rax
    rsi = v8650;

    // 0x14137c8b9: add rdx, rsi
    rdx = t191;

    // 0x14137c8bc: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3604;

    // 0x14137c8c3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7503;

    // 0x14137c8c7: add rcx, rsi
    rcx = v8676;

    // 0x14137c8ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7664;

    // 0x14137c8d2: add rsi, rcx
    rsi = v8680;

    // 0x14137c8d5: add rsi, r12
    rsi = v8701;

    // 0x14137c8d8: add rsi, r14
    rsi = v8709;

    // 0x14137c8db: add rsi, rdi
    rsi = v8717;

    // 0x14137c8de: add rsi, rax
    rsi = v8725;

    // 0x14137c8e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2852;

    // 0x14137c8ed: mov r9, qword ptr [rbp - 0x150]
    r9 = v5651;

    // 0x14137c8f4: mov rax, r9
    rax = v8760;

    // 0x14137c8fe: add rsi, rdx
    rsi = v8733;

    // 0x14137c905: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3617;

    // 0x14137c90c: sub rax, rdi
    rax = t192;

    // 0x14137c90f: mov r10, qword ptr [rbp - 0x58]
    r10 = v7615;

    // 0x14137c921: imul rdx, rdi
    rdx = t193;

    // 0x14137c925: sub rdx, rax
    rdx = v8812;

    // 0x14137c928: mov r15, qword ptr [rbp - 0x68]
    r15 = v7913;

    // 0x14137c930: add rdx, rax
    rdx = v8806;

    // 0x14137c933: mov rax, qword ptr [rbp - 0x20]
    rax = v8028;

    // 0x14137c937: or rax, qword ptr [rbp - 0x38]
    rax = v8325;

    // 0x14137c93b: mov r14, rax
    r14 = v8840;

    // 0x14137c948: imul rcx, rdi
    rcx = t194;

    // 0x14137c94c: sub rcx, rdx
    rcx = v8851;

    // 0x14137c94f: lea rax, [rdx + rdi]
    rax = v8794;

    // 0x14137c956: mov rsi, r14
    rsi = v8847;

    // 0x14137c95d: sub rdx, rdi
    rdx = t192;

    // 0x14137c96d: add rdx, rdi
    rdx = t195;

    // 0x14137c970: add rax, rsi
    rax = v8863;

    // 0x14137c973: sub rcx, rsi
    rcx = v8855;

    // 0x14137c976: sub rdx, rsi
    rdx = v8896;

    // 0x14137c97d: add rax, rcx
    rax = v8904;

    // 0x14137c980: sub rdx, rcx
    rdx = v8920;

    // 0x14137c98d: add rcx, rdx
    rcx = t196;

    // 0x14137c994: add rcx, rax
    rcx = v8932;

    // 0x14137c99e: mov rdx, rbx
    rdx = v8741;

    // 0x14137c9ad: or r12, qword ptr [rbp - 0x70]
    r12 = v2822;

    // 0x14137c9b1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3721;

    // 0x14137c9b8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3630;

    // 0x14137c9bf: sub rsi, rcx
    rsi = t197;

    // 0x14137c9c2: or r12, r11
    r12 = v8996;

    // 0x14137c9c5: or r12, r15
    r12 = v9015;

    // 0x14137c9c8: or r12, r14
    r12 = v9022;

    // 0x14137c9cb: imul rsi, r12
    rsi = v9007;

    // 0x14137c9dc: sub rax, rcx
    rax = t198;

    // 0x14137c9df: sub rax, rsi
    rax = t199;

    // 0x14137c9ec: add rdx, rax
    rdx = t200;

    // 0x14137c9ef: add rsi, rcx
    rsi = t201;

    // 0x14137c9f6: add rdx, rsi
    rdx = v9075;

    // 0x14137ca00: mov rax, qword ptr [rbp - 0x60]
    rax = v3643;

    // 0x14137ca04: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3988;

    // 0x14137ca0b: sub rax, rdx
    rax = v9106;

    // 0x14137ca0e: mov rsi, r10
    rsi = v8804;

    // 0x14137ca11: or rsi, r11
    rsi = v8456;

    // 0x14137ca18: or rsi, r15
    rsi = v8824;

    // 0x14137ca1b: or rsi, r8
    rsi = v8565;

    // 0x14137ca22: or rsi, r14
    rsi = v8847;

    // 0x14137ca2d: mov r13, rsi
    r13 = v9163;

    // 0x14137ca37: add rax, rdx
    rax = v9108;

    // 0x14137ca48: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3369;

    // 0x14137ca4f: imul rax, rcx
    rax = t202;

    // 0x14137ca5d: imul rdi, rcx
    rdi = t203;

    // 0x14137ca61: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3971;

    // 0x14137ca68: sub rcx, rsi
    rcx = v9219;

    // 0x14137ca6b: mov rdx, rcx
    rdx = v9233;

    // 0x14137ca72: add rsi, rdx
    rsi = v9243;

    // 0x14137ca75: sub rax, rsi
    rax = v9221;

    // 0x14137ca7c: add rdx, rax
    rdx = v9263;

    // 0x14137ca7f: sub rcx, rdx
    rcx = v9233;

    // 0x14137ca82: sub rdi, rsi
    rdi = v9227;

    // 0x14137ca89: sub rdi, rax
    rdi = v9283;

    // 0x14137ca90: add rdx, rcx
    rdx = v9301;

    // 0x14137ca93: sub rdi, rcx
    rdi = v9293;

    // 0x14137ca96: mov rax, r8
    rax = v8565;

    // 0x14137ca99: or rax, r11
    rax = v8456;

    // 0x14137caa4: add rdi, rdx
    rdi = v9305;

    // 0x14137caaa: mov r15, qword ptr [rbp - 0x178]
    r15 = v3656;

    // 0x14137cab1: or eax, r15d
    rax = t204;

    // 0x14137cab4: lea edx, [r9 + r15]
    rdx = t205;

    // 0x14137cab8: mov ebx, edx
    rbx = t205;

    // 0x14137cabc: mov r11, r15
    r11 = v9355;

    // 0x14137cabf: sub r11, r9
    r11 = v9378;

    // 0x14137cac6: add r11, r9
    r11 = v8760;

    // 0x14137cad3: and ebx, esi
    rbx = t206;

    // 0x14137cad7: mov rax, r9
    rax = v8760;

    // 0x14137caea: mov r13, r15
    r13 = v9355;

    // 0x14137caed: shr r13, 0x1f
    r13 = t207;

    // 0x14137caf1: lea r8d, [rax + r13]
    r8 = t208;

    // 0x14137caf5: or eax, r13d
    rax = t209;

    // 0x14137cafc: seta sil
    rsi = t210;

    // 0x14137cb04: seta cl
    rcx = t211;

    // 0x14137cb07: add r8d, esi
    r8 = t212;

    // 0x14137cb0a: mov ebx, r8d
    rbx = t212;

    // 0x14137cb0d: and ebx, r10d
    rbx = t213;

    // 0x14137cb10: sub r8d, eax
    r8 = t214;

    // 0x14137cb13: sub r8d, ecx
    r8 = t215;

    // 0x14137cb16: and r10d, r8d
    r10 = t216;

    // 0x14137cb19: shl r8, 0x1f
    r8 = t217;

    // 0x14137cb1d: or rdx, r8
    rdx = v9545;

    // 0x14137cb24: shr r15, 0x3e
    r15 = t218;

    // 0x14137cb2b: or r8b, r15b
    r8 = t219;

    // 0x14137cb31: seta r14b
    r14 = t220;

    // 0x14137cb35: add r13d, esi
    r13 = t221;

    // 0x14137cb3f: sete r13b
    r13 = t222;

    // 0x14137cb43: and sil, r13b
    rsi = t223;

    // 0x14137cb46: or sil, r14b
    rsi = t224;

    // 0x14137cb56: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8775;

    // 0x14137cb66: mov r13, qword ptr [rbp - 0x130]
    r13 = v3405;

    // 0x14137cb71: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8962;

    // 0x14137cb7c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9087;

    // 0x14137cb87: mov r10, qword ptr [rbp - 0x60]
    r10 = v9198;

    // 0x14137cb9a: seta bl
    rbx = t225;

    // 0x14137cb9d: add eax, ecx
    rax = t226;

    // 0x14137cb9f: neg eax
    rax = t227;

    // 0x14137cba6: sete al
    rax = t228;

    // 0x14137cba9: add r9b, r15b
    r9 = t219;

    // 0x14137cbac: add r9b, sil
    r9 = t229;

    // 0x14137cbaf: and cl, al
    rcx = t230;

    // 0x14137cbb1: or cl, bl
    rcx = t231;

    // 0x14137cbb3: add cl, r8b
    rcx = t232;

    // 0x14137cbb6: sub r9b, cl
    r9 = t233;

    // 0x14137cbc3: and rdx, rax
    rdx = t234;

    // 0x14137cbc6: movzx eax, r9b
    rax = t235;

    // 0x14137cbca: shl rax, 0x3e
    rax = t236;

    // 0x14137cbce: or rdx, rax
    rdx = t237;

    // 0x14137cbd1: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3682;

    // 0x14137cbd8: sub rsi, rdx
    rsi = t238;

    // 0x14137cbdb: imul rsi, r12
    rsi = v9827;

    // 0x14137cbe9: mov r15, qword ptr [rbp - 0x18]
    r15 = v2852;

    // 0x14137cbf0: sub rax, rdx
    rax = t239;

    // 0x14137cbf3: lea rcx, [rsi + rdx]
    rcx = t240;

    // 0x14137cbf7: sub rax, rsi
    rax = t241;

    // 0x14137cc04: add rdx, rax
    rdx = t242;

    // 0x14137cc07: mov r10, qword ptr [rbp - 8]
    r10 = v8565;

    // 0x14137cc0f: add rdx, rcx
    rdx = v9858;

    // 0x14137cc23: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4111;

    // 0x14137cc2a: imul rdx, rsi
    rdx = t243;

    // 0x14137cc2e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3320;

    // 0x14137cc32: sub rsi, r8
    rsi = v9905;

    // 0x14137cc35: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7615;

    // 0x14137cc47: mov rdi, r8
    rdi = v9911;

    // 0x14137cc4e: sub rdi, rsi
    rdi = v9931;

    // 0x14137cc51: mov r11, qword ptr [rbp - 0x68]
    r11 = v7913;

    // 0x14137cc5d: add rax, rdi
    rax = v9945;

    // 0x14137cc60: add rdi, rsi
    rdi = v9923;

    // 0x14137cc80: sub r8, rdi
    r8 = v9982;

    // 0x14137cc83: sub rdx, rsi
    rdx = v9907;

    // 0x14137cc8b: add rax, rdx
    rax = v10002;

    // 0x14137cc8e: add rsi, rdx
    rsi = v10002;

    // 0x14137cc91: sub r8, rdx
    r8 = v9986;

    // 0x14137cc94: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6309;

    // 0x14137cc9b: shl edi, 0xb
    rdi = t244;

    // 0x14137cc9e: add edi, dword ptr [rbp - 0x104]
    rdi = t245;

    // 0x14137cca9: and edi, edx
    rdi = t246;

    // 0x14137ccab: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6732;

    // 0x14137ccb2: shl edx, 0x16
    rdx = t247;

    // 0x14137ccb5: or edi, edx
    rdi = t248;

    // 0x14137ccb7: sub rcx, rsi
    rcx = v9974;

    // 0x14137ccba: sub rdi, rsi
    rdi = v10070;

    // 0x14137ccc2: add rax, rcx
    rax = v10093;

    // 0x14137ccc5: mov rdx, r8
    rdx = v10022;

    // 0x14137ccc8: sub rdx, rcx
    rdx = v10105;

    // 0x14137cccb: sub rdi, rcx
    rdi = v10085;

    // 0x14137ccd3: add rax, rdx
    rax = v10123;

    // 0x14137ccd6: sub rdi, rdx
    rdi = v10115;

    // 0x14137ccdd: add rdi, rax
    rdi = v10127;

    // 0x14137cce7: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3695;

    // 0x14137ccee: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4003;

    // 0x14137ccf5: sub rax, rcx
    rax = v10166;

    // 0x14137ccf8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9163;

    // 0x14137cd03: add rax, rcx
    rax = v10168;

    // 0x14137cd0d: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3708;

    // 0x14137cd14: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3937;

    // 0x14137cd1b: sub rax, rcx
    rax = v10203;

    // 0x14137cd22: add rax, rcx
    rax = v10205;

    // 0x14137cd2c: mov rax, qword ptr [rbp - 0x120]
    rax = v3721;

    // 0x14137cd33: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3920;

    // 0x14137cd3a: sub rax, rcx
    rax = v10238;

    // 0x14137cd41: add rax, rcx
    rax = v10240;

    // 0x14137cd55: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3734;

    // 0x14137cd5c: imul rax, rdx
    rax = t249;

    // 0x14137cd6a: imul rcx, rdx
    rcx = t250;

    // 0x14137cd6e: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3954;

    // 0x14137cd75: sub rdx, rdi
    rdx = v10275;

    // 0x14137cd78: mov rsi, rdx
    rsi = v10289;

    // 0x14137cd7f: add rdi, rsi
    rdi = v10299;

    // 0x14137cd82: sub rax, rdi
    rax = v10277;

    // 0x14137cd89: add rsi, rax
    rsi = v10319;

    // 0x14137cd8c: sub rdx, rsi
    rdx = v10289;

    // 0x14137cd94: sub rcx, rdi
    rcx = v10283;

    // 0x14137cd9b: sub rcx, rax
    rcx = v10343;

    // 0x14137cd9e: add rsi, rdx
    rsi = v10339;

    // 0x14137cda1: sub rcx, rdx
    rcx = v10353;

    // 0x14137cda9: add rcx, rsi
    rcx = v10361;

    // 0x14137cdb3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5666;

    // 0x14137cdb7: mov rdx, rcx
    rdx = v10400;

    // 0x14137cdba: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3747;

    // 0x14137cdc1: sub rdx, r10
    rdx = t251;

    // 0x14137cdd2: imul r10, rax
    r10 = t252;

    // 0x14137cdd6: sub r10, rdx
    r10 = v10420;

    // 0x14137cddd: add r10, rdx
    r10 = v10414;

    // 0x14137cdea: add r13, qword ptr [rbp - 0xa0]
    r13 = t253;

    // 0x14137ce02: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3604;

    // 0x14137ce09: mov rax, qword ptr [rbp - 0x80]
    rax = v3669;

    // 0x14137ce11: mov rax, qword ptr [rbp - 0x30]
    rax = v7503;

    // 0x14137ce15: add rax, rdx
    rax = v10478;

    // 0x14137ce4e: mov rax, rcx
    rax = v10400;

    // 0x14137ce51: sub rdi, rcx
    rdi = v10474;

    // 0x14137ce54: add r13, rdi
    r13 = t254;

    // 0x14137ce65: add rdx, rbx
    rdx = v10544;

    // 0x14137ce70: mov r12, r10
    r12 = v10436;

    // 0x14137ce76: add rax, r13
    rax = v10540;

    // 0x14137ce87: sub r9, rax
    r9 = v10598;

    // 0x14137ce8a: mov rax, qword ptr [rbp - 0x20]
    rax = v8028;

    // 0x14137ceab: sub rbx, rdx
    rbx = v10508;

    // 0x14137ceb8: add r14, rbx
    r14 = v10651;

    // 0x14137cebf: mov rdx, rax
    rdx = v10608;

    // 0x14137cec6: sub r12, rdx
    r12 = v10571;

    // 0x14137ced3: add r12, rax
    r12 = v10679;

    // 0x14137cee3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3747;

    // 0x14137ceea: imul rcx, rsi
    rcx = t255;

    // 0x14137ceee: sub rcx, r10
    rcx = v10700;

    // 0x14137cef1: mov rax, qword ptr [rbp - 0x190]
    rax = v4872;

    // 0x14137cef8: sub rax, r10
    rax = v10712;

    // 0x14137cefb: add r10, rsi
    r10 = v10698;

    // 0x14137cefe: sub rax, rsi
    rax = t256;

    // 0x14137cf01: add rax, qword ptr [rbp - 0x198]
    rax = t257;

    // 0x14137cf08: add r10, rdx
    r10 = v10722;

    // 0x14137cf0b: sub rcx, rdx
    rcx = v10704;

    // 0x14137cf0e: sub rax, rdx
    rax = v10738;

    // 0x14137cf11: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8325;

    // 0x14137cf19: add r10, r12
    r10 = v10746;

    // 0x14137cf1c: sub rcx, r12
    rcx = v10754;

    // 0x14137cf1f: sub rax, r12
    rax = v10762;

    // 0x14137cf22: mov r12, qword ptr [rbp - 0x28]
    r12 = v8456;

    // 0x14137cf2a: add r10, rcx
    r10 = v10776;

    // 0x14137cf2d: sub rax, rcx
    rax = v10792;

    // 0x14137cf35: add rax, r10
    rax = v10806;

    // 0x14137cf38: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3405;

    // 0x14137cf46: sub rdi, r13
    rdi = v10524;

    // 0x14137cf49: mov rax, rdi
    rax = v10847;

    // 0x14137cf4c: sub rax, r9
    rax = v10855;

    // 0x14137cf63: mov rax, qword ptr [rbp - 0x40]
    rax = v10579;

    // 0x14137cf67: add rax, r9
    rax = v10610;

    // 0x14137cf6a: sub rdi, r9
    rdi = v10875;

    // 0x14137cf71: mov r9, rdx
    r9 = v10770;

    // 0x14137cf74: add rax, rcx
    rax = v10901;

    // 0x14137cf77: mov rdx, rax
    rdx = v10907;

    // 0x14137cf7a: sub rdi, rcx
    rdi = v10893;

    // 0x14137cf8e: add rax, rdx
    rax = v10915;

    // 0x14137cfa6: add rax, r11
    rax = v10960;

    // 0x14137cfb0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3669;

    // 0x14137cfb4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8680;

    // 0x14137cfc8: add rax, qword ptr [rbp - 0x60]
    rax = v11001;

    // 0x14137cfe1: sub rbx, r14
    rbx = v10643;

    // 0x14137cfee: add rax, rbx
    rax = v11055;

    // 0x14137cff5: sub rbx, rax
    rbx = v11047;

    // 0x14137cff8: mov r9, rax
    r9 = v11065;

    // 0x14137d005: add rax, rbx
    rax = v11079;

    // 0x14137d00c: sub rbx, rax
    rbx = v11069;

    // 0x14137d019: add rcx, rbx
    rcx = v11101;

    // 0x14137d021: add r8, rdx
    r8 = v10987;

    // 0x14137d024: add r8, qword ptr [rbp - 0x18]
    r8 = v11115;

    // 0x14137d028: add r8, r14
    r8 = v11123;

    // 0x14137d02b: add r8, r9
    r8 = v11131;

    // 0x14137d02e: add r8, rax
    r8 = v11139;

    // 0x14137d031: add r8, rcx
    r8 = v11147;

    // 0x14137d045: mov r12, rsi
    r12 = v10834;

    // 0x14137d04f: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10968;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11009;

    // 0x14038d65a: mov rsp, r12
    rsp = v11181;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t258;
    zmm0 = t259;
    zmm0 = t260;
    zmm0 = t261;
    zmm0 = t262;

    // 0x14038d691: mov r12, rsp
    r12 = v11998;

    // 0x1400af862: mov rdi, rax
    rdi = v12138;

    // 0x1400af865: mov r11, rax
    r11 = v12138;

    // 0x1400af868: xor rdi, rdx
    rdi = v12142;

    // 0x1400af86f: mov rcx, rdi
    rcx = v12155;

    // 0x1400af876: mov rsi, rdi
    rsi = v12155;

    // 0x1400af88a: mov r9, rax
    r9 = v12138;

    // 0x1400af88d: xor r9, r8
    r9 = v12184;

    // 0x1400af894: mov rcx, r9
    rcx = v12195;

    // 0x1400af89b: mov rax, r9
    rax = v12195;

    // 0x1400af8cd: mov rdi, r11
    rdi = v12146;

    // 0x1400af8d0: xor rdi, rsi
    rdi = v12263;

    // 0x1400af8d7: mov rcx, rdi
    rcx = v12274;

    // 0x1400af8de: mov r8, rdi
    r8 = v12274;

    // 0x1400af909: mov r8, r11
    r8 = v12146;

    // 0x1400af90c: xor r8, rsi
    r8 = v12330;

    // 0x1400af913: mov rcx, r8
    rcx = v12341;

    // 0x1400af91a: mov r9, r8
    r9 = v12341;

    // 0x1400af94e: mov r8, r11
    r8 = v12146;

    // 0x1400af951: xor r8, rdi
    r8 = v12413;

    // 0x1400af958: mov rcx, r8
    rcx = v12424;

    // 0x1400af95f: mov r9, r8
    r9 = v12424;

    // 0x1400af969: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v12077;

    // 0x1400af9b2: mov r13, rbp
    r13 = v12534;

    // 0x1400af9b5: sub r13, rdx
    r13 = v12536;

    // 0x1400af9c6: mov rsi, rcx
    rsi = v12453;

    // 0x1400af9e0: mov r10, rsi
    r10 = v12552;

    // 0x1400af9f0: mov r8, rbx
    r8 = v12136;

    // 0x1400af9f3: xor r8, rdi
    r8 = v12587;

    // 0x1400af9fa: mov rcx, r8
    rcx = v12598;

    // 0x1400afa01: mov rsi, r8
    rsi = v12598;

    // 0x1400afa0b: add r13, rdx
    r13 = v12505;

    // 0x1400afa1f: mov rdi, rbx
    rdi = v12136;

    // 0x1400afa22: xor rdi, rdx
    rdi = v12646;

    // 0x1400afa29: mov rcx, rdi
    rcx = v12657;

    // 0x1400afa30: mov r8, rdi
    r8 = v12657;

    // 0x1400afa5b: mov r8, rbx
    r8 = v12136;

    // 0x1400afa5e: xor r8, rdi
    r8 = v12713;

    // 0x1400afa65: mov rcx, r8
    rcx = v12724;

    // 0x1400afa6c: mov r9, r8
    r9 = v12724;

    // 0x1400afaa6: sub r12, r13
    r12 = v12811;

    // 0x1400afaa9: imul r12, rcx
    r12 = v12813;

    // 0x1400afac5: mov r8, rbx
    r8 = v12136;

    // 0x1400afacd: xor r8, rdi
    r8 = v12845;

    // 0x1400afad4: mov rcx, r8
    rcx = v12867;

    // 0x1400afadb: mov r9, r8
    r9 = v12867;

    // 0x1400afb08: mov r9, rdx
    r9 = v12948;

    // 0x1400afb15: mov rdi, rbx
    rdi = v12136;

    // 0x1400afb18: xor rdi, rdx
    rdi = v12952;

    // 0x1400afb1f: mov rcx, rdi
    rcx = v12963;

    // 0x1400afb26: mov r8, rdi
    r8 = v12963;

    // 0x1400afb45: sub r8, r13
    r8 = v13023;

    // 0x1400afb8a: mov r9, rcx
    r9 = v13118;

    // 0x1400afb97: mov rax, r11
    rax = v12146;

    // 0x1400afb9a: xor rax, rsi
    rax = v13122;

    // 0x1400afba1: mov rcx, rax
    rcx = v13133;

    // 0x1400afba8: mov rdx, rax
    rdx = v13133;

    // 0x1400afbbf: mov r8, r11
    r8 = v12146;

    // 0x1400afbc2: xor r8, rdi
    r8 = v13169;

    // 0x1400afbc9: mov rcx, r8
    rcx = v13180;

    // 0x1400afbd0: mov rax, r8
    rax = v13180;

    // 0x1400afbf2: mov rdi, r11
    rdi = v12146;

    // 0x1400afbf5: xor rdi, rsi
    rdi = v13231;

    // 0x1400afbfc: mov rcx, rdi
    rcx = v13242;

    // 0x1400afc03: mov r8, rdi
    r8 = v13242;

    // 0x1400afc3c: lea r14, [r12 + r15]
    r14 = v12821;

    // 0x1400afc40: add r14, r13
    r14 = v13327;

    // 0x1400afc52: mov r10, rbp
    r10 = v13358;

    // 0x1400afc5a: or rdx, rcx
    rdx = v13273;

    // 0x1400afc6f: mov rdi, r11
    rdi = v12146;

    // 0x1400afc72: xor rdi, rsi
    rdi = v13384;

    // 0x1400afc79: mov rcx, rdi
    rcx = v13406;

    // 0x1400afc80: mov r8, rdi
    r8 = v13406;

    // 0x1400afcb4: mov rdi, r11
    rdi = v12146;

    // 0x1400afcb7: xor rdi, rsi
    rdi = v13479;

    // 0x1400afcbe: mov rcx, rdi
    rcx = v13490;

    // 0x1400afcc5: mov rbx, rdi
    rbx = v13490;

    // 0x1400afce3: mov rdx, rbx
    rdx = v13550;

    // 0x1400afce6: sub rdx, r13
    rdx = v13557;

    // 0x1400afcec: sub rdx, r15
    rdx = v13567;

    // 0x1400afcef: sub rdx, r10
    rdx = v13575;

    // 0x1400afcf2: mov rax, qword ptr [rsp + 0x28]
    rax = v12007;

    // 0x1400afd08: mov rsi, r10
    rsi = v13593;

    // 0x1400afd0b: xor rsi, r8
    rsi = v13595;

    // 0x1400afd12: mov rcx, rsi
    rcx = v13606;

    // 0x1400afd19: mov rax, rsi
    rax = v13606;

    // 0x1400afd20: shr rax, cl
    rax = v13621;

    // 0x1400afd41: mov r8, r10
    r8 = v13593;

    // 0x1400afd44: xor r8, rsi
    r8 = v13656;

    // 0x1400afd4b: mov rcx, r8
    rcx = v13667;

    // 0x1400afd52: mov rdx, r8
    rdx = v13667;

    // 0x1400afd7d: mov rdi, r10
    rdi = v13593;

    // 0x1400afd80: xor rdi, r8
    rdi = v13723;

    // 0x1400afd87: mov rcx, rdi
    rcx = v13734;

    // 0x1400afd8e: mov rax, rdi
    rax = v13734;

    // 0x1400afdac: mov r9, r10
    r9 = v13593;

    // 0x1400afdaf: xor r9, rdi
    r9 = v13781;

    // 0x1400afdb6: mov rcx, r9
    rcx = v13792;

    // 0x1400afdbd: mov r8, r9
    r8 = v13792;

    // 0x1400afdfb: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13120;

    // 0x1400afe0c: xor r10, rax
    r10 = v13893;

    // 0x1400afe13: mov rcx, r10
    rcx = v13902;

    // 0x1400afe1a: mov rsi, r10
    rsi = v13902;

    // 0x1400afe2e: mov rcx, rsi
    rcx = v13942;

    // 0x1400afe31: sub rcx, r13
    rcx = v13949;

    // 0x1400afe37: sub rcx, r15
    rcx = v13959;

    // 0x1400afe3a: mov r8, qword ptr [rsp + 8]
    r8 = v13358;

    // 0x1400afe3f: sub rcx, r8
    rcx = v13967;

    // 0x1400afe42: sub rcx, r11
    rcx = v13977;

    // 0x1400afe52: mov rcx, qword ptr [rsp + 0x28]
    rcx = v12007;

    // 0x1400afe57: mov rax, qword ptr [rcx]
    rax = v12030;

    // 0x1400afe62: add r14, r8
    r14 = v14018;

    // 0x1400afe65: add r14, r11
    r14 = v14026;

    // 0x1400afe79: mov r15, rdi
    r15 = v13886;

    // 0x1400afe81: add rax, rdx
    rax = v14044;

    // 0x1400afe89: mov r14, qword ptr [rsp + 0x18]
    r14 = v12762;

    // 0x1400afe8e: or r14, qword ptr [rsp + 0x60]
    r14 = v14088;

    // 0x1400afe9f: mov rax, qword ptr [rsp + 0x68]
    rax = v12136;

    // 0x1400afea4: mov rdx, rax
    rdx = v14110;

    // 0x1400afea7: sub rdx, rdi
    rdx = v14112;

    // 0x1400afeaa: mov r12, qword ptr [rsp + 0x38]
    r12 = v12516;

    // 0x1400afeb3: add rdx, rdi
    rdx = v14108;

    // 0x1400afec8: add r8, rax
    r8 = v14110;

    // 0x1400afef1: sub r10, r9
    r10 = v14158;

    // 0x1400afef4: sub r8, r9
    r8 = v14144;

    // 0x1400afef7: add r11, r9
    r11 = v14168;

    // 0x1400afefe: sub r8, r10
    r8 = v14180;

    // 0x1400aff01: add r11, r10
    r11 = v14196;

    // 0x1400aff04: mov r10, qword ptr [rsp + 0x20]
    r10 = v13521;

    // 0x1400aff09: or r10, r15
    r10 = v14056;

    // 0x1400aff0c: mov r13, r10
    r13 = v14218;

    // 0x1400aff0f: or r13, qword ptr [rsp + 0x30]
    r13 = v13345;

    // 0x1400aff14: mov rdx, r13
    rdx = v14227;

    // 0x1400aff17: or rdx, r14
    rdx = v14090;

    // 0x1400aff1e: add r11, r8
    r11 = v14243;

    // 0x1400aff21: mov r9, qword ptr [rcx + 0x100]
    r9 = v2055;

    // 0x1400aff28: sub r9, rdi
    r9 = v14255;

    // 0x1400aff2b: mov rax, qword ptr [rsp + 0x50]
    rax = v12583;

    // 0x1400aff44: mov r8, qword ptr [rsp + 0x78]
    r8 = v12930;

    // 0x1400aff51: mov r8, qword ptr [rcx + 0x170]
    r8 = v10826;

    // 0x1400aff58: mov r15, qword ptr [rcx + 0x1a0]
    r15 = v12049;

    // 0x1400aff5f: mov rbp, qword ptr [rsp + 8]
    rbp = v14069;

    // 0x1400aff7c: or r11, r13
    r11 = v14227;

    // 0x1400aff83: add r11, rdi
    r11 = v14108;

    // 0x1400aff8d: mov rax, qword ptr [rsp + 0x70]
    rax = v13077;

    // 0x1400aff92: or rax, r12
    rax = v14379;

    // 0x1400aff95: or rax, r10
    rax = v14381;

    // 0x1400affa2: imul rdi, rax
    rdi = v14395;

    // 0x1400affc0: mov rdi, r8
    rdi = v14303;

    // 0x1400affc3: sub rdi, r15
    rdi = t263;

    // 0x1400affc6: mov r14, qword ptr [rsp + 0x38]
    r14 = v12516;

    // 0x1400affcf: add rdi, r15
    rdi = v14305;

    // 0x1400affe4: add r10, r8
    r10 = t264;

    // 0x1400affeb: mov r11, qword ptr [rsp + 0x40]
    r11 = v12487;

    // 0x1400b0002: sub r8, r9
    r8 = v14478;

    // 0x1400b0009: sub r10, r9
    r10 = v14458;

    // 0x1400b000c: sub r10, r8
    r10 = v14494;

    // 0x1400b000f: imul r10, rdx
    r10 = v14502;

    // 0x1400b0021: add rdx, r9
    rdx = v14516;

    // 0x1400b0024: add rdx, r8
    rdx = v14520;

    // 0x1400b0027: add rdx, r10
    rdx = t265;

    // 0x1400b003b: mov r9, r14
    r9 = v14436;

    // 0x1400b004c: add rdi, rdx
    rdi = v14563;

    // 0x1400b004f: mov r10, qword ptr [rsp + 0x30]
    r10 = v13345;

    // 0x1400b0058: sub rdx, rdi
    rdx = v14559;

    // 0x1400b0065: add r8, rdx
    r8 = v14587;

    // 0x1400b006b: mov rbx, qword ptr [rsp + 0x20]
    rbx = v13521;

    // 0x1400b0074: add rdx, rsi
    rdx = v13942;

    // 0x1400b0077: sub rdx, r8
    rdx = v14611;

    // 0x1400b0095: add rdx, qword ptr [rsp + 0x48]
    rdx = v14005;

    // 0x1400b009a: add rdx, rdi
    rdx = v14643;

    // 0x1400b009d: mov r14, qword ptr [rsp + 0x10]
    r14 = v13886;

    // 0x1400b00a6: add rdx, r8
    rdx = v14651;

    // 0x1400b00b6: add rsi, rax
    rsi = v14675;

    // 0x1400b00e6: lea rax, [rdi + rsi]
    rax = v14714;

    // 0x1400b00ee: sub rdi, rax
    rdi = v14710;

    // 0x1400b00fb: add r8, rdi
    r8 = v14730;

    // 0x1400b00fe: imul r8, qword ptr [rsp + 0x18]
    r8 = v14732;

    // 0x1400b010e: sub rdi, rsi
    rdi = v14744;

    // 0x1400b0122: sub rdi, r9
    rdi = v14764;

    // 0x1400b0136: add rax, rdx
    rax = v14704;

    // 0x1400b0139: add rax, r8
    rax = v14740;

    // 0x1400b013c: add rax, rsi
    rax = v14816;

    // 0x1400b013f: add rax, r9
    rax = v14824;

    // 0x1400b0142: add rax, r10
    rax = v14832;

    // 0x1400b0152: mov rax, qword ptr [rsp + 8]
    rax = v14069;

    // 0x1400b0161: mov r12, rcx
    r12 = v14003;

    // 0x1400b016b: pop rbp
    rbp = v11191;

    // 0x140428b6a: mov rsp, r12
    rsp = v14876;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9662;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9675;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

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
    r9 = v9884;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14247;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14360;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14411;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14536;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140428b7a: ret
    rsp = 0x7fff001ff320;

    // 0x14049a8af: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14049a8b4;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x14049a8be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f26fc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f26fda: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14137b619: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14137b64d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa9e52ec06d32843;

    // 0x14137b653: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2822;

    // 0x14137b663: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa9e52ec06d32844;

    // 0x14137b6db: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2968;

    // 0x14137b709: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3028;

    // 0x14137b737: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3088;

    // 0x14137b765: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3148;

    // 0x14137b773: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x14137b77d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x14137b795: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x14137b79c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14137b7a3: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3252;

    // 0x14137b7d9: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3320;

    // 0x14137b80b: mov r13d, esi
    *(bytes<0>*)<sym> = t350;

    // 0x14137b80e: and r13d, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x14137b83f: lea r10d, [r12 + rsi]
    *(bytes<0>*)<sym> = t350;

    // 0x14137b843: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t352;
    *(uint8_t*)0x7fff001fed0e = t353;
    *(uint8_t*)0x7fff001fed0d = t354;
    *(uint8_t*)0x7fff001fed0c = t355;
    *(uint8_t*)0x7fff001fed0b = t356;
    *(uint8_t*)0x7fff001fed0a = t357;
    *(uint8_t*)0x7fff001fed09 = t358;
    *(uint64_t*)0x7fff001fed08 = v3369;

    // 0x14137b869: and edi, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14137b86b: and r10d, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14137b87c: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t360;

    // 0x14137b880: and ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x14137b884: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137b88d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137b894: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3405;

    // 0x14137b89e: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x6f;
    *(uint8_t*)0x7fff001fecfe = 0xe0;
    *(uint8_t*)0x7fff001fecfd = 0xc9;
    *(uint8_t*)0x7fff001fecfc = 0xa5;
    *(uint8_t*)0x7fff001fecfb = 0xd2;
    *(uint8_t*)0x7fff001fecfa = 0x13;
    *(uint8_t*)0x7fff001fecf9 = 0x74;
    *(uint64_t*)0x7fff001fecf8 = v3604;

    // 0x14137b8a9: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t362;
    *(uint8_t*)0x7fff001fed6e = t363;
    *(uint8_t*)0x7fff001fed6d = t364;
    *(uint8_t*)0x7fff001fed6c = t365;
    *(uint8_t*)0x7fff001fed6b = t366;
    *(uint8_t*)0x7fff001fed6a = t367;
    *(uint8_t*)0x7fff001fed69 = t368;
    *(uint64_t*)0x7fff001fed68 = v3617;

    // 0x14137b8b4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t369;
    *(uint8_t*)0x7fff001fed66 = t370;
    *(uint8_t*)0x7fff001fed65 = t371;
    *(uint8_t*)0x7fff001fed64 = t372;
    *(uint8_t*)0x7fff001fed63 = t373;
    *(uint8_t*)0x7fff001fed62 = t374;
    *(uint8_t*)0x7fff001fed61 = t375;
    *(uint64_t*)0x7fff001fed60 = v3630;

    // 0x14137b8bf: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3643;

    // 0x14137b8c7: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t376;
    *(uint8_t*)0x7fff001fecbe = t377;
    *(uint8_t*)0x7fff001fecbd = t378;
    *(uint8_t*)0x7fff001fecbc = t379;
    *(uint8_t*)0x7fff001fecbb = t380;
    *(uint8_t*)0x7fff001fecba = t381;
    *(uint8_t*)0x7fff001fecb9 = t382;
    *(uint64_t*)0x7fff001fecb8 = v3656;

    // 0x14137b8d5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3669;

    // 0x14137b8e0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t383;
    *(uint8_t*)0x7fff001fecae = t384;
    *(uint8_t*)0x7fff001fecad = t385;
    *(uint8_t*)0x7fff001fecac = t386;
    *(uint8_t*)0x7fff001fecab = t387;
    *(uint8_t*)0x7fff001fecaa = t388;
    *(uint8_t*)0x7fff001feca9 = t389;
    *(uint64_t*)0x7fff001feca8 = v3682;

    // 0x14137b8ee: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t390;
    *(uint8_t*)0x7fff001fec7e = t391;
    *(uint8_t*)0x7fff001fec7d = t392;
    *(uint8_t*)0x7fff001fec7c = t393;
    *(uint8_t*)0x7fff001fec7b = t394;
    *(uint8_t*)0x7fff001fec7a = t395;
    *(uint8_t*)0x7fff001fec79 = t396;
    *(uint64_t*)0x7fff001fec78 = v3695;

    // 0x14137b8fc: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t397;
    *(uint8_t*)0x7fff001fec76 = t398;
    *(uint8_t*)0x7fff001fec75 = t399;
    *(uint8_t*)0x7fff001fec74 = t400;
    *(uint8_t*)0x7fff001fec73 = t401;
    *(uint8_t*)0x7fff001fec72 = t402;
    *(uint8_t*)0x7fff001fec71 = t403;
    *(uint64_t*)0x7fff001fec70 = v3708;

    // 0x14137b90a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t404;
    *(uint8_t*)0x7fff001fed16 = t405;
    *(uint8_t*)0x7fff001fed15 = t406;
    *(uint8_t*)0x7fff001fed14 = t407;
    *(uint8_t*)0x7fff001fed13 = t408;
    *(uint8_t*)0x7fff001fed12 = t409;
    *(uint8_t*)0x7fff001fed11 = t410;
    *(uint64_t*)0x7fff001fed10 = v3721;

    // 0x14137b918: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t411;
    *(uint8_t*)0x7fff001fed1e = t412;
    *(uint8_t*)0x7fff001fed1d = t413;
    *(uint8_t*)0x7fff001fed1c = t414;
    *(uint8_t*)0x7fff001fed1b = t415;
    *(uint8_t*)0x7fff001fed1a = t416;
    *(uint8_t*)0x7fff001fed19 = t417;
    *(uint64_t*)0x7fff001fed18 = v3734;

    // 0x14137b926: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t418;
    *(uint8_t*)0x7fff001fed5e = t419;
    *(uint8_t*)0x7fff001fed5d = t420;
    *(uint8_t*)0x7fff001fed5c = t421;
    *(uint8_t*)0x7fff001fed5b = t422;
    *(uint8_t*)0x7fff001fed5a = t423;
    *(uint8_t*)0x7fff001fed59 = t424;
    *(uint64_t*)0x7fff001fed58 = v3747;

    // 0x14137b937: mov qword ptr [rdi + r11], rbx
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v2919;

    // 0x14137b957: and edi, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x14137b95a: and ebx, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x14137b979: cmp ecx, edi
    *(bytes<0>*)<sym> = t426;

    // 0x14137b980: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137b98f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137b9a3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3920;

    // 0x14137b9bc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3937;

    // 0x14137b9d5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3954;

    // 0x14137b9ee: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3971;

    // 0x14137ba07: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3988;

    // 0x14137ba1c: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4003;

    // 0x14137ba2f: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137ba48: movzx eax, cl
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x14137ba70: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x986289fbb2f3552a;

    // 0x14137ba88: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t429;
    *(uint8_t*)0x7fff001fecb6 = t430;
    *(uint8_t*)0x7fff001fecb5 = t431;
    *(uint8_t*)0x7fff001fecb4 = t432;
    *(uint8_t*)0x7fff001fecb3 = t433;
    *(uint8_t*)0x7fff001fecb2 = t434;
    *(uint8_t*)0x7fff001fecb1 = t435;
    *(uint64_t*)0x7fff001fecb0 = v4111;

    // 0x14137bb37: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v4269;

    // 0x14137bb73: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v4329;

    // 0x14137bbd6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137bc0a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4537;

    // 0x14137bc40: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4658;

    // 0x14137bcab: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4137;

    // 0x14137bcce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t436;
    *(uint8_t*)0x7fff001fede6 = t437;
    *(uint8_t*)0x7fff001fede5 = t438;
    *(uint8_t*)0x7fff001fede4 = t439;
    *(uint8_t*)0x7fff001fede3 = t440;
    *(uint8_t*)0x7fff001fede2 = t441;
    *(uint8_t*)0x7fff001fede1 = t442;
    *(uint64_t*)0x7fff001fede0 = v4833;

    // 0x14137bcdf: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x9b;
    *(uint8_t*)0x7fff001fec9e = 0x35;
    *(uint8_t*)0x7fff001fec9d = 0xb3;
    *(uint8_t*)0x7fff001fec9c = 0x2b;
    *(uint8_t*)0x7fff001fec9b = 0xf6;
    *(uint8_t*)0x7fff001fec9a = 0x41;
    *(uint8_t*)0x7fff001fec99 = 0x88;
    *(uint64_t*)0x7fff001fec98 = v4852;

    // 0x14137bcf3: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0xf6;
    *(uint8_t*)0x7fff001feca6 = 0x41;
    *(uint8_t*)0x7fff001feca5 = 0x50;
    *(uint8_t*)0x7fff001feca4 = 0xed;
    *(uint8_t*)0x7fff001feca3 = 0x6b;
    *(uint8_t*)0x7fff001feca2 = 0x1c;
    *(uint8_t*)0x7fff001feca1 = 0x58;
    *(uint64_t*)0x7fff001feca0 = v4872;

    // 0x14137bd33: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4925;

    // 0x14137bd55: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14137bd66: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14137bd6c: mov dword ptr [rbp - 0x28], r9d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14137bda2: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x41;

    // 0x14137bdcb: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14137bdf3: cmp dword ptr [rbp - 8], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137bdfb: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137be01: cmp di, r10w
    *(bytes<0>*)<sym> = 0x8c;

    // 0x14137be27: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x13;
    *(uint8_t*)0x7fff001fecd2 = 0x44;
    *(uint8_t*)0x7fff001fecd1 = 0x60;
    *(uint64_t*)0x7fff001fecd0 = v5311;

    // 0x14137be4a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5342;

    // 0x14137bf07: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t443;
    *(uint8_t*)0x7fff001fecee = t444;
    *(uint8_t*)0x7fff001feced = t445;
    *(uint8_t*)0x7fff001fecec = t446;
    *(uint8_t*)0x7fff001feceb = t447;
    *(uint8_t*)0x7fff001fecea = t448;
    *(uint8_t*)0x7fff001fece9 = t449;
    *(uint64_t*)0x7fff001fece8 = v5510;

    // 0x14137bf2b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5612;

    // 0x14137bf49: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5651;

    // 0x14137bf5e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5666;

    // 0x14137bfa5: cmp r9, rax
    *(bytes<0>*)<sym> = t450;

    // 0x14137bfd3: and r8d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x14137bfd6: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v5805;

    // 0x14137c00d: mov eax, edi
    *(bytes<0>*)<sym> = t459;

    // 0x14137c00f: xor eax, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14137c033: and edx, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x14137c03b: and ecx, r12d
    *(bytes<0>*)<sym> = t462;

    // 0x14137c03e: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint8_t*)0x7fff001fed38 = t466;
    *(uint32_t*)0x7fff001fed38 = v5934;

    // 0x14137c04c: mov dword ptr [rbp - 0x90], edi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14137c05a: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14137c067: shr edx, 0xc
    *(bytes<0>*)<sym> = t467;

    // 0x14137c06a: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint32_t*)0x7fff001fed3c = v5986;

    // 0x14137c077: mov dword ptr [rbp - 0xfc], r9d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x14137c097: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6053;

    // 0x14137c09e: xor eax, 0x213d7e18
    *(bytes<0>*)<sym> = t472;

    // 0x14137c0aa: add edi, 0x3cbf044a
    *(bytes<0>*)<sym> = t473;

    // 0x14137c0b2: lea esi, [rdi + r15]
    *(bytes<0>*)<sym> = t474;

    // 0x14137c0b6: and edi, r15d
    *(bytes<0>*)<sym> = t475;

    // 0x14137c0b9: add edi, edi
    *(bytes<0>*)<sym> = t476;

    // 0x14137c0be: sub esi, edi
    *(bytes<0>*)<sym> = t477;

    // 0x14137c0ca: lea r11d, [rax + 0x3cbf044a]
    *(bytes<0>*)<sym> = t478;

    // 0x14137c0d1: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = t479;
    *(uint8_t*)0x7fff001fedda = t480;
    *(uint8_t*)0x7fff001fedd9 = t481;
    *(uint32_t*)0x7fff001fedd8 = v6133;

    // 0x14137c0dd: mov dword ptr [rbp - 0xf0], r9d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14137c0e9: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14137c0f3: and eax, edi
    *(bytes<0>*)<sym> = t482;

    // 0x14137c0f5: and r8d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x14137c0f8: and esi, edi
    *(bytes<0>*)<sym> = t484;

    // 0x14137c106: mov dword ptr [rbp - 0xe0], r9d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14137c113: shr r11d, 0xb
    *(bytes<0>*)<sym> = t485;

    // 0x14137c124: cmp dx, ax
    *(bytes<0>*)<sym> = t486;

    // 0x14137c127: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = t487;
    *(uint8_t*)0x7fff001fed2e = t488;
    *(uint8_t*)0x7fff001fed2d = t489;
    *(uint8_t*)0x7fff001fed2c = t490;
    *(uint32_t*)0x7fff001fed2c = v6184;

    // 0x14137c134: cmp bx, r8w
    *(bytes<0>*)<sym> = t491;

    // 0x14137c13c: add r11d, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x14137c142: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t493;
    *(uint8_t*)0x7fff001fecde = t494;
    *(uint8_t*)0x7fff001fecdd = t495;
    *(uint8_t*)0x7fff001fecdc = t496;
    *(uint8_t*)0x7fff001fecdb = t497;
    *(uint8_t*)0x7fff001fecda = t498;
    *(uint8_t*)0x7fff001fecd9 = t499;
    *(uint64_t*)0x7fff001fecd8 = v6309;

    // 0x14137c151: shr ebx, 0xa
    *(bytes<0>*)<sym> = t500;

    // 0x14137c154: lea ebx, [rbx + r10*2]
    *(bytes<0>*)<sym> = t501;

    // 0x14137c15a: lea eax, [r10 + r14]
    *(bytes<0>*)<sym> = t502;

    // 0x14137c15e: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = t503;
    *(uint8_t*)0x7fff001fed56 = t504;
    *(uint8_t*)0x7fff001fed55 = t505;
    *(uint8_t*)0x7fff001fed54 = t506;
    *(uint32_t*)0x7fff001fed54 = v6357;

    // 0x14137c16d: and edx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x14137c174: and edx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x14137c17e: cmp si, r8w
    *(bytes<0>*)<sym> = t509;

    // 0x14137c185: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t510;
    *(uint32_t*)0x7fff001fed48 = t511;

    // 0x14137c18b: add ebx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x14137c18d: sub ecx, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x14137c18f: and r10d, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x14137c192: mov dword ptr [rbp - 0xe4], r10d
    *(uint8_t*)0x7fff001fed4f = t514;
    *(uint8_t*)0x7fff001fed4e = t515;
    *(uint8_t*)0x7fff001fed4d = t516;
    *(uint8_t*)0x7fff001fed4c = t517;
    *(uint32_t*)0x7fff001fed4c = v6443;

    // 0x14137c199: shl ecx, 0xb
    *(bytes<0>*)<sym> = t518;

    // 0x14137c19c: or ecx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x14137c1a5: shr dword ptr [rbp - 0x58], 0x16
    *(uint8_t*)0x7fff001feddb = t520;
    *(uint8_t*)0x7fff001fedda = t521;
    *(uint8_t*)0x7fff001fedd9 = t522;
    *(uint32_t*)0x7fff001fedd8 = t523;

    // 0x14137c1ab: cmp r13w, dx
    *(bytes<0>*)<sym> = t524;

    // 0x14137c1b4: test r11d, 0x7ff
    *(bytes<0>*)<sym> = t508;

    // 0x14137c1bf: and esi, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x14137c1c2: or esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x14137c1c6: cmp word ptr [rbp - 0xe0], di
    *(bytes<0>*)<sym> = t527;

    // 0x14137c1d6: test dword ptr [rbp - 0xdc], 0x7ff
    *(bytes<0>*)<sym> = t507;

    // 0x14137c1e4: and r10d, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x14137c1e7: or r10d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x14137c242: cmp dword ptr [rbp - 0x90], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137c24d: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14137c256: add edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t523;

    // 0x14137c259: add edi, esi
    *(bytes<0>*)<sym> = t530;

    // 0x14137c25f: shr edx, 0xa
    *(bytes<0>*)<sym> = t531;

    // 0x14137c262: lea eax, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t532;

    // 0x14137c265: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t533;
    *(uint8_t*)0x7fff001fed86 = t534;
    *(uint8_t*)0x7fff001fed85 = t535;
    *(uint8_t*)0x7fff001fed84 = t536;
    *(uint8_t*)0x7fff001fed83 = t537;
    *(uint8_t*)0x7fff001fed82 = t538;
    *(uint8_t*)0x7fff001fed81 = t539;
    *(uint64_t*)0x7fff001fed80 = v6732;

    // 0x14137c271: cmp word ptr [rbp - 0xe4], r13w
    *(bytes<0>*)<sym> = t540;

    // 0x14137c27e: test ebx, 0x7ff
    *(bytes<0>*)<sym> = t541;

    // 0x14137c288: and esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t542;

    // 0x14137c28e: or esi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x14137c295: add r8d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x14137c298: sub r8d, esi
    *(bytes<0>*)<sym> = t545;

    // 0x14137c29b: shl r8d, 0x16
    *(bytes<0>*)<sym> = t546;

    // 0x14137c2a4: and ecx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14137c2a6: or ecx, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x14137c2b7: mov dword ptr [rax + r12], ecx
    *(uint8_t*)0x7fff001fedab = t549;
    *(uint8_t*)0x7fff001fedaa = t550;
    *(uint8_t*)0x7fff001feda9 = t551;
    *(uint32_t*)0x7fff001feda8 = v6877;

    // 0x14137c33d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7022;

    // 0x14137c3b9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x6d;
    *(uint8_t*)0x7fff001feda6 = 0xb7;
    *(uint8_t*)0x7fff001feda5 = 0xe3;
    *(uint8_t*)0x7fff001feda4 = 0xe6;
    *(uint8_t*)0x7fff001feda3 = 0xe5;
    *(uint8_t*)0x7fff001feda2 = 0x3c;
    *(uint8_t*)0x7fff001feda1 = 0x97;
    *(uint64_t*)0x7fff001feda0 = v7153;

    // 0x14137c485: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7389;

    // 0x14137c4cd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd5cc91d8f05eb04c;

    // 0x14137c54d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7615;

    // 0x14137c561: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7503;

    // 0x14137c573: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7664;

    // 0x14137c586: cmp r8, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x14137c5cb: cmp r10, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x14137c60a: cmp r10, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x14137c615: and ecx, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x14137c644: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7913;

    // 0x14137c652: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t556;
    *(uint8_t*)0x7fff001fed96 = t557;
    *(uint8_t*)0x7fff001fed95 = t558;
    *(uint8_t*)0x7fff001fed94 = t559;
    *(uint8_t*)0x7fff001fed93 = t560;
    *(uint8_t*)0x7fff001fed92 = t561;
    *(uint8_t*)0x7fff001fed91 = t562;
    *(uint64_t*)0x7fff001fed90 = v7944;

    // 0x14137c6a3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8028;

    // 0x14137c6b5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x52;
    *(uint8_t*)0x7fff001fed76 = 0x6e;
    *(uint8_t*)0x7fff001fed75 = 0xd7;
    *(uint8_t*)0x7fff001fed74 = 0x9d;
    *(uint8_t*)0x7fff001fed73 = 0xa0;
    *(uint8_t*)0x7fff001fed72 = 0xea;
    *(uint8_t*)0x7fff001fed71 = 0xca;
    *(uint64_t*)0x7fff001fed70 = v8057;

    // 0x14137c7a0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8325;

    // 0x14137c7e6: mov qword ptr [rax + rcx], r13
    *(uint8_t*)0x7fff001fedaf = 0x6d;
    *(uint8_t*)0x7fff001fedae = 0xb7;
    *(uint8_t*)0x7fff001fedad = 0xe3;
    *(uint8_t*)0x7fff001fedac = 0xe6;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0x3c;
    *(uint8_t*)0x7fff001feda9 = 0x97;
    *(uint64_t*)0x7fff001feda8 = v8395;

    // 0x14137c801: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7881054c7f43441;

    // 0x14137c844: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0x7a;
    *(uint8_t*)0x7fff001fed7d = 0x5d;
    *(uint8_t*)0x7fff001fed7c = 0xdd;
    *(uint8_t*)0x7fff001fed7b = 0x6c;
    *(uint8_t*)0x7fff001fed7a = 0xcb;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v8509;

    // 0x14137c8ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6f;
    *(uint8_t*)0x7fff001fede6 = 0xe0;
    *(uint8_t*)0x7fff001fede5 = 0xc9;
    *(uint8_t*)0x7fff001fede4 = 0xa5;
    *(uint8_t*)0x7fff001fede3 = 0xd2;
    *(uint8_t*)0x7fff001fede2 = 0x13;
    *(uint8_t*)0x7fff001fede1 = 0x74;
    *(uint64_t*)0x7fff001fede0 = v8680;

    // 0x14137c901: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8775;

    // 0x14137c997: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v8962;

    // 0x14137c9f9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t570;
    *(uint8_t*)0x7fff001fed8e = t571;
    *(uint8_t*)0x7fff001fed8d = t572;
    *(uint8_t*)0x7fff001fed8c = t573;
    *(uint8_t*)0x7fff001fed8b = t574;
    *(uint8_t*)0x7fff001fed8a = t575;
    *(uint8_t*)0x7fff001fed89 = t576;
    *(uint64_t*)0x7fff001fed88 = v9087;

    // 0x14137ca14: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8456;

    // 0x14137ca1e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8565;

    // 0x14137ca25: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8847;

    // 0x14137ca30: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9163;

    // 0x14137ca3a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9198;

    // 0x14137ca9c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9323;

    // 0x14137cab1: or eax, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x14137cab4: lea edx, [r9 + r15]
    *(bytes<0>*)<sym> = t577;

    // 0x14137cad3: and ebx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x14137caf1: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t579;

    // 0x14137caf5: or eax, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x14137cafa: cmp ecx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x14137cb02: cmp edx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x14137cb07: add r8d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x14137cb0d: and ebx, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x14137cb10: sub r8d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x14137cb13: sub r8d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14137cb16: and r10d, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x14137cb2e: cmp r14d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x14137cb35: add r13d, esi
    *(bytes<0>*)<sym> = t587;

    // 0x14137cb38: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t588;

    // 0x14137cb49: cmp r10d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x14137cb62: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0xdd;
    *(uint8_t*)0x7fff001fee26 = 0x35;
    *(uint8_t*)0x7fff001fee25 = 0x15;
    *(uint8_t*)0x7fff001fee24 = 0x83;
    *(uint8_t*)0x7fff001fee23 = 0x95;
    *(uint8_t*)0x7fff001fee22 = 0x10;
    *(uint8_t*)0x7fff001fee21 = 0x4a;
    *(uint64_t*)0x7fff001fee20 = v9636;

    // 0x14137cb6d: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0xdd;
    *(uint8_t*)0x7fff001fee46 = 0x35;
    *(uint8_t*)0x7fff001fee45 = 0x15;
    *(uint8_t*)0x7fff001fee44 = 0x83;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x10;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v9636;

    // 0x14137cb78: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t590;
    *(uint8_t*)0x7fff001fee4e = t591;
    *(uint8_t*)0x7fff001fee4d = t592;
    *(uint8_t*)0x7fff001fee4c = t593;
    *(uint8_t*)0x7fff001fee4b = t594;
    *(uint8_t*)0x7fff001fee4a = t595;
    *(uint8_t*)0x7fff001fee49 = t596;
    *(uint64_t*)0x7fff001fee48 = v9662;

    // 0x14137cb83: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t597;
    *(uint8_t*)0x7fff001fee76 = t598;
    *(uint8_t*)0x7fff001fee75 = t599;
    *(uint8_t*)0x7fff001fee74 = t600;
    *(uint8_t*)0x7fff001fee73 = t601;
    *(uint8_t*)0x7fff001fee72 = t602;
    *(uint8_t*)0x7fff001fee71 = t603;
    *(uint64_t*)0x7fff001fee70 = v9675;

    // 0x14137cb8b: mov qword ptr [r13 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9688;

    // 0x14137cb8f: mov qword ptr [r13 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9392;

    // 0x14137cb93: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9345;

    // 0x14137cb9d: add eax, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x14137cb9f: neg eax
    *(bytes<0>*)<sym> = t605;

    // 0x14137cba1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x14137cbc6: movzx eax, r9b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x14137cc12: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t609;
    *(uint8_t*)0x7fff001fef2e = t610;
    *(uint8_t*)0x7fff001fef2d = t611;
    *(uint8_t*)0x7fff001fef2c = t612;
    *(uint8_t*)0x7fff001fef2b = t613;
    *(uint8_t*)0x7fff001fef2a = t614;
    *(uint8_t*)0x7fff001fef29 = t615;
    *(uint64_t*)0x7fff001fef28 = v9884;

    // 0x14137cc9b: shl edi, 0xb
    *(bytes<0>*)<sym> = t616;

    // 0x14137cc9e: add edi, dword ptr [rbp - 0x104]
    *(bytes<0>*)<sym> = t617;

    // 0x14137cca9: and edi, edx
    *(bytes<0>*)<sym> = t618;

    // 0x14137ccb2: shl edx, 0x16
    *(bytes<0>*)<sym> = t619;

    // 0x14137ccb5: or edi, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14137cce0: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10147;

    // 0x14137cd06: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10184;

    // 0x14137cd25: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10219;

    // 0x14137cd44: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10254;

    // 0x14137cdac: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10381;

    // 0x14137cdfe: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x83;
    *(uint8_t*)0x7fff001fedbe = 0x95;
    *(uint8_t*)0x7fff001fedbd = 0x1c;
    *(uint8_t*)0x7fff001fedbc = 0x70;
    *(uint8_t*)0x7fff001fedbb = 0x60;
    *(uint8_t*)0x7fff001fedba = 0x40;
    *(uint8_t*)0x7fff001fedb9 = 0x73;
    *(uint64_t*)0x7fff001fedb8 = v10456;

    // 0x14137ce6c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10554;

    // 0x14137ce79: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10579;

    // 0x14137cea7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10628;

    // 0x14137cf3f: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
    *(uint64_t*)0x7fff001fefb0 = v10826;

    // 0x14137cf91: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10939;

    // 0x14137cfa9: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v10968;

    // 0x14137cfcc: mov qword ptr [rsi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0x12;
    *(uint64_t*)0x7fff001fefe8 = v11009;

    // 0x14137cfda: mov qword ptr [rsi + 0x1b0], r15
    *(uint8_t*)0x7fff001feff7 = 0xe6;
    *(uint8_t*)0x7fff001feff6 = 0xe;
    *(uint8_t*)0x7fff001feff5 = 0xf7;
    *(uint8_t*)0x7fff001feff4 = 0xf4;
    *(uint8_t*)0x7fff001feff3 = 0xd6;
    *(uint8_t*)0x7fff001feff2 = 0x92;
    *(uint8_t*)0x7fff001feff1 = 0xd8;
    *(uint64_t*)0x7fff001feff0 = v11028;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11195;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v2644;
    *(uint8_t*)0x7fff001ff2d6 = v2645;
    *(uint8_t*)0x7fff001ff2d5 = v2646;
    *(uint8_t*)0x7fff001ff2d4 = v2647;
    *(uint8_t*)0x7fff001ff2d3 = v2648;
    *(uint8_t*)0x7fff001ff2d2 = v2649;
    *(uint8_t*)0x7fff001ff2d1 = v2650;
    *(uint8_t*)0x7fff001ff2d0 = v2651;
    *(uint8_t*)0x7fff001ff2cf = v10837;
    *(uint8_t*)0x7fff001ff2ce = v10838;
    *(uint8_t*)0x7fff001ff2cd = v10839;
    *(uint8_t*)0x7fff001ff2cc = v10840;
    *(uint8_t*)0x7fff001ff2cb = v10841;
    *(uint8_t*)0x7fff001ff2ca = v10842;
    *(uint8_t*)0x7fff001ff2c9 = v10843;
    *(uint128_t*)0x7fff001ff2c8 = v11281;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t629;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v2494;
    *(uint8_t*)0x7fff001ff266 = v2495;
    *(uint8_t*)0x7fff001ff265 = v2496;
    *(uint8_t*)0x7fff001ff264 = v2497;
    *(uint8_t*)0x7fff001ff263 = v2498;
    *(uint8_t*)0x7fff001ff262 = v2499;
    *(uint8_t*)0x7fff001ff261 = v2500;
    *(uint8_t*)0x7fff001ff260 = v2501;
    *(uint8_t*)0x7fff001ff25f = v2483;
    *(uint8_t*)0x7fff001ff25e = v2484;
    *(uint8_t*)0x7fff001ff25d = v2485;
    *(uint8_t*)0x7fff001ff25c = v2486;
    *(uint8_t*)0x7fff001ff25b = v2487;
    *(uint8_t*)0x7fff001ff25a = v2488;
    *(uint8_t*)0x7fff001ff259 = v2489;
    *(uint128_t*)0x7fff001ff258 = v11492;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v9893;
    *(uint8_t*)0x7fff001ff246 = v9894;
    *(uint8_t*)0x7fff001ff245 = v9895;
    *(uint8_t*)0x7fff001ff244 = v9896;
    *(uint8_t*)0x7fff001ff243 = v9897;
    *(uint8_t*)0x7fff001ff242 = v9898;
    *(uint8_t*)0x7fff001ff241 = v9899;
    *(uint8_t*)0x7fff001ff240 = v9900;
    *(uint8_t*)0x7fff001ff23f = v2431;
    *(uint8_t*)0x7fff001ff23e = v2432;
    *(uint8_t*)0x7fff001ff23d = v2433;
    *(uint8_t*)0x7fff001ff23c = v2434;
    *(uint8_t*)0x7fff001ff23b = v2435;
    *(uint8_t*)0x7fff001ff23a = v2436;
    *(uint8_t*)0x7fff001ff239 = v2437;
    *(uint128_t*)0x7fff001ff238 = v11553;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x1;
    *(uint8_t*)0x7fff001ff21b = 0x40;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x3d;
    *(uint128_t*)0x7fff001ff218 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x7f;
    *(uint8_t*)0x7fff001ff204 = 0xff;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x1f;
    *(uint8_t*)0x7fff001ff201 = 0xf0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x2;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t631;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v2143;
    *(uint8_t*)0x7fff001ff196 = v2144;
    *(uint8_t*)0x7fff001ff195 = v2145;
    *(uint8_t*)0x7fff001ff194 = v2146;
    *(uint8_t*)0x7fff001ff193 = v2147;
    *(uint8_t*)0x7fff001ff192 = v2148;
    *(uint8_t*)0x7fff001ff191 = v2149;
    *(uint8_t*)0x7fff001ff190 = v2150;
    *(uint8_t*)0x7fff001ff18f = v9678;
    *(uint8_t*)0x7fff001ff18e = v9679;
    *(uint8_t*)0x7fff001ff18d = v9680;
    *(uint8_t*)0x7fff001ff18c = v9681;
    *(uint8_t*)0x7fff001ff18b = v9682;
    *(uint8_t*)0x7fff001ff18a = v9683;
    *(uint8_t*)0x7fff001ff189 = v9684;
    *(uint128_t*)0x7fff001ff188 = v11884;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t632;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v9665;
    *(uint8_t*)0x7fff001ff166 = v9666;
    *(uint8_t*)0x7fff001ff165 = v9667;
    *(uint8_t*)0x7fff001ff164 = v9668;
    *(uint8_t*)0x7fff001ff163 = v9669;
    *(uint8_t*)0x7fff001ff162 = v9670;
    *(uint8_t*)0x7fff001ff161 = v9671;
    *(uint8_t*)0x7fff001ff160 = v9672;
    *(uint8_t*)0x7fff001ff15f = v9652;
    *(uint8_t*)0x7fff001ff15e = v9653;
    *(uint8_t*)0x7fff001ff15d = v9654;
    *(uint8_t*)0x7fff001ff15c = v9655;
    *(uint8_t*)0x7fff001ff15b = v9656;
    *(uint8_t*)0x7fff001ff15a = v9657;
    *(uint8_t*)0x7fff001ff159 = v9658;
    *(uint128_t*)0x7fff001ff158 = v11975;

    // 0x14001df61: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff158 = v12030;

    // 0x14001df6f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff2ff = 0xe9;
    *(uint8_t*)0x7fff001ff2fe = 0x4b;
    *(uint8_t*)0x7fff001ff2fd = 0x45;
    *(uint8_t*)0x7fff001ff2fc = 0xac;
    *(uint8_t*)0x7fff001ff2fb = 0xbb;
    *(uint8_t*)0x7fff001ff2fa = 0x17;
    *(uint8_t*)0x7fff001ff2f9 = 0x51;
    *(uint64_t*)0x7fff001ff2f8 = v12049;

    // 0x14001df81: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff307 = 0x28;
    *(uint8_t*)0x7fff001ff306 = 0x58;
    *(uint8_t*)0x7fff001ff305 = 0x1c;
    *(uint8_t*)0x7fff001ff304 = 0x95;
    *(uint8_t*)0x7fff001ff303 = 0x23;
    *(uint8_t*)0x7fff001ff302 = 0x68;
    *(uint8_t*)0x7fff001ff301 = 0xef;
    *(uint64_t*)0x7fff001ff300 = v12062;

    // 0x14001df96: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001ff30f = 0xa2;
    *(uint8_t*)0x7fff001ff30e = 0xc;
    *(uint8_t*)0x7fff001ff30d = 0x3a;
    *(uint8_t*)0x7fff001ff30c = 0x53;
    *(uint8_t*)0x7fff001ff30b = 0x76;
    *(uint8_t*)0x7fff001ff30a = 0x66;
    *(uint8_t*)0x7fff001ff309 = 0x39;
    *(uint64_t*)0x7fff001ff308 = v12077;

    // 0x1400af838: push rbp
    *(uint8_t*)0x7fff001ff147 = t633;
    *(uint8_t*)0x7fff001ff146 = t634;
    *(uint8_t*)0x7fff001ff145 = t635;
    *(uint8_t*)0x7fff001ff144 = t636;
    *(uint8_t*)0x7fff001ff143 = t637;
    *(uint8_t*)0x7fff001ff142 = t638;
    *(uint8_t*)0x7fff001ff141 = t639;
    *(uint64_t*)0x7fff001ff140 = v11191;

    // 0x1400af985: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3b0854c73bc696f1;

    // 0x1400af992: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v12487;

    // 0x1400af9a3: mov qword ptr [rsp + 0x38], r10
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v12516;

    // 0x1400af9c9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x211ea1796780a60f;

    // 0x1400af9cc: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001ff0bf = 0x0;

    // 0x1400af9dd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x211ea1796780a610;

    // 0x1400afa7e: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001ff0d0 = v12762;

    // 0x1400afa97: mov qword ptr [rsp + 0x28], r12
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x7f;
    *(uint8_t*)0x7fff001ff0e4 = 0xff;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x1f;
    *(uint8_t*)0x7fff001ff0e1 = 0xf1;
    *(uint64_t*)0x7fff001ff0e0 = v12007;

    // 0x1400afab0: mov qword ptr [rsp + 0x80], rdi
    *(uint8_t*)0x7fff001ff13f = 0xbf;
    *(uint8_t*)0x7fff001ff13e = 0x37;
    *(uint8_t*)0x7fff001ff13d = 0x7b;
    *(uint8_t*)0x7fff001ff13c = 0xc5;
    *(uint8_t*)0x7fff001ff13b = 0x5b;
    *(uint8_t*)0x7fff001ff13a = 0xff;
    *(uint8_t*)0x7fff001ff139 = 0xdf;
    *(uint64_t*)0x7fff001ff138 = v12825;

    // 0x1400afac8: mov qword ptr [rsp + 0x68], rbx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v12136;

    // 0x1400afb00: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001ff137 = 0x9e;
    *(uint8_t*)0x7fff001ff136 = 0x3f;
    *(uint8_t*)0x7fff001ff135 = 0x1e;
    *(uint8_t*)0x7fff001ff134 = 0xff;
    *(uint8_t*)0x7fff001ff133 = 0xcb;
    *(uint8_t*)0x7fff001ff132 = 0xf;
    *(uint8_t*)0x7fff001ff131 = 0x91;
    *(uint64_t*)0x7fff001ff130 = v12930;

    // 0x1400afb36: mov qword ptr [rsp + 0x60], r9
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v12994;

    // 0x1400afb68: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd85a98e93daecdad;

    // 0x1400afb6e: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v13077;

    // 0x1400afb7f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd85a98e93daecdae;

    // 0x1400afb82: mov qword ptr [rsp + 0x50], r10
    *(uint8_t*)0x7fff001ff10f = 0xa2;
    *(uint8_t*)0x7fff001ff10e = 0xc;
    *(uint8_t*)0x7fff001ff10d = 0x3a;
    *(uint8_t*)0x7fff001ff10c = 0x53;
    *(uint8_t*)0x7fff001ff10b = 0x76;
    *(uint8_t*)0x7fff001ff10a = 0x66;
    *(uint8_t*)0x7fff001ff109 = 0x39;
    *(uint64_t*)0x7fff001ff108 = v12583;

    // 0x1400afc34: mov qword ptr [rsp + 0x10], r9
    *(uint64_t*)0x7fff001ff0c8 = v13120;

    // 0x1400afc49: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v13345;

    // 0x1400afc55: mov qword ptr [rsp + 8], rbp
    *(uint64_t*)0x7fff001ff0c0 = v13358;

    // 0x1400afc6a: mov qword ptr [rsp + 0x58], r11
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v12146;

    // 0x1400afca3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400afcd4: mov qword ptr [rsp + 0x20], rbp
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v13521;

    // 0x1400afe5a: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001ff107 = 0xb6;
    *(uint8_t*)0x7fff001ff106 = 0xbe;
    *(uint8_t*)0x7fff001ff105 = 0x44;
    *(uint8_t*)0x7fff001ff104 = 0x1b;
    *(uint8_t*)0x7fff001ff103 = 0x2a;
    *(uint8_t*)0x7fff001ff102 = 0x45;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v14005;

    // 0x1400afe7c: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v13886;

    // 0x1400afe84: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001ff0c7 = 0x85;
    *(uint8_t*)0x7fff001ff0c6 = 0xdf;
    *(uint8_t*)0x7fff001ff0c5 = 0x53;
    *(uint8_t*)0x7fff001ff0c4 = 0x8d;
    *(uint8_t*)0x7fff001ff0c3 = 0x10;
    *(uint8_t*)0x7fff001ff0c2 = 0xbc;
    *(uint8_t*)0x7fff001ff0c1 = 0xf;
    *(uint64_t*)0x7fff001ff0c0 = v14069;

    // 0x1400afe93: mov qword ptr [rsp + 0x18], r14
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v14090;

    // 0x1400aff64: mov qword ptr [rcx], rbp
    *(uint8_t*)0x7fff001ff15f = 0x85;
    *(uint8_t*)0x7fff001ff15e = 0xdf;
    *(uint8_t*)0x7fff001ff15d = 0x53;
    *(uint8_t*)0x7fff001ff15c = 0x8d;
    *(uint8_t*)0x7fff001ff15b = 0x10;
    *(uint8_t*)0x7fff001ff15a = 0xbc;
    *(uint8_t*)0x7fff001ff159 = 0xf;
    *(uint64_t*)0x7fff001ff158 = v14307;

    // 0x1400aff67: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint64_t*)0x7fff001ff248 = v14247;

    // 0x1400aff86: mov qword ptr [rcx + 0x100], r11
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint64_t*)0x7fff001ff258 = v14360;

    // 0x1400affb9: mov qword ptr [rcx + 0x158], r9
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint64_t*)0x7fff001ff2b0 = v14411;

    // 0x1400b002a: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001ff2cf = t640;
    *(uint8_t*)0x7fff001ff2ce = t641;
    *(uint8_t*)0x7fff001ff2cd = t642;
    *(uint8_t*)0x7fff001ff2cc = t643;
    *(uint8_t*)0x7fff001ff2cb = t644;
    *(uint8_t*)0x7fff001ff2ca = t645;
    *(uint8_t*)0x7fff001ff2c9 = t646;
    *(uint64_t*)0x7fff001ff2c8 = v14536;

    // 0x1400b00b9: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001ff2f7 = 0x91;
    *(uint8_t*)0x7fff001ff2f6 = 0xd9;
    *(uint8_t*)0x7fff001ff2f5 = 0x80;
    *(uint8_t*)0x7fff001ff2f4 = 0x29;
    *(uint8_t*)0x7fff001ff2f3 = 0x97;
    *(uint8_t*)0x7fff001ff2f2 = 0x1d;
    *(uint8_t*)0x7fff001ff2f1 = 0x3d;
    *(uint64_t*)0x7fff001ff2f0 = v14683;

    // 0x140428b6d: call 0x14038d18e
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x1;
    *(uint8_t*)0x7fff001ff153 = 0x40;
    *(uint8_t*)0x7fff001ff152 = 0x42;
    *(uint8_t*)0x7fff001ff151 = 0x8b;
    *(uint64_t*)0x7fff001ff150 = 0x140428b72;
```
