# Devirtualized pseudocode — chain driver_1404494aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404494aa` |
| seed | `0x28653f956705a4fb` |
| insns_emulated | `3870` |
| expected_insns | `1205` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3b2bad18e888b2b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1137 |
| raw mem_writes | 6403 |
| stmts after lifting | 2418 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 697 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x3b2bad18e8889e5f
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3b2bad18e888b2b7
```

## CSE common sub-expressions

```
    t1 = (v4670 ^ v4668)
    t2 = (v4674 * v4668)
    t3 = (v4685 >> 0x3c)
    t4 = (v4694 >> 0x20)
    t5 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
    t6 = (v4703 ^ v4681)
    t7 = (v4721 ^ v4719)
    t8 = (v4723 * v4719)
    t9 = (v4734 >> 0x3c)
   t10 = (v4743 >> 0x20)
   t11 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t12 = (v4717 * v4668)
   t13 = (v4752 ^ v4730)
   t14 = (v4763 * v4719)
   t15 = (v4776 ^ v4774)
   t16 = (v4778 * v4774)
   t17 = (v4789 >> 0x3c)
   t18 = (v4798 >> 0x20)
   t19 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t20 = (v4807 ^ v4785)
   t21 = (v4814 * v4774)
   t22 = (v4821 ^ v4770)
   t23 = (v4832 ^ v4825)
   t24 = (v4843 ^ v4841)
   t25 = (v4858 * v4841)
   t26 = (v4869 >> 0x3c)
   t27 = (v4878 >> 0x20)
   t28 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t29 = (v4887 ^ v4865)
   t30 = (v4894 * v4841)
   t31 = (v4901 ^ v4770)
   t32 = (v4912 ^ v4905)
   t33 = (v4921 ^ v4770)
   t34 = (v4941 + v4923)
   t35 = (v4914 | v4834)
   t36 = concat(0x0, ((v4963 == 1) ? 0x1 : 0x0))
   t37 = (v4969 ^ v4967)
   t38 = (v4971 * v4967)
   t39 = (v4982 >> 0x3c)
   t40 = (v4991 >> 0x20)
   t41 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t42 = (v5000 ^ v4978)
   t43 = (v5007 * v4967)
   t44 = (v5014 ^ v4770)
   t45 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5039)
   t47 = (v4943 * v5047)
   t48 = (v5135 - v5131)
   t49 = (v5145 + v5137)
   t50 = (v5159 ^ v5157)
   t51 = (v5163 * v5157)
   t52 = (v5174 >> 0x3c)
   t53 = (v5183 >> 0x20)
   t54 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t55 = (v5192 ^ v5170)
   t56 = (v5211 * v5157)
   t57 = (v5224 ^ v5222)
   t58 = (v5226 * v5222)
   t59 = (v5237 >> 0x3c)
   t60 = (v5246 >> 0x20)
   t61 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t62 = (v5255 ^ v5233)
   t63 = (v5262 * v5222)
   t64 = (v5218 ^ v5269)
   t65 = (v5282 ^ v5280)
   t66 = (v5286 * v5280)
   t67 = (v5297 >> 0x3c)
   t68 = (v5306 >> 0x20)
   t69 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t70 = (v5322 ^ v5273)
   t71 = (v5315 ^ v5293)
   t72 = (v5331 * v5280)
   t73 = (v5338 ^ v5269)
   t74 = (v5349 ^ v5342)
   t75 = (v5351 | v5324)
   t76 = (v5367 ^ v5365)
   t77 = (v5382 * v5365)
   t78 = (v5393 >> 0x3c)
   t79 = (v5402 >> 0x20)
   t80 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
   t81 = (v5411 ^ v5389)
   t82 = (v5418 * v5365)
   t83 = (v5425 ^ v5269)
   t84 = (v5436 ^ v5429)
   t85 = (v5465 - v5203)
   t86 = (v5438 | v5358)
   t87 = concat(0x0, ((v5491 == 1) ? 0x1 : 0x0))
   t88 = (v5499 ^ v5497)
   t89 = (v5501 * v5497)
   t90 = (v5512 >> 0x3c)
   t91 = (v5521 >> 0x20)
   t92 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t93 = zext<?>(v5537)
   t94 = (v5530 ^ v5508)
   t95 = (v5558 * v5497)
   t96 = (v5565 ^ v5269)
   t97 = (v5587 - v5203)
   t98 = (v5589 - v5475)
   t99 = (v5645 + v5597)
  t100 = (v5647 * v5545)
  t101 = (v5475 + v5655)
  t102 = (v5659 + v5203)
  t103 = (v5680 - v5672)
  t104 = (v5747 - v5203)
  t105 = (v5749 - v5475)
  t106 = (v5757 - v5655)
  t107 = (v5785 ^ v5783)
  t108 = (v5787 * v5783)
  t109 = (v5798 >> 0x3c)
  t110 = (v5807 >> 0x20)
  t111 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t112 = (v5823 + v5773)
  t113 = (v5816 ^ v5794)
  t114 = (v5833 * v5783)
  t115 = (v5846 ^ v5844)
  t116 = (v5848 * v5844)
  t117 = (v5859 >> 0x3c)
  t118 = (v5868 >> 0x20)
  t119 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
  t120 = (v5877 ^ v5855)
  t121 = (v5884 * v5844)
  t122 = (v5840 ^ v5891)
  t123 = concat(0x0, ((v5941 == 1) ? 0x1 : 0x0))
  t124 = (v5947 ^ v5945)
  t125 = (v5949 * v5945)
  t126 = (v5960 >> 0x3c)
  t127 = (v5969 >> 0x20)
  t128 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t129 = (v5978 ^ v5956)
  t130 = (v5992 * v5945)
  t131 = (v5999 ^ v5891)
  t132 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t133 = (v6031 ^ v6029)
  t134 = (v6046 * v6029)
  t135 = (v6057 >> 0x3c)
  t136 = (v6066 >> 0x20)
  t137 = (v6068 >> (zext<64>(extract<7:0>(v6059)) & 0x3f))
  t138 = (v6075 ^ v6053)
  t139 = (v6082 * v6029)
  t140 = (v6089 ^ v5891)
  t141 = concat(0x0, ((v6108 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6114)
  t143 = (v6133 ^ v6131)
  t144 = (v6135 * v6131)
  t145 = (v6146 >> 0x3c)
  t146 = (v6155 >> 0x20)
  t147 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t148 = (v6164 ^ v6142)
  t149 = (v6171 * v6131)
  t150 = (v6178 ^ v5891)
  t151 = (v6200 - v5203)
  t152 = (v6202 - v5475)
  t153 = (v6210 - v5655)
  t154 = (v6242 + v6234)
  t155 = (v5203 + v6254)
  t156 = (v6267 + v5659)
  t157 = (v6299 + v6291)
  t158 = (v6334 - v6336)
  t159 = (v6352 | v5447)
  t160 = (v6371 - v6363)
  t161 = (v6373 * v6354)
  t162 = (v6338 - v6385)
  t163 = (v6481 - v6381)
  t164 = (v6381 + v6363)
  t165 = zext<?>(v6599)
  t166 = zext<?>(v6604)
  t167 = zext<?>(v6612)
  t168 = zext<?>(v6621)
  t169 = zext<?>(v6626)
  t170 = (v6635 >> 0x15)
  t171 = (v6644 >> 0x15)
  t172 = zext<?>(v6653)
  t173 = zext<?>(v6697)
  t174 = zext<?>(v6700)
  t175 = zext<?>(v6708)
  t176 = zext<?>(v6716)
  t177 = (v6724 >> 0x16)
  t178 = (v6735 >> 0x16)
  t179 = zext<?>(v6744)
  t180 = zext<?>(v6747)
  t181 = concat(0x0, (((~(v6764) & ~(v6768)) == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v6781) & ~(v6785)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6789)
  t184 = zext<?>(v6800)
  t185 = zext<?>(v6809)
  t186 = (v6810 << 0x16)
  t187 = (v6717 | v6820)
  t188 = (v6834 >> 0x2b)
  t189 = (v6843 >> 0x2b)
  t190 = zext<?>(v6852)
  t191 = zext<?>(v6860)
  t192 = zext<?>(v6868)
  t193 = (v6602 >> 0x2c)
  t194 = (v6883 >> 0x2c)
  t195 = concat(0x0, (((~(v6901) & ~(v6905)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6909)
  t197 = concat(0x0, ((v6930 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6934)
  t199 = zext<?>(v6942)
  t200 = concat(0x0, (((~(v6959) & ~(v6963)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6984)
  t202 = zext<?>(v6993)
  t203 = concat(0x0, ((v7014 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7018)
  t205 = zext<?>(v7026)
  t206 = zext<?>(v7034)
  t207 = zext<?>(v7043)
  t208 = zext<?>(v7052)
  t209 = zext<?>(v7061)
  t210 = (v7062 << 0x2c)
  t211 = (v6827 & v7077)
  t212 = (v7079 - v7086)
  t213 = (v7088 + v7070)
  t214 = (v7110 - v6361)
  t215 = (v7273 - v7263)
  t216 = (v7288 + v7280)
  t217 = zext<?>(v7355)
  t218 = zext<?>(v7363)
  t219 = zext<?>(v7387)
  t220 = (v7420 >> 0x16)
  t221 = zext<?>(v7429)
  t222 = zext<?>(v7432)
  t223 = concat(0x0, (((~(v7449) & ~(v7453)) == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7474)
  t226 = zext<?>(v7485)
  t227 = zext<?>(v7494)
  t228 = (v7495 << 0x16)
  t229 = zext<?>(v7521)
  t230 = zext<?>(v7529)
  t231 = (v7353 >> 0x2c)
  t232 = zext<?>(v7553)
  t233 = concat(0x0, (((~(v7570) & ~(v7574)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7595)
  t235 = concat(0x0, ((v7616 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7620)
  t237 = zext<?>(v7628)
  t238 = concat(0x0, (((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7653)
  t240 = zext<?>(v7662)
  t241 = concat(0x0, ((v7683 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7687)
  t243 = zext<?>(v7695)
  t244 = zext<?>(v7703)
  t245 = zext<?>(v7712)
  t246 = zext<?>(v7721)
  t247 = zext<?>(v7730)
  t248 = (v7731 << 0x2c)
  t249 = (v7512 & v7746)
  t250 = (v7748 - v7755)
  t251 = (v7757 + v7739)
  t252 = (v7868 * v7884)
  t253 = (v7860 + v7886)
  t254 = (v7876 - v7886)
  t255 = zext<?>(v7931)
  t256 = zext<?>(v7934)
  t257 = zext<?>(v7942)
  t258 = (v7929 + v7951)
  t259 = (v7953 - v7943)
  t260 = (v7955 & v7965)
  t261 = (v7974 >> 0x23)
  t262 = (v7929 >> 0x22)
  t263 = zext<?>(v7990)
  t264 = zext<?>(v8006)
  t265 = (v7957 & v7965)
  t266 = zext<?>(v8030)
  t267 = zext<?>(v8039)
  t268 = (v8040 << 0x23)
  t269 = (v8048 | v8015)
  t270 = (v8066 * v8062)
  t271 = (v8068 - v8055)
  t272 = (v8113 & 0xffffffffffffff00)
  t273 = (v8122 | v8115)
  t274 = (v8124 * v8062)
  t275 = (v8131 - v8086)
  t276 = (v8133 - v8086)
  t277 = -(v8086)
  t278 = (v8064 - v8086)
  t279 = (v8086 + v8145)
  t280 = (v8149 - v8145)
  t281 = (v8159 - v8145)
  t282 = (v8167 - v8145)
  t283 = (v8177 * v7884)
  t284 = (v8175 + v8201)
  t285 = (v8185 - v8201)
  t286 = (v8193 - v8201)
  t287 = (v8326 + v5569)
  t288 = (v8328 + v8359)
  t289 = (v8367 * v7884)
  t290 = (v8652 - v8659)
  t291 = (v8675 + v8667)
  t292 = (v8677 + v8685)
  t293 = (v8359 + v6182)
  t294 = (v8700 - v8375)
  t295 = (v8730 + v8722)
  t296 = (v8748 + v8740)
  t297 = (v8793 * v8795)
  t298 = (v8797 + v8379)
  t299 = (v8809 - v8811)
  t300 = (v8785 + v8813)
  t301 = (v8811 + v6254)
  t302 = (v8837 + v8829)
  t303 = (v8870 * v8795)
  t304 = (v8872 + v8876)
  t305 = (v8892 + v8884)
  t306 = (v8884 - v8902)
  t307 = (v8906 + v8876)
  t308 = (v8914 * v5538)
  t309 = (v8906 - v8916)
  t310 = (v8928 + v8920)
  t311 = (v8950 + v8942)
  t312 = (v8964 + v8876)
  t313 = (v8984 + v8902)
  t314 = (v8992 + v8916)
  t315 = (v9032 + v9024)
  t316 = (v9034 + v6315)
  t317 = extract<63:56>(v2048)
  t318 = extract<55:48>(v2048)
  t319 = extract<47:40>(v2048)
  t320 = extract<39:32>(v2048)
  t321 = extract<31:24>(v2048)
  t322 = extract<23:16>(v2048)
  t323 = extract<15:8>(v2048)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2054)
  t332 = extract<55:48>(v2054)
  t333 = extract<47:40>(v2054)
  t334 = extract<39:32>(v2054)
  t335 = extract<31:24>(v2054)
  t336 = extract<23:16>(v2054)
  t337 = extract<15:8>(v2054)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2056)
  t346 = extract<55:48>(v2056)
  t347 = extract<47:40>(v2056)
  t348 = extract<39:32>(v2056)
  t349 = extract<31:24>(v2056)
  t350 = extract<23:16>(v2056)
  t351 = extract<15:8>(v2056)
  t352 = extract<63:56>(v2051)
  t353 = extract<55:48>(v2051)
  t354 = extract<47:40>(v2051)
  t355 = extract<39:32>(v2051)
  t356 = extract<31:24>(v2051)
  t357 = extract<23:16>(v2051)
  t358 = extract<15:8>(v2051)
  t359 = extract<63:56>(v2053)
  t360 = extract<55:48>(v2053)
  t361 = extract<47:40>(v2053)
  t362 = extract<39:32>(v2053)
  t363 = extract<31:24>(v2053)
  t364 = extract<23:16>(v2053)
  t365 = extract<15:8>(v2053)
  t366 = extract<63:56>(v2055)
  t367 = extract<55:48>(v2055)
  t368 = extract<47:40>(v2055)
  t369 = extract<39:32>(v2055)
  t370 = extract<31:24>(v2055)
  t371 = extract<23:16>(v2055)
  t372 = extract<15:8>(v2055)
  t373 = extract<63:56>(v2057)
  t374 = extract<55:48>(v2057)
  t375 = extract<47:40>(v2057)
  t376 = extract<39:32>(v2057)
  t377 = extract<31:24>(v2057)
  t378 = extract<23:16>(v2057)
  t379 = extract<15:8>(v2057)
  t380 = extract<63:56>(v2403)
  t381 = extract<55:48>(v2403)
  t382 = extract<47:40>(v2403)
  t383 = extract<39:32>(v2403)
  t384 = extract<31:24>(v2403)
  t385 = extract<23:16>(v2403)
  t386 = extract<15:8>(v2403)
  t387 = extract<63:56>(v2059)
  t388 = extract<55:48>(v2059)
  t389 = extract<47:40>(v2059)
  t390 = extract<39:32>(v2059)
  t391 = extract<31:24>(v2059)
  t392 = extract<23:16>(v2059)
  t393 = extract<15:8>(v2059)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<63:56>(v4672)
  t402 = extract<55:48>(v4672)
  t403 = extract<47:40>(v4672)
  t404 = extract<39:32>(v4672)
  t405 = extract<31:24>(v4672)
  t406 = extract<23:16>(v4672)
  t407 = extract<15:8>(v4672)
  t408 = extract<63:56>(v4923)
  t409 = extract<55:48>(v4923)
  t410 = extract<47:40>(v4923)
  t411 = extract<39:32>(v4923)
  t412 = extract<31:24>(v4923)
  t413 = extract<23:16>(v4923)
  t414 = extract<15:8>(v4923)
  t415 = (v5018 - v5025)
  t416 = (extract<31:0>(v5037) & extract<31:0>(v4965))
  t417 = extract<63:56>(v5040)
  t418 = extract<55:48>(v5040)
  t419 = extract<47:40>(v5040)
  t420 = extract<39:32>(v5040)
  t421 = extract<31:24>(v5039)
  t422 = extract<23:16>(v5039)
  t423 = extract<15:8>(v5039)
  t424 = extract<63:56>(v5284)
  t425 = extract<55:48>(v5284)
  t426 = extract<47:40>(v5284)
  t427 = extract<39:32>(v5284)
  t428 = extract<31:24>(v5284)
  t429 = extract<23:16>(v5284)
  t430 = extract<15:8>(v5284)
  t431 = (extract<31:0>(v5495) & 0x1)
  t432 = extract<63:56>(v5538)
  t433 = extract<55:48>(v5538)
  t434 = extract<47:40>(v5538)
  t435 = extract<39:32>(v5538)
  t436 = extract<31:24>(v5537)
  t437 = extract<23:16>(v5537)
  t438 = extract<15:8>(v5537)
  t439 = extract<63:56>(v5569)
  t440 = extract<55:48>(v5569)
  t441 = extract<47:40>(v5569)
  t442 = extract<39:32>(v5569)
  t443 = extract<31:24>(v5569)
  t444 = extract<23:16>(v5569)
  t445 = extract<15:8>(v5569)
  t446 = extract<63:56>(v5659)
  t447 = extract<55:48>(v5659)
  t448 = extract<47:40>(v5659)
  t449 = extract<39:32>(v5659)
  t450 = extract<31:24>(v5659)
  t451 = extract<23:16>(v5659)
  t452 = extract<15:8>(v5659)
  t453 = (v5919 - v5926)
  t454 = (v6003 - v6010)
  t455 = extract<63:56>(v5781)
  t456 = extract<55:48>(v5781)
  t457 = extract<47:40>(v5781)
  t458 = extract<39:32>(v5781)
  t459 = extract<31:24>(v5781)
  t460 = extract<23:16>(v5781)
  t461 = extract<15:8>(v5781)
  t462 = (v6093 - v6100)
  t463 = (extract<31:0>(v6112) & extract<31:0>(v6027))
  t464 = extract<63:56>(v6182)
  t465 = extract<55:48>(v6182)
  t466 = extract<47:40>(v6182)
  t467 = extract<39:32>(v6182)
  t468 = extract<31:24>(v6182)
  t469 = extract<23:16>(v6182)
  t470 = extract<15:8>(v6182)
  t471 = extract<63:56>(v6315)
  t472 = extract<55:48>(v6315)
  t473 = extract<47:40>(v6315)
  t474 = extract<39:32>(v6315)
  t475 = extract<31:24>(v6315)
  t476 = extract<23:16>(v6315)
  t477 = extract<15:8>(v6315)
  t478 = extract<63:56>(v6401)
  t479 = extract<55:48>(v6401)
  t480 = extract<47:40>(v6401)
  t481 = extract<39:32>(v6401)
  t482 = extract<31:24>(v6401)
  t483 = extract<23:16>(v6401)
  t484 = extract<15:8>(v6401)
  t485 = extract<63:56>(v6414)
  t486 = extract<55:48>(v6414)
  t487 = extract<47:40>(v6414)
  t488 = extract<39:32>(v6414)
  t489 = extract<31:24>(v6414)
  t490 = extract<23:16>(v6414)
  t491 = extract<15:8>(v6414)
  t492 = extract<63:56>(v6427)
  t493 = extract<55:48>(v6427)
  t494 = extract<47:40>(v6427)
  t495 = extract<39:32>(v6427)
  t496 = extract<31:24>(v6427)
  t497 = extract<23:16>(v6427)
  t498 = extract<15:8>(v6427)
  t499 = extract<63:56>(v6560)
  t500 = extract<55:48>(v6560)
  t501 = extract<47:40>(v6560)
  t502 = extract<39:32>(v6560)
  t503 = extract<31:24>(v6560)
  t504 = extract<23:16>(v6560)
  t505 = extract<15:8>(v6560)
  t506 = extract<31:0>(v6597)
  t507 = (v6599 & extract<31:0>(v6602))
  t508 = (v6604 + v6604)
  t509 = extract<31:0>((v6602 + v6597))
  t510 = (v6621 - v6612)
  t511 = (extract<31:0>(v6646) & extract<31:0>(v6637))
  t512 = extract<31:0>(v6602)
  t513 = (v6697 & 0x3fffff)
  t514 = (v6621 & 0x3fffff)
  t515 = (v6626 & 0x3fffff)
  t516 = extract<31:0>((v6728 + v6737))
  t517 = (extract<31:0>(v6737) & 0x3fffff)
  t518 = (v6700 - v6708)
  t519 = (v6716 - v6708)
  t520 = (v6744 + extract<31:0>(v6770))
  t521 = (v6789 - v6653)
  t522 = (v6800 - extract<31:0>(v6787))
  t523 = (extract<31:0>(v6836) & extract<31:0>(v6845))
  t524 = (v6789 & 0x3fffff)
  t525 = (v6809 & 0x3fffff)
  t526 = (v6747 - v6860)
  t527 = (extract<31:0>(v6728) + extract<31:0>(v6770))
  t528 = (v6909 & 0x3fffff)
  t529 = (extract<31:0>(v6932) & extract<31:0>(v6770))
  t530 = (v6934 | extract<31:0>(v6907))
  t531 = (v6868 - v6860)
  t532 = (v6653 + extract<31:0>(v6787))
  t533 = -(v6984)
  t534 = (v6993 & 0x3fffff)
  t535 = (extract<31:0>(v7016) & extract<31:0>(v6787))
  t536 = (v7018 | extract<31:0>(v6982))
  t537 = (v7026 + v6852)
  t538 = (extract<31:0>(v6885) + extract<31:0>(v6876))
  t539 = (v7043 + v6942)
  t540 = (v7052 - v7034)
  t541 = extract<63:56>(v7150)
  t542 = extract<55:48>(v7150)
  t543 = extract<47:40>(v7150)
  t544 = extract<39:32>(v7150)
  t545 = extract<31:24>(v7150)
  t546 = extract<23:16>(v7150)
  t547 = extract<15:8>(v7150)
  t548 = extract<63:56>(v7330)
  t549 = extract<55:48>(v7330)
  t550 = extract<47:40>(v7330)
  t551 = extract<39:32>(v7330)
  t552 = extract<31:24>(v7330)
  t553 = extract<23:16>(v7330)
  t554 = extract<15:8>(v7330)
  t555 = extract<31:0>(v7353)
  t556 = (v7363 & 0x3fffff)
  t557 = extract<31:0>(v7422)
  t558 = -(v7387)
  t559 = (v7429 + extract<31:0>(v7455))
  t560 = (v7474 - v7432)
  t561 = (v7485 - extract<31:0>(v7472))
  t562 = (v7474 & 0x3fffff)
  t563 = (v7494 & 0x3fffff)
  t564 = extract<31:0>(v7537)
  t565 = -(v7521)
  t566 = (extract<31:0>(v7422) + extract<31:0>(v7455))
  t567 = (v7595 & 0x3fffff)
  t568 = (extract<31:0>(v7618) & extract<31:0>(v7455))
  t569 = (v7620 | extract<31:0>(v7576))
  t570 = (v7529 - v7521)
  t571 = (v7432 + extract<31:0>(v7472))
  t572 = -(v7653)
  t573 = (v7662 & 0x3fffff)
  t574 = (extract<31:0>(v7685) & extract<31:0>(v7472))
  t575 = (v7687 | extract<31:0>(v7651))
  t576 = (v7695 + v7553)
  t577 = (v7712 + v7628)
  t578 = (v7721 - v7703)
  t579 = extract<31:0>(v7929)
  t580 = (v7931 & 0x2a6f8cbe)
  t581 = (v7934 + v7934)
  t582 = (extract<31:0>(v7983) & 0x1686775b)
  t583 = (v7967 - v7951)
  t584 = (extract<31:0>(v7976) + zext<?>(v8000))
  t585 = (v7967 - v8015)
  t586 = (v8006 - (v7990 + zext<?>(v8024)))
  t587 = (v8030 + 0xb433bad)
  t588 = extract<63:56>(v8287)
  t589 = extract<55:48>(v8287)
  t590 = extract<47:40>(v8287)
  t591 = extract<39:32>(v8287)
  t592 = extract<31:24>(v8287)
  t593 = extract<23:16>(v8287)
  t594 = extract<15:8>(v8287)
  t595 = extract<63:56>(v8523)
  t596 = extract<55:48>(v8523)
  t597 = extract<47:40>(v8523)
  t598 = extract<39:32>(v8523)
  t599 = extract<31:24>(v8523)
  t600 = extract<23:16>(v8523)
  t601 = extract<15:8>(v8523)
  t602 = extract<63:56>(v8536)
  t603 = extract<55:48>(v8536)
  t604 = extract<47:40>(v8536)
  t605 = extract<39:32>(v8536)
  t606 = extract<31:24>(v8536)
  t607 = extract<23:16>(v8536)
  t608 = extract<15:8>(v8536)
  t609 = extract<63:56>(v8549)
  t610 = extract<55:48>(v8549)
  t611 = extract<47:40>(v8549)
  t612 = extract<39:32>(v8549)
  t613 = extract<31:24>(v8549)
  t614 = extract<23:16>(v8549)
  t615 = extract<15:8>(v8549)
  t616 = extract<63:56>(v8562)
  t617 = extract<55:48>(v8562)
  t618 = extract<47:40>(v8562)
  t619 = extract<39:32>(v8562)
  t620 = extract<31:24>(v8562)
  t621 = extract<23:16>(v8562)
  t622 = extract<15:8>(v8562)
  t623 = extract<63:56>(v7777)
  t624 = extract<55:48>(v7777)
  t625 = extract<47:40>(v7777)
  t626 = extract<39:32>(v7777)
  t627 = extract<31:24>(v7777)
  t628 = extract<23:16>(v7777)
  t629 = extract<15:8>(v7777)
  t630 = extract<63:56>(v7921)
  t631 = extract<55:48>(v7921)
  t632 = extract<47:40>(v7921)
  t633 = extract<39:32>(v7921)
  t634 = extract<31:24>(v7921)
  t635 = extract<23:16>(v7921)
  t636 = extract<15:8>(v7921)
  t637 = extract<63:56>(v8597)
  t638 = extract<55:48>(v8597)
  t639 = extract<47:40>(v8597)
  t640 = extract<39:32>(v8597)
  t641 = extract<31:24>(v8597)
  t642 = extract<23:16>(v8597)
  t643 = extract<15:8>(v8597)
  t644 = extract<63:56>(v8764)
  t645 = extract<55:48>(v8764)
  t646 = extract<47:40>(v8764)
  t647 = extract<39:32>(v8764)
  t648 = extract<31:24>(v8764)
  t649 = extract<23:16>(v8764)
  t650 = extract<15:8>(v8764)
  t651 = extract<63:56>(v8851)
  t652 = extract<55:48>(v8851)
  t653 = extract<47:40>(v8851)
  t654 = extract<39:32>(v8851)
  t655 = extract<31:24>(v8851)
  t656 = extract<23:16>(v8851)
  t657 = extract<15:8>(v8851)
  t658 = extract<7:0>(v9108)
  t659 = (0x2 * extract<7:0>(v9108))
  t660 = (0x3 * extract<7:0>(v9108))
  t661 = (0x4 * extract<7:0>(v9108))
  t662 = (0x5 * extract<7:0>(v9108))
  t663 = (0x6 * extract<7:0>(v9108))
  t664 = (0x7 * extract<7:0>(v9108))
  t665 = (0x8 * extract<7:0>(v9108))
  t666 = (0x9 * extract<7:0>(v9108))
  t667 = (0xa * extract<7:0>(v9108))
  t668 = (0xb * extract<7:0>(v9108))
  t669 = (0xc * extract<7:0>(v9108))
  t670 = (0xd * extract<7:0>(v9108))
  t671 = (0xe * extract<7:0>(v9108))
  t672 = (0xf * extract<7:0>(v9108))
  t673 = (0x10 * extract<7:0>(v9108))
  t674 = (0x11 * extract<7:0>(v9108))
  t675 = (0x12 * extract<7:0>(v9108))
  t676 = (0x13 * extract<7:0>(v9108))
  t677 = (0x14 * extract<7:0>(v9108))
  t678 = (0x15 * extract<7:0>(v9108))
  t679 = (0x16 * extract<7:0>(v9108))
  t680 = (0x17 * extract<7:0>(v9108))
  t681 = (0x18 * extract<7:0>(v9108))
  t682 = (0x19 * extract<7:0>(v9108))
  t683 = (0x1a * extract<7:0>(v9108))
  t684 = (0x1b * extract<7:0>(v9108))
  t685 = (0x1c * extract<7:0>(v9108))
  t686 = (0x1d * extract<7:0>(v9108))
  t687 = (0x1e * extract<7:0>(v9108))
  t688 = (0x1f * extract<7:0>(v9108))
  t689 = (0x20 * extract<7:0>(v9108))
  t690 = (0x21 * extract<7:0>(v9108))
  t691 = (0x22 * extract<7:0>(v9108))
  t692 = (0x23 * extract<7:0>(v9108))
  t693 = (0x24 * extract<7:0>(v9108))
  t694 = (0x25 * extract<7:0>(v9108))
  t695 = (0x26 * extract<7:0>(v9108))
  t696 = (0x27 * extract<7:0>(v9108))
  t697 = (0x28 * extract<7:0>(v9108))
  t698 = (0x29 * extract<7:0>(v9108))
  t699 = (0x2a * extract<7:0>(v9108))
  t700 = (0x2b * extract<7:0>(v9108))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001f129: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420c1ce1: mov rbp, rsp
    rbp = v2783;

    // 0x1420c1cef: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1420c1cf7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x1420c1cff: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1420c1d44: mov rsi, r12
    rsi = v2875;

    // 0x1420c1d51: mov rax, rsi
    rax = v2879;

    // 0x1420c1d6e: mov r10, r13
    r10 = v2818;

    // 0x1420c1d78: mov rcx, r10
    rcx = v2929;

    // 0x1420c1d7f: mov rax, r10
    rax = v2929;

    // 0x1420c1d93: mov rdx, r13
    rdx = v2818;

    // 0x1420c1d9d: mov rcx, rdx
    rcx = v2969;

    // 0x1420c1da4: mov rbx, rdx
    rbx = v2969;

    // 0x1420c1dcc: mov r11, rcx
    r11 = v3029;

    // 0x1420c1ddd: mov rdx, r13
    rdx = v2818;

    // 0x1420c1de7: mov rcx, rdx
    rcx = v3060;

    // 0x1420c1dee: mov r10, rdx
    r10 = v3060;

    // 0x1420c1e29: mov r10, r13
    r10 = v2818;

    // 0x1420c1e33: mov rcx, r10
    rcx = v3165;

    // 0x1420c1e3a: mov r11, r10
    r11 = v3165;

    // 0x1420c1e6c: mov rdx, rcx
    rdx = v3236;

    // 0x1420c1e76: mov rax, r14
    rax = v2816;

    // 0x1420c1e90: mov rdi, rdx
    rdi = v3243;

    // 0x1420c1e93: add rcx, r9
    rcx = v3267;

    // 0x1420c1e96: mov r14, rcx
    r14 = v3281;

    // 0x1420c1ea3: mov r8, qword ptr [rbp - 0x50]
    r8 = v2820;

    // 0x1420c1ece: mov r9, rdi
    r9 = v3279;

    // 0x1420c1ed5: add rax, rdx
    rax = v3330;

    // 0x1420c1ed8: mov rbx, rax
    rbx = v3355;

    // 0x1420c1ee8: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1420c1eec: mov rax, qword ptr [rax + 0xa8]
    rax = v2315;

    // 0x1420c1efa: mov rax, r12
    rax = v3389;

    // 0x1420c1f17: mov rsi, r13
    rsi = v2818;

    // 0x1420c1f21: mov rcx, rsi
    rcx = v3428;

    // 0x1420c1f28: mov rdx, rsi
    rdx = v3428;

    // 0x1420c1f3f: mov rax, r13
    rax = v2818;

    // 0x1420c1f49: mov rcx, rax
    rcx = v3475;

    // 0x1420c1f50: mov rdi, rax
    rdi = v3475;

    // 0x1420c1f68: mov r8, rdi
    r8 = v3515;

    // 0x1420c1f75: mov rsi, r13
    rsi = v2818;

    // 0x1420c1f83: mov rcx, rsi
    rcx = v3550;

    // 0x1420c1f8a: mov rdi, rsi
    rdi = v3550;

    // 0x1420c1fc8: mov r14, r15
    r14 = v2864;

    // 0x1420c1fe5: mov rsi, r13
    rsi = v2818;

    // 0x1420c1fef: mov rcx, rsi
    rcx = v3696;

    // 0x1420c1ff6: mov rdi, rsi
    rdi = v3696;

    // 0x1420c2035: mov r15, qword ptr [rbp - 0x50]
    r15 = v2820;

    // 0x1420c203f: mov rdi, rcx
    rdi = v3798;

    // 0x1420c2053: lea rdx, [r11 + r10]
    rdx = v3367;

    // 0x1420c2095: add rdx, rsi
    rdx = v3881;

    // 0x1420c2098: imul rax, rdi
    rax = v3834;

    // 0x1420c20a6: add r11, r10
    r11 = v3911;

    // 0x1420c20b0: add r11, rdx
    r11 = v3927;

    // 0x1420c20ba: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1420c20be: mov rdi, qword ptr [rax + 0xf0]
    rdi = v2406;

    // 0x1420c20ca: mov rcx, rdi
    rcx = v3960;

    // 0x1420c20d0: mov rax, rdi
    rax = v3960;

    // 0x1420c20e8: mov rdx, r11
    rdx = v4000;

    // 0x1420c20f6: mov r8, r14
    r8 = v4013;

    // 0x1420c2104: add r8, r13
    r8 = v4026;

    // 0x1420c2107: mov rsi, r8
    rsi = v4030;

    // 0x1420c210a: add r8, rdx
    r8 = v4006;

    // 0x1420c212b: mov rdx, r8
    rdx = v4040;

    // 0x1420c2194: mov r11, rdx
    r11 = v4079;

    // 0x1420c2241: mov rax, qword ptr [rbp - 0x90]
    rax = v2816;

    // 0x1420c2248: mov rsi, qword ptr [rbp - 8]
    rsi = v4050;

    // 0x1420c224f: mov rcx, rdx
    rcx = v4530;

    // 0x1420c226c: mov r14, qword ptr [rbp - 0x50]
    r14 = v2820;

    // 0x1420c2276: mov r15, qword ptr [rbp - 0x30]
    r15 = v3798;

    // 0x1420c227a: imul rdx, r15
    rdx = v4572;

    // 0x1420c22a3: add rax, rsi
    rax = v4633;

    // 0x1420c22ad: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1420c22b1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1420c22c3: mov rdx, rcx
    rdx = v4666;

    // 0x1420c22c6: mov rdi, rcx
    rdi = v4666;

    // 0x1420c22c9: xor rdx, rax
    rdx = t1;

    // 0x1420c22cc: imul rdx, rax
    rdx = t2;

    // 0x1420c22d0: mov rcx, rdx
    rcx = v4681;

    // 0x1420c22d3: shr rcx, 0x3c
    rcx = t3;

    // 0x1420c22d7: mov rsi, rdx
    rsi = v4681;

    // 0x1420c22da: shr rsi, 0x20
    rsi = t4;

    // 0x1420c22de: shr rsi, cl
    rsi = t5;

    // 0x1420c22e1: xor rsi, rdx
    rsi = t6;

    // 0x1420c22e4: mov r8, rsi
    r8 = v4710;

    // 0x1420c22f1: mov rsi, rdi
    rsi = v4672;

    // 0x1420c22f4: xor rsi, rdx
    rsi = t7;

    // 0x1420c22f7: imul rsi, rdx
    rsi = t8;

    // 0x1420c22fb: mov rcx, rsi
    rcx = v4730;

    // 0x1420c22fe: shr rcx, 0x3c
    rcx = t9;

    // 0x1420c2302: mov r9, rsi
    r9 = v4730;

    // 0x1420c2305: shr r9, 0x20
    r9 = t10;

    // 0x1420c2309: shr r9, cl
    r9 = t11;

    // 0x1420c230c: imul r8, rax
    r8 = t12;

    // 0x1420c2310: xor r9, rsi
    r9 = t13;

    // 0x1420c2313: imul r9, rdx
    r9 = t14;

    // 0x1420c2321: mov rdx, rdi
    rdx = v4672;

    // 0x1420c2324: xor rdx, rax
    rdx = t15;

    // 0x1420c2327: imul rdx, rax
    rdx = t16;

    // 0x1420c232b: mov rcx, rdx
    rcx = v4785;

    // 0x1420c232e: shr rcx, 0x3c
    rcx = t17;

    // 0x1420c2332: mov rsi, rdx
    rsi = v4785;

    // 0x1420c2335: shr rsi, 0x20
    rsi = t18;

    // 0x1420c2339: shr rsi, cl
    rsi = t19;

    // 0x1420c233c: xor rsi, rdx
    rsi = t20;

    // 0x1420c233f: imul rsi, rax
    rsi = t21;

    // 0x1420c2343: xor rsi, r9
    rsi = t22;

    // 0x1420c2350: xor rdx, rsi
    rdx = t23;

    // 0x1420c235d: mov rsi, rdi
    rsi = v4672;

    // 0x1420c2360: mov r11, rdi
    r11 = v4672;

    // 0x1420c2367: xor rsi, rax
    rsi = t24;

    // 0x1420c236a: imul rsi, rax
    rsi = t25;

    // 0x1420c236e: mov rcx, rsi
    rcx = v4865;

    // 0x1420c2371: shr rcx, 0x3c
    rcx = t26;

    // 0x1420c2375: mov rdi, rsi
    rdi = v4865;

    // 0x1420c2378: shr rdi, 0x20
    rdi = t27;

    // 0x1420c237c: shr rdi, cl
    rdi = t28;

    // 0x1420c237f: xor rdi, rsi
    rdi = t29;

    // 0x1420c2382: imul rdi, rax
    rdi = t30;

    // 0x1420c2386: xor rdi, r9
    rdi = t31;

    // 0x1420c2393: xor rcx, rdi
    rcx = t32;

    // 0x1420c2396: mov rax, r8
    rax = v4759;

    // 0x1420c2399: xor rax, r9
    rax = t33;

    // 0x1420c23ad: add r8, rax
    r8 = t34;

    // 0x1420c23b2: or rcx, rdx
    rcx = t35;

    // 0x1420c23b5: sete al
    rax = t36;

    // 0x1420c23c2: mov rsi, r11
    rsi = v4845;

    // 0x1420c23c5: xor rsi, rdx
    rsi = t37;

    // 0x1420c23c8: imul rsi, rdx
    rsi = t38;

    // 0x1420c23cc: mov rcx, rsi
    rcx = v4978;

    // 0x1420c23cf: shr rcx, 0x3c
    rcx = t39;

    // 0x1420c23d3: mov rdi, rsi
    rdi = v4978;

    // 0x1420c23d6: shr rdi, 0x20
    rdi = t40;

    // 0x1420c23da: shr rdi, cl
    rdi = t41;

    // 0x1420c23dd: xor rdi, rsi
    rdi = t42;

    // 0x1420c23e0: imul rdi, rdx
    rdi = t43;

    // 0x1420c23e4: xor rdi, r9
    rdi = t44;

    // 0x1420c23f9: sete cl
    rcx = t45;

    // 0x1420c23fc: and ecx, eax
    rcx = t46;

    // 0x1420c23fe: mov rsi, rcx
    rsi = v5040;

    // 0x1420c2412: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2818;

    // 0x1420c2416: mov rdx, rbx
    rdx = v5062;

    // 0x1420c2420: mov rcx, rdx
    rcx = v5073;

    // 0x1420c2427: mov rdi, rdx
    rdi = v5073;

    // 0x1420c2443: imul r8, rsi
    r8 = t47;

    // 0x1420c2447: mov rax, rdi
    rax = v5113;

    // 0x1420c244a: sub rax, r8
    rax = t48;

    // 0x1420c2457: add r9, rax
    r9 = t49;

    // 0x1420c245a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1420c246c: mov rsi, rax
    rsi = v5155;

    // 0x1420c246f: mov rdi, rax
    rdi = v5155;

    // 0x1420c2472: xor rsi, rdx
    rsi = t50;

    // 0x1420c2475: imul rsi, rdx
    rsi = t51;

    // 0x1420c2479: mov rcx, rsi
    rcx = v5170;

    // 0x1420c247c: shr rcx, 0x3c
    rcx = t52;

    // 0x1420c2480: mov rax, rsi
    rax = v5170;

    // 0x1420c2483: shr rax, 0x20
    rax = t53;

    // 0x1420c2487: shr rax, cl
    rax = t54;

    // 0x1420c248f: add r9, r8
    r9 = v5131;

    // 0x1420c2492: xor rax, rsi
    rax = t55;

    // 0x1420c2495: imul rax, rdx
    rax = t56;

    // 0x1420c24a3: mov rsi, rdi
    rsi = v5161;

    // 0x1420c24a6: xor rsi, rdx
    rsi = t57;

    // 0x1420c24a9: imul rsi, rdx
    rsi = t58;

    // 0x1420c24ad: mov rcx, rsi
    rcx = v5233;

    // 0x1420c24b0: shr rcx, 0x3c
    rcx = t59;

    // 0x1420c24b4: mov r8, rsi
    r8 = v5233;

    // 0x1420c24b7: shr r8, 0x20
    r8 = t60;

    // 0x1420c24bb: shr r8, cl
    r8 = t61;

    // 0x1420c24be: xor r8, rsi
    r8 = t62;

    // 0x1420c24c1: imul r8, rdx
    r8 = t63;

    // 0x1420c24c5: xor rax, r8
    rax = t64;

    // 0x1420c24d2: mov rsi, rdi
    rsi = v5161;

    // 0x1420c24d5: mov r10, rdi
    r10 = v5161;

    // 0x1420c24d8: xor rsi, rdx
    rsi = t65;

    // 0x1420c24db: imul rsi, rdx
    rsi = t66;

    // 0x1420c24df: mov rcx, rsi
    rcx = v5293;

    // 0x1420c24e2: shr rcx, 0x3c
    rcx = t67;

    // 0x1420c24e6: mov rdi, rsi
    rdi = v5293;

    // 0x1420c24e9: shr rdi, 0x20
    rdi = t68;

    // 0x1420c24ed: shr rdi, cl
    rdi = t69;

    // 0x1420c24fa: xor rcx, rax
    rcx = t70;

    // 0x1420c24fd: xor rdi, rsi
    rdi = t71;

    // 0x1420c2500: imul rdi, rdx
    rdi = t72;

    // 0x1420c2504: xor rdi, r8
    rdi = t73;

    // 0x1420c2511: xor rax, rdi
    rax = t74;

    // 0x1420c2514: or rax, rcx
    rax = t75;

    // 0x1420c2521: mov rsi, r10
    rsi = v5284;

    // 0x1420c2524: mov r13, r10
    r13 = v5284;

    // 0x1420c252e: xor rsi, rdx
    rsi = t76;

    // 0x1420c2531: imul rsi, rdx
    rsi = t77;

    // 0x1420c2535: mov rcx, rsi
    rcx = v5389;

    // 0x1420c2538: shr rcx, 0x3c
    rcx = t78;

    // 0x1420c253c: mov rdi, rsi
    rdi = v5389;

    // 0x1420c253f: shr rdi, 0x20
    rdi = t79;

    // 0x1420c2543: shr rdi, cl
    rdi = t80;

    // 0x1420c2546: xor rdi, rsi
    rdi = t81;

    // 0x1420c2549: imul rdi, rdx
    rdi = t82;

    // 0x1420c254d: xor rdi, r8
    rdi = t83;

    // 0x1420c255a: xor rcx, rdi
    rcx = t84;

    // 0x1420c2571: sub r10, r9
    r10 = t85;

    // 0x1420c2574: imul r10, rdx
    r10 = v5467;

    // 0x1420c257a: or rcx, rax
    rcx = t86;

    // 0x1420c257d: sete dl
    rdx = t87;

    // 0x1420c2580: mov rsi, rdx
    rsi = v5493;

    // 0x1420c258d: mov rdx, r13
    rdx = v5369;

    // 0x1420c2590: xor rdx, rax
    rdx = t88;

    // 0x1420c2593: imul rdx, rax
    rdx = t89;

    // 0x1420c2597: mov rcx, rdx
    rcx = v5508;

    // 0x1420c259a: shr rcx, 0x3c
    rcx = t90;

    // 0x1420c259e: mov rdi, rdx
    rdi = v5508;

    // 0x1420c25a1: shr rdi, 0x20
    rdi = t91;

    // 0x1420c25a5: shr rdi, cl
    rdi = t92;

    // 0x1420c25a8: and esi, r15d
    rsi = t93;

    // 0x1420c25ab: mov r11, rsi
    r11 = v5538;

    // 0x1420c25b2: xor rdi, rdx
    rdi = t94;

    // 0x1420c25b5: imul rdi, rax
    rdi = t95;

    // 0x1420c25b9: xor rdi, r8
    rdi = t96;

    // 0x1420c25c3: mov rax, rdi
    rax = v5569;

    // 0x1420c25c6: sub rax, r9
    rax = t97;

    // 0x1420c25c9: sub rax, r10
    rax = t98;

    // 0x1420c25d6: mov rsi, rbx
    rsi = v5062;

    // 0x1420c25e0: mov rcx, rsi
    rcx = v5616;

    // 0x1420c25e7: mov r8, rsi
    r8 = v5616;

    // 0x1420c25fb: add rbx, rax
    rbx = t99;

    // 0x1420c25fe: imul rbx, r11
    rbx = t100;

    // 0x1420c2602: lea rax, [r10 + rbx]
    rax = t101;

    // 0x1420c260a: add rax, r9
    rax = t102;

    // 0x1420c2617: sub r11, rax
    r11 = t103;

    // 0x1420c262c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2864;

    // 0x1420c2640: mov rdx, r8
    rdx = v5701;

    // 0x1420c2643: sub rdx, r9
    rdx = t104;

    // 0x1420c2646: sub rdx, r10
    rdx = t105;

    // 0x1420c2649: sub rdx, rbx
    rdx = t106;

    // 0x1420c264c: sub rdx, r11
    rdx = v5765;

    // 0x1420c264f: mov r12, qword ptr [r12 + 0x170]
    r12 = v2049;

    // 0x1420c2661: mov r14, r12
    r14 = v5781;

    // 0x1420c2664: xor r14, r8
    r14 = t107;

    // 0x1420c2667: imul r14, r8
    r14 = t108;

    // 0x1420c266b: mov rcx, r14
    rcx = v5794;

    // 0x1420c266e: shr rcx, 0x3c
    rcx = t109;

    // 0x1420c2672: mov rsi, r14
    rsi = v5794;

    // 0x1420c2675: shr rsi, 0x20
    rsi = t110;

    // 0x1420c2679: shr rsi, cl
    rsi = t111;

    // 0x1420c2686: add rax, rdx
    rax = t112;

    // 0x1420c2689: xor rsi, r14
    rsi = t113;

    // 0x1420c268c: imul rsi, r8
    rsi = t114;

    // 0x1420c269a: mov r8, r12
    r8 = v5781;

    // 0x1420c269d: xor r8, rdx
    r8 = t115;

    // 0x1420c26a0: imul r8, rdx
    r8 = t116;

    // 0x1420c26a4: mov rcx, r8
    rcx = v5855;

    // 0x1420c26a7: shr rcx, 0x3c
    rcx = t117;

    // 0x1420c26ab: mov r14, r8
    r14 = v5855;

    // 0x1420c26ae: shr r14, 0x20
    r14 = t118;

    // 0x1420c26b2: shr r14, cl
    r14 = t119;

    // 0x1420c26b5: xor r14, r8
    r14 = t120;

    // 0x1420c26b8: imul r14, rdx
    r14 = t121;

    // 0x1420c26bc: mov r13, qword ptr [rbp - 0x40]
    r13 = v3279;

    // 0x1420c26cb: xor rsi, r14
    rsi = t122;

    // 0x1420c26dd: sete dl
    rdx = t123;

    // 0x1420c26ea: mov r8, r12
    r8 = v5781;

    // 0x1420c26ed: xor r8, rsi
    r8 = t124;

    // 0x1420c26f0: imul r8, rsi
    r8 = t125;

    // 0x1420c26f4: mov rcx, r8
    rcx = v5956;

    // 0x1420c26f7: shr rcx, 0x3c
    rcx = t126;

    // 0x1420c26fb: mov r15, r8
    r15 = v5956;

    // 0x1420c26fe: shr r15, 0x20
    r15 = t127;

    // 0x1420c2702: shr r15, cl
    r15 = t128;

    // 0x1420c2707: xor r15, r8
    r15 = t129;

    // 0x1420c270a: imul r15, rsi
    r15 = t130;

    // 0x1420c270e: xor r15, r14
    r15 = t131;

    // 0x1420c2720: sete sil
    rsi = t132;

    // 0x1420c272e: mov r15, r12
    r15 = v5781;

    // 0x1420c2731: mov rdi, r12
    rdi = v5781;

    // 0x1420c273b: xor r15, r8
    r15 = t133;

    // 0x1420c273e: imul r15, r8
    r15 = t134;

    // 0x1420c2742: mov rcx, r15
    rcx = v6053;

    // 0x1420c2745: shr rcx, 0x3c
    rcx = t135;

    // 0x1420c2749: mov r12, r15
    r12 = v6053;

    // 0x1420c274c: shr r12, 0x20
    r12 = t136;

    // 0x1420c2750: shr r12, cl
    r12 = t137;

    // 0x1420c2753: xor r12, r15
    r12 = t138;

    // 0x1420c2756: imul r12, r8
    r12 = t139;

    // 0x1420c275a: xor r12, r14
    r12 = t140;

    // 0x1420c276f: sete cl
    rcx = t141;

    // 0x1420c2772: and ecx, esi
    rcx = t142;

    // 0x1420c2776: mov r8, rcx
    r8 = v6122;

    // 0x1420c2783: mov rsi, rdi
    rsi = v6033;

    // 0x1420c2786: xor rsi, rdx
    rsi = t143;

    // 0x1420c2789: imul rsi, rdx
    rsi = t144;

    // 0x1420c278d: mov rcx, rsi
    rcx = v6142;

    // 0x1420c2790: shr rcx, 0x3c
    rcx = t145;

    // 0x1420c2794: mov r15, rsi
    r15 = v6142;

    // 0x1420c2797: shr r15, 0x20
    r15 = t146;

    // 0x1420c279b: shr r15, cl
    r15 = t147;

    // 0x1420c279e: xor r15, rsi
    r15 = t148;

    // 0x1420c27a1: imul r15, rdx
    r15 = t149;

    // 0x1420c27a5: xor r15, r14
    r15 = t150;

    // 0x1420c27af: mov rcx, r15
    rcx = v6182;

    // 0x1420c27b2: sub rcx, r9
    rcx = t151;

    // 0x1420c27b5: sub rcx, r10
    rcx = t152;

    // 0x1420c27b8: sub rcx, rbx
    rcx = t153;

    // 0x1420c27bb: sub rcx, r11
    rcx = v6218;

    // 0x1420c27be: sub rcx, rax
    rcx = v6226;

    // 0x1420c27cb: add rdx, rcx
    rdx = t154;

    // 0x1420c27ce: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2673;

    // 0x1420c27d2: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1420c27dc: add r9, rcx
    r9 = t155;

    // 0x1420c27df: add r9, qword ptr [rbp - 8]
    r9 = t156;

    // 0x1420c27e3: add r9, r11
    r9 = v6275;

    // 0x1420c27e6: add r9, rax
    r9 = v6283;

    // 0x1420c27f3: add rax, r9
    rax = t157;

    // 0x1420c27f6: mov r11, r8
    r11 = v6129;

    // 0x1420c27fd: add rax, rdx
    rax = v6301;

    // 0x1420c2804: mov rdi, qword ptr [rbx + 8]
    rdi = v2048;

    // 0x1420c2808: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x1420c280c: sub rdi, rax
    rdi = t158;

    // 0x1420c280f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3757;

    // 0x1420c2817: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5538;

    // 0x1420c281b: or rdx, qword ptr [rbp - 0x38]
    rdx = t159;

    // 0x1420c281f: mov r10, qword ptr [rbx + 0x50]
    r10 = v2054;

    // 0x1420c2823: add rax, rcx
    rax = v6336;

    // 0x1420c2826: mov rsi, r10
    rsi = v6361;

    // 0x1420c2829: sub rsi, rax
    rsi = t160;

    // 0x1420c282c: imul rsi, rdx
    rsi = t161;

    // 0x1420c2830: add rcx, rsi
    rcx = v6381;

    // 0x1420c2833: sub rdi, rcx
    rdi = t162;

    // 0x1420c2836: mov rdx, qword ptr [rbx + 0x30]
    rdx = v2050;

    // 0x1420c2841: mov rdx, qword ptr [rbx + 0xe8]
    rdx = v2051;

    // 0x1420c284f: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x1420c2864: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3626;

    // 0x1420c2873: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x1420c2883: sub rdx, rsi
    rdx = t163;

    // 0x1420c2886: add rsi, rax
    rsi = t164;

    // 0x1420c2889: mov r9, qword ptr [rbp - 0x18]
    r9 = v5730;

    // 0x1420c2891: sub rdi, rdx
    rdi = v6393;

    // 0x1420c2894: add rsi, rdx
    rsi = v6497;

    // 0x1420c2897: or r13, r8
    r13 = v6129;

    // 0x1420c28a9: add rsi, rdi
    rsi = v6519;

    // 0x1420c28b0: mov rax, qword ptr [rbp - 0x100]
    rax = v3214;

    // 0x1420c28c2: mov r13, qword ptr [rbp - 0x80]
    r13 = v4672;

    // 0x1420c28c6: mov ecx, r13d
    rcx = t165;

    // 0x1420c28c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5284;

    // 0x1420c28d0: and ecx, r12d
    rcx = t166;

    // 0x1420c28d3: add ecx, ecx
    rcx = t167;

    // 0x1420c28d5: lea r8d, [r12 + r13]
    r8 = t168;

    // 0x1420c28d9: mov esi, r8d
    rsi = t168;

    // 0x1420c28dc: sub r8d, ecx
    r8 = t169;

    // 0x1420c28df: mov rdx, r12
    rdx = v6602;

    // 0x1420c28e2: shr rdx, 0x15
    rdx = t170;

    // 0x1420c28e6: mov rcx, r13
    rcx = v6597;

    // 0x1420c28e9: shr rcx, 0x15
    rcx = t171;

    // 0x1420c28ed: and ecx, edx
    rcx = t172;

    // 0x1420c2905: mov eax, r12d
    rax = t173;

    // 0x1420c2908: and eax, r14d
    rax = t174;

    // 0x1420c290b: and esi, r14d
    rsi = t175;

    // 0x1420c290e: and r8d, r14d
    r8 = t176;

    // 0x1420c2911: mov rbx, r13
    rbx = v6597;

    // 0x1420c2914: mov r9, r13
    r9 = v6597;

    // 0x1420c2917: shr rbx, 0x16
    rbx = t177;

    // 0x1420c291b: mov r15, r12
    r15 = v6602;

    // 0x1420c291e: shr r15, 0x16
    r15 = t178;

    // 0x1420c2922: lea r11d, [rbx + r15]
    r11 = t179;

    // 0x1420c2926: and r15d, r14d
    r15 = t180;

    // 0x1420c292d: seta dl
    rdx = t181;

    // 0x1420c2936: seta r13b
    r13 = t182;

    // 0x1420c293a: add r11d, edx
    r11 = t183;

    // 0x1420c293d: mov esi, r11d
    rsi = t183;

    // 0x1420c2940: sub r11d, ecx
    r11 = t184;

    // 0x1420c2943: sub r11d, r13d
    r11 = t185;

    // 0x1420c2946: mov edi, r11d
    rdi = t185;

    // 0x1420c2949: shl r11, 0x16
    r11 = t186;

    // 0x1420c294d: or r8, r11
    r8 = t187;

    // 0x1420c2950: mov rax, r9
    rax = v6726;

    // 0x1420c2953: shr rax, 0x2b
    rax = t188;

    // 0x1420c2957: mov r11, r12
    r11 = v6602;

    // 0x1420c295a: shr r11, 0x2b
    r11 = t189;

    // 0x1420c295e: and eax, r11d
    rax = t190;

    // 0x1420c2961: and esi, r14d
    rsi = t191;

    // 0x1420c2964: and edi, r14d
    rdi = t192;

    // 0x1420c2967: shr r12, 0x2c
    r12 = t193;

    // 0x1420c296b: mov r14, r9
    r14 = v6726;

    // 0x1420c296e: shr r14, 0x2c
    r14 = t194;

    // 0x1420c2978: seta r11b
    r11 = t195;

    // 0x1420c297c: add ebx, edx
    rbx = t196;

    // 0x1420c2987: sete r15b
    r15 = t197;

    // 0x1420c298b: and r15d, edx
    r15 = t198;

    // 0x1420c298e: or r15d, r11d
    r15 = t199;

    // 0x1420c299c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3641;

    // 0x1420c29a8: seta dl
    rdx = t200;

    // 0x1420c29ab: add ecx, r13d
    rcx = t201;

    // 0x1420c29ae: neg ecx
    rcx = t202;

    // 0x1420c29b8: sete sil
    rsi = t203;

    // 0x1420c29bc: and esi, r13d
    rsi = t204;

    // 0x1420c29bf: or esi, edx
    rsi = t205;

    // 0x1420c29c1: add esi, eax
    rsi = t206;

    // 0x1420c29c3: add r14d, r12d
    r14 = t207;

    // 0x1420c29c6: add r14d, r15d
    r14 = t208;

    // 0x1420c29c9: sub r14d, esi
    r14 = t209;

    // 0x1420c29cc: shl r14, 0x2c
    r14 = t210;

    // 0x1420c29da: and r8, rax
    r8 = t211;

    // 0x1420c29dd: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6401;

    // 0x1420c29e4: sub r8, r9
    r8 = t212;

    // 0x1420c29e7: add r8, r14
    r8 = t213;

    // 0x1420c29f9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2818;

    // 0x1420c29fd: mov rsi, rdi
    rsi = v7110;

    // 0x1420c2a07: mov rcx, rsi
    rcx = v7121;

    // 0x1420c2a0e: mov rax, rsi
    rax = v7121;

    // 0x1420c2a18: add r8, r9
    r8 = v7086;

    // 0x1420c2a26: mov rsi, rdi
    rsi = v7110;

    // 0x1420c2a3a: mov rcx, rsi
    rcx = v7191;

    // 0x1420c2a41: mov r8, rsi
    r8 = v7191;

    // 0x1420c2a59: sub rdi, r10
    rdi = t214;

    // 0x1420c2a5c: mov rax, qword ptr [rbp - 0x18]
    rax = v5730;

    // 0x1420c2a64: add r10, rax
    r10 = v6361;

    // 0x1420c2a74: sub rcx, r10
    rcx = t215;

    // 0x1420c2a81: add rdx, rcx
    rdx = t216;

    // 0x1420c2a84: sub rdi, rax
    rdi = v7249;

    // 0x1420c2a8c: add r10, rdx
    r10 = v7263;

    // 0x1420c2a8f: sub rdi, rdx
    rdi = v7298;

    // 0x1420c2a97: add rdi, r10
    rdi = v7310;

    // 0x1420c2a9e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6444;

    // 0x1420c2aa8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6427;

    // 0x1420c2aaf: or eax, r8d
    rax = t217;

    // 0x1420c2ab2: lea r11d, [r8 + r13]
    r11 = t218;

    // 0x1420c2ab6: mov ecx, r11d
    rcx = t218;

    // 0x1420c2ac6: and ecx, edx
    rcx = t219;

    // 0x1420c2acb: mov r10, r13
    r10 = v7349;

    // 0x1420c2ad7: mov r14, r8
    r14 = v7353;

    // 0x1420c2ada: shr r14, 0x16
    r14 = t220;

    // 0x1420c2ade: lea r12d, [r10 + r14]
    r12 = t221;

    // 0x1420c2ae2: or r10d, r14d
    r10 = t222;

    // 0x1420c2aea: seta r15b
    r15 = t223;

    // 0x1420c2af3: seta dl
    rdx = t224;

    // 0x1420c2af6: add r12d, r15d
    r12 = t225;

    // 0x1420c2af9: mov edi, r12d
    rdi = t225;

    // 0x1420c2afc: sub r12d, r10d
    r12 = t226;

    // 0x1420c2aff: sub r12d, edx
    r12 = t227;

    // 0x1420c2b02: mov ecx, r12d
    rcx = t227;

    // 0x1420c2b05: shl r12, 0x16
    r12 = t228;

    // 0x1420c2b09: or r11, r12
    r11 = v7505;

    // 0x1420c2b11: and edi, eax
    rdi = t229;

    // 0x1420c2b13: and ecx, eax
    rcx = t230;

    // 0x1420c2b15: shr r8, 0x2c
    r8 = t231;

    // 0x1420c2b20: or r12d, r8d
    r12 = t232;

    // 0x1420c2b27: seta al
    rax = t233;

    // 0x1420c2b34: mov r9, qword ptr [rbp - 0x118]
    r9 = v3939;

    // 0x1420c2b3b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4645;

    // 0x1420c2b46: add r14d, r15d
    r14 = t234;

    // 0x1420c2b52: sete sil
    rsi = t235;

    // 0x1420c2b56: and esi, r15d
    rsi = t236;

    // 0x1420c2b59: or esi, eax
    rsi = t237;

    // 0x1420c2b5f: seta al
    rax = t238;

    // 0x1420c2b62: add r10d, edx
    r10 = t239;

    // 0x1420c2b65: neg r10d
    r10 = t240;

    // 0x1420c2b71: sete cl
    rcx = t241;

    // 0x1420c2b74: and ecx, edx
    rcx = t242;

    // 0x1420c2b76: or ecx, eax
    rcx = t243;

    // 0x1420c2b78: add ecx, r12d
    rcx = t244;

    // 0x1420c2b7b: add r13d, r8d
    r13 = t245;

    // 0x1420c2b7e: add r13d, esi
    r13 = t246;

    // 0x1420c2b81: sub r13d, ecx
    r13 = t247;

    // 0x1420c2b84: shl r13, 0x2c
    r13 = t248;

    // 0x1420c2b92: and r11, rax
    r11 = t249;

    // 0x1420c2b95: mov rax, qword ptr [rbp - 0xc0]
    rax = v6414;

    // 0x1420c2b9c: sub r11, rax
    r11 = t250;

    // 0x1420c2b9f: add r11, r13
    r11 = t251;

    // 0x1420c2ba7: add r11, rax
    r11 = v7755;

    // 0x1420c2baa: mov r9, qword ptr [rbp - 0x60]
    r9 = v3757;

    // 0x1420c2bae: mov rsi, r9
    rsi = v7785;

    // 0x1420c2bb1: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3960;

    // 0x1420c2bd8: add rsi, rdi
    rsi = v7789;

    // 0x1420c2bdb: mov rdx, rbx
    rdx = v7797;

    // 0x1420c2bde: sub rdx, rdi
    rdx = v7815;

    // 0x1420c2be4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4530;

    // 0x1420c2bef: add rdi, rdx
    rdi = v7832;

    // 0x1420c2bf2: add rcx, rdx
    rcx = v7834;

    // 0x1420c2bf5: mov r10, qword ptr [rbp - 0x38]
    r10 = v5447;

    // 0x1420c2bf9: imul rdi, r10
    rdi = v7838;

    // 0x1420c2bfd: add rsi, rdi
    rsi = v7856;

    // 0x1420c2c06: mov rax, qword ptr [rbp - 0x30]
    rax = v5538;

    // 0x1420c2c0a: imul rcx, rax
    rcx = t252;

    // 0x1420c2c0e: add rsi, rcx
    rsi = t253;

    // 0x1420c2c11: sub rbx, rcx
    rbx = t254;

    // 0x1420c2c14: mov r15, qword ptr [rbp - 0x18]
    r15 = v5730;

    // 0x1420c2c18: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6527;

    // 0x1420c2c1f: or rcx, r15
    rcx = v7906;

    // 0x1420c2c26: add rbx, rsi
    rbx = v7890;

    // 0x1420c2c29: mov r14, qword ptr [rbp - 0x80]
    r14 = v4672;

    // 0x1420c2c2d: mov ecx, r14d
    rcx = t255;

    // 0x1420c2c30: and ecx, 0x2a6f8cbe
    rcx = t256;

    // 0x1420c2c36: add ecx, ecx
    rcx = t257;

    // 0x1420c2c42: lea rsi, [r14 + rdx]
    rsi = t258;

    // 0x1420c2c46: mov rdi, rsi
    rdi = v7953;

    // 0x1420c2c49: sub rsi, rcx
    rsi = t259;

    // 0x1420c2c56: and rdi, r8
    rdi = t260;

    // 0x1420c2c59: mov rcx, r14
    rcx = v7929;

    // 0x1420c2c5c: shr rcx, 0x23
    rcx = t261;

    // 0x1420c2c60: shr r14, 0x22
    r14 = t262;

    // 0x1420c2c64: and r14d, 0x1686775b
    r14 = t263;

    // 0x1420c2c6e: adc ecx, 0
    rcx = t264;

    // 0x1420c2c71: and rsi, r8
    rsi = t265;

    // 0x1420c2c77: sbb ecx, r14d
    rcx = t266;

    // 0x1420c2c7a: add ecx, 0xb433bad
    rcx = t267;

    // 0x1420c2c80: shl rcx, 0x23
    rcx = t268;

    // 0x1420c2c84: or rcx, rsi
    rcx = t269;

    // 0x1420c2c91: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5781;

    // 0x1420c2c98: mov rsi, r8
    rsi = v8064;

    // 0x1420c2c9b: imul rsi, rdx
    rsi = t270;

    // 0x1420c2c9f: sub rsi, rcx
    rsi = t271;

    // 0x1420c2ca6: mov r12, r9
    r12 = v7785;

    // 0x1420c2ca9: add rsi, rcx
    rsi = v8055;

    // 0x1420c2cac: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x1420c2cb6: mov rdi, rcx
    rdi = v8103;

    // 0x1420c2cb9: mov rcx, r8
    rcx = v8064;

    // 0x1420c2cbc: and rcx, 0xffffffffffffff00
    rcx = t272;

    // 0x1420c2cc7: or rdi, rcx
    rdi = t273;

    // 0x1420c2cca: mov rcx, rdi
    rcx = v8124;

    // 0x1420c2ccd: imul rdi, rdx
    rdi = t274;

    // 0x1420c2cd1: sub rcx, rsi
    rcx = t275;

    // 0x1420c2cd4: imul rcx, r10
    rcx = v8137;

    // 0x1420c2cd8: sub rdi, rsi
    rdi = t276;

    // 0x1420c2cdb: mov r9, qword ptr [rbp - 0x20]
    r9 = v6969;

    // 0x1420c2cdf: sub r9, rsi
    r9 = t277;

    // 0x1420c2ce2: sub r8, rsi
    r8 = t278;

    // 0x1420c2ce5: lea rdx, [rsi + rcx]
    rdx = t279;

    // 0x1420c2ce9: sub rdi, rcx
    rdi = t280;

    // 0x1420c2cec: sub r9, rcx
    r9 = t281;

    // 0x1420c2cef: sub r8, rcx
    r8 = t282;

    // 0x1420c2cf2: imul rdi, rax
    rdi = t283;

    // 0x1420c2cf6: add rdx, rdi
    rdx = t284;

    // 0x1420c2cf9: sub r9, rdi
    r9 = t285;

    // 0x1420c2cfc: sub r8, rdi
    r8 = t286;

    // 0x1420c2cff: mov rcx, r9
    rcx = v8213;

    // 0x1420c2d06: add rdx, rcx
    rdx = v8205;

    // 0x1420c2d09: mov rdi, r8
    rdi = v8221;

    // 0x1420c2d0c: sub rdi, rcx
    rdi = v8243;

    // 0x1420c2d0f: sub r9, rcx
    r9 = v8213;

    // 0x1420c2d17: add rdx, rdi
    rdx = v8235;

    // 0x1420c2d1a: mov rcx, r9
    rcx = v8253;

    // 0x1420c2d1d: sub rcx, rdi
    rcx = v8273;

    // 0x1420c2d25: add rcx, rdx
    rcx = v8265;

    // 0x1420c2d36: mov r10, qword ptr [rbp - 0x88]
    r10 = v6254;

    // 0x1420c2d51: add r9, qword ptr [rbp - 0xe0]
    r9 = t287;

    // 0x1420c2d77: sub r10, r8
    r10 = v8308;

    // 0x1420c2d7a: add r9, r10
    r9 = t288;

    // 0x1420c2d7d: imul r9, rax
    r9 = t289;

    // 0x1420c2d81: mov r13, qword ptr [rbp - 0x90]
    r13 = v2816;

    // 0x1420c2d99: mov r12, r13
    r12 = v8379;

    // 0x1420c2da5: mov rdi, r14
    rdi = v8347;

    // 0x1420c2dc4: mov rdx, r13
    rdx = v8379;

    // 0x1420c2dd6: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1420c2dda: mov rcx, qword ptr [rbp - 8]
    rcx = v6315;

    // 0x1420c2de2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6560;

    // 0x1420c2deb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7150;

    // 0x1420c2df4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7330;

    // 0x1420c2e0d: mov rax, qword ptr [rbp - 0x20]
    rax = v8287;

    // 0x1420c2e3b: add r8, r9
    r8 = v8375;

    // 0x1420c2e3e: sub r15, r8
    r15 = t290;

    // 0x1420c2e4b: add rcx, r15
    rcx = t291;

    // 0x1420c2e52: add rcx, rax
    rcx = t292;

    // 0x1420c2e55: add r10, qword ptr [rbp - 0xd8]
    r10 = t293;

    // 0x1420c2e5c: sub r10, r9
    r10 = t294;

    // 0x1420c2e5f: mov r11, qword ptr [rbp - 0x40]
    r11 = v5897;

    // 0x1420c2e67: sub r10, rcx
    r10 = v8708;

    // 0x1420c2e74: add rax, r10
    rax = t295;

    // 0x1420c2e77: add rcx, r8
    rcx = v8659;

    // 0x1420c2e84: add rdx, rcx
    rdx = t296;

    // 0x1420c2e87: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6129;

    // 0x1420c2e8f: add rdx, rax
    rdx = v8750;

    // 0x1420c2eb5: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5040;

    // 0x1420c2ebc: imul rax, rdi
    rax = t297;

    // 0x1420c2ec0: add rax, r13
    rax = t298;

    // 0x1420c2ec3: mov rdx, r13
    rdx = v8379;

    // 0x1420c2ec6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4923;

    // 0x1420c2ecd: sub rdx, rsi
    rdx = t299;

    // 0x1420c2ed0: add rcx, rdx
    rcx = t300;

    // 0x1420c2ed3: add rsi, qword ptr [rbp - 0x88]
    rsi = t301;

    // 0x1420c2ee4: add rdx, rsi
    rdx = t302;

    // 0x1420c2eeb: add rdx, rcx
    rdx = v8839;

    // 0x1420c2f00: imul rcx, rdi
    rcx = t303;

    // 0x1420c2f0e: lea rsi, [rcx + rdx]
    rsi = t304;

    // 0x1420c2f17: sub rcx, rsi
    rcx = v8872;

    // 0x1420c2f24: add rdi, rcx
    rdi = t305;

    // 0x1420c2f27: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8894;

    // 0x1420c2f2c: sub rcx, rdi
    rcx = t306;

    // 0x1420c2f2f: lea r8, [rcx + rdx]
    r8 = t307;

    // 0x1420c2f33: imul r8, qword ptr [rbp - 0x30]
    r8 = t308;

    // 0x1420c2f38: sub rcx, r8
    rcx = t309;

    // 0x1420c2f45: add r9, rcx
    r9 = t310;

    // 0x1420c2f4d: sub rcx, r9
    rcx = v8920;

    // 0x1420c2f5a: add r10, rcx
    r10 = t311;

    // 0x1420c2f61: sub rcx, r10
    rcx = v8942;

    // 0x1420c2f64: add rcx, rdx
    rcx = t312;

    // 0x1420c2f6b: add rax, rsi
    rax = v8801;

    // 0x1420c2f6e: add rax, rdi
    rax = t313;

    // 0x1420c2f71: add rax, r8
    rax = t314;

    // 0x1420c2f74: add rax, r9
    rax = v9000;

    // 0x1420c2f77: add rax, r10
    rax = v9008;

    // 0x1420c2f7a: add rax, rcx
    rax = v9016;

    // 0x1420c2f87: add rcx, rax
    rcx = t315;

    // 0x1420c2f8a: add rcx, qword ptr [rbp - 8]
    rcx = t316;

    // 0x1420c2f95: pop rbp
    rbp = v2057;

    // 0x1403ad909: mov rsp, r12
    rsp = v8521;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8536;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8549;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8562;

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
    r9 = v7777;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7921;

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
    rdx = v8597;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ad919: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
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
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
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
    *(uint8_t*)0x7fff001fee97 = t331;
    *(uint8_t*)0x7fff001fee96 = t332;
    *(uint8_t*)0x7fff001fee95 = t333;
    *(uint8_t*)0x7fff001fee94 = t334;
    *(uint8_t*)0x7fff001fee93 = t335;
    *(uint8_t*)0x7fff001fee92 = t336;
    *(uint8_t*)0x7fff001fee91 = t337;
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
    *(uint8_t*)0x7fff001feecf = t338;
    *(uint8_t*)0x7fff001feece = t339;
    *(uint8_t*)0x7fff001feecd = t340;
    *(uint8_t*)0x7fff001feecc = t341;
    *(uint8_t*)0x7fff001feecb = t342;
    *(uint8_t*)0x7fff001feeca = t343;
    *(uint8_t*)0x7fff001feec9 = t344;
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
    *(uint8_t*)0x7fff001fee27 = t345;
    *(uint8_t*)0x7fff001fee26 = t346;
    *(uint8_t*)0x7fff001fee25 = t347;
    *(uint8_t*)0x7fff001fee24 = t348;
    *(uint8_t*)0x7fff001fee23 = t349;
    *(uint8_t*)0x7fff001fee22 = t350;
    *(uint8_t*)0x7fff001fee21 = t351;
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
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t359;
    *(uint8_t*)0x7fff001fef3e = t360;
    *(uint8_t*)0x7fff001fef3d = t361;
    *(uint8_t*)0x7fff001fef3c = t362;
    *(uint8_t*)0x7fff001fef3b = t363;
    *(uint8_t*)0x7fff001fef3a = t364;
    *(uint8_t*)0x7fff001fef39 = t365;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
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
    *(uint8_t*)0x7fff001fef67 = t373;
    *(uint8_t*)0x7fff001fef66 = t374;
    *(uint8_t*)0x7fff001fef65 = t375;
    *(uint8_t*)0x7fff001fef64 = t376;
    *(uint8_t*)0x7fff001fef63 = t377;
    *(uint8_t*)0x7fff001fef62 = t378;
    *(uint8_t*)0x7fff001fef61 = t379;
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
    *(uint8_t*)0x7fff001fef97 = t380;
    *(uint8_t*)0x7fff001fef96 = t381;
    *(uint8_t*)0x7fff001fef95 = t382;
    *(uint8_t*)0x7fff001fef94 = t383;
    *(uint8_t*)0x7fff001fef93 = t384;
    *(uint8_t*)0x7fff001fef92 = t385;
    *(uint8_t*)0x7fff001fef91 = t386;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t387;
    *(uint8_t*)0x7fff001fef9e = t388;
    *(uint8_t*)0x7fff001fef9d = t389;
    *(uint8_t*)0x7fff001fef9c = t390;
    *(uint8_t*)0x7fff001fef9b = t391;
    *(uint8_t*)0x7fff001fef9a = t392;
    *(uint8_t*)0x7fff001fef99 = t393;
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
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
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

    // 0x1404494c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001f13a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001f148: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14001f15d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420c1ce0: push rbp
    *(uint8_t*)0x7fff001fee37 = t373;
    *(uint8_t*)0x7fff001fee36 = t374;
    *(uint8_t*)0x7fff001fee35 = t375;
    *(uint8_t*)0x7fff001fee34 = t376;
    *(uint8_t*)0x7fff001fee33 = t377;
    *(uint8_t*)0x7fff001fee32 = t378;
    *(uint8_t*)0x7fff001fee31 = t379;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420c1ceb: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1420c1d07: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xef;
    *(uint8_t*)0x7fff001fede6 = 0x8e;
    *(uint8_t*)0x7fff001fede5 = 0xa0;
    *(uint8_t*)0x7fff001fede4 = 0x6f;
    *(uint8_t*)0x7fff001fede3 = 0xe3;
    *(uint8_t*)0x7fff001fede2 = 0xe1;
    *(uint8_t*)0x7fff001fede1 = 0x59;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x1420c1d15: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9741157e898ab1d;

    // 0x1420c1d29: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf9741157e898ab1e;

    // 0x1420c1d4a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2816;

    // 0x1420c1dcf: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3029;

    // 0x1420c1e02: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x1420c1e13: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3120;

    // 0x1420c1e5b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xa;
    *(uint8_t*)0x7fff001fed36 = 0x83;
    *(uint8_t*)0x7fff001fed35 = 0x64;
    *(uint8_t*)0x7fff001fed34 = 0x10;
    *(uint8_t*)0x7fff001fed33 = 0x4e;
    *(uint8_t*)0x7fff001fed32 = 0x9b;
    *(uint8_t*)0x7fff001fed31 = 0xc0;
    *(uint64_t*)0x7fff001fed30 = v3214;

    // 0x1420c1ed1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3279;

    // 0x1420c1ef3: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3376;

    // 0x1420c1f78: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1420c1fab: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3526;

    // 0x1420c1fc0: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3626;

    // 0x1420c1fcb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x1420c1fcf: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3641;

    // 0x1420c2014: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1003758b44299b5a;

    // 0x1420c2021: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3757;

    // 0x1420c2039: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e2ea69d88a19972;

    // 0x1420c2042: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3798;

    // 0x1420c20b3: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x8d;
    *(uint8_t*)0x7fff001fed1e = 0x70;
    *(uint8_t*)0x7fff001fed1d = 0xe2;
    *(uint8_t*)0x7fff001fed1c = 0xe7;
    *(uint8_t*)0x7fff001fed1b = 0x2e;
    *(uint8_t*)0x7fff001fed1a = 0x9b;
    *(uint8_t*)0x7fff001fed19 = 0x16;
    *(uint64_t*)0x7fff001fed18 = v3939;

    // 0x1420c20d3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3960;

    // 0x1420c211a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4050;

    // 0x1420c2164: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c219e: cmp r13, rsi
    *(bytes<0>*)<sym> = v4026;

    // 0x1420c21a5: cmp rdx, rsi
    *(bytes<0>*)<sym> = v4079;

    // 0x1420c21c4: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x89e5f;

    // 0x1420c21fd: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c220d: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420c2218: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x5a31d1;

    // 0x1420c223a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x3b;
    *(uint8_t*)0x7fff001fed2e = 0x2b;
    *(uint8_t*)0x7fff001fed2d = 0xad;
    *(uint8_t*)0x7fff001fed2c = 0x18;
    *(uint8_t*)0x7fff001fed2b = 0xe8;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0x9e;
    *(uint64_t*)0x7fff001fed28 = v4530;

    // 0x1420c22a6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x3b;
    *(uint8_t*)0x7fff001fed4e = 0x2b;
    *(uint8_t*)0x7fff001fed4d = 0xad;
    *(uint8_t*)0x7fff001fed4c = 0x18;
    *(uint8_t*)0x7fff001fed4b = 0xe8;
    *(uint8_t*)0x7fff001fed4a = 0x88;
    *(uint8_t*)0x7fff001fed49 = 0x9e;
    *(uint64_t*)0x7fff001fed48 = v4645;

    // 0x1420c2363: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t401;
    *(uint8_t*)0x7fff001fedb6 = t402;
    *(uint8_t*)0x7fff001fedb5 = t403;
    *(uint8_t*)0x7fff001fedb4 = t404;
    *(uint8_t*)0x7fff001fedb3 = t405;
    *(uint8_t*)0x7fff001fedb2 = t406;
    *(uint8_t*)0x7fff001fedb1 = t407;
    *(uint64_t*)0x7fff001fedb0 = v4672;

    // 0x1420c239c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v4923;

    // 0x1420c23f1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x1420c23fc: and ecx, eax
    *(bytes<0>*)<sym> = t416;

    // 0x1420c2401: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v5040;

    // 0x1420c243c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x57;
    *(uint8_t*)0x7fff001fed3e = 0x97;
    *(uint8_t*)0x7fff001fed3d = 0xd9;
    *(uint8_t*)0x7fff001fed3c = 0x82;
    *(uint8_t*)0x7fff001fed3b = 0xdb;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0x6;
    *(uint64_t*)0x7fff001fed38 = v5113;

    // 0x1420c2527: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t424;
    *(uint8_t*)0x7fff001fed7e = t425;
    *(uint8_t*)0x7fff001fed7d = t426;
    *(uint8_t*)0x7fff001fed7c = t427;
    *(uint8_t*)0x7fff001fed7b = t428;
    *(uint8_t*)0x7fff001fed7a = t429;
    *(uint8_t*)0x7fff001fed79 = t430;
    *(uint64_t*)0x7fff001fed78 = v5284;

    // 0x1420c2563: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5447;

    // 0x1420c25a8: and esi, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x1420c25ae: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t432;
    *(uint8_t*)0x7fff001fee06 = t433;
    *(uint8_t*)0x7fff001fee05 = t434;
    *(uint8_t*)0x7fff001fee04 = t435;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v5538;

    // 0x1420c25bc: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t439;
    *(uint8_t*)0x7fff001fed56 = t440;
    *(uint8_t*)0x7fff001fed55 = t441;
    *(uint8_t*)0x7fff001fed54 = t442;
    *(uint8_t*)0x7fff001fed53 = t443;
    *(uint8_t*)0x7fff001fed52 = t444;
    *(uint8_t*)0x7fff001fed51 = t445;
    *(uint64_t*)0x7fff001fed50 = v5569;

    // 0x1420c2606: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t446;
    *(uint8_t*)0x7fff001fee2e = t447;
    *(uint8_t*)0x7fff001fee2d = t448;
    *(uint8_t*)0x7fff001fee2c = t449;
    *(uint8_t*)0x7fff001fee2b = t450;
    *(uint8_t*)0x7fff001fee2a = t451;
    *(uint8_t*)0x7fff001fee29 = t452;
    *(uint64_t*)0x7fff001fee28 = v5659;

    // 0x1420c2625: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x9b;
    *(uint8_t*)0x7fff001fed46 = 0x6f;
    *(uint8_t*)0x7fff001fed45 = 0x48;
    *(uint8_t*)0x7fff001fed44 = 0x7e;
    *(uint8_t*)0x7fff001fed43 = 0xf4;
    *(uint8_t*)0x7fff001fed42 = 0xb0;
    *(uint8_t*)0x7fff001fed41 = 0x92;
    *(uint64_t*)0x7fff001fed40 = v5701;

    // 0x1420c2638: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5730;

    // 0x1420c26c7: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5897;

    // 0x1420c26da: cmp rsi, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x1420c271d: cmp r15, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x1420c2734: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t455;
    *(uint8_t*)0x7fff001fed66 = t456;
    *(uint8_t*)0x7fff001fed65 = t457;
    *(uint8_t*)0x7fff001fed64 = t458;
    *(uint8_t*)0x7fff001fed63 = t459;
    *(uint8_t*)0x7fff001fed62 = t460;
    *(uint8_t*)0x7fff001fed61 = t461;
    *(uint64_t*)0x7fff001fed60 = v5781;

    // 0x1420c2767: cmp r12, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x1420c2772: and ecx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1420c27a8: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t464;
    *(uint8_t*)0x7fff001fed5e = t465;
    *(uint8_t*)0x7fff001fed5d = t466;
    *(uint8_t*)0x7fff001fed5c = t467;
    *(uint8_t*)0x7fff001fed5b = t468;
    *(uint8_t*)0x7fff001fed5a = t469;
    *(uint8_t*)0x7fff001fed59 = t470;
    *(uint64_t*)0x7fff001fed58 = v6182;

    // 0x1420c27d5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8;
    *(uint8_t*)0x7fff001fedae = 0x42;
    *(uint8_t*)0x7fff001fedad = 0x47;
    *(uint8_t*)0x7fff001fedac = 0x45;
    *(uint8_t*)0x7fff001fedab = 0x5d;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0xd8;
    *(uint64_t*)0x7fff001feda8 = v6254;

    // 0x1420c2800: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t471;
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2d = t473;
    *(uint8_t*)0x7fff001fee2c = t474;
    *(uint8_t*)0x7fff001fee2b = t475;
    *(uint8_t*)0x7fff001fee2a = t476;
    *(uint8_t*)0x7fff001fee29 = t477;
    *(uint64_t*)0x7fff001fee28 = v6315;

    // 0x1420c283a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t478;
    *(uint8_t*)0x7fff001fed96 = t479;
    *(uint8_t*)0x7fff001fed95 = t480;
    *(uint8_t*)0x7fff001fed94 = t481;
    *(uint8_t*)0x7fff001fed93 = t482;
    *(uint8_t*)0x7fff001fed92 = t483;
    *(uint8_t*)0x7fff001fed91 = t484;
    *(uint64_t*)0x7fff001fed90 = v6401;

    // 0x1420c2848: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t485;
    *(uint8_t*)0x7fff001fed76 = t486;
    *(uint8_t*)0x7fff001fed75 = t487;
    *(uint8_t*)0x7fff001fed74 = t488;
    *(uint8_t*)0x7fff001fed73 = t489;
    *(uint8_t*)0x7fff001fed72 = t490;
    *(uint8_t*)0x7fff001fed71 = t491;
    *(uint64_t*)0x7fff001fed70 = v6414;

    // 0x1420c2856: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t492;
    *(uint8_t*)0x7fff001fed86 = t493;
    *(uint8_t*)0x7fff001fed85 = t494;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint8_t*)0x7fff001fed83 = t496;
    *(uint8_t*)0x7fff001fed82 = t497;
    *(uint8_t*)0x7fff001fed81 = t498;
    *(uint64_t*)0x7fff001fed80 = v6427;

    // 0x1420c286c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6444;

    // 0x1420c289a: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6527;

    // 0x1420c28a1: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6129;

    // 0x1420c28ac: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t499;
    *(uint8_t*)0x7fff001fedce = t500;
    *(uint8_t*)0x7fff001fedcd = t501;
    *(uint8_t*)0x7fff001fedcc = t502;
    *(uint8_t*)0x7fff001fedcb = t503;
    *(uint8_t*)0x7fff001fedca = t504;
    *(uint8_t*)0x7fff001fedc9 = t505;
    *(uint64_t*)0x7fff001fedc8 = v6560;

    // 0x1420c28c6: mov ecx, r13d
    *(bytes<0>*)<sym> = t506;

    // 0x1420c28d0: and ecx, r12d
    *(bytes<0>*)<sym> = t507;

    // 0x1420c28d3: add ecx, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x1420c28d5: lea r8d, [r12 + r13]
    *(bytes<0>*)<sym> = t509;

    // 0x1420c28dc: sub r8d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1420c28ed: and ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1420c28fb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6677;

    // 0x1420c2905: mov eax, r12d
    *(bytes<0>*)<sym> = t512;

    // 0x1420c2908: and eax, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x1420c290b: and esi, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x1420c290e: and r8d, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x1420c2922: lea r11d, [rbx + r15]
    *(bytes<0>*)<sym> = t516;

    // 0x1420c2926: and r15d, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x1420c292b: cmp eax, esi
    *(bytes<0>*)<sym> = t518;

    // 0x1420c2933: cmp r8d, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1420c293a: add r11d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1420c2940: sub r11d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1420c2943: sub r11d, r13d
    *(bytes<0>*)<sym> = t522;

    // 0x1420c295e: and eax, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1420c2961: and esi, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x1420c2964: and edi, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x1420c2975: cmp r15d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1420c297c: add ebx, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1420c2981: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = t528;

    // 0x1420c298b: and r15d, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1420c298e: or r15d, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x1420c2993: cmp edi, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1420c29a4: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6969;

    // 0x1420c29ab: add ecx, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x1420c29ae: neg ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1420c29b2: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t534;

    // 0x1420c29bc: and esi, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x1420c29bf: or esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1420c29c1: add esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x1420c29c3: add r14d, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x1420c29c6: add r14d, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x1420c29c9: sub r14d, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1420c2a1b: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t541;
    *(uint8_t*)0x7fff001fedbe = t542;
    *(uint8_t*)0x7fff001fedbd = t543;
    *(uint8_t*)0x7fff001fedbc = t544;
    *(uint8_t*)0x7fff001fedbb = t545;
    *(uint8_t*)0x7fff001fedba = t546;
    *(uint8_t*)0x7fff001fedb9 = t547;
    *(uint64_t*)0x7fff001fedb8 = v7150;

    // 0x1420c2a55: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xeb;
    *(uint8_t*)0x7fff001fedc6 = 0xeb;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xa4;
    *(uint8_t*)0x7fff001fedc3 = 0x1b;
    *(uint8_t*)0x7fff001fedc2 = 0x7;
    *(uint8_t*)0x7fff001fedc1 = 0xa5;
    *(uint64_t*)0x7fff001fedc0 = v7231;

    // 0x1420c2a9a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t548;
    *(uint8_t*)0x7fff001fee0e = t549;
    *(uint8_t*)0x7fff001fee0d = t550;
    *(uint8_t*)0x7fff001fee0c = t551;
    *(uint8_t*)0x7fff001fee0b = t552;
    *(uint8_t*)0x7fff001fee0a = t553;
    *(uint8_t*)0x7fff001fee09 = t554;
    *(uint64_t*)0x7fff001fee08 = v7330;

    // 0x1420c2aaf: or eax, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x1420c2ab2: lea r11d, [r8 + r13]
    *(bytes<0>*)<sym> = t555;

    // 0x1420c2ac6: and ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1420c2ade: lea r12d, [r10 + r14]
    *(bytes<0>*)<sym> = t557;

    // 0x1420c2ae2: or r10d, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x1420c2ae8: cmp eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1420c2af0: cmp r11d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1420c2af6: add r12d, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x1420c2afc: sub r12d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x1420c2aff: sub r12d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1420c2b11: and edi, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1420c2b13: and ecx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1420c2b20: or r12d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x1420c2b25: cmp esi, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1420c2b42: mov qword ptr [rsi + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x3b;
    *(uint8_t*)0x7fff001ff00e = 0x2b;
    *(uint8_t*)0x7fff001ff00d = 0xad;
    *(uint8_t*)0x7fff001ff00c = 0x18;
    *(uint8_t*)0x7fff001ff00b = 0xe8;
    *(uint8_t*)0x7fff001ff00a = 0x88;
    *(uint8_t*)0x7fff001ff009 = 0x9e;
    *(uint64_t*)0x7fff001ff008 = v7582;

    // 0x1420c2b46: add r14d, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x1420c2b4b: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t567;

    // 0x1420c2b56: and esi, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x1420c2b59: or esi, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1420c2b5d: cmp ecx, edi
    *(bytes<0>*)<sym> = t570;

    // 0x1420c2b62: add r10d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1420c2b65: neg r10d
    *(bytes<0>*)<sym> = t572;

    // 0x1420c2b6a: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t573;

    // 0x1420c2b74: and ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1420c2b76: or ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1420c2b78: add ecx, r12d
    *(bytes<0>*)<sym> = t576;

    // 0x1420c2b7b: add r13d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x1420c2b7e: add r13d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x1420c2b81: sub r13d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x1420c2c2d: mov ecx, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1420c2c30: and ecx, 0x2a6f8cbe
    *(bytes<0>*)<sym> = t580;

    // 0x1420c2c36: add ecx, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1420c2c64: and r14d, 0x1686775b
    *(bytes<0>*)<sym> = t582;

    // 0x1420c2c6b: cmp rdi, rdx
    *(bytes<0>*)<sym> = t583;

    // 0x1420c2c6e: adc ecx, 0
    *(bytes<0>*)<sym> = t584;

    // 0x1420c2c74: cmp rdi, rsi
    *(bytes<0>*)<sym> = t585;

    // 0x1420c2c77: sbb ecx, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x1420c2c7a: add ecx, 0xb433bad
    *(bytes<0>*)<sym> = t587;

    // 0x1420c2d28: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t588;
    *(uint8_t*)0x7fff001fee16 = t589;
    *(uint8_t*)0x7fff001fee15 = t590;
    *(uint8_t*)0x7fff001fee14 = t591;
    *(uint8_t*)0x7fff001fee13 = t592;
    *(uint8_t*)0x7fff001fee12 = t593;
    *(uint8_t*)0x7fff001fee11 = t594;
    *(uint64_t*)0x7fff001fee10 = v8287;

    // 0x1420c2dae: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xffd0abe8;

    // 0x1420c2dd4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfff5d107;

    // 0x1420c2dde: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t595;
    *(uint8_t*)0x7fff001fee46 = t596;
    *(uint8_t*)0x7fff001fee45 = t597;
    *(uint8_t*)0x7fff001fee44 = t598;
    *(uint8_t*)0x7fff001fee43 = t599;
    *(uint8_t*)0x7fff001fee42 = t600;
    *(uint8_t*)0x7fff001fee41 = t601;
    *(uint64_t*)0x7fff001fee40 = v8523;

    // 0x1420c2de6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v8536;

    // 0x1420c2def: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v8549;

    // 0x1420c2df8: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t616;
    *(uint8_t*)0x7fff001fee96 = t617;
    *(uint8_t*)0x7fff001fee95 = t618;
    *(uint8_t*)0x7fff001fee94 = t619;
    *(uint8_t*)0x7fff001fee93 = t620;
    *(uint8_t*)0x7fff001fee92 = t621;
    *(uint8_t*)0x7fff001fee91 = t622;
    *(uint64_t*)0x7fff001fee90 = v8562;

    // 0x1420c2dfd: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v7777;

    // 0x1420c2e05: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t630;
    *(uint8_t*)0x7fff001fef36 = t631;
    *(uint8_t*)0x7fff001fef35 = t632;
    *(uint8_t*)0x7fff001fef34 = t633;
    *(uint8_t*)0x7fff001fef33 = t634;
    *(uint8_t*)0x7fff001fef32 = t635;
    *(uint8_t*)0x7fff001fef31 = t636;
    *(uint64_t*)0x7fff001fef30 = v7921;

    // 0x1420c2e11: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v8597;

    // 0x1420c2e1e: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0xa2ef9;

    // 0x1420c2e92: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8764;

    // 0x1420c2eee: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v8851;

    // 0x1403ad90c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad911;

    // 0x1403ad919: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad91d;

    // 0x3b2bad18e8889e5f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t658;
    *(uint8_t*)0x3b2bad18e8889e5f = t658;

    // 0x3b2bad18e8889e61: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t659;
    *(uint8_t*)0x3b2bad18e8889e5f = t659;

    // 0x3b2bad18e8889e63: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t660;
    *(uint8_t*)0x3b2bad18e8889e5f = t660;

    // 0x3b2bad18e8889e65: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t661;
    *(uint8_t*)0x3b2bad18e8889e5f = t661;

    // 0x3b2bad18e8889e67: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t662;
    *(uint8_t*)0x3b2bad18e8889e5f = t662;

    // 0x3b2bad18e8889e69: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t663;
    *(uint8_t*)0x3b2bad18e8889e5f = t663;

    // 0x3b2bad18e8889e6b: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t664;
    *(uint8_t*)0x3b2bad18e8889e5f = t664;

    // 0x3b2bad18e8889e6d: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t665;
    *(uint8_t*)0x3b2bad18e8889e5f = t665;

    // 0x3b2bad18e8889e6f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t666;
    *(uint8_t*)0x3b2bad18e8889e5f = t666;

    // 0x3b2bad18e8889e71: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t667;
    *(uint8_t*)0x3b2bad18e8889e5f = t667;

    // 0x3b2bad18e8889e73: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t668;
    *(uint8_t*)0x3b2bad18e8889e5f = t668;

    // 0x3b2bad18e8889e75: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t669;
    *(uint8_t*)0x3b2bad18e8889e5f = t669;

    // 0x3b2bad18e8889e77: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t670;
    *(uint8_t*)0x3b2bad18e8889e5f = t670;

    // 0x3b2bad18e8889e79: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t671;
    *(uint8_t*)0x3b2bad18e8889e5f = t671;

    // 0x3b2bad18e8889e7b: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t672;
    *(uint8_t*)0x3b2bad18e8889e5f = t672;

    // 0x3b2bad18e8889e7d: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t673;
    *(uint8_t*)0x3b2bad18e8889e5f = t673;

    // 0x3b2bad18e8889e7f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t674;
    *(uint8_t*)0x3b2bad18e8889e5f = t674;

    // 0x3b2bad18e8889e81: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t675;
    *(uint8_t*)0x3b2bad18e8889e5f = t675;

    // 0x3b2bad18e8889e83: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t676;
    *(uint8_t*)0x3b2bad18e8889e5f = t676;

    // 0x3b2bad18e8889e85: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t677;
    *(uint8_t*)0x3b2bad18e8889e5f = t677;

    // 0x3b2bad18e8889e87: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t678;
    *(uint8_t*)0x3b2bad18e8889e5f = t678;

    // 0x3b2bad18e8889e89: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t679;
    *(uint8_t*)0x3b2bad18e8889e5f = t679;

    // 0x3b2bad18e8889e8b: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t680;
    *(uint8_t*)0x3b2bad18e8889e5f = t680;

    // 0x3b2bad18e8889e8d: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t681;
    *(uint8_t*)0x3b2bad18e8889e5f = t681;

    // 0x3b2bad18e8889e8f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t682;
    *(uint8_t*)0x3b2bad18e8889e5f = t682;

    // 0x3b2bad18e8889e91: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t683;
    *(uint8_t*)0x3b2bad18e8889e5f = t683;

    // 0x3b2bad18e8889e93: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t684;
    *(uint8_t*)0x3b2bad18e8889e5f = t684;

    // 0x3b2bad18e8889e95: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t685;
    *(uint8_t*)0x3b2bad18e8889e5f = t685;

    // 0x3b2bad18e8889e97: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t686;
    *(uint8_t*)0x3b2bad18e8889e5f = t686;

    // 0x3b2bad18e8889e99: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t687;
    *(uint8_t*)0x3b2bad18e8889e5f = t687;

    // 0x3b2bad18e8889e9b: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t688;
    *(uint8_t*)0x3b2bad18e8889e5f = t688;

    // 0x3b2bad18e8889e9d: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t689;
    *(uint8_t*)0x3b2bad18e8889e5f = t689;

    // 0x3b2bad18e8889e9f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t690;
    *(uint8_t*)0x3b2bad18e8889e5f = t690;

    // 0x3b2bad18e8889ea1: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t691;
    *(uint8_t*)0x3b2bad18e8889e5f = t691;

    // 0x3b2bad18e8889ea3: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t692;
    *(uint8_t*)0x3b2bad18e8889e5f = t692;

    // 0x3b2bad18e8889ea5: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t693;
    *(uint8_t*)0x3b2bad18e8889e5f = t693;

    // 0x3b2bad18e8889ea7: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t694;
    *(uint8_t*)0x3b2bad18e8889e5f = t694;

    // 0x3b2bad18e8889ea9: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t695;
    *(uint8_t*)0x3b2bad18e8889e5f = t695;

    // 0x3b2bad18e8889eab: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t696;
    *(uint8_t*)0x3b2bad18e8889e5f = t696;

    // 0x3b2bad18e8889ead: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t697;
    *(uint8_t*)0x3b2bad18e8889e5f = t697;

    // 0x3b2bad18e8889eaf: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t698;
    *(uint8_t*)0x3b2bad18e8889e5f = t698;

    // 0x3b2bad18e8889eb1: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t699;
    *(uint8_t*)0x3b2bad18e8889e5f = t699;

    // 0x3b2bad18e8889eb3: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = t700;
    *(uint8_t*)0x3b2bad18e8889e5f = t700;
```
