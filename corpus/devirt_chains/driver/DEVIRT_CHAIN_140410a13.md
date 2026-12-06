# Devirtualized pseudocode — chain driver_140410a13

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410a13` |
| seed | `0xa8f9aff1e209b0aa` |
| insns_emulated | `4000` |
| expected_insns | `1349` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1297 |
| raw mem_writes | 6626 |
| stmts after lifting | 2899 |
| constant-only writes before fold | 1576 |
| constant-only writes after fold  | 1576 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 983 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a04
```

## CSE common sub-expressions

```
    t1 = (v3542 - v3148)
    t2 = (v3555 + v3535)
    t3 = (v3571 + v3563)
    t4 = (v3581 + v3148)
    t5 = (v3713 - v3715)
    t6 = (v3717 + v3706)
    t7 = (v3733 + v3725)
    t8 = (v3743 + v3715)
    t9 = (v3864 - v3866)
   t10 = (v3876 + v3866)
   t11 = (v4030 - v4032)
   t12 = (v4034 + v4023)
   t13 = (v4050 + v4042)
   t14 = (v4060 + v4032)
   t15 = (v6109 ^ v6105)
   t16 = (v6111 * v6105)
   t17 = (v6122 >> 0x3c)
   t18 = (v6131 >> 0x20)
   t19 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t20 = (v6149 ^ v6147)
   t21 = (v6151 * v6147)
   t22 = (v6162 >> 0x3c)
   t23 = (v6171 >> 0x20)
   t24 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
   t25 = (v6140 ^ v6118)
   t26 = (v6187 * v6105)
   t27 = (v6180 ^ v6158)
   t28 = (v6198 * v6147)
   t29 = (v6211 ^ v6209)
   t30 = (v6213 * v6209)
   t31 = (v6224 >> 0x3c)
   t32 = (v6233 >> 0x20)
   t33 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
   t34 = (v6242 ^ v6220)
   t35 = (v6249 * v6209)
   t36 = (v6256 ^ v6205)
   t37 = (v6269 ^ v6267)
   t38 = (v6271 * v6267)
   t39 = (v6282 >> 0x3c)
   t40 = (v6291 >> 0x20)
   t41 = (v6293 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
   t42 = (v6307 ^ v6260)
   t43 = (v6300 ^ v6278)
   t44 = (v6316 * v6267)
   t45 = (v6323 ^ v6205)
   t46 = (v6334 ^ v6327)
   t47 = (v6194 ^ v6205)
   t48 = (v6361 + v6343)
   t49 = (v6336 | v6309)
   t50 = concat(0x0, ((v6383 == 1) ? 0x1 : 0x0))
   t51 = (v6389 ^ v6387)
   t52 = (v6391 * v6387)
   t53 = (v6402 >> 0x3c)
   t54 = (v6411 >> 0x20)
   t55 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
   t56 = (v6420 ^ v6398)
   t57 = (v6427 * v6387)
   t58 = (v6434 ^ v6205)
   t59 = concat(0x0, ((v6460 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6529)
   t61 = (v6363 * v6530)
   t62 = (v6806 - v6767)
   t63 = (v6816 + v6767)
   t64 = (v6937 - v6929)
   t65 = (v6947 + v6939)
   t66 = (v7169 - v6961)
   t67 = (v7360 - v6961)
   t68 = (v7367 - v7192)
   t69 = (v7383 + v7375)
   t70 = (v7397 ^ v7393)
   t71 = (v7399 * v7393)
   t72 = (v7410 >> 0x3c)
   t73 = (v7419 >> 0x20)
   t74 = (v7421 >> (zext<64>(extract<7:0>(v7412)) & 0x3f))
   t75 = (v7437 ^ v7435)
   t76 = (v7439 * v7435)
   t77 = (v7450 >> 0x3c)
   t78 = (v7459 >> 0x20)
   t79 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
   t80 = (v7428 ^ v7406)
   t81 = (v7475 * v7393)
   t82 = (v7468 ^ v7446)
   t83 = (v7486 * v7435)
   t84 = (v7482 ^ v7493)
   t85 = (v7504 ^ v7497)
   t86 = (v7515 ^ v7513)
   t87 = (v7517 * v7513)
   t88 = (v7528 >> 0x3c)
   t89 = (v7537 >> 0x20)
   t90 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
   t91 = (v7546 ^ v7524)
   t92 = (v7553 * v7513)
   t93 = (v7560 ^ v7493)
   t94 = (v7571 ^ v7564)
   t95 = (v7595 + v6961)
   t96 = (v7605 - v7597)
   t97 = (v7573 | v7506)
   t98 = concat(0x0, ((v7637 == 1) ? 0x1 : 0x0))
   t99 = (v7643 ^ v7641)
  t100 = (v7645 * v7641)
  t101 = (v7656 >> 0x3c)
  t102 = (v7665 >> 0x20)
  t103 = (v7667 >> (zext<64>(extract<7:0>(v7658)) & 0x3f))
  t104 = concat(0x0, (((v7637 == 1) ? 0x1 : 0x0) & 0x1))
  t105 = (v7674 ^ v7652)
  t106 = (v7709 * v7641)
  t107 = (v7716 ^ v7493)
  t108 = concat(0x0, ((v7735 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7742)
  t110 = zext<?>(v7745)
  t111 = (v7757 ^ v7755)
  t112 = (v7759 * v7755)
  t113 = (v7770 >> 0x3c)
  t114 = (v7779 >> 0x20)
  t115 = (v7781 >> (zext<64>(extract<7:0>(v7772)) & 0x3f))
  t116 = (v7788 ^ v7766)
  t117 = (v7795 * v7755)
  t118 = (v7802 ^ v7493)
  t119 = (v7806 - v6961)
  t120 = (v7813 - v7192)
  t121 = (v7829 - v7628)
  t122 = (v7845 + v7837)
  t123 = (v7597 + v2816)
  t124 = (v7855 + v7628)
  t125 = (v7871 + v7863)
  t126 = (v7847 * v7753)
  t127 = (v7873 + v7881)
  t128 = (v7944 | v7753)
  t129 = (v7960 - v7962)
  t130 = (v7964 * v7958)
  t131 = (v7972 + v7962)
  t132 = (v7997 - v7999)
  t133 = (v8056 + v7999)
  t134 = (v7753 | v7924)
  t135 = -(v8060)
  t136 = (v8105 * v8068)
  t137 = (v8113 + v8060)
  t138 = (v8193 + v8191)
  t139 = (v8214 + v8193)
  t140 = (v8216 - v8197)
  t141 = (v8224 * v8068)
  t142 = (v8197 + v8163)
  t143 = (v8236 + v8232)
  t144 = (v8263 - v8191)
  t145 = (v8265 * v7976)
  t146 = (v8273 + v8191)
  t147 = (v8323 * v6530)
  t148 = (v8319 - v8331)
  t149 = (v8343 + v8335)
  t150 = (v8331 + v8355)
  t151 = (v8367 + v8359)
  t152 = (v8345 * v7976)
  t153 = (v8369 + v8390)
  t154 = zext<?>(v8455)
  t155 = zext<?>(v8463)
  t156 = (v8478 - v8476)
  t157 = (v8480 * v8377)
  t158 = (v8488 + v8476)
  t159 = (v8476 + v8445)
  t160 = zext<?>(v8545)
  t161 = (v8562 >> 0x1e)
  t162 = zext<?>(v8591)
  t163 = zext<?>(v8594)
  t164 = concat(0x0, (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v8636)
  t167 = zext<?>(v8647)
  t168 = zext<?>(v8655)
  t169 = zext<?>(v8664)
  t170 = zext<?>(v8673)
  t171 = (v8665 << 0x1e)
  t172 = (v8564 >> 0x3c)
  t173 = concat(0x0, extract<7:0>(v8695))
  t174 = concat(extract<63:8>(v8068), (((~(v8731) & ~(v8735)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v8762)
  t176 = concat(extract<63:8>(v8763), ((v8776 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0) & ((v8776 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0) & ((v8776 == 1) ? 0x1 : 0x0)) | (((~(v8731) & ~(v8735)) == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v8880), (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v8895)
  t181 = zext<?>(v8904)
  t182 = concat(extract<63:8>(v8905), ((v8918 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, v8710)
  t184 = concat(0x0, (v8710 + (((((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0) & ((v8776 == 1) ? 0x1 : 0x0)) | (((~(v8731) & ~(v8735)) == 1) ? 0x1 : 0x0))))
  t185 = concat(0x0, ((((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8695)))
  t188 = concat(0x0, ((v8710 + (((((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0) & ((v8776 == 1) ? 0x1 : 0x0)) | (((~(v8731) & ~(v8735)) == 1) ? 0x1 : 0x0))) - ((((((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8695))))
  t189 = (v8688 & v8968)
  t190 = (v8445 - v8977)
  t191 = (v8979 + v8970)
  t192 = zext<?>(v8996)
  t193 = (v8997 << 0x3c)
  t194 = (v8987 + v8999)
  t195 = (v9018 + v8977)
  t196 = (v9036 + v9034)
  t197 = (v9006 * v9046)
  t198 = (v9038 + v9048)
  t199 = (v9137 + v6343)
  t200 = (v9139 * v9147)
  t201 = (v9153 - v9149)
  t202 = (v9163 + v9155)
  t203 = (v9089 * v9147)
  t204 = (v9129 * v9147)
  t205 = (v9198 * v9147)
  t206 = (v9147 * v9204)
  t207 = (v9210 + v9200)
  t208 = (v9200 - v9222)
  t209 = (v9204 + v9226)
  t210 = (v9255 - v9173)
  t211 = (v9267 + v9259)
  t212 = (v9277 + v9269)
  t213 = (v9269 + v4777)
  t214 = (v9173 + v9307)
  t215 = (v9289 - v9319)
  t216 = (v9297 - v9319)
  t217 = (v9311 + v9319)
  t218 = (v9331 - v9349)
  t219 = (v9339 + v9349)
  t220 = (v9369 + v9361)
  t221 = (v9353 * v9046)
  t222 = (v9371 + v9381)
  t223 = (v9406 + v9408)
  t224 = (v9422 - v9418)
  t225 = (v9424 * v9379)
  t226 = (v9418 + v8163)
  t227 = (v9436 + v9432)
  t228 = (v9465 - v9463)
  t229 = (v9475 + v9467)
  t230 = (v9489 - v9463)
  t231 = (v9491 - v9485)
  t232 = (v9507 + v9485)
  t233 = (v9463 + v9513)
  t234 = -(v9513)
  t235 = (v9529 * v9379)
  t236 = (v9537 + v9521)
  t237 = (v9570 + v3122)
  t238 = (v9574 - v9177)
  t239 = (v9592 + v9590)
  t240 = (v9594 * v7976)
  t241 = (v9177 + v9564)
  t242 = (v9614 + v9606)
  t243 = (v9616 + v9602)
  t244 = (v9408 + v3150)
  t245 = (v9655 - v9651)
  t246 = (v9657 * v9379)
  t247 = (v9651 + v8163)
  t248 = (v9669 + v9665)
  t249 = (v9149 + v2816)
  t250 = (v9704 + v9696)
  t251 = (v9743 + v9735)
  t252 = (v9735 - v9753)
  t253 = (v9765 + v9757)
  t254 = (v9757 - v9775)
  t255 = (v9787 + v9779)
  t256 = (v9789 * v7753)
  t257 = (v9206 + v3057)
  t258 = (v9801 + v9222)
  t259 = (v9817 + v9753)
  t260 = (v9825 + v9775)
  t261 = (v9833 + v9797)
  t262 = (v9849 + v9841)
  t263 = (v9851 + v7896)
  t264 = (v10033 * v10031)
  t265 = (v10039 >> 0x20)
  t266 = (v10048 >> 0x3c)
  t267 = (v10041 >> (zext<64>(extract<7:0>(v10050)) & 0x3f))
  t268 = (v10057 ^ v10035)
  t269 = (v10066 * v10031)
  t270 = (v10073 ^ v10027)
  t271 = (v10029 << 0x30)
  t272 = (v10084 | v9923)
  t273 = (v10098 * v10077)
  t274 = -(v10100)
  t275 = (v10116 * v10077)
  t276 = (v10122 ^ v10027)
  t277 = (v10124 ^ v10118)
  t278 = (v10138 * v10077)
  t279 = (v10144 - v10140)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2972)
  t365 = extract<55:48>(v2972)
  t366 = extract<47:40>(v2972)
  t367 = extract<39:32>(v2972)
  t368 = extract<31:24>(v2972)
  t369 = extract<23:16>(v2972)
  t370 = extract<15:8>(v2972)
  t371 = extract<63:56>(v3005)
  t372 = extract<55:48>(v3005)
  t373 = extract<47:40>(v3005)
  t374 = extract<39:32>(v3005)
  t375 = extract<31:24>(v3005)
  t376 = extract<23:16>(v3005)
  t377 = extract<15:8>(v3005)
  t378 = extract<63:56>(v3031)
  t379 = extract<55:48>(v3031)
  t380 = extract<47:40>(v3031)
  t381 = extract<39:32>(v3031)
  t382 = extract<31:24>(v3031)
  t383 = extract<23:16>(v3031)
  t384 = extract<15:8>(v3031)
  t385 = extract<63:56>(v3044)
  t386 = extract<55:48>(v3044)
  t387 = extract<47:40>(v3044)
  t388 = extract<39:32>(v3044)
  t389 = extract<31:24>(v3044)
  t390 = extract<23:16>(v3044)
  t391 = extract<15:8>(v3044)
  t392 = extract<63:56>(v3070)
  t393 = extract<55:48>(v3070)
  t394 = extract<47:40>(v3070)
  t395 = extract<39:32>(v3070)
  t396 = extract<31:24>(v3070)
  t397 = extract<23:16>(v3070)
  t398 = extract<15:8>(v3070)
  t399 = extract<63:56>(v3096)
  t400 = extract<55:48>(v3096)
  t401 = extract<47:40>(v3096)
  t402 = extract<39:32>(v3096)
  t403 = extract<31:24>(v3096)
  t404 = extract<23:16>(v3096)
  t405 = extract<15:8>(v3096)
  t406 = extract<63:56>(v3109)
  t407 = extract<55:48>(v3109)
  t408 = extract<47:40>(v3109)
  t409 = extract<39:32>(v3109)
  t410 = extract<31:24>(v3109)
  t411 = extract<23:16>(v3109)
  t412 = extract<15:8>(v3109)
  t413 = extract<63:56>(v3122)
  t414 = extract<55:48>(v3122)
  t415 = extract<47:40>(v3122)
  t416 = extract<39:32>(v3122)
  t417 = extract<31:24>(v3122)
  t418 = extract<23:16>(v3122)
  t419 = extract<15:8>(v3122)
  t420 = extract<63:56>(v3135)
  t421 = extract<55:48>(v3135)
  t422 = extract<47:40>(v3135)
  t423 = extract<39:32>(v3135)
  t424 = extract<31:24>(v3135)
  t425 = extract<23:16>(v3135)
  t426 = extract<15:8>(v3135)
  t427 = extract<63:56>(v3150)
  t428 = extract<55:48>(v3150)
  t429 = extract<47:40>(v3150)
  t430 = extract<39:32>(v3150)
  t431 = extract<31:24>(v3150)
  t432 = extract<23:16>(v3150)
  t433 = extract<15:8>(v3150)
  t434 = extract<63:56>(v3148)
  t435 = extract<55:48>(v3148)
  t436 = extract<47:40>(v3148)
  t437 = extract<39:32>(v3148)
  t438 = extract<31:24>(v3148)
  t439 = extract<23:16>(v3148)
  t440 = extract<15:8>(v3148)
  t441 = extract<63:56>(v3585)
  t442 = extract<55:48>(v3585)
  t443 = extract<47:40>(v3585)
  t444 = extract<39:32>(v3585)
  t445 = extract<31:24>(v3585)
  t446 = extract<23:16>(v3585)
  t447 = extract<15:8>(v3585)
  t448 = extract<63:56>(v3747)
  t449 = extract<55:48>(v3747)
  t450 = extract<47:40>(v3747)
  t451 = extract<39:32>(v3747)
  t452 = extract<31:24>(v3747)
  t453 = extract<23:16>(v3747)
  t454 = extract<15:8>(v3747)
  t455 = extract<63:56>(v3880)
  t456 = extract<55:48>(v3880)
  t457 = extract<47:40>(v3880)
  t458 = extract<39:32>(v3880)
  t459 = extract<31:24>(v3880)
  t460 = extract<23:16>(v3880)
  t461 = extract<15:8>(v3880)
  t462 = extract<63:56>(v4064)
  t463 = extract<55:48>(v4064)
  t464 = extract<47:40>(v4064)
  t465 = extract<39:32>(v4064)
  t466 = extract<31:24>(v4064)
  t467 = extract<23:16>(v4064)
  t468 = extract<15:8>(v4064)
  t469 = extract<63:56>(v6343)
  t470 = extract<55:48>(v6343)
  t471 = extract<47:40>(v6343)
  t472 = extract<39:32>(v6343)
  t473 = extract<31:24>(v6343)
  t474 = extract<23:16>(v6343)
  t475 = extract<15:8>(v6343)
  t476 = (v6438 - v6445)
  t477 = (extract<31:0>(v6464) & extract<31:0>(v6385))
  t478 = extract<63:56>(v6530)
  t479 = extract<55:48>(v6530)
  t480 = extract<47:40>(v6530)
  t481 = extract<39:32>(v6530)
  t482 = extract<31:24>(v6529)
  t483 = extract<23:16>(v6529)
  t484 = extract<15:8>(v6529)
  t485 = (v7720 - v7727)
  t486 = (((v7637 == 1) ? 0x1 : 0x0) & 0x1)
  t487 = zext<?>(v7741)
  t488 = (extract<31:0>(v7739) & v7742)
  t489 = extract<63:56>(v7753)
  t490 = extract<55:48>(v7753)
  t491 = extract<47:40>(v7753)
  t492 = extract<39:32>(v7753)
  t493 = extract<31:24>(v7745)
  t494 = extract<23:16>(v7745)
  t495 = extract<15:8>(v7745)
  t496 = extract<63:56>(v7896)
  t497 = extract<55:48>(v7896)
  t498 = extract<47:40>(v7896)
  t499 = extract<39:32>(v7896)
  t500 = extract<31:24>(v7896)
  t501 = extract<23:16>(v7896)
  t502 = extract<15:8>(v7896)
  t503 = extract<63:56>(v7978)
  t504 = extract<55:48>(v7978)
  t505 = extract<47:40>(v7978)
  t506 = extract<39:32>(v7978)
  t507 = extract<31:24>(v7978)
  t508 = extract<23:16>(v7978)
  t509 = extract<15:8>(v7978)
  t510 = extract<63:56>(v8068)
  t511 = extract<55:48>(v8068)
  t512 = extract<47:40>(v8068)
  t513 = extract<39:32>(v8068)
  t514 = extract<31:24>(v8068)
  t515 = extract<23:16>(v8068)
  t516 = extract<15:8>(v8068)
  t517 = extract<63:56>(v8244)
  t518 = extract<55:48>(v8244)
  t519 = extract<47:40>(v8244)
  t520 = extract<39:32>(v8244)
  t521 = extract<31:24>(v8244)
  t522 = extract<23:16>(v8244)
  t523 = extract<15:8>(v8244)
  t524 = extract<63:56>(v8277)
  t525 = extract<55:48>(v8277)
  t526 = extract<47:40>(v8277)
  t527 = extract<39:32>(v8277)
  t528 = extract<31:24>(v8277)
  t529 = extract<23:16>(v8277)
  t530 = extract<15:8>(v8277)
  t531 = extract<63:56>(v7976)
  t532 = extract<55:48>(v7976)
  t533 = extract<47:40>(v7976)
  t534 = extract<39:32>(v7976)
  t535 = extract<31:24>(v7976)
  t536 = extract<23:16>(v7976)
  t537 = extract<15:8>(v7976)
  t538 = extract<63:56>(v8394)
  t539 = extract<55:48>(v8394)
  t540 = extract<47:40>(v8394)
  t541 = extract<39:32>(v8394)
  t542 = extract<31:24>(v8394)
  t543 = extract<23:16>(v8394)
  t544 = extract<15:8>(v8394)
  t545 = extract<31:0>(v7395)
  t546 = extract<63:56>(v8492)
  t547 = extract<55:48>(v8492)
  t548 = extract<47:40>(v8492)
  t549 = extract<39:32>(v8492)
  t550 = extract<31:24>(v8492)
  t551 = extract<23:16>(v8492)
  t552 = extract<15:8>(v8492)
  t553 = extract<63:56>(v8519)
  t554 = extract<55:48>(v8519)
  t555 = extract<47:40>(v8519)
  t556 = extract<39:32>(v8519)
  t557 = extract<31:24>(v8519)
  t558 = extract<23:16>(v8519)
  t559 = extract<15:8>(v8519)
  t560 = (v8463 & 0x3fffffff)
  t561 = extract<31:0>(v8566)
  t562 = -(v8545)
  t563 = (v8591 + extract<31:0>(v8617))
  t564 = (v8636 & 0x3fffffff)
  t565 = (v8636 - v8594)
  t566 = (v8655 - extract<31:0>(v8634))
  t567 = (0x3fffffff & v8664)
  t568 = extract<63:56>(v8695)
  t569 = extract<55:48>(v8695)
  t570 = extract<47:40>(v8695)
  t571 = extract<39:32>(v8695)
  t572 = extract<31:24>(v8695)
  t573 = extract<23:16>(v8695)
  t574 = extract<15:8>(v8695)
  t575 = -(v8647)
  t576 = (extract<31:0>(v8566) + extract<31:0>(v8617))
  t577 = (v8762 & 0x3fffffff)
  t578 = (v8673 - v8647)
  t579 = extract<63:56>(v8804)
  t580 = extract<55:48>(v8804)
  t581 = extract<47:40>(v8804)
  t582 = extract<39:32>(v8804)
  t583 = extract<31:24>(v8804)
  t584 = extract<23:16>(v8804)
  t585 = extract<15:8>(v8804)
  t586 = extract<63:56>(v8128)
  t587 = extract<55:48>(v8128)
  t588 = extract<47:40>(v8128)
  t589 = extract<39:32>(v8128)
  t590 = extract<31:24>(v8128)
  t591 = extract<23:16>(v8128)
  t592 = extract<15:8>(v8128)
  t593 = extract<63:56>(v8828)
  t594 = extract<55:48>(v8828)
  t595 = extract<47:40>(v8828)
  t596 = extract<39:32>(v8828)
  t597 = extract<31:24>(v8828)
  t598 = extract<23:16>(v8828)
  t599 = extract<15:8>(v8828)
  t600 = extract<63:56>(v8841)
  t601 = extract<55:48>(v8841)
  t602 = extract<47:40>(v8841)
  t603 = extract<39:32>(v8841)
  t604 = extract<31:24>(v8841)
  t605 = extract<23:16>(v8841)
  t606 = extract<15:8>(v8841)
  t607 = extract<63:56>(v8854)
  t608 = extract<55:48>(v8854)
  t609 = extract<47:40>(v8854)
  t610 = extract<39:32>(v8854)
  t611 = extract<31:24>(v8854)
  t612 = extract<23:16>(v8854)
  t613 = extract<15:8>(v8854)
  t614 = extract<63:56>(v8867)
  t615 = extract<55:48>(v8867)
  t616 = extract<47:40>(v8867)
  t617 = extract<39:32>(v8867)
  t618 = extract<31:24>(v8867)
  t619 = extract<23:16>(v8867)
  t620 = extract<15:8>(v8867)
  t621 = extract<63:56>(v8880)
  t622 = extract<55:48>(v8880)
  t623 = extract<47:40>(v8880)
  t624 = extract<39:32>(v8880)
  t625 = extract<31:24>(v8880)
  t626 = extract<23:16>(v8880)
  t627 = extract<15:8>(v8880)
  t628 = (v8594 + extract<31:0>(v8634))
  t629 = -(v8895)
  t630 = (v8904 & 0x3fffffff)
  t631 = ((v8710 + (((((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0) & ((v8776 == 1) ? 0x1 : 0x0)) | (((~(v8731) & ~(v8735)) == 1) ? 0x1 : 0x0))) - ((((((~(v8628) & ~(v8632)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8695)))
  t632 = zext<?>(v8995)
  t633 = extract<63:56>(v9052)
  t634 = extract<55:48>(v9052)
  t635 = extract<47:40>(v9052)
  t636 = extract<39:32>(v9052)
  t637 = extract<31:24>(v9052)
  t638 = extract<23:16>(v9052)
  t639 = extract<15:8>(v9052)
  t640 = extract<63:56>(v9385)
  t641 = extract<55:48>(v9385)
  t642 = extract<47:40>(v9385)
  t643 = extract<39:32>(v9385)
  t644 = extract<31:24>(v9385)
  t645 = extract<23:16>(v9385)
  t646 = extract<15:8>(v9385)
  t647 = extract<63:56>(v9444)
  t648 = extract<55:48>(v9444)
  t649 = extract<47:40>(v9444)
  t650 = extract<39:32>(v9444)
  t651 = extract<31:24>(v9444)
  t652 = extract<23:16>(v9444)
  t653 = extract<15:8>(v9444)
  t654 = extract<63:56>(v9541)
  t655 = extract<55:48>(v9541)
  t656 = extract<47:40>(v9541)
  t657 = extract<39:32>(v9541)
  t658 = extract<31:24>(v9541)
  t659 = extract<23:16>(v9541)
  t660 = extract<15:8>(v9541)
  t661 = extract<63:56>(v9624)
  t662 = extract<55:48>(v9624)
  t663 = extract<47:40>(v9624)
  t664 = extract<39:32>(v9624)
  t665 = extract<31:24>(v9624)
  t666 = extract<23:16>(v9624)
  t667 = extract<15:8>(v9624)
  t668 = extract<63:56>(v9677)
  t669 = extract<55:48>(v9677)
  t670 = extract<47:40>(v9677)
  t671 = extract<39:32>(v9677)
  t672 = extract<31:24>(v9677)
  t673 = extract<23:16>(v9677)
  t674 = extract<15:8>(v9677)
  t675 = extract<63:56>(v9714)
  t676 = extract<55:48>(v9714)
  t677 = extract<47:40>(v9714)
  t678 = extract<39:32>(v9714)
  t679 = extract<31:24>(v9714)
  t680 = extract<23:16>(v9714)
  t681 = extract<15:8>(v9714)
  t682 = extract<63:56>(v9905)
  t683 = extract<55:48>(v9905)
  t684 = extract<47:40>(v9905)
  t685 = extract<39:32>(v9905)
  t686 = extract<31:24>(v9905)
  t687 = extract<23:16>(v9905)
  t688 = extract<15:8>(v9905)
  t689 = extract<63:56>(v9913)
  t690 = extract<55:48>(v9913)
  t691 = extract<47:40>(v9913)
  t692 = extract<39:32>(v9913)
  t693 = extract<31:24>(v9913)
  t694 = extract<23:16>(v9913)
  t695 = extract<15:8>(v9913)
  t696 = extract<63:56>(v9945)
  t697 = extract<55:48>(v9945)
  t698 = extract<47:40>(v9945)
  t699 = extract<39:32>(v9945)
  t700 = extract<31:24>(v9945)
  t701 = extract<23:16>(v9945)
  t702 = extract<15:8>(v9945)
  t703 = extract<63:56>(v9943)
  t704 = extract<55:48>(v9943)
  t705 = extract<47:40>(v9943)
  t706 = extract<39:32>(v9943)
  t707 = extract<31:24>(v9943)
  t708 = extract<23:16>(v9943)
  t709 = extract<15:8>(v9943)
  t710 = extract<7:0>(v10091)
  t711 = (0x2 * extract<7:0>(v10091))
  t712 = (0x3 * extract<7:0>(v10091))
  t713 = (0x4 * extract<7:0>(v10091))
  t714 = (0x5 * extract<7:0>(v10091))
  t715 = (0x6 * extract<7:0>(v10091))
  t716 = (0x7 * extract<7:0>(v10091))
  t717 = (0x8 * extract<7:0>(v10091))
  t718 = (0x9 * extract<7:0>(v10091))
  t719 = (0xa * extract<7:0>(v10091))
  t720 = (0xb * extract<7:0>(v10091))
  t721 = (0xc * extract<7:0>(v10091))
  t722 = (0xd * extract<7:0>(v10091))
  t723 = (0xe * extract<7:0>(v10091))
  t724 = (0xf * extract<7:0>(v10091))
  t725 = (0x10 * extract<7:0>(v10091))
  t726 = (0x11 * extract<7:0>(v10091))
  t727 = (0x12 * extract<7:0>(v10091))
  t728 = (0x13 * extract<7:0>(v10091))
  t729 = (0x14 * extract<7:0>(v10091))
  t730 = (0x15 * extract<7:0>(v10091))
  t731 = (0x16 * extract<7:0>(v10091))
  t732 = (0x17 * extract<7:0>(v10091))
  t733 = (0x18 * extract<7:0>(v10091))
  t734 = (0x19 * extract<7:0>(v10091))
  t735 = (0x1a * extract<7:0>(v10091))
  t736 = (0x1b * extract<7:0>(v10091))
  t737 = (0x1c * extract<7:0>(v10091))
  t738 = (0x1d * extract<7:0>(v10091))
  t739 = (0x1e * extract<7:0>(v10091))
  t740 = (0x1f * extract<7:0>(v10091))
  t741 = (0x20 * extract<7:0>(v10091))
  t742 = (0x21 * extract<7:0>(v10091))
  t743 = (0x22 * extract<7:0>(v10091))
  t744 = (0x23 * extract<7:0>(v10091))
  t745 = (0x24 * extract<7:0>(v10091))
  t746 = (0x25 * extract<7:0>(v10091))
  t747 = (0x26 * extract<7:0>(v10091))
  t748 = (0x27 * extract<7:0>(v10091))
  t749 = (0x28 * extract<7:0>(v10091))
  t750 = (0x29 * extract<7:0>(v10091))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410495de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14224f157: mov rbp, rsp
    rbp = v2783;

    // 0x14224f168: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14224f173: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x14224f1b9: mov r13, rdx
    r13 = v2908;

    // 0x14224f1bc: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14224f1ef: mov rcx, r8
    rcx = v2944;

    // 0x14224f202: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14224f20b: imul rdx, r14
    rdx = v2964;

    // 0x14224f215: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14224f22d: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14224f239: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14224f248: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14224f257: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14224f266: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14224f272: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14224f281: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14224f290: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14224f29f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14224f2ab: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14224f2b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14224f2c2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14224f2ec: mov rcx, r8
    rcx = v2944;

    // 0x14224f2ff: imul rdx, r14
    rdx = v3210;

    // 0x14224f324: mov rcx, r8
    rcx = v2944;

    // 0x14224f337: imul rdx, r14
    rdx = v3272;

    // 0x14224f35c: mov rcx, r8
    rcx = v2944;

    // 0x14224f36f: imul rdx, r14
    rdx = v3334;

    // 0x14224f394: mov rcx, r8
    rcx = v2944;

    // 0x14224f3a7: imul rdx, r14
    rdx = v3396;

    // 0x14224f3e9: imul rdx, r14
    rdx = v3465;

    // 0x14224f3ed: mov rcx, r8
    rcx = v2944;

    // 0x14224f409: imul rsi, r13
    rsi = v3497;

    // 0x14224f41d: mov rdx, r11
    rdx = v2912;

    // 0x14224f427: sub rdx, rbx
    rdx = t1;

    // 0x14224f42a: add rdx, rcx
    rdx = t2;

    // 0x14224f437: add rcx, rdx
    rcx = t3;

    // 0x14224f43a: imul rcx, r14
    rcx = v3573;

    // 0x14224f43e: add rcx, rbx
    rcx = t4;

    // 0x14224f479: imul rdx, r14
    rdx = v3634;

    // 0x14224f47d: mov r9, r8
    r9 = v2944;

    // 0x14224f480: mov rcx, r8
    rcx = v2944;

    // 0x14224f49c: imul rsi, r13
    rsi = v3668;

    // 0x14224f4b0: mov rdx, r11
    rdx = v2912;

    // 0x14224f4b3: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3122;

    // 0x14224f4ba: sub rdx, r8
    rdx = t5;

    // 0x14224f4bd: add rdx, rcx
    rdx = t6;

    // 0x14224f4ca: add rcx, rdx
    rcx = t7;

    // 0x14224f4cd: imul rcx, r14
    rcx = v3735;

    // 0x14224f4d1: add rcx, r8
    rcx = t8;

    // 0x14224f50c: imul rdx, r14
    rdx = v3796;

    // 0x14224f510: mov rcx, r9
    rcx = v3646;

    // 0x14224f52c: imul rsi, r13
    rsi = v3828;

    // 0x14224f533: mov rcx, r8
    rcx = v3715;

    // 0x14224f536: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3135;

    // 0x14224f53a: sub rcx, rbx
    rcx = t9;

    // 0x14224f53d: imul rcx, r14
    rcx = v3868;

    // 0x14224f541: add rcx, rbx
    rcx = t10;

    // 0x14224f56c: mov r8, rdi
    r8 = v2829;

    // 0x14224f57f: imul rdx, r14
    rdx = v3931;

    // 0x14224f583: mov rcx, r9
    rcx = v3646;

    // 0x14224f5a3: imul rsi, r13
    rsi = v3974;

    // 0x14224f5bb: mov rdx, r11
    rdx = v2912;

    // 0x14224f5be: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3150;

    // 0x14224f5c5: sub rdx, rdi
    rdx = t11;

    // 0x14224f5c8: add rdx, rcx
    rdx = t12;

    // 0x14224f5d5: add rcx, rdx
    rcx = t13;

    // 0x14224f5d8: imul rcx, r14
    rcx = v4052;

    // 0x14224f5dc: add rcx, rdi
    rcx = t14;

    // 0x14224f60e: mov rdi, rax
    rdi = v4087;

    // 0x14224f663: imul rsi, r14
    rsi = v4181;

    // 0x14224f66a: imul rax, r14
    rax = v4126;

    // 0x14224f689: imul rcx, r13
    rcx = v4249;

    // 0x14224f6a8: mov r14, qword ptr [rbp - 0x68]
    r14 = v3083;

    // 0x14224f6ac: mov rsi, r14
    rsi = v4309;

    // 0x14224f6bd: mov rax, rsi
    rax = v4313;

    // 0x14224f6c3: mov rcx, rax
    rcx = v4324;

    // 0x14224f6d8: mov rdx, r14
    rdx = v4309;

    // 0x14224f6f4: mov rdi, r11
    rdi = v2912;

    // 0x14224f6f7: mov r14, r11
    r14 = v2912;

    // 0x14224f708: add rax, rcx
    rax = v4329;

    // 0x14224f734: mov rdi, rax
    rdi = v4420;

    // 0x14224f73b: mov r9, rax
    r9 = v4420;

    // 0x14224f77b: mov r8, rax
    r8 = v4420;

    // 0x14224f7ec: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3057;

    // 0x14224f7f3: mov rax, rsi
    rax = v4795;

    // 0x14224f80a: mov r8, qword ptr [rbp - 0x20]
    r8 = v3919;

    // 0x14224f821: mov r13, rdi
    r13 = v4830;

    // 0x14224f841: mov rbx, rax
    rbx = v4859;

    // 0x14224f86b: mov rcx, r14
    rcx = v4388;

    // 0x14224f877: imul rax, qword ptr [rbp - 0x28]
    rax = v4915;

    // 0x14224f87f: mov rdx, r10
    rdx = v4799;

    // 0x14224f888: mov rdi, rsi
    rdi = v4795;

    // 0x14224f8a5: mov r14, r8
    r14 = v4811;

    // 0x14224f8ae: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4957;

    // 0x14224f8c9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2878;

    // 0x14224f8cd: imul rax, r9
    rax = v5006;

    // 0x14224f8d4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3083;

    // 0x14224f8d8: mov rax, rdi
    rax = v5044;

    // 0x14224f8f0: mov rcx, rax
    rcx = v5059;

    // 0x14224f900: mov rdx, rdi
    rdx = v5044;

    // 0x14224f918: mov r8, rax
    r8 = v5096;

    // 0x14224f920: mov rax, r9
    rax = v5030;

    // 0x14224f923: imul r12, r9
    r12 = v5111;

    // 0x14224f92b: imul r13, rax
    r13 = v4838;

    // 0x14224f95b: add r9, rdi
    r9 = v5164;

    // 0x14224f965: imul rbx, rax
    rbx = v4867;

    // 0x14224f96d: add r8, rcx
    r8 = v5064;

    // 0x14224f9a2: mov rsi, r8
    rsi = v5217;

    // 0x14224f9a9: mov r10, r8
    r10 = v5217;

    // 0x14224f9ec: mov r9, r8
    r9 = v5217;

    // 0x14224fa2f: mov rax, qword ptr [rbp - 0x88]
    rax = v5127;

    // 0x14224fa41: mov rax, qword ptr [rbp - 0x40]
    rax = v5202;

    // 0x14224fa81: mov r14, qword ptr [rbp - 0x20]
    r14 = v3919;

    // 0x14224fa88: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4401;

    // 0x14224faa0: mov r9, qword ptr [rbp - 0x60]
    r9 = v2912;

    // 0x14224faaa: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2931;

    // 0x14224faae: imul r15, rsi
    r15 = v5677;

    // 0x14224fac6: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5701;

    // 0x14224fae9: mov r8, qword ptr [rbp - 0x50]
    r8 = v3646;

    // 0x14224faed: mov rcx, r8
    rcx = v5751;

    // 0x14224fb00: imul rdx, rsi
    rdx = v5765;

    // 0x14224fb04: mov r15, rsi
    r15 = v5685;

    // 0x14224fb0d: add rdi, qword ptr [rbp - 0x98]
    rdi = v5164;

    // 0x14224fb65: mov rdi, r8
    rdi = v5751;

    // 0x14224fb68: mov rcx, r8
    rcx = v5751;

    // 0x14224fb7b: imul rdx, r15
    rdx = v5898;

    // 0x14224fba1: mov rcx, r8
    rcx = v5751;

    // 0x14224fbb4: imul rdx, r15
    rdx = v5968;

    // 0x14224fbcb: mov rcx, rdi
    rcx = v5884;

    // 0x14224fbde: imul rdx, r15
    rdx = v6017;

    // 0x14224fbf5: mov rdx, r8
    rdx = v5751;

    // 0x14224fc08: imul rcx, r15
    rcx = v6066;

    // 0x14224fc23: mov r12, qword ptr [rbp - 0x30]
    r12 = v2972;

    // 0x14224fc27: mov rdi, r12
    rdi = v6107;

    // 0x14224fc2a: xor rdi, rdx
    rdi = t15;

    // 0x14224fc2d: imul rdi, rdx
    rdi = t16;

    // 0x14224fc31: mov rcx, rdi
    rcx = v6118;

    // 0x14224fc34: shr rcx, 0x3c
    rcx = t17;

    // 0x14224fc38: mov r11, rdi
    r11 = v6118;

    // 0x14224fc3b: shr r11, 0x20
    r11 = t18;

    // 0x14224fc3f: shr r11, cl
    r11 = t19;

    // 0x14224fc4c: mov r9, r12
    r9 = v6107;

    // 0x14224fc4f: xor r9, r8
    r9 = t20;

    // 0x14224fc52: imul r9, r8
    r9 = t21;

    // 0x14224fc56: mov rcx, r9
    rcx = v6158;

    // 0x14224fc59: shr rcx, 0x3c
    rcx = t22;

    // 0x14224fc5d: mov rsi, r9
    rsi = v6158;

    // 0x14224fc60: shr rsi, 0x20
    rsi = t23;

    // 0x14224fc64: shr rsi, cl
    rsi = t24;

    // 0x14224fc67: xor r11, rdi
    r11 = t25;

    // 0x14224fc6a: imul r11, rdx
    r11 = t26;

    // 0x14224fc6e: xor rsi, r9
    rsi = t27;

    // 0x14224fc71: imul rsi, r8
    rsi = t28;

    // 0x14224fc7f: mov r8, r12
    r8 = v6107;

    // 0x14224fc82: xor r8, rdi
    r8 = t29;

    // 0x14224fc85: imul r8, rdi
    r8 = t30;

    // 0x14224fc89: mov rcx, r8
    rcx = v6220;

    // 0x14224fc8c: shr rcx, 0x3c
    rcx = t31;

    // 0x14224fc90: mov rdx, r8
    rdx = v6220;

    // 0x14224fc93: shr rdx, 0x20
    rdx = t32;

    // 0x14224fc97: shr rdx, cl
    rdx = t33;

    // 0x14224fc9a: xor rdx, r8
    rdx = t34;

    // 0x14224fc9d: imul rdx, rdi
    rdx = t35;

    // 0x14224fca1: xor rdx, rsi
    rdx = t36;

    // 0x14224fcae: mov r8, r12
    r8 = v6107;

    // 0x14224fcb1: xor r8, rdi
    r8 = t37;

    // 0x14224fcb4: imul r8, rdi
    r8 = t38;

    // 0x14224fcb8: mov rcx, r8
    rcx = v6278;

    // 0x14224fcbb: shr rcx, 0x3c
    rcx = t39;

    // 0x14224fcbf: mov r9, r8
    r9 = v6278;

    // 0x14224fcc2: shr r9, 0x20
    r9 = t40;

    // 0x14224fcc6: shr r9, cl
    r9 = t41;

    // 0x14224fcd3: xor rcx, rdx
    rcx = t42;

    // 0x14224fcd6: xor r9, r8
    r9 = t43;

    // 0x14224fcd9: imul r9, rdi
    r9 = t44;

    // 0x14224fcdd: xor r9, rsi
    r9 = t45;

    // 0x14224fcea: xor rdi, r9
    rdi = t46;

    // 0x14224fced: xor r11, rsi
    r11 = t47;

    // 0x14224fd01: add rdx, r11
    rdx = t48;

    // 0x14224fd07: or rdi, rcx
    rdi = t49;

    // 0x14224fd0a: sete r8b
    r8 = t50;

    // 0x14224fd18: mov r9, r12
    r9 = v6107;

    // 0x14224fd1b: xor r9, rdi
    r9 = t51;

    // 0x14224fd1e: imul r9, rdi
    r9 = t52;

    // 0x14224fd22: mov rcx, r9
    rcx = v6398;

    // 0x14224fd25: shr rcx, 0x3c
    rcx = t53;

    // 0x14224fd29: mov r11, r9
    r11 = v6398;

    // 0x14224fd2c: shr r11, 0x20
    r11 = t54;

    // 0x14224fd30: shr r11, cl
    r11 = t55;

    // 0x14224fd33: xor r11, r9
    r11 = t56;

    // 0x14224fd36: imul r11, rdi
    r11 = t57;

    // 0x14224fd3a: xor r11, rsi
    r11 = t58;

    // 0x14224fd4c: sete sil
    rsi = t59;

    // 0x14224fd50: mov rbx, rsi
    rbx = v6462;

    // 0x14224fd5d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3083;

    // 0x14224fd61: mov r9, r11
    r9 = v6468;

    // 0x14224fd64: xor r9, rdi
    r9 = v6466;

    // 0x14224fd6b: mov rcx, r9
    rcx = v6479;

    // 0x14224fd72: mov rsi, r9
    rsi = v6479;

    // 0x14224fd8b: and ebx, r8d
    rbx = t60;

    // 0x14224fda3: mov r8, r11
    r8 = v6468;

    // 0x14224fda6: xor r8, rdi
    r8 = v6559;

    // 0x14224fdad: mov rcx, r8
    rcx = v6570;

    // 0x14224fdb4: mov rax, r8
    rax = v6570;

    // 0x14224fdd2: mov r8, r11
    r8 = v6468;

    // 0x14224fdd5: xor r8, rdi
    r8 = v6617;

    // 0x14224fddc: mov rcx, r8
    rcx = v6628;

    // 0x14224fde3: mov r9, r8
    r9 = v6628;

    // 0x14224fe1e: mov r8, r11
    r8 = v6468;

    // 0x14224fe21: xor r8, rsi
    r8 = v6700;

    // 0x14224fe28: mov rcx, r8
    rcx = v6711;

    // 0x14224fe2f: mov r9, r8
    r9 = v6711;

    // 0x14224fe50: imul rdx, rbx
    rdx = t61;

    // 0x14224fe54: mov rsi, r14
    rsi = v5632;

    // 0x14224fe73: sub rsi, rdx
    rsi = t62;

    // 0x14224fe76: imul rsi, r8
    rsi = v6808;

    // 0x14224fe84: mov rbx, r8
    rbx = v6834;

    // 0x14224fe95: mov r8, r11
    r8 = v6468;

    // 0x14224fe98: xor r8, rdi
    r8 = v6842;

    // 0x14224fe9f: mov rcx, r8
    rcx = v6853;

    // 0x14224fea6: mov r9, r8
    r9 = v6853;

    // 0x14224fec8: add rsi, rdx
    rsi = t63;

    // 0x14224fecb: mov rcx, r9
    rcx = v6911;

    // 0x14224fece: sub rcx, rsi
    rcx = t64;

    // 0x14224fedb: add r12, rcx
    r12 = t65;

    // 0x14224fee2: add r12, rsi
    r12 = v6929;

    // 0x14224feef: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3163;

    // 0x14224fef6: mov rdi, r11
    rdi = v6971;

    // 0x14224ff00: mov rcx, rdi
    rcx = v6982;

    // 0x14224ff07: mov rsi, rdi
    rsi = v6982;

    // 0x14224ff1e: mov r9, r11
    r9 = v6971;

    // 0x14224ff28: mov rcx, r9
    rcx = v7029;

    // 0x14224ff2f: mov rdi, r9
    rdi = v7029;

    // 0x14224ff51: mov r8, r11
    r8 = v6971;

    // 0x14224ff5b: mov rcx, r8
    rcx = v7091;

    // 0x14224ff62: mov r9, r8
    r9 = v7091;

    // 0x14224ff90: mov r8, qword ptr [rbp - 0x10]
    r8 = v2910;

    // 0x14224ff97: mov r15, r14
    r15 = v5632;

    // 0x14224ffa7: sub rdx, r12
    rdx = t66;

    // 0x14224ffb1: imul rdx, rax
    rdx = v7171;

    // 0x14224ffc8: mov r8, r11
    r8 = v6971;

    // 0x14224ffd2: mov rcx, r8
    rcx = v7223;

    // 0x14224ffd9: mov r9, r8
    r9 = v7223;

    // 0x142250009: mov r8, r11
    r8 = v6971;

    // 0x142250013: mov rcx, r8
    rcx = v7300;

    // 0x14225001a: mov r9, r8
    r9 = v7300;

    // 0x142250037: sub r9, r12
    r9 = t67;

    // 0x14225003a: sub r9, rdx
    r9 = t68;

    // 0x142250047: add rsi, r9
    rsi = t69;

    // 0x142250054: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3148;

    // 0x14225005b: mov r11, r13
    r11 = v7395;

    // 0x14225005e: xor r11, r9
    r11 = t70;

    // 0x142250061: imul r11, r9
    r11 = t71;

    // 0x142250065: mov rcx, r11
    rcx = v7406;

    // 0x142250068: shr rcx, 0x3c
    rcx = t72;

    // 0x14225006c: mov r8, r11
    r8 = v7406;

    // 0x14225006f: shr r8, 0x20
    r8 = t73;

    // 0x142250073: shr r8, cl
    r8 = t74;

    // 0x142250080: mov r14, r13
    r14 = v7395;

    // 0x142250083: xor r14, rbx
    r14 = t75;

    // 0x142250086: imul r14, rbx
    r14 = t76;

    // 0x14225008a: mov rcx, r14
    rcx = v7446;

    // 0x14225008d: shr rcx, 0x3c
    rcx = t77;

    // 0x142250091: mov rdi, r14
    rdi = v7446;

    // 0x142250094: shr rdi, 0x20
    rdi = t78;

    // 0x142250098: shr rdi, cl
    rdi = t79;

    // 0x14225009b: xor r8, r11
    r8 = t80;

    // 0x14225009e: imul r8, r9
    r8 = t81;

    // 0x1422500a2: xor rdi, r14
    rdi = t82;

    // 0x1422500a5: imul rdi, rbx
    rdi = t83;

    // 0x1422500a9: xor r8, rdi
    r8 = t84;

    // 0x1422500b6: xor r11, r8
    r11 = t85;

    // 0x1422500c3: mov r9, r13
    r9 = v7395;

    // 0x1422500c6: xor r9, r8
    r9 = t86;

    // 0x1422500c9: imul r9, r8
    r9 = t87;

    // 0x1422500cd: mov rcx, r9
    rcx = v7524;

    // 0x1422500d0: shr rcx, 0x3c
    rcx = t88;

    // 0x1422500d4: mov rbx, r9
    rbx = v7524;

    // 0x1422500d7: shr rbx, 0x20
    rbx = t89;

    // 0x1422500db: shr rbx, cl
    rbx = t90;

    // 0x1422500de: xor rbx, r9
    rbx = t91;

    // 0x1422500e1: imul rbx, r8
    rbx = t92;

    // 0x1422500e5: xor rbx, rdi
    rbx = t93;

    // 0x1422500f2: xor rcx, rbx
    rcx = t94;

    // 0x1422500fc: mov rax, qword ptr [rbp - 0x18]
    rax = v2878;

    // 0x142250102: lea r8, [rdx + rsi]
    r8 = v7192;

    // 0x142250106: add r8, r12
    r8 = t95;

    // 0x142250113: sub r9, r8
    r9 = t96;

    // 0x14225011d: imul r9, rbx
    r9 = v7607;

    // 0x142250121: or rcx, r11
    rcx = t97;

    // 0x142250124: sete bl
    rbx = t98;

    // 0x142250131: mov r14, r13
    r14 = v7395;

    // 0x142250134: xor r14, r11
    r14 = t99;

    // 0x142250137: imul r14, r11
    r14 = t100;

    // 0x14225013b: mov rcx, r14
    rcx = v7652;

    // 0x14225013e: shr rcx, 0x3c
    rcx = t101;

    // 0x142250142: mov r15, r14
    r15 = v7652;

    // 0x142250145: shr r15, 0x20
    r15 = t102;

    // 0x142250149: shr r15, cl
    r15 = t103;

    // 0x14225015c: and bl, al
    rbx = t104;

    // 0x14225015e: xor r15, r14
    r15 = t105;

    // 0x142250161: imul r15, r11
    r15 = t106;

    // 0x142250165: xor r15, rdi
    r15 = t107;

    // 0x14225017a: sete al
    rax = t108;

    // 0x14225017d: movzx ecx, bl
    rcx = t109;

    // 0x142250180: and eax, ecx
    rax = t110;

    // 0x142250182: mov r14, rax
    r14 = v7746;

    // 0x14225018f: mov r11, r13
    r11 = v7395;

    // 0x142250192: xor r11, r10
    r11 = t111;

    // 0x142250195: imul r11, r10
    r11 = t112;

    // 0x142250199: mov rcx, r11
    rcx = v7766;

    // 0x14225019c: shr rcx, 0x3c
    rcx = t113;

    // 0x1422501a0: mov rbx, r11
    rbx = v7766;

    // 0x1422501a3: shr rbx, 0x20
    rbx = t114;

    // 0x1422501a7: shr rbx, cl
    rbx = t115;

    // 0x1422501aa: xor rbx, r11
    rbx = t116;

    // 0x1422501ad: imul rbx, r10
    rbx = t117;

    // 0x1422501b1: xor rbx, rdi
    rbx = t118;

    // 0x1422501b4: sub rbx, r12
    rbx = t119;

    // 0x1422501b7: sub rbx, rdx
    rbx = t120;

    // 0x1422501ba: sub rbx, rsi
    rbx = v7821;

    // 0x1422501bd: sub rbx, r9
    rbx = t121;

    // 0x1422501ca: add rax, rbx
    rax = t122;

    // 0x1422501cd: add r8, qword ptr [rbp - 0x100]
    r8 = t123;

    // 0x1422501d4: add r8, r9
    r8 = t124;

    // 0x1422501e1: add rcx, r8
    rcx = t125;

    // 0x1422501e4: imul rax, r14
    rax = t126;

    // 0x1422501ef: add rcx, rax
    rcx = t127;

    // 0x1422501f6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7331;

    // 0x1422501fa: or r11, qword ptr [rbp - 0x70]
    r11 = v7179;

    // 0x1422501fe: mov r10, qword ptr [rbp - 0x28]
    r10 = v7615;

    // 0x142250202: mov rax, r10
    rax = v7924;

    // 0x142250209: mov r9, qword ptr [rbp - 0x40]
    r9 = v6882;

    // 0x14225020d: or rax, r9
    rax = v7928;

    // 0x142250210: or rax, r11
    rax = v7937;

    // 0x142250213: or rax, r14
    rax = t128;

    // 0x142250216: mov rdx, rax
    rdx = v7951;

    // 0x142250219: mov rax, qword ptr [rbp - 0xa8]
    rax = v3044;

    // 0x142250220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2972;

    // 0x142250224: sub rax, rcx
    rax = t129;

    // 0x142250227: imul rax, rdx
    rax = t130;

    // 0x14225022b: mov rbx, rdx
    rbx = v7958;

    // 0x14225022e: add rax, rcx
    rax = t131;

    // 0x142250238: mov rax, rcx
    rax = v7962;

    // 0x14225023b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3018;

    // 0x142250242: sub rax, r8
    rax = t132;

    // 0x14225024e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2848;

    // 0x142250252: or rsi, rdi
    rsi = v8020;

    // 0x142250255: or rsi, r9
    rsi = v7935;

    // 0x142250258: mov r9, r11
    r9 = v7917;

    // 0x14225025f: or rsi, r11
    rsi = v7917;

    // 0x142250262: imul rsi, rax
    rsi = v8001;

    // 0x142250266: add rsi, r8
    rsi = t133;

    // 0x142250269: or r14, r10
    r14 = t134;

    // 0x14225026c: mov r10, qword ptr [rbp - 0x20]
    r10 = v3919;

    // 0x142250279: mov r11, qword ptr [rbp - 0x120]
    r11 = v5539;

    // 0x142250280: mov r15, r11
    r15 = v8094;

    // 0x142250286: sub r15, rsi
    r15 = t135;

    // 0x142250289: imul r15, r14
    r15 = t136;

    // 0x142250291: add r15, rsi
    r15 = t137;

    // 0x142250294: mov rax, rdi
    rax = v8020;

    // 0x1422502b5: or rax, r9
    rax = v8036;

    // 0x1422502b8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3005;

    // 0x1422502bf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5164;

    // 0x1422502c6: lea rdi, [rdx + rcx]
    rdi = t138;

    // 0x1422502ca: imul rdi, rax
    rdi = v8195;

    // 0x1422502ce: mov r9, rax
    r9 = v8184;

    // 0x1422502d5: mov rax, qword ptr [rbp - 0x58]
    rax = v3135;

    // 0x1422502d9: add rax, rdx
    rax = t139;

    // 0x1422502dc: sub rax, rdi
    rax = t140;

    // 0x1422502df: imul rax, r14
    rax = t141;

    // 0x1422502e3: add rdi, rsi
    rdi = t142;

    // 0x1422502e6: add rdi, rax
    rdi = t143;

    // 0x1422502ed: mov rax, r8
    rax = v7999;

    // 0x1422502f0: sub rax, rcx
    rax = t144;

    // 0x1422502f3: imul rax, rbx
    rax = t145;

    // 0x1422502f7: add rax, rcx
    rax = t146;

    // 0x142250325: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2912;

    // 0x142250330: imul rcx, qword ptr [rbp - 0x48]
    rcx = t147;

    // 0x142250335: sub rax, rcx
    rax = t148;

    // 0x142250342: add rdx, rax
    rdx = t149;

    // 0x142250353: add rcx, rax
    rcx = t150;

    // 0x142250360: add rax, rcx
    rax = t151;

    // 0x142250363: mov rsi, rbx
    rsi = v7976;

    // 0x14225036a: imul rdx, rbx
    rdx = t152;

    // 0x14225036e: add rax, rdx
    rax = t153;

    // 0x142250389: mov rax, qword ptr [rbp - 0xe0]
    rax = v4401;

    // 0x1422503a3: or eax, r13d
    rax = t154;

    // 0x1422503a6: lea edi, [r11 + r13]
    rdi = t155;

    // 0x1422503aa: mov ebx, edi
    rbx = t155;

    // 0x1422503ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3070;

    // 0x1422503b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3031;

    // 0x1422503bc: sub rcx, rax
    rcx = t156;

    // 0x1422503bf: imul rcx, rsi
    rcx = t157;

    // 0x1422503c3: add rcx, rax
    rcx = t158;

    // 0x1422503cd: add rax, r8
    rax = t159;

    // 0x1422503d0: imul rax, r9
    rax = v8511;

    // 0x1422503e5: and ebx, eax
    rbx = t160;

    // 0x1422503ef: mov rdx, r13
    rdx = v7395;

    // 0x1422503f2: mov r12, r13
    r12 = v7395;

    // 0x1422503f5: shr rdx, 0x1e
    rdx = t161;

    // 0x1422503f9: mov rax, r11
    rax = v8094;

    // 0x142250406: lea r10d, [rax + rdx]
    r10 = t162;

    // 0x14225040a: or eax, edx
    rax = t163;

    // 0x142250410: seta sil
    rsi = t164;

    // 0x142250418: seta cl
    rcx = t165;

    // 0x14225041b: add r10d, esi
    r10 = t166;

    // 0x14225041e: mov ebx, r10d
    rbx = t166;

    // 0x142250421: and ebx, r9d
    rbx = t167;

    // 0x142250424: sub r10d, eax
    r10 = t168;

    // 0x142250427: sub r10d, ecx
    r10 = t169;

    // 0x14225042a: and r9d, r10d
    r9 = t170;

    // 0x14225042d: shl r10, 0x1e
    r10 = t171;

    // 0x142250431: or rdi, r10
    rdi = v8681;

    // 0x142250434: shr r12, 0x3c
    r12 = t172;

    // 0x142250446: or r10b, r12b
    r10 = t173;

    // 0x14225044c: seta r14b
    r14 = t174;

    // 0x14225045a: mov r12, qword ptr [rbp - 0x118]
    r12 = v6086;

    // 0x142250468: add edx, esi
    rdx = t175;

    // 0x142250470: sete dl
    rdx = t176;

    // 0x142250473: and sil, dl
    rsi = t177;

    // 0x142250476: or sil, r14b
    rsi = t178;

    // 0x14225047c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2673;

    // 0x142250483: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7896;

    // 0x14225048e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8244;

    // 0x142250496: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8277;

    // 0x1422504a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8492;

    // 0x1422504ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7978;

    // 0x1422504ba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8394;

    // 0x1422504c5: seta dl
    rdx = t179;

    // 0x1422504c8: add eax, ecx
    rax = t180;

    // 0x1422504ca: neg eax
    rax = t181;

    // 0x1422504d1: sete al
    rax = t182;

    // 0x1422504d4: add r11b, byte ptr [rbp - 0xa0]
    r11 = t183;

    // 0x1422504db: add r11b, sil
    r11 = t184;

    // 0x1422504de: and cl, al
    rcx = t185;

    // 0x1422504e0: or cl, dl
    rcx = t186;

    // 0x1422504e2: add cl, r10b
    rcx = t187;

    // 0x1422504e5: sub r11b, cl
    r11 = t188;

    // 0x1422504f2: and rdi, rax
    rdi = t189;

    // 0x1422504f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8519;

    // 0x1422504fc: sub r8, rcx
    r8 = t190;

    // 0x1422504ff: add r8, rdi
    r8 = t191;

    // 0x142250502: movzx eax, r11b
    rax = t192;

    // 0x142250506: shl rax, 0x3c
    rax = t193;

    // 0x14225050a: add r8, rax
    r8 = t194;

    // 0x14225050d: mov r14, qword ptr [rbp - 0x60]
    r14 = v2912;

    // 0x142250511: mov rax, qword ptr [rbp - 0x90]
    rax = v8415;

    // 0x14225051b: add rax, rcx
    rax = t195;

    // 0x14225051e: mov rcx, rax
    rcx = v9026;

    // 0x14225052b: add rax, rcx
    rax = t196;

    // 0x14225052e: mov r13, qword ptr [rbp - 0x78]
    r13 = v8068;

    // 0x142250532: imul r8, r13
    r8 = t197;

    // 0x142250536: add rax, r8
    rax = t198;

    // 0x14225059f: add rdi, qword ptr [rbp - 0x128]
    rdi = t199;

    // 0x1422505a6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6530;

    // 0x1422505aa: imul rdi, rsi
    rdi = t200;

    // 0x1422505ae: mov r8, qword ptr [rbp - 0x110]
    r8 = v6911;

    // 0x1422505b5: sub r8, rdi
    r8 = t201;

    // 0x1422505c2: add rcx, r8
    rcx = t202;

    // 0x1422505c5: imul rdx, rsi
    rdx = t203;

    // 0x1422505c9: imul rax, rsi
    rax = t204;

    // 0x1422505cd: mov r9, qword ptr [rbp - 0x40]
    r9 = v6882;

    // 0x1422505e3: imul r15, rsi
    r15 = t205;

    // 0x1422505f1: imul rsi, r8
    rsi = t206;

    // 0x1422505ff: add r10, r15
    r10 = t207;

    // 0x142250602: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6788;

    // 0x142250606: imul r10, rbx
    r10 = v9212;

    // 0x14225060a: sub r15, r10
    r15 = t208;

    // 0x14225060d: add r8, r15
    r8 = t209;

    // 0x142250614: or r9, rbx
    r9 = v9220;

    // 0x142250617: mov rcx, r14
    rcx = v9014;

    // 0x14225061e: sub r11, rdx
    r11 = t210;

    // 0x14225062b: add rbx, r11
    rbx = t211;

    // 0x14225062e: mov r12, qword ptr [rbp - 0x130]
    r12 = v5612;

    // 0x142250635: add r12, rbx
    r12 = t212;

    // 0x142250638: mov r14, qword ptr [rbp - 0x68]
    r14 = v3083;

    // 0x14225063c: add r14, rbx
    r14 = v9269;

    // 0x14225063f: add rbx, qword ptr [rbp - 0x138]
    rbx = t213;

    // 0x142250654: add rdx, r11
    rdx = t214;

    // 0x142250657: imul r12, r9
    r12 = v9279;

    // 0x14225065b: sub r14, r12
    r14 = t215;

    // 0x14225065e: sub rbx, r12
    rbx = t216;

    // 0x142250661: add rdx, r12
    rdx = t217;

    // 0x142250664: mov r12, qword ptr [rbp - 0x10]
    r12 = v7917;

    // 0x142250668: imul r14, r12
    r14 = v9323;

    // 0x14225066c: sub rbx, r14
    rbx = t218;

    // 0x14225066f: add rdx, r14
    rdx = t219;

    // 0x14225067c: add r11, rdx
    r11 = t220;

    // 0x14225067f: mov r14, r13
    r14 = v9046;

    // 0x142250682: imul rbx, r13
    rbx = t221;

    // 0x142250686: add r11, rbx
    r11 = t222;

    // 0x142250689: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x142250697: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3096;

    // 0x14225069e: mov r13, qword ptr [rbp - 0x98]
    r13 = v5164;

    // 0x1422506a5: add rdx, r13
    rdx = t223;

    // 0x1422506a8: imul rdx, qword ptr [rbp - 0x38]
    rdx = v9410;

    // 0x1422506ad: mov r11, qword ptr [rbp - 0x140]
    r11 = v5183;

    // 0x1422506b4: sub r11, rdx
    r11 = t224;

    // 0x1422506b7: imul r11, r14
    r11 = t225;

    // 0x1422506bb: add rdx, qword ptr [rbp - 0x30]
    rdx = t226;

    // 0x1422506bf: add rdx, r11
    rdx = t227;

    // 0x1422506c9: mov r11, qword ptr [rbp - 0x158]
    r11 = v3109;

    // 0x1422506d0: mov rbx, qword ptr [rbp - 0x148]
    rbx = v4152;

    // 0x1422506d7: sub rbx, r11
    rbx = t228;

    // 0x1422506e4: add rdx, rbx
    rdx = t229;

    // 0x1422506e7: imul rdx, r9
    rdx = v9477;

    // 0x1422506eb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3163;

    // 0x1422506f2: sub r9, r11
    r9 = t230;

    // 0x1422506f5: sub r9, rdx
    r9 = t231;

    // 0x1422506f8: imul r9, r12
    r9 = v9499;

    // 0x1422506fc: mov rbx, r12
    rbx = v9347;

    // 0x1422506ff: add r9, rdx
    r9 = t232;

    // 0x142250702: add r11, r9
    r11 = t233;

    // 0x142250705: neg r9
    r9 = t234;

    // 0x142250708: imul r9, r14
    r9 = t235;

    // 0x14225070c: add r9, r11
    r9 = t236;

    // 0x142250720: mov r9, qword ptr [rbp - 0x60]
    r9 = v2912;

    // 0x142250736: add r9, qword ptr [rbp - 0xf8]
    r9 = t237;

    // 0x14225073d: sub r9, rax
    r9 = t238;

    // 0x142250740: mov r11, r9
    r11 = v9582;

    // 0x14225074d: add r9, r11
    r9 = t239;

    // 0x142250750: imul r9, qword ptr [rbp - 0x70]
    r9 = t240;

    // 0x142250755: add rax, rdx
    rax = t241;

    // 0x142250762: add rdx, rax
    rdx = t242;

    // 0x142250765: add rdx, r9
    rdx = t243;

    // 0x14225076f: add r13, qword ptr [rbp - 0xf0]
    r13 = t244;

    // 0x142250776: imul r13, qword ptr [rbp - 0x38]
    r13 = v9643;

    // 0x14225077b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5795;

    // 0x142250782: sub rdx, r13
    rdx = t245;

    // 0x142250785: imul rdx, r14
    rdx = t246;

    // 0x142250789: add r13, qword ptr [rbp - 0x30]
    r13 = t247;

    // 0x14225078d: add r13, rdx
    r13 = t248;

    // 0x142250797: add rdi, qword ptr [rbp - 0x100]
    rdi = t249;

    // 0x1422507a8: add rax, rdi
    rax = t250;

    // 0x1422507ab: add rax, qword ptr [rbp - 0x20]
    rax = v9706;

    // 0x1422507b6: mov r12, rcx
    r12 = v9393;

    // 0x1422507b9: sub r15, r8
    r15 = v9226;

    // 0x1422507c6: add rax, r15
    rax = t251;

    // 0x1422507c9: imul rax, rbx
    rax = v9745;

    // 0x1422507cd: sub r15, rax
    r15 = t252;

    // 0x1422507da: add rcx, r15
    rcx = t253;

    // 0x1422507dd: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9767;

    // 0x1422507e2: sub r15, rcx
    r15 = t254;

    // 0x1422507ef: add rdx, r15
    rdx = t255;

    // 0x1422507f2: imul rdx, qword ptr [rbp - 0x108]
    rdx = t256;

    // 0x1422507fa: add rsi, qword ptr [rbp - 0xb8]
    rsi = t257;

    // 0x142250801: add rsi, r10
    rsi = t258;

    // 0x142250804: add rsi, r8
    rsi = v9809;

    // 0x142250807: add rsi, rax
    rsi = t259;

    // 0x14225080a: add rsi, rcx
    rsi = t260;

    // 0x14225080d: add rsi, rdx
    rsi = t261;

    // 0x14225081a: add rax, rsi
    rax = t262;

    // 0x14225081d: add rax, qword ptr [rbp - 0x18]
    rax = t263;

    // 0x142250828: pop rbp
    rbp = v2057;

    // 0x1404983c3: mov rsp, r12
    rsp = v9733;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8128;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8828;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8854;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8867;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9052;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9385;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9444;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9541;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9624;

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
    rdx = v9677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9899;

    // 0x14014ff7b: mov rax, rcx
    rax = v9893;

    // 0x14014ff88: mov r10, rsi
    r10 = v10027;

    // 0x14014ff8b: imul r10, r8
    r10 = t264;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10035;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t265;

    // 0x14014ff96: mov rcx, r10
    rcx = v10035;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t266;

    // 0x14014ff9d: shr rbx, cl
    rbx = t267;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9949;

    // 0x14014ffa3: xor rbx, r10
    rbx = t268;

    // 0x14014ffa6: imul rbx, r8
    rbx = t269;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t270;

    // 0x14014ffad: shl rax, 0x30
    rax = t271;

    // 0x14014ffb1: or rax, r9
    rax = t272;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t273;

    // 0x14014ffc9: neg rcx
    rcx = t274;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t275;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t276;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t277;

    // 0x14014fff8: imul rdx, rbx
    rdx = t278;

    // 0x140150003: sub r9, rdx
    r9 = t279;

    // 0x140150006: mov rdx, rax
    rdx = v10091;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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

    // 0x140410a2a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410495ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410495fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141049612: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14224f156: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14224f161: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14224f16c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0xa2;
    *(uint8_t*)0x7fff001fed35 = 0x54;
    *(uint8_t*)0x7fff001fed34 = 0x27;
    *(uint8_t*)0x7fff001fed33 = 0x7c;
    *(uint8_t*)0x7fff001fed32 = 0xf6;
    *(uint8_t*)0x7fff001fed31 = 0x84;
    *(uint64_t*)0x7fff001fed30 = v2816;

    // 0x14224f187: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x745ace8397a3442f;

    // 0x14224f18d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x14224f19d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x32ef809192921216;

    // 0x14224f1a3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x14224f1b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x67718b2157960d9c;

    // 0x14224f1d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x745ace8397a34430;

    // 0x14224f207: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x14224f21a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x14224f226: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x14224f232: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t378;
    *(uint8_t*)0x7fff001fed76 = t379;
    *(uint8_t*)0x7fff001fed75 = t380;
    *(uint8_t*)0x7fff001fed74 = t381;
    *(uint8_t*)0x7fff001fed73 = t382;
    *(uint8_t*)0x7fff001fed72 = t383;
    *(uint8_t*)0x7fff001fed71 = t384;
    *(uint64_t*)0x7fff001fed70 = v3031;

    // 0x14224f241: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t385;
    *(uint8_t*)0x7fff001fed8e = t386;
    *(uint8_t*)0x7fff001fed8d = t387;
    *(uint8_t*)0x7fff001fed8c = t388;
    *(uint8_t*)0x7fff001fed8b = t389;
    *(uint8_t*)0x7fff001fed8a = t390;
    *(uint8_t*)0x7fff001fed89 = t391;
    *(uint64_t*)0x7fff001fed88 = v3044;

    // 0x14224f250: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3057;

    // 0x14224f25f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t392;
    *(uint8_t*)0x7fff001fed6e = t393;
    *(uint8_t*)0x7fff001fed6d = t394;
    *(uint8_t*)0x7fff001fed6c = t395;
    *(uint8_t*)0x7fff001fed6b = t396;
    *(uint8_t*)0x7fff001fed6a = t397;
    *(uint8_t*)0x7fff001fed69 = t398;
    *(uint64_t*)0x7fff001fed68 = v3070;

    // 0x14224f26e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3083;

    // 0x14224f27a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t399;
    *(uint8_t*)0x7fff001fece6 = t400;
    *(uint8_t*)0x7fff001fece5 = t401;
    *(uint8_t*)0x7fff001fece4 = t402;
    *(uint8_t*)0x7fff001fece3 = t403;
    *(uint8_t*)0x7fff001fece2 = t404;
    *(uint8_t*)0x7fff001fece1 = t405;
    *(uint64_t*)0x7fff001fece0 = v3096;

    // 0x14224f289: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t406;
    *(uint8_t*)0x7fff001fecde = t407;
    *(uint8_t*)0x7fff001fecdd = t408;
    *(uint8_t*)0x7fff001fecdc = t409;
    *(uint8_t*)0x7fff001fecdb = t410;
    *(uint8_t*)0x7fff001fecda = t411;
    *(uint8_t*)0x7fff001fecd9 = t412;
    *(uint64_t*)0x7fff001fecd8 = v3109;

    // 0x14224f298: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t413;
    *(uint8_t*)0x7fff001fed3e = t414;
    *(uint8_t*)0x7fff001fed3d = t415;
    *(uint8_t*)0x7fff001fed3c = t416;
    *(uint8_t*)0x7fff001fed3b = t417;
    *(uint8_t*)0x7fff001fed3a = t418;
    *(uint8_t*)0x7fff001fed39 = t419;
    *(uint64_t*)0x7fff001fed38 = v3122;

    // 0x14224f2a7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t420;
    *(uint8_t*)0x7fff001fedde = t421;
    *(uint8_t*)0x7fff001feddd = t422;
    *(uint8_t*)0x7fff001feddc = t423;
    *(uint8_t*)0x7fff001feddb = t424;
    *(uint8_t*)0x7fff001fedda = t425;
    *(uint8_t*)0x7fff001fedd9 = t426;
    *(uint64_t*)0x7fff001fedd8 = v3135;

    // 0x14224f2bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v3150;

    // 0x14224f2ca: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x81;
    *(uint8_t*)0x7fff001fed5e = 0x89;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0xdd;
    *(uint8_t*)0x7fff001fed5b = 0x9d;
    *(uint8_t*)0x7fff001fed5a = 0x6f;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x14224f2db: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecc7 = t406;
    *(uint8_t*)0x7fff001fecc6 = t407;
    *(uint8_t*)0x7fff001fecc5 = t408;
    *(uint8_t*)0x7fff001fecc4 = t409;
    *(uint8_t*)0x7fff001fecc3 = t410;
    *(uint8_t*)0x7fff001fecc2 = t411;
    *(uint8_t*)0x7fff001fecc1 = t412;
    *(uint64_t*)0x7fff001fecc0 = v3109;

    // 0x14224f313: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecc7 = t378;
    *(uint8_t*)0x7fff001fecc6 = t379;
    *(uint8_t*)0x7fff001fecc5 = t380;
    *(uint8_t*)0x7fff001fecc4 = t381;
    *(uint8_t*)0x7fff001fecc3 = t382;
    *(uint8_t*)0x7fff001fecc2 = t383;
    *(uint8_t*)0x7fff001fecc1 = t384;
    *(uint64_t*)0x7fff001fecc0 = v3031;

    // 0x14224f34b: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = t399;
    *(uint8_t*)0x7fff001fecc6 = t400;
    *(uint8_t*)0x7fff001fecc5 = t401;
    *(uint8_t*)0x7fff001fecc4 = t402;
    *(uint8_t*)0x7fff001fecc3 = t403;
    *(uint8_t*)0x7fff001fecc2 = t404;
    *(uint8_t*)0x7fff001fecc1 = t405;
    *(uint64_t*)0x7fff001fecc0 = v3096;

    // 0x14224f383: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fecc0 = v3018;

    // 0x14224f3bb: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecc7 = t385;
    *(uint8_t*)0x7fff001fecc6 = t386;
    *(uint8_t*)0x7fff001fecc5 = t387;
    *(uint8_t*)0x7fff001fecc4 = t388;
    *(uint8_t*)0x7fff001fecc3 = t389;
    *(uint8_t*)0x7fff001fecc2 = t390;
    *(uint8_t*)0x7fff001fecc1 = t391;
    *(uint64_t*)0x7fff001fecc0 = v3044;

    // 0x14224f420: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x14224f44b: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t441;
    *(uint8_t*)0x7fff001fecc6 = t442;
    *(uint8_t*)0x7fff001fecc5 = t443;
    *(uint8_t*)0x7fff001fecc4 = t444;
    *(uint8_t*)0x7fff001fecc3 = t445;
    *(uint8_t*)0x7fff001fecc2 = t446;
    *(uint8_t*)0x7fff001fecc1 = t447;
    *(uint64_t*)0x7fff001fecc0 = v3585;

    // 0x14224f4de: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t448;
    *(uint8_t*)0x7fff001fecc6 = t449;
    *(uint8_t*)0x7fff001fecc5 = t450;
    *(uint8_t*)0x7fff001fecc4 = t451;
    *(uint8_t*)0x7fff001fecc3 = t452;
    *(uint8_t*)0x7fff001fecc2 = t453;
    *(uint8_t*)0x7fff001fecc1 = t454;
    *(uint64_t*)0x7fff001fecc0 = v3747;

    // 0x14224f54e: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t455;
    *(uint8_t*)0x7fff001fecc6 = t456;
    *(uint8_t*)0x7fff001fecc5 = t457;
    *(uint8_t*)0x7fff001fecc4 = t458;
    *(uint8_t*)0x7fff001fecc3 = t459;
    *(uint8_t*)0x7fff001fecc2 = t460;
    *(uint8_t*)0x7fff001fecc1 = t461;
    *(uint64_t*)0x7fff001fecc0 = v3880;

    // 0x14224f586: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3646;

    // 0x14224f5a7: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x14224f5e9: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fecc7 = t462;
    *(uint8_t*)0x7fff001fecc6 = t463;
    *(uint8_t*)0x7fff001fecc5 = t464;
    *(uint8_t*)0x7fff001fecc4 = t465;
    *(uint8_t*)0x7fff001fecc3 = t466;
    *(uint8_t*)0x7fff001fecc2 = t467;
    *(uint8_t*)0x7fff001fecc1 = t468;
    *(uint64_t*)0x7fff001fecc0 = v4064;

    // 0x14224f607: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3919;

    // 0x14224f63b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x24;
    *(uint8_t*)0x7fff001fecee = 0x17;
    *(uint8_t*)0x7fff001feced = 0x19;
    *(uint8_t*)0x7fff001fecec = 0x25;
    *(uint8_t*)0x7fff001feceb = 0x31;
    *(uint8_t*)0x7fff001fecea = 0x42;
    *(uint8_t*)0x7fff001fece9 = 0x1c;
    *(uint64_t*)0x7fff001fece8 = v4152;

    // 0x14224f65f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2931;

    // 0x14224f678: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xb0;
    *(uint8_t*)0x7fff001fed4d = 0x32;
    *(uint8_t*)0x7fff001fed4c = 0xda;
    *(uint8_t*)0x7fff001fed4b = 0xfc;
    *(uint8_t*)0x7fff001fed4a = 0xea;
    *(uint8_t*)0x7fff001fed49 = 0x33;
    *(uint64_t*)0x7fff001fed48 = v4122;

    // 0x14224f69d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4271;

    // 0x14224f6a4: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fecc0 = v4214;

    // 0x14224f6fa: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2912;

    // 0x14224f701: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v4401;

    // 0x14224f74b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f752: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f791: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f797: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7a6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7b2: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f7e5: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x93;
    *(uint8_t*)0x7fff001fecfe = 0x8f;
    *(uint8_t*)0x7fff001fecfd = 0xf5;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint8_t*)0x7fff001fecfb = 0x43;
    *(uint8_t*)0x7fff001fecfa = 0xae;
    *(uint8_t*)0x7fff001fecf9 = 0xeb;
    *(uint64_t*)0x7fff001fecf8 = v4777;

    // 0x14224f92f: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5127;

    // 0x14224f943: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5144;

    // 0x14224f954: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x51;
    *(uint8_t*)0x7fff001fed9e = 0xb9;
    *(uint8_t*)0x7fff001fed9d = 0xa6;
    *(uint8_t*)0x7fff001fed9c = 0x32;
    *(uint8_t*)0x7fff001fed9b = 0xc7;
    *(uint8_t*)0x7fff001fed9a = 0x7;
    *(uint8_t*)0x7fff001fed99 = 0xc6;
    *(uint64_t*)0x7fff001fed98 = v5164;

    // 0x14224f95e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x51;
    *(uint8_t*)0x7fff001fecf6 = 0xb9;
    *(uint8_t*)0x7fff001fecf5 = 0xa6;
    *(uint8_t*)0x7fff001fecf4 = 0x32;
    *(uint8_t*)0x7fff001fecf3 = 0xc7;
    *(uint8_t*)0x7fff001fecf2 = 0x7;
    *(uint8_t*)0x7fff001fecf1 = 0xc6;
    *(uint64_t*)0x7fff001fecf0 = v5183;

    // 0x14224f969: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5202;

    // 0x14224f9b9: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224f9c1: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa03: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa0b: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa25: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14224fa3a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5539;

    // 0x14224fa70: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0xc2;
    *(uint8_t*)0x7fff001fed05 = 0x51;
    *(uint8_t*)0x7fff001fed04 = 0x8b;
    *(uint8_t*)0x7fff001fed03 = 0xda;
    *(uint8_t*)0x7fff001fed02 = 0xa0;
    *(uint8_t*)0x7fff001fed01 = 0x5b;
    *(uint64_t*)0x7fff001fed00 = v5612;

    // 0x14224fad8: mov qword ptr [rax + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5721;

    // 0x14224fb14: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x51;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0xa6;
    *(uint8_t*)0x7fff001fedac = 0x32;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0x7;
    *(uint8_t*)0x7fff001feda9 = 0xc6;
    *(uint64_t*)0x7fff001feda8 = v5795;

    // 0x14224fc12: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xcd;
    *(uint8_t*)0x7fff001fed1e = 0x78;
    *(uint8_t*)0x7fff001fed1d = 0x17;
    *(uint8_t*)0x7fff001fed1c = 0x3e;
    *(uint8_t*)0x7fff001fed1b = 0x6e;
    *(uint8_t*)0x7fff001fed1a = 0xc9;
    *(uint8_t*)0x7fff001fed19 = 0xa8;
    *(uint64_t*)0x7fff001fed18 = v6086;

    // 0x14224fcf0: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t469;
    *(uint8_t*)0x7fff001fed0e = t470;
    *(uint8_t*)0x7fff001fed0d = t471;
    *(uint8_t*)0x7fff001fed0c = t472;
    *(uint8_t*)0x7fff001fed0b = t473;
    *(uint8_t*)0x7fff001fed0a = t474;
    *(uint8_t*)0x7fff001fed09 = t475;
    *(uint64_t*)0x7fff001fed08 = v6343;

    // 0x14224fd49: cmp r11, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x14224fd8b: and ebx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x14224fd8e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t478;
    *(uint8_t*)0x7fff001fedee = t479;
    *(uint8_t*)0x7fff001feded = t480;
    *(uint8_t*)0x7fff001fedec = t481;
    *(uint8_t*)0x7fff001fedeb = t482;
    *(uint8_t*)0x7fff001fedea = t483;
    *(uint8_t*)0x7fff001fede9 = t484;
    *(uint64_t*)0x7fff001fede8 = v6530;

    // 0x14224fe65: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6788;

    // 0x14224fe87: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14224feb3: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6882;

    // 0x14224fec1: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x22;
    *(uint8_t*)0x7fff001fed26 = 0xa3;
    *(uint8_t*)0x7fff001fed25 = 0x51;
    *(uint8_t*)0x7fff001fed24 = 0x6e;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0xb0;
    *(uint8_t*)0x7fff001fed21 = 0xab;
    *(uint64_t*)0x7fff001fed20 = v6911;

    // 0x14224ffad: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7179;

    // 0x14224fff9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xea2771d07ed7f44a;

    // 0x142250029: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7331;

    // 0x142250119: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7615;

    // 0x142250172: cmp r15, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x14225017d: movzx ecx, bl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x142250180: and eax, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1422501e8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t489;
    *(uint8_t*)0x7fff001fed2e = t490;
    *(uint8_t*)0x7fff001fed2d = t491;
    *(uint8_t*)0x7fff001fed2c = t492;
    *(uint8_t*)0x7fff001fed2b = t493;
    *(uint8_t*)0x7fff001fed2a = t494;
    *(uint8_t*)0x7fff001fed29 = t495;
    *(uint64_t*)0x7fff001fed28 = v7753;

    // 0x1422501f2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t496;
    *(uint8_t*)0x7fff001fee1e = t497;
    *(uint8_t*)0x7fff001fee1d = t498;
    *(uint8_t*)0x7fff001fee1c = t499;
    *(uint8_t*)0x7fff001fee1b = t500;
    *(uint8_t*)0x7fff001fee1a = t501;
    *(uint8_t*)0x7fff001fee19 = t502;
    *(uint64_t*)0x7fff001fee18 = v7896;

    // 0x142250231: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t503;
    *(uint8_t*)0x7fff001fed8e = t504;
    *(uint8_t*)0x7fff001fed8d = t505;
    *(uint8_t*)0x7fff001fed8c = t506;
    *(uint8_t*)0x7fff001fed8b = t507;
    *(uint8_t*)0x7fff001fed8a = t508;
    *(uint8_t*)0x7fff001fed89 = t509;
    *(uint64_t*)0x7fff001fed88 = v7978;

    // 0x14225025b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7917;

    // 0x14225028d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
    *(uint64_t*)0x7fff001fedb8 = v8068;

    // 0x1422502ae: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xae;
    *(uint8_t*)0x7fff001fee06 = 0x46;
    *(uint8_t*)0x7fff001fee05 = 0x59;
    *(uint8_t*)0x7fff001fee04 = 0xcd;
    *(uint8_t*)0x7fff001fee03 = 0x38;
    *(uint8_t*)0x7fff001fee02 = 0xf8;
    *(uint8_t*)0x7fff001fee01 = 0x39;
    *(uint64_t*)0x7fff001fee00 = v8163;

    // 0x1422502d1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8184;

    // 0x1422502e9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v8244;

    // 0x1422502fa: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t524;
    *(uint8_t*)0x7fff001fed86 = t525;
    *(uint8_t*)0x7fff001fed85 = t526;
    *(uint8_t*)0x7fff001fed84 = t527;
    *(uint8_t*)0x7fff001fed83 = t528;
    *(uint8_t*)0x7fff001fed82 = t529;
    *(uint8_t*)0x7fff001fed81 = t530;
    *(uint64_t*)0x7fff001fed80 = v8277;

    // 0x142250366: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v7976;

    // 0x142250371: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t538;
    *(uint8_t*)0x7fff001fedb6 = t539;
    *(uint8_t*)0x7fff001fedb5 = t540;
    *(uint8_t*)0x7fff001fedb4 = t541;
    *(uint8_t*)0x7fff001fedb3 = t542;
    *(uint8_t*)0x7fff001fedb2 = t543;
    *(uint8_t*)0x7fff001fedb1 = t544;
    *(uint64_t*)0x7fff001fedb0 = v8394;

    // 0x142250382: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x4c;
    *(uint8_t*)0x7fff001feda6 = 0xa3;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0xaf;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x34;
    *(uint64_t*)0x7fff001feda0 = v8415;

    // 0x1422503a3: or eax, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x1422503a6: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t545;

    // 0x1422503c6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t546;
    *(uint8_t*)0x7fff001fed76 = t547;
    *(uint8_t*)0x7fff001fed75 = t548;
    *(uint8_t*)0x7fff001fed74 = t549;
    *(uint8_t*)0x7fff001fed73 = t550;
    *(uint8_t*)0x7fff001fed72 = t551;
    *(uint8_t*)0x7fff001fed71 = t552;
    *(uint64_t*)0x7fff001fed70 = v8492;

    // 0x1422503d4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v8519;

    // 0x1422503e5: and ebx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x142250406: lea r10d, [rax + rdx]
    *(bytes<0>*)<sym> = t561;

    // 0x14225040a: or eax, edx
    *(bytes<0>*)<sym> = t561;

    // 0x14225040e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x142250416: cmp edi, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x14225041b: add r10d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x142250421: and ebx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x142250424: sub r10d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x142250427: sub r10d, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x14225042a: and r9d, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x142250438: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t568;
    *(uint8_t*)0x7fff001fed96 = t569;
    *(uint8_t*)0x7fff001fed95 = t570;
    *(uint8_t*)0x7fff001fed94 = t571;
    *(uint8_t*)0x7fff001fed93 = t572;
    *(uint8_t*)0x7fff001fed92 = t573;
    *(uint8_t*)0x7fff001fed91 = t574;
    *(uint64_t*)0x7fff001fed90 = v8695;

    // 0x142250449: cmp r13d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x142250461: movdqu xmmword ptr [r13 + r12], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0xc5;
    *(uint8_t*)0x7fff001fecc6 = 0xf7;
    *(uint8_t*)0x7fff001fecc5 = 0x4e;
    *(uint8_t*)0x7fff001fecc4 = 0xa5;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x85;
    *(uint8_t*)0x7fff001fecc1 = 0x89;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffffc5f74ea50085899e;

    // 0x142250468: add edx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x14225046a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t577;

    // 0x142250479: cmp r9d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x142250487: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v8804;

    // 0x14225048a: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v8128;

    // 0x142250492: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v8828;

    // 0x14225049d: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t600;
    *(uint8_t*)0x7fff001fee8e = t601;
    *(uint8_t*)0x7fff001fee8d = t602;
    *(uint8_t*)0x7fff001fee8c = t603;
    *(uint8_t*)0x7fff001fee8b = t604;
    *(uint8_t*)0x7fff001fee8a = t605;
    *(uint8_t*)0x7fff001fee89 = t606;
    *(uint64_t*)0x7fff001fee88 = v8841;

    // 0x1422504a8: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v8854;

    // 0x1422504b3: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
    *(uint64_t*)0x7fff001feec8 = v8867;

    // 0x1422504be: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t621;
    *(uint8_t*)0x7fff001feeee = t622;
    *(uint8_t*)0x7fff001feeed = t623;
    *(uint8_t*)0x7fff001feeec = t624;
    *(uint8_t*)0x7fff001feeeb = t625;
    *(uint8_t*)0x7fff001feeea = t626;
    *(uint8_t*)0x7fff001feee9 = t627;
    *(uint64_t*)0x7fff001feee8 = v8880;

    // 0x1422504c8: add eax, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1422504ca: neg eax
    *(bytes<0>*)<sym> = t629;

    // 0x1422504cc: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t630;

    // 0x142250502: movzx eax, r11b
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x142250539: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t633;
    *(uint8_t*)0x7fff001fef2e = t634;
    *(uint8_t*)0x7fff001fef2d = t635;
    *(uint8_t*)0x7fff001fef2c = t636;
    *(uint8_t*)0x7fff001fef2b = t637;
    *(uint8_t*)0x7fff001fef2a = t638;
    *(uint8_t*)0x7fff001fef29 = t639;
    *(uint64_t*)0x7fff001fef28 = v9052;

    // 0x1422505d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9183;

    // 0x142250690: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t640;
    *(uint8_t*)0x7fff001fef36 = t641;
    *(uint8_t*)0x7fff001fef35 = t642;
    *(uint8_t*)0x7fff001fef34 = t643;
    *(uint8_t*)0x7fff001fef33 = t644;
    *(uint8_t*)0x7fff001fef32 = t645;
    *(uint8_t*)0x7fff001fef31 = t646;
    *(uint64_t*)0x7fff001fef30 = v9385;

    // 0x1422506c2: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t647;
    *(uint8_t*)0x7fff001fef3e = t648;
    *(uint8_t*)0x7fff001fef3d = t649;
    *(uint8_t*)0x7fff001fef3c = t650;
    *(uint8_t*)0x7fff001fef3b = t651;
    *(uint8_t*)0x7fff001fef3a = t652;
    *(uint8_t*)0x7fff001fef39 = t653;
    *(uint64_t*)0x7fff001fef38 = v9444;

    // 0x14225070f: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t654;
    *(uint8_t*)0x7fff001fef46 = t655;
    *(uint8_t*)0x7fff001fef45 = t656;
    *(uint8_t*)0x7fff001fef44 = t657;
    *(uint8_t*)0x7fff001fef43 = t658;
    *(uint8_t*)0x7fff001fef42 = t659;
    *(uint8_t*)0x7fff001fef41 = t660;
    *(uint64_t*)0x7fff001fef40 = v9541;

    // 0x142250768: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t661;
    *(uint8_t*)0x7fff001fef66 = t662;
    *(uint8_t*)0x7fff001fef65 = t663;
    *(uint8_t*)0x7fff001fef64 = t664;
    *(uint8_t*)0x7fff001fef63 = t665;
    *(uint8_t*)0x7fff001fef62 = t666;
    *(uint8_t*)0x7fff001fef61 = t667;
    *(uint64_t*)0x7fff001fef60 = v9624;

    // 0x142250790: mov qword ptr [rcx + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v9677;

    // 0x1422507af: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v9714;

    // 0x1404983c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x1404983cb;

    // 0x1404983d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x1404983d7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t682;
    *(uint8_t*)0x7fff001feff6 = t683;
    *(uint8_t*)0x7fff001feff5 = t684;
    *(uint8_t*)0x7fff001feff4 = t685;
    *(uint8_t*)0x7fff001feff3 = t686;
    *(uint8_t*)0x7fff001feff2 = t687;
    *(uint8_t*)0x7fff001feff1 = t688;
    *(uint64_t*)0x7fff001feff0 = v9905;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t689;
    *(uint8_t*)0x7fff001fefee = t690;
    *(uint8_t*)0x7fff001fefed = t691;
    *(uint8_t*)0x7fff001fefec = t692;
    *(uint8_t*)0x7fff001fefeb = t693;
    *(uint8_t*)0x7fff001fefea = t694;
    *(uint8_t*)0x7fff001fefe9 = t695;
    *(uint64_t*)0x7fff001fefe8 = v9913;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v9945;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t703;
    *(uint8_t*)0x7fff001fefde = t704;
    *(uint8_t*)0x7fff001fefdd = t705;
    *(uint8_t*)0x7fff001fefdc = t706;
    *(uint8_t*)0x7fff001fefdb = t707;
    *(uint8_t*)0x7fff001fefda = t708;
    *(uint8_t*)0x7fff001fefd9 = t709;
    *(uint64_t*)0x7fff001fefd8 = v9943;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;
```
