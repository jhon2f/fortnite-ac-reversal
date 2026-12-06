# Devirtualized pseudocode — chain bdll_18040b75d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040b75d` |
| seed | `0xb2bdcac541093223` |
| insns_emulated | `3773` |
| expected_insns | `1105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd6b9c92c7100e4d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1087 |
| raw mem_writes | 6518 |
| stmts after lifting | 2619 |
| constant-only writes before fold | 1354 |
| constant-only writes after fold  | 1354 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0xd96fc5286a6735d0
   rcx = 0x805096f9aa83a7c
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xd6b9c92c7100e4db
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2058)
    t2 = (v2839 - v2829)
    t3 = (v2849 + v2841)
    t4 = (v4786 ^ v4782)
    t5 = (v4788 * v4782)
    t6 = (v4799 >> 0x3c)
    t7 = (v4808 >> 0x20)
    t8 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
    t9 = (v4817 ^ v4795)
   t10 = (v4833 ^ v4831)
   t11 = (v4835 * v4831)
   t12 = (v4846 >> 0x3c)
   t13 = (v4855 >> 0x20)
   t14 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t15 = (v4824 * v4782)
   t16 = (v4864 ^ v4842)
   t17 = (v4875 * v4831)
   t18 = (v4882 ^ v4871)
   t19 = (v4895 ^ v4893)
   t20 = (v4897 * v4893)
   t21 = (v4908 >> 0x3c)
   t22 = (v4917 >> 0x20)
   t23 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t24 = (v4933 + v4886)
   t25 = (v4926 ^ v4904)
   t26 = (v4943 * v4893)
   t27 = (v4950 ^ v4871)
   t28 = (v4961 ^ v4954)
   t29 = (v4972 ^ v4970)
   t30 = (v4974 * v4970)
   t31 = (v4985 >> 0x3c)
   t32 = (v4994 >> 0x20)
   t33 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t34 = (v5003 ^ v4981)
   t35 = (v5010 * v4970)
   t36 = (v5017 ^ v4871)
   t37 = (v5028 ^ v5021)
   t38 = (v5030 | v4963)
   t39 = concat(0x0, ((v5064 == 1) ? 0x1 : 0x0))
   t40 = (v5070 ^ v5068)
   t41 = (v5072 * v5068)
   t42 = (v5083 >> 0x3c)
   t43 = (v5092 >> 0x20)
   t44 = (v5094 >> (zext<64>(extract<7:0>(v5085)) & 0x3f))
   t45 = (v5101 ^ v5079)
   t46 = (v5108 * v5068)
   t47 = (v5115 ^ v4871)
   t48 = concat(0x0, ((v5134 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5140)
   t50 = (v5141 * v4935)
   t51 = (v5207 ^ v5203)
   t52 = (v5209 * v5203)
   t53 = (v5220 >> 0x3c)
   t54 = (v5229 >> 0x20)
   t55 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t56 = (v5238 ^ v5216)
   t57 = (v5254 ^ v5252)
   t58 = (v5256 * v5252)
   t59 = (v5267 >> 0x3c)
   t60 = (v5276 >> 0x20)
   t61 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t62 = (v5245 * v5203)
   t63 = (v5285 ^ v5263)
   t64 = (v5296 * v5252)
   t65 = (v5342 - v5152)
   t66 = (v5292 ^ v5303)
   t67 = (v5376 ^ v5369)
   t68 = concat(0x0, ((v5390 == 0) ? 0x1 : 0x0))
   t69 = (v5407 ^ v5405)
   t70 = (v5409 * v5405)
   t71 = (v5420 >> 0x3c)
   t72 = (v5429 >> 0x20)
   t73 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t74 = (v5438 ^ v5416)
   t75 = (v5445 * v5405)
   t76 = (v5452 ^ v5303)
   t77 = (v5463 ^ v5456)
   t78 = concat(0x0, ((v5477 == 0) ? 0x1 : 0x0))
   t79 = (v5494 ^ v5492)
   t80 = (v5496 * v5492)
   t81 = (v5507 >> 0x3c)
   t82 = (v5516 >> 0x20)
   t83 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t84 = (v5525 ^ v5503)
   t85 = (v5532 * v5492)
   t86 = (v5539 ^ v5303)
   t87 = (v5550 ^ v5543)
   t88 = concat(0x0, ((v5564 == 0) ? 0x1 : 0x0))
   t89 = (v5472 | v5385)
   t90 = (v5579 | v5559)
   t91 = concat(extract<63:8>(v5593), 0x4e)
   t92 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
   t93 = (v5614 ^ v5612)
   t94 = (v5616 * v5612)
   t95 = (v5627 >> 0x3c)
   t96 = (v5636 >> 0x20)
   t97 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t98 = zext<?>(v5652)
   t99 = (v5645 ^ v5623)
  t100 = (v5673 * v5612)
  t101 = (v5680 ^ v5303)
  t102 = (v5344 + v5365)
  t103 = (v5704 - v5702)
  t104 = (v5716 ^ v5714)
  t105 = (v5718 * v5714)
  t106 = (v5729 >> 0x3c)
  t107 = (v5738 >> 0x20)
  t108 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
  t109 = (v5754 + v5706)
  t110 = (v5747 ^ v5725)
  t111 = (v5764 * v5714)
  t112 = (v5777 ^ v5775)
  t113 = (v5779 * v5775)
  t114 = (v5790 >> 0x3c)
  t115 = (v5799 >> 0x20)
  t116 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t117 = (v5808 ^ v5786)
  t118 = (v5815 * v5775)
  t119 = (v5771 ^ v5822)
  t120 = (v5833 ^ v5826)
  t121 = (v5857 ^ v5855)
  t122 = (v5859 * v5855)
  t123 = (v5870 >> 0x3c)
  t124 = (v5879 >> 0x20)
  t125 = (v5881 >> (zext<64>(extract<7:0>(v5872)) & 0x3f))
  t126 = (v5888 ^ v5866)
  t127 = (v5895 * v5855)
  t128 = (v5902 ^ v5822)
  t129 = (v5915 ^ v5913)
  t130 = (v5917 * v5913)
  t131 = (v5928 >> 0x3c)
  t132 = (v5937 >> 0x20)
  t133 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t134 = (v5953 ^ v5906)
  t135 = (v5946 ^ v5924)
  t136 = (v5975 * v5913)
  t137 = (v5982 ^ v5822)
  t138 = (v5993 ^ v5986)
  t139 = (v5756 * v5660)
  t140 = (v5702 + v6002)
  t141 = (v6036 - v6028)
  t142 = -(v6028)
  t143 = (v6071 | v5842)
  t144 = (v6073 | v5995)
  t145 = concat(0x0, ((v6092 == 1) ? 0x1 : 0x0))
  t146 = (v6100 ^ v6098)
  t147 = (v6102 * v6098)
  t148 = (v6113 >> 0x3c)
  t149 = (v6122 >> 0x20)
  t150 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
  t151 = zext<?>(v6155)
  t152 = (v6131 ^ v6109)
  t153 = (v6174 * v6098)
  t154 = (v6181 ^ v5822)
  t155 = (v6192 - v6067)
  t156 = (v6202 + v6185)
  t157 = (v6204 + v6194)
  t158 = (v6212 * v6156)
  t159 = (v6067 + v6220)
  t160 = (v6046 - v6224)
  t161 = (v6240 + v6232)
  t162 = (v6194 - v6220)
  t163 = (v6638 + v6631)
  t164 = (v6662 + v6654)
  t165 = (v6672 + v6674)
  t166 = (v5365 + v6676)
  t167 = (v6695 + v6002)
  t168 = (v6703 + v6224)
  t169 = (v6876 * v6867)
  t170 = (v5995 | v5955)
  t171 = (v6921 - v6919)
  t172 = (v6912 | v5835)
  t173 = (0x1c984 + (v6955 + v6733))
  t174 = concat(0x7fff001fee, ((v6936 == 0) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v6936 == 0) ? 0x1 : 0x0))
  t176 = zext<?>(v7008)
  t177 = zext<?>(v7013)
  t178 = (v7021 * v6923)
  t179 = (v7028 + v6919)
  t180 = (v7148 + v5684)
  t181 = (v7125 + v6185)
  t182 = (v7156 * v7172)
  t183 = (v7164 - v7174)
  t184 = (v7199 + v7178)
  t185 = (v7201 * v6805)
  t186 = (v7224 - v7186)
  t187 = (v7232 - v7209)
  t188 = (v7248 + v7240)
  t189 = (v7260 - v5152)
  t190 = (v7276 + v7268)
  t191 = (v7348 * v6805)
  t192 = (v7360 - v7356)
  t193 = (v7072 + v7368)
  t194 = (v7447 * v7172)
  t195 = (v7441 - v7455)
  t196 = (v7478 + v7470)
  t197 = (v7470 - v7488)
  t198 = (v7511 + v7503)
  t199 = (v7513 * v6805)
  t200 = (v7503 - v7521)
  t201 = (v7555 + v7536)
  t202 = (v7571 | v6805)
  t203 = (v7587 - v7585)
  t204 = (v7578 | v7288)
  t205 = (v7597 | v7119)
  t206 = (v7606 * v7589)
  t207 = (v7613 + v7585)
  t208 = -(v7617)
  t209 = (v7613 + v7629)
  t210 = (v7589 - v7633)
  t211 = (v7649 - v7617)
  t212 = (v7617 + v7629)
  t213 = (v7651 - v7629)
  t214 = (v7641 * v7669)
  t215 = (v7659 + v7671)
  t216 = (v7661 - v7671)
  t217 = (v7728 + v7720)
  t218 = (v7730 * v7738)
  t219 = (v7744 - v7740)
  t220 = (v7740 + v3178)
  t221 = (v7791 | v5479)
  t222 = (v7800 | v7793)
  t223 = (v7809 | v7331)
  t224 = (v7816 | v7669)
  t225 = (v7839 * v7830)
  t226 = (v7845 + v7841)
  t227 = (v7899 * v7901)
  t228 = (v7903 + v7881)
  t229 = (v7901 + v7881)
  t230 = (v7921 - v7917)
  t231 = (v7929 * v7937)
  t232 = (v7917 + v7891)
  t233 = (v7948 + v7944)
  t234 = (v7975 - v7977)
  t235 = (v7979 * v7738)
  t236 = (v7977 + v7987)
  t237 = (v8001 - v7987)
  t238 = (v8017 + v8025)
  t239 = (v7881 + v3081)
  t240 = (v7937 | v7915)
  t241 = (v8066 * v8058)
  t242 = (v8073 + v7891)
  t243 = (v8118 + v7356)
  t244 = (v8185 + v7174)
  t245 = (v8193 + v7209)
  t246 = (v8209 + v8201)
  t247 = (v8238 + v8175)
  t248 = (v8248 + v8240)
  t249 = (v8327 + v8319)
  t250 = (v8341 + v7455)
  t251 = (v8349 + v7488)
  t252 = (v8357 + v7521)
  t253 = (v8389 + v8381)
  t254 = (v8391 + v6957)
  t255 = (v8627 * v8625)
  t256 = (v8633 >> 0x20)
  t257 = (v8642 >> 0x3c)
  t258 = (v8635 >> (zext<64>(extract<7:0>(v8644)) & 0x3f))
  t259 = (v8629 ^ v8651)
  t260 = (v8689 * v8625)
  t261 = (v8696 ^ v8463)
  t262 = (v8751 * v8700)
  t263 = (v8757 ^ v8753)
  t264 = zext<?>(v8779)
  t265 = (v8789 * v8700)
  t266 = (v8795 ^ v8791)
  t267 = (((~(v8844) & ~(v8848)) == 1) ? v8797 : v8840)
  t268 = (v8852 * v8700)
  t269 = (v8858 ^ v8463)
  t270 = (v8871 ^ v8854)
  t271 = (v8885 * v8700)
  t272 = (v8891 - v8887)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2247)
  t330 = extract<55:48>(v2247)
  t331 = extract<47:40>(v2247)
  t332 = extract<39:32>(v2247)
  t333 = extract<31:24>(v2247)
  t334 = extract<23:16>(v2247)
  t335 = extract<15:8>(v2247)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v2805)
  t358 = extract<55:48>(v2805)
  t359 = extract<47:40>(v2805)
  t360 = extract<39:32>(v2805)
  t361 = extract<31:24>(v2805)
  t362 = extract<23:16>(v2805)
  t363 = extract<15:8>(v2805)
  t364 = extract<63:56>(v2926)
  t365 = extract<55:48>(v2926)
  t366 = extract<47:40>(v2926)
  t367 = extract<39:32>(v2926)
  t368 = extract<31:24>(v2926)
  t369 = extract<23:16>(v2926)
  t370 = extract<15:8>(v2926)
  t371 = extract<63:56>(v3014)
  t372 = extract<55:48>(v3014)
  t373 = extract<47:40>(v3014)
  t374 = extract<39:32>(v3014)
  t375 = extract<31:24>(v3014)
  t376 = extract<23:16>(v3014)
  t377 = extract<15:8>(v3014)
  t378 = extract<63:56>(v3027)
  t379 = extract<55:48>(v3027)
  t380 = extract<47:40>(v3027)
  t381 = extract<39:32>(v3027)
  t382 = extract<31:24>(v3027)
  t383 = extract<23:16>(v3027)
  t384 = extract<15:8>(v3027)
  t385 = extract<63:56>(v3053)
  t386 = extract<55:48>(v3053)
  t387 = extract<47:40>(v3053)
  t388 = extract<39:32>(v3053)
  t389 = extract<31:24>(v3053)
  t390 = extract<23:16>(v3053)
  t391 = extract<15:8>(v3053)
  t392 = extract<63:56>(v3068)
  t393 = extract<55:48>(v3068)
  t394 = extract<47:40>(v3068)
  t395 = extract<39:32>(v3068)
  t396 = extract<31:24>(v3068)
  t397 = extract<23:16>(v3068)
  t398 = extract<15:8>(v3068)
  t399 = extract<63:56>(v3081)
  t400 = extract<55:48>(v3081)
  t401 = extract<47:40>(v3081)
  t402 = extract<39:32>(v3081)
  t403 = extract<31:24>(v3081)
  t404 = extract<23:16>(v3081)
  t405 = extract<15:8>(v3081)
  t406 = extract<63:56>(v3120)
  t407 = extract<55:48>(v3120)
  t408 = extract<47:40>(v3120)
  t409 = extract<39:32>(v3120)
  t410 = extract<31:24>(v3120)
  t411 = extract<23:16>(v3120)
  t412 = extract<15:8>(v3120)
  t413 = (v5119 - v5126)
  t414 = (extract<31:0>(v5138) & extract<31:0>(v5066))
  t415 = extract<63:56>(v5152)
  t416 = extract<55:48>(v5152)
  t417 = extract<47:40>(v5152)
  t418 = extract<39:32>(v5152)
  t419 = extract<31:24>(v5152)
  t420 = extract<23:16>(v5152)
  t421 = extract<15:8>(v5152)
  t422 = (extract<31:0>(v5610) & 0x1)
  t423 = extract<63:56>(v5653)
  t424 = extract<55:48>(v5653)
  t425 = extract<47:40>(v5653)
  t426 = extract<39:32>(v5653)
  t427 = extract<31:24>(v5652)
  t428 = extract<23:16>(v5652)
  t429 = extract<15:8>(v5652)
  t430 = extract<63:56>(v5684)
  t431 = extract<55:48>(v5684)
  t432 = extract<47:40>(v5684)
  t433 = extract<39:32>(v5684)
  t434 = extract<31:24>(v5684)
  t435 = extract<23:16>(v5684)
  t436 = extract<15:8>(v5684)
  t437 = extract<63:56>(v5835)
  t438 = extract<55:48>(v5835)
  t439 = extract<47:40>(v5835)
  t440 = extract<39:32>(v5835)
  t441 = extract<31:24>(v5835)
  t442 = extract<23:16>(v5835)
  t443 = extract<15:8>(v5835)
  t444 = extract<63:56>(v5955)
  t445 = extract<55:48>(v5955)
  t446 = extract<47:40>(v5955)
  t447 = extract<39:32>(v5955)
  t448 = extract<31:24>(v5955)
  t449 = extract<23:16>(v5955)
  t450 = extract<15:8>(v5955)
  t451 = extract<63:56>(v6002)
  t452 = extract<55:48>(v6002)
  t453 = extract<47:40>(v6002)
  t454 = extract<39:32>(v6002)
  t455 = extract<31:24>(v6002)
  t456 = extract<23:16>(v6002)
  t457 = extract<15:8>(v6002)
  t458 = (extract<31:0>(v6096) & 0x1)
  t459 = extract<63:56>(v6156)
  t460 = extract<55:48>(v6156)
  t461 = extract<47:40>(v6156)
  t462 = extract<39:32>(v6156)
  t463 = extract<31:24>(v6155)
  t464 = extract<23:16>(v6155)
  t465 = extract<15:8>(v6155)
  t466 = extract<63:56>(v6676)
  t467 = extract<55:48>(v6676)
  t468 = extract<47:40>(v6676)
  t469 = extract<39:32>(v6676)
  t470 = extract<31:24>(v6676)
  t471 = extract<23:16>(v6676)
  t472 = extract<15:8>(v6676)
  t473 = extract<63:56>(v6809)
  t474 = extract<55:48>(v6809)
  t475 = extract<47:40>(v6809)
  t476 = extract<39:32>(v6809)
  t477 = extract<63:56>(v6836)
  t478 = extract<55:48>(v6836)
  t479 = extract<47:40>(v6836)
  t480 = extract<39:32>(v6836)
  t481 = extract<63:56>(v6957)
  t482 = extract<55:48>(v6957)
  t483 = extract<47:40>(v6957)
  t484 = extract<39:32>(v6957)
  t485 = extract<31:24>(v6957)
  t486 = extract<23:16>(v6957)
  t487 = extract<15:8>(v6957)
  t488 = extract<63:56>(v6888)
  t489 = extract<55:48>(v6888)
  t490 = extract<47:40>(v6888)
  t491 = extract<39:32>(v6888)
  t492 = extract<31:24>(v6888)
  t493 = extract<23:16>(v6888)
  t494 = extract<15:8>(v6888)
  t495 = ((v6936 == 0) ? 0x1 : 0x0)
  t496 = zext<?>(v7007)
  t497 = (v7008 & 0x1)
  t498 = extract<63:56>(v7032)
  t499 = extract<55:48>(v7032)
  t500 = extract<47:40>(v7032)
  t501 = extract<39:32>(v7032)
  t502 = extract<31:24>(v7032)
  t503 = extract<23:16>(v7032)
  t504 = extract<15:8>(v7032)
  t505 = extract<63:56>(v7174)
  t506 = extract<55:48>(v7174)
  t507 = extract<47:40>(v7174)
  t508 = extract<39:32>(v7174)
  t509 = extract<31:24>(v7174)
  t510 = extract<23:16>(v7174)
  t511 = extract<15:8>(v7174)
  t512 = extract<63:56>(v7209)
  t513 = extract<55:48>(v7209)
  t514 = extract<47:40>(v7209)
  t515 = extract<39:32>(v7209)
  t516 = extract<31:24>(v7209)
  t517 = extract<23:16>(v7209)
  t518 = extract<15:8>(v7209)
  t519 = extract<63:56>(v7455)
  t520 = extract<55:48>(v7455)
  t521 = extract<47:40>(v7455)
  t522 = extract<39:32>(v7455)
  t523 = extract<31:24>(v7455)
  t524 = extract<23:16>(v7455)
  t525 = extract<15:8>(v7455)
  t526 = extract<63:56>(v7488)
  t527 = extract<55:48>(v7488)
  t528 = extract<47:40>(v7488)
  t529 = extract<39:32>(v7488)
  t530 = extract<31:24>(v7488)
  t531 = extract<23:16>(v7488)
  t532 = extract<15:8>(v7488)
  t533 = extract<63:56>(v7521)
  t534 = extract<55:48>(v7521)
  t535 = extract<47:40>(v7521)
  t536 = extract<39:32>(v7521)
  t537 = extract<31:24>(v7521)
  t538 = extract<23:16>(v7521)
  t539 = extract<15:8>(v7521)
  t540 = extract<63:56>(v7536)
  t541 = extract<55:48>(v7536)
  t542 = extract<47:40>(v7536)
  t543 = extract<39:32>(v7536)
  t544 = extract<31:24>(v7536)
  t545 = extract<23:16>(v7536)
  t546 = extract<15:8>(v7536)
  t547 = extract<63:56>(v7697)
  t548 = extract<55:48>(v7697)
  t549 = extract<47:40>(v7697)
  t550 = extract<39:32>(v7697)
  t551 = extract<31:24>(v7697)
  t552 = extract<23:16>(v7697)
  t553 = extract<15:8>(v7697)
  t554 = extract<63:56>(v7772)
  t555 = extract<55:48>(v7772)
  t556 = extract<47:40>(v7772)
  t557 = extract<39:32>(v7772)
  t558 = extract<31:24>(v7772)
  t559 = extract<23:16>(v7772)
  t560 = extract<15:8>(v7772)
  t561 = extract<63:56>(v7956)
  t562 = extract<55:48>(v7956)
  t563 = extract<47:40>(v7956)
  t564 = extract<39:32>(v7956)
  t565 = extract<31:24>(v7956)
  t566 = extract<23:16>(v7956)
  t567 = extract<15:8>(v7956)
  t568 = extract<63:56>(v8039)
  t569 = extract<55:48>(v8039)
  t570 = extract<47:40>(v8039)
  t571 = extract<39:32>(v8039)
  t572 = extract<31:24>(v8039)
  t573 = extract<23:16>(v8039)
  t574 = extract<15:8>(v8039)
  t575 = extract<63:56>(v8077)
  t576 = extract<55:48>(v8077)
  t577 = extract<47:40>(v8077)
  t578 = extract<39:32>(v8077)
  t579 = extract<31:24>(v8077)
  t580 = extract<23:16>(v8077)
  t581 = extract<15:8>(v8077)
  t582 = extract<63:56>(v8156)
  t583 = extract<55:48>(v8156)
  t584 = extract<47:40>(v8156)
  t585 = extract<39:32>(v8156)
  t586 = extract<31:24>(v8156)
  t587 = extract<23:16>(v8156)
  t588 = extract<15:8>(v8156)
  t589 = extract<63:56>(v8219)
  t590 = extract<55:48>(v8219)
  t591 = extract<47:40>(v8219)
  t592 = extract<39:32>(v8219)
  t593 = extract<31:24>(v8219)
  t594 = extract<23:16>(v8219)
  t595 = extract<15:8>(v8219)
  t596 = extract<63:56>(v8258)
  t597 = extract<55:48>(v8258)
  t598 = extract<47:40>(v8258)
  t599 = extract<39:32>(v8258)
  t600 = extract<31:24>(v8258)
  t601 = extract<23:16>(v8258)
  t602 = extract<15:8>(v8258)
  t603 = extract<63:56>(v8457)
  t604 = extract<55:48>(v8457)
  t605 = extract<47:40>(v8457)
  t606 = extract<39:32>(v8457)
  t607 = extract<31:24>(v8457)
  t608 = extract<23:16>(v8457)
  t609 = extract<15:8>(v8457)
  t610 = extract<63:56>(v8461)
  t611 = extract<55:48>(v8461)
  t612 = extract<47:40>(v8461)
  t613 = extract<39:32>(v8461)
  t614 = extract<31:24>(v8461)
  t615 = extract<23:16>(v8461)
  t616 = extract<15:8>(v8461)
  t617 = extract<63:56>(v8481)
  t618 = extract<55:48>(v8481)
  t619 = extract<47:40>(v8481)
  t620 = extract<39:32>(v8481)
  t621 = extract<31:24>(v8481)
  t622 = extract<23:16>(v8481)
  t623 = extract<15:8>(v8481)
  t624 = extract<63:56>(v8477)
  t625 = extract<55:48>(v8477)
  t626 = extract<47:40>(v8477)
  t627 = extract<39:32>(v8477)
  t628 = extract<31:24>(v8477)
  t629 = extract<23:16>(v8477)
  t630 = extract<15:8>(v8477)
  t631 = extract<63:56>(v8435)
  t632 = extract<55:48>(v8435)
  t633 = extract<47:40>(v8435)
  t634 = extract<39:32>(v8435)
  t635 = extract<31:24>(v8435)
  t636 = extract<23:16>(v8435)
  t637 = extract<15:8>(v8435)
  t638 = extract<63:56>(v8491)
  t639 = extract<55:48>(v8491)
  t640 = extract<47:40>(v8491)
  t641 = extract<39:32>(v8491)
  t642 = extract<31:24>(v8491)
  t643 = extract<23:16>(v8491)
  t644 = extract<15:8>(v8491)
  t645 = extract<63:56>(v8469)
  t646 = extract<55:48>(v8469)
  t647 = extract<47:40>(v8469)
  t648 = extract<39:32>(v8469)
  t649 = extract<31:24>(v8469)
  t650 = extract<23:16>(v8469)
  t651 = extract<15:8>(v8469)
  t652 = extract<63:56>(v8617)
  t653 = extract<55:48>(v8617)
  t654 = extract<47:40>(v8617)
  t655 = extract<39:32>(v8617)
  t656 = extract<31:24>(v8617)
  t657 = extract<23:16>(v8617)
  t658 = extract<15:8>(v8617)
  t659 = extract<63:56>(v8619)
  t660 = extract<55:48>(v8619)
  t661 = extract<47:40>(v8619)
  t662 = extract<39:32>(v8619)
  t663 = extract<31:24>(v8619)
  t664 = extract<23:16>(v8619)
  t665 = extract<15:8>(v8619)
  t666 = extract<31:0>(v8759)
  t667 = -(v8806)
  t668 = extract<63:56>(v8463)
  t669 = extract<55:48>(v8463)
  t670 = extract<47:40>(v8463)
  t671 = extract<39:32>(v8463)
  t672 = extract<31:24>(v8463)
  t673 = extract<23:16>(v8463)
  t674 = extract<15:8>(v8463)
  t675 = extract<7:0>(v8887)
  t676 = (0x2 * extract<7:0>(v8887))
  t677 = (0x3 * extract<7:0>(v8887))
  t678 = (0x4 * extract<7:0>(v8887))
  t679 = (0x5 * extract<7:0>(v8887))
  t680 = (0x6 * extract<7:0>(v8887))
  t681 = (0x7 * extract<7:0>(v8887))
  t682 = (0x8 * extract<7:0>(v8887))
  t683 = (0x9 * extract<7:0>(v8887))
  t684 = (0xa * extract<7:0>(v8887))
  t685 = (0xb * extract<7:0>(v8887))
  t686 = (0xc * extract<7:0>(v8887))
  t687 = (0xd * extract<7:0>(v8887))
  t688 = (0xe * extract<7:0>(v8887))
  t689 = (0xf * extract<7:0>(v8887))
  t690 = (0x10 * extract<7:0>(v8887))
  t691 = (0x11 * extract<7:0>(v8887))
  t692 = (0x12 * extract<7:0>(v8887))
  t693 = (0x13 * extract<7:0>(v8887))
  t694 = (0x14 * extract<7:0>(v8887))
  t695 = (0x15 * extract<7:0>(v8887))
  t696 = (0x16 * extract<7:0>(v8887))
  t697 = (0x17 * extract<7:0>(v8887))
  t698 = (0x18 * extract<7:0>(v8887))
  t699 = (0x19 * extract<7:0>(v8887))
  t700 = (0x1a * extract<7:0>(v8887))
  t701 = (0x1b * extract<7:0>(v8887))
  t702 = (0x1c * extract<7:0>(v8887))
  t703 = (0x1d * extract<7:0>(v8887))
  t704 = (0x1e * extract<7:0>(v8887))
  t705 = (0x1f * extract<7:0>(v8887))
  t706 = (0x20 * extract<7:0>(v8887))
  t707 = (0x21 * extract<7:0>(v8887))
  t708 = (0x22 * extract<7:0>(v8887))
  t709 = (0x23 * extract<7:0>(v8887))
  t710 = (0x24 * extract<7:0>(v8887))
  t711 = (0x25 * extract<7:0>(v8887))
  t712 = (0x26 * extract<7:0>(v8887))
  t713 = (0x27 * extract<7:0>(v8887))
  t714 = (0x28 * extract<7:0>(v8887))
  t715 = (0x29 * extract<7:0>(v8887))
  t716 = (0x2a * extract<7:0>(v8887))
  t717 = (0x2b * extract<7:0>(v8887))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180038b6b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18113cfce: mov rbp, rsp
    rbp = v2770;

    // 0x18113cfd8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18113cfe3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18113cfec: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18113d001: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x18113d00d: mov rcx, r9
    rcx = v2837;

    // 0x18113d010: sub rcx, rax
    rcx = t2;

    // 0x18113d01d: add rdx, rcx
    rdx = t3;

    // 0x18113d047: mov r10, rsi
    r10 = v2890;

    // 0x18113d05d: mov r8, rsi
    r8 = v2911;

    // 0x18113d064: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18113d08a: mov rcx, rsi
    rcx = v2956;

    // 0x18113d08d: or rcx, r10
    rcx = v2892;

    // 0x18113d098: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18113d0a4: add rcx, rax
    rcx = v2829;

    // 0x18113d0a7: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18113d0b3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18113d0d1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18113d0e0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18113d0e8: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18113d0f7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18113d115: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18113d124: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18113d175: imul rdi, r8
    rdi = v3197;

    // 0x18113d1f6: mov r15, r9
    r15 = v3393;

    // 0x18113d1f9: xor r15, r14
    r15 = v3402;

    // 0x18113d200: mov rcx, r15
    rcx = v3413;

    // 0x18113d207: mov r11, r15
    r11 = v3413;

    // 0x18113d222: mov r13, r9
    r13 = v3393;

    // 0x18113d225: xor r13, r12
    r13 = v3453;

    // 0x18113d22c: mov rcx, r13
    rcx = v3464;

    // 0x18113d233: mov r10, r13
    r10 = v3464;

    // 0x18113d265: mov r15, r9
    r15 = v3393;

    // 0x18113d268: xor r15, r11
    r15 = v3531;

    // 0x18113d26f: mov rcx, r15
    rcx = v3542;

    // 0x18113d276: mov r12, r15
    r12 = v3542;

    // 0x18113d2a4: xor r9, r14
    r9 = v3605;

    // 0x18113d2ab: mov rcx, r9
    rcx = v3614;

    // 0x18113d2b2: mov r15, r9
    r15 = v3614;

    // 0x18113d301: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x18113d318: mov r9, qword ptr [rbp - 0x28]
    r9 = v2892;

    // 0x18113d335: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3209;

    // 0x18113d366: mov r13, qword ptr [rbp - 0x10]
    r13 = v2911;

    // 0x18113d36a: imul rcx, r13
    rcx = v3883;

    // 0x18113d38e: mov rax, rsi
    rax = v3856;

    // 0x18113d391: mov rdx, r9
    rdx = v3809;

    // 0x18113d3b9: mov r10, r11
    r10 = v3942;

    // 0x18113d3c6: mov rax, rdi
    rax = v3990;

    // 0x18113d3c9: sub rax, r11
    rax = v3992;

    // 0x18113d3d6: mov rcx, r11
    rcx = v3942;

    // 0x18113d3dc: mov rbx, r15
    rbx = v3967;

    // 0x18113d3e5: mov r14, r11
    r14 = v3942;

    // 0x18113d3e8: sub r14, r15
    r14 = v4030;

    // 0x18113d3eb: mov r9, r11
    r9 = v3942;

    // 0x18113d410: or rcx, r14
    rcx = v4056;

    // 0x18113d41d: mov r15, rcx
    r15 = v4112;

    // 0x18113d420: mov rdx, rcx
    rdx = v4112;

    // 0x18113d423: xor r15, r14
    r15 = v4119;

    // 0x18113d42a: mov rcx, r15
    rcx = v4132;

    // 0x18113d431: mov rbx, r15
    rbx = v4132;

    // 0x18113d44c: mov r15, rdx
    r15 = v4123;

    // 0x18113d44f: mov r11, rdx
    r11 = v4123;

    // 0x18113d452: xor r15, r14
    r15 = v4172;

    // 0x18113d459: mov rcx, r15
    rcx = v4185;

    // 0x18113d460: mov rdx, r15
    rdx = v4185;

    // 0x18113d492: mov r15, r11
    r15 = v4176;

    // 0x18113d49c: xor r15, rbx
    r15 = v4251;

    // 0x18113d4a3: mov rcx, r15
    rcx = v4273;

    // 0x18113d4aa: mov r12, r15
    r12 = v4273;

    // 0x18113d4ed: mov r14, r11
    r14 = v4176;

    // 0x18113d4f0: xor r14, rbx
    r14 = v4361;

    // 0x18113d4f7: mov rcx, r14
    rcx = v4372;

    // 0x18113d4fe: mov r15, r14
    r15 = v4372;

    // 0x18113d505: shr r15, cl
    r15 = v4387;

    // 0x18113d52f: imul rax, rcx
    rax = v3994;

    // 0x18113d540: mov r12, qword ptr [rbp - 0x30]
    r12 = v2818;

    // 0x18113d558: mov rdx, rdi
    rdx = v3990;

    // 0x18113d55b: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3066;

    // 0x18113d575: imul r10, r13
    r10 = v4482;

    // 0x18113d579: imul r8, rcx
    r8 = v4512;

    // 0x18113d583: mov rbx, rsi
    rbx = v4536;

    // 0x18113d586: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3942;

    // 0x18113d59d: mov r8, qword ptr [rbp - 0x28]
    r8 = v2892;

    // 0x18113d5bc: mov rbx, r8
    rbx = v4564;

    // 0x18113d5d8: or r9, rdx
    r9 = v4557;

    // 0x18113d5e2: mov rdx, r9
    rdx = v4650;

    // 0x18113d606: mov r10, rbx
    r10 = v4616;

    // 0x18113d609: add rdx, r9
    rdx = v4690;

    // 0x18113d61d: mov r8, r11
    r8 = v4492;

    // 0x18113d633: imul rdx, rcx
    rdx = v4752;

    // 0x18113d63d: mov rsi, rdx
    rsi = v4772;

    // 0x18113d64a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3081;

    // 0x18113d651: mov r8, r11
    r8 = v4784;

    // 0x18113d654: xor r8, rdi
    r8 = t4;

    // 0x18113d657: imul r8, rdi
    r8 = t5;

    // 0x18113d65b: mov rcx, r8
    rcx = v4795;

    // 0x18113d65e: shr rcx, 0x3c
    rcx = t6;

    // 0x18113d662: mov rdx, r8
    rdx = v4795;

    // 0x18113d665: shr rdx, 0x20
    rdx = t7;

    // 0x18113d669: shr rdx, cl
    rdx = t8;

    // 0x18113d66c: xor rdx, r8
    rdx = t9;

    // 0x18113d679: mov rbx, r11
    rbx = v4784;

    // 0x18113d67c: xor rbx, r9
    rbx = t10;

    // 0x18113d67f: imul rbx, r9
    rbx = t11;

    // 0x18113d683: mov rcx, rbx
    rcx = v4842;

    // 0x18113d686: shr rcx, 0x3c
    rcx = t12;

    // 0x18113d68a: mov r8, rbx
    r8 = v4842;

    // 0x18113d68d: shr r8, 0x20
    r8 = t13;

    // 0x18113d691: shr r8, cl
    r8 = t14;

    // 0x18113d694: imul rdx, rdi
    rdx = t15;

    // 0x18113d698: xor r8, rbx
    r8 = t16;

    // 0x18113d69b: imul r8, r9
    r8 = t17;

    // 0x18113d69f: xor r8, rdx
    r8 = t18;

    // 0x18113d6ac: mov rbx, r11
    rbx = v4784;

    // 0x18113d6af: xor rbx, r9
    rbx = t19;

    // 0x18113d6b2: imul rbx, r9
    rbx = t20;

    // 0x18113d6b6: mov rcx, rbx
    rcx = v4904;

    // 0x18113d6b9: shr rcx, 0x3c
    rcx = t21;

    // 0x18113d6bd: mov r14, rbx
    r14 = v4904;

    // 0x18113d6c0: shr r14, 0x20
    r14 = t22;

    // 0x18113d6c4: shr r14, cl
    r14 = t23;

    // 0x18113d6d1: add rdi, r8
    rdi = t24;

    // 0x18113d6d4: xor r14, rbx
    r14 = t25;

    // 0x18113d6d7: imul r14, r9
    r14 = t26;

    // 0x18113d6db: xor r14, rdx
    r14 = t27;

    // 0x18113d6e8: xor r8, r14
    r8 = t28;

    // 0x18113d6f5: mov rbx, r11
    rbx = v4784;

    // 0x18113d6f8: xor rbx, r9
    rbx = t29;

    // 0x18113d6fb: imul rbx, r9
    rbx = t30;

    // 0x18113d6ff: mov rcx, rbx
    rcx = v4981;

    // 0x18113d702: shr rcx, 0x3c
    rcx = t31;

    // 0x18113d706: mov r14, rbx
    r14 = v4981;

    // 0x18113d709: shr r14, 0x20
    r14 = t32;

    // 0x18113d70d: shr r14, cl
    r14 = t33;

    // 0x18113d710: xor r14, rbx
    r14 = t34;

    // 0x18113d713: imul r14, r9
    r14 = t35;

    // 0x18113d717: xor r14, rdx
    r14 = t36;

    // 0x18113d724: xor rcx, r14
    rcx = t37;

    // 0x18113d731: or rcx, r8
    rcx = t38;

    // 0x18113d734: sete bl
    rbx = t39;

    // 0x18113d741: mov r9, r11
    r9 = v4784;

    // 0x18113d744: xor r9, r8
    r9 = t40;

    // 0x18113d747: imul r9, r8
    r9 = t41;

    // 0x18113d74b: mov rcx, r9
    rcx = v5079;

    // 0x18113d74e: shr rcx, 0x3c
    rcx = t42;

    // 0x18113d752: mov r14, r9
    r14 = v5079;

    // 0x18113d755: shr r14, 0x20
    r14 = t43;

    // 0x18113d759: shr r14, cl
    r14 = t44;

    // 0x18113d75c: xor r14, r9
    r14 = t45;

    // 0x18113d75f: imul r14, r8
    r14 = t46;

    // 0x18113d763: xor r14, rdx
    r14 = t47;

    // 0x18113d778: sete cl
    rcx = t48;

    // 0x18113d77b: and ecx, ebx
    rcx = t49;

    // 0x18113d77d: imul rcx, rdi
    rcx = t50;

    // 0x18113d781: mov r15, rcx
    r15 = v5148;

    // 0x18113d7b9: mov r10, qword ptr [rbp - 0x40]
    r10 = v2805;

    // 0x18113d7bd: mov rdi, r10
    rdi = v5205;

    // 0x18113d7c0: xor rdi, r8
    rdi = t51;

    // 0x18113d7c3: imul rdi, r8
    rdi = t52;

    // 0x18113d7c7: mov rcx, rdi
    rcx = v5216;

    // 0x18113d7ca: shr rcx, 0x3c
    rcx = t53;

    // 0x18113d7ce: mov rbx, rdi
    rbx = v5216;

    // 0x18113d7d1: shr rbx, 0x20
    rbx = t54;

    // 0x18113d7d5: shr rbx, cl
    rbx = t55;

    // 0x18113d7d8: xor rbx, rdi
    rbx = t56;

    // 0x18113d7e5: mov r14, r10
    r14 = v5205;

    // 0x18113d7e8: xor r14, r9
    r14 = t57;

    // 0x18113d7eb: imul r14, r9
    r14 = t58;

    // 0x18113d7ef: mov rcx, r14
    rcx = v5263;

    // 0x18113d7f2: shr rcx, 0x3c
    rcx = t59;

    // 0x18113d7f6: mov rdi, r14
    rdi = v5263;

    // 0x18113d7f9: shr rdi, 0x20
    rdi = t60;

    // 0x18113d7fd: shr rdi, cl
    rdi = t61;

    // 0x18113d800: imul rbx, r8
    rbx = t62;

    // 0x18113d804: xor rdi, r14
    rdi = t63;

    // 0x18113d807: imul rdi, r9
    rdi = t64;

    // 0x18113d80b: mov rcx, r12
    rcx = v4463;

    // 0x18113d82a: mov r9, r15
    r9 = v5152;

    // 0x18113d831: sub r13, r15
    r13 = t65;

    // 0x18113d834: imul r13, rsi
    r13 = v5357;

    // 0x18113d838: xor rbx, rdi
    rbx = t66;

    // 0x18113d847: xor r8, rbx
    r8 = t67;

    // 0x18113d84a: setne cl
    rcx = t68;

    // 0x18113d85e: mov r14, r10
    r14 = v5205;

    // 0x18113d861: xor r14, rbx
    r14 = t69;

    // 0x18113d864: imul r14, rbx
    r14 = t70;

    // 0x18113d868: mov rcx, r14
    rcx = v5416;

    // 0x18113d86b: shr rcx, 0x3c
    rcx = t71;

    // 0x18113d86f: mov r15, r14
    r15 = v5416;

    // 0x18113d872: shr r15, 0x20
    r15 = t72;

    // 0x18113d876: shr r15, cl
    r15 = t73;

    // 0x18113d879: xor r15, r14
    r15 = t74;

    // 0x18113d87c: imul r15, rbx
    r15 = t75;

    // 0x18113d880: xor r15, rdi
    r15 = t76;

    // 0x18113d88f: xor rbx, r15
    rbx = t77;

    // 0x18113d892: setne cl
    rcx = t78;

    // 0x18113d8a6: mov r15, r10
    r15 = v5205;

    // 0x18113d8a9: xor r15, r14
    r15 = t79;

    // 0x18113d8ac: imul r15, r14
    r15 = t80;

    // 0x18113d8b0: mov rcx, r15
    rcx = v5503;

    // 0x18113d8b3: shr rcx, 0x3c
    rcx = t81;

    // 0x18113d8b7: mov r12, r15
    r12 = v5503;

    // 0x18113d8ba: shr r12, 0x20
    r12 = t82;

    // 0x18113d8be: shr r12, cl
    r12 = t83;

    // 0x18113d8c1: xor r12, r15
    r12 = t84;

    // 0x18113d8c4: imul r12, r14
    r12 = t85;

    // 0x18113d8c8: xor r12, rdi
    r12 = t86;

    // 0x18113d8d7: xor rcx, r12
    rcx = t87;

    // 0x18113d8da: setne sil
    rsi = t88;

    // 0x18113d8e5: or rbx, r8
    rbx = t89;

    // 0x18113d8ea: or rbx, rcx
    rbx = t90;

    // 0x18113d8f1: mov bl, byte ptr [rbp - 0x18]
    rbx = t91;

    // 0x18113d8f7: sete sil
    rsi = t92;

    // 0x18113d8fb: mov r8, rsi
    r8 = v5608;

    // 0x18113d908: mov rsi, r10
    rsi = v5205;

    // 0x18113d90b: xor rsi, rax
    rsi = t93;

    // 0x18113d90e: imul rsi, rax
    rsi = t94;

    // 0x18113d912: mov rcx, rsi
    rcx = v5623;

    // 0x18113d915: shr rcx, 0x3c
    rcx = t95;

    // 0x18113d919: mov r11, rsi
    r11 = v5623;

    // 0x18113d91c: shr r11, 0x20
    r11 = t96;

    // 0x18113d920: shr r11, cl
    r11 = t97;

    // 0x18113d923: and r8d, edx
    r8 = t98;

    // 0x18113d926: mov rbx, r8
    rbx = v5653;

    // 0x18113d930: xor r11, rsi
    r11 = t99;

    // 0x18113d933: imul r11, rax
    r11 = t100;

    // 0x18113d937: xor r11, rdi
    r11 = t101;

    // 0x18113d93e: lea rdx, [r9 + r13]
    rdx = t102;

    // 0x18113d942: mov rax, r11
    rax = v5684;

    // 0x18113d945: sub rax, rdx
    rax = t103;

    // 0x18113d952: mov r8, r10
    r8 = v5205;

    // 0x18113d955: xor r8, rdi
    r8 = t104;

    // 0x18113d958: imul r8, rdi
    r8 = t105;

    // 0x18113d95c: mov rcx, r8
    rcx = v5725;

    // 0x18113d95f: shr rcx, 0x3c
    rcx = t106;

    // 0x18113d963: mov rsi, r8
    rsi = v5725;

    // 0x18113d966: shr rsi, 0x20
    rsi = t107;

    // 0x18113d96a: shr rsi, cl
    rsi = t108;

    // 0x18113d977: add r11, rax
    r11 = t109;

    // 0x18113d97a: xor rsi, r8
    rsi = t110;

    // 0x18113d97d: imul rsi, rdi
    rsi = t111;

    // 0x18113d98b: mov r8, r10
    r8 = v5205;

    // 0x18113d98e: xor r8, rdi
    r8 = t112;

    // 0x18113d991: imul r8, rdi
    r8 = t113;

    // 0x18113d995: mov rcx, r8
    rcx = v5786;

    // 0x18113d998: shr rcx, 0x3c
    rcx = t114;

    // 0x18113d99c: mov rax, r8
    rax = v5786;

    // 0x18113d99f: shr rax, 0x20
    rax = t115;

    // 0x18113d9a3: shr rax, cl
    rax = t116;

    // 0x18113d9a6: xor rax, r8
    rax = t117;

    // 0x18113d9a9: imul rax, rdi
    rax = t118;

    // 0x18113d9ad: xor rsi, rax
    rsi = t119;

    // 0x18113d9ba: xor rcx, rsi
    rcx = t120;

    // 0x18113d9bd: mov r9, rcx
    r9 = v5835;

    // 0x18113d9d1: mov r8, r10
    r8 = v5205;

    // 0x18113d9d4: xor r8, rdi
    r8 = t121;

    // 0x18113d9d7: imul r8, rdi
    r8 = t122;

    // 0x18113d9db: mov rcx, r8
    rcx = v5866;

    // 0x18113d9de: shr rcx, 0x3c
    rcx = t123;

    // 0x18113d9e2: mov rsi, r8
    rsi = v5866;

    // 0x18113d9e5: shr rsi, 0x20
    rsi = t124;

    // 0x18113d9e9: shr rsi, cl
    rsi = t125;

    // 0x18113d9ec: xor rsi, r8
    rsi = t126;

    // 0x18113d9ef: imul rsi, rdi
    rsi = t127;

    // 0x18113d9f3: xor rsi, rax
    rsi = t128;

    // 0x18113da00: mov r8, r10
    r8 = v5205;

    // 0x18113da03: xor r8, rdi
    r8 = t129;

    // 0x18113da06: imul r8, rdi
    r8 = t130;

    // 0x18113da0a: mov rcx, r8
    rcx = v5924;

    // 0x18113da0d: shr rcx, 0x3c
    rcx = t131;

    // 0x18113da11: mov r14, r8
    r14 = v5924;

    // 0x18113da14: shr r14, 0x20
    r14 = t132;

    // 0x18113da18: shr r14, cl
    r14 = t133;

    // 0x18113da25: xor rcx, rsi
    rcx = t134;

    // 0x18113da28: mov rsi, rcx
    rsi = v5955;

    // 0x18113da32: xor r14, r8
    r14 = t135;

    // 0x18113da35: imul r14, rdi
    r14 = t136;

    // 0x18113da39: xor r14, rax
    r14 = t137;

    // 0x18113da46: xor r15, r14
    r15 = t138;

    // 0x18113da49: imul r11, rbx
    r11 = t139;

    // 0x18113da54: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2911;

    // 0x18113da5d: add rdx, r11
    rdx = t140;

    // 0x18113da6a: sub r11, rdx
    r11 = t141;

    // 0x18113da6d: neg rdx
    rdx = t142;

    // 0x18113da77: imul r11, rcx
    r11 = v6038;

    // 0x18113da7b: mov rcx, rsi
    rcx = v5962;

    // 0x18113da7e: or rcx, r9
    rcx = t143;

    // 0x18113da83: or rcx, r15
    rcx = t144;

    // 0x18113da86: sete sil
    rsi = t145;

    // 0x18113da8a: mov r9, rsi
    r9 = v6094;

    // 0x18113da97: mov r8, r10
    r8 = v5205;

    // 0x18113da9a: xor r8, rsi
    r8 = t146;

    // 0x18113da9d: imul r8, rsi
    r8 = t147;

    // 0x18113daa1: mov rcx, r8
    rcx = v6109;

    // 0x18113daa4: shr rcx, 0x3c
    rcx = t148;

    // 0x18113daa8: mov r12, r8
    r12 = v6109;

    // 0x18113daab: shr r12, 0x20
    r12 = t149;

    // 0x18113daaf: shr r12, cl
    r12 = t150;

    // 0x18113dab2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4582;

    // 0x18113dab6: mov r10, qword ptr [rbp - 0x58]
    r10 = v4601;

    // 0x18113daba: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4704;

    // 0x18113dac2: and r9d, edi
    r9 = t151;

    // 0x18113dac9: xor r12, r8
    r12 = t152;

    // 0x18113dacc: imul r12, rsi
    r12 = t153;

    // 0x18113dad0: xor r12, rax
    r12 = t154;

    // 0x18113dad3: mov rsi, rdx
    rsi = v6046;

    // 0x18113dad6: sub rsi, r11
    rsi = t155;

    // 0x18113dae3: add rdi, r12
    rdi = t156;

    // 0x18113dae6: add rdi, rsi
    rdi = t157;

    // 0x18113dae9: imul rdi, r9
    rdi = t158;

    // 0x18113daed: add r11, rdi
    r11 = t159;

    // 0x18113daf0: sub rdx, r11
    rdx = t160;

    // 0x18113dafd: add rbx, rdx
    rbx = t161;

    // 0x18113db0a: mov rax, qword ptr [rbp - 0xe0]
    rax = v3967;

    // 0x18113db11: mov rdx, rax
    rdx = v6252;

    // 0x18113db14: xor rdx, r14
    rdx = v6250;

    // 0x18113db1b: mov rcx, rdx
    rcx = v6263;

    // 0x18113db22: mov r10, rdx
    r10 = v6263;

    // 0x18113db39: mov rdx, rax
    rdx = v6252;

    // 0x18113db3c: mov r9, rax
    r9 = v6252;

    // 0x18113db3f: xor rdx, r8
    rdx = v6299;

    // 0x18113db46: mov rcx, rdx
    rcx = v6312;

    // 0x18113db4d: mov rax, rdx
    rax = v6312;

    // 0x18113db6f: mov r8, r9
    r8 = v6303;

    // 0x18113db72: xor r8, rdx
    r8 = v6363;

    // 0x18113db79: mov rcx, r8
    rcx = v6374;

    // 0x18113db80: mov r14, r8
    r14 = v6374;

    // 0x18113dbbb: mov r8, r9
    r8 = v6303;

    // 0x18113dbbe: xor r8, rdx
    r8 = v6446;

    // 0x18113dbc5: mov rcx, r8
    rcx = v6457;

    // 0x18113dbcc: mov r14, r8
    r14 = v6457;

    // 0x18113dbed: mov r9, qword ptr [rbp - 0x30]
    r9 = v2818;

    // 0x18113dbf4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2892;

    // 0x18113dc1c: mov r8, qword ptr [rbp - 0x88]
    r8 = v4176;

    // 0x18113dc23: xor r8, rax
    r8 = v6566;

    // 0x18113dc2a: mov rcx, r8
    rcx = v6577;

    // 0x18113dc31: mov rdx, r8
    rdx = v6577;

    // 0x18113dc51: sub rsi, rdi
    rsi = t162;

    // 0x18113dc54: add rsi, rdx
    rsi = t163;

    // 0x18113dc57: sub rsi, rbx
    rsi = v6646;

    // 0x18113dc64: add rax, rsi
    rax = t164;

    // 0x18113dc67: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5152;

    // 0x18113dc6b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x18113dc72: add rcx, rdx
    rcx = t165;

    // 0x18113dc79: add r13, rcx
    r13 = t166;

    // 0x18113dc7c: add r13, qword ptr [rbp - 0x110]
    r13 = t167;

    // 0x18113dc83: add r13, r11
    r13 = t168;

    // 0x18113dc86: add r13, rbx
    r13 = v6711;

    // 0x18113dc89: mov rsi, r14
    rsi = v6613;

    // 0x18113dc90: add r13, rax
    r13 = v6719;

    // 0x18113dc96: mov rbx, r9
    rbx = v6513;

    // 0x18113dcca: mov r10, qword ptr [rbp - 0x60]
    r10 = v6156;

    // 0x18113dcce: mov rdx, r10
    rdx = v6805;

    // 0x18113dcd1: or rdx, qword ptr [rbp - 0x10]
    rdx = v6807;

    // 0x18113dcdc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2956;

    // 0x18113dce3: or r9, r8
    r9 = v6827;

    // 0x18113dce6: or r9, rdx
    r9 = v6809;

    // 0x18113dcf0: mov rdx, r14
    rdx = v6613;

    // 0x18113dcfa: or rdx, r9
    rdx = v6836;

    // 0x18113dcfd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x18113dd01: sub rdi, rax
    rdi = v6874;

    // 0x18113dd04: imul rdi, rdx
    rdi = t169;

    // 0x18113dd08: add rdi, rax
    rdi = v6884;

    // 0x18113dd11: mov rax, qword ptr [rbp - 0x18]
    rax = v6054;

    // 0x18113dd17: or r15, qword ptr [rbp - 0x118]
    r15 = t170;

    // 0x18113dd1e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2926;

    // 0x18113dd25: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3120;

    // 0x18113dd2c: sub r9, rdx
    r9 = t171;

    // 0x18113dd2f: or r15, qword ptr [rbp - 0x120]
    r15 = t172;

    // 0x18113dd3a: mov r11, qword ptr [rbp - 0x68]
    r11 = v5037;

    // 0x18113dd53: lea r11, [rcx + r13 + 0x1c984]
    r11 = t173;

    // 0x18113dd5f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x18113dd6d: mov r11, rcx
    r11 = v6970;

    // 0x18113dd70: setne cl
    rcx = t174;

    // 0x18113dd73: mov rdi, r8
    rdi = v6827;

    // 0x18113dd76: or dil, cl
    rdi = t175;

    // 0x18113dd79: movzx ecx, dil
    rcx = t176;

    // 0x18113dd80: and ecx, eax
    rcx = t177;

    // 0x18113dd82: or ecx, esi
    rcx = t177;

    // 0x18113dd84: imul rcx, r9
    rcx = t178;

    // 0x18113dd88: add rcx, rdx
    rcx = t179;

    // 0x18113ddb3: imul r9, qword ptr [rbp - 0x98]
    r9 = v7070;

    // 0x18113ddc8: mov rax, qword ptr [rbp - 0x108]
    rax = v2993;

    // 0x18113ddd2: mov rcx, rax
    rcx = v7087;

    // 0x18113ddd8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x18113ddf0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5324;

    // 0x18113ddf4: imul r8, rbx
    r8 = v7111;

    // 0x18113ddfb: mov r15, r8
    r15 = v7121;

    // 0x18113de12: add r8, qword ptr [rbp - 0x70]
    r8 = t180;

    // 0x18113de16: add rsi, r12
    rsi = t181;

    // 0x18113de19: mov r12, qword ptr [rbp - 0x128]
    r12 = v5653;

    // 0x18113de20: imul r8, r12
    r8 = t182;

    // 0x18113de24: sub rsi, r8
    rsi = t183;

    // 0x18113de27: mov r13, r8
    r13 = v7174;

    // 0x18113de3b: add r8, rsi
    r8 = t184;

    // 0x18113de3e: imul r8, r10
    r8 = t185;

    // 0x18113de4c: sub rcx, r13
    rcx = t186;

    // 0x18113de4f: sub rcx, r8
    rcx = t187;

    // 0x18113de5c: add r8, rcx
    r8 = t188;

    // 0x18113de5f: mov rcx, r8
    rcx = v7250;

    // 0x18113de65: sub rax, qword ptr [rbp - 0x38]
    rax = t189;

    // 0x18113de73: add rdx, rax
    rdx = t190;

    // 0x18113de76: mov r15, r12
    r15 = v7172;

    // 0x18113de79: mov r8, r12
    r8 = v7172;

    // 0x18113de7c: mov rax, qword ptr [rbp - 0x100]
    rax = v3107;

    // 0x18113de9c: mov r15, r11
    r15 = v7309;

    // 0x18113de9f: sub r15, rax
    r15 = v7313;

    // 0x18113dea2: add rdi, r15
    rdi = v7062;

    // 0x18113dea5: mov r13, qword ptr [rbp - 0x18]
    r13 = v6054;

    // 0x18113dea9: imul rdi, r13
    rdi = v7323;

    // 0x18113deb4: imul r11, r10
    r11 = t191;

    // 0x18113debb: sub r15, r11
    r15 = t192;

    // 0x18113debe: add r9, r15
    r9 = t193;

    // 0x18113dec1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6526;

    // 0x18113def0: imul rax, rbx
    rax = v7433;

    // 0x18113df01: imul rcx, r12
    rcx = t194;

    // 0x18113df09: sub rax, rcx
    rax = t195;

    // 0x18113df16: add rcx, rax
    rcx = t196;

    // 0x18113df19: imul rcx, r13
    rcx = v7480;

    // 0x18113df21: sub rax, rcx
    rax = t197;

    // 0x18113df2e: add rcx, rax
    rcx = t198;

    // 0x18113df31: imul rcx, r10
    rcx = t199;

    // 0x18113df39: sub rax, rcx
    rax = t200;

    // 0x18113df4a: add r12, rax
    r12 = t201;

    // 0x18113df51: mov rcx, rdi
    rcx = v7384;

    // 0x18113df54: or rcx, r13
    rcx = v7331;

    // 0x18113df57: or rcx, r10
    rcx = t202;

    // 0x18113df5a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3027;

    // 0x18113df61: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3014;

    // 0x18113df68: sub rdi, rsi
    rdi = t203;

    // 0x18113df6b: mov rax, r8
    rax = v7288;

    // 0x18113df6e: or rcx, r8
    rcx = t204;

    // 0x18113df71: or rax, rbx
    rax = t205;

    // 0x18113df74: imul rax, rdi
    rax = t206;

    // 0x18113df78: lea rdx, [rax + rsi]
    rdx = t207;

    // 0x18113df7c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3967;

    // 0x18113df83: sub r8, rdx
    r8 = t208;

    // 0x18113df86: imul r8, r13
    r8 = v7621;

    // 0x18113df8a: add rax, r8
    rax = t209;

    // 0x18113df8d: sub rdi, rax
    rdi = t210;

    // 0x18113df90: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6942;

    // 0x18113df97: sub rbx, rdx
    rbx = t211;

    // 0x18113df9a: lea rax, [rdx + r8]
    rax = t212;

    // 0x18113df9e: sub rbx, r8
    rbx = t213;

    // 0x18113dfa1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6809;

    // 0x18113dfa8: imul rdi, r8
    rdi = t214;

    // 0x18113dfac: add rax, rdi
    rax = t215;

    // 0x18113dfaf: sub rbx, rdi
    rbx = t216;

    // 0x18113dfb2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6613;

    // 0x18113dfbd: add rbx, rax
    rbx = v7675;

    // 0x18113dfc0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2673;

    // 0x18113dfdc: mov rdx, rsi
    rdx = v7585;

    // 0x18113dfdf: add rdx, rax
    rdx = t217;

    // 0x18113dfe2: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6836;

    // 0x18113dfe9: imul rdx, rbx
    rdx = t218;

    // 0x18113dfed: add rax, qword ptr [rbp - 0xd0]
    rax = v7720;

    // 0x18113dff4: sub rax, rdx
    rax = t219;

    // 0x18113dff7: add rdx, qword ptr [rbp - 0x168]
    rdx = t220;

    // 0x18113e002: add rdx, rax
    rdx = v7760;

    // 0x18113e00c: mov rax, qword ptr [rbp - 0x140]
    rax = v5392;

    // 0x18113e013: or rax, qword ptr [rbp - 0x138]
    rax = t221;

    // 0x18113e01a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5566;

    // 0x18113e021: or rdx, rax
    rdx = t222;

    // 0x18113e024: or rdx, qword ptr [rbp - 0x148]
    rdx = v7802;

    // 0x18113e02b: or rdx, r13
    rdx = t223;

    // 0x18113e02e: or rdx, r8
    rdx = t224;

    // 0x18113e031: or rdx, rdi
    rdx = v7823;

    // 0x18113e034: mov r13, rdi
    r13 = v7691;

    // 0x18113e041: imul rax, rdx
    rax = t225;

    // 0x18113e04f: add rdx, rax
    rdx = t226;

    // 0x18113e093: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3053;

    // 0x18113e09a: imul rax, rsi
    rax = t227;

    // 0x18113e09e: add rax, rdx
    rax = t228;

    // 0x18113e0a1: mov r9, qword ptr [rbp - 0x20]
    r9 = v5324;

    // 0x18113e0a5: imul rax, r9
    rax = v7907;

    // 0x18113e0a9: add rsi, rdx
    rsi = t229;

    // 0x18113e0ac: sub rsi, rax
    rsi = t230;

    // 0x18113e0af: or rcx, r13
    rcx = v7599;

    // 0x18113e0b2: imul rsi, rcx
    rsi = t231;

    // 0x18113e0b6: add rax, rdi
    rax = t232;

    // 0x18113e0b9: add rax, rsi
    rax = t233;

    // 0x18113e0c3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3068;

    // 0x18113e0ca: mov r8, qword ptr [rbp - 0x188]
    r8 = v3094;

    // 0x18113e0d1: sub rsi, r8
    rsi = t234;

    // 0x18113e0d4: imul rsi, rbx
    rsi = t235;

    // 0x18113e0d8: mov rax, qword ptr [rbp - 0xf8]
    rax = v3066;

    // 0x18113e0e9: add r8, rsi
    r8 = t236;

    // 0x18113e0ec: sub rax, rsi
    rax = t237;

    // 0x18113e0f9: add rax, rsi
    rax = t238;

    // 0x18113e100: add rax, r8
    rax = v8009;

    // 0x18113e10a: add rdx, qword ptr [rbp - 0xe8]
    rdx = t239;

    // 0x18113e111: or rcx, r9
    rcx = t240;

    // 0x18113e114: imul rcx, rdx
    rcx = t241;

    // 0x18113e118: add rcx, rdi
    rcx = t242;

    // 0x18113e134: add r15, qword ptr [rbp - 0xd0]
    r15 = v7368;

    // 0x18113e13b: add rax, qword ptr [rbp - 0x100]
    rax = v3107;

    // 0x18113e142: add rax, qword ptr [rbp - 0x78]
    rax = v7333;

    // 0x18113e146: add rax, r11
    rax = t243;

    // 0x18113e149: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7386;

    // 0x18113e14d: sub r15, rcx
    r15 = v8102;

    // 0x18113e150: add rax, rcx
    rax = v8126;

    // 0x18113e157: add rax, r15
    rax = v8144;

    // 0x18113e161: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2993;

    // 0x18113e172: add r14, qword ptr [rbp - 0xb8]
    r14 = t244;

    // 0x18113e179: add r14, qword ptr [rbp - 0xb0]
    r14 = t245;

    // 0x18113e18a: add rax, r14
    rax = t246;

    // 0x18113e18d: add rax, qword ptr [rbp - 0x98]
    rax = v8211;

    // 0x18113e19b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6676;

    // 0x18113e19f: add rdi, rdx
    rdi = t247;

    // 0x18113e1ac: add rax, rdi
    rax = t248;

    // 0x18113e1af: add rax, qword ptr [rbp - 0x38]
    rax = v8250;

    // 0x18113e1ed: imul rax, r9
    rax = v8311;

    // 0x18113e1f1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7536;

    // 0x18113e1f5: sub rdi, r12
    rdi = v8317;

    // 0x18113e202: add rcx, rdi
    rcx = t249;

    // 0x18113e20c: add rax, qword ptr [rbp - 0x80]
    rax = t250;

    // 0x18113e210: add rax, qword ptr [rbp - 0x50]
    rax = t251;

    // 0x18113e214: add rax, qword ptr [rbp - 0x68]
    rax = t252;

    // 0x18113e218: add rax, r12
    rax = v8365;

    // 0x18113e21b: add rax, rcx
    rax = v8373;

    // 0x18113e228: add rcx, rax
    rcx = t253;

    // 0x18113e22b: add rcx, qword ptr [rbp - 0x40]
    rcx = t254;

    // 0x18113e22f: mov r12, r10
    r12 = v7705;

    // 0x18113e239: pop rbp
    rbp = v2057;

    // 0x18040514a: mov rsp, r12
    rsp = v8407;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6888;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7032;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7697;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7772;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7855;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7956;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8039;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8077;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8156;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8441;

    // 0x180019c53: mov rbp, rdx
    rbp = v8451;

    // 0x180019c56: mov rsi, rcx
    rsi = v8449;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6142;

    // 0x180019c6b: mov rdi, r9
    rdi = v8463;

    // 0x180019c6e: imul rdi, rdx
    rdi = t255;

    // 0x180019c72: mov r8, rdi
    r8 = v8629;

    // 0x180019c75: shr r8, 0x20
    r8 = t256;

    // 0x180019c79: mov rcx, rdi
    rcx = v8629;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t257;

    // 0x180019c80: shr r8, cl
    r8 = t258;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8668;

    // 0x180019c97: sub rcx, r12
    rcx = v8670;

    // 0x180019ca3: xor rdi, r8
    rdi = t259;

    // 0x180019ca6: imul rdi, rdx
    rdi = t260;

    // 0x180019caa: xor rdi, r9
    rdi = t261;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8666;

    // 0x180019cb8: sub rcx, r13
    rcx = v8720;

    // 0x180019cc4: sub rax, r13
    rax = v8668;

    // 0x180019cd1: imul rcx, rdi
    rcx = t262;

    // 0x180019cdf: xor r15, rcx
    r15 = t263;

    // 0x180019ce7: mov rbp, rax
    rbp = v8743;

    // 0x180019cea: mov ecx, r15d
    rcx = t264;

    // 0x180019cfa: imul rcx, rdi
    rcx = t265;

    // 0x180019d08: xor rdx, rcx
    rdx = t266;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8797;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8804;

    // 0x180019d11: add rbp, rax
    rbp = v8743;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8741;

    // 0x180019d23: cmova rbp, rdx
    rbp = t267;

    // 0x180019d31: imul rax, rdi
    rax = t268;

    // 0x180019d44: xor rcx, r9
    rcx = t269;

    // 0x180019d47: xor rcx, rax
    rcx = t270;

    // 0x180019d54: imul rax, rdi
    rax = t271;

    // 0x180019d5f: sub r8, rax
    r8 = t272;

    // 0x180019d62: mov rdx, rbp
    rdx = v8850;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee7f = t280;
    *(uint8_t*)0x7fff001fee7e = t281;
    *(uint8_t*)0x7fff001fee7d = t282;
    *(uint8_t*)0x7fff001fee7c = t283;
    *(uint8_t*)0x7fff001fee7b = t284;
    *(uint8_t*)0x7fff001fee7a = t285;
    *(uint8_t*)0x7fff001fee79 = t286;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001feebf = t294;
    *(uint8_t*)0x7fff001feebe = t295;
    *(uint8_t*)0x7fff001feebd = t296;
    *(uint8_t*)0x7fff001feebc = t297;
    *(uint8_t*)0x7fff001feebb = t298;
    *(uint8_t*)0x7fff001feeba = t299;
    *(uint8_t*)0x7fff001feeb9 = t300;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t301;
    *(uint8_t*)0x7fff001feec6 = t302;
    *(uint8_t*)0x7fff001feec5 = t303;
    *(uint8_t*)0x7fff001feec4 = t304;
    *(uint8_t*)0x7fff001feec3 = t305;
    *(uint8_t*)0x7fff001feec2 = t306;
    *(uint8_t*)0x7fff001feec1 = t307;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t308;
    *(uint8_t*)0x7fff001feee6 = t309;
    *(uint8_t*)0x7fff001feee5 = t310;
    *(uint8_t*)0x7fff001feee4 = t311;
    *(uint8_t*)0x7fff001feee3 = t312;
    *(uint8_t*)0x7fff001feee2 = t313;
    *(uint8_t*)0x7fff001feee1 = t314;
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
    *(uint8_t*)0x7fff001feeff = t315;
    *(uint8_t*)0x7fff001feefe = t316;
    *(uint8_t*)0x7fff001feefd = t317;
    *(uint8_t*)0x7fff001feefc = t318;
    *(uint8_t*)0x7fff001feefb = t319;
    *(uint8_t*)0x7fff001feefa = t320;
    *(uint8_t*)0x7fff001feef9 = t321;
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
    *(uint8_t*)0x7fff001fef0f = t322;
    *(uint8_t*)0x7fff001fef0e = t323;
    *(uint8_t*)0x7fff001fef0d = t324;
    *(uint8_t*)0x7fff001fef0c = t325;
    *(uint8_t*)0x7fff001fef0b = t326;
    *(uint8_t*)0x7fff001fef0a = t327;
    *(uint8_t*)0x7fff001fef09 = t328;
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
    *(uint8_t*)0x7fff001fef37 = t329;
    *(uint8_t*)0x7fff001fef36 = t330;
    *(uint8_t*)0x7fff001fef35 = t331;
    *(uint8_t*)0x7fff001fef34 = t332;
    *(uint8_t*)0x7fff001fef33 = t333;
    *(uint8_t*)0x7fff001fef32 = t334;
    *(uint8_t*)0x7fff001fef31 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef7f = t343;
    *(uint8_t*)0x7fff001fef7e = t344;
    *(uint8_t*)0x7fff001fef7d = t345;
    *(uint8_t*)0x7fff001fef7c = t346;
    *(uint8_t*)0x7fff001fef7b = t347;
    *(uint8_t*)0x7fff001fef7a = t348;
    *(uint8_t*)0x7fff001fef79 = t349;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t350;
    *(uint8_t*)0x7fff001fefbe = t351;
    *(uint8_t*)0x7fff001fefbd = t352;
    *(uint8_t*)0x7fff001fefbc = t353;
    *(uint8_t*)0x7fff001fefbb = t354;
    *(uint8_t*)0x7fff001fefba = t355;
    *(uint8_t*)0x7fff001fefb9 = t356;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040b774: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180038b7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180038b8d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18113cfcd: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18113cfdc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x63;
    *(uint8_t*)0x7fff001fed5e = 0x32;
    *(uint8_t*)0x7fff001fed5d = 0x1f;
    *(uint8_t*)0x7fff001fed5c = 0xed;
    *(uint8_t*)0x7fff001fed5b = 0xfd;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0x50;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18113cfe8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x18113d02a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf06305ffbdf87b4b;

    // 0x18113d040: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf06305ffbdf87b4c;

    // 0x18113d056: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2fa45ba70d50320a;

    // 0x18113d060: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x18113d069: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t364;
    *(uint8_t*)0x7fff001fed76 = t365;
    *(uint8_t*)0x7fff001fed75 = t366;
    *(uint8_t*)0x7fff001fed74 = t367;
    *(uint8_t*)0x7fff001fed73 = t368;
    *(uint8_t*)0x7fff001fed72 = t369;
    *(uint8_t*)0x7fff001fed71 = t370;
    *(uint64_t*)0x7fff001fed70 = v2926;

    // 0x18113d07c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2fa45ba70d503209;

    // 0x18113d083: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2956;

    // 0x18113d090: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x18113d09d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2993;

    // 0x18113d0ac: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t371;
    *(uint8_t*)0x7fff001fecd6 = t372;
    *(uint8_t*)0x7fff001fecd5 = t373;
    *(uint8_t*)0x7fff001fecd4 = t374;
    *(uint8_t*)0x7fff001fecd3 = t375;
    *(uint8_t*)0x7fff001fecd2 = t376;
    *(uint8_t*)0x7fff001fecd1 = t377;
    *(uint64_t*)0x7fff001fecd0 = v3014;

    // 0x18113d0bb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t378;
    *(uint8_t*)0x7fff001fecde = t379;
    *(uint8_t*)0x7fff001fecdd = t380;
    *(uint8_t*)0x7fff001fecdc = t381;
    *(uint8_t*)0x7fff001fecdb = t382;
    *(uint8_t*)0x7fff001fecda = t383;
    *(uint8_t*)0x7fff001fecd9 = t384;
    *(uint64_t*)0x7fff001fecd8 = v3027;

    // 0x18113d0ca: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3040;

    // 0x18113d0d9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t385;
    *(uint8_t*)0x7fff001fecb6 = t386;
    *(uint8_t*)0x7fff001fecb5 = t387;
    *(uint8_t*)0x7fff001fecb4 = t388;
    *(uint8_t*)0x7fff001fecb3 = t389;
    *(uint8_t*)0x7fff001fecb2 = t390;
    *(uint8_t*)0x7fff001fecb1 = t391;
    *(uint64_t*)0x7fff001fecb0 = v3053;

    // 0x18113d0f0: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t392;
    *(uint8_t*)0x7fff001feca6 = t393;
    *(uint8_t*)0x7fff001feca5 = t394;
    *(uint8_t*)0x7fff001feca4 = t395;
    *(uint8_t*)0x7fff001feca3 = t396;
    *(uint8_t*)0x7fff001feca2 = t397;
    *(uint8_t*)0x7fff001feca1 = t398;
    *(uint64_t*)0x7fff001feca0 = v3068;

    // 0x18113d0ff: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t399;
    *(uint8_t*)0x7fff001fed4e = t400;
    *(uint8_t*)0x7fff001fed4d = t401;
    *(uint8_t*)0x7fff001fed4c = t402;
    *(uint8_t*)0x7fff001fed4b = t403;
    *(uint8_t*)0x7fff001fed4a = t404;
    *(uint8_t*)0x7fff001fed49 = t405;
    *(uint64_t*)0x7fff001fed48 = v3081;

    // 0x18113d10e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3094;

    // 0x18113d11d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3107;

    // 0x18113d12c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t406;
    *(uint8_t*)0x7fff001fed7e = t407;
    *(uint8_t*)0x7fff001fed7d = t408;
    *(uint8_t*)0x7fff001fed7c = t409;
    *(uint8_t*)0x7fff001fed7b = t410;
    *(uint8_t*)0x7fff001fed7a = t411;
    *(uint8_t*)0x7fff001fed79 = t412;
    *(uint64_t*)0x7fff001fed78 = v3120;

    // 0x18113d14d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3066;

    // 0x18113d157: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xda;
    *(uint8_t*)0x7fff001fece6 = 0xcd;
    *(uint8_t*)0x7fff001fece5 = 0xb2;
    *(uint8_t*)0x7fff001fece4 = 0xc1;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x7;
    *(uint8_t*)0x7fff001fece1 = 0x57;
    *(uint64_t*)0x7fff001fece0 = v3157;

    // 0x18113d16b: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v3178;

    // 0x18113d17c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3209;

    // 0x18113d18a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xeb;
    *(uint8_t*)0x7fff001fee06 = 0x54;
    *(uint8_t*)0x7fff001fee05 = 0x5d;
    *(uint8_t*)0x7fff001fee04 = 0xd5;
    *(uint8_t*)0x7fff001fee03 = 0xb1;
    *(uint8_t*)0x7fff001fee02 = 0x68;
    *(uint8_t*)0x7fff001fee01 = 0x89;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x18113d191: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x2f;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0x1;
    *(uint8_t*)0x7fff001fecc4 = 0x5a;
    *(uint8_t*)0x7fff001fecc3 = 0xac;
    *(uint8_t*)0x7fff001fecc2 = 0xd1;
    *(uint8_t*)0x7fff001fecc1 = 0xc9;
    *(uint64_t*)0x7fff001fecc0 = v3241;

    // 0x18113d1d8: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x18113d1dd: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x14;

    // 0x18113d1e6: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18113d211: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18113d2f6: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x18113d324: mov byte ptr [r8 + rdi], bl
    *(uint8_t*)0x7fff001ff058 = 0x0;

    // 0x18113d3a0: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3942;

    // 0x18113d3b2: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3967;

    // 0x18113d3f9: cmp r14, rcx
    *(bytes<0>*)<sym> = v4056;

    // 0x18113d402: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18113d481: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113d495: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4176;

    // 0x18113d4be: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4221;

    // 0x18113d4cf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113d4e0: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x18113d51c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113d527: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x18113d5b0: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4582;

    // 0x18113d5b8: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4601;

    // 0x18113d5cc: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113d5db: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4650;

    // 0x18113d60c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4704;

    // 0x18113d72b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5037;

    // 0x18113d770: cmp r14, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x18113d77b: and ecx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x18113d790: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x707b1409300383bb;

    // 0x18113d796: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5171;

    // 0x18113d7a9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x707b1409300383bc;

    // 0x18113d814: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xe4;

    // 0x18113d81c: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5324;

    // 0x18113d82d: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t415;
    *(uint8_t*)0x7fff001fedfe = t416;
    *(uint8_t*)0x7fff001fedfd = t417;
    *(uint8_t*)0x7fff001fedfc = t418;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v5152;

    // 0x18113d84d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5392;

    // 0x18113d895: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5479;

    // 0x18113d8de: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5566;

    // 0x18113d8f4: mov byte ptr [rax + rcx], bl
    *(uint8_t*)0x7fff001fede8 = 0x4e;

    // 0x18113d923: and r8d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x18113d929: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t423;
    *(uint8_t*)0x7fff001fed0e = t424;
    *(uint8_t*)0x7fff001fed0d = t425;
    *(uint8_t*)0x7fff001fed0c = t426;
    *(uint8_t*)0x7fff001fed0b = t427;
    *(uint8_t*)0x7fff001fed0a = t428;
    *(uint8_t*)0x7fff001fed09 = t429;
    *(uint64_t*)0x7fff001fed08 = v5653;

    // 0x18113d93a: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t430;
    *(uint8_t*)0x7fff001fedc6 = t431;
    *(uint8_t*)0x7fff001fedc5 = t432;
    *(uint8_t*)0x7fff001fedc4 = t433;
    *(uint8_t*)0x7fff001fedc3 = t434;
    *(uint8_t*)0x7fff001fedc2 = t435;
    *(uint8_t*)0x7fff001fedc1 = t436;
    *(uint64_t*)0x7fff001fedc0 = v5684;

    // 0x18113d9c0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t437;
    *(uint8_t*)0x7fff001fed16 = t438;
    *(uint8_t*)0x7fff001fed15 = t439;
    *(uint8_t*)0x7fff001fed14 = t440;
    *(uint8_t*)0x7fff001fed13 = t441;
    *(uint8_t*)0x7fff001fed12 = t442;
    *(uint8_t*)0x7fff001fed11 = t443;
    *(uint64_t*)0x7fff001fed10 = v5835;

    // 0x18113da2b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t444;
    *(uint8_t*)0x7fff001fed1e = t445;
    *(uint8_t*)0x7fff001fed1d = t446;
    *(uint8_t*)0x7fff001fed1c = t447;
    *(uint8_t*)0x7fff001fed1b = t448;
    *(uint8_t*)0x7fff001fed1a = t449;
    *(uint8_t*)0x7fff001fed19 = t450;
    *(uint64_t*)0x7fff001fed18 = v5955;

    // 0x18113da4d: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t455;
    *(uint8_t*)0x7fff001fed22 = t456;
    *(uint8_t*)0x7fff001fed21 = t457;
    *(uint64_t*)0x7fff001fed20 = v6002;

    // 0x18113da73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6054;

    // 0x18113dabe: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6142;

    // 0x18113dac2: and r9d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x18113dac5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v6156;

    // 0x18113dbfd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6526;

    // 0x18113dc75: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v6676;

    // 0x18113dcd5: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t473;
    *(uint8_t*)0x7fff001fed96 = t474;
    *(uint8_t*)0x7fff001fed95 = t475;
    *(uint8_t*)0x7fff001fed94 = t476;
    *(uint8_t*)0x7fff001fed93 = t463;
    *(uint8_t*)0x7fff001fed92 = t464;
    *(uint8_t*)0x7fff001fed91 = t465;
    *(uint64_t*)0x7fff001fed90 = v6809;

    // 0x18113dce9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t477;
    *(uint8_t*)0x7fff001fed8e = t478;
    *(uint8_t*)0x7fff001fed8d = t479;
    *(uint8_t*)0x7fff001fed8c = t480;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v6836;

    // 0x18113dcf3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6613;

    // 0x18113dd42: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6942;

    // 0x18113dd5b: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t481;
    *(uint8_t*)0x7fff001fedf6 = t482;
    *(uint8_t*)0x7fff001fedf5 = t483;
    *(uint8_t*)0x7fff001fedf4 = t484;
    *(uint8_t*)0x7fff001fedf3 = t485;
    *(uint8_t*)0x7fff001fedf2 = t486;
    *(uint8_t*)0x7fff001fedf1 = t487;
    *(uint64_t*)0x7fff001fedf0 = v6957;

    // 0x18113dd66: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x18113dd69: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v6888;

    // 0x18113dd79: movzx ecx, dil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x18113dd80: and ecx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x18113dd8b: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
    *(uint64_t*)0x7fff001fee78 = v7032;

    // 0x18113ddfe: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdc;
    *(uint8_t*)0x7fff001fed76 = 0x80;
    *(uint8_t*)0x7fff001fed75 = 0xb;
    *(uint8_t*)0x7fff001fed74 = 0x89;
    *(uint8_t*)0x7fff001fed73 = 0x99;
    *(uint8_t*)0x7fff001fed72 = 0x3;
    *(uint8_t*)0x7fff001fed71 = 0x70;
    *(uint64_t*)0x7fff001fed70 = v7121;

    // 0x18113de2a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v7174;

    // 0x18113de42: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t512;
    *(uint8_t*)0x7fff001fed86 = t513;
    *(uint8_t*)0x7fff001fed85 = t514;
    *(uint8_t*)0x7fff001fed84 = t515;
    *(uint8_t*)0x7fff001fed83 = t516;
    *(uint8_t*)0x7fff001fed82 = t517;
    *(uint8_t*)0x7fff001fed81 = t518;
    *(uint64_t*)0x7fff001fed80 = v7209;

    // 0x18113de87: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7292;

    // 0x18113dead: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7333;

    // 0x18113dec9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7386;

    // 0x18113ded1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7401;

    // 0x18113dedc: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7416;

    // 0x18113df05: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t519;
    *(uint8_t*)0x7fff001fedb6 = t520;
    *(uint8_t*)0x7fff001fedb5 = t521;
    *(uint8_t*)0x7fff001fedb4 = t522;
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint64_t*)0x7fff001fedb0 = v7455;

    // 0x18113df1d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t526;
    *(uint8_t*)0x7fff001fede6 = t527;
    *(uint8_t*)0x7fff001fede5 = t528;
    *(uint8_t*)0x7fff001fede4 = t529;
    *(uint8_t*)0x7fff001fede3 = t530;
    *(uint8_t*)0x7fff001fede2 = t531;
    *(uint8_t*)0x7fff001fede1 = t532;
    *(uint64_t*)0x7fff001fede0 = v7488;

    // 0x18113df35: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v7521;

    // 0x18113df3c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t540;
    *(uint8_t*)0x7fff001fedde = t541;
    *(uint8_t*)0x7fff001feddd = t542;
    *(uint8_t*)0x7fff001feddc = t543;
    *(uint8_t*)0x7fff001feddb = t544;
    *(uint8_t*)0x7fff001fedda = t545;
    *(uint8_t*)0x7fff001fedd9 = t546;
    *(uint64_t*)0x7fff001fedd8 = v7536;

    // 0x18113dfc7: mov qword ptr [r10 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t547;
    *(uint8_t*)0x7fff001feebe = t548;
    *(uint8_t*)0x7fff001feebd = t549;
    *(uint8_t*)0x7fff001feebc = t550;
    *(uint8_t*)0x7fff001feebb = t551;
    *(uint8_t*)0x7fff001feeba = t552;
    *(uint8_t*)0x7fff001feeb9 = t553;
    *(uint64_t*)0x7fff001feeb8 = v7697;

    // 0x18113e005: mov qword ptr [r10 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t554;
    *(uint8_t*)0x7fff001feec6 = t555;
    *(uint8_t*)0x7fff001feec5 = t556;
    *(uint8_t*)0x7fff001feec4 = t557;
    *(uint8_t*)0x7fff001feec3 = t558;
    *(uint8_t*)0x7fff001feec2 = t559;
    *(uint8_t*)0x7fff001feec1 = t560;
    *(uint64_t*)0x7fff001feec0 = v7772;

    // 0x18113e05a: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7855;

    // 0x18113e0bc: mov qword ptr [r10 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t561;
    *(uint8_t*)0x7fff001feefe = t562;
    *(uint8_t*)0x7fff001feefd = t563;
    *(uint8_t*)0x7fff001feefc = t564;
    *(uint8_t*)0x7fff001feefb = t565;
    *(uint8_t*)0x7fff001feefa = t566;
    *(uint8_t*)0x7fff001feef9 = t567;
    *(uint64_t*)0x7fff001feef8 = v7956;

    // 0x18113e103: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v8039;

    // 0x18113e11b: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
    *(uint64_t*)0x7fff001fef30 = v8077;

    // 0x18113e15a: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v8156;

    // 0x18113e194: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t589;
    *(uint8_t*)0x7fff001fefde = t590;
    *(uint8_t*)0x7fff001fefdd = t591;
    *(uint8_t*)0x7fff001fefdc = t592;
    *(uint8_t*)0x7fff001fefdb = t593;
    *(uint8_t*)0x7fff001fefda = t594;
    *(uint8_t*)0x7fff001fefd9 = t595;
    *(uint64_t*)0x7fff001fefd8 = v8219;

    // 0x18113e1b3: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t596;
    *(uint8_t*)0x7fff001fefe6 = t597;
    *(uint8_t*)0x7fff001fefe5 = t598;
    *(uint8_t*)0x7fff001fefe4 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v8258;

    // 0x18113e1c4: mov qword ptr [r10 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8277;

    // 0x18113e1dc: mov qword ptr [r10 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8292;

    // 0x18040514d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x180405152;

    // 0x18040515a: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x18040515f;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v8457;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefec = t613;
    *(uint8_t*)0x7fff001fefeb = t614;
    *(uint8_t*)0x7fff001fefea = t615;
    *(uint8_t*)0x7fff001fefe9 = t616;
    *(uint64_t*)0x7fff001fefe8 = v8461;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t617;
    *(uint8_t*)0x7fff001fefe6 = t618;
    *(uint8_t*)0x7fff001fefe5 = t619;
    *(uint8_t*)0x7fff001fefe4 = t620;
    *(uint8_t*)0x7fff001fefe3 = t621;
    *(uint8_t*)0x7fff001fefe2 = t622;
    *(uint8_t*)0x7fff001fefe1 = t623;
    *(uint64_t*)0x7fff001fefe0 = v8481;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8471;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t624;
    *(uint8_t*)0x7fff001fefd6 = t625;
    *(uint8_t*)0x7fff001fefd5 = t626;
    *(uint8_t*)0x7fff001fefd4 = t627;
    *(uint8_t*)0x7fff001fefd3 = t628;
    *(uint8_t*)0x7fff001fefd2 = t629;
    *(uint8_t*)0x7fff001fefd1 = t630;
    *(uint64_t*)0x7fff001fefd0 = v8477;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t631;
    *(uint8_t*)0x7fff001fefce = t632;
    *(uint8_t*)0x7fff001fefcd = t633;
    *(uint8_t*)0x7fff001fefcc = t634;
    *(uint8_t*)0x7fff001fefcb = t635;
    *(uint8_t*)0x7fff001fefca = t636;
    *(uint8_t*)0x7fff001fefc9 = t637;
    *(uint64_t*)0x7fff001fefc8 = v8435;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t638;
    *(uint8_t*)0x7fff001fefc6 = t639;
    *(uint8_t*)0x7fff001fefc5 = t640;
    *(uint8_t*)0x7fff001fefc4 = t641;
    *(uint8_t*)0x7fff001fefc3 = t642;
    *(uint8_t*)0x7fff001fefc2 = t643;
    *(uint8_t*)0x7fff001fefc1 = t644;
    *(uint64_t*)0x7fff001fefc0 = v8491;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t645;
    *(uint8_t*)0x7fff001fefbe = t646;
    *(uint8_t*)0x7fff001fefbd = t647;
    *(uint8_t*)0x7fff001fefbc = t648;
    *(uint8_t*)0x7fff001fefbb = t649;
    *(uint8_t*)0x7fff001fefba = t650;
    *(uint8_t*)0x7fff001fefb9 = t651;
    *(uint64_t*)0x7fff001fefb8 = v8469;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8623;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8623;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t652;
    *(uint8_t*)0x7fff001fefb6 = t653;
    *(uint8_t*)0x7fff001fefb5 = t654;
    *(uint8_t*)0x7fff001fefb4 = t655;
    *(uint8_t*)0x7fff001fefb3 = t656;
    *(uint8_t*)0x7fff001fefb2 = t657;
    *(uint8_t*)0x7fff001fefb1 = t658;
    *(uint64_t*)0x7fff001fefb0 = v8617;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8722;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t659;
    *(uint8_t*)0x7fff001fef86 = t660;
    *(uint8_t*)0x7fff001fef85 = t661;
    *(uint8_t*)0x7fff001fef84 = t662;
    *(uint8_t*)0x7fff001fef83 = t663;
    *(uint8_t*)0x7fff001fef82 = t664;
    *(uint8_t*)0x7fff001fef81 = t665;
    *(uint64_t*)0x7fff001fef80 = v8619;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8741;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t668;
    *(uint8_t*)0x7fff001fefa6 = t669;
    *(uint8_t*)0x7fff001fefa5 = t670;
    *(uint8_t*)0x7fff001fefa4 = t671;
    *(uint8_t*)0x7fff001fefa3 = t672;
    *(uint8_t*)0x7fff001fefa2 = t673;
    *(uint8_t*)0x7fff001fefa1 = t674;
    *(uint64_t*)0x7fff001fefa0 = v8463;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xd6b9c92c7100d10b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t675;
    *(uint8_t*)0xd96fc5286a6735d0 = t675;

    // 0xd6b9c92c7100d10d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t676;
    *(uint8_t*)0xd96fc5286a6735d0 = t676;

    // 0xd6b9c92c7100d10f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t677;
    *(uint8_t*)0xd96fc5286a6735d0 = t677;

    // 0xd6b9c92c7100d111: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t678;
    *(uint8_t*)0xd96fc5286a6735d0 = t678;

    // 0xd6b9c92c7100d113: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t679;
    *(uint8_t*)0xd96fc5286a6735d0 = t679;

    // 0xd6b9c92c7100d115: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t680;
    *(uint8_t*)0xd96fc5286a6735d0 = t680;

    // 0xd6b9c92c7100d117: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t681;
    *(uint8_t*)0xd96fc5286a6735d0 = t681;

    // 0xd6b9c92c7100d119: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t682;
    *(uint8_t*)0xd96fc5286a6735d0 = t682;

    // 0xd6b9c92c7100d11b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t683;
    *(uint8_t*)0xd96fc5286a6735d0 = t683;

    // 0xd6b9c92c7100d11d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t684;
    *(uint8_t*)0xd96fc5286a6735d0 = t684;

    // 0xd6b9c92c7100d11f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t685;
    *(uint8_t*)0xd96fc5286a6735d0 = t685;

    // 0xd6b9c92c7100d121: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t686;
    *(uint8_t*)0xd96fc5286a6735d0 = t686;

    // 0xd6b9c92c7100d123: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t687;
    *(uint8_t*)0xd96fc5286a6735d0 = t687;

    // 0xd6b9c92c7100d125: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t688;
    *(uint8_t*)0xd96fc5286a6735d0 = t688;

    // 0xd6b9c92c7100d127: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t689;
    *(uint8_t*)0xd96fc5286a6735d0 = t689;

    // 0xd6b9c92c7100d129: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t690;
    *(uint8_t*)0xd96fc5286a6735d0 = t690;

    // 0xd6b9c92c7100d12b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t691;
    *(uint8_t*)0xd96fc5286a6735d0 = t691;

    // 0xd6b9c92c7100d12d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t692;
    *(uint8_t*)0xd96fc5286a6735d0 = t692;

    // 0xd6b9c92c7100d12f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t693;
    *(uint8_t*)0xd96fc5286a6735d0 = t693;

    // 0xd6b9c92c7100d131: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t694;
    *(uint8_t*)0xd96fc5286a6735d0 = t694;

    // 0xd6b9c92c7100d133: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t695;
    *(uint8_t*)0xd96fc5286a6735d0 = t695;

    // 0xd6b9c92c7100d135: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t696;
    *(uint8_t*)0xd96fc5286a6735d0 = t696;

    // 0xd6b9c92c7100d137: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t697;
    *(uint8_t*)0xd96fc5286a6735d0 = t697;

    // 0xd6b9c92c7100d139: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t698;
    *(uint8_t*)0xd96fc5286a6735d0 = t698;

    // 0xd6b9c92c7100d13b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t699;
    *(uint8_t*)0xd96fc5286a6735d0 = t699;

    // 0xd6b9c92c7100d13d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t700;
    *(uint8_t*)0xd96fc5286a6735d0 = t700;

    // 0xd6b9c92c7100d13f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t701;
    *(uint8_t*)0xd96fc5286a6735d0 = t701;

    // 0xd6b9c92c7100d141: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t702;
    *(uint8_t*)0xd96fc5286a6735d0 = t702;

    // 0xd6b9c92c7100d143: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t703;
    *(uint8_t*)0xd96fc5286a6735d0 = t703;

    // 0xd6b9c92c7100d145: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t704;
    *(uint8_t*)0xd96fc5286a6735d0 = t704;

    // 0xd6b9c92c7100d147: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t705;
    *(uint8_t*)0xd96fc5286a6735d0 = t705;

    // 0xd6b9c92c7100d149: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t706;
    *(uint8_t*)0xd96fc5286a6735d0 = t706;

    // 0xd6b9c92c7100d14b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t707;
    *(uint8_t*)0xd96fc5286a6735d0 = t707;

    // 0xd6b9c92c7100d14d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t708;
    *(uint8_t*)0xd96fc5286a6735d0 = t708;

    // 0xd6b9c92c7100d14f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t709;
    *(uint8_t*)0xd96fc5286a6735d0 = t709;

    // 0xd6b9c92c7100d151: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t710;
    *(uint8_t*)0xd96fc5286a6735d0 = t710;

    // 0xd6b9c92c7100d153: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t711;
    *(uint8_t*)0xd96fc5286a6735d0 = t711;

    // 0xd6b9c92c7100d155: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t712;
    *(uint8_t*)0xd96fc5286a6735d0 = t712;

    // 0xd6b9c92c7100d157: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t713;
    *(uint8_t*)0xd96fc5286a6735d0 = t713;

    // 0xd6b9c92c7100d159: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t714;
    *(uint8_t*)0xd96fc5286a6735d0 = t714;

    // 0xd6b9c92c7100d15b: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t715;
    *(uint8_t*)0xd96fc5286a6735d0 = t715;

    // 0xd6b9c92c7100d15d: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t716;
    *(uint8_t*)0xd96fc5286a6735d0 = t716;

    // 0xd6b9c92c7100d15f: add byte ptr [rax], al
    *(uint8_t*)0xd96fc5286a6735d0 = t717;
    *(uint8_t*)0xd96fc5286a6735d0 = t717;
```
