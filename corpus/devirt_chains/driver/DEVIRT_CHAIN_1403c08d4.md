# Devirtualized pseudocode — chain driver_1403c08d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c08d4` |
| seed | `0x899cf7fe6dbe7a7e` |
| insns_emulated | `3572` |
| expected_insns | `1153` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922de8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1092 |
| raw mem_writes | 5981 |
| stmts after lifting | 2443 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.99 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x140247830
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922dea
```

## CSE common sub-expressions

```
    t1 = (v4775 ^ v4771)
    t2 = (v4777 * v4771)
    t3 = (v4788 >> 0x3c)
    t4 = (v4797 >> 0x20)
    t5 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
    t6 = (v4806 ^ v4784)
    t7 = (v4822 ^ v4820)
    t8 = (v4824 * v4820)
    t9 = (v4835 >> 0x3c)
   t10 = (v4844 >> 0x20)
   t11 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t12 = (v4813 * v4771)
   t13 = (v4853 ^ v4831)
   t14 = (v4864 * v4820)
   t15 = (v4860 ^ v4871)
   t16 = (v4884 ^ v4882)
   t17 = (v4886 * v4882)
   t18 = (v4897 >> 0x3c)
   t19 = (v4906 >> 0x20)
   t20 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
   t21 = (v4922 ^ v4875)
   t22 = (v4915 ^ v4893)
   t23 = (v4931 * v4882)
   t24 = (v4938 ^ v4871)
   t25 = (v4949 ^ v4942)
   t26 = (v4951 | v4924)
   t27 = concat(0x0, ((v4974 == 1) ? 0x1 : 0x0))
   t28 = (v4991 ^ v4989)
   t29 = (v4993 * v4989)
   t30 = (v5004 >> 0x3c)
   t31 = (v5013 >> 0x20)
   t32 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t33 = (v5022 ^ v5000)
   t34 = (v5029 * v4989)
   t35 = (v5036 ^ v4871)
   t36 = (v5047 ^ v5040)
   t37 = concat(0x0, ((v5054 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5071)
   t39 = (v5094 ^ v5092)
   t40 = (v5096 * v5092)
   t41 = (v5107 >> 0x3c)
   t42 = (v5116 >> 0x20)
   t43 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
   t44 = (v5125 ^ v5103)
   t45 = (v5132 * v5092)
   t46 = (v5139 ^ v4871)
   t47 = (v5143 - v4958)
   t48 = (v5158 + v5150)
   t49 = (v5160 * v5079)
   t50 = (v5168 + v4958)
   t51 = (v5505 - v5172)
   t52 = (v5539 - v5172)
   t53 = (v5541 - v5515)
   t54 = (v5549 + v5557)
   t55 = (v5765 - v5172)
   t56 = (v5767 - v5515)
   t57 = (v5775 - v5567)
   t58 = (v5791 + v5783)
   t59 = (v5515 + v5567)
   t60 = (v5805 + v5172)
   t61 = (v5828 - v5820)
   t62 = (v5842 ^ v5838)
   t63 = (v5844 * v5838)
   t64 = (v5855 >> 0x3c)
   t65 = (v5864 >> 0x20)
   t66 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
   t67 = (v5882 ^ v5880)
   t68 = (v5884 * v5880)
   t69 = (v5895 >> 0x3c)
   t70 = (v5904 >> 0x20)
   t71 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
   t72 = (v5873 ^ v5851)
   t73 = (v5920 * v5838)
   t74 = (v5913 ^ v5891)
   t75 = (v5931 * v5880)
   t76 = (v5938 ^ v5927)
   t77 = (v5949 ^ v5942)
   t78 = (v5960 ^ v5958)
   t79 = (v5962 * v5958)
   t80 = (v5973 >> 0x3c)
   t81 = (v5982 >> 0x20)
   t82 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t83 = (v5991 ^ v5969)
   t84 = (v5998 * v5958)
   t85 = (v6005 ^ v5927)
   t86 = (v6016 ^ v6009)
   t87 = (v6027 ^ v6025)
   t88 = (v6029 * v6025)
   t89 = (v6040 >> 0x3c)
   t90 = (v6049 >> 0x20)
   t91 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
   t92 = (v6018 | v5951)
   t93 = (v6058 ^ v6036)
   t94 = (v6072 * v6025)
   t95 = (v6079 ^ v5927)
   t96 = (v6090 ^ v6083)
   t97 = (v6092 | v6065)
   t98 = concat(0x0, ((v6139 == 1) ? 0x1 : 0x0))
   t99 = (v6147 ^ v6145)
  t100 = (v6149 * v6145)
  t101 = (v6160 >> 0x3c)
  t102 = (v6169 >> 0x20)
  t103 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
  t104 = zext<?>(v6185)
  t105 = (v6178 ^ v6156)
  t106 = (v6193 * v6145)
  t107 = (v6200 ^ v5927)
  t108 = (v6222 - v5172)
  t109 = (v6224 - v5515)
  t110 = (v6232 - v5567)
  t111 = (v5172 + v2792)
  t112 = (v6248 + v5805)
  t113 = (v6264 - v6123)
  t114 = (v6272 + v6123)
  t115 = (v6296 + v6288)
  t116 = (v6280 + v6306)
  t117 = (v6308 * v6186)
  t118 = (v6298 + v6316)
  t119 = (v6339 * v6341)
  t120 = (v6353 * v6349)
  t121 = (v6355 + v6343)
  t122 = (v6367 * v6349)
  t123 = (v6375 * v6341)
  t124 = (v6373 * v6341)
  t125 = (v6341 & v6402)
  t126 = (v6411 + v6404)
  t127 = (v6377 + v6369)
  t128 = (v6429 * v5072)
  t129 = (v6369 - v6431)
  t130 = (v6381 + v6435)
  t131 = (v6413 + v6443)
  t132 = (v6431 + v6461)
  t133 = (v6359 + v6465)
  t134 = (v6421 - v6465)
  t135 = (v6500 + v6443)
  t136 = (v6435 - v6461)
  t137 = (v6508 - v6461)
  t138 = (v6481 - v6536)
  t139 = (v6524 - v6536)
  t140 = (v6578 + v6570)
  t141 = (v6473 + v6562)
  t142 = (v6516 - v6562)
  t143 = (v6588 + v6606)
  t144 = (v6596 - v6606)
  t145 = (v6618 * v6186)
  t146 = (v6637 + v6610)
  t147 = zext<?>(v6668)
  t148 = (v6676 - v6669)
  t149 = (v6726 | v6186)
  t150 = (v6735 | v6697)
  t151 = (v6678 * v6742)
  t152 = (v6762 + v6669)
  t153 = (v6816 * v6742)
  t154 = (v6828 + v3943)
  t155 = (v6402 & v6973)
  t156 = (v6982 | v6975)
  t157 = (v6991 * v6984)
  t158 = (v6997 * v6984)
  t159 = (v6999 + v6973)
  t160 = (v7013 | v6733)
  t161 = (v7015 | v6459)
  t162 = (v7022 | v7029)
  t163 = (v7058 | v6749)
  t164 = (v7065 * v7003)
  t165 = (v7072 + v6993)
  t166 = (v7130 | v4969)
  t167 = concat(0x0, ((v7137 == 0) ? 0x1 : 0x0))
  t168 = (v7225 >> 0x39)
  t169 = (v7202 * v7191)
  t170 = (v7234 + v7200)
  t171 = (v7257 - v7227)
  t172 = (v7259 * v6742)
  t173 = (v7267 + v7227)
  t174 = (v7683 * v6186)
  t175 = (v7701 + v7709)
  t176 = zext<?>(v7725)
  t177 = zext<?>(v7728)
  t178 = zext<?>(v7738)
  t179 = zext<?>(v7741)
  t180 = zext<?>(v7749)
  t181 = zext<?>(v7758)
  t182 = zext<?>(v7767)
  t183 = zext<?>(v7775)
  t184 = zext<?>(v7784)
  t185 = zext<?>(v7787)
  t186 = zext<?>(v7796)
  t187 = (v7804 >> 0x18)
  t188 = zext<?>(v7813)
  t189 = zext<?>(v7816)
  t190 = (v7723 >> 0x17)
  t191 = zext<?>(v7831)
  t192 = concat(0x0, (((~(v7848) & ~(v7852)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7881)
  t194 = zext<?>(v7892)
  t195 = zext<?>(v7901)
  t196 = (v7902 << 0x18)
  t197 = (v7797 | v7912)
  t198 = zext<?>(v7926)
  t199 = zext<?>(v7934)
  t200 = (v7944 >> 0x30)
  t201 = (v7942 >> 0x2f)
  t202 = zext<?>(v7960)
  t203 = zext<?>(v7985)
  t204 = zext<?>(v7993)
  t205 = concat(0x0, ((v8014 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8018)
  t207 = concat(0x0, (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8043)
  t209 = zext<?>(v8051)
  t210 = zext<?>(v8060)
  t211 = concat(extract<63:16>(v7946), (extract<15:0>(v7946) + zext<?>(v8067)))
  t212 = zext<?>(v8181)
  t213 = zext<?>(v8184)
  t214 = (v8193 & v7919)
  t215 = (v8185 << 0x30)
  t216 = (v8195 | v8202)
  t217 = (v8216 - v8209)
  t218 = (v8218 * v6742)
  t219 = (v8226 + v8209)
  t220 = (v8258 - v8209)
  t221 = (v8272 - v8209)
  t222 = (v8268 + v8209)
  t223 = (v8274 - v8268)
  t224 = (v8282 + v8304)
  t225 = -(v8304)
  t226 = (v8316 * v8324)
  t227 = (v8326 + v8308)
  t228 = (v8391 - v8361)
  t229 = (v8393 - v8387)
  t230 = (v8443 + v8451)
  t231 = (v8453 * v8324)
  t232 = (v8471 + v8479)
  t233 = (v8545 * v5072)
  t234 = (v8539 - v8553)
  t235 = (v8565 + v8557)
  t236 = (v8557 - v8575)
  t237 = (v8579 - v8589)
  t238 = (v8601 + v8593)
  t239 = (v8623 + v8615)
  t240 = (v8615 - v8633)
  t241 = (v8637 * v8324)
  t242 = (v8649 + v8553)
  t243 = (v8657 + v8575)
  t244 = (v8665 + v8589)
  t245 = (v8681 + v8633)
  t246 = (v8689 + v8645)
  t247 = (v8705 + v8697)
  t248 = (v8707 + v8075)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v2403)
  t313 = extract<55:48>(v2403)
  t314 = extract<47:40>(v2403)
  t315 = extract<39:32>(v2403)
  t316 = extract<31:24>(v2403)
  t317 = extract<23:16>(v2403)
  t318 = extract<15:8>(v2403)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2903)
  t334 = extract<55:48>(v2903)
  t335 = extract<47:40>(v2903)
  t336 = extract<39:32>(v2903)
  t337 = extract<31:24>(v2903)
  t338 = extract<23:16>(v2903)
  t339 = extract<15:8>(v2903)
  t340 = extract<63:56>(v3003)
  t341 = extract<55:48>(v3003)
  t342 = extract<47:40>(v3003)
  t343 = extract<39:32>(v3003)
  t344 = extract<31:24>(v3003)
  t345 = extract<23:16>(v3003)
  t346 = extract<15:8>(v3003)
  t347 = extract<63:56>(v3029)
  t348 = extract<55:48>(v3029)
  t349 = extract<47:40>(v3029)
  t350 = extract<39:32>(v3029)
  t351 = extract<31:24>(v3029)
  t352 = extract<23:16>(v3029)
  t353 = extract<15:8>(v3029)
  t354 = extract<63:56>(v3042)
  t355 = extract<55:48>(v3042)
  t356 = extract<47:40>(v3042)
  t357 = extract<39:32>(v3042)
  t358 = extract<31:24>(v3042)
  t359 = extract<23:16>(v3042)
  t360 = extract<15:8>(v3042)
  t361 = extract<63:56>(v3057)
  t362 = extract<55:48>(v3057)
  t363 = extract<47:40>(v3057)
  t364 = extract<39:32>(v3057)
  t365 = extract<31:24>(v3057)
  t366 = extract<23:16>(v3057)
  t367 = extract<15:8>(v3057)
  t368 = extract<63:56>(v3083)
  t369 = extract<55:48>(v3083)
  t370 = extract<47:40>(v3083)
  t371 = extract<39:32>(v3083)
  t372 = extract<31:24>(v3083)
  t373 = extract<23:16>(v3083)
  t374 = extract<15:8>(v3083)
  t375 = extract<63:56>(v3096)
  t376 = extract<55:48>(v3096)
  t377 = extract<47:40>(v3096)
  t378 = extract<39:32>(v3096)
  t379 = extract<31:24>(v3096)
  t380 = extract<23:16>(v3096)
  t381 = extract<15:8>(v3096)
  t382 = extract<63:56>(v3109)
  t383 = extract<55:48>(v3109)
  t384 = extract<47:40>(v3109)
  t385 = extract<39:32>(v3109)
  t386 = extract<31:24>(v3109)
  t387 = extract<23:16>(v3109)
  t388 = extract<15:8>(v3109)
  t389 = extract<63:56>(v4969)
  t390 = extract<55:48>(v4969)
  t391 = extract<47:40>(v4969)
  t392 = extract<39:32>(v4969)
  t393 = extract<31:24>(v4969)
  t394 = extract<23:16>(v4969)
  t395 = extract<15:8>(v4969)
  t396 = extract<63:56>(v5049)
  t397 = extract<55:48>(v5049)
  t398 = extract<47:40>(v5049)
  t399 = extract<39:32>(v5049)
  t400 = extract<31:24>(v5049)
  t401 = extract<23:16>(v5049)
  t402 = extract<15:8>(v5049)
  t403 = (extract<31:0>(v5069) & extract<31:0>(v4987))
  t404 = extract<63:56>(v5072)
  t405 = extract<55:48>(v5072)
  t406 = extract<47:40>(v5072)
  t407 = extract<39:32>(v5072)
  t408 = extract<31:24>(v5071)
  t409 = extract<23:16>(v5071)
  t410 = extract<15:8>(v5071)
  t411 = extract<63:56>(v5805)
  t412 = extract<55:48>(v5805)
  t413 = extract<47:40>(v5805)
  t414 = extract<39:32>(v5805)
  t415 = extract<31:24>(v5805)
  t416 = extract<23:16>(v5805)
  t417 = extract<15:8>(v5805)
  t418 = (extract<31:0>(v6143) & 0x1)
  t419 = extract<63:56>(v6204)
  t420 = extract<55:48>(v6204)
  t421 = extract<47:40>(v6204)
  t422 = extract<39:32>(v6204)
  t423 = extract<31:24>(v6204)
  t424 = extract<23:16>(v6204)
  t425 = extract<15:8>(v6204)
  t426 = extract<63:56>(v6320)
  t427 = extract<55:48>(v6320)
  t428 = extract<47:40>(v6320)
  t429 = extract<39:32>(v6320)
  t430 = extract<31:24>(v6320)
  t431 = extract<23:16>(v6320)
  t432 = extract<15:8>(v6320)
  t433 = extract<63:56>(v6186)
  t434 = extract<55:48>(v6186)
  t435 = extract<47:40>(v6186)
  t436 = extract<39:32>(v6186)
  t437 = extract<31:24>(v6185)
  t438 = extract<23:16>(v6185)
  t439 = extract<15:8>(v6185)
  t440 = (extract<31:0>(v6666) & 0xd96d61e5)
  t441 = extract<63:56>(v6742)
  t442 = extract<55:48>(v6742)
  t443 = extract<47:40>(v6742)
  t444 = extract<39:32>(v6742)
  t445 = extract<31:24>(v6742)
  t446 = extract<23:16>(v6742)
  t447 = extract<15:8>(v6742)
  t448 = extract<63:56>(v6777)
  t449 = extract<55:48>(v6777)
  t450 = extract<47:40>(v6777)
  t451 = extract<39:32>(v6777)
  t452 = extract<31:24>(v6777)
  t453 = extract<23:16>(v6777)
  t454 = extract<15:8>(v6777)
  t455 = extract<63:56>(v6872)
  t456 = extract<55:48>(v6872)
  t457 = extract<47:40>(v6872)
  t458 = extract<39:32>(v6872)
  t459 = extract<31:24>(v6872)
  t460 = extract<23:16>(v6872)
  t461 = extract<15:8>(v6872)
  t462 = extract<63:56>(v7238)
  t463 = extract<55:48>(v7238)
  t464 = extract<47:40>(v7238)
  t465 = extract<39:32>(v7238)
  t466 = extract<31:24>(v7238)
  t467 = extract<23:16>(v7238)
  t468 = extract<15:8>(v7238)
  t469 = extract<63:56>(v7271)
  t470 = extract<55:48>(v7271)
  t471 = extract<47:40>(v7271)
  t472 = extract<39:32>(v7271)
  t473 = extract<31:24>(v7271)
  t474 = extract<23:16>(v7271)
  t475 = extract<15:8>(v7271)
  t476 = extract<31:0>(v7723)
  t477 = (v7725 & 0xffffff)
  t478 = (v7738 & 0x98ed7)
  t479 = (v7741 + v7741)
  t480 = (0x98ed7 + extract<31:0>(v7723))
  t481 = (v7758 & 0xffffff)
  t482 = -(v7749)
  t483 = extract<31:0>((v7723 + v7776))
  t484 = (v7784 + 0x98ed7)
  t485 = (v7787 & 0xffffff)
  t486 = extract<31:0>(v7806)
  t487 = (v7813 & 0xffffff)
  t488 = (extract<31:0>(v7824) & 0xffca9c5e)
  t489 = (v7796 - v7767)
  t490 = (v7767 - v7728)
  t491 = ((extract<31:0>(v7806) + 0xffe54e2f) + zext<?>(v7875))
  t492 = (v7881 - v7831)
  t493 = (v7892 - extract<31:0>(v7854))
  t494 = (v7901 & 0xffffff)
  t495 = (v7881 & 0xffffff)
  t496 = (extract<31:0>(v7953) & 0x157b)
  t497 = (v7831 | extract<31:0>(v7854))
  t498 = -(v7985)
  t499 = (v7993 & 0xffffff)
  t500 = (extract<31:0>(v8016) & extract<31:0>(v7854))
  t501 = (v7926 - v7934)
  t502 = (extract<31:0>(v8041) | v8018)
  t503 = (v8043 + v7960)
  t504 = (v8051 * 0x1d049f25)
  t505 = (v7934 - v7816)
  t506 = extract<63:56>(v8075)
  t507 = extract<55:48>(v8075)
  t508 = extract<47:40>(v8075)
  t509 = extract<39:32>(v8075)
  t510 = extract<31:24>(v8075)
  t511 = extract<23:16>(v8075)
  t512 = extract<15:8>(v8075)
  t513 = extract<63:56>(v6641)
  t514 = extract<55:48>(v6641)
  t515 = extract<47:40>(v6641)
  t516 = extract<39:32>(v6641)
  t517 = extract<31:24>(v6641)
  t518 = extract<23:16>(v6641)
  t519 = extract<15:8>(v6641)
  t520 = extract<63:56>(v8099)
  t521 = extract<55:48>(v8099)
  t522 = extract<47:40>(v8099)
  t523 = extract<39:32>(v8099)
  t524 = extract<31:24>(v8099)
  t525 = extract<23:16>(v8099)
  t526 = extract<15:8>(v8099)
  t527 = extract<63:56>(v8112)
  t528 = extract<55:48>(v8112)
  t529 = extract<47:40>(v8112)
  t530 = extract<39:32>(v8112)
  t531 = extract<31:24>(v8112)
  t532 = extract<23:16>(v8112)
  t533 = extract<15:8>(v8112)
  t534 = extract<63:56>(v7076)
  t535 = extract<55:48>(v7076)
  t536 = extract<47:40>(v7076)
  t537 = extract<39:32>(v7076)
  t538 = extract<31:24>(v7076)
  t539 = extract<23:16>(v7076)
  t540 = extract<15:8>(v7076)
  t541 = extract<63:56>(v8136)
  t542 = extract<55:48>(v8136)
  t543 = extract<47:40>(v8136)
  t544 = extract<39:32>(v8136)
  t545 = extract<31:24>(v8136)
  t546 = extract<23:16>(v8136)
  t547 = extract<15:8>(v8136)
  t548 = extract<63:56>(v8149)
  t549 = extract<55:48>(v8149)
  t550 = extract<47:40>(v8149)
  t551 = extract<39:32>(v8149)
  t552 = extract<31:24>(v8149)
  t553 = extract<23:16>(v8149)
  t554 = extract<15:8>(v8149)
  t555 = extract<63:56>(v7713)
  t556 = extract<55:48>(v7713)
  t557 = extract<47:40>(v7713)
  t558 = extract<39:32>(v7713)
  t559 = extract<31:24>(v7713)
  t560 = extract<23:16>(v7713)
  t561 = extract<15:8>(v7713)
  t562 = extract<31:0>((v8173 + v8061))
  t563 = (v8181 + 0xabd)
  t564 = extract<63:56>(v8230)
  t565 = extract<55:48>(v8230)
  t566 = extract<47:40>(v8230)
  t567 = extract<39:32>(v8230)
  t568 = extract<31:24>(v8230)
  t569 = extract<23:16>(v8230)
  t570 = extract<15:8>(v8230)
  t571 = extract<63:56>(v8330)
  t572 = extract<55:48>(v8330)
  t573 = extract<47:40>(v8330)
  t574 = extract<39:32>(v8330)
  t575 = extract<31:24>(v8330)
  t576 = extract<23:16>(v8330)
  t577 = extract<15:8>(v8330)
  t578 = extract<63:56>(v8483)
  t579 = extract<55:48>(v8483)
  t580 = extract<47:40>(v8483)
  t581 = extract<39:32>(v8483)
  t582 = extract<31:24>(v8483)
  t583 = extract<23:16>(v8483)
  t584 = extract<15:8>(v8483)
  t585 = extract<7:0>(v8781)
  t586 = (0x2 * extract<7:0>(v8781))
  t587 = (0x3 * extract<7:0>(v8781))
  t588 = (0x4 * extract<7:0>(v8781))
  t589 = (0x5 * extract<7:0>(v8781))
  t590 = (0x6 * extract<7:0>(v8781))
  t591 = (0x7 * extract<7:0>(v8781))
  t592 = (0x8 * extract<7:0>(v8781))
  t593 = (0x9 * extract<7:0>(v8781))
  t594 = (0xa * extract<7:0>(v8781))
  t595 = (0xb * extract<7:0>(v8781))
  t596 = (0xc * extract<7:0>(v8781))
  t597 = (0xd * extract<7:0>(v8781))
  t598 = (0xe * extract<7:0>(v8781))
  t599 = (0xf * extract<7:0>(v8781))
  t600 = (0x10 * extract<7:0>(v8781))
  t601 = (0x11 * extract<7:0>(v8781))
  t602 = (0x12 * extract<7:0>(v8781))
  t603 = (0x13 * extract<7:0>(v8781))
  t604 = (0x14 * extract<7:0>(v8781))
  t605 = (0x15 * extract<7:0>(v8781))
  t606 = (0x16 * extract<7:0>(v8781))
  t607 = (0x17 * extract<7:0>(v8781))
  t608 = (0x18 * extract<7:0>(v8781))
  t609 = (0x19 * extract<7:0>(v8781))
  t610 = (0x1a * extract<7:0>(v8781))
  t611 = (0x1b * extract<7:0>(v8781))
  t612 = (0x1c * extract<7:0>(v8781))
  t613 = (0x1d * extract<7:0>(v8781))
  t614 = (0x1e * extract<7:0>(v8781))
  t615 = (0x1f * extract<7:0>(v8781))
  t616 = (0x20 * extract<7:0>(v8781))
  t617 = (0x21 * extract<7:0>(v8781))
  t618 = (0x22 * extract<7:0>(v8781))
  t619 = (0x23 * extract<7:0>(v8781))
  t620 = (0x24 * extract<7:0>(v8781))
  t621 = (0x25 * extract<7:0>(v8781))
  t622 = (0x26 * extract<7:0>(v8781))
  t623 = (0x27 * extract<7:0>(v8781))
  t624 = (0x28 * extract<7:0>(v8781))
  t625 = (0x29 * extract<7:0>(v8781))
  t626 = (0x2a * extract<7:0>(v8781))
  t627 = (0x2b * extract<7:0>(v8781))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14006379e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14229bbed: mov rbp, rsp
    rbp = v2770;

    // 0x14229bbf7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14229bc02: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14229bc0a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14229bc64: mov rdi, rsi
    rdi = v2888;

    // 0x14229bc6b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14229bca6: or r15, rdi
    r15 = v2890;

    // 0x14229bca9: imul rdx, r15
    rdx = v2849;

    // 0x14229bcb3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14229bccb: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14229bcd4: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14229bce0: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14229bce8: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14229bcf7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14229bd06: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14229bd15: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14229bd21: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14229bd48: mov rsi, rcx
    rsi = v3124;

    // 0x14229bd4b: mov r10, rcx
    r10 = v3124;

    // 0x14229bd4e: xor rsi, rdx
    rsi = v3126;

    // 0x14229bd55: mov rcx, rsi
    rcx = v3139;

    // 0x14229bd5c: mov rax, rsi
    rax = v3139;

    // 0x14229bd73: mov r8, r10
    r8 = v3130;

    // 0x14229bd76: xor r8, rdi
    r8 = v3175;

    // 0x14229bd7d: mov rcx, r8
    rcx = v3186;

    // 0x14229bd84: mov rsi, r8
    rsi = v3186;

    // 0x14229bda6: mov rdi, r10
    rdi = v3130;

    // 0x14229bdb0: xor rdi, rdx
    rdi = v3237;

    // 0x14229bdb7: mov rcx, rdi
    rcx = v3259;

    // 0x14229bdbe: mov r8, rdi
    r8 = v3259;

    // 0x14229be17: or r9, rcx
    r9 = v3290;

    // 0x14229be28: xor r10, r9
    r10 = v3380;

    // 0x14229be2f: mov rcx, r10
    rcx = v3389;

    // 0x14229be36: mov r14, r10
    r14 = v3389;

    // 0x14229be66: imul r8, rcx
    r8 = v3457;

    // 0x14229be6a: mov r9, rcx
    r9 = v3450;

    // 0x14229be83: imul rdi, r15
    rdi = v3483;

    // 0x14229beb6: imul rdi, r9
    rdi = v3551;

    // 0x14229bec6: imul rsi, r15
    rsi = v3565;

    // 0x14229beee: imul rdi, r9
    rdi = v3620;

    // 0x14229bef9: imul rsi, r15
    rsi = v3645;

    // 0x14229bf17: mov r14, r13
    r14 = v2807;

    // 0x14229bf47: imul rcx, r9
    rcx = v3713;

    // 0x14229bf5e: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3753;

    // 0x14229bf7d: mov rdi, rcx
    rdi = v3811;

    // 0x14229bf80: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3070;

    // 0x14229bf87: mov rsi, r8
    rsi = v3821;

    // 0x14229bf98: mov rax, rsi
    rax = v3825;

    // 0x14229bf9e: mov rcx, rax
    rcx = v3836;

    // 0x14229bfb5: mov rdx, r8
    rdx = v3821;

    // 0x14229bfc2: mov r13, r8
    r13 = v3821;

    // 0x14229bff6: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x14229c02f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2888;

    // 0x14229c033: imul rdi, rsi
    rdi = v3819;

    // 0x14229c04b: add rax, rcx
    rax = v3841;

    // 0x14229c05b: mov r14, rax
    r14 = v4037;

    // 0x14229c061: add r14, r14
    r14 = v4057;

    // 0x14229c064: lea rcx, [rax + r9]
    rcx = v4053;

    // 0x14229c068: mov r15, rcx
    r15 = v4072;

    // 0x14229c06b: sub rcx, r14
    rcx = v4072;

    // 0x14229c071: mov r11, rax
    r11 = v4037;

    // 0x14229c0b6: mov rax, r11
    rax = v4200;

    // 0x14229c0e0: mov r11, rax
    r11 = v4248;

    // 0x14229c0e3: imul rdx, rsi
    rdx = v4238;

    // 0x14229c0f5: mov rdi, rcx
    rdi = v4262;

    // 0x14229c0f8: mov rsi, rcx
    rsi = v4262;

    // 0x14229c0fb: xor rdi, rax
    rdi = v4264;

    // 0x14229c102: mov rcx, rdi
    rcx = v4277;

    // 0x14229c109: mov r9, rdi
    r9 = v4277;

    // 0x14229c12e: mov rdi, rsi
    rdi = v4268;

    // 0x14229c131: xor rdi, rdx
    rdi = v4336;

    // 0x14229c138: mov rcx, rdi
    rcx = v4347;

    // 0x14229c13f: mov rax, rdi
    rax = v4347;

    // 0x14229c156: mov r15, rsi
    r15 = v4268;

    // 0x14229c159: xor r15, rdi
    r15 = v4383;

    // 0x14229c160: mov rcx, r15
    rcx = v4394;

    // 0x14229c16e: mov r12, r15
    r12 = v4394;

    // 0x14229c1c0: mov r9, rsi
    r9 = v4268;

    // 0x14229c1ca: mov r12, rsi
    r12 = v4268;

    // 0x14229c1cd: xor r12, rdi
    r12 = v4513;

    // 0x14229c1d4: mov rcx, r12
    rcx = v4537;

    // 0x14229c1db: mov r13, r12
    r13 = v4537;

    // 0x14229c1ef: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3943;

    // 0x14229c21d: or rcx, r15
    rcx = v4493;

    // 0x14229c22e: mov r15, r9
    r15 = v4515;

    // 0x14229c231: xor r15, r8
    r15 = v4644;

    // 0x14229c238: mov rcx, r15
    rcx = v4655;

    // 0x14229c23f: mov r12, r15
    r12 = v4655;

    // 0x14229c253: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3992;

    // 0x14229c288: mov r11, rax
    r11 = v4751;

    // 0x14229c299: mov r9, qword ptr [rbp - 0x58]
    r9 = v3029;

    // 0x14229c29d: mov rax, r9
    rax = v4773;

    // 0x14229c2a0: xor rax, rdi
    rax = t1;

    // 0x14229c2a3: imul rax, rdi
    rax = t2;

    // 0x14229c2a7: mov rcx, rax
    rcx = v4784;

    // 0x14229c2aa: shr rcx, 0x3c
    rcx = t3;

    // 0x14229c2ae: mov rsi, rax
    rsi = v4784;

    // 0x14229c2b1: shr rsi, 0x20
    rsi = t4;

    // 0x14229c2b5: shr rsi, cl
    rsi = t5;

    // 0x14229c2b8: xor rsi, rax
    rsi = t6;

    // 0x14229c2c5: mov r10, r9
    r10 = v4773;

    // 0x14229c2c8: xor r10, r8
    r10 = t7;

    // 0x14229c2cb: imul r10, r8
    r10 = t8;

    // 0x14229c2cf: mov rcx, r10
    rcx = v4831;

    // 0x14229c2d2: shr rcx, 0x3c
    rcx = t9;

    // 0x14229c2d6: mov rax, r10
    rax = v4831;

    // 0x14229c2d9: shr rax, 0x20
    rax = t10;

    // 0x14229c2dd: shr rax, cl
    rax = t11;

    // 0x14229c2e0: imul rsi, rdi
    rsi = t12;

    // 0x14229c2e4: xor rax, r10
    rax = t13;

    // 0x14229c2e7: imul rax, r8
    rax = t14;

    // 0x14229c2eb: xor rsi, rax
    rsi = t15;

    // 0x14229c2f8: mov r8, r9
    r8 = v4773;

    // 0x14229c2fb: xor r8, rdi
    r8 = t16;

    // 0x14229c2fe: imul r8, rdi
    r8 = t17;

    // 0x14229c302: mov rcx, r8
    rcx = v4893;

    // 0x14229c305: shr rcx, 0x3c
    rcx = t18;

    // 0x14229c309: mov r10, r8
    r10 = v4893;

    // 0x14229c30c: shr r10, 0x20
    r10 = t19;

    // 0x14229c310: shr r10, cl
    r10 = t20;

    // 0x14229c31d: xor rcx, rsi
    rcx = t21;

    // 0x14229c320: xor r10, r8
    r10 = t22;

    // 0x14229c323: imul r10, rdi
    r10 = t23;

    // 0x14229c327: xor r10, rax
    r10 = t24;

    // 0x14229c334: xor rdi, r10
    rdi = t25;

    // 0x14229c337: imul rdx, r11
    rdx = v4469;

    // 0x14229c33d: or rdi, rcx
    rdi = t26;

    // 0x14229c347: sete sil
    rsi = t27;

    // 0x14229c355: mov r8, r9
    r8 = v4773;

    // 0x14229c358: xor r8, rdi
    r8 = t28;

    // 0x14229c35b: imul r8, rdi
    r8 = t29;

    // 0x14229c35f: mov rcx, r8
    rcx = v5000;

    // 0x14229c362: shr rcx, 0x3c
    rcx = t30;

    // 0x14229c366: mov r10, r8
    r10 = v5000;

    // 0x14229c369: shr r10, 0x20
    r10 = t31;

    // 0x14229c36d: shr r10, cl
    r10 = t32;

    // 0x14229c370: xor r10, r8
    r10 = t33;

    // 0x14229c373: imul r10, rdi
    r10 = t34;

    // 0x14229c377: xor r10, rax
    r10 = t35;

    // 0x14229c384: xor rcx, r10
    rcx = t36;

    // 0x14229c393: sete cl
    rcx = t37;

    // 0x14229c396: and ecx, esi
    rcx = t38;

    // 0x14229c398: mov r10, rcx
    r10 = v5072;

    // 0x14229c3a9: mov rdi, r9
    rdi = v4773;

    // 0x14229c3ac: xor rdi, rsi
    rdi = t39;

    // 0x14229c3af: imul rdi, rsi
    rdi = t40;

    // 0x14229c3b3: mov rcx, rdi
    rcx = v5103;

    // 0x14229c3b6: shr rcx, 0x3c
    rcx = t41;

    // 0x14229c3ba: mov r8, rdi
    r8 = v5103;

    // 0x14229c3bd: shr r8, 0x20
    r8 = t42;

    // 0x14229c3c1: shr r8, cl
    r8 = t43;

    // 0x14229c3c4: xor r8, rdi
    r8 = t44;

    // 0x14229c3c7: imul r8, rsi
    r8 = t45;

    // 0x14229c3cb: xor r8, rax
    r8 = t46;

    // 0x14229c3ce: sub r8, rdx
    r8 = t47;

    // 0x14229c3db: add r9, r8
    r9 = t48;

    // 0x14229c3de: imul r9, r10
    r9 = t49;

    // 0x14229c3e2: add r9, rdx
    r9 = t50;

    // 0x14229c3ef: mov rax, qword ptr [rbp - 0xa0]
    rax = v3130;

    // 0x14229c3f6: mov rsi, rax
    rsi = v5182;

    // 0x14229c3f9: xor rsi, rdx
    rsi = v5180;

    // 0x14229c400: mov rcx, rsi
    rcx = v5193;

    // 0x14229c407: mov rdi, rsi
    rdi = v5193;

    // 0x14229c414: mov r10, rdi
    r10 = v5222;

    // 0x14229c421: mov r8, rax
    r8 = v5182;

    // 0x14229c424: xor r8, rdi
    r8 = v5231;

    // 0x14229c42b: mov rcx, r8
    rcx = v5242;

    // 0x14229c432: mov rsi, r8
    rsi = v5242;

    // 0x14229c444: mov r11, r10
    r11 = v5275;

    // 0x14229c45f: mov r8, rax
    r8 = v5182;

    // 0x14229c462: xor r8, rdi
    r8 = v5306;

    // 0x14229c469: mov rcx, r8
    rcx = v5317;

    // 0x14229c470: mov rdx, r8
    rdx = v5317;

    // 0x14229c48e: mov r8, rax
    r8 = v5182;

    // 0x14229c491: mov r14, rax
    r14 = v5182;

    // 0x14229c494: xor r8, rdi
    r8 = v5364;

    // 0x14229c49b: mov rcx, r8
    rcx = v5377;

    // 0x14229c4a2: mov r10, r8
    r10 = v5377;

    // 0x14229c4b9: mov r15, rax
    r15 = v5408;

    // 0x14229c4da: mov rdi, rax
    rdi = v5448;

    // 0x14229c4e4: mov r13, qword ptr [rbp - 0x80]
    r13 = v3694;

    // 0x14229c4f3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2933;

    // 0x14229c507: sub rsi, r9
    rsi = t51;

    // 0x14229c50a: imul rsi, rax
    rsi = v5507;

    // 0x14229c50e: mov rax, qword ptr [rbp - 0x30]
    rax = v3463;

    // 0x14229c518: mov r8, r11
    r8 = v5282;

    // 0x14229c51b: sub r8, r9
    r8 = t52;

    // 0x14229c51e: sub r8, rsi
    r8 = t53;

    // 0x14229c52b: add r8, rcx
    r8 = t54;

    // 0x14229c52e: imul r8, rax
    r8 = v5559;

    // 0x14229c532: mov rcx, r15
    rcx = v5415;

    // 0x14229c546: mov r11, r14
    r11 = v5368;

    // 0x14229c549: xor r11, r10
    r11 = v5582;

    // 0x14229c550: mov rcx, r11
    rcx = v5593;

    // 0x14229c557: mov r15, r11
    r15 = v5593;

    // 0x14229c594: mov r11, r14
    r11 = v5368;

    // 0x14229c597: xor r11, r10
    r11 = v5678;

    // 0x14229c59e: mov rcx, r11
    rcx = v5689;

    // 0x14229c5a5: mov rbx, r11
    rbx = v5689;

    // 0x14229c5c6: mov rcx, rbx
    rcx = v5747;

    // 0x14229c5c9: sub rcx, r9
    rcx = t55;

    // 0x14229c5cc: sub rcx, rsi
    rcx = t56;

    // 0x14229c5cf: sub rcx, r8
    rcx = t57;

    // 0x14229c5dc: add r11, rcx
    r11 = t58;

    // 0x14229c5e3: lea rax, [rsi + r8]
    rax = t59;

    // 0x14229c5eb: lea rcx, [rax + r9]
    rcx = t60;

    // 0x14229c5ef: add rcx, r11
    rcx = v5818;

    // 0x14229c5fc: sub rdx, rcx
    rdx = t61;

    // 0x14229c609: mov r14, qword ptr [rbp - 0x38]
    r14 = v3042;

    // 0x14229c60d: mov r10, r14
    r10 = v5840;

    // 0x14229c610: xor r10, rdi
    r10 = t62;

    // 0x14229c613: imul r10, rdi
    r10 = t63;

    // 0x14229c617: mov rcx, r10
    rcx = v5851;

    // 0x14229c61a: shr rcx, 0x3c
    rcx = t64;

    // 0x14229c61e: mov r12, r10
    r12 = v5851;

    // 0x14229c621: shr r12, 0x20
    r12 = t65;

    // 0x14229c625: shr r12, cl
    r12 = t66;

    // 0x14229c632: mov rax, r14
    rax = v5840;

    // 0x14229c635: xor rax, rbx
    rax = t67;

    // 0x14229c638: imul rax, rbx
    rax = t68;

    // 0x14229c63c: mov rcx, rax
    rcx = v5891;

    // 0x14229c63f: shr rcx, 0x3c
    rcx = t69;

    // 0x14229c643: mov r15, rax
    r15 = v5891;

    // 0x14229c646: shr r15, 0x20
    r15 = t70;

    // 0x14229c64a: shr r15, cl
    r15 = t71;

    // 0x14229c64d: xor r12, r10
    r12 = t72;

    // 0x14229c650: imul r12, rdi
    r12 = t73;

    // 0x14229c654: xor r15, rax
    r15 = t74;

    // 0x14229c657: imul r15, rbx
    r15 = t75;

    // 0x14229c65b: xor r15, r12
    r15 = t76;

    // 0x14229c668: xor rdi, r15
    rdi = t77;

    // 0x14229c675: mov r10, r14
    r10 = v5840;

    // 0x14229c678: xor r10, rax
    r10 = t78;

    // 0x14229c67b: imul r10, rax
    r10 = t79;

    // 0x14229c67f: mov rcx, r10
    rcx = v5969;

    // 0x14229c682: shr rcx, 0x3c
    rcx = t80;

    // 0x14229c686: mov rbx, r10
    rbx = v5969;

    // 0x14229c689: shr rbx, 0x20
    rbx = t81;

    // 0x14229c68d: shr rbx, cl
    rbx = t82;

    // 0x14229c690: xor rbx, r10
    rbx = t83;

    // 0x14229c693: imul rbx, rax
    rbx = t84;

    // 0x14229c697: xor rbx, r12
    rbx = t85;

    // 0x14229c6a4: xor r10, rbx
    r10 = t86;

    // 0x14229c6b1: mov rbx, r14
    rbx = v5840;

    // 0x14229c6b4: xor rbx, rax
    rbx = t87;

    // 0x14229c6b7: imul rbx, rax
    rbx = t88;

    // 0x14229c6bb: mov rcx, rbx
    rcx = v6036;

    // 0x14229c6be: shr rcx, 0x3c
    rcx = t89;

    // 0x14229c6c2: mov r15, rbx
    r15 = v6036;

    // 0x14229c6c5: shr r15, 0x20
    r15 = t90;

    // 0x14229c6c9: shr r15, cl
    r15 = t91;

    // 0x14229c6cc: or r10, rdi
    r10 = t92;

    // 0x14229c6cf: xor r15, rbx
    r15 = t93;

    // 0x14229c6d2: imul r15, rax
    r15 = t94;

    // 0x14229c6d6: xor r15, r12
    r15 = t95;

    // 0x14229c6e3: xor rax, r15
    rax = t96;

    // 0x14229c6e6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2888;

    // 0x14229c6f6: imul rdx, rcx
    rdx = v5830;

    // 0x14229c6fc: or rax, r10
    rax = t97;

    // 0x14229c6ff: sete cl
    rcx = t98;

    // 0x14229c702: mov rbx, rcx
    rbx = v6141;

    // 0x14229c70f: mov r10, r14
    r10 = v5840;

    // 0x14229c712: xor r10, rax
    r10 = t99;

    // 0x14229c715: imul r10, rax
    r10 = t100;

    // 0x14229c719: mov rcx, r10
    rcx = v6156;

    // 0x14229c71c: shr rcx, 0x3c
    rcx = t101;

    // 0x14229c720: mov r14, r10
    r14 = v6156;

    // 0x14229c723: shr r14, 0x20
    r14 = t102;

    // 0x14229c727: shr r14, cl
    r14 = t103;

    // 0x14229c72a: and ebx, edi
    rbx = t104;

    // 0x14229c72c: xor r14, r10
    r14 = t105;

    // 0x14229c72f: imul r14, rax
    r14 = t106;

    // 0x14229c733: xor r14, r12
    r14 = t107;

    // 0x14229c73d: mov rcx, r14
    rcx = v6204;

    // 0x14229c740: sub rcx, r9
    rcx = t108;

    // 0x14229c743: sub rcx, rsi
    rcx = t109;

    // 0x14229c746: sub rcx, r8
    rcx = t110;

    // 0x14229c749: add r9, qword ptr [rbp - 0xb8]
    r9 = t111;

    // 0x14229c750: add r9, qword ptr [rbp - 0x68]
    r9 = t112;

    // 0x14229c754: sub rcx, r11
    rcx = v6240;

    // 0x14229c757: add r9, r11
    r9 = v6256;

    // 0x14229c75a: sub rcx, rdx
    rcx = t113;

    // 0x14229c75d: add r9, rdx
    r9 = t114;

    // 0x14229c76a: add rax, r9
    rax = t115;

    // 0x14229c777: add rcx, rdx
    rcx = t116;

    // 0x14229c77a: imul rcx, rbx
    rcx = t117;

    // 0x14229c77e: add rax, rcx
    rax = t118;

    // 0x14229c78f: mov r9, qword ptr [rbp - 0x40]
    r9 = v2903;

    // 0x14229c793: imul rax, r9
    rax = t119;

    // 0x14229c797: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4751;

    // 0x14229c79b: imul rdx, r9
    rdx = v6341;

    // 0x14229c7a9: imul rcx, rdx
    rcx = t120;

    // 0x14229c7ad: add rcx, rax
    rcx = t121;

    // 0x14229c7ba: imul r15, rdx
    r15 = t122;

    // 0x14229c7cc: imul rdx, r9
    rdx = t123;

    // 0x14229c7d0: imul rsi, r9
    rsi = t124;

    // 0x14229c7e6: and r9, rax
    r9 = t125;

    // 0x14229c7ed: add r8, r9
    r8 = t126;

    // 0x14229c7f0: add rdx, r15
    rdx = t127;

    // 0x14229c7f3: mov rdi, rdx
    rdi = v6421;

    // 0x14229c7f6: imul rdi, qword ptr [rbp - 0x28]
    rdi = t128;

    // 0x14229c7fb: sub r15, rdi
    r15 = t129;

    // 0x14229c7fe: add rsi, r15
    rsi = t130;

    // 0x14229c801: add r8, rsi
    r8 = t131;

    // 0x14229c804: mov r14, qword ptr [rbp - 0x20]
    r14 = v5487;

    // 0x14229c808: imul r8, r14
    r8 = v6451;

    // 0x14229c80c: add rdi, r8
    rdi = t132;

    // 0x14229c80f: add rcx, rdi
    rcx = t133;

    // 0x14229c812: sub rdx, rdi
    rdx = t134;

    // 0x14229c822: mov r9, qword ptr [rbp - 0x88]
    r9 = v2805;

    // 0x14229c82c: add rdi, rsi
    rdi = t135;

    // 0x14229c82f: sub r15, r8
    r15 = t136;

    // 0x14229c832: sub rdi, r8
    rdi = t137;

    // 0x14229c835: mov rsi, r15
    rsi = v6516;

    // 0x14229c838: mov r8, qword ptr [rbp - 0x30]
    r8 = v5521;

    // 0x14229c83c: imul rsi, r8
    rsi = v6532;

    // 0x14229c840: sub rdx, rsi
    rdx = t138;

    // 0x14229c843: mov r11, qword ptr [rbp - 0x18]
    r11 = v5718;

    // 0x14229c84b: sub rdi, rsi
    rdi = t139;

    // 0x14229c84e: add rsi, rdx
    rsi = v6536;

    // 0x14229c851: sub rdi, rdx
    rdi = v6554;

    // 0x14229c85e: add rdx, rdi
    rdx = t140;

    // 0x14229c861: add rcx, rsi
    rcx = t141;

    // 0x14229c864: sub r15, rsi
    r15 = t142;

    // 0x14229c867: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6110;

    // 0x14229c86b: imul rdx, rdi
    rdx = v6580;

    // 0x14229c86f: add rcx, rdx
    rcx = t143;

    // 0x14229c872: sub r15, rdx
    r15 = t144;

    // 0x14229c879: imul r15, rbx
    r15 = t145;

    // 0x14229c87d: add r15, rcx
    r15 = t146;

    // 0x14229c88f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3096;

    // 0x14229c893: and edx, ecx
    rdx = t147;

    // 0x14229c895: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3003;

    // 0x14229c89c: sub rcx, rdx
    rcx = t148;

    // 0x14229c8ab: or r11, r8
    r11 = v6534;

    // 0x14229c8ae: mov r12, qword ptr [rbp - 0x158]
    r12 = v2963;

    // 0x14229c8b5: or r10, r12
    r10 = v6704;

    // 0x14229c8bc: mov r8, r10
    r8 = v6706;

    // 0x14229c8bf: or r8, rdi
    r8 = v6604;

    // 0x14229c8c2: mov r10, rdi
    r10 = v6604;

    // 0x14229c8c5: or r8, rbx
    r8 = t149;

    // 0x14229c8c8: or r8, r11
    r8 = t150;

    // 0x14229c8cb: mov rbx, r11
    rbx = v6697;

    // 0x14229c8d2: imul rcx, r8
    rcx = t151;

    // 0x14229c8da: add rcx, rdx
    rcx = t152;

    // 0x14229c8e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3016;

    // 0x14229c902: imul rdx, r8
    rdx = t153;

    // 0x14229c906: mov rdi, rdx
    rdi = v6824;

    // 0x14229c913: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4268;

    // 0x14229c91a: mov rsi, r11
    rsi = v6832;

    // 0x14229c91d: xor rsi, rdx
    rsi = v6830;

    // 0x14229c924: mov rcx, rsi
    rcx = v6843;

    // 0x14229c92b: mov r8, rsi
    r8 = v6843;

    // 0x14229c935: add rdi, qword ptr [rbp - 0x48]
    rdi = t154;

    // 0x14229c947: xor r11, rdi
    r11 = v6891;

    // 0x14229c94e: mov rcx, r11
    rcx = v6900;

    // 0x14229c955: mov r9, r11
    r9 = v6900;

    // 0x14229c976: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3029;

    // 0x14229c97a: and rax, rsi
    rax = t155;

    // 0x14229c981: or rdx, rax
    rdx = t156;

    // 0x14229c98e: imul rax, rdx
    rax = t157;

    // 0x14229c99c: imul rcx, rdx
    rcx = t158;

    // 0x14229c9a0: add rcx, rsi
    rcx = t159;

    // 0x14229c9a3: mov r8, qword ptr [rbp - 0x28]
    r8 = v5072;

    // 0x14229c9a7: mov r9, r8
    r9 = v7011;

    // 0x14229c9aa: or r9, r10
    r9 = t160;

    // 0x14229c9ad: or r9, r14
    r9 = t161;

    // 0x14229c9b0: mov r10, qword ptr [rbp - 0x10]
    r10 = v6186;

    // 0x14229c9b4: or r9, r10
    r9 = t162;

    // 0x14229c9b7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4500;

    // 0x14229c9be: or r9, rsi
    r9 = v7031;

    // 0x14229c9c1: mov r11, qword ptr [rbp - 0x100]
    r11 = v4734;

    // 0x14229c9c8: or r9, r11
    r9 = v7040;

    // 0x14229c9cb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4615;

    // 0x14229c9d2: or r9, rdi
    r9 = v7049;

    // 0x14229c9d5: or r9, rbx
    r9 = t163;

    // 0x14229c9d8: imul r9, rcx
    r9 = t164;

    // 0x14229c9dc: add r9, rax
    r9 = t165;

    // 0x14229c9df: mov rax, qword ptr [rbp - 0xc8]
    rax = v5656;

    // 0x14229ca03: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5049;

    // 0x14229ca0a: or rcx, qword ptr [rbp - 0xf8]
    rcx = t166;

    // 0x14229ca11: setne al
    rax = t167;

    // 0x14229ca17: mov rcx, rdi
    rcx = v7056;

    // 0x14229ca25: mov r14, qword ptr [rbp - 0x30]
    r14 = v5521;

    // 0x14229ca32: or eax, r10d
    rax = t104;

    // 0x14229ca3f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3055;

    // 0x14229ca4a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3694;

    // 0x14229ca56: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3096;

    // 0x14229ca5a: shr rdx, cl
    rdx = t168;

    // 0x14229ca5d: imul r10, rax
    r10 = t169;

    // 0x14229ca61: add r10, rsi
    r10 = t170;

    // 0x14229ca68: mov rax, qword ptr [rbp - 0x98]
    rax = v3057;

    // 0x14229ca6f: sub rax, rdx
    rax = t171;

    // 0x14229ca72: imul rax, qword ptr [rbp - 0x38]
    rax = t172;

    // 0x14229ca77: add rax, rdx
    rax = t173;

    // 0x14229ca98: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3070;

    // 0x14229cab3: imul r13, qword ptr [rbp - 0x78]
    r13 = v7317;

    // 0x14229cabb: mov r12, r11
    r12 = v7301;

    // 0x14229cac4: mov rsi, r12
    rsi = v7347;

    // 0x14229cacb: add r13, rsi
    r13 = v7329;

    // 0x14229cace: mov rax, qword ptr [rbp - 0x138]
    rax = v3971;

    // 0x14229caef: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3130;

    // 0x14229caf6: mov r8, rbx
    r8 = v7391;

    // 0x14229caf9: xor r8, r10
    r8 = v7389;

    // 0x14229cb00: mov rcx, r8
    rcx = v7402;

    // 0x14229cb07: mov rax, r8
    rax = v7402;

    // 0x14229cb22: xor rbx, r8
    rbx = v7442;

    // 0x14229cb29: mov rcx, rbx
    rcx = v7451;

    // 0x14229cb30: mov r10, rbx
    r10 = v7451;

    // 0x14229cb51: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7381;

    // 0x14229cb77: add rsi, rdx
    rsi = v7507;

    // 0x14229cb84: mov rax, qword ptr [rbp - 0x130]
    rax = v4200;

    // 0x14229cb8b: add rax, rdi
    rax = v7571;

    // 0x14229cb8e: add r11, rdi
    r11 = v7563;

    // 0x14229cb9a: imul rcx, r14
    rcx = v7535;

    // 0x14229cba1: mov rsi, rax
    rsi = v7589;

    // 0x14229cbb2: sub rsi, r12
    rsi = v7627;

    // 0x14229cbb5: sub r11, r12
    r11 = v7635;

    // 0x14229cbb8: add rdx, r12
    rdx = v7643;

    // 0x14229cbbb: imul rsi, qword ptr [rbp - 0x70]
    rsi = v7655;

    // 0x14229cbd3: imul r11, qword ptr [rbp - 0x10]
    r11 = t174;

    // 0x14229cbd8: add r8, r11
    r8 = t175;

    // 0x14229cbe0: mov r12, qword ptr [rbp - 0x58]
    r12 = v3029;

    // 0x14229cbe4: mov ecx, r12d
    rcx = t176;

    // 0x14229cbe7: and ecx, esi
    rcx = t177;

    // 0x14229cbee: mov edx, r12d
    rdx = t178;

    // 0x14229cbf1: and edx, eax
    rdx = t179;

    // 0x14229cbf3: add edx, edx
    rdx = t180;

    // 0x14229cbf5: add eax, r12d
    rax = t181;

    // 0x14229cbf8: and eax, esi
    rax = t182;

    // 0x14229cbfa: neg edx
    rdx = t183;

    // 0x14229cbfc: lea edi, [r12 + rdx]
    rdi = t184;

    // 0x14229cc00: add edi, 0x98ed7
    rdi = t185;

    // 0x14229cc06: and edi, esi
    rdi = t186;

    // 0x14229cc08: mov rdx, r12
    rdx = v7723;

    // 0x14229cc0b: shr rdx, 0x18
    rdx = t187;

    // 0x14229cc0f: mov r14d, edx
    r14 = t188;

    // 0x14229cc12: and r14d, esi
    r14 = t189;

    // 0x14229cc15: shr r12, 0x17
    r12 = t190;

    // 0x14229cc19: and r12d, 0xffca9c5e
    r12 = t191;

    // 0x14229cc25: seta r13b
    r13 = t192;

    // 0x14229cc29: mov r11, qword ptr [rbp - 0x170]
    r11 = v3782;

    // 0x14229cc30: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4013;

    // 0x14229cc37: mov r10, qword ptr [rbp - 0x148]
    r10 = v4306;

    // 0x14229cc44: adc edx, 0xffe54e2f
    rdx = t193;

    // 0x14229cc4a: mov ecx, edx
    rcx = t193;

    // 0x14229cc4c: sub ecx, r12d
    rcx = t194;

    // 0x14229cc4f: sub ecx, r13d
    rcx = t195;

    // 0x14229cc52: mov eax, ecx
    rax = t195;

    // 0x14229cc54: shl rcx, 0x18
    rcx = t196;

    // 0x14229cc58: or rdi, rcx
    rdi = t197;

    // 0x14229cc5b: and eax, esi
    rax = t198;

    // 0x14229cc5d: and edx, esi
    rdx = t199;

    // 0x14229cc5f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3029;

    // 0x14229cc63: mov rsi, rbx
    rsi = v7942;

    // 0x14229cc66: shr rsi, 0x30
    rsi = t200;

    // 0x14229cc6a: shr rbx, 0x2f
    rbx = t201;

    // 0x14229cc6e: and ebx, 0x157b
    rbx = t202;

    // 0x14229cc74: mov r11, qword ptr [rbp - 0x80]
    r11 = v3694;

    // 0x14229cc86: or r12d, r13d
    r12 = t203;

    // 0x14229cc89: neg r12d
    r12 = t204;

    // 0x14229cc95: sete cl
    rcx = t205;

    // 0x14229cc98: and ecx, r13d
    rcx = t206;

    // 0x14229cca0: seta r10b
    r10 = t207;

    // 0x14229cca4: or r10d, ecx
    r10 = t208;

    // 0x14229cca7: add r10d, ebx
    r10 = t209;

    // 0x14229ccaa: imul r10d, r11d
    r10 = t210;

    // 0x14229ccb1: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x14229ccb8: mov r11, qword ptr [rbp - 0x68]
    r11 = v6320;

    // 0x14229ccc5: mov rax, qword ptr [rbp - 0x90]
    rax = v6777;

    // 0x14229ccd1: mov rax, qword ptr [rbp - 0x48]
    rax = v6872;

    // 0x14229ccdf: mov rax, qword ptr [rbp - 0x50]
    rax = v7238;

    // 0x14229cceb: mov rax, qword ptr [rbp - 0x98]
    rax = v7271;

    // 0x14229cd02: adc si, 0
    rsi = t211;

    // 0x14229cd06: lea eax, [rsi + r10]
    rax = t212;

    // 0x14229cd0a: add eax, 0xabd
    rax = t213;

    // 0x14229cd19: and rcx, rdi
    rcx = t214;

    // 0x14229cd1c: shl rax, 0x30
    rax = t215;

    // 0x14229cd20: or rcx, rax
    rcx = t216;

    // 0x14229cd23: mov rax, qword ptr [rbp - 0x178]
    rax = v3083;

    // 0x14229cd2a: sub rax, rcx
    rax = t217;

    // 0x14229cd2d: imul rax, qword ptr [rbp - 0x38]
    rax = t218;

    // 0x14229cd32: add rax, rcx
    rax = t219;

    // 0x14229cd3d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6706;

    // 0x14229cd41: or rdi, qword ptr [rbp - 0x60]
    rdi = v6697;

    // 0x14229cd45: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3109;

    // 0x14229cd4c: sub rsi, rcx
    rsi = t220;

    // 0x14229cd4f: imul rdi, rsi
    rdi = v8260;

    // 0x14229cd53: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3016;

    // 0x14229cd5a: sub rdx, rcx
    rdx = t221;

    // 0x14229cd5d: lea rax, [rdi + rcx]
    rax = t222;

    // 0x14229cd61: sub rdx, rdi
    rdx = t223;

    // 0x14229cd64: mov rcx, rsi
    rcx = v8260;

    // 0x14229cd6a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6110;

    // 0x14229cd6e: imul rdx, rbx
    rdx = v8284;

    // 0x14229cd72: add rax, rdx
    rax = t224;

    // 0x14229cd75: sub rcx, rdx
    rcx = t225;

    // 0x14229cd78: mov r10, qword ptr [rbp - 0x10]
    r10 = v6186;

    // 0x14229cd7c: imul rcx, r10
    rcx = t226;

    // 0x14229cd80: add rcx, rax
    rcx = t227;

    // 0x14229cd9c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4751;

    // 0x14229cda0: imul rax, rsi
    rax = v8351;

    // 0x14229cda4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5275;

    // 0x14229cdbb: mov r14, qword ptr [rbp - 0x30]
    r14 = v5521;

    // 0x14229cdbf: imul rcx, r14
    rcx = v8377;

    // 0x14229cdc3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6204;

    // 0x14229cdca: sub rdi, rax
    rdi = t228;

    // 0x14229cdcd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x14229cdda: sub rdi, rcx
    rdi = t229;

    // 0x14229cdea: mov r9, qword ptr [rbp - 0x18]
    r9 = v5718;

    // 0x14229cdf2: sub rdi, rcx
    rdi = v8419;

    // 0x14229cdff: add rdi, r8
    rdi = t230;

    // 0x14229ce02: add rcx, rax
    rcx = v8411;

    // 0x14229ce12: imul rdi, r10
    rdi = t231;

    // 0x14229ce16: add rax, rdi
    rax = t232;

    // 0x14229ce47: imul rax, rsi
    rax = v8531;

    // 0x14229ce55: imul rcx, rsi
    rcx = v8537;

    // 0x14229ce66: imul rdx, qword ptr [rbp - 0x28]
    rdx = t233;

    // 0x14229ce6b: sub rcx, rdx
    rcx = t234;

    // 0x14229ce78: add rsi, rcx
    rsi = t235;

    // 0x14229ce7b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8567;

    // 0x14229ce80: sub rcx, rsi
    rcx = t236;

    // 0x14229ce83: mov rdi, rcx
    rdi = v8579;

    // 0x14229ce86: imul rdi, r14
    rdi = v8587;

    // 0x14229ce8a: sub rcx, rdi
    rcx = t237;

    // 0x14229ce97: add r8, rcx
    r8 = t238;

    // 0x14229ce9e: sub rcx, r8
    rcx = v8593;

    // 0x14229ceab: add r9, rcx
    r9 = t239;

    // 0x14229ceae: imul r9, rbx
    r9 = v8625;

    // 0x14229ceb2: sub rcx, r9
    rcx = t240;

    // 0x14229ceb5: imul rcx, r10
    rcx = t241;

    // 0x14229cec0: add rax, rdx
    rax = t242;

    // 0x14229cec3: add rax, rsi
    rax = t243;

    // 0x14229cec6: add rax, rdi
    rax = t244;

    // 0x14229cec9: add rax, r8
    rax = v8673;

    // 0x14229cecc: add rax, r9
    rax = t245;

    // 0x14229cecf: add rax, rcx
    rax = t246;

    // 0x14229cedc: add rcx, rax
    rcx = t247;

    // 0x14229cedf: add rcx, r11
    rcx = t248;

    // 0x14229cee9: pop rbp
    rbp = v2057;

    // 0x14041376b: mov rsp, r12
    rsp = v8073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6641;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8099;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8112;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7076;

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
    r9 = v8149;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7713;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8230;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041377b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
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
    *(uint8_t*)0x7fff001fee97 = t263;
    *(uint8_t*)0x7fff001fee96 = t264;
    *(uint8_t*)0x7fff001fee95 = t265;
    *(uint8_t*)0x7fff001fee94 = t266;
    *(uint8_t*)0x7fff001fee93 = t267;
    *(uint8_t*)0x7fff001fee92 = t268;
    *(uint8_t*)0x7fff001fee91 = t269;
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
    *(uint8_t*)0x7fff001feecf = t270;
    *(uint8_t*)0x7fff001feece = t271;
    *(uint8_t*)0x7fff001feecd = t272;
    *(uint8_t*)0x7fff001feecc = t273;
    *(uint8_t*)0x7fff001feecb = t274;
    *(uint8_t*)0x7fff001feeca = t275;
    *(uint8_t*)0x7fff001feec9 = t276;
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
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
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
    *(uint8_t*)0x7fff001fef2f = t284;
    *(uint8_t*)0x7fff001fef2e = t285;
    *(uint8_t*)0x7fff001fef2d = t286;
    *(uint8_t*)0x7fff001fef2c = t287;
    *(uint8_t*)0x7fff001fef2b = t288;
    *(uint8_t*)0x7fff001fef2a = t289;
    *(uint8_t*)0x7fff001fef29 = t290;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t319;
    *(uint8_t*)0x7fff001fef9e = t320;
    *(uint8_t*)0x7fff001fef9d = t321;
    *(uint8_t*)0x7fff001fef9c = t322;
    *(uint8_t*)0x7fff001fef9b = t323;
    *(uint8_t*)0x7fff001fef9a = t324;
    *(uint8_t*)0x7fff001fef99 = t325;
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
    *(uint8_t*)0x7fff001fefb7 = t326;
    *(uint8_t*)0x7fff001fefb6 = t327;
    *(uint8_t*)0x7fff001fefb5 = t328;
    *(uint8_t*)0x7fff001fefb4 = t329;
    *(uint8_t*)0x7fff001fefb3 = t330;
    *(uint8_t*)0x7fff001fefb2 = t331;
    *(uint8_t*)0x7fff001fefb1 = t332;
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

    // 0x1403c08eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400637af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400637c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14229bbec: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14229bbfb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xcb;
    *(uint8_t*)0x7fff001fed7e = 0xb5;
    *(uint8_t*)0x7fff001fed7d = 0x2e;
    *(uint8_t*)0x7fff001fed7c = 0x5a;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0xce;
    *(uint8_t*)0x7fff001fed79 = 0x81;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14229bc29: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14229bc4a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7707b30c9f428f9;

    // 0x14229bc4d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14229bc5d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7707b30c9f428fa;

    // 0x14229bc67: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x14229bc70: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t333;
    *(uint8_t*)0x7fff001fedf6 = t334;
    *(uint8_t*)0x7fff001fedf5 = t335;
    *(uint8_t*)0x7fff001fedf4 = t336;
    *(uint8_t*)0x7fff001fedf3 = t337;
    *(uint8_t*)0x7fff001fedf2 = t338;
    *(uint8_t*)0x7fff001fedf1 = t339;
    *(uint64_t*)0x7fff001fedf0 = v2903;

    // 0x14229bc80: cmp r13, rax
    *(bytes<0>*)<sym> = 0x19335db10fee8910;

    // 0x14229bc87: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2933;

    // 0x14229bc98: cmp r13, rax
    *(bytes<0>*)<sym> = 0x19335db10fee890f;

    // 0x14229bc9f: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2963;

    // 0x14229bcb8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t340;
    *(uint8_t*)0x7fff001feda6 = t341;
    *(uint8_t*)0x7fff001feda5 = t342;
    *(uint8_t*)0x7fff001feda4 = t343;
    *(uint8_t*)0x7fff001feda3 = t344;
    *(uint8_t*)0x7fff001feda2 = t345;
    *(uint8_t*)0x7fff001feda1 = t346;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x14229bcc4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3016;

    // 0x14229bcd0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v3029;

    // 0x14229bcdc: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t354;
    *(uint8_t*)0x7fff001fedfe = t355;
    *(uint8_t*)0x7fff001fedfd = t356;
    *(uint8_t*)0x7fff001fedfc = t357;
    *(uint8_t*)0x7fff001fedfb = t358;
    *(uint8_t*)0x7fff001fedfa = t359;
    *(uint8_t*)0x7fff001fedf9 = t360;
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x14229bcf0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v3057;

    // 0x14229bcff: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x14229bd0e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t368;
    *(uint8_t*)0x7fff001fecbe = t369;
    *(uint8_t*)0x7fff001fecbd = t370;
    *(uint8_t*)0x7fff001fecbc = t371;
    *(uint8_t*)0x7fff001fecbb = t372;
    *(uint8_t*)0x7fff001fecba = t373;
    *(uint8_t*)0x7fff001fecb9 = t374;
    *(uint64_t*)0x7fff001fecb8 = v3083;

    // 0x14229bd1d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t375;
    *(uint8_t*)0x7fff001fede6 = t376;
    *(uint8_t*)0x7fff001fede5 = t377;
    *(uint8_t*)0x7fff001fede4 = t378;
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint64_t*)0x7fff001fede0 = v3096;

    // 0x14229bd29: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t382;
    *(uint8_t*)0x7fff001fecb6 = t383;
    *(uint8_t*)0x7fff001fecb5 = t384;
    *(uint8_t*)0x7fff001fecb4 = t385;
    *(uint8_t*)0x7fff001fecb3 = t386;
    *(uint8_t*)0x7fff001fecb2 = t387;
    *(uint8_t*)0x7fff001fecb1 = t388;
    *(uint64_t*)0x7fff001fecb0 = v3109;

    // 0x14229bda9: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x14229bddf: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x14229be54: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229be94: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed77 = t354;
    *(uint8_t*)0x7fff001fed76 = t355;
    *(uint8_t*)0x7fff001fed75 = t356;
    *(uint8_t*)0x7fff001fed74 = t357;
    *(uint8_t*)0x7fff001fed73 = t358;
    *(uint8_t*)0x7fff001fed72 = t359;
    *(uint8_t*)0x7fff001fed71 = t360;
    *(uint64_t*)0x7fff001fed70 = v3042;

    // 0x14229bef2: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3463;

    // 0x14229bf00: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3055;

    // 0x14229bf66: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xec;
    *(uint64_t*)0x7fff001fecc0 = v3782;

    // 0x14229bfde: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0x8b;
    *(uint8_t*)0x7fff001fedb5 = 0x57;
    *(uint8_t*)0x7fff001fedb4 = 0x87;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0x4;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v3694;

    // 0x14229bfe5: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x95;
    *(uint8_t*)0x7fff001fed16 = 0x1;
    *(uint8_t*)0x7fff001fed15 = 0x35;
    *(uint8_t*)0x7fff001fed14 = 0xd5;
    *(uint8_t*)0x7fff001fed13 = 0x4a;
    *(uint8_t*)0x7fff001fed12 = 0x5a;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v3913;

    // 0x14229c003: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3943;

    // 0x14229c017: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0xaf;
    *(uint8_t*)0x7fff001fecfe = 0x7d;
    *(uint8_t*)0x7fff001fecfd = 0x4f;
    *(uint8_t*)0x7fff001fecfc = 0x8e;
    *(uint8_t*)0x7fff001fecfb = 0x39;
    *(uint8_t*)0x7fff001fecfa = 0x7c;
    *(uint8_t*)0x7fff001fecf9 = 0xa1;
    *(uint64_t*)0x7fff001fecf8 = v3971;

    // 0x14229c02b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3992;

    // 0x14229c037: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3;
    *(uint64_t*)0x7fff001fecc8 = v4013;

    // 0x14229c096: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229c09e: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229c0b9: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x46;
    *(uint8_t*)0x7fff001fed06 = 0x50;
    *(uint8_t*)0x7fff001fed05 = 0x54;
    *(uint8_t*)0x7fff001fed04 = 0x5b;
    *(uint8_t*)0x7fff001fed03 = 0x62;
    *(uint8_t*)0x7fff001fed02 = 0x92;
    *(uint8_t*)0x7fff001fed01 = 0x1b;
    *(uint64_t*)0x7fff001fed00 = v4200;

    // 0x14229c116: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x46;
    *(uint8_t*)0x7fff001fecee = 0x50;
    *(uint8_t*)0x7fff001feced = 0x54;
    *(uint8_t*)0x7fff001fecec = 0x5b;
    *(uint8_t*)0x7fff001feceb = 0x62;
    *(uint8_t*)0x7fff001fecea = 0x92;
    *(uint8_t*)0x7fff001fece9 = 0x1b;
    *(uint64_t*)0x7fff001fece8 = v4306;

    // 0x14229c167: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x14229c186: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x66;
    *(uint8_t*)0x7fff001fecd6 = 0x6c;
    *(uint8_t*)0x7fff001fecd5 = 0xe0;
    *(uint8_t*)0x7fff001fecd4 = 0xa1;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xe4;
    *(uint8_t*)0x7fff001fecd1 = 0xa1;
    *(uint64_t*)0x7fff001fecd0 = v4449;

    // 0x14229c1af: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4500;

    // 0x14229c1c3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4268;

    // 0x14229c1f3: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fed70 = v4568;

    // 0x14229c214: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4615;

    // 0x14229c257: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed77 = 0x13;
    *(uint8_t*)0x7fff001fed76 = 0xa3;
    *(uint8_t*)0x7fff001fed75 = 0xb2;
    *(uint8_t*)0x7fff001fed74 = 0x28;
    *(uint8_t*)0x7fff001fed73 = 0x28;
    *(uint8_t*)0x7fff001fed72 = 0xc5;
    *(uint8_t*)0x7fff001fed71 = 0x16;
    *(uint64_t*)0x7fff001fed70 = v4686;

    // 0x14229c271: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229c277: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4734;

    // 0x14229c28b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4751;

    // 0x14229c340: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v4969;

    // 0x14229c387: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t396;
    *(uint8_t*)0x7fff001fed56 = t397;
    *(uint8_t*)0x7fff001fed55 = t398;
    *(uint8_t*)0x7fff001fed54 = t399;
    *(uint8_t*)0x7fff001fed53 = t400;
    *(uint8_t*)0x7fff001fed52 = t401;
    *(uint8_t*)0x7fff001fed51 = t402;
    *(uint64_t*)0x7fff001fed50 = v5049;

    // 0x14229c396: and ecx, esi
    *(bytes<0>*)<sym> = t403;

    // 0x14229c39b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t404;
    *(uint8_t*)0x7fff001fee0e = t405;
    *(uint8_t*)0x7fff001fee0d = t406;
    *(uint8_t*)0x7fff001fee0c = t407;
    *(uint8_t*)0x7fff001fee0b = t408;
    *(uint8_t*)0x7fff001fee0a = t409;
    *(uint8_t*)0x7fff001fee09 = t410;
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x14229c447: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x16;
    *(uint8_t*)0x7fff001fed0e = 0xd3;
    *(uint8_t*)0x7fff001fed0d = 0x4c;
    *(uint8_t*)0x7fff001fed0c = 0x49;
    *(uint8_t*)0x7fff001fed0b = 0x63;
    *(uint8_t*)0x7fff001fed0a = 0x75;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v5275;

    // 0x14229c4bc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x67;
    *(uint8_t*)0x7fff001fed66 = 0xd0;
    *(uint8_t*)0x7fff001fed65 = 0x92;
    *(uint8_t*)0x7fff001fed64 = 0x20;
    *(uint8_t*)0x7fff001fed63 = 0x10;
    *(uint8_t*)0x7fff001fed62 = 0x82;
    *(uint8_t*)0x7fff001fed61 = 0x96;
    *(uint64_t*)0x7fff001fed60 = v5408;

    // 0x14229c4dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe8;
    *(uint8_t*)0x7fff001fed5e = 0x4a;
    *(uint8_t*)0x7fff001fed5d = 0x67;
    *(uint8_t*)0x7fff001fed5c = 0x5c;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0x1f;
    *(uint64_t*)0x7fff001fed58 = v5448;

    // 0x14229c4f9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5487;

    // 0x14229c514: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5521;

    // 0x14229c57d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xd9;
    *(uint8_t*)0x7fff001fed6e = 0x2c;
    *(uint8_t*)0x7fff001fed6d = 0x7c;
    *(uint8_t*)0x7fff001fed6c = 0xbe;
    *(uint8_t*)0x7fff001fed6b = 0x7;
    *(uint8_t*)0x7fff001fed6a = 0x49;
    *(uint8_t*)0x7fff001fed69 = 0xa0;
    *(uint64_t*)0x7fff001fed68 = v5656;

    // 0x14229c5b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5718;

    // 0x14229c5bf: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xa8;
    *(uint8_t*)0x7fff001fed1e = 0x91;
    *(uint8_t*)0x7fff001fed1d = 0x99;
    *(uint8_t*)0x7fff001fed1c = 0x31;
    *(uint8_t*)0x7fff001fed1b = 0x93;
    *(uint8_t*)0x7fff001fed1a = 0xb;
    *(uint8_t*)0x7fff001fed19 = 0x77;
    *(uint64_t*)0x7fff001fed18 = v5747;

    // 0x14229c5e7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t411;
    *(uint8_t*)0x7fff001fedce = t412;
    *(uint8_t*)0x7fff001fedcd = t413;
    *(uint8_t*)0x7fff001fedcc = t414;
    *(uint8_t*)0x7fff001fedcb = t415;
    *(uint8_t*)0x7fff001fedca = t416;
    *(uint8_t*)0x7fff001fedc9 = t417;
    *(uint64_t*)0x7fff001fedc8 = v5805;

    // 0x14229c6f2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6110;

    // 0x14229c72a: and ebx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x14229c736: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v6204;

    // 0x14229c781: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v6320;

    // 0x14229c875: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v6186;

    // 0x14229c893: and edx, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x14229c8b8: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6706;

    // 0x14229c8ce: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6697;

    // 0x14229c8d6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v6742;

    // 0x14229c8dd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t448;
    *(uint8_t*)0x7fff001feda6 = t449;
    *(uint8_t*)0x7fff001feda5 = t450;
    *(uint8_t*)0x7fff001feda4 = t451;
    *(uint8_t*)0x7fff001feda3 = t452;
    *(uint8_t*)0x7fff001feda2 = t453;
    *(uint8_t*)0x7fff001feda1 = t454;
    *(uint64_t*)0x7fff001feda0 = v6777;

    // 0x14229c939: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t455;
    *(uint8_t*)0x7fff001fedee = t456;
    *(uint8_t*)0x7fff001feded = t457;
    *(uint8_t*)0x7fff001fedec = t458;
    *(uint8_t*)0x7fff001fedeb = t459;
    *(uint8_t*)0x7fff001fedea = t460;
    *(uint8_t*)0x7fff001fede9 = t461;
    *(uint64_t*)0x7fff001fede8 = v6872;

    // 0x14229ca64: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t462;
    *(uint8_t*)0x7fff001fede6 = t463;
    *(uint8_t*)0x7fff001fede5 = t464;
    *(uint8_t*)0x7fff001fede4 = t465;
    *(uint8_t*)0x7fff001fede3 = t466;
    *(uint8_t*)0x7fff001fede2 = t467;
    *(uint8_t*)0x7fff001fede1 = t468;
    *(uint64_t*)0x7fff001fede0 = v7238;

    // 0x14229ca7a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t469;
    *(uint8_t*)0x7fff001fed9e = t470;
    *(uint8_t*)0x7fff001fed9d = t471;
    *(uint8_t*)0x7fff001fed9c = t472;
    *(uint8_t*)0x7fff001fed9b = t473;
    *(uint8_t*)0x7fff001fed9a = t474;
    *(uint8_t*)0x7fff001fed99 = t475;
    *(uint64_t*)0x7fff001fed98 = v7271;

    // 0x14229cbe4: mov ecx, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x14229cbe7: and ecx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x14229cbee: mov edx, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x14229cbf1: and edx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x14229cbf3: add edx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x14229cbf5: add eax, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x14229cbf8: and eax, esi
    *(bytes<0>*)<sym> = t481;

    // 0x14229cbfa: neg edx
    *(bytes<0>*)<sym> = t482;

    // 0x14229cbfc: lea edi, [r12 + rdx]
    *(bytes<0>*)<sym> = t483;

    // 0x14229cc00: add edi, 0x98ed7
    *(bytes<0>*)<sym> = t484;

    // 0x14229cc06: and edi, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14229cc0f: mov r14d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x14229cc12: and r14d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x14229cc19: and r12d, 0xffca9c5e
    *(bytes<0>*)<sym> = t488;

    // 0x14229cc23: cmp edi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x14229cc3e: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v7860;

    // 0x14229cc42: cmp eax, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x14229cc44: adc edx, 0xffe54e2f
    *(bytes<0>*)<sym> = t491;

    // 0x14229cc4c: sub ecx, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x14229cc4f: sub ecx, r13d
    *(bytes<0>*)<sym> = t493;

    // 0x14229cc5b: and eax, esi
    *(bytes<0>*)<sym> = t494;

    // 0x14229cc5d: and edx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14229cc6e: and ebx, 0x157b
    *(bytes<0>*)<sym> = t496;

    // 0x14229cc86: or r12d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x14229cc89: neg r12d
    *(bytes<0>*)<sym> = t498;

    // 0x14229cc8e: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t499;

    // 0x14229cc98: and ecx, r13d
    *(bytes<0>*)<sym> = t500;

    // 0x14229cc9e: cmp eax, edx
    *(bytes<0>*)<sym> = t501;

    // 0x14229cca4: or r10d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x14229cca7: add r10d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x14229ccaa: imul r10d, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x14229ccae: cmp edx, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x14229ccbc: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v8075;

    // 0x14229ccc0: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v6641;

    // 0x14229cccc: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v8099;

    // 0x14229ccd5: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t527;
    *(uint8_t*)0x7fff001fee8e = t528;
    *(uint8_t*)0x7fff001fee8d = t529;
    *(uint8_t*)0x7fff001fee8c = t530;
    *(uint8_t*)0x7fff001fee8b = t531;
    *(uint8_t*)0x7fff001fee8a = t532;
    *(uint8_t*)0x7fff001fee89 = t533;
    *(uint64_t*)0x7fff001fee88 = v8112;

    // 0x14229ccda: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t534;
    *(uint8_t*)0x7fff001fee96 = t535;
    *(uint8_t*)0x7fff001fee95 = t536;
    *(uint8_t*)0x7fff001fee94 = t537;
    *(uint8_t*)0x7fff001fee93 = t538;
    *(uint8_t*)0x7fff001fee92 = t539;
    *(uint8_t*)0x7fff001fee91 = t540;
    *(uint64_t*)0x7fff001fee90 = v7076;

    // 0x14229cce3: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t541;
    *(uint8_t*)0x7fff001feeee = t542;
    *(uint8_t*)0x7fff001feeed = t543;
    *(uint8_t*)0x7fff001feeec = t544;
    *(uint8_t*)0x7fff001feeeb = t545;
    *(uint8_t*)0x7fff001feeea = t546;
    *(uint8_t*)0x7fff001feee9 = t547;
    *(uint64_t*)0x7fff001feee8 = v8136;

    // 0x14229ccf2: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t548;
    *(uint8_t*)0x7fff001fef2e = t549;
    *(uint8_t*)0x7fff001fef2d = t550;
    *(uint8_t*)0x7fff001fef2c = t551;
    *(uint8_t*)0x7fff001fef2b = t552;
    *(uint8_t*)0x7fff001fef2a = t553;
    *(uint8_t*)0x7fff001fef29 = t554;
    *(uint64_t*)0x7fff001fef28 = v8149;

    // 0x14229ccfa: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t555;
    *(uint8_t*)0x7fff001fef36 = t556;
    *(uint8_t*)0x7fff001fef35 = t557;
    *(uint8_t*)0x7fff001fef34 = t558;
    *(uint8_t*)0x7fff001fef33 = t559;
    *(uint8_t*)0x7fff001fef32 = t560;
    *(uint8_t*)0x7fff001fef31 = t561;
    *(uint64_t*)0x7fff001fef30 = v7713;

    // 0x14229cd06: lea eax, [rsi + r10]
    *(bytes<0>*)<sym> = t562;

    // 0x14229cd0a: add eax, 0xabd
    *(bytes<0>*)<sym> = t563;

    // 0x14229cd35: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v8230;

    // 0x14229cd83: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v8330;

    // 0x14229ce19: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v8483;

    // 0x14229ce35: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x62;
    *(uint8_t*)0x7fff001fefe6 = 0x81;
    *(uint8_t*)0x7fff001fefe5 = 0x96;
    *(uint8_t*)0x7fff001fefe4 = 0x72;
    *(uint8_t*)0x7fff001fefe3 = 0x27;
    *(uint8_t*)0x7fff001fefe2 = 0xea;
    *(uint8_t*)0x7fff001fefe1 = 0x3a;
    *(uint64_t*)0x7fff001fefe0 = v8512;

    // 0x14041376e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x140413773;

    // 0x14041377b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x14041377f;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t585;
    *(uint8_t*)0x4650545b62921b7e = t585;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t586;
    *(uint8_t*)0x4650545b62921b7e = t586;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t587;
    *(uint8_t*)0x4650545b62921b7e = t587;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t588;
    *(uint8_t*)0x4650545b62921b7e = t588;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t589;
    *(uint8_t*)0x4650545b62921b7e = t589;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t590;
    *(uint8_t*)0x4650545b62921b7e = t590;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t591;
    *(uint8_t*)0x4650545b62921b7e = t591;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t592;
    *(uint8_t*)0x4650545b62921b7e = t592;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t593;
    *(uint8_t*)0x4650545b62921b7e = t593;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t594;
    *(uint8_t*)0x4650545b62921b7e = t594;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t595;
    *(uint8_t*)0x4650545b62921b7e = t595;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t596;
    *(uint8_t*)0x4650545b62921b7e = t596;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t597;
    *(uint8_t*)0x4650545b62921b7e = t597;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t598;
    *(uint8_t*)0x4650545b62921b7e = t598;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t599;
    *(uint8_t*)0x4650545b62921b7e = t599;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t600;
    *(uint8_t*)0x4650545b62921b7e = t600;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t601;
    *(uint8_t*)0x4650545b62921b7e = t601;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t602;
    *(uint8_t*)0x4650545b62921b7e = t602;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t603;
    *(uint8_t*)0x4650545b62921b7e = t603;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t604;
    *(uint8_t*)0x4650545b62921b7e = t604;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t605;
    *(uint8_t*)0x4650545b62921b7e = t605;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t606;
    *(uint8_t*)0x4650545b62921b7e = t606;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t607;
    *(uint8_t*)0x4650545b62921b7e = t607;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t608;
    *(uint8_t*)0x4650545b62921b7e = t608;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t609;
    *(uint8_t*)0x4650545b62921b7e = t609;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t610;
    *(uint8_t*)0x4650545b62921b7e = t610;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t611;
    *(uint8_t*)0x4650545b62921b7e = t611;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t612;
    *(uint8_t*)0x4650545b62921b7e = t612;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t613;
    *(uint8_t*)0x4650545b62921b7e = t613;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t614;
    *(uint8_t*)0x4650545b62921b7e = t614;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t615;
    *(uint8_t*)0x4650545b62921b7e = t615;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t616;
    *(uint8_t*)0x4650545b62921b7e = t616;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t617;
    *(uint8_t*)0x4650545b62921b7e = t617;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t618;
    *(uint8_t*)0x4650545b62921b7e = t618;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t619;
    *(uint8_t*)0x4650545b62921b7e = t619;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t620;
    *(uint8_t*)0x4650545b62921b7e = t620;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t621;
    *(uint8_t*)0x4650545b62921b7e = t621;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t622;
    *(uint8_t*)0x4650545b62921b7e = t622;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t623;
    *(uint8_t*)0x4650545b62921b7e = t623;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t624;
    *(uint8_t*)0x4650545b62921b7e = t624;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t625;
    *(uint8_t*)0x4650545b62921b7e = t625;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t626;
    *(uint8_t*)0x4650545b62921b7e = t626;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t627;
    *(uint8_t*)0x4650545b62921b7e = t627;
```
