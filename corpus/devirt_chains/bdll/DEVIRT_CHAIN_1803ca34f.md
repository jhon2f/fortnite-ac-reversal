# Devirtualized pseudocode — chain bdll_1803ca34f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca34f` |
| seed | `0x505137ba1d54c504` |
| insns_emulated | `2289` |
| expected_insns | `871` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803f081d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f081d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1953 |
| raw mem_writes | 3451 |
| stmts after lifting | 5404 |
| constant-only writes before fold | 3755 |
| constant-only writes after fold  | 3755 |
| byte-stores coalesced | 280 |
| stmts killed by DCE | 1979 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803f080d
   rdx = 0xe5eda20b4adcc5f7
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803f081d
```

## CSE common sub-expressions

```
    t1 = (v2940 - v2807)
    t2 = (v2944 - v2933)
    t3 = (v2960 + v2952)
    t4 = (v2933 + v2807)
    t5 = (v3217 - v3077)
    t6 = (v3219 + v3210)
    t7 = (v3235 + v3227)
    t8 = (v5448 - v5441)
    t9 = (v5458 + v5450)
   t10 = (v5621 - v5614)
   t11 = (v5690 - v5652)
   t12 = zext<?>(v5808)
   t13 = (v5830 >> 0x15)
   t14 = (v5782 + v2807)
   t15 = (v5865 - v5846)
   t16 = (v5867 + v5875)
   t17 = zext<?>(v5918)
   t18 = zext<?>(v5921)
   t19 = zext<?>(v5929)
   t20 = zext<?>(v5937)
   t21 = (v5945 >> 0x16)
   t22 = zext<?>(v5963)
   t23 = zext<?>(v5966)
   t24 = zext<?>(v6018)
   t25 = zext<?>(v6042)
   t26 = (v6034 << 0x16)
   t27 = (v5938 | v6050)
   t28 = (v5791 >> 0x2b)
   t29 = (v6073 >> 0x2c)
   t30 = concat(0x0, (((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6151)
   t32 = zext<?>(v6230)
   t33 = zext<?>(v6239)
   t34 = (v6256 & v6057)
   t35 = (v6258 - v6265)
   t36 = (v6275 + v6283)
   t37 = (v6248 << 0x2c)
   t38 = (v6285 + v6293)
   t39 = (v6348 + v6340)
   t40 = (v6450 - v6392)
   t41 = concat(extract<63:8>(v6364), 0x1)
   t42 = (v6569 + v6392)
   t43 = (v7027 + v7017)
   t44 = (((v7115 | v7119) == 1) ? v7025 : v7111)
   t45 = (v7027 - v7172)
   t46 = zext<?>(v7302)
   t47 = (v7188 + 0x80)
   t48 = (v7391 + 0x80)
   t49 = (v7592 + 0x80)
   t50 = (v7793 + 0x80)
   t51 = (v7994 + 0x80)
   t52 = (v8195 + 0x80)
   t53 = (v8396 + 0x80)
   t54 = (v8597 + 0x80)
   t55 = (v9860 - v9858)
   t56 = (v9862 + v9849)
   t57 = (v9878 + v9870)
   t58 = (v9944 - v9858)
   t59 = (v9946 + v9926)
   t60 = (v9954 - v9888)
   t61 = (v9970 + v9962)
   t62 = (v10414 ^ v10412)
   t63 = (v10416 * v10412)
   t64 = (v10427 >> 0x3c)
   t65 = (v10436 >> 0x3a)
   t66 = zext<?>(v10447)
   t67 = (v10440 >> (zext<64>(extract<7:0>(v10429)) & 0x3f))
   t68 = (v10450 ^ v10423)
   t69 = (v10475 * v10412)
   t70 = (v10488 ^ v10486)
   t71 = (v10490 * v10486)
   t72 = (v10501 >> 0x3c)
   t73 = (v10510 >> 0x3a)
   t74 = zext<?>(v10521)
   t75 = (v10514 >> (zext<64>(extract<7:0>(v10503)) & 0x3f))
   t76 = (v10524 ^ v10497)
   t77 = (v10531 * v10486)
   t78 = (v10482 ^ v10538)
   t79 = (v10549 ^ v10542)
   t80 = (v10571 ^ v10569)
   t81 = (v10573 * v10569)
   t82 = (v10584 >> 0x3c)
   t83 = (v10593 >> 0x3a)
   t84 = zext<?>(v10604)
   t85 = (v10597 >> (zext<64>(extract<7:0>(v10586)) & 0x3f))
   t86 = (v10607 ^ v10580)
   t87 = (v10614 * v10569)
   t88 = (v10621 ^ v10538)
   t89 = (v10632 ^ v10625)
   t90 = (v10634 | v10551)
   t91 = concat(0x0, ((v10668 == 1) ? 0x1 : 0x0))
   t92 = (v10687 ^ v10672)
   t93 = (v10689 * v10672)
   t94 = (v10700 >> 0x3c)
   t95 = (v10709 >> 0x3a)
   t96 = zext<?>(v10724)
   t97 = (v10717 >> (zext<64>(extract<7:0>(v10702)) & 0x3f))
   t98 = (v9888 + v10734)
   t99 = (v10727 ^ v10696)
  t100 = (v10744 * v10672)
  t101 = (v10751 ^ v10538)
  t102 = (v10762 ^ v10755)
  t103 = concat(0x0, ((v10776 == 1) ? 0x1 : 0x0))
  t104 = (v10795 ^ v10793)
  t105 = (v10797 * v10793)
  t106 = (v10808 >> 0x3c)
  t107 = (v10817 >> 0x3a)
  t108 = zext<?>(v10828)
  t109 = (v10821 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t110 = zext<?>(v10841)
  t111 = zext<?>(v10961)
  t112 = (v10831 ^ v10804)
  t113 = (v10980 * v10793)
  t114 = (v10987 ^ v10538)
  t115 = (v11006 + v10998)
  t116 = (v11008 * v10962)
  t117 = (v11266 - v11020)
  t118 = (v11476 - v11020)
  t119 = (v11478 - v11276)
  t120 = (v11505 + v11497)
  t121 = (v11530 + v11020)
  t122 = (v11545 - v11543)
  t123 = (v11543 + v11568)
  t124 = (v11701 - v11632)
  t125 = (v12109 - v11020)
  t126 = (v12111 - v11276)
  t127 = (v12127 - v11568)
  t128 = (v12151 + v12143)
  t129 = (v11020 + v10855)
  t130 = (v12161 + v11530)
  t131 = (v12169 + v11568)
  t132 = (v12193 + v12185)
  t133 = zext<?>(v12432)
  t134 = (v12403 * v12442)
  t135 = (v12433 + v12468)
  t136 = (v12476 - v12449)
  t137 = (v12529 - v12449)
  t138 = (v12531 - v12496)
  t139 = (v12557 - v12449)
  t140 = (v12449 + v12366)
  t141 = (v12565 - v12496)
  t142 = (v12573 + v12496)
  t143 = (v12581 - v12547)
  t144 = (v12589 + v12547)
  t145 = (v12613 + v12605)
  t146 = zext<?>(v12669)
  t147 = zext<?>(v12672)
  t148 = zext<?>(v12680)
  t149 = zext<?>(v12683)
  t150 = (v12691 >> 0x1a)
  t151 = zext<?>(v12700)
  t152 = zext<?>(v12703)
  t153 = concat(0x0, (((~(v12729) & ~(v12733)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v12737)
  t155 = zext<?>(v12746)
  t156 = zext<?>(v12755)
  t157 = (v12747 << 0x1a)
  t158 = (v12684 | v12763)
  t159 = (v12777 >> 0x34)
  t160 = zext<?>(v12793)
  t161 = concat(0x0, (((~(v12811) & ~(v12815)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, ((v12831 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v12835)
  t164 = zext<?>(v12843)
  t165 = zext<?>(v12851)
  t166 = (v12860 & v12770)
  t167 = (v12852 << 0x34)
  t168 = (v12862 - v12876)
  t169 = (v12878 + v12869)
  t170 = (v12886 * v12453)
  t171 = (v12876 + v12894)
  t172 = zext<?>(v13060)
  t173 = zext<?>(v13069)
  t174 = zext<?>(v13086)
  t175 = zext<?>(v13095)
  t176 = zext<?>(v13117)
  t177 = zext<?>(v13125)
  t178 = (v13130 ^ v13128)
  t179 = (v13132 * v13128)
  t180 = (v13143 >> 0x3c)
  t181 = concat(extract<63:8>(v12667), 0xd0)
  t182 = zext<?>(v13156)
  t183 = (v13152 >> 0x10)
  t184 = zext<?>(v13166)
  t185 = (v13159 >> (zext<64>(extract<7:0>(v13145)) & 0x3f))
  t186 = concat(extract<63:8>(v13176), (extract<7:0>(v13069) & extract<7:0>(v13117)))
  t187 = concat(extract<63:8>(v13176), ((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069)))
  t188 = (v13169 ^ v13139)
  t189 = (v13192 * v13128)
  t190 = (v13205 ^ v13203)
  t191 = (v13207 * v13203)
  t192 = (v13218 >> 0x3c)
  t193 = zext<?>(v13229)
  t194 = (v13227 >> 0x10)
  t195 = zext<?>(v13239)
  t196 = (v13232 >> (zext<64>(extract<7:0>(v13220)) & 0x3f))
  t197 = (v13242 ^ v13214)
  t198 = (v13249 * v13203)
  t199 = (v13199 ^ v13256)
  t200 = (v13267 ^ v13260)
  t201 = (v13278 ^ v13276)
  t202 = (v13280 * v13276)
  t203 = (v13291 >> 0x3c)
  t204 = zext<?>(v13302)
  t205 = (v13300 >> 0x10)
  t206 = zext<?>(v13312)
  t207 = (v13305 >> (zext<64>(extract<7:0>(v13293)) & 0x3f))
  t208 = (v13315 ^ v13287)
  t209 = (v13322 * v13276)
  t210 = (v13329 ^ v13256)
  t211 = (v13340 ^ v13333)
  t212 = (v13342 | v13269)
  t213 = (v13126 ^ v13356)
  t214 = (v13358 * v13356)
  t215 = (v13369 >> 0x3c)
  t216 = zext<?>(v13380)
  t217 = (v13378 >> 0x10)
  t218 = zext<?>(v13390)
  t219 = (v13383 >> (zext<64>(extract<7:0>(v13371)) & 0x3f))
  t220 = (v13393 ^ v13365)
  t221 = (v13400 * v13356)
  t222 = (v13407 ^ v13256)
  t223 = (v13418 ^ v13411)
  t224 = (v13420 | v13349)
  t225 = concat(extract<63:8>(v13176), ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069))))
  t226 = concat(extract<63:8>(v13466), ((v13471 == 0) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v13466), (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069)))))
  t228 = concat(extract<63:8>(v13118), (extract<7:0>(v13117) & (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069))))))
  t229 = concat(extract<63:8>(v13118), ((extract<7:0>(v13117) & (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069))))) ^ (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069))))))
  t230 = zext<?>(v13499)
  t231 = zext<?>(v13502)
  t232 = zext<?>(v13505)
  t233 = zext<?>(v13514)
  t234 = zext<?>(v13523)
  t235 = zext<?>(v13531)
  t236 = zext<?>(v13723)
  t237 = zext<?>(v13734)
  t238 = concat(0x0, (((~(v13751) & ~(v13755)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v13759)
  t240 = zext<?>(v13768)
  t241 = zext<?>(v13777)
  t242 = (v13769 << 0x17)
  t243 = (v13532 | v13785)
  t244 = concat(extract<63:8>(v13778), (((~(v13862) & ~(v13866)) == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, ((((~(v13751) & ~(v13755)) == 1) ? 0x1 : 0x0) | (((~(v13862) & ~(v13866)) == 1) ? 0x1 : 0x0)))
  t246 = zext<?>(v13893)
  t247 = zext<?>(v13903)
  t248 = zext<?>(v13906)
  t249 = zext<?>(v13909)
  t250 = (v13917 & v13792)
  t251 = (v13910 << 0x2e)
  t252 = (v13919 - v13933)
  t253 = (v13935 + v13926)
  t254 = -(v13933)
  t255 = (v13933 + v14001)
  t256 = (v12894 + v14001)
  t257 = (v14013 - v14001)
  t258 = (v14021 - v14001)
  t259 = -(v14031)
  t260 = (v14029 + v14072)
  t261 = (v14039 - v14072)
  t262 = (v14047 - v14072)
  t263 = (v14155 * v12442)
  t264 = (v14163 + v14143)
  t265 = (v14196 & 0xffffffffffffff00)
  t266 = (v14198 - v14167)
  t267 = (v14205 + v14213)
  t268 = (v14223 + v14167)
  t269 = (v14194 - v14227)
  t270 = (v14243 + v14227)
  t271 = (v14468 - v14454)
  t272 = (v14464 - v14454)
  t273 = (v14544 - v14542)
  t274 = (v14579 + v14542)
  t275 = (v14593 | v10551)
  t276 = (v14595 | v10634)
  t277 = concat(0x0, ((v14628 == 0) ? 0x1 : 0x0))
  t278 = zext<?>(v14711)
  t279 = zext<?>(v14719)
  t280 = (v14720 * v14608)
  t281 = (v14727 + v14606)
  t282 = (v14733 - v14737)
  t283 = (v13983 - v14737)
  t284 = (v14759 - v14737)
  t285 = (v14791 - v14779)
  t286 = (v14799 + v14779)
  t287 = (v14848 + v9770)
  t288 = (v14865 - v14855)
  t289 = (v14877 + v14869)
  t290 = (v14879 + v11458)
  t291 = (v14867 - v14855)
  t292 = (v14927 + v14919)
  t293 = (v14869 + v12091)
  t294 = (v14929 - v14949)
  t295 = (v14953 + 0x6cc08)
  t296 = (v14975 - v14949)
  t297 = (v14999 + v14991)
  t298 = (v15009 + v14949)
  t299 = (v15033 + v15025)
  t300 = (v15093 * v10962)
  t301 = -(v15101)
  t302 = (v15113 + v15105)
  t303 = (v15105 - v15123)
  t304 = (v15135 + v15127)
  t305 = (v15157 + v15149)
  t306 = (v15149 - v15167)
  t307 = (v15179 + v15171)
  t308 = (v15201 + v15193)
  t309 = (v15215 + v15101)
  t310 = (v15223 + v15123)
  t311 = (v15239 + v15167)
  t312 = (v15271 + v15263)
  t313 = (v15273 + v12268)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2247)
  t371 = extract<55:48>(v2247)
  t372 = extract<47:40>(v2247)
  t373 = extract<39:32>(v2247)
  t374 = extract<31:24>(v2247)
  t375 = extract<23:16>(v2247)
  t376 = extract<15:8>(v2247)
  t377 = extract<63:56>(v2058)
  t378 = extract<55:48>(v2058)
  t379 = extract<47:40>(v2058)
  t380 = extract<39:32>(v2058)
  t381 = extract<31:24>(v2058)
  t382 = extract<23:16>(v2058)
  t383 = extract<15:8>(v2058)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2807)
  t399 = extract<55:48>(v2807)
  t400 = extract<47:40>(v2807)
  t401 = extract<39:32>(v2807)
  t402 = extract<31:24>(v2807)
  t403 = extract<23:16>(v2807)
  t404 = extract<15:8>(v2807)
  t405 = extract<63:56>(v3019)
  t406 = extract<55:48>(v3019)
  t407 = extract<47:40>(v3019)
  t408 = extract<39:32>(v3019)
  t409 = extract<31:24>(v3019)
  t410 = extract<23:16>(v3019)
  t411 = extract<15:8>(v3019)
  t412 = extract<63:56>(v4064)
  t413 = extract<55:48>(v4064)
  t414 = extract<47:40>(v4064)
  t415 = extract<39:32>(v4064)
  t416 = extract<31:24>(v4064)
  t417 = extract<23:16>(v4064)
  t418 = extract<15:8>(v4064)
  t419 = extract<63:56>(v4077)
  t420 = extract<55:48>(v4077)
  t421 = extract<47:40>(v4077)
  t422 = extract<39:32>(v4077)
  t423 = extract<31:24>(v4077)
  t424 = extract<23:16>(v4077)
  t425 = extract<15:8>(v4077)
  t426 = extract<63:56>(v4090)
  t427 = extract<55:48>(v4090)
  t428 = extract<47:40>(v4090)
  t429 = extract<39:32>(v4090)
  t430 = extract<31:24>(v4090)
  t431 = extract<23:16>(v4090)
  t432 = extract<15:8>(v4090)
  t433 = extract<63:56>(v4103)
  t434 = extract<55:48>(v4103)
  t435 = extract<47:40>(v4103)
  t436 = extract<39:32>(v4103)
  t437 = extract<31:24>(v4103)
  t438 = extract<23:16>(v4103)
  t439 = extract<15:8>(v4103)
  t440 = extract<63:56>(v4116)
  t441 = extract<55:48>(v4116)
  t442 = extract<47:40>(v4116)
  t443 = extract<39:32>(v4116)
  t444 = extract<31:24>(v4116)
  t445 = extract<23:16>(v4116)
  t446 = extract<15:8>(v4116)
  t447 = extract<31:0>(v5791)
  t448 = extract<63:56>(v5846)
  t449 = extract<55:48>(v5846)
  t450 = extract<47:40>(v5846)
  t451 = extract<39:32>(v5846)
  t452 = extract<31:24>(v5846)
  t453 = extract<23:16>(v5846)
  t454 = extract<15:8>(v5846)
  t455 = extract<63:56>(v5877)
  t456 = extract<55:48>(v5877)
  t457 = extract<47:40>(v5877)
  t458 = extract<39:32>(v5877)
  t459 = extract<31:24>(v5877)
  t460 = extract<23:16>(v5877)
  t461 = extract<15:8>(v5877)
  t462 = (v5918 & 0x3fffff)
  t463 = (v5808 & 0x3fffff)
  t464 = extract<31:0>(v5947)
  t465 = (extract<31:0>(v5947) & 0x3fffff)
  t466 = (v5963 & 0x3fffff)
  t467 = (0x3fffff & v5963)
  t468 = (v5966 - v6018)
  t469 = extract<31:0>(v6118)
  t470 = extract<31:0>(v6089)
  t471 = (v6230 + v6151)
  t472 = extract<63:56>(v6364)
  t473 = extract<55:48>(v6364)
  t474 = extract<47:40>(v6364)
  t475 = extract<39:32>(v6364)
  t476 = extract<31:24>(v6364)
  t477 = extract<23:16>(v6364)
  t478 = extract<15:8>(v6364)
  t479 = extract<63:56>(v6575)
  t480 = extract<55:48>(v6575)
  t481 = extract<47:40>(v6575)
  t482 = extract<39:32>(v6575)
  t483 = extract<31:24>(v6575)
  t484 = extract<23:16>(v6575)
  t485 = extract<15:8>(v6575)
  t486 = (v7025 - v7027)
  t487 = (v7025 - v7121)
  t488 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4147, v4148, v4149, v4150, v4151, v4152, v4153, v4154)
  t489 = extract<63:56>(v7011)
  t490 = extract<55:48>(v7011)
  t491 = extract<47:40>(v7011)
  t492 = extract<39:32>(v7011)
  t493 = extract<31:24>(v7011)
  t494 = extract<23:16>(v7011)
  t495 = extract<15:8>(v7011)
  t496 = extract<63:56>(v7045)
  t497 = extract<55:48>(v7045)
  t498 = extract<47:40>(v7045)
  t499 = extract<39:32>(v7045)
  t500 = extract<31:24>(v7045)
  t501 = extract<23:16>(v7045)
  t502 = extract<15:8>(v7045)
  t503 = extract<63:56>(v8798)
  t504 = extract<55:48>(v8798)
  t505 = extract<47:40>(v8798)
  t506 = extract<39:32>(v8798)
  t507 = extract<31:24>(v8798)
  t508 = extract<23:16>(v8798)
  t509 = extract<15:8>(v8798)
  t510 = extract<63:56>(v7033)
  t511 = extract<55:48>(v7033)
  t512 = extract<47:40>(v7033)
  t513 = extract<39:32>(v7033)
  t514 = extract<31:24>(v7033)
  t515 = extract<23:16>(v7033)
  t516 = extract<15:8>(v7033)
  t517 = extract<63:56>(v7037)
  t518 = extract<55:48>(v7037)
  t519 = extract<47:40>(v7037)
  t520 = extract<39:32>(v7037)
  t521 = extract<31:24>(v7037)
  t522 = extract<23:16>(v7037)
  t523 = extract<15:8>(v7037)
  t524 = extract<63:56>(v9184)
  t525 = extract<55:48>(v9184)
  t526 = extract<47:40>(v9184)
  t527 = extract<39:32>(v9184)
  t528 = extract<31:24>(v9184)
  t529 = extract<23:16>(v9184)
  t530 = extract<15:8>(v9184)
  t531 = extract<63:56>(v7053)
  t532 = extract<55:48>(v7053)
  t533 = extract<47:40>(v7053)
  t534 = extract<39:32>(v7053)
  t535 = extract<31:24>(v7053)
  t536 = extract<23:16>(v7053)
  t537 = extract<15:8>(v7053)
  t538 = extract<63:56>(v7057)
  t539 = extract<55:48>(v7057)
  t540 = extract<47:40>(v7057)
  t541 = extract<39:32>(v7057)
  t542 = extract<31:24>(v7057)
  t543 = extract<23:16>(v7057)
  t544 = extract<15:8>(v7057)
  t545 = extract<63:56>(v7067)
  t546 = extract<55:48>(v7067)
  t547 = extract<47:40>(v7067)
  t548 = extract<39:32>(v7067)
  t549 = extract<31:24>(v7067)
  t550 = extract<23:16>(v7067)
  t551 = extract<15:8>(v7067)
  t552 = extract<63:56>(v9770)
  t553 = extract<55:48>(v9770)
  t554 = extract<47:40>(v9770)
  t555 = extract<39:32>(v9770)
  t556 = extract<31:24>(v9770)
  t557 = extract<23:16>(v9770)
  t558 = extract<15:8>(v9770)
  t559 = extract<31:0>(v10429)
  t560 = extract<31:0>(v10503)
  t561 = extract<63:56>(v10551)
  t562 = extract<55:48>(v10551)
  t563 = extract<47:40>(v10551)
  t564 = extract<39:32>(v10551)
  t565 = extract<31:24>(v10551)
  t566 = extract<23:16>(v10551)
  t567 = extract<15:8>(v10551)
  t568 = extract<31:0>(v10586)
  t569 = extract<63:56>(v10634)
  t570 = extract<55:48>(v10634)
  t571 = extract<47:40>(v10634)
  t572 = extract<39:32>(v10634)
  t573 = extract<31:24>(v10634)
  t574 = extract<23:16>(v10634)
  t575 = extract<15:8>(v10634)
  t576 = extract<63:56>(v9768)
  t577 = extract<55:48>(v9768)
  t578 = extract<47:40>(v9768)
  t579 = extract<39:32>(v9768)
  t580 = extract<31:24>(v9768)
  t581 = extract<23:16>(v9768)
  t582 = extract<15:8>(v9768)
  t583 = extract<31:0>(v10702)
  t584 = extract<63:56>(v10771)
  t585 = extract<55:48>(v10771)
  t586 = extract<47:40>(v10771)
  t587 = extract<39:32>(v10771)
  t588 = extract<31:24>(v10771)
  t589 = extract<23:16>(v10771)
  t590 = extract<15:8>(v10771)
  t591 = extract<31:0>(v10810)
  t592 = extract<15:0>(v7011)
  t593 = zext<?>(v10840)
  t594 = extract<63:56>(v10842)
  t595 = extract<55:48>(v10842)
  t596 = extract<47:40>(v10842)
  t597 = extract<39:32>(v10842)
  t598 = extract<31:24>(v10841)
  t599 = extract<23:16>(v10841)
  t600 = extract<63:56>(v10907)
  t601 = extract<55:48>(v10907)
  t602 = extract<47:40>(v10907)
  t603 = extract<39:32>(v10907)
  t604 = extract<31:24>(v10907)
  t605 = extract<23:16>(v10907)
  t606 = extract<15:8>(v10907)
  t607 = (extract<31:0>(v10791) & extract<31:0>(v10670))
  t608 = extract<63:56>(v10962)
  t609 = extract<55:48>(v10962)
  t610 = extract<47:40>(v10962)
  t611 = extract<39:32>(v10962)
  t612 = extract<31:24>(v10961)
  t613 = extract<23:16>(v10961)
  t614 = extract<15:8>(v10961)
  t615 = extract<63:56>(v11276)
  t616 = extract<55:48>(v11276)
  t617 = extract<47:40>(v11276)
  t618 = extract<39:32>(v11276)
  t619 = extract<31:24>(v11276)
  t620 = extract<23:16>(v11276)
  t621 = extract<15:8>(v11276)
  t622 = extract<63:56>(v11530)
  t623 = extract<55:48>(v11530)
  t624 = extract<47:40>(v11530)
  t625 = extract<39:32>(v11530)
  t626 = extract<31:24>(v11530)
  t627 = extract<23:16>(v11530)
  t628 = extract<15:8>(v11530)
  t629 = extract<63:56>(v12268)
  t630 = extract<55:48>(v12268)
  t631 = extract<47:40>(v12268)
  t632 = extract<39:32>(v12268)
  t633 = extract<31:24>(v12268)
  t634 = extract<23:16>(v12268)
  t635 = extract<15:8>(v12268)
  t636 = (v10841 >> 0x13)
  t637 = extract<63:56>(v12442)
  t638 = extract<55:48>(v12442)
  t639 = extract<47:40>(v12442)
  t640 = extract<39:32>(v12442)
  t641 = extract<63:56>(v12627)
  t642 = extract<55:48>(v12627)
  t643 = extract<47:40>(v12627)
  t644 = extract<39:32>(v12627)
  t645 = extract<31:24>(v12627)
  t646 = extract<23:16>(v12627)
  t647 = extract<15:8>(v12627)
  t648 = extract<31:0>(v12667)
  t649 = (v12669 & 0x3ffffff)
  t650 = extract<31:0>((v12657 + v12667))
  t651 = (v12680 & 0x3ffffff)
  t652 = extract<31:0>(v12693)
  t653 = (v12700 & 0x3ffffff)
  t654 = (v12672 - v12683)
  t655 = (0x4ff3eb3f + extract<31:0>(v12735))
  t656 = (extract<31:0>(v12693) + v12737)
  t657 = (0x3ffffff & v12746)
  t658 = (0x793 + extract<31:0>(v12779))
  t659 = (v12703 - v12755)
  t660 = (v12737 & 0x3ffffff)
  t661 = (extract<31:0>(v12833) & extract<31:0>(v12735))
  t662 = (v12835 | extract<31:0>(v12817))
  t663 = (v12843 + v12793)
  t664 = extract<63:56>(v12898)
  t665 = extract<55:48>(v12898)
  t666 = extract<47:40>(v12898)
  t667 = extract<39:32>(v12898)
  t668 = extract<31:24>(v12898)
  t669 = extract<23:16>(v12898)
  t670 = extract<15:8>(v12898)
  t671 = (0x9 - extract<31:0>(v13058))
  t672 = (v13060 >> 0x1f)
  t673 = (0x7c3d3212 + extract<31:0>(v13058))
  t674 = (v13086 + 0xccc08e39)
  t675 = extract<63:56>(v13096)
  t676 = extract<55:48>(v13096)
  t677 = extract<47:40>(v13096)
  t678 = extract<39:32>(v13096)
  t679 = extract<31:24>(v13095)
  t680 = extract<23:16>(v13095)
  t681 = extract<15:8>(v13095)
  t682 = (v13095 >> 0x1f)
  t683 = extract<31:0>(v13058)
  t684 = extract<31:0>(v13154)
  t685 = extract<31:0>(v13145)
  t686 = extract<31:0>(v13220)
  t687 = extract<31:0>(v13293)
  t688 = extract<31:0>(v13371)
  t689 = ((extract<7:0>(v13117) & (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069))))) ^ (((v13471 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13069) & extract<7:0>(v13117)) ^ extract<7:0>(v13069)))))
  t690 = zext<?>(v13498)
  t691 = extract<31:0>((v13500 + v13447))
  t692 = (v13499 + 0xc0)
  t693 = (v13505 + 0x7ffed0)
  t694 = (v13502 & 0x7fffff)
  t695 = (v13514 & 0x7fffff)
  t696 = (v13523 - 0xc0)
  t697 = zext<?>(v13717)
  t698 = (v13723 & 0x7fffff)
  t699 = (v13523 - v13531)
  t700 = (v13723 + 0x7fffff)
  t701 = (v13759 + extract<31:0>(v13757))
  t702 = (0x7fffff & v13768)
  t703 = (v13734 - v13777)
  t704 = zext<?>(v13887)
  t705 = ((((~(v13751) & ~(v13755)) == 1) ? 0x1 : 0x0) | (((~(v13862) & ~(v13866)) == 1) ? 0x1 : 0x0))
  t706 = zext<?>(v13902)
  t707 = extract<31:0>((v13894 + v13904))
  t708 = (v13906 - 0x1)
  t709 = extract<63:56>(v14650)
  t710 = extract<55:48>(v14650)
  t711 = extract<47:40>(v14650)
  t712 = extract<39:32>(v14650)
  t713 = extract<31:24>(v14650)
  t714 = extract<23:16>(v14650)
  t715 = extract<15:8>(v14650)
  t716 = extract<63:56>(v14663)
  t717 = extract<55:48>(v14663)
  t718 = extract<47:40>(v14663)
  t719 = extract<39:32>(v14663)
  t720 = extract<31:24>(v14663)
  t721 = extract<23:16>(v14663)
  t722 = extract<15:8>(v14663)
  t723 = extract<63:56>(v14126)
  t724 = extract<55:48>(v14126)
  t725 = extract<47:40>(v14126)
  t726 = extract<39:32>(v14126)
  t727 = extract<31:24>(v14126)
  t728 = extract<23:16>(v14126)
  t729 = extract<15:8>(v14126)
  t730 = extract<63:56>(v14512)
  t731 = extract<55:48>(v14512)
  t732 = extract<47:40>(v14512)
  t733 = extract<39:32>(v14512)
  t734 = extract<31:24>(v14512)
  t735 = extract<23:16>(v14512)
  t736 = extract<15:8>(v14512)
  t737 = extract<63:56>(v14591)
  t738 = extract<55:48>(v14591)
  t739 = extract<47:40>(v14591)
  t740 = extract<39:32>(v14591)
  t741 = extract<31:24>(v14591)
  t742 = extract<23:16>(v14591)
  t743 = extract<15:8>(v14591)
  t744 = (0x1 & extract<31:0>(v14630))
  t745 = (v14711 | 0x1)
  t746 = extract<63:56>(v14827)
  t747 = extract<55:48>(v14827)
  t748 = extract<47:40>(v14827)
  t749 = extract<39:32>(v14827)
  t750 = extract<31:24>(v14827)
  t751 = extract<23:16>(v14827)
  t752 = extract<15:8>(v14827)
  t753 = extract<63:56>(v15047)
  t754 = extract<55:48>(v15047)
  t755 = extract<47:40>(v15047)
  t756 = extract<39:32>(v15047)
  t757 = extract<31:24>(v15047)
  t758 = extract<23:16>(v15047)
  t759 = extract<15:8>(v15047)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b8163e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815f0142: mov rbp, rsp
    rbp = v2783;

    // 0x1815f014c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1815f0154: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1815f0166: mov rax, rdx
    rax = v2805;

    // 0x1815f0173: mov r8, rdx
    r8 = v2805;

    // 0x1815f0176: mov r9, rdx
    r9 = v2805;

    // 0x1815f018b: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1815f0197: or r8, rcx
    r8 = v2822;

    // 0x1815f01c1: mov rbx, rcx
    rbx = v2925;

    // 0x1815f01d8: mov rax, rcx
    rax = v2929;

    // 0x1815f01db: mov r10, rcx
    r10 = v2929;

    // 0x1815f01de: sub rax, rsi
    rax = t1;

    // 0x1815f01e1: sub rax, r11
    rax = t2;

    // 0x1815f01ee: add rcx, rax
    rcx = t3;

    // 0x1815f01f1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1815f0201: mov r14, rbx
    r14 = v2927;

    // 0x1815f0208: add r11, rsi
    r11 = t4;

    // 0x1815f020f: add r11, rcx
    r11 = v3000;

    // 0x1815f0226: mov rcx, r10
    rcx = v2942;

    // 0x1815f0239: mov rcx, r10
    rcx = v2942;

    // 0x1815f023c: mov rbx, r10
    rbx = v2942;

    // 0x1815f025e: mov r11, r10
    r11 = v3119;

    // 0x1815f0291: or r10, r11
    r10 = v3165;

    // 0x1815f0294: imul r10, rdx
    r10 = v3067;

    // 0x1815f02ac: mov rcx, rsi
    rcx = v2807;

    // 0x1815f02af: sub rcx, rbx
    rcx = t5;

    // 0x1815f02b2: add rcx, rax
    rcx = t6;

    // 0x1815f02bf: add r8, rcx
    r8 = t7;

    // 0x1815f02cc: mov rbx, r9
    rbx = v2831;

    // 0x1815f02cf: mov r10, r9
    r10 = v2831;

    // 0x1815f02d2: xor r10, rsi
    r10 = v3245;

    // 0x1815f02d9: mov rdx, r10
    rdx = v3258;

    // 0x1815f02e6: mov r9, r10
    r9 = v3258;

    // 0x1815f0304: mov r10, rbx
    r10 = v3247;

    // 0x1815f0307: mov r14, rbx
    r14 = v3247;

    // 0x1815f030a: xor r10, rsi
    r10 = v3319;

    // 0x1815f0311: mov rdx, r10
    rdx = v3332;

    // 0x1815f0318: mov rbx, r10
    rbx = v3332;

    // 0x1815f0346: mov rbx, r14
    rbx = v3323;

    // 0x1815f0349: mov r15, r14
    r15 = v3323;

    // 0x1815f034c: xor rbx, r10
    rbx = v3393;

    // 0x1815f0353: mov rdx, rbx
    rdx = v3406;

    // 0x1815f035a: mov r14, rbx
    r14 = v3406;

    // 0x1815f0388: mov r14, r15
    r14 = v3397;

    // 0x1815f038b: mov r13, r15
    r13 = v3397;

    // 0x1815f0392: xor r14, rbx
    r14 = v3466;

    // 0x1815f0399: mov rdx, r14
    rdx = v3490;

    // 0x1815f03a0: mov r15, r14
    r15 = v3490;

    // 0x1815f03df: mov r14, r13
    r14 = v3470;

    // 0x1815f03e2: xor r14, r10
    r14 = v3581;

    // 0x1815f03e9: mov rdx, r14
    rdx = v3592;

    // 0x1815f03f0: mov r15, r14
    r15 = v3592;

    // 0x1815f041e: mov r13, rax
    r13 = v3657;

    // 0x1815f0428: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1815f043a: mov rbx, rsi
    rbx = v3677;

    // 0x1815f0444: mov rdx, rbx
    rdx = v3690;

    // 0x1815f0451: mov r9, rbx
    r9 = v3690;

    // 0x1815f046b: mov r14, rsi
    r14 = v3677;

    // 0x1815f0475: mov rdx, r14
    rdx = v3758;

    // 0x1815f047c: mov r15, r12
    r15 = v2673;

    // 0x1815f047f: mov r12, r14
    r12 = v3758;

    // 0x1815f04a4: mov rbx, rsi
    rbx = v3677;

    // 0x1815f04ae: mov rdx, rbx
    rdx = v3826;

    // 0x1815f04b5: mov r14, rbx
    r14 = v3826;

    // 0x1815f04cf: mov rdx, rcx
    rdx = v3861;

    // 0x1815f04f0: mov r9, rcx
    r9 = v3901;

    // 0x1815f050c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2927;

    // 0x1815f0521: sub rbx, r11
    rbx = v3971;

    // 0x1815f0528: mov rcx, rdx
    rcx = v3868;

    // 0x1815f053c: mov r14, rsi
    r14 = v3677;

    // 0x1815f0546: mov rdx, r14
    rdx = v4007;

    // 0x1815f054d: mov r13, r14
    r13 = v4007;

    // 0x1815f0561: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x1815f0568: mov rdx, qword ptr [r15 + 0x38]
    rdx = v2050;

    // 0x1815f0570: mov rdx, qword ptr [r15 + 0x78]
    rdx = v2048;

    // 0x1815f057b: mov rdx, qword ptr [r15 + 0x80]
    rdx = v2049;

    // 0x1815f0586: mov rdx, qword ptr [r15 + 0xa0]
    rdx = v2055;

    // 0x1815f0594: mov rdi, qword ptr [r15 + 0xb8]
    rdi = v2054;

    // 0x1815f05b0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2876;

    // 0x1815f05b4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3087;

    // 0x1815f05c3: mov rdi, r8
    rdi = v3951;

    // 0x1815f05eb: mov r10, rdx
    r10 = v4210;

    // 0x1815f05fc: mov r8, rsi
    r8 = v3677;

    // 0x1815f0606: mov rdx, r8
    rdx = v4241;

    // 0x1815f060d: mov r9, r8
    r9 = v4241;

    // 0x1815f0624: add rbx, r11
    rbx = v3921;

    // 0x1815f0627: sub r9, rbx
    r9 = v4285;

    // 0x1815f0641: mov rdi, rsi
    rdi = v3677;

    // 0x1815f0644: mov r9, rsi
    r9 = v3677;

    // 0x1815f064e: mov rdx, r9
    rdx = v4331;

    // 0x1815f0655: mov r11, qword ptr [rbp - 0x10]
    r11 = v2867;

    // 0x1815f0660: mov rsi, r9
    rsi = v4331;

    // 0x1815f0671: add r15, rbx
    r15 = v4292;

    // 0x1815f0685: mov r9, rdi
    r9 = v4320;

    // 0x1815f0688: mov rbx, rdi
    rbx = v4320;

    // 0x1815f0692: mov rdx, r9
    rdx = v4419;

    // 0x1815f0699: mov r10, r9
    r10 = v4419;

    // 0x1815f06c1: sub rdx, r15
    rdx = v4474;

    // 0x1815f06cf: mov r14, rdx
    r14 = v4497;

    // 0x1815f06ee: mov r11, rdx
    r11 = v4538;

    // 0x1815f0702: mov r9, rbx
    r9 = v4410;

    // 0x1815f070c: mov rdx, r9
    rdx = v4564;

    // 0x1815f0713: mov r10, r9
    r10 = v4564;

    // 0x1815f0749: mov r9, rbx
    r9 = v4410;

    // 0x1815f074c: mov r13, rbx
    r13 = v4410;

    // 0x1815f075a: mov rdx, r9
    rdx = v4655;

    // 0x1815f0761: mov r10, r9
    r10 = v4655;

    // 0x1815f0778: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3397;

    // 0x1815f077c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3019;

    // 0x1815f07b6: mov r9, r13
    r9 = v4635;

    // 0x1815f07c0: mov rdx, r9
    rdx = v4776;

    // 0x1815f07c7: mov rdi, r9
    rdi = v4776;

    // 0x1815f07de: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3189;

    // 0x1815f07f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3550;

    // 0x1815f080c: mov rax, rdi
    rax = v4843;

    // 0x1815f080f: sub rax, r15
    rax = v4861;

    // 0x1815f0812: sub rax, r14
    rax = v4863;

    // 0x1815f082c: mov r10, r12
    r10 = v4830;

    // 0x1815f082f: xor r10, r9
    r10 = v4889;

    // 0x1815f0836: mov rdx, r10
    rdx = v4900;

    // 0x1815f083d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2867;

    // 0x1815f0847: mov r8, r10
    r8 = v4900;

    // 0x1815f0861: mov r11, r12
    r11 = v4830;

    // 0x1815f0864: xor r11, r10
    r11 = v4959;

    // 0x1815f086b: mov rdx, r11
    rdx = v4970;

    // 0x1815f0872: mov r13, r11
    r13 = v4970;

    // 0x1815f0897: mov r10, r12
    r10 = v4830;

    // 0x1815f089a: xor r10, r9
    r10 = v5025;

    // 0x1815f08a1: mov rdx, r10
    rdx = v5036;

    // 0x1815f08a8: mov r11, r10
    r11 = v5036;

    // 0x1815f08e7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3119;

    // 0x1815f08f0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4497;

    // 0x1815f08fb: add r8, r15
    r8 = v4387;

    // 0x1815f0908: sub r9, r8
    r9 = v5152;

    // 0x1815f092a: mov rdx, r12
    rdx = v4830;

    // 0x1815f092d: xor rdx, rsi
    rdx = v5195;

    // 0x1815f0934: mov r10, rdx
    r10 = v5206;

    // 0x1815f093b: mov r11, rdx
    r11 = v5206;

    // 0x1815f096d: mov rbx, rdx
    rbx = v5273;

    // 0x1815f097a: mov r10, r12
    r10 = v4830;

    // 0x1815f097d: xor r10, rsi
    r10 = v5282;

    // 0x1815f0984: mov rdx, r10
    rdx = v5293;

    // 0x1815f098b: mov r11, r10
    r11 = v5293;

    // 0x1815f09a2: sub r11, r15
    r11 = v5337;

    // 0x1815f09a5: sub r11, rdi
    r11 = v5344;

    // 0x1815f09a8: sub r11, r14
    r11 = v5352;

    // 0x1815f09ab: sub r11, r9
    r11 = v5360;

    // 0x1815f09bb: add r8, qword ptr [rbp - 0x78]
    r8 = v4051;

    // 0x1815f09bf: add r8, r9
    r8 = v5386;

    // 0x1815f09cf: mov r10, rbx
    r10 = v5280;

    // 0x1815f09d6: add rcx, rax
    rcx = v5404;

    // 0x1815f09e7: mov r9, qword ptr [rbp - 0x10]
    r9 = v2867;

    // 0x1815f09ee: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4064;

    // 0x1815f09f2: sub rdx, rax
    rdx = t8;

    // 0x1815f09ff: add rcx, rdx
    rcx = t9;

    // 0x1815f0a02: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4210;

    // 0x1815f0a06: or rsi, qword ptr [rbp - 0x50]
    rsi = v3953;

    // 0x1815f0a0a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5162;

    // 0x1815f0a0e: mov rdx, rbx
    rdx = v5477;

    // 0x1815f0a11: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4484;

    // 0x1815f0a15: or rdx, rdi
    rdx = v5481;

    // 0x1815f0a1c: mov r8, qword ptr [rbp - 0x20]
    r8 = v5107;

    // 0x1815f0a20: or rdx, r8
    rdx = v5501;

    // 0x1815f0a23: or rdx, rsi
    rdx = v5470;

    // 0x1815f0a26: or rdx, r10
    rdx = v5412;

    // 0x1815f0a29: mov r14, r10
    r14 = v5412;

    // 0x1815f0a44: add rcx, rdx
    rcx = v5543;

    // 0x1815f0a4b: mov rax, qword ptr [rbp - 0x68]
    rax = v3397;

    // 0x1815f0a64: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2833;

    // 0x1815f0a72: or rcx, rax
    rcx = v5582;

    // 0x1815f0a75: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4077;

    // 0x1815f0a7c: sub rdx, rcx
    rdx = t10;

    // 0x1815f0a7f: mov rax, rsi
    rax = v5470;

    // 0x1815f0a82: mov r11, rsi
    r11 = v5470;

    // 0x1815f0a8d: mov rsi, rdx
    rsi = v5623;

    // 0x1815f0a90: add rcx, rax
    rcx = v5614;

    // 0x1815f0a93: mov r10, qword ptr [rbp - 0x70]
    r10 = v4410;

    // 0x1815f0a9e: add rax, r10
    rax = v5670;

    // 0x1815f0aa1: sub rsi, rax
    rsi = v5650;

    // 0x1815f0aa4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4116;

    // 0x1815f0aab: sub rdx, rcx
    rdx = t11;

    // 0x1815f0aae: sub rdx, r10
    rdx = v5692;

    // 0x1815f0ab1: add r10, rcx
    r10 = v5652;

    // 0x1815f0ab4: mov rax, rsi
    rax = v5682;

    // 0x1815f0abb: mov rcx, r8
    rcx = v5501;

    // 0x1815f0abe: sub rdx, rax
    rdx = v5700;

    // 0x1815f0ac1: sub rsi, rax
    rsi = v5682;

    // 0x1815f0ac4: add r10, rax
    r10 = v5708;

    // 0x1815f0acb: sub rsi, rdx
    rsi = v5732;

    // 0x1815f0ace: add r10, rdx
    r10 = v5740;

    // 0x1815f0ad5: add r10, rsi
    r10 = v5760;

    // 0x1815f0ae8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4103;

    // 0x1815f0af3: lea r8d, [r12 + rsi]
    r8 = t12;

    // 0x1815f0af7: mov r13d, r8d
    r13 = t12;

    // 0x1815f0afa: sub r8d, eax
    r8 = t12;

    // 0x1815f0afd: mov rax, r12
    rax = v4830;

    // 0x1815f0b04: mov r15, rsi
    r15 = v5791;

    // 0x1815f0b07: shr r15, 0x15
    r15 = t13;

    // 0x1815f0b0e: add rdx, qword ptr [rbp - 0x80]
    rdx = t14;

    // 0x1815f0b16: mov rax, qword ptr [rbp - 0x60]
    rax = v4090;

    // 0x1815f0b1a: sub rax, rdx
    rax = t15;

    // 0x1815f0b27: add rax, rdx
    rax = t16;

    // 0x1815f0b2e: mov r9, rdi
    r9 = v5481;

    // 0x1815f0b31: or r9, rcx
    r9 = v5722;

    // 0x1815f0b34: or r9, r11
    r9 = v5633;

    // 0x1815f0b41: mov edx, esi
    rdx = t17;

    // 0x1815f0b43: and edx, r14d
    rdx = t18;

    // 0x1815f0b46: and r13d, r14d
    r13 = t19;

    // 0x1815f0b49: and r8d, r14d
    r8 = t20;

    // 0x1815f0b4c: mov rax, rsi
    rax = v5791;

    // 0x1815f0b4f: shr rax, 0x16
    rax = t21;

    // 0x1815f0b53: mov r11, r12
    r11 = v4830;

    // 0x1815f0b5a: lea edi, [r11 + rax]
    rdi = t22;

    // 0x1815f0b5e: and eax, r14d
    rax = t23;

    // 0x1815f0b71: add edi, ecx
    rdi = t22;

    // 0x1815f0b73: mov edx, edi
    rdx = t22;

    // 0x1815f0b75: and edx, r14d
    rdx = t24;

    // 0x1815f0b78: sub edi, r15d
    rdi = t22;

    // 0x1815f0b7b: sub edi, ebx
    rdi = t22;

    // 0x1815f0b7d: and r14d, edi
    r14 = t25;

    // 0x1815f0b80: shl rdi, 0x16
    rdi = t26;

    // 0x1815f0b84: or r8, rdi
    r8 = t27;

    // 0x1815f0b87: mov r13, r12
    r13 = v4830;

    // 0x1815f0b8e: mov rdi, rsi
    rdi = v5791;

    // 0x1815f0b91: shr rsi, 0x2b
    rsi = t28;

    // 0x1815f0b98: shr rdi, 0x2c
    rdi = t29;

    // 0x1815f0ba5: seta r12b
    r12 = t30;

    // 0x1815f0bba: or eax, r12d
    rax = t31;

    // 0x1815f0bdd: add r13d, edi
    r13 = t32;

    // 0x1815f0be0: add r13d, eax
    r13 = t33;

    // 0x1815f0be3: sub r13d, edx
    r13 = t33;

    // 0x1815f0bf0: and rax, r8
    rax = t34;

    // 0x1815f0bf3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5846;

    // 0x1815f0bf7: sub rax, rdx
    rax = t35;

    // 0x1815f0bfa: sub rax, r9
    rax = v6267;

    // 0x1815f0c07: add rax, rcx
    rax = t36;

    // 0x1815f0c0a: shl r13, 0x2c
    r13 = t37;

    // 0x1815f0c0e: add rax, r13
    rax = t38;

    // 0x1815f0c11: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5877;

    // 0x1815f0c15: sub rcx, r9
    rcx = v6308;

    // 0x1815f0c18: add r9, rdx
    r9 = v6265;

    // 0x1815f0c1b: mov r11, qword ptr [rbp - 0x28]
    r11 = v5162;

    // 0x1815f0c23: sub rcx, rax
    rcx = v6310;

    // 0x1815f0c26: add r9, rax
    r9 = v6318;

    // 0x1815f0c33: add rax, r9
    rax = t39;

    // 0x1815f0c36: mov r9, qword ptr [rbp - 0x90]
    r9 = v5412;

    // 0x1815f0c41: add rax, rcx
    rax = v6350;

    // 0x1815f0c4d: or rsi, qword ptr [rbp - 0xf8]
    rsi = v3165;

    // 0x1815f0c54: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3397;

    // 0x1815f0c58: mov r8, qword ptr [rbp - 0x70]
    r8 = v4410;

    // 0x1815f0c5f: mov rdx, r9
    rdx = v6358;

    // 0x1815f0c62: mov r14, r9
    r14 = v6358;

    // 0x1815f0c65: mov r13, qword ptr [rbp - 0x20]
    r13 = v5107;

    // 0x1815f0c69: or rdx, r13
    rdx = v6406;

    // 0x1815f0c6c: or rsi, r11
    rsi = v6383;

    // 0x1815f0c6f: or rsi, rdx
    rsi = v6415;

    // 0x1815f0c72: imul rsi, rdi
    rsi = v6394;

    // 0x1815f0c76: mov r9, qword ptr [rbp - 0x58]
    r9 = v4186;

    // 0x1815f0c84: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x1815f0c88: sub rdi, r8
    rdi = t40;

    // 0x1815f0c97: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3771;

    // 0x1815f0c9e: mov r15, qword ptr [rbp - 0x40]
    r15 = v5418;

    // 0x1815f0ca6: mov r9, qword ptr [rbp - 0x48]
    r9 = v5551;

    // 0x1815f0cc4: setne al
    rax = t41;

    // 0x1815f0cc7: or al, bl
    rax = t41;

    // 0x1815f0cc9: and al, cl
    rax = t41;

    // 0x1815f0cce: or rax, qword ptr [rbp - 0x50]
    rax = v6553;

    // 0x1815f0cd2: or rax, rdx
    rax = v6555;

    // 0x1815f0cd5: imul rax, rdi
    rax = v6452;

    // 0x1815f0cd9: mov rdx, r8
    rdx = v6392;

    // 0x1815f0cdc: add rax, r8
    rax = t42;

    // 0x1815f0ce1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4129;

    // 0x1815f0ce8: sub rdx, rsi
    rdx = v6573;

    // 0x1815f0ceb: sbb rcx, rcx
    rcx = v6583;

    // 0x1815f0d00: add rax, rcx
    rax = v6619;

    // 0x1815f0d0f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4538;

    // 0x1815f0d1c: mov rcx, rdx
    rcx = v6592;

    // 0x1815f0d23: add rcx, rsi
    rcx = v6590;

    // 0x1815f0d3a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4051;

    // 0x1815f0d3e: mov rax, rdx
    rax = v6704;

    // 0x1815f0d41: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4813;

    // 0x1815f0d48: sub rax, rsi
    rax = v6706;

    // 0x1815f0d63: add rcx, rsi
    rcx = v6708;

    // 0x1815f0d7a: mov r10, qword ptr [rbp - 0x100]
    r10 = v2970;

    // 0x1815f0d81: mov rcx, rdx
    rcx = v6704;

    // 0x1815f0da6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3657;

    // 0x1815f0dc9: add rcx, rdx
    rcx = v6817;

    // 0x1815f0dd1: sub rdx, rcx
    rdx = v6813;

    // 0x1815f0dde: add rsi, rdx
    rsi = v6839;

    // 0x1815f0de6: sub rdx, rsi
    rdx = v6831;

    // 0x1815f0df3: add rdi, rdx
    rdi = v6861;

    // 0x1815f0dfa: sub rdx, rdi
    rdx = v6853;

    // 0x1815f0e07: add r8, rdx
    r8 = v6883;

    // 0x1815f0e0e: sub rdx, r8
    rdx = v6875;

    // 0x1815f0e1b: add r9, rdx
    r9 = v6905;

    // 0x1815f0e22: add rax, r10
    rax = v6770;

    // 0x1815f0e25: add rax, rcx
    rax = v6919;

    // 0x1815f0e28: add rax, rsi
    rax = v6927;

    // 0x1815f0e2b: add rax, rdi
    rax = v6935;

    // 0x1815f0e2e: add rax, r8
    rax = v6943;

    // 0x1815f0e31: add rax, r9
    rax = v6951;

    // 0x1815f0e4b: pop rbp
    rbp = v2057;

    // 0x18039a199: mov rsp, r12
    rsp = v6476;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6491;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5772;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6364;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6442;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6575;

    // 0x180291f30: mov rax, rcx
    rax = v7025;

    // 0x18029206d: lea r9, [rdx + r8]
    r9 = t43;

    // 0x180292074: cmovbe r9, rcx
    r9 = t44;

    // 0x180292386: movdqu xmm0, xmmword ptr [rdx]
    zmm0 = 0x0;

    // 0x18029238a: movdqu xmm5, xmmword ptr [rdx + r8 - 0x10]
    zmm5 = 0x0;

    // 0x18029239e: mov r9, rcx
    r9 = v7025;

    // 0x1802923ac: sub rdx, r9
    rdx = t45;

    // 0x1802923f0: movdqu xmm3, xmmword ptr [rdx + 0x60]
    zmm3 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t47;

    // 0x1802923eb: movdqu xmm2, xmmword ptr [rdx + 0x50]
    zmm2 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t48;

    // 0x1802923e6: movdqu xmm1, xmmword ptr [rdx + 0x40]
    zmm1 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t49;

    // 0x1802923ce: movdqu xmm4, xmmword ptr [rdx + 0x30]
    zmm4 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t50;

    // 0x1802923c9: movdqu xmm3, xmmword ptr [rdx + 0x20]
    zmm3 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t51;

    // 0x1802923c4: movdqu xmm2, xmmword ptr [rdx + 0x10]
    zmm2 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t52;

    // 0x1802923c0: movdqu xmm1, xmmword ptr [rdx]
    zmm1 = t46;

    // 0x1802923f5: movdqu xmm4, xmmword ptr [rdx + 0x70]
    zmm4 = t46;

    // 0x180292415: add rdx, 0x80
    rdx = t53;

    // 0x1802923eb: movdqu xmm2, xmmword ptr [rdx + 0x50]
    zmm2 = 0x0;

    // 0x1802923f0: movdqu xmm3, xmmword ptr [rdx + 0x60]
    zmm3 = t46;

    // 0x1802923f5: movdqu xmm4, xmmword ptr [rdx + 0x70]
    zmm4 = 0x0;

    // 0x180292415: add rdx, 0x80
    rdx = t54;

    // 0x180292434: mov r11, r9
    r11 = v8825;

    // 0x18029249d: movdqu xmm1, xmmword ptr [rdx + r9 - 0x20]
    zmm1 = 0x0;

    // 0x180390143: pop rax
    rax = v7089;

    // 0x18039025e: pop rbx
    rbx = v7045;

    // 0x18039025f: pop rax
    rax = v9060;

    // 0x1803901b4: pop rax
    rax = v9187;

    // 0x181578932: mov rax, qword ptr [r12]
    rax = v9614;

    // 0x1809f1ed5: mov rbp, rsp
    rbp = v9746;

    // 0x1809f1edf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v9184;

    // 0x1809f1ee7: mov rdi, qword ptr [r12 + 0x178]
    rdi = v7067;

    // 0x1809f1ef6: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v9707;

    // 0x1809f1f29: mov rsi, rdx
    rsi = v9832;

    // 0x1809f1f3d: mov rdx, rcx
    rdx = v9783;

    // 0x1809f1f47: mov rcx, rdi
    rcx = v9770;

    // 0x1809f1f4a: sub rcx, r8
    rcx = t55;

    // 0x1809f1f4d: add rcx, rax
    rcx = t56;

    // 0x1809f1f5a: add r9, rcx
    r9 = t57;

    // 0x1809f1f5d: imul r9, rsi
    r9 = v9880;

    // 0x1809f1f78: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v9692;

    // 0x1809f1f91: mov rcx, r10
    rcx = v9768;

    // 0x1809f1f94: sub rcx, r8
    rcx = t58;

    // 0x1809f1f97: add rcx, rax
    rcx = t59;

    // 0x1809f1f9a: sub rcx, r9
    rcx = t60;

    // 0x1809f1fa7: add r13, rcx
    r13 = t61;

    // 0x1809f1fb4: mov r8, r14
    r8 = v9922;

    // 0x1809f1fbe: mov rax, r8
    rax = v9991;

    // 0x1809f1fcd: mov r11, r8
    r11 = v9991;

    // 0x1809f1fda: xor r11, r8
    r11 = v9991;

    // 0x1809f1feb: mov rdx, r14
    rdx = v9922;

    // 0x1809f1ff5: mov rax, r14
    rax = v10063;

    // 0x1809f1ffc: mov rdi, r14
    rdi = v10063;

    // 0x1809f2009: xor rdi, r14
    rdi = v10063;

    // 0x1809f202a: mov r14, rdx
    r14 = v10054;

    // 0x1809f2034: mov rax, r14
    rax = v10135;

    // 0x1809f203b: mov r15, r14
    r15 = v10135;

    // 0x1809f2048: xor r15, r14
    r15 = v10135;

    // 0x1809f2069: mov r15, rdx
    r15 = v10054;

    // 0x1809f2077: mov rax, r15
    rax = v10217;

    // 0x1809f2085: mov r12, r15
    r12 = v10217;

    // 0x1809f2092: xor r12, r15
    r12 = v10217;

    // 0x1809f20a9: imul r13, rsi
    r13 = v9972;

    // 0x1809f20c8: mov r15, rdx
    r15 = v10054;

    // 0x1809f20d2: mov rax, r15
    rax = v10330;

    // 0x1809f20d9: mov r12, r15
    r12 = v10330;

    // 0x1809f20e6: xor r12, r15
    r12 = v10330;

    // 0x1809f2109: mov r12, rax
    r12 = v10408;

    // 0x1809f2116: mov r15, r10
    r15 = v9768;

    // 0x1809f2119: xor r15, rdi
    r15 = t62;

    // 0x1809f211c: imul r15, rdi
    r15 = t63;

    // 0x1809f2120: mov rax, r15
    rax = v10423;

    // 0x1809f2123: shr rax, 0x3c
    rax = t64;

    // 0x1809f2127: mov r14, r15
    r14 = v10423;

    // 0x1809f212c: shr r14, cl
    r14 = t65;

    // 0x1809f212f: mov ecx, eax
    rcx = t66;

    // 0x1809f2131: shr r14, cl
    r14 = t67;

    // 0x1809f213e: xor r14, r15
    r14 = t68;

    // 0x1809f2141: imul r14, rdi
    r14 = t69;

    // 0x1809f214f: mov r15, r10
    r15 = v9768;

    // 0x1809f2152: xor r15, r11
    r15 = t70;

    // 0x1809f2155: imul r15, r11
    r15 = t71;

    // 0x1809f2159: mov rax, r15
    rax = v10497;

    // 0x1809f215c: shr rax, 0x3c
    rax = t72;

    // 0x1809f2160: mov rdi, r15
    rdi = v10497;

    // 0x1809f2165: shr rdi, cl
    rdi = t73;

    // 0x1809f2168: mov ecx, eax
    rcx = t74;

    // 0x1809f216a: shr rdi, cl
    rdi = t75;

    // 0x1809f216d: xor rdi, r15
    rdi = t76;

    // 0x1809f2170: imul rdi, r11
    rdi = t77;

    // 0x1809f2174: xor r14, rdi
    r14 = t78;

    // 0x1809f2181: xor rdx, r14
    rdx = t79;

    // 0x1809f2195: mov r14, r10
    r14 = v9768;

    // 0x1809f2198: xor r14, r11
    r14 = t80;

    // 0x1809f219b: imul r14, r11
    r14 = t81;

    // 0x1809f219f: mov rax, r14
    rax = v10580;

    // 0x1809f21a2: shr rax, 0x3c
    rax = t82;

    // 0x1809f21a6: mov r15, r14
    r15 = v10580;

    // 0x1809f21ab: shr r15, cl
    r15 = t83;

    // 0x1809f21ae: mov ecx, eax
    rcx = t84;

    // 0x1809f21b0: shr r15, cl
    r15 = t85;

    // 0x1809f21b3: xor r15, r14
    r15 = t86;

    // 0x1809f21b6: imul r15, r11
    r15 = t87;

    // 0x1809f21ba: xor r15, rdi
    r15 = t88;

    // 0x1809f21c7: xor rax, r15
    rax = t89;

    // 0x1809f21d8: or rax, rdx
    rax = t90;

    // 0x1809f21db: sete r14b
    r14 = t91;

    // 0x1809f21e9: mov rsi, r10
    rsi = v9768;

    // 0x1809f21f3: mov r15, r10
    r15 = v9768;

    // 0x1809f21f6: xor r15, r11
    r15 = t92;

    // 0x1809f21f9: imul r15, r11
    r15 = t93;

    // 0x1809f21fd: mov rax, r15
    rax = v10696;

    // 0x1809f2200: shr rax, 0x3c
    rax = t94;

    // 0x1809f2204: mov r12, r15
    r12 = v10696;

    // 0x1809f220c: shr r12, cl
    r12 = t95;

    // 0x1809f220f: mov ecx, eax
    rcx = t96;

    // 0x1809f2211: shr r12, cl
    r12 = t97;

    // 0x1809f221b: add r9, rax
    r9 = t98;

    // 0x1809f221e: xor r12, r15
    r12 = t99;

    // 0x1809f2221: imul r12, r11
    r12 = t100;

    // 0x1809f2225: xor r12, rdi
    r12 = t101;

    // 0x1809f2234: xor rcx, r12
    rcx = t102;

    // 0x1809f223e: sete al
    rax = t103;

    // 0x1809f2241: mov r11, rax
    r11 = v10789;

    // 0x1809f224e: mov r15, rsi
    r15 = v10674;

    // 0x1809f2251: xor r15, r10
    r15 = t104;

    // 0x1809f2254: imul r15, r10
    r15 = t105;

    // 0x1809f2258: mov rax, r15
    rax = v10804;

    // 0x1809f225b: shr rax, 0x3c
    rax = t106;

    // 0x1809f225f: mov r12, r15
    r12 = v10804;

    // 0x1809f2264: shr r12, cl
    r12 = t107;

    // 0x1809f2267: mov ecx, eax
    rcx = t108;

    // 0x1809f2269: shr r12, cl
    r12 = t109;

    // 0x1809f226c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9610;

    // 0x1809f2273: movzx eax, word ptr [rcx + 8]
    rax = t110;

    // 0x1809f227b: mov rax, qword ptr [rcx]
    rax = v9647;

    // 0x1809f2285: mov rax, qword ptr [rcx + 0x38]
    rax = v8806;

    // 0x1809f228d: mov rax, qword ptr [rcx + 0x50]
    rax = v9171;

    // 0x1809f2298: mov rax, qword ptr [rcx + 0x78]
    rax = v8790;

    // 0x1809f22a0: mov rax, qword ptr [rcx + 0x80]
    rax = v8798;

    // 0x1809f22ae: mov rax, qword ptr [rcx + 0x170]
    rax = v9348;

    // 0x1809f22b9: mov rax, qword ptr [rcx + 0x198]
    rax = v9666;

    // 0x1809f22c7: mov rax, qword ptr [rcx + 0x1a0]
    rax = v9679;

    // 0x1809f22da: and r11d, r14d
    r11 = t111;

    // 0x1809f22e4: xor r12, r15
    r12 = t112;

    // 0x1809f22e7: imul r12, r10
    r12 = t113;

    // 0x1809f22eb: xor r12, rdi
    r12 = t114;

    // 0x1809f22ee: sub r12, r8
    r12 = v10991;

    // 0x1809f22fb: add rax, r12
    rax = t115;

    // 0x1809f22fe: imul rax, r11
    rax = t116;

    // 0x1809f2302: add rax, r8
    rax = v11016;

    // 0x1809f230f: mov rdi, rbx
    rdi = v10959;

    // 0x1809f2312: xor rdi, r9
    rdi = v11028;

    // 0x1809f2319: mov rsi, rdi
    rsi = v11039;

    // 0x1809f2320: mov r11, qword ptr [rbp - 0x20]
    r11 = v9856;

    // 0x1809f232f: mov r8, rdi
    r8 = v11039;

    // 0x1809f233a: shr r8, cl
    r8 = v11075;

    // 0x1809f234a: mov r14, rbx
    r14 = v10959;

    // 0x1809f234d: xor r14, r10
    r14 = v11098;

    // 0x1809f2354: mov rsi, r14
    rsi = v11109;

    // 0x1809f235b: mov rdi, r14
    rdi = v11109;

    // 0x1809f2381: mov r10, rbx
    r10 = v10959;

    // 0x1809f2384: xor r10, r9
    r10 = v11164;

    // 0x1809f238b: mov rsi, r10
    rsi = v11175;

    // 0x1809f2392: mov r14, r10
    r14 = v11175;

    // 0x1809f23c7: mov r8, qword ptr [rbp - 0x18]
    r8 = v9832;

    // 0x1809f23dc: sub r13, rax
    r13 = t117;

    // 0x1809f23df: imul r13, rdx
    r13 = v11268;

    // 0x1809f23f4: mov r14, rbx
    r14 = v10959;

    // 0x1809f23f7: xor r14, r10
    r14 = v11289;

    // 0x1809f23fe: mov rsi, r14
    rsi = v11300;

    // 0x1809f2405: mov r15, r14
    r15 = v11300;

    // 0x1809f2421: mov r11, r8
    r11 = v11348;

    // 0x1809f2443: mov r10, rbx
    r10 = v10959;

    // 0x1809f2446: xor r10, r9
    r10 = v11383;

    // 0x1809f244d: mov rsi, r10
    rsi = v11394;

    // 0x1809f2454: mov r8, r10
    r8 = v11394;

    // 0x1809f247d: mov rcx, r8
    rcx = v11458;

    // 0x1809f2480: sub rcx, rax
    rcx = t118;

    // 0x1809f2487: sub rcx, r13
    rcx = t119;

    // 0x1809f2494: add r15, rcx
    r15 = t120;

    // 0x1809f249b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9856;

    // 0x1809f24a4: lea rdx, [r15 + r13]
    rdx = v11276;

    // 0x1809f24ac: lea r9, [rdx + rax]
    r9 = t121;

    // 0x1809f24ba: sub r10, r9
    r10 = t122;

    // 0x1809f24c4: imul r10, rcx
    r10 = v11547;

    // 0x1809f24c8: mov r11, rbx
    r11 = v10959;

    // 0x1809f24cb: mov r13, rbx
    r13 = v10959;

    // 0x1809f24f9: add r9, r10
    r9 = t123;

    // 0x1809f2506: mov rsi, rbx
    rsi = v10959;

    // 0x1809f2509: xor rsi, r14
    rsi = v11640;

    // 0x1809f2510: mov r12, rsi
    r12 = v11651;

    // 0x1809f251f: mov rdi, rsi
    rdi = v11651;

    // 0x1809f2537: sub r8, r9
    r8 = t124;

    // 0x1809f254b: mov rsi, r11
    rsi = v11572;

    // 0x1809f254e: xor rsi, r9
    rsi = v11722;

    // 0x1809f2555: mov r12, rsi
    r12 = v11733;

    // 0x1809f255c: mov r14, rsi
    r14 = v11733;

    // 0x1809f2567: shr r14, cl
    r14 = v11750;

    // 0x1809f258b: mov rsi, r11
    rsi = v11572;

    // 0x1809f258e: xor rsi, r14
    rsi = v11793;

    // 0x1809f2595: mov rdx, rsi
    rdx = v11804;

    // 0x1809f259c: mov r12, rsi
    r12 = v11804;

    // 0x1809f25dc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9909;

    // 0x1809f2604: mov r14, r11
    r14 = v11572;

    // 0x1809f2607: xor r14, r9
    r14 = v11940;

    // 0x1809f260e: mov rsi, r14
    rsi = v11962;

    // 0x1809f2615: mov r12, r14
    r12 = v11962;

    // 0x1809f2647: mov r12, rsi
    r12 = v12029;

    // 0x1809f2654: xor r11, rdx
    r11 = v12038;

    // 0x1809f265b: mov rsi, r11
    rsi = v12047;

    // 0x1809f2662: mov r14, r11
    r14 = v12047;

    // 0x1809f2680: mov rcx, r14
    rcx = v12091;

    // 0x1809f2683: sub rcx, rax
    rcx = t125;

    // 0x1809f2686: sub rcx, qword ptr [rbp - 0x30]
    rcx = t126;

    // 0x1809f268a: sub rcx, r15
    rcx = v12119;

    // 0x1809f268d: sub rcx, r10
    rcx = t127;

    // 0x1809f2690: sub rcx, r8
    rcx = v12135;

    // 0x1809f269d: add rdi, rcx
    rdi = t128;

    // 0x1809f26a0: add rax, qword ptr [rbp - 0xa8]
    rax = t129;

    // 0x1809f26a7: add rax, qword ptr [rbp - 0x38]
    rax = t130;

    // 0x1809f26ab: add rax, r10
    rax = t131;

    // 0x1809f26ae: add rax, r8
    rax = v12177;

    // 0x1809f26bb: add rcx, rax
    rcx = t132;

    // 0x1809f26be: mov rdx, rcx
    rdx = v12195;

    // 0x1809f26cb: mov r10, qword ptr [rbp - 0x58]
    r10 = v10054;

    // 0x1809f26cf: mov r8, r10
    r8 = v12207;

    // 0x1809f26d9: mov rsi, r8
    rsi = v12218;

    // 0x1809f26e0: mov r9, r8
    r9 = v12218;

    // 0x1809f26fb: add rdx, rdi
    rdx = v12203;

    // 0x1809f270c: mov rcx, r10
    rcx = v12207;

    // 0x1809f2716: mov rsi, rcx
    rsi = v12298;

    // 0x1809f271d: mov r10, rcx
    r10 = v12298;

    // 0x1809f2720: mov rdi, rcx
    rdi = v12298;

    // 0x1809f272d: xor r9, r8
    r9 = v12218;

    // 0x1809f2734: xor r10, rdi
    r10 = v12313;

    // 0x1809f2748: mov r13, qword ptr [rbp - 0x20]
    r13 = v9856;

    // 0x1809f2773: mov r14, r13
    r14 = v12364;

    // 0x1809f277c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10842;

    // 0x1809f2780: shr esi, cl
    rsi = t133;

    // 0x1809f2782: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10962;

    // 0x1809f2789: or rcx, qword ptr [rbp - 0xc0]
    rcx = v12440;

    // 0x1809f2790: imul rax, rcx
    rax = t134;

    // 0x1809f2794: mov r11, rcx
    r11 = v12442;

    // 0x1809f27a8: add rsi, rcx
    rsi = t135;

    // 0x1809f27ab: sub rsi, rax
    rsi = t136;

    // 0x1809f27ae: imul rsi, qword ptr [rbp - 0x28]
    rsi = v12484;

    // 0x1809f27b3: mov r8, rsi
    r8 = v12492;

    // 0x1809f27b6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11902;

    // 0x1809f27ba: or rdi, qword ptr [rbp - 0x78]
    rdi = v11555;

    // 0x1809f27c2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11429;

    // 0x1809f27c6: or rsi, rdi
    rsi = v12500;

    // 0x1809f27c9: mov r9, qword ptr [rbp - 0x50]
    r9 = v10868;

    // 0x1809f27d1: sub rdi, rax
    rdi = t137;

    // 0x1809f27d4: sub rdi, r8
    rdi = t138;

    // 0x1809f27d7: imul rdi, rsi
    rdi = v12539;

    // 0x1809f27ec: sub rsi, rax
    rsi = t139;

    // 0x1809f27ef: add rax, rdx
    rax = t140;

    // 0x1809f27f2: sub rsi, r8
    rsi = t141;

    // 0x1809f27f5: add rax, r8
    rax = t142;

    // 0x1809f27f8: sub rsi, rdi
    rsi = t143;

    // 0x1809f27fb: add rax, rdi
    rax = t144;

    // 0x1809f2808: add rcx, rax
    rcx = t145;

    // 0x1809f280f: add rcx, rsi
    rcx = v12615;

    // 0x1809f2835: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9770;

    // 0x1809f283c: mov r8d, r13d
    r8 = t146;

    // 0x1809f283f: and r8d, edx
    r8 = t147;

    // 0x1809f2842: lea ecx, [rax + r13]
    rcx = t148;

    // 0x1809f2846: and ecx, edx
    rcx = t149;

    // 0x1809f2848: mov r9, r13
    r9 = v12667;

    // 0x1809f284b: shr r9, 0x1a
    r9 = t150;

    // 0x1809f284f: mov ebx, r9d
    rbx = t151;

    // 0x1809f2852: and ebx, edx
    rbx = t152;

    // 0x1809f2854: mov rdi, rax
    rdi = v12657;

    // 0x1809f2860: seta sil
    rsi = t153;

    // 0x1809f2864: add edi, esi
    rdi = t154;

    // 0x1809f2866: add r9d, edi
    r9 = t155;

    // 0x1809f2869: and edx, r9d
    rdx = t156;

    // 0x1809f286c: shl r9, 0x1a
    r9 = t157;

    // 0x1809f2870: or rcx, r9
    rcx = t158;

    // 0x1809f2873: mov r8, r13
    r8 = v12667;

    // 0x1809f2876: shr r8, 0x34
    r8 = t159;

    // 0x1809f287e: add eax, r8d
    rax = t160;

    // 0x1809f2886: seta r8b
    r8 = t161;

    // 0x1809f2892: sete dl
    rdx = t162;

    // 0x1809f2895: and edx, esi
    rdx = t163;

    // 0x1809f2897: or edx, r8d
    rdx = t164;

    // 0x1809f289a: add edx, eax
    rdx = t165;

    // 0x1809f28a6: and r10, rcx
    r10 = t166;

    // 0x1809f28a9: shl rdx, 0x34
    rdx = t167;

    // 0x1809f28ad: mov rax, qword ptr [rbp - 0x60]
    rax = v10894;

    // 0x1809f28b1: sub r10, rax
    r10 = t168;

    // 0x1809f28b4: add r10, rdx
    r10 = t169;

    // 0x1809f28b7: imul r10, r11
    r10 = t170;

    // 0x1809f28bb: add rax, r10
    rax = t171;

    // 0x1809f28c2: mov r15, qword ptr [rbp - 0x68]
    r15 = v10920;

    // 0x1809f2926: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9768;

    // 0x1809f292d: sub eax, edx
    rax = t172;

    // 0x1809f292f: shr eax, 0x1f
    rax = t173;

    // 0x1809f293b: add ecx, edx
    rcx = t174;

    // 0x1809f293d: add ecx, 0xccc08e39
    rcx = t175;

    // 0x1809f2947: mov r12d, ecx
    r12 = t175;

    // 0x1809f294a: shr r12d, 0x1f
    r12 = t176;

    // 0x1809f294e: mov edi, edx
    rdi = t177;

    // 0x1809f295a: mov rdx, rdi
    rdx = v13126;

    // 0x1809f295d: xor rdx, r9
    rdx = t178;

    // 0x1809f2960: imul rdx, r9
    rdx = t179;

    // 0x1809f2964: mov rbx, rdx
    rbx = v13139;

    // 0x1809f2967: shr rbx, 0x3c
    rbx = t180;

    // 0x1809f296b: mov rsi, rdx
    rsi = v13139;

    // 0x1809f296e: mov r13b, byte ptr [rbp - 1]
    r13 = t181;

    // 0x1809f2972: mov ecx, r13d
    rcx = t182;

    // 0x1809f2975: shr rsi, cl
    rsi = t183;

    // 0x1809f2978: mov ecx, ebx
    rcx = t184;

    // 0x1809f297a: shr rsi, cl
    rsi = t185;

    // 0x1809f297d: mov ebx, eax
    rbx = t173;

    // 0x1809f297f: and bl, r12b
    rbx = t186;

    // 0x1809f2982: xor bl, al
    rbx = t187;

    // 0x1809f2984: xor rsi, rdx
    rsi = t188;

    // 0x1809f2987: imul rsi, r9
    rsi = t189;

    // 0x1809f2995: mov rdx, rdi
    rdx = v13126;

    // 0x1809f2998: xor rdx, r11
    rdx = t190;

    // 0x1809f299b: imul rdx, r11
    rdx = t191;

    // 0x1809f299f: mov r9, rdx
    r9 = v13214;

    // 0x1809f29a2: shr r9, 0x3c
    r9 = t192;

    // 0x1809f29a6: mov rax, rdx
    rax = v13214;

    // 0x1809f29a9: mov ecx, r13d
    rcx = t193;

    // 0x1809f29ac: shr rax, cl
    rax = t194;

    // 0x1809f29af: mov ecx, r9d
    rcx = t195;

    // 0x1809f29b2: shr rax, cl
    rax = t196;

    // 0x1809f29b5: xor rax, rdx
    rax = t197;

    // 0x1809f29b8: imul rax, r11
    rax = t198;

    // 0x1809f29bc: xor rsi, rax
    rsi = t199;

    // 0x1809f29c9: xor r9, rsi
    r9 = t200;

    // 0x1809f29d6: mov rdx, rdi
    rdx = v13126;

    // 0x1809f29d9: xor rdx, r14
    rdx = t201;

    // 0x1809f29dc: imul rdx, r14
    rdx = t202;

    // 0x1809f29e0: mov rsi, rdx
    rsi = v13287;

    // 0x1809f29e3: shr rsi, 0x3c
    rsi = t203;

    // 0x1809f29e7: mov r11, rdx
    r11 = v13287;

    // 0x1809f29ea: mov ecx, r13d
    rcx = t204;

    // 0x1809f29ed: shr r11, cl
    r11 = t205;

    // 0x1809f29f0: mov ecx, esi
    rcx = t206;

    // 0x1809f29f2: shr r11, cl
    r11 = t207;

    // 0x1809f29f5: xor r11, rdx
    r11 = t208;

    // 0x1809f29f8: imul r11, r14
    r11 = t209;

    // 0x1809f29fc: xor r11, rax
    r11 = t210;

    // 0x1809f2a09: xor rsi, r11
    rsi = t211;

    // 0x1809f2a0c: or rsi, r9
    rsi = t212;

    // 0x1809f2a19: xor rdi, r9
    rdi = t213;

    // 0x1809f2a1c: imul rdi, r9
    rdi = t214;

    // 0x1809f2a20: mov rdx, rdi
    rdx = v13365;

    // 0x1809f2a23: shr rdx, 0x3c
    rdx = t215;

    // 0x1809f2a27: mov r11, rdi
    r11 = v13365;

    // 0x1809f2a2a: mov ecx, r13d
    rcx = t216;

    // 0x1809f2a2d: shr r11, cl
    r11 = t217;

    // 0x1809f2a30: mov ecx, edx
    rcx = t218;

    // 0x1809f2a32: shr r11, cl
    r11 = t219;

    // 0x1809f2a35: xor r11, rdi
    r11 = t220;

    // 0x1809f2a38: imul r11, r9
    r11 = t221;

    // 0x1809f2a3c: xor r11, rax
    r11 = t222;

    // 0x1809f2a49: xor rdx, r11
    rdx = t223;

    // 0x1809f2a60: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11572;

    // 0x1809f2a74: or rdx, rsi
    rdx = t224;

    // 0x1809f2a77: not bl
    rbx = t225;

    // 0x1809f2a79: setne dl
    rdx = t226;

    // 0x1809f2a7c: and dl, bl
    rdx = t227;

    // 0x1809f2a7e: and r12b, dl
    r12 = t228;

    // 0x1809f2a81: xor r12b, dl
    r12 = t229;

    // 0x1809f2a84: movzx edx, r12b
    rdx = t230;

    // 0x1809f2a88: lea r12d, [rdx + r15]
    r12 = t231;

    // 0x1809f2a8c: add edx, r15d
    rdx = t232;

    // 0x1809f2a8f: add edx, 0x7ffed0
    rdx = t233;

    // 0x1809f2a95: and r12d, ecx
    r12 = t234;

    // 0x1809f2a98: and edx, ecx
    rdx = t235;

    // 0x1809f2a9a: mov rbx, r9
    rbx = v13445;

    // 0x1809f2a9d: mov r13, r9
    r13 = v13445;

    // 0x1809f2aad: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10920;

    // 0x1809f2b0c: adc r14d, ebx
    r14 = t236;

    // 0x1809f2b0f: mov r9d, r14d
    r9 = t236;

    // 0x1809f2b12: and r9d, ecx
    r9 = t237;

    // 0x1809f2b1a: seta al
    rax = t238;

    // 0x1809f2b1d: add r14d, ecx
    r14 = t239;

    // 0x1809f2b20: add r14d, eax
    r14 = t240;

    // 0x1809f2b23: and ecx, r14d
    rcx = t241;

    // 0x1809f2b26: shl r14, 0x17
    r14 = t242;

    // 0x1809f2b2a: or rdx, r14
    rdx = t243;

    // 0x1809f2b52: seta cl
    rcx = t244;

    // 0x1809f2b58: or al, cl
    rax = t245;

    // 0x1809f2b5d: adc esi, ebx
    rsi = t246;

    // 0x1809f2b5f: movzx eax, al
    rax = t247;

    // 0x1809f2b62: lea ecx, [rsi + rax]
    rcx = t248;

    // 0x1809f2b65: dec ecx
    rcx = t249;

    // 0x1809f2b71: and rax, rdx
    rax = t250;

    // 0x1809f2b74: shl rcx, 0x2e
    rcx = t251;

    // 0x1809f2b78: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12898;

    // 0x1809f2b7c: sub rax, rdx
    rax = t252;

    // 0x1809f2b7f: add rax, rcx
    rax = t253;

    // 0x1809f2b82: mov r11, qword ptr [rbp - 0x20]
    r11 = v9856;

    // 0x1809f2b8f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11624;

    // 0x1809f2b96: mov r15, r13
    r15 = v13970;

    // 0x1809f2b9d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v11598;

    // 0x1809f2ba4: or r15, r12
    r15 = v13981;

    // 0x1809f2ba7: mov rsi, r15
    rsi = v13983;

    // 0x1809f2bad: mov r9, qword ptr [rbp - 0x28]
    r9 = v11248;

    // 0x1809f2bb1: imul rax, r9
    rax = v13943;

    // 0x1809f2bc3: mov rdi, rsi
    rdi = v13992;

    // 0x1809f2bc6: sub rdi, rdx
    rdi = t254;

    // 0x1809f2bc9: sub rcx, rdx
    rcx = t254;

    // 0x1809f2bcc: lea r8, [rdx + rax]
    r8 = t255;

    // 0x1809f2bd0: add r10, rax
    r10 = t256;

    // 0x1809f2bd3: sub rdi, rax
    rdi = t257;

    // 0x1809f2bd6: sub rcx, rax
    rcx = t258;

    // 0x1809f2bd9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11429;

    // 0x1809f2bdd: or rsi, qword ptr [rbp - 0x78]
    rsi = v11555;

    // 0x1809f2be1: neg r10
    r10 = t259;

    // 0x1809f2be4: imul r10, rsi
    r10 = v14064;

    // 0x1809f2be8: add r8, r10
    r8 = t260;

    // 0x1809f2beb: sub rdi, r10
    rdi = t261;

    // 0x1809f2bee: sub rcx, r10
    rcx = t262;

    // 0x1809f2bf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v11902;

    // 0x1809f2bf9: add r8, rdi
    r8 = v14076;

    // 0x1809f2bfc: sub rcx, rdi
    rcx = v14092;

    // 0x1809f2c07: add rcx, r8
    rcx = v14106;

    // 0x1809f2c18: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10933;

    // 0x1809f2c2f: imul rdi, qword ptr [rbp - 0x38]
    rdi = t263;

    // 0x1809f2c34: add rdi, r8
    rdi = t264;

    // 0x1809f2c3a: mov rdx, r11
    rdx = v13951;

    // 0x1809f2c43: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10907;

    // 0x1809f2c4a: mov rax, r11
    rax = v14194;

    // 0x1809f2c4d: and rax, 0xffffffffffffff00
    rax = t265;

    // 0x1809f2c53: sub rax, rdi
    rax = t266;

    // 0x1809f2c5a: add rax, r8
    rax = t267;

    // 0x1809f2c5d: imul rax, r9
    rax = v14215;

    // 0x1809f2c61: add rax, rdi
    rax = t268;

    // 0x1809f2c64: sub r11, rax
    r11 = t269;

    // 0x1809f2c67: imul r11, rsi
    r11 = v14235;

    // 0x1809f2c6b: mov rsi, r12
    rsi = v13981;

    // 0x1809f2c71: mov r10, r13
    r10 = v13970;

    // 0x1809f2c78: or r10, rsi
    r10 = v14249;

    // 0x1809f2c81: mov rsi, rdi
    rsi = v14272;

    // 0x1809f2c91: mov r8, r10
    r8 = v14265;

    // 0x1809f2c97: add r10, rsi
    r10 = v14299;

    // 0x1809f2c9a: mov r9, r10
    r9 = v14315;

    // 0x1809f2c9d: sub r10, r8
    r10 = v14315;

    // 0x1809f2ca0: mov r8, rsi
    r8 = v14299;

    // 0x1809f2ce3: or rsi, r10
    rsi = v14417;

    // 0x1809f2ce6: add r11, rax
    r11 = t270;

    // 0x1809f2cf3: imul rdi, rsi
    rdi = v14462;

    // 0x1809f2cf7: mov rax, rsi
    rax = v14447;

    // 0x1809f2cfa: sub rax, r11
    rax = t271;

    // 0x1809f2d01: sub rdi, r11
    rdi = t272;

    // 0x1809f2d04: sub rdi, rax
    rdi = v14482;

    // 0x1809f2d07: add rax, r11
    rax = v14454;

    // 0x1809f2d0a: mov r13, qword ptr [rbp - 0x90]
    r13 = v12036;

    // 0x1809f2d15: add rax, rdi
    rax = v14498;

    // 0x1809f2d22: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9802;

    // 0x1809f2d29: or rdi, rsi
    rdi = v14526;

    // 0x1809f2d2c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13096;

    // 0x1809f2d30: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9768;

    // 0x1809f2d37: sub rsi, rdx
    rsi = t273;

    // 0x1809f2d3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v12500;

    // 0x1809f2d3e: or rdi, r14
    rdi = v14554;

    // 0x1809f2d41: or rdi, r13
    rdi = v14556;

    // 0x1809f2d44: mov r10, qword ptr [rbp - 0x18]
    r10 = v11429;

    // 0x1809f2d48: or rdi, r10
    rdi = v14563;

    // 0x1809f2d4b: imul rdi, rsi
    rdi = v14546;

    // 0x1809f2d4f: add rdi, rdx
    rdi = t274;

    // 0x1809f2d52: mov r8, rdi
    r8 = v14583;

    // 0x1809f2d55: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10771;

    // 0x1809f2d5c: or rsi, qword ptr [rbp - 0x118]
    rsi = t275;

    // 0x1809f2d63: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10920;

    // 0x1809f2d67: mov rdi, rdx
    rdi = v14602;

    // 0x1809f2d6a: mov r11, qword ptr [rbp - 0x108]
    r11 = v10946;

    // 0x1809f2d76: or rsi, qword ptr [rbp - 0x120]
    rsi = t276;

    // 0x1809f2d7d: setne bl
    rbx = t277;

    // 0x1809f2d82: mov r9, qword ptr [rbp - 0x130]
    r9 = v10390;

    // 0x1809f2d90: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9610;

    // 0x1809f2d97: mov r9, qword ptr [rbp - 0x10]
    r9 = v12268;

    // 0x1809f2d9f: mov r9, qword ptr [rbp - 0x50]
    r9 = v12627;

    // 0x1809f2dc1: and esi, ebx
    rsi = t278;

    // 0x1809f2dc3: or esi, dword ptr [rbp - 0x28]
    rsi = t279;

    // 0x1809f2dc6: imul rsi, rdi
    rsi = t280;

    // 0x1809f2dd8: add rsi, r11
    rsi = t281;

    // 0x1809f2ddb: sub rax, rsi
    rax = t282;

    // 0x1809f2dec: imul rcx, r15
    rcx = v14757;

    // 0x1809f2df0: sub r15, rsi
    r15 = t283;

    // 0x1809f2df3: sub r15, rax
    r15 = v14763;

    // 0x1809f2df6: imul r15, r14
    r15 = v14771;

    // 0x1809f2dfa: sub rcx, rsi
    rcx = t284;

    // 0x1809f2dfd: sub rcx, rax
    rcx = v14783;

    // 0x1809f2e00: add rax, rsi
    rax = v14737;

    // 0x1809f2e03: sub rcx, r15
    rcx = t285;

    // 0x1809f2e06: add rax, r15
    rax = t286;

    // 0x1809f2e0d: add rax, rcx
    rax = v14815;

    // 0x1809f2e26: add rax, qword ptr [rbp - 0xa0]
    rax = t287;

    // 0x1809f2e2d: mov r11, qword ptr [rbp - 0x128]
    r11 = v10881;

    // 0x1809f2e34: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10855;

    // 0x1809f2e3f: sub r9, rax
    r9 = t288;

    // 0x1809f2e4c: add rcx, r9
    rcx = t289;

    // 0x1809f2e4f: add rcx, qword ptr [rbp - 0x100]
    rcx = t290;

    // 0x1809f2e5a: mov rbx, r10
    rbx = v14570;

    // 0x1809f2e6a: sub rdx, rax
    rdx = t291;

    // 0x1809f2e6d: sub rdx, rcx
    rdx = v14911;

    // 0x1809f2e7a: add rdi, rdx
    rdi = t292;

    // 0x1809f2e7d: add r9, qword ptr [rbp - 0xe8]
    r9 = t293;

    // 0x1809f2e84: mov rdx, rdi
    rdx = v14929;

    // 0x1809f2e87: mov r14, qword ptr [rbp - 0x78]
    r14 = v11555;

    // 0x1809f2e8b: imul rdx, r14
    rdx = v14945;

    // 0x1809f2e8f: sub rdi, rdx
    rdi = t294;

    // 0x1809f2e92: add rdi, 0x6cc08
    rdi = t295;

    // 0x1809f2e99: mov r10, qword ptr [rbp - 0x70]
    r10 = v11902;

    // 0x1809f2ea1: sub r9, rcx
    r9 = v14937;

    // 0x1809f2ea4: sub r9, rdx
    r9 = t296;

    // 0x1809f2ea7: sub r9, rdi
    r9 = v14983;

    // 0x1809f2eb4: add r8, r9
    r8 = t297;

    // 0x1809f2eb7: add rcx, rax
    rcx = v14855;

    // 0x1809f2eba: add rcx, rdx
    rcx = t298;

    // 0x1809f2ebd: add rcx, rdi
    rcx = v15017;

    // 0x1809f2eca: add rax, rcx
    rax = t299;

    // 0x1809f2ed1: add rax, r8
    rax = v15035;

    // 0x1809f2eee: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10457;

    // 0x1809f2f11: add rcx, rdx
    rcx = v15091;

    // 0x1809f2f14: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t300;

    // 0x1809f2f1c: sub rdx, rcx
    rdx = t301;

    // 0x1809f2f29: add rsi, rdx
    rsi = t302;

    // 0x1809f2f2c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v15115;

    // 0x1809f2f31: sub rdx, rsi
    rdx = t303;

    // 0x1809f2f3e: add rdi, rdx
    rdi = t304;

    // 0x1809f2f41: imul rdi, rbx
    rdi = 0x0;

    // 0x1809f2f45: sub rdx, rdi
    rdx = v15127;

    // 0x1809f2f52: add r8, rdx
    r8 = t305;

    // 0x1809f2f55: imul r8, r14
    r8 = v15159;

    // 0x1809f2f59: sub rdx, r8
    rdx = t306;

    // 0x1809f2f66: add r9, rdx
    r9 = t307;

    // 0x1809f2f69: imul r9, r10
    r9 = 0x0;

    // 0x1809f2f6d: sub rdx, r9
    rdx = v15171;

    // 0x1809f2f7a: add r10, rdx
    r10 = t308;

    // 0x1809f2f7d: imul r10, r13
    r10 = 0x0;

    // 0x1809f2f81: add rax, r11
    rax = v14863;

    // 0x1809f2f84: add rax, rcx
    rax = t309;

    // 0x1809f2f87: add rax, rsi
    rax = t310;

    // 0x1809f2f8a: add rax, rdi
    rax = v15231;

    // 0x1809f2f8d: add rax, r8
    rax = t311;

    // 0x1809f2f90: add rax, r9
    rax = v15247;

    // 0x1809f2f93: add rax, r10
    rax = v15255;

    // 0x1809f2fa0: add rcx, rax
    rcx = t312;

    // 0x1809f2fa3: add rcx, qword ptr [rbp - 0x10]
    rcx = t313;

    // 0x1809f2fae: pop rbp
    rbp = v7067;
    rsp = 0x7fff001fee38;

    // 0x1803f080d: mov rbp, qword ptr [r12 + 0x198]
    rbp = v15047;

    // 0x1803f0815: mov rax, qword ptr [r12 + 0x170]
    rax = v14827;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t321;
    *(uint8_t*)0x7fff001fee7e = t322;
    *(uint8_t*)0x7fff001fee7d = t323;
    *(uint8_t*)0x7fff001fee7c = t324;
    *(uint8_t*)0x7fff001fee7b = t325;
    *(uint8_t*)0x7fff001fee7a = t326;
    *(uint8_t*)0x7fff001fee79 = t327;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t335;
    *(uint8_t*)0x7fff001feebe = t336;
    *(uint8_t*)0x7fff001feebd = t337;
    *(uint8_t*)0x7fff001feebc = t338;
    *(uint8_t*)0x7fff001feebb = t339;
    *(uint8_t*)0x7fff001feeba = t340;
    *(uint8_t*)0x7fff001feeb9 = t341;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t342;
    *(uint8_t*)0x7fff001feec6 = t343;
    *(uint8_t*)0x7fff001feec5 = t344;
    *(uint8_t*)0x7fff001feec4 = t345;
    *(uint8_t*)0x7fff001feec3 = t346;
    *(uint8_t*)0x7fff001feec2 = t347;
    *(uint8_t*)0x7fff001feec1 = t348;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t349;
    *(uint8_t*)0x7fff001feee6 = t350;
    *(uint8_t*)0x7fff001feee5 = t351;
    *(uint8_t*)0x7fff001feee4 = t352;
    *(uint8_t*)0x7fff001feee3 = t353;
    *(uint8_t*)0x7fff001feee2 = t354;
    *(uint8_t*)0x7fff001feee1 = t355;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t356;
    *(uint8_t*)0x7fff001feefe = t357;
    *(uint8_t*)0x7fff001feefd = t358;
    *(uint8_t*)0x7fff001feefc = t359;
    *(uint8_t*)0x7fff001feefb = t360;
    *(uint8_t*)0x7fff001feefa = t361;
    *(uint8_t*)0x7fff001feef9 = t362;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t363;
    *(uint8_t*)0x7fff001fef0e = t364;
    *(uint8_t*)0x7fff001fef0d = t365;
    *(uint8_t*)0x7fff001fef0c = t366;
    *(uint8_t*)0x7fff001fef0b = t367;
    *(uint8_t*)0x7fff001fef0a = t368;
    *(uint8_t*)0x7fff001fef09 = t369;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t370;
    *(uint8_t*)0x7fff001fef36 = t371;
    *(uint8_t*)0x7fff001fef35 = t372;
    *(uint8_t*)0x7fff001fef34 = t373;
    *(uint8_t*)0x7fff001fef33 = t374;
    *(uint8_t*)0x7fff001fef32 = t375;
    *(uint8_t*)0x7fff001fef31 = t376;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t384;
    *(uint8_t*)0x7fff001fef7e = t385;
    *(uint8_t*)0x7fff001fef7d = t386;
    *(uint8_t*)0x7fff001fef7c = t387;
    *(uint8_t*)0x7fff001fef7b = t388;
    *(uint8_t*)0x7fff001fef7a = t389;
    *(uint8_t*)0x7fff001fef79 = t390;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t391;
    *(uint8_t*)0x7fff001fefbe = t392;
    *(uint8_t*)0x7fff001fefbd = t393;
    *(uint8_t*)0x7fff001fefbc = t394;
    *(uint8_t*)0x7fff001fefbb = t395;
    *(uint8_t*)0x7fff001fefba = t396;
    *(uint8_t*)0x7fff001fefb9 = t397;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ca366: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b8164f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b8165d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b81672: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1815f0141: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815f017d: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1815f0184: cmp rcx, rax
    *(bytes<0>*)<sym> = v2822;

    // 0x1815f019a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x1815f01a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xefba157fe3ab2add;

    // 0x1815f01bb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xefba157fe3ab2ade;

    // 0x1815f01f6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2970;

    // 0x1815f0204: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x1815f020b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t398;
    *(uint8_t*)0x7fff001fedb6 = t399;
    *(uint8_t*)0x7fff001fedb5 = t400;
    *(uint8_t*)0x7fff001fedb4 = t401;
    *(uint8_t*)0x7fff001fedb3 = t402;
    *(uint8_t*)0x7fff001fedb2 = t403;
    *(uint8_t*)0x7fff001fedb1 = t404;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x1815f0212: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t405;
    *(uint8_t*)0x7fff001fedfe = t406;
    *(uint8_t*)0x7fff001fedfd = t407;
    *(uint8_t*)0x7fff001fedfc = t408;
    *(uint8_t*)0x7fff001fedfb = t409;
    *(uint8_t*)0x7fff001fedfa = t410;
    *(uint8_t*)0x7fff001fedf9 = t411;
    *(uint64_t*)0x7fff001fedf8 = v3019;

    // 0x1815f0246: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3087;

    // 0x1815f0257: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5d902267fbb296f8;

    // 0x1815f0261: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3119;

    // 0x1815f026f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x975eb6271f050bc2;

    // 0x1815f0283: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x975eb6271f050bc1;

    // 0x1815f028a: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v3165;

    // 0x1815f029b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3189;

    // 0x1815f038e: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3397;

    // 0x1815f03c9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3550;

    // 0x1815f0411: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48d7fb55071faed0;

    // 0x1815f0421: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3657;

    // 0x1815f04d2: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3861;

    // 0x1815f04f3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3901;

    // 0x1815f04fe: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1815f0513: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3953;

    // 0x1815f055a: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3771;

    // 0x1815f0564: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4051;

    // 0x1815f056c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t412;
    *(uint8_t*)0x7fff001fedee = t413;
    *(uint8_t*)0x7fff001feded = t414;
    *(uint8_t*)0x7fff001fedec = t415;
    *(uint8_t*)0x7fff001fedeb = t416;
    *(uint8_t*)0x7fff001fedea = t417;
    *(uint8_t*)0x7fff001fede9 = t418;
    *(uint64_t*)0x7fff001fede8 = v4064;

    // 0x1815f0574: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v4077;

    // 0x1815f0582: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t426;
    *(uint8_t*)0x7fff001fedd6 = t427;
    *(uint8_t*)0x7fff001fedd5 = t428;
    *(uint8_t*)0x7fff001fedd4 = t429;
    *(uint8_t*)0x7fff001fedd3 = t430;
    *(uint8_t*)0x7fff001fedd2 = t431;
    *(uint8_t*)0x7fff001fedd1 = t432;
    *(uint64_t*)0x7fff001fedd0 = v4090;

    // 0x1815f058d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t433;
    *(uint8_t*)0x7fff001fed8e = t434;
    *(uint8_t*)0x7fff001fed8d = t435;
    *(uint8_t*)0x7fff001fed8c = t436;
    *(uint8_t*)0x7fff001fed8b = t437;
    *(uint8_t*)0x7fff001fed8a = t438;
    *(uint8_t*)0x7fff001fed89 = t439;
    *(uint64_t*)0x7fff001fed88 = v4103;

    // 0x1815f059b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v4116;

    // 0x1815f05a9: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4129;

    // 0x1815f05b8: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x17 = t440;
    *(uint8_t*)0x16 = t441;
    *(uint8_t*)0x15 = t442;
    *(uint8_t*)0x14 = t443;
    *(uint8_t*)0x13 = t444;
    *(uint8_t*)0x12 = t445;
    *(uint8_t*)0x11 = t446;
    *(uint64_t*)0x10 = v4116;

    // 0x1815f05d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4186;

    // 0x1815f05ee: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4210;

    // 0x1815f06c7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4484;

    // 0x1815f06d2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4497;

    // 0x1815f06e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb7a565bedd682805;

    // 0x1815f06f1: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4538;

    // 0x1815f0734: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x32ea8e10254edd0;

    // 0x1815f074f: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4410;

    // 0x1815f0780: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x8ef = 0x0;
    *(uint8_t*)0x8ee = 0x0;
    *(uint8_t*)0x8ed = 0x0;
    *(uint8_t*)0x8ec = 0x0;
    *(uint8_t*)0x8eb = 0x0;
    *(uint8_t*)0x8ea = 0x0;
    *(uint8_t*)0x8e9 = 0x0;
    *(uint64_t*)0x8e8 = v4690;

    // 0x1815f07a3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x86213516b6258a6c;

    // 0x1815f07a9: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1815f07e5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4813;

    // 0x1815f0805: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4843;

    // 0x1815f08df: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5107;

    // 0x1815f090f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5162;

    // 0x1815f095d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1da41fd31f272680;

    // 0x1815f09d9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5418;

    // 0x1815f0a18: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5483;

    // 0x1815f0a2c: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5412;

    // 0x1815f0a47: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1815f0a60: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0a85: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5470;

    // 0x1815f0af3: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t447;

    // 0x1815f0b12: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x1815f0b2a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v5877;

    // 0x1815f0b41: mov edx, esi
    *(bytes<0>*)<sym> = t447;

    // 0x1815f0b43: and edx, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x1815f0b46: and r13d, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x1815f0b49: and r8d, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x1815f0b5a: lea edi, [r11 + rax]
    *(bytes<0>*)<sym> = t464;

    // 0x1815f0b5e: and eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x1815f0b63: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0b6b: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0b75: and edx, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x1815f0b7d: and r14d, edi
    *(bytes<0>*)<sym> = t467;

    // 0x1815f0ba3: cmp eax, edx
    *(bytes<0>*)<sym> = t468;

    // 0x1815f0bae: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bba: or eax, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x1815f0bbf: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bcd: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f0bdd: add r13d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x1815f0be0: add r13d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1815f0ca2: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v6478;

    // 0x1815f0caa: mov qword ptr [r12 + 0x38], r9
    *(uint64_t*)0x7fff001fee78 = v6491;

    // 0x1815f0caf: mov qword ptr [r12 + 0x78], r10
    *(uint64_t*)0x7fff001feeb8 = v5772;

    // 0x1815f0cb4: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t472;
    *(uint8_t*)0x7fff001feec6 = t473;
    *(uint8_t*)0x7fff001feec5 = t474;
    *(uint8_t*)0x7fff001feec4 = t475;
    *(uint8_t*)0x7fff001feec3 = t476;
    *(uint8_t*)0x7fff001feec2 = t477;
    *(uint8_t*)0x7fff001feec1 = t478;
    *(uint64_t*)0x7fff001feec0 = v6364;

    // 0x1815f0cbc: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v6442;

    // 0x1815f0cee: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t479;
    *(uint8_t*)0x7fff001fefbe = t480;
    *(uint8_t*)0x7fff001fefbd = t481;
    *(uint8_t*)0x7fff001fefbc = t482;
    *(uint8_t*)0x7fff001fefbb = t483;
    *(uint8_t*)0x7fff001fefba = t484;
    *(uint8_t*)0x7fff001fefb9 = t485;
    *(uint64_t*)0x7fff001fefb8 = v6575;

    // 0x1815f0d2a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6666;

    // 0x1815f0d32: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6674;

    // 0x1815f0d66: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6740;

    // 0x1815f0d94: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v6784;

    // 0x18039a1a9: call 0x180291f30
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x18039a1ae;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x459;

    // 0x180292050: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x448;

    // 0x180292071: cmp rcx, rdx
    *(bytes<0>*)<sym> = t486;

    // 0x180292078: cmp rcx, r9
    *(bytes<0>*)<sym> = t487;

    // 0x180292081: cmp dword ptr [rip + 0x77f90], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292370: cmp r8, 0x800
    *(bytes<0>*)<sym> = 0xfffffffffffffc68;

    // 0x180292391: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x3e8;

    // 0x1802923b2: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x3e0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x1802923f0: movdqu xmm3, xmmword ptr [rdx + 0x60]
    *(bytes<0>*)<sym> = t488;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x0;
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x0;
    *(uint8_t*)0x73 = 0x0;
    *(uint8_t*)0x72 = 0x0;
    *(uint8_t*)0x71 = 0x0;
    *(uint128_t*)0x70 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x8f = 0x0;
    *(uint8_t*)0x8e = 0x0;
    *(uint8_t*)0x8d = 0x0;
    *(uint8_t*)0x8c = 0x0;
    *(uint8_t*)0x8b = 0x0;
    *(uint8_t*)0x8a = 0x0;
    *(uint8_t*)0x89 = 0x0;
    *(uint8_t*)0x88 = 0x0;
    *(uint8_t*)0x87 = v4147;
    *(uint8_t*)0x86 = v4148;
    *(uint8_t*)0x85 = v4149;
    *(uint8_t*)0x84 = v4150;
    *(uint8_t*)0x83 = v4151;
    *(uint8_t*)0x82 = v4152;
    *(uint8_t*)0x81 = v4153;
    *(uint128_t*)0x80 = v7302;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x9f = 0x0;
    *(uint8_t*)0x9e = 0x0;
    *(uint8_t*)0x9d = 0x0;
    *(uint8_t*)0x9c = 0x0;
    *(uint8_t*)0x9b = 0x0;
    *(uint8_t*)0x9a = 0x0;
    *(uint8_t*)0x99 = 0x0;
    *(uint8_t*)0x98 = 0x0;
    *(uint8_t*)0x97 = 0x0;
    *(uint8_t*)0x96 = 0x0;
    *(uint8_t*)0x95 = 0x0;
    *(uint8_t*)0x94 = 0x0;
    *(uint8_t*)0x93 = 0x0;
    *(uint8_t*)0x92 = 0x0;
    *(uint8_t*)0x91 = 0x0;
    *(uint128_t*)0x90 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x360;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint8_t*)0xa8 = 0x0;
    *(uint8_t*)0xa7 = 0x0;
    *(uint8_t*)0xa6 = 0x0;
    *(uint8_t*)0xa5 = 0x0;
    *(uint8_t*)0xa4 = 0x0;
    *(uint8_t*)0xa3 = 0x0;
    *(uint8_t*)0xa2 = 0x0;
    *(uint8_t*)0xa1 = 0x0;
    *(uint128_t*)0xa0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint8_t*)0xb8 = 0x0;
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint128_t*)0xb0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint8_t*)0xc8 = 0x0;
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint128_t*)0xc0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0xdf = 0x0;
    *(uint8_t*)0xde = 0x0;
    *(uint8_t*)0xdd = 0x0;
    *(uint8_t*)0xdc = 0x0;
    *(uint8_t*)0xdb = 0x0;
    *(uint8_t*)0xda = 0x0;
    *(uint8_t*)0xd9 = 0x0;
    *(uint8_t*)0xd8 = 0x0;
    *(uint8_t*)0xd7 = 0x0;
    *(uint8_t*)0xd6 = 0x0;
    *(uint8_t*)0xd5 = 0x0;
    *(uint8_t*)0xd4 = 0x0;
    *(uint8_t*)0xd3 = 0x0;
    *(uint8_t*)0xd2 = 0x0;
    *(uint8_t*)0xd1 = 0x0;
    *(uint128_t*)0xd0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0xef = 0x0;
    *(uint8_t*)0xee = 0x0;
    *(uint8_t*)0xed = 0x0;
    *(uint8_t*)0xec = 0x0;
    *(uint8_t*)0xeb = 0x0;
    *(uint8_t*)0xea = 0x0;
    *(uint8_t*)0xe9 = 0x0;
    *(uint8_t*)0xe8 = 0x0;
    *(uint8_t*)0xe7 = 0x0;
    *(uint8_t*)0xe6 = 0x0;
    *(uint8_t*)0xe5 = 0x0;
    *(uint8_t*)0xe4 = 0x0;
    *(uint8_t*)0xe3 = 0x0;
    *(uint8_t*)0xe2 = 0x0;
    *(uint8_t*)0xe1 = 0x0;
    *(uint128_t*)0xe0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0xff = 0x0;
    *(uint8_t*)0xfe = 0x0;
    *(uint8_t*)0xfd = 0x0;
    *(uint8_t*)0xfc = 0x0;
    *(uint8_t*)0xfb = 0x0;
    *(uint8_t*)0xfa = 0x0;
    *(uint8_t*)0xf9 = 0x0;
    *(uint8_t*)0xf8 = 0x0;
    *(uint8_t*)0xf7 = v4147;
    *(uint8_t*)0xf6 = v4148;
    *(uint8_t*)0xf5 = v4149;
    *(uint8_t*)0xf4 = v4150;
    *(uint8_t*)0xf3 = v4151;
    *(uint8_t*)0xf2 = v4152;
    *(uint8_t*)0xf1 = v4153;
    *(uint128_t*)0xf0 = v7302;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint8_t*)0x10c = 0x0;
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x0;
    *(uint8_t*)0x107 = 0x0;
    *(uint8_t*)0x106 = 0x0;
    *(uint8_t*)0x105 = 0x0;
    *(uint8_t*)0x104 = 0x0;
    *(uint8_t*)0x103 = 0x0;
    *(uint8_t*)0x102 = 0x0;
    *(uint8_t*)0x101 = 0x0;
    *(uint128_t*)0x100 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint128_t*)0x110 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x2e0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x12f = 0x0;
    *(uint8_t*)0x12e = 0x0;
    *(uint8_t*)0x12d = 0x0;
    *(uint8_t*)0x12c = 0x0;
    *(uint8_t*)0x12b = 0x0;
    *(uint8_t*)0x12a = 0x0;
    *(uint8_t*)0x129 = 0x0;
    *(uint8_t*)0x128 = 0x0;
    *(uint8_t*)0x127 = 0x0;
    *(uint8_t*)0x126 = 0x0;
    *(uint8_t*)0x125 = 0x0;
    *(uint8_t*)0x124 = 0x0;
    *(uint8_t*)0x123 = 0x0;
    *(uint8_t*)0x122 = 0x0;
    *(uint8_t*)0x121 = 0x0;
    *(uint128_t*)0x120 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x13f = 0x0;
    *(uint8_t*)0x13e = 0x0;
    *(uint8_t*)0x13d = 0x0;
    *(uint8_t*)0x13c = 0x0;
    *(uint8_t*)0x13b = 0x0;
    *(uint8_t*)0x13a = 0x0;
    *(uint8_t*)0x139 = 0x0;
    *(uint8_t*)0x138 = 0x0;
    *(uint8_t*)0x137 = 0x0;
    *(uint8_t*)0x136 = 0x0;
    *(uint8_t*)0x135 = 0x0;
    *(uint8_t*)0x134 = 0x0;
    *(uint8_t*)0x133 = 0x0;
    *(uint8_t*)0x132 = 0x0;
    *(uint8_t*)0x131 = 0x0;
    *(uint128_t*)0x130 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x14f = 0x0;
    *(uint8_t*)0x14e = 0x0;
    *(uint8_t*)0x14d = 0x0;
    *(uint8_t*)0x14c = 0x0;
    *(uint8_t*)0x14b = 0x0;
    *(uint8_t*)0x14a = 0x0;
    *(uint8_t*)0x149 = 0x0;
    *(uint8_t*)0x148 = 0x0;
    *(uint8_t*)0x147 = 0x0;
    *(uint8_t*)0x146 = 0x0;
    *(uint8_t*)0x145 = 0x0;
    *(uint8_t*)0x144 = 0x0;
    *(uint8_t*)0x143 = 0x0;
    *(uint8_t*)0x142 = 0x0;
    *(uint8_t*)0x141 = 0x0;
    *(uint128_t*)0x140 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x15f = 0x0;
    *(uint8_t*)0x15e = 0x0;
    *(uint8_t*)0x15d = 0x0;
    *(uint8_t*)0x15c = 0x0;
    *(uint8_t*)0x15b = 0x0;
    *(uint8_t*)0x15a = 0x0;
    *(uint8_t*)0x159 = 0x0;
    *(uint8_t*)0x158 = 0x0;
    *(uint8_t*)0x157 = 0x0;
    *(uint8_t*)0x156 = 0x0;
    *(uint8_t*)0x155 = 0x0;
    *(uint8_t*)0x154 = 0x0;
    *(uint8_t*)0x153 = 0x0;
    *(uint8_t*)0x152 = 0x0;
    *(uint8_t*)0x151 = 0x0;
    *(uint128_t*)0x150 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x16f = 0x0;
    *(uint8_t*)0x16e = 0x0;
    *(uint8_t*)0x16d = 0x0;
    *(uint8_t*)0x16c = 0x0;
    *(uint8_t*)0x16b = 0x0;
    *(uint8_t*)0x16a = 0x0;
    *(uint8_t*)0x169 = 0x0;
    *(uint8_t*)0x168 = 0x0;
    *(uint8_t*)0x167 = v4147;
    *(uint8_t*)0x166 = v4148;
    *(uint8_t*)0x165 = v4149;
    *(uint8_t*)0x164 = v4150;
    *(uint8_t*)0x163 = v4151;
    *(uint8_t*)0x162 = v4152;
    *(uint8_t*)0x161 = v4153;
    *(uint128_t*)0x160 = v7302;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x17f = 0x0;
    *(uint8_t*)0x17e = 0x0;
    *(uint8_t*)0x17d = 0x0;
    *(uint8_t*)0x17c = 0x0;
    *(uint8_t*)0x17b = 0x0;
    *(uint8_t*)0x17a = 0x0;
    *(uint8_t*)0x179 = 0x0;
    *(uint8_t*)0x178 = 0x0;
    *(uint8_t*)0x177 = 0x0;
    *(uint8_t*)0x176 = 0x0;
    *(uint8_t*)0x175 = 0x0;
    *(uint8_t*)0x174 = 0x0;
    *(uint8_t*)0x173 = 0x0;
    *(uint8_t*)0x172 = 0x0;
    *(uint8_t*)0x171 = 0x0;
    *(uint128_t*)0x170 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x18f = 0x0;
    *(uint8_t*)0x18e = 0x0;
    *(uint8_t*)0x18d = 0x0;
    *(uint8_t*)0x18c = 0x0;
    *(uint8_t*)0x18b = 0x0;
    *(uint8_t*)0x18a = 0x0;
    *(uint8_t*)0x189 = 0x0;
    *(uint8_t*)0x188 = 0x0;
    *(uint8_t*)0x187 = 0x0;
    *(uint8_t*)0x186 = 0x0;
    *(uint8_t*)0x185 = 0x0;
    *(uint8_t*)0x184 = 0x0;
    *(uint8_t*)0x183 = 0x0;
    *(uint8_t*)0x182 = 0x0;
    *(uint8_t*)0x181 = 0x0;
    *(uint128_t*)0x180 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x19f = 0x0;
    *(uint8_t*)0x19e = 0x0;
    *(uint8_t*)0x19d = 0x0;
    *(uint8_t*)0x19c = 0x0;
    *(uint8_t*)0x19b = 0x0;
    *(uint8_t*)0x19a = 0x0;
    *(uint8_t*)0x199 = 0x0;
    *(uint8_t*)0x198 = 0x0;
    *(uint8_t*)0x197 = 0x0;
    *(uint8_t*)0x196 = 0x0;
    *(uint8_t*)0x195 = 0x0;
    *(uint8_t*)0x194 = 0x0;
    *(uint8_t*)0x193 = 0x0;
    *(uint8_t*)0x192 = 0x0;
    *(uint8_t*)0x191 = 0x0;
    *(uint128_t*)0x190 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x260;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x1af = 0x0;
    *(uint8_t*)0x1ae = 0x0;
    *(uint8_t*)0x1ad = 0x0;
    *(uint8_t*)0x1ac = 0x0;
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x0;
    *(uint8_t*)0x1a7 = 0x0;
    *(uint8_t*)0x1a6 = 0x0;
    *(uint8_t*)0x1a5 = 0x0;
    *(uint8_t*)0x1a4 = 0x0;
    *(uint8_t*)0x1a3 = 0x0;
    *(uint8_t*)0x1a2 = 0x0;
    *(uint8_t*)0x1a1 = 0x0;
    *(uint128_t*)0x1a0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x1bf = 0x0;
    *(uint8_t*)0x1be = 0x0;
    *(uint8_t*)0x1bd = 0x0;
    *(uint8_t*)0x1bc = 0x0;
    *(uint8_t*)0x1bb = 0x0;
    *(uint8_t*)0x1ba = 0x0;
    *(uint8_t*)0x1b9 = 0x0;
    *(uint8_t*)0x1b8 = 0x0;
    *(uint8_t*)0x1b7 = 0x0;
    *(uint8_t*)0x1b6 = 0x0;
    *(uint8_t*)0x1b5 = 0x0;
    *(uint8_t*)0x1b4 = 0x0;
    *(uint8_t*)0x1b3 = 0x0;
    *(uint8_t*)0x1b2 = 0x0;
    *(uint8_t*)0x1b1 = 0x0;
    *(uint128_t*)0x1b0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x1cf = 0x0;
    *(uint8_t*)0x1ce = 0x0;
    *(uint8_t*)0x1cd = 0x0;
    *(uint8_t*)0x1cc = 0x0;
    *(uint8_t*)0x1cb = 0x0;
    *(uint8_t*)0x1ca = 0x0;
    *(uint8_t*)0x1c9 = 0x0;
    *(uint8_t*)0x1c8 = 0x0;
    *(uint8_t*)0x1c7 = 0x0;
    *(uint8_t*)0x1c6 = 0x0;
    *(uint8_t*)0x1c5 = 0x0;
    *(uint8_t*)0x1c4 = 0x0;
    *(uint8_t*)0x1c3 = 0x0;
    *(uint8_t*)0x1c2 = 0x0;
    *(uint8_t*)0x1c1 = 0x0;
    *(uint128_t*)0x1c0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x1df = 0x0;
    *(uint8_t*)0x1de = 0x0;
    *(uint8_t*)0x1dd = 0x0;
    *(uint8_t*)0x1dc = 0x0;
    *(uint8_t*)0x1db = 0x0;
    *(uint8_t*)0x1da = 0x0;
    *(uint8_t*)0x1d9 = 0x0;
    *(uint8_t*)0x1d8 = 0x0;
    *(uint8_t*)0x1d7 = v4147;
    *(uint8_t*)0x1d6 = v4148;
    *(uint8_t*)0x1d5 = v4149;
    *(uint8_t*)0x1d4 = v4150;
    *(uint8_t*)0x1d3 = v4151;
    *(uint8_t*)0x1d2 = v4152;
    *(uint8_t*)0x1d1 = v4153;
    *(uint128_t*)0x1d0 = v7302;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x1ef = 0x0;
    *(uint8_t*)0x1ee = 0x0;
    *(uint8_t*)0x1ed = 0x0;
    *(uint8_t*)0x1ec = 0x0;
    *(uint8_t*)0x1eb = 0x0;
    *(uint8_t*)0x1ea = 0x0;
    *(uint8_t*)0x1e9 = 0x0;
    *(uint8_t*)0x1e8 = 0x0;
    *(uint8_t*)0x1e7 = 0x0;
    *(uint8_t*)0x1e6 = 0x0;
    *(uint8_t*)0x1e5 = 0x0;
    *(uint8_t*)0x1e4 = 0x0;
    *(uint8_t*)0x1e3 = 0x0;
    *(uint8_t*)0x1e2 = 0x0;
    *(uint8_t*)0x1e1 = 0x0;
    *(uint128_t*)0x1e0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x1ff = 0x0;
    *(uint8_t*)0x1fe = 0x0;
    *(uint8_t*)0x1fd = 0x0;
    *(uint8_t*)0x1fc = 0x0;
    *(uint8_t*)0x1fb = 0x0;
    *(uint8_t*)0x1fa = 0x0;
    *(uint8_t*)0x1f9 = 0x0;
    *(uint8_t*)0x1f8 = 0x0;
    *(uint8_t*)0x1f7 = 0x0;
    *(uint8_t*)0x1f6 = 0x0;
    *(uint8_t*)0x1f5 = 0x0;
    *(uint8_t*)0x1f4 = 0x0;
    *(uint8_t*)0x1f3 = 0x0;
    *(uint8_t*)0x1f2 = 0x0;
    *(uint8_t*)0x1f1 = 0x0;
    *(uint128_t*)0x1f0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x20f = 0x0;
    *(uint8_t*)0x20e = 0x0;
    *(uint8_t*)0x20d = 0x0;
    *(uint8_t*)0x20c = 0x0;
    *(uint8_t*)0x20b = 0x0;
    *(uint8_t*)0x20a = 0x0;
    *(uint8_t*)0x209 = 0x0;
    *(uint8_t*)0x208 = 0x0;
    *(uint8_t*)0x207 = 0x0;
    *(uint8_t*)0x206 = 0x0;
    *(uint8_t*)0x205 = 0x0;
    *(uint8_t*)0x204 = 0x0;
    *(uint8_t*)0x203 = 0x0;
    *(uint8_t*)0x202 = 0x0;
    *(uint8_t*)0x201 = 0x0;
    *(uint128_t*)0x200 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x21f = 0x0;
    *(uint8_t*)0x21e = 0x0;
    *(uint8_t*)0x21d = 0x0;
    *(uint8_t*)0x21c = 0x0;
    *(uint8_t*)0x21b = 0x0;
    *(uint8_t*)0x21a = 0x0;
    *(uint8_t*)0x219 = 0x0;
    *(uint8_t*)0x218 = 0x0;
    *(uint8_t*)0x217 = 0x0;
    *(uint8_t*)0x216 = 0x0;
    *(uint8_t*)0x215 = 0x0;
    *(uint8_t*)0x214 = 0x0;
    *(uint8_t*)0x213 = 0x0;
    *(uint8_t*)0x212 = 0x0;
    *(uint8_t*)0x211 = 0x0;
    *(uint128_t*)0x210 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x1e0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x22f = 0x0;
    *(uint8_t*)0x22e = 0x0;
    *(uint8_t*)0x22d = 0x0;
    *(uint8_t*)0x22c = 0x0;
    *(uint8_t*)0x22b = 0x0;
    *(uint8_t*)0x22a = 0x0;
    *(uint8_t*)0x229 = 0x0;
    *(uint8_t*)0x228 = 0x0;
    *(uint8_t*)0x227 = 0x0;
    *(uint8_t*)0x226 = 0x0;
    *(uint8_t*)0x225 = 0x0;
    *(uint8_t*)0x224 = 0x0;
    *(uint8_t*)0x223 = 0x0;
    *(uint8_t*)0x222 = 0x0;
    *(uint8_t*)0x221 = 0x0;
    *(uint128_t*)0x220 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x23f = 0x0;
    *(uint8_t*)0x23e = 0x0;
    *(uint8_t*)0x23d = 0x0;
    *(uint8_t*)0x23c = 0x0;
    *(uint8_t*)0x23b = 0x0;
    *(uint8_t*)0x23a = 0x0;
    *(uint8_t*)0x239 = 0x0;
    *(uint8_t*)0x238 = 0x0;
    *(uint8_t*)0x237 = 0x0;
    *(uint8_t*)0x236 = 0x0;
    *(uint8_t*)0x235 = 0x0;
    *(uint8_t*)0x234 = 0x0;
    *(uint8_t*)0x233 = 0x0;
    *(uint8_t*)0x232 = 0x0;
    *(uint8_t*)0x231 = 0x0;
    *(uint128_t*)0x230 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x24f = 0x0;
    *(uint8_t*)0x24e = 0x0;
    *(uint8_t*)0x24d = 0x0;
    *(uint8_t*)0x24c = 0x0;
    *(uint8_t*)0x24b = 0x0;
    *(uint8_t*)0x24a = 0x0;
    *(uint8_t*)0x249 = 0x0;
    *(uint8_t*)0x248 = 0x0;
    *(uint8_t*)0x247 = v4147;
    *(uint8_t*)0x246 = v4148;
    *(uint8_t*)0x245 = v4149;
    *(uint8_t*)0x244 = v4150;
    *(uint8_t*)0x243 = v4151;
    *(uint8_t*)0x242 = v4152;
    *(uint8_t*)0x241 = v4153;
    *(uint128_t*)0x240 = v7302;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x25f = 0x0;
    *(uint8_t*)0x25e = 0x0;
    *(uint8_t*)0x25d = 0x0;
    *(uint8_t*)0x25c = 0x0;
    *(uint8_t*)0x25b = 0x0;
    *(uint8_t*)0x25a = 0x0;
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x0;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x0;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x0;
    *(uint8_t*)0x251 = 0x0;
    *(uint128_t*)0x250 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x26f = 0x0;
    *(uint8_t*)0x26e = 0x0;
    *(uint8_t*)0x26d = 0x0;
    *(uint8_t*)0x26c = 0x0;
    *(uint8_t*)0x26b = 0x0;
    *(uint8_t*)0x26a = 0x0;
    *(uint8_t*)0x269 = 0x0;
    *(uint8_t*)0x268 = 0x0;
    *(uint8_t*)0x267 = 0x0;
    *(uint8_t*)0x266 = 0x0;
    *(uint8_t*)0x265 = 0x0;
    *(uint8_t*)0x264 = 0x0;
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint128_t*)0x260 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x27f = 0x0;
    *(uint8_t*)0x27e = 0x0;
    *(uint8_t*)0x27d = 0x0;
    *(uint8_t*)0x27c = 0x0;
    *(uint8_t*)0x27b = 0x0;
    *(uint8_t*)0x27a = 0x0;
    *(uint8_t*)0x279 = 0x0;
    *(uint8_t*)0x278 = 0x0;
    *(uint8_t*)0x277 = 0x0;
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint8_t*)0x274 = 0x0;
    *(uint8_t*)0x273 = 0x0;
    *(uint8_t*)0x272 = 0x0;
    *(uint8_t*)0x271 = 0x0;
    *(uint128_t*)0x270 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x28f = 0x0;
    *(uint8_t*)0x28e = 0x0;
    *(uint8_t*)0x28d = 0x0;
    *(uint8_t*)0x28c = 0x0;
    *(uint8_t*)0x28b = 0x0;
    *(uint8_t*)0x28a = 0x0;
    *(uint8_t*)0x289 = 0x0;
    *(uint8_t*)0x288 = 0x0;
    *(uint8_t*)0x287 = 0x0;
    *(uint8_t*)0x286 = 0x0;
    *(uint8_t*)0x285 = 0x0;
    *(uint8_t*)0x284 = 0x0;
    *(uint8_t*)0x283 = 0x0;
    *(uint8_t*)0x282 = 0x0;
    *(uint8_t*)0x281 = 0x0;
    *(uint128_t*)0x280 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x29f = 0x0;
    *(uint8_t*)0x29e = 0x0;
    *(uint8_t*)0x29d = 0x0;
    *(uint8_t*)0x29c = 0x0;
    *(uint8_t*)0x29b = 0x0;
    *(uint8_t*)0x29a = 0x0;
    *(uint8_t*)0x299 = 0x0;
    *(uint8_t*)0x298 = 0x0;
    *(uint8_t*)0x297 = 0x0;
    *(uint8_t*)0x296 = 0x0;
    *(uint8_t*)0x295 = 0x0;
    *(uint8_t*)0x294 = 0x0;
    *(uint8_t*)0x293 = 0x0;
    *(uint8_t*)0x292 = 0x0;
    *(uint8_t*)0x291 = 0x0;
    *(uint128_t*)0x290 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x160;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x2af = 0x0;
    *(uint8_t*)0x2ae = 0x0;
    *(uint8_t*)0x2ad = 0x0;
    *(uint8_t*)0x2ac = 0x0;
    *(uint8_t*)0x2ab = 0x0;
    *(uint8_t*)0x2aa = 0x0;
    *(uint8_t*)0x2a9 = 0x0;
    *(uint8_t*)0x2a8 = 0x0;
    *(uint8_t*)0x2a7 = 0x0;
    *(uint8_t*)0x2a6 = 0x0;
    *(uint8_t*)0x2a5 = 0x0;
    *(uint8_t*)0x2a4 = 0x0;
    *(uint8_t*)0x2a3 = 0x0;
    *(uint8_t*)0x2a2 = 0x0;
    *(uint8_t*)0x2a1 = 0x0;
    *(uint128_t*)0x2a0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x2bf = 0x0;
    *(uint8_t*)0x2be = 0x0;
    *(uint8_t*)0x2bd = 0x0;
    *(uint8_t*)0x2bc = 0x0;
    *(uint8_t*)0x2bb = 0x0;
    *(uint8_t*)0x2ba = 0x0;
    *(uint8_t*)0x2b9 = 0x0;
    *(uint8_t*)0x2b8 = 0x0;
    *(uint8_t*)0x2b7 = v4147;
    *(uint8_t*)0x2b6 = v4148;
    *(uint8_t*)0x2b5 = v4149;
    *(uint8_t*)0x2b4 = v4150;
    *(uint8_t*)0x2b3 = v4151;
    *(uint8_t*)0x2b2 = v4152;
    *(uint8_t*)0x2b1 = v4153;
    *(uint128_t*)0x2b0 = v7302;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x2cf = 0x0;
    *(uint8_t*)0x2ce = 0x0;
    *(uint8_t*)0x2cd = 0x0;
    *(uint8_t*)0x2cc = 0x0;
    *(uint8_t*)0x2cb = 0x0;
    *(uint8_t*)0x2ca = 0x0;
    *(uint8_t*)0x2c9 = 0x0;
    *(uint8_t*)0x2c8 = 0x0;
    *(uint8_t*)0x2c7 = 0x0;
    *(uint8_t*)0x2c6 = 0x0;
    *(uint8_t*)0x2c5 = 0x0;
    *(uint8_t*)0x2c4 = 0x0;
    *(uint8_t*)0x2c3 = 0x0;
    *(uint8_t*)0x2c2 = 0x0;
    *(uint8_t*)0x2c1 = 0x0;
    *(uint128_t*)0x2c0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x2df = 0x0;
    *(uint8_t*)0x2de = 0x0;
    *(uint8_t*)0x2dd = 0x0;
    *(uint8_t*)0x2dc = 0x0;
    *(uint8_t*)0x2db = 0x0;
    *(uint8_t*)0x2da = 0x0;
    *(uint8_t*)0x2d9 = 0x0;
    *(uint8_t*)0x2d8 = 0x0;
    *(uint8_t*)0x2d7 = 0x0;
    *(uint8_t*)0x2d6 = 0x0;
    *(uint8_t*)0x2d5 = 0x0;
    *(uint8_t*)0x2d4 = 0x0;
    *(uint8_t*)0x2d3 = 0x0;
    *(uint8_t*)0x2d2 = 0x0;
    *(uint8_t*)0x2d1 = 0x0;
    *(uint128_t*)0x2d0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x2ef = 0x0;
    *(uint8_t*)0x2ee = 0x0;
    *(uint8_t*)0x2ed = 0x0;
    *(uint8_t*)0x2ec = 0x0;
    *(uint8_t*)0x2eb = 0x0;
    *(uint8_t*)0x2ea = 0x0;
    *(uint8_t*)0x2e9 = 0x0;
    *(uint8_t*)0x2e8 = 0x0;
    *(uint8_t*)0x2e7 = 0x0;
    *(uint8_t*)0x2e6 = 0x0;
    *(uint8_t*)0x2e5 = 0x0;
    *(uint8_t*)0x2e4 = 0x0;
    *(uint8_t*)0x2e3 = 0x0;
    *(uint8_t*)0x2e2 = 0x0;
    *(uint8_t*)0x2e1 = 0x0;
    *(uint128_t*)0x2e0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x2ff = 0x0;
    *(uint8_t*)0x2fe = 0x0;
    *(uint8_t*)0x2fd = 0x0;
    *(uint8_t*)0x2fc = 0x0;
    *(uint8_t*)0x2fb = 0x0;
    *(uint8_t*)0x2fa = 0x0;
    *(uint8_t*)0x2f9 = 0x0;
    *(uint8_t*)0x2f8 = 0x0;
    *(uint8_t*)0x2f7 = 0x0;
    *(uint8_t*)0x2f6 = 0x0;
    *(uint8_t*)0x2f5 = 0x0;
    *(uint8_t*)0x2f4 = 0x0;
    *(uint8_t*)0x2f3 = 0x0;
    *(uint8_t*)0x2f2 = 0x0;
    *(uint8_t*)0x2f1 = 0x0;
    *(uint128_t*)0x2f0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x30f = 0x0;
    *(uint8_t*)0x30e = 0x0;
    *(uint8_t*)0x30d = 0x0;
    *(uint8_t*)0x30c = 0x0;
    *(uint8_t*)0x30b = 0x0;
    *(uint8_t*)0x30a = 0x0;
    *(uint8_t*)0x309 = 0x0;
    *(uint8_t*)0x308 = 0x0;
    *(uint8_t*)0x307 = 0x0;
    *(uint8_t*)0x306 = 0x0;
    *(uint8_t*)0x305 = 0x0;
    *(uint8_t*)0x304 = 0x0;
    *(uint8_t*)0x303 = 0x0;
    *(uint8_t*)0x302 = 0x0;
    *(uint8_t*)0x301 = 0x0;
    *(uint128_t*)0x300 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x31f = 0x0;
    *(uint8_t*)0x31e = 0x0;
    *(uint8_t*)0x31d = 0x0;
    *(uint8_t*)0x31c = 0x0;
    *(uint8_t*)0x31b = 0x0;
    *(uint8_t*)0x31a = 0x0;
    *(uint8_t*)0x319 = 0x0;
    *(uint8_t*)0x318 = 0x0;
    *(uint8_t*)0x317 = 0x0;
    *(uint8_t*)0x316 = 0x0;
    *(uint8_t*)0x315 = 0x0;
    *(uint8_t*)0x314 = 0x0;
    *(uint8_t*)0x313 = 0x0;
    *(uint8_t*)0x312 = 0x0;
    *(uint8_t*)0x311 = 0x0;
    *(uint128_t*)0x310 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xe0;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x32f = 0x0;
    *(uint8_t*)0x32e = 0x0;
    *(uint8_t*)0x32d = 0x0;
    *(uint8_t*)0x32c = 0x0;
    *(uint8_t*)0x32b = 0x0;
    *(uint8_t*)0x32a = 0x0;
    *(uint8_t*)0x329 = 0x0;
    *(uint8_t*)0x328 = 0x0;
    *(uint8_t*)0x327 = v4147;
    *(uint8_t*)0x326 = v4148;
    *(uint8_t*)0x325 = v4149;
    *(uint8_t*)0x324 = v4150;
    *(uint8_t*)0x323 = v4151;
    *(uint8_t*)0x322 = v4152;
    *(uint8_t*)0x321 = v4153;
    *(uint128_t*)0x320 = v7302;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x33f = 0x0;
    *(uint8_t*)0x33e = 0x0;
    *(uint8_t*)0x33d = 0x0;
    *(uint8_t*)0x33c = 0x0;
    *(uint8_t*)0x33b = 0x0;
    *(uint8_t*)0x33a = 0x0;
    *(uint8_t*)0x339 = 0x0;
    *(uint8_t*)0x338 = 0x0;
    *(uint8_t*)0x337 = 0x0;
    *(uint8_t*)0x336 = 0x0;
    *(uint8_t*)0x335 = 0x0;
    *(uint8_t*)0x334 = 0x0;
    *(uint8_t*)0x333 = 0x0;
    *(uint8_t*)0x332 = 0x0;
    *(uint8_t*)0x331 = 0x0;
    *(uint128_t*)0x330 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x34f = 0x0;
    *(uint8_t*)0x34e = 0x0;
    *(uint8_t*)0x34d = 0x0;
    *(uint8_t*)0x34c = 0x0;
    *(uint8_t*)0x34b = 0x0;
    *(uint8_t*)0x34a = 0x0;
    *(uint8_t*)0x349 = 0x0;
    *(uint8_t*)0x348 = 0x0;
    *(uint8_t*)0x347 = 0x0;
    *(uint8_t*)0x346 = 0x0;
    *(uint8_t*)0x345 = 0x0;
    *(uint8_t*)0x344 = 0x0;
    *(uint8_t*)0x343 = 0x0;
    *(uint8_t*)0x342 = 0x0;
    *(uint8_t*)0x341 = 0x0;
    *(uint128_t*)0x340 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x35f = 0x0;
    *(uint8_t*)0x35e = 0x0;
    *(uint8_t*)0x35d = 0x0;
    *(uint8_t*)0x35c = 0x0;
    *(uint8_t*)0x35b = 0x0;
    *(uint8_t*)0x35a = 0x0;
    *(uint8_t*)0x359 = 0x0;
    *(uint8_t*)0x358 = 0x0;
    *(uint8_t*)0x357 = 0x0;
    *(uint8_t*)0x356 = 0x0;
    *(uint8_t*)0x355 = 0x0;
    *(uint8_t*)0x354 = 0x0;
    *(uint8_t*)0x353 = 0x0;
    *(uint8_t*)0x352 = 0x0;
    *(uint8_t*)0x351 = 0x0;
    *(uint128_t*)0x350 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x36f = 0x0;
    *(uint8_t*)0x36e = 0x0;
    *(uint8_t*)0x36d = 0x0;
    *(uint8_t*)0x36c = 0x0;
    *(uint8_t*)0x36b = 0x0;
    *(uint8_t*)0x36a = 0x0;
    *(uint8_t*)0x369 = 0x0;
    *(uint8_t*)0x368 = 0x0;
    *(uint8_t*)0x367 = 0x0;
    *(uint8_t*)0x366 = 0x0;
    *(uint8_t*)0x365 = 0x0;
    *(uint8_t*)0x364 = 0x0;
    *(uint8_t*)0x363 = 0x0;
    *(uint8_t*)0x362 = 0x0;
    *(uint8_t*)0x361 = 0x0;
    *(uint128_t*)0x360 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x37f = 0x0;
    *(uint8_t*)0x37e = 0x0;
    *(uint8_t*)0x37d = 0x0;
    *(uint8_t*)0x37c = 0x0;
    *(uint8_t*)0x37b = 0x0;
    *(uint8_t*)0x37a = 0x0;
    *(uint8_t*)0x379 = 0x0;
    *(uint8_t*)0x378 = 0x0;
    *(uint8_t*)0x377 = 0x0;
    *(uint8_t*)0x376 = 0x0;
    *(uint8_t*)0x375 = 0x0;
    *(uint8_t*)0x374 = 0x0;
    *(uint8_t*)0x373 = 0x0;
    *(uint8_t*)0x372 = 0x0;
    *(uint8_t*)0x371 = 0x0;
    *(uint128_t*)0x370 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x38f = 0x0;
    *(uint8_t*)0x38e = 0x0;
    *(uint8_t*)0x38d = 0x0;
    *(uint8_t*)0x38c = 0x0;
    *(uint8_t*)0x38b = 0x0;
    *(uint8_t*)0x38a = 0x0;
    *(uint8_t*)0x389 = 0x0;
    *(uint8_t*)0x388 = 0x0;
    *(uint8_t*)0x387 = 0x0;
    *(uint8_t*)0x386 = 0x0;
    *(uint8_t*)0x385 = 0x0;
    *(uint8_t*)0x384 = 0x0;
    *(uint8_t*)0x383 = 0x0;
    *(uint8_t*)0x382 = 0x0;
    *(uint8_t*)0x381 = 0x0;
    *(uint128_t*)0x380 = 0x0;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x39f = 0x0;
    *(uint8_t*)0x39e = 0x0;
    *(uint8_t*)0x39d = 0x0;
    *(uint8_t*)0x39c = 0x0;
    *(uint8_t*)0x39b = 0x0;
    *(uint8_t*)0x39a = 0x0;
    *(uint8_t*)0x399 = 0x0;
    *(uint8_t*)0x398 = 0x0;
    *(uint8_t*)0x397 = v4147;
    *(uint8_t*)0x396 = v4148;
    *(uint8_t*)0x395 = v4149;
    *(uint8_t*)0x394 = v4150;
    *(uint8_t*)0x393 = v4151;
    *(uint8_t*)0x392 = v4152;
    *(uint8_t*)0x391 = v4153;
    *(uint128_t*)0x390 = v7302;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x60;

    // 0x1802923d3: movdqa xmmword ptr [rcx], xmm1
    *(uint8_t*)0x3af = 0x0;
    *(uint8_t*)0x3ae = 0x0;
    *(uint8_t*)0x3ad = 0x0;
    *(uint8_t*)0x3ac = 0x0;
    *(uint8_t*)0x3ab = 0x0;
    *(uint8_t*)0x3aa = 0x0;
    *(uint8_t*)0x3a9 = 0x0;
    *(uint8_t*)0x3a8 = 0x0;
    *(uint8_t*)0x3a7 = 0x0;
    *(uint8_t*)0x3a6 = 0x0;
    *(uint8_t*)0x3a5 = 0x0;
    *(uint8_t*)0x3a4 = 0x0;
    *(uint8_t*)0x3a3 = 0x0;
    *(uint8_t*)0x3a2 = 0x0;
    *(uint8_t*)0x3a1 = 0x0;
    *(uint128_t*)0x3a0 = 0x0;

    // 0x1802923d7: movdqa xmmword ptr [rcx + 0x10], xmm2
    *(uint8_t*)0x3bf = 0x0;
    *(uint8_t*)0x3be = 0x0;
    *(uint8_t*)0x3bd = 0x0;
    *(uint8_t*)0x3bc = 0x0;
    *(uint8_t*)0x3bb = 0x0;
    *(uint8_t*)0x3ba = 0x0;
    *(uint8_t*)0x3b9 = 0x0;
    *(uint8_t*)0x3b8 = 0x0;
    *(uint8_t*)0x3b7 = 0x0;
    *(uint8_t*)0x3b6 = 0x0;
    *(uint8_t*)0x3b5 = 0x0;
    *(uint8_t*)0x3b4 = 0x0;
    *(uint8_t*)0x3b3 = 0x0;
    *(uint8_t*)0x3b2 = 0x0;
    *(uint8_t*)0x3b1 = 0x0;
    *(uint128_t*)0x3b0 = 0x0;

    // 0x1802923dc: movdqa xmmword ptr [rcx + 0x20], xmm3
    *(uint8_t*)0x3cf = 0x0;
    *(uint8_t*)0x3ce = 0x0;
    *(uint8_t*)0x3cd = 0x0;
    *(uint8_t*)0x3cc = 0x0;
    *(uint8_t*)0x3cb = 0x0;
    *(uint8_t*)0x3ca = 0x0;
    *(uint8_t*)0x3c9 = 0x0;
    *(uint8_t*)0x3c8 = 0x0;
    *(uint8_t*)0x3c7 = 0x0;
    *(uint8_t*)0x3c6 = 0x0;
    *(uint8_t*)0x3c5 = 0x0;
    *(uint8_t*)0x3c4 = 0x0;
    *(uint8_t*)0x3c3 = 0x0;
    *(uint8_t*)0x3c2 = 0x0;
    *(uint8_t*)0x3c1 = 0x0;
    *(uint128_t*)0x3c0 = 0x0;

    // 0x1802923e1: movdqa xmmword ptr [rcx + 0x30], xmm4
    *(uint8_t*)0x3df = 0x0;
    *(uint8_t*)0x3de = 0x0;
    *(uint8_t*)0x3dd = 0x0;
    *(uint8_t*)0x3dc = 0x0;
    *(uint8_t*)0x3db = 0x0;
    *(uint8_t*)0x3da = 0x0;
    *(uint8_t*)0x3d9 = 0x0;
    *(uint8_t*)0x3d8 = 0x0;
    *(uint8_t*)0x3d7 = 0x0;
    *(uint8_t*)0x3d6 = 0x0;
    *(uint8_t*)0x3d5 = 0x0;
    *(uint8_t*)0x3d4 = 0x0;
    *(uint8_t*)0x3d3 = 0x0;
    *(uint8_t*)0x3d2 = 0x0;
    *(uint8_t*)0x3d1 = 0x0;
    *(uint128_t*)0x3d0 = 0x0;

    // 0x1802923fa: movdqa xmmword ptr [rcx + 0x40], xmm1
    *(uint8_t*)0x3ef = 0x0;
    *(uint8_t*)0x3ee = 0x0;
    *(uint8_t*)0x3ed = 0x0;
    *(uint8_t*)0x3ec = 0x0;
    *(uint8_t*)0x3eb = 0x0;
    *(uint8_t*)0x3ea = 0x0;
    *(uint8_t*)0x3e9 = 0x0;
    *(uint8_t*)0x3e8 = 0x0;
    *(uint8_t*)0x3e7 = 0x0;
    *(uint8_t*)0x3e6 = 0x0;
    *(uint8_t*)0x3e5 = 0x0;
    *(uint8_t*)0x3e4 = 0x0;
    *(uint8_t*)0x3e3 = 0x0;
    *(uint8_t*)0x3e2 = 0x0;
    *(uint8_t*)0x3e1 = 0x0;
    *(uint128_t*)0x3e0 = 0x0;

    // 0x1802923ff: movdqa xmmword ptr [rcx + 0x50], xmm2
    *(uint8_t*)0x3ff = 0x0;
    *(uint8_t*)0x3fe = 0x0;
    *(uint8_t*)0x3fd = 0x0;
    *(uint8_t*)0x3fc = 0x0;
    *(uint8_t*)0x3fb = 0x0;
    *(uint8_t*)0x3fa = 0x0;
    *(uint8_t*)0x3f9 = 0x0;
    *(uint8_t*)0x3f8 = 0x0;
    *(uint8_t*)0x3f7 = 0x0;
    *(uint8_t*)0x3f6 = 0x0;
    *(uint8_t*)0x3f5 = 0x0;
    *(uint8_t*)0x3f4 = 0x0;
    *(uint8_t*)0x3f3 = 0x0;
    *(uint8_t*)0x3f2 = 0x0;
    *(uint8_t*)0x3f1 = 0x0;
    *(uint128_t*)0x3f0 = 0x0;

    // 0x180292404: movdqa xmmword ptr [rcx + 0x60], xmm3
    *(uint8_t*)0x40f = 0x0;
    *(uint8_t*)0x40e = 0x0;
    *(uint8_t*)0x40d = 0x0;
    *(uint8_t*)0x40c = 0x0;
    *(uint8_t*)0x40b = 0x0;
    *(uint8_t*)0x40a = 0x0;
    *(uint8_t*)0x409 = 0x0;
    *(uint8_t*)0x408 = 0x0;
    *(uint8_t*)0x407 = v4147;
    *(uint8_t*)0x406 = v4148;
    *(uint8_t*)0x405 = v4149;
    *(uint8_t*)0x404 = v4150;
    *(uint8_t*)0x403 = v4151;
    *(uint8_t*)0x402 = v4152;
    *(uint8_t*)0x401 = v4153;
    *(uint128_t*)0x400 = v7302;

    // 0x180292409: movdqa xmmword ptr [rcx + 0x70], xmm4
    *(uint8_t*)0x41f = 0x0;
    *(uint8_t*)0x41e = 0x0;
    *(uint8_t*)0x41d = 0x0;
    *(uint8_t*)0x41c = 0x0;
    *(uint8_t*)0x41b = 0x0;
    *(uint8_t*)0x41a = 0x0;
    *(uint8_t*)0x419 = 0x0;
    *(uint8_t*)0x418 = 0x0;
    *(uint8_t*)0x417 = 0x0;
    *(uint8_t*)0x416 = 0x0;
    *(uint8_t*)0x415 = 0x0;
    *(uint8_t*)0x414 = 0x0;
    *(uint8_t*)0x413 = 0x0;
    *(uint8_t*)0x412 = 0x0;
    *(uint8_t*)0x411 = 0x0;
    *(uint128_t*)0x410 = 0x0;

    // 0x180292423: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x18029246c: movdqu xmmword ptr [rcx + r9 - 0x60], xmm1
    *(uint8_t*)0x42f = 0x0;
    *(uint8_t*)0x42e = 0x0;
    *(uint8_t*)0x42d = 0x0;
    *(uint8_t*)0x42c = 0x0;
    *(uint8_t*)0x42b = 0x0;
    *(uint8_t*)0x42a = 0x0;
    *(uint8_t*)0x429 = 0x0;
    *(uint8_t*)0x428 = 0x0;
    *(uint8_t*)0x427 = 0x0;
    *(uint8_t*)0x426 = 0x0;
    *(uint8_t*)0x425 = 0x0;
    *(uint8_t*)0x424 = 0x0;
    *(uint8_t*)0x423 = 0x0;
    *(uint8_t*)0x422 = 0x0;
    *(uint8_t*)0x421 = 0x0;
    *(uint128_t*)0x420 = 0x0;

    // 0x18029247a: movdqu xmmword ptr [rcx + r9 - 0x50], xmm1
    *(uint8_t*)0x43f = 0x0;
    *(uint8_t*)0x43e = 0x0;
    *(uint8_t*)0x43d = 0x0;
    *(uint8_t*)0x43c = 0x0;
    *(uint8_t*)0x43b = 0x0;
    *(uint8_t*)0x43a = 0x0;
    *(uint8_t*)0x439 = 0x0;
    *(uint8_t*)0x438 = 0x0;
    *(uint8_t*)0x437 = 0x0;
    *(uint8_t*)0x436 = 0x0;
    *(uint8_t*)0x435 = 0x0;
    *(uint8_t*)0x434 = 0x0;
    *(uint8_t*)0x433 = 0x0;
    *(uint8_t*)0x432 = 0x0;
    *(uint8_t*)0x431 = 0x0;
    *(uint128_t*)0x430 = 0x0;

    // 0x180292488: movdqu xmmword ptr [rcx + r9 - 0x40], xmm1
    *(uint8_t*)0x44f = 0x0;
    *(uint8_t*)0x44e = 0x0;
    *(uint8_t*)0x44d = 0x0;
    *(uint8_t*)0x44c = 0x0;
    *(uint8_t*)0x44b = 0x0;
    *(uint8_t*)0x44a = 0x0;
    *(uint8_t*)0x449 = 0x0;
    *(uint8_t*)0x448 = 0x0;
    *(uint8_t*)0x447 = 0x0;
    *(uint8_t*)0x446 = 0x0;
    *(uint8_t*)0x445 = 0x0;
    *(uint8_t*)0x444 = 0x0;
    *(uint8_t*)0x443 = 0x0;
    *(uint8_t*)0x442 = 0x0;
    *(uint8_t*)0x441 = 0x0;
    *(uint128_t*)0x440 = 0x0;

    // 0x180292496: movdqu xmmword ptr [rcx + r9 - 0x30], xmm1
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint8_t*)0x458 = 0x0;
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint128_t*)0x450 = 0x0;

    // 0x1802924a4: movdqu xmmword ptr [rcx + r9 - 0x20], xmm1
    *(uint8_t*)0x46f = 0x0;
    *(uint8_t*)0x46e = 0x0;
    *(uint8_t*)0x46d = 0x0;
    *(uint8_t*)0x46c = 0x0;
    *(uint8_t*)0x46b = 0x0;
    *(uint8_t*)0x46a = 0x0;
    *(uint8_t*)0x469 = 0x0;
    *(uint8_t*)0x468 = 0x0;
    *(uint8_t*)0x467 = 0x0;
    *(uint8_t*)0x466 = 0x0;
    *(uint8_t*)0x465 = 0x0;
    *(uint8_t*)0x464 = 0x0;
    *(uint8_t*)0x463 = 0x0;
    *(uint8_t*)0x462 = 0x0;
    *(uint8_t*)0x461 = 0x0;
    *(uint128_t*)0x460 = 0x0;

    // 0x1802924ab: movdqu xmmword ptr [rcx + r8 - 0x10], xmm5
    *(uint8_t*)0x47f = 0x0;
    *(uint8_t*)0x47e = 0x0;
    *(uint8_t*)0x47d = 0x0;
    *(uint8_t*)0x47c = 0x0;
    *(uint8_t*)0x47b = 0x0;
    *(uint8_t*)0x47a = 0x0;
    *(uint8_t*)0x479 = 0x0;
    *(uint8_t*)0x478 = 0x0;
    *(uint8_t*)0x477 = 0x0;
    *(uint8_t*)0x476 = 0x0;
    *(uint8_t*)0x475 = 0x0;
    *(uint8_t*)0x474 = 0x0;
    *(uint8_t*)0x473 = 0x0;
    *(uint8_t*)0x472 = 0x0;
    *(uint8_t*)0x471 = 0x0;
    *(uint128_t*)0x470 = 0x0;

    // 0x1802924b2: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x18039a1b6: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x18039a1bb;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v7011;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7089;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9046;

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
    *(uint8_t*)0x7fff001fee6f = v4147;
    *(uint8_t*)0x7fff001fee6e = v4148;
    *(uint8_t*)0x7fff001fee6d = v4149;
    *(uint8_t*)0x7fff001fee6c = v4150;
    *(uint8_t*)0x7fff001fee6b = v4151;
    *(uint8_t*)0x7fff001fee6a = v4152;
    *(uint8_t*)0x7fff001fee69 = v4153;
    *(uint128_t*)0x7fff001fee68 = v7302;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v8806;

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
    *(uint64_t*)0x7fff001fee28 = v9060;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v7045;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9171;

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
    *(uint64_t*)0x7fff001feeb8 = v8790;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
    *(uint64_t*)0x7fff001feec0 = v8798;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x24;
    *(uint64_t*)0x7fff001feec8 = v8843;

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
    *(uint8_t*)0x7fff001feee7 = t510;
    *(uint8_t*)0x7fff001feee6 = t511;
    *(uint8_t*)0x7fff001feee5 = t512;
    *(uint8_t*)0x7fff001feee4 = t513;
    *(uint8_t*)0x7fff001feee3 = t514;
    *(uint8_t*)0x7fff001feee2 = t515;
    *(uint8_t*)0x7fff001feee1 = t516;
    *(uint64_t*)0x7fff001feee0 = v7033;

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
    *(uint8_t*)0x7fff001feeff = t517;
    *(uint8_t*)0x7fff001feefe = t518;
    *(uint8_t*)0x7fff001feefd = t519;
    *(uint8_t*)0x7fff001feefc = t520;
    *(uint8_t*)0x7fff001feefb = t521;
    *(uint8_t*)0x7fff001feefa = t522;
    *(uint8_t*)0x7fff001feef9 = t523;
    *(uint64_t*)0x7fff001feef8 = v7037;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9187;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9335;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8825;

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
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
    *(uint64_t*)0x7fff001fef30 = v9184;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7047;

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
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v7053;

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
    *(uint8_t*)0x7fff001fef7f = t538;
    *(uint8_t*)0x7fff001fef7e = t539;
    *(uint8_t*)0x7fff001fef7d = t540;
    *(uint8_t*)0x7fff001fef7c = t541;
    *(uint8_t*)0x7fff001fef7b = t542;
    *(uint8_t*)0x7fff001fef7a = t543;
    *(uint8_t*)0x7fff001fef79 = t544;
    *(uint64_t*)0x7fff001fef78 = v7057;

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
    *(uint64_t*)0x7fff001fefb0 = v9348;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t545;
    *(uint8_t*)0x7fff001fefbe = t546;
    *(uint8_t*)0x7fff001fefbd = t547;
    *(uint8_t*)0x7fff001fefbc = t548;
    *(uint8_t*)0x7fff001fefbb = t549;
    *(uint8_t*)0x7fff001fefba = t550;
    *(uint8_t*)0x7fff001fefb9 = t551;
    *(uint64_t*)0x7fff001fefb8 = v7067;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7091;

    // 0x18039a1c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9614;

    // 0x181578943: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9647;

    // 0x181578951: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9666;

    // 0x181578963: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9679;

    // 0x181578975: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xaa;
    *(uint8_t*)0x7fff001fefee = 0x33;
    *(uint8_t*)0x7fff001fefed = 0x51;
    *(uint8_t*)0x7fff001fefec = 0xce;
    *(uint8_t*)0x7fff001fefeb = 0xe8;
    *(uint8_t*)0x7fff001fefea = 0xad;
    *(uint8_t*)0x7fff001fefe9 = 0xad;
    *(uint64_t*)0x7fff001fefe8 = v9692;

    // 0x18157898a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xf8;
    *(uint8_t*)0x7fff001feff6 = 0xe7;
    *(uint8_t*)0x7fff001feff5 = 0xf4;
    *(uint8_t*)0x7fff001feff4 = 0x94;
    *(uint8_t*)0x7fff001feff3 = 0x24;
    *(uint8_t*)0x7fff001feff2 = 0x6;
    *(uint8_t*)0x7fff001feff1 = 0xbe;
    *(uint64_t*)0x7fff001feff0 = v9707;

    // 0x1809f1ed4: push rbp
    *(uint8_t*)0x7fff001fee37 = t545;
    *(uint8_t*)0x7fff001fee36 = t546;
    *(uint8_t*)0x7fff001fee35 = t547;
    *(uint8_t*)0x7fff001fee34 = t548;
    *(uint8_t*)0x7fff001fee33 = t549;
    *(uint8_t*)0x7fff001fee32 = t550;
    *(uint8_t*)0x7fff001fee31 = t551;
    *(uint64_t*)0x7fff001fee30 = v7067;

    // 0x1809f1eef: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t552;
    *(uint8_t*)0x7fff001fed96 = t553;
    *(uint8_t*)0x7fff001fed95 = t554;
    *(uint8_t*)0x7fff001fed94 = t555;
    *(uint8_t*)0x7fff001fed93 = t556;
    *(uint8_t*)0x7fff001fed92 = t557;
    *(uint8_t*)0x7fff001fed91 = t558;
    *(uint64_t*)0x7fff001fed90 = v9770;

    // 0x1809f1f0a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8e8a77fc65f2f2a1;

    // 0x1809f1f10: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9802;

    // 0x1809f1f23: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8e8a77fc65f2f2a2;

    // 0x1809f1f2c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9832;

    // 0x1809f1f6d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1033cd803676ce02;

    // 0x1809f1f74: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9909;

    // 0x1809f1f8d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xf8;
    *(uint8_t*)0x7fff001fee16 = 0xe7;
    *(uint8_t*)0x7fff001fee15 = 0xf4;
    *(uint8_t*)0x7fff001fee14 = 0x94;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0x6;
    *(uint8_t*)0x7fff001fee11 = 0xbe;
    *(uint64_t*)0x7fff001fee10 = v9856;

    // 0x1809f206c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10054;

    // 0x1809f207e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v9610;

    // 0x1809f20b3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xfa;
    *(uint8_t*)0x7fff001fecfe = 0x6a;
    *(uint8_t*)0x7fff001fecfd = 0xb9;
    *(uint8_t*)0x7fff001fecfc = 0x7f;
    *(uint8_t*)0x7fff001fecfb = 0xf6;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0x7d;
    *(uint64_t*)0x7fff001fecf8 = v10299;

    // 0x1809f20ff: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x44;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0xb7;
    *(uint8_t*)0x7fff001fed04 = 0x35;
    *(uint8_t*)0x7fff001fed03 = 0x5d;
    *(uint8_t*)0x7fff001fed02 = 0x1b;
    *(uint8_t*)0x7fff001fed01 = 0x2c;
    *(uint64_t*)0x7fff001fed00 = v10390;

    // 0x1809f212f: mov ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1809f2137: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10457;

    // 0x1809f2168: mov ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1809f2184: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t561;
    *(uint8_t*)0x7fff001fed1e = t562;
    *(uint8_t*)0x7fff001fed1d = t563;
    *(uint8_t*)0x7fff001fed1c = t564;
    *(uint8_t*)0x7fff001fed1b = t565;
    *(uint8_t*)0x7fff001fed1a = t566;
    *(uint8_t*)0x7fff001fed19 = t567;
    *(uint64_t*)0x7fff001fed18 = v10551;

    // 0x1809f21ae: mov ecx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1809f21ca: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t569;
    *(uint8_t*)0x7fff001fed16 = t570;
    *(uint8_t*)0x7fff001fed15 = t571;
    *(uint8_t*)0x7fff001fed14 = t572;
    *(uint8_t*)0x7fff001fed13 = t573;
    *(uint8_t*)0x7fff001fed12 = t574;
    *(uint8_t*)0x7fff001fed11 = t575;
    *(uint64_t*)0x7fff001fed10 = v10634;

    // 0x1809f21ec: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t576;
    *(uint8_t*)0x7fff001fed9e = t577;
    *(uint8_t*)0x7fff001fed9d = t578;
    *(uint8_t*)0x7fff001fed9c = t579;
    *(uint8_t*)0x7fff001fed9b = t580;
    *(uint8_t*)0x7fff001fed9a = t581;
    *(uint8_t*)0x7fff001fed99 = t582;
    *(uint64_t*)0x7fff001fed98 = v9768;

    // 0x1809f220f: mov ecx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1809f2237: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t584;
    *(uint8_t*)0x7fff001fed26 = t585;
    *(uint8_t*)0x7fff001fed25 = t586;
    *(uint8_t*)0x7fff001fed24 = t587;
    *(uint8_t*)0x7fff001fed23 = t588;
    *(uint8_t*)0x7fff001fed22 = t589;
    *(uint8_t*)0x7fff001fed21 = t590;
    *(uint64_t*)0x7fff001fed20 = v10771;

    // 0x1809f2267: mov ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x1809f2273: movzx eax, word ptr [rcx + 8]
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x1809f2277: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t495;
    *(uint64_t*)0x7fff001fedf0 = v10842;

    // 0x1809f227e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0x27;
    *(uint8_t*)0x7fff001fed8d = 0xfb;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x7;
    *(uint8_t*)0x7fff001fed8a = 0x33;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v10855;

    // 0x1809f2289: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10868;

    // 0x1809f2291: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v10881;

    // 0x1809f229c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10894;

    // 0x1809f22a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v10907;

    // 0x1809f22b5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10920;

    // 0x1809f22c0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0x6e;
    *(uint8_t*)0x7fff001fed45 = 0xa;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x8e;
    *(uint8_t*)0x7fff001fed42 = 0x9b;
    *(uint8_t*)0x7fff001fed41 = 0x89;
    *(uint64_t*)0x7fff001fed40 = v10933;

    // 0x1809f22ce: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0xe0;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v10946;

    // 0x1809f22da: and r11d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1809f22dd: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t608;
    *(uint8_t*)0x7fff001fed7e = t609;
    *(uint8_t*)0x7fff001fed7d = t610;
    *(uint8_t*)0x7fff001fed7c = t611;
    *(uint8_t*)0x7fff001fed7b = t612;
    *(uint8_t*)0x7fff001fed7a = t613;
    *(uint8_t*)0x7fff001fed79 = t614;
    *(uint64_t*)0x7fff001fed78 = v10962;

    // 0x1809f23ce: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11248;

    // 0x1809f240b: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0xd0;

    // 0x1809f2433: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb76690ec6e116898;

    // 0x1809f2468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11429;

    // 0x1809f2476: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x90;
    *(uint8_t*)0x7fff001fed36 = 0x25;
    *(uint8_t*)0x7fff001fed35 = 0xf9;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0xbb;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0x2a;
    *(uint64_t*)0x7fff001fed30 = v11458;

    // 0x1809f2483: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t615;
    *(uint8_t*)0x7fff001fee06 = t616;
    *(uint8_t*)0x7fff001fee05 = t617;
    *(uint8_t*)0x7fff001fee04 = t618;
    *(uint8_t*)0x7fff001fee03 = t619;
    *(uint8_t*)0x7fff001fee02 = t620;
    *(uint8_t*)0x7fff001fee01 = t621;
    *(uint64_t*)0x7fff001fee00 = v11276;

    // 0x1809f24a8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t622;
    *(uint8_t*)0x7fff001fedfe = t623;
    *(uint8_t*)0x7fff001fedfd = t624;
    *(uint8_t*)0x7fff001fedfc = t625;
    *(uint8_t*)0x7fff001fedfb = t626;
    *(uint8_t*)0x7fff001fedfa = t627;
    *(uint8_t*)0x7fff001fedf9 = t628;
    *(uint64_t*)0x7fff001fedf8 = v11530;

    // 0x1809f24c0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11555;

    // 0x1809f24d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11583;

    // 0x1809f24ea: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11598;

    // 0x1809f24f1: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f25c0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11624;

    // 0x1809f25d0: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1809f25e2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11902;

    // 0x1809f25fd: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11572;

    // 0x1809f2636: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa3fbfed870a8784c;

    // 0x1809f2679: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0xd3;
    *(uint8_t*)0x7fff001fed4c = 0x72;
    *(uint8_t*)0x7fff001fed4b = 0x20;
    *(uint8_t*)0x7fff001fed4a = 0x49;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v12091;

    // 0x1809f26f4: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12036;

    // 0x1809f26fe: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t629;
    *(uint8_t*)0x7fff001fee26 = t630;
    *(uint8_t*)0x7fff001fee25 = t631;
    *(uint8_t*)0x7fff001fee24 = t632;
    *(uint8_t*)0x7fff001fee23 = t633;
    *(uint8_t*)0x7fff001fee22 = t634;
    *(uint8_t*)0x7fff001fee21 = t635;
    *(uint64_t*)0x7fff001fee20 = v12268;

    // 0x1809f275c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xc;
    *(uint8_t*)0x7fff001fedee = 0xab;
    *(uint8_t*)0x7fff001feded = 0xad;
    *(uint8_t*)0x7fff001fedec = 0x7f;
    *(uint8_t*)0x7fff001fedeb = 0x87;
    *(uint8_t*)0x7fff001fedea = 0x2e;
    *(uint8_t*)0x7fff001fede9 = 0x33;
    *(uint64_t*)0x7fff001fede8 = v12355;

    // 0x1809f2780: shr esi, cl
    *(bytes<0>*)<sym> = t636;

    // 0x1809f2797: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t637;
    *(uint8_t*)0x7fff001fedfe = t638;
    *(uint8_t*)0x7fff001fedfd = t639;
    *(uint8_t*)0x7fff001fedfc = t640;
    *(uint8_t*)0x7fff001fedfb = t612;
    *(uint8_t*)0x7fff001fedfa = t613;
    *(uint8_t*)0x7fff001fedf9 = t614;
    *(uint64_t*)0x7fff001fedf8 = v12442;

    // 0x1809f27be: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12500;

    // 0x1809f2812: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t641;
    *(uint8_t*)0x7fff001fede6 = t642;
    *(uint8_t*)0x7fff001fede5 = t643;
    *(uint8_t*)0x7fff001fede4 = t644;
    *(uint8_t*)0x7fff001fede3 = t645;
    *(uint8_t*)0x7fff001fede2 = t646;
    *(uint8_t*)0x7fff001fede1 = t647;
    *(uint64_t*)0x7fff001fede0 = v12627;

    // 0x1809f283c: mov r8d, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x1809f283f: and r8d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1809f2842: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t650;

    // 0x1809f2846: and ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1809f284f: mov ebx, r9d
    *(bytes<0>*)<sym> = t652;

    // 0x1809f2852: and ebx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x1809f285d: cmp r8d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1809f2864: add edi, esi
    *(bytes<0>*)<sym> = t655;

    // 0x1809f2866: add r9d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x1809f2869: and edx, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x1809f287e: add eax, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x1809f2884: cmp ebx, edx
    *(bytes<0>*)<sym> = t659;

    // 0x1809f288c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t660;

    // 0x1809f2895: and edx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x1809f2897: or edx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x1809f289a: add edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1809f28be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t664;
    *(uint8_t*)0x7fff001fedd6 = t665;
    *(uint8_t*)0x7fff001fedd5 = t666;
    *(uint8_t*)0x7fff001fedd4 = t667;
    *(uint8_t*)0x7fff001fedd3 = t668;
    *(uint8_t*)0x7fff001fedd2 = t669;
    *(uint8_t*)0x7fff001fedd1 = t670;
    *(uint64_t*)0x7fff001fedd0 = v12898;

    // 0x1809f28f3: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1809f290a: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1809f2910: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2916: mov dword ptr [rbp - 0x7c], r15d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1809f292d: sub eax, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1809f292f: shr eax, 0x1f
    *(bytes<0>*)<sym> = t672;

    // 0x1809f293b: add ecx, edx
    *(bytes<0>*)<sym> = t673;

    // 0x1809f293d: add ecx, 0xccc08e39
    *(bytes<0>*)<sym> = t674;

    // 0x1809f2943: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t675;
    *(uint8_t*)0x7fff001fedf6 = t676;
    *(uint8_t*)0x7fff001fedf5 = t677;
    *(uint8_t*)0x7fff001fedf4 = t678;
    *(uint8_t*)0x7fff001fedf3 = t679;
    *(uint8_t*)0x7fff001fedf2 = t680;
    *(uint8_t*)0x7fff001fedf1 = t681;
    *(uint64_t*)0x7fff001fedf0 = v13096;

    // 0x1809f294a: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t682;

    // 0x1809f294e: mov edi, edx
    *(bytes<0>*)<sym> = t683;

    // 0x1809f2972: mov ecx, r13d
    *(bytes<0>*)<sym> = t684;

    // 0x1809f2978: mov ecx, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x1809f29a9: mov ecx, r13d
    *(bytes<0>*)<sym> = t684;

    // 0x1809f29af: mov ecx, r9d
    *(bytes<0>*)<sym> = t686;

    // 0x1809f29ea: mov ecx, r13d
    *(bytes<0>*)<sym> = t684;

    // 0x1809f29f0: mov ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x1809f2a2a: mov ecx, r13d
    *(bytes<0>*)<sym> = t684;

    // 0x1809f2a30: mov ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x1809f2a84: movzx edx, r12b
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x1809f2a88: lea r12d, [rdx + r15]
    *(bytes<0>*)<sym> = t691;

    // 0x1809f2a8c: add edx, r15d
    *(bytes<0>*)<sym> = t692;

    // 0x1809f2a8f: add edx, 0x7ffed0
    *(bytes<0>*)<sym> = t693;

    // 0x1809f2a95: and r12d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1809f2a98: and edx, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x1809f2aa7: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2adf: cmp dword ptr [rbp - 0x30], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2ae7: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b09: cmp r12d, eax
    *(bytes<0>*)<sym> = t696;

    // 0x1809f2b0c: adc r14d, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1809f2b12: and r9d, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x1809f2b17: cmp r12d, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1809f2b1d: add r14d, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x1809f2b20: add r14d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x1809f2b23: and ecx, r14d
    *(bytes<0>*)<sym> = t702;

    // 0x1809f2b37: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b46: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b4f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x1809f2b5a: cmp r9d, edi
    *(bytes<0>*)<sym> = v13734;

    // 0x1809f2b5d: adc esi, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x1809f2b5f: movzx eax, al
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x1809f2b62: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t707;

    // 0x1809f2b65: dec ecx
    *(bytes<0>*)<sym> = t708;

    // 0x1809f2cc6: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809f2cd1: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2cda: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2d9b: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v14650;

    // 0x1809f2da3: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t716;
    *(uint8_t*)0x7fff001fee7e = t717;
    *(uint8_t*)0x7fff001fee7d = t718;
    *(uint8_t*)0x7fff001fee7c = t719;
    *(uint8_t*)0x7fff001fee7b = t720;
    *(uint8_t*)0x7fff001fee7a = t721;
    *(uint8_t*)0x7fff001fee79 = t722;
    *(uint64_t*)0x7fff001fee78 = v14663;

    // 0x1809f2da8: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t723;
    *(uint8_t*)0x7fff001feebe = t724;
    *(uint8_t*)0x7fff001feebd = t725;
    *(uint8_t*)0x7fff001feebc = t726;
    *(uint8_t*)0x7fff001feebb = t727;
    *(uint8_t*)0x7fff001feeba = t728;
    *(uint8_t*)0x7fff001feeb9 = t729;
    *(uint64_t*)0x7fff001feeb8 = v14126;

    // 0x1809f2dad: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t730;
    *(uint8_t*)0x7fff001feec6 = t731;
    *(uint8_t*)0x7fff001feec5 = t732;
    *(uint8_t*)0x7fff001feec4 = t733;
    *(uint8_t*)0x7fff001feec3 = t734;
    *(uint8_t*)0x7fff001feec2 = t735;
    *(uint8_t*)0x7fff001feec1 = t736;
    *(uint64_t*)0x7fff001feec0 = v14512;

    // 0x1809f2db5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t737;
    *(uint8_t*)0x7fff001fef36 = t738;
    *(uint8_t*)0x7fff001fef35 = t739;
    *(uint8_t*)0x7fff001fef34 = t740;
    *(uint8_t*)0x7fff001fef33 = t741;
    *(uint8_t*)0x7fff001fef32 = t742;
    *(uint8_t*)0x7fff001fef31 = t743;
    *(uint64_t*)0x7fff001fef30 = v14591;

    // 0x1809f2dc1: and esi, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x1809f2dc3: or esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t745;

    // 0x1809f2e10: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t746;
    *(uint8_t*)0x7fff001fefb6 = t747;
    *(uint8_t*)0x7fff001fefb5 = t748;
    *(uint8_t*)0x7fff001fefb4 = t749;
    *(uint8_t*)0x7fff001fefb3 = t750;
    *(uint8_t*)0x7fff001fefb2 = t751;
    *(uint8_t*)0x7fff001fefb1 = t752;
    *(uint64_t*)0x7fff001fefb0 = v14827;

    // 0x1809f2ed4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t753;
    *(uint8_t*)0x7fff001fefde = t754;
    *(uint8_t*)0x7fff001fefdd = t755;
    *(uint8_t*)0x7fff001fefdc = t756;
    *(uint8_t*)0x7fff001fefdb = t757;
    *(uint8_t*)0x7fff001fefda = t758;
    *(uint8_t*)0x7fff001fefd9 = t759;
    *(uint64_t*)0x7fff001fefd8 = v15047;

    // 0x1809f2edc: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x59;
    *(uint64_t*)0x7fff001fefe0 = v14903;
```
