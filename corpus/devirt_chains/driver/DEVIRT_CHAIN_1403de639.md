# Devirtualized pseudocode — chain driver_1403de639

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de639` |
| seed | `0xa50198063613ee63` |
| insns_emulated | `4000` |
| expected_insns | `1981` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038d673` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3602 |
| raw mem_writes | 3125 |
| stmts after lifting | 6727 |
| constant-only writes before fold | 4273 |
| constant-only writes after fold  | 4273 |
| byte-stores coalesced | 303 |
| stmts killed by DCE | 3100 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x128
   rcx = 0x130
   rdx = 0x7fff001fef68
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee40
   rip = 0x14038d666
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3023)
    t2 = zext<?>(v3028)
    t3 = zext<?>(v3033)
    t4 = zext<?>(v3048)
    t5 = (v3026 >> 0x18)
    t6 = zext<?>(v3063)
    t7 = zext<?>(v3066)
    t8 = zext<?>(v3093)
    t9 = zext<?>(v3107)
   t10 = (v3108 << 0x18)
   t11 = (v3049 | v3118)
   t12 = zext<?>(v3132)
   t13 = (v3140 >> 0x30)
   t14 = concat(extract<63:16>(v3153), (extract<15:0>(v3153) + zext<?>(v3173)))
   t15 = zext<?>(v3398)
   t16 = (v3399 << 0x30)
   t17 = (v3125 & v2992)
   t18 = (v3408 | v3401)
   t19 = (v3526 - v3001)
   t20 = (v3776 - v3457)
   t21 = (v3793 + v3528)
   t22 = zext<?>(v3822)
   t23 = zext<?>(v3827)
   t24 = concat(0x0, ((v3844 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3852)
   t26 = (v3855 << 0x18)
   t27 = (v3828 | v3857)
   t28 = concat(0x0, ((v3883 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3887)
   t30 = zext<?>(v3901)
   t31 = (v3902 << 0x30)
   t32 = (v3864 & v3917)
   t33 = (v3919 | v3910)
   t34 = (v4037 - v3895)
   t35 = (v4289 - v3968)
   t36 = (v4326 + v4039)
   t37 = zext<?>(v4761)
   t38 = zext<?>(v4766)
   t39 = zext<?>(v4784)
   t40 = (v4785 << 0x18)
   t41 = (v4767 | v4795)
   t42 = zext<?>(v4809)
   t43 = zext<?>(v4825)
   t44 = concat(extract<63:16>(v4826), (extract<15:0>(v3899) + zext<?>(v4819)))
   t45 = zext<?>(v4837)
   t46 = (v4838 << 0x30)
   t47 = (v4802 & v4847)
   t48 = (v4849 | v4840)
   t49 = (v4971 - v4856)
   t50 = (v4856 - v4438)
   t51 = (v4981 - v4755)
   t52 = (v5200 + v4989)
   t53 = (v6389 - v6391)
   t54 = (v6544 - v6391)
   t55 = (v6563 - v6423)
   t56 = (v6579 + v6571)
   t57 = (v7990 ^ v7986)
   t58 = (v7992 * v7986)
   t59 = (v8003 >> 0x3c)
   t60 = (v8012 >> 0x20)
   t61 = (v8014 >> (zext<64>(extract<7:0>(v8005)) & 0x3f))
   t62 = (v8021 ^ v7999)
   t63 = (v8038 * v7986)
   t64 = (v8051 ^ v8049)
   t65 = (v8055 * v8049)
   t66 = (v8066 >> 0x3c)
   t67 = (v8075 >> 0x20)
   t68 = (v8077 >> (zext<64>(extract<7:0>(v8068)) & 0x3f))
   t69 = (v8084 ^ v8062)
   t70 = (v8091 * v8049)
   t71 = (v8045 ^ v8098)
   t72 = (v8113 ^ v8106)
   t73 = concat(0x0, ((v8127 == 1) ? 0x1 : 0x0))
   t74 = (v8144 ^ v8142)
   t75 = (v8146 * v8142)
   t76 = (v8157 >> 0x3c)
   t77 = (v8166 >> 0x20)
   t78 = (v8168 >> (zext<64>(extract<7:0>(v8159)) & 0x3f))
   t79 = (v8175 ^ v8153)
   t80 = (v8182 * v8142)
   t81 = (v8189 ^ v8098)
   t82 = (v8200 ^ v8193)
   t83 = concat(0x0, ((v8214 == 1) ? 0x1 : 0x0))
   t84 = (v8231 ^ v8229)
   t85 = (v8233 * v8229)
   t86 = (v8244 >> 0x3c)
   t87 = (v8253 >> 0x20)
   t88 = (v8255 >> (zext<64>(extract<7:0>(v8246)) & 0x3f))
   t89 = (v8262 ^ v8240)
   t90 = (v8269 * v8229)
   t91 = (v8276 ^ v8098)
   t92 = (v8287 ^ v8280)
   t93 = concat(0x0, ((v8301 == 1) ? 0x1 : 0x0))
   t94 = (v8307 ^ v8305)
   t95 = (v8309 * v8305)
   t96 = (v8320 >> 0x3c)
   t97 = (v8329 >> 0x20)
   t98 = (v8331 >> (zext<64>(extract<7:0>(v8322)) & 0x3f))
   t99 = (v8338 ^ v8316)
  t100 = (v8345 * v8305)
  t101 = (v8352 ^ v8098)
  t102 = (v8374 - v7970)
  t103 = (v8392 + v8384)
  t104 = zext<?>(v8402)
  t105 = zext<?>(v8772)
  t106 = zext<?>(v8775)
  t107 = (v8776 + v8776)
  t108 = (v8791 + v8770)
  t109 = (v8793 - v8783)
  t110 = (v8803 & v8813)
  t111 = (v8805 & v8813)
  t112 = (v8829 >> 0x22)
  t113 = (v8801 >> 0x21)
  t114 = zext<?>(v8845)
  t115 = (v8853 >> 0x3)
  t116 = concat(0x0, (((~(v8871) & ~(v8875)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v8879)
  t118 = zext<?>(v8895)
  t119 = zext<?>(v8904)
  t120 = zext<?>(v8913)
  t121 = (v8914 << 0x22)
  t122 = (v8922 | v8822)
  t123 = zext<?>(v8940)
  t124 = (v8938 - v8929)
  t125 = zext<?>(v8985)
  t126 = zext<?>(v9003)
  t127 = (v9004 << 0x18)
  t128 = (v8986 | v9014)
  t129 = zext<?>(v9028)
  t130 = concat(extract<63:16>(v9071), (extract<15:0>(v9071) + zext<?>(v9038)))
  t131 = zext<?>(v9093)
  t132 = (v9094 << 0x30)
  t133 = (v9021 & v9103)
  t134 = (v9105 | v9096)
  t135 = (v9112 - v8929)
  t136 = (v9119 - v8979)
  t137 = (v8971 - v8979)
  t138 = (v8979 + v8929)
  t139 = (v8296 | v8209)
  t140 = (v9313 | v8122)
  t141 = concat(0x0, ((v9345 == 0) ? 0x1 : 0x0))
  t142 = concat(0x0, (((v9345 == 0) ? 0x1 : 0x0) | 0x1))
  t143 = zext<?>(v9386)
  t144 = zext<?>(v9389)
  t145 = zext<?>(v9399)
  t146 = (v9559 - v9561)
  t147 = (v9571 + v9561)
  t148 = (v9607 - v9561)
  t149 = (v9617 + v9561)
  t150 = (v9642 >> 0x18)
  t151 = zext<?>(v9653)
  t152 = zext<?>(v9656)
  t153 = zext<?>(v9664)
  t154 = zext<?>(v9672)
  t155 = zext<?>(v9677)
  t156 = zext<?>(v9685)
  t157 = zext<?>(v9704)
  t158 = zext<?>(v9709)
  t159 = zext<?>(v9724)
  t160 = zext<?>(v9744)
  t161 = zext<?>(v9755)
  t162 = (v9764 << 0x18)
  t163 = zext<?>(v9786)
  t164 = zext<?>(v9789)
  t165 = (v9790 | v9779)
  t166 = (v9804 - v8929)
  t167 = (v8929 + v9816)
  t168 = zext<?>(v9828)
  t169 = zext<?>(v9833)
  t170 = zext<?>(v9852)
  t171 = zext<?>(v9860)
  t172 = zext<?>(v9870)
  t173 = (v9885 >> 0x30)
  t174 = zext<?>(v9902)
  t175 = concat(extract<63:16>(v9903), (extract<15:0>(v9887) + zext<?>(v9896)))
  t176 = (v9913 >> 0x18)
  t177 = zext<?>(v9922)
  t178 = zext<?>(v9930)
  t179 = zext<?>(v9938)
  t180 = zext<?>(v9946)
  t181 = (v9991 + v9989)
  t182 = zext<?>(v9995)
  t183 = zext<?>(v10015)
  t184 = zext<?>(v10024)
  t185 = concat(extract<63:16>(v10016), (extract<15:0>(v10015) - (extract<15:0>(v10024) + zext<?>(v10034))))
  t186 = zext<?>(v10060)
  t187 = (v10061 << 0x30)
  t188 = (v9797 & v10081)
  t189 = (v10083 - v9820)
  t190 = (v10090 + v10074)
  t191 = (v9806 - v9816)
  t192 = (v10328 * v10314)
  t193 = (v10334 - v10312)
  t194 = (v10314 * v10318)
  t195 = (v10352 + v10312)
  t196 = (v10581 - v10583)
  t197 = (v10660 * v10662)
  t198 = (v10664 + v10636)
  t199 = (v10777 & 0xffffffffffffff00)
  t200 = (v10779 - v10751)
  t201 = (v10786 + v10794)
  t202 = (v10796 + v10804)
  t203 = (v10775 - v11308)
  t204 = (v11346 + v11354)
  t205 = (v11747 - v11749)
  t206 = (v11759 + v11749)
  t207 = zext<?>(v12165)
  t208 = zext<?>(v12168)
  t209 = zext<?>(v12176)
  t210 = zext<?>(v12185)
  t211 = zext<?>(v12194)
  t212 = zext<?>(v12203)
  t213 = zext<?>(v12212)
  t214 = zext<?>(v12217)
  t215 = zext<?>(v12225)
  t216 = zext<?>(v12247)
  t217 = zext<?>(v12256)
  t218 = concat(0x0, (((~(v12274) & ~(v12278)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v12301)
  t220 = zext<?>(v12311)
  t221 = zext<?>(v12314)
  t222 = zext<?>(v12324)
  t223 = zext<?>(v12335)
  t224 = zext<?>(v12343)
  t225 = zext<?>(v12352)
  t226 = zext<?>(v12361)
  t227 = (v12353 << 0x18)
  t228 = (v12226 | v12369)
  t229 = concat(0x0, (((~(v12392) & ~(v12396)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v12400)
  t231 = zext<?>(v12409)
  t232 = concat(0x0, ((v12430 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v12434)
  t234 = zext<?>(v12442)
  t235 = zext<?>(v12454)
  t236 = zext<?>(v12464)
  t237 = zext<?>(v12467)
  t238 = zext<?>(v12475)
  t239 = concat(extract<63:16>(v12659), (v10059 + zext<?>(v12486)))
  t240 = zext<?>(v12669)
  t241 = (v12376 & v12678)
  t242 = zext<?>(v12687)
  t243 = (v12688 << 0x30)
  t244 = (v12680 - v12155)
  t245 = (v12703 + v12696)
  t246 = (v12898 - v12890)
  t247 = (v12908 + v12900)
  t248 = (v14705 & v14701)
  t249 = (0x1f + v14703)
  t250 = (v14725 & v14701)
  t251 = (v14734 >> 0x23)
  t252 = zext<?>(v14751)
  t253 = zext<?>(v14754)
  t254 = (v14755 << 0x23)
  t255 = (v14727 - v14672)
  t256 = (v14770 + v14763)
  t257 = (0x1e + v14703)
  t258 = (v14802 & v14701)
  t259 = zext<?>(v14819)
  t260 = zext<?>(v14822)
  t261 = (v14823 << 0x23)
  t262 = (v14804 - v14790)
  t263 = (v14838 + v14831)
  t264 = (0x1d + v14703)
  t265 = (v15239 & v15241)
  t266 = zext<?>(v15258)
  t267 = zext<?>(v15261)
  t268 = (v15262 << 0x23)
  t269 = (v15270 | v15243)
  t270 = (v15577 - v15353)
  t271 = (v15353 - v14856)
  t272 = (v15611 + v15587)
  t273 = (0x1128 + v14703)
  t274 = (v15805 & v15807)
  t275 = zext<?>(v15824)
  t276 = (v15825 << 0x23)
  t277 = (v15833 | v15809)
  t278 = (v16148 - v15840)
  t279 = (v15840 - v15798)
  t280 = (v16178 + v16174)
  t281 = (v17408 ^ v17404)
  t282 = (v17410 * v17404)
  t283 = (v17421 >> 0x3c)
  t284 = (v17430 >> 0x20)
  t285 = (v17432 >> (zext<64>(extract<7:0>(v17423)) & 0x3f))
  t286 = (v17448 ^ v17446)
  t287 = (v17450 * v17446)
  t288 = (v17461 >> 0x3c)
  t289 = (v17470 >> 0x20)
  t290 = (v17472 >> (zext<64>(extract<7:0>(v17463)) & 0x3f))
  t291 = (v17439 ^ v17417)
  t292 = (v17486 * v17404)
  t293 = (v17479 ^ v17457)
  t294 = (v17497 * v17446)
  t295 = (v17504 ^ v17493)
  t296 = (v17515 + v17508)
  t297 = (v17527 ^ v17525)
  t298 = (v17529 * v17525)
  t299 = (v17540 >> 0x3c)
  t300 = (v17549 >> 0x20)
  t301 = (v17551 >> (zext<64>(extract<7:0>(v17542)) & 0x3f))
  t302 = (v17558 ^ v17536)
  t303 = (v17565 * v17525)
  t304 = (v17572 ^ v17493)
  t305 = (v17583 ^ v17576)
  t306 = (v17594 ^ v17592)
  t307 = (v17596 * v17592)
  t308 = (v17607 >> 0x3c)
  t309 = (v17616 >> 0x20)
  t310 = (v17618 >> (zext<64>(extract<7:0>(v17609)) & 0x3f))
  t311 = (v17625 ^ v17603)
  t312 = (v17632 * v17592)
  t313 = (v17639 ^ v17493)
  t314 = (v17650 ^ v17643)
  t315 = (v17652 | v17585)
  t316 = concat(0x0, ((v17675 == 1) ? 0x1 : 0x0))
  t317 = (v17681 ^ v17679)
  t318 = (v17683 * v17679)
  t319 = (v17694 >> 0x3c)
  t320 = (v17703 >> 0x20)
  t321 = (v17705 >> (zext<64>(extract<7:0>(v17696)) & 0x3f))
  t322 = (v17712 ^ v17690)
  t323 = (v17719 * v17679)
  t324 = (v17726 ^ v17493)
  t325 = concat(0x0, ((v17745 == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v17751)
  t327 = (v17752 * v17517)
  t328 = (v17845 - v17763)
  t329 = (v17847 + 0x201ad)
  t330 = (v17891 + v17763)
  t331 = (v17823 - v17912)
  t332 = (v17981 + v17920)
  t333 = (v18359 - v17928)
  t334 = (v18473 + v18425)
  t335 = (v18834 - v17928)
  t336 = (v18918 + v18870)
  t337 = (v18852 + v19337)
  t338 = (v19395 + v19387)
  t339 = (v19483 - v19531)
  t340 = (v19541 + v19505)
  t341 = (v19592 + v19584)
  t342 = (v19723 - v19531)
  t343 = (v19737 + v19505)
  t344 = (v19785 + v19777)
  t345 = -(v20055)
  t346 = (v20474 + v20472)
  t347 = (v20476 + 0xfffffffffffdfe53)
  t348 = (v21109 * v21111)
  t349 = (v21145 * v21111)
  t350 = (v21131 * v21111)
  t351 = (v23171 + v17893)
  t352 = (v23274 + v20484)
  t353 = zext<?>(v23388)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2403)
  t418 = extract<55:48>(v2403)
  t419 = extract<47:40>(v2403)
  t420 = extract<39:32>(v2403)
  t421 = extract<31:24>(v2403)
  t422 = extract<23:16>(v2403)
  t423 = extract<15:8>(v2403)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<31:0>((0x18 + v2792))
  t439 = extract<31:0>(v2792)
  t440 = (v3028 & 0xffffff)
  t441 = extract<31:24>(v3033)
  t442 = extract<23:16>(v3033)
  t443 = extract<15:8>(v3033)
  t444 = (v3023 & 0xffffff)
  t445 = extract<31:0>(v3056)
  t446 = (v3063 & 0xffffff)
  t447 = extract<31:24>(v3066)
  t448 = extract<23:16>(v3066)
  t449 = extract<15:8>(v3066)
  t450 = (v3048 - v3033)
  t451 = extract<63:56>(v3056)
  t452 = extract<55:48>(v3056)
  t453 = extract<47:40>(v3056)
  t454 = extract<39:32>(v3056)
  t455 = extract<31:24>(v3056)
  t456 = extract<23:16>(v3056)
  t457 = extract<15:8>(v3056)
  t458 = (v3093 + zext<?>(v3087))
  t459 = (v3107 & 0xffffff)
  t460 = extract<63:56>(v2792)
  t461 = extract<55:48>(v2792)
  t462 = extract<47:40>(v2792)
  t463 = extract<39:32>(v2792)
  t464 = extract<31:24>(v2792)
  t465 = extract<23:16>(v2792)
  t466 = extract<15:8>(v2792)
  t467 = extract<63:56>(v3153)
  t468 = extract<55:48>(v3153)
  t469 = extract<47:40>(v3153)
  t470 = extract<39:32>(v3153)
  t471 = extract<31:24>(v3153)
  t472 = extract<23:16>(v3153)
  t473 = extract<15:8>(v3153)
  t474 = (v3132 - v3066)
  t475 = extract<63:56>(v3226)
  t476 = extract<55:48>(v3226)
  t477 = extract<47:40>(v3226)
  t478 = extract<39:32>(v3226)
  t479 = extract<31:24>(v3226)
  t480 = extract<23:16>(v3226)
  t481 = extract<15:8>(v3226)
  t482 = extract<63:56>(v3239)
  t483 = extract<55:48>(v3239)
  t484 = extract<47:40>(v3239)
  t485 = extract<39:32>(v3239)
  t486 = extract<31:24>(v3239)
  t487 = extract<23:16>(v3239)
  t488 = extract<15:8>(v3239)
  t489 = extract<63:56>(v3252)
  t490 = extract<55:48>(v3252)
  t491 = extract<47:40>(v3252)
  t492 = extract<39:32>(v3252)
  t493 = extract<31:24>(v3252)
  t494 = extract<23:16>(v3252)
  t495 = extract<15:8>(v3252)
  t496 = extract<63:56>(v3291)
  t497 = extract<55:48>(v3291)
  t498 = extract<47:40>(v3291)
  t499 = extract<39:32>(v3291)
  t500 = extract<31:24>(v3291)
  t501 = extract<23:16>(v3291)
  t502 = extract<15:8>(v3291)
  t503 = extract<63:56>(v3304)
  t504 = extract<55:48>(v3304)
  t505 = extract<47:40>(v3304)
  t506 = extract<39:32>(v3304)
  t507 = extract<31:24>(v3304)
  t508 = extract<23:16>(v3304)
  t509 = extract<15:8>(v3304)
  t510 = extract<63:56>(v3317)
  t511 = extract<55:48>(v3317)
  t512 = extract<47:40>(v3317)
  t513 = extract<39:32>(v3317)
  t514 = extract<31:24>(v3317)
  t515 = extract<23:16>(v3317)
  t516 = extract<15:8>(v3317)
  t517 = extract<63:56>(v3356)
  t518 = extract<55:48>(v3356)
  t519 = extract<47:40>(v3356)
  t520 = extract<39:32>(v3356)
  t521 = extract<31:24>(v3356)
  t522 = extract<23:16>(v3356)
  t523 = extract<15:8>(v3356)
  t524 = (extract<15:0>(v3153) + zext<?>(v3173))
  t525 = zext<?>(v3397)
  t526 = extract<31:0>((0x10 + v2792))
  t527 = (v3822 & 0xffffff)
  t528 = (v3827 - 0x10)
  t529 = extract<31:0>((v3850 + v3056))
  t530 = (v3852 & 0xffffff)
  t531 = (extract<31:0>(v3885) & extract<31:0>(v3850))
  t532 = (v3887 + extract<31:0>(v3899))
  t533 = extract<31:0>((0x14 + v4759))
  t534 = (v4761 & 0xffffff)
  t535 = (v4766 - v3033)
  t536 = (extract<31:0>(v4782) + zext<?>(v4776))
  t537 = (v4784 & 0xffffff)
  t538 = (v4809 - v3066)
  t539 = extract<31:0>(v3899)
  t540 = (extract<15:0>(v3899) + zext<?>(v4819))
  t541 = zext<?>(v4836)
  t542 = extract<63:56>(v6423)
  t543 = extract<55:48>(v6423)
  t544 = extract<47:40>(v6423)
  t545 = extract<39:32>(v6423)
  t546 = extract<31:24>(v6423)
  t547 = extract<23:16>(v6423)
  t548 = extract<15:8>(v6423)
  t549 = extract<63:56>(v8122)
  t550 = extract<55:48>(v8122)
  t551 = extract<47:40>(v8122)
  t552 = extract<39:32>(v8122)
  t553 = extract<31:24>(v8122)
  t554 = extract<23:16>(v8122)
  t555 = extract<15:8>(v8122)
  t556 = extract<63:56>(v8209)
  t557 = extract<55:48>(v8209)
  t558 = extract<47:40>(v8209)
  t559 = extract<39:32>(v8209)
  t560 = extract<31:24>(v8209)
  t561 = extract<23:16>(v8209)
  t562 = extract<15:8>(v8209)
  t563 = extract<63:56>(v8356)
  t564 = extract<55:48>(v8356)
  t565 = extract<47:40>(v8356)
  t566 = extract<39:32>(v8356)
  t567 = extract<31:24>(v8356)
  t568 = extract<23:16>(v8356)
  t569 = extract<15:8>(v8356)
  t570 = (extract<31:0>(v8303) & extract<31:0>(v8227))
  t571 = extract<31:0>(v8770)
  t572 = (v8772 & 0xb8c60808)
  t573 = (extract<31:0>(v8838) & 0x3130f0b4)
  t574 = (v8822 - v8815)
  t575 = (extract<31:0>(v8877) | v8845)
  t576 = (extract<31:0>(v8855) - 0x1718c101)
  t577 = (extract<31:0>(v8831) + zext<?>(v8889))
  t578 = (v8895 - v8879)
  t579 = (v8904 + 0x3898785a)
  t580 = (extract<31:0>(v8936) + 0x1c)
  t581 = (v8940 & 0xffffff)
  t582 = (v8985 - v3033)
  t583 = (extract<31:0>(v9001) + zext<?>(v8995))
  t584 = (v9003 & 0xffffff)
  t585 = (v9028 - v3066)
  t586 = (extract<15:0>(v9071) + zext<?>(v9038))
  t587 = zext<?>(v9092)
  t588 = extract<63:56>(v9204)
  t589 = extract<55:48>(v9204)
  t590 = extract<47:40>(v9204)
  t591 = extract<39:32>(v9204)
  t592 = extract<31:24>(v9204)
  t593 = extract<23:16>(v9204)
  t594 = extract<15:8>(v9204)
  t595 = (((v9345 == 0) ? 0x1 : 0x0) | 0x1)
  t596 = zext<?>(v9385)
  t597 = (v9386 & 0x1)
  t598 = (0x1 & v9389)
  t599 = extract<63:56>(v9407)
  t600 = extract<55:48>(v9407)
  t601 = extract<47:40>(v9407)
  t602 = extract<39:32>(v9407)
  t603 = extract<31:24>(v9399)
  t604 = extract<23:16>(v9399)
  t605 = extract<15:8>(v9399)
  t606 = extract<63:56>(v9588)
  t607 = extract<55:48>(v9588)
  t608 = extract<47:40>(v9588)
  t609 = extract<39:32>(v9588)
  t610 = extract<31:24>(v9588)
  t611 = extract<23:16>(v9588)
  t612 = extract<15:8>(v9588)
  t613 = extract<63:56>(v9621)
  t614 = extract<55:48>(v9621)
  t615 = extract<47:40>(v9621)
  t616 = extract<39:32>(v9621)
  t617 = extract<31:24>(v9621)
  t618 = extract<23:16>(v9621)
  t619 = extract<15:8>(v9621)
  t620 = extract<31:0>(v9651)
  t621 = (v9653 & 0xfff)
  t622 = (v9656 << 0x5)
  t623 = (v9672 << 0x5)
  t624 = (v9677 & 0xfffe0000)
  t625 = extract<63:56>(v9686)
  t626 = extract<55:48>(v9686)
  t627 = extract<47:40>(v9686)
  t628 = extract<39:32>(v9686)
  t629 = extract<31:24>(v9685)
  t630 = extract<23:16>(v9685)
  t631 = extract<15:8>(v9685)
  t632 = extract<31:0>((v9686 + v9665))
  t633 = (v9704 & extract<31:0>(v9644))
  t634 = extract<31:24>(v9709)
  t635 = extract<23:16>(v9709)
  t636 = extract<15:8>(v9709)
  t637 = (extract<31:0>(v9644) + v9664)
  t638 = extract<63:56>(v9725)
  t639 = extract<55:48>(v9725)
  t640 = extract<47:40>(v9725)
  t641 = extract<39:32>(v9725)
  t642 = extract<31:24>(v9724)
  t643 = extract<23:16>(v9724)
  t644 = extract<15:8>(v9724)
  t645 = (v9724 + v9685)
  t646 = (v9744 - v9709)
  t647 = extract<63:56>(v9756)
  t648 = extract<55:48>(v9756)
  t649 = extract<47:40>(v9756)
  t650 = extract<39:32>(v9756)
  t651 = extract<31:24>(v9755)
  t652 = extract<23:16>(v9755)
  t653 = extract<15:8>(v9755)
  t654 = extract<31:0>(v9640)
  t655 = (v9786 & 0xffffff)
  t656 = (v9828 & 0xffffff)
  t657 = extract<63:56>(v9834)
  t658 = extract<55:48>(v9834)
  t659 = extract<47:40>(v9834)
  t660 = extract<39:32>(v9834)
  t661 = extract<31:24>(v9833)
  t662 = extract<23:16>(v9833)
  t663 = extract<15:8>(v9833)
  t664 = (v9744 & 0xffffff)
  t665 = (v9704 & 0xffffe0)
  t666 = (v9755 & 0xffffff)
  t667 = extract<31:24>(v9870)
  t668 = extract<23:16>(v9870)
  t669 = extract<15:8>(v9870)
  t670 = extract<7:0>(v9870)
  t671 = (v9852 - v9860)
  t672 = extract<31:0>(v9887)
  t673 = (extract<31:0>(v9915) << 0x5)
  t674 = (extract<31:0>(v9675) >> 0x13)
  t675 = (v9930 & 0x1f)
  t676 = (v9938 | v9922)
  t677 = (v9860 - v9664)
  t678 = (v9946 + zext<?>(v9956))
  t679 = (extract<31:0>(v9905) + v9995)
  t680 = (v9995 & extract<31:0>(v9887))
  t681 = (v9852 - v9870)
  t682 = extract<63:56>(v10016)
  t683 = extract<55:48>(v10016)
  t684 = extract<47:40>(v10016)
  t685 = extract<39:32>(v10016)
  t686 = extract<31:24>(v10015)
  t687 = extract<23:16>(v10015)
  t688 = extract<15:8>((extract<15:0>(v10015) - (extract<15:0>(v10024) + zext<?>(v10034))))
  t689 = (extract<15:0>(v10015) - (extract<15:0>(v10024) + zext<?>(v10034)))
  t690 = zext<?>(v10059)
  t691 = extract<63:56>(v10061)
  t692 = extract<55:48>(v10061)
  t693 = extract<47:40>(v10061)
  t694 = extract<39:32>(v10061)
  t695 = extract<31:24>(v10060)
  t696 = extract<23:16>(v10060)
  t697 = extract<15:8>(v10059)
  t698 = extract<63:56>(v10140)
  t699 = extract<55:48>(v10140)
  t700 = extract<47:40>(v10140)
  t701 = extract<39:32>(v10140)
  t702 = extract<31:24>(v10140)
  t703 = extract<23:16>(v10140)
  t704 = extract<15:8>(v10140)
  t705 = extract<63:56>(v10728)
  t706 = extract<55:48>(v10728)
  t707 = extract<47:40>(v10728)
  t708 = extract<39:32>(v10728)
  t709 = extract<31:24>(v10728)
  t710 = extract<23:16>(v10728)
  t711 = extract<15:8>(v10728)
  t712 = extract<63:56>(v11763)
  t713 = extract<55:48>(v11763)
  t714 = extract<47:40>(v11763)
  t715 = extract<39:32>(v11763)
  t716 = extract<31:24>(v11763)
  t717 = extract<23:16>(v11763)
  t718 = extract<15:8>(v11763)
  t719 = extract<31:0>(v12163)
  t720 = (v12165 & 0xd4f4d)
  t721 = (v12168 + v12168)
  t722 = -(v12176)
  t723 = (v12185 + extract<31:0>(v12163))
  t724 = (v12194 + 0xff8d4f4d)
  t725 = extract<31:0>((0xffffffffff8d4f4d + v12163))
  t726 = (v12212 & 0xffffff)
  t727 = (v12203 & 0xffffff)
  t728 = (v12217 - v9833)
  t729 = ((v9685 + v9724) + zext<?>(v12239))
  t730 = (v12247 - v9709)
  t731 = (v12225 - v12217)
  t732 = (v9833 >> 0x17)
  t733 = extract<31:0>((v12302 + (v12309 * 0x2)))
  t734 = (v12311 & 0xff9d34af)
  t735 = (v12256 + 0xffce9a57)
  t736 = (v12324 & 0xffffff)
  t737 = (v12324 - extract<31:0>(v12280))
  t738 = (v12343 - v12314)
  t739 = (0xffffff & v12352)
  t740 = (v12361 - v12335)
  t741 = (v12314 + extract<31:0>(v12280))
  t742 = -(v12400)
  t743 = (v12409 & 0xffffff)
  t744 = (extract<31:0>(v12432) & extract<31:0>(v12280))
  t745 = (v12434 | extract<31:0>(v12398))
  t746 = (v9870 >> 0x17)
  t747 = extract<31:0>((v12455 + (v12462 * 0x2)))
  t748 = (v12464 & 0x6821)
  t749 = (v12467 + v12442)
  t750 = (v12335 - v9870)
  t751 = extract<63:56>(v12507)
  t752 = extract<55:48>(v12507)
  t753 = extract<47:40>(v12507)
  t754 = extract<39:32>(v12507)
  t755 = extract<31:24>(v12507)
  t756 = extract<23:16>(v12507)
  t757 = extract<15:8>(v12507)
  t758 = extract<63:56>(v12546)
  t759 = extract<55:48>(v12546)
  t760 = extract<47:40>(v12546)
  t761 = extract<39:32>(v12546)
  t762 = extract<31:24>(v12546)
  t763 = extract<23:16>(v12546)
  t764 = extract<15:8>(v12546)
  t765 = extract<63:56>(v12559)
  t766 = extract<55:48>(v12559)
  t767 = extract<47:40>(v12559)
  t768 = extract<39:32>(v12559)
  t769 = extract<31:24>(v12559)
  t770 = extract<23:16>(v12559)
  t771 = extract<15:8>(v12559)
  t772 = extract<63:56>(v12572)
  t773 = extract<55:48>(v12572)
  t774 = extract<47:40>(v12572)
  t775 = extract<39:32>(v12572)
  t776 = extract<31:24>(v12572)
  t777 = extract<23:16>(v12572)
  t778 = extract<15:8>(v12572)
  t779 = extract<63:56>(v12598)
  t780 = extract<55:48>(v12598)
  t781 = extract<47:40>(v12598)
  t782 = extract<39:32>(v12598)
  t783 = extract<31:24>(v12598)
  t784 = extract<23:16>(v12598)
  t785 = extract<15:8>(v12598)
  t786 = extract<63:56>(v12624)
  t787 = extract<55:48>(v12624)
  t788 = extract<47:40>(v12624)
  t789 = extract<39:32>(v12624)
  t790 = extract<31:24>(v12624)
  t791 = extract<23:16>(v12624)
  t792 = extract<15:8>(v12624)
  t793 = (extract<31:0>(v12661) - v12475)
  t794 = (v12669 + 0x3410)
  t795 = extract<63:56>(v12755)
  t796 = extract<55:48>(v12755)
  t797 = extract<47:40>(v12755)
  t798 = extract<39:32>(v12755)
  t799 = extract<31:24>(v12755)
  t800 = extract<23:16>(v12755)
  t801 = extract<15:8>(v12755)
  t802 = extract<63:56>(v13171)
  t803 = extract<55:48>(v13171)
  t804 = extract<47:40>(v13171)
  t805 = extract<39:32>(v13171)
  t806 = extract<31:24>(v13171)
  t807 = extract<23:16>(v13171)
  t808 = extract<15:8>(v13171)
  t809 = extract<63:56>(v13211)
  t810 = extract<55:48>(v13211)
  t811 = extract<47:40>(v13211)
  t812 = extract<39:32>(v13211)
  t813 = extract<31:24>(v13211)
  t814 = extract<23:16>(v13211)
  t815 = extract<15:8>(v13211)
  t816 = extract<63:56>(v13250)
  t817 = extract<55:48>(v13250)
  t818 = extract<47:40>(v13250)
  t819 = extract<39:32>(v13250)
  t820 = extract<31:24>(v13250)
  t821 = extract<23:16>(v13250)
  t822 = extract<15:8>(v13250)
  t823 = extract<63:56>(v13325)
  t824 = extract<55:48>(v13325)
  t825 = extract<47:40>(v13325)
  t826 = extract<39:32>(v13325)
  t827 = extract<31:24>(v13325)
  t828 = extract<23:16>(v13325)
  t829 = extract<15:8>(v13325)
  t830 = extract<63:56>(v13355)
  t831 = extract<55:48>(v13355)
  t832 = extract<47:40>(v13355)
  t833 = extract<39:32>(v13355)
  t834 = extract<31:24>(v13355)
  t835 = extract<23:16>(v13355)
  t836 = extract<15:8>(v13355)
  t837 = extract<63:56>(v13396)
  t838 = extract<55:48>(v13396)
  t839 = extract<47:40>(v13396)
  t840 = extract<39:32>(v13396)
  t841 = extract<31:24>(v13396)
  t842 = extract<23:16>(v13396)
  t843 = extract<15:8>(v13396)
  t844 = extract<63:56>(v13409)
  t845 = extract<55:48>(v13409)
  t846 = extract<47:40>(v13409)
  t847 = extract<39:32>(v13409)
  t848 = extract<31:24>(v13409)
  t849 = extract<23:16>(v13409)
  t850 = extract<15:8>(v13409)
  t851 = extract<63:56>(v13448)
  t852 = extract<55:48>(v13448)
  t853 = extract<47:40>(v13448)
  t854 = extract<39:32>(v13448)
  t855 = extract<31:24>(v13448)
  t856 = extract<23:16>(v13448)
  t857 = extract<15:8>(v13448)
  t858 = extract<63:56>(v13381)
  t859 = extract<55:48>(v13381)
  t860 = extract<47:40>(v13381)
  t861 = extract<39:32>(v13381)
  t862 = extract<31:24>(v13381)
  t863 = extract<23:16>(v13381)
  t864 = extract<15:8>(v13381)
  t865 = extract<63:56>(v14707)
  t866 = extract<55:48>(v14707)
  t867 = extract<47:40>(v14707)
  t868 = extract<39:32>(v14707)
  t869 = extract<31:24>(v14707)
  t870 = extract<23:16>(v14707)
  t871 = extract<15:8>(v14707)
  t872 = (v14727 - v14707)
  t873 = extract<31:0>(v14736)
  t874 = (v14751 + zext<?>(v14745))
  t875 = (v14804 - 0x1e)
  t876 = (v14819 + zext<?>(v14813))
  t877 = (v15243 - v14707)
  t878 = (v15258 + zext<?>(v15252))
  t879 = (v15809 - v14707)
  t880 = (extract<31:0>(v14736) + zext<?>(v15818))
  t881 = (v17730 - v17737)
  t882 = (extract<31:0>(v17749) & extract<31:0>(v17677))
  t883 = extract<63:56>(v17893)
  t884 = extract<55:48>(v17893)
  t885 = extract<47:40>(v17893)
  t886 = extract<39:32>(v17893)
  t887 = extract<31:24>(v17893)
  t888 = extract<23:16>(v17893)
  t889 = extract<15:8>(v17893)
  t890 = extract<63:56>(v17928)
  t891 = extract<55:48>(v17928)
  t892 = extract<47:40>(v17928)
  t893 = extract<39:32>(v17928)
  t894 = extract<31:24>(v17928)
  t895 = extract<23:16>(v17928)
  t896 = extract<15:8>(v17928)
  t897 = extract<63:56>(v19862)
  t898 = extract<55:48>(v19862)
  t899 = extract<47:40>(v19862)
  t900 = extract<39:32>(v19862)
  t901 = extract<31:24>(v19862)
  t902 = extract<23:16>(v19862)
  t903 = extract<15:8>(v19862)
  t904 = extract<63:56>(v20484)
  t905 = extract<55:48>(v20484)
  t906 = extract<47:40>(v20484)
  t907 = extract<39:32>(v20484)
  t908 = extract<31:24>(v20484)
  t909 = extract<23:16>(v20484)
  t910 = extract<15:8>(v20484)
  t911 = extract<63:56>(v20114)
  t912 = extract<55:48>(v20114)
  t913 = extract<47:40>(v20114)
  t914 = extract<39:32>(v20114)
  t915 = extract<31:24>(v20114)
  t916 = extract<23:16>(v20114)
  t917 = extract<15:8>(v20114)
  t918 = extract<63:56>(v21197)
  t919 = extract<55:48>(v21197)
  t920 = extract<47:40>(v21197)
  t921 = extract<39:32>(v21197)
  t922 = extract<31:24>(v21197)
  t923 = extract<23:16>(v21197)
  t924 = extract<15:8>(v21197)
  t925 = extract<63:56>(v23179)
  t926 = extract<55:48>(v23179)
  t927 = extract<47:40>(v23179)
  t928 = extract<39:32>(v23179)
  t929 = extract<31:24>(v23179)
  t930 = extract<23:16>(v23179)
  t931 = extract<15:8>(v23179)
  t932 = concat(v22763, v22764, v22765, v22766, v22767, v22768, v22769, v22770, v12764, v12765, v12766, v12767, v12768, v12769, v12770, v12771)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140168342: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14182ceeb: mov rbp, rsp
    rbp = v2770;

    // 0x14182cef5: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x14182cefa: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14182cf02: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14182cf39: mov r9, rcx
    r9 = v2856;

    // 0x14182cf4d: mov rax, rsi
    rax = v2794;

    // 0x14182cf50: mov rdi, rsi
    rdi = v2794;

    // 0x14182cf68: mov rsi, rax
    rsi = v2921;

    // 0x14182cf6f: or rcx, rsi
    rcx = v2875;

    // 0x14182cf72: mov rsi, rdi
    rsi = v2884;

    // 0x14182cfa0: add rcx, rdi
    rcx = v3003;

    // 0x14182cfa7: lea eax, [r14 + 0x18]
    rax = t1;

    // 0x14182cfab: mov r13, r14
    r13 = v2792;

    // 0x14182cfae: mov ebx, r14d
    rbx = t2;

    // 0x14182cfb6: and ebx, edx
    rbx = t3;

    // 0x14182cfbb: and eax, edx
    rax = t4;

    // 0x14182cfbd: shr r13, 0x18
    r13 = t5;

    // 0x14182cfc1: mov esi, r13d
    rsi = t6;

    // 0x14182cfc4: and esi, edx
    rsi = t7;

    // 0x14182cfc6: mov edi, esi
    rdi = t7;

    // 0x14182cfd6: mov edx, r13d
    rdx = t8;

    // 0x14182cfe0: adc edx, 0
    rdx = t9;

    // 0x14182cfe3: mov esi, edx
    rsi = t9;

    // 0x14182cfe5: shl rdx, 0x18
    rdx = t10;

    // 0x14182cfe9: or rax, rdx
    rax = t11;

    // 0x14182cfec: and esi, r11d
    rsi = t12;

    // 0x14182cfef: mov rdx, r14
    rdx = v2792;

    // 0x14182cff6: shr rdx, 0x30
    rdx = t13;

    // 0x14182d003: adc dx, 0
    rdx = t14;

    // 0x14182d007: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14182d02a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14182d036: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14182d042: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14182d051: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14182d05d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14182d06c: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14182d078: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14182d087: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14182d0b1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14182d0e2: movzx edx, dx
    rdx = t15;

    // 0x14182d0e5: shl rdx, 0x30
    rdx = t16;

    // 0x14182d0e9: and rax, r10
    rax = t17;

    // 0x14182d0f6: mov r8, rcx
    r8 = v3395;

    // 0x14182d0f9: mov r9, rcx
    r9 = v3395;

    // 0x14182d0fc: xor r8, rdi
    r8 = v3415;

    // 0x14182d103: mov rcx, r8
    rcx = v3428;

    // 0x14182d10a: mov rsi, r8
    rsi = v3428;

    // 0x14182d114: or rax, rdx
    rax = t18;

    // 0x14182d128: mov rdi, r9
    rdi = v3419;

    // 0x14182d12b: xor rdi, rdx
    rdi = v3475;

    // 0x14182d132: mov rcx, rdi
    rcx = v3486;

    // 0x14182d139: mov r8, rdi
    r8 = v3486;

    // 0x14182d14a: mov r11, rax
    r11 = v3457;

    // 0x14182d14d: sub r11, r15
    r11 = t19;

    // 0x14182d153: mov rdx, r8
    rdx = v3522;

    // 0x14182d178: mov rdi, r9
    rdi = v3419;

    // 0x14182d182: xor rdi, rsi
    rdi = v3571;

    // 0x14182d189: mov rcx, rdi
    rcx = v3593;

    // 0x14182d190: mov r8, rdi
    r8 = v3593;

    // 0x14182d1ce: mov rdi, r9
    rdi = v3419;

    // 0x14182d1d1: xor rdi, r10
    rdi = v3677;

    // 0x14182d1d8: mov rcx, rdi
    rcx = v3688;

    // 0x14182d1df: mov r8, rdi
    r8 = v3688;

    // 0x14182d222: sub rcx, rax
    rcx = t20;

    // 0x14182d228: imul rcx, r15
    rcx = v3778;

    // 0x14182d230: add rcx, r11
    rcx = t21;

    // 0x14182d233: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2856;

    // 0x14182d23e: lea eax, [r14 + 0x10]
    rax = t22;

    // 0x14182d247: and eax, edx
    rax = t23;

    // 0x14182d24e: setb dil
    rdi = t24;

    // 0x14182d252: lea r8d, [rdi + r13]
    r8 = t25;

    // 0x14182d256: mov rdx, r8
    rdx = v3853;

    // 0x14182d259: shl rdx, 0x18
    rdx = t26;

    // 0x14182d25d: or rax, rdx
    rax = t27;

    // 0x14182d269: sete dl
    rdx = t28;

    // 0x14182d26c: and edx, edi
    rdx = t29;

    // 0x14182d276: mov r13, qword ptr [rbp - 0x90]
    r13 = v3153;

    // 0x14182d27d: add edx, r13d
    rdx = t30;

    // 0x14182d280: shl rdx, 0x30
    rdx = t31;

    // 0x14182d28e: and rax, rsi
    rax = t32;

    // 0x14182d29b: mov r9, rcx
    r9 = v3897;

    // 0x14182d29e: mov rsi, rcx
    rsi = v3897;

    // 0x14182d2a1: xor r9, r8
    r9 = v3926;

    // 0x14182d2a8: mov rcx, r9
    rcx = v3939;

    // 0x14182d2af: mov rdi, r9
    rdi = v3939;

    // 0x14182d2b9: or rax, rdx
    rax = t33;

    // 0x14182d2cd: mov r8, rsi
    r8 = v3930;

    // 0x14182d2d0: xor r8, rdx
    r8 = v3986;

    // 0x14182d2d7: mov rcx, r8
    rcx = v3997;

    // 0x14182d2de: mov r9, r8
    r9 = v3997;

    // 0x14182d2ef: mov rdx, rax
    rdx = v3968;

    // 0x14182d2f2: sub rdx, r11
    rdx = t34;

    // 0x14182d2f8: mov r11, r9
    r11 = v4033;

    // 0x14182d31a: mov r8, rsi
    r8 = v3930;

    // 0x14182d324: xor r8, rdi
    r8 = v4082;

    // 0x14182d32b: mov rcx, r8
    rcx = v4104;

    // 0x14182d332: mov r9, r8
    r9 = v4104;

    // 0x14182d346: mov r12, r11
    r12 = v4054;

    // 0x14182d363: mov r11, rdi
    r11 = v4181;

    // 0x14182d377: mov r8, rsi
    r8 = v3930;

    // 0x14182d37a: xor r8, rdi
    r8 = v4196;

    // 0x14182d381: mov rcx, r8
    rcx = v4207;

    // 0x14182d388: mov r9, r8
    r9 = v4207;

    // 0x14182d3bf: mov rdi, rbx
    rdi = v4287;

    // 0x14182d3c2: sub rdi, rax
    rdi = t35;

    // 0x14182d3c5: mov r12, r11
    r12 = v4247;

    // 0x14182d3d2: imul rdi, r12
    rdi = v4291;

    // 0x14182d3da: add rdi, rdx
    rdi = t36;

    // 0x14182d3e1: mov r11, qword ptr [rbp - 0x140]
    r11 = v2794;

    // 0x14182d3e8: mov rax, r11
    rax = v4353;

    // 0x14182d415: mov r9, r11
    r9 = v4353;

    // 0x14182d418: xor r9, r8
    r9 = v4398;

    // 0x14182d41f: mov rcx, r9
    rcx = v4409;

    // 0x14182d426: mov rsi, r9
    rsi = v4409;

    // 0x14182d430: or rax, rdx
    rax = v4368;

    // 0x14182d444: mov r8, r11
    r8 = v4353;

    // 0x14182d447: xor r8, rdx
    r8 = v4456;

    // 0x14182d44e: mov rcx, r8
    rcx = v4467;

    // 0x14182d455: mov r9, r8
    r9 = v4467;

    // 0x14182d466: mov rdx, rbx
    rdx = v4287;

    // 0x14182d46f: mov rbx, rsi
    rbx = v4452;

    // 0x14182d485: mov r10, rsi
    r10 = v4543;

    // 0x14182d499: mov r9, r11
    r9 = v4353;

    // 0x14182d49c: mov rsi, r11
    rsi = v4353;

    // 0x14182d49f: xor r9, r8
    r9 = v4558;

    // 0x14182d4a6: mov rcx, r9
    rcx = v4571;

    // 0x14182d4ad: mov r11, r9
    r11 = v4571;

    // 0x14182d4b4: shr r11, cl
    r11 = v4586;

    // 0x14182d4c1: mov r14, rbx
    r14 = v4524;

    // 0x14182d4e8: mov r9, rsi
    r9 = v4562;

    // 0x14182d4eb: xor r9, r8
    r9 = v4647;

    // 0x14182d4f2: mov rcx, r9
    rcx = v4658;

    // 0x14182d4f9: mov r11, r9
    r11 = v4658;

    // 0x14182d537: imul rdx, rcx
    rdx = v4509;

    // 0x14182d53b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x14182d53f: lea r8d, [rcx + 0x14]
    r8 = t37;

    // 0x14182d548: and r8d, esi
    r8 = t38;

    // 0x14182d54f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3056;

    // 0x14182d556: adc ecx, 0
    rcx = t39;

    // 0x14182d559: mov ebx, ecx
    rbx = t39;

    // 0x14182d55b: shl rcx, 0x18
    rcx = t40;

    // 0x14182d55f: or r8, rcx
    r8 = t41;

    // 0x14182d562: and ebx, esi
    rbx = t42;

    // 0x14182d56a: mov ecx, r13d
    rcx = t43;

    // 0x14182d56d: adc cx, 0
    rcx = t44;

    // 0x14182d571: movzx ecx, cx
    rcx = t45;

    // 0x14182d574: shl rcx, 0x30
    rcx = t46;

    // 0x14182d582: and r8, rsi
    r8 = t47;

    // 0x14182d585: or r8, rcx
    r8 = t48;

    // 0x14182d59a: mov r9, r10
    r9 = v4865;

    // 0x14182d59d: xor r9, rdi
    r9 = v4867;

    // 0x14182d5a4: mov rcx, r9
    rcx = v4878;

    // 0x14182d5ab: mov r14, r9
    r14 = v4878;

    // 0x14182d5c2: mov r15, r10
    r15 = v4865;

    // 0x14182d5c5: xor r15, r9
    r15 = v4914;

    // 0x14182d5cc: mov rcx, r15
    rcx = v4925;

    // 0x14182d5d3: mov rbx, r15
    rbx = v4925;

    // 0x14182d5ef: mov rdi, rsi
    rdi = v4969;

    // 0x14182d5f2: sub rdi, r8
    rdi = t49;

    // 0x14182d5f5: sub r8, rax
    r8 = t50;

    // 0x14182d5f8: sub r8, rdx
    r8 = t51;

    // 0x14182d61c: mov r15, r10
    r15 = v4865;

    // 0x14182d61f: xor r15, r14
    r15 = v5023;

    // 0x14182d626: mov rcx, r15
    rcx = v5034;

    // 0x14182d62d: mov r13, r15
    r13 = v5034;

    // 0x14182d65f: mov r11, r10
    r11 = v4865;

    // 0x14182d662: xor r11, r15
    r11 = v5100;

    // 0x14182d669: mov rcx, r11
    rcx = v5111;

    // 0x14182d670: mov r13, r11
    r13 = v5111;

    // 0x14182d69c: or r11, r14
    r11 = v5098;

    // 0x14182d69f: or r9, r12
    r9 = v4319;

    // 0x14182d6a2: or r9, r11
    r9 = v5186;

    // 0x14182d6a5: imul r9, rdi
    r9 = v4973;

    // 0x14182d6a9: add r9, r8
    r9 = t52;

    // 0x14182d6ac: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2856;

    // 0x14182d6d0: mov r12, rsi
    r12 = v4969;

    // 0x14182d6d3: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3278;

    // 0x14182d6dd: mov r8, r12
    r8 = v5244;

    // 0x14182d6e7: or r10, rcx
    r10 = v5218;

    // 0x14182d6f4: mov r11, r10
    r11 = v5269;

    // 0x14182d6f7: xor r11, r9
    r11 = v5276;

    // 0x14182d6fe: mov rcx, r11
    rcx = v5287;

    // 0x14182d705: mov rbx, r11
    rbx = v5287;

    // 0x14182d72d: mov r9, r10
    r9 = v5269;

    // 0x14182d730: xor r9, r8
    r9 = v5337;

    // 0x14182d737: mov rcx, r9
    rcx = v5348;

    // 0x14182d73e: mov r11, r9
    r11 = v5348;

    // 0x14182d756: mov r8, rsi
    r8 = v5390;

    // 0x14182d763: mov r15, rbx
    r15 = v5333;

    // 0x14182d783: mov r14, r9
    r14 = v5453;

    // 0x14182d79b: mov r11, r10
    r11 = v5269;

    // 0x14182d79e: xor r11, r9
    r11 = v5468;

    // 0x14182d7a5: mov rcx, r11
    rcx = v5490;

    // 0x14182d7ac: mov rbx, r11
    rbx = v5490;

    // 0x14182d7c0: mov r13, r15
    r13 = v5418;

    // 0x14182d7e4: mov r15, r9
    r15 = v5583;

    // 0x14182d7f8: mov r11, r10
    r11 = v5269;

    // 0x14182d7fb: xor r11, r9
    r11 = v5598;

    // 0x14182d802: mov rcx, r11
    rcx = v5609;

    // 0x14182d809: mov rbx, r11
    rbx = v5609;

    // 0x14182d855: mov rax, r9
    rax = v5693;

    // 0x14182d858: or rax, r15
    rax = v5585;

    // 0x14182d862: mov r10, qword ptr [rbp - 8]
    r10 = v4319;

    // 0x14182d866: or r10, r14
    r10 = v5744;

    // 0x14182d869: or r10, rax
    r10 = v5746;

    // 0x14182d86c: imul rdx, r10
    rdx = v5318;

    // 0x14182d873: mov rsi, rdi
    rsi = v5212;

    // 0x14182d8ab: mov r13, rdi
    r13 = v5793;

    // 0x14182d8c8: mov r9, r15
    r9 = v5866;

    // 0x14182d8d2: mov r9, rdi
    r9 = v5793;

    // 0x14182d906: mov rax, r8
    rax = v5947;

    // 0x14182d913: imul rax, r10
    rax = v5951;

    // 0x14182d93e: mov rbx, r11
    rbx = v6024;

    // 0x14182d963: mov rax, r8
    rax = v5947;

    // 0x14182d966: mov rbx, r8
    rbx = v5947;

    // 0x14182d96f: imul rax, r10
    rax = v6098;

    // 0x14182d976: mov rdx, rax
    rdx = v6118;

    // 0x14182d983: mov r8, qword ptr [rbp - 0x10]
    r8 = v2796;

    // 0x14182d9ae: mov r12, r10
    r12 = v5753;

    // 0x14182d9b1: imul r11, r10
    r11 = v6149;

    // 0x14182d9e3: mov r10, rsi
    r10 = v5772;

    // 0x14182da38: mov rax, rdx
    rax = v6335;

    // 0x14182da42: mov rcx, rbx
    rcx = v6096;

    // 0x14182da48: imul rcx, r12
    rcx = v6367;

    // 0x14182da4f: mov rdx, rcx
    rdx = v6379;

    // 0x14182da52: mov rax, rbx
    rax = v6096;

    // 0x14182da55: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3317;

    // 0x14182da59: sub rax, rcx
    rax = t53;

    // 0x14182da5c: mov rbx, qword ptr [rbp - 0x180]
    rbx = v5218;

    // 0x14182da70: or rsi, qword ptr [rbp - 0x48]
    rsi = v6409;

    // 0x14182da74: imul rsi, rax
    rsi = v6393;

    // 0x14182daa4: mov r15, rax
    r15 = v6481;

    // 0x14182dad1: mov rax, r14
    rax = v6551;

    // 0x14182dad7: sub r8, rcx
    r8 = t54;

    // 0x14182dada: sub r8, rsi
    r8 = t55;

    // 0x14182dadd: imul rax, r12
    rax = v6555;

    // 0x14182dae1: add rax, r8
    rax = t56;

    // 0x14182dae4: mov r8, r10
    r8 = v6243;

    // 0x14182daf2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2796;

    // 0x14182dafe: mov rax, rbx
    rax = v6401;

    // 0x14182db46: mov r10, r9
    r10 = v5886;

    // 0x14182db67: mov rax, r14
    rax = v6551;

    // 0x14182db74: imul rax, r12
    rax = v6759;

    // 0x14182dbf9: mov rax, rcx
    rax = v6955;

    // 0x14182dc02: mov rdx, r14
    rdx = v6767;

    // 0x14182dc05: mov r14, r12
    r14 = v6175;

    // 0x14182dc08: imul rax, r12
    rax = v6959;

    // 0x14182dc0f: mov r9, r8
    r9 = v6591;

    // 0x14182dc49: mov r12, r10
    r12 = v6720;

    // 0x14182dc6a: mov rax, rcx
    rax = v6955;

    // 0x14182dc6d: mov r10, rcx
    r10 = v6955;

    // 0x14182dc76: mov rsi, rdx
    rsi = v6975;

    // 0x14182dc79: imul rax, r14
    rax = v7111;

    // 0x14182dcc7: mov r8, r11
    r8 = v7091;

    // 0x14182dccd: mov rax, r10
    rax = v7109;

    // 0x14182dcd6: imul rax, r14
    rax = v7255;

    // 0x14182dcda: mov r10, r14
    r10 = v6977;

    // 0x14182dd02: mov r14, rdx
    r14 = v7328;

    // 0x14182dd30: mov rcx, r11
    rcx = v7398;

    // 0x14182dd39: imul rcx, r10
    rcx = v7402;

    // 0x14182dd58: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2796;

    // 0x14182dd74: mov rdi, r11
    rdi = v7398;

    // 0x14182dd77: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4737;

    // 0x14182dd7b: imul rcx, rsi
    rcx = v7476;

    // 0x14182dd95: mov r14, r13
    r14 = v7512;

    // 0x14182ddbd: mov r8, rdi
    r8 = v7478;

    // 0x14182ddc3: imul r8, r10
    r8 = v7590;

    // 0x14182ddd3: mov r10, r9
    r10 = v6991;

    // 0x14182ddda: add rcx, rax
    rcx = v7626;

    // 0x14182ddfe: mov r8, rbx
    r8 = v7449;

    // 0x14182de29: add rcx, rdx
    rcx = v7707;

    // 0x14182de3d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2794;

    // 0x14182de44: xor rdx, rax
    rdx = v7738;

    // 0x14182de4b: mov rcx, rdx
    rcx = v7749;

    // 0x14182de52: mov rdi, rdx
    rdi = v7749;

    // 0x14182de6a: mov rax, qword ptr [rbp - 0x190]
    rax = v5680;

    // 0x14182de76: mov r14, r9
    r14 = v6991;

    // 0x14182de7f: mov r11, rax
    r11 = v7815;

    // 0x14182de8c: mov r10, qword ptr [rbp - 0x38]
    r10 = v5269;

    // 0x14182de90: xor r10, r9
    r10 = v7824;

    // 0x14182de97: mov rcx, r10
    rcx = v7835;

    // 0x14182de9e: mov rax, r10
    rax = v7835;

    // 0x14182deab: mov rbx, r11
    rbx = v7864;

    // 0x14182debd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4524;

    // 0x14182dedb: imul rcx, rsi
    rcx = v7924;

    // 0x14182defa: add rsi, rcx
    rsi = v7932;

    // 0x14182df0a: mov r14, qword ptr [rbp - 0x60]
    r14 = v3291;

    // 0x14182df0e: mov r11, r14
    r11 = v7988;

    // 0x14182df11: xor r11, r9
    r11 = t57;

    // 0x14182df14: imul r11, r9
    r11 = t58;

    // 0x14182df18: mov rcx, r11
    rcx = v7999;

    // 0x14182df1b: shr rcx, 0x3c
    rcx = t59;

    // 0x14182df1f: mov rdx, r11
    rdx = v7999;

    // 0x14182df22: shr rdx, 0x20
    rdx = t60;

    // 0x14182df26: shr rdx, cl
    rdx = t61;

    // 0x14182df36: xor rdx, r11
    rdx = t62;

    // 0x14182df39: imul rdx, r9
    rdx = t63;

    // 0x14182df47: mov r9, r14
    r9 = v7988;

    // 0x14182df4a: mov rdi, r14
    rdi = v7988;

    // 0x14182df4d: xor r9, rax
    r9 = t64;

    // 0x14182df50: imul r9, rax
    r9 = t65;

    // 0x14182df54: mov rcx, r9
    rcx = v8062;

    // 0x14182df57: shr rcx, 0x3c
    rcx = t66;

    // 0x14182df5b: mov r14, r9
    r14 = v8062;

    // 0x14182df5e: shr r14, 0x20
    r14 = t67;

    // 0x14182df62: shr r14, cl
    r14 = t68;

    // 0x14182df65: xor r14, r9
    r14 = t69;

    // 0x14182df68: imul r14, rax
    r14 = t70;

    // 0x14182df70: xor rdx, r14
    rdx = t71;

    // 0x14182df80: xor rax, rdx
    rax = t72;

    // 0x14182df8a: sete r11b
    r11 = t73;

    // 0x14182df98: mov r9, rdi
    r9 = v8053;

    // 0x14182df9b: xor r9, rdx
    r9 = t74;

    // 0x14182df9e: imul r9, rdx
    r9 = t75;

    // 0x14182dfa2: mov rcx, r9
    rcx = v8153;

    // 0x14182dfa5: shr rcx, 0x3c
    rcx = t76;

    // 0x14182dfa9: mov r12, r9
    r12 = v8153;

    // 0x14182dfac: shr r12, 0x20
    r12 = t77;

    // 0x14182dfb0: shr r12, cl
    r12 = t78;

    // 0x14182dfb3: xor r12, r9
    r12 = t79;

    // 0x14182dfb6: imul r12, rdx
    r12 = t80;

    // 0x14182dfba: xor r12, r14
    r12 = t81;

    // 0x14182dfca: xor rax, r12
    rax = t82;

    // 0x14182dfd4: sete r15b
    r15 = t83;

    // 0x14182dfe2: mov r12, rdi
    r12 = v8053;

    // 0x14182dfe5: xor r12, r9
    r12 = t84;

    // 0x14182dfe8: imul r12, r9
    r12 = t85;

    // 0x14182dfec: mov rcx, r12
    rcx = v8240;

    // 0x14182dfef: shr rcx, 0x3c
    rcx = t86;

    // 0x14182dff3: mov r13, r12
    r13 = v8240;

    // 0x14182dff6: shr r13, 0x20
    r13 = t87;

    // 0x14182dffa: shr r13, cl
    r13 = t88;

    // 0x14182dffd: xor r13, r12
    r13 = t89;

    // 0x14182e000: imul r13, r9
    r13 = t90;

    // 0x14182e004: xor r13, r14
    r13 = t91;

    // 0x14182e013: xor r9, r13
    r9 = t92;

    // 0x14182e016: sete al
    rax = t93;

    // 0x14182e023: mov r13, rdi
    r13 = v8053;

    // 0x14182e026: xor r13, r12
    r13 = t94;

    // 0x14182e029: imul r13, r12
    r13 = t95;

    // 0x14182e02d: mov rcx, r13
    rcx = v8316;

    // 0x14182e030: shr rcx, 0x3c
    rcx = t96;

    // 0x14182e034: mov r8, r13
    r8 = v8316;

    // 0x14182e037: shr r8, 0x20
    r8 = t97;

    // 0x14182e03b: shr r8, cl
    r8 = t98;

    // 0x14182e03e: xor r8, r13
    r8 = t99;

    // 0x14182e041: imul r8, r12
    r8 = t100;

    // 0x14182e045: xor r8, r14
    r8 = t101;

    // 0x14182e04f: mov rcx, r8
    rcx = v8356;

    // 0x14182e052: sub rcx, rsi
    rcx = t102;

    // 0x14182e055: sub rcx, r10
    rcx = v8376;

    // 0x14182e062: add r13, rcx
    r13 = t103;

    // 0x14182e065: and eax, r15d
    rax = t104;

    // 0x14182e068: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2856;

    // 0x14182e07c: mov r15, qword ptr [rbp - 0x178]
    r15 = v3930;

    // 0x14182e083: xor r15, r14
    r15 = v8419;

    // 0x14182e08a: mov rcx, r15
    rcx = v8430;

    // 0x14182e091: mov r8, r15
    r8 = v8430;

    // 0x14182e0bb: mov rcx, r8
    rcx = v8477;

    // 0x14182e0c1: sub rcx, r10
    rcx = v8512;

    // 0x14182e0c4: sub rcx, r13
    rcx = v8520;

    // 0x14182e0de: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3419;

    // 0x14182e0e5: xor r15, r14
    r15 = v8546;

    // 0x14182e0ec: mov rcx, r15
    rcx = v8557;

    // 0x14182e0f3: mov r8, r15
    r8 = v8557;

    // 0x14182e112: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4301;

    // 0x14182e11d: mov rbx, rcx
    rbx = v8617;

    // 0x14182e124: mov rcx, r8
    rcx = v8597;

    // 0x14182e12a: sub rcx, r10
    rcx = v8643;

    // 0x14182e12d: sub rcx, r13
    rcx = v8651;

    // 0x14182e130: sub rcx, r11
    rcx = v8659;

    // 0x14182e147: add rsi, r10
    rsi = v8685;

    // 0x14182e14a: add rsi, r13
    rsi = v8693;

    // 0x14182e14d: add rsi, r11
    rsi = v8701;

    // 0x14182e15d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3786;

    // 0x14182e16c: add r8, r14
    r8 = v8719;

    // 0x14182e176: mov r10, qword ptr [rbp - 0x138]
    r10 = v3252;

    // 0x14182e17d: mov esi, r10d
    rsi = t105;

    // 0x14182e180: and esi, 0xb8c60808
    rsi = t106;

    // 0x14182e186: add rsi, rsi
    rsi = t107;

    // 0x14182e18e: add rcx, r10
    rcx = t108;

    // 0x14182e191: mov r11, r10
    r11 = v8770;

    // 0x14182e194: mov r10, rcx
    r10 = v8793;

    // 0x14182e197: sub rcx, rsi
    rcx = t109;

    // 0x14182e1a4: and r10, rsi
    r10 = t110;

    // 0x14182e1a7: and rcx, rsi
    rcx = t111;

    // 0x14182e1aa: mov rsi, r11
    rsi = v8801;

    // 0x14182e1ad: shr rsi, 0x22
    rsi = t112;

    // 0x14182e1b1: shr r11, 0x21
    r11 = t113;

    // 0x14182e1b5: and r11d, 0x3130f0b4
    r11 = t114;

    // 0x14182e1bc: mov r14, r10
    r14 = v8815;

    // 0x14182e1bf: shr r14, 3
    r14 = t115;

    // 0x14182e1c9: seta r15b
    r15 = t116;

    // 0x14182e1cd: or r15d, r11d
    r15 = t117;

    // 0x14182e1d7: adc esi, 0
    rsi = t118;

    // 0x14182e1da: sub esi, r15d
    rsi = t119;

    // 0x14182e1dd: add esi, 0x3898785a
    rsi = t120;

    // 0x14182e1e3: shl rsi, 0x22
    rsi = t121;

    // 0x14182e1e7: or rsi, rcx
    rsi = t122;

    // 0x14182e1ea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x14182e1ee: mov r15, rcx
    r15 = v8936;

    // 0x14182e1f1: add ecx, 0x1c
    rcx = t123;

    // 0x14182e1f4: mov r10, qword ptr [rbp - 0x48]
    r10 = v4737;

    // 0x14182e1f8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7948;

    // 0x14182e1fc: or r10, rdx
    r10 = v8949;

    // 0x14182e203: sub r15, rsi
    r15 = t124;

    // 0x14182e206: imul r10, r15
    r10 = v8971;

    // 0x14182e20f: and ecx, edi
    rcx = t125;

    // 0x14182e214: mov r14, qword ptr [rbp - 0x88]
    r14 = v3056;

    // 0x14182e21b: adc r14d, 0
    r14 = t126;

    // 0x14182e21f: mov r11d, r14d
    r11 = t126;

    // 0x14182e222: shl r14, 0x18
    r14 = t127;

    // 0x14182e226: or rcx, r14
    rcx = t128;

    // 0x14182e229: and r11d, edi
    r11 = t129;

    // 0x14182e237: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5774;

    // 0x14182e243: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5981;

    // 0x14182e24f: mov r14, qword ptr [rbp - 0x90]
    r14 = v3153;

    // 0x14182e256: adc r14w, 0
    r14 = t130;

    // 0x14182e25b: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v6189;

    // 0x14182e26d: movzx r11d, r14w
    r11 = t131;

    // 0x14182e271: shl r11, 0x30
    r11 = t132;

    // 0x14182e27f: and rcx, rdi
    rcx = t133;

    // 0x14182e282: or rcx, r11
    rcx = t134;

    // 0x14182e285: sub rcx, rsi
    rcx = t135;

    // 0x14182e288: sub rcx, r10
    rcx = t136;

    // 0x14182e28b: sub r15, r10
    r15 = t137;

    // 0x14182e28e: add r10, rsi
    r10 = t138;

    // 0x14182e296: add r10, rcx
    r10 = v9143;

    // 0x14182e299: sub r15, rcx
    r15 = v9135;

    // 0x14182e29c: mov r8, rbx
    r8 = v8628;

    // 0x14182e29f: or r8, r13
    r8 = v8729;

    // 0x14182e2a6: mov r13, r8
    r13 = v9173;

    // 0x14182e2a9: or r13, rax
    r13 = v8459;

    // 0x14182e2b0: add r15, r10
    r15 = v9155;

    // 0x14182e2d1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4181;

    // 0x14182e2ea: mov r11, rcx
    r11 = v9273;

    // 0x14182e300: mov r10, qword ptr [rbp - 0x120]
    r10 = v4543;

    // 0x14182e30a: or r9, qword ptr [rbp - 0x1b8]
    r9 = t139;

    // 0x14182e314: mov rbx, r10
    rbx = v9320;

    // 0x14182e31e: or r9, qword ptr [rbp - 0x1c0]
    r9 = t140;

    // 0x14182e325: setne al
    rax = t141;

    // 0x14182e328: mov rdx, qword ptr [rbp - 0x208]
    rdx = v5693;

    // 0x14182e335: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5453;

    // 0x14182e33e: mov r10, qword ptr [rbp - 0x150]
    r10 = v2826;

    // 0x14182e34a: or al, r10b
    rax = t142;

    // 0x14182e34d: movzx eax, al
    rax = t143;

    // 0x14182e350: and eax, ebx
    rax = t144;

    // 0x14182e355: and ecx, eax
    rcx = t145;

    // 0x14182e357: or ecx, r11d
    rcx = t145;

    // 0x14182e361: mov r11, qword ptr [rbp - 0x110]
    r11 = v3213;

    // 0x14182e368: mov r9, r11
    r9 = v9425;

    // 0x14182e36f: mov r14, qword ptr [rbp - 0x118]
    r14 = v3200;

    // 0x14182e376: mov rax, r14
    rax = v9433;

    // 0x14182e37c: mov rcx, rax
    rcx = v9437;

    // 0x14182e37f: mov rbx, rdx
    rbx = v9438;

    // 0x14182e382: add rbx, r9
    rbx = v9429;

    // 0x14182e3a4: add rdx, r9
    rdx = v9467;

    // 0x14182e3a7: add rdx, rbx
    rdx = v9456;

    // 0x14182e3aa: add rax, r14
    rax = v9433;

    // 0x14182e3be: mov rax, r10
    rax = v9362;

    // 0x14182e3c8: or rax, r13
    rax = v9525;

    // 0x14182e3cb: or rax, rdi
    rax = v9538;

    // 0x14182e3ce: or rax, qword ptr [rbp - 0xc8]
    rax = v9545;

    // 0x14182e3d5: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3226;

    // 0x14182e3dc: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v6335;

    // 0x14182e3e3: sub rdx, rcx
    rdx = t146;

    // 0x14182e3e6: imul rdx, rax
    rdx = v9563;

    // 0x14182e3ea: mov rdi, rax
    rdi = v9552;

    // 0x14182e3f4: add rdx, rcx
    rdx = t147;

    // 0x14182e3fe: mov rax, qword ptr [rbp - 0x148]
    rax = v3239;

    // 0x14182e405: sub rax, rcx
    rax = t148;

    // 0x14182e408: imul rax, rdi
    rax = v9609;

    // 0x14182e40c: add rax, rcx
    rax = t149;

    // 0x14182e416: mov r12, qword ptr [rbp - 0x138]
    r12 = v3252;

    // 0x14182e41d: mov rax, r12
    rax = v9640;

    // 0x14182e420: shr rax, 0x18
    rax = t150;

    // 0x14182e424: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3356;

    // 0x14182e42b: mov ecx, edx
    rcx = t151;

    // 0x14182e42d: and ecx, 0xfff
    rcx = t152;

    // 0x14182e433: shl ecx, 5
    rcx = t153;

    // 0x14182e436: mov edi, edx
    rdi = t154;

    // 0x14182e438: mov r14, rdx
    r14 = v9651;

    // 0x14182e43b: shl edi, 5
    rdi = t155;

    // 0x14182e43e: and edi, 0xfffe0000
    rdi = t156;

    // 0x14182e44b: lea edx, [rdi + rcx]
    rdx = t157;

    // 0x14182e44e: mov ebx, edx
    rbx = t157;

    // 0x14182e450: and edx, eax
    rdx = t158;

    // 0x14182e455: add eax, ecx
    rax = t159;

    // 0x14182e45e: add eax, edi
    rax = t160;

    // 0x14182e460: mov edi, eax
    rdi = t160;

    // 0x14182e462: sub eax, edx
    rax = t161;

    // 0x14182e464: mov rdx, rax
    rdx = v9756;

    // 0x14182e467: mov r11, rax
    r11 = v9756;

    // 0x14182e471: shl rdx, 0x18
    rdx = t162;

    // 0x14182e475: mov eax, r12d
    rax = t163;

    // 0x14182e478: and eax, 0xffffff
    rax = t164;

    // 0x14182e47d: or rax, rdx
    rax = t165;

    // 0x14182e480: mov r10, r12
    r10 = v9640;

    // 0x14182e483: sub r10, rsi
    r10 = t166;

    // 0x14182e486: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8953;

    // 0x14182e48a: imul rdx, r10
    rdx = v9806;

    // 0x14182e48e: add rsi, rdx
    rsi = t167;

    // 0x14182e491: mov r8d, r12d
    r8 = t168;

    // 0x14182e49a: and r8d, r9d
    r8 = t169;

    // 0x14182e4a4: and edi, r9d
    rdi = t170;

    // 0x14182e4a7: and ebx, 0xffffe0
    rbx = t171;

    // 0x14182e4ad: mov r15d, r11d
    r15 = t161;

    // 0x14182e4b0: and r15d, r9d
    r15 = t172;

    // 0x14182e4b7: mov r9, r12
    r9 = v9640;

    // 0x14182e4ba: shr r9, 0x30
    r9 = t173;

    // 0x14182e4c0: mov r12d, r9d
    r12 = t174;

    // 0x14182e4c3: adc r12w, 0
    r12 = t175;

    // 0x14182e4c8: mov r11, r14
    r11 = v9675;

    // 0x14182e4cb: shr r11, 0x18
    r11 = t176;

    // 0x14182e4cf: shl r11d, 5
    r11 = t177;

    // 0x14182e4d3: shr r14d, 0x13
    r14 = t178;

    // 0x14182e4d7: and r14d, 0x1f
    r14 = t179;

    // 0x14182e4db: or r14d, r11d
    r14 = t180;

    // 0x14182e4e0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6228;

    // 0x14182e4f0: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6438;

    // 0x14182e4fc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3317;

    // 0x14182e500: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v6423;

    // 0x14182e507: lea rcx, [r8 + rcx]
    rcx = t181;

    // 0x14182e50b: adc r14d, 0
    r14 = t182;

    // 0x14182e50f: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v6593;

    // 0x14182e520: add r12d, r14d
    r12 = t183;

    // 0x14182e523: and r14d, r9d
    r14 = t184;

    // 0x14182e529: sbb r12w, r14w
    r12 = t185;

    // 0x14182e534: movzx ecx, r12w
    rcx = t186;

    // 0x14182e53f: shl rcx, 0x30
    rcx = t187;

    // 0x14182e54d: and rax, rdi
    rax = t188;

    // 0x14182e550: sub rax, rsi
    rax = t189;

    // 0x14182e553: add rax, rcx
    rax = t190;

    // 0x14182e556: sub r10, rdx
    r10 = t191;

    // 0x14182e559: mov r15, qword ptr [rbp - 0x38]
    r15 = v7864;

    // 0x14182e561: add rsi, rax
    rsi = v9820;

    // 0x14182e564: sub r10, rax
    r10 = v10106;

    // 0x14182e56b: add r10, rsi
    r10 = v10120;

    // 0x14182e575: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4737;

    // 0x14182e579: mov rax, rdi
    rax = v10159;

    // 0x14182e57c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3265;

    // 0x14182e580: imul rax, rsi
    rax = v10163;

    // 0x14182e5c5: mov rax, r10
    rax = v10201;

    // 0x14182e5c8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7948;

    // 0x14182e5d0: add rcx, rax
    rcx = v10181;

    // 0x14182e5d3: sub rsi, rax
    rsi = v10209;

    // 0x14182e5d6: sub r10, rax
    r10 = v10201;

    // 0x14182e5d9: mov rax, r15
    rax = v10114;

    // 0x14182e5dc: or rax, qword ptr [rbp - 8]
    rax = v8459;

    // 0x14182e5eb: add rcx, rsi
    rcx = v10225;

    // 0x14182e5ee: sub r10, rsi
    r10 = v10241;

    // 0x14182e5f6: add r10, rcx
    r10 = v10273;

    // 0x14182e5fd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3291;

    // 0x14182e601: imul rdi, rdx
    rdi = v10312;

    // 0x14182e613: mov r13, qword ptr [rbp - 0x178]
    r13 = v3930;

    // 0x14182e628: imul r10, rdi
    r10 = t192;

    // 0x14182e62c: mov r8, r10
    r8 = v10330;

    // 0x14182e62f: sub r8, rdx
    r8 = t193;

    // 0x14182e632: add r8, rax
    r8 = v10336;

    // 0x14182e635: imul rdi, rsi
    rdi = t194;

    // 0x14182e639: add rdi, rdx
    rdi = t195;

    // 0x14182e63c: mov r14, r8
    r14 = v10344;

    // 0x14182e695: mov rax, rsi
    rax = v10483;

    // 0x14182e69c: or r9, rax
    r9 = v10487;

    // 0x14182e6c7: sub r10, r14
    r10 = v10330;

    // 0x14182e6ca: mov rcx, r10
    rcx = v10573;

    // 0x14182e6cd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3291;

    // 0x14182e6d1: sub rcx, rdx
    rcx = t196;

    // 0x14182e6d4: add rcx, r9
    rcx = v10585;

    // 0x14182e6dd: add rcx, rax
    rcx = v10593;

    // 0x14182e6e4: add r14, rcx
    r14 = v10624;

    // 0x14182e6e7: sub r10, rcx
    r10 = v10573;

    // 0x14182e6ea: add rdi, r14
    rdi = v10356;

    // 0x14182e6ed: sub r8, r14
    r8 = v10344;

    // 0x14182e6f0: mov rax, rdx
    rax = v10583;

    // 0x14182e6fd: imul rax, rcx
    rax = t197;

    // 0x14182e701: add rax, r10
    rax = t198;

    // 0x14182e709: add rdi, r10
    rdi = v10644;

    // 0x14182e70c: sub r8, r10
    r8 = v10652;

    // 0x14182e70f: sub rax, r10
    rax = v10668;

    // 0x14182e717: add rdi, r8
    rdi = v10680;

    // 0x14182e71a: sub rax, r8
    rax = v10696;

    // 0x14182e722: add rax, rdi
    rax = v10708;

    // 0x14182e733: mov r11, qword ptr [rbp - 0x10]
    r11 = v2796;

    // 0x14182e741: mov rbx, qword ptr [rbp - 0x250]
    rbx = v3304;

    // 0x14182e748: mov rdx, rbx
    rdx = v10775;

    // 0x14182e74b: and rdx, 0xffffffffffffff00
    rdx = t199;

    // 0x14182e752: sub rdx, rsi
    rdx = t200;

    // 0x14182e75f: add rdx, rcx
    rdx = t201;

    // 0x14182e765: add rdx, rax
    rdx = t202;

    // 0x14182e772: mov r14, qword ptr [rbp - 0x140]
    r14 = v2794;

    // 0x14182e779: mov r8, r14
    r8 = v10816;

    // 0x14182e77c: xor r8, rax
    r8 = v10814;

    // 0x14182e783: mov rcx, r8
    rcx = v10827;

    // 0x14182e78a: mov rdi, r8
    rdi = v10827;

    // 0x14182e7a1: mov r10, r14
    r10 = v10816;

    // 0x14182e7a4: mov r15, r14
    r15 = v10816;

    // 0x14182e7a7: xor r10, r9
    r10 = v10863;

    // 0x14182e7ae: mov rcx, r10
    rcx = v10876;

    // 0x14182e7b5: mov r8, r10
    r8 = v10876;

    // 0x14182e7bc: shr r8, cl
    r8 = v10891;

    // 0x14182e7d7: mov r9, r14
    r9 = v10816;

    // 0x14182e7da: xor r9, rax
    r9 = v10927;

    // 0x14182e7e1: mov rcx, r9
    rcx = v10938;

    // 0x14182e7e8: mov r10, r9
    r10 = v10938;

    // 0x14182e83a: movsd xmm1, qword ptr [rbp - 0x188]
    zmm1 = 0x0;

    // 0x14182e849: mov rax, qword ptr [rbp - 0x230]
    rax = v6789;

    // 0x14182e854: mov rax, qword ptr [rbp - 0x228]
    rax = v6993;

    // 0x14182e85f: mov rax, qword ptr [rbp - 0x220]
    rax = v7141;

    // 0x14182e86a: mov rax, qword ptr [rbp - 0x218]
    rax = v7285;

    // 0x14182e88d: mov r8, r14
    r8 = v10816;

    // 0x14182e890: xor r8, rax
    r8 = v11145;

    // 0x14182e897: mov rcx, r8
    rcx = v11156;

    // 0x14182e89e: mov rdx, r8
    rdx = v11156;

    // 0x14182e8b5: mov r9, r14
    r9 = v10816;

    // 0x14182e8b8: xor r9, r8
    r9 = v11192;

    // 0x14182e8bf: mov rcx, r9
    rcx = v11203;

    // 0x14182e8c6: mov r10, r9
    r10 = v11203;

    // 0x14182e8eb: add rdi, rsi
    rdi = v10751;

    // 0x14182e91e: add rsi, rdi
    rsi = v11263;

    // 0x14182e936: sub rbx, rsi
    rbx = t203;

    // 0x14182e939: sub rbx, r8
    rbx = v11338;

    // 0x14182e946: add rbx, rax
    rbx = t204;

    // 0x14182e95b: mov r9, r13
    r9 = v10322;

    // 0x14182e95e: xor r9, rax
    r9 = v11368;

    // 0x14182e965: mov rcx, r9
    rcx = v11379;

    // 0x14182e96c: mov rdi, r9
    rdi = v11379;

    // 0x14182e983: xor r13, r9
    r13 = v11415;

    // 0x14182e98a: mov rcx, r13
    rcx = v11424;

    // 0x14182e991: mov r10, r13
    r10 = v11424;

    // 0x14182e9bd: sub rcx, r8
    rcx = v11488;

    // 0x14182e9c0: sub rcx, rbx
    rcx = v11496;

    // 0x14182e9da: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3419;

    // 0x14182e9e1: mov r10, r14
    r10 = v11524;

    // 0x14182e9e4: xor r10, rdi
    r10 = v11522;

    // 0x14182e9eb: mov rcx, r10
    rcx = v11535;

    // 0x14182e9f2: mov r9, r10
    r9 = v11535;

    // 0x14182e9f9: shr r9, cl
    r9 = v11550;

    // 0x14182ea09: xor r14, r10
    r14 = v11571;

    // 0x14182ea10: mov rcx, r14
    rcx = v11580;

    // 0x14182ea17: mov r11, r14
    r11 = v11580;

    // 0x14182ea48: sub rcx, r8
    rcx = v11648;

    // 0x14182ea4b: sub rcx, rbx
    rcx = v11656;

    // 0x14182ea4e: sub rcx, rax
    rcx = v11664;

    // 0x14182ea5e: add r8, rsi
    r8 = v11308;

    // 0x14182ea61: add r8, rbx
    r8 = v11690;

    // 0x14182ea64: add r8, rax
    r8 = v11698;

    // 0x14182ea79: add rax, rdx
    rax = v11724;

    // 0x14182ea80: mov rax, qword ptr [rbp - 0x68]
    rax = v3317;

    // 0x14182ea84: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3226;

    // 0x14182ea8b: sub rax, rcx
    rax = t205;

    // 0x14182ea8e: imul rax, qword ptr [rbp - 0x150]
    rax = v11751;

    // 0x14182ea96: add rax, rcx
    rax = t206;

    // 0x14182ea9d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9320;

    // 0x14182eaa4: mov rcx, rsi
    rcx = v11782;

    // 0x14182eaa7: mov r14, qword ptr [rbp - 0x258]
    r14 = v3330;

    // 0x14182eabc: mov rax, rsi
    rax = v11788;

    // 0x14182eac2: mov rdi, rax
    rdi = v11796;

    // 0x14182eacf: mov r8, rsi
    r8 = v11788;

    // 0x14182ead2: mov rax, rsi
    rax = v11788;

    // 0x14182ead9: add rdx, r8
    rdx = v11809;

    // 0x14182eadc: mov r11, qword ptr [rbp - 0x260]
    r11 = v3343;

    // 0x14182eae7: mov rsi, rcx
    rsi = v11823;

    // 0x14182eaee: add rsi, rdx
    rsi = v11813;

    // 0x14182eaf1: add rdi, r14
    rdi = v11786;

    // 0x14182eb00: mov r9, qword ptr [rbp - 0x190]
    r9 = v5680;

    // 0x14182eb29: mov r8, rax
    r8 = v11890;

    // 0x14182eb2c: add rdx, r10
    rdx = v11884;

    // 0x14182eb33: add rcx, rdx
    rcx = v11897;

    // 0x14182eb36: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6822;

    // 0x14182eb3d: sub rdx, r14
    rdx = v11917;

    // 0x14182eb40: mov rax, qword ptr [rbp - 0x188]
    rax = v6841;

    // 0x14182eb47: sbb rax, r11
    rax = v11927;

    // 0x14182eb4a: add rdx, r8
    rdx = v11919;

    // 0x14182eb58: add rdi, rdx
    rdi = v11957;

    // 0x14182eb5e: mov r9, qword ptr [rbp - 0x240]
    r9 = v7432;

    // 0x14182eb6e: sub r8, rdx
    r8 = v11895;

    // 0x14182eb71: sbb rcx, rax
    rcx = v11909;

    // 0x14182eb74: mov r13, rcx
    r13 = v12008;

    // 0x14182eb77: mov rax, qword ptr [rbp - 8]
    rax = v8459;

    // 0x14182eb7f: mov r10, r8
    r10 = v12000;

    // 0x14182eb86: add rdi, r10
    rdi = v12026;

    // 0x14182eb90: mov rax, r14
    rax = v11786;

    // 0x14182eb96: add rdx, rbx
    rdx = v12046;

    // 0x14182eb9d: add r11, rdx
    r11 = v12057;

    // 0x14182eba0: add rax, r8
    rax = v12000;

    // 0x14182eba6: sub rax, r10
    rax = v12077;

    // 0x14182eba9: sbb r11, r13
    r11 = v12085;

    // 0x14182ebac: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9273;

    // 0x14182ebbb: add rax, rdi
    rax = v12030;

    // 0x14182ebc1: mov r10, qword ptr [rbp - 0x198]
    r10 = v3356;

    // 0x14182ebc8: mov r14, r15
    r14 = v10867;

    // 0x14182ebcb: sub r10, r15
    r10 = v12135;

    // 0x14182ebce: mov r13, qword ptr [rbp - 0x28]
    r13 = v8953;

    // 0x14182ebd2: mov rcx, r13
    rcx = v12147;

    // 0x14182ebd5: imul rcx, r10
    rcx = v12139;

    // 0x14182ebd9: add r14, rcx
    r14 = v12151;

    // 0x14182ebdc: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3252;

    // 0x14182ebe3: mov edx, esi
    rdx = t207;

    // 0x14182ebe5: and edx, 0xd4f4d
    rdx = t208;

    // 0x14182ebeb: add edx, edx
    rdx = t209;

    // 0x14182ebed: neg edx
    rdx = t210;

    // 0x14182ebef: add edx, esi
    rdx = t211;

    // 0x14182ebf1: add edx, 0xff8d4f4d
    rdx = t212;

    // 0x14182ebf7: lea edi, [rsi - 0x72b0b3]
    rdi = t213;

    // 0x14182ec02: and edi, esi
    rdi = t214;

    // 0x14182ec04: and edx, esi
    rdx = t215;

    // 0x14182ec0c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9834;

    // 0x14182ec15: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9686;

    // 0x14182ec1c: adc r15d, dword ptr [rbp - 0x100]
    r15 = t216;

    // 0x14182ec23: sub r15d, dword ptr [rbp - 0x18]
    r15 = t217;

    // 0x14182ec2b: seta sil
    rsi = t218;

    // 0x14182ec39: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7640;

    // 0x14182ec40: mov r9, qword ptr [rbp - 0x248]
    r9 = v7719;

    // 0x14182ec4b: mov rdi, rbx
    rdi = v12235;

    // 0x14182ec4e: shr edi, 0x17
    rdi = t219;

    // 0x14182ec51: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9756;

    // 0x14182ec58: lea ebx, [rdi + r8*2]
    rbx = t220;

    // 0x14182ec5c: and ebx, 0xff9d34af
    rbx = t221;

    // 0x14182ec62: mov r8, r15
    r8 = v12257;

    // 0x14182ec65: add r8d, 0xffce9a57
    r8 = t222;

    // 0x14182ec6c: mov edi, r8d
    rdi = t222;

    // 0x14182ec6f: and edi, r12d
    rdi = t223;

    // 0x14182ec72: sub r8d, esi
    r8 = t224;

    // 0x14182ec75: sub r8d, ebx
    r8 = t225;

    // 0x14182ec78: and r12d, r8d
    r12 = t226;

    // 0x14182ec7b: shl r8, 0x18
    r8 = t227;

    // 0x14182ec7f: or rdx, r8
    rdx = t228;

    // 0x14182ec88: seta r8b
    r8 = t229;

    // 0x14182ec8c: add ebx, esi
    rbx = t230;

    // 0x14182ec8e: neg ebx
    rbx = t231;

    // 0x14182ec99: sete r9b
    r9 = t232;

    // 0x14182ec9d: and r9d, esi
    r9 = t233;

    // 0x14182eca0: or r9d, r8d
    r9 = t234;

    // 0x14182eca3: mov ebx, dword ptr [rbp - 0x14]
    rbx = t172;

    // 0x14182eca6: mov esi, ebx
    rsi = t172;

    // 0x14182eca8: shr esi, 0x17
    rsi = t235;

    // 0x14182ecab: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10040;

    // 0x14182ecb2: lea esi, [rsi + r8*2]
    rsi = t236;

    // 0x14182ecb6: and esi, 0x6821
    rsi = t237;

    // 0x14182ecbc: add esi, r9d
    rsi = t238;

    // 0x14182ecc1: mov r12, qword ptr [rbp - 0x268]
    r12 = v2673;

    // 0x14182ecc8: mov r9, qword ptr [rbp - 0x210]
    r9 = v8751;

    // 0x14182ecd3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9204;

    // 0x14182ecdf: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9506;

    // 0x14182eceb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9487;

    // 0x14182ecf7: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9588;

    // 0x14182ed03: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9621;

    // 0x14182ed0f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10140;

    // 0x14182ed1e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10293;

    // 0x14182ed2a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10728;

    // 0x14182ed36: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11728;

    // 0x14182ed42: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11763;

    // 0x14182ed5e: mov rax, qword ptr [rbp - 0x108]
    rax = v10061;

    // 0x14182ed65: adc ax, 0
    rax = t239;

    // 0x14182ed69: sub eax, esi
    rax = t240;

    // 0x14182ed75: and rdx, rsi
    rdx = t241;

    // 0x14182ed78: add eax, 0x3410
    rax = t242;

    // 0x14182ed7d: shl rax, 0x30
    rax = t243;

    // 0x14182ed81: sub rdx, r14
    rdx = t244;

    // 0x14182ed84: add rdx, rax
    rdx = t245;

    // 0x14182ed87: mov rax, r10
    rax = v12139;

    // 0x14182ed8d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7864;

    // 0x14182ed95: add r14, rdx
    r14 = v12155;

    // 0x14182ed98: sub rax, rdx
    rax = v12721;

    // 0x14182eda3: add rax, r14
    rax = v12735;

    // 0x14182edae: mov rdi, qword ptr [rbp - 0x270]
    rdi = v3382;

    // 0x14182edb5: mov rsi, rdi
    rsi = v12774;

    // 0x14182edb8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9407;

    // 0x14182edc3: mov r8, qword ptr [rbp - 0x278]
    r8 = v3369;

    // 0x14182edca: mov rax, r8
    rax = v12784;

    // 0x14182edd0: mov rcx, rdx
    rcx = v12789;

    // 0x14182edd3: add rcx, rsi
    rcx = v12780;

    // 0x14182edf5: add rdx, rsi
    rdx = v12811;

    // 0x14182edf8: add rdx, rcx
    rdx = v12805;

    // 0x14182edfb: add rax, r8
    rax = v12784;

    // 0x14182ee1b: mov rax, qword ptr [rbp - 0x128]
    rax = v7904;

    // 0x14182ee2a: add rcx, rax
    rcx = v12876;

    // 0x14182ee2d: mov rdx, qword ptr [rbp - 0x238]
    rdx = v8356;

    // 0x14182ee34: sub rdx, rcx
    rdx = t246;

    // 0x14182ee41: add rax, rdx
    rax = t247;

    // 0x14182ee44: mov r8, qword ptr [rbp - 8]
    r8 = v8459;

    // 0x14182ee4c: add rax, rcx
    rax = v12890;

    // 0x14182ee4f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8477;

    // 0x14182ee6b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8597;

    // 0x14182ee75: sub rdx, rcx
    rdx = v12958;

    // 0x14182ee78: mov rsi, rdx
    rsi = v12966;

    // 0x14182ee94: add rax, rcx
    rax = v12990;

    // 0x14182eea4: add rcx, rdx
    rcx = v13008;

    // 0x14182eec0: mov rsi, r13
    rsi = v12147;

    // 0x14182eec3: imul rdi, r13
    rdi = v13037;

    // 0x14182eed8: sub rdi, rax
    rdi = v13047;

    // 0x14182eef6: imul rsi, rdx
    rsi = v13087;

    // 0x14182eefa: sub rdi, rcx
    rdi = v13065;

    // 0x14182ef0c: add rsi, rax
    rsi = v13113;

    // 0x14182ef0f: add rsi, rcx
    rsi = v13121;

    // 0x14182ef12: add rsi, rdi
    rsi = v13129;

    // 0x14182ef2c: pop rbp
    rbp = v2057;

    // 0x14086c164: mov rbp, rsp
    rbp = v13176;

    // 0x14086c16e: mov rax, qword ptr [r12]
    rax = v12494;

    // 0x14086c179: mov rax, qword ptr [r12 + 8]
    rax = v12507;

    // 0x14086c185: mov rax, qword ptr [r12 + 0x18]
    rax = v12520;

    // 0x14086c191: mov rax, qword ptr [r12 + 0x10]
    rax = v12533;

    // 0x14086c19d: mov r15, qword ptr [r12 + 0x50]
    r15 = v12559;

    // 0x14086c1a9: mov r11, qword ptr [r12 + 0xa8]
    r11 = v12585;

    // 0x14086c1b1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v13016;

    // 0x14086c1d2: mov rcx, r11
    rcx = v13263;

    // 0x14086c1f5: mov r14, qword ptr [r12 + 0x88]
    r14 = v12572;

    // 0x14086c208: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14086c217: mov rax, qword ptr [r12 + 0xe8]
    rax = v12598;

    // 0x14086c226: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14086c235: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14086c23d: mov r10, qword ptr [r12 + 0x120]
    r10 = v12611;

    // 0x14086c24c: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14086c25b: mov r8, qword ptr [r12 + 0x158]
    r8 = v12624;

    // 0x14086c26a: mov rdi, qword ptr [r12 + 0x168]
    rdi = v12127;

    // 0x14086c279: mov rdi, qword ptr [r12 + 0x160]
    rdi = v12119;

    // 0x14086c288: mov rdi, qword ptr [r12 + 0x170]
    rdi = v12755;

    // 0x14086c294: mov rdi, qword ptr [r12 + 0x180]
    rdi = v12844;

    // 0x14086c2a3: mov rdi, qword ptr [r12 + 0x178]
    rdi = v12836;

    // 0x14086c37c: mov r9, rsi
    r9 = v13265;

    // 0x14086c37f: mov rcx, r11
    rcx = v13263;

    // 0x14086c38c: mov rax, rdi
    rax = v13732;

    // 0x14086c3df: mov r15, rsi
    r15 = v13785;

    // 0x14086c411: mov rax, rsi
    rax = v13785;

    // 0x14086c424: mov r13, rax
    r13 = v13894;

    // 0x14086c450: mov rcx, rsi
    rcx = v13785;

    // 0x14086c46d: btr r8, 0x3f
    r8 = v13961;

    // 0x14086c472: or r8, rax
    r8 = v14024;

    // 0x14086c4cb: add rdi, r11
    rdi = v14116;

    // 0x14086c4ef: mov r9, qword ptr [rbp - 0x28]
    r9 = v13813;

    // 0x14086c53b: mov r14, qword ptr [rbp - 0x18]
    r14 = v13977;

    // 0x14086c549: btr rdi, 0x3f
    rdi = v14257;

    // 0x14086c54e: or rdi, rax
    rdi = v14307;

    // 0x14086c57b: mov rdx, r9
    rdx = v14182;

    // 0x14086c594: mov r9, r13
    r9 = v13920;

    // 0x14086c5be: mov r13, r14
    r13 = v14288;

    // 0x14086c5cb: btr r10, 0x3f
    r10 = v14444;

    // 0x14086c5d0: or r10, rax
    r10 = v14487;

    // 0x14086c5dd: mov r14, qword ptr [rbp - 0x38]
    r14 = v13284;

    // 0x14086c64a: btr r11, 0x3f
    r11 = v14596;

    // 0x14086c64f: or r11, rax
    r11 = v14663;

    // 0x14086c659: mov rax, rdi
    rax = v14672;

    // 0x14086c678: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v13355;

    // 0x14086c67f: mov r8, rbx
    r8 = v14703;

    // 0x14086c682: and r8, r10
    r8 = t248;

    // 0x14086c689: lea rax, [rbx + 0x1f]
    rax = t249;

    // 0x14086c68d: and rax, r10
    rax = t250;

    // 0x14086c690: mov r9, rbx
    r9 = v14703;

    // 0x14086c693: shr r9, 0x23
    r9 = t251;

    // 0x14086c69a: mov ecx, r9d
    rcx = t252;

    // 0x14086c69d: adc ecx, 0
    rcx = t253;

    // 0x14086c6a0: shl rcx, 0x23
    rcx = t254;

    // 0x14086c6a4: sub rax, rdi
    rax = t255;

    // 0x14086c6a7: add rax, rcx
    rax = t256;

    // 0x14086c6b5: mov r11, r13
    r11 = v14790;

    // 0x14086c6bb: lea r8, [rbx + 0x1e]
    r8 = t257;

    // 0x14086c6bf: and r8, r10
    r8 = t258;

    // 0x14086c6c6: mov ecx, r9d
    rcx = t259;

    // 0x14086c6c9: adc ecx, 0
    rcx = t260;

    // 0x14086c6cc: shl rcx, 0x23
    rcx = t261;

    // 0x14086c6d0: sub r8, r13
    r8 = t262;

    // 0x14086c6d3: add r8, rcx
    r8 = t263;

    // 0x14086c6da: mov r13, rdi
    r13 = v14672;

    // 0x14086c6e7: mov r10, rax
    r10 = v14854;

    // 0x14086c6ea: mov rsi, rax
    rsi = v14854;

    // 0x14086c6f4: mov rcx, r10
    rcx = v14871;

    // 0x14086c6fb: mov rax, r10
    rax = v14871;

    // 0x14086c712: mov r15, rsi
    r15 = v14862;

    // 0x14086c71c: mov rcx, r15
    rcx = v14918;

    // 0x14086c72a: mov rdi, r15
    rdi = v14918;

    // 0x14086c764: mov rdx, rsi
    rdx = v14862;

    // 0x14086c76e: mov rcx, rdx
    rcx = v15019;

    // 0x14086c775: mov r10, rdx
    r10 = v15019;

    // 0x14086c789: mov r12, rdi
    r12 = v14969;

    // 0x14086c7b1: mov rdx, rsi
    rdx = v14862;

    // 0x14086c7b4: mov r14, rsi
    r14 = v14862;

    // 0x14086c7be: mov rcx, rdx
    rcx = v15122;

    // 0x14086c7c5: mov r10, rdx
    r10 = v15122;

    // 0x14086c806: add r8, r11
    r8 = v14794;

    // 0x14086c809: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13284;

    // 0x14086c816: lea rsi, [rbx + 0x1d]
    rsi = t264;

    // 0x14086c824: and rsi, rcx
    rsi = t265;

    // 0x14086c82b: mov r8d, r9d
    r8 = t266;

    // 0x14086c82e: adc r8d, 0
    r8 = t267;

    // 0x14086c832: shl r8, 0x23
    r8 = t268;

    // 0x14086c855: mov r15, rdx
    r15 = v15295;

    // 0x14086c85f: mov rcx, r15
    rcx = v15324;

    // 0x14086c866: mov rax, r15
    rax = v15324;

    // 0x14086c870: or r8, rsi
    r8 = t269;

    // 0x14086c884: mov r15, rdx
    r15 = v15295;

    // 0x14086c88e: mov rcx, r15
    rcx = v15382;

    // 0x14086c895: mov r10, r15
    r10 = v15382;

    // 0x14086c8c0: mov r11, rdx
    r11 = v15295;

    // 0x14086c8ca: mov rcx, r11
    rcx = v15449;

    // 0x14086c8d1: mov r15, r11
    r15 = v15449;

    // 0x14086c903: mov rcx, rdx
    rcx = v15514;

    // 0x14086c90a: mov r15, rdx
    r15 = v15514;

    // 0x14086c935: sub rdx, r8
    rdx = t270;

    // 0x14086c938: sub r8, r13
    r8 = t271;

    // 0x14086c944: imul rsi, rdx
    rsi = v15579;

    // 0x14086c948: add rsi, r8
    rsi = t272;

    // 0x14086c960: mov rax, qword ptr [rbp - 0xd8]
    rax = v13785;

    // 0x14086c97b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13813;

    // 0x14086c981: mov rdx, rcx
    rdx = v15674;

    // 0x14086c998: mov r13, qword ptr [rbp - 0x10]
    r13 = v13920;

    // 0x14086c9c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13977;

    // 0x14086c9cd: btr r8, 0x3f
    r8 = v15754;

    // 0x14086c9d2: or r8, rax
    r8 = v15796;

    // 0x14086c9d5: lea rax, [rbx + 0x1128]
    rax = t273;

    // 0x14086c9e6: and rax, rcx
    rax = t274;

    // 0x14086c9ed: adc r9d, 0
    r9 = t275;

    // 0x14086c9f1: shl r9, 0x23
    r9 = t276;

    // 0x14086c9f5: or r9, rax
    r9 = t277;

    // 0x14086ca16: mov r10, rax
    r10 = v15884;

    // 0x14086ca20: mov rcx, r10
    rcx = v15902;

    // 0x14086ca27: mov r11, r10
    r11 = v15902;

    // 0x14086ca2e: shr r11, cl
    r11 = v15917;

    // 0x14086ca3b: mov r14, rax
    r14 = v15884;

    // 0x14086ca45: mov rcx, r14
    rcx = v15942;

    // 0x14086ca4c: mov r15, r14
    r15 = v15942;

    // 0x14086ca7e: mov rbx, rax
    rbx = v15884;

    // 0x14086ca88: mov rcx, rbx
    rcx = v16020;

    // 0x14086ca8f: mov r14, rbx
    r14 = v16020;

    // 0x14086cac4: mov rcx, rax
    rcx = v16092;

    // 0x14086cacb: mov rbx, rax
    rbx = v16092;

    // 0x14086caf3: sub r10, r9
    r10 = t278;

    // 0x14086cb00: imul r10, r14
    r10 = v16150;

    // 0x14086cb04: sub r9, r8
    r9 = t279;

    // 0x14086cb07: add r9, r10
    r9 = t280;

    // 0x14086cb17: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13785;

    // 0x14086cb30: mov rax, qword ptr [rbp - 0x28]
    rax = v13813;

    // 0x14086cb37: mov r8, rsi
    r8 = v16234;

    // 0x14086cb7f: btr rdi, 0x3f
    rdi = v16306;

    // 0x14086cb84: or rdi, rcx
    rdi = v16346;

    // 0x14086cb87: mov rcx, r10
    rcx = v16198;

    // 0x14086cba1: mov r11, r10
    r11 = v16198;

    // 0x14086cba4: mov r8, r10
    r8 = v16198;

    // 0x14086cbc0: mov rbx, r8
    rbx = v16377;

    // 0x14086cbc3: mov r15, r8
    r15 = v16377;

    // 0x14086cbc6: xor rbx, r10
    rbx = v16409;

    // 0x14086cbcd: mov rcx, rbx
    rcx = v16422;

    // 0x14086cbd4: mov r8, rbx
    r8 = v16422;

    // 0x14086cbde: or r11, rsi
    r11 = v16368;

    // 0x14086cbf2: mov r10, r15
    r10 = v16413;

    // 0x14086cbf5: xor r10, rsi
    r10 = v16469;

    // 0x14086cbfc: mov rcx, r10
    rcx = v16480;

    // 0x14086cc03: mov rax, r10
    rax = v16480;

    // 0x14086cc0a: shr rax, cl
    rax = v16495;

    // 0x14086cc43: mov r8, r15
    r8 = v16413;

    // 0x14086cc4d: xor r8, rsi
    r8 = v16567;

    // 0x14086cc54: mov rcx, r8
    rcx = v16589;

    // 0x14086cc5b: mov rbx, r8
    rbx = v16589;

    // 0x14086cc96: mov r8, r15
    r8 = v16413;

    // 0x14086cc99: xor r8, rdx
    r8 = v16673;

    // 0x14086cca0: mov rcx, r8
    rcx = v16684;

    // 0x14086cca7: mov rbx, r8
    rbx = v16684;

    // 0x14086ccdf: or r8, r14
    r8 = v16763;

    // 0x14086cce2: imul r10, r8
    r10 = v16522;

    // 0x14086ccec: mov r13, qword ptr [rbp - 0x38]
    r13 = v13284;

    // 0x14086cd0f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13813;

    // 0x14086cd15: mov rsi, rdx
    rsi = v16837;

    // 0x14086cd5b: btr rax, 0x3f
    rax = v16915;

    // 0x14086cd60: or rax, rcx
    rax = v16955;

    // 0x14086cd63: mov rcx, rdi
    rcx = v16803;

    // 0x14086cd7d: mov rdx, rdi
    rdx = v16803;

    // 0x14086cd94: mov r10, rdx
    r10 = v16984;

    // 0x14086cd97: xor r10, r9
    r10 = v17009;

    // 0x14086cd9e: mov rcx, r10
    rcx = v17020;

    // 0x14086cda5: mov r11, r10
    r11 = v17020;

    // 0x14086cdb3: or rdi, rsi
    rdi = v16977;

    // 0x14086cdc7: mov r9, rdx
    r9 = v16984;

    // 0x14086cdca: xor r9, rsi
    r9 = v17074;

    // 0x14086cdd1: mov rcx, r9
    rcx = v17085;

    // 0x14086cdd8: mov r10, r9
    r10 = v17085;

    // 0x14086ce18: mov r9, rdx
    r9 = v16984;

    // 0x14086ce22: xor r9, rsi
    r9 = v17170;

    // 0x14086ce29: mov rcx, r9
    rcx = v17192;

    // 0x14086ce30: mov r10, r9
    r10 = v17192;

    // 0x14086ce44: mov r14, r11
    r14 = v17070;

    // 0x14086ce6e: mov r9, rdx
    r9 = v16984;

    // 0x14086ce71: xor r9, rsi
    r9 = v17280;

    // 0x14086ce78: mov rcx, r9
    rcx = v17291;

    // 0x14086ce7f: mov r10, r9
    r10 = v17291;

    // 0x14086ceb8: imul rcx, r15
    rcx = v17127;

    // 0x14086cecc: mov r14, qword ptr [rbp - 0x30]
    r14 = v13448;

    // 0x14086ced0: mov r9, r14
    r9 = v17406;

    // 0x14086ced3: xor r9, rsi
    r9 = t281;

    // 0x14086ced6: imul r9, rsi
    r9 = t282;

    // 0x14086ceda: mov rcx, r9
    rcx = v17417;

    // 0x14086cedd: shr rcx, 0x3c
    rcx = t283;

    // 0x14086cee1: mov r8, r9
    r8 = v17417;

    // 0x14086cee4: shr r8, 0x20
    r8 = t284;

    // 0x14086cee8: shr r8, cl
    r8 = t285;

    // 0x14086cef5: mov r11, r14
    r11 = v17406;

    // 0x14086cef8: xor r11, r10
    r11 = t286;

    // 0x14086cefb: imul r11, r10
    r11 = t287;

    // 0x14086ceff: mov rcx, r11
    rcx = v17457;

    // 0x14086cf02: shr rcx, 0x3c
    rcx = t288;

    // 0x14086cf06: mov rbx, r11
    rbx = v17457;

    // 0x14086cf09: shr rbx, 0x20
    rbx = t289;

    // 0x14086cf0d: shr rbx, cl
    rbx = t290;

    // 0x14086cf10: xor r8, r9
    r8 = t291;

    // 0x14086cf13: imul r8, rsi
    r8 = t292;

    // 0x14086cf17: xor rbx, r11
    rbx = t293;

    // 0x14086cf1a: imul rbx, r10
    rbx = t294;

    // 0x14086cf1e: xor rbx, r8
    rbx = t295;

    // 0x14086cf2b: add r9, rbx
    r9 = t296;

    // 0x14086cf38: mov r10, r14
    r10 = v17406;

    // 0x14086cf3b: xor r10, rsi
    r10 = t297;

    // 0x14086cf3e: imul r10, rsi
    r10 = t298;

    // 0x14086cf42: mov rcx, r10
    rcx = v17536;

    // 0x14086cf45: shr rcx, 0x3c
    rcx = t299;

    // 0x14086cf49: mov r11, r10
    r11 = v17536;

    // 0x14086cf4c: shr r11, 0x20
    r11 = t300;

    // 0x14086cf50: shr r11, cl
    r11 = t301;

    // 0x14086cf53: xor r11, r10
    r11 = t302;

    // 0x14086cf56: imul r11, rsi
    r11 = t303;

    // 0x14086cf5a: xor r11, r8
    r11 = t304;

    // 0x14086cf67: xor r10, r11
    r10 = t305;

    // 0x14086cf74: mov r11, r14
    r11 = v17406;

    // 0x14086cf77: xor r11, rsi
    r11 = t306;

    // 0x14086cf7a: imul r11, rsi
    r11 = t307;

    // 0x14086cf7e: mov rcx, r11
    rcx = v17603;

    // 0x14086cf81: shr rcx, 0x3c
    rcx = t308;

    // 0x14086cf85: mov rbx, r11
    rbx = v17603;

    // 0x14086cf88: shr rbx, 0x20
    rbx = t309;

    // 0x14086cf8c: shr rbx, cl
    rbx = t310;

    // 0x14086cf8f: xor rbx, r11
    rbx = t311;

    // 0x14086cf92: imul rbx, rsi
    rbx = t312;

    // 0x14086cf96: xor rbx, r8
    rbx = t313;

    // 0x14086cfa3: xor rcx, rbx
    rcx = t314;

    // 0x14086cfac: or rcx, r10
    rcx = t315;

    // 0x14086cfaf: sete sil
    rsi = t316;

    // 0x14086cfbd: mov rbx, r14
    rbx = v17406;

    // 0x14086cfc0: xor rbx, r10
    rbx = t317;

    // 0x14086cfc3: imul rbx, r10
    rbx = t318;

    // 0x14086cfc7: mov rcx, rbx
    rcx = v17690;

    // 0x14086cfca: shr rcx, 0x3c
    rcx = t319;

    // 0x14086cfce: mov r11, rbx
    r11 = v17690;

    // 0x14086cfd1: shr r11, 0x20
    r11 = t320;

    // 0x14086cfd5: shr r11, cl
    r11 = t321;

    // 0x14086cfd8: xor r11, rbx
    r11 = t322;

    // 0x14086cfdb: imul r11, r10
    r11 = t323;

    // 0x14086cfdf: xor r11, r8
    r11 = t324;

    // 0x14086cff4: sete cl
    rcx = t325;

    // 0x14086cff7: and ecx, esi
    rcx = t326;

    // 0x14086cff9: imul rcx, r9
    rcx = t327;

    // 0x14086cffd: mov r9, rcx
    r9 = v17759;

    // 0x14086d00a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15113;

    // 0x14086d018: mov rcx, r8
    rcx = v17776;

    // 0x14086d01f: mov r11, r8
    r11 = v17776;

    // 0x14086d034: mov r8, r11
    r8 = v17816;

    // 0x14086d04e: sub rsi, r9
    rsi = t328;

    // 0x14086d051: add rsi, 0x201ad
    rsi = t329;

    // 0x14086d06a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v13198;

    // 0x14086d071: add rcx, r9
    rcx = t330;

    // 0x14086d07b: add r9, rsi
    r9 = v17763;

    // 0x14086d07e: sub r8, r9
    r8 = t331;

    // 0x14086d081: mov r14, r9
    r14 = v17912;

    // 0x14086d087: mov r10, qword ptr [rbp - 0x20]
    r10 = v15849;

    // 0x14086d098: mov r15, r10
    r15 = v17934;

    // 0x14086d0a2: mov rcx, r15
    rcx = v17952;

    // 0x14086d0a9: mov rsi, r15
    rsi = v17952;

    // 0x14086d0bd: add rcx, r8
    rcx = t332;

    // 0x14086d0c0: mov r9, rcx
    r9 = v17983;

    // 0x14086d0d4: mov rbx, r10
    rbx = v17934;

    // 0x14086d0de: mov rcx, rbx
    rcx = v18015;

    // 0x14086d0e5: mov r15, rbx
    r15 = v18015;

    // 0x14086d0f6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15201;

    // 0x14086d101: mov r11, r13
    r11 = v16797;

    // 0x14086d12b: mov r15, r10
    r15 = v17934;

    // 0x14086d135: mov rcx, r15
    rcx = v18129;

    // 0x14086d13c: mov r12, r15
    r12 = v18129;

    // 0x14086d16e: mov r12, r10
    r12 = v17934;

    // 0x14086d178: mov rcx, r12
    rcx = v18206;

    // 0x14086d17f: mov r13, r12
    r13 = v18206;

    // 0x14086d193: mov r9, r11
    r9 = v18075;

    // 0x14086d1b3: mov r13, rcx
    r13 = v18283;

    // 0x14086d1cb: mov rcx, r10
    rcx = v18312;

    // 0x14086d1d2: mov r11, r10
    r11 = v18312;

    // 0x14086d1e6: mov rsi, r11
    rsi = v18352;

    // 0x14086d1f0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15627;

    // 0x14086d1fc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15113;

    // 0x14086d20f: sub rsi, r14
    rsi = t333;

    // 0x14086d212: mov r10, qword ptr [rbp - 0x20]
    r10 = v18077;

    // 0x14086d216: sub rsi, r10
    rsi = v18415;

    // 0x14086d223: mov r12, rdx
    r12 = v18397;

    // 0x14086d22d: mov rcx, r12
    rcx = v18444;

    // 0x14086d234: mov rbx, r12
    rbx = v18444;

    // 0x14086d248: add rcx, rsi
    rcx = t334;

    // 0x14086d24b: mov r8, rcx
    r8 = v18475;

    // 0x14086d25f: mov r12, rdx
    r12 = v18397;

    // 0x14086d269: mov rcx, r12
    rcx = v18507;

    // 0x14086d270: mov rsi, r12
    rsi = v18507;

    // 0x14086d285: mov r11, r8
    r11 = v18547;

    // 0x14086d2ba: mov r15, rdx
    r15 = v18397;

    // 0x14086d2c4: mov rcx, r15
    rcx = v18610;

    // 0x14086d2cb: mov r13, r15
    r13 = v18610;

    // 0x14086d305: mov r13, rdx
    r13 = v18397;

    // 0x14086d30f: mov rcx, r13
    rcx = v18708;

    // 0x14086d316: mov r15, r13
    r15 = v18708;

    // 0x14086d35a: mov rcx, rdx
    rcx = v18794;

    // 0x14086d361: mov rdi, rdx
    rdi = v18794;

    // 0x14086d37c: sub rdi, r14
    rdi = t335;

    // 0x14086d37f: mov rax, rdi
    rax = v18852;

    // 0x14086d382: sub rax, r10
    rax = v18860;

    // 0x14086d385: sub rax, r11
    rax = v18862;

    // 0x14086d392: mov r15, r8
    r15 = v18772;

    // 0x14086d395: xor r15, rbx
    r15 = v18878;

    // 0x14086d39c: mov rcx, r15
    rcx = v18889;

    // 0x14086d3a3: mov rsi, r15
    rsi = v18889;

    // 0x14086d3b7: add r11, rax
    r11 = t336;

    // 0x14086d3cb: mov r15, r8
    r15 = v18772;

    // 0x14086d3ce: xor r15, rbx
    r15 = v18939;

    // 0x14086d3d5: mov rcx, r15
    rcx = v18950;

    // 0x14086d3dc: mov rdx, r15
    rdx = v18950;

    // 0x14086d42e: mov rax, r8
    rax = v18772;

    // 0x14086d431: xor rax, rsi
    rax = v19058;

    // 0x14086d438: mov rcx, rax
    rcx = v19069;

    // 0x14086d43f: mov r15, rax
    r15 = v19069;

    // 0x14086d478: mov rsi, r8
    rsi = v18772;

    // 0x14086d482: xor rsi, rax
    rsi = v19142;

    // 0x14086d489: mov rcx, rsi
    rcx = v19164;

    // 0x14086d490: mov r15, rsi
    r15 = v19164;

    // 0x14086d4c6: mov rsi, r8
    rsi = v18772;

    // 0x14086d4c9: xor rsi, rax
    rsi = v19237;

    // 0x14086d4d0: mov rcx, rsi
    rcx = v19248;

    // 0x14086d4d7: mov r9, rsi
    r9 = v19248;

    // 0x14086d4eb: mov rsi, r9
    rsi = v19288;

    // 0x14086d4fd: mov r9, qword ptr [rbp - 0x60]
    r9 = v13717;

    // 0x14086d51b: add rdi, rsi
    rdi = t337;

    // 0x14086d51e: mov r13, qword ptr [rbp - 0x20]
    r13 = v18077;

    // 0x14086d522: sub rdi, r13
    rdi = v19359;

    // 0x14086d525: mov r10, qword ptr [rbp - 0x148]
    r10 = v18547;

    // 0x14086d52c: sub rdi, r10
    rdi = v19369;

    // 0x14086d52f: sub rdi, r11
    rdi = v19379;

    // 0x14086d53c: add rsi, rdi
    rsi = t338;

    // 0x14086d55b: mov rax, qword ptr [rbp - 0xd0]
    rax = v16984;

    // 0x14086d562: xor rax, rdx
    rax = v19432;

    // 0x14086d569: mov rcx, rax
    rcx = v19443;

    // 0x14086d570: mov rdi, rax
    rdi = v19443;

    // 0x14086d58c: mov r8, qword ptr [rbp - 0x88]
    r8 = v18834;

    // 0x14086d5a3: mov r14, qword ptr [rbp - 0xa8]
    r14 = v17928;

    // 0x14086d5aa: sub rdi, r14
    rdi = t339;

    // 0x14086d5ad: sub rdi, r13
    rdi = v19533;

    // 0x14086d5b0: add rdi, r8
    rdi = t340;

    // 0x14086d5ba: sub rdi, r10
    rdi = v19549;

    // 0x14086d5bd: sub rdi, r11
    rdi = v19568;

    // 0x14086d5c0: sub rdi, rsi
    rdi = v19576;

    // 0x14086d5cd: add rax, rdi
    rax = t341;

    // 0x14086d5de: mov rbx, rcx
    rbx = v19620;

    // 0x14086d5f2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v16413;

    // 0x14086d5f9: xor rdi, rdx
    rdi = v19647;

    // 0x14086d600: mov rcx, rdi
    rcx = v19658;

    // 0x14086d607: mov r15, rdi
    r15 = v19658;

    // 0x14086d629: mov rcx, r15
    rcx = v19705;

    // 0x14086d62c: sub rcx, r14
    rcx = t342;

    // 0x14086d633: sub rcx, r13
    rcx = v19725;

    // 0x14086d636: add rcx, r8
    rcx = t343;

    // 0x14086d639: sub rcx, r10
    rcx = v19745;

    // 0x14086d63c: sub rcx, r11
    rcx = v19753;

    // 0x14086d63f: sub rcx, rsi
    rcx = v19761;

    // 0x14086d642: sub rcx, rax
    rcx = v19769;

    // 0x14086d64f: add rdx, rcx
    rdx = t344;

    // 0x14086d652: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17876;

    // 0x14086d656: add rcx, qword ptr [rbp - 0x128]
    rcx = v17893;

    // 0x14086d65d: add rcx, r13
    rcx = v19797;

    // 0x14086d660: add rcx, r10
    rcx = v19805;

    // 0x14086d663: add rcx, r11
    rcx = v19813;

    // 0x14086d666: add rcx, rsi
    rcx = v19821;

    // 0x14086d669: add rcx, rax
    rcx = v19829;

    // 0x14086d670: mov r8, rbx
    r8 = v19687;

    // 0x14086d677: add rcx, rdx
    rcx = v19837;

    // 0x14086d688: mov r11, qword ptr [rbp - 0x90]
    r11 = v13237;

    // 0x14086d68f: mov rax, r11
    rax = v19883;

    // 0x14086d6aa: add rdx, rax
    rdx = v19905;

    // 0x14086d6ad: mov r9, qword ptr [rbp - 0x178]
    r9 = v13224;

    // 0x14086d6b8: add rcx, rdx
    rcx = v19909;

    // 0x14086d6bb: mov rax, qword ptr [rbp - 0x40]
    rax = v15096;

    // 0x14086d6c5: mov r15, qword ptr [rbp - 0x38]
    r15 = v13284;

    // 0x14086d6d1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13717;

    // 0x14086d6e1: mov rsi, rax
    rsi = v19974;

    // 0x14086d6eb: mov r14, rax
    r14 = v19998;

    // 0x14086d6ee: mov rbx, rdx
    rbx = v19999;

    // 0x14086d6f1: or rbx, rsi
    rbx = v19994;

    // 0x14086d6fe: mov rdi, rax
    rdi = v19998;

    // 0x14086d712: mov r10, rdx
    r10 = v20025;

    // 0x14086d715: add r10, rdi
    r10 = v20018;

    // 0x14086d718: mov rdx, rbx
    rdx = v20007;

    // 0x14086d71f: add r10, rdx
    r10 = v20041;

    // 0x14086d722: mov r13, qword ptr [rbp - 0xc8]
    r13 = v16413;

    // 0x14086d729: mov rsi, qword ptr [rbp - 0x130]
    rsi = v13211;

    // 0x14086d730: sub r13, rsi
    r13 = t345;

    // 0x14086d733: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19629;

    // 0x14086d737: or rdx, r8
    rdx = v19849;

    // 0x14086d73a: or rdx, qword ptr [rbp - 0x18]
    rdx = v19509;

    // 0x14086d742: or rdx, qword ptr [rbp - 0x58]
    rdx = v19003;

    // 0x14086d74e: add r13, rsi
    r13 = v20055;

    // 0x14086d751: add rax, qword ptr [rbp - 0xa8]
    rax = v19887;

    // 0x14086d78d: mov rax, r11
    rax = v19883;

    // 0x14086d793: mov r11, rax
    r11 = v20177;

    // 0x14086d796: add rdx, r15
    rdx = v20169;

    // 0x14086d79d: add rsi, rdx
    rsi = v20184;

    // 0x14086d7bc: mov rax, r14
    rax = v20003;

    // 0x14086d7c2: mov r15, rax
    r15 = v20218;

    // 0x14086d7c5: mov r14, rdx
    r14 = v20219;

    // 0x14086d7c8: add r14, rcx
    r14 = v20212;

    // 0x14086d7cb: add r14, rbx
    r14 = v20206;

    // 0x14086d7da: add r11, r15
    r11 = v20223;

    // 0x14086d7e8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v20122;

    // 0x14086d7ef: add r8, r11
    r8 = v20285;

    // 0x14086d81f: mov rax, qword ptr [rbp - 8]
    rax = v16554;

    // 0x14086d82e: mov rbx, rax
    rbx = v20398;

    // 0x14086d831: mov rax, qword ptr [rbp - 0x90]
    rax = v13237;

    // 0x14086d849: add rdx, r12
    rdx = v20409;

    // 0x14086d850: add r9, rdx
    r9 = v20420;

    // 0x14086d853: add rax, r15
    rax = v20223;

    // 0x14086d859: sub rax, r11
    rax = v20440;

    // 0x14086d85c: sbb r9, rsi
    r9 = v20448;

    // 0x14086d869: mov rdx, qword ptr [rbp - 0x30]
    rdx = v19862;

    // 0x14086d86d: add rdx, rcx
    rdx = t346;

    // 0x14086d870: add rdx, -0x201ad
    rdx = t347;

    // 0x14086d87b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12492;

    // 0x14086d895: add rax, r8
    rax = v20291;

    // 0x14086d8a3: mov rcx, qword ptr [rbp - 0x190]
    rcx = v13250;

    // 0x14086d8aa: mov r9, qword ptr [rbp - 0xd0]
    r9 = v16984;

    // 0x14086d8b1: sub rcx, r9
    rcx = v20584;

    // 0x14086d8b4: mov rax, qword ptr [rbp - 0x28]
    rax = v18283;

    // 0x14086d8b8: or rax, qword ptr [rbp - 0x48]
    rax = v18057;

    // 0x14086d8bc: mov rdx, rax
    rdx = v20598;

    // 0x14086d8bf: mov rdi, qword ptr [rbp - 0x120]
    rdi = v17863;

    // 0x14086d8c6: or rdx, rdi
    rdx = v20607;

    // 0x14086d8c9: mov r8, qword ptr [rbp - 0x50]
    r8 = v20092;

    // 0x14086d8cd: or r8, rdx
    r8 = v20609;

    // 0x14086d8d8: add rcx, r9
    rcx = v20586;

    // 0x14086d8df: mov r8, rsi
    r8 = v20503;

    // 0x14086d8e2: mov rsi, qword ptr [rbp - 0x198]
    rsi = v13325;

    // 0x14086d8e9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v16413;

    // 0x14086d8f0: sub rsi, r12
    rsi = v20661;

    // 0x14086d8f3: mov rcx, rdx
    rcx = v20609;

    // 0x14086d8f6: mov r14, rdx
    r14 = v20609;

    // 0x14086d8fd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13211;

    // 0x14086d904: sub rdx, r12
    rdx = v20681;

    // 0x14086d907: sub rdx, rcx
    rdx = v20683;

    // 0x14086d90a: sub rsi, rcx
    rsi = v20665;

    // 0x14086d90d: add rcx, r12
    rcx = v20663;

    // 0x14086d910: mov r15, qword ptr [rbp - 0x58]
    r15 = v19003;

    // 0x14086d918: add rcx, rdx
    rcx = v20717;

    // 0x14086d91b: sub rsi, rdx
    rsi = v20699;

    // 0x14086d91e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v20074;

    // 0x14086d926: add rsi, rcx
    rsi = v20721;

    // 0x14086d930: mov r13, r8
    r13 = v20659;

    // 0x14086d93d: mov r9, qword ptr [rbp - 0x188]
    r9 = v13263;

    // 0x14086d959: mov r10, qword ptr [rbp - 0xd8]
    r10 = v13785;

    // 0x14086d960: add r10, rsi
    r10 = v20786;

    // 0x14086d971: sub rdx, rsi
    rdx = v20798;

    // 0x14086d97e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v15113;

    // 0x14086d985: mov rdi, r11
    rdi = v20812;

    // 0x14086d98f: mov rcx, rdi
    rcx = v20823;

    // 0x14086d996: mov r8, rdi
    r8 = v20823;

    // 0x14086d9b1: mov rdi, r11
    rdi = v20812;

    // 0x14086d9bb: mov rcx, rdi
    rcx = v20874;

    // 0x14086d9be: mov r11, rdi
    r11 = v20874;

    // 0x14086d9f0: mov rsi, rcx
    rsi = v20932;

    // 0x14086da00: mov r8, r9
    r8 = v20766;

    // 0x14086da45: mov rcx, r10
    rcx = v20788;

    // 0x14086da48: add rcx, rax
    rcx = v21038;

    // 0x14086da4b: sub rdi, rax
    rdi = v21026;

    // 0x14086da4e: sub rsi, rax
    rsi = v21018;

    // 0x14086da51: mov r9, r15
    r9 = v20715;

    // 0x14086da58: add rcx, rdi
    rcx = v21040;

    // 0x14086da5b: sub rsi, rdi
    rsi = v21056;

    // 0x14086da62: add rsi, rcx
    rsi = v21070;

    // 0x14086da76: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13355;

    // 0x14086da7d: imul rax, r15
    rax = t348;

    // 0x14086da81: mov r8, r14
    r8 = v20675;

    // 0x14086da84: mov rcx, r14
    rcx = v20675;

    // 0x14086daa7: add rcx, rax
    rcx = v21113;

    // 0x14086dab4: imul rax, r15
    rax = t349;

    // 0x14086dab8: add rax, rdx
    rax = v21147;

    // 0x14086dabb: imul rsi, r15
    rsi = t350;

    // 0x14086dabf: add rsi, rdx
    rsi = v21159;

    // 0x14086dac2: mov rdi, r9
    rdi = v21064;

    // 0x14086dac9: add rcx, rax
    rcx = v21137;

    // 0x14086dacc: sub rsi, rax
    rsi = v21163;

    // 0x14086dad3: add rsi, rcx
    rsi = v21177;

    // 0x14086dadd: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v13383;

    // 0x14086daeb: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v13368;

    // 0x14086daf2: sub rsi, rax
    rsi = v21222;

    // 0x14086daf5: mov rcx, r8
    rcx = v21117;

    // 0x14086daf8: mov r10, r8
    r10 = v21117;

    // 0x14086daff: mov r9, qword ptr [rbp - 0x118]
    r9 = v18772;

    // 0x14086db06: mov rdx, r9
    rdx = v21240;

    // 0x14086db09: sub rdx, rax
    rdx = v21242;

    // 0x14086db0c: add rax, rcx
    rax = v21236;

    // 0x14086db0f: sub rdx, rcx
    rdx = v21244;

    // 0x14086db12: sub rsi, rcx
    rsi = v21224;

    // 0x14086db19: mov r11, rdi
    r11 = v21171;

    // 0x14086db1c: add rax, rdx
    rax = v21276;

    // 0x14086db1f: sub rsi, rdx
    rsi = v21268;

    // 0x14086db26: add rsi, rax
    rsi = v21282;

    // 0x14086db3e: mov r8, qword ptr [rbp - 0x180]
    r8 = v14631;

    // 0x14086db45: sub rcx, r8
    rcx = v21323;

    // 0x14086db59: mov r13, r10
    r13 = v21234;

    // 0x14086db6d: mov rdi, r9
    rdi = v21240;

    // 0x14086db70: xor rdi, rsi
    rdi = v21367;

    // 0x14086db77: mov rcx, rdi
    rcx = v21378;

    // 0x14086db7e: mov rdx, rdi
    rdx = v21378;

    // 0x14086db88: add rax, r8
    rax = v21330;

    // 0x14086db9c: mov rdi, r9
    rdi = v21240;

    // 0x14086db9f: xor rdi, rsi
    rdi = v21426;

    // 0x14086dba6: mov rcx, rdi
    rcx = v21437;

    // 0x14086dbad: mov r8, rdi
    r8 = v21437;

    // 0x14086dbce: sub r14, rax
    r14 = v21216;

    // 0x14086dbd5: mov r15, r11
    r15 = v21280;

    // 0x14086dbe6: sub rcx, rax
    rcx = v21509;

    // 0x14086dbe9: sub rcx, r14
    rcx = v21513;

    // 0x14086dc03: mov r11, qword ptr [rbp - 0xd0]
    r11 = v16984;

    // 0x14086dc0a: mov r9, r11
    r9 = v21541;

    // 0x14086dc0d: xor r9, rsi
    r9 = v21539;

    // 0x14086dc14: mov rcx, r9
    rcx = v21552;

    // 0x14086dc1b: mov r8, r9
    r8 = v21552;

    // 0x14086dc22: shr r8, cl
    r8 = v21567;

    // 0x14086dc32: xor r11, r9
    r11 = v21588;

    // 0x14086dc39: mov rcx, r11
    rcx = v21597;

    // 0x14086dc40: mov r10, r11
    r10 = v21597;

    // 0x14086dc6e: sub r8, rax
    r8 = v21661;

    // 0x14086dc71: sub r8, r14
    r8 = v21665;

    // 0x14086dc74: sub r8, rdx
    r8 = v21673;

    // 0x14086dc81: mov r11, r12
    r11 = v20663;

    // 0x14086dc84: xor r11, r9
    r11 = v21689;

    // 0x14086dc8b: mov rcx, r11
    rcx = v21700;

    // 0x14086dc92: mov r10, r11
    r10 = v21700;

    // 0x14086dcb3: xor r12, r8
    r12 = v21739;

    // 0x14086dcba: mov rcx, r12
    rcx = v21748;

    // 0x14086dcc1: mov rbx, r12
    rbx = v21748;

    // 0x14086dced: sub rcx, rax
    rcx = v21815;

    // 0x14086dcf0: add rax, r14
    rax = v21501;

    // 0x14086dcf3: sub rcx, r14
    rcx = v21819;

    // 0x14086dcf6: add rax, rdx
    rax = v21657;

    // 0x14086dcf9: sub rcx, rdx
    rcx = v21835;

    // 0x14086dd01: add rax, rsi
    rax = v21859;

    // 0x14086dd04: sub rcx, rsi
    rcx = v21851;

    // 0x14086dd19: add rdx, rax
    rdx = v21863;

    // 0x14086dd1c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12492;

    // 0x14086dd2a: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v13396;

    // 0x14086dd31: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v14618;

    // 0x14086dd38: sub rdx, rcx
    rdx = v21914;

    // 0x14086dd3f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13355;

    // 0x14086dd46: sub rsi, rcx
    rsi = v21930;

    // 0x14086dd49: add rcx, r13
    rcx = v21926;

    // 0x14086dd4c: sub rsi, r13
    rsi = v21932;

    // 0x14086dd4f: sub rdx, r13
    rdx = v21918;

    // 0x14086dd56: add rcx, rsi
    rcx = v21964;

    // 0x14086dd59: sub rdx, rsi
    rdx = v21956;

    // 0x14086dd61: add rdx, rcx
    rdx = v21968;

    // 0x14086dd6b: mov r15, rdi
    r15 = v21901;

    // 0x14086dd6e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13409;

    // 0x14086dd75: mov rax, qword ptr [rbp - 0x1a8]
    rax = v14688;

    // 0x14086dd7c: sub rcx, rax
    rcx = v22009;

    // 0x14086dd84: add rcx, rax
    rcx = v22011;

    // 0x14086dd98: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v13435;

    // 0x14086ddad: mov rax, r8
    rax = v22046;

    // 0x14086ddb3: mov r13, rax
    r13 = v22056;

    // 0x14086ddb6: add rdx, rcx
    rdx = v22048;

    // 0x14086ddb9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v13422;

    // 0x14086ddc4: add rsi, rdx
    rsi = v22063;

    // 0x14086ddc7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v19974;

    // 0x14086ddcb: mov rax, rdi
    rax = v22085;

    // 0x14086ddd1: mov rbx, rax
    rbx = v22089;

    // 0x14086ddd4: mov rcx, rdx
    rcx = v22090;

    // 0x14086dddb: or rcx, rdi
    rcx = v22098;

    // 0x14086dde8: mov r14, rax
    r14 = v22089;

    // 0x14086ddfc: mov r10, rax
    r10 = v22119;

    // 0x14086ddff: mov r9, rdx
    r9 = v22120;

    // 0x14086de02: add r9, r14
    r9 = v22113;

    // 0x14086de05: mov rax, rcx
    rax = v22102;

    // 0x14086de0c: add r9, rax
    r9 = v22138;

    // 0x14086de0f: add r10, r13
    r10 = v22061;

    // 0x14086de15: mov rax, qword ptr [rbp - 0xf0]
    rax = v22025;

    // 0x14086de3b: mov rax, r8
    rax = v22046;

    // 0x14086de41: mov r11, rax
    r11 = v22189;

    // 0x14086de44: add rdx, rsi
    rdx = v22181;

    // 0x14086de4b: add r13, rdx
    r13 = v22196;

    // 0x14086de6a: mov rax, rbx
    rax = v22094;

    // 0x14086de70: mov r14, rax
    r14 = v22230;

    // 0x14086de73: mov rbx, rdx
    rbx = v22231;

    // 0x14086de76: add rbx, rsi
    rbx = v22224;

    // 0x14086de79: add rbx, rcx
    rbx = v22218;

    // 0x14086de7c: add r11, rax
    r11 = v22230;

    // 0x14086de82: mov rax, qword ptr [rbp - 0x38]
    rax = v20247;

    // 0x14086de8e: add r10, r11
    r10 = v22277;

    // 0x14086de98: mov rax, r8
    rax = v22046;

    // 0x14086dea8: mov r8, rax
    r8 = v22305;

    // 0x14086deab: add rdx, rdi
    rdx = v22297;

    // 0x14086deae: mov rax, r12
    rax = v22071;

    // 0x14086deb5: add rax, rdx
    rax = v22312;

    // 0x14086deb8: add r8, r14
    r8 = v22235;

    // 0x14086debe: sub r8, r11
    r8 = v22334;

    // 0x14086dec1: sbb rax, r13
    rax = v22342;

    // 0x14086dec4: mov rcx, qword ptr [rbp - 8]
    rcx = v20405;

    // 0x14086ded0: add r8, r10
    r8 = v22281;

    // 0x14086dee7: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v13474;

    // 0x14086deee: mov rax, r15
    rax = v22405;

    // 0x14086def4: mov r10, rax
    r10 = v22409;

    // 0x14086df05: add rdx, rax
    rdx = v22418;

    // 0x14086df08: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v13461;

    // 0x14086df13: add rcx, rdx
    rcx = v22422;

    // 0x14086df16: mov rax, qword ptr [rbp - 0x40]
    rax = v19974;

    // 0x14086df1a: mov rdi, rax
    rdi = v22444;

    // 0x14086df24: mov r11, rax
    r11 = v22452;

    // 0x14086df27: mov r9, rdx
    r9 = v22453;

    // 0x14086df2a: or r9, rdi
    r9 = v22448;

    // 0x14086df3a: mov r14, rax
    r14 = v22470;

    // 0x14086df3d: mov rdi, rdx
    rdi = v22471;

    // 0x14086df4a: mov rax, r11
    rax = v22457;

    // 0x14086df51: add rdi, rax
    rdi = v22483;

    // 0x14086df54: mov rax, r9
    rax = v22461;

    // 0x14086df5b: add rdi, rax
    rdi = v22497;

    // 0x14086df5e: add r14, r10
    r14 = v22414;

    // 0x14086df7c: mov rax, r15
    rax = v22405;

    // 0x14086df82: mov r10, rax
    r10 = v22535;

    // 0x14086df85: add rdx, rbx
    rdx = v22527;

    // 0x14086df8c: add rcx, rdx
    rcx = v22542;

    // 0x14086dfab: mov rax, r11
    rax = v22457;

    // 0x14086dfb1: mov rbx, rax
    rbx = v22576;

    // 0x14086dfb4: mov r11, rdx
    r11 = v22577;

    // 0x14086dfb7: add r11, rsi
    r11 = v22570;

    // 0x14086dfba: add r11, r9
    r11 = v22564;

    // 0x14086dfbd: add r10, rax
    r10 = v22576;

    // 0x14086dfc3: mov rax, qword ptr [rbp - 0x38]
    rax = v20247;

    // 0x14086dfcf: add r14, r10
    r14 = v22623;

    // 0x14086dfd5: imul r13, r15
    r13 = 0x0;

    // 0x14086dfd9: mov rax, r15
    rax = v22405;

    // 0x14086dfe9: add rdx, r13
    rdx = v22643;

    // 0x14086dfec: mov rsi, r12
    rsi = v22430;

    // 0x14086dff3: add rsi, rdx
    rsi = v22656;

    // 0x14086dff6: add rax, rbx
    rax = v22581;

    // 0x14086dffc: mov r12, qword ptr [rbp - 0xe8]
    r12 = v12492;

    // 0x14086e00b: sub rax, r10
    rax = v22678;

    // 0x14086e00e: sbb rsi, rcx
    rsi = v22686;

    // 0x14086e011: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v22384;

    // 0x14086e020: mov rcx, qword ptr [rbp - 8]
    rcx = v20405;

    // 0x14086e02c: add rax, r14
    rax = v22627;

    // 0x14086e042: mov rdi, qword ptr [rbp - 0x140]
    rdi = v13198;

    // 0x14086e049: mov r8, qword ptr [rbp - 0x118]
    r8 = v18772;

    // 0x14086e050: sub rdi, r8
    rdi = v22784;

    // 0x14086e068: add r8, rax
    r8 = v22806;

    // 0x14086e06b: sub rdi, rax
    rdi = v22788;

    // 0x14086e087: add r8, rax
    r8 = v22844;

    // 0x14086e08a: sub rdi, rax
    rdi = v22818;

    // 0x14086e0a6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18834;

    // 0x14086e0b0: mov rdx, rsi
    rdx = v22888;

    // 0x14086e0b3: sub rdx, rax
    rdx = v22896;

    // 0x14086e0ca: mov r11, qword ptr [rbp - 0x58]
    r11 = v19003;

    // 0x14086e0d2: sub rsi, rax
    rsi = v22916;

    // 0x14086e0d5: sub rsi, rcx
    rsi = v22930;

    // 0x14086e0ea: mov rsi, qword ptr [rbp - 0x158]
    rsi = v19483;

    // 0x14086e0f1: mov r10, qword ptr [rbp - 0x150]
    r10 = v19505;

    // 0x14086e0fe: sub rsi, rax
    rsi = v22972;

    // 0x14086e101: sub rsi, rcx
    rsi = v22980;

    // 0x14086e104: sub rsi, rdx
    rsi = v22988;

    // 0x14086e107: mov r9, rsi
    r9 = v22996;

    // 0x14086e11c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v19705;

    // 0x14086e129: mov rdi, r8
    rdi = v22848;

    // 0x14086e12c: add rdi, rax
    rdi = v22882;

    // 0x14086e12f: sub r9, rax
    r9 = v23030;

    // 0x14086e132: add rdi, rcx
    rdi = v22926;

    // 0x14086e135: sub r9, rcx
    r9 = v23048;

    // 0x14086e138: add rdi, rdx
    rdi = v22956;

    // 0x14086e13b: sub r9, rdx
    r9 = v23064;

    // 0x14086e13e: add rdi, rsi
    rdi = v23016;

    // 0x14086e141: sub r9, rsi
    r9 = v23080;

    // 0x14086e156: add rax, rdi
    rax = v23088;

    // 0x14086e18e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v13342;

    // 0x14086e198: add rax, qword ptr [rbp - 0x128]
    rax = t351;

    // 0x14086e1a7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v21234;

    // 0x14086e1ae: mov rax, rdi
    rax = v23198;

    // 0x14086e1c9: add rcx, rdi
    rcx = v23208;

    // 0x14086e1d0: movabs rsi, 0x3798e62dc88037bc
    rsi = 0x3798e62dc88037bc;

    // 0x14086e1de: sub rdi, rcx
    rdi = v23204;

    // 0x14086e1e1: add rdi, rsi
    rdi = v23222;

    // 0x14086e1e4: imul rdi, qword ptr [rbp - 0x20]
    rdi = 0x0;

    // 0x14086e1e9: add rax, rdx
    rax = v23169;

    // 0x14086e1ec: add rax, rcx
    rax = v23248;

    // 0x14086e1ef: add rax, rdi
    rax = v23256;

    // 0x14086e1ff: add rcx, qword ptr [rbp - 0x30]
    rcx = t352;

    // 0x14086e20a: pop rbp
    rbp = v13171;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v23148;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v23179;

    // 0x14038d65a: mov rsp, r12
    rsp = v22694;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = 0x7fff001fef68;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t353;

    // 0x14038d666: sub rcx, 0x10
    rcx = 0x130;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = 0x0;

    // 0x1403de641: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403de646;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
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
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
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
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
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
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403de650: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140168353: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140168364: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14182ceea: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14182cf0a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x14182cf1a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb5abde5dc758a913;

    // 0x14182cf20: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v2826;

    // 0x14182cf33: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb5abde5dc758a914;

    // 0x14182cf3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2856;

    // 0x14182cf53: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v2794;

    // 0x14182cf60: cmp ecx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182cf7b: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182cfa7: lea eax, [r14 + 0x18]
    *(bytes<0>*)<sym> = t438;

    // 0x14182cfae: mov ebx, r14d
    *(bytes<0>*)<sym> = t439;

    // 0x14182cfb6: and ebx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14182cfb8: mov dword ptr [rbp - 0x30], ebx
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint32_t*)0x7fff001fee00 = v3033;

    // 0x14182cfbb: and eax, edx
    *(bytes<0>*)<sym> = t444;

    // 0x14182cfc1: mov esi, r13d
    *(bytes<0>*)<sym> = t445;

    // 0x14182cfc4: and esi, edx
    *(bytes<0>*)<sym> = t446;

    // 0x14182cfc8: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint32_t*)0x7fff001fed90 = v3066;

    // 0x14182cfd4: cmp eax, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x14182cfd6: mov edx, r13d
    *(bytes<0>*)<sym> = t445;

    // 0x14182cfd9: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t451;
    *(uint8_t*)0x7fff001fedae = t452;
    *(uint8_t*)0x7fff001fedad = t453;
    *(uint8_t*)0x7fff001fedac = t454;
    *(uint8_t*)0x7fff001fedab = t455;
    *(uint8_t*)0x7fff001fedaa = t456;
    *(uint8_t*)0x7fff001feda9 = t457;
    *(uint64_t*)0x7fff001feda8 = v3056;

    // 0x14182cfe0: adc edx, 0
    *(bytes<0>*)<sym> = t458;

    // 0x14182cfec: and esi, r11d
    *(bytes<0>*)<sym> = t459;

    // 0x14182cff2: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x14182cffa: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t467;
    *(uint8_t*)0x7fff001feda6 = t468;
    *(uint8_t*)0x7fff001feda5 = t469;
    *(uint8_t*)0x7fff001feda4 = t470;
    *(uint8_t*)0x7fff001feda3 = t471;
    *(uint8_t*)0x7fff001feda2 = t472;
    *(uint8_t*)0x7fff001feda1 = t473;
    *(uint64_t*)0x7fff001feda0 = v3153;

    // 0x14182d001: cmp esi, edi
    *(bytes<0>*)<sym> = t474;

    // 0x14182d00b: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v3187;

    // 0x14182d017: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3200;

    // 0x14182d023: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3213;

    // 0x14182d02f: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t475;
    *(uint8_t*)0x7fff001fec8e = t476;
    *(uint8_t*)0x7fff001fec8d = t477;
    *(uint8_t*)0x7fff001fec8c = t478;
    *(uint8_t*)0x7fff001fec8b = t479;
    *(uint8_t*)0x7fff001fec8a = t480;
    *(uint8_t*)0x7fff001fec89 = t481;
    *(uint64_t*)0x7fff001fec88 = v3226;

    // 0x14182d03b: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t482;
    *(uint8_t*)0x7fff001fecee = t483;
    *(uint8_t*)0x7fff001feced = t484;
    *(uint8_t*)0x7fff001fecec = t485;
    *(uint8_t*)0x7fff001feceb = t486;
    *(uint8_t*)0x7fff001fecea = t487;
    *(uint8_t*)0x7fff001fece9 = t488;
    *(uint64_t*)0x7fff001fece8 = v3239;

    // 0x14182d04a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t489;
    *(uint8_t*)0x7fff001fecfe = t490;
    *(uint8_t*)0x7fff001fecfd = t491;
    *(uint8_t*)0x7fff001fecfc = t492;
    *(uint8_t*)0x7fff001fecfb = t493;
    *(uint8_t*)0x7fff001fecfa = t494;
    *(uint8_t*)0x7fff001fecf9 = t495;
    *(uint64_t*)0x7fff001fecf8 = v3252;

    // 0x14182d059: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3265;

    // 0x14182d065: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v3278;

    // 0x14182d074: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v3291;

    // 0x14182d080: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = t503;
    *(uint8_t*)0x7fff001febe6 = t504;
    *(uint8_t*)0x7fff001febe5 = t505;
    *(uint8_t*)0x7fff001febe4 = t506;
    *(uint8_t*)0x7fff001febe3 = t507;
    *(uint8_t*)0x7fff001febe2 = t508;
    *(uint8_t*)0x7fff001febe1 = t509;
    *(uint64_t*)0x7fff001febe0 = v3304;

    // 0x14182d08f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v3317;

    // 0x14182d09b: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3330;

    // 0x14182d0aa: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3343;

    // 0x14182d0b9: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t517;
    *(uint8_t*)0x7fff001fec9e = t518;
    *(uint8_t*)0x7fff001fec9d = t519;
    *(uint8_t*)0x7fff001fec9c = t520;
    *(uint8_t*)0x7fff001fec9b = t521;
    *(uint8_t*)0x7fff001fec9a = t522;
    *(uint8_t*)0x7fff001fec99 = t523;
    *(uint64_t*)0x7fff001fec98 = v3356;

    // 0x14182d0c8: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3369;

    // 0x14182d0d7: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v3382;

    // 0x14182d0e2: movzx edx, dx
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x14182d162: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d17b: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v3419;

    // 0x14182d1a4: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3543;

    // 0x14182d1b7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d203: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d20e: mov dword ptr [rbp - 0xf8], edx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14182d214: mov qword ptr [rbp - 0x268], r12
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x7f;
    *(uint8_t*)0x7fff001febcc = 0xff;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x1f;
    *(uint8_t*)0x7fff001febc9 = 0xee;
    *(uint64_t*)0x7fff001febc8 = v2673;

    // 0x14182d22c: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3786;

    // 0x14182d23e: lea eax, [r14 + 0x10]
    *(bytes<0>*)<sym> = t526;

    // 0x14182d247: and eax, edx
    *(bytes<0>*)<sym> = t527;

    // 0x14182d24b: cmp eax, 0x10
    *(bytes<0>*)<sym> = t528;

    // 0x14182d252: lea r8d, [rdi + r13]
    *(bytes<0>*)<sym> = t529;

    // 0x14182d262: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t530;

    // 0x14182d26c: and edx, edi
    *(bytes<0>*)<sym> = t531;

    // 0x14182d27d: add edx, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x14182d307: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d31d: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3930;

    // 0x14182d349: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4054;

    // 0x14182d35c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d366: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v4181;

    // 0x14182d3ab: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d3b2: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x14182d3cb: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4301;

    // 0x14182d3d6: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4319;

    // 0x14182d400: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d47e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d488: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4543;

    // 0x14182d4c4: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v4524;

    // 0x14182d4d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d51c: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d528: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x14182d533: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4737;

    // 0x14182d53f: lea r8d, [rcx + 0x14]
    *(bytes<0>*)<sym> = t533;

    // 0x14182d548: and r8d, esi
    *(bytes<0>*)<sym> = t534;

    // 0x14182d54b: cmp r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t535;

    // 0x14182d556: adc ecx, 0
    *(bytes<0>*)<sym> = t536;

    // 0x14182d562: and ebx, esi
    *(bytes<0>*)<sym> = t537;

    // 0x14182d564: cmp ebx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t538;

    // 0x14182d56a: mov ecx, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x14182d571: movzx ecx, cx
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x14182d60b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d64e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d691: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d6bb: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v5218;

    // 0x14182d759: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5390;

    // 0x14182d775: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d786: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5453;

    // 0x14182d797: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5269;

    // 0x14182d7c3: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5418;

    // 0x14182d7d6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d7e7: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5583;

    // 0x14182d82c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182d833: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v5680;

    // 0x14182d83e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5693;

    // 0x14182d85b: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5726;

    // 0x14182d87a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5774;

    // 0x14182d89f: mov dword ptr [rbp - 0xe0], r14d
    *(uint32_t*)0x7fff001fed50 = 0x775000;

    // 0x14182d8bd: cmp ebx, 0x30
    *(bytes<0>*)<sym> = 0x775000;

    // 0x14182d8db: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x3b7ac4;

    // 0x14182d91e: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v5981;

    // 0x14182d933: cmp r15d, 0x40
    *(bytes<0>*)<sym> = 0x775000;

    // 0x14182d94a: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x3b7ac4;

    // 0x14182d9bc: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v6189;

    // 0x14182d9d2: mov dword ptr [rbp - 0x15c], edx
    *(uint32_t*)0x7fff001fecd4 = 0x994a2854;

    // 0x14182d9dc: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6228;

    // 0x14182d9f3: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x90;

    // 0x14182da0f: cmp r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182da31: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xe0;
    *(uint8_t*)0x7fff001fec56 = 0x89;
    *(uint8_t*)0x7fff001fec55 = 0x3b;
    *(uint8_t*)0x7fff001fec54 = 0x7a;
    *(uint8_t*)0x7fff001fec53 = 0xc4;
    *(uint8_t*)0x7fff001fec52 = 0x77;
    *(uint8_t*)0x7fff001fec51 = 0x50;
    *(uint64_t*)0x7fff001fec50 = v6335;

    // 0x14182da78: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t542;
    *(uint8_t*)0x7fff001fec46 = t543;
    *(uint8_t*)0x7fff001fec45 = t544;
    *(uint8_t*)0x7fff001fec44 = t545;
    *(uint8_t*)0x7fff001fec43 = t546;
    *(uint8_t*)0x7fff001fec42 = t547;
    *(uint8_t*)0x7fff001fec41 = t548;
    *(uint64_t*)0x7fff001fec40 = v6423;

    // 0x14182da83: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6438;

    // 0x14182da99: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x775000;

    // 0x14182dab1: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x3b7ac4;

    // 0x14182daeb: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6593;

    // 0x14182db0f: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14182db2a: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xa8;

    // 0x14182db43: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182db7f: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6789;

    // 0x14182dba2: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x56;
    *(uint8_t*)0x7fff001fed9e = 0x5;
    *(uint8_t*)0x7fff001fed9d = 0xbd;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0x52;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x16;
    *(uint64_t*)0x7fff001fed98 = v6822;

    // 0x14182dbad: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v6841;

    // 0x14182dbc3: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x14182dbdb: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182dc16: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v6993;

    // 0x14182dc2d: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xc8;

    // 0x14182dc43: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182dc84: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7141;

    // 0x14182dc9a: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xd8;

    // 0x14182dcb3: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182dce4: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7285;

    // 0x14182dcf8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x775000;

    // 0x14182dd0f: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x3b7ac4;

    // 0x14182dd47: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7432;

    // 0x14182dd8b: cmp eax, 8
    *(bytes<0>*)<sym> = 0x775000;

    // 0x14182dda2: test r13d, 0xffffff
    *(bytes<0>*)<sym> = 0x3b7ac4;

    // 0x14182dddd: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7640;

    // 0x14182de2c: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x40;
    *(uint8_t*)0x7fff001febea = 0x1b;
    *(uint8_t*)0x7fff001febe9 = 0xd;
    *(uint64_t*)0x7fff001febe8 = v7719;

    // 0x14182de63: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v7785;

    // 0x14182deae: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7864;

    // 0x14182dec7: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v7904;

    // 0x14182def2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7948;

    // 0x14182df83: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t549;
    *(uint8_t*)0x7fff001fec76 = t550;
    *(uint8_t*)0x7fff001fec75 = t551;
    *(uint8_t*)0x7fff001fec74 = t552;
    *(uint8_t*)0x7fff001fec73 = t553;
    *(uint8_t*)0x7fff001fec72 = t554;
    *(uint8_t*)0x7fff001fec71 = t555;
    *(uint64_t*)0x7fff001fec70 = v8122;

    // 0x14182dfcd: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t556;
    *(uint8_t*)0x7fff001fec7e = t557;
    *(uint8_t*)0x7fff001fec7d = t558;
    *(uint8_t*)0x7fff001fec7c = t559;
    *(uint8_t*)0x7fff001fec7b = t560;
    *(uint8_t*)0x7fff001fec7a = t561;
    *(uint8_t*)0x7fff001fec79 = t562;
    *(uint64_t*)0x7fff001fec78 = v8209;

    // 0x14182e048: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = t563;
    *(uint8_t*)0x7fff001febfe = t564;
    *(uint8_t*)0x7fff001febfd = t565;
    *(uint8_t*)0x7fff001febfc = t566;
    *(uint8_t*)0x7fff001febfb = t567;
    *(uint8_t*)0x7fff001febfa = t568;
    *(uint8_t*)0x7fff001febf9 = t569;
    *(uint64_t*)0x7fff001febf8 = v8356;

    // 0x14182e065: and eax, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x14182e0ac: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v8477;

    // 0x14182e0b7: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8459;

    // 0x14182e10b: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v8597;

    // 0x14182e120: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8617;

    // 0x14182e168: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v8729;

    // 0x14182e16f: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x20;
    *(uint8_t*)0x7fff001fec26 = 0x92;
    *(uint8_t*)0x7fff001fec25 = 0xfc;
    *(uint8_t*)0x7fff001fec24 = 0x5a;
    *(uint8_t*)0x7fff001fec23 = 0x77;
    *(uint8_t*)0x7fff001fec22 = 0x99;
    *(uint8_t*)0x7fff001fec21 = 0x5d;
    *(uint64_t*)0x7fff001fec20 = v8751;

    // 0x14182e17d: mov esi, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x14182e180: and esi, 0xb8c60808
    *(bytes<0>*)<sym> = t572;

    // 0x14182e1b5: and r11d, 0x3130f0b4
    *(bytes<0>*)<sym> = t573;

    // 0x14182e1c6: cmp rcx, r10
    *(bytes<0>*)<sym> = t574;

    // 0x14182e1cd: or r15d, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x14182e1d0: cmp r14d, 0x1718c101
    *(bytes<0>*)<sym> = t576;

    // 0x14182e1d7: adc esi, 0
    *(bytes<0>*)<sym> = t577;

    // 0x14182e1da: sub esi, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x14182e1dd: add esi, 0x3898785a
    *(bytes<0>*)<sym> = t579;

    // 0x14182e1f1: add ecx, 0x1c
    *(bytes<0>*)<sym> = t580;

    // 0x14182e1ff: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8953;

    // 0x14182e20f: and ecx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x14182e211: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t582;

    // 0x14182e21b: adc r14d, 0
    *(bytes<0>*)<sym> = t583;

    // 0x14182e229: and r11d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x14182e22c: cmp r11d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t585;

    // 0x14182e26d: movzx r11d, r14w
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x14182e2a2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v9173;

    // 0x14182e2b3: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t588;
    *(uint8_t*)0x7fff001fed96 = t589;
    *(uint8_t*)0x7fff001fed95 = t590;
    *(uint8_t*)0x7fff001fed94 = t591;
    *(uint8_t*)0x7fff001fed93 = t592;
    *(uint8_t*)0x7fff001fed92 = t593;
    *(uint8_t*)0x7fff001fed91 = t594;
    *(uint64_t*)0x7fff001fed90 = v9204;

    // 0x14182e2ed: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v9273;

    // 0x14182e317: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v9320;

    // 0x14182e34d: movzx eax, al
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x14182e350: and eax, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x14182e355: and ecx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x14182e35a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t599;
    *(uint8_t*)0x7fff001feda6 = t600;
    *(uint8_t*)0x7fff001feda5 = t601;
    *(uint8_t*)0x7fff001feda4 = t602;
    *(uint8_t*)0x7fff001feda3 = t603;
    *(uint8_t*)0x7fff001feda2 = t604;
    *(uint8_t*)0x7fff001feda1 = t605;
    *(uint64_t*)0x7fff001feda0 = v9407;

    // 0x14182e3ad: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9487;

    // 0x14182e3b7: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v9506;

    // 0x14182e3c1: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v9193;

    // 0x14182e3ed: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9552;

    // 0x14182e3f7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t606;
    *(uint8_t*)0x7fff001fed26 = t607;
    *(uint8_t*)0x7fff001fed25 = t608;
    *(uint8_t*)0x7fff001fed24 = t609;
    *(uint8_t*)0x7fff001fed23 = t610;
    *(uint8_t*)0x7fff001fed22 = t611;
    *(uint8_t*)0x7fff001fed21 = t612;
    *(uint64_t*)0x7fff001fed20 = v9588;

    // 0x14182e40f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t613;
    *(uint8_t*)0x7fff001fecee = t614;
    *(uint8_t*)0x7fff001feced = t615;
    *(uint8_t*)0x7fff001fecec = t616;
    *(uint8_t*)0x7fff001feceb = t617;
    *(uint8_t*)0x7fff001fecea = t618;
    *(uint8_t*)0x7fff001fece9 = t619;
    *(uint64_t*)0x7fff001fece8 = v9621;

    // 0x14182e42b: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14182e42d: and ecx, 0xfff
    *(bytes<0>*)<sym> = t621;

    // 0x14182e433: shl ecx, 5
    *(bytes<0>*)<sym> = t622;

    // 0x14182e436: mov edi, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14182e43b: shl edi, 5
    *(bytes<0>*)<sym> = t623;

    // 0x14182e43e: and edi, 0xfffe0000
    *(bytes<0>*)<sym> = t624;

    // 0x14182e444: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t625;
    *(uint8_t*)0x7fff001fed3e = t626;
    *(uint8_t*)0x7fff001fed3d = t627;
    *(uint8_t*)0x7fff001fed3c = t628;
    *(uint8_t*)0x7fff001fed3b = t629;
    *(uint8_t*)0x7fff001fed3a = t630;
    *(uint8_t*)0x7fff001fed39 = t631;
    *(uint64_t*)0x7fff001fed38 = v9686;

    // 0x14182e44b: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t632;

    // 0x14182e450: and edx, eax
    *(bytes<0>*)<sym> = t633;

    // 0x14182e452: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint32_t*)0x7fff001fee18 = v9709;

    // 0x14182e455: add eax, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x14182e457: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t638;
    *(uint8_t*)0x7fff001fed36 = t639;
    *(uint8_t*)0x7fff001fed35 = t640;
    *(uint8_t*)0x7fff001fed34 = t641;
    *(uint8_t*)0x7fff001fed33 = t642;
    *(uint8_t*)0x7fff001fed32 = t643;
    *(uint8_t*)0x7fff001fed31 = t644;
    *(uint64_t*)0x7fff001fed30 = v9725;

    // 0x14182e45e: add eax, edi
    *(bytes<0>*)<sym> = t645;

    // 0x14182e462: sub eax, edx
    *(bytes<0>*)<sym> = t646;

    // 0x14182e46a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t647;
    *(uint8_t*)0x7fff001fed5e = t648;
    *(uint8_t*)0x7fff001fed5d = t649;
    *(uint8_t*)0x7fff001fed5c = t650;
    *(uint8_t*)0x7fff001fed5b = t651;
    *(uint8_t*)0x7fff001fed5a = t652;
    *(uint8_t*)0x7fff001fed59 = t653;
    *(uint64_t*)0x7fff001fed58 = v9756;

    // 0x14182e475: mov eax, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x14182e478: and eax, 0xffffff
    *(bytes<0>*)<sym> = t655;

    // 0x14182e491: mov r8d, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x14182e49a: and r8d, r9d
    *(bytes<0>*)<sym> = t656;

    // 0x14182e49d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t657;
    *(uint8_t*)0x7fff001fed7e = t658;
    *(uint8_t*)0x7fff001fed7d = t659;
    *(uint8_t*)0x7fff001fed7c = t660;
    *(uint8_t*)0x7fff001fed7b = t661;
    *(uint8_t*)0x7fff001fed7a = t662;
    *(uint8_t*)0x7fff001fed79 = t663;
    *(uint64_t*)0x7fff001fed78 = v9834;

    // 0x14182e4a4: and edi, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x14182e4a7: and ebx, 0xffffe0
    *(bytes<0>*)<sym> = t665;

    // 0x14182e4b0: and r15d, r9d
    *(bytes<0>*)<sym> = t666;

    // 0x14182e4b3: mov dword ptr [rbp - 0x14], r15d
    *(uint8_t*)0x7fff001fee1f = t667;
    *(uint8_t*)0x7fff001fee1e = t668;
    *(uint8_t*)0x7fff001fee1d = t669;
    *(uint8_t*)0x7fff001fee1c = t670;
    *(uint32_t*)0x7fff001fee1c = v9870;

    // 0x14182e4be: cmp edi, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x14182e4c0: mov r12d, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x14182e4cf: shl r11d, 5
    *(bytes<0>*)<sym> = t673;

    // 0x14182e4d3: shr r14d, 0x13
    *(bytes<0>*)<sym> = t674;

    // 0x14182e4d7: and r14d, 0x1f
    *(bytes<0>*)<sym> = t675;

    // 0x14182e4db: or r14d, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x14182e4de: cmp ebx, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x14182e50b: adc r14d, 0
    *(bytes<0>*)<sym> = t678;

    // 0x14182e51c: mov dword ptr [r8 + rcx], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x14182e520: add r12d, r14d
    *(bytes<0>*)<sym> = t679;

    // 0x14182e523: and r14d, r9d
    *(bytes<0>*)<sym> = t680;

    // 0x14182e526: cmp edi, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x14182e52d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t682;
    *(uint8_t*)0x7fff001fed4e = t683;
    *(uint8_t*)0x7fff001fed4d = t684;
    *(uint8_t*)0x7fff001fed4c = t685;
    *(uint8_t*)0x7fff001fed4b = t686;
    *(uint8_t*)0x7fff001fed4a = t687;
    *(uint8_t*)0x7fff001fed49 = t688;
    *(uint64_t*)0x7fff001fed48 = v10040;

    // 0x14182e534: movzx ecx, r12w
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x14182e538: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t691;
    *(uint8_t*)0x7fff001fed2e = t692;
    *(uint8_t*)0x7fff001fed2d = t693;
    *(uint8_t*)0x7fff001fed2c = t694;
    *(uint8_t*)0x7fff001fed2b = t695;
    *(uint8_t*)0x7fff001fed2a = t696;
    *(uint8_t*)0x7fff001fed29 = t697;
    *(uint64_t*)0x7fff001fed28 = v10061;

    // 0x14182e56e: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t698;
    *(uint8_t*)0x7fff001fed6e = t699;
    *(uint8_t*)0x7fff001fed6d = t700;
    *(uint8_t*)0x7fff001fed6c = t701;
    *(uint8_t*)0x7fff001fed6b = t702;
    *(uint8_t*)0x7fff001fed6a = t703;
    *(uint8_t*)0x7fff001fed69 = t704;
    *(uint64_t*)0x7fff001fed68 = v10140;

    // 0x14182e5e0: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v10251;

    // 0x14182e5f9: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10293;

    // 0x14182e674: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xff000002;

    // 0x14182e67b: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xfffffe;

    // 0x14182e6a1: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x14182e6a9: test ecx, ecx
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x14182e6b3: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xff;

    // 0x14182e725: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t705;
    *(uint8_t*)0x7fff001fedd6 = t706;
    *(uint8_t*)0x7fff001fedd5 = t707;
    *(uint8_t*)0x7fff001fedd4 = t708;
    *(uint8_t*)0x7fff001fedd3 = t709;
    *(uint8_t*)0x7fff001fedd2 = t710;
    *(uint8_t*)0x7fff001fedd1 = t711;
    *(uint64_t*)0x7fff001fedd0 = v10728;

    // 0x14182ea7c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11728;

    // 0x14182ea99: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t712;
    *(uint8_t*)0x7fff001fedce = t713;
    *(uint8_t*)0x7fff001fedcd = t714;
    *(uint8_t*)0x7fff001fedcc = t715;
    *(uint8_t*)0x7fff001fedcb = t716;
    *(uint8_t*)0x7fff001fedca = t717;
    *(uint8_t*)0x7fff001fedc9 = t718;
    *(uint64_t*)0x7fff001fedc8 = v11763;

    // 0x14182eb69: movups xmmword ptr [r9 + r10], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x5605bdb25286167a;

    // 0x14182ebe3: mov edx, esi
    *(bytes<0>*)<sym> = t719;

    // 0x14182ebe5: and edx, 0xd4f4d
    *(bytes<0>*)<sym> = t720;

    // 0x14182ebeb: add edx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x14182ebed: neg edx
    *(bytes<0>*)<sym> = t722;

    // 0x14182ebef: add edx, esi
    *(bytes<0>*)<sym> = t723;

    // 0x14182ebf1: add edx, 0xff8d4f4d
    *(bytes<0>*)<sym> = t724;

    // 0x14182ebf7: lea edi, [rsi - 0x72b0b3]
    *(bytes<0>*)<sym> = t725;

    // 0x14182ec02: and edi, esi
    *(bytes<0>*)<sym> = t726;

    // 0x14182ec04: and edx, esi
    *(bytes<0>*)<sym> = t727;

    // 0x14182ec13: cmp edi, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x14182ec1c: adc r15d, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t729;

    // 0x14182ec23: sub r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t730;

    // 0x14182ec29: cmp edx, edi
    *(bytes<0>*)<sym> = t731;

    // 0x14182ec47: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fecc0 = v12286;

    // 0x14182ec4e: shr edi, 0x17
    *(bytes<0>*)<sym> = t732;

    // 0x14182ec58: lea ebx, [rdi + r8*2]
    *(bytes<0>*)<sym> = t733;

    // 0x14182ec5c: and ebx, 0xff9d34af
    *(bytes<0>*)<sym> = t734;

    // 0x14182ec65: add r8d, 0xffce9a57
    *(bytes<0>*)<sym> = t735;

    // 0x14182ec6f: and edi, r12d
    *(bytes<0>*)<sym> = t736;

    // 0x14182ec72: sub r8d, esi
    *(bytes<0>*)<sym> = t737;

    // 0x14182ec75: sub r8d, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x14182ec78: and r12d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x14182ec85: cmp r12d, edi
    *(bytes<0>*)<sym> = t740;

    // 0x14182ec8c: add ebx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x14182ec8e: neg ebx
    *(bytes<0>*)<sym> = t742;

    // 0x14182ec93: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t743;

    // 0x14182ec9d: and r9d, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14182eca0: or r9d, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x14182eca8: shr esi, 0x17
    *(bytes<0>*)<sym> = t746;

    // 0x14182ecb2: lea esi, [rsi + r8*2]
    *(bytes<0>*)<sym> = t747;

    // 0x14182ecb6: and esi, 0x6821
    *(bytes<0>*)<sym> = t748;

    // 0x14182ecbc: add esi, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x14182ecbf: cmp edi, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x14182eccf: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v12494;

    // 0x14182ecda: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t751;
    *(uint8_t*)0x7fff001fee4e = t752;
    *(uint8_t*)0x7fff001fee4d = t753;
    *(uint8_t*)0x7fff001fee4c = t754;
    *(uint8_t*)0x7fff001fee4b = t755;
    *(uint8_t*)0x7fff001fee4a = t756;
    *(uint8_t*)0x7fff001fee49 = t757;
    *(uint64_t*)0x7fff001fee48 = v12507;

    // 0x14182ece6: mov qword ptr [r12 + 0x18], rdi
    *(uint64_t*)0x7fff001fee58 = v12520;

    // 0x14182ecf2: mov qword ptr [r12 + 0x10], rdi
    *(uint64_t*)0x7fff001fee50 = v12533;

    // 0x14182ecfe: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t758;
    *(uint8_t*)0x7fff001fee76 = t759;
    *(uint8_t*)0x7fff001fee75 = t760;
    *(uint8_t*)0x7fff001fee74 = t761;
    *(uint8_t*)0x7fff001fee73 = t762;
    *(uint8_t*)0x7fff001fee72 = t763;
    *(uint8_t*)0x7fff001fee71 = t764;
    *(uint64_t*)0x7fff001fee70 = v12546;

    // 0x14182ed0a: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t765;
    *(uint8_t*)0x7fff001fee96 = t766;
    *(uint8_t*)0x7fff001fee95 = t767;
    *(uint8_t*)0x7fff001fee94 = t768;
    *(uint8_t*)0x7fff001fee93 = t769;
    *(uint8_t*)0x7fff001fee92 = t770;
    *(uint8_t*)0x7fff001fee91 = t771;
    *(uint64_t*)0x7fff001fee90 = v12559;

    // 0x14182ed16: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t772;
    *(uint8_t*)0x7fff001feece = t773;
    *(uint8_t*)0x7fff001feecd = t774;
    *(uint8_t*)0x7fff001feecc = t775;
    *(uint8_t*)0x7fff001feecb = t776;
    *(uint8_t*)0x7fff001feeca = t777;
    *(uint8_t*)0x7fff001feec9 = t778;
    *(uint64_t*)0x7fff001feec8 = v12572;

    // 0x14182ed22: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v12585;

    // 0x14182ed2e: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t779;
    *(uint8_t*)0x7fff001fef2e = t780;
    *(uint8_t*)0x7fff001fef2d = t781;
    *(uint8_t*)0x7fff001fef2c = t782;
    *(uint8_t*)0x7fff001fef2b = t783;
    *(uint8_t*)0x7fff001fef2a = t784;
    *(uint8_t*)0x7fff001fef29 = t785;
    *(uint64_t*)0x7fff001fef28 = v12598;

    // 0x14182ed3a: mov qword ptr [r12 + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v12611;

    // 0x14182ed46: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t786;
    *(uint8_t*)0x7fff001fef9e = t787;
    *(uint8_t*)0x7fff001fef9d = t788;
    *(uint8_t*)0x7fff001fef9c = t789;
    *(uint8_t*)0x7fff001fef9b = t790;
    *(uint8_t*)0x7fff001fef9a = t791;
    *(uint8_t*)0x7fff001fef99 = t792;
    *(uint64_t*)0x7fff001fef98 = v12624;

    // 0x14182ed4e: mov qword ptr [r12 + 0x168], r11
    *(uint64_t*)0x7fff001fefa8 = v12127;

    // 0x14182ed56: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12119;

    // 0x14182ed69: sub eax, esi
    *(bytes<0>*)<sym> = t793;

    // 0x14182ed78: add eax, 0x3410
    *(bytes<0>*)<sym> = t794;

    // 0x14182eda6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t795;
    *(uint8_t*)0x7fff001fefb6 = t796;
    *(uint8_t*)0x7fff001fefb5 = t797;
    *(uint8_t*)0x7fff001fefb4 = t798;
    *(uint8_t*)0x7fff001fefb3 = t799;
    *(uint8_t*)0x7fff001fefb2 = t800;
    *(uint8_t*)0x7fff001fefb1 = t801;
    *(uint64_t*)0x7fff001fefb0 = v12755;

    // 0x14182ee01: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v12844;

    // 0x14182ee09: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v12836;

    // 0x14182eea7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13016;

    // 0x14086c163: push rbp
    *(uint8_t*)0x7fff001fee37 = t802;
    *(uint8_t*)0x7fff001fee36 = t803;
    *(uint8_t*)0x7fff001fee35 = t804;
    *(uint8_t*)0x7fff001fee34 = t805;
    *(uint8_t*)0x7fff001fee33 = t806;
    *(uint8_t*)0x7fff001fee32 = t807;
    *(uint8_t*)0x7fff001fee31 = t808;
    *(uint64_t*)0x7fff001fee30 = v13171;

    // 0x14086c172: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x20;
    *(uint8_t*)0x7fff001fecf6 = 0x92;
    *(uint8_t*)0x7fff001fecf5 = 0xfc;
    *(uint8_t*)0x7fff001fecf4 = 0x5a;
    *(uint8_t*)0x7fff001fecf3 = 0x77;
    *(uint8_t*)0x7fff001fecf2 = 0x99;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v13198;

    // 0x14086c17e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t809;
    *(uint8_t*)0x7fff001fed06 = t810;
    *(uint8_t*)0x7fff001fed05 = t811;
    *(uint8_t*)0x7fff001fed04 = t812;
    *(uint8_t*)0x7fff001fed03 = t813;
    *(uint8_t*)0x7fff001fed02 = t814;
    *(uint8_t*)0x7fff001fed01 = t815;
    *(uint64_t*)0x7fff001fed00 = v13211;

    // 0x14086c18a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13224;

    // 0x14086c196: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13237;

    // 0x14086c1a2: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t816;
    *(uint8_t*)0x7fff001feca6 = t817;
    *(uint8_t*)0x7fff001feca5 = t818;
    *(uint8_t*)0x7fff001feca4 = t819;
    *(uint8_t*)0x7fff001feca3 = t820;
    *(uint8_t*)0x7fff001feca2 = t821;
    *(uint8_t*)0x7fff001feca1 = t822;
    *(uint64_t*)0x7fff001feca0 = v13250;

    // 0x14086c1c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8803e084d504c284;

    // 0x14086c1fd: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t823;
    *(uint8_t*)0x7fff001fec9e = t824;
    *(uint8_t*)0x7fff001fec9d = t825;
    *(uint8_t*)0x7fff001fec9c = t826;
    *(uint8_t*)0x7fff001fec9b = t827;
    *(uint8_t*)0x7fff001fec9a = t828;
    *(uint8_t*)0x7fff001fec99 = t829;
    *(uint64_t*)0x7fff001fec98 = v13325;

    // 0x14086c210: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v13342;

    // 0x14086c21f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t830;
    *(uint8_t*)0x7fff001fed56 = t831;
    *(uint8_t*)0x7fff001fed55 = t832;
    *(uint8_t*)0x7fff001fed54 = t833;
    *(uint8_t*)0x7fff001fed53 = t834;
    *(uint8_t*)0x7fff001fed52 = t835;
    *(uint8_t*)0x7fff001fed51 = t836;
    *(uint64_t*)0x7fff001fed50 = v13355;

    // 0x14086c22e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13368;

    // 0x14086c245: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13383;

    // 0x14086c254: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t837;
    *(uint8_t*)0x7fff001fec76 = t838;
    *(uint8_t*)0x7fff001fec75 = t839;
    *(uint8_t*)0x7fff001fec74 = t840;
    *(uint8_t*)0x7fff001fec73 = t841;
    *(uint8_t*)0x7fff001fec72 = t842;
    *(uint8_t*)0x7fff001fec71 = t843;
    *(uint64_t*)0x7fff001fec70 = v13396;

    // 0x14086c263: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t844;
    *(uint8_t*)0x7fff001fed46 = t845;
    *(uint8_t*)0x7fff001fed45 = t846;
    *(uint8_t*)0x7fff001fed44 = t847;
    *(uint8_t*)0x7fff001fed43 = t848;
    *(uint8_t*)0x7fff001fed42 = t849;
    *(uint8_t*)0x7fff001fed41 = t850;
    *(uint64_t*)0x7fff001fed40 = v13409;

    // 0x14086c272: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v13422;

    // 0x14086c281: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13435;

    // 0x14086c290: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t851;
    *(uint8_t*)0x7fff001fee06 = t852;
    *(uint8_t*)0x7fff001fee05 = t853;
    *(uint8_t*)0x7fff001fee04 = t854;
    *(uint8_t*)0x7fff001fee03 = t855;
    *(uint8_t*)0x7fff001fee02 = t856;
    *(uint8_t*)0x7fff001fee01 = t857;
    *(uint64_t*)0x7fff001fee00 = v13448;

    // 0x14086c29c: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13461;

    // 0x14086c2ab: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13474;

    // 0x14086c2b2: mov qword ptr [rdx + r13], rax
    *(uint8_t*)0x7fff001fed97 = t858;
    *(uint8_t*)0x7fff001fed96 = t859;
    *(uint8_t*)0x7fff001fed95 = t860;
    *(uint8_t*)0x7fff001fed94 = t861;
    *(uint8_t*)0x7fff001fed93 = t862;
    *(uint8_t*)0x7fff001fed92 = t863;
    *(uint8_t*)0x7fff001fed91 = t864;
    *(uint64_t*)0x7fff001fed90 = v13381;

    // 0x14086c2d7: mov qword ptr [rdx + r13], r15
    *(uint8_t*)0x7fff001fed97 = t816;
    *(uint8_t*)0x7fff001fed96 = t817;
    *(uint8_t*)0x7fff001fed95 = t818;
    *(uint8_t*)0x7fff001fed94 = t819;
    *(uint8_t*)0x7fff001fed93 = t820;
    *(uint8_t*)0x7fff001fed92 = t821;
    *(uint8_t*)0x7fff001fed91 = t822;
    *(uint64_t*)0x7fff001fed90 = v13250;

    // 0x14086c2fc: mov qword ptr [rdx + r13], r14
    *(uint8_t*)0x7fff001fed97 = t823;
    *(uint8_t*)0x7fff001fed96 = t824;
    *(uint8_t*)0x7fff001fed95 = t825;
    *(uint8_t*)0x7fff001fed94 = t826;
    *(uint8_t*)0x7fff001fed93 = t827;
    *(uint8_t*)0x7fff001fed92 = t828;
    *(uint8_t*)0x7fff001fed91 = t829;
    *(uint64_t*)0x7fff001fed90 = v13325;

    // 0x14086c321: mov qword ptr [rdx + r13], r8
    *(uint8_t*)0x7fff001fed97 = t844;
    *(uint8_t*)0x7fff001fed96 = t845;
    *(uint8_t*)0x7fff001fed95 = t846;
    *(uint8_t*)0x7fff001fed94 = t847;
    *(uint8_t*)0x7fff001fed93 = t848;
    *(uint8_t*)0x7fff001fed92 = t849;
    *(uint8_t*)0x7fff001fed91 = t850;
    *(uint64_t*)0x7fff001fed90 = v13409;

    // 0x14086c346: mov qword ptr [rdx + r13], r10
    *(uint64_t*)0x7fff001fed90 = v13383;

    // 0x14086c36b: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fed97 = t837;
    *(uint8_t*)0x7fff001fed96 = t838;
    *(uint8_t*)0x7fff001fed95 = t839;
    *(uint8_t*)0x7fff001fed94 = t840;
    *(uint8_t*)0x7fff001fed93 = t841;
    *(uint8_t*)0x7fff001fed92 = t842;
    *(uint8_t*)0x7fff001fed91 = t843;
    *(uint64_t*)0x7fff001fed90 = v13396;

    // 0x14086c382: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0xb0;
    *(uint8_t*)0x7fff001fecae = 0x25;
    *(uint8_t*)0x7fff001fecad = 0xab;
    *(uint8_t*)0x7fff001fecac = 0x40;
    *(uint8_t*)0x7fff001fecab = 0x39;
    *(uint8_t*)0x7fff001fecaa = 0x7;
    *(uint8_t*)0x7fff001feca9 = 0xd0;
    *(uint64_t*)0x7fff001feca8 = v13263;

    // 0x14086c3e6: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v13813;

    // 0x14086c3f3: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x1ff800;

    // 0x14086c3fb: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x70;

    // 0x14086c41e: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c432: mov qword ptr [r10 + rax], r11
    *(uint8_t*)0x7fff001fed97 = 0x8d;
    *(uint8_t*)0x7fff001fed96 = 0x62;
    *(uint8_t*)0x7fff001fed95 = 0x65;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x10;
    *(uint8_t*)0x7fff001fed92 = 0x34;
    *(uint8_t*)0x7fff001fed91 = 0x3e;
    *(uint64_t*)0x7fff001fed90 = v13771;

    // 0x14086c457: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13977;

    // 0x14086c45b: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c47f: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x7a;
    *(uint8_t*)0x7fff001fedd6 = 0x75;
    *(uint8_t*)0x7fff001fedd5 = 0x81;
    *(uint8_t*)0x7fff001fedd4 = 0x23;
    *(uint8_t*)0x7fff001fedd3 = 0x2b;
    *(uint8_t*)0x7fff001fedd2 = 0x7a;
    *(uint8_t*)0x7fff001fedd1 = 0xed;
    *(uint64_t*)0x7fff001fedd0 = v13717;

    // 0x14086c4d2: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v13284;

    // 0x14086c4d6: mov qword ptr [r10 + r8], rdi
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v14120;

    // 0x14086c4ea: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x1ff000;

    // 0x14086c4ed: cmp edi, edx
    *(bytes<0>*)<sym> = 0xf8;

    // 0x14086c50e: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c531: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c534: mov dword ptr [rbp - 0x40], r14d
    *(uint32_t*)0x7fff001fedf0 = 0x1f;

    // 0x14086c566: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v13785;

    // 0x14086c575: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x100;

    // 0x14086c58e: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c597: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v13920;

    // 0x14086c5b8: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c5ef: cmp r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x108;

    // 0x14086c603: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c624: cmp dword ptr [rbp - 0x40], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086c62b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14618;

    // 0x14086c636: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14631;

    // 0x14086c667: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14688;

    // 0x14086c685: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t865;
    *(uint8_t*)0x7fff001fee2e = t866;
    *(uint8_t*)0x7fff001fee2d = t867;
    *(uint8_t*)0x7fff001fee2c = t868;
    *(uint8_t*)0x7fff001fee2b = t869;
    *(uint8_t*)0x7fff001fee2a = t870;
    *(uint8_t*)0x7fff001fee29 = t871;
    *(uint64_t*)0x7fff001fee28 = v14707;

    // 0x14086c697: cmp rax, r8
    *(bytes<0>*)<sym> = t872;

    // 0x14086c69a: mov ecx, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x14086c69d: adc ecx, 0
    *(bytes<0>*)<sym> = t874;

    // 0x14086c6c2: cmp r8, 0x1e
    *(bytes<0>*)<sym> = t875;

    // 0x14086c6c6: mov ecx, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x14086c6c9: adc ecx, 0
    *(bytes<0>*)<sym> = t876;

    // 0x14086c723: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v12492;

    // 0x14086c74e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf3c79f1ecaff3da0;

    // 0x14086c757: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14086c78c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v14969;

    // 0x14086c79c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb07ae4619fd23d82;

    // 0x14086c7a3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v15096;

    // 0x14086c7e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda6ed4c84fabb7e7;

    // 0x14086c7f3: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14086c7fe: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15201;

    // 0x14086c827: cmp rsi, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t877;

    // 0x14086c82b: mov r8d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x14086c82e: adc r8d, 0
    *(bytes<0>*)<sym> = t878;

    // 0x14086c83b: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x19;

    // 0x14086c844: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15113;

    // 0x14086c954: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v15627;

    // 0x14086c975: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14086c98d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14086c9b5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x14086c9e9: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t879;

    // 0x14086c9ed: adc r9d, 0
    *(bytes<0>*)<sym> = t880;

    // 0x14086c9fe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15849;

    // 0x14086cb2b: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14086cb44: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14086cb6b: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x14086cbab: cmp rsi, rcx
    *(bytes<0>*)<sym> = v16368;

    // 0x14086cc2e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086cc35: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v16554;

    // 0x14086cc46: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16413;

    // 0x14086cc6f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16516;

    // 0x14086cc82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086cc89: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14086ccca: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086ccd5: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x14086cd0a: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14086cd21: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x14086cd46: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x14086cd84: cmp rsi, rcx
    *(bytes<0>*)<sym> = v16977;

    // 0x14086ce02: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086ce0b: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x14086ce1b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16984;

    // 0x14086ce47: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v17070;

    // 0x14086ce57: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086ce61: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x14086cea2: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086cead: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14086cfec: cmp r11, rcx
    *(bytes<0>*)<sym> = t881;

    // 0x14086cff7: and ecx, esi
    *(bytes<0>*)<sym> = t882;

    // 0x14086d037: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x27;
    *(uint8_t*)0x7fff001fecc6 = 0x72;
    *(uint8_t*)0x7fff001fecc5 = 0x76;
    *(uint8_t*)0x7fff001fecc4 = 0x61;
    *(uint8_t*)0x7fff001fecc3 = 0x12;
    *(uint8_t*)0x7fff001fecc2 = 0xae;
    *(uint8_t*)0x7fff001fecc1 = 0xda;
    *(uint64_t*)0x7fff001fecc0 = v17816;

    // 0x14086d05b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17863;

    // 0x14086d066: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v17876;

    // 0x14086d074: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t883;
    *(uint8_t*)0x7fff001fed0e = t884;
    *(uint8_t*)0x7fff001fed0d = t885;
    *(uint8_t*)0x7fff001fed0c = t886;
    *(uint8_t*)0x7fff001fed0b = t887;
    *(uint8_t*)0x7fff001fed0a = t888;
    *(uint8_t*)0x7fff001fed09 = t889;
    *(uint64_t*)0x7fff001fed08 = v17893;

    // 0x14086d0fd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18057;

    // 0x14086d108: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v18077;

    // 0x14086d11b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9deea5de9ea26566;

    // 0x14086d15d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb887f8c857fc0824;

    // 0x14086d1a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeca1700ba574fd2c;

    // 0x14086d1b6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18283;

    // 0x14086d1e9: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x3b;
    *(uint8_t*)0x7fff001fecce = 0xe2;
    *(uint8_t*)0x7fff001feccd = 0x50;
    *(uint8_t*)0x7fff001feccc = 0x8b;
    *(uint8_t*)0x7fff001feccb = 0xc8;
    *(uint8_t*)0x7fff001fecca = 0x56;
    *(uint8_t*)0x7fff001fecc9 = 0x4d;
    *(uint64_t*)0x7fff001fecc8 = v18352;

    // 0x14086d208: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t890;
    *(uint8_t*)0x7fff001fed8e = t891;
    *(uint8_t*)0x7fff001fed8d = t892;
    *(uint8_t*)0x7fff001fed8c = t893;
    *(uint8_t*)0x7fff001fed8b = t894;
    *(uint8_t*)0x7fff001fed8a = t895;
    *(uint8_t*)0x7fff001fed89 = t896;
    *(uint64_t*)0x7fff001fed88 = v17928;

    // 0x14086d288: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18547;

    // 0x14086d29f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c1f7792cfe037da;

    // 0x14086d2a9: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14086d2df: mov dword ptr [rbp - 0x10], r12d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14086d2f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdf328cf4f2db58d1;

    // 0x14086d2f8: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14086d336: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x250fd99e2b78a21e;

    // 0x14086d343: mov dword ptr [rbp - 0x108], ebx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14086d375: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x9d;
    *(uint8_t*)0x7fff001fedae = 0xc;
    *(uint8_t*)0x7fff001fedad = 0xe;
    *(uint8_t*)0x7fff001fedac = 0x4d;
    *(uint8_t*)0x7fff001fedab = 0x5;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v18834;

    // 0x14086d3fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19003;

    // 0x14086d416: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086d41d: mov dword ptr [rbp - 0x104], r14d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x14086d460: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086d467: mov dword ptr [rbp - 0xfc], r10d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x14086d47b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18772;

    // 0x14086d4b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086d4b6: mov dword ptr [rbp - 0x100], ebx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x14086d511: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x45;
    *(uint8_t*)0x7fff001fecd6 = 0xc;
    *(uint8_t*)0x7fff001fecd5 = 0xd4;
    *(uint8_t*)0x7fff001fecd4 = 0x17;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x8e;
    *(uint8_t*)0x7fff001fecd1 = 0xbb;
    *(uint64_t*)0x7fff001fecd0 = v19337;

    // 0x14086d585: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x88;
    *(uint8_t*)0x7fff001fecde = 0x4c;
    *(uint8_t*)0x7fff001fecdd = 0x95;
    *(uint8_t*)0x7fff001fecdc = 0x7f;
    *(uint8_t*)0x7fff001fecdb = 0x6c;
    *(uint8_t*)0x7fff001fecda = 0x73;
    *(uint8_t*)0x7fff001fecd9 = 0xf1;
    *(uint64_t*)0x7fff001fecd8 = v19483;

    // 0x14086d59b: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19509;

    // 0x14086d5b3: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x86;
    *(uint8_t*)0x7fff001fece6 = 0x7;
    *(uint8_t*)0x7fff001fece5 = 0x26;
    *(uint8_t*)0x7fff001fece4 = 0x82;
    *(uint8_t*)0x7fff001fece3 = 0xd3;
    *(uint8_t*)0x7fff001fece2 = 0x76;
    *(uint8_t*)0x7fff001fece1 = 0xd0;
    *(uint64_t*)0x7fff001fece0 = v19505;

    // 0x14086d5e4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19629;

    // 0x14086d622: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x3a;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x29;
    *(uint8_t*)0x7fff001fed83 = 0xa7;
    *(uint8_t*)0x7fff001fed82 = 0x3d;
    *(uint8_t*)0x7fff001fed81 = 0xf4;
    *(uint64_t*)0x7fff001fed80 = v19705;

    // 0x14086d673: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19687;

    // 0x14086d67a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t897;
    *(uint8_t*)0x7fff001fee06 = t898;
    *(uint8_t*)0x7fff001fee05 = t899;
    *(uint8_t*)0x7fff001fee04 = t900;
    *(uint8_t*)0x7fff001fee03 = t901;
    *(uint8_t*)0x7fff001fee02 = t902;
    *(uint8_t*)0x7fff001fee01 = t903;
    *(uint64_t*)0x7fff001fee00 = v19862;

    // 0x14086d695: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19887;

    // 0x14086d6dd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19974;

    // 0x14086d73e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20074;

    // 0x14086d746: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v20092;

    // 0x14086d758: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20122;

    // 0x14086d7d6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20247;

    // 0x14086d877: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t904;
    *(uint8_t*)0x7fff001fee06 = t905;
    *(uint8_t*)0x7fff001fee05 = t906;
    *(uint8_t*)0x7fff001fee04 = t907;
    *(uint8_t*)0x7fff001fee03 = t908;
    *(uint8_t*)0x7fff001fee02 = t909;
    *(uint8_t*)0x7fff001fee01 = t910;
    *(uint64_t*)0x7fff001fee00 = v20484;

    // 0x14086d882: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t904;
    *(uint8_t*)0x7fff001fee46 = t905;
    *(uint8_t*)0x7fff001fee45 = t906;
    *(uint8_t*)0x7fff001fee44 = t907;
    *(uint8_t*)0x7fff001fee43 = t908;
    *(uint8_t*)0x7fff001fee42 = t909;
    *(uint8_t*)0x7fff001fee41 = t910;
    *(uint64_t*)0x7fff001fee40 = v20484;

    // 0x14086d885: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t911;
    *(uint8_t*)0x7fff001fee4e = t912;
    *(uint8_t*)0x7fff001fee4d = t913;
    *(uint8_t*)0x7fff001fee4c = t914;
    *(uint8_t*)0x7fff001fee4b = t915;
    *(uint8_t*)0x7fff001fee4a = t916;
    *(uint8_t*)0x7fff001fee49 = t917;
    *(uint64_t*)0x7fff001fee48 = v20114;

    // 0x14086d889: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20405;

    // 0x14086d89b: mov qword ptr [rsi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20546;

    // 0x14086d89f: mov qword ptr [rsi + 0x18], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v20554;

    // 0x14086d8d0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20618;

    // 0x14086d8db: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v20640;

    // 0x14086d929: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20743;

    // 0x14086da12: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x3907d000;

    // 0x14086da65: mov qword ptr [r13 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v21090;

    // 0x14086dad6: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t918;
    *(uint8_t*)0x7fff001fef2e = t919;
    *(uint8_t*)0x7fff001fef2d = t920;
    *(uint8_t*)0x7fff001fef2c = t921;
    *(uint8_t*)0x7fff001fef2b = t922;
    *(uint8_t*)0x7fff001fef2a = t923;
    *(uint8_t*)0x7fff001fef29 = t924;
    *(uint64_t*)0x7fff001fef28 = v21197;

    // 0x14086db29: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21302;

    // 0x14086db5c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21234;

    // 0x14086dd23: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v21893;

    // 0x14086dd64: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v21988;

    // 0x14086dd87: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22025;

    // 0x14086de1c: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v22166;

    // 0x14086ded6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22384;

    // 0x14086e003: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v22376;

    // 0x14086e018: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v22723;

    // 0x14086e032: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v22746;

    // 0x14086e03a: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v22754;

    // 0x14086e159: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v23118;

    // 0x14086e17c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v23148;

    // 0x14086e19f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t925;
    *(uint8_t*)0x7fff001fefee = t926;
    *(uint8_t*)0x7fff001fefed = t927;
    *(uint8_t*)0x7fff001fefec = t928;
    *(uint8_t*)0x7fff001fefeb = t929;
    *(uint8_t*)0x7fff001fefea = t930;
    *(uint8_t*)0x7fff001fefe9 = t931;
    *(uint64_t*)0x7fff001fefe8 = v23179;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v23302;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t932;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v22763;
    *(uint8_t*)0x7fff001ff0e6 = v22764;
    *(uint8_t*)0x7fff001ff0e5 = v22765;
    *(uint8_t*)0x7fff001ff0e4 = v22766;
    *(uint8_t*)0x7fff001ff0e3 = v22767;
    *(uint8_t*)0x7fff001ff0e2 = v22768;
    *(uint8_t*)0x7fff001ff0e1 = v22769;
    *(uint8_t*)0x7fff001ff0e0 = v22770;
    *(uint8_t*)0x7fff001ff0df = v12764;
    *(uint8_t*)0x7fff001ff0de = v12765;
    *(uint8_t*)0x7fff001ff0dd = v12766;
    *(uint8_t*)0x7fff001ff0dc = v12767;
    *(uint8_t*)0x7fff001ff0db = v12768;
    *(uint8_t*)0x7fff001ff0da = v12769;
    *(uint8_t*)0x7fff001ff0d9 = v12770;
    *(uint128_t*)0x7fff001ff0d8 = v23388;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
```
