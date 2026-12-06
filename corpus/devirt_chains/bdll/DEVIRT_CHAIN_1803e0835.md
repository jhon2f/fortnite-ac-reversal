# Devirtualized pseudocode — chain bdll_1803e0835

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0835` |
| seed | `0x256e96be73dbef55` |
| insns_emulated | `4000` |
| expected_insns | `1493` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd590` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1411 |
| raw mem_writes | 6504 |
| stmts after lifting | 3205 |
| constant-only writes before fold | 1695 |
| constant-only writes after fold  | 1695 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1026 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd592
```

## CSE common sub-expressions

```
    t1 = (0x10 + v5391)
    t2 = (v5395 & v5393)
    t3 = (v5419 >> 0x24)
    t4 = zext<?>(v5436)
    t5 = (v5437 << 0x24)
    t6 = (v5445 | v5397)
    t7 = (v5459 - v5452)
    t8 = -((v5391 + zext<?>(v5463)))
    t9 = (v5511 + v5452)
   t10 = ((v5521 + v5391) + zext<?>(v5515))
   t11 = zext<?>(v5533)
   t12 = zext<?>(v5536)
   t13 = (v5544 >> 0x1c)
   t14 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v5570)
   t16 = (v5579 << 0x1c)
   t17 = (v5537 | v5581)
   t18 = (v5595 >> 0x38)
   t19 = concat(extract<63:8>(v5571), ((v5620 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, (((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5608)))
   t22 = (v5639 & v5588)
   t23 = zext<?>(v5649)
   t24 = (v5650 << 0x38)
   t25 = (v5641 | v5652)
   t26 = (v5677 - v5452)
   t27 = (v5709 - (v5391 + zext<?>(v5692)))
   t28 = (v5690 - v5507)
   t29 = (v5711 - (v5503 + zext<?>(v5732)))
   t30 = (v5523 + zext<?>(v5756))
   t31 = (v5770 - v5452)
   t32 = -((v5391 + zext<?>(v5774)))
   t33 = (v5772 - v5507)
   t34 = (v5820 - (v5503 + zext<?>(v5814)))
   t35 = (v5822 - zext<?>(v5832))
   t36 = (v5762 + zext<?>(v5856))
   t37 = (v5894 ^ v5892)
   t38 = (v5896 * v5892)
   t39 = (v5907 >> 0x3c)
   t40 = zext<?>(v5946)
   t41 = (v5939 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
   t42 = (v5958 ^ v5956)
   t43 = (v5960 * v5956)
   t44 = (v5971 >> 0x3c)
   t45 = zext<?>(v5991)
   t46 = (v5984 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
   t47 = (v5949 ^ v5903)
   t48 = (v6001 * v5892)
   t49 = (v5994 ^ v5967)
   t50 = (v6012 * v5956)
   t51 = (v6025 ^ v6023)
   t52 = (v6027 * v6023)
   t53 = (v6038 >> 0x3c)
   t54 = zext<?>(v6058)
   t55 = (v6051 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t56 = (v6061 ^ v6034)
   t57 = (v6068 * v6023)
   t58 = (v6008 ^ v6019)
   t59 = (v6097 + v6079)
   t60 = (v6075 ^ v6019)
   t61 = concat(0x0, ((v6129 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6133)
   t63 = (v6145 ^ v6143)
   t64 = (v6158 * v6143)
   t65 = (v6169 >> 0x3c)
   t66 = zext<?>(v6189)
   t67 = (v6182 >> (zext<64>(extract<7:0>(v6171)) & 0x3f))
   t68 = (v6192 ^ v6165)
   t69 = (v6199 * v6143)
   t70 = (v6206 ^ v6019)
   t71 = concat(0x0, ((v6232 == 1) ? 0x1 : 0x0))
   t72 = (v6245 ^ v6243)
   t73 = (v6247 * v6243)
   t74 = (v6258 >> 0x3c)
   t75 = zext<?>(v6278)
   t76 = (v6271 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t77 = (v6281 ^ v6254)
   t78 = (v6288 * v6243)
   t79 = (v6295 ^ v6019)
   t80 = zext<?>(v6306)
   t81 = concat(0x0, ((v6338 == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v6134), 0x20)
   t83 = zext<?>(v6377)
   t84 = zext<?>(v6431)
   t85 = zext<?>(v6467)
   t86 = (v6099 * v6468)
   t87 = (v6501 - v6486)
   t88 = zext<?>(v6591)
   t89 = concat(extract<63:8>(v6314), 0x0)
   t90 = zext<?>(v6681)
   t91 = zext<?>(v6788)
   t92 = (v6524 + v6486)
   t93 = (v6818 - v6825)
   t94 = (v6841 + v6833)
   t95 = (v6881 ^ v6877)
   t96 = (v6883 * v6877)
   t97 = (v6894 >> 0x3c)
   t98 = (v6922 >> 0x32)
   t99 = zext<?>(v6933)
  t100 = (v6926 >> (zext<64>(extract<7:0>(v6896)) & 0x3f))
  t101 = (v6966 ^ v6964)
  t102 = (v6970 * v6964)
  t103 = (v6981 >> 0x3c)
  t104 = (v6990 >> 0x32)
  t105 = zext<?>(v7001)
  t106 = (v6994 >> (zext<64>(extract<7:0>(v6983)) & 0x3f))
  t107 = (v6936 ^ v6890)
  t108 = (v7011 * v6877)
  t109 = (v7004 ^ v6977)
  t110 = (v7022 * v6964)
  t111 = (v7059 - v6951)
  t112 = (v7018 ^ v7029)
  t113 = (v7095 ^ v7088)
  t114 = concat(0x0, ((v7109 == 1) ? 0x1 : 0x0))
  t115 = (v7137 ^ v7135)
  t116 = (v7139 * v7135)
  t117 = (v7150 >> 0x3c)
  t118 = (v7159 >> 0x32)
  t119 = zext<?>(v7170)
  t120 = (v7163 >> (zext<64>(extract<7:0>(v7152)) & 0x3f))
  t121 = (v7173 ^ v7146)
  t122 = (v7292 * v7135)
  t123 = (v7299 ^ v7029)
  t124 = (v7310 ^ v7303)
  t125 = concat(0x7fff001fec, ((v7317 == 1) ? 0x1 : 0x0))
  t126 = (v7338 ^ v7336)
  t127 = (v7340 * v7336)
  t128 = (v7351 >> 0x3c)
  t129 = (v7360 >> 0x32)
  t130 = zext<?>(v7371)
  t131 = (v7364 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
  t132 = (v7374 ^ v7347)
  t133 = (v7381 * v7336)
  t134 = zext<?>(v7392)
  t135 = concat(extract<63:8>(v7393), (((v7109 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)))
  t136 = concat(extract<63:8>(v7393), 0x0)
  t137 = (v7388 ^ v7029)
  t138 = (v7416 ^ v7409)
  t139 = concat(0x0, ((v7430 == 1) ? 0x1 : 0x0))
  t140 = (v7454 ^ v7452)
  t141 = (v7456 * v7452)
  t142 = (v7467 >> 0x3c)
  t143 = (v7476 >> 0x32)
  t144 = zext<?>(v7487)
  t145 = (v7480 >> (zext<64>(extract<7:0>(v7469)) & 0x3f))
  t146 = (v7490 ^ v7463)
  t147 = (v7524 * v7452)
  t148 = (v7531 ^ v7029)
  t149 = (v7535 - v7553)
  t150 = (v7632 + v7576)
  t151 = (v7757 - v7749)
  t152 = (v8090 - v6943)
  t153 = (v8124 + v8116)
  t154 = (v7749 + v7182)
  t155 = (v8150 + v8142)
  t156 = zext<?>(v8218)
  t157 = zext<?>(v8226)
  t158 = zext<?>(v8254)
  t159 = zext<?>(v8273)
  t160 = (v8283 - v8281)
  t161 = zext<?>(v8293)
  t162 = (v8301 * v8285)
  t163 = (v8308 + v8281)
  t164 = (v8342 * v7208)
  t165 = (v8344 - v8335)
  t166 = (v8348 + v8356)
  t167 = (v8358 * v8366)
  t168 = (v8368 + v8335)
  t169 = (v8382 - v8372)
  t170 = (v8397 + v8389)
  t171 = (v7208 - v8372)
  t172 = (v8411 - v8407)
  t173 = (v8419 + v8356)
  t174 = (v8443 - v8372)
  t175 = (v8450 - v8407)
  t176 = (v8474 + v8466)
  t177 = (v8492 - v8372)
  t178 = (v8499 - v8407)
  t179 = (v8563 + v8555)
  t180 = (v8407 + v8372)
  t181 = (v8627 + v8619)
  t182 = (v8660 | v7104)
  t183 = (v8689 - v8691)
  t184 = (v8662 | v7312)
  t185 = concat(extract<63:8>(v8734), ((v8739 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v8734), (((v8739 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(0x0, (0xad & (((v8739 == 0) ? 0x1 : 0x0) | 0x1)))
  t188 = zext<?>(v8758)
  t189 = (v8761 * v8693)
  t190 = (v8768 + v8691)
  t191 = (v8793 - v8795)
  t192 = (v8839 | v8807)
  t193 = (v8853 * v8797)
  t194 = (v8860 + v8795)
  t195 = -(v8795)
  t196 = -((v8791 + zext<?>(v8878)))
  t197 = zext<?>(v8894)
  t198 = concat(extract<63:8>(v8895), (((v6338 == 1) ? 0x1 : 0x0) & v6240))
  t199 = zext<?>(v8905)
  t200 = zext<?>(v8908)
  t201 = (v8927 * v8886)
  t202 = (v8909 * v8876)
  t203 = (v8864 + v8933)
  t204 = ((v8945 + v8791) + zext<?>(v8939))
  t205 = -(v8975)
  t206 = -((v8929 + zext<?>(v8979)))
  t207 = (v8995 - v8933)
  t208 = (v9005 - (v8929 + zext<?>(v8999)))
  t209 = (v8937 + v9019)
  t210 = ((v8947 + v9015) + zext<?>(v9025))
  t211 = (v8977 - v9019)
  t212 = (v8987 - (v9015 + zext<?>(v9068)))
  t213 = (v8876 + v9066)
  t214 = ((v8886 + v9074) + zext<?>(v9084))
  t215 = (v9031 + zext<?>(v9119))
  t216 = zext<?>(v9135)
  t217 = concat(extract<63:8>(v9136), (((v7430 == 1) ? 0x1 : 0x0) & ((v7317 == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v9136), 0x0)
  t219 = (v9181 + v9066)
  t220 = ((v9191 + v9074) + zext<?>(v9185))
  t221 = (v9193 - zext<?>(v9223))
  t222 = (v9125 + zext<?>(v9269))
  t223 = (v9066 + v5772)
  t224 = ((v9074 + v5793) + zext<?>(v9328))
  t225 = (v9334 - zext<?>(v9361))
  t226 = zext<?>(v9375)
  t227 = (v9367 - zext<?>(v9380))
  t228 = zext<?>(v9394)
  t229 = (v9275 + zext<?>(v9418))
  t230 = zext<?>(v9432)
  t231 = -(v9542)
  t232 = -(zext<?>(v9546))
  t233 = -(v9540)
  t234 = -(zext<?>(v9581))
  t235 = (v9623 * v9602)
  t236 = (v9621 * v9579)
  t237 = -(v9644)
  t238 = -((v9625 + zext<?>(v9648)))
  t239 = (v9544 - v9629)
  t240 = (v9554 - (v9625 + zext<?>(v9679)))
  t241 = (v9714 + zext<?>(v9697))
  t242 = -(v9747)
  t243 = -((v9739 + zext<?>(v9751)))
  t244 = (v9646 - v9743)
  t245 = (v9656 - (v9739 + zext<?>(v9791)))
  t246 = (v9789 + v9579)
  t247 = ((v9797 + v9602) + zext<?>(v9807))
  t248 = (v9677 + v5531)
  t249 = (v9685 + zext<?>(v9833))
  t250 = (v9831 - v9743)
  t251 = (v9839 - (v9739 + zext<?>(v9860)))
  t252 = (v9866 - zext<?>(v9876))
  t253 = (v9908 - zext<?>(v9902))
  t254 = (v9900 + v9695)
  t255 = ((v9910 + v9716) + zext<?>(v9931))
  t256 = (v9937 - zext<?>(v9947))
  t257 = (v9743 + v5391)
  t258 = (v9739 + zext<?>(v9973))
  t259 = (v9971 + v9629)
  t260 = ((v9979 + v9625) + zext<?>(v10000))
  t261 = (v10006 + zext<?>(v10029))
  t262 = (v10035 + zext<?>(v10045))
  t263 = (v10051 + zext<?>(v10061))
  t264 = (v10099 - v10097)
  t265 = (v10109 + v10101)
  t266 = (v10125 - v10097)
  t267 = (v10145 + v10143)
  t268 = (v10097 + v7182)
  t269 = (v10171 + v10163)
  t270 = (v10206 * v10208)
  t271 = (v10214 * v10208)
  t272 = (v10220 + v10216)
  t273 = (v10216 - v10230)
  t274 = (v10242 + v10234)
  t275 = (v10264 + v10256)
  t276 = (v10286 + v10278)
  t277 = (v10308 + v10300)
  t278 = (v10210 + v4171)
  t279 = (v10322 + v10230)
  t280 = (v10370 + v10362)
  t281 = (v10372 + v8164)
  t282 = zext<?>(v10462)
  t283 = zext<?>(v10473)
  t284 = (v10580 * v10578)
  t285 = (v10586 >> 0x20)
  t286 = (v10595 >> 0x3c)
  t287 = (v10588 >> (zext<64>(extract<7:0>(v10597)) & 0x3f))
  t288 = (v10604 ^ v10582)
  t289 = (v10611 * v10578)
  t290 = (v10618 ^ v10576)
  t291 = (v10629 * v10622)
  t292 = -(v10631)
  t293 = (v10647 * v10622)
  t294 = -(v10649)
  t295 = (v10665 * v10622)
  t296 = -(v10667)
  t297 = (v10683 * v10622)
  t298 = -(v10685)
  t299 = (v10701 * v10622)
  t300 = (v10707 ^ v10576)
  t301 = (v10709 ^ v10703)
  t302 = (v10723 * v10622)
  t303 = (v10729 - v10725)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2054)
  t347 = extract<55:48>(v2054)
  t348 = extract<47:40>(v2054)
  t349 = extract<39:32>(v2054)
  t350 = extract<31:24>(v2054)
  t351 = extract<23:16>(v2054)
  t352 = extract<15:8>(v2054)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2247)
  t361 = extract<55:48>(v2247)
  t362 = extract<47:40>(v2247)
  t363 = extract<39:32>(v2247)
  t364 = extract<31:24>(v2247)
  t365 = extract<23:16>(v2247)
  t366 = extract<15:8>(v2247)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2053)
  t375 = extract<55:48>(v2053)
  t376 = extract<47:40>(v2053)
  t377 = extract<39:32>(v2053)
  t378 = extract<31:24>(v2053)
  t379 = extract<23:16>(v2053)
  t380 = extract<15:8>(v2053)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = (v5397 - 0x10)
  t389 = (extract<31:0>(v5421) + zext<?>(v5430))
  t390 = extract<63:56>(v5461)
  t391 = extract<55:48>(v5461)
  t392 = extract<47:40>(v5461)
  t393 = extract<39:32>(v5461)
  t394 = extract<31:24>(v5461)
  t395 = extract<23:16>(v5461)
  t396 = extract<15:8>(v5461)
  t397 = extract<63:56>(v5482)
  t398 = extract<55:48>(v5482)
  t399 = extract<47:40>(v5482)
  t400 = extract<39:32>(v5482)
  t401 = extract<31:24>(v5482)
  t402 = extract<23:16>(v5482)
  t403 = extract<15:8>(v5482)
  t404 = extract<31:0>((0x10 + v5531))
  t405 = (v5533 & 0xfffffff)
  t406 = (v5536 - 0x10)
  t407 = (extract<31:0>(v5546) + extract<31:0>(v5568))
  t408 = extract<63:56>(v5531)
  t409 = extract<55:48>(v5531)
  t410 = extract<47:40>(v5531)
  t411 = extract<39:32>(v5531)
  t412 = extract<31:24>(v5531)
  t413 = extract<23:16>(v5531)
  t414 = extract<15:8>(v5531)
  t415 = (v5570 & 0xfffffff)
  t416 = ((((v5562 == 1) ? 0x1 : 0x0) & ((v5620 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5608))
  t417 = zext<?>(v5648)
  t418 = extract<63:56>(v5659)
  t419 = extract<55:48>(v5659)
  t420 = extract<47:40>(v5659)
  t421 = extract<39:32>(v5659)
  t422 = extract<31:24>(v5659)
  t423 = extract<23:16>(v5659)
  t424 = extract<15:8>(v5659)
  t425 = extract<63:56>(v5452)
  t426 = extract<55:48>(v5452)
  t427 = extract<47:40>(v5452)
  t428 = extract<39:32>(v5452)
  t429 = extract<31:24>(v5452)
  t430 = extract<23:16>(v5452)
  t431 = extract<15:8>(v5452)
  t432 = extract<63:56>(v5690)
  t433 = extract<55:48>(v5690)
  t434 = extract<47:40>(v5690)
  t435 = extract<39:32>(v5690)
  t436 = extract<31:24>(v5690)
  t437 = extract<23:16>(v5690)
  t438 = extract<15:8>(v5690)
  t439 = extract<63:56>(v5711)
  t440 = extract<55:48>(v5711)
  t441 = extract<47:40>(v5711)
  t442 = extract<39:32>(v5711)
  t443 = extract<31:24>(v5711)
  t444 = extract<23:16>(v5711)
  t445 = extract<15:8>(v5711)
  t446 = extract<63:56>(v5772)
  t447 = extract<55:48>(v5772)
  t448 = extract<47:40>(v5772)
  t449 = extract<39:32>(v5772)
  t450 = extract<31:24>(v5772)
  t451 = extract<23:16>(v5772)
  t452 = extract<15:8>(v5772)
  t453 = extract<63:56>(v5793)
  t454 = extract<55:48>(v5793)
  t455 = extract<47:40>(v5793)
  t456 = extract<39:32>(v5793)
  t457 = extract<31:24>(v5793)
  t458 = extract<23:16>(v5793)
  t459 = extract<15:8>(v5793)
  t460 = extract<63:56>(v5854)
  t461 = extract<55:48>(v5854)
  t462 = extract<47:40>(v5854)
  t463 = extract<39:32>(v5854)
  t464 = extract<31:24>(v5854)
  t465 = extract<23:16>(v5854)
  t466 = extract<15:8>(v5854)
  t467 = extract<63:56>(v5873)
  t468 = extract<55:48>(v5873)
  t469 = extract<47:40>(v5873)
  t470 = extract<39:32>(v5873)
  t471 = extract<31:24>(v5873)
  t472 = extract<23:16>(v5873)
  t473 = extract<15:8>(v5873)
  t474 = extract<31:0>(v5909)
  t475 = extract<31:0>(v5973)
  t476 = extract<31:0>(v6040)
  t477 = extract<63:56>(v6079)
  t478 = extract<55:48>(v6079)
  t479 = extract<47:40>(v6079)
  t480 = extract<39:32>(v6079)
  t481 = extract<31:24>(v6079)
  t482 = extract<23:16>(v6079)
  t483 = extract<15:8>(v6079)
  t484 = (v6107 - v6114)
  t485 = extract<31:0>(v6131)
  t486 = ((v6129 == 1) ? 0x1 : 0x0)
  t487 = extract<63:56>(v5391)
  t488 = extract<55:48>(v5391)
  t489 = extract<47:40>(v5391)
  t490 = extract<39:32>(v5391)
  t491 = extract<31:24>(v5391)
  t492 = extract<23:16>(v5391)
  t493 = extract<15:8>(v5391)
  t494 = extract<31:0>(v6171)
  t495 = (v6210 - v6217)
  t496 = ((v6232 == 1) ? 0x1 : 0x0)
  t497 = extract<31:0>(v6234)
  t498 = extract<31:0>(v6260)
  t499 = (extract<31:0>(v6234) & v6133)
  t500 = extract<31:24>(v6306)
  t501 = extract<23:16>(v6306)
  t502 = extract<15:8>(v6306)
  t503 = (v6299 - v6323)
  t504 = extract<31:0>(v6340)
  t505 = extract<31:0>(v6375)
  t506 = (v6306 & extract<31:0>(v6340))
  t507 = extract<63:56>(v6468)
  t508 = extract<55:48>(v6468)
  t509 = extract<47:40>(v6468)
  t510 = extract<39:32>(v6468)
  t511 = extract<31:24>(v6467)
  t512 = extract<23:16>(v6467)
  t513 = extract<15:8>(v6467)
  t514 = extract<31:0>(v6896)
  t515 = extract<63:56>(v6943)
  t516 = extract<55:48>(v6943)
  t517 = extract<47:40>(v6943)
  t518 = extract<39:32>(v6943)
  t519 = extract<31:24>(v6943)
  t520 = extract<23:16>(v6943)
  t521 = extract<15:8>(v6943)
  t522 = extract<31:0>(v6983)
  t523 = extract<63:56>(v7104)
  t524 = extract<55:48>(v7104)
  t525 = extract<47:40>(v7104)
  t526 = extract<39:32>(v7104)
  t527 = extract<31:24>(v7104)
  t528 = extract<23:16>(v7104)
  t529 = extract<15:8>(v7104)
  t530 = extract<31:0>(v7152)
  t531 = extract<63:56>(v7195)
  t532 = extract<55:48>(v7195)
  t533 = extract<47:40>(v7195)
  t534 = extract<39:32>(v7195)
  t535 = extract<31:24>(v7195)
  t536 = extract<23:16>(v7195)
  t537 = extract<15:8>(v7195)
  t538 = extract<63:56>(v7210)
  t539 = extract<55:48>(v7210)
  t540 = extract<47:40>(v7210)
  t541 = extract<39:32>(v7210)
  t542 = extract<31:24>(v7210)
  t543 = extract<23:16>(v7210)
  t544 = extract<15:8>(v7210)
  t545 = extract<63:56>(v7249)
  t546 = extract<55:48>(v7249)
  t547 = extract<47:40>(v7249)
  t548 = extract<39:32>(v7249)
  t549 = extract<31:24>(v7249)
  t550 = extract<23:16>(v7249)
  t551 = extract<15:8>(v7249)
  t552 = extract<63:56>(v7312)
  t553 = extract<55:48>(v7312)
  t554 = extract<47:40>(v7312)
  t555 = extract<39:32>(v7312)
  t556 = extract<31:24>(v7312)
  t557 = extract<23:16>(v7312)
  t558 = extract<15:8>(v7312)
  t559 = ((v7317 == 1) ? 0x1 : 0x0)
  t560 = extract<31:0>(v7353)
  t561 = extract<31:0>(v7122)
  t562 = extract<63:56>(v7425)
  t563 = extract<55:48>(v7425)
  t564 = extract<47:40>(v7425)
  t565 = extract<39:32>(v7425)
  t566 = extract<31:24>(v7425)
  t567 = extract<23:16>(v7425)
  t568 = extract<15:8>(v7425)
  t569 = extract<31:0>(v7443)
  t570 = extract<31:0>(v7469)
  t571 = extract<63:56>(v7535)
  t572 = extract<55:48>(v7535)
  t573 = extract<47:40>(v7535)
  t574 = extract<39:32>(v7535)
  t575 = extract<31:24>(v7535)
  t576 = extract<23:16>(v7535)
  t577 = extract<15:8>(v7535)
  t578 = extract<63:56>(v8164)
  t579 = extract<55:48>(v8164)
  t580 = extract<47:40>(v8164)
  t581 = extract<39:32>(v8164)
  t582 = extract<31:24>(v8164)
  t583 = extract<23:16>(v8164)
  t584 = extract<15:8>(v8164)
  t585 = (0xac & extract<31:0>(v6340))
  t586 = (v8218 & v6306)
  t587 = (v8226 & 0xad)
  t588 = (0xad & v8254)
  t589 = (v8273 & 0x1)
  t590 = extract<63:56>(v8312)
  t591 = extract<55:48>(v8312)
  t592 = extract<47:40>(v8312)
  t593 = extract<39:32>(v8312)
  t594 = extract<31:24>(v8312)
  t595 = extract<23:16>(v8312)
  t596 = extract<15:8>(v8312)
  t597 = extract<63:56>(v8641)
  t598 = extract<55:48>(v8641)
  t599 = extract<47:40>(v8641)
  t600 = extract<39:32>(v8641)
  t601 = extract<31:24>(v8641)
  t602 = extract<23:16>(v8641)
  t603 = extract<15:8>(v8641)
  t604 = (0xad & (((v8739 == 0) ? 0x1 : 0x0) | 0x1))
  t605 = zext<?>(v8757)
  t606 = extract<63:56>(v8772)
  t607 = extract<55:48>(v8772)
  t608 = extract<47:40>(v8772)
  t609 = extract<39:32>(v8772)
  t610 = extract<31:24>(v8772)
  t611 = extract<23:16>(v8772)
  t612 = extract<15:8>(v8772)
  t613 = (((v6338 == 1) ? 0x1 : 0x0) & v6240)
  t614 = zext<?>(v8904)
  t615 = (v8905 & extract<31:0>(v6131))
  t616 = extract<63:56>(v8909)
  t617 = extract<55:48>(v8909)
  t618 = extract<47:40>(v8909)
  t619 = extract<39:32>(v8909)
  t620 = extract<31:24>(v8908)
  t621 = extract<23:16>(v8908)
  t622 = extract<15:8>(v8908)
  t623 = concat(0x0, v5873)
  t624 = concat(0x0, v5854)
  t625 = concat(v5873, v5854)
  t626 = extract<7:0>(v5873)
  t627 = extract<63:56>(v9564)
  t628 = extract<55:48>(v9564)
  t629 = extract<47:40>(v9564)
  t630 = extract<39:32>(v9564)
  t631 = extract<31:24>(v9564)
  t632 = extract<23:16>(v9564)
  t633 = extract<15:8>(v9564)
  t634 = extract<63:56>(v9579)
  t635 = extract<55:48>(v9579)
  t636 = extract<47:40>(v9579)
  t637 = extract<39:32>(v9579)
  t638 = extract<31:24>(v9579)
  t639 = extract<23:16>(v9579)
  t640 = extract<15:8>(v9579)
  t641 = extract<63:56>(v9602)
  t642 = extract<55:48>(v9602)
  t643 = extract<47:40>(v9602)
  t644 = extract<39:32>(v9602)
  t645 = extract<31:24>(v9602)
  t646 = extract<23:16>(v9602)
  t647 = extract<15:8>(v9602)
  t648 = extract<63:56>(v9629)
  t649 = extract<55:48>(v9629)
  t650 = extract<47:40>(v9629)
  t651 = extract<39:32>(v9629)
  t652 = extract<31:24>(v9629)
  t653 = extract<23:16>(v9629)
  t654 = extract<15:8>(v9629)
  t655 = extract<63:56>(v9664)
  t656 = extract<55:48>(v9664)
  t657 = extract<47:40>(v9664)
  t658 = extract<39:32>(v9664)
  t659 = extract<31:24>(v9664)
  t660 = extract<23:16>(v9664)
  t661 = extract<15:8>(v9664)
  t662 = extract<63:56>(v9695)
  t663 = extract<55:48>(v9695)
  t664 = extract<47:40>(v9695)
  t665 = extract<39:32>(v9695)
  t666 = extract<31:24>(v9695)
  t667 = extract<23:16>(v9695)
  t668 = extract<15:8>(v9695)
  t669 = extract<63:56>(v9724)
  t670 = extract<55:48>(v9724)
  t671 = extract<47:40>(v9724)
  t672 = extract<39:32>(v9724)
  t673 = extract<31:24>(v9724)
  t674 = extract<23:16>(v9724)
  t675 = extract<15:8>(v9724)
  t676 = extract<63:56>(v9757)
  t677 = extract<55:48>(v9757)
  t678 = extract<47:40>(v9757)
  t679 = extract<39:32>(v9757)
  t680 = extract<31:24>(v9757)
  t681 = extract<23:16>(v9757)
  t682 = extract<15:8>(v9757)
  t683 = extract<63:56>(v9776)
  t684 = extract<55:48>(v9776)
  t685 = extract<47:40>(v9776)
  t686 = extract<39:32>(v9776)
  t687 = extract<31:24>(v9776)
  t688 = extract<23:16>(v9776)
  t689 = extract<15:8>(v9776)
  t690 = extract<63:56>(v8866)
  t691 = extract<55:48>(v8866)
  t692 = extract<47:40>(v8866)
  t693 = extract<39:32>(v8866)
  t694 = extract<31:24>(v8866)
  t695 = extract<23:16>(v8866)
  t696 = extract<15:8>(v8866)
  t697 = extract<63:56>(v9424)
  t698 = extract<55:48>(v9424)
  t699 = extract<47:40>(v9424)
  t700 = extract<39:32>(v9424)
  t701 = extract<31:24>(v9424)
  t702 = extract<23:16>(v9424)
  t703 = extract<15:8>(v9424)
  t704 = extract<63:56>(v9416)
  t705 = extract<55:48>(v9416)
  t706 = extract<47:40>(v9416)
  t707 = extract<39:32>(v9416)
  t708 = extract<31:24>(v9416)
  t709 = extract<23:16>(v9416)
  t710 = extract<15:8>(v9416)
  t711 = extract<63:56>(v10067)
  t712 = extract<55:48>(v10067)
  t713 = extract<47:40>(v10067)
  t714 = extract<39:32>(v10067)
  t715 = extract<31:24>(v10067)
  t716 = extract<23:16>(v10067)
  t717 = extract<15:8>(v10067)
  t718 = extract<63:56>(v10059)
  t719 = extract<55:48>(v10059)
  t720 = extract<47:40>(v10059)
  t721 = extract<39:32>(v10059)
  t722 = extract<31:24>(v10059)
  t723 = extract<23:16>(v10059)
  t724 = extract<15:8>(v10059)
  t725 = extract<63:56>(v10187)
  t726 = extract<55:48>(v10187)
  t727 = extract<47:40>(v10187)
  t728 = extract<39:32>(v10187)
  t729 = extract<31:24>(v10187)
  t730 = extract<23:16>(v10187)
  t731 = extract<15:8>(v10187)
  t732 = concat(v9919, v9920, v9921, v9922, v9923, v9924, v9925, v9926, v9988, v9989, v9990, v9991, v9992, v9993, v9994, v9995)
  t733 = concat(v10076, v10077, v10078, v10079, v10080, v10081, v10082, v10083, v10087, v10088, v10089, v10090, v10091, v10092, v10093, v10094)
  t734 = extract<63:56>(v10436)
  t735 = extract<55:48>(v10436)
  t736 = extract<47:40>(v10436)
  t737 = extract<39:32>(v10436)
  t738 = extract<31:24>(v10436)
  t739 = extract<23:16>(v10436)
  t740 = extract<15:8>(v10436)
  t741 = extract<63:56>(v10440)
  t742 = extract<55:48>(v10440)
  t743 = extract<47:40>(v10440)
  t744 = extract<39:32>(v10440)
  t745 = extract<31:24>(v10440)
  t746 = extract<23:16>(v10440)
  t747 = extract<15:8>(v10440)
  t748 = extract<63:56>(v10456)
  t749 = extract<55:48>(v10456)
  t750 = extract<47:40>(v10456)
  t751 = extract<39:32>(v10456)
  t752 = extract<31:24>(v10456)
  t753 = extract<23:16>(v10456)
  t754 = extract<15:8>(v10456)
  t755 = extract<63:56>(v10414)
  t756 = extract<55:48>(v10414)
  t757 = extract<47:40>(v10414)
  t758 = extract<39:32>(v10414)
  t759 = extract<31:24>(v10414)
  t760 = extract<23:16>(v10414)
  t761 = extract<15:8>(v10414)
  t762 = extract<63:56>(v10448)
  t763 = extract<55:48>(v10448)
  t764 = extract<47:40>(v10448)
  t765 = extract<39:32>(v10448)
  t766 = extract<31:24>(v10448)
  t767 = extract<23:16>(v10448)
  t768 = extract<15:8>(v10448)
  t769 = extract<7:0>(v10725)
  t770 = (0x2 * extract<7:0>(v10725))
  t771 = (0x3 * extract<7:0>(v10725))
  t772 = (0x4 * extract<7:0>(v10725))
  t773 = (0x5 * extract<7:0>(v10725))
  t774 = (0x6 * extract<7:0>(v10725))
  t775 = (0x7 * extract<7:0>(v10725))
  t776 = (0x8 * extract<7:0>(v10725))
  t777 = (0x9 * extract<7:0>(v10725))
  t778 = (0xa * extract<7:0>(v10725))
  t779 = (0xb * extract<7:0>(v10725))
  t780 = (0xc * extract<7:0>(v10725))
  t781 = (0xd * extract<7:0>(v10725))
  t782 = (0xe * extract<7:0>(v10725))
  t783 = (0xf * extract<7:0>(v10725))
  t784 = (0x10 * extract<7:0>(v10725))
  t785 = (0x11 * extract<7:0>(v10725))
  t786 = (0x12 * extract<7:0>(v10725))
  t787 = (0x13 * extract<7:0>(v10725))
  t788 = (0x14 * extract<7:0>(v10725))
  t789 = (0x15 * extract<7:0>(v10725))
  t790 = (0x16 * extract<7:0>(v10725))
  t791 = (0x17 * extract<7:0>(v10725))
  t792 = (0x18 * extract<7:0>(v10725))
  t793 = (0x19 * extract<7:0>(v10725))
  t794 = (0x1a * extract<7:0>(v10725))
  t795 = (0x1b * extract<7:0>(v10725))
  t796 = (0x1c * extract<7:0>(v10725))
  t797 = (0x1d * extract<7:0>(v10725))
  t798 = (0x1e * extract<7:0>(v10725))
  t799 = (0x1f * extract<7:0>(v10725))
  t800 = (0x20 * extract<7:0>(v10725))
  t801 = (0x21 * extract<7:0>(v10725))
  t802 = (0x22 * extract<7:0>(v10725))
  t803 = (0x23 * extract<7:0>(v10725))
  t804 = (0x24 * extract<7:0>(v10725))
  t805 = (0x25 * extract<7:0>(v10725))
  t806 = (0x26 * extract<7:0>(v10725))
  t807 = (0x27 * extract<7:0>(v10725))
  t808 = (0x28 * extract<7:0>(v10725))
  t809 = (0x29 * extract<7:0>(v10725))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180013e63: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18103cf74: mov rbp, rsp
    rbp = v2770;

    // 0x18103cf7e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18103cf99: mov rdx, rdi
    rdx = v2792;

    // 0x18103cfb7: mov rdx, rcx
    rdx = v2874;

    // 0x18103cfbe: or r9, rdx
    r9 = v2814;

    // 0x18103cfc1: mov rdx, rdi
    rdx = v2792;

    // 0x18103cfed: or r9, rax
    r9 = v2947;

    // 0x18103cffa: mov rsi, rdi
    rsi = v2792;

    // 0x18103cffd: xor rsi, rdx
    rsi = v2961;

    // 0x18103d004: mov rax, rsi
    rax = v2972;

    // 0x18103d00b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18103d01c: mov r10, rsi
    r10 = v2972;

    // 0x18103d03a: mov r11, rdi
    r11 = v2792;

    // 0x18103d03d: xor r11, rsi
    r11 = v3035;

    // 0x18103d044: mov rax, r11
    rax = v3046;

    // 0x18103d04b: mov rdx, r11
    rdx = v3046;

    // 0x18103d079: mov r11, rdi
    r11 = v2792;

    // 0x18103d07c: xor r11, r10
    r11 = v3106;

    // 0x18103d083: mov rax, r11
    rax = v3117;

    // 0x18103d08a: mov r14, r11
    r14 = v3117;

    // 0x18103d0b7: or rax, rsi
    rax = v3099;

    // 0x18103d0c8: mov r11, rdi
    r11 = v2792;

    // 0x18103d0cb: xor r11, rsi
    r11 = v3197;

    // 0x18103d0d2: mov rax, r11
    rax = v3208;

    // 0x18103d0d9: mov r14, r11
    r14 = v3208;

    // 0x18103d116: mov rbx, rax
    rbx = v3291;

    // 0x18103d119: mov r14, rax
    r14 = v3291;

    // 0x18103d11f: imul rbx, rcx
    rbx = v3297;

    // 0x18103d1d1: mov r9, rdi
    r9 = v2792;

    // 0x18103d1d4: mov rcx, rdi
    rcx = v2792;

    // 0x18103d1de: mov rsi, rdi
    rsi = v2792;

    // 0x18103d201: mov r13, rdi
    r13 = v2792;

    // 0x18103d204: xor r13, rdx
    r13 = v3565;

    // 0x18103d20b: mov rax, r13
    rax = v3576;

    // 0x18103d224: mov r12, r13
    r12 = v3576;

    // 0x18103d236: or rsi, r11
    rsi = v3542;

    // 0x18103d24a: mov r13, rdi
    r13 = v2792;

    // 0x18103d24d: xor r13, rdx
    r13 = v3662;

    // 0x18103d254: mov rax, r13
    rax = v3673;

    // 0x18103d25b: mov r11, r13
    r11 = v3673;

    // 0x18103d28a: mov rax, r9
    rax = v3498;

    // 0x18103d28d: xor rax, rdi
    rax = v3733;

    // 0x18103d294: mov r12, rax
    r12 = v3744;

    // 0x18103d29b: mov r13, rax
    r13 = v3744;

    // 0x18103d2c8: mov r12, r14
    r12 = v3295;

    // 0x18103d2e2: mov rax, r9
    rax = v3498;

    // 0x18103d2e5: xor rax, r8
    rax = v3834;

    // 0x18103d2ec: mov rdx, rax
    rdx = v3845;

    // 0x18103d2f3: mov rdi, rax
    rdi = v3845;

    // 0x18103d327: mov rdx, rax
    rdx = v3910;

    // 0x18103d331: add rsi, r12
    rsi = v3934;

    // 0x18103d334: mov rax, qword ptr [rbp - 0x20]
    rax = v3437;

    // 0x18103d338: sub rsi, rax
    rsi = v3942;

    // 0x18103d33b: mov r11, rsi
    r11 = v3952;

    // 0x18103d33e: add rax, rbx
    rax = v3399;

    // 0x18103d36f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v4009;

    // 0x18103d37a: mov r8, rcx
    r8 = v4021;

    // 0x18103d388: sub rdi, r9
    rdi = v4042;

    // 0x18103d38b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3273;

    // 0x18103d392: mov rax, r14
    rax = v4052;

    // 0x18103d395: imul rax, rdi
    rax = v4044;

    // 0x18103d3a0: sub rsi, r9
    rsi = v4060;

    // 0x18103d3ad: add rax, r9
    rax = v4056;

    // 0x18103d3b0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3424;

    // 0x18103d3b8: add rax, rsi
    rax = v4090;

    // 0x18103d3bf: sub rdi, rsi
    rdi = v4082;

    // 0x18103d3c2: mov r10, rdi
    r10 = v4123;

    // 0x18103d3ef: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x18103d3f6: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2234;

    // 0x18103d411: mov rax, qword ptr [rbp - 0x30]
    rax = v3483;

    // 0x18103d419: add rsi, rdi
    rsi = v4194;

    // 0x18103d42e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2398;

    // 0x18103d45b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2823;

    // 0x18103d463: mov r8, rdi
    r8 = v4308;

    // 0x18103d46a: or rax, r8
    rax = v4282;

    // 0x18103d47a: mov r11, qword ptr [rbp - 0x70]
    r11 = v2894;

    // 0x18103d496: or rax, rsi
    rax = v4363;

    // 0x18103d4a0: mov r12, r8
    r12 = v4377;

    // 0x18103d4a6: imul r12, r14
    r12 = v4381;

    // 0x18103d4bb: mov rsi, rax
    rsi = v4411;

    // 0x18103d4d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3522;

    // 0x18103d4de: or rdi, rax
    rdi = v4421;

    // 0x18103d4e1: mov rax, r8
    rax = v4377;

    // 0x18103d4e4: mov rbx, r8
    rbx = v4377;

    // 0x18103d4f2: add rdi, rax
    rdi = v4476;

    // 0x18103d4f5: sub rdi, rsi
    rdi = v4484;

    // 0x18103d4f8: add rsi, r12
    rsi = v4393;

    // 0x18103d513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3483;

    // 0x18103d530: mov rdx, r9
    rdx = v3498;

    // 0x18103d549: mov r8, rdi
    r8 = v4624;

    // 0x18103d550: or r12, r8
    r12 = v4600;

    // 0x18103d56e: or r12, rsi
    r12 = v4675;

    // 0x18103d571: mov r13, rbx
    r13 = v4462;

    // 0x18103d577: imul r13, r14
    r13 = v4691;

    // 0x18103d57b: mov rcx, r14
    rcx = v4052;

    // 0x18103d58b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3424;

    // 0x18103d593: mov rdi, rsi
    rdi = v4725;

    // 0x18103d596: mov r12, rdx
    r12 = v4596;

    // 0x18103d5aa: mov rax, qword ptr [rbp - 0x50]
    rax = v3502;

    // 0x18103d5b1: mov r10, qword ptr [rbp - 0x18]
    r10 = v3522;

    // 0x18103d5c0: or r8, rsi
    r8 = v4737;

    // 0x18103d5c3: mov rsi, rbx
    rsi = v4462;

    // 0x18103d5c9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3910;

    // 0x18103d5d4: add r8, rsi
    r8 = v4796;

    // 0x18103d5d7: sub r8, rdi
    r8 = v4804;

    // 0x18103d5da: add rdi, r13
    rdi = v4705;

    // 0x18103d5e4: mov r13, qword ptr [rbp - 0x30]
    r13 = v3483;

    // 0x18103d606: mov rdx, r15
    rdx = v2985;

    // 0x18103d633: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2823;

    // 0x18103d641: or rdi, rsi
    rdi = v4922;

    // 0x18103d648: mov rsi, r11
    rsi = v4342;

    // 0x18103d664: or rdi, rsi
    rdi = v4988;

    // 0x18103d66e: mov rsi, r11
    rsi = v5011;

    // 0x18103d674: imul rsi, rcx
    rsi = v5015;

    // 0x18103d682: mov r8, rdi
    r8 = v5004;

    // 0x18103d68c: mov r9, rcx
    r9 = v5047;

    // 0x18103d6a5: mov rbx, r8
    rbx = v5037;

    // 0x18103d6a8: add r15, r9
    r15 = v5064;

    // 0x18103d6bd: or r10, rdi
    r10 = v5057;

    // 0x18103d6c4: mov rdi, r11
    rdi = v5011;

    // 0x18103d6dc: add rdi, r10
    rdi = v5142;

    // 0x18103d6e2: sub rdi, r9
    rdi = v5180;

    // 0x18103d6e5: mov r8, rdi
    r8 = v5188;

    // 0x18103d72a: add rsi, rdi
    rsi = v5244;

    // 0x18103d73e: mov rax, rdx
    rax = v4878;

    // 0x18103d74b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4021;

    // 0x18103d76f: mov r15, qword ptr [rbp - 0x110]
    r15 = v3340;

    // 0x18103d77a: sub rcx, rsi
    rcx = v5326;

    // 0x18103d78a: add rsi, qword ptr [rbp - 0x68]
    rsi = v4244;

    // 0x18103d792: add rsi, rdx
    rsi = v5358;

    // 0x18103d79c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x18103d7a3: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2247;

    // 0x18103d7aa: lea rcx, [r11 + 0x10]
    rcx = t1;

    // 0x18103d7b8: and rdx, rcx
    rdx = t2;

    // 0x18103d7c6: mov r10, r11
    r10 = v5391;

    // 0x18103d7c9: shr r10, 0x24
    r10 = t3;

    // 0x18103d7d1: adc r10d, 0
    r10 = t4;

    // 0x18103d7d5: shl r10, 0x24
    r10 = t5;

    // 0x18103d7d9: or r10, rdx
    r10 = t6;

    // 0x18103d7dc: mov rdi, rbx
    rdi = v5066;

    // 0x18103d7df: sub rdi, r10
    rdi = t7;

    // 0x18103d7e9: mov rsi, r12
    rsi = v4731;

    // 0x18103d7ec: sbb rsi, r11
    rsi = t8;

    // 0x18103d7f6: mov rax, qword ptr [rbp - 0xb8]
    rax = v3370;

    // 0x18103d7fd: imul rsi, rax
    rsi = v5482;

    // 0x18103d801: imul rdi, rax
    rdi = v5461;

    // 0x18103d805: mov rcx, rdi
    rcx = v5507;

    // 0x18103d808: add rcx, r10
    rcx = t9;

    // 0x18103d80b: mov rdx, rsi
    rdx = v5503;

    // 0x18103d80e: adc rdx, r11
    rdx = t10;

    // 0x18103d811: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x18103d818: lea r8d, [rax + 0x10]
    r8 = t11;

    // 0x18103d81c: and r8d, 0xfffffff
    r8 = t12;

    // 0x18103d823: mov r9, rax
    r9 = v5531;

    // 0x18103d826: shr r9, 0x1c
    r9 = t13;

    // 0x18103d830: setb bl
    rbx = t14;

    // 0x18103d833: add r9d, ebx
    r9 = t15;

    // 0x18103d836: mov r14, r9
    r14 = v5571;

    // 0x18103d839: shl r14, 0x1c
    r14 = t16;

    // 0x18103d83d: or r8, r14
    r8 = t17;

    // 0x18103d840: mov r14, rax
    r14 = v5531;

    // 0x18103d847: shr r14, 0x38
    r14 = t18;

    // 0x18103d852: sete r9b
    r9 = t19;

    // 0x18103d856: and bl, r9b
    rbx = t20;

    // 0x18103d859: add bl, r14b
    rbx = t21;

    // 0x18103d866: and r9, r8
    r9 = t22;

    // 0x18103d869: movzx r8d, bl
    r8 = t23;

    // 0x18103d86d: shl r8, 0x38
    r8 = t24;

    // 0x18103d871: or r9, r8
    r9 = t25;

    // 0x18103d87b: mov r8, r9
    r8 = v5659;

    // 0x18103d885: sub r8, r10
    r8 = t26;

    // 0x18103d88f: mov r9, rax
    r9 = v5531;

    // 0x18103d892: sbb r9, r11
    r9 = t27;

    // 0x18103d89c: sub r8, rdi
    r8 = t28;

    // 0x18103d89f: sbb r9, rsi
    r9 = t29;

    // 0x18103d8aa: add rcx, r8
    rcx = v5513;

    // 0x18103d8ad: adc rdx, r9
    rdx = t30;

    // 0x18103d8b0: mov r15, qword ptr [rbp - 0x18]
    r15 = v5110;

    // 0x18103d8b4: sub r15, r10
    r15 = t31;

    // 0x18103d8bb: mov rbx, r12
    rbx = v4731;

    // 0x18103d8be: sbb rbx, r11
    rbx = t32;

    // 0x18103d8c8: sub r15, rdi
    r15 = t33;

    // 0x18103d8cb: mov rdi, rbx
    rdi = v5793;

    // 0x18103d8ce: sbb rdi, rsi
    rdi = t34;

    // 0x18103d8d1: sub r15, r8
    r15 = v5812;

    // 0x18103d8d4: sbb rdi, r9
    rdi = t35;

    // 0x18103d8df: add r15, rcx
    r15 = v5754;

    // 0x18103d8e9: adc rdi, rdx
    rdi = t36;

    // 0x18103d8fd: mov r9, r11
    r9 = v5391;

    // 0x18103d900: xor r9, rdx
    r9 = t37;

    // 0x18103d903: imul r9, rdx
    r9 = t38;

    // 0x18103d907: mov rdi, r9
    rdi = v5903;

    // 0x18103d90a: shr rdi, 0x3c
    rdi = t39;

    // 0x18103d90e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4878;

    // 0x18103d920: mov r10, r9
    r10 = v5903;

    // 0x18103d925: shr r10, cl
    r10 = v5935;

    // 0x18103d928: mov ecx, edi
    rcx = t40;

    // 0x18103d92a: shr r10, cl
    r10 = t41;

    // 0x18103d937: mov r14, r11
    r14 = v5391;

    // 0x18103d93a: xor r14, rbx
    r14 = t42;

    // 0x18103d93d: imul r14, rbx
    r14 = t43;

    // 0x18103d941: mov rdi, r14
    rdi = v5967;

    // 0x18103d944: shr rdi, 0x3c
    rdi = t44;

    // 0x18103d948: mov r8, r14
    r8 = v5967;

    // 0x18103d94d: shr r8, cl
    r8 = v5980;

    // 0x18103d950: mov ecx, edi
    rcx = t45;

    // 0x18103d952: shr r8, cl
    r8 = t46;

    // 0x18103d955: xor r10, r9
    r10 = t47;

    // 0x18103d958: imul r10, rdx
    r10 = t48;

    // 0x18103d95c: xor r8, r14
    r8 = t49;

    // 0x18103d95f: imul r8, rbx
    r8 = t50;

    // 0x18103d96d: mov r9, r11
    r9 = v5391;

    // 0x18103d970: xor r9, rdx
    r9 = t51;

    // 0x18103d973: imul r9, rdx
    r9 = t52;

    // 0x18103d977: mov rdi, r9
    rdi = v6034;

    // 0x18103d97a: shr rdi, 0x3c
    rdi = t53;

    // 0x18103d97e: mov rbx, r9
    rbx = v6034;

    // 0x18103d983: shr rbx, cl
    rbx = v6047;

    // 0x18103d986: mov ecx, edi
    rcx = t54;

    // 0x18103d988: shr rbx, cl
    rbx = t55;

    // 0x18103d98b: xor rbx, r9
    rbx = t56;

    // 0x18103d98e: imul rbx, rdx
    rbx = t57;

    // 0x18103d992: xor r10, r8
    r10 = t58;

    // 0x18103d9a6: add rdx, r10
    rdx = t59;

    // 0x18103d9a9: xor rbx, r8
    rbx = t60;

    // 0x18103d9bb: sete dil
    rdi = t61;

    // 0x18103d9bf: mov r10d, edi
    r10 = t62;

    // 0x18103d9d2: mov rbx, r11
    rbx = v5391;

    // 0x18103d9d9: xor rbx, r9
    rbx = t63;

    // 0x18103d9dc: imul rbx, r9
    rbx = t64;

    // 0x18103d9e0: mov rdi, rbx
    rdi = v6165;

    // 0x18103d9e3: shr rdi, 0x3c
    rdi = t65;

    // 0x18103d9e7: mov r14, rbx
    r14 = v6165;

    // 0x18103d9ec: shr r14, cl
    r14 = v6178;

    // 0x18103d9ef: mov ecx, edi
    rcx = t66;

    // 0x18103d9f1: shr r14, cl
    r14 = t67;

    // 0x18103d9f4: xor r14, rbx
    r14 = t68;

    // 0x18103d9f7: imul r14, r9
    r14 = t69;

    // 0x18103d9fb: xor r14, r8
    r14 = t70;

    // 0x18103da0d: sete al
    rax = t71;

    // 0x18103da20: mov rbx, r11
    rbx = v5391;

    // 0x18103da23: xor rbx, r9
    rbx = t72;

    // 0x18103da26: imul rbx, r9
    rbx = t73;

    // 0x18103da2a: mov rdi, rbx
    rdi = v6254;

    // 0x18103da2d: shr rdi, 0x3c
    rdi = t74;

    // 0x18103da31: mov r14, rbx
    r14 = v6254;

    // 0x18103da36: shr r14, cl
    r14 = v6267;

    // 0x18103da39: mov ecx, edi
    rcx = t75;

    // 0x18103da3b: shr r14, cl
    r14 = t76;

    // 0x18103da3e: xor r14, rbx
    r14 = t77;

    // 0x18103da41: imul r14, r9
    r14 = t78;

    // 0x18103da45: xor r14, r8
    r14 = t79;

    // 0x18103da48: and eax, r10d
    rax = t80;

    // 0x18103da4b: mov r11d, eax
    r11 = t80;

    // 0x18103da63: sete al
    rax = t81;

    // 0x18103da73: mov r9, r12
    r9 = v4731;

    // 0x18103da76: xor r9, rdi
    r9 = v6349;

    // 0x18103da7d: mov rsi, r9
    rsi = v6360;

    // 0x18103da84: mov r8, r9
    r8 = v6360;

    // 0x18103da87: mov r10b, byte ptr [rbp - 0x88]
    r10 = t82;

    // 0x18103da8e: mov ecx, r10d
    rcx = t83;

    // 0x18103daa6: mov rbx, r12
    rbx = v4731;

    // 0x18103daa9: mov r15, r12
    r15 = v4731;

    // 0x18103daac: xor rbx, r9
    rbx = v6403;

    // 0x18103dab3: mov rsi, rbx
    rsi = v6416;

    // 0x18103daba: mov r14, rbx
    r14 = v6416;

    // 0x18103dabd: mov ecx, r10d
    rcx = t84;

    // 0x18103dad3: mov ecx, r11d
    rcx = t80;

    // 0x18103dad6: and ecx, eax
    rcx = t85;

    // 0x18103dadf: imul rdx, rcx
    rdx = t86;

    // 0x18103dae3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3370;

    // 0x18103dafa: sub rdi, rdx
    rdi = t87;

    // 0x18103db04: imul rdi, rax
    rdi = v6503;

    // 0x18103db2b: mov rbx, r15
    rbx = v6407;

    // 0x18103db2e: xor rbx, r9
    rbx = v6565;

    // 0x18103db35: mov rsi, rbx
    rsi = v6576;

    // 0x18103db3c: mov r14, rbx
    r14 = v6576;

    // 0x18103db3f: mov ecx, r10d
    rcx = t88;

    // 0x18103db61: sete r11b
    r11 = t89;

    // 0x18103db73: mov rbx, r15
    rbx = v6407;

    // 0x18103db7d: xor rbx, r9
    rbx = v6644;

    // 0x18103db84: mov rsi, rbx
    rsi = v6666;

    // 0x18103db8b: mov r14, rbx
    r14 = v6666;

    // 0x18103db8e: mov ecx, r10d
    rcx = t90;

    // 0x18103dbd1: mov r14, r15
    r14 = v6407;

    // 0x18103dbd4: xor r14, rbx
    r14 = v6762;

    // 0x18103dbdb: mov rsi, r14
    rsi = v6773;

    // 0x18103dbe2: mov r15, r14
    r15 = v6773;

    // 0x18103dbe5: mov ecx, r10d
    rcx = t91;

    // 0x18103dbfa: add rdi, rdx
    rdi = t92;

    // 0x18103dbfd: sub r15, rdi
    r15 = t93;

    // 0x18103dc0a: add rcx, r15
    rcx = t94;

    // 0x18103dc1f: mov rax, rcx
    rax = v6871;

    // 0x18103dc2c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5531;

    // 0x18103dc30: mov r9, rdx
    r9 = v6879;

    // 0x18103dc33: xor r9, r8
    r9 = t95;

    // 0x18103dc36: imul r9, r8
    r9 = t96;

    // 0x18103dc3a: mov rsi, r9
    rsi = v6890;

    // 0x18103dc3d: shr rsi, 0x3c
    rsi = t97;

    // 0x18103dc41: mov r10, r13
    r10 = v5916;

    // 0x18103dc4d: mov r15, r9
    r15 = v6890;

    // 0x18103dc52: shr r15, cl
    r15 = t98;

    // 0x18103dc55: mov ecx, esi
    rcx = t99;

    // 0x18103dc57: shr r15, cl
    r15 = t100;

    // 0x18103dc5a: add rax, rdi
    rax = v6825;

    // 0x18103dc5d: mov r12, rax
    r12 = v6943;

    // 0x18103dc6e: mov r13, rdx
    r13 = v6879;

    // 0x18103dc71: mov r11, rdx
    r11 = v6879;

    // 0x18103dc74: xor r13, rdi
    r13 = t101;

    // 0x18103dc77: imul r13, rdi
    r13 = t102;

    // 0x18103dc7b: mov rsi, r13
    rsi = v6977;

    // 0x18103dc7e: shr rsi, 0x3c
    rsi = t103;

    // 0x18103dc82: mov r14, r13
    r14 = v6977;

    // 0x18103dc87: shr r14, cl
    r14 = t104;

    // 0x18103dc8a: mov ecx, esi
    rcx = t105;

    // 0x18103dc8c: shr r14, cl
    r14 = t106;

    // 0x18103dc8f: xor r15, r9
    r15 = t107;

    // 0x18103dc92: imul r15, r8
    r15 = t108;

    // 0x18103dc96: xor r14, r13
    r14 = t109;

    // 0x18103dc99: imul r14, rdi
    r14 = t110;

    // 0x18103dc9d: mov rax, r10
    rax = v6903;

    // 0x18103dcaa: mov rax, qword ptr [rbp - 0x110]
    rax = v3340;

    // 0x18103dcbd: sub rdx, r12
    rdx = t111;

    // 0x18103dccb: mov r12, rdx
    r12 = v7082;

    // 0x18103dcce: xor r15, r14
    r15 = t112;

    // 0x18103dcde: xor rdx, r15
    rdx = t113;

    // 0x18103dce8: sete r9b
    r9 = t114;

    // 0x18103dcfa: mov rsi, r11
    rsi = v6968;

    // 0x18103dcfd: xor rsi, r15
    rsi = t115;

    // 0x18103dd00: imul rsi, r15
    rsi = t116;

    // 0x18103dd04: mov rdi, rsi
    rdi = v7146;

    // 0x18103dd07: shr rdi, 0x3c
    rdi = t117;

    // 0x18103dd0b: mov r13, rsi
    r13 = v7146;

    // 0x18103dd10: shr r13, cl
    r13 = t118;

    // 0x18103dd13: mov ecx, edi
    rcx = t119;

    // 0x18103dd15: shr r13, cl
    r13 = t120;

    // 0x18103dd18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2673;

    // 0x18103dd1f: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x18103dd29: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x18103dd34: mov rdi, qword ptr [rdx + 0x80]
    rdi = v2049;

    // 0x18103dd3b: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x18103dd65: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18103dd85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3962;

    // 0x18103dd89: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4227;

    // 0x18103dd94: xor r13, rsi
    r13 = t121;

    // 0x18103dd97: imul r13, r15
    r13 = t122;

    // 0x18103dd9b: xor r13, r14
    r13 = t123;

    // 0x18103dda8: xor rcx, r13
    rcx = t124;

    // 0x18103ddb2: sete dl
    rdx = t125;

    // 0x18103ddc2: mov r15, r11
    r15 = v6968;

    // 0x18103ddc5: xor r15, r10
    r15 = t126;

    // 0x18103ddc8: imul r15, r10
    r15 = t127;

    // 0x18103ddcc: mov rsi, r15
    rsi = v7347;

    // 0x18103ddcf: shr rsi, 0x3c
    rsi = t128;

    // 0x18103ddd3: mov r13, r15
    r13 = v7347;

    // 0x18103ddd8: shr r13, cl
    r13 = t129;

    // 0x18103dddb: mov ecx, esi
    rcx = t130;

    // 0x18103dddd: shr r13, cl
    r13 = t131;

    // 0x18103dde0: xor r13, r15
    r13 = t132;

    // 0x18103dde3: imul r13, r10
    r13 = t133;

    // 0x18103dde7: mov r10d, r9d
    r10 = t134;

    // 0x18103ddea: and r10b, dl
    r10 = t135;

    // 0x18103dded: and r10b, al
    r10 = t136;

    // 0x18103ddf0: xor r13, r14
    r13 = t137;

    // 0x18103ddff: xor rcx, r13
    rcx = t138;

    // 0x18103de09: sete al
    rax = t139;

    // 0x18103de1c: mov r13, r11
    r13 = v6968;

    // 0x18103de1f: xor r13, r15
    r13 = t140;

    // 0x18103de22: imul r13, r15
    r13 = t141;

    // 0x18103de26: mov rsi, r13
    rsi = v7463;

    // 0x18103de29: shr rsi, 0x3c
    rsi = t142;

    // 0x18103de2d: mov r11, r13
    r11 = v7463;

    // 0x18103de32: shr r11, cl
    r11 = t143;

    // 0x18103de35: mov ecx, esi
    rcx = t144;

    // 0x18103de37: shr r11, cl
    r11 = t145;

    // 0x18103de3a: mov rax, qword ptr [rbp - 0x60]
    rax = v4104;

    // 0x18103de3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4208;

    // 0x18103de45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4263;

    // 0x18103de50: mov rax, qword ptr [rbp - 0xe0]
    rax = v4500;

    // 0x18103de57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4567;

    // 0x18103de64: xor r11, r13
    r11 = t146;

    // 0x18103de67: imul r11, r15
    r11 = t147;

    // 0x18103de6b: xor r11, r14
    r11 = t148;

    // 0x18103de75: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6943;

    // 0x18103de79: sub r11, rbx
    r11 = t149;

    // 0x18103de7c: mov rsi, r12
    rsi = v7086;

    // 0x18103de86: sub r11, r12
    r11 = v7555;

    // 0x18103de93: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6407;

    // 0x18103de9a: mov r15, rdx
    r15 = v7586;

    // 0x18103de9d: xor r15, rax
    r15 = v7584;

    // 0x18103dea4: mov rax, r15
    rax = v7597;

    // 0x18103deab: mov r14, r15
    r14 = v7597;

    // 0x18103deca: add r12, r11
    r12 = t150;

    // 0x18103ded7: mov rax, rdx
    rax = v7586;

    // 0x18103deda: mov r9, rdx
    r9 = v7586;

    // 0x18103dedd: xor rax, r13
    rax = v7642;

    // 0x18103dee4: mov rdx, rax
    rdx = v7655;

    // 0x18103deeb: mov r11, rax
    r11 = v7655;

    // 0x18103df23: mov rax, qword ptr [rbp - 0x90]
    rax = v4878;

    // 0x18103df2a: mov r13, qword ptr [rbp - 0x30]
    r13 = v3483;

    // 0x18103df35: add r10, rbx
    r10 = v7553;

    // 0x18103df42: sub rbx, r10
    rbx = t151;

    // 0x18103df78: mov r14, r9
    r14 = v7646;

    // 0x18103df7b: xor r14, rsi
    r14 = v7817;

    // 0x18103df82: mov rax, r14
    rax = v7828;

    // 0x18103df89: mov r15, r14
    r15 = v7828;

    // 0x18103dfc8: mov r15, r9
    r15 = v7646;

    // 0x18103dfcb: xor r15, rdx
    r15 = v7916;

    // 0x18103dfd2: mov rax, r15
    rax = v7927;

    // 0x18103dfd9: mov r13, r15
    r13 = v7927;

    // 0x18103e013: mov r13, rax
    r13 = v8008;

    // 0x18103e020: mov r14, r9
    r14 = v7646;

    // 0x18103e023: xor r14, rdx
    r14 = v8017;

    // 0x18103e02a: mov rax, r14
    rax = v8028;

    // 0x18103e031: mov r9, r14
    r9 = v8028;

    // 0x18103e050: mov rax, r9
    rax = v8072;

    // 0x18103e053: sub rax, qword ptr [rbp - 0x58]
    rax = t152;

    // 0x18103e057: sub rax, qword ptr [rbp - 0x158]
    rax = v8092;

    // 0x18103e05e: sub rax, r12
    rax = v8100;

    // 0x18103e061: sub rax, rbx
    rax = v8108;

    // 0x18103e06e: add rcx, rax
    rcx = t153;

    // 0x18103e071: add r10, qword ptr [rbp - 0xa8]
    r10 = t154;

    // 0x18103e078: add r10, rbx
    r10 = v8134;

    // 0x18103e085: add rax, r10
    rax = t155;

    // 0x18103e08c: add rax, rcx
    rax = v8152;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    rcx = t156;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    rcx = t157;

    // 0x18103e0c2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v6853;

    // 0x18103e0c9: or ecx, ebx
    rcx = t157;

    // 0x18103e0ce: and ecx, eax
    rcx = t158;

    // 0x18103e0d0: mov r10, qword ptr [rbp - 0x60]
    r10 = v7714;

    // 0x18103e0d4: or ecx, r10d
    rcx = t158;

    // 0x18103e0da: and edx, ecx
    rdx = t159;

    // 0x18103e0dc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7210;

    // 0x18103e0e3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7195;

    // 0x18103e0ea: sub rsi, rcx
    rsi = t160;

    // 0x18103e0ed: and edx, 1
    rdx = t161;

    // 0x18103e0f0: or edx, r13d
    rdx = t161;

    // 0x18103e0f3: imul rdx, rsi
    rdx = t162;

    // 0x18103e0f7: add rdx, rcx
    rdx = t163;

    // 0x18103e10b: mov r15, qword ptr [rbp - 0x90]
    r15 = v4878;

    // 0x18103e11f: imul rcx, rdi
    rcx = t164;

    // 0x18103e123: sub rcx, rdx
    rcx = t165;

    // 0x18103e130: add rcx, rsi
    rcx = t166;

    // 0x18103e133: mov r11, qword ptr [rbp - 0x130]
    r11 = v6468;

    // 0x18103e13a: imul rcx, r11
    rcx = t167;

    // 0x18103e13e: add rcx, rdx
    rcx = t168;

    // 0x18103e14e: sub r8, rcx
    r8 = t169;

    // 0x18103e15b: add rdx, r8
    rdx = t170;

    // 0x18103e15e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8399;

    // 0x18103e163: sub rdi, rcx
    rdi = t171;

    // 0x18103e166: sub rdi, rdx
    rdi = t172;

    // 0x18103e169: add rdi, rsi
    rdi = t173;

    // 0x18103e16c: mov rsi, rdi
    rsi = v8427;

    // 0x18103e180: sub r8, rcx
    r8 = t174;

    // 0x18103e183: sub r8, rdx
    r8 = t175;

    // 0x18103e186: sub r8, rsi
    r8 = v8458;

    // 0x18103e193: add r9, r8
    r9 = t176;

    // 0x18103e196: mov r14, qword ptr [rbp - 0x68]
    r14 = v7069;

    // 0x18103e1ab: sub r8, rcx
    r8 = t177;

    // 0x18103e1ae: sub r8, rdx
    r8 = t178;

    // 0x18103e1b1: sub r8, rsi
    r8 = v8507;

    // 0x18103e1b4: add rsi, r9
    rsi = v8486;

    // 0x18103e1b7: sub r8, r9
    r8 = v8515;

    // 0x18103e1ba: sub rdi, rsi
    rdi = v8427;

    // 0x18103e1bd: mov r9, rdi
    r9 = v8539;

    // 0x18103e1c4: mov r15, r10
    r15 = v8262;

    // 0x18103e1c7: sub r8, r9
    r8 = v8531;

    // 0x18103e1d4: add r10, r8
    r10 = t179;

    // 0x18103e1d7: add rdx, rcx
    rdx = t180;

    // 0x18103e1da: add rdx, rsi
    rdx = v8573;

    // 0x18103e1dd: sub rdi, r9
    rdi = v8539;

    // 0x18103e1e0: add rdx, r9
    rdx = v8581;

    // 0x18103e1e3: mov r8, qword ptr [rbp - 0x98]
    r8 = v7767;

    // 0x18103e1ee: sub rdi, r10
    rdi = v8589;

    // 0x18103e1f1: add rdx, r10
    rdx = v8597;

    // 0x18103e1fe: add rcx, rdx
    rcx = t181;

    // 0x18103e205: add rcx, rdi
    rcx = v8629;

    // 0x18103e20f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7425;

    // 0x18103e216: or rdx, qword ptr [rbp - 0x188]
    rdx = t182;

    // 0x18103e21d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8205;

    // 0x18103e228: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5531;

    // 0x18103e22c: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5659;

    // 0x18103e233: sub rcx, rsi
    rcx = t183;

    // 0x18103e236: mov rdi, r13
    rdi = v8015;

    // 0x18103e240: or rdi, r8
    rdi = v8605;

    // 0x18103e24a: mov r10, r8
    r10 = v8605;

    // 0x18103e24d: or rdx, qword ptr [rbp - 0x180]
    rdx = t184;

    // 0x18103e254: setne dl
    rdx = t185;

    // 0x18103e257: or dl, r12b
    rdx = t186;

    // 0x18103e25a: and al, dl
    rax = t187;

    // 0x18103e25c: movzx eax, al
    rax = t188;

    // 0x18103e25f: or rax, rdi
    rax = v8759;

    // 0x18103e262: imul rax, rcx
    rax = t189;

    // 0x18103e266: add rax, rsi
    rax = t190;

    // 0x18103e270: mov r12, qword ptr [rbp - 0x48]
    r12 = v5391;

    // 0x18103e274: mov rax, r12
    rax = v8791;

    // 0x18103e277: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5452;

    // 0x18103e27e: sub rax, rdx
    rax = t191;

    // 0x18103e281: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6511;

    // 0x18103e285: or rcx, rbx
    rcx = v8805;

    // 0x18103e28c: or r10, r14
    r10 = v8484;

    // 0x18103e28f: or r10, r11
    r10 = v8366;

    // 0x18103e292: or r10, r13
    r10 = v8832;

    // 0x18103e295: or r10, rcx
    r10 = t192;

    // 0x18103e298: or r10, r15
    r10 = v8846;

    // 0x18103e29b: imul r10, rax
    r10 = t193;

    // 0x18103e29f: mov r11, rdx
    r11 = v8795;

    // 0x18103e2a2: add r10, rdx
    r10 = t194;

    // 0x18103e2a5: mov r13, qword ptr [rbp - 0x190]
    r13 = v7236;

    // 0x18103e2ac: sub r13, rdx
    r13 = t195;

    // 0x18103e2af: mov r15, qword ptr [rbp - 0x198]
    r15 = v7223;

    // 0x18103e2b6: sbb r15, r12
    r15 = t196;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    rax = t197;

    // 0x18103e2bc: and al, byte ptr [rbp - 0x118]
    rax = t198;

    // 0x18103e2c2: movzx r9d, al
    r9 = t199;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    r9 = t200;

    // 0x18103e2d1: mov rdi, r9
    rdi = v8909;

    // 0x18103e2d4: imul rdi, r15
    rdi = t201;

    // 0x18103e2d8: imul r9, r13
    r9 = t202;

    // 0x18103e2dc: add r11, r9
    r11 = t203;

    // 0x18103e2df: mov rdx, rdi
    rdx = v8929;

    // 0x18103e2e2: adc rdx, r12
    rdx = t204;

    // 0x18103e2e5: mov rax, qword ptr [rbp - 0x90]
    rax = v4878;

    // 0x18103e2ef: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3370;

    // 0x18103e2fb: mov r8, r9
    r8 = v8933;

    // 0x18103e2fe: neg r8
    r8 = t205;

    // 0x18103e306: sbb rsi, rdi
    rsi = t206;

    // 0x18103e309: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v5461;

    // 0x18103e310: sub rbx, r9
    rbx = t207;

    // 0x18103e313: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5482;

    // 0x18103e31a: sbb r9, rdi
    r9 = t208;

    // 0x18103e31d: imul r9, rcx
    r9 = v9007;

    // 0x18103e321: imul rbx, rcx
    rbx = v8997;

    // 0x18103e325: add r11, rbx
    r11 = t209;

    // 0x18103e328: adc rdx, r9
    rdx = t210;

    // 0x18103e33c: mov r14, qword ptr [rbp - 0x40]
    r14 = v6552;

    // 0x18103e343: sub r8, rbx
    r8 = t211;

    // 0x18103e346: sbb rsi, r9
    rsi = t212;

    // 0x18103e349: add r13, r8
    r13 = t213;

    // 0x18103e34c: adc r15, rsi
    r15 = t214;

    // 0x18103e35b: add r11, r13
    r11 = v9023;

    // 0x18103e35e: adc rdx, r15
    rdx = t215;

    // 0x18103e361: mov rbx, r15
    rbx = v9109;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t216;

    // 0x18103e36b: and r9b, byte ptr [rbp - 2]
    r9 = t217;

    // 0x18103e36f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3340;

    // 0x18103e378: and r9b, dil
    r9 = t218;

    // 0x18103e37f: mov r9, qword ptr [rbp - 0x70]
    r9 = v7122;

    // 0x18103e389: mov r15, r9
    r15 = v9172;

    // 0x18103e38c: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v5690;

    // 0x18103e393: add r14, r8
    r14 = t219;

    // 0x18103e396: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v5711;

    // 0x18103e39d: adc r12, rsi
    r12 = t220;

    // 0x18103e3a0: mov rax, qword ptr [rbp - 0x220]
    rax = v4858;

    // 0x18103e3a7: mov rdi, qword ptr [rbp - 0x218]
    rdi = v4903;

    // 0x18103e3b5: sub r14, r13
    r14 = v9183;

    // 0x18103e3b8: sbb r12, rbx
    r12 = t221;

    // 0x18103e3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v4820;

    // 0x18103e3c2: mov r9, qword ptr [rbp - 0x228]
    r9 = v4841;

    // 0x18103e3d9: add r11, r14
    r11 = v9117;

    // 0x18103e3dc: adc rdx, r12
    rdx = t222;

    // 0x18103e3df: mov rax, qword ptr [rbp - 0x30]
    rax = v3483;

    // 0x18103e407: add r8, qword ptr [rbp - 0x18]
    r8 = t223;

    // 0x18103e40b: adc rsi, qword ptr [rbp - 0x1d8]
    rsi = t224;

    // 0x18103e412: mov rax, qword ptr [rbp - 0x210]
    rax = v5068;

    // 0x18103e419: mov rdi, qword ptr [rbp - 0x208]
    rdi = v5256;

    // 0x18103e420: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v5404;

    // 0x18103e42b: sub r8, r13
    r8 = v9326;

    // 0x18103e42e: sbb rsi, rbx
    rsi = t225;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    zmm0 = t226;

    // 0x18103e439: sub r8, r14
    r8 = v9359;

    // 0x18103e43c: sbb rsi, r12
    rsi = t227;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    zmm1 = t228;

    // 0x18103e453: add r8, r11
    r8 = v9267;

    // 0x18103e456: adc rsi, rdx
    rsi = t229;

    // 0x18103e459: movlhps xmm1, xmm0
    zmm1 = t230;

    // 0x18103e466: mov rdx, qword ptr [rbp - 0x200]
    rdx = v5370;

    // 0x18103e471: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8671;

    // 0x18103e475: or rdi, qword ptr [rbp - 0x68]
    rdi = v7069;

    // 0x18103e479: or rdi, qword ptr [rbp - 0x128]
    rdi = v6853;

    // 0x18103e480: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6407;

    // 0x18103e487: mov rax, r9
    rax = v9474;

    // 0x18103e48a: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v5037;

    // 0x18103e494: or rdi, qword ptr [rbp - 0x60]
    rdi = v7714;

    // 0x18103e49c: add rdx, rdi
    rdx = v9478;

    // 0x18103e49f: mov rax, qword ptr [rbp - 0x50]
    rax = v5142;

    // 0x18103e4a3: sub rax, rdi
    rax = v9507;

    // 0x18103e4ae: add rax, rdx
    rax = v9499;

    // 0x18103e4b5: mov rax, qword ptr [rbp - 0x48]
    rax = v5391;

    // 0x18103e4b9: mov rdx, rax
    rdx = v9540;

    // 0x18103e4bc: neg rdx
    rdx = t231;

    // 0x18103e4c5: sbb r11, r11
    r11 = t232;

    // 0x18103e4c8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x18103e4cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8164;

    // 0x18103e4d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7264;

    // 0x18103e4db: sub rdi, rax
    rdi = t233;

    // 0x18103e4e2: mov rax, qword ptr [rbp - 0x88]
    rax = v7251;

    // 0x18103e4ef: sbb rax, r15
    rax = t234;

    // 0x18103e4f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v8909;

    // 0x18103e4fd: mov rbx, r14
    rbx = v9621;

    // 0x18103e500: imul rbx, rax
    rbx = t235;

    // 0x18103e504: imul r14, rdi
    r14 = t236;

    // 0x18103e50c: mov r13, r14
    r13 = v9629;

    // 0x18103e50f: neg r13
    r13 = t237;

    // 0x18103e517: sbb rax, rbx
    rax = t238;

    // 0x18103e51a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8312;

    // 0x18103e526: sub rdx, r14
    rdx = t239;

    // 0x18103e529: sbb r11, rbx
    r11 = t240;

    // 0x18103e52c: mov rdi, r9
    rdi = v9474;

    // 0x18103e52f: add rdi, rdx
    rdi = v9677;

    // 0x18103e539: mov r9, r11
    r9 = v9685;

    // 0x18103e53c: adc r9, 0
    r9 = t241;

    // 0x18103e540: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8641;

    // 0x18103e54f: mov r14, rcx
    r14 = v8968;

    // 0x18103e552: imul r14, r9
    r14 = v9716;

    // 0x18103e556: imul rcx, rdi
    rcx = v9695;

    // 0x18103e55a: mov rdi, rcx
    rdi = v9743;

    // 0x18103e55d: neg rdi
    rdi = t242;

    // 0x18103e560: sbb r15, r14
    r15 = t243;

    // 0x18103e567: mov r15, qword ptr [rbp - 0x108]
    r15 = v8772;

    // 0x18103e576: sub r13, rcx
    r13 = t244;

    // 0x18103e579: sbb rax, r14
    rax = t245;

    // 0x18103e57c: add r13, qword ptr [rbp - 0x80]
    r13 = t246;

    // 0x18103e580: adc rax, qword ptr [rbp - 0x88]
    rax = t247;

    // 0x18103e587: mov r15, qword ptr [rbp - 0x40]
    r15 = v9059;

    // 0x18103e593: add rdx, qword ptr [rbp - 0x78]
    rdx = t248;

    // 0x18103e597: adc r11, 0
    r11 = t249;

    // 0x18103e5a3: sub rdx, rcx
    rdx = t250;

    // 0x18103e5a6: sbb r11, r14
    r11 = t251;

    // 0x18103e5a9: sub rdx, r13
    rdx = v9858;

    // 0x18103e5ac: sbb r11, rax
    r11 = t252;

    // 0x18103e5af: mov r10, qword ptr [rbp - 0x70]
    r10 = v9179;

    // 0x18103e5bb: sub rdi, r13
    rdi = v9749;

    // 0x18103e5be: mov r10, qword ptr [rbp - 0x18]
    r10 = v9757;

    // 0x18103e5c2: sbb r10, rax
    r10 = t253;

    // 0x18103e5cd: add rdi, qword ptr [rbp - 0xb0]
    rdi = t254;

    // 0x18103e5d4: adc r10, r9
    r10 = t255;

    // 0x18103e5d7: sub rdi, rdx
    rdi = v9929;

    // 0x18103e5da: sbb r10, r11
    r10 = t256;

    // 0x18103e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9319;

    // 0x18103e5e9: add rcx, qword ptr [rbp - 0x48]
    rcx = t257;

    // 0x18103e5ed: adc r14, 0
    r14 = t258;

    // 0x18103e5f9: add rcx, qword ptr [rbp - 0x10]
    rcx = t259;

    // 0x18103e5fd: adc r14, rbx
    r14 = t260;

    // 0x18103e600: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9521;

    // 0x18103e60c: add rcx, r13
    rcx = v9998;

    // 0x18103e60f: adc r14, rax
    r14 = t261;

    // 0x18103e612: add rcx, rdx
    rcx = v10027;

    // 0x18103e615: adc r14, r11
    r14 = t262;

    // 0x18103e618: add rcx, rdi
    rcx = v10043;

    // 0x18103e61b: adc r14, r10
    r14 = t263;

    // 0x18103e62e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6079;

    // 0x18103e635: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7535;

    // 0x18103e63c: sub rcx, rdx
    rcx = t264;

    // 0x18103e649: add rax, rcx
    rax = t265;

    // 0x18103e64c: mov r8, qword ptr [rbp - 0x60]
    r8 = v7714;

    // 0x18103e654: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8072;

    // 0x18103e65b: sub rcx, rdx
    rcx = t266;

    // 0x18103e65e: sub rcx, rax
    rcx = v10127;

    // 0x18103e661: mov rsi, rcx
    rsi = v10135;

    // 0x18103e66e: add rcx, rsi
    rcx = t267;

    // 0x18103e671: add rdx, qword ptr [rbp - 0xa8]
    rdx = t268;

    // 0x18103e678: add rdx, rax
    rdx = v10155;

    // 0x18103e685: add rax, rdx
    rax = t269;

    // 0x18103e688: mov r10, qword ptr [rbp - 0x170]
    r10 = v8015;

    // 0x18103e693: add rax, rcx
    rax = v10173;

    // 0x18103e6a8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6468;

    // 0x18103e6af: imul rax, rcx
    rax = t270;

    // 0x18103e6bd: imul rdx, rcx
    rdx = t271;

    // 0x18103e6cb: add rcx, rdx
    rcx = t272;

    // 0x18103e6ce: imul rcx, qword ptr [rbp - 0x28]
    rcx = v10222;

    // 0x18103e6d3: sub rdx, rcx
    rdx = t273;

    // 0x18103e6e0: add rsi, rdx
    rsi = t274;

    // 0x18103e6e8: sub rdx, rsi
    rdx = v10234;

    // 0x18103e6f5: add rdi, rdx
    rdi = t275;

    // 0x18103e6fc: sub rdx, rdi
    rdx = v10256;

    // 0x18103e709: add r8, rdx
    r8 = t276;

    // 0x18103e714: sub rdx, r8
    rdx = v10278;

    // 0x18103e721: add r9, rdx
    r9 = t277;

    // 0x18103e728: add rax, qword ptr [rbp - 0x138]
    rax = t278;

    // 0x18103e72f: add rax, rcx
    rax = t279;

    // 0x18103e732: add rax, rsi
    rax = v10330;

    // 0x18103e735: add rax, rdi
    rax = v10338;

    // 0x18103e738: add rax, r8
    rax = v10346;

    // 0x18103e73b: add rax, r9
    rax = v10354;

    // 0x18103e748: add rcx, rax
    rcx = t280;

    // 0x18103e74b: add rcx, qword ptr [rbp - 0x58]
    rcx = t281;

    // 0x18103e756: pop rbp
    rbp = v2057;

    // 0x1803f9df5: mov rsp, r12
    rsp = v9562;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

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
    rcx = v9664;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9724;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9776;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8866;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t282;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10014;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t283;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10430;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10428;

    // 0x180185aad: mov rdx, rcx
    rdx = v10428;

    // 0x180185ab0: imul rdx, rax
    rdx = t284;

    // 0x180185ab4: mov r15, rdx
    r15 = v10582;

    // 0x180185ab7: shr r15, 0x20
    r15 = t285;

    // 0x180185abb: mov rcx, rdx
    rcx = v10582;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t286;

    // 0x180185ac2: shr r15, cl
    r15 = t287;

    // 0x180185ac5: xor r15, rdx
    r15 = t288;

    // 0x180185ac8: imul r15, rax
    r15 = t289;

    // 0x180185acc: xor r15, rbx
    r15 = t290;

    // 0x180185ad9: imul rax, r15
    rax = t291;

    // 0x180185ae4: neg rax
    rax = t292;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t293;

    // 0x180185b00: neg rax
    rax = t294;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t295;

    // 0x180185b1c: neg rax
    rax = t296;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t297;

    // 0x180185b38: neg rax
    rax = t298;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t299;

    // 0x180185b57: xor r8, rbx
    r8 = t300;

    // 0x180185b5a: xor r8, rax
    r8 = t301;

    // 0x180185b67: imul rax, r15
    rax = t302;

    // 0x180185b72: sub r9, rax
    r9 = t303;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee7f = t311;
    *(uint8_t*)0x7fff001fee7e = t312;
    *(uint8_t*)0x7fff001fee7d = t313;
    *(uint8_t*)0x7fff001fee7c = t314;
    *(uint8_t*)0x7fff001fee7b = t315;
    *(uint8_t*)0x7fff001fee7a = t316;
    *(uint8_t*)0x7fff001fee79 = t317;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001feebf = t325;
    *(uint8_t*)0x7fff001feebe = t326;
    *(uint8_t*)0x7fff001feebd = t327;
    *(uint8_t*)0x7fff001feebc = t328;
    *(uint8_t*)0x7fff001feebb = t329;
    *(uint8_t*)0x7fff001feeba = t330;
    *(uint8_t*)0x7fff001feeb9 = t331;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t332;
    *(uint8_t*)0x7fff001feec6 = t333;
    *(uint8_t*)0x7fff001feec5 = t334;
    *(uint8_t*)0x7fff001feec4 = t335;
    *(uint8_t*)0x7fff001feec3 = t336;
    *(uint8_t*)0x7fff001feec2 = t337;
    *(uint8_t*)0x7fff001feec1 = t338;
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
    *(uint8_t*)0x7fff001feee7 = t339;
    *(uint8_t*)0x7fff001feee6 = t340;
    *(uint8_t*)0x7fff001feee5 = t341;
    *(uint8_t*)0x7fff001feee4 = t342;
    *(uint8_t*)0x7fff001feee3 = t343;
    *(uint8_t*)0x7fff001feee2 = t344;
    *(uint8_t*)0x7fff001feee1 = t345;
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
    *(uint8_t*)0x7fff001feeff = t346;
    *(uint8_t*)0x7fff001feefe = t347;
    *(uint8_t*)0x7fff001feefd = t348;
    *(uint8_t*)0x7fff001feefc = t349;
    *(uint8_t*)0x7fff001feefb = t350;
    *(uint8_t*)0x7fff001feefa = t351;
    *(uint8_t*)0x7fff001feef9 = t352;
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
    *(uint8_t*)0x7fff001fef0f = t353;
    *(uint8_t*)0x7fff001fef0e = t354;
    *(uint8_t*)0x7fff001fef0d = t355;
    *(uint8_t*)0x7fff001fef0c = t356;
    *(uint8_t*)0x7fff001fef0b = t357;
    *(uint8_t*)0x7fff001fef0a = t358;
    *(uint8_t*)0x7fff001fef09 = t359;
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
    *(uint8_t*)0x7fff001fef37 = t360;
    *(uint8_t*)0x7fff001fef36 = t361;
    *(uint8_t*)0x7fff001fef35 = t362;
    *(uint8_t*)0x7fff001fef34 = t363;
    *(uint8_t*)0x7fff001fef33 = t364;
    *(uint8_t*)0x7fff001fef32 = t365;
    *(uint8_t*)0x7fff001fef31 = t366;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef7f = t374;
    *(uint8_t*)0x7fff001fef7e = t375;
    *(uint8_t*)0x7fff001fef7d = t376;
    *(uint8_t*)0x7fff001fef7c = t377;
    *(uint8_t*)0x7fff001fef7b = t378;
    *(uint8_t*)0x7fff001fef7a = t379;
    *(uint8_t*)0x7fff001fef79 = t380;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t381;
    *(uint8_t*)0x7fff001fefbe = t382;
    *(uint8_t*)0x7fff001fefbd = t383;
    *(uint8_t*)0x7fff001fefbc = t384;
    *(uint8_t*)0x7fff001fefbb = t385;
    *(uint8_t*)0x7fff001fefba = t386;
    *(uint8_t*)0x7fff001fefb9 = t387;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e084c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180013e74: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180013e85: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18103cf73: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18103cf8f: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18103cfa2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2823;

    // 0x18103cfa8: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18103cfad: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103cfc8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2894;

    // 0x18103cfcc: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d0fa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d108: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3273;

    // 0x18103d12d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd50e2e8040ad055;

    // 0x18103d143: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd50e2e8040ad056;

    // 0x18103d149: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3340;

    // 0x18103d15c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa961347fa0a37b6;

    // 0x18103d162: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3370;

    // 0x18103d173: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa961347fa0a37b5;

    // 0x18103d191: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3424;

    // 0x18103d199: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3437;

    // 0x18103d1a7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9e0578b955f7723d;

    // 0x18103d1bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9e0578b955f7723e;

    // 0x18103d1c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x18103d1da: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3502;

    // 0x18103d1e5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3522;

    // 0x18103d1f0: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d21d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18103d315: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6187ad661ccaf1de;

    // 0x18103d32a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3910;

    // 0x18103d341: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3962;

    // 0x18103d37d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4021;

    // 0x18103d3bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4104;

    // 0x18103d3fa: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v4171;

    // 0x18103d41c: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4208;

    // 0x18103d427: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4227;

    // 0x18103d438: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4244;

    // 0x18103d440: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v4263;

    // 0x18103d454: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d46d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d4cf: cmp rax, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v4421;

    // 0x18103d4fb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4500;

    // 0x18103d520: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4567;

    // 0x18103d53d: cmp r12d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d553: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d5ae: cmp rsi, rax
    *(bytes<0>*)<sym> = v4737;

    // 0x18103d5dd: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xec;
    *(uint64_t*)0x7fff001fec00 = v4820;

    // 0x18103d5ec: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4841;

    // 0x18103d5fc: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xc3;
    *(uint8_t*)0x7fff001fec12 = 0x79;
    *(uint8_t*)0x7fff001fec11 = 0xa7;
    *(uint64_t*)0x7fff001fec10 = v4858;

    // 0x18103d61b: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4903;

    // 0x18103d630: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18103d644: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103d6ab: mov qword ptr [rbp - 0x210], r15
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xec;
    *(uint64_t*)0x7fff001fec20 = v5068;

    // 0x18103d6b2: cmp rdi, rax
    *(bytes<0>*)<sym> = v5057;

    // 0x18103d6c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5110;

    // 0x18103d6d1: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5142;

    // 0x18103d6d5: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5037;

    // 0x18103d72d: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x80;
    *(uint8_t*)0x7fff001fec2a = 0x2f;
    *(uint8_t*)0x7fff001fec29 = 0x3d;
    *(uint64_t*)0x7fff001fec28 = v5256;

    // 0x18103d741: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x60;
    *(uint8_t*)0x7fff001feda6 = 0x92;
    *(uint8_t*)0x7fff001feda5 = 0x44;
    *(uint8_t*)0x7fff001feda4 = 0xd7;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0x53;
    *(uint8_t*)0x7fff001feda1 = 0x50;
    *(uint64_t*)0x7fff001feda0 = v4878;

    // 0x18103d795: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0xa3;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0xbf;
    *(uint8_t*)0x7fff001fec34 = 0x29;
    *(uint8_t*)0x7fff001fec33 = 0xa7;
    *(uint8_t*)0x7fff001fec32 = 0xeb;
    *(uint8_t*)0x7fff001fec31 = 0x6b;
    *(uint64_t*)0x7fff001fec30 = v5370;

    // 0x18103d7bf: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5404;

    // 0x18103d7cd: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t388;

    // 0x18103d7d1: adc r10d, 0
    *(bytes<0>*)<sym> = t389;

    // 0x18103d7e2: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t390;
    *(uint8_t*)0x7fff001fec86 = t391;
    *(uint8_t*)0x7fff001fec85 = t392;
    *(uint8_t*)0x7fff001fec84 = t393;
    *(uint8_t*)0x7fff001fec83 = t394;
    *(uint8_t*)0x7fff001fec82 = t395;
    *(uint8_t*)0x7fff001fec81 = t396;
    *(uint64_t*)0x7fff001fec80 = v5461;

    // 0x18103d7ef: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t397;
    *(uint8_t*)0x7fff001fec6e = t398;
    *(uint8_t*)0x7fff001fec6d = t399;
    *(uint8_t*)0x7fff001fec6c = t400;
    *(uint8_t*)0x7fff001fec6b = t401;
    *(uint8_t*)0x7fff001fec6a = t402;
    *(uint8_t*)0x7fff001fec69 = t403;
    *(uint64_t*)0x7fff001fec68 = v5482;

    // 0x18103d818: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t404;

    // 0x18103d81c: and r8d, 0xfffffff
    *(bytes<0>*)<sym> = t405;

    // 0x18103d82c: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t406;

    // 0x18103d833: add r9d, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x18103d843: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v5531;

    // 0x18103d84b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t415;

    // 0x18103d869: movzx r8d, bl
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x18103d874: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t418;
    *(uint8_t*)0x7fff001fec96 = t419;
    *(uint8_t*)0x7fff001fec95 = t420;
    *(uint8_t*)0x7fff001fec94 = t421;
    *(uint8_t*)0x7fff001fec93 = t422;
    *(uint8_t*)0x7fff001fec92 = t423;
    *(uint8_t*)0x7fff001fec91 = t424;
    *(uint64_t*)0x7fff001fec90 = v5659;

    // 0x18103d87e: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t425;
    *(uint8_t*)0x7fff001fec8e = t426;
    *(uint8_t*)0x7fff001fec8d = t427;
    *(uint8_t*)0x7fff001fec8c = t428;
    *(uint8_t*)0x7fff001fec8b = t429;
    *(uint8_t*)0x7fff001fec8a = t430;
    *(uint8_t*)0x7fff001fec89 = t431;
    *(uint64_t*)0x7fff001fec88 = v5452;

    // 0x18103d888: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t432;
    *(uint8_t*)0x7fff001fec76 = t433;
    *(uint8_t*)0x7fff001fec75 = t434;
    *(uint8_t*)0x7fff001fec74 = t435;
    *(uint8_t*)0x7fff001fec73 = t436;
    *(uint8_t*)0x7fff001fec72 = t437;
    *(uint8_t*)0x7fff001fec71 = t438;
    *(uint64_t*)0x7fff001fec70 = v5690;

    // 0x18103d895: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t439;
    *(uint8_t*)0x7fff001fec7e = t440;
    *(uint8_t*)0x7fff001fec7d = t441;
    *(uint8_t*)0x7fff001fec7c = t442;
    *(uint8_t*)0x7fff001fec7b = t443;
    *(uint8_t*)0x7fff001fec7a = t444;
    *(uint8_t*)0x7fff001fec79 = t445;
    *(uint64_t*)0x7fff001fec78 = v5711;

    // 0x18103d8b7: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t446;
    *(uint8_t*)0x7fff001fee1e = t447;
    *(uint8_t*)0x7fff001fee1d = t448;
    *(uint8_t*)0x7fff001fee1c = t449;
    *(uint8_t*)0x7fff001fee1b = t450;
    *(uint8_t*)0x7fff001fee1a = t451;
    *(uint8_t*)0x7fff001fee19 = t452;
    *(uint64_t*)0x7fff001fee18 = v5772;

    // 0x18103d8c1: mov qword ptr [rbp - 0x1d8], rbx
    *(uint8_t*)0x7fff001fec5f = t453;
    *(uint8_t*)0x7fff001fec5e = t454;
    *(uint8_t*)0x7fff001fec5d = t455;
    *(uint8_t*)0x7fff001fec5c = t456;
    *(uint8_t*)0x7fff001fec5b = t457;
    *(uint8_t*)0x7fff001fec5a = t458;
    *(uint8_t*)0x7fff001fec59 = t459;
    *(uint64_t*)0x7fff001fec58 = v5793;

    // 0x18103d8e2: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = t460;
    *(uint8_t*)0x7fff001fec56 = t461;
    *(uint8_t*)0x7fff001fec55 = t462;
    *(uint8_t*)0x7fff001fec54 = t463;
    *(uint8_t*)0x7fff001fec53 = t464;
    *(uint8_t*)0x7fff001fec52 = t465;
    *(uint8_t*)0x7fff001fec51 = t466;
    *(uint64_t*)0x7fff001fec50 = v5854;

    // 0x18103d8ec: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t467;
    *(uint8_t*)0x7fff001fec66 = t468;
    *(uint8_t*)0x7fff001fec65 = t469;
    *(uint8_t*)0x7fff001fec64 = t470;
    *(uint8_t*)0x7fff001fec63 = t471;
    *(uint8_t*)0x7fff001fec62 = t472;
    *(uint8_t*)0x7fff001fec61 = t473;
    *(uint64_t*)0x7fff001fec60 = v5873;

    // 0x18103d928: mov ecx, edi
    *(bytes<0>*)<sym> = t474;

    // 0x18103d950: mov ecx, edi
    *(bytes<0>*)<sym> = t475;

    // 0x18103d986: mov ecx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x18103d995: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t477;
    *(uint8_t*)0x7fff001fec4e = t478;
    *(uint8_t*)0x7fff001fec4d = t479;
    *(uint8_t*)0x7fff001fec4c = t480;
    *(uint8_t*)0x7fff001fec4b = t481;
    *(uint8_t*)0x7fff001fec4a = t482;
    *(uint8_t*)0x7fff001fec49 = t483;
    *(uint64_t*)0x7fff001fec48 = v6079;

    // 0x18103d9b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x18103d9bf: mov r10d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x18103d9c2: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t486;
    *(uint32_t*)0x7fff001fed14 = t485;

    // 0x18103d9d5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t487;
    *(uint8_t*)0x7fff001fedee = t488;
    *(uint8_t*)0x7fff001feded = t489;
    *(uint8_t*)0x7fff001fedec = t490;
    *(uint8_t*)0x7fff001fedeb = t491;
    *(uint8_t*)0x7fff001fedea = t492;
    *(uint8_t*)0x7fff001fede9 = t493;
    *(uint64_t*)0x7fff001fede8 = v5391;

    // 0x18103d9ef: mov ecx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x18103da0a: cmp r14, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x18103da10: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t496;
    *(uint32_t*)0x7fff001fed18 = t497;

    // 0x18103da39: mov ecx, edi
    *(bytes<0>*)<sym> = t498;

    // 0x18103da48: and eax, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x18103da4e: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t500;
    *(uint8_t*)0x7fff001fed62 = t501;
    *(uint8_t*)0x7fff001fed61 = t502;
    *(uint32_t*)0x7fff001fed60 = v6306;

    // 0x18103da60: cmp r14, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x18103da66: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t504;

    // 0x18103da8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18103dabd: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18103dad6: and ecx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x18103dad8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t507;
    *(uint8_t*)0x7fff001fed06 = t508;
    *(uint8_t*)0x7fff001fed05 = t509;
    *(uint8_t*)0x7fff001fed04 = t510;
    *(uint8_t*)0x7fff001fed03 = t511;
    *(uint8_t*)0x7fff001fed02 = t512;
    *(uint8_t*)0x7fff001fed01 = t513;
    *(uint64_t*)0x7fff001fed00 = v6468;

    // 0x18103db00: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6511;

    // 0x18103db17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6860f3a2c0b1611;

    // 0x18103db1d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6552;

    // 0x18103db3f: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18103db5e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bce311ba76e4bce;

    // 0x18103db65: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18103db76: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v6407;

    // 0x18103db8e: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18103dbb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17362bc69f937f59;

    // 0x18103dbc1: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18103dbe5: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x18103dc14: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6853;

    // 0x18103dc55: mov ecx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x18103dc60: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t515;
    *(uint8_t*)0x7fff001fedde = t516;
    *(uint8_t*)0x7fff001feddd = t517;
    *(uint8_t*)0x7fff001feddc = t518;
    *(uint8_t*)0x7fff001feddb = t519;
    *(uint8_t*)0x7fff001fedda = t520;
    *(uint8_t*)0x7fff001fedd9 = t521;
    *(uint64_t*)0x7fff001fedd8 = v6943;

    // 0x18103dc8a: mov ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x18103dca5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xac;

    // 0x18103dcc3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7069;

    // 0x18103dce1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t523;
    *(uint8_t*)0x7fff001fecae = t524;
    *(uint8_t*)0x7fff001fecad = t525;
    *(uint8_t*)0x7fff001fecac = t526;
    *(uint8_t*)0x7fff001fecab = t527;
    *(uint8_t*)0x7fff001fecaa = t528;
    *(uint8_t*)0x7fff001feca9 = t529;
    *(uint64_t*)0x7fff001feca8 = v7104;

    // 0x18103dcec: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v7122;

    // 0x18103dd13: mov ecx, edi
    *(bytes<0>*)<sym> = t530;

    // 0x18103dd22: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1c;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x43;
    *(uint8_t*)0x7fff001fed8a = 0x12;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v7182;

    // 0x18103dd2d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t531;
    *(uint8_t*)0x7fff001fecce = t532;
    *(uint8_t*)0x7fff001feccd = t533;
    *(uint8_t*)0x7fff001feccc = t534;
    *(uint8_t*)0x7fff001feccb = t535;
    *(uint8_t*)0x7fff001fecca = t536;
    *(uint8_t*)0x7fff001fecc9 = t537;
    *(uint64_t*)0x7fff001fecc8 = v7195;

    // 0x18103dd42: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t538;
    *(uint8_t*)0x7fff001fecd6 = t539;
    *(uint8_t*)0x7fff001fecd5 = t540;
    *(uint8_t*)0x7fff001fecd4 = t541;
    *(uint8_t*)0x7fff001fecd3 = t542;
    *(uint8_t*)0x7fff001fecd2 = t543;
    *(uint8_t*)0x7fff001fecd1 = t544;
    *(uint64_t*)0x7fff001fecd0 = v7210;

    // 0x18103dd50: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7223;

    // 0x18103dd5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7236;

    // 0x18103dd73: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7251;

    // 0x18103dd81: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v7264;

    // 0x18103dd90: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fece7 = t545;
    *(uint8_t*)0x7fff001fece6 = t546;
    *(uint8_t*)0x7fff001fece5 = t547;
    *(uint8_t*)0x7fff001fece4 = t548;
    *(uint8_t*)0x7fff001fece3 = t549;
    *(uint8_t*)0x7fff001fece2 = t550;
    *(uint8_t*)0x7fff001fece1 = t551;
    *(uint64_t*)0x7fff001fece0 = v7249;

    // 0x18103ddab: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t552;
    *(uint8_t*)0x7fff001fecb6 = t553;
    *(uint8_t*)0x7fff001fecb5 = t554;
    *(uint8_t*)0x7fff001fecb4 = t555;
    *(uint8_t*)0x7fff001fecb3 = t556;
    *(uint8_t*)0x7fff001fecb2 = t557;
    *(uint8_t*)0x7fff001fecb1 = t558;
    *(uint64_t*)0x7fff001fecb0 = v7312;

    // 0x18103ddb5: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t559;
    *(uint8_t*)0x7fff001fee2e = t559;

    // 0x18103dddb: mov ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x18103dde7: mov r10d, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x18103de02: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t562;
    *(uint8_t*)0x7fff001fecbe = t563;
    *(uint8_t*)0x7fff001fecbd = t564;
    *(uint8_t*)0x7fff001fecbc = t565;
    *(uint8_t*)0x7fff001fecbb = t566;
    *(uint8_t*)0x7fff001fecba = t567;
    *(uint8_t*)0x7fff001fecb9 = t568;
    *(uint64_t*)0x7fff001fecb8 = v7425;

    // 0x18103de0c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t569;

    // 0x18103de35: mov ecx, esi
    *(bytes<0>*)<sym> = t570;

    // 0x18103de4c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7499;

    // 0x18103de6e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t571;
    *(uint8_t*)0x7fff001fed4e = t572;
    *(uint8_t*)0x7fff001fed4d = t573;
    *(uint8_t*)0x7fff001fed4c = t574;
    *(uint8_t*)0x7fff001fed4b = t575;
    *(uint8_t*)0x7fff001fed4a = t576;
    *(uint8_t*)0x7fff001fed49 = t577;
    *(uint64_t*)0x7fff001fed48 = v7535;

    // 0x18103de7f: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7086;

    // 0x18103df1b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7714;

    // 0x18103df48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7767;

    // 0x18103df62: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa173ca9cbc3a15eb;

    // 0x18103df68: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18103dfb3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc8ca0d833a0daf5a;

    // 0x18103dfbb: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18103dffb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9a69d76564e3219b;

    // 0x18103e006: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18103e049: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x4b;
    *(uint8_t*)0x7fff001fed46 = 0xf0;
    *(uint8_t*)0x7fff001fed45 = 0x5d;
    *(uint8_t*)0x7fff001fed44 = 0x5a;
    *(uint8_t*)0x7fff001fed43 = 0x97;
    *(uint8_t*)0x7fff001fed42 = 0xbf;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint64_t*)0x7fff001fed40 = v8072;

    // 0x18103e08f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t578;
    *(uint8_t*)0x7fff001fedde = t579;
    *(uint8_t*)0x7fff001feddd = t580;
    *(uint8_t*)0x7fff001feddc = t581;
    *(uint8_t*)0x7fff001feddb = t582;
    *(uint8_t*)0x7fff001fedda = t583;
    *(uint8_t*)0x7fff001fedd9 = t584;
    *(uint64_t*)0x7fff001fedd8 = v8164;

    // 0x18103e0ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8205;

    // 0x18103e0af: and ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t585;

    // 0x18103e0b2: and ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t586;

    // 0x18103e0ce: and ecx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x18103e0da: and edx, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x18103e0ed: and edx, 1
    *(bytes<0>*)<sym> = t589;

    // 0x18103e0fa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t590;
    *(uint8_t*)0x7fff001fed36 = t591;
    *(uint8_t*)0x7fff001fed35 = t592;
    *(uint8_t*)0x7fff001fed34 = t593;
    *(uint8_t*)0x7fff001fed33 = t594;
    *(uint8_t*)0x7fff001fed32 = t595;
    *(uint8_t*)0x7fff001fed31 = t596;
    *(uint64_t*)0x7fff001fed30 = v8312;

    // 0x18103e208: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t597;
    *(uint8_t*)0x7fff001fed3e = t598;
    *(uint8_t*)0x7fff001fed3d = t599;
    *(uint8_t*)0x7fff001fed3c = t600;
    *(uint8_t*)0x7fff001fed3b = t601;
    *(uint8_t*)0x7fff001fed3a = t602;
    *(uint8_t*)0x7fff001fed39 = t603;
    *(uint64_t*)0x7fff001fed38 = v8641;

    // 0x18103e224: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8671;

    // 0x18103e239: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8015;

    // 0x18103e243: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8714;

    // 0x18103e25c: movzx eax, al
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x18103e269: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t606;
    *(uint8_t*)0x7fff001fed2e = t607;
    *(uint8_t*)0x7fff001fed2d = t608;
    *(uint8_t*)0x7fff001fed2c = t609;
    *(uint8_t*)0x7fff001fed2b = t610;
    *(uint8_t*)0x7fff001fed2a = t611;
    *(uint8_t*)0x7fff001fed29 = t612;
    *(uint64_t*)0x7fff001fed28 = v8772;

    // 0x18103e288: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8807;

    // 0x18103e2b9: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t504;

    // 0x18103e2c2: movzx r9d, al
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x18103e2c6: and r9d, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t615;

    // 0x18103e2cd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v8909;

    // 0x18103e34f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9059;

    // 0x18103e364: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t569;

    // 0x18103e3c9: mov dword ptr [r9 + rdi], eax
    *(uint32_t*)0x7fff001fece0 = 0x1a;

    // 0x18103e3cd: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9179;

    // 0x18103e427: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x2f;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v9344;

    // 0x18103e431: movsd xmm0, qword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t623;

    // 0x18103e43f: movsd xmm1, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t624;

    // 0x18103e447: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9319;

    // 0x18103e459: movlhps xmm1, xmm0
    *(bytes<0>*)<sym> = t625;

    // 0x18103e46d: movups xmmword ptr [rax + rdx], xmm1
    *(uint8_t*)0x7fff001ff0af = t467;
    *(uint8_t*)0x7fff001ff0ae = t468;
    *(uint8_t*)0x7fff001ff0ad = t469;
    *(uint8_t*)0x7fff001ff0ac = t470;
    *(uint8_t*)0x7fff001ff0ab = t471;
    *(uint8_t*)0x7fff001ff0aa = t472;
    *(uint8_t*)0x7fff001ff0a9 = t473;
    *(uint8_t*)0x7fff001ff0a8 = t626;
    *(uint8_t*)0x7fff001ff0a7 = t460;
    *(uint8_t*)0x7fff001ff0a6 = t461;
    *(uint8_t*)0x7fff001ff0a5 = t462;
    *(uint8_t*)0x7fff001ff0a4 = t463;
    *(uint8_t*)0x7fff001ff0a3 = t464;
    *(uint8_t*)0x7fff001ff0a2 = t465;
    *(uint8_t*)0x7fff001ff0a1 = t466;
    *(uint128_t*)0x7fff001ff0a0 = v9432;

    // 0x18103e4b1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9521;

    // 0x18103e4d3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t627;
    *(uint8_t*)0x7fff001fee46 = t628;
    *(uint8_t*)0x7fff001fee45 = t629;
    *(uint8_t*)0x7fff001fee44 = t630;
    *(uint8_t*)0x7fff001fee43 = t631;
    *(uint8_t*)0x7fff001fee42 = t632;
    *(uint8_t*)0x7fff001fee41 = t633;
    *(uint64_t*)0x7fff001fee40 = v9564;

    // 0x18103e4de: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v9579;

    // 0x18103e4f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t641;
    *(uint8_t*)0x7fff001fedae = t642;
    *(uint8_t*)0x7fff001fedad = t643;
    *(uint8_t*)0x7fff001fedac = t644;
    *(uint8_t*)0x7fff001fedab = t645;
    *(uint8_t*)0x7fff001fedaa = t646;
    *(uint8_t*)0x7fff001feda9 = t647;
    *(uint64_t*)0x7fff001feda8 = v9602;

    // 0x18103e508: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v9629;

    // 0x18103e521: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t655;
    *(uint8_t*)0x7fff001feebe = t656;
    *(uint8_t*)0x7fff001feebd = t657;
    *(uint8_t*)0x7fff001feebc = t658;
    *(uint8_t*)0x7fff001feebb = t659;
    *(uint8_t*)0x7fff001feeba = t660;
    *(uint8_t*)0x7fff001feeb9 = t661;
    *(uint64_t*)0x7fff001feeb8 = v9664;

    // 0x18103e532: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t662;
    *(uint8_t*)0x7fff001fed86 = t663;
    *(uint8_t*)0x7fff001fed85 = t664;
    *(uint8_t*)0x7fff001fed84 = t665;
    *(uint8_t*)0x7fff001fed83 = t666;
    *(uint8_t*)0x7fff001fed82 = t667;
    *(uint8_t*)0x7fff001fed81 = t668;
    *(uint64_t*)0x7fff001fed80 = v9695;

    // 0x18103e547: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t669;
    *(uint8_t*)0x7fff001feec6 = t670;
    *(uint8_t*)0x7fff001feec5 = t671;
    *(uint8_t*)0x7fff001feec4 = t672;
    *(uint8_t*)0x7fff001feec3 = t673;
    *(uint8_t*)0x7fff001feec2 = t674;
    *(uint8_t*)0x7fff001feec1 = t675;
    *(uint64_t*)0x7fff001feec0 = v9724;

    // 0x18103e563: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t676;
    *(uint8_t*)0x7fff001fee1e = t677;
    *(uint8_t*)0x7fff001fee1d = t678;
    *(uint8_t*)0x7fff001fee1c = t679;
    *(uint8_t*)0x7fff001fee1b = t680;
    *(uint8_t*)0x7fff001fee1a = t681;
    *(uint8_t*)0x7fff001fee19 = t682;
    *(uint64_t*)0x7fff001fee18 = v9757;

    // 0x18103e56e: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t683;
    *(uint8_t*)0x7fff001feefe = t684;
    *(uint8_t*)0x7fff001feefd = t685;
    *(uint8_t*)0x7fff001feefc = t686;
    *(uint8_t*)0x7fff001feefb = t687;
    *(uint8_t*)0x7fff001feefa = t688;
    *(uint8_t*)0x7fff001feef9 = t689;
    *(uint64_t*)0x7fff001feef8 = v9776;

    // 0x18103e59b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t690;
    *(uint8_t*)0x7fff001fef36 = t691;
    *(uint8_t*)0x7fff001fef35 = t692;
    *(uint8_t*)0x7fff001fef34 = t693;
    *(uint8_t*)0x7fff001fef33 = t694;
    *(uint8_t*)0x7fff001fef32 = t695;
    *(uint8_t*)0x7fff001fef31 = t696;
    *(uint64_t*)0x7fff001fef30 = v8866;

    // 0x18103e5c5: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = t697;
    *(uint8_t*)0x7fff001fef8e = t698;
    *(uint8_t*)0x7fff001fef8d = t699;
    *(uint8_t*)0x7fff001fef8c = t700;
    *(uint8_t*)0x7fff001fef8b = t701;
    *(uint8_t*)0x7fff001fef8a = t702;
    *(uint8_t*)0x7fff001fef89 = t703;
    *(uint64_t*)0x7fff001fef88 = v9424;

    // 0x18103e5f1: mov qword ptr [r12 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = t704;
    *(uint8_t*)0x7fff001fef86 = t705;
    *(uint8_t*)0x7fff001fef85 = t706;
    *(uint8_t*)0x7fff001fef84 = t707;
    *(uint8_t*)0x7fff001fef83 = t708;
    *(uint8_t*)0x7fff001fef82 = t709;
    *(uint8_t*)0x7fff001fef81 = t710;
    *(uint64_t*)0x7fff001fef80 = v9416;

    // 0x18103e604: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10014;

    // 0x18103e61e: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t711;
    *(uint8_t*)0x7fff001fefce = t712;
    *(uint8_t*)0x7fff001fefcd = t713;
    *(uint8_t*)0x7fff001fefcc = t714;
    *(uint8_t*)0x7fff001fefcb = t715;
    *(uint8_t*)0x7fff001fefca = t716;
    *(uint8_t*)0x7fff001fefc9 = t717;
    *(uint64_t*)0x7fff001fefc8 = v10067;

    // 0x18103e626: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t718;
    *(uint8_t*)0x7fff001fefc6 = t719;
    *(uint8_t*)0x7fff001fefc5 = t720;
    *(uint8_t*)0x7fff001fefc4 = t721;
    *(uint8_t*)0x7fff001fefc3 = t722;
    *(uint8_t*)0x7fff001fefc2 = t723;
    *(uint8_t*)0x7fff001fefc1 = t724;
    *(uint64_t*)0x7fff001fefc0 = v10059;

    // 0x18103e696: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t725;
    *(uint8_t*)0x7fff001fefde = t726;
    *(uint8_t*)0x7fff001fefdd = t727;
    *(uint8_t*)0x7fff001fefdc = t728;
    *(uint8_t*)0x7fff001fefdb = t729;
    *(uint8_t*)0x7fff001fefda = t730;
    *(uint8_t*)0x7fff001fefd9 = t731;
    *(uint64_t*)0x7fff001fefd8 = v10187;

    // 0x1803f9df8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9dfd;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t732;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t733;

    // 0x1803f9e05: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9e0a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t734;
    *(uint8_t*)0x7fff001feff6 = t735;
    *(uint8_t*)0x7fff001feff5 = t736;
    *(uint8_t*)0x7fff001feff4 = t737;
    *(uint8_t*)0x7fff001feff3 = t738;
    *(uint8_t*)0x7fff001feff2 = t739;
    *(uint8_t*)0x7fff001feff1 = t740;
    *(uint64_t*)0x7fff001feff0 = v10436;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t741;
    *(uint8_t*)0x7fff001fefee = t742;
    *(uint8_t*)0x7fff001fefed = t743;
    *(uint8_t*)0x7fff001fefec = t744;
    *(uint8_t*)0x7fff001fefeb = t745;
    *(uint8_t*)0x7fff001fefea = t746;
    *(uint8_t*)0x7fff001fefe9 = t747;
    *(uint64_t*)0x7fff001fefe8 = v10440;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10450;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t748;
    *(uint8_t*)0x7fff001fefde = t749;
    *(uint8_t*)0x7fff001fefdd = t750;
    *(uint8_t*)0x7fff001fefdc = t751;
    *(uint8_t*)0x7fff001fefdb = t752;
    *(uint8_t*)0x7fff001fefda = t753;
    *(uint8_t*)0x7fff001fefd9 = t754;
    *(uint64_t*)0x7fff001fefd8 = v10456;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t755;
    *(uint8_t*)0x7fff001fefd6 = t756;
    *(uint8_t*)0x7fff001fefd5 = t757;
    *(uint8_t*)0x7fff001fefd4 = t758;
    *(uint8_t*)0x7fff001fefd3 = t759;
    *(uint8_t*)0x7fff001fefd2 = t760;
    *(uint8_t*)0x7fff001fefd1 = t761;
    *(uint64_t*)0x7fff001fefd0 = v10414;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t762;
    *(uint8_t*)0x7fff001fefce = t763;
    *(uint8_t*)0x7fff001fefcd = t764;
    *(uint8_t*)0x7fff001fefcc = t765;
    *(uint8_t*)0x7fff001fefcb = t766;
    *(uint8_t*)0x7fff001fefca = t767;
    *(uint8_t*)0x7fff001fefc9 = t768;
    *(uint64_t*)0x7fff001fefc8 = v10448;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;
```
