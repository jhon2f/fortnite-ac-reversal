# Devirtualized pseudocode — chain driver_140394bba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140394bba` |
| seed | `0xaababa7e9500ea4a` |
| insns_emulated | `3359` |
| expected_insns | `898` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x62ce3507b49ba026` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 862 |
| raw mem_writes | 5811 |
| stmts after lifting | 1959 |
| constant-only writes before fold | 1074 |
| constant-only writes after fold  | 1074 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 557 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x62ce3507b49b8d68
   rcx = 0x0
   rdx = 0xfffffff0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x62ce3507b49ba028
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3166 + v3087)
    t4 = (v4871 ^ v4867)
    t5 = (v4873 * v4867)
    t6 = (v4884 >> 0x3c)
    t7 = (v4893 >> 0x20)
    t8 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
    t9 = (v4911 ^ v4909)
   t10 = (v4915 * v4909)
   t11 = (v4926 >> 0x3c)
   t12 = (v4935 >> 0x20)
   t13 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
   t14 = (v4902 ^ v4880)
   t15 = (v4951 * v4867)
   t16 = (v4944 ^ v4922)
   t17 = (v4962 * v4909)
   t18 = (v4958 ^ v4969)
   t19 = (v4980 ^ v4973)
   t20 = (v4991 ^ v4989)
   t21 = (v4993 * v4989)
   t22 = (v5004 >> 0x3c)
   t23 = (v5013 >> 0x20)
   t24 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t25 = (v5022 ^ v5000)
   t26 = (v5029 * v4989)
   t27 = (v5036 ^ v4969)
   t28 = (v5047 ^ v5040)
   t29 = (v5058 ^ v5056)
   t30 = (v5060 * v5056)
   t31 = (v5071 >> 0x3c)
   t32 = (v5080 >> 0x20)
   t33 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t34 = (v5049 | v4982)
   t35 = (v5089 ^ v5067)
   t36 = (v5103 * v5056)
   t37 = (v5110 ^ v4969)
   t38 = (v5121 ^ v5114)
   t39 = (v5123 | v5096)
   t40 = concat(0x0, ((v5175 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5181)
   t42 = (v5202 ^ v5200)
   t43 = (v5204 * v5200)
   t44 = (v5215 >> 0x3c)
   t45 = (v5224 >> 0x20)
   t46 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
   t47 = (v5233 ^ v5211)
   t48 = (v5240 * v5200)
   t49 = (v5247 ^ v4969)
   t50 = (v5269 - v4859)
   t51 = (v5271 - v5166)
   t52 = (v5287 + v5279)
   t53 = (v5301 ^ v5297)
   t54 = (v5303 * v5297)
   t55 = (v5314 >> 0x3c)
   t56 = (v5323 >> 0x20)
   t57 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t58 = (v5341 ^ v5339)
   t59 = (v5343 * v5339)
   t60 = (v5354 >> 0x3c)
   t61 = (v5363 >> 0x20)
   t62 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
   t63 = (v5332 ^ v5310)
   t64 = (v5379 * v5297)
   t65 = (v5372 ^ v5350)
   t66 = (v5390 * v5339)
   t67 = (v5397 ^ v5386)
   t68 = (v5408 ^ v5401)
   t69 = (v5421 ^ v5417)
   t70 = (v5423 * v5417)
   t71 = (v5434 >> 0x3c)
   t72 = (v5443 >> 0x20)
   t73 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
   t74 = (v5452 ^ v5430)
   t75 = (v5459 * v5417)
   t76 = (v5466 ^ v5386)
   t77 = (v5477 ^ v5470)
   t78 = (v5289 * v5182)
   t79 = (v5166 + v5486)
   t80 = (v5501 + v4859)
   t81 = (v5511 - v5503)
   t82 = (v5479 | v5410)
   t83 = concat(extract<63:8>(v5410), ((v5543 == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v5410), (((v5543 == 1) ? 0x1 : 0x0) & 0x1))
   t85 = (v5556 ^ v5554)
   t86 = (v5560 * v5554)
   t87 = (v5571 >> 0x3c)
   t88 = (v5580 >> 0x20)
   t89 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
   t90 = (v5589 ^ v5567)
   t91 = (v5596 * v5554)
   t92 = (v5603 ^ v5386)
   t93 = concat(0x0, ((v5629 == 1) ? 0x1 : 0x0))
   t94 = (v5637 ^ v5635)
   t95 = (v5639 * v5635)
   t96 = (v5650 >> 0x3c)
   t97 = (v5659 >> 0x20)
   t98 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
   t99 = zext<?>(v5676)
  t100 = zext<?>(v5679)
  t101 = (v5668 ^ v5646)
  t102 = (v5687 * v5635)
  t103 = (v5694 ^ v5386)
  t104 = (v5698 - v4859)
  t105 = (v5705 - v5166)
  t106 = (v5713 - v5486)
  t107 = (v5721 - v5534)
  t108 = (v5737 + v5729)
  t109 = (v5503 + v3747)
  t110 = (v5747 + v5534)
  t111 = (v5739 * v5680)
  t112 = (v5755 + v5763)
  t113 = (v5851 + v5829)
  t114 = (v5853 - v5847)
  t115 = (v5829 + v3827)
  t116 = (v5869 - v5847)
  t117 = (v5895 | v5897)
  t118 = (v5861 * v5919)
  t119 = (v5877 - v5937)
  t120 = (v5885 + v5937)
  t121 = (v5957 + v5949)
  t122 = (v5967 | v5969)
  t123 = (v5941 * v5971)
  t124 = (v5959 + v5989)
  t125 = (v6001 + v5780)
  t126 = (v6003 + 0x50f65)
  t127 = (v5558 - v6054)
  t128 = (v6068 - v6054)
  t129 = (v6054 + v6064)
  t130 = (v6070 - v6064)
  t131 = (v6096 | v5893)
  t132 = (v6103 | v5767)
  t133 = (v6119 * v6086)
  t134 = (v6126 + v6078)
  t135 = (v6174 * v6176)
  t136 = (v6184 * v6182)
  t137 = (v6300 * v6176)
  t138 = (v6178 + v6313)
  t139 = (v6292 - v6313)
  t140 = (v6307 - v6313)
  t141 = (v6353 * v6110)
  t142 = (v6361 + v6345)
  t143 = (v6507 * v5971)
  t144 = (v6540 * v6538)
  t145 = (v6546 + v6542)
  t146 = (v6586 * v6588)
  t147 = (v6600 * v6598)
  t148 = (v6602 + v6590)
  t149 = (v6594 * v6584)
  t150 = (v6618 * v6588)
  t151 = (v6588 * v6598)
  t152 = (v6620 + v6614)
  t153 = (v6624 + v6614)
  t154 = (v6658 * v6110)
  t155 = (v6666 + v6650)
  t156 = (v6693 + v6542)
  t157 = (v6705 * v6707)
  t158 = (v6713 * v6707)
  t159 = (v6709 + v6550)
  t160 = (v6697 - v6550)
  t161 = (v6720 - v6550)
  t162 = (v6760 * v6110)
  t163 = (v6768 + v6752)
  t164 = (v6791 - v6556)
  t165 = (v6793 * v5919)
  t166 = (v6826 - v6801)
  t167 = (v6844 + v6834)
  t168 = (v6846 * v5971)
  t169 = (v6858 + v6842)
  t170 = (v6874 + v6866)
  t171 = (v6876 + v6854)
  t172 = (v6914 * v6922)
  t173 = (v6928 + v6924)
  t174 = (v6967 + v5251)
  t175 = (v6989 - v6985)
  t176 = (v7005 + v6997)
  t177 = (v7007 * v5182)
  t178 = (v7041 + v7015)
  t179 = (v7102 * v6922)
  t180 = (v7090 - v7110)
  t181 = (v7122 + v7114)
  t182 = (v7114 - v7132)
  t183 = (v7144 + v7136)
  t184 = (v7146 * v5680)
  t185 = (v7166 + v7110)
  t186 = (v7174 + v7132)
  t187 = (v7182 + v7154)
  t188 = (v7198 + v7190)
  t189 = (v7200 + v6011)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3168)
  t275 = extract<55:48>(v3168)
  t276 = extract<47:40>(v3168)
  t277 = extract<39:32>(v3168)
  t278 = extract<31:24>(v3168)
  t279 = extract<23:16>(v3168)
  t280 = extract<15:8>(v3168)
  t281 = extract<63:56>(v3760)
  t282 = extract<55:48>(v3760)
  t283 = extract<47:40>(v3760)
  t284 = extract<39:32>(v3760)
  t285 = extract<31:24>(v3760)
  t286 = extract<23:16>(v3760)
  t287 = extract<15:8>(v3760)
  t288 = extract<63:56>(v3773)
  t289 = extract<55:48>(v3773)
  t290 = extract<47:40>(v3773)
  t291 = extract<39:32>(v3773)
  t292 = extract<31:24>(v3773)
  t293 = extract<23:16>(v3773)
  t294 = extract<15:8>(v3773)
  t295 = extract<63:56>(v3788)
  t296 = extract<55:48>(v3788)
  t297 = extract<47:40>(v3788)
  t298 = extract<39:32>(v3788)
  t299 = extract<31:24>(v3788)
  t300 = extract<23:16>(v3788)
  t301 = extract<15:8>(v3788)
  t302 = extract<63:56>(v3801)
  t303 = extract<55:48>(v3801)
  t304 = extract<47:40>(v3801)
  t305 = extract<39:32>(v3801)
  t306 = extract<31:24>(v3801)
  t307 = extract<23:16>(v3801)
  t308 = extract<15:8>(v3801)
  t309 = extract<63:56>(v3814)
  t310 = extract<55:48>(v3814)
  t311 = extract<47:40>(v3814)
  t312 = extract<39:32>(v3814)
  t313 = extract<31:24>(v3814)
  t314 = extract<23:16>(v3814)
  t315 = extract<15:8>(v3814)
  t316 = extract<63:56>(v3827)
  t317 = extract<55:48>(v3827)
  t318 = extract<47:40>(v3827)
  t319 = extract<39:32>(v3827)
  t320 = extract<31:24>(v3827)
  t321 = extract<23:16>(v3827)
  t322 = extract<15:8>(v3827)
  t323 = (extract<31:0>(v5179) & 0x1)
  t324 = extract<63:56>(v5182)
  t325 = extract<55:48>(v5182)
  t326 = extract<47:40>(v5182)
  t327 = extract<39:32>(v5182)
  t328 = extract<31:24>(v5181)
  t329 = extract<23:16>(v5181)
  t330 = extract<15:8>(v5181)
  t331 = extract<63:56>(v5251)
  t332 = extract<55:48>(v5251)
  t333 = extract<47:40>(v5251)
  t334 = extract<39:32>(v5251)
  t335 = extract<31:24>(v5251)
  t336 = extract<23:16>(v5251)
  t337 = extract<15:8>(v5251)
  t338 = (v5607 - v5614)
  t339 = (((v5543 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v5675)
  t341 = (extract<31:0>(v5633) & v5676)
  t342 = extract<63:56>(v5680)
  t343 = extract<55:48>(v5680)
  t344 = extract<47:40>(v5680)
  t345 = extract<39:32>(v5680)
  t346 = extract<31:24>(v5679)
  t347 = extract<23:16>(v5679)
  t348 = extract<15:8>(v5679)
  t349 = extract<63:56>(v5899)
  t350 = extract<55:48>(v5899)
  t351 = extract<47:40>(v5899)
  t352 = extract<39:32>(v5899)
  t353 = extract<31:24>(v5899)
  t354 = extract<23:16>(v5899)
  t355 = extract<15:8>(v5899)
  t356 = extract<63:56>(v5919)
  t357 = extract<55:48>(v5919)
  t358 = extract<47:40>(v5919)
  t359 = extract<39:32>(v5919)
  t360 = extract<31:24>(v5919)
  t361 = extract<23:16>(v5919)
  t362 = extract<15:8>(v5919)
  t363 = extract<63:56>(v5971)
  t364 = extract<55:48>(v5971)
  t365 = extract<47:40>(v5971)
  t366 = extract<39:32>(v5971)
  t367 = extract<31:24>(v5971)
  t368 = extract<23:16>(v5971)
  t369 = extract<15:8>(v5971)
  t370 = extract<63:56>(v6011)
  t371 = extract<55:48>(v6011)
  t372 = extract<47:40>(v6011)
  t373 = extract<39:32>(v6011)
  t374 = extract<31:24>(v6011)
  t375 = extract<23:16>(v6011)
  t376 = extract<15:8>(v6011)
  t377 = extract<63:56>(v5993)
  t378 = extract<55:48>(v5993)
  t379 = extract<47:40>(v5993)
  t380 = extract<39:32>(v5993)
  t381 = extract<31:24>(v5993)
  t382 = extract<23:16>(v5993)
  t383 = extract<15:8>(v5993)
  t384 = extract<63:56>(v6130)
  t385 = extract<55:48>(v6130)
  t386 = extract<47:40>(v6130)
  t387 = extract<39:32>(v6130)
  t388 = extract<31:24>(v6130)
  t389 = extract<23:16>(v6130)
  t390 = extract<15:8>(v6130)
  t391 = extract<63:56>(v6365)
  t392 = extract<55:48>(v6365)
  t393 = extract<47:40>(v6365)
  t394 = extract<39:32>(v6365)
  t395 = extract<31:24>(v6365)
  t396 = extract<23:16>(v6365)
  t397 = extract<15:8>(v6365)
  t398 = extract<63:56>(v6519)
  t399 = extract<55:48>(v6519)
  t400 = extract<47:40>(v6519)
  t401 = extract<39:32>(v6519)
  t402 = extract<31:24>(v6519)
  t403 = extract<23:16>(v6519)
  t404 = extract<15:8>(v6519)
  t405 = extract<63:56>(v6670)
  t406 = extract<55:48>(v6670)
  t407 = extract<47:40>(v6670)
  t408 = extract<39:32>(v6670)
  t409 = extract<31:24>(v6670)
  t410 = extract<23:16>(v6670)
  t411 = extract<15:8>(v6670)
  t412 = extract<63:56>(v6772)
  t413 = extract<55:48>(v6772)
  t414 = extract<47:40>(v6772)
  t415 = extract<39:32>(v6772)
  t416 = extract<31:24>(v6772)
  t417 = extract<23:16>(v6772)
  t418 = extract<15:8>(v6772)
  t419 = extract<63:56>(v6884)
  t420 = extract<55:48>(v6884)
  t421 = extract<47:40>(v6884)
  t422 = extract<39:32>(v6884)
  t423 = extract<31:24>(v6884)
  t424 = extract<23:16>(v6884)
  t425 = extract<15:8>(v6884)
  t426 = extract<63:56>(v6930)
  t427 = extract<55:48>(v6930)
  t428 = extract<47:40>(v6930)
  t429 = extract<39:32>(v6930)
  t430 = extract<31:24>(v6930)
  t431 = extract<23:16>(v6930)
  t432 = extract<15:8>(v6930)
  t433 = extract<63:56>(v7049)
  t434 = extract<55:48>(v7049)
  t435 = extract<47:40>(v7049)
  t436 = extract<39:32>(v7049)
  t437 = extract<31:24>(v7049)
  t438 = extract<23:16>(v7049)
  t439 = extract<15:8>(v7049)
  t440 = extract<7:0>(v7274)
  t441 = (0x2 * extract<7:0>(v7274))
  t442 = (0x3 * extract<7:0>(v7274))
  t443 = (0x4 * extract<7:0>(v7274))
  t444 = (0x5 * extract<7:0>(v7274))
  t445 = (0x6 * extract<7:0>(v7274))
  t446 = (0x7 * extract<7:0>(v7274))
  t447 = (0x8 * extract<7:0>(v7274))
  t448 = (0x9 * extract<7:0>(v7274))
  t449 = (0xa * extract<7:0>(v7274))
  t450 = (0xb * extract<7:0>(v7274))
  t451 = (0xc * extract<7:0>(v7274))
  t452 = (0xd * extract<7:0>(v7274))
  t453 = (0xe * extract<7:0>(v7274))
  t454 = (0xf * extract<7:0>(v7274))
  t455 = (0x10 * extract<7:0>(v7274))
  t456 = (0x11 * extract<7:0>(v7274))
  t457 = (0x12 * extract<7:0>(v7274))
  t458 = (0x13 * extract<7:0>(v7274))
  t459 = (0x14 * extract<7:0>(v7274))
  t460 = (0x15 * extract<7:0>(v7274))
  t461 = (0x16 * extract<7:0>(v7274))
  t462 = (0x17 * extract<7:0>(v7274))
  t463 = (0x18 * extract<7:0>(v7274))
  t464 = (0x19 * extract<7:0>(v7274))
  t465 = (0x1a * extract<7:0>(v7274))
  t466 = (0x1b * extract<7:0>(v7274))
  t467 = (0x1c * extract<7:0>(v7274))
  t468 = (0x1d * extract<7:0>(v7274))
  t469 = (0x1e * extract<7:0>(v7274))
  t470 = (0x1f * extract<7:0>(v7274))
  t471 = (0x20 * extract<7:0>(v7274))
  t472 = (0x21 * extract<7:0>(v7274))
  t473 = (0x22 * extract<7:0>(v7274))
  t474 = (0x23 * extract<7:0>(v7274))
  t475 = (0x24 * extract<7:0>(v7274))
  t476 = (0x25 * extract<7:0>(v7274))
  t477 = (0x26 * extract<7:0>(v7274))
  t478 = (0x27 * extract<7:0>(v7274))
  t479 = (0x28 * extract<7:0>(v7274))
  t480 = (0x29 * extract<7:0>(v7274))
  t481 = (0x2a * extract<7:0>(v7274))
  t482 = (0x2b * extract<7:0>(v7274))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142223168: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd5ac6: mov rbp, rsp
    rbp = v2783;

    // 0x140fd5ad0: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140fd5ad8: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140fd5af4: mov rdx, rcx
    rdx = v2818;

    // 0x140fd5afa: mov rax, rdx
    rax = v2822;

    // 0x140fd5b20: mov r9, rsi
    r9 = v2867;

    // 0x140fd5b23: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140fd5b3f: mov r14, r11
    r14 = v2890;

    // 0x140fd5b4f: setb bl
    rbx = t1;

    // 0x140fd5b52: or bl, r9b
    rbx = t2;

    // 0x140fd5b55: mov r11, r9
    r11 = v2869;

    // 0x140fd5b5f: imul rdi, rsi
    rdi = v2842;

    // 0x140fd5b81: mov r9, rdi
    r9 = v2979;

    // 0x140fd5b8b: mov rbx, r12
    rbx = v2673;

    // 0x140fd5bab: imul rdi, rsi
    rdi = v3021;

    // 0x140fd5bf4: imul r13, r14
    r13 = v3077;

    // 0x140fd5c12: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x140fd5c19: add rcx, rsi
    rcx = t3;

    // 0x140fd5c23: imul rdx, r11
    rdx = v3147;

    // 0x140fd5c3a: mov rdi, rsi
    rdi = v3208;

    // 0x140fd5c67: imul rsi, rdi
    rsi = v3250;

    // 0x140fd5c9c: mov r9, rcx
    r9 = v3325;

    // 0x140fd5c9f: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x140fd5cc8: mov r8, rax
    r8 = v3366;

    // 0x140fd5ccb: mov rcx, rdx
    rcx = v3367;

    // 0x140fd5cd8: mov rax, rsi
    rax = v3350;

    // 0x140fd5cde: mov rdi, rax
    rdi = v3379;

    // 0x140fd5ce7: imul r9, r14
    r9 = v3333;

    // 0x140fd5cef: add rdi, r8
    rdi = v3371;

    // 0x140fd5d1f: mov rdx, rdi
    rdx = v3411;

    // 0x140fd5d26: mov r11, rdi
    r11 = v3411;

    // 0x140fd5d6b: mov r8, rdi
    r8 = v3411;

    // 0x140fd5db4: mov rax, qword ptr [rbp - 0x48]
    rax = v3000;

    // 0x140fd5db8: mov r9, qword ptr [rax]
    r9 = v2710;

    // 0x140fd5dbf: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x140fd5dc7: mov r9, qword ptr [rax + 0x30]
    r9 = v2050;

    // 0x140fd5dd6: mov r9, qword ptr [rax + 0xe8]
    r9 = v2051;

    // 0x140fd5de4: mov r9, qword ptr [rax + 0x100]
    r9 = v2055;

    // 0x140fd5df2: mov r9, qword ptr [rax + 0x150]
    r9 = v2403;

    // 0x140fd5dfd: mov r9, qword ptr [rax + 0x158]
    r9 = v2059;

    // 0x140fd5e08: mov r9, qword ptr [rax + 0x198]
    r9 = v2729;

    // 0x140fd5e1d: mov r9, qword ptr [rbp - 0x20]
    r9 = v2951;

    // 0x140fd5e3a: mov r9, qword ptr [rbp - 0x50]
    r9 = v3087;

    // 0x140fd5e3e: add r9, qword ptr [rax + r12]
    r9 = v3874;

    // 0x140fd5e95: imul rcx, qword ptr [rbp - 8]
    rcx = v3993;

    // 0x140fd5eb5: mov rsi, r14
    rsi = v3786;

    // 0x140fd5ebf: mov rcx, rsi
    rcx = v4047;

    // 0x140fd5ec6: mov rdx, rsi
    rdx = v4047;

    // 0x140fd5eda: mov r8, r14
    r8 = v3786;

    // 0x140fd5ee4: mov rcx, r8
    rcx = v4087;

    // 0x140fd5eeb: mov r9, r8
    r9 = v4087;

    // 0x140fd5f1d: mov rdi, r14
    rdi = v3786;

    // 0x140fd5f27: mov rcx, rdi
    rcx = v4166;

    // 0x140fd5f2e: mov r8, rdi
    r8 = v4166;

    // 0x140fd5f59: mov r8, r14
    r8 = v3786;

    // 0x140fd5f6a: mov rcx, r8
    rcx = v4244;

    // 0x140fd5f71: mov r9, r8
    r9 = v4244;

    // 0x140fd5fa5: mov r8, r14
    r8 = v3786;

    // 0x140fd5faf: mov rcx, r8
    rcx = v4327;

    // 0x140fd5fb6: mov r9, r8
    r9 = v4327;

    // 0x140fd5fe1: mov r14, rcx
    r14 = v4388;

    // 0x140fd5ff5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3335;

    // 0x140fd5ff9: mov r8, rdx
    r8 = v4410;

    // 0x140fd5ffc: xor r8, rdi
    r8 = v4408;

    // 0x140fd6003: mov rcx, r8
    rcx = v4421;

    // 0x140fd600a: mov rsi, r8
    rsi = v4421;

    // 0x140fd601e: mov r10, rdx
    r10 = v4410;

    // 0x140fd6021: mov r15, rdx
    r15 = v4410;

    // 0x140fd6024: xor r10, r9
    r10 = v4450;

    // 0x140fd602b: mov rcx, r10
    rcx = v4463;

    // 0x140fd6032: mov rdx, r10
    rdx = v4463;

    // 0x140fd6064: mov r10, r15
    r10 = v4454;

    // 0x140fd6067: mov rdi, r15
    rdi = v4454;

    // 0x140fd606a: xor rdi, rsi
    rdi = v4530;

    // 0x140fd6071: mov rcx, rdi
    rcx = v4543;

    // 0x140fd6078: mov r9, rdi
    r9 = v4543;

    // 0x140fd609d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x140fd60a4: mov r15, qword ptr [rbp - 0x28]
    r15 = v2892;

    // 0x140fd60b9: sub rdi, rax
    rdi = v4627;

    // 0x140fd60bc: imul rdi, rsi
    rdi = v4629;

    // 0x140fd60d1: mov r9, r10
    r9 = v4532;

    // 0x140fd60d4: mov r12, r10
    r12 = v4532;

    // 0x140fd60d7: xor r9, r8
    r9 = v4650;

    // 0x140fd60de: mov rcx, r9
    rcx = v4663;

    // 0x140fd60e5: mov r10, r9
    r10 = v4663;

    // 0x140fd610f: mov r10, rsi
    r10 = v4734;

    // 0x140fd611c: mov r9, r12
    r9 = v4654;

    // 0x140fd611f: xor r9, rsi
    r9 = v4738;

    // 0x140fd6126: mov rcx, r9
    rcx = v4749;

    // 0x140fd612d: mov r8, r9
    r8 = v4749;

    // 0x140fd6153: add rdi, rax
    rdi = v4637;

    // 0x140fd6156: mov rax, r8
    rax = v4809;

    // 0x140fd616d: add r11, rdi
    r11 = v4827;

    // 0x140fd617a: mov rax, qword ptr [rbp - 0x10]
    rax = v3760;

    // 0x140fd617e: mov r9, rax
    r9 = v4869;

    // 0x140fd6181: xor r9, rdx
    r9 = t4;

    // 0x140fd6184: imul r9, rdx
    r9 = t5;

    // 0x140fd6188: mov rcx, r9
    rcx = v4880;

    // 0x140fd618b: shr rcx, 0x3c
    rcx = t6;

    // 0x140fd618f: mov rdi, r9
    rdi = v4880;

    // 0x140fd6192: shr rdi, 0x20
    rdi = t7;

    // 0x140fd6196: shr rdi, cl
    rdi = t8;

    // 0x140fd61a3: mov r15, rax
    r15 = v4869;

    // 0x140fd61a6: mov rsi, rax
    rsi = v4869;

    // 0x140fd61a9: xor r15, r10
    r15 = t9;

    // 0x140fd61ac: imul r15, r10
    r15 = t10;

    // 0x140fd61b0: mov rcx, r15
    rcx = v4922;

    // 0x140fd61b3: shr rcx, 0x3c
    rcx = t11;

    // 0x140fd61b7: mov rax, r15
    rax = v4922;

    // 0x140fd61ba: shr rax, 0x20
    rax = t12;

    // 0x140fd61be: shr rax, cl
    rax = t13;

    // 0x140fd61c1: xor rdi, r9
    rdi = t14;

    // 0x140fd61c4: imul rdi, rdx
    rdi = t15;

    // 0x140fd61c8: xor rax, r15
    rax = t16;

    // 0x140fd61cb: imul rax, r10
    rax = t17;

    // 0x140fd61cf: xor rdi, rax
    rdi = t18;

    // 0x140fd61dc: xor rdx, rdi
    rdx = t19;

    // 0x140fd61e9: mov r9, rsi
    r9 = v4913;

    // 0x140fd61ec: xor r9, rdi
    r9 = t20;

    // 0x140fd61ef: imul r9, rdi
    r9 = t21;

    // 0x140fd61f3: mov rcx, r9
    rcx = v5000;

    // 0x140fd61f6: shr rcx, 0x3c
    rcx = t22;

    // 0x140fd61fa: mov r10, r9
    r10 = v5000;

    // 0x140fd61fd: shr r10, 0x20
    r10 = t23;

    // 0x140fd6201: shr r10, cl
    r10 = t24;

    // 0x140fd6204: xor r10, r9
    r10 = t25;

    // 0x140fd6207: imul r10, rdi
    r10 = t26;

    // 0x140fd620b: xor r10, rax
    r10 = t27;

    // 0x140fd6218: xor rdi, r10
    rdi = t28;

    // 0x140fd6225: mov r10, rsi
    r10 = v4913;

    // 0x140fd6228: xor r10, r9
    r10 = t29;

    // 0x140fd622b: imul r10, r9
    r10 = t30;

    // 0x140fd622f: mov rcx, r10
    rcx = v5067;

    // 0x140fd6232: shr rcx, 0x3c
    rcx = t31;

    // 0x140fd6236: mov r15, r10
    r15 = v5067;

    // 0x140fd6239: shr r15, 0x20
    r15 = t32;

    // 0x140fd623d: shr r15, cl
    r15 = t33;

    // 0x140fd6240: or rdi, rdx
    rdi = t34;

    // 0x140fd6243: xor r15, r10
    r15 = t35;

    // 0x140fd6246: imul r15, r9
    r15 = t36;

    // 0x140fd624a: xor r15, rax
    r15 = t37;

    // 0x140fd6257: xor rcx, r15
    rcx = t38;

    // 0x140fd625a: mov r9, r14
    r9 = v4603;

    // 0x140fd6260: mov r8, qword ptr [rbp - 0x30]
    r8 = v2869;

    // 0x140fd627b: imul r10, rdx
    r10 = v5145;

    // 0x140fd627f: or rcx, rdi
    rcx = t39;

    // 0x140fd6287: sete bl
    rbx = t40;

    // 0x140fd628a: and ebx, r8d
    rbx = t41;

    // 0x140fd629b: mov rdi, rsi
    rdi = v4913;

    // 0x140fd629e: xor rdi, rdx
    rdi = t42;

    // 0x140fd62a1: imul rdi, rdx
    rdi = t43;

    // 0x140fd62a5: mov rcx, rdi
    rcx = v5211;

    // 0x140fd62a8: shr rcx, 0x3c
    rcx = t44;

    // 0x140fd62ac: mov r8, rdi
    r8 = v5211;

    // 0x140fd62af: shr r8, 0x20
    r8 = t45;

    // 0x140fd62b3: shr r8, cl
    r8 = t46;

    // 0x140fd62b6: xor r8, rdi
    r8 = t47;

    // 0x140fd62b9: imul r8, rdx
    r8 = t48;

    // 0x140fd62bd: xor r8, rax
    r8 = t49;

    // 0x140fd62c7: mov rax, r8
    rax = v5251;

    // 0x140fd62ca: sub rax, r11
    rax = t50;

    // 0x140fd62cd: sub rax, r10
    rax = t51;

    // 0x140fd62da: add r15, rax
    r15 = t52;

    // 0x140fd62e7: mov r8, qword ptr [rbp - 0x60]
    r8 = v3814;

    // 0x140fd62eb: mov rdx, r8
    rdx = v5299;

    // 0x140fd62ee: xor rdx, rax
    rdx = t53;

    // 0x140fd62f1: imul rdx, rax
    rdx = t54;

    // 0x140fd62f5: mov rcx, rdx
    rcx = v5310;

    // 0x140fd62f8: shr rcx, 0x3c
    rcx = t55;

    // 0x140fd62fc: mov rdi, rdx
    rdi = v5310;

    // 0x140fd62ff: shr rdi, 0x20
    rdi = t56;

    // 0x140fd6303: shr rdi, cl
    rdi = t57;

    // 0x140fd6310: mov r14, r8
    r14 = v5299;

    // 0x140fd6313: xor r14, r12
    r14 = t58;

    // 0x140fd6316: imul r14, r12
    r14 = t59;

    // 0x140fd631a: mov rcx, r14
    rcx = v5350;

    // 0x140fd631d: shr rcx, 0x3c
    rcx = t60;

    // 0x140fd6321: mov r13, r14
    r13 = v5350;

    // 0x140fd6324: shr r13, 0x20
    r13 = t61;

    // 0x140fd6328: shr r13, cl
    r13 = t62;

    // 0x140fd632b: xor rdi, rdx
    rdi = t63;

    // 0x140fd632e: imul rdi, rax
    rdi = t64;

    // 0x140fd6332: xor r13, r14
    r13 = t65;

    // 0x140fd6335: imul r13, r12
    r13 = t66;

    // 0x140fd6339: xor r13, rdi
    r13 = t67;

    // 0x140fd6346: xor r12, r13
    r12 = t68;

    // 0x140fd6353: mov r13, r8
    r13 = v5299;

    // 0x140fd6356: mov rdx, r8
    rdx = v5299;

    // 0x140fd6359: xor rdx, rax
    rdx = t69;

    // 0x140fd635c: imul rdx, rax
    rdx = t70;

    // 0x140fd6360: mov rcx, rdx
    rcx = v5430;

    // 0x140fd6363: shr rcx, 0x3c
    rcx = t71;

    // 0x140fd6367: mov r14, rdx
    r14 = v5430;

    // 0x140fd636a: shr r14, 0x20
    r14 = t72;

    // 0x140fd636e: shr r14, cl
    r14 = t73;

    // 0x140fd6371: xor r14, rdx
    r14 = t74;

    // 0x140fd6374: imul r14, rax
    r14 = t75;

    // 0x140fd6378: xor r14, rdi
    r14 = t76;

    // 0x140fd6385: xor rcx, r14
    rcx = t77;

    // 0x140fd6388: imul r15, rbx
    r15 = t78;

    // 0x140fd638f: mov rax, qword ptr [rbp - 8]
    rax = v3208;

    // 0x140fd6396: lea r8, [r10 + r15]
    r8 = t79;

    // 0x140fd639a: add r8, r11
    r8 = t80;

    // 0x140fd63a7: sub rdx, r8
    rdx = t81;

    // 0x140fd63b2: imul rdx, rsi
    rdx = v5513;

    // 0x140fd63b6: or rcx, r12
    rcx = t82;

    // 0x140fd63b9: sete r12b
    r12 = t83;

    // 0x140fd63bd: and r12b, al
    r12 = t84;

    // 0x140fd63ca: mov rbx, r13
    rbx = v5419;

    // 0x140fd63cd: mov r9, r13
    r9 = v5419;

    // 0x140fd63d0: xor rbx, r14
    rbx = t85;

    // 0x140fd63d3: imul rbx, r14
    rbx = t86;

    // 0x140fd63d7: mov rcx, rbx
    rcx = v5567;

    // 0x140fd63da: shr rcx, 0x3c
    rcx = t87;

    // 0x140fd63de: mov r13, rbx
    r13 = v5567;

    // 0x140fd63e1: shr r13, 0x20
    r13 = t88;

    // 0x140fd63e5: shr r13, cl
    r13 = t89;

    // 0x140fd63e8: xor r13, rbx
    r13 = t90;

    // 0x140fd63eb: imul r13, r14
    r13 = t91;

    // 0x140fd63ef: xor r13, rdi
    r13 = t92;

    // 0x140fd6401: sete al
    rax = t93;

    // 0x140fd6404: mov r14, rax
    r14 = v5631;

    // 0x140fd6411: mov rax, r9
    rax = v5558;

    // 0x140fd6414: xor rax, rbx
    rax = t94;

    // 0x140fd6417: imul rax, rbx
    rax = t95;

    // 0x140fd641b: mov rcx, rax
    rcx = v5646;

    // 0x140fd641e: shr rcx, 0x3c
    rcx = t96;

    // 0x140fd6422: mov r13, rax
    r13 = v5646;

    // 0x140fd6425: shr r13, 0x20
    r13 = t97;

    // 0x140fd6429: shr r13, cl
    r13 = t98;

    // 0x140fd642c: movzx ecx, r12b
    rcx = t99;

    // 0x140fd6430: and r14d, ecx
    r14 = t100;

    // 0x140fd6433: xor r13, rax
    r13 = t101;

    // 0x140fd6436: imul r13, rbx
    r13 = t102;

    // 0x140fd643a: xor r13, rdi
    r13 = t103;

    // 0x140fd643d: sub r13, r11
    r13 = t104;

    // 0x140fd6440: sub r13, r10
    r13 = t105;

    // 0x140fd6443: sub r13, r15
    r13 = t106;

    // 0x140fd6446: sub r13, rdx
    r13 = t107;

    // 0x140fd6453: add rax, r13
    rax = t108;

    // 0x140fd6456: add r8, qword ptr [rbp - 0x78]
    r8 = t109;

    // 0x140fd645a: add r8, rdx
    r8 = t110;

    // 0x140fd645d: imul rax, r14
    rax = t111;

    // 0x140fd6461: mov r12, r14
    r12 = v5680;

    // 0x140fd646b: add r8, rax
    r8 = t112;

    // 0x140fd6478: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140fd6487: mov r11, qword ptr [rbp - 0x98]
    r11 = v3857;

    // 0x140fd648e: mov rsi, r11
    rsi = v5816;

    // 0x140fd64a1: add rsi, rax
    rsi = v5829;

    // 0x140fd64a4: mov r15, qword ptr [rbp - 0x18]
    r15 = v4609;

    // 0x140fd64a8: imul rsi, r15
    rsi = v5837;

    // 0x140fd64ac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3760;

    // 0x140fd64b0: add rcx, rax
    rcx = t113;

    // 0x140fd64b3: sub rcx, rsi
    rcx = t114;

    // 0x140fd64b6: add rax, qword ptr [rbp - 0x40]
    rax = t115;

    // 0x140fd64ba: sub rax, rsi
    rax = t116;

    // 0x140fd64c0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5182;

    // 0x140fd64c4: mov rdx, rbx
    rdx = v5893;

    // 0x140fd64c7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5153;

    // 0x140fd64cb: or rdx, rdi
    rdx = t117;

    // 0x140fd64d2: mov r10, qword ptr [rbp - 0x58]
    r10 = v4780;

    // 0x140fd64d6: or rdx, r10
    rdx = v5899;

    // 0x140fd64e0: imul rcx, rdx
    rcx = t118;

    // 0x140fd64e4: sub rax, rcx
    rax = t119;

    // 0x140fd64e7: add rsi, rcx
    rsi = t120;

    // 0x140fd64f4: add rcx, rsi
    rcx = t121;

    // 0x140fd64f7: mov rdx, r14
    rdx = v5680;

    // 0x140fd64fa: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5521;

    // 0x140fd64fe: or rdx, rsi
    rdx = t122;

    // 0x140fd6505: imul rax, rdx
    rax = t123;

    // 0x140fd6509: add rcx, rax
    rcx = t124;

    // 0x140fd6516: add rax, r8
    rax = t125;

    // 0x140fd6519: add rax, 0x50f65
    rax = t126;

    // 0x140fd6526: mov r14, qword ptr [rbp - 0x48]
    r14 = v3000;

    // 0x140fd6531: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3801;

    // 0x140fd6538: sub r9, rcx
    r9 = t127;

    // 0x140fd653b: imul r9, r15
    r9 = v6056;

    // 0x140fd653f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3773;

    // 0x140fd6546: sub rdx, rcx
    rdx = t128;

    // 0x140fd6549: add rcx, r9
    rcx = t129;

    // 0x140fd654c: sub rdx, r9
    rdx = t130;

    // 0x140fd654f: mov r9, rdi
    r9 = v5897;

    // 0x140fd6555: or r9, rbx
    r9 = t131;

    // 0x140fd6558: or r9, r12
    r9 = t132;

    // 0x140fd655b: mov rax, r9
    rax = v6110;

    // 0x140fd655e: or rax, r10
    rax = v6117;

    // 0x140fd6561: imul rax, rdx
    rax = t133;

    // 0x140fd6565: add rax, rcx
    rax = t134;

    // 0x140fd656c: mov r15, r14
    r15 = v6030;

    // 0x140fd656f: mov rax, r11
    rax = v5816;

    // 0x140fd6572: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3786;

    // 0x140fd6579: or rax, r14
    rax = v6153;

    // 0x140fd657c: lea rsi, [r11 + r14]
    rsi = v6153;

    // 0x140fd6580: mov r8, rsi
    r8 = v6162;

    // 0x140fd6590: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3788;

    // 0x140fd6597: imul rax, rdi
    rax = t135;

    // 0x140fd65a5: mov rdx, rdi
    rdx = v6176;

    // 0x140fd65a8: imul rdx, rcx
    rdx = t136;

    // 0x140fd65b6: mov r12, r11
    r12 = v5816;

    // 0x140fd65e0: or r11, rsi
    r11 = v6247;

    // 0x140fd65f1: lea r8, [r11 + rdx]
    r8 = v6186;

    // 0x140fd65f5: add rsi, rdx
    rsi = v6186;

    // 0x140fd65fb: imul rcx, rdi
    rcx = t137;

    // 0x140fd65ff: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4609;

    // 0x140fd6603: imul r8, rbx
    r8 = v6290;

    // 0x140fd6607: add rax, r8
    rax = t138;

    // 0x140fd660a: sub rsi, r8
    rsi = t139;

    // 0x140fd660d: sub rcx, r8
    rcx = t140;

    // 0x140fd6614: add rax, rsi
    rax = v6317;

    // 0x140fd6617: sub rcx, rsi
    rcx = v6333;

    // 0x140fd661a: imul rcx, r9
    rcx = t141;

    // 0x140fd661e: add rcx, rax
    rcx = t142;

    // 0x140fd6636: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3335;

    // 0x140fd663e: mov rdx, rbx
    rdx = v6311;

    // 0x140fd664f: mov rcx, rdx
    rcx = v6396;

    // 0x140fd6656: add rcx, r8
    rcx = v6390;

    // 0x140fd666b: add rsi, rdx
    rsi = v6416;

    // 0x140fd6672: add rcx, rsi
    rcx = v6434;

    // 0x140fd6675: sub rdx, rsi
    rdx = v6416;

    // 0x140fd6678: mov rsi, rdi
    rsi = v6388;

    // 0x140fd6686: add rsi, rdx
    rsi = v6446;

    // 0x140fd6689: add rax, rdx
    rax = v6446;

    // 0x140fd6691: add rcx, rsi
    rcx = v6487;

    // 0x140fd6694: sub rax, rsi
    rax = v6479;

    // 0x140fd6697: add rax, qword ptr [rbp - 0xe0]
    rax = v3949;

    // 0x140fd669e: imul rax, qword ptr [rbp - 8]
    rax = t143;

    // 0x140fd66a3: add rax, rcx
    rax = v6515;

    // 0x140fd66b7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3827;

    // 0x140fd66bb: imul r11, rdx
    r11 = t144;

    // 0x140fd66bf: mov rax, qword ptr [rbp - 0x70]
    rax = v3840;

    // 0x140fd66c3: lea rdi, [rax + r11]
    rdi = t145;

    // 0x140fd66c7: imul rdi, rbx
    rdi = v6548;

    // 0x140fd66cb: mov r15, qword ptr [rbp - 0x50]
    r15 = v3876;

    // 0x140fd66cf: imul r15, rbx
    r15 = v6554;

    // 0x140fd66dd: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4388;

    // 0x140fd66f2: add r10, rsi
    r10 = v6568;

    // 0x140fd66f5: imul r10, rbx
    r10 = v6570;

    // 0x140fd66f9: mov rcx, rbx
    rcx = v6311;

    // 0x140fd670a: mov rax, qword ptr [rbp - 0x60]
    rax = v3814;

    // 0x140fd670e: imul r12, rax
    r12 = t146;

    // 0x140fd6712: imul rcx, rax
    rcx = v6588;

    // 0x140fd6720: mov r8, rcx
    r8 = v6594;

    // 0x140fd6723: imul r8, r13
    r8 = t147;

    // 0x140fd6727: add r8, r12
    r8 = t148;

    // 0x140fd672a: imul rcx, rbx
    rcx = t149;

    // 0x140fd6738: imul rbx, rax
    rbx = t150;

    // 0x140fd673c: imul rax, r13
    rax = t151;

    // 0x140fd6740: add rbx, rcx
    rbx = t152;

    // 0x140fd6743: add rax, rcx
    rax = t153;

    // 0x140fd6746: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4780;

    // 0x140fd674e: add r8, rbx
    r8 = v6606;

    // 0x140fd6751: sub rax, rbx
    rax = v6636;

    // 0x140fd6754: imul rax, r9
    rax = t154;

    // 0x140fd6758: add rax, r8
    rax = t155;

    // 0x140fd675b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3000;

    // 0x140fd6776: add rax, r11
    rax = t156;

    // 0x140fd6783: mov r11, qword ptr [rbp - 0x40]
    r11 = v3827;

    // 0x140fd6787: imul r8, r11
    r8 = t157;

    // 0x140fd678e: imul rdx, r11
    rdx = t158;

    // 0x140fd6792: add r8, rdi
    r8 = t159;

    // 0x140fd6795: sub rax, rdi
    rax = t160;

    // 0x140fd6798: sub rdx, rdi
    rdx = t161;

    // 0x140fd679f: add r8, rax
    r8 = v6724;

    // 0x140fd67a2: sub rdx, rax
    rdx = v6740;

    // 0x140fd67a5: imul rdx, r9
    rdx = t162;

    // 0x140fd67a9: add rdx, r8
    rdx = t163;

    // 0x140fd67b4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3168;

    // 0x140fd67bb: sub rdx, r15
    rdx = t164;

    // 0x140fd67be: imul rdx, qword ptr [rbp - 0x88]
    rdx = t165;

    // 0x140fd67d0: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x140fd67d7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2979;

    // 0x140fd67e4: sub rax, rdx
    rax = t166;

    // 0x140fd67e7: mov r9, rdx
    r9 = v6801;

    // 0x140fd67f4: add rdx, rax
    rdx = t167;

    // 0x140fd67f7: imul rdx, qword ptr [rbp - 8]
    rdx = t168;

    // 0x140fd67ff: add r15, r9
    r15 = t169;

    // 0x140fd680c: add rax, r15
    rax = t170;

    // 0x140fd680f: add rax, rdx
    rax = t171;

    // 0x140fd6834: mov r11, qword ptr [rbp - 0x10]
    r11 = v5899;

    // 0x140fd6838: imul rdx, r11
    rdx = t172;

    // 0x140fd6846: add rax, rdx
    rax = t173;

    // 0x140fd685f: mov rax, qword ptr [rbp - 0x80]
    rax = v2805;

    // 0x140fd6863: add rdx, rax
    rdx = v6955;

    // 0x140fd6866: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4809;

    // 0x140fd687d: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6977;

    // 0x140fd6882: add rax, qword ptr [rbp - 0xb0]
    rax = t174;

    // 0x140fd6889: sub rax, rdi
    rax = t175;

    // 0x140fd6896: add r8, rax
    r8 = t176;

    // 0x140fd6899: imul r8, qword ptr [rbp - 0x28]
    r8 = t177;

    // 0x140fd689e: mov rax, r9
    rax = v6965;

    // 0x140fd68a8: mov rdi, rax
    rdi = v7029;

    // 0x140fd68b8: add rax, r8
    rax = t178;

    // 0x140fd68d7: sub rsi, rax
    rsi = v7068;

    // 0x140fd68da: mov rcx, rax
    rcx = v7086;

    // 0x140fd68ea: imul rax, r11
    rax = t179;

    // 0x140fd68ee: sub rsi, rax
    rsi = t180;

    // 0x140fd68fb: add rdi, rsi
    rdi = t181;

    // 0x140fd68fe: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7124;

    // 0x140fd6903: sub rsi, rdi
    rsi = t182;

    // 0x140fd6910: add r8, rsi
    r8 = t183;

    // 0x140fd6913: imul r8, qword ptr [rbp - 0x90]
    r8 = t184;

    // 0x140fd691e: add rdx, rcx
    rdx = v7158;

    // 0x140fd6921: add rdx, rax
    rdx = t185;

    // 0x140fd6924: add rdx, rdi
    rdx = t186;

    // 0x140fd6927: add rdx, r8
    rdx = t187;

    // 0x140fd6934: add rax, rdx
    rax = t188;

    // 0x140fd6937: add rax, qword ptr [rbp - 0xa0]
    rax = t189;

    // 0x140fd6945: pop rbp
    rbp = v2057;

    // 0x1403bcf85: mov rsp, r12
    rsp = v6678;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5993;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6130;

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
    r9 = v6365;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6519;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v6670;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6772;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6884;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bcf95: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140394bd1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142223179: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142223187: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14222319c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fd5ac5: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd5b19: cmp r10, rax
    *(bytes<0>*)<sym> = 0x43753df7eee54b3e;

    // 0x140fd5b38: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x898a955d9c80bc18;

    // 0x140fd5b4c: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x898a955d9c80bc17;

    // 0x140fd5b58: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2869;

    // 0x140fd5b63: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x140fd5b6d: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x140fd5b84: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x36;
    *(uint8_t*)0x7fff001fed46 = 0x39;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0xf8;
    *(uint8_t*)0x7fff001fed43 = 0x8c;
    *(uint8_t*)0x7fff001fed42 = 0x3d;
    *(uint8_t*)0x7fff001fed41 = 0x50;
    *(uint64_t*)0x7fff001fed40 = v2979;

    // 0x140fd5bec: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3087;

    // 0x140fd5bf0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x140fd5c0e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v3000;

    // 0x140fd5c1c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t274;
    *(uint8_t*)0x7fff001fed4e = t275;
    *(uint8_t*)0x7fff001fed4d = t276;
    *(uint8_t*)0x7fff001fed4c = t277;
    *(uint8_t*)0x7fff001fed4b = t278;
    *(uint8_t*)0x7fff001fed4a = t279;
    *(uint8_t*)0x7fff001fed49 = t280;
    *(uint64_t*)0x7fff001fed48 = v3168;

    // 0x140fd5c33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7cb351eba0a4be4;

    // 0x140fd5c3d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3208;

    // 0x140fd5c78: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xe3;
    *(uint8_t*)0x7fff001fedfe = 0xc5;
    *(uint8_t*)0x7fff001fedfd = 0xee;
    *(uint8_t*)0x7fff001fedfc = 0x2d;
    *(uint8_t*)0x7fff001fedfb = 0x90;
    *(uint8_t*)0x7fff001fedfa = 0x3a;
    *(uint8_t*)0x7fff001fedf9 = 0xc0;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140fd5ca6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3335;

    // 0x140fd5ceb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3396;

    // 0x140fd5d36: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5d40: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5d81: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5d93: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5da2: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5db1: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd5dbb: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x48;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0xa0;
    *(uint8_t*)0x7fff001fedbc = 0x20;
    *(uint8_t*)0x7fff001fedbb = 0x49;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0xaa;
    *(uint64_t*)0x7fff001fedb8 = v3747;

    // 0x140fd5dc3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
    *(uint64_t*)0x7fff001fee20 = v3760;

    // 0x140fd5dcb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t288;
    *(uint8_t*)0x7fff001fed76 = t289;
    *(uint8_t*)0x7fff001fed75 = t290;
    *(uint8_t*)0x7fff001fed74 = t291;
    *(uint8_t*)0x7fff001fed73 = t292;
    *(uint8_t*)0x7fff001fed72 = t293;
    *(uint8_t*)0x7fff001fed71 = t294;
    *(uint64_t*)0x7fff001fed70 = v3773;

    // 0x140fd5ddd: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t295;
    *(uint8_t*)0x7fff001fed66 = t296;
    *(uint8_t*)0x7fff001fed65 = t297;
    *(uint8_t*)0x7fff001fed64 = t298;
    *(uint8_t*)0x7fff001fed63 = t299;
    *(uint8_t*)0x7fff001fed62 = t300;
    *(uint8_t*)0x7fff001fed61 = t301;
    *(uint64_t*)0x7fff001fed60 = v3788;

    // 0x140fd5deb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t302;
    *(uint8_t*)0x7fff001fed7e = t303;
    *(uint8_t*)0x7fff001fed7d = t304;
    *(uint8_t*)0x7fff001fed7c = t305;
    *(uint8_t*)0x7fff001fed7b = t306;
    *(uint8_t*)0x7fff001fed7a = t307;
    *(uint8_t*)0x7fff001fed79 = t308;
    *(uint64_t*)0x7fff001fed78 = v3801;

    // 0x140fd5df9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v3814;

    // 0x140fd5e04: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t316;
    *(uint8_t*)0x7fff001fedf6 = t317;
    *(uint8_t*)0x7fff001fedf5 = t318;
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint8_t*)0x7fff001fedf3 = t320;
    *(uint8_t*)0x7fff001fedf2 = t321;
    *(uint8_t*)0x7fff001fedf1 = t322;
    *(uint64_t*)0x7fff001fedf0 = v3827;

    // 0x140fd5e0f: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x75;
    *(uint8_t*)0x7fff001fedc6 = 0x63;
    *(uint8_t*)0x7fff001fedc5 = 0x22;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint8_t*)0x7fff001fedc3 = 0x69;
    *(uint8_t*)0x7fff001fedc2 = 0x28;
    *(uint8_t*)0x7fff001fedc1 = 0xa;
    *(uint64_t*)0x7fff001fedc0 = v3840;

    // 0x140fd5e25: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3857;

    // 0x140fd5e42: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x4d;
    *(uint8_t*)0x7fff001fede6 = 0xc8;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0xa0;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0x32;
    *(uint8_t*)0x7fff001fede1 = 0x1f;
    *(uint64_t*)0x7fff001fede0 = v3876;

    // 0x140fd5e69: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x62;
    *(uint8_t*)0x7fff001fed56 = 0xce;
    *(uint8_t*)0x7fff001fed55 = 0x35;
    *(uint8_t*)0x7fff001fed54 = 0x7;
    *(uint8_t*)0x7fff001fed53 = 0xb4;
    *(uint8_t*)0x7fff001fed52 = 0x9b;
    *(uint8_t*)0x7fff001fed51 = 0x8d;
    *(uint64_t*)0x7fff001fed50 = v3949;

    // 0x140fd5ea7: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x62;
    *(uint8_t*)0x7fff001ff00e = 0xce;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x7;
    *(uint8_t*)0x7fff001ff00b = 0xb4;
    *(uint8_t*)0x7fff001ff00a = 0x9b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v4015;

    // 0x140fd5f5c: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3786;

    // 0x140fd5fd4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2728e1d0100fbdc6;

    // 0x140fd5fe4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4388;

    // 0x140fd60ab: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4609;

    // 0x140fd6108: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x79b4e28cee6f00a9;

    // 0x140fd613e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4780;

    // 0x140fd614c: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xfd;
    *(uint8_t*)0x7fff001fed5e = 0xfc;
    *(uint8_t*)0x7fff001fed5d = 0xd0;
    *(uint8_t*)0x7fff001fed5c = 0xd2;
    *(uint8_t*)0x7fff001fed5b = 0xa5;
    *(uint8_t*)0x7fff001fed5a = 0xd8;
    *(uint8_t*)0x7fff001fed59 = 0xdd;
    *(uint64_t*)0x7fff001fed58 = v4809;

    // 0x140fd6277: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x140fd628a: and ebx, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x140fd628d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t324;
    *(uint8_t*)0x7fff001fee0e = t325;
    *(uint8_t*)0x7fff001fee0d = t326;
    *(uint8_t*)0x7fff001fee0c = t327;
    *(uint8_t*)0x7fff001fee0b = t328;
    *(uint8_t*)0x7fff001fee0a = t329;
    *(uint8_t*)0x7fff001fee09 = t330;
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x140fd62c0: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t331;
    *(uint8_t*)0x7fff001fed86 = t332;
    *(uint8_t*)0x7fff001fed85 = t333;
    *(uint8_t*)0x7fff001fed84 = t334;
    *(uint8_t*)0x7fff001fed83 = t335;
    *(uint8_t*)0x7fff001fed82 = t336;
    *(uint8_t*)0x7fff001fed81 = t337;
    *(uint64_t*)0x7fff001fed80 = v5251;

    // 0x140fd63ae: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5521;

    // 0x140fd63fe: cmp r13, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x140fd642c: movzx ecx, r12b
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x140fd6430: and r14d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x140fd6464: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t342;
    *(uint8_t*)0x7fff001feda6 = t343;
    *(uint8_t*)0x7fff001feda5 = t344;
    *(uint8_t*)0x7fff001feda4 = t345;
    *(uint8_t*)0x7fff001feda3 = t346;
    *(uint8_t*)0x7fff001feda2 = t347;
    *(uint8_t*)0x7fff001feda1 = t348;
    *(uint64_t*)0x7fff001feda0 = v5680;

    // 0x140fd64ce: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v5899;

    // 0x140fd64d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t356;
    *(uint8_t*)0x7fff001fedae = t357;
    *(uint8_t*)0x7fff001fedad = t358;
    *(uint8_t*)0x7fff001fedac = t359;
    *(uint8_t*)0x7fff001fedab = t360;
    *(uint8_t*)0x7fff001fedaa = t361;
    *(uint8_t*)0x7fff001feda9 = t362;
    *(uint64_t*)0x7fff001feda8 = v5919;

    // 0x140fd6501: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t363;
    *(uint8_t*)0x7fff001fee2e = t364;
    *(uint8_t*)0x7fff001fee2d = t365;
    *(uint8_t*)0x7fff001fee2c = t366;
    *(uint8_t*)0x7fff001fee2b = t367;
    *(uint8_t*)0x7fff001fee2a = t368;
    *(uint8_t*)0x7fff001fee29 = t369;
    *(uint64_t*)0x7fff001fee28 = v5971;

    // 0x140fd651f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v6011;

    // 0x140fd652a: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t370;
    *(uint8_t*)0x7fff001fee46 = t371;
    *(uint8_t*)0x7fff001fee45 = t372;
    *(uint8_t*)0x7fff001fee44 = t373;
    *(uint8_t*)0x7fff001fee43 = t374;
    *(uint8_t*)0x7fff001fee42 = t375;
    *(uint8_t*)0x7fff001fee41 = t376;
    *(uint64_t*)0x7fff001fee40 = v6011;

    // 0x140fd652d: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v5993;

    // 0x140fd6568: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
    *(uint64_t*)0x7fff001fee70 = v6130;

    // 0x140fd65cd: cmp r8, r12
    *(bytes<0>*)<sym> = v6201;

    // 0x140fd65d6: cmp r8, rsi
    *(bytes<0>*)<sym> = v6201;

    // 0x140fd6621: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v6365;

    // 0x140fd66a6: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t398;
    *(uint8_t*)0x7fff001fef36 = t399;
    *(uint8_t*)0x7fff001fef35 = t400;
    *(uint8_t*)0x7fff001fef34 = t401;
    *(uint8_t*)0x7fff001fef33 = t402;
    *(uint8_t*)0x7fff001fef32 = t403;
    *(uint8_t*)0x7fff001fef31 = t404;
    *(uint64_t*)0x7fff001fef30 = v6519;

    // 0x140fd675f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v6670;

    // 0x140fd67ac: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v6772;

    // 0x140fd6812: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v6884;

    // 0x140fd6849: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v6930;

    // 0x140fd68bb: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t433;
    *(uint8_t*)0x7fff001fefe6 = t434;
    *(uint8_t*)0x7fff001fefe5 = t435;
    *(uint8_t*)0x7fff001fefe4 = t436;
    *(uint8_t*)0x7fff001fefe3 = t437;
    *(uint8_t*)0x7fff001fefe2 = t438;
    *(uint8_t*)0x7fff001fefe1 = t439;
    *(uint64_t*)0x7fff001fefe0 = v7049;

    // 0x1403bcf88: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x1403bcf8d;

    // 0x1403bcf95: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x1403bcf99;

    // 0x62ce3507b49b8d68: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t440;
    *(uint8_t*)0x62ce3507b49b8d68 = t440;

    // 0x62ce3507b49b8d6a: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t441;
    *(uint8_t*)0x62ce3507b49b8d68 = t441;

    // 0x62ce3507b49b8d6c: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t442;
    *(uint8_t*)0x62ce3507b49b8d68 = t442;

    // 0x62ce3507b49b8d6e: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t443;
    *(uint8_t*)0x62ce3507b49b8d68 = t443;

    // 0x62ce3507b49b8d70: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t444;
    *(uint8_t*)0x62ce3507b49b8d68 = t444;

    // 0x62ce3507b49b8d72: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t445;
    *(uint8_t*)0x62ce3507b49b8d68 = t445;

    // 0x62ce3507b49b8d74: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t446;
    *(uint8_t*)0x62ce3507b49b8d68 = t446;

    // 0x62ce3507b49b8d76: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t447;
    *(uint8_t*)0x62ce3507b49b8d68 = t447;

    // 0x62ce3507b49b8d78: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t448;
    *(uint8_t*)0x62ce3507b49b8d68 = t448;

    // 0x62ce3507b49b8d7a: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t449;
    *(uint8_t*)0x62ce3507b49b8d68 = t449;

    // 0x62ce3507b49b8d7c: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t450;
    *(uint8_t*)0x62ce3507b49b8d68 = t450;

    // 0x62ce3507b49b8d7e: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t451;
    *(uint8_t*)0x62ce3507b49b8d68 = t451;

    // 0x62ce3507b49b8d80: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t452;
    *(uint8_t*)0x62ce3507b49b8d68 = t452;

    // 0x62ce3507b49b8d82: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t453;
    *(uint8_t*)0x62ce3507b49b8d68 = t453;

    // 0x62ce3507b49b8d84: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t454;
    *(uint8_t*)0x62ce3507b49b8d68 = t454;

    // 0x62ce3507b49b8d86: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t455;
    *(uint8_t*)0x62ce3507b49b8d68 = t455;

    // 0x62ce3507b49b8d88: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t456;
    *(uint8_t*)0x62ce3507b49b8d68 = t456;

    // 0x62ce3507b49b8d8a: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t457;
    *(uint8_t*)0x62ce3507b49b8d68 = t457;

    // 0x62ce3507b49b8d8c: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t458;
    *(uint8_t*)0x62ce3507b49b8d68 = t458;

    // 0x62ce3507b49b8d8e: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t459;
    *(uint8_t*)0x62ce3507b49b8d68 = t459;

    // 0x62ce3507b49b8d90: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t460;
    *(uint8_t*)0x62ce3507b49b8d68 = t460;

    // 0x62ce3507b49b8d92: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t461;
    *(uint8_t*)0x62ce3507b49b8d68 = t461;

    // 0x62ce3507b49b8d94: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t462;
    *(uint8_t*)0x62ce3507b49b8d68 = t462;

    // 0x62ce3507b49b8d96: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t463;
    *(uint8_t*)0x62ce3507b49b8d68 = t463;

    // 0x62ce3507b49b8d98: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t464;
    *(uint8_t*)0x62ce3507b49b8d68 = t464;

    // 0x62ce3507b49b8d9a: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t465;
    *(uint8_t*)0x62ce3507b49b8d68 = t465;

    // 0x62ce3507b49b8d9c: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t466;
    *(uint8_t*)0x62ce3507b49b8d68 = t466;

    // 0x62ce3507b49b8d9e: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t467;
    *(uint8_t*)0x62ce3507b49b8d68 = t467;

    // 0x62ce3507b49b8da0: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t468;
    *(uint8_t*)0x62ce3507b49b8d68 = t468;

    // 0x62ce3507b49b8da2: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t469;
    *(uint8_t*)0x62ce3507b49b8d68 = t469;

    // 0x62ce3507b49b8da4: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t470;
    *(uint8_t*)0x62ce3507b49b8d68 = t470;

    // 0x62ce3507b49b8da6: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t471;
    *(uint8_t*)0x62ce3507b49b8d68 = t471;

    // 0x62ce3507b49b8da8: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t472;
    *(uint8_t*)0x62ce3507b49b8d68 = t472;

    // 0x62ce3507b49b8daa: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t473;
    *(uint8_t*)0x62ce3507b49b8d68 = t473;

    // 0x62ce3507b49b8dac: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t474;
    *(uint8_t*)0x62ce3507b49b8d68 = t474;

    // 0x62ce3507b49b8dae: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t475;
    *(uint8_t*)0x62ce3507b49b8d68 = t475;

    // 0x62ce3507b49b8db0: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t476;
    *(uint8_t*)0x62ce3507b49b8d68 = t476;

    // 0x62ce3507b49b8db2: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t477;
    *(uint8_t*)0x62ce3507b49b8d68 = t477;

    // 0x62ce3507b49b8db4: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t478;
    *(uint8_t*)0x62ce3507b49b8d68 = t478;

    // 0x62ce3507b49b8db6: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t479;
    *(uint8_t*)0x62ce3507b49b8d68 = t479;

    // 0x62ce3507b49b8db8: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t480;
    *(uint8_t*)0x62ce3507b49b8d68 = t480;

    // 0x62ce3507b49b8dba: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t481;
    *(uint8_t*)0x62ce3507b49b8d68 = t481;

    // 0x62ce3507b49b8dbc: add byte ptr [rax], al
    *(uint8_t*)0x62ce3507b49b8d68 = t482;
    *(uint8_t*)0x62ce3507b49b8d68 = t482;
```
