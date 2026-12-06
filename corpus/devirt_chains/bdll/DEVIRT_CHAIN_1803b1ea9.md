# Devirtualized pseudocode — chain bdll_1803b1ea9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1ea9` |
| seed | `0x6e7ed30b6317e841` |
| insns_emulated | `2914` |
| expected_insns | `2853` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c8165` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2545 |
| raw mem_writes | 2774 |
| stmts after lifting | 5319 |
| constant-only writes before fold | 3613 |
| constant-only writes after fold  | 3613 |
| byte-stores coalesced | 268 |
| stmts killed by DCE | 2055 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff360
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3744 & v3731)
    t2 = (0x20 + v3017)
    t3 = (v3753 & v3731)
    t4 = (v3017 >> 0x25)
    t5 = zext<?>(v3788)
    t6 = (v3789 << 0x25)
    t7 = (v3797 + v3755)
    t8 = (v3804 + v3814)
    t9 = (v3822 - v3638)
   t10 = (v3830 + v3838)
   t11 = (v4544 & v4546)
   t12 = zext<?>(v4565)
   t13 = (v4584 + v4548)
   t14 = (v4592 + v4600)
   t15 = (v4610 << 0x25)
   t16 = (v4602 + v4612)
   t17 = (v5207 ^ v5203)
   t18 = (v5209 * v5203)
   t19 = (v5220 >> 0x3c)
   t20 = (v5229 >> 0x20)
   t21 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t22 = (v5238 ^ v5216)
   t23 = (v5256 * v5203)
   t24 = (v5269 ^ v5267)
   t25 = (v5271 * v5267)
   t26 = (v5282 >> 0x3c)
   t27 = (v5291 >> 0x20)
   t28 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t29 = (v5300 ^ v5278)
   t30 = (v5307 * v5267)
   t31 = (v5314 ^ v5263)
   t32 = concat(extract<63:8>(v5216), ((v5380 == 1) ? 0x1 : 0x0))
   t33 = (v5390 ^ v5388)
   t34 = (v5392 * v5388)
   t35 = (v5403 >> 0x3c)
   t36 = (v5412 >> 0x20)
   t37 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t38 = (v5421 ^ v5399)
   t39 = (v5428 * v5388)
   t40 = (v5435 ^ v5263)
   t41 = concat(0x0, ((v5454 == 1) ? 0x1 : 0x0))
   t42 = (v5464 ^ v5462)
   t43 = (v5468 * v5462)
   t44 = (v5479 >> 0x3c)
   t45 = (v5488 >> 0x20)
   t46 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
   t47 = (v5497 ^ v5475)
   t48 = (v5504 * v5462)
   t49 = (v5511 ^ v5263)
   t50 = concat(0x3154d14aba346e, ((v5530 == 1) ? 0x1 : 0x0))
   t51 = (v5540 ^ v5538)
   t52 = (v5542 * v5538)
   t53 = (v5553 >> 0x3c)
   t54 = (v5562 >> 0x20)
   t55 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t56 = (v5571 ^ v5549)
   t57 = (v5578 * v5538)
   t58 = (v5585 ^ v5263)
   t59 = (v5623 * v2991)
   t60 = (v5631 ^ v5629)
   t61 = (v5633 * v5629)
   t62 = (v5644 >> 0x3c)
   t63 = (v5653 >> 0x20)
   t64 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
   t65 = (v5669 + v5615)
   t66 = (v5662 ^ v5640)
   t67 = (v5679 * v5629)
   t68 = (v5692 ^ v5690)
   t69 = (v5694 * v5690)
   t70 = (v5705 >> 0x3c)
   t71 = (v5714 >> 0x20)
   t72 = (v5716 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
   t73 = (v5723 ^ v5701)
   t74 = (v5730 * v5690)
   t75 = concat(0x0, (((v5454 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((v5454 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)) & ((v5530 == 1) ? 0x1 : 0x0)))
   t77 = zext<?>(v5756)
   t78 = (v5737 ^ v5686)
   t79 = (v5788 ^ v5781)
   t80 = concat(0x3154d14aba346e, ((v5795 == 0) ? 0x1 : 0x0))
   t81 = (v5816 ^ v5814)
   t82 = (v5818 * v5814)
   t83 = (v5829 >> 0x3c)
   t84 = (v5838 >> 0x20)
   t85 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t86 = (v5847 ^ v5825)
   t87 = (v5854 * v5814)
   t88 = (v5861 ^ v5686)
   t89 = (v5872 ^ v5865)
   t90 = concat(extract<63:8>(v5825), ((v5879 == 0) ? 0x1 : 0x0))
   t91 = (v5625 ^ v5898)
   t92 = (v5900 * v5898)
   t93 = (v5911 >> 0x3c)
   t94 = (v5920 >> 0x20)
   t95 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
   t96 = (v5929 ^ v5907)
   t97 = (v5936 * v5898)
   t98 = (v5943 ^ v5686)
   t99 = concat(extract<63:8>(v5825), (((v5879 == 0) ? 0x1 : 0x0) | ((v5795 == 0) ? 0x1 : 0x0)))
  t100 = concat(0x0, ((v5976 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v5216), ((v5976 == 0) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v5825), ((((v5879 == 0) ? 0x1 : 0x0) | ((v5795 == 0) ? 0x1 : 0x0)) | ((v5976 == 0) ? 0x1 : 0x0)))
  t103 = zext<?>(v6117)
  t104 = concat(extract<63:8>(v5865), 0x1)
  t105 = (v6488 ^ v6484)
  t106 = (v6490 * v6484)
  t107 = (v6501 >> 0x3c)
  t108 = (v6510 >> 0x20)
  t109 = (v6512 >> (zext<64>(extract<7:0>(v6503)) & 0x3f))
  t110 = (v6519 ^ v6497)
  t111 = (v6536 * v6484)
  t112 = (v6547 ^ v6549)
  t113 = (v6551 * v6549)
  t114 = (v6562 >> 0x3c)
  t115 = (v6571 >> 0x20)
  t116 = (v6573 >> (zext<64>(extract<7:0>(v6564)) & 0x3f))
  t117 = (v6580 ^ v6558)
  t118 = (v6587 * v6549)
  t119 = (v6594 ^ v6543)
  t120 = (v6695 ^ v6693)
  t121 = (v6697 * v6693)
  t122 = (v6708 >> 0x3c)
  t123 = (v6717 >> 0x20)
  t124 = (v6719 >> (zext<64>(extract<7:0>(v6710)) & 0x3f))
  t125 = (v6726 ^ v6704)
  t126 = (v6733 * v6693)
  t127 = (v6740 ^ v6543)
  t128 = (v6767 ^ v6765)
  t129 = (v6769 * v6765)
  t130 = (v6780 >> 0x3c)
  t131 = (v6789 >> 0x20)
  t132 = (v6791 >> (zext<64>(extract<7:0>(v6782)) & 0x3f))
  t133 = (v6798 ^ v6776)
  t134 = (v6805 * v6765)
  t135 = (v6812 ^ v6543)
  t136 = concat(extract<63:8>(v6816), ((v6831 == 1) ? 0x1 : 0x0))
  t137 = (v6837 ^ v6835)
  t138 = (v6839 * v6835)
  t139 = (v6850 >> 0x3c)
  t140 = (v6859 >> 0x20)
  t141 = (v6861 >> (zext<64>(extract<7:0>(v6852)) & 0x3f))
  t142 = (v6868 ^ v6846)
  t143 = (v6892 * v6835)
  t144 = (v6899 ^ v6543)
  t145 = (v6942 + v6934)
  t146 = concat(0x0, ((v6759 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6970)
  t148 = concat(extract<63:8>(v6846), ((v6687 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v6971), (((v6759 == 1) ? 0x1 : 0x0) & ((v6687 == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v6971), ((((v6759 == 1) ? 0x1 : 0x0) & ((v6687 == 1) ? 0x1 : 0x0)) & ((v6831 == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v6990)
  t152 = (v7122 * v7124)
  t153 = (v7126 - v7130)
  t154 = (v7154 * v7146)
  t155 = (v7160 * v7146)
  t156 = (v7156 - v7124)
  t157 = (v7162 - v7124)
  t158 = concat(extract<63:8>(v6816), (((v6831 == 1) ? 0x1 : 0x0) & ((v6759 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v6816), ((((v6831 == 1) ? 0x1 : 0x0) & ((v6759 == 1) ? 0x1 : 0x0)) & ((v6687 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v7295)
  t161 = concat(0x0, ((v5530 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((v5530 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, ((((v5530 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)) & ((v5454 == 1) ? 0x1 : 0x0)))
  t164 = zext<?>(v7354)
  t165 = concat(0x0, ((v5879 == 0) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v5879 == 0) ? 0x1 : 0x0) | ((v5976 == 0) ? 0x1 : 0x0)))
  t167 = concat(0x0, ((((v5879 == 0) ? 0x1 : 0x0) | ((v5976 == 0) ? 0x1 : 0x0)) | ((v5795 == 0) ? 0x1 : 0x0)))
  t168 = (v7574 | v5790)
  t169 = concat(0x0, ((v7581 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7587)
  t171 = (v7599 | v7588)
  t172 = (v7620 * v7613)
  t173 = (v7626 + v7622)
  t174 = (v7628 * v2991)
  t175 = zext<?>(v7685)
  t176 = zext<?>(v7820)
  t177 = (v7830 * v7677)
  t178 = (v8262 + v5589)
  t179 = (v8302 + v8294)
  t180 = zext<?>(v9104)
  t181 = zext<?>(v9165)
  t182 = zext<?>(v9226)
  t183 = zext<?>(v9257)
  t184 = zext<?>(v9378)
  t185 = (v13476 ^ v13472)
  t186 = (v13478 * v13472)
  t187 = (v13489 >> 0x3c)
  t188 = (v13498 >> 0x20)
  t189 = (v13500 >> (zext<64>(extract<7:0>(v13491)) & 0x3f))
  t190 = (v13507 ^ v13485)
  t191 = (v13528 * v13472)
  t192 = (v13541 ^ v13539)
  t193 = (v13545 * v13539)
  t194 = (v13556 >> 0x3c)
  t195 = (v13565 >> 0x20)
  t196 = (v13567 >> (zext<64>(extract<7:0>(v13558)) & 0x3f))
  t197 = (v13574 ^ v13552)
  t198 = (v13581 * v13539)
  t199 = (v13588 ^ v13535)
  t200 = (v13601 ^ v13599)
  t201 = (v13603 * v13599)
  t202 = (v13614 >> 0x3c)
  t203 = (v13623 >> 0x20)
  t204 = (v13625 >> (zext<64>(extract<7:0>(v13616)) & 0x3f))
  t205 = (v13639 + v13592)
  t206 = (v13632 ^ v13610)
  t207 = (v13649 * v13599)
  t208 = (v13656 ^ v13535)
  t209 = (v13669 ^ v13667)
  t210 = (v13671 * v13667)
  t211 = (v13682 >> 0x3c)
  t212 = (v13691 >> 0x20)
  t213 = (v13693 >> (zext<64>(extract<7:0>(v13684)) & 0x3f))
  t214 = (v13707 ^ v13660)
  t215 = (v13700 ^ v13678)
  t216 = (v13716 * v13667)
  t217 = (v13723 ^ v13535)
  t218 = (v13734 ^ v13727)
  t219 = (v13736 | v13709)
  t220 = concat(0x0, ((v13787 == 1) ? 0x1 : 0x0))
  t221 = (v13793 ^ v13791)
  t222 = (v13795 * v13791)
  t223 = (v13806 >> 0x3c)
  t224 = (v13815 >> 0x20)
  t225 = (v13817 >> (zext<64>(extract<7:0>(v13808)) & 0x3f))
  t226 = (v13824 ^ v13802)
  t227 = (v13831 * v13791)
  t228 = (v13838 ^ v13535)
  t229 = concat(0x0, ((v13857 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v13863)
  t231 = (v13641 * v13871)
  t232 = (v14171 - v14145)
  t233 = (v14181 + v14145)
  t234 = (v14267 - v14274)
  t235 = (v14290 + v14282)
  t236 = (v14332 - v14304)
  t237 = -(v14370)
  t238 = (v15036 - v15038)
  t239 = (v15088 + v15040)
  t240 = (v15345 + v15353)
  t241 = (v15394 - v15038)
  t242 = (v15439 + v15431)
  t243 = (v15449 + v9605)
  t244 = (v16049 - v16033)
  t245 = (v16104 + v16033)
  t246 = -(v16129)
  t247 = (v16139 + v16129)
  t248 = -(v16143)
  t249 = (0x524c0 + (v17215 + v17217))
  t250 = (v17565 * v17567)
  t251 = (v17573 + v17569)
  t252 = (v17569 - v17583)
  t253 = (v17587 + v17595)
  t254 = (v17603 + v17215)
  t255 = (v17743 * v17567)
  t256 = (v17595 + v17749)
  t257 = (v17769 + v17215)
  t258 = (v17745 + v9773)
  t259 = (v17789 + v17583)
  t260 = (v17837 + v17829)
  t261 = (v17839 + v17219)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2247)
  t319 = extract<55:48>(v2247)
  t320 = extract<47:40>(v2247)
  t321 = extract<39:32>(v2247)
  t322 = extract<31:24>(v2247)
  t323 = extract<23:16>(v2247)
  t324 = extract<15:8>(v2247)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2805)
  t347 = extract<55:48>(v2805)
  t348 = extract<47:40>(v2805)
  t349 = extract<39:32>(v2805)
  t350 = extract<31:24>(v2805)
  t351 = extract<23:16>(v2805)
  t352 = extract<15:8>(v2805)
  t353 = extract<63:56>(v2818)
  t354 = extract<55:48>(v2818)
  t355 = extract<47:40>(v2818)
  t356 = extract<39:32>(v2818)
  t357 = extract<31:24>(v2818)
  t358 = extract<23:16>(v2818)
  t359 = extract<15:8>(v2818)
  t360 = extract<63:56>(v2991)
  t361 = extract<55:48>(v2991)
  t362 = extract<47:40>(v2991)
  t363 = extract<39:32>(v2991)
  t364 = extract<31:24>(v2991)
  t365 = extract<23:16>(v2991)
  t366 = extract<15:8>(v2991)
  t367 = extract<63:56>(v3004)
  t368 = extract<55:48>(v3004)
  t369 = extract<47:40>(v3004)
  t370 = extract<39:32>(v3004)
  t371 = extract<31:24>(v3004)
  t372 = extract<23:16>(v3004)
  t373 = extract<15:8>(v3004)
  t374 = extract<63:56>(v3019)
  t375 = extract<55:48>(v3019)
  t376 = extract<47:40>(v3019)
  t377 = extract<39:32>(v3019)
  t378 = extract<31:24>(v3019)
  t379 = extract<23:16>(v3019)
  t380 = extract<15:8>(v3019)
  t381 = extract<63:56>(v3045)
  t382 = extract<55:48>(v3045)
  t383 = extract<47:40>(v3045)
  t384 = extract<39:32>(v3045)
  t385 = extract<31:24>(v3045)
  t386 = extract<23:16>(v3045)
  t387 = extract<15:8>(v3045)
  t388 = extract<63:56>(v3058)
  t389 = extract<55:48>(v3058)
  t390 = extract<47:40>(v3058)
  t391 = extract<39:32>(v3058)
  t392 = extract<31:24>(v3058)
  t393 = extract<23:16>(v3058)
  t394 = extract<15:8>(v3058)
  t395 = extract<63:56>(v3110)
  t396 = extract<55:48>(v3110)
  t397 = extract<47:40>(v3110)
  t398 = extract<39:32>(v3110)
  t399 = extract<31:24>(v3110)
  t400 = extract<23:16>(v3110)
  t401 = extract<15:8>(v3110)
  t402 = extract<63:56>(v3017)
  t403 = extract<55:48>(v3017)
  t404 = extract<47:40>(v3017)
  t405 = extract<39:32>(v3017)
  t406 = extract<31:24>(v3017)
  t407 = extract<23:16>(v3017)
  t408 = extract<15:8>(v3017)
  t409 = extract<63:56>(v3762)
  t410 = extract<55:48>(v3762)
  t411 = extract<47:40>(v3762)
  t412 = extract<39:32>(v3762)
  t413 = extract<31:24>(v3762)
  t414 = extract<23:16>(v3762)
  t415 = extract<15:8>(v3762)
  t416 = (v3755 - v3746)
  t417 = (extract<31:0>(v3762) + zext<?>(v3782))
  t418 = (extract<31:0>(v4563) + zext<?>(v4557))
  t419 = (v5365 - v5372)
  t420 = (v5439 - v5446)
  t421 = ((v5454 == 1) ? 0x1 : 0x0)
  t422 = (v5515 - v5522)
  t423 = ((v5530 == 1) ? 0x1 : 0x0)
  t424 = extract<63:56>(v5589)
  t425 = extract<55:48>(v5589)
  t426 = extract<47:40>(v5589)
  t427 = extract<39:32>(v5589)
  t428 = extract<31:24>(v5589)
  t429 = extract<23:16>(v5589)
  t430 = extract<15:8>(v5589)
  t431 = ((((v5454 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)) & ((v5530 == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v5755)
  t433 = extract<63:56>(v5790)
  t434 = extract<55:48>(v5790)
  t435 = extract<47:40>(v5790)
  t436 = extract<39:32>(v5790)
  t437 = extract<31:24>(v5790)
  t438 = extract<23:16>(v5790)
  t439 = extract<15:8>(v5790)
  t440 = ((v5795 == 0) ? 0x1 : 0x0)
  t441 = extract<63:56>(v5874)
  t442 = extract<55:48>(v5874)
  t443 = extract<47:40>(v5874)
  t444 = extract<39:32>(v5874)
  t445 = extract<31:24>(v5874)
  t446 = extract<23:16>(v5874)
  t447 = extract<15:8>(v5874)
  t448 = ((v5879 == 0) ? 0x1 : 0x0)
  t449 = (v5947 - v5961)
  t450 = ((v5976 == 0) ? 0x1 : 0x0)
  t451 = ((((v5879 == 0) ? 0x1 : 0x0) | ((v5795 == 0) ? 0x1 : 0x0)) | ((v5976 == 0) ? 0x1 : 0x0))
  t452 = zext<?>(v6116)
  t453 = (v6672 - v6679)
  t454 = ((v6687 == 1) ? 0x1 : 0x0)
  t455 = (v6744 - v6751)
  t456 = ((v6759 == 1) ? 0x1 : 0x0)
  t457 = (v6816 - v6823)
  t458 = extract<31:0>(v6968)
  t459 = ((((v6759 == 1) ? 0x1 : 0x0) & ((v6687 == 1) ? 0x1 : 0x0)) & ((v6831 == 1) ? 0x1 : 0x0))
  t460 = zext<?>(v6989)
  t461 = ((((v6831 == 1) ? 0x1 : 0x0) & ((v6759 == 1) ? 0x1 : 0x0)) & ((v6687 == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v7294)
  t463 = ((((v5530 == 1) ? 0x1 : 0x0) & ((v5380 == 1) ? 0x1 : 0x0)) & ((v5454 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v7353)
  t465 = (extract<31:0>(v7585) & extract<31:0>(v7583))
  t466 = (v7587 | 0x1)
  t467 = extract<63:56>(v7237)
  t468 = extract<55:48>(v7237)
  t469 = extract<47:40>(v7237)
  t470 = extract<39:32>(v7237)
  t471 = extract<31:24>(v7237)
  t472 = extract<23:16>(v7237)
  t473 = extract<15:8>(v7237)
  t474 = extract<63:56>(v7636)
  t475 = extract<55:48>(v7636)
  t476 = extract<47:40>(v7636)
  t477 = extract<39:32>(v7636)
  t478 = extract<31:24>(v7636)
  t479 = extract<23:16>(v7636)
  t480 = extract<15:8>(v7636)
  t481 = (0x1 & v7685)
  t482 = extract<63:56>(v7841)
  t483 = extract<55:48>(v7841)
  t484 = extract<47:40>(v7841)
  t485 = extract<39:32>(v7841)
  t486 = extract<31:24>(v7841)
  t487 = extract<23:16>(v7841)
  t488 = extract<15:8>(v7841)
  t489 = concat(v7850, v7851, v7852, v7853, v7854, v7855, v7856, v7857, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t490 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t491 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v7788, v7789, v7790, v7791, v7792, v7793, v7794, v7795)
  t492 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v7777, v7778, v7779, v7780, v7781, v7782, v7783, v7784)
  t493 = concat(v7729, v7730, v7731, v7732, v7733, v7734, v7735, v7736, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t494 = extract<63:56>(v8684)
  t495 = extract<55:48>(v8684)
  t496 = extract<47:40>(v8684)
  t497 = extract<39:32>(v8684)
  t498 = extract<31:24>(v8684)
  t499 = extract<23:16>(v8684)
  t500 = extract<15:8>(v8684)
  t501 = extract<63:56>(v9838)
  t502 = extract<55:48>(v9838)
  t503 = extract<47:40>(v9838)
  t504 = extract<39:32>(v9838)
  t505 = extract<31:24>(v9838)
  t506 = extract<23:16>(v9838)
  t507 = extract<15:8>(v9838)
  t508 = extract<63:56>(v9851)
  t509 = extract<55:48>(v9851)
  t510 = extract<47:40>(v9851)
  t511 = extract<39:32>(v9851)
  t512 = extract<31:24>(v9851)
  t513 = extract<23:16>(v9851)
  t514 = extract<15:8>(v9851)
  t515 = extract<63:56>(v9864)
  t516 = extract<55:48>(v9864)
  t517 = extract<47:40>(v9864)
  t518 = extract<39:32>(v9864)
  t519 = extract<31:24>(v9864)
  t520 = extract<23:16>(v9864)
  t521 = extract<15:8>(v9864)
  t522 = (v13842 - v13849)
  t523 = (extract<31:0>(v13861) & extract<31:0>(v13789))
  t524 = extract<63:56>(v13864)
  t525 = extract<55:48>(v13864)
  t526 = extract<47:40>(v13864)
  t527 = extract<39:32>(v13864)
  t528 = extract<31:24>(v13863)
  t529 = extract<23:16>(v13863)
  t530 = extract<15:8>(v13863)
  t531 = extract<63:56>(v14304)
  t532 = extract<55:48>(v14304)
  t533 = extract<47:40>(v14304)
  t534 = extract<39:32>(v14304)
  t535 = extract<31:24>(v14304)
  t536 = extract<23:16>(v14304)
  t537 = extract<15:8>(v14304)
  t538 = extract<63:56>(v14370)
  t539 = extract<55:48>(v14370)
  t540 = extract<47:40>(v14370)
  t541 = extract<39:32>(v14370)
  t542 = extract<31:24>(v14370)
  t543 = extract<23:16>(v14370)
  t544 = extract<15:8>(v14370)
  t545 = extract<63:56>(v14389)
  t546 = extract<55:48>(v14389)
  t547 = extract<47:40>(v14389)
  t548 = extract<39:32>(v14389)
  t549 = extract<31:24>(v14389)
  t550 = extract<23:16>(v14389)
  t551 = extract<15:8>(v14389)
  t552 = extract<63:56>(v15498)
  t553 = extract<55:48>(v15498)
  t554 = extract<47:40>(v15498)
  t555 = extract<39:32>(v15498)
  t556 = extract<31:24>(v15498)
  t557 = extract<23:16>(v15498)
  t558 = extract<15:8>(v15498)
  t559 = extract<63:56>(v16108)
  t560 = extract<55:48>(v16108)
  t561 = extract<47:40>(v16108)
  t562 = extract<39:32>(v16108)
  t563 = extract<31:24>(v16108)
  t564 = extract<23:16>(v16108)
  t565 = extract<15:8>(v16108)
  t566 = extract<63:56>(v16228)
  t567 = extract<55:48>(v16228)
  t568 = extract<47:40>(v16228)
  t569 = extract<39:32>(v16228)
  t570 = extract<31:24>(v16228)
  t571 = extract<23:16>(v16228)
  t572 = extract<15:8>(v16228)
  t573 = extract<63:56>(v16411)
  t574 = extract<55:48>(v16411)
  t575 = extract<47:40>(v16411)
  t576 = extract<39:32>(v16411)
  t577 = extract<31:24>(v16411)
  t578 = extract<23:16>(v16411)
  t579 = extract<15:8>(v16411)
  t580 = extract<63:56>(v17219)
  t581 = extract<55:48>(v17219)
  t582 = extract<47:40>(v17219)
  t583 = extract<39:32>(v17219)
  t584 = extract<31:24>(v17219)
  t585 = extract<23:16>(v17219)
  t586 = extract<15:8>(v17219)
  t587 = extract<63:56>(v17297)
  t588 = extract<55:48>(v17297)
  t589 = extract<47:40>(v17297)
  t590 = extract<39:32>(v17297)
  t591 = extract<31:24>(v17297)
  t592 = extract<23:16>(v17297)
  t593 = extract<15:8>(v17297)
  t594 = extract<63:56>(v17310)
  t595 = extract<55:48>(v17310)
  t596 = extract<47:40>(v17310)
  t597 = extract<39:32>(v17310)
  t598 = extract<31:24>(v17310)
  t599 = extract<23:16>(v17310)
  t600 = extract<15:8>(v17310)
  t601 = extract<63:56>(v17323)
  t602 = extract<55:48>(v17323)
  t603 = extract<47:40>(v17323)
  t604 = extract<39:32>(v17323)
  t605 = extract<31:24>(v17323)
  t606 = extract<23:16>(v17323)
  t607 = extract<15:8>(v17323)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ca5013: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181721014: mov rbp, rsp
    rbp = v2770;

    // 0x18172101e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181721029: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181721032: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18172103e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18172104a: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181721052: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181721084: mov rcx, r10
    rcx = v2878;

    // 0x1817210a7: mov r15, rdi
    r15 = v2874;

    // 0x1817210b1: add rax, rdx
    rax = v2936;

    // 0x1817210d8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1817210e4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1817210f3: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x1817210fb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x181721119: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181721128: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181721155: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181721161: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18172119b: mov rcx, r10
    rcx = v2878;

    // 0x1817211b5: add rax, rdx
    rax = v3173;

    // 0x1817211d4: mov rcx, r10
    rcx = v2878;

    // 0x1817211ee: add rax, rdx
    rax = v3226;

    // 0x18172120d: mov rcx, r10
    rcx = v2878;

    // 0x181721227: add rax, rdx
    rax = v3279;

    // 0x18172124c: mov rcx, r10
    rcx = v2878;

    // 0x181721266: add rax, rdx
    rax = v3343;

    // 0x18172128b: mov rcx, r10
    rcx = v2878;

    // 0x1817212a5: add rax, rdx
    rax = v3407;

    // 0x1817212ca: mov rcx, r10
    rcx = v2878;

    // 0x1817212e4: add rax, rdx
    rax = v3471;

    // 0x181721309: mov rcx, r10
    rcx = v2878;

    // 0x181721323: add rax, rdx
    rax = v3535;

    // 0x181721348: mov rax, r10
    rax = v2878;

    // 0x181721362: add rcx, rdx
    rcx = v3599;

    // 0x181721365: mov r11, rbx
    r11 = v2844;

    // 0x18172137c: mov rdi, r10
    rdi = v2878;

    // 0x18172138f: mov r9, rdi
    r9 = v3657;

    // 0x1817213d7: mov rdx, r14
    rdx = v3017;

    // 0x1817213da: and rdx, rsi
    rdx = t1;

    // 0x1817213dd: lea r15, [r14 + 0x20]
    r15 = t2;

    // 0x1817213e1: and r15, rsi
    r15 = t3;

    // 0x1817213e4: shr r14, 0x25
    r14 = t4;

    // 0x1817213ef: adc r14d, 0
    r14 = t5;

    // 0x1817213f3: shl r14, 0x25
    r14 = t6;

    // 0x1817213f7: add r14, r15
    r14 = t7;

    // 0x1817213fa: mov rdx, r11
    rdx = v3628;

    // 0x1817213fd: sub rdx, r9
    rdx = v3812;

    // 0x181721400: add r14, rdx
    r14 = t8;

    // 0x181721403: sub r14, rax
    r14 = t9;

    // 0x181721410: add r14, rdx
    r14 = t10;

    // 0x18172144a: sub rdi, r14
    rdi = v3657;

    // 0x18172144d: sub rdi, r9
    rdi = v3908;

    // 0x181721453: add rax, r9
    rax = v3924;

    // 0x181721456: add rax, r14
    rax = v3932;

    // 0x18172145d: add rax, rdi
    rax = v3940;

    // 0x18172148b: mov rax, r10
    rax = v3983;

    // 0x181721497: mov r8, qword ptr [rbp - 0x68]
    r8 = v3097;

    // 0x18172149b: mov rsi, r8
    rsi = v4008;

    // 0x1817214a2: mov rcx, rbx
    rcx = v3962;

    // 0x1817214a9: mov rdx, rbx
    rdx = v3962;

    // 0x1817214bc: mov rdi, r8
    rdi = v4008;

    // 0x1817214c2: mov rax, r8
    rax = v4008;

    // 0x1817214c5: mov r14, r8
    r14 = v4008;

    // 0x1817214c8: sub rax, rbx
    rax = v4056;

    // 0x1817214e8: mov rcx, rbx
    rcx = v3962;

    // 0x18172150d: or rsi, rax
    rsi = v4079;

    // 0x181721521: mov rdx, rsi
    rdx = v4197;

    // 0x181721524: xor rdx, r12
    rdx = v4215;

    // 0x18172152b: mov rcx, rdx
    rcx = v4226;

    // 0x181721532: mov rdi, rdx
    rdi = v4226;

    // 0x181721546: mov rax, rsi
    rax = v4197;

    // 0x181721549: xor rax, r8
    rax = v4255;

    // 0x181721550: mov rcx, rax
    rcx = v4266;

    // 0x181721557: mov rbx, rax
    rbx = v4266;

    // 0x181721589: mov r8, rsi
    r8 = v4197;

    // 0x18172158c: xor r8, rdx
    r8 = v4333;

    // 0x181721593: mov rcx, r8
    rcx = v4344;

    // 0x18172159a: mov rbx, r8
    rbx = v4344;

    // 0x1817215bb: or rdx, rax
    rdx = v4326;

    // 0x1817215c8: xor rsi, rax
    rsi = v4407;

    // 0x1817215cf: mov rcx, rsi
    rcx = v4416;

    // 0x1817215d6: mov r8, rsi
    r8 = v4416;

    // 0x1817215dd: shr r8, cl
    r8 = v4431;

    // 0x1817215f7: or rax, rdx
    rax = v4400;

    // 0x181721621: mov r15, qword ptr [rbp - 0x58]
    r15 = v3017;

    // 0x181721625: lea rax, [rcx + r15]
    rax = v4542;

    // 0x181721633: and rax, rdi
    rax = t11;

    // 0x181721639: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3762;

    // 0x18172163d: adc ecx, 0
    rcx = t12;

    // 0x181721640: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3993;

    // 0x181721644: sub r11, rdx
    r11 = v3628;

    // 0x18172164a: add r11, rax
    r11 = t13;

    // 0x181721657: add r11, rax
    r11 = t14;

    // 0x18172165a: mov rax, rcx
    rax = v4566;

    // 0x18172165d: shl rax, 0x25
    rax = t15;

    // 0x181721661: add r11, rax
    r11 = t16;

    // 0x181721664: sub r10, rdx
    r10 = v3983;

    // 0x181721667: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2844;

    // 0x18172166e: add r9, rdx
    r9 = v4637;

    // 0x181721676: sub r10, r11
    r10 = v4627;

    // 0x181721679: add r9, r11
    r9 = v4645;

    // 0x18172167c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3880;

    // 0x181721687: add r9, r10
    r9 = v4665;

    // 0x1817216b7: or r12, rax
    r12 = v4704;

    // 0x1817216ba: mov rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x1817216c1: or rax, r8
    rax = v4748;

    // 0x1817216cb: mov r13, rcx
    r13 = v4757;

    // 0x1817216d1: imul r13, rax
    r13 = v4761;

    // 0x1817216df: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2846;

    // 0x1817216e6: mov rdx, rsi
    rdx = v4635;

    // 0x1817216fc: mov r9, rax
    r9 = v4804;

    // 0x181721709: mov r11, qword ptr [rbp - 0x98]
    r11 = v3297;

    // 0x181721710: mov rsi, r11
    rsi = v4816;

    // 0x181721713: xor rsi, rax
    rsi = v4814;

    // 0x18172171a: mov rcx, rsi
    rcx = v4827;

    // 0x181721721: mov rdx, rsi
    rdx = v4827;

    // 0x181721735: mov r10, r11
    r10 = v4816;

    // 0x181721738: mov r14, r11
    r14 = v4816;

    // 0x18172173b: xor r10, rdi
    r10 = v4856;

    // 0x181721742: mov rcx, r10
    rcx = v4869;

    // 0x181721749: mov r11, r10
    r11 = v4869;

    // 0x18172177b: mov rdi, r14
    rdi = v4860;

    // 0x18172177e: xor rdi, rsi
    rdi = v4937;

    // 0x181721785: mov rcx, rdi
    rcx = v4948;

    // 0x18172178c: mov r10, rdi
    r10 = v4948;

    // 0x1817217b7: mov r10, r14
    r10 = v4860;

    // 0x1817217ba: xor r10, rdi
    r10 = v5004;

    // 0x1817217c1: mov rcx, r10
    rcx = v5015;

    // 0x1817217c8: mov r11, r10
    r11 = v5015;

    // 0x1817217cf: shr r11, cl
    r11 = v5030;

    // 0x18172181a: mov r10, r14
    r10 = v4860;

    // 0x18172181d: xor r10, rsi
    r10 = v5126;

    // 0x181721824: mov rcx, r10
    rcx = v5137;

    // 0x18172182b: mov r11, r10
    r11 = v5137;

    // 0x18172185d: mov r11, r15
    r11 = v4542;

    // 0x181721860: mov r10, r15
    r10 = v4542;

    // 0x181721863: xor r10, rdx
    r10 = t17;

    // 0x181721866: imul r10, rdx
    r10 = t18;

    // 0x18172186a: mov rcx, r10
    rcx = v5216;

    // 0x18172186d: shr rcx, 0x3c
    rcx = t19;

    // 0x181721871: mov rsi, r10
    rsi = v5216;

    // 0x181721874: shr rsi, 0x20
    rsi = t20;

    // 0x181721878: shr rsi, cl
    rsi = t21;

    // 0x181721882: xor rsi, r10
    rsi = t22;

    // 0x181721885: imul rsi, rdx
    rsi = t23;

    // 0x181721893: mov rdx, r15
    rdx = v4542;

    // 0x181721896: xor rdx, rax
    rdx = t24;

    // 0x181721899: imul rdx, rax
    rdx = t25;

    // 0x18172189d: mov rcx, rdx
    rcx = v5278;

    // 0x1817218a0: shr rcx, 0x3c
    rcx = t26;

    // 0x1817218a4: mov rdi, rdx
    rdi = v5278;

    // 0x1817218a7: shr rdi, 0x20
    rdi = t27;

    // 0x1817218ab: shr rdi, cl
    rdi = t28;

    // 0x1817218ae: xor rdi, rdx
    rdi = t29;

    // 0x1817218b1: imul rdi, rax
    rdi = t30;

    // 0x1817218b7: mov r15, qword ptr [rbp - 0x20]
    r15 = v2874;

    // 0x1817218cc: sub rdx, r14
    rdx = v5340;

    // 0x1817218da: xor rdi, rsi
    rdi = t31;

    // 0x1817218ea: sete r10b
    r10 = t32;

    // 0x1817218fc: mov rax, r11
    rax = v5205;

    // 0x1817218ff: xor rax, r8
    rax = t33;

    // 0x181721902: imul rax, r8
    rax = t34;

    // 0x181721906: mov rcx, rax
    rcx = v5399;

    // 0x181721909: shr rcx, 0x3c
    rcx = t35;

    // 0x18172190d: mov rdi, rax
    rdi = v5399;

    // 0x181721910: shr rdi, 0x20
    rdi = t36;

    // 0x181721914: shr rdi, cl
    rdi = t37;

    // 0x181721917: xor rdi, rax
    rdi = t38;

    // 0x18172191a: imul rdi, r8
    rdi = t39;

    // 0x18172191e: xor rdi, rsi
    rdi = t40;

    // 0x18172192e: sete r9b
    r9 = t41;

    // 0x181721940: mov rdi, r11
    rdi = v5205;

    // 0x181721943: mov rbx, r11
    rbx = v5205;

    // 0x181721946: xor rdi, rax
    rdi = t42;

    // 0x181721949: imul rdi, rax
    rdi = t43;

    // 0x18172194d: mov rcx, rdi
    rcx = v5475;

    // 0x181721950: shr rcx, 0x3c
    rcx = t44;

    // 0x181721954: mov r11, rdi
    r11 = v5475;

    // 0x181721957: shr r11, 0x20
    r11 = t45;

    // 0x18172195b: shr r11, cl
    r11 = t46;

    // 0x18172195e: xor r11, rdi
    r11 = t47;

    // 0x181721961: imul r11, rax
    r11 = t48;

    // 0x181721965: xor r11, rsi
    r11 = t49;

    // 0x181721975: sete r8b
    r8 = t50;

    // 0x181721987: mov rdi, rbx
    rdi = v5466;

    // 0x18172198a: xor rdi, rax
    rdi = t51;

    // 0x18172198d: imul rdi, rax
    rdi = t52;

    // 0x181721991: mov rcx, rdi
    rcx = v5549;

    // 0x181721994: shr rcx, 0x3c
    rcx = t53;

    // 0x181721998: mov r11, rdi
    r11 = v5549;

    // 0x18172199b: shr r11, 0x20
    r11 = t54;

    // 0x18172199f: shr r11, cl
    r11 = t55;

    // 0x1817219a2: xor r11, rdi
    r11 = t56;

    // 0x1817219a5: imul r11, rax
    r11 = t57;

    // 0x1817219a9: xor r11, rsi
    r11 = t58;

    // 0x1817219b3: add rdx, r14
    rdx = v5252;

    // 0x1817219b6: sub r11, rdx
    r11 = v5589;

    // 0x1817219c3: imul rax, qword ptr [rbp - 0x60]
    rax = t59;

    // 0x1817219d2: mov r14, rax
    r14 = v5625;

    // 0x1817219d5: xor r14, rbx
    r14 = t60;

    // 0x1817219d8: imul r14, rbx
    r14 = t61;

    // 0x1817219dc: mov rcx, r14
    rcx = v5640;

    // 0x1817219df: shr rcx, 0x3c
    rcx = t62;

    // 0x1817219e3: mov rdi, r14
    rdi = v5640;

    // 0x1817219e6: shr rdi, 0x20
    rdi = t63;

    // 0x1817219ea: shr rdi, cl
    rdi = t64;

    // 0x1817219f7: add rsi, r11
    rsi = t65;

    // 0x1817219fa: xor rdi, r14
    rdi = t66;

    // 0x1817219fd: imul rdi, rbx
    rdi = t67;

    // 0x181721a0b: mov rbx, rax
    rbx = v5625;

    // 0x181721a0e: xor rbx, r11
    rbx = t68;

    // 0x181721a11: imul rbx, r11
    rbx = t69;

    // 0x181721a15: mov rcx, rbx
    rcx = v5701;

    // 0x181721a18: shr rcx, 0x3c
    rcx = t70;

    // 0x181721a1c: mov r14, rbx
    r14 = v5701;

    // 0x181721a1f: shr r14, 0x20
    r14 = t71;

    // 0x181721a23: shr r14, cl
    r14 = t72;

    // 0x181721a26: xor r14, rbx
    r14 = t73;

    // 0x181721a29: imul r14, r11
    r14 = t74;

    // 0x181721a2d: and r9b, r10b
    r9 = t75;

    // 0x181721a30: and r9b, r8b
    r9 = t76;

    // 0x181721a33: movzx ecx, r9b
    rcx = t77;

    // 0x181721a42: xor r14, rdi
    r14 = t78;

    // 0x181721a4f: xor rcx, r14
    rcx = t79;

    // 0x181721a59: setne r8b
    r8 = t80;

    // 0x181721a6b: mov rbx, rax
    rbx = v5625;

    // 0x181721a6e: xor rbx, r11
    rbx = t81;

    // 0x181721a71: imul rbx, r11
    rbx = t82;

    // 0x181721a75: mov rcx, rbx
    rcx = v5825;

    // 0x181721a78: shr rcx, 0x3c
    rcx = t83;

    // 0x181721a7c: mov r14, rbx
    r14 = v5825;

    // 0x181721a7f: shr r14, 0x20
    r14 = t84;

    // 0x181721a83: shr r14, cl
    r14 = t85;

    // 0x181721a86: xor r14, rbx
    r14 = t86;

    // 0x181721a89: imul r14, r11
    r14 = t87;

    // 0x181721a8d: xor r14, rdi
    r14 = t88;

    // 0x181721a9a: xor rcx, r14
    rcx = t89;

    // 0x181721aa4: setne bl
    rbx = t90;

    // 0x181721ab4: xor rax, r11
    rax = t91;

    // 0x181721ab7: imul rax, r11
    rax = t92;

    // 0x181721abb: mov rcx, rax
    rcx = v5907;

    // 0x181721abe: shr rcx, 0x3c
    rcx = t93;

    // 0x181721ac2: mov r15, rax
    r15 = v5907;

    // 0x181721ac5: shr r15, 0x20
    r15 = t94;

    // 0x181721ac9: shr r15, cl
    r15 = t95;

    // 0x181721acc: xor r15, rax
    r15 = t96;

    // 0x181721acf: imul r15, r11
    r15 = t97;

    // 0x181721ad3: xor r15, rdi
    r15 = t98;

    // 0x181721ad6: or bl, r8b
    rbx = t99;

    // 0x181721aee: sete cl
    rcx = t100;

    // 0x181721af8: setne r10b
    r10 = t101;

    // 0x181721b0a: mov r8, r9
    r8 = v5978;

    // 0x181721b0d: xor r8, rax
    r8 = v5999;

    // 0x181721b14: mov rcx, r8
    rcx = v6010;

    // 0x181721b1b: mov rdi, r8
    rdi = v6010;

    // 0x181721b25: add rsi, rdx
    rsi = v5607;

    // 0x181721b39: mov r8, r9
    r8 = v5978;

    // 0x181721b3c: xor r8, rdx
    r8 = v6058;

    // 0x181721b43: mov rcx, r8
    rcx = v6069;

    // 0x181721b4a: mov rax, r8
    rax = v6069;

    // 0x181721b5b: or bl, r10b
    rbx = t102;

    // 0x181721b5e: movzx ecx, bl
    rcx = t103;

    // 0x181721b61: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3718;

    // 0x181721b75: sub r8, rsi
    r8 = v6140;

    // 0x181721b98: mov r10, rdx
    r10 = v6188;

    // 0x181721bac: mov rdi, r9
    rdi = v5978;

    // 0x181721baf: xor rdi, rdx
    rdi = v6203;

    // 0x181721bb6: mov rcx, rdi
    rcx = v6214;

    // 0x181721bbd: mov r11, rdi
    r11 = v6214;

    // 0x181721be5: sete r14b
    r14 = t104;

    // 0x181721bf7: mov rdi, r9
    rdi = v5978;

    // 0x181721bfa: xor rdi, rdx
    rdi = v6287;

    // 0x181721c01: mov rcx, rdi
    rcx = v6298;

    // 0x181721c08: mov r11, rdi
    r11 = v6298;

    // 0x181721c4e: xor r9, r11
    r9 = v6399;

    // 0x181721c55: mov rcx, r9
    rcx = v6408;

    // 0x181721c5c: mov rdi, r9
    rdi = v6408;

    // 0x181721c77: mov r11, rdi
    r11 = v6448;

    // 0x181721c7a: sub r11, rsi
    r11 = v6466;

    // 0x181721c7d: sub r11, r8
    r11 = v6468;

    // 0x181721c8a: mov r12, qword ptr [rbp - 0x60]
    r12 = v2991;

    // 0x181721c8e: mov r15, r12
    r15 = v6486;

    // 0x181721c91: xor r15, rbx
    r15 = t105;

    // 0x181721c94: imul r15, rbx
    r15 = t106;

    // 0x181721c98: mov rcx, r15
    rcx = v6497;

    // 0x181721c9b: shr rcx, 0x3c
    rcx = t107;

    // 0x181721c9f: mov rax, r15
    rax = v6497;

    // 0x181721ca2: shr rax, 0x20
    rax = t108;

    // 0x181721ca6: shr rax, cl
    rax = t109;

    // 0x181721cb6: xor rax, r15
    rax = t110;

    // 0x181721cb9: imul rax, rbx
    rax = t111;

    // 0x181721cbd: mov r11, r12
    r11 = v6486;

    // 0x181721cca: xor r11, rdi
    r11 = t112;

    // 0x181721ccd: imul r11, rdi
    r11 = t113;

    // 0x181721cd1: mov rcx, r11
    rcx = v6558;

    // 0x181721cd4: shr rcx, 0x3c
    rcx = t114;

    // 0x181721cd8: mov rbx, r11
    rbx = v6558;

    // 0x181721cdb: shr rbx, 0x20
    rbx = t115;

    // 0x181721cdf: shr rbx, cl
    rbx = t116;

    // 0x181721ce2: xor rbx, r11
    rbx = t117;

    // 0x181721ce5: imul rbx, rdi
    rbx = t118;

    // 0x181721cf7: mov r13, qword ptr [rbp - 0x88]
    r13 = v3880;

    // 0x181721d01: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2846;

    // 0x181721d0b: add rdi, rsi
    rdi = v6039;

    // 0x181721d18: sub rdx, rdi
    rdx = v6645;

    // 0x181721d29: xor rbx, rax
    rbx = t119;

    // 0x181721d47: mov r11, r12
    r11 = v6486;

    // 0x181721d4a: xor r11, r10
    r11 = t120;

    // 0x181721d4d: imul r11, r10
    r11 = t121;

    // 0x181721d51: mov rcx, r11
    rcx = v6704;

    // 0x181721d54: shr rcx, 0x3c
    rcx = t122;

    // 0x181721d58: mov rbx, r11
    rbx = v6704;

    // 0x181721d5b: shr rbx, 0x20
    rbx = t123;

    // 0x181721d5f: shr rbx, cl
    rbx = t124;

    // 0x181721d62: xor rbx, r11
    rbx = t125;

    // 0x181721d65: imul rbx, r10
    rbx = t126;

    // 0x181721d69: xor rbx, rax
    rbx = t127;

    // 0x181721d87: mov r11, r12
    r11 = v6486;

    // 0x181721d8a: xor r11, r10
    r11 = t128;

    // 0x181721d8d: imul r11, r10
    r11 = t129;

    // 0x181721d91: mov rcx, r11
    rcx = v6776;

    // 0x181721d94: shr rcx, 0x3c
    rcx = t130;

    // 0x181721d98: mov rbx, r11
    rbx = v6776;

    // 0x181721d9b: shr rbx, 0x20
    rbx = t131;

    // 0x181721d9f: shr rbx, cl
    rbx = t132;

    // 0x181721da2: xor rbx, r11
    rbx = t133;

    // 0x181721da5: imul rbx, r10
    rbx = t134;

    // 0x181721da9: xor rbx, rax
    rbx = t135;

    // 0x181721db9: sete bl
    rbx = t136;

    // 0x181721dc6: mov r11, r12
    r11 = v6486;

    // 0x181721dc9: xor r11, r10
    r11 = t137;

    // 0x181721dcc: imul r11, r10
    r11 = t138;

    // 0x181721dd0: mov rcx, r11
    rcx = v6846;

    // 0x181721dd3: shr rcx, 0x3c
    rcx = t139;

    // 0x181721dd7: mov r12, r11
    r12 = v6846;

    // 0x181721dda: shr r12, 0x20
    r12 = t140;

    // 0x181721dde: shr r12, cl
    r12 = t141;

    // 0x181721de8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5071;

    // 0x181721dec: mov r14, qword ptr [rbp - 0x50]
    r14 = v5095;

    // 0x181721df4: xor r12, r11
    r12 = t142;

    // 0x181721df7: imul r12, r10
    r12 = t143;

    // 0x181721dfb: xor r12, rax
    r12 = t144;

    // 0x181721dfe: sub r12, rsi
    r12 = v6903;

    // 0x181721e01: sub r12, r8
    r12 = v6910;

    // 0x181721e04: sub r12, r9
    r12 = v6918;

    // 0x181721e07: sub r12, rdx
    r12 = v6926;

    // 0x181721e14: add rax, r12
    rax = t145;

    // 0x181721e17: add rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x181721e1e: add rdi, rdx
    rdi = v6952;

    // 0x181721e21: mov r14b, byte ptr [rbp - 1]
    r14 = t146;

    // 0x181721e25: mov ecx, r14d
    rcx = t147;

    // 0x181721e28: mov r11b, byte ptr [rbp - 2]
    r11 = t148;

    // 0x181721e2c: and cl, r11b
    rcx = t149;

    // 0x181721e2f: and cl, bl
    rcx = t150;

    // 0x181721e31: movzx r15d, cl
    r15 = t151;

    // 0x181721e38: mov r8, r13
    r8 = v6622;

    // 0x181721e50: add rdi, rax
    rdi = v7019;

    // 0x181721e57: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x181721e5b: mov rax, qword ptr [rbp - 0x120]
    rax = v3425;

    // 0x181721e62: sub rdx, rax
    rdx = v7046;

    // 0x181721e65: or r15, qword ptr [rbp - 0x90]
    r15 = v6655;

    // 0x181721e6c: mov r13, r15
    r13 = v7058;

    // 0x181721e6f: or r13, qword ptr [rbp - 0x40]
    r13 = v5322;

    // 0x181721e73: or r13, qword ptr [rbp - 0x38]
    r13 = v5759;

    // 0x181721e77: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6122;

    // 0x181721e7b: or r13, rdi
    r13 = v7081;

    // 0x181721e7e: mov r9, qword ptr [rbp - 0x18]
    r9 = v6600;

    // 0x181721e82: or r13, r9
    r13 = v7090;

    // 0x181721e89: add rdx, rax
    rdx = v7048;

    // 0x181721e9a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2818;

    // 0x181721ea1: imul rax, rdx
    rax = t152;

    // 0x181721ea5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3017;

    // 0x181721ea9: sub rax, rcx
    rax = t153;

    // 0x181721eac: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4511;

    // 0x181721eb7: add rsi, rcx
    rsi = v7130;

    // 0x181721ec4: imul rax, rsi
    rax = t154;

    // 0x181721ed2: imul rcx, rsi
    rcx = t155;

    // 0x181721ed6: sub rax, rdx
    rax = t156;

    // 0x181721edd: sub rcx, rdx
    rcx = t157;

    // 0x181721ee0: sub rcx, rax
    rcx = v7178;

    // 0x181721ee7: add rcx, rax
    rcx = v7174;

    // 0x181721eea: add rdx, rcx
    rdx = v7124;

    // 0x181721efb: add rcx, rdx
    rcx = v7206;

    // 0x181721f08: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2952;

    // 0x181721f0f: sub rdi, r10
    rdi = v7249;

    // 0x181721f17: mov r12, qword ptr [rbp - 0x150]
    r12 = v2906;

    // 0x181721f1e: sbb r12, r9
    r12 = v7261;

    // 0x181721f21: and bl, r14b
    rbx = t158;

    // 0x181721f24: and bl, r11b
    rbx = t159;

    // 0x181721f27: mov rax, qword ptr [rbp - 0x48]
    rax = v2846;

    // 0x181721f2e: movzx edx, bl
    rdx = t160;

    // 0x181721f31: mov rsi, r8
    rsi = v7000;

    // 0x181721f38: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2874;

    // 0x181721f40: or rdx, rax
    rdx = v7323;

    // 0x181721f43: mov al, byte ptr [rbp - 7]
    rax = t161;

    // 0x181721f46: and al, byte ptr [rbp - 8]
    rax = t162;

    // 0x181721f49: and al, byte ptr [rbp - 9]
    rax = t163;

    // 0x181721f4c: movzx eax, al
    rax = t164;

    // 0x181721f51: or rax, rdx
    rax = v7330;

    // 0x181721f5a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3718;

    // 0x181721f64: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6188;

    // 0x181721f6e: mov dl, byte ptr [rbp - 5]
    rdx = t165;

    // 0x181721f71: or dl, byte ptr [rbp - 4]
    rdx = t166;

    // 0x181721f74: or dl, byte ptr [rbp - 6]
    rdx = t167;

    // 0x181721f7d: or rsi, rax
    rsi = v7364;

    // 0x181721f80: or rsi, r8
    rsi = v7393;

    // 0x181721f83: mov r14, r12
    r14 = v7263;

    // 0x181721f8a: mov rax, rsi
    rax = v7432;

    // 0x181721f90: mov r11, rdx
    r11 = v7448;

    // 0x181721f93: add r11, r14
    r11 = v7441;

    // 0x181721f96: add rax, r10
    rax = v7247;

    // 0x181721faa: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2978;

    // 0x181721fb1: sub rdx, r9
    rdx = v7493;

    // 0x181721fb9: mov rax, qword ptr [rbp - 0x170]
    rax = v2965;

    // 0x181721fc0: sbb rax, r10
    rax = v7505;

    // 0x181721fc7: mov r14, rax
    r14 = v7515;

    // 0x181721fca: mov rax, rsi
    rax = v7432;

    // 0x181721fd0: mov rdi, rax
    rdi = v7523;

    // 0x181721fd3: mov rax, rdx
    rax = v7524;

    // 0x181721fd6: add rax, r14
    rax = v7519;

    // 0x181721fd9: add rdi, r9
    rdi = v7491;

    // 0x181721fe6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5874;

    // 0x181721fed: or rdi, qword ptr [rbp - 0xe8]
    rdi = t168;

    // 0x181721ff4: sete r9b
    r9 = t169;

    // 0x181721ff8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5980;

    // 0x181721fff: and edi, r9d
    rdi = t170;

    // 0x181722002: mov r14, r15
    r14 = v7058;

    // 0x181722005: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3688;

    // 0x18172200c: or r14, r8
    r14 = v7597;

    // 0x18172200f: or r14, rdi
    r14 = t171;

    // 0x181722012: or r14, qword ptr [rbp - 0x18]
    r14 = v7606;

    // 0x181722020: imul r10, r14
    r10 = t172;

    // 0x18172202e: add r9, r10
    r9 = t173;

    // 0x181722031: imul r9, qword ptr [rbp - 0x60]
    r9 = t174;

    // 0x181722036: mov r10, qword ptr [rbp - 0x178]
    r10 = v3004;

    // 0x18172203d: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3962;

    // 0x181722044: sub r10, rbx
    r10 = v7640;

    // 0x18172204b: add r10, rbx
    r10 = v7642;

    // 0x18172204e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6370;

    // 0x181722055: or r15, qword ptr [rbp - 0xd0]
    r15 = v6170;

    // 0x18172205c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4689;

    // 0x181722063: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3017;

    // 0x181722067: sub rdx, rbx
    rdx = v7675;

    // 0x18172206a: or edi, r8d
    rdi = t175;

    // 0x18172206d: or r15, qword ptr [rbp - 0xc8]
    r15 = v6263;

    // 0x181722074: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x18172207b: mov r15, qword ptr [rbp - 0x30]
    r15 = v7027;

    // 0x181722083: mov r15, qword ptr [rbp - 0x70]
    r15 = v7103;

    // 0x181722091: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7462;

    // 0x18172209f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7540;

    // 0x1817220c7: and eax, edi
    rax = t176;

    // 0x1817220c9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7058;

    // 0x1817220d0: or rax, r8
    rax = v7821;

    // 0x1817220d3: imul rax, rdx
    rax = t177;

    // 0x1817220d7: add rax, rbx
    rax = v7837;

    // 0x1817220e2: mov rax, qword ptr [rbp - 0x188]
    rax = v3019;

    // 0x1817220e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3297;

    // 0x1817220f0: sub rax, rcx
    rax = v7860;

    // 0x1817220f7: add rax, rcx
    rax = v7862;

    // 0x181722102: mov rax, qword ptr [rbp - 0x190]
    rax = v3032;

    // 0x181722109: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3553;

    // 0x181722110: sub rax, rcx
    rax = v7895;

    // 0x181722117: add rax, rcx
    rax = v7897;

    // 0x181722122: mov rax, qword ptr [rbp - 0x198]
    rax = v3045;

    // 0x181722129: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3489;

    // 0x181722130: sub rax, rcx
    rax = v7930;

    // 0x181722137: add rax, rcx
    rax = v7932;

    // 0x181722142: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3058;

    // 0x181722149: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3895;

    // 0x181722150: sub rax, rcx
    rax = v7965;

    // 0x181722157: add rax, rcx
    rax = v7967;

    // 0x18172215a: mov r9, rax
    r9 = v7981;

    // 0x181722167: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3084;

    // 0x18172216e: sub rdx, rcx
    rdx = v7995;

    // 0x181722176: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3071;

    // 0x18172217d: sbb rax, rdi
    rax = v8007;

    // 0x181722184: mov r10, rax
    r10 = v8017;

    // 0x181722187: mov rax, rsi
    rax = v7432;

    // 0x18172218d: add rdx, r10
    rdx = v8021;

    // 0x181722190: add rax, rcx
    rax = v7993;

    // 0x1817221ae: mov rax, qword ptr [rbp - 0x68]
    rax = v3097;

    // 0x1817221c4: add rcx, rax
    rcx = v8087;

    // 0x1817221cf: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3110;

    // 0x1817221d6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3361;

    // 0x1817221dd: sub rax, rcx
    rax = v8118;

    // 0x1817221e4: add rax, rcx
    rax = v8120;

    // 0x1817221f9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4524;

    // 0x181722212: add rcx, qword ptr [rbp - 0x1c0]
    rcx = v3123;

    // 0x18172221d: add rcx, rax
    rcx = v8157;

    // 0x181722232: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2846;

    // 0x181722239: sub rcx, rbx
    rcx = v8202;

    // 0x181722256: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x18172225d: mov rdx, rsi
    rdx = v8236;

    // 0x181722260: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v2831;

    // 0x18172226a: mov rdi, rsi
    rdi = v8242;

    // 0x18172228a: add rdi, qword ptr [rbp - 0x100]
    rdi = t178;

    // 0x181722291: mov r10, qword ptr [rbp - 0x40]
    r10 = v5322;

    // 0x181722299: sub rdi, r8
    rdi = v8280;

    // 0x1817222a6: add r9, rdi
    r9 = t179;

    // 0x1817222a9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5759;

    // 0x1817222b1: or rdi, r10
    rdi = v8288;

    // 0x1817222b8: sub rdx, rbx
    rdx = v8238;

    // 0x1817222bf: sub rdx, rax
    rdx = v8329;

    // 0x1817222cf: mov r14, qword ptr [rbp - 0x80]
    r14 = v6122;

    // 0x1817222d7: add r10, rax
    r10 = v8359;

    // 0x1817222da: sub rdx, rax
    rdx = v8339;

    // 0x1817222f1: mov r15, qword ptr [rbp - 0x18]
    r15 = v6600;

    // 0x1817222f9: add r10, rax
    r10 = v8399;

    // 0x1817222fc: sub rdx, rax
    rdx = v8371;

    // 0x18172230c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6655;

    // 0x181722317: add rax, r10
    rax = v8403;

    // 0x181722322: add r8, rcx
    r8 = v8229;

    // 0x181722332: add rax, r9
    rax = v8464;

    // 0x18172233d: add rsi, qword ptr [rbp - 0x108]
    rsi = v8254;

    // 0x181722379: add rcx, r8
    rcx = v8530;

    // 0x181722380: sub r8, rcx
    r8 = v8526;

    // 0x18172238d: add rdx, r8
    rdx = v8552;

    // 0x18172239b: sub r8, rdx
    r8 = v8544;

    // 0x1817223a8: add rsi, r8
    rsi = v8582;

    // 0x1817223af: sub r8, rsi
    r8 = v8574;

    // 0x1817223bc: add rdi, r8
    rdi = v8604;

    // 0x1817223c4: add rax, r11
    rax = v8240;

    // 0x1817223c7: add rax, rcx
    rax = v8618;

    // 0x1817223ca: add rax, rdx
    rax = v8626;

    // 0x1817223cd: add rax, rsi
    rax = v8634;

    // 0x1817223d0: add rax, rdi
    rax = v8642;

    // 0x1817223eb: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8472;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8491;

    // 0x180390c4e: mov rsp, r12
    rsp = v7700;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;

    // 0x180390c85: mov r12, rsp
    r12 = v9491;

    // 0x1808df443: mov rbp, rsp
    rbp = v9583;

    // 0x1808df44d: mov rax, qword ptr [r12]
    rax = v9523;

    // 0x1808df464: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v9544;

    // 0x1808df4c3: mov rax, rcx
    rax = v9631;

    // 0x1808df4df: mov r9, rax
    r9 = v9711;

    // 0x1808df4fd: mov rax, rdi
    rax = v9749;

    // 0x1808df543: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1808df54f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7636;

    // 0x1808df55b: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1808df613: imul r8, r13
    r8 = v10034;

    // 0x1808df623: mov rsi, r10
    rsi = v9994;

    // 0x1808df626: mov r11, r10
    r11 = v9994;

    // 0x1808df63f: mov r10, rsi
    r10 = v10096;

    // 0x1808df646: or r9, r10
    r9 = v10050;

    // 0x1808df649: mov r10, r11
    r10 = v10059;

    // 0x1808df67d: add rdx, r11
    rdx = v10185;

    // 0x1808df692: add rax, rdx
    rax = v10227;

    // 0x1808df6b6: mov rsi, r8
    rsi = v10260;

    // 0x1808df6b9: mov r10, r8
    r10 = v10260;

    // 0x1808df6d6: or rax, rsi
    rax = v10275;

    // 0x1808df6dc: mov rsi, r10
    rsi = v10284;

    // 0x1808df6fe: or rax, rdx
    rax = v10379;

    // 0x1808df708: mov rdx, r11
    rdx = v10393;

    // 0x1808df712: imul rdx, r13
    rdx = v10397;

    // 0x1808df716: mov rsi, r10
    rsi = v10284;

    // 0x1808df731: mov rax, rdx
    rax = v10450;

    // 0x1808df734: mov r8, rdx
    r8 = v10450;

    // 0x1808df746: mov rsi, rax
    rsi = v10489;

    // 0x1808df74d: or r9, rsi
    r9 = v10454;

    // 0x1808df750: mov rsi, r8
    rsi = v10463;

    // 0x1808df76e: or r9, rax
    r9 = v10555;

    // 0x1808df78f: mov r14, r11
    r14 = v10393;

    // 0x1808df795: imul r14, r13
    r14 = v10610;

    // 0x1808df7a2: mov rax, r10
    rax = v10284;

    // 0x1808df7b6: mov r10, r8
    r10 = v10463;

    // 0x1808df7c4: mov rcx, rax
    rcx = v10634;

    // 0x1808df7c7: mov r13, rax
    r13 = v10634;

    // 0x1808df7fd: or rsi, rdx
    rsi = v10776;

    // 0x1808df803: mov rdx, r8
    rdx = v10463;

    // 0x1808df80a: mov r8, r13
    r8 = v10684;

    // 0x1808df866: or rsi, r12
    rsi = v10948;

    // 0x1808df873: mov rdx, rsi
    rdx = v10964;

    // 0x1808df876: mov r10, rsi
    r10 = v10964;

    // 0x1808df879: xor rdx, rax
    rdx = v10971;

    // 0x1808df880: mov rcx, rdx
    rcx = v10984;

    // 0x1808df887: mov rsi, rdx
    rsi = v10984;

    // 0x1808df89e: mov r8, r10
    r8 = v10975;

    // 0x1808df8a1: mov r12, r10
    r12 = v10975;

    // 0x1808df8a4: xor r8, rdx
    r8 = v11020;

    // 0x1808df8ab: mov rcx, r8
    rcx = v11033;

    // 0x1808df8b2: mov r10, r8
    r10 = v11033;

    // 0x1808df8ca: mov r11, rsi
    r11 = v11062;

    // 0x1808df8f1: mov rdx, r12
    rdx = v11024;

    // 0x1808df8fb: xor rdx, rax
    rdx = v11114;

    // 0x1808df902: mov rcx, rdx
    rcx = v11136;

    // 0x1808df909: mov r8, rdx
    r8 = v11136;

    // 0x1808df949: mov rdx, r12
    rdx = v11024;

    // 0x1808df94c: xor rdx, rax
    rdx = v11222;

    // 0x1808df953: mov rcx, rdx
    rcx = v11233;

    // 0x1808df95a: mov r8, rdx
    r8 = v11233;

    // 0x1808df997: imul rbx, rdx
    rbx = v10600;

    // 0x1808df99b: mov r10, rdx
    r10 = v11333;

    // 0x1808df9a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9713;

    // 0x1808df9be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9711;

    // 0x1808df9c5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10005;

    // 0x1808df9e6: mov r9, qword ptr [rbp - 0x28]
    r9 = v10571;

    // 0x1808df9ea: mov rdi, r9
    rdi = v11413;

    // 0x1808df9fd: imul rcx, qword ptr [rbp - 0x40]
    rcx = v11396;

    // 0x1808dfa15: imul r8, r10
    r8 = v11427;

    // 0x1808dfa20: mov r11, qword ptr [rbp - 0x10]
    r11 = v9715;

    // 0x1808dfa2e: add rax, rdi
    rax = v11498;

    // 0x1808dfa4c: mov rcx, r9
    rcx = v11413;

    // 0x1808dfa5f: mov rcx, r11
    rcx = v11488;

    // 0x1808dfa80: imul rdx, r10
    rdx = v11543;

    // 0x1808dfad9: mov rsi, r12
    rsi = v11520;

    // 0x1808dfaeb: mov rax, r12
    rax = v11520;

    // 0x1808dfb3e: mov rsi, r12
    rsi = v11520;

    // 0x1808dfb4c: mov r13, r12
    r13 = v11520;

    // 0x1808dfbd2: mov r8, qword ptr [rbp - 0x28]
    r8 = v10571;

    // 0x1808dfbd6: mov rdx, r8
    rdx = v12090;

    // 0x1808dfbfa: imul rdi, qword ptr [rbp - 0x30]
    rdi = v12104;

    // 0x1808dfc1d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11653;

    // 0x1808dfc49: mov rax, qword ptr [rbp - 0xb8]
    rax = v11751;

    // 0x1808dfc6a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11715;

    // 0x1808dfd3f: imul rdx, qword ptr [rbp - 0x30]
    rdx = v12538;

    // 0x1808dfd4d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11520;

    // 0x1808dfd59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11653;

    // 0x1808dfd62: mov rsi, rdx
    rsi = v12578;

    // 0x1808dfd81: mov rdi, rsi
    rdi = v12595;

    // 0x1808dfdb5: mov rax, r12
    rax = v12717;

    // 0x1808dfdbc: or r13, rax
    r13 = v12674;

    // 0x1808dfdbf: mov rax, qword ptr [rbp - 0x78]
    rax = v11715;

    // 0x1808dfddc: mov r9, qword ptr [rbp - 0xb8]
    r9 = v11751;

    // 0x1808dfe58: or r13, r10
    r13 = v12982;

    // 0x1808dfe65: mov r15, qword ptr [rbp - 0x20]
    r15 = v9711;

    // 0x1808dfe6c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10571;

    // 0x1808dfe91: mov r12, qword ptr [rbp - 0x30]
    r12 = v11344;

    // 0x1808dfe95: imul rcx, r12
    rcx = v13019;

    // 0x1808dfea6: mov rax, qword ptr [rbp - 0x78]
    rax = v11715;

    // 0x1808dfed9: mov r8, qword ptr [rbp - 0x128]
    r8 = v11890;

    // 0x1808dff10: mov r9, qword ptr [rbp - 0x90]
    r9 = v12142;

    // 0x1808dff17: mov r10, qword ptr [rbp - 0x88]
    r10 = v12501;

    // 0x1808dff2b: mov rax, qword ptr [rbp - 0xc8]
    rax = v11870;

    // 0x1808dff5b: mov r9, rdx
    r9 = v13221;

    // 0x1808dff6b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9773;

    // 0x1808dff7c: mov rcx, rdx
    rcx = v13353;

    // 0x1808dff7f: mov r8, rdx
    r8 = v13353;

    // 0x1808dff92: mov rcx, rsi
    rcx = v13349;

    // 0x1808dffa8: imul rdx, r12
    rdx = v13375;

    // 0x1808dffaf: mov r11, rsi
    r11 = v13415;

    // 0x1808dffdf: mov r10, rcx
    r10 = v13462;

    // 0x1808dffec: mov r8, qword ptr [rbp - 0x68]
    r8 = v9851;

    // 0x1808dfff0: mov rdi, r8
    rdi = v13474;

    // 0x1808dfff3: xor rdi, rsi
    rdi = t185;

    // 0x1808dfff6: imul rdi, rsi
    rdi = t186;

    // 0x1808dfffa: mov rcx, rdi
    rcx = v13485;

    // 0x1808dfffd: shr rcx, 0x3c
    rcx = t187;

    // 0x1808e0001: mov rdx, rdi
    rdx = v13485;

    // 0x1808e0004: shr rdx, 0x20
    rdx = t188;

    // 0x1808e0008: shr rdx, cl
    rdx = t189;

    // 0x1808e000b: imul rax, r12
    rax = v13444;

    // 0x1808e0012: mov rbx, r10
    rbx = v13518;

    // 0x1808e0015: xor rdx, rdi
    rdx = t190;

    // 0x1808e0018: imul rdx, rsi
    rdx = t191;

    // 0x1808e0026: mov rsi, r8
    rsi = v13474;

    // 0x1808e0029: mov r10, r8
    r10 = v13474;

    // 0x1808e002c: xor rsi, rax
    rsi = t192;

    // 0x1808e002f: imul rsi, rax
    rsi = t193;

    // 0x1808e0033: mov rcx, rsi
    rcx = v13552;

    // 0x1808e0036: shr rcx, 0x3c
    rcx = t194;

    // 0x1808e003a: mov rdi, rsi
    rdi = v13552;

    // 0x1808e003d: shr rdi, 0x20
    rdi = t195;

    // 0x1808e0041: shr rdi, cl
    rdi = t196;

    // 0x1808e0044: xor rdi, rsi
    rdi = t197;

    // 0x1808e0047: imul rdi, rax
    rdi = t198;

    // 0x1808e004b: xor rdi, rdx
    rdi = t199;

    // 0x1808e0058: mov r9, r10
    r9 = v13543;

    // 0x1808e005b: xor r9, r8
    r9 = t200;

    // 0x1808e005e: imul r9, r8
    r9 = t201;

    // 0x1808e0062: mov rcx, r9
    rcx = v13610;

    // 0x1808e0065: shr rcx, 0x3c
    rcx = t202;

    // 0x1808e0069: mov rsi, r9
    rsi = v13610;

    // 0x1808e006c: shr rsi, 0x20
    rsi = t203;

    // 0x1808e0070: shr rsi, cl
    rsi = t204;

    // 0x1808e007d: add rax, rdi
    rax = t205;

    // 0x1808e0080: xor rsi, r9
    rsi = t206;

    // 0x1808e0083: imul rsi, r8
    rsi = t207;

    // 0x1808e0087: xor rsi, rdx
    rsi = t208;

    // 0x1808e0094: mov r8, r10
    r8 = v13543;

    // 0x1808e0097: xor r8, rdi
    r8 = t209;

    // 0x1808e009a: imul r8, rdi
    r8 = t210;

    // 0x1808e009e: mov rcx, r8
    rcx = v13678;

    // 0x1808e00a1: shr rcx, 0x3c
    rcx = t211;

    // 0x1808e00a5: mov r9, r8
    r9 = v13678;

    // 0x1808e00a8: shr r9, 0x20
    r9 = t212;

    // 0x1808e00ac: shr r9, cl
    r9 = t213;

    // 0x1808e00b9: xor rcx, rsi
    rcx = t214;

    // 0x1808e00bc: xor r9, r8
    r9 = t215;

    // 0x1808e00bf: imul r9, rdi
    r9 = t216;

    // 0x1808e00c3: xor r9, rdx
    r9 = t217;

    // 0x1808e00d0: xor rdi, r9
    rdi = t218;

    // 0x1808e00d3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9713;

    // 0x1808e00ec: or rdi, rcx
    rdi = t219;

    // 0x1808e00ef: sete sil
    rsi = t220;

    // 0x1808e00fd: mov r8, r10
    r8 = v13543;

    // 0x1808e0100: xor r8, rdi
    r8 = t221;

    // 0x1808e0103: imul r8, rdi
    r8 = t222;

    // 0x1808e0107: mov rcx, r8
    rcx = v13802;

    // 0x1808e010a: shr rcx, 0x3c
    rcx = t223;

    // 0x1808e010e: mov r9, r8
    r9 = v13802;

    // 0x1808e0111: shr r9, 0x20
    r9 = t224;

    // 0x1808e0115: shr r9, cl
    r9 = t225;

    // 0x1808e0118: xor r9, r8
    r9 = t226;

    // 0x1808e011b: imul r9, rdi
    r9 = t227;

    // 0x1808e011f: xor r9, rdx
    r9 = t228;

    // 0x1808e0134: sete cl
    rcx = t229;

    // 0x1808e0137: and ecx, esi
    rcx = t230;

    // 0x1808e0139: mov rbx, rcx
    rbx = v13864;

    // 0x1808e014d: mov r11, qword ptr [rbp - 0x98]
    r11 = v9618;

    // 0x1808e0154: mov r8, r11
    r8 = v13886;

    // 0x1808e0157: xor r8, rsi
    r8 = v13884;

    // 0x1808e015e: mov rcx, r8
    rcx = v13897;

    // 0x1808e0165: mov rdi, r8
    rdi = v13897;

    // 0x1808e0179: mov r10, r11
    r10 = v13886;

    // 0x1808e017c: xor r10, r9
    r10 = v13926;

    // 0x1808e0183: mov rcx, r10
    rcx = v13937;

    // 0x1808e018a: mov rdx, r10
    rdx = v13937;

    // 0x1808e01bc: mov r8, r11
    r8 = v13886;

    // 0x1808e01bf: xor r8, rdi
    r8 = v14004;

    // 0x1808e01c6: mov rcx, r8
    rcx = v14015;

    // 0x1808e01cd: mov r9, r8
    r9 = v14015;

    // 0x1808e01f8: mov r9, r11
    r9 = v13886;

    // 0x1808e01fb: xor r9, r8
    r9 = v14071;

    // 0x1808e0202: mov rcx, r9
    rcx = v14082;

    // 0x1808e0209: mov r10, r9
    r10 = v14082;

    // 0x1808e022d: imul rax, rbx
    rax = t231;

    // 0x1808e0234: mov r8, qword ptr [rbp - 0x40]
    r8 = v9692;

    // 0x1808e024c: sub rsi, rax
    rsi = t232;

    // 0x1808e024f: imul rsi, r9
    rsi = v14173;

    // 0x1808e0261: mov r10, rcx
    r10 = v14196;

    // 0x1808e0272: mov r9, r11
    r9 = v13886;

    // 0x1808e0275: xor r9, rdi
    r9 = v14216;

    // 0x1808e027c: mov rcx, r9
    rcx = v14227;

    // 0x1808e0283: mov r8, r9
    r8 = v14227;

    // 0x1808e0297: add rsi, rax
    rsi = t233;

    // 0x1808e029a: sub r8, rsi
    r8 = t234;

    // 0x1808e02a7: add rcx, r8
    rcx = t235;

    // 0x1808e02ae: add rcx, rsi
    rcx = v14274;

    // 0x1808e02c5: sub rdx, rcx
    rdx = t236;

    // 0x1808e02da: add rcx, rdx
    rcx = v14304;

    // 0x1808e02e4: neg rcx
    rcx = t237;

    // 0x1808e02f4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9955;

    // 0x1808e02ff: mov rax, qword ptr [rbp - 0x50]
    rax = v9877;

    // 0x1808e0307: mov r10, rax
    r10 = v14423;

    // 0x1808e030f: mov rax, rsi
    rax = v14410;

    // 0x1808e0312: mov r8, rsi
    r8 = v14410;

    // 0x1808e031f: mov rsi, r10
    rsi = v14435;

    // 0x1808e0322: mov rbx, r10
    rbx = v14435;

    // 0x1808e034d: or rdx, rax
    rdx = v14542;

    // 0x1808e0359: mov rax, r8
    rax = v14454;

    // 0x1808e0366: mov r8, rbx
    r8 = v14474;

    // 0x1808e03c6: or r13, rax
    r13 = v14740;

    // 0x1808e03c9: mov rax, qword ptr [rbp - 0x50]
    rax = v9877;

    // 0x1808e03d1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9955;

    // 0x1808e0422: btr r13, 0x3f
    r13 = v14747;

    // 0x1808e0427: or r13, rax
    r13 = v14899;

    // 0x1808e0434: mov rdx, r13
    rdx = v14909;

    // 0x1808e0437: xor rdx, rax
    rdx = v14916;

    // 0x1808e043e: mov rcx, rdx
    rcx = v14927;

    // 0x1808e0445: mov r11, rdx
    r11 = v14927;

    // 0x1808e0459: mov rdi, r13
    rdi = v14909;

    // 0x1808e045c: xor rdi, rsi
    rdi = v14956;

    // 0x1808e0463: mov rcx, rdi
    rcx = v14967;

    // 0x1808e046a: mov r8, rdi
    r8 = v14967;

    // 0x1808e048c: mov rsi, r8
    rsi = v15018;

    // 0x1808e048f: mov r9, qword ptr [rbp - 0x140]
    r9 = v14370;

    // 0x1808e0496: sub rsi, r9
    rsi = t238;

    // 0x1808e04a3: mov r8, r13
    r8 = v14909;

    // 0x1808e04a6: xor r8, rdi
    r8 = v15048;

    // 0x1808e04ad: mov rcx, r8
    rcx = v15059;

    // 0x1808e04b4: mov rdx, r8
    rdx = v15059;

    // 0x1808e04c8: add rax, rsi
    rax = t239;

    // 0x1808e04df: mov rdi, r13
    rdi = v14909;

    // 0x1808e04e2: xor rdi, rsi
    rdi = v15116;

    // 0x1808e04e9: mov rcx, rdi
    rcx = v15127;

    // 0x1808e04f0: mov r8, rdi
    r8 = v15127;

    // 0x1808e051e: or rdx, rcx
    rdx = v15158;

    // 0x1808e052e: xor r13, rsi
    r13 = v15201;

    // 0x1808e0535: mov rcx, r13
    rcx = v15210;

    // 0x1808e053c: mov rdi, r13
    rdi = v15210;

    // 0x1808e054d: mov r8, qword ptr [rbp - 0x158]
    r8 = v13745;

    // 0x1808e055a: mov r8, qword ptr [rbp - 0x80]
    r8 = v13760;

    // 0x1808e0590: mov r15, rsi
    r15 = v15290;

    // 0x1808e059d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11024;

    // 0x1808e05a4: xor rsi, rdx
    rsi = v15303;

    // 0x1808e05ab: mov rcx, rsi
    rcx = v15314;

    // 0x1808e05b2: mov rdi, rsi
    rdi = v15314;

    // 0x1808e05bc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14389;

    // 0x1808e05c3: sub rcx, rax
    rcx = v15343;

    // 0x1808e05d0: add rcx, r8
    rcx = t240;

    // 0x1808e05d3: mov r8, rcx
    r8 = v15355;

    // 0x1808e05eb: mov rcx, rdi
    rcx = v15376;

    // 0x1808e05ee: sub rcx, r9
    rcx = t241;

    // 0x1808e05f1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9711;

    // 0x1808e05f5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9713;

    // 0x1808e0603: mov r12, rdx
    r12 = v15415;

    // 0x1808e0606: sub rcx, rax
    rcx = v15396;

    // 0x1808e0609: sub rcx, r8
    rcx = v15423;

    // 0x1808e0616: add rdx, rcx
    rdx = t242;

    // 0x1808e0619: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14304;

    // 0x1808e061d: add rcx, qword ptr [rbp - 0x138]
    rcx = t243;

    // 0x1808e0624: add rcx, qword ptr [rbp - 0x150]
    rcx = v15451;

    // 0x1808e062b: add rcx, rax
    rcx = v15459;

    // 0x1808e062e: add rcx, r8
    rcx = v15467;

    // 0x1808e0631: mov rax, qword ptr [rbp - 0x30]
    rax = v11344;

    // 0x1808e063b: mov r13, rax
    r13 = v15485;

    // 0x1808e063e: add rcx, rdx
    rcx = v15475;

    // 0x1808e064f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9799;

    // 0x1808e065e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9786;

    // 0x1808e0692: or r11, rsi
    r11 = v15590;

    // 0x1808e0695: mov rdx, r8
    rdx = v15535;

    // 0x1808e0698: imul rdx, r11
    rdx = v15604;

    // 0x1808e069c: mov rsi, rdi
    rsi = v15523;

    // 0x1808e069f: imul rsi, r11
    rsi = v15610;

    // 0x1808e06c1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9825;

    // 0x1808e06d0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9812;

    // 0x1808e06da: imul rdx, r11
    rdx = v15672;

    // 0x1808e06de: imul rsi, r11
    rsi = v15660;

    // 0x1808e06f6: mov r14, qword ptr [rbp - 0xb0]
    r14 = v11520;

    // 0x1808e0713: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11653;

    // 0x1808e072e: mov rax, r14
    rax = v15726;

    // 0x1808e0739: mov r8, r14
    r8 = v15726;

    // 0x1808e076f: mov r9, r14
    r9 = v15726;

    // 0x1808e0776: mov r10, r14
    r10 = v15726;

    // 0x1808e07c2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14196;

    // 0x1808e07c6: or rsi, qword ptr [rbp - 0x88]
    rsi = v14153;

    // 0x1808e07cd: mov rax, qword ptr [rbp - 0xf0]
    rax = v9838;

    // 0x1808e07d4: sub rax, rcx
    rax = t244;

    // 0x1808e07db: mov rdx, r12
    rdx = v15421;

    // 0x1808e07de: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14342;

    // 0x1808e07e2: or rdx, rdi
    rdx = v16072;

    // 0x1808e07e5: or rdx, rsi
    rdx = v16042;

    // 0x1808e07e8: mov r8, rsi
    r8 = v16042;

    // 0x1808e07eb: or rdx, r15
    rdx = v16081;

    // 0x1808e07ee: or rdx, r13
    rdx = v16090;

    // 0x1808e07f1: imul rax, rdx
    rax = v16051;

    // 0x1808e07f5: add rax, rcx
    rax = t245;

    // 0x1808e07ff: mov rax, qword ptr [rbp - 0x180]
    rax = v9981;

    // 0x1808e0806: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9864;

    // 0x1808e080d: sub rax, rcx
    rax = t246;

    // 0x1808e0810: imul rax, rsi
    rax = v16131;

    // 0x1808e0814: add rax, rcx
    rax = t247;

    // 0x1808e0817: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9955;

    // 0x1808e081b: sub rcx, rax
    rcx = t248;

    // 0x1808e081e: mov rsi, r15
    rsi = v15301;

    // 0x1808e0821: mov rbx, r15
    rbx = v15301;

    // 0x1808e0824: or rsi, rdi
    rsi = v16072;

    // 0x1808e082b: mov r15, qword ptr [rbp - 0x170]
    r15 = v10463;

    // 0x1808e0832: mov r9, r15
    r9 = v16176;

    // 0x1808e0835: sub r9, rax
    r9 = t248;

    // 0x1808e0838: add rax, rsi
    rax = v16143;

    // 0x1808e083b: sub r9, rsi
    r9 = v16180;

    // 0x1808e0842: mov rcx, r13
    rcx = v15496;

    // 0x1808e0845: or rcx, r12
    rcx = v15421;

    // 0x1808e084c: add r9, rax
    r9 = v16188;

    // 0x1808e0856: mov rax, qword ptr [rbp - 0x178]
    rax = v10634;

    // 0x1808e085d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9877;

    // 0x1808e0861: sub rcx, rax
    rcx = v16249;

    // 0x1808e0864: mov r12, rdi
    r12 = v16072;

    // 0x1808e086a: mov rsi, r8
    rsi = v16088;

    // 0x1808e0874: mov rdi, rbx
    rdi = v16163;

    // 0x1808e0889: add r10, rax
    r10 = v16247;

    // 0x1808e088c: mov rax, qword ptr [rbp - 0x188]
    rax = v9890;

    // 0x1808e0893: mov r9, rax
    r9 = v16325;

    // 0x1808e0896: sub r9, r14
    r9 = v16327;

    // 0x1808e0899: mov r8, r9
    r8 = v16329;

    // 0x1808e08a0: mov rsi, r14
    rsi = v15726;

    // 0x1808e08a3: add rsi, r8
    rsi = v16339;

    // 0x1808e08b4: sub rax, rsi
    rax = v16355;

    // 0x1808e08bb: add rsi, rax
    rsi = v16367;

    // 0x1808e08be: add rax, r8
    rax = v16339;

    // 0x1808e08c1: sub r9, rax
    r9 = v16329;

    // 0x1808e08c4: mov rax, qword ptr [rbp - 0x68]
    rax = v9851;

    // 0x1808e08c8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v11360;

    // 0x1808e08cf: sub rax, rcx
    rax = v16395;

    // 0x1808e08d2: imul rax, rdx
    rax = v16399;

    // 0x1808e08d6: add rax, rcx
    rax = v16407;

    // 0x1808e08dd: mov r8, rbx
    r8 = v16163;

    // 0x1808e08f2: mov rax, rcx
    rax = v16397;

    // 0x1808e0906: mov r12, rax
    r12 = v16484;

    // 0x1808e090d: or rbx, r12
    rbx = v16451;

    // 0x1808e0937: or rbx, r12
    rbx = v16555;

    // 0x1808e093e: sub rbx, rsi
    rbx = v16569;

    // 0x1808e0945: sub rbx, r8
    rbx = v16573;

    // 0x1808e0948: sub r9, r8
    r9 = v16387;

    // 0x1808e094b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15421;

    // 0x1808e0953: add rax, rbx
    rax = v16601;

    // 0x1808e0956: sub r9, rbx
    r9 = v16591;

    // 0x1808e0959: mov r14, qword ptr [rbp - 0x30]
    r14 = v15496;

    // 0x1808e0961: add r9, rax
    r9 = v16605;

    // 0x1808e0964: mov rax, qword ptr [rbp - 0xf8]
    rax = v9903;

    // 0x1808e096b: sub rax, r15
    rax = v16635;

    // 0x1808e0972: add rax, r15
    rax = v16176;

    // 0x1808e0990: mov r15, qword ptr [rbp - 0x100]
    r15 = v9916;

    // 0x1808e09a1: or rbx, rdi
    rbx = v16689;

    // 0x1808e09a4: mov rdi, rbx
    rdi = v16696;

    // 0x1808e09b5: mov rax, rdi
    rax = v16705;

    // 0x1808e09bc: add rax, rsi
    rax = v16683;

    // 0x1808e09c3: mov rdx, r15
    rdx = v16681;

    // 0x1808e09e2: mov rsi, r15
    rsi = v16681;

    // 0x1808e09e9: add rdx, rdi
    rdx = v16747;

    // 0x1808e09ec: add rsi, rdi
    rsi = v16725;

    // 0x1808e09f3: add rax, rdx
    rax = v16777;

    // 0x1808e09f6: sub rsi, rdx
    rsi = v16769;

    // 0x1808e09f9: mov rcx, r14
    rcx = v16621;

    // 0x1808e0a00: add rsi, rax
    rsi = v16781;

    // 0x1808e0a18: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v9942;

    // 0x1808e0a2c: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v9929;

    // 0x1808e0a4a: imul rsi, r11
    rsi = v16855;

    // 0x1808e0a51: adc rdi, rdx
    rdi = v16841;

    // 0x1808e0a72: mov r13, qword ptr [rbp - 0x198]
    r13 = v9994;

    // 0x1808e0a79: mov rax, qword ptr [rbp - 0x70]
    rax = v9955;

    // 0x1808e0a7d: sub r13, rax
    r13 = v16926;

    // 0x1808e0a84: add r13, rax
    r13 = v16928;

    // 0x1808e0a94: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9968;

    // 0x1808e0aad: mov rdi, rbx
    rdi = v16965;

    // 0x1808e0ab4: add rdi, rax
    rdi = v16961;

    // 0x1808e0abd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11520;

    // 0x1808e0ac9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11653;

    // 0x1808e0aed: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11751;

    // 0x1808e0b08: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11715;

    // 0x1808e0b2b: mov rax, qword ptr [rbp - 0x128]
    rax = v11890;

    // 0x1808e0b61: mov rax, qword ptr [rbp - 0x28]
    rax = v15498;

    // 0x1808e0b65: lea rax, [r8 + rax + 0x524c0]
    rax = t249;

    // 0x1808e0b71: mov r11, qword ptr [rbp - 0x190]
    r11 = v9500;

    // 0x1808e0b7b: mov rax, qword ptr [rbp - 0xd0]
    rax = v15616;

    // 0x1808e0b86: mov rax, qword ptr [rbp - 0xd8]
    rax = v15635;

    // 0x1808e0b91: mov rax, qword ptr [rbp - 0xe0]
    rax = v15688;

    // 0x1808e0b9c: mov rax, qword ptr [rbp - 0xe8]
    rax = v15707;

    // 0x1808e0ba7: mov rax, qword ptr [rbp - 0xf0]
    rax = v16108;

    // 0x1808e0bb2: mov rax, qword ptr [rbp - 0x68]
    rax = v16411;

    // 0x1808e0bbd: mov rax, qword ptr [rbp - 0xa8]
    rax = v16228;

    // 0x1808e0bd9: mov rax, qword ptr [rbp - 0xf8]
    rax = v16649;

    // 0x1808e0be7: mov rax, qword ptr [rbp - 0x100]
    rax = v16803;

    // 0x1808e0bfc: mov rax, qword ptr [rbp - 0x50]
    rax = v16897;

    // 0x1808e0c0e: mov r13, r11
    r13 = v17232;

    // 0x1808e0c11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11870;

    // 0x1808e0c46: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9968;

    // 0x1808e0c4d: mov rcx, rsi
    rcx = v17476;

    // 0x1808e0c65: mov rcx, rsi
    rcx = v17476;

    // 0x1808e0c6c: add rax, rbx
    rax = v17492;

    // 0x1808e0c6f: add rcx, rbx
    rcx = v17472;

    // 0x1808e0c72: mov r15, qword ptr [rbp - 0x48]
    r15 = v15421;

    // 0x1808e0c7a: add rdi, rax
    rdi = v17520;

    // 0x1808e0c7d: sub rcx, rax
    rcx = v17510;

    // 0x1808e0c80: mov r12, qword ptr [rbp - 0x30]
    r12 = v15496;

    // 0x1808e0c88: add rcx, rdi
    rcx = v17524;

    // 0x1808e0c9c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13864;

    // 0x1808e0ca3: imul rax, rbx
    rax = t250;

    // 0x1808e0cb1: add rcx, rax
    rcx = t251;

    // 0x1808e0cb4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v17575;

    // 0x1808e0cb9: sub rax, rcx
    rax = t252;

    // 0x1808e0cc6: lea rsi, [rax + rdx]
    rsi = t253;

    // 0x1808e0ccf: sub rax, rsi
    rax = v17587;

    // 0x1808e0cd2: lea rdi, [rax + r8]
    rdi = t254;

    // 0x1808e0cd6: mov r9, qword ptr [rbp - 0x80]
    r9 = v16163;

    // 0x1808e0cec: mov r11, qword ptr [rbp - 0x138]
    r11 = v9605;

    // 0x1808e0d0a: add r10, r9
    r10 = v17651;

    // 0x1808e0d14: mov r10, qword ptr [rbp - 0x98]
    r10 = v15018;

    // 0x1808e0d1b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v15376;

    // 0x1808e0d35: mov r11, r10
    r11 = v17700;

    // 0x1808e0d49: add r10, r9
    r10 = v17712;

    // 0x1808e0d5d: imul r9, rbx
    r9 = t255;

    // 0x1808e0d61: sub rax, rdi
    rax = v17603;

    // 0x1808e0d64: add rdx, rax
    rdx = t256;

    // 0x1808e0d6b: sub rax, rdx
    rax = v17749;

    // 0x1808e0d6e: add rax, r8
    rax = t257;

    // 0x1808e0d75: add r9, qword ptr [rbp - 0xc0]
    r9 = t258;

    // 0x1808e0d7c: add r9, rcx
    r9 = t259;

    // 0x1808e0d7f: add r9, rsi
    r9 = v17797;

    // 0x1808e0d82: add r9, rdi
    r9 = v17805;

    // 0x1808e0d85: add r9, rdx
    r9 = v17813;

    // 0x1808e0d88: add r9, rax
    r9 = v17821;

    // 0x1808e0d95: add rax, r9
    rax = t260;

    // 0x1808e0d98: add rax, qword ptr [rbp - 0x20]
    rax = t261;

    // 0x1808e0d9c: mov r12, r13
    r12 = v17419;

    // 0x1808e0da6: pop rbp
    rbp = v8684;

    // 0x1803c8155: mov rsp, r12
    rsp = v17855;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7237;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17297;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17310;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v17323;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16317;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7841;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v16627;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v17358;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v17371;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16942;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v17546;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c8165: ret
    rsp = 0x7fff001ff360;

    // 0x1803b1eb1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1eb6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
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
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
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
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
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
    *(uint8_t*)0x7fff001fef0f = t311;
    *(uint8_t*)0x7fff001fef0e = t312;
    *(uint8_t*)0x7fff001fef0d = t313;
    *(uint8_t*)0x7fff001fef0c = t314;
    *(uint8_t*)0x7fff001fef0b = t315;
    *(uint8_t*)0x7fff001fef0a = t316;
    *(uint8_t*)0x7fff001fef09 = t317;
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
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef7f = t332;
    *(uint8_t*)0x7fff001fef7e = t333;
    *(uint8_t*)0x7fff001fef7d = t334;
    *(uint8_t*)0x7fff001fef7c = t335;
    *(uint8_t*)0x7fff001fef7b = t336;
    *(uint8_t*)0x7fff001fef7a = t337;
    *(uint8_t*)0x7fff001fef79 = t338;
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
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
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

    // 0x1803b1ec0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ca5024: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ca5035: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181721013: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181721022: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe2;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0xf6;
    *(uint8_t*)0x7fff001fed8c = 0x16;
    *(uint8_t*)0x7fff001fed8b = 0x63;
    *(uint8_t*)0x7fff001fed8a = 0xf4;
    *(uint8_t*)0x7fff001fed89 = 0xf7;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x18172102e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t346;
    *(uint8_t*)0x7fff001fedc6 = t347;
    *(uint8_t*)0x7fff001fedc5 = t348;
    *(uint8_t*)0x7fff001fedc4 = t349;
    *(uint8_t*)0x7fff001fedc3 = t350;
    *(uint8_t*)0x7fff001fedc2 = t351;
    *(uint8_t*)0x7fff001fedc1 = t352;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x181721037: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t353;
    *(uint8_t*)0x7fff001fecee = t354;
    *(uint8_t*)0x7fff001feced = t355;
    *(uint8_t*)0x7fff001fecec = t356;
    *(uint8_t*)0x7fff001feceb = t357;
    *(uint8_t*)0x7fff001fecea = t358;
    *(uint8_t*)0x7fff001fece9 = t359;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x181721043: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v2831;

    // 0x181721073: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdca5a5919b42614e;

    // 0x18172109c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2906;

    // 0x1817210aa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2874;

    // 0x1817210b9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2952;

    // 0x1817210c5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2965;

    // 0x1817210d1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2978;

    // 0x1817210e0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v2991;

    // 0x1817210ec: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t367;
    *(uint8_t*)0x7fff001fecbe = t368;
    *(uint8_t*)0x7fff001fecbd = t369;
    *(uint8_t*)0x7fff001fecbc = t370;
    *(uint8_t*)0x7fff001fecbb = t371;
    *(uint8_t*)0x7fff001fecba = t372;
    *(uint8_t*)0x7fff001fecb9 = t373;
    *(uint64_t*)0x7fff001fecb8 = v3004;

    // 0x181721103: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t374;
    *(uint8_t*)0x7fff001fecae = t375;
    *(uint8_t*)0x7fff001fecad = t376;
    *(uint8_t*)0x7fff001fecac = t377;
    *(uint8_t*)0x7fff001fecab = t378;
    *(uint8_t*)0x7fff001fecaa = t379;
    *(uint8_t*)0x7fff001feca9 = t380;
    *(uint64_t*)0x7fff001feca8 = v3019;

    // 0x181721112: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v3032;

    // 0x181721121: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t381;
    *(uint8_t*)0x7fff001fec9e = t382;
    *(uint8_t*)0x7fff001fec9d = t383;
    *(uint8_t*)0x7fff001fec9c = t384;
    *(uint8_t*)0x7fff001fec9b = t385;
    *(uint8_t*)0x7fff001fec9a = t386;
    *(uint8_t*)0x7fff001fec99 = t387;
    *(uint64_t*)0x7fff001fec98 = v3045;

    // 0x181721130: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t388;
    *(uint8_t*)0x7fff001fec96 = t389;
    *(uint8_t*)0x7fff001fec95 = t390;
    *(uint8_t*)0x7fff001fec94 = t391;
    *(uint8_t*)0x7fff001fec93 = t392;
    *(uint8_t*)0x7fff001fec92 = t393;
    *(uint8_t*)0x7fff001fec91 = t394;
    *(uint64_t*)0x7fff001fec90 = v3058;

    // 0x18172113f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3071;

    // 0x18172114e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3084;

    // 0x18172115d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x181721169: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t395;
    *(uint8_t*)0x7fff001fec7e = t396;
    *(uint8_t*)0x7fff001fec7d = t397;
    *(uint8_t*)0x7fff001fec7c = t398;
    *(uint8_t*)0x7fff001fec7b = t399;
    *(uint8_t*)0x7fff001fec7a = t400;
    *(uint8_t*)0x7fff001fec79 = t401;
    *(uint64_t*)0x7fff001fec78 = v3110;

    // 0x181721178: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3123;

    // 0x181721238: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3297;

    // 0x181721277: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3361;

    // 0x1817212b6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3425;

    // 0x1817212f5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3489;

    // 0x181721334: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3553;

    // 0x181721368: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x1817213a3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa14b603e25e19c4d;

    // 0x1817213aa: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3688;

    // 0x1817213be: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa14b603e25e19c4e;

    // 0x1817213c5: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3718;

    // 0x1817213d3: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t402;
    *(uint8_t*)0x7fff001fedde = t403;
    *(uint8_t*)0x7fff001feddd = t404;
    *(uint8_t*)0x7fff001feddc = t405;
    *(uint8_t*)0x7fff001feddb = t406;
    *(uint8_t*)0x7fff001fedda = t407;
    *(uint8_t*)0x7fff001fedd9 = t408;
    *(uint64_t*)0x7fff001fedd8 = v3017;

    // 0x1817213e8: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t409;
    *(uint8_t*)0x7fff001fee1e = t410;
    *(uint8_t*)0x7fff001fee1d = t411;
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint8_t*)0x7fff001fee1b = t413;
    *(uint8_t*)0x7fff001fee1a = t414;
    *(uint8_t*)0x7fff001fee19 = t415;
    *(uint64_t*)0x7fff001fee18 = v3762;

    // 0x1817213ec: cmp r15, rdx
    *(bytes<0>*)<sym> = t416;

    // 0x1817213ef: adc r14d, 0
    *(bytes<0>*)<sym> = t417;

    // 0x181721423: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x44;
    *(uint8_t*)0x7fff001fedee = 0xe8;
    *(uint8_t*)0x7fff001feded = 0x5;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0xd0;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0xc3;
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x181721427: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8373227c328a8084;

    // 0x18172142e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3880;

    // 0x181721443: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3895;

    // 0x181721493: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3993;

    // 0x1817214cb: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3962;

    // 0x1817214d5: cmp rax, rdi
    *(bytes<0>*)<sym> = v4079;

    // 0x1817214db: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181721510: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x181721610: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4511;

    // 0x18172161a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4524;

    // 0x181721636: cmp rax, rcx
    *(bytes<0>*)<sym> = v4548;

    // 0x18172163d: adc ecx, 0
    *(bytes<0>*)<sym> = t418;

    // 0x181721698: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4689;

    // 0x1817216ab: cmp rax, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817217ed: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5071;

    // 0x181721803: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5095;

    // 0x18172184c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x725c4742278deece;

    // 0x1817218be: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5322;

    // 0x1817218cf: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5252;

    // 0x1817218e7: cmp rdi, rax
    *(bytes<0>*)<sym> = t419;

    // 0x18172192b: cmp rdi, rax
    *(bytes<0>*)<sym> = t420;

    // 0x181721932: mov byte ptr [rbp - 9], r9b
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee27 = t421;

    // 0x181721972: cmp r11, rax
    *(bytes<0>*)<sym> = t422;

    // 0x181721979: mov byte ptr [rbp - 7], r8b
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint8_t*)0x7fff001fee29 = t423;

    // 0x1817219ac: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t424;
    *(uint8_t*)0x7fff001fed36 = t425;
    *(uint8_t*)0x7fff001fed35 = t426;
    *(uint8_t*)0x7fff001fed34 = t427;
    *(uint8_t*)0x7fff001fed33 = t428;
    *(uint8_t*)0x7fff001fed32 = t429;
    *(uint8_t*)0x7fff001fed31 = t430;
    *(uint64_t*)0x7fff001fed30 = v5589;

    // 0x181721a33: movzx ecx, r9b
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x181721a3a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5759;

    // 0x181721a52: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t433;
    *(uint8_t*)0x7fff001fed4e = t434;
    *(uint8_t*)0x7fff001fed4d = t435;
    *(uint8_t*)0x7fff001fed4c = t436;
    *(uint8_t*)0x7fff001fed4b = t437;
    *(uint8_t*)0x7fff001fed4a = t438;
    *(uint8_t*)0x7fff001fed49 = t439;
    *(uint64_t*)0x7fff001fed48 = v5790;

    // 0x181721a5d: mov byte ptr [rbp - 6], r8b
    *(uint8_t*)0x7fff001fee2a = t440;
    *(uint8_t*)0x7fff001fee2a = t440;

    // 0x181721a9d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t441;
    *(uint8_t*)0x7fff001fed56 = t442;
    *(uint8_t*)0x7fff001fed55 = t443;
    *(uint8_t*)0x7fff001fed54 = t444;
    *(uint8_t*)0x7fff001fed53 = t445;
    *(uint8_t*)0x7fff001fed52 = t446;
    *(uint8_t*)0x7fff001fed51 = t447;
    *(uint64_t*)0x7fff001fed50 = v5874;

    // 0x181721aa7: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t448;
    *(uint8_t*)0x7fff001fee2b = t448;

    // 0x181721ae5: cmp r15, rax
    *(bytes<0>*)<sym> = t449;

    // 0x181721af1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5980;

    // 0x181721afc: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t450;
    *(uint8_t*)0x7fff001fee2c = t450;

    // 0x181721b5e: movzx ecx, bl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x181721b67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6122;

    // 0x181721b8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6170;

    // 0x181721b9b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6188;

    // 0x181721bde: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6263;

    // 0x181721be9: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181721c33: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6370;

    // 0x181721c41: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x181721c70: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x80;
    *(uint8_t*)0x7fff001fed46 = 0x66;
    *(uint8_t*)0x7fff001fed45 = 0x9;
    *(uint8_t*)0x7fff001fed44 = 0xb7;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0xc5;
    *(uint8_t*)0x7fff001fed41 = 0x26;
    *(uint64_t*)0x7fff001fed40 = v6448;

    // 0x181721cef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6600;

    // 0x181721d1e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6655;

    // 0x181721d36: cmp rbx, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x181721d39: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t454;
    *(uint8_t*)0x7fff001fee2e = t454;

    // 0x181721d76: cmp rbx, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x181721d79: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2f = t456;

    // 0x181721db6: cmp rbx, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x181721df0: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6879;

    // 0x181721e25: mov ecx, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x181721e31: movzx r15d, cl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x181721e3f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6993;

    // 0x181721e53: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x39;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0xd2;
    *(uint8_t*)0x7fff001fee04 = 0x8d;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0xc5;
    *(uint8_t*)0x7fff001fee01 = 0xe0;
    *(uint64_t*)0x7fff001fee00 = v7027;

    // 0x181721e8c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7103;

    // 0x181721ef4: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7058;

    // 0x181721f2e: movzx edx, bl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x181721f4c: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x181721f99: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7462;

    // 0x181721fdc: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7540;

    // 0x181721fff: and edi, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x18172206a: or edi, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x18172207f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0xd2;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0xc5;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v7702;

    // 0x181722087: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7715;

    // 0x18172208c: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t467;
    *(uint8_t*)0x7fff001fee7e = t468;
    *(uint8_t*)0x7fff001fee7d = t469;
    *(uint8_t*)0x7fff001fee7c = t470;
    *(uint8_t*)0x7fff001fee7b = t471;
    *(uint8_t*)0x7fff001fee7a = t472;
    *(uint8_t*)0x7fff001fee79 = t473;
    *(uint64_t*)0x7fff001fee78 = v7237;

    // 0x181722095: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7739;

    // 0x18172209a: mov qword ptr [r12 + 0x60], r11
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7481;

    // 0x1817220a3: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7763;

    // 0x1817220a8: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7559;

    // 0x1817220ad: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t474;
    *(uint8_t*)0x7fff001feec6 = t475;
    *(uint8_t*)0x7fff001feec5 = t476;
    *(uint8_t*)0x7fff001feec4 = t477;
    *(uint8_t*)0x7fff001feec3 = t478;
    *(uint8_t*)0x7fff001feec2 = t479;
    *(uint8_t*)0x7fff001feec1 = t480;
    *(uint64_t*)0x7fff001feec0 = v7636;

    // 0x1817220b5: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7656;

    // 0x1817220c7: and eax, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1817220da: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t482;
    *(uint8_t*)0x7fff001fef0e = t483;
    *(uint8_t*)0x7fff001fef0d = t484;
    *(uint8_t*)0x7fff001fef0c = t485;
    *(uint8_t*)0x7fff001fef0b = t486;
    *(uint8_t*)0x7fff001fef0a = t487;
    *(uint8_t*)0x7fff001fef09 = t488;
    *(uint64_t*)0x7fff001fef08 = v7841;

    // 0x1817220fa: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7876;

    // 0x18172211a: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7911;

    // 0x18172213a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7946;

    // 0x181722196: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7989;

    // 0x18172219e: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8038;

    // 0x1817221a6: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8046;

    // 0x1817221c7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8099;

    // 0x1817221e7: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8134;

    // 0x181722220: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8179;

    // 0x18172231a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8435;

    // 0x181722335: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8472;

    // 0x181722344: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v8491;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8688;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t489;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v7850;
    *(uint8_t*)0x7fff001ff266 = v7851;
    *(uint8_t*)0x7fff001ff265 = v7852;
    *(uint8_t*)0x7fff001ff264 = v7853;
    *(uint8_t*)0x7fff001ff263 = v7854;
    *(uint8_t*)0x7fff001ff262 = v7855;
    *(uint8_t*)0x7fff001ff261 = v7856;
    *(uint8_t*)0x7fff001ff260 = v7857;
    *(uint8_t*)0x7fff001ff25f = v2401;
    *(uint8_t*)0x7fff001ff25e = v2402;
    *(uint8_t*)0x7fff001ff25d = v2403;
    *(uint8_t*)0x7fff001ff25c = v2404;
    *(uint8_t*)0x7fff001ff25b = v2405;
    *(uint8_t*)0x7fff001ff25a = v2406;
    *(uint8_t*)0x7fff001ff259 = v2407;
    *(uint128_t*)0x7fff001ff258 = v9104;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t490;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v2365;
    *(uint8_t*)0x7fff001ff246 = v2366;
    *(uint8_t*)0x7fff001ff245 = v2367;
    *(uint8_t*)0x7fff001ff244 = v2368;
    *(uint8_t*)0x7fff001ff243 = v2369;
    *(uint8_t*)0x7fff001ff242 = v2370;
    *(uint8_t*)0x7fff001ff241 = v2371;
    *(uint8_t*)0x7fff001ff240 = v2372;
    *(uint8_t*)0x7fff001ff23f = v2346;
    *(uint8_t*)0x7fff001ff23e = v2347;
    *(uint8_t*)0x7fff001ff23d = v2348;
    *(uint8_t*)0x7fff001ff23c = v2349;
    *(uint8_t*)0x7fff001ff23b = v2350;
    *(uint8_t*)0x7fff001ff23a = v2351;
    *(uint8_t*)0x7fff001ff239 = v2352;
    *(uint128_t*)0x7fff001ff238 = v9165;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t491;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff227 = v2316;
    *(uint8_t*)0x7fff001ff226 = v2317;
    *(uint8_t*)0x7fff001ff225 = v2318;
    *(uint8_t*)0x7fff001ff224 = v2319;
    *(uint8_t*)0x7fff001ff223 = v2320;
    *(uint8_t*)0x7fff001ff222 = v2321;
    *(uint8_t*)0x7fff001ff221 = v2322;
    *(uint8_t*)0x7fff001ff220 = v2323;
    *(uint8_t*)0x7fff001ff21f = v7788;
    *(uint8_t*)0x7fff001ff21e = v7789;
    *(uint8_t*)0x7fff001ff21d = v7790;
    *(uint8_t*)0x7fff001ff21c = v7791;
    *(uint8_t*)0x7fff001ff21b = v7792;
    *(uint8_t*)0x7fff001ff21a = v7793;
    *(uint8_t*)0x7fff001ff219 = v7794;
    *(uint128_t*)0x7fff001ff218 = v9226;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t492;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2294;
    *(uint8_t*)0x7fff001ff216 = v2295;
    *(uint8_t*)0x7fff001ff215 = v2296;
    *(uint8_t*)0x7fff001ff214 = v2297;
    *(uint8_t*)0x7fff001ff213 = v2298;
    *(uint8_t*)0x7fff001ff212 = v2299;
    *(uint8_t*)0x7fff001ff211 = v2300;
    *(uint8_t*)0x7fff001ff20f = v7777;
    *(uint8_t*)0x7fff001ff20e = v7778;
    *(uint8_t*)0x7fff001ff20d = v7779;
    *(uint8_t*)0x7fff001ff20c = v7780;
    *(uint8_t*)0x7fff001ff20b = v7781;
    *(uint8_t*)0x7fff001ff20a = v7782;
    *(uint8_t*)0x7fff001ff209 = v7783;
    *(uint128_t*)0x7fff001ff208 = v9257;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x1;
    *(uint8_t*)0x7fff001ff1eb = 0x7f;
    *(uint8_t*)0x7fff001ff1ea = 0xff;
    *(uint8_t*)0x7fff001ff1e9 = 0xb6;
    *(uint128_t*)0x7fff001ff1e8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t493;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v7729;
    *(uint8_t*)0x7fff001ff1d6 = v7730;
    *(uint8_t*)0x7fff001ff1d5 = v7731;
    *(uint8_t*)0x7fff001ff1d4 = v7732;
    *(uint8_t*)0x7fff001ff1d3 = v7733;
    *(uint8_t*)0x7fff001ff1d2 = v7734;
    *(uint8_t*)0x7fff001ff1d1 = v7735;
    *(uint8_t*)0x7fff001ff1d0 = v7736;
    *(uint8_t*)0x7fff001ff1cf = v2146;
    *(uint8_t*)0x7fff001ff1ce = v2147;
    *(uint8_t*)0x7fff001ff1cd = v2148;
    *(uint8_t*)0x7fff001ff1cc = v2149;
    *(uint8_t*)0x7fff001ff1cb = v2150;
    *(uint8_t*)0x7fff001ff1ca = v2151;
    *(uint8_t*)0x7fff001ff1c9 = v2152;
    *(uint128_t*)0x7fff001ff1c8 = v9378;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x2;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x397dd28db0c5e0b9;

    // 0x181519b49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff198 = v9523;

    // 0x181519b5a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff338 = v9544;

    // 0x1808df442: push rbp
    *(uint8_t*)0x7fff001ff187 = t494;
    *(uint8_t*)0x7fff001ff186 = t495;
    *(uint8_t*)0x7fff001ff185 = t496;
    *(uint8_t*)0x7fff001ff184 = t497;
    *(uint8_t*)0x7fff001ff183 = t498;
    *(uint8_t*)0x7fff001ff182 = t499;
    *(uint8_t*)0x7fff001ff181 = t500;
    *(uint64_t*)0x7fff001ff180 = v8684;

    // 0x1808df451: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001ff04f = 0x48;
    *(uint8_t*)0x7fff001ff04e = 0xe4;
    *(uint8_t*)0x7fff001ff04d = 0x8a;
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0xc9;
    *(uint8_t*)0x7fff001ff04a = 0x2d;
    *(uint8_t*)0x7fff001ff049 = 0xce;
    *(uint64_t*)0x7fff001ff048 = v9605;

    // 0x1808df45d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001ff0e8 = v9618;

    // 0x1808df476: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf6a34be1a5adb73b;

    // 0x1808df479: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff17e = 0x1;

    // 0x1808df487: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa108405b9d28f4d1;

    // 0x1808df48a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff17f = 0x1;

    // 0x1808df498: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf6a34be1a5adb73c;

    // 0x1808df4ac: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x230d8b47f4092afc;

    // 0x1808df4c0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa108405b9d28f4d2;

    // 0x1808df4e2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001ff160 = v9711;

    // 0x1808df50c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x1;
    *(uint8_t*)0x7fff001ff0c3 = 0x7f;
    *(uint8_t*)0x7fff001ff0c2 = 0xff;
    *(uint8_t*)0x7fff001ff0c1 = 0xb6;
    *(uint64_t*)0x7fff001ff0c0 = v9773;

    // 0x1808df518: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001ff0a8 = v9786;

    // 0x1808df524: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001ff0b0 = v9799;

    // 0x1808df530: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001ff098 = v9812;

    // 0x1808df53c: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001ff0a0 = v9825;

    // 0x1808df548: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001ff097 = t501;
    *(uint8_t*)0x7fff001ff096 = t502;
    *(uint8_t*)0x7fff001ff095 = t503;
    *(uint8_t*)0x7fff001ff094 = t504;
    *(uint8_t*)0x7fff001ff093 = t505;
    *(uint8_t*)0x7fff001ff092 = t506;
    *(uint8_t*)0x7fff001ff091 = t507;
    *(uint64_t*)0x7fff001ff090 = v9838;

    // 0x1808df557: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff11f = t508;
    *(uint8_t*)0x7fff001ff11e = t509;
    *(uint8_t*)0x7fff001ff11d = t510;
    *(uint8_t*)0x7fff001ff11c = t511;
    *(uint8_t*)0x7fff001ff11b = t512;
    *(uint8_t*)0x7fff001ff11a = t513;
    *(uint8_t*)0x7fff001ff119 = t514;
    *(uint64_t*)0x7fff001ff118 = v9851;

    // 0x1808df563: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001ff0df = t515;
    *(uint8_t*)0x7fff001ff0de = t516;
    *(uint8_t*)0x7fff001ff0dd = t517;
    *(uint8_t*)0x7fff001ff0dc = t518;
    *(uint8_t*)0x7fff001ff0db = t519;
    *(uint8_t*)0x7fff001ff0da = t520;
    *(uint8_t*)0x7fff001ff0d9 = t521;
    *(uint64_t*)0x7fff001ff0d8 = v9864;

    // 0x1808df572: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001ff130 = v9877;

    // 0x1808df57e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v9890;

    // 0x1808df58d: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001ff088 = v9903;

    // 0x1808df59c: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001ff080 = v9916;

    // 0x1808df5ab: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9929;

    // 0x1808df5ba: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v9942;

    // 0x1808df5c9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v9955;

    // 0x1808df5d5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v9968;

    // 0x1808df5e4: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v9981;

    // 0x1808df5ff: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001ff148 = v10005;

    // 0x1808df629: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9994;

    // 0x1808df636: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df653: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df683: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v9715;

    // 0x1808df68a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001ff168 = v9713;

    // 0x1808df6cb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x48;

    // 0x1808df6e3: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df70e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001ff140 = v9692;

    // 0x1808df73d: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df757: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df77b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001ff158 = v10571;

    // 0x1808df7b9: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v10463;

    // 0x1808df7ca: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v10634;

    // 0x1808df7d7: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df7df: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df7ef: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf1;
    *(uint64_t*)0x7fff001feff0 = v9500;

    // 0x1808df81b: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df825: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df83c: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df8d9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df8e1: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x1;
    *(uint32_t*)0x7fff001ff074 = 0x1;

    // 0x1808df8f4: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001ff0e0 = v11024;

    // 0x1808df91d: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001ff027 = 0xcf;
    *(uint8_t*)0x7fff001ff026 = 0x5f;
    *(uint8_t*)0x7fff001ff025 = 0x76;
    *(uint8_t*)0x7fff001ff024 = 0x9f;
    *(uint8_t*)0x7fff001ff023 = 0x5c;
    *(uint8_t*)0x7fff001ff022 = 0x39;
    *(uint8_t*)0x7fff001ff021 = 0xbd;
    *(uint64_t*)0x7fff001ff020 = v11084;

    // 0x1808df930: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df939: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x1;
    *(uint32_t*)0x7fff001ff078 = 0x1;

    // 0x1808df97f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df985: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x1;
    *(uint32_t*)0x7fff001ff07c = 0x1;

    // 0x1808df9ad: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v11360;

    // 0x1808dfa19: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001ff150 = v11344;

    // 0x1808dfa6c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v11555;

    // 0x1808dfa95: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint32_t*)0x7fff001ff128 = 0x0;

    // 0x1808dfaa8: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x9e;
    *(uint32_t*)0x7fff001ff12c = 0x9e;

    // 0x1808dfaae: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v11653;

    // 0x1808dfae2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v11715;

    // 0x1808dfae8: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint32_t*)0x7fff001ff124 = 0x0;

    // 0x1808dfaf2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v11751;

    // 0x1808dfb04: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb0d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb45: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v11870;

    // 0x1808dfb56: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v11890;

    // 0x1808dfb67: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb78: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb85: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb92: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfc07: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001ff0f0 = v12142;

    // 0x1808dfc0e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v11520;

    // 0x1808dfc5c: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfc64: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfca0: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcb0: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcbc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcca: mov qword ptr [rcx + r9], rbx
    *(uint64_t*)0x7fff001ff060 = v12074;

    // 0x1808dfcd6: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfd09: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001ff0f8 = v12501;

    // 0x1808dfd9f: cmp eax, edx
    *(bytes<0>*)<sym> = 0x13c958;

    // 0x1808dfda8: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffec3601;

    // 0x1808dfdd4: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0xffec36a8;

    // 0x1808dfded: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfe17: cmp edx, 0x3ffe4c
    *(bytes<0>*)<sym> = 0xffc001b4;

    // 0x1808dfe26: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfffffe4c;

    // 0x1808dfe3a: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe4c;

    // 0x1808dfef3: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dff03: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dff1e: mov qword ptr [r9 + rdx], r10
    *(uint64_t*)0x7fff001ff060 = v13225;

    // 0x1808dff28: cmp eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0xa05b4;

    // 0x1808dff53: mov qword ptr [rbx + rdx], r13
    *(uint64_t*)0x7fff001ff060 = v12989;

    // 0x1808dff57: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0xa0;
    *(uint8_t*)0x7fff001ff061 = 0xb6;
    *(uint64_t*)0x7fff001ff060 = v13309;

    // 0x1808e00db: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v13745;

    // 0x1808e00e6: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001ff100 = v13760;

    // 0x1808e012c: cmp r9, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x1808e0137: and ecx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x1808e013c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff0f7 = t524;
    *(uint8_t*)0x7fff001ff0f6 = t525;
    *(uint8_t*)0x7fff001ff0f5 = t526;
    *(uint8_t*)0x7fff001ff0f4 = t527;
    *(uint8_t*)0x7fff001ff0f3 = t528;
    *(uint8_t*)0x7fff001ff0f2 = t529;
    *(uint8_t*)0x7fff001ff0f1 = t530;
    *(uint64_t*)0x7fff001ff0f0 = v13864;

    // 0x1808e023b: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v14153;

    // 0x1808e0264: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v14196;

    // 0x1808e02b1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff15f = t531;
    *(uint8_t*)0x7fff001ff15e = t532;
    *(uint8_t*)0x7fff001ff15d = t533;
    *(uint8_t*)0x7fff001ff15c = t534;
    *(uint8_t*)0x7fff001ff15b = t535;
    *(uint8_t*)0x7fff001ff15a = t536;
    *(uint8_t*)0x7fff001ff159 = t537;
    *(uint64_t*)0x7fff001ff158 = v14304;

    // 0x1808e02cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v14342;

    // 0x1808e02d3: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v14355;

    // 0x1808e02dd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001ff047 = t538;
    *(uint8_t*)0x7fff001ff046 = t539;
    *(uint8_t*)0x7fff001ff045 = t540;
    *(uint8_t*)0x7fff001ff044 = t541;
    *(uint8_t*)0x7fff001ff043 = t542;
    *(uint8_t*)0x7fff001ff042 = t543;
    *(uint8_t*)0x7fff001ff041 = t544;
    *(uint64_t*)0x7fff001ff040 = v14370;

    // 0x1808e02e7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001ff03f = t545;
    *(uint8_t*)0x7fff001ff03e = t546;
    *(uint8_t*)0x7fff001ff03d = t547;
    *(uint8_t*)0x7fff001ff03c = t548;
    *(uint8_t*)0x7fff001ff03b = t549;
    *(uint8_t*)0x7fff001ff03a = t550;
    *(uint8_t*)0x7fff001ff039 = t551;
    *(uint64_t*)0x7fff001ff038 = v14389;

    // 0x1808e032c: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0339: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0371: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e038a: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0398: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e03e5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e03fb: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e040a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0485: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001ff0ef = 0xf1;
    *(uint8_t*)0x7fff001ff0ee = 0xfe;
    *(uint8_t*)0x7fff001ff0ed = 0x72;
    *(uint8_t*)0x7fff001ff0ec = 0xd0;
    *(uint8_t*)0x7fff001ff0eb = 0xd4;
    *(uint8_t*)0x7fff001ff0ea = 0xdd;
    *(uint8_t*)0x7fff001ff0e9 = 0xa5;
    *(uint64_t*)0x7fff001ff0e8 = v15018;

    // 0x1808e057b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e05e4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001ff0e7 = 0xff;
    *(uint8_t*)0x7fff001ff0e6 = 0xfe;
    *(uint8_t*)0x7fff001ff0e5 = 0xde;
    *(uint8_t*)0x7fff001ff0e4 = 0x71;
    *(uint8_t*)0x7fff001ff0e3 = 0xf6;
    *(uint8_t*)0x7fff001ff0e2 = 0xef;
    *(uint8_t*)0x7fff001ff0e1 = 0xf0;
    *(uint64_t*)0x7fff001ff0e0 = v15376;

    // 0x1808e0641: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff15f = t552;
    *(uint8_t*)0x7fff001ff15e = t553;
    *(uint8_t*)0x7fff001ff15d = t554;
    *(uint8_t*)0x7fff001ff15c = t555;
    *(uint8_t*)0x7fff001ff15b = t556;
    *(uint8_t*)0x7fff001ff15a = t557;
    *(uint8_t*)0x7fff001ff159 = t558;
    *(uint64_t*)0x7fff001ff158 = v15498;

    // 0x1808e068b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v15577;

    // 0x1808e06a6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v15616;

    // 0x1808e06b0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v15635;

    // 0x1808e06e5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v15688;

    // 0x1808e06ef: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v15707;

    // 0x1808e0749: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0750: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x2f4ff046;

    // 0x1808e0787: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0795: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e07a0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x23d07c3f;

    // 0x1808e07d7: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v15421;

    // 0x1808e07f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001ff097 = t559;
    *(uint8_t*)0x7fff001ff096 = t560;
    *(uint8_t*)0x7fff001ff095 = t561;
    *(uint8_t*)0x7fff001ff094 = t562;
    *(uint8_t*)0x7fff001ff093 = t563;
    *(uint8_t*)0x7fff001ff092 = t564;
    *(uint8_t*)0x7fff001ff091 = t565;
    *(uint64_t*)0x7fff001ff090 = v16108;

    // 0x1808e083e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v15496;

    // 0x1808e084f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001ff0df = t566;
    *(uint8_t*)0x7fff001ff0de = t567;
    *(uint8_t*)0x7fff001ff0dd = t568;
    *(uint8_t*)0x7fff001ff0dc = t569;
    *(uint8_t*)0x7fff001ff0db = t570;
    *(uint8_t*)0x7fff001ff0da = t571;
    *(uint8_t*)0x7fff001ff0d9 = t572;
    *(uint64_t*)0x7fff001ff0d8 = v16228;

    // 0x1808e086d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v16088;

    // 0x1808e08d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff11f = t573;
    *(uint8_t*)0x7fff001ff11e = t574;
    *(uint8_t*)0x7fff001ff11d = t575;
    *(uint8_t*)0x7fff001ff11c = t576;
    *(uint8_t*)0x7fff001ff11b = t577;
    *(uint8_t*)0x7fff001ff11a = t578;
    *(uint8_t*)0x7fff001ff119 = t579;
    *(uint64_t*)0x7fff001ff118 = v16411;

    // 0x1808e08e0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v16163;

    // 0x1808e08fc: cmp ebx, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0917: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0975: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v16649;

    // 0x1808e0a03: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v16803;

    // 0x1808e0a61: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v16897;

    // 0x1808e0afd: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0b04: cmp r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x2c68f;

    // 0x1808e0b3a: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0b54: cmp ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0x66e64;

    // 0x1808e0b6d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff167 = t580;
    *(uint8_t*)0x7fff001ff166 = t581;
    *(uint8_t*)0x7fff001ff165 = t582;
    *(uint8_t*)0x7fff001ff164 = t583;
    *(uint8_t*)0x7fff001ff163 = t584;
    *(uint8_t*)0x7fff001ff162 = t585;
    *(uint8_t*)0x7fff001ff161 = t586;
    *(uint64_t*)0x7fff001ff160 = v17219;

    // 0x1808e0b78: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001ff19f = t580;
    *(uint8_t*)0x7fff001ff19e = t581;
    *(uint8_t*)0x7fff001ff19d = t582;
    *(uint8_t*)0x7fff001ff19c = t583;
    *(uint8_t*)0x7fff001ff19b = t584;
    *(uint8_t*)0x7fff001ff19a = t585;
    *(uint8_t*)0x7fff001ff199 = t586;
    *(uint64_t*)0x7fff001ff198 = v17219;

    // 0x1808e0b82: mov qword ptr [r11 + 0x58], rax
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint64_t*)0x7fff001ff1f0 = v17245;

    // 0x1808e0b8d: mov qword ptr [r11 + 0x60], rax
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v17258;

    // 0x1808e0b98: mov qword ptr [r11 + 0x68], rax
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint64_t*)0x7fff001ff200 = v17271;

    // 0x1808e0ba3: mov qword ptr [r11 + 0x70], rax
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint64_t*)0x7fff001ff208 = v17284;

    // 0x1808e0bae: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001ff217 = t587;
    *(uint8_t*)0x7fff001ff216 = t588;
    *(uint8_t*)0x7fff001ff215 = t589;
    *(uint8_t*)0x7fff001ff214 = t590;
    *(uint8_t*)0x7fff001ff213 = t591;
    *(uint8_t*)0x7fff001ff212 = t592;
    *(uint8_t*)0x7fff001ff211 = t593;
    *(uint64_t*)0x7fff001ff210 = v17297;

    // 0x1808e0bb6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001ff21f = t594;
    *(uint8_t*)0x7fff001ff21e = t595;
    *(uint8_t*)0x7fff001ff21d = t596;
    *(uint8_t*)0x7fff001ff21c = t597;
    *(uint8_t*)0x7fff001ff21b = t598;
    *(uint8_t*)0x7fff001ff21a = t599;
    *(uint8_t*)0x7fff001ff219 = t600;
    *(uint64_t*)0x7fff001ff218 = v17310;

    // 0x1808e0bc4: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001ff23f = t601;
    *(uint8_t*)0x7fff001ff23e = t602;
    *(uint8_t*)0x7fff001ff23d = t603;
    *(uint8_t*)0x7fff001ff23c = t604;
    *(uint8_t*)0x7fff001ff23b = t605;
    *(uint8_t*)0x7fff001ff23a = t606;
    *(uint8_t*)0x7fff001ff239 = t607;
    *(uint64_t*)0x7fff001ff238 = v17323;

    // 0x1808e0bcb: mov qword ptr [r11 + 0xb8], r10
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint64_t*)0x7fff001ff250 = v16317;

    // 0x1808e0bd2: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint64_t*)0x7fff001ff288 = v16627;

    // 0x1808e0be0: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint64_t*)0x7fff001ff2b8 = v17358;

    // 0x1808e0bee: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint64_t*)0x7fff001ff2d0 = v17371;

    // 0x1808e0bf5: mov qword ptr [r11 + 0x158], r14
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint64_t*)0x7fff001ff2f0 = v16918;

    // 0x1808e0c00: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint64_t*)0x7fff001ff2e8 = v17395;

    // 0x1808e0c07: mov qword ptr [r11 + 0x170], r13
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint64_t*)0x7fff001ff308 = v16942;

    // 0x1808e0c8b: mov qword ptr [r11 + 0x178], rcx
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint64_t*)0x7fff001ff310 = v17546;

    // 0x1808e0d0d: mov qword ptr [r13 + 0x198], r10
    *(uint8_t*)0x7fff001ff337 = 0x92;
    *(uint8_t*)0x7fff001ff336 = 0x94;
    *(uint8_t*)0x7fff001ff335 = 0xa5;
    *(uint8_t*)0x7fff001ff334 = 0x4f;
    *(uint8_t*)0x7fff001ff333 = 0x48;
    *(uint8_t*)0x7fff001ff332 = 0x2a;
    *(uint8_t*)0x7fff001ff331 = 0x7a;
    *(uint64_t*)0x7fff001ff330 = v17659;

    // 0x1808e0d4c: mov qword ptr [r13 + 0x1a0], r10
    *(uint8_t*)0x7fff001ff33f = 0xf;
    *(uint8_t*)0x7fff001ff33e = 0x3a;
    *(uint8_t*)0x7fff001ff33d = 0xe0;
    *(uint8_t*)0x7fff001ff33c = 0x4b;
    *(uint8_t*)0x7fff001ff33b = 0xd1;
    *(uint8_t*)0x7fff001ff33a = 0x48;
    *(uint8_t*)0x7fff001ff339 = 0x4f;
    *(uint64_t*)0x7fff001ff338 = v17724;

    // 0x1803c8158: call 0x180390039
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x1;
    *(uint8_t*)0x7fff001ff193 = 0x80;
    *(uint8_t*)0x7fff001ff192 = 0x3c;
    *(uint8_t*)0x7fff001ff191 = 0x81;
    *(uint64_t*)0x7fff001ff190 = 0x1803c815d;
```
