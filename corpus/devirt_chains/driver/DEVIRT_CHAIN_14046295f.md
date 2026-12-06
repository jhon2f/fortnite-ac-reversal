# Devirtualized pseudocode — chain driver_14046295f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046295f` |
| seed | `0x21b3557c871f313c` |
| insns_emulated | `3930` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3e76bb5d8940fd82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 6661 |
| stmts after lifting | 2654 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 727 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x2000000
   rcx = 0x26e1513b26723347
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x3e76bb5d8940fd84
```

## CSE common sub-expressions

```
    t1 = (v2846 * v2794)
    t2 = zext<?>(v2865)
    t3 = zext<?>(v2870)
    t4 = (v2878 >> 0x16)
    t5 = concat(0x0, ((v2896 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v2904)
    t7 = zext<?>(v2913)
    t8 = (v2922 << 0x16)
    t9 = (v2871 | v2924)
   t10 = (v2938 >> 0x2c)
   t11 = zext<?>(v2947)
   t12 = concat(0x0, ((v2962 == 0) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v2978 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2995)
   t15 = zext<?>(v3016)
   t16 = zext<?>(v3037)
   t17 = zext<?>(v3040)
   t18 = (v3041 << 0x2c)
   t19 = (v3055 & v2931)
   t20 = (v3057 - v3064)
   t21 = (v3066 + v3048)
   t22 = (v2848 - v3244)
   t23 = (v3504 * v2794)
   t24 = (v3506 + v3510)
   t25 = zext<?>(v4677)
   t26 = zext<?>(v4707)
   t27 = (v4717 >> 0x19)
   t28 = concat(0x0, (((~(v4775) & ~(v4779)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4783)
   t30 = (v4802 << 0x19)
   t31 = (v4708 | v4812)
   t32 = zext<?>(v4826)
   t33 = (v4719 >> 0x32)
   t34 = concat(0x0, (((~(v4880) & ~(v4884)) == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v4900 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4904)
   t37 = zext<?>(v4912)
   t38 = zext<?>(v4967)
   t39 = (v4976 << 0x32)
   t40 = (v4819 & v4991)
   t41 = (v4993 | v4984)
   t42 = (v5009 ^ v5007)
   t43 = (v5011 * v5007)
   t44 = (v5022 >> 0x3c)
   t45 = (v5031 >> 0x20)
   t46 = zext<?>(v5044)
   t47 = (v5037 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t48 = (v5047 ^ v5018)
   t49 = (v5054 * v5007)
   t50 = (v5067 ^ v5065)
   t51 = (v5069 * v5065)
   t52 = (v5080 >> 0x3c)
   t53 = (v5089 >> 0x20)
   t54 = zext<?>(v5100)
   t55 = (v5093 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t56 = (v5103 ^ v5076)
   t57 = (v5110 * v5065)
   t58 = (v5061 ^ v5117)
   t59 = (v5128 ^ v5121)
   t60 = (v5139 ^ v5137)
   t61 = (v5141 * v5137)
   t62 = (v5152 >> 0x3c)
   t63 = (v5161 >> 0x20)
   t64 = zext<?>(v5172)
   t65 = (v5165 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t66 = (v5175 ^ v5148)
   t67 = (v5182 * v5137)
   t68 = (v5189 ^ v5117)
   t69 = (v5211 ^ v5193)
   t70 = (v5222 ^ v5220)
   t71 = (v5224 * v5220)
   t72 = (v5235 >> 0x3c)
   t73 = (v5244 >> 0x20)
   t74 = zext<?>(v5255)
   t75 = (v5248 >> (zext<64>(extract<7:0>(v5237)) & 0x3f))
   t76 = (v5258 ^ v5231)
   t77 = (v5265 * v5220)
   t78 = (v5272 ^ v5117)
   t79 = concat(0x0, ((v5305 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v5305 == 0) ? 0x1 : 0x0))
   t81 = (v5213 | v5130)
   t82 = concat(0x0, ((v5352 == 0) ? 0x1 : 0x0))
   t83 = concat(0x0, ((v5352 == 1) ? 0x1 : 0x0))
   t84 = (v5320 | v4142)
   t85 = (v5376 | v5354)
   t86 = (v4667 * v5383)
   t87 = (v5417 - v5390)
   t88 = (v5390 + v5396)
   t89 = zext<?>(v5463)
   t90 = zext<?>(v5466)
   t91 = zext<?>(v5476)
   t92 = zext<?>(v5479)
   t93 = zext<?>(v5487)
   t94 = zext<?>(v5496)
   t95 = zext<?>(v5505)
   t96 = zext<?>(v5513)
   t97 = zext<?>(v5522)
   t98 = zext<?>(v5525)
   t99 = zext<?>(v5534)
  t100 = (v5542 >> 0x19)
  t101 = zext<?>(v5551)
  t102 = zext<?>(v5554)
  t103 = (v5562 >> 0x18)
  t104 = zext<?>(v5571)
  t105 = concat(0x0, (((~(v5588) & ~(v5592)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5604)
  t107 = zext<?>(v5615)
  t108 = zext<?>(v5624)
  t109 = (v5625 << 0x19)
  t110 = (v5635 | v5535)
  t111 = zext<?>(v5649)
  t112 = zext<?>(v5657)
  t113 = (v5665 >> 0x32)
  t114 = (v5461 >> 0x31)
  t115 = zext<?>(v5681)
  t116 = concat(0x0, (((~(v5698) & ~(v5702)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5706)
  t118 = zext<?>(v5714)
  t119 = concat(0x0, ((v5735 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5739)
  t121 = zext<?>(v5747)
  t122 = zext<?>(v5755)
  t123 = concat(extract<63:16>(v5667), (extract<15:0>(v5667) + zext<?>(v5766)))
  t124 = zext<?>(v5780)
  t125 = (v5642 & v5789)
  t126 = zext<?>(v5798)
  t127 = (v5799 << 0x32)
  t128 = (v5791 | v5807)
  t129 = (v5855 * v5383)
  t130 = (v5882 * v5383)
  t131 = (v5947 - v5890)
  t132 = (v5890 + v5957)
  t133 = (v5957 + v5894)
  t134 = (v5939 - v5894)
  t135 = (v6005 + v5997)
  t136 = (v6088 ^ v6084)
  t137 = (v6090 * v6084)
  t138 = (v6101 >> 0x3c)
  t139 = (v6110 >> 0x20)
  t140 = zext<?>(v6121)
  t141 = (v6114 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t142 = (v6124 ^ v6097)
  t143 = (v6154 * v6084)
  t144 = (v6167 ^ v6165)
  t145 = (v6169 * v6165)
  t146 = (v6180 >> 0x3c)
  t147 = (v6189 >> 0x20)
  t148 = zext<?>(v6200)
  t149 = (v6193 >> (zext<64>(extract<7:0>(v6182)) & 0x3f))
  t150 = (v6203 ^ v6176)
  t151 = (v6210 * v6165)
  t152 = (v6161 ^ v6217)
  t153 = (v6228 + v6221)
  t154 = (v6240 ^ v6238)
  t155 = (v6244 * v6238)
  t156 = (v6255 >> 0x3c)
  t157 = (v6264 >> 0x20)
  t158 = zext<?>(v6275)
  t159 = (v6268 >> (zext<64>(extract<7:0>(v6257)) & 0x3f))
  t160 = (v6278 ^ v6251)
  t161 = (v6285 * v6238)
  t162 = (v6292 ^ v6217)
  t163 = (v6303 ^ v6296)
  t164 = (v6325 ^ v6323)
  t165 = (v6327 * v6323)
  t166 = (v6338 >> 0x3c)
  t167 = (v6347 >> 0x20)
  t168 = zext<?>(v6358)
  t169 = (v6351 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
  t170 = (v6361 ^ v6334)
  t171 = (v6368 * v6323)
  t172 = (v6375 ^ v6217)
  t173 = (v6386 ^ v6379)
  t174 = (v6462 | v6305)
  t175 = concat(0x0, ((v6469 == 1) ? 0x1 : 0x0))
  t176 = (v6475 ^ v6473)
  t177 = (v6477 * v6473)
  t178 = (v6488 >> 0x3c)
  t179 = (v6497 >> 0x20)
  t180 = zext<?>(v6508)
  t181 = (v6501 >> (zext<64>(extract<7:0>(v6490)) & 0x3f))
  t182 = (v6511 ^ v6484)
  t183 = (v6535 * v6473)
  t184 = (v6542 ^ v6217)
  t185 = (v6553 ^ v6546)
  t186 = concat(0x0, ((v6560 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6577)
  t188 = (v5000 ^ v6598)
  t189 = (v6600 * v6598)
  t190 = (v6611 >> 0x3c)
  t191 = (v6620 >> 0x20)
  t192 = zext<?>(v6631)
  t193 = (v6624 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
  t194 = (v6634 ^ v6607)
  t195 = (v6641 * v6598)
  t196 = (v6648 ^ v5117)
  t197 = (v6230 * v6585)
  t198 = (v6674 - v6670)
  t199 = (v6684 + v6676)
  t200 = zext<?>(v6696)
  t201 = (v6686 * v6697)
  t202 = (v6670 + v6777)
  t203 = (v6770 - v6792)
  t204 = (v6813 + v6794)
  t205 = (v6831 ^ v6827)
  t206 = (v6833 * v6827)
  t207 = (v6844 >> 0x3c)
  t208 = concat(extract<63:8>(v6697), 0x82)
  t209 = zext<?>(v6857)
  t210 = (v6853 >> 0x2)
  t211 = zext<?>(v6867)
  t212 = (v6860 >> (zext<64>(extract<7:0>(v6846)) & 0x3f))
  t213 = (v6877 - v6792)
  t214 = (v6879 - v6823)
  t215 = (v6870 ^ v6840)
  t216 = (v6895 * v6827)
  t217 = (v6908 ^ v6906)
  t218 = (v6910 * v6906)
  t219 = (v6921 >> 0x3c)
  t220 = zext<?>(v6932)
  t221 = (v6930 >> 0x2)
  t222 = zext<?>(v6942)
  t223 = (v6935 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t224 = (v6945 ^ v6917)
  t225 = (v6952 * v6906)
  t226 = (v6902 ^ v6959)
  t227 = concat(0x0, ((v7011 == 1) ? 0x1 : 0x0))
  t228 = (v7017 ^ v7015)
  t229 = (v7019 * v7015)
  t230 = (v7030 >> 0x3c)
  t231 = zext<?>(v7041)
  t232 = (v7039 >> 0x2)
  t233 = zext<?>(v7051)
  t234 = (v7044 >> (zext<64>(extract<7:0>(v7032)) & 0x3f))
  t235 = (v7054 ^ v7026)
  t236 = (v7072 * v7015)
  t237 = (v7079 ^ v6959)
  t238 = concat(0x0, ((v7112 == 1) ? 0x1 : 0x0))
  t239 = (v7118 ^ v7116)
  t240 = (v7120 * v7116)
  t241 = (v7131 >> 0x3c)
  t242 = zext<?>(v7142)
  t243 = (v7140 >> 0x2)
  t244 = zext<?>(v7152)
  t245 = (v7145 >> (zext<64>(extract<7:0>(v7133)) & 0x3f))
  t246 = (v7155 ^ v7127)
  t247 = (v7179 * v7116)
  t248 = (v7186 ^ v6959)
  t249 = concat(0x0, ((v7205 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7211)
  t251 = (v6829 ^ v7228)
  t252 = (v7230 * v7228)
  t253 = (v7241 >> 0x3c)
  t254 = zext<?>(v7252)
  t255 = (v7250 >> 0x2)
  t256 = zext<?>(v7262)
  t257 = (v7255 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t258 = (v7265 ^ v7237)
  t259 = (v7272 * v7228)
  t260 = (v7279 ^ v6959)
  t261 = (v7283 - v7290)
  t262 = (v7292 - v6823)
  t263 = zext<?>(v7344)
  t264 = (v7363 + v7308)
  t265 = (v7408 - v7290)
  t266 = (v7410 - v6823)
  t267 = (v7444 + v7436)
  t268 = zext<?>(v7480)
  t269 = (v7537 - v7418)
  t270 = (v7539 - v6823)
  t271 = (v7596 + v7588)
  t272 = (v6670 + v2980)
  t273 = (v7606 + v6777)
  t274 = (v7614 + v6823)
  t275 = (v7654 + v7646)
  t276 = (v7704 - v7711)
  t277 = (v7721 + v7713)
  t278 = (v7731 | v6305)
  t279 = (v7733 | v6388)
  t280 = concat(0x0, ((v7752 == 0) ? 0x1 : 0x0))
  t281 = concat(0x0, (((v5352 == 0) ? 0x1 : 0x0) | v5330))
  t282 = zext<?>(v7766)
  t283 = zext<?>(v7769)
  t284 = zext<?>(v7777)
  t285 = (v7723 * v7778)
  t286 = (v7795 - v7711)
  t287 = (v7799 - v7785)
  t288 = (v7711 + v7821)
  t289 = -(v7821)
  t290 = (v7886 - v7884)
  t291 = (v7888 * v7778)
  t292 = -(v7884)
  t293 = (v7902 - v7896)
  t294 = (v7884 + v7922)
  t295 = -(v7922)
  t296 = (v7992 - v7985)
  t297 = (v8002 + v7994)
  t298 = (v8078 * v8080)
  t299 = (v8086 + v8082)
  t300 = (v8088 * v8096)
  t301 = zext<?>(v8102)
  t302 = -(v8159)
  t303 = (v8194 * v8192)
  t304 = -(v8264)
  t305 = (v8240 - v8264)
  t306 = (v8347 - v8345)
  t307 = (v8349 * v7778)
  t308 = (v8361 - v8345)
  t309 = (v8363 - v8357)
  t310 = (v8393 * v8345)
  t311 = (v8385 + v8345)
  t312 = (v8395 - v8385)
  t313 = -(v8385)
  t314 = (v7384 - v8462)
  t315 = (v8472 + v8464)
  t316 = (v8462 + v8488)
  t317 = (v8506 - v8498)
  t318 = (v8518 + v8516)
  t319 = (v8606 * v6578)
  t320 = (v8082 - v8098)
  t321 = (v8612 - v8622)
  t322 = (v8634 + v8626)
  t323 = (v8656 + v8648)
  t324 = (v8678 + v8670)
  t325 = (v8700 + v8692)
  t326 = (v8608 + v3162)
  t327 = (v8714 + v8098)
  t328 = (v8722 + v8622)
  t329 = (v8770 + v8762)
  t330 = (v8772 + v7681)
  t331 = zext<?>(v8938)
  t332 = (v8945 * v8943)
  t333 = (v8951 >> 0x20)
  t334 = (v8960 >> 0x3c)
  t335 = (v8953 >> (zext<64>(extract<7:0>(v8962)) & 0x3f))
  t336 = (v8969 ^ v8947)
  t337 = (v8978 * v8943)
  t338 = (v8985 ^ v8941)
  t339 = (v8996 * v8989)
  t340 = (v9002 ^ v8941)
  t341 = (v9004 ^ v8998)
  t342 = (v9034 * v8989)
  t343 = (v9040 - v9036)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2794)
  t429 = extract<55:48>(v2794)
  t430 = extract<47:40>(v2794)
  t431 = extract<39:32>(v2794)
  t432 = extract<31:24>(v2794)
  t433 = extract<23:16>(v2794)
  t434 = extract<15:8>(v2794)
  t435 = extract<31:0>((v2848 + v2863))
  t436 = (v2865 & 0x3fffff)
  t437 = (v2870 - 0x3ffff4)
  t438 = (extract<31:0>(v2880) + extract<31:0>(v2902))
  t439 = (0x3fffff + v2904)
  t440 = ~(v2913)
  t441 = (v2947 & 0x3fffff)
  t442 = (v2904 & 0x3fffff)
  t443 = (extract<31:0>(v2993) & extract<31:0>(v2902))
  t444 = extract<63:56>(v3003)
  t445 = extract<55:48>(v3003)
  t446 = extract<47:40>(v3003)
  t447 = extract<39:32>(v3003)
  t448 = extract<31:24>(v3003)
  t449 = extract<23:16>(v3003)
  t450 = extract<15:8>(v3003)
  t451 = (v2995 | extract<31:0>(v2964))
  t452 = extract<63:56>(v3024)
  t453 = extract<55:48>(v3024)
  t454 = extract<47:40>(v3024)
  t455 = extract<39:32>(v3024)
  t456 = extract<31:24>(v3024)
  t457 = extract<23:16>(v3024)
  t458 = extract<15:8>(v3024)
  t459 = extract<31:0>((v2940 + v3017))
  t460 = (v3037 - 0x1)
  t461 = extract<63:56>(v3123)
  t462 = extract<55:48>(v3123)
  t463 = extract<47:40>(v3123)
  t464 = extract<39:32>(v3123)
  t465 = extract<31:24>(v3123)
  t466 = extract<23:16>(v3123)
  t467 = extract<15:8>(v3123)
  t468 = extract<63:56>(v3136)
  t469 = extract<55:48>(v3136)
  t470 = extract<47:40>(v3136)
  t471 = extract<39:32>(v3136)
  t472 = extract<31:24>(v3136)
  t473 = extract<23:16>(v3136)
  t474 = extract<15:8>(v3136)
  t475 = extract<63:56>(v3175)
  t476 = extract<55:48>(v3175)
  t477 = extract<47:40>(v3175)
  t478 = extract<39:32>(v3175)
  t479 = extract<31:24>(v3175)
  t480 = extract<23:16>(v3175)
  t481 = extract<15:8>(v3175)
  t482 = extract<63:56>(v3190)
  t483 = extract<55:48>(v3190)
  t484 = extract<47:40>(v3190)
  t485 = extract<39:32>(v3190)
  t486 = extract<31:24>(v3190)
  t487 = extract<23:16>(v3190)
  t488 = extract<15:8>(v3190)
  t489 = extract<63:56>(v3203)
  t490 = extract<55:48>(v3203)
  t491 = extract<47:40>(v3203)
  t492 = extract<39:32>(v3203)
  t493 = extract<31:24>(v3203)
  t494 = extract<23:16>(v3203)
  t495 = extract<15:8>(v3203)
  t496 = extract<63:56>(v3216)
  t497 = extract<55:48>(v3216)
  t498 = extract<47:40>(v3216)
  t499 = extract<39:32>(v3216)
  t500 = extract<31:24>(v3216)
  t501 = extract<23:16>(v3216)
  t502 = extract<15:8>(v3216)
  t503 = extract<63:56>(v3229)
  t504 = extract<55:48>(v3229)
  t505 = extract<47:40>(v3229)
  t506 = extract<39:32>(v3229)
  t507 = extract<31:24>(v3229)
  t508 = extract<23:16>(v3229)
  t509 = extract<15:8>(v3229)
  t510 = extract<31:0>(v4675)
  t511 = (v4677 & 0x1ffffff)
  t512 = -(v4707)
  t513 = (extract<31:0>(v4721) + extract<31:0>(v4781))
  t514 = (v4783 & 0x1ffffff)
  t515 = -(v4826)
  t516 = (extract<31:0>(v4902) & extract<31:0>(v4781))
  t517 = (v4904 | extract<31:0>(v4886))
  t518 = (v4912 + extract<31:0>(v4834))
  t519 = extract<31:0>(v5024)
  t520 = extract<31:0>(v5082)
  t521 = extract<31:0>(v5154)
  t522 = extract<63:56>(v5117)
  t523 = extract<55:48>(v5117)
  t524 = extract<47:40>(v5117)
  t525 = extract<39:32>(v5117)
  t526 = extract<31:24>(v5117)
  t527 = extract<23:16>(v5117)
  t528 = extract<15:8>(v5117)
  t529 = extract<31:0>(v5237)
  t530 = (v5276 - v5283)
  t531 = extract<31:0>(v5367)
  t532 = extract<63:56>(v5427)
  t533 = extract<55:48>(v5427)
  t534 = extract<47:40>(v5427)
  t535 = extract<39:32>(v5427)
  t536 = extract<31:24>(v5427)
  t537 = extract<23:16>(v5427)
  t538 = extract<15:8>(v5427)
  t539 = extract<31:0>(v5461)
  t540 = (v5463 & 0x1ffffff)
  t541 = (v5476 & 0xcfbc14)
  t542 = (v5479 + v5479)
  t543 = (0xcfbc14 + extract<31:0>(v5461))
  t544 = (v5496 & 0x1ffffff)
  t545 = -(v5487)
  t546 = extract<31:0>((v5461 + v5514))
  t547 = (v5522 + 0xcfbc14)
  t548 = (v5525 & 0x1ffffff)
  t549 = extract<31:0>(v5544)
  t550 = (v5551 & 0x1ffffff)
  t551 = (extract<31:0>(v5564) & 0x1e78f16)
  t552 = (v5534 - v5505)
  t553 = (v5505 - v5466)
  t554 = ((extract<31:0>(v5544) + 0x1f3c78b) + zext<?>(v5598))
  t555 = (v5604 - v5571)
  t556 = (v5615 - extract<31:0>(v5594))
  t557 = (v5624 & 0x1ffffff)
  t558 = (v5604 & 0x1ffffff)
  t559 = (extract<31:0>(v5674) & 0xad1)
  t560 = (v5649 - v5657)
  t561 = (v5571 | extract<31:0>(v5594))
  t562 = -(v5706)
  t563 = (v5714 & 0x1ffffff)
  t564 = (extract<31:0>(v5737) & extract<31:0>(v5594))
  t565 = (v5739 | extract<31:0>(v5704))
  t566 = (v5747 + v5681)
  t567 = (v5657 - v5554)
  t568 = (extract<31:0>(v5772) - v5755)
  t569 = (v5780 + 0x568)
  t570 = extract<63:56>(v5814)
  t571 = extract<55:48>(v5814)
  t572 = extract<47:40>(v5814)
  t573 = extract<39:32>(v5814)
  t574 = extract<31:24>(v5814)
  t575 = extract<23:16>(v5814)
  t576 = extract<15:8>(v5814)
  t577 = extract<63:56>(v5959)
  t578 = extract<55:48>(v5959)
  t579 = extract<47:40>(v5959)
  t580 = extract<39:32>(v5959)
  t581 = extract<31:24>(v5959)
  t582 = extract<23:16>(v5959)
  t583 = extract<15:8>(v5959)
  t584 = extract<63:56>(v5978)
  t585 = extract<55:48>(v5978)
  t586 = extract<47:40>(v5978)
  t587 = extract<39:32>(v5978)
  t588 = extract<31:24>(v5978)
  t589 = extract<23:16>(v5978)
  t590 = extract<15:8>(v5978)
  t591 = extract<63:56>(v6007)
  t592 = extract<55:48>(v6007)
  t593 = extract<47:40>(v6007)
  t594 = extract<39:32>(v6007)
  t595 = extract<31:24>(v6007)
  t596 = extract<23:16>(v6007)
  t597 = extract<15:8>(v6007)
  t598 = extract<31:0>(v6103)
  t599 = extract<31:0>(v6182)
  t600 = extract<31:0>(v6257)
  t601 = extract<63:56>(v6305)
  t602 = extract<55:48>(v6305)
  t603 = extract<47:40>(v6305)
  t604 = extract<39:32>(v6305)
  t605 = extract<31:24>(v6305)
  t606 = extract<23:16>(v6305)
  t607 = extract<15:8>(v6305)
  t608 = extract<31:0>(v6340)
  t609 = extract<63:56>(v6388)
  t610 = extract<55:48>(v6388)
  t611 = extract<47:40>(v6388)
  t612 = extract<39:32>(v6388)
  t613 = extract<31:24>(v6388)
  t614 = extract<23:16>(v6388)
  t615 = extract<15:8>(v6388)
  t616 = extract<31:0>(v6490)
  t617 = extract<63:56>(v6518)
  t618 = extract<55:48>(v6518)
  t619 = extract<47:40>(v6518)
  t620 = extract<39:32>(v6518)
  t621 = extract<31:24>(v6518)
  t622 = extract<23:16>(v6518)
  t623 = extract<15:8>(v6518)
  t624 = extract<63:56>(v6555)
  t625 = extract<55:48>(v6555)
  t626 = extract<47:40>(v6555)
  t627 = extract<39:32>(v6555)
  t628 = extract<31:24>(v6555)
  t629 = extract<23:16>(v6555)
  t630 = extract<15:8>(v6555)
  t631 = (extract<31:0>(v6575) & extract<31:0>(v6471))
  t632 = extract<63:56>(v6578)
  t633 = extract<55:48>(v6578)
  t634 = extract<47:40>(v6578)
  t635 = extract<39:32>(v6578)
  t636 = extract<31:24>(v6577)
  t637 = extract<23:16>(v6577)
  t638 = extract<15:8>(v6577)
  t639 = extract<31:0>(v6613)
  t640 = extract<63:56>(v6652)
  t641 = extract<55:48>(v6652)
  t642 = extract<47:40>(v6652)
  t643 = extract<39:32>(v6652)
  t644 = extract<31:24>(v6652)
  t645 = extract<23:16>(v6652)
  t646 = extract<15:8>(v6652)
  t647 = (extract<31:0>(v6694) & extract<31:0>(v5367))
  t648 = extract<63:56>(v6697)
  t649 = extract<55:48>(v6697)
  t650 = extract<47:40>(v6697)
  t651 = extract<39:32>(v6697)
  t652 = extract<31:24>(v6696)
  t653 = extract<23:16>(v6696)
  t654 = extract<15:8>(v6696)
  t655 = extract<63:56>(v6777)
  t656 = extract<55:48>(v6777)
  t657 = extract<47:40>(v6777)
  t658 = extract<39:32>(v6777)
  t659 = extract<31:24>(v6777)
  t660 = extract<23:16>(v6777)
  t661 = extract<15:8>(v6777)
  t662 = extract<63:56>(v6792)
  t663 = extract<55:48>(v6792)
  t664 = extract<47:40>(v6792)
  t665 = extract<39:32>(v6792)
  t666 = extract<31:24>(v6792)
  t667 = extract<23:16>(v6792)
  t668 = extract<15:8>(v6792)
  t669 = extract<31:0>(v6855)
  t670 = extract<31:0>(v6846)
  t671 = extract<31:0>(v6923)
  t672 = (v6989 - v6996)
  t673 = extract<31:0>(v7032)
  t674 = (v7090 - v7097)
  t675 = extract<31:0>(v7133)
  t676 = (v7190 - v7197)
  t677 = (extract<31:0>(v7209) & extract<31:0>(v7114))
  t678 = extract<31:0>(v7243)
  t679 = extract<63:56>(v7681)
  t680 = extract<55:48>(v7681)
  t681 = extract<47:40>(v7681)
  t682 = extract<39:32>(v7681)
  t683 = extract<31:24>(v7681)
  t684 = extract<23:16>(v7681)
  t685 = extract<15:8>(v7681)
  t686 = (((v5352 == 0) ? 0x1 : 0x0) | v5330)
  t687 = zext<?>(v7765)
  t688 = (extract<31:0>(v7754) & v7766)
  t689 = (v7769 | 0x1)
  t690 = extract<63:56>(v8030)
  t691 = extract<55:48>(v8030)
  t692 = extract<47:40>(v8030)
  t693 = extract<39:32>(v8030)
  t694 = extract<31:24>(v8030)
  t695 = extract<23:16>(v8030)
  t696 = extract<15:8>(v8030)
  t697 = extract<63:56>(v7876)
  t698 = extract<55:48>(v7876)
  t699 = extract<47:40>(v7876)
  t700 = extract<39:32>(v7876)
  t701 = extract<31:24>(v7876)
  t702 = extract<23:16>(v7876)
  t703 = extract<15:8>(v7876)
  t704 = extract<63:56>(v7958)
  t705 = extract<55:48>(v7958)
  t706 = extract<47:40>(v7958)
  t707 = extract<39:32>(v7958)
  t708 = extract<31:24>(v7958)
  t709 = extract<23:16>(v7958)
  t710 = extract<15:8>(v7958)
  t711 = (v6696 | v6577)
  t712 = extract<63:56>(v8173)
  t713 = extract<55:48>(v8173)
  t714 = extract<47:40>(v8173)
  t715 = extract<39:32>(v8173)
  t716 = extract<31:24>(v8173)
  t717 = extract<23:16>(v8173)
  t718 = extract<15:8>(v8173)
  t719 = extract<63:56>(v8204)
  t720 = extract<55:48>(v8204)
  t721 = extract<47:40>(v8204)
  t722 = extract<39:32>(v8204)
  t723 = extract<31:24>(v8204)
  t724 = extract<23:16>(v8204)
  t725 = extract<15:8>(v8204)
  t726 = extract<63:56>(v8326)
  t727 = extract<55:48>(v8326)
  t728 = extract<47:40>(v8326)
  t729 = extract<39:32>(v8326)
  t730 = extract<31:24>(v8326)
  t731 = extract<23:16>(v8326)
  t732 = extract<15:8>(v8326)
  t733 = extract<63:56>(v8443)
  t734 = extract<55:48>(v8443)
  t735 = extract<47:40>(v8443)
  t736 = extract<39:32>(v8443)
  t737 = extract<31:24>(v8443)
  t738 = extract<23:16>(v8443)
  t739 = extract<15:8>(v8443)
  t740 = extract<63:56>(v8532)
  t741 = extract<55:48>(v8532)
  t742 = extract<47:40>(v8532)
  t743 = extract<39:32>(v8532)
  t744 = extract<31:24>(v8532)
  t745 = extract<23:16>(v8532)
  t746 = extract<15:8>(v8532)
  t747 = extract<63:56>(v8836)
  t748 = extract<55:48>(v8836)
  t749 = extract<47:40>(v8836)
  t750 = extract<39:32>(v8836)
  t751 = extract<31:24>(v8836)
  t752 = extract<23:16>(v8836)
  t753 = extract<15:8>(v8836)
  t754 = extract<63:56>(v8868)
  t755 = extract<55:48>(v8868)
  t756 = extract<47:40>(v8868)
  t757 = extract<39:32>(v8868)
  t758 = extract<31:24>(v8868)
  t759 = extract<23:16>(v8868)
  t760 = extract<15:8>(v8868)
  t761 = extract<63:56>(v8866)
  t762 = extract<55:48>(v8866)
  t763 = extract<47:40>(v8866)
  t764 = extract<39:32>(v8866)
  t765 = extract<31:24>(v8866)
  t766 = extract<23:16>(v8866)
  t767 = extract<15:8>(v8866)
  t768 = extract<31:0>(v8816)
  t769 = extract<31:24>(v8816)
  t770 = extract<23:16>(v8816)
  t771 = extract<15:8>(v8816)
  t772 = extract<63:56>(v8822)
  t773 = extract<55:48>(v8822)
  t774 = extract<47:40>(v8822)
  t775 = extract<39:32>(v8822)
  t776 = extract<31:24>(v8822)
  t777 = extract<23:16>(v8822)
  t778 = extract<15:8>(v8822)
  t779 = extract<7:0>(v8816)
  t780 = (0x2 * extract<7:0>(v8816))
  t781 = (0x3 * extract<7:0>(v8816))
  t782 = (0x4 * extract<7:0>(v8816))
  t783 = (0x5 * extract<7:0>(v8816))
  t784 = (0x6 * extract<7:0>(v8816))
  t785 = (0x7 * extract<7:0>(v8816))
  t786 = (0x8 * extract<7:0>(v8816))
  t787 = (0x9 * extract<7:0>(v8816))
  t788 = (0xa * extract<7:0>(v8816))
  t789 = (0xb * extract<7:0>(v8816))
  t790 = (0xc * extract<7:0>(v8816))
  t791 = (0xd * extract<7:0>(v8816))
  t792 = (0xe * extract<7:0>(v8816))
  t793 = (0xf * extract<7:0>(v8816))
  t794 = (0x10 * extract<7:0>(v8816))
  t795 = (0x11 * extract<7:0>(v8816))
  t796 = (0x12 * extract<7:0>(v8816))
  t797 = (0x13 * extract<7:0>(v8816))
  t798 = (0x14 * extract<7:0>(v8816))
  t799 = (0x15 * extract<7:0>(v8816))
  t800 = (0x16 * extract<7:0>(v8816))
  t801 = (0x17 * extract<7:0>(v8816))
  t802 = (0x18 * extract<7:0>(v8816))
  t803 = (0x19 * extract<7:0>(v8816))
  t804 = (0x1a * extract<7:0>(v8816))
  t805 = (0x1b * extract<7:0>(v8816))
  t806 = (0x1c * extract<7:0>(v8816))
  t807 = (0x1d * extract<7:0>(v8816))
  t808 = (0x1e * extract<7:0>(v8816))
  t809 = (0x1f * extract<7:0>(v8816))
  t810 = (0x20 * extract<7:0>(v8816))
  t811 = (0x21 * extract<7:0>(v8816))
  t812 = (0x22 * extract<7:0>(v8816))
  t813 = (0x23 * extract<7:0>(v8816))
  t814 = (0x24 * extract<7:0>(v8816))
  t815 = (0x25 * extract<7:0>(v8816))
  t816 = (0x26 * extract<7:0>(v8816))
  t817 = (0x27 * extract<7:0>(v8816))
  t818 = (0x28 * extract<7:0>(v8816))
  t819 = (0x29 * extract<7:0>(v8816))
  t820 = (0x2a * extract<7:0>(v8816))
  t821 = (0x2b * extract<7:0>(v8816))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141224845: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b8d971: mov rbp, rsp
    rbp = v2770;

    // 0x142b8d97b: mov r11, r12
    r11 = v2673;

    // 0x142b8d97e: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x142b8d986: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142b8d9b5: mov r9, rdx
    r9 = v2840;

    // 0x142b8d9c6: imul r12, r10
    r12 = t1;

    // 0x142b8d9d6: lea ecx, [r12 + rsi]
    rcx = t2;

    // 0x142b8d9df: and ecx, edi
    rcx = t3;

    // 0x142b8d9e1: mov r8, r12
    r8 = v2848;

    // 0x142b8d9e4: shr r8, 0x16
    r8 = t4;

    // 0x142b8d9ec: setb dl
    rdx = t5;

    // 0x142b8d9ef: add r8d, edx
    r8 = t6;

    // 0x142b8d9f2: add edi, r8d
    rdi = t7;

    // 0x142b8d9f5: mov rsi, rdi
    rsi = v2914;

    // 0x142b8d9f8: shl rsi, 0x16
    rsi = t8;

    // 0x142b8d9fc: or rcx, rsi
    rcx = t9;

    // 0x142b8d9ff: mov rsi, r12
    rsi = v2848;

    // 0x142b8da02: shr rsi, 0x2c
    rsi = t10;

    // 0x142b8da06: not edi
    rdi = t11;

    // 0x142b8da10: setne bl
    rbx = t12;

    // 0x142b8da1c: mov r8, qword ptr [r11]
    r8 = v2710;

    // 0x142b8da26: sete dil
    rdi = t13;

    // 0x142b8da2a: and edi, edx
    rdi = t14;

    // 0x142b8da2c: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x142b8da37: or edi, ebx
    rdi = t15;

    // 0x142b8da39: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x142b8da44: lea edx, [rsi + rdi]
    rdx = t16;

    // 0x142b8da47: dec edx
    rdx = t17;

    // 0x142b8da49: shl rdx, 0x2c
    rdx = t18;

    // 0x142b8da57: and rsi, rcx
    rsi = t19;

    // 0x142b8da61: sub rsi, rdi
    rsi = t20;

    // 0x142b8da64: add rsi, rdx
    rsi = t21;

    // 0x142b8da7d: mov rbx, r9
    rbx = v2842;

    // 0x142b8da84: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x142b8da8c: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x142b8da97: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x142b8daa2: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x142b8dab0: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x142b8dabe: mov r13, qword ptr [r11 + 0xf0]
    r13 = v2406;

    // 0x142b8dac5: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x142b8dad3: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x142b8dae1: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x142b8daef: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x142b8db00: mov r11, rdi
    r11 = v3064;

    // 0x142b8db0d: mov rdi, rcx
    rdi = v3242;

    // 0x142b8db10: mov r8, rcx
    r8 = v3242;

    // 0x142b8db13: xor rdi, rsi
    rdi = v3246;

    // 0x142b8db1a: mov rdx, rdi
    rdx = v3259;

    // 0x142b8db28: mov r9, rdi
    r9 = v3259;

    // 0x142b8db3c: mov r14, r9
    r14 = v3316;

    // 0x142b8db49: mov rdi, r8
    rdi = v3250;

    // 0x142b8db4c: mov r9, r8
    r9 = v3250;

    // 0x142b8db4f: xor rdi, rsi
    rdi = v3322;

    // 0x142b8db56: mov rdx, rdi
    rdx = v3335;

    // 0x142b8db5d: mov r8, rdi
    r8 = v3335;

    // 0x142b8db74: mov r15, r14
    r15 = v3320;

    // 0x142b8db8e: mov r8, r9
    r8 = v3326;

    // 0x142b8db91: mov r14, r9
    r14 = v3326;

    // 0x142b8db9b: xor r8, rdi
    r8 = v3397;

    // 0x142b8dba2: mov rdx, r8
    rdx = v3421;

    // 0x142b8dba9: mov r9, r8
    r9 = v3421;

    // 0x142b8dbd7: sub r12, r11
    r12 = t22;

    // 0x142b8dbe4: imul r8, r10
    r8 = t23;

    // 0x142b8dbec: add r8, rdx
    r8 = t24;

    // 0x142b8dc02: mov r9, r14
    r9 = v3401;

    // 0x142b8dc05: xor r9, rsi
    r9 = v3536;

    // 0x142b8dc0c: mov rdx, r9
    rdx = v3547;

    // 0x142b8dc13: mov r10, r9
    r10 = v3547;

    // 0x142b8dc49: add r8, r12
    r8 = v3496;

    // 0x142b8dc61: mov rcx, r13
    rcx = v3188;

    // 0x142b8dc78: or r12, rcx
    r12 = v3659;

    // 0x142b8dc7d: mov rcx, r13
    rcx = v3188;

    // 0x142b8dca9: mov rdx, r13
    rdx = v3188;

    // 0x142b8dcac: mov r10, r13
    r10 = v3188;

    // 0x142b8dcaf: xor r10, r9
    r10 = v3766;

    // 0x142b8dcb6: mov rsi, r10
    rsi = v3779;

    // 0x142b8dcbd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2796;

    // 0x142b8dccc: mov rax, r10
    rax = v3779;

    // 0x142b8dcda: or r12, r11
    r12 = v3759;

    // 0x142b8dce7: mov r14, rdx
    r14 = v3768;

    // 0x142b8dcea: xor r14, r11
    r14 = v3838;

    // 0x142b8dcf1: mov rsi, r14
    rsi = v3849;

    // 0x142b8dcf8: mov r15, r14
    r15 = v3849;

    // 0x142b8dd28: mov r10, rdx
    r10 = v3768;

    // 0x142b8dd2b: xor r10, r9
    r10 = v3911;

    // 0x142b8dd32: mov rsi, r10
    rsi = v3933;

    // 0x142b8dd39: mov r11, r10
    r11 = v3933;

    // 0x142b8dd77: mov r9, rbx
    r9 = v4017;

    // 0x142b8dd7f: or rsi, rcx
    rsi = v3972;

    // 0x142b8dd96: mov r11, rdx
    r11 = v3768;

    // 0x142b8dd99: xor r11, r10
    r11 = v4056;

    // 0x142b8dda0: mov rsi, r11
    rsi = v4067;

    // 0x142b8dda7: mov r14, r11
    r14 = v4067;

    // 0x142b8ddf1: mov rax, rbx
    rax = v4017;

    // 0x142b8de21: mov r14, rdi
    r14 = v4210;

    // 0x142b8de24: xor r14, rdx
    r14 = v4212;

    // 0x142b8de2b: mov rsi, r14
    rsi = v4223;

    // 0x142b8de32: mov r8, r14
    r8 = v4223;

    // 0x142b8de53: mov r14, rdi
    r14 = v4210;

    // 0x142b8de56: xor r14, rdx
    r14 = v4269;

    // 0x142b8de5d: mov rsi, r14
    rsi = v4280;

    // 0x142b8de64: mov rax, r14
    rax = v4280;

    // 0x142b8de7b: mov rdx, rax
    rdx = v4320;

    // 0x142b8de95: mov r8, rdi
    r8 = v4210;

    // 0x142b8de9f: xor r8, rax
    r8 = v4342;

    // 0x142b8dea6: mov rsi, r8
    rsi = v4364;

    // 0x142b8dead: mov r15, r8
    r15 = v4364;

    // 0x142b8ded8: imul r9, r13
    r9 = v4021;

    // 0x142b8def0: xor rdi, rax
    rdi = v4455;

    // 0x142b8def7: mov rsi, rdi
    rsi = v4464;

    // 0x142b8defe: mov r15, rdi
    r15 = v4464;

    // 0x142b8df2d: mov rdx, rax
    rdx = v4529;

    // 0x142b8df37: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3149;

    // 0x142b8df60: add rcx, r11
    rcx = v4579;

    // 0x142b8df63: mov r10, qword ptr [rbp - 0x20]
    r10 = v2842;

    // 0x142b8df6f: mov rcx, rbx
    rcx = v4549;

    // 0x142b8df9b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3123;

    // 0x142b8df9f: mov r9d, ecx
    r9 = t25;

    // 0x142b8dfa2: sub r9d, edx
    r9 = t25;

    // 0x142b8dfb0: and r9d, esi
    r9 = t26;

    // 0x142b8dfb8: mov rdi, rcx
    rdi = v4675;

    // 0x142b8dfbb: mov r11, rcx
    r11 = v4675;

    // 0x142b8dfbe: shr rdi, 0x19
    rdi = t27;

    // 0x142b8dfc2: mov rsi, rdx
    rsi = v4623;

    // 0x142b8dfc5: mov r14, rdx
    r14 = v4623;

    // 0x142b8dfe0: seta r8b
    r8 = t28;

    // 0x142b8dfe4: add edi, r8d
    rdi = t29;

    // 0x142b8dfe7: mov eax, edi
    rax = t29;

    // 0x142b8dfe9: sub eax, esi
    rax = t29;

    // 0x142b8dfeb: sub eax, ecx
    rax = t29;

    // 0x142b8dfed: mov r15d, eax
    r15 = t29;

    // 0x142b8dff0: shl rax, 0x19
    rax = t30;

    // 0x142b8dff4: or r9, rax
    r9 = t31;

    // 0x142b8dff7: and r15d, ebx
    r15 = t32;

    // 0x142b8dffa: shr r11, 0x32
    r11 = t33;

    // 0x142b8e00d: seta al
    rax = t34;

    // 0x142b8e019: sete r15b
    r15 = t35;

    // 0x142b8e01d: and r15d, r8d
    r15 = t36;

    // 0x142b8e020: or r15d, eax
    r15 = t37;

    // 0x142b8e037: add r15d, r11d
    r15 = t38;

    // 0x142b8e03a: sub r15d, edi
    r15 = t38;

    // 0x142b8e03d: shl r15, 0x32
    r15 = t39;

    // 0x142b8e04b: and r9, rax
    r9 = t40;

    // 0x142b8e04e: or r9, r15
    r9 = t41;

    // 0x142b8e05b: mov rdi, r9
    rdi = v5000;

    // 0x142b8e05e: xor rdi, rax
    rdi = t42;

    // 0x142b8e061: imul rdi, rax
    rdi = t43;

    // 0x142b8e065: mov rsi, rdi
    rsi = v5018;

    // 0x142b8e068: shr rsi, 0x3c
    rsi = t44;

    // 0x142b8e06c: mov r11, rdi
    r11 = v5018;

    // 0x142b8e076: shr r11, cl
    r11 = t45;

    // 0x142b8e079: mov ecx, esi
    rcx = t46;

    // 0x142b8e07b: shr r11, cl
    r11 = t47;

    // 0x142b8e07e: xor r11, rdi
    r11 = t48;

    // 0x142b8e081: imul r11, rax
    r11 = t49;

    // 0x142b8e08f: mov rdi, r9
    rdi = v5000;

    // 0x142b8e092: xor rdi, rax
    rdi = t50;

    // 0x142b8e095: imul rdi, rax
    rdi = t51;

    // 0x142b8e099: mov rsi, rdi
    rsi = v5076;

    // 0x142b8e09c: shr rsi, 0x3c
    rsi = t52;

    // 0x142b8e0a0: mov rdx, rdi
    rdx = v5076;

    // 0x142b8e0a6: shr rdx, cl
    rdx = t53;

    // 0x142b8e0a9: mov ecx, esi
    rcx = t54;

    // 0x142b8e0ab: shr rdx, cl
    rdx = t55;

    // 0x142b8e0ae: xor rdx, rdi
    rdx = t56;

    // 0x142b8e0b1: imul rdx, rax
    rdx = t57;

    // 0x142b8e0b5: xor r11, rdx
    r11 = t58;

    // 0x142b8e0c2: xor rdi, r11
    rdi = t59;

    // 0x142b8e0cf: mov r11, r9
    r11 = v5000;

    // 0x142b8e0d2: xor r11, rax
    r11 = t60;

    // 0x142b8e0d5: imul r11, rax
    r11 = t61;

    // 0x142b8e0d9: mov rsi, r11
    rsi = v5148;

    // 0x142b8e0dc: shr rsi, 0x3c
    rsi = t62;

    // 0x142b8e0e0: mov r14, r11
    r14 = v5148;

    // 0x142b8e0e6: shr r14, cl
    r14 = t63;

    // 0x142b8e0e9: mov ecx, esi
    rcx = t64;

    // 0x142b8e0eb: shr r14, cl
    r14 = t65;

    // 0x142b8e0ee: xor r14, r11
    r14 = t66;

    // 0x142b8e0f1: imul r14, rax
    r14 = t67;

    // 0x142b8e0f5: xor r14, rdx
    r14 = t68;

    // 0x142b8e106: xor r11, r14
    r11 = t69;

    // 0x142b8e113: mov r14, r9
    r14 = v5000;

    // 0x142b8e116: xor r14, rax
    r14 = t70;

    // 0x142b8e119: imul r14, rax
    r14 = t71;

    // 0x142b8e11d: mov rsi, r14
    rsi = v5231;

    // 0x142b8e120: shr rsi, 0x3c
    rsi = t72;

    // 0x142b8e124: mov r15, r14
    r15 = v5231;

    // 0x142b8e12a: shr r15, cl
    r15 = t73;

    // 0x142b8e12d: mov ecx, esi
    rcx = t74;

    // 0x142b8e12f: shr r15, cl
    r15 = t75;

    // 0x142b8e132: xor r15, r14
    r15 = t76;

    // 0x142b8e135: imul r15, rax
    r15 = t77;

    // 0x142b8e139: xor r15, rdx
    r15 = t78;

    // 0x142b8e14d: sete cl
    rcx = t79;

    // 0x142b8e157: setne dl
    rdx = t80;

    // 0x142b8e165: or r11, rdi
    r11 = t81;

    // 0x142b8e168: setne al
    rax = t82;

    // 0x142b8e172: sete cl
    rcx = t83;

    // 0x142b8e178: or rdx, qword ptr [rbp - 0x50]
    rdx = t84;

    // 0x142b8e17c: or rdx, rax
    rdx = t85;

    // 0x142b8e17f: imul r12, rdx
    r12 = t86;

    // 0x142b8e195: mov rsi, rax
    rsi = v5398;

    // 0x142b8e198: sub rsi, r12
    rsi = t87;

    // 0x142b8e19b: add r12, rcx
    r12 = t88;

    // 0x142b8e1ad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3136;

    // 0x142b8e1b1: mov ecx, edi
    rcx = t89;

    // 0x142b8e1b3: and ecx, ebx
    rcx = t90;

    // 0x142b8e1ba: mov esi, edi
    rsi = t91;

    // 0x142b8e1bc: and esi, eax
    rsi = t92;

    // 0x142b8e1be: add esi, esi
    rsi = t93;

    // 0x142b8e1c0: add eax, edi
    rax = t94;

    // 0x142b8e1c2: and eax, ebx
    rax = t95;

    // 0x142b8e1c4: neg esi
    rsi = t96;

    // 0x142b8e1c6: lea r12d, [rdi + rsi]
    r12 = t97;

    // 0x142b8e1ca: add r12d, 0xcfbc14
    r12 = t98;

    // 0x142b8e1d1: and r12d, ebx
    r12 = t99;

    // 0x142b8e1d4: mov rsi, rdi
    rsi = v5461;

    // 0x142b8e1d7: shr rsi, 0x19
    rsi = t100;

    // 0x142b8e1db: mov r11d, esi
    r11 = t101;

    // 0x142b8e1de: and r11d, ebx
    r11 = t102;

    // 0x142b8e1e1: mov r14, rdi
    r14 = v5461;

    // 0x142b8e1e4: shr r14, 0x18
    r14 = t103;

    // 0x142b8e1e8: and r14d, 0x1e78f16
    r14 = t104;

    // 0x142b8e1f5: seta r15b
    r15 = t105;

    // 0x142b8e1fb: adc esi, 0x1f3c78b
    rsi = t106;

    // 0x142b8e201: mov r8d, esi
    r8 = t106;

    // 0x142b8e204: sub r8d, r14d
    r8 = t107;

    // 0x142b8e207: sub r8d, r15d
    r8 = t108;

    // 0x142b8e20a: mov eax, r8d
    rax = t108;

    // 0x142b8e20d: shl r8, 0x19
    r8 = t109;

    // 0x142b8e211: or r8, r12
    r8 = t110;

    // 0x142b8e214: and eax, ebx
    rax = t111;

    // 0x142b8e216: and esi, ebx
    rsi = t112;

    // 0x142b8e218: mov r12, rdi
    r12 = v5461;

    // 0x142b8e21b: shr r12, 0x32
    r12 = t113;

    // 0x142b8e21f: shr rdi, 0x31
    rdi = t114;

    // 0x142b8e223: and edi, 0xad1
    rdi = t115;

    // 0x142b8e22d: seta cl
    rcx = t116;

    // 0x142b8e230: or r14d, r15d
    r14 = t117;

    // 0x142b8e233: neg r14d
    r14 = t118;

    // 0x142b8e23f: sete al
    rax = t119;

    // 0x142b8e242: and eax, r15d
    rax = t120;

    // 0x142b8e245: or eax, ecx
    rax = t121;

    // 0x142b8e247: add eax, edi
    rax = t122;

    // 0x142b8e24c: adc r12w, 0
    r12 = t123;

    // 0x142b8e251: sub r12d, eax
    r12 = t124;

    // 0x142b8e25e: and r8, rax
    r8 = t125;

    // 0x142b8e261: add r12d, 0x568
    r12 = t126;

    // 0x142b8e268: shl r12, 0x32
    r12 = t127;

    // 0x142b8e26c: or r8, r12
    r8 = t128;

    // 0x142b8e27d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2796;

    // 0x142b8e284: mov r8, qword ptr [rbp - 0x10]
    r8 = v4629;

    // 0x142b8e2b5: imul r11, rdx
    r11 = t129;

    // 0x142b8e2b9: imul rcx, rdx
    rcx = t130;

    // 0x142b8e2ca: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4171;

    // 0x142b8e2e6: add rax, rdx
    rax = v5931;

    // 0x142b8e2e9: mov r8, qword ptr [rbp - 0x18]
    r8 = v5398;

    // 0x142b8e2ed: sub r8, r11
    r8 = t131;

    // 0x142b8e2f4: add r11, rdx
    r11 = t132;

    // 0x142b8e2fe: add rdx, rcx
    rdx = t133;

    // 0x142b8e308: sub rax, rcx
    rax = t134;

    // 0x142b8e315: add rcx, rax
    rcx = t135;

    // 0x142b8e336: mov r15, rsi
    r15 = v5834;

    // 0x142b8e35d: mov rdi, rdx
    rdi = v6074;

    // 0x142b8e36a: mov r14, qword ptr [rbp - 0x80]
    r14 = v3123;

    // 0x142b8e36e: mov rbx, r14
    rbx = v6086;

    // 0x142b8e371: xor rbx, rdx
    rbx = t136;

    // 0x142b8e374: imul rbx, rdx
    rbx = t137;

    // 0x142b8e378: mov rsi, rbx
    rsi = v6097;

    // 0x142b8e37b: shr rsi, 0x3c
    rsi = t138;

    // 0x142b8e37f: mov r11, rbx
    r11 = v6097;

    // 0x142b8e385: shr r11, cl
    r11 = t139;

    // 0x142b8e388: mov ecx, esi
    rcx = t140;

    // 0x142b8e38a: shr r11, cl
    r11 = t141;

    // 0x142b8e391: add rdi, rax
    rdi = v6082;

    // 0x142b8e39b: xor r11, rbx
    r11 = t142;

    // 0x142b8e39e: imul r11, rdx
    r11 = t143;

    // 0x142b8e3ac: mov rbx, r14
    rbx = v6086;

    // 0x142b8e3af: xor rbx, rdx
    rbx = t144;

    // 0x142b8e3b2: imul rbx, rdx
    rbx = t145;

    // 0x142b8e3b6: mov rsi, rbx
    rsi = v6176;

    // 0x142b8e3b9: shr rsi, 0x3c
    rsi = t146;

    // 0x142b8e3bd: mov rax, rbx
    rax = v6176;

    // 0x142b8e3c3: shr rax, cl
    rax = t147;

    // 0x142b8e3c6: mov ecx, esi
    rcx = t148;

    // 0x142b8e3c8: shr rax, cl
    rax = t149;

    // 0x142b8e3cb: xor rax, rbx
    rax = t150;

    // 0x142b8e3ce: imul rax, rdx
    rax = t151;

    // 0x142b8e3d2: xor r11, rax
    r11 = t152;

    // 0x142b8e3df: add rbx, r11
    rbx = t153;

    // 0x142b8e3ec: mov r11, r14
    r11 = v6086;

    // 0x142b8e3ef: mov r12, r14
    r12 = v6086;

    // 0x142b8e3f2: xor r11, rdx
    r11 = t154;

    // 0x142b8e3f5: imul r11, rdx
    r11 = t155;

    // 0x142b8e3f9: mov rsi, r11
    rsi = v6251;

    // 0x142b8e3fc: shr rsi, 0x3c
    rsi = t156;

    // 0x142b8e400: mov r14, r11
    r14 = v6251;

    // 0x142b8e406: shr r14, cl
    r14 = t157;

    // 0x142b8e409: mov ecx, esi
    rcx = t158;

    // 0x142b8e40b: shr r14, cl
    r14 = t159;

    // 0x142b8e40e: xor r14, r11
    r14 = t160;

    // 0x142b8e411: imul r14, rdx
    r14 = t161;

    // 0x142b8e415: xor r14, rax
    r14 = t162;

    // 0x142b8e422: xor rdx, r14
    rdx = t163;

    // 0x142b8e436: mov r11, r12
    r11 = v6242;

    // 0x142b8e439: xor r11, rdi
    r11 = t164;

    // 0x142b8e43c: imul r11, rdi
    r11 = t165;

    // 0x142b8e440: mov rsi, r11
    rsi = v6334;

    // 0x142b8e443: shr rsi, 0x3c
    rsi = t166;

    // 0x142b8e447: mov r14, r11
    r14 = v6334;

    // 0x142b8e44d: shr r14, cl
    r14 = t167;

    // 0x142b8e450: mov ecx, esi
    rcx = t168;

    // 0x142b8e452: shr r14, cl
    r14 = t169;

    // 0x142b8e455: xor r14, r11
    r14 = t170;

    // 0x142b8e458: imul r14, rdi
    r14 = t171;

    // 0x142b8e45c: xor r14, rax
    r14 = t172;

    // 0x142b8e469: xor rsi, r14
    rsi = t173;

    // 0x142b8e48c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6007;

    // 0x142b8e49b: mov rcx, rsi
    rcx = v6388;

    // 0x142b8e49e: or rcx, rdx
    rcx = t174;

    // 0x142b8e4a1: sete r14b
    r14 = t175;

    // 0x142b8e4af: mov rsi, r12
    rsi = v6242;

    // 0x142b8e4b2: xor rsi, rdi
    rsi = t176;

    // 0x142b8e4b5: imul rsi, rdi
    rsi = t177;

    // 0x142b8e4b9: mov rdx, rsi
    rdx = v6484;

    // 0x142b8e4bc: shr rdx, 0x3c
    rdx = t178;

    // 0x142b8e4c0: mov r12, rsi
    r12 = v6484;

    // 0x142b8e4c6: shr r12, cl
    r12 = t179;

    // 0x142b8e4c9: mov ecx, edx
    rcx = t180;

    // 0x142b8e4cb: shr r12, cl
    r12 = t181;

    // 0x142b8e4ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5814;

    // 0x142b8e4d2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5427;

    // 0x142b8e4d6: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5446;

    // 0x142b8e4e1: xor r12, rsi
    r12 = t182;

    // 0x142b8e4e4: imul r12, rdi
    r12 = t183;

    // 0x142b8e4e8: xor r12, rax
    r12 = t184;

    // 0x142b8e4f5: xor rax, r12
    rax = t185;

    // 0x142b8e501: sete al
    rax = t186;

    // 0x142b8e504: and eax, r14d
    rax = t187;

    // 0x142b8e507: mov rdx, rax
    rdx = v6578;

    // 0x142b8e518: xor r9, rax
    r9 = t188;

    // 0x142b8e51b: imul r9, rax
    r9 = t189;

    // 0x142b8e51f: mov rsi, r9
    rsi = v6607;

    // 0x142b8e522: shr rsi, 0x3c
    rsi = t190;

    // 0x142b8e526: mov rdi, r9
    rdi = v6607;

    // 0x142b8e52c: shr rdi, cl
    rdi = t191;

    // 0x142b8e52f: mov ecx, esi
    rcx = t192;

    // 0x142b8e531: shr rdi, cl
    rdi = t193;

    // 0x142b8e534: xor rdi, r9
    rdi = t194;

    // 0x142b8e537: imul rdi, rax
    rdi = t195;

    // 0x142b8e53b: xor rdi, qword ptr [rbp - 0x70]
    rdi = t196;

    // 0x142b8e543: imul rbx, rdx
    rbx = t197;

    // 0x142b8e547: mov rax, rdi
    rax = v6652;

    // 0x142b8e54a: sub rax, rbx
    rax = t198;

    // 0x142b8e557: add r9, rax
    r9 = t199;

    // 0x142b8e55a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5307;

    // 0x142b8e561: and edi, dword ptr [rbp - 0x68]
    rdi = t200;

    // 0x142b8e575: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3768;

    // 0x142b8e57c: xor rdx, rax
    rdx = v6715;

    // 0x142b8e583: mov rsi, rdx
    rsi = v6726;

    // 0x142b8e58a: mov r8, rdx
    r8 = v6726;

    // 0x142b8e5a3: imul r9, rdi
    r9 = t201;

    // 0x142b8e5ab: lea rax, [rbx + r9]
    rax = t202;

    // 0x142b8e5af: sub r8, rax
    r8 = t203;

    // 0x142b8e5c0: add r9, r8
    r9 = t204;

    // 0x142b8e5c3: imul r9, qword ptr [rbp - 0x50]
    r9 = v6815;

    // 0x142b8e5d2: mov r15, qword ptr [rbp - 0x120]
    r15 = v3190;

    // 0x142b8e5d9: mov r8, r15
    r8 = v6829;

    // 0x142b8e5dc: xor r8, rsi
    r8 = t205;

    // 0x142b8e5df: imul r8, rsi
    r8 = t206;

    // 0x142b8e5e3: mov rdx, r8
    rdx = v6840;

    // 0x142b8e5e6: shr rdx, 0x3c
    rdx = t207;

    // 0x142b8e5ea: mov r14, r8
    r14 = v6840;

    // 0x142b8e5ed: mov dil, byte ptr [rbp - 1]
    rdi = t208;

    // 0x142b8e5f1: mov ecx, edi
    rcx = t209;

    // 0x142b8e5f3: shr r14, cl
    r14 = t210;

    // 0x142b8e5f6: mov ecx, edx
    rcx = t211;

    // 0x142b8e5f8: shr r14, cl
    r14 = t212;

    // 0x142b8e605: sub r10, rax
    r10 = t213;

    // 0x142b8e608: sub r10, r9
    r10 = t214;

    // 0x142b8e60b: xor r14, r8
    r14 = t215;

    // 0x142b8e60e: imul r14, rsi
    r14 = t216;

    // 0x142b8e61c: mov r13, r15
    r13 = v6829;

    // 0x142b8e61f: xor r13, r8
    r13 = t217;

    // 0x142b8e622: imul r13, r8
    r13 = t218;

    // 0x142b8e626: mov rdx, r13
    rdx = v6917;

    // 0x142b8e629: shr rdx, 0x3c
    rdx = t219;

    // 0x142b8e62d: mov rsi, r13
    rsi = v6917;

    // 0x142b8e630: mov ecx, edi
    rcx = t220;

    // 0x142b8e632: shr rsi, cl
    rsi = t221;

    // 0x142b8e635: mov ecx, edx
    rcx = t222;

    // 0x142b8e637: shr rsi, cl
    rsi = t223;

    // 0x142b8e63a: xor rsi, r13
    rsi = t224;

    // 0x142b8e63d: imul rsi, r8
    rsi = t225;

    // 0x142b8e641: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x142b8e645: mov r12, qword ptr [rbp - 0x20]
    r12 = v2842;

    // 0x142b8e654: xor r14, rsi
    r14 = t226;

    // 0x142b8e667: sete r8b
    r8 = t227;

    // 0x142b8e675: mov rdx, r15
    rdx = v6829;

    // 0x142b8e678: xor rdx, r14
    rdx = t228;

    // 0x142b8e67b: imul rdx, r14
    rdx = t229;

    // 0x142b8e67f: mov rax, rdx
    rax = v7026;

    // 0x142b8e682: shr rax, 0x3c
    rax = t230;

    // 0x142b8e686: mov r13, rdx
    r13 = v7026;

    // 0x142b8e689: mov ecx, edi
    rcx = t231;

    // 0x142b8e68b: shr r13, cl
    r13 = t232;

    // 0x142b8e68e: mov ecx, eax
    rcx = t233;

    // 0x142b8e690: shr r13, cl
    r13 = t234;

    // 0x142b8e693: mov rax, qword ptr [rbp - 0xd0]
    rax = v5959;

    // 0x142b8e69a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6406;

    // 0x142b8e6a2: xor r13, rdx
    r13 = t235;

    // 0x142b8e6a5: imul r13, r14
    r13 = t236;

    // 0x142b8e6ac: xor r13, rsi
    r13 = t237;

    // 0x142b8e6bf: sete r11b
    r11 = t238;

    // 0x142b8e6cd: mov r14, r15
    r14 = v6829;

    // 0x142b8e6d0: xor r14, rax
    r14 = t239;

    // 0x142b8e6d3: imul r14, rax
    r14 = t240;

    // 0x142b8e6d7: mov rdx, r14
    rdx = v7127;

    // 0x142b8e6da: shr rdx, 0x3c
    rdx = t241;

    // 0x142b8e6de: mov r13, r14
    r13 = v7127;

    // 0x142b8e6e1: mov ecx, edi
    rcx = t242;

    // 0x142b8e6e3: shr r13, cl
    r13 = t243;

    // 0x142b8e6e6: mov ecx, edx
    rcx = t244;

    // 0x142b8e6e8: shr r13, cl
    r13 = t245;

    // 0x142b8e6eb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5978;

    // 0x142b8e6f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6440;

    // 0x142b8e6f6: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6135;

    // 0x142b8e701: xor r13, r14
    r13 = t246;

    // 0x142b8e704: imul r13, rax
    r13 = t247;

    // 0x142b8e708: xor r13, rsi
    r13 = t248;

    // 0x142b8e71d: sete al
    rax = t249;

    // 0x142b8e720: and eax, r11d
    rax = t250;

    // 0x142b8e726: mov r12, rax
    r12 = v7219;

    // 0x142b8e733: xor r15, rax
    r15 = t251;

    // 0x142b8e736: imul r15, rax
    r15 = t252;

    // 0x142b8e73a: mov rdx, r15
    rdx = v7237;

    // 0x142b8e73d: shr rdx, 0x3c
    rdx = t253;

    // 0x142b8e741: mov r11, r15
    r11 = v7237;

    // 0x142b8e744: mov ecx, edi
    rcx = t254;

    // 0x142b8e746: shr r11, cl
    r11 = t255;

    // 0x142b8e749: mov ecx, edx
    rcx = t256;

    // 0x142b8e74b: shr r11, cl
    r11 = t257;

    // 0x142b8e74e: xor r11, r15
    r11 = t258;

    // 0x142b8e751: imul r11, rax
    r11 = t259;

    // 0x142b8e755: xor r11, rsi
    r11 = t260;

    // 0x142b8e758: mov r13, qword ptr [rbp - 0x68]
    r13 = v6792;

    // 0x142b8e75c: sub r11, r13
    r11 = t261;

    // 0x142b8e75f: sub r11, r9
    r11 = t262;

    // 0x142b8e762: sub r11, r10
    r11 = v7300;

    // 0x142b8e76f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4210;

    // 0x142b8e776: xor rcx, rax
    rcx = v7316;

    // 0x142b8e77d: mov rdx, rcx
    rdx = v7327;

    // 0x142b8e784: mov r8, rcx
    r8 = v7327;

    // 0x142b8e787: mov r14, rcx
    r14 = v7327;

    // 0x142b8e78a: mov ecx, edi
    rcx = t263;

    // 0x142b8e79e: add rsi, r11
    rsi = t264;

    // 0x142b8e7b3: mov r15, r12
    r15 = v7226;

    // 0x142b8e7ba: mov rax, r8
    rax = v7384;

    // 0x142b8e7bd: sub rax, r13
    rax = t265;

    // 0x142b8e7c0: mov r11, r13
    r11 = v7290;

    // 0x142b8e7c3: sub rax, r9
    rax = t266;

    // 0x142b8e7c6: sub rax, r10
    rax = v7420;

    // 0x142b8e7c9: sub rax, rsi
    rax = v7428;

    // 0x142b8e7d6: add r14, rax
    r14 = t267;

    // 0x142b8e7e3: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3326;

    // 0x142b8e7ea: xor r13, rax
    r13 = v7454;

    // 0x142b8e7f1: mov rdx, r13
    rdx = v7465;

    // 0x142b8e7f8: mov r12, r13
    r12 = v7465;

    // 0x142b8e7fb: mov ecx, edi
    rcx = t268;

    // 0x142b8e805: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4529;

    // 0x142b8e80c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2842;

    // 0x142b8e812: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3612;

    // 0x142b8e826: mov rax, r12
    rax = v7530;

    // 0x142b8e829: sub rax, r11
    rax = t269;

    // 0x142b8e830: mov r13, rcx
    r13 = v7503;

    // 0x142b8e83a: sub rax, r9
    rax = t270;

    // 0x142b8e83d: sub rax, r10
    rax = v7564;

    // 0x142b8e840: sub rax, rsi
    rax = v7572;

    // 0x142b8e843: sub rax, r14
    rax = v7580;

    // 0x142b8e850: add rcx, rax
    rcx = t271;

    // 0x142b8e853: add rbx, qword ptr [rbp - 0xa8]
    rbx = t272;

    // 0x142b8e85a: add rbx, qword ptr [rbp - 0x70]
    rbx = t273;

    // 0x142b8e85e: add rbx, r9
    rbx = t274;

    // 0x142b8e861: add rbx, r10
    rbx = v7622;

    // 0x142b8e864: add rbx, rsi
    rbx = v7630;

    // 0x142b8e867: add rbx, r14
    rbx = v7638;

    // 0x142b8e874: add rax, rbx
    rax = t275;

    // 0x142b8e87b: mov r14, rdx
    r14 = v7512;

    // 0x142b8e882: add rax, rcx
    rax = v7656;

    // 0x142b8e893: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2796;

    // 0x142b8e89a: mov r9, qword ptr [rbp - 0x140]
    r9 = v3003;

    // 0x142b8e8a1: sub rax, r9
    rax = t276;

    // 0x142b8e8ae: add rsi, rax
    rsi = t277;

    // 0x142b8e8b1: mov rax, qword ptr [rbp - 0x60]
    rax = v6555;

    // 0x142b8e8b5: or rax, qword ptr [rbp - 0xe0]
    rax = t278;

    // 0x142b8e8bf: or rax, qword ptr [rbp - 0xe8]
    rax = t279;

    // 0x142b8e8c6: setne r11b
    r11 = t280;

    // 0x142b8e8ca: mov rax, qword ptr [rbp - 0xf0]
    rax = v5354;

    // 0x142b8e8d1: or al, byte ptr [rbp - 0xf8]
    rax = t281;

    // 0x142b8e8d7: movzx eax, al
    rax = t282;

    // 0x142b8e8da: and r11d, eax
    r11 = t283;

    // 0x142b8e8dd: or r11d, dword ptr [rbp - 0x50]
    r11 = t284;

    // 0x142b8e8e1: imul rsi, r11
    rsi = t285;

    // 0x142b8e8f3: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3093;

    // 0x142b8e8fe: sub rax, r9
    rax = t286;

    // 0x142b8e901: sub rax, rsi
    rax = t287;

    // 0x142b8e904: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6967;

    // 0x142b8e90c: add rax, rsi
    rax = v7785;

    // 0x142b8e90f: add r9, rax
    r9 = t288;

    // 0x142b8e912: mov rsi, r13
    rsi = v7551;

    // 0x142b8e915: or rsi, r15
    rsi = v7395;

    // 0x142b8e91c: or rsi, r14
    rsi = v7668;

    // 0x142b8e91f: neg rax
    rax = t289;

    // 0x142b8e926: add rax, r9
    rax = v7829;

    // 0x142b8e929: mov r10, qword ptr [rbp - 0x150]
    r10 = v3024;

    // 0x142b8e930: mov r14, qword ptr [rbp - 0x80]
    r14 = v3123;

    // 0x142b8e934: sub r14, r10
    r14 = t290;

    // 0x142b8e937: imul r14, r11
    r14 = t291;

    // 0x142b8e93b: mov r15, qword ptr [rbp - 0x118]
    r15 = v4623;

    // 0x142b8e942: sub r15, r10
    r15 = t292;

    // 0x142b8e945: sub r15, r14
    r15 = t293;

    // 0x142b8e94c: add r15, r14
    r15 = v7896;

    // 0x142b8e94f: add r10, r15
    r10 = t294;

    // 0x142b8e952: neg r15
    r15 = t295;

    // 0x142b8e959: add r15, r10
    r15 = v7930;

    // 0x142b8e95c: mov r13, r15
    r13 = v7950;

    // 0x142b8e95f: or rsi, rcx
    rsi = v7815;

    // 0x142b8e96a: add rdx, rbx
    rdx = v7793;

    // 0x142b8e97a: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3175;

    // 0x142b8e981: sub rbx, r10
    rbx = t296;

    // 0x142b8e98e: add r14, rbx
    r14 = t297;

    // 0x142b8e993: mov r15, qword ptr [rbp - 0x128]
    r15 = v4120;

    // 0x142b8e99a: or r15, qword ptr [rbp - 0x130]
    r15 = v4036;

    // 0x142b8e9a1: mov r15, qword ptr [rbp - 0x100]
    r15 = v2792;

    // 0x142b8e9a8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7681;

    // 0x142b8e9c8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6578;

    // 0x142b8e9cc: imul rax, rdx
    rax = t298;

    // 0x142b8e9da: add r13, rax
    r13 = t299;

    // 0x142b8e9dd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6697;

    // 0x142b8e9e4: imul r13, rcx
    r13 = t300;

    // 0x142b8e9e8: or ecx, edx
    rcx = t301;

    // 0x142b8e9f9: or rbx, rsi
    rbx = v7960;

    // 0x142b8ea00: add rcx, r14
    rcx = v8119;

    // 0x142b8ea0a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3768;

    // 0x142b8ea11: mov r10, qword ptr [rbp - 0x40]
    r10 = v5814;

    // 0x142b8ea15: sub rcx, r10
    rcx = t302;

    // 0x142b8ea1c: add rcx, r10
    rcx = v8159;

    // 0x142b8ea26: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2794;

    // 0x142b8ea37: imul r10, rcx
    r10 = t303;

    // 0x142b8ea3f: add r10, rcx
    r10 = v8192;

    // 0x142b8ea50: mov r14, qword ptr [rbp - 0x168]
    r14 = v3203;

    // 0x142b8ea57: mov r9, r14
    r9 = v8234;

    // 0x142b8ea5a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3326;

    // 0x142b8ea61: sub r9, rbx
    r9 = v8236;

    // 0x142b8ea6a: or rcx, qword ptr [rbp - 0x18]
    rcx = v8250;

    // 0x142b8ea6e: imul rcx, r9
    rcx = v8240;

    // 0x142b8ea80: add rbx, rcx
    rbx = v8264;

    // 0x142b8ea83: sub r10, rcx
    r10 = t304;

    // 0x142b8ea86: sub r9, rcx
    r9 = t305;

    // 0x142b8ea89: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7503;

    // 0x142b8ea94: add rbx, r10
    rbx = v8274;

    // 0x142b8ea97: sub r9, r10
    r9 = v8290;

    // 0x142b8ea9a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7512;

    // 0x142b8eaa2: add r9, rbx
    r9 = v8304;

    // 0x142b8eaac: mov r10, qword ptr [rbp - 0x170]
    r10 = v3229;

    // 0x142b8eab3: mov rcx, r14
    rcx = v8234;

    // 0x142b8eab6: sub rcx, r10
    rcx = t306;

    // 0x142b8eab9: imul rcx, r11
    rcx = t307;

    // 0x142b8eabd: mov r9, qword ptr [rbp - 0x178]
    r9 = v3216;

    // 0x142b8eac4: sub r9, r10
    r9 = t308;

    // 0x142b8eac7: sub r9, rcx
    r9 = t309;

    // 0x142b8eaca: mov r11, qword ptr [rbp - 0x30]
    r11 = v6967;

    // 0x142b8ead2: add r9, rcx
    r9 = v8357;

    // 0x142b8eadf: imul rcx, r10
    rcx = t310;

    // 0x142b8eae3: lea rdx, [r9 + r10]
    rdx = t311;

    // 0x142b8eae7: sub rcx, r9
    rcx = t312;

    // 0x142b8eaea: neg r9
    r9 = t313;

    // 0x142b8eaf2: add rdx, r9
    rdx = v8399;

    // 0x142b8eaf5: sub rcx, r9
    rcx = v8401;

    // 0x142b8eaf8: mov r10, rsi
    r10 = v8320;

    // 0x142b8eaff: add rcx, rdx
    rcx = v8421;

    // 0x142b8eb09: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6652;

    // 0x142b8eb0d: sub r8, rdx
    r8 = t314;

    // 0x142b8eb1a: add rcx, r8
    rcx = t315;

    // 0x142b8eb21: mov r9, rdi
    r9 = v8298;

    // 0x142b8eb24: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2980;

    // 0x142b8eb2b: add rdx, rsi
    rdx = t316;

    // 0x142b8eb2e: add rdx, rcx
    rdx = v8490;

    // 0x142b8eb3b: sub rcx, rdx
    rcx = t317;

    // 0x142b8eb3e: mov rdi, rdx
    rdi = v8498;

    // 0x142b8eb4b: add rdx, rdi
    rdx = t318;

    // 0x142b8eb52: add rdx, rcx
    rdx = v8520;

    // 0x142b8eb9f: imul rcx, qword ptr [rbp - 0x38]
    rcx = t319;

    // 0x142b8eba4: sub rax, r13
    rax = t320;

    // 0x142b8eba7: mov rdx, rax
    rdx = v8612;

    // 0x142b8ebaa: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8620;

    // 0x142b8ebaf: sub rax, rdx
    rax = t321;

    // 0x142b8ebbc: add rsi, rax
    rsi = t322;

    // 0x142b8ebc3: sub rax, rsi
    rax = v8626;

    // 0x142b8ebd0: add rdi, rax
    rdi = t323;

    // 0x142b8ebd8: sub rax, rdi
    rax = v8648;

    // 0x142b8ebe5: add r8, rax
    r8 = t324;

    // 0x142b8ebec: sub rax, r8
    rax = v8670;

    // 0x142b8ebf9: add r9, rax
    r9 = t325;

    // 0x142b8ec00: add rcx, qword ptr [rbp - 0xb0]
    rcx = t326;

    // 0x142b8ec07: add rcx, r13
    rcx = t327;

    // 0x142b8ec0a: add rcx, rdx
    rcx = t328;

    // 0x142b8ec0d: add rcx, rsi
    rcx = v8730;

    // 0x142b8ec10: add rcx, rdi
    rcx = v8738;

    // 0x142b8ec13: add rcx, r8
    rcx = v8746;

    // 0x142b8ec16: add rcx, r9
    rcx = v8754;

    // 0x142b8ec23: add rax, rcx
    rax = t329;

    // 0x142b8ec26: add rax, qword ptr [rbp - 0x10]
    rax = t330;

    // 0x142b8ec2a: mov r12, r15
    r12 = v8028;

    // 0x142b8ec34: pop rbp
    rbp = v2057;

    // 0x1404033ec: mov rsp, r12
    rsp = v8788;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7876;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7958;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7975;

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
    r9 = v8138;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8173;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8204;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8326;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8443;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140052e68: mov eax, ecx
    rax = t331;

    // 0x140052e6a: mov rsi, qword ptr [rsp + 0x88]
    rsi = v6518;

    // 0x140052e7c: mov rbx, rsi
    rbx = v8941;

    // 0x140052e7f: imul rbx, rdi
    rbx = t332;

    // 0x140052e83: mov r11, rbx
    r11 = v8947;

    // 0x140052e86: shr r11, 0x20
    r11 = t333;

    // 0x140052e8a: mov rcx, rbx
    rcx = v8947;

    // 0x140052e8d: shr rcx, 0x3c
    rcx = t334;

    // 0x140052e91: shr r11, cl
    r11 = t335;

    // 0x140052e94: mov r10d, dword ptr [rsp + 0x80]
    r10 = 0x0;

    // 0x140052e9c: xor r11, rbx
    r11 = t336;

    // 0x140052e9f: imul r11, rdi
    r11 = t337;

    // 0x140052ea3: xor r11, rsi
    r11 = t338;

    // 0x140052eb0: imul rdi, r11
    rdi = t339;

    // 0x140052ebe: xor rcx, rsi
    rcx = t340;

    // 0x140052ec1: xor rcx, rdi
    rcx = t341;

    // 0x140052ec7: and esi, 0x3ffffff
    rsi = 0x1;

    // 0x140052ecd: shr r9, 0x1a
    r9 = 0x0;

    // 0x140052edb: imul rdi, r11
    rdi = t342;

    // 0x140052ee6: sub r11, rdi
    r11 = t343;

    // 0x140052f00: mov r8d, r10d
    r8 = 0x0;

    // 0x140052f03: call r11
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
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
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140462976: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141224856: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141224867: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b8d970: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b8d998: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfae4302b84e8fecf;

    // 0x142b8d99b: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142b8d9ab: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfae4302b84e8fed0;

    // 0x142b8d9ae: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x9a;
    *(uint8_t*)0x7fff001fee0e = 0xf6;
    *(uint8_t*)0x7fff001fee0d = 0x95;
    *(uint8_t*)0x7fff001fee0c = 0xae;
    *(uint8_t*)0x7fff001fee0b = 0x4c;
    *(uint8_t*)0x7fff001fee0a = 0x5b;
    *(uint8_t*)0x7fff001fee09 = 0x35;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x142b8d9ca: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t428;
    *(uint8_t*)0x7fff001fecd6 = t429;
    *(uint8_t*)0x7fff001fecd5 = t430;
    *(uint8_t*)0x7fff001fecd4 = t431;
    *(uint8_t*)0x7fff001fecd3 = t432;
    *(uint8_t*)0x7fff001fecd2 = t433;
    *(uint8_t*)0x7fff001fecd1 = t434;
    *(uint64_t*)0x7fff001fecd0 = v2794;

    // 0x142b8d9d6: lea ecx, [r12 + rsi]
    *(bytes<0>*)<sym> = t435;

    // 0x142b8d9df: and ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x142b8d9ea: cmp ecx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x142b8d9ef: add r8d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x142b8d9f2: add edi, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x142b8da06: not edi
    *(bytes<0>*)<sym> = t440;

    // 0x142b8da0a: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t441;

    // 0x142b8da15: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t442;

    // 0x142b8da1f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xe2;
    *(uint8_t*)0x7fff001fed8e = 0x7b;
    *(uint8_t*)0x7fff001fed8d = 0x53;
    *(uint8_t*)0x7fff001fed8c = 0x37;
    *(uint8_t*)0x7fff001fed8b = 0xb;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x7e;
    *(uint64_t*)0x7fff001fed88 = v2980;

    // 0x142b8da2a: and edi, edx
    *(bytes<0>*)<sym> = t443;

    // 0x142b8da30: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t444;
    *(uint8_t*)0x7fff001fecf6 = t445;
    *(uint8_t*)0x7fff001fecf5 = t446;
    *(uint8_t*)0x7fff001fecf4 = t447;
    *(uint8_t*)0x7fff001fecf3 = t448;
    *(uint8_t*)0x7fff001fecf2 = t449;
    *(uint8_t*)0x7fff001fecf1 = t450;
    *(uint64_t*)0x7fff001fecf0 = v3003;

    // 0x142b8da37: or edi, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x142b8da3d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t452;
    *(uint8_t*)0x7fff001fece6 = t453;
    *(uint8_t*)0x7fff001fece5 = t454;
    *(uint8_t*)0x7fff001fece4 = t455;
    *(uint8_t*)0x7fff001fece3 = t456;
    *(uint8_t*)0x7fff001fece2 = t457;
    *(uint8_t*)0x7fff001fece1 = t458;
    *(uint64_t*)0x7fff001fece0 = v3024;

    // 0x142b8da44: lea edx, [rsi + rdi]
    *(bytes<0>*)<sym> = t459;

    // 0x142b8da47: dec edx
    *(bytes<0>*)<sym> = t460;

    // 0x142b8da67: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x142b8da72: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3093;

    // 0x142b8da80: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x142b8da88: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v3123;

    // 0x142b8da93: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x142b8da9e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3149;

    // 0x142b8daa9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3162;

    // 0x142b8dab7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v3175;

    // 0x142b8dacc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t482;
    *(uint8_t*)0x7fff001fed16 = t483;
    *(uint8_t*)0x7fff001fed15 = t484;
    *(uint8_t*)0x7fff001fed14 = t485;
    *(uint8_t*)0x7fff001fed13 = t486;
    *(uint8_t*)0x7fff001fed12 = t487;
    *(uint8_t*)0x7fff001fed11 = t488;
    *(uint64_t*)0x7fff001fed10 = v3190;

    // 0x142b8dada: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t489;
    *(uint8_t*)0x7fff001fecce = t490;
    *(uint8_t*)0x7fff001feccd = t491;
    *(uint8_t*)0x7fff001feccc = t492;
    *(uint8_t*)0x7fff001feccb = t493;
    *(uint8_t*)0x7fff001fecca = t494;
    *(uint8_t*)0x7fff001fecc9 = t495;
    *(uint64_t*)0x7fff001fecc8 = v3203;

    // 0x142b8dae8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t496;
    *(uint8_t*)0x7fff001fecbe = t497;
    *(uint8_t*)0x7fff001fecbd = t498;
    *(uint8_t*)0x7fff001fecbc = t499;
    *(uint8_t*)0x7fff001fecbb = t500;
    *(uint8_t*)0x7fff001fecba = t501;
    *(uint8_t*)0x7fff001fecb9 = t502;
    *(uint64_t*)0x7fff001fecb8 = v3216;

    // 0x142b8daf6: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t503;
    *(uint8_t*)0x7fff001fecc6 = t504;
    *(uint8_t*)0x7fff001fecc5 = t505;
    *(uint8_t*)0x7fff001fecc4 = t506;
    *(uint8_t*)0x7fff001fecc3 = t507;
    *(uint8_t*)0x7fff001fecc2 = t508;
    *(uint8_t*)0x7fff001fecc1 = t509;
    *(uint64_t*)0x7fff001fecc0 = v3229;

    // 0x142b8db94: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3326;

    // 0x142b8dbae: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x82;

    // 0x142b8dbc3: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0xdb;
    *(uint8_t*)0x7fff001fecfe = 0x7e;
    *(uint8_t*)0x7fff001fecfd = 0xc4;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0x85;
    *(uint8_t*)0x7fff001fecfa = 0x46;
    *(uint8_t*)0x7fff001fecf9 = 0xf6;
    *(uint64_t*)0x7fff001fecf8 = v3386;

    // 0x142b8dc34: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc80045a0fac4519b;

    // 0x142b8dc41: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3612;

    // 0x142b8dc6c: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x142b8dc84: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8dd21: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3768;

    // 0x142b8dd3f: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x20;

    // 0x142b8dd62: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3900;

    // 0x142b8dd82: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4036;

    // 0x142b8ddcc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4120;

    // 0x142b8dde0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4142;

    // 0x142b8ddf8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4171;

    // 0x142b8de98: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4210;

    // 0x142b8dec4: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x8b;
    *(uint8_t*)0x7fff001fed26 = 0xf3;
    *(uint8_t*)0x7fff001fed25 = 0x3d;
    *(uint8_t*)0x7fff001fed24 = 0x76;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0x8a;
    *(uint8_t*)0x7fff001fed21 = 0x87;
    *(uint64_t*)0x7fff001fed20 = v4331;

    // 0x142b8df1f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c8b07eb58fdde07;

    // 0x142b8df30: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4529;

    // 0x142b8df58: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4587;

    // 0x142b8df79: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4629;

    // 0x142b8df9f: mov r9d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x142b8dfb0: and r9d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x142b8dfc8: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4623;

    // 0x142b8dfd5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8dfdd: cmp eax, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x142b8dfe4: add edi, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x142b8dff7: and r15d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x142b8e00a: cmp esi, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x142b8e013: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t514;

    // 0x142b8e01d: and r15d, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x142b8e020: or r15d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x142b8e027: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8e037: add r15d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x142b8e079: mov ecx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x142b8e0a9: mov ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x142b8e0e9: mov ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x142b8e0f8: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t522;
    *(uint8_t*)0x7fff001fedc6 = t523;
    *(uint8_t*)0x7fff001fedc5 = t524;
    *(uint8_t*)0x7fff001fedc4 = t525;
    *(uint8_t*)0x7fff001fedc3 = t526;
    *(uint8_t*)0x7fff001fedc2 = t527;
    *(uint8_t*)0x7fff001fedc1 = t528;
    *(uint64_t*)0x7fff001fedc0 = v5117;

    // 0x142b8e12d: mov ecx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x142b8e14a: cmp r15, rax
    *(bytes<0>*)<sym> = t530;

    // 0x142b8e150: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5307;

    // 0x142b8e15a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5320;

    // 0x142b8e16b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5354;

    // 0x142b8e175: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t531;

    // 0x142b8e191: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5398;

    // 0x142b8e19e: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t532;
    *(uint8_t*)0x7fff001fedd6 = t533;
    *(uint8_t*)0x7fff001fedd5 = t534;
    *(uint8_t*)0x7fff001fedd4 = t535;
    *(uint8_t*)0x7fff001fedd3 = t536;
    *(uint8_t*)0x7fff001fedd2 = t537;
    *(uint8_t*)0x7fff001fedd1 = t538;
    *(uint64_t*)0x7fff001fedd0 = v5427;

    // 0x142b8e1a6: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5446;

    // 0x142b8e1b1: mov ecx, edi
    *(bytes<0>*)<sym> = t539;

    // 0x142b8e1b3: and ecx, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x142b8e1ba: mov esi, edi
    *(bytes<0>*)<sym> = t539;

    // 0x142b8e1bc: and esi, eax
    *(bytes<0>*)<sym> = t541;

    // 0x142b8e1be: add esi, esi
    *(bytes<0>*)<sym> = t542;

    // 0x142b8e1c0: add eax, edi
    *(bytes<0>*)<sym> = t543;

    // 0x142b8e1c2: and eax, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x142b8e1c4: neg esi
    *(bytes<0>*)<sym> = t545;

    // 0x142b8e1c6: lea r12d, [rdi + rsi]
    *(bytes<0>*)<sym> = t546;

    // 0x142b8e1ca: add r12d, 0xcfbc14
    *(bytes<0>*)<sym> = t547;

    // 0x142b8e1d1: and r12d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x142b8e1db: mov r11d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x142b8e1de: and r11d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x142b8e1e8: and r14d, 0x1e78f16
    *(bytes<0>*)<sym> = t551;

    // 0x142b8e1f2: cmp r12d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x142b8e1f9: cmp eax, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x142b8e1fb: adc esi, 0x1f3c78b
    *(bytes<0>*)<sym> = t554;

    // 0x142b8e204: sub r8d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x142b8e207: sub r8d, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x142b8e214: and eax, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x142b8e216: and esi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x142b8e223: and edi, 0xad1
    *(bytes<0>*)<sym> = t559;

    // 0x142b8e22b: cmp eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x142b8e230: or r14d, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x142b8e233: neg r14d
    *(bytes<0>*)<sym> = t562;

    // 0x142b8e238: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t563;

    // 0x142b8e242: and eax, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x142b8e245: or eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x142b8e247: add eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x142b8e249: cmp esi, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x142b8e251: sub r12d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x142b8e261: add r12d, 0x568
    *(bytes<0>*)<sym> = t569;

    // 0x142b8e26f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v5814;

    // 0x142b8e2f7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v5959;

    // 0x142b8e301: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v5978;

    // 0x142b8e318: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v6007;

    // 0x142b8e388: mov ecx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x142b8e394: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x5;
    *(uint8_t*)0x7fff001fed69 = 0x2e;
    *(uint64_t*)0x7fff001fed68 = v6135;

    // 0x142b8e3c6: mov ecx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x142b8e409: mov ecx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x142b8e425: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t601;
    *(uint8_t*)0x7fff001fed56 = t602;
    *(uint8_t*)0x7fff001fed55 = t603;
    *(uint8_t*)0x7fff001fed54 = t604;
    *(uint8_t*)0x7fff001fed53 = t605;
    *(uint8_t*)0x7fff001fed52 = t606;
    *(uint8_t*)0x7fff001fed51 = t607;
    *(uint64_t*)0x7fff001fed50 = v6305;

    // 0x142b8e450: mov ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x142b8e46c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t609;
    *(uint8_t*)0x7fff001fed4e = t610;
    *(uint8_t*)0x7fff001fed4d = t611;
    *(uint8_t*)0x7fff001fed4c = t612;
    *(uint8_t*)0x7fff001fed4b = t613;
    *(uint8_t*)0x7fff001fed4a = t614;
    *(uint8_t*)0x7fff001fed49 = t615;
    *(uint64_t*)0x7fff001fed48 = v6388;

    // 0x142b8e477: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6406;

    // 0x142b8e494: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6440;

    // 0x142b8e4c9: mov ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x142b8e4dd: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001ff02f = t617;
    *(uint8_t*)0x7fff001ff02e = t618;
    *(uint8_t*)0x7fff001ff02d = t619;
    *(uint8_t*)0x7fff001ff02c = t620;
    *(uint8_t*)0x7fff001ff02b = t621;
    *(uint8_t*)0x7fff001ff02a = t622;
    *(uint8_t*)0x7fff001ff029 = t623;
    *(uint64_t*)0x7fff001ff028 = v6518;

    // 0x142b8e4f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t624;
    *(uint8_t*)0x7fff001fedd6 = t625;
    *(uint8_t*)0x7fff001fedd5 = t626;
    *(uint8_t*)0x7fff001fedd4 = t627;
    *(uint8_t*)0x7fff001fedd3 = t628;
    *(uint8_t*)0x7fff001fedd2 = t629;
    *(uint8_t*)0x7fff001fedd1 = t630;
    *(uint64_t*)0x7fff001fedd0 = v6555;

    // 0x142b8e504: and eax, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x142b8e50a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t632;
    *(uint8_t*)0x7fff001fedfe = t633;
    *(uint8_t*)0x7fff001fedfd = t634;
    *(uint8_t*)0x7fff001fedfc = t635;
    *(uint8_t*)0x7fff001fedfb = t636;
    *(uint8_t*)0x7fff001fedfa = t637;
    *(uint8_t*)0x7fff001fedf9 = t638;
    *(uint64_t*)0x7fff001fedf8 = v6578;

    // 0x142b8e52f: mov ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x142b8e53f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v6652;

    // 0x142b8e561: and edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t647;

    // 0x142b8e564: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t648;
    *(uint8_t*)0x7fff001fedae = t649;
    *(uint8_t*)0x7fff001fedad = t650;
    *(uint8_t*)0x7fff001fedac = t651;
    *(uint8_t*)0x7fff001fedab = t652;
    *(uint8_t*)0x7fff001fedaa = t653;
    *(uint8_t*)0x7fff001feda9 = t654;
    *(uint64_t*)0x7fff001feda8 = v6697;

    // 0x142b8e5a7: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t655;
    *(uint8_t*)0x7fff001fedc6 = t656;
    *(uint8_t*)0x7fff001fedc5 = t657;
    *(uint8_t*)0x7fff001fedc4 = t658;
    *(uint8_t*)0x7fff001fedc3 = t659;
    *(uint8_t*)0x7fff001fedc2 = t660;
    *(uint8_t*)0x7fff001fedc1 = t661;
    *(uint64_t*)0x7fff001fedc0 = v6777;

    // 0x142b8e5b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t662;
    *(uint8_t*)0x7fff001fedce = t663;
    *(uint8_t*)0x7fff001fedcd = t664;
    *(uint8_t*)0x7fff001fedcc = t665;
    *(uint8_t*)0x7fff001fedcb = t666;
    *(uint8_t*)0x7fff001fedca = t667;
    *(uint8_t*)0x7fff001fedc9 = t668;
    *(uint64_t*)0x7fff001fedc8 = v6792;

    // 0x142b8e5f1: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e5f6: mov ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x142b8e630: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e635: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x142b8e64c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6967;

    // 0x142b8e664: cmp r14, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x142b8e689: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e68e: mov ecx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x142b8e69e: mov dword ptr [rcx + rax], r11d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x142b8e6bc: cmp r13, rax
    *(bytes<0>*)<sym> = t674;

    // 0x142b8e6e1: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e6e6: mov ecx, edx
    *(bytes<0>*)<sym> = t675;

    // 0x142b8e6fd: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x2e;
    *(uint64_t*)0x7fff001ff008 = v7166;

    // 0x142b8e715: cmp r13, rax
    *(bytes<0>*)<sym> = t676;

    // 0x142b8e720: and eax, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x142b8e744: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e749: mov ecx, edx
    *(bytes<0>*)<sym> = t678;

    // 0x142b8e78a: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e7b6: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7226;

    // 0x142b8e7fb: mov ecx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x142b8e833: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7503;

    // 0x142b8e87e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7512;

    // 0x142b8e885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee26 = t680;
    *(uint8_t*)0x7fff001fee25 = t681;
    *(uint8_t*)0x7fff001fee24 = t682;
    *(uint8_t*)0x7fff001fee23 = t683;
    *(uint8_t*)0x7fff001fee22 = t684;
    *(uint8_t*)0x7fff001fee21 = t685;
    *(uint64_t*)0x7fff001fee20 = v7681;

    // 0x142b8e8d7: movzx eax, al
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x142b8e8da: and r11d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x142b8e8dd: or r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t689;

    // 0x142b8e918: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7839;

    // 0x142b8e9ac: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v8030;

    // 0x142b8e9af: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v7876;

    // 0x142b8e9b3: mov qword ptr [r15 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t704;
    *(uint8_t*)0x7fff001fee76 = t705;
    *(uint8_t*)0x7fff001fee75 = t706;
    *(uint8_t*)0x7fff001fee74 = t707;
    *(uint8_t*)0x7fff001fee73 = t708;
    *(uint8_t*)0x7fff001fee72 = t709;
    *(uint8_t*)0x7fff001fee71 = t710;
    *(uint64_t*)0x7fff001fee70 = v7958;

    // 0x142b8e9b7: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7975;

    // 0x142b8e9e8: or ecx, edx
    *(bytes<0>*)<sym> = t711;

    // 0x142b8ea03: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8138;

    // 0x142b8ea1f: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t712;
    *(uint8_t*)0x7fff001fef36 = t713;
    *(uint8_t*)0x7fff001fef35 = t714;
    *(uint8_t*)0x7fff001fef34 = t715;
    *(uint8_t*)0x7fff001fef33 = t716;
    *(uint8_t*)0x7fff001fef32 = t717;
    *(uint8_t*)0x7fff001fef31 = t718;
    *(uint64_t*)0x7fff001fef30 = v8173;

    // 0x142b8ea42: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v8204;

    // 0x142b8eaa5: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t726;
    *(uint8_t*)0x7fff001fef96 = t727;
    *(uint8_t*)0x7fff001fef95 = t728;
    *(uint8_t*)0x7fff001fef94 = t729;
    *(uint8_t*)0x7fff001fef93 = t730;
    *(uint8_t*)0x7fff001fef92 = t731;
    *(uint8_t*)0x7fff001fef91 = t732;
    *(uint64_t*)0x7fff001fef90 = v8326;

    // 0x142b8eb02: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t733;
    *(uint8_t*)0x7fff001fefb6 = t734;
    *(uint8_t*)0x7fff001fefb5 = t735;
    *(uint8_t*)0x7fff001fefb4 = t736;
    *(uint8_t*)0x7fff001fefb3 = t737;
    *(uint8_t*)0x7fff001fefb2 = t738;
    *(uint8_t*)0x7fff001fefb1 = t739;
    *(uint64_t*)0x7fff001fefb0 = v8443;

    // 0x142b8eb55: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v8532;

    // 0x142b8eb66: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8551;

    // 0x142b8eb77: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8564;

    // 0x142b8eb8e: mov qword ptr [r15 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8587;

    // 0x1404033ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1404033f4;

    // 0x1404033fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x140403400;

    // 0x140052e61: push rsi
    *(uint8_t*)0x7fff001feff7 = t747;
    *(uint8_t*)0x7fff001feff6 = t748;
    *(uint8_t*)0x7fff001feff5 = t749;
    *(uint8_t*)0x7fff001feff4 = t750;
    *(uint8_t*)0x7fff001feff3 = t751;
    *(uint8_t*)0x7fff001feff2 = t752;
    *(uint8_t*)0x7fff001feff1 = t753;
    *(uint64_t*)0x7fff001feff0 = v8836;

    // 0x140052e62: push rdi
    *(uint8_t*)0x7fff001fefef = t754;
    *(uint8_t*)0x7fff001fefee = t755;
    *(uint8_t*)0x7fff001fefed = t756;
    *(uint8_t*)0x7fff001fefec = t757;
    *(uint8_t*)0x7fff001fefeb = t758;
    *(uint8_t*)0x7fff001fefea = t759;
    *(uint8_t*)0x7fff001fefe9 = t760;
    *(uint64_t*)0x7fff001fefe8 = v8868;

    // 0x140052e63: push rbx
    *(uint8_t*)0x7fff001fefe7 = t761;
    *(uint8_t*)0x7fff001fefe6 = t762;
    *(uint8_t*)0x7fff001fefe5 = t763;
    *(uint8_t*)0x7fff001fefe4 = t764;
    *(uint8_t*)0x7fff001fefe3 = t765;
    *(uint8_t*)0x7fff001fefe2 = t766;
    *(uint8_t*)0x7fff001fefe1 = t767;
    *(uint64_t*)0x7fff001fefe0 = v8866;

    // 0x140052e68: mov eax, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x140052ee9: mov dword ptr [rsp + 0x38], eax
    *(uint8_t*)0x7fff001fefdb = t769;
    *(uint8_t*)0x7fff001fefda = t770;
    *(uint8_t*)0x7fff001fefd9 = t771;
    *(uint32_t*)0x7fff001fefd8 = v8938;

    // 0x140052eed: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fefcf = t772;
    *(uint8_t*)0x7fff001fefce = t773;
    *(uint8_t*)0x7fff001fefcd = t774;
    *(uint8_t*)0x7fff001fefcc = t775;
    *(uint8_t*)0x7fff001fefcb = t776;
    *(uint8_t*)0x7fff001fefca = t777;
    *(uint8_t*)0x7fff001fefc9 = t778;
    *(uint64_t*)0x7fff001fefc8 = v8822;

    // 0x140052ef2: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9020;

    // 0x140052ef7: mov qword ptr [rsp + 0x20], 0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = 0x0;

    // 0x140052f03: call r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x5;
    *(uint8_t*)0x7fff001fef99 = 0x2f;
    *(uint64_t*)0x7fff001fef98 = 0x140052f06;

    // 0x3e76bb5d8940e8fe: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t779;
    *(uint8_t*)0x2000000 = t779;

    // 0x3e76bb5d8940e900: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t780;
    *(uint8_t*)0x2000000 = t780;

    // 0x3e76bb5d8940e902: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t781;
    *(uint8_t*)0x2000000 = t781;

    // 0x3e76bb5d8940e904: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t782;
    *(uint8_t*)0x2000000 = t782;

    // 0x3e76bb5d8940e906: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t783;
    *(uint8_t*)0x2000000 = t783;

    // 0x3e76bb5d8940e908: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t784;
    *(uint8_t*)0x2000000 = t784;

    // 0x3e76bb5d8940e90a: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t785;
    *(uint8_t*)0x2000000 = t785;

    // 0x3e76bb5d8940e90c: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t786;
    *(uint8_t*)0x2000000 = t786;

    // 0x3e76bb5d8940e90e: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t787;
    *(uint8_t*)0x2000000 = t787;

    // 0x3e76bb5d8940e910: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t788;
    *(uint8_t*)0x2000000 = t788;

    // 0x3e76bb5d8940e912: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t789;
    *(uint8_t*)0x2000000 = t789;

    // 0x3e76bb5d8940e914: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t790;
    *(uint8_t*)0x2000000 = t790;

    // 0x3e76bb5d8940e916: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t791;
    *(uint8_t*)0x2000000 = t791;

    // 0x3e76bb5d8940e918: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t792;
    *(uint8_t*)0x2000000 = t792;

    // 0x3e76bb5d8940e91a: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t793;
    *(uint8_t*)0x2000000 = t793;

    // 0x3e76bb5d8940e91c: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t794;
    *(uint8_t*)0x2000000 = t794;

    // 0x3e76bb5d8940e91e: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t795;
    *(uint8_t*)0x2000000 = t795;

    // 0x3e76bb5d8940e920: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t796;
    *(uint8_t*)0x2000000 = t796;

    // 0x3e76bb5d8940e922: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t797;
    *(uint8_t*)0x2000000 = t797;

    // 0x3e76bb5d8940e924: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t798;
    *(uint8_t*)0x2000000 = t798;

    // 0x3e76bb5d8940e926: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t799;
    *(uint8_t*)0x2000000 = t799;

    // 0x3e76bb5d8940e928: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t800;
    *(uint8_t*)0x2000000 = t800;

    // 0x3e76bb5d8940e92a: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t801;
    *(uint8_t*)0x2000000 = t801;

    // 0x3e76bb5d8940e92c: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t802;
    *(uint8_t*)0x2000000 = t802;

    // 0x3e76bb5d8940e92e: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t803;
    *(uint8_t*)0x2000000 = t803;

    // 0x3e76bb5d8940e930: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t804;
    *(uint8_t*)0x2000000 = t804;

    // 0x3e76bb5d8940e932: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t805;
    *(uint8_t*)0x2000000 = t805;

    // 0x3e76bb5d8940e934: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t806;
    *(uint8_t*)0x2000000 = t806;

    // 0x3e76bb5d8940e936: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t807;
    *(uint8_t*)0x2000000 = t807;

    // 0x3e76bb5d8940e938: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t808;
    *(uint8_t*)0x2000000 = t808;

    // 0x3e76bb5d8940e93a: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t809;
    *(uint8_t*)0x2000000 = t809;

    // 0x3e76bb5d8940e93c: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t810;
    *(uint8_t*)0x2000000 = t810;

    // 0x3e76bb5d8940e93e: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t811;
    *(uint8_t*)0x2000000 = t811;

    // 0x3e76bb5d8940e940: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t812;
    *(uint8_t*)0x2000000 = t812;

    // 0x3e76bb5d8940e942: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t813;
    *(uint8_t*)0x2000000 = t813;

    // 0x3e76bb5d8940e944: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t814;
    *(uint8_t*)0x2000000 = t814;

    // 0x3e76bb5d8940e946: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t815;
    *(uint8_t*)0x2000000 = t815;

    // 0x3e76bb5d8940e948: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t816;
    *(uint8_t*)0x2000000 = t816;

    // 0x3e76bb5d8940e94a: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t817;
    *(uint8_t*)0x2000000 = t817;

    // 0x3e76bb5d8940e94c: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t818;
    *(uint8_t*)0x2000000 = t818;

    // 0x3e76bb5d8940e94e: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t819;
    *(uint8_t*)0x2000000 = t819;

    // 0x3e76bb5d8940e950: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t820;
    *(uint8_t*)0x2000000 = t820;

    // 0x3e76bb5d8940e952: add byte ptr [rax], al
    *(uint8_t*)0x2000000 = t821;
    *(uint8_t*)0x2000000 = t821;
```
