# Devirtualized pseudocode — chain bdll_1803f5fc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5fc9` |
| seed | `0x1db3ed8ba74760cf` |
| insns_emulated | `3771` |
| expected_insns | `1084` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6a2df8378c93208f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1043 |
| raw mem_writes | 6659 |
| stmts after lifting | 2628 |
| constant-only writes before fold | 1371 |
| constant-only writes after fold  | 1371 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 806 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4d3b42ae3981b5fe
   rdx = 0x50
   r12 = 0xf383aebfa87a1e91
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x6a2df8378c932091
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3337 >> 0x1b)
    t3 = (v3446 ^ v3099)
    t4 = (v4195 ^ v4191)
    t5 = (v4197 * v4191)
    t6 = (v4208 >> 0x3c)
    t7 = (v4217 >> 0x20)
    t8 = (v4219 >> (zext<64>(extract<7:0>(v4210)) & 0x3f))
    t9 = (v4226 ^ v4204)
   t10 = (v4242 ^ v4240)
   t11 = (v4244 * v4240)
   t12 = (v4255 >> 0x3c)
   t13 = (v4275 >> 0x20)
   t14 = (v4277 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t15 = (v4233 * v4191)
   t16 = (v4284 ^ v4251)
   t17 = (v4295 * v4240)
   t18 = (v4291 ^ v4302)
   t19 = (v4315 ^ v4313)
   t20 = (v4317 * v4313)
   t21 = (v4328 >> 0x3c)
   t22 = (v4337 >> 0x20)
   t23 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t24 = (v4353 ^ v4306)
   t25 = (v4346 ^ v4324)
   t26 = (v4362 * v4313)
   t27 = (v4369 ^ v4302)
   t28 = (v4380 ^ v4373)
   t29 = (v4382 | v4355)
   t30 = (v4193 ^ v4396)
   t31 = (v4398 * v4396)
   t32 = (v4409 >> 0x3c)
   t33 = (v4418 >> 0x20)
   t34 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t35 = (v4427 ^ v4405)
   t36 = (v4434 * v4396)
   t37 = (v4441 ^ v4302)
   t38 = (v4452 ^ v4445)
   t39 = (v4454 | v4389)
   t40 = concat(0x0, ((v4500 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4510)
   t42 = concat(extract<63:8>(v4495), 0x0)
   t43 = concat(extract<63:8>(v4495), 0x44)
   t44 = (v4576 * v4578)
   t45 = (v4595 + v4580)
   t46 = (v4578 - v4597)
   t47 = (v5672 ^ v5670)
   t48 = (v5674 * v5670)
   t49 = (v5685 >> 0x3c)
   t50 = (v5694 >> 0x20)
   t51 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t52 = (v5703 ^ v5681)
   t53 = (v5710 * v5670)
   t54 = (v5717 ^ v4302)
   t55 = (v5747 + v5739)
   t56 = (v5749 - v5654)
   t57 = (v5768 - v5831)
   t58 = (v5835 * v4511)
   t59 = (v5831 + v5843)
   t60 = (v5797 + v5847)
   t61 = (v5847 + v5662)
   t62 = (v5869 ^ v5865)
   t63 = (v5871 * v5865)
   t64 = (v5882 >> 0x3c)
   t65 = (v5891 >> 0x20)
   t66 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
   t67 = (v5907 - v5857)
   t68 = (v5900 ^ v5878)
   t69 = (v5917 * v5865)
   t70 = (v5930 ^ v5928)
   t71 = (v5932 * v5928)
   t72 = (v5943 >> 0x3c)
   t73 = (v5952 >> 0x20)
   t74 = (v5954 >> (zext<64>(extract<7:0>(v5945)) & 0x3f))
   t75 = (v5961 ^ v5939)
   t76 = (v5968 * v5928)
   t77 = (v5975 ^ v5924)
   t78 = (v5986 ^ v5979)
   t79 = (v5997 ^ v5995)
   t80 = (v5999 * v5995)
   t81 = (v6010 >> 0x3c)
   t82 = (v6019 >> 0x20)
   t83 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
   t84 = (v6028 ^ v6006)
   t85 = (v6035 * v5995)
   t86 = (v6042 ^ v5924)
   t87 = (v6053 ^ v6046)
   t88 = (v6055 | v5988)
   t89 = concat(extract<63:8>(v5988), ((v6103 == 1) ? 0x1 : 0x0))
   t90 = (v6109 ^ v6107)
   t91 = (v6111 * v6107)
   t92 = (v6122 >> 0x3c)
   t93 = (v6131 >> 0x20)
   t94 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t95 = concat(extract<63:8>(v5988), 0x0)
   t96 = (v6140 ^ v6118)
   t97 = (v6154 * v6107)
   t98 = (v6161 ^ v5924)
   t99 = concat(0x0, ((v6187 == 1) ? 0x1 : 0x0))
  t100 = (v5867 ^ v6259)
  t101 = (v6261 * v6259)
  t102 = (v6272 >> 0x3c)
  t103 = (v6281 >> 0x20)
  t104 = (v6283 >> (zext<64>(extract<7:0>(v6274)) & 0x3f))
  t105 = (v6290 ^ v6268)
  t106 = (v6297 * v6259)
  t107 = (v6304 ^ v5924)
  t108 = (v6326 - v5662)
  t109 = (v6328 - v5831)
  t110 = (v6336 - v5843)
  t111 = (v6360 + v6352)
  t112 = -(v6415)
  t113 = (v6465 * v6461)
  t114 = (v6492 * v6486)
  t115 = (v6490 * v6463)
  t116 = zext<?>(v6506)
  t117 = zext<?>(v6509)
  t118 = zext<?>(v6517)
  t119 = zext<?>(v6520)
  t120 = (v6528 >> 0x1a)
  t121 = zext<?>(v6537)
  t122 = zext<?>(v6540)
  t123 = zext<?>(v6556)
  t124 = zext<?>(v6567)
  t125 = (v6557 << 0x1a)
  t126 = (v6575 | v6521)
  t127 = (v6415 >> 0x34)
  t128 = concat(extract<63:16>(v6589), (extract<15:0>(v6589) + zext<?>(v6598)))
  t129 = (v6612 & v6582)
  t130 = zext<?>(v6622)
  t131 = (v6623 << 0x34)
  t132 = (v6614 | v6625)
  t133 = (v6639 * v6486)
  t134 = (v6498 + v6641)
  t135 = (v6645 + v6632)
  t136 = (v6632 * v6461)
  t137 = (v6655 + v6645)
  t138 = (v6667 * v6502)
  t139 = (v6641 - v6675)
  t140 = (v6679 + v6669)
  t141 = (v6494 + v6467)
  t142 = (v6659 - v6675)
  t143 = (v6695 + v6675)
  t144 = (v6703 * v6719)
  t145 = (v6687 - v6721)
  t146 = (v6711 + v6721)
  t147 = (v6761 * v6755)
  t148 = (v6769 * v6755)
  t149 = (v6755 * v6775)
  t150 = (v6763 * v6757)
  t151 = (v6781 + v6777)
  t152 = (v6793 * v6757)
  t153 = zext<?>(v6816)
  t154 = (v6765 + v6795)
  t155 = (v6824 + v6817)
  t156 = (v6817 * v6775)
  t157 = (v6834 + v6824)
  t158 = (v6795 - v6846)
  t159 = (v6850 + v6771)
  t160 = (v6838 - v6846)
  t161 = (v6846 + v6785)
  t162 = (v6866 * v6719)
  t163 = (v6858 - v6882)
  t164 = (v6874 + v6882)
  t165 = concat(extract<63:8>(v6785), ((v4500 == 0) ? 0x1 : 0x0))
  t166 = (v6934 - v6936)
  t167 = zext<?>(v6956)
  t168 = (v6996 - v6998)
  t169 = concat(extract<63:8>(v6977), 0x1)
  t170 = concat(extract<63:8>(v6977), 0x0)
  t171 = (v7042 | v6719)
  t172 = (v7060 * v7000)
  t173 = (v7067 + v6998)
  t174 = -(v6936)
  t175 = (v7119 * v7126)
  t176 = (v7132 * v7128)
  t177 = (v7134 + v7126)
  t178 = (v7152 * v7128)
  t179 = (v7154 + v7148)
  t180 = (v7178 - v3645)
  t181 = (v7188 + v7180)
  t182 = -(v7210)
  t183 = (v7236 + v3260)
  t184 = -(v7271)
  t185 = (v7317 - v7319)
  t186 = (v7321 * v4558)
  t187 = (v7329 + v7319)
  t188 = -(v7333)
  t189 = (v8019 * v7928)
  t190 = (v8011 - v8021)
  t191 = (v8027 - v8025)
  t192 = (v8043 + v8035)
  t193 = (v8021 + v5778)
  t194 = (v8061 + v8053)
  t195 = (v8094 + v6308)
  t196 = (v8203 * v7928)
  t197 = (v8195 - v8205)
  t198 = (v8217 + v8209)
  t199 = (v8239 + v8205)
  t200 = (v8255 + v8130)
  t201 = (v8263 + v7649)
  t202 = (v8503 * v8501)
  t203 = (v8509 >> 0x20)
  t204 = (v8518 >> 0x3c)
  t205 = (v8511 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t206 = (v8527 ^ v8505)
  t207 = (v8536 * v8501)
  t208 = (v8543 ^ v8495)
  t209 = (v8554 * v8547)
  t210 = (v8560 ^ v8495)
  t211 = (v8562 ^ v8556)
  t212 = (v8592 * v8547)
  t213 = (v8598 - v8594)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2247)
  t271 = extract<55:48>(v2247)
  t272 = extract<47:40>(v2247)
  t273 = extract<39:32>(v2247)
  t274 = extract<31:24>(v2247)
  t275 = extract<23:16>(v2247)
  t276 = extract<15:8>(v2247)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v3008)
  t306 = extract<55:48>(v3008)
  t307 = extract<47:40>(v3008)
  t308 = extract<39:32>(v3008)
  t309 = extract<31:24>(v3008)
  t310 = extract<23:16>(v3008)
  t311 = extract<15:8>(v3008)
  t312 = extract<63:56>(v3021)
  t313 = extract<55:48>(v3021)
  t314 = extract<47:40>(v3021)
  t315 = extract<39:32>(v3021)
  t316 = extract<31:24>(v3021)
  t317 = extract<23:16>(v3021)
  t318 = extract<15:8>(v3021)
  t319 = extract<63:56>(v3047)
  t320 = extract<55:48>(v3047)
  t321 = extract<47:40>(v3047)
  t322 = extract<39:32>(v3047)
  t323 = extract<31:24>(v3047)
  t324 = extract<23:16>(v3047)
  t325 = extract<15:8>(v3047)
  t326 = extract<63:56>(v3060)
  t327 = extract<55:48>(v3060)
  t328 = extract<47:40>(v3060)
  t329 = extract<39:32>(v3060)
  t330 = extract<31:24>(v3060)
  t331 = extract<23:16>(v3060)
  t332 = extract<15:8>(v3060)
  t333 = extract<63:56>(v3073)
  t334 = extract<55:48>(v3073)
  t335 = extract<47:40>(v3073)
  t336 = extract<39:32>(v3073)
  t337 = extract<31:24>(v3073)
  t338 = extract<23:16>(v3073)
  t339 = extract<15:8>(v3073)
  t340 = extract<63:56>(v3086)
  t341 = extract<55:48>(v3086)
  t342 = extract<47:40>(v3086)
  t343 = extract<39:32>(v3086)
  t344 = extract<31:24>(v3086)
  t345 = extract<23:16>(v3086)
  t346 = extract<15:8>(v3086)
  t347 = extract<63:56>(v3099)
  t348 = extract<55:48>(v3099)
  t349 = extract<47:40>(v3099)
  t350 = extract<39:32>(v3099)
  t351 = extract<31:24>(v3099)
  t352 = extract<23:16>(v3099)
  t353 = extract<15:8>(v3099)
  t354 = extract<63:56>(v3125)
  t355 = extract<55:48>(v3125)
  t356 = extract<47:40>(v3125)
  t357 = extract<39:32>(v3125)
  t358 = extract<31:24>(v3125)
  t359 = extract<23:16>(v3125)
  t360 = extract<15:8>(v3125)
  t361 = extract<63:56>(v3138)
  t362 = extract<55:48>(v3138)
  t363 = extract<47:40>(v3138)
  t364 = extract<39:32>(v3138)
  t365 = extract<31:24>(v3138)
  t366 = extract<23:16>(v3138)
  t367 = extract<15:8>(v3138)
  t368 = extract<63:56>(v3339)
  t369 = extract<55:48>(v3339)
  t370 = extract<47:40>(v3339)
  t371 = extract<39:32>(v3339)
  t372 = extract<31:24>(v3339)
  t373 = extract<23:16>(v3339)
  t374 = extract<15:8>(v3339)
  t375 = extract<63:56>(v3454)
  t376 = extract<55:48>(v3454)
  t377 = extract<47:40>(v3454)
  t378 = extract<39:32>(v3454)
  t379 = extract<31:24>(v3454)
  t380 = extract<23:16>(v3454)
  t381 = extract<15:8>(v3454)
  t382 = extract<63:56>(v3525)
  t383 = extract<55:48>(v3525)
  t384 = extract<47:40>(v3525)
  t385 = extract<39:32>(v3525)
  t386 = extract<31:24>(v3525)
  t387 = extract<23:16>(v3525)
  t388 = extract<15:8>(v3525)
  t389 = ((v4500 == 0) ? 0x1 : 0x0)
  t390 = (extract<31:0>(v4504) & 0x1)
  t391 = extract<63:56>(v4511)
  t392 = extract<55:48>(v4511)
  t393 = extract<47:40>(v4511)
  t394 = extract<39:32>(v4511)
  t395 = extract<31:24>(v4510)
  t396 = extract<23:16>(v4510)
  t397 = extract<15:8>(v4510)
  t398 = extract<63:56>(v4558)
  t399 = extract<55:48>(v4558)
  t400 = extract<47:40>(v4558)
  t401 = extract<39:32>(v4558)
  t402 = extract<63:56>(v4580)
  t403 = extract<55:48>(v4580)
  t404 = extract<47:40>(v4580)
  t405 = extract<39:32>(v4580)
  t406 = extract<31:24>(v4580)
  t407 = extract<23:16>(v4580)
  t408 = extract<15:8>(v4580)
  t409 = extract<63:56>(v4654)
  t410 = extract<55:48>(v4654)
  t411 = extract<47:40>(v4654)
  t412 = extract<39:32>(v4654)
  t413 = extract<31:24>(v4654)
  t414 = extract<23:16>(v4654)
  t415 = extract<15:8>(v4654)
  t416 = extract<63:56>(v5749)
  t417 = extract<55:48>(v5749)
  t418 = extract<47:40>(v5749)
  t419 = extract<39:32>(v5749)
  t420 = extract<31:24>(v5749)
  t421 = extract<23:16>(v5749)
  t422 = extract<15:8>(v5749)
  t423 = (v6165 - v6172)
  t424 = extract<63:56>(v6308)
  t425 = extract<55:48>(v6308)
  t426 = extract<47:40>(v6308)
  t427 = extract<39:32>(v6308)
  t428 = extract<31:24>(v6308)
  t429 = extract<23:16>(v6308)
  t430 = extract<15:8>(v6308)
  t431 = extract<63:56>(v6387)
  t432 = extract<55:48>(v6387)
  t433 = extract<47:40>(v6387)
  t434 = extract<39:32>(v6387)
  t435 = extract<31:24>(v6387)
  t436 = extract<23:16>(v6387)
  t437 = extract<15:8>(v6387)
  t438 = extract<63:56>(v6442)
  t439 = extract<55:48>(v6442)
  t440 = extract<47:40>(v6442)
  t441 = extract<39:32>(v6442)
  t442 = extract<31:24>(v6442)
  t443 = extract<23:16>(v6442)
  t444 = extract<15:8>(v6442)
  t445 = extract<31:0>(v6415)
  t446 = (v6506 & 0x3ffffff)
  t447 = extract<31:0>((0x40 + v6415))
  t448 = (v6517 & 0x3ffffff)
  t449 = extract<31:0>(v6530)
  t450 = (v6537 & 0x3ffffff)
  t451 = (v6520 - v6509)
  t452 = (extract<31:0>(v6530) + zext<?>(v6550))
  t453 = (v6556 & 0x3ffffff)
  t454 = (v6567 - v6540)
  t455 = (extract<15:0>(v6589) + zext<?>(v6598))
  t456 = zext<?>(v6621)
  t457 = (0x7ffffff & extract<31:0>(v3138))
  t458 = zext<?>(v6955)
  t459 = extract<63:56>(v6977)
  t460 = extract<55:48>(v6977)
  t461 = extract<47:40>(v6977)
  t462 = extract<39:32>(v6977)
  t463 = extract<31:24>(v6977)
  t464 = extract<23:16>(v6977)
  t465 = extract<15:8>(v6977)
  t466 = extract<63:56>(v7093)
  t467 = extract<55:48>(v7093)
  t468 = extract<47:40>(v7093)
  t469 = extract<39:32>(v7093)
  t470 = extract<31:24>(v7093)
  t471 = extract<23:16>(v7093)
  t472 = extract<15:8>(v7093)
  t473 = extract<63:56>(v7252)
  t474 = extract<55:48>(v7252)
  t475 = extract<47:40>(v7252)
  t476 = extract<39:32>(v7252)
  t477 = extract<31:24>(v7252)
  t478 = extract<23:16>(v7252)
  t479 = extract<15:8>(v7252)
  t480 = extract<63:56>(v7298)
  t481 = extract<55:48>(v7298)
  t482 = extract<47:40>(v7298)
  t483 = extract<39:32>(v7298)
  t484 = extract<31:24>(v7298)
  t485 = extract<23:16>(v7298)
  t486 = extract<15:8>(v7298)
  t487 = extract<63:56>(v7355)
  t488 = extract<55:48>(v7355)
  t489 = extract<47:40>(v7355)
  t490 = extract<39:32>(v7355)
  t491 = extract<31:24>(v7355)
  t492 = extract<23:16>(v7355)
  t493 = extract<15:8>(v7355)
  t494 = extract<63:56>(v7649)
  t495 = extract<55:48>(v7649)
  t496 = extract<47:40>(v7649)
  t497 = extract<39:32>(v7649)
  t498 = extract<31:24>(v7649)
  t499 = extract<23:16>(v7649)
  t500 = extract<15:8>(v7649)
  t501 = extract<63:56>(v7662)
  t502 = extract<55:48>(v7662)
  t503 = extract<47:40>(v7662)
  t504 = extract<39:32>(v7662)
  t505 = extract<31:24>(v7662)
  t506 = extract<23:16>(v7662)
  t507 = extract<15:8>(v7662)
  t508 = extract<63:56>(v6745)
  t509 = extract<55:48>(v6745)
  t510 = extract<47:40>(v6745)
  t511 = extract<39:32>(v6745)
  t512 = extract<31:24>(v6745)
  t513 = extract<23:16>(v6745)
  t514 = extract<15:8>(v6745)
  t515 = extract<63:56>(v7686)
  t516 = extract<55:48>(v7686)
  t517 = extract<47:40>(v7686)
  t518 = extract<39:32>(v7686)
  t519 = extract<31:24>(v7686)
  t520 = extract<23:16>(v7686)
  t521 = extract<15:8>(v7686)
  t522 = extract<63:56>(v6908)
  t523 = extract<55:48>(v6908)
  t524 = extract<47:40>(v6908)
  t525 = extract<39:32>(v6908)
  t526 = extract<31:24>(v6908)
  t527 = extract<23:16>(v6908)
  t528 = extract<15:8>(v6908)
  t529 = extract<63:56>(v7071)
  t530 = extract<55:48>(v7071)
  t531 = extract<47:40>(v7071)
  t532 = extract<39:32>(v7071)
  t533 = extract<31:24>(v7071)
  t534 = extract<23:16>(v7071)
  t535 = extract<15:8>(v7071)
  t536 = extract<63:56>(v7721)
  t537 = extract<55:48>(v7721)
  t538 = extract<47:40>(v7721)
  t539 = extract<39:32>(v7721)
  t540 = extract<31:24>(v7721)
  t541 = extract<23:16>(v7721)
  t542 = extract<15:8>(v7721)
  t543 = extract<63:56>(v7170)
  t544 = extract<55:48>(v7170)
  t545 = extract<47:40>(v7170)
  t546 = extract<39:32>(v7170)
  t547 = extract<31:24>(v7170)
  t548 = extract<23:16>(v7170)
  t549 = extract<15:8>(v7170)
  t550 = extract<63:56>(v7234)
  t551 = extract<55:48>(v7234)
  t552 = extract<47:40>(v7234)
  t553 = extract<39:32>(v7234)
  t554 = extract<31:24>(v7234)
  t555 = extract<23:16>(v7234)
  t556 = extract<15:8>(v7234)
  t557 = extract<63:56>(v7767)
  t558 = extract<55:48>(v7767)
  t559 = extract<47:40>(v7767)
  t560 = extract<39:32>(v7767)
  t561 = extract<31:24>(v7767)
  t562 = extract<23:16>(v7767)
  t563 = extract<15:8>(v7767)
  t564 = extract<63:56>(v7780)
  t565 = extract<55:48>(v7780)
  t566 = extract<47:40>(v7780)
  t567 = extract<39:32>(v7780)
  t568 = extract<31:24>(v7780)
  t569 = extract<23:16>(v7780)
  t570 = extract<15:8>(v7780)
  t571 = extract<63:56>(v7793)
  t572 = extract<55:48>(v7793)
  t573 = extract<47:40>(v7793)
  t574 = extract<39:32>(v7793)
  t575 = extract<31:24>(v7793)
  t576 = extract<23:16>(v7793)
  t577 = extract<15:8>(v7793)
  t578 = extract<63:56>(v8075)
  t579 = extract<55:48>(v8075)
  t580 = extract<47:40>(v8075)
  t581 = extract<39:32>(v8075)
  t582 = extract<31:24>(v8075)
  t583 = extract<23:16>(v8075)
  t584 = extract<15:8>(v8075)
  t585 = extract<63:56>(v8327)
  t586 = extract<55:48>(v8327)
  t587 = extract<47:40>(v8327)
  t588 = extract<39:32>(v8327)
  t589 = extract<31:24>(v8327)
  t590 = extract<23:16>(v8327)
  t591 = extract<15:8>(v8327)
  t592 = extract<63:56>(v8331)
  t593 = extract<55:48>(v8331)
  t594 = extract<47:40>(v8331)
  t595 = extract<39:32>(v8331)
  t596 = extract<31:24>(v8331)
  t597 = extract<23:16>(v8331)
  t598 = extract<15:8>(v8331)
  t599 = extract<63:56>(v8351)
  t600 = extract<55:48>(v8351)
  t601 = extract<47:40>(v8351)
  t602 = extract<39:32>(v8351)
  t603 = extract<31:24>(v8351)
  t604 = extract<23:16>(v8351)
  t605 = extract<15:8>(v8351)
  t606 = extract<63:56>(v8341)
  t607 = extract<55:48>(v8341)
  t608 = extract<47:40>(v8341)
  t609 = extract<39:32>(v8341)
  t610 = extract<31:24>(v8341)
  t611 = extract<23:16>(v8341)
  t612 = extract<15:8>(v8341)
  t613 = extract<63:56>(v8347)
  t614 = extract<55:48>(v8347)
  t615 = extract<47:40>(v8347)
  t616 = extract<39:32>(v8347)
  t617 = extract<31:24>(v8347)
  t618 = extract<23:16>(v8347)
  t619 = extract<15:8>(v8347)
  t620 = extract<63:56>(v8305)
  t621 = extract<55:48>(v8305)
  t622 = extract<47:40>(v8305)
  t623 = extract<39:32>(v8305)
  t624 = extract<31:24>(v8305)
  t625 = extract<23:16>(v8305)
  t626 = extract<15:8>(v8305)
  t627 = extract<63:56>(v8361)
  t628 = extract<55:48>(v8361)
  t629 = extract<47:40>(v8361)
  t630 = extract<39:32>(v8361)
  t631 = extract<31:24>(v8361)
  t632 = extract<23:16>(v8361)
  t633 = extract<15:8>(v8361)
  t634 = extract<63:56>(v8339)
  t635 = extract<55:48>(v8339)
  t636 = extract<47:40>(v8339)
  t637 = extract<39:32>(v8339)
  t638 = extract<31:24>(v8339)
  t639 = extract<23:16>(v8339)
  t640 = extract<15:8>(v8339)
  t641 = extract<63:56>(v8499)
  t642 = extract<55:48>(v8499)
  t643 = extract<47:40>(v8499)
  t644 = extract<39:32>(v8499)
  t645 = extract<31:24>(v8499)
  t646 = extract<23:16>(v8499)
  t647 = extract<15:8>(v8499)
  t648 = extract<63:56>(v8311)
  t649 = extract<55:48>(v8311)
  t650 = extract<47:40>(v8311)
  t651 = extract<39:32>(v8311)
  t652 = extract<31:24>(v8311)
  t653 = extract<23:16>(v8311)
  t654 = extract<15:8>(v8311)
  t655 = extract<7:0>(v8499)
  t656 = (0x2 * extract<7:0>(v8499))
  t657 = (0x3 * extract<7:0>(v8499))
  t658 = (0x4 * extract<7:0>(v8499))
  t659 = (0x5 * extract<7:0>(v8499))
  t660 = (0x6 * extract<7:0>(v8499))
  t661 = (0x7 * extract<7:0>(v8499))
  t662 = (0x8 * extract<7:0>(v8499))
  t663 = (0x9 * extract<7:0>(v8499))
  t664 = (0xa * extract<7:0>(v8499))
  t665 = (0xb * extract<7:0>(v8499))
  t666 = (0xc * extract<7:0>(v8499))
  t667 = (0xd * extract<7:0>(v8499))
  t668 = (0xe * extract<7:0>(v8499))
  t669 = (0xf * extract<7:0>(v8499))
  t670 = (0x10 * extract<7:0>(v8499))
  t671 = (0x11 * extract<7:0>(v8499))
  t672 = (0x12 * extract<7:0>(v8499))
  t673 = (0x13 * extract<7:0>(v8499))
  t674 = (0x14 * extract<7:0>(v8499))
  t675 = (0x15 * extract<7:0>(v8499))
  t676 = (0x16 * extract<7:0>(v8499))
  t677 = (0x17 * extract<7:0>(v8499))
  t678 = (0x18 * extract<7:0>(v8499))
  t679 = (0x19 * extract<7:0>(v8499))
  t680 = (0x1a * extract<7:0>(v8499))
  t681 = (0x1b * extract<7:0>(v8499))
  t682 = (0x1c * extract<7:0>(v8499))
  t683 = (0x1d * extract<7:0>(v8499))
  t684 = (0x1e * extract<7:0>(v8499))
  t685 = (0x1f * extract<7:0>(v8499))
  t686 = (0x20 * extract<7:0>(v8499))
  t687 = (0x21 * extract<7:0>(v8499))
  t688 = (0x22 * extract<7:0>(v8499))
  t689 = (0x23 * extract<7:0>(v8499))
  t690 = (0x24 * extract<7:0>(v8499))
  t691 = (0x25 * extract<7:0>(v8499))
  t692 = (0x26 * extract<7:0>(v8499))
  t693 = (0x27 * extract<7:0>(v8499))
  t694 = (0x28 * extract<7:0>(v8499))
  t695 = (0x29 * extract<7:0>(v8499))
  t696 = (0x2a * extract<7:0>(v8499))
  t697 = (0x2b * extract<7:0>(v8499))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18083d59f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181266f92: mov rbp, rsp
    rbp = v2783;

    // 0x181266f9c: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x181266fa4: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x181266fb3: mov rcx, rdx
    rcx = v2809;

    // 0x181266fb6: mov r8, rdx
    r8 = v2809;

    // 0x181266fb9: sub rcx, r14
    rcx = t1;

    // 0x181266fd5: mov rdi, rdx
    rdi = v2851;

    // 0x181266fdc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x181267021: mov rdx, r8
    rdx = v2813;

    // 0x18126703f: add rdi, r11
    rdi = v2866;

    // 0x181267049: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x181267054: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181267060: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x18126706c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181267078: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181267084: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181267093: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18126709f: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1812670ae: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x1812670c9: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1812670d8: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1812670e7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1812670f3: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x181267128: mov rdi, rdx
    rdi = v2934;

    // 0x181267142: add rcx, r8
    rcx = v3236;

    // 0x18126716d: mov rcx, rdx
    rcx = v2934;

    // 0x18126718c: mov r8, r10
    r8 = v3138;

    // 0x18126718f: shr r8, cl
    r8 = t2;

    // 0x18126719c: add rsi, rdi
    rsi = v3357;

    // 0x1812671ba: mov rsi, rdx
    rsi = v2934;

    // 0x1812671d4: add rcx, rdi
    rcx = v3419;

    // 0x1812671f1: xor rdi, rbx
    rdi = t3;

    // 0x18126720f: mov rsi, rdx
    rsi = v2934;

    // 0x181267229: add rcx, rdi
    rcx = v3507;

    // 0x181267236: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3125;

    // 0x18126724e: mov rsi, rdx
    rsi = v2934;

    // 0x181267268: add rcx, rdi
    rcx = v3571;

    // 0x181267275: mov rax, qword ptr [rbp - 0xb8]
    rax = v3177;

    // 0x1812672eb: mov r10, r13
    r10 = v2807;

    // 0x1812672f2: mov rsi, r11
    rsi = v2866;

    // 0x181267316: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3752;

    // 0x181267337: mov rbx, r13
    rbx = v3768;

    // 0x181267347: mov r9, r13
    r9 = v3768;

    // 0x18126737f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2851;

    // 0x181267387: add rcx, rax
    rcx = v3635;

    // 0x181267395: mov rdx, rdi
    rdx = v3869;

    // 0x18126744f: mov rax, qword ptr [rbp - 0x70]
    rax = v3073;

    // 0x181267453: mov rdx, rax
    rdx = v4193;

    // 0x181267456: xor rdx, r11
    rdx = t4;

    // 0x181267459: imul rdx, r11
    rdx = t5;

    // 0x18126745d: mov rcx, rdx
    rcx = v4204;

    // 0x181267460: shr rcx, 0x3c
    rcx = t6;

    // 0x181267464: mov r10, rdx
    r10 = v4204;

    // 0x181267467: shr r10, 0x20
    r10 = t7;

    // 0x18126746b: shr r10, cl
    r10 = t8;

    // 0x18126746e: xor r10, rdx
    r10 = t9;

    // 0x18126747b: mov r14, rax
    r14 = v4193;

    // 0x18126747e: xor r14, rdx
    r14 = t10;

    // 0x181267481: imul r14, rdx
    r14 = t11;

    // 0x181267485: mov rcx, r14
    rcx = v4251;

    // 0x181267488: shr rcx, 0x3c
    rcx = t12;

    // 0x181267493: mov r12, r14
    r12 = v4251;

    // 0x181267496: shr r12, 0x20
    r12 = t13;

    // 0x18126749a: shr r12, cl
    r12 = t14;

    // 0x18126749d: imul r10, r11
    r10 = t15;

    // 0x1812674a1: xor r12, r14
    r12 = t16;

    // 0x1812674a4: imul r12, rdx
    r12 = t17;

    // 0x1812674a8: xor r10, r12
    r10 = t18;

    // 0x1812674b5: mov r11, rax
    r11 = v4193;

    // 0x1812674b8: xor r11, rdx
    r11 = t19;

    // 0x1812674bb: imul r11, rdx
    r11 = t20;

    // 0x1812674bf: mov rcx, r11
    rcx = v4324;

    // 0x1812674c2: shr rcx, 0x3c
    rcx = t21;

    // 0x1812674c6: mov r14, r11
    r14 = v4324;

    // 0x1812674c9: shr r14, 0x20
    r14 = t22;

    // 0x1812674cd: shr r14, cl
    r14 = t23;

    // 0x1812674da: xor rcx, r10
    rcx = t24;

    // 0x1812674dd: xor r14, r11
    r14 = t25;

    // 0x1812674e0: imul r14, rdx
    r14 = t26;

    // 0x1812674e4: xor r14, r12
    r14 = t27;

    // 0x1812674f1: xor r10, r14
    r10 = t28;

    // 0x1812674f4: or r10, rcx
    r10 = t29;

    // 0x181267501: xor rax, rdx
    rax = t30;

    // 0x181267504: imul rax, rdx
    rax = t31;

    // 0x181267508: mov rcx, rax
    rcx = v4405;

    // 0x18126750b: shr rcx, 0x3c
    rcx = t32;

    // 0x18126750f: mov r14, rax
    r14 = v4405;

    // 0x181267512: shr r14, 0x20
    r14 = t33;

    // 0x181267516: shr r14, cl
    r14 = t34;

    // 0x181267519: xor r14, rax
    r14 = t35;

    // 0x18126751c: imul r14, rdx
    r14 = t36;

    // 0x181267520: xor r14, r12
    r14 = t37;

    // 0x18126752d: xor rcx, r14
    rcx = t38;

    // 0x181267530: mov r11, qword ptr [rbp - 0x20]
    r11 = v2851;

    // 0x181267534: mov rax, qword ptr [rbp - 0x10]
    rax = v4172;

    // 0x181267540: mov rax, qword ptr [rbp - 0x30]
    rax = v2807;

    // 0x18126754b: or rcx, r10
    rcx = t39;

    // 0x181267553: sete al
    rax = t40;

    // 0x18126755a: and eax, dword ptr [rbp - 0x18]
    rax = t41;

    // 0x181267561: mov cl, byte ptr [rbp - 1]
    rcx = t42;

    // 0x181267564: or cl, dl
    rcx = t43;

    // 0x181267573: or rcx, rax
    rcx = v4511;

    // 0x18126757d: mov rax, rcx
    rax = v4558;

    // 0x181267580: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2944;

    // 0x181267584: imul rax, rcx
    rax = t44;

    // 0x18126758c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3112;

    // 0x181267590: add rdx, rax
    rdx = t45;

    // 0x181267593: sub rcx, rdx
    rcx = t46;

    // 0x1812675b8: add rcx, qword ptr [rsi + rax]
    rcx = v4605;

    // 0x1812675c0: mov rcx, rax
    rcx = v4613;

    // 0x1812675e7: mov r8, rcx
    r8 = v4673;

    // 0x1812675ff: mov r10, r11
    r10 = v4461;

    // 0x181267617: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3151;

    // 0x18126761b: mov rsi, rdi
    rsi = v4786;

    // 0x18126761e: xor rsi, rdx
    rsi = v4784;

    // 0x181267625: mov rcx, rsi
    rcx = v4797;

    // 0x18126762c: mov rax, rsi
    rax = v4797;

    // 0x18126764d: mov rsi, rdi
    rsi = v4786;

    // 0x181267650: xor rsi, rdx
    rsi = v4853;

    // 0x181267657: mov rcx, rsi
    rcx = v4864;

    // 0x18126765e: mov r9, rsi
    r9 = v4864;

    // 0x18126767c: mov r11, rdi
    r11 = v4786;

    // 0x18126767f: xor r11, rdx
    r11 = v4911;

    // 0x181267686: mov rcx, r11
    rcx = v4922;

    // 0x18126768d: mov r8, r11
    r8 = v4922;

    // 0x1812676b8: mov r9, rdi
    r9 = v4786;

    // 0x1812676bb: xor r9, rdx
    r9 = v4979;

    // 0x1812676c2: mov rcx, r9
    rcx = v4990;

    // 0x1812676c9: mov r11, r9
    r11 = v4990;

    // 0x181267711: mov r8, rdi
    r8 = v4786;

    // 0x181267714: xor r8, rdx
    r8 = v5086;

    // 0x18126771b: mov rcx, r8
    rcx = v5097;

    // 0x181267722: mov r9, r8
    r9 = v5097;

    // 0x181267751: mov r14, rax
    r14 = v5165;

    // 0x18126775e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2807;

    // 0x181267786: mov r8, rdi
    r8 = v4786;

    // 0x181267789: xor r8, rdx
    r8 = v5206;

    // 0x181267790: mov rcx, r8
    rcx = v5217;

    // 0x181267797: mov rax, r8
    rax = v5217;

    // 0x1812677b2: mov r8, rdi
    r8 = v4786;

    // 0x1812677b5: xor r8, rdx
    r8 = v5257;

    // 0x1812677bc: mov rcx, r8
    rcx = v5268;

    // 0x1812677c3: mov r9, r8
    r9 = v5268;

    // 0x1812677e1: mov r8, rdi
    r8 = v4786;

    // 0x1812677e4: xor r8, rdx
    r8 = v5315;

    // 0x1812677eb: mov rcx, r8
    rcx = v5326;

    // 0x1812677f2: mov r11, r8
    r11 = v5326;

    // 0x181267845: sub r8, r14
    r8 = v5433;

    // 0x181267848: imul r8, r9
    r8 = v5435;

    // 0x18126785c: mov r11, rdi
    r11 = v4786;

    // 0x18126785f: xor r11, r9
    r11 = v5456;

    // 0x181267866: mov rcx, r11
    rcx = v5467;

    // 0x18126786d: mov rbx, r11
    rbx = v5467;

    // 0x18126789d: mov r10, rdx
    r10 = v5548;

    // 0x1812678ae: mov r9, rdi
    r9 = v4786;

    // 0x1812678b1: xor r9, rsi
    r9 = v5554;

    // 0x1812678b8: mov rcx, r9
    rcx = v5565;

    // 0x1812678bf: mov r11, r9
    r11 = v5565;

    // 0x1812678da: lea rax, [r14 + r8]
    rax = v5443;

    // 0x1812678f2: add r8, rbx
    r8 = v5443;

    // 0x1812678f5: add rbx, rax
    rbx = v5630;

    // 0x181267902: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3073;

    // 0x181267906: xor rdx, rax
    rdx = t47;

    // 0x181267909: imul rdx, rax
    rdx = t48;

    // 0x18126790d: mov rcx, rdx
    rcx = v5681;

    // 0x181267910: shr rcx, 0x3c
    rcx = t49;

    // 0x181267914: mov rsi, rdx
    rsi = v5681;

    // 0x181267917: shr rsi, 0x20
    rsi = t50;

    // 0x18126791b: shr rsi, cl
    rsi = t51;

    // 0x18126791e: xor rsi, rdx
    rsi = t52;

    // 0x181267921: imul rsi, rax
    rsi = t53;

    // 0x181267925: xor rsi, r12
    rsi = t54;

    // 0x18126792f: sub rsi, r14
    rsi = v5721;

    // 0x18126793c: add r10, rsi
    r10 = t55;

    // 0x181267946: sub r10, r8
    r10 = t56;

    // 0x181267949: mov rax, qword ptr [rbp - 0xc0]
    rax = v2995;

    // 0x181267950: add rax, r14
    rax = v5776;

    // 0x18126795e: mov rax, qword ptr [rbp - 0x18]
    rax = v2885;

    // 0x18126797c: imul r14, rax
    r14 = v5823;

    // 0x181267980: sub r10, r14
    r10 = t57;

    // 0x181267983: imul r10, qword ptr [rbp - 0x60]
    r10 = t58;

    // 0x181267988: lea rdx, [r14 + r10]
    rdx = t59;

    // 0x18126798c: add r15, rdx
    r15 = t60;

    // 0x18126798f: add rdx, rbx
    rdx = t61;

    // 0x18126799c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3099;

    // 0x1812679a3: mov r12, rdi
    r12 = v5867;

    // 0x1812679a6: xor r12, r11
    r12 = t62;

    // 0x1812679a9: imul r12, r11
    r12 = t63;

    // 0x1812679ad: mov rcx, r12
    rcx = v5878;

    // 0x1812679b0: shr rcx, 0x3c
    rcx = t64;

    // 0x1812679b4: mov r9, r12
    r9 = v5878;

    // 0x1812679b7: shr r9, 0x20
    r9 = t65;

    // 0x1812679bb: shr r9, cl
    r9 = t66;

    // 0x1812679c8: sub r8, rdx
    r8 = t67;

    // 0x1812679cb: xor r9, r12
    r9 = t68;

    // 0x1812679ce: imul r9, r11
    r9 = t69;

    // 0x1812679dc: mov r11, rdi
    r11 = v5867;

    // 0x1812679df: xor r11, rdx
    r11 = t70;

    // 0x1812679e2: imul r11, rdx
    r11 = t71;

    // 0x1812679e6: mov rcx, r11
    rcx = v5939;

    // 0x1812679e9: shr rcx, 0x3c
    rcx = t72;

    // 0x1812679ed: mov r12, r11
    r12 = v5939;

    // 0x1812679f0: shr r12, 0x20
    r12 = t73;

    // 0x1812679f4: shr r12, cl
    r12 = t74;

    // 0x1812679f7: xor r12, r11
    r12 = t75;

    // 0x1812679fa: imul r12, rdx
    r12 = t76;

    // 0x1812679fe: xor r12, r9
    r12 = t77;

    // 0x181267a0b: xor rdx, r12
    rdx = t78;

    // 0x181267a18: mov r12, rdi
    r12 = v5867;

    // 0x181267a1b: xor r12, r11
    r12 = t79;

    // 0x181267a1e: imul r12, r11
    r12 = t80;

    // 0x181267a22: mov rcx, r12
    rcx = v6006;

    // 0x181267a25: shr rcx, 0x3c
    rcx = t81;

    // 0x181267a29: mov r13, r12
    r13 = v6006;

    // 0x181267a2c: shr r13, 0x20
    r13 = t82;

    // 0x181267a30: shr r13, cl
    r13 = t83;

    // 0x181267a33: xor r13, r12
    r13 = t84;

    // 0x181267a36: imul r13, r11
    r13 = t85;

    // 0x181267a3a: xor r13, r9
    r13 = t86;

    // 0x181267a47: xor rcx, r13
    rcx = t87;

    // 0x181267a4a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2851;

    // 0x181267a61: add r15, r8
    r15 = v5849;

    // 0x181267a64: or rcx, rdx
    rcx = t88;

    // 0x181267a67: sete dl
    rdx = t89;

    // 0x181267a74: mov rax, rdi
    rax = v5867;

    // 0x181267a77: xor rax, r12
    rax = t90;

    // 0x181267a7a: imul rax, r12
    rax = t91;

    // 0x181267a7e: mov rcx, rax
    rcx = v6118;

    // 0x181267a81: shr rcx, 0x3c
    rcx = t92;

    // 0x181267a85: mov r13, rax
    r13 = v6118;

    // 0x181267a88: shr r13, 0x20
    r13 = t93;

    // 0x181267a8c: shr r13, cl
    r13 = t94;

    // 0x181267a8f: and dl, sil
    rdx = t95;

    // 0x181267a92: xor r13, rax
    r13 = t96;

    // 0x181267a95: imul r13, r12
    r13 = t97;

    // 0x181267a99: xor r13, r9
    r13 = t98;

    // 0x181267aab: mov rax, qword ptr [rbp - 0x10]
    rax = v4465;

    // 0x181267abe: mov rax, qword ptr [rbp - 0x40]
    rax = v4744;

    // 0x181267aca: mov rax, r11
    rax = v6191;

    // 0x181267acd: sete cl
    rcx = t99;

    // 0x181267ad0: mov r11, rcx
    r11 = v6223;

    // 0x181267add: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5055;

    // 0x181267ae1: add rcx, qword ptr [rsi + rax]
    rcx = v6227;

    // 0x181267af9: xor rdi, rax
    rdi = t100;

    // 0x181267afc: imul rdi, rax
    rdi = t101;

    // 0x181267b00: mov rcx, rdi
    rcx = v6268;

    // 0x181267b03: shr rcx, 0x3c
    rcx = t102;

    // 0x181267b07: mov r12, rdi
    r12 = v6268;

    // 0x181267b0a: shr r12, 0x20
    r12 = t103;

    // 0x181267b0e: shr r12, cl
    r12 = t104;

    // 0x181267b11: xor r12, rdi
    r12 = t105;

    // 0x181267b14: imul r12, rax
    r12 = t106;

    // 0x181267b18: xor r12, r9
    r12 = t107;

    // 0x181267b1f: mov rax, r12
    rax = v6308;

    // 0x181267b22: sub rax, rbx
    rax = t108;

    // 0x181267b25: sub rax, r14
    rax = t109;

    // 0x181267b28: sub rax, r10
    rax = t110;

    // 0x181267b2b: sub rax, r8
    rax = v6344;

    // 0x181267b38: add rdx, rax
    rdx = t111;

    // 0x181267b3b: mov rcx, r11
    rcx = v6252;

    // 0x181267b46: add rdx, r15
    rdx = v6090;

    // 0x181267b50: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5594;

    // 0x181267b54: or rsi, qword ptr [rbp - 0xc8]
    rsi = v5415;

    // 0x181267b5b: mov r11, qword ptr [rbp - 0x120]
    r11 = v3008;

    // 0x181267b62: mov rax, qword ptr [rbp - 0x58]
    rax = v4628;

    // 0x181267b66: sub rax, r11
    rax = t112;

    // 0x181267b69: mov r10, qword ptr [rbp - 0x48]
    r10 = v6073;

    // 0x181267b6d: or r10, rcx
    r10 = v6370;

    // 0x181267b74: mov r12, r10
    r12 = v6429;

    // 0x181267b77: add rax, r11
    rax = v6415;

    // 0x181267b88: mov rax, qword ptr [rbp - 0x128]
    rax = v3021;

    // 0x181267b8f: mov rcx, rax
    rcx = v6463;

    // 0x181267b92: imul rcx, rdx
    rcx = t113;

    // 0x181267b96: mov rdi, rsi
    rdi = v6408;

    // 0x181267b99: mov rbx, rsi
    rbx = v6408;

    // 0x181267ba0: imul rdi, rax
    rdi = v6463;

    // 0x181267bb2: imul r13, rdi
    r13 = t114;

    // 0x181267bb6: imul rsi, rax
    rsi = t115;

    // 0x181267bba: mov r10, rax
    r10 = v6463;

    // 0x181267bc2: mov r8d, r11d
    r8 = t116;

    // 0x181267bc5: and r8d, eax
    r8 = t117;

    // 0x181267bc8: lea r9d, [r11 + 0x40]
    r9 = t118;

    // 0x181267bcc: and r9d, eax
    r9 = t119;

    // 0x181267bcf: mov r14, r11
    r14 = v6415;

    // 0x181267bd2: shr r14, 0x1a
    r14 = t120;

    // 0x181267bd6: mov r15d, r14d
    r15 = t121;

    // 0x181267bd9: and r15d, eax
    r15 = t122;

    // 0x181267bdf: adc r14d, 0
    r14 = t123;

    // 0x181267be3: mov r8d, r14d
    r8 = t123;

    // 0x181267be6: and r8d, eax
    r8 = t124;

    // 0x181267be9: shl r14, 0x1a
    r14 = t125;

    // 0x181267bed: or r14, r9
    r14 = t126;

    // 0x181267bf0: shr r11, 0x34
    r11 = t127;

    // 0x181267bf7: adc r11w, 0
    r11 = t128;

    // 0x181267c06: and r8, r14
    r8 = t129;

    // 0x181267c09: movzx eax, r11w
    rax = t130;

    // 0x181267c0d: shl rax, 0x34
    rax = t131;

    // 0x181267c11: or r8, rax
    r8 = t132;

    // 0x181267c18: imul r9, rdi
    r9 = t133;

    // 0x181267c1c: add rsi, r9
    rsi = t134;

    // 0x181267c1f: lea rax, [rsi + r8]
    rax = t135;

    // 0x181267c23: imul r8, rdx
    r8 = t136;

    // 0x181267c27: add r8, rsi
    r8 = t137;

    // 0x181267c34: imul rdx, r10
    rdx = t138;

    // 0x181267c38: mov r14, qword ptr [rbp - 0x98]
    r14 = v5808;

    // 0x181267c3f: imul rax, r14
    rax = v6653;

    // 0x181267c43: sub r9, rax
    r9 = t139;

    // 0x181267c46: add r9, rdx
    r9 = t140;

    // 0x181267c49: add r13, rcx
    r13 = t141;

    // 0x181267c4c: sub r8, rax
    r8 = t142;

    // 0x181267c4f: add r13, rax
    r13 = t143;

    // 0x181267c52: mov r10, qword ptr [rbp - 0x60]
    r10 = v4511;

    // 0x181267c56: imul r8, r10
    r8 = t144;

    // 0x181267c5a: sub r9, r8
    r9 = t145;

    // 0x181267c5d: add r13, r8
    r13 = t146;

    // 0x181267c64: add r13, r9
    r13 = v6733;

    // 0x181267c67: mov rsi, rbx
    rsi = v6473;

    // 0x181267c6a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3060;

    // 0x181267c71: imul rsi, rdi
    rsi = v6755;

    // 0x181267c83: imul rdx, rdi
    rdx = t147;

    // 0x181267c91: imul rax, rdi
    rax = t148;

    // 0x181267c9f: imul rdi, r8
    rdi = t149;

    // 0x181267ca3: imul rcx, rsi
    rcx = t150;

    // 0x181267ca7: add rcx, rdi
    rcx = t151;

    // 0x181267cae: imul rdi, rsi
    rdi = t152;

    // 0x181267cb2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x181267cc2: and esi, dword ptr [rbp - 0xa8]
    rsi = t153;

    // 0x181267cc8: add rdx, rdi
    rdx = t154;

    // 0x181267ccb: lea r15, [rdx + rsi]
    r15 = t155;

    // 0x181267ccf: imul rsi, r8
    rsi = t156;

    // 0x181267cd3: add rsi, rdx
    rsi = t157;

    // 0x181267cd6: imul r15, r14
    r15 = v6832;

    // 0x181267cda: sub rdi, r15
    rdi = t158;

    // 0x181267cdd: add rdi, rax
    rdi = t159;

    // 0x181267ce0: sub rsi, r15
    rsi = t160;

    // 0x181267ce3: add r15, rcx
    r15 = t161;

    // 0x181267ce6: imul rsi, r10
    rsi = t162;

    // 0x181267cea: sub rdi, rsi
    rdi = t163;

    // 0x181267ced: add r15, rsi
    r15 = t164;

    // 0x181267cf0: mov r9, r12
    r9 = v6440;

    // 0x181267cf7: add r15, rdi
    r15 = v6894;

    // 0x181267cfa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5530;

    // 0x181267d08: mov cl, byte ptr [rbp - 3]
    rcx = t165;

    // 0x181267d0b: or cl, byte ptr [rbp - 1]
    rcx = t165;

    // 0x181267d0e: mov rax, qword ptr [rbp - 0x88]
    rax = v3047;

    // 0x181267d15: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3073;

    // 0x181267d19: sub rax, rsi
    rax = t166;

    // 0x181267d1c: mov r11, qword ptr [rbp - 0x108]
    r11 = v4538;

    // 0x181267d27: movzx r8d, cl
    r8 = t167;

    // 0x181267d2e: or r8, r12
    r8 = v6440;

    // 0x181267d35: add rax, rsi
    rax = v6936;

    // 0x181267d3f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2805;

    // 0x181267d46: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3164;

    // 0x181267d4d: sub rcx, rbx
    rcx = t168;

    // 0x181267d62: setne al
    rax = t169;

    // 0x181267d65: or al, r12b
    rax = t169;

    // 0x181267d68: and al, dil
    rax = t170;

    // 0x181267d6b: mov rdi, r14
    rdi = v6673;

    // 0x181267d6e: or rdi, r10
    rdi = t171;

    // 0x181267d71: or rdi, r9
    rdi = v7044;

    // 0x181267d77: or rdi, rax
    rdi = v7051;

    // 0x181267d7a: imul rdi, rcx
    rdi = t172;

    // 0x181267d7e: add rdi, rbx
    rdi = t173;

    // 0x181267d81: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6208;

    // 0x181267d85: sub rcx, rsi
    rcx = t174;

    // 0x181267d8c: add rcx, rsi
    rcx = v6936;

    // 0x181267d96: or r11d, r10d
    r11 = t41;

    // 0x181267d99: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2866;

    // 0x181267da0: imul r11, rdx
    r11 = t175;

    // 0x181267dae: imul rax, r11
    rax = t176;

    // 0x181267db2: add rax, rdx
    rax = t177;

    // 0x181267dcd: imul r10, r11
    r10 = t178;

    // 0x181267dd1: add r10, rsi
    r10 = t179;

    // 0x181267dd8: add r10, rax
    r10 = v7138;

    // 0x181267ddb: mov rax, qword ptr [rbp - 0x178]
    rax = v3086;

    // 0x181267de2: sub rax, qword ptr [rbp - 0x148]
    rax = t180;

    // 0x181267df3: add rbx, rax
    rbx = t181;

    // 0x181267dfa: add rbx, qword ptr [rbp - 0x150]
    rbx = v3665;

    // 0x181267e01: mov rax, qword ptr [rbp - 0xa0]
    rax = v3099;

    // 0x181267e08: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4615;

    // 0x181267e0f: sub rcx, rax
    rcx = t182;

    // 0x181267e16: add rcx, rax
    rcx = v7210;

    // 0x181267e19: mov r8, rcx
    r8 = v7226;

    // 0x181267e1c: mov rax, qword ptr [rbp - 0x80]
    rax = v4580;

    // 0x181267e20: add rax, qword ptr [rbp - 0x170]
    rax = t183;

    // 0x181267e27: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4654;

    // 0x181267e2f: add rax, rcx
    rax = v7238;

    // 0x181267e36: mov rax, qword ptr [rbp - 0xb0]
    rax = v3125;

    // 0x181267e3d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4641;

    // 0x181267e41: sub rcx, rax
    rcx = t184;

    // 0x181267e4c: add rcx, rax
    rcx = v7271;

    // 0x181267e53: mov rax, qword ptr [rbp - 0xa8]
    rax = v3138;

    // 0x181267e5a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3339;

    // 0x181267e61: sub rax, rcx
    rax = t185;

    // 0x181267e64: imul rax, qword ptr [rbp - 0x118]
    rax = t186;

    // 0x181267e6c: add rax, rcx
    rax = t187;

    // 0x181267e6f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6193;

    // 0x181267e73: sub rcx, rax
    rcx = t188;

    // 0x181267e7a: add rcx, rax
    rcx = v7333;

    // 0x181267e8e: mov r14, rsi
    r14 = v7374;

    // 0x181267e91: xor r14, r11
    r14 = v7376;

    // 0x181267e98: mov rcx, r14
    rcx = v7387;

    // 0x181267e9f: mov rax, r14
    rax = v7387;

    // 0x181267eb3: mov rdx, rsi
    rdx = v7374;

    // 0x181267eb6: xor rdx, r12
    rdx = v7416;

    // 0x181267ebd: mov rcx, rdx
    rcx = v7427;

    // 0x181267ec4: mov r9, rdx
    r9 = v7427;

    // 0x181267ef6: mov r11, rsi
    r11 = v7374;

    // 0x181267ef9: xor r11, r9
    r11 = v7494;

    // 0x181267f00: mov rcx, r11
    rcx = v7505;

    // 0x181267f07: mov r12, r11
    r12 = v7505;

    // 0x181267f28: or r14, rdx
    r14 = v7487;

    // 0x181267f35: xor rsi, rdx
    rsi = v7568;

    // 0x181267f3c: mov rcx, rsi
    rcx = v7577;

    // 0x181267f43: mov r9, rsi
    r9 = v7577;

    // 0x181267f66: or rax, r14
    rax = v7561;

    // 0x181267f69: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x181267f70: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6387;

    // 0x181267f7b: mov rax, qword ptr [rbp - 0x58]
    rax = v6442;

    // 0x181267f89: mov rax, qword ptr [rbp - 0x88]
    rax = v6977;

    // 0x181267fa5: mov rax, qword ptr [rbp - 0x10]
    rax = v7093;

    // 0x181267fc9: mov rax, qword ptr [rbp - 0x80]
    rax = v7252;

    // 0x181267fd5: mov rax, qword ptr [rbp - 0x28]
    rax = v7298;

    // 0x181267fe1: mov rax, qword ptr [rbp - 0x18]
    rax = v7355;

    // 0x181267ff1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3151;

    // 0x181267ff5: mov rax, rdi
    rax = v7808;

    // 0x181267ffe: or rsi, rax
    rsi = v7806;

    // 0x18126800b: imul rcx, rsi
    rcx = v7826;

    // 0x18126800f: mov rax, rsi
    rax = v7819;

    // 0x18126801c: imul rax, rdx
    rax = v7834;

    // 0x181268020: lea rsi, [rcx + rdi]
    rsi = v7828;

    // 0x181268024: mov r8, rdi
    r8 = v7808;

    // 0x181268027: mov r9, qword ptr [rbp - 0x50]
    r9 = v6408;

    // 0x18126802b: imul rsi, r9
    rsi = v7840;

    // 0x181268035: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3177;

    // 0x181268052: add rdi, rcx
    rdi = v7858;

    // 0x181268055: add rdx, rcx
    rdx = v7858;

    // 0x181268058: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5808;

    // 0x181268063: add rax, rsi
    rax = v7898;

    // 0x181268066: mov rcx, rdi
    rcx = v7880;

    // 0x181268069: sub rcx, rsi
    rcx = v7910;

    // 0x18126806c: sub rdx, rsi
    rdx = v7888;

    // 0x18126806f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4511;

    // 0x181268077: add rax, rcx
    rax = v7930;

    // 0x18126807a: sub rdx, rcx
    rdx = v7920;

    // 0x18126807d: mov r10, qword ptr [rbp - 0x48]
    r10 = v6902;

    // 0x181268085: add rdx, rax
    rdx = v7934;

    // 0x181268090: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6231;

    // 0x1812680a2: add rax, rcx
    rax = v7981;

    // 0x1812680bb: sub rax, qword ptr [rbp - 0xf0]
    rax = v8004;

    // 0x1812680c2: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5749;

    // 0x1812680c9: imul rsi, rdi
    rsi = t189;

    // 0x1812680cd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2995;

    // 0x1812680d4: sub rax, rsi
    rax = t190;

    // 0x1812680d7: sub rax, rdx
    rax = t191;

    // 0x1812680e4: add rcx, rax
    rcx = t192;

    // 0x1812680e7: add rsi, qword ptr [rbp - 0x100]
    rsi = t193;

    // 0x1812680f8: add rax, rsi
    rax = t194;

    // 0x1812680ff: add rax, rcx
    rax = v8063;

    // 0x181268114: add rax, qword ptr [rbp - 0x20]
    rax = t195;

    // 0x18126811d: mov r8, qword ptr [rbp - 0x180]
    r8 = v3034;

    // 0x181268124: mov rcx, rdx
    rcx = v8025;

    // 0x18126812a: add rcx, rax
    rcx = v8112;

    // 0x18126812d: mov rax, rcx
    rax = v8120;

    // 0x181268155: mov rdx, r9
    rdx = v7844;

    // 0x181268158: imul rax, r9
    rax = v8159;

    // 0x18126816d: imul r9, rdx
    r9 = v8169;

    // 0x18126817e: imul rdx, rbx
    rdx = v8183;

    // 0x181268185: mov rsi, r9
    rsi = v8195;

    // 0x181268188: imul rsi, rdi
    rsi = t196;

    // 0x18126818c: sub r9, rsi
    r9 = t197;

    // 0x181268199: add rdi, r9
    rdi = t198;

    // 0x1812681a6: add rax, rsi
    rax = t199;

    // 0x1812681a9: add rax, rdi
    rax = v8247;

    // 0x1812681ac: add rax, rcx
    rax = t200;

    // 0x1812681af: add rax, r11
    rax = t201;

    // 0x1812681b9: pop rbp
    rbp = v2057;

    // 0x1803deb15: mov rsp, r12
    rsp = v7647;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7662;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6745;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7686;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6908;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7071;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7721;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7202;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7234;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7767;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7780;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7793;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7956;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000a240: mov rsi, r9
    rsi = v8333;

    // 0x18000a243: mov rdi, rdx
    rdi = v8321;

    // 0x18000a246: mov r13, rcx
    r13 = v8319;

    // 0x18000a249: mov r15, qword ptr [rsp + 0xe8]
    r15 = v3260;

    // 0x18000a251: mov r12, qword ptr [rsp + 0xd8]
    r12 = v3454;

    // 0x18000a259: mov rdx, qword ptr [rsp + 0xd0]
    rdx = v3875;

    // 0x18000a261: mov rax, qword ptr [rsp + 0xf8]
    rax = v3008;

    // 0x18000a273: mov r10, r12
    r10 = v8495;

    // 0x18000a276: imul r10, r9
    r10 = t202;

    // 0x18000a27a: mov rbp, r10
    rbp = v8505;

    // 0x18000a27d: shr rbp, 0x20
    rbp = t203;

    // 0x18000a281: mov rcx, r10
    rcx = v8505;

    // 0x18000a284: shr rcx, 0x3c
    rcx = t204;

    // 0x18000a288: shr rbp, cl
    rbp = t205;

    // 0x18000a28b: mov r11, qword ptr [rsp + 0xf0]
    r11 = v3665;

    // 0x18000a293: xor rbp, r10
    rbp = t206;

    // 0x18000a296: imul rbp, r9
    rbp = t207;

    // 0x18000a29a: xor rbp, r12
    rbp = t208;

    // 0x18000a2a7: imul r9, rbp
    r9 = t209;

    // 0x18000a2b5: xor rcx, r12
    rcx = t210;

    // 0x18000a2b8: xor rcx, r9
    rcx = t211;

    // 0x18000a2be: and r9d, 0x1f
    r9 = 0x10;

    // 0x18000a2c2: shr r11, 5
    r11 = 0x0;

    // 0x18000a2d0: imul r10, rbp
    r10 = t212;

    // 0x18000a2db: sub rbx, r10
    rbx = t213;

    // 0x18000a2f2: xor r8d, r8d
    r8 = 0x0;

    // 0x18000a2f5: call rbx
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001feebf = t235;
    *(uint8_t*)0x7fff001feebe = t236;
    *(uint8_t*)0x7fff001feebd = t237;
    *(uint8_t*)0x7fff001feebc = t238;
    *(uint8_t*)0x7fff001feebb = t239;
    *(uint8_t*)0x7fff001feeba = t240;
    *(uint8_t*)0x7fff001feeb9 = t241;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t242;
    *(uint8_t*)0x7fff001feec6 = t243;
    *(uint8_t*)0x7fff001feec5 = t244;
    *(uint8_t*)0x7fff001feec4 = t245;
    *(uint8_t*)0x7fff001feec3 = t246;
    *(uint8_t*)0x7fff001feec2 = t247;
    *(uint8_t*)0x7fff001feec1 = t248;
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
    *(uint8_t*)0x7fff001feee7 = t249;
    *(uint8_t*)0x7fff001feee6 = t250;
    *(uint8_t*)0x7fff001feee5 = t251;
    *(uint8_t*)0x7fff001feee4 = t252;
    *(uint8_t*)0x7fff001feee3 = t253;
    *(uint8_t*)0x7fff001feee2 = t254;
    *(uint8_t*)0x7fff001feee1 = t255;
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
    *(uint8_t*)0x7fff001feeff = t256;
    *(uint8_t*)0x7fff001feefe = t257;
    *(uint8_t*)0x7fff001feefd = t258;
    *(uint8_t*)0x7fff001feefc = t259;
    *(uint8_t*)0x7fff001feefb = t260;
    *(uint8_t*)0x7fff001feefa = t261;
    *(uint8_t*)0x7fff001feef9 = t262;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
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
    *(uint8_t*)0x7fff001fef37 = t270;
    *(uint8_t*)0x7fff001fef36 = t271;
    *(uint8_t*)0x7fff001fef35 = t272;
    *(uint8_t*)0x7fff001fef34 = t273;
    *(uint8_t*)0x7fff001fef33 = t274;
    *(uint8_t*)0x7fff001fef32 = t275;
    *(uint8_t*)0x7fff001fef31 = t276;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef7f = t284;
    *(uint8_t*)0x7fff001fef7e = t285;
    *(uint8_t*)0x7fff001fef7d = t286;
    *(uint8_t*)0x7fff001fef7c = t287;
    *(uint8_t*)0x7fff001fef7b = t288;
    *(uint8_t*)0x7fff001fef7a = t289;
    *(uint8_t*)0x7fff001fef79 = t290;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t291;
    *(uint8_t*)0x7fff001fefbe = t292;
    *(uint8_t*)0x7fff001fefbd = t293;
    *(uint8_t*)0x7fff001fefbc = t294;
    *(uint8_t*)0x7fff001fefbb = t295;
    *(uint8_t*)0x7fff001fefba = t296;
    *(uint8_t*)0x7fff001fefb9 = t297;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f5fe0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18083d5b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18083d5be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18083d5d3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181266f91: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181266fbc: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t298;
    *(uint8_t*)0x7fff001fecde = t299;
    *(uint8_t*)0x7fff001fecdd = t300;
    *(uint8_t*)0x7fff001fecdc = t301;
    *(uint8_t*)0x7fff001fecdb = t302;
    *(uint8_t*)0x7fff001fecda = t303;
    *(uint8_t*)0x7fff001fecd9 = t304;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x181266fcf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8aa99eab52f498da;

    // 0x181266fd8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x181266ff0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c33ec2592e2510;

    // 0x181266ff6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x181267004: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1c33ec2592e250f;

    // 0x18126700a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181267034: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2944;

    // 0x18126704d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x24;
    *(uint8_t*)0x7fff001fed76 = 0x5;
    *(uint8_t*)0x7fff001fed75 = 0xe4;
    *(uint8_t*)0x7fff001fed74 = 0xb;
    *(uint8_t*)0x7fff001fed73 = 0x9e;
    *(uint8_t*)0x7fff001fed72 = 0xb3;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x181267059: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t305;
    *(uint8_t*)0x7fff001fed16 = t306;
    *(uint8_t*)0x7fff001fed15 = t307;
    *(uint8_t*)0x7fff001fed14 = t308;
    *(uint8_t*)0x7fff001fed13 = t309;
    *(uint8_t*)0x7fff001fed12 = t310;
    *(uint8_t*)0x7fff001fed11 = t311;
    *(uint64_t*)0x7fff001fed10 = v3008;

    // 0x181267065: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t312;
    *(uint8_t*)0x7fff001fed0e = t313;
    *(uint8_t*)0x7fff001fed0d = t314;
    *(uint8_t*)0x7fff001fed0c = t315;
    *(uint8_t*)0x7fff001fed0b = t316;
    *(uint8_t*)0x7fff001fed0a = t317;
    *(uint8_t*)0x7fff001fed09 = t318;
    *(uint64_t*)0x7fff001fed08 = v3021;

    // 0x181267071: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3034;

    // 0x18126707d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t319;
    *(uint8_t*)0x7fff001fedae = t320;
    *(uint8_t*)0x7fff001fedad = t321;
    *(uint8_t*)0x7fff001fedac = t322;
    *(uint8_t*)0x7fff001fedab = t323;
    *(uint8_t*)0x7fff001fedaa = t324;
    *(uint8_t*)0x7fff001feda9 = t325;
    *(uint64_t*)0x7fff001feda8 = v3047;

    // 0x18126708c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t326;
    *(uint8_t*)0x7fff001fecf6 = t327;
    *(uint8_t*)0x7fff001fecf5 = t328;
    *(uint8_t*)0x7fff001fecf4 = t329;
    *(uint8_t*)0x7fff001fecf3 = t330;
    *(uint8_t*)0x7fff001fecf2 = t331;
    *(uint8_t*)0x7fff001fecf1 = t332;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x18126709b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t333;
    *(uint8_t*)0x7fff001fedc6 = t334;
    *(uint8_t*)0x7fff001fedc5 = t335;
    *(uint8_t*)0x7fff001fedc4 = t336;
    *(uint8_t*)0x7fff001fedc3 = t337;
    *(uint8_t*)0x7fff001fedc2 = t338;
    *(uint8_t*)0x7fff001fedc1 = t339;
    *(uint64_t*)0x7fff001fedc0 = v3073;

    // 0x1812670a7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t340;
    *(uint8_t*)0x7fff001fecbe = t341;
    *(uint8_t*)0x7fff001fecbd = t342;
    *(uint8_t*)0x7fff001fecbc = t343;
    *(uint8_t*)0x7fff001fecbb = t344;
    *(uint8_t*)0x7fff001fecba = t345;
    *(uint8_t*)0x7fff001fecb9 = t346;
    *(uint64_t*)0x7fff001fecb8 = v3086;

    // 0x1812670b6: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t347;
    *(uint8_t*)0x7fff001fed96 = t348;
    *(uint8_t*)0x7fff001fed95 = t349;
    *(uint8_t*)0x7fff001fed94 = t350;
    *(uint8_t*)0x7fff001fed93 = t351;
    *(uint8_t*)0x7fff001fed92 = t352;
    *(uint8_t*)0x7fff001fed91 = t353;
    *(uint64_t*)0x7fff001fed90 = v3099;

    // 0x1812670c5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3112;

    // 0x1812670d1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v3125;

    // 0x1812670e0: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t361;
    *(uint8_t*)0x7fff001fed8e = t362;
    *(uint8_t*)0x7fff001fed8d = t363;
    *(uint8_t*)0x7fff001fed8c = t364;
    *(uint8_t*)0x7fff001fed8b = t365;
    *(uint8_t*)0x7fff001fed8a = t366;
    *(uint8_t*)0x7fff001fed89 = t367;
    *(uint64_t*)0x7fff001fed88 = v3138;

    // 0x1812670ef: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3151;

    // 0x1812670fb: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xf3;
    *(uint8_t*)0x7fff001fecd6 = 0xc3;
    *(uint8_t*)0x7fff001fecd5 = 0x5f;
    *(uint8_t*)0x7fff001fecd4 = 0x68;
    *(uint8_t*)0x7fff001fecd3 = 0x9b;
    *(uint8_t*)0x7fff001fecd2 = 0xb2;
    *(uint8_t*)0x7fff001fecd1 = 0x80;
    *(uint64_t*)0x7fff001fecd0 = v3164;

    // 0x181267106: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3177;

    // 0x181267117: mov qword ptr [r14 + rdi], r15
    *(uint8_t*)0x7fff001ff05f = t305;
    *(uint8_t*)0x7fff001ff05e = t306;
    *(uint8_t*)0x7fff001ff05d = t307;
    *(uint8_t*)0x7fff001ff05c = t308;
    *(uint8_t*)0x7fff001ff05b = t309;
    *(uint8_t*)0x7fff001ff05a = t310;
    *(uint8_t*)0x7fff001ff059 = t311;
    *(uint64_t*)0x7fff001ff058 = v3008;

    // 0x18126714b: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3260;

    // 0x18126715c: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x60;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x4;
    *(uint64_t*)0x7fff001ff048 = v3260;

    // 0x181267192: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t368;
    *(uint8_t*)0x7fff001fecce = t369;
    *(uint8_t*)0x7fff001feccd = t370;
    *(uint8_t*)0x7fff001feccc = t371;
    *(uint8_t*)0x7fff001feccb = t372;
    *(uint8_t*)0x7fff001fecca = t373;
    *(uint8_t*)0x7fff001fecc9 = t374;
    *(uint64_t*)0x7fff001fecc8 = v3339;

    // 0x1812671a9: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff047 = t368;
    *(uint8_t*)0x7fff001ff046 = t369;
    *(uint8_t*)0x7fff001ff045 = t370;
    *(uint8_t*)0x7fff001ff044 = t371;
    *(uint8_t*)0x7fff001ff043 = t372;
    *(uint8_t*)0x7fff001ff042 = t373;
    *(uint8_t*)0x7fff001ff041 = t374;
    *(uint64_t*)0x7fff001ff040 = v3339;

    // 0x1812671fe: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff03f = t375;
    *(uint8_t*)0x7fff001ff03e = t376;
    *(uint8_t*)0x7fff001ff03d = t377;
    *(uint8_t*)0x7fff001ff03c = t378;
    *(uint8_t*)0x7fff001ff03b = t379;
    *(uint8_t*)0x7fff001ff03a = t380;
    *(uint8_t*)0x7fff001ff039 = t381;
    *(uint64_t*)0x7fff001ff038 = v3454;

    // 0x18126723d: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff02f = t382;
    *(uint8_t*)0x7fff001ff02e = t383;
    *(uint8_t*)0x7fff001ff02d = t384;
    *(uint8_t*)0x7fff001ff02c = t385;
    *(uint8_t*)0x7fff001ff02b = t386;
    *(uint8_t*)0x7fff001ff02a = t387;
    *(uint8_t*)0x7fff001ff029 = t388;
    *(uint64_t*)0x7fff001ff028 = v3525;

    // 0x18126727c: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3589;

    // 0x1812672bb: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x35;
    *(uint8_t*)0x7fff001fecee = 0x57;
    *(uint8_t*)0x7fff001feced = 0x84;
    *(uint8_t*)0x7fff001fecec = 0x28;
    *(uint8_t*)0x7fff001feceb = 0x2c;
    *(uint8_t*)0x7fff001fecea = 0x63;
    *(uint8_t*)0x7fff001fece9 = 0xb5;
    *(uint64_t*)0x7fff001fece8 = v3645;

    // 0x1812672cf: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3665;

    // 0x1812672da: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v3665;

    // 0x1812672ee: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x84;
    *(uint8_t*)0x7fff001fee06 = 0xb4;
    *(uint8_t*)0x7fff001fee05 = 0x8d;
    *(uint8_t*)0x7fff001fee04 = 0xab;
    *(uint8_t*)0x7fff001fee03 = 0x87;
    *(uint8_t*)0x7fff001fee02 = 0x8b;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1812672f5: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v2866;

    // 0x18126734e: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x88;

    // 0x181267398: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3875;

    // 0x1812673a8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x158545000;

    // 0x1812673cb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x158545000;

    // 0x1812673ec: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xa0;

    // 0x18126740d: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xa8;

    // 0x18126742e: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x181267441: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4172;

    // 0x18126748c: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x18126753c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4465;

    // 0x181267548: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x44;

    // 0x181267556: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t389;
    *(uint8_t*)0x7fff001fee2d = t389;

    // 0x18126755a: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t390;

    // 0x18126755d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t391;
    *(uint8_t*)0x7fff001fedd6 = t392;
    *(uint8_t*)0x7fff001fedd5 = t393;
    *(uint8_t*)0x7fff001fedd4 = t394;
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint64_t*)0x7fff001fedd0 = v4511;

    // 0x181267569: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4538;

    // 0x181267576: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t398;
    *(uint8_t*)0x7fff001fed1e = t399;
    *(uint8_t*)0x7fff001fed1d = t400;
    *(uint8_t*)0x7fff001fed1c = t401;
    *(uint8_t*)0x7fff001fed1b = t395;
    *(uint8_t*)0x7fff001fed1a = t396;
    *(uint8_t*)0x7fff001fed19 = t397;
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x181267588: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t402;
    *(uint8_t*)0x7fff001fedb6 = t403;
    *(uint8_t*)0x7fff001fedb5 = t404;
    *(uint8_t*)0x7fff001fedb4 = t405;
    *(uint8_t*)0x7fff001fedb3 = t406;
    *(uint8_t*)0x7fff001fedb2 = t407;
    *(uint8_t*)0x7fff001fedb1 = t408;
    *(uint64_t*)0x7fff001fedb0 = v4580;

    // 0x1812675a1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4615;

    // 0x1812675ac: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4628;

    // 0x1812675b4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4641;

    // 0x1812675bc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t409;
    *(uint8_t*)0x7fff001fedbe = t410;
    *(uint8_t*)0x7fff001fedbd = t411;
    *(uint8_t*)0x7fff001fedbc = t412;
    *(uint8_t*)0x7fff001fedbb = t413;
    *(uint8_t*)0x7fff001fedba = t414;
    *(uint8_t*)0x7fff001fedb9 = t415;
    *(uint64_t*)0x7fff001fedb8 = v4654;

    // 0x1812675d7: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x1812675fb: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4744;

    // 0x181267602: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1812676fb: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v5055;

    // 0x181267740: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6bc492215fe60e4e;

    // 0x181267762: cmp r13, rax
    *(bytes<0>*)<sym> = 0x54d9a3e42837da3b;

    // 0x181267765: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181267775: cmp r13, rax
    *(bytes<0>*)<sym> = 0x54d9a3e42837da3c;

    // 0x181267809: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xd4;
    *(uint8_t*)0x7fff001fed4e = 0x5c;
    *(uint8_t*)0x7fff001fed4d = 0xc5;
    *(uint8_t*)0x7fff001fed4c = 0xb;
    *(uint8_t*)0x7fff001fed4b = 0x2;
    *(uint8_t*)0x7fff001fed4a = 0x64;
    *(uint8_t*)0x7fff001fed49 = 0xfe;
    *(uint64_t*)0x7fff001fed48 = v5357;

    // 0x181267827: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x71;
    *(uint8_t*)0x7fff001fed56 = 0xf0;
    *(uint8_t*)0x7fff001fed55 = 0x52;
    *(uint8_t*)0x7fff001fed54 = 0x71;
    *(uint8_t*)0x7fff001fed53 = 0xf0;
    *(uint8_t*)0x7fff001fed52 = 0xce;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v5395;

    // 0x181267834: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5415;

    // 0x181267893: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd4;
    *(uint8_t*)0x7fff001fed5e = 0x20;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0xf5;
    *(uint8_t*)0x7fff001fed5b = 0x9b;
    *(uint8_t*)0x7fff001fed5a = 0xc3;
    *(uint8_t*)0x7fff001fed59 = 0xec;
    *(uint64_t*)0x7fff001fed58 = v5530;

    // 0x1812678cc: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5594;

    // 0x181267928: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5169;

    // 0x18126793f: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t416;
    *(uint8_t*)0x7fff001fed3e = t417;
    *(uint8_t*)0x7fff001fed3d = t418;
    *(uint8_t*)0x7fff001fed3c = t419;
    *(uint8_t*)0x7fff001fed3b = t420;
    *(uint8_t*)0x7fff001fed3a = t421;
    *(uint8_t*)0x7fff001fed39 = t422;
    *(uint64_t*)0x7fff001fed38 = v5749;

    // 0x181267953: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x24;
    *(uint8_t*)0x7fff001fed36 = 0x5;
    *(uint8_t*)0x7fff001fed35 = 0xe4;
    *(uint8_t*)0x7fff001fed34 = 0xb;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0xb3;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v5778;

    // 0x181267968: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5808;

    // 0x181267a59: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6073;

    // 0x181267aa8: cmp r13, rax
    *(bytes<0>*)<sym> = t423;

    // 0x181267aba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6193;

    // 0x181267ac6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6208;

    // 0x181267ae5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0xab;
    *(uint8_t*)0x7fff001fedf5 = 0x3a;
    *(uint8_t*)0x7fff001fedf4 = 0xf5;
    *(uint8_t*)0x7fff001fedf3 = 0xb2;
    *(uint8_t*)0x7fff001fedf2 = 0x1;
    *(uint8_t*)0x7fff001fedf1 = 0xbd;
    *(uint64_t*)0x7fff001fedf0 = v6231;

    // 0x181267b1b: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v6308;

    // 0x181267b3e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6252;

    // 0x181267b49: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t431;
    *(uint8_t*)0x7fff001fed66 = t432;
    *(uint8_t*)0x7fff001fed65 = t433;
    *(uint8_t*)0x7fff001fed64 = t434;
    *(uint8_t*)0x7fff001fed63 = t435;
    *(uint8_t*)0x7fff001fed62 = t436;
    *(uint8_t*)0x7fff001fed61 = t437;
    *(uint64_t*)0x7fff001fed60 = v6387;

    // 0x181267b7a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t438;
    *(uint8_t*)0x7fff001fedde = t439;
    *(uint8_t*)0x7fff001feddd = t440;
    *(uint8_t*)0x7fff001feddc = t441;
    *(uint8_t*)0x7fff001feddb = t442;
    *(uint8_t*)0x7fff001fedda = t443;
    *(uint8_t*)0x7fff001fedd9 = t444;
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x181267b9c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6408;

    // 0x181267bc2: mov r8d, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x181267bc5: and r8d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x181267bc8: lea r9d, [r11 + 0x40]
    *(bytes<0>*)<sym> = t447;

    // 0x181267bcc: and r9d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x181267bd6: mov r15d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x181267bd9: and r15d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x181267bdc: cmp r9d, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x181267bdf: adc r14d, 0
    *(bytes<0>*)<sym> = t452;

    // 0x181267be6: and r8d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x181267bf4: cmp r8d, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x181267c09: movzx eax, r11w
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x181267cc2: and esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t457;

    // 0x181267d27: movzx r8d, cl
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t458;

    // 0x181267d38: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t459;
    *(uint8_t*)0x7fff001fedae = t460;
    *(uint8_t*)0x7fff001fedad = t461;
    *(uint8_t*)0x7fff001fedac = t462;
    *(uint8_t*)0x7fff001fedab = t463;
    *(uint8_t*)0x7fff001fedaa = t464;
    *(uint8_t*)0x7fff001feda9 = t465;
    *(uint64_t*)0x7fff001feda8 = v6977;

    // 0x181267d8f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v7093;

    // 0x181267e32: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v7252;

    // 0x181267e48: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6902;

    // 0x181267e4f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v7298;

    // 0x181267e7d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v7355;

    // 0x181267f77: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v7649;

    // 0x181267f7f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v7662;

    // 0x181267f84: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v6745;

    // 0x181267f90: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v7686;

    // 0x181267f95: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
    *(uint64_t*)0x7fff001feec0 = v6908;

    // 0x181267f9d: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t529;
    *(uint8_t*)0x7fff001feee6 = t530;
    *(uint8_t*)0x7fff001feee5 = t531;
    *(uint8_t*)0x7fff001feee4 = t532;
    *(uint8_t*)0x7fff001feee3 = t533;
    *(uint8_t*)0x7fff001feee2 = t534;
    *(uint8_t*)0x7fff001feee1 = t535;
    *(uint64_t*)0x7fff001feee0 = v7071;

    // 0x181267fa9: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t536;
    *(uint8_t*)0x7fff001feefe = t537;
    *(uint8_t*)0x7fff001feefd = t538;
    *(uint8_t*)0x7fff001feefc = t539;
    *(uint8_t*)0x7fff001feefb = t540;
    *(uint8_t*)0x7fff001feefa = t541;
    *(uint8_t*)0x7fff001feef9 = t542;
    *(uint64_t*)0x7fff001feef8 = v7721;

    // 0x181267fb1: mov qword ptr [r12 + 0xc0], r10
    *(uint8_t*)0x7fff001fef07 = t543;
    *(uint8_t*)0x7fff001fef06 = t544;
    *(uint8_t*)0x7fff001fef05 = t545;
    *(uint8_t*)0x7fff001fef04 = t546;
    *(uint8_t*)0x7fff001fef03 = t547;
    *(uint8_t*)0x7fff001fef02 = t548;
    *(uint8_t*)0x7fff001fef01 = t549;
    *(uint64_t*)0x7fff001fef00 = v7170;

    // 0x181267fb9: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7202;

    // 0x181267fc1: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v7234;

    // 0x181267fcd: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t557;
    *(uint8_t*)0x7fff001fef3e = t558;
    *(uint8_t*)0x7fff001fef3d = t559;
    *(uint8_t*)0x7fff001fef3c = t560;
    *(uint8_t*)0x7fff001fef3b = t561;
    *(uint8_t*)0x7fff001fef3a = t562;
    *(uint8_t*)0x7fff001fef39 = t563;
    *(uint64_t*)0x7fff001fef38 = v7767;

    // 0x181267fd9: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t564;
    *(uint8_t*)0x7fff001fef66 = t565;
    *(uint8_t*)0x7fff001fef65 = t566;
    *(uint8_t*)0x7fff001fef64 = t567;
    *(uint8_t*)0x7fff001fef63 = t568;
    *(uint8_t*)0x7fff001fef62 = t569;
    *(uint8_t*)0x7fff001fef61 = t570;
    *(uint64_t*)0x7fff001fef60 = v7780;

    // 0x181267fe5: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t571;
    *(uint8_t*)0x7fff001fef7e = t572;
    *(uint8_t*)0x7fff001fef7d = t573;
    *(uint8_t*)0x7fff001fef7c = t574;
    *(uint8_t*)0x7fff001fef7b = t575;
    *(uint8_t*)0x7fff001fef7a = t576;
    *(uint8_t*)0x7fff001fef79 = t577;
    *(uint64_t*)0x7fff001fef78 = v7793;

    // 0x181268088: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7956;

    // 0x1812680a5: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7983;

    // 0x181268102: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v8075;

    // 0x181268143: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8140;

    // 0x1803deb18: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803deb1d;

    // 0x1803deb25: call 0x18000a230
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803deb2a;

    // 0x18000a230: push r15
    *(uint8_t*)0x7fff001feff7 = t585;
    *(uint8_t*)0x7fff001feff6 = t586;
    *(uint8_t*)0x7fff001feff5 = t587;
    *(uint8_t*)0x7fff001feff4 = t588;
    *(uint8_t*)0x7fff001feff3 = t589;
    *(uint8_t*)0x7fff001feff2 = t590;
    *(uint8_t*)0x7fff001feff1 = t591;
    *(uint64_t*)0x7fff001feff0 = v8327;

    // 0x18000a232: push r14
    *(uint8_t*)0x7fff001fefef = t592;
    *(uint8_t*)0x7fff001fefee = t593;
    *(uint8_t*)0x7fff001fefed = t594;
    *(uint8_t*)0x7fff001fefec = t595;
    *(uint8_t*)0x7fff001fefeb = t596;
    *(uint8_t*)0x7fff001fefea = t597;
    *(uint8_t*)0x7fff001fefe9 = t598;
    *(uint64_t*)0x7fff001fefe8 = v8331;

    // 0x18000a234: push r13
    *(uint8_t*)0x7fff001fefe7 = t599;
    *(uint8_t*)0x7fff001fefe6 = t600;
    *(uint8_t*)0x7fff001fefe5 = t601;
    *(uint8_t*)0x7fff001fefe4 = t602;
    *(uint8_t*)0x7fff001fefe3 = t603;
    *(uint8_t*)0x7fff001fefe2 = t604;
    *(uint8_t*)0x7fff001fefe1 = t605;
    *(uint64_t*)0x7fff001fefe0 = v8351;

    // 0x18000a236: push r12
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v8341;

    // 0x18000a238: push rsi
    *(uint8_t*)0x7fff001fefd7 = t613;
    *(uint8_t*)0x7fff001fefd6 = t614;
    *(uint8_t*)0x7fff001fefd5 = t615;
    *(uint8_t*)0x7fff001fefd4 = t616;
    *(uint8_t*)0x7fff001fefd3 = t617;
    *(uint8_t*)0x7fff001fefd2 = t618;
    *(uint8_t*)0x7fff001fefd1 = t619;
    *(uint64_t*)0x7fff001fefd0 = v8347;

    // 0x18000a239: push rdi
    *(uint8_t*)0x7fff001fefcf = t620;
    *(uint8_t*)0x7fff001fefce = t621;
    *(uint8_t*)0x7fff001fefcd = t622;
    *(uint8_t*)0x7fff001fefcc = t623;
    *(uint8_t*)0x7fff001fefcb = t624;
    *(uint8_t*)0x7fff001fefca = t625;
    *(uint8_t*)0x7fff001fefc9 = t626;
    *(uint64_t*)0x7fff001fefc8 = v8305;

    // 0x18000a23a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t627;
    *(uint8_t*)0x7fff001fefc6 = t628;
    *(uint8_t*)0x7fff001fefc5 = t629;
    *(uint8_t*)0x7fff001fefc4 = t630;
    *(uint8_t*)0x7fff001fefc3 = t631;
    *(uint8_t*)0x7fff001fefc2 = t632;
    *(uint8_t*)0x7fff001fefc1 = t633;
    *(uint64_t*)0x7fff001fefc0 = v8361;

    // 0x18000a23b: push rbx
    *(uint8_t*)0x7fff001fefbf = t634;
    *(uint8_t*)0x7fff001fefbe = t635;
    *(uint8_t*)0x7fff001fefbd = t636;
    *(uint8_t*)0x7fff001fefbc = t637;
    *(uint8_t*)0x7fff001fefbb = t638;
    *(uint8_t*)0x7fff001fefba = t639;
    *(uint8_t*)0x7fff001fefb9 = t640;
    *(uint64_t*)0x7fff001fefb8 = v8339;

    // 0x18000a2de: mov qword ptr [rsp + 0x38], r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8585;

    // 0x18000a2e3: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fef97 = t641;
    *(uint8_t*)0x7fff001fef96 = t642;
    *(uint8_t*)0x7fff001fef95 = t643;
    *(uint8_t*)0x7fff001fef94 = t644;
    *(uint8_t*)0x7fff001fef93 = t645;
    *(uint8_t*)0x7fff001fef92 = t646;
    *(uint8_t*)0x7fff001fef91 = t647;
    *(uint64_t*)0x7fff001fef90 = v8499;

    // 0x18000a2e8: mov qword ptr [rsp + 0x28], r15
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8493;

    // 0x18000a2ed: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fef87 = t648;
    *(uint8_t*)0x7fff001fef86 = t649;
    *(uint8_t*)0x7fff001fef85 = t650;
    *(uint8_t*)0x7fff001fef84 = t651;
    *(uint8_t*)0x7fff001fef83 = t652;
    *(uint8_t*)0x7fff001fef82 = t653;
    *(uint8_t*)0x7fff001fef81 = t654;
    *(uint64_t*)0x7fff001fef80 = v8311;

    // 0x18000a2f5: call rbx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0xa2;
    *(uint64_t*)0x7fff001fef58 = 0x18000a2f7;

    // 0x6a2df8378c930c69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x6a2df8378c930c6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x6a2df8378c930c6d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x6a2df8378c930c6f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x6a2df8378c930c71: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x6a2df8378c930c73: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x6a2df8378c930c75: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x6a2df8378c930c77: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x6a2df8378c930c79: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x6a2df8378c930c7b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x6a2df8378c930c7d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x6a2df8378c930c7f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x6a2df8378c930c81: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x6a2df8378c930c83: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x6a2df8378c930c85: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x6a2df8378c930c87: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x6a2df8378c930c89: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x6a2df8378c930c8b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x6a2df8378c930c8d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x6a2df8378c930c8f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x6a2df8378c930c91: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x6a2df8378c930c93: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x6a2df8378c930c95: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x6a2df8378c930c97: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x6a2df8378c930c99: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x6a2df8378c930c9b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x6a2df8378c930c9d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x6a2df8378c930c9f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x6a2df8378c930ca1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x6a2df8378c930ca3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x6a2df8378c930ca5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x6a2df8378c930ca7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x6a2df8378c930ca9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x6a2df8378c930cab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x6a2df8378c930cad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x6a2df8378c930caf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x6a2df8378c930cb1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x6a2df8378c930cb3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x6a2df8378c930cb5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x6a2df8378c930cb7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x6a2df8378c930cb9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x6a2df8378c930cbb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x6a2df8378c930cbd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;
```
