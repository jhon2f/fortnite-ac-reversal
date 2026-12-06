# Devirtualized pseudocode — chain driver_14043c47a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043c47a` |
| seed | `0x2955a368d617896a` |
| insns_emulated | `3527` |
| expected_insns | `1274` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x111e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1192 |
| raw mem_writes | 5679 |
| stmts after lifting | 2573 |
| constant-only writes before fold | 1269 |
| constant-only writes after fold  | 1269 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 678 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1120
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3131)
    t2 = zext<?>(v3134)
    t3 = concat(extract<63:8>(v3169), (extract<7:0>(v3134) ^ 0x1))
    t4 = concat(extract<63:8>(v2054), 0x0)
    t5 = concat(0x0, (extract<7:0>(v3134) ^ 0x1))
    t6 = zext<?>(v3528)
    t7 = (v3529 * v3533)
    t8 = (v3572 - v3535)
    t9 = (v3590 + v3535)
   t10 = (v3598 + v3606)
   t11 = (v3702 * v3710)
   t12 = (v3718 - v3712)
   t13 = (v3734 + v3726)
   t14 = (v3744 + v3712)
   t15 = (v3752 + v3760)
   t16 = (v3807 - v3805)
   t17 = (v3817 - v3796)
   t18 = (v3827 + v3819)
   t19 = (v3837 - v3562)
   t20 = (v3850 + v3796)
   t21 = (v3858 - v3868)
   t22 = (v3883 + v3875)
   t23 = (v3897 * v3710)
   t24 = (v3909 - v3905)
   t25 = (v3925 + v3917)
   t26 = (v3935 + v3905)
   t27 = (v3943 + v3951)
   t28 = (v4043 - v4045)
   t29 = (v4047 + v4036)
   t30 = (v4063 + v4055)
   t31 = concat(0x0, (0x1 | (extract<7:0>(v3134) ^ 0x1)))
   t32 = zext<?>(v4529)
   t33 = (v4530 * v4504)
   t34 = (v4484 + v4532)
   t35 = (v4545 - v4532)
   t36 = (v4569 + v4561)
   t37 = (v3809 - v4581)
   t38 = (v4596 + v4588)
   t39 = (v4606 + v4581)
   t40 = (v4618 - v4553)
   t41 = zext<?>(v4649)
   t42 = (v4647 >> 0x20)
   t43 = (v4610 + v4620)
   t44 = (v4628 + v4667)
   t45 = (v4659 - v4667)
   t46 = (v4731 + v4716)
   t47 = zext<?>(v4793)
   t48 = (v4806 >> 0x14)
   t49 = zext<?>(v4919)
   t50 = zext<?>(v4927)
   t51 = zext<?>(v4935)
   t52 = (v4943 >> 0x15)
   t53 = zext<?>(v4963)
   t54 = zext<?>(v4966)
   t55 = concat(0x0, (((~(v4983) & ~(v4987)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5008)
   t57 = zext<?>(v5017)
   t58 = (v5030 << 0x15)
   t59 = (v4936 | v5042)
   t60 = (v5069 >> 0x29)
   t61 = zext<?>(v5105)
   t62 = zext<?>(v5113)
   t63 = (v5056 >> 0x2a)
   t64 = zext<?>(v5148)
   t65 = zext<?>(v5157)
   t66 = concat(0x0, (((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((v5209 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5213)
   t69 = zext<?>(v5216)
   t70 = zext<?>(v5224)
   t71 = (v5290 & v5049)
   t72 = zext<?>(v5315)
   t73 = zext<?>(v5326)
   t74 = zext<?>(v5350)
   t75 = (v5342 << 0x2a)
   t76 = (v5292 | v5358)
   t77 = (v5374 >> 0x3f)
   t78 = zext<?>(v5392)
   t79 = (v5400 >> 0x3e)
   t80 = concat(0x0, (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v5209 == 1) ? 0x1 : 0x0) & v5186))
   t82 = concat(0x0, ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186)))
   t83 = concat(extract<63:8>(v5372), ((v5467 == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v5372), (((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))))
   t85 = concat(extract<63:8>(v5372), ((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v5372), (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376)))
   t87 = concat(extract<63:8>(v5423), 0x0)
   t88 = concat(0x0, (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376)))
   t89 = zext<?>(v5563)
   t90 = (v5564 << 0x3f)
   t91 = ((extract<0:0>((v5365 >> 0x3f)) == 0) ? v5365 : (v5365 & (v5365 - 0x8000000000000000)))
   t92 = (v5574 | v5566)
   t93 = (v5576 - v5596)
   t94 = (v5614 + v5604)
   t95 = (v5652 - v5626)
   t96 = (v5668 + v5660)
   t97 = (v5626 + v5612)
   t98 = (v5686 + v5678)
   t99 = (v5723 ^ v5719)
  t100 = (v5725 * v5719)
  t101 = (v5736 >> 0x3c)
  t102 = (v5745 >> 0x20)
  t103 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
  t104 = (v5754 ^ v5732)
  t105 = (v5770 ^ v5768)
  t106 = (v5772 * v5768)
  t107 = (v5783 >> 0x3c)
  t108 = (v5792 >> 0x20)
  t109 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t110 = (v5761 * v5719)
  t111 = (v5801 ^ v5779)
  t112 = (v5812 * v5768)
  t113 = (v5808 ^ v5819)
  t114 = (v5832 ^ v5830)
  t115 = (v5834 * v5830)
  t116 = (v5845 >> 0x3c)
  t117 = (v5854 >> 0x20)
  t118 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t119 = (v5870 ^ v5823)
  t120 = (v5863 ^ v5841)
  t121 = (v5879 * v5830)
  t122 = (v5886 ^ v5819)
  t123 = (v5897 ^ v5890)
  t124 = (v5899 | v5872)
  t125 = (v5915 ^ v5913)
  t126 = (v5917 * v5913)
  t127 = (v5928 >> 0x3c)
  t128 = (v5937 >> 0x20)
  t129 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t130 = (v5946 ^ v5924)
  t131 = (v5953 * v5913)
  t132 = (v5960 ^ v5819)
  t133 = (v5971 ^ v5964)
  t134 = (v5984 * v5992)
  t135 = (v6011 * v6009)
  t136 = (v6017 + v6013)
  t137 = (v5973 | v5906)
  t138 = concat(0x0, ((v6032 == 0) ? 0x1 : 0x0))
  t139 = zext<?>(v6038)
  t140 = (v6072 ^ v6070)
  t141 = (v6076 * v6070)
  t142 = (v6087 >> 0x3c)
  t143 = (v6096 >> 0x20)
  t144 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t145 = (v6105 ^ v6083)
  t146 = (v6121 ^ v6119)
  t147 = (v6123 * v6119)
  t148 = (v6134 >> 0x3c)
  t149 = (v6143 >> 0x20)
  t150 = (v6145 >> (zext<64>(extract<7:0>(v6136)) & 0x3f))
  t151 = (v6112 * v6070)
  t152 = (v6152 ^ v6130)
  t153 = (v6163 * v6119)
  t154 = (v6159 ^ v6170)
  t155 = (v6183 ^ v6181)
  t156 = (v6187 * v6181)
  t157 = (v6198 >> 0x3c)
  t158 = (v6207 >> 0x20)
  t159 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t160 = (v6223 ^ v6174)
  t161 = (v6216 ^ v6194)
  t162 = (v6232 * v6181)
  t163 = (v6239 ^ v6170)
  t164 = (v6250 ^ v6243)
  t165 = (v6306 + v6298)
  t166 = (v6252 | v6225)
  t167 = concat(extract<63:8>(v6324), ((v6329 == 1) ? 0x1 : 0x0))
  t168 = (v6335 ^ v6333)
  t169 = (v6348 * v6333)
  t170 = (v6359 >> 0x3c)
  t171 = (v6368 >> 0x20)
  t172 = (v6370 >> (zext<64>(extract<7:0>(v6361)) & 0x3f))
  t173 = (v6377 ^ v6355)
  t174 = (v6384 * v6333)
  t175 = concat(0x0, (0x1 & ((v6329 == 1) ? 0x1 : 0x0)))
  t176 = (v6391 ^ v6170)
  t177 = concat(0x0, ((v6424 == 1) ? 0x1 : 0x0))
  t178 = (v6432 ^ v6430)
  t179 = (v6434 * v6430)
  t180 = (v6445 >> 0x3c)
  t181 = (v6454 >> 0x20)
  t182 = (v6456 >> (zext<64>(extract<7:0>(v6447)) & 0x3f))
  t183 = zext<?>(v6471)
  t184 = zext<?>(v6474)
  t185 = (v6463 ^ v6441)
  t186 = (v6493 * v6430)
  t187 = (v6500 ^ v6170)
  t188 = (v6316 + v6504)
  t189 = (v6522 - v6322)
  t190 = (v6534 + v6526)
  t191 = (v6536 * v6475)
  t192 = (v6524 + v6544)
  t193 = (v6574 - v6548)
  t194 = (v6595 + v6587)
  t195 = (v6316 + v6656)
  t196 = (v6700 - v6561)
  t197 = (v6702 - v6544)
  t198 = (v6732 ^ v6730)
  t199 = (v6734 * v6730)
  t200 = (v6745 >> 0x3c)
  t201 = (v6754 >> 0x20)
  t202 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t203 = (v6770 + v6718)
  t204 = (v6763 ^ v6741)
  t205 = (v6780 * v6730)
  t206 = (v6793 ^ v6791)
  t207 = (v6795 * v6791)
  t208 = (v6806 >> 0x3c)
  t209 = (v6815 >> 0x20)
  t210 = (v6817 >> (zext<64>(extract<7:0>(v6808)) & 0x3f))
  t211 = (v6824 ^ v6802)
  t212 = (v6831 * v6791)
  t213 = (v6838 ^ v6787)
  t214 = (v6849 ^ v6842)
  t215 = (v6860 ^ v6858)
  t216 = (v6862 * v6858)
  t217 = (v6873 >> 0x3c)
  t218 = (v6882 >> 0x20)
  t219 = (v6884 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t220 = (v6891 ^ v6869)
  t221 = (v6898 * v6858)
  t222 = (v6905 ^ v6787)
  t223 = (v6918 ^ v6916)
  t224 = (v6920 * v6916)
  t225 = (v6931 >> 0x3c)
  t226 = (v6940 >> 0x20)
  t227 = (v6942 >> (zext<64>(extract<7:0>(v6933)) & 0x3f))
  t228 = (v6956 ^ v6909)
  t229 = (v6958 | v6851)
  t230 = (v6949 ^ v6927)
  t231 = (v6972 * v6916)
  t232 = (v6979 ^ v6787)
  t233 = (v6990 ^ v6983)
  t234 = (v6992 | v6965)
  t235 = concat(0x0, ((v7037 == 1) ? 0x1 : 0x0))
  t236 = (v6726 ^ v7178)
  t237 = (v7180 * v7178)
  t238 = (v7191 >> 0x3c)
  t239 = (v7200 >> 0x20)
  t240 = (v7202 >> (zext<64>(extract<7:0>(v7193)) & 0x3f))
  t241 = concat(extract<63:8>(v6983), 0x77)
  t242 = (v7209 ^ v7187)
  t243 = (v7231 * v7178)
  t244 = (v7238 ^ v6787)
  t245 = (v7242 + v6316)
  t246 = (v7249 - v6524)
  t247 = (v7257 - v6544)
  t248 = (v7289 + v7281)
  t249 = (v7299 + v7041)
  t250 = (v7309 + v6548)
  t251 = (v7343 + v7341)
  t252 = (v7494 - v7504)
  t253 = (v7516 * v7555)
  t254 = (v7562 + v7508)
  t255 = -(v7576)
  t256 = (v7578 * v7438)
  t257 = (v7590 - v7576)
  t258 = (v7592 - v7586)
  t259 = (v7586 + v7576)
  t260 = (v7616 | v7553)
  t261 = (v7600 * v7630)
  t262 = (v7648 + v7608)
  t263 = zext<?>(v7677)
  t264 = zext<?>(v7685)
  t265 = zext<?>(v7698)
  t266 = zext<?>(v7703)
  t267 = zext<?>(v7711)
  t268 = (v7739 >> 0x1d)
  t269 = zext<?>(v7748)
  t270 = zext<?>(v7751)
  t271 = zext<?>(v7759)
  t272 = zext<?>(v7762)
  t273 = concat(0x0, (((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v7822)
  t275 = (v7823 << 0x1d)
  t276 = zext<?>(v7847)
  t277 = zext<?>(v7855)
  t278 = (v7872 >> 0x3a)
  t279 = concat(0x0, extract<7:0>(v7874))
  t280 = concat(extract<63:8>(v7752), 0x0)
  t281 = concat(extract<63:8>(v7848), (((~(v7933) & ~(v7937)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v7941)
  t283 = zext<?>(v7950)
  t284 = concat(extract<63:8>(v7856), ((v7964 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, ((((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0) & ((v7964 == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, (((((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0) & ((v7964 == 1) ? 0x1 : 0x0)) | (((~(v7933) & ~(v7937)) == 1) ? 0x1 : 0x0)))
  t287 = concat(0x0, ((((((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0) & ((v7964 == 1) ? 0x1 : 0x0)) | (((~(v7933) & ~(v7937)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7874)))
  t288 = concat(0x0, (extract<7:0>(v7874) - ((((((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0) & ((v7964 == 1) ? 0x1 : 0x0)) | (((~(v7933) & ~(v7937)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7874))))
  t289 = zext<?>(v8015)
  t290 = (v8016 << 0x3a)
  t291 = (v7840 & v8025)
  t292 = (v8027 | v8018)
  t293 = -(v8034)
  t294 = (v8322 * v8330)
  t295 = (v8336 - v8034)
  t296 = (v8338 - v8332)
  t297 = (v8346 * v8354)
  t298 = (v8356 + v8332)
  t299 = (v8360 + v8034)
  t300 = (v8465 * v3805)
  t301 = (v8410 * v8330)
  t302 = (v8461 - v8477)
  t303 = (v8467 - v8477)
  t304 = (v8531 - v8507)
  t305 = (v8507 + v8543)
  t306 = (v8515 + v8543)
  t307 = (v8523 - v8543)
  t308 = -(v8555)
  t309 = (v8579 * v8581)
  t310 = (v8563 - v8583)
  t311 = (v8595 + v8587)
  t312 = (v8547 + v8583)
  t313 = (v8571 - v8583)
  t314 = (v8679 ^ v8698)
  t315 = (v8698 - v8689)
  t316 = (v8715 + v8707)
  t317 = (v8756 + v8764)
  t318 = (v8789 - v8787)
  t319 = (v8799 + v8791)
  t320 = (v8811 + v8819)
  t321 = (v8842 * v8700)
  t322 = (v8848 * v8700)
  t323 = (v8850 + v6185)
  t324 = (v8862 + v8844)
  t325 = (v8919 * v8354)
  t326 = (v8950 + v6504)
  t327 = (v8952 * v8581)
  t328 = (v8960 + v8964)
  t329 = (v8974 - v8966)
  t330 = (v8998 - v8990)
  t331 = (v9008 + v8990)
  t332 = (v9111 * v8330)
  t333 = (v9123 * v8330)
  t334 = (v9129 + v9125)
  t335 = (v9151 + v9143)
  t336 = (v9143 - v9161)
  t337 = (v9173 + v9165)
  t338 = (v9175 * v8581)
  t339 = (v9165 - v9183)
  t340 = (v9195 + v9187)
  t341 = (v9217 + v9209)
  t342 = (v9241 + v9239)
  t343 = (v9119 + v2794)
  t344 = (v9263 + v9161)
  t345 = (v9271 + v9183)
  t346 = (v9311 + v9303)
  t347 = (v9313 + v7411)
  t348 = extract<63:56>(v2048)
  t349 = extract<55:48>(v2048)
  t350 = extract<47:40>(v2048)
  t351 = extract<39:32>(v2048)
  t352 = extract<31:24>(v2048)
  t353 = extract<23:16>(v2048)
  t354 = extract<15:8>(v2048)
  t355 = extract<63:56>(v2050)
  t356 = extract<55:48>(v2050)
  t357 = extract<47:40>(v2050)
  t358 = extract<39:32>(v2050)
  t359 = extract<31:24>(v2050)
  t360 = extract<23:16>(v2050)
  t361 = extract<15:8>(v2050)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2058)
  t370 = extract<55:48>(v2058)
  t371 = extract<47:40>(v2058)
  t372 = extract<39:32>(v2058)
  t373 = extract<31:24>(v2058)
  t374 = extract<23:16>(v2058)
  t375 = extract<15:8>(v2058)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2051)
  t384 = extract<55:48>(v2051)
  t385 = extract<47:40>(v2051)
  t386 = extract<39:32>(v2051)
  t387 = extract<31:24>(v2051)
  t388 = extract<23:16>(v2051)
  t389 = extract<15:8>(v2051)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2057)
  t405 = extract<55:48>(v2057)
  t406 = extract<47:40>(v2057)
  t407 = extract<39:32>(v2057)
  t408 = extract<31:24>(v2057)
  t409 = extract<23:16>(v2057)
  t410 = extract<15:8>(v2057)
  t411 = extract<63:56>(v2403)
  t412 = extract<55:48>(v2403)
  t413 = extract<47:40>(v2403)
  t414 = extract<39:32>(v2403)
  t415 = extract<31:24>(v2403)
  t416 = extract<23:16>(v2403)
  t417 = extract<15:8>(v2403)
  t418 = extract<63:56>(v2059)
  t419 = extract<55:48>(v2059)
  t420 = extract<47:40>(v2059)
  t421 = extract<39:32>(v2059)
  t422 = extract<31:24>(v2059)
  t423 = extract<23:16>(v2059)
  t424 = extract<15:8>(v2059)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v3090)
  t433 = extract<55:48>(v3090)
  t434 = extract<47:40>(v3090)
  t435 = extract<39:32>(v3090)
  t436 = extract<31:24>(v3090)
  t437 = extract<23:16>(v3090)
  t438 = extract<15:8>(v3090)
  t439 = extract<31:0>(v3090)
  t440 = (v3131 >> 0x1f)
  t441 = extract<63:56>(v3135)
  t442 = extract<55:48>(v3135)
  t443 = extract<47:40>(v3135)
  t444 = extract<39:32>(v3135)
  t445 = extract<31:24>(v3134)
  t446 = extract<23:16>(v3134)
  t447 = extract<15:8>(v3134)
  t448 = (extract<7:0>(v3134) ^ 0x1)
  t449 = zext<?>(v3527)
  t450 = extract<63:56>(v3612)
  t451 = extract<55:48>(v3612)
  t452 = extract<47:40>(v3612)
  t453 = extract<39:32>(v3612)
  t454 = extract<31:24>(v3612)
  t455 = extract<23:16>(v3612)
  t456 = extract<15:8>(v3612)
  t457 = extract<63:56>(v3775)
  t458 = extract<55:48>(v3775)
  t459 = extract<47:40>(v3775)
  t460 = extract<39:32>(v3775)
  t461 = extract<31:24>(v3775)
  t462 = extract<23:16>(v3775)
  t463 = extract<15:8>(v3775)
  t464 = extract<63:56>(v3805)
  t465 = extract<55:48>(v3805)
  t466 = extract<47:40>(v3805)
  t467 = extract<39:32>(v3805)
  t468 = extract<31:24>(v3805)
  t469 = extract<23:16>(v3805)
  t470 = extract<15:8>(v3805)
  t471 = extract<63:56>(v3955)
  t472 = extract<55:48>(v3955)
  t473 = extract<47:40>(v3955)
  t474 = extract<39:32>(v3955)
  t475 = extract<31:24>(v3955)
  t476 = extract<23:16>(v3955)
  t477 = extract<15:8>(v3955)
  t478 = (0x1 | (extract<7:0>(v3134) ^ 0x1))
  t479 = zext<?>(v4528)
  t480 = extract<31:0>(v4647)
  t481 = extract<63:56>(v4697)
  t482 = extract<55:48>(v4697)
  t483 = extract<47:40>(v4697)
  t484 = extract<39:32>(v4697)
  t485 = extract<31:24>(v4697)
  t486 = extract<23:16>(v4697)
  t487 = extract<15:8>(v4697)
  t488 = extract<31:0>(v4774)
  t489 = (extract<31:0>(v4774) & 0x1fffff)
  t490 = (v4793 & 0x1fffff)
  t491 = extract<31:0>(v4947)
  t492 = (extract<31:0>(v4947) & 0x1fffff)
  t493 = (v4919 - v4927)
  t494 = (v4963 + extract<31:0>(v4989))
  t495 = extract<31:0>(v4989)
  t496 = extract<63:56>(v4945)
  t497 = extract<55:48>(v4945)
  t498 = extract<47:40>(v4945)
  t499 = extract<39:32>(v4945)
  t500 = extract<31:24>(v4945)
  t501 = extract<23:16>(v4945)
  t502 = extract<15:8>(v4945)
  t503 = (v5008 & 0x1fffff)
  t504 = extract<31:0>(v5121)
  t505 = (extract<31:0>(v5121) & 0x1fffff)
  t506 = (v4966 - v5105)
  t507 = (v5017 & 0x1fffff)
  t508 = extract<31:0>(v5211)
  t509 = (v5213 & v5017)
  t510 = (v5216 | extract<31:0>(v5180))
  t511 = (v5148 + v5224)
  t512 = (v5315 & 0x1fffff)
  t513 = (0x1fffff & v5315)
  t514 = extract<31:0>(v5376)
  t515 = (v5157 - v5326)
  t516 = (v5224 & 0x1fffff)
  t517 = (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376))
  t518 = zext<?>(v5562)
  t519 = extract<63:56>(v5576)
  t520 = extract<55:48>(v5576)
  t521 = extract<47:40>(v5576)
  t522 = extract<39:32>(v5576)
  t523 = extract<31:24>(v5576)
  t524 = extract<23:16>(v5576)
  t525 = extract<15:8>(v5576)
  t526 = extract<63:56>(v5700)
  t527 = extract<55:48>(v5700)
  t528 = extract<47:40>(v5700)
  t529 = extract<39:32>(v5700)
  t530 = extract<31:24>(v5700)
  t531 = extract<23:16>(v5700)
  t532 = extract<15:8>(v5700)
  t533 = extract<63:56>(v5994)
  t534 = extract<55:48>(v5994)
  t535 = extract<47:40>(v5994)
  t536 = extract<39:32>(v5994)
  t537 = extract<31:24>(v5994)
  t538 = extract<23:16>(v5994)
  t539 = extract<15:8>(v5994)
  t540 = (extract<31:0>(v6036) & v3134)
  t541 = extract<63:56>(v6185)
  t542 = extract<55:48>(v6185)
  t543 = extract<47:40>(v6185)
  t544 = extract<39:32>(v6185)
  t545 = extract<31:24>(v6185)
  t546 = extract<23:16>(v6185)
  t547 = extract<15:8>(v6185)
  t548 = (v6402 - v6409)
  t549 = (0x1 & ((v6329 == 1) ? 0x1 : 0x0))
  t550 = zext<?>(v6470)
  t551 = (extract<31:0>(v6428) & v6471)
  t552 = extract<63:56>(v6475)
  t553 = extract<55:48>(v6475)
  t554 = extract<47:40>(v6475)
  t555 = extract<39:32>(v6475)
  t556 = extract<31:24>(v6474)
  t557 = extract<23:16>(v6474)
  t558 = extract<15:8>(v6474)
  t559 = extract<63:56>(v6504)
  t560 = extract<55:48>(v6504)
  t561 = extract<47:40>(v6504)
  t562 = extract<39:32>(v6504)
  t563 = extract<31:24>(v6504)
  t564 = extract<23:16>(v6504)
  t565 = extract<15:8>(v6504)
  t566 = extract<63:56>(v6548)
  t567 = extract<55:48>(v6548)
  t568 = extract<47:40>(v6548)
  t569 = extract<39:32>(v6548)
  t570 = extract<31:24>(v6548)
  t571 = extract<23:16>(v6548)
  t572 = extract<15:8>(v6548)
  t573 = extract<63:56>(v6524)
  t574 = extract<55:48>(v6524)
  t575 = extract<47:40>(v6524)
  t576 = extract<39:32>(v6524)
  t577 = extract<31:24>(v6524)
  t578 = extract<23:16>(v6524)
  t579 = extract<15:8>(v6524)
  t580 = extract<63:56>(v6316)
  t581 = extract<55:48>(v6316)
  t582 = extract<47:40>(v6316)
  t583 = extract<39:32>(v6316)
  t584 = extract<31:24>(v6316)
  t585 = extract<23:16>(v6316)
  t586 = extract<15:8>(v6316)
  t587 = extract<63:56>(v7056)
  t588 = extract<55:48>(v7056)
  t589 = extract<47:40>(v7056)
  t590 = extract<39:32>(v7056)
  t591 = extract<31:24>(v7056)
  t592 = extract<23:16>(v7056)
  t593 = extract<15:8>(v7056)
  t594 = extract<63:56>(v7069)
  t595 = extract<55:48>(v7069)
  t596 = extract<47:40>(v7069)
  t597 = extract<39:32>(v7069)
  t598 = extract<31:24>(v7069)
  t599 = extract<23:16>(v7069)
  t600 = extract<15:8>(v7069)
  t601 = extract<63:56>(v7082)
  t602 = extract<55:48>(v7082)
  t603 = extract<47:40>(v7082)
  t604 = extract<39:32>(v7082)
  t605 = extract<31:24>(v7082)
  t606 = extract<23:16>(v7082)
  t607 = extract<15:8>(v7082)
  t608 = extract<63:56>(v7095)
  t609 = extract<55:48>(v7095)
  t610 = extract<47:40>(v7095)
  t611 = extract<39:32>(v7095)
  t612 = extract<31:24>(v7095)
  t613 = extract<23:16>(v7095)
  t614 = extract<15:8>(v7095)
  t615 = extract<63:56>(v7411)
  t616 = extract<55:48>(v7411)
  t617 = extract<47:40>(v7411)
  t618 = extract<39:32>(v7411)
  t619 = extract<31:24>(v7411)
  t620 = extract<23:16>(v7411)
  t621 = extract<15:8>(v7411)
  t622 = extract<63:56>(v7630)
  t623 = extract<55:48>(v7630)
  t624 = extract<47:40>(v7630)
  t625 = extract<39:32>(v7630)
  t626 = extract<31:24>(v7630)
  t627 = extract<23:16>(v7630)
  t628 = extract<15:8>(v7630)
  t629 = extract<63:56>(v7652)
  t630 = extract<55:48>(v7652)
  t631 = extract<47:40>(v7652)
  t632 = extract<39:32>(v7652)
  t633 = extract<31:24>(v7652)
  t634 = extract<23:16>(v7652)
  t635 = extract<15:8>(v7652)
  t636 = extract<31:0>(v7675)
  t637 = (v7698 & 0x1fffffff)
  t638 = (v7685 & 0x1fffffff)
  t639 = extract<31:0>(v7741)
  t640 = (v7748 & 0x1fffffff)
  t641 = -(v7711)
  t642 = -(extract<31:0>(v7802))
  t643 = (v7759 & 0x1fffffff)
  t644 = (v7822 & 0x1fffffff)
  t645 = (v7855 - v7847)
  t646 = (v7762 + extract<31:0>(v7802))
  t647 = -(v7941)
  t648 = (v7950 & 0x1fffffff)
  t649 = (extract<7:0>(v7874) - ((((((~(v7796) & ~(v7800)) == 1) ? 0x1 : 0x0) & ((v7964 == 1) ? 0x1 : 0x0)) | (((~(v7933) & ~(v7937)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7874)))
  t650 = zext<?>(v8014)
  t651 = extract<63:56>(v8163)
  t652 = extract<55:48>(v8163)
  t653 = extract<47:40>(v8163)
  t654 = extract<39:32>(v8163)
  t655 = extract<31:24>(v8163)
  t656 = extract<23:16>(v8163)
  t657 = extract<15:8>(v8163)
  t658 = extract<63:56>(v8244)
  t659 = extract<55:48>(v8244)
  t660 = extract<47:40>(v8244)
  t661 = extract<39:32>(v8244)
  t662 = extract<31:24>(v8244)
  t663 = extract<23:16>(v8244)
  t664 = extract<15:8>(v8244)
  t665 = extract<63:56>(v7566)
  t666 = extract<55:48>(v7566)
  t667 = extract<47:40>(v7566)
  t668 = extract<39:32>(v7566)
  t669 = extract<31:24>(v7566)
  t670 = extract<23:16>(v7566)
  t671 = extract<15:8>(v7566)
  t672 = extract<63:56>(v8276)
  t673 = extract<55:48>(v8276)
  t674 = extract<47:40>(v8276)
  t675 = extract<39:32>(v8276)
  t676 = extract<31:24>(v8276)
  t677 = extract<23:16>(v8276)
  t678 = extract<15:8>(v8276)
  t679 = extract<63:56>(v8368)
  t680 = extract<55:48>(v8368)
  t681 = extract<47:40>(v8368)
  t682 = extract<39:32>(v8368)
  t683 = extract<31:24>(v8368)
  t684 = extract<23:16>(v8368)
  t685 = extract<15:8>(v8368)
  t686 = extract<63:56>(v8649)
  t687 = extract<55:48>(v8649)
  t688 = extract<47:40>(v8649)
  t689 = extract<39:32>(v8649)
  t690 = extract<31:24>(v8649)
  t691 = extract<23:16>(v8649)
  t692 = extract<15:8>(v8649)
  t693 = extract<63:56>(v8768)
  t694 = extract<55:48>(v8768)
  t695 = extract<47:40>(v8768)
  t696 = extract<39:32>(v8768)
  t697 = extract<31:24>(v8768)
  t698 = extract<23:16>(v8768)
  t699 = extract<15:8>(v8768)
  t700 = extract<63:56>(v8823)
  t701 = extract<55:48>(v8823)
  t702 = extract<47:40>(v8823)
  t703 = extract<39:32>(v8823)
  t704 = extract<31:24>(v8823)
  t705 = extract<23:16>(v8823)
  t706 = extract<15:8>(v8823)
  t707 = extract<63:56>(v8866)
  t708 = extract<55:48>(v8866)
  t709 = extract<47:40>(v8866)
  t710 = extract<39:32>(v8866)
  t711 = extract<31:24>(v8866)
  t712 = extract<23:16>(v8866)
  t713 = extract<15:8>(v8866)
  t714 = extract<63:56>(v8931)
  t715 = extract<55:48>(v8931)
  t716 = extract<47:40>(v8931)
  t717 = extract<39:32>(v8931)
  t718 = extract<31:24>(v8931)
  t719 = extract<23:16>(v8931)
  t720 = extract<15:8>(v8931)
  t721 = extract<63:56>(v9024)
  t722 = extract<55:48>(v9024)
  t723 = extract<47:40>(v9024)
  t724 = extract<39:32>(v9024)
  t725 = extract<31:24>(v9024)
  t726 = extract<23:16>(v9024)
  t727 = extract<15:8>(v9024)
  t728 = extract<7:0>(v9387)
  t729 = (0x2 * extract<7:0>(v9387))
  t730 = (0x3 * extract<7:0>(v9387))
  t731 = (0x4 * extract<7:0>(v9387))
  t732 = (0x5 * extract<7:0>(v9387))
  t733 = (0x6 * extract<7:0>(v9387))
  t734 = (0x7 * extract<7:0>(v9387))
  t735 = (0x8 * extract<7:0>(v9387))
  t736 = (0x9 * extract<7:0>(v9387))
  t737 = (0xa * extract<7:0>(v9387))
  t738 = (0xb * extract<7:0>(v9387))
  t739 = (0xc * extract<7:0>(v9387))
  t740 = (0xd * extract<7:0>(v9387))
  t741 = (0xe * extract<7:0>(v9387))
  t742 = (0xf * extract<7:0>(v9387))
  t743 = (0x10 * extract<7:0>(v9387))
  t744 = (0x11 * extract<7:0>(v9387))
  t745 = (0x12 * extract<7:0>(v9387))
  t746 = (0x13 * extract<7:0>(v9387))
  t747 = (0x14 * extract<7:0>(v9387))
  t748 = (0x15 * extract<7:0>(v9387))
  t749 = (0x16 * extract<7:0>(v9387))
  t750 = (0x17 * extract<7:0>(v9387))
  t751 = (0x18 * extract<7:0>(v9387))
  t752 = (0x19 * extract<7:0>(v9387))
  t753 = (0x1a * extract<7:0>(v9387))
  t754 = (0x1b * extract<7:0>(v9387))
  t755 = (0x1c * extract<7:0>(v9387))
  t756 = (0x1d * extract<7:0>(v9387))
  t757 = (0x1e * extract<7:0>(v9387))
  t758 = (0x1f * extract<7:0>(v9387))
  t759 = (0x20 * extract<7:0>(v9387))
  t760 = (0x21 * extract<7:0>(v9387))
  t761 = (0x22 * extract<7:0>(v9387))
  t762 = (0x23 * extract<7:0>(v9387))
  t763 = (0x24 * extract<7:0>(v9387))
  t764 = (0x25 * extract<7:0>(v9387))
  t765 = (0x26 * extract<7:0>(v9387))
  t766 = (0x27 * extract<7:0>(v9387))
  t767 = (0x28 * extract<7:0>(v9387))
  t768 = (0x29 * extract<7:0>(v9387))
  t769 = (0x2a * extract<7:0>(v9387))
  t770 = (0x2b * extract<7:0>(v9387))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a442c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14053c7ce: mov rbp, rsp
    rbp = v2770;

    // 0x14053c7dd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14053c7ec: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14053c7f4: mov r10, r12
    r10 = v2673;

    // 0x14053c808: mov r11, rax
    r11 = v2824;

    // 0x14053c820: mov rdi, rsi
    rdi = v2792;

    // 0x14053c82a: mov rcx, rdi
    rcx = v2857;

    // 0x14053c831: mov rax, rdi
    rax = v2857;

    // 0x14053c853: mov rdi, rsi
    rdi = v2792;

    // 0x14053c85d: mov rcx, rdi
    rcx = v2927;

    // 0x14053c864: mov r8, rdi
    r8 = v2927;

    // 0x14053c88f: mov r8, rsi
    r8 = v2792;

    // 0x14053c899: mov rcx, r8
    rcx = v2994;

    // 0x14053c8a0: mov r9, r8
    r9 = v2994;

    // 0x14053c8ce: mov r8, rsi
    r8 = v2792;

    // 0x14053c8d8: mov rcx, r8
    rcx = v3068;

    // 0x14053c8df: mov r9, r8
    r9 = v3068;

    // 0x14053c8e6: mov r10, qword ptr [r10 + 0x88]
    r10 = v2058;

    // 0x14053c908: mov edx, r10d
    rdx = t1;

    // 0x14053c90b: shr edx, 0x1f
    rdx = t2;

    // 0x14053c922: mov r12d, edx
    r12 = t2;

    // 0x14053c925: xor r12b, 1
    r12 = t3;

    // 0x14053c934: mov rdx, rsi
    rdx = v2792;

    // 0x14053c93b: mov rax, rsi
    rax = v2792;

    // 0x14053c977: sete r14b
    r14 = t4;

    // 0x14053c9fa: or al, r12b
    rax = t5;

    // 0x14053c9fd: movzx eax, al
    rax = t6;

    // 0x14053ca00: mov r12, qword ptr [rbp - 0x28]
    r12 = v2886;

    // 0x14053ca08: imul rax, rdi
    rax = t7;

    // 0x14053ca1e: mov rdi, rdx
    rdi = v3556;

    // 0x14053ca28: mov r15, qword ptr [rbp - 0x88]
    r15 = v2794;

    // 0x14053ca35: sub rcx, rax
    rcx = t8;

    // 0x14053ca38: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2824;

    // 0x14053ca3f: add rdx, rax
    rdx = t9;

    // 0x14053ca42: imul rcx, rdi
    rcx = v3580;

    // 0x14053ca46: mov r9, rdi
    r9 = v3558;

    // 0x14053ca49: add rdx, rcx
    rdx = t10;

    // 0x14053ca5d: mov rcx, r12
    rcx = v3531;

    // 0x14053ca95: add rcx, rdi
    rcx = v3679;

    // 0x14053ca98: mov r11, qword ptr [rbp - 0x80]
    r11 = v3135;

    // 0x14053ca9c: imul rcx, r11
    rcx = t11;

    // 0x14053caa0: mov rax, r8
    rax = v3564;

    // 0x14053caa6: sub rax, rcx
    rax = t12;

    // 0x14053cab3: add rdi, rax
    rdi = t13;

    // 0x14053cab9: add rdx, rcx
    rdx = t14;

    // 0x14053cabc: imul rdi, r9
    rdi = v3736;

    // 0x14053cac4: add rdx, rdi
    rdx = t15;

    // 0x14053cad8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x14053cadc: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2057;

    // 0x14053caea: sub r14, rdx
    r14 = t16;

    // 0x14053caed: mov rcx, r14
    rcx = v3809;

    // 0x14053caf0: sub rcx, rax
    rcx = t17;

    // 0x14053cafd: add rdi, rcx
    rdi = t18;

    // 0x14053cb00: mov rcx, rdx
    rcx = v3805;

    // 0x14053cb0a: sub rcx, r15
    rcx = t19;

    // 0x14053cb0d: add rcx, rax
    rcx = t20;

    // 0x14053cb1d: sub rcx, r10
    rcx = t21;

    // 0x14053cb2a: add rax, rcx
    rax = t22;

    // 0x14053cb31: add rax, rdi
    rax = v3885;

    // 0x14053cb34: imul rax, r11
    rax = t23;

    // 0x14053cb3b: sub r8, rax
    r8 = t24;

    // 0x14053cb48: add rcx, r8
    rcx = t25;

    // 0x14053cb4e: add r10, rax
    r10 = t26;

    // 0x14053cb51: imul rcx, r9
    rcx = v3927;

    // 0x14053cb55: add r10, rcx
    r10 = t27;

    // 0x14053cb9d: mov rcx, rdx
    rcx = v3805;

    // 0x14053cba7: sub rcx, rdx
    rcx = t28;

    // 0x14053cbaa: add rcx, rax
    rcx = t29;

    // 0x14053cbb7: add r9, rcx
    r9 = t30;

    // 0x14053cbc7: mov rax, r12
    rax = v3531;

    // 0x14053cbda: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x14053cbeb: mov rdi, rax
    rdi = v4102;

    // 0x14053cbee: mov r12, rax
    r12 = v4102;

    // 0x14053cbf1: xor rdi, rsi
    rdi = v4104;

    // 0x14053cbf8: mov rcx, rdi
    rcx = v4117;

    // 0x14053cbff: mov rax, rdi
    rax = v4117;

    // 0x14053cc13: mov rdx, r12
    rdx = v4108;

    // 0x14053cc16: xor rdx, r11
    rdx = v4146;

    // 0x14053cc1d: mov rcx, rdx
    rcx = v4157;

    // 0x14053cc24: mov rbx, rdx
    rbx = v4157;

    // 0x14053cc56: mov rdi, r12
    rdi = v4108;

    // 0x14053cc59: xor rdi, rax
    rdi = v4224;

    // 0x14053cc60: mov rcx, rdi
    rcx = v4235;

    // 0x14053cc67: mov r11, rdi
    r11 = v4235;

    // 0x14053cc99: or rcx, rsi
    rcx = v4217;

    // 0x14053cca9: mov rdi, r12
    rdi = v4108;

    // 0x14053ccac: xor rdi, rsi
    rdi = v4333;

    // 0x14053ccb3: mov rcx, rdi
    rcx = v4344;

    // 0x14053ccba: mov r11, rdi
    r11 = v4344;

    // 0x14053cce5: mov rdx, rcx
    rdx = v4405;

    // 0x14053cce8: mov rax, qword ptr [rbp - 0x88]
    rax = v2794;

    // 0x14053cd09: imul r8, rdx
    r8 = v4094;

    // 0x14053cd0d: mov r9, rdx
    r9 = v4412;

    // 0x14053cd17: mov r11, rcx
    r11 = v4461;

    // 0x14053cd27: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x14053cd2b: mov rcx, qword ptr [rbx + 0xa8]
    rcx = v2315;

    // 0x14053cd4c: mov rax, qword ptr [rbp - 0x18]
    rax = v3516;

    // 0x14053cd52: or al, byte ptr [rbp - 0x40]
    rax = t31;

    // 0x14053cd55: movzx eax, al
    rax = t32;

    // 0x14053cd58: imul rax, rsi
    rax = t33;

    // 0x14053cd6c: add rdi, rax
    rdi = t34;

    // 0x14053cd6f: sub rdx, rax
    rdx = t35;

    // 0x14053cd7c: add rax, rdx
    rax = t36;

    // 0x14053cd8c: sub r14, rcx
    r14 = t37;

    // 0x14053cd99: add rsi, r14
    rsi = t38;

    // 0x14053cd9c: imul rsi, r9
    rsi = v4598;

    // 0x14053cda0: add rsi, rcx
    rsi = t39;

    // 0x14053cda3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3805;

    // 0x14053cdaa: sub rdx, rdi
    rdx = t40;

    // 0x14053cdad: mov r10, rdi
    r10 = v4553;

    // 0x14053cdb9: mov rdi, qword ptr [rbx + 0xf8]
    rdi = v2053;

    // 0x14053cdc0: mov r8d, edi
    r8 = t41;

    // 0x14053cdc3: shr rdi, cl
    rdi = t42;

    // 0x14053cdc6: add rsi, rdx
    rsi = t43;

    // 0x14053cdc9: imul rax, qword ptr [rbp - 0x30]
    rax = v4571;

    // 0x14053cdce: mov rdx, r12
    rdx = v4108;

    // 0x14053cde2: add r10, rax
    r10 = t44;

    // 0x14053cdec: sub rsi, rax
    rsi = t45;

    // 0x14053cdfc: add rax, rsi
    rax = t46;

    // 0x14053cdff: mov rsi, rax
    rsi = v4733;

    // 0x14053ce0d: add rdi, r8
    rdi = v4747;

    // 0x14053ce10: add rdx, rdi
    rdx = v4758;

    // 0x14053ce13: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x14053ce20: lea r9d, [rdx + rdi]
    r9 = t47;

    // 0x14053ce24: mov eax, r9d
    rax = t47;

    // 0x14053ce27: sub r9d, ecx
    r9 = t47;

    // 0x14053ce2a: mov r15, rdi
    r15 = v4774;

    // 0x14053ce2d: shr r15, 0x14
    r15 = t48;

    // 0x14053ce31: mov rcx, rdx
    rcx = v4766;

    // 0x14053ce3b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4021;

    // 0x14053ce7f: mov rcx, rdi
    rcx = v4774;

    // 0x14053ce82: and edi, r11d
    rdi = t49;

    // 0x14053ce85: and eax, r11d
    rax = t50;

    // 0x14053ce88: and r9d, r11d
    r9 = t51;

    // 0x14053ce8b: mov rsi, rcx
    rsi = v4917;

    // 0x14053ce8e: mov r13, rcx
    r13 = v4917;

    // 0x14053ce91: shr rsi, 0x15
    rsi = t52;

    // 0x14053ce95: mov rcx, rdx
    rcx = v4766;

    // 0x14053ce9c: lea r8d, [rcx + rsi]
    r8 = t53;

    // 0x14053cea0: and esi, r11d
    rsi = t54;

    // 0x14053cea7: seta bl
    rbx = t55;

    // 0x14053ceb3: add r8d, ebx
    r8 = t56;

    // 0x14053ceb6: mov r12d, ebx
    r12 = t57;

    // 0x14053ceb9: mov ebx, r8d
    rbx = t56;

    // 0x14053cebc: sub r8d, r15d
    r8 = t56;

    // 0x14053cebf: sub r8d, edi
    r8 = t56;

    // 0x14053cec5: mov r10d, r8d
    r10 = t56;

    // 0x14053cec8: shl r8, 0x15
    r8 = t58;

    // 0x14053cecc: or r9, r8
    r9 = t59;

    // 0x14053cecf: mov r8, r13
    r8 = v4945;

    // 0x14053ced6: mov rdi, r13
    rdi = v4945;

    // 0x14053ced9: shr rdi, 0x29
    rdi = t60;

    // 0x14053cedd: mov rax, rdx
    rax = v4766;

    // 0x14053ceea: and ebx, r11d
    rbx = t61;

    // 0x14053ceed: and r10d, r11d
    r10 = t62;

    // 0x14053cef0: shr r8, 0x2a
    r8 = t63;

    // 0x14053cef4: mov rax, rdx
    rax = v4766;

    // 0x14053ceff: add eax, r8d
    rax = t64;

    // 0x14053cf02: and r8d, r11d
    r8 = t65;

    // 0x14053cf0a: seta r13b
    r13 = t66;

    // 0x14053cf12: add ecx, r12d
    rcx = t57;

    // 0x14053cf1d: sete dil
    rdi = t67;

    // 0x14053cf21: mov esi, edi
    rsi = t68;

    // 0x14053cf23: and esi, r12d
    rsi = t69;

    // 0x14053cf26: or esi, r13d
    rsi = t70;

    // 0x14053cf59: and r14, r9
    r14 = t71;

    // 0x14053cf65: add eax, esi
    rax = t72;

    // 0x14053cf67: mov r10d, eax
    r10 = t72;

    // 0x14053cf6a: and r10d, r11d
    r10 = t73;

    // 0x14053cf6d: sub eax, dword ptr [rbp - 0x38]
    rax = t72;

    // 0x14053cf70: sub eax, r9d
    rax = t72;

    // 0x14053cf73: and r11d, eax
    r11 = t74;

    // 0x14053cf76: shl rax, 0x2a
    rax = t75;

    // 0x14053cf7a: or r14, rax
    r14 = t76;

    // 0x14053cf7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4945;

    // 0x14053cf81: mov r15, rcx
    r15 = v5372;

    // 0x14053cf84: shr r15, 0x3f
    r15 = t77;

    // 0x14053cf88: mov rax, rdx
    rax = v4766;

    // 0x14053cf8f: xor r15d, eax
    r15 = t78;

    // 0x14053cf92: mov rax, rcx
    rax = v5372;

    // 0x14053cf95: shr rax, 0x3e
    rax = t79;

    // 0x14053cf9f: xor eax, r15d
    rax = t78;

    // 0x14053cfa5: seta dl
    rdx = t80;

    // 0x14053cfa8: and dil, byte ptr [rbp - 0x48]
    rdi = t81;

    // 0x14053cfac: or r13b, dil
    r13 = t82;

    // 0x14053cfaf: add esi, dword ptr [rbp - 0x50]
    rsi = t70;

    // 0x14053cfb8: sete cl
    rcx = t83;

    // 0x14053cfbb: and cl, r13b
    rcx = t84;

    // 0x14053cfbe: or cl, dl
    rcx = t85;

    // 0x14053cfc0: xor cl, al
    rcx = t86;

    // 0x14053cfc5: seta al
    rax = t87;

    // 0x14053cfe7: xor dl, cl
    rdx = t88;

    // 0x14053cfe9: movzx eax, dl
    rax = t89;

    // 0x14053cfec: shl rax, 0x3f
    rax = t90;

    // 0x14053cff0: btr r14, 0x3f
    r14 = t91;

    // 0x14053cff5: or r14, rax
    r14 = t92;

    // 0x14053cfff: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4897;

    // 0x14053d00a: sub r14, rcx
    r14 = t93;

    // 0x14053d00d: mov rsi, rcx
    rsi = v5596;

    // 0x14053d01a: add rcx, r14
    rcx = t94;

    // 0x14053d01d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3610;

    // 0x14053d021: imul rcx, r15
    rcx = v5616;

    // 0x14053d02f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2807;

    // 0x14053d043: sub rax, rcx
    rax = t95;

    // 0x14053d050: add rdx, rax
    rdx = t96;

    // 0x14053d053: add rcx, rsi
    rcx = t97;

    // 0x14053d060: add rax, rcx
    rax = t98;

    // 0x14053d068: add rax, rdx
    rax = v5688;

    // 0x14053d07c: mov r10, qword ptr [rbp - 0x70]
    r10 = v3090;

    // 0x14053d080: mov rax, r10
    rax = v5721;

    // 0x14053d083: xor rax, rsi
    rax = t99;

    // 0x14053d086: imul rax, rsi
    rax = t100;

    // 0x14053d08a: mov rcx, rax
    rcx = v5732;

    // 0x14053d08d: shr rcx, 0x3c
    rcx = t101;

    // 0x14053d091: mov rdx, rax
    rdx = v5732;

    // 0x14053d094: shr rdx, 0x20
    rdx = t102;

    // 0x14053d098: shr rdx, cl
    rdx = t103;

    // 0x14053d09b: xor rdx, rax
    rdx = t104;

    // 0x14053d0a8: mov r8, r10
    r8 = v5721;

    // 0x14053d0ab: xor r8, rdi
    r8 = t105;

    // 0x14053d0ae: imul r8, rdi
    r8 = t106;

    // 0x14053d0b2: mov rcx, r8
    rcx = v5779;

    // 0x14053d0b5: shr rcx, 0x3c
    rcx = t107;

    // 0x14053d0b9: mov rax, r8
    rax = v5779;

    // 0x14053d0bc: shr rax, 0x20
    rax = t108;

    // 0x14053d0c0: shr rax, cl
    rax = t109;

    // 0x14053d0c3: imul rdx, rsi
    rdx = t110;

    // 0x14053d0c7: xor rax, r8
    rax = t111;

    // 0x14053d0ca: imul rax, rdi
    rax = t112;

    // 0x14053d0ce: xor rdx, rax
    rdx = t113;

    // 0x14053d0db: mov rdi, r10
    rdi = v5721;

    // 0x14053d0de: xor rdi, rsi
    rdi = t114;

    // 0x14053d0e1: imul rdi, rsi
    rdi = t115;

    // 0x14053d0e5: mov rcx, rdi
    rcx = v5841;

    // 0x14053d0e8: shr rcx, 0x3c
    rcx = t116;

    // 0x14053d0ec: mov r8, rdi
    r8 = v5841;

    // 0x14053d0ef: shr r8, 0x20
    r8 = t117;

    // 0x14053d0f3: shr r8, cl
    r8 = t118;

    // 0x14053d100: xor rcx, rdx
    rcx = t119;

    // 0x14053d103: xor r8, rdi
    r8 = t120;

    // 0x14053d106: imul r8, rsi
    r8 = t121;

    // 0x14053d10a: xor r8, rax
    r8 = t122;

    // 0x14053d117: xor rdx, r8
    rdx = t123;

    // 0x14053d11a: or rdx, rcx
    rdx = t124;

    // 0x14053d127: mov r8, r10
    r8 = v5721;

    // 0x14053d12a: xor r8, rsi
    r8 = t125;

    // 0x14053d12d: imul r8, rsi
    r8 = t126;

    // 0x14053d131: mov rcx, r8
    rcx = v5924;

    // 0x14053d134: shr rcx, 0x3c
    rcx = t127;

    // 0x14053d138: mov rdi, r8
    rdi = v5924;

    // 0x14053d13b: shr rdi, 0x20
    rdi = t128;

    // 0x14053d13f: shr rdi, cl
    rdi = t129;

    // 0x14053d142: xor rdi, r8
    rdi = t130;

    // 0x14053d145: imul rdi, rsi
    rdi = t131;

    // 0x14053d149: xor rdi, rax
    rdi = t132;

    // 0x14053d156: xor rax, rdi
    rax = t133;

    // 0x14053d16b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3135;

    // 0x14053d16f: imul rsi, rcx
    rsi = t134;

    // 0x14053d184: mov r11, rcx
    r11 = v5992;

    // 0x14053d187: imul r11, rsi
    r11 = t135;

    // 0x14053d195: add r13, r11
    r13 = t136;

    // 0x14053d198: or rax, rdx
    rax = t137;

    // 0x14053d1a0: setne al
    rax = t138;

    // 0x14053d1a3: and eax, ecx
    rax = t139;

    // 0x14053d1a8: mov r12, rax
    r12 = v6046;

    // 0x14053d1af: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14053d1b3: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x14053d1c4: mov rax, rcx
    rax = v6068;

    // 0x14053d1c7: mov r10, rcx
    r10 = v6068;

    // 0x14053d1ca: xor rax, rsi
    rax = t140;

    // 0x14053d1cd: imul rax, rsi
    rax = t141;

    // 0x14053d1d1: mov rcx, rax
    rcx = v6083;

    // 0x14053d1d4: shr rcx, 0x3c
    rcx = t142;

    // 0x14053d1d8: mov rdx, rax
    rdx = v6083;

    // 0x14053d1db: shr rdx, 0x20
    rdx = t143;

    // 0x14053d1df: shr rdx, cl
    rdx = t144;

    // 0x14053d1e2: xor rdx, rax
    rdx = t145;

    // 0x14053d1ef: mov r8, r10
    r8 = v6074;

    // 0x14053d1f2: xor r8, rdi
    r8 = t146;

    // 0x14053d1f5: imul r8, rdi
    r8 = t147;

    // 0x14053d1f9: mov rcx, r8
    rcx = v6130;

    // 0x14053d1fc: shr rcx, 0x3c
    rcx = t148;

    // 0x14053d200: mov rax, r8
    rax = v6130;

    // 0x14053d203: shr rax, 0x20
    rax = t149;

    // 0x14053d207: shr rax, cl
    rax = t150;

    // 0x14053d20a: imul rdx, rsi
    rdx = t151;

    // 0x14053d20e: xor rax, r8
    rax = t152;

    // 0x14053d211: imul rax, rdi
    rax = t153;

    // 0x14053d215: xor rdx, rax
    rdx = t154;

    // 0x14053d222: mov rdi, r10
    rdi = v6074;

    // 0x14053d225: mov rbx, r10
    rbx = v6074;

    // 0x14053d228: xor rdi, rsi
    rdi = t155;

    // 0x14053d22b: imul rdi, rsi
    rdi = t156;

    // 0x14053d22f: mov rcx, rdi
    rcx = v6194;

    // 0x14053d232: shr rcx, 0x3c
    rcx = t157;

    // 0x14053d236: mov r8, rdi
    r8 = v6194;

    // 0x14053d239: shr r8, 0x20
    r8 = t158;

    // 0x14053d23d: shr r8, cl
    r8 = t159;

    // 0x14053d24a: xor rcx, rdx
    rcx = t160;

    // 0x14053d24d: xor r8, rdi
    r8 = t161;

    // 0x14053d250: imul r8, rsi
    r8 = t162;

    // 0x14053d254: xor r8, rax
    r8 = t163;

    // 0x14053d261: xor rdx, r8
    rdx = t164;

    // 0x14053d272: mov r10, r9
    r10 = v5632;

    // 0x14053d275: mov r9, r15
    r9 = v5624;

    // 0x14053d27f: sub r11, r13
    r11 = v6013;

    // 0x14053d28c: add rdi, r11
    rdi = t165;

    // 0x14053d28f: mov r15, r11
    r15 = v6298;

    // 0x14053d292: imul rdi, rsi
    rdi = v6308;

    // 0x14053d296: mov r11, rdi
    r11 = v6318;

    // 0x14053d299: or rdx, rcx
    rdx = t166;

    // 0x14053d29c: sete dl
    rdx = t167;

    // 0x14053d2a9: mov rdi, rbx
    rdi = v6185;

    // 0x14053d2b0: xor rdi, rsi
    rdi = t168;

    // 0x14053d2b3: imul rdi, rsi
    rdi = t169;

    // 0x14053d2b7: mov rcx, rdi
    rcx = v6355;

    // 0x14053d2ba: shr rcx, 0x3c
    rcx = t170;

    // 0x14053d2be: mov r8, rdi
    r8 = v6355;

    // 0x14053d2c1: shr r8, 0x20
    r8 = t171;

    // 0x14053d2c5: shr r8, cl
    r8 = t172;

    // 0x14053d2c8: xor r8, rdi
    r8 = t173;

    // 0x14053d2cb: imul r8, rsi
    r8 = t174;

    // 0x14053d2cf: and r9b, dl
    r9 = t175;

    // 0x14053d2d2: xor r8, rax
    r8 = t176;

    // 0x14053d2e4: sete dl
    rdx = t177;

    // 0x14053d2e7: mov r8, rdx
    r8 = v6426;

    // 0x14053d2f4: mov rsi, rbx
    rsi = v6185;

    // 0x14053d2f7: xor rsi, rdx
    rsi = t178;

    // 0x14053d2fa: imul rsi, rdx
    rsi = t179;

    // 0x14053d2fe: mov rcx, rsi
    rcx = v6441;

    // 0x14053d301: shr rcx, 0x3c
    rcx = t180;

    // 0x14053d305: mov rdi, rsi
    rdi = v6441;

    // 0x14053d308: shr rdi, 0x20
    rdi = t181;

    // 0x14053d30c: shr rdi, cl
    rdi = t182;

    // 0x14053d30f: movzx ecx, r9b
    rcx = t183;

    // 0x14053d313: and r8d, ecx
    r8 = t184;

    // 0x14053d31a: xor rdi, rsi
    rdi = t185;

    // 0x14053d31d: imul rdi, rdx
    rdi = t186;

    // 0x14053d321: xor rdi, rax
    rdi = t187;

    // 0x14053d32b: lea rax, [r15 + rdi]
    rax = t188;

    // 0x14053d32f: mov rcx, r11
    rcx = v6322;

    // 0x14053d332: sub rax, r11
    rax = t189;

    // 0x14053d33f: add r11, rax
    r11 = t190;

    // 0x14053d342: imul r11, r8
    r11 = t191;

    // 0x14053d346: lea rdx, [rcx + r11]
    rdx = t192;

    // 0x14053d351: mov r8, rcx
    r8 = v6524;

    // 0x14053d35b: mov rax, r15
    rax = v6316;

    // 0x14053d365: sub rax, rdx
    rax = t193;

    // 0x14053d372: add r13, rax
    r13 = t194;

    // 0x14053d37f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4108;

    // 0x14053d386: xor rdx, rax
    rdx = v6605;

    // 0x14053d38d: mov rcx, rdx
    rcx = v6616;

    // 0x14053d394: mov rsi, rdx
    rsi = v6616;

    // 0x14053d3b0: mov rax, qword ptr [rbp - 0x10]
    rax = v4021;

    // 0x14053d3c2: lea rdi, [r15 + rsi]
    rdi = t195;

    // 0x14053d3c6: sub rdi, r8
    rdi = t196;

    // 0x14053d3c9: sub rdi, r11
    rdi = t197;

    // 0x14053d3cc: sub rdi, r13
    rdi = v6710;

    // 0x14053d3cf: mov rdx, qword ptr [r14 + 0x50]
    rdx = v2054;

    // 0x14053d3d3: mov r10, r14
    r10 = v6066;

    // 0x14053d3e0: mov r14, rdx
    r14 = v6726;

    // 0x14053d3e3: xor r14, rbx
    r14 = t198;

    // 0x14053d3e6: imul r14, rbx
    r14 = t199;

    // 0x14053d3ea: mov rcx, r14
    rcx = v6741;

    // 0x14053d3ed: shr rcx, 0x3c
    rcx = t200;

    // 0x14053d3f1: mov rax, r14
    rax = v6741;

    // 0x14053d3f4: shr rax, 0x20
    rax = t201;

    // 0x14053d3f8: shr rax, cl
    rax = t202;

    // 0x14053d405: add r9, rdi
    r9 = t203;

    // 0x14053d408: xor rax, r14
    rax = t204;

    // 0x14053d40b: imul rax, rbx
    rax = t205;

    // 0x14053d419: mov rbx, rdx
    rbx = v6726;

    // 0x14053d41c: xor rbx, rdi
    rbx = t206;

    // 0x14053d41f: imul rbx, rdi
    rbx = t207;

    // 0x14053d423: mov rcx, rbx
    rcx = v6802;

    // 0x14053d426: shr rcx, 0x3c
    rcx = t208;

    // 0x14053d42a: mov r14, rbx
    r14 = v6802;

    // 0x14053d42d: shr r14, 0x20
    r14 = t209;

    // 0x14053d431: shr r14, cl
    r14 = t210;

    // 0x14053d434: xor r14, rbx
    r14 = t211;

    // 0x14053d437: imul r14, rdi
    r14 = t212;

    // 0x14053d43b: xor r14, rax
    r14 = t213;

    // 0x14053d448: xor rdi, r14
    rdi = t214;

    // 0x14053d455: mov r15, rdx
    r15 = v6726;

    // 0x14053d458: xor r15, r14
    r15 = t215;

    // 0x14053d45b: imul r15, r14
    r15 = t216;

    // 0x14053d45f: mov rcx, r15
    rcx = v6869;

    // 0x14053d462: shr rcx, 0x3c
    rcx = t217;

    // 0x14053d466: mov rbx, r15
    rbx = v6869;

    // 0x14053d469: shr rbx, 0x20
    rbx = t218;

    // 0x14053d46d: shr rbx, cl
    rbx = t219;

    // 0x14053d470: xor rbx, r15
    rbx = t220;

    // 0x14053d473: imul rbx, r14
    rbx = t221;

    // 0x14053d477: xor rbx, rax
    rbx = t222;

    // 0x14053d484: mov r15, rdx
    r15 = v6726;

    // 0x14053d487: xor r15, r14
    r15 = t223;

    // 0x14053d48a: imul r15, r14
    r15 = t224;

    // 0x14053d48e: mov rcx, r15
    rcx = v6927;

    // 0x14053d491: shr rcx, 0x3c
    rcx = t225;

    // 0x14053d495: mov r12, r15
    r12 = v6927;

    // 0x14053d498: shr r12, 0x20
    r12 = t226;

    // 0x14053d49c: shr r12, cl
    r12 = t227;

    // 0x14053d4a9: xor rcx, rbx
    rcx = t228;

    // 0x14053d4ac: or rcx, rdi
    rcx = t229;

    // 0x14053d4af: xor r12, r15
    r12 = t230;

    // 0x14053d4b2: imul r12, r14
    r12 = t231;

    // 0x14053d4b6: xor r12, rax
    r12 = t232;

    // 0x14053d4c3: xor rdi, r12
    rdi = t233;

    // 0x14053d4c6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4412;

    // 0x14053d4ca: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4021;

    // 0x14053d4dc: or rdi, rcx
    rdi = t234;

    // 0x14053d4df: mov rcx, r10
    rcx = v6728;

    // 0x14053d4e2: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x14053d4ec: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x14053d4f0: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x14053d4f8: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x14053d506: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x14053d511: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x14053d529: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3612;

    // 0x14053d53f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3775;

    // 0x14053d555: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3955;

    // 0x14053d56b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4108;

    // 0x14053d572: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4302;

    // 0x14053d57d: sete r8b
    r8 = t235;

    // 0x14053d58b: xor rdx, rdi
    rdx = t236;

    // 0x14053d58e: imul rdx, rdi
    rdx = t237;

    // 0x14053d592: mov rcx, rdx
    rcx = v7187;

    // 0x14053d595: shr rcx, 0x3c
    rcx = t238;

    // 0x14053d599: mov rbx, rdx
    rbx = v7187;

    // 0x14053d59c: shr rbx, 0x20
    rbx = t239;

    // 0x14053d5a0: shr rbx, cl
    rbx = t240;

    // 0x14053d5a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4833;

    // 0x14053d5aa: mov r12b, byte ptr [rbp - 1]
    r12 = t241;

    // 0x14053d5b5: xor rbx, rdx
    rbx = t242;

    // 0x14053d5b8: imul rbx, rdi
    rbx = t243;

    // 0x14053d5bc: xor rbx, rax
    rbx = t244;

    // 0x14053d5bf: add rbx, qword ptr [rbp - 0xe0]
    rbx = t245;

    // 0x14053d5c6: sub rbx, qword ptr [rbp - 0xd8]
    rbx = t246;

    // 0x14053d5cd: sub rbx, r11
    rbx = t247;

    // 0x14053d5d0: sub rbx, r13
    rbx = v7265;

    // 0x14053d5d3: sub rbx, r9
    rbx = v7273;

    // 0x14053d5e0: add rdx, rbx
    rdx = t248;

    // 0x14053d5e3: mov rax, qword ptr [rbp - 0x100]
    rax = v5994;

    // 0x14053d5ea: add rax, r10
    rax = t249;

    // 0x14053d5ed: add rax, qword ptr [rbp - 0xf0]
    rax = v7301;

    // 0x14053d5f4: add rax, qword ptr [rbp - 0xe8]
    rax = t250;

    // 0x14053d5fb: add rax, r13
    rax = v7317;

    // 0x14053d5fe: add rax, r9
    rax = v7325;

    // 0x14053d601: mov rcx, rax
    rcx = v7333;

    // 0x14053d60e: add rax, rcx
    rax = t251;

    // 0x14053d611: mov rdi, rax
    rdi = v7345;

    // 0x14053d614: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x14053d623: mov r11, qword ptr [rbp - 0x68]
    r11 = v7129;

    // 0x14053d627: mov rsi, r11
    rsi = v7374;

    // 0x14053d62d: mov rax, qword ptr [rbp - 0x48]
    rax = v7112;

    // 0x14053d634: mov r9, r8
    r9 = v7224;

    // 0x14053d642: add rdi, rdx
    rdi = v7353;

    // 0x14053d649: sub rax, rsi
    rax = v7387;

    // 0x14053d64c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3135;

    // 0x14053d654: add rax, rsi
    rax = v7378;

    // 0x14053d657: sub r15, rax
    r15 = v7054;

    // 0x14053d65a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6046;

    // 0x14053d65e: mov rcx, rsi
    rcx = v7460;

    // 0x14053d665: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6185;

    // 0x14053d669: sub rdx, rax
    rdx = v7468;

    // 0x14053d66c: add rax, rcx
    rax = v7464;

    // 0x14053d66f: sub rdx, rcx
    rdx = v7470;

    // 0x14053d672: sub r15, rcx
    r15 = v7452;

    // 0x14053d675: mov r8, qword ptr [rbp - 0x70]
    r8 = v6280;

    // 0x14053d679: imul rdx, r8
    rdx = v7486;

    // 0x14053d67d: add rax, rdx
    rax = v7504;

    // 0x14053d680: sub r15, rdx
    r15 = t252;

    // 0x14053d683: or r9, qword ptr [rbp - 0x28]
    r9 = v7003;

    // 0x14053d68e: mov r10, r9
    r10 = v7524;

    // 0x14053d691: or r10, qword ptr [rbp - 0x30]
    r10 = v6683;

    // 0x14053d695: mov rcx, r10
    rcx = v7544;

    // 0x14053d698: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6475;

    // 0x14053d69c: or rcx, rdx
    rcx = v7553;

    // 0x14053d69f: imul r15, rcx
    r15 = t253;

    // 0x14053d6a3: add r15, rax
    r15 = t254;

    // 0x14053d6a6: mov rax, qword ptr [rbp - 0x20]
    rax = v7146;

    // 0x14053d6aa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4945;

    // 0x14053d6ae: sub rax, rcx
    rax = t255;

    // 0x14053d6b1: imul rax, rdi
    rax = t256;

    // 0x14053d6b5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7056;

    // 0x14053d6b9: sub rdi, rcx
    rdi = t257;

    // 0x14053d6bc: sub rdi, rax
    rdi = t258;

    // 0x14053d6bf: add rax, rcx
    rax = t259;

    // 0x14053d6c2: or r10, r8
    r10 = v7502;

    // 0x14053d6c5: or r10, rdx
    r10 = t260;

    // 0x14053d6c8: or r10, rsi
    r10 = v7623;

    // 0x14053d6d2: imul rdi, r10
    rdi = t261;

    // 0x14053d6d6: add rdi, rax
    rdi = t262;

    // 0x14053d6dd: mov rcx, r11
    rcx = v7374;

    // 0x14053d6e2: mov r10, qword ptr [rbp - 0x58]
    r10 = v7082;

    // 0x14053d6e6: or eax, r10d
    rax = t263;

    // 0x14053d6e9: lea edi, [r11 + r10]
    rdi = t264;

    // 0x14053d6ed: mov ecx, edi
    rcx = t264;

    // 0x14053d6f1: mov edx, r10d
    rdx = t265;

    // 0x14053d6f9: and edx, eax
    rdx = t266;

    // 0x14053d6fb: and ecx, eax
    rcx = t267;

    // 0x14053d705: mov r9, r11
    r9 = v7374;

    // 0x14053d708: mov r12, r11
    r12 = v7374;

    // 0x14053d70f: mov r8, r10
    r8 = v7675;

    // 0x14053d712: shr r8, 0x1d
    r8 = t268;

    // 0x14053d716: mov r14d, r8d
    r14 = t269;

    // 0x14053d719: and r14d, r13d
    r14 = t270;

    // 0x14053d71c: lea r11d, [r9 + r8]
    r11 = t271;

    // 0x14053d720: or r8d, r9d
    r8 = t272;

    // 0x14053d72e: seta sil
    rsi = t273;

    // 0x14053d732: add r11d, eax
    r11 = t271;

    // 0x14053d735: mov edx, r11d
    rdx = t271;

    // 0x14053d73b: sub r11d, esi
    r11 = t274;

    // 0x14053d73e: mov ebx, r11d
    rbx = t274;

    // 0x14053d741: shl r11, 0x1d
    r11 = t275;

    // 0x14053d745: or rdi, r11
    rdi = v7833;

    // 0x14053d748: and edx, r13d
    rdx = t276;

    // 0x14053d74b: and ebx, r13d
    rbx = t277;

    // 0x14053d74e: mov r11, r12
    r11 = v7730;

    // 0x14053d755: mov rcx, r10
    rcx = v7675;

    // 0x14053d758: shr rcx, 0x3a
    rcx = t278;

    // 0x14053d75f: or r10b, cl
    r10 = t279;

    // 0x14053d765: seta r14b
    r14 = t280;

    // 0x14053d77f: seta dl
    rdx = t281;

    // 0x14053d782: add r8d, esi
    r8 = t282;

    // 0x14053d785: neg r8d
    r8 = t283;

    // 0x14053d78f: sete bl
    rbx = t284;

    // 0x14053d792: add r11b, cl
    r11 = t279;

    // 0x14053d795: add r11b, al
    r11 = t279;

    // 0x14053d798: and sil, bl
    rsi = t285;

    // 0x14053d79b: or sil, dl
    rsi = t286;

    // 0x14053d79e: add sil, r10b
    rsi = t287;

    // 0x14053d7a1: sub r11b, sil
    r11 = t288;

    // 0x14053d7a4: movzx ecx, r11b
    rcx = t289;

    // 0x14053d7a8: shl rcx, 0x3a
    rcx = t290;

    // 0x14053d7b6: and rdi, r13
    rdi = t291;

    // 0x14053d7b9: or rdi, rcx
    rdi = t292;

    // 0x14053d7bc: mov rax, qword ptr [rbp - 0x48]
    rax = v7112;

    // 0x14053d7c0: mov r8, rax
    r8 = v8041;

    // 0x14053d7e7: or rsi, rcx
    rsi = v8081;

    // 0x14053d813: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4697;

    // 0x14053d81a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4880;

    // 0x14053d821: mov rax, qword ptr [rbp - 0x128]
    rax = v5700;

    // 0x14053d854: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x14053d858: mov rax, qword ptr [rbp - 0x10]
    rax = v7411;

    // 0x14053d868: mov rax, qword ptr [rbp - 0x18]
    rax = v7652;

    // 0x14053d87a: mov r9, r13
    r9 = v8025;

    // 0x14053d880: or rsi, rcx
    rsi = v8299;

    // 0x14053d883: sub rsi, rdi
    rsi = t293;

    // 0x14053d886: mov r15, qword ptr [rbp - 0x80]
    r15 = v3135;

    // 0x14053d88a: imul rsi, r15
    rsi = t294;

    // 0x14053d88e: mov rax, qword ptr [rbp - 0xf8]
    rax = v7069;

    // 0x14053d895: sub rax, rdi
    rax = t295;

    // 0x14053d898: sub rax, rsi
    rax = t296;

    // 0x14053d89b: mov r13, qword ptr [rbp - 0x90]
    r13 = v7630;

    // 0x14053d8a2: imul rax, r13
    rax = t297;

    // 0x14053d8a6: add rax, rsi
    rax = t298;

    // 0x14053d8a9: add rax, rdi
    rax = t299;

    // 0x14053d8be: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2807;

    // 0x14053d8c8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4108;

    // 0x14053d8cf: sub rcx, rdi
    rcx = v8391;

    // 0x14053d8df: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3401;

    // 0x14053d8ea: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3375;

    // 0x14053d902: or rcx, rax
    rcx = v8436;

    // 0x14053d91d: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t300;

    // 0x14053d925: imul rdx, r15
    rdx = t301;

    // 0x14053d929: mov rcx, rdi
    rcx = v8398;

    // 0x14053d92c: add rcx, rdx
    rcx = v8471;

    // 0x14053d92f: sub rax, rcx
    rax = t302;

    // 0x14053d932: mov r11, qword ptr [rbp - 0x60]
    r11 = v6046;

    // 0x14053d93a: sub rsi, rcx
    rsi = t303;

    // 0x14053d93d: add rcx, rax
    rcx = v8477;

    // 0x14053d940: add rdx, rax
    rdx = v8471;

    // 0x14053d943: sub rsi, rax
    rsi = v8499;

    // 0x14053d946: mov rax, qword ptr [rbp - 0x130]
    rax = v5576;

    // 0x14053d94d: sub rax, rcx
    rax = t304;

    // 0x14053d950: mov r14, qword ptr [rbp - 0x70]
    r14 = v6280;

    // 0x14053d954: imul rax, r14
    rax = v8533;

    // 0x14053d958: add rcx, rax
    rcx = t305;

    // 0x14053d95b: add rdx, rax
    rdx = t306;

    // 0x14053d95e: sub rsi, rax
    rsi = t307;

    // 0x14053d961: neg rdx
    rdx = t308;

    // 0x14053d964: mov rax, rdx
    rax = v8571;

    // 0x14053d967: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6475;

    // 0x14053d96b: imul rax, rbx
    rax = t309;

    // 0x14053d96f: sub rsi, rax
    rsi = t310;

    // 0x14053d97c: add rdi, rsi
    rdi = t311;

    // 0x14053d97f: add rcx, rax
    rcx = t312;

    // 0x14053d982: sub rdx, rax
    rdx = t313;

    // 0x14053d985: mov r9, qword ptr [rbp - 0x30]
    r9 = v6683;

    // 0x14053d98d: add rcx, rdi
    rcx = v8605;

    // 0x14053d990: sub rdx, rdi
    rdx = v8613;

    // 0x14053d993: mov r10, qword ptr [rbp - 0x98]
    r10 = v7524;

    // 0x14053d99e: add rdx, rcx
    rdx = v8627;

    // 0x14053d9d0: mov rdi, r8
    rdi = v8389;

    // 0x14053d9d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7082;

    // 0x14053d9d7: xor rax, rdx
    rax = t314;

    // 0x14053d9da: sub rdx, rcx
    rdx = t315;

    // 0x14053d9e7: add rsi, rdx
    rsi = t316;

    // 0x14053d9f4: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3991;

    // 0x14053d9fb: or rdi, rdx
    rdi = v8738;

    // 0x14053d9fe: or rdi, r10
    rdi = v8740;

    // 0x14053da0e: imul rsi, rdi
    rsi = v8717;

    // 0x14053da12: add rdx, rsi
    rdx = t317;

    // 0x14053da1d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5634;

    // 0x14053da24: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4945;

    // 0x14053da28: sub rdx, rsi
    rdx = t318;

    // 0x14053da35: add rcx, rdx
    rcx = t319;

    // 0x14053da45: imul rcx, rdi
    rcx = v8801;

    // 0x14053da49: add rdx, rcx
    rdx = t320;

    // 0x14053da5e: imul rcx, rax
    rcx = t321;

    // 0x14053da6c: imul rdx, rax
    rdx = t322;

    // 0x14053da70: add rdx, qword ptr [rbp - 0x38]
    rdx = t323;

    // 0x14053da74: imul rdx, rdi
    rdx = v8854;

    // 0x14053da78: add rdx, rcx
    rdx = t324;

    // 0x14053da83: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7129;

    // 0x14053da87: mov rax, qword ptr [rbp - 0x20]
    rax = v7146;

    // 0x14053da8b: sub rdx, rax
    rdx = v8885;

    // 0x14053da92: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7095;

    // 0x14053da99: sub rcx, rax
    rcx = v8901;

    // 0x14053da9c: add rax, rdx
    rax = v8897;

    // 0x14053da9f: sub rcx, rdx
    rcx = v8903;

    // 0x14053daa2: imul rcx, r13
    rcx = t325;

    // 0x14053daa6: add rcx, rax
    rcx = v8927;

    // 0x14053dabb: add rax, qword ptr [rbp - 0x120]
    rax = t326;

    // 0x14053dac2: imul rax, rbx
    rax = t327;

    // 0x14053dac6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7041;

    // 0x14053dacd: add rax, rsi
    rax = t328;

    // 0x14053dada: sub rcx, rax
    rcx = t329;

    // 0x14053dadd: mov rdi, r9
    rdi = v8621;

    // 0x14053dae4: add rcx, rax
    rcx = v8966;

    // 0x14053daf1: sub rax, rcx
    rax = t330;

    // 0x14053dafe: add rdx, rcx
    rdx = t331;

    // 0x14053db01: mov r10, qword ptr [rbp - 0x28]
    r10 = v7003;

    // 0x14053db09: add rdx, rax
    rdx = v9010;

    // 0x14053db36: add rcx, rax
    rcx = v9065;

    // 0x14053db68: imul r9, r15
    r9 = t332;

    // 0x14053db76: imul r8, r15
    r8 = t333;

    // 0x14053db84: add rax, r8
    rax = t334;

    // 0x14053db8b: sub r8, rax
    r8 = v9125;

    // 0x14053db98: add rcx, r8
    rcx = t335;

    // 0x14053db9b: imul rcx, r14
    rcx = v9153;

    // 0x14053db9f: sub r8, rcx
    r8 = t336;

    // 0x14053dbac: add rdx, r8
    rdx = t337;

    // 0x14053dbaf: imul rdx, rbx
    rdx = t338;

    // 0x14053dbb3: sub r8, rdx
    r8 = t339;

    // 0x14053dbc0: add rsi, r8
    rsi = t340;

    // 0x14053dbc7: sub r8, rsi
    r8 = v9187;

    // 0x14053dbd4: add rdi, r8
    rdi = t341;

    // 0x14053dbdb: sub r8, rdi
    r8 = v9209;

    // 0x14053dbde: mov r10, r8
    r10 = v9231;

    // 0x14053dbeb: add r8, r10
    r8 = t342;

    // 0x14053dbf6: add r9, qword ptr [rbp - 0x88]
    r9 = t343;

    // 0x14053dbfd: add r9, rax
    r9 = v9255;

    // 0x14053dc00: add r9, rcx
    r9 = t344;

    // 0x14053dc03: add r9, rdx
    r9 = t345;

    // 0x14053dc06: add r9, rsi
    r9 = v9279;

    // 0x14053dc09: add r9, rdi
    r9 = v9287;

    // 0x14053dc0c: add r9, r8
    r9 = v9295;

    // 0x14053dc19: add rax, r9
    rax = t346;

    // 0x14053dc1c: add rax, qword ptr [rbp - 0x10]
    rax = t347;

    // 0x14053dc27: pop rbp
    rbp = v2057;

    // 0x1403baa9e: mov rsp, r12
    rsp = v8242;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7566;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8276;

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
    r9 = v8368;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8649;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8768;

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
    rbx = v8823;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8866;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403baaae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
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
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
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
    *(uint8_t*)0x7fff001fee97 = t362;
    *(uint8_t*)0x7fff001fee96 = t363;
    *(uint8_t*)0x7fff001fee95 = t364;
    *(uint8_t*)0x7fff001fee94 = t365;
    *(uint8_t*)0x7fff001fee93 = t366;
    *(uint8_t*)0x7fff001fee92 = t367;
    *(uint8_t*)0x7fff001fee91 = t368;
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
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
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
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t390;
    *(uint8_t*)0x7fff001fef3e = t391;
    *(uint8_t*)0x7fff001fef3d = t392;
    *(uint8_t*)0x7fff001fef3c = t393;
    *(uint8_t*)0x7fff001fef3b = t394;
    *(uint8_t*)0x7fff001fef3a = t395;
    *(uint8_t*)0x7fff001fef39 = t396;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t397;
    *(uint8_t*)0x7fff001fef46 = t398;
    *(uint8_t*)0x7fff001fef45 = t399;
    *(uint8_t*)0x7fff001fef44 = t400;
    *(uint8_t*)0x7fff001fef43 = t401;
    *(uint8_t*)0x7fff001fef42 = t402;
    *(uint8_t*)0x7fff001fef41 = t403;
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
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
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
    *(uint8_t*)0x7fff001fef97 = t411;
    *(uint8_t*)0x7fff001fef96 = t412;
    *(uint8_t*)0x7fff001fef95 = t413;
    *(uint8_t*)0x7fff001fef94 = t414;
    *(uint8_t*)0x7fff001fef93 = t415;
    *(uint8_t*)0x7fff001fef92 = t416;
    *(uint8_t*)0x7fff001fef91 = t417;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t418;
    *(uint8_t*)0x7fff001fef9e = t419;
    *(uint8_t*)0x7fff001fef9d = t420;
    *(uint8_t*)0x7fff001fef9c = t421;
    *(uint8_t*)0x7fff001fef9b = t422;
    *(uint8_t*)0x7fff001fef9a = t423;
    *(uint8_t*)0x7fff001fef99 = t424;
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
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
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

    // 0x14043c491: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a442da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a442eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14053c7cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14053c7e5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x14053c7f7: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14053c80b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x14053c83e: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2886;

    // 0x14053c8ed: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v3090;

    // 0x14053c908: mov edx, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x14053c90b: shr edx, 0x1f
    *(bytes<0>*)<sym> = t440;

    // 0x14053c90e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t441;
    *(uint8_t*)0x7fff001fedb6 = t442;
    *(uint8_t*)0x7fff001fedb5 = t443;
    *(uint8_t*)0x7fff001fedb4 = t444;
    *(uint8_t*)0x7fff001fedb3 = t445;
    *(uint8_t*)0x7fff001fedb2 = t446;
    *(uint8_t*)0x7fff001fedb1 = t447;
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x14053c96c: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffcffff;

    // 0x14053c984: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x14053c991: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffcffff;

    // 0x14053c9b3: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3375;

    // 0x14053c9ba: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x14053c9bf: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x3;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3401;

    // 0x14053c9cb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053c9d0: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3437;

    // 0x14053c9fd: movzx eax, al
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x14053ca18: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xa5331504586a0a92;

    // 0x14053ca4c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t450;
    *(uint8_t*)0x7fff001fee16 = t451;
    *(uint8_t*)0x7fff001fee15 = t452;
    *(uint8_t*)0x7fff001fee14 = t453;
    *(uint8_t*)0x7fff001fee13 = t454;
    *(uint8_t*)0x7fff001fee12 = t455;
    *(uint8_t*)0x7fff001fee11 = t456;
    *(uint64_t*)0x7fff001fee10 = v3612;

    // 0x14053ca91: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3516;

    // 0x14053cac0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3610;

    // 0x14053cac7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v3775;

    // 0x14053cb03: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t464;
    *(uint8_t*)0x7fff001fed6e = t465;
    *(uint8_t*)0x7fff001fed6d = t466;
    *(uint8_t*)0x7fff001fed6c = t467;
    *(uint8_t*)0x7fff001fed6b = t468;
    *(uint8_t*)0x7fff001fed6a = t469;
    *(uint8_t*)0x7fff001fed69 = t470;
    *(uint64_t*)0x7fff001fed68 = v3805;

    // 0x14053cb58: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t471;
    *(uint8_t*)0x7fff001fed8e = t472;
    *(uint8_t*)0x7fff001fed8d = t473;
    *(uint8_t*)0x7fff001fed8c = t474;
    *(uint8_t*)0x7fff001fed8b = t475;
    *(uint8_t*)0x7fff001fed8a = t476;
    *(uint8_t*)0x7fff001fed89 = t477;
    *(uint64_t*)0x7fff001fed88 = v3955;

    // 0x14053cb6b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe8142fa6ce060fb3;

    // 0x14053cb71: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3991;

    // 0x14053cb85: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe8142fa6ce060fb4;

    // 0x14053cb8c: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4021;

    // 0x14053cc7b: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4204;

    // 0x14053cc90: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4302;

    // 0x14053ccd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cd10: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4412;

    // 0x14053cd55: movzx eax, al
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x14053cdc0: mov r8d, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14053cdd1: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4108;

    // 0x14053cde5: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t481;
    *(uint8_t*)0x7fff001fecf6 = t482;
    *(uint8_t*)0x7fff001fecf5 = t483;
    *(uint8_t*)0x7fff001fecf4 = t484;
    *(uint8_t*)0x7fff001fecf3 = t485;
    *(uint8_t*)0x7fff001fecf2 = t486;
    *(uint8_t*)0x7fff001fecf1 = t487;
    *(uint64_t*)0x7fff001fecf0 = v4697;

    // 0x14053ce20: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t488;

    // 0x14053ce43: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4833;

    // 0x14053ce4a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xba;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0xd3;
    *(uint8_t*)0x7fff001fed84 = 0x56;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0x27;
    *(uint8_t*)0x7fff001fed81 = 0x19;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x14053ce5a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x77;

    // 0x14053ce61: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4880;

    // 0x14053ce75: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x14053ce82: and edi, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x14053ce85: and eax, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14053ce88: and r9d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14053ce9c: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t491;

    // 0x14053cea0: and esi, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x14053cea5: cmp edi, eax
    *(bytes<0>*)<sym> = t493;

    // 0x14053ceac: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053ceb3: add r8d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x14053ceb6: mov r12d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x14053ced2: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t496;
    *(uint8_t*)0x7fff001fedf6 = t497;
    *(uint8_t*)0x7fff001fedf5 = t498;
    *(uint8_t*)0x7fff001fedf4 = t499;
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint64_t*)0x7fff001fedf0 = v4945;

    // 0x14053cee6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5087;

    // 0x14053ceea: and ebx, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x14053ceed: and r10d, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x14053cefb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5130;

    // 0x14053ceff: add eax, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x14053cf02: and r8d, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x14053cf08: cmp esi, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x14053cf0e: mov dword ptr [rbp - 0x48], r12d
    *(uint32_t*)0x7fff001fede8 = v5017;

    // 0x14053cf17: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t507;

    // 0x14053cf21: mov esi, edi
    *(bytes<0>*)<sym> = t508;

    // 0x14053cf23: and esi, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x14053cf26: or esi, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x14053cf2c: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cf36: mov dword ptr [rbp - 0xa0], r14d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14053cf45: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cf65: add eax, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14053cf6a: and r10d, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x14053cf73: and r11d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x14053cf8f: xor r15d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x14053cfa2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x14053cfb2: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t516;

    // 0x14053cfc2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cfd8: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cfe9: movzx eax, dl
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x14053cff8: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t519;
    *(uint8_t*)0x7fff001fed06 = t520;
    *(uint8_t*)0x7fff001fed05 = t521;
    *(uint8_t*)0x7fff001fed04 = t522;
    *(uint8_t*)0x7fff001fed03 = t523;
    *(uint8_t*)0x7fff001fed02 = t524;
    *(uint8_t*)0x7fff001fed01 = t525;
    *(uint64_t*)0x7fff001fed00 = v5576;

    // 0x14053d039: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0xc4;
    *(uint8_t*)0x7fff001fed95 = 0x6f;
    *(uint8_t*)0x7fff001fed94 = 0xd;
    *(uint8_t*)0x7fff001fed93 = 0xb;
    *(uint8_t*)0x7fff001fed92 = 0xed;
    *(uint8_t*)0x7fff001fed91 = 0xe4;
    *(uint64_t*)0x7fff001fed90 = v5634;

    // 0x14053d06b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t526;
    *(uint8_t*)0x7fff001fed0e = t527;
    *(uint8_t*)0x7fff001fed0d = t528;
    *(uint8_t*)0x7fff001fed0c = t529;
    *(uint8_t*)0x7fff001fed0b = t530;
    *(uint8_t*)0x7fff001fed0a = t531;
    *(uint8_t*)0x7fff001fed09 = t532;
    *(uint64_t*)0x7fff001fed08 = v5700;

    // 0x14053d173: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t533;
    *(uint8_t*)0x7fff001fed36 = t534;
    *(uint8_t*)0x7fff001fed35 = t535;
    *(uint8_t*)0x7fff001fed34 = t536;
    *(uint8_t*)0x7fff001fed33 = t537;
    *(uint8_t*)0x7fff001fed32 = t538;
    *(uint8_t*)0x7fff001fed31 = t539;
    *(uint64_t*)0x7fff001fed30 = v5994;

    // 0x14053d1a3: and eax, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14053d1ab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6046;

    // 0x14053d268: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6259;

    // 0x14053d27b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6280;

    // 0x14053d2ac: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v6185;

    // 0x14053d2e1: cmp r8, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x14053d30f: movzx ecx, r9b
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x14053d313: and r8d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14053d316: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t552;
    *(uint8_t*)0x7fff001fede6 = t553;
    *(uint8_t*)0x7fff001fede5 = t554;
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint8_t*)0x7fff001fede3 = t556;
    *(uint8_t*)0x7fff001fede2 = t557;
    *(uint8_t*)0x7fff001fede1 = t558;
    *(uint64_t*)0x7fff001fede0 = v6475;

    // 0x14053d324: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t559;
    *(uint8_t*)0x7fff001fed16 = t560;
    *(uint8_t*)0x7fff001fed15 = t561;
    *(uint8_t*)0x7fff001fed14 = t562;
    *(uint8_t*)0x7fff001fed13 = t563;
    *(uint8_t*)0x7fff001fed12 = t564;
    *(uint8_t*)0x7fff001fed11 = t565;
    *(uint64_t*)0x7fff001fed10 = v6504;

    // 0x14053d34a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t566;
    *(uint8_t*)0x7fff001fed4e = t567;
    *(uint8_t*)0x7fff001fed4d = t568;
    *(uint8_t*)0x7fff001fed4c = t569;
    *(uint8_t*)0x7fff001fed4b = t570;
    *(uint8_t*)0x7fff001fed4a = t571;
    *(uint8_t*)0x7fff001fed49 = t572;
    *(uint64_t*)0x7fff001fed48 = v6548;

    // 0x14053d354: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t573;
    *(uint8_t*)0x7fff001fed5e = t574;
    *(uint8_t*)0x7fff001fed5d = t575;
    *(uint8_t*)0x7fff001fed5c = t576;
    *(uint8_t*)0x7fff001fed5b = t577;
    *(uint8_t*)0x7fff001fed5a = t578;
    *(uint8_t*)0x7fff001fed59 = t579;
    *(uint64_t*)0x7fff001fed58 = v6524;

    // 0x14053d35e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t580;
    *(uint8_t*)0x7fff001fed56 = t581;
    *(uint8_t*)0x7fff001fed55 = t582;
    *(uint8_t*)0x7fff001fed54 = t583;
    *(uint8_t*)0x7fff001fed53 = t584;
    *(uint8_t*)0x7fff001fed52 = t585;
    *(uint8_t*)0x7fff001fed51 = t586;
    *(uint64_t*)0x7fff001fed50 = v6316;

    // 0x14053d3a9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xdc;
    *(uint8_t*)0x7fff001fed1e = 0x44;
    *(uint8_t*)0x7fff001fed1d = 0x32;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0x13;
    *(uint8_t*)0x7fff001fed1a = 0x23;
    *(uint8_t*)0x7fff001fed19 = 0x4a;
    *(uint64_t*)0x7fff001fed18 = v6656;

    // 0x14053d3ba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6683;

    // 0x14053d4d1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7003;

    // 0x14053d4e5: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xab;
    *(uint8_t*)0x7fff001fed2e = 0x7a;
    *(uint8_t*)0x7fff001fed2d = 0xea;
    *(uint8_t*)0x7fff001fed2c = 0x83;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x81;
    *(uint8_t*)0x7fff001fed29 = 0xbe;
    *(uint64_t*)0x7fff001fed28 = v7041;

    // 0x14053d4f4: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t587;
    *(uint8_t*)0x7fff001fee1e = t588;
    *(uint8_t*)0x7fff001fee1d = t589;
    *(uint8_t*)0x7fff001fee1c = t590;
    *(uint8_t*)0x7fff001fee1b = t591;
    *(uint8_t*)0x7fff001fee1a = t592;
    *(uint8_t*)0x7fff001fee19 = t593;
    *(uint64_t*)0x7fff001fee18 = v7056;

    // 0x14053d4ff: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t594;
    *(uint8_t*)0x7fff001fed3e = t595;
    *(uint8_t*)0x7fff001fed3d = t596;
    *(uint8_t*)0x7fff001fed3c = t597;
    *(uint8_t*)0x7fff001fed3b = t598;
    *(uint8_t*)0x7fff001fed3a = t599;
    *(uint8_t*)0x7fff001fed39 = t600;
    *(uint64_t*)0x7fff001fed38 = v7069;

    // 0x14053d50d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t601;
    *(uint8_t*)0x7fff001fedde = t602;
    *(uint8_t*)0x7fff001feddd = t603;
    *(uint8_t*)0x7fff001feddc = t604;
    *(uint8_t*)0x7fff001feddb = t605;
    *(uint8_t*)0x7fff001fedda = t606;
    *(uint8_t*)0x7fff001fedd9 = t607;
    *(uint64_t*)0x7fff001fedd8 = v7082;

    // 0x14053d518: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t608;
    *(uint8_t*)0x7fff001fed26 = t609;
    *(uint8_t*)0x7fff001fed25 = t610;
    *(uint8_t*)0x7fff001fed24 = t611;
    *(uint8_t*)0x7fff001fed23 = t612;
    *(uint8_t*)0x7fff001fed22 = t613;
    *(uint8_t*)0x7fff001fed21 = t614;
    *(uint64_t*)0x7fff001fed20 = v7095;

    // 0x14053d531: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7112;

    // 0x14053d547: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7129;

    // 0x14053d560: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7146;

    // 0x14053d579: mov qword ptr [rdi + r14], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7161;

    // 0x14053d637: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7224;

    // 0x14053d645: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t615;
    *(uint8_t*)0x7fff001fee26 = t616;
    *(uint8_t*)0x7fff001fee25 = t617;
    *(uint8_t*)0x7fff001fee24 = t618;
    *(uint8_t*)0x7fff001fee23 = t619;
    *(uint8_t*)0x7fff001fee22 = t620;
    *(uint8_t*)0x7fff001fee21 = t621;
    *(uint64_t*)0x7fff001fee20 = v7411;

    // 0x14053d687: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7524;

    // 0x14053d6cb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t622;
    *(uint8_t*)0x7fff001feda6 = t623;
    *(uint8_t*)0x7fff001feda5 = t624;
    *(uint8_t*)0x7fff001feda4 = t625;
    *(uint8_t*)0x7fff001feda3 = t626;
    *(uint8_t*)0x7fff001feda2 = t627;
    *(uint8_t*)0x7fff001feda1 = t628;
    *(uint64_t*)0x7fff001feda0 = v7630;

    // 0x14053d6d9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t629;
    *(uint8_t*)0x7fff001fee1e = t630;
    *(uint8_t*)0x7fff001fee1d = t631;
    *(uint8_t*)0x7fff001fee1c = t632;
    *(uint8_t*)0x7fff001fee1b = t633;
    *(uint8_t*)0x7fff001fee1a = t634;
    *(uint8_t*)0x7fff001fee19 = t635;
    *(uint64_t*)0x7fff001fee18 = v7652;

    // 0x14053d6e6: or eax, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x14053d6e9: lea edi, [r11 + r10]
    *(bytes<0>*)<sym> = t636;

    // 0x14053d6f1: mov edx, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x14053d6f9: and edx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x14053d6fb: and ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x14053d716: mov r14d, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x14053d719: and r14d, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x14053d71c: lea r11d, [r9 + r8]
    *(bytes<0>*)<sym> = t639;

    // 0x14053d720: or r8d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x14053d725: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d72c: cmp edi, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x14053d73b: sub r11d, esi
    *(bytes<0>*)<sym> = t642;

    // 0x14053d748: and edx, r13d
    *(bytes<0>*)<sym> = t643;

    // 0x14053d74b: and ebx, r13d
    *(bytes<0>*)<sym> = t644;

    // 0x14053d762: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d76c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d77d: cmp ebx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x14053d782: add r8d, esi
    *(bytes<0>*)<sym> = t646;

    // 0x14053d785: neg r8d
    *(bytes<0>*)<sym> = t647;

    // 0x14053d788: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t648;

    // 0x14053d7a4: movzx ecx, r11b
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x14053d80d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x14053d828: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = t651;
    *(uint8_t*)0x7fff001ff00e = t652;
    *(uint8_t*)0x7fff001ff00d = t653;
    *(uint8_t*)0x7fff001ff00c = t654;
    *(uint8_t*)0x7fff001ff00b = t655;
    *(uint8_t*)0x7fff001ff00a = t656;
    *(uint8_t*)0x7fff001ff009 = t657;
    *(uint64_t*)0x7fff001ff008 = v8163;

    // 0x14053d83c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x14053d849: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x14053d852: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x14053d85c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v8244;

    // 0x14053d860: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v7566;

    // 0x14053d86c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v8276;

    // 0x14053d8ac: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v8368;

    // 0x14053d9a1: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t686;
    *(uint8_t*)0x7fff001fef36 = t687;
    *(uint8_t*)0x7fff001fef35 = t688;
    *(uint8_t*)0x7fff001fef34 = t689;
    *(uint8_t*)0x7fff001fef33 = t690;
    *(uint8_t*)0x7fff001fef32 = t691;
    *(uint8_t*)0x7fff001fef31 = t692;
    *(uint64_t*)0x7fff001fef30 = v8649;

    // 0x14053da15: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v8768;

    // 0x14053da4c: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v8823;

    // 0x14053da7b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v8866;

    // 0x14053daa9: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v8931;

    // 0x14053db0c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t721;
    *(uint8_t*)0x7fff001fefde = t722;
    *(uint8_t*)0x7fff001fefdd = t723;
    *(uint8_t*)0x7fff001fefdc = t724;
    *(uint8_t*)0x7fff001fefdb = t725;
    *(uint8_t*)0x7fff001fefda = t726;
    *(uint8_t*)0x7fff001fefd9 = t727;
    *(uint64_t*)0x7fff001fefd8 = v9024;

    // 0x14053db39: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x34;
    *(uint8_t*)0x7fff001fefe6 = 0x18;
    *(uint8_t*)0x7fff001fefe5 = 0x20;
    *(uint8_t*)0x7fff001fefe4 = 0x2e;
    *(uint8_t*)0x7fff001fefe3 = 0x6b;
    *(uint8_t*)0x7fff001fefe2 = 0x5a;
    *(uint8_t*)0x7fff001fefe1 = 0x24;
    *(uint64_t*)0x7fff001fefe0 = v9067;

    // 0x14053db4e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xbd;
    *(uint8_t*)0x7fff001fefee = 0x25;
    *(uint8_t*)0x7fff001fefed = 0xdd;
    *(uint8_t*)0x7fff001fefec = 0xb5;
    *(uint8_t*)0x7fff001fefeb = 0xef;
    *(uint8_t*)0x7fff001fefea = 0x1b;
    *(uint8_t*)0x7fff001fefe9 = 0x39;
    *(uint64_t*)0x7fff001fefe8 = v9088;

    // 0x1403baaa1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1403baaa6;

    // 0x1403baaae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1403baab2;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;
```
