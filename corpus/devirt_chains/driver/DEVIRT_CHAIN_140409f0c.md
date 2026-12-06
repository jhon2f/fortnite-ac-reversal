# Devirtualized pseudocode — chain driver_140409f0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409f0c` |
| seed | `0xe95170b209cc90a7` |
| insns_emulated | `3824` |
| expected_insns | `1187` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b54f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6369 |
| stmts after lifting | 2422 |
| constant-only writes before fold | 1319 |
| constant-only writes after fold  | 1319 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 788 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b551
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3842)
    t2 = zext<?>(v3907)
    t3 = zext<?>(v3915)
    t4 = zext<?>(v3923)
    t5 = zext<?>(v3955)
    t6 = zext<?>(v3965)
    t7 = zext<?>(v4026)
    t8 = zext<?>(v4050)
    t9 = zext<?>(v4058)
   t10 = zext<?>(v4066)
   t11 = zext<?>(v4083)
   t12 = concat(extract<63:8>(v3966), 0x0)
   t13 = concat(extract<63:8>(v3908), 0x1)
   t14 = concat(extract<63:8>(v4084), extract<7:0>(v4083))
   t15 = zext<?>(v4221)
   t16 = zext<?>(v4224)
   t17 = zext<?>(v4232)
   t18 = zext<?>(v4240)
   t19 = (v5152 - v5120)
   t20 = (v5133 - v5162)
   t21 = (v5162 + v5120)
   t22 = (v5166 + v5562)
   t23 = (v5590 + v5182)
   t24 = (v5606 ^ v5602)
   t25 = (v5608 * v5602)
   t26 = (v5619 >> 0x3c)
   t27 = (v5628 >> 0x20)
   t28 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t29 = (v5646 ^ v5644)
   t30 = (v5648 * v5644)
   t31 = (v5659 >> 0x3c)
   t32 = (v5668 >> 0x20)
   t33 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
   t34 = (v5637 ^ v5615)
   t35 = (v5684 * v5602)
   t36 = (v5677 ^ v5655)
   t37 = (v5695 * v5644)
   t38 = (v5691 ^ v5702)
   t39 = (v5713 + v5706)
   t40 = (v5725 ^ v5723)
   t41 = (v5727 * v5723)
   t42 = (v5738 >> 0x3c)
   t43 = (v5747 >> 0x20)
   t44 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t45 = (v5756 ^ v5734)
   t46 = (v5763 * v5723)
   t47 = (v5770 ^ v5702)
   t48 = (v5781 ^ v5774)
   t49 = (v5792 ^ v5790)
   t50 = (v5794 * v5790)
   t51 = (v5805 >> 0x3c)
   t52 = (v5814 >> 0x20)
   t53 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
   t54 = (v5823 ^ v5801)
   t55 = (v5830 * v5790)
   t56 = (v5837 ^ v5702)
   t57 = (v5848 ^ v5841)
   t58 = (v5850 | v5783)
   t59 = concat(0x0, ((v5869 == 1) ? 0x1 : 0x0))
   t60 = (v5875 ^ v5873)
   t61 = (v5877 * v5873)
   t62 = (v5888 >> 0x3c)
   t63 = (v5897 >> 0x20)
   t64 = (v5899 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
   t65 = (v5906 ^ v5884)
   t66 = (v5913 * v5873)
   t67 = (v5920 ^ v5702)
   t68 = concat(0x0, ((v5946 == 1) ? 0x1 : 0x0))
   t69 = (v5954 ^ v5952)
   t70 = (v5956 * v5952)
   t71 = (v5967 >> 0x3c)
   t72 = (v5976 >> 0x20)
   t73 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t74 = zext<?>(v6005)
   t75 = (v5985 ^ v5963)
   t76 = (v6024 * v5952)
   t77 = (v6037 ^ v6035)
   t78 = (v6039 * v6035)
   t79 = (v6050 >> 0x3c)
   t80 = (v6059 >> 0x20)
   t81 = (v6061 >> (zext<64>(extract<7:0>(v6052)) & 0x3f))
   t82 = (v6068 ^ v6046)
   t83 = (v6075 * v6035)
   t84 = (v6082 ^ v6031)
   t85 = (v6095 ^ v6093)
   t86 = (v6097 * v6093)
   t87 = (v6108 >> 0x3c)
   t88 = (v6117 >> 0x20)
   t89 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
   t90 = (v6133 ^ v6086)
   t91 = (v6126 ^ v6104)
   t92 = (v6142 * v6093)
   t93 = (v6149 ^ v6031)
   t94 = (v6160 ^ v6153)
   t95 = (v6162 | v6135)
   t96 = (v6178 ^ v6176)
   t97 = (v6180 * v6176)
   t98 = (v6191 >> 0x3c)
   t99 = (v6200 >> 0x20)
  t100 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
  t101 = (v6209 ^ v6187)
  t102 = (v6216 * v6176)
  t103 = (v6223 ^ v6031)
  t104 = (v6234 ^ v6227)
  t105 = (v5715 * v6006)
  t106 = (v6236 | v6169)
  t107 = concat(0x0, ((v6252 == 0) ? 0x1 : 0x0))
  t108 = zext<?>(v6260)
  t109 = (v6368 - v6243)
  t110 = (v6370 * v6268)
  t111 = (v6378 + v6243)
  t112 = (v6390 - v6382)
  t113 = (v6400 + v6392)
  t114 = (v6412 ^ v6410)
  t115 = (v6414 * v6410)
  t116 = (v6425 >> 0x3c)
  t117 = (v6434 >> 0x20)
  t118 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t119 = (v6443 ^ v6421)
  t120 = (v6462 * v6410)
  t121 = (v6475 ^ v6473)
  t122 = (v6477 * v6473)
  t123 = (v6488 >> 0x3c)
  t124 = (v6497 >> 0x20)
  t125 = (v6499 >> (zext<64>(extract<7:0>(v6490)) & 0x3f))
  t126 = (v6506 ^ v6484)
  t127 = (v6513 * v6473)
  t128 = (v6469 ^ v6520)
  t129 = (v6533 ^ v6531)
  t130 = (v6535 * v6531)
  t131 = (v6546 >> 0x3c)
  t132 = (v6555 >> 0x20)
  t133 = (v6557 >> (zext<64>(extract<7:0>(v6548)) & 0x3f))
  t134 = (v6571 ^ v6524)
  t135 = (v6564 ^ v6542)
  t136 = (v6580 * v6531)
  t137 = (v6587 ^ v6520)
  t138 = (v6598 ^ v6591)
  t139 = (v6631 - v6454)
  t140 = (v6600 | v6573)
  t141 = concat(extract<63:8>(v6647), ((v6652 == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v6647), (((v6652 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = (v6665 ^ v6663)
  t144 = (v6667 * v6663)
  t145 = (v6678 >> 0x3c)
  t146 = (v6687 >> 0x20)
  t147 = (v6689 >> (zext<64>(extract<7:0>(v6680)) & 0x3f))
  t148 = (v6696 ^ v6674)
  t149 = (v6703 * v6663)
  t150 = (v6710 ^ v6520)
  t151 = concat(0x0, ((v6729 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6736)
  t153 = zext<?>(v6739)
  t154 = (v6762 ^ v6760)
  t155 = (v6764 * v6760)
  t156 = (v6775 >> 0x3c)
  t157 = (v6784 >> 0x20)
  t158 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t159 = (v6793 ^ v6771)
  t160 = (v6800 * v6760)
  t161 = (v6807 ^ v6520)
  t162 = (v6818 - v6454)
  t163 = (v6820 - v6645)
  t164 = (v6849 + v6828)
  t165 = (v6851 * v6747)
  t166 = (v7120 + v6836)
  t167 = (v7146 + v6454)
  t168 = (v7156 - v7148)
  t169 = (v7547 - v6454)
  t170 = (v7549 - v6645)
  t171 = (v7557 - v7120)
  t172 = (v7581 + v7573)
  t173 = (v7148 + v2792)
  t174 = zext<?>(v7626)
  t175 = zext<?>(v7640)
  t176 = zext<?>(v7649)
  t177 = zext<?>(v7662)
  t178 = (v7675 * v7663)
  t179 = (v7683 * v7691)
  t180 = (v7699 - v7706)
  t181 = (v7733 + v7725)
  t182 = (v7769 * v7691)
  t183 = (v7781 - v7777)
  t184 = (v7793 + v7783)
  t185 = (v7803 + v7783)
  t186 = (v7922 + v7914)
  t187 = (v7924 * v7932)
  t188 = (v7946 - v7938)
  t189 = (v7540 - v7938)
  t190 = (v7989 + v7981)
  t191 = (v8010 + v7667)
  t192 = (v8012 + 0xe12a4)
  t193 = (v8035 * v8043)
  t194 = (v8010 + v8045)
  t195 = (v8049 * v7691)
  t196 = (v8045 - v8057)
  t197 = (v8097 + v8089)
  t198 = (v8122 - v7706)
  t199 = (v8043 * v8152)
  t200 = (v8152 + v8158)
  t201 = (v8158 - v8174)
  t202 = (v8186 + v8178)
  t203 = (v8188 * v7932)
  t204 = (v8178 - v8196)
  t205 = (v8219 + v8211)
  t206 = (v8252 + v8244)
  t207 = (v8310 - v8150)
  t208 = (v8312 * v7932)
  t209 = (v8335 - v8150)
  t210 = (v8337 - v8320)
  t211 = (v7759 - v7835)
  t212 = (v8370 - v8297)
  t213 = (v8378 - v8320)
  t214 = -(v8481)
  t215 = (v8520 - v8522)
  t216 = (v8534 - v8142)
  t217 = (v8542 * v8513)
  t218 = (v8554 + v8142)
  t219 = (v8562 + v8550)
  t220 = (v8606 + v7835)
  t221 = (v8608 + v8150)
  t222 = (v8616 + v8320)
  t223 = (v8678 - v8266)
  t224 = (v8688 + v8680)
  t225 = (v8704 + v8698)
  t226 = (v8731 - v8733)
  t227 = (v8743 + v8735)
  t228 = (v8506 * v8745)
  t229 = (v7938 + v2792)
  t230 = (v8802 + v8794)
  t231 = (v8154 + v3062)
  t232 = (v8831 + v8057)
  t233 = (v8847 + v8174)
  t234 = (v8855 + v8196)
  t235 = (v8887 + v8879)
  t236 = (v8889 + v8582)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2983)
  t322 = extract<55:48>(v2983)
  t323 = extract<47:40>(v2983)
  t324 = extract<39:32>(v2983)
  t325 = extract<31:24>(v2983)
  t326 = extract<23:16>(v2983)
  t327 = extract<15:8>(v2983)
  t328 = extract<63:56>(v3036)
  t329 = extract<55:48>(v3036)
  t330 = extract<47:40>(v3036)
  t331 = extract<39:32>(v3036)
  t332 = extract<31:24>(v3036)
  t333 = extract<23:16>(v3036)
  t334 = extract<15:8>(v3036)
  t335 = extract<63:56>(v3049)
  t336 = extract<55:48>(v3049)
  t337 = extract<47:40>(v3049)
  t338 = extract<39:32>(v3049)
  t339 = extract<31:24>(v3049)
  t340 = extract<23:16>(v3049)
  t341 = extract<15:8>(v3049)
  t342 = extract<63:56>(v3088)
  t343 = extract<55:48>(v3088)
  t344 = extract<47:40>(v3088)
  t345 = extract<39:32>(v3088)
  t346 = extract<31:24>(v3088)
  t347 = extract<23:16>(v3088)
  t348 = extract<15:8>(v3088)
  t349 = extract<63:56>(v3101)
  t350 = extract<55:48>(v3101)
  t351 = extract<47:40>(v3101)
  t352 = extract<39:32>(v3101)
  t353 = extract<31:24>(v3101)
  t354 = extract<23:16>(v3101)
  t355 = extract<15:8>(v3101)
  t356 = extract<63:56>(v3114)
  t357 = extract<55:48>(v3114)
  t358 = extract<47:40>(v3114)
  t359 = extract<39:32>(v3114)
  t360 = extract<31:24>(v3114)
  t361 = extract<23:16>(v3114)
  t362 = extract<15:8>(v3114)
  t363 = (extract<31:0>(v2983) * 0xe87f1127)
  t364 = (v3842 & 0x3fff)
  t365 = extract<63:56>(v3843)
  t366 = extract<55:48>(v3843)
  t367 = extract<47:40>(v3843)
  t368 = extract<39:32>(v3843)
  t369 = extract<31:24>(v3842)
  t370 = extract<23:16>(v3842)
  t371 = extract<15:8>(v3842)
  t372 = (v3842 >> 0xe)
  t373 = (v3955 & 0x3fff)
  t374 = (0x3fff & v3955)
  t375 = (v3955 << 0xe)
  t376 = (v4058 | v3923)
  t377 = (v3842 >> 0x1c)
  t378 = extract<7:0>(v4083)
  t379 = zext<?>(v4220)
  t380 = (v4221 << 0x1c)
  t381 = (v4066 & 0xfffffff)
  t382 = (v4232 | v4224)
  t383 = extract<31:24>(v4240)
  t384 = extract<23:16>(v4240)
  t385 = extract<15:8>(v4240)
  t386 = (v5924 - v5931)
  t387 = extract<63:56>(v5594)
  t388 = extract<55:48>(v5594)
  t389 = extract<47:40>(v5594)
  t390 = extract<39:32>(v5594)
  t391 = extract<31:24>(v5594)
  t392 = extract<23:16>(v5594)
  t393 = extract<15:8>(v5594)
  t394 = (extract<31:0>(v5950) & extract<31:0>(v5871))
  t395 = extract<63:56>(v6006)
  t396 = extract<55:48>(v6006)
  t397 = extract<47:40>(v6006)
  t398 = extract<39:32>(v6006)
  t399 = extract<31:24>(v6005)
  t400 = extract<23:16>(v6005)
  t401 = extract<15:8>(v6005)
  t402 = (extract<31:0>(v6256) & 0x1)
  t403 = extract<63:56>(v6261)
  t404 = extract<55:48>(v6261)
  t405 = extract<47:40>(v6261)
  t406 = extract<39:32>(v6261)
  t407 = extract<31:24>(v6260)
  t408 = extract<23:16>(v6260)
  t409 = extract<15:8>(v6260)
  t410 = (v6714 - v6721)
  t411 = (((v6652 == 1) ? 0x1 : 0x0) & 0x1)
  t412 = zext<?>(v6735)
  t413 = (extract<31:0>(v6733) & v6736)
  t414 = extract<63:56>(v6740)
  t415 = extract<55:48>(v6740)
  t416 = extract<47:40>(v6740)
  t417 = extract<39:32>(v6740)
  t418 = extract<31:24>(v6739)
  t419 = extract<23:16>(v6739)
  t420 = extract<15:8>(v6739)
  t421 = extract<63:56>(v6645)
  t422 = extract<55:48>(v6645)
  t423 = extract<47:40>(v6645)
  t424 = extract<39:32>(v6645)
  t425 = extract<31:24>(v6645)
  t426 = extract<23:16>(v6645)
  t427 = extract<15:8>(v6645)
  t428 = extract<63:56>(v7120)
  t429 = extract<55:48>(v7120)
  t430 = extract<47:40>(v7120)
  t431 = extract<39:32>(v7120)
  t432 = extract<31:24>(v7120)
  t433 = extract<23:16>(v7120)
  t434 = extract<15:8>(v7120)
  t435 = (0xa49dd22b * v3842)
  t436 = (v7626 + 0x7e007e6)
  t437 = (v7640 + 0x1982e98f)
  t438 = extract<63:56>(v7706)
  t439 = extract<55:48>(v7706)
  t440 = extract<47:40>(v7706)
  t441 = extract<39:32>(v7706)
  t442 = extract<31:24>(v7706)
  t443 = extract<23:16>(v7706)
  t444 = extract<15:8>(v7706)
  t445 = extract<63:56>(v7835)
  t446 = extract<55:48>(v7835)
  t447 = extract<47:40>(v7835)
  t448 = extract<39:32>(v7835)
  t449 = extract<31:24>(v7835)
  t450 = extract<23:16>(v7835)
  t451 = extract<15:8>(v7835)
  t452 = extract<63:56>(v7862)
  t453 = extract<55:48>(v7862)
  t454 = extract<47:40>(v7862)
  t455 = extract<39:32>(v7862)
  t456 = extract<31:24>(v7862)
  t457 = extract<23:16>(v7862)
  t458 = extract<15:8>(v7862)
  t459 = extract<63:56>(v7881)
  t460 = extract<55:48>(v7881)
  t461 = extract<47:40>(v7881)
  t462 = extract<39:32>(v7881)
  t463 = extract<31:24>(v7881)
  t464 = extract<23:16>(v7881)
  t465 = extract<15:8>(v7881)
  t466 = extract<63:56>(v7991)
  t467 = extract<55:48>(v7991)
  t468 = extract<47:40>(v7991)
  t469 = extract<39:32>(v7991)
  t470 = extract<31:24>(v7991)
  t471 = extract<23:16>(v7991)
  t472 = extract<15:8>(v7991)
  t473 = extract<63:56>(v8014)
  t474 = extract<55:48>(v8014)
  t475 = extract<47:40>(v8014)
  t476 = extract<39:32>(v8014)
  t477 = extract<31:24>(v8014)
  t478 = extract<23:16>(v8014)
  t479 = extract<15:8>(v8014)
  t480 = extract<63:56>(v8057)
  t481 = extract<55:48>(v8057)
  t482 = extract<47:40>(v8057)
  t483 = extract<39:32>(v8057)
  t484 = extract<31:24>(v8057)
  t485 = extract<23:16>(v8057)
  t486 = extract<15:8>(v8057)
  t487 = extract<63:56>(v8196)
  t488 = extract<55:48>(v8196)
  t489 = extract<47:40>(v8196)
  t490 = extract<39:32>(v8196)
  t491 = extract<31:24>(v8196)
  t492 = extract<23:16>(v8196)
  t493 = extract<15:8>(v8196)
  t494 = extract<63:56>(v8150)
  t495 = extract<55:48>(v8150)
  t496 = extract<47:40>(v8150)
  t497 = extract<39:32>(v8150)
  t498 = extract<31:24>(v8150)
  t499 = extract<23:16>(v8150)
  t500 = extract<15:8>(v8150)
  t501 = extract<63:56>(v8320)
  t502 = extract<55:48>(v8320)
  t503 = extract<47:40>(v8320)
  t504 = extract<39:32>(v8320)
  t505 = extract<31:24>(v8320)
  t506 = extract<23:16>(v8320)
  t507 = extract<15:8>(v8320)
  t508 = extract<63:56>(v8582)
  t509 = extract<55:48>(v8582)
  t510 = extract<47:40>(v8582)
  t511 = extract<39:32>(v8582)
  t512 = extract<31:24>(v8582)
  t513 = extract<23:16>(v8582)
  t514 = extract<15:8>(v8582)
  t515 = extract<63:56>(v8578)
  t516 = extract<55:48>(v8578)
  t517 = extract<47:40>(v8578)
  t518 = extract<39:32>(v8578)
  t519 = extract<31:24>(v8578)
  t520 = extract<23:16>(v8578)
  t521 = extract<15:8>(v8578)
  t522 = extract<63:56>(v8640)
  t523 = extract<55:48>(v8640)
  t524 = extract<47:40>(v8640)
  t525 = extract<39:32>(v8640)
  t526 = extract<31:24>(v8640)
  t527 = extract<23:16>(v8640)
  t528 = extract<15:8>(v8640)
  t529 = extract<63:56>(v8659)
  t530 = extract<55:48>(v8659)
  t531 = extract<47:40>(v8659)
  t532 = extract<39:32>(v8659)
  t533 = extract<31:24>(v8659)
  t534 = extract<23:16>(v8659)
  t535 = extract<15:8>(v8659)
  t536 = extract<63:56>(v8712)
  t537 = extract<55:48>(v8712)
  t538 = extract<47:40>(v8712)
  t539 = extract<39:32>(v8712)
  t540 = extract<31:24>(v8712)
  t541 = extract<23:16>(v8712)
  t542 = extract<15:8>(v8712)
  t543 = extract<63:56>(v8767)
  t544 = extract<55:48>(v8767)
  t545 = extract<47:40>(v8767)
  t546 = extract<39:32>(v8767)
  t547 = extract<31:24>(v8767)
  t548 = extract<23:16>(v8767)
  t549 = extract<15:8>(v8767)
  t550 = extract<63:56>(v8812)
  t551 = extract<55:48>(v8812)
  t552 = extract<47:40>(v8812)
  t553 = extract<39:32>(v8812)
  t554 = extract<31:24>(v8812)
  t555 = extract<23:16>(v8812)
  t556 = extract<15:8>(v8812)
  t557 = extract<7:0>(v8965)
  t558 = (0x2 * extract<7:0>(v8965))
  t559 = (0x3 * extract<7:0>(v8965))
  t560 = (0x4 * extract<7:0>(v8965))
  t561 = (0x5 * extract<7:0>(v8965))
  t562 = (0x6 * extract<7:0>(v8965))
  t563 = (0x7 * extract<7:0>(v8965))
  t564 = (0x8 * extract<7:0>(v8965))
  t565 = (0x9 * extract<7:0>(v8965))
  t566 = (0xa * extract<7:0>(v8965))
  t567 = (0xb * extract<7:0>(v8965))
  t568 = (0xc * extract<7:0>(v8965))
  t569 = (0xd * extract<7:0>(v8965))
  t570 = (0xe * extract<7:0>(v8965))
  t571 = (0xf * extract<7:0>(v8965))
  t572 = (0x10 * extract<7:0>(v8965))
  t573 = (0x11 * extract<7:0>(v8965))
  t574 = (0x12 * extract<7:0>(v8965))
  t575 = (0x13 * extract<7:0>(v8965))
  t576 = (0x14 * extract<7:0>(v8965))
  t577 = (0x15 * extract<7:0>(v8965))
  t578 = (0x16 * extract<7:0>(v8965))
  t579 = (0x17 * extract<7:0>(v8965))
  t580 = (0x18 * extract<7:0>(v8965))
  t581 = (0x19 * extract<7:0>(v8965))
  t582 = (0x1a * extract<7:0>(v8965))
  t583 = (0x1b * extract<7:0>(v8965))
  t584 = (0x1c * extract<7:0>(v8965))
  t585 = (0x1d * extract<7:0>(v8965))
  t586 = (0x1e * extract<7:0>(v8965))
  t587 = (0x1f * extract<7:0>(v8965))
  t588 = (0x20 * extract<7:0>(v8965))
  t589 = (0x21 * extract<7:0>(v8965))
  t590 = (0x22 * extract<7:0>(v8965))
  t591 = (0x23 * extract<7:0>(v8965))
  t592 = (0x24 * extract<7:0>(v8965))
  t593 = (0x25 * extract<7:0>(v8965))
  t594 = (0x26 * extract<7:0>(v8965))
  t595 = (0x27 * extract<7:0>(v8965))
  t596 = (0x28 * extract<7:0>(v8965))
  t597 = (0x29 * extract<7:0>(v8965))
  t598 = (0x2a * extract<7:0>(v8965))
  t599 = (0x2b * extract<7:0>(v8965))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428ec849: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408f7e86: mov rbp, rsp
    rbp = v2770;

    // 0x1408f7e90: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1408f7e9b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1408f7edf: mov r8, rdx
    r8 = v2874;

    // 0x1408f7ee6: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1408f7f36: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1408f7f48: imul rdi, rbx
    rdi = v2975;

    // 0x1408f7f59: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1408f7f62: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1408f7f71: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1408f7f80: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1408f7f8c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1408f7f9b: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1408f7faa: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1408f7fef: mov r14, r11
    r14 = v3129;

    // 0x1408f7ffc: mov r8, r10
    r8 = v3144;

    // 0x1408f8020: or rcx, r14
    rcx = v3238;

    // 0x1408f802a: mov r14, r10
    r14 = v3144;

    // 0x1408f8063: or rcx, r13
    rcx = v3338;

    // 0x1408f806d: mov rax, r15
    rax = v3361;

    // 0x1408f8070: sub rax, rcx
    rax = v3363;

    // 0x1408f8073: imul rax, rbx
    rax = v3365;

    // 0x1408f8088: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1408f80c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2889;

    // 0x1408f80c6: mov rdx, rcx
    rdx = v3461;

    // 0x1408f80e6: mov rax, rdi
    rax = v3397;

    // 0x1408f80f9: mov r13, rax
    r13 = v3493;

    // 0x1408f810c: imul rax, qword ptr [rbp - 0x40]
    rax = v3523;

    // 0x1408f8114: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2946;

    // 0x1408f8128: imul rdi, qword ptr [rbp - 8]
    rdi = v3555;

    // 0x1408f815b: add rax, r13
    rax = v3610;

    // 0x1408f8162: mov r9, r15
    r9 = v3361;

    // 0x1408f8183: mov rdi, rax
    rdi = v3662;

    // 0x1408f8186: mov rdx, rax
    rdx = v3662;

    // 0x1408f81a8: or r11, r8
    r11 = v3735;

    // 0x1408f81e0: or r11, rsi
    r11 = v3828;

    // 0x1408f81e3: imul edi, dword ptr [rbp - 0x98], 0xe87f1127
    rdi = t1;

    // 0x1408f81ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3439;

    // 0x1408f81f7: lea r15d, [rcx + rdi]
    r15 = t1;

    // 0x1408f81fb: mov esi, r15d
    rsi = t1;

    // 0x1408f81fe: sub r15d, r8d
    r15 = t1;

    // 0x1408f8201: sub r15d, r8d
    r15 = t1;

    // 0x1408f8204: mov rax, r9
    rax = v3645;

    // 0x1408f8207: sub rax, r11
    rax = v3878;

    // 0x1408f820a: imul rax, rbx
    rax = v3880;

    // 0x1408f8217: mov edx, edi
    rdx = t1;

    // 0x1408f8219: and edx, ebx
    rdx = t2;

    // 0x1408f821b: and esi, ebx
    rsi = t3;

    // 0x1408f821d: and r15d, ebx
    r15 = t4;

    // 0x1408f8227: mov eax, edi
    rax = t1;

    // 0x1408f8229: mov r12, rdi
    r12 = v3843;

    // 0x1408f8230: shr eax, 0xe
    rax = t5;

    // 0x1408f8233: lea edi, [rax + r13]
    rdi = t5;

    // 0x1408f8237: and eax, ebx
    rax = t6;

    // 0x1408f8255: add edi, r9d
    rdi = t5;

    // 0x1408f8258: mov esi, edi
    rsi = t5;

    // 0x1408f825a: and esi, ebx
    rsi = t7;

    // 0x1408f825c: sub edi, r14d
    rdi = t5;

    // 0x1408f825f: sub edi, r10d
    rdi = t5;

    // 0x1408f8262: and ebx, edi
    rbx = t8;

    // 0x1408f8264: shl edi, 0xe
    rdi = t9;

    // 0x1408f8267: or edi, r15d
    rdi = t10;

    // 0x1408f826d: mov r15d, r12d
    r15 = t1;

    // 0x1408f8270: shr r15d, 0x1c
    r15 = t11;

    // 0x1408f827b: seta al
    rax = t12;

    // 0x1408f8288: sete dl
    rdx = t13;

    // 0x1408f8294: seta al
    rax = t12;

    // 0x1408f82a4: sete dl
    rdx = t13;

    // 0x1408f82b0: add r15b, cl
    r15 = t14;

    // 0x1408f82b3: add r15b, r9b
    r15 = t14;

    // 0x1408f82b6: sub r15b, r10b
    r15 = t14;

    // 0x1408f82b9: movzx eax, r15b
    rax = t15;

    // 0x1408f82bd: shl eax, 0x1c
    rax = t16;

    // 0x1408f82c0: and edi, 0xfffffff
    rdi = t17;

    // 0x1408f82c6: or edi, eax
    rdi = t18;

    // 0x1408f82d2: mov r13, qword ptr [rbp - 0x38]
    r13 = v2805;

    // 0x1408f82e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v2889;

    // 0x1408f82e4: mov r8, r12
    r8 = v4261;

    // 0x1408f8306: mov rsi, r15
    rsi = v4283;

    // 0x1408f8309: xor rsi, rdx
    rsi = v4287;

    // 0x1408f8310: mov rcx, rsi
    rcx = v4298;

    // 0x1408f8317: mov r10, rsi
    r10 = v4298;

    // 0x1408f831e: shr r10, cl
    r10 = v4313;

    // 0x1408f833f: mov rdx, r15
    rdx = v4283;

    // 0x1408f8342: xor rdx, rax
    rdx = v4348;

    // 0x1408f8349: mov rcx, rdx
    rcx = v4359;

    // 0x1408f8350: mov rsi, rdx
    rsi = v4359;

    // 0x1408f8357: shr rsi, cl
    rsi = v4374;

    // 0x1408f8364: mov r14, r10
    r14 = v4344;

    // 0x1408f837e: mov rsi, r15
    rsi = v4283;

    // 0x1408f8381: xor rsi, rax
    rsi = v4417;

    // 0x1408f8388: mov rcx, rsi
    rcx = v4428;

    // 0x1408f838f: mov r10, rsi
    r10 = v4428;

    // 0x1408f83c6: mov rsi, r15
    rsi = v4283;

    // 0x1408f83c9: xor rsi, rdx
    rsi = v4511;

    // 0x1408f83d0: mov rcx, rsi
    rcx = v4522;

    // 0x1408f83d7: mov r10, rsi
    r10 = v4522;

    // 0x1408f8406: mov rsi, rcx
    rsi = v4583;

    // 0x1408f8417: sub rax, r9
    rax = v4609;

    // 0x1408f841a: imul rax, qword ptr [rbp - 0x10]
    rax = v4617;

    // 0x1408f842d: mov rdx, r13
    rdx = v4250;

    // 0x1408f8464: add r9, rbx
    r9 = v4259;

    // 0x1408f848b: add rbx, rcx
    rbx = v4735;

    // 0x1408f848e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2908;

    // 0x1408f8492: imul rbx, r14
    rbx = v4743;

    // 0x1408f84bd: imul rcx, qword ptr [rbp - 8]
    rcx = v4784;

    // 0x1408f84d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3075;

    // 0x1408f84d7: mov rcx, rbx
    rcx = v4848;

    // 0x1408f84e8: mov rax, rcx
    rax = v4852;

    // 0x1408f84ee: mov rsi, rax
    rsi = v4863;

    // 0x1408f84f1: add r8, r13
    r8 = v4836;

    // 0x1408f8506: mov r13, rbx
    r13 = v4848;

    // 0x1408f8516: add rax, rsi
    rax = v4868;

    // 0x1408f852f: add rcx, rax
    rcx = v4941;

    // 0x1408f8532: mov rsi, rcx
    rsi = v4943;

    // 0x1408f8535: sub rcx, rbx
    rcx = v4943;

    // 0x1408f8538: mov rbx, rax
    rbx = v4908;

    // 0x1408f854e: mov rbx, rax
    rbx = v4908;

    // 0x1408f856e: mov rax, qword ptr [rbp - 0x58]
    rax = v3888;

    // 0x1408f8583: mov rsi, rdx
    rsi = v5079;

    // 0x1408f8586: mov rcx, r13
    rcx = v4899;

    // 0x1408f8597: mov rax, rcx
    rax = v5090;

    // 0x1408f859d: mov rdi, rax
    rdi = v5101;

    // 0x1408f85a8: mov rax, rsi
    rax = v5086;

    // 0x1408f85b6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3036;

    // 0x1408f85ba: sub rdx, rax
    rdx = t19;

    // 0x1408f85bd: imul rdx, r14
    rdx = v5154;

    // 0x1408f85c1: sub rsi, rdx
    rsi = t20;

    // 0x1408f85c4: add rdx, rax
    rdx = t21;

    // 0x1408f85c7: mov r14, rdx
    r14 = v5174;

    // 0x1408f85e4: add rax, rdi
    rax = v5106;

    // 0x1408f85e9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4625;

    // 0x1408f8620: mov rcx, rax
    rcx = v5200;

    // 0x1408f862b: mov r10, rax
    r10 = v5200;

    // 0x1408f865f: mov r13, rax
    r13 = v5200;

    // 0x1408f86c5: add rsi, rax
    rsi = t22;

    // 0x1408f86c8: mov r12, qword ptr [rbp - 8]
    r12 = v2874;

    // 0x1408f86cc: imul rsi, r12
    rsi = v5580;

    // 0x1408f86d0: add rsi, r14
    rsi = t23;

    // 0x1408f86dd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3049;

    // 0x1408f86e4: mov r9, rbx
    r9 = v5604;

    // 0x1408f86e7: xor r9, rax
    r9 = t24;

    // 0x1408f86ea: imul r9, rax
    r9 = t25;

    // 0x1408f86ee: mov rcx, r9
    rcx = v5615;

    // 0x1408f86f1: shr rcx, 0x3c
    rcx = t26;

    // 0x1408f86f5: mov rdi, r9
    rdi = v5615;

    // 0x1408f86f8: shr rdi, 0x20
    rdi = t27;

    // 0x1408f86fc: shr rdi, cl
    rdi = t28;

    // 0x1408f8709: mov r11, rbx
    r11 = v5604;

    // 0x1408f870c: xor r11, r10
    r11 = t29;

    // 0x1408f870f: imul r11, r10
    r11 = t30;

    // 0x1408f8713: mov rcx, r11
    rcx = v5655;

    // 0x1408f8716: shr rcx, 0x3c
    rcx = t31;

    // 0x1408f871a: mov rdx, r11
    rdx = v5655;

    // 0x1408f871d: shr rdx, 0x20
    rdx = t32;

    // 0x1408f8721: shr rdx, cl
    rdx = t33;

    // 0x1408f8724: xor rdi, r9
    rdi = t34;

    // 0x1408f8727: imul rdi, rax
    rdi = t35;

    // 0x1408f872b: xor rdx, r11
    rdx = t36;

    // 0x1408f872e: imul rdx, r10
    rdx = t37;

    // 0x1408f8732: xor rdi, rdx
    rdi = t38;

    // 0x1408f873f: add rax, rdi
    rax = t39;

    // 0x1408f874c: mov r9, rbx
    r9 = v5604;

    // 0x1408f874f: xor r9, rdi
    r9 = t40;

    // 0x1408f8752: imul r9, rdi
    r9 = t41;

    // 0x1408f8756: mov rcx, r9
    rcx = v5734;

    // 0x1408f8759: shr rcx, 0x3c
    rcx = t42;

    // 0x1408f875d: mov r10, r9
    r10 = v5734;

    // 0x1408f8760: shr r10, 0x20
    r10 = t43;

    // 0x1408f8764: shr r10, cl
    r10 = t44;

    // 0x1408f8767: xor r10, r9
    r10 = t45;

    // 0x1408f876a: imul r10, rdi
    r10 = t46;

    // 0x1408f876e: xor r10, rdx
    r10 = t47;

    // 0x1408f877b: xor r9, r10
    r9 = t48;

    // 0x1408f8788: mov r10, rbx
    r10 = v5604;

    // 0x1408f878b: xor r10, rdi
    r10 = t49;

    // 0x1408f878e: imul r10, rdi
    r10 = t50;

    // 0x1408f8792: mov rcx, r10
    rcx = v5801;

    // 0x1408f8795: shr rcx, 0x3c
    rcx = t51;

    // 0x1408f8799: mov r11, r10
    r11 = v5801;

    // 0x1408f879c: shr r11, 0x20
    r11 = t52;

    // 0x1408f87a0: shr r11, cl
    r11 = t53;

    // 0x1408f87a3: xor r11, r10
    r11 = t54;

    // 0x1408f87a6: imul r11, rdi
    r11 = t55;

    // 0x1408f87aa: xor r11, rdx
    r11 = t56;

    // 0x1408f87b7: xor rcx, r11
    rcx = t57;

    // 0x1408f87bc: or rcx, r9
    rcx = t58;

    // 0x1408f87bf: sete dil
    rdi = t59;

    // 0x1408f87cd: mov r10, rbx
    r10 = v5604;

    // 0x1408f87d0: xor r10, r9
    r10 = t60;

    // 0x1408f87d3: imul r10, r9
    r10 = t61;

    // 0x1408f87d7: mov rcx, r10
    rcx = v5884;

    // 0x1408f87da: shr rcx, 0x3c
    rcx = t62;

    // 0x1408f87de: mov r11, r10
    r11 = v5884;

    // 0x1408f87e1: shr r11, 0x20
    r11 = t63;

    // 0x1408f87e5: shr r11, cl
    r11 = t64;

    // 0x1408f87e8: xor r11, r10
    r11 = t65;

    // 0x1408f87eb: imul r11, r9
    r11 = t66;

    // 0x1408f87ef: xor r11, rdx
    r11 = t67;

    // 0x1408f8801: sete dl
    rdx = t68;

    // 0x1408f8804: mov r11, rdx
    r11 = v5948;

    // 0x1408f8811: mov r10, rbx
    r10 = v5604;

    // 0x1408f8814: xor r10, r9
    r10 = t69;

    // 0x1408f8817: imul r10, r9
    r10 = t70;

    // 0x1408f881b: mov rcx, r10
    rcx = v5963;

    // 0x1408f881e: shr rcx, 0x3c
    rcx = t71;

    // 0x1408f8822: mov rdx, r10
    rdx = v5963;

    // 0x1408f8825: shr rdx, 0x20
    rdx = t72;

    // 0x1408f8829: shr rdx, cl
    rdx = t73;

    // 0x1408f883a: and r11d, edi
    r11 = t74;

    // 0x1408f8841: xor rdx, r10
    rdx = t75;

    // 0x1408f8844: imul rdx, r9
    rdx = t76;

    // 0x1408f8852: mov r8, rbx
    r8 = v5604;

    // 0x1408f8855: xor r8, rdi
    r8 = t77;

    // 0x1408f8858: imul r8, rdi
    r8 = t78;

    // 0x1408f885c: mov rcx, r8
    rcx = v6046;

    // 0x1408f885f: shr rcx, 0x3c
    rcx = t79;

    // 0x1408f8863: mov rsi, r8
    rsi = v6046;

    // 0x1408f8866: shr rsi, 0x20
    rsi = t80;

    // 0x1408f886a: shr rsi, cl
    rsi = t81;

    // 0x1408f886d: xor rsi, r8
    rsi = t82;

    // 0x1408f8870: imul rsi, rdi
    rsi = t83;

    // 0x1408f8874: xor rsi, rdx
    rsi = t84;

    // 0x1408f8881: mov r8, rbx
    r8 = v5604;

    // 0x1408f8884: xor r8, rdi
    r8 = t85;

    // 0x1408f8887: imul r8, rdi
    r8 = t86;

    // 0x1408f888b: mov rcx, r8
    rcx = v6104;

    // 0x1408f888e: shr rcx, 0x3c
    rcx = t87;

    // 0x1408f8892: mov r9, r8
    r9 = v6104;

    // 0x1408f8895: shr r9, 0x20
    r9 = t88;

    // 0x1408f8899: shr r9, cl
    r9 = t89;

    // 0x1408f88a6: xor rcx, rsi
    rcx = t90;

    // 0x1408f88a9: xor r9, r8
    r9 = t91;

    // 0x1408f88ac: imul r9, rdi
    r9 = t92;

    // 0x1408f88b0: xor r9, rdx
    r9 = t93;

    // 0x1408f88bd: xor rsi, r9
    rsi = t94;

    // 0x1408f88c0: or rsi, rcx
    rsi = t95;

    // 0x1408f88cd: mov r8, rbx
    r8 = v5604;

    // 0x1408f88d0: xor r8, rdi
    r8 = t96;

    // 0x1408f88d3: imul r8, rdi
    r8 = t97;

    // 0x1408f88d7: mov rcx, r8
    rcx = v6187;

    // 0x1408f88da: shr rcx, 0x3c
    rcx = t98;

    // 0x1408f88de: mov r9, r8
    r9 = v6187;

    // 0x1408f88e1: shr r9, 0x20
    r9 = t99;

    // 0x1408f88e5: shr r9, cl
    r9 = t100;

    // 0x1408f88e8: xor r9, r8
    r9 = t101;

    // 0x1408f88eb: imul r9, rdi
    r9 = t102;

    // 0x1408f88ef: xor r9, rdx
    r9 = t103;

    // 0x1408f88fc: xor rcx, r9
    rcx = t104;

    // 0x1408f88ff: imul rax, r11
    rax = t105;

    // 0x1408f8903: or rcx, rsi
    rcx = t106;

    // 0x1408f890b: setne cl
    rcx = t107;

    // 0x1408f890e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2908;

    // 0x1408f8912: and ecx, esi
    rcx = t108;

    // 0x1408f8914: mov rdi, rcx
    rdi = v6261;

    // 0x1408f8925: xor r15, rdx
    r15 = v6281;

    // 0x1408f892c: mov rcx, r15
    rcx = v6290;

    // 0x1408f8933: mov r9, r15
    r9 = v6290;

    // 0x1408f893d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4583;

    // 0x1408f8961: sub rsi, rax
    rsi = t109;

    // 0x1408f8964: imul rsi, rdi
    rsi = t110;

    // 0x1408f8968: add rsi, rax
    rsi = t111;

    // 0x1408f896b: mov rax, r9
    rax = v6350;

    // 0x1408f896e: sub rax, rsi
    rax = t112;

    // 0x1408f897b: add r11, rax
    r11 = t113;

    // 0x1408f8988: mov rdi, rbx
    rdi = v5604;

    // 0x1408f898b: xor rdi, rax
    rdi = t114;

    // 0x1408f898e: imul rdi, rax
    rdi = t115;

    // 0x1408f8992: mov rcx, rdi
    rcx = v6421;

    // 0x1408f8995: shr rcx, 0x3c
    rcx = t116;

    // 0x1408f8999: mov rdx, rdi
    rdx = v6421;

    // 0x1408f899c: shr rdx, 0x20
    rdx = t117;

    // 0x1408f89a0: shr rdx, cl
    rdx = t118;

    // 0x1408f89a7: add r11, rsi
    r11 = v6382;

    // 0x1408f89aa: xor rdx, rdi
    rdx = t119;

    // 0x1408f89ad: imul rdx, rax
    rdx = t120;

    // 0x1408f89bb: mov rdi, rbx
    rdi = v5604;

    // 0x1408f89be: xor rdi, rsi
    rdi = t121;

    // 0x1408f89c1: imul rdi, rsi
    rdi = t122;

    // 0x1408f89c5: mov rcx, rdi
    rcx = v6484;

    // 0x1408f89c8: shr rcx, 0x3c
    rcx = t123;

    // 0x1408f89cc: mov rax, rdi
    rax = v6484;

    // 0x1408f89cf: shr rax, 0x20
    rax = t124;

    // 0x1408f89d3: shr rax, cl
    rax = t125;

    // 0x1408f89d6: xor rax, rdi
    rax = t126;

    // 0x1408f89d9: imul rax, rsi
    rax = t127;

    // 0x1408f89dd: xor rdx, rax
    rdx = t128;

    // 0x1408f89ea: mov rdi, rbx
    rdi = v5604;

    // 0x1408f89ed: xor rdi, rsi
    rdi = t129;

    // 0x1408f89f0: imul rdi, rsi
    rdi = t130;

    // 0x1408f89f4: mov rcx, rdi
    rcx = v6542;

    // 0x1408f89f7: shr rcx, 0x3c
    rcx = t131;

    // 0x1408f89fb: mov r8, rdi
    r8 = v6542;

    // 0x1408f89fe: shr r8, 0x20
    r8 = t132;

    // 0x1408f8a02: shr r8, cl
    r8 = t133;

    // 0x1408f8a0f: xor rcx, rdx
    rcx = t134;

    // 0x1408f8a12: xor r8, rdi
    r8 = t135;

    // 0x1408f8a15: imul r8, rsi
    r8 = t136;

    // 0x1408f8a19: xor r8, rax
    r8 = t137;

    // 0x1408f8a26: xor rdx, r8
    rdx = t138;

    // 0x1408f8a29: mov rsi, r12
    rsi = v5588;

    // 0x1408f8a2e: mov r10, qword ptr [rbp - 0x38]
    r10 = v2805;

    // 0x1408f8a43: sub r8, r11
    r8 = t139;

    // 0x1408f8a46: imul r8, rdi
    r8 = v6633;

    // 0x1408f8a4a: mov r9, r8
    r9 = v6641;

    // 0x1408f8a4d: or rdx, rcx
    rdx = t140;

    // 0x1408f8a50: sete dl
    rdx = t141;

    // 0x1408f8a53: and dl, sil
    rdx = t142;

    // 0x1408f8a60: mov rdi, rbx
    rdi = v5604;

    // 0x1408f8a63: xor rdi, rsi
    rdi = t143;

    // 0x1408f8a66: imul rdi, rsi
    rdi = t144;

    // 0x1408f8a6a: mov rcx, rdi
    rcx = v6674;

    // 0x1408f8a6d: shr rcx, 0x3c
    rcx = t145;

    // 0x1408f8a71: mov r8, rdi
    r8 = v6674;

    // 0x1408f8a74: shr r8, 0x20
    r8 = t146;

    // 0x1408f8a78: shr r8, cl
    r8 = t147;

    // 0x1408f8a7b: xor r8, rdi
    r8 = t148;

    // 0x1408f8a7e: imul r8, rsi
    r8 = t149;

    // 0x1408f8a82: xor r8, rax
    r8 = t150;

    // 0x1408f8a97: sete sil
    rsi = t151;

    // 0x1408f8a9b: movzx ecx, dl
    rcx = t152;

    // 0x1408f8a9e: and esi, ecx
    rsi = t153;

    // 0x1408f8aa0: mov r14, rsi
    r14 = v6740;

    // 0x1408f8ab1: mov rsi, rbx
    rsi = v5604;

    // 0x1408f8ab4: xor rsi, rdx
    rsi = t154;

    // 0x1408f8ab7: imul rsi, rdx
    rsi = t155;

    // 0x1408f8abb: mov rcx, rsi
    rcx = v6771;

    // 0x1408f8abe: shr rcx, 0x3c
    rcx = t156;

    // 0x1408f8ac2: mov r15, rsi
    r15 = v6771;

    // 0x1408f8ac5: shr r15, 0x20
    r15 = t157;

    // 0x1408f8ac9: shr r15, cl
    r15 = t158;

    // 0x1408f8acc: xor r15, rsi
    r15 = t159;

    // 0x1408f8acf: imul r15, rdx
    r15 = t160;

    // 0x1408f8ad3: xor r15, rax
    r15 = t161;

    // 0x1408f8ad6: mov rax, r15
    rax = v6811;

    // 0x1408f8ad9: sub rax, r11
    rax = t162;

    // 0x1408f8adc: sub rax, r9
    rax = t163;

    // 0x1408f8adf: mov r13, r9
    r13 = v6645;

    // 0x1408f8af0: add r12, rax
    r12 = t164;

    // 0x1408f8afd: mov r9, qword ptr [rbp - 0x68]
    r9 = v3647;

    // 0x1408f8b01: mov rdx, r9
    rdx = v6861;

    // 0x1408f8b04: xor rdx, rsi
    rdx = v6859;

    // 0x1408f8b0b: mov rcx, rdx
    rcx = v6872;

    // 0x1408f8b12: mov rax, rdx
    rax = v6872;

    // 0x1408f8b19: shr rax, cl
    rax = v6887;

    // 0x1408f8b29: mov rbx, r9
    rbx = v6861;

    // 0x1408f8b2c: xor rbx, r8
    rbx = v6908;

    // 0x1408f8b33: mov rcx, rbx
    rcx = v6919;

    // 0x1408f8b3a: mov rdi, rbx
    rdi = v6919;

    // 0x1408f8b5c: mov r8, r9
    r8 = v6861;

    // 0x1408f8b5f: xor r8, rsi
    r8 = v6970;

    // 0x1408f8b66: mov rcx, r8
    rcx = v6981;

    // 0x1408f8b6d: mov rbx, r8
    rbx = v6981;

    // 0x1408f8b9b: or r8, rcx
    r8 = v7012;

    // 0x1408f8ba8: mov rsi, r9
    rsi = v6861;

    // 0x1408f8bab: xor rsi, rax
    rsi = v7053;

    // 0x1408f8bb2: mov rcx, rsi
    rcx = v7064;

    // 0x1408f8bb9: mov rbx, rsi
    rbx = v7064;

    // 0x1408f8bda: imul r12, r14
    r12 = t165;

    // 0x1408f8be2: mov rax, qword ptr [rbp - 0x30]
    rax = v3437;

    // 0x1408f8beb: lea r10, [r12 + r13]
    r10 = t166;

    // 0x1408f8bef: add r10, r11
    r10 = t167;

    // 0x1408f8bfc: sub rsi, r10
    rsi = t168;

    // 0x1408f8c0d: or rcx, r8
    rcx = v7046;

    // 0x1408f8c1d: mov r12, r9
    r12 = v6861;

    // 0x1408f8c20: xor r12, r14
    r12 = v7192;

    // 0x1408f8c27: mov rcx, r12
    rcx = v7203;

    // 0x1408f8c2e: mov r8, r12
    r8 = v7203;

    // 0x1408f8c42: mov rdx, r9
    rdx = v6861;

    // 0x1408f8c45: xor rdx, r13
    rdx = v7232;

    // 0x1408f8c4c: mov rcx, rdx
    rcx = v7243;

    // 0x1408f8c53: mov rax, rdx
    rax = v7243;

    // 0x1408f8c85: mov rdx, r9
    rdx = v6861;

    // 0x1408f8c88: xor rdx, rax
    rdx = v7310;

    // 0x1408f8c8f: mov rcx, rdx
    rcx = v7321;

    // 0x1408f8c96: mov r13, rdx
    r13 = v7321;

    // 0x1408f8cc1: mov rdx, r9
    rdx = v6861;

    // 0x1408f8cc4: xor rdx, rax
    rdx = v7377;

    // 0x1408f8ccb: mov rcx, rdx
    rcx = v7388;

    // 0x1408f8cd2: mov r13, rdx
    r13 = v7388;

    // 0x1408f8cd9: shr r13, cl
    r13 = v7403;

    // 0x1408f8d08: xor r9, rdx
    r9 = v7467;

    // 0x1408f8d0f: mov rcx, r9
    rcx = v7476;

    // 0x1408f8d16: mov rbx, r9
    rbx = v7476;

    // 0x1408f8d19: mov r8, r9
    r8 = v7476;

    // 0x1408f8d29: mov r9, rax
    r9 = v7509;

    // 0x1408f8d3d: mov rax, rbx
    rax = v7540;

    // 0x1408f8d40: sub rax, r11
    rax = t169;

    // 0x1408f8d43: sub rax, qword ptr [rbp - 0x78]
    rax = t170;

    // 0x1408f8d47: sub rax, qword ptr [rbp - 8]
    rax = t171;

    // 0x1408f8d4b: sub rax, rsi
    rax = v7565;

    // 0x1408f8d58: add rcx, rax
    rcx = t172;

    // 0x1408f8d5b: add r10, qword ptr [rbp - 0xb0]
    r10 = t173;

    // 0x1408f8d62: add r10, rsi
    r10 = v7591;

    // 0x1408f8d65: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x1408f8d76: imul eax, dword ptr [rbp - 0x70]
    rax = t174;

    // 0x1408f8d83: add eax, edx
    rax = t175;

    // 0x1408f8d85: add eax, 0x1982e98f
    rax = t176;

    // 0x1408f8d8e: rol eax, 4
    rax = t177;

    // 0x1408f8d91: add r10, rcx
    r10 = v7599;

    // 0x1408f8d9e: imul rdx, rax
    rdx = t178;

    // 0x1408f8da2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3662;

    // 0x1408f8da9: sub rdx, rcx
    rdx = v7677;

    // 0x1408f8dac: mov r14, qword ptr [rbp - 0x80]
    r14 = v6261;

    // 0x1408f8db0: imul rdx, r14
    rdx = t179;

    // 0x1408f8dc1: add rdx, rcx
    rdx = v7693;

    // 0x1408f8dc8: sub rax, rdx
    rax = t180;

    // 0x1408f8dd5: add rcx, rax
    rcx = t181;

    // 0x1408f8dd8: mov r13, rcx
    r13 = v7735;

    // 0x1408f8de5: mov r12, qword ptr [rbp - 0x28]
    r12 = v3075;

    // 0x1408f8e0c: imul rax, r14
    rax = t182;

    // 0x1408f8e10: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5133;

    // 0x1408f8e14: sub rcx, rax
    rcx = t183;

    // 0x1408f8e17: mov rdi, rax
    rdi = v7777;

    // 0x1408f8e24: add rax, rcx
    rax = t184;

    // 0x1408f8e27: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5562;

    // 0x1408f8e2b: add rdx, rcx
    rdx = t185;

    // 0x1408f8e2e: add r9, rcx
    r9 = v7783;

    // 0x1408f8e31: add r8, rcx
    r8 = v7783;

    // 0x1408f8e34: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6321;

    // 0x1408f8e3c: add rdi, rax
    rdi = v7791;

    // 0x1408f8e43: sub rdx, rax
    rdx = v7805;

    // 0x1408f8e46: sub r9, rax
    r9 = v7813;

    // 0x1408f8e4d: sub r8, rax
    r8 = v7821;

    // 0x1408f8e66: sub r15, rax
    r15 = v6811;

    // 0x1408f8e73: add r11, r15
    r11 = t186;

    // 0x1408f8e76: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6740;

    // 0x1408f8e7a: imul r11, rsi
    r11 = t187;

    // 0x1408f8e7e: add r11, rax
    r11 = v7934;

    // 0x1408f8e8b: sub rax, r11
    rax = t188;

    // 0x1408f8e8e: mov r8, qword ptr [rbp - 0x88]
    r8 = v7166;

    // 0x1408f8e9d: sub rbx, r11
    rbx = t189;

    // 0x1408f8ea0: sub rbx, rax
    rbx = v7973;

    // 0x1408f8ead: add rax, rbx
    rax = t190;

    // 0x1408f8ebe: lea rax, [r15 + r10]
    rax = t191;

    // 0x1408f8ec2: add rax, 0xe12a4
    rax = t192;

    // 0x1408f8edd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6006;

    // 0x1408f8ee1: imul r10, rdi
    r10 = t193;

    // 0x1408f8ee5: add r15, r10
    r15 = t194;

    // 0x1408f8ee8: imul r15, r14
    r15 = t195;

    // 0x1408f8ef0: mov rax, rcx
    rax = v7829;

    // 0x1408f8efb: sub r10, r15
    r10 = t196;

    // 0x1408f8f08: add rcx, r10
    rcx = t197;

    // 0x1408f8f13: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3101;

    // 0x1408f8f1a: sub r9, qword ptr [rbp - 0x70]
    r9 = t198;

    // 0x1408f8f1e: sub r9, r13
    r9 = v8124;

    // 0x1408f8f21: mov rax, qword ptr [rbp - 0x10]
    rax = v6613;

    // 0x1408f8f25: imul r9, rax
    r9 = v8132;

    // 0x1408f8f29: imul rdx, rax
    rdx = v7854;

    // 0x1408f8f2d: mov r14, rdx
    r14 = v8146;

    // 0x1408f8f3a: imul rdi, r13
    rdi = t199;

    // 0x1408f8f3e: sub r10, rcx
    r10 = v8089;

    // 0x1408f8f41: add r13, r10
    r13 = t200;

    // 0x1408f8f44: imul r13, rax
    r13 = v8166;

    // 0x1408f8f48: sub r10, r13
    r10 = t201;

    // 0x1408f8f55: add rax, r10
    rax = t202;

    // 0x1408f8f58: imul rax, rsi
    rax = t203;

    // 0x1408f8f60: sub r10, rax
    r10 = t204;

    // 0x1408f8f6d: add rax, r10
    rax = t205;

    // 0x1408f8f78: sub r10, rax
    r10 = v8211;

    // 0x1408f8f85: add rdx, r10
    rdx = t206;

    // 0x1408f8f92: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x1408f8fb1: mov rax, r14
    rax = v8150;

    // 0x1408f8fb8: mov r10, qword ptr [rbp - 8]
    r10 = v7862;

    // 0x1408f8fbc: sub r10, r14
    r10 = t207;

    // 0x1408f8fbf: imul r10, rsi
    r10 = t208;

    // 0x1408f8fc7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7881;

    // 0x1408f8fcb: sub rsi, r14
    rsi = t209;

    // 0x1408f8fce: sub rsi, r10
    rsi = t210;

    // 0x1408f8fd9: mov r14, r8
    r14 = v7956;

    // 0x1408f8fdc: sub r12, qword ptr [rbp - 0x68]
    r12 = t211;

    // 0x1408f8fe0: sub r12, rax
    r12 = t212;

    // 0x1408f8fe3: sub r12, r10
    r12 = t213;

    // 0x1408f8fe6: sub r12, rsi
    r12 = v8386;

    // 0x1408f8fe9: mov rax, qword ptr [rbp - 0xc8]
    rax = v7509;

    // 0x1408f8ffa: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3407;

    // 0x1408f9001: or rbx, rcx
    rbx = v8417;

    // 0x1408f9004: or rbx, rax
    rbx = v8419;

    // 0x1408f9007: mov r8, qword ptr [rbp - 0x28]
    r8 = v7991;

    // 0x1408f901b: or rax, r14
    rax = v8368;

    // 0x1408f901e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2844;

    // 0x1408f9025: or r10, rcx
    r10 = v8410;

    // 0x1408f9028: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3088;

    // 0x1408f902f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3662;

    // 0x1408f9036: sub r8, r14
    r8 = t214;

    // 0x1408f903d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6740;

    // 0x1408f9041: or r10, rdx
    r10 = v8497;

    // 0x1408f9044: or r10, rax
    r10 = v8499;

    // 0x1408f9047: or rax, rdx
    rax = v8497;

    // 0x1408f904a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2983;

    // 0x1408f9051: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7706;

    // 0x1408f9055: sub rdx, rsi
    rdx = t215;

    // 0x1408f9058: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8074;

    // 0x1408f905c: sub rdx, rcx
    rdx = v8524;

    // 0x1408f905f: sub rdx, r9
    rdx = t216;

    // 0x1408f9062: imul rdx, rax
    rdx = t217;

    // 0x1408f9066: add rcx, rsi
    rcx = v8522;

    // 0x1408f9069: add rcx, r9
    rcx = t218;

    // 0x1408f906c: add rcx, rdx
    rcx = t219;

    // 0x1408f906f: mov rax, rcx
    rax = v8570;

    // 0x1408f9072: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x1408f9079: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8014;

    // 0x1408f9084: mov rax, qword ptr [rbp - 0x60]
    rax = v5086;

    // 0x1408f9088: add rax, qword ptr [rbp - 0x68]
    rax = t220;

    // 0x1408f908c: add rax, qword ptr [rbp - 0x48]
    rax = t221;

    // 0x1408f9090: add rax, qword ptr [rbp - 8]
    rax = t222;

    // 0x1408f9094: add rax, qword ptr [rbp - 0x30]
    rax = v8624;

    // 0x1408f9098: add r12, rax
    r12 = v8632;

    // 0x1408f90a2: add r8, r14
    r8 = v8481;

    // 0x1408f90ac: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3101;

    // 0x1408f90b3: sub rdx, r15
    rdx = t223;

    // 0x1408f90c0: add rax, rdx
    rax = t224;

    // 0x1408f90c3: imul rbx, rax
    rbx = v8690;

    // 0x1408f90d4: add rax, rbx
    rax = t225;

    // 0x1408f90de: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3114;

    // 0x1408f90e5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8275;

    // 0x1408f90ec: sub rdx, r8
    rdx = t226;

    // 0x1408f90f9: add rax, rdx
    rax = t227;

    // 0x1408f90fc: imul r10, rax
    r10 = t228;

    // 0x1408f910d: add rax, r10
    rax = v8753;

    // 0x1408f9117: add r11, qword ptr [rbp - 0xb0]
    r11 = t229;

    // 0x1408f911e: add r11, qword ptr [rbp - 0x58]
    r11 = v8786;

    // 0x1408f912c: add rax, r11
    rax = t230;

    // 0x1408f912f: add rax, qword ptr [rbp - 0x28]
    rax = v8804;

    // 0x1408f913a: add rdi, qword ptr [rbp - 0xa8]
    rdi = t231;

    // 0x1408f9141: add rdi, qword ptr [rbp - 0x18]
    rdi = t232;

    // 0x1408f9145: add rdi, qword ptr [rbp - 0x20]
    rdi = v8839;

    // 0x1408f9149: add rdi, r13
    rdi = t233;

    // 0x1408f914c: add rdi, qword ptr [rbp - 0x50]
    rdi = t234;

    // 0x1408f9150: add rdi, qword ptr [rbp - 0x10]
    rdi = v8863;

    // 0x1408f9154: add rdi, qword ptr [rbp - 0x38]
    rdi = v8871;

    // 0x1408f9162: add rax, rdi
    rax = t235;

    // 0x1408f9165: add rax, rcx
    rax = t236;

    // 0x1408f9168: mov r12, rsi
    r12 = v8580;

    // 0x1408f9172: pop rbp
    rbp = v2057;

    // 0x1403bbab9: mov rsp, r12
    rsp = v8905;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8578;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8640;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8659;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8712;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v8767;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bbac9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140409f23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428ec85a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428ec86b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408f7e85: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408f7e94: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x32;
    *(uint8_t*)0x7fff001fed86 = 0x68;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0x76;
    *(uint8_t*)0x7fff001fed82 = 0x46;
    *(uint8_t*)0x7fff001fed81 = 0x9d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1408f7ea3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1408f7ec0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2c2cf5de4c48b635;

    // 0x1408f7ec6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1408f7ed9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2c2cf5de4c48b636;

    // 0x1408f7ee2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1408f7efa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4711446d169c8666;

    // 0x1408f7f00: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2908;

    // 0x1408f7f0e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4711446d169c8665;

    // 0x1408f7f1b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2889;

    // 0x1408f7f22: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2946;

    // 0x1408f7f3b: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t321;
    *(uint8_t*)0x7fff001fed9e = t322;
    *(uint8_t*)0x7fff001fed9d = t323;
    *(uint8_t*)0x7fff001fed9c = t324;
    *(uint8_t*)0x7fff001fed9b = t325;
    *(uint8_t*)0x7fff001fed9a = t326;
    *(uint8_t*)0x7fff001fed99 = t327;
    *(uint64_t*)0x7fff001fed98 = v2983;

    // 0x1408f7f52: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1408f7f5e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t328;
    *(uint8_t*)0x7fff001fede6 = t329;
    *(uint8_t*)0x7fff001fede5 = t330;
    *(uint8_t*)0x7fff001fede4 = t331;
    *(uint8_t*)0x7fff001fede3 = t332;
    *(uint8_t*)0x7fff001fede2 = t333;
    *(uint8_t*)0x7fff001fede1 = t334;
    *(uint64_t*)0x7fff001fede0 = v3036;

    // 0x1408f7f6a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t335;
    *(uint8_t*)0x7fff001fedae = t336;
    *(uint8_t*)0x7fff001fedad = t337;
    *(uint8_t*)0x7fff001fedac = t338;
    *(uint8_t*)0x7fff001fedab = t339;
    *(uint8_t*)0x7fff001fedaa = t340;
    *(uint8_t*)0x7fff001feda9 = t341;
    *(uint64_t*)0x7fff001feda8 = v3049;

    // 0x1408f7f79: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x1408f7f88: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3075;

    // 0x1408f7f94: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v3088;

    // 0x1408f7fa3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v3101;

    // 0x1408f7fb2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v3114;

    // 0x1408f8008: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1408f800d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8036: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f803f: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8077: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3003;

    // 0x1408f808c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc22a550788f018a3;

    // 0x1408f8093: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3407;

    // 0x1408f80a7: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc22a550788f018a4;

    // 0x1408f80b1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3439;

    // 0x1408f8153: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3437;

    // 0x1408f816a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3647;

    // 0x1408f8189: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3662;

    // 0x1408f8196: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81b5: cmp dword ptr [rbp - 0x20], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81be: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f81e3: imul edi, dword ptr [rbp - 0x98], 0xe87f1127
    *(bytes<0>*)<sym> = t363;

    // 0x1408f820e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3888;

    // 0x1408f8219: and edx, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x1408f821b: and esi, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x1408f821d: and r15d, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x1408f822c: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t365;
    *(uint8_t*)0x7fff001fedc6 = t366;
    *(uint8_t*)0x7fff001fedc5 = t367;
    *(uint8_t*)0x7fff001fedc4 = t368;
    *(uint8_t*)0x7fff001fedc3 = t369;
    *(uint8_t*)0x7fff001fedc2 = t370;
    *(uint8_t*)0x7fff001fedc1 = t371;
    *(uint64_t*)0x7fff001fedc0 = v3843;

    // 0x1408f8230: shr eax, 0xe
    *(bytes<0>*)<sym> = t372;

    // 0x1408f8237: and eax, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1408f8243: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f824d: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f825a: and esi, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1408f8262: and ebx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x1408f8264: shl edi, 0xe
    *(bytes<0>*)<sym> = t375;

    // 0x1408f8267: or edi, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x1408f8270: shr r15d, 0x1c
    *(bytes<0>*)<sym> = t377;

    // 0x1408f8278: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8281: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8291: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f829d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f82b9: movzx eax, r15b
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x1408f82bd: shl eax, 0x1c
    *(bytes<0>*)<sym> = t380;

    // 0x1408f82c0: and edi, 0xfffffff
    *(bytes<0>*)<sym> = t381;

    // 0x1408f82c6: or edi, eax
    *(bytes<0>*)<sym> = t382;

    // 0x1408f83a3: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4406;

    // 0x1408f83f5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7865ab832ef2bc90;

    // 0x1408f8409: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4583;

    // 0x1408f841f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4625;

    // 0x1408f8560: cmp rsi, rbx
    *(bytes<0>*)<sym> = v4995;

    // 0x1408f8569: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8572: mov dword ptr [rax + r11], edi
    *(uint8_t*)0x7fff001fed7b = t383;
    *(uint8_t*)0x7fff001fed7a = t384;
    *(uint8_t*)0x7fff001fed79 = t385;
    *(uint32_t*)0x7fff001fed78 = v4240;

    // 0x1408f85ab: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x10;
    *(uint8_t*)0x7fff001fedd6 = 0x3c;
    *(uint8_t*)0x7fff001fedd5 = 0x1a;
    *(uint8_t*)0x7fff001fedd4 = 0xe4;
    *(uint8_t*)0x7fff001fedd3 = 0x31;
    *(uint8_t*)0x7fff001fedd2 = 0x3b;
    *(uint8_t*)0x7fff001fedd1 = 0xca;
    *(uint64_t*)0x7fff001fedd0 = v5086;

    // 0x1408f85b2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5133;

    // 0x1408f85ed: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0x74;
    *(uint8_t*)0x7fff001fed7d = 0xb5;
    *(uint8_t*)0x7fff001fed7c = 0x8c;
    *(uint8_t*)0x7fff001fed7b = 0x5f;
    *(uint8_t*)0x7fff001fed7a = 0x8d;
    *(uint8_t*)0x7fff001fed79 = 0x45;
    *(uint64_t*)0x7fff001fed78 = v4661;

    // 0x1408f863c: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8643: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x33a131;

    // 0x1408f8682: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f8692: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408f869f: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x2883bd;

    // 0x1408f86c1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5562;

    // 0x1408f87fe: cmp r11, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1408f8836: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001ff00f = t387;
    *(uint8_t*)0x7fff001ff00e = t388;
    *(uint8_t*)0x7fff001ff00d = t389;
    *(uint8_t*)0x7fff001ff00c = t390;
    *(uint8_t*)0x7fff001ff00b = t391;
    *(uint8_t*)0x7fff001ff00a = t392;
    *(uint8_t*)0x7fff001ff009 = t393;
    *(uint64_t*)0x7fff001ff008 = v5594;

    // 0x1408f883a: and r11d, edi
    *(bytes<0>*)<sym> = t394;

    // 0x1408f883d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t395;
    *(uint8_t*)0x7fff001fede6 = t396;
    *(uint8_t*)0x7fff001fede5 = t397;
    *(uint8_t*)0x7fff001fede4 = t398;
    *(uint8_t*)0x7fff001fede3 = t399;
    *(uint8_t*)0x7fff001fede2 = t400;
    *(uint8_t*)0x7fff001fede1 = t401;
    *(uint64_t*)0x7fff001fede0 = v6006;

    // 0x1408f8912: and ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x1408f8917: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v6261;

    // 0x1408f8944: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6321;

    // 0x1408f8953: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6350;

    // 0x1408f8a35: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6613;

    // 0x1408f8a8f: cmp r8, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1408f8a9b: movzx ecx, dl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x1408f8a9e: and esi, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x1408f8aa3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t414;
    *(uint8_t*)0x7fff001fedf6 = t415;
    *(uint8_t*)0x7fff001fedf5 = t416;
    *(uint8_t*)0x7fff001fedf4 = t417;
    *(uint8_t*)0x7fff001fedf3 = t418;
    *(uint8_t*)0x7fff001fedf2 = t419;
    *(uint8_t*)0x7fff001fedf1 = t420;
    *(uint64_t*)0x7fff001fedf0 = v6740;

    // 0x1408f8ae2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t421;
    *(uint8_t*)0x7fff001fedbe = t422;
    *(uint8_t*)0x7fff001fedbd = t423;
    *(uint8_t*)0x7fff001fedbc = t424;
    *(uint8_t*)0x7fff001fedbb = t425;
    *(uint8_t*)0x7fff001fedba = t426;
    *(uint8_t*)0x7fff001fedb9 = t427;
    *(uint64_t*)0x7fff001fedb8 = v6645;

    // 0x1408f8bde: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t428;
    *(uint8_t*)0x7fff001fee2e = t429;
    *(uint8_t*)0x7fff001fee2d = t430;
    *(uint8_t*)0x7fff001fee2c = t431;
    *(uint8_t*)0x7fff001fee2b = t432;
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee29 = t434;
    *(uint64_t*)0x7fff001fee28 = v7120;

    // 0x1408f8c02: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7166;

    // 0x1408f8d2c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7509;

    // 0x1408f8d76: imul eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t435;

    // 0x1408f8d83: add eax, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1408f8d85: add eax, 0x1982e98f
    *(bytes<0>*)<sym> = t437;

    // 0x1408f8dc4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t438;
    *(uint8_t*)0x7fff001fedc6 = t439;
    *(uint8_t*)0x7fff001fedc5 = t440;
    *(uint8_t*)0x7fff001fedc4 = t441;
    *(uint8_t*)0x7fff001fedc3 = t442;
    *(uint8_t*)0x7fff001fedc2 = t443;
    *(uint8_t*)0x7fff001fedc1 = t444;
    *(uint64_t*)0x7fff001fedc0 = v7706;

    // 0x1408f8e3f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t445;
    *(uint8_t*)0x7fff001fedce = t446;
    *(uint8_t*)0x7fff001fedcd = t447;
    *(uint8_t*)0x7fff001fedcc = t448;
    *(uint8_t*)0x7fff001fedcb = t449;
    *(uint8_t*)0x7fff001fedca = t450;
    *(uint8_t*)0x7fff001fedc9 = t451;
    *(uint64_t*)0x7fff001fedc8 = v7835;

    // 0x1408f8e49: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v7862;

    // 0x1408f8e50: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t459;
    *(uint8_t*)0x7fff001fee06 = t460;
    *(uint8_t*)0x7fff001fee05 = t461;
    *(uint8_t*)0x7fff001fee04 = t462;
    *(uint8_t*)0x7fff001fee03 = t463;
    *(uint8_t*)0x7fff001fee02 = t464;
    *(uint8_t*)0x7fff001fee01 = t465;
    *(uint64_t*)0x7fff001fee00 = v7881;

    // 0x1408f8e99: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7958;

    // 0x1408f8eb0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v7991;

    // 0x1408f8ec8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t473;
    *(uint8_t*)0x7fff001fedbe = t474;
    *(uint8_t*)0x7fff001fedbd = t475;
    *(uint8_t*)0x7fff001fedbc = t476;
    *(uint8_t*)0x7fff001fedbb = t477;
    *(uint8_t*)0x7fff001fedba = t478;
    *(uint8_t*)0x7fff001fedb9 = t479;
    *(uint64_t*)0x7fff001fedb8 = v8014;

    // 0x1408f8eec: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v8057;

    // 0x1408f8ef7: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8074;

    // 0x1408f8f0f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8107;

    // 0x1408f8f5c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v8196;

    // 0x1408f8f74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8229;

    // 0x1408f8fa6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xdb;
    *(uint8_t*)0x7fff001fed76 = 0x30;
    *(uint8_t*)0x7fff001fed75 = 0xf9;
    *(uint8_t*)0x7fff001fed74 = 0x6c;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0x4f;
    *(uint64_t*)0x7fff001fed70 = v8275;

    // 0x1408f8fb4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v8150;

    // 0x1408f8fc3: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t501;
    *(uint8_t*)0x7fff001fee2e = t502;
    *(uint8_t*)0x7fff001fee2d = t503;
    *(uint8_t*)0x7fff001fee2c = t504;
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2a = t506;
    *(uint8_t*)0x7fff001fee29 = t507;
    *(uint64_t*)0x7fff001fee28 = v8320;

    // 0x1408f8fd5: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8353;

    // 0x1408f900f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8435;

    // 0x1408f9017: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8450;

    // 0x1408f907d: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t508;
    *(uint8_t*)0x7fff001fee46 = t509;
    *(uint8_t*)0x7fff001fee45 = t510;
    *(uint8_t*)0x7fff001fee44 = t511;
    *(uint8_t*)0x7fff001fee43 = t512;
    *(uint8_t*)0x7fff001fee42 = t513;
    *(uint8_t*)0x7fff001fee41 = t514;
    *(uint64_t*)0x7fff001fee40 = v8582;

    // 0x1408f9080: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v8578;

    // 0x1408f909b: mov qword ptr [rsi + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
    *(uint64_t*)0x7fff001fef30 = v8640;

    // 0x1408f90a5: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t529;
    *(uint8_t*)0x7fff001fef3e = t530;
    *(uint8_t*)0x7fff001fef3d = t531;
    *(uint8_t*)0x7fff001fef3c = t532;
    *(uint8_t*)0x7fff001fef3b = t533;
    *(uint8_t*)0x7fff001fef3a = t534;
    *(uint8_t*)0x7fff001fef39 = t535;
    *(uint64_t*)0x7fff001fef38 = v8659;

    // 0x1408f90d7: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v8712;

    // 0x1408f9110: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v8767;

    // 0x1408f9133: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v8812;

    // 0x1403bbabc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1403bbac1;

    // 0x1403bbac9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1403bbacd;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t557;
    *(uint8_t*)0xd2398a20ef73a131 = t557;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t558;
    *(uint8_t*)0xd2398a20ef73a131 = t558;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t559;
    *(uint8_t*)0xd2398a20ef73a131 = t559;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t560;
    *(uint8_t*)0xd2398a20ef73a131 = t560;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t561;
    *(uint8_t*)0xd2398a20ef73a131 = t561;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t562;
    *(uint8_t*)0xd2398a20ef73a131 = t562;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t563;
    *(uint8_t*)0xd2398a20ef73a131 = t563;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t564;
    *(uint8_t*)0xd2398a20ef73a131 = t564;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t565;
    *(uint8_t*)0xd2398a20ef73a131 = t565;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t566;
    *(uint8_t*)0xd2398a20ef73a131 = t566;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t567;
    *(uint8_t*)0xd2398a20ef73a131 = t567;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t568;
    *(uint8_t*)0xd2398a20ef73a131 = t568;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t569;
    *(uint8_t*)0xd2398a20ef73a131 = t569;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t570;
    *(uint8_t*)0xd2398a20ef73a131 = t570;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t571;
    *(uint8_t*)0xd2398a20ef73a131 = t571;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t572;
    *(uint8_t*)0xd2398a20ef73a131 = t572;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t573;
    *(uint8_t*)0xd2398a20ef73a131 = t573;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t574;
    *(uint8_t*)0xd2398a20ef73a131 = t574;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t575;
    *(uint8_t*)0xd2398a20ef73a131 = t575;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t576;
    *(uint8_t*)0xd2398a20ef73a131 = t576;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t577;
    *(uint8_t*)0xd2398a20ef73a131 = t577;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t578;
    *(uint8_t*)0xd2398a20ef73a131 = t578;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t579;
    *(uint8_t*)0xd2398a20ef73a131 = t579;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t580;
    *(uint8_t*)0xd2398a20ef73a131 = t580;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t581;
    *(uint8_t*)0xd2398a20ef73a131 = t581;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t582;
    *(uint8_t*)0xd2398a20ef73a131 = t582;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t583;
    *(uint8_t*)0xd2398a20ef73a131 = t583;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t584;
    *(uint8_t*)0xd2398a20ef73a131 = t584;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t585;
    *(uint8_t*)0xd2398a20ef73a131 = t585;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t586;
    *(uint8_t*)0xd2398a20ef73a131 = t586;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t587;
    *(uint8_t*)0xd2398a20ef73a131 = t587;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t588;
    *(uint8_t*)0xd2398a20ef73a131 = t588;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t589;
    *(uint8_t*)0xd2398a20ef73a131 = t589;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t590;
    *(uint8_t*)0xd2398a20ef73a131 = t590;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t591;
    *(uint8_t*)0xd2398a20ef73a131 = t591;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t592;
    *(uint8_t*)0xd2398a20ef73a131 = t592;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t593;
    *(uint8_t*)0xd2398a20ef73a131 = t593;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t594;
    *(uint8_t*)0xd2398a20ef73a131 = t594;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t595;
    *(uint8_t*)0xd2398a20ef73a131 = t595;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t596;
    *(uint8_t*)0xd2398a20ef73a131 = t596;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t597;
    *(uint8_t*)0xd2398a20ef73a131 = t597;

    // 0xd2398a20ef73a183: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t598;
    *(uint8_t*)0xd2398a20ef73a131 = t598;

    // 0xd2398a20ef73a185: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t599;
    *(uint8_t*)0xd2398a20ef73a131 = t599;
```
