# Devirtualized pseudocode — chain driver_14047f23f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047f23f` |
| seed | `0x4c7544f2e50985d2` |
| insns_emulated | `3747` |
| expected_insns | `1076` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1462` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 6579 |
| stmts after lifting | 2432 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1464
```

## CSE common sub-expressions

```
    t1 = (v3427 & v3401)
    t2 = (v3436 >> 0x1d)
    t3 = (v3449 & v3401)
    t4 = (v3425 >> 0x3a)
    t5 = (v3610 & v3597)
    t6 = (v3568 & v3597)
    t7 = (v3642 >> 0x27)
    t8 = (v3775 >> 0x26)
    t9 = zext<?>(v3806)
   t10 = (v3570 & v3823)
   t11 = (v3840 << 0x27)
   t12 = (v3848 | v3825)
   t13 = (v3855 - v3875)
   t14 = (v3893 + v3883)
   t15 = (v3905 + v3913)
   t16 = (v3979 + v3958)
   t17 = (v5033 ^ v5031)
   t18 = (v5037 * v5031)
   t19 = (v5048 >> 0x3c)
   t20 = (v5057 >> 0x20)
   t21 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
   t22 = (v5066 ^ v5044)
   t23 = (v5082 ^ v5080)
   t24 = (v5084 * v5080)
   t25 = (v5095 >> 0x3c)
   t26 = (v5104 >> 0x20)
   t27 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t28 = (v5073 * v5031)
   t29 = (v5113 ^ v5091)
   t30 = (v5124 * v5080)
   t31 = (v5120 ^ v5131)
   t32 = (v5144 ^ v5142)
   t33 = (v5148 * v5142)
   t34 = (v5159 >> 0x3c)
   t35 = (v5168 >> 0x20)
   t36 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t37 = (v5184 + v5135)
   t38 = (v5177 ^ v5155)
   t39 = (v5194 * v5142)
   t40 = (v5201 ^ v5131)
   t41 = (v5212 ^ v5205)
   t42 = (v5223 ^ v5221)
   t43 = (v5236 * v5221)
   t44 = (v5247 >> 0x3c)
   t45 = (v5256 >> 0x20)
   t46 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
   t47 = (v5265 ^ v5243)
   t48 = (v5272 * v5221)
   t49 = (v5279 ^ v5131)
   t50 = (v5290 ^ v5283)
   t51 = (v5292 | v5214)
   t52 = concat(0x0, ((v5311 == 1) ? 0x1 : 0x0))
   t53 = (v5146 ^ v5315)
   t54 = (v5317 * v5315)
   t55 = (v5328 >> 0x3c)
   t56 = (v5337 >> 0x20)
   t57 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t58 = (v5346 ^ v5324)
   t59 = (v5474 * v5315)
   t60 = (v5481 ^ v5131)
   t61 = concat(0x0, ((v5500 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v5525)
   t63 = (v5186 * v5533)
   t64 = (v5785 - v5757)
   t65 = (v5795 + v5757)
   t66 = (v6013 - v6005)
   t67 = (v6023 + v6015)
   t68 = (v6041 ^ v6037)
   t69 = (v6043 * v6037)
   t70 = (v6054 >> 0x3c)
   t71 = (v6063 >> 0x20)
   t72 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
   t73 = (v6072 ^ v6050)
   t74 = (v6087 * v6037)
   t75 = (v6100 ^ v6098)
   t76 = (v6102 * v6098)
   t77 = (v6113 >> 0x3c)
   t78 = (v6122 >> 0x20)
   t79 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
   t80 = (v6131 ^ v6109)
   t81 = (v6138 * v6098)
   t82 = (v6145 ^ v6094)
   t83 = (v6156 ^ v6149)
   t84 = (v6167 ^ v6165)
   t85 = (v6169 * v6165)
   t86 = (v6180 >> 0x3c)
   t87 = (v6189 >> 0x20)
   t88 = (v6191 >> (zext<64>(extract<7:0>(v6182)) & 0x3f))
   t89 = (v6198 ^ v6176)
   t90 = (v6205 * v6165)
   t91 = (v6212 ^ v6094)
   t92 = (v6225 ^ v6223)
   t93 = (v6227 * v6223)
   t94 = (v6238 >> 0x3c)
   t95 = (v6247 >> 0x20)
   t96 = (v6249 >> (zext<64>(extract<7:0>(v6240)) & 0x3f))
   t97 = (v6263 ^ v6216)
   t98 = (v6265 | v6158)
   t99 = (v6256 ^ v6234)
  t100 = (v6279 * v6223)
  t101 = (v6286 ^ v6094)
  t102 = (v6297 ^ v6290)
  t103 = (v6317 - v6079)
  t104 = (v6299 | v6272)
  t105 = concat(0x0, ((v6356 == 1) ? 0x1 : 0x0))
  t106 = (v6362 ^ v6360)
  t107 = (v6364 * v6360)
  t108 = (v6375 >> 0x3c)
  t109 = (v6384 >> 0x20)
  t110 = (v6386 >> (zext<64>(extract<7:0>(v6377)) & 0x3f))
  t111 = zext<?>(v6400)
  t112 = (v6393 ^ v6371)
  t113 = (v6419 * v6360)
  t114 = (v6426 ^ v6094)
  t115 = (v6448 - v6079)
  t116 = (v6450 - v6340)
  t117 = (v6470 ^ v6466)
  t118 = (v6472 * v6466)
  t119 = (v6483 >> 0x3c)
  t120 = (v6492 >> 0x20)
  t121 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t122 = (v6508 + v6458)
  t123 = (v6501 ^ v6479)
  t124 = (v6518 * v6466)
  t125 = (v6531 ^ v6529)
  t126 = (v6533 * v6529)
  t127 = (v6544 >> 0x3c)
  t128 = (v6553 >> 0x20)
  t129 = (v6555 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t130 = (v6562 ^ v6540)
  t131 = (v6569 * v6529)
  t132 = (v6576 ^ v6525)
  t133 = (v6587 ^ v6580)
  t134 = (v6598 ^ v6596)
  t135 = (v6600 * v6596)
  t136 = (v6611 >> 0x3c)
  t137 = (v6620 >> 0x20)
  t138 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
  t139 = (v6629 ^ v6607)
  t140 = (v6636 * v6596)
  t141 = (v6643 ^ v6525)
  t142 = (v6656 ^ v6654)
  t143 = (v6658 * v6654)
  t144 = (v6669 >> 0x3c)
  t145 = (v6678 >> 0x20)
  t146 = (v6680 >> (zext<64>(extract<7:0>(v6671)) & 0x3f))
  t147 = (v6694 ^ v6647)
  t148 = (v6696 | v6589)
  t149 = (v6687 ^ v6665)
  t150 = (v6710 * v6654)
  t151 = (v6717 ^ v6525)
  t152 = (v6728 ^ v6721)
  t153 = (v6510 * v6401)
  t154 = (v6340 + v6737)
  t155 = (v6752 + v6079)
  t156 = (v6762 - v6754)
  t157 = (v6730 | v6703)
  t158 = concat(0x0, ((v6794 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v6851)
  t160 = (v6863 ^ v6861)
  t161 = (v6865 * v6861)
  t162 = (v6876 >> 0x3c)
  t163 = (v6885 >> 0x20)
  t164 = (v6887 >> (zext<64>(extract<7:0>(v6878)) & 0x3f))
  t165 = (v6894 ^ v6872)
  t166 = (v6901 * v6861)
  t167 = (v6908 ^ v6525)
  t168 = (v6919 - v6079)
  t169 = (v6921 - v6340)
  t170 = (v6929 - v6737)
  t171 = (v6937 - v6774)
  t172 = (v6953 + v6945)
  t173 = (v6754 + v5353)
  t174 = (v6963 + v6774)
  t175 = (v6979 + v6971)
  t176 = (v6955 * v6859)
  t177 = (v6981 + v7002)
  t178 = (v7036 | v7038)
  t179 = (v7040 | v7047)
  t180 = (v7058 * v3981)
  t181 = (v7069 + v6468)
  t182 = (v7071 - v7065)
  t183 = (v7065 + v3938)
  t184 = (v7097 + v7089)
  t185 = (v6989 | v6772)
  t186 = (v7087 * v7107)
  t187 = (v7099 + v7114)
  t188 = (v7128 - v7126)
  t189 = (v7029 | v7047)
  t190 = (v7138 | v7107)
  t191 = (v7145 | v7038)
  t192 = (v7130 * v7159)
  t193 = (v7166 + v7126)
  t194 = (v7025 | v7047)
  t195 = (v7225 | v7207)
  t196 = concat(extract<63:8>(v7207), 0x0)
  t197 = concat(extract<63:8>(v7118), 0x1)
  t198 = concat(extract<63:8>(v7118), 0x0)
  t199 = (v7199 * v7343)
  t200 = (v7375 - v7373)
  t201 = (v7377 * v7159)
  t202 = (v7385 + v7373)
  t203 = (v7410 * v7343)
  t204 = (v7445 * v7343)
  t205 = (v7513 * v7227)
  t206 = (v7521 + v7499)
  t207 = (v7552 * v7554)
  t208 = (v7560 + v7556)
  t209 = (v7650 * v7107)
  t210 = (v7687 * v7343)
  t211 = (v7722 * v7343)
  t212 = (v7757 * v7343)
  t213 = (v7792 * v7343)
  t214 = (v7861 * v7636)
  t215 = (v6912 + v7873)
  t216 = (v7883 - v7869)
  t217 = (v7901 + v7893)
  t218 = (v7903 * v7911)
  t219 = (v7913 + v7891)
  t220 = (v7967 + v6430)
  t221 = (v7989 - v7985)
  t222 = (v8005 + v7997)
  t223 = (v8007 * v6401)
  t224 = (v8029 + v8015)
  t225 = (v8089 * v7554)
  t226 = (v7556 - v7570)
  t227 = (v8103 + v8095)
  t228 = (v8105 * v7636)
  t229 = (v8095 - v8113)
  t230 = (v8125 + v8117)
  t231 = (v8117 - v8135)
  t232 = (v8147 + v8139)
  t233 = (v8149 * v7911)
  t234 = (v8091 + v7945)
  t235 = (v8161 + v7570)
  t236 = (v8169 + v8113)
  t237 = (v8177 + v8135)
  t238 = (v8185 + v8157)
  t239 = (v8201 + v8193)
  t240 = (v8203 + v7006)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v3425)
  t326 = extract<55:48>(v3425)
  t327 = extract<47:40>(v3425)
  t328 = extract<39:32>(v3425)
  t329 = extract<31:24>(v3425)
  t330 = extract<23:16>(v3425)
  t331 = extract<15:8>(v3425)
  t332 = extract<63:56>(v3536)
  t333 = extract<55:48>(v3536)
  t334 = extract<47:40>(v3536)
  t335 = extract<39:32>(v3536)
  t336 = extract<31:24>(v3536)
  t337 = extract<23:16>(v3536)
  t338 = extract<15:8>(v3536)
  t339 = (v3635 - v3612)
  t340 = (extract<31:0>(v3644) + zext<?>(v3800))
  t341 = extract<63:56>(v3855)
  t342 = extract<55:48>(v3855)
  t343 = extract<47:40>(v3855)
  t344 = extract<39:32>(v3855)
  t345 = extract<31:24>(v3855)
  t346 = extract<23:16>(v3855)
  t347 = extract<15:8>(v3855)
  t348 = extract<63:56>(v3917)
  t349 = extract<55:48>(v3917)
  t350 = extract<47:40>(v3917)
  t351 = extract<39:32>(v3917)
  t352 = extract<31:24>(v3917)
  t353 = extract<23:16>(v3917)
  t354 = extract<15:8>(v3917)
  t355 = extract<63:56>(v3981)
  t356 = extract<55:48>(v3981)
  t357 = extract<47:40>(v3981)
  t358 = extract<39:32>(v3981)
  t359 = extract<31:24>(v3981)
  t360 = extract<23:16>(v3981)
  t361 = extract<15:8>(v3981)
  t362 = extract<63:56>(v5146)
  t363 = extract<55:48>(v5146)
  t364 = extract<47:40>(v5146)
  t365 = extract<39:32>(v5146)
  t366 = extract<31:24>(v5146)
  t367 = extract<23:16>(v5146)
  t368 = extract<15:8>(v5146)
  t369 = extract<63:56>(v5366)
  t370 = extract<55:48>(v5366)
  t371 = extract<47:40>(v5366)
  t372 = extract<39:32>(v5366)
  t373 = extract<31:24>(v5366)
  t374 = extract<23:16>(v5366)
  t375 = extract<15:8>(v5366)
  t376 = extract<63:56>(v5392)
  t377 = extract<55:48>(v5392)
  t378 = extract<47:40>(v5392)
  t379 = extract<39:32>(v5392)
  t380 = extract<31:24>(v5392)
  t381 = extract<23:16>(v5392)
  t382 = extract<15:8>(v5392)
  t383 = extract<63:56>(v5405)
  t384 = extract<55:48>(v5405)
  t385 = extract<47:40>(v5405)
  t386 = extract<39:32>(v5405)
  t387 = extract<31:24>(v5405)
  t388 = extract<23:16>(v5405)
  t389 = extract<15:8>(v5405)
  t390 = extract<63:56>(v5418)
  t391 = extract<55:48>(v5418)
  t392 = extract<47:40>(v5418)
  t393 = extract<39:32>(v5418)
  t394 = extract<31:24>(v5418)
  t395 = extract<23:16>(v5418)
  t396 = extract<15:8>(v5418)
  t397 = extract<63:56>(v5431)
  t398 = extract<55:48>(v5431)
  t399 = extract<47:40>(v5431)
  t400 = extract<39:32>(v5431)
  t401 = extract<31:24>(v5431)
  t402 = extract<23:16>(v5431)
  t403 = extract<15:8>(v5431)
  t404 = extract<63:56>(v5444)
  t405 = extract<55:48>(v5444)
  t406 = extract<47:40>(v5444)
  t407 = extract<39:32>(v5444)
  t408 = extract<31:24>(v5444)
  t409 = extract<23:16>(v5444)
  t410 = extract<15:8>(v5444)
  t411 = extract<63:56>(v5461)
  t412 = extract<55:48>(v5461)
  t413 = extract<47:40>(v5461)
  t414 = extract<39:32>(v5461)
  t415 = extract<31:24>(v5461)
  t416 = extract<23:16>(v5461)
  t417 = extract<15:8>(v5461)
  t418 = (v5485 - v5492)
  t419 = (extract<31:0>(v5523) & extract<31:0>(v5313))
  t420 = extract<63:56>(v5526)
  t421 = extract<55:48>(v5526)
  t422 = extract<47:40>(v5526)
  t423 = extract<39:32>(v5526)
  t424 = extract<31:24>(v5525)
  t425 = extract<23:16>(v5525)
  t426 = extract<15:8>(v5525)
  t427 = (extract<31:0>(v6358) & 0x1)
  t428 = extract<63:56>(v6401)
  t429 = extract<55:48>(v6401)
  t430 = extract<47:40>(v6401)
  t431 = extract<39:32>(v6401)
  t432 = extract<31:24>(v6400)
  t433 = extract<23:16>(v6400)
  t434 = extract<15:8>(v6400)
  t435 = extract<63:56>(v6430)
  t436 = extract<55:48>(v6430)
  t437 = extract<47:40>(v6430)
  t438 = extract<39:32>(v6430)
  t439 = extract<31:24>(v6430)
  t440 = extract<23:16>(v6430)
  t441 = extract<15:8>(v6430)
  t442 = (extract<31:0>(v6849) & 0x1)
  t443 = extract<63:56>(v6859)
  t444 = extract<55:48>(v6859)
  t445 = extract<47:40>(v6859)
  t446 = extract<39:32>(v6859)
  t447 = extract<31:24>(v6851)
  t448 = extract<23:16>(v6851)
  t449 = extract<15:8>(v6851)
  t450 = extract<63:56>(v7006)
  t451 = extract<55:48>(v7006)
  t452 = extract<47:40>(v7006)
  t453 = extract<39:32>(v7006)
  t454 = extract<31:24>(v7006)
  t455 = extract<23:16>(v7006)
  t456 = extract<15:8>(v7006)
  t457 = extract<63:56>(v7207)
  t458 = extract<55:48>(v7207)
  t459 = extract<47:40>(v7207)
  t460 = extract<39:32>(v7207)
  t461 = extract<31:24>(v7207)
  t462 = extract<23:16>(v7207)
  t463 = extract<15:8>(v7207)
  t464 = extract<63:56>(v7118)
  t465 = extract<55:48>(v7118)
  t466 = extract<47:40>(v7118)
  t467 = extract<39:32>(v7118)
  t468 = extract<31:24>(v7118)
  t469 = extract<23:16>(v7118)
  t470 = extract<15:8>(v7118)
  t471 = extract<63:56>(v7178)
  t472 = extract<55:48>(v7178)
  t473 = extract<47:40>(v7178)
  t474 = extract<39:32>(v7178)
  t475 = extract<31:24>(v7178)
  t476 = extract<23:16>(v7178)
  t477 = extract<15:8>(v7178)
  t478 = extract<63:56>(v7354)
  t479 = extract<55:48>(v7354)
  t480 = extract<47:40>(v7354)
  t481 = extract<39:32>(v7354)
  t482 = extract<31:24>(v7354)
  t483 = extract<23:16>(v7354)
  t484 = extract<15:8>(v7354)
  t485 = extract<63:56>(v7389)
  t486 = extract<55:48>(v7389)
  t487 = extract<47:40>(v7389)
  t488 = extract<39:32>(v7389)
  t489 = extract<31:24>(v7389)
  t490 = extract<23:16>(v7389)
  t491 = extract<15:8>(v7389)
  t492 = extract<63:56>(v7422)
  t493 = extract<55:48>(v7422)
  t494 = extract<47:40>(v7422)
  t495 = extract<39:32>(v7422)
  t496 = extract<31:24>(v7422)
  t497 = extract<23:16>(v7422)
  t498 = extract<15:8>(v7422)
  t499 = extract<63:56>(v7457)
  t500 = extract<55:48>(v7457)
  t501 = extract<47:40>(v7457)
  t502 = extract<39:32>(v7457)
  t503 = extract<31:24>(v7457)
  t504 = extract<23:16>(v7457)
  t505 = extract<15:8>(v7457)
  t506 = extract<63:56>(v7525)
  t507 = extract<55:48>(v7525)
  t508 = extract<47:40>(v7525)
  t509 = extract<39:32>(v7525)
  t510 = extract<31:24>(v7525)
  t511 = extract<23:16>(v7525)
  t512 = extract<15:8>(v7525)
  t513 = extract<63:56>(v7662)
  t514 = extract<55:48>(v7662)
  t515 = extract<47:40>(v7662)
  t516 = extract<39:32>(v7662)
  t517 = extract<31:24>(v7662)
  t518 = extract<23:16>(v7662)
  t519 = extract<15:8>(v7662)
  t520 = extract<63:56>(v7699)
  t521 = extract<55:48>(v7699)
  t522 = extract<47:40>(v7699)
  t523 = extract<39:32>(v7699)
  t524 = extract<31:24>(v7699)
  t525 = extract<23:16>(v7699)
  t526 = extract<15:8>(v7699)
  t527 = extract<63:56>(v7734)
  t528 = extract<55:48>(v7734)
  t529 = extract<47:40>(v7734)
  t530 = extract<39:32>(v7734)
  t531 = extract<31:24>(v7734)
  t532 = extract<23:16>(v7734)
  t533 = extract<15:8>(v7734)
  t534 = extract<63:56>(v7769)
  t535 = extract<55:48>(v7769)
  t536 = extract<47:40>(v7769)
  t537 = extract<39:32>(v7769)
  t538 = extract<31:24>(v7769)
  t539 = extract<23:16>(v7769)
  t540 = extract<15:8>(v7769)
  t541 = extract<63:56>(v7804)
  t542 = extract<55:48>(v7804)
  t543 = extract<47:40>(v7804)
  t544 = extract<39:32>(v7804)
  t545 = extract<31:24>(v7804)
  t546 = extract<23:16>(v7804)
  t547 = extract<15:8>(v7804)
  t548 = extract<63:56>(v7823)
  t549 = extract<55:48>(v7823)
  t550 = extract<47:40>(v7823)
  t551 = extract<39:32>(v7823)
  t552 = extract<31:24>(v7823)
  t553 = extract<23:16>(v7823)
  t554 = extract<15:8>(v7823)
  t555 = extract<63:56>(v7917)
  t556 = extract<55:48>(v7917)
  t557 = extract<47:40>(v7917)
  t558 = extract<39:32>(v7917)
  t559 = extract<31:24>(v7917)
  t560 = extract<23:16>(v7917)
  t561 = extract<15:8>(v7917)
  t562 = extract<63:56>(v8037)
  t563 = extract<55:48>(v8037)
  t564 = extract<47:40>(v8037)
  t565 = extract<39:32>(v8037)
  t566 = extract<31:24>(v8037)
  t567 = extract<23:16>(v8037)
  t568 = extract<15:8>(v8037)
  t569 = extract<7:0>(v8277)
  t570 = (0x2 * extract<7:0>(v8277))
  t571 = (0x3 * extract<7:0>(v8277))
  t572 = (0x4 * extract<7:0>(v8277))
  t573 = (0x5 * extract<7:0>(v8277))
  t574 = (0x6 * extract<7:0>(v8277))
  t575 = (0x7 * extract<7:0>(v8277))
  t576 = (0x8 * extract<7:0>(v8277))
  t577 = (0x9 * extract<7:0>(v8277))
  t578 = (0xa * extract<7:0>(v8277))
  t579 = (0xb * extract<7:0>(v8277))
  t580 = (0xc * extract<7:0>(v8277))
  t581 = (0xd * extract<7:0>(v8277))
  t582 = (0xe * extract<7:0>(v8277))
  t583 = (0xf * extract<7:0>(v8277))
  t584 = (0x10 * extract<7:0>(v8277))
  t585 = (0x11 * extract<7:0>(v8277))
  t586 = (0x12 * extract<7:0>(v8277))
  t587 = (0x13 * extract<7:0>(v8277))
  t588 = (0x14 * extract<7:0>(v8277))
  t589 = (0x15 * extract<7:0>(v8277))
  t590 = (0x16 * extract<7:0>(v8277))
  t591 = (0x17 * extract<7:0>(v8277))
  t592 = (0x18 * extract<7:0>(v8277))
  t593 = (0x19 * extract<7:0>(v8277))
  t594 = (0x1a * extract<7:0>(v8277))
  t595 = (0x1b * extract<7:0>(v8277))
  t596 = (0x1c * extract<7:0>(v8277))
  t597 = (0x1d * extract<7:0>(v8277))
  t598 = (0x1e * extract<7:0>(v8277))
  t599 = (0x1f * extract<7:0>(v8277))
  t600 = (0x20 * extract<7:0>(v8277))
  t601 = (0x21 * extract<7:0>(v8277))
  t602 = (0x22 * extract<7:0>(v8277))
  t603 = (0x23 * extract<7:0>(v8277))
  t604 = (0x24 * extract<7:0>(v8277))
  t605 = (0x25 * extract<7:0>(v8277))
  t606 = (0x26 * extract<7:0>(v8277))
  t607 = (0x27 * extract<7:0>(v8277))
  t608 = (0x28 * extract<7:0>(v8277))
  t609 = (0x29 * extract<7:0>(v8277))
  t610 = (0x2a * extract<7:0>(v8277))
  t611 = (0x2b * extract<7:0>(v8277))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140010374: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14122af65: mov rbp, rsp
    rbp = v2770;

    // 0x14122af6f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14122af77: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14122af9a: mov r9, rax
    r9 = v2807;

    // 0x14122afc8: mov rbx, rsi
    rbx = v2855;

    // 0x14122afd9: mov rcx, rdx
    rcx = v2792;

    // 0x14122afdc: mov rax, rdx
    rax = v2792;

    // 0x14122aff1: mov r11, rcx
    r11 = v2872;

    // 0x14122b00e: mov rsi, rdx
    rsi = v2882;

    // 0x14122b011: mov r15, rdx
    r15 = v2882;

    // 0x14122b036: mov rsi, rdx
    rsi = v2992;

    // 0x14122b040: mov rsi, r15
    rsi = v2928;

    // 0x14122b047: mov r15, rsi
    r15 = v3012;

    // 0x14122b086: imul r14, rbx
    r14 = v3100;

    // 0x14122b0b0: imul rax, rcx
    rax = v3160;

    // 0x14122b0c6: mov rsi, rdx
    rsi = v3189;

    // 0x14122b0dd: mov rdx, r10
    rdx = v2870;

    // 0x14122b10a: imul rcx, rsi
    rcx = v3271;

    // 0x14122b133: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14122b159: mov r11, rcx
    r11 = v3389;

    // 0x14122b15c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14122b169: mov r8, rdx
    r8 = v3399;

    // 0x14122b16c: mov r10, rdx
    r10 = v3399;

    // 0x14122b179: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14122b17e: mov r9, rdi
    r9 = v3425;

    // 0x14122b181: and r9, rcx
    r9 = t1;

    // 0x14122b184: mov r13, rdi
    r13 = v3425;

    // 0x14122b18e: shr r13, 0x1d
    r13 = t2;

    // 0x14122b192: and r13, rcx
    r13 = t3;

    // 0x14122b19c: shr rdi, 0x3a
    rdi = t4;

    // 0x14122b1a4: mov rdx, r8
    rdx = v3418;

    // 0x14122b1af: mov rsi, rdx
    rsi = v3494;

    // 0x14122b1b6: add rsi, r8
    rsi = v3490;

    // 0x14122b1bd: mov rax, r9
    rax = v3515;

    // 0x14122b1c4: add rax, rsi
    rax = v3507;

    // 0x14122b1c7: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14122b1d3: mov r15, rax
    r15 = v3528;

    // 0x14122b1d6: lea r14, [rax + rcx]
    r14 = v3536;

    // 0x14122b1dd: add rax, rax
    rax = v3553;

    // 0x14122b1e0: mov rbx, r14
    rbx = v3551;

    // 0x14122b1e3: sub r14, rax
    r14 = v3551;

    // 0x14122b1ea: imul r11, qword ptr [rbp - 0x28]
    r11 = v3397;

    // 0x14122b204: mov r13, rcx
    r13 = v3536;

    // 0x14122b207: and r13, r11
    r13 = t5;

    // 0x14122b21a: and rbx, r11
    rbx = t6;

    // 0x14122b21d: mov r12, rcx
    r12 = v3536;

    // 0x14122b220: shr r12, 0x27
    r12 = t7;

    // 0x14122b224: mov r11, r15
    r11 = v3628;

    // 0x14122b233: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3399;

    // 0x14122b26a: mov rax, qword ptr [rbp - 0x60]
    rax = v3536;

    // 0x14122b26e: shr rax, 0x26
    rax = t8;

    // 0x14122b27b: adc r11d, r12d
    r11 = t9;

    // 0x14122b27e: add r11d, ecx
    r11 = t9;

    // 0x14122b28b: and r14, rcx
    r14 = t10;

    // 0x14122b291: sbb r11d, r15d
    r11 = t9;

    // 0x14122b294: shl r11, 0x27
    r11 = t11;

    // 0x14122b298: or r11, r14
    r11 = t12;

    // 0x14122b2a2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3582;

    // 0x14122b2aa: sub r11, rcx
    r11 = t13;

    // 0x14122b2ad: mov rdx, rcx
    rdx = v3875;

    // 0x14122b2ba: add rcx, r11
    rcx = t14;

    // 0x14122b2ca: imul rcx, qword ptr [rbp - 0x68]
    rcx = v3895;

    // 0x14122b2cf: add rax, rcx
    rax = t15;

    // 0x14122b2ff: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x14122b306: mov rax, qword ptr [rax + 8]
    rax = v2048;

    // 0x14122b30a: add rax, rcx
    rax = t16;

    // 0x14122b314: mov r13, qword ptr [rbp - 0x98]
    r13 = v2882;

    // 0x14122b330: mov r12, qword ptr [rbp - 0x50]
    r12 = v2941;

    // 0x14122b338: mov rdx, rcx
    rdx = v4032;

    // 0x14122b34d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3012;

    // 0x14122b378: mov rcx, rdx
    rcx = v4110;

    // 0x14122b37b: mov r11, rdx
    r11 = v4110;

    // 0x14122b385: imul rcx, r8
    rcx = v4116;

    // 0x14122b3cc: mov rax, r11
    rax = v4114;

    // 0x14122b3d2: imul rax, r8
    rax = v4242;

    // 0x14122b403: mov rbx, r10
    rbx = v4085;

    // 0x14122b413: mov r15, r11
    r15 = v4114;

    // 0x14122b416: mov rax, r11
    rax = v4114;

    // 0x14122b41c: imul rax, r8
    rax = v4373;

    // 0x14122b43b: mov rdx, rcx
    rdx = v4422;

    // 0x14122b464: mov rax, r11
    rax = v4114;

    // 0x14122b46a: imul rax, r8
    rax = v4500;

    // 0x14122b486: mov rdx, rcx
    rdx = v4549;

    // 0x14122b4b2: mov rax, r11
    rax = v4114;

    // 0x14122b4b8: imul rax, r8
    rax = v4627;

    // 0x14122b4d7: mov rdx, rcx
    rdx = v4676;

    // 0x14122b503: mov rax, r15
    rax = v4369;

    // 0x14122b509: imul rax, r8
    rax = v4754;

    // 0x14122b528: mov rdx, rcx
    rdx = v4803;

    // 0x14122b55b: mov rax, r15
    rax = v4369;

    // 0x14122b561: imul rax, r8
    rax = v4883;

    // 0x14122b576: mov rax, r12
    rax = v4030;

    // 0x14122b5a4: imul r15, r8
    r15 = v5004;

    // 0x14122b5af: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x14122b5b6: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x14122b5c7: mov rdx, rcx
    rdx = v5029;

    // 0x14122b5ca: mov rbx, rcx
    rbx = v5029;

    // 0x14122b5cd: xor rdx, rax
    rdx = t17;

    // 0x14122b5d0: imul rdx, rax
    rdx = t18;

    // 0x14122b5d4: mov rcx, rdx
    rcx = v5044;

    // 0x14122b5d7: shr rcx, 0x3c
    rcx = t19;

    // 0x14122b5db: mov rsi, rdx
    rsi = v5044;

    // 0x14122b5de: shr rsi, 0x20
    rsi = t20;

    // 0x14122b5e2: shr rsi, cl
    rsi = t21;

    // 0x14122b5e5: xor rsi, rdx
    rsi = t22;

    // 0x14122b5f2: mov r11, rbx
    r11 = v5035;

    // 0x14122b5f5: xor r11, r8
    r11 = t23;

    // 0x14122b5f8: imul r11, r8
    r11 = t24;

    // 0x14122b5fc: mov rcx, r11
    rcx = v5091;

    // 0x14122b5ff: shr rcx, 0x3c
    rcx = t25;

    // 0x14122b603: mov rdx, r11
    rdx = v5091;

    // 0x14122b606: shr rdx, 0x20
    rdx = t26;

    // 0x14122b60a: shr rdx, cl
    rdx = t27;

    // 0x14122b60d: imul rsi, rax
    rsi = t28;

    // 0x14122b611: xor rdx, r11
    rdx = t29;

    // 0x14122b614: imul rdx, r8
    rdx = t30;

    // 0x14122b618: xor rsi, rdx
    rsi = t31;

    // 0x14122b625: mov r11, rbx
    r11 = v5035;

    // 0x14122b628: mov r15, rbx
    r15 = v5035;

    // 0x14122b62b: xor r11, r8
    r11 = t32;

    // 0x14122b62e: imul r11, r8
    r11 = t33;

    // 0x14122b632: mov rcx, r11
    rcx = v5155;

    // 0x14122b635: shr rcx, 0x3c
    rcx = t34;

    // 0x14122b639: mov rbx, r11
    rbx = v5155;

    // 0x14122b63c: shr rbx, 0x20
    rbx = t35;

    // 0x14122b640: shr rbx, cl
    rbx = t36;

    // 0x14122b64d: add rax, rsi
    rax = t37;

    // 0x14122b650: xor rbx, r11
    rbx = t38;

    // 0x14122b653: imul rbx, r8
    rbx = t39;

    // 0x14122b657: xor rbx, rdx
    rbx = t40;

    // 0x14122b664: xor rsi, rbx
    rsi = t41;

    // 0x14122b671: mov r11, r15
    r11 = v5146;

    // 0x14122b678: xor r11, r8
    r11 = t42;

    // 0x14122b67b: imul r11, r8
    r11 = t43;

    // 0x14122b67f: mov rcx, r11
    rcx = v5243;

    // 0x14122b682: shr rcx, 0x3c
    rcx = t44;

    // 0x14122b686: mov rbx, r11
    rbx = v5243;

    // 0x14122b689: shr rbx, 0x20
    rbx = t45;

    // 0x14122b68d: shr rbx, cl
    rbx = t46;

    // 0x14122b690: xor rbx, r11
    rbx = t47;

    // 0x14122b693: imul rbx, r8
    rbx = t48;

    // 0x14122b697: xor rbx, rdx
    rbx = t49;

    // 0x14122b6a4: xor rcx, rbx
    rcx = t50;

    // 0x14122b6aa: or rcx, rsi
    rcx = t51;

    // 0x14122b6ad: sete r8b
    r8 = t52;

    // 0x14122b6bb: xor r15, rbx
    r15 = t53;

    // 0x14122b6be: imul r15, rbx
    r15 = t54;

    // 0x14122b6c2: mov rcx, r15
    rcx = v5324;

    // 0x14122b6c5: shr rcx, 0x3c
    rcx = t55;

    // 0x14122b6c9: mov r12, r15
    r12 = v5324;

    // 0x14122b6cc: shr r12, 0x20
    r12 = t56;

    // 0x14122b6d0: shr r12, cl
    r12 = t57;

    // 0x14122b6d3: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x14122b6da: mov rsi, qword ptr [r14 + 0x30]
    rsi = v2050;

    // 0x14122b6ed: mov rsi, qword ptr [r14 + 0x88]
    rsi = v2058;

    // 0x14122b6f8: mov rsi, qword ptr [r14 + 0xf8]
    rsi = v2053;

    // 0x14122b706: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2057;

    // 0x14122b714: mov rsi, qword ptr [r14 + 0x150]
    rsi = v2403;

    // 0x14122b722: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x14122b73a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3299;

    // 0x14122b73e: mov r11, qword ptr [rbp - 0x20]
    r11 = v3917;

    // 0x14122b746: xor r12, r15
    r12 = t58;

    // 0x14122b749: imul r12, rbx
    r12 = t59;

    // 0x14122b74d: xor r12, rdx
    r12 = t60;

    // 0x14122b75d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4126;

    // 0x14122b76c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4250;

    // 0x14122b779: sete cl
    rcx = t61;

    // 0x14122b77c: and ecx, r8d
    rcx = t62;

    // 0x14122b77f: mov r11, rcx
    r11 = v5526;

    // 0x14122b790: mov rdx, rsi
    rdx = v5519;

    // 0x14122b793: xor rdx, r8
    rdx = v5546;

    // 0x14122b79a: mov rcx, rdx
    rcx = v5557;

    // 0x14122b7a1: mov rdi, rdx
    rdi = v5557;

    // 0x14122b7b8: mov rbx, rsi
    rbx = v5519;

    // 0x14122b7bb: xor rbx, r9
    rbx = v5593;

    // 0x14122b7c2: mov rcx, rbx
    rcx = v5604;

    // 0x14122b7c9: mov rdx, rbx
    rdx = v5604;

    // 0x14122b7eb: mov r9, rsi
    r9 = v5519;

    // 0x14122b7ee: mov r14, rsi
    r14 = v5519;

    // 0x14122b7f1: xor r9, r8
    r9 = v5655;

    // 0x14122b7f8: mov rcx, r9
    rcx = v5668;

    // 0x14122b7ff: mov rbx, r9
    rbx = v5668;

    // 0x14122b816: mov rdi, rcx
    rdi = v5699;

    // 0x14122b83e: imul rax, r11
    rax = t63;

    // 0x14122b842: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x14122b848: mov r11, qword ptr [rbp - 0x28]
    r11 = v2855;

    // 0x14122b85d: sub r9, rax
    r9 = t64;

    // 0x14122b860: imul r9, rcx
    r9 = v5787;

    // 0x14122b864: mov rcx, rdi
    rcx = v5706;

    // 0x14122b877: mov r8, r14
    r8 = v5659;

    // 0x14122b87a: mov r15, r14
    r15 = v5659;

    // 0x14122b884: xor r8, rdi
    r8 = v5810;

    // 0x14122b88b: mov rcx, r8
    rcx = v5834;

    // 0x14122b892: mov r14, r8
    r14 = v5834;

    // 0x14122b8a3: mov rcx, r11
    rcx = v5765;

    // 0x14122b8cd: mov rbx, rdi
    rbx = v5916;

    // 0x14122b8de: mov r8, r15
    r8 = v5814;

    // 0x14122b8e1: xor r8, rdi
    r8 = v5936;

    // 0x14122b8e8: mov rcx, r8
    rcx = v5947;

    // 0x14122b8ef: mov r11, r8
    r11 = v5947;

    // 0x14122b907: add r9, rax
    r9 = t65;

    // 0x14122b90a: mov rax, r11
    rax = v5987;

    // 0x14122b90d: sub rax, r9
    rax = t66;

    // 0x14122b91a: add r13, rax
    r13 = t67;

    // 0x14122b92b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5366;

    // 0x14122b92f: mov r8, r11
    r8 = v6039;

    // 0x14122b932: xor r8, rax
    r8 = t68;

    // 0x14122b935: imul r8, rax
    r8 = t69;

    // 0x14122b939: mov rcx, r8
    rcx = v6050;

    // 0x14122b93c: shr rcx, 0x3c
    rcx = t70;

    // 0x14122b940: mov rdi, r8
    rdi = v6050;

    // 0x14122b943: shr rdi, 0x20
    rdi = t71;

    // 0x14122b947: shr rdi, cl
    rdi = t72;

    // 0x14122b94a: add r13, r9
    r13 = v6005;

    // 0x14122b94d: xor rdi, r8
    rdi = t73;

    // 0x14122b950: imul rdi, rax
    rdi = t74;

    // 0x14122b95e: mov r8, r11
    r8 = v6039;

    // 0x14122b961: xor r8, rax
    r8 = t75;

    // 0x14122b964: imul r8, rax
    r8 = t76;

    // 0x14122b968: mov rcx, r8
    rcx = v6109;

    // 0x14122b96b: shr rcx, 0x3c
    rcx = t77;

    // 0x14122b96f: mov r9, r8
    r9 = v6109;

    // 0x14122b972: shr r9, 0x20
    r9 = t78;

    // 0x14122b976: shr r9, cl
    r9 = t79;

    // 0x14122b979: xor r9, r8
    r9 = t80;

    // 0x14122b97c: imul r9, rax
    r9 = t81;

    // 0x14122b980: xor r9, rdi
    r9 = t82;

    // 0x14122b98d: xor rax, r9
    rax = t83;

    // 0x14122b99a: mov rbx, r11
    rbx = v6039;

    // 0x14122b99d: xor rbx, r9
    rbx = t84;

    // 0x14122b9a0: imul rbx, r9
    rbx = t85;

    // 0x14122b9a4: mov rcx, rbx
    rcx = v6176;

    // 0x14122b9a7: shr rcx, 0x3c
    rcx = t86;

    // 0x14122b9ab: mov r8, rbx
    r8 = v6176;

    // 0x14122b9ae: shr r8, 0x20
    r8 = t87;

    // 0x14122b9b2: shr r8, cl
    r8 = t88;

    // 0x14122b9b5: xor r8, rbx
    r8 = t89;

    // 0x14122b9b8: imul r8, r9
    r8 = t90;

    // 0x14122b9bc: xor r8, rdi
    r8 = t91;

    // 0x14122b9c9: mov rbx, r11
    rbx = v6039;

    // 0x14122b9cc: xor rbx, r9
    rbx = t92;

    // 0x14122b9cf: imul rbx, r9
    rbx = t93;

    // 0x14122b9d3: mov rcx, rbx
    rcx = v6234;

    // 0x14122b9d6: shr rcx, 0x3c
    rcx = t94;

    // 0x14122b9da: mov r14, rbx
    r14 = v6234;

    // 0x14122b9dd: shr r14, 0x20
    r14 = t95;

    // 0x14122b9e1: shr r14, cl
    r14 = t96;

    // 0x14122b9ee: xor rcx, r8
    rcx = t97;

    // 0x14122b9f1: or rcx, rax
    rcx = t98;

    // 0x14122b9f4: xor r14, rbx
    r14 = t99;

    // 0x14122b9f7: imul r14, r9
    r14 = t100;

    // 0x14122b9fb: xor r14, rdi
    r14 = t101;

    // 0x14122ba08: xor rax, r14
    rax = t102;

    // 0x14122ba0d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3129;

    // 0x14122ba1e: sub r14, r13
    r14 = t103;

    // 0x14122ba28: imul r14, rdx
    r14 = v6319;

    // 0x14122ba2f: or rax, rcx
    rax = t104;

    // 0x14122ba32: sete r10b
    r10 = t105;

    // 0x14122ba40: mov r9, r11
    r9 = v6039;

    // 0x14122ba43: xor r9, rax
    r9 = t106;

    // 0x14122ba46: imul r9, rax
    r9 = t107;

    // 0x14122ba4a: mov rcx, r9
    rcx = v6371;

    // 0x14122ba4d: shr rcx, 0x3c
    rcx = t108;

    // 0x14122ba51: mov r8, r9
    r8 = v6371;

    // 0x14122ba54: shr r8, 0x20
    r8 = t109;

    // 0x14122ba58: shr r8, cl
    r8 = t110;

    // 0x14122ba5b: and r10d, esi
    r10 = t111;

    // 0x14122ba62: xor r8, r9
    r8 = t112;

    // 0x14122ba65: imul r8, rax
    r8 = t113;

    // 0x14122ba69: xor r8, rdi
    r8 = t114;

    // 0x14122ba73: mov rax, r8
    rax = v6430;

    // 0x14122ba76: sub rax, r13
    rax = t115;

    // 0x14122ba79: sub rax, r14
    rax = t116;

    // 0x14122ba86: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5392;

    // 0x14122ba8a: mov r15, rdi
    r15 = v6468;

    // 0x14122ba8d: xor r15, rbx
    r15 = t117;

    // 0x14122ba90: imul r15, rbx
    r15 = t118;

    // 0x14122ba94: mov rcx, r15
    rcx = v6479;

    // 0x14122ba97: shr rcx, 0x3c
    rcx = t119;

    // 0x14122ba9b: mov r9, r15
    r9 = v6479;

    // 0x14122ba9e: shr r9, 0x20
    r9 = t120;

    // 0x14122baa2: shr r9, cl
    r9 = t121;

    // 0x14122baaf: add rdx, rax
    rdx = t122;

    // 0x14122bab2: xor r9, r15
    r9 = t123;

    // 0x14122bab5: imul r9, rbx
    r9 = t124;

    // 0x14122bac3: mov rbx, rdi
    rbx = v6468;

    // 0x14122bac6: xor rbx, rax
    rbx = t125;

    // 0x14122bac9: imul rbx, rax
    rbx = t126;

    // 0x14122bacd: mov rcx, rbx
    rcx = v6540;

    // 0x14122bad0: shr rcx, 0x3c
    rcx = t127;

    // 0x14122bad4: mov r15, rbx
    r15 = v6540;

    // 0x14122bad7: shr r15, 0x20
    r15 = t128;

    // 0x14122badb: shr r15, cl
    r15 = t129;

    // 0x14122bade: xor r15, rbx
    r15 = t130;

    // 0x14122bae1: imul r15, rax
    r15 = t131;

    // 0x14122bae5: xor r15, r9
    r15 = t132;

    // 0x14122baf2: xor rax, r15
    rax = t133;

    // 0x14122baff: mov r12, rdi
    r12 = v6468;

    // 0x14122bb02: xor r12, r15
    r12 = t134;

    // 0x14122bb05: imul r12, r15
    r12 = t135;

    // 0x14122bb09: mov rcx, r12
    rcx = v6607;

    // 0x14122bb0c: shr rcx, 0x3c
    rcx = t136;

    // 0x14122bb10: mov rbx, r12
    rbx = v6607;

    // 0x14122bb13: shr rbx, 0x20
    rbx = t137;

    // 0x14122bb17: shr rbx, cl
    rbx = t138;

    // 0x14122bb1a: xor rbx, r12
    rbx = t139;

    // 0x14122bb1d: imul rbx, r15
    rbx = t140;

    // 0x14122bb21: xor rbx, r9
    rbx = t141;

    // 0x14122bb2e: mov r11, rdi
    r11 = v6468;

    // 0x14122bb31: xor r11, r15
    r11 = t142;

    // 0x14122bb34: imul r11, r15
    r11 = t143;

    // 0x14122bb38: mov rcx, r11
    rcx = v6665;

    // 0x14122bb3b: shr rcx, 0x3c
    rcx = t144;

    // 0x14122bb3f: mov r12, r11
    r12 = v6665;

    // 0x14122bb42: shr r12, 0x20
    r12 = t145;

    // 0x14122bb46: shr r12, cl
    r12 = t146;

    // 0x14122bb53: xor rcx, rbx
    rcx = t147;

    // 0x14122bb56: or rcx, rax
    rcx = t148;

    // 0x14122bb59: xor r12, r11
    r12 = t149;

    // 0x14122bb5c: imul r12, r15
    r12 = t150;

    // 0x14122bb60: xor r12, r9
    r12 = t151;

    // 0x14122bb6d: xor r11, r12
    r11 = t152;

    // 0x14122bb70: imul rdx, r10
    rdx = t153;

    // 0x14122bb74: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3189;

    // 0x14122bb7d: lea rax, [r14 + rdx]
    rax = t154;

    // 0x14122bb81: add rax, r13
    rax = t155;

    // 0x14122bb8e: sub r12, rax
    r12 = t156;

    // 0x14122bb95: imul r12, r15
    r12 = v6764;

    // 0x14122bba0: or r11, rcx
    r11 = t157;

    // 0x14122bba3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4351;

    // 0x14122bbaa: mov r11, qword ptr [rbp - 0x88]
    r11 = v4381;

    // 0x14122bbbc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4480;

    // 0x14122bbc0: mov r11, qword ptr [rbp - 0x78]
    r11 = v4508;

    // 0x14122bbcc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4635;

    // 0x14122bbd3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4607;

    // 0x14122bbe7: sete cl
    rcx = t158;

    // 0x14122bbea: and ecx, esi
    rcx = t159;

    // 0x14122bbec: mov rsi, rcx
    rsi = v6852;

    // 0x14122bbf9: mov r10, rdi
    r10 = v6468;

    // 0x14122bbfc: xor r10, r11
    r10 = t160;

    // 0x14122bbff: imul r10, r11
    r10 = t161;

    // 0x14122bc03: mov rcx, r10
    rcx = v6872;

    // 0x14122bc06: shr rcx, 0x3c
    rcx = t162;

    // 0x14122bc0a: mov r8, r10
    r8 = v6872;

    // 0x14122bc0d: shr r8, 0x20
    r8 = t163;

    // 0x14122bc11: shr r8, cl
    r8 = t164;

    // 0x14122bc14: xor r8, r10
    r8 = t165;

    // 0x14122bc17: imul r8, r11
    r8 = t166;

    // 0x14122bc1b: xor r8, r9
    r8 = t167;

    // 0x14122bc1e: mov rcx, r8
    rcx = v6912;

    // 0x14122bc21: sub rcx, r13
    rcx = t168;

    // 0x14122bc24: sub rcx, r14
    rcx = t169;

    // 0x14122bc27: sub rcx, rdx
    rcx = t170;

    // 0x14122bc2a: sub rcx, r12
    rcx = t171;

    // 0x14122bc37: add rdx, rcx
    rdx = t172;

    // 0x14122bc3a: add rax, qword ptr [rbp - 0x38]
    rax = t173;

    // 0x14122bc3e: add rax, r12
    rax = t174;

    // 0x14122bc4b: add rbx, rax
    rbx = t175;

    // 0x14122bc4e: mov r14, rsi
    r14 = v6859;

    // 0x14122bc58: imul rdx, rsi
    rdx = t176;

    // 0x14122bc5c: add rbx, rdx
    rbx = t177;

    // 0x14122bc63: mov r11, qword ptr [rbp - 0x18]
    r11 = v6327;

    // 0x14122bc67: mov rsi, r11
    rsi = v7025;

    // 0x14122bc6e: mov rcx, rsi
    rcx = v7029;

    // 0x14122bc71: mov r10, qword ptr [rbp - 0x20]
    r10 = v5526;

    // 0x14122bc75: or rcx, r10
    rcx = t178;

    // 0x14122bc78: mov r12, qword ptr [rbp - 0x40]
    r12 = v6401;

    // 0x14122bc7c: or rcx, r12
    rcx = t179;

    // 0x14122bc7f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5916;

    // 0x14122bc83: or rcx, r9
    rcx = v7049;

    // 0x14122bc86: imul rcx, qword ptr [rbp - 0x158]
    rcx = t180;

    // 0x14122bc8e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3958;

    // 0x14122bc95: add rdx, rdi
    rdx = t181;

    // 0x14122bc98: sub rdx, rcx
    rdx = t182;

    // 0x14122bc9b: mov rdi, rdx
    rdi = v7079;

    // 0x14122bc9e: add rcx, qword ptr [rbp - 0xa0]
    rcx = t183;

    // 0x14122bcaf: add rdx, rcx
    rdx = t184;

    // 0x14122bcb2: or r14, r15
    r14 = t185;

    // 0x14122bcb5: imul rdi, r14
    rdi = t186;

    // 0x14122bcb9: add rdx, rdi
    rdx = t187;

    // 0x14122bcbc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3536;

    // 0x14122bcc0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5366;

    // 0x14122bcc4: sub rdi, rcx
    rdi = t188;

    // 0x14122bcc7: or rsi, r12
    rsi = t189;

    // 0x14122bcca: or rsi, r14
    rsi = t190;

    // 0x14122bccd: or rsi, r10
    rsi = t191;

    // 0x14122bcd0: or rsi, r9
    rsi = v7152;

    // 0x14122bcd3: imul rdi, rsi
    rdi = t192;

    // 0x14122bcd7: add rdi, rcx
    rdi = t193;

    // 0x14122bcda: mov r15, rdi
    r15 = v7170;

    // 0x14122bcdd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5892;

    // 0x14122bceb: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x14122bcf5: mov rax, qword ptr [rbp - 0xf0]
    rax = v5379;

    // 0x14122bcfc: mov r13, qword ptr [rbp - 0x78]
    r13 = v6834;

    // 0x14122bd00: sub rax, r13
    rax = v7195;

    // 0x14122bd03: or r11, r12
    r11 = t194;

    // 0x14122bd0d: mov rdi, r14
    rdi = v7107;

    // 0x14122bd10: or rdi, r11
    rdi = t195;

    // 0x14122bd13: mov r11b, byte ptr [rbp - 1]
    r11 = t196;

    // 0x14122bd21: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4734;

    // 0x14122bd28: mov r9, qword ptr [rbp - 0x128]
    r9 = v4762;

    // 0x14122bd37: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4861;

    // 0x14122bd3e: mov r9, qword ptr [rbp - 0x118]
    r9 = v4891;

    // 0x14122bd49: mov r9, qword ptr [rbp - 0x110]
    r9 = v4986;

    // 0x14122bd50: mov r12, qword ptr [rbp - 0x108]
    r12 = v5012;

    // 0x14122bd5f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x14122bd71: setne dl
    rdx = t197;

    // 0x14122bd74: or dl, r11b
    rdx = t197;

    // 0x14122bd77: and dl, r10b
    rdx = t198;

    // 0x14122bd7d: or rdx, rdi
    rdx = v7227;

    // 0x14122bd80: imul rax, rdx
    rax = t199;

    // 0x14122bd84: add rax, r13
    rax = v7350;

    // 0x14122bd8b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3425;

    // 0x14122bd92: mov rax, qword ptr [rbp - 0x30]
    rax = v5146;

    // 0x14122bd96: sub rax, r10
    rax = t200;

    // 0x14122bd99: imul rax, rsi
    rax = t201;

    // 0x14122bd9d: add rax, r10
    rax = t202;

    // 0x14122bda4: mov rax, r10
    rax = v7373;

    // 0x14122bda7: sub rax, rcx
    rax = v7408;

    // 0x14122bdaa: imul rax, rdx
    rax = t203;

    // 0x14122bdae: add rax, rcx
    rax = v7418;

    // 0x14122bdb5: mov rax, qword ptr [rbp - 0x50]
    rax = v5392;

    // 0x14122bdb9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6817;

    // 0x14122bdbd: sub rax, rcx
    rax = v7441;

    // 0x14122bdc0: imul rax, rdx
    rax = t204;

    // 0x14122bdc4: add rax, rcx
    rax = v7453;

    // 0x14122bdce: mov r11, qword ptr [rbp - 0x58]
    r11 = v5767;

    // 0x14122bdd2: or r11, qword ptr [rbp - 0x28]
    r11 = v7476;

    // 0x14122bdd6: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2872;

    // 0x14122bddd: imul rcx, r11
    rcx = v7485;

    // 0x14122bdef: mov r10, rcx
    r10 = v7487;

    // 0x14122be0e: imul rcx, rdi
    rcx = t205;

    // 0x14122be12: add rcx, rax
    rcx = t206;

    // 0x14122be26: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3399;

    // 0x14122be3b: mov r13, qword ptr [rbp - 0x20]
    r13 = v5526;

    // 0x14122be3f: imul rcx, r13
    rcx = t207;

    // 0x14122be4d: add rbx, rcx
    rbx = t208;

    // 0x14122be50: imul rbx, r11
    rbx = v7562;

    // 0x14122be54: mov r10, r11
    r10 = v7478;

    // 0x14122be69: add r11, rdi
    r11 = v7548;

    // 0x14122be90: add r12, qword ptr [rbp - 0x168]
    r12 = v3855;

    // 0x14122be97: add r15, rdi
    r15 = v7596;

    // 0x14122be9a: add r12, rdi
    r12 = v7612;

    // 0x14122be9d: mov rax, qword ptr [rbp - 0xa0]
    rax = v7207;

    // 0x14122bea8: add r11, r15
    r11 = v7638;

    // 0x14122beab: sub r12, r15
    r12 = v7628;

    // 0x14122beae: imul r12, r14
    r12 = t209;

    // 0x14122beb2: add r12, r11
    r12 = v7658;

    // 0x14122beb5: mov rdi, r9
    rdi = v7290;

    // 0x14122bebf: mov r9, qword ptr [rbp - 0x140]
    r9 = v5405;

    // 0x14122bec6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7254;

    // 0x14122beca: sub r9, rsi
    r9 = v7683;

    // 0x14122becd: imul r9, rdx
    r9 = t210;

    // 0x14122bed1: add r9, rsi
    r9 = v7695;

    // 0x14122bedb: mov r9, qword ptr [rbp - 0x148]
    r9 = v5418;

    // 0x14122bee2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5659;

    // 0x14122bee9: sub r9, r10
    r9 = v7718;

    // 0x14122beec: imul r9, rdx
    r9 = t211;

    // 0x14122bef0: add r9, r10
    r9 = v7730;

    // 0x14122befa: mov r9, qword ptr [rbp - 0x150]
    r9 = v5431;

    // 0x14122bf01: mov r10, qword ptr [rbp - 0x138]
    r10 = v5504;

    // 0x14122bf08: sub r9, r10
    r9 = v7753;

    // 0x14122bf0b: imul r9, rdx
    r9 = t212;

    // 0x14122bf0f: add r9, r10
    r9 = v7765;

    // 0x14122bf19: mov r9, qword ptr [rbp - 0x98]
    r9 = v5444;

    // 0x14122bf20: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6800;

    // 0x14122bf27: sub r9, rsi
    r9 = v7788;

    // 0x14122bf2a: imul r9, rdx
    r9 = t213;

    // 0x14122bf2e: add r9, rsi
    r9 = v7800;

    // 0x14122bf38: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7389;

    // 0x14122bf43: mov r12, rdi
    r12 = v7670;

    // 0x14122bf50: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x14122bf57: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7277;

    // 0x14122bf5b: sub rdx, rsi
    rdx = v7842;

    // 0x14122bf6b: imul rdi, rax
    rdi = t214;

    // 0x14122bf6f: mov r11, qword ptr [rbp - 0x38]
    r11 = v5353;

    // 0x14122bf73: add r8, r11
    r8 = t215;

    // 0x14122bf76: sub r8, rsi
    r8 = v7875;

    // 0x14122bf79: lea rdx, [rdi + rsi]
    rdx = v7869;

    // 0x14122bf7d: sub r8, rdi
    r8 = t216;

    // 0x14122bf8a: add rdi, r8
    rdi = t217;

    // 0x14122bf8d: mov r14, qword ptr [rbp - 0x88]
    r14 = v6859;

    // 0x14122bf94: imul rdi, r14
    rdi = t218;

    // 0x14122bf98: add rdi, rdx
    rdi = t219;

    // 0x14122bfb0: mov r10, qword ptr [rbp - 0x188]
    r10 = v3347;

    // 0x14122bfb7: mov rdi, r11
    rdi = v7873;

    // 0x14122bfda: imul r9, qword ptr [rbp - 0x18]
    r9 = v7977;

    // 0x14122bfdf: add rdi, qword ptr [rbp - 0xe8]
    rdi = t220;

    // 0x14122bfe6: sub rdi, r9
    rdi = t221;

    // 0x14122bff3: add r8, rdi
    r8 = t222;

    // 0x14122bff6: imul r8, qword ptr [rbp - 0x40]
    r8 = t223;

    // 0x14122c00b: add rdx, r8
    rdx = t224;

    // 0x14122c029: add rsi, rdx
    rsi = v7959;

    // 0x14122c03e: imul rdx, r13
    rdx = t225;

    // 0x14122c042: sub rcx, rbx
    rcx = t226;

    // 0x14122c04f: add rsi, rcx
    rsi = t227;

    // 0x14122c052: imul rsi, rax
    rsi = t228;

    // 0x14122c056: sub rcx, rsi
    rcx = t229;

    // 0x14122c063: add rdi, rcx
    rdi = t230;

    // 0x14122c066: imul rdi, qword ptr [rbp - 0xc8]
    rdi = v8127;

    // 0x14122c06e: sub rcx, rdi
    rcx = t231;

    // 0x14122c07b: add r8, rcx
    r8 = t232;

    // 0x14122c07e: imul r8, r14
    r8 = t233;

    // 0x14122c082: add rdx, r10
    rdx = t234;

    // 0x14122c085: add rdx, rbx
    rdx = t235;

    // 0x14122c088: add rdx, rsi
    rdx = t236;

    // 0x14122c08b: add rdx, rdi
    rdx = t237;

    // 0x14122c08e: add rdx, r8
    rdx = t238;

    // 0x14122c09b: add rax, rdx
    rax = t239;

    // 0x14122c09e: add rax, qword ptr [rbp - 0x68]
    rax = t240;

    // 0x14122c0a9: pop rbp
    rbp = v2057;

    // 0x1404374cb: mov rsp, r12
    rsp = v7836;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7118;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7178;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7354;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7422;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7457;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7662;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7699;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7734;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7769;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7804;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7823;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404374db: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x14047f256: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140010385: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140010396: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14122af64: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14122af9d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x49;
    *(uint8_t*)0x7fff001fecc5 = 0xce;
    *(uint8_t*)0x7fff001fecc4 = 0x9f;
    *(uint8_t*)0x7fff001fecc3 = 0x9a;
    *(uint8_t*)0x7fff001fecc2 = 0xb9;
    *(uint8_t*)0x7fff001fecc1 = 0xd0;
    *(uint64_t*)0x7fff001fecc0 = v2807;

    // 0x14122afae: cmp r8, rax
    *(bytes<0>*)<sym> = 0x570cb05e7a7b2e53;

    // 0x14122afb1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14122afc1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x570cb05e7a7b2e54;

    // 0x14122afcb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2855;

    // 0x14122aff4: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v2872;

    // 0x14122b008: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0xa69b000;

    // 0x14122b014: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2882;

    // 0x14122b021: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2941;

    // 0x14122b027: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x117bc394;

    // 0x14122b02c: cmp r14d, 0x40
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b04a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x14122b04e: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b096: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2bcd74956391a86a;

    // 0x14122b09c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3129;

    // 0x14122b0c0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x27402bdc1e571be;

    // 0x14122b0c9: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3189;

    // 0x14122b0e7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xb6;
    *(uint8_t*)0x7fff001fecb5 = 0xb1;
    *(uint8_t*)0x7fff001fecb4 = 0x5f;
    *(uint8_t*)0x7fff001fecb3 = 0x65;
    *(uint8_t*)0x7fff001fecb2 = 0x66;
    *(uint8_t*)0x7fff001fecb1 = 0x20;
    *(uint64_t*)0x7fff001fecb0 = v3230;

    // 0x14122b111: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3299;

    // 0x14122b11f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xe3;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0x61;
    *(uint8_t*)0x7fff001fedec = 0x99;
    *(uint8_t*)0x7fff001fedeb = 0xd8;
    *(uint8_t*)0x7fff001fedea = 0x45;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14122b13b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3347;

    // 0x14122b145: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3360;

    // 0x14122b16f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3399;

    // 0x14122b187: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t325;
    *(uint8_t*)0x7fff001fed86 = t326;
    *(uint8_t*)0x7fff001fed85 = t327;
    *(uint8_t*)0x7fff001fed84 = t328;
    *(uint8_t*)0x7fff001fed83 = t329;
    *(uint8_t*)0x7fff001fed82 = t330;
    *(uint8_t*)0x7fff001fed81 = t331;
    *(uint64_t*)0x7fff001fed80 = v3425;

    // 0x14122b1cf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v3536;

    // 0x14122b1ef: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3582;

    // 0x14122b1fd: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14122b247: cmp r8, rsi
    *(bytes<0>*)<sym> = v3490;

    // 0x14122b258: cmp r15, rsi
    *(bytes<0>*)<sym> = v3628;

    // 0x14122b278: cmp rbx, r13
    *(bytes<0>*)<sym> = t339;

    // 0x14122b27b: adc r11d, r12d
    *(bytes<0>*)<sym> = t340;

    // 0x14122b28e: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b29b: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t341;
    *(uint8_t*)0x7fff001fecce = t342;
    *(uint8_t*)0x7fff001feccd = t343;
    *(uint8_t*)0x7fff001feccc = t344;
    *(uint8_t*)0x7fff001feccb = t345;
    *(uint8_t*)0x7fff001fecca = t346;
    *(uint8_t*)0x7fff001fecc9 = t347;
    *(uint64_t*)0x7fff001fecc8 = v3855;

    // 0x14122b2d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t348;
    *(uint8_t*)0x7fff001fee16 = t349;
    *(uint8_t*)0x7fff001fee15 = t350;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint64_t*)0x7fff001fee10 = v3917;

    // 0x14122b2e4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3938;

    // 0x14122b2f8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xab;
    *(uint8_t*)0x7fff001fecd6 = 0x72;
    *(uint8_t*)0x7fff001fecd5 = 0x13;
    *(uint8_t*)0x7fff001fecd4 = 0x72;
    *(uint8_t*)0x7fff001fecd3 = 0xc4;
    *(uint8_t*)0x7fff001fecd2 = 0x2e;
    *(uint8_t*)0x7fff001fecd1 = 0x22;
    *(uint64_t*)0x7fff001fecd0 = v3958;

    // 0x14122b30d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t355;
    *(uint8_t*)0x7fff001fecde = t356;
    *(uint8_t*)0x7fff001fecdd = t357;
    *(uint8_t*)0x7fff001fecdc = t358;
    *(uint8_t*)0x7fff001fecdb = t359;
    *(uint8_t*)0x7fff001fecda = t360;
    *(uint8_t*)0x7fff001fecd9 = t361;
    *(uint64_t*)0x7fff001fecd8 = v3981;

    // 0x14122b329: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b342: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b389: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4126;

    // 0x14122b39c: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x50;

    // 0x14122b3b9: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b3d6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4250;

    // 0x14122b3e1: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x58;

    // 0x14122b3f6: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b40c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4351;

    // 0x14122b420: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4381;

    // 0x14122b430: cmp r10d, 0x60
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b445: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b460: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4480;

    // 0x14122b46e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4508;

    // 0x14122b47b: cmp r10d, 0x68
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b490: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b4ab: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x3e;
    *(uint8_t*)0x7fff001fed76 = 0x2f;
    *(uint8_t*)0x7fff001fed75 = 0x78;
    *(uint8_t*)0x7fff001fed74 = 0x72;
    *(uint8_t*)0x7fff001fed73 = 0x8a;
    *(uint8_t*)0x7fff001fed72 = 0x69;
    *(uint8_t*)0x7fff001fed71 = 0xb0;
    *(uint64_t*)0x7fff001fed70 = v4607;

    // 0x14122b4bc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xc1;
    *(uint8_t*)0x7fff001fed36 = 0xd1;
    *(uint8_t*)0x7fff001fed35 = 0x7;
    *(uint8_t*)0x7fff001fed34 = 0x8c;
    *(uint8_t*)0x7fff001fed33 = 0x75;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0x3c;
    *(uint64_t*)0x7fff001fed30 = v4635;

    // 0x14122b4cc: cmp r11d, 0x70
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b4e1: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b4fc: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x3e;
    *(uint8_t*)0x7fff001fed06 = 0x2f;
    *(uint8_t*)0x7fff001fed05 = 0x78;
    *(uint8_t*)0x7fff001fed04 = 0x72;
    *(uint8_t*)0x7fff001fed03 = 0x8a;
    *(uint8_t*)0x7fff001fed02 = 0x69;
    *(uint8_t*)0x7fff001fed01 = 0xb0;
    *(uint64_t*)0x7fff001fed00 = v4734;

    // 0x14122b50d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xc1;
    *(uint8_t*)0x7fff001fed0e = 0xd1;
    *(uint8_t*)0x7fff001fed0d = 0x7;
    *(uint8_t*)0x7fff001fed0c = 0x8c;
    *(uint8_t*)0x7fff001fed0b = 0x75;
    *(uint8_t*)0x7fff001fed0a = 0xb6;
    *(uint8_t*)0x7fff001fed09 = 0x3c;
    *(uint64_t*)0x7fff001fed08 = v4762;

    // 0x14122b51d: cmp r11d, 0x78
    *(bytes<0>*)<sym> = 0xa69b000;

    // 0x14122b532: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x117bc394;

    // 0x14122b54d: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x3e;
    *(uint8_t*)0x7fff001fed16 = 0x2f;
    *(uint8_t*)0x7fff001fed15 = 0x78;
    *(uint8_t*)0x7fff001fed14 = 0x72;
    *(uint8_t*)0x7fff001fed13 = 0x8a;
    *(uint8_t*)0x7fff001fed12 = 0x69;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v4861;

    // 0x14122b565: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc1;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x7;
    *(uint8_t*)0x7fff001fed1c = 0x8c;
    *(uint8_t*)0x7fff001fed1b = 0x75;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0x3c;
    *(uint64_t*)0x7fff001fed18 = v4891;

    // 0x14122b573: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x80;

    // 0x14122b585: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122b59a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x3e;
    *(uint8_t*)0x7fff001fed26 = 0x2f;
    *(uint8_t*)0x7fff001fed25 = 0x78;
    *(uint8_t*)0x7fff001fed24 = 0x72;
    *(uint8_t*)0x7fff001fed23 = 0x8a;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0xb0;
    *(uint64_t*)0x7fff001fed20 = v4986;

    // 0x14122b5a8: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xc1;
    *(uint8_t*)0x7fff001fed2e = 0xd1;
    *(uint8_t*)0x7fff001fed2d = 0x7;
    *(uint8_t*)0x7fff001fed2c = 0x8c;
    *(uint8_t*)0x7fff001fed2b = 0x75;
    *(uint8_t*)0x7fff001fed2a = 0xb6;
    *(uint8_t*)0x7fff001fed29 = 0x3c;
    *(uint64_t*)0x7fff001fed28 = v5012;

    // 0x14122b674: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t362;
    *(uint8_t*)0x7fff001fee06 = t363;
    *(uint8_t*)0x7fff001fee05 = t364;
    *(uint8_t*)0x7fff001fee04 = t365;
    *(uint8_t*)0x7fff001fee03 = t366;
    *(uint8_t*)0x7fff001fee02 = t367;
    *(uint8_t*)0x7fff001fee01 = t368;
    *(uint64_t*)0x7fff001fee00 = v5146;

    // 0x14122b6d6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x6;
    *(uint8_t*)0x7fff001fedfe = 0x5a;
    *(uint8_t*)0x7fff001fedfd = 0x80;
    *(uint8_t*)0x7fff001fedfc = 0x35;
    *(uint8_t*)0x7fff001fedfb = 0x65;
    *(uint8_t*)0x7fff001fedfa = 0x25;
    *(uint8_t*)0x7fff001fedf9 = 0xf1;
    *(uint64_t*)0x7fff001fedf8 = v5353;

    // 0x14122b6de: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v5366;

    // 0x14122b6e6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v5379;

    // 0x14122b6f4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v5392;

    // 0x14122b6ff: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t383;
    *(uint8_t*)0x7fff001fecf6 = t384;
    *(uint8_t*)0x7fff001fecf5 = t385;
    *(uint8_t*)0x7fff001fecf4 = t386;
    *(uint8_t*)0x7fff001fecf3 = t387;
    *(uint8_t*)0x7fff001fecf2 = t388;
    *(uint8_t*)0x7fff001fecf1 = t389;
    *(uint64_t*)0x7fff001fecf0 = v5405;

    // 0x14122b70d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t390;
    *(uint8_t*)0x7fff001fecee = t391;
    *(uint8_t*)0x7fff001feced = t392;
    *(uint8_t*)0x7fff001fecec = t393;
    *(uint8_t*)0x7fff001feceb = t394;
    *(uint8_t*)0x7fff001fecea = t395;
    *(uint8_t*)0x7fff001fece9 = t396;
    *(uint64_t*)0x7fff001fece8 = v5418;

    // 0x14122b71b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t397;
    *(uint8_t*)0x7fff001fece6 = t398;
    *(uint8_t*)0x7fff001fece5 = t399;
    *(uint8_t*)0x7fff001fece4 = t400;
    *(uint8_t*)0x7fff001fece3 = t401;
    *(uint8_t*)0x7fff001fece2 = t402;
    *(uint8_t*)0x7fff001fece1 = t403;
    *(uint64_t*)0x7fff001fece0 = v5431;

    // 0x14122b729: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v5444;

    // 0x14122b742: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = t411;
    *(uint8_t*)0x7fff001ff00e = t412;
    *(uint8_t*)0x7fff001ff00d = t413;
    *(uint8_t*)0x7fff001ff00c = t414;
    *(uint8_t*)0x7fff001ff00b = t415;
    *(uint8_t*)0x7fff001ff00a = t416;
    *(uint8_t*)0x7fff001ff009 = t417;
    *(uint64_t*)0x7fff001ff008 = v5461;

    // 0x14122b75a: cmp r12, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14122b765: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5504;

    // 0x14122b77c: and ecx, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x14122b782: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t420;
    *(uint8_t*)0x7fff001fee16 = t421;
    *(uint8_t*)0x7fff001fee15 = t422;
    *(uint8_t*)0x7fff001fee14 = t423;
    *(uint8_t*)0x7fff001fee13 = t424;
    *(uint8_t*)0x7fff001fee12 = t425;
    *(uint8_t*)0x7fff001fee11 = t426;
    *(uint64_t*)0x7fff001fee10 = v5526;

    // 0x14122b819: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x52;
    *(uint8_t*)0x7fff001fed56 = 0x4a;
    *(uint8_t*)0x7fff001fed55 = 0x39;
    *(uint8_t*)0x7fff001fed54 = 0x10;
    *(uint8_t*)0x7fff001fed53 = 0x14;
    *(uint8_t*)0x7fff001fed52 = 0x58;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint64_t*)0x7fff001fed50 = v5699;

    // 0x14122b837: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x3c;
    *(uint8_t*)0x7fff001fed5e = 0x5c;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x4e;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v5739;

    // 0x14122b84f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5767;

    // 0x14122b87d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5659;

    // 0x14122b8b8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x61;
    *(uint8_t*)0x7fff001fed66 = 0x75;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xd4;
    *(uint8_t*)0x7fff001fed62 = 0xf4;
    *(uint8_t*)0x7fff001fed61 = 0x9b;
    *(uint64_t*)0x7fff001fed60 = v5892;

    // 0x14122b8d0: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5916;

    // 0x14122b903: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x9b;
    *(uint8_t*)0x7fff001fedc6 = 0x82;
    *(uint8_t*)0x7fff001fedc5 = 0x4a;
    *(uint8_t*)0x7fff001fedc4 = 0x9d;
    *(uint8_t*)0x7fff001fedc3 = 0xd5;
    *(uint8_t*)0x7fff001fedc2 = 0x50;
    *(uint8_t*)0x7fff001fedc1 = 0xea;
    *(uint64_t*)0x7fff001fedc0 = v5987;

    // 0x14122ba24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6327;

    // 0x14122ba5b: and r10d, esi
    *(bytes<0>*)<sym> = t427;

    // 0x14122ba5e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = v6401;

    // 0x14122ba6c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t435;
    *(uint8_t*)0x7fff001fed4e = t436;
    *(uint8_t*)0x7fff001fed4d = t437;
    *(uint8_t*)0x7fff001fed4c = t438;
    *(uint8_t*)0x7fff001fed4b = t439;
    *(uint8_t*)0x7fff001fed4a = t440;
    *(uint8_t*)0x7fff001fed49 = t441;
    *(uint64_t*)0x7fff001fed48 = v6430;

    // 0x14122bb99: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6772;

    // 0x14122bbb5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6800;

    // 0x14122bbc8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6817;

    // 0x14122bbde: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6834;

    // 0x14122bbea: and ecx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x14122bc51: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t443;
    *(uint8_t*)0x7fff001fedae = t444;
    *(uint8_t*)0x7fff001fedad = t445;
    *(uint8_t*)0x7fff001fedac = t446;
    *(uint8_t*)0x7fff001fedab = t447;
    *(uint8_t*)0x7fff001fedaa = t448;
    *(uint8_t*)0x7fff001feda9 = t449;
    *(uint64_t*)0x7fff001feda8 = v6859;

    // 0x14122bc5f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t450;
    *(uint8_t*)0x7fff001fedce = t451;
    *(uint8_t*)0x7fff001fedcd = t452;
    *(uint8_t*)0x7fff001fedcc = t453;
    *(uint8_t*)0x7fff001fedcb = t454;
    *(uint8_t*)0x7fff001fedca = t455;
    *(uint8_t*)0x7fff001fedc9 = t456;
    *(uint64_t*)0x7fff001fedc8 = v7006;

    // 0x14122bd06: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t457;
    *(uint8_t*)0x7fff001fed96 = t458;
    *(uint8_t*)0x7fff001fed95 = t459;
    *(uint8_t*)0x7fff001fed94 = t460;
    *(uint8_t*)0x7fff001fed93 = t461;
    *(uint8_t*)0x7fff001fed92 = t462;
    *(uint8_t*)0x7fff001fed91 = t463;
    *(uint64_t*)0x7fff001fed90 = v7207;

    // 0x14122bd33: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7254;

    // 0x14122bd5b: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7277;

    // 0x14122bd66: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v7006;

    // 0x14122bd69: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v7118;

    // 0x14122bd6d: mov qword ptr [r9 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v7178;

    // 0x14122bd87: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t478;
    *(uint8_t*)0x7fff001fee8e = t479;
    *(uint8_t*)0x7fff001fee8d = t480;
    *(uint8_t*)0x7fff001fee8c = t481;
    *(uint8_t*)0x7fff001fee8b = t482;
    *(uint8_t*)0x7fff001fee8a = t483;
    *(uint8_t*)0x7fff001fee89 = t484;
    *(uint64_t*)0x7fff001fee88 = v7354;

    // 0x14122bda0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t485;
    *(uint8_t*)0x7fff001fee06 = t486;
    *(uint8_t*)0x7fff001fee05 = t487;
    *(uint8_t*)0x7fff001fee04 = t488;
    *(uint8_t*)0x7fff001fee03 = t489;
    *(uint8_t*)0x7fff001fee02 = t490;
    *(uint8_t*)0x7fff001fee01 = t491;
    *(uint64_t*)0x7fff001fee00 = v7389;

    // 0x14122bdb1: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t492;
    *(uint8_t*)0x7fff001fee96 = t493;
    *(uint8_t*)0x7fff001fee95 = t494;
    *(uint8_t*)0x7fff001fee94 = t495;
    *(uint8_t*)0x7fff001fee93 = t496;
    *(uint8_t*)0x7fff001fee92 = t497;
    *(uint8_t*)0x7fff001fee91 = t498;
    *(uint64_t*)0x7fff001fee90 = v7422;

    // 0x14122bdc7: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t499;
    *(uint8_t*)0x7fff001feece = t500;
    *(uint8_t*)0x7fff001feecd = t501;
    *(uint8_t*)0x7fff001feecc = t502;
    *(uint8_t*)0x7fff001feecb = t503;
    *(uint8_t*)0x7fff001feeca = t504;
    *(uint8_t*)0x7fff001feec9 = t505;
    *(uint64_t*)0x7fff001feec8 = v7457;

    // 0x14122be15: mov qword ptr [r9 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t506;
    *(uint8_t*)0x7fff001feeee = t507;
    *(uint8_t*)0x7fff001feeed = t508;
    *(uint8_t*)0x7fff001feeec = t509;
    *(uint8_t*)0x7fff001feeeb = t510;
    *(uint8_t*)0x7fff001feeea = t511;
    *(uint8_t*)0x7fff001feee9 = t512;
    *(uint64_t*)0x7fff001feee8 = v7525;

    // 0x14122beb8: mov qword ptr [r9 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v7662;

    // 0x14122bed4: mov qword ptr [rdi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t520;
    *(uint8_t*)0x7fff001fef3e = t521;
    *(uint8_t*)0x7fff001fef3d = t522;
    *(uint8_t*)0x7fff001fef3c = t523;
    *(uint8_t*)0x7fff001fef3b = t524;
    *(uint8_t*)0x7fff001fef3a = t525;
    *(uint8_t*)0x7fff001fef39 = t526;
    *(uint64_t*)0x7fff001fef38 = v7699;

    // 0x14122bef3: mov qword ptr [rdi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t527;
    *(uint8_t*)0x7fff001fef66 = t528;
    *(uint8_t*)0x7fff001fef65 = t529;
    *(uint8_t*)0x7fff001fef64 = t530;
    *(uint8_t*)0x7fff001fef63 = t531;
    *(uint8_t*)0x7fff001fef62 = t532;
    *(uint8_t*)0x7fff001fef61 = t533;
    *(uint64_t*)0x7fff001fef60 = v7734;

    // 0x14122bf12: mov qword ptr [rdi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t534;
    *(uint8_t*)0x7fff001fef96 = t535;
    *(uint8_t*)0x7fff001fef95 = t536;
    *(uint8_t*)0x7fff001fef94 = t537;
    *(uint8_t*)0x7fff001fef93 = t538;
    *(uint8_t*)0x7fff001fef92 = t539;
    *(uint8_t*)0x7fff001fef91 = t540;
    *(uint64_t*)0x7fff001fef90 = v7769;

    // 0x14122bf31: mov qword ptr [rdi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t541;
    *(uint8_t*)0x7fff001fef9e = t542;
    *(uint8_t*)0x7fff001fef9d = t543;
    *(uint8_t*)0x7fff001fef9c = t544;
    *(uint8_t*)0x7fff001fef9b = t545;
    *(uint8_t*)0x7fff001fef9a = t546;
    *(uint8_t*)0x7fff001fef99 = t547;
    *(uint64_t*)0x7fff001fef98 = v7804;

    // 0x14122bf3c: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v7823;

    // 0x14122bf9b: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v7917;

    // 0x14122c00e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t562;
    *(uint8_t*)0x7fff001fefe6 = t563;
    *(uint8_t*)0x7fff001fefe5 = t564;
    *(uint8_t*)0x7fff001fefe4 = t565;
    *(uint8_t*)0x7fff001fefe3 = t566;
    *(uint8_t*)0x7fff001fefe2 = t567;
    *(uint8_t*)0x7fff001fefe1 = t568;
    *(uint64_t*)0x7fff001fefe0 = v8037;

    // 0x14122c02c: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0x9a;
    *(uint64_t*)0x7fff001fefe8 = v8070;

    // 0x1404374ce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1404374d3;

    // 0x1404374db: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1404374df;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;
```
