# Devirtualized pseudocode — chain bdll_1803d1a52

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1a52` |
| seed | `0x5ef047548e166eb6` |
| insns_emulated | `4000` |
| expected_insns | `1400` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808a20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1354 |
| raw mem_writes | 6535 |
| stmts after lifting | 3015 |
| constant-only writes before fold | 1628 |
| constant-only writes after fold  | 1628 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 993 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808a22
```

## CSE common sub-expressions

```
    t1 = (v2875 & v2873)
    t2 = (0x10 + v2805)
    t3 = (v2884 & v2873)
    t4 = (v2805 >> 0x26)
    t5 = zext<?>(v2908)
    t6 = (v2909 << 0x26)
    t7 = (v2886 - v2924)
    t8 = (v2926 + v2917)
    t9 = concat(extract<63:8>(v2055), 0x1)
   t10 = concat(extract<63:8>(v2055), 0x0)
   t11 = (v4792 & v4794)
   t12 = (v4796 + v4796)
   t13 = (v4811 + v4794)
   t14 = (v4813 - v4803)
   t15 = (v4846 & v4678)
   t16 = (v4821 & v4678)
   t17 = (v4864 >> 0x26)
   t18 = (v4794 >> 0x25)
   t19 = zext<?>(v4880)
   t20 = zext<?>(v4896)
   t21 = (v4823 & v4848)
   t22 = zext<?>(v4920)
   t23 = zext<?>(v4929)
   t24 = (v4930 << 0x26)
   t25 = (v4938 | v4905)
   t26 = (v5150 * v3092)
   t27 = zext<?>(v5194)
   t28 = zext<?>(v5197)
   t29 = (v5223 >> 0x1e)
   t30 = concat(0x0, (((~(v5241) & ~(v5245)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v5249)
   t32 = zext<?>(v5266)
   t33 = (v5258 << 0x1e)
   t34 = (v5198 | v5274)
   t35 = (v5177 >> 0x3c)
   t36 = concat(extract<63:8>(v5274), (((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v5250), ((v5325 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v5241) & ~(v5245)) == 1) ? 0x1 : 0x0) & ((v5325 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v5241) & ~(v5245)) == 1) ? 0x1 : 0x0) & ((v5325 == 1) ? 0x1 : 0x0)) | (((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((((~(v5241) & ~(v5245)) == 1) ? 0x1 : 0x0) & ((v5325 == 1) ? 0x1 : 0x0)) | (((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5302)))
   t41 = (v5351 & v5281)
   t42 = zext<?>(v5361)
   t43 = (v5362 << 0x3c)
   t44 = (v5353 | v5364)
   t45 = (v5380 ^ v5378)
   t46 = (v5382 * v5378)
   t47 = (v5393 >> 0x3c)
   t48 = (v5402 >> 0x20)
   t49 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
   t50 = (v5411 ^ v5389)
   t51 = (v5427 ^ v5425)
   t52 = (v5429 * v5425)
   t53 = (v5440 >> 0x3c)
   t54 = (v5449 >> 0x20)
   t55 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t56 = (v5418 * v5378)
   t57 = (v5458 ^ v5436)
   t58 = (v5469 * v5425)
   t59 = (v5465 ^ v5476)
   t60 = (v5487 ^ v5480)
   t61 = concat(0x0, ((v5501 == 0) ? 0x1 : 0x0))
   t62 = (v5518 ^ v5516)
   t63 = (v5520 * v5516)
   t64 = (v5531 >> 0x3c)
   t65 = (v5540 >> 0x20)
   t66 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
   t67 = (v5549 ^ v5527)
   t68 = (v5556 * v5516)
   t69 = (v5563 ^ v5476)
   t70 = (v5574 ^ v5567)
   t71 = concat(0x0, ((v5588 == 0) ? 0x1 : 0x0))
   t72 = (v5583 | v5496)
   t73 = concat(0x0, ((v5615 == 1) ? 0x1 : 0x0))
   t74 = (v5621 ^ v5619)
   t75 = (v5623 * v5619)
   t76 = (v5634 >> 0x3c)
   t77 = (v5643 >> 0x20)
   t78 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t79 = (v5652 ^ v5630)
   t80 = (v5672 * v5619)
   t81 = (v5679 ^ v5476)
   t82 = concat(0x0, ((v5705 == 0) ? 0x1 : 0x0))
   t83 = concat(0x0, ((v5705 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5724)
   t85 = (v5131 * v5732)
   t86 = (v5782 + v5747)
   t87 = (v5844 ^ v5840)
   t88 = (v5846 * v5840)
   t89 = (v5857 >> 0x3c)
   t90 = (v5866 >> 0x20)
   t91 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t92 = (v5875 ^ v5853)
   t93 = (v5890 * v5840)
   t94 = (v5903 ^ v5901)
   t95 = (v5905 * v5901)
   t96 = (v5916 >> 0x3c)
   t97 = (v5925 >> 0x20)
   t98 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
   t99 = (v5934 ^ v5912)
  t100 = (v5952 ^ v5950)
  t101 = (v5954 * v5950)
  t102 = (v5965 >> 0x3c)
  t103 = (v5974 >> 0x20)
  t104 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
  t105 = (v5948 * v5901)
  t106 = (v5983 ^ v5961)
  t107 = (v5994 * v5950)
  t108 = (v6001 ^ v5897)
  t109 = (v6014 ^ v6012)
  t110 = (v6016 * v6012)
  t111 = (v6027 >> 0x3c)
  t112 = (v6036 >> 0x20)
  t113 = (v6038 >> (zext<64>(extract<7:0>(v6029)) & 0x3f))
  t114 = (v6052 ^ v6005)
  t115 = (v6045 ^ v6023)
  t116 = (v6061 * v6012)
  t117 = (v6068 ^ v5897)
  t118 = (v6079 ^ v6072)
  t119 = (v5990 ^ v5897)
  t120 = (v6106 + v6088)
  t121 = (v6081 | v6054)
  t122 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t123 = (v5842 ^ v6132)
  t124 = (v6134 * v6132)
  t125 = (v6145 >> 0x3c)
  t126 = (v6154 >> 0x20)
  t127 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
  t128 = (v6163 ^ v6141)
  t129 = (v6185 * v6132)
  t130 = (v6192 ^ v5897)
  t131 = zext<?>(v6215)
  t132 = concat(0x0, ((v6211 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6237)
  t134 = (v6108 * v6238)
  t135 = (v6286 - v6256)
  t136 = (v5371 ^ v6296)
  t137 = (v6298 * v6296)
  t138 = (v6309 >> 0x3c)
  t139 = (v6318 >> 0x20)
  t140 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t141 = (v6327 ^ v6305)
  t142 = (v6346 * v6296)
  t143 = (v6353 ^ v5476)
  t144 = (v6357 - v6338)
  t145 = (v6372 + v6364)
  t146 = (v6767 - v6338)
  t147 = (v6803 + v6795)
  t148 = (v6907 - v6899)
  t149 = (v6864 - v6934)
  t150 = (v6990 + v6942)
  t151 = (v7347 - v6338)
  t152 = (v7394 + v7386)
  t153 = (v6934 + v2792)
  t154 = (v7420 + v7412)
  t155 = (v7477 * v7457)
  t156 = (v7821 * v7793)
  t157 = (v7878 - v7823)
  t158 = (v7813 - v7823)
  t159 = zext<?>(v7972)
  t160 = zext<?>(v7977)
  t161 = zext<?>(v7985)
  t162 = zext<?>(v7994)
  t163 = zext<?>(v8003)
  t164 = (v7975 >> 0x17)
  t165 = (v8019 >> 0x17)
  t166 = zext<?>(v8028)
  t167 = zext<?>(v8036)
  t168 = zext<?>(v8039)
  t169 = zext<?>(v8047)
  t170 = zext<?>(v8055)
  t171 = (v8063 >> 0x18)
  t172 = (v8074 >> 0x18)
  t173 = zext<?>(v8083)
  t174 = zext<?>(v8086)
  t175 = zext<?>(v8094)
  t176 = concat(0x0, (((~(v8112) & ~(v8116)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((~(v8129) & ~(v8133)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v8137)
  t179 = zext<?>(v8148)
  t180 = zext<?>(v8156)
  t181 = zext<?>(v8165)
  t182 = zext<?>(v8174)
  t183 = (v8166 << 0x18)
  t184 = (v8056 | v8182)
  t185 = (v7999 >> 0x2f)
  t186 = (v8205 >> 0x2f)
  t187 = zext<?>(v8214)
  t188 = (v8222 >> 0x30)
  t189 = (v8231 >> 0x30)
  t190 = concat(0x0, (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8257)
  t192 = concat(0x0, ((v8278 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v8282)
  t194 = zext<?>(v8290)
  t195 = concat(0x0, (((~(v8307) & ~(v8311)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v8356)
  t197 = zext<?>(v8365)
  t198 = concat(0x0, ((v8386 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v8390)
  t200 = zext<?>(v8398)
  t201 = zext<?>(v8406)
  t202 = zext<?>(v8415)
  t203 = zext<?>(v8424)
  t204 = zext<?>(v8433)
  t205 = (v8442 & v8444)
  t206 = (v8434 << 0x30)
  t207 = (v8446 | v8453)
  t208 = (v8467 - v8460)
  t209 = (v8477 * v8479)
  t210 = (v8485 - v8460)
  t211 = (v8487 - v8481)
  t212 = (v8469 - v8481)
  t213 = (v8481 + v8460)
  t214 = (v8586 - v8579)
  t215 = (v8588 + v8596)
  t216 = (v8606 * v8598)
  t217 = (v8579 + v8608)
  t218 = -(v8612)
  t219 = (v8624 + v8596)
  t220 = (v8598 - v8644)
  t221 = (v8690 - v8612)
  t222 = (v8737 - v8713)
  t223 = (v8759 + v8751)
  t224 = (v8777 + v8769)
  t225 = (v8907 * v8909)
  t226 = (v8923 * v8915)
  t227 = (v8948 - v8929)
  t228 = (v8875 + v8950)
  t229 = (v8915 - v8972)
  t230 = (v9029 - v9001)
  t231 = (v9039 + v9031)
  t232 = (v9060 - v9062)
  t233 = (v9086 - v9078)
  t234 = (v9119 - v9111)
  t235 = (v9129 + v9121)
  t236 = (v9159 * v6238)
  t237 = (v9165 + v9161)
  t238 = (v9198 + v9190)
  t239 = (v9231 + v9223)
  t240 = (v8911 - v8929)
  t241 = (v9307 * v6216)
  t242 = (v9309 - v3133)
  t243 = (v9362 + v9354)
  t244 = (v9395 + v9387)
  t245 = (v9452 + v9456)
  t246 = (v9456 - v9466)
  t247 = (v9570 - v9568)
  t248 = (v9656 - v9658)
  t249 = (v9668 + v9660)
  t250 = (v9678 | v5069)
  t251 = (v9687 | v9680)
  t252 = (v9696 | v9689)
  t253 = (v9715 * v9670)
  t254 = (v9705 - v9722)
  t255 = (v9734 + v9726)
  t256 = (v9670 - v9722)
  t257 = (v9722 + v7857)
  t258 = (v9907 - v9909)
  t259 = (v9078 + v2792)
  t260 = (v10025 + v10017)
  t261 = (v10054 * v6238)
  t262 = (v10070 + v10062)
  t263 = (v10056 + v3040)
  t264 = (v10140 + v10132)
  t265 = (v10142 + v7434)
  t266 = (v10362 * v10360)
  t267 = (v10368 >> 0x20)
  t268 = (v10377 >> 0x3c)
  t269 = zext<?>(v10388)
  t270 = (v10386 >> (zext<64>(extract<7:0>(v10379)) & 0x3f))
  t271 = (v10391 ^ v10364)
  t272 = (v10398 * v10360)
  t273 = (v10405 ^ v10358)
  t274 = (v10356 << 0x9)
  t275 = (v10416 | v10192)
  t276 = zext<?>(v10431)
  t277 = (v10370 >> (zext<64>(extract<7:0>(v10379)) & 0x3f))
  t278 = (v10364 ^ v10434)
  t279 = (v10441 * v10360)
  t280 = (v10448 ^ v10358)
  t281 = (v10459 * v10409)
  t282 = -(v10461)
  t283 = (v10477 * v10409)
  t284 = -(v10479)
  t285 = (v10495 * v10409)
  t286 = -(v10497)
  t287 = (v10513 * v10409)
  t288 = -(v10515)
  t289 = (v10531 * v10452)
  t290 = (v10537 ^ v10358)
  t291 = (v10539 ^ v10533)
  t292 = (v10553 * v10409)
  t293 = (v10559 - v10555)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2247)
  t351 = extract<55:48>(v2247)
  t352 = extract<47:40>(v2247)
  t353 = extract<39:32>(v2247)
  t354 = extract<31:24>(v2247)
  t355 = extract<23:16>(v2247)
  t356 = extract<15:8>(v2247)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2805)
  t379 = extract<55:48>(v2805)
  t380 = extract<47:40>(v2805)
  t381 = extract<39:32>(v2805)
  t382 = extract<31:24>(v2805)
  t383 = extract<23:16>(v2805)
  t384 = extract<15:8>(v2805)
  t385 = (v2886 - v2877)
  t386 = (extract<31:0>(v2893) + zext<?>(v2902))
  t387 = extract<63:56>(v2992)
  t388 = extract<55:48>(v2992)
  t389 = extract<47:40>(v2992)
  t390 = extract<39:32>(v2992)
  t391 = extract<31:24>(v2992)
  t392 = extract<23:16>(v2992)
  t393 = extract<15:8>(v2992)
  t394 = extract<63:56>(v3027)
  t395 = extract<55:48>(v3027)
  t396 = extract<47:40>(v3027)
  t397 = extract<39:32>(v3027)
  t398 = extract<31:24>(v3027)
  t399 = extract<23:16>(v3027)
  t400 = extract<15:8>(v3027)
  t401 = extract<63:56>(v3053)
  t402 = extract<55:48>(v3053)
  t403 = extract<47:40>(v3053)
  t404 = extract<39:32>(v3053)
  t405 = extract<31:24>(v3053)
  t406 = extract<23:16>(v3053)
  t407 = extract<15:8>(v3053)
  t408 = extract<63:56>(v3066)
  t409 = extract<55:48>(v3066)
  t410 = extract<47:40>(v3066)
  t411 = extract<39:32>(v3066)
  t412 = extract<31:24>(v3066)
  t413 = extract<23:16>(v3066)
  t414 = extract<15:8>(v3066)
  t415 = extract<63:56>(v3092)
  t416 = extract<55:48>(v3092)
  t417 = extract<47:40>(v3092)
  t418 = extract<39:32>(v3092)
  t419 = extract<31:24>(v3092)
  t420 = extract<23:16>(v3092)
  t421 = extract<15:8>(v3092)
  t422 = extract<63:56>(v3105)
  t423 = extract<55:48>(v3105)
  t424 = extract<47:40>(v3105)
  t425 = extract<39:32>(v3105)
  t426 = extract<31:24>(v3105)
  t427 = extract<23:16>(v3105)
  t428 = extract<15:8>(v3105)
  t429 = extract<63:56>(v3120)
  t430 = extract<55:48>(v3120)
  t431 = extract<47:40>(v3120)
  t432 = extract<39:32>(v3120)
  t433 = extract<31:24>(v3120)
  t434 = extract<23:16>(v3120)
  t435 = extract<15:8>(v3120)
  t436 = extract<63:56>(v3133)
  t437 = extract<55:48>(v3133)
  t438 = extract<47:40>(v3133)
  t439 = extract<39:32>(v3133)
  t440 = extract<31:24>(v3133)
  t441 = extract<23:16>(v3133)
  t442 = extract<15:8>(v3133)
  t443 = extract<63:56>(v3159)
  t444 = extract<55:48>(v3159)
  t445 = extract<47:40>(v3159)
  t446 = extract<39:32>(v3159)
  t447 = extract<31:24>(v3159)
  t448 = extract<23:16>(v3159)
  t449 = extract<15:8>(v3159)
  t450 = extract<63:56>(v3172)
  t451 = extract<55:48>(v3172)
  t452 = extract<47:40>(v3172)
  t453 = extract<39:32>(v3172)
  t454 = extract<31:24>(v3172)
  t455 = extract<23:16>(v3172)
  t456 = extract<15:8>(v3172)
  t457 = (extract<31:0>(v4873) & 0x10d8f71)
  t458 = (v4857 - v4850)
  t459 = (extract<31:0>(v4866) + zext<?>(v4890))
  t460 = (v4857 - v4905)
  t461 = (v4896 - (v4880 + zext<?>(v4914)))
  t462 = (v4920 + 0x286c7b8)
  t463 = extract<31:0>(v5177)
  t464 = (v5194 & 0x3fffffff)
  t465 = -(v5197)
  t466 = (extract<31:0>(v5225) + extract<31:0>(v5247))
  t467 = (0x3fffffff & v5249)
  t468 = -(v5266)
  t469 = (v5249 & 0x3fffffff)
  t470 = ((((((~(v5241) & ~(v5245)) == 1) ? 0x1 : 0x0) & ((v5325 == 1) ? 0x1 : 0x0)) | (((~(v5312) & ~(v5316)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5302))
  t471 = zext<?>(v5360)
  t472 = (v5683 - v5690)
  t473 = (extract<31:0>(v5722) & extract<31:0>(v5617))
  t474 = extract<63:56>(v5725)
  t475 = extract<55:48>(v5725)
  t476 = extract<47:40>(v5725)
  t477 = extract<39:32>(v5725)
  t478 = extract<31:24>(v5724)
  t479 = extract<23:16>(v5724)
  t480 = extract<15:8>(v5724)
  t481 = extract<63:56>(v6088)
  t482 = extract<55:48>(v6088)
  t483 = extract<47:40>(v6088)
  t484 = extract<39:32>(v6088)
  t485 = extract<31:24>(v6088)
  t486 = extract<23:16>(v6088)
  t487 = extract<15:8>(v6088)
  t488 = extract<63:56>(v4945)
  t489 = extract<55:48>(v4945)
  t490 = extract<47:40>(v4945)
  t491 = extract<39:32>(v4945)
  t492 = extract<31:24>(v4945)
  t493 = extract<23:16>(v4945)
  t494 = extract<15:8>(v4945)
  t495 = (v6196 - v6203)
  t496 = extract<31:0>(v4945)
  t497 = extract<63:56>(v6216)
  t498 = extract<55:48>(v6216)
  t499 = extract<47:40>(v6216)
  t500 = extract<39:32>(v6216)
  t501 = (extract<31:0>(v6235) & extract<31:0>(v6130))
  t502 = extract<63:56>(v6238)
  t503 = extract<55:48>(v6238)
  t504 = extract<47:40>(v6238)
  t505 = extract<39:32>(v6238)
  t506 = extract<31:24>(v6237)
  t507 = extract<23:16>(v6237)
  t508 = extract<15:8>(v6237)
  t509 = extract<63:56>(v7434)
  t510 = extract<55:48>(v7434)
  t511 = extract<47:40>(v7434)
  t512 = extract<39:32>(v7434)
  t513 = extract<31:24>(v7434)
  t514 = extract<23:16>(v7434)
  t515 = extract<15:8>(v7434)
  t516 = extract<63:56>(v7534)
  t517 = extract<55:48>(v7534)
  t518 = extract<47:40>(v7534)
  t519 = extract<39:32>(v7534)
  t520 = extract<31:24>(v7534)
  t521 = extract<23:16>(v7534)
  t522 = extract<15:8>(v7534)
  t523 = extract<63:56>(v7793)
  t524 = extract<55:48>(v7793)
  t525 = extract<47:40>(v7793)
  t526 = extract<39:32>(v7793)
  t527 = extract<31:0>(v7970)
  t528 = (v7972 & extract<31:0>(v7975))
  t529 = (v7977 + v7977)
  t530 = extract<31:0>((v7970 + v7975))
  t531 = (v7994 - v7985)
  t532 = (extract<31:0>(v8021) & extract<31:0>(v8012))
  t533 = extract<31:0>(v7999)
  t534 = (v8036 & 0xffffff)
  t535 = (v7994 & 0xffffff)
  t536 = (v8003 & 0xffffff)
  t537 = extract<31:0>(v8076)
  t538 = (v8083 & 0xffffff)
  t539 = (extract<31:0>(v8076) + extract<31:0>(v8067))
  t540 = (v8039 - v8047)
  t541 = (v8055 - v8047)
  t542 = (v8094 + extract<31:0>(v8118))
  t543 = (v8137 & 0xffffff)
  t544 = (v8137 - v8028)
  t545 = (v8156 - extract<31:0>(v8135))
  t546 = (0xffffff & v8165)
  t547 = (extract<31:0>(v8198) & extract<31:0>(v8207))
  t548 = (v8086 - v8148)
  t549 = (extract<31:0>(v8067) + extract<31:0>(v8118))
  t550 = (v8257 & 0xffffff)
  t551 = (extract<31:0>(v8280) & extract<31:0>(v8118))
  t552 = (v8282 | extract<31:0>(v8255))
  t553 = (v8174 - v8148)
  t554 = extract<63:56>(v8315)
  t555 = extract<55:48>(v8315)
  t556 = extract<47:40>(v8315)
  t557 = extract<39:32>(v8315)
  t558 = extract<31:24>(v8315)
  t559 = extract<23:16>(v8315)
  t560 = extract<15:8>(v8315)
  t561 = extract<63:56>(v8328)
  t562 = extract<55:48>(v8328)
  t563 = extract<47:40>(v8328)
  t564 = extract<39:32>(v8328)
  t565 = extract<31:24>(v8328)
  t566 = extract<23:16>(v8328)
  t567 = extract<15:8>(v8328)
  t568 = extract<63:56>(v7962)
  t569 = extract<55:48>(v7962)
  t570 = extract<47:40>(v7962)
  t571 = extract<39:32>(v7962)
  t572 = extract<31:24>(v7962)
  t573 = extract<23:16>(v7962)
  t574 = extract<15:8>(v7962)
  t575 = (v8028 + extract<31:0>(v8135))
  t576 = -(v8356)
  t577 = (v8365 & 0xffffff)
  t578 = (extract<31:0>(v8388) & extract<31:0>(v8135))
  t579 = (v8390 | extract<31:0>(v8354))
  t580 = (v8398 + v8214)
  t581 = (extract<31:0>(v8233) + extract<31:0>(v8224))
  t582 = (v8415 + v8290)
  t583 = (v8424 - v8406)
  t584 = extract<63:56>(v8460)
  t585 = extract<55:48>(v8460)
  t586 = extract<47:40>(v8460)
  t587 = extract<39:32>(v8460)
  t588 = extract<31:24>(v8460)
  t589 = extract<23:16>(v8460)
  t590 = extract<15:8>(v8460)
  t591 = extract<63:56>(v8556)
  t592 = extract<55:48>(v8556)
  t593 = extract<47:40>(v8556)
  t594 = extract<39:32>(v8556)
  t595 = extract<31:24>(v8556)
  t596 = extract<23:16>(v8556)
  t597 = extract<15:8>(v8556)
  t598 = extract<63:56>(v8791)
  t599 = extract<55:48>(v8791)
  t600 = extract<47:40>(v8791)
  t601 = extract<39:32>(v8791)
  t602 = extract<31:24>(v8791)
  t603 = extract<23:16>(v8791)
  t604 = extract<15:8>(v8791)
  t605 = extract<63:56>(v8929)
  t606 = extract<55:48>(v8929)
  t607 = extract<47:40>(v8929)
  t608 = extract<39:32>(v8929)
  t609 = extract<31:24>(v8929)
  t610 = extract<23:16>(v8929)
  t611 = extract<15:8>(v8929)
  t612 = extract<63:56>(v8980)
  t613 = extract<55:48>(v8980)
  t614 = extract<47:40>(v8980)
  t615 = extract<39:32>(v8980)
  t616 = extract<31:24>(v8980)
  t617 = extract<23:16>(v8980)
  t618 = extract<15:8>(v8980)
  t619 = extract<63:56>(v9041)
  t620 = extract<55:48>(v9041)
  t621 = extract<47:40>(v9041)
  t622 = extract<39:32>(v9041)
  t623 = extract<31:24>(v9041)
  t624 = extract<23:16>(v9041)
  t625 = extract<15:8>(v9041)
  t626 = extract<63:56>(v9480)
  t627 = extract<55:48>(v9480)
  t628 = extract<47:40>(v9480)
  t629 = extract<39:32>(v9480)
  t630 = extract<31:24>(v9480)
  t631 = extract<23:16>(v9480)
  t632 = extract<15:8>(v9480)
  t633 = extract<63:56>(v9549)
  t634 = extract<55:48>(v9549)
  t635 = extract<47:40>(v9549)
  t636 = extract<39:32>(v9549)
  t637 = extract<31:24>(v9549)
  t638 = extract<23:16>(v9549)
  t639 = extract<15:8>(v9549)
  t640 = extract<63:56>(v9602)
  t641 = extract<55:48>(v9602)
  t642 = extract<47:40>(v9602)
  t643 = extract<39:32>(v9602)
  t644 = extract<31:24>(v9602)
  t645 = extract<23:16>(v9602)
  t646 = extract<15:8>(v9602)
  t647 = extract<63:56>(v9786)
  t648 = extract<55:48>(v9786)
  t649 = extract<47:40>(v9786)
  t650 = extract<39:32>(v9786)
  t651 = extract<31:24>(v9786)
  t652 = extract<23:16>(v9786)
  t653 = extract<15:8>(v9786)
  t654 = extract<63:56>(v9458)
  t655 = extract<55:48>(v9458)
  t656 = extract<47:40>(v9458)
  t657 = extract<39:32>(v9458)
  t658 = extract<31:24>(v9458)
  t659 = extract<23:16>(v9458)
  t660 = extract<15:8>(v9458)
  t661 = extract<63:56>(v9923)
  t662 = extract<55:48>(v9923)
  t663 = extract<47:40>(v9923)
  t664 = extract<39:32>(v9923)
  t665 = extract<31:24>(v9923)
  t666 = extract<23:16>(v9923)
  t667 = extract<15:8>(v9923)
  t668 = extract<63:56>(v10035)
  t669 = extract<55:48>(v10035)
  t670 = extract<47:40>(v10035)
  t671 = extract<39:32>(v10035)
  t672 = extract<31:24>(v10035)
  t673 = extract<23:16>(v10035)
  t674 = extract<15:8>(v10035)
  t675 = extract<63:56>(v10208)
  t676 = extract<55:48>(v10208)
  t677 = extract<47:40>(v10208)
  t678 = extract<39:32>(v10208)
  t679 = extract<31:24>(v10208)
  t680 = extract<23:16>(v10208)
  t681 = extract<15:8>(v10208)
  t682 = extract<63:56>(v10212)
  t683 = extract<55:48>(v10212)
  t684 = extract<47:40>(v10212)
  t685 = extract<39:32>(v10212)
  t686 = extract<31:24>(v10212)
  t687 = extract<23:16>(v10212)
  t688 = extract<15:8>(v10212)
  t689 = extract<63:56>(v10232)
  t690 = extract<55:48>(v10232)
  t691 = extract<47:40>(v10232)
  t692 = extract<39:32>(v10232)
  t693 = extract<31:24>(v10232)
  t694 = extract<23:16>(v10232)
  t695 = extract<15:8>(v10232)
  t696 = extract<63:56>(v10228)
  t697 = extract<55:48>(v10228)
  t698 = extract<47:40>(v10228)
  t699 = extract<39:32>(v10228)
  t700 = extract<31:24>(v10228)
  t701 = extract<23:16>(v10228)
  t702 = extract<15:8>(v10228)
  t703 = extract<63:56>(v10186)
  t704 = extract<55:48>(v10186)
  t705 = extract<47:40>(v10186)
  t706 = extract<39:32>(v10186)
  t707 = extract<31:24>(v10186)
  t708 = extract<23:16>(v10186)
  t709 = extract<15:8>(v10186)
  t710 = extract<63:56>(v10220)
  t711 = extract<55:48>(v10220)
  t712 = extract<47:40>(v10220)
  t713 = extract<39:32>(v10220)
  t714 = extract<31:24>(v10220)
  t715 = extract<23:16>(v10220)
  t716 = extract<15:8>(v10220)
  t717 = extract<31:0>(v10379)
  t718 = extract<7:0>(v10555)
  t719 = (0x2 * extract<7:0>(v10555))
  t720 = (0x3 * extract<7:0>(v10555))
  t721 = (0x4 * extract<7:0>(v10555))
  t722 = (0x5 * extract<7:0>(v10555))
  t723 = (0x6 * extract<7:0>(v10555))
  t724 = (0x7 * extract<7:0>(v10555))
  t725 = (0x8 * extract<7:0>(v10555))
  t726 = (0x9 * extract<7:0>(v10555))
  t727 = (0xa * extract<7:0>(v10555))
  t728 = (0xb * extract<7:0>(v10555))
  t729 = (0xc * extract<7:0>(v10555))
  t730 = (0xd * extract<7:0>(v10555))
  t731 = (0xe * extract<7:0>(v10555))
  t732 = (0xf * extract<7:0>(v10555))
  t733 = (0x10 * extract<7:0>(v10555))
  t734 = (0x11 * extract<7:0>(v10555))
  t735 = (0x12 * extract<7:0>(v10555))
  t736 = (0x13 * extract<7:0>(v10555))
  t737 = (0x14 * extract<7:0>(v10555))
  t738 = (0x15 * extract<7:0>(v10555))
  t739 = (0x16 * extract<7:0>(v10555))
  t740 = (0x17 * extract<7:0>(v10555))
  t741 = (0x18 * extract<7:0>(v10555))
  t742 = (0x19 * extract<7:0>(v10555))
  t743 = (0x1a * extract<7:0>(v10555))
  t744 = (0x1b * extract<7:0>(v10555))
  t745 = (0x1c * extract<7:0>(v10555))
  t746 = (0x1d * extract<7:0>(v10555))
  t747 = (0x1e * extract<7:0>(v10555))
  t748 = (0x1f * extract<7:0>(v10555))
  t749 = (0x20 * extract<7:0>(v10555))
  t750 = (0x21 * extract<7:0>(v10555))
  t751 = (0x22 * extract<7:0>(v10555))
  t752 = (0x23 * extract<7:0>(v10555))
  t753 = (0x24 * extract<7:0>(v10555))
  t754 = (0x25 * extract<7:0>(v10555))
  t755 = (0x26 * extract<7:0>(v10555))
  t756 = (0x27 * extract<7:0>(v10555))
  t757 = (0x28 * extract<7:0>(v10555))
  t758 = (0x29 * extract<7:0>(v10555))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d2c395: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181082e70: mov rbp, rsp
    rbp = v2770;

    // 0x181082e7a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181082e85: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x181082e94: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x181082e9c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x181082ecf: mov r8, rcx
    r8 = v2869;

    // 0x181082edc: mov rcx, rdx
    rcx = v2805;

    // 0x181082edf: and rcx, rbx
    rcx = t1;

    // 0x181082ee2: lea rax, [rdx + 0x10]
    rax = t2;

    // 0x181082ee6: and rax, rbx
    rax = t3;

    // 0x181082ee9: shr rdx, 0x26
    rdx = t4;

    // 0x181082ef0: adc edx, 0
    rdx = t5;

    // 0x181082ef3: shl rdx, 0x26
    rdx = t6;

    // 0x181082efe: sub rax, r9
    rax = t7;

    // 0x181082f01: add rax, rdx
    rax = t8;

    // 0x181082f08: mov rsi, rdi
    rsi = v2818;

    // 0x181082f0b: mov rcx, rdi
    rcx = v2818;

    // 0x181082f26: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181082f39: or rsi, rdx
    rsi = v2970;

    // 0x181082f3c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181082f45: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181082f51: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181082f5d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181082f78: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181082f87: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181082f93: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x181082f9b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181082fa7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x181082fc5: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181082fd1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181082fef: mov rcx, r9
    rcx = v2924;

    // 0x181083003: mov r9, rdx
    r9 = v3118;

    // 0x181083006: mov rsi, rdx
    rsi = v3118;

    // 0x181083010: mov r10, rcx
    r10 = v3198;

    // 0x181083144: mov rax, qword ptr [rcx + r10]
    rax = v3457;

    // 0x18108314c: mov r9, r8
    r9 = v2871;

    // 0x181083164: mov rcx, rdi
    rcx = v3040;

    // 0x181083167: mov rdx, r10
    rdx = v3243;

    // 0x18108318a: mov r13, r11
    r13 = v2820;

    // 0x1810831af: mov rcx, qword ptr [rax + rdx]
    rcx = v3549;

    // 0x1810831b3: mov rsi, rcx
    rsi = v3672;

    // 0x1810831c4: mov rax, rcx
    rax = v3676;

    // 0x1810831ca: mov rdi, rax
    rdi = v3687;

    // 0x1810831da: mov r11, rsi
    r11 = v3706;

    // 0x1810831ee: mov rax, rsi
    rax = v3706;

    // 0x1810831f4: mov rsi, rax
    rsi = v3734;

    // 0x1810831f7: mov r9, rdx
    r9 = v3735;

    // 0x181083209: mov rdi, rsi
    rdi = v3751;

    // 0x181083212: mov rax, rsi
    rax = v3751;

    // 0x18108321c: mov r11, rsi
    r11 = v3751;

    // 0x181083225: mov rdx, rbx
    rdx = v2873;

    // 0x18108322f: mov rcx, rsi
    rcx = v3751;

    // 0x181083241: setne r15b
    r15 = t9;

    // 0x181083264: mov rax, r13
    rax = v3627;

    // 0x181083293: setne r15b
    r15 = t9;

    // 0x181083297: or r15b, r14b
    r15 = t9;

    // 0x1810832a3: sub r15b, cl
    r15 = t10;

    // 0x1810832a6: shl r15b, 6
    r15 = t10;

    // 0x1810832b8: mov rdi, rsi
    rdi = v3751;

    // 0x1810832c3: mov r12, r9
    r12 = v3759;

    // 0x1810832cb: mov rcx, rdi
    rcx = v4096;

    // 0x1810832d1: mov r14, rdi
    r14 = v4096;

    // 0x181083301: mov rbx, r15
    rbx = v4187;

    // 0x181083304: mov rdx, r15
    rdx = v4187;

    // 0x18108330e: mov rcx, rbx
    rcx = v4207;

    // 0x181083315: mov rax, rbx
    rax = v4207;

    // 0x18108332c: mov r13, r15
    r13 = v4187;

    // 0x181083336: mov rcx, r13
    rcx = v4254;

    // 0x18108333d: mov r15, r13
    r15 = v4254;

    // 0x18108337c: mov r15, rdx
    r15 = v4198;

    // 0x181083386: mov rcx, r15
    rcx = v4356;

    // 0x18108338d: mov r13, r15
    r13 = v4356;

    // 0x1810833d7: mov rcx, rdx
    rcx = v4468;

    // 0x1810833de: mov r13, rdx
    r13 = v4468;

    // 0x181083417: mov r15, qword ptr [rbp - 0x28]
    r15 = v3235;

    // 0x18108342f: mov rbx, rax
    rbx = v4549;

    // 0x181083432: add r11, r10
    r11 = v4568;

    // 0x181083435: mov rcx, rdi
    rcx = v4096;

    // 0x18108343b: add rcx, rcx
    rcx = v4592;

    // 0x18108343e: lea r10, [rdi + rsi]
    r10 = v3751;

    // 0x181083442: mov r8, r10
    r8 = v4607;

    // 0x181083445: sub r10, rcx
    r10 = v4607;

    // 0x181083454: mov r13, qword ptr [rbp - 0x30]
    r13 = v2871;

    // 0x181083473: mov r12, rax
    r12 = v4646;

    // 0x1810834a5: mov r14, qword ptr [rbp - 0x20]
    r14 = v3627;

    // 0x1810834ac: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3631;

    // 0x1810834b0: mov rcx, rdi
    rcx = v4727;

    // 0x1810834db: add rcx, rdx
    rcx = v4759;

    // 0x1810834de: mov r9, rcx
    r9 = v4782;

    // 0x1810834eb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3159;

    // 0x1810834ef: and rcx, rsi
    rcx = t11;

    // 0x1810834f2: add rcx, rcx
    rcx = t12;

    // 0x1810834ff: add rax, rsi
    rax = t13;

    // 0x181083502: mov rdx, rax
    rdx = v4813;

    // 0x181083505: sub rax, rcx
    rax = t14;

    // 0x181083510: mov rcx, rsi
    rcx = v4794;

    // 0x181083513: mov r9, r12
    r9 = v4678;

    // 0x181083516: and rcx, r12
    rcx = t15;

    // 0x181083519: and rdx, r12
    rdx = t16;

    // 0x18108351c: mov r12, rsi
    r12 = v4794;

    // 0x18108351f: shr r12, 0x26
    r12 = t17;

    // 0x181083523: shr rsi, 0x25
    rsi = t18;

    // 0x181083527: and esi, 0x10d8f71
    rsi = t19;

    // 0x181083530: adc r12d, 0
    r12 = t20;

    // 0x181083534: and rax, r9
    rax = t21;

    // 0x18108353a: sbb r12d, esi
    r12 = t22;

    // 0x18108353d: add r12d, 0x286c7b8
    r12 = t23;

    // 0x181083544: shl r12, 0x26
    r12 = t24;

    // 0x181083548: or r12, rax
    r12 = t25;

    // 0x18108354b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3118;

    // 0x181083563: mov rcx, r14
    rcx = v4718;

    // 0x18108356c: mov r9, rsi
    r9 = v4956;

    // 0x18108358e: add rsi, rdx
    rsi = v5008;

    // 0x181083616: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t26;

    // 0x181083624: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2818;

    // 0x181083631: lea edi, [rcx + r8]
    rdi = t27;

    // 0x181083635: and edi, r15d
    rdi = t28;

    // 0x181083638: mov rax, r8
    rax = v5183;

    // 0x181083644: mov rdx, rcx
    rdx = v5177;

    // 0x181083647: shr rdx, 0x1e
    rdx = t29;

    // 0x181083650: seta sil
    rsi = t30;

    // 0x181083654: add edx, esi
    rdx = t31;

    // 0x181083656: add eax, edx
    rax = t31;

    // 0x181083658: and r15d, eax
    r15 = t32;

    // 0x18108365b: shl rax, 0x1e
    rax = t33;

    // 0x18108365f: or rdi, rax
    rdi = t34;

    // 0x181083666: shr rcx, 0x3c
    rcx = t35;

    // 0x18108366a: add cl, r8b
    rcx = v5295;

    // 0x181083670: seta al
    rax = t36;

    // 0x181083679: sete dl
    rdx = t37;

    // 0x18108367c: and sil, dl
    rsi = t38;

    // 0x18108367f: or sil, al
    rsi = t39;

    // 0x181083682: add sil, cl
    rsi = t40;

    // 0x18108368f: and r13, rdi
    r13 = t41;

    // 0x181083692: movzx eax, sil
    rax = t42;

    // 0x181083696: shl rax, 0x3c
    rax = t43;

    // 0x18108369a: or r13, rax
    r13 = t44;

    // 0x1810836a7: mov rdx, r13
    rdx = v5371;

    // 0x1810836aa: xor rdx, rax
    rdx = t45;

    // 0x1810836ad: imul rdx, rax
    rdx = t46;

    // 0x1810836b1: mov rcx, rdx
    rcx = v5389;

    // 0x1810836b4: shr rcx, 0x3c
    rcx = t47;

    // 0x1810836b8: mov r15, rdx
    r15 = v5389;

    // 0x1810836bb: shr r15, 0x20
    r15 = t48;

    // 0x1810836bf: shr r15, cl
    r15 = t49;

    // 0x1810836c2: xor r15, rdx
    r15 = t50;

    // 0x1810836cf: mov rdi, r13
    rdi = v5371;

    // 0x1810836d2: xor rdi, rdx
    rdi = t51;

    // 0x1810836d5: imul rdi, rdx
    rdi = t52;

    // 0x1810836d9: mov rcx, rdi
    rcx = v5436;

    // 0x1810836dc: shr rcx, 0x3c
    rcx = t53;

    // 0x1810836e0: mov rsi, rdi
    rsi = v5436;

    // 0x1810836e3: shr rsi, 0x20
    rsi = t54;

    // 0x1810836e7: shr rsi, cl
    rsi = t55;

    // 0x1810836ea: imul r15, rax
    r15 = t56;

    // 0x1810836ee: xor rsi, rdi
    rsi = t57;

    // 0x1810836f1: imul rsi, rdx
    rsi = t58;

    // 0x1810836f5: xor r15, rsi
    r15 = t59;

    // 0x181083704: xor rax, r15
    rax = t60;

    // 0x181083707: setne cl
    rcx = t61;

    // 0x18108371b: mov rdi, r13
    rdi = v5371;

    // 0x18108371e: xor rdi, rdx
    rdi = t62;

    // 0x181083721: imul rdi, rdx
    rdi = t63;

    // 0x181083725: mov rcx, rdi
    rcx = v5527;

    // 0x181083728: shr rcx, 0x3c
    rcx = t64;

    // 0x18108372c: mov rbx, rdi
    rbx = v5527;

    // 0x18108372f: shr rbx, 0x20
    rbx = t65;

    // 0x181083733: shr rbx, cl
    rbx = t66;

    // 0x181083736: xor rbx, rdi
    rbx = t67;

    // 0x181083739: imul rbx, rdx
    rbx = t68;

    // 0x18108373d: xor rbx, rsi
    rbx = t69;

    // 0x18108374c: xor rcx, rbx
    rcx = t70;

    // 0x18108374f: setne dl
    rdx = t71;

    // 0x18108375c: or rcx, rax
    rcx = t72;

    // 0x18108375f: sete r15b
    r15 = t73;

    // 0x18108376d: mov rdx, r13
    rdx = v5371;

    // 0x181083770: xor rdx, rax
    rdx = t74;

    // 0x181083773: imul rdx, rax
    rdx = t75;

    // 0x181083777: mov rcx, rdx
    rcx = v5630;

    // 0x18108377a: shr rcx, 0x3c
    rcx = t76;

    // 0x18108377e: mov rdi, rdx
    rdi = v5630;

    // 0x181083781: shr rdi, 0x20
    rdi = t77;

    // 0x181083785: shr rdi, cl
    rdi = t78;

    // 0x181083793: xor rdi, rdx
    rdi = t79;

    // 0x181083796: imul rdi, rax
    rdi = t80;

    // 0x18108379a: xor rdi, rsi
    rdi = t81;

    // 0x1810837ac: setne cl
    rcx = t82;

    // 0x1810837bb: sete al
    rax = t83;

    // 0x1810837be: and eax, r15d
    rax = t84;

    // 0x1810837c1: mov rdx, rax
    rdx = v5725;

    // 0x1810837f5: imul r9, rdx
    r9 = t85;

    // 0x1810837f9: add r9, r11
    r9 = t86;

    // 0x181083806: sub r11, r9
    r11 = v5747;

    // 0x181083809: add r11, rcx
    r11 = v5802;

    // 0x18108380c: mov r15, r14
    r15 = v5045;

    // 0x181083813: add r15, r9
    r15 = v5820;

    // 0x181083825: mov r14, qword ptr [rbp - 0x68]
    r14 = v3105;

    // 0x181083829: mov rdi, r14
    rdi = v5842;

    // 0x18108382c: xor rdi, rax
    rdi = t87;

    // 0x18108382f: imul rdi, rax
    rdi = t88;

    // 0x181083833: mov rcx, rdi
    rcx = v5853;

    // 0x181083836: shr rcx, 0x3c
    rcx = t89;

    // 0x18108383a: mov rdx, rdi
    rdx = v5853;

    // 0x18108383d: shr rdx, 0x20
    rdx = t90;

    // 0x181083841: shr rdx, cl
    rdx = t91;

    // 0x181083844: add r15, r11
    r15 = v5828;

    // 0x181083847: xor rdx, rdi
    rdx = t92;

    // 0x18108384a: imul rdx, rax
    rdx = t93;

    // 0x181083858: mov rax, r14
    rax = v5842;

    // 0x18108385b: xor rax, r11
    rax = t94;

    // 0x18108385e: imul rax, r11
    rax = t95;

    // 0x181083862: mov rcx, rax
    rcx = v5912;

    // 0x181083865: shr rcx, 0x3c
    rcx = t96;

    // 0x181083869: mov rdi, rax
    rdi = v5912;

    // 0x18108386c: shr rdi, 0x20
    rdi = t97;

    // 0x181083870: shr rdi, cl
    rdi = t98;

    // 0x181083873: xor rdi, rax
    rdi = t99;

    // 0x181083876: mov r10, rdi
    r10 = v5941;

    // 0x181083883: mov r8, r14
    r8 = v5842;

    // 0x181083886: xor r8, rdi
    r8 = t100;

    // 0x181083889: imul r8, rdi
    r8 = t101;

    // 0x18108388d: mov rcx, r8
    rcx = v5961;

    // 0x181083890: shr rcx, 0x3c
    rcx = t102;

    // 0x181083894: mov rax, r8
    rax = v5961;

    // 0x181083897: shr rax, 0x20
    rax = t103;

    // 0x18108389b: shr rax, cl
    rax = t104;

    // 0x18108389e: imul r10, r11
    r10 = t105;

    // 0x1810838a2: xor rax, r8
    rax = t106;

    // 0x1810838a5: imul rax, rdi
    rax = t107;

    // 0x1810838a9: xor rax, rdx
    rax = t108;

    // 0x1810838b6: mov r8, r14
    r8 = v5842;

    // 0x1810838b9: xor r8, rdi
    r8 = t109;

    // 0x1810838bc: imul r8, rdi
    r8 = t110;

    // 0x1810838c0: mov rcx, r8
    rcx = v6023;

    // 0x1810838c3: shr rcx, 0x3c
    rcx = t111;

    // 0x1810838c7: mov r9, r8
    r9 = v6023;

    // 0x1810838ca: shr r9, 0x20
    r9 = t112;

    // 0x1810838ce: shr r9, cl
    r9 = t113;

    // 0x1810838db: xor rcx, rax
    rcx = t114;

    // 0x1810838de: xor r9, r8
    r9 = t115;

    // 0x1810838e1: imul r9, rdi
    r9 = t116;

    // 0x1810838e5: xor r9, rdx
    r9 = t117;

    // 0x1810838f2: xor rax, r9
    rax = t118;

    // 0x1810838f5: xor r10, rdx
    r10 = t119;

    // 0x181083906: add r11, r10
    r11 = t120;

    // 0x18108390b: or rax, rcx
    rax = t121;

    // 0x18108390e: sete bl
    rbx = t122;

    // 0x18108391b: xor r14, rax
    r14 = t123;

    // 0x18108391e: imul r14, rax
    r14 = t124;

    // 0x181083922: mov rcx, r14
    rcx = v6141;

    // 0x181083925: shr rcx, 0x3c
    rcx = t125;

    // 0x181083929: mov rdi, r14
    rdi = v6141;

    // 0x18108392c: shr rdi, 0x20
    rdi = t126;

    // 0x181083930: shr rdi, cl
    rdi = t127;

    // 0x18108393a: mov r9, qword ptr [rbp - 0x58]
    r9 = v4831;

    // 0x181083942: xor rdi, r14
    rdi = t128;

    // 0x181083945: imul rdi, rax
    rdi = t129;

    // 0x181083949: xor rdi, rdx
    rdi = t130;

    // 0x181083959: mov rax, qword ptr [rbp - 0x88]
    rax = v5028;

    // 0x181083960: mov eax, dword ptr [rax + rcx]
    rax = t131;

    // 0x18108397d: sete al
    rax = t132;

    // 0x181083980: and eax, ebx
    rax = t133;

    // 0x181083986: imul r11, rax
    r11 = t134;

    // 0x18108398a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3627;

    // 0x181083991: mov rbx, qword ptr [rbp - 8]
    rbx = v5099;

    // 0x181083997: mov rdx, rax
    rdx = v6266;

    // 0x1810839a8: sub r14, r11
    r14 = t135;

    // 0x1810839b5: xor r13, rax
    r13 = t136;

    // 0x1810839b8: imul r13, rax
    r13 = t137;

    // 0x1810839bc: mov rcx, r13
    rcx = v6305;

    // 0x1810839bf: shr rcx, 0x3c
    rcx = t138;

    // 0x1810839c3: mov rdi, r13
    rdi = v6305;

    // 0x1810839c6: shr rdi, 0x20
    rdi = t139;

    // 0x1810839ca: shr rdi, cl
    rdi = t140;

    // 0x1810839d1: add r14, r11
    r14 = v6256;

    // 0x1810839d4: xor rdi, r13
    rdi = t141;

    // 0x1810839d7: imul rdi, rax
    rdi = t142;

    // 0x1810839db: xor rdi, rsi
    rdi = t143;

    // 0x1810839de: sub rdi, r14
    rdi = t144;

    // 0x1810839eb: add rax, rdi
    rax = t145;

    // 0x1810839ee: mov rdx, rax
    rdx = v6374;

    // 0x1810839fb: mov rax, r8
    rax = v6231;

    // 0x1810839fe: xor r8, rdi
    r8 = v6384;

    // 0x181083a05: mov rcx, r8
    rcx = v6395;

    // 0x181083a0c: mov rsi, r8
    rsi = v6395;

    // 0x181083a20: mov r10, rax
    r10 = v6386;

    // 0x181083a23: mov r11, rax
    r11 = v6386;

    // 0x181083a26: xor r10, r9
    r10 = v6424;

    // 0x181083a2d: mov rcx, r10
    rcx = v6437;

    // 0x181083a34: mov rax, r10
    rax = v6437;

    // 0x181083a66: mov r8, r11
    r8 = v6428;

    // 0x181083a69: xor r8, rsi
    r8 = v6504;

    // 0x181083a70: mov rcx, r8
    rcx = v6515;

    // 0x181083a77: mov r9, r8
    r9 = v6515;

    // 0x181083a98: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5725;

    // 0x181083a9c: mov r9, rbx
    r9 = v6264;

    // 0x181083aba: mov rdi, r11
    rdi = v6428;

    // 0x181083abd: xor rdi, rsi
    rdi = v6606;

    // 0x181083ac4: mov rcx, rdi
    rcx = v6617;

    // 0x181083acb: mov r8, rdi
    r8 = v6617;

    // 0x181083adf: mov r10, r9
    r10 = v6657;

    // 0x181083af8: mov r9, rsi
    r9 = v6690;

    // 0x181083b05: mov rdi, r11
    rdi = v6428;

    // 0x181083b08: mov rbx, r11
    rbx = v6428;

    // 0x181083b0b: xor rdi, rsi
    rdi = v6694;

    // 0x181083b12: mov rcx, rdi
    rcx = v6707;

    // 0x181083b19: mov r8, rdi
    r8 = v6707;

    // 0x181083b38: sub r8, r14
    r8 = t146;

    // 0x181083b3b: mov rax, rdx
    rax = v6593;

    // 0x181083b45: sub r8, rdx
    r8 = v6774;

    // 0x181083b52: add rdx, r8
    rdx = t147;

    // 0x181083b5f: mov r8, qword ptr [rbp - 0x50]
    r8 = v4198;

    // 0x181083b6a: mov rcx, r8
    rcx = v6824;

    // 0x181083b71: mov rdi, r8
    rdi = v6824;

    // 0x181083b91: mov r12, qword ptr [rbp - 0x30]
    r12 = v2871;

    // 0x181083b9f: add rsi, r14
    rsi = v6338;

    // 0x181083bac: sub r8, rsi
    r8 = t148;

    // 0x181083bba: add rsi, r8
    rsi = v6899;

    // 0x181083bbd: sub rdi, rsi
    rdi = t149;

    // 0x181083bca: mov rax, rbx
    rax = v6698;

    // 0x181083bcd: xor rbx, r11
    rbx = v6950;

    // 0x181083bd4: mov rcx, rbx
    rcx = v6961;

    // 0x181083bdb: mov r10, rbx
    r10 = v6961;

    // 0x181083bef: add r9, rdi
    r9 = t150;

    // 0x181083c03: mov r11, rax
    r11 = v6952;

    // 0x181083c06: xor r11, rdi
    r11 = v7011;

    // 0x181083c0d: mov rcx, r11
    rcx = v7022;

    // 0x181083c14: mov r15, r11
    r15 = v7022;

    // 0x181083c25: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4580;

    // 0x181083c53: mov r11, rax
    r11 = v6952;

    // 0x181083c56: xor r11, rdi
    r11 = v7112;

    // 0x181083c5d: mov rcx, r11
    rcx = v7123;

    // 0x181083c64: mov r15, r11
    r15 = v7123;

    // 0x181083c99: mov r15, rax
    r15 = v6952;

    // 0x181083ca0: xor r15, rdi
    r15 = v7196;

    // 0x181083ca7: mov rcx, r15
    rcx = v7218;

    // 0x181083cae: mov r12, r15
    r12 = v7218;

    // 0x181083ce0: xor rax, rdi
    rax = v7284;

    // 0x181083ce7: mov rcx, rax
    rcx = v7293;

    // 0x181083cee: mov r12, rax
    r12 = v7293;

    // 0x181083d08: sub r12, r14
    r12 = t151;

    // 0x181083d0b: sub r12, qword ptr [rbp - 0xa0]
    r12 = v7354;

    // 0x181083d12: sub r12, rdx
    r12 = v7362;

    // 0x181083d15: sub r12, r8
    r12 = v7370;

    // 0x181083d18: sub r12, r9
    r12 = v7378;

    // 0x181083d25: add rax, r12
    rax = t152;

    // 0x181083d28: add rsi, qword ptr [rbp - 0x108]
    rsi = t153;

    // 0x181083d2f: add rsi, r9
    rsi = v7404;

    // 0x181083d3c: add rcx, rsi
    rcx = t154;

    // 0x181083d43: add rcx, rax
    rcx = v7422;

    // 0x181083d4a: mov r14, qword ptr [rbp - 0x50]
    r14 = v6917;

    // 0x181083d4e: mov rax, r14
    rax = v7453;

    // 0x181083d51: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2992;

    // 0x181083d6a: add rcx, rdx
    rcx = v7457;

    // 0x181083d77: imul rsi, rdx
    rsi = t155;

    // 0x181083d89: add rsi, rdx
    rsi = v7479;

    // 0x181083d8c: mov r11, qword ptr [rbp - 0x38]
    r11 = v7064;

    // 0x181083d94: add rcx, rsi
    rcx = v7469;

    // 0x181083d97: sub rdx, rsi
    rdx = v7485;

    // 0x181083da2: add rdx, rcx
    rdx = v7503;

    // 0x181083db1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6952;

    // 0x181083de8: mov r9, r8
    r9 = v7653;

    // 0x181083def: or rsi, r9
    rsi = v7663;

    // 0x181083e31: or rsi, r8
    rsi = v7768;

    // 0x181083e34: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6266;

    // 0x181083e38: or rdx, qword ptr [rbp - 0x10]
    rdx = v6238;

    // 0x181083e43: mov r8, qword ptr [rbp - 0x80]
    r8 = v3027;

    // 0x181083e47: sub r8, rsi
    r8 = v7811;

    // 0x181083e4a: mov rax, r8
    rax = v7813;

    // 0x181083e4d: imul rax, rdx
    rax = t156;

    // 0x181083e7e: mov rdi, r9
    rdi = v7857;

    // 0x181083e81: sub rdi, rsi
    rdi = v7876;

    // 0x181083e84: lea r9, [rax + rsi]
    r9 = v7823;

    // 0x181083e88: sub rdi, rax
    rdi = t157;

    // 0x181083e8b: sub r8, rax
    r8 = t158;

    // 0x181083e93: add r9, rdi
    r9 = v7886;

    // 0x181083e96: sub r8, rdi
    r8 = v7896;

    // 0x181083e99: mov rsi, r11
    rsi = v7497;

    // 0x181083e9c: or rsi, r14
    rsi = v7453;

    // 0x181083e9f: or rsi, r13
    rsi = v7329;

    // 0x181083ea6: or rsi, qword ptr [rbp - 8]
    rsi = v6738;

    // 0x181083eae: add r8, r9
    r8 = v7908;

    // 0x181083eb1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3172;

    // 0x181083eb8: mov edi, eax
    rdi = t159;

    // 0x181083eba: mov r9, qword ptr [rbp - 0x60]
    r9 = v3159;

    // 0x181083ebe: and edi, r9d
    rdi = t160;

    // 0x181083ec1: add edi, edi
    rdi = t161;

    // 0x181083ec3: lea edx, [rax + r9]
    rdx = t162;

    // 0x181083ec7: mov r10, r9
    r10 = v7975;

    // 0x181083eca: mov r14, rax
    r14 = v7970;

    // 0x181083ecd: mov eax, edx
    rax = t162;

    // 0x181083ecf: sub edx, edi
    rdx = t163;

    // 0x181083ed1: shr r9, 0x17
    r9 = t164;

    // 0x181083ed5: mov rdi, r14
    rdi = v7999;

    // 0x181083ed8: shr rdi, 0x17
    rdi = t165;

    // 0x181083edc: and edi, r9d
    rdi = t166;

    // 0x181083edf: mov ebx, r14d
    rbx = t167;

    // 0x181083ee2: and ebx, ecx
    rbx = t168;

    // 0x181083ee4: and eax, ecx
    rax = t169;

    // 0x181083ee6: and edx, ecx
    rdx = t170;

    // 0x181083ee8: mov r9, r10
    r9 = v7997;

    // 0x181083eeb: mov r13, r10
    r13 = v7997;

    // 0x181083eee: shr r9, 0x18
    r9 = t171;

    // 0x181083ef2: mov r11, r14
    r11 = v7999;

    // 0x181083ef5: shr r11, 0x18
    r11 = t172;

    // 0x181083ef9: mov r12d, r11d
    r12 = t173;

    // 0x181083efc: and r12d, ecx
    r12 = t174;

    // 0x181083eff: add r11d, r9d
    r11 = t175;

    // 0x181083f07: seta r10b
    r10 = t176;

    // 0x181083f0f: seta bl
    rbx = t177;

    // 0x181083f12: add r11d, r10d
    r11 = t178;

    // 0x181083f15: mov r15d, r11d
    r15 = t178;

    // 0x181083f18: and r15d, ecx
    r15 = t179;

    // 0x181083f1b: sub r11d, edi
    r11 = t180;

    // 0x181083f1e: sub r11d, ebx
    r11 = t181;

    // 0x181083f21: and ecx, r11d
    rcx = t182;

    // 0x181083f24: shl r11, 0x18
    r11 = t183;

    // 0x181083f28: or rdx, r11
    rdx = t184;

    // 0x181083f2b: mov r11, r14
    r11 = v7999;

    // 0x181083f2e: shr r14, 0x2f
    r14 = t185;

    // 0x181083f32: mov rax, r13
    rax = v8065;

    // 0x181083f35: shr rax, 0x2f
    rax = t186;

    // 0x181083f39: and r14d, eax
    r14 = t187;

    // 0x181083f3c: mov rax, r11
    rax = v8196;

    // 0x181083f3f: shr rax, 0x30
    rax = t188;

    // 0x181083f43: mov r11, r13
    r11 = v8065;

    // 0x181083f46: shr r11, 0x30
    r11 = t189;

    // 0x181083f50: seta r13b
    r13 = t190;

    // 0x181083f54: add r9d, r10d
    r9 = t191;

    // 0x181083f61: sete r12b
    r12 = t192;

    // 0x181083f65: and r12d, r10d
    r12 = t193;

    // 0x181083f68: or r12d, r13d
    r12 = t194;

    // 0x181083f71: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x181083f78: mov r10, qword ptr [rbp - 0x30]
    r10 = v7434;

    // 0x181083f7f: mov r10, qword ptr [rbp - 0x98]
    r10 = v7534;

    // 0x181083f8e: mov r8, rcx
    r8 = v8313;

    // 0x181083f91: seta r9b
    r9 = t195;

    // 0x181083f95: add edi, ebx
    rdi = t196;

    // 0x181083f97: neg edi
    rdi = t197;

    // 0x181083fa1: sete cl
    rcx = t198;

    // 0x181083fa4: and ecx, ebx
    rcx = t199;

    // 0x181083fa6: or ecx, r9d
    rcx = t200;

    // 0x181083fa9: add ecx, r14d
    rcx = t201;

    // 0x181083fac: add r11d, eax
    r11 = t202;

    // 0x181083faf: add r11d, r12d
    r11 = t203;

    // 0x181083fb2: sub r11d, ecx
    r11 = t204;

    // 0x181083fb5: mov rdi, rdx
    rdi = v8189;

    // 0x181083fc2: and rdi, rax
    rdi = t205;

    // 0x181083fc5: shl r11, 0x30
    r11 = t206;

    // 0x181083fc9: or rdi, r11
    rdi = t207;

    // 0x181083fcc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3053;

    // 0x181083fd3: sub rdx, rdi
    rdx = t208;

    // 0x181083fd6: mov rax, rdx
    rax = v8469;

    // 0x181083fd9: mov r14, qword ptr [rbp - 0x90]
    r14 = v7793;

    // 0x181083fe0: imul rax, r14
    rax = t209;

    // 0x181083fe4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x181083feb: sub rcx, rdi
    rcx = t210;

    // 0x181083ff5: sub rcx, rax
    rcx = t211;

    // 0x181083ff8: sub rdx, rax
    rdx = t212;

    // 0x181083ffb: add rax, rdi
    rax = t213;

    // 0x181083ffe: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6575;

    // 0x181084006: add rax, rcx
    rax = v8522;

    // 0x181084009: sub rdx, rcx
    rdx = v8514;

    // 0x181084010: add rdx, rax
    rdx = v8536;

    // 0x181084021: mov r9, qword ptr [rbp - 0x20]
    r9 = v3627;

    // 0x181084028: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3066;

    // 0x18108402c: sub rdi, rax
    rdi = t214;

    // 0x181084039: add rdi, rdx
    rdi = t215;

    // 0x18108403c: mov rsi, r14
    rsi = v8479;

    // 0x18108403f: imul rsi, rdi
    rsi = t216;

    // 0x181084043: add rax, rsi
    rax = t217;

    // 0x181084046: mov r11, qword ptr [rbp - 0x58]
    r11 = v6952;

    // 0x18108404a: mov rcx, r11
    rcx = v8620;

    // 0x18108404d: sub rcx, rax
    rcx = t218;

    // 0x181084050: add rcx, rdx
    rcx = t219;

    // 0x181084057: add rsi, rcx
    rsi = v8608;

    // 0x18108405a: sub rdi, rsi
    rdi = t220;

    // 0x18108405d: mov r15, qword ptr [rbp - 8]
    r15 = v6738;

    // 0x181084061: mov rdx, r15
    rdx = v8660;

    // 0x181084064: mov r13, qword ptr [rbp - 0x50]
    r13 = v6917;

    // 0x181084068: or rdx, r13
    rdx = v8664;

    // 0x181084080: sub rdx, rax
    rdx = t221;

    // 0x181084083: add rax, rcx
    rax = v8612;

    // 0x181084086: add rax, rdi
    rax = v8705;

    // 0x181084089: sub rdx, rdi
    rdx = v8697;

    // 0x18108408c: sub rdx, rcx
    rdx = v8721;

    // 0x181084099: sub rcx, rax
    rcx = t222;

    // 0x1810840a1: sub rdx, rcx
    rdx = v8729;

    // 0x1810840ae: add rsi, rdx
    rsi = t223;

    // 0x1810840b1: add rcx, rax
    rcx = v8713;

    // 0x1810840be: add rax, rcx
    rax = t224;

    // 0x1810840c6: add rax, rsi
    rax = v8779;

    // 0x1810840dd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3079;

    // 0x1810840e4: sub rax, rdx
    rax = v8812;

    // 0x1810840f9: add rcx, rdx
    rcx = v8819;

    // 0x18108410d: mov rdi, r9
    rdi = v8577;

    // 0x181084135: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3120;

    // 0x181084139: imul r9, rsi
    r9 = t225;

    // 0x18108413d: sub rsi, r11
    rsi = v8909;

    // 0x181084140: mov rcx, r14
    rcx = v8479;

    // 0x181084143: imul rcx, rsi
    rcx = t226;

    // 0x181084147: add r11, rcx
    r11 = v8925;

    // 0x18108414e: mov rax, qword ptr [rbp - 0x18]
    rax = v3118;

    // 0x181084152: sub rax, r11
    rax = t227;

    // 0x181084155: add r10, rax
    r10 = t228;

    // 0x18108415c: mov r8, rbx
    r8 = v8530;

    // 0x18108415f: add rcx, r10
    rcx = v8925;

    // 0x181084162: sub rsi, rcx
    rsi = t229;

    // 0x18108418a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3159;

    // 0x18108418e: sub rcx, rax
    rcx = t230;

    // 0x18108419b: add rax, rcx
    rax = t231;

    // 0x1810841ac: mov rax, qword ptr [rbp - 0x40]
    rax = v6088;

    // 0x1810841b0: sub r12, rax
    r12 = t232;

    // 0x1810841b3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6266;

    // 0x1810841bb: add r12, rax
    r12 = v9062;

    // 0x1810841c8: sub rax, r12
    rax = t233;

    // 0x1810841d6: add rax, r12
    rax = v9078;

    // 0x1810841d9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6864;

    // 0x1810841e0: sub rcx, rax
    rcx = t234;

    // 0x1810841ed: add rdx, rcx
    rdx = t235;

    // 0x181084216: imul rcx, qword ptr [rbp - 0x10]
    rcx = t236;

    // 0x181084225: add rax, rcx
    rax = t237;

    // 0x181084230: sub rcx, rax
    rcx = v9161;

    // 0x18108423d: add rax, rcx
    rax = t238;

    // 0x181084248: sub rcx, rax
    rcx = v9190;

    // 0x181084255: add rax, rcx
    rax = t239;

    // 0x18108425c: mov r8, rax
    r8 = v9241;

    // 0x181084268: mov r15, qword ptr [rbp - 0x48]
    r15 = v8666;

    // 0x181084271: sub r9, qword ptr [rbp - 0x70]
    r9 = t240;

    // 0x181084275: sub r9, r15
    r9 = v9266;

    // 0x181084278: sub r9, r10
    r9 = v9274;

    // 0x18108427b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7064;

    // 0x181084294: imul rax, qword ptr [rbp - 0x88]
    rax = t241;

    // 0x18108429c: sub rax, qword ptr [rbp - 0xe8]
    rax = t242;

    // 0x1810842b1: sub rsi, qword ptr [rbp - 0xc8]
    rsi = v9325;

    // 0x1810842c7: sub rcx, r8
    rcx = v9223;

    // 0x1810842d4: add rdx, rcx
    rdx = t243;

    // 0x1810842df: sub rcx, rdx
    rcx = v9354;

    // 0x1810842ec: add rdx, rcx
    rdx = t244;

    // 0x1810842fa: mov r8, qword ptr [rbp - 0x78]
    r8 = v7329;

    // 0x1810842fe: or rdi, r8
    rdi = v9420;

    // 0x181084307: or rbx, qword ptr [rbp - 0x100]
    rbx = v2839;

    // 0x18108430e: or rbx, rdi
    rbx = v9438;

    // 0x181084311: imul rbx, qword ptr [rbp - 0x60]
    rbx = v9041;

    // 0x181084316: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9010;

    // 0x18108431d: add rbx, r13
    rbx = t245;

    // 0x181084320: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3092;

    // 0x181084327: sub r13, rdx
    r13 = t246;

    // 0x18108432f: add r13, rdx
    r13 = v9466;

    // 0x181084332: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x181084340: add r10, qword ptr [rbp - 0x70]
    r10 = v8929;

    // 0x181084344: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8980;

    // 0x181084348: sub rdx, r15
    rdx = v9509;

    // 0x18108434b: add r10, r15
    r10 = v9501;

    // 0x18108434e: mov r15, qword ptr [rbp - 0x110]
    r15 = v9292;

    // 0x181084355: sub rdx, r15
    rdx = v9511;

    // 0x181084358: add r10, r15
    r10 = v9519;

    // 0x18108435f: add r10, rdx
    r10 = v9537;

    // 0x181084369: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3133;

    // 0x181084370: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6216;

    // 0x181084377: sub rdx, r10
    rdx = t247;

    // 0x18108437a: add r10, rax
    r10 = v9568;

    // 0x18108437d: sub rdx, rax
    rdx = v9572;

    // 0x181084384: mov r13, r8
    r13 = v9420;

    // 0x181084387: add rdx, r10
    rdx = v9580;

    // 0x181084391: mov rax, qword ptr [rbp - 0x160]
    rax = v3146;

    // 0x181084398: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6952;

    // 0x1810843a3: add rdx, rax
    rdx = v9621;

    // 0x1810843ad: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2805;

    // 0x1810843b4: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7836;

    // 0x1810843bb: sub r10, r8
    r10 = t248;

    // 0x1810843c8: add rax, r10
    rax = t249;

    // 0x1810843cb: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5503;

    // 0x1810843d2: or rdx, qword ptr [rbp - 0x138]
    rdx = t250;

    // 0x1810843d9: mov r10, qword ptr [rbp - 0x128]
    r10 = v5590;

    // 0x1810843e0: or r10, rdx
    r10 = t251;

    // 0x1810843e3: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5707;

    // 0x1810843ea: or rdx, r10
    rdx = t252;

    // 0x1810843f0: mov r15, qword ptr [rbp - 8]
    r15 = v6738;

    // 0x1810843f4: or rdx, r15
    rdx = v9698;

    // 0x1810843f7: imul rdx, rax
    rdx = t253;

    // 0x1810843fb: sub r11, rdx
    r11 = t254;

    // 0x181084408: add r10, r11
    r10 = t255;

    // 0x18108440b: sub rax, rdx
    rax = t256;

    // 0x18108440e: add rdx, qword ptr [rbp - 0xb0]
    rdx = t257;

    // 0x181084415: mov r8, qword ptr [rbp - 0x50]
    r8 = v6917;

    // 0x18108441d: sub rax, r10
    rax = v9744;

    // 0x181084420: add rdx, r10
    rdx = v9752;

    // 0x181084427: add rdx, rax
    rdx = v9774;

    // 0x181084438: mov rax, qword ptr [rbp - 0xc8]
    rax = v2818;

    // 0x18108443f: sub r14, rax
    r14 = v9150;

    // 0x181084442: add rax, rsi
    rax = v9335;

    // 0x181084445: sub r14, rsi
    r14 = v9818;

    // 0x181084459: add rsi, rax
    rsi = v9826;

    // 0x181084463: mov rax, r8
    rax = v9760;

    // 0x181084466: or rax, qword ptr [rbp - 0x68]
    rax = v6266;

    // 0x18108446a: or rax, rdi
    rax = v9422;

    // 0x18108446d: mov rdx, r15
    rdx = v9713;

    // 0x181084470: or rdx, qword ptr [rbp - 0x28]
    rdx = v6575;

    // 0x181084474: or rdx, rax
    rdx = v9884;

    // 0x181084477: mov rax, qword ptr [rbp - 0xe0]
    rax = v3172;

    // 0x18108447e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8460;

    // 0x181084485: sub rax, rsi
    rax = t258;

    // 0x18108448c: add rdx, rsi
    rdx = v9909;

    // 0x181084496: mov rax, qword ptr [rbp - 0x148]
    rax = v4430;

    // 0x1810844a4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4532;

    // 0x1810844ae: mov rax, qword ptr [rbp - 0x150]
    rax = v4321;

    // 0x1810844b8: or rax, r13
    rax = v9962;

    // 0x1810844bb: mov rdx, rax
    rdx = v9969;

    // 0x1810844c8: imul rax, rdx
    rax = v9978;

    // 0x1810844e8: add r12, qword ptr [rbp - 0x108]
    r12 = t259;

    // 0x1810844ef: add r12, qword ptr [rbp - 0xb8]
    r12 = v10009;

    // 0x181084500: add rax, r12
    rax = t260;

    // 0x181084503: add rax, qword ptr [rbp - 0x90]
    rax = v10027;

    // 0x18108451b: imul rax, qword ptr [rbp - 0x10]
    rax = t261;

    // 0x181084520: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9405;

    // 0x181084527: sub rcx, rsi
    rcx = v9387;

    // 0x181084534: add rdx, rcx
    rdx = t262;

    // 0x18108453b: add rax, qword ptr [rbp - 0x158]
    rax = t263;

    // 0x181084542: add rax, qword ptr [rbp - 0x20]
    rax = v10084;

    // 0x181084546: add rax, qword ptr [rbp - 0x40]
    rax = v10092;

    // 0x18108454a: add rax, qword ptr [rbp - 0xa8]
    rax = v10100;

    // 0x181084551: add rax, qword ptr [rbp - 0x48]
    rax = v10108;

    // 0x181084555: add rax, rsi
    rax = v10116;

    // 0x181084558: add rax, rdx
    rax = v10124;

    // 0x181084565: add rcx, rax
    rcx = t264;

    // 0x181084568: add rcx, qword ptr [rbp - 0x30]
    rcx = t265;

    // 0x18108456c: mov r12, r9
    r12 = v9488;

    // 0x181084576: pop rbp
    rbp = v2057;

    // 0x1803cfb7f: mov rsp, r12
    rsp = v10158;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8328;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7962;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8556;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8791;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8843;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9480;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9549;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9602;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9637;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9786;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9458;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9856;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9923;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9994;

    // 0x180185f47: mov rsi, r9
    rsi = v10214;

    // 0x180185f4a: mov rdi, rcx
    rdi = v10200;

    // 0x180185f57: mov r15, rcx
    r15 = v10200;

    // 0x180185f5a: imul r15, r14
    r15 = t266;

    // 0x180185f5e: mov r13, r15
    r13 = v10364;

    // 0x180185f61: shr r13, 0x20
    r13 = t267;

    // 0x180185f65: mov rbx, r15
    rbx = v10364;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t268;

    // 0x180185f6c: mov r12, r13
    r12 = v10370;

    // 0x180185f6f: mov ecx, ebx
    rcx = t269;

    // 0x180185f71: shr r12, cl
    r12 = t270;

    // 0x180185f74: xor r12, r15
    r12 = t271;

    // 0x180185f77: imul r12, r14
    r12 = t272;

    // 0x180185f7b: xor r12, rdi
    r12 = t273;

    // 0x180185f7e: shl rsi, 9
    rsi = t274;

    // 0x180185f82: or rsi, r8
    rsi = t275;

    // 0x180185f97: mov ecx, ebx
    rcx = t276;

    // 0x180185f99: shr r13, cl
    r13 = t277;

    // 0x180185f9c: xor r15, r13
    r15 = t278;

    // 0x180185f9f: imul r15, r14
    r15 = t279;

    // 0x180185fa3: xor r15, rdi
    r15 = t280;

    // 0x180185fb0: imul rax, r12
    rax = t281;

    // 0x180185fbb: neg rax
    rax = t282;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t283;

    // 0x180185fd7: neg rax
    rax = t284;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t285;

    // 0x180185ff3: neg rax
    rax = t286;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t287;

    // 0x18018600f: neg rax
    rax = t288;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t289;

    // 0x18018602e: xor r8, rdi
    r8 = t290;

    // 0x180186031: xor r8, rax
    r8 = t291;

    // 0x18018603e: imul rax, r12
    rax = t292;

    // 0x180186049: sub r9, rax
    r9 = t293;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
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
    *(uint8_t*)0x7fff001fee7f = t301;
    *(uint8_t*)0x7fff001fee7e = t302;
    *(uint8_t*)0x7fff001fee7d = t303;
    *(uint8_t*)0x7fff001fee7c = t304;
    *(uint8_t*)0x7fff001fee7b = t305;
    *(uint8_t*)0x7fff001fee7a = t306;
    *(uint8_t*)0x7fff001fee79 = t307;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001feebf = t315;
    *(uint8_t*)0x7fff001feebe = t316;
    *(uint8_t*)0x7fff001feebd = t317;
    *(uint8_t*)0x7fff001feebc = t318;
    *(uint8_t*)0x7fff001feebb = t319;
    *(uint8_t*)0x7fff001feeba = t320;
    *(uint8_t*)0x7fff001feeb9 = t321;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t322;
    *(uint8_t*)0x7fff001feec6 = t323;
    *(uint8_t*)0x7fff001feec5 = t324;
    *(uint8_t*)0x7fff001feec4 = t325;
    *(uint8_t*)0x7fff001feec3 = t326;
    *(uint8_t*)0x7fff001feec2 = t327;
    *(uint8_t*)0x7fff001feec1 = t328;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t329;
    *(uint8_t*)0x7fff001feee6 = t330;
    *(uint8_t*)0x7fff001feee5 = t331;
    *(uint8_t*)0x7fff001feee4 = t332;
    *(uint8_t*)0x7fff001feee3 = t333;
    *(uint8_t*)0x7fff001feee2 = t334;
    *(uint8_t*)0x7fff001feee1 = t335;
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
    *(uint8_t*)0x7fff001feeff = t336;
    *(uint8_t*)0x7fff001feefe = t337;
    *(uint8_t*)0x7fff001feefd = t338;
    *(uint8_t*)0x7fff001feefc = t339;
    *(uint8_t*)0x7fff001feefb = t340;
    *(uint8_t*)0x7fff001feefa = t341;
    *(uint8_t*)0x7fff001feef9 = t342;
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
    *(uint8_t*)0x7fff001fef0f = t343;
    *(uint8_t*)0x7fff001fef0e = t344;
    *(uint8_t*)0x7fff001fef0d = t345;
    *(uint8_t*)0x7fff001fef0c = t346;
    *(uint8_t*)0x7fff001fef0b = t347;
    *(uint8_t*)0x7fff001fef0a = t348;
    *(uint8_t*)0x7fff001fef09 = t349;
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
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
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
    *(uint8_t*)0x7fff001fef7f = t364;
    *(uint8_t*)0x7fff001fef7e = t365;
    *(uint8_t*)0x7fff001fef7d = t366;
    *(uint8_t*)0x7fff001fef7c = t367;
    *(uint8_t*)0x7fff001fef7b = t368;
    *(uint8_t*)0x7fff001fef7a = t369;
    *(uint8_t*)0x7fff001fef79 = t370;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t371;
    *(uint8_t*)0x7fff001fefbe = t372;
    *(uint8_t*)0x7fff001fefbd = t373;
    *(uint8_t*)0x7fff001fefbc = t374;
    *(uint8_t*)0x7fff001fefbb = t375;
    *(uint8_t*)0x7fff001fefba = t376;
    *(uint8_t*)0x7fff001fefb9 = t377;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1a69: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d2c3a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d2c3b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181082e6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181082e7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xd6;
    *(uint8_t*)0x7fff001fed2d = 0x3b;
    *(uint8_t*)0x7fff001fed2c = 0xf5;
    *(uint8_t*)0x7fff001fed2b = 0xc6;
    *(uint8_t*)0x7fff001fed2a = 0xe2;
    *(uint8_t*)0x7fff001fed29 = 0xb8;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x181082e8d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t378;
    *(uint8_t*)0x7fff001fed3e = t379;
    *(uint8_t*)0x7fff001fed3d = t380;
    *(uint8_t*)0x7fff001fed3c = t381;
    *(uint8_t*)0x7fff001fed3b = t382;
    *(uint8_t*)0x7fff001fed3a = t383;
    *(uint8_t*)0x7fff001fed39 = t384;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x181082eb0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8fd0a49536e2c915;

    // 0x181082eb6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2839;

    // 0x181082ec9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8fd0a49536e2c916;

    // 0x181082eed: cmp rax, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x181082ef0: adc edx, 0
    *(bytes<0>*)<sym> = t386;

    // 0x181082f15: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x181082f23: cmp rdx, rcx
    *(bytes<0>*)<sym> = v2970;

    // 0x181082f2b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t387;
    *(uint8_t*)0x7fff001fed86 = t388;
    *(uint8_t*)0x7fff001fed85 = t389;
    *(uint8_t*)0x7fff001fed84 = t390;
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint64_t*)0x7fff001fed80 = v2992;

    // 0x181082f41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t394;
    *(uint8_t*)0x7fff001fedb6 = t395;
    *(uint8_t*)0x7fff001fedb5 = t396;
    *(uint8_t*)0x7fff001fedb4 = t397;
    *(uint8_t*)0x7fff001fedb3 = t398;
    *(uint8_t*)0x7fff001fedb2 = t399;
    *(uint8_t*)0x7fff001fedb1 = t400;
    *(uint64_t*)0x7fff001fedb0 = v3027;

    // 0x181082f4a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3040;

    // 0x181082f56: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v3053;

    // 0x181082f65: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v3066;

    // 0x181082f71: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x181082f80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t415;
    *(uint8_t*)0x7fff001fed46 = t416;
    *(uint8_t*)0x7fff001fed45 = t417;
    *(uint8_t*)0x7fff001fed44 = t418;
    *(uint8_t*)0x7fff001fed43 = t419;
    *(uint8_t*)0x7fff001fed42 = t420;
    *(uint8_t*)0x7fff001fed41 = t421;
    *(uint64_t*)0x7fff001fed40 = v3092;

    // 0x181082f8f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = v3105;

    // 0x181082fa3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t429;
    *(uint8_t*)0x7fff001fedc6 = t430;
    *(uint8_t*)0x7fff001fedc5 = t431;
    *(uint8_t*)0x7fff001fedc4 = t432;
    *(uint8_t*)0x7fff001fedc3 = t433;
    *(uint8_t*)0x7fff001fedc2 = t434;
    *(uint8_t*)0x7fff001fedc1 = t435;
    *(uint64_t*)0x7fff001fedc0 = v3120;

    // 0x181082faf: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v3133;

    // 0x181082fbe: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3146;

    // 0x181082fcd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v3159;

    // 0x181082fd9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v3172;

    // 0x181082fe8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3185;

    // 0x181082ff2: mov qword ptr [rax + r9], rsi
    *(uint64_t*)0x7fff001fed60 = v3020;

    // 0x181083009: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3118;

    // 0x181083041: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v3274;

    // 0x181083080: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v3335;

    // 0x1810830bf: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v3396;

    // 0x1810830fe: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed60 = v3457;

    // 0x18108310f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3235;

    // 0x18108314f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2871;

    // 0x181083153: mov qword ptr [rdx + r10], rax
    *(uint64_t*)0x7fff001fed60 = v3549;

    // 0x181083197: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3631;

    // 0x181083218: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3794;

    // 0x18108323d: cmp dil, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x181083248: cmp r14b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x181083254: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x181083267: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3627;

    // 0x181083280: cmp r13b, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x181083290: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x18108329a: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810832d8: cmp r11, 1
    *(bytes<0>*)<sym> = 0x3d351a50ab;

    // 0x1810832e9: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x181083367: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4321;

    // 0x181083378: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4198;

    // 0x1810833a1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4283;

    // 0x1810833b7: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4430;

    // 0x1810833ff: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe60e9a24785b7553;

    // 0x181083406: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4532;

    // 0x181083469: cmp r8, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181083476: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810834d3: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4580;

    // 0x18108350c: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4831;

    // 0x181083527: and esi, 0x10d8f71
    *(bytes<0>*)<sym> = t457;

    // 0x18108352d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x181083530: adc r12d, 0
    *(bytes<0>*)<sym> = t459;

    // 0x181083537: cmp rdx, rax
    *(bytes<0>*)<sym> = t460;

    // 0x18108353a: sbb r12d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x18108353d: add r12d, 0x286c7b8
    *(bytes<0>*)<sym> = t462;

    // 0x18108356f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4956;

    // 0x181083595: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5028;

    // 0x1810835b5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbd8400bedef6e593;

    // 0x1810835bb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5069;

    // 0x1810835ce: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbd8400bedef6e594;

    // 0x1810835d4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5099;

    // 0x181083612: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5158;

    // 0x181083631: lea edi, [rcx + r8]
    *(bytes<0>*)<sym> = t463;

    // 0x181083635: and edi, r15d
    *(bytes<0>*)<sym> = t464;

    // 0x18108364d: cmp r13d, edi
    *(bytes<0>*)<sym> = t465;

    // 0x181083654: add edx, esi
    *(bytes<0>*)<sym> = t466;

    // 0x181083658: and r15d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x18108366d: cmp ebx, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x181083673: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t469;

    // 0x181083692: movzx eax, sil
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x18108370a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5503;

    // 0x181083752: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5590;

    // 0x18108378f: mov qword ptr [r11 + rcx], r10
    *(uint64_t*)0x7fff001fed60 = v4708;

    // 0x1810837a9: cmp rdi, rax
    *(bytes<0>*)<sym> = t472;

    // 0x1810837af: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5707;

    // 0x1810837be: and eax, r15d
    *(bytes<0>*)<sym> = t473;

    // 0x1810837c4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t474;
    *(uint8_t*)0x7fff001fee0e = t475;
    *(uint8_t*)0x7fff001fee0d = t476;
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint8_t*)0x7fff001fee0b = t478;
    *(uint8_t*)0x7fff001fee0a = t479;
    *(uint8_t*)0x7fff001fee09 = t480;
    *(uint64_t*)0x7fff001fee08 = v5725;

    // 0x1810838f8: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t481;
    *(uint8_t*)0x7fff001fedf6 = t482;
    *(uint8_t*)0x7fff001fedf5 = t483;
    *(uint8_t*)0x7fff001fedf4 = t484;
    *(uint8_t*)0x7fff001fedf3 = t485;
    *(uint8_t*)0x7fff001fedf2 = t486;
    *(uint8_t*)0x7fff001fedf1 = t487;
    *(uint64_t*)0x7fff001fedf0 = v6088;

    // 0x18108393e: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001fed67 = t488;
    *(uint8_t*)0x7fff001fed66 = t489;
    *(uint8_t*)0x7fff001fed65 = t490;
    *(uint8_t*)0x7fff001fed64 = t491;
    *(uint8_t*)0x7fff001fed63 = t492;
    *(uint8_t*)0x7fff001fed62 = t493;
    *(uint8_t*)0x7fff001fed61 = t494;
    *(uint64_t*)0x7fff001fed60 = v4945;

    // 0x181083956: cmp rdi, rax
    *(bytes<0>*)<sym> = t495;

    // 0x181083960: mov eax, dword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t496;

    // 0x181083963: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t497;
    *(uint8_t*)0x7fff001fedae = t498;
    *(uint8_t*)0x7fff001fedad = t499;
    *(uint8_t*)0x7fff001fedac = t500;
    *(uint8_t*)0x7fff001fedab = t492;
    *(uint8_t*)0x7fff001fedaa = t493;
    *(uint8_t*)0x7fff001feda9 = t494;
    *(uint64_t*)0x7fff001feda8 = v6216;

    // 0x181083980: and eax, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x181083982: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t502;
    *(uint8_t*)0x7fff001fee26 = t503;
    *(uint8_t*)0x7fff001fee25 = t504;
    *(uint8_t*)0x7fff001fee24 = t505;
    *(uint8_t*)0x7fff001fee23 = t506;
    *(uint8_t*)0x7fff001fee22 = t507;
    *(uint8_t*)0x7fff001fee21 = t508;
    *(uint64_t*)0x7fff001fee20 = v6238;

    // 0x18108399a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6266;

    // 0x181083aa2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6575;

    // 0x181083af1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x55a464232f373223;

    // 0x181083b2a: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6738;

    // 0x181083b3e: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6593;

    // 0x181083b86: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6864;

    // 0x181083bb2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6917;

    // 0x181083c2c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7064;

    // 0x181083c43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2cd88da88d930844;

    // 0x181083c88: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdf4b6e4a6f74a99d;

    // 0x181083c9c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6952;

    // 0x181083ccf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x104aa4a20abb242e;

    // 0x181083d46: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t509;
    *(uint8_t*)0x7fff001fee06 = t510;
    *(uint8_t*)0x7fff001fee05 = t511;
    *(uint8_t*)0x7fff001fee04 = t512;
    *(uint8_t*)0x7fff001fee03 = t513;
    *(uint8_t*)0x7fff001fee02 = t514;
    *(uint8_t*)0x7fff001fee01 = t515;
    *(uint64_t*)0x7fff001fee00 = v7434;

    // 0x181083d9e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7329;

    // 0x181083da5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t516;
    *(uint8_t*)0x7fff001fed9e = t517;
    *(uint8_t*)0x7fff001fed9d = t518;
    *(uint8_t*)0x7fff001fed9c = t519;
    *(uint8_t*)0x7fff001fed9b = t520;
    *(uint8_t*)0x7fff001fed9a = t521;
    *(uint8_t*)0x7fff001fed99 = t522;
    *(uint64_t*)0x7fff001fed98 = v7534;

    // 0x181083dd5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181083ddc: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181083dfc: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181083e16: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181083e3c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t523;
    *(uint8_t*)0x7fff001feda6 = t524;
    *(uint8_t*)0x7fff001feda5 = t525;
    *(uint8_t*)0x7fff001feda4 = t526;
    *(uint8_t*)0x7fff001feda3 = t506;
    *(uint8_t*)0x7fff001feda2 = t507;
    *(uint8_t*)0x7fff001feda1 = t508;
    *(uint64_t*)0x7fff001feda0 = v7793;

    // 0x181083e63: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xeb;
    *(uint8_t*)0x7fff001fed96 = 0xe5;
    *(uint8_t*)0x7fff001fed95 = 0xb1;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0xa4;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0xdd;
    *(uint64_t*)0x7fff001fed90 = v7836;

    // 0x181083e77: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xdb;
    *(uint8_t*)0x7fff001fed86 = 0xad;
    *(uint8_t*)0x7fff001fed85 = 0x53;
    *(uint8_t*)0x7fff001fed84 = 0x48;
    *(uint8_t*)0x7fff001fed83 = 0x18;
    *(uint8_t*)0x7fff001fed82 = 0x11;
    *(uint8_t*)0x7fff001fed81 = 0x1a;
    *(uint64_t*)0x7fff001fed80 = v7857;

    // 0x181083ea2: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7933;

    // 0x181083eb8: mov edi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x181083ebe: and edi, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x181083ec1: add edi, edi
    *(bytes<0>*)<sym> = t529;

    // 0x181083ec3: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t530;

    // 0x181083ecf: sub edx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x181083edc: and edi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x181083edf: mov ebx, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x181083ee2: and ebx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x181083ee4: and eax, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x181083ee6: and edx, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x181083ef9: mov r12d, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x181083efc: and r12d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x181083eff: add r11d, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x181083f05: cmp ebx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x181083f0d: cmp edx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x181083f12: add r11d, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x181083f18: and r15d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x181083f1b: sub r11d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x181083f1e: sub r11d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x181083f21: and ecx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x181083f39: and r14d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x181083f4d: cmp r12d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x181083f54: add r9d, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x181083f5a: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t550;

    // 0x181083f65: and r12d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x181083f68: or r12d, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x181083f6e: cmp ecx, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x181083f7c: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v8315;

    // 0x181083f86: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v8328;

    // 0x181083f8a: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t568;
    *(uint8_t*)0x7fff001fee7e = t569;
    *(uint8_t*)0x7fff001fee7d = t570;
    *(uint8_t*)0x7fff001fee7c = t571;
    *(uint8_t*)0x7fff001fee7b = t572;
    *(uint8_t*)0x7fff001fee7a = t573;
    *(uint8_t*)0x7fff001fee79 = t574;
    *(uint64_t*)0x7fff001fee78 = v7962;

    // 0x181083f95: add edi, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x181083f97: neg edi
    *(bytes<0>*)<sym> = t576;

    // 0x181083f9b: test edi, 0xffffff
    *(bytes<0>*)<sym> = t577;

    // 0x181083fa4: and ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x181083fa6: or ecx, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x181083fa9: add ecx, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x181083fac: add r11d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x181083faf: add r11d, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x181083fb2: sub r11d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x181083fee: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t584;
    *(uint8_t*)0x7fff001fed9e = t585;
    *(uint8_t*)0x7fff001fed9d = t586;
    *(uint8_t*)0x7fff001fed9c = t587;
    *(uint8_t*)0x7fff001fed9b = t588;
    *(uint8_t*)0x7fff001fed9a = t589;
    *(uint8_t*)0x7fff001fed99 = t590;
    *(uint64_t*)0x7fff001fed98 = v8460;

    // 0x181084013: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v8556;

    // 0x18108406b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8666;

    // 0x1810840c9: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t598;
    *(uint8_t*)0x7fff001feec6 = t599;
    *(uint8_t*)0x7fff001feec5 = t600;
    *(uint8_t*)0x7fff001feec4 = t601;
    *(uint8_t*)0x7fff001feec3 = t602;
    *(uint8_t*)0x7fff001feec2 = t603;
    *(uint8_t*)0x7fff001feec1 = t604;
    *(uint64_t*)0x7fff001feec0 = v8791;

    // 0x1810840fc: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8843;

    // 0x18108414a: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t605;
    *(uint8_t*)0x7fff001fedc6 = t606;
    *(uint8_t*)0x7fff001fedc5 = t607;
    *(uint8_t*)0x7fff001fedc4 = t608;
    *(uint8_t*)0x7fff001fedc3 = t609;
    *(uint8_t*)0x7fff001fedc2 = t610;
    *(uint8_t*)0x7fff001fedc1 = t611;
    *(uint64_t*)0x7fff001fedc0 = v8929;

    // 0x181084165: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t612;
    *(uint8_t*)0x7fff001fee1e = t613;
    *(uint8_t*)0x7fff001fee1d = t614;
    *(uint8_t*)0x7fff001fee1c = t615;
    *(uint8_t*)0x7fff001fee1b = t616;
    *(uint8_t*)0x7fff001fee1a = t617;
    *(uint8_t*)0x7fff001fee19 = t618;
    *(uint64_t*)0x7fff001fee18 = v8980;

    // 0x181084183: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa6;
    *(uint8_t*)0x7fff001fed76 = 0x15;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0x78;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0x73;
    *(uint8_t*)0x7fff001fed71 = 0xfa;
    *(uint64_t*)0x7fff001fed70 = v9010;

    // 0x18108419e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t619;
    *(uint8_t*)0x7fff001fedd6 = t620;
    *(uint8_t*)0x7fff001fedd5 = t621;
    *(uint8_t*)0x7fff001fedd4 = t622;
    *(uint8_t*)0x7fff001fedd3 = t623;
    *(uint8_t*)0x7fff001fedd2 = t624;
    *(uint8_t*)0x7fff001fedd1 = t625;
    *(uint64_t*)0x7fff001fedd0 = v9041;

    // 0x1810841cf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9096;

    // 0x18108422c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9175;

    // 0x181084244: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9208;

    // 0x18108425f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9241;

    // 0x181084283: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9292;

    // 0x1810842c0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9339;

    // 0x1810842db: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9372;

    // 0x1810842f3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9405;

    // 0x181084339: mov qword ptr [r9 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t626;
    *(uint8_t*)0x7fff001feee6 = t627;
    *(uint8_t*)0x7fff001feee5 = t628;
    *(uint8_t*)0x7fff001feee4 = t629;
    *(uint8_t*)0x7fff001feee3 = t630;
    *(uint8_t*)0x7fff001feee2 = t631;
    *(uint8_t*)0x7fff001feee1 = t632;
    *(uint64_t*)0x7fff001feee0 = v9480;

    // 0x181084362: mov qword ptr [r9 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t633;
    *(uint8_t*)0x7fff001fef0e = t634;
    *(uint8_t*)0x7fff001fef0d = t635;
    *(uint8_t*)0x7fff001fef0c = t636;
    *(uint8_t*)0x7fff001fef0b = t637;
    *(uint8_t*)0x7fff001fef0a = t638;
    *(uint8_t*)0x7fff001fef09 = t639;
    *(uint64_t*)0x7fff001fef08 = v9549;

    // 0x18108438a: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t640;
    *(uint8_t*)0x7fff001fef36 = t641;
    *(uint8_t*)0x7fff001fef35 = t642;
    *(uint8_t*)0x7fff001fef34 = t643;
    *(uint8_t*)0x7fff001fef33 = t644;
    *(uint8_t*)0x7fff001fef32 = t645;
    *(uint8_t*)0x7fff001fef31 = t646;
    *(uint64_t*)0x7fff001fef30 = v9602;

    // 0x1810843a6: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9637;

    // 0x18108442a: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
    *(uint64_t*)0x7fff001fef60 = v9786;

    // 0x181084431: mov qword ptr [r9 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t654;
    *(uint8_t*)0x7fff001fef7e = t655;
    *(uint8_t*)0x7fff001fef7d = t656;
    *(uint8_t*)0x7fff001fef7c = t657;
    *(uint8_t*)0x7fff001fef7b = t658;
    *(uint8_t*)0x7fff001fef7a = t659;
    *(uint8_t*)0x7fff001fef79 = t660;
    *(uint64_t*)0x7fff001fef78 = v9458;

    // 0x18108445c: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9856;

    // 0x18108448f: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t661;
    *(uint8_t*)0x7fff001fefbe = t662;
    *(uint8_t*)0x7fff001fefbd = t663;
    *(uint8_t*)0x7fff001fefbc = t664;
    *(uint8_t*)0x7fff001fefbb = t665;
    *(uint8_t*)0x7fff001fefba = t666;
    *(uint8_t*)0x7fff001fefb9 = t667;
    *(uint64_t*)0x7fff001fefb8 = v9923;

    // 0x1810844e1: mov qword ptr [r9 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9994;

    // 0x18108450a: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t668;
    *(uint8_t*)0x7fff001fefde = t669;
    *(uint8_t*)0x7fff001fefdd = t670;
    *(uint8_t*)0x7fff001fefdc = t671;
    *(uint8_t*)0x7fff001fefdb = t672;
    *(uint8_t*)0x7fff001fefda = t673;
    *(uint8_t*)0x7fff001fefd9 = t674;
    *(uint64_t*)0x7fff001fefd8 = v10035;

    // 0x1803cfb82: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1803cfb87;

    // 0x1803cfb8f: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1803cfb94;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t675;
    *(uint8_t*)0x7fff001feff6 = t676;
    *(uint8_t*)0x7fff001feff5 = t677;
    *(uint8_t*)0x7fff001feff4 = t678;
    *(uint8_t*)0x7fff001feff3 = t679;
    *(uint8_t*)0x7fff001feff2 = t680;
    *(uint8_t*)0x7fff001feff1 = t681;
    *(uint64_t*)0x7fff001feff0 = v10208;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t682;
    *(uint8_t*)0x7fff001fefee = t683;
    *(uint8_t*)0x7fff001fefed = t684;
    *(uint8_t*)0x7fff001fefec = t685;
    *(uint8_t*)0x7fff001fefeb = t686;
    *(uint8_t*)0x7fff001fefea = t687;
    *(uint8_t*)0x7fff001fefe9 = t688;
    *(uint64_t*)0x7fff001fefe8 = v10212;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t689;
    *(uint8_t*)0x7fff001fefe6 = t690;
    *(uint8_t*)0x7fff001fefe5 = t691;
    *(uint8_t*)0x7fff001fefe4 = t692;
    *(uint8_t*)0x7fff001fefe3 = t693;
    *(uint8_t*)0x7fff001fefe2 = t694;
    *(uint8_t*)0x7fff001fefe1 = t695;
    *(uint64_t*)0x7fff001fefe0 = v10232;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10222;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t696;
    *(uint8_t*)0x7fff001fefd6 = t697;
    *(uint8_t*)0x7fff001fefd5 = t698;
    *(uint8_t*)0x7fff001fefd4 = t699;
    *(uint8_t*)0x7fff001fefd3 = t700;
    *(uint8_t*)0x7fff001fefd2 = t701;
    *(uint8_t*)0x7fff001fefd1 = t702;
    *(uint64_t*)0x7fff001fefd0 = v10228;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t703;
    *(uint8_t*)0x7fff001fefce = t704;
    *(uint8_t*)0x7fff001fefcd = t705;
    *(uint8_t*)0x7fff001fefcc = t706;
    *(uint8_t*)0x7fff001fefcb = t707;
    *(uint8_t*)0x7fff001fefca = t708;
    *(uint8_t*)0x7fff001fefc9 = t709;
    *(uint64_t*)0x7fff001fefc8 = v10186;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t710;
    *(uint8_t*)0x7fff001fefc6 = t711;
    *(uint8_t*)0x7fff001fefc5 = t712;
    *(uint8_t*)0x7fff001fefc4 = t713;
    *(uint8_t*)0x7fff001fefc3 = t714;
    *(uint8_t*)0x7fff001fefc2 = t715;
    *(uint8_t*)0x7fff001fefc1 = t716;
    *(uint64_t*)0x7fff001fefc0 = v10220;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;
```
