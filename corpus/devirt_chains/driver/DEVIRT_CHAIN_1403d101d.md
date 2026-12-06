# Devirtualized pseudocode — chain driver_1403d101d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d101d` |
| seed | `0xb04c68c2ab1c4cdb` |
| insns_emulated | `4000` |
| expected_insns | `1715` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb179aff2ec416c0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1672 |
| raw mem_writes | 5799 |
| stmts after lifting | 3205 |
| constant-only writes before fold | 1727 |
| constant-only writes after fold  | 1727 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 1214 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xb179aff2ec415b10
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xf237d768583e8d2a
   rsp = 0x7fff001fef78
   rip = 0xb179aff2ec416c0c
```

## CSE common sub-expressions

```
    t1 = (v2863 + v2846)
    t2 = (v2899 - v2891)
    t3 = (v2909 + v2901)
    t4 = (v2943 + v2891)
    t5 = zext<?>(v5484)
    t6 = zext<?>(v5487)
    t7 = zext<?>(v5495)
    t8 = zext<?>(v5506)
    t9 = zext<?>(v5511)
   t10 = zext<?>(v5519)
   t11 = zext<?>(v5528)
   t12 = zext<?>(v5537)
   t13 = zext<?>(v5546)
   t14 = (v5554 >> 0x1f)
   t15 = (v5563 >> 0x1e)
   t16 = zext<?>(v5572)
   t17 = concat(0x0, ((v5589 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v5631)
   t20 = zext<?>(v5642)
   t21 = zext<?>(v5647)
   t22 = zext<?>(v5655)
   t23 = zext<?>(v5664)
   t24 = zext<?>(v5673)
   t25 = (v5665 << 0x1f)
   t26 = (v5547 | v5681)
   t27 = (v5695 >> 0x3e)
   t28 = (v5704 >> 0x3d)
   t29 = concat(0x7a0bb5, ((v5715 == 1) ? 0x1 : 0x0))
   t30 = concat(extract<63:8>(v5632), ((v5728 == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, (((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)))
   t32 = concat(0x0, ((((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)) | ((v5715 == 1) ? 0x1 : 0x0)))
   t33 = concat(extract<63:8>(v5674), (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v5756)
   t35 = zext<?>(v5765)
   t36 = concat(extract<63:8>(v5648), ((v5779 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, (((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)) | (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)) | (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5706)))
   t40 = concat(0x0, (((((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)) | ((v5715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)))
   t41 = concat(0x0, ((((((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)) | ((v5715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - ((((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)) | (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5706))))
   t42 = (v5821 & v5688)
   t43 = concat(0x0, (((((((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)) | ((v5715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - ((((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)) | (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5706))) + 0x1))
   t44 = zext<?>(v5838)
   t45 = (v5839 << 0x3e)
   t46 = (v5823 | v5841)
   t47 = (v5855 - v5848)
   t48 = zext<?>(v5875)
   t49 = zext<?>(v5878)
   t50 = zext<?>(v5886)
   t51 = zext<?>(v5889)
   t52 = zext<?>(v5897)
   t53 = zext<?>(v5906)
   t54 = zext<?>(v5909)
   t55 = zext<?>(v5917)
   t56 = zext<?>(v5926)
   t57 = zext<?>(v5935)
   t58 = zext<?>(v5944)
   t59 = (v5952 >> 0x19)
   t60 = zext<?>(v5961)
   t61 = zext<?>(v5964)
   t62 = (v5972 >> 0x18)
   t63 = zext<?>(v5981)
   t64 = concat(0x0, (((~(v5998) & ~(v6002)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6014)
   t66 = zext<?>(v6025)
   t67 = zext<?>(v6034)
   t68 = (v6035 << 0x19)
   t69 = (v5945 | v6045)
   t70 = zext<?>(v6059)
   t71 = zext<?>(v6067)
   t72 = (v6075 >> 0x32)
   t73 = (v5482 >> 0x31)
   t74 = zext<?>(v6091)
   t75 = concat(0x0, (((~(v6108) & ~(v6112)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6116)
   t77 = zext<?>(v6125)
   t78 = concat(0x0, ((v6146 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6150)
   t80 = zext<?>(v6158)
   t81 = zext<?>(v6166)
   t82 = concat(extract<63:16>(v6077), (extract<15:0>(v6077) + zext<?>(v6176)))
   t83 = zext<?>(v6190)
   t84 = (v6199 & v6052)
   t85 = zext<?>(v6208)
   t86 = (v6209 << 0x32)
   t87 = (v6201 | v6217)
   t88 = (v6224 - v5848)
   t89 = (v5848 + v5869)
   t90 = (v6231 - v5869)
   t91 = (v5857 - v5869)
   t92 = (v6239 + v6265)
   t93 = (v6255 - v6265)
   t94 = (v6411 + v6269)
   t95 = (v6680 - v6674)
   t96 = (v6666 - v6674)
   t97 = (v6700 + v6696)
   t98 = (v6708 - v6696)
   t99 = (v6732 + v6716)
  t100 = (v6813 + v2846)
  t101 = (v6815 + v6806)
  t102 = zext<?>(v6853)
  t103 = zext<?>(v6856)
  t104 = zext<?>(v6869)
  t105 = zext<?>(v6880)
  t106 = zext<?>(v6893)
  t107 = (v6823 >> 0x20)
  t108 = zext<?>(v6945)
  t109 = zext<?>(v6958)
  t110 = zext<?>(v6969)
  t111 = zext<?>(v6982)
  t112 = (v7451 - v7494)
  t113 = (v7496 + v7487)
  t114 = (v7512 + v7504)
  t115 = concat(v6992, v6993, v6994, v6995, v6903, v6904, v6905, v6906)
  t116 = (v8446 ^ v8444)
  t117 = (v8450 * v8444)
  t118 = (v8461 >> 0x3c)
  t119 = (v8470 >> 0x20)
  t120 = (v8472 >> (zext<64>(extract<7:0>(v8463)) & 0x3f))
  t121 = (v8488 ^ v8486)
  t122 = (v8492 * v8486)
  t123 = (v8503 >> 0x3c)
  t124 = (v8512 >> 0x20)
  t125 = (v8514 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
  t126 = (v8479 ^ v8457)
  t127 = (v8528 * v8444)
  t128 = (v8521 ^ v8499)
  t129 = (v8539 * v8486)
  t130 = (v8535 ^ v8546)
  t131 = (v8557 ^ v8550)
  t132 = (v8568 ^ v8566)
  t133 = (v8570 * v8566)
  t134 = (v8581 >> 0x3c)
  t135 = (v8590 >> 0x20)
  t136 = (v8592 >> (zext<64>(extract<7:0>(v8583)) & 0x3f))
  t137 = (v8599 ^ v8577)
  t138 = (v8606 * v8566)
  t139 = (v8613 ^ v8546)
  t140 = (v8624 ^ v8617)
  t141 = (v8626 | v8559)
  t142 = concat(0x0, ((v8685 == 1) ? 0x1 : 0x0))
  t143 = (v8691 ^ v8689)
  t144 = (v8704 * v8689)
  t145 = (v8715 >> 0x3c)
  t146 = (v8724 >> 0x20)
  t147 = (v8726 >> (zext<64>(extract<7:0>(v8717)) & 0x3f))
  t148 = (v8733 ^ v8711)
  t149 = (v8740 * v8689)
  t150 = concat(0x0, (((v8685 == 1) ? 0x1 : 0x0) & 0x1))
  t151 = (v8747 ^ v8546)
  t152 = concat(0x0, ((v8780 == 1) ? 0x1 : 0x0))
  t153 = (v8788 ^ v8786)
  t154 = (v8790 * v8786)
  t155 = (v8801 >> 0x3c)
  t156 = (v8810 >> 0x20)
  t157 = (v8812 >> (zext<64>(extract<7:0>(v8803)) & 0x3f))
  t158 = zext<?>(v8827)
  t159 = zext<?>(v8830)
  t160 = (v8819 ^ v8797)
  t161 = (v8851 * v8786)
  t162 = (v8858 ^ v8546)
  t163 = (v8882 - v8676)
  t164 = (v8938 + v8890)
  t165 = (v8940 * v8838)
  t166 = (v9304 - v9093)
  t167 = (v9320 + v9312)
  t168 = (v8676 + v9093)
  t169 = (v9367 ^ v9365)
  t170 = (v9369 * v9365)
  t171 = (v9380 >> 0x3c)
  t172 = (v9389 >> 0x20)
  t173 = (v9391 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
  t174 = (v9405 - v9355)
  t175 = (v9398 ^ v9376)
  t176 = (v9415 * v9365)
  t177 = (v9428 ^ v9426)
  t178 = (v9430 * v9426)
  t179 = (v9441 >> 0x3c)
  t180 = (v9450 >> 0x20)
  t181 = (v9452 >> (zext<64>(extract<7:0>(v9443)) & 0x3f))
  t182 = (v9459 ^ v9437)
  t183 = (v9466 * v9426)
  t184 = (v9422 ^ v9473)
  t185 = (v9486 ^ v9484)
  t186 = (v9488 * v9484)
  t187 = (v9499 >> 0x3c)
  t188 = (v9508 >> 0x20)
  t189 = (v9510 >> (zext<64>(extract<7:0>(v9501)) & 0x3f))
  t190 = (v9524 ^ v9477)
  t191 = (v9517 ^ v9495)
  t192 = (v9533 * v9484)
  t193 = (v9540 ^ v9473)
  t194 = (v9551 ^ v9544)
  t195 = (v9553 | v9526)
  t196 = concat(extract<63:8>(v9588), ((v9593 == 1) ? 0x1 : 0x0))
  t197 = (v9599 ^ v9597)
  t198 = (v9612 * v9597)
  t199 = (v9623 >> 0x3c)
  t200 = (v9632 >> 0x20)
  t201 = (v9634 >> (zext<64>(extract<7:0>(v9625)) & 0x3f))
  t202 = concat(extract<63:8>(v9588), (((v9593 == 1) ? 0x1 : 0x0) & 0x1))
  t203 = (v9641 ^ v9619)
  t204 = (v9655 * v9597)
  t205 = (v9662 ^ v9473)
  t206 = concat(0x0, ((v9681 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9688)
  t208 = zext<?>(v9691)
  t209 = (v9363 ^ v9699)
  t210 = (v9701 * v9699)
  t211 = (v9712 >> 0x3c)
  t212 = (v9721 >> 0x20)
  t213 = (v9723 >> (zext<64>(extract<7:0>(v9714)) & 0x3f))
  t214 = (v9730 ^ v9708)
  t215 = (v9737 * v9699)
  t216 = (v9744 ^ v9473)
  t217 = (v9757 - v8676)
  t218 = (v9765 - v9093)
  t219 = (v9781 - v9584)
  t220 = (v9797 + v9789)
  t221 = (v9820 + v9334)
  t222 = (v9836 + v9584)
  t223 = (v9799 * v9692)
  t224 = (v9844 + v9852)
  t225 = zext<?>(v9868)
  t226 = zext<?>(v9871)
  t227 = zext<?>(v9879)
  t228 = zext<?>(v9888)
  t229 = (v9889 - v9880)
  t230 = (0x68a90a7 + v9891)
  t231 = (v9899 | v9901)
  t232 = (0x78a90a6 + v9891)
  t233 = (v9914 & v9912)
  t234 = -(v9903)
  t235 = (0x78a90a6 + (v9891 + v9923))
  t236 = concat(0x0, ((v9940 == 1) ? 0x1 : 0x0))
  t237 = (v9946 & v9912)
  t238 = zext<?>(v10001)
  t239 = (v10002 << 0x23)
  t240 = (v10025 | v9950)
  t241 = (v10039 * v10032)
  t242 = (v10032 - v9976)
  t243 = (v10041 - v9976)
  t244 = (v9976 + v10055)
  t245 = (v10059 - v10055)
  t246 = (v10075 * v9856)
  t247 = (v10096 + v10067)
  t248 = -(v9978)
  t249 = (v10083 | v10053)
  t250 = (v10108 * v10116)
  t251 = (v10123 + v9978)
  t252 = (v9980 - v10135)
  t253 = (v10174 | v10147)
  t254 = (v10181 * v10137)
  t255 = (v10194 & v10192)
  t256 = (v10196 + v10196)
  t257 = (v10192 + v9866)
  t258 = (v10211 - v10203)
  t259 = (v10229 & v9912)
  t260 = (v10219 & v9912)
  t261 = (v10221 & v9912)
  t262 = (v10271 >> 0x23)
  t263 = (v9866 >> 0x22)
  t264 = zext<?>(v10287)
  t265 = concat(0x0, (((~(v10304) & ~(v10308)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v10312)
  t267 = (0xfffffffffff7e25f + (v10328 + v9858))
  t268 = zext<?>(v10367)
  t269 = zext<?>(v10376)
  t270 = zext<?>(v10385)
  t271 = (v10386 << 0x23)
  t272 = (v10394 | v10245)
  t273 = (v10401 >> 0x18)
  t274 = (v10188 + v10135)
  t275 = (v10434 * v10408)
  t276 = (v10408 - v10426)
  t277 = (v10436 - v10426)
  t278 = (v10454 - v10450)
  t279 = (v10450 + v10426)
  t280 = (v10462 * v9856)
  t281 = (v10470 + v10478)
  t282 = (v10711 - v10713)
  t283 = (v10715 + v10702)
  t284 = (v10731 + v10723)
  t285 = (v10745 * v10709)
  t286 = (v10747 - v10713)
  t287 = (v10713 + v10741)
  t288 = (v10751 - v10741)
  t289 = (v10775 + v10767)
  t290 = (v10777 * v10785)
  t291 = (v10787 + v10759)
  t292 = (v10830 + v10812)
  t293 = (v10840 - v10832)
  t294 = (v10882 - v10872)
  t295 = (v10914 - v10850)
  t296 = (v10932 + v10950)
  t297 = (v10940 - v10950)
  t298 = (v10880 - v10954)
  t299 = (v10970 * v10615)
  t300 = (v10962 - v10978)
  t301 = (v10990 + v10982)
  t302 = (v10978 + v10954)
  t303 = (v11022 - v11014)
  t304 = (v11032 + v11014)
  t305 = (v11024 * v10785)
  t306 = (v11034 + v11042)
  t307 = (v11169 * v10615)
  t308 = (v11161 - v11179)
  t309 = (v11191 + v11183)
  t310 = (v11179 + v11153)
  t311 = (v11221 - v11213)
  t312 = (v11231 + v11213)
  t313 = (v11223 * v11046)
  t314 = (v11233 + v11241)
  t315 = (v11264 * v11266)
  t316 = (v11272 * v11266)
  t317 = (v11278 + v11274)
  t318 = (v11288 + v11268)
  t319 = (v11280 * v11046)
  t320 = (v11290 + v11298)
  t321 = (v11351 - v11349)
  t322 = (v11361 + v11353)
  t323 = (v9748 - v11349)
  t324 = (v11363 * v11177)
  t325 = (v11371 - v11379)
  t326 = (v11391 + v11383)
  t327 = (v11409 + v11379)
  t328 = (v11425 + v11417)
  t329 = (v11393 * v11046)
  t330 = (v11427 + v11435)
  t331 = (v11508 * v11177)
  t332 = (v11500 - v11516)
  t333 = (v11530 + v11520)
  t334 = (v11552 + v11544)
  t335 = (v11544 - v11562)
  t336 = (v11574 + v11566)
  t337 = (v11576 * v11302)
  t338 = (v11604 + v11528)
  t339 = (v11620 + v11562)
  t340 = (v11628 + v11584)
  t341 = (v11644 + v11636)
  t342 = (v11646 + v10330)
  t343 = (v11872 << 0x18)
  t344 = (v11874 | v11690)
  t345 = (v11890 * v11888)
  t346 = (v11896 >> 0x20)
  t347 = (v11905 >> 0x3c)
  t348 = (v11898 >> (zext<64>(extract<7:0>(v11907)) & 0x3f))
  t349 = (v11914 ^ v11892)
  t350 = (v11925 * v11888)
  t351 = (v11932 ^ v11881)
  t352 = (v11943 * v11936)
  t353 = -(v11945)
  t354 = (v11961 * v11936)
  t355 = -(v11963)
  t356 = (v11979 * v11936)
  t357 = (v11985 ^ v11881)
  t358 = (v11987 ^ v11981)
  t359 = (v12019 * v11936)
  t360 = (v12025 - v12021)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v2805)
  t446 = extract<55:48>(v2805)
  t447 = extract<47:40>(v2805)
  t448 = extract<39:32>(v2805)
  t449 = extract<31:24>(v2805)
  t450 = extract<23:16>(v2805)
  t451 = extract<15:8>(v2805)
  t452 = extract<63:56>(v2818)
  t453 = extract<55:48>(v2818)
  t454 = extract<47:40>(v2818)
  t455 = extract<39:32>(v2818)
  t456 = extract<31:24>(v2818)
  t457 = extract<23:16>(v2818)
  t458 = extract<15:8>(v2818)
  t459 = extract<63:56>(v2831)
  t460 = extract<55:48>(v2831)
  t461 = extract<47:40>(v2831)
  t462 = extract<39:32>(v2831)
  t463 = extract<31:24>(v2831)
  t464 = extract<23:16>(v2831)
  t465 = extract<15:8>(v2831)
  t466 = extract<63:56>(v2846)
  t467 = extract<55:48>(v2846)
  t468 = extract<47:40>(v2846)
  t469 = extract<39:32>(v2846)
  t470 = extract<31:24>(v2846)
  t471 = extract<23:16>(v2846)
  t472 = extract<15:8>(v2846)
  t473 = extract<63:56>(v2968)
  t474 = extract<55:48>(v2968)
  t475 = extract<47:40>(v2968)
  t476 = extract<39:32>(v2968)
  t477 = extract<31:24>(v2968)
  t478 = extract<23:16>(v2968)
  t479 = extract<15:8>(v2968)
  t480 = extract<31:0>(v5482)
  t481 = (v5484 & 0x9efc66a)
  t482 = (v5487 + v5487)
  t483 = extract<31:0>((v5482 + v5504))
  t484 = (v5506 & 0x7fffffff)
  t485 = -(v5495)
  t486 = (v5519 + extract<31:0>(v5482))
  t487 = (v5528 + 0x49efc66a)
  t488 = (v5537 & 0x7fffffff)
  t489 = (extract<31:0>(v5565) & 0x74176b63)
  t490 = (v5511 - 0x49efc66a)
  t491 = (v5546 - v5511)
  t492 = (extract<31:0>(v5556) + extract<31:0>(v5595))
  t493 = extract<31:0>((v5632 + v5640))
  t494 = (v5642 & 0x7fffffff)
  t495 = (v5642 - v5572)
  t496 = (v5655 - extract<31:0>(v5612))
  t497 = (0x7fffffff & v5664)
  t498 = (v5647 - 0x7a0bb5b1)
  t499 = (v5631 & 0x7fffffff)
  t500 = (v5673 - v5647)
  t501 = (v5572 + extract<31:0>(v5612))
  t502 = -(v5756)
  t503 = (v5765 & 0x7fffffff)
  t504 = (((((((v5589 == 1) ? 0x1 : 0x0) & ((v5728 == 1) ? 0x1 : 0x0)) | ((v5715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5697)) - ((((((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0) & ((v5779 == 1) ? 0x1 : 0x0)) | (((~(v5748) & ~(v5752)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5706))) + 0x1)
  t505 = zext<?>(v5837)
  t506 = (v5875 & 0x1ffffff)
  t507 = (v5886 & 0xefc66a)
  t508 = (v5889 + v5889)
  t509 = extract<31:0>((0x1efc66a + v5482))
  t510 = (v5906 & 0x1ffffff)
  t511 = -(v5897)
  t512 = (v5917 + extract<31:0>(v5482))
  t513 = (v5926 + 0x1efc66a)
  t514 = (v5935 & 0x1ffffff)
  t515 = extract<31:0>(v5954)
  t516 = (v5961 & 0x1ffffff)
  t517 = (extract<31:0>(v5974) & 0x1dad8c9)
  t518 = (v5944 - v5909)
  t519 = (v5909 - v5878)
  t520 = ((extract<31:0>(v5954) + 0xed6c64) + zext<?>(v6008))
  t521 = (v6014 - v5981)
  t522 = (v6025 - extract<31:0>(v6004))
  t523 = (v6034 & 0x1ffffff)
  t524 = (v6014 & 0x1ffffff)
  t525 = (extract<31:0>(v6084) & 0x3e82)
  t526 = (v6059 - v6067)
  t527 = (v5981 + extract<31:0>(v6004))
  t528 = -(v6116)
  t529 = (v6125 & 0x1ffffff)
  t530 = (extract<31:0>(v6148) & extract<31:0>(v6004))
  t531 = (v6150 | extract<31:0>(v6114))
  t532 = (v6158 | v6091)
  t533 = (v6067 - v5964)
  t534 = (extract<31:0>(v6182) - v6166)
  t535 = (v6190 + 0x1f41)
  t536 = extract<63:56>(v6415)
  t537 = extract<55:48>(v6415)
  t538 = extract<47:40>(v6415)
  t539 = extract<39:32>(v6415)
  t540 = extract<31:24>(v6415)
  t541 = extract<23:16>(v6415)
  t542 = extract<15:8>(v6415)
  t543 = extract<63:56>(v6736)
  t544 = extract<55:48>(v6736)
  t545 = extract<47:40>(v6736)
  t546 = extract<39:32>(v6736)
  t547 = extract<31:24>(v6736)
  t548 = extract<23:16>(v6736)
  t549 = extract<15:8>(v6736)
  t550 = extract<31:0>(v6823)
  t551 = (v6853 - 0x80bc0f07)
  t552 = (v6856 + 0x80bc0f07)
  t553 = (0x59826ee1 - v6869)
  t554 = (v6880 + v6869)
  t555 = extract<31:24>(v6893)
  t556 = extract<23:16>(v6893)
  t557 = extract<15:8>(v6893)
  t558 = (extract<31:0>(v6938) - 0xfbabe31c)
  t559 = (v6945 + 0xfbabe31c)
  t560 = (0x4cbebd93 - v6958)
  t561 = (v6969 + v6958)
  t562 = extract<31:24>(v6982)
  t563 = extract<23:16>(v6982)
  t564 = extract<15:8>(v6982)
  t565 = extract<7:0>(v6982)
  t566 = extract<63:56>(v7407)
  t567 = extract<55:48>(v7407)
  t568 = extract<47:40>(v7407)
  t569 = extract<39:32>(v7407)
  t570 = extract<31:24>(v7407)
  t571 = extract<23:16>(v7407)
  t572 = extract<15:8>(v7407)
  t573 = extract<63:56>(v7451)
  t574 = extract<55:48>(v7451)
  t575 = extract<47:40>(v7451)
  t576 = extract<39:32>(v7451)
  t577 = extract<31:24>(v7451)
  t578 = extract<23:16>(v7451)
  t579 = extract<15:8>(v7451)
  t580 = extract<63:56>(v7852)
  t581 = extract<55:48>(v7852)
  t582 = extract<47:40>(v7852)
  t583 = extract<39:32>(v7852)
  t584 = extract<31:24>(v7852)
  t585 = extract<23:16>(v7852)
  t586 = extract<15:8>(v7852)
  t587 = (v8758 - v8765)
  t588 = (((v8685 == 1) ? 0x1 : 0x0) & 0x1)
  t589 = zext<?>(v8826)
  t590 = (extract<31:0>(v8784) & v8827)
  t591 = extract<63:56>(v8831)
  t592 = extract<55:48>(v8831)
  t593 = extract<47:40>(v8831)
  t594 = extract<39:32>(v8831)
  t595 = extract<31:24>(v8830)
  t596 = extract<23:16>(v8830)
  t597 = extract<15:8>(v8830)
  t598 = extract<63:56>(v8862)
  t599 = extract<55:48>(v8862)
  t600 = extract<47:40>(v8862)
  t601 = extract<39:32>(v8862)
  t602 = extract<31:24>(v8862)
  t603 = extract<23:16>(v8862)
  t604 = extract<15:8>(v8862)
  t605 = extract<63:56>(v9334)
  t606 = extract<55:48>(v9334)
  t607 = extract<47:40>(v9334)
  t608 = extract<39:32>(v9334)
  t609 = extract<31:24>(v9334)
  t610 = extract<23:16>(v9334)
  t611 = extract<15:8>(v9334)
  t612 = extract<63:56>(v9363)
  t613 = extract<55:48>(v9363)
  t614 = extract<47:40>(v9363)
  t615 = extract<39:32>(v9363)
  t616 = extract<31:24>(v9363)
  t617 = extract<23:16>(v9363)
  t618 = extract<15:8>(v9363)
  t619 = (v9666 - v9673)
  t620 = (((v9593 == 1) ? 0x1 : 0x0) & 0x1)
  t621 = zext<?>(v9687)
  t622 = (extract<31:0>(v9685) & v9688)
  t623 = extract<31:0>(v9866)
  t624 = (v9868 & 0x68a90a7)
  t625 = (v9871 + v9871)
  t626 = (v9910 - v9901)
  t627 = (v9916 - v9950)
  t628 = (extract<31:0>(v9948) - zext<?>(v9959))
  t629 = extract<63:56>(v9856)
  t630 = extract<55:48>(v9856)
  t631 = extract<47:40>(v9856)
  t632 = extract<39:32>(v9856)
  t633 = extract<31:24>(v9691)
  t634 = extract<23:16>(v9691)
  t635 = extract<15:8>(v9691)
  t636 = extract<63:56>(v10147)
  t637 = extract<55:48>(v10147)
  t638 = extract<47:40>(v10147)
  t639 = extract<39:32>(v10147)
  t640 = (extract<31:0>(v10280) & 0xfd8eec0)
  t641 = (v10245 - v10238)
  t642 = (extract<31:0>(v10310) | v10287)
  t643 = (v10238 - v10231)
  t644 = extract<63:56>(v10330)
  t645 = extract<55:48>(v10330)
  t646 = extract<47:40>(v10330)
  t647 = extract<39:32>(v10330)
  t648 = extract<31:24>(v10330)
  t649 = extract<23:16>(v10330)
  t650 = extract<15:8>(v10330)
  t651 = extract<63:56>(v10100)
  t652 = extract<55:48>(v10100)
  t653 = extract<47:40>(v10100)
  t654 = extract<39:32>(v10100)
  t655 = extract<31:24>(v10100)
  t656 = extract<23:16>(v10100)
  t657 = extract<15:8>(v10100)
  t658 = (extract<31:0>(v10273) + zext<?>(v10322))
  t659 = (v10367 - v10312)
  t660 = (v10376 + 0x7ec7760)
  t661 = extract<63:56>(v10127)
  t662 = extract<55:48>(v10127)
  t663 = extract<47:40>(v10127)
  t664 = extract<39:32>(v10127)
  t665 = extract<31:24>(v10127)
  t666 = extract<23:16>(v10127)
  t667 = extract<15:8>(v10127)
  t668 = extract<63:56>(v10482)
  t669 = extract<55:48>(v10482)
  t670 = extract<47:40>(v10482)
  t671 = extract<39:32>(v10482)
  t672 = extract<31:24>(v10482)
  t673 = extract<23:16>(v10482)
  t674 = extract<15:8>(v10482)
  t675 = extract<63:56>(v10791)
  t676 = extract<55:48>(v10791)
  t677 = extract<47:40>(v10791)
  t678 = extract<39:32>(v10791)
  t679 = extract<31:24>(v10791)
  t680 = extract<23:16>(v10791)
  t681 = extract<15:8>(v10791)
  t682 = extract<63:56>(v11048)
  t683 = extract<55:48>(v11048)
  t684 = extract<47:40>(v11048)
  t685 = extract<39:32>(v11048)
  t686 = extract<31:24>(v11048)
  t687 = extract<23:16>(v11048)
  t688 = extract<15:8>(v11048)
  t689 = extract<63:56>(v11245)
  t690 = extract<55:48>(v11245)
  t691 = extract<47:40>(v11245)
  t692 = extract<39:32>(v11245)
  t693 = extract<31:24>(v11245)
  t694 = extract<23:16>(v11245)
  t695 = extract<15:8>(v11245)
  t696 = extract<63:56>(v11304)
  t697 = extract<55:48>(v11304)
  t698 = extract<47:40>(v11304)
  t699 = extract<39:32>(v11304)
  t700 = extract<31:24>(v11304)
  t701 = extract<23:16>(v11304)
  t702 = extract<15:8>(v11304)
  t703 = extract<63:56>(v11439)
  t704 = extract<55:48>(v11439)
  t705 = extract<47:40>(v11439)
  t706 = extract<39:32>(v11439)
  t707 = extract<31:24>(v11439)
  t708 = extract<23:16>(v11439)
  t709 = extract<15:8>(v11439)
  t710 = extract<63:56>(v11726)
  t711 = extract<55:48>(v11726)
  t712 = extract<47:40>(v11726)
  t713 = extract<39:32>(v11726)
  t714 = extract<31:24>(v11726)
  t715 = extract<23:16>(v11726)
  t716 = extract<15:8>(v11726)
  t717 = extract<63:56>(v11702)
  t718 = extract<55:48>(v11702)
  t719 = extract<47:40>(v11702)
  t720 = extract<39:32>(v11702)
  t721 = extract<31:24>(v11702)
  t722 = extract<23:16>(v11702)
  t723 = extract<15:8>(v11702)
  t724 = extract<63:56>(v11724)
  t725 = extract<55:48>(v11724)
  t726 = extract<47:40>(v11724)
  t727 = extract<39:32>(v11724)
  t728 = extract<31:24>(v11724)
  t729 = extract<23:16>(v11724)
  t730 = extract<15:8>(v11724)
  t731 = extract<63:56>(v11710)
  t732 = extract<55:48>(v11710)
  t733 = extract<47:40>(v11710)
  t734 = extract<39:32>(v11710)
  t735 = extract<31:24>(v11710)
  t736 = extract<23:16>(v11710)
  t737 = extract<15:8>(v11710)
  t738 = extract<63:56>(v11742)
  t739 = extract<55:48>(v11742)
  t740 = extract<47:40>(v11742)
  t741 = extract<39:32>(v11742)
  t742 = extract<31:24>(v11742)
  t743 = extract<23:16>(v11742)
  t744 = extract<15:8>(v11742)
  t745 = extract<63:56>(v11732)
  t746 = extract<55:48>(v11732)
  t747 = extract<47:40>(v11732)
  t748 = extract<39:32>(v11732)
  t749 = extract<31:24>(v11732)
  t750 = extract<23:16>(v11732)
  t751 = extract<15:8>(v11732)
  t752 = extract<63:56>(v11740)
  t753 = extract<55:48>(v11740)
  t754 = extract<47:40>(v11740)
  t755 = extract<39:32>(v11740)
  t756 = extract<31:24>(v11740)
  t757 = extract<23:16>(v11740)
  t758 = extract<15:8>(v11740)
  t759 = extract<7:0>(v12027)
  t760 = (0x2 * extract<7:0>(v12027))
  t761 = (0x3 * extract<7:0>(v12027))
  t762 = (0x4 * extract<7:0>(v12027))
  t763 = (0x5 * extract<7:0>(v12027))
  t764 = (0x6 * extract<7:0>(v12027))
  t765 = (0x7 * extract<7:0>(v12027))
  t766 = (0x8 * extract<7:0>(v12027))
  t767 = (0x9 * extract<7:0>(v12027))
  t768 = (0xa * extract<7:0>(v12027))
  t769 = (0xb * extract<7:0>(v12027))
  t770 = (0xc * extract<7:0>(v12027))
  t771 = (0xd * extract<7:0>(v12027))
  t772 = (0xe * extract<7:0>(v12027))
  t773 = (0xf * extract<7:0>(v12027))
  t774 = (0x10 * extract<7:0>(v12027))
  t775 = (0x11 * extract<7:0>(v12027))
  t776 = (0x12 * extract<7:0>(v12027))
  t777 = (0x13 * extract<7:0>(v12027))
  t778 = (0x14 * extract<7:0>(v12027))
  t779 = (0x15 * extract<7:0>(v12027))
  t780 = (0x16 * extract<7:0>(v12027))
  t781 = (0x17 * extract<7:0>(v12027))
  t782 = (0x18 * extract<7:0>(v12027))
  t783 = (0x19 * extract<7:0>(v12027))
  t784 = (0x1a * extract<7:0>(v12027))
  t785 = (0x1b * extract<7:0>(v12027))
  t786 = (0x1c * extract<7:0>(v12027))
  t787 = (0x1d * extract<7:0>(v12027))
  t788 = (0x1e * extract<7:0>(v12027))
  t789 = (0x1f * extract<7:0>(v12027))
  t790 = (0x20 * extract<7:0>(v12027))
  t791 = (0x21 * extract<7:0>(v12027))
  t792 = (0x22 * extract<7:0>(v12027))
  t793 = (0x23 * extract<7:0>(v12027))
  t794 = (0x24 * extract<7:0>(v12027))
  t795 = (0x25 * extract<7:0>(v12027))
  t796 = (0x26 * extract<7:0>(v12027))
  t797 = (0x27 * extract<7:0>(v12027))
  t798 = (0x28 * extract<7:0>(v12027))
  t799 = (0x29 * extract<7:0>(v12027))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429e56d5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14226d43d: mov rbp, rsp
    rbp = v2770;

    // 0x14226d447: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14226d44f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14226d458: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14226d464: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14226d470: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14226d478: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14226d487: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14226d4a6: mov r8, r12
    r8 = v2673;

    // 0x14226d4b3: add rax, rdx
    rax = t1;

    // 0x14226d4bd: sub rcx, rax
    rcx = t2;

    // 0x14226d4ca: add rdx, rcx
    rdx = t3;

    // 0x14226d4d4: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2390;

    // 0x14226d4df: imul rdx, r12
    rdx = v2911;

    // 0x14226d4e3: add rdx, rax
    rdx = t4;

    // 0x14226d4e6: mov rax, qword ptr [r8 + 0xf0]
    rax = v2406;

    // 0x14226d4f1: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x14226d517: mov r9, rax
    r9 = v2983;

    // 0x14226d51a: xor r9, rdx
    r9 = v2985;

    // 0x14226d521: mov rcx, r9
    rcx = v2996;

    // 0x14226d528: mov r10, r9
    r10 = v2996;

    // 0x14226d53c: mov rbx, rax
    rbx = v2983;

    // 0x14226d53f: mov r8, rax
    r8 = v2983;

    // 0x14226d542: xor rbx, r11
    rbx = v3025;

    // 0x14226d549: mov rcx, rbx
    rcx = v3038;

    // 0x14226d550: mov r15, rbx
    r15 = v3038;

    // 0x14226d5b5: mov r11, rax
    r11 = v2983;

    // 0x14226d5b8: xor r11, r10
    r11 = v3159;

    // 0x14226d5bf: mov rcx, r11
    rcx = v3181;

    // 0x14226d5c6: mov r14, r11
    r14 = v3181;

    // 0x14226d5fc: mov r11, r8
    r11 = v3029;

    // 0x14226d5ff: xor r11, rax
    r11 = v3254;

    // 0x14226d606: mov rcx, r11
    rcx = v3265;

    // 0x14226d60d: mov r14, r11
    r14 = v3265;

    // 0x14226d642: imul r9, r8
    r9 = v3118;

    // 0x14226d646: mov r14, r8
    r14 = v3342;

    // 0x14226d670: imul rcx, r12
    rcx = v3393;

    // 0x14226d6a6: imul rdx, rax
    rdx = v3469;

    // 0x14226d6ec: imul rsi, r12
    rsi = v3544;

    // 0x14226d704: mov r8, qword ptr [rbp - 0x38]
    r8 = v2955;

    // 0x14226d708: mov rsi, r8
    rsi = v3595;

    // 0x14226d70b: xor rsi, rdx
    rsi = v3593;

    // 0x14226d712: mov rcx, rsi
    rcx = v3606;

    // 0x14226d719: mov rax, rsi
    rax = v3606;

    // 0x14226d730: mov r9, r8
    r9 = v3595;

    // 0x14226d733: xor r9, rdi
    r9 = v3642;

    // 0x14226d73a: mov rcx, r9
    rcx = v3653;

    // 0x14226d741: mov rsi, r9
    rsi = v3653;

    // 0x14226d760: mov rdi, r8
    rdi = v3595;

    // 0x14226d763: xor rdi, rdx
    rdi = v3697;

    // 0x14226d76a: mov rcx, rdi
    rcx = v3708;

    // 0x14226d771: mov r10, rdi
    r10 = v3708;

    // 0x14226d79c: mov rdi, r8
    rdi = v3595;

    // 0x14226d79f: xor rdi, rdx
    rdi = v3764;

    // 0x14226d7a6: mov rcx, rdi
    rcx = v3775;

    // 0x14226d7ad: mov r10, rdi
    r10 = v3775;

    // 0x14226d7f8: mov r10, r8
    r10 = v3595;

    // 0x14226d7fb: xor r10, r9
    r10 = v3875;

    // 0x14226d802: mov rcx, r10
    rcx = v3886;

    // 0x14226d809: mov r11, r10
    r11 = v3886;

    // 0x14226d842: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2983;

    // 0x14226d846: xor rdi, rsi
    rdi = v3965;

    // 0x14226d84d: mov rcx, rdi
    rcx = v3976;

    // 0x14226d854: mov r9, rdi
    r9 = v3976;

    // 0x14226d873: mov rax, r9
    rax = v4016;

    // 0x14226d876: sub rax, rdx
    rax = v4038;

    // 0x14226d886: imul rbx, r14
    rbx = v4050;

    // 0x14226d894: mov r9, r8
    r9 = v3595;

    // 0x14226d897: xor r9, rax
    r9 = v4062;

    // 0x14226d89e: mov rcx, r9
    rcx = v4073;

    // 0x14226d8a5: mov rsi, r9
    rsi = v4073;

    // 0x14226d8af: add rbx, rdx
    rbx = v4058;

    // 0x14226d8c3: mov r9, r8
    r9 = v3595;

    // 0x14226d8c6: xor r9, rdx
    r9 = v4121;

    // 0x14226d8cd: mov rcx, r9
    rcx = v4132;

    // 0x14226d8d4: mov rax, r9
    rax = v4132;

    // 0x14226d8db: shr rax, cl
    rax = v4147;

    // 0x14226d8ff: mov r9, r8
    r9 = v3595;

    // 0x14226d902: xor r9, rsi
    r9 = v4188;

    // 0x14226d909: mov rcx, r9
    rcx = v4199;

    // 0x14226d910: mov r10, r9
    r10 = v4199;

    // 0x14226d94f: imul rdi, rsi
    rdi = v4288;

    // 0x14226d953: mov r10, rdi
    r10 = v4296;

    // 0x14226d966: mov r9, r8
    r9 = v3595;

    // 0x14226d969: xor r9, rsi
    r9 = v4311;

    // 0x14226d970: mov rcx, r9
    rcx = v4322;

    // 0x14226d977: mov r11, r9
    r11 = v4322;

    // 0x14226d9a0: mov rdi, rdx
    rdi = v4393;

    // 0x14226d9ad: mov rsi, r8
    rsi = v3595;

    // 0x14226d9b0: xor rsi, rdx
    rsi = v4397;

    // 0x14226d9b7: mov rcx, rsi
    rcx = v4408;

    // 0x14226d9be: mov r9, rsi
    r9 = v4408;

    // 0x14226d9e2: mov rax, r10
    rax = v4300;

    // 0x14226d9f9: lea rcx, [rax + r10]
    rcx = v4483;

    // 0x14226da01: mov r9, rax
    r9 = v4483;

    // 0x14226da22: mov rsi, rax
    rsi = v4540;

    // 0x14226da25: xor rsi, rdx
    rsi = v4542;

    // 0x14226da2c: mov rcx, rsi
    rcx = v4553;

    // 0x14226da33: mov r14, rsi
    r14 = v4553;

    // 0x14226da4a: mov r11, rax
    r11 = v4540;

    // 0x14226da4d: xor r11, rsi
    r11 = v4589;

    // 0x14226da54: mov rcx, r11
    rcx = v4600;

    // 0x14226da5b: mov r12, r11
    r12 = v4600;

    // 0x14226da70: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3422;

    // 0x14226da80: imul r15, rcx
    r15 = v4532;

    // 0x14226daa3: mov r11, rax
    r11 = v4540;

    // 0x14226daa6: xor r11, rsi
    r11 = v4698;

    // 0x14226daad: mov rcx, r11
    rcx = v4709;

    // 0x14226dab4: mov r12, r11
    r12 = v4709;

    // 0x14226dae5: mov r12, rax
    r12 = v4540;

    // 0x14226dae8: xor r12, r11
    r12 = v4775;

    // 0x14226daef: mov rcx, r12
    rcx = v4786;

    // 0x14226daf6: mov r13, r12
    r13 = v4786;

    // 0x14226db09: mov r11, rdi
    r11 = v4644;

    // 0x14226db28: mov rdi, rcx
    rdi = v4863;

    // 0x14226db39: xor rax, rdx
    rax = v4883;

    // 0x14226db40: mov rcx, rax
    rcx = v4892;

    // 0x14226db47: mov rsi, rax
    rsi = v4892;

    // 0x14226db62: mov rdx, rsi
    rdx = v4932;

    // 0x14226db6b: mov r12, r9
    r12 = v4520;

    // 0x14226db6e: sub rdx, r10
    rdx = v4960;

    // 0x14226db7e: mov r13, r8
    r13 = v3595;

    // 0x14226db81: xor r13, r14
    r13 = v4986;

    // 0x14226db88: mov rcx, r13
    rcx = v4997;

    // 0x14226db8f: mov rsi, r13
    rsi = v4997;

    // 0x14226db96: shr rsi, cl
    rsi = v5012;

    // 0x14226dbb7: mov r14, r8
    r14 = v3595;

    // 0x14226dbba: xor r14, rdx
    r14 = v5047;

    // 0x14226dbc1: mov rcx, r14
    rcx = v5058;

    // 0x14226dbc8: mov r13, r14
    r13 = v5058;

    // 0x14226dbd9: imul r9, rdi
    r9 = v5028;

    // 0x14226dbfd: mov rdx, r8
    rdx = v3595;

    // 0x14226dc00: xor rdx, r14
    rdx = v5128;

    // 0x14226dc07: mov rcx, rdx
    rcx = v5139;

    // 0x14226dc0e: mov r13, rdx
    r13 = v5139;

    // 0x14226dc41: mov rax, r8
    rax = v3595;

    // 0x14226dc44: xor rax, r14
    rax = v5212;

    // 0x14226dc4b: mov rcx, rax
    rcx = v5223;

    // 0x14226dc52: mov r13, rax
    r13 = v5223;

    // 0x14226dc7f: mov r11, rax
    r11 = v5291;

    // 0x14226dc90: xor r8, rax
    r8 = v5311;

    // 0x14226dc97: mov rcx, r8
    rcx = v5320;

    // 0x14226dc9e: mov rdi, r8
    rdi = v5320;

    // 0x14226dcb8: sub rdi, r10
    rdi = v5375;

    // 0x14226dced: add rcx, rax
    rcx = v5451;

    // 0x14226dcf4: mov r11, qword ptr [rbp - 0x18]
    r11 = v2831;

    // 0x14226dcf8: mov edx, r11d
    rdx = t5;

    // 0x14226dcfb: and edx, 0x9efc66a
    rdx = t6;

    // 0x14226dd01: add edx, edx
    rdx = t7;

    // 0x14226dd08: lea ebx, [r11 + rdi]
    rbx = t8;

    // 0x14226dd11: and ebx, eax
    rbx = t9;

    // 0x14226dd13: neg edx
    rdx = t10;

    // 0x14226dd15: add edx, r11d
    rdx = t11;

    // 0x14226dd18: add edx, 0x49efc66a
    rdx = t12;

    // 0x14226dd1e: and edx, eax
    rdx = t13;

    // 0x14226dd20: mov r9, r11
    r9 = v5482;

    // 0x14226dd23: shr r9, 0x1f
    r9 = t14;

    // 0x14226dd27: mov r8, r11
    r8 = v5482;

    // 0x14226dd2a: shr r8, 0x1e
    r8 = t15;

    // 0x14226dd2e: and r8d, 0x74176b63
    r8 = t16;

    // 0x14226dd39: setb sil
    rsi = t17;

    // 0x14226dd41: seta dil
    rdi = t18;

    // 0x14226dd4f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3497;

    // 0x14226dd53: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3574;

    // 0x14226dd5e: add r9d, esi
    r9 = t19;

    // 0x14226dd67: lea r10d, [r9 + r15]
    r10 = t20;

    // 0x14226dd6b: mov ebx, r10d
    rbx = t20;

    // 0x14226dd6e: and ebx, eax
    rbx = t21;

    // 0x14226dd70: sub r10d, r8d
    r10 = t22;

    // 0x14226dd73: sub r10d, edi
    r10 = t23;

    // 0x14226dd76: and eax, r10d
    rax = t24;

    // 0x14226dd79: shl r10, 0x1f
    r10 = t25;

    // 0x14226dd7d: or rdx, r10
    rdx = t26;

    // 0x14226dd80: mov r10, r11
    r10 = v5482;

    // 0x14226dd83: shr r10, 0x3e
    r10 = t27;

    // 0x14226dd87: mov r13, r11
    r13 = v5482;

    // 0x14226dd8a: shr r13, 0x3d
    r13 = t28;

    // 0x14226dd91: setb r15b
    r15 = t29;

    // 0x14226dd9c: sete r9b
    r9 = t30;

    // 0x14226dda0: and sil, r9b
    rsi = t31;

    // 0x14226dda3: or sil, r15b
    rsi = t32;

    // 0x14226dda8: seta al
    rax = t33;

    // 0x14226ddab: add r8d, edi
    r8 = t34;

    // 0x14226ddae: neg r8d
    r8 = t35;

    // 0x14226ddb8: sete bl
    rbx = t36;

    // 0x14226ddbb: and dil, bl
    rdi = t37;

    // 0x14226ddbe: or dil, al
    rdi = t38;

    // 0x14226ddc1: add dil, r13b
    rdi = t39;

    // 0x14226ddc4: add sil, r10b
    rsi = t40;

    // 0x14226ddc7: sub sil, dil
    rsi = t41;

    // 0x14226ddd4: and rax, rdx
    rax = t42;

    // 0x14226ddd7: inc sil
    rsi = t43;

    // 0x14226ddda: movzx edx, sil
    rdx = t44;

    // 0x14226ddde: shl rdx, 0x3e
    rdx = t45;

    // 0x14226dde2: or rax, rdx
    rax = t46;

    // 0x14226dde5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x14226dde9: sub rcx, rax
    rcx = t47;

    // 0x14226ddec: mov rdx, rcx
    rdx = v5857;

    // 0x14226ddef: mov r14, qword ptr [rbp - 0x88]
    r14 = v3342;

    // 0x14226ddf6: imul rdx, r14
    rdx = v5865;

    // 0x14226de00: mov r13d, r11d
    r13 = t48;

    // 0x14226de03: and r13d, r8d
    r13 = t49;

    // 0x14226de06: mov esi, r11d
    rsi = t50;

    // 0x14226de09: and esi, 0xefc66a
    rsi = t51;

    // 0x14226de0f: add esi, esi
    rsi = t52;

    // 0x14226de11: lea r15d, [r11 + 0x1efc66a]
    r15 = t53;

    // 0x14226de18: and r15d, r8d
    r15 = t54;

    // 0x14226de1b: neg esi
    rsi = t55;

    // 0x14226de1d: add esi, r11d
    rsi = t56;

    // 0x14226de20: add esi, 0x1efc66a
    rsi = t57;

    // 0x14226de26: and esi, r8d
    rsi = t58;

    // 0x14226de29: mov rdi, r11
    rdi = v5482;

    // 0x14226de2c: shr rdi, 0x19
    rdi = t59;

    // 0x14226de30: mov ebx, edi
    rbx = t60;

    // 0x14226de32: and ebx, r8d
    rbx = t61;

    // 0x14226de35: mov r9, r11
    r9 = v5482;

    // 0x14226de38: shr r9, 0x18
    r9 = t62;

    // 0x14226de3c: and r9d, 0x1dad8c9
    r9 = t63;

    // 0x14226de49: seta r10b
    r10 = t64;

    // 0x14226de50: adc edi, 0xed6c64
    rdi = t65;

    // 0x14226de56: mov r15d, edi
    r15 = t65;

    // 0x14226de59: sub r15d, r9d
    r15 = t66;

    // 0x14226de5c: sub r15d, r10d
    r15 = t67;

    // 0x14226de5f: mov r13d, r15d
    r13 = t67;

    // 0x14226de62: shl r15, 0x19
    r15 = t68;

    // 0x14226de66: or rsi, r15
    rsi = t69;

    // 0x14226de69: and r13d, r8d
    r13 = t70;

    // 0x14226de6c: and edi, r8d
    rdi = t71;

    // 0x14226de6f: mov r8, r11
    r8 = v5482;

    // 0x14226de72: shr r8, 0x32
    r8 = t72;

    // 0x14226de76: shr r11, 0x31
    r11 = t73;

    // 0x14226de7a: and r11d, 0x3e82
    r11 = t74;

    // 0x14226de87: seta r15b
    r15 = t75;

    // 0x14226de8b: add r9d, r10d
    r9 = t76;

    // 0x14226de8e: neg r9d
    r9 = t77;

    // 0x14226de9b: sete r13b
    r13 = t78;

    // 0x14226de9f: and r13d, r10d
    r13 = t79;

    // 0x14226dea2: or r13d, r15d
    r13 = t80;

    // 0x14226dea5: or r13d, r11d
    r13 = t81;

    // 0x14226deaa: adc r8w, 0
    r8 = t82;

    // 0x14226deaf: sub r8d, r13d
    r8 = t83;

    // 0x14226debc: and rdi, rsi
    rdi = t84;

    // 0x14226debf: add r8d, 0x1f41
    r8 = t85;

    // 0x14226dec6: shl r8, 0x32
    r8 = t86;

    // 0x14226deca: or rdi, r8
    rdi = t87;

    // 0x14226decd: sub rdi, rax
    rdi = t88;

    // 0x14226ded0: add rax, rdx
    rax = t89;

    // 0x14226ded3: sub rdi, rdx
    rdi = t90;

    // 0x14226ded6: sub rcx, rdx
    rcx = t91;

    // 0x14226ded9: mov r9, qword ptr [rbp - 0x90]
    r9 = v4268;

    // 0x14226dee0: imul rdi, r9
    rdi = v6247;

    // 0x14226dee4: add rax, rdi
    rax = t92;

    // 0x14226dee7: sub rcx, rdi
    rcx = t93;

    // 0x14226df03: add rdx, rdi
    rdx = v6291;

    // 0x14226df06: imul rdx, r14
    rdx = v6293;

    // 0x14226df1e: imul rdx, r9
    rdx = v6326;

    // 0x14226df36: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4439;

    // 0x14226df45: or r10, qword ptr [rbp - 0x50]
    r10 = v4655;

    // 0x14226df49: mov r11, qword ptr [rbp - 0x80]
    r11 = v5291;

    // 0x14226df4d: mov r8, r11
    r8 = v6391;

    // 0x14226df50: mov r13, qword ptr [rbp - 0x78]
    r13 = v4863;

    // 0x14226df54: or r8, r13
    r8 = v6395;

    // 0x14226df5a: imul rcx, r8
    rcx = v6277;

    // 0x14226df5e: add rcx, rax
    rcx = t94;

    // 0x14226df61: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2872;

    // 0x14226df68: mov rax, qword ptr [rbp - 8]
    rax = v5463;

    // 0x14226df7f: mov rax, qword ptr [rbp - 0x48]
    rax = v2859;

    // 0x14226df90: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2955;

    // 0x14226dfa8: mov rdx, r14
    rdx = v5867;

    // 0x14226dfab: imul rdx, rcx
    rdx = v6478;

    // 0x14226dfcf: imul rax, r9
    rax = v6519;

    // 0x14226dfd9: imul r10, rcx
    r10 = v6539;

    // 0x14226e000: sub rcx, r15
    rcx = v6593;

    // 0x14226e003: add rax, r15
    rax = v6601;

    // 0x14226e017: add rdx, rcx
    rdx = v6639;

    // 0x14226e022: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2968;

    // 0x14226e029: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2983;

    // 0x14226e02d: sub rsi, rcx
    rsi = v6662;

    // 0x14226e030: imul r14, rsi
    r14 = v6666;

    // 0x14226e034: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2818;

    // 0x14226e03b: sub rdx, rcx
    rdx = v6678;

    // 0x14226e03e: sub rdx, r14
    rdx = t95;

    // 0x14226e041: imul rdx, r9
    rdx = v6688;

    // 0x14226e045: add rcx, r14
    rcx = v6674;

    // 0x14226e048: sub rsi, r14
    rsi = t96;

    // 0x14226e04b: add rcx, rdx
    rcx = t97;

    // 0x14226e04e: sub rsi, rdx
    rsi = t98;

    // 0x14226e051: imul rsi, r8
    rsi = v6724;

    // 0x14226e055: add rsi, rcx
    rsi = t99;

    // 0x14226e06a: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x14226e083: mov r15, qword ptr [rbp - 0x40]
    r15 = v3422;

    // 0x14226e087: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2859;

    // 0x14226e0a5: add rdx, qword ptr [rbp - 0xd8]
    rdx = t100;

    // 0x14226e0ac: add rdx, rcx
    rdx = t101;

    // 0x14226e0bb: mov esi, edx
    rsi = t102;

    // 0x14226e0bd: sub esi, ecx
    rsi = t103;

    // 0x14226e0bf: imul esi, r15d
    rsi = t103;

    // 0x14226e0c3: add esi, ecx
    rsi = t104;

    // 0x14226e0ca: sub ecx, esi
    rcx = t105;

    // 0x14226e0cc: imul ecx, r13d
    rcx = t105;

    // 0x14226e0d0: add ecx, esi
    rcx = t106;

    // 0x14226e0ea: shr rdx, 0x20
    rdx = t107;

    // 0x14226e0ee: sub edx, ecx
    rdx = t108;

    // 0x14226e0f0: imul edx, r15d
    rdx = t108;

    // 0x14226e0f4: add edx, ecx
    rdx = t109;

    // 0x14226e0fb: sub eax, edx
    rax = t110;

    // 0x14226e0fd: imul eax, r13d
    rax = t110;

    // 0x14226e101: add eax, edx
    rax = t111;

    // 0x14226e10b: mov r8, qword ptr [rbp - 0x60]
    r8 = v2930;

    // 0x14226e1ed: mov r10, qword ptr [rbp - 0x10]
    r10 = v6369;

    // 0x14226e1f1: sub rdi, r10
    rdi = v6349;

    // 0x14226e201: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7269;

    // 0x14226e216: imul rdx, r13
    rdx = v7291;

    // 0x14226e22e: add rax, r8
    rax = v6998;

    // 0x14226e239: add rax, r10
    rax = v7341;

    // 0x14226e242: add rax, rsi
    rax = v7365;

    // 0x14226e25d: pop rbp
    rbp = v2057;

    // 0x142135488: mov rbp, rsp
    rbp = v7412;

    // 0x142135492: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14213549a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421354a6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v6643;

    // 0x1421354ae: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1421354ed: sub rdx, r10
    rdx = t112;

    // 0x1421354f0: add rdx, rcx
    rdx = t113;

    // 0x1421354fd: add rcx, rdx
    rcx = t114;

    // 0x142135500: mov r11, rcx
    r11 = v7514;

    // 0x142135523: mov r10, rcx
    r10 = v7551;

    // 0x142135540: mov rbx, rax
    rbx = v7572;

    // 0x14213554d: mov rdi, r9
    rdi = v7449;

    // 0x142135550: xor rdi, rsi
    rdi = v7582;

    // 0x142135557: mov rcx, rdi
    rcx = v7593;

    // 0x14213555e: mov rax, rdi
    rax = v7593;

    // 0x142135580: mov rsi, r9
    rsi = v7449;

    // 0x142135583: mov r15, r9
    r15 = v7449;

    // 0x142135586: xor rsi, rdx
    rsi = v7652;

    // 0x14213558d: mov rcx, rsi
    rcx = v7665;

    // 0x142135594: mov rdi, rsi
    rdi = v7665;

    // 0x1421355a1: mov r9, rdi
    r9 = v7694;

    // 0x1421355ae: mov r8, r15
    r8 = v7656;

    // 0x1421355b1: xor r8, rdi
    r8 = v7703;

    // 0x1421355b8: mov rcx, r8
    rcx = v7714;

    // 0x1421355bf: mov rsi, r8
    rsi = v7714;

    // 0x1421355e1: mov rdi, r15
    rdi = v7656;

    // 0x1421355e4: xor rdi, rdx
    rdi = v7765;

    // 0x1421355eb: mov rcx, rdi
    rcx = v7776;

    // 0x1421355f2: mov r8, rdi
    r8 = v7776;

    // 0x142135624: imul r11, r13
    r11 = v7522;

    // 0x14213562f: imul r10, r13
    r10 = v7559;

    // 0x142135660: mov r8, r15
    r8 = v7656;

    // 0x142135663: xor r8, rdi
    r8 = v7926;

    // 0x14213566a: mov rcx, r8
    rcx = v7937;

    // 0x142135671: mov r9, r8
    r9 = v7937;

    // 0x14213569c: mov rbx, rax
    rbx = v7998;

    // 0x1421356b5: mov r8, rax
    r8 = v8018;

    // 0x1421356bf: mov rcx, r8
    rcx = v8031;

    // 0x1421356c6: mov rdx, r8
    rdx = v8031;

    // 0x1421356da: mov r10, rax
    r10 = v8018;

    // 0x1421356e4: mov rcx, r10
    rcx = v8071;

    // 0x1421356eb: mov r11, r10
    r11 = v8071;

    // 0x14213571d: mov r9, rax
    r9 = v8018;

    // 0x142135727: mov rcx, r9
    rcx = v8149;

    // 0x14213572e: mov r10, r9
    r10 = v8149;

    // 0x142135766: mov r9, rax
    r9 = v8018;

    // 0x142135770: mov rcx, r9
    rcx = v8236;

    // 0x142135777: mov r10, r9
    r10 = v8236;

    // 0x14213579f: mov r9, r8
    r9 = v8300;

    // 0x1421357b3: mov rcx, rax
    rcx = v8313;

    // 0x1421357ba: mov r10, rax
    r10 = v8313;

    // 0x1421357dc: mov rax, r10
    rax = v8371;

    // 0x1421357df: sub rax, rsi
    rax = v8389;

    // 0x1421357e2: mov r10, r12
    r10 = v6423;

    // 0x142135808: add r12, rsi
    r12 = v8205;

    // 0x14213580b: mov rcx, qword ptr [r10 + 0x198]
    rcx = t115;

    // 0x14213581c: mov rdi, rcx
    rdi = v8442;

    // 0x14213581f: mov rsi, rcx
    rsi = v8442;

    // 0x142135822: xor rdi, r8
    rdi = t116;

    // 0x142135825: imul rdi, r8
    rdi = t117;

    // 0x142135829: mov rcx, rdi
    rcx = v8457;

    // 0x14213582c: shr rcx, 0x3c
    rcx = t118;

    // 0x142135830: mov rdx, rdi
    rdx = v8457;

    // 0x142135833: shr rdx, 0x20
    rdx = t119;

    // 0x142135837: shr rdx, cl
    rdx = t120;

    // 0x142135844: mov r11, rsi
    r11 = v8448;

    // 0x142135847: mov rbx, rsi
    rbx = v8448;

    // 0x14213584a: xor r11, r9
    r11 = t121;

    // 0x14213584d: imul r11, r9
    r11 = t122;

    // 0x142135851: mov rcx, r11
    rcx = v8499;

    // 0x142135854: shr rcx, 0x3c
    rcx = t123;

    // 0x142135858: mov rsi, r11
    rsi = v8499;

    // 0x14213585b: shr rsi, 0x20
    rsi = t124;

    // 0x14213585f: shr rsi, cl
    rsi = t125;

    // 0x142135862: xor rdx, rdi
    rdx = t126;

    // 0x142135865: imul rdx, r8
    rdx = t127;

    // 0x142135869: xor rsi, r11
    rsi = t128;

    // 0x14213586c: imul rsi, r9
    rsi = t129;

    // 0x142135870: xor rdx, rsi
    rdx = t130;

    // 0x14213587d: xor r8, rdx
    r8 = t131;

    // 0x14213588a: mov rdi, rbx
    rdi = v8490;

    // 0x14213588d: xor rdi, rdx
    rdi = t132;

    // 0x142135890: imul rdi, rdx
    rdi = t133;

    // 0x142135894: mov rcx, rdi
    rcx = v8577;

    // 0x142135897: shr rcx, 0x3c
    rcx = t134;

    // 0x14213589b: mov r9, rdi
    r9 = v8577;

    // 0x14213589e: shr r9, 0x20
    r9 = t135;

    // 0x1421358a2: shr r9, cl
    r9 = t136;

    // 0x1421358a5: xor r9, rdi
    r9 = t137;

    // 0x1421358a8: imul r9, rdx
    r9 = t138;

    // 0x1421358ac: xor r9, rsi
    r9 = t139;

    // 0x1421358b9: xor rcx, r9
    rcx = t140;

    // 0x1421358bf: mov r13, r14
    r13 = v7464;

    // 0x1421358d6: sub rdi, r12
    rdi = v8666;

    // 0x1421358d9: imul rdi, rdx
    rdi = v8668;

    // 0x1421358dd: or rcx, r8
    rcx = t141;

    // 0x1421358e0: sete dl
    rdx = t142;

    // 0x1421358ed: mov r9, rbx
    r9 = v8490;

    // 0x1421358f4: xor r9, r8
    r9 = t143;

    // 0x1421358f7: imul r9, r8
    r9 = t144;

    // 0x1421358fb: mov rcx, r9
    rcx = v8711;

    // 0x1421358fe: shr rcx, 0x3c
    rcx = t145;

    // 0x142135902: mov r11, r9
    r11 = v8711;

    // 0x142135905: shr r11, 0x20
    r11 = t146;

    // 0x142135909: shr r11, cl
    r11 = t147;

    // 0x14213590c: xor r11, r9
    r11 = t148;

    // 0x14213590f: imul r11, r8
    r11 = t149;

    // 0x142135913: and dl, al
    rdx = t150;

    // 0x142135915: xor r11, rsi
    r11 = t151;

    // 0x142135928: sete r8b
    r8 = t152;

    // 0x14213592c: mov r11, r8
    r11 = v8782;

    // 0x142135939: mov r9, rbx
    r9 = v8490;

    // 0x14213593c: xor r9, r8
    r9 = t153;

    // 0x14213593f: imul r9, r8
    r9 = t154;

    // 0x142135943: mov rcx, r9
    rcx = v8797;

    // 0x142135946: shr rcx, 0x3c
    rcx = t155;

    // 0x14213594a: mov rbx, r9
    rbx = v8797;

    // 0x14213594d: shr rbx, 0x20
    rbx = t156;

    // 0x142135951: shr rbx, cl
    rbx = t157;

    // 0x142135954: movzx ecx, dl
    rcx = t158;

    // 0x142135957: and r11d, ecx
    r11 = t159;

    // 0x14213595a: mov r14, r11
    r14 = v8831;

    // 0x142135961: xor rbx, r9
    rbx = t160;

    // 0x142135964: imul rbx, r8
    rbx = t161;

    // 0x142135968: xor rbx, rsi
    rbx = t162;

    // 0x142135972: mov rdx, rbx
    rdx = v8862;

    // 0x142135975: sub rdx, r12
    rdx = v8880;

    // 0x142135978: sub rdx, rdi
    rdx = t163;

    // 0x142135985: mov r9, r15
    r9 = v7656;

    // 0x142135988: xor r9, r8
    r9 = v8898;

    // 0x14213598f: mov rcx, r9
    rcx = v8909;

    // 0x142135996: mov rsi, r9
    rsi = v8909;

    // 0x1421359aa: add rbx, rdx
    rbx = t164;

    // 0x1421359be: mov r9, r15
    r9 = v7656;

    // 0x1421359c1: xor r9, r8
    r9 = v8959;

    // 0x1421359c8: mov rcx, r9
    rcx = v8970;

    // 0x1421359cf: mov rdx, r9
    rdx = v8970;

    // 0x1421359fa: mov r9, r15
    r9 = v7656;

    // 0x1421359fd: xor r9, rsi
    r9 = v9026;

    // 0x142135a04: mov rcx, r9
    rcx = v9037;

    // 0x142135a0b: mov r11, r9
    r11 = v9037;

    // 0x142135a2c: imul rbx, r14
    rbx = t165;

    // 0x142135a41: mov r9, r15
    r9 = v7656;

    // 0x142135a4b: xor r9, r8
    r9 = v9106;

    // 0x142135a52: mov rcx, r9
    rcx = v9128;

    // 0x142135a59: mov r11, r9
    r11 = v9128;

    // 0x142135a82: mov r9, rcx
    r9 = v9199;

    // 0x142135a8f: mov r8, r15
    r8 = v7656;

    // 0x142135a92: xor r8, rax
    r8 = v9203;

    // 0x142135a99: mov rcx, r8
    rcx = v9214;

    // 0x142135aa0: mov r11, r8
    r11 = v9214;

    // 0x142135ab1: mov rcx, r9
    rcx = v9245;

    // 0x142135ac9: mov rax, r11
    rax = v9276;

    // 0x142135acc: sub rax, r12
    rax = v9294;

    // 0x142135ad2: sub rax, rbx
    rax = t166;

    // 0x142135adf: add r9, rax
    r9 = t167;

    // 0x142135ae6: lea rax, [rdi + rbx]
    rax = t168;

    // 0x142135aee: add rax, r12
    rax = v9334;

    // 0x142135af1: add rax, r9
    rax = v9347;

    // 0x142135af4: mov r11, qword ptr [r10 + 0x170]
    r11 = v6736;

    // 0x142135b05: mov r14, r11
    r14 = v9363;

    // 0x142135b08: xor r14, r8
    r14 = t169;

    // 0x142135b0b: imul r14, r8
    r14 = t170;

    // 0x142135b0f: mov rcx, r14
    rcx = v9376;

    // 0x142135b12: shr rcx, 0x3c
    rcx = t171;

    // 0x142135b16: mov rsi, r14
    rsi = v9376;

    // 0x142135b19: shr rsi, 0x20
    rsi = t172;

    // 0x142135b1d: shr rsi, cl
    rsi = t173;

    // 0x142135b2a: sub rdx, rax
    rdx = t174;

    // 0x142135b2d: xor rsi, r14
    rsi = t175;

    // 0x142135b30: imul rsi, r8
    rsi = t176;

    // 0x142135b3e: mov r14, r11
    r14 = v9363;

    // 0x142135b41: xor r14, r8
    r14 = t177;

    // 0x142135b44: imul r14, r8
    r14 = t178;

    // 0x142135b48: mov rcx, r14
    rcx = v9437;

    // 0x142135b4b: shr rcx, 0x3c
    rcx = t179;

    // 0x142135b4f: mov rax, r14
    rax = v9437;

    // 0x142135b52: shr rax, 0x20
    rax = t180;

    // 0x142135b56: shr rax, cl
    rax = t181;

    // 0x142135b59: xor rax, r14
    rax = t182;

    // 0x142135b5c: imul rax, r8
    rax = t183;

    // 0x142135b60: xor rsi, rax
    rsi = t184;

    // 0x142135b6d: mov r14, r11
    r14 = v9363;

    // 0x142135b70: xor r14, r8
    r14 = t185;

    // 0x142135b73: imul r14, r8
    r14 = t186;

    // 0x142135b77: mov rcx, r14
    rcx = v9495;

    // 0x142135b7a: shr rcx, 0x3c
    rcx = t187;

    // 0x142135b7e: mov r15, r14
    r15 = v9495;

    // 0x142135b81: shr r15, 0x20
    r15 = t188;

    // 0x142135b85: shr r15, cl
    r15 = t189;

    // 0x142135b92: xor rcx, rsi
    rcx = t190;

    // 0x142135b95: xor r15, r14
    r15 = t191;

    // 0x142135b98: imul r15, r8
    r15 = t192;

    // 0x142135b9c: xor r15, rax
    r15 = t193;

    // 0x142135ba9: xor rsi, r15
    rsi = t194;

    // 0x142135baf: mov r15, qword ptr [rbp - 8]
    r15 = v7483;

    // 0x142135bbe: imul rdx, r8
    rdx = v9407;

    // 0x142135bc2: or rsi, rcx
    rsi = t195;

    // 0x142135bc5: sete sil
    rsi = t196;

    // 0x142135bd3: mov r14, r11
    r14 = v9363;

    // 0x142135bda: xor r14, r8
    r14 = t197;

    // 0x142135bdd: imul r14, r8
    r14 = t198;

    // 0x142135be1: mov rcx, r14
    rcx = v9619;

    // 0x142135be4: shr rcx, 0x3c
    rcx = t199;

    // 0x142135be8: mov r13, r14
    r13 = v9619;

    // 0x142135beb: shr r13, 0x20
    r13 = t200;

    // 0x142135bef: shr r13, cl
    r13 = t201;

    // 0x142135bf2: and sil, r15b
    rsi = t202;

    // 0x142135bf5: xor r13, r14
    r13 = t203;

    // 0x142135bf8: imul r13, r8
    r13 = t204;

    // 0x142135bfc: xor r13, rax
    r13 = t205;

    // 0x142135c12: sete r8b
    r8 = t206;

    // 0x142135c16: movzx ecx, sil
    rcx = t207;

    // 0x142135c1a: and r8d, ecx
    r8 = t208;

    // 0x142135c27: xor r11, rsi
    r11 = t209;

    // 0x142135c2a: imul r11, rsi
    r11 = t210;

    // 0x142135c2e: mov rcx, r11
    rcx = v9708;

    // 0x142135c31: shr rcx, 0x3c
    rcx = t211;

    // 0x142135c35: mov r15, r11
    r15 = v9708;

    // 0x142135c38: shr r15, 0x20
    r15 = t212;

    // 0x142135c3c: shr r15, cl
    r15 = t213;

    // 0x142135c3f: xor r15, r11
    r15 = t214;

    // 0x142135c42: imul r15, rsi
    r15 = t215;

    // 0x142135c46: xor r15, rax
    r15 = t216;

    // 0x142135c49: mov rax, r15
    rax = v9748;

    // 0x142135c4c: sub rax, r12
    rax = v9755;

    // 0x142135c4f: sub rax, rdi
    rax = t217;

    // 0x142135c52: sub rax, rbx
    rax = t218;

    // 0x142135c55: sub rax, r9
    rax = v9773;

    // 0x142135c58: sub rax, rdx
    rax = t219;

    // 0x142135c65: add rcx, rax
    rcx = t220;

    // 0x142135c68: mov rax, qword ptr [r10]
    rax = v6425;

    // 0x142135c6f: add r12, rax
    r12 = v9807;

    // 0x142135c72: add r12, qword ptr [rbp - 0x10]
    r12 = t221;

    // 0x142135c76: add r12, r9
    r12 = v9828;

    // 0x142135c79: add r12, rdx
    r12 = t222;

    // 0x142135c7c: imul rcx, r8
    rcx = t223;

    // 0x142135c80: mov r11, r8
    r11 = v9692;

    // 0x142135c83: add r12, rcx
    r12 = t224;

    // 0x142135c86: mov r8, qword ptr [r10 + 0x88]
    r8 = v2058;

    // 0x142135c8d: mov eax, r8d
    rax = t225;

    // 0x142135c90: and eax, 0x68a90a7
    rax = t226;

    // 0x142135c95: add eax, eax
    rax = t227;

    // 0x142135c97: mov edx, r8d
    rdx = t228;

    // 0x142135c9a: sub rdx, rax
    rdx = t229;

    // 0x142135c9d: lea rax, [rdx + 0x68a90a7]
    rax = t230;

    // 0x142135ca9: or rax, rdi
    rax = t231;

    // 0x142135cac: lea r9, [rdx + 0x78a90a6]
    r9 = t232;

    // 0x142135cbd: mov r14, r9
    r14 = v9910;

    // 0x142135cc0: and r14, rcx
    r14 = t233;

    // 0x142135cc3: neg rax
    rax = t234;

    // 0x142135ccb: lea rax, [rdx + rax + 0x78a90a6]
    rax = t235;

    // 0x142135cd3: setb sil
    rsi = t236;

    // 0x142135cd7: and rax, rcx
    rax = t237;

    // 0x142135ce1: mov r9, qword ptr [r10 + 8]
    r9 = v6415;

    // 0x142135ce5: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x142135ce9: mov r13, qword ptr [r10 + 0xe8]
    r13 = v2051;

    // 0x142135d02: mov r10, qword ptr [rbp - 0x98]
    r10 = v7852;

    // 0x142135d0d: sbb esi, 0
    rsi = t238;

    // 0x142135d10: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7622;

    // 0x142135d14: mov r14, qword ptr [rbp - 0x18]
    r14 = v7867;

    // 0x142135d1c: shl rsi, 0x23
    rsi = t239;

    // 0x142135d20: or rsi, rax
    rsi = t240;

    // 0x142135d2d: imul rdi, rsi
    rdi = t241;

    // 0x142135d31: sub rsi, r9
    rsi = t242;

    // 0x142135d34: mov rax, qword ptr [rbp - 0x28]
    rax = v9571;

    // 0x142135d38: imul rsi, rax
    rsi = v10045;

    // 0x142135d3c: sub rdi, r9
    rdi = t243;

    // 0x142135d3f: add r9, rsi
    r9 = t244;

    // 0x142135d42: sub rdi, rsi
    rdi = t245;

    // 0x142135d45: mov r14, r11
    r14 = v9856;

    // 0x142135d4c: imul rdi, r11
    rdi = t246;

    // 0x142135d50: add rdi, r9
    rdi = t247;

    // 0x142135d53: sub r10, rdx
    r10 = t248;

    // 0x142135d56: or r14, rax
    r14 = t249;

    // 0x142135d59: imul r10, r14
    r10 = t250;

    // 0x142135d5d: add r10, rdx
    r10 = t251;

    // 0x142135d60: mov r11, qword ptr [rbp - 0x48]
    r11 = v8490;

    // 0x142135d64: sub r13, r11
    r13 = t252;

    // 0x142135d67: mov rax, qword ptr [rbp - 0x58]
    rax = v8342;

    // 0x142135d6b: or rax, qword ptr [rbp - 0x50]
    rax = v8831;

    // 0x142135d73: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8648;

    // 0x142135d77: or rdx, qword ptr [rbp - 0x60]
    rdx = v10165;

    // 0x142135d7b: or rdx, qword ptr [rbp - 0x30]
    rdx = v10167;

    // 0x142135d7f: or rdx, rax
    rdx = t253;

    // 0x142135d82: imul rdx, r13
    rdx = t254;

    // 0x142135d90: mov r9, r8
    r9 = v9866;

    // 0x142135d93: and r9, r13
    r9 = t255;

    // 0x142135d96: add r9, r9
    r9 = t256;

    // 0x142135d99: add r13, r8
    r13 = t257;

    // 0x142135d9c: mov rsi, r13
    rsi = v10211;

    // 0x142135d9f: sub r13, r9
    r13 = t258;

    // 0x142135da2: mov rbx, r8
    rbx = v9866;

    // 0x142135da5: and rbx, rcx
    rbx = t259;

    // 0x142135da8: and rsi, rcx
    rsi = t260;

    // 0x142135dab: and r13, rcx
    r13 = t261;

    // 0x142135dae: mov rax, qword ptr [rbp - 0x40]
    rax = v7464;

    // 0x142135dba: mov r9, r8
    r9 = v9866;

    // 0x142135dbd: shr r9, 0x23
    r9 = t262;

    // 0x142135dc1: shr r8, 0x22
    r8 = t263;

    // 0x142135dc5: and r8d, 0xfd8eec0
    r8 = t264;

    // 0x142135dd1: seta al
    rax = t265;

    // 0x142135dd4: or eax, r8d
    rax = t266;

    // 0x142135de4: lea rsi, [rsi + r12 - 0x81da1]
    rsi = t267;

    // 0x142135df0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8399;

    // 0x142135dfb: adc r9d, 0
    r9 = t268;

    // 0x142135dff: sub r9d, eax
    r9 = t269;

    // 0x142135e02: add r9d, 0x7ec7760
    r9 = t270;

    // 0x142135e09: shl r9, 0x23
    r9 = t271;

    // 0x142135e0d: or r9, r13
    r9 = t272;

    // 0x142135e10: shr r9, cl
    r9 = t273;

    // 0x142135e17: add rdx, r11
    rdx = t274;

    // 0x142135e24: imul rax, r9
    rax = t275;

    // 0x142135e28: sub r9, rdx
    r9 = t276;

    // 0x142135e2b: mov r10, qword ptr [rbp - 0x28]
    r10 = v9571;

    // 0x142135e2f: imul r9, r10
    r9 = v10440;

    // 0x142135e33: sub rax, rdx
    rax = t277;

    // 0x142135e36: sub rax, r9
    rax = t278;

    // 0x142135e39: add r9, rdx
    r9 = t279;

    // 0x142135e3c: imul rax, qword ptr [rbp - 8]
    rax = t280;

    // 0x142135e41: add r9, rax
    r9 = t281;

    // 0x142135e59: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9982;

    // 0x142135e61: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7656;

    // 0x142135e68: sub rdx, rsi
    rdx = v10505;

    // 0x142135e6b: mov r12, qword ptr [rbp - 0x60]
    r12 = v7998;

    // 0x142135e73: sub rcx, rsi
    rcx = v10507;

    // 0x142135e76: sub rcx, rdx
    rcx = v10527;

    // 0x142135e79: mov r13, qword ptr [rbp - 0x58]
    r13 = v8342;

    // 0x142135e81: add rcx, rdx
    rcx = v10523;

    // 0x142135e96: add rsi, rcx
    rsi = v10549;

    // 0x142135e99: sub rax, rcx
    rax = v10557;

    // 0x142135e9c: sub rdx, rcx
    rdx = v10563;

    // 0x142135ea2: mov rdi, rcx
    rdi = v10591;

    // 0x142135ea5: mov r8, qword ptr [rbp - 0x38]
    r8 = v8648;

    // 0x142135ead: sub rax, rdi
    rax = v10575;

    // 0x142135eb0: mov r11, qword ptr [rbp - 0x50]
    r11 = v8831;

    // 0x142135ebc: add rsi, r9
    rsi = v10621;

    // 0x142135ebf: sub rcx, r9
    rcx = v10591;

    // 0x142135ec2: sub rdx, rdi
    rdx = v10583;

    // 0x142135ec5: sub rdx, rax
    rdx = v10639;

    // 0x142135ecd: add rsi, rcx
    rsi = v10655;

    // 0x142135ed0: sub rdx, rcx
    rdx = v10647;

    // 0x142135ed7: add rdx, rsi
    rdx = v10659;

    // 0x142135eeb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7464;

    // 0x142135ef2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7451;

    // 0x142135ef9: mov rcx, rdi
    rcx = v10709;

    // 0x142135efc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9363;

    // 0x142135f00: sub rcx, rdx
    rcx = t282;

    // 0x142135f03: add rcx, rax
    rcx = t283;

    // 0x142135f10: add rax, rcx
    rax = t284;

    // 0x142135f13: imul rax, r10
    rax = v10733;

    // 0x142135f21: imul rcx, rdi
    rcx = t285;

    // 0x142135f25: sub rcx, rdx
    rcx = t286;

    // 0x142135f28: add rdx, rax
    rdx = t287;

    // 0x142135f2b: sub rcx, rax
    rcx = t288;

    // 0x142135f38: add rax, rcx
    rax = t289;

    // 0x142135f3b: mov r14, qword ptr [rbp - 8]
    r14 = v9856;

    // 0x142135f3f: imul rax, r14
    rax = t290;

    // 0x142135f43: add rax, rdx
    rax = t291;

    // 0x142135f5a: mov rcx, rsi
    rcx = v10700;

    // 0x142135f6a: mov rcx, rdi
    rcx = v10709;

    // 0x142135f6d: add rcx, rax
    rcx = t292;

    // 0x142135f7a: sub rdx, rcx
    rdx = t293;

    // 0x142135f7d: mov r10, rcx
    r10 = v10832;

    // 0x142135f84: add rax, rdx
    rax = v10812;

    // 0x142135f8a: add rcx, rdx
    rcx = v10832;

    // 0x142135f97: mov rdi, rax
    rdi = v10880;

    // 0x142135f9a: sub rdi, rcx
    rdi = t294;

    // 0x142135fa1: sub rsi, rdi
    rsi = v10864;

    // 0x142135fb1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8490;

    // 0x142135fb5: sub rsi, r10
    rsi = t295;

    // 0x142135fb8: sub rsi, rdx
    rsi = v10916;

    // 0x142135fbb: add rcx, rdi
    rcx = v10872;

    // 0x142135fbe: sub rsi, rdi
    rsi = v10924;

    // 0x142135fc1: mov r10, r8
    r10 = v10601;

    // 0x142135fc4: imul r9, r8
    r9 = v10906;

    // 0x142135fc8: add rcx, r9
    rcx = t296;

    // 0x142135fcb: sub rsi, r9
    rsi = t297;

    // 0x142135fce: sub rax, rcx
    rax = t298;

    // 0x142135fd1: imul rax, r11
    rax = t299;

    // 0x142135fd5: sub rsi, rax
    rsi = t300;

    // 0x142135fe2: add rdx, rsi
    rdx = t301;

    // 0x142135fe5: add rax, rcx
    rax = t302;

    // 0x142135fe8: mov r8, qword ptr [rbp - 0x30]
    r8 = v9245;

    // 0x142135ff0: add rax, rdx
    rax = v11000;

    // 0x142135ffd: sub rcx, rax
    rcx = t303;

    // 0x14213600a: add rdx, rax
    rdx = t304;

    // 0x14213600d: imul rcx, r14
    rcx = t305;

    // 0x142136011: mov r9, r14
    r9 = v10785;

    // 0x142136014: add rdx, rcx
    rdx = t306;

    // 0x14213601e: mov r14, qword ptr [rbp - 0x80]
    r14 = v9807;

    // 0x142136022: mov rax, qword ptr [rbp - 0x68]
    rax = v7436;

    // 0x14213603b: add rsi, rdx
    rsi = v11071;

    // 0x142136048: mov rcx, rax
    rcx = v11095;

    // 0x14213604e: mov rdi, r13
    rdi = v10543;

    // 0x142136055: add rdx, rcx
    rdx = v11109;

    // 0x142136058: add rcx, rsi
    rcx = v11087;

    // 0x142136060: sub rsi, rdx
    rsi = v11129;

    // 0x142136063: mov r13, qword ptr [rbp - 0x90]
    r13 = v9276;

    // 0x14213606a: sub r13, rdx
    r13 = v11139;

    // 0x14213606d: imul rsi, r10
    rsi = v11131;

    // 0x14213607a: mov r10, r11
    r10 = v10615;

    // 0x14213607d: imul rax, r11
    rax = t307;

    // 0x142136081: sub r13, rax
    r13 = t308;

    // 0x14213608e: add rdx, r13
    rdx = t309;

    // 0x142136091: add rax, rcx
    rax = t310;

    // 0x142136098: add rax, rdx
    rax = v11201;

    // 0x1421360a5: sub rcx, rax
    rcx = t311;

    // 0x1421360b2: add rdx, rax
    rdx = t312;

    // 0x1421360b5: imul rcx, r9
    rcx = t313;

    // 0x1421360b9: add rdx, rcx
    rdx = t314;

    // 0x1421360cd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10147;

    // 0x1421360d1: imul rax, rdx
    rax = t315;

    // 0x1421360df: imul rcx, rdx
    rcx = t316;

    // 0x1421360ed: add rdx, rcx
    rdx = t317;

    // 0x1421360fa: add rcx, rax
    rcx = t318;

    // 0x1421360fd: imul rdx, r9
    rdx = t319;

    // 0x142136101: mov r11, r9
    r11 = v11046;

    // 0x142136104: add rcx, rdx
    rcx = t320;

    // 0x14213610e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7882;

    // 0x142136115: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8371;

    // 0x142136130: lea rcx, [rsi + rax]
    rcx = v11323;

    // 0x142136134: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8862;

    // 0x14213613b: sub r13, rcx
    r13 = t321;

    // 0x142136148: add rdx, r13
    rdx = t322;

    // 0x14213614b: sub r15, rcx
    r15 = t323;

    // 0x14213614e: imul rdx, r10
    rdx = t324;

    // 0x142136152: sub r15, rdx
    r15 = t325;

    // 0x14213615f: add rcx, r15
    rcx = t326;

    // 0x142136165: add rsi, rax
    rsi = v11401;

    // 0x142136168: add rsi, rdx
    rsi = t327;

    // 0x142136175: add rax, rsi
    rax = t328;

    // 0x142136178: imul rcx, r9
    rcx = t329;

    // 0x14213617c: add rax, rcx
    rax = t330;

    // 0x1421361ac: lea rcx, [rdx + r9]
    rcx = v11470;

    // 0x1421361b4: sub rdx, rcx
    rdx = v11466;

    // 0x1421361c1: add rsi, rdx
    rsi = v11486;

    // 0x1421361c4: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11488;

    // 0x1421361cf: imul r9, r10
    r9 = t331;

    // 0x1421361d3: sub rdx, r9
    rdx = t332;

    // 0x1421361d6: mov r15, r9
    r15 = v11516;

    // 0x1421361e3: add rdi, rdx
    rdi = t333;

    // 0x1421361ea: sub rdx, rdi
    rdx = v11520;

    // 0x1421361f7: add r9, rdx
    r9 = t334;

    // 0x1421361fa: imul r9, qword ptr [rbp - 0x28]
    r9 = v11554;

    // 0x1421361ff: sub rdx, r9
    rdx = t335;

    // 0x14213620c: add r10, rdx
    r10 = t336;

    // 0x14213620f: imul r10, r11
    r10 = t337;

    // 0x142136213: add rax, qword ptr [rbp - 0x68]
    rax = v7436;

    // 0x142136217: add rax, rcx
    rax = v11588;

    // 0x14213621d: add rax, r15
    rax = t338;

    // 0x142136220: add rax, rdi
    rax = v11612;

    // 0x142136223: add rax, r9
    rax = t339;

    // 0x142136226: add rax, r10
    rax = t340;

    // 0x142136233: add rcx, rax
    rcx = t341;

    // 0x142136236: add rcx, qword ptr [rbp - 0x20]
    rcx = t342;

    // 0x14213623a: mov r12, rbx
    r12 = v10343;

    // 0x142136244: pop rbp
    rbp = v7407;

    // 0x1403e4470: mov rsp, r12
    rsp = v11662;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10100;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10127;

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
    r9 = v10482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10679;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rdx = v10791;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025d54: mov rbx, r9
    rbx = v11720;

    // 0x140025d57: shl rbx, 0x18
    rbx = t343;

    // 0x140025d5b: or rbx, rcx
    rbx = t344;

    // 0x140025d68: mov r9, rbx
    r9 = v11881;

    // 0x140025d6b: imul r9, rax
    r9 = t345;

    // 0x140025d6f: mov r13, r9
    r13 = v11892;

    // 0x140025d72: shr r13, 0x20
    r13 = t346;

    // 0x140025d76: mov rcx, r9
    rcx = v11892;

    // 0x140025d79: shr rcx, 0x3c
    rcx = t347;

    // 0x140025d7d: shr r13, cl
    r13 = t348;

    // 0x140025d80: mov r15, r8
    r15 = v11696;

    // 0x140025d83: mov rsi, rdx
    rsi = v11746;

    // 0x140025d86: xor r13, r9
    r13 = t349;

    // 0x140025d89: imul r13, rax
    r13 = t350;

    // 0x140025d8d: xor r13, rbx
    r13 = t351;

    // 0x140025d9a: imul rax, r13
    rax = t352;

    // 0x140025da5: neg rax
    rax = t353;

    // 0x140025db6: imul rax, r13
    rax = t354;

    // 0x140025dc1: neg rax
    rax = t355;

    // 0x140025dc4: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140025dd2: imul rax, r13
    rax = t356;

    // 0x140025de0: xor rdi, rbx
    rdi = t357;

    // 0x140025de3: xor rdi, rax
    rdi = t358;

    // 0x140025de6: movabs r14, 0xffffffffffff
    r14 = 0xffffffffffff;

    // 0x140025df0: mov r9, rcx
    r9 = v11959;

    // 0x140025df3: and r9, r14
    r9 = 0x0;

    // 0x140025df6: shr rcx, 0x30
    rcx = 0x0;

    // 0x140025e04: imul rbp, r13
    rbp = t359;

    // 0x140025e0f: sub rax, rbp
    rax = t360;

    // 0x140025e12: mov r8, rdi
    r8 = v11994;

    // 0x140025e15: call rax
    rsp = 0x7fff001fef78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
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
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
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
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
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
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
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
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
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
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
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
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d1034: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429e56e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429e56f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14226d43c: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14226d44b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x14226d454: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t445;
    *(uint8_t*)0x7fff001fee16 = t446;
    *(uint8_t*)0x7fff001fee15 = t447;
    *(uint8_t*)0x7fff001fee14 = t448;
    *(uint8_t*)0x7fff001fee13 = t449;
    *(uint8_t*)0x7fff001fee12 = t450;
    *(uint8_t*)0x7fff001fee11 = t451;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14226d45d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x14226d46c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x14226d480: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t466;
    *(uint8_t*)0x7fff001fed5e = t467;
    *(uint8_t*)0x7fff001fed5d = t468;
    *(uint8_t*)0x7fff001fed5c = t469;
    *(uint8_t*)0x7fff001fed5b = t470;
    *(uint8_t*)0x7fff001fed5a = t471;
    *(uint8_t*)0x7fff001fed59 = t472;
    *(uint64_t*)0x7fff001fed58 = v2846;

    // 0x14226d4ac: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28227556c45b693e;

    // 0x14226d4cd: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2872;

    // 0x14226d4db: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2930;

    // 0x14226d4ed: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x14226d4f8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t473;
    *(uint8_t*)0x7fff001fed6e = t474;
    *(uint8_t*)0x7fff001fed6d = t475;
    *(uint8_t*)0x7fff001fed6c = t476;
    *(uint8_t*)0x7fff001fed6b = t477;
    *(uint8_t*)0x7fff001fed6a = t478;
    *(uint8_t*)0x7fff001fed69 = t479;
    *(uint64_t*)0x7fff001fed68 = v2968;

    // 0x14226d59e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226d5a4: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x14226d5b1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2983;

    // 0x14226d5e7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226d5ee: mov dword ptr [rbp - 0x2c], r10d
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x14226d631: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226d63c: mov dword ptr [rbp - 0x24], eax
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x14226d649: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3342;

    // 0x14226d680: cmp r13, r10
    *(bytes<0>*)<sym> = 0x117cf25e7b9c931c;

    // 0x14226d686: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3422;

    // 0x14226d6ad: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3497;

    // 0x14226d6f3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3574;

    // 0x14226d7d1: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3831;

    // 0x14226d827: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2f835c71bb32787;

    // 0x14226d834: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3947;

    // 0x14226d868: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4016;

    // 0x14226d931: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2859;

    // 0x14226d93b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4268;

    // 0x14226d99a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6f9ad6ce0c86176d;

    // 0x14226d9ce: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4439;

    // 0x14226d9fd: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4507;

    // 0x14226da7c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4655;

    // 0x14226da93: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226dad4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226db19: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14226db2b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4863;

    // 0x14226db5b: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4932;

    // 0x14226dbec: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2c21d3594db1a570;

    // 0x14226dc31: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5ccd3462498566d9;

    // 0x14226dc70: cmp r13, rax
    *(bytes<0>*)<sym> = 0x62a346066690218d;

    // 0x14226dc82: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5291;

    // 0x14226dcf0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5463;

    // 0x14226dcf8: mov edx, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x14226dcfb: and edx, 0x9efc66a
    *(bytes<0>*)<sym> = t481;

    // 0x14226dd01: add edx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x14226dd08: lea ebx, [r11 + rdi]
    *(bytes<0>*)<sym> = t483;

    // 0x14226dd11: and ebx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x14226dd13: neg edx
    *(bytes<0>*)<sym> = t485;

    // 0x14226dd15: add edx, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x14226dd18: add edx, 0x49efc66a
    *(bytes<0>*)<sym> = t487;

    // 0x14226dd1e: and edx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x14226dd2e: and r8d, 0x74176b63
    *(bytes<0>*)<sym> = t489;

    // 0x14226dd37: cmp ebx, edi
    *(bytes<0>*)<sym> = t490;

    // 0x14226dd3f: cmp edx, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14226dd5a: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0xe7;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0xfb;
    *(uint8_t*)0x7fff001fed53 = 0xc1;
    *(uint8_t*)0x7fff001fed52 = 0x21;
    *(uint8_t*)0x7fff001fed51 = 0xcd;
    *(uint64_t*)0x7fff001fed50 = v5618;

    // 0x14226dd5e: add r9d, esi
    *(bytes<0>*)<sym> = t492;

    // 0x14226dd67: lea r10d, [r9 + r15]
    *(bytes<0>*)<sym> = t493;

    // 0x14226dd6e: and ebx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x14226dd70: sub r10d, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x14226dd73: sub r10d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x14226dd76: and eax, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14226dd8e: cmp ebx, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x14226dd95: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t499;

    // 0x14226dda6: cmp eax, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x14226ddab: add r8d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x14226ddae: neg r8d
    *(bytes<0>*)<sym> = t502;

    // 0x14226ddb1: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t503;

    // 0x14226ddda: movzx edx, sil
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x14226de00: mov r13d, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x14226de03: and r13d, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x14226de06: mov esi, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x14226de09: and esi, 0xefc66a
    *(bytes<0>*)<sym> = t507;

    // 0x14226de0f: add esi, esi
    *(bytes<0>*)<sym> = t508;

    // 0x14226de11: lea r15d, [r11 + 0x1efc66a]
    *(bytes<0>*)<sym> = t509;

    // 0x14226de18: and r15d, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x14226de1b: neg esi
    *(bytes<0>*)<sym> = t511;

    // 0x14226de1d: add esi, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x14226de20: add esi, 0x1efc66a
    *(bytes<0>*)<sym> = t513;

    // 0x14226de26: and esi, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x14226de30: mov ebx, edi
    *(bytes<0>*)<sym> = t515;

    // 0x14226de32: and ebx, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x14226de3c: and r9d, 0x1dad8c9
    *(bytes<0>*)<sym> = t517;

    // 0x14226de46: cmp esi, r15d
    *(bytes<0>*)<sym> = t518;

    // 0x14226de4d: cmp r15d, r13d
    *(bytes<0>*)<sym> = t519;

    // 0x14226de50: adc edi, 0xed6c64
    *(bytes<0>*)<sym> = t520;

    // 0x14226de59: sub r15d, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14226de5c: sub r15d, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x14226de69: and r13d, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x14226de6c: and edi, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x14226de7a: and r11d, 0x3e82
    *(bytes<0>*)<sym> = t525;

    // 0x14226de84: cmp r13d, edi
    *(bytes<0>*)<sym> = t526;

    // 0x14226de8b: add r9d, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x14226de8e: neg r9d
    *(bytes<0>*)<sym> = t528;

    // 0x14226de94: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t529;

    // 0x14226de9f: and r13d, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x14226dea2: or r13d, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x14226dea5: or r13d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x14226dea8: cmp edi, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x14226deaf: sub r8d, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x14226debf: add r8d, 0x1f41
    *(bytes<0>*)<sym> = t535;

    // 0x14226df0a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6301;

    // 0x14226df22: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6334;

    // 0x14226df41: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6369;

    // 0x14226df6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6425;

    // 0x14226df70: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v6415;

    // 0x14226e01a: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6643;

    // 0x14226e058: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v6736;

    // 0x14226e0bb: mov esi, edx
    *(bytes<0>*)<sym> = t550;

    // 0x14226e0bd: sub esi, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14226e0c3: add esi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14226e0ca: sub ecx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14226e0d0: add ecx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x14226e0d2: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint32_t*)0x7fff001fefd8 = v6893;

    // 0x14226e0ee: sub edx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x14226e0f4: add edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x14226e0fb: sub eax, edx
    *(bytes<0>*)<sym> = t560;

    // 0x14226e101: add eax, edx
    *(bytes<0>*)<sym> = t561;

    // 0x14226e103: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t562;
    *(uint8_t*)0x7fff001fefde = t563;
    *(uint8_t*)0x7fff001fefdd = t564;
    *(uint8_t*)0x7fff001fefdc = t565;
    *(uint32_t*)0x7fff001fefdc = v6982;

    // 0x14226e13b: mov dword ptr [r12 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0xa73b643a;

    // 0x14226e163: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x4b2ecf35;

    // 0x14226e177: mov dword ptr [r12 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0xe056de0a;

    // 0x14226e1a0: mov dword ptr [r12 + 0x1ac], ecx
    *(uint32_t*)0x7fff001fefec = 0x7843bece;

    // 0x14226e1ca: mov dword ptr [r12 + 0x1b0], edx
    *(uint32_t*)0x7fff001feff0 = 0x3778d8d3;

    // 0x14226e1d6: mov dword ptr [r12 + 0x1b4], ecx
    *(uint32_t*)0x7fff001feff4 = 0xec7ce971;

    // 0x142135487: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v7407;

    // 0x1421354a2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v7436;

    // 0x1421354b6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t573;
    *(uint8_t*)0x7fff001fed86 = t574;
    *(uint8_t*)0x7fff001fed85 = t575;
    *(uint8_t*)0x7fff001fed84 = t576;
    *(uint8_t*)0x7fff001fed83 = t577;
    *(uint8_t*)0x7fff001fed82 = t578;
    *(uint8_t*)0x7fff001fed81 = t579;
    *(uint64_t*)0x7fff001fed80 = v7451;

    // 0x1421354d2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xee767b7be000cf4;

    // 0x14213556b: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7622;

    // 0x142135620: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v7483;

    // 0x142135628: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t580;
    *(uint8_t*)0x7fff001fed9e = t581;
    *(uint8_t*)0x7fff001fed9d = t582;
    *(uint8_t*)0x7fff001fed9c = t583;
    *(uint8_t*)0x7fff001fed9b = t584;
    *(uint8_t*)0x7fff001fed9a = t585;
    *(uint8_t*)0x7fff001fed99 = t586;
    *(uint64_t*)0x7fff001fed98 = v7852;

    // 0x142135633: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7867;

    // 0x14213563a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0x5a;
    *(uint8_t*)0x7fff001fed7d = 0xce;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0xd7;
    *(uint8_t*)0x7fff001fed7a = 0x58;
    *(uint8_t*)0x7fff001fed79 = 0x5b;
    *(uint64_t*)0x7fff001fed78 = v7882;

    // 0x14213568f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x62167af65652666f;

    // 0x14213569f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7998;

    // 0x142135798: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x21af1103da64407;

    // 0x1421357c7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8342;

    // 0x1421357d5: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xd;
    *(uint8_t*)0x7fff001fed8e = 0x68;
    *(uint8_t*)0x7fff001fed8d = 0x51;
    *(uint8_t*)0x7fff001fed8c = 0x4b;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x9b;
    *(uint8_t*)0x7fff001fed89 = 0xd4;
    *(uint64_t*)0x7fff001fed88 = v8371;

    // 0x142135802: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5903a9a931de522c;

    // 0x1421358c2: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xe9;
    *(uint8_t*)0x7fff001fedf4 = 0x71;
    *(uint8_t*)0x7fff001fedf3 = 0x37;
    *(uint8_t*)0x7fff001fedf2 = 0x78;
    *(uint8_t*)0x7fff001fedf1 = 0xd8;
    *(uint64_t*)0x7fff001fedf0 = v7464;

    // 0x1421358c8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8648;

    // 0x1421358f0: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = v6992;
    *(uint8_t*)0x7fff001fedee = v6993;
    *(uint8_t*)0x7fff001feded = v6994;
    *(uint8_t*)0x7fff001fedec = v6995;
    *(uint8_t*)0x7fff001fedeb = v6903;
    *(uint8_t*)0x7fff001fedea = v6904;
    *(uint8_t*)0x7fff001fede9 = v6905;
    *(uint64_t*)0x7fff001fede8 = v8490;

    // 0x142135925: cmp r11, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x142135954: movzx ecx, dl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x142135957: and r11d, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x14213595d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t591;
    *(uint8_t*)0x7fff001fede6 = t592;
    *(uint8_t*)0x7fff001fede5 = t593;
    *(uint8_t*)0x7fff001fede4 = t594;
    *(uint8_t*)0x7fff001fede3 = t595;
    *(uint8_t*)0x7fff001fede2 = t596;
    *(uint8_t*)0x7fff001fede1 = t597;
    *(uint64_t*)0x7fff001fede0 = v8831;

    // 0x14213596b: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t598;
    *(uint8_t*)0x7fff001fed96 = t599;
    *(uint8_t*)0x7fff001fed95 = t600;
    *(uint8_t*)0x7fff001fed94 = t601;
    *(uint8_t*)0x7fff001fed93 = t602;
    *(uint8_t*)0x7fff001fed92 = t603;
    *(uint8_t*)0x7fff001fed91 = t604;
    *(uint64_t*)0x7fff001fed90 = v8862;

    // 0x142135a44: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7656;

    // 0x142135a7c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78fc210178bad2cf;

    // 0x142135ab4: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9245;

    // 0x142135ac2: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x17;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0xa0;
    *(uint8_t*)0x7fff001feda4 = 0x19;
    *(uint8_t*)0x7fff001feda3 = 0xaf;
    *(uint8_t*)0x7fff001feda2 = 0x3c;
    *(uint8_t*)0x7fff001feda1 = 0xaa;
    *(uint64_t*)0x7fff001feda0 = v9276;

    // 0x142135aea: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t605;
    *(uint8_t*)0x7fff001fee26 = t606;
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee24 = t608;
    *(uint8_t*)0x7fff001fee23 = t609;
    *(uint8_t*)0x7fff001fee22 = t610;
    *(uint8_t*)0x7fff001fee21 = t611;
    *(uint64_t*)0x7fff001fee20 = v9334;

    // 0x142135bba: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9571;

    // 0x142135bd6: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t612;
    *(uint8_t*)0x7fff001fedbe = t613;
    *(uint8_t*)0x7fff001fedbd = t614;
    *(uint8_t*)0x7fff001fedbc = t615;
    *(uint8_t*)0x7fff001fedbb = t616;
    *(uint8_t*)0x7fff001fedba = t617;
    *(uint8_t*)0x7fff001fedb9 = t618;
    *(uint64_t*)0x7fff001fedb8 = v9363;

    // 0x142135c09: cmp r13, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x142135c16: movzx ecx, sil
    *(bytes<0>*)<sym> = t620;
    *(bytes<0>*)<sym> = t621;

    // 0x142135c1a: and r8d, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x142135c6b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xef;
    *(uint8_t*)0x7fff001fedb6 = 0xfb;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x55;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xaf;
    *(uint64_t*)0x7fff001fedb0 = v9807;

    // 0x142135c8d: mov eax, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x142135c90: and eax, 0x68a90a7
    *(bytes<0>*)<sym> = t624;

    // 0x142135c95: add eax, eax
    *(bytes<0>*)<sym> = t625;

    // 0x142135c97: mov edx, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x142135cc8: cmp r9, rdi
    *(bytes<0>*)<sym> = t626;

    // 0x142135cda: cmp r14, rax
    *(bytes<0>*)<sym> = t627;

    // 0x142135cdd: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8399;

    // 0x142135cf7: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x4b;
    *(uint8_t*)0x7fff001fee26 = 0x2e;
    *(uint8_t*)0x7fff001fee25 = 0xcf;
    *(uint8_t*)0x7fff001fee24 = 0x35;
    *(uint8_t*)0x7fff001fee23 = 0xa7;
    *(uint8_t*)0x7fff001fee22 = 0x3b;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint64_t*)0x7fff001fee20 = v9982;

    // 0x142135d0d: sbb esi, 0
    *(bytes<0>*)<sym> = t628;

    // 0x142135d18: mov qword ptr [r14 + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5d;
    *(uint64_t*)0x7fff001ff008 = v10010;

    // 0x142135d48: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t629;
    *(uint8_t*)0x7fff001fee2e = t630;
    *(uint8_t*)0x7fff001fee2d = t631;
    *(uint8_t*)0x7fff001fee2c = t632;
    *(uint8_t*)0x7fff001fee2b = t633;
    *(uint8_t*)0x7fff001fee2a = t634;
    *(uint8_t*)0x7fff001fee29 = t635;
    *(uint64_t*)0x7fff001fee28 = v9856;

    // 0x142135d6f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint8_t*)0x7fff001fee1b = t595;
    *(uint8_t*)0x7fff001fee1a = t596;
    *(uint8_t*)0x7fff001fee19 = t597;
    *(uint64_t*)0x7fff001fee18 = v10147;

    // 0x142135dc5: and r8d, 0xfd8eec0
    *(bytes<0>*)<sym> = t640;

    // 0x142135dce: cmp r13, rsi
    *(bytes<0>*)<sym> = t641;

    // 0x142135dd4: or eax, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x142135dd7: cmp rsi, rbx
    *(bytes<0>*)<sym> = t643;

    // 0x142135dec: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v10330;

    // 0x142135df4: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v10330;

    // 0x142135df7: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v10100;

    // 0x142135dfb: adc r9d, 0
    *(bytes<0>*)<sym> = t658;

    // 0x142135dff: sub r9d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x142135e02: add r9d, 0x7ec7760
    *(bytes<0>*)<sym> = t660;

    // 0x142135e13: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t661;
    *(uint8_t*)0x7fff001fee76 = t662;
    *(uint8_t*)0x7fff001fee75 = t663;
    *(uint8_t*)0x7fff001fee74 = t664;
    *(uint8_t*)0x7fff001fee73 = t665;
    *(uint8_t*)0x7fff001fee72 = t666;
    *(uint8_t*)0x7fff001fee71 = t667;
    *(uint64_t*)0x7fff001fee70 = v10127;

    // 0x142135e44: mov qword ptr [rbx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t668;
    *(uint8_t*)0x7fff001fef2e = t669;
    *(uint8_t*)0x7fff001fef2d = t670;
    *(uint8_t*)0x7fff001fef2c = t671;
    *(uint8_t*)0x7fff001fef2b = t672;
    *(uint8_t*)0x7fff001fef2a = t673;
    *(uint8_t*)0x7fff001fef29 = t674;
    *(uint64_t*)0x7fff001fef28 = v10482;

    // 0x142135eda: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10679;

    // 0x142135f46: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t675;
    *(uint8_t*)0x7fff001fefb6 = t676;
    *(uint8_t*)0x7fff001fefb5 = t677;
    *(uint8_t*)0x7fff001fefb4 = t678;
    *(uint8_t*)0x7fff001fefb3 = t679;
    *(uint8_t*)0x7fff001fefb2 = t680;
    *(uint8_t*)0x7fff001fefb1 = t681;
    *(uint64_t*)0x7fff001fefb0 = v10791;

    // 0x142136017: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t682;
    *(uint8_t*)0x7fff001fefde = t683;
    *(uint8_t*)0x7fff001fefdd = t684;
    *(uint8_t*)0x7fff001fefdc = t685;
    *(uint8_t*)0x7fff001fefdb = t686;
    *(uint8_t*)0x7fff001fefda = t687;
    *(uint8_t*)0x7fff001fefd9 = t688;
    *(uint64_t*)0x7fff001fefd8 = v11048;

    // 0x1421360bc: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t689;
    *(uint8_t*)0x7fff001fefe6 = t690;
    *(uint8_t*)0x7fff001fefe5 = t691;
    *(uint8_t*)0x7fff001fefe4 = t692;
    *(uint8_t*)0x7fff001fefe3 = t693;
    *(uint8_t*)0x7fff001fefe2 = t694;
    *(uint8_t*)0x7fff001fefe1 = t695;
    *(uint64_t*)0x7fff001fefe0 = v11245;

    // 0x142136107: mov qword ptr [rbx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t696;
    *(uint8_t*)0x7fff001fefee = t697;
    *(uint8_t*)0x7fff001fefed = t698;
    *(uint8_t*)0x7fff001fefec = t699;
    *(uint8_t*)0x7fff001fefeb = t700;
    *(uint8_t*)0x7fff001fefea = t701;
    *(uint8_t*)0x7fff001fefe9 = t702;
    *(uint64_t*)0x7fff001fefe8 = v11304;

    // 0x14213617f: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t703;
    *(uint8_t*)0x7fff001feff6 = t704;
    *(uint8_t*)0x7fff001feff5 = t705;
    *(uint8_t*)0x7fff001feff4 = t706;
    *(uint8_t*)0x7fff001feff3 = t707;
    *(uint8_t*)0x7fff001feff2 = t708;
    *(uint8_t*)0x7fff001feff1 = t709;
    *(uint64_t*)0x7fff001feff0 = v11439;

    // 0x1403e4473: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4478;

    // 0x1403e4480: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4484;

    // 0x140025d44: push r15
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v11726;

    // 0x140025d46: push r14
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v11702;

    // 0x140025d48: push r13
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v11724;

    // 0x140025d4a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11700;

    // 0x140025d4c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t731;
    *(uint8_t*)0x7fff001fefd6 = t732;
    *(uint8_t*)0x7fff001fefd5 = t733;
    *(uint8_t*)0x7fff001fefd4 = t734;
    *(uint8_t*)0x7fff001fefd3 = t735;
    *(uint8_t*)0x7fff001fefd2 = t736;
    *(uint8_t*)0x7fff001fefd1 = t737;
    *(uint64_t*)0x7fff001fefd0 = v11710;

    // 0x140025d4d: push rdi
    *(uint8_t*)0x7fff001fefcf = t738;
    *(uint8_t*)0x7fff001fefce = t739;
    *(uint8_t*)0x7fff001fefcd = t740;
    *(uint8_t*)0x7fff001fefcc = t741;
    *(uint8_t*)0x7fff001fefcb = t742;
    *(uint8_t*)0x7fff001fefca = t743;
    *(uint8_t*)0x7fff001fefc9 = t744;
    *(uint64_t*)0x7fff001fefc8 = v11742;

    // 0x140025d4e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t745;
    *(uint8_t*)0x7fff001fefc6 = t746;
    *(uint8_t*)0x7fff001fefc5 = t747;
    *(uint8_t*)0x7fff001fefc4 = t748;
    *(uint8_t*)0x7fff001fefc3 = t749;
    *(uint8_t*)0x7fff001fefc2 = t750;
    *(uint8_t*)0x7fff001fefc1 = t751;
    *(uint64_t*)0x7fff001fefc0 = v11732;

    // 0x140025d4f: push rbx
    *(uint8_t*)0x7fff001fefbf = t752;
    *(uint8_t*)0x7fff001fefbe = t753;
    *(uint8_t*)0x7fff001fefbd = t754;
    *(uint8_t*)0x7fff001fefbc = t755;
    *(uint8_t*)0x7fff001fefbb = t756;
    *(uint8_t*)0x7fff001fefba = t757;
    *(uint8_t*)0x7fff001fefb9 = t758;
    *(uint64_t*)0x7fff001fefb8 = v11740;

    // 0x140025e15: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x2;
    *(uint8_t*)0x7fff001fef79 = 0x5e;
    *(uint64_t*)0x7fff001fef78 = 0x140025e17;

    // 0xb179aff2ec415b10: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t759;
    *(uint8_t*)0xb179aff2ec415b10 = t759;

    // 0xb179aff2ec415b12: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t760;
    *(uint8_t*)0xb179aff2ec415b10 = t760;

    // 0xb179aff2ec415b14: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t761;
    *(uint8_t*)0xb179aff2ec415b10 = t761;

    // 0xb179aff2ec415b16: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t762;
    *(uint8_t*)0xb179aff2ec415b10 = t762;

    // 0xb179aff2ec415b18: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t763;
    *(uint8_t*)0xb179aff2ec415b10 = t763;

    // 0xb179aff2ec415b1a: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t764;
    *(uint8_t*)0xb179aff2ec415b10 = t764;

    // 0xb179aff2ec415b1c: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t765;
    *(uint8_t*)0xb179aff2ec415b10 = t765;

    // 0xb179aff2ec415b1e: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t766;
    *(uint8_t*)0xb179aff2ec415b10 = t766;

    // 0xb179aff2ec415b20: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t767;
    *(uint8_t*)0xb179aff2ec415b10 = t767;

    // 0xb179aff2ec415b22: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t768;
    *(uint8_t*)0xb179aff2ec415b10 = t768;

    // 0xb179aff2ec415b24: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t769;
    *(uint8_t*)0xb179aff2ec415b10 = t769;

    // 0xb179aff2ec415b26: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t770;
    *(uint8_t*)0xb179aff2ec415b10 = t770;

    // 0xb179aff2ec415b28: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t771;
    *(uint8_t*)0xb179aff2ec415b10 = t771;

    // 0xb179aff2ec415b2a: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t772;
    *(uint8_t*)0xb179aff2ec415b10 = t772;

    // 0xb179aff2ec415b2c: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t773;
    *(uint8_t*)0xb179aff2ec415b10 = t773;

    // 0xb179aff2ec415b2e: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t774;
    *(uint8_t*)0xb179aff2ec415b10 = t774;

    // 0xb179aff2ec415b30: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t775;
    *(uint8_t*)0xb179aff2ec415b10 = t775;

    // 0xb179aff2ec415b32: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t776;
    *(uint8_t*)0xb179aff2ec415b10 = t776;

    // 0xb179aff2ec415b34: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t777;
    *(uint8_t*)0xb179aff2ec415b10 = t777;

    // 0xb179aff2ec415b36: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t778;
    *(uint8_t*)0xb179aff2ec415b10 = t778;

    // 0xb179aff2ec415b38: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t779;
    *(uint8_t*)0xb179aff2ec415b10 = t779;

    // 0xb179aff2ec415b3a: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t780;
    *(uint8_t*)0xb179aff2ec415b10 = t780;

    // 0xb179aff2ec415b3c: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t781;
    *(uint8_t*)0xb179aff2ec415b10 = t781;

    // 0xb179aff2ec415b3e: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t782;
    *(uint8_t*)0xb179aff2ec415b10 = t782;

    // 0xb179aff2ec415b40: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t783;
    *(uint8_t*)0xb179aff2ec415b10 = t783;

    // 0xb179aff2ec415b42: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t784;
    *(uint8_t*)0xb179aff2ec415b10 = t784;

    // 0xb179aff2ec415b44: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t785;
    *(uint8_t*)0xb179aff2ec415b10 = t785;

    // 0xb179aff2ec415b46: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t786;
    *(uint8_t*)0xb179aff2ec415b10 = t786;

    // 0xb179aff2ec415b48: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t787;
    *(uint8_t*)0xb179aff2ec415b10 = t787;

    // 0xb179aff2ec415b4a: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t788;
    *(uint8_t*)0xb179aff2ec415b10 = t788;

    // 0xb179aff2ec415b4c: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t789;
    *(uint8_t*)0xb179aff2ec415b10 = t789;

    // 0xb179aff2ec415b4e: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t790;
    *(uint8_t*)0xb179aff2ec415b10 = t790;

    // 0xb179aff2ec415b50: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t791;
    *(uint8_t*)0xb179aff2ec415b10 = t791;

    // 0xb179aff2ec415b52: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t792;
    *(uint8_t*)0xb179aff2ec415b10 = t792;

    // 0xb179aff2ec415b54: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t793;
    *(uint8_t*)0xb179aff2ec415b10 = t793;

    // 0xb179aff2ec415b56: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t794;
    *(uint8_t*)0xb179aff2ec415b10 = t794;

    // 0xb179aff2ec415b58: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t795;
    *(uint8_t*)0xb179aff2ec415b10 = t795;

    // 0xb179aff2ec415b5a: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t796;
    *(uint8_t*)0xb179aff2ec415b10 = t796;

    // 0xb179aff2ec415b5c: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t797;
    *(uint8_t*)0xb179aff2ec415b10 = t797;

    // 0xb179aff2ec415b5e: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t798;
    *(uint8_t*)0xb179aff2ec415b10 = t798;

    // 0xb179aff2ec415b60: add byte ptr [rax], al
    *(uint8_t*)0xb179aff2ec415b10 = t799;
    *(uint8_t*)0xb179aff2ec415b10 = t799;
```
