# Devirtualized pseudocode — chain bdll_1803a7e80

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7e80` |
| seed | `0x92b5a35ef7867119` |
| insns_emulated | `1414` |
| expected_insns | `1353` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ecbd3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1232 |
| raw mem_writes | 1740 |
| stmts after lifting | 2972 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 469 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff3b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2968 ^ v2966)
    t2 = (v2970 * v2966)
    t3 = (v2981 >> 0x3c)
    t4 = (v2990 >> 0x20)
    t5 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
    t6 = (v2999 ^ v2977)
    t7 = (v3016 * v2966)
    t8 = (v3029 ^ v3027)
    t9 = (v3031 * v3027)
   t10 = (v3042 >> 0x3c)
   t11 = (v3051 >> 0x20)
   t12 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
   t13 = (v3060 ^ v3038)
   t14 = (v3067 * v3027)
   t15 = (v3023 ^ v3074)
   t16 = (v3085 + v3078)
   t17 = (v3097 ^ v3095)
   t18 = (v3099 * v3095)
   t19 = (v3110 >> 0x3c)
   t20 = (v3119 >> 0x20)
   t21 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t22 = (v3128 ^ v3106)
   t23 = (v3135 * v3095)
   t24 = (v3142 ^ v3074)
   t25 = (v3155 ^ v3153)
   t26 = (v3157 * v3153)
   t27 = (v3168 >> 0x3c)
   t28 = (v3177 >> 0x20)
   t29 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t30 = (v3193 ^ v3146)
   t31 = (v3186 ^ v3164)
   t32 = (v3202 * v3153)
   t33 = (v3209 ^ v3074)
   t34 = (v3220 ^ v3213)
   t35 = (v3222 | v3195)
   t36 = concat(0x0, ((v3268 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3272)
   t38 = (v3274 * v3272)
   t39 = (v3285 >> 0x3c)
   t40 = (v3294 >> 0x20)
   t41 = (v3296 >> (zext<64>(extract<7:0>(v3287)) & 0x3f))
   t42 = (v3303 ^ v3281)
   t43 = (v3310 * v3272)
   t44 = (v3317 ^ v3074)
   t45 = concat(0x0, ((v3343 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3427)
   t47 = (v3428 * v3087)
   t48 = (v3637 - v3479)
   t49 = (v3810 - v3479)
   t50 = (v3827 - v3647)
   t51 = (v3843 + v3835)
   t52 = (v3647 + v3853)
   t53 = (v3855 + v3479)
   t54 = (v3871 + v3863)
   t55 = -(v3893)
   t56 = (v3910 + v3893)
   t57 = -(v3944)
   t58 = (v3954 + v3944)
   t59 = (v4095 - v3479)
   t60 = (v4113 + v4105)
   t61 = (v3479 + v4125)
   t62 = (v4137 + v4133)
   t63 = (v3885 + v4074)
   t64 = (v4211 + v4201)
   t65 = (v2673 + v4239)
   t66 = zext<?>(v4325)
   t67 = zext<?>(v4446)
   t68 = zext<?>(v4477)
   t69 = zext<?>(v4568)
   t70 = zext<?>(v4659)
   t71 = zext<?>(v4690)
   t72 = zext<?>(v4721)
   t73 = zext<?>(v4782)
   t74 = zext<?>(v4813)
   t75 = zext<?>(v4934)
   t76 = zext<?>(v5025)
   t77 = (v4245 + v4239)
   t78 = (v5048 & 0xfffffffffffffff0)
   t79 = (v5059 - 0x8)
   t80 = (v5078 + v5076)
   t81 = (v5099 + v5076)
   t82 = (v5080 + 0x17fffb669)
   t83 = (v5128 + v5120)
   t84 = (v5066 - 0x8)
   t85 = (v5140 - 0x108)
   t86 = (v5220 ^ v5218)
   t87 = concat(0x0, (((~(v5240) & ~(v5244)) == 1) ? 0x1 : 0x0))
   t88 = (0xffffffffffffffa0 + v5152)
   t89 = (v5263 - v5214)
   t90 = (v5265 - v5222)
   t91 = (v5292 + v5284)
   t92 = (v5294 * v5248)
   t93 = (v5222 + v5214)
   t94 = (v5319 + v5315)
   t95 = zext<?>(v5346)
   t96 = zext<?>(v5349)
   t97 = zext<?>(v5357)
   t98 = (v5481 ^ v5218)
   t99 = (v5483 + v5214)
  t100 = (v5503 - v5490)
  t101 = concat(0x0, (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0))
  t102 = (v5562 - v5261)
  t103 = (v5572 ^ v5218)
  t104 = (v5574 + v5564)
  t105 = (v5589 + v5581)
  t106 = (v5599 ^ v5218)
  t107 = (v5619 - v5261)
  t108 = (v5621 + v5431)
  t109 = (v5629 + v5601)
  t110 = (v5633 * v5560)
  t111 = concat(0x0, 0x0, 0x0, 0x0, v5475, v5476, v5477, v5478)
  t112 = (v5591 * v5560)
  t113 = (v5666 ^ v5664)
  t114 = (v5668 * v5664)
  t115 = (v5679 >> 0x3c)
  t116 = (v5688 >> 0x20)
  t117 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
  t118 = (v5697 ^ v5675)
  t119 = (v5713 ^ v5711)
  t120 = (v5715 * v5711)
  t121 = (v5726 >> 0x3c)
  t122 = (v5735 >> 0x20)
  t123 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t124 = (v5704 * v5664)
  t125 = (v5744 ^ v5722)
  t126 = (v5755 * v5711)
  t127 = (v5751 ^ v5762)
  t128 = (v5775 ^ v5773)
  t129 = (v5777 * v5773)
  t130 = (v5788 >> 0x3c)
  t131 = (v5797 >> 0x20)
  t132 = (v5799 >> (zext<64>(extract<7:0>(v5790)) & 0x3f))
  t133 = (v5813 ^ v5766)
  t134 = (v5806 ^ v5784)
  t135 = (v5822 * v5773)
  t136 = (v5829 ^ v5762)
  t137 = (v5840 ^ v5833)
  t138 = (v5842 | v5815)
  t139 = (v5858 ^ v5856)
  t140 = (v5860 * v5856)
  t141 = (v5871 >> 0x3c)
  t142 = (v5880 >> 0x20)
  t143 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t144 = (v5889 ^ v5867)
  t145 = (v5896 * v5856)
  t146 = (v5903 ^ v5762)
  t147 = (v5914 ^ v5907)
  t148 = (v5923 ^ v5218)
  t149 = (v5932 - v5925)
  t150 = (v5934 + v5942)
  t151 = (v5944 - v5631)
  t152 = (v5946 * v5246)
  t153 = (0xfffffffffffffef8 + v5152)
  t154 = (v5958 - v5631)
  t155 = (v5916 | v5849)
  t156 = concat(extract<63:8>(v5849), ((v5973 == 0) ? 0x1 : 0x0))
  t157 = -(v5977)
  t158 = (v5979 & v5987)
  t159 = (v5996 - v5662)
  t160 = (v5998 & v5987)
  t161 = (v6013 >> 0x29)
  t162 = zext<?>(v6030)
  t163 = zext<?>(v6047)
  t164 = zext<?>(v6056)
  t165 = zext<?>(v6065)
  t166 = zext<?>(v6073)
  t167 = (v5662 >> 0x3f)
  t168 = zext<?>(v6088)
  t169 = concat(extract<63:8>(v6089), (extract<7:0>(v6081) & extract<7:0>(v6073)))
  t170 = concat(extract<63:8>(v6089), ((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)))
  t171 = concat(extract<63:8>(v6089), (((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1))
  t172 = concat(extract<63:8>(v6089), ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0)))
  t173 = concat(extract<63:8>(v6081), (extract<7:0>(v6081) & ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0))))
  t174 = concat(extract<63:8>(v6081), ((extract<7:0>(v6081) & ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0))))
  t175 = zext<?>(v6134)
  t176 = (v5960 * v6135)
  t177 = (v5934 - v5954)
  t178 = (v6152 + v6148)
  t179 = (v5925 + v5631)
  t180 = (v6168 + v5954)
  t181 = (v6160 * v5560)
  t182 = (v6176 + v6184)
  t183 = (v6211 ^ v5218)
  t184 = (v6220 - v6213)
  t185 = (v6230 + v6222)
  t186 = concat(0x0, (((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x7b8087a0edb907, ((v6263 == 1) ? 0x1 : 0x0))
  t188 = concat(0x7b8087a0edb907, (((v6263 == 1) ? 0x1 : 0x0) | (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v6283)
  t190 = (v6284 * v6232)
  t191 = (v6213 + v6290)
  t192 = (v6292 + v6286)
  t193 = (v6334 - v6336)
  t194 = (v6346 ^ v5218)
  t195 = (v6348 + v6338)
  t196 = (v6363 + v6355)
  t197 = (v6365 * v6257)
  t198 = (v6377 ^ v5218)
  t199 = (v6379 + v6338)
  t200 = (v6386 - v6373)
  t201 = (v6402 + v6394)
  t202 = (v6412 ^ v5218)
  t203 = (v6421 + v6414)
  t204 = (v6373 + v6336)
  t205 = (v6404 * v5560)
  t206 = (v6454 - v6456)
  t207 = (v6458 * v5560)
  t208 = (v6466 + v6456)
  t209 = (v6489 ^ v5218)
  t210 = (v6491 + v6338)
  t211 = (v6506 + v6498)
  t212 = (v6508 * v6257)
  t213 = (v6520 ^ v5218)
  t214 = (v6522 + v6338)
  t215 = (v6529 - v6516)
  t216 = (v6545 + v6537)
  t217 = zext<?>(v6555)
  t218 = zext<?>(v6558)
  t219 = zext<?>(v6566)
  t220 = zext<?>(v6577)
  t221 = zext<?>(v6580)
  t222 = (v6516 + v6336)
  t223 = (v6547 * v5560)
  t224 = (v6581 - v6575)
  t225 = (v6600 * v5560)
  t226 = (v6608 + v6575)
  t227 = (v5621 + v6290)
  t228 = (v6631 + v5601)
  t229 = zext<?>(v6647)
  t230 = concat(extract<63:8>(v6648), (extract<7:0>(v5218) ^ 0xe3))
  t231 = concat(extract<63:8>(v6648), ((extract<7:0>(v5218) ^ 0xe3) + 0x42))
  t232 = (v6667 >> (zext<64>(((extract<7:0>(v5218) ^ 0xe3) + 0x42)) & 0x3f))
  t233 = (v6687 ^ v5218)
  t234 = (v6698 - v6689)
  t235 = (v6708 + v6700)
  t236 = (v6321 >> (zext<64>(((extract<7:0>(v5218) ^ 0xe3) + 0x42)) & 0x3f))
  t237 = (v6718 - v6669)
  t238 = (v6736 * v6135)
  t239 = (v6710 + v6744)
  t240 = (v6756 + v6689)
  t241 = (v6748 * v5560)
  t242 = (v6758 + v6766)
  t243 = (v5483 + v6338)
  t244 = (v6778 + v6786)
  t245 = (v6788 * v6257)
  t246 = (v6639 - v6796)
  t247 = (v6796 + v6808)
  t248 = (v6800 * v5560)
  t249 = (v6833 ^ v6696)
  t250 = (v6842 - v6808)
  t251 = (v6844 + v6835)
  t252 = (v6860 + v6852)
  t253 = (v6870 ^ v6696)
  t254 = (v6872 + v6338)
  t255 = (v6862 * v6257)
  t256 = (v6808 + v6898)
  t257 = (v6890 - v6898)
  t258 = (v6920 + v6912)
  t259 = zext<?>(v6930)
  t260 = zext<?>(v6933)
  t261 = zext<?>(v6941)
  t262 = zext<?>(v6952)
  t263 = (v6973 + v6786)
  t264 = (v6996 ^ v6994)
  t265 = (v6998 * v6994)
  t266 = (v7009 >> 0x3c)
  t267 = (v7018 >> 0x20)
  t268 = (v7020 >> (zext<64>(extract<7:0>(v7011)) & 0x3f))
  t269 = (v7036 ^ v7034)
  t270 = (v7040 * v7034)
  t271 = (v7051 >> 0x3c)
  t272 = (v7060 >> 0x20)
  t273 = (v7062 >> (zext<64>(extract<7:0>(v7053)) & 0x3f))
  t274 = (v7027 ^ v7005)
  t275 = (v7076 * v6994)
  t276 = (v7069 ^ v7047)
  t277 = (v7087 * v7034)
  t278 = (v7094 ^ v7083)
  t279 = (v7105 + v7098)
  t280 = (v7117 ^ v7115)
  t281 = (v7119 * v7115)
  t282 = (v7130 >> 0x3c)
  t283 = (v7139 >> 0x20)
  t284 = (v7141 >> (zext<64>(extract<7:0>(v7132)) & 0x3f))
  t285 = (v7148 ^ v7126)
  t286 = (v7155 * v7115)
  t287 = (v7162 ^ v7083)
  t288 = (v7173 ^ v7166)
  t289 = (v7184 ^ v7182)
  t290 = (v7186 * v7182)
  t291 = (v7197 >> 0x3c)
  t292 = (v7206 >> 0x20)
  t293 = (v7208 >> (zext<64>(extract<7:0>(v7199)) & 0x3f))
  t294 = (v7215 ^ v7193)
  t295 = (v7222 * v7182)
  t296 = (v7229 ^ v7083)
  t297 = (v7240 ^ v7233)
  t298 = (v6922 * v5560)
  t299 = (v7264 + v6960)
  t300 = (v7266 * v5560)
  t301 = (v7268 + v6975)
  t302 = (v7242 | v7175)
  t303 = concat(0x0, ((v7292 == 1) ? 0x1 : 0x0))
  t304 = (v7298 ^ v7296)
  t305 = (v7300 * v7296)
  t306 = (v7311 >> 0x3c)
  t307 = (v7320 >> 0x20)
  t308 = (v7322 >> (zext<64>(extract<7:0>(v7313)) & 0x3f))
  t309 = (v7329 ^ v7307)
  t310 = (v7347 * v7296)
  t311 = (v7354 ^ v7083)
  t312 = concat(0x0, ((v7380 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v7426)
  t314 = (v7427 * v7107)
  t315 = zext<?>(v7587)
  t316 = zext<?>(v7592)
  t317 = (v7611 - v7434)
  t318 = (v7613 + 0x44d58)
  t319 = (v7621 * v7593)
  t320 = (v7629 + v7434)
  t321 = (v7805 - v7812)
  t322 = (v7828 + v7820)
  t323 = (v7842 ^ v7838)
  t324 = (v7844 * v7838)
  t325 = (v7855 >> 0x3c)
  t326 = (v7864 >> 0x20)
  t327 = (v7866 >> (zext<64>(extract<7:0>(v7857)) & 0x3f))
  t328 = (v7873 ^ v7851)
  t329 = (v7892 * v7838)
  t330 = (v7903 ^ v7507)
  t331 = (v7905 * v7507)
  t332 = (v7916 >> 0x3c)
  t333 = (v7925 >> 0x20)
  t334 = (v7927 >> (zext<64>(extract<7:0>(v7918)) & 0x3f))
  t335 = (v7934 ^ v7912)
  t336 = (v7941 * v7507)
  t337 = (v7948 ^ v7899)
  t338 = (v7959 ^ v7952)
  t339 = (v7970 ^ v7968)
  t340 = (v7972 * v7968)
  t341 = (v7983 >> 0x3c)
  t342 = (v7992 >> 0x20)
  t343 = (v7994 >> (zext<64>(extract<7:0>(v7985)) & 0x3f))
  t344 = (v8001 ^ v7979)
  t345 = (v8008 * v7968)
  t346 = (v8015 ^ v7899)
  t347 = (v8028 ^ v8026)
  t348 = (v8032 * v8026)
  t349 = (v8043 >> 0x3c)
  t350 = (v8052 >> 0x20)
  t351 = (v8054 >> (zext<64>(extract<7:0>(v8045)) & 0x3f))
  t352 = (v8068 ^ v8019)
  t353 = (v8070 | v7961)
  t354 = (v8061 ^ v8039)
  t355 = (v8084 * v8026)
  t356 = (v8091 ^ v7899)
  t357 = (v8102 ^ v8095)
  t358 = zext<?>(v8111)
  t359 = concat(extract<63:8>(v8112), ((((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7585)))
  t360 = (v8121 - v7884)
  t361 = zext<?>(v8132)
  t362 = (v8123 * v8133)
  t363 = (v8104 | v8077)
  t364 = concat(0x0, ((v8162 == 1) ? 0x1 : 0x0))
  t365 = (v8168 ^ v8166)
  t366 = (v8170 * v8166)
  t367 = (v8181 >> 0x3c)
  t368 = (v8190 >> 0x20)
  t369 = (v8192 >> (zext<64>(extract<7:0>(v8183)) & 0x3f))
  t370 = zext<?>(v8206)
  t371 = (v8199 ^ v8177)
  t372 = (v8214 * v8166)
  t373 = (v8221 ^ v7899)
  t374 = (v7884 + v8146)
  t375 = (v8225 - v8232)
  t376 = (v8242 + v8234)
  t377 = (v8256 ^ v8252)
  t378 = (v8258 * v8252)
  t379 = (v8269 >> 0x3c)
  t380 = (v8278 >> 0x20)
  t381 = (v8280 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t382 = (v8296 ^ v8294)
  t383 = (v8298 * v8294)
  t384 = (v8309 >> 0x3c)
  t385 = (v8318 >> 0x20)
  t386 = (v8320 >> (zext<64>(extract<7:0>(v8311)) & 0x3f))
  t387 = (v8287 ^ v8265)
  t388 = (v8334 * v8252)
  t389 = (v8327 ^ v8305)
  t390 = (v8345 * v8294)
  t391 = (v8341 ^ v8352)
  t392 = (v8363 ^ v8356)
  t393 = (v8374 ^ v8372)
  t394 = (v8376 * v8372)
  t395 = (v8387 >> 0x3c)
  t396 = (v8396 >> 0x20)
  t397 = (v8398 >> (zext<64>(extract<7:0>(v8389)) & 0x3f))
  t398 = (v8405 ^ v8383)
  t399 = (v8412 * v8372)
  t400 = (v8419 ^ v8352)
  t401 = (v8430 ^ v8423)
  t402 = (v8432 | v8365)
  t403 = (v8254 ^ v8446)
  t404 = (v8448 * v8446)
  t405 = (v8459 >> 0x3c)
  t406 = (v8468 >> 0x20)
  t407 = (v8470 >> (zext<64>(extract<7:0>(v8461)) & 0x3f))
  t408 = (v8477 ^ v8455)
  t409 = (v8484 * v8446)
  t410 = (v8491 ^ v8352)
  t411 = (v8502 ^ v8495)
  t412 = (v8244 * v8207)
  t413 = zext<?>(v8517)
  t414 = concat(extract<63:8>(v8518), (extract<7:0>(v8515) & (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0)))
  t415 = (v8504 | v8439)
  t416 = concat(extract<63:8>(v8529), ((v8534 == 1) ? 0x1 : 0x0))
  t417 = concat(extract<63:8>(v8538), (v6133 | ((v8534 == 1) ? 0x1 : 0x0)))
  t418 = zext<?>(v8548)
  t419 = zext<?>(v8551)
  t420 = -(v8232)
  t421 = (v8570 - v8511)
  t422 = (v8586 + v8578)
  t423 = (v7884 + v5162)
  t424 = (v8596 + v8146)
  t425 = (v8604 + v8511)
  t426 = (v8620 + v8612)
  t427 = zext<?>(v8631)
  t428 = (v8552 | v8632)
  t429 = (v8588 * v8645)
  t430 = (v8622 + v8652)
  t431 = (v8677 ^ v8515)
  t432 = (v8688 - v8690)
  t433 = (v8692 - v8679)
  t434 = (v8708 + v8700)
  t435 = zext<?>(v8718)
  t436 = concat(extract<63:8>(v8719), ~(extract<7:0>(v8515)))
  t437 = concat(extract<63:8>(v8719), (~(extract<7:0>(v8515)) | ((v6263 == 1) ? 0x1 : 0x0)))
  t438 = zext<?>(v8733)
  t439 = zext<?>(v8736)
  t440 = (v8755 | v8207)
  t441 = (v8757 | v8737)
  t442 = (v8775 * v8710)
  t443 = (v8788 + v8679)
  t444 = (v8782 + v8796)
  t445 = (v8845 ^ v8721)
  t446 = (v8854 + v8847)
  t447 = (v8864 ^ v8721)
  t448 = -(v8875)
  t449 = (v8885 - v8866)
  t450 = (v8887 + v8895)
  t451 = (v8905 * v8897)
  t452 = (v8913 - v8909)
  t453 = (v8856 + v8915)
  t454 = (v8923 * v8931)
  t455 = zext<?>(v8937)
  t456 = concat(extract<63:8>(v8938), (extract<7:0>(v8873) ^ 0xbb))
  t457 = (v8947 >> (zext<64>((extract<7:0>(v8873) ^ 0xbb)) & 0x3f))
  t458 = (v8877 - v8933)
  t459 = (v8956 + v8949)
  t460 = (v8897 - v8933)
  t461 = (v8972 - v8909)
  t462 = (v8980 * v8207)
  t463 = (v8964 - v8909)
  t464 = (v8992 - v8988)
  t465 = (v9000 + v9010)
  t466 = (v8909 + v8866)
  t467 = (v9020 + v8933)
  t468 = (v9028 + v9008)
  t469 = (v9044 + v9036)
  t470 = (v9012 * v8645)
  t471 = (v9046 + v9054)
  t472 = (v9077 - v9079)
  t473 = (v9100 * v9081)
  t474 = (v8796 - v9079)
  t475 = (v9119 - v9102)
  t476 = (v9127 * v8931)
  t477 = (v9102 + v9079)
  t478 = (v9102 + v9135)
  t479 = (v9106 - v9141)
  t480 = (v9157 - v9139)
  t481 = (v9139 + v9135)
  t482 = (v9159 - v9135)
  t483 = (v9149 * v8207)
  t484 = (v9167 + v9177)
  t485 = (v9169 - v9177)
  t486 = (v9189 * v8645)
  t487 = (v9197 + v9181)
  t488 = (v9220 - v9222)
  t489 = (v9232 * v9224)
  t490 = (v9238 ^ v9240)
  t491 = (v9222 + v9234)
  t492 = (v9251 - v9249)
  t493 = (v9253 + v9261)
  t494 = (v9263 * v8931)
  t495 = (v9234 + v9271)
  t496 = (v9224 - v9275)
  t497 = (v9222 & v9291)
  t498 = (v9293 - v9249)
  t499 = (v9300 - v9271)
  t500 = (v9291 & v9079)
  t501 = (v9316 - v9249)
  t502 = (v9323 - v9271)
  t503 = (v9271 + v9249)
  t504 = (v9283 * v8207)
  t505 = (v9308 - v9347)
  t506 = (v9331 - v9347)
  t507 = (v9339 + v9347)
  t508 = (v9351 * v8632)
  t509 = (v9359 - v9375)
  t510 = (v9367 + v9375)
  t511 = (v9379 * v8552)
  t512 = (v9387 + v9395)
  t513 = (v9422 * v8645)
  t514 = (v9453 - v8686)
  t515 = (v9463 | v8931)
  t516 = concat(extract<63:8>(v9472), (extract<7:0>(v9472) ^ 0xe0))
  t517 = concat(extract<63:8>(v9472), ((extract<7:0>(v9472) ^ 0xe0) + 0x4b))
  t518 = (v9491 >> (zext<64>(((extract<7:0>(v9472) ^ 0xe0) + 0x4b)) & 0x3f))
  t519 = (v9500 | v9502)
  t520 = (v9504 * v9455)
  t521 = (v9515 - v9242)
  t522 = (v9489 + v9517)
  t523 = (v9517 + v9493)
  t524 = (v9493 - v8686)
  t525 = (v9541 - v9511)
  t526 = (v9549 * v8645)
  t527 = (v9557 + v9511)
  t528 = (v9561 + v8686)
  t529 = (v8207 | v8737)
  t530 = (v9595 * v9588)
  t531 = (v9533 - v9597)
  t532 = (v9597 + v9242)
  t533 = (v9609 + v9617)
  t534 = (v9601 * v8645)
  t535 = (v9619 + v9627)
  t536 = -(v9079)
  t537 = (v9652 * v9502)
  t538 = (v9664 - v9660)
  t539 = (v9666 * v8931)
  t540 = (v9674 + v9660)
  t541 = (v9079 + v9678)
  t542 = -(v9678)
  t543 = (v9694 * v8757)
  t544 = (v9702 + v9686)
  t545 = (v9588 * v5524)
  t546 = (v9731 + v9729)
  t547 = (v9733 - v9725)
  t548 = (v9741 * v8632)
  t549 = (v9753 + v9729)
  t550 = (v9755 - v9725)
  t551 = (v9763 - v9749)
  t552 = (v9771 * v8552)
  t553 = (v9725 + v6975)
  t554 = (v9783 + v9749)
  t555 = (v9791 + v9779)
  t556 = (v9822 * v8645)
  t557 = (v9853 * v9502)
  t558 = (v9502 * v9859)
  t559 = (v9865 + v9861)
  t560 = (v9867 * v9465)
  t561 = (v9861 - v9875)
  t562 = (v9889 + v9887)
  t563 = (v9891 * v8645)
  t564 = (v9855 + v5201)
  t565 = (v9903 + v9875)
  t566 = (v9911 + v9899)
  t567 = (v9927 + v9919)
  t568 = (v9929 + v8656)
  t569 = (v5154 + 0x108)
  t570 = (v9947 + 0x8)
  t571 = (v9959 - 0x8)
  t572 = (v9961 + 0x8)
  t573 = (0x1c0 + v10036)
  t574 = (v10037 + 0x8)
  t575 = extract<63:56>(v2059)
  t576 = extract<55:48>(v2059)
  t577 = extract<47:40>(v2059)
  t578 = extract<39:32>(v2059)
  t579 = extract<31:24>(v2059)
  t580 = extract<23:16>(v2059)
  t581 = extract<15:8>(v2059)
  t582 = extract<63:56>(v2050)
  t583 = extract<55:48>(v2050)
  t584 = extract<47:40>(v2050)
  t585 = extract<39:32>(v2050)
  t586 = extract<31:24>(v2050)
  t587 = extract<23:16>(v2050)
  t588 = extract<15:8>(v2050)
  t589 = extract<63:56>(v2056)
  t590 = extract<55:48>(v2056)
  t591 = extract<47:40>(v2056)
  t592 = extract<39:32>(v2056)
  t593 = extract<31:24>(v2056)
  t594 = extract<23:16>(v2056)
  t595 = extract<15:8>(v2056)
  t596 = extract<63:56>(v2048)
  t597 = extract<55:48>(v2048)
  t598 = extract<47:40>(v2048)
  t599 = extract<39:32>(v2048)
  t600 = extract<31:24>(v2048)
  t601 = extract<23:16>(v2048)
  t602 = extract<15:8>(v2048)
  t603 = extract<63:56>(v2049)
  t604 = extract<55:48>(v2049)
  t605 = extract<47:40>(v2049)
  t606 = extract<39:32>(v2049)
  t607 = extract<31:24>(v2049)
  t608 = extract<23:16>(v2049)
  t609 = extract<15:8>(v2049)
  t610 = extract<63:56>(v2055)
  t611 = extract<55:48>(v2055)
  t612 = extract<47:40>(v2055)
  t613 = extract<39:32>(v2055)
  t614 = extract<31:24>(v2055)
  t615 = extract<23:16>(v2055)
  t616 = extract<15:8>(v2055)
  t617 = extract<63:56>(v2054)
  t618 = extract<55:48>(v2054)
  t619 = extract<47:40>(v2054)
  t620 = extract<39:32>(v2054)
  t621 = extract<31:24>(v2054)
  t622 = extract<23:16>(v2054)
  t623 = extract<15:8>(v2054)
  t624 = extract<63:56>(v2051)
  t625 = extract<55:48>(v2051)
  t626 = extract<47:40>(v2051)
  t627 = extract<39:32>(v2051)
  t628 = extract<31:24>(v2051)
  t629 = extract<23:16>(v2051)
  t630 = extract<15:8>(v2051)
  t631 = extract<63:56>(v2247)
  t632 = extract<55:48>(v2247)
  t633 = extract<47:40>(v2247)
  t634 = extract<39:32>(v2247)
  t635 = extract<31:24>(v2247)
  t636 = extract<23:16>(v2247)
  t637 = extract<15:8>(v2247)
  t638 = extract<63:56>(v2058)
  t639 = extract<55:48>(v2058)
  t640 = extract<47:40>(v2058)
  t641 = extract<39:32>(v2058)
  t642 = extract<31:24>(v2058)
  t643 = extract<23:16>(v2058)
  t644 = extract<15:8>(v2058)
  t645 = extract<63:56>(v2053)
  t646 = extract<55:48>(v2053)
  t647 = extract<47:40>(v2053)
  t648 = extract<39:32>(v2053)
  t649 = extract<31:24>(v2053)
  t650 = extract<23:16>(v2053)
  t651 = extract<15:8>(v2053)
  t652 = extract<63:56>(v2057)
  t653 = extract<55:48>(v2057)
  t654 = extract<47:40>(v2057)
  t655 = extract<39:32>(v2057)
  t656 = extract<31:24>(v2057)
  t657 = extract<23:16>(v2057)
  t658 = extract<15:8>(v2057)
  t659 = (v3321 - v3328)
  t660 = extract<63:56>(v3358)
  t661 = extract<55:48>(v3358)
  t662 = extract<47:40>(v3358)
  t663 = extract<39:32>(v3358)
  t664 = extract<31:24>(v3358)
  t665 = extract<23:16>(v3358)
  t666 = extract<15:8>(v3358)
  t667 = extract<63:56>(v3384)
  t668 = extract<55:48>(v3384)
  t669 = extract<47:40>(v3384)
  t670 = extract<39:32>(v3384)
  t671 = extract<31:24>(v3384)
  t672 = extract<23:16>(v3384)
  t673 = extract<15:8>(v3384)
  t674 = (extract<31:0>(v3425) & extract<31:0>(v3270))
  t675 = extract<63:56>(v3885)
  t676 = extract<55:48>(v3885)
  t677 = extract<47:40>(v3885)
  t678 = extract<39:32>(v3885)
  t679 = extract<31:24>(v3885)
  t680 = extract<23:16>(v3885)
  t681 = extract<15:8>(v3885)
  t682 = extract<63:56>(v3914)
  t683 = extract<55:48>(v3914)
  t684 = extract<47:40>(v3914)
  t685 = extract<39:32>(v3914)
  t686 = extract<31:24>(v3914)
  t687 = extract<23:16>(v3914)
  t688 = extract<15:8>(v3914)
  t689 = extract<63:56>(v3958)
  t690 = extract<55:48>(v3958)
  t691 = extract<47:40>(v3958)
  t692 = extract<39:32>(v3958)
  t693 = extract<31:24>(v3958)
  t694 = extract<23:16>(v3958)
  t695 = extract<15:8>(v3958)
  t696 = extract<63:56>(v4145)
  t697 = extract<55:48>(v4145)
  t698 = extract<47:40>(v4145)
  t699 = extract<39:32>(v4145)
  t700 = extract<31:24>(v4145)
  t701 = extract<23:16>(v4145)
  t702 = extract<15:8>(v4145)
  t703 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v4002, v4003, v4004, v4005, v4006, v4007, v4008, v4009)
  t704 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t705 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t706 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v3967, v3968, v3969, v3970, v3971, v3972, v3973, v3974)
  t707 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t708 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t709 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t710 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t711 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t712 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t713 = concat(v3934, v3935, v3936, v3937, v3938, v3939, v3940, v3941, v3923, v3924, v3925, v3926, v3927, v3928, v3929, v3930)
  t714 = extract<63:56>(v5080)
  t715 = extract<55:48>(v5080)
  t716 = extract<47:40>(v5080)
  t717 = extract<39:32>(v5080)
  t718 = extract<31:24>(v5080)
  t719 = extract<23:16>(v5080)
  t720 = extract<15:8>(v5080)
  t721 = extract<63:56>(v5101)
  t722 = extract<55:48>(v5101)
  t723 = extract<47:40>(v5101)
  t724 = extract<39:32>(v5101)
  t725 = extract<31:24>(v5101)
  t726 = extract<23:16>(v5101)
  t727 = extract<15:8>(v5101)
  t728 = extract<63:56>(v4235)
  t729 = extract<55:48>(v4235)
  t730 = extract<47:40>(v4235)
  t731 = extract<39:32>(v4235)
  t732 = extract<31:24>(v4235)
  t733 = extract<23:16>(v4235)
  t734 = extract<15:8>(v4235)
  t735 = extract<63:56>(v5162)
  t736 = extract<55:48>(v5162)
  t737 = extract<47:40>(v5162)
  t738 = extract<39:32>(v5162)
  t739 = extract<31:24>(v5162)
  t740 = extract<23:16>(v5162)
  t741 = extract<15:8>(v5162)
  t742 = extract<63:56>(v5175)
  t743 = extract<55:48>(v5175)
  t744 = extract<47:40>(v5175)
  t745 = extract<39:32>(v5175)
  t746 = extract<31:24>(v5175)
  t747 = extract<23:16>(v5175)
  t748 = extract<15:8>(v5175)
  t749 = extract<63:56>(v5188)
  t750 = extract<55:48>(v5188)
  t751 = extract<47:40>(v5188)
  t752 = extract<39:32>(v5188)
  t753 = extract<31:24>(v5188)
  t754 = extract<23:16>(v5188)
  t755 = extract<15:8>(v5188)
  t756 = (v5218 - v5229)
  t757 = extract<63:56>(v5265)
  t758 = extract<55:48>(v5265)
  t759 = extract<47:40>(v5265)
  t760 = extract<39:32>(v5265)
  t761 = extract<31:24>(v5265)
  t762 = extract<23:16>(v5265)
  t763 = extract<15:8>(v5265)
  t764 = extract<63:56>(v5302)
  t765 = extract<55:48>(v5302)
  t766 = extract<47:40>(v5302)
  t767 = extract<39:32>(v5302)
  t768 = extract<31:24>(v5302)
  t769 = extract<23:16>(v5302)
  t770 = extract<15:8>(v5302)
  t771 = extract<31:0>(v5218)
  t772 = (v5346 ^ 0x763b2264)
  t773 = (v5349 + 0xd9489694)
  t774 = extract<63:56>(v5366)
  t775 = extract<55:48>(v5366)
  t776 = extract<47:40>(v5366)
  t777 = extract<39:32>(v5366)
  t778 = extract<31:24>(v5366)
  t779 = extract<23:16>(v5366)
  t780 = extract<15:8>(v5366)
  t781 = extract<63:56>(v5392)
  t782 = extract<55:48>(v5392)
  t783 = extract<47:40>(v5392)
  t784 = extract<39:32>(v5392)
  t785 = extract<31:24>(v5392)
  t786 = extract<23:16>(v5392)
  t787 = extract<15:8>(v5392)
  t788 = extract<63:56>(v5405)
  t789 = extract<55:48>(v5405)
  t790 = extract<47:40>(v5405)
  t791 = extract<39:32>(v5405)
  t792 = extract<31:24>(v5405)
  t793 = extract<23:16>(v5405)
  t794 = extract<15:8>(v5405)
  t795 = extract<63:56>(v5418)
  t796 = extract<55:48>(v5418)
  t797 = extract<47:40>(v5418)
  t798 = extract<39:32>(v5418)
  t799 = extract<31:24>(v5418)
  t800 = extract<23:16>(v5418)
  t801 = extract<15:8>(v5418)
  t802 = extract<63:56>(v5216)
  t803 = extract<55:48>(v5216)
  t804 = extract<47:40>(v5216)
  t805 = extract<39:32>(v5216)
  t806 = extract<31:24>(v5216)
  t807 = extract<23:16>(v5216)
  t808 = extract<15:8>(v5216)
  t809 = extract<31:24>(v5357)
  t810 = extract<23:16>(v5357)
  t811 = extract<15:8>(v5357)
  t812 = extract<63:56>(v5490)
  t813 = extract<55:48>(v5490)
  t814 = extract<47:40>(v5490)
  t815 = extract<39:32>(v5490)
  t816 = extract<31:24>(v5490)
  t817 = extract<23:16>(v5490)
  t818 = extract<15:8>(v5490)
  t819 = extract<63:56>(v5505)
  t820 = extract<55:48>(v5505)
  t821 = extract<47:40>(v5505)
  t822 = extract<39:32>(v5505)
  t823 = extract<31:24>(v5505)
  t824 = extract<23:16>(v5505)
  t825 = extract<15:8>(v5505)
  t826 = extract<63:56>(v5524)
  t827 = extract<55:48>(v5524)
  t828 = extract<47:40>(v5524)
  t829 = extract<39:32>(v5524)
  t830 = extract<31:24>(v5524)
  t831 = extract<23:16>(v5524)
  t832 = extract<15:8>(v5524)
  t833 = (v5218 - v5543)
  t834 = extract<63:56>(v5601)
  t835 = extract<55:48>(v5601)
  t836 = extract<47:40>(v5601)
  t837 = extract<39:32>(v5601)
  t838 = extract<31:24>(v5601)
  t839 = extract<23:16>(v5601)
  t840 = extract<15:8>(v5601)
  t841 = (v5989 - 0x1)
  t842 = (extract<31:0>(v6015) - (0xffffffff + zext<?>(v6024)))
  t843 = (v6006 - v5989)
  t844 = (v6030 - zext<?>(v6041))
  t845 = -(v6047)
  t846 = (v6056 >> 0x16)
  t847 = (v6065 & 0x1)
  t848 = extract<31:0>(v6081)
  t849 = ((extract<7:0>(v6081) & ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v6081) & extract<7:0>(v6073)) ^ extract<7:0>(v6073)) ^ 0x1) & ((v5973 == 0) ? 0x1 : 0x0)))
  t850 = zext<?>(v6133)
  t851 = extract<63:56>(v6135)
  t852 = extract<55:48>(v6135)
  t853 = extract<47:40>(v6135)
  t854 = extract<39:32>(v6135)
  t855 = extract<31:24>(v6134)
  t856 = extract<23:16>(v6134)
  t857 = extract<15:8>(v6134)
  t858 = (v5218 - v6240)
  t859 = (v5218 - v6259)
  t860 = (((v6263 == 1) ? 0x1 : 0x0) | (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0))
  t861 = zext<?>(v6282)
  t862 = extract<63:56>(v5631)
  t863 = extract<55:48>(v5631)
  t864 = extract<47:40>(v5631)
  t865 = extract<39:32>(v5631)
  t866 = extract<31:24>(v5631)
  t867 = extract<23:16>(v5631)
  t868 = extract<15:8>(v5631)
  t869 = extract<63:56>(v6423)
  t870 = extract<55:48>(v6423)
  t871 = extract<47:40>(v6423)
  t872 = extract<39:32>(v6423)
  t873 = extract<31:24>(v6423)
  t874 = extract<23:16>(v6423)
  t875 = extract<15:8>(v6423)
  t876 = extract<63:56>(v6470)
  t877 = extract<55:48>(v6470)
  t878 = extract<47:40>(v6470)
  t879 = extract<39:32>(v6470)
  t880 = extract<31:24>(v6470)
  t881 = extract<23:16>(v6470)
  t882 = extract<15:8>(v6470)
  t883 = (v6555 ^ 0xa6cdcb66)
  t884 = (v6558 + 0x4b55efb4)
  t885 = extract<31:0>(v6575)
  t886 = (v6577 & v6566)
  t887 = extract<63:56>(v6612)
  t888 = extract<55:48>(v6612)
  t889 = extract<47:40>(v6612)
  t890 = extract<39:32>(v6612)
  t891 = extract<31:24>(v6612)
  t892 = extract<23:16>(v6612)
  t893 = extract<15:8>(v6612)
  t894 = extract<63:56>(v6669)
  t895 = extract<55:48>(v6669)
  t896 = extract<47:40>(v6669)
  t897 = extract<39:32>(v6669)
  t898 = extract<31:24>(v6669)
  t899 = extract<23:16>(v6669)
  t900 = extract<15:8>(v6669)
  t901 = extract<63:56>(v6718)
  t902 = extract<55:48>(v6718)
  t903 = extract<47:40>(v6718)
  t904 = extract<39:32>(v6718)
  t905 = extract<31:24>(v6718)
  t906 = extract<23:16>(v6718)
  t907 = extract<15:8>(v6718)
  t908 = extract<63:56>(v6770)
  t909 = extract<55:48>(v6770)
  t910 = extract<47:40>(v6770)
  t911 = extract<39:32>(v6770)
  t912 = extract<31:24>(v6770)
  t913 = extract<23:16>(v6770)
  t914 = extract<15:8>(v6770)
  t915 = extract<63:56>(v6696)
  t916 = extract<55:48>(v6696)
  t917 = extract<47:40>(v6696)
  t918 = extract<39:32>(v6696)
  t919 = extract<31:24>(v6696)
  t920 = extract<23:16>(v6696)
  t921 = extract<15:8>(v6696)
  t922 = extract<31:0>(v6696)
  t923 = (v6930 ^ 0x7e26fdc5)
  t924 = (v6933 + 0x92fed917)
  t925 = (extract<31:0>(v6950) & v6941)
  t926 = extract<63:56>(v6953)
  t927 = extract<55:48>(v6953)
  t928 = extract<47:40>(v6953)
  t929 = extract<39:32>(v6953)
  t930 = extract<31:24>(v6952)
  t931 = extract<23:16>(v6952)
  t932 = extract<15:8>(v6952)
  t933 = extract<63:56>(v6975)
  t934 = extract<55:48>(v6975)
  t935 = extract<47:40>(v6975)
  t936 = extract<39:32>(v6975)
  t937 = extract<31:24>(v6975)
  t938 = extract<23:16>(v6975)
  t939 = extract<15:8>(v6975)
  t940 = extract<63:56>(v7272)
  t941 = extract<55:48>(v7272)
  t942 = extract<47:40>(v7272)
  t943 = extract<39:32>(v7272)
  t944 = extract<31:24>(v7272)
  t945 = extract<23:16>(v7272)
  t946 = extract<15:8>(v7272)
  t947 = (v7358 - v7365)
  t948 = (extract<31:0>(v7382) & extract<31:0>(v7294))
  t949 = extract<31:0>(v7585)
  t950 = (v7587 & extract<31:0>(v7590))
  t951 = extract<63:56>(v7593)
  t952 = extract<55:48>(v7593)
  t953 = extract<47:40>(v7593)
  t954 = extract<39:32>(v7593)
  t955 = extract<31:24>(v7592)
  t956 = extract<23:16>(v7592)
  t957 = extract<15:8>(v7592)
  t958 = extract<31:0>(v6902)
  t959 = ((((~(v6251) & ~(v6255)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7585))
  t960 = zext<?>(v8131)
  t961 = extract<63:56>(v8133)
  t962 = extract<55:48>(v8133)
  t963 = extract<47:40>(v8133)
  t964 = extract<39:32>(v8133)
  t965 = extract<31:24>(v8132)
  t966 = extract<23:16>(v8132)
  t967 = extract<15:8>(v8132)
  t968 = (extract<31:0>(v8164) & extract<31:0>(v6902))
  t969 = extract<31:0>(v8515)
  t970 = (v6133 | ((v8534 == 1) ? 0x1 : 0x0))
  t971 = zext<?>(v8547)
  t972 = (v8548 & extract<31:0>(v8520))
  t973 = extract<63:56>(v8552)
  t974 = extract<55:48>(v8552)
  t975 = extract<47:40>(v8552)
  t976 = extract<39:32>(v8552)
  t977 = extract<31:24>(v8551)
  t978 = extract<23:16>(v8551)
  t979 = extract<15:8>(v8551)
  t980 = (extract<7:0>(v8515) & (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0))
  t981 = zext<?>(v8630)
  t982 = extract<63:56>(v8632)
  t983 = extract<55:48>(v8632)
  t984 = extract<47:40>(v8632)
  t985 = extract<39:32>(v8632)
  t986 = extract<31:24>(v8631)
  t987 = extract<23:16>(v8631)
  t988 = extract<15:8>(v8631)
  t989 = extract<63:56>(v8656)
  t990 = extract<55:48>(v8656)
  t991 = extract<47:40>(v8656)
  t992 = extract<39:32>(v8656)
  t993 = extract<31:24>(v8656)
  t994 = extract<23:16>(v8656)
  t995 = extract<15:8>(v8656)
  t996 = (~(extract<7:0>(v8515)) | ((v6263 == 1) ? 0x1 : 0x0))
  t997 = zext<?>(v8732)
  t998 = (v8733 & 0x1)
  t999 = extract<63:56>(v8737)
  t1000 = extract<55:48>(v8737)
  t1001 = extract<47:40>(v8737)
  t1002 = extract<39:32>(v8737)
  t1003 = extract<31:24>(v8736)
  t1004 = extract<23:16>(v8736)
  t1005 = extract<15:8>(v8736)
  t1006 = extract<63:56>(v8757)
  t1007 = extract<55:48>(v8757)
  t1008 = extract<47:40>(v8757)
  t1009 = extract<39:32>(v8757)
  t1010 = extract<31:24>(v8757)
  t1011 = extract<23:16>(v8757)
  t1012 = extract<15:8>(v8757)
  t1013 = extract<63:56>(v8664)
  t1014 = extract<55:48>(v8664)
  t1015 = extract<47:40>(v8664)
  t1016 = extract<39:32>(v8664)
  t1017 = extract<31:24>(v8664)
  t1018 = extract<23:16>(v8664)
  t1019 = extract<15:8>(v8664)
  t1020 = extract<63:56>(v8817)
  t1021 = extract<55:48>(v8817)
  t1022 = extract<47:40>(v8817)
  t1023 = extract<39:32>(v8817)
  t1024 = extract<31:24>(v8817)
  t1025 = extract<23:16>(v8817)
  t1026 = extract<15:8>(v8817)
  t1027 = extract<31:0>(v8873)
  t1028 = extract<63:56>(v9058)
  t1029 = extract<55:48>(v9058)
  t1030 = extract<47:40>(v9058)
  t1031 = extract<39:32>(v9058)
  t1032 = extract<31:24>(v9058)
  t1033 = extract<23:16>(v9058)
  t1034 = extract<15:8>(v9058)
  t1035 = extract<63:56>(v8907)
  t1036 = extract<55:48>(v8907)
  t1037 = extract<47:40>(v8907)
  t1038 = extract<39:32>(v8907)
  t1039 = extract<63:56>(v9081)
  t1040 = extract<55:48>(v9081)
  t1041 = extract<47:40>(v9081)
  t1042 = extract<39:32>(v9081)
  t1043 = extract<31:24>(v9081)
  t1044 = extract<23:16>(v9081)
  t1045 = extract<15:8>(v9081)
  t1046 = extract<63:56>(v9201)
  t1047 = extract<55:48>(v9201)
  t1048 = extract<47:40>(v9201)
  t1049 = extract<39:32>(v9201)
  t1050 = extract<31:24>(v9201)
  t1051 = extract<23:16>(v9201)
  t1052 = extract<15:8>(v9201)
  t1053 = extract<63:56>(v9399)
  t1054 = extract<55:48>(v9399)
  t1055 = extract<47:40>(v9399)
  t1056 = extract<39:32>(v9399)
  t1057 = extract<31:24>(v9399)
  t1058 = extract<23:16>(v9399)
  t1059 = extract<15:8>(v9399)
  t1060 = extract<63:56>(v9434)
  t1061 = extract<55:48>(v9434)
  t1062 = extract<47:40>(v9434)
  t1063 = extract<39:32>(v9434)
  t1064 = extract<31:24>(v9434)
  t1065 = extract<23:16>(v9434)
  t1066 = extract<15:8>(v9434)
  t1067 = extract<63:56>(v9569)
  t1068 = extract<55:48>(v9569)
  t1069 = extract<47:40>(v9569)
  t1070 = extract<39:32>(v9569)
  t1071 = extract<31:24>(v9569)
  t1072 = extract<23:16>(v9569)
  t1073 = extract<15:8>(v9569)
  t1074 = extract<63:56>(v9631)
  t1075 = extract<55:48>(v9631)
  t1076 = extract<47:40>(v9631)
  t1077 = extract<39:32>(v9631)
  t1078 = extract<31:24>(v9631)
  t1079 = extract<23:16>(v9631)
  t1080 = extract<15:8>(v9631)
  t1081 = extract<63:56>(v9706)
  t1082 = extract<55:48>(v9706)
  t1083 = extract<47:40>(v9706)
  t1084 = extract<39:32>(v9706)
  t1085 = extract<31:24>(v9706)
  t1086 = extract<23:16>(v9706)
  t1087 = extract<15:8>(v9706)
  t1088 = extract<63:56>(v9799)
  t1089 = extract<55:48>(v9799)
  t1090 = extract<47:40>(v9799)
  t1091 = extract<39:32>(v9799)
  t1092 = extract<31:24>(v9799)
  t1093 = extract<23:16>(v9799)
  t1094 = extract<15:8>(v9799)
  t1095 = extract<63:56>(v9834)
  t1096 = extract<55:48>(v9834)
  t1097 = extract<47:40>(v9834)
  t1098 = extract<39:32>(v9834)
  t1099 = extract<31:24>(v9834)
  t1100 = extract<23:16>(v9834)
  t1101 = extract<15:8>(v9834)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b67dd4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1800d8272: mov rbp, rsp
    rbp = v2770;

    // 0x1800d8279: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1800d8281: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1800d8289: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1800d833d: mov r13, r10
    r13 = v2794;

    // 0x1800d8340: xor r13, r9
    r13 = t1;

    // 0x1800d8343: imul r13, r9
    r13 = t2;

    // 0x1800d8347: mov rcx, r13
    rcx = v2977;

    // 0x1800d834a: shr rcx, 0x3c
    rcx = t3;

    // 0x1800d834e: mov r14, r13
    r14 = v2977;

    // 0x1800d8351: shr r14, 0x20
    r14 = t4;

    // 0x1800d8355: shr r14, cl
    r14 = t5;

    // 0x1800d8365: xor r14, r13
    r14 = t6;

    // 0x1800d8368: imul r14, r9
    r14 = t7;

    // 0x1800d8376: mov r13, r10
    r13 = v2794;

    // 0x1800d8379: xor r13, r8
    r13 = t8;

    // 0x1800d837c: imul r13, r8
    r13 = t9;

    // 0x1800d8380: mov rcx, r13
    rcx = v3038;

    // 0x1800d8383: shr rcx, 0x3c
    rcx = t10;

    // 0x1800d8387: mov r9, r13
    r9 = v3038;

    // 0x1800d838a: shr r9, 0x20
    r9 = t11;

    // 0x1800d838e: shr r9, cl
    r9 = t12;

    // 0x1800d8391: xor r9, r13
    r9 = t13;

    // 0x1800d8394: imul r9, r8
    r9 = t14;

    // 0x1800d8398: xor r14, r9
    r14 = t15;

    // 0x1800d83a5: add r8, r14
    r8 = t16;

    // 0x1800d83b2: mov rdi, r10
    rdi = v2794;

    // 0x1800d83b5: xor rdi, r13
    rdi = t17;

    // 0x1800d83b8: imul rdi, r13
    rdi = t18;

    // 0x1800d83bc: mov rcx, rdi
    rcx = v3106;

    // 0x1800d83bf: shr rcx, 0x3c
    rcx = t19;

    // 0x1800d83c3: mov r14, rdi
    r14 = v3106;

    // 0x1800d83c6: shr r14, 0x20
    r14 = t20;

    // 0x1800d83ca: shr r14, cl
    r14 = t21;

    // 0x1800d83cd: xor r14, rdi
    r14 = t22;

    // 0x1800d83d0: imul r14, r13
    r14 = t23;

    // 0x1800d83d4: xor r14, r9
    r14 = t24;

    // 0x1800d83e1: mov rsi, r10
    rsi = v2794;

    // 0x1800d83e4: xor rsi, rdi
    rsi = t25;

    // 0x1800d83e7: imul rsi, rdi
    rsi = t26;

    // 0x1800d83eb: mov rcx, rsi
    rcx = v3164;

    // 0x1800d83ee: shr rcx, 0x3c
    rcx = t27;

    // 0x1800d83f2: mov r13, rsi
    r13 = v3164;

    // 0x1800d83f5: shr r13, 0x20
    r13 = t28;

    // 0x1800d83f9: shr r13, cl
    r13 = t29;

    // 0x1800d8406: xor rcx, r14
    rcx = t30;

    // 0x1800d8409: xor r13, rsi
    r13 = t31;

    // 0x1800d840c: imul r13, rdi
    r13 = t32;

    // 0x1800d8410: xor r13, r9
    r13 = t33;

    // 0x1800d841d: xor rsi, r13
    rsi = t34;

    // 0x1800d8420: imul r15, rbx
    r15 = v2857;

    // 0x1800d8424: imul r11, rbx
    r11 = v2914;

    // 0x1800d8428: imul rdx, rbx
    rdx = v2941;

    // 0x1800d842c: imul rax, rbx
    rax = v3008;

    // 0x1800d8437: or rsi, rcx
    rsi = t35;

    // 0x1800d843a: sete r13b
    r13 = t36;

    // 0x1800d8448: xor r10, rsi
    r10 = t37;

    // 0x1800d844b: imul r10, rsi
    r10 = t38;

    // 0x1800d844f: mov rcx, r10
    rcx = v3281;

    // 0x1800d8452: shr rcx, 0x3c
    rcx = t39;

    // 0x1800d8456: mov rdi, r10
    rdi = v3281;

    // 0x1800d8459: shr rdi, 0x20
    rdi = t40;

    // 0x1800d845d: shr rdi, cl
    rdi = t41;

    // 0x1800d8460: xor rdi, r10
    rdi = t42;

    // 0x1800d8463: imul rdi, rsi
    rdi = t43;

    // 0x1800d8467: xor rdi, r9
    rdi = t44;

    // 0x1800d847a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1800d8482: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1800d848b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1800d8494: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1800d84a0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1800d84b0: mov rax, qword ptr [rbp - 8]
    rax = v2876;

    // 0x1800d84b8: sete r9b
    r9 = t45;

    // 0x1800d84bc: and r9d, r13d
    r9 = t46;

    // 0x1800d84d1: mov rsi, r11
    rsi = v3437;

    // 0x1800d84d4: xor rsi, rax
    rsi = v3439;

    // 0x1800d84db: mov rcx, rsi
    rcx = v3450;

    // 0x1800d84e2: mov rdx, rsi
    rdx = v3450;

    // 0x1800d84ec: imul r9, r8
    r9 = t47;

    // 0x1800d8501: mov rsi, r11
    rsi = v3437;

    // 0x1800d8504: xor rsi, rax
    rsi = v3494;

    // 0x1800d850b: mov rcx, rsi
    rcx = v3505;

    // 0x1800d8512: mov rdi, rsi
    rdi = v3505;

    // 0x1800d853d: mov rdi, r11
    rdi = v3437;

    // 0x1800d8540: xor rdi, rsi
    rdi = v3561;

    // 0x1800d8547: mov rcx, rdi
    rcx = v3572;

    // 0x1800d854e: mov r8, rdi
    r8 = v3572;

    // 0x1800d856f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2796;

    // 0x1800d857f: sub r8, r9
    r8 = t48;

    // 0x1800d8582: imul r8, rdi
    r8 = v3639;

    // 0x1800d8596: mov r13, r11
    r13 = v3437;

    // 0x1800d8599: xor r13, rsi
    r13 = v3660;

    // 0x1800d85a0: mov rcx, r13
    rcx = v3671;

    // 0x1800d85a7: mov r10, r13
    r10 = v3671;

    // 0x1800d85cd: mov rax, qword ptr [rbp - 0x20]
    rax = v3241;

    // 0x1800d85ea: mov rsi, r11
    rsi = v3437;

    // 0x1800d85ed: xor rsi, r13
    rsi = v3752;

    // 0x1800d85f4: mov rcx, rsi
    rcx = v3763;

    // 0x1800d85fb: mov rax, rsi
    rax = v3763;

    // 0x1800d861f: sub rax, r9
    rax = t49;

    // 0x1800d8622: sub rax, r8
    rax = t50;

    // 0x1800d862f: add rdx, rax
    rdx = t51;

    // 0x1800d8632: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3345;

    // 0x1800d8636: add r8, rbx
    r8 = t52;

    // 0x1800d8639: add r8, r9
    r8 = t53;

    // 0x1800d8646: add rax, r8
    rax = t54;

    // 0x1800d864d: add rax, rdx
    rax = v3873;

    // 0x1800d8650: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3358;

    // 0x1800d8654: sub r11, rdx
    r11 = t55;

    // 0x1800d8657: or rdi, r14
    rdi = v3630;

    // 0x1800d865a: imul r11, rdi
    r11 = v3895;

    // 0x1800d865e: add r11, rdx
    r11 = t56;

    // 0x1800d866a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3384;

    // 0x1800d866e: sub r15, rdx
    r15 = t57;

    // 0x1800d8671: imul r15, rdi
    r15 = v3946;

    // 0x1800d8675: add r15, rdx
    r15 = t58;

    // 0x1800d8680: mov rdx, qword ptr [rbp - 8]
    rdx = v2876;

    // 0x1800d8684: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3397;

    // 0x1800d8688: sub rdx, rsi
    rdx = v3977;

    // 0x1800d868f: add rdx, rsi
    rdx = v3979;

    // 0x1800d86a4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2796;

    // 0x1800d86c8: imul rsi, rdi
    rsi = v4033;

    // 0x1800d86d7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3371;

    // 0x1800d86db: mov rsi, rbx
    rsi = v3853;

    // 0x1800d86f1: mov r10, rsi
    r10 = v4078;

    // 0x1800d86f4: sub rdx, r9
    rdx = t59;

    // 0x1800d8701: add rsi, rdx
    rsi = t60;

    // 0x1800d8711: imul rsi, rdi
    rsi = v4115;

    // 0x1800d8715: add r9, rdx
    r9 = t61;

    // 0x1800d8718: add r9, rsi
    r9 = t62;

    // 0x1800d8727: add rcx, rdx
    rcx = v4125;

    // 0x1800d8743: imul rcx, rdi
    rcx = v4195;

    // 0x1800d8747: add rax, r8
    rax = t63;

    // 0x1800d8757: add rdx, rax
    rdx = t64;

    // 0x1800d875e: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v4145;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v4176;

    // 0x180390c4e: mov rsp, r12
    rsp = v2673;

    // 0x180390c51: lea rdx, [r12 + rax]
    rdx = t65;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t66;
    zmm0 = t67;
    zmm0 = t68;
    zmm0 = t69;
    zmm0 = t70;
    zmm0 = t71;
    zmm0 = t72;
    zmm0 = t73;
    zmm0 = t74;
    zmm0 = t75;
    zmm0 = t76;

    // 0x180390c69: add rsp, rax
    rsp = t77;

    // 0x180390c85: mov r12, rsp
    r12 = v5048;

    // 0x180390c88: and rsp, 0xfffffffffffffff0
    rsp = t78;

    // 0x180390c8c: sub rsp, 8
    rsp = t79;

    // 0x180d70a7e: mov rax, qword ptr [r12]
    rax = v3885;

    // 0x180d70a8c: add rcx, rax
    rcx = t80;

    // 0x180d70a9d: add rdx, rax
    rdx = t81;

    // 0x180d70aa8: add rcx, qword ptr [r12 + 0x50]
    rcx = t82;

    // 0x180d70ab7: add rax, rcx
    rax = t83;

    // 0x1808eaeab: push rbp
    rsp = t84;

    // 0x1808eaeac: mov rbp, rsp
    rbp = v5140;

    // 0x1808eaeaf: sub rsp, 0x108
    rsp = t85;

    // 0x1808eaeb6: mov rax, qword ptr [r12]
    rax = v5080;

    // 0x1808eaebe: mov rax, qword ptr [r12 + 8]
    rax = v3914;

    // 0x1808eaec7: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808eaee7: mov rdi, r12
    rdi = v5057;

    // 0x1808eaeea: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v5101;

    // 0x1808eaefc: xor rcx, r12
    rcx = t86;

    // 0x1808eaf0e: seta dl
    rdx = t87;

    // 0x1808eaf11: mov r8, rdx
    r8 = v5246;

    // 0x1808eaf18: lea r10, [rbp - 0x60]
    r10 = t88;

    // 0x1808eaf1c: mov rdx, r10
    rdx = v5261;

    // 0x1808eaf1f: sub rdx, r9
    rdx = t89;

    // 0x1808eaf26: sub rdx, rcx
    rdx = t90;

    // 0x1808eaf33: add rsi, rdx
    rsi = t91;

    // 0x1808eaf36: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x1808eaf3e: imul rsi, r8
    rsi = t92;

    // 0x1808eaf42: add rcx, r9
    rcx = t93;

    // 0x1808eaf49: add rcx, rsi
    rcx = t94;

    // 0x1808eaf4c: mov edx, r12d
    rdx = t95;

    // 0x1808eaf4f: xor edx, 0x763b2264
    rdx = t96;

    // 0x1808eaf55: add edx, 0xd9489694
    rdx = t97;

    // 0x1808eaf5b: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x1808eaf77: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x1808eaf82: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x1808eaf90: mov rax, qword ptr [rdi + 0xf0]
    rax = v3958;

    // 0x1808eaf9e: mov r8, qword ptr [rdi + 0x120]
    r8 = v2058;

    // 0x1808eafe3: xor r11, r12
    r11 = t98;

    // 0x1808eafe6: lea rax, [r11 + r9]
    rax = t99;

    // 0x1808eaff8: sub rcx, rax
    rcx = t100;

    // 0x1808eb002: add rdi, rcx
    rdi = v5505;

    // 0x1808eb01c: seta r14b
    r14 = t101;

    // 0x1808eb020: mov rcx, r8
    rcx = v5431;

    // 0x1808eb023: sub rcx, r10
    rcx = t102;

    // 0x1808eb030: xor rsi, r12
    rsi = t103;

    // 0x1808eb033: add rsi, rcx
    rsi = t104;

    // 0x1808eb040: add rcx, rsi
    rcx = t105;

    // 0x1808eb04d: xor rax, r12
    rax = t106;

    // 0x1808eb05e: sub r9, r10
    r9 = t107;

    // 0x1808eb061: lea rdi, [r9 + r8]
    rdi = t108;

    // 0x1808eb065: mov rsi, r8
    rsi = v5431;

    // 0x1808eb068: add rdi, rax
    rdi = t109;

    // 0x1808eb06b: imul rdi, r14
    rdi = t110;

    // 0x1808eb06f: mov rax, qword ptr [rdi + r10]
    rax = t111;

    // 0x1808eb07a: imul rcx, r14
    rcx = t112;

    // 0x1808eb07e: mov r8, qword ptr [rcx + r10]
    r8 = t111;

    // 0x1808eb08c: mov rdi, r8
    rdi = v5662;

    // 0x1808eb08f: xor rdi, r10
    rdi = t113;

    // 0x1808eb092: imul rdi, r10
    rdi = t114;

    // 0x1808eb096: mov rcx, rdi
    rcx = v5675;

    // 0x1808eb099: shr rcx, 0x3c
    rcx = t115;

    // 0x1808eb09d: mov rbx, rdi
    rbx = v5675;

    // 0x1808eb0a0: shr rbx, 0x20
    rbx = t116;

    // 0x1808eb0a4: shr rbx, cl
    rbx = t117;

    // 0x1808eb0a7: xor rbx, rdi
    rbx = t118;

    // 0x1808eb0b4: mov r13, r8
    r13 = v5662;

    // 0x1808eb0b7: xor r13, r15
    r13 = t119;

    // 0x1808eb0ba: imul r13, r15
    r13 = t120;

    // 0x1808eb0be: mov rcx, r13
    rcx = v5722;

    // 0x1808eb0c1: shr rcx, 0x3c
    rcx = t121;

    // 0x1808eb0c5: mov rdi, r13
    rdi = v5722;

    // 0x1808eb0c8: shr rdi, 0x20
    rdi = t122;

    // 0x1808eb0cc: shr rdi, cl
    rdi = t123;

    // 0x1808eb0cf: imul rbx, r10
    rbx = t124;

    // 0x1808eb0d3: xor rdi, r13
    rdi = t125;

    // 0x1808eb0d6: imul rdi, r15
    rdi = t126;

    // 0x1808eb0da: xor rbx, rdi
    rbx = t127;

    // 0x1808eb0e7: mov r15, r8
    r15 = v5662;

    // 0x1808eb0ea: xor r15, r10
    r15 = t128;

    // 0x1808eb0ed: imul r15, r10
    r15 = t129;

    // 0x1808eb0f1: mov rcx, r15
    rcx = v5784;

    // 0x1808eb0f4: shr rcx, 0x3c
    rcx = t130;

    // 0x1808eb0f8: mov r13, r15
    r13 = v5784;

    // 0x1808eb0fb: shr r13, 0x20
    r13 = t131;

    // 0x1808eb0ff: shr r13, cl
    r13 = t132;

    // 0x1808eb10c: xor rcx, rbx
    rcx = t133;

    // 0x1808eb10f: xor r13, r15
    r13 = t134;

    // 0x1808eb112: imul r13, r10
    r13 = t135;

    // 0x1808eb116: xor r13, rdi
    r13 = t136;

    // 0x1808eb123: xor r10, r13
    r10 = t137;

    // 0x1808eb126: or r10, rcx
    r10 = t138;

    // 0x1808eb133: mov r15, r8
    r15 = v5662;

    // 0x1808eb136: xor r15, rbx
    r15 = t139;

    // 0x1808eb139: imul r15, rbx
    r15 = t140;

    // 0x1808eb13d: mov rcx, r15
    rcx = v5867;

    // 0x1808eb140: shr rcx, 0x3c
    rcx = t141;

    // 0x1808eb144: mov r13, r15
    r13 = v5867;

    // 0x1808eb147: shr r13, 0x20
    r13 = t142;

    // 0x1808eb14b: shr r13, cl
    r13 = t143;

    // 0x1808eb14e: xor r13, r15
    r13 = t144;

    // 0x1808eb151: imul r13, rbx
    r13 = t145;

    // 0x1808eb155: xor r13, rdi
    r13 = t146;

    // 0x1808eb162: xor rax, r13
    rax = t147;

    // 0x1808eb16f: xor rdx, r12
    rdx = t148;

    // 0x1808eb17c: sub rdi, rdx
    rdi = t149;

    // 0x1808eb17f: lea rcx, [rbp - 0x60]
    rcx = t88;

    // 0x1808eb183: lea rbx, [rdi + rcx]
    rbx = t150;

    // 0x1808eb187: sub rbx, rsi
    rbx = t151;

    // 0x1808eb18a: imul rbx, qword ptr [rbp - 8]
    rbx = t152;

    // 0x1808eb18f: lea r15, [rbp - 0x108]
    r15 = t153;

    // 0x1808eb196: sub r15, rsi
    r15 = t154;

    // 0x1808eb199: or rax, r10
    rax = t155;

    // 0x1808eb19c: setne r10b
    r10 = t156;

    // 0x1808eb1a0: mov rax, r8
    rax = v5662;

    // 0x1808eb1a3: neg rax
    rax = t157;

    // 0x1808eb1b0: and rax, r13
    rax = t158;

    // 0x1808eb1b8: sub rcx, r8
    rcx = t159;

    // 0x1808eb1bb: and rcx, r13
    rcx = t160;

    // 0x1808eb1be: mov r13, r8
    r13 = v5662;

    // 0x1808eb1c1: shr r13, 0x29
    r13 = t161;

    // 0x1808eb1c9: sbb r13d, -1
    r13 = t162;

    // 0x1808eb1d0: sbb r13d, 0
    r13 = t163;

    // 0x1808eb1d4: neg r13d
    r13 = t164;

    // 0x1808eb1d7: shr r13d, 0x16
    r13 = t165;

    // 0x1808eb1db: and r13d, 1
    r13 = t166;

    // 0x1808eb1df: shr r8, 0x3f
    r8 = t167;

    // 0x1808eb1e3: mov eax, r8d
    rax = t168;

    // 0x1808eb1e6: and al, r13b
    rax = t169;

    // 0x1808eb1e9: xor al, r13b
    rax = t170;

    // 0x1808eb1ec: xor al, 1
    rax = t171;

    // 0x1808eb1ee: and al, r10b
    rax = t172;

    // 0x1808eb1f1: and r8b, al
    r8 = t173;

    // 0x1808eb1f4: xor r8b, al
    r8 = t174;

    // 0x1808eb1f7: movzx eax, r8b
    rax = t175;

    // 0x1808eb1ff: imul r15, rax
    r15 = t176;

    // 0x1808eb203: sub rdi, rbx
    rdi = t177;

    // 0x1808eb206: add rdi, r15
    rdi = t178;

    // 0x1808eb209: add rdx, rsi
    rdx = t179;

    // 0x1808eb20c: add rdx, rbx
    rdx = t180;

    // 0x1808eb20f: imul rdi, r14
    rdi = t181;

    // 0x1808eb213: add rdx, rdi
    rdx = t182;

    // 0x1808eb220: mov rax, qword ptr [rax + rdx]
    rax = t111;

    // 0x1808eb232: xor rax, r12
    rax = t183;

    // 0x1808eb235: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5265;

    // 0x1808eb239: sub rdx, rax
    rdx = t184;

    // 0x1808eb246: add rcx, rdx
    rcx = t185;

    // 0x1808eb259: seta r15b
    r15 = t186;

    // 0x1808eb26a: setb dl
    rdx = t187;

    // 0x1808eb270: or dl, r14b
    rdx = t188;

    // 0x1808eb273: movzx edx, dl
    rdx = t189;

    // 0x1808eb276: imul rdx, rcx
    rdx = t190;

    // 0x1808eb27a: mov r8, qword ptr [rbp - 0x80]
    r8 = v5214;

    // 0x1808eb27e: add rax, r8
    rax = t191;

    // 0x1808eb281: add rax, rdx
    rax = t192;

    // 0x1808eb292: mov r13, rsi
    r13 = v5631;

    // 0x1808eb29c: mov rbx, r8
    rbx = v6290;

    // 0x1808eb29f: lea r10, [rbp - 0x60]
    r10 = t88;

    // 0x1808eb2a3: sub rbx, r10
    rbx = t193;

    // 0x1808eb2b0: xor rax, r12
    rax = t194;

    // 0x1808eb2b3: add rax, rbx
    rax = t195;

    // 0x1808eb2c0: add rcx, rax
    rcx = t196;

    // 0x1808eb2c3: imul rcx, r15
    rcx = t197;

    // 0x1808eb2d1: xor rax, r12
    rax = t198;

    // 0x1808eb2d4: add rax, rbx
    rax = t199;

    // 0x1808eb2d7: sub rax, rcx
    rax = t200;

    // 0x1808eb2e4: add rdx, rax
    rdx = t201;

    // 0x1808eb2f1: xor rax, r12
    rax = t202;

    // 0x1808eb2fe: add rsi, rax
    rsi = t203;

    // 0x1808eb305: add rcx, r10
    rcx = t204;

    // 0x1808eb308: imul rdx, r14
    rdx = t205;

    // 0x1808eb30c: mov rax, rsi
    rax = v6423;

    // 0x1808eb30f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5175;

    // 0x1808eb313: sub rax, rsi
    rax = t206;

    // 0x1808eb316: imul rax, r14
    rax = t207;

    // 0x1808eb31a: add rax, rsi
    rax = t208;

    // 0x1808eb32b: xor rax, r12
    rax = t209;

    // 0x1808eb32e: add rax, rbx
    rax = t210;

    // 0x1808eb33b: add rcx, rax
    rcx = t211;

    // 0x1808eb33e: imul rcx, r15
    rcx = t212;

    // 0x1808eb34c: xor rax, r12
    rax = t213;

    // 0x1808eb34f: add rax, rbx
    rax = t214;

    // 0x1808eb352: sub rax, rcx
    rax = t215;

    // 0x1808eb35f: add rdx, rax
    rdx = t216;

    // 0x1808eb362: mov eax, r12d
    rax = t217;

    // 0x1808eb365: xor eax, 0xa6cdcb66
    rax = t218;

    // 0x1808eb36a: add eax, 0x4b55efb4
    rax = t219;

    // 0x1808eb36f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5418;

    // 0x1808eb376: mov edi, esi
    rdi = t220;

    // 0x1808eb378: and edi, eax
    rdi = t221;

    // 0x1808eb37a: add rcx, r10
    rcx = t222;

    // 0x1808eb37d: imul rdx, r14
    rdx = t223;

    // 0x1808eb381: sub rdi, rsi
    rdi = t224;

    // 0x1808eb384: imul rdi, r14
    rdi = t225;

    // 0x1808eb388: add rdi, rsi
    rdi = t226;

    // 0x1808eb38f: add r9, r8
    r9 = t227;

    // 0x1808eb392: add r9, qword ptr [rbp - 0x40]
    r9 = t228;

    // 0x1808eb396: mov ecx, r12d
    rcx = t229;

    // 0x1808eb399: xor cl, 0xe3
    rcx = t230;

    // 0x1808eb39c: add cl, 0x42
    rcx = t231;

    // 0x1808eb39f: mov r10, qword ptr [rbp - 0x78]
    r10 = v6198;

    // 0x1808eb3a3: mov rdi, r10
    rdi = v6665;

    // 0x1808eb3a6: shr rdi, cl
    rdi = t232;

    // 0x1808eb3ba: xor rax, r12
    rax = t233;

    // 0x1808eb3bd: mov r8, r12
    r8 = v5218;

    // 0x1808eb3c0: mov rdx, rdi
    rdx = v6669;

    // 0x1808eb3c3: sub rdx, rax
    rdx = t234;

    // 0x1808eb3d0: add rsi, rdx
    rsi = t235;

    // 0x1808eb3d3: shr r13, cl
    r13 = t236;

    // 0x1808eb3da: sub r13, rdi
    r13 = t237;

    // 0x1808eb3dd: imul r13, qword ptr [rbp - 0x10]
    r13 = t238;

    // 0x1808eb3e2: add rsi, r13
    rsi = t239;

    // 0x1808eb3ef: add rdx, rax
    rdx = t240;

    // 0x1808eb3f2: imul rsi, r14
    rsi = t241;

    // 0x1808eb3f6: add rdx, rsi
    rdx = t242;

    // 0x1808eb3f9: add r11, rbx
    r11 = t243;

    // 0x1808eb406: add r11, rcx
    r11 = t244;

    // 0x1808eb409: imul r11, r15
    r11 = t245;

    // 0x1808eb40d: sub r9, r11
    r9 = t246;

    // 0x1808eb410: lea r12, [rbp - 0x60]
    r12 = t88;

    // 0x1808eb414: add r11, r12
    r11 = t247;

    // 0x1808eb417: imul r9, r14
    r9 = t248;

    // 0x1808eb429: xor rax, r8
    rax = t249;

    // 0x1808eb42c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5201;

    // 0x1808eb433: sub rdx, r12
    rdx = t250;

    // 0x1808eb436: add rdx, rax
    rdx = t251;

    // 0x1808eb443: add rax, rdx
    rax = t252;

    // 0x1808eb450: xor rsi, r8
    rsi = t253;

    // 0x1808eb457: add rsi, rbx
    rsi = t254;

    // 0x1808eb45a: imul rax, r15
    rax = t255;

    // 0x1808eb45e: mov r13, r15
    r13 = v6257;

    // 0x1808eb461: add r12, rax
    r12 = t256;

    // 0x1808eb464: sub rsi, rax
    rsi = t257;

    // 0x1808eb471: add rdx, rsi
    rdx = t258;

    // 0x1808eb474: mov eax, r8d
    rax = t259;

    // 0x1808eb477: xor eax, 0x7e26fdc5
    rax = t260;

    // 0x1808eb47c: add eax, 0x92fed917
    rax = t261;

    // 0x1808eb481: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5175;

    // 0x1808eb485: and esi, eax
    rsi = t262;

    // 0x1808eb487: mov rbx, rsi
    rbx = v6953;

    // 0x1808eb491: mov r11, qword ptr [rbp - 0x50]
    r11 = v5490;

    // 0x1808eb495: add r11, rcx
    r11 = t263;

    // 0x1808eb4a6: mov r8, r10
    r8 = v6665;

    // 0x1808eb4a9: xor r8, rsi
    r8 = t264;

    // 0x1808eb4ac: imul r8, rsi
    r8 = t265;

    // 0x1808eb4b0: mov rcx, r8
    rcx = v7005;

    // 0x1808eb4b3: shr rcx, 0x3c
    rcx = t266;

    // 0x1808eb4b7: mov rdi, r8
    rdi = v7005;

    // 0x1808eb4ba: shr rdi, 0x20
    rdi = t267;

    // 0x1808eb4be: shr rdi, cl
    rdi = t268;

    // 0x1808eb4cb: mov r9, r10
    r9 = v6665;

    // 0x1808eb4ce: mov r15, r10
    r15 = v6665;

    // 0x1808eb4d1: xor r9, rax
    r9 = t269;

    // 0x1808eb4d4: imul r9, rax
    r9 = t270;

    // 0x1808eb4d8: mov rcx, r9
    rcx = v7047;

    // 0x1808eb4db: shr rcx, 0x3c
    rcx = t271;

    // 0x1808eb4df: mov r10, r9
    r10 = v7047;

    // 0x1808eb4e2: shr r10, 0x20
    r10 = t272;

    // 0x1808eb4e6: shr r10, cl
    r10 = t273;

    // 0x1808eb4e9: xor rdi, r8
    rdi = t274;

    // 0x1808eb4ec: imul rdi, rsi
    rdi = t275;

    // 0x1808eb4f0: xor r10, r9
    r10 = t276;

    // 0x1808eb4f3: imul r10, rax
    r10 = t277;

    // 0x1808eb4f7: xor r10, rdi
    r10 = t278;

    // 0x1808eb504: add rsi, r10
    rsi = t279;

    // 0x1808eb511: mov r8, r15
    r8 = v7038;

    // 0x1808eb514: xor r8, rax
    r8 = t280;

    // 0x1808eb517: imul r8, rax
    r8 = t281;

    // 0x1808eb51b: mov rcx, r8
    rcx = v7126;

    // 0x1808eb51e: shr rcx, 0x3c
    rcx = t282;

    // 0x1808eb522: mov r9, r8
    r9 = v7126;

    // 0x1808eb525: shr r9, 0x20
    r9 = t283;

    // 0x1808eb529: shr r9, cl
    r9 = t284;

    // 0x1808eb52c: xor r9, r8
    r9 = t285;

    // 0x1808eb52f: imul r9, rax
    r9 = t286;

    // 0x1808eb533: xor r9, rdi
    r9 = t287;

    // 0x1808eb540: xor r8, r9
    r8 = t288;

    // 0x1808eb54d: mov r9, r15
    r9 = v7038;

    // 0x1808eb550: xor r9, rax
    r9 = t289;

    // 0x1808eb553: imul r9, rax
    r9 = t290;

    // 0x1808eb557: mov rcx, r9
    rcx = v7193;

    // 0x1808eb55a: shr rcx, 0x3c
    rcx = t291;

    // 0x1808eb55e: mov r10, r9
    r10 = v7193;

    // 0x1808eb561: shr r10, 0x20
    r10 = t292;

    // 0x1808eb565: shr r10, cl
    r10 = t293;

    // 0x1808eb568: xor r10, r9
    r10 = t294;

    // 0x1808eb56b: imul r10, rax
    r10 = t295;

    // 0x1808eb56f: xor r10, rdi
    r10 = t296;

    // 0x1808eb57c: xor rax, r10
    rax = t297;

    // 0x1808eb583: imul rdx, r14
    rdx = t298;

    // 0x1808eb587: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5505;

    // 0x1808eb58e: lea r9, [rcx + rbx]
    r9 = t299;

    // 0x1808eb592: imul r9, r14
    r9 = t300;

    // 0x1808eb596: add r9, r11
    r9 = t301;

    // 0x1808eb59b: or rax, r8
    rax = t302;

    // 0x1808eb59e: sete bl
    rbx = t303;

    // 0x1808eb5ab: mov r8, r15
    r8 = v7038;

    // 0x1808eb5ae: xor r8, rax
    r8 = t304;

    // 0x1808eb5b1: imul r8, rax
    r8 = t305;

    // 0x1808eb5b5: mov rcx, r8
    rcx = v7307;

    // 0x1808eb5b8: shr rcx, 0x3c
    rcx = t306;

    // 0x1808eb5bc: mov r10, r8
    r10 = v7307;

    // 0x1808eb5bf: shr r10, 0x20
    r10 = t307;

    // 0x1808eb5c3: shr r10, cl
    r10 = t308;

    // 0x1808eb5ca: xor r10, r8
    r10 = t309;

    // 0x1808eb5cd: imul r10, rax
    r10 = t310;

    // 0x1808eb5d1: xor r10, rdi
    r10 = t311;

    // 0x1808eb5e3: sete al
    rax = t312;

    // 0x1808eb5f0: mov r8, qword ptr [rbp - 0x70]
    r8 = v5446;

    // 0x1808eb5f4: mov rdi, r8
    rdi = v7386;

    // 0x1808eb5f7: xor rdi, rdx
    rdi = v7384;

    // 0x1808eb5fe: mov rcx, rdi
    rcx = v7397;

    // 0x1808eb605: mov r9, rdi
    r9 = v7397;

    // 0x1808eb60f: and eax, ebx
    rax = t313;

    // 0x1808eb611: imul rax, rsi
    rax = t314;

    // 0x1808eb626: mov rdi, r8
    rdi = v7386;

    // 0x1808eb629: xor rdi, rdx
    rdi = v7449;

    // 0x1808eb630: mov rcx, rdi
    rcx = v7460;

    // 0x1808eb637: mov rsi, rdi
    rsi = v7460;

    // 0x1808eb655: mov rdi, r8
    rdi = v7386;

    // 0x1808eb658: mov r11, r8
    r11 = v7386;

    // 0x1808eb65b: xor rdi, rdx
    rdi = v7507;

    // 0x1808eb662: mov rcx, rdi
    rcx = v7520;

    // 0x1808eb669: mov r8, rdi
    r8 = v7520;

    // 0x1808eb697: mov r12, qword ptr [rbp - 0x68]
    r12 = v6696;

    // 0x1808eb69b: mov edi, r12d
    rdi = t315;

    // 0x1808eb69e: mov r10, qword ptr [rbp - 8]
    r10 = v5246;

    // 0x1808eb6a2: and edi, r10d
    rdi = t316;

    // 0x1808eb6b6: sub rbx, rax
    rbx = t317;

    // 0x1808eb6b9: add rbx, 0x44d58
    rbx = t318;

    // 0x1808eb6c0: imul rbx, rdi
    rbx = t319;

    // 0x1808eb6d5: mov r8, r11
    r8 = v7511;

    // 0x1808eb6d8: mov r14, r11
    r14 = v7511;

    // 0x1808eb6db: xor r8, rdi
    r8 = v7642;

    // 0x1808eb6e2: mov rcx, r8
    rcx = v7655;

    // 0x1808eb6e9: mov r11, r8
    r11 = v7655;

    // 0x1808eb6fa: mov rdi, r10
    rdi = v7590;

    // 0x1808eb716: mov r10, rsi
    r10 = v7728;

    // 0x1808eb727: mov r8, r14
    r8 = v7646;

    // 0x1808eb72a: xor r8, rdi
    r8 = v7734;

    // 0x1808eb731: mov rcx, r8
    rcx = v7745;

    // 0x1808eb738: mov r11, r8
    r11 = v7745;

    // 0x1808eb745: mov r14, r10
    r14 = v7774;

    // 0x1808eb756: add rbx, rax
    rbx = t320;

    // 0x1808eb759: sub r11, rbx
    r11 = t321;

    // 0x1808eb766: add r10, r11
    r10 = t322;

    // 0x1808eb773: mov rax, qword ptr [rbp - 0x88]
    rax = v5366;

    // 0x1808eb77a: mov r8, rax
    r8 = v7840;

    // 0x1808eb77d: xor r8, rdi
    r8 = t323;

    // 0x1808eb780: imul r8, rdi
    r8 = t324;

    // 0x1808eb784: mov rcx, r8
    rcx = v7851;

    // 0x1808eb787: shr rcx, 0x3c
    rcx = t325;

    // 0x1808eb78b: mov rsi, r8
    rsi = v7851;

    // 0x1808eb78e: shr rsi, 0x20
    rsi = t326;

    // 0x1808eb792: shr rsi, cl
    rsi = t327;

    // 0x1808eb799: add r10, rbx
    r10 = v7812;

    // 0x1808eb79c: xor rsi, r8
    rsi = t328;

    // 0x1808eb79f: imul rsi, rdi
    rsi = t329;

    // 0x1808eb7a3: mov rdi, rax
    rdi = v7840;

    // 0x1808eb7a6: xor rdi, rdx
    rdi = t330;

    // 0x1808eb7a9: imul rdi, rdx
    rdi = t331;

    // 0x1808eb7ad: mov rcx, rdi
    rcx = v7912;

    // 0x1808eb7b0: shr rcx, 0x3c
    rcx = t332;

    // 0x1808eb7b4: mov r8, rdi
    r8 = v7912;

    // 0x1808eb7b7: shr r8, 0x20
    r8 = t333;

    // 0x1808eb7bb: shr r8, cl
    r8 = t334;

    // 0x1808eb7be: xor r8, rdi
    r8 = t335;

    // 0x1808eb7c1: imul r8, rdx
    r8 = t336;

    // 0x1808eb7c5: xor r8, rsi
    r8 = t337;

    // 0x1808eb7d2: xor rdx, r8
    rdx = t338;

    // 0x1808eb7df: mov r9, rax
    r9 = v7840;

    // 0x1808eb7e2: xor r9, r8
    r9 = t339;

    // 0x1808eb7e5: imul r9, r8
    r9 = t340;

    // 0x1808eb7e9: mov rcx, r9
    rcx = v7979;

    // 0x1808eb7ec: shr rcx, 0x3c
    rcx = t341;

    // 0x1808eb7f0: mov rdi, r9
    rdi = v7979;

    // 0x1808eb7f3: shr rdi, 0x20
    rdi = t342;

    // 0x1808eb7f7: shr rdi, cl
    rdi = t343;

    // 0x1808eb7fa: xor rdi, r9
    rdi = t344;

    // 0x1808eb7fd: imul rdi, r8
    rdi = t345;

    // 0x1808eb801: xor rdi, rsi
    rdi = t346;

    // 0x1808eb80e: mov r9, rax
    r9 = v7840;

    // 0x1808eb811: mov r14, rax
    r14 = v7840;

    // 0x1808eb814: xor r9, r8
    r9 = t347;

    // 0x1808eb817: imul r9, r8
    r9 = t348;

    // 0x1808eb81b: mov rcx, r9
    rcx = v8039;

    // 0x1808eb81e: shr rcx, 0x3c
    rcx = t349;

    // 0x1808eb822: mov r11, r9
    r11 = v8039;

    // 0x1808eb825: shr r11, 0x20
    r11 = t350;

    // 0x1808eb829: shr r11, cl
    r11 = t351;

    // 0x1808eb836: xor rcx, rdi
    rcx = t352;

    // 0x1808eb839: or rcx, rdx
    rcx = t353;

    // 0x1808eb83c: xor r11, r9
    r11 = t354;

    // 0x1808eb83f: imul r11, r8
    r11 = t355;

    // 0x1808eb843: xor r11, rsi
    r11 = t356;

    // 0x1808eb850: xor rdx, r11
    rdx = t357;

    // 0x1808eb853: mov ebx, r13d
    rbx = t358;

    // 0x1808eb856: and bl, r12b
    rbx = t359;

    // 0x1808eb863: sub r15, r10
    r15 = t360;

    // 0x1808eb866: movzx eax, bl
    rax = t361;

    // 0x1808eb870: imul r15, rax
    r15 = t362;

    // 0x1808eb877: or rdx, rcx
    rdx = t363;

    // 0x1808eb87a: sete r8b
    r8 = t364;

    // 0x1808eb888: mov rdi, r14
    rdi = v8030;

    // 0x1808eb88b: xor rdi, rdx
    rdi = t365;

    // 0x1808eb88e: imul rdi, rdx
    rdi = t366;

    // 0x1808eb892: mov rcx, rdi
    rcx = v8177;

    // 0x1808eb895: shr rcx, 0x3c
    rcx = t367;

    // 0x1808eb899: mov rbx, rdi
    rbx = v8177;

    // 0x1808eb89c: shr rbx, 0x20
    rbx = t368;

    // 0x1808eb8a0: shr rbx, cl
    rbx = t369;

    // 0x1808eb8a3: and r8d, r13d
    r8 = t370;

    // 0x1808eb8a6: xor rbx, rdi
    rbx = t371;

    // 0x1808eb8a9: imul rbx, rdx
    rbx = t372;

    // 0x1808eb8ad: xor rbx, rsi
    rbx = t373;

    // 0x1808eb8b0: lea rsi, [r10 + r15]
    rsi = t374;

    // 0x1808eb8b4: sub rbx, rsi
    rbx = t375;

    // 0x1808eb8c1: add r11, rbx
    r11 = t376;

    // 0x1808eb8ce: mov r9, qword ptr [rbp - 0x30]
    r9 = v5392;

    // 0x1808eb8d2: mov r13, r9
    r13 = v8254;

    // 0x1808eb8d5: xor r13, rdi
    r13 = t377;

    // 0x1808eb8d8: imul r13, rdi
    r13 = t378;

    // 0x1808eb8dc: mov rcx, r13
    rcx = v8265;

    // 0x1808eb8df: shr rcx, 0x3c
    rcx = t379;

    // 0x1808eb8e3: mov rdx, r13
    rdx = v8265;

    // 0x1808eb8e6: shr rdx, 0x20
    rdx = t380;

    // 0x1808eb8ea: shr rdx, cl
    rdx = t381;

    // 0x1808eb8f7: mov rbx, r9
    rbx = v8254;

    // 0x1808eb8fa: xor rbx, r14
    rbx = t382;

    // 0x1808eb8fd: imul rbx, r14
    rbx = t383;

    // 0x1808eb901: mov rcx, rbx
    rcx = v8305;

    // 0x1808eb904: shr rcx, 0x3c
    rcx = t384;

    // 0x1808eb908: mov rax, rbx
    rax = v8305;

    // 0x1808eb90b: shr rax, 0x20
    rax = t385;

    // 0x1808eb90f: shr rax, cl
    rax = t386;

    // 0x1808eb912: xor rdx, r13
    rdx = t387;

    // 0x1808eb915: imul rdx, rdi
    rdx = t388;

    // 0x1808eb919: xor rax, rbx
    rax = t389;

    // 0x1808eb91c: imul rax, r14
    rax = t390;

    // 0x1808eb920: xor rdx, rax
    rdx = t391;

    // 0x1808eb92d: xor rdi, rdx
    rdi = t392;

    // 0x1808eb93a: mov rbx, r9
    rbx = v8254;

    // 0x1808eb93d: xor rbx, rdx
    rbx = t393;

    // 0x1808eb940: imul rbx, rdx
    rbx = t394;

    // 0x1808eb944: mov rcx, rbx
    rcx = v8383;

    // 0x1808eb947: shr rcx, 0x3c
    rcx = t395;

    // 0x1808eb94b: mov r14, rbx
    r14 = v8383;

    // 0x1808eb94e: shr r14, 0x20
    r14 = t396;

    // 0x1808eb952: shr r14, cl
    r14 = t397;

    // 0x1808eb955: xor r14, rbx
    r14 = t398;

    // 0x1808eb958: imul r14, rdx
    r14 = t399;

    // 0x1808eb95c: xor r14, rax
    r14 = t400;

    // 0x1808eb969: xor rdx, r14
    rdx = t401;

    // 0x1808eb96c: or rdx, rdi
    rdx = t402;

    // 0x1808eb979: xor r9, rdi
    r9 = t403;

    // 0x1808eb97c: imul r9, rdi
    r9 = t404;

    // 0x1808eb980: mov rcx, r9
    rcx = v8455;

    // 0x1808eb983: shr rcx, 0x3c
    rcx = t405;

    // 0x1808eb987: mov rbx, r9
    rbx = v8455;

    // 0x1808eb98a: shr rbx, 0x20
    rbx = t406;

    // 0x1808eb98e: shr rbx, cl
    rbx = t407;

    // 0x1808eb991: xor rbx, r9
    rbx = t408;

    // 0x1808eb994: imul rbx, rdi
    rbx = t409;

    // 0x1808eb998: xor rbx, rax
    rbx = t410;

    // 0x1808eb9a5: xor rax, rbx
    rax = t411;

    // 0x1808eb9a8: imul r11, r8
    r11 = t412;

    // 0x1808eb9ac: mov rdi, r12
    rdi = v7585;

    // 0x1808eb9af: mov ecx, edi
    rcx = t413;

    // 0x1808eb9b1: mov r9, qword ptr [rbp - 0x20]
    r9 = v5560;

    // 0x1808eb9b5: and cl, r9b
    rcx = t414;

    // 0x1808eb9b8: or rax, rdx
    rax = t415;

    // 0x1808eb9bb: sete al
    rax = t416;

    // 0x1808eb9be: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6135;

    // 0x1808eb9c2: or dl, al
    rdx = t417;

    // 0x1808eb9c4: movzx r12d, dl
    r12 = t418;

    // 0x1808eb9c8: and r12d, r9d
    r12 = t419;

    // 0x1808eb9cf: neg rsi
    rsi = t420;

    // 0x1808eb9d2: sub rsi, r11
    rsi = t421;

    // 0x1808eb9df: add rax, rsi
    rax = t422;

    // 0x1808eb9e2: add r10, qword ptr [rbp - 0x18]
    r10 = t423;

    // 0x1808eb9e6: add r10, r15
    r10 = t424;

    // 0x1808eb9e9: add r10, r11
    r10 = t425;

    // 0x1808eb9f6: add rdx, r10
    rdx = t426;

    // 0x1808eb9f9: movzx ecx, cl
    rcx = t427;

    // 0x1808eba00: or r12, rcx
    r12 = t428;

    // 0x1808eba03: imul rax, r12
    rax = t429;

    // 0x1808eba07: add rdx, rax
    rdx = t430;

    // 0x1808eba0a: mov r9, rdx
    r9 = v8656;

    // 0x1808eba1b: xor rax, rdi
    rax = t431;

    // 0x1808eba1e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5175;

    // 0x1808eba22: mov rcx, rbx
    rcx = v8686;

    // 0x1808eba25: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5214;

    // 0x1808eba29: sub rcx, rsi
    rcx = t432;

    // 0x1808eba2c: sub rcx, rax
    rcx = t433;

    // 0x1808eba39: add rdx, rcx
    rdx = t434;

    // 0x1808eba3c: mov ecx, edi
    rcx = t435;

    // 0x1808eba3e: mov r15, rdi
    r15 = v8515;

    // 0x1808eba41: not cl
    rcx = t436;

    // 0x1808eba43: or cl, byte ptr [rbp - 0x28]
    rcx = t437;

    // 0x1808eba46: movzx edi, cl
    rdi = t438;

    // 0x1808eba49: and edi, 1
    rdi = t439;

    // 0x1808eba50: mov rcx, r12
    rcx = v8645;

    // 0x1808eba53: or rcx, r8
    rcx = t440;

    // 0x1808eba5a: or rcx, rdi
    rcx = t441;

    // 0x1808eba5d: imul rcx, rdx
    rcx = t442;

    // 0x1808eba6e: add r14, rax
    r14 = t443;

    // 0x1808eba71: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5216;

    // 0x1808eba7c: add rcx, r14
    rcx = t444;

    // 0x1808eba83: mov rcx, qword ptr [rbp - 8]
    rcx = v7774;

    // 0x1808eba87: or rcx, qword ptr [rbp - 0xb0]
    rcx = v7593;

    // 0x1808eba98: xor rax, r15
    rax = t445;

    // 0x1808ebaa5: add rdx, rax
    rdx = t446;

    // 0x1808ebab2: xor rsi, r15
    rsi = t447;

    // 0x1808ebab5: mov r10, r15
    r10 = v8721;

    // 0x1808ebab8: mov rax, rsi
    rax = v8866;

    // 0x1808ebabb: neg rax
    rax = t448;

    // 0x1808ebabe: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5188;

    // 0x1808ebac5: sub r9, rsi
    r9 = t449;

    // 0x1808ebad2: add r9, rdi
    r9 = t450;

    // 0x1808ebad5: mov rdi, rcx
    rdi = v8838;

    // 0x1808ebad8: mov r15, rcx
    r15 = v8838;

    // 0x1808ebadb: imul rdi, r9
    rdi = t451;

    // 0x1808ebadf: mov rcx, rax
    rcx = v8877;

    // 0x1808ebae2: sub rcx, rdi
    rcx = t452;

    // 0x1808ebae5: add rdx, rcx
    rdx = t453;

    // 0x1808ebae8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8133;

    // 0x1808ebaef: imul rdx, r11
    rdx = t454;

    // 0x1808ebaf3: mov ecx, r10d
    rcx = t455;

    // 0x1808ebaf6: xor cl, 0xbb
    rcx = t456;

    // 0x1808ebaf9: mov r10, rbx
    r10 = v8686;

    // 0x1808ebafc: shr r10, cl
    r10 = t457;

    // 0x1808ebaff: sub rax, rdx
    rax = t458;

    // 0x1808ebb02: add rax, r10
    rax = t459;

    // 0x1808ebb05: sub r9, rdx
    r9 = t460;

    // 0x1808ebb08: sub r9, rdi
    r9 = t461;

    // 0x1808ebb0b: imul r9, r8
    r9 = t462;

    // 0x1808ebb0f: sub rax, rdi
    rax = t463;

    // 0x1808ebb12: sub rax, r9
    rax = t464;

    // 0x1808ebb15: mov rcx, r9
    rcx = v8988;

    // 0x1808ebb22: add rax, r9
    rax = t465;

    // 0x1808ebb25: add rdi, rsi
    rdi = t466;

    // 0x1808ebb28: add rdi, rdx
    rdi = t467;

    // 0x1808ebb2b: add rdi, rcx
    rdi = t468;

    // 0x1808ebb38: add rcx, rdi
    rcx = t469;

    // 0x1808ebb3b: imul rax, r12
    rax = t470;

    // 0x1808ebb3f: add rcx, rax
    rcx = t471;

    // 0x1808ebb46: mov r9, qword ptr [rbp - 0x58]
    r9 = v5302;

    // 0x1808ebb4a: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5631;

    // 0x1808ebb51: sub r9, r10
    r9 = t472;

    // 0x1808ebb58: mov rax, r15
    rax = v8907;

    // 0x1808ebb5b: imul rax, r9
    rax = t473;

    // 0x1808ebb5f: mov rdx, r9
    rdx = v9081;

    // 0x1808ebb66: sub r14, r10
    r14 = t474;

    // 0x1808ebb69: sub r14, rax
    r14 = t475;

    // 0x1808ebb6c: imul r14, r11
    r14 = t476;

    // 0x1808ebb70: lea rcx, [rax + r10]
    rcx = t477;

    // 0x1808ebb74: add rax, r14
    rax = t478;

    // 0x1808ebb77: sub rdx, rax
    rdx = t479;

    // 0x1808ebb7a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5645;

    // 0x1808ebb81: sub rsi, rcx
    rsi = t480;

    // 0x1808ebb84: lea rax, [rcx + r14]
    rax = t481;

    // 0x1808ebb88: sub rsi, r14
    rsi = t482;

    // 0x1808ebb8b: imul rdx, r8
    rdx = t483;

    // 0x1808ebb8f: add rax, rdx
    rax = t484;

    // 0x1808ebb92: sub rsi, rdx
    rsi = t485;

    // 0x1808ebb95: imul rsi, r12
    rsi = t486;

    // 0x1808ebb99: add rsi, rax
    rsi = t487;

    // 0x1808ebba0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5366;

    // 0x1808ebba7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6198;

    // 0x1808ebbab: sub rsi, rdi
    rsi = t488;

    // 0x1808ebbae: mov rdx, r15
    rdx = v8907;

    // 0x1808ebbb1: imul rdx, rsi
    rdx = t489;

    // 0x1808ebbbf: mov r15, qword ptr [rbp - 0x68]
    r15 = v6696;

    // 0x1808ebbc3: xor r14, r15
    r14 = t490;

    // 0x1808ebbc6: lea rcx, [rdi + rdx]
    rcx = t491;

    // 0x1808ebbca: mov rax, r14
    rax = v9242;

    // 0x1808ebbcd: sub rax, rcx
    rax = t492;

    // 0x1808ebbda: add rax, r9
    rax = t493;

    // 0x1808ebbdd: imul rax, r11
    rax = t494;

    // 0x1808ebbe1: add rdx, rax
    rdx = t495;

    // 0x1808ebbe4: sub rsi, rdx
    rsi = t496;

    // 0x1808ebbec: and rdi, rdx
    rdi = t497;

    // 0x1808ebbef: sub rdi, rcx
    rdi = t498;

    // 0x1808ebbf2: sub rdi, rax
    rdi = t499;

    // 0x1808ebbf5: and rdx, r10
    rdx = t500;

    // 0x1808ebbf8: sub rdx, rcx
    rdx = t501;

    // 0x1808ebbfb: sub rdx, rax
    rdx = t502;

    // 0x1808ebbfe: add rax, rcx
    rax = t503;

    // 0x1808ebc01: imul rsi, r8
    rsi = t504;

    // 0x1808ebc05: sub rdi, rsi
    rdi = t505;

    // 0x1808ebc08: sub rdx, rsi
    rdx = t506;

    // 0x1808ebc0b: add rax, rsi
    rax = t507;

    // 0x1808ebc0e: imul rdi, qword ptr [rbp - 0x18]
    rdi = t508;

    // 0x1808ebc13: sub rdx, rdi
    rdx = t509;

    // 0x1808ebc16: add rax, rdi
    rax = t510;

    // 0x1808ebc19: imul rdx, qword ptr [rbp - 0x10]
    rdx = t511;

    // 0x1808ebc1e: add rax, rdx
    rax = t512;

    // 0x1808ebc28: mov rax, qword ptr [rbp - 0xe8]
    rax = v5379;

    // 0x1808ebc2f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6423;

    // 0x1808ebc33: sub rcx, rax
    rcx = v9420;

    // 0x1808ebc36: imul rcx, r12
    rcx = t513;

    // 0x1808ebc3a: add rcx, rax
    rcx = v9430;

    // 0x1808ebc44: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5405;

    // 0x1808ebc4b: sub rdi, rbx
    rdi = t514;

    // 0x1808ebc4e: mov r9, r8
    r9 = v8207;

    // 0x1808ebc51: or r9, r11
    r9 = t515;

    // 0x1808ebc54: mov rcx, r15
    rcx = v9240;

    // 0x1808ebc57: xor cl, 0xe0
    rcx = t516;

    // 0x1808ebc5a: add cl, 0x4b
    rcx = t517;

    // 0x1808ebc5d: mov r15, qword ptr [rbp - 0x90]
    r15 = v5418;

    // 0x1808ebc64: mov rdx, r15
    rdx = v9489;

    // 0x1808ebc67: shr rdx, cl
    rdx = t518;

    // 0x1808ebc6a: mov rsi, r9
    rsi = v9465;

    // 0x1808ebc6d: mov rax, qword ptr [rbp - 8]
    rax = v8907;

    // 0x1808ebc71: or rsi, rax
    rsi = t519;

    // 0x1808ebc74: imul rsi, rdi
    rsi = t520;

    // 0x1808ebc82: sub rcx, r14
    rcx = t521;

    // 0x1808ebc85: add r15, rcx
    r15 = t522;

    // 0x1808ebc88: add rcx, rdx
    rcx = t523;

    // 0x1808ebc8b: sub rdx, rbx
    rdx = t524;

    // 0x1808ebc8e: sub rdx, rsi
    rdx = t525;

    // 0x1808ebc91: imul rdx, r12
    rdx = t526;

    // 0x1808ebc95: add rdx, rsi
    rdx = t527;

    // 0x1808ebc98: add rdx, rbx
    rdx = t528;

    // 0x1808ebca2: or r8, qword ptr [rbp - 0x20]
    r8 = t529;

    // 0x1808ebca6: mov rdx, r15
    rdx = v9525;

    // 0x1808ebca9: imul rdx, r8
    rdx = t530;

    // 0x1808ebcad: sub rcx, rdx
    rcx = t531;

    // 0x1808ebcb0: add rdx, r14
    rdx = t532;

    // 0x1808ebcbd: add rdx, rsi
    rdx = t533;

    // 0x1808ebcc0: imul rcx, r12
    rcx = t534;

    // 0x1808ebcc4: add rdx, rcx
    rdx = t535;

    // 0x1808ebcce: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5446;

    // 0x1808ebcd2: sub rdx, r10
    rdx = t536;

    // 0x1808ebcd5: imul rdx, rax
    rdx = t537;

    // 0x1808ebcd9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9081;

    // 0x1808ebcdd: sub rcx, rdx
    rcx = t538;

    // 0x1808ebce0: imul rcx, r11
    rcx = t539;

    // 0x1808ebce4: add rcx, rdx
    rcx = t540;

    // 0x1808ebce7: add r10, rcx
    r10 = t541;

    // 0x1808ebcea: neg rcx
    rcx = t542;

    // 0x1808ebced: imul rcx, qword ptr [rbp - 0x28]
    rcx = t543;

    // 0x1808ebcf2: add rcx, r10
    rcx = t544;

    // 0x1808ebcfc: imul r8, qword ptr [rbp - 0xf8]
    r8 = t545;

    // 0x1808ebd04: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5505;

    // 0x1808ebd0b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6669;

    // 0x1808ebd12: add rdx, rcx
    rdx = t546;

    // 0x1808ebd15: sub rdx, r8
    rdx = t547;

    // 0x1808ebd18: imul rdx, qword ptr [rbp - 0x18]
    rdx = t548;

    // 0x1808ebd1d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6718;

    // 0x1808ebd21: add rsi, rcx
    rsi = t549;

    // 0x1808ebd24: sub rsi, r8
    rsi = t550;

    // 0x1808ebd27: sub rsi, rdx
    rsi = t551;

    // 0x1808ebd2a: imul rsi, qword ptr [rbp - 0x10]
    rsi = t552;

    // 0x1808ebd2f: add r8, qword ptr [rbp - 0x50]
    r8 = t553;

    // 0x1808ebd33: add r8, rdx
    r8 = t554;

    // 0x1808ebd36: add r8, rsi
    r8 = t555;

    // 0x1808ebd40: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5433;

    // 0x1808ebd47: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6953;

    // 0x1808ebd4e: sub rdx, rcx
    rdx = v9820;

    // 0x1808ebd51: imul rdx, r12
    rdx = t556;

    // 0x1808ebd55: add rdx, rcx
    rdx = v9830;

    // 0x1808ebd69: imul rcx, rax
    rcx = t557;

    // 0x1808ebd77: imul rax, rdx
    rax = t558;

    // 0x1808ebd85: add rdx, rax
    rdx = t559;

    // 0x1808ebd88: imul rdx, r9
    rdx = t560;

    // 0x1808ebd8c: sub rax, rdx
    rax = t561;

    // 0x1808ebd8f: mov rsi, rax
    rsi = v9879;

    // 0x1808ebd9c: add rax, rsi
    rax = t562;

    // 0x1808ebd9f: imul rax, r12
    rax = t563;

    // 0x1808ebda3: add rcx, qword ptr [rbp - 0xa0]
    rcx = t564;

    // 0x1808ebdaa: add rcx, rdx
    rcx = t565;

    // 0x1808ebdad: add rcx, rax
    rcx = t566;

    // 0x1808ebdba: add rax, rcx
    rax = t567;

    // 0x1808ebdbd: add rax, qword ptr [rbp - 0x30]
    rax = t568;

    // 0x1808ebdc1: mov r12, r13
    r12 = v8804;

    // 0x1808ebdc4: add rsp, 0x108
    rsp = t569;

    // 0x1808ebdcb: pop rbp
    rbp = v4235;
    rsp = t570;

    // 0x1803ecbc3: mov rsp, r12
    rsp = v9945;

    // 0x1803ecbc6: call 0x180390039
    rsp = t571;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8817;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9058;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9201;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9399;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9434;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9569;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9631;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9706;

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
    rax = v9799;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9834;

    // 0x180390124: ret
    rsp = t572;

    // 0x1803ecbcb: lea rsp, [rsp + 0x1c0]
    rsp = t573;

    // 0x1803ecbd3: ret
    rsp = t574;

    // 0x1803a7e88: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7e;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7e8d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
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
    *(uint8_t*)0x7fff001fee7f = t582;
    *(uint8_t*)0x7fff001fee7e = t583;
    *(uint8_t*)0x7fff001fee7d = t584;
    *(uint8_t*)0x7fff001fee7c = t585;
    *(uint8_t*)0x7fff001fee7b = t586;
    *(uint8_t*)0x7fff001fee7a = t587;
    *(uint8_t*)0x7fff001fee79 = t588;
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
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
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
    *(uint8_t*)0x7fff001feebf = t596;
    *(uint8_t*)0x7fff001feebe = t597;
    *(uint8_t*)0x7fff001feebd = t598;
    *(uint8_t*)0x7fff001feebc = t599;
    *(uint8_t*)0x7fff001feebb = t600;
    *(uint8_t*)0x7fff001feeba = t601;
    *(uint8_t*)0x7fff001feeb9 = t602;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t603;
    *(uint8_t*)0x7fff001feec6 = t604;
    *(uint8_t*)0x7fff001feec5 = t605;
    *(uint8_t*)0x7fff001feec4 = t606;
    *(uint8_t*)0x7fff001feec3 = t607;
    *(uint8_t*)0x7fff001feec2 = t608;
    *(uint8_t*)0x7fff001feec1 = t609;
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
    *(uint8_t*)0x7fff001feee7 = t610;
    *(uint8_t*)0x7fff001feee6 = t611;
    *(uint8_t*)0x7fff001feee5 = t612;
    *(uint8_t*)0x7fff001feee4 = t613;
    *(uint8_t*)0x7fff001feee3 = t614;
    *(uint8_t*)0x7fff001feee2 = t615;
    *(uint8_t*)0x7fff001feee1 = t616;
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
    *(uint8_t*)0x7fff001feeff = t617;
    *(uint8_t*)0x7fff001feefe = t618;
    *(uint8_t*)0x7fff001feefd = t619;
    *(uint8_t*)0x7fff001feefc = t620;
    *(uint8_t*)0x7fff001feefb = t621;
    *(uint8_t*)0x7fff001feefa = t622;
    *(uint8_t*)0x7fff001feef9 = t623;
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
    *(uint8_t*)0x7fff001fef0f = t624;
    *(uint8_t*)0x7fff001fef0e = t625;
    *(uint8_t*)0x7fff001fef0d = t626;
    *(uint8_t*)0x7fff001fef0c = t627;
    *(uint8_t*)0x7fff001fef0b = t628;
    *(uint8_t*)0x7fff001fef0a = t629;
    *(uint8_t*)0x7fff001fef09 = t630;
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
    *(uint8_t*)0x7fff001fef37 = t631;
    *(uint8_t*)0x7fff001fef36 = t632;
    *(uint8_t*)0x7fff001fef35 = t633;
    *(uint8_t*)0x7fff001fef34 = t634;
    *(uint8_t*)0x7fff001fef33 = t635;
    *(uint8_t*)0x7fff001fef32 = t636;
    *(uint8_t*)0x7fff001fef31 = t637;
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
    *(uint8_t*)0x7fff001fef67 = t638;
    *(uint8_t*)0x7fff001fef66 = t639;
    *(uint8_t*)0x7fff001fef65 = t640;
    *(uint8_t*)0x7fff001fef64 = t641;
    *(uint8_t*)0x7fff001fef63 = t642;
    *(uint8_t*)0x7fff001fef62 = t643;
    *(uint8_t*)0x7fff001fef61 = t644;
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
    *(uint8_t*)0x7fff001fef7f = t645;
    *(uint8_t*)0x7fff001fef7e = t646;
    *(uint8_t*)0x7fff001fef7d = t647;
    *(uint8_t*)0x7fff001fef7c = t648;
    *(uint8_t*)0x7fff001fef7b = t649;
    *(uint8_t*)0x7fff001fef7a = t650;
    *(uint8_t*)0x7fff001fef79 = t651;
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
    *(uint8_t*)0x7fff001fefbf = t652;
    *(uint8_t*)0x7fff001fefbe = t653;
    *(uint8_t*)0x7fff001fefbd = t654;
    *(uint8_t*)0x7fff001fefbc = t655;
    *(uint8_t*)0x7fff001fefbb = t656;
    *(uint8_t*)0x7fff001fefba = t657;
    *(uint8_t*)0x7fff001fefb9 = t658;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a7e97: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b67de5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b67df6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1800d8271: push rbp
    *(uint8_t*)0x7fff001fee37 = t652;
    *(uint8_t*)0x7fff001fee36 = t653;
    *(uint8_t*)0x7fff001fee35 = t654;
    *(uint8_t*)0x7fff001fee34 = t655;
    *(uint8_t*)0x7fff001fee33 = t656;
    *(uint8_t*)0x7fff001fee32 = t657;
    *(uint8_t*)0x7fff001fee31 = t658;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1800d829d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f8d40c69b93e09e;

    // 0x1800d82b0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xca;
    *(uint8_t*)0x7fff001fee26 = 0x9b;
    *(uint8_t*)0x7fff001fee25 = 0xd5;
    *(uint8_t*)0x7fff001fee24 = 0x4a;
    *(uint8_t*)0x7fff001fee23 = 0x9d;
    *(uint8_t*)0x7fff001fee22 = 0x29;
    *(uint8_t*)0x7fff001fee21 = 0xe4;
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x1800d82e5: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2876;

    // 0x1800d8430: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x5;
    *(uint64_t*)0x7fff001fee10 = v3241;

    // 0x1800d8477: cmp rdi, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x1800d847e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xcd;
    *(uint8_t*)0x7fff001fee0e = 0x2c;
    *(uint8_t*)0x7fff001fee0d = 0x90;
    *(uint8_t*)0x7fff001fee0c = 0xcf;
    *(uint8_t*)0x7fff001fee0b = 0x48;
    *(uint8_t*)0x7fff001fee0a = 0xc2;
    *(uint8_t*)0x7fff001fee09 = 0x24;
    *(uint64_t*)0x7fff001fee08 = v3345;

    // 0x1800d8487: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t660;
    *(uint8_t*)0x7fff001fee06 = t661;
    *(uint8_t*)0x7fff001fee05 = t662;
    *(uint8_t*)0x7fff001fee04 = t663;
    *(uint8_t*)0x7fff001fee03 = t664;
    *(uint8_t*)0x7fff001fee02 = t665;
    *(uint8_t*)0x7fff001fee01 = t666;
    *(uint64_t*)0x7fff001fee00 = v3358;

    // 0x1800d8490: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v3371;

    // 0x1800d849c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t667;
    *(uint8_t*)0x7fff001fedfe = t668;
    *(uint8_t*)0x7fff001fedfd = t669;
    *(uint8_t*)0x7fff001fedfc = t670;
    *(uint8_t*)0x7fff001fedfb = t671;
    *(uint8_t*)0x7fff001fedfa = t672;
    *(uint8_t*)0x7fff001fedf9 = t673;
    *(uint64_t*)0x7fff001fedf8 = v3384;

    // 0x1800d84a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3397;

    // 0x1800d84b4: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v3412;

    // 0x1800d84bc: and r9d, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x1800d85ca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a225c1c12cc2c3e;

    // 0x1800d8661: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v3885;

    // 0x1800d8665: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v3914;

    // 0x1800d8678: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t689;
    *(uint8_t*)0x7fff001fef36 = t690;
    *(uint8_t*)0x7fff001fef35 = t691;
    *(uint8_t*)0x7fff001fef34 = t692;
    *(uint8_t*)0x7fff001fef33 = t693;
    *(uint8_t*)0x7fff001fef32 = t694;
    *(uint8_t*)0x7fff001fef31 = t695;
    *(uint64_t*)0x7fff001fef30 = v3958;

    // 0x1800d8692: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v3993;

    // 0x1800d86cf: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v4055;

    // 0x1800d871b: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v4145;

    // 0x1800d8731: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0xd9;
    *(uint64_t*)0x7fff001fefe8 = v4176;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v4239;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff387 = 0x0;
    *(uint8_t*)0x7fff001ff386 = 0x0;
    *(uint8_t*)0x7fff001ff385 = 0x0;
    *(uint8_t*)0x7fff001ff384 = 0x0;
    *(uint8_t*)0x7fff001ff383 = 0x0;
    *(uint8_t*)0x7fff001ff382 = 0x0;
    *(uint8_t*)0x7fff001ff381 = 0x0;
    *(uint8_t*)0x7fff001ff380 = 0x0;
    *(uint128_t*)0x7fff001ff378 = 0x0;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff367 = v2633;
    *(uint8_t*)0x7fff001ff366 = v2634;
    *(uint8_t*)0x7fff001ff365 = v2635;
    *(uint8_t*)0x7fff001ff364 = v2636;
    *(uint8_t*)0x7fff001ff363 = v2637;
    *(uint8_t*)0x7fff001ff362 = v2638;
    *(uint8_t*)0x7fff001ff361 = v2639;
    *(uint8_t*)0x7fff001ff360 = v2640;
    *(uint8_t*)0x7fff001ff35f = v4002;
    *(uint8_t*)0x7fff001ff35e = v4003;
    *(uint8_t*)0x7fff001ff35d = v4004;
    *(uint8_t*)0x7fff001ff35c = v4005;
    *(uint8_t*)0x7fff001ff35b = v4006;
    *(uint8_t*)0x7fff001ff35a = v4007;
    *(uint8_t*)0x7fff001ff359 = v4008;
    *(uint128_t*)0x7fff001ff358 = v4325;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint8_t*)0x7fff001ff350 = 0x0;
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint128_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint128_t*)0x7fff001ff338 = 0x0;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff327 = v2554;
    *(uint8_t*)0x7fff001ff326 = v2555;
    *(uint8_t*)0x7fff001ff325 = v2556;
    *(uint8_t*)0x7fff001ff324 = v2557;
    *(uint8_t*)0x7fff001ff323 = v2558;
    *(uint8_t*)0x7fff001ff322 = v2559;
    *(uint8_t*)0x7fff001ff321 = v2560;
    *(uint8_t*)0x7fff001ff320 = v2561;
    *(uint8_t*)0x7fff001ff31f = v2535;
    *(uint8_t*)0x7fff001ff31e = v2536;
    *(uint8_t*)0x7fff001ff31d = v2537;
    *(uint8_t*)0x7fff001ff31c = v2538;
    *(uint8_t*)0x7fff001ff31b = v2539;
    *(uint8_t*)0x7fff001ff31a = v2540;
    *(uint8_t*)0x7fff001ff319 = v2541;
    *(uint128_t*)0x7fff001ff318 = v4446;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff317 = v2543;
    *(uint8_t*)0x7fff001ff316 = v2544;
    *(uint8_t*)0x7fff001ff315 = v2545;
    *(uint8_t*)0x7fff001ff314 = v2546;
    *(uint8_t*)0x7fff001ff313 = v2547;
    *(uint8_t*)0x7fff001ff312 = v2548;
    *(uint8_t*)0x7fff001ff311 = v2549;
    *(uint8_t*)0x7fff001ff310 = v2550;
    *(uint8_t*)0x7fff001ff30f = v2524;
    *(uint8_t*)0x7fff001ff30e = v2525;
    *(uint8_t*)0x7fff001ff30d = v2526;
    *(uint8_t*)0x7fff001ff30c = v2527;
    *(uint8_t*)0x7fff001ff30b = v2528;
    *(uint8_t*)0x7fff001ff30a = v2529;
    *(uint8_t*)0x7fff001ff309 = v2530;
    *(uint128_t*)0x7fff001ff308 = v4477;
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
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2e7 = v2475;
    *(uint8_t*)0x7fff001ff2e6 = v2476;
    *(uint8_t*)0x7fff001ff2e5 = v2477;
    *(uint8_t*)0x7fff001ff2e4 = v2478;
    *(uint8_t*)0x7fff001ff2e3 = v2479;
    *(uint8_t*)0x7fff001ff2e2 = v2480;
    *(uint8_t*)0x7fff001ff2e1 = v2481;
    *(uint8_t*)0x7fff001ff2e0 = v2482;
    *(uint8_t*)0x7fff001ff2df = v3967;
    *(uint8_t*)0x7fff001ff2de = v3968;
    *(uint8_t*)0x7fff001ff2dd = v3969;
    *(uint8_t*)0x7fff001ff2dc = v3970;
    *(uint8_t*)0x7fff001ff2db = v3971;
    *(uint8_t*)0x7fff001ff2da = v3972;
    *(uint8_t*)0x7fff001ff2d9 = v3973;
    *(uint128_t*)0x7fff001ff2d8 = v4568;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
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
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2b7 = v2415;
    *(uint8_t*)0x7fff001ff2b6 = v2416;
    *(uint8_t*)0x7fff001ff2b5 = v2417;
    *(uint8_t*)0x7fff001ff2b4 = v2418;
    *(uint8_t*)0x7fff001ff2b3 = v2419;
    *(uint8_t*)0x7fff001ff2b2 = v2420;
    *(uint8_t*)0x7fff001ff2b1 = v2421;
    *(uint8_t*)0x7fff001ff2af = v2401;
    *(uint8_t*)0x7fff001ff2ae = v2402;
    *(uint8_t*)0x7fff001ff2ad = v2403;
    *(uint8_t*)0x7fff001ff2ac = v2404;
    *(uint8_t*)0x7fff001ff2ab = v2405;
    *(uint8_t*)0x7fff001ff2aa = v2406;
    *(uint8_t*)0x7fff001ff2a9 = v2407;
    *(uint128_t*)0x7fff001ff2a8 = v4659;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2a7 = v2376;
    *(uint8_t*)0x7fff001ff2a6 = v2377;
    *(uint8_t*)0x7fff001ff2a5 = v2378;
    *(uint8_t*)0x7fff001ff2a4 = v2379;
    *(uint8_t*)0x7fff001ff2a3 = v2380;
    *(uint8_t*)0x7fff001ff2a2 = v2381;
    *(uint8_t*)0x7fff001ff2a1 = v2382;
    *(uint8_t*)0x7fff001ff2a0 = v2383;
    *(uint8_t*)0x7fff001ff29f = v2357;
    *(uint8_t*)0x7fff001ff29e = v2358;
    *(uint8_t*)0x7fff001ff29d = v2359;
    *(uint8_t*)0x7fff001ff29c = v2360;
    *(uint8_t*)0x7fff001ff29b = v2361;
    *(uint8_t*)0x7fff001ff29a = v2362;
    *(uint8_t*)0x7fff001ff299 = v2363;
    *(uint128_t*)0x7fff001ff298 = v4690;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff297 = v2365;
    *(uint8_t*)0x7fff001ff296 = v2366;
    *(uint8_t*)0x7fff001ff295 = v2367;
    *(uint8_t*)0x7fff001ff294 = v2368;
    *(uint8_t*)0x7fff001ff293 = v2369;
    *(uint8_t*)0x7fff001ff292 = v2370;
    *(uint8_t*)0x7fff001ff291 = v2371;
    *(uint8_t*)0x7fff001ff290 = v2372;
    *(uint8_t*)0x7fff001ff28f = v2346;
    *(uint8_t*)0x7fff001ff28e = v2347;
    *(uint8_t*)0x7fff001ff28d = v2348;
    *(uint8_t*)0x7fff001ff28c = v2349;
    *(uint8_t*)0x7fff001ff28b = v2350;
    *(uint8_t*)0x7fff001ff28a = v2351;
    *(uint8_t*)0x7fff001ff289 = v2352;
    *(uint128_t*)0x7fff001ff288 = v4721;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff277 = v2316;
    *(uint8_t*)0x7fff001ff276 = v2317;
    *(uint8_t*)0x7fff001ff275 = v2318;
    *(uint8_t*)0x7fff001ff274 = v2319;
    *(uint8_t*)0x7fff001ff273 = v2320;
    *(uint8_t*)0x7fff001ff272 = v2321;
    *(uint8_t*)0x7fff001ff271 = v2322;
    *(uint8_t*)0x7fff001ff26f = v2305;
    *(uint8_t*)0x7fff001ff26e = v2306;
    *(uint8_t*)0x7fff001ff26d = v2307;
    *(uint8_t*)0x7fff001ff26c = v2308;
    *(uint8_t*)0x7fff001ff26b = v2309;
    *(uint8_t*)0x7fff001ff26a = v2310;
    *(uint8_t*)0x7fff001ff269 = v2311;
    *(uint128_t*)0x7fff001ff268 = v4782;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v2294;
    *(uint8_t*)0x7fff001ff266 = v2295;
    *(uint8_t*)0x7fff001ff265 = v2296;
    *(uint8_t*)0x7fff001ff264 = v2297;
    *(uint8_t*)0x7fff001ff263 = v2298;
    *(uint8_t*)0x7fff001ff262 = v2299;
    *(uint8_t*)0x7fff001ff261 = v2300;
    *(uint8_t*)0x7fff001ff25f = v2275;
    *(uint8_t*)0x7fff001ff25e = v2276;
    *(uint8_t*)0x7fff001ff25d = v2277;
    *(uint8_t*)0x7fff001ff25c = v2278;
    *(uint8_t*)0x7fff001ff25b = v2279;
    *(uint8_t*)0x7fff001ff25a = v2280;
    *(uint8_t*)0x7fff001ff259 = v2281;
    *(uint128_t*)0x7fff001ff258 = v4813;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x1;
    *(uint8_t*)0x7fff001ff23b = 0x7f;
    *(uint8_t*)0x7fff001ff23a = 0xff;
    *(uint8_t*)0x7fff001ff239 = 0xb6;
    *(uint128_t*)0x7fff001ff238 = 0x17fffb669;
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
    *(bytes<0>*)<sym> = t712;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff227 = v2165;
    *(uint8_t*)0x7fff001ff226 = v2166;
    *(uint8_t*)0x7fff001ff225 = v2167;
    *(uint8_t*)0x7fff001ff224 = v2168;
    *(uint8_t*)0x7fff001ff223 = v2169;
    *(uint8_t*)0x7fff001ff222 = v2170;
    *(uint8_t*)0x7fff001ff221 = v2171;
    *(uint8_t*)0x7fff001ff21f = v2146;
    *(uint8_t*)0x7fff001ff21e = v2147;
    *(uint8_t*)0x7fff001ff21d = v2148;
    *(uint8_t*)0x7fff001ff21c = v2149;
    *(uint8_t*)0x7fff001ff21b = v2150;
    *(uint8_t*)0x7fff001ff21a = v2151;
    *(uint8_t*)0x7fff001ff219 = v2152;
    *(uint128_t*)0x7fff001ff218 = v4934;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t713;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v3934;
    *(uint8_t*)0x7fff001ff1f6 = v3935;
    *(uint8_t*)0x7fff001ff1f5 = v3936;
    *(uint8_t*)0x7fff001ff1f4 = v3937;
    *(uint8_t*)0x7fff001ff1f3 = v3938;
    *(uint8_t*)0x7fff001ff1f2 = v3939;
    *(uint8_t*)0x7fff001ff1f1 = v3940;
    *(uint8_t*)0x7fff001ff1ef = v3923;
    *(uint8_t*)0x7fff001ff1ee = v3924;
    *(uint8_t*)0x7fff001ff1ed = v3925;
    *(uint8_t*)0x7fff001ff1ec = v3926;
    *(uint8_t*)0x7fff001ff1eb = v3927;
    *(uint8_t*)0x7fff001ff1ea = v3928;
    *(uint8_t*)0x7fff001ff1e9 = v3929;
    *(uint128_t*)0x7fff001ff1e8 = v5025;

    // 0x180d70a8f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff1ef = t714;
    *(uint8_t*)0x7fff001ff1ee = t715;
    *(uint8_t*)0x7fff001ff1ed = t716;
    *(uint8_t*)0x7fff001ff1ec = t717;
    *(uint8_t*)0x7fff001ff1eb = t718;
    *(uint8_t*)0x7fff001ff1ea = t719;
    *(uint8_t*)0x7fff001ff1e9 = t720;
    *(uint64_t*)0x7fff001ff1e8 = v5080;

    // 0x180d70aa0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff38f = t721;
    *(uint8_t*)0x7fff001ff38e = t722;
    *(uint8_t*)0x7fff001ff38d = t723;
    *(uint8_t*)0x7fff001ff38c = t724;
    *(uint8_t*)0x7fff001ff38b = t725;
    *(uint8_t*)0x7fff001ff38a = t726;
    *(uint8_t*)0x7fff001ff389 = t727;
    *(uint64_t*)0x7fff001ff388 = v5101;

    // 0x1808eaeab: push rbp
    *(uint8_t*)0x7fff001ff1d7 = t728;
    *(uint8_t*)0x7fff001ff1d6 = t729;
    *(uint8_t*)0x7fff001ff1d5 = t730;
    *(uint8_t*)0x7fff001ff1d4 = t731;
    *(uint8_t*)0x7fff001ff1d3 = t732;
    *(uint8_t*)0x7fff001ff1d2 = t733;
    *(uint8_t*)0x7fff001ff1d1 = t734;
    *(uint64_t*)0x7fff001ff1d0 = v4235;

    // 0x1808eaeba: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001ff1bf = t735;
    *(uint8_t*)0x7fff001ff1be = t736;
    *(uint8_t*)0x7fff001ff1bd = t737;
    *(uint8_t*)0x7fff001ff1bc = t738;
    *(uint8_t*)0x7fff001ff1bb = t739;
    *(uint8_t*)0x7fff001ff1ba = t740;
    *(uint8_t*)0x7fff001ff1b9 = t741;
    *(uint64_t*)0x7fff001ff1b8 = v5162;

    // 0x1808eaec3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001ff18f = t742;
    *(uint8_t*)0x7fff001ff18e = t743;
    *(uint8_t*)0x7fff001ff18d = t744;
    *(uint8_t*)0x7fff001ff18c = t745;
    *(uint8_t*)0x7fff001ff18b = t746;
    *(uint8_t*)0x7fff001ff18a = t747;
    *(uint8_t*)0x7fff001ff189 = t748;
    *(uint64_t*)0x7fff001ff188 = v5175;

    // 0x1808eaecc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001ff0f7 = t749;
    *(uint8_t*)0x7fff001ff0f6 = t750;
    *(uint8_t*)0x7fff001ff0f5 = t751;
    *(uint8_t*)0x7fff001ff0f4 = t752;
    *(uint8_t*)0x7fff001ff0f3 = t753;
    *(uint8_t*)0x7fff001ff0f2 = t754;
    *(uint8_t*)0x7fff001ff0f1 = t755;
    *(uint64_t*)0x7fff001ff0f0 = v5188;

    // 0x1808eaed8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x1;
    *(uint8_t*)0x7fff001ff133 = 0x7f;
    *(uint8_t*)0x7fff001ff132 = 0xff;
    *(uint8_t*)0x7fff001ff131 = 0xb6;
    *(uint64_t*)0x7fff001ff130 = v5201;

    // 0x1808eaf0b: cmp r12, rax
    *(bytes<0>*)<sym> = t756;

    // 0x1808eaf14: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001ff1c8 = v5246;

    // 0x1808eaf22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001ff19f = t757;
    *(uint8_t*)0x7fff001ff19e = t758;
    *(uint8_t*)0x7fff001ff19d = t759;
    *(uint8_t*)0x7fff001ff19c = t760;
    *(uint8_t*)0x7fff001ff19b = t761;
    *(uint8_t*)0x7fff001ff19a = t762;
    *(uint8_t*)0x7fff001ff199 = t763;
    *(uint64_t*)0x7fff001ff198 = v5265;

    // 0x1808eaf3a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001ff17f = t764;
    *(uint8_t*)0x7fff001ff17e = t765;
    *(uint8_t*)0x7fff001ff17d = t766;
    *(uint8_t*)0x7fff001ff17c = t767;
    *(uint8_t*)0x7fff001ff17b = t768;
    *(uint8_t*)0x7fff001ff17a = t769;
    *(uint8_t*)0x7fff001ff179 = t770;
    *(uint64_t*)0x7fff001ff178 = v5302;

    // 0x1808eaf45: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x7f;
    *(uint8_t*)0x7fff001ff154 = 0xff;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x1f;
    *(uint8_t*)0x7fff001ff151 = 0xf0;
    *(uint64_t*)0x7fff001ff150 = v5214;

    // 0x1808eaf4c: mov edx, r12d
    *(bytes<0>*)<sym> = t771;

    // 0x1808eaf4f: xor edx, 0x763b2264
    *(bytes<0>*)<sym> = t772;

    // 0x1808eaf55: add edx, 0xd9489694
    *(bytes<0>*)<sym> = t773;

    // 0x1808eaf62: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001ff14f = t774;
    *(uint8_t*)0x7fff001ff14e = t775;
    *(uint8_t*)0x7fff001ff14d = t776;
    *(uint8_t*)0x7fff001ff14c = t777;
    *(uint8_t*)0x7fff001ff14b = t778;
    *(uint8_t*)0x7fff001ff14a = t779;
    *(uint8_t*)0x7fff001ff149 = t780;
    *(uint64_t*)0x7fff001ff148 = v5366;

    // 0x1808eaf70: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v5379;

    // 0x1808eaf7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff1a7 = t781;
    *(uint8_t*)0x7fff001ff1a6 = t782;
    *(uint8_t*)0x7fff001ff1a5 = t783;
    *(uint8_t*)0x7fff001ff1a4 = t784;
    *(uint8_t*)0x7fff001ff1a3 = t785;
    *(uint8_t*)0x7fff001ff1a2 = t786;
    *(uint8_t*)0x7fff001ff1a1 = t787;
    *(uint64_t*)0x7fff001ff1a0 = v5392;

    // 0x1808eaf89: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001ff0e7 = t788;
    *(uint8_t*)0x7fff001ff0e6 = t789;
    *(uint8_t*)0x7fff001ff0e5 = t790;
    *(uint8_t*)0x7fff001ff0e4 = t791;
    *(uint8_t*)0x7fff001ff0e3 = t792;
    *(uint8_t*)0x7fff001ff0e2 = t793;
    *(uint8_t*)0x7fff001ff0e1 = t794;
    *(uint64_t*)0x7fff001ff0e0 = v5405;

    // 0x1808eaf97: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001ff147 = t795;
    *(uint8_t*)0x7fff001ff146 = t796;
    *(uint8_t*)0x7fff001ff145 = t797;
    *(uint8_t*)0x7fff001ff144 = t798;
    *(uint8_t*)0x7fff001ff143 = t799;
    *(uint8_t*)0x7fff001ff142 = t800;
    *(uint8_t*)0x7fff001ff141 = t801;
    *(uint64_t*)0x7fff001ff140 = v5418;

    // 0x1808eafac: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v5433;

    // 0x1808eafba: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v5446;

    // 0x1808eafbe: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001ff107 = t802;
    *(uint8_t*)0x7fff001ff106 = t803;
    *(uint8_t*)0x7fff001ff105 = t804;
    *(uint8_t*)0x7fff001ff104 = t805;
    *(uint8_t*)0x7fff001ff103 = t806;
    *(uint8_t*)0x7fff001ff102 = t807;
    *(uint8_t*)0x7fff001ff101 = t808;
    *(uint64_t*)0x7fff001ff100 = v5216;

    // 0x1808eafd6: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff173 = t809;
    *(uint8_t*)0x7fff001ff172 = t810;
    *(uint8_t*)0x7fff001ff171 = t811;
    *(uint32_t*)0x7fff001ff170 = v5357;

    // 0x1808eafea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001ff187 = t812;
    *(uint8_t*)0x7fff001ff186 = t813;
    *(uint8_t*)0x7fff001ff185 = t814;
    *(uint8_t*)0x7fff001ff184 = t815;
    *(uint8_t*)0x7fff001ff183 = t816;
    *(uint8_t*)0x7fff001ff182 = t817;
    *(uint8_t*)0x7fff001ff181 = t818;
    *(uint64_t*)0x7fff001ff180 = v5490;

    // 0x1808eaffb: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001ff13f = t819;
    *(uint8_t*)0x7fff001ff13e = t820;
    *(uint8_t*)0x7fff001ff13d = t821;
    *(uint8_t*)0x7fff001ff13c = t822;
    *(uint8_t*)0x7fff001ff13b = t823;
    *(uint8_t*)0x7fff001ff13a = t824;
    *(uint8_t*)0x7fff001ff139 = t825;
    *(uint64_t*)0x7fff001ff138 = v5505;

    // 0x1808eb005: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001ff0df = t826;
    *(uint8_t*)0x7fff001ff0de = t827;
    *(uint8_t*)0x7fff001ff0dd = t828;
    *(uint8_t*)0x7fff001ff0dc = t829;
    *(uint8_t*)0x7fff001ff0db = t830;
    *(uint8_t*)0x7fff001ff0da = t831;
    *(uint8_t*)0x7fff001ff0d9 = t832;
    *(uint64_t*)0x7fff001ff0d8 = v5524;

    // 0x1808eb019: cmp r12, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x1808eb050: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff197 = t834;
    *(uint8_t*)0x7fff001ff196 = t835;
    *(uint8_t*)0x7fff001ff195 = t836;
    *(uint8_t*)0x7fff001ff194 = t837;
    *(uint8_t*)0x7fff001ff193 = t838;
    *(uint8_t*)0x7fff001ff192 = t839;
    *(uint8_t*)0x7fff001ff191 = t840;
    *(uint64_t*)0x7fff001ff190 = v5601;

    // 0x1808eb073: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = v5475;
    *(uint8_t*)0x7fff001ff0fa = v5476;
    *(uint8_t*)0x7fff001ff0f9 = v5477;
    *(uint64_t*)0x7fff001ff0f8 = v5645;

    // 0x1808eb1c5: cmp rax, 1
    *(bytes<0>*)<sym> = t841;

    // 0x1808eb1c9: sbb r13d, -1
    *(bytes<0>*)<sym> = t842;

    // 0x1808eb1cd: cmp rcx, rax
    *(bytes<0>*)<sym> = t843;

    // 0x1808eb1d0: sbb r13d, 0
    *(bytes<0>*)<sym> = t844;

    // 0x1808eb1d4: neg r13d
    *(bytes<0>*)<sym> = t845;

    // 0x1808eb1d7: shr r13d, 0x16
    *(bytes<0>*)<sym> = t846;

    // 0x1808eb1db: and r13d, 1
    *(bytes<0>*)<sym> = t847;

    // 0x1808eb1e3: mov eax, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x1808eb1f7: movzx eax, r8b
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x1808eb1fb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff1c7 = t851;
    *(uint8_t*)0x7fff001ff1c6 = t852;
    *(uint8_t*)0x7fff001ff1c5 = t853;
    *(uint8_t*)0x7fff001ff1c4 = t854;
    *(uint8_t*)0x7fff001ff1c3 = t855;
    *(uint8_t*)0x7fff001ff1c2 = t856;
    *(uint8_t*)0x7fff001ff1c1 = t857;
    *(uint64_t*)0x7fff001ff1c0 = v6135;

    // 0x1808eb224: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = v5475;
    *(uint8_t*)0x7fff001ff15a = v5476;
    *(uint8_t*)0x7fff001ff159 = v5477;
    *(uint64_t*)0x7fff001ff158 = v6198;

    // 0x1808eb256: cmp r12, rdx
    *(bytes<0>*)<sym> = t858;

    // 0x1808eb267: cmp r12, rdx
    *(bytes<0>*)<sym> = t859;

    // 0x1808eb273: movzx edx, dl
    *(bytes<0>*)<sym> = t860;
    *(bytes<0>*)<sym> = t861;

    // 0x1808eb28e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff177 = t862;
    *(uint8_t*)0x7fff001ff176 = t863;
    *(uint8_t*)0x7fff001ff175 = t864;
    *(uint8_t*)0x7fff001ff174 = t865;
    *(uint8_t*)0x7fff001ff173 = t866;
    *(uint8_t*)0x7fff001ff172 = t867;
    *(uint8_t*)0x7fff001ff171 = t868;
    *(uint64_t*)0x7fff001ff170 = v5631;

    // 0x1808eb295: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001ff11f = t862;
    *(uint8_t*)0x7fff001ff11e = t863;
    *(uint8_t*)0x7fff001ff11d = t864;
    *(uint8_t*)0x7fff001ff11c = t865;
    *(uint8_t*)0x7fff001ff11b = t866;
    *(uint8_t*)0x7fff001ff11a = t867;
    *(uint8_t*)0x7fff001ff119 = t868;
    *(uint64_t*)0x7fff001ff118 = v5631;

    // 0x1808eb301: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001ff19f = t869;
    *(uint8_t*)0x7fff001ff19e = t870;
    *(uint8_t*)0x7fff001ff19d = t871;
    *(uint8_t*)0x7fff001ff19c = t872;
    *(uint8_t*)0x7fff001ff19b = t873;
    *(uint8_t*)0x7fff001ff19a = t874;
    *(uint8_t*)0x7fff001ff199 = t875;
    *(uint64_t*)0x7fff001ff198 = v6423;

    // 0x1808eb31d: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff177 = t876;
    *(uint8_t*)0x7fff001ff176 = t877;
    *(uint8_t*)0x7fff001ff175 = t878;
    *(uint8_t*)0x7fff001ff174 = t879;
    *(uint8_t*)0x7fff001ff173 = t880;
    *(uint8_t*)0x7fff001ff172 = t881;
    *(uint8_t*)0x7fff001ff171 = t882;
    *(uint64_t*)0x7fff001ff170 = v6470;

    // 0x1808eb362: mov eax, r12d
    *(bytes<0>*)<sym> = t771;

    // 0x1808eb365: xor eax, 0xa6cdcb66
    *(bytes<0>*)<sym> = t883;

    // 0x1808eb36a: add eax, 0x4b55efb4
    *(bytes<0>*)<sym> = t884;

    // 0x1808eb376: mov edi, esi
    *(bytes<0>*)<sym> = t885;

    // 0x1808eb378: and edi, eax
    *(bytes<0>*)<sym> = t886;

    // 0x1808eb38b: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff177 = t887;
    *(uint8_t*)0x7fff001ff176 = t888;
    *(uint8_t*)0x7fff001ff175 = t889;
    *(uint8_t*)0x7fff001ff174 = t890;
    *(uint8_t*)0x7fff001ff173 = t891;
    *(uint8_t*)0x7fff001ff172 = t892;
    *(uint8_t*)0x7fff001ff171 = t893;
    *(uint64_t*)0x7fff001ff170 = v6612;

    // 0x1808eb396: mov ecx, r12d
    *(bytes<0>*)<sym> = t771;

    // 0x1808eb3a9: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001ff10f = t894;
    *(uint8_t*)0x7fff001ff10e = t895;
    *(uint8_t*)0x7fff001ff10d = t896;
    *(uint8_t*)0x7fff001ff10c = t897;
    *(uint8_t*)0x7fff001ff10b = t898;
    *(uint8_t*)0x7fff001ff10a = t899;
    *(uint8_t*)0x7fff001ff109 = t900;
    *(uint64_t*)0x7fff001ff108 = v6669;

    // 0x1808eb3d6: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001ff197 = t901;
    *(uint8_t*)0x7fff001ff196 = t902;
    *(uint8_t*)0x7fff001ff195 = t903;
    *(uint8_t*)0x7fff001ff194 = t904;
    *(uint8_t*)0x7fff001ff193 = t905;
    *(uint8_t*)0x7fff001ff192 = t906;
    *(uint8_t*)0x7fff001ff191 = t907;
    *(uint64_t*)0x7fff001ff190 = v6718;

    // 0x1808eb41b: mov qword ptr [r9 + r11], rdx
    *(uint8_t*)0x7fff001ff177 = t908;
    *(uint8_t*)0x7fff001ff176 = t909;
    *(uint8_t*)0x7fff001ff175 = t910;
    *(uint8_t*)0x7fff001ff174 = t911;
    *(uint8_t*)0x7fff001ff173 = t912;
    *(uint8_t*)0x7fff001ff172 = t913;
    *(uint8_t*)0x7fff001ff171 = t914;
    *(uint64_t*)0x7fff001ff170 = v6770;

    // 0x1808eb453: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001ff16f = t915;
    *(uint8_t*)0x7fff001ff16e = t916;
    *(uint8_t*)0x7fff001ff16d = t917;
    *(uint8_t*)0x7fff001ff16c = t918;
    *(uint8_t*)0x7fff001ff16b = t919;
    *(uint8_t*)0x7fff001ff16a = t920;
    *(uint8_t*)0x7fff001ff169 = t921;
    *(uint64_t*)0x7fff001ff168 = v6696;

    // 0x1808eb474: mov eax, r8d
    *(bytes<0>*)<sym> = t922;

    // 0x1808eb477: xor eax, 0x7e26fdc5
    *(bytes<0>*)<sym> = t923;

    // 0x1808eb47c: add eax, 0x92fed917
    *(bytes<0>*)<sym> = t924;

    // 0x1808eb485: and esi, eax
    *(bytes<0>*)<sym> = t925;

    // 0x1808eb48a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001ff117 = t926;
    *(uint8_t*)0x7fff001ff116 = t927;
    *(uint8_t*)0x7fff001ff115 = t928;
    *(uint8_t*)0x7fff001ff114 = t929;
    *(uint8_t*)0x7fff001ff113 = t930;
    *(uint8_t*)0x7fff001ff112 = t931;
    *(uint8_t*)0x7fff001ff111 = t932;
    *(uint64_t*)0x7fff001ff110 = v6953;

    // 0x1808eb498: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001ff187 = t933;
    *(uint8_t*)0x7fff001ff186 = t934;
    *(uint8_t*)0x7fff001ff185 = t935;
    *(uint8_t*)0x7fff001ff184 = t936;
    *(uint8_t*)0x7fff001ff183 = t937;
    *(uint8_t*)0x7fff001ff182 = t938;
    *(uint8_t*)0x7fff001ff181 = t939;
    *(uint64_t*)0x7fff001ff180 = v6975;

    // 0x1808eb57f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001ff1b0 = v5560;

    // 0x1808eb5c6: mov qword ptr [rdx + r12], r9
    *(uint8_t*)0x7fff001ff177 = t940;
    *(uint8_t*)0x7fff001ff176 = t941;
    *(uint8_t*)0x7fff001ff175 = t942;
    *(uint8_t*)0x7fff001ff174 = t943;
    *(uint8_t*)0x7fff001ff173 = t944;
    *(uint8_t*)0x7fff001ff172 = t945;
    *(uint8_t*)0x7fff001ff171 = t946;
    *(uint64_t*)0x7fff001ff170 = v7272;

    // 0x1808eb5e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t947;

    // 0x1808eb60f: and eax, ebx
    *(bytes<0>*)<sym> = t948;

    // 0x1808eb69b: mov edi, r12d
    *(bytes<0>*)<sym> = t949;

    // 0x1808eb6a2: and edi, r10d
    *(bytes<0>*)<sym> = t950;

    // 0x1808eb6a5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001ff127 = t951;
    *(uint8_t*)0x7fff001ff126 = t952;
    *(uint8_t*)0x7fff001ff125 = t953;
    *(uint8_t*)0x7fff001ff124 = t954;
    *(uint8_t*)0x7fff001ff123 = t955;
    *(uint8_t*)0x7fff001ff122 = t956;
    *(uint8_t*)0x7fff001ff121 = t957;
    *(uint64_t*)0x7fff001ff120 = v7593;

    // 0x1808eb70f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb1d9edfd0be00d3f;

    // 0x1808eb748: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001ff1c8 = v7774;

    // 0x1808eb853: mov ebx, r13d
    *(bytes<0>*)<sym> = t958;

    // 0x1808eb866: movzx eax, bl
    *(bytes<0>*)<sym> = t959;
    *(bytes<0>*)<sym> = t960;

    // 0x1808eb869: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001ff12f = t961;
    *(uint8_t*)0x7fff001ff12e = t962;
    *(uint8_t*)0x7fff001ff12d = t963;
    *(uint8_t*)0x7fff001ff12c = t964;
    *(uint8_t*)0x7fff001ff12b = t965;
    *(uint8_t*)0x7fff001ff12a = t966;
    *(uint8_t*)0x7fff001ff129 = t967;
    *(uint64_t*)0x7fff001ff128 = v8133;

    // 0x1808eb8a3: and r8d, r13d
    *(bytes<0>*)<sym> = t968;

    // 0x1808eb9af: mov ecx, edi
    *(bytes<0>*)<sym> = t969;

    // 0x1808eb9c4: movzx r12d, dl
    *(bytes<0>*)<sym> = t970;
    *(bytes<0>*)<sym> = t971;

    // 0x1808eb9c8: and r12d, r9d
    *(bytes<0>*)<sym> = t972;

    // 0x1808eb9cb: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001ff1c7 = t973;
    *(uint8_t*)0x7fff001ff1c6 = t974;
    *(uint8_t*)0x7fff001ff1c5 = t975;
    *(uint8_t*)0x7fff001ff1c4 = t976;
    *(uint8_t*)0x7fff001ff1c3 = t977;
    *(uint8_t*)0x7fff001ff1c2 = t978;
    *(uint8_t*)0x7fff001ff1c1 = t979;
    *(uint64_t*)0x7fff001ff1c0 = v8552;

    // 0x1808eb9f9: movzx ecx, cl
    *(bytes<0>*)<sym> = t980;
    *(bytes<0>*)<sym> = t981;

    // 0x1808eb9fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff1bf = t982;
    *(uint8_t*)0x7fff001ff1be = t983;
    *(uint8_t*)0x7fff001ff1bd = t984;
    *(uint8_t*)0x7fff001ff1bc = t985;
    *(uint8_t*)0x7fff001ff1bb = t986;
    *(uint8_t*)0x7fff001ff1ba = t987;
    *(uint8_t*)0x7fff001ff1b9 = t988;
    *(uint64_t*)0x7fff001ff1b8 = v8632;

    // 0x1808eba0d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001ff1a7 = t989;
    *(uint8_t*)0x7fff001ff1a6 = t990;
    *(uint8_t*)0x7fff001ff1a5 = t991;
    *(uint8_t*)0x7fff001ff1a4 = t992;
    *(uint8_t*)0x7fff001ff1a3 = t993;
    *(uint8_t*)0x7fff001ff1a2 = t994;
    *(uint8_t*)0x7fff001ff1a1 = t995;
    *(uint64_t*)0x7fff001ff1a0 = v8656;

    // 0x1808eba3c: mov ecx, edi
    *(bytes<0>*)<sym> = t969;

    // 0x1808eba46: movzx edi, cl
    *(bytes<0>*)<sym> = t996;
    *(bytes<0>*)<sym> = t997;

    // 0x1808eba49: and edi, 1
    *(bytes<0>*)<sym> = t998;

    // 0x1808eba4c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001ff1b7 = t999;
    *(uint8_t*)0x7fff001ff1b6 = t1000;
    *(uint8_t*)0x7fff001ff1b5 = t1001;
    *(uint8_t*)0x7fff001ff1b4 = t1002;
    *(uint8_t*)0x7fff001ff1b3 = t1003;
    *(uint8_t*)0x7fff001ff1b2 = t1004;
    *(uint8_t*)0x7fff001ff1b1 = t1005;
    *(uint64_t*)0x7fff001ff1b0 = v8737;

    // 0x1808eba56: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff1af = t1006;
    *(uint8_t*)0x7fff001ff1ae = t1007;
    *(uint8_t*)0x7fff001ff1ad = t1008;
    *(uint8_t*)0x7fff001ff1ac = t1009;
    *(uint8_t*)0x7fff001ff1ab = t1010;
    *(uint8_t*)0x7fff001ff1aa = t1011;
    *(uint8_t*)0x7fff001ff1a9 = t1012;
    *(uint64_t*)0x7fff001ff1a8 = v8757;

    // 0x1808eba78: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001ff1ef = t1013;
    *(uint8_t*)0x7fff001ff1ee = t1014;
    *(uint8_t*)0x7fff001ff1ed = t1015;
    *(uint8_t*)0x7fff001ff1ec = t1016;
    *(uint8_t*)0x7fff001ff1eb = t1017;
    *(uint8_t*)0x7fff001ff1ea = t1018;
    *(uint8_t*)0x7fff001ff1e9 = t1019;
    *(uint64_t*)0x7fff001ff1e8 = v8664;

    // 0x1808eba7f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001ff1f7 = t1020;
    *(uint8_t*)0x7fff001ff1f6 = t1021;
    *(uint8_t*)0x7fff001ff1f5 = t1022;
    *(uint8_t*)0x7fff001ff1f4 = t1023;
    *(uint8_t*)0x7fff001ff1f3 = t1024;
    *(uint8_t*)0x7fff001ff1f2 = t1025;
    *(uint8_t*)0x7fff001ff1f1 = t1026;
    *(uint64_t*)0x7fff001ff1f0 = v8817;

    // 0x1808ebaf3: mov ecx, r10d
    *(bytes<0>*)<sym> = t1027;

    // 0x1808ebb42: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001ff227 = t1028;
    *(uint8_t*)0x7fff001ff226 = t1029;
    *(uint8_t*)0x7fff001ff225 = t1030;
    *(uint8_t*)0x7fff001ff224 = t1031;
    *(uint8_t*)0x7fff001ff223 = t1032;
    *(uint8_t*)0x7fff001ff222 = t1033;
    *(uint8_t*)0x7fff001ff221 = t1034;
    *(uint64_t*)0x7fff001ff220 = v9058;

    // 0x1808ebb54: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001ff1cf = t1035;
    *(uint8_t*)0x7fff001ff1ce = t1036;
    *(uint8_t*)0x7fff001ff1cd = t1037;
    *(uint8_t*)0x7fff001ff1cc = t1038;
    *(uint8_t*)0x7fff001ff1cb = t955;
    *(uint8_t*)0x7fff001ff1ca = t956;
    *(uint8_t*)0x7fff001ff1c9 = t957;
    *(uint64_t*)0x7fff001ff1c8 = v8907;

    // 0x1808ebb62: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001ff17f = t1039;
    *(uint8_t*)0x7fff001ff17e = t1040;
    *(uint8_t*)0x7fff001ff17d = t1041;
    *(uint8_t*)0x7fff001ff17c = t1042;
    *(uint8_t*)0x7fff001ff17b = t1043;
    *(uint8_t*)0x7fff001ff17a = t1044;
    *(uint8_t*)0x7fff001ff179 = t1045;
    *(uint64_t*)0x7fff001ff178 = v9081;

    // 0x1808ebb9c: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001ff267 = t1046;
    *(uint8_t*)0x7fff001ff266 = t1047;
    *(uint8_t*)0x7fff001ff265 = t1048;
    *(uint8_t*)0x7fff001ff264 = t1049;
    *(uint8_t*)0x7fff001ff263 = t1050;
    *(uint8_t*)0x7fff001ff262 = t1051;
    *(uint8_t*)0x7fff001ff261 = t1052;
    *(uint64_t*)0x7fff001ff260 = v9201;

    // 0x1808ebc21: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001ff26f = t1053;
    *(uint8_t*)0x7fff001ff26e = t1054;
    *(uint8_t*)0x7fff001ff26d = t1055;
    *(uint8_t*)0x7fff001ff26c = t1056;
    *(uint8_t*)0x7fff001ff26b = t1057;
    *(uint8_t*)0x7fff001ff26a = t1058;
    *(uint8_t*)0x7fff001ff269 = t1059;
    *(uint64_t*)0x7fff001ff268 = v9399;

    // 0x1808ebc3d: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001ff277 = t1060;
    *(uint8_t*)0x7fff001ff276 = t1061;
    *(uint8_t*)0x7fff001ff275 = t1062;
    *(uint8_t*)0x7fff001ff274 = t1063;
    *(uint8_t*)0x7fff001ff273 = t1064;
    *(uint8_t*)0x7fff001ff272 = t1065;
    *(uint8_t*)0x7fff001ff271 = t1066;
    *(uint64_t*)0x7fff001ff270 = v9434;

    // 0x1808ebc9b: mov qword ptr [r13 + 0xc8], rdx
    *(uint8_t*)0x7fff001ff2b7 = t1067;
    *(uint8_t*)0x7fff001ff2b6 = t1068;
    *(uint8_t*)0x7fff001ff2b5 = t1069;
    *(uint8_t*)0x7fff001ff2b4 = t1070;
    *(uint8_t*)0x7fff001ff2b3 = t1071;
    *(uint8_t*)0x7fff001ff2b2 = t1072;
    *(uint8_t*)0x7fff001ff2b1 = t1073;
    *(uint64_t*)0x7fff001ff2b0 = v9569;

    // 0x1808ebcc7: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff2df = t1074;
    *(uint8_t*)0x7fff001ff2de = t1075;
    *(uint8_t*)0x7fff001ff2dd = t1076;
    *(uint8_t*)0x7fff001ff2dc = t1077;
    *(uint8_t*)0x7fff001ff2db = t1078;
    *(uint8_t*)0x7fff001ff2da = t1079;
    *(uint8_t*)0x7fff001ff2d9 = t1080;
    *(uint64_t*)0x7fff001ff2d8 = v9631;

    // 0x1808ebcf5: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001ff30f = t1081;
    *(uint8_t*)0x7fff001ff30e = t1082;
    *(uint8_t*)0x7fff001ff30d = t1083;
    *(uint8_t*)0x7fff001ff30c = t1084;
    *(uint8_t*)0x7fff001ff30b = t1085;
    *(uint8_t*)0x7fff001ff30a = t1086;
    *(uint8_t*)0x7fff001ff309 = t1087;
    *(uint64_t*)0x7fff001ff308 = v9706;

    // 0x1808ebd39: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001ff35f = t1088;
    *(uint8_t*)0x7fff001ff35e = t1089;
    *(uint8_t*)0x7fff001ff35d = t1090;
    *(uint8_t*)0x7fff001ff35c = t1091;
    *(uint8_t*)0x7fff001ff35b = t1092;
    *(uint8_t*)0x7fff001ff35a = t1093;
    *(uint8_t*)0x7fff001ff359 = t1094;
    *(uint64_t*)0x7fff001ff358 = v9799;

    // 0x1808ebd58: mov qword ptr [r13 + 0x190], rdx
    *(uint8_t*)0x7fff001ff37f = t1095;
    *(uint8_t*)0x7fff001ff37e = t1096;
    *(uint8_t*)0x7fff001ff37d = t1097;
    *(uint8_t*)0x7fff001ff37c = t1098;
    *(uint8_t*)0x7fff001ff37b = t1099;
    *(uint8_t*)0x7fff001ff37a = t1100;
    *(uint8_t*)0x7fff001ff379 = t1101;
    *(uint64_t*)0x7fff001ff378 = v9834;

    // 0x1803ecbc6: call 0x180390039
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x1;
    *(uint8_t*)0x7fff001ff1e3 = 0x80;
    *(uint8_t*)0x7fff001ff1e2 = 0x3e;
    *(uint8_t*)0x7fff001ff1e1 = 0xcb;
    *(uint64_t*)0x7fff001ff1e0 = 0x1803ecbcb;
```
