# Devirtualized pseudocode — chain driver_14038db57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038db57` |
| seed | `0x394c95eda8a2eefd` |
| insns_emulated | `3746` |
| expected_insns | `1233` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1326` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1156 |
| raw mem_writes | 6303 |
| stmts after lifting | 2641 |
| constant-only writes before fold | 1222 |
| constant-only writes after fold  | 1222 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1328
```

## CSE common sub-expressions

```
    t1 = (v2934 * v2932)
    t2 = (v2949 + v2051)
    t3 = (v4003 + v3065)
    t4 = (v4010 - v3413)
    t5 = (v4029 - v3840)
    t6 = (v4045 + v4037)
    t7 = (v4055 + v3832)
    t8 = (v4395 - v4397)
    t9 = (v4781 ^ v4777)
   t10 = (v4783 * v4777)
   t11 = (v4794 >> 0x3c)
   t12 = (v4827 >> 0x32)
   t13 = zext<?>(v4838)
   t14 = (v4831 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
   t15 = (v4841 ^ v4790)
   t16 = (v4857 ^ v4855)
   t17 = (v4861 * v4855)
   t18 = (v4872 >> 0x3c)
   t19 = (v4881 >> 0x32)
   t20 = zext<?>(v4892)
   t21 = (v4885 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
   t22 = (v4848 * v4777)
   t23 = (v4919 ^ v4906)
   t24 = (v4921 * v4906)
   t25 = (v4932 >> 0x3c)
   t26 = (v4941 >> 0x32)
   t27 = zext<?>(v4952)
   t28 = (v4945 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t29 = (v4895 ^ v4868)
   t30 = (v4962 * v4855)
   t31 = (v4955 ^ v4928)
   t32 = (v4973 * v4906)
   t33 = (v4980 ^ v4902)
   t34 = (v4993 ^ v4991)
   t35 = (v4995 * v4991)
   t36 = (v5006 >> 0x3c)
   t37 = (v5015 >> 0x32)
   t38 = zext<?>(v5026)
   t39 = (v5019 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
   t40 = (v5036 ^ v4984)
   t41 = (v5029 ^ v5002)
   t42 = (v5045 * v4991)
   t43 = (v5052 ^ v4902)
   t44 = (v5063 ^ v5056)
   t45 = (v4969 ^ v4902)
   t46 = (v5090 + v5072)
   t47 = (v5065 | v5038)
   t48 = concat(0x0, ((v5112 == 1) ? 0x1 : 0x0))
   t49 = (v4859 ^ v5116)
   t50 = (v5118 * v5116)
   t51 = (v5129 >> 0x3c)
   t52 = (v5138 >> 0x32)
   t53 = zext<?>(v5149)
   t54 = (v5142 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t55 = (v5152 ^ v5125)
   t56 = (v5159 * v5116)
   t57 = (v5166 ^ v4902)
   t58 = concat(0x0, ((v5192 == 1) ? 0x1 : 0x0))
   t59 = (v5198 * v3000)
   t60 = (v5206 ^ v5204)
   t61 = (v5208 * v5204)
   t62 = (v5219 >> 0x3c)
   t63 = (v5258 >> 0x1e)
   t64 = zext<?>(v5269)
   t65 = (v5262 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
   t66 = zext<?>(v5279)
   t67 = (v5272 ^ v5215)
   t68 = (v5298 * v5204)
   t69 = (v5311 ^ v5309)
   t70 = (v5313 * v5309)
   t71 = (v5324 >> 0x3c)
   t72 = (v5333 >> 0x1e)
   t73 = zext<?>(v5344)
   t74 = (v5337 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
   t75 = (v5347 ^ v5320)
   t76 = (v5354 * v5309)
   t77 = (v5305 ^ v5361)
   t78 = (v5372 ^ v5365)
   t79 = (v5394 ^ v5392)
   t80 = (v5396 * v5392)
   t81 = (v5407 >> 0x3c)
   t82 = (v5416 >> 0x1e)
   t83 = zext<?>(v5427)
   t84 = (v5420 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t85 = (v5430 ^ v5403)
   t86 = (v5437 * v5392)
   t87 = (v5444 ^ v5361)
   t88 = (v5455 ^ v5448)
   t89 = (v5092 * v5280)
   t90 = (v5499 - v5475)
   t91 = (v5374 | v5457)
   t92 = concat(extract<63:8>(v5403), ((v5518 == 1) ? 0x1 : 0x0))
   t93 = (v5535 ^ v5522)
   t94 = (v5537 * v5522)
   t95 = (v5548 >> 0x3c)
   t96 = (v5557 >> 0x1e)
   t97 = zext<?>(v5568)
   t98 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t99 = (v5571 ^ v5544)
  t100 = (v5578 * v5522)
  t101 = concat(0x0, (0x1 & ((v5518 == 1) ? 0x1 : 0x0)))
  t102 = (v5585 ^ v5361)
  t103 = (v5603 ^ v5596)
  t104 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
  t105 = (v5200 ^ v5632)
  t106 = (v5634 * v5632)
  t107 = (v5645 >> 0x3c)
  t108 = (v5654 >> 0x1e)
  t109 = zext<?>(v5665)
  t110 = (v5658 >> (zext<64>(extract<7:0>(v5647)) & 0x3f))
  t111 = zext<?>(v5676)
  t112 = zext<?>(v5679)
  t113 = (v5668 ^ v5641)
  t114 = (v5698 * v5632)
  t115 = (v5705 ^ v5361)
  t116 = (v5509 + v5475)
  t117 = (v5709 - v5716)
  t118 = (v5732 + v5724)
  t119 = (v5734 * v5680)
  t120 = (v5742 + v5716)
  t121 = (v5760 ^ v5756)
  t122 = (v5762 * v5756)
  t123 = (v5773 >> 0x3c)
  t124 = (v5792 >> 0x20)
  t125 = zext<?>(v5803)
  t126 = (v5796 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t127 = (v5806 ^ v5769)
  t128 = (v5813 * v5756)
  t129 = (v5826 ^ v5824)
  t130 = (v5828 * v5824)
  t131 = (v5839 >> 0x3c)
  t132 = (v5848 >> 0x20)
  t133 = zext<?>(v5859)
  t134 = (v5852 >> (zext<64>(extract<7:0>(v5841)) & 0x3f))
  t135 = (v5862 ^ v5835)
  t136 = (v5869 * v5824)
  t137 = (v5876 ^ v5820)
  t138 = (v5887 ^ v5880)
  t139 = (v5898 ^ v5896)
  t140 = (v5900 * v5896)
  t141 = (v5911 >> 0x3c)
  t142 = (v5920 >> 0x20)
  t143 = zext<?>(v5931)
  t144 = (v5924 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
  t145 = (v5934 ^ v5907)
  t146 = (v5941 * v5896)
  t147 = (v5948 ^ v5820)
  t148 = (v5959 ^ v5952)
  t149 = (v5981 - v5754)
  t150 = (v5961 | v5889)
  t151 = concat(extract<63:8>(v5907), ((v6013 == 1) ? 0x1 : 0x0))
  t152 = (v6019 ^ v6017)
  t153 = (v6021 * v6017)
  t154 = (v6032 >> 0x3c)
  t155 = (v6041 >> 0x20)
  t156 = zext<?>(v6052)
  t157 = (v6045 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t158 = concat(extract<63:8>(v5907), (((v6013 == 1) ? 0x1 : 0x0) & 0x1))
  t159 = (v6055 ^ v6028)
  t160 = (v6069 * v6017)
  t161 = (v6076 ^ v5820)
  t162 = concat(0x0, ((v6102 == 1) ? 0x1 : 0x0))
  t163 = (v5758 ^ v6108)
  t164 = (v6110 * v6108)
  t165 = (v6121 >> 0x3c)
  t166 = (v6130 >> 0x20)
  t167 = zext<?>(v6141)
  t168 = (v6134 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
  t169 = zext<?>(v6152)
  t170 = zext<?>(v6155)
  t171 = (v6144 ^ v6117)
  t172 = (v6174 * v6108)
  t173 = (v6181 ^ v5820)
  t174 = (v6203 - v5754)
  t175 = (v6205 - v6004)
  t176 = (v6221 + v6213)
  t177 = (v6223 * v6156)
  t178 = (v6004 + v6447)
  t179 = (v6462 + v5754)
  t180 = (v6472 - v6464)
  t181 = (v6686 - v5754)
  t182 = (v6688 - v6004)
  t183 = (v6696 - v6447)
  t184 = (v6720 + v6712)
  t185 = (v6464 + v2792)
  t186 = (v6746 + v6738)
  t187 = (v6783 & v6779)
  t188 = (v6785 + v6785)
  t189 = (v6779 + v6781)
  t190 = (v6800 - v6792)
  t191 = (v6824 * v6826)
  t192 = (v6826 * v6843)
  t193 = (v6845 + v6889)
  t194 = (v6882 * v6891)
  t195 = (v6897 | v6899)
  t196 = (v6845 - v6893)
  t197 = (v6919 + v6927)
  t198 = (v6929 * v6901)
  t199 = (v6893 + v6931)
  t200 = (v6947 & v6943)
  t201 = (v6810 & v6943)
  t202 = (v6965 >> 0x2a)
  t203 = (v6945 >> 0x29)
  t204 = zext<?>(v6981)
  t205 = (v6812 & v6963)
  t206 = concat(0x0, (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7013)
  t208 = zext<?>(v7029)
  t209 = zext<?>(v7038)
  t210 = zext<?>(v7047)
  t211 = (v7048 << 0x2a)
  t212 = (v7056 + v6989)
  t213 = (v7063 + v6919)
  t214 = (v7071 - v6931)
  t215 = (v6891 - v6935)
  t216 = (v6935 + v6828)
  t217 = (v7322 - v7315)
  t218 = (v7324 + v7332)
  t219 = (v7342 | v5680)
  t220 = (v7149 | v7344)
  t221 = (v7362 * v7334)
  t222 = (v7315 + v7618)
  t223 = (v7306 - v7620)
  t224 = (v7610 + v7628)
  t225 = (v7334 - v7618)
  t226 = (v7674 + v7666)
  t227 = (v7698 | v5457)
  t228 = (v7714 | v6156)
  t229 = (v7700 | v5374)
  t230 = concat(extract<63:8>(v7690), ((v7744 == 0) ? 0x1 : 0x0))
  t231 = concat(0x0, ((v7744 == 0) ? 0x1 : 0x0))
  t232 = zext<?>(v7797)
  t233 = (v7809 * v3000)
  t234 = (v7815 * v7817)
  t235 = (v7819 - v7823)
  t236 = (v7833 * v7835)
  t237 = (v7841 + v7837)
  t238 = (v7837 - v7853)
  t239 = (v7876 + v7868)
  t240 = (v7878 * v7886)
  t241 = (v7886 | v7851)
  t242 = (v7903 * v7825)
  t243 = (v7817 - v7823)
  t244 = (v7925 - v7910)
  t245 = (v7933 * v7732)
  t246 = (v7811 * v7958)
  t247 = (v7967 + v5200)
  t248 = (v7992 - v7990)
  t249 = (v8011 | v7344)
  t250 = (v7994 * v8018)
  t251 = (v8025 + v7990)
  t252 = (v8086 * v7835)
  t253 = (v8082 - v8094)
  t254 = (v8106 + v8098)
  t255 = (v8094 + v8118)
  t256 = (v8130 + v8122)
  t257 = (v8108 * v8018)
  t258 = (v8132 + v8140)
  t259 = (v7868 - v7888)
  t260 = (v8180 + v8172)
  t261 = (v8165 * v7990)
  t262 = (v8211 * v7990)
  t263 = (v8213 + v3052)
  t264 = (v8227 * v8225)
  t265 = (v8217 + v8231)
  t266 = (v8172 - v8190)
  t267 = (v8268 + v8260)
  t268 = (v8270 * v6156)
  t269 = (v8260 - v8278)
  t270 = (v8301 + v8293)
  t271 = (v8322 * v2953)
  t272 = (v8333 * v8335)
  t273 = (v8329 + v8337)
  t274 = (v8380 * v5280)
  t275 = (v8396 + v8392)
  t276 = (v8398 - v8388)
  t277 = (v8414 + v8406)
  t278 = (v8428 | v7344)
  t279 = (v8392 - v8388)
  t280 = (v8445 - v8424)
  t281 = (v8461 + v8453)
  t282 = (v8463 * v8430)
  t283 = (v8388 + v8477)
  t284 = (v8481 + v8424)
  t285 = (v8497 + v8489)
  t286 = (v8499 + v8471)
  t287 = (v8530 * v3052)
  t288 = (v8537 * v7958)
  t289 = (v8541 + v6828)
  t290 = (v8566 * v8335)
  t291 = (v8573 * v7958)
  t292 = (v8577 + v8337)
  t293 = (v8641 + v3065)
  t294 = (v8627 * v8653)
  t295 = (v8645 - v8655)
  t296 = (v8667 + v8659)
  t297 = (v8669 * v8018)
  t298 = (v8655 + v8637)
  t299 = (v8689 + v8681)
  t300 = (v8691 + v8677)
  t301 = (v8718 + v8720)
  t302 = (v8730 + v8722)
  t303 = (v8753 * v8760)
  t304 = (v8229 * v8766)
  t305 = (v8768 + v8762)
  t306 = (v8760 * v8766)
  t307 = (v8780 + v8231)
  t308 = (v8833 + v5072)
  t309 = (v8835 * v8653)
  t310 = (v8847 - v8843)
  t311 = (v8857 + v8849)
  t312 = (v8859 * v6156)
  t313 = (v8871 - v8843)
  t314 = (v8873 - v8867)
  t315 = (v8891 + v8889)
  t316 = (v8843 + v2792)
  t317 = (v8901 + v8867)
  t318 = (v8917 + v8909)
  t319 = (v8952 * v8950)
  t320 = (v8958 + v8950)
  t321 = (v8954 + v3026)
  t322 = (v8978 + v7853)
  t323 = (v8986 + v7888)
  t324 = (v8994 + v8190)
  t325 = (v9002 + v8278)
  t326 = (v9034 + v9026)
  t327 = (v9036 + v6760)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2805)
  t413 = extract<55:48>(v2805)
  t414 = extract<47:40>(v2805)
  t415 = extract<39:32>(v2805)
  t416 = extract<31:24>(v2805)
  t417 = extract<23:16>(v2805)
  t418 = extract<15:8>(v2805)
  t419 = extract<63:56>(v2880)
  t420 = extract<55:48>(v2880)
  t421 = extract<47:40>(v2880)
  t422 = extract<39:32>(v2880)
  t423 = extract<31:24>(v2880)
  t424 = extract<23:16>(v2880)
  t425 = extract<15:8>(v2880)
  t426 = extract<63:56>(v2953)
  t427 = extract<55:48>(v2953)
  t428 = extract<47:40>(v2953)
  t429 = extract<39:32>(v2953)
  t430 = extract<31:24>(v2953)
  t431 = extract<23:16>(v2953)
  t432 = extract<15:8>(v2953)
  t433 = extract<63:56>(v2974)
  t434 = extract<55:48>(v2974)
  t435 = extract<47:40>(v2974)
  t436 = extract<39:32>(v2974)
  t437 = extract<31:24>(v2974)
  t438 = extract<23:16>(v2974)
  t439 = extract<15:8>(v2974)
  t440 = extract<63:56>(v3000)
  t441 = extract<55:48>(v3000)
  t442 = extract<47:40>(v3000)
  t443 = extract<39:32>(v3000)
  t444 = extract<31:24>(v3000)
  t445 = extract<23:16>(v3000)
  t446 = extract<15:8>(v3000)
  t447 = extract<63:56>(v3013)
  t448 = extract<55:48>(v3013)
  t449 = extract<47:40>(v3013)
  t450 = extract<39:32>(v3013)
  t451 = extract<31:24>(v3013)
  t452 = extract<23:16>(v3013)
  t453 = extract<15:8>(v3013)
  t454 = extract<63:56>(v3052)
  t455 = extract<55:48>(v3052)
  t456 = extract<47:40>(v3052)
  t457 = extract<39:32>(v3052)
  t458 = extract<31:24>(v3052)
  t459 = extract<23:16>(v3052)
  t460 = extract<15:8>(v3052)
  t461 = extract<63:56>(v3065)
  t462 = extract<55:48>(v3065)
  t463 = extract<47:40>(v3065)
  t464 = extract<39:32>(v3065)
  t465 = extract<31:24>(v3065)
  t466 = extract<23:16>(v3065)
  t467 = extract<15:8>(v3065)
  t468 = extract<63:56>(v3078)
  t469 = extract<55:48>(v3078)
  t470 = extract<47:40>(v3078)
  t471 = extract<39:32>(v3078)
  t472 = extract<31:24>(v3078)
  t473 = extract<23:16>(v3078)
  t474 = extract<15:8>(v3078)
  t475 = extract<63:56>(v3091)
  t476 = extract<55:48>(v3091)
  t477 = extract<47:40>(v3091)
  t478 = extract<39:32>(v3091)
  t479 = extract<31:24>(v3091)
  t480 = extract<23:16>(v3091)
  t481 = extract<15:8>(v3091)
  t482 = extract<63:56>(v3104)
  t483 = extract<55:48>(v3104)
  t484 = extract<47:40>(v3104)
  t485 = extract<39:32>(v3104)
  t486 = extract<31:24>(v3104)
  t487 = extract<23:16>(v3104)
  t488 = extract<15:8>(v3104)
  t489 = extract<63:56>(v2936)
  t490 = extract<55:48>(v2936)
  t491 = extract<47:40>(v2936)
  t492 = extract<39:32>(v2936)
  t493 = extract<31:24>(v2936)
  t494 = extract<23:16>(v2936)
  t495 = extract<15:8>(v2936)
  t496 = extract<63:56>(v3557)
  t497 = extract<55:48>(v3557)
  t498 = extract<47:40>(v3557)
  t499 = extract<39:32>(v3557)
  t500 = extract<31:24>(v3557)
  t501 = extract<23:16>(v3557)
  t502 = extract<15:8>(v3557)
  t503 = extract<63:56>(v3691)
  t504 = extract<55:48>(v3691)
  t505 = extract<47:40>(v3691)
  t506 = extract<39:32>(v3691)
  t507 = extract<31:24>(v3691)
  t508 = extract<23:16>(v3691)
  t509 = extract<15:8>(v3691)
  t510 = extract<63:56>(v3755)
  t511 = extract<55:48>(v3755)
  t512 = extract<47:40>(v3755)
  t513 = extract<39:32>(v3755)
  t514 = extract<31:24>(v3755)
  t515 = extract<23:16>(v3755)
  t516 = extract<15:8>(v3755)
  t517 = extract<63:56>(v4010)
  t518 = extract<55:48>(v4010)
  t519 = extract<47:40>(v4010)
  t520 = extract<39:32>(v4010)
  t521 = extract<31:24>(v4010)
  t522 = extract<23:16>(v4010)
  t523 = extract<15:8>(v4010)
  t524 = extract<63:56>(v4059)
  t525 = extract<55:48>(v4059)
  t526 = extract<47:40>(v4059)
  t527 = extract<39:32>(v4059)
  t528 = extract<31:24>(v4059)
  t529 = extract<23:16>(v4059)
  t530 = extract<15:8>(v4059)
  t531 = extract<31:0>(v4796)
  t532 = extract<31:0>(v4874)
  t533 = extract<31:0>(v4934)
  t534 = extract<31:0>(v5008)
  t535 = extract<63:56>(v5072)
  t536 = extract<55:48>(v5072)
  t537 = extract<47:40>(v5072)
  t538 = extract<39:32>(v5072)
  t539 = extract<31:24>(v5072)
  t540 = extract<23:16>(v5072)
  t541 = extract<15:8>(v5072)
  t542 = extract<31:0>(v5131)
  t543 = (v5170 - v5177)
  t544 = extract<31:0>(v5221)
  t545 = (extract<31:0>(v5196) & extract<31:0>(v5114))
  t546 = extract<63:56>(v5280)
  t547 = extract<55:48>(v5280)
  t548 = extract<47:40>(v5280)
  t549 = extract<39:32>(v5280)
  t550 = extract<31:24>(v5279)
  t551 = extract<23:16>(v5279)
  t552 = extract<15:8>(v5279)
  t553 = extract<31:0>(v5326)
  t554 = extract<63:56>(v5374)
  t555 = extract<55:48>(v5374)
  t556 = extract<47:40>(v5374)
  t557 = extract<39:32>(v5374)
  t558 = extract<31:24>(v5374)
  t559 = extract<23:16>(v5374)
  t560 = extract<15:8>(v5374)
  t561 = extract<31:0>(v5409)
  t562 = extract<63:56>(v5457)
  t563 = extract<55:48>(v5457)
  t564 = extract<47:40>(v5457)
  t565 = extract<39:32>(v5457)
  t566 = extract<31:24>(v5457)
  t567 = extract<23:16>(v5457)
  t568 = extract<15:8>(v5457)
  t569 = extract<63:56>(v5200)
  t570 = extract<55:48>(v5200)
  t571 = extract<47:40>(v5200)
  t572 = extract<39:32>(v5200)
  t573 = extract<31:24>(v5200)
  t574 = extract<23:16>(v5200)
  t575 = extract<15:8>(v5200)
  t576 = extract<31:0>(v5550)
  t577 = extract<63:56>(v5612)
  t578 = extract<55:48>(v5612)
  t579 = extract<47:40>(v5612)
  t580 = extract<39:32>(v5612)
  t581 = extract<31:24>(v5612)
  t582 = extract<23:16>(v5612)
  t583 = extract<15:8>(v5612)
  t584 = extract<31:0>(v5647)
  t585 = (0x1 & ((v5518 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v5675)
  t587 = (extract<31:0>(v5630) & v5676)
  t588 = extract<63:56>(v5680)
  t589 = extract<55:48>(v5680)
  t590 = extract<47:40>(v5680)
  t591 = extract<39:32>(v5680)
  t592 = extract<31:24>(v5679)
  t593 = extract<23:16>(v5679)
  t594 = extract<15:8>(v5679)
  t595 = extract<31:0>(v5775)
  t596 = extract<31:0>(v5841)
  t597 = extract<31:0>(v5913)
  t598 = extract<31:0>(v6034)
  t599 = (v6080 - v6087)
  t600 = extract<31:0>(v6123)
  t601 = (((v6013 == 1) ? 0x1 : 0x0) & 0x1)
  t602 = zext<?>(v6151)
  t603 = (extract<31:0>(v6106) & v6152)
  t604 = extract<63:56>(v6156)
  t605 = extract<55:48>(v6156)
  t606 = extract<47:40>(v6156)
  t607 = extract<39:32>(v6156)
  t608 = extract<31:24>(v6155)
  t609 = extract<23:16>(v6155)
  t610 = extract<15:8>(v6155)
  t611 = extract<63:56>(v6185)
  t612 = extract<55:48>(v6185)
  t613 = extract<47:40>(v6185)
  t614 = extract<39:32>(v6185)
  t615 = extract<31:24>(v6185)
  t616 = extract<23:16>(v6185)
  t617 = extract<15:8>(v6185)
  t618 = extract<63:56>(v6760)
  t619 = extract<55:48>(v6760)
  t620 = extract<47:40>(v6760)
  t621 = extract<39:32>(v6760)
  t622 = extract<31:24>(v6760)
  t623 = extract<23:16>(v6760)
  t624 = extract<15:8>(v6760)
  t625 = extract<63:56>(v6828)
  t626 = extract<55:48>(v6828)
  t627 = extract<47:40>(v6828)
  t628 = extract<39:32>(v6828)
  t629 = extract<31:24>(v6828)
  t630 = extract<23:16>(v6828)
  t631 = extract<15:8>(v6828)
  t632 = extract<63:56>(v6901)
  t633 = extract<55:48>(v6901)
  t634 = extract<47:40>(v6901)
  t635 = extract<39:32>(v6901)
  t636 = extract<31:24>(v6901)
  t637 = extract<23:16>(v6901)
  t638 = extract<15:8>(v6901)
  t639 = (extract<31:0>(v6974) & 0x20ba7c)
  t640 = (v6989 - v6956)
  t641 = (extract<31:0>(v7011) | v6981)
  t642 = (v6956 - v6949)
  t643 = (extract<31:0>(v6967) + zext<?>(v7023))
  t644 = (v7029 - v7013)
  t645 = (v7038 + 0x105d3e)
  t646 = extract<63:56>(v7121)
  t647 = extract<55:48>(v7121)
  t648 = extract<47:40>(v7121)
  t649 = extract<39:32>(v7121)
  t650 = extract<31:24>(v7121)
  t651 = extract<23:16>(v7121)
  t652 = extract<15:8>(v7121)
  t653 = extract<63:56>(v7344)
  t654 = extract<55:48>(v7344)
  t655 = extract<47:40>(v7344)
  t656 = extract<39:32>(v7344)
  t657 = extract<31:24>(v7344)
  t658 = extract<23:16>(v7344)
  t659 = extract<15:8>(v7344)
  t660 = extract<63:56>(v7362)
  t661 = extract<55:48>(v7362)
  t662 = extract<47:40>(v7362)
  t663 = extract<39:32>(v7362)
  t664 = extract<31:24>(v7362)
  t665 = extract<23:16>(v7362)
  t666 = extract<15:8>(v7362)
  t667 = extract<63:56>(v7380)
  t668 = extract<55:48>(v7380)
  t669 = extract<47:40>(v7380)
  t670 = extract<39:32>(v7380)
  t671 = extract<31:24>(v7380)
  t672 = extract<23:16>(v7380)
  t673 = extract<15:8>(v7380)
  t674 = extract<63:56>(v7748)
  t675 = extract<55:48>(v7748)
  t676 = extract<47:40>(v7748)
  t677 = extract<39:32>(v7748)
  t678 = extract<31:24>(v7748)
  t679 = extract<23:16>(v7748)
  t680 = extract<15:8>(v7748)
  t681 = extract<63:56>(v7761)
  t682 = extract<55:48>(v7761)
  t683 = extract<47:40>(v7761)
  t684 = extract<39:32>(v7761)
  t685 = extract<31:24>(v7761)
  t686 = extract<23:16>(v7761)
  t687 = extract<15:8>(v7761)
  t688 = extract<63:56>(v7690)
  t689 = extract<55:48>(v7690)
  t690 = extract<47:40>(v7690)
  t691 = extract<39:32>(v7690)
  t692 = extract<31:24>(v7690)
  t693 = extract<23:16>(v7690)
  t694 = extract<15:8>(v7690)
  t695 = ((v7744 == 0) ? 0x1 : 0x0)
  t696 = zext<?>(v7796)
  t697 = extract<63:56>(v7853)
  t698 = extract<55:48>(v7853)
  t699 = extract<47:40>(v7853)
  t700 = extract<39:32>(v7853)
  t701 = extract<31:24>(v7853)
  t702 = extract<23:16>(v7853)
  t703 = extract<15:8>(v7853)
  t704 = extract<63:56>(v7888)
  t705 = extract<55:48>(v7888)
  t706 = extract<47:40>(v7888)
  t707 = extract<39:32>(v7888)
  t708 = extract<31:24>(v7888)
  t709 = extract<23:16>(v7888)
  t710 = extract<15:8>(v7888)
  t711 = extract<63:56>(v7910)
  t712 = extract<55:48>(v7910)
  t713 = extract<47:40>(v7910)
  t714 = extract<39:32>(v7910)
  t715 = extract<31:24>(v7910)
  t716 = extract<23:16>(v7910)
  t717 = extract<15:8>(v7910)
  t718 = extract<63:56>(v7941)
  t719 = extract<55:48>(v7941)
  t720 = extract<47:40>(v7941)
  t721 = extract<39:32>(v7941)
  t722 = extract<31:24>(v7941)
  t723 = extract<23:16>(v7941)
  t724 = extract<15:8>(v7941)
  t725 = extract<63:56>(v7971)
  t726 = extract<55:48>(v7971)
  t727 = extract<47:40>(v7971)
  t728 = extract<39:32>(v7971)
  t729 = extract<31:24>(v7971)
  t730 = extract<23:16>(v7971)
  t731 = extract<15:8>(v7971)
  t732 = extract<63:56>(v8018)
  t733 = extract<55:48>(v8018)
  t734 = extract<47:40>(v8018)
  t735 = extract<39:32>(v8018)
  t736 = extract<31:24>(v8018)
  t737 = extract<23:16>(v8018)
  t738 = extract<15:8>(v8018)
  t739 = extract<63:56>(v8040)
  t740 = extract<55:48>(v8040)
  t741 = extract<47:40>(v8040)
  t742 = extract<39:32>(v8040)
  t743 = extract<31:24>(v8040)
  t744 = extract<23:16>(v8040)
  t745 = extract<15:8>(v8040)
  t746 = extract<63:56>(v8144)
  t747 = extract<55:48>(v8144)
  t748 = extract<47:40>(v8144)
  t749 = extract<39:32>(v8144)
  t750 = extract<31:24>(v8144)
  t751 = extract<23:16>(v8144)
  t752 = extract<15:8>(v8144)
  t753 = extract<63:56>(v8190)
  t754 = extract<55:48>(v8190)
  t755 = extract<47:40>(v8190)
  t756 = extract<39:32>(v8190)
  t757 = extract<31:24>(v8190)
  t758 = extract<23:16>(v8190)
  t759 = extract<15:8>(v8190)
  t760 = extract<63:56>(v8231)
  t761 = extract<55:48>(v8231)
  t762 = extract<47:40>(v8231)
  t763 = extract<39:32>(v8231)
  t764 = extract<31:24>(v8231)
  t765 = extract<23:16>(v8231)
  t766 = extract<15:8>(v8231)
  t767 = extract<63:56>(v8278)
  t768 = extract<55:48>(v8278)
  t769 = extract<47:40>(v8278)
  t770 = extract<39:32>(v8278)
  t771 = extract<31:24>(v8278)
  t772 = extract<23:16>(v8278)
  t773 = extract<15:8>(v8278)
  t774 = extract<63:56>(v8341)
  t775 = extract<55:48>(v8341)
  t776 = extract<47:40>(v8341)
  t777 = extract<39:32>(v8341)
  t778 = extract<31:24>(v8341)
  t779 = extract<23:16>(v8341)
  t780 = extract<15:8>(v8341)
  t781 = extract<63:56>(v8507)
  t782 = extract<55:48>(v8507)
  t783 = extract<47:40>(v8507)
  t784 = extract<39:32>(v8507)
  t785 = extract<31:24>(v8507)
  t786 = extract<23:16>(v8507)
  t787 = extract<15:8>(v8507)
  t788 = extract<63:56>(v8545)
  t789 = extract<55:48>(v8545)
  t790 = extract<47:40>(v8545)
  t791 = extract<39:32>(v8545)
  t792 = extract<31:24>(v8545)
  t793 = extract<23:16>(v8545)
  t794 = extract<15:8>(v8545)
  t795 = extract<63:56>(v8581)
  t796 = extract<55:48>(v8581)
  t797 = extract<47:40>(v8581)
  t798 = extract<39:32>(v8581)
  t799 = extract<31:24>(v8581)
  t800 = extract<23:16>(v8581)
  t801 = extract<15:8>(v8581)
  t802 = extract<63:56>(v8699)
  t803 = extract<55:48>(v8699)
  t804 = extract<47:40>(v8699)
  t805 = extract<39:32>(v8699)
  t806 = extract<31:24>(v8699)
  t807 = extract<23:16>(v8699)
  t808 = extract<15:8>(v8699)
  t809 = extract<63:56>(v8732)
  t810 = extract<55:48>(v8732)
  t811 = extract<47:40>(v8732)
  t812 = extract<39:32>(v8732)
  t813 = extract<31:24>(v8732)
  t814 = extract<23:16>(v8732)
  t815 = extract<15:8>(v8732)
  t816 = extract<63:56>(v8814)
  t817 = extract<55:48>(v8814)
  t818 = extract<47:40>(v8814)
  t819 = extract<39:32>(v8814)
  t820 = extract<31:24>(v8814)
  t821 = extract<23:16>(v8814)
  t822 = extract<15:8>(v8814)
  t823 = extract<63:56>(v8931)
  t824 = extract<55:48>(v8931)
  t825 = extract<47:40>(v8931)
  t826 = extract<39:32>(v8931)
  t827 = extract<31:24>(v8931)
  t828 = extract<23:16>(v8931)
  t829 = extract<15:8>(v8931)
  t830 = extract<7:0>(v9110)
  t831 = (0x2 * extract<7:0>(v9110))
  t832 = (0x3 * extract<7:0>(v9110))
  t833 = (0x4 * extract<7:0>(v9110))
  t834 = (0x5 * extract<7:0>(v9110))
  t835 = (0x6 * extract<7:0>(v9110))
  t836 = (0x7 * extract<7:0>(v9110))
  t837 = (0x8 * extract<7:0>(v9110))
  t838 = (0x9 * extract<7:0>(v9110))
  t839 = (0xa * extract<7:0>(v9110))
  t840 = (0xb * extract<7:0>(v9110))
  t841 = (0xc * extract<7:0>(v9110))
  t842 = (0xd * extract<7:0>(v9110))
  t843 = (0xe * extract<7:0>(v9110))
  t844 = (0xf * extract<7:0>(v9110))
  t845 = (0x10 * extract<7:0>(v9110))
  t846 = (0x11 * extract<7:0>(v9110))
  t847 = (0x12 * extract<7:0>(v9110))
  t848 = (0x13 * extract<7:0>(v9110))
  t849 = (0x14 * extract<7:0>(v9110))
  t850 = (0x15 * extract<7:0>(v9110))
  t851 = (0x16 * extract<7:0>(v9110))
  t852 = (0x17 * extract<7:0>(v9110))
  t853 = (0x18 * extract<7:0>(v9110))
  t854 = (0x19 * extract<7:0>(v9110))
  t855 = (0x1a * extract<7:0>(v9110))
  t856 = (0x1b * extract<7:0>(v9110))
  t857 = (0x1c * extract<7:0>(v9110))
  t858 = (0x1d * extract<7:0>(v9110))
  t859 = (0x1e * extract<7:0>(v9110))
  t860 = (0x1f * extract<7:0>(v9110))
  t861 = (0x20 * extract<7:0>(v9110))
  t862 = (0x21 * extract<7:0>(v9110))
  t863 = (0x22 * extract<7:0>(v9110))
  t864 = (0x23 * extract<7:0>(v9110))
  t865 = (0x24 * extract<7:0>(v9110))
  t866 = (0x25 * extract<7:0>(v9110))
  t867 = (0x26 * extract<7:0>(v9110))
  t868 = (0x27 * extract<7:0>(v9110))
  t869 = (0x28 * extract<7:0>(v9110))
  t870 = (0x29 * extract<7:0>(v9110))
  t871 = (0x2a * extract<7:0>(v9110))
  t872 = (0x2b * extract<7:0>(v9110))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14275c934: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dc482e: mov rbp, rsp
    rbp = v2770;

    // 0x141dc4838: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dc4843: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141dc484c: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141dc4854: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141dc4893: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141dc48a5: mov rcx, rdx
    rcx = v2884;

    // 0x141dc48b8: imul rsi, r10
    rsi = v2904;

    // 0x141dc48cc: mov rsi, r8
    rsi = v2880;

    // 0x141dc48cf: mov rbx, r8
    rbx = v2880;

    // 0x141dc48d9: imul rsi, rcx
    rsi = t1;

    // 0x141dc48dd: add rsi, qword ptr [r12 + 0xe8]
    rsi = t2;

    // 0x141dc48f5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141dc4907: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141dc4910: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141dc491c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141dc492b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141dc493a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141dc4949: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141dc4958: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141dc4964: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x141dc4970: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141dc499a: mov r8, rdx
    r8 = v2884;

    // 0x141dc49ad: imul r9, r10
    r9 = v3151;

    // 0x141dc49d2: mov r8, rdx
    r8 = v2884;

    // 0x141dc49e5: imul r9, r10
    r9 = v3213;

    // 0x141dc4a0a: mov r8, rdx
    r8 = v2884;

    // 0x141dc4a1d: imul r9, r10
    r9 = v3275;

    // 0x141dc4a42: mov r8, rdx
    r8 = v2884;

    // 0x141dc4a55: imul r9, r10
    r9 = v3337;

    // 0x141dc4a69: mov rax, qword ptr [rbp - 8]
    rax = v2987;

    // 0x141dc4a7e: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4a91: imul r8, r10
    r8 = v3401;

    // 0x141dc4a95: mov rcx, r14
    rcx = v2818;

    // 0x141dc4ab9: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4acc: imul r8, r10
    r8 = v3465;

    // 0x141dc4af1: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4b04: imul r8, r10
    r8 = v3527;

    // 0x141dc4b18: mov rax, qword ptr [rbp - 0x68]
    rax = v3078;

    // 0x141dc4b2d: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4b40: imul r8, r10
    r8 = v3591;

    // 0x141dc4b65: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4b78: imul r8, r10
    r8 = v3661;

    // 0x141dc4b8c: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dc4ba1: mov rdi, rdx
    rdi = v2884;

    // 0x141dc4bb4: imul r8, r10
    r8 = v3725;

    // 0x141dc4bc8: mov rax, qword ptr [rbp - 0x18]
    rax = v2974;

    // 0x141dc4bdd: mov rsi, rdx
    rsi = v2884;

    // 0x141dc4be3: mov rbx, rdi
    rbx = v3770;

    // 0x141dc4c0d: imul r8, r10
    r8 = v3791;

    // 0x141dc4c21: mov rax, rbx
    rax = v3787;

    // 0x141dc4c50: mov r11, r14
    r11 = v2818;

    // 0x141dc4c66: imul r8, r10
    r8 = v3910;

    // 0x141dc4cab: imul r15, r11
    r15 = v3973;

    // 0x141dc4cbf: add r9, qword ptr [rbp - 0xc0]
    r9 = t3;

    // 0x141dc4ccd: sub r9, rcx
    r9 = t4;

    // 0x141dc4cd0: sub r9, rax
    r9 = t5;

    // 0x141dc4cdd: add r14, r9
    r14 = t6;

    // 0x141dc4ce0: imul r14, r10
    r14 = v4047;

    // 0x141dc4ce4: add r14, rdi
    r14 = t7;

    // 0x141dc4d1f: imul r9, r10
    r9 = v4108;

    // 0x141dc4d23: mov r8, rdx
    r8 = v2884;

    // 0x141dc4d43: imul r14, r11
    r14 = v4140;

    // 0x141dc4d67: imul r9, r10
    r9 = v4206;

    // 0x141dc4db3: imul r14, r10
    r14 = v4277;

    // 0x141dc4dcd: mov r15, rcx
    r15 = v3413;

    // 0x141dc4dda: imul rdi, r11
    rdi = v4307;

    // 0x141dc4dfe: imul r14, r10
    r14 = v4375;

    // 0x141dc4e0c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3091;

    // 0x141dc4e10: sub rcx, rdi
    rcx = t8;

    // 0x141dc4e35: mov r11, rax
    r11 = v4424;

    // 0x141dc4e6d: imul rdi, r10
    rdi = v4484;

    // 0x141dc4e91: mov rbx, qword ptr [rbp - 8]
    rbx = v3951;

    // 0x141dc4e95: imul rdx, rbx
    rdx = v4523;

    // 0x141dc4ec7: add rdi, r9
    rdi = v4580;

    // 0x141dc4ee8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3026;

    // 0x141dc4ef5: imul rdx, r10
    rdx = v4651;

    // 0x141dc4efc: mov rdi, rdx
    rdi = v4659;

    // 0x141dc4f1f: imul rdx, rbx
    rdx = v4683;

    // 0x141dc4f40: add rdi, rcx
    rdi = v4754;

    // 0x141dc4f54: mov r15, qword ptr [rbp - 0x98]
    r15 = v3104;

    // 0x141dc4f5b: mov rbx, r15
    rbx = v4779;

    // 0x141dc4f5e: xor rbx, r8
    rbx = t9;

    // 0x141dc4f61: imul rbx, r8
    rbx = t10;

    // 0x141dc4f65: mov rsi, rbx
    rsi = v4790;

    // 0x141dc4f68: shr rsi, 0x3c
    rsi = t11;

    // 0x141dc4f6f: mov rdi, r13
    rdi = v2820;

    // 0x141dc4f7b: mov r9, rbx
    r9 = v4790;

    // 0x141dc4f80: shr r9, cl
    r9 = t12;

    // 0x141dc4f83: mov ecx, esi
    rcx = t13;

    // 0x141dc4f85: shr r9, cl
    r9 = t14;

    // 0x141dc4f88: xor r9, rbx
    r9 = t15;

    // 0x141dc4f95: mov r14, r15
    r14 = v4779;

    // 0x141dc4f98: mov rax, r15
    rax = v4779;

    // 0x141dc4f9b: xor r14, rbx
    r14 = t16;

    // 0x141dc4f9e: imul r14, rbx
    r14 = t17;

    // 0x141dc4fa2: mov rsi, r14
    rsi = v4868;

    // 0x141dc4fa5: shr rsi, 0x3c
    rsi = t18;

    // 0x141dc4fa9: mov r13, r14
    r13 = v4868;

    // 0x141dc4fae: shr r13, cl
    r13 = t19;

    // 0x141dc4fb1: mov ecx, esi
    rcx = t20;

    // 0x141dc4fb3: shr r13, cl
    r13 = t21;

    // 0x141dc4fb6: imul r9, r8
    r9 = t22;

    // 0x141dc4fcb: mov r12, rax
    r12 = v4859;

    // 0x141dc4fce: xor r12, r15
    r12 = t23;

    // 0x141dc4fd1: imul r12, r15
    r12 = t24;

    // 0x141dc4fd5: mov rsi, r12
    rsi = v4928;

    // 0x141dc4fd8: shr rsi, 0x3c
    rsi = t25;

    // 0x141dc4fdc: mov r8, r12
    r8 = v4928;

    // 0x141dc4fe1: shr r8, cl
    r8 = t26;

    // 0x141dc4fe4: mov ecx, esi
    rcx = t27;

    // 0x141dc4fe6: shr r8, cl
    r8 = t28;

    // 0x141dc4fe9: xor r13, r14
    r13 = t29;

    // 0x141dc4fec: imul r13, rbx
    r13 = t30;

    // 0x141dc4ff0: xor r8, r12
    r8 = t31;

    // 0x141dc4ff3: imul r8, r15
    r8 = t32;

    // 0x141dc4ff7: xor r8, r9
    r8 = t33;

    // 0x141dc5004: mov r14, rax
    r14 = v4859;

    // 0x141dc5007: xor r14, rbx
    r14 = t34;

    // 0x141dc500a: imul r14, rbx
    r14 = t35;

    // 0x141dc500e: mov rsi, r14
    rsi = v5002;

    // 0x141dc5011: shr rsi, 0x3c
    rsi = t36;

    // 0x141dc5015: mov r15, r14
    r15 = v5002;

    // 0x141dc501a: shr r15, cl
    r15 = t37;

    // 0x141dc501d: mov ecx, esi
    rcx = t38;

    // 0x141dc501f: shr r15, cl
    r15 = t39;

    // 0x141dc502c: xor rcx, r8
    rcx = t40;

    // 0x141dc502f: xor r15, r14
    r15 = t41;

    // 0x141dc5032: imul r15, rbx
    r15 = t42;

    // 0x141dc5036: xor r15, r9
    r15 = t43;

    // 0x141dc5043: xor rsi, r15
    rsi = t44;

    // 0x141dc5046: xor r13, r9
    r13 = t45;

    // 0x141dc505a: add r11, r13
    r11 = t46;

    // 0x141dc505f: or rsi, rcx
    rsi = t47;

    // 0x141dc5062: sete bl
    rbx = t48;

    // 0x141dc506f: xor rax, r14
    rax = t49;

    // 0x141dc5072: imul rax, r14
    rax = t50;

    // 0x141dc5076: mov rsi, rax
    rsi = v5125;

    // 0x141dc5079: shr rsi, 0x3c
    rsi = t51;

    // 0x141dc507d: mov r12, rax
    r12 = v5125;

    // 0x141dc5082: shr r12, cl
    r12 = t52;

    // 0x141dc5085: mov ecx, esi
    rcx = t53;

    // 0x141dc5087: shr r12, cl
    r12 = t54;

    // 0x141dc508a: xor r12, rax
    r12 = t55;

    // 0x141dc508d: imul r12, r14
    r12 = t56;

    // 0x141dc5091: xor r12, r9
    r12 = t57;

    // 0x141dc50a3: sete dl
    rdx = t58;

    // 0x141dc50a6: mov r13, rdx
    r13 = v5194;

    // 0x141dc50b3: imul r8, qword ptr [rbp - 0x58]
    r8 = t59;

    // 0x141dc50c2: mov r15, r8
    r15 = v5200;

    // 0x141dc50c5: xor r15, r9
    r15 = t60;

    // 0x141dc50c8: imul r15, r9
    r15 = t61;

    // 0x141dc50cc: mov rsi, r15
    rsi = v5215;

    // 0x141dc50cf: shr rsi, 0x3c
    rsi = t62;

    // 0x141dc50d3: mov r12, rdi
    r12 = v4805;

    // 0x141dc50e3: mov r14, r15
    r14 = v5215;

    // 0x141dc50e8: shr r14, cl
    r14 = t63;

    // 0x141dc50eb: mov ecx, esi
    rcx = t64;

    // 0x141dc50ed: shr r14, cl
    r14 = t65;

    // 0x141dc50f0: and r13d, ebx
    r13 = t66;

    // 0x141dc50f7: xor r14, r15
    r14 = t67;

    // 0x141dc50fa: imul r14, r9
    r14 = t68;

    // 0x141dc5108: mov r15, r8
    r15 = v5200;

    // 0x141dc510b: xor r15, rbx
    r15 = t69;

    // 0x141dc510e: imul r15, rbx
    r15 = t70;

    // 0x141dc5112: mov rsi, r15
    rsi = v5320;

    // 0x141dc5115: shr rsi, 0x3c
    rsi = t71;

    // 0x141dc5119: mov r9, r15
    r9 = v5320;

    // 0x141dc511e: shr r9, cl
    r9 = t72;

    // 0x141dc5121: mov ecx, esi
    rcx = t73;

    // 0x141dc5123: shr r9, cl
    r9 = t74;

    // 0x141dc5126: xor r9, r15
    r9 = t75;

    // 0x141dc5129: imul r9, rbx
    r9 = t76;

    // 0x141dc512d: xor r14, r9
    r14 = t77;

    // 0x141dc513a: xor rdi, r14
    rdi = t78;

    // 0x141dc514e: mov r14, r8
    r14 = v5200;

    // 0x141dc5151: xor r14, rbx
    r14 = t79;

    // 0x141dc5154: imul r14, rbx
    r14 = t80;

    // 0x141dc5158: mov rsi, r14
    rsi = v5403;

    // 0x141dc515b: shr rsi, 0x3c
    rsi = t81;

    // 0x141dc515f: mov r15, r14
    r15 = v5403;

    // 0x141dc5164: shr r15, cl
    r15 = t82;

    // 0x141dc5167: mov ecx, esi
    rcx = t83;

    // 0x141dc5169: shr r15, cl
    r15 = t84;

    // 0x141dc516c: xor r15, r14
    r15 = t85;

    // 0x141dc516f: imul r15, rbx
    r15 = t86;

    // 0x141dc5173: xor r15, r9
    r15 = t87;

    // 0x141dc5180: xor rsi, r15
    rsi = t88;

    // 0x141dc518a: imul r11, r13
    r11 = t89;

    // 0x141dc51a5: sub rbx, r11
    rbx = t90;

    // 0x141dc51a8: imul rbx, rax
    rbx = v5501;

    // 0x141dc51ac: or rdi, rsi
    rdi = t91;

    // 0x141dc51af: sete r14b
    r14 = t92;

    // 0x141dc51c1: mov r12, r8
    r12 = v5200;

    // 0x141dc51c4: xor r12, r15
    r12 = t93;

    // 0x141dc51c7: imul r12, r15
    r12 = t94;

    // 0x141dc51cb: mov rsi, r12
    rsi = v5544;

    // 0x141dc51ce: shr rsi, 0x3c
    rsi = t95;

    // 0x141dc51d2: mov r13, r12
    r13 = v5544;

    // 0x141dc51d7: shr r13, cl
    r13 = t96;

    // 0x141dc51da: mov ecx, esi
    rcx = t97;

    // 0x141dc51dc: shr r13, cl
    r13 = t98;

    // 0x141dc51df: xor r13, r12
    r13 = t99;

    // 0x141dc51e2: imul r13, r15
    r13 = t100;

    // 0x141dc51e6: and r10b, r14b
    r10 = t101;

    // 0x141dc51e9: xor r13, r9
    r13 = t102;

    // 0x141dc51f8: xor rcx, r13
    rcx = t103;

    // 0x141dc5202: sete al
    rax = t104;

    // 0x141dc520f: xor r8, r14
    r8 = t105;

    // 0x141dc5212: imul r8, r14
    r8 = t106;

    // 0x141dc5216: mov rsi, r8
    rsi = v5641;

    // 0x141dc5219: shr rsi, 0x3c
    rsi = t107;

    // 0x141dc521d: mov r12, r8
    r12 = v5641;

    // 0x141dc5222: shr r12, cl
    r12 = t108;

    // 0x141dc5225: mov ecx, esi
    rcx = t109;

    // 0x141dc5227: shr r12, cl
    r12 = t110;

    // 0x141dc522a: movzx ecx, r10b
    rcx = t111;

    // 0x141dc522e: and eax, ecx
    rax = t112;

    // 0x141dc5234: xor r12, r8
    r12 = t113;

    // 0x141dc5237: imul r12, r14
    r12 = t114;

    // 0x141dc523b: xor r12, r9
    r12 = t115;

    // 0x141dc523e: add rbx, r11
    rbx = t116;

    // 0x141dc5241: sub r12, rbx
    r12 = t117;

    // 0x141dc524e: add rcx, r12
    rcx = t118;

    // 0x141dc5251: imul rcx, rax
    rcx = t119;

    // 0x141dc5255: add rcx, rbx
    rcx = t120;

    // 0x141dc5258: mov rsi, rcx
    rsi = v5746;

    // 0x141dc5265: mov r11, qword ptr [rbp - 0x38]
    r11 = v3013;

    // 0x141dc5269: mov r10, r11
    r10 = v5758;

    // 0x141dc526c: xor r10, r8
    r10 = t121;

    // 0x141dc526f: imul r10, r8
    r10 = t122;

    // 0x141dc5273: mov rdx, r10
    rdx = v5769;

    // 0x141dc5276: shr rdx, 0x3c
    rdx = t123;

    // 0x141dc527a: mov r13, qword ptr [rbp - 0x30]
    r13 = v4807;

    // 0x141dc5282: mov r9, r10
    r9 = v5769;

    // 0x141dc5288: shr r9, cl
    r9 = t124;

    // 0x141dc528b: mov ecx, edx
    rcx = t125;

    // 0x141dc528d: shr r9, cl
    r9 = t126;

    // 0x141dc5290: xor r9, r10
    r9 = t127;

    // 0x141dc5293: imul r9, r8
    r9 = t128;

    // 0x141dc52a1: mov r10, r11
    r10 = v5758;

    // 0x141dc52a4: xor r10, r8
    r10 = t129;

    // 0x141dc52a7: imul r10, r8
    r10 = t130;

    // 0x141dc52ab: mov rdx, r10
    rdx = v5835;

    // 0x141dc52ae: shr rdx, 0x3c
    rdx = t131;

    // 0x141dc52b2: mov rbx, r10
    rbx = v5835;

    // 0x141dc52b8: shr rbx, cl
    rbx = t132;

    // 0x141dc52bb: mov ecx, edx
    rcx = t133;

    // 0x141dc52bd: shr rbx, cl
    rbx = t134;

    // 0x141dc52c0: xor rbx, r10
    rbx = t135;

    // 0x141dc52c3: imul rbx, r8
    rbx = t136;

    // 0x141dc52c7: xor rbx, r9
    rbx = t137;

    // 0x141dc52d4: xor r10, rbx
    r10 = t138;

    // 0x141dc52e1: mov rbx, r11
    rbx = v5758;

    // 0x141dc52e4: xor rbx, r8
    rbx = t139;

    // 0x141dc52e7: imul rbx, r8
    rbx = t140;

    // 0x141dc52eb: mov rdx, rbx
    rdx = v5907;

    // 0x141dc52ee: shr rdx, 0x3c
    rdx = t141;

    // 0x141dc52f2: mov r14, rbx
    r14 = v5907;

    // 0x141dc52f8: shr r14, cl
    r14 = t142;

    // 0x141dc52fb: mov ecx, edx
    rcx = t143;

    // 0x141dc52fd: shr r14, cl
    r14 = t144;

    // 0x141dc5300: xor r14, rbx
    r14 = t145;

    // 0x141dc5303: imul r14, r8
    r14 = t146;

    // 0x141dc5307: xor r14, r9
    r14 = t147;

    // 0x141dc5314: xor rcx, r14
    rcx = t148;

    // 0x141dc5317: mov rdi, qword ptr [rbp - 8]
    rdi = v3951;

    // 0x141dc531d: mov r12, qword ptr [rbp - 0x48]
    r12 = v4805;

    // 0x141dc532e: sub r8, rsi
    r8 = t149;

    // 0x141dc5338: imul r8, rax
    r8 = v5983;

    // 0x141dc533c: or rcx, r10
    rcx = t150;

    // 0x141dc533f: sete bl
    rbx = t151;

    // 0x141dc534c: mov r14, r11
    r14 = v5758;

    // 0x141dc534f: xor r14, r10
    r14 = t152;

    // 0x141dc5352: imul r14, r10
    r14 = t153;

    // 0x141dc5356: mov rdx, r14
    rdx = v6028;

    // 0x141dc5359: shr rdx, 0x3c
    rdx = t154;

    // 0x141dc535d: mov r15, r14
    r15 = v6028;

    // 0x141dc5363: shr r15, cl
    r15 = t155;

    // 0x141dc5366: mov ecx, edx
    rcx = t156;

    // 0x141dc5368: shr r15, cl
    r15 = t157;

    // 0x141dc536b: and bl, dil
    rbx = t158;

    // 0x141dc536e: xor r15, r14
    r15 = t159;

    // 0x141dc5371: imul r15, r10
    r15 = t160;

    // 0x141dc5375: xor r15, r9
    r15 = t161;

    // 0x141dc5387: sete al
    rax = t162;

    // 0x141dc538a: mov rdi, rax
    rdi = v6104;

    // 0x141dc5397: xor r11, r10
    r11 = t163;

    // 0x141dc539a: imul r11, r10
    r11 = t164;

    // 0x141dc539e: mov rdx, r11
    rdx = v6117;

    // 0x141dc53a1: shr rdx, 0x3c
    rdx = t165;

    // 0x141dc53a5: mov r14, r11
    r14 = v6117;

    // 0x141dc53ab: shr r14, cl
    r14 = t166;

    // 0x141dc53ae: mov ecx, edx
    rcx = t167;

    // 0x141dc53b0: shr r14, cl
    r14 = t168;

    // 0x141dc53b3: movzx eax, bl
    rax = t169;

    // 0x141dc53b6: and edi, eax
    rdi = t170;

    // 0x141dc53bc: xor r14, r11
    r14 = t171;

    // 0x141dc53bf: imul r14, r10
    r14 = t172;

    // 0x141dc53c3: xor r14, r9
    r14 = t173;

    // 0x141dc53cd: mov rax, r14
    rax = v6185;

    // 0x141dc53d0: sub rax, rsi
    rax = t174;

    // 0x141dc53d3: sub rax, r8
    rax = t175;

    // 0x141dc53e0: add rbx, rax
    rbx = t176;

    // 0x141dc53ed: mov r13, qword ptr [rbp - 0x88]
    r13 = v3039;

    // 0x141dc53f4: mov r11, r13
    r11 = v6233;

    // 0x141dc53f7: xor r11, r10
    r11 = v6231;

    // 0x141dc53fe: mov rdx, r11
    rdx = v6244;

    // 0x141dc540c: mov r9, r11
    r9 = v6244;

    // 0x141dc542a: mov r11, r13
    r11 = v6233;

    // 0x141dc542d: xor r11, r10
    r11 = v6305;

    // 0x141dc5434: mov rdx, r11
    rdx = v6316;

    // 0x141dc543b: mov r15, r11
    r15 = v6316;

    // 0x141dc5469: mov r11, r13
    r11 = v6233;

    // 0x141dc546c: xor r11, r10
    r11 = v6376;

    // 0x141dc5473: mov rdx, r11
    rdx = v6387;

    // 0x141dc547a: mov r15, r11
    r15 = v6387;

    // 0x141dc549e: imul rbx, rdi
    rbx = t177;

    // 0x141dc54a5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4446;

    // 0x141dc54ac: lea r10, [r8 + rbx]
    r10 = t178;

    // 0x141dc54b0: add r10, rsi
    r10 = t179;

    // 0x141dc54bd: sub r11, r10
    r11 = t180;

    // 0x141dc54df: mov r15, r13
    r15 = v6233;

    // 0x141dc54e2: xor r15, rdi
    r15 = v6515;

    // 0x141dc54e9: mov rdx, r15
    rdx = v6526;

    // 0x141dc54f0: mov r12, r15
    r12 = v6526;

    // 0x141dc5522: mov r12, rdx
    r12 = v6593;

    // 0x141dc5533: mov r14, r13
    r14 = v6233;

    // 0x141dc5536: xor r14, rdi
    r14 = v6613;

    // 0x141dc553d: mov rdx, r14
    rdx = v6624;

    // 0x141dc5544: mov r15, r14
    r15 = v6624;

    // 0x141dc5562: mov rax, r15
    rax = v6668;

    // 0x141dc5565: sub rax, rsi
    rax = t181;

    // 0x141dc5568: sub rax, r8
    rax = t182;

    // 0x141dc556b: sub rax, rbx
    rax = t183;

    // 0x141dc556e: sub rax, r11
    rax = v6704;

    // 0x141dc557b: add rcx, rax
    rcx = t184;

    // 0x141dc557e: add r10, qword ptr [rbp - 0xd0]
    r10 = t185;

    // 0x141dc5585: add r10, r11
    r10 = v6730;

    // 0x141dc5592: add rax, r10
    rax = t186;

    // 0x141dc5599: add rax, rcx
    rax = v6748;

    // 0x141dc55ad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3013;

    // 0x141dc55b1: mov rcx, rdx
    rcx = v6781;

    // 0x141dc55b4: and rcx, rax
    rcx = t187;

    // 0x141dc55b7: add rcx, rcx
    rcx = t188;

    // 0x141dc55ba: add rax, rdx
    rax = t189;

    // 0x141dc55bd: mov r14, rdx
    r14 = v6781;

    // 0x141dc55c0: mov r8, rax
    r8 = v6800;

    // 0x141dc55c3: sub rax, rcx
    rax = t190;

    // 0x141dc55c6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4805;

    // 0x141dc55d6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3052;

    // 0x141dc55dd: imul r13, rdi
    r13 = t191;

    // 0x141dc55f2: imul rdi, rdx
    rdi = t192;

    // 0x141dc55fc: mov rdx, rcx
    rdx = v6851;

    // 0x141dc55ff: mov r15, qword ptr [rbp - 0x50]
    r15 = v2848;

    // 0x141dc5603: or rdx, r15
    rdx = v6860;

    // 0x141dc560d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5680;

    // 0x141dc5611: or rsi, rdx
    rsi = v6880;

    // 0x141dc5614: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141dc5618: lea r11, [rdi + rdx]
    r11 = t193;

    // 0x141dc561c: imul rsi, r11
    rsi = t194;

    // 0x141dc5620: mov r9, qword ptr [rbp - 8]
    r9 = v6156;

    // 0x141dc5624: mov r12, qword ptr [rbp - 0x20]
    r12 = v5991;

    // 0x141dc5628: or r9, r12
    r9 = t195;

    // 0x141dc562f: sub rdi, rsi
    rdi = t196;

    // 0x141dc5632: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2880;

    // 0x141dc5639: lea r10, [rdi + rdx]
    r10 = t197;

    // 0x141dc563d: imul r10, r9
    r10 = t198;

    // 0x141dc5641: add rsi, r10
    rsi = t199;

    // 0x141dc564e: mov rbx, r14
    rbx = v6808;

    // 0x141dc5651: mov rdx, r14
    rdx = v6808;

    // 0x141dc5654: and rdx, r9
    rdx = t200;

    // 0x141dc5657: and r8, r9
    r8 = t201;

    // 0x141dc565a: mov r14, r9
    r14 = v6943;

    // 0x141dc565d: mov r9, rbx
    r9 = v6945;

    // 0x141dc5660: shr r9, 0x2a
    r9 = t202;

    // 0x141dc5664: shr rbx, 0x29
    rbx = t203;

    // 0x141dc5668: and ebx, 0x20ba7c
    rbx = t204;

    // 0x141dc566e: and rax, r14
    rax = t205;

    // 0x141dc5677: seta r14b
    r14 = t206;

    // 0x141dc567b: or r14d, ebx
    r14 = t207;

    // 0x141dc5681: adc r9d, 0
    r9 = t208;

    // 0x141dc5685: sub r9d, r14d
    r9 = t209;

    // 0x141dc5688: add r9d, 0x105d3e
    r9 = t210;

    // 0x141dc568f: shl r9, 0x2a
    r9 = t211;

    // 0x141dc5693: add r9, rax
    r9 = t212;

    // 0x141dc5696: add r9, rdi
    r9 = t213;

    // 0x141dc5699: sub r9, r10
    r9 = t214;

    // 0x141dc569c: sub r11, rsi
    r11 = t215;

    // 0x141dc569f: lea rax, [rsi + r13]
    rax = t216;

    // 0x141dc56a8: add rax, r9
    rax = v7095;

    // 0x141dc56ab: sub r11, r9
    r11 = v7087;

    // 0x141dc56b3: add r11, rax
    r11 = v7101;

    // 0x141dc56bd: mov r11, r12
    r11 = v6899;

    // 0x141dc56c0: or r11, r15
    r11 = v7140;

    // 0x141dc56c3: or r11, rcx
    r11 = v7142;

    // 0x141dc56cb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3039;

    // 0x141dc56d2: mov r13, rcx
    r13 = v7158;

    // 0x141dc56d8: mov rdi, rcx
    rdi = v7158;

    // 0x141dc56db: mov rdx, rcx
    rdx = v7158;

    // 0x141dc56ec: mov rbx, r9
    rbx = v7187;

    // 0x141dc5701: add rbx, rax
    rbx = v7200;

    // 0x141dc570b: mov rsi, rcx
    rsi = v7223;

    // 0x141dc5712: add rsi, rbx
    rsi = v7215;

    // 0x141dc571f: mov rax, rsi
    rax = v7236;

    // 0x141dc5725: add rax, rax
    rax = v7248;

    // 0x141dc5728: mov r14, rsi
    r14 = v7236;

    // 0x141dc572b: add rsi, r10
    rsi = v7244;

    // 0x141dc572e: mov r15, rsi
    r15 = v7265;

    // 0x141dc5731: sub rsi, rax
    rsi = v7265;

    // 0x141dc5758: mov r8, qword ptr [rbp - 0x18]
    r8 = v2974;

    // 0x141dc575c: sub r8, r10
    r8 = t217;

    // 0x141dc5769: add r8, rax
    r8 = t218;

    // 0x141dc576c: mov r12, qword ptr [rbp - 8]
    r12 = v6156;

    // 0x141dc5770: or r12, qword ptr [rbp - 0x28]
    r12 = t219;

    // 0x141dc5778: or r11, r12
    r11 = t220;

    // 0x141dc5782: imul r11, r8
    r11 = t221;

    // 0x141dc579b: mov rax, rdx
    rax = v7171;

    // 0x141dc57fa: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4603;

    // 0x141dc57fe: mov r9, qword ptr [rbp - 0x128]
    r9 = v4758;

    // 0x141dc583e: mov rax, qword ptr [rbp - 0xd8]
    rax = v7380;

    // 0x141dc5845: add r10, rax
    r10 = t222;

    // 0x141dc5848: sub rsi, r10
    rsi = t223;

    // 0x141dc584b: add rcx, rsi
    rcx = t224;

    // 0x141dc584e: sub r8, rax
    r8 = t225;

    // 0x141dc5851: mov r13, qword ptr [rbp - 0x80]
    r13 = v6482;

    // 0x141dc5859: sub r8, rcx
    r8 = v7644;

    // 0x141dc585c: add rcx, r10
    rcx = v7620;

    // 0x141dc5869: add rax, rcx
    rax = t226;

    // 0x141dc586c: mov r15, qword ptr [rbp - 0x10]
    r15 = v6593;

    // 0x141dc5874: add rax, r8
    rax = v7676;

    // 0x141dc5877: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5612;

    // 0x141dc587e: or rdx, qword ptr [rbp - 0x110]
    rdx = t227;

    // 0x141dc5885: or r13, qword ptr [rbp - 0x20]
    r13 = v5991;

    // 0x141dc5889: or r15, r13
    r15 = v7707;

    // 0x141dc5890: or r15, qword ptr [rbp - 8]
    r15 = t228;

    // 0x141dc5894: or rdx, qword ptr [rbp - 0x118]
    rdx = t229;

    // 0x141dc589b: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x141dc58a2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6760;

    // 0x141dc58ad: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7121;

    // 0x141dc58be: setne al
    rax = t230;

    // 0x141dc58c1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2848;

    // 0x141dc58c5: or cl, al
    rcx = t231;

    // 0x141dc58c7: movzx eax, cl
    rax = t232;

    // 0x141dc58ca: mov r14, qword ptr [rbp - 0xf0]
    r14 = v6862;

    // 0x141dc58de: imul rbx, qword ptr [rbp - 0x58]
    rbx = t233;

    // 0x141dc58ed: mov r11, qword ptr [rbp - 0x68]
    r11 = v3078;

    // 0x141dc58f1: imul rcx, r11
    rcx = t234;

    // 0x141dc58f5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x141dc58f9: sub rcx, rsi
    rcx = t235;

    // 0x141dc5906: mov r8, qword ptr [rbp - 0x40]
    r8 = v5280;

    // 0x141dc590a: imul rdx, r8
    rdx = t236;

    // 0x141dc5918: add rax, rdx
    rax = t237;

    // 0x141dc591b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5481;

    // 0x141dc5922: imul rax, r9
    rax = v7843;

    // 0x141dc592a: sub rdx, rax
    rdx = t238;

    // 0x141dc5937: add rdi, rdx
    rdi = t239;

    // 0x141dc593a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5680;

    // 0x141dc593e: imul rdi, r10
    rdi = t240;

    // 0x141dc5946: or r10, r9
    r10 = t241;

    // 0x141dc5949: imul r10, rcx
    r10 = t242;

    // 0x141dc5951: sub r11, rsi
    r11 = t243;

    // 0x141dc5954: sub r11, r10
    r11 = t244;

    // 0x141dc5957: imul r11, r15
    r11 = t245;

    // 0x141dc595f: mov r10, r15
    r10 = v7732;

    // 0x141dc5962: or r10, r14
    r10 = v7956;

    // 0x141dc5965: mov r11, r14
    r11 = v7802;

    // 0x141dc5968: imul rbx, r10
    rbx = t246;

    // 0x141dc596c: add rbx, qword ptr [rbp - 0x78]
    rbx = t247;

    // 0x141dc5975: mov rax, qword ptr [rbp - 0x98]
    rax = v3104;

    // 0x141dc597c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3013;

    // 0x141dc5980: sub rcx, rax
    rcx = t248;

    // 0x141dc5983: or r13, r9
    r13 = v7707;

    // 0x141dc5986: mov r14, qword ptr [rbp - 0x10]
    r14 = v6593;

    // 0x141dc598a: or r13, r14
    r13 = v8002;

    // 0x141dc598d: or r13, qword ptr [rbp - 0x18]
    r13 = t249;

    // 0x141dc5991: imul rcx, r13
    rcx = t250;

    // 0x141dc5999: add rcx, rax
    rcx = t251;

    // 0x141dc59c9: mov r9, qword ptr [rbp - 0x148]
    r9 = v3413;

    // 0x141dc59d7: imul rsi, r8
    rsi = t252;

    // 0x141dc59db: sub rcx, rsi
    rcx = t253;

    // 0x141dc59e8: add r8, rcx
    r8 = t254;

    // 0x141dc59f9: add rsi, rcx
    rsi = t255;

    // 0x141dc5a06: add rcx, rsi
    rcx = t256;

    // 0x141dc5a09: imul r8, r13
    r8 = t257;

    // 0x141dc5a0d: add rcx, r8
    rcx = t258;

    // 0x141dc5a18: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6901;

    // 0x141dc5a1c: or rcx, r11
    rcx = v8163;

    // 0x141dc5a1f: sub rdx, rdi
    rdx = t259;

    // 0x141dc5a2c: add rsi, rdx
    rsi = t260;

    // 0x141dc5a2f: imul rsi, qword ptr [rbp - 0x20]
    rsi = v8182;

    // 0x141dc5a38: imul rcx, rax
    rcx = t261;

    // 0x141dc5a4a: imul r13, rax
    r13 = t262;

    // 0x141dc5a4e: add r13, qword ptr [rbp - 0x90]
    r13 = t263;

    // 0x141dc5a5f: mov rax, rcx
    rax = v8205;

    // 0x141dc5a62: mov rbx, rcx
    rbx = v8205;

    // 0x141dc5a65: imul rax, rdi
    rax = t264;

    // 0x141dc5a6d: add r13, rax
    r13 = t265;

    // 0x141dc5a70: mov r15, qword ptr [rbp - 0x80]
    r15 = v6482;

    // 0x141dc5a78: sub rdx, rsi
    rdx = t266;

    // 0x141dc5a85: add rcx, rdx
    rcx = t267;

    // 0x141dc5a88: imul rcx, qword ptr [rbp - 8]
    rcx = t268;

    // 0x141dc5a91: sub rdx, rcx
    rdx = t269;

    // 0x141dc5a9e: add r8, rdx
    r8 = t270;

    // 0x141dc5aa5: or r15, r14
    r15 = v8009;

    // 0x141dc5aa8: or r15, qword ptr [rbp - 0xf8]
    r15 = v7362;

    // 0x141dc5aaf: imul r15, qword ptr [rbp - 0x160]
    r15 = t271;

    // 0x141dc5ac1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2880;

    // 0x141dc5ac8: imul r11, rsi
    r11 = t272;

    // 0x141dc5acc: add r15, r11
    r15 = t273;

    // 0x141dc5acf: mov rdi, r12
    rdi = v7746;

    // 0x141dc5b01: imul r15, qword ptr [rbp - 0x40]
    r15 = t274;

    // 0x141dc5b0a: mov rax, qword ptr [rbp - 0x158]
    rax = v4010;

    // 0x141dc5b11: add rax, r12
    rax = t275;

    // 0x141dc5b14: sub rax, r15
    rax = t276;

    // 0x141dc5b21: add r14, rax
    r14 = t277;

    // 0x141dc5b24: imul r14, qword ptr [rbp - 0xb8]
    r14 = v8416;

    // 0x141dc5b2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7714;

    // 0x141dc5b30: or rcx, qword ptr [rbp - 0x18]
    rcx = t278;

    // 0x141dc5b34: sub r12, r15
    r12 = t279;

    // 0x141dc5b37: add r12, qword ptr [rbp - 0x88]
    r12 = v8437;

    // 0x141dc5b3e: sub r12, r14
    r12 = t280;

    // 0x141dc5b4b: add rax, r12
    rax = t281;

    // 0x141dc5b4e: imul rax, rcx
    rax = t282;

    // 0x141dc5b60: add r15, r12
    r15 = t283;

    // 0x141dc5b63: add r15, r14
    r15 = t284;

    // 0x141dc5b70: add r14, r15
    r14 = t285;

    // 0x141dc5b73: add r14, rax
    r14 = t286;

    // 0x141dc5b76: mov r12, rdi
    r12 = v8349;

    // 0x141dc5b8d: imul rax, qword ptr [rbp - 0x90]
    rax = t287;

    // 0x141dc5b95: imul rax, r10
    rax = t288;

    // 0x141dc5b99: add rax, qword ptr [rbp - 0x100]
    rax = t289;

    // 0x141dc5bb4: imul rax, rsi
    rax = t290;

    // 0x141dc5bb8: imul rax, r10
    rax = t291;

    // 0x141dc5bbc: add rax, r11
    rax = t292;

    // 0x141dc5c08: add r9, qword ptr [rbp - 0xc0]
    r9 = t293;

    // 0x141dc5c0f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5280;

    // 0x141dc5c13: imul rdi, rcx
    rdi = t294;

    // 0x141dc5c17: sub r9, rdi
    r9 = t295;

    // 0x141dc5c24: add rax, r9
    rax = t296;

    // 0x141dc5c27: imul rax, qword ptr [rbp - 0x78]
    rax = t297;

    // 0x141dc5c2c: add rdi, r11
    rdi = t298;

    // 0x141dc5c39: add r11, rdi
    r11 = t299;

    // 0x141dc5c3c: add r11, rax
    r11 = t300;

    // 0x141dc5c47: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dc5c4b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7910;

    // 0x141dc5c4f: add rax, rsi
    rax = t301;

    // 0x141dc5c52: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7941;

    // 0x141dc5c56: add rsi, rax
    rsi = t302;

    // 0x141dc5c6e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3104;

    // 0x141dc5c75: imul rax, rdi
    rax = t303;

    // 0x141dc5c83: imul rbx, rsi
    rbx = t304;

    // 0x141dc5c87: add rbx, rax
    rbx = t305;

    // 0x141dc5c8a: imul rdi, rsi
    rdi = t306;

    // 0x141dc5c8e: add rdi, qword ptr [rbp - 0x30]
    rdi = t307;

    // 0x141dc5c92: add rbx, r13
    rbx = v8772;

    // 0x141dc5c95: sub rdi, r13
    rdi = v8784;

    // 0x141dc5c98: mov r11, qword ptr [rbp - 0x10]
    r11 = v6593;

    // 0x141dc5ca0: add rdi, rbx
    rdi = v8792;

    // 0x141dc5cb5: add rax, qword ptr [rbp - 0x140]
    rax = t308;

    // 0x141dc5cbc: imul rax, rcx
    rax = t309;

    // 0x141dc5cc0: mov r9, qword ptr [rbp - 0x138]
    r9 = v6185;

    // 0x141dc5cc7: sub r9, rax
    r9 = t310;

    // 0x141dc5cd4: add rdi, r9
    rdi = t311;

    // 0x141dc5cd7: imul rdi, qword ptr [rbp - 8]
    rdi = t312;

    // 0x141dc5cdc: mov r9, qword ptr [rbp - 0x120]
    r9 = v6668;

    // 0x141dc5ce3: sub r9, rax
    r9 = t313;

    // 0x141dc5ce6: sub r9, rdi
    r9 = t314;

    // 0x141dc5ce9: mov r10, r9
    r10 = v8881;

    // 0x141dc5cf6: add r9, r10
    r9 = t315;

    // 0x141dc5cf9: add rax, qword ptr [rbp - 0xd0]
    rax = t316;

    // 0x141dc5d00: add rax, rdi
    rax = t317;

    // 0x141dc5d0d: add rdi, rax
    rdi = t318;

    // 0x141dc5d14: add rdi, r9
    rdi = v8919;

    // 0x141dc5d29: mov rdi, rcx
    rdi = v8653;

    // 0x141dc5d2c: imul rdi, rax
    rdi = t319;

    // 0x141dc5d30: sub rdx, r8
    rdx = v8293;

    // 0x141dc5d33: add rdx, rax
    rdx = t320;

    // 0x141dc5d3a: add rdi, qword ptr [rbp - 0xa0]
    rdi = t321;

    // 0x141dc5d41: add rdi, qword ptr [rbp - 0x58]
    rdi = t322;

    // 0x141dc5d45: add rdi, qword ptr [rbp - 0x50]
    rdi = t323;

    // 0x141dc5d49: add rdi, qword ptr [rbp - 0x38]
    rdi = t324;

    // 0x141dc5d4d: add rdi, qword ptr [rbp - 0x20]
    rdi = t325;

    // 0x141dc5d51: add rdi, r8
    rdi = v9010;

    // 0x141dc5d54: add rdi, rdx
    rdi = v9018;

    // 0x141dc5d61: add rax, rdi
    rax = t326;

    // 0x141dc5d64: add rax, qword ptr [rbp - 0xb0]
    rax = t327;

    // 0x141dc5d72: pop rbp
    rbp = v2057;

    // 0x1403e2aa8: mov rsp, r12
    rsp = v8515;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7761;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7690;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7971;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8040;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8341;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8507;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8545;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8581;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8699;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8732;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8814;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e2ab8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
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
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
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

    // 0x14038db6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14275c945: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14275c956: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dc482d: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dc483c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xb0;
    *(uint8_t*)0x7fff001fed66 = 0x91;
    *(uint8_t*)0x7fff001fed65 = 0xcd;
    *(uint8_t*)0x7fff001fed64 = 0x4d;
    *(uint8_t*)0x7fff001fed63 = 0x72;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4b;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141dc4848: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t412;
    *(uint8_t*)0x7fff001fedd6 = t413;
    *(uint8_t*)0x7fff001fedd5 = t414;
    *(uint8_t*)0x7fff001fedd4 = t415;
    *(uint8_t*)0x7fff001fedd3 = t416;
    *(uint8_t*)0x7fff001fedd2 = t417;
    *(uint8_t*)0x7fff001fedd1 = t418;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141dc4875: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f08c53884718c2f;

    // 0x141dc487b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2848;

    // 0x141dc488c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f08c53884718c30;

    // 0x141dc48d2: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t419;
    *(uint8_t*)0x7fff001fed6e = t420;
    *(uint8_t*)0x7fff001fed6d = t421;
    *(uint8_t*)0x7fff001fed6c = t422;
    *(uint8_t*)0x7fff001fed6b = t423;
    *(uint8_t*)0x7fff001fed6a = t424;
    *(uint8_t*)0x7fff001fed69 = t425;
    *(uint64_t*)0x7fff001fed68 = v2880;

    // 0x141dc48e5: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t426;
    *(uint8_t*)0x7fff001fecd6 = t427;
    *(uint8_t*)0x7fff001fecd5 = t428;
    *(uint8_t*)0x7fff001fecd4 = t429;
    *(uint8_t*)0x7fff001fecd3 = t430;
    *(uint8_t*)0x7fff001fecd2 = t431;
    *(uint8_t*)0x7fff001fecd1 = t432;
    *(uint64_t*)0x7fff001fecd0 = v2953;

    // 0x141dc48fa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t433;
    *(uint8_t*)0x7fff001fee1e = t434;
    *(uint8_t*)0x7fff001fee1d = t435;
    *(uint8_t*)0x7fff001fee1c = t436;
    *(uint8_t*)0x7fff001fee1b = t437;
    *(uint8_t*)0x7fff001fee1a = t438;
    *(uint8_t*)0x7fff001fee19 = t439;
    *(uint64_t*)0x7fff001fee18 = v2974;

    // 0x141dc4903: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2987;

    // 0x141dc490c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x141dc4918: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t451;
    *(uint8_t*)0x7fff001fedfa = t452;
    *(uint8_t*)0x7fff001fedf9 = t453;
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x141dc4924: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x141dc4933: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3039;

    // 0x141dc4942: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t454;
    *(uint8_t*)0x7fff001feda6 = t455;
    *(uint8_t*)0x7fff001feda5 = t456;
    *(uint8_t*)0x7fff001feda4 = t457;
    *(uint8_t*)0x7fff001feda3 = t458;
    *(uint8_t*)0x7fff001feda2 = t459;
    *(uint8_t*)0x7fff001feda1 = t460;
    *(uint64_t*)0x7fff001feda0 = v3052;

    // 0x141dc4951: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v3065;

    // 0x141dc4960: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t468;
    *(uint8_t*)0x7fff001fedce = t469;
    *(uint8_t*)0x7fff001fedcd = t470;
    *(uint8_t*)0x7fff001fedcc = t471;
    *(uint8_t*)0x7fff001fedcb = t472;
    *(uint8_t*)0x7fff001fedca = t473;
    *(uint8_t*)0x7fff001fedc9 = t474;
    *(uint64_t*)0x7fff001fedc8 = v3078;

    // 0x141dc496c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v3091;

    // 0x141dc4978: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t482;
    *(uint8_t*)0x7fff001fed9e = t483;
    *(uint8_t*)0x7fff001fed9d = t484;
    *(uint8_t*)0x7fff001fed9c = t485;
    *(uint8_t*)0x7fff001fed9b = t486;
    *(uint8_t*)0x7fff001fed9a = t487;
    *(uint8_t*)0x7fff001fed99 = t488;
    *(uint64_t*)0x7fff001fed98 = v3104;

    // 0x141dc4989: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecc7 = t461;
    *(uint8_t*)0x7fff001fecc6 = t462;
    *(uint8_t*)0x7fff001fecc5 = t463;
    *(uint8_t*)0x7fff001fecc4 = t464;
    *(uint8_t*)0x7fff001fecc3 = t465;
    *(uint8_t*)0x7fff001fecc2 = t466;
    *(uint8_t*)0x7fff001fecc1 = t467;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x141dc49c1: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fecc7 = t489;
    *(uint8_t*)0x7fff001fecc6 = t490;
    *(uint8_t*)0x7fff001fecc5 = t491;
    *(uint8_t*)0x7fff001fecc4 = t492;
    *(uint8_t*)0x7fff001fecc3 = t493;
    *(uint8_t*)0x7fff001fecc2 = t494;
    *(uint8_t*)0x7fff001fecc1 = t495;
    *(uint64_t*)0x7fff001fecc0 = v2936;

    // 0x141dc49f9: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecc7 = t440;
    *(uint8_t*)0x7fff001fecc6 = t441;
    *(uint8_t*)0x7fff001fecc5 = t442;
    *(uint8_t*)0x7fff001fecc4 = t443;
    *(uint8_t*)0x7fff001fecc3 = t444;
    *(uint8_t*)0x7fff001fecc2 = t445;
    *(uint8_t*)0x7fff001fecc1 = t446;
    *(uint64_t*)0x7fff001fecc0 = v3000;

    // 0x141dc4a31: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fecc7 = t454;
    *(uint8_t*)0x7fff001fecc6 = t455;
    *(uint8_t*)0x7fff001fecc5 = t456;
    *(uint8_t*)0x7fff001fecc4 = t457;
    *(uint8_t*)0x7fff001fecc3 = t458;
    *(uint8_t*)0x7fff001fecc2 = t459;
    *(uint8_t*)0x7fff001fecc1 = t460;
    *(uint64_t*)0x7fff001fecc0 = v3052;

    // 0x141dc4a6d: mov qword ptr [r8 + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v3367;

    // 0x141dc4aa8: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001fecc7 = t447;
    *(uint8_t*)0x7fff001fecc6 = t448;
    *(uint8_t*)0x7fff001fecc5 = t449;
    *(uint8_t*)0x7fff001fecc4 = t450;
    *(uint8_t*)0x7fff001fecc3 = t451;
    *(uint8_t*)0x7fff001fecc2 = t452;
    *(uint8_t*)0x7fff001fecc1 = t453;
    *(uint64_t*)0x7fff001fecc0 = v3013;

    // 0x141dc4ae0: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecc7 = t475;
    *(uint8_t*)0x7fff001fecc6 = t476;
    *(uint8_t*)0x7fff001fecc5 = t477;
    *(uint8_t*)0x7fff001fecc4 = t478;
    *(uint8_t*)0x7fff001fecc3 = t479;
    *(uint8_t*)0x7fff001fecc2 = t480;
    *(uint8_t*)0x7fff001fecc1 = t481;
    *(uint64_t*)0x7fff001fecc0 = v3091;

    // 0x141dc4b1c: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t496;
    *(uint8_t*)0x7fff001fecc6 = t497;
    *(uint8_t*)0x7fff001fecc5 = t498;
    *(uint8_t*)0x7fff001fecc4 = t499;
    *(uint8_t*)0x7fff001fecc3 = t500;
    *(uint8_t*)0x7fff001fecc2 = t501;
    *(uint8_t*)0x7fff001fecc1 = t502;
    *(uint64_t*)0x7fff001fecc0 = v3557;

    // 0x141dc4b54: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x141dc4b90: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t503;
    *(uint8_t*)0x7fff001fecc6 = t504;
    *(uint8_t*)0x7fff001fecc5 = t505;
    *(uint8_t*)0x7fff001fecc4 = t506;
    *(uint8_t*)0x7fff001fecc3 = t507;
    *(uint8_t*)0x7fff001fecc2 = t508;
    *(uint8_t*)0x7fff001fecc1 = t509;
    *(uint64_t*)0x7fff001fecc0 = v3691;

    // 0x141dc4bcc: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecc7 = t510;
    *(uint8_t*)0x7fff001fecc6 = t511;
    *(uint8_t*)0x7fff001fecc5 = t512;
    *(uint8_t*)0x7fff001fecc4 = t513;
    *(uint8_t*)0x7fff001fecc3 = t514;
    *(uint8_t*)0x7fff001fecc2 = t515;
    *(uint8_t*)0x7fff001fecc1 = t516;
    *(uint64_t*)0x7fff001fecc0 = v3755;

    // 0x141dc4c24: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xac;
    *(uint8_t*)0x7fff001fece6 = 0xef;
    *(uint8_t*)0x7fff001fece5 = 0xd5;
    *(uint8_t*)0x7fff001fece4 = 0xc0;
    *(uint8_t*)0x7fff001fece3 = 0x34;
    *(uint8_t*)0x7fff001fece2 = 0x78;
    *(uint8_t*)0x7fff001fece1 = 0x85;
    *(uint64_t*)0x7fff001fece0 = v3787;

    // 0x141dc4c2b: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fecc0 = v3810;

    // 0x141dc4c74: cmp r13, r11
    *(bytes<0>*)<sym> = 0x198f740949aceeeb;

    // 0x141dc4c87: cmp r13, r14
    *(bytes<0>*)<sym> = 0x198f740949aceeec;

    // 0x141dc4cc6: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t517;
    *(uint8_t*)0x7fff001fecde = t518;
    *(uint8_t*)0x7fff001fecdd = t519;
    *(uint8_t*)0x7fff001fecdc = t520;
    *(uint8_t*)0x7fff001fecdb = t521;
    *(uint8_t*)0x7fff001fecda = t522;
    *(uint8_t*)0x7fff001fecd9 = t523;
    *(uint64_t*)0x7fff001fecd8 = v4010;

    // 0x141dc4cf1: mov qword ptr [rdi + r8], r14
    *(uint8_t*)0x7fff001fecc7 = t524;
    *(uint8_t*)0x7fff001fecc6 = t525;
    *(uint8_t*)0x7fff001fecc5 = t526;
    *(uint8_t*)0x7fff001fecc4 = t527;
    *(uint8_t*)0x7fff001fecc3 = t528;
    *(uint8_t*)0x7fff001fecc2 = t529;
    *(uint8_t*)0x7fff001fecc1 = t530;
    *(uint64_t*)0x7fff001fecc0 = v4059;

    // 0x141dc4d3f: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3951;

    // 0x141dc4d85: mov qword ptr [r14 + rdi], r9
    *(uint64_t*)0x7fff001fecc0 = v4228;

    // 0x141dc4dd0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3413;

    // 0x141dc4e1f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd4af3919430cc8c0;

    // 0x141dc4e2f: mov qword ptr [rdx + r9], r14
    *(uint8_t*)0x7fff001fecc7 = 0xa3;
    *(uint8_t*)0x7fff001fecc6 = 0x27;
    *(uint8_t*)0x7fff001fecc5 = 0xd6;
    *(uint8_t*)0x7fff001fecc4 = 0xf4;
    *(uint8_t*)0x7fff001fecc3 = 0x36;
    *(uint8_t*)0x7fff001fecc2 = 0xf6;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v4387;

    // 0x141dc4ec3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4446;

    // 0x141dc4eca: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4603;

    // 0x141dc4f43: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4758;

    // 0x141dc4f74: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4807;

    // 0x141dc4f83: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141dc4fb1: mov ecx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x141dc4fc4: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141dc4fe4: mov ecx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x141dc501d: mov ecx, esi
    *(bytes<0>*)<sym> = t534;

    // 0x141dc5049: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t535;
    *(uint8_t*)0x7fff001fecf6 = t536;
    *(uint8_t*)0x7fff001fecf5 = t537;
    *(uint8_t*)0x7fff001fecf4 = t538;
    *(uint8_t*)0x7fff001fecf3 = t539;
    *(uint8_t*)0x7fff001fecf2 = t540;
    *(uint8_t*)0x7fff001fecf1 = t541;
    *(uint64_t*)0x7fff001fecf0 = v5072;

    // 0x141dc5085: mov ecx, esi
    *(bytes<0>*)<sym> = t542;

    // 0x141dc50a0: cmp r12, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x141dc50d6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0x90;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0xbe;
    *(uint8_t*)0x7fff001fedeb = 0xa4;
    *(uint8_t*)0x7fff001fedea = 0xd5;
    *(uint8_t*)0x7fff001fede9 = 0x12;
    *(uint64_t*)0x7fff001fede8 = v4805;

    // 0x141dc50eb: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x141dc50f0: and r13d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141dc50f3: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t546;
    *(uint8_t*)0x7fff001fedf6 = t547;
    *(uint8_t*)0x7fff001fedf5 = t548;
    *(uint8_t*)0x7fff001fedf4 = t549;
    *(uint8_t*)0x7fff001fedf3 = t550;
    *(uint8_t*)0x7fff001fedf2 = t551;
    *(uint8_t*)0x7fff001fedf1 = t552;
    *(uint64_t*)0x7fff001fedf0 = v5280;

    // 0x141dc5121: mov ecx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141dc513d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t554;
    *(uint8_t*)0x7fff001fed1e = t555;
    *(uint8_t*)0x7fff001fed1d = t556;
    *(uint8_t*)0x7fff001fed1c = t557;
    *(uint8_t*)0x7fff001fed1b = t558;
    *(uint8_t*)0x7fff001fed1a = t559;
    *(uint8_t*)0x7fff001fed19 = t560;
    *(uint64_t*)0x7fff001fed18 = v5374;

    // 0x141dc5167: mov ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141dc5183: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t562;
    *(uint8_t*)0x7fff001fed26 = t563;
    *(uint8_t*)0x7fff001fed25 = t564;
    *(uint8_t*)0x7fff001fed24 = t565;
    *(uint8_t*)0x7fff001fed23 = t566;
    *(uint8_t*)0x7fff001fed22 = t567;
    *(uint8_t*)0x7fff001fed21 = t568;
    *(uint64_t*)0x7fff001fed20 = v5457;

    // 0x141dc5194: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5481;

    // 0x141dc51bd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v5200;

    // 0x141dc51da: mov ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x141dc51fb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t577;
    *(uint8_t*)0x7fff001fed2e = t578;
    *(uint8_t*)0x7fff001fed2d = t579;
    *(uint8_t*)0x7fff001fed2c = t580;
    *(uint8_t*)0x7fff001fed2b = t581;
    *(uint8_t*)0x7fff001fed2a = t582;
    *(uint8_t*)0x7fff001fed29 = t583;
    *(uint64_t*)0x7fff001fed28 = v5612;

    // 0x141dc5225: mov ecx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141dc522a: movzx ecx, r10b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x141dc522e: and eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x141dc5230: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t588;
    *(uint8_t*)0x7fff001fee0e = t589;
    *(uint8_t*)0x7fff001fee0d = t590;
    *(uint8_t*)0x7fff001fee0c = t591;
    *(uint8_t*)0x7fff001fee0b = t592;
    *(uint8_t*)0x7fff001fee0a = t593;
    *(uint8_t*)0x7fff001fee09 = t594;
    *(uint64_t*)0x7fff001fee08 = v5680;

    // 0x141dc528b: mov ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x141dc52bb: mov ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x141dc52fb: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141dc5334: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5991;

    // 0x141dc5366: mov ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141dc5384: cmp r15, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x141dc53ae: mov ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x141dc53b3: movzx eax, bl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x141dc53b6: and edi, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141dc53b8: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t604;
    *(uint8_t*)0x7fff001fee2e = t605;
    *(uint8_t*)0x7fff001fee2d = t606;
    *(uint8_t*)0x7fff001fee2c = t607;
    *(uint8_t*)0x7fff001fee2b = t608;
    *(uint8_t*)0x7fff001fee2a = t609;
    *(uint8_t*)0x7fff001fee29 = t610;
    *(uint64_t*)0x7fff001fee28 = v6156;

    // 0x141dc53c6: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t611;
    *(uint8_t*)0x7fff001fecfe = t612;
    *(uint8_t*)0x7fff001fecfd = t613;
    *(uint8_t*)0x7fff001fecfc = t614;
    *(uint8_t*)0x7fff001fecfb = t615;
    *(uint8_t*)0x7fff001fecfa = t616;
    *(uint8_t*)0x7fff001fecf9 = t617;
    *(uint64_t*)0x7fff001fecf8 = v6185;

    // 0x141dc54c3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6482;

    // 0x141dc5511: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb67532d1b0b43d4b;

    // 0x141dc5525: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6593;

    // 0x141dc555b: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x8b;
    *(uint8_t*)0x7fff001fed16 = 0xcd;
    *(uint8_t*)0x7fff001fed15 = 0xf7;
    *(uint8_t*)0x7fff001fed14 = 0x85;
    *(uint8_t*)0x7fff001fed13 = 0xeb;
    *(uint8_t*)0x7fff001fed12 = 0xea;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v6668;

    // 0x141dc559c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t618;
    *(uint8_t*)0x7fff001fed86 = t619;
    *(uint8_t*)0x7fff001fed85 = t620;
    *(uint8_t*)0x7fff001fed84 = t621;
    *(uint8_t*)0x7fff001fed83 = t622;
    *(uint8_t*)0x7fff001fed82 = t623;
    *(uint8_t*)0x7fff001fed81 = t624;
    *(uint64_t*)0x7fff001fed80 = v6760;

    // 0x141dc55e1: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t625;
    *(uint8_t*)0x7fff001fed36 = t626;
    *(uint8_t*)0x7fff001fed35 = t627;
    *(uint8_t*)0x7fff001fed34 = t628;
    *(uint8_t*)0x7fff001fed33 = t629;
    *(uint8_t*)0x7fff001fed32 = t630;
    *(uint8_t*)0x7fff001fed31 = t631;
    *(uint64_t*)0x7fff001fed30 = v6828;

    // 0x141dc5606: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6862;

    // 0x141dc562b: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint8_t*)0x7fff001fee03 = t636;
    *(uint8_t*)0x7fff001fee02 = t637;
    *(uint8_t*)0x7fff001fee01 = t638;
    *(uint64_t*)0x7fff001fee00 = v6901;

    // 0x141dc5668: and ebx, 0x20ba7c
    *(bytes<0>*)<sym> = t639;

    // 0x141dc5674: cmp rax, r8
    *(bytes<0>*)<sym> = t640;

    // 0x141dc567b: or r14d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x141dc567e: cmp r8, rdx
    *(bytes<0>*)<sym> = t642;

    // 0x141dc5681: adc r9d, 0
    *(bytes<0>*)<sym> = t643;

    // 0x141dc5685: sub r9d, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x141dc5688: add r9d, 0x105d3e
    *(bytes<0>*)<sym> = t645;

    // 0x141dc56b6: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t646;
    *(uint8_t*)0x7fff001fed4e = t647;
    *(uint8_t*)0x7fff001fed4d = t648;
    *(uint8_t*)0x7fff001fed4c = t649;
    *(uint8_t*)0x7fff001fed4b = t650;
    *(uint8_t*)0x7fff001fed4a = t651;
    *(uint8_t*)0x7fff001fed49 = t652;
    *(uint64_t*)0x7fff001fed48 = v7121;

    // 0x141dc56fa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7200;

    // 0x141dc5774: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t653;
    *(uint8_t*)0x7fff001fee1e = t654;
    *(uint8_t*)0x7fff001fee1d = t655;
    *(uint8_t*)0x7fff001fee1c = t656;
    *(uint8_t*)0x7fff001fee1b = t657;
    *(uint8_t*)0x7fff001fee1a = t658;
    *(uint8_t*)0x7fff001fee19 = t659;
    *(uint64_t*)0x7fff001fee18 = v7344;

    // 0x141dc577b: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t660;
    *(uint8_t*)0x7fff001fed3e = t661;
    *(uint8_t*)0x7fff001fed3d = t662;
    *(uint8_t*)0x7fff001fed3c = t663;
    *(uint8_t*)0x7fff001fed3b = t664;
    *(uint8_t*)0x7fff001fed3a = t665;
    *(uint8_t*)0x7fff001fed39 = t666;
    *(uint64_t*)0x7fff001fed38 = v7362;

    // 0x141dc5786: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t667;
    *(uint8_t*)0x7fff001fed5e = t668;
    *(uint8_t*)0x7fff001fed5d = t669;
    *(uint8_t*)0x7fff001fed5c = t670;
    *(uint8_t*)0x7fff001fed5b = t671;
    *(uint8_t*)0x7fff001fed5a = t672;
    *(uint8_t*)0x7fff001fed59 = t673;
    *(uint64_t*)0x7fff001fed58 = v7380;

    // 0x141dc5790: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc57b7: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141dc57bf: cmp rbx, r14
    *(bytes<0>*)<sym> = v7285;

    // 0x141dc57e7: cmp rbx, qword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = v7285;

    // 0x141dc5805: mov qword ptr [rdx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7543;

    // 0x141dc581c: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dc588c: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7714;

    // 0x141dc58a9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v7748;

    // 0x141dc58b4: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v7761;

    // 0x141dc58b9: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v7690;

    // 0x141dc58c7: movzx eax, cl
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x141dc5926: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t697;
    *(uint8_t*)0x7fff001fedde = t698;
    *(uint8_t*)0x7fff001feddd = t699;
    *(uint8_t*)0x7fff001feddc = t700;
    *(uint8_t*)0x7fff001feddb = t701;
    *(uint8_t*)0x7fff001fedda = t702;
    *(uint8_t*)0x7fff001fedd9 = t703;
    *(uint64_t*)0x7fff001fedd8 = v7853;

    // 0x141dc5942: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t704;
    *(uint8_t*)0x7fff001fede6 = t705;
    *(uint8_t*)0x7fff001fede5 = t706;
    *(uint8_t*)0x7fff001fede4 = t707;
    *(uint8_t*)0x7fff001fede3 = t708;
    *(uint8_t*)0x7fff001fede2 = t709;
    *(uint8_t*)0x7fff001fede1 = t710;
    *(uint64_t*)0x7fff001fede0 = v7888;

    // 0x141dc594d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t711;
    *(uint8_t*)0x7fff001fee0e = t712;
    *(uint8_t*)0x7fff001fee0d = t713;
    *(uint8_t*)0x7fff001fee0c = t714;
    *(uint8_t*)0x7fff001fee0b = t715;
    *(uint8_t*)0x7fff001fee0a = t716;
    *(uint8_t*)0x7fff001fee09 = t717;
    *(uint64_t*)0x7fff001fee08 = v7910;

    // 0x141dc595b: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t718;
    *(uint8_t*)0x7fff001fedce = t719;
    *(uint8_t*)0x7fff001fedcd = t720;
    *(uint8_t*)0x7fff001fedcc = t721;
    *(uint8_t*)0x7fff001fedcb = t722;
    *(uint8_t*)0x7fff001fedca = t723;
    *(uint8_t*)0x7fff001fedc9 = t724;
    *(uint64_t*)0x7fff001fedc8 = v7941;

    // 0x141dc5970: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t725;
    *(uint8_t*)0x7fff001fee96 = t726;
    *(uint8_t*)0x7fff001fee95 = t727;
    *(uint8_t*)0x7fff001fee94 = t728;
    *(uint8_t*)0x7fff001fee93 = t729;
    *(uint8_t*)0x7fff001fee92 = t730;
    *(uint8_t*)0x7fff001fee91 = t731;
    *(uint64_t*)0x7fff001fee90 = v7971;

    // 0x141dc5995: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t732;
    *(uint8_t*)0x7fff001fedbe = t733;
    *(uint8_t*)0x7fff001fedbd = t734;
    *(uint8_t*)0x7fff001fedbc = t735;
    *(uint8_t*)0x7fff001fedbb = t736;
    *(uint8_t*)0x7fff001fedba = t737;
    *(uint8_t*)0x7fff001fedb9 = t738;
    *(uint64_t*)0x7fff001fedb8 = v8018;

    // 0x141dc599c: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t739;
    *(uint8_t*)0x7fff001feece = t740;
    *(uint8_t*)0x7fff001feecd = t741;
    *(uint8_t*)0x7fff001feecc = t742;
    *(uint8_t*)0x7fff001feecb = t743;
    *(uint8_t*)0x7fff001feeca = t744;
    *(uint8_t*)0x7fff001feec9 = t745;
    *(uint64_t*)0x7fff001feec8 = v8040;

    // 0x141dc5a10: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t746;
    *(uint8_t*)0x7fff001feeee = t747;
    *(uint8_t*)0x7fff001feeed = t748;
    *(uint8_t*)0x7fff001feeec = t749;
    *(uint8_t*)0x7fff001feeeb = t750;
    *(uint8_t*)0x7fff001feeea = t751;
    *(uint8_t*)0x7fff001feee9 = t752;
    *(uint64_t*)0x7fff001feee8 = v8144;

    // 0x141dc5a34: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t753;
    *(uint8_t*)0x7fff001fedfe = t754;
    *(uint8_t*)0x7fff001fedfd = t755;
    *(uint8_t*)0x7fff001fedfc = t756;
    *(uint8_t*)0x7fff001fedfb = t757;
    *(uint8_t*)0x7fff001fedfa = t758;
    *(uint8_t*)0x7fff001fedf9 = t759;
    *(uint64_t*)0x7fff001fedf8 = v8190;

    // 0x141dc5a69: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t760;
    *(uint8_t*)0x7fff001fee06 = t761;
    *(uint8_t*)0x7fff001fee05 = t762;
    *(uint8_t*)0x7fff001fee04 = t763;
    *(uint8_t*)0x7fff001fee03 = t764;
    *(uint8_t*)0x7fff001fee02 = t765;
    *(uint8_t*)0x7fff001fee01 = t766;
    *(uint64_t*)0x7fff001fee00 = v8231;

    // 0x141dc5a8d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t767;
    *(uint8_t*)0x7fff001fee16 = t768;
    *(uint8_t*)0x7fff001fee15 = t769;
    *(uint8_t*)0x7fff001fee14 = t770;
    *(uint8_t*)0x7fff001fee13 = t771;
    *(uint8_t*)0x7fff001fee12 = t772;
    *(uint8_t*)0x7fff001fee11 = t773;
    *(uint64_t*)0x7fff001fee10 = v8278;

    // 0x141dc5ad2: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t774;
    *(uint8_t*)0x7fff001fef2e = t775;
    *(uint8_t*)0x7fff001fef2d = t776;
    *(uint8_t*)0x7fff001fef2c = t777;
    *(uint8_t*)0x7fff001fef2b = t778;
    *(uint8_t*)0x7fff001fef2a = t779;
    *(uint8_t*)0x7fff001fef29 = t780;
    *(uint64_t*)0x7fff001fef28 = v8341;

    // 0x141dc5b79: mov qword ptr [rdi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t781;
    *(uint8_t*)0x7fff001fef36 = t782;
    *(uint8_t*)0x7fff001fef35 = t783;
    *(uint8_t*)0x7fff001fef34 = t784;
    *(uint8_t*)0x7fff001fef33 = t785;
    *(uint8_t*)0x7fff001fef32 = t786;
    *(uint8_t*)0x7fff001fef31 = t787;
    *(uint64_t*)0x7fff001fef30 = v8507;

    // 0x141dc5ba0: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t788;
    *(uint8_t*)0x7fff001fef3e = t789;
    *(uint8_t*)0x7fff001fef3d = t790;
    *(uint8_t*)0x7fff001fef3c = t791;
    *(uint8_t*)0x7fff001fef3b = t792;
    *(uint8_t*)0x7fff001fef3a = t793;
    *(uint8_t*)0x7fff001fef39 = t794;
    *(uint64_t*)0x7fff001fef38 = v8545;

    // 0x141dc5bbf: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t795;
    *(uint8_t*)0x7fff001fef46 = t796;
    *(uint8_t*)0x7fff001fef45 = t797;
    *(uint8_t*)0x7fff001fef44 = t798;
    *(uint8_t*)0x7fff001fef43 = t799;
    *(uint8_t*)0x7fff001fef42 = t800;
    *(uint8_t*)0x7fff001fef41 = t801;
    *(uint64_t*)0x7fff001fef40 = v8581;

    // 0x141dc5c3f: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t802;
    *(uint8_t*)0x7fff001fef66 = t803;
    *(uint8_t*)0x7fff001fef65 = t804;
    *(uint8_t*)0x7fff001fef64 = t805;
    *(uint8_t*)0x7fff001fef63 = t806;
    *(uint8_t*)0x7fff001fef62 = t807;
    *(uint8_t*)0x7fff001fef61 = t808;
    *(uint64_t*)0x7fff001fef60 = v8699;

    // 0x141dc5c59: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t809;
    *(uint8_t*)0x7fff001fef96 = t810;
    *(uint8_t*)0x7fff001fef95 = t811;
    *(uint8_t*)0x7fff001fef94 = t812;
    *(uint8_t*)0x7fff001fef93 = t813;
    *(uint8_t*)0x7fff001fef92 = t814;
    *(uint8_t*)0x7fff001fef91 = t815;
    *(uint64_t*)0x7fff001fef90 = v8732;

    // 0x141dc5ca3: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v8814;

    // 0x141dc5d17: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t823;
    *(uint8_t*)0x7fff001fefde = t824;
    *(uint8_t*)0x7fff001fefdd = t825;
    *(uint8_t*)0x7fff001fefdc = t826;
    *(uint8_t*)0x7fff001fefdb = t827;
    *(uint8_t*)0x7fff001fefda = t828;
    *(uint8_t*)0x7fff001fefd9 = t829;
    *(uint64_t*)0x7fff001fefd8 = v8931;

    // 0x1403e2aab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e2ab0;

    // 0x1403e2ab8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e2abc;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;
```
