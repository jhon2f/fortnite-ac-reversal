# Devirtualized pseudocode — chain bdll_1803af20c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af20c` |
| seed | `0x77adaf1a9d1976cf` |
| insns_emulated | `3534` |
| expected_insns | `1090` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x129c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 6063 |
| stmts after lifting | 2390 |
| constant-only writes before fold | 1231 |
| constant-only writes after fold  | 1231 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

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
    t1 = (v3933 - v3940)
    t2 = (v3950 + v3942)
    t3 = (v3964 - v3940)
    t4 = (v4960 ^ v4956)
    t5 = (v4962 * v4956)
    t6 = (v4973 >> 0x3c)
    t7 = (v4982 >> 0x20)
    t8 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
    t9 = (v4991 ^ v4969)
   t10 = (v5007 ^ v5005)
   t11 = (v5009 * v5005)
   t12 = (v5020 >> 0x3c)
   t13 = (v5029 >> 0x20)
   t14 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t15 = (v4998 * v4956)
   t16 = (v5038 ^ v5016)
   t17 = (v5049 * v5005)
   t18 = (v5045 ^ v5056)
   t19 = (v5069 ^ v5067)
   t20 = (v5071 * v5067)
   t21 = (v5082 >> 0x3c)
   t22 = (v5091 >> 0x20)
   t23 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t24 = (v5107 + v5060)
   t25 = (v5100 ^ v5078)
   t26 = (v5117 * v5067)
   t27 = (v5124 ^ v5056)
   t28 = (v5135 ^ v5128)
   t29 = (v5146 ^ v5144)
   t30 = (v5148 * v5144)
   t31 = (v5159 >> 0x3c)
   t32 = (v5168 >> 0x20)
   t33 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t34 = (v5177 ^ v5155)
   t35 = (v5184 * v5144)
   t36 = (v5191 ^ v5056)
   t37 = (v5202 ^ v5195)
   t38 = (v5204 | v5137)
   t39 = concat(0x0, ((v5223 == 1) ? 0x1 : 0x0))
   t40 = (v5229 ^ v5227)
   t41 = (v5231 * v5227)
   t42 = (v5242 >> 0x3c)
   t43 = (v5251 >> 0x20)
   t44 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t45 = (v5260 ^ v5238)
   t46 = (v5284 * v5227)
   t47 = (v5291 ^ v5056)
   t48 = concat(0x0, ((v5317 == 1) ? 0x1 : 0x0))
   t49 = (v5325 ^ v5321)
   t50 = (v5327 * v5321)
   t51 = (v5338 >> 0x3c)
   t52 = (v5347 >> 0x20)
   t53 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
   t54 = zext<?>(v5380)
   t55 = (v5356 ^ v5334)
   t56 = (v5399 * v5321)
   t57 = (v5412 ^ v5410)
   t58 = (v5414 * v5410)
   t59 = (v5425 >> 0x3c)
   t60 = (v5434 >> 0x20)
   t61 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
   t62 = (v5443 ^ v5421)
   t63 = (v5450 * v5410)
   t64 = (v5406 ^ v5457)
   t65 = (v5470 ^ v5468)
   t66 = (v5472 * v5468)
   t67 = (v5483 >> 0x3c)
   t68 = (v5492 >> 0x20)
   t69 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t70 = (v5508 ^ v5461)
   t71 = (v5501 ^ v5479)
   t72 = (v5517 * v5468)
   t73 = (v5524 ^ v5457)
   t74 = (v5535 ^ v5528)
   t75 = (v5537 | v5510)
   t76 = (v5553 ^ v5551)
   t77 = (v5555 * v5551)
   t78 = (v5566 >> 0x3c)
   t79 = (v5575 >> 0x20)
   t80 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t81 = (v5584 ^ v5562)
   t82 = (v5591 * v5551)
   t83 = (v5598 ^ v5457)
   t84 = (v5609 ^ v5602)
   t85 = (v5109 * v5381)
   t86 = (v5659 - v5618)
   t87 = (v5611 | v5544)
   t88 = concat(0x0, ((v5685 == 1) ? 0x1 : 0x0))
   t89 = (v5697 ^ v5695)
   t90 = (v5699 * v5695)
   t91 = (v5710 >> 0x3c)
   t92 = (v5719 >> 0x20)
   t93 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
   t94 = (v5728 ^ v5706)
   t95 = (v5768 * v5695)
   t96 = (v5775 ^ v5457)
   t97 = (v5805 - v5797)
   t98 = (v5815 + v5807)
   t99 = (v5841 ^ v5837)
  t100 = (v5843 * v5837)
  t101 = (v5854 >> 0x3c)
  t102 = (v5863 >> 0x20)
  t103 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
  t104 = (v5881 ^ v5879)
  t105 = (v5885 * v5879)
  t106 = (v5896 >> 0x3c)
  t107 = (v5905 >> 0x20)
  t108 = (v5907 >> (zext<64>(extract<7:0>(v5898)) & 0x3f))
  t109 = (v5872 ^ v5850)
  t110 = (v5921 * v5837)
  t111 = (v5914 ^ v5892)
  t112 = (v5932 * v5879)
  t113 = (v5928 ^ v5939)
  t114 = (v5950 ^ v5943)
  t115 = (v5974 ^ v5972)
  t116 = (v5976 * v5972)
  t117 = (v5987 >> 0x3c)
  t118 = (v5996 >> 0x20)
  t119 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t120 = (v6005 ^ v5983)
  t121 = (v6012 * v5972)
  t122 = (v6019 ^ v5939)
  t123 = (v6030 ^ v6023)
  t124 = (v6054 ^ v6052)
  t125 = (v6056 * v6052)
  t126 = (v6067 >> 0x3c)
  t127 = (v6076 >> 0x20)
  t128 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t129 = (v6085 ^ v6063)
  t130 = (v6092 * v6052)
  t131 = (v6099 ^ v5939)
  t132 = (v6110 ^ v6103)
  t133 = (v6143 - v5829)
  t134 = (v6170 | v5959)
  t135 = (v6172 | v6119)
  t136 = concat(0x0, ((v6191 == 1) ? 0x1 : 0x0))
  t137 = (v6199 ^ v6197)
  t138 = (v6201 * v6197)
  t139 = (v6212 >> 0x3c)
  t140 = (v6221 >> 0x20)
  t141 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
  t142 = (v6230 ^ v6208)
  t143 = (v6257 * v6197)
  t144 = (v6264 ^ v5939)
  t145 = (v6268 - v5829)
  t146 = (v6291 + v6283)
  t147 = (v6305 ^ v6301)
  t148 = (v6307 * v6301)
  t149 = (v6318 >> 0x3c)
  t150 = (v6327 >> 0x20)
  t151 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
  t152 = (v6343 ^ v6345)
  t153 = (v6347 * v6345)
  t154 = (v6358 >> 0x3c)
  t155 = (v6367 >> 0x20)
  t156 = (v6369 >> (zext<64>(extract<7:0>(v6360)) & 0x3f))
  t157 = (v6336 ^ v6314)
  t158 = (v6383 * v6301)
  t159 = (v6376 ^ v6354)
  t160 = (v6394 * v6345)
  t161 = (v6390 ^ v6401)
  t162 = (v6412 ^ v6405)
  t163 = (v6421 ^ v6423)
  t164 = (v6425 * v6423)
  t165 = (v6436 >> 0x3c)
  t166 = (v6445 >> 0x20)
  t167 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t168 = (v6454 ^ v6432)
  t169 = (v6461 * v6423)
  t170 = (v6468 ^ v6401)
  t171 = (v6479 ^ v6472)
  t172 = (v6488 ^ v6490)
  t173 = (v6492 * v6490)
  t174 = (v6503 >> 0x3c)
  t175 = (v6512 >> 0x20)
  t176 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t177 = (v6481 | v6414)
  t178 = (v6521 ^ v6499)
  t179 = (v6535 * v6490)
  t180 = (v6542 ^ v6401)
  t181 = (v6553 ^ v6546)
  t182 = (v6587 - v6579)
  t183 = (v6555 | v6528)
  t184 = concat(0x0, ((v6626 == 1) ? 0x1 : 0x0))
  t185 = (v6664 ^ v6666)
  t186 = (v6668 * v6666)
  t187 = (v6679 >> 0x3c)
  t188 = (v6688 >> 0x20)
  t189 = (v6690 >> (zext<64>(extract<7:0>(v6681)) & 0x3f))
  t190 = (v6697 ^ v6675)
  t191 = (v6717 * v6666)
  t192 = (v6724 ^ v6401)
  t193 = (v6746 - v5829)
  t194 = (v6780 + v6772)
  t195 = (v6579 + v2792)
  t196 = (v6806 + v6798)
  t197 = (v6708 - v6852)
  t198 = (v6888 - v6852)
  t199 = (v6911 + v6903)
  t200 = (v6992 & v6988)
  t201 = (v6994 + v6994)
  t202 = (v6988 + v6990)
  t203 = (v7009 - v7001)
  t204 = (v7029 & v7027)
  t205 = (v7017 & v7027)
  t206 = (v7019 & v7027)
  t207 = (v7052 >> 0x26)
  t208 = (v7061 >> 0x25)
  t209 = zext<?>(v7070)
  t210 = concat(0x0, (((~(v7087) & ~(v7091)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7095)
  t212 = zext<?>(v7111)
  t213 = zext<?>(v7120)
  t214 = zext<?>(v7129)
  t215 = (v7130 << 0x26)
  t216 = (v7138 | v7045)
  t217 = (v7152 | v5952)
  t218 = (v7161 - v7145)
  t219 = concat(extract<63:8>(v6728), 0x4e)
  t220 = zext<?>(v7173)
  t221 = concat(extract<63:8>(v7174), 0x4f)
  t222 = (v7154 | v6032)
  t223 = concat(0x7fff001ff0, ((v7190 == 0) ? 0x1 : 0x0))
  t224 = concat(0x7fff001ff0, (((v7190 == 0) ? 0x1 : 0x0) | 0x1))
  t225 = concat(0x7fff001ff0, ((((v7190 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f))
  t226 = zext<?>(v7227)
  t227 = (v7230 * v7163)
  t228 = (v7237 + v7145)
  t229 = (v7208 - v7249)
  t230 = (v7265 - v7249)
  t231 = (v7332 - v7330)
  t232 = (v7348 - v7330)
  t233 = concat(extract<63:8>(v7400), 0x1)
  t234 = concat(extract<63:8>(v6728), 0x4f)
  t235 = concat(0x0, ((v5685 == 0) ? 0x1 : 0x0))
  t236 = concat(0x0, (((v5685 == 0) ? 0x1 : 0x0) | 0x1))
  t237 = concat(0x0, ((((v5685 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f))
  t238 = zext<?>(v7454)
  t239 = (v7457 * v7466)
  t240 = (v7474 + v7202)
  t241 = (v7196 - v7486)
  t242 = (v7502 - v7486)
  t243 = (v7525 + v7517)
  t244 = (v7577 & v7575)
  t245 = (v7249 >> 0x29)
  t246 = (v7627 & v7575)
  t247 = zext<?>(v7668)
  t248 = (v7765 << 0x29)
  t249 = (v7784 | v7653)
  t250 = -(v7791)
  t251 = (v7810 - v7808)
  t252 = (v7826 * v7828)
  t253 = (v7834 + v7830)
  t254 = (v7848 * v7806)
  t255 = (v7859 - v7791)
  t256 = (v7855 + v7791)
  t257 = (v7861 - v7855)
  t258 = (v7806 - v7855)
  t259 = zext<?>(v7934)
  t260 = (v7935 - v7808)
  t261 = (v8089 + v6728)
  t262 = (v8127 + v8119)
  t263 = (v8178 + v5779)
  t264 = (v8211 * v7828)
  t265 = (v8225 + v8217)
  t266 = (v8263 + v8253)
  t267 = (v8213 + v8069)
  t268 = (v8317 + v8309)
  t269 = (v8319 + v7693)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2247)
  t327 = extract<55:48>(v2247)
  t328 = extract<47:40>(v2247)
  t329 = extract<39:32>(v2247)
  t330 = extract<31:24>(v2247)
  t331 = extract<23:16>(v2247)
  t332 = extract<15:8>(v2247)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2805)
  t355 = extract<55:48>(v2805)
  t356 = extract<47:40>(v2805)
  t357 = extract<39:32>(v2805)
  t358 = extract<31:24>(v2805)
  t359 = extract<23:16>(v2805)
  t360 = extract<15:8>(v2805)
  t361 = extract<63:56>(v2979)
  t362 = extract<55:48>(v2979)
  t363 = extract<47:40>(v2979)
  t364 = extract<39:32>(v2979)
  t365 = extract<31:24>(v2979)
  t366 = extract<23:16>(v2979)
  t367 = extract<15:8>(v2979)
  t368 = extract<63:56>(v3005)
  t369 = extract<55:48>(v3005)
  t370 = extract<47:40>(v3005)
  t371 = extract<39:32>(v3005)
  t372 = extract<31:24>(v3005)
  t373 = extract<23:16>(v3005)
  t374 = extract<15:8>(v3005)
  t375 = extract<63:56>(v3018)
  t376 = extract<55:48>(v3018)
  t377 = extract<47:40>(v3018)
  t378 = extract<39:32>(v3018)
  t379 = extract<31:24>(v3018)
  t380 = extract<23:16>(v3018)
  t381 = extract<15:8>(v3018)
  t382 = extract<63:56>(v3031)
  t383 = extract<55:48>(v3031)
  t384 = extract<47:40>(v3031)
  t385 = extract<39:32>(v3031)
  t386 = extract<31:24>(v3031)
  t387 = extract<23:16>(v3031)
  t388 = extract<15:8>(v3031)
  t389 = extract<63:56>(v3044)
  t390 = extract<55:48>(v3044)
  t391 = extract<47:40>(v3044)
  t392 = extract<39:32>(v3044)
  t393 = extract<31:24>(v3044)
  t394 = extract<23:16>(v3044)
  t395 = extract<15:8>(v3044)
  t396 = extract<63:56>(v3057)
  t397 = extract<55:48>(v3057)
  t398 = extract<47:40>(v3057)
  t399 = extract<39:32>(v3057)
  t400 = extract<31:24>(v3057)
  t401 = extract<23:16>(v3057)
  t402 = extract<15:8>(v3057)
  t403 = extract<63:56>(v3083)
  t404 = extract<55:48>(v3083)
  t405 = extract<47:40>(v3083)
  t406 = extract<39:32>(v3083)
  t407 = extract<31:24>(v3083)
  t408 = extract<23:16>(v3083)
  t409 = extract<15:8>(v3083)
  t410 = extract<63:56>(v3109)
  t411 = extract<55:48>(v3109)
  t412 = extract<47:40>(v3109)
  t413 = extract<39:32>(v3109)
  t414 = extract<31:24>(v3109)
  t415 = extract<23:16>(v3109)
  t416 = extract<15:8>(v3109)
  t417 = extract<63:56>(v3682)
  t418 = extract<55:48>(v3682)
  t419 = extract<47:40>(v3682)
  t420 = extract<39:32>(v3682)
  t421 = extract<31:24>(v3682)
  t422 = extract<23:16>(v3682)
  t423 = extract<15:8>(v3682)
  t424 = extract<63:56>(v3749)
  t425 = extract<55:48>(v3749)
  t426 = extract<47:40>(v3749)
  t427 = extract<39:32>(v3749)
  t428 = extract<31:24>(v3749)
  t429 = extract<23:16>(v3749)
  t430 = extract<15:8>(v3749)
  t431 = extract<63:56>(v3994)
  t432 = extract<55:48>(v3994)
  t433 = extract<47:40>(v3994)
  t434 = extract<39:32>(v3994)
  t435 = extract<31:24>(v3994)
  t436 = extract<23:16>(v3994)
  t437 = extract<15:8>(v3994)
  t438 = extract<63:56>(v4231)
  t439 = extract<55:48>(v4231)
  t440 = extract<47:40>(v4231)
  t441 = extract<39:32>(v4231)
  t442 = extract<31:24>(v4231)
  t443 = extract<23:16>(v4231)
  t444 = extract<15:8>(v4231)
  t445 = extract<63:56>(v5269)
  t446 = extract<55:48>(v5269)
  t447 = extract<47:40>(v5269)
  t448 = extract<39:32>(v5269)
  t449 = extract<31:24>(v5269)
  t450 = extract<23:16>(v5269)
  t451 = extract<15:8>(v5269)
  t452 = (v5295 - v5302)
  t453 = (extract<31:0>(v5319) & extract<31:0>(v5225))
  t454 = extract<63:56>(v5381)
  t455 = extract<55:48>(v5381)
  t456 = extract<47:40>(v5381)
  t457 = extract<39:32>(v5381)
  t458 = extract<31:24>(v5380)
  t459 = extract<23:16>(v5380)
  t460 = extract<15:8>(v5380)
  t461 = ((v5685 == 0) ? 0x1 : 0x0)
  t462 = extract<63:56>(v5737)
  t463 = extract<55:48>(v5737)
  t464 = extract<47:40>(v5737)
  t465 = extract<39:32>(v5737)
  t466 = extract<31:24>(v5737)
  t467 = extract<23:16>(v5737)
  t468 = extract<15:8>(v5737)
  t469 = extract<63:56>(v5779)
  t470 = extract<55:48>(v5779)
  t471 = extract<47:40>(v5779)
  t472 = extract<39:32>(v5779)
  t473 = extract<31:24>(v5779)
  t474 = extract<23:16>(v5779)
  t475 = extract<15:8>(v5779)
  t476 = extract<63:56>(v5952)
  t477 = extract<55:48>(v5952)
  t478 = extract<47:40>(v5952)
  t479 = extract<39:32>(v5952)
  t480 = extract<31:24>(v5952)
  t481 = extract<23:16>(v5952)
  t482 = extract<15:8>(v5952)
  t483 = extract<63:56>(v6032)
  t484 = extract<55:48>(v6032)
  t485 = extract<47:40>(v6032)
  t486 = extract<39:32>(v6032)
  t487 = extract<31:24>(v6032)
  t488 = extract<23:16>(v6032)
  t489 = extract<15:8>(v6032)
  t490 = extract<63:56>(v6112)
  t491 = extract<55:48>(v6112)
  t492 = extract<47:40>(v6112)
  t493 = extract<39:32>(v6112)
  t494 = extract<31:24>(v6112)
  t495 = extract<23:16>(v6112)
  t496 = extract<15:8>(v6112)
  t497 = extract<63:56>(v6728)
  t498 = extract<55:48>(v6728)
  t499 = extract<47:40>(v6728)
  t500 = extract<39:32>(v6728)
  t501 = extract<31:24>(v6728)
  t502 = extract<23:16>(v6728)
  t503 = extract<15:8>(v6728)
  t504 = extract<63:56>(v6833)
  t505 = extract<55:48>(v6833)
  t506 = extract<47:40>(v6833)
  t507 = extract<39:32>(v6833)
  t508 = extract<31:24>(v6833)
  t509 = extract<23:16>(v6833)
  t510 = extract<15:8>(v6833)
  t511 = (extract<31:0>(v7063) & 0x2c8cd3c)
  t512 = (v7045 - v7038)
  t513 = (extract<31:0>(v7093) | v7070)
  t514 = (v7038 - v7031)
  t515 = (extract<31:0>(v7054) + zext<?>(v7105))
  t516 = (v7111 - v7095)
  t517 = (v7120 + 0x164669e)
  t518 = extract<31:0>(v7171)
  t519 = ((((v7190 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f)
  t520 = zext<?>(v7226)
  t521 = extract<63:56>(v7311)
  t522 = extract<55:48>(v7311)
  t523 = extract<47:40>(v7311)
  t524 = extract<39:32>(v7311)
  t525 = extract<31:24>(v7311)
  t526 = extract<23:16>(v7311)
  t527 = extract<15:8>(v7311)
  t528 = extract<63:56>(v7400)
  t529 = extract<55:48>(v7400)
  t530 = extract<47:40>(v7400)
  t531 = extract<39:32>(v7400)
  t532 = extract<31:24>(v7400)
  t533 = extract<23:16>(v7400)
  t534 = extract<15:8>(v7400)
  t535 = ((((v5685 == 0) ? 0x1 : 0x0) | 0x1) & 0x4f)
  t536 = zext<?>(v7453)
  t537 = extract<31:0>(v7629)
  t538 = extract<63:56>(v7693)
  t539 = extract<55:48>(v7693)
  t540 = extract<47:40>(v7693)
  t541 = extract<39:32>(v7693)
  t542 = extract<31:24>(v7693)
  t543 = extract<23:16>(v7693)
  t544 = extract<15:8>(v7693)
  t545 = extract<63:56>(v6980)
  t546 = extract<55:48>(v6980)
  t547 = extract<47:40>(v6980)
  t548 = extract<39:32>(v6980)
  t549 = extract<31:24>(v6980)
  t550 = extract<23:16>(v6980)
  t551 = extract<15:8>(v6980)
  t552 = extract<63:56>(v7241)
  t553 = extract<55:48>(v7241)
  t554 = extract<47:40>(v7241)
  t555 = extract<39:32>(v7241)
  t556 = extract<31:24>(v7241)
  t557 = extract<23:16>(v7241)
  t558 = extract<15:8>(v7241)
  t559 = extract<63:56>(v7728)
  t560 = extract<55:48>(v7728)
  t561 = extract<47:40>(v7728)
  t562 = extract<39:32>(v7728)
  t563 = extract<31:24>(v7728)
  t564 = extract<23:16>(v7728)
  t565 = extract<15:8>(v7728)
  t566 = extract<63:56>(v7741)
  t567 = extract<55:48>(v7741)
  t568 = extract<47:40>(v7741)
  t569 = extract<39:32>(v7741)
  t570 = extract<31:24>(v7741)
  t571 = extract<23:16>(v7741)
  t572 = extract<15:8>(v7741)
  t573 = extract<63:56>(v7478)
  t574 = extract<55:48>(v7478)
  t575 = extract<47:40>(v7478)
  t576 = extract<39:32>(v7478)
  t577 = extract<31:24>(v7478)
  t578 = extract<23:16>(v7478)
  t579 = extract<15:8>(v7478)
  t580 = extract<63:56>(v7567)
  t581 = extract<55:48>(v7567)
  t582 = extract<47:40>(v7567)
  t583 = extract<39:32>(v7567)
  t584 = extract<31:24>(v7567)
  t585 = extract<23:16>(v7567)
  t586 = extract<15:8>(v7567)
  t587 = extract<63:56>(v7915)
  t588 = extract<55:48>(v7915)
  t589 = extract<47:40>(v7915)
  t590 = extract<39:32>(v7915)
  t591 = extract<31:24>(v7915)
  t592 = extract<23:16>(v7915)
  t593 = extract<15:8>(v7915)
  t594 = extract<31:0>(v2979)
  t595 = extract<63:56>(v7987)
  t596 = extract<55:48>(v7987)
  t597 = extract<47:40>(v7987)
  t598 = extract<39:32>(v7987)
  t599 = extract<31:24>(v7987)
  t600 = extract<23:16>(v7987)
  t601 = extract<15:8>(v7987)
  t602 = extract<7:0>(v8415)
  t603 = (0x2 * extract<7:0>(v8415))
  t604 = (0x3 * extract<7:0>(v8415))
  t605 = (0x4 * extract<7:0>(v8415))
  t606 = (0x5 * extract<7:0>(v8415))
  t607 = (0x6 * extract<7:0>(v8415))
  t608 = (0x7 * extract<7:0>(v8415))
  t609 = (0x8 * extract<7:0>(v8415))
  t610 = (0x9 * extract<7:0>(v8415))
  t611 = (0xa * extract<7:0>(v8415))
  t612 = (0xb * extract<7:0>(v8415))
  t613 = (0xc * extract<7:0>(v8415))
  t614 = (0xd * extract<7:0>(v8415))
  t615 = (0xe * extract<7:0>(v8415))
  t616 = (0xf * extract<7:0>(v8415))
  t617 = (0x10 * extract<7:0>(v8415))
  t618 = (0x11 * extract<7:0>(v8415))
  t619 = (0x12 * extract<7:0>(v8415))
  t620 = (0x13 * extract<7:0>(v8415))
  t621 = (0x14 * extract<7:0>(v8415))
  t622 = (0x15 * extract<7:0>(v8415))
  t623 = (0x16 * extract<7:0>(v8415))
  t624 = (0x17 * extract<7:0>(v8415))
  t625 = (0x18 * extract<7:0>(v8415))
  t626 = (0x19 * extract<7:0>(v8415))
  t627 = (0x1a * extract<7:0>(v8415))
  t628 = (0x1b * extract<7:0>(v8415))
  t629 = (0x1c * extract<7:0>(v8415))
  t630 = (0x1d * extract<7:0>(v8415))
  t631 = (0x1e * extract<7:0>(v8415))
  t632 = (0x1f * extract<7:0>(v8415))
  t633 = (0x20 * extract<7:0>(v8415))
  t634 = (0x21 * extract<7:0>(v8415))
  t635 = (0x22 * extract<7:0>(v8415))
  t636 = (0x23 * extract<7:0>(v8415))
  t637 = (0x24 * extract<7:0>(v8415))
  t638 = (0x25 * extract<7:0>(v8415))
  t639 = (0x26 * extract<7:0>(v8415))
  t640 = (0x27 * extract<7:0>(v8415))
  t641 = (0x28 * extract<7:0>(v8415))
  t642 = (0x29 * extract<7:0>(v8415))
  t643 = (0x2a * extract<7:0>(v8415))
  t644 = (0x2b * extract<7:0>(v8415))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016febd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18143784c: mov rbp, rsp
    rbp = v2770;

    // 0x181437856: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181437861: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18143786d: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181437875: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x18143789c: mov rdi, rdx
    rdi = v2848;

    // 0x1814378d9: mov rdi, rcx
    rdi = v2918;

    // 0x1814378ef: imul r8, rdx
    r8 = v2938;

    // 0x181437900: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18143790c: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181437918: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x181437921: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x181437930: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18143793c: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18143794b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181437969: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x181437978: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x181437987: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1814379b1: mov rdi, rcx
    rdi = v2918;

    // 0x1814379c4: imul r8, rdx
    r8 = v3156;

    // 0x1814379e9: mov rdi, rcx
    rdi = v2918;

    // 0x1814379fc: imul r8, rdx
    r8 = v3218;

    // 0x181437a21: mov rsi, rcx
    rsi = v2918;

    // 0x181437a34: imul r8, rdx
    r8 = v3280;

    // 0x181437a4b: mov r8, rcx
    r8 = v2918;

    // 0x181437a5e: imul r9, rdx
    r9 = v3329;

    // 0x181437a75: mov r8, rcx
    r8 = v2918;

    // 0x181437a88: imul r9, rdx
    r9 = v3378;

    // 0x181437a9f: mov r8, rcx
    r8 = v2918;

    // 0x181437ab2: imul r9, rdx
    r9 = v3427;

    // 0x181437add: imul r9, rdx
    r9 = v3485;

    // 0x181437b06: mov r12, rax
    r12 = v2820;

    // 0x181437b4d: mov rcx, rdx
    rcx = v3609;

    // 0x181437b66: mov rdx, rbx
    rdx = v2818;

    // 0x181437b8d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3083;

    // 0x181437ba5: mov rdi, rbx
    rdi = v2818;

    // 0x181437bc3: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x181437be4: mov rax, qword ptr [rbp - 0xc8]
    rax = v2992;

    // 0x181437bff: add r14, r11
    r14 = v3794;

    // 0x181437c1b: add r10, r14
    r10 = v3571;

    // 0x181437c38: sub rsi, r14
    rsi = v3873;

    // 0x181437c3b: add r14, r13
    r14 = v3782;

    // 0x181437c3e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2880;

    // 0x181437c46: sub rsi, r10
    rsi = v3881;

    // 0x181437c49: add r14, r10
    r14 = v3889;

    // 0x181437c51: add r14, rsi
    r14 = v3911;

    // 0x181437c61: mov rax, qword ptr [rbp - 0x88]
    rax = v3044;

    // 0x181437c68: sub rsi, rax
    rsi = t1;

    // 0x181437c75: add r11, rsi
    r11 = t2;

    // 0x181437c7c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3518;

    // 0x181437c83: sub rcx, rax
    rcx = t3;

    // 0x181437c86: sub rcx, r11
    rcx = v3966;

    // 0x181437c89: add r11, rax
    r11 = v3940;

    // 0x181437c90: add rcx, r11
    rcx = v3982;

    // 0x181437cde: or rax, rsi
    rax = v4098;

    // 0x181437cf3: mov rcx, r12
    rcx = v4132;

    // 0x181437cfd: imul rcx, rsi
    rcx = v4136;

    // 0x181437d36: mov rax, qword ptr [rbp - 0xc0]
    rax = v3109;

    // 0x181437d57: or rcx, r11
    rcx = v4255;

    // 0x181437d5e: mov rax, r12
    rax = v4132;

    // 0x181437d64: imul rax, rsi
    rax = v4282;

    // 0x181437da2: or rcx, r11
    rcx = v4384;

    // 0x181437dac: mov rax, r12
    rax = v4132;

    // 0x181437db2: imul rax, rsi
    rax = v4411;

    // 0x181437dd1: mov r13, rax
    r13 = v4460;

    // 0x181437df4: or rcx, rax
    rcx = v4511;

    // 0x181437dfe: mov rax, r12
    rax = v4132;

    // 0x181437e04: imul rax, rsi
    rax = v4538;

    // 0x181437e27: mov r13, rax
    r13 = v4589;

    // 0x181437e47: mov r11, r15
    r11 = v4253;

    // 0x181437e4d: or rcx, rax
    rcx = v4642;

    // 0x181437e57: mov rax, r12
    rax = v4132;

    // 0x181437e5d: imul rax, rsi
    rax = v4669;

    // 0x181437e9d: or rcx, rax
    rcx = v4771;

    // 0x181437eb3: mov r9, r12
    r9 = v4132;

    // 0x181437eb9: imul r9, rsi
    r9 = v4809;

    // 0x181437ece: mov rax, rdx
    rax = v4849;

    // 0x181437ef0: or r8, rax
    r8 = v4897;

    // 0x181437ef7: mov rax, r12
    rax = v4132;

    // 0x181437efd: imul rax, rsi
    rax = v4933;

    // 0x181437f12: mov r12, qword ptr [rbp - 0x88]
    r12 = v3044;

    // 0x181437f19: mov rsi, r12
    rsi = v4958;

    // 0x181437f1c: xor rsi, rax
    rsi = t4;

    // 0x181437f1f: imul rsi, rax
    rsi = t5;

    // 0x181437f23: mov rcx, rsi
    rcx = v4969;

    // 0x181437f26: shr rcx, 0x3c
    rcx = t6;

    // 0x181437f2a: mov rdi, rsi
    rdi = v4969;

    // 0x181437f2d: shr rdi, 0x20
    rdi = t7;

    // 0x181437f31: shr rdi, cl
    rdi = t8;

    // 0x181437f34: xor rdi, rsi
    rdi = t9;

    // 0x181437f41: mov r9, r12
    r9 = v4958;

    // 0x181437f44: xor r9, r8
    r9 = t10;

    // 0x181437f47: imul r9, r8
    r9 = t11;

    // 0x181437f4b: mov rcx, r9
    rcx = v5016;

    // 0x181437f4e: shr rcx, 0x3c
    rcx = t12;

    // 0x181437f52: mov rsi, r9
    rsi = v5016;

    // 0x181437f55: shr rsi, 0x20
    rsi = t13;

    // 0x181437f59: shr rsi, cl
    rsi = t14;

    // 0x181437f5c: imul rdi, rax
    rdi = t15;

    // 0x181437f60: xor rsi, r9
    rsi = t16;

    // 0x181437f63: imul rsi, r8
    rsi = t17;

    // 0x181437f67: xor rdi, rsi
    rdi = t18;

    // 0x181437f74: mov r9, r12
    r9 = v4958;

    // 0x181437f77: xor r9, r8
    r9 = t19;

    // 0x181437f7a: imul r9, r8
    r9 = t20;

    // 0x181437f7e: mov rcx, r9
    rcx = v5078;

    // 0x181437f81: shr rcx, 0x3c
    rcx = t21;

    // 0x181437f85: mov r11, r9
    r11 = v5078;

    // 0x181437f88: shr r11, 0x20
    r11 = t22;

    // 0x181437f8c: shr r11, cl
    r11 = t23;

    // 0x181437f99: add rax, rdi
    rax = t24;

    // 0x181437f9c: xor r11, r9
    r11 = t25;

    // 0x181437f9f: imul r11, r8
    r11 = t26;

    // 0x181437fa3: xor r11, rsi
    r11 = t27;

    // 0x181437fb0: xor r8, r11
    r8 = t28;

    // 0x181437fbd: mov r9, r12
    r9 = v4958;

    // 0x181437fc0: xor r9, rdi
    r9 = t29;

    // 0x181437fc3: imul r9, rdi
    r9 = t30;

    // 0x181437fc7: mov rcx, r9
    rcx = v5155;

    // 0x181437fca: shr rcx, 0x3c
    rcx = t31;

    // 0x181437fce: mov r11, r9
    r11 = v5155;

    // 0x181437fd1: shr r11, 0x20
    r11 = t32;

    // 0x181437fd5: shr r11, cl
    r11 = t33;

    // 0x181437fd8: xor r11, r9
    r11 = t34;

    // 0x181437fdb: imul r11, rdi
    r11 = t35;

    // 0x181437fdf: xor r11, rsi
    r11 = t36;

    // 0x181437fec: xor rcx, r11
    rcx = t37;

    // 0x181437ff1: or rcx, r8
    rcx = t38;

    // 0x181437ff4: sete dil
    rdi = t39;

    // 0x181438002: mov r9, r12
    r9 = v4958;

    // 0x181438005: xor r9, r8
    r9 = t40;

    // 0x181438008: imul r9, r8
    r9 = t41;

    // 0x18143800c: mov rcx, r9
    rcx = v5238;

    // 0x18143800f: shr rcx, 0x3c
    rcx = t42;

    // 0x181438013: mov r11, r9
    r11 = v5238;

    // 0x181438016: shr r11, 0x20
    r11 = t43;

    // 0x18143801a: shr r11, cl
    r11 = t44;

    // 0x181438027: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3057;

    // 0x18143802e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3447;

    // 0x181438036: xor r11, r9
    r11 = t45;

    // 0x181438039: imul r11, r8
    r11 = t46;

    // 0x18143803d: xor r11, rsi
    r11 = t47;

    // 0x18143804f: sete dl
    rdx = t48;

    // 0x18143805c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3031;

    // 0x181438060: mov r9, rbx
    r9 = v5323;

    // 0x181438063: xor r9, rsi
    r9 = t49;

    // 0x181438066: imul r9, rsi
    r9 = t50;

    // 0x18143806a: mov rcx, r9
    rcx = v5334;

    // 0x18143806d: shr rcx, 0x3c
    rcx = t51;

    // 0x181438071: mov r8, r9
    r8 = v5334;

    // 0x181438074: shr r8, 0x20
    r8 = t52;

    // 0x181438078: shr r8, cl
    r8 = t53;

    // 0x18143807b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3518;

    // 0x181438082: mov r11, qword ptr [rbp - 0x10]
    r11 = v3493;

    // 0x181438086: mov r12, qword ptr [rbp - 0x30]
    r12 = v3550;

    // 0x18143808e: and edx, edi
    rdx = t54;

    // 0x181438097: xor r8, r9
    r8 = t55;

    // 0x18143809a: imul r8, rsi
    r8 = t56;

    // 0x1814380a8: mov r9, rbx
    r9 = v5323;

    // 0x1814380ab: xor r9, rdi
    r9 = t57;

    // 0x1814380ae: imul r9, rdi
    r9 = t58;

    // 0x1814380b2: mov rcx, r9
    rcx = v5421;

    // 0x1814380b5: shr rcx, 0x3c
    rcx = t59;

    // 0x1814380b9: mov rsi, r9
    rsi = v5421;

    // 0x1814380bc: shr rsi, 0x20
    rsi = t60;

    // 0x1814380c0: shr rsi, cl
    rsi = t61;

    // 0x1814380c3: xor rsi, r9
    rsi = t62;

    // 0x1814380c6: imul rsi, rdi
    rsi = t63;

    // 0x1814380ca: xor r8, rsi
    r8 = t64;

    // 0x1814380d7: mov r9, rbx
    r9 = v5323;

    // 0x1814380da: xor r9, rdi
    r9 = t65;

    // 0x1814380dd: imul r9, rdi
    r9 = t66;

    // 0x1814380e1: mov rcx, r9
    rcx = v5479;

    // 0x1814380e4: shr rcx, 0x3c
    rcx = t67;

    // 0x1814380e8: mov r11, r9
    r11 = v5479;

    // 0x1814380eb: shr r11, 0x20
    r11 = t68;

    // 0x1814380ef: shr r11, cl
    r11 = t69;

    // 0x1814380fc: xor rcx, r8
    rcx = t70;

    // 0x1814380ff: xor r11, r9
    r11 = t71;

    // 0x181438102: imul r11, rdi
    r11 = t72;

    // 0x181438106: xor r11, rsi
    r11 = t73;

    // 0x181438113: xor r8, r11
    r8 = t74;

    // 0x181438116: or r8, rcx
    r8 = t75;

    // 0x181438123: mov r9, rbx
    r9 = v5323;

    // 0x181438126: xor r9, rdi
    r9 = t76;

    // 0x181438129: imul r9, rdi
    r9 = t77;

    // 0x18143812d: mov rcx, r9
    rcx = v5562;

    // 0x181438130: shr rcx, 0x3c
    rcx = t78;

    // 0x181438134: mov r11, r9
    r11 = v5562;

    // 0x181438137: shr r11, 0x20
    r11 = t79;

    // 0x18143813b: shr r11, cl
    r11 = t80;

    // 0x18143813e: xor r11, r9
    r11 = t81;

    // 0x181438141: imul r11, rdi
    r11 = t82;

    // 0x181438145: xor r11, rsi
    r11 = t83;

    // 0x181438152: xor rcx, r11
    rcx = t84;

    // 0x181438155: imul rax, rdx
    rax = t85;

    // 0x181438159: mov r15, qword ptr [rbp - 0x80]
    r15 = v3539;

    // 0x181438169: mov r12, qword ptr [rbp - 0x60]
    r12 = v3611;

    // 0x18143817e: sub rdi, rax
    rdi = t86;

    // 0x181438187: or rcx, r8
    rcx = t87;

    // 0x18143818a: sete dl
    rdx = t88;

    // 0x18143818d: mov r9, rdx
    r9 = v5687;

    // 0x18143819e: mov rdx, rbx
    rdx = v5323;

    // 0x1814381a1: xor rdx, r8
    rdx = t89;

    // 0x1814381a4: imul rdx, r8
    rdx = t90;

    // 0x1814381a8: mov rcx, rdx
    rcx = v5706;

    // 0x1814381ab: shr rcx, 0x3c
    rcx = t91;

    // 0x1814381af: mov r11, rdx
    r11 = v5706;

    // 0x1814381b2: shr r11, 0x20
    r11 = t92;

    // 0x1814381b6: shr r11, cl
    r11 = t93;

    // 0x1814381c3: mov r10, qword ptr [rbp - 0x48]
    r10 = v3994;

    // 0x1814381d2: xor r11, rdx
    r11 = t94;

    // 0x1814381d5: imul r11, r8
    r11 = t95;

    // 0x1814381d9: xor r11, rsi
    r11 = t96;

    // 0x1814381e0: add rdi, rax
    rdi = v5618;

    // 0x1814381e3: mov rax, r11
    rax = v5779;

    // 0x1814381e6: sub rax, rdi
    rax = t97;

    // 0x1814381f3: add rbx, rax
    rbx = t98;

    // 0x1814381fa: add rbx, rdi
    rbx = v5797;

    // 0x181438207: mov rax, qword ptr [rbp - 0x40]
    rax = v3005;

    // 0x18143820b: mov rdi, rax
    rdi = v5839;

    // 0x18143820e: xor rdi, rsi
    rdi = t99;

    // 0x181438211: imul rdi, rsi
    rdi = t100;

    // 0x181438215: mov rcx, rdi
    rcx = v5850;

    // 0x181438218: shr rcx, 0x3c
    rcx = t101;

    // 0x18143821c: mov rdx, rdi
    rdx = v5850;

    // 0x18143821f: shr rdx, 0x20
    rdx = t102;

    // 0x181438223: shr rdx, cl
    rdx = t103;

    // 0x181438230: mov r10, rax
    r10 = v5839;

    // 0x181438233: mov r11, rax
    r11 = v5839;

    // 0x181438236: xor r10, r9
    r10 = t104;

    // 0x181438239: imul r10, r9
    r10 = t105;

    // 0x18143823d: mov rcx, r10
    rcx = v5892;

    // 0x181438240: shr rcx, 0x3c
    rcx = t106;

    // 0x181438244: mov rax, r10
    rax = v5892;

    // 0x181438247: shr rax, 0x20
    rax = t107;

    // 0x18143824b: shr rax, cl
    rax = t108;

    // 0x18143824e: xor rdx, rdi
    rdx = t109;

    // 0x181438251: imul rdx, rsi
    rdx = t110;

    // 0x181438255: xor rax, r10
    rax = t111;

    // 0x181438258: imul rax, r9
    rax = t112;

    // 0x18143825c: xor rdx, rax
    rdx = t113;

    // 0x181438269: xor rcx, rdx
    rcx = t114;

    // 0x18143826c: mov r8, rcx
    r8 = v5952;

    // 0x181438280: mov rsi, r11
    rsi = v5883;

    // 0x181438283: xor rsi, rdx
    rsi = t115;

    // 0x181438286: imul rsi, rdx
    rsi = t116;

    // 0x18143828a: mov rcx, rsi
    rcx = v5983;

    // 0x18143828d: shr rcx, 0x3c
    rcx = t117;

    // 0x181438291: mov rdi, rsi
    rdi = v5983;

    // 0x181438294: shr rdi, 0x20
    rdi = t118;

    // 0x181438298: shr rdi, cl
    rdi = t119;

    // 0x18143829b: xor rdi, rsi
    rdi = t120;

    // 0x18143829e: imul rdi, rdx
    rdi = t121;

    // 0x1814382a2: xor rdi, rax
    rdi = t122;

    // 0x1814382af: xor rcx, rdi
    rcx = t123;

    // 0x1814382b2: mov r9, rcx
    r9 = v6032;

    // 0x1814382c3: mov rsi, r11
    rsi = v5883;

    // 0x1814382c6: xor rsi, rdx
    rsi = t124;

    // 0x1814382c9: imul rsi, rdx
    rsi = t125;

    // 0x1814382cd: mov rcx, rsi
    rcx = v6063;

    // 0x1814382d0: shr rcx, 0x3c
    rcx = t126;

    // 0x1814382d4: mov rdi, rsi
    rdi = v6063;

    // 0x1814382d7: shr rdi, 0x20
    rdi = t127;

    // 0x1814382db: shr rdi, cl
    rdi = t128;

    // 0x1814382de: xor rdi, rsi
    rdi = t129;

    // 0x1814382e1: imul rdi, rdx
    rdi = t130;

    // 0x1814382e5: xor rdi, rax
    rdi = t131;

    // 0x1814382f2: xor rcx, rdi
    rcx = t132;

    // 0x1814382f5: mov rsi, rcx
    rsi = v6112;

    // 0x181438302: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2880;

    // 0x181438313: sub r10, rbx
    r10 = t133;

    // 0x181438321: mov rcx, r9
    rcx = v6039;

    // 0x181438324: or rcx, r8
    rcx = t134;

    // 0x181438329: or rcx, rsi
    rcx = t135;

    // 0x18143832c: sete dl
    rdx = t136;

    // 0x18143832f: mov r8, rdx
    r8 = v6193;

    // 0x18143833c: mov rsi, r11
    rsi = v5883;

    // 0x18143833f: xor rsi, rdx
    rsi = t137;

    // 0x181438342: imul rsi, rdx
    rsi = t138;

    // 0x181438346: mov rcx, rsi
    rcx = v6208;

    // 0x181438349: shr rcx, 0x3c
    rcx = t139;

    // 0x18143834d: mov r9, rsi
    r9 = v6208;

    // 0x181438350: shr r9, 0x20
    r9 = t140;

    // 0x181438354: shr r9, cl
    r9 = t141;

    // 0x18143835a: mov rdi, r8
    rdi = v6237;

    // 0x181438361: xor r9, rsi
    r9 = t142;

    // 0x181438364: imul r9, rdx
    r9 = t143;

    // 0x181438368: xor r9, rax
    r9 = t144;

    // 0x18143836b: sub r9, rbx
    r9 = t145;

    // 0x18143836e: sub r9, r10
    r9 = v6275;

    // 0x18143837b: add r8, r9
    r8 = t146;

    // 0x181438388: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2979;

    // 0x18143838f: mov r9, r12
    r9 = v6303;

    // 0x181438392: xor r9, rax
    r9 = t147;

    // 0x181438395: imul r9, rax
    r9 = t148;

    // 0x181438399: mov rcx, r9
    rcx = v6314;

    // 0x18143839c: shr rcx, 0x3c
    rcx = t149;

    // 0x1814383a0: mov rsi, r9
    rsi = v6314;

    // 0x1814383a3: shr rsi, 0x20
    rsi = t150;

    // 0x1814383a7: shr rsi, cl
    rsi = t151;

    // 0x1814383aa: mov r11, r12
    r11 = v6303;

    // 0x1814383b7: xor r11, r14
    r11 = t152;

    // 0x1814383ba: imul r11, r14
    r11 = t153;

    // 0x1814383be: mov rcx, r11
    rcx = v6354;

    // 0x1814383c1: shr rcx, 0x3c
    rcx = t154;

    // 0x1814383c5: mov rdx, r11
    rdx = v6354;

    // 0x1814383c8: shr rdx, 0x20
    rdx = t155;

    // 0x1814383cc: shr rdx, cl
    rdx = t156;

    // 0x1814383cf: xor rsi, r9
    rsi = t157;

    // 0x1814383d2: imul rsi, rax
    rsi = t158;

    // 0x1814383d6: xor rdx, r11
    rdx = t159;

    // 0x1814383d9: imul rdx, r14
    rdx = t160;

    // 0x1814383dd: xor rsi, rdx
    rsi = t161;

    // 0x1814383ea: xor rax, rsi
    rax = t162;

    // 0x1814383ed: mov rsi, r12
    rsi = v6303;

    // 0x1814383fa: xor rsi, r9
    rsi = t163;

    // 0x1814383fd: imul rsi, r9
    rsi = t164;

    // 0x181438401: mov rcx, rsi
    rcx = v6432;

    // 0x181438404: shr rcx, 0x3c
    rcx = t165;

    // 0x181438408: mov r11, rsi
    r11 = v6432;

    // 0x18143840b: shr r11, 0x20
    r11 = t166;

    // 0x18143840f: shr r11, cl
    r11 = t167;

    // 0x181438412: xor r11, rsi
    r11 = t168;

    // 0x181438415: imul r11, r9
    r11 = t169;

    // 0x181438419: xor r11, rdx
    r11 = t170;

    // 0x181438426: xor r9, r11
    r9 = t171;

    // 0x181438429: mov rsi, r12
    rsi = v6303;

    // 0x181438436: xor rsi, r11
    rsi = t172;

    // 0x181438439: imul rsi, r11
    rsi = t173;

    // 0x18143843d: mov rcx, rsi
    rcx = v6499;

    // 0x181438440: shr rcx, 0x3c
    rcx = t174;

    // 0x181438444: mov r14, rsi
    r14 = v6499;

    // 0x181438447: shr r14, 0x20
    r14 = t175;

    // 0x18143844b: shr r14, cl
    r14 = t176;

    // 0x18143844e: or r9, rax
    r9 = t177;

    // 0x181438451: xor r14, rsi
    r14 = t178;

    // 0x181438454: imul r14, r11
    r14 = t179;

    // 0x181438458: xor r14, rdx
    r14 = t180;

    // 0x181438465: xor rcx, r14
    rcx = t181;

    // 0x18143846f: mov r13, qword ptr [rbp - 0x20]
    r13 = v2848;

    // 0x18143847a: add rax, rbx
    rax = v5829;

    // 0x181438487: sub rsi, rax
    rsi = t182;

    // 0x181438499: or rcx, r9
    rcx = t183;

    // 0x18143849c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4105;

    // 0x1814384a0: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4146;

    // 0x1814384a4: mov rcx, qword ptr [rdi + rcx]
    rcx = v5367;

    // 0x1814384af: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4262;

    // 0x1814384b3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4290;

    // 0x1814384b7: mov rcx, qword ptr [rdi + rcx]
    rcx = v5367;

    // 0x1814384bf: sete r11b
    r11 = t184;

    // 0x1814384c3: mov r14, r12
    r14 = v6303;

    // 0x1814384d0: xor r14, rdi
    r14 = t185;

    // 0x1814384d3: imul r14, rdi
    r14 = t186;

    // 0x1814384d7: mov rcx, r14
    rcx = v6675;

    // 0x1814384da: shr rcx, 0x3c
    rcx = t187;

    // 0x1814384de: mov r12, r14
    r12 = v6675;

    // 0x1814384e1: shr r12, 0x20
    r12 = t188;

    // 0x1814384e5: shr r12, cl
    r12 = t189;

    // 0x1814384e8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4419;

    // 0x1814384ef: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4391;

    // 0x1814384f6: mov rcx, qword ptr [rcx + r9]
    rcx = v5367;

    // 0x1814384fd: xor r12, r14
    r12 = t190;

    // 0x181438500: imul r12, rdi
    r12 = t191;

    // 0x181438504: xor r12, rdx
    r12 = t192;

    // 0x18143850b: mov rdx, r12
    rdx = v6728;

    // 0x18143850e: sub rdx, rbx
    rdx = t193;

    // 0x181438511: sub rdx, r10
    rdx = v6748;

    // 0x181438514: sub rdx, r8
    rdx = v6756;

    // 0x181438517: sub rdx, rsi
    rdx = v6764;

    // 0x181438524: add rdi, rdx
    rdi = t194;

    // 0x181438527: add rax, qword ptr [rbp - 0xd0]
    rax = t195;

    // 0x18143852e: add rax, rsi
    rax = v6790;

    // 0x18143853b: add rdx, rax
    rdx = t196;

    // 0x18143853e: mov r13, r11
    r13 = v6710;

    // 0x181438549: add rdx, rdi
    rdx = v6808;

    // 0x181438550: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x181438557: sub rcx, rdx
    rcx = t197;

    // 0x18143855a: mov rax, qword ptr [rbp - 0x10]
    rax = v5641;

    // 0x18143855e: or rax, qword ptr [rbp - 0x38]
    rax = v5750;

    // 0x181438577: sub rax, rdx
    rax = t198;

    // 0x18143857a: sub rax, rcx
    rax = v6895;

    // 0x181438587: add r15, rax
    r15 = t199;

    // 0x18143858a: mov rax, qword ptr [rbp - 0x18]
    rax = v6237;

    // 0x18143858e: or rax, qword ptr [rbp - 0x30]
    rax = v6153;

    // 0x18143859a: add r15, rcx
    r15 = v6882;

    // 0x18143859d: add rdx, r15
    rdx = v6852;

    // 0x1814385a0: or r13, qword ptr [rbp - 0x28]
    r13 = v6597;

    // 0x1814385ab: add r15, rdx
    r15 = v6953;

    // 0x1814385b8: mov r11, qword ptr [rbp - 0x40]
    r11 = v3005;

    // 0x1814385bc: mov rcx, r11
    rcx = v6990;

    // 0x1814385bf: and rcx, rdx
    rcx = t200;

    // 0x1814385c2: add rcx, rcx
    rcx = t201;

    // 0x1814385c5: add rdx, r11
    rdx = t202;

    // 0x1814385c8: mov rsi, rdx
    rsi = v7009;

    // 0x1814385cb: sub rdx, rcx
    rdx = t203;

    // 0x1814385d8: mov rdi, r11
    rdi = v6990;

    // 0x1814385db: and rdi, rcx
    rdi = t204;

    // 0x1814385de: and rsi, rcx
    rsi = t205;

    // 0x1814385e1: and rdx, rcx
    rdx = t206;

    // 0x1814385e4: mov rcx, r11
    rcx = v6990;

    // 0x1814385e7: shr rcx, 0x26
    rcx = t207;

    // 0x1814385eb: mov r8, r11
    r8 = v6990;

    // 0x1814385ee: shr r8, 0x25
    r8 = t208;

    // 0x1814385f2: and r8d, 0x2c8cd3c
    r8 = t209;

    // 0x1814385fe: seta bl
    rbx = t210;

    // 0x181438601: or ebx, r8d
    rbx = t211;

    // 0x181438607: adc ecx, 0
    rcx = t212;

    // 0x18143860a: sub ecx, ebx
    rcx = t213;

    // 0x18143860c: add ecx, 0x164669e
    rcx = t214;

    // 0x181438612: shl rcx, 0x26
    rcx = t215;

    // 0x181438616: or rcx, rdx
    rcx = t216;

    // 0x181438619: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6112;

    // 0x181438620: or rdx, qword ptr [rbp - 0xf0]
    rdx = t217;

    // 0x181438627: mov r8, r11
    r8 = v6990;

    // 0x18143862a: sub r8, rcx
    r8 = t218;

    // 0x18143862d: mov r12b, byte ptr [rbp - 2]
    r12 = t219;

    // 0x181438631: mov ebx, r12d
    rbx = t220;

    // 0x181438637: or bl, al
    rbx = t221;

    // 0x181438639: or rdx, qword ptr [rbp - 0x48]
    rdx = t222;

    // 0x18143863d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4518;

    // 0x181438644: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4546;

    // 0x18143864b: mov r9, qword ptr [rsi + rdx]
    r9 = v5367;

    // 0x18143864f: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4649;

    // 0x181438656: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4677;

    // 0x18143865d: mov rsi, qword ptr [rdi + rsi]
    rsi = v5367;

    // 0x181438661: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4778;

    // 0x181438668: mov r10, qword ptr [rbp - 0x110]
    r10 = v4817;

    // 0x18143866f: mov r14, qword ptr [r10 + rdi]
    r14 = v5367;

    // 0x181438673: setne dil
    rdi = t223;

    // 0x181438677: or dil, al
    rdi = t224;

    // 0x18143867a: and dil, bl
    rdi = t225;

    // 0x18143867d: movzx r10d, dil
    r10 = t226;

    // 0x181438681: or r10, r13
    r10 = v7228;

    // 0x181438684: imul r10, r8
    r10 = t227;

    // 0x181438688: add r10, rcx
    r10 = t228;

    // 0x18143868b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3044;

    // 0x181438692: sub r14, rdi
    r14 = t229;

    // 0x181438695: mov r8, qword ptr [rbp - 0x10]
    r8 = v6864;

    // 0x18143869d: mov rax, qword ptr [rbp - 0x98]
    rax = v3018;

    // 0x1814386a4: sub rax, rdi
    rax = t230;

    // 0x1814386a7: sub rax, r14
    rax = v7267;

    // 0x1814386aa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6923;

    // 0x1814386b2: add rax, r14
    rax = v7261;

    // 0x1814386b5: lea rcx, [rax + rdi]
    rcx = v7249;

    // 0x1814386c0: add rax, rcx
    rax = v7297;

    // 0x1814386ca: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3057;

    // 0x1814386d1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6632;

    // 0x1814386d8: sub rdx, rcx
    rdx = t231;

    // 0x1814386df: mov r14, r8
    r14 = v7259;

    // 0x1814386e2: mov rax, r11
    rax = v6990;

    // 0x1814386e5: sub rax, rcx
    rax = t232;

    // 0x1814386e8: sub rax, rdx
    rax = v7350;

    // 0x1814386ef: mov r11, rbx
    r11 = v7283;

    // 0x1814386f2: add rax, rdx
    rax = v7342;

    // 0x1814386f5: add rcx, rax
    rcx = v7330;

    // 0x1814386ff: add rax, rcx
    rax = v7380;

    // 0x181438706: mov al, byte ptr [rbp - 1]
    rax = t233;

    // 0x181438709: or r12b, al
    r12 = t234;

    // 0x18143870c: mov bl, byte ptr [rbp - 3]
    rbx = t235;

    // 0x18143870f: or bl, al
    rbx = t236;

    // 0x181438711: and bl, r12b
    rbx = t237;

    // 0x181438714: mov r8, r13
    r8 = v6961;

    // 0x181438717: or r8, r11
    r8 = v7370;

    // 0x18143871a: movzx ecx, bl
    rcx = t238;

    // 0x18143871d: or r8, rcx
    r8 = v7455;

    // 0x181438720: mov rax, qword ptr [rbp - 0x150]
    rax = v3070;

    // 0x18143872a: imul r8, rax
    r8 = t239;

    // 0x18143872e: add r8, rsi
    r8 = t240;

    // 0x181438731: mov rax, qword ptr [rbp - 0xb8]
    rax = v3083;

    // 0x181438738: sub r9, rax
    r9 = t241;

    // 0x18143874d: sub rsi, rax
    rsi = t242;

    // 0x181438750: sub rsi, r9
    rsi = v7509;

    // 0x18143875d: add rcx, rsi
    rcx = t243;

    // 0x181438764: add rcx, r9
    rcx = v7496;

    // 0x181438767: add rax, rcx
    rax = v7486;

    // 0x181438771: add rcx, rax
    rcx = v7547;

    // 0x18143877e: mov rbx, rdi
    rbx = v7249;

    // 0x181438781: and rbx, r11
    rbx = t244;

    // 0x181438784: mov rax, qword ptr [rbp - 0x158]
    rax = v3096;

    // 0x181438794: mov rsi, r14
    rsi = v7588;

    // 0x181438797: or rsi, r12
    rsi = v7590;

    // 0x18143879a: add r12, r14
    r12 = v7590;

    // 0x1814387a0: lea rdx, [r14 + rsi]
    rdx = v7609;

    // 0x1814387ab: lea r9, [rdx + rdi]
    r9 = v7249;

    // 0x1814387af: shr rdi, 0x29
    rdi = t245;

    // 0x1814387bc: and r9, r11
    r9 = t246;

    // 0x1814387c2: adc esi, edi
    rsi = t247;

    // 0x1814387c7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4913;

    // 0x1814387cb: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4941;

    // 0x1814387d2: mov rdx, qword ptr [rdi + rdx]
    rdx = v5367;

    // 0x1814387d6: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1814387dd: mov r14, qword ptr [rbp - 0x50]
    r14 = v6833;

    // 0x1814387ef: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7311;

    // 0x1814387fe: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7400;

    // 0x181438812: sbb esi, 0
    rsi = t247;

    // 0x18143881d: shl rsi, 0x29
    rsi = t248;

    // 0x181438821: or rsi, r9
    rsi = t249;

    // 0x181438824: sub rax, rsi
    rax = t250;

    // 0x181438827: mov rbx, rax
    rbx = v7798;

    // 0x18143882a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3109;

    // 0x181438831: mov r15, qword ptr [rbp - 0x58]
    r15 = v6649;

    // 0x181438835: sub r15, r9
    r15 = t251;

    // 0x181438838: mov rax, qword ptr [rbp - 0x10]
    rax = v6864;

    // 0x18143884a: mov r11, qword ptr [rbp - 0x108]
    r11 = v5381;

    // 0x181438851: imul r8, r11
    r8 = t252;

    // 0x18143885f: add rdi, r8
    rdi = t253;

    // 0x181438866: or rax, r11
    rax = v7828;

    // 0x181438869: imul rax, rbx
    rax = t254;

    // 0x18143886d: mov r10, qword ptr [rbp - 0x90]
    r10 = v3518;

    // 0x181438874: sub r10, rsi
    r10 = t255;

    // 0x181438877: lea rcx, [rax + rsi]
    rcx = t256;

    // 0x18143887b: sub r10, rax
    r10 = t257;

    // 0x18143887e: sub rbx, rax
    rbx = t258;

    // 0x181438881: mov rax, rbx
    rax = v7879;

    // 0x181438884: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6923;

    // 0x18143888c: add rcx, r10
    rcx = v7869;

    // 0x18143888f: sub rax, r10
    rax = v7887;

    // 0x181438896: add rax, rcx
    rax = v7895;

    // 0x1814388a1: mov eax, dword ptr [rbp - 0xa0]
    rax = t259;

    // 0x1814388a7: mov rcx, r9
    rcx = v7808;

    // 0x1814388aa: sub rax, r9
    rax = t260;

    // 0x1814388ad: sub rax, r15
    rax = v7939;

    // 0x1814388b4: add rax, r15
    rax = v7822;

    // 0x1814388b7: add rcx, rax
    rcx = v7937;

    // 0x1814388c1: add rax, rcx
    rax = v7967;

    // 0x1814388d6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3539;

    // 0x1814388f1: add rcx, rdx
    rcx = v7689;

    // 0x181438909: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x181438910: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2992;

    // 0x18143893c: add rdx, qword ptr [rbp - 0x70]
    rdx = t261;

    // 0x181438940: sub rdx, rsi
    rdx = v8111;

    // 0x18143894d: add r9, rdx
    r9 = t262;

    // 0x181438955: add rsi, rax
    rsi = v8060;

    // 0x181438965: add rax, r9
    rax = v8151;

    // 0x18143897a: add rax, qword ptr [rbp - 0x60]
    rax = t263;

    // 0x181438983: add rcx, rax
    rcx = v8081;

    // 0x181438998: imul rax, r11
    rax = t264;

    // 0x18143899c: sub r8, rdi
    r8 = v7830;

    // 0x1814389a9: add rcx, r8
    rcx = t265;

    // 0x1814389b1: sub r8, rcx
    r8 = v8217;

    // 0x1814389b4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6237;

    // 0x1814389bc: sub r8, rdx
    r8 = v8239;

    // 0x1814389bf: mov rsi, rdx
    rsi = v8249;

    // 0x1814389cc: add rdx, r8
    rdx = t266;

    // 0x1814389d3: add rax, rbx
    rax = t267;

    // 0x1814389d6: add rax, rdi
    rax = v8277;

    // 0x1814389d9: add rax, rcx
    rax = v8285;

    // 0x1814389dc: add rax, rsi
    rax = v8293;

    // 0x1814389df: add rax, rdx
    rax = v8301;

    // 0x1814389ec: add rcx, rax
    rcx = t268;

    // 0x1814389ef: add rcx, r14
    rcx = t269;

    // 0x1814389f9: pop rbp
    rbp = v2057;

    // 0x18039717e: mov rsp, r12
    rsp = v7691;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6980;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7241;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7728;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7741;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7478;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7567;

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
    rax = v7915;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7987;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039718e: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001feebf = t291;
    *(uint8_t*)0x7fff001feebe = t292;
    *(uint8_t*)0x7fff001feebd = t293;
    *(uint8_t*)0x7fff001feebc = t294;
    *(uint8_t*)0x7fff001feebb = t295;
    *(uint8_t*)0x7fff001feeba = t296;
    *(uint8_t*)0x7fff001feeb9 = t297;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t298;
    *(uint8_t*)0x7fff001feec6 = t299;
    *(uint8_t*)0x7fff001feec5 = t300;
    *(uint8_t*)0x7fff001feec4 = t301;
    *(uint8_t*)0x7fff001feec3 = t302;
    *(uint8_t*)0x7fff001feec2 = t303;
    *(uint8_t*)0x7fff001feec1 = t304;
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
    *(uint8_t*)0x7fff001feee7 = t305;
    *(uint8_t*)0x7fff001feee6 = t306;
    *(uint8_t*)0x7fff001feee5 = t307;
    *(uint8_t*)0x7fff001feee4 = t308;
    *(uint8_t*)0x7fff001feee3 = t309;
    *(uint8_t*)0x7fff001feee2 = t310;
    *(uint8_t*)0x7fff001feee1 = t311;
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
    *(uint8_t*)0x7fff001feeff = t312;
    *(uint8_t*)0x7fff001feefe = t313;
    *(uint8_t*)0x7fff001feefd = t314;
    *(uint8_t*)0x7fff001feefc = t315;
    *(uint8_t*)0x7fff001feefb = t316;
    *(uint8_t*)0x7fff001feefa = t317;
    *(uint8_t*)0x7fff001feef9 = t318;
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
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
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
    *(uint8_t*)0x7fff001fef37 = t326;
    *(uint8_t*)0x7fff001fef36 = t327;
    *(uint8_t*)0x7fff001fef35 = t328;
    *(uint8_t*)0x7fff001fef34 = t329;
    *(uint8_t*)0x7fff001fef33 = t330;
    *(uint8_t*)0x7fff001fef32 = t331;
    *(uint8_t*)0x7fff001fef31 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef7f = t340;
    *(uint8_t*)0x7fff001fef7e = t341;
    *(uint8_t*)0x7fff001fef7d = t342;
    *(uint8_t*)0x7fff001fef7c = t343;
    *(uint8_t*)0x7fff001fef7b = t344;
    *(uint8_t*)0x7fff001fef7a = t345;
    *(uint8_t*)0x7fff001fef79 = t346;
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
    *(uint8_t*)0x7fff001fefbf = t347;
    *(uint8_t*)0x7fff001fefbe = t348;
    *(uint8_t*)0x7fff001fefbd = t349;
    *(uint8_t*)0x7fff001fefbc = t350;
    *(uint8_t*)0x7fff001fefbb = t351;
    *(uint8_t*)0x7fff001fefba = t352;
    *(uint8_t*)0x7fff001fefb9 = t353;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803af223: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016fece: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016fedf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18143784b: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18143785a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5e;
    *(uint8_t*)0x7fff001fed66 = 0x1c;
    *(uint8_t*)0x7fff001fed65 = 0x11;
    *(uint8_t*)0x7fff001fed64 = 0x6b;
    *(uint8_t*)0x7fff001fed63 = 0x34;
    *(uint8_t*)0x7fff001fed62 = 0x68;
    *(uint8_t*)0x7fff001fed61 = 0x3;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x181437866: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x181437896: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3e57ad3fce2a373a;

    // 0x18143789f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2848;

    // 0x1814378af: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8c7698d14f0d148a;

    // 0x1814378b5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x1814378c3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8c7698d14f0d1489;

    // 0x1814378c9: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1814378f9: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x181437905: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t361;
    *(uint8_t*)0x7fff001fed96 = t362;
    *(uint8_t*)0x7fff001fed95 = t363;
    *(uint8_t*)0x7fff001fed94 = t364;
    *(uint8_t*)0x7fff001fed93 = t365;
    *(uint8_t*)0x7fff001fed92 = t366;
    *(uint8_t*)0x7fff001fed91 = t367;
    *(uint64_t*)0x7fff001fed90 = v2979;

    // 0x181437911: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2992;

    // 0x18143791d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t368;
    *(uint8_t*)0x7fff001fedf6 = t369;
    *(uint8_t*)0x7fff001fedf5 = t370;
    *(uint8_t*)0x7fff001fedf4 = t371;
    *(uint8_t*)0x7fff001fedf3 = t372;
    *(uint8_t*)0x7fff001fedf2 = t373;
    *(uint8_t*)0x7fff001fedf1 = t374;
    *(uint64_t*)0x7fff001fedf0 = v3005;

    // 0x181437929: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t375;
    *(uint8_t*)0x7fff001fed9e = t376;
    *(uint8_t*)0x7fff001fed9d = t377;
    *(uint8_t*)0x7fff001fed9c = t378;
    *(uint8_t*)0x7fff001fed9b = t379;
    *(uint8_t*)0x7fff001fed9a = t380;
    *(uint8_t*)0x7fff001fed99 = t381;
    *(uint64_t*)0x7fff001fed98 = v3018;

    // 0x181437938: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t382;
    *(uint8_t*)0x7fff001fedfe = t383;
    *(uint8_t*)0x7fff001fedfd = t384;
    *(uint8_t*)0x7fff001fedfc = t385;
    *(uint8_t*)0x7fff001fedfb = t386;
    *(uint8_t*)0x7fff001fedfa = t387;
    *(uint8_t*)0x7fff001fedf9 = t388;
    *(uint64_t*)0x7fff001fedf8 = v3031;

    // 0x181437944: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t389;
    *(uint8_t*)0x7fff001fedae = t390;
    *(uint8_t*)0x7fff001fedad = t391;
    *(uint8_t*)0x7fff001fedac = t392;
    *(uint8_t*)0x7fff001fedab = t393;
    *(uint8_t*)0x7fff001fedaa = t394;
    *(uint8_t*)0x7fff001feda9 = t395;
    *(uint64_t*)0x7fff001feda8 = v3044;

    // 0x181437953: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v3057;

    // 0x181437962: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3070;

    // 0x181437971: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t403;
    *(uint8_t*)0x7fff001fed7e = t404;
    *(uint8_t*)0x7fff001fed7d = t405;
    *(uint8_t*)0x7fff001fed7c = t406;
    *(uint8_t*)0x7fff001fed7b = t407;
    *(uint8_t*)0x7fff001fed7a = t408;
    *(uint8_t*)0x7fff001fed79 = t409;
    *(uint64_t*)0x7fff001fed78 = v3083;

    // 0x181437980: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3096;

    // 0x18143798f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t410;
    *(uint8_t*)0x7fff001fed76 = t411;
    *(uint8_t*)0x7fff001fed75 = t412;
    *(uint8_t*)0x7fff001fed74 = t413;
    *(uint8_t*)0x7fff001fed73 = t414;
    *(uint8_t*)0x7fff001fed72 = t415;
    *(uint8_t*)0x7fff001fed71 = t416;
    *(uint64_t*)0x7fff001fed70 = v3109;

    // 0x1814379a0: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed5f = t382;
    *(uint8_t*)0x7fff001fed5e = t383;
    *(uint8_t*)0x7fff001fed5d = t384;
    *(uint8_t*)0x7fff001fed5c = t385;
    *(uint8_t*)0x7fff001fed5b = t386;
    *(uint8_t*)0x7fff001fed5a = t387;
    *(uint8_t*)0x7fff001fed59 = t388;
    *(uint64_t*)0x7fff001fed58 = v3031;

    // 0x1814379d8: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v3044;

    // 0x181437a10: mov qword ptr [rdi + rsi], r9
    *(uint64_t*)0x7fff001fed58 = v3070;

    // 0x181437abc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3447;

    // 0x181437ae1: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3493;

    // 0x181437af5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x6e;
    *(uint8_t*)0x7fff001feda6 = 0xe4;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0x7f;
    *(uint64_t*)0x7fff001feda0 = v3518;

    // 0x181437b19: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3550;

    // 0x181437b34: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf7931222cdfd24e1;

    // 0x181437b37: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181437b47: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf7931222cdfd24e2;

    // 0x181437b5c: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x1ff000;

    // 0x181437b79: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x58;

    // 0x181437b94: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v3682;

    // 0x181437bac: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181437bca: mov qword ptr [r13 + rsi], rax
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v3749;

    // 0x181437c06: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3611;

    // 0x181437c14: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x11;
    *(uint8_t*)0x7fff001fedb6 = 0xf3;
    *(uint8_t*)0x7fff001fedb5 = 0x72;
    *(uint8_t*)0x7fff001fedb4 = 0x32;
    *(uint8_t*)0x7fff001fedb3 = 0x99;
    *(uint8_t*)0x7fff001fedb2 = 0x7b;
    *(uint8_t*)0x7fff001fedb1 = 0x42;
    *(uint64_t*)0x7fff001fedb0 = v3539;

    // 0x181437c93: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v3994;

    // 0x181437ca5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x60;

    // 0x181437cc0: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181437ce1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4105;

    // 0x181437d01: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4146;

    // 0x181437d0b: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x68;

    // 0x181437d22: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181437d3d: mov qword ptr [r13 + r15], rax
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v4231;

    // 0x181437d5a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4262;

    // 0x181437d68: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4290;

    // 0x181437d76: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x70;

    // 0x181437d8d: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181437da5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v4391;

    // 0x181437db6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xfc;
    *(uint64_t*)0x7fff001fed30 = v4419;

    // 0x181437dc6: cmp ecx, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181437ddb: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x181437df7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v4518;

    // 0x181437e08: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v4546;

    // 0x181437e1d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181437e31: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x181437e50: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v4649;

    // 0x181437e61: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v4677;

    // 0x181437e77: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x88;

    // 0x181437e8c: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181437ea0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v4778;

    // 0x181437ebd: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v4817;

    // 0x181437ec6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x181437ed8: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x181437ef3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4913;

    // 0x181437f01: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xfc;
    *(uint64_t*)0x7fff001fecf0 = v4941;

    // 0x181438032: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fed5f = t445;
    *(uint8_t*)0x7fff001fed5e = t446;
    *(uint8_t*)0x7fff001fed5d = t447;
    *(uint8_t*)0x7fff001fed5c = t448;
    *(uint8_t*)0x7fff001fed5b = t449;
    *(uint8_t*)0x7fff001fed5a = t450;
    *(uint8_t*)0x7fff001fed59 = t451;
    *(uint64_t*)0x7fff001fed58 = v5269;

    // 0x18143804c: cmp r11, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x18143808a: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0x5c;
    *(uint8_t*)0x7fff001fed5d = 0x20;
    *(uint8_t*)0x7fff001fed5c = 0x99;
    *(uint8_t*)0x7fff001fed5b = 0x8f;
    *(uint8_t*)0x7fff001fed5a = 0x1a;
    *(uint8_t*)0x7fff001fed59 = 0xa7;
    *(uint64_t*)0x7fff001fed58 = v5367;

    // 0x18143808e: and edx, edi
    *(bytes<0>*)<sym> = t453;

    // 0x181438090: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v5381;

    // 0x181438163: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x4e;

    // 0x181438170: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5641;

    // 0x181438190: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t461;
    *(uint8_t*)0x7fff001fee2d = t461;

    // 0x1814381c7: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x18031d9af = t462;
    *(uint8_t*)0x18031d9ae = t463;
    *(uint8_t*)0x18031d9ad = t464;
    *(uint8_t*)0x18031d9ac = t465;
    *(uint8_t*)0x18031d9ab = t466;
    *(uint8_t*)0x18031d9aa = t467;
    *(uint8_t*)0x18031d9a9 = t468;
    *(uint64_t*)0x18031d9a8 = v5737;

    // 0x1814381ce: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5750;

    // 0x1814381dc: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v5779;

    // 0x18143826f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t476;
    *(uint8_t*)0x7fff001fed46 = t477;
    *(uint8_t*)0x7fff001fed45 = t478;
    *(uint8_t*)0x7fff001fed44 = t479;
    *(uint8_t*)0x7fff001fed43 = t480;
    *(uint8_t*)0x7fff001fed42 = t481;
    *(uint8_t*)0x7fff001fed41 = t482;
    *(uint64_t*)0x7fff001fed40 = v5952;

    // 0x1814382b5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t483;
    *(uint8_t*)0x7fff001fedee = t484;
    *(uint8_t*)0x7fff001feded = t485;
    *(uint8_t*)0x7fff001fedec = t486;
    *(uint8_t*)0x7fff001fedeb = t487;
    *(uint8_t*)0x7fff001fedea = t488;
    *(uint8_t*)0x7fff001fede9 = t489;
    *(uint64_t*)0x7fff001fede8 = v6032;

    // 0x1814382f8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t490;
    *(uint8_t*)0x7fff001fed4e = t491;
    *(uint8_t*)0x7fff001fed4d = t492;
    *(uint8_t*)0x7fff001fed4c = t493;
    *(uint8_t*)0x7fff001fed4b = t494;
    *(uint8_t*)0x7fff001fed4a = t495;
    *(uint8_t*)0x7fff001fed49 = t496;
    *(uint64_t*)0x7fff001fed48 = v6112;

    // 0x181438319: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6153;

    // 0x18143835d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6237;

    // 0x18143848e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6597;

    // 0x1814384a8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x91;
    *(uint8_t*)0x7fff001fed56 = 0x5c;
    *(uint8_t*)0x7fff001fed55 = 0x20;
    *(uint8_t*)0x7fff001fed54 = 0x99;
    *(uint8_t*)0x7fff001fed53 = 0x8f;
    *(uint8_t*)0x7fff001fed52 = 0x1a;
    *(uint8_t*)0x7fff001fed51 = 0xa7;
    *(uint64_t*)0x7fff001fed50 = v6632;

    // 0x1814384bb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x91;
    *(uint8_t*)0x7fff001fedde = 0x5c;
    *(uint8_t*)0x7fff001feddd = 0x20;
    *(uint8_t*)0x7fff001feddc = 0x99;
    *(uint8_t*)0x7fff001feddb = 0x8f;
    *(uint8_t*)0x7fff001fedda = 0x1a;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v6649;

    // 0x181438507: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t497;
    *(uint8_t*)0x7fff001fedc6 = t498;
    *(uint8_t*)0x7fff001fedc5 = t499;
    *(uint8_t*)0x7fff001fedc4 = t500;
    *(uint8_t*)0x7fff001fedc3 = t501;
    *(uint8_t*)0x7fff001fedc2 = t502;
    *(uint8_t*)0x7fff001fedc1 = t503;
    *(uint64_t*)0x7fff001fedc0 = v6728;

    // 0x181438541: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6710;

    // 0x18143854c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t504;
    *(uint8_t*)0x7fff001fede6 = t505;
    *(uint8_t*)0x7fff001fede5 = t506;
    *(uint8_t*)0x7fff001fede4 = t507;
    *(uint8_t*)0x7fff001fede3 = t508;
    *(uint8_t*)0x7fff001fede2 = t509;
    *(uint8_t*)0x7fff001fede1 = t510;
    *(uint64_t*)0x7fff001fede0 = v6833;

    // 0x181438562: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6864;

    // 0x181438592: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6923;

    // 0x1814385f2: and r8d, 0x2c8cd3c
    *(bytes<0>*)<sym> = t511;

    // 0x1814385fb: cmp rdx, rsi
    *(bytes<0>*)<sym> = t512;

    // 0x181438601: or ebx, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x181438604: cmp rsi, rdi
    *(bytes<0>*)<sym> = t514;

    // 0x181438607: adc ecx, 0
    *(bytes<0>*)<sym> = t515;

    // 0x18143860a: sub ecx, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x18143860c: add ecx, 0x164669e
    *(bytes<0>*)<sym> = t517;

    // 0x181438631: mov ebx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x18143867d: movzx r10d, dil
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1814386c3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t521;
    *(uint8_t*)0x7fff001fed9e = t522;
    *(uint8_t*)0x7fff001fed9d = t523;
    *(uint8_t*)0x7fff001fed9c = t524;
    *(uint8_t*)0x7fff001fed9b = t525;
    *(uint8_t*)0x7fff001fed9a = t526;
    *(uint8_t*)0x7fff001fed99 = t527;
    *(uint64_t*)0x7fff001fed98 = v7311;

    // 0x181438702: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t528;
    *(uint8_t*)0x7fff001fedf6 = t529;
    *(uint8_t*)0x7fff001fedf5 = t530;
    *(uint8_t*)0x7fff001fedf4 = t531;
    *(uint8_t*)0x7fff001fedf3 = t532;
    *(uint8_t*)0x7fff001fedf2 = t533;
    *(uint8_t*)0x7fff001fedf1 = t534;
    *(uint64_t*)0x7fff001fedf0 = v7400;

    // 0x18143871a: movzx ecx, bl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x1814387b5: cmp r14, r12
    *(bytes<0>*)<sym> = 0xfffffffffffff001;

    // 0x1814387bf: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814387c2: adc esi, edi
    *(bytes<0>*)<sym> = t537;

    // 0x1814387c4: cmp r12, rdx
    *(bytes<0>*)<sym> = v7601;

    // 0x1814387e1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v7693;

    // 0x1814387e5: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v6980;

    // 0x1814387ea: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t552;
    *(uint8_t*)0x7fff001feebe = t553;
    *(uint8_t*)0x7fff001feebd = t554;
    *(uint8_t*)0x7fff001feebc = t555;
    *(uint8_t*)0x7fff001feebb = t556;
    *(uint8_t*)0x7fff001feeba = t557;
    *(uint8_t*)0x7fff001feeb9 = t558;
    *(uint64_t*)0x7fff001feeb8 = v7241;

    // 0x1814387f6: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t559;
    *(uint8_t*)0x7fff001feefe = t560;
    *(uint8_t*)0x7fff001feefd = t561;
    *(uint8_t*)0x7fff001feefc = t562;
    *(uint8_t*)0x7fff001feefb = t563;
    *(uint8_t*)0x7fff001feefa = t564;
    *(uint8_t*)0x7fff001feef9 = t565;
    *(uint64_t*)0x7fff001feef8 = v7728;

    // 0x181438802: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t566;
    *(uint8_t*)0x7fff001fef36 = t567;
    *(uint8_t*)0x7fff001fef35 = t568;
    *(uint8_t*)0x7fff001fef34 = t569;
    *(uint8_t*)0x7fff001fef33 = t570;
    *(uint8_t*)0x7fff001fef32 = t571;
    *(uint8_t*)0x7fff001fef31 = t572;
    *(uint64_t*)0x7fff001fef30 = v7741;

    // 0x18143880a: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t573;
    *(uint8_t*)0x7fff001fef3e = t574;
    *(uint8_t*)0x7fff001fef3d = t575;
    *(uint8_t*)0x7fff001fef3c = t576;
    *(uint8_t*)0x7fff001fef3b = t577;
    *(uint8_t*)0x7fff001fef3a = t578;
    *(uint8_t*)0x7fff001fef39 = t579;
    *(uint64_t*)0x7fff001fef38 = v7478;

    // 0x181438815: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v7567;

    // 0x181438899: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v7915;

    // 0x1814388a1: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t594;

    // 0x1814388c4: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v7987;

    // 0x1814388f4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0x5c;
    *(uint8_t*)0x7fff001fefdd = 0x20;
    *(uint8_t*)0x7fff001fefdc = 0x99;
    *(uint8_t*)0x7fff001fefdb = 0x8f;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v8039;

    // 0x181438968: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xe3;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x4b;
    *(uint8_t*)0x7fff001fefe2 = 0x5d;
    *(uint8_t*)0x7fff001fefe1 = 0xba;
    *(uint64_t*)0x7fff001fefe0 = v8159;

    // 0x181438986: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x47;
    *(uint64_t*)0x7fff001fefe8 = v8192;

    // 0x180397181: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x180397186;

    // 0x18039718e: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x180397190;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;
```
