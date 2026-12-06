# Devirtualized pseudocode — chain driver_1404055e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404055e1` |
| seed | `0x98ac71f306ae45a0` |
| insns_emulated | `4000` |
| expected_insns | `1072` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735712` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 991 |
| raw mem_writes | 7146 |
| stmts after lifting | 8137 |
| constant-only writes before fold | 7042 |
| constant-only writes after fold  | 7042 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 6503 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735714
```

## CSE common sub-expressions

```
    t1 = (v3700 - v3148)
    t2 = (v3715 + v3707)
    t3 = (v3980 ^ v3976)
    t4 = (v3982 * v3976)
    t5 = (v3993 >> 0x3c)
    t6 = (v4002 >> 0x20)
    t7 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
    t8 = (v4011 ^ v3989)
    t9 = (v4029 ^ v4027)
   t10 = (v4031 * v4027)
   t11 = (v4042 >> 0x3c)
   t12 = (v4051 >> 0x20)
   t13 = (v4053 >> (zext<64>(extract<7:0>(v4044)) & 0x3f))
   t14 = (v4025 * v3976)
   t15 = (v4060 ^ v4038)
   t16 = (v4071 * v4027)
   t17 = (v4078 ^ v4067)
   t18 = (v4091 ^ v4089)
   t19 = (v4095 * v4089)
   t20 = (v4106 >> 0x3c)
   t21 = (v4115 >> 0x20)
   t22 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
   t23 = (v4131 ^ v4082)
   t24 = (v4124 ^ v4102)
   t25 = (v4140 * v4089)
   t26 = (v4147 ^ v4067)
   t27 = (v4169 ^ v4151)
   t28 = (v4171 | v4133)
   t29 = (v4187 ^ v4185)
   t30 = (v4189 * v4185)
   t31 = (v4200 >> 0x3c)
   t32 = (v4209 >> 0x20)
   t33 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t34 = (v4218 ^ v4196)
   t35 = (v4225 * v4185)
   t36 = (v4232 ^ v4067)
   t37 = (v4243 ^ v4236)
   t38 = (v4245 | v4178)
   t39 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4601)
   t41 = (v4823 + v4764)
   t42 = (v4875 | v4602)
   t43 = (v4907 * v4889)
   t44 = (v4764 - v4909)
   t45 = (v4924 + v4258)
   t46 = (v4978 + v4258)
   t47 = (v5400 - v5387)
   t48 = (v4772 - v5504)
   t49 = concat(extract<63:8>(v5960), 0x1)
   t50 = (v6096 ^ v6092)
   t51 = (v6098 * v6092)
   t52 = (v6109 >> 0x3c)
   t53 = (v6118 >> 0x20)
   t54 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
   t55 = (v6127 ^ v6105)
   t56 = (v6147 * v6092)
   t57 = (v6160 ^ v6158)
   t58 = (v6162 * v6158)
   t59 = (v6173 >> 0x3c)
   t60 = (v6182 >> 0x20)
   t61 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t62 = (v6191 ^ v6169)
   t63 = (v6198 * v6158)
   t64 = (v6205 ^ v6154)
   t65 = (v6216 + v6209)
   t66 = (v6228 ^ v6226)
   t67 = (v6230 * v6226)
   t68 = (v6241 >> 0x3c)
   t69 = (v6250 >> 0x20)
   t70 = (v6252 >> (zext<64>(extract<7:0>(v6243)) & 0x3f))
   t71 = (v6259 ^ v6237)
   t72 = (v6266 * v6226)
   t73 = (v6273 ^ v6154)
   t74 = (v6286 ^ v6284)
   t75 = (v6288 * v6284)
   t76 = (v6299 >> 0x3c)
   t77 = (v6308 >> 0x20)
   t78 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
   t79 = (v6324 ^ v6277)
   t80 = (v6317 ^ v6295)
   t81 = (v6333 * v6284)
   t82 = (v6340 ^ v6154)
   t83 = (v6351 ^ v6344)
   t84 = (v6353 | v6326)
   t85 = concat(0x0, ((v6372 == 1) ? 0x1 : 0x0))
   t86 = (v6378 ^ v6376)
   t87 = (v6380 * v6376)
   t88 = (v6391 >> 0x3c)
   t89 = (v6400 >> 0x20)
   t90 = (v6402 >> (zext<64>(extract<7:0>(v6393)) & 0x3f))
   t91 = (v6409 ^ v6387)
   t92 = (v6416 * v6376)
   t93 = (v6423 ^ v6154)
   t94 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6453)
   t96 = (v6463 ^ v6461)
   t97 = (v6465 * v6461)
   t98 = (v6476 >> 0x3c)
   t99 = (v6485 >> 0x20)
  t100 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
  t101 = (v6454 * v6218)
  t102 = (v6494 ^ v6472)
  t103 = (v6505 * v6461)
  t104 = (v6512 ^ v4067)
  t105 = (v6565 - v6501)
  t106 = (v6578 + 0x45ac4)
  t107 = (v6594 + v6501)
  t108 = (v6606 - v6598)
  t109 = (v6616 + v6608)
  t110 = (v6618 * v4602)
  t111 = (v6626 + v6598)
  t112 = (v6707 - v6670)
  t113 = (v6721 - v6670)
  t114 = (v6723 - v6717)
  t115 = (v6752 + v6731)
  t116 = (v6766 ^ v6762)
  t117 = (v6768 * v6762)
  t118 = (v6779 >> 0x3c)
  t119 = (v6788 >> 0x20)
  t120 = (v6790 >> (zext<64>(extract<7:0>(v6781)) & 0x3f))
  t121 = (v6806 ^ v6804)
  t122 = (v6810 * v6804)
  t123 = (v6821 >> 0x3c)
  t124 = (v6830 >> 0x20)
  t125 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
  t126 = (v6797 ^ v6775)
  t127 = (v6846 * v6762)
  t128 = (v6839 ^ v6817)
  t129 = (v6857 * v6804)
  t130 = (v6853 ^ v6864)
  t131 = (v6875 ^ v6868)
  t132 = (v6886 ^ v6884)
  t133 = (v6888 * v6884)
  t134 = (v6899 >> 0x3c)
  t135 = (v6908 >> 0x20)
  t136 = (v6910 >> (zext<64>(extract<7:0>(v6901)) & 0x3f))
  t137 = (v6917 ^ v6895)
  t138 = (v6924 * v6884)
  t139 = (v6931 ^ v6864)
  t140 = (v6942 ^ v6935)
  t141 = (v6981 + v6670)
  t142 = (v6991 - v6983)
  t143 = (v6944 | v6877)
  t144 = concat(extract<63:8>(v6877), ((v7012 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v6877), 0x0)
  t146 = (v7025 ^ v7023)
  t147 = (v7027 * v7023)
  t148 = (v7038 >> 0x3c)
  t149 = (v7047 >> 0x20)
  t150 = (v7049 >> (zext<64>(extract<7:0>(v7040)) & 0x3f))
  t151 = (v7056 ^ v7034)
  t152 = (v7063 * v7023)
  t153 = (v7070 ^ v6864)
  t154 = concat(0x0, ((v7096 == 1) ? 0x1 : 0x0))
  t155 = (v7102 ^ v7100)
  t156 = (v7104 * v7100)
  t157 = (v7115 >> 0x3c)
  t158 = (v7124 >> 0x20)
  t159 = (v7126 >> (zext<64>(extract<7:0>(v7117)) & 0x3f))
  t160 = (v7133 ^ v7111)
  t161 = (v7149 * v7100)
  t162 = (v7156 ^ v6864)
  t163 = (v7167 + v7160)
  t164 = (v7160 - v6670)
  t165 = (v7177 - v6717)
  t166 = (v7209 + v7201)
  t167 = (v6983 + v7219)
  t168 = (v7229 + v7241)
  t169 = (v7261 - v7263)
  t170 = (v7277 * v7263)
  t171 = (v7283 * v7263)
  t172 = (v7273 + v7263)
  t173 = (v7279 - v7273)
  t174 = (v7285 - v7273)
  t175 = (v7426 - v7424)
  t176 = (v7463 + v4909)
  t177 = (v7475 + v7467)
  t178 = (v7524 * v7551)
  t179 = (v7534 + v7558)
  t180 = (v7657 - v7659)
  t181 = (v7661 * v7542)
  t182 = (v7669 + v7659)
  t183 = (v7681 - v7673)
  t184 = (v7259 - v7714)
  t185 = (v7716 * v7551)
  t186 = (v7724 + v7714)
  t187 = (v7749 - v7747)
  t188 = (v7784 - v7782)
  t189 = (v7819 - v7817)
  t190 = (v7901 + v6516)
  t191 = (v7909 * v7925)
  t192 = (v7917 - v7927)
  t193 = (v7939 + v7931)
  t194 = (v7949 + v7927)
  t195 = (v7714 - v7971)
  t196 = (v7987 + v7979)
  t197 = (v7997 + v7971)
  t198 = (v8051 - v8061)
  t199 = (v8071 + v8063)
  t200 = (v8061 + v8083)
  t201 = (v7925 | v7885)
  t202 = (v8154 * v8147)
  t203 = (v8147 * v8160)
  t204 = (v8166 + v8162)
  t205 = (v8162 - v8176)
  t206 = (v8188 + v8180)
  t207 = (v8190 + 0xbd4e4)
  t208 = (v8218 + v8210)
  t209 = (v8156 + v8041)
  t210 = (v8232 + v8176)
  t211 = (v8264 + v8256)
  t212 = (v8266 + v7251)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v3005)
  t298 = extract<55:48>(v3005)
  t299 = extract<47:40>(v3005)
  t300 = extract<39:32>(v3005)
  t301 = extract<31:24>(v3005)
  t302 = extract<23:16>(v3005)
  t303 = extract<15:8>(v3005)
  t304 = extract<63:56>(v3018)
  t305 = extract<55:48>(v3018)
  t306 = extract<47:40>(v3018)
  t307 = extract<39:32>(v3018)
  t308 = extract<31:24>(v3018)
  t309 = extract<23:16>(v3018)
  t310 = extract<15:8>(v3018)
  t311 = extract<63:56>(v3044)
  t312 = extract<55:48>(v3044)
  t313 = extract<47:40>(v3044)
  t314 = extract<39:32>(v3044)
  t315 = extract<31:24>(v3044)
  t316 = extract<23:16>(v3044)
  t317 = extract<15:8>(v3044)
  t318 = extract<63:56>(v3057)
  t319 = extract<55:48>(v3057)
  t320 = extract<47:40>(v3057)
  t321 = extract<39:32>(v3057)
  t322 = extract<31:24>(v3057)
  t323 = extract<23:16>(v3057)
  t324 = extract<15:8>(v3057)
  t325 = extract<63:56>(v3083)
  t326 = extract<55:48>(v3083)
  t327 = extract<47:40>(v3083)
  t328 = extract<39:32>(v3083)
  t329 = extract<31:24>(v3083)
  t330 = extract<23:16>(v3083)
  t331 = extract<15:8>(v3083)
  t332 = extract<63:56>(v3109)
  t333 = extract<55:48>(v3109)
  t334 = extract<47:40>(v3109)
  t335 = extract<39:32>(v3109)
  t336 = extract<31:24>(v3109)
  t337 = extract<23:16>(v3109)
  t338 = extract<15:8>(v3109)
  t339 = extract<63:56>(v3122)
  t340 = extract<55:48>(v3122)
  t341 = extract<47:40>(v3122)
  t342 = extract<39:32>(v3122)
  t343 = extract<31:24>(v3122)
  t344 = extract<23:16>(v3122)
  t345 = extract<15:8>(v3122)
  t346 = extract<63:56>(v3135)
  t347 = extract<55:48>(v3135)
  t348 = extract<47:40>(v3135)
  t349 = extract<39:32>(v3135)
  t350 = extract<31:24>(v3135)
  t351 = extract<23:16>(v3135)
  t352 = extract<15:8>(v3135)
  t353 = extract<63:56>(v3148)
  t354 = extract<55:48>(v3148)
  t355 = extract<47:40>(v3148)
  t356 = extract<39:32>(v3148)
  t357 = extract<31:24>(v3148)
  t358 = extract<23:16>(v3148)
  t359 = extract<15:8>(v3148)
  t360 = extract<63:56>(v3161)
  t361 = extract<55:48>(v3161)
  t362 = extract<47:40>(v3161)
  t363 = extract<39:32>(v3161)
  t364 = extract<31:24>(v3161)
  t365 = extract<23:16>(v3161)
  t366 = extract<15:8>(v3161)
  t367 = extract<63:56>(v3174)
  t368 = extract<55:48>(v3174)
  t369 = extract<47:40>(v3174)
  t370 = extract<39:32>(v3174)
  t371 = extract<31:24>(v3174)
  t372 = extract<23:16>(v3174)
  t373 = extract<15:8>(v3174)
  t374 = extract<63:56>(v4067)
  t375 = extract<55:48>(v4067)
  t376 = extract<47:40>(v4067)
  t377 = extract<39:32>(v4067)
  t378 = extract<31:24>(v4067)
  t379 = extract<23:16>(v4067)
  t380 = extract<15:8>(v4067)
  t381 = extract<63:56>(v4430)
  t382 = extract<55:48>(v4430)
  t383 = extract<47:40>(v4430)
  t384 = extract<39:32>(v4430)
  t385 = extract<31:24>(v4430)
  t386 = extract<23:16>(v4430)
  t387 = extract<15:8>(v4430)
  t388 = (extract<31:0>(v4599) & 0x1)
  t389 = extract<63:56>(v4602)
  t390 = extract<55:48>(v4602)
  t391 = extract<47:40>(v4602)
  t392 = extract<39:32>(v4602)
  t393 = extract<31:24>(v4601)
  t394 = extract<23:16>(v4601)
  t395 = extract<15:8>(v4601)
  t396 = extract<63:56>(v4258)
  t397 = extract<55:48>(v4258)
  t398 = extract<47:40>(v4258)
  t399 = extract<39:32>(v4258)
  t400 = extract<31:24>(v4258)
  t401 = extract<23:16>(v4258)
  t402 = extract<15:8>(v4258)
  t403 = extract<63:56>(v4776)
  t404 = extract<55:48>(v4776)
  t405 = extract<47:40>(v4776)
  t406 = extract<39:32>(v4776)
  t407 = extract<31:24>(v4776)
  t408 = extract<23:16>(v4776)
  t409 = extract<15:8>(v4776)
  t410 = extract<63:56>(v4791)
  t411 = extract<55:48>(v4791)
  t412 = extract<47:40>(v4791)
  t413 = extract<39:32>(v4791)
  t414 = extract<31:24>(v4791)
  t415 = extract<23:16>(v4791)
  t416 = extract<15:8>(v4791)
  t417 = extract<63:56>(v4806)
  t418 = extract<55:48>(v4806)
  t419 = extract<47:40>(v4806)
  t420 = extract<39:32>(v4806)
  t421 = extract<31:24>(v4806)
  t422 = extract<23:16>(v4806)
  t423 = extract<15:8>(v4806)
  t424 = extract<63:56>(v4889)
  t425 = extract<55:48>(v4889)
  t426 = extract<47:40>(v4889)
  t427 = extract<39:32>(v4889)
  t428 = extract<31:24>(v4889)
  t429 = extract<23:16>(v4889)
  t430 = extract<15:8>(v4889)
  t431 = extract<63:56>(v4909)
  t432 = extract<55:48>(v4909)
  t433 = extract<47:40>(v4909)
  t434 = extract<39:32>(v4909)
  t435 = extract<31:24>(v4909)
  t436 = extract<23:16>(v4909)
  t437 = extract<15:8>(v4909)
  t438 = extract<63:56>(v4934)
  t439 = extract<55:48>(v4934)
  t440 = extract<47:40>(v4934)
  t441 = extract<39:32>(v4934)
  t442 = extract<31:24>(v4934)
  t443 = extract<23:16>(v4934)
  t444 = extract<15:8>(v4934)
  t445 = extract<63:56>(v4988)
  t446 = extract<55:48>(v4988)
  t447 = extract<47:40>(v4988)
  t448 = extract<39:32>(v4988)
  t449 = extract<31:24>(v4988)
  t450 = extract<23:16>(v4988)
  t451 = extract<15:8>(v4988)
  t452 = extract<63:56>(v5138)
  t453 = extract<55:48>(v5138)
  t454 = extract<47:40>(v5138)
  t455 = extract<39:32>(v5138)
  t456 = extract<31:24>(v5138)
  t457 = extract<23:16>(v5138)
  t458 = extract<15:8>(v5138)
  t459 = extract<63:56>(v5155)
  t460 = extract<55:48>(v5155)
  t461 = extract<47:40>(v5155)
  t462 = extract<39:32>(v5155)
  t463 = extract<31:24>(v5155)
  t464 = extract<23:16>(v5155)
  t465 = extract<15:8>(v5155)
  t466 = extract<63:56>(v5170)
  t467 = extract<55:48>(v5170)
  t468 = extract<47:40>(v5170)
  t469 = extract<39:32>(v5170)
  t470 = extract<31:24>(v5170)
  t471 = extract<23:16>(v5170)
  t472 = extract<15:8>(v5170)
  t473 = extract<63:56>(v5387)
  t474 = extract<55:48>(v5387)
  t475 = extract<47:40>(v5387)
  t476 = extract<39:32>(v5387)
  t477 = extract<31:24>(v5387)
  t478 = extract<23:16>(v5387)
  t479 = extract<15:8>(v5387)
  t480 = extract<63:56>(v5504)
  t481 = extract<55:48>(v5504)
  t482 = extract<47:40>(v5504)
  t483 = extract<39:32>(v5504)
  t484 = extract<31:24>(v5504)
  t485 = extract<23:16>(v5504)
  t486 = extract<15:8>(v5504)
  t487 = extract<63:56>(v5525)
  t488 = extract<55:48>(v5525)
  t489 = extract<47:40>(v5525)
  t490 = extract<39:32>(v5525)
  t491 = extract<31:24>(v5525)
  t492 = extract<23:16>(v5525)
  t493 = extract<15:8>(v5525)
  t494 = (v6427 - v6434)
  t495 = (extract<31:0>(v6451) & extract<31:0>(v6374))
  t496 = extract<63:56>(v6516)
  t497 = extract<55:48>(v6516)
  t498 = extract<47:40>(v6516)
  t499 = extract<39:32>(v6516)
  t500 = extract<31:24>(v6516)
  t501 = extract<23:16>(v6516)
  t502 = extract<15:8>(v6516)
  t503 = extract<63:56>(v6501)
  t504 = extract<55:48>(v6501)
  t505 = extract<47:40>(v6501)
  t506 = extract<39:32>(v6501)
  t507 = extract<31:24>(v6501)
  t508 = extract<23:16>(v6501)
  t509 = extract<15:8>(v6501)
  t510 = extract<63:56>(v6717)
  t511 = extract<55:48>(v6717)
  t512 = extract<47:40>(v6717)
  t513 = extract<39:32>(v6717)
  t514 = extract<31:24>(v6717)
  t515 = extract<23:16>(v6717)
  t516 = extract<15:8>(v6717)
  t517 = (v7074 - v7081)
  t518 = extract<63:56>(v7251)
  t519 = extract<55:48>(v7251)
  t520 = extract<47:40>(v7251)
  t521 = extract<39:32>(v7251)
  t522 = extract<31:24>(v7251)
  t523 = extract<23:16>(v7251)
  t524 = extract<15:8>(v7251)
  t525 = extract<63:56>(v7351)
  t526 = extract<55:48>(v7351)
  t527 = extract<47:40>(v7351)
  t528 = extract<39:32>(v7351)
  t529 = extract<31:24>(v7351)
  t530 = extract<23:16>(v7351)
  t531 = extract<15:8>(v7351)
  t532 = extract<63:56>(v7440)
  t533 = extract<55:48>(v7440)
  t534 = extract<47:40>(v7440)
  t535 = extract<39:32>(v7440)
  t536 = extract<31:24>(v7440)
  t537 = extract<23:16>(v7440)
  t538 = extract<15:8>(v7440)
  t539 = extract<63:56>(v7491)
  t540 = extract<55:48>(v7491)
  t541 = extract<47:40>(v7491)
  t542 = extract<39:32>(v7491)
  t543 = extract<31:24>(v7491)
  t544 = extract<23:16>(v7491)
  t545 = extract<15:8>(v7491)
  t546 = extract<63:56>(v7562)
  t547 = extract<55:48>(v7562)
  t548 = extract<47:40>(v7562)
  t549 = extract<39:32>(v7562)
  t550 = extract<31:24>(v7562)
  t551 = extract<23:16>(v7562)
  t552 = extract<15:8>(v7562)
  t553 = extract<63:56>(v7695)
  t554 = extract<55:48>(v7695)
  t555 = extract<47:40>(v7695)
  t556 = extract<39:32>(v7695)
  t557 = extract<31:24>(v7695)
  t558 = extract<23:16>(v7695)
  t559 = extract<15:8>(v7695)
  t560 = extract<63:56>(v7728)
  t561 = extract<55:48>(v7728)
  t562 = extract<47:40>(v7728)
  t563 = extract<39:32>(v7728)
  t564 = extract<31:24>(v7728)
  t565 = extract<23:16>(v7728)
  t566 = extract<15:8>(v7728)
  t567 = extract<63:56>(v7763)
  t568 = extract<55:48>(v7763)
  t569 = extract<47:40>(v7763)
  t570 = extract<39:32>(v7763)
  t571 = extract<31:24>(v7763)
  t572 = extract<23:16>(v7763)
  t573 = extract<15:8>(v7763)
  t574 = extract<63:56>(v7798)
  t575 = extract<55:48>(v7798)
  t576 = extract<47:40>(v7798)
  t577 = extract<39:32>(v7798)
  t578 = extract<31:24>(v7798)
  t579 = extract<23:16>(v7798)
  t580 = extract<15:8>(v7798)
  t581 = extract<63:56>(v7833)
  t582 = extract<55:48>(v7833)
  t583 = extract<47:40>(v7833)
  t584 = extract<39:32>(v7833)
  t585 = extract<31:24>(v7833)
  t586 = extract<23:16>(v7833)
  t587 = extract<15:8>(v7833)
  t588 = extract<63:56>(v8011)
  t589 = extract<55:48>(v8011)
  t590 = extract<47:40>(v8011)
  t591 = extract<39:32>(v8011)
  t592 = extract<31:24>(v8011)
  t593 = extract<23:16>(v8011)
  t594 = extract<15:8>(v8011)
  t595 = extract<63:56>(v8103)
  t596 = extract<55:48>(v8103)
  t597 = extract<47:40>(v8103)
  t598 = extract<39:32>(v8103)
  t599 = extract<31:24>(v8103)
  t600 = extract<23:16>(v8103)
  t601 = extract<15:8>(v8103)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016c75a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f7ef70: mov rbp, rsp
    rbp = v2770;

    // 0x141f7ef7a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f7ef85: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141f7ef8d: mov rsi, r12
    rsi = v2673;

    // 0x141f7ef90: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141f7efaf: mov rdx, r13
    rdx = v2822;

    // 0x141f7eff1: mov r10, r8
    r10 = v2897;

    // 0x141f7f02e: or r14, r10
    r14 = v2899;

    // 0x141f7f031: imul rcx, r14
    rcx = v2842;

    // 0x141f7f042: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x141f7f04d: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x141f7f060: mov r9, qword ptr [rsi + 0x50]
    r9 = v2054;

    // 0x141f7f06b: mov r15, qword ptr [rsi + 0x88]
    r15 = v2058;

    // 0x141f7f076: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x141f7f084: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x141f7f092: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x141f7f09d: mov r11, qword ptr [rsi + 0xf8]
    r11 = v2053;

    // 0x141f7f0ab: mov rdx, qword ptr [rsi + 0x100]
    rdx = v2055;

    // 0x141f7f0b9: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2057;

    // 0x141f7f0c7: mov rbx, qword ptr [rsi + 0x150]
    rbx = v2403;

    // 0x141f7f0d5: mov r8, qword ptr [rsi + 0x158]
    r8 = v2059;

    // 0x141f7f0e3: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x141f7f109: mov rcx, r13
    rcx = v2822;

    // 0x141f7f11c: imul rdx, r14
    rdx = v3221;

    // 0x141f7f141: mov rcx, r13
    rcx = v2822;

    // 0x141f7f154: imul rdx, r14
    rdx = v3283;

    // 0x141f7f179: mov rcx, r13
    rcx = v2822;

    // 0x141f7f18c: imul rdx, r14
    rdx = v3345;

    // 0x141f7f1b1: mov rcx, r13
    rcx = v2822;

    // 0x141f7f1c4: imul rdx, r14
    rdx = v3407;

    // 0x141f7f1e9: mov rcx, r13
    rcx = v2822;

    // 0x141f7f1fc: imul rdx, r14
    rdx = v3469;

    // 0x141f7f221: mov rax, r13
    rax = v2822;

    // 0x141f7f234: imul rcx, r14
    rcx = v3531;

    // 0x141f7f24b: mov rax, r13
    rax = v2822;

    // 0x141f7f25e: imul rcx, r14
    rcx = v3580;

    // 0x141f7f274: mov rsi, rdx
    rsi = v3609;

    // 0x141f7f2ac: add r11, rdx
    r11 = v3678;

    // 0x141f7f2bc: sub rax, rbx
    rax = t1;

    // 0x141f7f2c9: add r15, rax
    r15 = t2;

    // 0x141f7f2cc: mov rcx, rdi
    rcx = v2805;

    // 0x141f7f3ad: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3005;

    // 0x141f7f3b4: mov rax, rdi
    rax = v3978;

    // 0x141f7f3b7: xor rax, r9
    rax = t3;

    // 0x141f7f3ba: imul rax, r9
    rax = t4;

    // 0x141f7f3be: mov rcx, rax
    rcx = v3989;

    // 0x141f7f3c1: shr rcx, 0x3c
    rcx = t5;

    // 0x141f7f3c5: mov rdx, rax
    rdx = v3989;

    // 0x141f7f3c8: shr rdx, 0x20
    rdx = t6;

    // 0x141f7f3cc: shr rdx, cl
    rdx = t7;

    // 0x141f7f3cf: xor rdx, rax
    rdx = t8;

    // 0x141f7f3d2: mov rbx, rdx
    rbx = v4018;

    // 0x141f7f3df: mov rdx, rdi
    rdx = v3978;

    // 0x141f7f3e2: xor rdx, r8
    rdx = t9;

    // 0x141f7f3e5: imul rdx, r8
    rdx = t10;

    // 0x141f7f3e9: mov rcx, rdx
    rcx = v4038;

    // 0x141f7f3ec: shr rcx, 0x3c
    rcx = t11;

    // 0x141f7f3f0: mov rax, rdx
    rax = v4038;

    // 0x141f7f3f3: shr rax, 0x20
    rax = t12;

    // 0x141f7f3f7: shr rax, cl
    rax = t13;

    // 0x141f7f3fa: imul rbx, r9
    rbx = t14;

    // 0x141f7f3fe: xor rax, rdx
    rax = t15;

    // 0x141f7f401: imul rax, r8
    rax = t16;

    // 0x141f7f405: xor rax, rbx
    rax = t17;

    // 0x141f7f412: mov rsi, rdi
    rsi = v3978;

    // 0x141f7f415: mov r8, rdi
    r8 = v3978;

    // 0x141f7f418: xor rsi, rdx
    rsi = t18;

    // 0x141f7f41b: imul rsi, rdx
    rsi = t19;

    // 0x141f7f41f: mov rcx, rsi
    rcx = v4102;

    // 0x141f7f422: shr rcx, 0x3c
    rcx = t20;

    // 0x141f7f426: mov rdi, rsi
    rdi = v4102;

    // 0x141f7f429: shr rdi, 0x20
    rdi = t21;

    // 0x141f7f42d: shr rdi, cl
    rdi = t22;

    // 0x141f7f43a: xor rcx, rax
    rcx = t23;

    // 0x141f7f43d: xor rdi, rsi
    rdi = t24;

    // 0x141f7f440: imul rdi, rdx
    rdi = t25;

    // 0x141f7f444: xor rdi, rbx
    rdi = t26;

    // 0x141f7f455: xor rax, rdi
    rax = t27;

    // 0x141f7f458: or rax, rcx
    rax = t28;

    // 0x141f7f465: mov rsi, r8
    rsi = v4093;

    // 0x141f7f468: xor rsi, rdx
    rsi = t29;

    // 0x141f7f46b: imul rsi, rdx
    rsi = t30;

    // 0x141f7f46f: mov rcx, rsi
    rcx = v4196;

    // 0x141f7f472: shr rcx, 0x3c
    rcx = t31;

    // 0x141f7f476: mov rdi, rsi
    rdi = v4196;

    // 0x141f7f479: shr rdi, 0x20
    rdi = t32;

    // 0x141f7f47d: shr rdi, cl
    rdi = t33;

    // 0x141f7f480: xor rdi, rsi
    rdi = t34;

    // 0x141f7f483: imul rdi, rdx
    rdi = t35;

    // 0x141f7f487: xor rdi, rbx
    rdi = t36;

    // 0x141f7f494: xor rcx, rdi
    rcx = t37;

    // 0x141f7f497: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3609;

    // 0x141f7f49f: add r15, qword ptr [rbp - 0xc8]
    r15 = v3148;

    // 0x141f7f4a6: mov rsi, qword ptr [rbp - 8]
    rsi = v3767;

    // 0x141f7f4b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3805;

    // 0x141f7f4be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3843;

    // 0x141f7f4ca: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3881;

    // 0x141f7f4d6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3919;

    // 0x141f7f4e2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3957;

    // 0x141f7f4f0: or rcx, rax
    rcx = t38;

    // 0x141f7f4f3: sete dl
    rdx = t39;

    // 0x141f7f4f6: mov rbx, rdx
    rbx = v4382;

    // 0x141f7f503: mov r8, qword ptr [rbp - 0x68]
    r8 = v3096;

    // 0x141f7f507: mov rdx, r8
    rdx = v4388;

    // 0x141f7f50a: xor rdx, rax
    rdx = v4386;

    // 0x141f7f511: mov rcx, rdx
    rcx = v4399;

    // 0x141f7f518: mov r9, rdx
    r9 = v4399;

    // 0x141f7f52c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3135;

    // 0x141f7f548: mov rsi, r8
    rsi = v4388;

    // 0x141f7f54b: xor rsi, rdx
    rsi = v4454;

    // 0x141f7f552: mov rcx, rsi
    rcx = v4465;

    // 0x141f7f559: mov rax, rsi
    rax = v4465;

    // 0x141f7f577: mov rsi, r8
    rsi = v4388;

    // 0x141f7f57a: xor rsi, rdx
    rsi = v4512;

    // 0x141f7f581: mov rcx, rsi
    rcx = v4523;

    // 0x141f7f588: mov rdi, rsi
    rdi = v4523;

    // 0x141f7f5ba: mov r10, rbx
    r10 = v4384;

    // 0x141f7f5bd: and r10d, dword ptr [rbp - 0x48]
    r10 = t40;

    // 0x141f7f5c8: mov rax, qword ptr [rbp - 0x50]
    rax = v2897;

    // 0x141f7f5e1: mov rdi, r8
    rdi = v4388;

    // 0x141f7f5e4: xor rdi, rsi
    rdi = v4640;

    // 0x141f7f5eb: mov rcx, rdi
    rcx = v4651;

    // 0x141f7f5f2: mov r8, rdi
    r8 = v4651;

    // 0x141f7f613: mov r11, rax
    r11 = v4620;

    // 0x141f7f645: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2805;

    // 0x141f7f664: mov rcx, qword ptr [rbp - 8]
    rcx = v4268;

    // 0x141f7f668: mov rcx, qword ptr [rcx + r15]
    rcx = v4258;

    // 0x141f7f673: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4285;

    // 0x141f7f677: mov rcx, qword ptr [rcx + r15]
    rcx = v4258;

    // 0x141f7f67f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4302;

    // 0x141f7f683: mov rcx, qword ptr [rcx + r15]
    rcx = v4258;

    // 0x141f7f690: mov r8, qword ptr [rbp - 0x80]
    r8 = v3057;

    // 0x141f7f694: add r8, rdi
    r8 = t41;

    // 0x141f7f69d: or rdx, rsi
    rdx = v4736;

    // 0x141f7f6ae: mov rax, qword ptr [rbp - 0x88]
    rax = v2954;

    // 0x141f7f6b5: or rax, rcx
    rax = v4860;

    // 0x141f7f6b8: or rax, r10
    rax = t42;

    // 0x141f7f6bb: or rax, rdx
    rax = v4882;

    // 0x141f7f6c5: mov rcx, r8
    rcx = v4825;

    // 0x141f7f6c8: imul rcx, rax
    rcx = t43;

    // 0x141f7f6d0: sub rdi, rcx
    rdi = t44;

    // 0x141f7f6d3: mov rax, qword ptr [rbp - 0x30]
    rax = v4319;

    // 0x141f7f6d7: add rdi, qword ptr [rax + r15]
    rdi = t45;

    // 0x141f7f6df: mov rdx, rsi
    rdx = v4736;

    // 0x141f7f6e2: mov rax, qword ptr [rbp - 0xb0]
    rax = v3031;

    // 0x141f7f705: mov rax, qword ptr [rbp - 0x28]
    rax = v4336;

    // 0x141f7f709: add rcx, qword ptr [rax + r15]
    rcx = t46;

    // 0x141f7f71e: mov r10, qword ptr [rbp - 0x18]
    r10 = v3729;

    // 0x141f7f73f: mov rdx, r13
    rdx = v2822;

    // 0x141f7f752: imul rsi, r14
    rsi = v5057;

    // 0x141f7f776: mov r8, r9
    r8 = v4756;

    // 0x141f7f77f: mov r9, qword ptr [rbp - 0x40]
    r9 = v3609;

    // 0x141f7f787: add rcx, rdi
    rcx = v5114;

    // 0x141f7f78a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4353;

    // 0x141f7f78e: mov rdx, qword ptr [rdx + r15]
    rdx = v4258;

    // 0x141f7f79d: mov rax, qword ptr [rax + r15]
    rax = v4258;

    // 0x141f7f7b2: mov rax, qword ptr [rax + rcx]
    rax = v4258;

    // 0x141f7f7c7: mov rax, r13
    rax = v2822;

    // 0x141f7f804: imul rdx, r14
    rdx = v5204;

    // 0x141f7f819: mov rdx, r15
    rdx = v4772;

    // 0x141f7f81c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3070;

    // 0x141f7f836: imul rsi, r14
    rsi = v5295;

    // 0x141f7f85b: mov rcx, r13
    rcx = v2822;

    // 0x141f7f86e: imul rdx, r14
    rdx = v5357;

    // 0x141f7f882: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3174;

    // 0x141f7f88a: mov rax, r15
    rax = v4772;

    // 0x141f7f88d: sub rax, rdx
    rax = t47;

    // 0x141f7f890: imul rax, r14
    rax = v5402;

    // 0x141f7f8d6: imul rcx, r14
    rcx = v5474;

    // 0x141f7f8ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3018;

    // 0x141f7f8f2: sub r15, rdx
    r15 = t48;

    // 0x141f7f8f5: imul r15, r14
    r15 = v5517;

    // 0x141f7f92d: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5559;

    // 0x141f7f942: imul rdx, r11
    rdx = v5598;

    // 0x141f7f952: mov r10, qword ptr [rbp - 0x68]
    r10 = v3096;

    // 0x141f7f96d: add rdi, rax
    rdi = v5652;

    // 0x141f7f97a: add r10, rdi
    r10 = v5656;

    // 0x141f7f9b9: mov r13, r10
    r13 = v5682;

    // 0x141f7f9c0: mov r14, r10
    r14 = v5682;

    // 0x141f7f9ff: mov rax, r10
    rax = v5682;

    // 0x141f7fa29: mov r9, qword ptr [rbp - 0x60]
    r9 = v3018;

    // 0x141f7fa2d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5525;

    // 0x141f7fa3b: sete r9b
    r9 = t49;

    // 0x141f7fa6b: mov rax, r8
    rax = v6042;

    // 0x141f7fa82: imul rdi, qword ptr [rbp - 0x50]
    rdi = v6072;

    // 0x141f7fa94: mov r10, qword ptr [rbp - 0x58]
    r10 = v3174;

    // 0x141f7fa98: mov r8, r10
    r8 = v6094;

    // 0x141f7fa9b: xor r8, rax
    r8 = t50;

    // 0x141f7fa9e: imul r8, rax
    r8 = t51;

    // 0x141f7faa2: mov rcx, r8
    rcx = v6105;

    // 0x141f7faa5: shr rcx, 0x3c
    rcx = t52;

    // 0x141f7faa9: mov rsi, r8
    rsi = v6105;

    // 0x141f7faac: shr rsi, 0x20
    rsi = t53;

    // 0x141f7fab0: shr rsi, cl
    rsi = t54;

    // 0x141f7fab3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5692;

    // 0x141f7fabb: xor rsi, r8
    rsi = t55;

    // 0x141f7fabe: imul rsi, rax
    rsi = t56;

    // 0x141f7facc: mov rdx, r10
    rdx = v6094;

    // 0x141f7facf: xor rdx, rax
    rdx = t57;

    // 0x141f7fad2: imul rdx, rax
    rdx = t58;

    // 0x141f7fad6: mov rcx, rdx
    rcx = v6169;

    // 0x141f7fad9: shr rcx, 0x3c
    rcx = t59;

    // 0x141f7fadd: mov rdi, rdx
    rdi = v6169;

    // 0x141f7fae0: shr rdi, 0x20
    rdi = t60;

    // 0x141f7fae4: shr rdi, cl
    rdi = t61;

    // 0x141f7fae7: xor rdi, rdx
    rdi = t62;

    // 0x141f7faea: imul rdi, rax
    rdi = t63;

    // 0x141f7faee: xor rdi, rsi
    rdi = t64;

    // 0x141f7fafb: add rax, rdi
    rax = t65;

    // 0x141f7fb08: mov r8, r10
    r8 = v6094;

    // 0x141f7fb0b: xor r8, rdi
    r8 = t66;

    // 0x141f7fb0e: imul r8, rdi
    r8 = t67;

    // 0x141f7fb12: mov rcx, r8
    rcx = v6237;

    // 0x141f7fb15: shr rcx, 0x3c
    rcx = t68;

    // 0x141f7fb19: mov rdx, r8
    rdx = v6237;

    // 0x141f7fb1c: shr rdx, 0x20
    rdx = t69;

    // 0x141f7fb20: shr rdx, cl
    rdx = t70;

    // 0x141f7fb23: xor rdx, r8
    rdx = t71;

    // 0x141f7fb26: imul rdx, rdi
    rdx = t72;

    // 0x141f7fb2a: xor rdx, rsi
    rdx = t73;

    // 0x141f7fb37: mov r8, r10
    r8 = v6094;

    // 0x141f7fb3a: xor r8, rdi
    r8 = t74;

    // 0x141f7fb3d: imul r8, rdi
    r8 = t75;

    // 0x141f7fb41: mov rcx, r8
    rcx = v6295;

    // 0x141f7fb44: shr rcx, 0x3c
    rcx = t76;

    // 0x141f7fb48: mov r9, r8
    r9 = v6295;

    // 0x141f7fb4b: shr r9, 0x20
    r9 = t77;

    // 0x141f7fb4f: shr r9, cl
    r9 = t78;

    // 0x141f7fb5c: xor rcx, rdx
    rcx = t79;

    // 0x141f7fb5f: xor r9, r8
    r9 = t80;

    // 0x141f7fb62: imul r9, rdi
    r9 = t81;

    // 0x141f7fb66: xor r9, rsi
    r9 = t82;

    // 0x141f7fb73: xor rdi, r9
    rdi = t83;

    // 0x141f7fb78: or rdi, rcx
    rdi = t84;

    // 0x141f7fb7b: sete dl
    rdx = t85;

    // 0x141f7fb88: mov r9, r10
    r9 = v6094;

    // 0x141f7fb8b: xor r9, rdi
    r9 = t86;

    // 0x141f7fb8e: imul r9, rdi
    r9 = t87;

    // 0x141f7fb92: mov rcx, r9
    rcx = v6387;

    // 0x141f7fb95: shr rcx, 0x3c
    rcx = t88;

    // 0x141f7fb99: mov r8, r9
    r8 = v6387;

    // 0x141f7fb9c: shr r8, 0x20
    r8 = t89;

    // 0x141f7fba0: shr r8, cl
    r8 = t90;

    // 0x141f7fba3: xor r8, r9
    r8 = t91;

    // 0x141f7fba6: imul r8, rdi
    r8 = t92;

    // 0x141f7fbaa: xor r8, rsi
    r8 = t93;

    // 0x141f7fbbc: sete sil
    rsi = t94;

    // 0x141f7fbc0: and esi, edx
    rsi = t95;

    // 0x141f7fbcc: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3005;

    // 0x141f7fbd3: xor rdi, rdx
    rdi = t96;

    // 0x141f7fbd6: imul rdi, rdx
    rdi = t97;

    // 0x141f7fbda: mov rcx, rdi
    rcx = v6472;

    // 0x141f7fbdd: shr rcx, 0x3c
    rcx = t98;

    // 0x141f7fbe1: mov r8, rdi
    r8 = v6472;

    // 0x141f7fbe4: shr r8, 0x20
    r8 = t99;

    // 0x141f7fbe8: shr r8, cl
    r8 = t100;

    // 0x141f7fbeb: imul rsi, rax
    rsi = t101;

    // 0x141f7fbef: xor r8, rdi
    r8 = t102;

    // 0x141f7fbf2: imul r8, rdx
    r8 = t103;

    // 0x141f7fbf6: xor r8, qword ptr [rbp - 0x78]
    r8 = t104;

    // 0x141f7fbfe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2929;

    // 0x141f7fc1e: sub rax, rsi
    rax = t105;

    // 0x141f7fc21: add rax, 0x45ac4
    rax = t106;

    // 0x141f7fc27: imul rax, rcx
    rax = v6586;

    // 0x141f7fc2b: add rax, rsi
    rax = t107;

    // 0x141f7fc2e: mov rcx, r8
    rcx = v6516;

    // 0x141f7fc31: sub rcx, rax
    rcx = t108;

    // 0x141f7fc3e: add r14, rcx
    r14 = t109;

    // 0x141f7fc41: imul r14, qword ptr [rbp - 0xc0]
    r14 = t110;

    // 0x141f7fc53: mov r8, qword ptr [rbp - 0x68]
    r8 = v3096;

    // 0x141f7fc57: xor r8, rdx
    r8 = v6630;

    // 0x141f7fc5e: mov rcx, r8
    rcx = v6641;

    // 0x141f7fc65: mov rsi, r8
    rsi = v6641;

    // 0x141f7fc6f: add r14, rax
    r14 = t111;

    // 0x141f7fc8b: sub rcx, r14
    rcx = t112;

    // 0x141f7fc8e: imul rcx, qword ptr [rbp - 8]
    rcx = v6709;

    // 0x141f7fc93: mov rax, rsi
    rax = v6689;

    // 0x141f7fc96: sub rax, r14
    rax = t113;

    // 0x141f7fc99: sub rax, rcx
    rax = t114;

    // 0x141f7fc9c: mov r15, rcx
    r15 = v6717;

    // 0x141f7fcad: add rsi, rax
    rsi = t115;

    // 0x141f7fcba: mov rax, qword ptr [rbp - 0x10]
    rax = v4791;

    // 0x141f7fcbe: mov r9, rax
    r9 = v6764;

    // 0x141f7fcc1: xor r9, rdx
    r9 = t116;

    // 0x141f7fcc4: imul r9, rdx
    r9 = t117;

    // 0x141f7fcc8: mov rcx, r9
    rcx = v6775;

    // 0x141f7fccb: shr rcx, 0x3c
    rcx = t118;

    // 0x141f7fccf: mov r8, r9
    r8 = v6775;

    // 0x141f7fcd2: shr r8, 0x20
    r8 = t119;

    // 0x141f7fcd6: shr r8, cl
    r8 = t120;

    // 0x141f7fce3: mov rbx, rax
    rbx = v6764;

    // 0x141f7fce6: mov rdi, rax
    rdi = v6764;

    // 0x141f7fce9: xor rbx, r11
    rbx = t121;

    // 0x141f7fcec: imul rbx, r11
    rbx = t122;

    // 0x141f7fcf0: mov rcx, rbx
    rcx = v6817;

    // 0x141f7fcf3: shr rcx, 0x3c
    rcx = t123;

    // 0x141f7fcf7: mov rax, rbx
    rax = v6817;

    // 0x141f7fcfa: shr rax, 0x20
    rax = t124;

    // 0x141f7fcfe: shr rax, cl
    rax = t125;

    // 0x141f7fd01: xor r8, r9
    r8 = t126;

    // 0x141f7fd04: imul r8, rdx
    r8 = t127;

    // 0x141f7fd08: xor rax, rbx
    rax = t128;

    // 0x141f7fd0b: imul rax, r11
    rax = t129;

    // 0x141f7fd0f: xor r8, rax
    r8 = t130;

    // 0x141f7fd1c: xor rdx, r8
    rdx = t131;

    // 0x141f7fd29: mov r9, rdi
    r9 = v6808;

    // 0x141f7fd2c: xor r9, r8
    r9 = t132;

    // 0x141f7fd2f: imul r9, r8
    r9 = t133;

    // 0x141f7fd33: mov rcx, r9
    rcx = v6895;

    // 0x141f7fd36: shr rcx, 0x3c
    rcx = t134;

    // 0x141f7fd3a: mov r11, r9
    r11 = v6895;

    // 0x141f7fd3d: shr r11, 0x20
    r11 = t135;

    // 0x141f7fd41: shr r11, cl
    r11 = t136;

    // 0x141f7fd44: xor r11, r9
    r11 = t137;

    // 0x141f7fd47: imul r11, r8
    r11 = t138;

    // 0x141f7fd4b: xor r11, rax
    r11 = t139;

    // 0x141f7fd58: xor rcx, r11
    rcx = t140;

    // 0x141f7fd5b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4736;

    // 0x141f7fd62: mov r8, rsi
    r8 = v6754;

    // 0x141f7fd6d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3609;

    // 0x141f7fd76: lea r12, [r15 + r8]
    r12 = v6739;

    // 0x141f7fd7a: add r12, r14
    r12 = t141;

    // 0x141f7fd87: sub r11, r12
    r11 = t142;

    // 0x141f7fd91: or rcx, rdx
    rcx = t143;

    // 0x141f7fd94: sete dl
    rdx = t144;

    // 0x141f7fd97: and dl, sil
    rdx = t145;

    // 0x141f7fda4: mov r15, rdi
    r15 = v6808;

    // 0x141f7fda7: xor r15, r9
    r15 = t146;

    // 0x141f7fdaa: imul r15, r9
    r15 = t147;

    // 0x141f7fdae: mov rcx, r15
    rcx = v7034;

    // 0x141f7fdb1: shr rcx, 0x3c
    rcx = t148;

    // 0x141f7fdb5: mov r13, r15
    r13 = v7034;

    // 0x141f7fdb8: shr r13, 0x20
    r13 = t149;

    // 0x141f7fdbc: shr r13, cl
    r13 = t150;

    // 0x141f7fdbf: xor r13, r15
    r13 = t151;

    // 0x141f7fdc2: imul r13, r9
    r13 = t152;

    // 0x141f7fdc6: xor r13, rax
    r13 = t153;

    // 0x141f7fdd9: sete r8b
    r8 = t154;

    // 0x141f7fde7: mov r13, rdi
    r13 = v6808;

    // 0x141f7fdea: xor r13, r9
    r13 = t155;

    // 0x141f7fded: imul r13, r9
    r13 = t156;

    // 0x141f7fdf1: mov rcx, r13
    rcx = v7111;

    // 0x141f7fdf4: shr rcx, 0x3c
    rcx = t157;

    // 0x141f7fdf8: mov rsi, r13
    rsi = v7111;

    // 0x141f7fdfb: shr rsi, 0x20
    rsi = t158;

    // 0x141f7fdff: shr rsi, cl
    rsi = t159;

    // 0x141f7fe08: xor rsi, r13
    rsi = t160;

    // 0x141f7fe0b: imul rsi, r9
    rsi = t161;

    // 0x141f7fe0f: xor rsi, rax
    rsi = t162;

    // 0x141f7fe1c: add r15, rsi
    r15 = t163;

    // 0x141f7fe1f: sub rsi, r14
    rsi = t164;

    // 0x141f7fe22: sub rsi, qword ptr [rbp - 0x18]
    rsi = t165;

    // 0x141f7fe26: sub rsi, qword ptr [rbp - 0x70]
    rsi = v7185;

    // 0x141f7fe2a: sub rsi, r11
    rsi = v7193;

    // 0x141f7fe37: add rdx, rsi
    rdx = t166;

    // 0x141f7fe3a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2792;

    // 0x141f7fe41: add r12, rdi
    r12 = t167;

    // 0x141f7fe44: add r12, r11
    r12 = v7221;

    // 0x141f7fe55: add r12, rax
    r12 = t168;

    // 0x141f7fe58: add r12, rdx
    r12 = v7243;

    // 0x141f7fe5b: mov rax, qword ptr [rbp - 0x120]
    rax = v3122;

    // 0x141f7fe62: mov rdx, rax
    rdx = v7259;

    // 0x141f7fe65: mov r11, qword ptr [rbp - 0x90]
    r11 = v3005;

    // 0x141f7fe6c: sub rdx, r11
    rdx = t169;

    // 0x141f7fe6f: imul rdx, qword ptr [rbp - 8]
    rdx = v7265;

    // 0x141f7fe7e: imul rsi, r11
    rsi = t170;

    // 0x141f7fe8c: imul r9, r11
    r9 = t171;

    // 0x141f7fe90: lea r14, [rdx + r11]
    r14 = t172;

    // 0x141f7fe94: sub rsi, rdx
    rsi = t173;

    // 0x141f7fe97: sub r9, rdx
    r9 = t174;

    // 0x141f7fe9e: add r14, rsi
    r14 = v7289;

    // 0x141f7fea1: sub r9, rsi
    r9 = v7299;

    // 0x141f7fea4: mov r11, r8
    r11 = v7142;

    // 0x141f7feab: or r11, rbx
    r11 = v7001;

    // 0x141f7feb2: add r9, r14
    r9 = v7311;

    // 0x141f7feb5: mov r13, qword ptr [rbp - 0x130]
    r13 = v2807;

    // 0x141f7fed6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3031;

    // 0x141f7fedd: add rdx, rcx
    rdx = v7389;

    // 0x141f7fee0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4988;

    // 0x141f7fee8: add rsi, rdx
    rsi = v7391;

    // 0x141f7feef: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3044;

    // 0x141f7fef6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5155;

    // 0x141f7fefd: sub rsi, rdx
    rsi = t175;

    // 0x141f7ff04: add rsi, rdx
    rsi = v7424;

    // 0x141f7ff15: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2805;

    // 0x141f7ff20: add rdx, qword ptr [rbp - 0x80]
    rdx = t176;

    // 0x141f7ff2e: add rsi, rdx
    rsi = t177;

    // 0x141f7ff31: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4934;

    // 0x141f7ff39: add rsi, rdx
    rsi = v7477;

    // 0x141f7ff79: mov r14, qword ptr [rbp - 0x88]
    r14 = v4889;

    // 0x141f7ff80: or rbx, r14
    rbx = v7542;

    // 0x141f7ff83: or rbx, r8
    rbx = v7544;

    // 0x141f7ff86: imul r9, rbx
    r9 = t178;

    // 0x141f7ff8a: add rsi, r9
    rsi = t179;

    // 0x141f7ff94: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2867;

    // 0x141f7ff9b: or rdx, qword ptr [rbp - 0x108]
    rdx = v4842;

    // 0x141f7ffa2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3096;

    // 0x141f7ffa6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6042;

    // 0x141f7ffba: add rsi, r9
    rsi = v7592;

    // 0x141f7ffbd: sub rdx, r9
    rdx = v7610;

    // 0x141f7ffc4: add rdx, rsi
    rdx = v7618;

    // 0x141f7ffce: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3109;

    // 0x141f7ffd5: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3083;

    // 0x141f7ffdc: sub rdx, rsi
    rdx = t180;

    // 0x141f7ffdf: imul rdx, r14
    rdx = t181;

    // 0x141f7ffe3: add rdx, rsi
    rdx = t182;

    // 0x141f7ffe6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5138;

    // 0x141f7ffed: sub rcx, rdx
    rcx = t183;

    // 0x141f7fff4: add rcx, rdx
    rcx = v7673;

    // 0x141f7fffe: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5170;

    // 0x141f80002: sub rax, rcx
    rax = t184;

    // 0x141f80005: imul rax, rbx
    rax = t185;

    // 0x141f80009: add rax, rcx
    rax = t186;

    // 0x141f80013: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3135;

    // 0x141f8001a: mov rax, qword ptr [rbp - 0x10]
    rax = v4791;

    // 0x141f8001e: sub rax, rdx
    rax = t187;

    // 0x141f80025: add rax, rdx
    rax = v7747;

    // 0x141f8002f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3148;

    // 0x141f80036: mov rax, qword ptr [rbp - 0x110]
    rax = v4776;

    // 0x141f8003d: sub rax, rdx
    rax = t188;

    // 0x141f80044: add rax, rdx
    rax = v7782;

    // 0x141f8004e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3161;

    // 0x141f80055: mov rax, qword ptr [rbp - 0x20]
    rax = v4806;

    // 0x141f80059: sub rax, rdx
    rax = t189;

    // 0x141f80060: add rax, rdx
    rax = v7817;

    // 0x141f80074: mov rax, qword ptr [rbp - 0xe8]
    rax = v2809;

    // 0x141f8007e: mov r14, rdi
    r14 = v7219;

    // 0x141f80081: mov rsi, rdi
    rsi = v7219;

    // 0x141f80094: mov r10, qword ptr [rbp - 0x48]
    r10 = v6547;

    // 0x141f80098: imul r9, r10
    r9 = v7877;

    // 0x141f800ac: add rbx, qword ptr [rbp - 0x50]
    rbx = t190;

    // 0x141f800b4: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4602;

    // 0x141f800bb: imul rbx, r8
    rbx = t191;

    // 0x141f800bf: sub rsi, rbx
    rsi = t192;

    // 0x141f800cc: add rdi, rsi
    rdi = t193;

    // 0x141f800d2: add r9, rbx
    r9 = t194;

    // 0x141f800d5: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4736;

    // 0x141f800e0: add r9, rdi
    r9 = v7957;

    // 0x141f800e3: sub rcx, r9
    rcx = t195;

    // 0x141f800f0: add rdx, rcx
    rdx = t196;

    // 0x141f800fd: add rsi, r9
    rsi = t197;

    // 0x141f80104: add rsi, rdx
    rsi = v7999;

    // 0x141f8011b: mov rsi, r14
    rsi = v7863;

    // 0x141f8011e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3070;

    // 0x141f8012b: mov rdi, rsi
    rdi = v8043;

    // 0x141f8012e: mov rax, qword ptr [rbp - 0x58]
    rax = v6501;

    // 0x141f80132: sub rdx, rax
    rdx = t198;

    // 0x141f8013f: add rsi, rdx
    rsi = t199;

    // 0x141f80153: add rax, rdx
    rax = t200;

    // 0x141f80156: add rax, rsi
    rax = v8095;

    // 0x141f80165: lea rcx, [r15 + rdx]
    rcx = v8083;

    // 0x141f80177: or r8, r10
    r8 = t201;

    // 0x141f80184: imul rcx, r8
    rcx = t202;

    // 0x141f80192: imul r8, rax
    r8 = t203;

    // 0x141f801a0: add rdx, r8
    rdx = t204;

    // 0x141f801a3: imul rdx, qword ptr [rbp - 8]
    rdx = v8168;

    // 0x141f801a8: sub r8, rdx
    r8 = t205;

    // 0x141f801b5: add rax, r8
    rax = t206;

    // 0x141f801b8: add rax, 0xbd4e4
    rax = t207;

    // 0x141f801c2: sub r8, rax
    r8 = v8180;

    // 0x141f801cf: add rsi, r8
    rsi = t208;

    // 0x141f801d6: add rcx, r9
    rcx = t209;

    // 0x141f801d9: add rcx, rdx
    rcx = t210;

    // 0x141f801dc: add rcx, rax
    rcx = v8240;

    // 0x141f801df: add rcx, rsi
    rcx = v8248;

    // 0x141f801ec: add rax, rcx
    rax = t211;

    // 0x141f801ef: add rax, r12
    rax = t212;

    // 0x141f801f2: mov r12, r13
    r12 = v7359;

    // 0x141f801fc: pop rbp
    rbp = v2057;

    // 0x14041295b: mov rsp, r12
    rsp = v8282;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7351;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7405;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7440;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7491;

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
    rax = v7638;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7695;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7728;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7763;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7798;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7833;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041296b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x1404055f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016c76b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016c77c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f7ef6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f7ef7e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x13;
    *(uint8_t*)0x7fff001fecf6 = 0x1;
    *(uint8_t*)0x7fff001fecf5 = 0xdd;
    *(uint8_t*)0x7fff001fecf4 = 0x6f;
    *(uint8_t*)0x7fff001fecf3 = 0xb6;
    *(uint8_t*)0x7fff001fecf2 = 0xcc;
    *(uint8_t*)0x7fff001fecf1 = 0xd2;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x141f7efcf: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xcadf0bbbec4d84f;

    // 0x141f7efd6: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2867;

    // 0x141f7efea: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xcadf0bbbec4d850;

    // 0x141f7eff4: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2897;

    // 0x141f7f005: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x4c125d621e6585d2;

    // 0x141f7f00c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2929;

    // 0x141f7f01a: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x4c125d621e6585d1;

    // 0x141f7f027: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2954;

    // 0x141f7f03b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2807;

    // 0x141f7f046: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t297;
    *(uint8_t*)0x7fff001feda6 = t298;
    *(uint8_t*)0x7fff001feda5 = t299;
    *(uint8_t*)0x7fff001feda4 = t300;
    *(uint8_t*)0x7fff001feda3 = t301;
    *(uint8_t*)0x7fff001feda2 = t302;
    *(uint8_t*)0x7fff001feda1 = t303;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x141f7f051: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t304;
    *(uint8_t*)0x7fff001fedd6 = t305;
    *(uint8_t*)0x7fff001fedd5 = t306;
    *(uint8_t*)0x7fff001fedd4 = t307;
    *(uint8_t*)0x7fff001fedd3 = t308;
    *(uint8_t*)0x7fff001fedd2 = t309;
    *(uint8_t*)0x7fff001fedd1 = t310;
    *(uint64_t*)0x7fff001fedd0 = v3018;

    // 0x141f7f059: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3031;

    // 0x141f7f064: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t311;
    *(uint8_t*)0x7fff001fed0e = t312;
    *(uint8_t*)0x7fff001fed0d = t313;
    *(uint8_t*)0x7fff001fed0c = t314;
    *(uint8_t*)0x7fff001fed0b = t315;
    *(uint8_t*)0x7fff001fed0a = t316;
    *(uint8_t*)0x7fff001fed09 = t317;
    *(uint64_t*)0x7fff001fed08 = v3044;

    // 0x141f7f072: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t318;
    *(uint8_t*)0x7fff001fedb6 = t319;
    *(uint8_t*)0x7fff001fedb5 = t320;
    *(uint8_t*)0x7fff001fedb4 = t321;
    *(uint8_t*)0x7fff001fedb3 = t322;
    *(uint8_t*)0x7fff001fedb2 = t323;
    *(uint8_t*)0x7fff001fedb1 = t324;
    *(uint64_t*)0x7fff001fedb0 = v3057;

    // 0x141f7f07d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3070;

    // 0x141f7f08b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t325;
    *(uint8_t*)0x7fff001fecee = t326;
    *(uint8_t*)0x7fff001feced = t327;
    *(uint8_t*)0x7fff001fecec = t328;
    *(uint8_t*)0x7fff001feceb = t329;
    *(uint8_t*)0x7fff001fecea = t330;
    *(uint8_t*)0x7fff001fece9 = t331;
    *(uint64_t*)0x7fff001fece8 = v3083;

    // 0x141f7f099: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x141f7f0a4: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t332;
    *(uint8_t*)0x7fff001fecfe = t333;
    *(uint8_t*)0x7fff001fecfd = t334;
    *(uint8_t*)0x7fff001fecfc = t335;
    *(uint8_t*)0x7fff001fecfb = t336;
    *(uint8_t*)0x7fff001fecfa = t337;
    *(uint8_t*)0x7fff001fecf9 = t338;
    *(uint64_t*)0x7fff001fecf8 = v3109;

    // 0x141f7f0b2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t339;
    *(uint8_t*)0x7fff001fed16 = t340;
    *(uint8_t*)0x7fff001fed15 = t341;
    *(uint8_t*)0x7fff001fed14 = t342;
    *(uint8_t*)0x7fff001fed13 = t343;
    *(uint8_t*)0x7fff001fed12 = t344;
    *(uint8_t*)0x7fff001fed11 = t345;
    *(uint64_t*)0x7fff001fed10 = v3122;

    // 0x141f7f0c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t346;
    *(uint8_t*)0x7fff001fed66 = t347;
    *(uint8_t*)0x7fff001fed65 = t348;
    *(uint8_t*)0x7fff001fed64 = t349;
    *(uint8_t*)0x7fff001fed63 = t350;
    *(uint8_t*)0x7fff001fed62 = t351;
    *(uint8_t*)0x7fff001fed61 = t352;
    *(uint64_t*)0x7fff001fed60 = v3135;

    // 0x141f7f0ce: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t353;
    *(uint8_t*)0x7fff001fed6e = t354;
    *(uint8_t*)0x7fff001fed6d = t355;
    *(uint8_t*)0x7fff001fed6c = t356;
    *(uint8_t*)0x7fff001fed6b = t357;
    *(uint8_t*)0x7fff001fed6a = t358;
    *(uint8_t*)0x7fff001fed69 = t359;
    *(uint64_t*)0x7fff001fed68 = v3148;

    // 0x141f7f0dc: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t360;
    *(uint8_t*)0x7fff001fed1e = t361;
    *(uint8_t*)0x7fff001fed1d = t362;
    *(uint8_t*)0x7fff001fed1c = t363;
    *(uint8_t*)0x7fff001fed1b = t364;
    *(uint8_t*)0x7fff001fed1a = t365;
    *(uint8_t*)0x7fff001fed19 = t366;
    *(uint64_t*)0x7fff001fed18 = v3161;

    // 0x141f7f0ea: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t367;
    *(uint8_t*)0x7fff001fedde = t368;
    *(uint8_t*)0x7fff001feddd = t369;
    *(uint8_t*)0x7fff001feddc = t370;
    *(uint8_t*)0x7fff001feddb = t371;
    *(uint8_t*)0x7fff001fedda = t372;
    *(uint8_t*)0x7fff001fedd9 = t373;
    *(uint64_t*)0x7fff001fedd8 = v3174;

    // 0x141f7f0f8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v3122;

    // 0x141f7f130: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fed9f = t311;
    *(uint8_t*)0x7fff001fed9e = t312;
    *(uint8_t*)0x7fff001fed9d = t313;
    *(uint8_t*)0x7fff001fed9c = t314;
    *(uint8_t*)0x7fff001fed9b = t315;
    *(uint8_t*)0x7fff001fed9a = t316;
    *(uint8_t*)0x7fff001fed99 = t317;
    *(uint64_t*)0x7fff001fed98 = v3044;

    // 0x141f7f168: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fed9f = t332;
    *(uint8_t*)0x7fff001fed9e = t333;
    *(uint8_t*)0x7fff001fed9d = t334;
    *(uint8_t*)0x7fff001fed9c = t335;
    *(uint8_t*)0x7fff001fed9b = t336;
    *(uint8_t*)0x7fff001fed9a = t337;
    *(uint8_t*)0x7fff001fed99 = t338;
    *(uint64_t*)0x7fff001fed98 = v3109;

    // 0x141f7f1a0: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fed98 = v3031;

    // 0x141f7f1d8: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed9f = t318;
    *(uint8_t*)0x7fff001fed9e = t319;
    *(uint8_t*)0x7fff001fed9d = t320;
    *(uint8_t*)0x7fff001fed9c = t321;
    *(uint8_t*)0x7fff001fed9b = t322;
    *(uint8_t*)0x7fff001fed9a = t323;
    *(uint8_t*)0x7fff001fed99 = t324;
    *(uint64_t*)0x7fff001fed98 = v3057;

    // 0x141f7f210: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed9f = t360;
    *(uint8_t*)0x7fff001fed9e = t361;
    *(uint8_t*)0x7fff001fed9d = t362;
    *(uint8_t*)0x7fff001fed9c = t363;
    *(uint8_t*)0x7fff001fed9b = t364;
    *(uint8_t*)0x7fff001fed9a = t365;
    *(uint8_t*)0x7fff001fed99 = t366;
    *(uint64_t*)0x7fff001fed98 = v3161;

    // 0x141f7f26e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe247b60351ef26d2;

    // 0x141f7f277: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3609;

    // 0x141f7f29e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141f7f2e9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3729;

    // 0x141f7f2fa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3767;

    // 0x141f7f31b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3805;

    // 0x141f7f33c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3843;

    // 0x141f7f35d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3881;

    // 0x141f7f37e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3919;

    // 0x141f7f39f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3957;

    // 0x141f7f447: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v4067;

    // 0x141f7f4ae: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4268;

    // 0x141f7f4ba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4285;

    // 0x141f7f4c6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4302;

    // 0x141f7f4d2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4319;

    // 0x141f7f4de: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4336;

    // 0x141f7f4ea: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4353;

    // 0x141f7f533: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed9f = t381;
    *(uint8_t*)0x7fff001fed9e = t382;
    *(uint8_t*)0x7fff001fed9d = t383;
    *(uint8_t*)0x7fff001fed9c = t384;
    *(uint8_t*)0x7fff001fed9b = t385;
    *(uint8_t*)0x7fff001fed9a = t386;
    *(uint8_t*)0x7fff001fed99 = t387;
    *(uint64_t*)0x7fff001fed98 = v4430;

    // 0x141f7f5a9: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4450;

    // 0x141f7f5bd: and r10d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t388;

    // 0x141f7f5c1: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t389;
    *(uint8_t*)0x7fff001fed76 = t390;
    *(uint8_t*)0x7fff001fed75 = t391;
    *(uint8_t*)0x7fff001fed74 = t392;
    *(uint8_t*)0x7fff001fed73 = t393;
    *(uint8_t*)0x7fff001fed72 = t394;
    *(uint8_t*)0x7fff001fed71 = t395;
    *(uint64_t*)0x7fff001fed70 = v4602;

    // 0x141f7f606: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fed9f = t396;
    *(uint8_t*)0x7fff001fed9e = t397;
    *(uint8_t*)0x7fff001fed9d = t398;
    *(uint8_t*)0x7fff001fed9c = t399;
    *(uint8_t*)0x7fff001fed9b = t400;
    *(uint8_t*)0x7fff001fed9a = t401;
    *(uint8_t*)0x7fff001fed99 = t402;
    *(uint64_t*)0x7fff001fed98 = v4258;

    // 0x141f7f623: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x82794e514bf889b3;

    // 0x141f7f634: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4736;

    // 0x141f7f66c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t403;
    *(uint8_t*)0x7fff001fed26 = t404;
    *(uint8_t*)0x7fff001fed25 = t405;
    *(uint8_t*)0x7fff001fed24 = t406;
    *(uint8_t*)0x7fff001fed23 = t407;
    *(uint8_t*)0x7fff001fed22 = t408;
    *(uint8_t*)0x7fff001fed21 = t409;
    *(uint64_t*)0x7fff001fed20 = v4776;

    // 0x141f7f67b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x141f7f687: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v4806;

    // 0x141f7f6a0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4842;

    // 0x141f7f6aa: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4860;

    // 0x141f7f6be: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t424;
    *(uint8_t*)0x7fff001fedae = t425;
    *(uint8_t*)0x7fff001fedad = t426;
    *(uint8_t*)0x7fff001fedac = t427;
    *(uint8_t*)0x7fff001fedab = t428;
    *(uint8_t*)0x7fff001fedaa = t429;
    *(uint8_t*)0x7fff001feda9 = t430;
    *(uint64_t*)0x7fff001feda8 = v4889;

    // 0x141f7f6cc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v4909;

    // 0x141f7f6db: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t438;
    *(uint8_t*)0x7fff001fee06 = t439;
    *(uint8_t*)0x7fff001fee05 = t440;
    *(uint8_t*)0x7fff001fee04 = t441;
    *(uint8_t*)0x7fff001fee03 = t442;
    *(uint8_t*)0x7fff001fee02 = t443;
    *(uint8_t*)0x7fff001fee01 = t444;
    *(uint64_t*)0x7fff001fee00 = v4934;

    // 0x141f7f6ed: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4957;

    // 0x141f7f70d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v4988;

    // 0x141f7f792: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v5138;

    // 0x141f7f7a1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t459;
    *(uint8_t*)0x7fff001fed46 = t460;
    *(uint8_t*)0x7fff001fed45 = t461;
    *(uint8_t*)0x7fff001fed44 = t462;
    *(uint8_t*)0x7fff001fed43 = t463;
    *(uint8_t*)0x7fff001fed42 = t464;
    *(uint8_t*)0x7fff001fed41 = t465;
    *(uint64_t*)0x7fff001fed40 = v5155;

    // 0x141f7f7b6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t466;
    *(uint8_t*)0x7fff001fedfe = t467;
    *(uint8_t*)0x7fff001fedfd = t468;
    *(uint8_t*)0x7fff001fedfc = t469;
    *(uint8_t*)0x7fff001fedfb = t470;
    *(uint8_t*)0x7fff001fedfa = t471;
    *(uint8_t*)0x7fff001fedf9 = t472;
    *(uint64_t*)0x7fff001fedf8 = v5170;

    // 0x141f7f808: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed98 = v5241;

    // 0x141f7f84a: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed98 = v5222;

    // 0x141f7f886: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed9f = t473;
    *(uint8_t*)0x7fff001fed9e = t474;
    *(uint8_t*)0x7fff001fed9d = t475;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint8_t*)0x7fff001fed9b = t477;
    *(uint8_t*)0x7fff001fed9a = t478;
    *(uint8_t*)0x7fff001fed99 = t479;
    *(uint64_t*)0x7fff001fed98 = v5387;

    // 0x141f7f8a1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xf8;
    *(uint8_t*)0x7fff001fed56 = 0x5c;
    *(uint8_t*)0x7fff001fed55 = 0xa9;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0x24;
    *(uint8_t*)0x7fff001fed52 = 0x3e;
    *(uint8_t*)0x7fff001fed51 = 0x14;
    *(uint64_t*)0x7fff001fed50 = v5416;

    // 0x141f7f8b5: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed98 = v5436;

    // 0x141f7f8ee: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed9f = t480;
    *(uint8_t*)0x7fff001fed9e = t481;
    *(uint8_t*)0x7fff001fed9d = t482;
    *(uint8_t*)0x7fff001fed9c = t483;
    *(uint8_t*)0x7fff001fed9b = t484;
    *(uint8_t*)0x7fff001fed9a = t485;
    *(uint8_t*)0x7fff001fed99 = t486;
    *(uint64_t*)0x7fff001fed98 = v5504;

    // 0x141f7f8f9: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t487;
    *(uint8_t*)0x7fff001fed5e = t488;
    *(uint8_t*)0x7fff001fed5d = t489;
    *(uint8_t*)0x7fff001fed5c = t490;
    *(uint8_t*)0x7fff001fed5b = t491;
    *(uint8_t*)0x7fff001fed5a = t492;
    *(uint8_t*)0x7fff001fed59 = t493;
    *(uint64_t*)0x7fff001fed58 = v5525;

    // 0x141f7f987: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5692;

    // 0x141f7f9d1: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7f9d9: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7fa0a: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7fa18: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7fa22: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7fa34: mov qword ptr [r11 + r9], rsi
    *(uint8_t*)0x7fff001fed9f = 0xc7;
    *(uint8_t*)0x7fff001fed9e = 0x8b;
    *(uint8_t*)0x7fff001fed9d = 0xb5;
    *(uint8_t*)0x7fff001fed9c = 0x5f;
    *(uint8_t*)0x7fff001fed9b = 0x28;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0xf3;
    *(uint64_t*)0x7fff001fed98 = v5436;

    // 0x141f7fa67: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xe5;
    *(uint8_t*)0x7fff001fedd6 = 0xed;
    *(uint8_t*)0x7fff001fedd5 = 0x4c;
    *(uint8_t*)0x7fff001fedd4 = 0xf;
    *(uint8_t*)0x7fff001fedd3 = 0x95;
    *(uint8_t*)0x7fff001fedd2 = 0x73;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v6042;

    // 0x141f7fab7: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v6084;

    // 0x141f7fbb9: cmp r8, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x141f7fbc0: and esi, edx
    *(bytes<0>*)<sym> = t495;

    // 0x141f7fbfa: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v6516;

    // 0x141f7fc02: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0xb3;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0xba;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0x8b;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v2809;

    // 0x141f7fc0c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6547;

    // 0x141f7fc1a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t503;
    *(uint8_t*)0x7fff001fedde = t504;
    *(uint8_t*)0x7fff001feddd = t505;
    *(uint8_t*)0x7fff001feddc = t506;
    *(uint8_t*)0x7fff001feddb = t507;
    *(uint8_t*)0x7fff001fedda = t508;
    *(uint8_t*)0x7fff001fedd9 = t509;
    *(uint64_t*)0x7fff001fedd8 = v6501;

    // 0x141f7fc7d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xcf;
    *(uint8_t*)0x7fff001fedbe = 0xcd;
    *(uint8_t*)0x7fff001fedbd = 0xf7;
    *(uint8_t*)0x7fff001fedbc = 0x44;
    *(uint8_t*)0x7fff001fedbb = 0xfc;
    *(uint8_t*)0x7fff001fedba = 0xe0;
    *(uint8_t*)0x7fff001fedb9 = 0x9a;
    *(uint64_t*)0x7fff001fedb8 = v6689;

    // 0x141f7fc9f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t510;
    *(uint8_t*)0x7fff001fee1e = t511;
    *(uint8_t*)0x7fff001fee1d = t512;
    *(uint8_t*)0x7fff001fee1c = t513;
    *(uint8_t*)0x7fff001fee1b = t514;
    *(uint8_t*)0x7fff001fee1a = t515;
    *(uint8_t*)0x7fff001fee19 = t516;
    *(uint64_t*)0x7fff001fee18 = v6717;

    // 0x141f7fd69: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6955;

    // 0x141f7fdd6: cmp r13, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x141f7fea7: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7142;

    // 0x141f7febc: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v7251;

    // 0x141f7fec0: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v7351;

    // 0x141f7feeb: mov qword ptr [r13 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7405;

    // 0x141f7ff07: mov qword ptr [r13 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
    *(uint64_t*)0x7fff001fee90 = v7440;

    // 0x141f7ff3c: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
    *(uint64_t*)0x7fff001feec8 = v7491;

    // 0x141f7ff8d: mov qword ptr [r13 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t546;
    *(uint8_t*)0x7fff001feeee = t547;
    *(uint8_t*)0x7fff001feeed = t548;
    *(uint8_t*)0x7fff001feeec = t549;
    *(uint8_t*)0x7fff001feeeb = t550;
    *(uint8_t*)0x7fff001feeea = t551;
    *(uint8_t*)0x7fff001feee9 = t552;
    *(uint64_t*)0x7fff001feee8 = v7562;

    // 0x141f7ffc7: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xe5;
    *(uint8_t*)0x7fff001fef36 = 0xed;
    *(uint8_t*)0x7fff001fef35 = 0x4c;
    *(uint8_t*)0x7fff001fef34 = 0xf;
    *(uint8_t*)0x7fff001fef33 = 0x95;
    *(uint8_t*)0x7fff001fef32 = 0x73;
    *(uint8_t*)0x7fff001fef31 = 0x40;
    *(uint64_t*)0x7fff001fef30 = v7638;

    // 0x141f7fff7: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t553;
    *(uint8_t*)0x7fff001fef3e = t554;
    *(uint8_t*)0x7fff001fef3d = t555;
    *(uint8_t*)0x7fff001fef3c = t556;
    *(uint8_t*)0x7fff001fef3b = t557;
    *(uint8_t*)0x7fff001fef3a = t558;
    *(uint8_t*)0x7fff001fef39 = t559;
    *(uint64_t*)0x7fff001fef38 = v7695;

    // 0x141f8000c: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t560;
    *(uint8_t*)0x7fff001fef46 = t561;
    *(uint8_t*)0x7fff001fef45 = t562;
    *(uint8_t*)0x7fff001fef44 = t563;
    *(uint8_t*)0x7fff001fef43 = t564;
    *(uint8_t*)0x7fff001fef42 = t565;
    *(uint8_t*)0x7fff001fef41 = t566;
    *(uint64_t*)0x7fff001fef40 = v7728;

    // 0x141f80028: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
    *(uint64_t*)0x7fff001fef60 = v7763;

    // 0x141f80047: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t574;
    *(uint8_t*)0x7fff001fef96 = t575;
    *(uint8_t*)0x7fff001fef95 = t576;
    *(uint8_t*)0x7fff001fef94 = t577;
    *(uint8_t*)0x7fff001fef93 = t578;
    *(uint8_t*)0x7fff001fef92 = t579;
    *(uint8_t*)0x7fff001fef91 = t580;
    *(uint64_t*)0x7fff001fef90 = v7798;

    // 0x141f80063: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t581;
    *(uint8_t*)0x7fff001fef9e = t582;
    *(uint8_t*)0x7fff001fef9d = t583;
    *(uint8_t*)0x7fff001fef9c = t584;
    *(uint8_t*)0x7fff001fef9b = t585;
    *(uint8_t*)0x7fff001fef9a = t586;
    *(uint8_t*)0x7fff001fef99 = t587;
    *(uint64_t*)0x7fff001fef98 = v7833;

    // 0x141f80107: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v8011;

    // 0x141f80159: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v8103;

    // 0x141f80170: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0x14;
    *(uint64_t*)0x7fff001fefe8 = v8128;

    // 0x14041295e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x140412963;

    // 0x14041296b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x14041296f;

    // 0xe5ed4c0f95735712: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = 0xaa;
```
