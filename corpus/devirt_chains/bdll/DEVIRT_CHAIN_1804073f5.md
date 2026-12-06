# Devirtualized pseudocode — chain bdll_1804073f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804073f5` |
| seed | `0x767616d5509bcf60` |
| insns_emulated | `4000` |
| expected_insns | `1413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1323 |
| raw mem_writes | 6542 |
| stmts after lifting | 2895 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13bc
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2805)
    t2 = (v2913 - v2805)
    t3 = (v2958 ^ v2956)
    t4 = (v2962 * v2956)
    t5 = (v2973 >> 0x3c)
    t6 = (v2982 >> 0x20)
    t7 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
    t8 = (v2991 ^ v2969)
    t9 = (v3009 ^ v3007)
   t10 = (v3011 * v3007)
   t11 = (v3022 >> 0x3c)
   t12 = (v3031 >> 0x20)
   t13 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t14 = (v3005 * v2956)
   t15 = (v3040 ^ v3018)
   t16 = (v3051 * v3007)
   t17 = (v3058 ^ v3047)
   t18 = (v3084 ^ v3071)
   t19 = (v3086 * v3071)
   t20 = (v3097 >> 0x3c)
   t21 = (v3106 >> 0x20)
   t22 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t23 = (v3122 ^ v3062)
   t24 = (v3115 ^ v3093)
   t25 = (v3142 * v3071)
   t26 = (v3149 ^ v3047)
   t27 = (v3171 ^ v3153)
   t28 = (v3124 | v3173)
   t29 = concat(extract<63:8>(v3173), ((v3216 == 1) ? 0x1 : 0x0))
   t30 = (v3222 ^ v3220)
   t31 = (v3224 * v3220)
   t32 = (v3235 >> 0x3c)
   t33 = (v3244 >> 0x20)
   t34 = (v3246 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t35 = (v3253 ^ v3231)
   t36 = (v3260 * v3220)
   t37 = concat(extract<63:8>(v3173), (((v3216 == 1) ? 0x1 : 0x0) & 0x1))
   t38 = (v3267 ^ v3069)
   t39 = (v3285 ^ v3278)
   t40 = concat(0x0, ((v3299 == 1) ? 0x1 : 0x0))
   t41 = (v3320 ^ v3318)
   t42 = (v3322 * v3318)
   t43 = (v3333 >> 0x3c)
   t44 = (v3342 >> 0x20)
   t45 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
   t46 = zext<?>(v3359)
   t47 = zext<?>(v3362)
   t48 = (v3351 ^ v3329)
   t49 = (v3383 * v3318)
   t50 = (v3396 ^ v3394)
   t51 = (v3398 * v3394)
   t52 = (v3409 >> 0x3c)
   t53 = (v3418 >> 0x20)
   t54 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t55 = (v3427 ^ v3405)
   t56 = (v3434 * v3394)
   t57 = (v3390 ^ v3441)
   t58 = (v3454 ^ v3445)
   t59 = (v3465 ^ v3463)
   t60 = (v3478 * v3463)
   t61 = (v3489 >> 0x3c)
   t62 = (v3498 >> 0x20)
   t63 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t64 = (v3507 ^ v3485)
   t65 = (v3514 * v3463)
   t66 = (v3521 ^ v3452)
   t67 = (v3316 ^ v3545)
   t68 = (v3547 * v3545)
   t69 = (v3558 >> 0x3c)
   t70 = (v3567 >> 0x20)
   t71 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t72 = (v3583 ^ v3538)
   t73 = (v3585 | v3456)
   t74 = (v3576 ^ v3554)
   t75 = (v3599 * v3545)
   t76 = (v3606 ^ v3525)
   t77 = (v3617 ^ v3610)
   t78 = (v3619 | v3592)
   t79 = concat(0x0, ((v3662 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v3668)
   t81 = (v3711 | v3698)
   t82 = (v3755 | v3370)
   t83 = (v3762 | v3713)
   t84 = (v3807 * v3800)
   t85 = (v3813 + v3809)
   t86 = (v3815 * v2398)
   t87 = (v4069 - v3916)
   t88 = (v4071 + v4090)
   t89 = (v4092 - v4062)
   t90 = (v4071 + v4295)
   t91 = (v4297 - v4062)
   t92 = (v4062 + v3916)
   t93 = (v4329 + v4339)
   t94 = (v4469 - v4449)
   t95 = (v4608 ^ v4606)
   t96 = (v4610 * v4606)
   t97 = (v4621 >> 0x3c)
   t98 = (v4630 >> 0x20)
   t99 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
  t100 = (v4639 ^ v4617)
  t101 = (v4646 * v4606)
  t102 = (v4653 ^ v3047)
  t103 = (v4657 - v4598)
  t104 = (v4680 - v4676)
  t105 = (v4698 ^ v4696)
  t106 = (v4700 * v4696)
  t107 = (v4711 >> 0x3c)
  t108 = (v4720 >> 0x20)
  t109 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
  t110 = (v4736 + v4688)
  t111 = (v4729 ^ v4707)
  t112 = (v4746 * v4696)
  t113 = (v4753 ^ v3452)
  t114 = (v4738 * v4775)
  t115 = (v4781 - v4598)
  t116 = (v4783 - v4676)
  t117 = (v4676 + v4777)
  t118 = (v4791 - v4777)
  t119 = (v4598 + v4799)
  t120 = (v4582 - v4815)
  t121 = (v4807 - v4827)
  t122 = (v4839 + v4831)
  t123 = (v4841 * v4849)
  t124 = (v4815 + v4827)
  t125 = (v4855 + v4851)
  t126 = (v4871 - v4863)
  t127 = (v4881 + v4799)
  t128 = (v4889 + v4827)
  t129 = (v4897 + v4851)
  t130 = (v4913 + v4905)
  t131 = (v4959 - v4961)
  t132 = (v4963 - v4952)
  t133 = (v4979 + v4971)
  t134 = (v5007 | v4849)
  t135 = (v5011 | v5000)
  t136 = (v5027 | v5042)
  t137 = (v5044 * v4981)
  t138 = (v4952 + v4961)
  t139 = (v5063 + v5055)
  t140 = (v5065 + v5051)
  t141 = (v5083 * v5029)
  t142 = (v5120 - v5112)
  t143 = (v5122 + v5130)
  t144 = (v4991 | v5009)
  t145 = (v5140 | v5042)
  t146 = (v5147 * v5132)
  t147 = (v5162 - v5156)
  t148 = (v5170 + v5130)
  t149 = (v5132 - v5156)
  t150 = (v5201 - v5186)
  t151 = (v5209 * v5192)
  t152 = (v5156 + v5112)
  t153 = (v5221 + v5186)
  t154 = (v5237 + v5229)
  t155 = (v5239 + v5217)
  t156 = (v5255 | v3173)
  t157 = (v5270 - v5272)
  t158 = (v5257 | v3124)
  t159 = concat(extract<63:8>(v5247), ((v5296 == 0) ? 0x1 : 0x0))
  t160 = (v5362 | v3740)
  t161 = (v5381 * v5364)
  t162 = concat(extract<63:8>(v5247), (((v5296 == 0) ? 0x1 : 0x0) & 0xb6))
  t163 = (v5371 - v5389)
  t164 = (v5354 + v5407)
  t165 = (v5415 * v5423)
  t166 = zext<?>(v5437)
  t167 = (v5429 | v5438)
  t168 = (v5440 * v5274)
  t169 = (v5447 + v5272)
  t170 = (v5537 & 0xffffffffffffff00)
  t171 = (v5546 | v5539)
  t172 = (v5555 * v5548)
  t173 = (v5561 * v5548)
  t174 = (v5567 + v5563)
  t175 = (v5569 * v3769)
  t176 = (v5600 | v5539)
  t177 = (v5609 * v5602)
  t178 = (v5611 + v5563)
  t179 = (v5557 + v5581)
  t180 = (v5615 - v5581)
  t181 = (v5678 + v4757)
  t182 = (v5686 * v3669)
  t183 = (v5672 - v5694)
  t184 = (v5706 + v5698)
  t185 = (v5716 + v5694)
  t186 = (v5732 + v5724)
  t187 = (v5407 - v5425)
  t188 = (v5779 + v5771)
  t189 = (v5801 + v5389)
  t190 = (v5809 + v5425)
  t191 = (v5833 + v5825)
  t192 = (v5835 + v4929)
  t193 = (v5894 * v5888)
  t194 = (v5931 ^ v5890)
  t195 = concat(0x0, (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0))
  t196 = (v5986 * v5918)
  t197 = (v5992 + v5988)
  t198 = (v5994 - v5933)
  t199 = (v6021 + v6013)
  t200 = (v6023 * v5971)
  t201 = concat(0x0, ((v6039 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0))
  t203 = (v6068 ^ v5890)
  t204 = (v6077 + v5988)
  t205 = (v6070 + v6090)
  t206 = (v6098 - v5933)
  t207 = (v6106 - v6031)
  t208 = (v6122 + v6114)
  t209 = (v5933 + v5905)
  t210 = (v6132 + v6031)
  t211 = (v6124 * v6066)
  t212 = (v6140 + v6159)
  t213 = (v6171 ^ v5890)
  t214 = (v6180 ^ v5890)
  t215 = (v6182 - v6173)
  t216 = (v6197 + v6189)
  t217 = (v6207 + v6173)
  t218 = (v6199 * v6066)
  t219 = (v6209 + v6217)
  t220 = zext<?>(v6451)
  t221 = concat(extract<63:8>(v6452), (extract<7:0>(v5890) ^ 0x1))
  t222 = zext<?>(v6461)
  t223 = concat(0x0, (((v6039 == 1) ? 0x1 : 0x0) | (extract<7:0>(v5890) ^ 0x1)))
  t224 = zext<?>(v6584)
  t225 = zext<?>(v6587)
  t226 = (v6602 * v6595)
  t227 = (v6608 + v6604)
  t228 = (v6610 * v5451)
  t229 = (v6739 ^ v5890)
  t230 = (v6750 - v6741)
  t231 = (v6760 + v6752)
  t232 = (v6762 * v6770)
  t233 = (v6741 + v6776)
  t234 = (v6778 + v6772)
  t235 = (v6809 ^ v5890)
  t236 = (v6818 - v6811)
  t237 = (v6828 + v6820)
  t238 = (v6830 * v6770)
  t239 = (v6811 + v6776)
  t240 = (v6842 + v6838)
  t241 = (v6858 ^ v5890)
  t242 = (v6867 - v6860)
  t243 = (v6877 + v6869)
  t244 = (v6887 * v6770)
  t245 = concat(0x0, (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0))
  t246 = (v6941 ^ v5890)
  t247 = (v6943 + v6090)
  t248 = (v6950 - v6860)
  t249 = (v6958 - v6889)
  t250 = (v6974 + v6966)
  t251 = (v6879 - v6889)
  t252 = (v6860 + v6776)
  t253 = (v6992 + v6889)
  t254 = (v6976 * v6924)
  t255 = (v6984 - v7008)
  t256 = (v7000 + v7008)
  t257 = (v7012 * v6526)
  t258 = (v7020 + v7028)
  t259 = (v7055 ^ v5890)
  t260 = (v7064 ^ v5890)
  t261 = (v7066 + v6090)
  t262 = (v7073 - v7057)
  t263 = (v7089 + v7081)
  t264 = (v7091 * v6770)
  t265 = (v7099 + v7057)
  t266 = (v7111 ^ v5890)
  t267 = (v7120 + v7113)
  t268 = (v6090 - v7103)
  t269 = (v7122 + v7130)
  t270 = (v7138 * v6924)
  t271 = (v7150 ^ v5890)
  t272 = (v7159 - v7152)
  t273 = (v5988 + v7161)
  t274 = (v7161 + v6748)
  t275 = (v6748 - v7103)
  t276 = (v7185 - v7146)
  t277 = (v7201 + v7193)
  t278 = (v7103 + v6776)
  t279 = (v7211 + v7146)
  t280 = (v7203 * v6526)
  t281 = (v7219 + v7227)
  t282 = (v7254 * v6770)
  t283 = (v7266 - v7262)
  t284 = (v7177 - v7262)
  t285 = (v7152 + v6776)
  t286 = (v7290 + v7262)
  t287 = (v7274 * v6924)
  t288 = (v7282 - v7306)
  t289 = (v7298 + v7306)
  t290 = (v7310 * v6526)
  t291 = (v7318 + v7326)
  t292 = (v7342 ^ v7338)
  t293 = (v7344 * v7338)
  t294 = (v7355 >> 0x3c)
  t295 = (v7364 >> 0x20)
  t296 = (v7366 >> (zext<64>(extract<7:0>(v7357)) & 0x3f))
  t297 = (v7382 ^ v7380)
  t298 = (v7386 * v7380)
  t299 = (v7397 >> 0x3c)
  t300 = (v7406 >> 0x20)
  t301 = (v7408 >> (zext<64>(extract<7:0>(v7399)) & 0x3f))
  t302 = (v7373 ^ v7351)
  t303 = (v7422 * v7338)
  t304 = (v7415 ^ v7393)
  t305 = (v7433 * v7380)
  t306 = (v7429 ^ v7440)
  t307 = (v7451 + v7444)
  t308 = (v7463 ^ v7461)
  t309 = (v7465 * v7461)
  t310 = (v7476 >> 0x3c)
  t311 = (v7485 >> 0x20)
  t312 = (v7487 >> (zext<64>(extract<7:0>(v7478)) & 0x3f))
  t313 = (v7494 ^ v7472)
  t314 = (v7501 * v7461)
  t315 = (v7508 ^ v7440)
  t316 = (v7519 ^ v7512)
  t317 = (v7530 ^ v7528)
  t318 = (v7532 * v7528)
  t319 = (v7543 >> 0x3c)
  t320 = (v7552 >> 0x20)
  t321 = (v7554 >> (zext<64>(extract<7:0>(v7545)) & 0x3f))
  t322 = (v7561 ^ v7539)
  t323 = (v7568 * v7528)
  t324 = (v7575 ^ v7440)
  t325 = (v7586 ^ v7579)
  t326 = (v7588 | v7521)
  t327 = concat(0x0, ((v7607 == 1) ? 0x1 : 0x0))
  t328 = (v7613 ^ v7611)
  t329 = (v7615 * v7611)
  t330 = (v7626 >> 0x3c)
  t331 = (v7635 >> 0x20)
  t332 = (v7637 >> (zext<64>(extract<7:0>(v7628)) & 0x3f))
  t333 = (v7644 ^ v7622)
  t334 = (v7651 * v7611)
  t335 = (v7658 ^ v7440)
  t336 = concat(0x0, ((v7684 == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v7688)
  t338 = (v7689 * v7453)
  t339 = zext<?>(v7900)
  t340 = zext<?>(v7903)
  t341 = (v7922 - v7696)
  t342 = (v7924 + 0x627ff)
  t343 = (v7932 * v7904)
  t344 = (v8121 + v7696)
  t345 = (v7696 + v7940)
  t346 = (v8114 - v8142)
  t347 = (v8198 + v8150)
  t348 = zext<?>(v8370)
  t349 = concat(extract<63:8>(v8371), (extract<7:0>(v5890) & (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0)))
  t350 = (v8388 - v8380)
  t351 = zext<?>(v8399)
  t352 = (v8390 * v8400)
  t353 = concat(extract<63:8>(v5890), 0x0)
  t354 = (v8600 - v8380)
  t355 = (v8602 - v8413)
  t356 = (v8618 + v8610)
  t357 = (v8634 - v8380)
  t358 = (v8636 - v8632)
  t359 = (v8721 - v8380)
  t360 = (v8723 - v8413)
  t361 = concat(0x0, ((((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0) & v7897))
  t362 = zext<?>(v8757)
  t363 = (v8644 * v8758)
  t364 = (v8739 - v8760)
  t365 = (v8783 + v8775)
  t366 = (v7940 + v8123)
  t367 = (v8801 + v8632)
  t368 = (v8809 + v8760)
  t369 = (v8825 + v8817)
  t370 = (v8892 | v8400)
  t371 = (v8919 | v8912)
  t372 = (v8873 * v8928)
  t373 = concat(0xcac69d9922534c, (extract<7:0>(v5890) ^ 0x1))
  t374 = zext<?>(v8974)
  t375 = concat(extract<63:8>(v8413), ((v6897 == 1) ? 0x1 : 0x0))
  t376 = concat(extract<63:8>(v8975), ((extract<7:0>(v5890) ^ 0x1) | ((v6897 == 1) ? 0x1 : 0x0)))
  t377 = concat(extract<63:8>(v8958), 0x1)
  t378 = concat(extract<63:8>(v8958), (0x1 | ((v6897 == 1) ? 0x1 : 0x0)))
  t379 = concat(extract<63:8>(v8958), ((0x1 | ((v6897 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v5890) ^ 0x1) | ((v6897 == 1) ? 0x1 : 0x0))))
  t380 = zext<?>(v9036)
  t381 = (v9037 | v8912)
  t382 = (v9039 * v8964)
  t383 = (v9101 + v9082)
  t384 = (v9103 + v8593)
  t385 = (v9119 * v8885)
  t386 = (v8885 * v9125)
  t387 = (v9157 + v9127)
  t388 = (v9159 * v9167)
  t389 = (v9127 - v9169)
  t390 = (v9181 + v9173)
  t391 = zext<?>(v9202)
  t392 = concat(extract<63:8>(v9203), ((extract<7:0>(v5890) ^ 0x1) | ((v5944 == 1) ? 0x1 : 0x0)))
  t393 = zext<?>(v9223)
  t394 = zext<?>(v9226)
  t395 = (v9234 * v9214)
  t396 = -(v9241)
  t397 = (v9214 - v9241)
  t398 = (v9255 * v9195)
  t399 = (v9271 + v9279)
  t400 = (v9263 - v9279)
  t401 = (v9291 * v8912)
  t402 = (v9299 + v9283)
  t403 = (v9135 * v9335)
  t404 = (v9341 * v9343)
  t405 = (v9345 + v5901)
  t406 = (v9337 * v9357)
  t407 = (v9363 * v9335)
  t408 = (v9335 * v9343)
  t409 = (v9365 + v9359)
  t410 = (v9369 + v9359)
  t411 = (v9373 * v8758)
  t412 = (v9349 + v9389)
  t413 = (v9381 - v9389)
  t414 = (v9434 - v9436)
  t415 = (v9438 * v9446)
  t416 = (v9448 + v9436)
  t417 = (v9473 * v9446)
  t418 = zext<?>(v9508)
  t419 = -(v9509)
  t420 = (v9525 * v9517)
  t421 = (v9509 + v9527)
  t422 = (v9533 - v9527)
  t423 = (v9517 - v9527)
  t424 = (v9571 * v9195)
  t425 = (v9583 + v9579)
  t426 = (v9591 - v9579)
  t427 = (v9607 * v8912)
  t428 = (v9615 + v9599)
  t429 = (v9638 * v9506)
  t430 = (v9640 - v9646)
  t431 = (v9656 * v9648)
  t432 = (v9642 - v9646)
  t433 = (v9658 + v9646)
  t434 = (v9662 - v9658)
  t435 = (v9648 - v9658)
  t436 = (v9672 * v9688)
  t437 = (v9670 + v9690)
  t438 = (v9680 - v9690)
  t439 = (v9753 + v9745)
  t440 = (v9755 * v9688)
  t441 = (v9775 - v9767)
  t442 = (v9808 ^ v5890)
  t443 = (v9817 - v9810)
  t444 = (v9827 + v9819)
  t445 = (v9829 + v8703)
  t446 = (v9845 + v9810)
  t447 = (v9882 + v8123)
  t448 = (v9917 + v9909)
  t449 = (v9919 * v9688)
  t450 = (v9909 - v9927)
  t451 = (v9939 + v9931)
  t452 = (v9121 + v9880)
  t453 = (v9953 + v9169)
  t454 = (v9969 + v9927)
  t455 = (v9993 + v9985)
  t456 = (v9995 + v8841)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2048)
  t479 = extract<55:48>(v2048)
  t480 = extract<47:40>(v2048)
  t481 = extract<39:32>(v2048)
  t482 = extract<31:24>(v2048)
  t483 = extract<23:16>(v2048)
  t484 = extract<15:8>(v2048)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2054)
  t500 = extract<55:48>(v2054)
  t501 = extract<47:40>(v2054)
  t502 = extract<39:32>(v2054)
  t503 = extract<31:24>(v2054)
  t504 = extract<23:16>(v2054)
  t505 = extract<15:8>(v2054)
  t506 = extract<63:56>(v2051)
  t507 = extract<55:48>(v2051)
  t508 = extract<47:40>(v2051)
  t509 = extract<39:32>(v2051)
  t510 = extract<31:24>(v2051)
  t511 = extract<23:16>(v2051)
  t512 = extract<15:8>(v2051)
  t513 = extract<63:56>(v2247)
  t514 = extract<55:48>(v2247)
  t515 = extract<47:40>(v2247)
  t516 = extract<39:32>(v2247)
  t517 = extract<31:24>(v2247)
  t518 = extract<23:16>(v2247)
  t519 = extract<15:8>(v2247)
  t520 = extract<63:56>(v2058)
  t521 = extract<55:48>(v2058)
  t522 = extract<47:40>(v2058)
  t523 = extract<39:32>(v2058)
  t524 = extract<31:24>(v2058)
  t525 = extract<23:16>(v2058)
  t526 = extract<15:8>(v2058)
  t527 = extract<63:56>(v2053)
  t528 = extract<55:48>(v2053)
  t529 = extract<47:40>(v2053)
  t530 = extract<39:32>(v2053)
  t531 = extract<31:24>(v2053)
  t532 = extract<23:16>(v2053)
  t533 = extract<15:8>(v2053)
  t534 = extract<63:56>(v2057)
  t535 = extract<55:48>(v2057)
  t536 = extract<47:40>(v2057)
  t537 = extract<39:32>(v2057)
  t538 = extract<31:24>(v2057)
  t539 = extract<23:16>(v2057)
  t540 = extract<15:8>(v2057)
  t541 = extract<63:56>(v2805)
  t542 = extract<55:48>(v2805)
  t543 = extract<47:40>(v2805)
  t544 = extract<39:32>(v2805)
  t545 = extract<31:24>(v2805)
  t546 = extract<23:16>(v2805)
  t547 = extract<15:8>(v2805)
  t548 = extract<63:56>(v2960)
  t549 = extract<55:48>(v2960)
  t550 = extract<47:40>(v2960)
  t551 = extract<39:32>(v2960)
  t552 = extract<31:24>(v2960)
  t553 = extract<23:16>(v2960)
  t554 = extract<15:8>(v2960)
  t555 = extract<63:56>(v3124)
  t556 = extract<55:48>(v3124)
  t557 = extract<47:40>(v3124)
  t558 = extract<39:32>(v3124)
  t559 = extract<31:24>(v3124)
  t560 = extract<23:16>(v3124)
  t561 = extract<15:8>(v3124)
  t562 = extract<63:56>(v3047)
  t563 = extract<55:48>(v3047)
  t564 = extract<47:40>(v3047)
  t565 = extract<39:32>(v3047)
  t566 = extract<31:24>(v3047)
  t567 = extract<23:16>(v3047)
  t568 = extract<15:8>(v3047)
  t569 = extract<63:56>(v3173)
  t570 = extract<55:48>(v3173)
  t571 = extract<47:40>(v3173)
  t572 = extract<39:32>(v3173)
  t573 = extract<31:24>(v3173)
  t574 = extract<23:16>(v3173)
  t575 = extract<15:8>(v3173)
  t576 = extract<63:56>(v3294)
  t577 = extract<55:48>(v3294)
  t578 = extract<47:40>(v3294)
  t579 = extract<39:32>(v3294)
  t580 = extract<31:24>(v3294)
  t581 = extract<23:16>(v3294)
  t582 = extract<15:8>(v3294)
  t583 = (((v3216 == 1) ? 0x1 : 0x0) & 0x1)
  t584 = zext<?>(v3358)
  t585 = (extract<31:0>(v3314) & v3359)
  t586 = extract<63:56>(v3363)
  t587 = extract<55:48>(v3363)
  t588 = extract<47:40>(v3363)
  t589 = extract<39:32>(v3363)
  t590 = extract<31:24>(v3362)
  t591 = extract<23:16>(v3362)
  t592 = extract<15:8>(v3362)
  t593 = extract<63:56>(v3316)
  t594 = extract<55:48>(v3316)
  t595 = extract<47:40>(v3316)
  t596 = extract<39:32>(v3316)
  t597 = extract<31:24>(v3316)
  t598 = extract<23:16>(v3316)
  t599 = extract<15:8>(v3316)
  t600 = extract<63:56>(v3452)
  t601 = extract<55:48>(v3452)
  t602 = extract<47:40>(v3452)
  t603 = extract<39:32>(v3452)
  t604 = extract<31:24>(v3452)
  t605 = extract<23:16>(v3452)
  t606 = extract<15:8>(v3452)
  t607 = (extract<31:0>(v3666) & 0x1)
  t608 = extract<63:56>(v3669)
  t609 = extract<55:48>(v3669)
  t610 = extract<47:40>(v3669)
  t611 = extract<39:32>(v3669)
  t612 = extract<31:24>(v3668)
  t613 = extract<23:16>(v3668)
  t614 = extract<15:8>(v3668)
  t615 = extract<63:56>(v3713)
  t616 = extract<55:48>(v3713)
  t617 = extract<47:40>(v3713)
  t618 = extract<39:32>(v3713)
  t619 = extract<31:24>(v3713)
  t620 = extract<23:16>(v3713)
  t621 = extract<15:8>(v3713)
  t622 = extract<63:56>(v3769)
  t623 = extract<55:48>(v3769)
  t624 = extract<47:40>(v3769)
  t625 = extract<39:32>(v3769)
  t626 = extract<31:24>(v3769)
  t627 = extract<23:16>(v3769)
  t628 = extract<15:8>(v3769)
  t629 = extract<63:56>(v3823)
  t630 = extract<55:48>(v3823)
  t631 = extract<47:40>(v3823)
  t632 = extract<39:32>(v3823)
  t633 = extract<31:24>(v3823)
  t634 = extract<23:16>(v3823)
  t635 = extract<15:8>(v3823)
  t636 = extract<63:56>(v3851)
  t637 = extract<55:48>(v3851)
  t638 = extract<47:40>(v3851)
  t639 = extract<39:32>(v3851)
  t640 = extract<31:24>(v3851)
  t641 = extract<23:16>(v3851)
  t642 = extract<15:8>(v3851)
  t643 = extract<63:56>(v3877)
  t644 = extract<55:48>(v3877)
  t645 = extract<47:40>(v3877)
  t646 = extract<39:32>(v3877)
  t647 = extract<31:24>(v3877)
  t648 = extract<23:16>(v3877)
  t649 = extract<15:8>(v3877)
  t650 = extract<63:56>(v3903)
  t651 = extract<55:48>(v3903)
  t652 = extract<47:40>(v3903)
  t653 = extract<39:32>(v3903)
  t654 = extract<31:24>(v3903)
  t655 = extract<23:16>(v3903)
  t656 = extract<15:8>(v3903)
  t657 = extract<63:56>(v3918)
  t658 = extract<55:48>(v3918)
  t659 = extract<47:40>(v3918)
  t660 = extract<39:32>(v3918)
  t661 = extract<31:24>(v3918)
  t662 = extract<23:16>(v3918)
  t663 = extract<15:8>(v3918)
  t664 = extract<63:56>(v3916)
  t665 = extract<55:48>(v3916)
  t666 = extract<47:40>(v3916)
  t667 = extract<39:32>(v3916)
  t668 = extract<31:24>(v3916)
  t669 = extract<23:16>(v3916)
  t670 = extract<15:8>(v3916)
  t671 = extract<63:56>(v4757)
  t672 = extract<55:48>(v4757)
  t673 = extract<47:40>(v4757)
  t674 = extract<39:32>(v4757)
  t675 = extract<31:24>(v4757)
  t676 = extract<23:16>(v4757)
  t677 = extract<15:8>(v4757)
  t678 = extract<63:56>(v4929)
  t679 = extract<55:48>(v4929)
  t680 = extract<47:40>(v4929)
  t681 = extract<39:32>(v4929)
  t682 = extract<31:24>(v4929)
  t683 = extract<23:16>(v4929)
  t684 = extract<15:8>(v4929)
  t685 = extract<63:56>(v5020)
  t686 = extract<55:48>(v5020)
  t687 = extract<47:40>(v5020)
  t688 = extract<39:32>(v5020)
  t689 = extract<31:24>(v5020)
  t690 = extract<23:16>(v5020)
  t691 = extract<15:8>(v5020)
  t692 = extract<63:56>(v5300)
  t693 = extract<55:48>(v5300)
  t694 = extract<47:40>(v5300)
  t695 = extract<39:32>(v5300)
  t696 = extract<31:24>(v5300)
  t697 = extract<23:16>(v5300)
  t698 = extract<15:8>(v5300)
  t699 = extract<63:56>(v5073)
  t700 = extract<55:48>(v5073)
  t701 = extract<47:40>(v5073)
  t702 = extract<39:32>(v5073)
  t703 = extract<31:24>(v5073)
  t704 = extract<23:16>(v5073)
  t705 = extract<15:8>(v5073)
  t706 = extract<63:56>(v5095)
  t707 = extract<55:48>(v5095)
  t708 = extract<47:40>(v5095)
  t709 = extract<39:32>(v5095)
  t710 = extract<31:24>(v5095)
  t711 = extract<23:16>(v5095)
  t712 = extract<15:8>(v5095)
  t713 = extract<63:56>(v5247)
  t714 = extract<55:48>(v5247)
  t715 = extract<47:40>(v5247)
  t716 = extract<39:32>(v5247)
  t717 = extract<31:24>(v5247)
  t718 = extract<23:16>(v5247)
  t719 = extract<15:8>(v5247)
  t720 = (((v5296 == 0) ? 0x1 : 0x0) & 0xb6)
  t721 = zext<?>(v5436)
  t722 = extract<63:56>(v5451)
  t723 = extract<55:48>(v5451)
  t724 = extract<47:40>(v5451)
  t725 = extract<39:32>(v5451)
  t726 = extract<31:24>(v5451)
  t727 = extract<23:16>(v5451)
  t728 = extract<15:8>(v5451)
  t729 = extract<63:56>(v5470)
  t730 = extract<55:48>(v5470)
  t731 = extract<47:40>(v5470)
  t732 = extract<39:32>(v5470)
  t733 = extract<31:24>(v5470)
  t734 = extract<23:16>(v5470)
  t735 = extract<15:8>(v5470)
  t736 = extract<63:56>(v5643)
  t737 = extract<55:48>(v5643)
  t738 = extract<47:40>(v5643)
  t739 = extract<39:32>(v5643)
  t740 = extract<31:24>(v5643)
  t741 = extract<23:16>(v5643)
  t742 = extract<15:8>(v5643)
  t743 = extract<63:56>(v5746)
  t744 = extract<55:48>(v5746)
  t745 = extract<47:40>(v5746)
  t746 = extract<39:32>(v5746)
  t747 = extract<31:24>(v5746)
  t748 = extract<23:16>(v5746)
  t749 = extract<15:8>(v5746)
  t750 = extract<63:56>(v5861)
  t751 = extract<55:48>(v5861)
  t752 = extract<47:40>(v5861)
  t753 = extract<39:32>(v5861)
  t754 = extract<31:24>(v5861)
  t755 = extract<23:16>(v5861)
  t756 = extract<15:8>(v5861)
  t757 = extract<63:56>(v5901)
  t758 = extract<55:48>(v5901)
  t759 = extract<47:40>(v5901)
  t760 = extract<39:32>(v5901)
  t761 = extract<31:24>(v5901)
  t762 = extract<23:16>(v5901)
  t763 = extract<15:8>(v5901)
  t764 = extract<63:56>(v5888)
  t765 = extract<55:48>(v5888)
  t766 = extract<47:40>(v5888)
  t767 = extract<39:32>(v5888)
  t768 = extract<31:24>(v5888)
  t769 = extract<23:16>(v5888)
  t770 = extract<15:8>(v5888)
  t771 = (v5890 - v5940)
  t772 = ((v5944 == 1) ? 0x1 : 0x0)
  t773 = (v5890 - v5954)
  t774 = extract<63:56>(v5994)
  t775 = extract<55:48>(v5994)
  t776 = extract<47:40>(v5994)
  t777 = extract<39:32>(v5994)
  t778 = extract<31:24>(v5994)
  t779 = extract<23:16>(v5994)
  t780 = extract<15:8>(v5994)
  t781 = (v5890 - v6035)
  t782 = (v5890 - v6047)
  t783 = extract<63:56>(v6077)
  t784 = extract<55:48>(v6077)
  t785 = extract<47:40>(v6077)
  t786 = extract<39:32>(v6077)
  t787 = extract<31:24>(v6077)
  t788 = extract<23:16>(v6077)
  t789 = extract<15:8>(v6077)
  t790 = extract<31:0>(v5890)
  t791 = extract<31:0>(v6454)
  t792 = (extract<7:0>(v5890) ^ 0x1)
  t793 = (((v6039 == 1) ? 0x1 : 0x0) | (extract<7:0>(v5890) ^ 0x1))
  t794 = zext<?>(v6583)
  t795 = (v6584 & 0x1)
  t796 = extract<63:56>(v6620)
  t797 = extract<55:48>(v6620)
  t798 = extract<47:40>(v6620)
  t799 = extract<39:32>(v6620)
  t800 = extract<31:24>(v6620)
  t801 = extract<23:16>(v6620)
  t802 = extract<15:8>(v6620)
  t803 = extract<63:56>(v6635)
  t804 = extract<55:48>(v6635)
  t805 = extract<47:40>(v6635)
  t806 = extract<39:32>(v6635)
  t807 = extract<31:24>(v6635)
  t808 = extract<23:16>(v6635)
  t809 = extract<15:8>(v6635)
  t810 = extract<63:56>(v6648)
  t811 = extract<55:48>(v6648)
  t812 = extract<47:40>(v6648)
  t813 = extract<39:32>(v6648)
  t814 = extract<31:24>(v6648)
  t815 = extract<23:16>(v6648)
  t816 = extract<15:8>(v6648)
  t817 = extract<63:56>(v6661)
  t818 = extract<55:48>(v6661)
  t819 = extract<47:40>(v6661)
  t820 = extract<39:32>(v6661)
  t821 = extract<31:24>(v6661)
  t822 = extract<23:16>(v6661)
  t823 = extract<15:8>(v6661)
  t824 = extract<63:56>(v6687)
  t825 = extract<55:48>(v6687)
  t826 = extract<47:40>(v6687)
  t827 = extract<39:32>(v6687)
  t828 = extract<31:24>(v6687)
  t829 = extract<23:16>(v6687)
  t830 = extract<15:8>(v6687)
  t831 = extract<63:56>(v6700)
  t832 = extract<55:48>(v6700)
  t833 = extract<47:40>(v6700)
  t834 = extract<39:32>(v6700)
  t835 = extract<31:24>(v6700)
  t836 = extract<23:16>(v6700)
  t837 = extract<15:8>(v6700)
  t838 = extract<63:56>(v6713)
  t839 = extract<55:48>(v6713)
  t840 = extract<47:40>(v6713)
  t841 = extract<39:32>(v6713)
  t842 = extract<31:24>(v6713)
  t843 = extract<23:16>(v6713)
  t844 = extract<15:8>(v6713)
  t845 = extract<63:56>(v6221)
  t846 = extract<55:48>(v6221)
  t847 = extract<47:40>(v6221)
  t848 = extract<39:32>(v6221)
  t849 = extract<31:24>(v6221)
  t850 = extract<23:16>(v6221)
  t851 = extract<15:8>(v6221)
  t852 = extract<63:56>(v6796)
  t853 = extract<55:48>(v6796)
  t854 = extract<47:40>(v6796)
  t855 = extract<39:32>(v6796)
  t856 = extract<31:24>(v6796)
  t857 = extract<23:16>(v6796)
  t858 = extract<15:8>(v6796)
  t859 = (v5890 - v6893)
  t860 = ((v6897 == 1) ? 0x1 : 0x0)
  t861 = (v5890 - v6907)
  t862 = extract<63:56>(v6928)
  t863 = extract<55:48>(v6928)
  t864 = extract<47:40>(v6928)
  t865 = extract<39:32>(v6928)
  t866 = extract<31:24>(v6928)
  t867 = extract<23:16>(v6928)
  t868 = extract<15:8>(v6928)
  t869 = (v7662 - v7669)
  t870 = (extract<31:0>(v7686) & extract<31:0>(v7609))
  t871 = extract<63:56>(v5890)
  t872 = extract<55:48>(v5890)
  t873 = extract<47:40>(v5890)
  t874 = extract<39:32>(v5890)
  t875 = extract<31:24>(v5890)
  t876 = extract<23:16>(v5890)
  t877 = extract<15:8>(v5890)
  t878 = (v7900 & extract<31:0>(v6770))
  t879 = extract<63:56>(v7904)
  t880 = extract<55:48>(v7904)
  t881 = extract<47:40>(v7904)
  t882 = extract<39:32>(v7904)
  t883 = extract<31:24>(v7903)
  t884 = extract<23:16>(v7903)
  t885 = extract<15:8>(v7903)
  t886 = extract<63:56>(v8123)
  t887 = extract<55:48>(v8123)
  t888 = extract<47:40>(v8123)
  t889 = extract<39:32>(v8123)
  t890 = extract<31:24>(v8123)
  t891 = extract<23:16>(v8123)
  t892 = extract<15:8>(v8123)
  t893 = (extract<7:0>(v5890) & (((~(v6918) & ~(v6922)) == 1) ? 0x1 : 0x0))
  t894 = zext<?>(v8398)
  t895 = extract<63:56>(v8400)
  t896 = extract<55:48>(v8400)
  t897 = extract<47:40>(v8400)
  t898 = extract<39:32>(v8400)
  t899 = extract<31:24>(v8399)
  t900 = extract<23:16>(v8399)
  t901 = extract<15:8>(v8399)
  t902 = ((((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0) & v7897)
  t903 = zext<?>(v8756)
  t904 = extract<63:56>(v8758)
  t905 = extract<55:48>(v8758)
  t906 = extract<47:40>(v8758)
  t907 = extract<39:32>(v8758)
  t908 = extract<31:24>(v8757)
  t909 = extract<23:16>(v8757)
  t910 = extract<15:8>(v8757)
  t911 = extract<63:56>(v8841)
  t912 = extract<55:48>(v8841)
  t913 = extract<47:40>(v8841)
  t914 = extract<39:32>(v8841)
  t915 = extract<31:24>(v8841)
  t916 = extract<23:16>(v8841)
  t917 = extract<15:8>(v8841)
  t918 = extract<63:56>(v8894)
  t919 = extract<55:48>(v8894)
  t920 = extract<47:40>(v8894)
  t921 = extract<39:32>(v8894)
  t922 = extract<31:24>(v8894)
  t923 = extract<23:16>(v8894)
  t924 = extract<15:8>(v8894)
  t925 = extract<63:56>(v8928)
  t926 = extract<55:48>(v8928)
  t927 = extract<47:40>(v8928)
  t928 = extract<39:32>(v8928)
  t929 = extract<31:24>(v8928)
  t930 = extract<23:16>(v8928)
  t931 = extract<15:8>(v8928)
  t932 = extract<31:0>(v8972)
  t933 = extract<63:56>(v8849)
  t934 = extract<55:48>(v8849)
  t935 = extract<47:40>(v8849)
  t936 = extract<39:32>(v8849)
  t937 = extract<31:24>(v8849)
  t938 = extract<23:16>(v8849)
  t939 = extract<15:8>(v8849)
  t940 = extract<63:56>(v8958)
  t941 = extract<55:48>(v8958)
  t942 = extract<47:40>(v8958)
  t943 = extract<39:32>(v8958)
  t944 = extract<31:24>(v8958)
  t945 = extract<23:16>(v8958)
  t946 = extract<15:8>(v8958)
  t947 = ((0x1 | ((v6897 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v5890) ^ 0x1) | ((v6897 == 1) ? 0x1 : 0x0)))
  t948 = zext<?>(v9035)
  t949 = extract<63:56>(v8912)
  t950 = extract<55:48>(v8912)
  t951 = extract<47:40>(v8912)
  t952 = extract<39:32>(v8912)
  t953 = extract<63:56>(v9061)
  t954 = extract<55:48>(v9061)
  t955 = extract<47:40>(v9061)
  t956 = extract<39:32>(v9061)
  t957 = extract<31:24>(v9061)
  t958 = extract<23:16>(v9061)
  t959 = extract<15:8>(v9061)
  t960 = extract<63:56>(v9082)
  t961 = extract<55:48>(v9082)
  t962 = extract<47:40>(v9082)
  t963 = extract<39:32>(v9082)
  t964 = extract<31:24>(v9082)
  t965 = extract<23:16>(v9082)
  t966 = extract<15:8>(v9082)
  t967 = extract<63:56>(v9135)
  t968 = extract<55:48>(v9135)
  t969 = extract<47:40>(v9135)
  t970 = extract<39:32>(v9135)
  t971 = extract<31:24>(v9135)
  t972 = extract<23:16>(v9135)
  t973 = extract<15:8>(v9135)
  t974 = ((extract<7:0>(v5890) ^ 0x1) | ((v5944 == 1) ? 0x1 : 0x0))
  t975 = zext<?>(v9222)
  t976 = (v9223 & 0x1)
  t977 = extract<63:56>(v9303)
  t978 = extract<55:48>(v9303)
  t979 = extract<47:40>(v9303)
  t980 = extract<39:32>(v9303)
  t981 = extract<31:24>(v9303)
  t982 = extract<23:16>(v9303)
  t983 = extract<15:8>(v9303)
  t984 = extract<63:56>(v9322)
  t985 = extract<55:48>(v9322)
  t986 = extract<47:40>(v9322)
  t987 = extract<39:32>(v9322)
  t988 = extract<31:24>(v9322)
  t989 = extract<23:16>(v9322)
  t990 = extract<15:8>(v9322)
  t991 = extract<63:56>(v9415)
  t992 = extract<55:48>(v9415)
  t993 = extract<47:40>(v9415)
  t994 = extract<39:32>(v9415)
  t995 = extract<31:24>(v9415)
  t996 = extract<23:16>(v9415)
  t997 = extract<15:8>(v9415)
  t998 = extract<63:56>(v9452)
  t999 = extract<55:48>(v9452)
  t1000 = extract<47:40>(v9452)
  t1001 = extract<39:32>(v9452)
  t1002 = extract<31:24>(v9452)
  t1003 = extract<23:16>(v9452)
  t1004 = extract<15:8>(v9452)
  t1005 = extract<63:56>(v9485)
  t1006 = extract<55:48>(v9485)
  t1007 = extract<47:40>(v9485)
  t1008 = extract<39:32>(v9485)
  t1009 = extract<31:24>(v9485)
  t1010 = extract<23:16>(v9485)
  t1011 = extract<15:8>(v9485)
  t1012 = (extract<31:0>(v9506) * 0xb538d833)
  t1013 = extract<63:56>(v9619)
  t1014 = extract<55:48>(v9619)
  t1015 = extract<47:40>(v9619)
  t1016 = extract<39:32>(v9619)
  t1017 = extract<31:24>(v9619)
  t1018 = extract<23:16>(v9619)
  t1019 = extract<15:8>(v9619)
  t1020 = extract<63:56>(v9716)
  t1021 = extract<55:48>(v9716)
  t1022 = extract<47:40>(v9716)
  t1023 = extract<39:32>(v9716)
  t1024 = extract<31:24>(v9716)
  t1025 = extract<23:16>(v9716)
  t1026 = extract<15:8>(v9716)
  t1027 = extract<63:56>(v9789)
  t1028 = extract<55:48>(v9789)
  t1029 = extract<47:40>(v9789)
  t1030 = extract<39:32>(v9789)
  t1031 = extract<31:24>(v9789)
  t1032 = extract<23:16>(v9789)
  t1033 = extract<15:8>(v9789)
  t1034 = extract<63:56>(v9859)
  t1035 = extract<55:48>(v9859)
  t1036 = extract<47:40>(v9859)
  t1037 = extract<39:32>(v9859)
  t1038 = extract<31:24>(v9859)
  t1039 = extract<23:16>(v9859)
  t1040 = extract<15:8>(v9859)
  t1041 = extract<63:56>(v9890)
  t1042 = extract<55:48>(v9890)
  t1043 = extract<47:40>(v9890)
  t1044 = extract<39:32>(v9890)
  t1045 = extract<31:24>(v9890)
  t1046 = extract<23:16>(v9890)
  t1047 = extract<15:8>(v9890)
  t1048 = extract<7:0>(v10093)
  t1049 = (0x2 * extract<7:0>(v10093))
  t1050 = (0x3 * extract<7:0>(v10093))
  t1051 = (0x4 * extract<7:0>(v10093))
  t1052 = (0x5 * extract<7:0>(v10093))
  t1053 = (0x6 * extract<7:0>(v10093))
  t1054 = (0x7 * extract<7:0>(v10093))
  t1055 = (0x8 * extract<7:0>(v10093))
  t1056 = (0x9 * extract<7:0>(v10093))
  t1057 = (0xa * extract<7:0>(v10093))
  t1058 = (0xb * extract<7:0>(v10093))
  t1059 = (0xc * extract<7:0>(v10093))
  t1060 = (0xd * extract<7:0>(v10093))
  t1061 = (0xe * extract<7:0>(v10093))
  t1062 = (0xf * extract<7:0>(v10093))
  t1063 = (0x10 * extract<7:0>(v10093))
  t1064 = (0x11 * extract<7:0>(v10093))
  t1065 = (0x12 * extract<7:0>(v10093))
  t1066 = (0x13 * extract<7:0>(v10093))
  t1067 = (0x14 * extract<7:0>(v10093))
  t1068 = (0x15 * extract<7:0>(v10093))
  t1069 = (0x16 * extract<7:0>(v10093))
  t1070 = (0x17 * extract<7:0>(v10093))
  t1071 = (0x18 * extract<7:0>(v10093))
  t1072 = (0x19 * extract<7:0>(v10093))
  t1073 = (0x1a * extract<7:0>(v10093))
  t1074 = (0x1b * extract<7:0>(v10093))
  t1075 = (0x1c * extract<7:0>(v10093))
  t1076 = (0x1d * extract<7:0>(v10093))
  t1077 = (0x1e * extract<7:0>(v10093))
  t1078 = (0x1f * extract<7:0>(v10093))
  t1079 = (0x20 * extract<7:0>(v10093))
  t1080 = (0x21 * extract<7:0>(v10093))
  t1081 = (0x22 * extract<7:0>(v10093))
  t1082 = (0x23 * extract<7:0>(v10093))
  t1083 = (0x24 * extract<7:0>(v10093))
  t1084 = (0x25 * extract<7:0>(v10093))
  t1085 = (0x26 * extract<7:0>(v10093))
  t1086 = (0x27 * extract<7:0>(v10093))
  t1087 = (0x28 * extract<7:0>(v10093))
  t1088 = (0x29 * extract<7:0>(v10093))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811ff0f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18070a9ef: mov rbp, rsp
    rbp = v2783;

    // 0x18070a9f9: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18070aa01: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18070aa10: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x18070aa25: sub rax, rsi
    rax = t1;

    // 0x18070aa30: mov rdi, rax
    rdi = v2863;

    // 0x18070aa63: sub rdx, rsi
    rdx = t2;

    // 0x18070aa66: sub rdx, rdi
    rdx = v2915;

    // 0x18070aa69: imul rdx, r10
    rdx = v2923;

    // 0x18070aa7d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18070aa93: mov rsi, rcx
    rsi = v2952;

    // 0x18070aa96: mov r11, rcx
    r11 = v2952;

    // 0x18070aa99: xor rsi, rax
    rsi = t3;

    // 0x18070aa9c: imul rsi, rax
    rsi = t4;

    // 0x18070aaa0: mov rcx, rsi
    rcx = v2969;

    // 0x18070aaa3: shr rcx, 0x3c
    rcx = t5;

    // 0x18070aaa7: mov rdi, rsi
    rdi = v2969;

    // 0x18070aaaa: shr rdi, 0x20
    rdi = t6;

    // 0x18070aaae: shr rdi, cl
    rdi = t7;

    // 0x18070aab1: xor rdi, rsi
    rdi = t8;

    // 0x18070aab4: mov r9, rdi
    r9 = v2998;

    // 0x18070aac1: mov r8, r11
    r8 = v2960;

    // 0x18070aac4: xor r8, rdi
    r8 = t9;

    // 0x18070aac7: imul r8, rdi
    r8 = t10;

    // 0x18070aacb: mov rcx, r8
    rcx = v3018;

    // 0x18070aace: shr rcx, 0x3c
    rcx = t11;

    // 0x18070aad2: mov rsi, r8
    rsi = v3018;

    // 0x18070aad5: shr rsi, 0x20
    rsi = t12;

    // 0x18070aad9: shr rsi, cl
    rsi = t13;

    // 0x18070aadc: imul r9, rax
    r9 = t14;

    // 0x18070aae0: xor rsi, r8
    rsi = t15;

    // 0x18070aae3: imul rsi, rdi
    rsi = t16;

    // 0x18070aae7: xor rsi, r9
    rsi = t17;

    // 0x18070aaea: mov r15, r9
    r15 = v3047;

    // 0x18070aafb: mov rdi, r11
    rdi = v2960;

    // 0x18070aafe: xor rdi, rax
    rdi = t18;

    // 0x18070ab01: imul rdi, rax
    rdi = t19;

    // 0x18070ab05: mov rcx, rdi
    rcx = v3093;

    // 0x18070ab08: shr rcx, 0x3c
    rcx = t20;

    // 0x18070ab0c: mov r8, rdi
    r8 = v3093;

    // 0x18070ab0f: shr r8, 0x20
    r8 = t21;

    // 0x18070ab13: shr r8, cl
    r8 = t22;

    // 0x18070ab20: xor rcx, rsi
    rcx = t23;

    // 0x18070ab2a: xor r8, rdi
    r8 = t24;

    // 0x18070ab2d: imul r8, rax
    r8 = t25;

    // 0x18070ab31: xor r8, r9
    r8 = t26;

    // 0x18070ab42: xor rsi, r8
    rsi = t27;

    // 0x18070ab59: or rcx, rsi
    rcx = t28;

    // 0x18070ab5c: sete sil
    rsi = t29;

    // 0x18070ab6a: mov r8, r11
    r8 = v2960;

    // 0x18070ab6d: xor r8, rdi
    r8 = t30;

    // 0x18070ab70: imul r8, rdi
    r8 = t31;

    // 0x18070ab74: mov rcx, r8
    rcx = v3231;

    // 0x18070ab77: shr rcx, 0x3c
    rcx = t32;

    // 0x18070ab7b: mov r9, r8
    r9 = v3231;

    // 0x18070ab7e: shr r9, 0x20
    r9 = t33;

    // 0x18070ab82: shr r9, cl
    r9 = t34;

    // 0x18070ab85: xor r9, r8
    r9 = t35;

    // 0x18070ab88: imul r9, rdi
    r9 = t36;

    // 0x18070ab8c: and sil, r10b
    rsi = t37;

    // 0x18070ab8f: xor r9, r15
    r9 = t38;

    // 0x18070ab9e: xor rdi, r9
    rdi = t39;

    // 0x18070aba8: sete cl
    rcx = t40;

    // 0x18070abab: mov r11, rcx
    r11 = v3312;

    // 0x18070abae: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18070abbd: mov r9, rax
    r9 = v3316;

    // 0x18070abc0: xor r9, r8
    r9 = t41;

    // 0x18070abc3: imul r9, r8
    r9 = t42;

    // 0x18070abc7: mov rcx, r9
    rcx = v3329;

    // 0x18070abca: shr rcx, 0x3c
    rcx = t43;

    // 0x18070abce: mov rdi, r9
    rdi = v3329;

    // 0x18070abd1: shr rdi, 0x20
    rdi = t44;

    // 0x18070abd5: shr rdi, cl
    rdi = t45;

    // 0x18070abd8: movzx ecx, sil
    rcx = t46;

    // 0x18070abdc: and r11d, ecx
    r11 = t47;

    // 0x18070abdf: mov r15, r11
    r15 = v3363;

    // 0x18070abe6: xor rdi, r9
    rdi = t48;

    // 0x18070abe9: imul rdi, r8
    rdi = t49;

    // 0x18070abf7: mov r8, rax
    r8 = v3316;

    // 0x18070abfa: xor r8, rsi
    r8 = t50;

    // 0x18070abfd: imul r8, rsi
    r8 = t51;

    // 0x18070ac01: mov rcx, r8
    rcx = v3405;

    // 0x18070ac04: shr rcx, 0x3c
    rcx = t52;

    // 0x18070ac08: mov r9, r8
    r9 = v3405;

    // 0x18070ac0b: shr r9, 0x20
    r9 = t53;

    // 0x18070ac0f: shr r9, cl
    r9 = t54;

    // 0x18070ac12: xor r9, r8
    r9 = t55;

    // 0x18070ac15: imul r9, rsi
    r9 = t56;

    // 0x18070ac19: xor rdi, r9
    rdi = t57;

    // 0x18070ac1c: mov r11, r9
    r11 = v3441;

    // 0x18070ac29: xor rsi, rdi
    rsi = t58;

    // 0x18070ac36: mov r9, rax
    r9 = v3316;

    // 0x18070ac3d: xor r9, r8
    r9 = t59;

    // 0x18070ac40: imul r9, r8
    r9 = t60;

    // 0x18070ac44: mov rcx, r9
    rcx = v3485;

    // 0x18070ac47: shr rcx, 0x3c
    rcx = t61;

    // 0x18070ac4b: mov rdi, r9
    rdi = v3485;

    // 0x18070ac4e: shr rdi, 0x20
    rdi = t62;

    // 0x18070ac52: shr rdi, cl
    rdi = t63;

    // 0x18070ac55: xor rdi, r9
    rdi = t64;

    // 0x18070ac58: imul rdi, r8
    rdi = t65;

    // 0x18070ac5c: mov r10, r11
    r10 = v3452;

    // 0x18070ac66: xor rdi, r11
    rdi = t66;

    // 0x18070ac73: xor rax, r8
    rax = t67;

    // 0x18070ac76: imul rax, r8
    rax = t68;

    // 0x18070ac7a: mov rcx, rax
    rcx = v3554;

    // 0x18070ac7d: shr rcx, 0x3c
    rcx = t69;

    // 0x18070ac81: mov r11, rax
    r11 = v3554;

    // 0x18070ac84: shr r11, 0x20
    r11 = t70;

    // 0x18070ac88: shr r11, cl
    r11 = t71;

    // 0x18070ac95: xor rcx, rdi
    rcx = t72;

    // 0x18070ac98: or rcx, rsi
    rcx = t73;

    // 0x18070ac9b: xor r11, rax
    r11 = t74;

    // 0x18070ac9e: imul r11, r8
    r11 = t75;

    // 0x18070aca2: xor r11, r10
    r11 = t76;

    // 0x18070acaf: xor rsi, r11
    rsi = t77;

    // 0x18070acb2: mov r9, rbx
    r9 = v2820;

    // 0x18070acc6: or rsi, rcx
    rsi = t78;

    // 0x18070acce: sete al
    rax = t79;

    // 0x18070acd1: and eax, r14d
    rax = t80;

    // 0x18070acdb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2824;

    // 0x18070ace9: mov r8, rax
    r8 = v3669;

    // 0x18070acec: or r8, rsi
    r8 = t81;

    // 0x18070ad06: or rax, rsi
    rax = v3753;

    // 0x18070ad09: or rax, r15
    rax = t82;

    // 0x18070ad0c: or rax, r8
    rax = t83;

    // 0x18070ad20: or rax, rcx
    rax = v3769;

    // 0x18070ad2d: imul rcx, rax
    rcx = t84;

    // 0x18070ad3b: add rax, rcx
    rax = t85;

    // 0x18070ad3e: imul rax, qword ptr [r12 + 0xc0]
    rax = t86;

    // 0x18070ad4e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18070ad56: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18070ad62: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18070ad6b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18070ad77: mov rax, r12
    rax = v2673;

    // 0x18070ad81: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18070ad90: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18070ad98: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x18070ada6: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x18070adb4: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x18070adb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2863;

    // 0x18070adbc: add rax, rcx
    rax = v3944;

    // 0x18070adcd: mov rsi, r11
    rsi = v3956;

    // 0x18070add0: xor rsi, rax
    rsi = v3958;

    // 0x18070add7: mov rcx, rsi
    rcx = v3969;

    // 0x18070adde: mov r8, rsi
    r8 = v3969;

    // 0x18070adf2: mov rbx, r11
    rbx = v3956;

    // 0x18070adf5: xor rbx, rdi
    rbx = v3998;

    // 0x18070adfc: mov rcx, rbx
    rcx = v4009;

    // 0x18070ae03: mov rdx, rbx
    rdx = v4009;

    // 0x18070ae32: sub rax, r12
    rax = t87;

    // 0x18070ae3d: lea r14, [rax + rcx]
    r14 = t88;

    // 0x18070ae41: sub r14, rsi
    r14 = t89;

    // 0x18070ae68: mov r9, r11
    r9 = v3956;

    // 0x18070ae6b: xor r9, r8
    r9 = v4130;

    // 0x18070ae72: mov rcx, r9
    rcx = v4141;

    // 0x18070ae79: mov rdi, r9
    rdi = v4141;

    // 0x18070aeab: mov r13, r11
    r13 = v3956;

    // 0x18070aeae: xor r13, r9
    r13 = v4206;

    // 0x18070aeb5: mov rcx, r13
    rcx = v4217;

    // 0x18070aebc: mov r10, r13
    r10 = v4217;

    // 0x18070aef6: add rax, r9
    rax = t90;

    // 0x18070aef9: sub rax, rsi
    rax = t91;

    // 0x18070aefc: sub rax, rdi
    rax = v4305;

    // 0x18070aeff: add rsi, r12
    rsi = t92;

    // 0x18070af02: add rsi, rdi
    rsi = v4321;

    // 0x18070af05: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2911;

    // 0x18070af0c: imul rax, rbx
    rax = v4313;

    // 0x18070af10: add rsi, rax
    rsi = t93;

    // 0x18070af21: sub rsi, r11
    rsi = v4353;

    // 0x18070af26: or rcx, r8
    rcx = v4197;

    // 0x18070af37: add rsi, r11
    rsi = v3956;

    // 0x18070af3e: sub rax, rsi
    rax = v4409;

    // 0x18070af41: mov r10, qword ptr [rbp - 0x18]
    r10 = v2824;

    // 0x18070af49: mov rdi, r9
    rdi = v4295;

    // 0x18070af4c: sub rdi, rsi
    rdi = v4425;

    // 0x18070af4f: sub rdi, rax
    rdi = v4427;

    // 0x18070af52: mov rcx, rax
    rcx = v4421;

    // 0x18070af55: imul rdi, rbx
    rdi = v4435;

    // 0x18070af59: mov r8, rdi
    r8 = v4445;

    // 0x18070af5c: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x18070af60: sub rax, rsi
    rax = v4451;

    // 0x18070af63: add rax, qword ptr [rbp - 0x10]
    rax = v4453;

    // 0x18070af67: sub rax, rcx
    rax = v4461;

    // 0x18070af6e: add rdi, r8
    rdi = v4449;

    // 0x18070af71: sub rax, r8
    rax = t94;

    // 0x18070af7e: xor r11, r8
    r11 = v4495;

    // 0x18070af85: mov rcx, r11
    rcx = v4504;

    // 0x18070af8c: mov r9, r11
    r9 = v4504;

    // 0x18070af96: imul rax, qword ptr [rbp - 0x88]
    rax = v4487;

    // 0x18070afbd: imul rcx, r15
    rcx = v4570;

    // 0x18070afcb: mov rax, rdx
    rax = v4582;

    // 0x18070afd5: add rax, rcx
    rax = v4578;

    // 0x18070afe2: mov r8, qword ptr [rbp - 0x20]
    r8 = v2960;

    // 0x18070afe6: xor r8, rdi
    r8 = t95;

    // 0x18070afe9: imul r8, rdi
    r8 = t96;

    // 0x18070afed: mov rcx, r8
    rcx = v4617;

    // 0x18070aff0: shr rcx, 0x3c
    rcx = t97;

    // 0x18070aff4: mov r9, r8
    r9 = v4617;

    // 0x18070aff7: shr r9, 0x20
    r9 = t98;

    // 0x18070affb: shr r9, cl
    r9 = t99;

    // 0x18070affe: xor r9, r8
    r9 = t100;

    // 0x18070b001: imul r9, rdi
    r9 = t101;

    // 0x18070b005: xor r9, qword ptr [rbp - 0x30]
    r9 = t102;

    // 0x18070b016: mov r12, qword ptr [rbp - 0x40]
    r12 = v3740;

    // 0x18070b01a: imul r8, r12
    r8 = v4666;

    // 0x18070b01e: sub r9, rax
    r9 = t103;

    // 0x18070b021: sub r9, r8
    r9 = t104;

    // 0x18070b02e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3316;

    // 0x18070b032: xor r11, r10
    r11 = t105;

    // 0x18070b035: imul r11, r10
    r11 = t106;

    // 0x18070b039: mov rcx, r11
    rcx = v4707;

    // 0x18070b03c: shr rcx, 0x3c
    rcx = t107;

    // 0x18070b040: mov rdi, r11
    rdi = v4707;

    // 0x18070b043: shr rdi, 0x20
    rdi = t108;

    // 0x18070b047: shr rdi, cl
    rdi = t109;

    // 0x18070b054: add rcx, r9
    rcx = t110;

    // 0x18070b057: xor rdi, r11
    rdi = t111;

    // 0x18070b05a: imul rdi, r10
    rdi = t112;

    // 0x18070b05e: xor rdi, qword ptr [rbp - 0xa8]
    rdi = t113;

    // 0x18070b069: mov r13, qword ptr [rbp - 0x48]
    r13 = v3363;

    // 0x18070b06d: imul rcx, r13
    rcx = t114;

    // 0x18070b071: mov r9, rdi
    r9 = v4757;

    // 0x18070b074: sub r9, rax
    r9 = t115;

    // 0x18070b077: sub r9, r8
    r9 = t116;

    // 0x18070b07a: add r8, rcx
    r8 = t117;

    // 0x18070b07d: sub r9, rcx
    r9 = t118;

    // 0x18070b080: lea rcx, [rax + r8]
    rcx = t119;

    // 0x18070b084: sub rdx, rcx
    rdx = t120;

    // 0x18070b087: mov r15, qword ptr [rbp - 0x50]
    r15 = v3698;

    // 0x18070b08b: imul rdx, r15
    rdx = v4817;

    // 0x18070b08f: sub r9, rdx
    r9 = t121;

    // 0x18070b09c: add r10, r9
    r10 = t122;

    // 0x18070b09f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3669;

    // 0x18070b0a3: imul r10, r11
    r10 = t123;

    // 0x18070b0a7: add rcx, rdx
    rcx = t124;

    // 0x18070b0aa: add rcx, r10
    rcx = t125;

    // 0x18070b0b7: sub r9, rcx
    r9 = t126;

    // 0x18070b0be: add rax, r8
    rax = t127;

    // 0x18070b0c1: add rax, rdx
    rax = t128;

    // 0x18070b0c4: add rax, r10
    rax = t129;

    // 0x18070b0d1: add rdx, rax
    rdx = t130;

    // 0x18070b0d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3787;

    // 0x18070b0df: add rdx, r9
    rdx = v4915;

    // 0x18070b0f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v2820;

    // 0x18070b0fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v3851;

    // 0x18070b101: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3916;

    // 0x18070b105: sub rax, rcx
    rax = t131;

    // 0x18070b108: sub rax, r9
    rax = t132;

    // 0x18070b115: add r8, rax
    r8 = t133;

    // 0x18070b118: mov rdx, r12
    rdx = v4674;

    // 0x18070b11b: or rdx, qword ptr [rbp - 0x18]
    rdx = v4989;

    // 0x18070b11f: mov r10, rdx
    r10 = v4991;

    // 0x18070b125: mov rbx, r13
    rbx = v4775;

    // 0x18070b128: mov rax, r13
    rax = v4775;

    // 0x18070b12b: or rbx, r11
    rbx = t134;

    // 0x18070b12e: mov r12, r11
    r12 = v4849;

    // 0x18070b131: or rbx, r10
    rbx = t135;

    // 0x18070b134: mov r10, rbx
    r10 = v5020;

    // 0x18070b137: mov r13, rbx
    r13 = v5020;

    // 0x18070b13e: mov r11, qword ptr [rbp - 0x78]
    r11 = v4379;

    // 0x18070b142: or r10, r11
    r10 = t136;

    // 0x18070b145: imul r10, r8
    r10 = t137;

    // 0x18070b149: add r9, rcx
    r9 = t138;

    // 0x18070b156: add r8, r9
    r8 = t139;

    // 0x18070b159: add r8, r10
    r8 = t140;

    // 0x18070b15c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3877;

    // 0x18070b163: sub rbx, rsi
    rbx = v5081;

    // 0x18070b166: imul rbx, r13
    rbx = t141;

    // 0x18070b16a: add rbx, rsi
    rbx = v5091;

    // 0x18070b17e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3903;

    // 0x18070b185: sub rcx, rsi
    rcx = t142;

    // 0x18070b192: add rcx, r9
    rcx = t143;

    // 0x18070b195: or rdx, rax
    rdx = t144;

    // 0x18070b198: or rdx, r11
    rdx = t145;

    // 0x18070b19b: mov r13, r11
    r13 = v5042;

    // 0x18070b19e: imul rdx, rcx
    rdx = t146;

    // 0x18070b1a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v4537;

    // 0x18070b1a9: sub r10, rdx
    r10 = t147;

    // 0x18070b1ac: add r10, r9
    r10 = t148;

    // 0x18070b1af: imul r10, r15
    r10 = v5178;

    // 0x18070b1b3: mov r9, r12
    r9 = v5018;

    // 0x18070b1b6: or r9, rdi
    r9 = v5190;

    // 0x18070b1b9: mov r15, rdi
    r15 = v4923;

    // 0x18070b1bc: sub rcx, rdx
    rcx = t149;

    // 0x18070b1bf: sub rcx, r10
    rcx = t150;

    // 0x18070b1c2: imul rcx, r9
    rcx = t151;

    // 0x18070b1c6: add rdx, rsi
    rdx = t152;

    // 0x18070b1c9: add rdx, r10
    rdx = t153;

    // 0x18070b1d6: add rsi, rdx
    rsi = t154;

    // 0x18070b1d9: add rsi, rcx
    rsi = t155;

    // 0x18070b1dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3294;

    // 0x18070b1e3: or rcx, qword ptr [rbp - 0x100]
    rcx = t156;

    // 0x18070b1ed: mov rax, r14
    rax = v4950;

    // 0x18070b1f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v2805;

    // 0x18070b1f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3931;

    // 0x18070b1fd: sub r11, rdi
    r11 = t157;

    // 0x18070b207: or rcx, qword ptr [rbp - 0x108]
    rcx = t158;

    // 0x18070b20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x18070b215: mov r9, qword ptr [rbp - 0x20]
    r9 = v4929;

    // 0x18070b22b: setne sil
    rsi = t159;

    // 0x18070b239: imul r10, r13
    r10 = v5348;

    // 0x18070b250: mov r12, qword ptr [rbp - 0x48]
    r12 = v3363;

    // 0x18070b254: or r12, qword ptr [rbp - 0x40]
    r12 = t160;

    // 0x18070b258: sub r10, r9
    r10 = v5350;

    // 0x18070b268: imul rbx, r12
    rbx = t161;

    // 0x18070b26c: or sil, r14b
    rsi = t159;

    // 0x18070b26f: and sil, dl
    rsi = t162;

    // 0x18070b272: sub r10, rbx
    r10 = t163;

    // 0x18070b275: add r8, r10
    r8 = t164;

    // 0x18070b278: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3713;

    // 0x18070b27f: imul r8, rdx
    r8 = t165;

    // 0x18070b283: or rdx, r15
    rdx = v5423;

    // 0x18070b286: movzx esi, sil
    rsi = t166;

    // 0x18070b28a: or rdx, rsi
    rdx = t167;

    // 0x18070b28d: imul rdx, r11
    rdx = t168;

    // 0x18070b291: add rdx, rdi
    rdx = t169;

    // 0x18070b29b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3823;

    // 0x18070b2a9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2807;

    // 0x18070b2b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4537;

    // 0x18070b2b4: sub rdx, rsi
    rdx = v5483;

    // 0x18070b2bc: add rdx, rsi
    rdx = v5485;

    // 0x18070b2c6: mov rdi, rax
    rdi = v5266;

    // 0x18070b2cd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3918;

    // 0x18070b2d4: mov rdx, r12
    rdx = v5535;

    // 0x18070b2d7: and rdx, 0xffffffffffffff00
    rdx = t170;

    // 0x18070b2e1: or rax, rdx
    rax = t171;

    // 0x18070b2ee: imul rsi, rax
    rsi = t172;

    // 0x18070b2fc: imul r11, rax
    r11 = t173;

    // 0x18070b300: mov rax, r12
    rax = v5535;

    // 0x18070b303: add rax, r11
    rax = t174;

    // 0x18070b306: imul rax, qword ptr [rbp - 0xf8]
    rax = t175;

    // 0x18070b30e: mov r12, rax
    r12 = v5577;

    // 0x18070b311: mov rax, rdi
    rax = v5518;

    // 0x18070b31b: or rax, rdx
    rax = t176;

    // 0x18070b328: imul rdx, rax
    rdx = t177;

    // 0x18070b32c: add rdx, r11
    rdx = t178;

    // 0x18070b32f: add rsi, r12
    rsi = t179;

    // 0x18070b332: sub rdx, r12
    rdx = t180;

    // 0x18070b339: add rdx, rsi
    rdx = v5623;

    // 0x18070b34d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3698;

    // 0x18070b351: imul rax, rsi
    rax = v5662;

    // 0x18070b35f: imul rdx, rsi
    rdx = v5670;

    // 0x18070b370: add rsi, qword ptr [rbp - 0x28]
    rsi = t181;

    // 0x18070b374: imul rsi, qword ptr [rbp - 0x58]
    rsi = t182;

    // 0x18070b379: sub rdx, rsi
    rdx = t183;

    // 0x18070b386: add rdi, rdx
    rdi = t184;

    // 0x18070b38d: add rax, rsi
    rax = t185;

    // 0x18070b39a: add rdx, rax
    rdx = t186;

    // 0x18070b3a1: add rdx, rdi
    rdx = v5734;

    // 0x18070b3b5: imul rax, r13
    rax = v5765;

    // 0x18070b3b9: sub r10, r8
    r10 = t187;

    // 0x18070b3c6: add rdx, r10
    rdx = t188;

    // 0x18070b3d1: add rax, r9
    rax = v5793;

    // 0x18070b3d4: add rax, rbx
    rax = t189;

    // 0x18070b3d7: add rax, r8
    rax = t190;

    // 0x18070b3da: add rax, rdx
    rax = v5817;

    // 0x18070b3e7: add rdx, rax
    rdx = t191;

    // 0x18070b3ea: add rdx, qword ptr [rbp - 0x20]
    rdx = t192;

    // 0x18070b3ee: mov r12, rcx
    r12 = v5298;

    // 0x18070b3f8: pop rbp
    rbp = v2057;

    // 0x1812a1f1d: mov rbp, rsp
    rbp = v5866;

    // 0x1812a1f27: mov rax, qword ptr [r12 + 0xc0]
    rax = v5470;

    // 0x1812a1f2f: mov r13, qword ptr [r12 + 0x198]
    r13 = v5746;

    // 0x1812a1f44: imul rcx, rax
    rcx = t193;

    // 0x1812a1f48: mov rbx, rcx
    rbx = v5901;

    // 0x1812a1f52: mov rcx, rax
    rcx = v5888;

    // 0x1812a1f66: xor r8, r13
    r8 = t194;

    // 0x1812a1f89: seta dl
    rdx = t195;

    // 0x1812a1f9e: imul rsi, rcx
    rsi = t196;

    // 0x1812a1fa9: add rdi, rsi
    rdi = t197;

    // 0x1812a1fb0: sub rdi, r8
    rdi = t198;

    // 0x1812a1fbd: add rcx, rdi
    rcx = t199;

    // 0x1812a1fc0: imul rcx, rdx
    rcx = t200;

    // 0x1812a1fd1: setb r9b
    r9 = t201;

    // 0x1812a1fe5: seta r10b
    r10 = t202;

    // 0x1812a1fe9: mov rax, r10
    rax = v6064;

    // 0x1812a1ff6: xor r10, r13
    r10 = t203;

    // 0x1812a1ff9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1812a2008: add rdi, rsi
    rdi = t204;

    // 0x1812a200b: add r10, rdi
    r10 = t205;

    // 0x1812a200e: sub r10, r8
    r10 = t206;

    // 0x1812a2011: sub r10, rcx
    r10 = t207;

    // 0x1812a201e: add r11, r10
    r11 = t208;

    // 0x1812a2021: add r8, rbx
    r8 = t209;

    // 0x1812a2024: add r8, rcx
    r8 = t210;

    // 0x1812a202b: imul r11, rax
    r11 = t211;

    // 0x1812a202f: add r8, r11
    r8 = t212;

    // 0x1812a203c: xor rcx, r13
    rcx = t213;

    // 0x1812a2049: xor r10, r13
    r10 = t214;

    // 0x1812a204c: sub r10, rcx
    r10 = t215;

    // 0x1812a2059: add r11, r10
    r11 = t216;

    // 0x1812a2066: add r10, rcx
    r10 = t217;

    // 0x1812a2069: imul r11, rax
    r11 = t218;

    // 0x1812a206d: add r10, r11
    r10 = t219;

    // 0x1812a2070: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5499;

    // 0x1812a2082: mov r14, rdx
    r14 = v6229;

    // 0x1812a2085: xor r14, rbx
    r14 = v6231;

    // 0x1812a208c: mov rcx, r14
    rcx = v6242;

    // 0x1812a2093: mov r11, r14
    r11 = v6242;

    // 0x1812a20ae: mov r12, rdx
    r12 = v6229;

    // 0x1812a20b1: xor r12, r15
    r12 = v6271;

    // 0x1812a20b8: mov rcx, r12
    rcx = v6293;

    // 0x1812a20bf: mov rax, r12
    rax = v6293;

    // 0x1812a20f1: mov r14, rdx
    r14 = v6229;

    // 0x1812a20f8: xor r14, r11
    r14 = v6360;

    // 0x1812a20ff: mov rcx, r14
    rcx = v6382;

    // 0x1812a2106: mov r15, r14
    r15 = v6382;

    // 0x1812a211a: mov r12, rax
    r12 = v6340;

    // 0x1812a212e: mov r11d, r13d
    r11 = t220;

    // 0x1812a2131: xor r11b, 1
    r11 = t221;

    // 0x1812a2135: mov eax, r11d
    rax = t222;

    // 0x1812a214c: xor rdx, r11
    rdx = v6477;

    // 0x1812a2153: mov rcx, rdx
    rcx = v6486;

    // 0x1812a215a: mov r15, rdx
    r15 = v6486;

    // 0x1812a216b: mov r14, qword ptr [rbp - 0x10]
    r14 = v6066;

    // 0x1812a2196: or r9b, al
    r9 = t223;

    // 0x1812a2199: movzx ecx, r9b
    rcx = t224;

    // 0x1812a219d: and ecx, 1
    rcx = t225;

    // 0x1812a21a0: or rcx, r11
    rcx = v6588;

    // 0x1812a21ad: imul r9, rcx
    r9 = t226;

    // 0x1812a21bb: add r11, r9
    r11 = t227;

    // 0x1812a21be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5851;

    // 0x1812a21c5: imul r11, qword ptr [rcx + 0xb8]
    r11 = t228;

    // 0x1812a21d4: mov rax, qword ptr [rcx]
    rax = v5300;

    // 0x1812a21db: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x1812a21e3: mov rax, qword ptr [rcx + 0x38]
    rax = v5073;

    // 0x1812a21eb: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x1812a21f6: mov r9, qword ptr [rcx + 0x78]
    r9 = v5095;

    // 0x1812a2201: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2247;

    // 0x1812a220f: mov r9, qword ptr [rcx + 0x178]
    r9 = v5643;

    // 0x1812a2235: xor rcx, r13
    rcx = t229;

    // 0x1812a2238: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5994;

    // 0x1812a223c: mov r8, rdx
    r8 = v6748;

    // 0x1812a223f: sub r8, rcx
    r8 = t230;

    // 0x1812a224c: add r9, r8
    r9 = t231;

    // 0x1812a224f: mov r15, qword ptr [rbp - 0x20]
    r15 = v5971;

    // 0x1812a2253: imul r9, r15
    r9 = t232;

    // 0x1812a2257: mov r12, qword ptr [rbp - 0x98]
    r12 = v5901;

    // 0x1812a225e: add rcx, r12
    rcx = t233;

    // 0x1812a2261: add rcx, r9
    rcx = t234;

    // 0x1812a226e: mov rax, qword ptr [r8 + rcx]
    rax = v6221;

    // 0x1812a2283: xor r11, r13
    r11 = t235;

    // 0x1812a2286: mov rcx, rdx
    rcx = v6748;

    // 0x1812a2289: sub rcx, r11
    rcx = t236;

    // 0x1812a2296: add r8, rcx
    r8 = t237;

    // 0x1812a2299: imul r8, r15
    r8 = t238;

    // 0x1812a229d: add r11, r12
    r11 = t239;

    // 0x1812a22a0: add r11, r8
    r11 = t240;

    // 0x1812a22ad: xor rcx, r13
    rcx = t241;

    // 0x1812a22b0: mov r9, rdx
    r9 = v6748;

    // 0x1812a22b3: sub r9, rcx
    r9 = t242;

    // 0x1812a22c0: add r8, r9
    r8 = t243;

    // 0x1812a22c3: mov r9, r8
    r9 = v6879;

    // 0x1812a22c6: imul r9, r15
    r9 = t244;

    // 0x1812a22eb: seta r10b
    r10 = t245;

    // 0x1812a22f9: mov r11, qword ptr [rbx + r11]
    r11 = v6221;

    // 0x1812a230e: xor r11, r13
    r11 = t246;

    // 0x1812a2311: add r11, rdi
    r11 = t247;

    // 0x1812a2314: sub r11, rcx
    r11 = t248;

    // 0x1812a2317: sub r11, r9
    r11 = t249;

    // 0x1812a2324: add rbx, r11
    rbx = t250;

    // 0x1812a2327: sub r8, r9
    r8 = t251;

    // 0x1812a232a: add rcx, r12
    rcx = t252;

    // 0x1812a232d: add rcx, r9
    rcx = t253;

    // 0x1812a2330: imul rbx, r10
    rbx = t254;

    // 0x1812a2334: sub r8, rbx
    r8 = t255;

    // 0x1812a2337: add rcx, rbx
    rcx = t256;

    // 0x1812a233a: imul r8, r14
    r8 = t257;

    // 0x1812a233e: add rcx, r8
    rcx = t258;

    // 0x1812a235d: xor r8, r13
    r8 = t259;

    // 0x1812a236a: xor r9, r13
    r9 = t260;

    // 0x1812a236d: add r9, rdi
    r9 = t261;

    // 0x1812a2370: sub r9, r8
    r9 = t262;

    // 0x1812a237d: add rcx, r9
    rcx = t263;

    // 0x1812a2380: imul rcx, r15
    rcx = t264;

    // 0x1812a2384: add rcx, r8
    rcx = t265;

    // 0x1812a2391: xor r9, r13
    r9 = t266;

    // 0x1812a239e: add r8, r9
    r8 = t267;

    // 0x1812a23a1: sub rdi, rcx
    rdi = t268;

    // 0x1812a23a4: add r8, rdi
    r8 = t269;

    // 0x1812a23a7: imul r8, r10
    r8 = t270;

    // 0x1812a23b5: xor r11, r13
    r11 = t271;

    // 0x1812a23c2: sub r9, r11
    r9 = t272;

    // 0x1812a23c5: add rsi, r9
    rsi = t273;

    // 0x1812a23c8: add r9, rdx
    r9 = t274;

    // 0x1812a23cb: sub rdx, rcx
    rdx = t275;

    // 0x1812a23ce: sub rdx, r8
    rdx = t276;

    // 0x1812a23db: add rdi, rdx
    rdi = t277;

    // 0x1812a23de: add rcx, r12
    rcx = t278;

    // 0x1812a23e1: add rcx, r8
    rcx = t279;

    // 0x1812a23e4: imul rdi, r14
    rdi = t280;

    // 0x1812a23e8: add rcx, rdi
    rcx = t281;

    // 0x1812a2400: add rcx, rsi
    rcx = v7169;

    // 0x1812a2403: imul rcx, r15
    rcx = t282;

    // 0x1812a2407: add rsi, rax
    rsi = v7169;

    // 0x1812a240a: sub rsi, rcx
    rsi = t283;

    // 0x1812a240d: sub r9, rcx
    r9 = t284;

    // 0x1812a2410: add r11, r12
    r11 = t285;

    // 0x1812a2413: add r11, rcx
    r11 = t286;

    // 0x1812a2416: imul rsi, r10
    rsi = t287;

    // 0x1812a241a: sub r9, rsi
    r9 = t288;

    // 0x1812a241d: add r11, rsi
    r11 = t289;

    // 0x1812a2420: imul r9, r14
    r9 = t290;

    // 0x1812a2424: add r11, r9
    r11 = t291;

    // 0x1812a2431: mov rax, qword ptr [rbp - 0x88]
    rax = v6796;

    // 0x1812a2438: mov r8, rax
    r8 = v7340;

    // 0x1812a243b: xor r8, rdx
    r8 = t292;

    // 0x1812a243e: imul r8, rdx
    r8 = t293;

    // 0x1812a2442: mov rcx, r8
    rcx = v7351;

    // 0x1812a2445: shr rcx, 0x3c
    rcx = t294;

    // 0x1812a2449: mov rdi, r8
    rdi = v7351;

    // 0x1812a244c: shr rdi, 0x20
    rdi = t295;

    // 0x1812a2450: shr rdi, cl
    rdi = t296;

    // 0x1812a245d: mov rbx, rax
    rbx = v7340;

    // 0x1812a2460: mov r14, rax
    r14 = v7340;

    // 0x1812a2463: xor rbx, r9
    rbx = t297;

    // 0x1812a2466: imul rbx, r9
    rbx = t298;

    // 0x1812a246a: mov rcx, rbx
    rcx = v7393;

    // 0x1812a246d: shr rcx, 0x3c
    rcx = t299;

    // 0x1812a2471: mov rax, rbx
    rax = v7393;

    // 0x1812a2474: shr rax, 0x20
    rax = t300;

    // 0x1812a2478: shr rax, cl
    rax = t301;

    // 0x1812a247b: xor rdi, r8
    rdi = t302;

    // 0x1812a247e: imul rdi, rdx
    rdi = t303;

    // 0x1812a2482: xor rax, rbx
    rax = t304;

    // 0x1812a2485: imul rax, r9
    rax = t305;

    // 0x1812a2489: xor rdi, rax
    rdi = t306;

    // 0x1812a2496: add rdx, rdi
    rdx = t307;

    // 0x1812a24a3: mov r8, r14
    r8 = v7384;

    // 0x1812a24a6: xor r8, rdi
    r8 = t308;

    // 0x1812a24a9: imul r8, rdi
    r8 = t309;

    // 0x1812a24ad: mov rcx, r8
    rcx = v7472;

    // 0x1812a24b0: shr rcx, 0x3c
    rcx = t310;

    // 0x1812a24b4: mov r9, r8
    r9 = v7472;

    // 0x1812a24b7: shr r9, 0x20
    r9 = t311;

    // 0x1812a24bb: shr r9, cl
    r9 = t312;

    // 0x1812a24be: xor r9, r8
    r9 = t313;

    // 0x1812a24c1: imul r9, rdi
    r9 = t314;

    // 0x1812a24c5: xor r9, rax
    r9 = t315;

    // 0x1812a24d2: xor rdi, r9
    rdi = t316;

    // 0x1812a24df: mov r9, r14
    r9 = v7384;

    // 0x1812a24e2: xor r9, r8
    r9 = t317;

    // 0x1812a24e5: imul r9, r8
    r9 = t318;

    // 0x1812a24e9: mov rcx, r9
    rcx = v7539;

    // 0x1812a24ec: shr rcx, 0x3c
    rcx = t319;

    // 0x1812a24f0: mov rbx, r9
    rbx = v7539;

    // 0x1812a24f3: shr rbx, 0x20
    rbx = t320;

    // 0x1812a24f7: shr rbx, cl
    rbx = t321;

    // 0x1812a24fa: xor rbx, r9
    rbx = t322;

    // 0x1812a24fd: imul rbx, r8
    rbx = t323;

    // 0x1812a2501: xor rbx, rax
    rbx = t324;

    // 0x1812a250e: xor rcx, rbx
    rcx = t325;

    // 0x1812a2513: or rcx, rdi
    rcx = t326;

    // 0x1812a2516: sete bl
    rbx = t327;

    // 0x1812a2523: mov r8, r14
    r8 = v7384;

    // 0x1812a2526: xor r8, rdi
    r8 = t328;

    // 0x1812a2529: imul r8, rdi
    r8 = t329;

    // 0x1812a252d: mov rcx, r8
    rcx = v7622;

    // 0x1812a2530: shr rcx, 0x3c
    rcx = t330;

    // 0x1812a2534: mov r9, r8
    r9 = v7622;

    // 0x1812a2537: shr r9, 0x20
    r9 = t331;

    // 0x1812a253b: shr r9, cl
    r9 = t332;

    // 0x1812a253e: xor r9, r8
    r9 = t333;

    // 0x1812a2541: imul r9, rdi
    r9 = t334;

    // 0x1812a2545: xor r9, rax
    r9 = t335;

    // 0x1812a2557: sete dil
    rdi = t336;

    // 0x1812a255b: and edi, ebx
    rdi = t337;

    // 0x1812a255d: imul rdi, rdx
    rdi = t338;

    // 0x1812a256b: mov r14, qword ptr [rbp - 0x40]
    r14 = v6229;

    // 0x1812a256f: mov rdx, r14
    rdx = v7702;

    // 0x1812a2572: xor rdx, rax
    rdx = v7700;

    // 0x1812a2579: mov rcx, rdx
    rcx = v7713;

    // 0x1812a2580: mov r8, rdx
    r8 = v7713;

    // 0x1812a2597: mov rbx, r14
    rbx = v7702;

    // 0x1812a259a: xor rbx, r9
    rbx = v7749;

    // 0x1812a25a1: mov rcx, rbx
    rcx = v7760;

    // 0x1812a25a8: mov rdx, rbx
    rdx = v7760;

    // 0x1812a25ca: mov r9, r14
    r9 = v7702;

    // 0x1812a25cd: mov rsi, r14
    rsi = v7702;

    // 0x1812a25d0: xor r9, rax
    r9 = v7811;

    // 0x1812a25d7: mov rcx, r9
    rcx = v7824;

    // 0x1812a25de: mov rbx, r9
    rbx = v7824;

    // 0x1812a2610: mov r8d, r13d
    r8 = t339;

    // 0x1812a2613: and r8d, r15d
    r8 = t340;

    // 0x1812a2624: sub r14, rdi
    r14 = t341;

    // 0x1812a2627: add r14, 0x627ff
    r14 = t342;

    // 0x1812a262e: imul r14, r8
    r14 = t343;

    // 0x1812a2642: mov r9, rsi
    r9 = v7815;

    // 0x1812a2645: xor r9, r8
    r9 = v7953;

    // 0x1812a264c: mov rcx, r9
    rcx = v7964;

    // 0x1812a2653: mov rbx, r9
    rbx = v7964;

    // 0x1812a268a: mov rbx, rcx
    rbx = v8039;

    // 0x1812a269b: mov r9, rsi
    r9 = v7815;

    // 0x1812a269e: xor r9, r8
    r9 = v8045;

    // 0x1812a26a5: mov rcx, r9
    rcx = v8056;

    // 0x1812a26ac: mov rsi, r9
    rsi = v8056;

    // 0x1812a26c6: mov rax, qword ptr [rbp - 0x48]
    rax = v6635;

    // 0x1812a26ca: add rax, rdi
    rax = t344;

    // 0x1812a26d1: add rdi, r14
    rdi = t345;

    // 0x1812a26d4: sub rsi, rdi
    rsi = t346;

    // 0x1812a26e1: mov r8, r11
    r8 = v8037;

    // 0x1812a26e4: xor r8, rdx
    r8 = v8158;

    // 0x1812a26eb: mov rcx, r8
    rcx = v8169;

    // 0x1812a26f2: mov rax, r8
    rax = v8169;

    // 0x1812a2706: add r9, rsi
    r9 = t347;

    // 0x1812a271a: mov r8, r11
    r8 = v8037;

    // 0x1812a271d: mov rsi, r11
    rsi = v8037;

    // 0x1812a2720: xor rsi, rdx
    rsi = v8219;

    // 0x1812a2727: mov rcx, rsi
    rcx = v8232;

    // 0x1812a272e: mov r11, rsi
    r11 = v8232;

    // 0x1812a2759: mov rdx, r8
    rdx = v8221;

    // 0x1812a275c: xor rdx, rax
    rdx = v8288;

    // 0x1812a2763: mov rcx, rdx
    rcx = v8299;

    // 0x1812a276a: mov rsi, rdx
    rsi = v8299;

    // 0x1812a2796: mov eax, r13d
    rax = t348;

    // 0x1812a2799: and al, r10b
    rax = t349;

    // 0x1812a279c: add rdi, r9
    rdi = v8142;

    // 0x1812a27a9: sub rbx, rdi
    rbx = t350;

    // 0x1812a27ac: movzx eax, al
    rax = t351;

    // 0x1812a27b3: imul rbx, rax
    rbx = t352;

    // 0x1812a27b7: mov rax, r15
    rax = v8281;

    // 0x1812a27bd: sete r13b
    r13 = t353;

    // 0x1812a27cb: mov rdx, r8
    rdx = v8221;

    // 0x1812a27d2: xor rdx, rax
    rdx = v8428;

    // 0x1812a27d9: mov rcx, rdx
    rcx = v8450;

    // 0x1812a27e0: mov rsi, rdx
    rsi = v8450;

    // 0x1812a27ea: and r13b, r10b
    r13 = t353;

    // 0x1812a2809: mov rsi, rax
    rsi = v8520;

    // 0x1812a2816: xor r8, rax
    r8 = v8524;

    // 0x1812a281d: mov rcx, r8
    rcx = v8533;

    // 0x1812a2824: mov r10, r8
    r10 = v8533;

    // 0x1812a2842: mov rcx, r10
    rcx = v8593;

    // 0x1812a2845: sub rcx, rdi
    rcx = t354;

    // 0x1812a2848: sub rcx, rbx
    rcx = t355;

    // 0x1812a2855: add rax, rcx
    rax = t356;

    // 0x1812a285c: lea r13, [rbx + rax]
    r13 = v8413;

    // 0x1812a286a: sub rdx, rdi
    rdx = t357;

    // 0x1812a286d: sub rdx, r13
    rdx = t358;

    // 0x1812a287a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6229;

    // 0x1812a287e: xor r11, rsi
    r11 = v8652;

    // 0x1812a2885: mov rcx, r11
    rcx = v8663;

    // 0x1812a288c: mov r8, r11
    r8 = v8663;

    // 0x1812a28a8: mov rcx, r8
    rcx = v8703;

    // 0x1812a28ab: sub rcx, rdi
    rcx = t359;

    // 0x1812a28ae: sub rcx, rbx
    rcx = t360;

    // 0x1812a28b1: sub rcx, rax
    rcx = v8731;

    // 0x1812a28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v6066;

    // 0x1812a28b8: and al, byte ptr [rbp - 0x68]
    rax = t361;

    // 0x1812a28bb: movzx r11d, al
    r11 = t362;

    // 0x1812a28bf: imul rdx, r11
    rdx = t363;

    // 0x1812a28c7: sub rcx, rdx
    rcx = t364;

    // 0x1812a28d4: add rax, rcx
    rax = t365;

    // 0x1812a28d7: add r14, qword ptr [rbp - 0x20]
    r14 = t366;

    // 0x1812a28db: add r14, r9
    r14 = v8793;

    // 0x1812a28de: add r14, r13
    r14 = t367;

    // 0x1812a28e1: add r14, rdx
    r14 = t368;

    // 0x1812a28ee: add rdx, r14
    rdx = t369;

    // 0x1812a28f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6558;

    // 0x1812a28f9: add rdx, rax
    rdx = v8827;

    // 0x1812a28fc: mov r8, rdx
    r8 = v8841;

    // 0x1812a2909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7042;

    // 0x1812a290d: mov rax, qword ptr [rbp - 0x30]
    rax = v6648;

    // 0x1812a2911: sub rax, rdi
    rax = v8871;

    // 0x1812a2914: mov r13, qword ptr [rbp - 0x50]
    r13 = v8085;

    // 0x1812a2918: mov r15, r13
    r15 = v8881;

    // 0x1812a291b: or r15, qword ptr [rbp - 0x28]
    r15 = v7904;

    // 0x1812a291f: mov rdx, r15
    rdx = v8885;

    // 0x1812a2922: or rdx, qword ptr [rbp - 0x70]
    rdx = t370;

    // 0x1812a292a: or r11, rcx
    r11 = v8758;

    // 0x1812a292d: mov rcx, rdx
    rcx = v8894;

    // 0x1812a2930: or rcx, r11
    rcx = t371;

    // 0x1812a2933: or rcx, qword ptr [rbp - 0x60]
    rcx = v8921;

    // 0x1812a293b: imul rax, rcx
    rax = t372;

    // 0x1812a293f: add rax, rdi
    rax = v8946;

    // 0x1812a2942: mov rdx, rax
    rdx = v8950;

    // 0x1812a2945: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7241;

    // 0x1812a294c: mov r9, qword ptr [rbp - 0x38]
    r9 = v6661;

    // 0x1812a2950: sub r9, rdi
    r9 = v8962;

    // 0x1812a2953: mov sil, byte ptr [rbp - 2]
    rsi = t373;

    // 0x1812a2957: mov eax, esi
    rax = t374;

    // 0x1812a2959: mov bl, byte ptr [rbp - 1]
    rbx = t375;

    // 0x1812a295c: or al, bl
    rax = t376;

    // 0x1812a2965: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5851;

    // 0x1812a2973: mov r8, rcx
    r8 = v8993;

    // 0x1812a2976: setne dl
    rdx = t377;

    // 0x1812a2979: or dl, bl
    rdx = t378;

    // 0x1812a297b: and dl, al
    rdx = t379;

    // 0x1812a297d: movzx eax, dl
    rax = t380;

    // 0x1812a2980: or rax, r11
    rax = t381;

    // 0x1812a298a: imul rax, r9
    rax = t382;

    // 0x1812a298e: add rax, rdi
    rax = v9057;

    // 0x1812a2995: mov rax, qword ptr [rbp - 0x48]
    rax = v6635;

    // 0x1812a2999: sub rax, qword ptr [rbp - 0x58]
    rax = v9080;

    // 0x1812a29ab: add rbx, rax
    rbx = t383;

    // 0x1812a29ae: add rbx, r10
    rbx = t384;

    // 0x1812a29bb: imul r9, r15
    r9 = t385;

    // 0x1812a29c9: imul r15, rax
    r15 = t386;

    // 0x1812a29cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v8564;

    // 0x1812a29d1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8894;

    // 0x1812a29d5: or rdx, r10
    rdx = v9133;

    // 0x1812a29ea: add r12, r15
    r12 = t387;

    // 0x1812a29ed: mov rax, qword ptr [rbp - 0x70]
    rax = v8400;

    // 0x1812a29f1: imul r12, rax
    r12 = t388;

    // 0x1812a29f5: sub r15, r12
    r15 = t389;

    // 0x1812a2a02: add r14, r15
    r14 = t390;

    // 0x1812a2a09: or r10, rax
    r10 = v9167;

    // 0x1812a2a0c: mov eax, esi
    rax = t391;

    // 0x1812a2a0e: or al, byte ptr [rbp - 3]
    rax = t392;

    // 0x1812a2a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6687;

    // 0x1812a2a18: sub rcx, rdi
    rcx = v9212;

    // 0x1812a2a1b: movzx esi, al
    rsi = t393;

    // 0x1812a2a1e: and esi, 1
    rsi = t394;

    // 0x1812a2a21: or rsi, r13
    rsi = v9227;

    // 0x1812a2a24: imul rsi, rcx
    rsi = t395;

    // 0x1812a2a28: mov rax, qword ptr [rbp - 0x78]
    rax = v7042;

    // 0x1812a2a2c: sub rax, rdi
    rax = v9245;

    // 0x1812a2a2f: sub rax, rsi
    rax = t396;

    // 0x1812a2a32: sub rcx, rsi
    rcx = t397;

    // 0x1812a2a35: add rsi, rdi
    rsi = v9241;

    // 0x1812a2a38: imul rax, r10
    rax = t398;

    // 0x1812a2a3c: add rsi, rax
    rsi = t399;

    // 0x1812a2a3f: sub rcx, rax
    rcx = t400;

    // 0x1812a2a42: imul rcx, r11
    rcx = t401;

    // 0x1812a2a46: add rcx, rsi
    rcx = t402;

    // 0x1812a2a4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v6620;

    // 0x1812a2a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v5888;

    // 0x1812a2a62: imul rdx, rax
    rdx = t403;

    // 0x1812a2a66: mov r11, rdx
    r11 = v9337;

    // 0x1812a2a73: imul r11, rcx
    r11 = t404;

    // 0x1812a2a77: add r11, qword ptr [rbp - 0x98]
    r11 = t405;

    // 0x1812a2a88: imul rdx, r13
    rdx = t406;

    // 0x1812a2a96: imul r13, rax
    r13 = t407;

    // 0x1812a2a9a: imul rax, rcx
    rax = t408;

    // 0x1812a2a9e: add r13, rdx
    r13 = t409;

    // 0x1812a2aa1: add rax, rdx
    rax = t410;

    // 0x1812a2aa4: imul r13, qword ptr [rbp - 0x18]
    r13 = t411;

    // 0x1812a2aa9: add r11, r13
    r11 = t412;

    // 0x1812a2aac: sub rax, r13
    rax = t413;

    // 0x1812a2aaf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6558;

    // 0x1812a2ab7: add rax, r11
    rax = v9393;

    // 0x1812a2ac1: mov rax, qword ptr [rbp - 0xe0]
    rax = v6700;

    // 0x1812a2ac8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6796;

    // 0x1812a2acf: sub rax, rcx
    rax = t414;

    // 0x1812a2ad2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8928;

    // 0x1812a2ad6: imul rax, rsi
    rax = t415;

    // 0x1812a2ada: add rax, rcx
    rax = t416;

    // 0x1812a2ae4: mov rax, qword ptr [rbp - 0xf8]
    rax = v6077;

    // 0x1812a2aeb: sub rax, rdi
    rax = v9471;

    // 0x1812a2aee: imul rax, rsi
    rax = t417;

    // 0x1812a2af2: add rax, rdi
    rax = v9481;

    // 0x1812a2afc: mov r11, r8
    r11 = v9017;

    // 0x1812a2aff: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6713;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    rcx = t418;

    // 0x1812a2b0d: mov r8, qword ptr [rbp - 0x58]
    r8 = v8221;

    // 0x1812a2b11: mov rsi, r8
    rsi = v9513;

    // 0x1812a2b14: sub rsi, rcx
    rsi = t419;

    // 0x1812a2b17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7904;

    // 0x1812a2b1b: imul rdi, rsi
    rdi = t420;

    // 0x1812a2b1f: mov rax, qword ptr [rbp - 0x40]
    rax = v6229;

    // 0x1812a2b23: sub rax, rcx
    rax = t419;

    // 0x1812a2b26: add rcx, rdi
    rcx = t421;

    // 0x1812a2b29: sub rax, rdi
    rax = t422;

    // 0x1812a2b2c: sub rsi, rdi
    rsi = t423;

    // 0x1812a2b2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8085;

    // 0x1812a2b37: sub rsi, rdi
    rsi = v9557;

    // 0x1812a2b3a: imul rsi, r10
    rsi = t424;

    // 0x1812a2b3e: add rcx, rdi
    rcx = v9541;

    // 0x1812a2b41: sub rax, rdi
    rax = v9549;

    // 0x1812a2b44: add rcx, rsi
    rcx = t425;

    // 0x1812a2b47: sub rax, rsi
    rax = t426;

    // 0x1812a2b4a: imul rax, qword ptr [rbp - 0xa0]
    rax = t427;

    // 0x1812a2b52: add rax, rcx
    rax = t428;

    // 0x1812a2b66: mov rsi, r13
    rsi = v9506;

    // 0x1812a2b69: imul rcx, r13
    rcx = t429;

    // 0x1812a2b6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v6928;

    // 0x1812a2b74: sub rsi, rax
    rsi = t430;

    // 0x1812a2b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9135;

    // 0x1812a2b7b: imul rdi, rsi
    rdi = t431;

    // 0x1812a2b7f: sub rcx, rax
    rcx = t432;

    // 0x1812a2b82: lea r10, [rdi + rax]
    r10 = t433;

    // 0x1812a2b86: sub rcx, rdi
    rcx = t434;

    // 0x1812a2b89: sub rsi, rdi
    rsi = t435;

    // 0x1812a2b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8758;

    // 0x1812a2b90: imul rcx, rdi
    rcx = t436;

    // 0x1812a2b94: add r10, rcx
    r10 = t437;

    // 0x1812a2b97: sub rsi, rcx
    rsi = t438;

    // 0x1812a2b9a: mov rax, rdx
    rax = v9409;

    // 0x1812a2ba1: add rsi, r10
    rsi = v9694;

    // 0x1812a2bab: add r8, rbx
    r8 = v9153;

    // 0x1812a2bae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9082;

    // 0x1812a2bb2: sub rdx, rbx
    rdx = v9743;

    // 0x1812a2bbf: add rcx, rdx
    rcx = t439;

    // 0x1812a2bc2: imul rcx, rdi
    rcx = t440;

    // 0x1812a2bc6: add rcx, r8
    rcx = v9763;

    // 0x1812a2bd3: sub rsi, rcx
    rsi = t441;

    // 0x1812a2bda: add rsi, rcx
    rsi = v9767;

    // 0x1812a2bee: xor rcx, qword ptr [rbp - 0x68]
    rcx = t442;

    // 0x1812a2bf2: mov r8, qword ptr [rbp - 0x48]
    r8 = v6635;

    // 0x1812a2bf6: sub r8, rcx
    r8 = t443;

    // 0x1812a2c03: add rsi, r8
    rsi = t444;

    // 0x1812a2c06: add rsi, qword ptr [rbp - 0xb8]
    rsi = t445;

    // 0x1812a2c17: add r8, rcx
    r8 = t446;

    // 0x1812a2c1e: add r8, rsi
    r8 = v9847;

    // 0x1812a2c32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v6674;

    // 0x1812a2c3c: add rcx, qword ptr [rbp - 0x20]
    rcx = t447;

    // 0x1812a2c47: sub r15, r14
    r15 = v9173;

    // 0x1812a2c54: add rcx, r15
    rcx = t448;

    // 0x1812a2c57: imul rcx, rdi
    rcx = t449;

    // 0x1812a2c5b: sub r15, rcx
    r15 = t450;

    // 0x1812a2c68: add rsi, r15
    rsi = t451;

    // 0x1812a2c6f: add r9, r8
    r9 = t452;

    // 0x1812a2c72: add r9, r12
    r9 = t453;

    // 0x1812a2c75: add r9, r14
    r9 = v9961;

    // 0x1812a2c78: add r9, rcx
    r9 = t454;

    // 0x1812a2c7b: add r9, rsi
    r9 = v9977;

    // 0x1812a2c88: add rax, r9
    rax = t455;

    // 0x1812a2c8b: add rax, qword ptr [rbp - 0xb0]
    rax = t456;

    // 0x1812a2c92: mov r12, r11
    r12 = v9504;

    // 0x1812a2c9c: pop rbp
    rbp = v5861;

    // 0x1803dd649: mov rsp, r12
    rsp = v10011;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8958;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9061;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9303;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5247;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9322;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9452;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9485;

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
    rax = v9619;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9716;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803dd659: call qword ptr [rax + 0x178]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint8_t*)0x7fff001fee7f = t464;
    *(uint8_t*)0x7fff001fee7e = t465;
    *(uint8_t*)0x7fff001fee7d = t466;
    *(uint8_t*)0x7fff001fee7c = t467;
    *(uint8_t*)0x7fff001fee7b = t468;
    *(uint8_t*)0x7fff001fee7a = t469;
    *(uint8_t*)0x7fff001fee79 = t470;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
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
    *(uint8_t*)0x7fff001feebf = t478;
    *(uint8_t*)0x7fff001feebe = t479;
    *(uint8_t*)0x7fff001feebd = t480;
    *(uint8_t*)0x7fff001feebc = t481;
    *(uint8_t*)0x7fff001feebb = t482;
    *(uint8_t*)0x7fff001feeba = t483;
    *(uint8_t*)0x7fff001feeb9 = t484;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t485;
    *(uint8_t*)0x7fff001feec6 = t486;
    *(uint8_t*)0x7fff001feec5 = t487;
    *(uint8_t*)0x7fff001feec4 = t488;
    *(uint8_t*)0x7fff001feec3 = t489;
    *(uint8_t*)0x7fff001feec2 = t490;
    *(uint8_t*)0x7fff001feec1 = t491;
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
    *(uint8_t*)0x7fff001feee7 = t492;
    *(uint8_t*)0x7fff001feee6 = t493;
    *(uint8_t*)0x7fff001feee5 = t494;
    *(uint8_t*)0x7fff001feee4 = t495;
    *(uint8_t*)0x7fff001feee3 = t496;
    *(uint8_t*)0x7fff001feee2 = t497;
    *(uint8_t*)0x7fff001feee1 = t498;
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
    *(uint8_t*)0x7fff001feeff = t499;
    *(uint8_t*)0x7fff001feefe = t500;
    *(uint8_t*)0x7fff001feefd = t501;
    *(uint8_t*)0x7fff001feefc = t502;
    *(uint8_t*)0x7fff001feefb = t503;
    *(uint8_t*)0x7fff001feefa = t504;
    *(uint8_t*)0x7fff001feef9 = t505;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t506;
    *(uint8_t*)0x7fff001fef0e = t507;
    *(uint8_t*)0x7fff001fef0d = t508;
    *(uint8_t*)0x7fff001fef0c = t509;
    *(uint8_t*)0x7fff001fef0b = t510;
    *(uint8_t*)0x7fff001fef0a = t511;
    *(uint8_t*)0x7fff001fef09 = t512;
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
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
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
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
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
    *(uint8_t*)0x7fff001fef7f = t527;
    *(uint8_t*)0x7fff001fef7e = t528;
    *(uint8_t*)0x7fff001fef7d = t529;
    *(uint8_t*)0x7fff001fef7c = t530;
    *(uint8_t*)0x7fff001fef7b = t531;
    *(uint8_t*)0x7fff001fef7a = t532;
    *(uint8_t*)0x7fff001fef79 = t533;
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
    *(uint8_t*)0x7fff001fefbf = t534;
    *(uint8_t*)0x7fff001fefbe = t535;
    *(uint8_t*)0x7fff001fefbd = t536;
    *(uint8_t*)0x7fff001fefbc = t537;
    *(uint8_t*)0x7fff001fefbb = t538;
    *(uint8_t*)0x7fff001fefba = t539;
    *(uint8_t*)0x7fff001fefb9 = t540;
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

    // 0x18040740c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811ff107: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811ff115: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1811ff12a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18070a9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t534;
    *(uint8_t*)0x7fff001fee36 = t535;
    *(uint8_t*)0x7fff001fee35 = t536;
    *(uint8_t*)0x7fff001fee34 = t537;
    *(uint8_t*)0x7fff001fee33 = t538;
    *(uint8_t*)0x7fff001fee32 = t539;
    *(uint8_t*)0x7fff001fee31 = t540;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18070aa09: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x18070aa1d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x18070aa28: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x18070aa33: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x18070aa41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7d6ff31d719ff56b;

    // 0x18070aa55: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7d6ff31d719ff56c;

    // 0x18070aa7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3092e7b39e43c69e;

    // 0x18070aaf7: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v2960;

    // 0x18070ab23: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t555;
    *(uint8_t*)0x7fff001fed2e = t556;
    *(uint8_t*)0x7fff001fed2d = t557;
    *(uint8_t*)0x7fff001fed2c = t558;
    *(uint8_t*)0x7fff001fed2b = t559;
    *(uint8_t*)0x7fff001fed2a = t560;
    *(uint8_t*)0x7fff001fed29 = t561;
    *(uint64_t*)0x7fff001fed28 = v3124;

    // 0x18070ab34: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t562;
    *(uint8_t*)0x7fff001fee06 = t563;
    *(uint8_t*)0x7fff001fee05 = t564;
    *(uint8_t*)0x7fff001fee04 = t565;
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint64_t*)0x7fff001fee00 = v3047;

    // 0x18070ab45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t569;
    *(uint8_t*)0x7fff001fed36 = t570;
    *(uint8_t*)0x7fff001fed35 = t571;
    *(uint8_t*)0x7fff001fed34 = t572;
    *(uint8_t*)0x7fff001fed33 = t573;
    *(uint8_t*)0x7fff001fed32 = t574;
    *(uint8_t*)0x7fff001fed31 = t575;
    *(uint64_t*)0x7fff001fed30 = v3173;

    // 0x18070ab4c: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2911;

    // 0x18070aba1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t576;
    *(uint8_t*)0x7fff001fed4e = t577;
    *(uint8_t*)0x7fff001fed4d = t578;
    *(uint8_t*)0x7fff001fed4c = t579;
    *(uint8_t*)0x7fff001fed4b = t580;
    *(uint8_t*)0x7fff001fed4a = t581;
    *(uint8_t*)0x7fff001fed49 = t582;
    *(uint64_t*)0x7fff001fed48 = v3294;

    // 0x18070abd8: movzx ecx, sil
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x18070abdc: and r11d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x18070abe2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t586;
    *(uint8_t*)0x7fff001fedee = t587;
    *(uint8_t*)0x7fff001feded = t588;
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint8_t*)0x7fff001fedeb = t590;
    *(uint8_t*)0x7fff001fedea = t591;
    *(uint8_t*)0x7fff001fede9 = t592;
    *(uint64_t*)0x7fff001fede8 = v3363;

    // 0x18070ac39: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t593;
    *(uint8_t*)0x7fff001fee0e = t594;
    *(uint8_t*)0x7fff001fee0d = t595;
    *(uint8_t*)0x7fff001fee0c = t596;
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint64_t*)0x7fff001fee08 = v3316;

    // 0x18070ac5f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t600;
    *(uint8_t*)0x7fff001fed8e = t601;
    *(uint8_t*)0x7fff001fed8d = t602;
    *(uint8_t*)0x7fff001fed8c = t603;
    *(uint8_t*)0x7fff001fed8b = t604;
    *(uint8_t*)0x7fff001fed8a = t605;
    *(uint8_t*)0x7fff001fed89 = t606;
    *(uint64_t*)0x7fff001fed88 = v3452;

    // 0x18070acb5: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x18070acbc: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2954;

    // 0x18070acd1: and eax, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x18070acd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t608;
    *(uint8_t*)0x7fff001fedde = t609;
    *(uint8_t*)0x7fff001feddd = t610;
    *(uint8_t*)0x7fff001feddc = t611;
    *(uint8_t*)0x7fff001feddb = t612;
    *(uint8_t*)0x7fff001fedda = t613;
    *(uint8_t*)0x7fff001fedd9 = t614;
    *(uint64_t*)0x7fff001fedd8 = v3669;

    // 0x18070ace5: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3698;

    // 0x18070acef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t615;
    *(uint8_t*)0x7fff001fed46 = t616;
    *(uint8_t*)0x7fff001fed45 = t617;
    *(uint8_t*)0x7fff001fed44 = t618;
    *(uint8_t*)0x7fff001fed43 = t619;
    *(uint8_t*)0x7fff001fed42 = t620;
    *(uint8_t*)0x7fff001fed41 = t621;
    *(uint64_t*)0x7fff001fed40 = v3713;

    // 0x18070acff: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3740;

    // 0x18070ad0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t622;
    *(uint8_t*)0x7fff001fed3e = t623;
    *(uint8_t*)0x7fff001fed3d = t624;
    *(uint8_t*)0x7fff001fed3c = t625;
    *(uint8_t*)0x7fff001fed3b = t626;
    *(uint8_t*)0x7fff001fed3a = t627;
    *(uint8_t*)0x7fff001fed39 = t628;
    *(uint64_t*)0x7fff001fed38 = v3769;

    // 0x18070ad19: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3787;

    // 0x18070ad47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t629;
    *(uint8_t*)0x7fff001fed5e = t630;
    *(uint8_t*)0x7fff001fed5d = t631;
    *(uint8_t*)0x7fff001fed5c = t632;
    *(uint8_t*)0x7fff001fed5b = t633;
    *(uint8_t*)0x7fff001fed5a = t634;
    *(uint8_t*)0x7fff001fed59 = t635;
    *(uint64_t*)0x7fff001fed58 = v3823;

    // 0x18070ad52: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3838;

    // 0x18070ad5b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t636;
    *(uint8_t*)0x7fff001fed86 = t637;
    *(uint8_t*)0x7fff001fed85 = t638;
    *(uint8_t*)0x7fff001fed84 = t639;
    *(uint8_t*)0x7fff001fed83 = t640;
    *(uint8_t*)0x7fff001fed82 = t641;
    *(uint8_t*)0x7fff001fed81 = t642;
    *(uint64_t*)0x7fff001fed80 = v3851;

    // 0x18070ad67: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3864;

    // 0x18070ad70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t643;
    *(uint8_t*)0x7fff001fed76 = t644;
    *(uint8_t*)0x7fff001fed75 = t645;
    *(uint8_t*)0x7fff001fed74 = t646;
    *(uint8_t*)0x7fff001fed73 = t647;
    *(uint8_t*)0x7fff001fed72 = t648;
    *(uint8_t*)0x7fff001fed71 = t649;
    *(uint64_t*)0x7fff001fed70 = v3877;

    // 0x18070ad7a: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x18070ad89: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t650;
    *(uint8_t*)0x7fff001fed96 = t651;
    *(uint8_t*)0x7fff001fed95 = t652;
    *(uint8_t*)0x7fff001fed94 = t653;
    *(uint8_t*)0x7fff001fed93 = t654;
    *(uint8_t*)0x7fff001fed92 = t655;
    *(uint8_t*)0x7fff001fed91 = t656;
    *(uint64_t*)0x7fff001fed90 = v3903;

    // 0x18070ad9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t657;
    *(uint8_t*)0x7fff001fed56 = t658;
    *(uint8_t*)0x7fff001fed55 = t659;
    *(uint8_t*)0x7fff001fed54 = t660;
    *(uint8_t*)0x7fff001fed53 = t661;
    *(uint8_t*)0x7fff001fed52 = t662;
    *(uint8_t*)0x7fff001fed51 = t663;
    *(uint64_t*)0x7fff001fed50 = v3918;

    // 0x18070adad: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3931;

    // 0x18070ae35: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t664;
    *(uint8_t*)0x7fff001fedb6 = t665;
    *(uint8_t*)0x7fff001fedb5 = t666;
    *(uint8_t*)0x7fff001fedb4 = t667;
    *(uint8_t*)0x7fff001fedb3 = t668;
    *(uint8_t*)0x7fff001fedb2 = t669;
    *(uint8_t*)0x7fff001fedb1 = t670;
    *(uint64_t*)0x7fff001fedb0 = v3916;

    // 0x18070ae54: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070af33: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4379;

    // 0x18070afa2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4537;

    // 0x18070b065: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t671;
    *(uint8_t*)0x7fff001fee0e = t672;
    *(uint8_t*)0x7fff001fee0d = t673;
    *(uint8_t*)0x7fff001fee0c = t674;
    *(uint8_t*)0x7fff001fee0b = t675;
    *(uint8_t*)0x7fff001fee0a = t676;
    *(uint8_t*)0x7fff001fee09 = t677;
    *(uint64_t*)0x7fff001fee08 = v4757;

    // 0x18070b0e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t678;
    *(uint8_t*)0x7fff001fee16 = t679;
    *(uint8_t*)0x7fff001fee15 = t680;
    *(uint8_t*)0x7fff001fee14 = t681;
    *(uint8_t*)0x7fff001fee13 = t682;
    *(uint8_t*)0x7fff001fee12 = t683;
    *(uint8_t*)0x7fff001fee11 = t684;
    *(uint64_t*)0x7fff001fee10 = v4929;

    // 0x18070b13a: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t685;
    *(uint8_t*)0x7fff001fee06 = t686;
    *(uint8_t*)0x7fff001fee05 = t687;
    *(uint8_t*)0x7fff001fee04 = t688;
    *(uint8_t*)0x7fff001fee03 = t689;
    *(uint8_t*)0x7fff001fee02 = t690;
    *(uint8_t*)0x7fff001fee01 = t691;
    *(uint64_t*)0x7fff001fee00 = v5020;

    // 0x18070b219: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v5300;

    // 0x18070b21c: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t699;
    *(uint8_t*)0x7fff001fee7e = t700;
    *(uint8_t*)0x7fff001fee7d = t701;
    *(uint8_t*)0x7fff001fee7c = t702;
    *(uint8_t*)0x7fff001fee7b = t703;
    *(uint8_t*)0x7fff001fee7a = t704;
    *(uint8_t*)0x7fff001fee79 = t705;
    *(uint64_t*)0x7fff001fee78 = v5073;

    // 0x18070b220: mov qword ptr [rcx + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t706;
    *(uint8_t*)0x7fff001feebe = t707;
    *(uint8_t*)0x7fff001feebd = t708;
    *(uint8_t*)0x7fff001feebc = t709;
    *(uint8_t*)0x7fff001feebb = t710;
    *(uint8_t*)0x7fff001feeba = t711;
    *(uint8_t*)0x7fff001feeb9 = t712;
    *(uint64_t*)0x7fff001feeb8 = v5095;

    // 0x18070b224: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t713;
    *(uint8_t*)0x7fff001feec6 = t714;
    *(uint8_t*)0x7fff001feec5 = t715;
    *(uint8_t*)0x7fff001feec4 = t716;
    *(uint8_t*)0x7fff001feec3 = t717;
    *(uint8_t*)0x7fff001feec2 = t718;
    *(uint8_t*)0x7fff001feec1 = t719;
    *(uint64_t*)0x7fff001feec0 = v5247;

    // 0x18070b286: movzx esi, sil
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x18070b294: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t722;
    *(uint8_t*)0x7fff001feefe = t723;
    *(uint8_t*)0x7fff001feefd = t724;
    *(uint8_t*)0x7fff001feefc = t725;
    *(uint8_t*)0x7fff001feefb = t726;
    *(uint8_t*)0x7fff001feefa = t727;
    *(uint8_t*)0x7fff001feef9 = t728;
    *(uint64_t*)0x7fff001feef8 = v5451;

    // 0x18070b2a2: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t729;
    *(uint8_t*)0x7fff001fef06 = t730;
    *(uint8_t*)0x7fff001fef05 = t731;
    *(uint8_t*)0x7fff001fef04 = t732;
    *(uint8_t*)0x7fff001fef03 = t733;
    *(uint8_t*)0x7fff001fef02 = t734;
    *(uint8_t*)0x7fff001fef01 = t735;
    *(uint64_t*)0x7fff001fef00 = v5470;

    // 0x18070b2bf: mov qword ptr [rcx + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5499;

    // 0x18070b33c: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t736;
    *(uint8_t*)0x7fff001fefbe = t737;
    *(uint8_t*)0x7fff001fefbd = t738;
    *(uint8_t*)0x7fff001fefbc = t739;
    *(uint8_t*)0x7fff001fefbb = t740;
    *(uint8_t*)0x7fff001fefba = t741;
    *(uint8_t*)0x7fff001fefb9 = t742;
    *(uint64_t*)0x7fff001fefb8 = v5643;

    // 0x18070b3a4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v5746;

    // 0x1812a1f1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t750;
    *(uint8_t*)0x7fff001fee36 = t751;
    *(uint8_t*)0x7fff001fee35 = t752;
    *(uint8_t*)0x7fff001fee34 = t753;
    *(uint8_t*)0x7fff001fee33 = t754;
    *(uint8_t*)0x7fff001fee32 = t755;
    *(uint8_t*)0x7fff001fee31 = t756;
    *(uint64_t*)0x7fff001fee30 = v5861;

    // 0x1812a1f4b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t757;
    *(uint8_t*)0x7fff001fed9e = t758;
    *(uint8_t*)0x7fff001fed9d = t759;
    *(uint8_t*)0x7fff001fed9c = t760;
    *(uint8_t*)0x7fff001fed9b = t761;
    *(uint8_t*)0x7fff001fed9a = t762;
    *(uint8_t*)0x7fff001fed99 = t763;
    *(uint64_t*)0x7fff001fed98 = v5901;

    // 0x1812a1f55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t764;
    *(uint8_t*)0x7fff001fed36 = t765;
    *(uint8_t*)0x7fff001fed35 = t766;
    *(uint8_t*)0x7fff001fed34 = t767;
    *(uint8_t*)0x7fff001fed33 = t768;
    *(uint8_t*)0x7fff001fed32 = t769;
    *(uint8_t*)0x7fff001fed31 = t770;
    *(uint64_t*)0x7fff001fed30 = v5888;

    // 0x1812a1f73: cmp r13, rax
    *(bytes<0>*)<sym> = t771;

    // 0x1812a1f76: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t772;
    *(uint8_t*)0x7fff001fee2d = t772;

    // 0x1812a1f86: cmp r13, rax
    *(bytes<0>*)<sym> = t773;

    // 0x1812a1f8c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5971;

    // 0x1812a1fac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v5994;

    // 0x1812a1fce: cmp r13, rdi
    *(bytes<0>*)<sym> = t781;

    // 0x1812a1fe2: cmp r13, rdi
    *(bytes<0>*)<sym> = t782;

    // 0x1812a2001: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t783;
    *(uint8_t*)0x7fff001fed3e = t784;
    *(uint8_t*)0x7fff001fed3d = t785;
    *(uint8_t*)0x7fff001fed3c = t786;
    *(uint8_t*)0x7fff001fed3b = t787;
    *(uint8_t*)0x7fff001fed3a = t788;
    *(uint8_t*)0x7fff001fed39 = t789;
    *(uint64_t*)0x7fff001fed38 = v6077;

    // 0x1812a2027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6066;

    // 0x1812a20a7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v5851;

    // 0x1812a20f4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6229;

    // 0x1812a211d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6340;

    // 0x1812a212e: mov r11d, r13d
    *(bytes<0>*)<sym> = t790;

    // 0x1812a2135: mov eax, r11d
    *(bytes<0>*)<sym> = t791;

    // 0x1812a2138: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t792;
    *(uint8_t*)0x7fff001fee2e = t792;

    // 0x1812a217f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa01cf53ea87dc81;

    // 0x1812a2192: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6558;

    // 0x1812a2199: movzx ecx, r9b
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x1812a219d: and ecx, 1
    *(bytes<0>*)<sym> = t795;

    // 0x1812a21cd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t796;
    *(uint8_t*)0x7fff001fed5e = t797;
    *(uint8_t*)0x7fff001fed5d = t798;
    *(uint8_t*)0x7fff001fed5c = t799;
    *(uint8_t*)0x7fff001fed5b = t800;
    *(uint8_t*)0x7fff001fed5a = t801;
    *(uint8_t*)0x7fff001fed59 = t802;
    *(uint64_t*)0x7fff001fed58 = v6620;

    // 0x1812a21d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t803;
    *(uint8_t*)0x7fff001fedee = t804;
    *(uint8_t*)0x7fff001feded = t805;
    *(uint8_t*)0x7fff001fedec = t806;
    *(uint8_t*)0x7fff001fedeb = t807;
    *(uint8_t*)0x7fff001fedea = t808;
    *(uint8_t*)0x7fff001fede9 = t809;
    *(uint64_t*)0x7fff001fede8 = v6635;

    // 0x1812a21df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t810;
    *(uint8_t*)0x7fff001fee06 = t811;
    *(uint8_t*)0x7fff001fee05 = t812;
    *(uint8_t*)0x7fff001fee04 = t813;
    *(uint8_t*)0x7fff001fee03 = t814;
    *(uint8_t*)0x7fff001fee02 = t815;
    *(uint8_t*)0x7fff001fee01 = t816;
    *(uint64_t*)0x7fff001fee00 = v6648;

    // 0x1812a21e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t817;
    *(uint8_t*)0x7fff001fedfe = t818;
    *(uint8_t*)0x7fff001fedfd = t819;
    *(uint8_t*)0x7fff001fedfc = t820;
    *(uint8_t*)0x7fff001fedfb = t821;
    *(uint8_t*)0x7fff001fedfa = t822;
    *(uint8_t*)0x7fff001fedf9 = t823;
    *(uint64_t*)0x7fff001fedf8 = v6661;

    // 0x1812a21ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v6674;

    // 0x1812a21fa: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t824;
    *(uint8_t*)0x7fff001fed6e = t825;
    *(uint8_t*)0x7fff001fed6d = t826;
    *(uint8_t*)0x7fff001fed6c = t827;
    *(uint8_t*)0x7fff001fed6b = t828;
    *(uint8_t*)0x7fff001fed6a = t829;
    *(uint8_t*)0x7fff001fed69 = t830;
    *(uint64_t*)0x7fff001fed68 = v6687;

    // 0x1812a2208: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t831;
    *(uint8_t*)0x7fff001fed56 = t832;
    *(uint8_t*)0x7fff001fed55 = t833;
    *(uint8_t*)0x7fff001fed54 = t834;
    *(uint8_t*)0x7fff001fed53 = t835;
    *(uint8_t*)0x7fff001fed52 = t836;
    *(uint8_t*)0x7fff001fed51 = t837;
    *(uint64_t*)0x7fff001fed50 = v6700;

    // 0x1812a2216: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t838;
    *(uint8_t*)0x7fff001fed4e = t839;
    *(uint8_t*)0x7fff001fed4d = t840;
    *(uint8_t*)0x7fff001fed4c = t841;
    *(uint8_t*)0x7fff001fed4b = t842;
    *(uint8_t*)0x7fff001fed4a = t843;
    *(uint8_t*)0x7fff001fed49 = t844;
    *(uint64_t*)0x7fff001fed48 = v6713;

    // 0x1812a2227: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fed2f = t845;
    *(uint8_t*)0x7fff001fed2e = t846;
    *(uint8_t*)0x7fff001fed2d = t847;
    *(uint8_t*)0x7fff001fed2c = t848;
    *(uint8_t*)0x7fff001fed2b = t849;
    *(uint8_t*)0x7fff001fed2a = t850;
    *(uint8_t*)0x7fff001fed29 = t851;
    *(uint64_t*)0x7fff001fed28 = v6221;

    // 0x1812a2272: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t852;
    *(uint8_t*)0x7fff001fedae = t853;
    *(uint8_t*)0x7fff001fedad = t854;
    *(uint8_t*)0x7fff001fedac = t855;
    *(uint8_t*)0x7fff001fedab = t856;
    *(uint8_t*)0x7fff001fedaa = t857;
    *(uint8_t*)0x7fff001feda9 = t858;
    *(uint64_t*)0x7fff001feda8 = v6796;

    // 0x1812a22d4: cmp r13, r10
    *(bytes<0>*)<sym> = t859;

    // 0x1812a22d7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t860;
    *(uint8_t*)0x7fff001fee2f = t860;

    // 0x1812a22e8: cmp r13, rbx
    *(bytes<0>*)<sym> = t861;

    // 0x1812a22fd: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t862;
    *(uint8_t*)0x7fff001fed66 = t863;
    *(uint8_t*)0x7fff001fed65 = t864;
    *(uint8_t*)0x7fff001fed64 = t865;
    *(uint8_t*)0x7fff001fed63 = t866;
    *(uint8_t*)0x7fff001fed62 = t867;
    *(uint8_t*)0x7fff001fed61 = t868;
    *(uint64_t*)0x7fff001fed60 = v6928;

    // 0x1812a234f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7042;

    // 0x1812a23f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7241;

    // 0x1812a2554: cmp r9, rax
    *(bytes<0>*)<sym> = t869;

    // 0x1812a255b: and edi, ebx
    *(bytes<0>*)<sym> = t870;

    // 0x1812a260c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t871;
    *(uint8_t*)0x7fff001fedce = t872;
    *(uint8_t*)0x7fff001fedcd = t873;
    *(uint8_t*)0x7fff001fedcc = t874;
    *(uint8_t*)0x7fff001fedcb = t875;
    *(uint8_t*)0x7fff001fedca = t876;
    *(uint8_t*)0x7fff001fedc9 = t877;
    *(uint64_t*)0x7fff001fedc8 = v5890;

    // 0x1812a2610: mov r8d, r13d
    *(bytes<0>*)<sym> = t790;

    // 0x1812a2613: and r8d, r15d
    *(bytes<0>*)<sym> = t878;

    // 0x1812a2616: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t879;
    *(uint8_t*)0x7fff001fee0e = t880;
    *(uint8_t*)0x7fff001fee0d = t881;
    *(uint8_t*)0x7fff001fee0c = t882;
    *(uint8_t*)0x7fff001fee0b = t883;
    *(uint8_t*)0x7fff001fee0a = t884;
    *(uint8_t*)0x7fff001fee09 = t885;
    *(uint64_t*)0x7fff001fee08 = v7904;

    // 0x1812a2676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x11a2be0df20e086b;

    // 0x1812a26b8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8085;

    // 0x1812a26cd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t886;
    *(uint8_t*)0x7fff001fee16 = t887;
    *(uint8_t*)0x7fff001fee15 = t888;
    *(uint8_t*)0x7fff001fee14 = t889;
    *(uint8_t*)0x7fff001fee13 = t890;
    *(uint8_t*)0x7fff001fee12 = t891;
    *(uint8_t*)0x7fff001fee11 = t892;
    *(uint64_t*)0x7fff001fee10 = v8123;

    // 0x1812a278b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xe2;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint8_t*)0x7fff001fed8b = 0x8;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v8348;

    // 0x1812a2796: mov eax, r13d
    *(bytes<0>*)<sym> = t790;

    // 0x1812a27ac: movzx eax, al
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x1812a27af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t895;
    *(uint8_t*)0x7fff001fedc6 = t896;
    *(uint8_t*)0x7fff001fedc5 = t897;
    *(uint8_t*)0x7fff001fedc4 = t898;
    *(uint8_t*)0x7fff001fedc3 = t899;
    *(uint8_t*)0x7fff001fedc2 = t900;
    *(uint8_t*)0x7fff001fedc1 = t901;
    *(uint64_t*)0x7fff001fedc0 = v8400;

    // 0x1812a27ce: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8221;

    // 0x1812a2834: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8564;

    // 0x1812a28a1: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v8703;

    // 0x1812a28bb: movzx r11d, al
    *(bytes<0>*)<sym> = t902;
    *(bytes<0>*)<sym> = t903;

    // 0x1812a28c3: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t904;
    *(uint8_t*)0x7fff001fee1e = t905;
    *(uint8_t*)0x7fff001fee1d = t906;
    *(uint8_t*)0x7fff001fee1c = t907;
    *(uint8_t*)0x7fff001fee1b = t908;
    *(uint8_t*)0x7fff001fee1a = t909;
    *(uint8_t*)0x7fff001fee19 = t910;
    *(uint64_t*)0x7fff001fee18 = v8758;

    // 0x1812a28ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t911;
    *(uint8_t*)0x7fff001fed86 = t912;
    *(uint8_t*)0x7fff001fed85 = t913;
    *(uint8_t*)0x7fff001fed84 = t914;
    *(uint8_t*)0x7fff001fed83 = t915;
    *(uint8_t*)0x7fff001fed82 = t916;
    *(uint8_t*)0x7fff001fed81 = t917;
    *(uint64_t*)0x7fff001fed80 = v8841;

    // 0x1812a2926: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t918;
    *(uint8_t*)0x7fff001fee26 = t919;
    *(uint8_t*)0x7fff001fee25 = t920;
    *(uint8_t*)0x7fff001fee24 = t921;
    *(uint8_t*)0x7fff001fee23 = t922;
    *(uint8_t*)0x7fff001fee22 = t923;
    *(uint8_t*)0x7fff001fee21 = t924;
    *(uint64_t*)0x7fff001fee20 = v8894;

    // 0x1812a2937: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t925;
    *(uint8_t*)0x7fff001fee06 = t926;
    *(uint8_t*)0x7fff001fee05 = t927;
    *(uint8_t*)0x7fff001fee04 = t928;
    *(uint8_t*)0x7fff001fee03 = t929;
    *(uint8_t*)0x7fff001fee02 = t930;
    *(uint8_t*)0x7fff001fee01 = t931;
    *(uint64_t*)0x7fff001fee00 = v8928;

    // 0x1812a2957: mov eax, esi
    *(bytes<0>*)<sym> = t932;

    // 0x1812a296c: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t933;
    *(uint8_t*)0x7fff001fee46 = t934;
    *(uint8_t*)0x7fff001fee45 = t935;
    *(uint8_t*)0x7fff001fee44 = t936;
    *(uint8_t*)0x7fff001fee43 = t937;
    *(uint8_t*)0x7fff001fee42 = t938;
    *(uint8_t*)0x7fff001fee41 = t939;
    *(uint64_t*)0x7fff001fee40 = v8849;

    // 0x1812a296f: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t940;
    *(uint8_t*)0x7fff001fee4e = t941;
    *(uint8_t*)0x7fff001fee4d = t942;
    *(uint8_t*)0x7fff001fee4c = t943;
    *(uint8_t*)0x7fff001fee4b = t944;
    *(uint8_t*)0x7fff001fee4a = t945;
    *(uint8_t*)0x7fff001fee49 = t946;
    *(uint64_t*)0x7fff001fee48 = v8958;

    // 0x1812a297d: movzx eax, dl
    *(bytes<0>*)<sym> = t947;
    *(bytes<0>*)<sym> = t948;

    // 0x1812a2983: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t949;
    *(uint8_t*)0x7fff001fed96 = t950;
    *(uint8_t*)0x7fff001fed95 = t951;
    *(uint8_t*)0x7fff001fed94 = t952;
    *(uint8_t*)0x7fff001fed93 = t908;
    *(uint8_t*)0x7fff001fed92 = t909;
    *(uint8_t*)0x7fff001fed91 = t910;
    *(uint64_t*)0x7fff001fed90 = v8912;

    // 0x1812a2991: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t953;
    *(uint8_t*)0x7fff001fee7e = t954;
    *(uint8_t*)0x7fff001fee7d = t955;
    *(uint8_t*)0x7fff001fee7c = t956;
    *(uint8_t*)0x7fff001fee7b = t957;
    *(uint8_t*)0x7fff001fee7a = t958;
    *(uint8_t*)0x7fff001fee79 = t959;
    *(uint64_t*)0x7fff001fee78 = v9061;

    // 0x1812a299d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t960;
    *(uint8_t*)0x7fff001fedfe = t961;
    *(uint8_t*)0x7fff001fedfd = t962;
    *(uint8_t*)0x7fff001fedfc = t963;
    *(uint8_t*)0x7fff001fedfb = t964;
    *(uint8_t*)0x7fff001fedfa = t965;
    *(uint8_t*)0x7fff001fedf9 = t966;
    *(uint64_t*)0x7fff001fedf8 = v9082;

    // 0x1812a29d8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t967;
    *(uint8_t*)0x7fff001fee26 = t968;
    *(uint8_t*)0x7fff001fee25 = t969;
    *(uint8_t*)0x7fff001fee24 = t970;
    *(uint8_t*)0x7fff001fee23 = t971;
    *(uint8_t*)0x7fff001fee22 = t972;
    *(uint8_t*)0x7fff001fee21 = t973;
    *(uint64_t*)0x7fff001fee20 = v9135;

    // 0x1812a2a0c: mov eax, esi
    *(bytes<0>*)<sym> = t932;

    // 0x1812a2a1b: movzx esi, al
    *(bytes<0>*)<sym> = t974;
    *(bytes<0>*)<sym> = t975;

    // 0x1812a2a1e: and esi, 1
    *(bytes<0>*)<sym> = t976;

    // 0x1812a2a49: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t977;
    *(uint8_t*)0x7fff001feebe = t978;
    *(uint8_t*)0x7fff001feebd = t979;
    *(uint8_t*)0x7fff001feebc = t980;
    *(uint8_t*)0x7fff001feebb = t981;
    *(uint8_t*)0x7fff001feeba = t982;
    *(uint8_t*)0x7fff001feeb9 = t983;
    *(uint64_t*)0x7fff001feeb8 = v9303;

    // 0x1812a2a54: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t984;
    *(uint8_t*)0x7fff001feefe = t985;
    *(uint8_t*)0x7fff001feefd = t986;
    *(uint8_t*)0x7fff001feefc = t987;
    *(uint8_t*)0x7fff001feefb = t988;
    *(uint8_t*)0x7fff001feefa = t989;
    *(uint8_t*)0x7fff001feef9 = t990;
    *(uint64_t*)0x7fff001feef8 = v9322;

    // 0x1812a2aba: mov qword ptr [r8 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t991;
    *(uint8_t*)0x7fff001fef06 = t992;
    *(uint8_t*)0x7fff001fef05 = t993;
    *(uint8_t*)0x7fff001fef04 = t994;
    *(uint8_t*)0x7fff001fef03 = t995;
    *(uint8_t*)0x7fff001fef02 = t996;
    *(uint8_t*)0x7fff001fef01 = t997;
    *(uint64_t*)0x7fff001fef00 = v9415;

    // 0x1812a2add: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t998;
    *(uint8_t*)0x7fff001fef36 = t999;
    *(uint8_t*)0x7fff001fef35 = t1000;
    *(uint8_t*)0x7fff001fef34 = t1001;
    *(uint8_t*)0x7fff001fef33 = t1002;
    *(uint8_t*)0x7fff001fef32 = t1003;
    *(uint8_t*)0x7fff001fef31 = t1004;
    *(uint64_t*)0x7fff001fef30 = v9452;

    // 0x1812a2af5: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1005;
    *(uint8_t*)0x7fff001fef66 = t1006;
    *(uint8_t*)0x7fff001fef65 = t1007;
    *(uint8_t*)0x7fff001fef64 = t1008;
    *(uint8_t*)0x7fff001fef63 = t1009;
    *(uint8_t*)0x7fff001fef62 = t1010;
    *(uint8_t*)0x7fff001fef61 = t1011;
    *(uint64_t*)0x7fff001fef60 = v9485;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    *(bytes<0>*)<sym> = t1012;

    // 0x1812a2b55: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1013;
    *(uint8_t*)0x7fff001fefb6 = t1014;
    *(uint8_t*)0x7fff001fefb5 = t1015;
    *(uint8_t*)0x7fff001fefb4 = t1016;
    *(uint8_t*)0x7fff001fefb3 = t1017;
    *(uint8_t*)0x7fff001fefb2 = t1018;
    *(uint8_t*)0x7fff001fefb1 = t1019;
    *(uint64_t*)0x7fff001fefb0 = v9619;

    // 0x1812a2ba4: mov qword ptr [r11 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t1020;
    *(uint8_t*)0x7fff001fefbe = t1021;
    *(uint8_t*)0x7fff001fefbd = t1022;
    *(uint8_t*)0x7fff001fefbc = t1023;
    *(uint8_t*)0x7fff001fefbb = t1024;
    *(uint8_t*)0x7fff001fefba = t1025;
    *(uint8_t*)0x7fff001fefb9 = t1026;
    *(uint64_t*)0x7fff001fefb8 = v9716;

    // 0x1812a2bdd: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1027;
    *(uint8_t*)0x7fff001fefde = t1028;
    *(uint8_t*)0x7fff001fefdd = t1029;
    *(uint8_t*)0x7fff001fefdc = t1030;
    *(uint8_t*)0x7fff001fefdb = t1031;
    *(uint8_t*)0x7fff001fefda = t1032;
    *(uint8_t*)0x7fff001fefd9 = t1033;
    *(uint64_t*)0x7fff001fefd8 = v9789;

    // 0x1812a2c21: mov qword ptr [r11 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t1034;
    *(uint8_t*)0x7fff001fefe6 = t1035;
    *(uint8_t*)0x7fff001fefe5 = t1036;
    *(uint8_t*)0x7fff001fefe4 = t1037;
    *(uint8_t*)0x7fff001fefe3 = t1038;
    *(uint8_t*)0x7fff001fefe2 = t1039;
    *(uint8_t*)0x7fff001fefe1 = t1040;
    *(uint64_t*)0x7fff001fefe0 = v9859;

    // 0x1812a2c40: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t1041;
    *(uint8_t*)0x7fff001fefee = t1042;
    *(uint8_t*)0x7fff001fefed = t1043;
    *(uint8_t*)0x7fff001fefec = t1044;
    *(uint8_t*)0x7fff001fefeb = t1045;
    *(uint8_t*)0x7fff001fefea = t1046;
    *(uint8_t*)0x7fff001fefe9 = t1047;
    *(uint64_t*)0x7fff001fefe8 = v9890;

    // 0x1803dd64c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd651;

    // 0x1803dd659: call qword ptr [rax + 0x178]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd65f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;
```
