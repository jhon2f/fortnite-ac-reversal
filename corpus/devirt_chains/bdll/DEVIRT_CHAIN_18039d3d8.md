# Devirtualized pseudocode — chain bdll_18039d3d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039d3d8` |
| seed | `0xb8f5143bfd391060` |
| insns_emulated | `3808` |
| expected_insns | `1294` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa05c75dd9232d3c9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1322 |
| raw mem_writes | 6134 |
| stmts after lifting | 2863 |
| constant-only writes before fold | 1397 |
| constant-only writes after fold  | 1397 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 810 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xa05c75dd9232c189
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0xa05c75dd9232d3cb
```

## CSE common sub-expressions

```
    t1 = (v3445 * v3387)
    t2 = zext<?>(v3462)
    t3 = zext<?>(v3465)
    t4 = zext<?>(v3473)
    t5 = zext<?>(v3478)
    t6 = (v3495 >> 0x1a)
    t7 = zext<?>(v3517)
    t8 = zext<?>(v3531)
    t9 = concat(0x0, (((~(v3548) & ~(v3552)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3556)
   t11 = zext<?>(v3565)
   t12 = (v3566 << 0x1a)
   t13 = (v3479 | v3570)
   t14 = zext<?>(v3584)
   t15 = (v3601 >> 0x34)
   t16 = zext<?>(v3621)
   t17 = concat(0x0, (((~(v3639) & ~(v3643)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3659 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3663)
   t20 = zext<?>(v3671)
   t21 = zext<?>(v3679)
   t22 = (v3680 << 0x34)
   t23 = (v3577 & v3695)
   t24 = (v3697 | v3688)
   t25 = (v3711 - v3704)
   t26 = (v3749 * v3387)
   t27 = (v3755 & v3751)
   t28 = (v3777 & v3779)
   t29 = (v3797 >> 0x2a)
   t30 = zext<?>(v3825)
   t31 = (v3826 << 0x2a)
   t32 = (v3834 | v3781)
   t33 = (v3841 - v3704)
   t34 = (v3934 - v3736)
   t35 = (v4335 + v3704)
   t36 = concat(extract<63:8>(v4337), 0x1)
   t37 = zext<?>(v4497)
   t38 = zext<?>(v4500)
   t39 = concat(0x0, (((~(v4537) & ~(v4541)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4547)
   t41 = zext<?>(v4566)
   t42 = (v4556 << 0x1a)
   t43 = (v4501 | v4574)
   t44 = zext<?>(v4597)
   t45 = concat(0x0, (((~(v4615) & ~(v4619)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v4635 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4639)
   t48 = zext<?>(v4647)
   t49 = zext<?>(v4655)
   t50 = (v4581 & v4664)
   t51 = (v4656 << 0x34)
   t52 = (v4666 | v4673)
   t53 = (v4700 & v4708)
   t54 = (v4717 - v4680)
   t55 = zext<?>(v4772)
   t56 = (v4773 << 0x2a)
   t57 = (v4781 | v4710)
   t58 = (v4795 * v3389)
   t59 = zext<?>(v4812)
   t60 = (v4788 - v4727)
   t61 = (v4844 - v4744)
   t62 = zext<?>(v4866)
   t63 = zext<?>(v4869)
   t64 = zext<?>(v4877)
   t65 = zext<?>(v4885)
   t66 = zext<?>(v4900)
   t67 = zext<?>(v4916)
   t68 = zext<?>(v4926)
   t69 = zext<?>(v4987)
   t70 = zext<?>(v5011)
   t71 = zext<?>(v5019)
   t72 = zext<?>(v5027)
   t73 = zext<?>(v5046)
   t74 = zext<?>(v5049)
   t75 = zext<?>(v5214)
   t76 = zext<?>(v5222)
   t77 = zext<?>(v5230)
   t78 = zext<?>(v5238)
   t79 = zext<?>(v5280)
   t80 = zext<?>(v5288)
   t81 = zext<?>(v5296)
   t82 = zext<?>(v5326)
   t83 = zext<?>(v5336)
   t84 = zext<?>(v5397)
   t85 = zext<?>(v5421)
   t86 = zext<?>(v5429)
   t87 = zext<?>(v5437)
   t88 = zext<?>(v5467)
   t89 = (v5533 + v5531)
   t90 = concat(extract<63:8>(v5533), 0x0)
   t91 = concat(extract<63:8>(v5398), 0x1)
   t92 = concat(extract<63:8>(v5468), extract<7:0>(v5467))
   t93 = zext<?>(v5611)
   t94 = zext<?>(v5614)
   t95 = zext<?>(v5622)
   t96 = zext<?>(v5630)
   t97 = zext<?>(v5638)
   t98 = (v5720 * v5722)
   t99 = (v5730 ^ v5728)
  t100 = (v5732 * v5728)
  t101 = (v5743 >> 0x3c)
  t102 = (v5752 >> 0x20)
  t103 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t104 = (v5770 ^ v5768)
  t105 = (v5772 * v5768)
  t106 = (v5783 >> 0x3c)
  t107 = (v5792 >> 0x20)
  t108 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t109 = (v5761 ^ v5739)
  t110 = (v5808 * v5728)
  t111 = (v5801 ^ v5779)
  t112 = (v5819 * v5768)
  t113 = (v5815 ^ v5826)
  t114 = (v5837 ^ v5830)
  t115 = (v5848 ^ v5846)
  t116 = (v5850 * v5846)
  t117 = (v5861 >> 0x3c)
  t118 = (v5870 >> 0x20)
  t119 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t120 = (v5879 ^ v5857)
  t121 = (v5886 * v5846)
  t122 = (v5893 ^ v5826)
  t123 = (v5915 ^ v5897)
  t124 = (v5917 | v5839)
  t125 = concat(0x0, ((v5936 == 1) ? 0x1 : 0x0))
  t126 = (v5942 ^ v5940)
  t127 = (v5944 * v5940)
  t128 = (v5955 >> 0x3c)
  t129 = (v5964 >> 0x20)
  t130 = (v5966 >> (zext<64>(extract<7:0>(v5957)) & 0x3f))
  t131 = (v5973 ^ v5951)
  t132 = (v5980 * v5940)
  t133 = (v5987 ^ v5826)
  t134 = concat(0x0, ((v6006 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6012)
  t136 = (v6037 * v5722)
  t137 = (v6045 ^ v6043)
  t138 = (v6047 * v6043)
  t139 = (v6058 >> 0x3c)
  t140 = (v6067 >> 0x20)
  t141 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
  t142 = (v6076 ^ v6054)
  t143 = (v6093 * v6043)
  t144 = (v6106 ^ v6104)
  t145 = (v6108 * v6104)
  t146 = (v6119 >> 0x3c)
  t147 = (v6128 >> 0x20)
  t148 = (v6130 >> (zext<64>(extract<7:0>(v6121)) & 0x3f))
  t149 = (v6137 ^ v6115)
  t150 = (v6144 * v6104)
  t151 = (v6151 ^ v6100)
  t152 = (v6164 ^ v6162)
  t153 = (v6177 * v6162)
  t154 = (v6188 >> 0x3c)
  t155 = (v6197 >> 0x20)
  t156 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t157 = (v6213 ^ v6155)
  t158 = (v6206 ^ v6184)
  t159 = (v6222 * v6162)
  t160 = (v6229 ^ v6100)
  t161 = (v6251 ^ v6233)
  t162 = (v5710 * v6013)
  t163 = (v6279 - v6260)
  t164 = (v6260 + v6277)
  t165 = (v6299 + v6295)
  t166 = (v6253 | v6215)
  t167 = concat(0x0, ((v6332 == 1) ? 0x1 : 0x0))
  t168 = (v6039 ^ v6336)
  t169 = (v6338 * v6336)
  t170 = (v6349 >> 0x3c)
  t171 = (v6358 >> 0x20)
  t172 = (v6360 >> (zext<64>(extract<7:0>(v6351)) & 0x3f))
  t173 = (v6367 ^ v6345)
  t174 = (v6374 * v6336)
  t175 = (v6381 ^ v6100)
  t176 = concat(0x0, ((v6400 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6406)
  t178 = (v6414 * v6407)
  t179 = (v6416 - v6260)
  t180 = (v6433 - v6295)
  t181 = (v6508 * v6013)
  t182 = (v6529 - v6516)
  t183 = (v6545 + v6537)
  t184 = (v6582 + v6516)
  t185 = (v6574 * v6420)
  t186 = (v6592 - v6516)
  t187 = (v6584 + v6606)
  t188 = (v6596 - v6606)
  t189 = (v6671 + v6702)
  t190 = (v6479 - v6741)
  t191 = (v6741 + v6649)
  t192 = (v5724 ^ v7017)
  t193 = (v7019 * v7017)
  t194 = (v7030 >> 0x3c)
  t195 = (v7039 >> 0x20)
  t196 = (v7041 >> (zext<64>(extract<7:0>(v7032)) & 0x3f))
  t197 = (v7048 ^ v7026)
  t198 = (v7077 * v7017)
  t199 = (v7084 ^ v5826)
  t200 = (v7130 + v7122)
  t201 = (v7132 * v6013)
  t202 = (v7318 - v7186)
  t203 = (v7711 - v7186)
  t204 = (v7713 - v7328)
  t205 = (v7729 + v7721)
  t206 = (v7741 ^ v7739)
  t207 = (v7743 * v7739)
  t208 = (v7754 >> 0x3c)
  t209 = (v7763 >> 0x20)
  t210 = (v7765 >> (zext<64>(extract<7:0>(v7756)) & 0x3f))
  t211 = (v7772 ^ v7750)
  t212 = (v7779 * v7739)
  t213 = (v7786 ^ v6100)
  t214 = (v7801 + v7186)
  t215 = (v7803 + v7811)
  t216 = (v7811 + v7186)
  t217 = (v7829 - v7186)
  t218 = (v7831 - v7328)
  t219 = (v7316 - v7821)
  t220 = (v7813 + v7876)
  t221 = (v7821 + v7876)
  t222 = (v7847 - v7876)
  t223 = -(v7901)
  t224 = (v7969 + v7961)
  t225 = (v8197 * v8195)
  t226 = (v8203 + v8199)
  t227 = (v8227 - v8219)
  t228 = (v8229 * v8237)
  t229 = (v8245 - v8219)
  t230 = (v8252 - v8239)
  t231 = (v8268 + v8260)
  t232 = (v8239 + v8282)
  t233 = (v8286 + v8219)
  t234 = (v8298 - v8296)
  t235 = (v8270 - v8282)
  t236 = (v8288 + v8332)
  t237 = (v8348 - v8340)
  t238 = (v8296 + v8332)
  t239 = (v8378 - v8370)
  t240 = (v8239 + v8219)
  t241 = (v8388 + v8282)
  t242 = (v8396 + v8332)
  t243 = (v8420 + v8412)
  t244 = zext<?>(v8451)
  t245 = zext<?>(v8454)
  t246 = zext<?>(v8474)
  t247 = zext<?>(v8501)
  t248 = zext<?>(v8509)
  t249 = zext<?>(v8536)
  t250 = zext<?>(v8557)
  t251 = zext<?>(v8582)
  t252 = (v8587 * v8583)
  t253 = (v8593 * v8583)
  t254 = (v8599 + v8595)
  t255 = (v8640 + v8621)
  t256 = (v8648 * v8237)
  t257 = (v8613 + v8656)
  t258 = (v8676 - v8656)
  t259 = (v8692 - v8656)
  t260 = (v8700 - v8688)
  t261 = (v8660 + v8722)
  t262 = (v8678 - v8722)
  t263 = zext<?>(v8757)
  t264 = zext<?>(v8789)
  t265 = zext<?>(v8798)
  t266 = zext<?>(v8807)
  t267 = (v8812 * v8808)
  t268 = (v8814 + v8621)
  t269 = (v8764 + v8621)
  t270 = (v8818 - v8656)
  t271 = (v8826 - v8656)
  t272 = (v8834 - v8688)
  t273 = (v8842 - v8688)
  t274 = (v8724 + v8884)
  t275 = (v8866 - v8884)
  t276 = (v8874 - v8884)
  t277 = (v8934 + v8926)
  t278 = (v8971 - v8773)
  t279 = (v8981 + v8973)
  t280 = (v9171 + v9163)
  t281 = (v9173 * v9181)
  t282 = (v9195 - v9187)
  t283 = (v9205 + v9197)
  t284 = (v7790 - v9187)
  t285 = (v9243 - v9227)
  t286 = (v9265 + v9257)
  t287 = (v9227 + v3314)
  t288 = (v9291 + v9283)
  t289 = (v9332 * v9181)
  t290 = -(v9340)
  t291 = (v9344 + v9352)
  t292 = (v9344 - v9356)
  t293 = (v9368 + v9360)
  t294 = (v9352 + v9382)
  t295 = (v9382 - v9398)
  t296 = (v9422 + v9414)
  t297 = (v9340 + v3368)
  t298 = (v9436 + v9356)
  t299 = (v9452 + v9398)
  t300 = (v9484 + v9476)
  t301 = (v9486 + v7994)
  t302 = zext<?>(v9721)
  t303 = (v9742 * v9740)
  t304 = (v9748 >> 0x20)
  t305 = (v9757 >> 0x3c)
  t306 = (v9750 >> (zext<64>(extract<7:0>(v9759)) & 0x3f))
  t307 = (v9766 ^ v9744)
  t308 = (v9773 * v9740)
  t309 = (v9780 ^ v9733)
  t310 = zext<?>(v9791)
  t311 = zext<?>(v9794)
  t312 = zext<?>(v9802)
  t313 = zext<?>(v9811)
  t314 = concat(extract<63:8>(v9812), (extract<7:0>(v9811) ^ 0x57))
  t315 = zext<?>(v9829)
  t316 = zext<?>(v9848)
  t317 = zext<?>(v9853)
  t318 = zext<?>(v9861)
  t319 = zext<?>(v9866)
  t320 = zext<?>(v9874)
  t321 = zext<?>(v9884)
  t322 = zext<?>(v9892)
  t323 = concat(extract<63:8>(v9893), (extract<7:0>(v9892) ^ 0xf4))
  t324 = zext<?>(v9906)
  t325 = zext<?>(v9914)
  t326 = zext<?>(v9919)
  t327 = zext<?>(v9927)
  t328 = zext<?>(v9932)
  t329 = zext<?>(v9944)
  t330 = zext<?>(v9952)
  t331 = zext<?>(v9960)
  t332 = zext<?>(v9968)
  t333 = zext<?>(v9973)
  t334 = zext<?>(v9981)
  t335 = zext<?>(v9989)
  t336 = zext<?>(v9997)
  t337 = zext<?>(v10002)
  t338 = zext<?>(v10010)
  t339 = zext<?>(v10018)
  t340 = concat(extract<63:8>(v10019), ~(extract<7:0>(v10018)))
  t341 = zext<?>(v10027)
  t342 = zext<?>(v10042)
  t343 = zext<?>(v10050)
  t344 = concat(extract<63:8>(v10051), (extract<7:0>(v10050) ^ 0xd2))
  t345 = zext<?>(v10062)
  t346 = zext<?>(v10070)
  t347 = zext<?>(v10078)
  t348 = zext<?>(v10086)
  t349 = zext<?>(v10091)
  t350 = zext<?>(v10114)
  t351 = zext<?>(v10119)
  t352 = zext<?>(v10135)
  t353 = zext<?>(v10140)
  t354 = zext<?>(v10149)
  t355 = (v10164 * v9784)
  t356 = -(v10166)
  t357 = (v10182 * v9784)
  t358 = -(v10184)
  t359 = (v10162 * v9784)
  t360 = -(v10217)
  t361 = (v10229 * v9784)
  t362 = (v10235 ^ v9733)
  t363 = (v10237 ^ v10231)
  t364 = (v10160 * v9784)
  t365 = (v10255 - v10251)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2247)
  t423 = extract<55:48>(v2247)
  t424 = extract<47:40>(v2247)
  t425 = extract<39:32>(v2247)
  t426 = extract<31:24>(v2247)
  t427 = extract<23:16>(v2247)
  t428 = extract<15:8>(v2247)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v3327)
  t451 = extract<55:48>(v3327)
  t452 = extract<47:40>(v3327)
  t453 = extract<39:32>(v3327)
  t454 = extract<31:24>(v3327)
  t455 = extract<23:16>(v3327)
  t456 = extract<15:8>(v3327)
  t457 = extract<63:56>(v3389)
  t458 = extract<55:48>(v3389)
  t459 = extract<47:40>(v3389)
  t460 = extract<39:32>(v3389)
  t461 = extract<31:24>(v3389)
  t462 = extract<23:16>(v3389)
  t463 = extract<15:8>(v3389)
  t464 = extract<63:56>(v3402)
  t465 = extract<55:48>(v3402)
  t466 = extract<47:40>(v3402)
  t467 = extract<39:32>(v3402)
  t468 = extract<31:24>(v3402)
  t469 = extract<23:16>(v3402)
  t470 = extract<15:8>(v3402)
  t471 = extract<63:56>(v3415)
  t472 = extract<55:48>(v3415)
  t473 = extract<47:40>(v3415)
  t474 = extract<39:32>(v3415)
  t475 = extract<31:24>(v3415)
  t476 = extract<23:16>(v3415)
  t477 = extract<15:8>(v3415)
  t478 = extract<63:56>(v3387)
  t479 = extract<55:48>(v3387)
  t480 = extract<47:40>(v3387)
  t481 = extract<39:32>(v3387)
  t482 = extract<31:24>(v3387)
  t483 = extract<23:16>(v3387)
  t484 = extract<15:8>(v3387)
  t485 = extract<31:0>(v3447)
  t486 = (v3462 & 0x3fffffc)
  t487 = (v3473 & 0x3ffffff)
  t488 = extract<63:56>(v3447)
  t489 = extract<55:48>(v3447)
  t490 = extract<47:40>(v3447)
  t491 = extract<39:32>(v3447)
  t492 = extract<31:24>(v3447)
  t493 = extract<23:16>(v3447)
  t494 = extract<15:8>(v3447)
  t495 = extract<31:0>(v3510)
  t496 = extract<63:56>(v3510)
  t497 = extract<55:48>(v3510)
  t498 = extract<47:40>(v3510)
  t499 = extract<39:32>(v3510)
  t500 = extract<31:24>(v3510)
  t501 = extract<23:16>(v3510)
  t502 = extract<15:8>(v3510)
  t503 = (v3517 & 0x3ffffff)
  t504 = (v3465 - v3478)
  t505 = extract<31:0>(v3554)
  t506 = extract<31:0>((v3557 + v3510))
  t507 = (v3565 & 0x3ffffff)
  t508 = extract<63:56>(v3603)
  t509 = extract<55:48>(v3603)
  t510 = extract<47:40>(v3603)
  t511 = extract<39:32>(v3603)
  t512 = extract<31:24>(v3603)
  t513 = extract<23:16>(v3603)
  t514 = extract<15:8>(v3603)
  t515 = extract<31:0>(v3603)
  t516 = (v3531 - v3584)
  t517 = (v3556 & 0x3ffffff)
  t518 = (extract<31:0>(v3661) & extract<31:0>(v3554))
  t519 = (v3663 | extract<31:0>(v3645))
  t520 = (v3671 + v3621)
  t521 = extract<63:56>(v3732)
  t522 = extract<55:48>(v3732)
  t523 = extract<47:40>(v3732)
  t524 = extract<39:32>(v3732)
  t525 = extract<31:24>(v3732)
  t526 = extract<23:16>(v3732)
  t527 = extract<15:8>(v3732)
  t528 = extract<63:56>(v3757)
  t529 = extract<55:48>(v3757)
  t530 = extract<47:40>(v3757)
  t531 = extract<39:32>(v3757)
  t532 = extract<31:24>(v3757)
  t533 = extract<23:16>(v3757)
  t534 = extract<15:8>(v3757)
  t535 = extract<63:56>(v3799)
  t536 = extract<55:48>(v3799)
  t537 = extract<47:40>(v3799)
  t538 = extract<39:32>(v3799)
  t539 = extract<31:24>(v3799)
  t540 = extract<23:16>(v3799)
  t541 = extract<15:8>(v3799)
  t542 = (v3781 - v3764)
  t543 = (extract<31:0>(v3799) + zext<?>(v3819))
  t544 = extract<31:0>(v4495)
  t545 = (v4497 & 0x3ffffff)
  t546 = -(v4500)
  t547 = (extract<31:0>(v4545) + extract<31:0>(v4543))
  t548 = (0x3ffffff & v4547)
  t549 = -(v4566)
  t550 = (v4547 & 0x3ffffff)
  t551 = (extract<31:0>(v4637) & extract<31:0>(v4543))
  t552 = (v4639 | extract<31:0>(v4621))
  t553 = (v4647 + v4597)
  t554 = extract<63:56>(v4680)
  t555 = extract<55:48>(v4680)
  t556 = extract<47:40>(v4680)
  t557 = extract<39:32>(v4680)
  t558 = extract<31:24>(v4680)
  t559 = extract<23:16>(v4680)
  t560 = extract<15:8>(v4680)
  t561 = extract<63:56>(v4740)
  t562 = extract<55:48>(v4740)
  t563 = extract<47:40>(v4740)
  t564 = extract<39:32>(v4740)
  t565 = extract<31:24>(v4740)
  t566 = extract<23:16>(v4740)
  t567 = extract<15:8>(v4740)
  t568 = (v4710 - v3757)
  t569 = (extract<31:0>(v3799) + zext<?>(v4766))
  t570 = extract<31:0>(v4797)
  t571 = (v4866 & 0x7ff)
  t572 = (v4812 & 0x7ff)
  t573 = extract<63:56>(v4797)
  t574 = extract<55:48>(v4797)
  t575 = extract<47:40>(v4797)
  t576 = extract<39:32>(v4797)
  t577 = extract<31:24>(v4797)
  t578 = extract<23:16>(v4797)
  t579 = extract<15:8>(v4797)
  t580 = (v4900 >> 0xb)
  t581 = (v4916 & 0x7ff)
  t582 = (0x7ff & v4916)
  t583 = (v4916 << 0xb)
  t584 = (v5019 | v4885)
  t585 = extract<31:0>(v4903)
  t586 = (v5046 >> 0x16)
  t587 = (v5049 << 0x16)
  t588 = (v5027 & 0x3fffff)
  t589 = (v5222 | v5214)
  t590 = (extract<31:0>(v3389) * 0x449e08f7)
  t591 = (v5238 & 0x3fff)
  t592 = extract<63:56>(v5239)
  t593 = extract<55:48>(v5239)
  t594 = extract<47:40>(v5239)
  t595 = extract<39:32>(v5239)
  t596 = extract<31:24>(v5238)
  t597 = extract<23:16>(v5238)
  t598 = extract<15:8>(v5238)
  t599 = (v5238 >> 0xe)
  t600 = (v5326 & 0x3fff)
  t601 = (0x3fff & v5326)
  t602 = (v5326 << 0xe)
  t603 = (v5429 | v5296)
  t604 = (v5238 >> 0x1c)
  t605 = extract<7:0>(v5467)
  t606 = zext<?>(v5610)
  t607 = (v5611 << 0x1c)
  t608 = (v5437 & 0xfffffff)
  t609 = (v5622 | v5614)
  t610 = (v5630 - v5230)
  t611 = extract<31:24>(v5230)
  t612 = extract<23:16>(v5230)
  t613 = extract<15:8>(v5230)
  t614 = extract<63:56>(v5826)
  t615 = extract<55:48>(v5826)
  t616 = extract<47:40>(v5826)
  t617 = extract<39:32>(v5826)
  t618 = extract<31:24>(v5826)
  t619 = extract<23:16>(v5826)
  t620 = extract<15:8>(v5826)
  t621 = (v5991 - v5998)
  t622 = (extract<31:0>(v6010) & extract<31:0>(v5938))
  t623 = extract<63:56>(v6039)
  t624 = extract<55:48>(v6039)
  t625 = extract<47:40>(v6039)
  t626 = extract<39:32>(v6039)
  t627 = extract<31:24>(v6039)
  t628 = extract<23:16>(v6039)
  t629 = extract<15:8>(v6039)
  t630 = extract<63:56>(v6100)
  t631 = extract<55:48>(v6100)
  t632 = extract<47:40>(v6100)
  t633 = extract<39:32>(v6100)
  t634 = extract<31:24>(v6100)
  t635 = extract<23:16>(v6100)
  t636 = extract<15:8>(v6100)
  t637 = extract<63:56>(v6013)
  t638 = extract<55:48>(v6013)
  t639 = extract<47:40>(v6013)
  t640 = extract<39:32>(v6013)
  t641 = extract<31:24>(v6012)
  t642 = extract<23:16>(v6012)
  t643 = extract<15:8>(v6012)
  t644 = extract<63:56>(v6301)
  t645 = extract<55:48>(v6301)
  t646 = extract<47:40>(v6301)
  t647 = extract<39:32>(v6301)
  t648 = extract<31:24>(v6301)
  t649 = extract<23:16>(v6301)
  t650 = extract<15:8>(v6301)
  t651 = (v6385 - v6392)
  t652 = (extract<31:0>(v6404) & extract<31:0>(v6334))
  t653 = extract<63:56>(v6407)
  t654 = extract<55:48>(v6407)
  t655 = extract<47:40>(v6407)
  t656 = extract<39:32>(v6407)
  t657 = extract<31:24>(v6406)
  t658 = extract<23:16>(v6406)
  t659 = extract<15:8>(v6406)
  t660 = extract<63:56>(v6610)
  t661 = extract<55:48>(v6610)
  t662 = extract<47:40>(v6610)
  t663 = extract<39:32>(v6610)
  t664 = extract<31:24>(v6610)
  t665 = extract<23:16>(v6610)
  t666 = extract<15:8>(v6610)
  t667 = extract<63:56>(v6681)
  t668 = extract<55:48>(v6681)
  t669 = extract<47:40>(v6681)
  t670 = extract<39:32>(v6681)
  t671 = extract<31:24>(v6681)
  t672 = extract<23:16>(v6681)
  t673 = extract<15:8>(v6681)
  t674 = extract<63:56>(v7088)
  t675 = extract<55:48>(v7088)
  t676 = extract<47:40>(v7088)
  t677 = extract<39:32>(v7088)
  t678 = extract<31:24>(v7088)
  t679 = extract<23:16>(v7088)
  t680 = extract<15:8>(v7088)
  t681 = extract<63:56>(v6765)
  t682 = extract<55:48>(v6765)
  t683 = extract<47:40>(v6765)
  t684 = extract<39:32>(v6765)
  t685 = extract<31:24>(v6765)
  t686 = extract<23:16>(v6765)
  t687 = extract<15:8>(v6765)
  t688 = extract<63:56>(v7994)
  t689 = extract<55:48>(v7994)
  t690 = extract<47:40>(v7994)
  t691 = extract<39:32>(v7994)
  t692 = extract<31:24>(v7994)
  t693 = extract<23:16>(v7994)
  t694 = extract<15:8>(v7994)
  t695 = extract<63:56>(v8002)
  t696 = extract<55:48>(v8002)
  t697 = extract<47:40>(v8002)
  t698 = extract<39:32>(v8002)
  t699 = extract<31:24>(v8002)
  t700 = extract<23:16>(v8002)
  t701 = extract<15:8>(v8002)
  t702 = extract<31:0>(v8449)
  t703 = (v8451 << 0x9)
  t704 = (v8454 ^ extract<31:0>(v8449))
  t705 = (v8474 >> 0x3)
  t706 = (v8501 ^ v8474)
  t707 = (v8509 << 0xd)
  t708 = extract<63:56>(v8466)
  t709 = extract<55:48>(v8466)
  t710 = extract<47:40>(v8466)
  t711 = extract<39:32>(v8466)
  t712 = extract<31:24>(v8466)
  t713 = extract<23:16>(v8466)
  t714 = extract<15:8>(v8466)
  t715 = (v8536 ^ v8509)
  t716 = (v8557 * 0x93cd4143)
  t717 = (0xe627f7db * v5238)
  t718 = (v8757 + 0x38706bf)
  t719 = (v8789 + 0xd6c375de)
  t720 = extract<63:56>(v8950)
  t721 = extract<55:48>(v8950)
  t722 = extract<47:40>(v8950)
  t723 = extract<39:32>(v8950)
  t724 = extract<31:24>(v8950)
  t725 = extract<23:16>(v8950)
  t726 = extract<15:8>(v8950)
  t727 = extract<63:56>(v9074)
  t728 = extract<55:48>(v9074)
  t729 = extract<47:40>(v9074)
  t730 = extract<39:32>(v9074)
  t731 = extract<31:24>(v9074)
  t732 = extract<23:16>(v9074)
  t733 = extract<15:8>(v9074)
  t734 = extract<63:56>(v9305)
  t735 = extract<55:48>(v9305)
  t736 = extract<47:40>(v9305)
  t737 = extract<39:32>(v9305)
  t738 = extract<31:24>(v9305)
  t739 = extract<23:16>(v9305)
  t740 = extract<15:8>(v9305)
  t741 = extract<63:56>(v9552)
  t742 = extract<55:48>(v9552)
  t743 = extract<47:40>(v9552)
  t744 = extract<39:32>(v9552)
  t745 = extract<31:24>(v9552)
  t746 = extract<23:16>(v9552)
  t747 = extract<15:8>(v9552)
  t748 = extract<63:56>(v9556)
  t749 = extract<55:48>(v9556)
  t750 = extract<47:40>(v9556)
  t751 = extract<39:32>(v9556)
  t752 = extract<31:24>(v9556)
  t753 = extract<23:16>(v9556)
  t754 = extract<15:8>(v9556)
  t755 = extract<63:56>(v9576)
  t756 = extract<55:48>(v9576)
  t757 = extract<47:40>(v9576)
  t758 = extract<39:32>(v9576)
  t759 = extract<31:24>(v9576)
  t760 = extract<23:16>(v9576)
  t761 = extract<15:8>(v9576)
  t762 = extract<63:56>(v9572)
  t763 = extract<55:48>(v9572)
  t764 = extract<47:40>(v9572)
  t765 = extract<39:32>(v9572)
  t766 = extract<31:24>(v9572)
  t767 = extract<23:16>(v9572)
  t768 = extract<15:8>(v9572)
  t769 = extract<63:56>(v9530)
  t770 = extract<55:48>(v9530)
  t771 = extract<47:40>(v9530)
  t772 = extract<39:32>(v9530)
  t773 = extract<31:24>(v9530)
  t774 = extract<23:16>(v9530)
  t775 = extract<15:8>(v9530)
  t776 = extract<63:56>(v9586)
  t777 = extract<55:48>(v9586)
  t778 = extract<47:40>(v9586)
  t779 = extract<39:32>(v9586)
  t780 = extract<31:24>(v9586)
  t781 = extract<23:16>(v9586)
  t782 = extract<15:8>(v9586)
  t783 = extract<63:56>(v9564)
  t784 = extract<55:48>(v9564)
  t785 = extract<47:40>(v9564)
  t786 = extract<39:32>(v9564)
  t787 = extract<31:24>(v9564)
  t788 = extract<23:16>(v9564)
  t789 = extract<15:8>(v9564)
  t790 = extract<31:0>(v9544)
  t791 = extract<31:0>(v9784)
  t792 = (v9791 << 0x5)
  t793 = (v9794 - extract<31:0>(v9784))
  t794 = (v9802 - extract<31:0>(v9784))
  t795 = (v9721 >> (zext<32>((extract<7:0>(v9811) ^ 0x57)) & 0x1f))
  t796 = (extract<31:0>(v9784) * 0x14781104)
  t797 = (v9848 ^ 0x4142be84)
  t798 = (extract<31:0>(v9784) * 0x2f3e9400)
  t799 = (v9861 ^ 0xe4feb404)
  t800 = (v9866 & v9829)
  t801 = (v9829 & v9853)
  t802 = (extract<31:0>(v9784) * 0xffffffbe)
  t803 = (v9721 >> (zext<32>((extract<7:0>(v9892) ^ 0xf4)) & 0x1f))
  t804 = (extract<31:0>(v9784) * 0xaf7c6fc3)
  t805 = (v9914 ^ 0x157fa9f3)
  t806 = (extract<31:0>(v9784) * 0x124bd7cd)
  t807 = (v9927 ^ 0x78204004)
  t808 = (v9721 >> (zext<32>(extract<7:0>(v9932)) & 0x1f))
  t809 = (v9919 & v9906)
  t810 = (v9952 | v9884)
  t811 = (extract<31:0>(v9784) * 0x136707fe)
  t812 = (v9968 ^ 0x4da8ed2e)
  t813 = (v9973 & v9944)
  t814 = (v9874 | v9981)
  t815 = (extract<31:0>(v9784) * 0xbf1f52f6)
  t816 = (v9997 ^ 0x43951ce6)
  t817 = (v10002 & v9721)
  t818 = (extract<31:0>(v9784) * 0x6d)
  t819 = (v10010 >> (zext<32>(~(extract<7:0>(v10018))) & 0x1f))
  t820 = extract<31:24>(v10027)
  t821 = extract<23:16>(v10027)
  t822 = extract<15:8>(v10027)
  t823 = (v9989 | v9960)
  t824 = (extract<31:0>(v9784) * 0x7c)
  t825 = (v10010 >> (zext<32>((extract<7:0>(v10050) ^ 0xd2)) & 0x1f))
  t826 = (v10062 | v10042)
  t827 = (v10070 ^ v9853)
  t828 = (extract<31:0>(v9784) * 0x52a6c610)
  t829 = (v10086 ^ 0xb4584c90)
  t830 = extract<31:24>(v9544)
  t831 = extract<23:16>(v9544)
  t832 = extract<15:8>(v9544)
  t833 = (v9721 & v10091)
  t834 = (extract<31:0>(v9784) * 0xaa75403a)
  t835 = (v10114 ^ 0x431f71ca)
  t836 = (0x80 & v10119)
  t837 = (extract<31:0>(v9784) * 0x89f94019)
  t838 = (v10135 ^ 0xd01cd741)
  t839 = (v10078 | v10140)
  t840 = extract<63:56>(v10200)
  t841 = extract<55:48>(v10200)
  t842 = extract<47:40>(v10200)
  t843 = extract<39:32>(v10200)
  t844 = extract<31:24>(v10200)
  t845 = extract<23:16>(v10200)
  t846 = extract<15:8>(v10200)
  t847 = extract<63:56>(v10251)
  t848 = extract<55:48>(v10251)
  t849 = extract<47:40>(v10251)
  t850 = extract<39:32>(v10251)
  t851 = extract<31:24>(v10251)
  t852 = extract<23:16>(v10251)
  t853 = extract<15:8>(v10251)
  t854 = extract<7:0>(v10268)
  t855 = (0x2 * extract<7:0>(v10268))
  t856 = (0x3 * extract<7:0>(v10268))
  t857 = (0x4 * extract<7:0>(v10268))
  t858 = (0x5 * extract<7:0>(v10268))
  t859 = (0x6 * extract<7:0>(v10268))
  t860 = (0x7 * extract<7:0>(v10268))
  t861 = (0x8 * extract<7:0>(v10268))
  t862 = (0x9 * extract<7:0>(v10268))
  t863 = (0xa * extract<7:0>(v10268))
  t864 = (0xb * extract<7:0>(v10268))
  t865 = (0xc * extract<7:0>(v10268))
  t866 = (0xd * extract<7:0>(v10268))
  t867 = (0xe * extract<7:0>(v10268))
  t868 = (0xf * extract<7:0>(v10268))
  t869 = (0x10 * extract<7:0>(v10268))
  t870 = (0x11 * extract<7:0>(v10268))
  t871 = (0x12 * extract<7:0>(v10268))
  t872 = (0x13 * extract<7:0>(v10268))
  t873 = (0x14 * extract<7:0>(v10268))
  t874 = (0x15 * extract<7:0>(v10268))
  t875 = (0x16 * extract<7:0>(v10268))
  t876 = (0x17 * extract<7:0>(v10268))
  t877 = (0x18 * extract<7:0>(v10268))
  t878 = (0x19 * extract<7:0>(v10268))
  t879 = (0x1a * extract<7:0>(v10268))
  t880 = (0x1b * extract<7:0>(v10268))
  t881 = (0x1c * extract<7:0>(v10268))
  t882 = (0x1d * extract<7:0>(v10268))
  t883 = (0x1e * extract<7:0>(v10268))
  t884 = (0x1f * extract<7:0>(v10268))
  t885 = (0x20 * extract<7:0>(v10268))
  t886 = (0x21 * extract<7:0>(v10268))
  t887 = (0x22 * extract<7:0>(v10268))
  t888 = (0x23 * extract<7:0>(v10268))
  t889 = (0x24 * extract<7:0>(v10268))
  t890 = (0x25 * extract<7:0>(v10268))
  t891 = (0x26 * extract<7:0>(v10268))
  t892 = (0x27 * extract<7:0>(v10268))
  t893 = (0x28 * extract<7:0>(v10268))
  t894 = (0x29 * extract<7:0>(v10268))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813bca76: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18166719e: mov rbp, rsp
    rbp = v2770;

    // 0x1816671a8: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1816671bf: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816671ff: mov rsi, rdx
    rsi = v2865;

    // 0x181667223: imul rdx, rsi
    rdx = v2899;

    // 0x181667227: mov r11, rsi
    r11 = v2867;

    // 0x181667241: mov rdi, rsi
    rdi = v2941;

    // 0x181667268: mov r15, rdi
    r15 = v2943;

    // 0x181667283: mov rdi, r9
    rdi = v2794;

    // 0x18166728d: mov rcx, rdi
    rcx = v3035;

    // 0x181667294: mov r8, rdi
    r8 = v3035;

    // 0x18166729e: add rax, rsi
    rax = v3016;

    // 0x1816672b2: mov rsi, r9
    rsi = v2794;

    // 0x1816672bc: mov rcx, rsi
    rcx = v3094;

    // 0x1816672c3: mov rdi, rsi
    rdi = v3094;

    // 0x1816672d7: mov r10, r8
    r10 = v3079;

    // 0x1816672f1: mov rdi, r9
    rdi = v2794;

    // 0x1816672fb: mov rcx, rdi
    rcx = v3163;

    // 0x181667302: mov r8, rdi
    r8 = v3163;

    // 0x181667339: mov rdi, r9
    rdi = v2794;

    // 0x181667343: mov rcx, rdi
    rcx = v3257;

    // 0x18166734a: mov r8, rdi
    r8 = v3257;

    // 0x18166736b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181667376: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816673a2: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816673ae: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x1816673b3: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816673bf: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816673ce: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816673dd: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181667404: imul rcx, r8
    rcx = t1;

    // 0x18166740f: mov esi, ecx
    rsi = t2;

    // 0x181667411: and esi, 0x3fffffc
    rsi = t3;

    // 0x181667417: lea r9d, [r10 + rcx]
    r9 = t4;

    // 0x181667420: and r9d, ebx
    r9 = t5;

    // 0x181667423: mov rax, r10
    rax = v3443;

    // 0x18166742a: mov rdi, rcx
    rdi = v3447;

    // 0x18166742d: mov r13, rcx
    r13 = v3447;

    // 0x181667434: shr rdi, 0x1a
    rdi = t6;

    // 0x181667438: mov edx, edi
    rdx = t7;

    // 0x181667441: and edx, ebx
    rdx = t8;

    // 0x181667448: seta cl
    rcx = t9;

    // 0x18166744b: add eax, ecx
    rax = t10;

    // 0x18166744d: lea esi, [rax + rdi]
    rsi = t11;

    // 0x181667450: mov edi, esi
    rdi = t11;

    // 0x181667452: shl rsi, 0x1a
    rsi = t12;

    // 0x181667456: or r9, rsi
    r9 = t13;

    // 0x181667459: and edi, ebx
    rdi = t14;

    // 0x18166745b: mov rsi, r10
    rsi = v3443;

    // 0x181667462: mov rbx, r13
    rbx = v3497;

    // 0x181667465: shr rbx, 0x34
    rbx = t15;

    // 0x181667470: add esi, ebx
    rsi = t16;

    // 0x181667476: seta bl
    rbx = t17;

    // 0x181667480: sete dl
    rdx = t18;

    // 0x181667483: and edx, ecx
    rdx = t19;

    // 0x181667485: or edx, ebx
    rdx = t20;

    // 0x181667487: add edx, esi
    rdx = t21;

    // 0x181667489: shl rdx, 0x34
    rdx = t22;

    // 0x181667497: and r9, rax
    r9 = t23;

    // 0x18166749a: or r9, rdx
    r9 = t24;

    // 0x1816674ab: sub rax, r9
    rax = t25;

    // 0x1816674ae: imul rax, r11
    rax = v3724;

    // 0x1816674b2: mov rdi, rax
    rdi = v3732;

    // 0x1816674c3: imul r12, r8
    r12 = t26;

    // 0x1816674d1: and rax, r12
    rax = t27;

    // 0x1816674d4: mov rcx, rax
    rcx = v3757;

    // 0x1816674db: lea rax, [r10 + r12]
    rax = v3751;

    // 0x1816674e9: and rax, rdx
    rax = t28;

    // 0x1816674ec: mov r11, r10
    r11 = v3443;

    // 0x1816674f3: mov rdx, r12
    rdx = v3751;

    // 0x1816674f6: shr rdx, 0x2a
    rdx = t29;

    // 0x181667501: adc r11d, edx
    r11 = t30;

    // 0x181667504: shl r11, 0x2a
    r11 = t31;

    // 0x181667508: or r11, rax
    r11 = t32;

    // 0x181667515: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x18166753a: mov rax, r10
    rax = v3443;

    // 0x181667552: sub rdx, r10
    rdx = v3917;

    // 0x181667558: sub r11, r9
    r11 = t33;

    // 0x18166755b: sub r11, rdi
    r11 = t34;

    // 0x18166756f: mov rcx, r10
    rcx = v3443;

    // 0x18166758b: mov rdi, r10
    rdi = v3443;

    // 0x1816675a5: mov rax, r10
    rax = v3443;

    // 0x1816675a8: xor rax, r15
    rax = v4051;

    // 0x1816675af: mov rcx, rax
    rcx = v4062;

    // 0x1816675b6: mov rsi, rax
    rsi = v4062;

    // 0x1816675bd: shr rsi, cl
    rsi = v4077;

    // 0x1816675cd: mov rdx, r10
    rdx = v3443;

    // 0x1816675d0: xor rdx, r14
    rdx = v4098;

    // 0x1816675d7: mov rcx, rdx
    rcx = v4109;

    // 0x1816675de: mov rax, rdx
    rax = v4109;

    // 0x181667600: mov r14, r10
    r14 = v3443;

    // 0x181667607: xor r10, rdx
    r10 = v4160;

    // 0x18166760e: mov rcx, r10
    rcx = v4182;

    // 0x181667615: mov r15, r10
    r15 = v4182;

    // 0x181667650: mov r10, r14
    r10 = v4162;

    // 0x181667653: xor r10, rdx
    r10 = v4254;

    // 0x18166765a: mov rcx, r10
    rcx = v4265;

    // 0x181667661: mov r15, r10
    r15 = v4265;

    // 0x181667689: mov rax, qword ptr [rbp - 0x10]
    rax = v3732;

    // 0x18166768d: lea rax, [rax + r9]
    rax = t35;

    // 0x181667695: setne al
    rax = t36;

    // 0x1816676a8: and al, r8b
    rax = t36;

    // 0x1816676b9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3879;

    // 0x1816676bd: imul rdx, rax
    rdx = v4395;

    // 0x1816676c4: mov r8, qword ptr [rbp - 0x30]
    r8 = v2867;

    // 0x1816676c8: imul rcx, r8
    rcx = v4401;

    // 0x1816676f4: mov r10, qword ptr [rbp - 0x38]
    r10 = v2943;

    // 0x1816676fc: add rbx, rdx
    rbx = v4458;

    // 0x181667716: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3447;

    // 0x18166771a: lea r11d, [rax + rcx]
    r11 = t37;

    // 0x18166771e: and r11d, ebx
    r11 = t38;

    // 0x181667721: mov rsi, rax
    rsi = v4482;

    // 0x181667724: mov rcx, rax
    rcx = v4482;

    // 0x181667734: seta al
    rax = t39;

    // 0x181667737: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3510;

    // 0x18166773e: add edx, eax
    rdx = t40;

    // 0x181667740: add esi, edx
    rsi = t40;

    // 0x181667742: mov r9, rdx
    r9 = v4548;

    // 0x181667745: and ebx, esi
    rbx = t41;

    // 0x181667747: shl rsi, 0x1a
    rsi = t42;

    // 0x18166774b: or r11, rsi
    r11 = t43;

    // 0x18166774e: mov rdx, rcx
    rdx = v4510;

    // 0x181667755: add edx, dword ptr [rbp - 0x88]
    rdx = t44;

    // 0x18166775f: seta sil
    rsi = t45;

    // 0x18166776c: sete dil
    rdi = t46;

    // 0x181667770: and edi, eax
    rdi = t47;

    // 0x181667772: or edi, esi
    rdi = t48;

    // 0x181667774: add edi, edx
    rdi = t49;

    // 0x181667780: and r11, rax
    r11 = t50;

    // 0x181667783: shl rdi, 0x34
    rdi = t51;

    // 0x181667787: or r11, rdi
    r11 = t52;

    // 0x18166778a: mov rsi, rcx
    rsi = v4510;

    // 0x181667791: add r12, rcx
    r12 = v3751;

    // 0x18166779e: and r12, rax
    r12 = t53;

    // 0x1816677a8: sub rax, r11
    rax = t54;

    // 0x1816677ab: mov rcx, r11
    rcx = v4680;

    // 0x1816677b2: imul rax, r8
    rax = v4719;

    // 0x1816677b6: mov rdi, rax
    rdi = v4740;

    // 0x1816677c5: adc esi, dword ptr [rbp - 0x50]
    rsi = t55;

    // 0x1816677c8: shl rsi, 0x2a
    rsi = t56;

    // 0x1816677cc: or rsi, r12
    rsi = t57;

    // 0x1816677d9: imul r8, qword ptr [rbp - 0x20]
    r8 = t58;

    // 0x1816677de: mov rax, r14
    rax = v4339;

    // 0x1816677e7: lea r11d, [r14 + r8]
    r11 = t59;

    // 0x1816677ef: mov eax, r11d
    rax = t59;

    // 0x1816677f2: sub r11d, r9d
    r11 = t59;

    // 0x1816677f5: sub r11d, r9d
    r11 = t59;

    // 0x1816677f8: sub rsi, rcx
    rsi = t60;

    // 0x1816677fb: sub rsi, rdi
    rsi = t61;

    // 0x181667807: mov edi, r8d
    rdi = t62;

    // 0x18166780a: and edi, ebx
    rdi = t63;

    // 0x18166780c: and eax, ebx
    rax = t64;

    // 0x18166780e: and r11d, ebx
    r11 = t65;

    // 0x181667815: mov r13d, r8d
    r13 = t66;

    // 0x181667818: mov rcx, r8
    rcx = v4797;

    // 0x181667822: shr r13d, 0xb
    r13 = t67;

    // 0x181667826: lea edx, [r14 + r13]
    rdx = t67;

    // 0x18166782a: and r13d, ebx
    r13 = t68;

    // 0x181667849: add edx, r15d
    rdx = t67;

    // 0x18166784c: mov eax, edx
    rax = t67;

    // 0x18166784e: and eax, ebx
    rax = t69;

    // 0x181667850: sub edx, r8d
    rdx = t67;

    // 0x181667853: sub edx, r10d
    rdx = t67;

    // 0x181667856: and ebx, edx
    rbx = t70;

    // 0x181667858: shl edx, 0xb
    rdx = t71;

    // 0x18166785b: or edx, r11d
    rdx = t72;

    // 0x18166785e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4339;

    // 0x181667869: mov r11d, ecx
    r11 = t73;

    // 0x18166786c: shr r11d, 0x16
    r11 = t74;

    // 0x1816678b8: add r11d, r12d
    r11 = t74;

    // 0x1816678bb: add r11d, r13d
    r11 = t74;

    // 0x1816678be: sub r11d, eax
    r11 = t74;

    // 0x1816678c1: shl r11d, 0x16
    r11 = t75;

    // 0x1816678c5: and edx, 0x3fffff
    rdx = t76;

    // 0x1816678cb: or edx, r11d
    rdx = t77;

    // 0x1816678ce: imul r8d, dword ptr [rbp - 0x20], 0x449e08f7
    r8 = t78;

    // 0x1816678d6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4339;

    // 0x1816678df: lea r12d, [rcx + r8]
    r12 = t78;

    // 0x1816678e3: mov r15, rcx
    r15 = v5243;

    // 0x1816678e6: mov edi, r12d
    rdi = t78;

    // 0x1816678e9: sub r12d, eax
    r12 = t78;

    // 0x1816678ec: sub r12d, eax
    r12 = t78;

    // 0x1816678f5: mov r9d, r8d
    r9 = t78;

    // 0x1816678f8: and r9d, r10d
    r9 = t79;

    // 0x1816678fb: and edi, r10d
    rdi = t80;

    // 0x1816678fe: and r12d, r10d
    r12 = t81;

    // 0x181667905: mov r13d, r8d
    r13 = t78;

    // 0x181667908: mov rcx, r8
    rcx = v5239;

    // 0x181667912: shr r13d, 0xe
    r13 = t82;

    // 0x181667916: lea ebx, [r15 + r13]
    rbx = t82;

    // 0x18166791a: and r13d, r10d
    r13 = t83;

    // 0x18166793a: add ebx, r8d
    rbx = t82;

    // 0x18166793d: mov r9d, ebx
    r9 = t82;

    // 0x181667940: and r9d, r10d
    r9 = t84;

    // 0x181667943: sub ebx, r14d
    rbx = t82;

    // 0x181667946: sub ebx, r11d
    rbx = t82;

    // 0x181667949: and r10d, ebx
    r10 = t85;

    // 0x18166794c: shl ebx, 0xe
    rbx = t86;

    // 0x18166794f: or ebx, r12d
    rbx = t87;

    // 0x181667952: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4339;

    // 0x18166795d: mov r12d, ecx
    r12 = t78;

    // 0x181667960: shr r12d, 0x1c
    r12 = t88;

    // 0x181667987: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4680;

    // 0x18166798b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4740;

    // 0x18166798f: lea rcx, [rdi + rcx]
    rcx = t89;

    // 0x181667993: seta dil
    rdi = t90;

    // 0x1816679a4: sete r9b
    r9 = t91;

    // 0x1816679b1: add r12b, byte ptr [rbp - 0x10]
    r12 = t92;

    // 0x1816679b5: add r12b, r8b
    r12 = t92;

    // 0x1816679b8: sub r12b, r11b
    r12 = t92;

    // 0x1816679bb: movzx eax, r12b
    rax = t93;

    // 0x1816679bf: shl eax, 0x1c
    rax = t94;

    // 0x1816679c2: and ebx, 0xfffffff
    rbx = t95;

    // 0x1816679c8: or ebx, eax
    rbx = t96;

    // 0x1816679ca: sub ebx, edx
    rbx = t97;

    // 0x1816679d0: add ebx, edx
    rbx = t77;

    // 0x1816679df: mov r14, qword ptr [rbp - 0x40]
    r14 = v2807;

    // 0x1816679e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x181667a16: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3387;

    // 0x181667a1d: imul r15, rbx
    r15 = t98;

    // 0x181667a2b: mov r9, r15
    r9 = v5724;

    // 0x181667a2e: xor r9, r8
    r9 = t99;

    // 0x181667a31: imul r9, r8
    r9 = t100;

    // 0x181667a35: mov rcx, r9
    rcx = v5739;

    // 0x181667a38: shr rcx, 0x3c
    rcx = t101;

    // 0x181667a3c: mov rdi, r9
    rdi = v5739;

    // 0x181667a3f: shr rdi, 0x20
    rdi = t102;

    // 0x181667a43: shr rdi, cl
    rdi = t103;

    // 0x181667a50: mov r11, r15
    r11 = v5724;

    // 0x181667a53: xor r11, r10
    r11 = t104;

    // 0x181667a56: imul r11, r10
    r11 = t105;

    // 0x181667a5a: mov rcx, r11
    rcx = v5779;

    // 0x181667a5d: shr rcx, 0x3c
    rcx = t106;

    // 0x181667a61: mov rax, r11
    rax = v5779;

    // 0x181667a64: shr rax, 0x20
    rax = t107;

    // 0x181667a68: shr rax, cl
    rax = t108;

    // 0x181667a6b: xor rdi, r9
    rdi = t109;

    // 0x181667a6e: imul rdi, r8
    rdi = t110;

    // 0x181667a72: xor rax, r11
    rax = t111;

    // 0x181667a75: imul rax, r10
    rax = t112;

    // 0x181667a79: xor rdi, rax
    rdi = t113;

    // 0x181667a86: xor r8, rdi
    r8 = t114;

    // 0x181667a93: mov r9, r15
    r9 = v5724;

    // 0x181667a96: xor r9, rdi
    r9 = t115;

    // 0x181667a99: imul r9, rdi
    r9 = t116;

    // 0x181667a9d: mov rcx, r9
    rcx = v5857;

    // 0x181667aa0: shr rcx, 0x3c
    rcx = t117;

    // 0x181667aa4: mov r10, r9
    r10 = v5857;

    // 0x181667aa7: shr r10, 0x20
    r10 = t118;

    // 0x181667aab: shr r10, cl
    r10 = t119;

    // 0x181667aae: xor r10, r9
    r10 = t120;

    // 0x181667ab1: imul r10, rdi
    r10 = t121;

    // 0x181667ab5: xor r10, rax
    r10 = t122;

    // 0x181667ac6: xor rcx, r10
    rcx = t123;

    // 0x181667acb: or rcx, r8
    rcx = t124;

    // 0x181667ace: sete dil
    rdi = t125;

    // 0x181667adc: mov r9, r15
    r9 = v5724;

    // 0x181667adf: xor r9, r8
    r9 = t126;

    // 0x181667ae2: imul r9, r8
    r9 = t127;

    // 0x181667ae6: mov rcx, r9
    rcx = v5951;

    // 0x181667ae9: shr rcx, 0x3c
    rcx = t128;

    // 0x181667aed: mov r10, r9
    r10 = v5951;

    // 0x181667af0: shr r10, 0x20
    r10 = t129;

    // 0x181667af4: shr r10, cl
    r10 = t130;

    // 0x181667af7: xor r10, r9
    r10 = t131;

    // 0x181667afa: imul r10, r8
    r10 = t132;

    // 0x181667afe: xor r10, rax
    r10 = t133;

    // 0x181667b14: sete r12b
    r12 = t134;

    // 0x181667b18: and r12d, edi
    r12 = t135;

    // 0x181667b35: imul rax, rbx
    rax = t136;

    // 0x181667b43: mov r10, rax
    r10 = v6039;

    // 0x181667b46: xor r10, r8
    r10 = t137;

    // 0x181667b49: imul r10, r8
    r10 = t138;

    // 0x181667b4d: mov rcx, r10
    rcx = v6054;

    // 0x181667b50: shr rcx, 0x3c
    rcx = t139;

    // 0x181667b54: mov r14, r10
    r14 = v6054;

    // 0x181667b57: shr r14, 0x20
    r14 = t140;

    // 0x181667b5b: shr r14, cl
    r14 = t141;

    // 0x181667b6b: xor r14, r10
    r14 = t142;

    // 0x181667b6e: imul r14, r8
    r14 = t143;

    // 0x181667b7c: mov r10, rax
    r10 = v6039;

    // 0x181667b7f: xor r10, r8
    r10 = t144;

    // 0x181667b82: imul r10, r8
    r10 = t145;

    // 0x181667b86: mov rcx, r10
    rcx = v6115;

    // 0x181667b89: shr rcx, 0x3c
    rcx = t146;

    // 0x181667b8d: mov rdi, r10
    rdi = v6115;

    // 0x181667b90: shr rdi, 0x20
    rdi = t147;

    // 0x181667b94: shr rdi, cl
    rdi = t148;

    // 0x181667b97: xor rdi, r10
    rdi = t149;

    // 0x181667b9a: imul rdi, r8
    rdi = t150;

    // 0x181667b9e: xor rdi, r14
    rdi = t151;

    // 0x181667bab: mov r10, rax
    r10 = v6039;

    // 0x181667bb2: xor r10, r8
    r10 = t152;

    // 0x181667bb5: imul r10, r8
    r10 = t153;

    // 0x181667bb9: mov rcx, r10
    rcx = v6184;

    // 0x181667bbc: shr rcx, 0x3c
    rcx = t154;

    // 0x181667bc0: mov r11, r10
    r11 = v6184;

    // 0x181667bc3: shr r11, 0x20
    r11 = t155;

    // 0x181667bc7: shr r11, cl
    r11 = t156;

    // 0x181667bd4: xor rcx, rdi
    rcx = t157;

    // 0x181667bd7: xor r11, r10
    r11 = t158;

    // 0x181667bda: imul r11, r8
    r11 = t159;

    // 0x181667bde: xor r11, r14
    r11 = t160;

    // 0x181667bef: xor r8, r11
    r8 = t161;

    // 0x181667bf2: imul rsi, r12
    rsi = t162;

    // 0x181667c0b: sub rdi, rsi
    rdi = t163;

    // 0x181667c0e: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6287;

    // 0x181667c13: lea r10, [rsi + r9]
    r10 = t164;

    // 0x181667c17: add r10, rdi
    r10 = t165;

    // 0x181667c20: or r8, rcx
    r8 = t166;

    // 0x181667c23: sete bl
    rbx = t167;

    // 0x181667c30: xor rax, r8
    rax = t168;

    // 0x181667c33: imul rax, r8
    rax = t169;

    // 0x181667c37: mov rcx, rax
    rcx = v6345;

    // 0x181667c3a: shr rcx, 0x3c
    rcx = t170;

    // 0x181667c3e: mov r11, rax
    r11 = v6345;

    // 0x181667c41: shr r11, 0x20
    r11 = t171;

    // 0x181667c45: shr r11, cl
    r11 = t172;

    // 0x181667c48: xor r11, rax
    r11 = t173;

    // 0x181667c4b: imul r11, r8
    r11 = t174;

    // 0x181667c4f: xor r11, r14
    r11 = t175;

    // 0x181667c64: sete cl
    rcx = t176;

    // 0x181667c67: and ecx, ebx
    rcx = t177;

    // 0x181667c69: mov r9, rdx
    r9 = v6085;

    // 0x181667c6c: imul r9, rcx
    r9 = t178;

    // 0x181667c70: mov r14, rcx
    r14 = v6407;

    // 0x181667c77: sub r9, rsi
    r9 = t179;

    // 0x181667c7a: sub r9, rdi
    r9 = t180;

    // 0x181667c87: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x181667cb8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5681;

    // 0x181667ccc: imul r8, r12
    r8 = t181;

    // 0x181667ce0: sub rdi, r8
    rdi = t182;

    // 0x181667ced: add r10, rdi
    r10 = t183;

    // 0x181667d14: add rdx, r8
    rdx = t184;

    // 0x181667d17: imul r13, r14
    r13 = t185;

    // 0x181667d1b: sub r13, r8
    r13 = t186;

    // 0x181667d1e: mov r11, qword ptr [rbp - 0x30]
    r11 = v2867;

    // 0x181667d22: imul r10, r11
    r10 = v6547;

    // 0x181667d26: add rdx, r10
    rdx = t187;

    // 0x181667d30: sub r13, r10
    r13 = t188;

    // 0x181667d33: mov r14, qword ptr [rbp - 0x28]
    r14 = v2792;

    // 0x181667d47: mov r10, qword ptr [rbp - 0x68]
    r10 = v4510;

    // 0x181667d4b: mov r8, r10
    r8 = v6657;

    // 0x181667d5e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3415;

    // 0x181667d65: sub rdi, r10
    rdi = v6679;

    // 0x181667d6f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4382;

    // 0x181667d73: imul rcx, rdi
    rcx = v6681;

    // 0x181667d77: add r12, rcx
    r12 = t189;

    // 0x181667d7a: mov rcx, rax
    rcx = v6479;

    // 0x181667d7d: mov r10, qword ptr [rbp - 0x38]
    r10 = v2943;

    // 0x181667d85: add rcx, rdx
    rcx = v6649;

    // 0x181667d8f: imul r12, r11
    r12 = v6706;

    // 0x181667d93: sub rax, r12
    rax = t190;

    // 0x181667d96: add r12, rdx
    r12 = t191;

    // 0x181667d9d: add r12, rax
    r12 = v6753;

    // 0x181667db7: mov rax, r8
    rax = v6784;

    // 0x181667dca: mov rax, qword ptr [rbp - 0xb8]
    rax = v2835;

    // 0x181667dd1: or rax, r10
    rax = v6716;

    // 0x181667ddb: add rdx, rcx
    rdx = v6825;

    // 0x181667df2: mov rcx, r8
    rcx = v6784;

    // 0x181667e0c: add rsi, rdx
    rsi = v6885;

    // 0x181667e3a: add rdx, rcx
    rdx = v6943;

    // 0x181667e4e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x181667e5c: mov rcx, rdx
    rcx = v6981;

    // 0x181667e63: mov rdi, rdx
    rdi = v6981;

    // 0x181667e7a: xor r15, rdx
    r15 = t192;

    // 0x181667e7d: imul r15, rdx
    r15 = t193;

    // 0x181667e81: mov rcx, r15
    rcx = v7026;

    // 0x181667e84: shr rcx, 0x3c
    rcx = t194;

    // 0x181667e88: mov r8, r15
    r8 = v7026;

    // 0x181667e8b: shr r8, 0x20
    r8 = t195;

    // 0x181667e8f: shr r8, cl
    r8 = t196;

    // 0x181667e9e: xor r8, r15
    r8 = t197;

    // 0x181667ea1: imul r8, rdx
    r8 = t198;

    // 0x181667ea5: xor r8, qword ptr [rbp - 0x48]
    r8 = t199;

    // 0x181667ec5: mov rax, r8
    rax = v7088;

    // 0x181667ec8: sub rax, rdx
    rax = v7120;

    // 0x181667ed5: add r15, rax
    r15 = t200;

    // 0x181667ee2: mov rax, qword ptr [rbp - 0x70]
    rax = v3443;

    // 0x181667ee6: mov r8, rax
    r8 = v7142;

    // 0x181667ee9: xor r8, rsi
    r8 = v7140;

    // 0x181667ef0: mov rcx, r8
    rcx = v7153;

    // 0x181667ef7: mov rdi, r8
    rdi = v7153;

    // 0x181667f01: imul r15, qword ptr [rbp - 0x20]
    r15 = t201;

    // 0x181667f06: add r15, rdx
    r15 = v7182;

    // 0x181667f1a: mov r8, rax
    r8 = v7142;

    // 0x181667f1d: mov r14, rax
    r14 = v7142;

    // 0x181667f20: xor r8, rdx
    r8 = v7205;

    // 0x181667f27: mov rcx, r8
    rcx = v7218;

    // 0x181667f2e: mov rsi, r8
    rsi = v7218;

    // 0x181667f47: mov rax, rbx
    rax = v6451;

    // 0x181667f71: mov r11, r10
    r11 = v7316;

    // 0x181667f74: sub r11, r15
    r11 = t202;

    // 0x181667f77: imul r11, rcx
    r11 = v7320;

    // 0x181667fa1: mov rdx, r14
    rdx = v7209;

    // 0x181667fa4: xor rdx, rsi
    rdx = v7368;

    // 0x181667fab: mov rcx, rdx
    rcx = v7379;

    // 0x181667fb2: mov rax, rdx
    rax = v7379;

    // 0x181667fbc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6301;

    // 0x181667fc0: mov r14, qword ptr [rbp - 0x100]
    r14 = v6722;

    // 0x181667fcb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6610;

    // 0x181668005: mov r12, qword ptr [rbp - 0x70]
    r12 = v3443;

    // 0x181668009: mov rsi, r12
    rsi = v7483;

    // 0x18166800c: xor rsi, rax
    rsi = v7481;

    // 0x181668013: mov rcx, rsi
    rcx = v7494;

    // 0x18166801a: mov r8, rsi
    r8 = v7494;

    // 0x18166802e: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6833;

    // 0x181668040: mov r14, qword ptr [rbp - 0x30]
    r14 = v2867;

    // 0x181668063: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6893;

    // 0x18166807c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6951;

    // 0x18166808a: mov rbx, rcx
    rbx = v7601;

    // 0x18166809e: mov r8, rcx
    r8 = v7622;

    // 0x1816680af: mov rdx, r12
    rdx = v7483;

    // 0x1816680b2: xor rdx, rax
    rdx = v7642;

    // 0x1816680b9: mov rcx, rdx
    rcx = v7653;

    // 0x1816680c0: mov rsi, rdx
    rsi = v7653;

    // 0x1816680c7: shr rsi, cl
    rsi = v7668;

    // 0x1816680d8: mov rcx, rsi
    rcx = v7693;

    // 0x1816680db: sub rcx, r15
    rcx = t203;

    // 0x1816680de: sub rcx, r11
    rcx = t204;

    // 0x1816680eb: add rax, rcx
    rax = t205;

    // 0x1816680f8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6039;

    // 0x1816680fc: xor rsi, rdx
    rsi = t206;

    // 0x1816680ff: imul rsi, rdx
    rsi = t207;

    // 0x181668103: mov rcx, rsi
    rcx = v7750;

    // 0x181668106: shr rcx, 0x3c
    rcx = t208;

    // 0x18166810a: mov r12, rsi
    r12 = v7750;

    // 0x18166810d: shr r12, 0x20
    r12 = t209;

    // 0x181668111: shr r12, cl
    r12 = t210;

    // 0x181668114: xor r12, rsi
    r12 = t211;

    // 0x181668117: imul r12, rdx
    r12 = t212;

    // 0x18166811b: xor r12, qword ptr [rbp - 0x18]
    r12 = t213;

    // 0x181668123: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3314;

    // 0x18166812a: add rcx, r15
    rcx = t214;

    // 0x18166812d: lea rdx, [r11 + rax]
    rdx = v7328;

    // 0x181668131: add rcx, rdx
    rcx = t215;

    // 0x181668134: add rdx, r15
    rdx = t216;

    // 0x181668137: mov rsi, r12
    rsi = v7790;

    // 0x18166813a: sub rsi, r15
    rsi = t217;

    // 0x18166813d: sub rsi, r11
    rsi = t218;

    // 0x181668140: sub rsi, rax
    rsi = v7839;

    // 0x181668143: mov rax, r14
    rax = v7545;

    // 0x181668146: mov r8, qword ptr [rbp - 0x78]
    r8 = v4382;

    // 0x181668150: sub r10, rdx
    r10 = t219;

    // 0x181668153: imul r10, rax
    r10 = v7868;

    // 0x181668157: mov r11, rax
    r11 = v7866;

    // 0x18166815e: add rcx, r10
    rcx = t220;

    // 0x181668161: add rdx, r10
    rdx = t221;

    // 0x181668164: sub rsi, r10
    rsi = t222;

    // 0x181668167: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6407;

    // 0x18166816b: mov rax, qword ptr [rbp - 0x38]
    rax = v2943;

    // 0x181668171: mov r10, qword ptr [rbp - 0x40]
    r10 = v2807;

    // 0x181668178: neg rdx
    rdx = t223;

    // 0x181668182: mov r14, rax
    r14 = v7945;

    // 0x181668185: add rcx, rdx
    rcx = v7893;

    // 0x181668188: sub rsi, rdx
    rsi = v7909;

    // 0x181668195: add rax, rsi
    rax = t224;

    // 0x1816681a0: add rax, rcx
    rax = v7953;

    // 0x1816681a3: mov rdx, rax
    rdx = v7994;

    // 0x1816681aa: mov rax, r9
    rax = v7470;

    // 0x1816681ad: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7355;

    // 0x1816681b4: or rax, rcx
    rax = v8015;

    // 0x1816681bd: mov rax, rcx
    rax = v8037;

    // 0x1816681c0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2835;

    // 0x1816681d9: mov rax, r8
    rax = v7857;

    // 0x1816681e9: mov rax, rdi
    rax = v7921;

    // 0x1816681ec: or rax, r14
    rax = v7951;

    // 0x1816681ef: mov rdi, r14
    rdi = v7951;

    // 0x1816681f6: or rcx, rax
    rcx = v8109;

    // 0x1816681fd: mov rax, qword ptr [rbp - 0x110]
    rax = v3327;

    // 0x181668204: sub rax, r13
    rax = v8147;

    // 0x18166820b: add rax, r13
    rax = v7599;

    // 0x18166820e: mov rcx, rax
    rcx = v8161;

    // 0x181668211: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x18166821f: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3387;

    // 0x181668230: imul rcx, r14
    rcx = t225;

    // 0x18166823e: add rax, rcx
    rax = t226;

    // 0x181668241: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3344;

    // 0x18166824c: add r14, rax
    r14 = v8195;

    // 0x181668259: sub rcx, r14
    rcx = t227;

    // 0x18166825c: mov r13, qword ptr [rbp - 0x20]
    r13 = v6013;

    // 0x181668260: imul rcx, r13
    rcx = t228;

    // 0x181668271: sub rdx, r14
    rdx = t229;

    // 0x181668274: sub rdx, rcx
    rdx = t230;

    // 0x181668281: add r9, rdx
    r9 = t231;

    // 0x181668284: mov rdx, r9
    rdx = v8270;

    // 0x181668287: mov r8, qword ptr [rbp - 0x28]
    r8 = v7298;

    // 0x18166828b: imul rdx, r8
    rdx = v8278;

    // 0x18166828f: lea rsi, [rcx + rdx]
    rsi = t232;

    // 0x181668293: add rax, rsi
    rax = v8286;

    // 0x181668296: lea r10, [rsi + r14]
    r10 = t233;

    // 0x1816682a4: sub rsi, r10
    rsi = t234;

    // 0x1816682ac: sub r9, rdx
    r9 = t235;

    // 0x1816682af: sub r9, rsi
    r9 = v8312;

    // 0x1816682b2: imul r9, r11
    r9 = v8320;

    // 0x1816682b6: add r9, rsi
    r9 = v8328;

    // 0x1816682b9: add rax, r9
    rax = t236;

    // 0x1816682c6: sub r11, rax
    r11 = t237;

    // 0x1816682cd: add r10, r9
    r10 = t238;

    // 0x1816682d0: add r10, r11
    r10 = v8362;

    // 0x1816682dd: sub rsi, r10
    rsi = t239;

    // 0x1816682e0: add rcx, r14
    rcx = t240;

    // 0x1816682e3: add rcx, rdx
    rcx = t241;

    // 0x1816682e6: add rcx, r9
    rcx = t242;

    // 0x1816682e9: add rcx, r11
    rcx = v8404;

    // 0x1816682f6: add rax, rcx
    rax = t243;

    // 0x1816682f9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x181668305: mov r11, qword ptr [rbp - 0x90]
    r11 = v4797;

    // 0x18166830c: mov edx, r11d
    rdx = t244;

    // 0x18166830f: shl edx, cl
    rdx = t245;

    // 0x181668316: add rax, rsi
    rax = v8422;

    // 0x181668319: xor edx, r11d
    rdx = t246;

    // 0x181668324: mov esi, edx
    rsi = t246;

    // 0x181668326: shr esi, cl
    rsi = t247;

    // 0x181668328: xor esi, edx
    rsi = t248;

    // 0x181668332: mov r10d, esi
    r10 = t248;

    // 0x181668335: shl r10d, cl
    r10 = t249;

    // 0x181668338: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x181668343: xor r10d, esi
    r10 = t250;

    // 0x181668352: imul r10d, eax
    r10 = t251;

    // 0x181668360: imul rdx, r10
    rdx = t252;

    // 0x18166836e: imul r9, r10
    r9 = t253;

    // 0x181668372: mov rax, r11
    rax = v8449;

    // 0x181668375: add rax, r9
    rax = t254;

    // 0x18166837c: add rdx, rax
    rdx = v8589;

    // 0x18166837f: sub r9, rax
    r9 = v8595;

    // 0x18166839c: add r11, r9
    r11 = t255;

    // 0x18166839f: imul r11, r13
    r11 = t256;

    // 0x1816683a3: add rdx, r11
    rdx = t257;

    // 0x1816683b0: mov rax, qword ptr [rbp - 0x48]
    rax = v7582;

    // 0x1816683b8: lea rbx, [r9 + rax]
    rbx = v8621;

    // 0x1816683bc: sub rbx, r11
    rbx = t258;

    // 0x1816683bf: mov r13, rbx
    r13 = v8678;

    // 0x1816683c2: imul r13, r8
    r13 = v8686;

    // 0x1816683c6: add r14, r9
    r14 = v8621;

    // 0x1816683c9: sub r14, r11
    r14 = t259;

    // 0x1816683cc: sub r14, r13
    r14 = t260;

    // 0x1816683cf: mov r8, qword ptr [rbp - 0x60]
    r8 = v7622;

    // 0x1816683d7: lea rax, [r14 + r13]
    rax = v8688;

    // 0x1816683db: add rdx, rax
    rdx = t261;

    // 0x1816683de: sub rbx, rax
    rbx = t262;

    // 0x1816683ef: imul ecx, dword ptr [rbp - 0x88]
    rcx = t263;

    // 0x18166841a: add ecx, r10d
    rcx = t264;

    // 0x18166841d: add ecx, 0xd6c375de
    rcx = t265;

    // 0x181668423: rol ecx, 0x1e
    rcx = t266;

    // 0x181668430: imul r10, rcx
    r10 = t267;

    // 0x181668434: add r10, r9
    r10 = t268;

    // 0x181668437: add rax, r9
    rax = t269;

    // 0x18166843a: sub r10, r11
    r10 = t270;

    // 0x18166843d: sub rax, r11
    rax = t271;

    // 0x181668440: sub r10, r13
    r10 = t272;

    // 0x181668443: sub rax, r13
    rax = t273;

    // 0x181668446: sub r10, r14
    r10 = v8850;

    // 0x181668449: sub rax, r14
    rax = v8858;

    // 0x18166844c: mov r14, qword ptr [rbp - 0x50]
    r14 = v7866;

    // 0x181668450: imul rbx, r14
    rbx = v8732;

    // 0x181668454: add rdx, rbx
    rdx = t274;

    // 0x181668457: sub r10, rbx
    r10 = t275;

    // 0x18166845a: sub rax, rbx
    rax = t276;

    // 0x18166845d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7951;

    // 0x181668465: add rdx, r10
    rdx = v8888;

    // 0x181668468: sub rax, r10
    rax = v8904;

    // 0x181668475: add rcx, rax
    rcx = t277;

    // 0x181668478: mov r11, qword ptr [rbp - 0x10]
    r11 = v7921;

    // 0x181668480: add rcx, rdx
    rcx = v8918;

    // 0x181668483: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2673;

    // 0x181668491: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3402;

    // 0x181668498: sub rcx, rsi
    rcx = t278;

    // 0x1816684a5: add rax, rcx
    rax = t279;

    // 0x1816684ba: add rcx, rax
    rcx = v8997;

    // 0x1816684c4: mov rax, rdi
    rax = v8912;

    // 0x1816684c7: mov r9, rdi
    r9 = v8912;

    // 0x1816684ca: or rax, qword ptr [rbp - 0xb8]
    rax = v2835;

    // 0x1816684d5: or rax, r11
    rax = v8944;

    // 0x1816684d8: or r15, rax
    r15 = v9042;

    // 0x1816684db: or r15, r8
    r15 = v8716;

    // 0x1816684de: or r15, r14
    r15 = v8882;

    // 0x1816684e1: imul r15, qword ptr [rbp - 0xa0]
    r15 = v6681;

    // 0x1816684e9: add r15, qword ptr [rbp - 0x68]
    r15 = v9070;

    // 0x1816684f4: or rax, qword ptr [rbp - 0x80]
    rax = v7601;

    // 0x181668509: imul rcx, rax
    rcx = v9114;

    // 0x181668537: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3344;

    // 0x181668542: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7088;

    // 0x181668549: sub rdx, rax
    rdx = v9161;

    // 0x181668556: add rcx, rdx
    rcx = t280;

    // 0x181668559: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6013;

    // 0x18166855d: imul rcx, rdi
    rcx = t281;

    // 0x181668561: add rcx, rax
    rcx = v9183;

    // 0x181668564: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7693;

    // 0x181668568: sub rdx, rcx
    rdx = t282;

    // 0x181668575: add rax, rdx
    rax = t283;

    // 0x18166857c: sub r12, rcx
    r12 = t284;

    // 0x18166857f: add rcx, rax
    rcx = v9187;

    // 0x181668582: sub r12, rax
    r12 = v9219;

    // 0x18166858f: sub rax, rcx
    rax = t285;

    // 0x181668596: sub r12, rax
    r12 = v9235;

    // 0x1816685a3: add rdx, r12
    rdx = t286;

    // 0x1816685a6: add rcx, qword ptr [rbp - 0xd8]
    rcx = t287;

    // 0x1816685ad: add rcx, rax
    rcx = v9275;

    // 0x1816685ba: add rax, rcx
    rax = t288;

    // 0x1816685c1: add rax, rdx
    rax = v9293;

    // 0x1816685e3: add rax, rcx
    rax = v9330;

    // 0x1816685e6: imul rax, rdi
    rax = t289;

    // 0x1816685ea: sub rcx, rax
    rcx = t290;

    // 0x1816685f7: lea rsi, [rcx + rdx]
    rsi = t291;

    // 0x1816685fb: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9354;

    // 0x181668600: sub rcx, rsi
    rcx = t292;

    // 0x18166860d: add rdi, rcx
    rdi = t293;

    // 0x181668614: sub rcx, rdi
    rcx = v9360;

    // 0x181668617: add rdx, rcx
    rdx = t294;

    // 0x18166861a: imul rdx, r14
    rdx = v9390;

    // 0x18166861e: sub rcx, rdx
    rcx = t295;

    // 0x181668625: sub rcx, r9
    rcx = v9402;

    // 0x181668632: add r8, rcx
    r8 = t296;

    // 0x181668639: add rax, qword ptr [rbp - 0x128]
    rax = t297;

    // 0x181668640: add rax, rsi
    rax = t298;

    // 0x181668643: add rax, rdi
    rax = v9444;

    // 0x181668646: add rax, rdx
    rax = t299;

    // 0x181668649: add rax, r9
    rax = v9460;

    // 0x18166864c: add rax, r8
    rax = v9468;

    // 0x181668659: add rcx, rax
    rcx = t300;

    // 0x18166865c: add rcx, qword ptr [rbp - 0x38]
    rcx = t301;

    // 0x181668660: mov r12, rbx
    r12 = v8958;

    // 0x18166866a: pop rbp
    rbp = v2057;

    // 0x1803d028d: mov rsp, r12
    rsp = v9502;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8169;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8466;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8950;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9005;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9074;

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
    rax = v9130;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019c84d: mov r12, r8
    r12 = v9536;

    // 0x18019c850: mov edi, ecx
    rdi = t302;

    // 0x18019c85d: or r12, rdx
    r12 = v9546;

    // 0x18019c86a: mov rdx, r12
    rdx = v9733;

    // 0x18019c86d: imul rdx, rax
    rdx = t303;

    // 0x18019c871: mov rsi, rdx
    rsi = v9744;

    // 0x18019c874: shr rsi, 0x20
    rsi = t304;

    // 0x18019c878: mov rcx, rdx
    rcx = v9744;

    // 0x18019c87b: shr rcx, 0x3c
    rcx = t305;

    // 0x18019c87f: shr rsi, cl
    rsi = t306;

    // 0x18019c882: xor rsi, rdx
    rsi = t307;

    // 0x18019c885: imul rsi, rax
    rsi = t308;

    // 0x18019c889: xor rsi, r12
    rsi = t309;

    // 0x18019c88c: mov ecx, esi
    rcx = t310;

    // 0x18019c88e: shl ecx, 5
    rcx = t311;

    // 0x18019c891: sub ecx, esi
    rcx = t312;

    // 0x18019c893: sub ecx, esi
    rcx = t313;

    // 0x18019c895: xor cl, 0x57
    rcx = t314;

    // 0x18019c898: mov eax, edi
    rax = t302;

    // 0x18019c89a: shr eax, cl
    rax = t315;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    rdx = t316;

    // 0x18019c8ab: xor edx, 0x4142be84
    rdx = t317;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    r8 = t318;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    r8 = t319;

    // 0x18019c8bf: and r8d, eax
    r8 = t320;

    // 0x18019c8c2: mov r9d, eax
    r9 = t315;

    // 0x18019c8c5: and r9d, edx
    r9 = t321;

    // 0x18019c8c8: imul ecx, esi, -0x42
    rcx = t322;

    // 0x18019c8cb: xor cl, 0xf4
    rcx = t323;

    // 0x18019c8ce: mov r10d, edi
    r10 = t302;

    // 0x18019c8d1: shr r10d, cl
    r10 = t324;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    r11 = t325;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    r11 = t326;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    rax = t327;

    // 0x18019c8e8: xor eax, 0x78204004
    rax = t328;

    // 0x18019c8ed: mov ebx, edi
    rbx = t302;

    // 0x18019c8ef: mov ecx, eax
    rcx = t328;

    // 0x18019c8f1: shr ebx, cl
    rbx = t329;

    // 0x18019c8f3: and r11d, r10d
    r11 = t330;

    // 0x18019c8f6: or r11d, r9d
    r11 = t331;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    rcx = t332;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    rcx = t333;

    // 0x18019c905: and ecx, ebx
    rcx = t334;

    // 0x18019c907: or r8d, ecx
    r8 = t335;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    r14 = t336;

    // 0x18019c911: xor r14d, 0x43951ce6
    r14 = t337;

    // 0x18019c918: and r14d, edi
    r14 = t338;

    // 0x18019c91b: imul ecx, esi, 0x6d
    rcx = t339;

    // 0x18019c91e: not cl
    rcx = t340;

    // 0x18019c920: mov r9d, r14d
    r9 = t338;

    // 0x18019c923: shr r9d, cl
    r9 = t341;

    // 0x18019c92b: or r8d, r11d
    r8 = t342;

    // 0x18019c92e: imul ecx, esi, 0x7c
    rcx = t343;

    // 0x18019c931: xor cl, 0xd2
    rcx = t344;

    // 0x18019c934: shr r14d, cl
    r14 = t345;

    // 0x18019c937: or r14d, r8d
    r14 = t346;

    // 0x18019c93a: xor r14d, edx
    r14 = t347;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    rcx = t348;

    // 0x18019c943: xor ecx, 0xb4584c90
    rcx = t349;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    rcx = t350;

    // 0x18019c957: xor ecx, 0x431f71ca
    rcx = t351;

    // 0x18019c961: imul eax, esi, 0x89f94019
    rax = t352;

    // 0x18019c967: xor eax, 0xd01cd741
    rax = t353;

    // 0x18019c979: or r14d, eax
    r14 = t354;

    // 0x18019c9ae: movabs rdi, 0xcf33f9fb56559535
    rdi = 0xcf33f9fb56559535;

    // 0x18019c9d6: imul rax, rsi
    rax = t355;

    // 0x18019c9e1: neg rax
    rax = t356;

    // 0x18019c9e4: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019c9f2: imul rax, rsi
    rax = t357;

    // 0x18019c9fd: neg rax
    rax = t358;

    // 0x18019ca00: mov rbp, qword ptr [rdx + rax]
    rbp = 0x0;

    // 0x18019ca04: imul r9, rsi
    r9 = t359;

    // 0x18019ca14: mov rdx, r9
    rdx = v10200;

    // 0x18019ca17: neg rdx
    rdx = t360;

    // 0x18019ca1a: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x18019ca28: imul rax, rsi
    rax = t361;

    // 0x18019ca36: xor r15, r12
    r15 = t362;

    // 0x18019ca39: xor r15, rax
    r15 = t363;

    // 0x18019ca3c: imul r8, rsi
    r8 = t364;

    // 0x18019ca4c: sub rax, r8
    rax = t365;

    // 0x18019ca4f: mov r8, r15
    r8 = v10244;

    // 0x18019ca52: call rax
    rsp = 0x7fff001fef08;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee7f = t373;
    *(uint8_t*)0x7fff001fee7e = t374;
    *(uint8_t*)0x7fff001fee7d = t375;
    *(uint8_t*)0x7fff001fee7c = t376;
    *(uint8_t*)0x7fff001fee7b = t377;
    *(uint8_t*)0x7fff001fee7a = t378;
    *(uint8_t*)0x7fff001fee79 = t379;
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
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t394;
    *(uint8_t*)0x7fff001feec6 = t395;
    *(uint8_t*)0x7fff001feec5 = t396;
    *(uint8_t*)0x7fff001feec4 = t397;
    *(uint8_t*)0x7fff001feec3 = t398;
    *(uint8_t*)0x7fff001feec2 = t399;
    *(uint8_t*)0x7fff001feec1 = t400;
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
    *(uint8_t*)0x7fff001feee7 = t401;
    *(uint8_t*)0x7fff001feee6 = t402;
    *(uint8_t*)0x7fff001feee5 = t403;
    *(uint8_t*)0x7fff001feee4 = t404;
    *(uint8_t*)0x7fff001feee3 = t405;
    *(uint8_t*)0x7fff001feee2 = t406;
    *(uint8_t*)0x7fff001feee1 = t407;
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
    *(uint8_t*)0x7fff001feeff = t408;
    *(uint8_t*)0x7fff001feefe = t409;
    *(uint8_t*)0x7fff001feefd = t410;
    *(uint8_t*)0x7fff001feefc = t411;
    *(uint8_t*)0x7fff001feefb = t412;
    *(uint8_t*)0x7fff001feefa = t413;
    *(uint8_t*)0x7fff001feef9 = t414;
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
    *(uint8_t*)0x7fff001fef0f = t415;
    *(uint8_t*)0x7fff001fef0e = t416;
    *(uint8_t*)0x7fff001fef0d = t417;
    *(uint8_t*)0x7fff001fef0c = t418;
    *(uint8_t*)0x7fff001fef0b = t419;
    *(uint8_t*)0x7fff001fef0a = t420;
    *(uint8_t*)0x7fff001fef09 = t421;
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
    *(uint8_t*)0x7fff001fef37 = t422;
    *(uint8_t*)0x7fff001fef36 = t423;
    *(uint8_t*)0x7fff001fef35 = t424;
    *(uint8_t*)0x7fff001fef34 = t425;
    *(uint8_t*)0x7fff001fef33 = t426;
    *(uint8_t*)0x7fff001fef32 = t427;
    *(uint8_t*)0x7fff001fef31 = t428;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef7f = t436;
    *(uint8_t*)0x7fff001fef7e = t437;
    *(uint8_t*)0x7fff001fef7d = t438;
    *(uint8_t*)0x7fff001fef7c = t439;
    *(uint8_t*)0x7fff001fef7b = t440;
    *(uint8_t*)0x7fff001fef7a = t441;
    *(uint8_t*)0x7fff001fef79 = t442;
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
    *(uint8_t*)0x7fff001fefbf = t443;
    *(uint8_t*)0x7fff001fefbe = t444;
    *(uint8_t*)0x7fff001fefbd = t445;
    *(uint8_t*)0x7fff001fefbc = t446;
    *(uint8_t*)0x7fff001fefbb = t447;
    *(uint8_t*)0x7fff001fefba = t448;
    *(uint8_t*)0x7fff001fefb9 = t449;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039d3ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813bca87: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813bca98: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18166719d: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816671b8: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1816671e0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ffc778fecb42f5b;

    // 0x1816671e6: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2835;

    // 0x1816671f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ffc778fecb42f5c;

    // 0x18166720f: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xb1;
    *(uint8_t*)0x7fff001fedf6 = 0x9;
    *(uint8_t*)0x7fff001fedf5 = 0xd9;
    *(uint8_t*)0x7fff001fedf4 = 0x39;
    *(uint8_t*)0x7fff001fedf3 = 0xca;
    *(uint8_t*)0x7fff001fedf2 = 0x3e;
    *(uint8_t*)0x7fff001fedf1 = 0x73;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x18166722a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2867;

    // 0x18166723a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd941af100952dca0;

    // 0x18166726b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2943;

    // 0x181667272: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x181667316: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x181667368: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcecd1585a4ca077f;

    // 0x18166736f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0xde;
    *(uint8_t*)0x7fff001fed59 = 0x8f;
    *(uint64_t*)0x7fff001fed58 = v3314;

    // 0x18166737b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t450;
    *(uint8_t*)0x7fff001fed26 = t451;
    *(uint8_t*)0x7fff001fed25 = t452;
    *(uint8_t*)0x7fff001fed24 = t453;
    *(uint8_t*)0x7fff001fed23 = t454;
    *(uint8_t*)0x7fff001fed22 = t455;
    *(uint8_t*)0x7fff001fed21 = t456;
    *(uint64_t*)0x7fff001fed20 = v3327;

    // 0x18166738d: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3344;

    // 0x1816673a7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3368;

    // 0x1816673bb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t457;
    *(uint8_t*)0x7fff001fee16 = t458;
    *(uint8_t*)0x7fff001fee15 = t459;
    *(uint8_t*)0x7fff001fee14 = t460;
    *(uint8_t*)0x7fff001fee13 = t461;
    *(uint8_t*)0x7fff001fee12 = t462;
    *(uint8_t*)0x7fff001fee11 = t463;
    *(uint64_t*)0x7fff001fee10 = v3389;

    // 0x1816673c7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t464;
    *(uint8_t*)0x7fff001fed1e = t465;
    *(uint8_t*)0x7fff001fed1d = t466;
    *(uint8_t*)0x7fff001fed1c = t467;
    *(uint8_t*)0x7fff001fed1b = t468;
    *(uint8_t*)0x7fff001fed1a = t469;
    *(uint8_t*)0x7fff001fed19 = t470;
    *(uint64_t*)0x7fff001fed18 = v3402;

    // 0x1816673d6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t471;
    *(uint8_t*)0x7fff001fed96 = t472;
    *(uint8_t*)0x7fff001fed95 = t473;
    *(uint8_t*)0x7fff001fed94 = t474;
    *(uint8_t*)0x7fff001fed93 = t475;
    *(uint8_t*)0x7fff001fed92 = t476;
    *(uint8_t*)0x7fff001fed91 = t477;
    *(uint64_t*)0x7fff001fed90 = v3415;

    // 0x1816673e5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3428;

    // 0x181667408: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v3387;

    // 0x18166740f: mov esi, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x181667411: and esi, 0x3fffffc
    *(bytes<0>*)<sym> = t486;

    // 0x181667417: lea r9d, [r10 + rcx]
    *(bytes<0>*)<sym> = t485;

    // 0x181667420: and r9d, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x181667430: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t488;
    *(uint8_t*)0x7fff001fee1e = t489;
    *(uint8_t*)0x7fff001fee1d = t490;
    *(uint8_t*)0x7fff001fee1c = t491;
    *(uint8_t*)0x7fff001fee1b = t492;
    *(uint8_t*)0x7fff001fee1a = t493;
    *(uint8_t*)0x7fff001fee19 = t494;
    *(uint64_t*)0x7fff001fee18 = v3447;

    // 0x181667438: mov edx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x18166743a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v3510;

    // 0x181667441: and edx, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x181667445: cmp esi, r9d
    *(bytes<0>*)<sym> = t504;

    // 0x18166744b: add eax, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x18166744d: lea esi, [rax + rdi]
    *(bytes<0>*)<sym> = t506;

    // 0x181667459: and edi, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x181667469: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t508;
    *(uint8_t*)0x7fff001fedae = t509;
    *(uint8_t*)0x7fff001fedad = t510;
    *(uint8_t*)0x7fff001fedac = t511;
    *(uint8_t*)0x7fff001fedab = t512;
    *(uint8_t*)0x7fff001fedaa = t513;
    *(uint8_t*)0x7fff001feda9 = t514;
    *(uint64_t*)0x7fff001feda8 = v3603;

    // 0x181667470: add esi, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x181667474: cmp edx, edi
    *(bytes<0>*)<sym> = t516;

    // 0x18166747b: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t517;

    // 0x181667483: and edx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x181667485: or edx, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x181667487: add edx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1816674a4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1816674b5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
    *(uint64_t*)0x7fff001fee20 = v3732;

    // 0x1816674d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t528;
    *(uint8_t*)0x7fff001fedde = t529;
    *(uint8_t*)0x7fff001feddd = t530;
    *(uint8_t*)0x7fff001feddc = t531;
    *(uint8_t*)0x7fff001feddb = t532;
    *(uint8_t*)0x7fff001fedda = t533;
    *(uint8_t*)0x7fff001fedd9 = t534;
    *(uint64_t*)0x7fff001fedd8 = v3757;

    // 0x1816674fa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t535;
    *(uint8_t*)0x7fff001fede6 = t536;
    *(uint8_t*)0x7fff001fede5 = t537;
    *(uint8_t*)0x7fff001fede4 = t538;
    *(uint8_t*)0x7fff001fede3 = t539;
    *(uint8_t*)0x7fff001fede2 = t540;
    *(uint8_t*)0x7fff001fede1 = t541;
    *(uint64_t*)0x7fff001fede0 = v3799;

    // 0x1816674fe: cmp rax, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x181667501: adc r11d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x181667536: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3879;

    // 0x181667576: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18166757d: cmp rdx, rax
    *(bytes<0>*)<sym> = v3927;

    // 0x181667603: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3443;

    // 0x1816676b5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4382;

    // 0x18166771a: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x18166771e: and r11d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x181667731: cmp edx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x18166773e: add edx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x181667745: and ebx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x181667755: add edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t515;

    // 0x18166775d: cmp edi, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x181667765: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t550;

    // 0x181667770: and edi, eax
    *(bytes<0>*)<sym> = t551;

    // 0x181667772: or edi, esi
    *(bytes<0>*)<sym> = t552;

    // 0x181667774: add edi, edx
    *(bytes<0>*)<sym> = t553;

    // 0x18166778d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4510;

    // 0x1816677ae: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v4680;

    // 0x1816677b9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t561;
    *(uint8_t*)0x7fff001fedee = t562;
    *(uint8_t*)0x7fff001feded = t563;
    *(uint8_t*)0x7fff001fedec = t564;
    *(uint8_t*)0x7fff001fedeb = t565;
    *(uint8_t*)0x7fff001fedea = t566;
    *(uint8_t*)0x7fff001fede9 = t567;
    *(uint64_t*)0x7fff001fede8 = v4740;

    // 0x1816677c1: cmp r12, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t568;

    // 0x1816677c5: adc esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t569;

    // 0x1816677e7: lea r11d, [r14 + r8]
    *(bytes<0>*)<sym> = t570;

    // 0x1816677eb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4339;

    // 0x181667807: mov edi, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x18166780a: and edi, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x18166780c: and eax, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x18166780e: and r11d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x181667815: mov r13d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x18166781b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t573;
    *(uint8_t*)0x7fff001feda6 = t574;
    *(uint8_t*)0x7fff001feda5 = t575;
    *(uint8_t*)0x7fff001feda4 = t576;
    *(uint8_t*)0x7fff001feda3 = t577;
    *(uint8_t*)0x7fff001feda2 = t578;
    *(uint8_t*)0x7fff001feda1 = t579;
    *(uint64_t*)0x7fff001feda0 = v4797;

    // 0x181667822: shr r13d, 0xb
    *(bytes<0>*)<sym> = t580;

    // 0x18166782a: and r13d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x181667837: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667841: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18166784e: and eax, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x181667856: and ebx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x181667858: shl edx, 0xb
    *(bytes<0>*)<sym> = t583;

    // 0x18166785b: or edx, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x181667869: mov r11d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x18166786c: shr r11d, 0x16
    *(bytes<0>*)<sym> = t586;

    // 0x181667876: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667884: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667897: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816678a6: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816678c1: shl r11d, 0x16
    *(bytes<0>*)<sym> = t587;

    // 0x1816678c5: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t588;

    // 0x1816678cb: or edx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1816678ce: imul r8d, dword ptr [rbp - 0x20], 0x449e08f7
    *(bytes<0>*)<sym> = t590;

    // 0x1816678f8: and r9d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1816678fb: and edi, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1816678fe: and r12d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x18166790b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t592;
    *(uint8_t*)0x7fff001fedae = t593;
    *(uint8_t*)0x7fff001fedad = t594;
    *(uint8_t*)0x7fff001fedac = t595;
    *(uint8_t*)0x7fff001fedab = t596;
    *(uint8_t*)0x7fff001fedaa = t597;
    *(uint8_t*)0x7fff001feda9 = t598;
    *(uint64_t*)0x7fff001feda8 = v5239;

    // 0x181667912: shr r13d, 0xe
    *(bytes<0>*)<sym> = t599;

    // 0x18166791a: and r13d, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x181667927: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667932: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667940: and r9d, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x181667949: and r10d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x18166794c: shl ebx, 0xe
    *(bytes<0>*)<sym> = t602;

    // 0x18166794f: or ebx, r12d
    *(bytes<0>*)<sym> = t603;

    // 0x181667959: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5447;

    // 0x181667960: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t604;

    // 0x181667967: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667972: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181667983: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18166799d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816679bb: movzx eax, r12b
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x1816679bf: shl eax, 0x1c
    *(bytes<0>*)<sym> = t607;

    // 0x1816679c2: and ebx, 0xfffffff
    *(bytes<0>*)<sym> = t608;

    // 0x1816679c8: or ebx, eax
    *(bytes<0>*)<sym> = t609;

    // 0x1816679ca: sub ebx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1816679d2: mov dword ptr [rsi + rcx], ebx
    *(uint8_t*)0x7fff001fed6b = t611;
    *(uint8_t*)0x7fff001fed6a = t612;
    *(uint8_t*)0x7fff001fed69 = t613;
    *(uint32_t*)0x7fff001fed68 = v5230;

    // 0x1816679f7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5681;

    // 0x181667ab8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t614;
    *(uint8_t*)0x7fff001fedee = t615;
    *(uint8_t*)0x7fff001feded = t616;
    *(uint8_t*)0x7fff001fedec = t617;
    *(uint8_t*)0x7fff001fedeb = t618;
    *(uint8_t*)0x7fff001fedea = t619;
    *(uint8_t*)0x7fff001fede9 = t620;
    *(uint64_t*)0x7fff001fede8 = v5826;

    // 0x181667b0b: cmp r10, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x181667b18: and r12d, edi
    *(bytes<0>*)<sym> = t622;

    // 0x181667bae: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t623;
    *(uint8_t*)0x7fff001fede6 = t624;
    *(uint8_t*)0x7fff001fede5 = t625;
    *(uint8_t*)0x7fff001fede4 = t626;
    *(uint8_t*)0x7fff001fede3 = t627;
    *(uint8_t*)0x7fff001fede2 = t628;
    *(uint8_t*)0x7fff001fede1 = t629;
    *(uint64_t*)0x7fff001fede0 = v6039;

    // 0x181667be1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t630;
    *(uint8_t*)0x7fff001fee1e = t631;
    *(uint8_t*)0x7fff001fee1d = t632;
    *(uint8_t*)0x7fff001fee1c = t633;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v6100;

    // 0x181667bf6: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t637;
    *(uint8_t*)0x7fff001fee16 = t638;
    *(uint8_t*)0x7fff001fee15 = t639;
    *(uint8_t*)0x7fff001fee14 = t640;
    *(uint8_t*)0x7fff001fee13 = t641;
    *(uint8_t*)0x7fff001fee12 = t642;
    *(uint8_t*)0x7fff001fee11 = t643;
    *(uint64_t*)0x7fff001fee10 = v6013;

    // 0x181667c1a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v6301;

    // 0x181667c5c: cmp r11, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x181667c67: and ecx, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x181667c73: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v6407;

    // 0x181667d29: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t660;
    *(uint8_t*)0x7fff001fed2e = t661;
    *(uint8_t*)0x7fff001fed2d = t662;
    *(uint8_t*)0x7fff001fed2c = t663;
    *(uint8_t*)0x7fff001fed2b = t664;
    *(uint8_t*)0x7fff001fed2a = t665;
    *(uint8_t*)0x7fff001fed29 = t666;
    *(uint64_t*)0x7fff001fed28 = v6610;

    // 0x181667d68: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t667;
    *(uint8_t*)0x7fff001fed96 = t668;
    *(uint8_t*)0x7fff001fed95 = t669;
    *(uint8_t*)0x7fff001fed94 = t670;
    *(uint8_t*)0x7fff001fed93 = t671;
    *(uint8_t*)0x7fff001fed92 = t672;
    *(uint8_t*)0x7fff001fed91 = t673;
    *(uint64_t*)0x7fff001fed90 = v6681;

    // 0x181667d88: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0xe1;
    *(uint8_t*)0x7fff001fed35 = 0x79;
    *(uint8_t*)0x7fff001fed34 = 0x4d;
    *(uint8_t*)0x7fff001fed33 = 0x4f;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0xb4;
    *(uint64_t*)0x7fff001fed30 = v6722;

    // 0x181667dde: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x9d;
    *(uint8_t*)0x7fff001fed3e = 0x28;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0x1a;
    *(uint8_t*)0x7fff001fed3b = 0xad;
    *(uint8_t*)0x7fff001fed3a = 0x4d;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v6833;

    // 0x181667e0f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xfd;
    *(uint8_t*)0x7fff001fed4e = 0x84;
    *(uint8_t*)0x7fff001fed4d = 0xe0;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x7c;
    *(uint8_t*)0x7fff001fed4a = 0xc8;
    *(uint8_t*)0x7fff001fed49 = 0x55;
    *(uint64_t*)0x7fff001fed48 = v6893;

    // 0x181667e3d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x2c;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0xe3;
    *(uint8_t*)0x7fff001fed54 = 0xdd;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x64;
    *(uint8_t*)0x7fff001fed51 = 0x59;
    *(uint64_t*)0x7fff001fed50 = v6951;

    // 0x181667e9a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xa9;
    *(uint8_t*)0x7fff001fedde = 0x43;
    *(uint8_t*)0x7fff001feddd = 0x5e;
    *(uint8_t*)0x7fff001feddc = 0x8a;
    *(uint8_t*)0x7fff001feddb = 0xf9;
    *(uint8_t*)0x7fff001fedda = 0x39;
    *(uint8_t*)0x7fff001fedd9 = 0x33;
    *(uint64_t*)0x7fff001fedd8 = v7059;

    // 0x181667ea9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t674;
    *(uint8_t*)0x7fff001fed9e = t675;
    *(uint8_t*)0x7fff001fed9d = t676;
    *(uint8_t*)0x7fff001fed9c = t677;
    *(uint8_t*)0x7fff001fed9b = t678;
    *(uint8_t*)0x7fff001fed9a = t679;
    *(uint8_t*)0x7fff001fed99 = t680;
    *(uint64_t*)0x7fff001fed98 = v7088;

    // 0x181667f5b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xb4;

    // 0x181667f63: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7298;

    // 0x181667f90: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7355;

    // 0x181667fc7: mov qword ptr [r9 + rcx], r14
    *(uint8_t*)0x7fff001fed6f = 0x44;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0x4d;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0x52;
    *(uint8_t*)0x7fff001fed69 = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v7410;

    // 0x181667fd2: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff02f = t681;
    *(uint8_t*)0x7fff001ff02e = t682;
    *(uint8_t*)0x7fff001ff02d = t683;
    *(uint8_t*)0x7fff001ff02c = t684;
    *(uint8_t*)0x7fff001ff02b = t685;
    *(uint8_t*)0x7fff001ff02a = t686;
    *(uint8_t*)0x7fff001ff029 = t687;
    *(uint64_t*)0x7fff001ff028 = v6765;

    // 0x181668035: mov dword ptr [rcx + r14], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x80;
    *(uint32_t*)0x7fff001ff020 = 0x80;

    // 0x181668056: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6189a75a864cce84;

    // 0x18166806e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7582;

    // 0x18166808d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7601;

    // 0x1816680a1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7622;

    // 0x1816680d4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x45;
    *(uint8_t*)0x7fff001fedc6 = 0x99;
    *(uint8_t*)0x7fff001fedc5 = 0x96;
    *(uint8_t*)0x7fff001fedc4 = 0xe6;
    *(uint8_t*)0x7fff001fedc3 = 0xb9;
    *(uint8_t*)0x7fff001fedc2 = 0x87;
    *(uint8_t*)0x7fff001fedc1 = 0x3b;
    *(uint64_t*)0x7fff001fedc0 = v7693;

    // 0x18166815a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7866;

    // 0x18166819c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7921;

    // 0x1816681a6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t688;
    *(uint8_t*)0x7fff001fedfe = t689;
    *(uint8_t*)0x7fff001fedfd = t690;
    *(uint8_t*)0x7fff001fedfc = t691;
    *(uint8_t*)0x7fff001fedfb = t692;
    *(uint8_t*)0x7fff001fedfa = t693;
    *(uint8_t*)0x7fff001fedf9 = t694;
    *(uint64_t*)0x7fff001fedf8 = v7994;

    // 0x1816681b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8019;

    // 0x1816681f2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7951;

    // 0x1816681f9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8129;

    // 0x181668218: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v8002;

    // 0x18166821b: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8169;

    // 0x18166830c: mov edx, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x18166830f: shl edx, cl
    *(bytes<0>*)<sym> = t703;

    // 0x181668319: xor edx, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x181668326: shr esi, cl
    *(bytes<0>*)<sym> = t705;

    // 0x181668328: xor esi, edx
    *(bytes<0>*)<sym> = t706;

    // 0x181668335: shl r10d, cl
    *(bytes<0>*)<sym> = t707;

    // 0x18166833f: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t708;
    *(uint8_t*)0x7fff001feebe = t709;
    *(uint8_t*)0x7fff001feebd = t710;
    *(uint8_t*)0x7fff001feebc = t711;
    *(uint8_t*)0x7fff001feebb = t712;
    *(uint8_t*)0x7fff001feeba = t713;
    *(uint8_t*)0x7fff001feeb9 = t714;
    *(uint64_t*)0x7fff001feeb8 = v8466;

    // 0x181668343: xor r10d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x181668352: imul r10d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x1816683ef: imul ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t717;

    // 0x18166841a: add ecx, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x18166841d: add ecx, 0xd6c375de
    *(bytes<0>*)<sym> = t719;

    // 0x18166848a: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t720;
    *(uint8_t*)0x7fff001feec6 = t721;
    *(uint8_t*)0x7fff001feec5 = t722;
    *(uint8_t*)0x7fff001feec4 = t723;
    *(uint8_t*)0x7fff001feec3 = t724;
    *(uint8_t*)0x7fff001feec2 = t725;
    *(uint8_t*)0x7fff001feec1 = t726;
    *(uint64_t*)0x7fff001feec0 = v8950;

    // 0x1816684bd: mov qword ptr [rbx + 0xc8], rcx
    *(uint64_t*)0x7fff001fef08 = v9005;

    // 0x1816684ed: mov qword ptr [rbx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t727;
    *(uint8_t*)0x7fff001fef66 = t728;
    *(uint8_t*)0x7fff001fef65 = t729;
    *(uint8_t*)0x7fff001fef64 = t730;
    *(uint8_t*)0x7fff001fef63 = t731;
    *(uint8_t*)0x7fff001fef62 = t732;
    *(uint8_t*)0x7fff001fef61 = t733;
    *(uint64_t*)0x7fff001fef60 = v9074;

    // 0x181668522: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9130;

    // 0x1816685c4: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint8_t*)0x7fff001fefd9 = t740;
    *(uint64_t*)0x7fff001fefd8 = v9305;

    // 0x1803d0290: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0295;

    // 0x1803d029d: call 0x18019c835
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1803d02a2;

    // 0x18019c835: push r15
    *(uint8_t*)0x7fff001feff7 = t741;
    *(uint8_t*)0x7fff001feff6 = t742;
    *(uint8_t*)0x7fff001feff5 = t743;
    *(uint8_t*)0x7fff001feff4 = t744;
    *(uint8_t*)0x7fff001feff3 = t745;
    *(uint8_t*)0x7fff001feff2 = t746;
    *(uint8_t*)0x7fff001feff1 = t747;
    *(uint64_t*)0x7fff001feff0 = v9552;

    // 0x18019c837: push r14
    *(uint8_t*)0x7fff001fefef = t748;
    *(uint8_t*)0x7fff001fefee = t749;
    *(uint8_t*)0x7fff001fefed = t750;
    *(uint8_t*)0x7fff001fefec = t751;
    *(uint8_t*)0x7fff001fefeb = t752;
    *(uint8_t*)0x7fff001fefea = t753;
    *(uint8_t*)0x7fff001fefe9 = t754;
    *(uint64_t*)0x7fff001fefe8 = v9556;

    // 0x18019c839: push r13
    *(uint8_t*)0x7fff001fefe7 = t755;
    *(uint8_t*)0x7fff001fefe6 = t756;
    *(uint8_t*)0x7fff001fefe5 = t757;
    *(uint8_t*)0x7fff001fefe4 = t758;
    *(uint8_t*)0x7fff001fefe3 = t759;
    *(uint8_t*)0x7fff001fefe2 = t760;
    *(uint8_t*)0x7fff001fefe1 = t761;
    *(uint64_t*)0x7fff001fefe0 = v9576;

    // 0x18019c83b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9566;

    // 0x18019c83d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t762;
    *(uint8_t*)0x7fff001fefd6 = t763;
    *(uint8_t*)0x7fff001fefd5 = t764;
    *(uint8_t*)0x7fff001fefd4 = t765;
    *(uint8_t*)0x7fff001fefd3 = t766;
    *(uint8_t*)0x7fff001fefd2 = t767;
    *(uint8_t*)0x7fff001fefd1 = t768;
    *(uint64_t*)0x7fff001fefd0 = v9572;

    // 0x18019c83e: push rdi
    *(uint8_t*)0x7fff001fefcf = t769;
    *(uint8_t*)0x7fff001fefce = t770;
    *(uint8_t*)0x7fff001fefcd = t771;
    *(uint8_t*)0x7fff001fefcc = t772;
    *(uint8_t*)0x7fff001fefcb = t773;
    *(uint8_t*)0x7fff001fefca = t774;
    *(uint8_t*)0x7fff001fefc9 = t775;
    *(uint64_t*)0x7fff001fefc8 = v9530;

    // 0x18019c83f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t776;
    *(uint8_t*)0x7fff001fefc6 = t777;
    *(uint8_t*)0x7fff001fefc5 = t778;
    *(uint8_t*)0x7fff001fefc4 = t779;
    *(uint8_t*)0x7fff001fefc3 = t780;
    *(uint8_t*)0x7fff001fefc2 = t781;
    *(uint8_t*)0x7fff001fefc1 = t782;
    *(uint64_t*)0x7fff001fefc0 = v9586;

    // 0x18019c840: push rbx
    *(uint8_t*)0x7fff001fefbf = t783;
    *(uint8_t*)0x7fff001fefbe = t784;
    *(uint8_t*)0x7fff001fefbd = t785;
    *(uint8_t*)0x7fff001fefbc = t786;
    *(uint8_t*)0x7fff001fefbb = t787;
    *(uint8_t*)0x7fff001fefba = t788;
    *(uint8_t*)0x7fff001fefb9 = t789;
    *(uint64_t*)0x7fff001fefb8 = v9564;

    // 0x18019c848: mov dword ptr [rsp + 0x34], r9d
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x7;
    *(uint32_t*)0x7fff001fef44 = 0x7;

    // 0x18019c850: mov edi, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x18019c88c: mov ecx, esi
    *(bytes<0>*)<sym> = t791;

    // 0x18019c88e: shl ecx, 5
    *(bytes<0>*)<sym> = t792;

    // 0x18019c891: sub ecx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x18019c893: sub ecx, esi
    *(bytes<0>*)<sym> = t794;

    // 0x18019c89a: shr eax, cl
    *(bytes<0>*)<sym> = t795;

    // 0x18019c89c: mov qword ptr [rsp + 0x50], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    *(bytes<0>*)<sym> = t796;

    // 0x18019c8ab: xor edx, 0x4142be84
    *(bytes<0>*)<sym> = t797;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    *(bytes<0>*)<sym> = t798;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    *(bytes<0>*)<sym> = t799;

    // 0x18019c8bf: and r8d, eax
    *(bytes<0>*)<sym> = t800;

    // 0x18019c8c5: and r9d, edx
    *(bytes<0>*)<sym> = t801;

    // 0x18019c8c8: imul ecx, esi, -0x42
    *(bytes<0>*)<sym> = t802;

    // 0x18019c8d1: shr r10d, cl
    *(bytes<0>*)<sym> = t803;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    *(bytes<0>*)<sym> = t804;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    *(bytes<0>*)<sym> = t805;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    *(bytes<0>*)<sym> = t806;

    // 0x18019c8e8: xor eax, 0x78204004
    *(bytes<0>*)<sym> = t807;

    // 0x18019c8f1: shr ebx, cl
    *(bytes<0>*)<sym> = t808;

    // 0x18019c8f3: and r11d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x18019c8f6: or r11d, r9d
    *(bytes<0>*)<sym> = t810;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    *(bytes<0>*)<sym> = t811;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    *(bytes<0>*)<sym> = t812;

    // 0x18019c905: and ecx, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x18019c907: or r8d, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    *(bytes<0>*)<sym> = t815;

    // 0x18019c911: xor r14d, 0x43951ce6
    *(bytes<0>*)<sym> = t816;

    // 0x18019c918: and r14d, edi
    *(bytes<0>*)<sym> = t817;

    // 0x18019c91b: imul ecx, esi, 0x6d
    *(bytes<0>*)<sym> = t818;

    // 0x18019c923: shr r9d, cl
    *(bytes<0>*)<sym> = t819;

    // 0x18019c926: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef3b = t820;
    *(uint8_t*)0x7fff001fef3a = t821;
    *(uint8_t*)0x7fff001fef39 = t822;
    *(uint32_t*)0x7fff001fef38 = v10027;

    // 0x18019c92b: or r8d, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x18019c92e: imul ecx, esi, 0x7c
    *(bytes<0>*)<sym> = t824;

    // 0x18019c934: shr r14d, cl
    *(bytes<0>*)<sym> = t825;

    // 0x18019c937: or r14d, r8d
    *(bytes<0>*)<sym> = t826;

    // 0x18019c93a: xor r14d, edx
    *(bytes<0>*)<sym> = t827;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    *(bytes<0>*)<sym> = t828;

    // 0x18019c943: xor ecx, 0xb4584c90
    *(bytes<0>*)<sym> = t829;

    // 0x18019c949: mov dword ptr [rsp + 0x30], edi
    *(uint8_t*)0x7fff001fef43 = t830;
    *(uint8_t*)0x7fff001fef42 = t831;
    *(uint8_t*)0x7fff001fef41 = t832;
    *(uint32_t*)0x7fff001fef40 = v9721;

    // 0x18019c94d: test edi, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    *(bytes<0>*)<sym> = t834;

    // 0x18019c957: xor ecx, 0x431f71ca
    *(bytes<0>*)<sym> = t835;

    // 0x18019c95d: test ebp, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x18019c961: imul eax, esi, 0x89f94019
    *(bytes<0>*)<sym> = t837;

    // 0x18019c967: xor eax, 0xd01cd741
    *(bytes<0>*)<sym> = t838;

    // 0x18019c979: or r14d, eax
    *(bytes<0>*)<sym> = t839;

    // 0x18019ca0f: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t840;
    *(uint8_t*)0x7fff001fef4e = t841;
    *(uint8_t*)0x7fff001fef4d = t842;
    *(uint8_t*)0x7fff001fef4c = t843;
    *(uint8_t*)0x7fff001fef4b = t844;
    *(uint8_t*)0x7fff001fef4a = t845;
    *(uint8_t*)0x7fff001fef49 = t846;
    *(uint64_t*)0x7fff001fef48 = v10200;

    // 0x18019ca47: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef57 = t847;
    *(uint8_t*)0x7fff001fef56 = t848;
    *(uint8_t*)0x7fff001fef55 = t849;
    *(uint8_t*)0x7fff001fef54 = t850;
    *(uint8_t*)0x7fff001fef53 = t851;
    *(uint8_t*)0x7fff001fef52 = t852;
    *(uint8_t*)0x7fff001fef51 = t853;
    *(uint64_t*)0x7fff001fef50 = v10251;

    // 0x18019ca52: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0xca;
    *(uint64_t*)0x7fff001fef08 = 0x18019ca54;

    // 0xa05c75dd9232c189: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t854;
    *(uint8_t*)0xa05c75dd9232c189 = t854;

    // 0xa05c75dd9232c18b: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t855;
    *(uint8_t*)0xa05c75dd9232c189 = t855;

    // 0xa05c75dd9232c18d: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t856;
    *(uint8_t*)0xa05c75dd9232c189 = t856;

    // 0xa05c75dd9232c18f: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t857;
    *(uint8_t*)0xa05c75dd9232c189 = t857;

    // 0xa05c75dd9232c191: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t858;
    *(uint8_t*)0xa05c75dd9232c189 = t858;

    // 0xa05c75dd9232c193: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t859;
    *(uint8_t*)0xa05c75dd9232c189 = t859;

    // 0xa05c75dd9232c195: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t860;
    *(uint8_t*)0xa05c75dd9232c189 = t860;

    // 0xa05c75dd9232c197: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t861;
    *(uint8_t*)0xa05c75dd9232c189 = t861;

    // 0xa05c75dd9232c199: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t862;
    *(uint8_t*)0xa05c75dd9232c189 = t862;

    // 0xa05c75dd9232c19b: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t863;
    *(uint8_t*)0xa05c75dd9232c189 = t863;

    // 0xa05c75dd9232c19d: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t864;
    *(uint8_t*)0xa05c75dd9232c189 = t864;

    // 0xa05c75dd9232c19f: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t865;
    *(uint8_t*)0xa05c75dd9232c189 = t865;

    // 0xa05c75dd9232c1a1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t866;
    *(uint8_t*)0xa05c75dd9232c189 = t866;

    // 0xa05c75dd9232c1a3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t867;
    *(uint8_t*)0xa05c75dd9232c189 = t867;

    // 0xa05c75dd9232c1a5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t868;
    *(uint8_t*)0xa05c75dd9232c189 = t868;

    // 0xa05c75dd9232c1a7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t869;
    *(uint8_t*)0xa05c75dd9232c189 = t869;

    // 0xa05c75dd9232c1a9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t870;
    *(uint8_t*)0xa05c75dd9232c189 = t870;

    // 0xa05c75dd9232c1ab: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t871;
    *(uint8_t*)0xa05c75dd9232c189 = t871;

    // 0xa05c75dd9232c1ad: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t872;
    *(uint8_t*)0xa05c75dd9232c189 = t872;

    // 0xa05c75dd9232c1af: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t873;
    *(uint8_t*)0xa05c75dd9232c189 = t873;

    // 0xa05c75dd9232c1b1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t874;
    *(uint8_t*)0xa05c75dd9232c189 = t874;

    // 0xa05c75dd9232c1b3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t875;
    *(uint8_t*)0xa05c75dd9232c189 = t875;

    // 0xa05c75dd9232c1b5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t876;
    *(uint8_t*)0xa05c75dd9232c189 = t876;

    // 0xa05c75dd9232c1b7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t877;
    *(uint8_t*)0xa05c75dd9232c189 = t877;

    // 0xa05c75dd9232c1b9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t878;
    *(uint8_t*)0xa05c75dd9232c189 = t878;

    // 0xa05c75dd9232c1bb: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t879;
    *(uint8_t*)0xa05c75dd9232c189 = t879;

    // 0xa05c75dd9232c1bd: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t880;
    *(uint8_t*)0xa05c75dd9232c189 = t880;

    // 0xa05c75dd9232c1bf: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t881;
    *(uint8_t*)0xa05c75dd9232c189 = t881;

    // 0xa05c75dd9232c1c1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t882;
    *(uint8_t*)0xa05c75dd9232c189 = t882;

    // 0xa05c75dd9232c1c3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t883;
    *(uint8_t*)0xa05c75dd9232c189 = t883;

    // 0xa05c75dd9232c1c5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t884;
    *(uint8_t*)0xa05c75dd9232c189 = t884;

    // 0xa05c75dd9232c1c7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t885;
    *(uint8_t*)0xa05c75dd9232c189 = t885;

    // 0xa05c75dd9232c1c9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t886;
    *(uint8_t*)0xa05c75dd9232c189 = t886;

    // 0xa05c75dd9232c1cb: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t887;
    *(uint8_t*)0xa05c75dd9232c189 = t887;

    // 0xa05c75dd9232c1cd: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t888;
    *(uint8_t*)0xa05c75dd9232c189 = t888;

    // 0xa05c75dd9232c1cf: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t889;
    *(uint8_t*)0xa05c75dd9232c189 = t889;

    // 0xa05c75dd9232c1d1: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t890;
    *(uint8_t*)0xa05c75dd9232c189 = t890;

    // 0xa05c75dd9232c1d3: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t891;
    *(uint8_t*)0xa05c75dd9232c189 = t891;

    // 0xa05c75dd9232c1d5: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t892;
    *(uint8_t*)0xa05c75dd9232c189 = t892;

    // 0xa05c75dd9232c1d7: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t893;
    *(uint8_t*)0xa05c75dd9232c189 = t893;

    // 0xa05c75dd9232c1d9: add byte ptr [rax], al
    *(uint8_t*)0xa05c75dd9232c189 = t894;
    *(uint8_t*)0xa05c75dd9232c189 = t894;
```
