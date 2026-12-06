# Devirtualized pseudocode — chain bdll_1803f3b9b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3b9b` |
| seed | `0xe92596b26d532065` |
| insns_emulated | `3671` |
| expected_insns | `1389` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x153b3e3d00eca94a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1326 |
| raw mem_writes | 5929 |
| stmts after lifting | 2983 |
| constant-only writes before fold | 1588 |
| constant-only writes after fold  | 1588 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 876 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0x3e69b1b5cc6e75dc
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x153b3e3d00eca94c
```

## CSE common sub-expressions

```
    t1 = (v4346 - v4065)
    t2 = (v4348 - v4339)
    t3 = (v4375 + v4367)
    t4 = (v4742 - v4740)
    t5 = (v4744 + v4339)
    t6 = (v4760 + v4752)
    t7 = (v4762 + v4770)
    t8 = (v3832 - v4782)
    t9 = (v4792 + v4800)
   t10 = (v4830 + v4782)
   t11 = (v4838 - v4860)
   t12 = (v4850 - v4860)
   t13 = (v4886 + v4796)
   t14 = (v4860 + v4904)
   t15 = (v5336 + v5334)
   t16 = (v5338 + v5326)
   t17 = (v5354 + v5346)
   t18 = (v5364 + v3787)
   t19 = (v5356 + v5374)
   t20 = (v5435 - v5443)
   t21 = (v5455 + v5447)
   t22 = (v5467 - v5443)
   t23 = (v5495 + v5487)
   t24 = (v5505 + v5443)
   t25 = (v5630 ^ v5626)
   t26 = (v5632 * v5626)
   t27 = (v5643 >> 0x3c)
   t28 = (v5652 >> 0x20)
   t29 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
   t30 = (v5661 ^ v5639)
   t31 = (v5679 ^ v5677)
   t32 = (v5681 * v5677)
   t33 = (v5692 >> 0x3c)
   t34 = (v5701 >> 0x20)
   t35 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
   t36 = (v5675 * v5626)
   t37 = (v5710 ^ v5688)
   t38 = (v5721 * v5677)
   t39 = (v5734 ^ v5732)
   t40 = (v5736 * v5732)
   t41 = (v5747 >> 0x3c)
   t42 = (v5756 >> 0x20)
   t43 = (v5758 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
   t44 = (v5765 ^ v5743)
   t45 = (v5772 * v5732)
   t46 = (v5779 ^ v5728)
   t47 = (v5790 ^ v5783)
   t48 = (v5801 ^ v5799)
   t49 = (v5803 * v5799)
   t50 = (v5814 >> 0x3c)
   t51 = (v5823 >> 0x20)
   t52 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
   t53 = (v5832 ^ v5810)
   t54 = (v5839 * v5799)
   t55 = (v5846 ^ v5728)
   t56 = (v5857 ^ v5850)
   t57 = (v5717 ^ v5728)
   t58 = (v5884 + v5866)
   t59 = (v5859 | v5792)
   t60 = concat(0x0, ((v5906 == 1) ? 0x1 : 0x0))
   t61 = (v5912 ^ v5910)
   t62 = (v5914 * v5910)
   t63 = (v5925 >> 0x3c)
   t64 = (v5934 >> 0x20)
   t65 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
   t66 = (v5943 ^ v5921)
   t67 = (v5950 * v5910)
   t68 = (v5957 ^ v5728)
   t69 = concat(0x0, ((v5976 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5982)
   t71 = (v5886 * v5990)
   t72 = (v6094 - v6090)
   t73 = (v6104 + v6090)
   t74 = (v6083 - v6108)
   t75 = (v6166 + v6116)
   t76 = (v6307 + v6108)
   t77 = (v6534 - v6490)
   t78 = (v6550 - v6490)
   t79 = (v6570 ^ v6568)
   t80 = (v6572 * v6568)
   t81 = (v6583 >> 0x3c)
   t82 = (v6592 >> 0x20)
   t83 = (v6594 >> (zext<64>(extract<7:0>(v6585)) & 0x3f))
   t84 = (v6608 + v6560)
   t85 = (v6601 ^ v6579)
   t86 = (v6618 * v6568)
   t87 = (v6631 ^ v6629)
   t88 = (v6633 * v6629)
   t89 = (v6644 >> 0x3c)
   t90 = (v6653 >> 0x20)
   t91 = (v6655 >> (zext<64>(extract<7:0>(v6646)) & 0x3f))
   t92 = (v6662 ^ v6640)
   t93 = (v6669 * v6629)
   t94 = (v6676 ^ v6625)
   t95 = concat(0x0, ((v6710 == 0) ? 0x1 : 0x0))
   t96 = (v6720 ^ v6718)
   t97 = (v6722 * v6718)
   t98 = (v6733 >> 0x3c)
   t99 = (v6742 >> 0x20)
  t100 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t101 = (v6751 ^ v6729)
  t102 = (v6758 * v6718)
  t103 = (v6765 ^ v6625)
  t104 = concat(0xb56e980be0ca5c, ((v6784 == 0) ? 0x1 : 0x0))
  t105 = (v6794 ^ v6792)
  t106 = (v6796 * v6792)
  t107 = (v6807 >> 0x3c)
  t108 = (v6816 >> 0x20)
  t109 = (v6818 >> (zext<64>(extract<7:0>(v6809)) & 0x3f))
  t110 = (v6825 ^ v6803)
  t111 = (v6832 * v6792)
  t112 = (v6839 ^ v6625)
  t113 = zext<?>(v6850)
  t114 = concat(extract<63:8>(v6851), (((v6784 == 0) ? 0x1 : 0x0) | ((v6710 == 0) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v6803), ((v6868 == 0) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v6851), ((((v6784 == 0) ? 0x1 : 0x0) | ((v6710 == 0) ? 0x1 : 0x0)) | ((v6868 == 0) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v6851), 0x0)
  t118 = (v6920 - v6912)
  t119 = (v6957 - v6949)
  t120 = (v6490 + v2805)
  t121 = (v6999 + v6991)
  t122 = (v7061 - v7063)
  t123 = (v7174 + v7063)
  t124 = (v7197 + v2974)
  t125 = (v3104 + v3787)
  t126 = (v7199 - v7216)
  t127 = (v7214 - v7216)
  t128 = (v7216 + v3767)
  t129 = (v7264 + v7256)
  t130 = zext<?>(v7319)
  t131 = zext<?>(v7322)
  t132 = zext<?>(v7330)
  t133 = zext<?>(v7339)
  t134 = zext<?>(v7344)
  t135 = zext<?>(v7352)
  t136 = zext<?>(v7361)
  t137 = zext<?>(v7370)
  t138 = zext<?>(v7379)
  t139 = (v7387 >> 0x17)
  t140 = (v7396 >> 0x16)
  t141 = zext<?>(v7405)
  t142 = concat(0x0, ((v7422 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v7439) & ~(v7443)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7464)
  t145 = zext<?>(v7475)
  t146 = zext<?>(v7480)
  t147 = zext<?>(v7488)
  t148 = zext<?>(v7497)
  t149 = zext<?>(v7506)
  t150 = (v7498 << 0x17)
  t151 = (v7380 | v7514)
  t152 = (v7530 >> 0x2e)
  t153 = (v7528 >> 0x2d)
  t154 = zext<?>(v7546)
  t155 = concat(0x0, ((v7563 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((v7583 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7587)
  t158 = zext<?>(v7595)
  t159 = zext<?>(v7603)
  t160 = zext<?>(v7611)
  t161 = concat(0x0, ((v7632 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7636)
  t163 = concat(0x0, (((~(v7653) & ~(v7657)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7678)
  t165 = zext<?>(v7686)
  t166 = zext<?>(v7694)
  t167 = zext<?>(v7703)
  t168 = (v7712 & v7521)
  t169 = zext<?>(v7721)
  t170 = (v7722 << 0x2e)
  t171 = (v7714 | v7730)
  t172 = -(v7737)
  t173 = (v7760 + v7737)
  t174 = zext<?>(v7924)
  t175 = zext<?>(v7932)
  t176 = zext<?>(v7941)
  t177 = zext<?>(v7946)
  t178 = (v7955 >> 0x15)
  t179 = zext<?>(v7973)
  t180 = zext<?>(v7981)
  t181 = zext<?>(v7986)
  t182 = zext<?>(v7994)
  t183 = zext<?>(v8002)
  t184 = (v8012 >> 0x16)
  t185 = zext<?>(v8030)
  t186 = zext<?>(v8033)
  t187 = concat(0x0, (((~(v8050) & ~(v8054)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v8092)
  t190 = zext<?>(v8103)
  t191 = zext<?>(v8112)
  t192 = (v8113 << 0x16)
  t193 = (v8003 | v8123)
  t194 = (v8137 >> 0x2b)
  t195 = zext<?>(v8155)
  t196 = zext<?>(v8165)
  t197 = zext<?>(v8173)
  t198 = (v7922 >> 0x2c)
  t199 = concat(0x0, (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v8212)
  t201 = concat(0x0, ((v8233 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8237)
  t203 = zext<?>(v8245)
  t204 = concat(0x0, (((~(v8262) & ~(v8266)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8270)
  t206 = zext<?>(v8279)
  t207 = concat(0x0, ((v8300 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8304)
  t209 = zext<?>(v8312)
  t210 = zext<?>(v8320)
  t211 = zext<?>(v8329)
  t212 = zext<?>(v8338)
  t213 = zext<?>(v8347)
  t214 = (v8348 << 0x2c)
  t215 = (v8130 & v8363)
  t216 = (v8365 | v8356)
  t217 = (v8379 - v8381)
  t218 = -(v8381)
  t219 = (v8405 - v8381)
  t220 = (v8381 + v8391)
  t221 = (v8397 - v8391)
  t222 = (v8407 - v8391)
  t223 = (v8856 + v8803)
  t224 = (v8858 - v8852)
  t225 = (v8803 + v8874)
  t226 = (v8876 - v8852)
  t227 = -(v8874)
  t228 = (v8975 - v8961)
  t229 = (v8961 + v8971)
  t230 = (v8977 - v8971)
  t231 = (v9001 + v8985)
  t232 = (v9033 - v9026)
  t233 = (v9043 + v9035)
  t234 = (v9110 + v9104)
  t235 = (v9137 - v9139)
  t236 = (v9139 + v9151)
  t237 = (v9141 - v9151)
  t238 = (v8372 - v9155)
  t239 = (v9155 + v9179)
  t240 = (v9163 - v9179)
  t241 = concat(0x0, (((v6710 == 0) ? 0x1 : 0x0) | ((v6868 == 0) ? 0x1 : 0x0)))
  t242 = concat(0x0, ((((v6710 == 0) ? 0x1 : 0x0) | ((v6868 == 0) ? 0x1 : 0x0)) | ((v6784 == 0) ? 0x1 : 0x0)))
  t243 = (v9681 - v9679)
  t244 = (v9691 + v9683)
  t245 = -(v9715)
  t246 = (v9725 - v9727)
  t247 = (v9703 + v9729)
  t248 = (v9757 + v9749)
  t249 = (v9679 + v9727)
  t250 = (v9791 + v9783)
  t251 = (v9868 * v9870)
  t252 = (v9876 * v9870)
  t253 = (v9882 + v9878)
  t254 = (v9878 - v9892)
  t255 = (v9904 + v9896)
  t256 = (v9896 - v9914)
  t257 = (v9926 + v9918)
  t258 = (v9940 + v9948)
  t259 = (v9964 + v9956)
  t260 = (v9978 + v9948)
  t261 = (v9872 + v9837)
  t262 = (v9998 + v9892)
  t263 = (v10006 + v9914)
  t264 = (v10046 + v7031)
  t265 = (v10062 + v10054)
  t266 = (v10248 * v10246)
  t267 = (v10254 >> 0x20)
  t268 = (v10263 >> 0x3c)
  t269 = (v10256 >> (zext<64>(extract<7:0>(v10265)) & 0x3f))
  t270 = (v10272 ^ v10250)
  t271 = (v10281 * v10246)
  t272 = (v10288 ^ v10244)
  t273 = (v10299 * v10292)
  t274 = -(v10301)
  t275 = (v10317 * v10292)
  t276 = -(v10319)
  t277 = (v10335 * v10292)
  t278 = -(v10337)
  t279 = (v10353 * v10292)
  t280 = (v10359 ^ v10244)
  t281 = (v10361 ^ v10355)
  t282 = (v10375 * v10292)
  t283 = (v10381 - v10377)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2247)
  t341 = extract<55:48>(v2247)
  t342 = extract<47:40>(v2247)
  t343 = extract<39:32>(v2247)
  t344 = extract<31:24>(v2247)
  t345 = extract<23:16>(v2247)
  t346 = extract<15:8>(v2247)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2818)
  t369 = extract<55:48>(v2818)
  t370 = extract<47:40>(v2818)
  t371 = extract<39:32>(v2818)
  t372 = extract<31:24>(v2818)
  t373 = extract<23:16>(v2818)
  t374 = extract<15:8>(v2818)
  t375 = extract<63:56>(v2926)
  t376 = extract<55:48>(v2926)
  t377 = extract<47:40>(v2926)
  t378 = extract<39:32>(v2926)
  t379 = extract<31:24>(v2926)
  t380 = extract<23:16>(v2926)
  t381 = extract<15:8>(v2926)
  t382 = extract<63:56>(v2959)
  t383 = extract<55:48>(v2959)
  t384 = extract<47:40>(v2959)
  t385 = extract<39:32>(v2959)
  t386 = extract<31:24>(v2959)
  t387 = extract<23:16>(v2959)
  t388 = extract<15:8>(v2959)
  t389 = extract<63:56>(v2974)
  t390 = extract<55:48>(v2974)
  t391 = extract<47:40>(v2974)
  t392 = extract<39:32>(v2974)
  t393 = extract<31:24>(v2974)
  t394 = extract<23:16>(v2974)
  t395 = extract<15:8>(v2974)
  t396 = extract<63:56>(v2987)
  t397 = extract<55:48>(v2987)
  t398 = extract<47:40>(v2987)
  t399 = extract<39:32>(v2987)
  t400 = extract<31:24>(v2987)
  t401 = extract<23:16>(v2987)
  t402 = extract<15:8>(v2987)
  t403 = extract<63:56>(v3000)
  t404 = extract<55:48>(v3000)
  t405 = extract<47:40>(v3000)
  t406 = extract<39:32>(v3000)
  t407 = extract<31:24>(v3000)
  t408 = extract<23:16>(v3000)
  t409 = extract<15:8>(v3000)
  t410 = extract<63:56>(v3013)
  t411 = extract<55:48>(v3013)
  t412 = extract<47:40>(v3013)
  t413 = extract<39:32>(v3013)
  t414 = extract<31:24>(v3013)
  t415 = extract<23:16>(v3013)
  t416 = extract<15:8>(v3013)
  t417 = extract<63:56>(v3039)
  t418 = extract<55:48>(v3039)
  t419 = extract<47:40>(v3039)
  t420 = extract<39:32>(v3039)
  t421 = extract<31:24>(v3039)
  t422 = extract<23:16>(v3039)
  t423 = extract<15:8>(v3039)
  t424 = extract<63:56>(v3067)
  t425 = extract<55:48>(v3067)
  t426 = extract<47:40>(v3067)
  t427 = extract<39:32>(v3067)
  t428 = extract<31:24>(v3067)
  t429 = extract<23:16>(v3067)
  t430 = extract<15:8>(v3067)
  t431 = extract<63:56>(v3104)
  t432 = extract<55:48>(v3104)
  t433 = extract<47:40>(v3104)
  t434 = extract<39:32>(v3104)
  t435 = extract<31:24>(v3104)
  t436 = extract<23:16>(v3104)
  t437 = extract<15:8>(v3104)
  t438 = extract<63:56>(v3052)
  t439 = extract<55:48>(v3052)
  t440 = extract<47:40>(v3052)
  t441 = extract<39:32>(v3052)
  t442 = extract<31:24>(v3052)
  t443 = extract<23:16>(v3052)
  t444 = extract<15:8>(v3052)
  t445 = extract<63:56>((v3104 + v3787))
  t446 = extract<55:48>((v3104 + v3787))
  t447 = extract<47:40>((v3104 + v3787))
  t448 = extract<39:32>((v3104 + v3787))
  t449 = extract<31:24>((v3104 + v3787))
  t450 = extract<23:16>((v3104 + v3787))
  t451 = extract<15:8>((v3104 + v3787))
  t452 = extract<63:56>(v3953)
  t453 = extract<55:48>(v3953)
  t454 = extract<47:40>(v3953)
  t455 = extract<39:32>(v3953)
  t456 = extract<31:24>(v3953)
  t457 = extract<23:16>(v3953)
  t458 = extract<15:8>(v3953)
  t459 = extract<63:56>(v4065)
  t460 = extract<55:48>(v4065)
  t461 = extract<47:40>(v4065)
  t462 = extract<39:32>(v4065)
  t463 = extract<31:24>(v4065)
  t464 = extract<23:16>(v4065)
  t465 = extract<15:8>(v4065)
  t466 = extract<63:56>(v4348)
  t467 = extract<55:48>(v4348)
  t468 = extract<47:40>(v4348)
  t469 = extract<39:32>(v4348)
  t470 = extract<31:24>(v4348)
  t471 = extract<23:16>(v4348)
  t472 = extract<15:8>(v4348)
  t473 = extract<63:56>(v4931)
  t474 = extract<55:48>(v4931)
  t475 = extract<47:40>(v4931)
  t476 = extract<39:32>(v4931)
  t477 = extract<31:24>(v4931)
  t478 = extract<23:16>(v4931)
  t479 = extract<15:8>(v4931)
  t480 = extract<63:56>(v5533)
  t481 = extract<55:48>(v5533)
  t482 = extract<47:40>(v5533)
  t483 = extract<39:32>(v5533)
  t484 = extract<31:24>(v5533)
  t485 = extract<23:16>(v5533)
  t486 = extract<15:8>(v5533)
  t487 = extract<63:56>(v5866)
  t488 = extract<55:48>(v5866)
  t489 = extract<47:40>(v5866)
  t490 = extract<39:32>(v5866)
  t491 = extract<31:24>(v5866)
  t492 = extract<23:16>(v5866)
  t493 = extract<15:8>(v5866)
  t494 = (v5961 - v5968)
  t495 = (extract<31:0>(v5980) & extract<31:0>(v5908))
  t496 = extract<63:56>(v5983)
  t497 = extract<55:48>(v5983)
  t498 = extract<47:40>(v5983)
  t499 = extract<39:32>(v5983)
  t500 = extract<31:24>(v5982)
  t501 = extract<23:16>(v5982)
  t502 = extract<15:8>(v5982)
  t503 = (v6695 - v6702)
  t504 = ((v6710 == 0) ? 0x1 : 0x0)
  t505 = (v6769 - v6776)
  t506 = extract<31:0>(v6786)
  t507 = (v6843 - v6860)
  t508 = ((v6868 == 0) ? 0x1 : 0x0)
  t509 = extract<63:56>(v7031)
  t510 = extract<55:48>(v7031)
  t511 = extract<47:40>(v7031)
  t512 = extract<39:32>(v7031)
  t513 = extract<31:24>(v7031)
  t514 = extract<23:16>(v7031)
  t515 = extract<15:8>(v7031)
  t516 = extract<63:56>(v7178)
  t517 = extract<55:48>(v7178)
  t518 = extract<47:40>(v7178)
  t519 = extract<39:32>(v7178)
  t520 = extract<31:24>(v7178)
  t521 = extract<23:16>(v7178)
  t522 = extract<15:8>(v7178)
  t523 = extract<63:56>(v7296)
  t524 = extract<55:48>(v7296)
  t525 = extract<47:40>(v7296)
  t526 = extract<39:32>(v7296)
  t527 = extract<31:24>(v7296)
  t528 = extract<23:16>(v7296)
  t529 = extract<15:8>(v7296)
  t530 = extract<31:0>(v7317)
  t531 = (v7319 & 0x37bbf2)
  t532 = (v7322 + v7322)
  t533 = extract<31:0>((v5628 + v7315))
  t534 = (v7339 & 0x7fffff)
  t535 = -(v7330)
  t536 = (v7352 + extract<31:0>(v5628))
  t537 = (v7361 + 0x37bbf2)
  t538 = (v7370 & 0x7fffff)
  t539 = (extract<31:0>(v7398) & 0x5d2e04)
  t540 = (v7344 - 0x37bbf2)
  t541 = (v7379 - v7344)
  t542 = (extract<31:0>(v7389) + extract<31:0>(v7428))
  t543 = extract<31:0>((v7465 + v7473))
  t544 = (v7475 & 0x7fffff)
  t545 = (v7475 - v7405)
  t546 = (v7488 - extract<31:0>(v7445))
  t547 = (0x7fffff & v7497)
  t548 = (extract<31:0>(v7539) & 0x53d8)
  t549 = (v7480 - 0x2e9702)
  t550 = (v7464 & 0x7fffff)
  t551 = (extract<31:0>(v7585) & extract<31:0>(v7428))
  t552 = (v7587 | extract<31:0>(v7569))
  t553 = (v7405 | extract<31:0>(v7445))
  t554 = -(v7603)
  t555 = (v7611 & 0x7fffff)
  t556 = (extract<31:0>(v7634) & extract<31:0>(v7445))
  t557 = (v7506 - v7480)
  t558 = (extract<31:0>(v7676) | v7636)
  t559 = (v7678 | v7546)
  t560 = (v7595 + extract<31:0>(v7532))
  t561 = (v7694 - v7686)
  t562 = (v7703 + 0x229ec)
  t563 = extract<63:56>(v7802)
  t564 = extract<55:48>(v7802)
  t565 = extract<47:40>(v7802)
  t566 = extract<39:32>(v7802)
  t567 = extract<31:24>(v7802)
  t568 = extract<23:16>(v7802)
  t569 = extract<15:8>(v7802)
  t570 = (0x882d30ee & extract<31:0>(v7922))
  t571 = (v7924 + v7924)
  t572 = extract<31:0>((v7912 + v7922))
  t573 = (v7941 - v7932)
  t574 = (extract<31:0>(v7957) & 0xa5d60c41)
  t575 = extract<31:0>(v7922)
  t576 = (v7981 & 0x3fffff)
  t577 = (v7941 & 0x3fffff)
  t578 = (v7946 & 0x3fffff)
  t579 = extract<31:0>((v8023 + v8014))
  t580 = (extract<31:0>(v8014) & 0x3fffff)
  t581 = (v7986 - v7994)
  t582 = (v8002 - v7994)
  t583 = (v8030 + extract<31:0>(v8056))
  t584 = (v8092 - v7973)
  t585 = (v8103 - extract<31:0>(v8073))
  t586 = (extract<31:0>(v8139) & 0xc8e97)
  t587 = (v8092 & 0x3fffff)
  t588 = (v8112 & 0x3fffff)
  t589 = (v8033 - v8165)
  t590 = (0xd2eb0620 + extract<31:0>(v8056))
  t591 = (v8212 & 0x3fffff)
  t592 = (extract<31:0>(v8235) & extract<31:0>(v8056))
  t593 = (v8237 | extract<31:0>(v8210))
  t594 = (v8173 - v8165)
  t595 = (v7973 + extract<31:0>(v8073))
  t596 = -(v8270)
  t597 = (v8279 & 0x3fffff)
  t598 = (extract<31:0>(v8302) & extract<31:0>(v8073))
  t599 = (v8304 | extract<31:0>(v8268))
  t600 = (v8312 + v8155)
  t601 = (0x6474b + extract<31:0>(v8181))
  t602 = (v8329 + v8245)
  t603 = (v8338 - v8320)
  t604 = extract<63:56>(v8680)
  t605 = extract<55:48>(v8680)
  t606 = extract<47:40>(v8680)
  t607 = extract<39:32>(v8680)
  t608 = extract<31:24>(v8680)
  t609 = extract<23:16>(v8680)
  t610 = extract<15:8>(v8680)
  t611 = extract<63:56>(v8693)
  t612 = extract<55:48>(v8693)
  t613 = extract<47:40>(v8693)
  t614 = extract<39:32>(v8693)
  t615 = extract<31:24>(v8693)
  t616 = extract<23:16>(v8693)
  t617 = extract<15:8>(v8693)
  t618 = extract<63:56>(v8706)
  t619 = extract<55:48>(v8706)
  t620 = extract<47:40>(v8706)
  t621 = extract<39:32>(v8706)
  t622 = extract<31:24>(v8706)
  t623 = extract<23:16>(v8706)
  t624 = extract<15:8>(v8706)
  t625 = extract<63:56>(v8463)
  t626 = extract<55:48>(v8463)
  t627 = extract<47:40>(v8463)
  t628 = extract<39:32>(v8463)
  t629 = extract<31:24>(v8463)
  t630 = extract<23:16>(v8463)
  t631 = extract<15:8>(v8463)
  t632 = extract<63:56>(v9005)
  t633 = extract<55:48>(v9005)
  t634 = extract<47:40>(v9005)
  t635 = extract<39:32>(v9005)
  t636 = extract<31:24>(v9005)
  t637 = extract<23:16>(v9005)
  t638 = extract<15:8>(v9005)
  t639 = extract<63:56>(v9118)
  t640 = extract<55:48>(v9118)
  t641 = extract<47:40>(v9118)
  t642 = extract<39:32>(v9118)
  t643 = extract<31:24>(v9118)
  t644 = extract<23:16>(v9118)
  t645 = extract<15:8>(v9118)
  t646 = extract<63:56>(v9210)
  t647 = extract<55:48>(v9210)
  t648 = extract<47:40>(v9210)
  t649 = extract<39:32>(v9210)
  t650 = extract<31:24>(v9210)
  t651 = extract<23:16>(v9210)
  t652 = extract<15:8>(v9210)
  t653 = extract<63:56>(v9805)
  t654 = extract<55:48>(v9805)
  t655 = extract<47:40>(v9805)
  t656 = extract<39:32>(v9805)
  t657 = extract<31:24>(v9805)
  t658 = extract<23:16>(v9805)
  t659 = extract<15:8>(v9805)
  t660 = extract<63:56>(v10120)
  t661 = extract<55:48>(v10120)
  t662 = extract<47:40>(v10120)
  t663 = extract<39:32>(v10120)
  t664 = extract<31:24>(v10120)
  t665 = extract<23:16>(v10120)
  t666 = extract<15:8>(v10120)
  t667 = extract<63:56>(v10124)
  t668 = extract<55:48>(v10124)
  t669 = extract<47:40>(v10124)
  t670 = extract<39:32>(v10124)
  t671 = extract<31:24>(v10124)
  t672 = extract<23:16>(v10124)
  t673 = extract<15:8>(v10124)
  t674 = extract<63:56>(v10140)
  t675 = extract<55:48>(v10140)
  t676 = extract<47:40>(v10140)
  t677 = extract<39:32>(v10140)
  t678 = extract<31:24>(v10140)
  t679 = extract<23:16>(v10140)
  t680 = extract<15:8>(v10140)
  t681 = extract<63:56>(v10098)
  t682 = extract<55:48>(v10098)
  t683 = extract<47:40>(v10098)
  t684 = extract<39:32>(v10098)
  t685 = extract<31:24>(v10098)
  t686 = extract<23:16>(v10098)
  t687 = extract<15:8>(v10098)
  t688 = extract<63:56>(v10132)
  t689 = extract<55:48>(v10132)
  t690 = extract<47:40>(v10132)
  t691 = extract<39:32>(v10132)
  t692 = extract<31:24>(v10132)
  t693 = extract<23:16>(v10132)
  t694 = extract<15:8>(v10132)
  t695 = extract<7:0>(v10377)
  t696 = (0x2 * extract<7:0>(v10377))
  t697 = (0x3 * extract<7:0>(v10377))
  t698 = (0x4 * extract<7:0>(v10377))
  t699 = (0x5 * extract<7:0>(v10377))
  t700 = (0x6 * extract<7:0>(v10377))
  t701 = (0x7 * extract<7:0>(v10377))
  t702 = (0x8 * extract<7:0>(v10377))
  t703 = (0x9 * extract<7:0>(v10377))
  t704 = (0xa * extract<7:0>(v10377))
  t705 = (0xb * extract<7:0>(v10377))
  t706 = (0xc * extract<7:0>(v10377))
  t707 = (0xd * extract<7:0>(v10377))
  t708 = (0xe * extract<7:0>(v10377))
  t709 = (0xf * extract<7:0>(v10377))
  t710 = (0x10 * extract<7:0>(v10377))
  t711 = (0x11 * extract<7:0>(v10377))
  t712 = (0x12 * extract<7:0>(v10377))
  t713 = (0x13 * extract<7:0>(v10377))
  t714 = (0x14 * extract<7:0>(v10377))
  t715 = (0x15 * extract<7:0>(v10377))
  t716 = (0x16 * extract<7:0>(v10377))
  t717 = (0x17 * extract<7:0>(v10377))
  t718 = (0x18 * extract<7:0>(v10377))
  t719 = (0x19 * extract<7:0>(v10377))
  t720 = (0x1a * extract<7:0>(v10377))
  t721 = (0x1b * extract<7:0>(v10377))
  t722 = (0x1c * extract<7:0>(v10377))
  t723 = (0x1d * extract<7:0>(v10377))
  t724 = (0x1e * extract<7:0>(v10377))
  t725 = (0x1f * extract<7:0>(v10377))
  t726 = (0x20 * extract<7:0>(v10377))
  t727 = (0x21 * extract<7:0>(v10377))
  t728 = (0x22 * extract<7:0>(v10377))
  t729 = (0x23 * extract<7:0>(v10377))
  t730 = (0x24 * extract<7:0>(v10377))
  t731 = (0x25 * extract<7:0>(v10377))
  t732 = (0x26 * extract<7:0>(v10377))
  t733 = (0x27 * extract<7:0>(v10377))
  t734 = (0x28 * extract<7:0>(v10377))
  t735 = (0x29 * extract<7:0>(v10377))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18151f432: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c72c4d: mov rbp, rsp
    rbp = v2783;

    // 0x180c72c57: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c72c62: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x180c72c6e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c72c7a: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180c72c82: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x180c72cbe: mov rbx, rsi
    rbx = v2888;

    // 0x180c72cc8: mov rsi, r12
    rsi = v2673;

    // 0x180c72cce: mov rax, rdx
    rax = v2896;

    // 0x180c72cd1: mov r12, rdx
    r12 = v2896;

    // 0x180c72ce4: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180c72cef: imul rdx, rbx
    rdx = v2918;

    // 0x180c72cf9: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180c72d0e: mov r15, qword ptr [rsi + 0xa0]
    r15 = v2055;

    // 0x180c72d19: mov r8, qword ptr [rsi + 0xb8]
    r8 = v2054;

    // 0x180c72d27: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180c72d35: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x180c72d4e: mov r9, qword ptr [rsi + 0x120]
    r9 = v2058;

    // 0x180c72d5c: mov rdx, qword ptr [rsi + 0x138]
    rdx = v2053;

    // 0x180c72d63: mov r13, qword ptr [rsi + 0x170]
    r13 = v2411;

    // 0x180c72d6e: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x180c72d8d: mov rdi, qword ptr [rsi + 0x38]
    rdi = v2050;

    // 0x180c72dc9: mov rsi, r12
    rsi = v2906;

    // 0x180c72ddc: imul rdi, rbx
    rdi = v3173;

    // 0x180c72e01: mov rsi, r12
    rsi = v2906;

    // 0x180c72e14: imul rdi, rbx
    rdi = v3235;

    // 0x180c72e39: mov rdx, r12
    rdx = v2906;

    // 0x180c72e4c: imul rsi, rbx
    rsi = v3297;

    // 0x180c72e71: mov rdx, r12
    rdx = v2906;

    // 0x180c72e84: imul rsi, rbx
    rsi = v3359;

    // 0x180c72e88: mov rax, rbx
    rax = v2890;

    // 0x180c72eac: mov rdx, r12
    rdx = v2906;

    // 0x180c72ebf: imul rsi, rbx
    rsi = v3423;

    // 0x180c72ee4: mov rcx, r12
    rcx = v2906;

    // 0x180c72ef7: imul rdx, rax
    rdx = v3485;

    // 0x180c72f0e: mov rcx, r12
    rcx = v2906;

    // 0x180c72f25: imul rdx, rax
    rdx = v3545;

    // 0x180c72f33: mov r15, r14
    r15 = v2844;

    // 0x180c72f46: mov rcx, r12
    rcx = v2906;

    // 0x180c72f59: imul rsi, rax
    rsi = v3607;

    // 0x180c72f6a: mov r8, r14
    r8 = v3619;

    // 0x180c72f6d: xor r8, rdi
    r8 = v3621;

    // 0x180c72f74: mov rcx, r8
    rcx = v3632;

    // 0x180c72f7b: mov r10, r8
    r10 = v3632;

    // 0x180c72f85: mov rax, r15
    rax = v3576;

    // 0x180c72f99: mov r13, r10
    r13 = v3697;

    // 0x180c72fa6: mov rdi, r14
    rdi = v3619;

    // 0x180c72fa9: xor rdi, rsi
    rdi = v3703;

    // 0x180c72fb0: mov rcx, rdi
    rcx = v3714;

    // 0x180c72fb7: mov r10, rdi
    r10 = v3714;

    // 0x180c73006: mov rcx, r15
    rcx = v3832;

    // 0x180c73020: mov rax, r13
    rax = v3701;

    // 0x180c73046: mov r11, r14
    r11 = v3619;

    // 0x180c73050: xor r11, r10
    r11 = v3900;

    // 0x180c73057: mov rcx, r11
    rcx = v3922;

    // 0x180c7305e: mov r13, r11
    r13 = v3922;

    // 0x180c73072: mov r12, qword ptr [rbp - 0x10]
    r12 = v3067;

    // 0x180c730af: mov r10, r14
    r10 = v3619;

    // 0x180c730b2: xor r10, r13
    r10 = v4023;

    // 0x180c730b9: mov rcx, r10
    rcx = v4034;

    // 0x180c730c0: mov r11, r10
    r11 = v4034;

    // 0x180c730d4: mov r14, qword ptr [rbp - 0x80]
    r14 = v3013;

    // 0x180c7310b: mov rax, qword ptr [rbp - 0x20]
    rax = v3836;

    // 0x180c73112: imul rax, rcx
    rax = v4146;

    // 0x180c73123: mov r12, qword ptr [rbp - 0x48]
    r12 = v2846;

    // 0x180c73180: or rdx, r9
    rdx = v4258;

    // 0x180c73187: imul r8, rdx
    r8 = v4279;

    // 0x180c731a9: mov rax, r15
    rax = v3832;

    // 0x180c731ac: sub rax, r14
    rax = t1;

    // 0x180c731b6: sub rax, rbx
    rax = t2;

    // 0x180c731c3: add r10, rax
    r10 = t3;

    // 0x180c731d0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3054;

    // 0x180c731d4: mov rsi, rdi
    rsi = v4387;

    // 0x180c731d7: xor rsi, rax
    rsi = v4385;

    // 0x180c731de: mov rcx, rsi
    rcx = v4398;

    // 0x180c731e5: mov rdx, rsi
    rdx = v4398;

    // 0x180c731f9: mov r13, rdi
    r13 = v4387;

    // 0x180c731fc: xor r13, r8
    r13 = v4427;

    // 0x180c73203: mov rcx, r13
    rcx = v4438;

    // 0x180c7320a: mov r14, r13
    r14 = v4438;

    // 0x180c7323c: mov rdx, rdi
    rdx = v4387;

    // 0x180c7323f: xor rdx, rsi
    rdx = v4505;

    // 0x180c73246: mov rcx, rdx
    rcx = v4516;

    // 0x180c7324d: mov r8, rdx
    r8 = v4516;

    // 0x180c7326e: mov r9, r15
    r9 = v3832;

    // 0x180c73271: mov rdx, r11
    rdx = v4335;

    // 0x180c73278: sub r9, r11
    r9 = v4572;

    // 0x180c7327b: mov r11, qword ptr [rbp - 0x40]
    r11 = v4126;

    // 0x180c7327f: imul r9, r11
    r9 = v4587;

    // 0x180c7328a: sub r8, rdx
    r8 = v4601;

    // 0x180c73290: imul r8, qword ptr [rbp - 0x50]
    r8 = v4611;

    // 0x180c732a4: or rcx, rax
    rcx = v4498;

    // 0x180c732b5: xor rdi, r12
    rdi = v4648;

    // 0x180c732bc: mov rcx, rdi
    rcx = v4657;

    // 0x180c732c3: mov rax, rdi
    rax = v4657;

    // 0x180c732ca: shr rax, cl
    rax = v4672;

    // 0x180c732ee: mov rdx, rax
    rdx = v4718;

    // 0x180c732f5: mov rax, qword ptr [rbp - 0x18]
    rax = v3576;

    // 0x180c732fd: mov rax, qword ptr [rbp - 0x80]
    rax = v3013;

    // 0x180c73301: sub rax, rsi
    rax = t4;

    // 0x180c73304: add rax, rbx
    rax = t5;

    // 0x180c73311: add rdi, rax
    rdi = t6;

    // 0x180c73314: imul r10, rdx
    r10 = v4377;

    // 0x180c73318: add rdi, r10
    rdi = t7;

    // 0x180c7331b: mov r10, qword ptr [rbp - 0x58]
    r10 = v2974;

    // 0x180c7331f: sub r15, r10
    r15 = t8;

    // 0x180c73322: imul r15, r11
    r15 = v4784;

    // 0x180c73330: mov rdx, rax
    rdx = v4796;

    // 0x180c73344: add r15, rdx
    r15 = t9;

    // 0x180c73347: add r15, r10
    r15 = t10;

    // 0x180c7334a: mov r12, qword ptr [rbp - 0x28]
    r12 = v2906;

    // 0x180c7334e: mov rcx, r12
    rcx = v4846;

    // 0x180c73354: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3371;

    // 0x180c7335b: imul rdi, rbx
    rdi = v4774;

    // 0x180c7335f: sub r15, rdi
    r15 = t11;

    // 0x180c73362: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4228;

    // 0x180c7336d: sub rcx, rdi
    rcx = t12;

    // 0x180c73370: sub rcx, r15
    rcx = v4878;

    // 0x180c73373: add rcx, rax
    rcx = t13;

    // 0x180c7338a: add rdi, rax
    rdi = t14;

    // 0x180c7338d: add rdi, r15
    rdi = v4923;

    // 0x180c733ad: mov r15, qword ptr [rbp - 0x48]
    r15 = v2846;

    // 0x180c733ba: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3054;

    // 0x180c733cd: mov rdx, rcx
    rdx = v4978;

    // 0x180c733e5: or r10, rdx
    r10 = v4991;

    // 0x180c733f1: mov rax, qword ptr [rbp - 0x60]
    rax = v4335;

    // 0x180c733f5: lea rax, [r9 + rax]
    rax = v4597;

    // 0x180c73415: or r10, rcx
    r10 = v5104;

    // 0x180c73430: imul rdx, rbx
    rdx = v5139;

    // 0x180c73447: add rax, rsi
    rax = v5145;

    // 0x180c7344e: mov r13, r11
    r13 = v4872;

    // 0x180c73451: add rcx, rax
    rcx = v5163;

    // 0x180c73465: mov rdx, r15
    rdx = v4967;

    // 0x180c73478: mov r8, qword ptr [rbp - 0x20]
    r8 = v3836;

    // 0x180c73483: mov r15, qword ptr [rbp - 0x40]
    r15 = v4126;

    // 0x180c73487: imul rcx, r15
    rcx = v5227;

    // 0x180c7348e: imul rax, qword ptr [rbp - 0x50]
    rax = v5243;

    // 0x180c73493: mov r12, qword ptr [rbp - 0x18]
    r12 = v3576;

    // 0x180c734b4: mov rsi, rdx
    rsi = v5206;

    // 0x180c734b7: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2831;

    // 0x180c734be: mov rcx, r10
    rcx = v5303;

    // 0x180c734ce: mov rax, qword ptr [rbp - 0x30]
    rax = v3767;

    // 0x180c734d2: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3013;

    // 0x180c734d6: add rdx, rax
    rdx = t15;

    // 0x180c734d9: add rdx, rcx
    rdx = t16;

    // 0x180c734e6: add rdi, rdx
    rdi = t17;

    // 0x180c734e9: mov rax, qword ptr [rbp - 0xc0]
    rax = v4348;

    // 0x180c734f0: add rax, qword ptr [rbp - 0x68]
    rax = t18;

    // 0x180c734f4: imul rax, qword ptr [rbp - 0x10]
    rax = v5366;

    // 0x180c734f9: add rdi, rax
    rdi = t19;

    // 0x180c73509: mov r11, rsi
    r11 = v5301;

    // 0x180c7351f: imul rsi, r15
    rsi = v5407;

    // 0x180c73529: imul rdi, rbx
    rdi = v5378;

    // 0x180c7352d: sub rdx, rdi
    rdx = t20;

    // 0x180c7353a: add rsi, rdx
    rsi = t21;

    // 0x180c7354b: sub rcx, rdi
    rcx = t22;

    // 0x180c7354e: sub rcx, rsi
    rcx = v5479;

    // 0x180c7355b: add rdx, rcx
    rdx = t23;

    // 0x180c73561: add r9, rdi
    r9 = t24;

    // 0x180c73564: add r9, rsi
    r9 = v5513;

    // 0x180c7356c: add r9, rdx
    r9 = v5521;

    // 0x180c73576: mov rax, qword ptr [rbp - 0x100]
    rax = v4800;

    // 0x180c7357d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3054;

    // 0x180c73581: lea rcx, [rax + r10]
    rcx = v5552;

    // 0x180c7358c: mov rdx, rbx
    rdx = v4858;

    // 0x180c7358f: imul rdx, rcx
    rdx = v5556;

    // 0x180c73593: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3026;

    // 0x180c735a4: mov r15, r13
    r15 = v5183;

    // 0x180c735ae: add rdx, rcx
    rdx = v5593;

    // 0x180c735c2: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2926;

    // 0x180c735c9: mov rax, r12
    rax = v5628;

    // 0x180c735cc: xor rax, rdx
    rax = t25;

    // 0x180c735cf: imul rax, rdx
    rax = t26;

    // 0x180c735d3: mov rcx, rax
    rcx = v5639;

    // 0x180c735d6: shr rcx, 0x3c
    rcx = t27;

    // 0x180c735da: mov rsi, rax
    rsi = v5639;

    // 0x180c735dd: shr rsi, 0x20
    rsi = t28;

    // 0x180c735e1: shr rsi, cl
    rsi = t29;

    // 0x180c735e4: xor rsi, rax
    rsi = t30;

    // 0x180c735e7: mov r9, rsi
    r9 = v5668;

    // 0x180c735f4: mov rdi, r12
    rdi = v5628;

    // 0x180c735f7: xor rdi, rsi
    rdi = t31;

    // 0x180c735fa: imul rdi, rsi
    rdi = t32;

    // 0x180c735fe: mov rcx, rdi
    rcx = v5688;

    // 0x180c73601: shr rcx, 0x3c
    rcx = t33;

    // 0x180c73605: mov rax, rdi
    rax = v5688;

    // 0x180c73608: shr rax, 0x20
    rax = t34;

    // 0x180c7360c: shr rax, cl
    rax = t35;

    // 0x180c7360f: imul r9, rdx
    r9 = t36;

    // 0x180c73613: xor rax, rdi
    rax = t37;

    // 0x180c73616: imul rax, rsi
    rax = t38;

    // 0x180c73624: mov rsi, r12
    rsi = v5628;

    // 0x180c73627: xor rsi, rdx
    rsi = t39;

    // 0x180c7362a: imul rsi, rdx
    rsi = t40;

    // 0x180c7362e: mov rcx, rsi
    rcx = v5743;

    // 0x180c73631: shr rcx, 0x3c
    rcx = t41;

    // 0x180c73635: mov rdi, rsi
    rdi = v5743;

    // 0x180c73638: shr rdi, 0x20
    rdi = t42;

    // 0x180c7363c: shr rdi, cl
    rdi = t43;

    // 0x180c7363f: xor rdi, rsi
    rdi = t44;

    // 0x180c73642: imul rdi, rdx
    rdi = t45;

    // 0x180c73646: xor rdi, rax
    rdi = t46;

    // 0x180c73653: xor r8, rdi
    r8 = t47;

    // 0x180c73660: mov rsi, r12
    rsi = v5628;

    // 0x180c73663: xor rsi, rdx
    rsi = t48;

    // 0x180c73666: imul rsi, rdx
    rsi = t49;

    // 0x180c7366a: mov rcx, rsi
    rcx = v5810;

    // 0x180c7366d: shr rcx, 0x3c
    rcx = t50;

    // 0x180c73671: mov rdi, rsi
    rdi = v5810;

    // 0x180c73674: shr rdi, 0x20
    rdi = t51;

    // 0x180c73678: shr rdi, cl
    rdi = t52;

    // 0x180c7367b: xor rdi, rsi
    rdi = t53;

    // 0x180c7367e: imul rdi, rdx
    rdi = t54;

    // 0x180c73682: xor rdi, rax
    rdi = t55;

    // 0x180c7368f: xor rcx, rdi
    rcx = t56;

    // 0x180c73692: xor r9, rax
    r9 = t57;

    // 0x180c736a3: add rdx, r9
    rdx = t58;

    // 0x180c736a8: or rcx, r8
    rcx = t59;

    // 0x180c736ab: sete sil
    rsi = t60;

    // 0x180c736b9: mov r8, r12
    r8 = v5628;

    // 0x180c736bc: xor r8, rdi
    r8 = t61;

    // 0x180c736bf: imul r8, rdi
    r8 = t62;

    // 0x180c736c3: mov rcx, r8
    rcx = v5921;

    // 0x180c736c6: shr rcx, 0x3c
    rcx = t63;

    // 0x180c736ca: mov r9, r8
    r9 = v5921;

    // 0x180c736cd: shr r9, 0x20
    r9 = t64;

    // 0x180c736d1: shr r9, cl
    r9 = t65;

    // 0x180c736d4: xor r9, r8
    r9 = t66;

    // 0x180c736d7: imul r9, rdi
    r9 = t67;

    // 0x180c736db: xor r9, rax
    r9 = t68;

    // 0x180c736f0: sete al
    rax = t69;

    // 0x180c736f3: and eax, esi
    rax = t70;

    // 0x180c736f5: mov r8, rax
    r8 = v5983;

    // 0x180c73709: mov rdi, r10
    rdi = v5554;

    // 0x180c7370c: xor rdi, rax
    rdi = v6003;

    // 0x180c73713: mov rcx, rdi
    rcx = v6014;

    // 0x180c7371a: mov rsi, rdi
    rsi = v6014;

    // 0x180c7372d: mov r13, qword ptr [rbp - 0x10]
    r13 = v4718;

    // 0x180c7373e: imul rdx, r8
    rdx = t71;

    // 0x180c7374c: sub rax, rdx
    rax = t72;

    // 0x180c7374f: imul rax, rcx
    rax = v6096;

    // 0x180c73753: add rax, rdx
    rax = t73;

    // 0x180c73756: sub rsi, rax
    rsi = t74;

    // 0x180c73763: mov r10, qword ptr [rbp - 0x60]
    r10 = v5074;

    // 0x180c73767: mov r9, r10
    r9 = v6126;

    // 0x180c7376a: xor r9, rdi
    r9 = v6124;

    // 0x180c73771: mov rcx, r9
    rcx = v6137;

    // 0x180c73778: mov r8, r9
    r8 = v6137;

    // 0x180c7378c: add rdx, rsi
    rdx = t75;

    // 0x180c737a0: mov rdi, r10
    rdi = v6126;

    // 0x180c737a3: xor rdi, rsi
    rdi = v6187;

    // 0x180c737aa: mov rcx, rdi
    rcx = v6198;

    // 0x180c737b1: mov r9, rdi
    r9 = v6198;

    // 0x180c737dc: mov r9, r10
    r9 = v6126;

    // 0x180c737df: mov r11, r10
    r11 = v6126;

    // 0x180c737e2: xor r9, rdi
    r9 = v6254;

    // 0x180c737e9: mov rcx, r9
    rcx = v6267;

    // 0x180c737f0: mov r10, r9
    r10 = v6267;

    // 0x180c73801: imul rdx, r13
    rdx = v6168;

    // 0x180c73805: mov rbx, r13
    rbx = v6065;

    // 0x180c7382e: mov r10, r11
    r10 = v6258;

    // 0x180c73831: xor r10, rdi
    r10 = v6349;

    // 0x180c73838: mov rcx, r10
    rcx = v6360;

    // 0x180c7383f: mov r11, r10
    r11 = v6360;

    // 0x180c7387d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3619;

    // 0x180c73884: xor r9, rsi
    r9 = v6450;

    // 0x180c7388b: mov rcx, r9
    rcx = v6461;

    // 0x180c73892: mov r8, r9
    r8 = v6461;

    // 0x180c7389c: add rdx, rax
    rdx = t76;

    // 0x180c738c1: sub rax, rdx
    rax = t77;

    // 0x180c738c8: mov r13, rdi
    r13 = v6527;

    // 0x180c738cb: mov rsi, r8
    rsi = v6509;

    // 0x180c738ce: sub rsi, rdx
    rsi = t78;

    // 0x180c738d1: sub rsi, rax
    rsi = v6552;

    // 0x180c738de: mov r10, r12
    r10 = v5628;

    // 0x180c738e1: xor r10, rdi
    r10 = t79;

    // 0x180c738e4: imul r10, rdi
    r10 = t80;

    // 0x180c738e8: mov rcx, r10
    rcx = v6579;

    // 0x180c738eb: shr rcx, 0x3c
    rcx = t81;

    // 0x180c738ef: mov r9, r10
    r9 = v6579;

    // 0x180c738f2: shr r9, 0x20
    r9 = t82;

    // 0x180c738f6: shr r9, cl
    r9 = t83;

    // 0x180c73903: add r8, rsi
    r8 = t84;

    // 0x180c73906: xor r9, r10
    r9 = t85;

    // 0x180c73909: imul r9, rdi
    r9 = t86;

    // 0x180c73917: mov rdi, r12
    rdi = v5628;

    // 0x180c7391a: xor rdi, rsi
    rdi = t87;

    // 0x180c7391d: imul rdi, rsi
    rdi = t88;

    // 0x180c73921: mov rcx, rdi
    rcx = v6640;

    // 0x180c73924: shr rcx, 0x3c
    rcx = t89;

    // 0x180c73928: mov r10, rdi
    r10 = v6640;

    // 0x180c7392b: shr r10, 0x20
    r10 = t90;

    // 0x180c7392f: shr r10, cl
    r10 = t91;

    // 0x180c73932: xor r10, rdi
    r10 = t92;

    // 0x180c73935: imul r10, rsi
    r10 = t93;

    // 0x180c73939: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4126;

    // 0x180c73944: mov r11, rcx
    r11 = v6682;

    // 0x180c73947: xor r10, r9
    r10 = t94;

    // 0x180c73957: setne r15b
    r15 = t95;

    // 0x180c73969: mov rdi, r12
    rdi = v5628;

    // 0x180c7396c: xor rdi, rsi
    rdi = t96;

    // 0x180c7396f: imul rdi, rsi
    rdi = t97;

    // 0x180c73973: mov rcx, rdi
    rcx = v6729;

    // 0x180c73976: shr rcx, 0x3c
    rcx = t98;

    // 0x180c7397a: mov r10, rdi
    r10 = v6729;

    // 0x180c7397d: shr r10, 0x20
    r10 = t99;

    // 0x180c73981: shr r10, cl
    r10 = t100;

    // 0x180c73984: xor r10, rdi
    r10 = t101;

    // 0x180c73987: imul r10, rsi
    r10 = t102;

    // 0x180c7398b: xor r10, r9
    r10 = t103;

    // 0x180c7399b: setne r14b
    r14 = t104;

    // 0x180c739b0: mov rdi, r12
    rdi = v5628;

    // 0x180c739b3: xor rdi, rsi
    rdi = t105;

    // 0x180c739b6: imul rdi, rsi
    rdi = t106;

    // 0x180c739ba: mov rcx, rdi
    rcx = v6803;

    // 0x180c739bd: shr rcx, 0x3c
    rcx = t107;

    // 0x180c739c1: mov r10, rdi
    r10 = v6803;

    // 0x180c739c4: shr r10, 0x20
    r10 = t108;

    // 0x180c739c8: shr r10, cl
    r10 = t109;

    // 0x180c739cb: xor r10, rdi
    r10 = t110;

    // 0x180c739ce: imul r10, rsi
    r10 = t111;

    // 0x180c739d2: xor r10, r9
    r10 = t112;

    // 0x180c739d5: mov ecx, r14d
    rcx = t113;

    // 0x180c739d8: or cl, r15b
    rcx = t114;

    // 0x180c739e8: setne dil
    rdi = t115;

    // 0x180c73a00: or cl, dil
    rcx = t116;

    // 0x180c73a03: mov r9, qword ptr [rbp - 0x78]
    r9 = v4177;

    // 0x180c73a07: and cl, r9b
    rcx = t117;

    // 0x180c73a0a: lea rsi, [rdx + rax]
    rsi = v6490;

    // 0x180c73a0e: add rsi, r8
    rsi = v6910;

    // 0x180c73a1b: sub rdi, rsi
    rdi = t118;

    // 0x180c73a25: mov r14, rcx
    r14 = v6930;

    // 0x180c73a2f: add rsi, rdi
    rsi = v6912;

    // 0x180c73a3c: sub rcx, rsi
    rcx = t119;

    // 0x180c73a3f: add rdx, qword ptr [rbp - 0x118]
    rdx = t120;

    // 0x180c73a46: add rdx, rax
    rdx = v6967;

    // 0x180c73a49: add rdx, r8
    rdx = v6975;

    // 0x180c73a4c: add rdx, rdi
    rdx = v6983;

    // 0x180c73a59: add rax, rdx
    rax = t121;

    // 0x180c73a6a: add rax, rcx
    rax = v7001;

    // 0x180c73a71: mov rax, qword ptr [rbp - 0x48]
    rax = v2846;

    // 0x180c73a7d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2818;

    // 0x180c73a84: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5111;

    // 0x180c73a8b: sub rdx, rdi
    rdx = t122;

    // 0x180c73a94: or r10, r14
    r10 = v6936;

    // 0x180c73a97: mov rsi, r10
    rsi = v7082;

    // 0x180c73aa5: or rsi, rbx
    rsi = v6311;

    // 0x180c73aac: or rsi, r11
    rsi = v7113;

    // 0x180c73ab3: or rsi, r13
    rsi = v7131;

    // 0x180c73abd: or rsi, rax
    rsi = v7149;

    // 0x180c73ac0: imul rsi, rdx
    rsi = v7065;

    // 0x180c73ac4: add rsi, rdi
    rsi = t123;

    // 0x180c73ace: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3787;

    // 0x180c73ad2: add rdx, qword ptr [rbp - 0x58]
    rdx = t124;

    // 0x180c73ad6: or rax, rbx
    rax = v6311;

    // 0x180c73ad9: mov rcx, qword ptr [rbp - 0x70]
    rcx = t125;

    // 0x180c73add: imul rax, rcx
    rax = v7214;

    // 0x180c73ae1: sub rdx, rax
    rdx = t126;

    // 0x180c73ae4: sub rcx, rax
    rcx = t127;

    // 0x180c73ae7: add rax, qword ptr [rbp - 0x30]
    rax = t128;

    // 0x180c73aef: sub rcx, rdx
    rcx = v7228;

    // 0x180c73af2: add rax, rdx
    rax = v7236;

    // 0x180c73aff: add rdx, rax
    rdx = t129;

    // 0x180c73b02: or r11, r10
    r11 = v7082;

    // 0x180c73b0d: add rdx, rcx
    rdx = v7266;

    // 0x180c73b19: mov r8, r12
    r8 = v5628;

    // 0x180c73b1c: mov eax, r8d
    rax = t130;

    // 0x180c73b1f: and eax, esi
    rax = t131;

    // 0x180c73b21: add eax, eax
    rax = t132;

    // 0x180c73b23: lea r9d, [r12 + rsi]
    r9 = t133;

    // 0x180c73b2c: and r9d, ecx
    r9 = t134;

    // 0x180c73b2f: neg eax
    rax = t135;

    // 0x180c73b31: add eax, r12d
    rax = t136;

    // 0x180c73b34: add eax, 0x37bbf2
    rax = t137;

    // 0x180c73b39: and eax, ecx
    rax = t138;

    // 0x180c73b3b: mov rdi, r12
    rdi = v5628;

    // 0x180c73b3e: shr rdi, 0x17
    rdi = t139;

    // 0x180c73b42: mov rdx, r12
    rdx = v5628;

    // 0x180c73b45: shr rdx, 0x16
    rdx = t140;

    // 0x180c73b49: and edx, 0x5d2e04
    rdx = t141;

    // 0x180c73b55: setb r8b
    r8 = t142;

    // 0x180c73b5e: seta sil
    rsi = t143;

    // 0x180c73b62: mov r9, qword ptr [rbp - 0x90]
    r9 = v4931;

    // 0x180c73b69: mov r10, qword ptr [rbp - 0x138]
    r10 = v4950;

    // 0x180c73b70: mov r11, qword ptr [rbp - 0x128]
    r11 = v5185;

    // 0x180c73b7b: add edi, r8d
    rdi = t144;

    // 0x180c73b84: lea r10d, [rdi + r9]
    r10 = t145;

    // 0x180c73b88: mov ebx, r10d
    rbx = t145;

    // 0x180c73b8b: and ebx, ecx
    rbx = t146;

    // 0x180c73b8d: sub r10d, edx
    r10 = t147;

    // 0x180c73b90: sub r10d, esi
    r10 = t148;

    // 0x180c73b93: and ecx, r10d
    rcx = t149;

    // 0x180c73b96: shl r10, 0x17
    r10 = t150;

    // 0x180c73b9a: or rax, r10
    rax = t151;

    // 0x180c73b9d: mov r11, r12
    r11 = v5628;

    // 0x180c73ba0: mov r10, r12
    r10 = v5628;

    // 0x180c73ba3: shr r10, 0x2e
    r10 = t152;

    // 0x180c73ba7: shr r11, 0x2d
    r11 = t153;

    // 0x180c73bab: and r11d, 0x53d8
    r11 = t154;

    // 0x180c73bb8: setb r14b
    r14 = t155;

    // 0x180c73bc5: sete r9b
    r9 = t156;

    // 0x180c73bc9: and r9d, r8d
    r9 = t157;

    // 0x180c73bcc: or r9d, r14d
    r9 = t158;

    // 0x180c73bcf: or edx, esi
    rdx = t159;

    // 0x180c73bd1: neg edx
    rdx = t160;

    // 0x180c73bdb: sete dil
    rdi = t161;

    // 0x180c73bdf: and edi, esi
    rdi = t162;

    // 0x180c73bef: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5273;

    // 0x180c73bfd: seta dl
    rdx = t163;

    // 0x180c73c00: or edx, edi
    rdx = t164;

    // 0x180c73c02: or edx, r11d
    rdx = t165;

    // 0x180c73c05: add r9d, r10d
    r9 = t166;

    // 0x180c73c08: sub r9d, edx
    r9 = t167;

    // 0x180c73c15: and rdx, rax
    rdx = t168;

    // 0x180c73c18: add r9d, 0x229ec
    r9 = t169;

    // 0x180c73c1f: shl r9, 0x2e
    r9 = t170;

    // 0x180c73c23: or rdx, r9
    rdx = t171;

    // 0x180c73c26: mov r13, qword ptr [rbp - 0x38]
    r13 = v3054;

    // 0x180c73c2a: mov rax, r13
    rax = v7744;

    // 0x180c73c2d: sub rax, rdx
    rax = t172;

    // 0x180c73c30: imul rax, qword ptr [rbp - 0x18]
    rax = v7748;

    // 0x180c73c35: mov r8, rax
    r8 = v7756;

    // 0x180c73c42: mov rdi, r13
    rdi = v7744;

    // 0x180c73c45: xor rdi, rsi
    rdi = v7762;

    // 0x180c73c4c: mov rcx, rdi
    rcx = v7773;

    // 0x180c73c53: mov rax, rdi
    rax = v7773;

    // 0x180c73c5d: add r8, rdx
    r8 = t173;

    // 0x180c73c78: mov rsi, r13
    rsi = v7744;

    // 0x180c73c7b: xor rsi, rdx
    rsi = v7832;

    // 0x180c73c82: mov rcx, rsi
    rcx = v7843;

    // 0x180c73c89: mov r14, rsi
    r14 = v7843;

    // 0x180c73cbd: mov r9, qword ptr [rbp - 0x110]
    r9 = v3039;

    // 0x180c73cc4: and ecx, r9d
    rcx = t174;

    // 0x180c73cc7: add ecx, ecx
    rcx = t175;

    // 0x180c73cc9: lea r15d, [rax + r9]
    r15 = t176;

    // 0x180c73ccd: mov esi, r15d
    rsi = t176;

    // 0x180c73cd0: sub r15d, ecx
    r15 = t177;

    // 0x180c73cd3: mov r12, r9
    r12 = v7922;

    // 0x180c73cd6: shr r12, 0x15
    r12 = t178;

    // 0x180c73cda: mov rcx, rax
    rcx = v7912;

    // 0x180c73ce1: and r12d, ecx
    r12 = t179;

    // 0x180c73ce4: mov ebx, r9d
    rbx = t180;

    // 0x180c73cec: and ebx, ecx
    rbx = t181;

    // 0x180c73cee: and esi, ecx
    rsi = t182;

    // 0x180c73cf0: and r15d, ecx
    r15 = t183;

    // 0x180c73cf8: mov rcx, r9
    rcx = v7922;

    // 0x180c73cfb: shr rcx, 0x16
    rcx = t184;

    // 0x180c73cff: mov rdx, rax
    rdx = v7912;

    // 0x180c73d06: lea r13d, [rdx + rcx]
    r13 = t185;

    // 0x180c73d0a: and ecx, edi
    rcx = t186;

    // 0x180c73d10: seta dil
    rdi = t187;

    // 0x180c73d1a: seta r11b
    r11 = t188;

    // 0x180c73d28: mov r8, qword ptr [rbp - 0x150]
    r8 = v5533;

    // 0x180c73d2f: mov r10, qword ptr [rbp - 0x140]
    r10 = v5607;

    // 0x180c73d3a: add r13d, edi
    r13 = t189;

    // 0x180c73d3d: mov ebx, r13d
    rbx = t189;

    // 0x180c73d40: sub r13d, r12d
    r13 = t190;

    // 0x180c73d43: sub r13d, r11d
    r13 = t191;

    // 0x180c73d46: mov r10d, r13d
    r10 = t191;

    // 0x180c73d49: shl r13, 0x16
    r13 = t192;

    // 0x180c73d4d: or r15, r13
    r15 = t193;

    // 0x180c73d50: mov rsi, r9
    rsi = v7922;

    // 0x180c73d53: shr rsi, 0x2b
    rsi = t194;

    // 0x180c73d57: mov r13, rax
    r13 = v7912;

    // 0x180c73d5e: and esi, eax
    rsi = t195;

    // 0x180c73d65: and ebx, eax
    rbx = t196;

    // 0x180c73d67: and r10d, eax
    r10 = t197;

    // 0x180c73d6a: shr r9, 0x2c
    r9 = t198;

    // 0x180c73d76: seta al
    rax = t199;

    // 0x180c73d79: add edx, edi
    rdx = t200;

    // 0x180c73d83: sete cl
    rcx = t201;

    // 0x180c73d86: and ecx, edi
    rcx = t202;

    // 0x180c73d88: or ecx, eax
    rcx = t203;

    // 0x180c73d8f: seta al
    rax = t204;

    // 0x180c73d92: add r12d, r11d
    r12 = t205;

    // 0x180c73d95: neg r12d
    r12 = t206;

    // 0x180c73da1: sete dl
    rdx = t207;

    // 0x180c73da4: and edx, r11d
    rdx = t208;

    // 0x180c73da7: or edx, eax
    rdx = t209;

    // 0x180c73da9: add edx, esi
    rdx = t210;

    // 0x180c73dab: add r13d, r9d
    r13 = t211;

    // 0x180c73dae: add r13d, ecx
    r13 = t212;

    // 0x180c73db1: sub r13d, edx
    r13 = t213;

    // 0x180c73db4: shl r13, 0x2c
    r13 = t214;

    // 0x180c73dc2: and r15, rax
    r15 = t215;

    // 0x180c73dc5: or r15, r13
    r15 = t216;

    // 0x180c73dc8: mov rax, r15
    rax = v8372;

    // 0x180c73dcb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7802;

    // 0x180c73dd2: sub rax, rcx
    rax = t217;

    // 0x180c73dd5: imul rax, qword ptr [rbp - 0x10]
    rax = v8383;

    // 0x180c73dda: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7663;

    // 0x180c73dde: sub rdx, rcx
    rdx = t218;

    // 0x180c73de1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2926;

    // 0x180c73de8: sub r12, rcx
    r12 = t219;

    // 0x180c73deb: add rcx, rax
    rcx = t220;

    // 0x180c73dee: sub rdx, rax
    rdx = t221;

    // 0x180c73df1: sub r12, rax
    r12 = t222;

    // 0x180c73df9: add rcx, rdx
    rcx = v8415;

    // 0x180c73dfc: sub r12, rdx
    r12 = v8431;

    // 0x180c73e04: add r12, rcx
    r12 = v8443;

    // 0x180c73e11: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2846;

    // 0x180c73e4f: mov r13, qword ptr [rbp - 0x18]
    r13 = v6045;

    // 0x180c73e53: imul rbx, r13
    rbx = v8501;

    // 0x180c73e60: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2831;

    // 0x180c73e6d: mov rcx, r14
    rcx = v8545;

    // 0x180c73e74: mov r8, rdx
    r8 = v8520;

    // 0x180c73e9e: mov rdi, r14
    rdi = v8545;

    // 0x180c73eb0: mov r8, qword ptr [rbp - 0x170]
    r8 = v2894;

    // 0x180c73eb7: mov r9, qword ptr [rbp - 0x28]
    r9 = v7031;

    // 0x180c73ebe: mov r9, qword ptr [rbp - 0x88]
    r9 = v7178;

    // 0x180c73ec9: mov r9, qword ptr [rbp - 0x70]
    r9 = v7296;

    // 0x180c73ed5: mov r12, r8
    r12 = v8678;

    // 0x180c73eff: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5307;

    // 0x180c73f0c: mov rdx, rcx
    rdx = v8791;

    // 0x180c73f23: add rax, r8
    rax = v8818;

    // 0x180c73f2c: mov r10, qword ptr [rbp - 0x10]
    r10 = v6311;

    // 0x180c73f30: imul rax, r10
    rax = v8826;

    // 0x180c73f34: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3013;

    // 0x180c73f38: add rsi, rcx
    rsi = t223;

    // 0x180c73f3b: sub rsi, rax
    rsi = t224;

    // 0x180c73f3e: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2959;

    // 0x180c73f45: add rcx, rdx
    rcx = t225;

    // 0x180c73f48: sub rcx, rax
    rcx = t226;

    // 0x180c73f4e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6548;

    // 0x180c73f56: sub rcx, rsi
    rcx = v8884;

    // 0x180c73f59: add r11, rsi
    r11 = v8892;

    // 0x180c73f69: mov r8, qword ptr [rbp - 0x30]
    r8 = v7274;

    // 0x180c73f71: add rax, rcx
    rax = v8924;

    // 0x180c73f7c: mov r14, qword ptr [rbp - 0x38]
    r14 = v3054;

    // 0x180c73f80: mov rax, r14
    rax = v8957;

    // 0x180c73f83: mov rcx, rdx
    rcx = v8874;

    // 0x180c73f86: sub rax, rdx
    rax = t227;

    // 0x180c73f89: imul rax, r13
    rax = v8963;

    // 0x180c73f8d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v2987;

    // 0x180c73f94: sub rdx, rcx
    rdx = t228;

    // 0x180c73f97: add rcx, rax
    rcx = t229;

    // 0x180c73f9a: sub rdx, rax
    rdx = t230;

    // 0x180c73f9d: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v8993;

    // 0x180c73fa5: add rdx, rcx
    rdx = t231;

    // 0x180c73fbe: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3000;

    // 0x180c73fc5: sub rdx, rax
    rdx = t232;

    // 0x180c73fd2: add rcx, rdx
    rcx = t233;

    // 0x180c73fe2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6336;

    // 0x180c73feb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7082;

    // 0x180c73ff2: or rdx, qword ptr [rbp - 0x168]
    rdx = v4258;

    // 0x180c73ff9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6693;

    // 0x180c73ffd: or rdx, r9
    rdx = v9081;

    // 0x180c74000: or rdx, rdi
    rdx = v9090;

    // 0x180c74003: imul rdx, rcx
    rdx = v9045;

    // 0x180c74014: add rcx, rdx
    rcx = t234;

    // 0x180c7401f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3039;

    // 0x180c74026: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2926;

    // 0x180c7402d: sub rcx, rdi
    rcx = t235;

    // 0x180c74030: mov rax, r13
    rax = v8528;

    // 0x180c74033: imul rax, rcx
    rax = v9141;

    // 0x180c74037: add rdi, rax
    rdi = t236;

    // 0x180c7403a: sub rcx, rax
    rcx = t237;

    // 0x180c7403d: sub r15, rdi
    r15 = t238;

    // 0x180c74040: imul r15, r10
    r15 = v9171;

    // 0x180c74044: add rdi, r15
    rdi = t239;

    // 0x180c74047: sub rcx, r15
    rcx = t240;

    // 0x180c7404a: or r8, rbx
    r8 = v8900;

    // 0x180c74051: add rcx, rdi
    rcx = v9183;

    // 0x180c7405c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7892;

    // 0x180c74067: mov rax, r13
    rax = v8528;

    // 0x180c7406a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5556;

    // 0x180c74071: imul rax, r8
    rax = v9241;

    // 0x180c74078: mov rdx, rcx
    rdx = v9247;

    // 0x180c74088: imul rcx, r10
    rcx = v9259;

    // 0x180c7408c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4800;

    // 0x180c74099: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5074;

    // 0x180c7409d: add rdi, rdx
    rdi = v9281;

    // 0x180c740a0: mov rsi, rdx
    rsi = v9281;

    // 0x180c740a7: mov rdx, r9
    rdx = v9088;

    // 0x180c740aa: mov rbx, r9
    rbx = v9088;

    // 0x180c740ad: mov r13, qword ptr [rbp - 0x120]
    r13 = v6930;

    // 0x180c740b4: or rdx, r13
    rdx = v9309;

    // 0x180c740bd: sub r8, rdi
    r8 = v9326;

    // 0x180c740d2: add rdx, rsi
    rdx = v9299;

    // 0x180c740dc: add rax, rcx
    rax = v9267;

    // 0x180c740df: sub rdx, rdi
    rdx = v9352;

    // 0x180c740e2: add rax, rdi
    rax = v9368;

    // 0x180c740e5: sub rdx, r8
    rdx = v9376;

    // 0x180c740e8: add rax, r8
    rax = v9384;

    // 0x180c740eb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7009;

    // 0x180c740f6: add rax, rdx
    rax = v9400;

    // 0x180c74105: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4228;

    // 0x180c74117: mov cl, byte ptr [rbp - 2]
    rcx = t95;

    // 0x180c7411a: or cl, byte ptr [rbp - 1]
    rcx = t241;

    // 0x180c7411d: or cl, byte ptr [rbp - 0x98]
    rcx = t242;

    // 0x180c74161: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3080;

    // 0x180c74168: add rsi, r9
    rsi = v9494;

    // 0x180c7416b: mov r10, r8
    r10 = v9488;

    // 0x180c7417c: add rdi, rsi
    rdi = v9518;

    // 0x180c74189: adc rsi, r10
    rsi = v9528;

    // 0x180c74198: sub r9, rdi
    r9 = v9494;

    // 0x180c7419b: sbb r8, rsi
    r8 = v9488;

    // 0x180c741a8: add r10, r9
    r10 = v9564;

    // 0x180c741b5: adc r9, r8
    r9 = v9574;

    // 0x180c741c0: mov r15, r11
    r15 = v9408;

    // 0x180c741c3: add rdi, rdx
    rdi = v9482;

    // 0x180c741c9: add rdi, r10
    rdi = v9588;

    // 0x180c741d9: add rcx, rdi
    rcx = v9626;

    // 0x180c741e6: adc rdx, rsi
    rdx = v9636;

    // 0x180c74201: mov r8, qword ptr [rbp - 0x50]
    r8 = v5866;

    // 0x180c74205: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6509;

    // 0x180c7420c: sub rcx, r8
    rcx = t243;

    // 0x180c74219: add rax, rcx
    rax = t244;

    // 0x180c74226: add rcx, qword ptr [rbp - 0x198]
    rcx = v9701;

    // 0x180c74231: lea rdx, [r8 + rax]
    rdx = v9679;

    // 0x180c74235: neg rdx
    rdx = t245;

    // 0x180c74238: mov rsi, rdx
    rsi = v9717;

    // 0x180c7423b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2805;

    // 0x180c74242: sub rsi, rdi
    rsi = t246;

    // 0x180c74245: add rcx, rsi
    rcx = t247;

    // 0x180c7424c: sub rdx, rcx
    rdx = v9717;

    // 0x180c74259: add rsi, rdx
    rsi = t248;

    // 0x180c7425c: add r8, rdi
    r8 = t249;

    // 0x180c7425f: add r8, rax
    r8 = v9767;

    // 0x180c74262: add r8, rcx
    r8 = v9775;

    // 0x180c7426f: add rax, r8
    rax = t250;

    // 0x180c74276: add rax, rsi
    rax = v9793;

    // 0x180c7428d: mov rcx, rdi
    rcx = v9727;

    // 0x180c74290: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2831;

    // 0x180c742b9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5983;

    // 0x180c742c0: imul rax, rdx
    rax = t251;

    // 0x180c742ce: imul rcx, rdx
    rcx = t252;

    // 0x180c742dc: add rdx, rcx
    rdx = t253;

    // 0x180c742df: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9884;

    // 0x180c742e4: sub rcx, rdx
    rcx = t254;

    // 0x180c742f1: add rsi, rcx
    rsi = t255;

    // 0x180c742f4: imul rsi, qword ptr [rbp - 0x10]
    rsi = v9906;

    // 0x180c742f9: sub rcx, rsi
    rcx = t256;

    // 0x180c74306: add rdi, rcx
    rdi = t257;

    // 0x180c7430e: sub rcx, rdi
    rcx = v9918;

    // 0x180c7431b: lea r9, [rcx + r8]
    r9 = t258;

    // 0x180c74323: sub rcx, r9
    rcx = v9940;

    // 0x180c74330: add r10, rcx
    r10 = t259;

    // 0x180c74337: sub rcx, r10
    rcx = v9956;

    // 0x180c7433a: add rcx, r8
    rcx = t260;

    // 0x180c74341: add rax, r11
    rax = t261;

    // 0x180c74344: add rax, rdx
    rax = t262;

    // 0x180c74347: add rax, rsi
    rax = t263;

    // 0x180c7434a: add rax, rdi
    rax = v10014;

    // 0x180c7434d: add rax, r9
    rax = v10022;

    // 0x180c74350: add rax, r10
    rax = v10030;

    // 0x180c74353: add rax, rcx
    rax = v10038;

    // 0x180c74356: add rax, qword ptr [rbp - 0x28]
    rax = t264;

    // 0x180c74364: add rcx, rax
    rcx = t265;

    // 0x180c7436e: pop rbp
    rbp = v2057;

    // 0x1803eeb17: mov rsp, r12
    rsp = v8730;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8693;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8706;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8463;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8938;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9005;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9118;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9210;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9414;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10112;

    // 0x180198970: mov r8, rcx
    r8 = v10112;

    // 0x180198973: imul r8, rax
    r8 = t266;

    // 0x180198977: mov r14, r8
    r14 = v10250;

    // 0x18019897a: shr r14, 0x20
    r14 = t267;

    // 0x18019897e: mov rcx, r8
    rcx = v10250;

    // 0x180198981: shr rcx, 0x3c
    rcx = t268;

    // 0x180198985: shr r14, cl
    r14 = t269;

    // 0x180198988: mov rsi, rdx
    rsi = v10114;

    // 0x18019898b: xor r14, r8
    r14 = t270;

    // 0x18019898e: imul r14, rax
    r14 = t271;

    // 0x180198992: xor r14, rdi
    r14 = t272;

    // 0x18019899f: imul rax, r14
    rax = t273;

    // 0x1801989aa: neg rax
    rax = t274;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t275;

    // 0x1801989c6: neg rax
    rax = t276;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t277;

    // 0x1801989e2: neg rax
    rax = t278;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t279;

    // 0x180198a01: xor r8, rdi
    r8 = t280;

    // 0x180198a04: xor r8, rax
    r8 = t281;

    // 0x180198a11: imul rax, r14
    rax = t282;

    // 0x180198a1c: sub r9, rax
    r9 = t283;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee7f = t291;
    *(uint8_t*)0x7fff001fee7e = t292;
    *(uint8_t*)0x7fff001fee7d = t293;
    *(uint8_t*)0x7fff001fee7c = t294;
    *(uint8_t*)0x7fff001fee7b = t295;
    *(uint8_t*)0x7fff001fee7a = t296;
    *(uint8_t*)0x7fff001fee79 = t297;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001feebf = t305;
    *(uint8_t*)0x7fff001feebe = t306;
    *(uint8_t*)0x7fff001feebd = t307;
    *(uint8_t*)0x7fff001feebc = t308;
    *(uint8_t*)0x7fff001feebb = t309;
    *(uint8_t*)0x7fff001feeba = t310;
    *(uint8_t*)0x7fff001feeb9 = t311;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t312;
    *(uint8_t*)0x7fff001feec6 = t313;
    *(uint8_t*)0x7fff001feec5 = t314;
    *(uint8_t*)0x7fff001feec4 = t315;
    *(uint8_t*)0x7fff001feec3 = t316;
    *(uint8_t*)0x7fff001feec2 = t317;
    *(uint8_t*)0x7fff001feec1 = t318;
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
    *(uint8_t*)0x7fff001feee7 = t319;
    *(uint8_t*)0x7fff001feee6 = t320;
    *(uint8_t*)0x7fff001feee5 = t321;
    *(uint8_t*)0x7fff001feee4 = t322;
    *(uint8_t*)0x7fff001feee3 = t323;
    *(uint8_t*)0x7fff001feee2 = t324;
    *(uint8_t*)0x7fff001feee1 = t325;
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
    *(uint8_t*)0x7fff001feeff = t326;
    *(uint8_t*)0x7fff001feefe = t327;
    *(uint8_t*)0x7fff001feefd = t328;
    *(uint8_t*)0x7fff001feefc = t329;
    *(uint8_t*)0x7fff001feefb = t330;
    *(uint8_t*)0x7fff001feefa = t331;
    *(uint8_t*)0x7fff001feef9 = t332;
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
    *(uint8_t*)0x7fff001fef0f = t333;
    *(uint8_t*)0x7fff001fef0e = t334;
    *(uint8_t*)0x7fff001fef0d = t335;
    *(uint8_t*)0x7fff001fef0c = t336;
    *(uint8_t*)0x7fff001fef0b = t337;
    *(uint8_t*)0x7fff001fef0a = t338;
    *(uint8_t*)0x7fff001fef09 = t339;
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
    *(uint8_t*)0x7fff001fef37 = t340;
    *(uint8_t*)0x7fff001fef36 = t341;
    *(uint8_t*)0x7fff001fef35 = t342;
    *(uint8_t*)0x7fff001fef34 = t343;
    *(uint8_t*)0x7fff001fef33 = t344;
    *(uint8_t*)0x7fff001fef32 = t345;
    *(uint8_t*)0x7fff001fef31 = t346;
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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef7f = t354;
    *(uint8_t*)0x7fff001fef7e = t355;
    *(uint8_t*)0x7fff001fef7d = t356;
    *(uint8_t*)0x7fff001fef7c = t357;
    *(uint8_t*)0x7fff001fef7b = t358;
    *(uint8_t*)0x7fff001fef7a = t359;
    *(uint8_t*)0x7fff001fef79 = t360;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefbf = t361;
    *(uint8_t*)0x7fff001fefbe = t362;
    *(uint8_t*)0x7fff001fefbd = t363;
    *(uint8_t*)0x7fff001fefbc = t364;
    *(uint8_t*)0x7fff001fefbb = t365;
    *(uint8_t*)0x7fff001fefba = t366;
    *(uint8_t*)0x7fff001fefb9 = t367;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803f3bb2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18151f443: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18151f451: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18151f466: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180c72c4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c72c5b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x93;
    *(uint8_t*)0x7fff001fed1e = 0xd5;
    *(uint8_t*)0x7fff001fed1d = 0xf8;
    *(uint8_t*)0x7fff001fed1c = 0x77;
    *(uint8_t*)0x7fff001fed1b = 0x2b;
    *(uint8_t*)0x7fff001fed1a = 0xca;
    *(uint8_t*)0x7fff001fed19 = 0x3f;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x180c72c67: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t368;
    *(uint8_t*)0x7fff001fed86 = t369;
    *(uint8_t*)0x7fff001fed85 = t370;
    *(uint8_t*)0x7fff001fed84 = t371;
    *(uint8_t*)0x7fff001fed83 = t372;
    *(uint8_t*)0x7fff001fed82 = t373;
    *(uint8_t*)0x7fff001fed81 = t374;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x180c72c73: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x180c72ca1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa41430a9f3c478f;

    // 0x180c72cb7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa41430a9f3c4790;

    // 0x180c72ce8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v2926;

    // 0x180c72d00: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t382;
    *(uint8_t*)0x7fff001fecb6 = t383;
    *(uint8_t*)0x7fff001fecb5 = t384;
    *(uint8_t*)0x7fff001fecb4 = t385;
    *(uint8_t*)0x7fff001fecb3 = t386;
    *(uint8_t*)0x7fff001fecb2 = t387;
    *(uint8_t*)0x7fff001fecb1 = t388;
    *(uint64_t*)0x7fff001fecb0 = v2959;

    // 0x180c72d15: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t389;
    *(uint8_t*)0x7fff001fedde = t390;
    *(uint8_t*)0x7fff001feddd = t391;
    *(uint8_t*)0x7fff001feddc = t392;
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x180c72d20: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t396;
    *(uint8_t*)0x7fff001fecbe = t397;
    *(uint8_t*)0x7fff001fecbd = t398;
    *(uint8_t*)0x7fff001fecbc = t399;
    *(uint8_t*)0x7fff001fecbb = t400;
    *(uint8_t*)0x7fff001fecba = t401;
    *(uint8_t*)0x7fff001fecb9 = t402;
    *(uint64_t*)0x7fff001fecb8 = v2987;

    // 0x180c72d2e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t403;
    *(uint8_t*)0x7fff001fecae = t404;
    *(uint8_t*)0x7fff001fecad = t405;
    *(uint8_t*)0x7fff001fecac = t406;
    *(uint8_t*)0x7fff001fecab = t407;
    *(uint8_t*)0x7fff001fecaa = t408;
    *(uint8_t*)0x7fff001feca9 = t409;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x180c72d3c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t410;
    *(uint8_t*)0x7fff001fedb6 = t411;
    *(uint8_t*)0x7fff001fedb5 = t412;
    *(uint8_t*)0x7fff001fedb4 = t413;
    *(uint8_t*)0x7fff001fedb3 = t414;
    *(uint8_t*)0x7fff001fedb2 = t415;
    *(uint8_t*)0x7fff001fedb1 = t416;
    *(uint64_t*)0x7fff001fedb0 = v3013;

    // 0x180c72d47: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3026;

    // 0x180c72d55: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v3039;

    // 0x180c72d6a: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3054;

    // 0x180c72d75: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v3067;

    // 0x180c72d7f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3080;

    // 0x180c72d86: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2894;

    // 0x180c72d91: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t431;
    *(uint8_t*)0x7fff001fedc6 = t432;
    *(uint8_t*)0x7fff001fedc5 = t433;
    *(uint8_t*)0x7fff001fedc4 = t434;
    *(uint8_t*)0x7fff001fedc3 = t435;
    *(uint8_t*)0x7fff001fedc2 = t436;
    *(uint8_t*)0x7fff001fedc1 = t437;
    *(uint64_t*)0x7fff001fedc0 = v3104;

    // 0x180c72d9b: mov dword ptr [rbp - 0xb8], edi
    *(uint32_t*)0x7fff001fed78 = 0x336c262a;

    // 0x180c72da7: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3126;

    // 0x180c72db8: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fec87 = t389;
    *(uint8_t*)0x7fff001fec86 = t390;
    *(uint8_t*)0x7fff001fec85 = t391;
    *(uint8_t*)0x7fff001fec84 = t392;
    *(uint8_t*)0x7fff001fec83 = t393;
    *(uint8_t*)0x7fff001fec82 = t394;
    *(uint8_t*)0x7fff001fec81 = t395;
    *(uint64_t*)0x7fff001fec80 = v2974;

    // 0x180c72df0: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fec87 = t396;
    *(uint8_t*)0x7fff001fec86 = t397;
    *(uint8_t*)0x7fff001fec85 = t398;
    *(uint8_t*)0x7fff001fec84 = t399;
    *(uint8_t*)0x7fff001fec83 = t400;
    *(uint8_t*)0x7fff001fec82 = t401;
    *(uint8_t*)0x7fff001fec81 = t402;
    *(uint64_t*)0x7fff001fec80 = v2987;

    // 0x180c72e28: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fec87 = t438;
    *(uint8_t*)0x7fff001fec86 = t439;
    *(uint8_t*)0x7fff001fec85 = t440;
    *(uint8_t*)0x7fff001fec84 = t441;
    *(uint8_t*)0x7fff001fec83 = t442;
    *(uint8_t*)0x7fff001fec82 = t443;
    *(uint8_t*)0x7fff001fec81 = t444;
    *(uint64_t*)0x7fff001fec80 = v3052;

    // 0x180c72e60: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fec80 = v3026;

    // 0x180c72e9b: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fec87 = t417;
    *(uint8_t*)0x7fff001fec86 = t418;
    *(uint8_t*)0x7fff001fec85 = t419;
    *(uint8_t*)0x7fff001fec84 = t420;
    *(uint8_t*)0x7fff001fec83 = t421;
    *(uint8_t*)0x7fff001fec82 = t422;
    *(uint8_t*)0x7fff001fec81 = t423;
    *(uint64_t*)0x7fff001fec80 = v3039;

    // 0x180c72ed3: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fec87 = t368;
    *(uint8_t*)0x7fff001fec86 = t369;
    *(uint8_t*)0x7fff001fec85 = t370;
    *(uint8_t*)0x7fff001fec84 = t371;
    *(uint8_t*)0x7fff001fec83 = t372;
    *(uint8_t*)0x7fff001fec82 = t373;
    *(uint8_t*)0x7fff001fec81 = t374;
    *(uint64_t*)0x7fff001fec80 = v2818;

    // 0x180c72f11: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2906;

    // 0x180c72f29: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3371;

    // 0x180c72f88: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3576;

    // 0x180c72fd2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x74;
    *(uint8_t*)0x7fff001fedee = 0xd9;
    *(uint8_t*)0x7fff001feded = 0x4d;
    *(uint8_t*)0x7fff001fedec = 0xe5;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0x4a;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x180c72fd9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3767;

    // 0x180c72fea: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3787;

    // 0x180c72fee: add qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t445;
    *(uint8_t*)0x7fff001fedc6 = t446;
    *(uint8_t*)0x7fff001fedc5 = t447;
    *(uint8_t*)0x7fff001fedc4 = t448;
    *(uint8_t*)0x7fff001fedc3 = t449;
    *(uint8_t*)0x7fff001fedc2 = t450;
    *(uint8_t*)0x7fff001fedc1 = t451;
    *(uint64_t*)0x7fff001fedc0 = t125;

    // 0x180c7300c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3836;

    // 0x180c7302f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c73036: mov dword ptr [rbp - 0xec], edi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x180c73049: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3619;

    // 0x180c73076: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001fec87 = t452;
    *(uint8_t*)0x7fff001fec86 = t453;
    *(uint8_t*)0x7fff001fec85 = t454;
    *(uint8_t*)0x7fff001fec84 = t455;
    *(uint8_t*)0x7fff001fec83 = t456;
    *(uint8_t*)0x7fff001fec82 = t457;
    *(uint8_t*)0x7fff001fec81 = t458;
    *(uint64_t*)0x7fff001fec80 = v3953;

    // 0x180c73084: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xbd;
    *(uint8_t*)0x7fff001fed9e = 0xa1;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x8;
    *(uint8_t*)0x7fff001fed9b = 0xc5;
    *(uint8_t*)0x7fff001fed9a = 0xba;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v3872;

    // 0x180c73097: cmp r13, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c7309f: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x1;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x180c730d8: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001fec87 = t459;
    *(uint8_t*)0x7fff001fec86 = t460;
    *(uint8_t*)0x7fff001fec85 = t461;
    *(uint8_t*)0x7fff001fec84 = t462;
    *(uint8_t*)0x7fff001fec83 = t463;
    *(uint8_t*)0x7fff001fec82 = t464;
    *(uint8_t*)0x7fff001fec81 = t465;
    *(uint64_t*)0x7fff001fec80 = v4065;

    // 0x180c730f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c730ff: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180c73107: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4126;

    // 0x180c73127: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8242fc5e92b58376;

    // 0x180c7312e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4177;

    // 0x180c7313c: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x180c7314c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfb0e3c4822b49158;

    // 0x180c73152: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4228;

    // 0x180c73165: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfb0e3c4822b49157;

    // 0x180c7316b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4258;

    // 0x180c73183: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4303;

    // 0x180c731af: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t466;
    *(uint8_t*)0x7fff001fed76 = t467;
    *(uint8_t*)0x7fff001fed75 = t468;
    *(uint8_t*)0x7fff001fed74 = t469;
    *(uint8_t*)0x7fff001fed73 = t470;
    *(uint8_t*)0x7fff001fed72 = t471;
    *(uint8_t*)0x7fff001fed71 = t472;
    *(uint64_t*)0x7fff001fed70 = v4348;

    // 0x180c73274: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4335;

    // 0x180c732e1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c732f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4718;

    // 0x180c73336: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x11;
    *(uint8_t*)0x7fff001fed36 = 0x61;
    *(uint8_t*)0x7fff001fed35 = 0xe7;
    *(uint8_t*)0x7fff001fed34 = 0x25;
    *(uint8_t*)0x7fff001fed33 = 0xf6;
    *(uint8_t*)0x7fff001fed32 = 0xd2;
    *(uint8_t*)0x7fff001fed31 = 0x86;
    *(uint64_t*)0x7fff001fed30 = v4800;

    // 0x180c7333d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x1e;
    *(uint8_t*)0x7fff001fecd6 = 0x8c;
    *(uint8_t*)0x7fff001fecd5 = 0x76;
    *(uint8_t*)0x7fff001fecd4 = 0x45;
    *(uint8_t*)0x7fff001fecd3 = 0xb1;
    *(uint8_t*)0x7fff001fecd2 = 0x73;
    *(uint8_t*)0x7fff001fecd1 = 0x1e;
    *(uint64_t*)0x7fff001fecd0 = v4740;

    // 0x180c73383: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xee;
    *(uint8_t*)0x7fff001fed2e = 0x9e;
    *(uint8_t*)0x7fff001fed2d = 0x18;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0x2d;
    *(uint8_t*)0x7fff001fed29 = 0x79;
    *(uint64_t*)0x7fff001fed28 = v4904;

    // 0x180c73390: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t473;
    *(uint8_t*)0x7fff001feda6 = t474;
    *(uint8_t*)0x7fff001feda5 = t475;
    *(uint8_t*)0x7fff001feda4 = t476;
    *(uint8_t*)0x7fff001feda3 = t477;
    *(uint8_t*)0x7fff001feda2 = t478;
    *(uint8_t*)0x7fff001feda1 = t479;
    *(uint64_t*)0x7fff001feda0 = v4931;

    // 0x180c7339c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4950;

    // 0x180c733d9: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x180c733ef: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c733fd: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5074;

    // 0x180c73418: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5111;

    // 0x180c73454: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x10;
    *(uint64_t*)0x7fff001fed08 = v5185;

    // 0x180c734a0: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x50;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0xe6;
    *(uint8_t*)0x7fff001fed04 = 0x56;
    *(uint8_t*)0x7fff001fed03 = 0xcd;
    *(uint8_t*)0x7fff001fed02 = 0x2f;
    *(uint8_t*)0x7fff001fed01 = 0x83;
    *(uint64_t*)0x7fff001fed00 = v5273;

    // 0x180c734c4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xfe;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x49;
    *(uint64_t*)0x7fff001fecd8 = v5307;

    // 0x180c7356f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t480;
    *(uint8_t*)0x7fff001fece6 = t481;
    *(uint8_t*)0x7fff001fece5 = t482;
    *(uint8_t*)0x7fff001fece4 = t483;
    *(uint8_t*)0x7fff001fece3 = t484;
    *(uint8_t*)0x7fff001fece2 = t485;
    *(uint8_t*)0x7fff001fece1 = t486;
    *(uint64_t*)0x7fff001fece0 = v5533;

    // 0x180c73585: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x11;
    *(uint8_t*)0x7fff001fed76 = 0x61;
    *(uint8_t*)0x7fff001fed75 = 0xe7;
    *(uint8_t*)0x7fff001fed74 = 0x25;
    *(uint8_t*)0x7fff001fed73 = 0xf6;
    *(uint8_t*)0x7fff001fed72 = 0xd2;
    *(uint8_t*)0x7fff001fed71 = 0x86;
    *(uint64_t*)0x7fff001fed70 = v5556;

    // 0x180c735b1: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5607;

    // 0x180c73695: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x180c736e8: cmp r9, rax
    *(bytes<0>*)<sym> = t494;

    // 0x180c736f3: and eax, esi
    *(bytes<0>*)<sym> = t495;

    // 0x180c736f8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t496;
    *(uint8_t*)0x7fff001fed6e = t497;
    *(uint8_t*)0x7fff001fed6d = t498;
    *(uint8_t*)0x7fff001fed6c = t499;
    *(uint8_t*)0x7fff001fed6b = t500;
    *(uint8_t*)0x7fff001fed6a = t501;
    *(uint8_t*)0x7fff001fed69 = t502;
    *(uint64_t*)0x7fff001fed68 = v5983;

    // 0x180c73729: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6045;

    // 0x180c7381d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6336;

    // 0x180c73863: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xbe;
    *(uint8_t*)0x7fff001fecee = 0xfd;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xfb;
    *(uint8_t*)0x7fff001fecea = 0xf7;
    *(uint8_t*)0x7fff001fece9 = 0xdb;
    *(uint64_t*)0x7fff001fece8 = v6416;

    // 0x180c738ad: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x36;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0x7b;
    *(uint8_t*)0x7fff001fed8c = 0x6e;
    *(uint8_t*)0x7fff001fed8b = 0xde;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6509;

    // 0x180c73954: cmp r10, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x180c7395b: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t504;
    *(uint8_t*)0x7fff001fee2e = t504;

    // 0x180c73998: cmp r10, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x180c739d5: mov ecx, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x180c739e5: cmp r10, rsi
    *(bytes<0>*)<sym> = t507;

    // 0x180c739ec: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t508;
    *(uint8_t*)0x7fff001fee2f = t508;

    // 0x180c73a28: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6930;

    // 0x180c73a63: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7009;

    // 0x180c73a6d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t509;
    *(uint8_t*)0x7fff001fee0e = t510;
    *(uint8_t*)0x7fff001fee0d = t511;
    *(uint8_t*)0x7fff001fee0c = t512;
    *(uint8_t*)0x7fff001fee0b = t513;
    *(uint8_t*)0x7fff001fee0a = t514;
    *(uint8_t*)0x7fff001fee09 = t515;
    *(uint64_t*)0x7fff001fee08 = v7031;

    // 0x180c73a9a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7082;

    // 0x180c73aa1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6311;

    // 0x180c73aa8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6693;

    // 0x180c73aaf: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6548;

    // 0x180c73ab6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7149;

    // 0x180c73ac7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t516;
    *(uint8_t*)0x7fff001fedae = t517;
    *(uint8_t*)0x7fff001fedad = t518;
    *(uint8_t*)0x7fff001fedac = t519;
    *(uint8_t*)0x7fff001fedab = t520;
    *(uint8_t*)0x7fff001fedaa = t521;
    *(uint8_t*)0x7fff001feda9 = t522;
    *(uint64_t*)0x7fff001feda8 = v7178;

    // 0x180c73b05: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7274;

    // 0x180c73b10: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v7296;

    // 0x180c73b1c: mov eax, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x180c73b1f: and eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x180c73b21: add eax, eax
    *(bytes<0>*)<sym> = t532;

    // 0x180c73b23: lea r9d, [r12 + rsi]
    *(bytes<0>*)<sym> = t533;

    // 0x180c73b2c: and r9d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x180c73b2f: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x180c73b31: add eax, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x180c73b34: add eax, 0x37bbf2
    *(bytes<0>*)<sym> = t537;

    // 0x180c73b39: and eax, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x180c73b49: and edx, 0x5d2e04
    *(bytes<0>*)<sym> = t539;

    // 0x180c73b52: cmp r9d, esi
    *(bytes<0>*)<sym> = t540;

    // 0x180c73b5b: cmp eax, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x180c73b77: mov qword ptr [r10 + r9], r11
    *(uint64_t*)0x7fff001fec78 = v7451;

    // 0x180c73b7b: add edi, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x180c73b84: lea r10d, [rdi + r9]
    *(bytes<0>*)<sym> = t543;

    // 0x180c73b8b: and ebx, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x180c73b8d: sub r10d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x180c73b90: sub r10d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x180c73b93: and ecx, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x180c73bab: and r11d, 0x53d8
    *(bytes<0>*)<sym> = t548;

    // 0x180c73bb5: cmp ebx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x180c73bbf: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t550;

    // 0x180c73bc9: and r9d, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x180c73bcc: or r9d, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x180c73bcf: or edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x180c73bd1: neg edx
    *(bytes<0>*)<sym> = t554;

    // 0x180c73bd5: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t555;

    // 0x180c73bdf: and edi, esi
    *(bytes<0>*)<sym> = t556;

    // 0x180c73be3: cmp ecx, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x180c73bf9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7663;

    // 0x180c73c00: or edx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x180c73c02: or edx, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x180c73c05: add r9d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x180c73c08: sub r9d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x180c73c18: add r9d, 0x229ec
    *(bytes<0>*)<sym> = t562;

    // 0x180c73c60: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t563;
    *(uint8_t*)0x7fff001feda6 = t564;
    *(uint8_t*)0x7fff001feda5 = t565;
    *(uint8_t*)0x7fff001feda4 = t566;
    *(uint8_t*)0x7fff001feda3 = t567;
    *(uint8_t*)0x7fff001feda2 = t568;
    *(uint8_t*)0x7fff001feda1 = t569;
    *(uint64_t*)0x7fff001feda0 = v7802;

    // 0x180c73caa: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xc3;
    *(uint8_t*)0x7fff001fedce = 0xf8;
    *(uint8_t*)0x7fff001fedcd = 0xe;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0xe1;
    *(uint8_t*)0x7fff001fedca = 0x9b;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v7892;

    // 0x180c73cc4: and ecx, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x180c73cc7: add ecx, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x180c73cc9: lea r15d, [rax + r9]
    *(bytes<0>*)<sym> = t572;

    // 0x180c73cd0: sub r15d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x180c73ce1: and r12d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x180c73ce4: mov ebx, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x180c73cec: and ebx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x180c73cee: and esi, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x180c73cf0: and r15d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x180c73d06: lea r13d, [rdx + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x180c73d0a: and ecx, edi
    *(bytes<0>*)<sym> = t580;

    // 0x180c73d0e: cmp ebx, esi
    *(bytes<0>*)<sym> = t581;

    // 0x180c73d17: cmp r15d, esi
    *(bytes<0>*)<sym> = t582;

    // 0x180c73d36: mov qword ptr [rsi + r8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8079;

    // 0x180c73d3a: add r13d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x180c73d40: sub r13d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x180c73d43: sub r13d, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x180c73d5e: and esi, eax
    *(bytes<0>*)<sym> = t586;

    // 0x180c73d65: and ebx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x180c73d67: and r10d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x180c73d74: cmp ecx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x180c73d79: add edx, edi
    *(bytes<0>*)<sym> = t590;

    // 0x180c73d7d: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t591;

    // 0x180c73d86: and ecx, edi
    *(bytes<0>*)<sym> = t592;

    // 0x180c73d88: or ecx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x180c73d8c: cmp r10d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x180c73d92: add r12d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x180c73d95: neg r12d
    *(bytes<0>*)<sym> = t596;

    // 0x180c73d9a: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t597;

    // 0x180c73da4: and edx, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x180c73da7: or edx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x180c73da9: add edx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x180c73dab: add r13d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x180c73dae: add r13d, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x180c73db1: sub r13d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x180c73e89: cmp edi, eax
    *(bytes<0>*)<sym> = 0x4997;

    // 0x180c73ead: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffffa00;

    // 0x180c73ebb: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v8680;

    // 0x180c73ec5: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v8693;

    // 0x180c73ecd: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t618;
    *(uint8_t*)0x7fff001fee7e = t619;
    *(uint8_t*)0x7fff001fee7d = t620;
    *(uint8_t*)0x7fff001fee7c = t621;
    *(uint8_t*)0x7fff001fee7b = t622;
    *(uint8_t*)0x7fff001fee7a = t623;
    *(uint8_t*)0x7fff001fee79 = t624;
    *(uint64_t*)0x7fff001fee78 = v8706;

    // 0x180c73ed1: mov qword ptr [r8 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t625;
    *(uint8_t*)0x7fff001feebe = t626;
    *(uint8_t*)0x7fff001feebd = t627;
    *(uint8_t*)0x7fff001feebc = t628;
    *(uint8_t*)0x7fff001feebb = t629;
    *(uint8_t*)0x7fff001feeba = t630;
    *(uint8_t*)0x7fff001feeb9 = t631;
    *(uint64_t*)0x7fff001feeb8 = v8463;

    // 0x180c73edf: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x600;

    // 0x180c73f74: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xfb;
    *(uint64_t*)0x7fff001feec0 = v8938;

    // 0x180c73fa8: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t632;
    *(uint8_t*)0x7fff001feefe = t633;
    *(uint8_t*)0x7fff001feefd = t634;
    *(uint8_t*)0x7fff001feefc = t635;
    *(uint8_t*)0x7fff001feefb = t636;
    *(uint8_t*)0x7fff001feefa = t637;
    *(uint8_t*)0x7fff001feef9 = t638;
    *(uint64_t*)0x7fff001feef8 = v9005;

    // 0x180c73fd7: cmp qword ptr [rbp - 0x148], 0
    *(bytes<0>*)<sym> = v6416;

    // 0x180c74017: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t639;
    *(uint8_t*)0x7fff001fef0e = t640;
    *(uint8_t*)0x7fff001fef0d = t641;
    *(uint8_t*)0x7fff001fef0c = t642;
    *(uint8_t*)0x7fff001fef0b = t643;
    *(uint8_t*)0x7fff001fef0a = t644;
    *(uint8_t*)0x7fff001fef09 = t645;
    *(uint64_t*)0x7fff001fef08 = v9118;

    // 0x180c74054: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t646;
    *(uint8_t*)0x7fff001fef66 = t647;
    *(uint8_t*)0x7fff001fef65 = t648;
    *(uint8_t*)0x7fff001fef64 = t649;
    *(uint8_t*)0x7fff001fef63 = t650;
    *(uint8_t*)0x7fff001fef62 = t651;
    *(uint8_t*)0x7fff001fef61 = t652;
    *(uint64_t*)0x7fff001fef60 = v9210;

    // 0x180c741e9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x64;
    *(uint8_t*)0x7fff001fefb6 = 0x74;
    *(uint8_t*)0x7fff001fefb5 = 0xba;
    *(uint8_t*)0x7fff001fefb4 = 0xc1;
    *(uint8_t*)0x7fff001fefb3 = 0x88;
    *(uint8_t*)0x7fff001fefb2 = 0x2d;
    *(uint8_t*)0x7fff001fefb1 = 0x30;
    *(uint64_t*)0x7fff001fefb0 = v9414;

    // 0x180c741f1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9638;

    // 0x180c741f9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9628;

    // 0x180c74279: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v9805;

    // 0x180c742a7: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v9849;

    // 0x1803eeb1a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803eeb1f;

    // 0x1803eeb27: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803eeb2c;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t660;
    *(uint8_t*)0x7fff001feff6 = t661;
    *(uint8_t*)0x7fff001feff5 = t662;
    *(uint8_t*)0x7fff001feff4 = t663;
    *(uint8_t*)0x7fff001feff3 = t664;
    *(uint8_t*)0x7fff001feff2 = t665;
    *(uint8_t*)0x7fff001feff1 = t666;
    *(uint64_t*)0x7fff001feff0 = v10120;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t667;
    *(uint8_t*)0x7fff001fefee = t668;
    *(uint8_t*)0x7fff001fefed = t669;
    *(uint8_t*)0x7fff001fefec = t670;
    *(uint8_t*)0x7fff001fefeb = t671;
    *(uint8_t*)0x7fff001fefea = t672;
    *(uint8_t*)0x7fff001fefe9 = t673;
    *(uint64_t*)0x7fff001fefe8 = v10124;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v10140;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v10098;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t688;
    *(uint8_t*)0x7fff001fefd6 = t689;
    *(uint8_t*)0x7fff001fefd5 = t690;
    *(uint8_t*)0x7fff001fefd4 = t691;
    *(uint8_t*)0x7fff001fefd3 = t692;
    *(uint8_t*)0x7fff001fefd2 = t693;
    *(uint8_t*)0x7fff001fefd1 = t694;
    *(uint64_t*)0x7fff001fefd0 = v10132;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x153b3e3d00ec984a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t695;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t695;

    // 0x153b3e3d00ec984c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t696;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t696;

    // 0x153b3e3d00ec984e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t697;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t697;

    // 0x153b3e3d00ec9850: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t698;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t698;

    // 0x153b3e3d00ec9852: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t699;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t699;

    // 0x153b3e3d00ec9854: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t700;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t700;

    // 0x153b3e3d00ec9856: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t701;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t701;

    // 0x153b3e3d00ec9858: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t702;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t702;

    // 0x153b3e3d00ec985a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t703;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t703;

    // 0x153b3e3d00ec985c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t704;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t704;

    // 0x153b3e3d00ec985e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t705;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t705;

    // 0x153b3e3d00ec9860: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t706;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t706;

    // 0x153b3e3d00ec9862: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t707;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t707;

    // 0x153b3e3d00ec9864: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t708;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t708;

    // 0x153b3e3d00ec9866: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t709;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t709;

    // 0x153b3e3d00ec9868: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t710;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t710;

    // 0x153b3e3d00ec986a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t711;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t711;

    // 0x153b3e3d00ec986c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t712;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t712;

    // 0x153b3e3d00ec986e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t713;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t713;

    // 0x153b3e3d00ec9870: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t714;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t714;

    // 0x153b3e3d00ec9872: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t715;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t715;

    // 0x153b3e3d00ec9874: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t716;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t716;

    // 0x153b3e3d00ec9876: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t717;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t717;

    // 0x153b3e3d00ec9878: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t718;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t718;

    // 0x153b3e3d00ec987a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t719;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t719;

    // 0x153b3e3d00ec987c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t720;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t720;

    // 0x153b3e3d00ec987e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t721;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t721;

    // 0x153b3e3d00ec9880: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t722;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t722;

    // 0x153b3e3d00ec9882: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t723;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t723;

    // 0x153b3e3d00ec9884: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t724;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t724;

    // 0x153b3e3d00ec9886: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t725;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t725;

    // 0x153b3e3d00ec9888: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t726;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t726;

    // 0x153b3e3d00ec988a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t727;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t727;

    // 0x153b3e3d00ec988c: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t728;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t728;

    // 0x153b3e3d00ec988e: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t729;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t729;

    // 0x153b3e3d00ec9890: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t730;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t730;

    // 0x153b3e3d00ec9892: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t731;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t731;

    // 0x153b3e3d00ec9894: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t732;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t732;

    // 0x153b3e3d00ec9896: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t733;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t733;

    // 0x153b3e3d00ec9898: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t734;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t734;

    // 0x153b3e3d00ec989a: add byte ptr [rax], al
    *(uint8_t*)0x3e69b1b5cc6e75dc = t735;
    *(uint8_t*)0x3e69b1b5cc6e75dc = t735;
```
