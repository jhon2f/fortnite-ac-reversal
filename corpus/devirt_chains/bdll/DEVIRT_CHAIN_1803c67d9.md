# Devirtualized pseudocode — chain bdll_1803c67d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c67d9` |
| seed | `0xf33f9f817b5355ac` |
| insns_emulated | `4000` |
| expected_insns | `808` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x963de34e9aad7607` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1552 |
| raw mem_writes | 6448 |
| stmts after lifting | 3542 |
| constant-only writes before fold | 1920 |
| constant-only writes after fold  | 1920 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1453 |
| CSE duplicate RHS avoided | 113 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x963de34e9aad644d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x963de34e9aad7609
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = (v2916 + v2816)
    t5 = zext<?>(v3541)
    t6 = (v4816 - v3516)
    t7 = (v4826 + v4818)
    t8 = (v4893 - v4878)
    t9 = (v4909 + v4901)
   t10 = (v4828 - v4878)
   t11 = (v4878 + v3516)
   t12 = (v4957 + v4949)
   t13 = (v4990 - v4992)
   t14 = (v5012 - v5019)
   t15 = (v5029 + v5021)
   t16 = (v5068 - v5019)
   t17 = (v5180 ^ v4992)
   t18 = (v5195 - v5197)
   t19 = (v5188 - v5213)
   t20 = (v5235 - v5213)
   t21 = (v5258 + v5250)
   t22 = zext<?>(v5284)
   t23 = (v5285 - v5213)
   t24 = (v5406 - v5399)
   t25 = (v5416 + v5408)
   t26 = (v5428 + v5476)
   t27 = (v5581 ^ v5573)
   t28 = -(v5583)
   t29 = (v5633 + v5645)
   t30 = (v6414 - v6446)
   t31 = (v6448 + v6439)
   t32 = (v5635 - v5645)
   t33 = (v6950 * v6948)
   t34 = (v6956 >> 0x20)
   t35 = (v6965 >> 0x3c)
   t36 = (v6958 >> (zext<64>(extract<7:0>(v6967)) & 0x3f))
   t37 = (v6974 ^ v6952)
   t38 = (v6981 * v6948)
   t39 = (v6988 ^ v6848)
   t40 = (v6999 * v6992)
   t41 = (v7005 ^ v7001)
   t42 = (v7014 * v6992)
   t43 = (v7020 ^ v7016)
   t44 = (v7029 * v6992)
   t45 = (v7035 ^ v7031)
   t46 = (v7044 * v6992)
   t47 = (v7050 ^ v7046)
   t48 = (v7069 * v6946)
   t49 = extract<127:64>((zext<?>(v7069) * zext<?>(v6946)))
   t50 = extract<63:0>(bvudiv(concat(v7072, v7071), zext<?>(v7037)))
   t51 = extract<63:0>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
   t52 = (v7089 * v6946)
   t53 = extract<127:64>((zext<?>(v7089) * zext<?>(v6946)))
   t54 = (v7108 >> (zext<64>(extract<7:0>(v7007)) & 0x3f))
   t55 = extract<63:0>(bvudiv(concat(v7117, v7091), zext<?>(v7037)))
   t56 = extract<63:0>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
   t57 = zext<?>(v7192)
   t58 = (v8010 ^ v8008)
   t59 = (v8012 * v8008)
   t60 = (v8023 >> 0x3c)
   t61 = (v8032 >> 0x20)
   t62 = (v8034 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
   t63 = (v8043 ^ v8019)
   t64 = (v8060 * v8008)
   t65 = (v8075 ^ v8073)
   t66 = (v8079 * v8073)
   t67 = (v8090 >> 0x3c)
   t68 = (v8099 >> 0x20)
   t69 = (v8101 >> (zext<64>(extract<7:0>(v8092)) & 0x3f))
   t70 = (v8108 ^ v8086)
   t71 = (v7900 ^ v8122)
   t72 = (v8124 * v8122)
   t73 = (v8135 >> 0x3c)
   t74 = (v8144 >> 0x20)
   t75 = (v8146 >> (zext<64>(extract<7:0>(v8137)) & 0x3f))
   t76 = (v8115 * v8073)
   t77 = (v8153 ^ v8131)
   t78 = (v8164 * v8122)
   t79 = (v8171 ^ v8160)
   t80 = (v8184 ^ v8182)
   t81 = (v8186 * v8182)
   t82 = (v8197 >> 0x3c)
   t83 = (v8206 >> 0x20)
   t84 = (v8208 >> (zext<64>(extract<7:0>(v8199)) & 0x3f))
   t85 = (v8222 ^ v8175)
   t86 = (v8215 ^ v8193)
   t87 = (v8231 * v8182)
   t88 = (v8238 ^ v8160)
   t89 = (v8249 ^ v8242)
   t90 = (v8314 + v8306)
   t91 = (v8306 + v7146)
   t92 = (v8071 ^ v8160)
   t93 = (v8391 + v8373)
   t94 = (v8251 | v8224)
   t95 = concat(0x0, ((v8413 == 1) ? 0x1 : 0x0))
   t96 = (v8419 ^ v8417)
   t97 = (v8421 * v8417)
   t98 = (v8432 >> 0x3c)
   t99 = (v8441 >> 0x20)
  t100 = (v8443 >> (zext<64>(extract<7:0>(v8434)) & 0x3f))
  t101 = (v8450 ^ v8428)
  t102 = (v8457 * v8417)
  t103 = (v8464 ^ v8160)
  t104 = concat(0x0, ((v8483 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v8489)
  t106 = (v8393 * v8490)
  t107 = (v8533 ^ v8531)
  t108 = (v8535 * v8531)
  t109 = (v8546 >> 0x3c)
  t110 = (v8555 >> 0x20)
  t111 = (v8557 >> (zext<64>(extract<7:0>(v8548)) & 0x3f))
  t112 = (v8564 ^ v8542)
  t113 = (v8571 * v8531)
  t114 = (v8584 ^ v8582)
  t115 = (v8586 * v8582)
  t116 = (v8597 >> 0x3c)
  t117 = (v8606 >> 0x20)
  t118 = (v8608 >> (zext<64>(extract<7:0>(v8599)) & 0x3f))
  t119 = (v8615 ^ v8593)
  t120 = (v8622 * v8582)
  t121 = (v8578 ^ v8629)
  t122 = (v8640 ^ v8633)
  t123 = (v8651 ^ v8649)
  t124 = (v8653 * v8649)
  t125 = (v8664 >> 0x3c)
  t126 = (v8673 >> 0x20)
  t127 = (v8675 >> (zext<64>(extract<7:0>(v8666)) & 0x3f))
  t128 = (v8682 ^ v8660)
  t129 = (v8689 * v8649)
  t130 = (v8696 ^ v8629)
  t131 = (v8707 ^ v8700)
  t132 = (v8736 - v8508)
  t133 = (v8709 | v8642)
  t134 = concat(0x0, ((v8755 == 1) ? 0x1 : 0x0))
  t135 = (v8761 ^ v8759)
  t136 = (v8763 * v8759)
  t137 = (v8774 >> 0x3c)
  t138 = (v8783 >> 0x20)
  t139 = (v8785 >> (zext<64>(extract<7:0>(v8776)) & 0x3f))
  t140 = (v8792 ^ v8770)
  t141 = (v8799 * v8759)
  t142 = (v8806 ^ v8629)
  t143 = concat(0x0, ((v8839 == 1) ? 0x1 : 0x0))
  t144 = (v8847 ^ v8845)
  t145 = (v8849 * v8845)
  t146 = (v8860 >> 0x3c)
  t147 = (v8869 >> 0x20)
  t148 = (v8871 >> (zext<64>(extract<7:0>(v8862)) & 0x3f))
  t149 = (v8878 ^ v8856)
  t150 = (v8905 * v8845)
  t151 = (v8912 ^ v8629)
  t152 = (v8942 - v8934)
  t153 = (v8952 + v8944)
  t154 = concat(extract<63:8>(v8817), 0x0)
  t155 = (v9002 ^ v9000)
  t156 = (v9004 * v9000)
  t157 = (v9015 >> 0x3c)
  t158 = (v9024 >> 0x20)
  t159 = (v9026 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t160 = (v9033 ^ v9011)
  t161 = (v9049 ^ v9047)
  t162 = (v9051 * v9047)
  t163 = (v9062 >> 0x3c)
  t164 = (v9071 >> 0x20)
  t165 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t166 = (v9040 * v9000)
  t167 = (v9080 ^ v9058)
  t168 = (v9091 * v9047)
  t169 = (v9098 ^ v9087)
  t170 = (v9111 ^ v9109)
  t171 = (v9115 * v9109)
  t172 = (v9126 >> 0x3c)
  t173 = (v9135 >> 0x20)
  t174 = (v9137 >> (zext<64>(extract<7:0>(v9128)) & 0x3f))
  t175 = (v9151 ^ v9102)
  t176 = (v9144 ^ v9122)
  t177 = (v9160 * v9109)
  t178 = (v9167 ^ v9087)
  t179 = (v9178 ^ v9171)
  t180 = (v9198 - v8992)
  t181 = (v9180 | v9153)
  t182 = zext<?>(v9319)
  t183 = concat(0x6b35f8, ((v9230 == 1) ? 0x1 : 0x0))
  t184 = (v9391 ^ v9378)
  t185 = (v9393 * v9378)
  t186 = (v9404 >> 0x3c)
  t187 = (v9413 >> 0x20)
  t188 = (v9415 >> (zext<64>(extract<7:0>(v9406)) & 0x3f))
  t189 = (v9422 ^ v9400)
  t190 = (v9433 * v9378)
  t191 = (v9440 ^ v9087)
  t192 = (v9458 ^ v9451)
  t193 = concat(0x0, ((v9465 == 1) ? 0x1 : 0x0))
  t194 = (v9506 ^ v9504)
  t195 = (v9508 * v9504)
  t196 = (v9519 >> 0x3c)
  t197 = (v9528 >> 0x20)
  t198 = (v9530 >> (zext<64>(extract<7:0>(v9521)) & 0x3f))
  t199 = (v9537 ^ v9515)
  t200 = (v9544 * v9504)
  t201 = (v9551 ^ v9087)
  t202 = (v9573 - v8992)
  t203 = (v9591 + v9583)
  t204 = (v9824 - v9816)
  t205 = (v10006 - v8992)
  t206 = (v10040 + v10032)
  t207 = (v9816 + v9254)
  t208 = (v10066 + v10058)
  t209 = -(v10188)
  t210 = (v10188 - v10210)
  t211 = -(v10210)
  t212 = (v10264 - v10266)
  t213 = -(v10266)
  t214 = zext<?>(v10335)
  t215 = -(v10336)
  t216 = (v10370 | v9225)
  t217 = concat(0x7fff001fee, ((v10377 == 0) ? 0x1 : 0x0))
  t218 = concat(0x7fff001fee, (((v10377 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(0x7fff001fee, ((((v10377 == 0) ? 0x1 : 0x0) | 0x1) & 0x25))
  t220 = zext<?>(v10457)
  t221 = (v10460 * v10342)
  t222 = (v10471 << 0x20)
  t223 = (v10501 >> 0xa)
  t224 = zext<?>(v10510)
  t225 = zext<?>(v10518)
  t226 = zext<?>(v10521)
  t227 = zext<?>(v10529)
  t228 = zext<?>(v10537)
  t229 = (v10467 + v10336)
  t230 = (v10491 & v10553)
  t231 = zext<?>(v10595)
  t232 = (v10493 & v10553)
  t233 = (v10619 << 0x2a)
  t234 = (v10642 | v10604)
  t235 = (v10658 & v10656)
  t236 = (v10649 >> 0x1c)
  t237 = (v10667 & v10656)
  t238 = (v10660 * 0xdedbb38)
  t239 = (v10685 << 0x1c)
  t240 = (v10674 * 0x67b16cf)
  t241 = (v10698 << 0x1c)
  t242 = (v10660 * 0x67b16cf)
  t243 = (v10700 + v10707)
  t244 = (v10711 + v10687)
  t245 = (v10719 & v10729)
  t246 = (v10729 & v10721)
  t247 = (v10745 & v10721)
  t248 = (v10747 + v10747)
  t249 = (v10721 + v10762)
  t250 = (v10764 - v10754)
  t251 = zext<?>(v10782)
  t252 = zext<?>(v10790)
  t253 = zext<?>(v10798)
  t254 = zext<?>(v10803)
  t255 = zext<?>(v10806)
  t256 = zext<?>(v10815)
  t257 = zext<?>(v10820)
  t258 = (v10694 >> 0x1c)
  t259 = zext<?>(v10836)
  t260 = (v10681 >> 0x1c)
  t261 = zext<?>(v10852)
  t262 = (v10772 & v10553)
  t263 = (v10868 >> 0x2a)
  t264 = concat(0x0, (((~(v10886) & ~(v10890)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v10902)
  t266 = (v10738 >> 0x29)
  t267 = zext<?>(v10920)
  t268 = zext<?>(v10928)
  t269 = zext<?>(v10936)
  t270 = zext<?>(v10944)
  t271 = zext<?>(v10962)
  t272 = (v10774 & v10553)
  t273 = zext<?>(v10986)
  t274 = zext<?>(v10995)
  t275 = (v10996 << 0x2a)
  t276 = (v11004 | v10971)
  t277 = (v11027 - v11011)
  t278 = (v11060 * v11062)
  t279 = (v11062 - v11068)
  t280 = (v11064 - v11068)
  t281 = (v11114 * v11116)
  t282 = (v11122 + v11118)
  t283 = (v11136 + v11144)
  t284 = (v11160 + v11152)
  t285 = (v11233 + v11231)
  t286 = (v11237 - v11235)
  t287 = (v11251 - v11231)
  t288 = (v11269 + v11261)
  t289 = (v11299 - v11291)
  t290 = (v11309 + v11291)
  t291 = (v11346 - v11344)
  t292 = (v11356 + v11348)
  t293 = (v11344 + v11233)
  t294 = (v11376 + v11374)
  t295 = (v11411 * v11409)
  t296 = (v11409 + v11417)
  t297 = (v11445 + v11437)
  t298 = (v11459 + v11144)
  t299 = (v11413 + v7887)
  t300 = (v11535 + v11527)
  t301 = (v11537 + v10091)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2247)
  t359 = extract<55:48>(v2247)
  t360 = extract<47:40>(v2247)
  t361 = extract<39:32>(v2247)
  t362 = extract<31:24>(v2247)
  t363 = extract<23:16>(v2247)
  t364 = extract<15:8>(v2247)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2792)
  t387 = extract<55:48>(v2792)
  t388 = extract<47:40>(v2792)
  t389 = extract<39:32>(v2792)
  t390 = extract<31:24>(v2792)
  t391 = extract<23:16>(v2792)
  t392 = extract<15:8>(v2792)
  t393 = extract<63:56>(v2920)
  t394 = extract<55:48>(v2920)
  t395 = extract<47:40>(v2920)
  t396 = extract<39:32>(v2920)
  t397 = extract<31:24>(v2920)
  t398 = extract<23:16>(v2920)
  t399 = extract<15:8>(v2920)
  t400 = (0xf64ee553 * extract<31:0>(v2057))
  t401 = extract<63:56>(v3542)
  t402 = extract<55:48>(v3542)
  t403 = extract<47:40>(v3542)
  t404 = extract<39:32>(v3542)
  t405 = extract<31:24>(v3541)
  t406 = extract<23:16>(v3541)
  t407 = extract<15:8>(v3541)
  t408 = extract<63:56>(v4971)
  t409 = extract<55:48>(v4971)
  t410 = extract<47:40>(v4971)
  t411 = extract<39:32>(v4971)
  t412 = extract<31:24>(v4971)
  t413 = extract<23:16>(v4971)
  t414 = extract<15:8>(v4971)
  t415 = extract<31:0>(v2792)
  t416 = extract<63:56>(v5480)
  t417 = extract<55:48>(v5480)
  t418 = extract<47:40>(v5480)
  t419 = extract<39:32>(v5480)
  t420 = extract<31:24>(v5480)
  t421 = extract<23:16>(v5480)
  t422 = extract<15:8>(v5480)
  t423 = extract<63:56>(v5645)
  t424 = extract<55:48>(v5645)
  t425 = extract<47:40>(v5645)
  t426 = extract<39:32>(v5645)
  t427 = extract<31:24>(v5645)
  t428 = extract<23:16>(v5645)
  t429 = extract<15:8>(v5645)
  t430 = extract<63:56>(v5660)
  t431 = extract<55:48>(v5660)
  t432 = extract<47:40>(v5660)
  t433 = extract<39:32>(v5660)
  t434 = extract<31:24>(v5660)
  t435 = extract<23:16>(v5660)
  t436 = extract<15:8>(v5660)
  t437 = extract<63:56>(v6345)
  t438 = extract<55:48>(v6345)
  t439 = extract<47:40>(v6345)
  t440 = extract<39:32>(v6345)
  t441 = extract<31:24>(v6345)
  t442 = extract<23:16>(v6345)
  t443 = extract<15:8>(v6345)
  t444 = extract<63:56>(v5159)
  t445 = extract<55:48>(v5159)
  t446 = extract<47:40>(v5159)
  t447 = extract<39:32>(v5159)
  t448 = extract<31:24>(v5159)
  t449 = extract<23:16>(v5159)
  t450 = extract<15:8>(v5159)
  t451 = extract<63:56>(v5389)
  t452 = extract<55:48>(v5389)
  t453 = extract<47:40>(v5389)
  t454 = extract<39:32>(v5389)
  t455 = extract<31:24>(v5389)
  t456 = extract<23:16>(v5389)
  t457 = extract<15:8>(v5389)
  t458 = extract<63:56>(v6380)
  t459 = extract<55:48>(v6380)
  t460 = extract<47:40>(v6380)
  t461 = extract<39:32>(v6380)
  t462 = extract<31:24>(v6380)
  t463 = extract<23:16>(v6380)
  t464 = extract<15:8>(v6380)
  t465 = extract<63:56>(v6500)
  t466 = extract<55:48>(v6500)
  t467 = extract<47:40>(v6500)
  t468 = extract<39:32>(v6500)
  t469 = extract<31:24>(v6500)
  t470 = extract<23:16>(v6500)
  t471 = extract<15:8>(v6500)
  t472 = extract<63:56>(v6874)
  t473 = extract<55:48>(v6874)
  t474 = extract<47:40>(v6874)
  t475 = extract<39:32>(v6874)
  t476 = extract<31:24>(v6874)
  t477 = extract<23:16>(v6874)
  t478 = extract<15:8>(v6874)
  t479 = extract<63:56>(v6832)
  t480 = extract<55:48>(v6832)
  t481 = extract<47:40>(v6832)
  t482 = extract<39:32>(v6832)
  t483 = extract<31:24>(v6832)
  t484 = extract<23:16>(v6832)
  t485 = extract<15:8>(v6832)
  t486 = extract<63:56>(v6866)
  t487 = extract<55:48>(v6866)
  t488 = extract<47:40>(v6866)
  t489 = extract<39:32>(v6866)
  t490 = extract<31:24>(v6866)
  t491 = extract<23:16>(v6866)
  t492 = extract<15:8>(v6866)
  t493 = (v7022 & v7007)
  t494 = (v7022 - v7052)
  t495 = extract<63:56>(v7146)
  t496 = extract<55:48>(v7146)
  t497 = extract<47:40>(v7146)
  t498 = extract<39:32>(v7146)
  t499 = extract<31:24>(v7146)
  t500 = extract<23:16>(v7146)
  t501 = extract<15:8>(v7146)
  t502 = extract<63:56>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t503 = extract<55:48>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t504 = extract<47:40>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t505 = extract<39:32>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t506 = extract<31:24>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t507 = extract<23:16>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t508 = extract<15:8>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t509 = extract<63:56>(zext<?>(v7192))
  t510 = extract<55:48>(zext<?>(v7192))
  t511 = extract<47:40>(zext<?>(v7192))
  t512 = extract<39:32>(zext<?>(v7192))
  t513 = extract<31:24>(zext<?>(v7192))
  t514 = extract<23:16>(zext<?>(v7192))
  t515 = extract<15:8>(v7192)
  t516 = extract<63:56>(v7204)
  t517 = extract<55:48>(v7204)
  t518 = extract<47:40>(v7204)
  t519 = extract<39:32>(v7204)
  t520 = extract<31:24>(v7204)
  t521 = extract<23:16>(v7204)
  t522 = extract<63:56>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t523 = extract<55:48>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t524 = extract<47:40>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t525 = extract<39:32>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t526 = extract<31:24>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t527 = extract<23:16>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t528 = extract<15:8>(bvurem(concat(v7117, v7091), zext<?>(v7037)))
  t529 = extract<63:56>(v7143)
  t530 = extract<55:48>(v7143)
  t531 = extract<47:40>(v7143)
  t532 = extract<39:32>(v7143)
  t533 = extract<31:24>(v7143)
  t534 = extract<23:16>(v7143)
  t535 = extract<15:8>(v7143)
  t536 = extract<63:56>(v7007)
  t537 = extract<55:48>(v7007)
  t538 = extract<47:40>(v7007)
  t539 = extract<39:32>(v7007)
  t540 = extract<31:24>(v7007)
  t541 = extract<23:16>(v7007)
  t542 = extract<15:8>(v7007)
  t543 = extract<63:56>(v7037)
  t544 = extract<55:48>(v7037)
  t545 = extract<47:40>(v7037)
  t546 = extract<39:32>(v7037)
  t547 = extract<31:24>(v7037)
  t548 = extract<23:16>(v7037)
  t549 = extract<15:8>(v7037)
  t550 = extract<63:56>(v6854)
  t551 = extract<55:48>(v6854)
  t552 = extract<47:40>(v6854)
  t553 = extract<39:32>(v6854)
  t554 = extract<31:24>(v6854)
  t555 = extract<23:16>(v6854)
  t556 = extract<15:8>(v6854)
  t557 = extract<63:56>(v6858)
  t558 = extract<55:48>(v6858)
  t559 = extract<47:40>(v6858)
  t560 = extract<39:32>(v6858)
  t561 = extract<31:24>(v6858)
  t562 = extract<23:16>(v6858)
  t563 = extract<15:8>(v6858)
  t564 = extract<63:56>(v7342)
  t565 = extract<55:48>(v7342)
  t566 = extract<47:40>(v7342)
  t567 = extract<39:32>(v7342)
  t568 = extract<31:24>(v7342)
  t569 = extract<23:16>(v7342)
  t570 = extract<15:8>(v7342)
  t571 = extract<63:56>(v7149)
  t572 = extract<55:48>(v7149)
  t573 = extract<47:40>(v7149)
  t574 = extract<39:32>(v7149)
  t575 = extract<31:24>(v7149)
  t576 = extract<23:16>(v7149)
  t577 = extract<15:8>(v7149)
  t578 = extract<63:56>(v6878)
  t579 = extract<55:48>(v6878)
  t580 = extract<47:40>(v6878)
  t581 = extract<39:32>(v6878)
  t582 = extract<31:24>(v6878)
  t583 = extract<23:16>(v6878)
  t584 = extract<15:8>(v6878)
  t585 = extract<63:56>(v6888)
  t586 = extract<55:48>(v6888)
  t587 = extract<47:40>(v6888)
  t588 = extract<39:32>(v6888)
  t589 = extract<31:24>(v6888)
  t590 = extract<23:16>(v6888)
  t591 = extract<15:8>(v6888)
  t592 = extract<63:56>(v7138)
  t593 = extract<55:48>(v7138)
  t594 = extract<47:40>(v7138)
  t595 = extract<39:32>(v7138)
  t596 = extract<31:24>(v7138)
  t597 = extract<23:16>(v7138)
  t598 = extract<15:8>(v7138)
  t599 = extract<63:56>(v8316)
  t600 = extract<55:48>(v8316)
  t601 = extract<47:40>(v8316)
  t602 = extract<39:32>(v8316)
  t603 = extract<31:24>(v8316)
  t604 = extract<23:16>(v8316)
  t605 = extract<15:8>(v8316)
  t606 = extract<63:56>(v8335)
  t607 = extract<55:48>(v8335)
  t608 = extract<47:40>(v8335)
  t609 = extract<39:32>(v8335)
  t610 = extract<31:24>(v8335)
  t611 = extract<23:16>(v8335)
  t612 = extract<15:8>(v8335)
  t613 = extract<63:56>(v8373)
  t614 = extract<55:48>(v8373)
  t615 = extract<47:40>(v8373)
  t616 = extract<39:32>(v8373)
  t617 = extract<31:24>(v8373)
  t618 = extract<23:16>(v8373)
  t619 = extract<15:8>(v8373)
  t620 = (v8468 - v8475)
  t621 = (extract<31:0>(v8487) & extract<31:0>(v8415))
  t622 = extract<63:56>(v8490)
  t623 = extract<55:48>(v8490)
  t624 = extract<47:40>(v8490)
  t625 = extract<39:32>(v8490)
  t626 = extract<31:24>(v8489)
  t627 = extract<23:16>(v8489)
  t628 = extract<15:8>(v8489)
  t629 = (v8817 - v8824)
  t630 = extract<63:56>(v8916)
  t631 = extract<55:48>(v8916)
  t632 = extract<47:40>(v8916)
  t633 = extract<39:32>(v8916)
  t634 = extract<31:24>(v8916)
  t635 = extract<23:16>(v8916)
  t636 = extract<15:8>(v8916)
  t637 = extract<63:56>(v9225)
  t638 = extract<55:48>(v9225)
  t639 = extract<47:40>(v9225)
  t640 = extract<39:32>(v9225)
  t641 = extract<31:24>(v9225)
  t642 = extract<23:16>(v9225)
  t643 = extract<15:8>(v9225)
  t644 = extract<63:56>(v9267)
  t645 = extract<55:48>(v9267)
  t646 = extract<47:40>(v9267)
  t647 = extract<39:32>(v9267)
  t648 = extract<31:24>(v9267)
  t649 = extract<23:16>(v9267)
  t650 = extract<15:8>(v9267)
  t651 = extract<63:56>(v9280)
  t652 = extract<55:48>(v9280)
  t653 = extract<47:40>(v9280)
  t654 = extract<39:32>(v9280)
  t655 = extract<31:24>(v9280)
  t656 = extract<23:16>(v9280)
  t657 = extract<15:8>(v9280)
  t658 = extract<63:56>(v9293)
  t659 = extract<55:48>(v9293)
  t660 = extract<47:40>(v9293)
  t661 = extract<39:32>(v9293)
  t662 = extract<31:24>(v9293)
  t663 = extract<23:16>(v9293)
  t664 = extract<15:8>(v9293)
  t665 = extract<31:0>(v7149)
  t666 = extract<63:56>(v9320)
  t667 = extract<55:48>(v9320)
  t668 = extract<47:40>(v9320)
  t669 = extract<39:32>(v9320)
  t670 = extract<63:56>(v9333)
  t671 = extract<55:48>(v9333)
  t672 = extract<47:40>(v9333)
  t673 = extract<39:32>(v9333)
  t674 = extract<31:24>(v9333)
  t675 = extract<23:16>(v9333)
  t676 = extract<15:8>(v9333)
  t677 = extract<63:56>(v9460)
  t678 = extract<55:48>(v9460)
  t679 = extract<47:40>(v9460)
  t680 = extract<39:32>(v9460)
  t681 = extract<31:24>(v9460)
  t682 = extract<23:16>(v9460)
  t683 = extract<15:8>(v9460)
  t684 = extract<63:56>(v9555)
  t685 = extract<55:48>(v9555)
  t686 = extract<47:40>(v9555)
  t687 = extract<39:32>(v9555)
  t688 = extract<31:24>(v9555)
  t689 = extract<23:16>(v9555)
  t690 = extract<15:8>(v9555)
  t691 = extract<63:56>(v10091)
  t692 = extract<55:48>(v10091)
  t693 = extract<47:40>(v10091)
  t694 = extract<39:32>(v10091)
  t695 = extract<31:24>(v10091)
  t696 = extract<23:16>(v10091)
  t697 = extract<15:8>(v10091)
  t698 = extract<31:0>(bvurem(concat(v7072, v7071), zext<?>(v7037)))
  t699 = extract<63:56>(v10336)
  t700 = extract<55:48>(v10336)
  t701 = extract<47:40>(v10336)
  t702 = extract<39:32>(v10336)
  t703 = extract<63:56>(v10381)
  t704 = extract<55:48>(v10381)
  t705 = extract<47:40>(v10381)
  t706 = extract<39:32>(v10381)
  t707 = extract<31:24>(v10381)
  t708 = extract<23:16>(v10381)
  t709 = extract<15:8>(v10381)
  t710 = extract<63:56>(v10262)
  t711 = extract<55:48>(v10262)
  t712 = extract<47:40>(v10262)
  t713 = extract<39:32>(v10262)
  t714 = extract<31:24>(v10262)
  t715 = extract<23:16>(v10262)
  t716 = extract<15:8>(v10262)
  t717 = extract<63:56>(v10321)
  t718 = extract<55:48>(v10321)
  t719 = extract<47:40>(v10321)
  t720 = extract<39:32>(v10321)
  t721 = extract<63:56>(v10202)
  t722 = extract<55:48>(v10202)
  t723 = extract<47:40>(v10202)
  t724 = extract<39:32>(v10202)
  t725 = extract<31:24>(v10202)
  t726 = extract<23:16>(v10202)
  t727 = extract<15:8>(v10202)
  t728 = ((((v10377 == 0) ? 0x1 : 0x0) | 0x1) & 0x25)
  t729 = zext<?>(v10456)
  t730 = (extract<31:0>(v10503) & 0xfffff800)
  t731 = (v10518 >> 0xa)
  t732 = (v10521 & 0x7ff)
  t733 = (v10529 | v10510)
  t734 = (v10537 + zext<?>(v10589))
  t735 = extract<63:56>(v10545)
  t736 = extract<55:48>(v10545)
  t737 = extract<47:40>(v10545)
  t738 = extract<39:32>(v10545)
  t739 = extract<31:24>(v10545)
  t740 = extract<23:16>(v10545)
  t741 = extract<15:8>(v10545)
  t742 = (v10595 & 0x3fc000)
  t743 = (v10782 >> 0xe)
  t744 = (v10790 * 0x67b16cf)
  t745 = extract<31:0>((v10660 + (v10660 * 0x8)))
  t746 = (v10803 + v10798)
  t747 = (extract<31:0>(v10674) * 0xdedbb38)
  t748 = (v10806 + v10815)
  t749 = (extract<31:0>(v10829) + v10820)
  t750 = (extract<31:0>(v10845) + v10836)
  t751 = (v10707 - v10731)
  t752 = (v10738 - v10731)
  t753 = ((extract<31:0>(v10892) + v10852) + zext<?>(v10896))
  t754 = (v10902 << 0xf)
  t755 = (extract<31:0>(v10911) | v10920)
  t756 = (v10902 << 0xe)
  t757 = (v10928 & 0xb1ef1)
  t758 = (v10861 - v10952)
  t759 = ((extract<31:0>(v10870) + v10936) + zext<?>(v10956))
  t760 = (v10861 - v10971)
  t761 = (v10962 - (v10944 + zext<?>(v10980)))
  t762 = (v10986 + 0x258f78)
  t763 = extract<63:56>(v11041)
  t764 = extract<55:48>(v11041)
  t765 = extract<47:40>(v11041)
  t766 = extract<39:32>(v11041)
  t767 = extract<31:24>(v11041)
  t768 = extract<23:16>(v11041)
  t769 = extract<15:8>(v11041)
  t770 = extract<63:56>(v11212)
  t771 = extract<55:48>(v11212)
  t772 = extract<47:40>(v11212)
  t773 = extract<39:32>(v11212)
  t774 = extract<31:24>(v11212)
  t775 = extract<23:16>(v11212)
  t776 = extract<15:8>(v11212)
  t777 = extract<63:56>(v11325)
  t778 = extract<55:48>(v11325)
  t779 = extract<47:40>(v11325)
  t780 = extract<39:32>(v11325)
  t781 = extract<31:24>(v11325)
  t782 = extract<23:16>(v11325)
  t783 = extract<15:8>(v11325)
  t784 = extract<63:56>(v11390)
  t785 = extract<55:48>(v11390)
  t786 = extract<47:40>(v11390)
  t787 = extract<39:32>(v11390)
  t788 = extract<31:24>(v11390)
  t789 = extract<23:16>(v11390)
  t790 = extract<15:8>(v11390)
  t791 = extract<7:0>(v11635)
  t792 = (0x2 * extract<7:0>(v11635))
  t793 = (0x3 * extract<7:0>(v11635))
  t794 = (0x4 * extract<7:0>(v11635))
  t795 = (0x5 * extract<7:0>(v11635))
  t796 = (0x6 * extract<7:0>(v11635))
  t797 = (0x7 * extract<7:0>(v11635))
  t798 = (0x8 * extract<7:0>(v11635))
  t799 = (0x9 * extract<7:0>(v11635))
  t800 = (0xa * extract<7:0>(v11635))
  t801 = (0xb * extract<7:0>(v11635))
  t802 = (0xc * extract<7:0>(v11635))
  t803 = (0xd * extract<7:0>(v11635))
  t804 = (0xe * extract<7:0>(v11635))
  t805 = (0xf * extract<7:0>(v11635))
  t806 = (0x10 * extract<7:0>(v11635))
  t807 = (0x11 * extract<7:0>(v11635))
  t808 = (0x12 * extract<7:0>(v11635))
  t809 = (0x13 * extract<7:0>(v11635))
  t810 = (0x14 * extract<7:0>(v11635))
  t811 = (0x15 * extract<7:0>(v11635))
  t812 = (0x16 * extract<7:0>(v11635))
  t813 = (0x17 * extract<7:0>(v11635))
  t814 = (0x18 * extract<7:0>(v11635))
  t815 = (0x19 * extract<7:0>(v11635))
  t816 = (0x1a * extract<7:0>(v11635))
  t817 = (0x1b * extract<7:0>(v11635))
  t818 = (0x1c * extract<7:0>(v11635))
  t819 = (0x1d * extract<7:0>(v11635))
  t820 = (0x1e * extract<7:0>(v11635))
  t821 = (0x1f * extract<7:0>(v11635))
  t822 = (0x20 * extract<7:0>(v11635))
  t823 = (0x21 * extract<7:0>(v11635))
  t824 = (0x22 * extract<7:0>(v11635))
  t825 = (0x23 * extract<7:0>(v11635))
  t826 = (0x24 * extract<7:0>(v11635))
  t827 = (0x25 * extract<7:0>(v11635))
  t828 = (0x26 * extract<7:0>(v11635))
  t829 = (0x27 * extract<7:0>(v11635))
  t830 = (0x28 * extract<7:0>(v11635))
  t831 = (0x29 * extract<7:0>(v11635))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180aa3915: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18070e9a1: mov rbp, rsp
    rbp = v2770;

    // 0x18070e9ab: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18070e9b7: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18070e9cc: add rcx, rax
    rcx = t1;

    // 0x18070e9d6: sub rax, rcx
    rax = t2;

    // 0x18070e9e3: add rdi, rax
    rdi = t3;

    // 0x18070ea0a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18070ea3c: imul rax, rdi
    rax = v2836;

    // 0x18070ea40: add rax, rcx
    rax = t4;

    // 0x18070ea6b: mov r11, rsi
    r11 = v2874;

    // 0x18070ea6e: xor r11, r10
    r11 = v2950;

    // 0x18070ea75: mov rcx, r11
    rcx = v2961;

    // 0x18070ea7c: mov rdi, r11
    rdi = v2961;

    // 0x18070eaa1: mov r10, rsi
    r10 = v2874;

    // 0x18070eaa4: xor r10, r9
    r10 = v3020;

    // 0x18070eaab: mov rcx, r10
    rcx = v3031;

    // 0x18070eab2: mov r11, r10
    r11 = v3031;

    // 0x18070eadd: mov r11, rsi
    r11 = v2874;

    // 0x18070eae0: xor r11, r9
    r11 = v3087;

    // 0x18070eae7: mov rcx, r11
    rcx = v3098;

    // 0x18070eaee: mov r14, r11
    r14 = v3098;

    // 0x18070eb23: mov r11, rsi
    r11 = v2874;

    // 0x18070eb26: xor r11, r10
    r11 = v3170;

    // 0x18070eb2d: mov rcx, r11
    rcx = v3181;

    // 0x18070eb34: mov r14, r11
    r14 = v3181;

    // 0x18070eb64: mov r11, rsi
    r11 = v2874;

    // 0x18070eb67: xor r11, r10
    r11 = v3247;

    // 0x18070eb6e: mov rcx, r11
    rcx = v3258;

    // 0x18070eb75: mov r14, r11
    r14 = v3258;

    // 0x18070eba3: mov r10, rsi
    r10 = v2874;

    // 0x18070eba6: xor r10, r11
    r10 = v3322;

    // 0x18070ebad: mov rcx, r10
    rcx = v3333;

    // 0x18070ebb4: mov rdi, r10
    rdi = v3333;

    // 0x18070ebcb: mov r15, rsi
    r15 = v2874;

    // 0x18070ebce: xor r15, r14
    r15 = v3369;

    // 0x18070ebd5: mov rcx, r15
    rcx = v3380;

    // 0x18070ebdc: mov r10, r15
    r10 = v3380;

    // 0x18070ebfe: mov r14, rsi
    r14 = v2874;

    // 0x18070ec01: xor r14, r11
    r14 = v3431;

    // 0x18070ec08: mov rcx, r14
    rcx = v3442;

    // 0x18070ec0f: mov r15, r14
    r15 = v3442;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    r11 = t5;

    // 0x18070ec82: add rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18070eca5: sub r11, r9
    r11 = v3617;

    // 0x18070ecc1: mov r12, rsi
    r12 = v2874;

    // 0x18070ecc4: xor r12, r15
    r12 = v3640;

    // 0x18070eccb: mov rcx, r12
    rcx = v3662;

    // 0x18070ecd2: mov r13, r12
    r13 = v3662;

    // 0x18070ed05: mov r15, rsi
    r15 = v2874;

    // 0x18070ed08: xor r15, r14
    r15 = v3735;

    // 0x18070ed0f: mov rcx, r15
    rcx = v3746;

    // 0x18070ed16: mov rdx, r15
    rdx = v3746;

    // 0x18070ed3a: add r11, r9
    r11 = v3593;

    // 0x18070ed3d: mov rcx, rdx
    rcx = v3806;

    // 0x18070ed40: sub rcx, r11
    rcx = v3832;

    // 0x18070ed54: add r9, r11
    r9 = v3824;

    // 0x18070ed61: mov rbx, rsi
    rbx = v2874;

    // 0x18070ed64: xor rbx, r10
    rbx = v3864;

    // 0x18070ed6b: mov rcx, rbx
    rcx = v3875;

    // 0x18070ed72: mov r11, rbx
    r11 = v3875;

    // 0x18070ed86: mov r15, rsi
    r15 = v2874;

    // 0x18070ed89: xor r15, r14
    r15 = v3904;

    // 0x18070ed90: mov rcx, r15
    rcx = v3915;

    // 0x18070ed97: mov r12, r15
    r12 = v3915;

    // 0x18070edc9: mov r14, rsi
    r14 = v2874;

    // 0x18070edcc: xor r14, r10
    r14 = v3982;

    // 0x18070edd3: mov rcx, r14
    rcx = v3993;

    // 0x18070edda: mov r15, r14
    r15 = v3993;

    // 0x18070edfb: mov rdx, r8
    rdx = v2805;

    // 0x18070ee12: sub r10, r9
    r10 = v4062;

    // 0x18070ee31: mov r15, rsi
    r15 = v2874;

    // 0x18070ee34: xor r15, r14
    r15 = v4098;

    // 0x18070ee3b: mov rcx, r15
    rcx = v4109;

    // 0x18070ee42: mov r12, r15
    r12 = v4109;

    // 0x18070ee49: shr r12, cl
    r12 = v4124;

    // 0x18070ee81: mov rbx, rsi
    rbx = v2874;

    // 0x18070ee84: xor rbx, r8
    rbx = v4197;

    // 0x18070ee8b: mov rcx, rbx
    rcx = v4208;

    // 0x18070ee92: mov r14, rbx
    r14 = v4208;

    // 0x18070eea6: sub r14, r9
    r14 = v4248;

    // 0x18070eea9: sub r14, r10
    r14 = v4255;

    // 0x18070eedb: mov r15, rsi
    r15 = v2874;

    // 0x18070eede: xor r15, r11
    r15 = v4308;

    // 0x18070eee5: mov rcx, r15
    rcx = v4319;

    // 0x18070eeec: mov r14, r15
    r14 = v4319;

    // 0x18070ef07: mov r12, rsi
    r12 = v2874;

    // 0x18070ef0a: xor r12, r15
    r12 = v4359;

    // 0x18070ef11: mov rcx, r12
    rcx = v4370;

    // 0x18070ef18: mov r11, r12
    r11 = v4370;

    // 0x18070ef36: mov r12, rsi
    r12 = v2874;

    // 0x18070ef39: xor r12, r15
    r12 = v4417;

    // 0x18070ef40: mov rcx, r12
    rcx = v4428;

    // 0x18070ef47: mov r13, r12
    r13 = v4428;

    // 0x18070ef7f: add r14, r9
    r14 = v3856;

    // 0x18070ef8c: sub r15, r14
    r15 = v4512;

    // 0x18070efac: mov rdx, rsi
    rdx = v2874;

    // 0x18070efb3: xor rdx, r13
    rdx = v4548;

    // 0x18070efba: mov rcx, rdx
    rcx = v4570;

    // 0x18070efc1: mov rax, rdx
    rax = v4570;

    // 0x18070eff0: mov r12, rdx
    r12 = v4645;

    // 0x18070effd: xor rsi, rax
    rsi = v4654;

    // 0x18070f004: mov rcx, rsi
    rcx = v4663;

    // 0x18070f00b: mov rbx, rsi
    rbx = v4663;

    // 0x18070f01f: sub rbx, r9
    rbx = v4703;

    // 0x18070f022: sub rbx, r10
    rbx = v4710;

    // 0x18070f025: sub rbx, r8
    rbx = v4718;

    // 0x18070f028: sub rbx, r15
    rbx = v4726;

    // 0x18070f038: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x18070f03c: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x18070f046: add r14, rcx
    r14 = v4754;

    // 0x18070f049: add r14, r15
    r14 = v4767;

    // 0x18070f05d: add rcx, rax
    rcx = v4785;

    // 0x18070f064: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x18070f068: sub rax, rdi
    rax = t6;

    // 0x18070f075: add rcx, rax
    rcx = t7;

    // 0x18070f078: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4049;

    // 0x18070f089: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4179;

    // 0x18070f08d: or rax, rbx
    rax = v4851;

    // 0x18070f094: imul rax, rcx
    rax = v4828;

    // 0x18070f0a5: mov r14, rsi
    r14 = v4836;

    // 0x18070f0ab: sub rdx, rax
    rdx = t8;

    // 0x18070f0b8: add rsi, rdx
    rsi = t9;

    // 0x18070f0bb: sub rcx, rax
    rcx = t10;

    // 0x18070f0be: add rax, rdi
    rax = t11;

    // 0x18070f0c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v4522;

    // 0x18070f0c9: sub rcx, rsi
    rcx = v4919;

    // 0x18070f0cc: add rax, rsi
    rax = v4927;

    // 0x18070f0d9: add rdx, rax
    rdx = t12;

    // 0x18070f0e0: add rdx, rcx
    rdx = v4959;

    // 0x18070f0e7: mov r15, qword ptr [r11 + 0x78]
    r15 = v2048;

    // 0x18070f0eb: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x18070f0f2: sub r15, rsi
    r15 = t13;

    // 0x18070f0f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3287;

    // 0x18070f0f9: mov rax, r9
    rax = v5002;

    // 0x18070f10d: lea rdx, [rax + rsi]
    rdx = v4992;

    // 0x18070f111: sub rcx, rdx
    rcx = t14;

    // 0x18070f11e: add r8, rcx
    r8 = t15;

    // 0x18070f121: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3777;

    // 0x18070f125: or rdi, qword ptr [rbp - 0x38]
    rdi = v3599;

    // 0x18070f12d: add rax, r8
    rax = v5048;

    // 0x18070f130: sub r15, rax
    r15 = v4994;

    // 0x18070f133: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x18070f13a: sub rax, rdx
    rax = t16;

    // 0x18070f13d: add rdx, r8
    rdx = v5019;

    // 0x18070f140: sub rax, r8
    rax = v5070;

    // 0x18070f143: mov rcx, rbx
    rcx = v4858;

    // 0x18070f146: mov r10, qword ptr [rbp - 0x50]
    r10 = v4072;

    // 0x18070f14a: or rcx, r10
    rcx = v5096;

    // 0x18070f14d: mov r8, r15
    r8 = v5060;

    // 0x18070f154: add rdx, r8
    rdx = v5078;

    // 0x18070f157: sub rax, r8
    rax = v5086;

    // 0x18070f15a: sub r15, r8
    r15 = v5060;

    // 0x18070f161: add rdx, rax
    rdx = v5111;

    // 0x18070f164: sub r15, rax
    r15 = v5127;

    // 0x18070f16b: add r15, rdx
    r15 = v5139;

    // 0x18070f178: mov r13, r14
    r13 = v4891;

    // 0x18070f18b: xor r8, rsi
    r8 = t17;

    // 0x18070f18e: mov r14, qword ptr [r11 + 0x80]
    r14 = v2049;

    // 0x18070f195: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v2247;

    // 0x18070f19c: sub r14, rsi
    r14 = t18;

    // 0x18070f19f: mov rax, r9
    rax = v5002;

    // 0x18070f1a6: add rsi, rax
    rsi = v5197;

    // 0x18070f1a9: sub r8, rsi
    r8 = t19;

    // 0x18070f1bd: sub rdx, rsi
    rdx = t20;

    // 0x18070f1c0: sub rdx, r8
    rdx = v5242;

    // 0x18070f1cd: add rdi, rdx
    rdi = t21;

    // 0x18070f1d0: add rax, r8
    rax = v5229;

    // 0x18070f1d3: sub r14, rax
    r14 = v5199;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    rax = t22;

    // 0x18070f1d9: sub rax, rsi
    rax = t23;

    // 0x18070f1dc: lea rdx, [rsi + r8]
    rdx = v5213;

    // 0x18070f1e0: sub rax, r8
    rax = v5287;

    // 0x18070f1e7: add rdx, rdi
    rdx = v5295;

    // 0x18070f1ea: sub r14, rdi
    r14 = v5276;

    // 0x18070f1ed: sub rax, rdi
    rax = v5297;

    // 0x18070f1f0: mov rsi, r14
    rsi = v5317;

    // 0x18070f1f7: add rdx, rsi
    rdx = v5309;

    // 0x18070f1fa: sub rax, rsi
    rax = v5325;

    // 0x18070f1fd: sub r14, rsi
    r14 = v5317;

    // 0x18070f200: mov r10, qword ptr [rbp - 0x10]
    r10 = v4522;

    // 0x18070f208: add rdx, rax
    rdx = v5339;

    // 0x18070f20b: sub r14, rax
    r14 = v5355;

    // 0x18070f212: add r14, rdx
    r14 = v5369;

    // 0x18070f222: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v2051;

    // 0x18070f229: sub rdx, rax
    rdx = t24;

    // 0x18070f236: add rsi, rdx
    rsi = t25;

    // 0x18070f246: mov rdx, r10
    rdx = v5363;

    // 0x18070f249: or rdx, r12
    rdx = v4652;

    // 0x18070f250: mov rbx, qword ptr [rbp - 8]
    rbx = v4860;

    // 0x18070f254: or rdx, rbx
    rdx = v5456;

    // 0x18070f25b: imul rsi, rdx
    rsi = v5418;

    // 0x18070f25f: add r8, rsi
    r8 = t26;

    // 0x18070f266: or r10, qword ptr [rbp - 0x38]
    r10 = v3599;

    // 0x18070f26a: or r10, r9
    r10 = v5002;

    // 0x18070f26d: or r10, qword ptr [rbp - 0x30]
    r10 = v3777;

    // 0x18070f271: or r10, rcx
    r10 = v5098;

    // 0x18070f27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v2874;

    // 0x18070f282: mov rcx, rdx
    rcx = v5527;

    // 0x18070f285: sub rcx, rax
    rcx = v5533;

    // 0x18070f288: or r10, r12
    r10 = v4652;

    // 0x18070f28f: add r10, rax
    r10 = v5531;

    // 0x18070f2ac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3542;

    // 0x18070f2b0: xor rdi, rcx
    rdi = t27;

    // 0x18070f2b3: mov rax, r9
    rax = v5529;

    // 0x18070f2bd: mov r11, r9
    r11 = v5529;

    // 0x18070f2d1: mov rax, rdi
    rax = v5583;

    // 0x18070f2d4: sub r11, rdi
    r11 = t28;

    // 0x18070f2d7: mov rdi, rbx
    rdi = v5456;

    // 0x18070f2da: imul rdi, r11
    rdi = v5635;

    // 0x18070f2e2: add rax, rdi
    rax = t29;

    // 0x18070f2fd: mov rax, rdx
    rax = v5527;

    // 0x18070f349: mov r8, r9
    r8 = v5740;

    // 0x18070f374: or rcx, rax
    rcx = v5901;

    // 0x18070f392: mov rax, rcx
    rax = v5924;

    // 0x18070f398: mov rdi, rax
    rdi = v5935;

    // 0x18070f39b: mov r8, rdx
    r8 = v5936;

    // 0x18070f3b6: mov rax, rsi
    rax = v5917;

    // 0x18070f3bc: mov r13, rax
    r13 = v5968;

    // 0x18070f3bf: mov r9, rdx
    r9 = v5969;

    // 0x18070f3cb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x18070f3e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2920;

    // 0x18070f3eb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2990;

    // 0x18070f41f: mov r8, r13
    r8 = v5985;

    // 0x18070f42b: mov rcx, r13
    rcx = v5985;

    // 0x18070f461: mov rax, r13
    rax = v5985;

    // 0x18070f49f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x18070f4a3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4797;

    // 0x18070f4ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4971;

    // 0x18070f4c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5480;

    // 0x18070f4ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5660;

    // 0x18070f4f3: sub rsi, rcx
    rsi = t30;

    // 0x18070f4f6: add rsi, rax
    rsi = t31;

    // 0x18070f4f9: sub r11, qword ptr [rbp - 8]
    r11 = t32;

    // 0x18070f4fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4522;

    // 0x18070f505: add rcx, rsi
    rcx = v6446;

    // 0x18070f508: sub r11, rsi
    r11 = v6464;

    // 0x18070f50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4652;

    // 0x18070f513: add r11, rcx
    r11 = v6478;

    // 0x18070f52c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6003;

    // 0x18070f540: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6540;

    // 0x18070f596: add rax, rcx
    rax = v6616;

    // 0x18070f59e: sub rcx, rax
    rcx = v6612;

    // 0x18070f5ab: add rdx, rcx
    rdx = v6638;

    // 0x18070f5b3: sub rcx, rdx
    rcx = v6630;

    // 0x18070f5c0: add rsi, rcx
    rsi = v6660;

    // 0x18070f5c8: sub rcx, rsi
    rcx = v6652;

    // 0x18070f5d5: add rdi, rcx
    rdi = v6682;

    // 0x18070f5dd: sub rcx, rdi
    rcx = v6674;

    // 0x18070f5ea: add r8, rcx
    r8 = v6704;

    // 0x18070f5f1: sub rcx, r8
    rcx = v6696;

    // 0x18070f5fe: add r9, rcx
    r9 = v6726;

    // 0x18070f605: add rax, qword ptr [rbp - 0x98]
    rax = v3574;

    // 0x18070f60c: add rax, rdx
    rax = v6740;

    // 0x18070f60f: add rax, rsi
    rax = v6748;

    // 0x18070f612: add rax, rdi
    rax = v6756;

    // 0x18070f615: add rax, r8
    rax = v6764;

    // 0x18070f618: add rax, r9
    rax = v6772;

    // 0x18070f632: pop rbp
    rbp = v2057;

    // 0x180407d2b: mov rsp, r12
    rsp = v6330;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6345;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5159;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5389;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6380;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5554;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6562;

    // 0x18000fc45: mov r8, rcx
    r8 = v6846;

    // 0x18000fc52: mov r10, rdx
    r10 = v6848;

    // 0x18000fc55: imul r10, r9
    r10 = t33;

    // 0x18000fc59: mov rax, r10
    rax = v6952;

    // 0x18000fc5c: shr rax, 0x20
    rax = t34;

    // 0x18000fc60: mov rcx, r10
    rcx = v6952;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t35;

    // 0x18000fc67: shr rax, cl
    rax = t36;

    // 0x18000fc6a: xor rax, r10
    rax = t37;

    // 0x18000fc6d: imul rax, r9
    rax = t38;

    // 0x18000fc71: xor rax, rdx
    rax = t39;

    // 0x18000fc7e: imul rdx, rax
    rdx = t40;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t41;

    // 0x18000fc99: imul rdx, rax
    rdx = t42;

    // 0x18000fca7: xor r10, rdx
    r10 = t43;

    // 0x18000fcb4: imul rdx, rax
    rdx = t44;

    // 0x18000fcc2: xor r11, rdx
    r11 = t45;

    // 0x18000fccf: imul rdx, rax
    rdx = t46;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t47;

    // 0x18000fce0: mov r9, rcx
    r9 = v7007;

    // 0x18000fce8: mov rax, r9
    rax = v7059;

    // 0x18000fceb: mul r8
    rax = t48;
    rdx = t49;

    // 0x18000fcee: div r11
    rax = t50;
    rdx = t51;

    // 0x18000fcf3: mov r9, rdx
    r9 = v7077;

    // 0x18000fcfa: mov rax, r8
    rax = v6946;

    // 0x18000fcfd: mul r8
    rax = t52;
    rdx = t53;

    // 0x18000fd04: add rdx, rdi
    rdx = v7092;

    // 0x18000fd07: mov rbx, r10
    rbx = v7022;

    // 0x18000fd0a: shr rbx, cl
    rbx = t54;

    // 0x18000fd0d: add rdx, rdi
    rdx = v7100;

    // 0x18000fd10: div r11
    rax = t55;
    rdx = t56;

    // 0x18000fd13: mov r8, rdx
    r8 = v7126;

    // 0x18000fd19: mov r10, rbx
    r10 = v7110;

    // 0x18000fd1e: mov rax, r9
    rax = v7086;

    // 0x18000fd21: pop rbx
    rbx = v6866;

    // 0x18000fd22: pop rdi
    rdi = v6832;

    // 0x18000fd23: pop rsi
    rsi = v6874;

    // 0x18039013d: pop rax
    rax = t57;

    // 0x180390143: pop rax
    rax = v7141;

    // 0x18039025e: pop rbx
    rbx = v7143;

    // 0x18039025f: pop rax
    rax = v7218;

    // 0x1803901b4: pop rax
    rax = v7345;

    // 0x18018997b: mov rax, qword ptr [r12]
    rax = v7772;

    // 0x1807bbcfd: mov rbp, rsp
    rbp = v7865;

    // 0x1807bbd07: mov rdx, qword ptr [r12 + 0x50]
    rdx = v7329;

    // 0x1807bbd13: mov r9, qword ptr [r12 + 0x170]
    r9 = v7506;

    // 0x1807bbd1b: mov r11, qword ptr [r12 + 0x198]
    r11 = v7826;

    // 0x1807bbd49: mov rax, rdx
    rax = v7887;

    // 0x1807bbd5f: mov r15, rdx
    r15 = v7954;

    // 0x1807bbd99: mov rdi, r9
    rdi = v7900;

    // 0x1807bbd9c: xor rdi, rsi
    rdi = t58;

    // 0x1807bbd9f: imul rdi, rsi
    rdi = t59;

    // 0x1807bbda3: mov rcx, rdi
    rcx = v8019;

    // 0x1807bbda6: shr rcx, 0x3c
    rcx = t60;

    // 0x1807bbdaa: mov r8, rdi
    r8 = v8019;

    // 0x1807bbdad: shr r8, 0x20
    r8 = t61;

    // 0x1807bbdbb: shr r8, cl
    r8 = t62;

    // 0x1807bbdc1: mov r13, rax
    r13 = v8050;

    // 0x1807bbdc4: xor r8, rdi
    r8 = t63;

    // 0x1807bbdc7: imul r8, rsi
    r8 = t64;

    // 0x1807bbdcb: mov r10, r8
    r10 = v8067;

    // 0x1807bbdd8: mov rdi, r9
    rdi = v7900;

    // 0x1807bbddb: mov rax, r9
    rax = v7900;

    // 0x1807bbdde: xor rdi, rdx
    rdi = t65;

    // 0x1807bbde1: imul rdi, rdx
    rdi = t66;

    // 0x1807bbde5: mov rcx, rdi
    rcx = v8086;

    // 0x1807bbde8: shr rcx, 0x3c
    rcx = t67;

    // 0x1807bbdec: mov rsi, rdi
    rsi = v8086;

    // 0x1807bbdef: shr rsi, 0x20
    rsi = t68;

    // 0x1807bbdf3: shr rsi, cl
    rsi = t69;

    // 0x1807bbdf6: xor rsi, rdi
    rsi = t70;

    // 0x1807bbe03: xor r9, r8
    r9 = t71;

    // 0x1807bbe06: imul r9, r8
    r9 = t72;

    // 0x1807bbe0a: mov rcx, r9
    rcx = v8131;

    // 0x1807bbe0d: shr rcx, 0x3c
    rcx = t73;

    // 0x1807bbe11: mov rdi, r9
    rdi = v8131;

    // 0x1807bbe14: shr rdi, 0x20
    rdi = t74;

    // 0x1807bbe18: shr rdi, cl
    rdi = t75;

    // 0x1807bbe1b: imul rsi, rdx
    rsi = t76;

    // 0x1807bbe1f: xor rdi, r9
    rdi = t77;

    // 0x1807bbe22: imul rdi, r8
    rdi = t78;

    // 0x1807bbe26: xor rdi, rsi
    rdi = t79;

    // 0x1807bbe33: mov r8, rax
    r8 = v8077;

    // 0x1807bbe36: xor r8, rdx
    r8 = t80;

    // 0x1807bbe39: imul r8, rdx
    r8 = t81;

    // 0x1807bbe3d: mov rcx, r8
    rcx = v8193;

    // 0x1807bbe40: shr rcx, 0x3c
    rcx = t82;

    // 0x1807bbe44: mov r9, r8
    r9 = v8193;

    // 0x1807bbe47: shr r9, 0x20
    r9 = t83;

    // 0x1807bbe4b: shr r9, cl
    r9 = t84;

    // 0x1807bbe58: xor rcx, rdi
    rcx = t85;

    // 0x1807bbe5b: xor r9, r8
    r9 = t86;

    // 0x1807bbe5e: imul r9, rdx
    r9 = t87;

    // 0x1807bbe62: xor r9, rsi
    r9 = t88;

    // 0x1807bbe6f: xor r8, r9
    r8 = t89;

    // 0x1807bbe9c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v7128;

    // 0x1807bbea1: add rdi, rdx
    rdi = t90;

    // 0x1807bbeab: add rdx, qword ptr [r12 + 8]
    rdx = t91;

    // 0x1807bbec0: xor r10, rsi
    r10 = t92;

    // 0x1807bbed4: add rdx, r10
    rdx = t93;

    // 0x1807bbed9: or r8, rcx
    r8 = t94;

    // 0x1807bbedc: sete dil
    rdi = t95;

    // 0x1807bbeea: mov r9, rax
    r9 = v8077;

    // 0x1807bbeed: xor r9, r8
    r9 = t96;

    // 0x1807bbef0: imul r9, r8
    r9 = t97;

    // 0x1807bbef4: mov rcx, r9
    rcx = v8428;

    // 0x1807bbef7: shr rcx, 0x3c
    rcx = t98;

    // 0x1807bbefb: mov rbx, r9
    rbx = v8428;

    // 0x1807bbefe: shr rbx, 0x20
    rbx = t99;

    // 0x1807bbf02: shr rbx, cl
    rbx = t100;

    // 0x1807bbf05: xor rbx, r9
    rbx = t101;

    // 0x1807bbf08: imul rbx, r8
    rbx = t102;

    // 0x1807bbf0c: xor rbx, rsi
    rbx = t103;

    // 0x1807bbf21: sete cl
    rcx = t104;

    // 0x1807bbf24: and ecx, edi
    rcx = t105;

    // 0x1807bbf2d: imul rdx, rcx
    rdx = t106;

    // 0x1807bbf4e: mov r9, rax
    r9 = v8077;

    // 0x1807bbf51: xor r9, rsi
    r9 = t107;

    // 0x1807bbf54: imul r9, rsi
    r9 = t108;

    // 0x1807bbf58: mov rcx, r9
    rcx = v8542;

    // 0x1807bbf5b: shr rcx, 0x3c
    rcx = t109;

    // 0x1807bbf5f: mov r8, r9
    r8 = v8542;

    // 0x1807bbf62: shr r8, 0x20
    r8 = t110;

    // 0x1807bbf66: shr r8, cl
    r8 = t111;

    // 0x1807bbf69: xor r8, r9
    r8 = t112;

    // 0x1807bbf6c: imul r8, rsi
    r8 = t113;

    // 0x1807bbf7a: mov rbx, rax
    rbx = v8077;

    // 0x1807bbf7d: xor rbx, r9
    rbx = t114;

    // 0x1807bbf80: imul rbx, r9
    rbx = t115;

    // 0x1807bbf84: mov rcx, rbx
    rcx = v8593;

    // 0x1807bbf87: shr rcx, 0x3c
    rcx = t116;

    // 0x1807bbf8b: mov rsi, rbx
    rsi = v8593;

    // 0x1807bbf8e: shr rsi, 0x20
    rsi = t117;

    // 0x1807bbf92: shr rsi, cl
    rsi = t118;

    // 0x1807bbf95: xor rsi, rbx
    rsi = t119;

    // 0x1807bbf98: imul rsi, r9
    rsi = t120;

    // 0x1807bbf9c: xor r8, rsi
    r8 = t121;

    // 0x1807bbfa9: xor r9, r8
    r9 = t122;

    // 0x1807bbfb6: mov rbx, rax
    rbx = v8077;

    // 0x1807bbfb9: xor rbx, r8
    rbx = t123;

    // 0x1807bbfbc: imul rbx, r8
    rbx = t124;

    // 0x1807bbfc0: mov rcx, rbx
    rcx = v8660;

    // 0x1807bbfc3: shr rcx, 0x3c
    rcx = t125;

    // 0x1807bbfc7: mov r15, rbx
    r15 = v8660;

    // 0x1807bbfca: shr r15, 0x20
    r15 = t126;

    // 0x1807bbfce: shr r15, cl
    r15 = t127;

    // 0x1807bbfd1: xor r15, rbx
    r15 = t128;

    // 0x1807bbfd4: imul r15, r8
    r15 = t129;

    // 0x1807bbfd8: xor r15, rsi
    r15 = t130;

    // 0x1807bbfe5: xor rcx, r15
    rcx = t131;

    // 0x1807bbffc: sub rbx, rdx
    rbx = t132;

    // 0x1807bc003: or rcx, r9
    rcx = t133;

    // 0x1807bc006: sete r8b
    r8 = t134;

    // 0x1807bc014: mov r15, rax
    r15 = v8077;

    // 0x1807bc017: xor r15, r9
    r15 = t135;

    // 0x1807bc01a: imul r15, r9
    r15 = t136;

    // 0x1807bc01e: mov rcx, r15
    rcx = v8770;

    // 0x1807bc021: shr rcx, 0x3c
    rcx = t137;

    // 0x1807bc025: mov r13, r15
    r13 = v8770;

    // 0x1807bc028: shr r13, 0x20
    r13 = t138;

    // 0x1807bc02c: shr r13, cl
    r13 = t139;

    // 0x1807bc02f: xor r13, r15
    r13 = t140;

    // 0x1807bc032: imul r13, r9
    r13 = t141;

    // 0x1807bc039: xor r13, rsi
    r13 = t142;

    // 0x1807bc04c: sete r8b
    r8 = t143;

    // 0x1807bc050: mov r15, r8
    r15 = v8841;

    // 0x1807bc05d: mov r9, rax
    r9 = v8077;

    // 0x1807bc060: xor r9, r8
    r9 = t144;

    // 0x1807bc063: imul r9, r8
    r9 = t145;

    // 0x1807bc067: mov rcx, r9
    rcx = v8856;

    // 0x1807bc06a: shr rcx, 0x3c
    rcx = t146;

    // 0x1807bc06e: mov r10, r9
    r10 = v8856;

    // 0x1807bc071: shr r10, 0x20
    r10 = t147;

    // 0x1807bc075: shr r10, cl
    r10 = t148;

    // 0x1807bc083: xor r10, r9
    r10 = t149;

    // 0x1807bc086: imul r10, r8
    r10 = t150;

    // 0x1807bc08a: xor r10, rsi
    r10 = t151;

    // 0x1807bc094: add rbx, rdx
    rbx = v8508;

    // 0x1807bc097: mov rcx, r10
    rcx = v8916;

    // 0x1807bc09a: sub rcx, rbx
    rcx = t152;

    // 0x1807bc0a7: add r10, rcx
    r10 = t153;

    // 0x1807bc0cc: seta r13b
    r13 = t154;

    // 0x1807bc0d0: add r10, rbx
    r10 = v8934;

    // 0x1807bc0dd: mov rsi, rax
    rsi = v8077;

    // 0x1807bc0e0: xor rsi, rdx
    rsi = t155;

    // 0x1807bc0e3: imul rsi, rdx
    rsi = t156;

    // 0x1807bc0e7: mov rcx, rsi
    rcx = v9011;

    // 0x1807bc0ea: shr rcx, 0x3c
    rcx = t157;

    // 0x1807bc0ee: mov rbx, rsi
    rbx = v9011;

    // 0x1807bc0f1: shr rbx, 0x20
    rbx = t158;

    // 0x1807bc0f5: shr rbx, cl
    rbx = t159;

    // 0x1807bc0f8: xor rbx, rsi
    rbx = t160;

    // 0x1807bc105: mov r9, rax
    r9 = v8077;

    // 0x1807bc108: xor r9, rdi
    r9 = t161;

    // 0x1807bc10b: imul r9, rdi
    r9 = t162;

    // 0x1807bc10f: mov rcx, r9
    rcx = v9058;

    // 0x1807bc112: shr rcx, 0x3c
    rcx = t163;

    // 0x1807bc116: mov rsi, r9
    rsi = v9058;

    // 0x1807bc119: shr rsi, 0x20
    rsi = t164;

    // 0x1807bc11d: shr rsi, cl
    rsi = t165;

    // 0x1807bc120: imul rbx, rdx
    rbx = t166;

    // 0x1807bc124: xor rsi, r9
    rsi = t167;

    // 0x1807bc127: imul rsi, rdi
    rsi = t168;

    // 0x1807bc12b: xor rsi, rbx
    rsi = t169;

    // 0x1807bc138: mov rdi, rax
    rdi = v8077;

    // 0x1807bc13b: mov r8, rax
    r8 = v8077;

    // 0x1807bc13e: xor rdi, rdx
    rdi = t170;

    // 0x1807bc141: imul rdi, rdx
    rdi = t171;

    // 0x1807bc145: mov rcx, rdi
    rcx = v9122;

    // 0x1807bc148: shr rcx, 0x3c
    rcx = t172;

    // 0x1807bc14c: mov r9, rdi
    r9 = v9122;

    // 0x1807bc14f: shr r9, 0x20
    r9 = t173;

    // 0x1807bc153: shr r9, cl
    r9 = t174;

    // 0x1807bc160: xor rcx, rsi
    rcx = t175;

    // 0x1807bc163: xor r9, rdi
    r9 = t176;

    // 0x1807bc166: imul r9, rdx
    r9 = t177;

    // 0x1807bc16a: xor r9, rbx
    r9 = t178;

    // 0x1807bc177: xor rdi, r9
    rdi = t179;

    // 0x1807bc180: mov rsi, r12
    rsi = v7768;

    // 0x1807bc18d: sub r12, r10
    r12 = t180;

    // 0x1807bc19b: or rdi, rcx
    rdi = t181;

    // 0x1807bc1ac: mov rax, qword ptr [rsi]
    rax = v7805;

    // 0x1807bc1b3: mov rax, qword ptr [rsi + 0xa0]
    rax = v6854;

    // 0x1807bc1be: mov rax, qword ptr [rsi + 0xb8]
    rax = v6858;

    // 0x1807bc1cc: mov rax, qword ptr [rsi + 0xf0]
    rax = v7342;

    // 0x1807bc1da: mov rax, qword ptr [rsi + 0xf8]
    rax = v6868;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    rax = t182;

    // 0x1807bc1f5: mov rax, qword ptr [rsi + 0x178]
    rax = v6888;

    // 0x1807bc20a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8269;

    // 0x1807bc21e: sete dl
    rdx = t183;

    // 0x1807bc22f: mov r14, r8
    r14 = v9113;

    // 0x1807bc232: xor r14, rsi
    r14 = t184;

    // 0x1807bc235: imul r14, rsi
    r14 = t185;

    // 0x1807bc239: mov rcx, r14
    rcx = v9400;

    // 0x1807bc23c: shr rcx, 0x3c
    rcx = t186;

    // 0x1807bc240: mov r15, r14
    r15 = v9400;

    // 0x1807bc243: shr r15, 0x20
    r15 = t187;

    // 0x1807bc247: shr r15, cl
    r15 = t188;

    // 0x1807bc24a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8358;

    // 0x1807bc252: xor r15, r14
    r15 = t189;

    // 0x1807bc255: imul r15, rsi
    r15 = t190;

    // 0x1807bc25c: xor r15, rbx
    r15 = t191;

    // 0x1807bc269: xor rax, r15
    rax = t192;

    // 0x1807bc275: sete cl
    rcx = t193;

    // 0x1807bc27d: mov rdi, rcx
    rdi = v9484;

    // 0x1807bc28e: mov rdx, r8
    rdx = v9113;

    // 0x1807bc291: xor rdx, rax
    rdx = t194;

    // 0x1807bc294: imul rdx, rax
    rdx = t195;

    // 0x1807bc298: mov rcx, rdx
    rcx = v9515;

    // 0x1807bc29b: shr rcx, 0x3c
    rcx = t196;

    // 0x1807bc29f: mov rsi, rdx
    rsi = v9515;

    // 0x1807bc2a2: shr rsi, 0x20
    rsi = t197;

    // 0x1807bc2a6: shr rsi, cl
    rsi = t198;

    // 0x1807bc2a9: xor rsi, rdx
    rsi = t199;

    // 0x1807bc2ac: imul rsi, rax
    rsi = t200;

    // 0x1807bc2b0: xor rsi, rbx
    rsi = t201;

    // 0x1807bc2ba: mov rax, rsi
    rax = v9555;

    // 0x1807bc2bd: sub rax, r10
    rax = t202;

    // 0x1807bc2c0: sub rax, r12
    rax = v9575;

    // 0x1807bc2cd: add r13, rax
    r13 = t203;

    // 0x1807bc2da: mov rsi, r9
    rsi = v9431;

    // 0x1807bc2dd: xor rsi, rdx
    rsi = v9601;

    // 0x1807bc2e4: mov rcx, rsi
    rcx = v9612;

    // 0x1807bc2eb: mov rax, rsi
    rax = v9612;

    // 0x1807bc302: mov r14, r9
    r14 = v9431;

    // 0x1807bc305: xor r14, rbx
    r14 = v9648;

    // 0x1807bc30c: mov rcx, r14
    rcx = v9659;

    // 0x1807bc313: mov rsi, r14
    rsi = v9659;

    // 0x1807bc335: mov rbx, r9
    rbx = v9431;

    // 0x1807bc338: xor rbx, rdx
    rbx = v9710;

    // 0x1807bc33f: mov rcx, rbx
    rcx = v9721;

    // 0x1807bc346: mov r14, rbx
    r14 = v9721;

    // 0x1807bc37b: mov r8, qword ptr [rbp - 0x10]
    r8 = v7921;

    // 0x1807bc38e: add rdx, r10
    rdx = v8992;

    // 0x1807bc39b: sub r11, rdx
    r11 = t204;

    // 0x1807bc3b6: mov r8, r9
    r8 = v9431;

    // 0x1807bc3b9: xor r8, r14
    r8 = v9854;

    // 0x1807bc3c0: mov rcx, r8
    rcx = v9865;

    // 0x1807bc3c7: mov rdi, r8
    rdi = v9865;

    // 0x1807bc3f7: mov r8, rdi
    r8 = v9928;

    // 0x1807bc404: mov rdi, r9
    rdi = v9431;

    // 0x1807bc407: xor rdi, rsi
    rdi = v9937;

    // 0x1807bc40e: mov rcx, rdi
    rcx = v9948;

    // 0x1807bc415: mov r14, rdi
    r14 = v9948;

    // 0x1807bc42d: mov rax, r14
    rax = v9988;

    // 0x1807bc430: sub rax, r10
    rax = t205;

    // 0x1807bc433: sub rax, r12
    rax = v10008;

    // 0x1807bc436: sub rax, r13
    rax = v10016;

    // 0x1807bc439: sub rax, r11
    rax = v10024;

    // 0x1807bc446: add rcx, rax
    rcx = t206;

    // 0x1807bc449: add rdx, qword ptr [rbp - 0x50]
    rdx = t207;

    // 0x1807bc44d: add rdx, r11
    rdx = v10050;

    // 0x1807bc45a: add rax, rdx
    rax = t208;

    // 0x1807bc468: add rax, rcx
    rax = v10068;

    // 0x1807bc46f: mov r13, qword ptr [rbp - 0x40]
    r13 = v9208;

    // 0x1807bc473: or r13, qword ptr [rbp - 0x58]
    r13 = v8718;

    // 0x1807bc477: or r13, qword ptr [rbp - 0x48]
    r13 = v8887;

    // 0x1807bc47b: or r13, qword ptr [rbp - 0x18]
    r13 = v9484;

    // 0x1807bc47f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8316;

    // 0x1807bc48a: mov rax, qword ptr [rbp - 0x28]
    rax = v8335;

    // 0x1807bc48e: sub rax, rcx
    rax = v10139;

    // 0x1807bc491: add rcx, qword ptr [rbp - 0x30]
    rcx = v8286;

    // 0x1807bc4a2: or r8, qword ptr [rbp - 0x20]
    r8 = v9801;

    // 0x1807bc4aa: add rdx, rax
    rdx = v10159;

    // 0x1807bc4ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v9363;

    // 0x1807bc4b1: mov rax, qword ptr [rbp - 0x78]
    rax = v9267;

    // 0x1807bc4b5: sub r14, rax
    r14 = t209;

    // 0x1807bc4bc: add r14, rax
    r14 = v10188;

    // 0x1807bc4bf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9280;

    // 0x1807bc4c6: sub rax, rcx
    rax = t210;

    // 0x1807bc4cd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9350;

    // 0x1807bc4d1: sub rdi, rcx
    rdi = t211;

    // 0x1807bc4d4: add rcx, rax
    rcx = v10210;

    // 0x1807bc4d7: sub rdi, rax
    rdi = v10226;

    // 0x1807bc4de: add rdi, rcx
    rdi = v10234;

    // 0x1807bc4e1: mov r12, rdi
    r12 = v10254;

    // 0x1807bc4e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9293;

    // 0x1807bc4eb: mov rax, qword ptr [rbp - 0x90]
    rax = v9320;

    // 0x1807bc4f2: sub rcx, rax
    rcx = t212;

    // 0x1807bc4f9: sub r9, rax
    r9 = t213;

    // 0x1807bc4fc: add rax, rcx
    rax = v10266;

    // 0x1807bc4ff: sub r9, rcx
    r9 = v10280;

    // 0x1807bc506: mov r15, r8
    r15 = v10167;

    // 0x1807bc50d: add r9, rax
    r9 = v10288;

    // 0x1807bc515: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9113;

    // 0x1807bc519: mov r11d, edi
    r11 = t214;

    // 0x1807bc51c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9306;

    // 0x1807bc523: mov rcx, r10
    rcx = v10338;

    // 0x1807bc526: sub rcx, r11
    rcx = t215;

    // 0x1807bc534: mov rax, qword ptr [rbp - 0x70]
    rax = v9460;

    // 0x1807bc538: or rax, qword ptr [rbp - 0xb8]
    rax = t216;

    // 0x1807bc53f: mov rax, qword ptr [rbp - 0xb0]
    rax = v9196;

    // 0x1807bc546: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10091;

    // 0x1807bc563: mov r9, rax
    r9 = v10379;

    // 0x1807bc566: setne al
    rax = t217;

    // 0x1807bc569: or al, r8b
    rax = t218;

    // 0x1807bc56c: and al, sil
    rax = t219;

    // 0x1807bc56f: movzx eax, al
    rax = t220;

    // 0x1807bc572: or rax, r15
    rax = v10458;

    // 0x1807bc575: imul rax, rcx
    rax = t221;

    // 0x1807bc579: mov rsi, rdi
    rsi = v10333;

    // 0x1807bc57c: shl rsi, 0x20
    rsi = t222;

    // 0x1807bc580: mov r8, r10
    r8 = v10338;

    // 0x1807bc583: lea rcx, [rsi + r10]
    rcx = v10473;

    // 0x1807bc58a: mov rdx, rcx
    rdx = v10482;

    // 0x1807bc58d: sub rcx, rsi
    rcx = v10482;

    // 0x1807bc590: mov rsi, rdi
    rsi = v10333;

    // 0x1807bc593: shr rsi, 0xa
    rsi = t223;

    // 0x1807bc597: and esi, 0xfffff800
    rsi = t224;

    // 0x1807bc59d: mov ebx, edi
    rbx = t225;

    // 0x1807bc59f: shr ebx, 0xa
    rbx = t226;

    // 0x1807bc5a2: and ebx, 0x7ff
    rbx = t227;

    // 0x1807bc5a8: or ebx, esi
    rbx = t228;

    // 0x1807bc5aa: add rax, r11
    rax = t229;

    // 0x1807bc5b7: mov rsi, r10
    rsi = v10338;

    // 0x1807bc5bd: and rdx, r14
    rdx = t230;

    // 0x1807bc5c4: mov edi, ebx
    rdi = t228;

    // 0x1807bc5cc: adc ebx, r8d
    rbx = t231;

    // 0x1807bc5cf: and rcx, r14
    rcx = t232;

    // 0x1807bc5d5: sbb ebx, edi
    rbx = t231;

    // 0x1807bc5de: mov r15, r9
    r15 = v10438;

    // 0x1807bc5e1: mov edx, ebx
    rdx = t231;

    // 0x1807bc5e3: shl rbx, 0x2a
    rbx = t233;

    // 0x1807bc5e7: or rbx, rcx
    rbx = t234;

    // 0x1807bc5ef: mov rcx, rbx
    rcx = v10649;

    // 0x1807bc5f2: and rcx, rax
    rcx = t235;

    // 0x1807bc5f5: shr rbx, 0x1c
    rbx = t236;

    // 0x1807bc5f9: and rbx, rax
    rbx = t237;

    // 0x1807bc5fc: imul rdi, rcx, 0xdedbb38
    rdi = t238;

    // 0x1807bc603: mov rsi, rdi
    rsi = v10681;

    // 0x1807bc606: shl rsi, 0x1c
    rsi = t239;

    // 0x1807bc60a: imul rax, rbx, 0x67b16cf
    rax = t240;

    // 0x1807bc611: mov r8, rax
    r8 = v10694;

    // 0x1807bc614: shl r8, 0x1c
    r8 = t241;

    // 0x1807bc618: imul r11, rcx, 0x67b16cf
    r11 = t242;

    // 0x1807bc61f: add r8, r11
    r8 = t243;

    // 0x1807bc622: mov r9, r8
    r9 = v10711;

    // 0x1807bc625: add r8, rsi
    r8 = t244;

    // 0x1807bc632: and r9, rsi
    r9 = t245;

    // 0x1807bc635: and rsi, r8
    rsi = t246;

    // 0x1807bc642: and r12, r8
    r12 = t247;

    // 0x1807bc645: add r12, r12
    r12 = t248;

    // 0x1807bc652: add r8, r10
    r8 = t249;

    // 0x1807bc655: mov r10, r8
    r10 = v10764;

    // 0x1807bc658: sub r8, r12
    r8 = t250;

    // 0x1807bc65b: and edx, 0x3fc000
    rdx = t251;

    // 0x1807bc661: shr edx, 0xe
    rdx = t252;

    // 0x1807bc664: imul edx, edx, 0x67b16cf
    rdx = t253;

    // 0x1807bc66a: lea ecx, [rcx + rcx*8]
    rcx = t254;

    // 0x1807bc66d: add ecx, edx
    rcx = t255;

    // 0x1807bc66f: imul edx, ebx, 0xdedbb38
    rdx = t256;

    // 0x1807bc675: add ecx, edx
    rcx = t257;

    // 0x1807bc677: shr rax, 0x1c
    rax = t258;

    // 0x1807bc67b: add eax, ecx
    rax = t259;

    // 0x1807bc67d: shr rdi, 0x1c
    rdi = t260;

    // 0x1807bc681: add edi, eax
    rdi = t261;

    // 0x1807bc683: and r10, r14
    r10 = t262;

    // 0x1807bc686: mov rax, rsi
    rax = v10738;

    // 0x1807bc689: shr rax, 0x2a
    rax = t263;

    // 0x1807bc692: seta cl
    rcx = t264;

    // 0x1807bc698: adc ecx, edi
    rcx = t265;

    // 0x1807bc69a: shr rsi, 0x29
    rsi = t266;

    // 0x1807bc69e: mov edx, ecx
    rdx = t265;

    // 0x1807bc6a0: shl ecx, 0xf
    rcx = t267;

    // 0x1807bc6a3: or esi, ecx
    rsi = t268;

    // 0x1807bc6a5: shl edx, 0xe
    rdx = t269;

    // 0x1807bc6a8: and esi, 0xb1ef1
    rsi = t270;

    // 0x1807bc6bb: adc eax, edx
    rax = t271;

    // 0x1807bc6bd: and r8, r14
    r8 = t272;

    // 0x1807bc6c3: sbb eax, esi
    rax = t273;

    // 0x1807bc6c5: add eax, 0x258f78
    rax = t274;

    // 0x1807bc6ca: shl rax, 0x2a
    rax = t275;

    // 0x1807bc6ce: or rax, r8
    rax = t276;

    // 0x1807bc6d1: mov r10, qword ptr [rbp - 0x28]
    r10 = v10167;

    // 0x1807bc6d5: or r13, r10
    r13 = v11018;

    // 0x1807bc6d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9113;

    // 0x1807bc6dc: sub rcx, rax
    rcx = t277;

    // 0x1807bc6e3: add rcx, rax
    rcx = v11011;

    // 0x1807bc6f7: mov rax, qword ptr [rbp - 0x30]
    rax = v10336;

    // 0x1807bc6fb: imul rdx, rax
    rdx = t278;

    // 0x1807bc6ff: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9333;

    // 0x1807bc706: sub rax, r12
    rax = t279;

    // 0x1807bc709: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8718;

    // 0x1807bc711: sub rdx, r12
    rdx = t280;

    // 0x1807bc714: sub rdx, rax
    rdx = v11084;

    // 0x1807bc717: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8887;

    // 0x1807bc71f: add rdx, rax
    rdx = v11080;

    // 0x1807bc72c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8490;

    // 0x1807bc733: imul rsi, r11
    rsi = t281;

    // 0x1807bc741: add rdi, rsi
    rdi = t282;

    // 0x1807bc748: sub rsi, rdi
    rsi = v11118;

    // 0x1807bc755: lea r8, [rsi + r14]
    r8 = t283;

    // 0x1807bc75d: sub rsi, r8
    rsi = v11136;

    // 0x1807bc76a: add r9, rsi
    r9 = t284;

    // 0x1807bc76d: mov rax, qword ptr [rbp - 0x40]
    rax = v9208;

    // 0x1807bc775: mov r13, qword ptr [rbp - 0x18]
    r13 = v9484;

    // 0x1807bc779: or rax, r13
    rax = v11176;

    // 0x1807bc77c: or rax, r10
    rax = v11018;

    // 0x1807bc77f: add r12, rdx
    r12 = v11068;

    // 0x1807bc789: add rdx, r12
    rdx = v11192;

    // 0x1807bc793: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8373;

    // 0x1807bc79a: mov r12, qword ptr [rbp - 0x50]
    r12 = v9254;

    // 0x1807bc79e: lea rax, [r12 + rdx]
    rax = t285;

    // 0x1807bc7ac: sub rcx, rax
    rcx = t286;

    // 0x1807bc7b3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9555;

    // 0x1807bc7ba: sub rbx, rdx
    rbx = t287;

    // 0x1807bc7bd: sub rbx, rcx
    rbx = v11253;

    // 0x1807bc7ca: add rdx, rbx
    rdx = t288;

    // 0x1807bc7cd: add rcx, rax
    rcx = v11235;

    // 0x1807bc7d4: add rcx, rdx
    rcx = v11279;

    // 0x1807bc7e1: sub rax, rcx
    rax = t289;

    // 0x1807bc7ee: add rdx, rcx
    rdx = t290;

    // 0x1807bc7f1: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9935;

    // 0x1807bc7fc: add rdx, rax
    rdx = v11311;

    // 0x1807bc806: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8916;

    // 0x1807bc80d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9988;

    // 0x1807bc811: sub rdx, rcx
    rdx = t291;

    // 0x1807bc81e: add rax, rdx
    rax = t292;

    // 0x1807bc821: add rcx, r12
    rcx = t293;

    // 0x1807bc824: mov rdx, rcx
    rdx = v11366;

    // 0x1807bc831: add rcx, rdx
    rcx = t294;

    // 0x1807bc838: add rcx, rax
    rcx = v11378;

    // 0x1807bc84c: mov rax, r11
    rax = v11116;

    // 0x1807bc84f: imul rax, rcx
    rax = t295;

    // 0x1807bc853: sub rsi, r9
    rsi = v11152;

    // 0x1807bc856: add rcx, rsi
    rcx = t296;

    // 0x1807bc85d: sub rsi, rcx
    rsi = v11417;

    // 0x1807bc86a: add rdx, rsi
    rdx = t297;

    // 0x1807bc872: sub rsi, rdx
    rsi = v11437;

    // 0x1807bc875: add rsi, r14
    rsi = t298;

    // 0x1807bc87c: add rax, qword ptr [rbp - 0xf0]
    rax = t299;

    // 0x1807bc883: add rax, rdi
    rax = v11479;

    // 0x1807bc886: add rax, r8
    rax = v11487;

    // 0x1807bc889: add rax, r9
    rax = v11495;

    // 0x1807bc88c: add rax, rcx
    rax = v11503;

    // 0x1807bc88f: add rax, rdx
    rax = v11511;

    // 0x1807bc892: add rax, rsi
    rax = v11519;

    // 0x1807bc89f: add rcx, rax
    rcx = t300;

    // 0x1807bc8a2: add rcx, qword ptr [rbp - 0x10]
    rcx = t301;

    // 0x1807bc8a6: mov r12, r15
    r12 = v10638;

    // 0x1807bc8b0: pop rbp
    rbp = v6888;

    // 0x1803c1e80: mov rsp, r12
    rsp = v11553;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7146;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10178;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10262;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10321;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7037;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10202;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6858;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7086;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7342;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10545;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7149;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6878;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11041;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11212;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7138;

    // 0x1803c1e90: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t309;
    *(uint8_t*)0x7fff001fee7e = t310;
    *(uint8_t*)0x7fff001fee7d = t311;
    *(uint8_t*)0x7fff001fee7c = t312;
    *(uint8_t*)0x7fff001fee7b = t313;
    *(uint8_t*)0x7fff001fee7a = t314;
    *(uint8_t*)0x7fff001fee79 = t315;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t323;
    *(uint8_t*)0x7fff001feebe = t324;
    *(uint8_t*)0x7fff001feebd = t325;
    *(uint8_t*)0x7fff001feebc = t326;
    *(uint8_t*)0x7fff001feebb = t327;
    *(uint8_t*)0x7fff001feeba = t328;
    *(uint8_t*)0x7fff001feeb9 = t329;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t330;
    *(uint8_t*)0x7fff001feec6 = t331;
    *(uint8_t*)0x7fff001feec5 = t332;
    *(uint8_t*)0x7fff001feec4 = t333;
    *(uint8_t*)0x7fff001feec3 = t334;
    *(uint8_t*)0x7fff001feec2 = t335;
    *(uint8_t*)0x7fff001feec1 = t336;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t337;
    *(uint8_t*)0x7fff001feee6 = t338;
    *(uint8_t*)0x7fff001feee5 = t339;
    *(uint8_t*)0x7fff001feee4 = t340;
    *(uint8_t*)0x7fff001feee3 = t341;
    *(uint8_t*)0x7fff001feee2 = t342;
    *(uint8_t*)0x7fff001feee1 = t343;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t344;
    *(uint8_t*)0x7fff001feefe = t345;
    *(uint8_t*)0x7fff001feefd = t346;
    *(uint8_t*)0x7fff001feefc = t347;
    *(uint8_t*)0x7fff001feefb = t348;
    *(uint8_t*)0x7fff001feefa = t349;
    *(uint8_t*)0x7fff001feef9 = t350;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t351;
    *(uint8_t*)0x7fff001fef0e = t352;
    *(uint8_t*)0x7fff001fef0d = t353;
    *(uint8_t*)0x7fff001fef0c = t354;
    *(uint8_t*)0x7fff001fef0b = t355;
    *(uint8_t*)0x7fff001fef0a = t356;
    *(uint8_t*)0x7fff001fef09 = t357;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t358;
    *(uint8_t*)0x7fff001fef36 = t359;
    *(uint8_t*)0x7fff001fef35 = t360;
    *(uint8_t*)0x7fff001fef34 = t361;
    *(uint8_t*)0x7fff001fef33 = t362;
    *(uint8_t*)0x7fff001fef32 = t363;
    *(uint8_t*)0x7fff001fef31 = t364;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t372;
    *(uint8_t*)0x7fff001fef7e = t373;
    *(uint8_t*)0x7fff001fef7d = t374;
    *(uint8_t*)0x7fff001fef7c = t375;
    *(uint8_t*)0x7fff001fef7b = t376;
    *(uint8_t*)0x7fff001fef7a = t377;
    *(uint8_t*)0x7fff001fef79 = t378;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t379;
    *(uint8_t*)0x7fff001fefbe = t380;
    *(uint8_t*)0x7fff001fefbd = t381;
    *(uint8_t*)0x7fff001fefbc = t382;
    *(uint8_t*)0x7fff001fefbb = t383;
    *(uint8_t*)0x7fff001fefba = t384;
    *(uint8_t*)0x7fff001fefb9 = t385;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c67f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180aa3926: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180aa3937: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18070e9a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18070e9b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18070e9f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7799014973aad0d;

    // 0x18070ea01: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7799014973aad0e;

    // 0x18070ea1e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xfb38637fa425bbf2;

    // 0x18070ea2e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xfb38637fa425bbf1;

    // 0x18070ea43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t393;
    *(uint8_t*)0x7fff001fed8e = t394;
    *(uint8_t*)0x7fff001fed8d = t395;
    *(uint8_t*)0x7fff001fed8c = t396;
    *(uint8_t*)0x7fff001fed8b = t397;
    *(uint8_t*)0x7fff001fed8a = t398;
    *(uint8_t*)0x7fff001fed89 = t399;
    *(uint64_t*)0x7fff001fed88 = v2920;

    // 0x18070ea89: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x18070eb54: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c652405431dd28e;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t400;

    // 0x18070ec6c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t401;
    *(uint8_t*)0x7fff001fedf6 = t402;
    *(uint8_t*)0x7fff001fedf5 = t403;
    *(uint8_t*)0x7fff001fedf4 = t404;
    *(uint8_t*)0x7fff001fedf3 = t405;
    *(uint8_t*)0x7fff001fedf2 = t406;
    *(uint8_t*)0x7fff001fedf1 = t407;
    *(uint64_t*)0x7fff001fedf0 = v3542;

    // 0x18070ec7a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x18070ec87: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3574;

    // 0x18070ec97: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3599;

    // 0x18070ecbd: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x18070ecf5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bf1d41320c4d2e5;

    // 0x18070ed25: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3777;

    // 0x18070ed33: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3806;

    // 0x18070ee19: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4072;

    // 0x18070ee63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7672ec7d85147a8;

    // 0x18070ee73: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4179;

    // 0x18070eec7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5f3e219b287c6cf6;

    // 0x18070eeca: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x18070ef93: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x18070efaf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x18070efe4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf26af7030af4bcbe;

    // 0x18070f03f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4754;

    // 0x18070f060: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x18070f090: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4860;

    // 0x18070f0e3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v4971;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t415;

    // 0x18070f24c: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4652;

    // 0x18070f257: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5458;

    // 0x18070f262: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v5480;

    // 0x18070f2de: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t423;
    *(uint8_t*)0x7fff001fee2e = t424;
    *(uint8_t*)0x7fff001fee2d = t425;
    *(uint8_t*)0x7fff001fee2c = t426;
    *(uint8_t*)0x7fff001fee2b = t427;
    *(uint8_t*)0x7fff001fee2a = t428;
    *(uint8_t*)0x7fff001fee29 = t429;
    *(uint64_t*)0x7fff001fee28 = v5645;

    // 0x18070f2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x18070f308: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f355: cmp edi, esi
    *(bytes<0>*)<sym> = 0x30000;

    // 0x18070f35a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f3d6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x18070f3f2: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x18070f43b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xf7e00000;

    // 0x18070f441: cmp edi, eax
    *(bytes<0>*)<sym> = 0x4710862;

    // 0x18070f484: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1eff1fe0;

    // 0x18070f490: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfeff1fe0;

    // 0x18070f49c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x18817874;

    // 0x18070f4a7: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6332;

    // 0x18070f4af: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v6345;

    // 0x18070f4b4: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t444;
    *(uint8_t*)0x7fff001feebe = t445;
    *(uint8_t*)0x7fff001feebd = t446;
    *(uint8_t*)0x7fff001feebc = t447;
    *(uint8_t*)0x7fff001feebb = t448;
    *(uint8_t*)0x7fff001feeba = t449;
    *(uint8_t*)0x7fff001feeb9 = t450;
    *(uint64_t*)0x7fff001feeb8 = v5159;

    // 0x18070f4b9: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v5389;

    // 0x18070f4c5: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
    *(uint64_t*)0x7fff001fef08 = v6380;

    // 0x18070f4cf: mov qword ptr [r12 + 0xf8], r10
    *(uint64_t*)0x7fff001fef38 = v5554;

    // 0x18070f516: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x18070f555: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6562;

    // 0x18070f575: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6591;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t472;
    *(uint8_t*)0x7fff001feff6 = t473;
    *(uint8_t*)0x7fff001feff5 = t474;
    *(uint8_t*)0x7fff001feff4 = t475;
    *(uint8_t*)0x7fff001feff3 = t476;
    *(uint8_t*)0x7fff001feff2 = t477;
    *(uint8_t*)0x7fff001feff1 = t478;
    *(uint64_t*)0x7fff001feff0 = v6874;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t479;
    *(uint8_t*)0x7fff001fefee = t480;
    *(uint8_t*)0x7fff001fefed = t481;
    *(uint8_t*)0x7fff001fefec = t482;
    *(uint8_t*)0x7fff001fefeb = t483;
    *(uint8_t*)0x7fff001fefea = t484;
    *(uint8_t*)0x7fff001fefe9 = t485;
    *(uint64_t*)0x7fff001fefe8 = v6832;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t486;
    *(uint8_t*)0x7fff001fefe6 = t487;
    *(uint8_t*)0x7fff001fefe5 = t488;
    *(uint8_t*)0x7fff001fefe4 = t489;
    *(uint8_t*)0x7fff001fefe3 = t490;
    *(uint8_t*)0x7fff001fefe2 = t491;
    *(uint8_t*)0x7fff001fefe1 = t492;
    *(uint64_t*)0x7fff001fefe0 = v6866;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t494;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v7146;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t502;
    *(uint8_t*)0x7fff001fee36 = t503;
    *(uint8_t*)0x7fff001fee35 = t504;
    *(uint8_t*)0x7fff001fee34 = t505;
    *(uint8_t*)0x7fff001fee33 = t506;
    *(uint8_t*)0x7fff001fee32 = t507;
    *(uint8_t*)0x7fff001fee31 = t508;
    *(uint64_t*)0x7fff001fee30 = v7141;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t509;
    *(uint8_t*)0x7fff001fee2e = t510;
    *(uint8_t*)0x7fff001fee2d = t511;
    *(uint8_t*)0x7fff001fee2c = t512;
    *(uint8_t*)0x7fff001fee2b = t513;
    *(uint8_t*)0x7fff001fee2a = t514;
    *(uint8_t*)0x7fff001fee29 = t515;
    *(uint64_t*)0x7fff001fee28 = t57;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t516;
    *(uint8_t*)0x7fff001fee56 = t517;
    *(uint8_t*)0x7fff001fee55 = t518;
    *(uint8_t*)0x7fff001fee54 = t519;
    *(uint8_t*)0x7fff001fee53 = t520;
    *(uint8_t*)0x7fff001fee52 = t521;
    *(uint8_t*)0x7fff001fee51 = t515;
    *(uint64_t*)0x7fff001fee50 = v7204;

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
    *(uint8_t*)0x7fff001fee7f = t522;
    *(uint8_t*)0x7fff001fee7e = t523;
    *(uint8_t*)0x7fff001fee7d = t524;
    *(uint8_t*)0x7fff001fee7c = t525;
    *(uint8_t*)0x7fff001fee7b = t526;
    *(uint8_t*)0x7fff001fee7a = t527;
    *(uint8_t*)0x7fff001fee79 = t528;
    *(uint64_t*)0x7fff001fee78 = v7128;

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
    *(uint8_t*)0x7fff001fee2f = t502;
    *(uint8_t*)0x7fff001fee2e = t503;
    *(uint8_t*)0x7fff001fee2d = t504;
    *(uint8_t*)0x7fff001fee2c = t505;
    *(uint8_t*)0x7fff001fee2b = t506;
    *(uint8_t*)0x7fff001fee2a = t507;
    *(uint8_t*)0x7fff001fee29 = t508;
    *(uint64_t*)0x7fff001fee28 = v7218;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
    *(uint64_t*)0x7fff001fee20 = v7143;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7329;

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
    *(uint8_t*)0x7fff001feebf = t536;
    *(uint8_t*)0x7fff001feebe = t537;
    *(uint8_t*)0x7fff001feebd = t538;
    *(uint8_t*)0x7fff001feebc = t539;
    *(uint8_t*)0x7fff001feebb = t540;
    *(uint8_t*)0x7fff001feeba = t541;
    *(uint8_t*)0x7fff001feeb9 = t542;
    *(uint64_t*)0x7fff001feeb8 = v7007;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
    *(uint64_t*)0x7fff001feec0 = v7126;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t543;
    *(uint8_t*)0x7fff001feece = t544;
    *(uint8_t*)0x7fff001feecd = t545;
    *(uint8_t*)0x7fff001feecc = t546;
    *(uint8_t*)0x7fff001feecb = t547;
    *(uint8_t*)0x7fff001feeca = t548;
    *(uint8_t*)0x7fff001feec9 = t549;
    *(uint64_t*)0x7fff001feec8 = v7037;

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
    *(uint8_t*)0x7fff001feee7 = t550;
    *(uint8_t*)0x7fff001feee6 = t551;
    *(uint8_t*)0x7fff001feee5 = t552;
    *(uint8_t*)0x7fff001feee4 = t553;
    *(uint8_t*)0x7fff001feee3 = t554;
    *(uint8_t*)0x7fff001feee2 = t555;
    *(uint8_t*)0x7fff001feee1 = t556;
    *(uint64_t*)0x7fff001feee0 = v6854;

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
    *(uint8_t*)0x7fff001feeff = t557;
    *(uint8_t*)0x7fff001feefe = t558;
    *(uint8_t*)0x7fff001feefd = t559;
    *(uint8_t*)0x7fff001feefc = t560;
    *(uint8_t*)0x7fff001feefb = t561;
    *(uint8_t*)0x7fff001feefa = t562;
    *(uint8_t*)0x7fff001feef9 = t563;
    *(uint64_t*)0x7fff001feef8 = v6858;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t502;
    *(uint8_t*)0x7fff001fee36 = t503;
    *(uint8_t*)0x7fff001fee35 = t504;
    *(uint8_t*)0x7fff001fee34 = t505;
    *(uint8_t*)0x7fff001fee33 = t506;
    *(uint8_t*)0x7fff001fee32 = t507;
    *(uint8_t*)0x7fff001fee31 = t508;
    *(uint64_t*)0x7fff001fee30 = v7345;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7493;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t502;
    *(uint8_t*)0x7fff001fef0e = t503;
    *(uint8_t*)0x7fff001fef0d = t504;
    *(uint8_t*)0x7fff001fef0c = t505;
    *(uint8_t*)0x7fff001fef0b = t506;
    *(uint8_t*)0x7fff001fef0a = t507;
    *(uint8_t*)0x7fff001fef09 = t508;
    *(uint64_t*)0x7fff001fef08 = v7086;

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
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v7342;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6868;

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
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
    *(uint64_t*)0x7fff001fef60 = v7149;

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
    *(uint8_t*)0x7fff001fef7f = t578;
    *(uint8_t*)0x7fff001fef7e = t579;
    *(uint8_t*)0x7fff001fef7d = t580;
    *(uint8_t*)0x7fff001fef7c = t581;
    *(uint8_t*)0x7fff001fef7b = t582;
    *(uint8_t*)0x7fff001fef7a = t583;
    *(uint8_t*)0x7fff001fef79 = t584;
    *(uint64_t*)0x7fff001fef78 = v6878;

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
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v7506;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
    *(uint64_t*)0x7fff001fefb8 = v6888;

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
    *(uint8_t*)0x7fff001fefd7 = t592;
    *(uint8_t*)0x7fff001fefd6 = t593;
    *(uint8_t*)0x7fff001fefd5 = t594;
    *(uint8_t*)0x7fff001fefd4 = t595;
    *(uint8_t*)0x7fff001fefd3 = t596;
    *(uint8_t*)0x7fff001fefd2 = t597;
    *(uint8_t*)0x7fff001fefd1 = t598;
    *(uint64_t*)0x7fff001fefd0 = v7138;

    // 0x180407d57: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7772;

    // 0x18018998c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7805;

    // 0x18018999d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7826;

    // 0x1807bbcfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v6888;

    // 0x1807bbd0c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v7887;

    // 0x1807bbd2f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4663679164deea1c;

    // 0x1807bbe72: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7921;

    // 0x1807bbe7a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v8269;

    // 0x1807bbe8b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8286;

    // 0x1807bbea4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t599;
    *(uint8_t*)0x7fff001fed66 = t600;
    *(uint8_t*)0x7fff001fed65 = t601;
    *(uint8_t*)0x7fff001fed64 = t602;
    *(uint8_t*)0x7fff001fed63 = t603;
    *(uint8_t*)0x7fff001fed62 = t604;
    *(uint8_t*)0x7fff001fed61 = t605;
    *(uint64_t*)0x7fff001fed60 = v8316;

    // 0x1807bbeb0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t606;
    *(uint8_t*)0x7fff001fee0e = t607;
    *(uint8_t*)0x7fff001fee0d = t608;
    *(uint8_t*)0x7fff001fee0c = t609;
    *(uint8_t*)0x7fff001fee0b = t610;
    *(uint8_t*)0x7fff001fee0a = t611;
    *(uint8_t*)0x7fff001fee09 = t612;
    *(uint64_t*)0x7fff001fee08 = v8335;

    // 0x1807bbebc: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8358;

    // 0x1807bbec3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t613;
    *(uint8_t*)0x7fff001fed4e = t614;
    *(uint8_t*)0x7fff001fed4d = t615;
    *(uint8_t*)0x7fff001fed4c = t616;
    *(uint8_t*)0x7fff001fed4b = t617;
    *(uint8_t*)0x7fff001fed4a = t618;
    *(uint8_t*)0x7fff001fed49 = t619;
    *(uint64_t*)0x7fff001fed48 = v8373;

    // 0x1807bbf19: cmp rbx, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x1807bbf24: and ecx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1807bbf26: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t622;
    *(uint8_t*)0x7fff001fed56 = t623;
    *(uint8_t*)0x7fff001fed55 = t624;
    *(uint8_t*)0x7fff001fed54 = t625;
    *(uint8_t*)0x7fff001fed53 = t626;
    *(uint8_t*)0x7fff001fed52 = t627;
    *(uint8_t*)0x7fff001fed51 = t628;
    *(uint64_t*)0x7fff001fed50 = v8490;

    // 0x1807bbf3d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdf50c3c47ede9a36;

    // 0x1807bbfee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8718;

    // 0x1807bc049: cmp r13, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x1807bc07f: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8887;

    // 0x1807bc08d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t630;
    *(uint8_t*)0x7fff001fed5e = t631;
    *(uint8_t*)0x7fff001fed5d = t632;
    *(uint8_t*)0x7fff001fed5c = t633;
    *(uint8_t*)0x7fff001fed5b = t634;
    *(uint8_t*)0x7fff001fed5a = t635;
    *(uint8_t*)0x7fff001fed59 = t636;
    *(uint64_t*)0x7fff001fed58 = v8916;

    // 0x1807bc0b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8951c4e5bc9fb3ab;

    // 0x1807bc0bb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1807bc0c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8951c4e5bc9fb3ac;

    // 0x1807bc193: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9208;

    // 0x1807bc19e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t637;
    *(uint8_t*)0x7fff001fed7e = t638;
    *(uint8_t*)0x7fff001fed7d = t639;
    *(uint8_t*)0x7fff001fed7c = t640;
    *(uint8_t*)0x7fff001fed7b = t641;
    *(uint8_t*)0x7fff001fed7a = t642;
    *(uint8_t*)0x7fff001fed79 = t643;
    *(uint64_t*)0x7fff001fed78 = v9225;

    // 0x1807bc1a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v9196;

    // 0x1807bc1af: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xfe;
    *(uint8_t*)0x7fff001fede6 = 0x32;
    *(uint8_t*)0x7fff001fede5 = 0xf5;
    *(uint8_t*)0x7fff001fede4 = 0x74;
    *(uint8_t*)0x7fff001fede3 = 0x29;
    *(uint8_t*)0x7fff001fede2 = 0x40;
    *(uint8_t*)0x7fff001fede1 = 0xb0;
    *(uint64_t*)0x7fff001fede0 = v9254;

    // 0x1807bc1ba: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t644;
    *(uint8_t*)0x7fff001fedbe = t645;
    *(uint8_t*)0x7fff001fedbd = t646;
    *(uint8_t*)0x7fff001fedbc = t647;
    *(uint8_t*)0x7fff001fedbb = t648;
    *(uint8_t*)0x7fff001fedba = t649;
    *(uint8_t*)0x7fff001fedb9 = t650;
    *(uint64_t*)0x7fff001fedb8 = v9267;

    // 0x1807bc1c5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t651;
    *(uint8_t*)0x7fff001fedae = t652;
    *(uint8_t*)0x7fff001fedad = t653;
    *(uint8_t*)0x7fff001fedac = t654;
    *(uint8_t*)0x7fff001fedab = t655;
    *(uint8_t*)0x7fff001fedaa = t656;
    *(uint8_t*)0x7fff001feda9 = t657;
    *(uint64_t*)0x7fff001feda8 = v9280;

    // 0x1807bc1d3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t658;
    *(uint8_t*)0x7fff001fed9e = t659;
    *(uint8_t*)0x7fff001fed9d = t660;
    *(uint8_t*)0x7fff001fed9c = t661;
    *(uint8_t*)0x7fff001fed9b = t662;
    *(uint8_t*)0x7fff001fed9a = t663;
    *(uint8_t*)0x7fff001fed99 = t664;
    *(uint64_t*)0x7fff001fed98 = v9293;

    // 0x1807bc1e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9306;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    *(bytes<0>*)<sym> = t665;

    // 0x1807bc1ee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v9320;

    // 0x1807bc1fc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t670;
    *(uint8_t*)0x7fff001fed6e = t671;
    *(uint8_t*)0x7fff001fed6d = t672;
    *(uint8_t*)0x7fff001fed6c = t673;
    *(uint8_t*)0x7fff001fed6b = t674;
    *(uint8_t*)0x7fff001fed6a = t675;
    *(uint8_t*)0x7fff001fed69 = t676;
    *(uint64_t*)0x7fff001fed68 = v9333;

    // 0x1807bc212: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9350;

    // 0x1807bc21a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9363;

    // 0x1807bc22b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
    *(uint64_t*)0x7fff001fedf8 = v9113;

    // 0x1807bc26c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t677;
    *(uint8_t*)0x7fff001fedc6 = t678;
    *(uint8_t*)0x7fff001fedc5 = t679;
    *(uint8_t*)0x7fff001fedc4 = t680;
    *(uint8_t*)0x7fff001fedc3 = t681;
    *(uint8_t*)0x7fff001fedc2 = t682;
    *(uint8_t*)0x7fff001fedc1 = t683;
    *(uint64_t*)0x7fff001fedc0 = v9460;

    // 0x1807bc280: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9484;

    // 0x1807bc2b3: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t684;
    *(uint8_t*)0x7fff001fed96 = t685;
    *(uint8_t*)0x7fff001fed95 = t686;
    *(uint8_t*)0x7fff001fed94 = t687;
    *(uint8_t*)0x7fff001fed93 = t688;
    *(uint8_t*)0x7fff001fed92 = t689;
    *(uint8_t*)0x7fff001fed91 = t690;
    *(uint64_t*)0x7fff001fed90 = v9555;

    // 0x1807bc386: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9801;

    // 0x1807bc3e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x47e569fe8b0951f6;

    // 0x1807bc429: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x38;
    *(uint8_t*)0x7fff001fedd6 = 0x7b;
    *(uint8_t*)0x7fff001fedd5 = 0xf;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x76;
    *(uint8_t*)0x7fff001fedd2 = 0xa4;
    *(uint8_t*)0x7fff001fedd1 = 0x7b;
    *(uint64_t*)0x7fff001fedd0 = v9988;

    // 0x1807bc45d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9935;

    // 0x1807bc46b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t691;
    *(uint8_t*)0x7fff001fee26 = t692;
    *(uint8_t*)0x7fff001fee25 = t693;
    *(uint8_t*)0x7fff001fee24 = t694;
    *(uint8_t*)0x7fff001fee23 = t695;
    *(uint8_t*)0x7fff001fee22 = t696;
    *(uint8_t*)0x7fff001fee21 = t697;
    *(uint64_t*)0x7fff001fee20 = v10091;

    // 0x1807bc509: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10167;

    // 0x1807bc519: mov r11d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x1807bc529: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t699;
    *(uint8_t*)0x7fff001fee06 = t700;
    *(uint8_t*)0x7fff001fee05 = t701;
    *(uint8_t*)0x7fff001fee04 = t702;
    *(uint8_t*)0x7fff001fee03 = t506;
    *(uint8_t*)0x7fff001fee02 = t507;
    *(uint8_t*)0x7fff001fee01 = t508;
    *(uint64_t*)0x7fff001fee00 = v10336;

    // 0x1807bc54a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v10381;

    // 0x1807bc54d: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10178;

    // 0x1807bc551: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t710;
    *(uint8_t*)0x7fff001feebe = t711;
    *(uint8_t*)0x7fff001feebd = t712;
    *(uint8_t*)0x7fff001feebc = t713;
    *(uint8_t*)0x7fff001feebb = t714;
    *(uint8_t*)0x7fff001feeba = t715;
    *(uint8_t*)0x7fff001feeb9 = t716;
    *(uint64_t*)0x7fff001feeb8 = v10262;

    // 0x1807bc555: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t717;
    *(uint8_t*)0x7fff001feec6 = t718;
    *(uint8_t*)0x7fff001feec5 = t719;
    *(uint8_t*)0x7fff001feec4 = t720;
    *(uint8_t*)0x7fff001feec3 = t575;
    *(uint8_t*)0x7fff001feec2 = t576;
    *(uint8_t*)0x7fff001feec1 = t577;
    *(uint64_t*)0x7fff001feec0 = v10321;

    // 0x1807bc55c: mov qword ptr [rax + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t721;
    *(uint8_t*)0x7fff001feee6 = t722;
    *(uint8_t*)0x7fff001feee5 = t723;
    *(uint8_t*)0x7fff001feee4 = t724;
    *(uint8_t*)0x7fff001feee3 = t725;
    *(uint8_t*)0x7fff001feee2 = t726;
    *(uint8_t*)0x7fff001feee1 = t727;
    *(uint64_t*)0x7fff001feee0 = v10202;

    // 0x1807bc56f: movzx eax, al
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x1807bc597: and esi, 0xfffff800
    *(bytes<0>*)<sym> = t730;

    // 0x1807bc59d: mov ebx, edi
    *(bytes<0>*)<sym> = t698;

    // 0x1807bc59f: shr ebx, 0xa
    *(bytes<0>*)<sym> = t731;

    // 0x1807bc5a2: and ebx, 0x7ff
    *(bytes<0>*)<sym> = t732;

    // 0x1807bc5a8: or ebx, esi
    *(bytes<0>*)<sym> = t733;

    // 0x1807bc5c9: cmp rdx, rsi
    *(bytes<0>*)<sym> = v10564;

    // 0x1807bc5cc: adc ebx, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x1807bc5d2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bc5d7: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t735;
    *(uint8_t*)0x7fff001fef3e = t736;
    *(uint8_t*)0x7fff001fef3d = t737;
    *(uint8_t*)0x7fff001fef3c = t738;
    *(uint8_t*)0x7fff001fef3b = t739;
    *(uint8_t*)0x7fff001fef3a = t740;
    *(uint8_t*)0x7fff001fef39 = t741;
    *(uint64_t*)0x7fff001fef38 = v10545;

    // 0x1807bc65b: and edx, 0x3fc000
    *(bytes<0>*)<sym> = t742;

    // 0x1807bc661: shr edx, 0xe
    *(bytes<0>*)<sym> = t743;

    // 0x1807bc664: imul edx, edx, 0x67b16cf
    *(bytes<0>*)<sym> = t744;

    // 0x1807bc66a: lea ecx, [rcx + rcx*8]
    *(bytes<0>*)<sym> = t745;

    // 0x1807bc66d: add ecx, edx
    *(bytes<0>*)<sym> = t746;

    // 0x1807bc66f: imul edx, ebx, 0xdedbb38
    *(bytes<0>*)<sym> = t747;

    // 0x1807bc675: add ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x1807bc67b: add eax, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x1807bc681: add edi, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1807bc68f: cmp r11, r9
    *(bytes<0>*)<sym> = t751;

    // 0x1807bc695: cmp rsi, r9
    *(bytes<0>*)<sym> = t752;

    // 0x1807bc698: adc ecx, edi
    *(bytes<0>*)<sym> = t753;

    // 0x1807bc6a0: shl ecx, 0xf
    *(bytes<0>*)<sym> = t754;

    // 0x1807bc6a3: or esi, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x1807bc6a5: shl edx, 0xe
    *(bytes<0>*)<sym> = t756;

    // 0x1807bc6a8: and esi, 0xb1ef1
    *(bytes<0>*)<sym> = t757;

    // 0x1807bc6b8: cmp r10, rcx
    *(bytes<0>*)<sym> = t758;

    // 0x1807bc6bb: adc eax, edx
    *(bytes<0>*)<sym> = t759;

    // 0x1807bc6c0: cmp r10, r8
    *(bytes<0>*)<sym> = t760;

    // 0x1807bc6c3: sbb eax, esi
    *(bytes<0>*)<sym> = t761;

    // 0x1807bc6c5: add eax, 0x258f78
    *(bytes<0>*)<sym> = t762;

    // 0x1807bc6e6: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t763;
    *(uint8_t*)0x7fff001fefb6 = t764;
    *(uint8_t*)0x7fff001fefb5 = t765;
    *(uint8_t*)0x7fff001fefb4 = t766;
    *(uint8_t*)0x7fff001fefb3 = t767;
    *(uint8_t*)0x7fff001fefb2 = t768;
    *(uint8_t*)0x7fff001fefb1 = t769;
    *(uint64_t*)0x7fff001fefb0 = v11041;

    // 0x1807bc78c: mov qword ptr [r15 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t770;
    *(uint8_t*)0x7fff001fefbe = t771;
    *(uint8_t*)0x7fff001fefbd = t772;
    *(uint8_t*)0x7fff001fefbc = t773;
    *(uint8_t*)0x7fff001fefbb = t774;
    *(uint8_t*)0x7fff001fefba = t775;
    *(uint8_t*)0x7fff001fefb9 = t776;
    *(uint64_t*)0x7fff001fefb8 = v11212;

    // 0x1807bc7ff: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v11325;

    // 0x1807bc83b: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v11390;

    // 0x1803c1e83: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1e88;

    // 0x1803c1e90: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1e92;

    // 0x963de34e9aad644d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t791;
    *(uint8_t*)0x963de34e9aad644d = t791;

    // 0x963de34e9aad644f: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t792;
    *(uint8_t*)0x963de34e9aad644d = t792;

    // 0x963de34e9aad6451: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t793;
    *(uint8_t*)0x963de34e9aad644d = t793;

    // 0x963de34e9aad6453: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t794;
    *(uint8_t*)0x963de34e9aad644d = t794;

    // 0x963de34e9aad6455: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t795;
    *(uint8_t*)0x963de34e9aad644d = t795;

    // 0x963de34e9aad6457: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t796;
    *(uint8_t*)0x963de34e9aad644d = t796;

    // 0x963de34e9aad6459: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t797;
    *(uint8_t*)0x963de34e9aad644d = t797;

    // 0x963de34e9aad645b: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t798;
    *(uint8_t*)0x963de34e9aad644d = t798;

    // 0x963de34e9aad645d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t799;
    *(uint8_t*)0x963de34e9aad644d = t799;

    // 0x963de34e9aad645f: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t800;
    *(uint8_t*)0x963de34e9aad644d = t800;

    // 0x963de34e9aad6461: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t801;
    *(uint8_t*)0x963de34e9aad644d = t801;

    // 0x963de34e9aad6463: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t802;
    *(uint8_t*)0x963de34e9aad644d = t802;

    // 0x963de34e9aad6465: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t803;
    *(uint8_t*)0x963de34e9aad644d = t803;

    // 0x963de34e9aad6467: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t804;
    *(uint8_t*)0x963de34e9aad644d = t804;

    // 0x963de34e9aad6469: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t805;
    *(uint8_t*)0x963de34e9aad644d = t805;

    // 0x963de34e9aad646b: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t806;
    *(uint8_t*)0x963de34e9aad644d = t806;

    // 0x963de34e9aad646d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t807;
    *(uint8_t*)0x963de34e9aad644d = t807;

    // 0x963de34e9aad646f: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t808;
    *(uint8_t*)0x963de34e9aad644d = t808;

    // 0x963de34e9aad6471: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t809;
    *(uint8_t*)0x963de34e9aad644d = t809;

    // 0x963de34e9aad6473: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t810;
    *(uint8_t*)0x963de34e9aad644d = t810;

    // 0x963de34e9aad6475: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t811;
    *(uint8_t*)0x963de34e9aad644d = t811;

    // 0x963de34e9aad6477: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t812;
    *(uint8_t*)0x963de34e9aad644d = t812;

    // 0x963de34e9aad6479: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t813;
    *(uint8_t*)0x963de34e9aad644d = t813;

    // 0x963de34e9aad647b: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t814;
    *(uint8_t*)0x963de34e9aad644d = t814;

    // 0x963de34e9aad647d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t815;
    *(uint8_t*)0x963de34e9aad644d = t815;

    // 0x963de34e9aad647f: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t816;
    *(uint8_t*)0x963de34e9aad644d = t816;

    // 0x963de34e9aad6481: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t817;
    *(uint8_t*)0x963de34e9aad644d = t817;

    // 0x963de34e9aad6483: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t818;
    *(uint8_t*)0x963de34e9aad644d = t818;

    // 0x963de34e9aad6485: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t819;
    *(uint8_t*)0x963de34e9aad644d = t819;

    // 0x963de34e9aad6487: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t820;
    *(uint8_t*)0x963de34e9aad644d = t820;

    // 0x963de34e9aad6489: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t821;
    *(uint8_t*)0x963de34e9aad644d = t821;

    // 0x963de34e9aad648b: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t822;
    *(uint8_t*)0x963de34e9aad644d = t822;

    // 0x963de34e9aad648d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t823;
    *(uint8_t*)0x963de34e9aad644d = t823;

    // 0x963de34e9aad648f: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t824;
    *(uint8_t*)0x963de34e9aad644d = t824;

    // 0x963de34e9aad6491: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t825;
    *(uint8_t*)0x963de34e9aad644d = t825;

    // 0x963de34e9aad6493: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t826;
    *(uint8_t*)0x963de34e9aad644d = t826;

    // 0x963de34e9aad6495: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t827;
    *(uint8_t*)0x963de34e9aad644d = t827;

    // 0x963de34e9aad6497: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t828;
    *(uint8_t*)0x963de34e9aad644d = t828;

    // 0x963de34e9aad6499: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t829;
    *(uint8_t*)0x963de34e9aad644d = t829;

    // 0x963de34e9aad649b: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t830;
    *(uint8_t*)0x963de34e9aad644d = t830;

    // 0x963de34e9aad649d: add byte ptr [rax], al
    *(uint8_t*)0x963de34e9aad644d = t831;
    *(uint8_t*)0x963de34e9aad644d = t831;
```
