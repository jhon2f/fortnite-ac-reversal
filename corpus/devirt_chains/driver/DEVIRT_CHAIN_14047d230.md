# Devirtualized pseudocode — chain driver_14047d230

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d230` |
| seed | `0x55a641b606e823d3` |
| insns_emulated | `3986` |
| expected_insns | `1335` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef3f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1253 |
| raw mem_writes | 6538 |
| stmts after lifting | 2697 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 796 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef3f2
```

## CSE common sub-expressions

```
    t1 = (v3650 - v3652)
    t2 = (v3677 >> 0x25)
    t3 = (v3652 + 0x8)
    t4 = (v3686 & v3694)
    t5 = zext<?>(v3711)
    t6 = (v3712 << 0x25)
    t7 = (v3720 | v3696)
    t8 = (v3763 - v3727)
    t9 = (v5212 ^ v5208)
   t10 = (v5214 * v5208)
   t11 = (v5225 >> 0x3c)
   t12 = (v5234 >> 0x20)
   t13 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
   t14 = (v5243 ^ v5221)
   t15 = (v5268 * v5208)
   t16 = (v5281 ^ v5279)
   t17 = (v5285 * v5279)
   t18 = (v5296 >> 0x3c)
   t19 = (v5305 >> 0x20)
   t20 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t21 = (v5314 ^ v5292)
   t22 = (v5321 * v5279)
   t23 = (v5275 ^ v5328)
   t24 = (v5379 ^ v5372)
   t25 = concat(0x0, ((v5393 == 0) ? 0x1 : 0x0))
   t26 = (v5210 ^ v5408)
   t27 = (v5410 * v5408)
   t28 = (v5421 >> 0x3c)
   t29 = (v5430 >> 0x20)
   t30 = (v5432 >> (zext<64>(extract<7:0>(v5423)) & 0x3f))
   t31 = (v5439 ^ v5417)
   t32 = (v5446 * v5408)
   t33 = (v5453 ^ v5328)
   t34 = (v5464 ^ v5457)
   t35 = concat(0x0, ((v5478 == 0) ? 0x1 : 0x0))
   t36 = (v5495 ^ v5493)
   t37 = (v5497 * v5493)
   t38 = (v5508 >> 0x3c)
   t39 = (v5517 >> 0x20)
   t40 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t41 = (v5526 ^ v5504)
   t42 = (v5533 * v5493)
   t43 = (v5540 ^ v5328)
   t44 = (v5551 ^ v5544)
   t45 = concat(0x0, ((v5565 == 0) ? 0x1 : 0x0))
   t46 = (v5473 | v5388)
   t47 = (v5580 | v5560)
   t48 = concat(0x0, ((v5592 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5598)
   t50 = (v5621 ^ v5619)
   t51 = (v5623 * v5619)
   t52 = (v5634 >> 0x3c)
   t53 = (v5643 >> 0x20)
   t54 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t55 = (v5652 ^ v5630)
   t56 = (v5659 * v5619)
   t57 = (v5666 ^ v5328)
   t58 = (v5696 - v5688)
   t59 = (v5706 + v5698)
   t60 = (v5708 * v5606)
   t61 = (v5722 ^ v5720)
   t62 = (v5724 * v5720)
   t63 = (v5735 >> 0x3c)
   t64 = (v5744 >> 0x20)
   t65 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
   t66 = (v5716 + v5688)
   t67 = (v5753 ^ v5731)
   t68 = (v5768 * v5720)
   t69 = (v5781 ^ v5779)
   t70 = (v5783 * v5779)
   t71 = (v5794 >> 0x3c)
   t72 = (v5803 >> 0x20)
   t73 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
   t74 = (v5812 ^ v5790)
   t75 = (v5819 * v5779)
   t76 = (v5826 ^ v5775)
   t77 = (v5837 ^ v5830)
   t78 = (v5848 ^ v5846)
   t79 = (v5850 * v5846)
   t80 = (v5861 >> 0x3c)
   t81 = (v5870 >> 0x20)
   t82 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
   t83 = (v5879 ^ v5857)
   t84 = (v5886 * v5846)
   t85 = (v5893 ^ v5775)
   t86 = (v5906 ^ v5904)
   t87 = (v5910 * v5904)
   t88 = (v5921 >> 0x3c)
   t89 = (v5930 >> 0x20)
   t90 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
   t91 = (v5946 ^ v5897)
   t92 = (v5948 | v5839)
   t93 = (v5939 ^ v5917)
   t94 = (v5962 * v5904)
   t95 = (v5969 ^ v5775)
   t96 = (v5980 ^ v5973)
   t97 = (v6000 - v5760)
   t98 = (v5982 | v5955)
   t99 = concat(0x0, ((v6039 == 1) ? 0x1 : 0x0))
  t100 = (v6047 ^ v6045)
  t101 = (v6049 * v6045)
  t102 = (v6060 >> 0x3c)
  t103 = (v6069 >> 0x20)
  t104 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
  t105 = zext<?>(v6085)
  t106 = (v6078 ^ v6056)
  t107 = (v6106 * v6045)
  t108 = (v6113 ^ v5775)
  t109 = (v6135 - v5760)
  t110 = (v6137 - v6023)
  t111 = (v6195 + v6145)
  t112 = (v6197 * v6093)
  t113 = (v6023 + v6350)
  t114 = (v6365 + v5760)
  t115 = (v6375 - v6367)
  t116 = (v6557 - v5760)
  t117 = (v6564 - v6023)
  t118 = (v6572 - v6350)
  t119 = (v6596 + v6588)
  t120 = (v6367 + v2792)
  t121 = (v6622 + v6614)
  t122 = (v6700 - v6672)
  t123 = (v6710 + v6672)
  t124 = (v6722 - v6714)
  t125 = (v6732 * v6734)
  t126 = (v6742 | v6744)
  t127 = (v6755 - v6714)
  t128 = (v6757 - v6736)
  t129 = (v6773 * v6753)
  t130 = (v6794 - v6714)
  t131 = (v6818 - v6736)
  t132 = (v6736 + v6801)
  t133 = (v6826 - v6801)
  t134 = (v6714 + v6834)
  t135 = (v6852 - v6834)
  t136 = (v6909 & v6907)
  t137 = (v6911 + v6911)
  t138 = (v6698 + v6907)
  t139 = (v6926 - v6918)
  t140 = (v6928 & v6938)
  t141 = (v6947 >> 0x25)
  t142 = (v6956 >> 0x24)
  t143 = zext<?>(v6965)
  t144 = (v6930 & v6938)
  t145 = concat(0x0, (((~(v6989) & ~(v6993)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6997)
  t147 = zext<?>(v7013)
  t148 = zext<?>(v7022)
  t149 = zext<?>(v7031)
  t150 = (v7032 << 0x25)
  t151 = (v7040 | v6973)
  t152 = (v7054 - v7047)
  t153 = (v7066 | v6734)
  t154 = (v7070 | v6805)
  t155 = (v7084 * v7077)
  t156 = (v7101 - v7047)
  t157 = (v7111 - v7086)
  t158 = (v7056 - v7086)
  t159 = (v7086 + v7047)
  t160 = (v6740 | v7068)
  t161 = (v7191 | v7184)
  t162 = (v7223 | v7064)
  t163 = (v7113 * v7225)
  t164 = (v7232 + v7047)
  t165 = (v7516 - v6698)
  t166 = (v7518 * v7225)
  t167 = (v7526 + v6698)
  t168 = (v7560 + v2980)
  t169 = (v7766 * v7225)
  t170 = (v7788 + v7774)
  t171 = zext<?>(v7913)
  t172 = zext<?>(v7921)
  t173 = zext<?>(v7932)
  t174 = (v7941 - v7900)
  t175 = (v7943 * v7077)
  t176 = (v7900 + v7962)
  t177 = zext<?>(v7996)
  t178 = zext<?>(v8004)
  t179 = (v8030 >> 0x1d)
  t180 = zext<?>(v8041)
  t181 = zext<?>(v8044)
  t182 = concat(0x0, (((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v8086)
  t185 = zext<?>(v8097)
  t186 = zext<?>(v8105)
  t187 = zext<?>(v8114)
  t188 = zext<?>(v8123)
  t189 = (v8115 << 0x1d)
  t190 = (v8005 | v8131)
  t191 = (v8145 >> 0x3a)
  t192 = concat(0x0, (0x1f | extract<7:0>(v8147)))
  t193 = concat(0x1164eb, (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v8180)
  t195 = concat(extract<63:8>(v8181), ((v8194 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, ((((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, (((((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) | (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v8274), (((~(v8214) & ~(v8218)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v8300)
  t200 = zext<?>(v8309)
  t201 = concat(extract<63:8>(v8098), ((v8323 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (0x1f + extract<7:0>(v8147)))
  t203 = concat(0x0, ((0x1f + extract<7:0>(v8147)) + (((((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) | (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))))
  t204 = concat(0x0, ((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) & ((v8323 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, (((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) & ((v8323 == 1) ? 0x1 : 0x0)) | (((~(v8214) & ~(v8218)) == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) & ((v8323 == 1) ? 0x1 : 0x0)) | (((~(v8214) & ~(v8218)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8147))))
  t207 = concat(0x0, (((0x1f + extract<7:0>(v8147)) + (((((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) | (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))) - ((((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) & ((v8323 == 1) ? 0x1 : 0x0)) | (((~(v8214) & ~(v8218)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8147)))))
  t208 = (v8373 & v8138)
  t209 = zext<?>(v8383)
  t210 = (v8384 << 0x3a)
  t211 = (v8375 | v8386)
  t212 = (v8400 - v7962)
  t213 = (v8410 - v7977)
  t214 = (v8568 * v8570)
  t215 = -(v8572)
  t216 = (v8689 - v8646)
  t217 = (v8691 - v8683)
  t218 = (v8709 + v8707)
  t219 = (v8711 * v8737)
  t220 = (v8729 + v8739)
  t221 = (v8762 | v5480)
  t222 = (v8771 | v8764)
  t223 = (v8787 | v8570)
  t224 = (v8808 * v8801)
  t225 = (v8814 + v8810)
  t226 = (v8970 - v8941)
  t227 = (v8972 - v8966)
  t228 = (v8980 * v8737)
  t229 = (v8988 + v8966)
  t230 = (v8992 + v8941)
  t231 = (v9028 - v9021)
  t232 = (v9030 + v9038)
  t233 = (v9048 * v9040)
  t234 = (v9021 + v9050)
  t235 = (v8393 - v9054)
  t236 = (v9062 + v9038)
  t237 = (v9040 - v9050)
  t238 = (v9106 + v9098)
  t239 = (v9139 * v9141)
  t240 = (v9141 - v9147)
  t241 = (v9159 + v9147)
  t242 = (v9143 - v9163)
  t243 = (v9165 * v9173)
  t244 = (v9163 + v9175)
  t245 = (v9175 + v9159)
  t246 = (v9195 - v9187)
  t247 = (v9197 - v9147)
  t248 = (v9205 * v8570)
  t249 = (v9179 + v9213)
  t250 = (v9213 + v9187)
  t251 = (v9149 - v9225)
  t252 = -(v9225)
  t253 = (v9327 * v9173)
  t254 = (v9343 + v9341)
  t255 = (v9345 - v9321)
  t256 = (v9353 - v9335)
  t257 = (v9371 + v9369)
  t258 = (v9335 + v9321)
  t259 = (v9389 + v9381)
  t260 = (v9373 * v9399)
  t261 = (v9391 + v9401)
  t262 = (v9448 * v9339)
  t263 = (v9458 + v9466)
  t264 = (v9489 * v9339)
  t265 = (v9495 + v9491)
  t266 = (v9518 - v9516)
  t267 = (v9528 + v9520)
  t268 = (v9530 * v9339)
  t269 = (v9550 + v9558)
  t270 = (v9617 * v9339)
  t271 = (v9609 - v9625)
  t272 = (v9637 + v9629)
  t273 = (v9629 - v9647)
  t274 = (v9659 + v9651)
  t275 = (v9661 * v9399)
  t276 = (v9651 - v9669)
  t277 = (v9681 + v9673)
  t278 = (v9703 + v9625)
  t279 = (v9711 + v9647)
  t280 = (v9719 + v9669)
  t281 = (v9743 + v9735)
  t282 = (v9745 + v6679)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2805)
  t368 = extract<55:48>(v2805)
  t369 = extract<47:40>(v2805)
  t370 = extract<39:32>(v2805)
  t371 = extract<31:24>(v2805)
  t372 = extract<23:16>(v2805)
  t373 = extract<15:8>(v2805)
  t374 = extract<63:56>(v2818)
  t375 = extract<55:48>(v2818)
  t376 = extract<47:40>(v2818)
  t377 = extract<39:32>(v2818)
  t378 = extract<31:24>(v2818)
  t379 = extract<23:16>(v2818)
  t380 = extract<15:8>(v2818)
  t381 = extract<63:56>(v2967)
  t382 = extract<55:48>(v2967)
  t383 = extract<47:40>(v2967)
  t384 = extract<39:32>(v2967)
  t385 = extract<31:24>(v2967)
  t386 = extract<23:16>(v2967)
  t387 = extract<15:8>(v2967)
  t388 = extract<63:56>(v2980)
  t389 = extract<55:48>(v2980)
  t390 = extract<47:40>(v2980)
  t391 = extract<39:32>(v2980)
  t392 = extract<31:24>(v2980)
  t393 = extract<23:16>(v2980)
  t394 = extract<15:8>(v2980)
  t395 = extract<63:56>(v3006)
  t396 = extract<55:48>(v3006)
  t397 = extract<47:40>(v3006)
  t398 = extract<39:32>(v3006)
  t399 = extract<31:24>(v3006)
  t400 = extract<23:16>(v3006)
  t401 = extract<15:8>(v3006)
  t402 = extract<63:56>(v3032)
  t403 = extract<55:48>(v3032)
  t404 = extract<47:40>(v3032)
  t405 = extract<39:32>(v3032)
  t406 = extract<31:24>(v3032)
  t407 = extract<23:16>(v3032)
  t408 = extract<15:8>(v3032)
  t409 = extract<63:56>(v3045)
  t410 = extract<55:48>(v3045)
  t411 = extract<47:40>(v3045)
  t412 = extract<39:32>(v3045)
  t413 = extract<31:24>(v3045)
  t414 = extract<23:16>(v3045)
  t415 = extract<15:8>(v3045)
  t416 = extract<63:56>(v3071)
  t417 = extract<55:48>(v3071)
  t418 = extract<47:40>(v3071)
  t419 = extract<39:32>(v3071)
  t420 = extract<31:24>(v3071)
  t421 = extract<23:16>(v3071)
  t422 = extract<15:8>(v3071)
  t423 = extract<63:56>(v3084)
  t424 = extract<55:48>(v3084)
  t425 = extract<47:40>(v3084)
  t426 = extract<39:32>(v3084)
  t427 = extract<31:24>(v3084)
  t428 = extract<23:16>(v3084)
  t429 = extract<15:8>(v3084)
  t430 = extract<63:56>(v3097)
  t431 = extract<55:48>(v3097)
  t432 = extract<47:40>(v3097)
  t433 = extract<39:32>(v3097)
  t434 = extract<31:24>(v3097)
  t435 = extract<23:16>(v3097)
  t436 = extract<15:8>(v3097)
  t437 = extract<63:56>(v3662)
  t438 = extract<55:48>(v3662)
  t439 = extract<47:40>(v3662)
  t440 = extract<39:32>(v3662)
  t441 = extract<31:24>(v3662)
  t442 = extract<23:16>(v3662)
  t443 = extract<15:8>(v3662)
  t444 = (v3696 - 0x8)
  t445 = (extract<31:0>(v3679) + zext<?>(v3705))
  t446 = extract<63:56>(v3773)
  t447 = extract<55:48>(v3773)
  t448 = extract<47:40>(v3773)
  t449 = extract<39:32>(v3773)
  t450 = extract<31:24>(v3773)
  t451 = extract<23:16>(v3773)
  t452 = extract<15:8>(v3773)
  t453 = (extract<31:0>(v5596) & 0x1)
  t454 = extract<63:56>(v5599)
  t455 = extract<55:48>(v5599)
  t456 = extract<47:40>(v5599)
  t457 = extract<39:32>(v5599)
  t458 = extract<31:24>(v5598)
  t459 = extract<23:16>(v5598)
  t460 = extract<15:8>(v5598)
  t461 = extract<63:56>(v5670)
  t462 = extract<55:48>(v5670)
  t463 = extract<47:40>(v5670)
  t464 = extract<39:32>(v5670)
  t465 = extract<31:24>(v5670)
  t466 = extract<23:16>(v5670)
  t467 = extract<15:8>(v5670)
  t468 = (extract<31:0>(v6043) & 0x1)
  t469 = extract<63:56>(v6086)
  t470 = extract<55:48>(v6086)
  t471 = extract<47:40>(v6086)
  t472 = extract<39:32>(v6086)
  t473 = extract<31:24>(v6085)
  t474 = extract<23:16>(v6085)
  t475 = extract<15:8>(v6085)
  t476 = extract<63:56>(v6117)
  t477 = extract<55:48>(v6117)
  t478 = extract<47:40>(v6117)
  t479 = extract<39:32>(v6117)
  t480 = extract<31:24>(v6117)
  t481 = extract<23:16>(v6117)
  t482 = extract<15:8>(v6117)
  t483 = extract<63:56>(v6679)
  t484 = extract<55:48>(v6679)
  t485 = extract<47:40>(v6679)
  t486 = extract<39:32>(v6679)
  t487 = extract<31:24>(v6679)
  t488 = extract<23:16>(v6679)
  t489 = extract<15:8>(v6679)
  t490 = extract<63:56>(v6753)
  t491 = extract<55:48>(v6753)
  t492 = extract<47:40>(v6753)
  t493 = extract<39:32>(v6753)
  t494 = extract<31:24>(v6753)
  t495 = extract<23:16>(v6753)
  t496 = extract<15:8>(v6753)
  t497 = extract<63:56>(v6888)
  t498 = extract<55:48>(v6888)
  t499 = extract<47:40>(v6888)
  t500 = extract<39:32>(v6888)
  t501 = extract<31:24>(v6888)
  t502 = extract<23:16>(v6888)
  t503 = extract<15:8>(v6888)
  t504 = (extract<31:0>(v6958) & 0x256e3ac)
  t505 = (v6973 - v6940)
  t506 = (extract<31:0>(v6995) | v6965)
  t507 = (v6940 - v6907)
  t508 = (extract<31:0>(v6949) + zext<?>(v7007))
  t509 = (v7013 - v6997)
  t510 = (v7022 + 0x12b71d6)
  t511 = extract<63:56>(v7077)
  t512 = extract<55:48>(v7077)
  t513 = extract<47:40>(v7077)
  t514 = extract<39:32>(v7077)
  t515 = extract<31:24>(v7077)
  t516 = extract<23:16>(v7077)
  t517 = extract<15:8>(v7077)
  t518 = extract<63:56>(v7165)
  t519 = extract<55:48>(v7165)
  t520 = extract<47:40>(v7165)
  t521 = extract<39:32>(v7165)
  t522 = extract<31:24>(v7165)
  t523 = extract<23:16>(v7165)
  t524 = extract<15:8>(v7165)
  t525 = extract<63:56>(v7205)
  t526 = extract<55:48>(v7205)
  t527 = extract<47:40>(v7205)
  t528 = extract<39:32>(v7205)
  t529 = extract<31:24>(v7205)
  t530 = extract<23:16>(v7205)
  t531 = extract<15:8>(v7205)
  t532 = extract<63:56>(v7236)
  t533 = extract<55:48>(v7236)
  t534 = extract<47:40>(v7236)
  t535 = extract<39:32>(v7236)
  t536 = extract<31:24>(v7236)
  t537 = extract<23:16>(v7236)
  t538 = extract<15:8>(v7236)
  t539 = extract<63:56>(v7530)
  t540 = extract<55:48>(v7530)
  t541 = extract<47:40>(v7530)
  t542 = extract<39:32>(v7530)
  t543 = extract<31:24>(v7530)
  t544 = extract<23:16>(v7530)
  t545 = extract<15:8>(v7530)
  t546 = (0xa332ede6 | extract<31:0>(v7911))
  t547 = (0xa332ede6 + extract<31:0>(v7911))
  t548 = (v7921 - v7913)
  t549 = extract<63:56>(v7943)
  t550 = extract<55:48>(v7943)
  t551 = extract<47:40>(v7943)
  t552 = extract<39:32>(v7943)
  t553 = extract<31:24>(v7943)
  t554 = extract<23:16>(v7943)
  t555 = extract<15:8>(v7943)
  t556 = extract<63:56>(v7962)
  t557 = extract<55:48>(v7962)
  t558 = extract<47:40>(v7962)
  t559 = extract<39:32>(v7962)
  t560 = extract<31:24>(v7962)
  t561 = extract<23:16>(v7962)
  t562 = extract<15:8>(v7962)
  t563 = (v7921 & 0x1fffffff)
  t564 = (v7932 & 0x1fffffff)
  t565 = extract<31:0>((v8014 + v8034))
  t566 = (0xf164eb55 | extract<31:0>(v8034))
  t567 = (0x332ede6 - v7996)
  t568 = (v8004 - v7996)
  t569 = (v8041 + extract<31:0>(v8067))
  t570 = (v8086 & 0x1fffffff)
  t571 = (v8086 - v8044)
  t572 = (v8105 - extract<31:0>(v8084))
  t573 = (0x1fffffff & v8114)
  t574 = (0x1164eb55 - v8097)
  t575 = (extract<31:0>(v8034) + extract<31:0>(v8067))
  t576 = (v8180 & 0x1fffffff)
  t577 = (v8123 - v8097)
  t578 = extract<63:56>(v8222)
  t579 = extract<55:48>(v8222)
  t580 = extract<47:40>(v8222)
  t581 = extract<39:32>(v8222)
  t582 = extract<31:24>(v8222)
  t583 = extract<23:16>(v8222)
  t584 = extract<15:8>(v8222)
  t585 = extract<63:56>(v8235)
  t586 = extract<55:48>(v8235)
  t587 = extract<47:40>(v8235)
  t588 = extract<39:32>(v8235)
  t589 = extract<31:24>(v8235)
  t590 = extract<23:16>(v8235)
  t591 = extract<15:8>(v8235)
  t592 = extract<63:56>(v8248)
  t593 = extract<55:48>(v8248)
  t594 = extract<47:40>(v8248)
  t595 = extract<39:32>(v8248)
  t596 = extract<31:24>(v8248)
  t597 = extract<23:16>(v8248)
  t598 = extract<15:8>(v8248)
  t599 = extract<63:56>(v8261)
  t600 = extract<55:48>(v8261)
  t601 = extract<47:40>(v8261)
  t602 = extract<39:32>(v8261)
  t603 = extract<31:24>(v8261)
  t604 = extract<23:16>(v8261)
  t605 = extract<15:8>(v8261)
  t606 = extract<63:56>(v8274)
  t607 = extract<55:48>(v8274)
  t608 = extract<47:40>(v8274)
  t609 = extract<39:32>(v8274)
  t610 = extract<31:24>(v8274)
  t611 = extract<23:16>(v8274)
  t612 = extract<15:8>(v8274)
  t613 = extract<63:56>(v7796)
  t614 = extract<55:48>(v7796)
  t615 = extract<47:40>(v7796)
  t616 = extract<39:32>(v7796)
  t617 = extract<31:24>(v7796)
  t618 = extract<23:16>(v7796)
  t619 = extract<15:8>(v7796)
  t620 = (v8044 + extract<31:0>(v8084))
  t621 = -(v8300)
  t622 = (v8309 & 0x1fffffff)
  t623 = (((0x1f + extract<7:0>(v8147)) + (((((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) | (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))) - ((((((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0) & ((v8323 == 1) ? 0x1 : 0x0)) | (((~(v8214) & ~(v8218)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8147))))
  t624 = zext<?>(v8382)
  t625 = extract<63:56>(v8448)
  t626 = extract<55:48>(v8448)
  t627 = extract<47:40>(v8448)
  t628 = extract<39:32>(v8448)
  t629 = extract<31:24>(v8448)
  t630 = extract<23:16>(v8448)
  t631 = extract<15:8>(v8448)
  t632 = extract<63:56>(v8616)
  t633 = extract<55:48>(v8616)
  t634 = extract<47:40>(v8616)
  t635 = extract<39:32>(v8616)
  t636 = extract<31:24>(v8616)
  t637 = extract<23:16>(v8616)
  t638 = extract<15:8>(v8616)
  t639 = extract<63:56>(v8743)
  t640 = extract<55:48>(v8743)
  t641 = extract<47:40>(v8743)
  t642 = extract<39:32>(v8743)
  t643 = extract<31:24>(v8743)
  t644 = extract<23:16>(v8743)
  t645 = extract<15:8>(v8743)
  t646 = extract<63:56>(v9000)
  t647 = extract<55:48>(v9000)
  t648 = extract<47:40>(v9000)
  t649 = extract<39:32>(v9000)
  t650 = extract<31:24>(v9000)
  t651 = extract<23:16>(v9000)
  t652 = extract<15:8>(v9000)
  t653 = extract<63:56>(v9120)
  t654 = extract<55:48>(v9120)
  t655 = extract<47:40>(v9120)
  t656 = extract<39:32>(v9120)
  t657 = extract<31:24>(v9120)
  t658 = extract<23:16>(v9120)
  t659 = extract<15:8>(v9120)
  t660 = extract<63:56>(v9273)
  t661 = extract<55:48>(v9273)
  t662 = extract<47:40>(v9273)
  t663 = extract<39:32>(v9273)
  t664 = extract<31:24>(v9273)
  t665 = extract<23:16>(v9273)
  t666 = extract<15:8>(v9273)
  t667 = extract<63:56>(v9405)
  t668 = extract<55:48>(v9405)
  t669 = extract<47:40>(v9405)
  t670 = extract<39:32>(v9405)
  t671 = extract<31:24>(v9405)
  t672 = extract<23:16>(v9405)
  t673 = extract<15:8>(v9405)
  t674 = extract<63:56>(v9470)
  t675 = extract<55:48>(v9470)
  t676 = extract<47:40>(v9470)
  t677 = extract<39:32>(v9470)
  t678 = extract<31:24>(v9470)
  t679 = extract<23:16>(v9470)
  t680 = extract<15:8>(v9470)
  t681 = extract<63:56>(v9497)
  t682 = extract<55:48>(v9497)
  t683 = extract<47:40>(v9497)
  t684 = extract<39:32>(v9497)
  t685 = extract<31:24>(v9497)
  t686 = extract<23:16>(v9497)
  t687 = extract<15:8>(v9497)
  t688 = extract<63:56>(v9562)
  t689 = extract<55:48>(v9562)
  t690 = extract<47:40>(v9562)
  t691 = extract<39:32>(v9562)
  t692 = extract<31:24>(v9562)
  t693 = extract<23:16>(v9562)
  t694 = extract<15:8>(v9562)
  t695 = extract<7:0>(v9819)
  t696 = (0x2 * extract<7:0>(v9819))
  t697 = (0x3 * extract<7:0>(v9819))
  t698 = (0x4 * extract<7:0>(v9819))
  t699 = (0x5 * extract<7:0>(v9819))
  t700 = (0x6 * extract<7:0>(v9819))
  t701 = (0x7 * extract<7:0>(v9819))
  t702 = (0x8 * extract<7:0>(v9819))
  t703 = (0x9 * extract<7:0>(v9819))
  t704 = (0xa * extract<7:0>(v9819))
  t705 = (0xb * extract<7:0>(v9819))
  t706 = (0xc * extract<7:0>(v9819))
  t707 = (0xd * extract<7:0>(v9819))
  t708 = (0xe * extract<7:0>(v9819))
  t709 = (0xf * extract<7:0>(v9819))
  t710 = (0x10 * extract<7:0>(v9819))
  t711 = (0x11 * extract<7:0>(v9819))
  t712 = (0x12 * extract<7:0>(v9819))
  t713 = (0x13 * extract<7:0>(v9819))
  t714 = (0x14 * extract<7:0>(v9819))
  t715 = (0x15 * extract<7:0>(v9819))
  t716 = (0x16 * extract<7:0>(v9819))
  t717 = (0x17 * extract<7:0>(v9819))
  t718 = (0x18 * extract<7:0>(v9819))
  t719 = (0x19 * extract<7:0>(v9819))
  t720 = (0x1a * extract<7:0>(v9819))
  t721 = (0x1b * extract<7:0>(v9819))
  t722 = (0x1c * extract<7:0>(v9819))
  t723 = (0x1d * extract<7:0>(v9819))
  t724 = (0x1e * extract<7:0>(v9819))
  t725 = (0x1f * extract<7:0>(v9819))
  t726 = (0x20 * extract<7:0>(v9819))
  t727 = (0x21 * extract<7:0>(v9819))
  t728 = (0x22 * extract<7:0>(v9819))
  t729 = (0x23 * extract<7:0>(v9819))
  t730 = (0x24 * extract<7:0>(v9819))
  t731 = (0x25 * extract<7:0>(v9819))
  t732 = (0x26 * extract<7:0>(v9819))
  t733 = (0x27 * extract<7:0>(v9819))
  t734 = (0x28 * extract<7:0>(v9819))
  t735 = (0x29 * extract<7:0>(v9819))
  t736 = (0x2a * extract<7:0>(v9819))
  t737 = (0x2b * extract<7:0>(v9819))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416a6747: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140864956: mov rbp, rsp
    rbp = v2770;

    // 0x140864960: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14086496b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140864974: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14086497d: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140864985: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1408649d0: mov rdx, r8
    rdx = v2895;

    // 0x1408649ec: imul rsi, rax
    rsi = v2915;

    // 0x1408649fd: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140864a06: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140864a12: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140864a21: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140864a2d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140864a3c: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140864a4b: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140864a66: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x140864a75: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140864a84: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140864aae: mov rdx, r8
    rdx = v2895;

    // 0x140864ac1: imul rsi, rax
    rsi = v3144;

    // 0x140864ae6: mov rdx, r8
    rdx = v2895;

    // 0x140864af9: imul rsi, rax
    rsi = v3206;

    // 0x140864b1e: mov rdx, r8
    rdx = v2895;

    // 0x140864b31: imul rsi, rax
    rsi = v3268;

    // 0x140864b56: mov rdx, r8
    rdx = v2895;

    // 0x140864b69: imul rsi, rax
    rsi = v3330;

    // 0x140864b8e: mov rdx, r8
    rdx = v2895;

    // 0x140864ba1: imul rsi, rax
    rsi = v3392;

    // 0x140864bc6: mov rdx, r8
    rdx = v2895;

    // 0x140864bd9: imul rsi, rax
    rsi = v3454;

    // 0x140864bfe: mov rdx, r8
    rdx = v2895;

    // 0x140864c3f: imul rsi, rax
    rsi = v3516;

    // 0x140864c5b: mov rcx, r9
    rcx = v3596;

    // 0x140864c5e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2993;

    // 0x140864c68: mov rdx, rcx
    rdx = v3602;

    // 0x140864c7b: imul rsi, rax
    rsi = v3622;

    // 0x140864c85: mov rsi, r9
    rsi = v3596;

    // 0x140864c88: mov rdx, qword ptr [rbp - 8]
    rdx = v2805;

    // 0x140864c8c: sub rsi, rdx
    rsi = t1;

    // 0x140864c8f: imul rsi, rax
    rsi = v3654;

    // 0x140864c97: mov r13, rdx
    r13 = v3652;

    // 0x140864c9a: shr r13, 0x25
    r13 = t2;

    // 0x140864c9e: add rdx, 8
    rdx = t3;

    // 0x140864cac: and rdx, rsi
    rdx = t4;

    // 0x140864cb3: adc r13d, 0
    r13 = t5;

    // 0x140864cb7: shl r13, 0x25
    r13 = t6;

    // 0x140864cbb: or r13, rdx
    r13 = t7;

    // 0x140864ccb: mov rsi, rcx
    rsi = v3602;

    // 0x140864cde: mov rsi, r9
    rsi = v3596;

    // 0x140864ce1: sub rsi, r13
    rsi = t8;

    // 0x140864ce4: imul rsi, rax
    rsi = v3765;

    // 0x140864cec: imul rdx, rax
    rdx = v3755;

    // 0x140864d2e: add r15, rdi
    r15 = v3854;

    // 0x140864d52: imul rdx, rax
    rdx = v3893;

    // 0x140864d84: add r14, rsi
    r14 = v3959;

    // 0x140864da4: imul rsi, rax
    rsi = v4009;

    // 0x140864dde: imul rcx, rdx
    rcx = v4078;

    // 0x140864e14: add rsi, rdx
    rsi = v4144;

    // 0x140864e1b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3019;

    // 0x140864e22: mov rcx, rsi
    rcx = v4175;

    // 0x140864e33: mov rax, rcx
    rax = v4179;

    // 0x140864e39: mov rdi, rax
    rdi = v4190;

    // 0x140864e6f: mov r11, rdx
    r11 = v4241;

    // 0x140864e72: add rax, rdi
    rax = v4195;

    // 0x140864e82: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3534;

    // 0x140864eba: mov rcx, rax
    rcx = v4247;

    // 0x140864ec1: mov r8, rax
    r8 = v4247;

    // 0x140864f01: mov rdx, rax
    rdx = v4247;

    // 0x140864f43: mov r8, qword ptr [rbp - 8]
    r8 = v2805;

    // 0x140864f47: mov r9, qword ptr [rbp - 0x10]
    r9 = v3662;

    // 0x140864f4b: mov r8, qword ptr [r9 + r8]
    r8 = v4265;

    // 0x140864f56: mov r8, qword ptr [rbp - 0x40]
    r8 = v3773;

    // 0x140864f5a: mov r8, qword ptr [r8 + r13]
    r8 = v4265;

    // 0x140864f6c: mov r8, qword ptr [r8 + r15]
    r8 = v4265;

    // 0x140864f81: mov r8, qword ptr [r8 + r14]
    r8 = v4265;

    // 0x140864fb3: mov rax, qword ptr [rbp - 0x88]
    rax = v2993;

    // 0x140864fba: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4211;

    // 0x140864fc1: mov rcx, rdx
    rcx = v4702;

    // 0x140864fde: mov r13, qword ptr [rbp - 0x58]
    r13 = v2833;

    // 0x140864fe8: mov r12, qword ptr [rbp - 0x28]
    r12 = v4038;

    // 0x140864fec: imul rdx, r12
    rdx = v4744;

    // 0x140865010: mov r14, qword ptr [rbp - 0x20]
    r14 = v3809;

    // 0x140865018: add rax, rsi
    rax = v4805;

    // 0x14086502c: mov rsi, r8
    rsi = v4643;

    // 0x140865036: mov rcx, rsi
    rcx = v4849;

    // 0x14086503d: mov r9, rsi
    r9 = v4849;

    // 0x140865051: mov r10, r8
    r10 = v4643;

    // 0x14086505b: mov rcx, r8
    rcx = v4889;

    // 0x140865062: mov rdx, r8
    rdx = v4889;

    // 0x140865084: mov rdi, r10
    rdi = v4880;

    // 0x14086508e: mov rcx, rdi
    rcx = v4951;

    // 0x140865095: mov rax, rdi
    rax = v4951;

    // 0x1408650b3: mov rdi, r10
    rdi = v4880;

    // 0x1408650c4: mov rcx, rdi
    rcx = v5020;

    // 0x1408650cb: mov r8, rdi
    r8 = v5020;

    // 0x140865123: mov r8, r10
    r8 = v4880;

    // 0x14086512d: mov rcx, r8
    rcx = v5140;

    // 0x140865134: mov r9, r8
    r9 = v5140;

    // 0x14086515a: mov r10, rdx
    r10 = v5204;

    // 0x140865167: mov r9, qword ptr [rbp - 0x60]
    r9 = v2980;

    // 0x14086516b: mov rdi, r9
    rdi = v5210;

    // 0x14086516e: xor rdi, rdx
    rdi = t9;

    // 0x140865171: imul rdi, rdx
    rdi = t10;

    // 0x140865175: mov rcx, rdi
    rcx = v5221;

    // 0x140865178: shr rcx, 0x3c
    rcx = t11;

    // 0x14086517c: mov r8, rdi
    r8 = v5221;

    // 0x14086517f: shr r8, 0x20
    r8 = t12;

    // 0x140865183: shr r8, cl
    r8 = t13;

    // 0x14086518d: xor r8, rdi
    r8 = t14;

    // 0x140865190: imul r8, rdx
    r8 = t15;

    // 0x14086519e: mov rdi, r9
    rdi = v5210;

    // 0x1408651a1: mov rbx, r9
    rbx = v5210;

    // 0x1408651a4: xor rdi, rsi
    rdi = t16;

    // 0x1408651a7: imul rdi, rsi
    rdi = t17;

    // 0x1408651ab: mov rcx, rdi
    rcx = v5292;

    // 0x1408651ae: shr rcx, 0x3c
    rcx = t18;

    // 0x1408651b2: mov rdx, rdi
    rdx = v5292;

    // 0x1408651b5: shr rdx, 0x20
    rdx = t19;

    // 0x1408651b9: shr rdx, cl
    rdx = t20;

    // 0x1408651bc: xor rdx, rdi
    rdx = t21;

    // 0x1408651bf: imul rdx, rsi
    rdx = t22;

    // 0x1408651ca: mov r15, qword ptr [rbp - 0x18]
    r15 = v2891;

    // 0x1408651df: sub rdi, rax
    rdi = v5358;

    // 0x1408651e2: imul rdi, rcx
    rdi = v5360;

    // 0x1408651e6: xor r8, rdx
    r8 = t23;

    // 0x1408651f5: xor rsi, r8
    rsi = t24;

    // 0x1408651f8: setne cl
    rcx = t25;

    // 0x14086520c: xor r9, r8
    r9 = t26;

    // 0x14086520f: imul r9, r8
    r9 = t27;

    // 0x140865213: mov rcx, r9
    rcx = v5417;

    // 0x140865216: shr rcx, 0x3c
    rcx = t28;

    // 0x14086521a: mov r10, r9
    r10 = v5417;

    // 0x14086521d: shr r10, 0x20
    r10 = t29;

    // 0x140865221: shr r10, cl
    r10 = t30;

    // 0x140865224: xor r10, r9
    r10 = t31;

    // 0x140865227: imul r10, r8
    r10 = t32;

    // 0x14086522b: xor r10, rdx
    r10 = t33;

    // 0x14086523a: xor r8, r10
    r8 = t34;

    // 0x14086523d: setne cl
    rcx = t35;

    // 0x140865251: mov r10, rbx
    r10 = v5283;

    // 0x140865254: xor r10, r9
    r10 = t36;

    // 0x140865257: imul r10, r9
    r10 = t37;

    // 0x14086525b: mov rcx, r10
    rcx = v5504;

    // 0x14086525e: shr rcx, 0x3c
    rcx = t38;

    // 0x140865262: mov r11, r10
    r11 = v5504;

    // 0x140865265: shr r11, 0x20
    r11 = t39;

    // 0x140865269: shr r11, cl
    r11 = t40;

    // 0x14086526c: xor r11, r10
    r11 = t41;

    // 0x14086526f: imul r11, r9
    r11 = t42;

    // 0x140865273: xor r11, rdx
    r11 = t43;

    // 0x140865283: xor rcx, r11
    rcx = t44;

    // 0x140865286: setne r9b
    r9 = t45;

    // 0x140865291: or r8, rsi
    r8 = t46;

    // 0x140865294: or r8, rcx
    r8 = t47;

    // 0x14086529c: sete cl
    rcx = t48;

    // 0x14086529f: and ecx, r15d
    rcx = t49;

    // 0x1408652a2: mov r10, rcx
    r10 = v5599;

    // 0x1408652b3: mov r8, rbx
    r8 = v5283;

    // 0x1408652b6: xor r8, rsi
    r8 = t50;

    // 0x1408652b9: imul r8, rsi
    r8 = t51;

    // 0x1408652bd: mov rcx, r8
    rcx = v5630;

    // 0x1408652c0: shr rcx, 0x3c
    rcx = t52;

    // 0x1408652c4: mov r9, r8
    r9 = v5630;

    // 0x1408652c7: shr r9, 0x20
    r9 = t53;

    // 0x1408652cb: shr r9, cl
    r9 = t54;

    // 0x1408652ce: xor r9, r8
    r9 = t55;

    // 0x1408652d1: imul r9, rsi
    r9 = t56;

    // 0x1408652d5: xor r9, rdx
    r9 = t57;

    // 0x1408652df: add rdi, rax
    rdi = v5368;

    // 0x1408652e2: mov rax, r9
    rax = v5670;

    // 0x1408652e5: sub rax, rdi
    rax = t58;

    // 0x1408652f2: add r15, rax
    r15 = t59;

    // 0x1408652f5: imul r15, r10
    r15 = t60;

    // 0x140865303: mov rsi, rbx
    rsi = v5283;

    // 0x140865306: xor rsi, rax
    rsi = t61;

    // 0x140865309: imul rsi, rax
    rsi = t62;

    // 0x14086530d: mov rcx, rsi
    rcx = v5731;

    // 0x140865310: shr rcx, 0x3c
    rcx = t63;

    // 0x140865314: mov r8, rsi
    r8 = v5731;

    // 0x140865317: shr r8, 0x20
    r8 = t64;

    // 0x14086531b: shr r8, cl
    r8 = t65;

    // 0x14086531e: add r15, rdi
    r15 = t66;

    // 0x140865321: xor r8, rsi
    r8 = t67;

    // 0x140865324: imul r8, rax
    r8 = t68;

    // 0x140865332: mov rsi, rbx
    rsi = v5283;

    // 0x140865335: xor rsi, rax
    rsi = t69;

    // 0x140865338: imul rsi, rax
    rsi = t70;

    // 0x14086533c: mov rcx, rsi
    rcx = v5790;

    // 0x14086533f: shr rcx, 0x3c
    rcx = t71;

    // 0x140865343: mov rdi, rsi
    rdi = v5790;

    // 0x140865346: shr rdi, 0x20
    rdi = t72;

    // 0x14086534a: shr rdi, cl
    rdi = t73;

    // 0x14086534d: xor rdi, rsi
    rdi = t74;

    // 0x140865350: imul rdi, rax
    rdi = t75;

    // 0x140865354: xor rdi, r8
    rdi = t76;

    // 0x140865361: xor rax, rdi
    rax = t77;

    // 0x14086536e: mov r9, rbx
    r9 = v5283;

    // 0x140865371: xor r9, rdi
    r9 = t78;

    // 0x140865374: imul r9, rdi
    r9 = t79;

    // 0x140865378: mov rcx, r9
    rcx = v5857;

    // 0x14086537b: shr rcx, 0x3c
    rcx = t80;

    // 0x14086537f: mov rsi, r9
    rsi = v5857;

    // 0x140865382: shr rsi, 0x20
    rsi = t81;

    // 0x140865386: shr rsi, cl
    rsi = t82;

    // 0x140865389: xor rsi, r9
    rsi = t83;

    // 0x14086538c: imul rsi, rdi
    rsi = t84;

    // 0x140865390: xor rsi, r8
    rsi = t85;

    // 0x14086539d: mov r9, rbx
    r9 = v5283;

    // 0x1408653a0: mov r11, rbx
    r11 = v5283;

    // 0x1408653a3: xor r9, rdi
    r9 = t86;

    // 0x1408653a6: imul r9, rdi
    r9 = t87;

    // 0x1408653aa: mov rcx, r9
    rcx = v5917;

    // 0x1408653ad: shr rcx, 0x3c
    rcx = t88;

    // 0x1408653b1: mov r10, r9
    r10 = v5917;

    // 0x1408653b4: shr r10, 0x20
    r10 = t89;

    // 0x1408653b8: shr r10, cl
    r10 = t90;

    // 0x1408653c5: xor rcx, rsi
    rcx = t91;

    // 0x1408653c8: or rcx, rax
    rcx = t92;

    // 0x1408653cb: xor r10, r9
    r10 = t93;

    // 0x1408653ce: imul r10, rdi
    r10 = t94;

    // 0x1408653d2: xor r10, r8
    r10 = t95;

    // 0x1408653df: xor rax, r10
    rax = t96;

    // 0x1408653e2: mov rdx, r12
    rdx = v4771;

    // 0x1408653f4: sub rdi, r15
    rdi = t97;

    // 0x1408653fe: imul rdi, rsi
    rdi = v6002;

    // 0x140865404: or rax, rcx
    rax = t98;

    // 0x140865407: sete sil
    rsi = t99;

    // 0x14086540b: mov r9, rsi
    r9 = v6041;

    // 0x140865418: mov rsi, r11
    rsi = v5908;

    // 0x14086541b: xor rsi, rax
    rsi = t100;

    // 0x14086541e: imul rsi, rax
    rsi = t101;

    // 0x140865422: mov rcx, rsi
    rcx = v6056;

    // 0x140865425: shr rcx, 0x3c
    rcx = t102;

    // 0x140865429: mov r10, rsi
    r10 = v6056;

    // 0x14086542c: shr r10, 0x20
    r10 = t103;

    // 0x140865430: shr r10, cl
    r10 = t104;

    // 0x140865433: and r9d, edx
    r9 = t105;

    // 0x140865436: mov rdx, r9
    rdx = v6086;

    // 0x14086543d: xor r10, rsi
    r10 = t106;

    // 0x140865440: imul r10, rax
    r10 = t107;

    // 0x140865444: xor r10, r8
    r10 = t108;

    // 0x14086544e: mov rax, r10
    rax = v6117;

    // 0x140865451: sub rax, r15
    rax = t109;

    // 0x140865454: sub rax, rdi
    rax = t110;

    // 0x140865461: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4628;

    // 0x140865468: mov r10, r12
    r10 = v6155;

    // 0x140865472: mov rcx, r10
    rcx = v6166;

    // 0x140865479: mov r8, r10
    r8 = v6166;

    // 0x14086548d: add r9, rax
    r9 = t111;

    // 0x1408654a1: mov r10, r12
    r10 = v6155;

    // 0x1408654ab: mov rcx, r10
    rcx = v6227;

    // 0x1408654b2: mov rax, r10
    rax = v6227;

    // 0x1408654dd: mov r10, r12
    r10 = v6155;

    // 0x1408654e7: mov rcx, r10
    rcx = v6294;

    // 0x1408654ee: mov r11, r10
    r11 = v6294;

    // 0x14086550f: imul r9, rdx
    r9 = t112;

    // 0x140865516: mov rdx, r14
    rdx = v4813;

    // 0x14086551b: lea r8, [rdi + r9]
    r8 = t113;

    // 0x14086551f: add r8, r15
    r8 = t114;

    // 0x14086552c: sub r10, r8
    r10 = t115;

    // 0x14086554f: mov rbx, r12
    rbx = v6155;

    // 0x140865559: mov rcx, rbx
    rcx = v6422;

    // 0x140865560: mov r14, rbx
    r14 = v6422;

    // 0x14086558b: mov rdx, r11
    rdx = v6493;

    // 0x140865598: mov rbx, r12
    rbx = v6155;

    // 0x1408655a2: mov rcx, rbx
    rcx = v6508;

    // 0x1408655a9: mov r14, rbx
    r14 = v6508;

    // 0x1408655c3: sub r14, r15
    r14 = t116;

    // 0x1408655c6: sub r14, rdi
    r14 = t117;

    // 0x1408655c9: sub r14, r9
    r14 = t118;

    // 0x1408655cc: sub r14, r10
    r14 = v6580;

    // 0x1408655d9: add rax, r14
    rax = t119;

    // 0x1408655dc: add r8, qword ptr [rbp - 0xc8]
    r8 = t120;

    // 0x1408655e3: add r8, r10
    r8 = v6606;

    // 0x1408655f0: add rcx, r8
    rcx = t121;

    // 0x1408655f3: mov rdi, rcx
    rdi = v6624;

    // 0x1408655fa: mov r14, rdx
    r14 = v6539;

    // 0x140865604: mov rsi, r13
    rsi = v4754;

    // 0x14086560f: mov rdx, r12
    rdx = v6155;

    // 0x140865615: add rdi, rax
    rdi = v6632;

    // 0x14086561c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3097;

    // 0x140865623: mov rax, r11
    rax = v6698;

    // 0x140865626: sub rax, rdx
    rax = t122;

    // 0x140865629: imul rax, qword ptr [rbp - 0x10]
    rax = v6702;

    // 0x14086562e: add rax, rdx
    rax = t123;

    // 0x140865631: mov r9, qword ptr [rbp - 8]
    r9 = v2805;

    // 0x140865635: sub r9, rax
    r9 = t124;

    // 0x140865638: mov rdx, r9
    rdx = v6724;

    // 0x14086563b: mov r15, qword ptr [rbp - 0x18]
    r15 = v5599;

    // 0x14086563f: imul rdx, r15
    rdx = t125;

    // 0x140865643: mov r13, qword ptr [rbp - 0x28]
    r13 = v6086;

    // 0x140865647: mov rcx, r13
    rcx = v6740;

    // 0x14086564a: mov r10, qword ptr [rbp - 0x30]
    r10 = v6010;

    // 0x14086564e: or rcx, r10
    rcx = t126;

    // 0x140865651: mov rbx, rcx
    rbx = v6746;

    // 0x140865654: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3045;

    // 0x140865658: sub rcx, rax
    rcx = t127;

    // 0x14086565b: sub rcx, rdx
    rcx = t128;

    // 0x14086565e: mov rdi, rcx
    rdi = v6765;

    // 0x140865669: mov rsi, r12
    rsi = v6155;

    // 0x14086566f: imul rdi, rbx
    rdi = t129;

    // 0x140865673: mov r12, rbx
    r12 = v6753;

    // 0x14086567d: sub rsi, rax
    rsi = t130;

    // 0x140865680: sub rsi, rdx
    rsi = t131;

    // 0x140865683: lea rcx, [rdx + rdi]
    rcx = t132;

    // 0x140865687: sub rsi, rdi
    rsi = t133;

    // 0x14086568a: add rax, rcx
    rax = t134;

    // 0x14086568d: mov rdx, r9
    rdx = v6724;

    // 0x140865690: sub rdx, rcx
    rdx = t135;

    // 0x140865693: mov r8, qword ptr [rbp - 0x98]
    r8 = v6385;

    // 0x14086569e: add rax, rsi
    rax = v6844;

    // 0x1408656a1: sub rdx, rsi
    rdx = v6854;

    // 0x1408656a8: add rdx, rax
    rdx = v6868;

    // 0x1408656b9: mov rax, r11
    rax = v6698;

    // 0x1408656bc: and rax, rdx
    rax = t136;

    // 0x1408656bf: add rax, rax
    rax = t137;

    // 0x1408656c2: lea rcx, [r11 + rdx]
    rcx = t138;

    // 0x1408656c6: mov rsi, rcx
    rsi = v6926;

    // 0x1408656c9: sub rcx, rax
    rcx = t139;

    // 0x1408656d6: and rsi, r9
    rsi = t140;

    // 0x1408656d9: mov rax, r11
    rax = v6698;

    // 0x1408656dc: shr rax, 0x25
    rax = t141;

    // 0x1408656e0: mov rdi, r11
    rdi = v6698;

    // 0x1408656e3: shr rdi, 0x24
    rdi = t142;

    // 0x1408656e7: and edi, 0x256e3ac
    rdi = t143;

    // 0x1408656ed: and rcx, r9
    rcx = t144;

    // 0x1408656f5: seta bl
    rbx = t145;

    // 0x1408656f8: or ebx, edi
    rbx = t146;

    // 0x1408656fd: adc eax, 0
    rax = t147;

    // 0x140865700: sub eax, ebx
    rax = t148;

    // 0x140865702: add eax, 0x12b71d6
    rax = t149;

    // 0x140865707: shl rax, 0x25
    rax = t150;

    // 0x14086570b: or rax, rcx
    rax = t151;

    // 0x14086570e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2818;

    // 0x140865712: sub rsi, rax
    rsi = t152;

    // 0x140865715: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5340;

    // 0x140865719: mov r14, rbx
    r14 = v7064;

    // 0x14086571c: mov r9, r15
    r9 = v6734;

    // 0x14086571f: or r14, r15
    r14 = t153;

    // 0x140865722: or r14, r12
    r14 = t154;

    // 0x140865725: mov rcx, rsi
    rcx = v7056;

    // 0x140865728: imul rcx, r14
    rcx = t155;

    // 0x140865733: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2967;

    // 0x140865737: sub rdi, rax
    rdi = t156;

    // 0x14086573a: mov rdx, rdi
    rdx = v7103;

    // 0x14086573d: mov r15, rdi
    r15 = v7103;

    // 0x140865740: sub rdx, rcx
    rdx = t157;

    // 0x140865743: sub rsi, rcx
    rsi = t158;

    // 0x140865746: add rcx, rax
    rcx = t159;

    // 0x14086574d: add rcx, rdx
    rcx = v7131;

    // 0x140865750: sub rsi, rdx
    rsi = v7123;

    // 0x140865753: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6539;

    // 0x14086575e: add rsi, rcx
    rsi = v7143;

    // 0x140865765: or r8, r10
    r8 = v6744;

    // 0x140865768: or r13, r9
    r13 = t160;

    // 0x14086576b: or r13, r8
    r13 = t161;

    // 0x14086576e: or r13, rdx
    r13 = v7198;

    // 0x140865775: mov r9, r13
    r9 = v7205;

    // 0x140865778: or r9, rbx
    r9 = t162;

    // 0x14086577b: imul r15, r9
    r15 = t163;

    // 0x14086577f: add r15, rax
    r15 = t164;

    // 0x140865790: mov r12, qword ptr [rbp - 0x38]
    r12 = v4613;

    // 0x140865794: mov rsi, r12
    rsi = v7257;

    // 0x14086579e: mov rcx, rsi
    rcx = v7268;

    // 0x1408657a5: mov rax, rsi
    rax = v7268;

    // 0x1408657b9: mov r8, r12
    r8 = v7257;

    // 0x1408657c3: mov rcx, r8
    rcx = v7308;

    // 0x1408657ca: mov r10, r8
    r10 = v7308;

    // 0x1408657fc: mov rdi, r12
    rdi = v7257;

    // 0x140865806: mov rcx, rdi
    rcx = v7386;

    // 0x14086580d: mov r8, rdi
    r8 = v7386;

    // 0x140865838: mov r8, r12
    r8 = v7257;

    // 0x140865842: mov rcx, r8
    rcx = v7453;

    // 0x140865849: mov r10, r8
    r10 = v7453;

    // 0x14086586d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2923;

    // 0x140865871: sub rcx, r11
    rcx = t165;

    // 0x140865874: imul rcx, r9
    rcx = t166;

    // 0x140865878: add rcx, r11
    rcx = t167;

    // 0x1408658a0: mov rsi, r12
    rsi = v7257;

    // 0x1408658a7: mov r13, r12
    r13 = v7257;

    // 0x1408658ad: mov rdi, r13
    rdi = v7588;

    // 0x1408658e5: mov r8, qword ptr [rbp - 0x48]
    r8 = v4156;

    // 0x1408658e9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4819;

    // 0x1408658fc: mov rdi, r12
    rdi = v7257;

    // 0x140865922: add rax, qword ptr [rbp - 0x60]
    rax = t168;

    // 0x140865926: sub rax, rdx
    rax = v7758;

    // 0x140865929: imul rax, r9
    rax = t169;

    // 0x14086592d: add rdx, rcx
    rdx = v7551;

    // 0x14086593d: add r15, rax
    r15 = t170;

    // 0x140865940: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4628;

    // 0x140865947: mov rax, r8
    rax = v7804;

    // 0x14086596b: mov rax, r8
    rax = v7804;

    // 0x140865981: mov r10, r8
    r10 = v7804;

    // 0x140865987: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3084;

    // 0x14086598e: or eax, ecx
    rax = t171;

    // 0x140865990: add r8d, ecx
    r8 = t172;

    // 0x140865993: mov esi, r8d
    rsi = t172;

    // 0x140865996: sub r8d, eax
    r8 = t173;

    // 0x140865999: mov rax, qword ptr [rbp - 0x80]
    rax = v3006;

    // 0x14086599d: sub rax, r9
    rax = t174;

    // 0x1408659a4: imul rax, r14
    rax = t175;

    // 0x1408659ac: add r9, rax
    r9 = t176;

    // 0x1408659b9: and esi, edx
    rsi = t177;

    // 0x1408659bb: and r8d, edx
    r8 = t178;

    // 0x1408659be: mov r11, r10
    r11 = v7907;

    // 0x1408659cb: mov r12, rcx
    r12 = v7911;

    // 0x1408659ce: mov rbx, rcx
    rbx = v7911;

    // 0x1408659d1: shr r12, 0x1d
    r12 = t179;

    // 0x1408659d5: lea edi, [r11 + r12]
    rdi = t180;

    // 0x1408659d9: or r11d, r12d
    r11 = t181;

    // 0x1408659e0: seta cl
    rcx = t182;

    // 0x1408659e8: seta al
    rax = t183;

    // 0x1408659eb: add edi, ecx
    rdi = t184;

    // 0x1408659ed: mov esi, edi
    rsi = t184;

    // 0x1408659ef: and esi, edx
    rsi = t185;

    // 0x1408659f1: sub edi, r11d
    rdi = t186;

    // 0x1408659f4: sub edi, eax
    rdi = t187;

    // 0x1408659f6: and edx, edi
    rdx = t188;

    // 0x1408659f8: shl rdi, 0x1d
    rdi = t189;

    // 0x1408659fc: or r8, rdi
    r8 = t190;

    // 0x1408659ff: mov rdi, rbx
    rdi = v8032;

    // 0x140865a02: shr rdi, 0x3a
    rdi = t191;

    // 0x140865a0d: or bl, dil
    rbx = t192;

    // 0x140865a13: seta r14b
    r14 = t193;

    // 0x140865a17: add r12d, ecx
    r12 = t194;

    // 0x140865a21: sete r12b
    r12 = t195;

    // 0x140865a25: and cl, r12b
    rcx = t196;

    // 0x140865a28: or cl, r14b
    rcx = t197;

    // 0x140865a2d: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x140865a34: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6679;

    // 0x140865a3c: mov rdx, qword ptr [rbp - 8]
    rdx = v6888;

    // 0x140865a45: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7165;

    // 0x140865a4e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7530;

    // 0x140865a57: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7236;

    // 0x140865a68: seta dl
    rdx = t198;

    // 0x140865a6b: add r11d, eax
    r11 = t199;

    // 0x140865a6e: neg r11d
    r11 = t200;

    // 0x140865a78: sete sil
    rsi = t201;

    // 0x140865a7c: add r10b, dil
    r10 = t202;

    // 0x140865a7f: add r10b, cl
    r10 = t203;

    // 0x140865a82: and al, sil
    rax = t204;

    // 0x140865a85: or al, dl
    rax = t205;

    // 0x140865a87: add al, bl
    rax = t206;

    // 0x140865a89: sub r10b, al
    r10 = t207;

    // 0x140865a96: and r11, r8
    r11 = t208;

    // 0x140865a99: movzx eax, r10b
    rax = t209;

    // 0x140865a9d: shl rax, 0x3a
    rax = t210;

    // 0x140865aa1: or r11, rax
    r11 = t211;

    // 0x140865aa4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7943;

    // 0x140865aa8: sub rcx, qword ptr [rbp - 0x48]
    rcx = t212;

    // 0x140865aac: mov rax, r11
    rax = v8393;

    // 0x140865aaf: sub rax, r9
    rax = t213;

    // 0x140865ab2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6385;

    // 0x140865abd: add r9, rax
    r9 = v7977;

    // 0x140865ac0: sub rcx, rax
    rcx = v8402;

    // 0x140865ac3: mov r14, qword ptr [rbp - 0x90]
    r14 = v6539;

    // 0x140865ace: add rcx, r9
    rcx = v8426;

    // 0x140865ae3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3019;

    // 0x140865afc: mov r10, qword ptr [rbp - 0x38]
    r10 = v4613;

    // 0x140865b03: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5250;

    // 0x140865b07: mov r9, qword ptr [rbp - 0x10]
    r9 = v5340;

    // 0x140865b0b: or rsi, r9
    rsi = v8493;

    // 0x140865b0e: imul rsi, rcx
    rsi = v8483;

    // 0x140865b15: add rax, r13
    rax = v8506;

    // 0x140865b1d: sub r13, rax
    r13 = v8506;

    // 0x140865b20: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4702;

    // 0x140865b27: add rcx, r13
    rcx = v8534;

    // 0x140865b2a: add rdx, r13
    rdx = v8526;

    // 0x140865b30: add rsi, rax
    rsi = v8522;

    // 0x140865b33: mov rax, rcx
    rax = v8536;

    // 0x140865b36: mov r15, qword ptr [rbp - 0xd8]
    r15 = v6753;

    // 0x140865b3d: imul rax, r15
    rax = t214;

    // 0x140865b41: sub rdx, rax
    rdx = t215;

    // 0x140865b44: add rsi, rax
    rsi = v8572;

    // 0x140865b47: mov rax, r14
    rax = v8442;

    // 0x140865b4a: or rax, rbx
    rax = v8420;

    // 0x140865b55: add rsi, rdx
    rsi = v8584;

    // 0x140865b6a: mov r8, qword ptr [rbp - 0x58]
    r8 = v2833;

    // 0x140865b85: mov rsi, rax
    rsi = v8656;

    // 0x140865b98: imul rdi, r9
    rdi = v8675;

    // 0x140865b9c: mov r13, r9
    r13 = v8493;

    // 0x140865b9f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3032;

    // 0x140865ba6: sub rsi, rdx
    rsi = t216;

    // 0x140865ba9: sub rsi, rdi
    rsi = t217;

    // 0x140865bac: mov r9, rsi
    r9 = v8699;

    // 0x140865bb9: add rsi, r9
    rsi = t218;

    // 0x140865bcc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7205;

    // 0x140865bd0: imul rsi, rcx
    rsi = t219;

    // 0x140865bd4: add rdx, rsi
    rdx = t220;

    // 0x140865bdf: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5395;

    // 0x140865be6: or rdx, qword ptr [rbp - 0xf8]
    rdx = t221;

    // 0x140865bed: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5567;

    // 0x140865bf4: or rsi, rdx
    rsi = t222;

    // 0x140865bf7: or rsi, qword ptr [rbp - 0x150]
    rsi = v8773;

    // 0x140865bfe: or rsi, rbx
    rsi = v8780;

    // 0x140865c01: or rsi, r15
    rsi = t223;

    // 0x140865c04: or rsi, r14
    rsi = v8794;

    // 0x140865c11: imul rdx, rsi
    rdx = t224;

    // 0x140865c1f: add rsi, rdx
    rsi = t225;

    // 0x140865c3c: mov r10, qword ptr [rbp - 0x128]
    r10 = v4598;

    // 0x140865c43: mov rsi, r10
    rsi = v8841;

    // 0x140865c4c: mov rdi, rdx
    rdi = v8852;

    // 0x140865c52: mov rsi, r10
    rsi = v8841;

    // 0x140865c91: imul rdx, r13
    rdx = v8958;

    // 0x140865c95: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3071;

    // 0x140865c9c: sub rsi, r10
    rsi = t226;

    // 0x140865c9f: sub rsi, rdx
    rsi = t227;

    // 0x140865ca2: imul rsi, rcx
    rsi = t228;

    // 0x140865ca6: add rsi, rdx
    rsi = t229;

    // 0x140865ca9: add rsi, r10
    rsi = t230;

    // 0x140865cc1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3084;

    // 0x140865cc8: sub rsi, rax
    rsi = t231;

    // 0x140865cd5: add rsi, rdx
    rsi = t232;

    // 0x140865cd8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7077;

    // 0x140865cdf: imul rdi, rsi
    rdi = t233;

    // 0x140865ce3: add rax, rdi
    rax = t234;

    // 0x140865ce6: sub r11, rax
    r11 = t235;

    // 0x140865ce9: add r11, rdx
    r11 = t236;

    // 0x140865cec: sub rsi, rdi
    rsi = t237;

    // 0x140865cf3: sub rsi, r11
    rsi = v9078;

    // 0x140865cf6: add r11, rax
    r11 = v9054;

    // 0x140865d03: add rax, r11
    rax = t238;

    // 0x140865d0a: add rax, rsi
    rax = v9108;

    // 0x140865d1f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3097;

    // 0x140865d26: imul rsi, rax
    rsi = t239;

    // 0x140865d2a: mov r9, qword ptr [rbp - 0x120]
    r9 = v4880;

    // 0x140865d31: sub rax, r9
    rax = t240;

    // 0x140865d34: mov rdi, rax
    rdi = v9149;

    // 0x140865d37: imul rdi, r13
    rdi = v9157;

    // 0x140865d3b: lea rdx, [rdi + r9]
    rdx = t241;

    // 0x140865d3f: sub rsi, rdx
    rsi = t242;

    // 0x140865d42: mov r10, qword ptr [rbp - 0x18]
    r10 = v5599;

    // 0x140865d46: imul rsi, r10
    rsi = t243;

    // 0x140865d4a: add rdx, rsi
    rdx = t244;

    // 0x140865d4d: add rsi, rdi
    rsi = t245;

    // 0x140865d50: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2980;

    // 0x140865d54: sub rdi, rsi
    rdi = t246;

    // 0x140865d57: sub rdi, r9
    rdi = t247;

    // 0x140865d5a: imul rdi, r15
    rdi = t248;

    // 0x140865d5e: add rdx, rdi
    rdx = t249;

    // 0x140865d61: add rdi, rsi
    rdi = t250;

    // 0x140865d64: sub rax, rdi
    rax = t251;

    // 0x140865d67: neg rdi
    rdi = t252;

    // 0x140865d6e: add rdx, rdi
    rdx = v9217;

    // 0x140865d71: sub rax, rdi
    rax = v9233;

    // 0x140865d78: add rax, rdx
    rax = v9253;

    // 0x140865d9a: mov r11, qword ptr [rbp - 0x88]
    r11 = v2993;

    // 0x140865da7: imul rdx, r13
    rdx = v9313;

    // 0x140865db8: imul rax, r10
    rax = t253;

    // 0x140865dbc: mov r15, r10
    r15 = v9173;

    // 0x140865dbf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x140865dc6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6117;

    // 0x140865dcd: add rsi, rdi
    rsi = t254;

    // 0x140865dd0: sub rsi, rdx
    rsi = t255;

    // 0x140865dd3: sub rsi, rax
    rsi = t256;

    // 0x140865dd6: mov r9, rsi
    r9 = v9361;

    // 0x140865de3: add rsi, r9
    rsi = t257;

    // 0x140865de6: add rax, rdx
    rax = t258;

    // 0x140865df3: add rdx, rax
    rdx = t259;

    // 0x140865df6: mov r10, qword ptr [rbp - 0x28]
    r10 = v6086;

    // 0x140865dfa: imul rsi, r10
    rsi = t260;

    // 0x140865dfe: add rdx, rsi
    rdx = t261;

    // 0x140865e19: imul rdx, r13
    rdx = v9434;

    // 0x140865e37: imul rax, r15
    rax = t262;

    // 0x140865e3b: add rsi, rax
    rsi = t263;

    // 0x140865e50: imul rax, r15
    rax = t264;

    // 0x140865e5e: add rdx, rax
    rdx = t265;

    // 0x140865e69: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5085;

    // 0x140865e70: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5670;

    // 0x140865e77: sub rsi, rdx
    rsi = t266;

    // 0x140865e84: add rax, rsi
    rax = t267;

    // 0x140865e8a: mov rsi, rdx
    rsi = v9538;

    // 0x140865e9a: imul rax, r15
    rax = t268;

    // 0x140865e9e: add rdx, rax
    rdx = t269;

    // 0x140865eb3: mov rax, qword ptr [rbp - 0x40]
    rax = v5250;

    // 0x140865ec5: add rdx, rsi
    rdx = v9589;

    // 0x140865ec8: imul rdx, r13
    rdx = v9591;

    // 0x140865ee0: imul rdi, r15
    rdi = t270;

    // 0x140865ee4: sub rsi, rdi
    rsi = t271;

    // 0x140865ef1: add r8, rsi
    r8 = t272;

    // 0x140865ef4: imul r8, qword ptr [rbp - 0x30]
    r8 = v9639;

    // 0x140865ef9: sub rsi, r8
    rsi = t273;

    // 0x140865f06: add r9, rsi
    r9 = t274;

    // 0x140865f09: imul r9, r10
    r9 = t275;

    // 0x140865f0d: sub rsi, r9
    rsi = t276;

    // 0x140865f1a: add r10, rsi
    r10 = t277;

    // 0x140865f22: add rax, r11
    rax = v9303;

    // 0x140865f28: add rax, rdi
    rax = t278;

    // 0x140865f2b: add rax, r8
    rax = t279;

    // 0x140865f2e: add rax, r9
    rax = t280;

    // 0x140865f31: add rax, r10
    rax = v9727;

    // 0x140865f3e: add rcx, rax
    rcx = t281;

    // 0x140865f41: add rcx, qword ptr [rbp - 0x20]
    rcx = t282;

    // 0x140865f4c: pop rbp
    rbp = v2057;

    // 0x14049229c: mov rsp, r12
    rsp = v8220;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8235;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8248;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8261;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8274;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7796;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8448;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8616;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8743;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8824;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9000;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9120;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9273;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404922ac: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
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
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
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

    // 0x14047d247: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416a6758: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416a6769: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140864955: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140864964: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb9;
    *(uint8_t*)0x7fff001fed6e = 0x54;
    *(uint8_t*)0x7fff001fed6d = 0xbf;
    *(uint8_t*)0x7fff001fed6c = 0xa6;
    *(uint8_t*)0x7fff001fed6b = 0xc9;
    *(uint8_t*)0x7fff001fed6a = 0x71;
    *(uint8_t*)0x7fff001fed69 = 0xce;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140864970: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t367;
    *(uint8_t*)0x7fff001fee2e = t368;
    *(uint8_t*)0x7fff001fee2d = t369;
    *(uint8_t*)0x7fff001fee2c = t370;
    *(uint8_t*)0x7fff001fee2b = t371;
    *(uint8_t*)0x7fff001fee2a = t372;
    *(uint8_t*)0x7fff001fee29 = t373;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x140864979: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t374;
    *(uint8_t*)0x7fff001fedc6 = t375;
    *(uint8_t*)0x7fff001fedc5 = t376;
    *(uint8_t*)0x7fff001fedc4 = t377;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1408649a6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f75d4afe4d14e0b;

    // 0x1408649ad: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2861;

    // 0x1408649c0: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x4f75d4afe4d14e0c;

    // 0x1408649e8: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2923;

    // 0x1408649f3: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x140864a02: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v2967;

    // 0x140864a0e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v2980;

    // 0x140864a1a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2993;

    // 0x140864a29: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t395;
    *(uint8_t*)0x7fff001fedb6 = t396;
    *(uint8_t*)0x7fff001fedb5 = t397;
    *(uint8_t*)0x7fff001fedb4 = t398;
    *(uint8_t*)0x7fff001fedb3 = t399;
    *(uint8_t*)0x7fff001fedb2 = t400;
    *(uint8_t*)0x7fff001fedb1 = t401;
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x140864a35: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x140864a44: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t402;
    *(uint8_t*)0x7fff001fecfe = t403;
    *(uint8_t*)0x7fff001fecfd = t404;
    *(uint8_t*)0x7fff001fecfc = t405;
    *(uint8_t*)0x7fff001fecfb = t406;
    *(uint8_t*)0x7fff001fecfa = t407;
    *(uint8_t*)0x7fff001fecf9 = t408;
    *(uint64_t*)0x7fff001fecf8 = v3032;

    // 0x140864a53: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t409;
    *(uint8_t*)0x7fff001fede6 = t410;
    *(uint8_t*)0x7fff001fede5 = t411;
    *(uint8_t*)0x7fff001fede4 = t412;
    *(uint8_t*)0x7fff001fede3 = t413;
    *(uint8_t*)0x7fff001fede2 = t414;
    *(uint8_t*)0x7fff001fede1 = t415;
    *(uint64_t*)0x7fff001fede0 = v3045;

    // 0x140864a5f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3058;

    // 0x140864a6e: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x140864a7d: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t423;
    *(uint8_t*)0x7fff001fed76 = t424;
    *(uint8_t*)0x7fff001fed75 = t425;
    *(uint8_t*)0x7fff001fed74 = t426;
    *(uint8_t*)0x7fff001fed73 = t427;
    *(uint8_t*)0x7fff001fed72 = t428;
    *(uint8_t*)0x7fff001fed71 = t429;
    *(uint64_t*)0x7fff001fed70 = v3084;

    // 0x140864a8c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t430;
    *(uint8_t*)0x7fff001fed8e = t431;
    *(uint8_t*)0x7fff001fed8d = t432;
    *(uint8_t*)0x7fff001fed8c = t433;
    *(uint8_t*)0x7fff001fed8b = t434;
    *(uint8_t*)0x7fff001fed8a = t435;
    *(uint8_t*)0x7fff001fed89 = t436;
    *(uint64_t*)0x7fff001fed88 = v3097;

    // 0x140864a9d: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fecdf = t409;
    *(uint8_t*)0x7fff001fecde = t410;
    *(uint8_t*)0x7fff001fecdd = t411;
    *(uint8_t*)0x7fff001fecdc = t412;
    *(uint8_t*)0x7fff001fecdb = t413;
    *(uint8_t*)0x7fff001fecda = t414;
    *(uint8_t*)0x7fff001fecd9 = t415;
    *(uint64_t*)0x7fff001fecd8 = v3045;

    // 0x140864ad5: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fecdf = t381;
    *(uint8_t*)0x7fff001fecde = t382;
    *(uint8_t*)0x7fff001fecdd = t383;
    *(uint8_t*)0x7fff001fecdc = t384;
    *(uint8_t*)0x7fff001fecdb = t385;
    *(uint8_t*)0x7fff001fecda = t386;
    *(uint8_t*)0x7fff001fecd9 = t387;
    *(uint64_t*)0x7fff001fecd8 = v2967;

    // 0x140864b0d: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fecdf = t402;
    *(uint8_t*)0x7fff001fecde = t403;
    *(uint8_t*)0x7fff001fecdd = t404;
    *(uint8_t*)0x7fff001fecdc = t405;
    *(uint8_t*)0x7fff001fecdb = t406;
    *(uint8_t*)0x7fff001fecda = t407;
    *(uint8_t*)0x7fff001fecd9 = t408;
    *(uint64_t*)0x7fff001fecd8 = v3032;

    // 0x140864b45: mov qword ptr [rdx + rcx], r14
    *(uint64_t*)0x7fff001fecd8 = v2923;

    // 0x140864b7d: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = t388;
    *(uint8_t*)0x7fff001fecde = t389;
    *(uint8_t*)0x7fff001fecdd = t390;
    *(uint8_t*)0x7fff001fecdc = t391;
    *(uint8_t*)0x7fff001fecdb = t392;
    *(uint8_t*)0x7fff001fecda = t393;
    *(uint8_t*)0x7fff001fecd9 = t394;
    *(uint64_t*)0x7fff001fecd8 = v2980;

    // 0x140864bb5: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fecdf = t423;
    *(uint8_t*)0x7fff001fecde = t424;
    *(uint8_t*)0x7fff001fecdd = t425;
    *(uint8_t*)0x7fff001fecdc = t426;
    *(uint8_t*)0x7fff001fecdb = t427;
    *(uint8_t*)0x7fff001fecda = t428;
    *(uint8_t*)0x7fff001fecd9 = t429;
    *(uint64_t*)0x7fff001fecd8 = v3084;

    // 0x140864bed: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fecdf = t416;
    *(uint8_t*)0x7fff001fecde = t417;
    *(uint8_t*)0x7fff001fecdd = t418;
    *(uint8_t*)0x7fff001fecdc = t419;
    *(uint8_t*)0x7fff001fecdb = t420;
    *(uint8_t*)0x7fff001fecda = t421;
    *(uint8_t*)0x7fff001fecd9 = t422;
    *(uint64_t*)0x7fff001fecd8 = v3071;

    // 0x140864c21: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3534;

    // 0x140864c43: mov qword ptr [rsi + rdi], rdx
    *(uint64_t*)0x7fff001fecd8 = v3564;

    // 0x140864c93: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v3662;

    // 0x140864caf: cmp rdx, 8
    *(bytes<0>*)<sym> = t444;

    // 0x140864cb3: adc r13d, 0
    *(bytes<0>*)<sym> = t445;

    // 0x140864ce8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t446;
    *(uint8_t*)0x7fff001fedf6 = t447;
    *(uint8_t*)0x7fff001fedf5 = t448;
    *(uint8_t*)0x7fff001fedf4 = t449;
    *(uint8_t*)0x7fff001fedf3 = t450;
    *(uint8_t*)0x7fff001fedf2 = t451;
    *(uint8_t*)0x7fff001fedf1 = t452;
    *(uint64_t*)0x7fff001fedf0 = v3773;

    // 0x140864cfd: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xd51073ee747537c0;

    // 0x140864d4e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140864d7c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3809;

    // 0x140864db4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10e0ed0761ad81d0;

    // 0x140864dba: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4038;

    // 0x140864def: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x9f;
    *(uint8_t*)0x7fff001fedde = 0x9;
    *(uint8_t*)0x7fff001feddd = 0xac;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x5;
    *(uint8_t*)0x7fff001fedda = 0x59;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x140864e17: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4156;

    // 0x140864e51: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4211;

    // 0x140864e86: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fecdf = 0x7e;
    *(uint8_t*)0x7fff001fecde = 0x2c;
    *(uint8_t*)0x7fff001fecdd = 0x9d;
    *(uint8_t*)0x7fff001fecdc = 0x6a;
    *(uint8_t*)0x7fff001fecdb = 0xa3;
    *(uint8_t*)0x7fff001fecda = 0x32;
    *(uint8_t*)0x7fff001fecd9 = 0xed;
    *(uint64_t*)0x7fff001fecd8 = v4265;

    // 0x140864e9c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140864ed1: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140864eda: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140864f1a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140864f2c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140864f40: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140864f4f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x7e;
    *(uint8_t*)0x7fff001fed0e = 0x2c;
    *(uint8_t*)0x7fff001fed0d = 0x9d;
    *(uint8_t*)0x7fff001fed0c = 0x6a;
    *(uint8_t*)0x7fff001fed0b = 0xa3;
    *(uint8_t*)0x7fff001fed0a = 0x32;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v4598;

    // 0x140864f5e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x7e;
    *(uint8_t*)0x7fff001fedfe = 0x2c;
    *(uint8_t*)0x7fff001fedfd = 0x9d;
    *(uint8_t*)0x7fff001fedfc = 0x6a;
    *(uint8_t*)0x7fff001fedfb = 0xa3;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0xed;
    *(uint64_t*)0x7fff001fedf8 = v4613;

    // 0x140864f70: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x7e;
    *(uint8_t*)0x7fff001fed96 = 0x2c;
    *(uint8_t*)0x7fff001fed95 = 0x9d;
    *(uint8_t*)0x7fff001fed94 = 0x6a;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x32;
    *(uint8_t*)0x7fff001fed91 = 0xed;
    *(uint64_t*)0x7fff001fed90 = v4628;

    // 0x140864fac: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x45;
    *(uint8_t*)0x7fff001fed26 = 0x8b;
    *(uint8_t*)0x7fff001fed25 = 0x65;
    *(uint8_t*)0x7fff001fed24 = 0xc3;
    *(uint8_t*)0x7fff001fed23 = 0x4;
    *(uint8_t*)0x7fff001fed22 = 0x6e;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v4702;

    // 0x14086501b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0x8b;
    *(uint8_t*)0x7fff001fed55 = 0x65;
    *(uint8_t*)0x7fff001fed54 = 0xc3;
    *(uint8_t*)0x7fff001fed53 = 0x4;
    *(uint8_t*)0x7fff001fed52 = 0x6e;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v4819;

    // 0x1408650b6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x7e;
    *(uint8_t*)0x7fff001fed16 = 0x2c;
    *(uint8_t*)0x7fff001fed15 = 0x9d;
    *(uint8_t*)0x7fff001fed14 = 0x6a;
    *(uint8_t*)0x7fff001fed13 = 0xa3;
    *(uint8_t*)0x7fff001fed12 = 0x32;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v4880;

    // 0x1408650fc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xbe;
    *(uint8_t*)0x7fff001fed06 = 0xc;
    *(uint8_t*)0x7fff001fed05 = 0xf2;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x76;
    *(uint8_t*)0x7fff001fed02 = 0x7f;
    *(uint8_t*)0x7fff001fed01 = 0xb0;
    *(uint64_t*)0x7fff001fed00 = v5085;

    // 0x140865154: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7a401eed4ae3138e;

    // 0x140865189: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5250;

    // 0x1408651d1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5340;

    // 0x1408651fb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5395;

    // 0x140865240: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5480;

    // 0x14086528a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5567;

    // 0x14086529f: and ecx, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x1408652a5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v5599;

    // 0x1408652d8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t461;
    *(uint8_t*)0x7fff001fed2e = t462;
    *(uint8_t*)0x7fff001fed2d = t463;
    *(uint8_t*)0x7fff001fed2c = t464;
    *(uint8_t*)0x7fff001fed2b = t465;
    *(uint8_t*)0x7fff001fed2a = t466;
    *(uint8_t*)0x7fff001fed29 = t467;
    *(uint64_t*)0x7fff001fed28 = v5670;

    // 0x1408653fa: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6010;

    // 0x140865433: and r9d, edx
    *(bytes<0>*)<sym> = t468;

    // 0x140865439: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t469;
    *(uint8_t*)0x7fff001fee0e = t470;
    *(uint8_t*)0x7fff001fee0d = t471;
    *(uint8_t*)0x7fff001fee0c = t472;
    *(uint8_t*)0x7fff001fee0b = t473;
    *(uint8_t*)0x7fff001fee0a = t474;
    *(uint8_t*)0x7fff001fee09 = t475;
    *(uint64_t*)0x7fff001fee08 = v6086;

    // 0x140865447: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
    *(uint64_t*)0x7fff001fed48 = v6117;

    // 0x140865533: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6385;

    // 0x140865584: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2557e3717fe95cde;

    // 0x1408655fd: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6539;

    // 0x140865618: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t483;
    *(uint8_t*)0x7fff001fee16 = t484;
    *(uint8_t*)0x7fff001fee15 = t485;
    *(uint8_t*)0x7fff001fee14 = t486;
    *(uint8_t*)0x7fff001fee13 = t487;
    *(uint8_t*)0x7fff001fee12 = t488;
    *(uint8_t*)0x7fff001fee11 = t489;
    *(uint64_t*)0x7fff001fee10 = v6679;

    // 0x140865676: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t490;
    *(uint8_t*)0x7fff001fed5e = t491;
    *(uint8_t*)0x7fff001fed5d = t492;
    *(uint8_t*)0x7fff001fed5c = t493;
    *(uint8_t*)0x7fff001fed5b = t494;
    *(uint8_t*)0x7fff001fed5a = t495;
    *(uint8_t*)0x7fff001fed59 = t496;
    *(uint64_t*)0x7fff001fed58 = v6753;

    // 0x1408656ab: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t497;
    *(uint8_t*)0x7fff001fee2e = t498;
    *(uint8_t*)0x7fff001fee2d = t499;
    *(uint8_t*)0x7fff001fee2c = t500;
    *(uint8_t*)0x7fff001fee2b = t501;
    *(uint8_t*)0x7fff001fee2a = t502;
    *(uint8_t*)0x7fff001fee29 = t503;
    *(uint64_t*)0x7fff001fee28 = v6888;

    // 0x1408656e7: and edi, 0x256e3ac
    *(bytes<0>*)<sym> = t504;

    // 0x1408656f2: cmp rcx, rsi
    *(bytes<0>*)<sym> = t505;

    // 0x1408656f8: or ebx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x1408656fa: cmp rsi, rdx
    *(bytes<0>*)<sym> = t507;

    // 0x1408656fd: adc eax, 0
    *(bytes<0>*)<sym> = t508;

    // 0x140865700: sub eax, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x140865702: add eax, 0x12b71d6
    *(bytes<0>*)<sym> = t510;

    // 0x14086572c: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v7077;

    // 0x140865761: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t518;
    *(uint8_t*)0x7fff001fedc6 = t519;
    *(uint8_t*)0x7fff001fedc5 = t520;
    *(uint8_t*)0x7fff001fedc4 = t521;
    *(uint8_t*)0x7fff001fedc3 = t522;
    *(uint8_t*)0x7fff001fedc2 = t523;
    *(uint8_t*)0x7fff001fedc1 = t524;
    *(uint64_t*)0x7fff001fedc0 = v7165;

    // 0x140865771: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v7205;

    // 0x140865782: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t532;
    *(uint8_t*)0x7fff001fedce = t533;
    *(uint8_t*)0x7fff001fedcd = t534;
    *(uint8_t*)0x7fff001fedcc = t535;
    *(uint8_t*)0x7fff001fedcb = t536;
    *(uint8_t*)0x7fff001fedca = t537;
    *(uint8_t*)0x7fff001fedc9 = t538;
    *(uint64_t*)0x7fff001fedc8 = v7236;

    // 0x14086587b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v7530;

    // 0x1408658c9: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x155ccd1219;

    // 0x1408658d5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x155ccd121a;

    // 0x1408658f0: mov qword ptr [rdi + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v7662;

    // 0x140865961: cmp rsi, r10
    *(bytes<0>*)<sym> = 0xffffffeaa332ede6;

    // 0x140865971: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14086598e: or eax, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x140865990: add r8d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x140865996: sub r8d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x1408659a0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t549;
    *(uint8_t*)0x7fff001fedb6 = t550;
    *(uint8_t*)0x7fff001fedb5 = t551;
    *(uint8_t*)0x7fff001fedb4 = t552;
    *(uint8_t*)0x7fff001fedb3 = t553;
    *(uint8_t*)0x7fff001fedb2 = t554;
    *(uint8_t*)0x7fff001fedb1 = t555;
    *(uint64_t*)0x7fff001fedb0 = v7943;

    // 0x1408659a8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v7962;

    // 0x1408659b9: and esi, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1408659bb: and r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1408659d5: lea edi, [r11 + r12]
    *(bytes<0>*)<sym> = t565;

    // 0x1408659d9: or r11d, r12d
    *(bytes<0>*)<sym> = t566;

    // 0x1408659de: cmp eax, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1408659e5: cmp r8d, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1408659eb: add edi, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x1408659ef: and esi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1408659f1: sub edi, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x1408659f4: sub edi, eax
    *(bytes<0>*)<sym> = t572;

    // 0x1408659f6: and edx, edi
    *(bytes<0>*)<sym> = t573;

    // 0x140865a10: cmp r14d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x140865a17: add r12d, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x140865a1a: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t576;

    // 0x140865a2b: cmp edx, esi
    *(bytes<0>*)<sym> = t577;

    // 0x140865a38: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v8222;

    // 0x140865a40: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v8235;

    // 0x140865a49: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t592;
    *(uint8_t*)0x7fff001fee76 = t593;
    *(uint8_t*)0x7fff001fee75 = t594;
    *(uint8_t*)0x7fff001fee74 = t595;
    *(uint8_t*)0x7fff001fee73 = t596;
    *(uint8_t*)0x7fff001fee72 = t597;
    *(uint8_t*)0x7fff001fee71 = t598;
    *(uint64_t*)0x7fff001fee70 = v8248;

    // 0x140865a52: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t599;
    *(uint8_t*)0x7fff001fee8e = t600;
    *(uint8_t*)0x7fff001fee8d = t601;
    *(uint8_t*)0x7fff001fee8c = t602;
    *(uint8_t*)0x7fff001fee8b = t603;
    *(uint8_t*)0x7fff001fee8a = t604;
    *(uint8_t*)0x7fff001fee89 = t605;
    *(uint64_t*)0x7fff001fee88 = v8261;

    // 0x140865a5b: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t606;
    *(uint8_t*)0x7fff001fee96 = t607;
    *(uint8_t*)0x7fff001fee95 = t608;
    *(uint8_t*)0x7fff001fee94 = t609;
    *(uint8_t*)0x7fff001fee93 = t610;
    *(uint8_t*)0x7fff001fee92 = t611;
    *(uint8_t*)0x7fff001fee91 = t612;
    *(uint64_t*)0x7fff001fee90 = v8274;

    // 0x140865a60: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t613;
    *(uint8_t*)0x7fff001feece = t614;
    *(uint8_t*)0x7fff001feecd = t615;
    *(uint8_t*)0x7fff001feecc = t616;
    *(uint8_t*)0x7fff001feecb = t617;
    *(uint8_t*)0x7fff001feeca = t618;
    *(uint8_t*)0x7fff001feec9 = t619;
    *(uint64_t*)0x7fff001feec8 = v7796;

    // 0x140865a6b: add r11d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x140865a6e: neg r11d
    *(bytes<0>*)<sym> = t621;

    // 0x140865a71: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t622;

    // 0x140865a99: movzx eax, r10b
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x140865ad1: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t625;
    *(uint8_t*)0x7fff001fef2e = t626;
    *(uint8_t*)0x7fff001fef2d = t627;
    *(uint8_t*)0x7fff001fef2c = t628;
    *(uint8_t*)0x7fff001fef2b = t629;
    *(uint8_t*)0x7fff001fef2a = t630;
    *(uint8_t*)0x7fff001fef29 = t631;
    *(uint64_t*)0x7fff001fef28 = v8448;

    // 0x140865b4d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8594;

    // 0x140865b58: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t632;
    *(uint8_t*)0x7fff001fef36 = t633;
    *(uint8_t*)0x7fff001fef35 = t634;
    *(uint8_t*)0x7fff001fef34 = t635;
    *(uint8_t*)0x7fff001fef33 = t636;
    *(uint8_t*)0x7fff001fef32 = t637;
    *(uint8_t*)0x7fff001fef31 = t638;
    *(uint64_t*)0x7fff001fef30 = v8616;

    // 0x140865bd7: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t639;
    *(uint8_t*)0x7fff001fef3e = t640;
    *(uint8_t*)0x7fff001fef3d = t641;
    *(uint8_t*)0x7fff001fef3c = t642;
    *(uint8_t*)0x7fff001fef3b = t643;
    *(uint8_t*)0x7fff001fef3a = t644;
    *(uint8_t*)0x7fff001fef39 = t645;
    *(uint64_t*)0x7fff001fef38 = v8743;

    // 0x140865c2a: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8824;

    // 0x140865c69: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140865c73: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140865cac: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v9000;

    // 0x140865d0d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v9120;

    // 0x140865d7b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v9273;

    // 0x140865e01: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v9405;

    // 0x140865e3e: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v9470;

    // 0x140865e61: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t681;
    *(uint8_t*)0x7fff001fefee = t682;
    *(uint8_t*)0x7fff001fefed = t683;
    *(uint8_t*)0x7fff001fefec = t684;
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint64_t*)0x7fff001fefe8 = v9497;

    // 0x140865ea1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t688;
    *(uint8_t*)0x7fff001feff6 = t689;
    *(uint8_t*)0x7fff001feff5 = t690;
    *(uint8_t*)0x7fff001feff4 = t691;
    *(uint8_t*)0x7fff001feff3 = t692;
    *(uint8_t*)0x7fff001feff2 = t693;
    *(uint8_t*)0x7fff001feff1 = t694;
    *(uint64_t*)0x7fff001feff0 = v9562;

    // 0x14049229f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1404922a4;

    // 0x1404922ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1404922b0;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t695;
    *(uint8_t*)0x458b65c3046edfb6 = t695;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t696;
    *(uint8_t*)0x458b65c3046edfb6 = t696;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t697;
    *(uint8_t*)0x458b65c3046edfb6 = t697;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t698;
    *(uint8_t*)0x458b65c3046edfb6 = t698;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t699;
    *(uint8_t*)0x458b65c3046edfb6 = t699;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t700;
    *(uint8_t*)0x458b65c3046edfb6 = t700;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t701;
    *(uint8_t*)0x458b65c3046edfb6 = t701;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t702;
    *(uint8_t*)0x458b65c3046edfb6 = t702;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t703;
    *(uint8_t*)0x458b65c3046edfb6 = t703;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t704;
    *(uint8_t*)0x458b65c3046edfb6 = t704;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t705;
    *(uint8_t*)0x458b65c3046edfb6 = t705;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t706;
    *(uint8_t*)0x458b65c3046edfb6 = t706;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t707;
    *(uint8_t*)0x458b65c3046edfb6 = t707;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t708;
    *(uint8_t*)0x458b65c3046edfb6 = t708;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t709;
    *(uint8_t*)0x458b65c3046edfb6 = t709;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t710;
    *(uint8_t*)0x458b65c3046edfb6 = t710;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t711;
    *(uint8_t*)0x458b65c3046edfb6 = t711;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t712;
    *(uint8_t*)0x458b65c3046edfb6 = t712;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t713;
    *(uint8_t*)0x458b65c3046edfb6 = t713;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t714;
    *(uint8_t*)0x458b65c3046edfb6 = t714;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t715;
    *(uint8_t*)0x458b65c3046edfb6 = t715;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t716;
    *(uint8_t*)0x458b65c3046edfb6 = t716;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t717;
    *(uint8_t*)0x458b65c3046edfb6 = t717;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t718;
    *(uint8_t*)0x458b65c3046edfb6 = t718;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t719;
    *(uint8_t*)0x458b65c3046edfb6 = t719;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t720;
    *(uint8_t*)0x458b65c3046edfb6 = t720;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t721;
    *(uint8_t*)0x458b65c3046edfb6 = t721;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t722;
    *(uint8_t*)0x458b65c3046edfb6 = t722;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t723;
    *(uint8_t*)0x458b65c3046edfb6 = t723;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t724;
    *(uint8_t*)0x458b65c3046edfb6 = t724;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t725;
    *(uint8_t*)0x458b65c3046edfb6 = t725;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t726;
    *(uint8_t*)0x458b65c3046edfb6 = t726;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t727;
    *(uint8_t*)0x458b65c3046edfb6 = t727;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t728;
    *(uint8_t*)0x458b65c3046edfb6 = t728;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t729;
    *(uint8_t*)0x458b65c3046edfb6 = t729;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t730;
    *(uint8_t*)0x458b65c3046edfb6 = t730;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t731;
    *(uint8_t*)0x458b65c3046edfb6 = t731;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t732;
    *(uint8_t*)0x458b65c3046edfb6 = t732;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t733;
    *(uint8_t*)0x458b65c3046edfb6 = t733;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t734;
    *(uint8_t*)0x458b65c3046edfb6 = t734;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t735;
    *(uint8_t*)0x458b65c3046edfb6 = t735;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t736;
    *(uint8_t*)0x458b65c3046edfb6 = t736;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t737;
    *(uint8_t*)0x458b65c3046edfb6 = t737;
```
