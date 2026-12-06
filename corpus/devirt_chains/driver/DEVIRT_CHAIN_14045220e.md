# Devirtualized pseudocode — chain driver_14045220e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045220e` |
| seed | `0x22285989a9930163` |
| insns_emulated | `3937` |
| expected_insns | `1249` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a4c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1192 |
| raw mem_writes | 6710 |
| stmts after lifting | 2808 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4e
```

## CSE common sub-expressions

```
    t1 = (v3103 * v3086)
    t2 = zext<?>(v3109)
    t3 = zext<?>(v3112)
    t4 = zext<?>(v3129)
    t5 = zext<?>(v3134)
    t6 = (v3151 >> 0x1f)
    t7 = zext<?>(v3160)
    t8 = zext<?>(v3163)
    t9 = concat(0x0, (((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3197)
   t11 = zext<?>(v3206)
   t12 = (v3207 << 0x1f)
   t13 = (v3135 | v3211)
   t14 = zext<?>(v3225)
   t15 = (v3240 >> 0x3e)
   t16 = concat(0x0, extract<7:0>(v3242))
   t17 = concat(extract<63:8>(v3242), (((~(v3270) & ~(v3274)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v3198), ((v3283 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0) & ((v3283 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0) & ((v3283 == 1) ? 0x1 : 0x0)) | (((~(v3270) & ~(v3274)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0) & ((v3283 == 1) ? 0x1 : 0x0)) | (((~(v3270) & ~(v3274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3242)))
   t22 = zext<?>(v3310)
   t23 = (v3311 << 0x3e)
   t24 = (v3218 & v3320)
   t25 = (v3322 | v3313)
   t26 = (v3338 - v3329)
   t27 = zext<?>(v3756)
   t28 = zext<?>(v3765)
   t29 = concat(0x0, (((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3810)
   t31 = zext<?>(v3819)
   t32 = zext<?>(v3828)
   t33 = (v3820 << 0x1f)
   t34 = (v3766 | v3836)
   t35 = concat(0x0, v3257)
   t36 = concat(0x1f49ebdd89f128, (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v3811), ((v3880 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) & ((v3880 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) & ((v3880 == 1) ? 0x1 : 0x0)) | (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) & ((v3880 == 1) ? 0x1 : 0x0)) | (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0)) + v3257))
   t41 = (v3843 & v3906)
   t42 = zext<?>(v3916)
   t43 = (v3917 << 0x3e)
   t44 = (v3908 | v3919)
   t45 = (v3950 * v2805)
   t46 = zext<?>(v3967)
   t47 = zext<?>(v3981)
   t48 = zext<?>(v3984)
   t49 = zext<?>(v3993)
   t50 = zext<?>(v4006)
   t51 = zext<?>(v4059)
   t52 = zext<?>(v4067)
   t53 = zext<?>(v4075)
   t54 = (v4169 - v3926)
   t55 = (v4215 - v3926)
   t56 = (v4217 - v4198)
   t57 = zext<?>(v4257)
   t58 = concat(extract<63:16>(v4258), (extract<15:0>(v4257) + zext<?>(v4290)))
   t59 = zext<?>(v4304)
   t60 = zext<?>(v4313)
   t61 = zext<?>(v4321)
   t62 = zext<?>(v4338)
   t63 = zext<?>(v4347)
   t64 = zext<?>(v4362)
   t65 = (v4965 * v3086)
   t66 = (v4978 ^ v4976)
   t67 = (v4982 * v4976)
   t68 = (v4993 >> 0x3c)
   t69 = (v5002 >> 0x20)
   t70 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
   t71 = (v5020 ^ v5018)
   t72 = (v5022 * v5018)
   t73 = (v5033 >> 0x3c)
   t74 = (v5042 >> 0x20)
   t75 = (v5044 >> (zext<64>(extract<7:0>(v5035)) & 0x3f))
   t76 = (v5011 ^ v4989)
   t77 = (v5058 * v4976)
   t78 = (v5051 ^ v5029)
   t79 = (v5069 * v5018)
   t80 = (v5082 ^ v5080)
   t81 = (v5084 * v5080)
   t82 = (v5095 >> 0x3c)
   t83 = (v5104 >> 0x20)
   t84 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t85 = (v5113 ^ v5091)
   t86 = (v5120 * v5080)
   t87 = (v5127 ^ v5065)
   t88 = (v5140 ^ v5138)
   t89 = (v5155 * v5138)
   t90 = (v5166 >> 0x3c)
   t91 = (v5175 >> 0x20)
   t92 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t93 = (v5191 ^ v5131)
   t94 = (v5184 ^ v5162)
   t95 = (v5213 * v5138)
   t96 = (v5220 ^ v5065)
   t97 = (v5231 ^ v5224)
   t98 = (v5076 ^ v5065)
   t99 = (v5329 + v5311)
  t100 = (v5346 | v5200)
  t101 = concat(0x0, ((v5353 == 1) ? 0x1 : 0x0))
  t102 = (v5359 ^ v5357)
  t103 = (v5361 * v5357)
  t104 = (v5372 >> 0x3c)
  t105 = (v5381 >> 0x20)
  t106 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t107 = (v5390 ^ v5368)
  t108 = (v5397 * v5357)
  t109 = (v5404 ^ v5065)
  t110 = (v5415 ^ v5408)
  t111 = concat(0x0, ((v5422 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5439)
  t113 = (v5458 * v3047)
  t114 = (v5466 ^ v5464)
  t115 = (v5470 * v5464)
  t116 = (v5481 >> 0x3c)
  t117 = (v5490 >> 0x20)
  t118 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
  t119 = (v5499 ^ v5477)
  t120 = (v5515 ^ v5513)
  t121 = (v5517 * v5513)
  t122 = (v5528 >> 0x3c)
  t123 = (v5537 >> 0x20)
  t124 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
  t125 = (v5506 * v5464)
  t126 = (v5546 ^ v5524)
  t127 = (v5557 * v5513)
  t128 = (v5553 ^ v5564)
  t129 = (v5577 ^ v5575)
  t130 = (v5579 * v5575)
  t131 = (v5590 >> 0x3c)
  t132 = (v5599 >> 0x20)
  t133 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
  t134 = (v5615 ^ v5568)
  t135 = (v5608 ^ v5586)
  t136 = (v5637 * v5575)
  t137 = (v5644 ^ v5564)
  t138 = (v5655 ^ v5648)
  t139 = (v5331 * v5440)
  t140 = (v5657 | v5624)
  t141 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t142 = (v5697 ^ v5695)
  t143 = (v5710 * v5695)
  t144 = (v5721 >> 0x3c)
  t145 = (v5730 >> 0x20)
  t146 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t147 = (v5739 ^ v5717)
  t148 = (v5746 * v5695)
  t149 = (v5753 ^ v5564)
  t150 = (v5764 ^ v5757)
  t151 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5788)
  t153 = (v5809 ^ v5807)
  t154 = (v5811 * v5807)
  t155 = (v5822 >> 0x3c)
  t156 = (v5831 >> 0x20)
  t157 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t158 = (v5840 ^ v5818)
  t159 = (v5847 * v5807)
  t160 = (v5854 ^ v5564)
  t161 = (v5858 - v5675)
  t162 = (v5915 + v5865)
  t163 = (v5917 * v5789)
  t164 = (v6069 + v6071)
  t165 = (v6224 ^ v6220)
  t166 = (v6226 * v6220)
  t167 = (v6237 >> 0x3c)
  t168 = (v6246 >> 0x20)
  t169 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t170 = (v5987 + v5675)
  t171 = (v6255 ^ v6233)
  t172 = (v6270 * v6220)
  t173 = (v6283 ^ v6281)
  t174 = (v6285 * v6281)
  t175 = (v6296 >> 0x3c)
  t176 = (v6305 >> 0x20)
  t177 = (v6307 >> (zext<64>(extract<7:0>(v6298)) & 0x3f))
  t178 = (v6314 ^ v6292)
  t179 = (v6321 * v6281)
  t180 = (v6277 ^ v6328)
  t181 = (v6339 ^ v6332)
  t182 = (v6350 ^ v6348)
  t183 = (v6352 * v6348)
  t184 = (v6363 >> 0x3c)
  t185 = (v6372 >> 0x20)
  t186 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
  t187 = (v6381 ^ v6359)
  t188 = (v6388 * v6348)
  t189 = (v6395 ^ v6328)
  t190 = (v6408 ^ v6406)
  t191 = (v6410 * v6406)
  t192 = (v6421 >> 0x3c)
  t193 = (v6430 >> 0x20)
  t194 = (v6432 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t195 = (v6446 ^ v6399)
  t196 = (v6448 | v6341)
  t197 = (v6439 ^ v6417)
  t198 = (v6462 * v6406)
  t199 = (v6469 ^ v6328)
  t200 = (v6480 ^ v6473)
  t201 = (v6509 - v6262)
  t202 = (v6262 + v6519)
  t203 = (v6547 - v6545)
  t204 = (v6580 - v6572)
  t205 = (v6482 | v6455)
  t206 = concat(0x0, ((v6619 == 1) ? 0x1 : 0x0))
  t207 = (v6222 ^ v6640)
  t208 = (v6642 * v6640)
  t209 = (v6653 >> 0x3c)
  t210 = (v6662 >> 0x20)
  t211 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t212 = (v6671 ^ v6649)
  t213 = (v6678 * v6640)
  t214 = (v6685 ^ v6328)
  t215 = (v6689 - v6262)
  t216 = (v6707 - v6519)
  t217 = (v6723 - v6603)
  t218 = (v6739 + v6731)
  t219 = (v6603 + v6572)
  t220 = zext<?>(v6757)
  t221 = (v6741 * v6758)
  t222 = (v6749 + v6765)
  t223 = (v6786 - v6769)
  t224 = (v6769 + v2792)
  t225 = (v6827 * v6829)
  t226 = (v6839 ^ v6835)
  t227 = (v6841 * v6835)
  t228 = (v6852 >> 0x3c)
  t229 = (v6861 >> 0x20)
  t230 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t231 = (v6877 * v6829)
  t232 = (v6837 ^ v6883)
  t233 = (v6885 * v6883)
  t234 = (v6896 >> 0x3c)
  t235 = (v6905 >> 0x20)
  t236 = (v6907 >> (zext<64>(extract<7:0>(v6898)) & 0x3f))
  t237 = (v6870 ^ v6848)
  t238 = (v6921 * v6835)
  t239 = (v6914 ^ v6892)
  t240 = (v6932 * v6883)
  t241 = (v6939 ^ v6928)
  t242 = (v6950 ^ v6943)
  t243 = (v6952 + v2904)
  t244 = (v6967 * v6959)
  t245 = (v6973 + v6879)
  t246 = (v6975 + v6969)
  t247 = (v6983 * v5440)
  t248 = (v6879 - v6991)
  t249 = (v7003 + v6995)
  t250 = (v7051 * v7053)
  t251 = (v6995 + v7053)
  t252 = (v7055 + v6995)
  t253 = (v7101 * v5789)
  t254 = (v7043 - v7103)
  t255 = (v7059 - v7103)
  t256 = (v7119 - v7115)
  t257 = (v7085 - v7103)
  t258 = (v7143 - v7115)
  t259 = (v7093 - v7103)
  t260 = (v7173 - v7115)
  t261 = (v7189 - v7169)
  t262 = (v6991 + v6831)
  t263 = (v7213 + v7103)
  t264 = (v7221 + v7115)
  t265 = (v7127 - v7197)
  t266 = (v7229 + v7197)
  t267 = (v7237 * v6758)
  t268 = (v7205 - v7253)
  t269 = (v7245 + v7253)
  t270 = (v7309 - v7311)
  t271 = (v7414 * v7313)
  t272 = (v7432 + v7311)
  t273 = (v7474 | v7167)
  t274 = (v7492 * v7501)
  t275 = (v7513 - v7503)
  t276 = (v7503 + v7457)
  t277 = (v7537 + v7529)
  t278 = (v7581 - v4113)
  t279 = (v7583 + v7591)
  t280 = (v7635 - v7651)
  t281 = (v7655 * v7341)
  t282 = (v7708 | v5193)
  t283 = (v7710 | v5233)
  t284 = concat(0x0, ((v7729 == 0) ? 0x1 : 0x0))
  t285 = (v7733 | v5617)
  t286 = (v7735 | v5657)
  t287 = concat(0x0, ((v7754 == 0) ? 0x1 : 0x0))
  t288 = zext<?>(v7758)
  t289 = (v7759 | v7690)
  t290 = (v7766 | v6491)
  t291 = (v7791 * v7773)
  t292 = (v7797 + v7793)
  t293 = (v7799 * v2969)
  t294 = zext<?>(v7948)
  t295 = zext<?>(v7956)
  t296 = zext<?>(v8022)
  t297 = (v8037 >> 0x1e)
  t298 = zext<?>(v8068)
  t299 = zext<?>(v8071)
  t300 = concat(0x0, (((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0))
  t301 = concat(0x0, (((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v8113)
  t303 = zext<?>(v8124)
  t304 = zext<?>(v8132)
  t305 = zext<?>(v8141)
  t306 = zext<?>(v8150)
  t307 = (v8142 << 0x1e)
  t308 = (v8190 >> 0x3c)
  t309 = concat(0x0, extract<7:0>(v8192))
  t310 = zext<?>(v8237)
  t311 = concat(extract<63:8>(v8238), ((v8251 == 1) ? 0x1 : 0x0))
  t312 = concat(0x0, ((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) & ((v8251 == 1) ? 0x1 : 0x0)))
  t313 = concat(0x0, (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) & ((v8251 == 1) ? 0x1 : 0x0)) | (((~(v8210) & ~(v8214)) == 1) ? 0x1 : 0x0)))
  t314 = concat(extract<63:8>(v8238), (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v8357)
  t316 = zext<?>(v8366)
  t317 = concat(extract<63:8>(v8125), ((v8380 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, (extract<7:0>(v8192) + (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) & ((v8251 == 1) ? 0x1 : 0x0)) | (((~(v8210) & ~(v8214)) == 1) ? 0x1 : 0x0))))
  t319 = concat(0x0, ((((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0) & ((v8380 == 1) ? 0x1 : 0x0)))
  t320 = concat(0x0, (((((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0) & ((v8380 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0)))
  t321 = concat(0x0, ((((((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0) & ((v8380 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8192)))
  t322 = concat(0x0, ((extract<7:0>(v8192) + (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) & ((v8251 == 1) ? 0x1 : 0x0)) | (((~(v8210) & ~(v8214)) == 1) ? 0x1 : 0x0))) - ((((((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0) & ((v8380 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8192))))
  t323 = (v8432 & v8165)
  t324 = zext<?>(v8442)
  t325 = (v8443 << 0x3c)
  t326 = (v8462 + v8445)
  t327 = (v8482 - v8490)
  t328 = (v8502 * v7341)
  t329 = (v8510 + v8494)
  t330 = (v8533 + v5311)
  t331 = (v8535 * v8543)
  t332 = (v8549 * v8543)
  t333 = (v8555 * v8543)
  t334 = (v8543 | v8561)
  t335 = (v8572 * v8570)
  t336 = (v8574 + v8578)
  t337 = (v8580 * v8563)
  t338 = (v8669 * v8677)
  t339 = (v8679 + v8661)
  t340 = (v8720 * v8709)
  t341 = (v8751 * v3047)
  t342 = (v8753 * v8757)
  t343 = (v8759 + v5468)
  t344 = (v8782 * v8757)
  t345 = (v8788 + v8784)
  t346 = (v8790 * v3060)
  t347 = (v8822 - v8815)
  t348 = (v8832 + v8824)
  t349 = (v8834 * v8709)
  t350 = (v8848 + v8842)
  t351 = -(v8570)
  t352 = (v8879 - v8588)
  t353 = (v8889 + v8578)
  t354 = (v8887 + v8907)
  t355 = (v8897 - v8907)
  t356 = (v8578 - v8913)
  t357 = (v8959 - v8955)
  t358 = (v8967 * v7341)
  t359 = (v8913 + v8875)
  t360 = (v8987 + v8955)
  t361 = (v9003 + v8995)
  t362 = (v9005 + v8975)
  t363 = (v9032 - v8545)
  t364 = (v9056 - v9048)
  t365 = (v9066 + v9058)
  t366 = (v9068 * v9076)
  t367 = (v9078 + v9048)
  t368 = (v9090 - v9082)
  t369 = (v9082 + v2792)
  t370 = (v9108 + v9100)
  t371 = (v9143 + v8557)
  t372 = (v9145 * v8561)
  t373 = (v8557 - v9153)
  t374 = (v9165 + v9157)
  t375 = (v9157 - v9175)
  t376 = (v9187 + v9179)
  t377 = (v9209 + v9201)
  t378 = (v9201 - v9219)
  t379 = (v9231 + v9223)
  t380 = (v9233 * v9076)
  t381 = (v9223 - v9241)
  t382 = (v9253 + v9245)
  t383 = (v8551 + v2982)
  t384 = (v9267 + v9153)
  t385 = (v9275 + v9175)
  t386 = (v9291 + v9219)
  t387 = (v9299 + v9241)
  t388 = (v9315 + v6808)
  t389 = (v9331 + v9323)
  t390 = (v9507 * v9505)
  t391 = (v9513 >> 0x20)
  t392 = (v9522 >> 0x3c)
  t393 = (v9515 >> (zext<64>(extract<7:0>(v9524)) & 0x3f))
  t394 = (v9531 ^ v9509)
  t395 = (v9540 * v9505)
  t396 = (v9547 ^ v9501)
  t397 = (v9503 << 0x30)
  t398 = (v9558 | v9397)
  t399 = (v9572 * v9551)
  t400 = -(v9574)
  t401 = (v9590 * v9551)
  t402 = (v9596 ^ v9501)
  t403 = (v9598 ^ v9592)
  t404 = (v9612 * v9551)
  t405 = (v9618 - v9614)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v2805)
  t491 = extract<55:48>(v2805)
  t492 = extract<47:40>(v2805)
  t493 = extract<39:32>(v2805)
  t494 = extract<31:24>(v2805)
  t495 = extract<23:16>(v2805)
  t496 = extract<15:8>(v2805)
  t497 = extract<63:56>(v2818)
  t498 = extract<55:48>(v2818)
  t499 = extract<47:40>(v2818)
  t500 = extract<39:32>(v2818)
  t501 = extract<31:24>(v2818)
  t502 = extract<23:16>(v2818)
  t503 = extract<15:8>(v2818)
  t504 = extract<63:56>(v2934)
  t505 = extract<55:48>(v2934)
  t506 = extract<47:40>(v2934)
  t507 = extract<39:32>(v2934)
  t508 = extract<31:24>(v2934)
  t509 = extract<23:16>(v2934)
  t510 = extract<15:8>(v2934)
  t511 = extract<63:56>(v2969)
  t512 = extract<55:48>(v2969)
  t513 = extract<47:40>(v2969)
  t514 = extract<39:32>(v2969)
  t515 = extract<31:24>(v2969)
  t516 = extract<23:16>(v2969)
  t517 = extract<15:8>(v2969)
  t518 = extract<63:56>(v2995)
  t519 = extract<55:48>(v2995)
  t520 = extract<47:40>(v2995)
  t521 = extract<39:32>(v2995)
  t522 = extract<31:24>(v2995)
  t523 = extract<23:16>(v2995)
  t524 = extract<15:8>(v2995)
  t525 = extract<63:56>(v3021)
  t526 = extract<55:48>(v3021)
  t527 = extract<47:40>(v3021)
  t528 = extract<39:32>(v3021)
  t529 = extract<31:24>(v3021)
  t530 = extract<23:16>(v3021)
  t531 = extract<15:8>(v3021)
  t532 = extract<63:56>(v3034)
  t533 = extract<55:48>(v3034)
  t534 = extract<47:40>(v3034)
  t535 = extract<39:32>(v3034)
  t536 = extract<31:24>(v3034)
  t537 = extract<23:16>(v3034)
  t538 = extract<15:8>(v3034)
  t539 = extract<63:56>(v3047)
  t540 = extract<55:48>(v3047)
  t541 = extract<47:40>(v3047)
  t542 = extract<39:32>(v3047)
  t543 = extract<31:24>(v3047)
  t544 = extract<23:16>(v3047)
  t545 = extract<15:8>(v3047)
  t546 = extract<63:56>(v3060)
  t547 = extract<55:48>(v3060)
  t548 = extract<47:40>(v3060)
  t549 = extract<39:32>(v3060)
  t550 = extract<31:24>(v3060)
  t551 = extract<23:16>(v3060)
  t552 = extract<15:8>(v3060)
  t553 = extract<63:56>(v3073)
  t554 = extract<55:48>(v3073)
  t555 = extract<47:40>(v3073)
  t556 = extract<39:32>(v3073)
  t557 = extract<31:24>(v3073)
  t558 = extract<23:16>(v3073)
  t559 = extract<15:8>(v3073)
  t560 = extract<63:56>(v3086)
  t561 = extract<55:48>(v3086)
  t562 = extract<47:40>(v3086)
  t563 = extract<39:32>(v3086)
  t564 = extract<31:24>(v3086)
  t565 = extract<23:16>(v3086)
  t566 = extract<15:8>(v3086)
  t567 = extract<31:0>(v3105)
  t568 = (v3109 & 0x7ffffffc)
  t569 = extract<31:24>(v3112)
  t570 = extract<23:16>(v3112)
  t571 = extract<15:8>(v3112)
  t572 = (v3129 & 0x7fffffff)
  t573 = extract<31:0>(v3153)
  t574 = (v3160 & 0x7fffffff)
  t575 = extract<31:24>(v3163)
  t576 = extract<23:16>(v3163)
  t577 = extract<15:8>(v3163)
  t578 = (v3112 - v3134)
  t579 = extract<31:0>(v3195)
  t580 = extract<31:0>((v3198 + v3153))
  t581 = (v3206 & 0x7fffffff)
  t582 = extract<63:56>(v3242)
  t583 = extract<55:48>(v3242)
  t584 = extract<47:40>(v3242)
  t585 = extract<39:32>(v3242)
  t586 = extract<31:24>(v3242)
  t587 = extract<23:16>(v3242)
  t588 = extract<15:8>(v3242)
  t589 = (v3163 - v3225)
  t590 = (v3197 & 0x7fffffff)
  t591 = ((((((~(v3189) & ~(v3193)) == 1) ? 0x1 : 0x0) & ((v3283 == 1) ? 0x1 : 0x0)) | (((~(v3270) & ~(v3274)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3242))
  t592 = zext<?>(v3309)
  t593 = extract<63:56>(v3546)
  t594 = extract<55:48>(v3546)
  t595 = extract<47:40>(v3546)
  t596 = extract<39:32>(v3546)
  t597 = extract<31:24>(v3546)
  t598 = extract<23:16>(v3546)
  t599 = extract<15:8>(v3546)
  t600 = (v3756 & 0x7fffffff)
  t601 = (v3112 - v3765)
  t602 = extract<31:0>(v3808)
  t603 = (extract<31:0>(v3153) + v3810)
  t604 = (0x7fffffff & v3819)
  t605 = (v3163 - v3828)
  t606 = (v3810 & 0x7fffffff)
  t607 = ((((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) & ((v3880 == 1) ? 0x1 : 0x0)) | (((~(v3867) & ~(v3871)) == 1) ? 0x1 : 0x0)) + v3257)
  t608 = zext<?>(v3915)
  t609 = extract<63:56>(v3952)
  t610 = extract<55:48>(v3952)
  t611 = extract<47:40>(v3952)
  t612 = extract<39:32>(v3952)
  t613 = extract<31:24>(v3952)
  t614 = extract<23:16>(v3952)
  t615 = extract<15:8>(v3952)
  t616 = (extract<31:0>(v3952) * 0xd1448513)
  t617 = extract<31:0>((v3974 + v3968))
  t618 = (v3981 + 0x8bbd3762)
  t619 = (0x27547eeb + v3967)
  t620 = (v3993 + 0x8bbd3762)
  t621 = extract<63:56>(v3985)
  t622 = extract<55:48>(v3985)
  t623 = extract<47:40>(v3985)
  t624 = extract<39:32>(v3985)
  t625 = extract<31:24>(v3984)
  t626 = extract<23:16>(v3984)
  t627 = extract<15:8>(v3984)
  t628 = (v3984 & 0x3ffff)
  t629 = (v4006 & 0x3ffff)
  t630 = extract<63:56>(v3926)
  t631 = extract<55:48>(v3926)
  t632 = extract<47:40>(v3926)
  t633 = extract<39:32>(v3926)
  t634 = extract<31:24>(v3926)
  t635 = extract<23:16>(v3926)
  t636 = extract<15:8>(v3926)
  t637 = extract<63:56>(v4198)
  t638 = extract<55:48>(v4198)
  t639 = extract<47:40>(v4198)
  t640 = extract<39:32>(v4198)
  t641 = extract<31:24>(v4198)
  t642 = extract<23:16>(v4198)
  t643 = extract<15:8>(v4198)
  t644 = extract<63:56>(v4233)
  t645 = extract<55:48>(v4233)
  t646 = extract<47:40>(v4233)
  t647 = extract<39:32>(v4233)
  t648 = extract<31:24>(v4233)
  t649 = extract<23:16>(v4233)
  t650 = extract<15:8>(v4233)
  t651 = (v3984 >> 0x12)
  t652 = (v4067 - v4059)
  t653 = extract<31:0>(v4296)
  t654 = (v4304 << 0x12)
  t655 = (v4313 | v4075)
  t656 = (0x656da3f5 - v4321)
  t657 = (v4338 + 0x7309df0b)
  t658 = (v4347 + v4321)
  t659 = extract<31:24>(v4362)
  t660 = extract<23:16>(v4362)
  t661 = extract<15:8>(v4362)
  t662 = extract<63:56>(v4980)
  t663 = extract<55:48>(v4980)
  t664 = extract<47:40>(v4980)
  t665 = extract<39:32>(v4980)
  t666 = extract<31:24>(v4980)
  t667 = extract<23:16>(v4980)
  t668 = extract<15:8>(v4980)
  t669 = extract<63:56>(v5193)
  t670 = extract<55:48>(v5193)
  t671 = extract<47:40>(v5193)
  t672 = extract<39:32>(v5193)
  t673 = extract<31:24>(v5193)
  t674 = extract<23:16>(v5193)
  t675 = extract<15:8>(v5193)
  t676 = extract<63:56>(v5233)
  t677 = extract<55:48>(v5233)
  t678 = extract<47:40>(v5233)
  t679 = extract<39:32>(v5233)
  t680 = extract<31:24>(v5233)
  t681 = extract<23:16>(v5233)
  t682 = extract<15:8>(v5233)
  t683 = extract<63:56>(v5311)
  t684 = extract<55:48>(v5311)
  t685 = extract<47:40>(v5311)
  t686 = extract<39:32>(v5311)
  t687 = extract<31:24>(v5311)
  t688 = extract<23:16>(v5311)
  t689 = extract<15:8>(v5311)
  t690 = extract<63:56>(v5417)
  t691 = extract<55:48>(v5417)
  t692 = extract<47:40>(v5417)
  t693 = extract<39:32>(v5417)
  t694 = extract<31:24>(v5417)
  t695 = extract<23:16>(v5417)
  t696 = extract<15:8>(v5417)
  t697 = (extract<31:0>(v5437) & extract<31:0>(v5355))
  t698 = extract<63:56>(v5440)
  t699 = extract<55:48>(v5440)
  t700 = extract<47:40>(v5440)
  t701 = extract<39:32>(v5440)
  t702 = extract<31:24>(v5439)
  t703 = extract<23:16>(v5439)
  t704 = extract<15:8>(v5439)
  t705 = extract<63:56>(v5617)
  t706 = extract<55:48>(v5617)
  t707 = extract<47:40>(v5617)
  t708 = extract<39:32>(v5617)
  t709 = extract<31:24>(v5617)
  t710 = extract<23:16>(v5617)
  t711 = extract<15:8>(v5617)
  t712 = extract<63:56>(v5657)
  t713 = extract<55:48>(v5657)
  t714 = extract<47:40>(v5657)
  t715 = extract<39:32>(v5657)
  t716 = extract<31:24>(v5657)
  t717 = extract<23:16>(v5657)
  t718 = extract<15:8>(v5657)
  t719 = extract<63:56>(v5468)
  t720 = extract<55:48>(v5468)
  t721 = extract<47:40>(v5468)
  t722 = extract<39:32>(v5468)
  t723 = extract<31:24>(v5468)
  t724 = extract<23:16>(v5468)
  t725 = extract<15:8>(v5468)
  t726 = extract<63:56>(v5766)
  t727 = extract<55:48>(v5766)
  t728 = extract<47:40>(v5766)
  t729 = extract<39:32>(v5766)
  t730 = extract<31:24>(v5766)
  t731 = extract<23:16>(v5766)
  t732 = extract<15:8>(v5766)
  t733 = (extract<31:0>(v5786) & extract<31:0>(v5693))
  t734 = extract<63:56>(v5789)
  t735 = extract<55:48>(v5789)
  t736 = extract<47:40>(v5789)
  t737 = extract<39:32>(v5789)
  t738 = extract<31:24>(v5788)
  t739 = extract<23:16>(v5788)
  t740 = extract<15:8>(v5788)
  t741 = extract<7:0>(v4362)
  t742 = extract<63:56>(v6689)
  t743 = extract<55:48>(v6689)
  t744 = extract<47:40>(v6689)
  t745 = extract<39:32>(v6689)
  t746 = extract<31:24>(v6689)
  t747 = extract<23:16>(v6689)
  t748 = extract<15:8>(v6689)
  t749 = (extract<31:0>(v6638) & 0x1)
  t750 = extract<63:56>(v6808)
  t751 = extract<55:48>(v6808)
  t752 = extract<47:40>(v6808)
  t753 = extract<39:32>(v6808)
  t754 = extract<31:24>(v6808)
  t755 = extract<23:16>(v6808)
  t756 = extract<15:8>(v6808)
  t757 = extract<63:56>(v7277)
  t758 = extract<55:48>(v7277)
  t759 = extract<47:40>(v7277)
  t760 = extract<39:32>(v7277)
  t761 = extract<31:24>(v7277)
  t762 = extract<23:16>(v7277)
  t763 = extract<15:8>(v7277)
  t764 = extract<63:56>(v6758)
  t765 = extract<55:48>(v6758)
  t766 = extract<47:40>(v6758)
  t767 = extract<39:32>(v6758)
  t768 = extract<31:24>(v6757)
  t769 = extract<23:16>(v6757)
  t770 = extract<15:8>(v6757)
  t771 = extract<63:56>(v7341)
  t772 = extract<55:48>(v7341)
  t773 = extract<47:40>(v7341)
  t774 = extract<39:32>(v7341)
  t775 = extract<63:56>(v7436)
  t776 = extract<55:48>(v7436)
  t777 = extract<47:40>(v7436)
  t778 = extract<39:32>(v7436)
  t779 = extract<31:24>(v7436)
  t780 = extract<23:16>(v7436)
  t781 = extract<15:8>(v7436)
  t782 = extract<63:56>(v7562)
  t783 = extract<55:48>(v7562)
  t784 = extract<47:40>(v7562)
  t785 = extract<39:32>(v7562)
  t786 = extract<31:24>(v7562)
  t787 = extract<23:16>(v7562)
  t788 = extract<15:8>(v7562)
  t789 = extract<63:56>(v7690)
  t790 = extract<55:48>(v7690)
  t791 = extract<47:40>(v7690)
  t792 = extract<39:32>(v7690)
  t793 = extract<31:24>(v7690)
  t794 = extract<23:16>(v7690)
  t795 = extract<15:8>(v7690)
  t796 = (extract<31:0>(v7731) & extract<31:0>(v7756))
  t797 = extract<63:56>(v7773)
  t798 = extract<55:48>(v7773)
  t799 = extract<47:40>(v7773)
  t800 = extract<39:32>(v7773)
  t801 = extract<31:24>(v7773)
  t802 = extract<23:16>(v7773)
  t803 = extract<15:8>(v7773)
  t804 = extract<63:56>(v7807)
  t805 = extract<55:48>(v7807)
  t806 = extract<47:40>(v7807)
  t807 = extract<39:32>(v7807)
  t808 = extract<31:24>(v7807)
  t809 = extract<23:16>(v7807)
  t810 = extract<15:8>(v7807)
  t811 = extract<31:0>(v7946)
  t812 = extract<63:56>(v7977)
  t813 = extract<55:48>(v7977)
  t814 = extract<47:40>(v7977)
  t815 = extract<39:32>(v7977)
  t816 = extract<31:24>(v7977)
  t817 = extract<23:16>(v7977)
  t818 = extract<15:8>(v7977)
  t819 = (v7956 & 0x3fffffff)
  t820 = extract<31:0>(v8041)
  t821 = -(v8022)
  t822 = (v8068 + extract<31:0>(v8094))
  t823 = (v8113 & 0x3fffffff)
  t824 = (v8113 - v8071)
  t825 = (v8132 - extract<31:0>(v8111))
  t826 = (0x3fffffff & v8141)
  t827 = -(v8124)
  t828 = (((~(v8210) & ~(v8214)) == 1) ? 0x1 : 0x0)
  t829 = (extract<31:0>(v8041) + extract<31:0>(v8094))
  t830 = (v8237 & 0x3fffffff)
  t831 = (v8150 - v8124)
  t832 = extract<63:56>(v8279)
  t833 = extract<55:48>(v8279)
  t834 = extract<47:40>(v8279)
  t835 = extract<39:32>(v8279)
  t836 = extract<31:24>(v8279)
  t837 = extract<23:16>(v8279)
  t838 = extract<15:8>(v8279)
  t839 = extract<63:56>(v8292)
  t840 = extract<55:48>(v8292)
  t841 = extract<47:40>(v8292)
  t842 = extract<39:32>(v8292)
  t843 = extract<31:24>(v8292)
  t844 = extract<23:16>(v8292)
  t845 = extract<15:8>(v8292)
  t846 = extract<63:56>(v8305)
  t847 = extract<55:48>(v8305)
  t848 = extract<47:40>(v8305)
  t849 = extract<39:32>(v8305)
  t850 = extract<31:24>(v8305)
  t851 = extract<23:16>(v8305)
  t852 = extract<15:8>(v8305)
  t853 = extract<63:56>(v8318)
  t854 = extract<55:48>(v8318)
  t855 = extract<47:40>(v8318)
  t856 = extract<39:32>(v8318)
  t857 = extract<31:24>(v8318)
  t858 = extract<23:16>(v8318)
  t859 = extract<15:8>(v8318)
  t860 = extract<63:56>(v7675)
  t861 = extract<55:48>(v7675)
  t862 = extract<47:40>(v7675)
  t863 = extract<39:32>(v7675)
  t864 = extract<31:24>(v7675)
  t865 = extract<23:16>(v7675)
  t866 = extract<15:8>(v7675)
  t867 = extract<63:56>(v8342)
  t868 = extract<55:48>(v8342)
  t869 = extract<47:40>(v8342)
  t870 = extract<39:32>(v8342)
  t871 = extract<31:24>(v8342)
  t872 = extract<23:16>(v8342)
  t873 = extract<15:8>(v8342)
  t874 = (v8071 + extract<31:0>(v8111))
  t875 = -(v8357)
  t876 = (v8366 & 0x3fffffff)
  t877 = ((extract<7:0>(v8192) + (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) & ((v8251 == 1) ? 0x1 : 0x0)) | (((~(v8210) & ~(v8214)) == 1) ? 0x1 : 0x0))) - ((((((~(v8105) & ~(v8109)) == 1) ? 0x1 : 0x0) & ((v8380 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8192)))
  t878 = zext<?>(v8441)
  t879 = extract<63:56>(v8514)
  t880 = extract<55:48>(v8514)
  t881 = extract<47:40>(v8514)
  t882 = extract<39:32>(v8514)
  t883 = extract<31:24>(v8514)
  t884 = extract<23:16>(v8514)
  t885 = extract<15:8>(v8514)
  t886 = extract<63:56>(v8683)
  t887 = extract<55:48>(v8683)
  t888 = extract<47:40>(v8683)
  t889 = extract<39:32>(v8683)
  t890 = extract<31:24>(v8683)
  t891 = extract<23:16>(v8683)
  t892 = extract<15:8>(v8683)
  t893 = extract<63:56>(v8732)
  t894 = extract<55:48>(v8732)
  t895 = extract<47:40>(v8732)
  t896 = extract<39:32>(v8732)
  t897 = extract<31:24>(v8732)
  t898 = extract<23:16>(v8732)
  t899 = extract<15:8>(v8732)
  t900 = extract<63:56>(v8763)
  t901 = extract<55:48>(v8763)
  t902 = extract<47:40>(v8763)
  t903 = extract<39:32>(v8763)
  t904 = extract<31:24>(v8763)
  t905 = extract<23:16>(v8763)
  t906 = extract<15:8>(v8763)
  t907 = extract<63:56>(v8798)
  t908 = extract<55:48>(v8798)
  t909 = extract<47:40>(v8798)
  t910 = extract<39:32>(v8798)
  t911 = extract<31:24>(v8798)
  t912 = extract<23:16>(v8798)
  t913 = extract<15:8>(v8798)
  t914 = extract<63:56>(v8856)
  t915 = extract<55:48>(v8856)
  t916 = extract<47:40>(v8856)
  t917 = extract<39:32>(v8856)
  t918 = extract<31:24>(v8856)
  t919 = extract<23:16>(v8856)
  t920 = extract<15:8>(v8856)
  t921 = extract<63:56>(v9013)
  t922 = extract<55:48>(v9013)
  t923 = extract<47:40>(v9013)
  t924 = extract<39:32>(v9013)
  t925 = extract<31:24>(v9013)
  t926 = extract<23:16>(v9013)
  t927 = extract<15:8>(v9013)
  t928 = extract<63:56>(v9124)
  t929 = extract<55:48>(v9124)
  t930 = extract<47:40>(v9124)
  t931 = extract<39:32>(v9124)
  t932 = extract<31:24>(v9124)
  t933 = extract<23:16>(v9124)
  t934 = extract<15:8>(v9124)
  t935 = extract<63:56>(v9379)
  t936 = extract<55:48>(v9379)
  t937 = extract<47:40>(v9379)
  t938 = extract<39:32>(v9379)
  t939 = extract<31:24>(v9379)
  t940 = extract<23:16>(v9379)
  t941 = extract<15:8>(v9379)
  t942 = extract<63:56>(v9387)
  t943 = extract<55:48>(v9387)
  t944 = extract<47:40>(v9387)
  t945 = extract<39:32>(v9387)
  t946 = extract<31:24>(v9387)
  t947 = extract<23:16>(v9387)
  t948 = extract<15:8>(v9387)
  t949 = extract<63:56>(v9419)
  t950 = extract<55:48>(v9419)
  t951 = extract<47:40>(v9419)
  t952 = extract<39:32>(v9419)
  t953 = extract<31:24>(v9419)
  t954 = extract<23:16>(v9419)
  t955 = extract<15:8>(v9419)
  t956 = extract<63:56>(v9417)
  t957 = extract<55:48>(v9417)
  t958 = extract<47:40>(v9417)
  t959 = extract<39:32>(v9417)
  t960 = extract<31:24>(v9417)
  t961 = extract<23:16>(v9417)
  t962 = extract<15:8>(v9417)
  t963 = extract<7:0>(v9565)
  t964 = (0x2 * extract<7:0>(v9565))
  t965 = (0x3 * extract<7:0>(v9565))
  t966 = (0x4 * extract<7:0>(v9565))
  t967 = (0x5 * extract<7:0>(v9565))
  t968 = (0x6 * extract<7:0>(v9565))
  t969 = (0x7 * extract<7:0>(v9565))
  t970 = (0x8 * extract<7:0>(v9565))
  t971 = (0x9 * extract<7:0>(v9565))
  t972 = (0xa * extract<7:0>(v9565))
  t973 = (0xb * extract<7:0>(v9565))
  t974 = (0xc * extract<7:0>(v9565))
  t975 = (0xd * extract<7:0>(v9565))
  t976 = (0xe * extract<7:0>(v9565))
  t977 = (0xf * extract<7:0>(v9565))
  t978 = (0x10 * extract<7:0>(v9565))
  t979 = (0x11 * extract<7:0>(v9565))
  t980 = (0x12 * extract<7:0>(v9565))
  t981 = (0x13 * extract<7:0>(v9565))
  t982 = (0x14 * extract<7:0>(v9565))
  t983 = (0x15 * extract<7:0>(v9565))
  t984 = (0x16 * extract<7:0>(v9565))
  t985 = (0x17 * extract<7:0>(v9565))
  t986 = (0x18 * extract<7:0>(v9565))
  t987 = (0x19 * extract<7:0>(v9565))
  t988 = (0x1a * extract<7:0>(v9565))
  t989 = (0x1b * extract<7:0>(v9565))
  t990 = (0x1c * extract<7:0>(v9565))
  t991 = (0x1d * extract<7:0>(v9565))
  t992 = (0x1e * extract<7:0>(v9565))
  t993 = (0x1f * extract<7:0>(v9565))
  t994 = (0x20 * extract<7:0>(v9565))
  t995 = (0x21 * extract<7:0>(v9565))
  t996 = (0x22 * extract<7:0>(v9565))
  t997 = (0x23 * extract<7:0>(v9565))
  t998 = (0x24 * extract<7:0>(v9565))
  t999 = (0x25 * extract<7:0>(v9565))
  t1000 = (0x26 * extract<7:0>(v9565))
  t1001 = (0x27 * extract<7:0>(v9565))
  t1002 = (0x28 * extract<7:0>(v9565))
  t1003 = (0x29 * extract<7:0>(v9565))
  t1004 = (0x2a * extract<7:0>(v9565))
  t1005 = (0x2b * extract<7:0>(v9565))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ebaad6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141151bc3: mov rbp, rsp
    rbp = v2770;

    // 0x141151bcd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141151bd8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141151be1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141151bf9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141151c3b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141151c5d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141151c66: imul rdx, rsi
    rdx = v2926;

    // 0x141151c6a: mov r9, rsi
    r9 = v2902;

    // 0x141151c73: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141151c7f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141151c8e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141151c9d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141151cac: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141151cbb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141151cca: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141151cd9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141151ce8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141151cf7: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141151d1e: imul r11, rdx
    r11 = t1;

    // 0x141151d22: mov eax, r11d
    rax = t2;

    // 0x141151d25: and eax, 0x7ffffffc
    rax = t3;

    // 0x141151d2a: mov ebx, eax
    rbx = t3;

    // 0x141151d2f: lea eax, [rcx + r11]
    rax = t4;

    // 0x141151d39: and eax, r15d
    rax = t5;

    // 0x141151d3c: mov r10, rcx
    r10 = v3101;

    // 0x141151d43: mov r8, r11
    r8 = v3105;

    // 0x141151d46: shr r8, 0x1f
    r8 = t6;

    // 0x141151d4a: mov edx, r8d
    rdx = t7;

    // 0x141151d4d: and edx, r15d
    rdx = t8;

    // 0x141151d50: mov esi, edx
    rsi = t8;

    // 0x141151d59: seta dl
    rdx = t9;

    // 0x141151d5c: add r10d, edx
    r10 = t10;

    // 0x141151d5f: lea ebx, [r10 + r8]
    rbx = t11;

    // 0x141151d63: mov r14d, ebx
    r14 = t11;

    // 0x141151d66: shl rbx, 0x1f
    rbx = t12;

    // 0x141151d6a: or rax, rbx
    rax = t13;

    // 0x141151d6d: and r14d, r15d
    r14 = t14;

    // 0x141151d74: mov rbx, r11
    rbx = v3105;

    // 0x141151d77: shr rbx, 0x3e
    rbx = t15;

    // 0x141151d7f: add cl, bl
    rcx = t16;

    // 0x141151d84: seta bl
    rbx = t17;

    // 0x141151d8e: sete r10b
    r10 = t18;

    // 0x141151d92: and dl, r10b
    rdx = t19;

    // 0x141151d95: or dl, bl
    rdx = t20;

    // 0x141151d97: add dl, cl
    rdx = t21;

    // 0x141151d99: movzx ecx, dl
    rcx = t22;

    // 0x141151d9c: shl rcx, 0x3e
    rcx = t23;

    // 0x141151daa: and rax, rdx
    rax = t24;

    // 0x141151dad: or rax, rcx
    rax = t25;

    // 0x141151db7: mov rcx, rsi
    rcx = v3336;

    // 0x141151dba: sub rcx, rax
    rcx = t26;

    // 0x141151dbd: mov rbx, r9
    rbx = v2951;

    // 0x141151dc4: imul rcx, r9
    rcx = v3340;

    // 0x141151df2: mov rdx, rcx
    rdx = v3409;

    // 0x141151e0c: mov rcx, rax
    rcx = v3424;

    // 0x141151e0f: mov r9, rax
    r9 = v3424;

    // 0x141151e22: mov rax, rdi
    rax = v2904;

    // 0x141151e25: mov rcx, rsi
    rcx = v3336;

    // 0x141151e46: mov rax, qword ptr [rbp - 0xf0]
    rax = v3008;

    // 0x141151e5a: add r12, r14
    r12 = v3498;

    // 0x141151e5d: imul r12, rdx
    r12 = v3532;

    // 0x141151e61: mov r10, rdx
    r10 = v3411;

    // 0x141151e64: mov rax, qword ptr [rbp - 0x70]
    rax = v2934;

    // 0x141151e79: mov rdx, r9
    rdx = v3434;

    // 0x141151e80: mov r14, r9
    r14 = v3434;

    // 0x141151eb4: add r12, rcx
    r12 = v3620;

    // 0x141151edb: add rax, rcx
    rax = v3671;

    // 0x141151ede: imul r12, rbx
    r12 = v3632;

    // 0x141151ef5: mov rbx, rdi
    rbx = v2904;

    // 0x141151eff: mov r12, r10
    r12 = v3544;

    // 0x141151f02: imul rcx, r10
    rcx = v3701;

    // 0x141151f17: add r11d, ecx
    r11 = t27;

    // 0x141151f1a: and r11d, r15d
    r11 = t28;

    // 0x141151f1d: mov rax, rcx
    rax = v3754;

    // 0x141151f32: seta r14b
    r14 = t29;

    // 0x141151f36: add eax, r14d
    rax = t30;

    // 0x141151f39: add r8d, eax
    r8 = t31;

    // 0x141151f3c: and r15d, r8d
    r15 = t32;

    // 0x141151f3f: shl r8, 0x1f
    r8 = t33;

    // 0x141151f43: or r11, r8
    r11 = t34;

    // 0x141151f4a: add cl, byte ptr [rbp - 0x58]
    rcx = t35;

    // 0x141151f51: seta dl
    rdx = t36;

    // 0x141151f59: sete al
    rax = t37;

    // 0x141151f5c: and r14b, al
    r14 = t38;

    // 0x141151f5f: or r14b, dl
    r14 = t39;

    // 0x141151f62: add r14b, cl
    r14 = t40;

    // 0x141151f6f: and r11, rax
    r11 = t41;

    // 0x141151f72: movzx eax, r14b
    rax = t42;

    // 0x141151f76: shl rax, 0x3e
    rax = t43;

    // 0x141151f7a: or r11, rax
    r11 = t44;

    // 0x141151f94: imul rcx, qword ptr [rbp - 0x40]
    rcx = t45;

    // 0x141151fa0: imul ecx, eax
    rcx = t46;

    // 0x141151fab: lea r9d, [rax + rcx]
    r9 = t47;

    // 0x141151faf: add r9d, 0x8bbd3762
    r9 = t48;

    // 0x141151fb6: add eax, ecx
    rax = t49;

    // 0x141151fb8: mov r8, qword ptr [rbp - 0x10]
    r8 = v3365;

    // 0x141151fbc: lea esi, [r8 + rax]
    rsi = t49;

    // 0x141151fc0: add esi, 0x8bbd3762
    rsi = t50;

    // 0x141151fc6: mov edi, r9d
    rdi = t48;

    // 0x141151fcc: mov rdx, r8
    rdx = v4002;

    // 0x141151fcf: mov r8d, esi
    r8 = t50;

    // 0x141151fd2: sub esi, edi
    rsi = t50;

    // 0x141151fd4: sub esi, edi
    rsi = t50;

    // 0x141151fdb: mov r14d, r9d
    r14 = t48;

    // 0x141151fe5: and r14d, eax
    r14 = t51;

    // 0x141151fe8: and r8d, eax
    r8 = t52;

    // 0x141151feb: and esi, eax
    rsi = t53;

    // 0x141152018: mov r10, qword ptr [rbp - 0x30]
    r10 = v3434;

    // 0x14115201f: mov r15, qword ptr [rbp - 0x38]
    r15 = v3510;

    // 0x14115203b: add r10, rax
    r10 = v4150;

    // 0x141152042: sub r10, r11
    r10 = t54;

    // 0x141152045: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2951;

    // 0x141152049: imul r10, rcx
    r10 = v4188;

    // 0x141152058: mov rax, rbx
    rax = v4213;

    // 0x14115205b: sub rax, r11
    rax = t55;

    // 0x14115205e: sub rax, r10
    rax = t56;

    // 0x141152061: imul rax, r12
    rax = v4225;

    // 0x14115206f: mov eax, r9d
    rax = t48;

    // 0x141152072: shr eax, 0x12
    rax = t57;

    // 0x141152082: adc ax, dx
    rax = t58;

    // 0x141152085: sub eax, edi
    rax = t59;

    // 0x141152087: shl eax, 0x12
    rax = t60;

    // 0x14115208a: or eax, esi
    rax = t61;

    // 0x141152095: sub edx, eax
    rdx = t62;

    // 0x141152097: add edx, 0x7309df0b
    rdx = t63;

    // 0x14115209d: imul edx, ecx
    rdx = t63;

    // 0x1411520a0: mov r11, rcx
    r11 = v4196;

    // 0x1411520a3: add edx, eax
    rdx = t64;

    // 0x1411520b5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2982;

    // 0x1411520c6: mov rcx, r9
    rcx = v4391;

    // 0x1411520d9: mov rsi, r8
    rsi = v4387;

    // 0x1411520f3: add r14, rdi
    r14 = v4439;

    // 0x141152103: mov rcx, r9
    rcx = v4391;

    // 0x14115211d: add rax, rdi
    rax = v4492;

    // 0x141152120: imul r14, r11
    r14 = v4451;

    // 0x141152145: mov rcx, r9
    rcx = v4391;

    // 0x14115216c: add rdx, rdi
    rdx = v4580;

    // 0x141152193: add rax, rcx
    rax = v4627;

    // 0x141152196: imul rdx, r11
    rdx = v4592;

    // 0x1411521bb: mov r9, qword ptr [rbp - 0x30]
    r9 = v3434;

    // 0x1411521bf: mov rcx, r9
    rcx = v4689;

    // 0x1411521d2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3458;

    // 0x1411521ea: add rsi, rdi
    rsi = v4723;

    // 0x1411521fa: mov rdi, r9
    rdi = v4689;

    // 0x141152214: add rax, rcx
    rax = v4772;

    // 0x141152232: imul rsi, r11
    rsi = v4735;

    // 0x141152250: mov rdx, rcx
    rdx = v4865;

    // 0x141152294: imul rsi, r12
    rsi = v4914;

    // 0x1411522af: imul rax, qword ptr [rbp - 0xe8]
    rax = t65;

    // 0x1411522c1: mov rbx, rax
    rbx = v4972;

    // 0x1411522c4: mov r10, rax
    r10 = v4972;

    // 0x1411522c7: xor rbx, rdi
    rbx = t66;

    // 0x1411522ca: imul rbx, rdi
    rbx = t67;

    // 0x1411522ce: mov rcx, rbx
    rcx = v4989;

    // 0x1411522d1: shr rcx, 0x3c
    rcx = t68;

    // 0x1411522d5: mov rax, rbx
    rax = v4989;

    // 0x1411522d8: shr rax, 0x20
    rax = t69;

    // 0x1411522dc: shr rax, cl
    rax = t70;

    // 0x1411522e9: mov r14, r10
    r14 = v4980;

    // 0x1411522ec: xor r14, r9
    r14 = t71;

    // 0x1411522ef: imul r14, r9
    r14 = t72;

    // 0x1411522f3: mov rcx, r14
    rcx = v5029;

    // 0x1411522f6: shr rcx, 0x3c
    rcx = t73;

    // 0x1411522fa: mov rsi, r14
    rsi = v5029;

    // 0x1411522fd: shr rsi, 0x20
    rsi = t74;

    // 0x141152301: shr rsi, cl
    rsi = t75;

    // 0x141152304: xor rax, rbx
    rax = t76;

    // 0x141152307: imul rax, rdi
    rax = t77;

    // 0x14115230b: xor rsi, r14
    rsi = t78;

    // 0x14115230e: imul rsi, r9
    rsi = t79;

    // 0x14115231c: mov rbx, r10
    rbx = v4980;

    // 0x14115231f: xor rbx, r9
    rbx = t80;

    // 0x141152322: imul rbx, r9
    rbx = t81;

    // 0x141152326: mov rcx, rbx
    rcx = v5091;

    // 0x141152329: shr rcx, 0x3c
    rcx = t82;

    // 0x14115232d: mov rdi, rbx
    rdi = v5091;

    // 0x141152330: shr rdi, 0x20
    rdi = t83;

    // 0x141152334: shr rdi, cl
    rdi = t84;

    // 0x141152337: xor rdi, rbx
    rdi = t85;

    // 0x14115233a: imul rdi, r9
    rdi = t86;

    // 0x14115233e: xor rdi, rax
    rdi = t87;

    // 0x14115234b: mov rbx, r10
    rbx = v4980;

    // 0x14115234e: mov r11, r10
    r11 = v4980;

    // 0x141152358: xor rbx, r9
    rbx = t88;

    // 0x14115235b: imul rbx, r9
    rbx = t89;

    // 0x14115235f: mov rcx, rbx
    rcx = v5162;

    // 0x141152362: shr rcx, 0x3c
    rcx = t90;

    // 0x141152366: mov r14, rbx
    r14 = v5162;

    // 0x141152369: shr r14, 0x20
    r14 = t91;

    // 0x14115236d: shr r14, cl
    r14 = t92;

    // 0x14115237a: xor rcx, rdi
    rcx = t93;

    // 0x14115237d: mov r10, rcx
    r10 = v5193;

    // 0x141152387: xor r14, rbx
    r14 = t94;

    // 0x14115238a: imul r14, r9
    r14 = t95;

    // 0x14115238e: xor r14, rax
    r14 = t96;

    // 0x14115239b: xor r9, r14
    r9 = t97;

    // 0x1411523a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4522;

    // 0x1411523ad: imul rdi, r12
    rdi = v5262;

    // 0x1411523b5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4661;

    // 0x1411523b9: imul rdi, r12
    rdi = v5279;

    // 0x1411523c1: imul rdx, r12
    rdx = v4873;

    // 0x1411523cc: xor rsi, rax
    rsi = t98;

    // 0x1411523e0: add r8, rsi
    r8 = t99;

    // 0x1411523e5: mov rcx, r9
    rcx = v5233;

    // 0x1411523e8: or rcx, r10
    rcx = t100;

    // 0x1411523eb: sete bl
    rbx = t101;

    // 0x1411523f8: mov r14, r11
    r14 = v5142;

    // 0x1411523fb: xor r14, r9
    r14 = t102;

    // 0x1411523fe: imul r14, r9
    r14 = t103;

    // 0x141152402: mov rcx, r14
    rcx = v5368;

    // 0x141152405: shr rcx, 0x3c
    rcx = t104;

    // 0x141152409: mov r15, r14
    r15 = v5368;

    // 0x14115240c: shr r15, 0x20
    r15 = t105;

    // 0x141152410: shr r15, cl
    r15 = t106;

    // 0x141152413: xor r15, r14
    r15 = t107;

    // 0x141152416: imul r15, r9
    r15 = t108;

    // 0x14115241a: xor r15, rax
    r15 = t109;

    // 0x141152427: xor rax, r15
    rax = t110;

    // 0x141152436: sete dl
    rdx = t111;

    // 0x141152439: and edx, ebx
    rdx = t112;

    // 0x141152449: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t113;

    // 0x14115245b: mov rax, rcx
    rax = v5460;

    // 0x14115245e: mov rsi, rcx
    rsi = v5460;

    // 0x141152461: xor rax, r14
    rax = t114;

    // 0x141152464: imul rax, r14
    rax = t115;

    // 0x141152468: mov rcx, rax
    rcx = v5477;

    // 0x14115246b: shr rcx, 0x3c
    rcx = t116;

    // 0x14115246f: mov rbx, rax
    rbx = v5477;

    // 0x141152472: shr rbx, 0x20
    rbx = t117;

    // 0x141152476: shr rbx, cl
    rbx = t118;

    // 0x141152479: xor rbx, rax
    rbx = t119;

    // 0x141152486: mov r15, rsi
    r15 = v5468;

    // 0x141152489: xor r15, r9
    r15 = t120;

    // 0x14115248c: imul r15, r9
    r15 = t121;

    // 0x141152490: mov rcx, r15
    rcx = v5524;

    // 0x141152493: shr rcx, 0x3c
    rcx = t122;

    // 0x141152497: mov rax, r15
    rax = v5524;

    // 0x14115249a: shr rax, 0x20
    rax = t123;

    // 0x14115249e: shr rax, cl
    rax = t124;

    // 0x1411524a1: imul rbx, r14
    rbx = t125;

    // 0x1411524a5: xor rax, r15
    rax = t126;

    // 0x1411524a8: imul rax, r9
    rax = t127;

    // 0x1411524ac: xor rbx, rax
    rbx = t128;

    // 0x1411524b9: mov r14, rsi
    r14 = v5468;

    // 0x1411524bc: xor r14, r9
    r14 = t129;

    // 0x1411524bf: imul r14, r9
    r14 = t130;

    // 0x1411524c3: mov rcx, r14
    rcx = v5586;

    // 0x1411524c6: shr rcx, 0x3c
    rcx = t131;

    // 0x1411524ca: mov r15, r14
    r15 = v5586;

    // 0x1411524cd: shr r15, 0x20
    r15 = t132;

    // 0x1411524d1: shr r15, cl
    r15 = t133;

    // 0x1411524de: xor rcx, rbx
    rcx = t134;

    // 0x1411524e1: mov rdi, rcx
    rdi = v5617;

    // 0x1411524eb: xor r15, r14
    r15 = t135;

    // 0x1411524ee: imul r15, r9
    r15 = t136;

    // 0x1411524f2: xor r15, rax
    r15 = t137;

    // 0x1411524ff: xor rcx, r15
    rcx = t138;

    // 0x141152509: imul r8, rdx
    r8 = t139;

    // 0x14115250f: or rcx, rdi
    rcx = t140;

    // 0x141152512: sete bl
    rbx = t141;

    // 0x14115251f: mov r14, rsi
    r14 = v5468;

    // 0x141152529: xor r14, r9
    r14 = t142;

    // 0x14115252c: imul r14, r9
    r14 = t143;

    // 0x141152530: mov rcx, r14
    rcx = v5717;

    // 0x141152533: shr rcx, 0x3c
    rcx = t144;

    // 0x141152537: mov r15, r14
    r15 = v5717;

    // 0x14115253a: shr r15, 0x20
    r15 = t145;

    // 0x14115253e: shr r15, cl
    r15 = t146;

    // 0x141152541: xor r15, r14
    r15 = t147;

    // 0x141152544: imul r15, r9
    r15 = t148;

    // 0x141152548: xor r15, rax
    r15 = t149;

    // 0x141152555: xor rcx, r15
    rcx = t150;

    // 0x141152564: sete dil
    rdi = t151;

    // 0x141152568: and edi, ebx
    rdi = t152;

    // 0x141152578: mov rbx, rsi
    rbx = v5468;

    // 0x14115257b: xor rbx, r9
    rbx = t153;

    // 0x14115257e: imul rbx, r9
    rbx = t154;

    // 0x141152582: mov rcx, rbx
    rcx = v5818;

    // 0x141152585: shr rcx, 0x3c
    rcx = t155;

    // 0x141152589: mov r14, rbx
    r14 = v5818;

    // 0x14115258c: shr r14, 0x20
    r14 = t156;

    // 0x141152590: shr r14, cl
    r14 = t157;

    // 0x141152593: xor r14, rbx
    r14 = t158;

    // 0x141152596: imul r14, r9
    r14 = t159;

    // 0x14115259a: xor r14, rax
    r14 = t160;

    // 0x14115259d: sub r14, r8
    r14 = t161;

    // 0x1411525aa: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3754;

    // 0x1411525b1: mov r15, rdx
    r15 = v5875;

    // 0x1411525b4: xor r15, r9
    r15 = v5873;

    // 0x1411525bb: mov rcx, r15
    rcx = v5886;

    // 0x1411525c2: mov rbx, r15
    rbx = v5886;

    // 0x1411525d6: add r12, r14
    r12 = t162;

    // 0x1411525ea: mov r14, rdx
    r14 = v5875;

    // 0x1411525ed: xor r14, r9
    r14 = v5936;

    // 0x1411525f4: mov rcx, r14
    rcx = v5947;

    // 0x1411525fb: mov r15, r14
    r15 = v5947;

    // 0x14115260c: imul r12, rdi
    r12 = t163;

    // 0x141152633: mov rax, rdx
    rax = v5875;

    // 0x141152636: mov rdi, rdx
    rdi = v5875;

    // 0x141152639: xor rax, r9
    rax = v6027;

    // 0x141152640: mov rcx, rax
    rcx = v6040;

    // 0x141152647: mov r15, rax
    r15 = v6040;

    // 0x141152651: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3926;

    // 0x141152655: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4198;

    // 0x141152659: add rcx, rdx
    rcx = t164;

    // 0x14115265c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4233;

    // 0x141152663: mov esi, dword ptr [rbp - 0x78]
    rsi = t64;

    // 0x14115268a: mov r9, rdi
    r9 = v6031;

    // 0x14115268d: xor r9, rdx
    r9 = v6119;

    // 0x141152694: mov rcx, r9
    rcx = v6130;

    // 0x14115269b: mov r15, r9
    r15 = v6130;

    // 0x1411526d7: mov r11, qword ptr [rbp - 0x60]
    r11 = v2969;

    // 0x1411526db: mov rdx, r11
    rdx = v6222;

    // 0x1411526de: xor rdx, rax
    rdx = t165;

    // 0x1411526e1: imul rdx, rax
    rdx = t166;

    // 0x1411526e5: mov rcx, rdx
    rcx = v6233;

    // 0x1411526e8: shr rcx, 0x3c
    rcx = t167;

    // 0x1411526ec: mov r9, rdx
    r9 = v6233;

    // 0x1411526ef: shr r9, 0x20
    r9 = t168;

    // 0x1411526f3: shr r9, cl
    r9 = t169;

    // 0x1411526f6: add r12, r8
    r12 = t170;

    // 0x1411526f9: xor r9, rdx
    r9 = t171;

    // 0x1411526fc: imul r9, rax
    r9 = t172;

    // 0x14115270a: mov rdi, r11
    rdi = v6222;

    // 0x14115270d: xor rdi, rax
    rdi = t173;

    // 0x141152710: imul rdi, rax
    rdi = t174;

    // 0x141152714: mov rcx, rdi
    rcx = v6292;

    // 0x141152717: shr rcx, 0x3c
    rcx = t175;

    // 0x14115271b: mov rdx, rdi
    rdx = v6292;

    // 0x14115271e: shr rdx, 0x20
    rdx = t176;

    // 0x141152722: shr rdx, cl
    rdx = t177;

    // 0x141152725: xor rdx, rdi
    rdx = t178;

    // 0x141152728: imul rdx, rax
    rdx = t179;

    // 0x14115272c: xor r9, rdx
    r9 = t180;

    // 0x141152739: xor rdi, r9
    rdi = t181;

    // 0x141152746: mov rbx, r11
    rbx = v6222;

    // 0x141152749: xor rbx, rax
    rbx = t182;

    // 0x14115274c: imul rbx, rax
    rbx = t183;

    // 0x141152750: mov rcx, rbx
    rcx = v6359;

    // 0x141152753: shr rcx, 0x3c
    rcx = t184;

    // 0x141152757: mov r9, rbx
    r9 = v6359;

    // 0x14115275a: shr r9, 0x20
    r9 = t185;

    // 0x14115275e: shr r9, cl
    r9 = t186;

    // 0x141152761: xor r9, rbx
    r9 = t187;

    // 0x141152764: imul r9, rax
    r9 = t188;

    // 0x141152768: xor r9, rdx
    r9 = t189;

    // 0x141152775: mov rbx, r11
    rbx = v6222;

    // 0x141152778: xor rbx, rax
    rbx = t190;

    // 0x14115277b: imul rbx, rax
    rbx = t191;

    // 0x14115277f: mov rcx, rbx
    rcx = v6417;

    // 0x141152782: shr rcx, 0x3c
    rcx = t192;

    // 0x141152786: mov r14, rbx
    r14 = v6417;

    // 0x141152789: shr r14, 0x20
    r14 = t193;

    // 0x14115278d: shr r14, cl
    r14 = t194;

    // 0x14115279a: xor rcx, r9
    rcx = t195;

    // 0x14115279d: or rcx, rdi
    rcx = t196;

    // 0x1411527a0: xor r14, rbx
    r14 = t197;

    // 0x1411527a3: imul r14, rax
    r14 = t198;

    // 0x1411527a7: xor r14, rdx
    r14 = t199;

    // 0x1411527b4: xor rax, r14
    rax = t200;

    // 0x1411527b7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2951;

    // 0x1411527cc: sub rbx, r12
    rbx = t201;

    // 0x1411527cf: imul rbx, r15
    rbx = v6511;

    // 0x1411527d3: mov r13, qword ptr [rbp - 0x38]
    r13 = v3510;

    // 0x1411527e2: lea r9, [r12 + rbx]
    r9 = t202;

    // 0x1411527f0: sub r14, r9
    r14 = t203;

    // 0x1411527f7: mov r10, qword ptr [rbp - 0x80]
    r10 = v3738;

    // 0x141152805: add r9, r14
    r9 = v6545;

    // 0x141152812: sub rdi, r9
    rdi = t204;

    // 0x14115281d: imul rdi, rsi
    rdi = v6582;

    // 0x141152824: or rax, rcx
    rax = t205;

    // 0x141152827: mov rax, qword ptr [rbp - 0x10]
    rax = v5264;

    // 0x14115282b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4794;

    // 0x14115283a: sete r15b
    r15 = t206;

    // 0x141152848: xor r11, rsi
    r11 = t207;

    // 0x14115284b: imul r11, rsi
    r11 = t208;

    // 0x14115284f: mov rcx, r11
    rcx = v6649;

    // 0x141152852: shr rcx, 0x3c
    rcx = t209;

    // 0x141152856: mov r8, r11
    r8 = v6649;

    // 0x141152859: shr r8, 0x20
    r8 = t210;

    // 0x14115285d: shr r8, cl
    r8 = t211;

    // 0x141152860: xor r8, r11
    r8 = t212;

    // 0x141152863: imul r8, rsi
    r8 = t213;

    // 0x141152867: xor r8, rdx
    r8 = t214;

    // 0x141152871: sub r8, r12
    r8 = t215;

    // 0x141152874: sub r8, rbx
    r8 = t216;

    // 0x141152877: sub r8, r14
    r8 = v6715;

    // 0x14115287a: sub r8, rdi
    r8 = t217;

    // 0x141152887: add rcx, r8
    rcx = t218;

    // 0x14115288a: add rdi, r9
    rdi = t219;

    // 0x14115288d: and r15d, r10d
    r15 = t220;

    // 0x141152890: imul rcx, r15
    rcx = t221;

    // 0x141152894: add rdi, rcx
    rdi = t222;

    // 0x1411528a8: sub rax, rdi
    rax = t223;

    // 0x1411528ab: add rdi, qword ptr [rbp - 0x108]
    rdi = t224;

    // 0x1411528b6: add rax, rdi
    rax = v6796;

    // 0x1411528c7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3985;

    // 0x1411528ce: imul rax, rsi
    rax = t225;

    // 0x1411528dc: mov r10, qword ptr [rbp - 0x110]
    r10 = v4980;

    // 0x1411528e3: mov r9, r10
    r9 = v6837;

    // 0x1411528e6: xor r9, rdx
    r9 = t226;

    // 0x1411528e9: imul r9, rdx
    r9 = t227;

    // 0x1411528ed: mov rcx, r9
    rcx = v6848;

    // 0x1411528f0: shr rcx, 0x3c
    rcx = t228;

    // 0x1411528f4: mov r8, r9
    r8 = v6848;

    // 0x1411528f7: shr r8, 0x20
    r8 = t229;

    // 0x1411528fb: shr r8, cl
    r8 = t230;

    // 0x141152908: imul rdi, rsi
    rdi = t231;

    // 0x141152916: xor r10, rsi
    r10 = t232;

    // 0x141152919: imul r10, rsi
    r10 = t233;

    // 0x14115291d: mov rcx, r10
    rcx = v6892;

    // 0x141152920: shr rcx, 0x3c
    rcx = t234;

    // 0x141152924: mov rbx, r10
    rbx = v6892;

    // 0x141152927: shr rbx, 0x20
    rbx = t235;

    // 0x14115292b: shr rbx, cl
    rbx = t236;

    // 0x14115292e: xor r8, r9
    r8 = t237;

    // 0x141152931: imul r8, rdx
    r8 = t238;

    // 0x141152935: xor rbx, r10
    rbx = t239;

    // 0x141152938: imul rbx, rsi
    rbx = t240;

    // 0x14115293c: xor rbx, r8
    rbx = t241;

    // 0x141152949: xor rcx, rbx
    rcx = t242;

    // 0x14115294c: add rcx, qword ptr [rbp - 0x50]
    rcx = t243;

    // 0x14115295a: imul rdx, rcx
    rdx = t244;

    // 0x141152968: add r13, rdi
    r13 = t245;

    // 0x14115296b: add r13, rdx
    r13 = t246;

    // 0x14115296e: imul r13, qword ptr [rbp - 0x68]
    r13 = t247;

    // 0x141152973: sub rdi, r13
    rdi = t248;

    // 0x141152976: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3952;

    // 0x14115297d: add rbx, rdi
    rbx = t249;

    // 0x141152980: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2844;

    // 0x141152990: mov r9, qword ptr [rbp - 0x10]
    r9 = v6625;

    // 0x141152994: mov rsi, r9
    rsi = v7032;

    // 0x14115299a: add rsi, rdi
    rsi = v6995;

    // 0x1411529a7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1411529ab: imul rdx, rcx
    rdx = t250;

    // 0x1411529af: lea r8, [rdi + rcx]
    r8 = t251;

    // 0x1411529bf: add r9, rdi
    r9 = v6995;

    // 0x1411529c2: add rdx, rdi
    rdx = t252;

    // 0x1411529c5: mov rdi, rbx
    rdi = v7005;

    // 0x1411529c8: imul rdi, qword ptr [rbp - 0x58]
    rdi = t253;

    // 0x1411529cd: sub rsi, rdi
    rsi = t254;

    // 0x1411529d0: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7107;

    // 0x1411529d5: sub r8, rdi
    r8 = t255;

    // 0x1411529d8: sub r8, rsi
    r8 = t256;

    // 0x1411529db: mov rcx, r8
    rcx = v7127;

    // 0x1411529de: mov r12, qword ptr [rbp - 0x48]
    r12 = v6532;

    // 0x1411529e6: sub r9, rdi
    r9 = t257;

    // 0x1411529e9: sub r9, rsi
    r9 = t258;

    // 0x1411529ec: sub r9, rcx
    r9 = v7151;

    // 0x1411529ef: mov r10, qword ptr [rbp - 0x28]
    r10 = v6590;

    // 0x1411529f3: imul r9, r10
    r9 = v7159;

    // 0x1411529f7: sub rdx, rdi
    rdx = t259;

    // 0x1411529fa: sub rdx, rsi
    rdx = t260;

    // 0x1411529fd: sub rdx, rcx
    rdx = v7181;

    // 0x141152a00: add rcx, r9
    rcx = v7169;

    // 0x141152a03: sub rdx, r9
    rdx = t261;

    // 0x141152a06: add r13, rax
    r13 = t262;

    // 0x141152a09: add r13, rdi
    r13 = t263;

    // 0x141152a0c: add r13, rsi
    r13 = t264;

    // 0x141152a0f: sub r8, rcx
    r8 = t265;

    // 0x141152a12: add r13, rcx
    r13 = t266;

    // 0x141152a15: imul r8, r15
    r8 = t267;

    // 0x141152a19: sub rdx, r8
    rdx = t268;

    // 0x141152a1c: add r13, r8
    r13 = t269;

    // 0x141152a23: add r13, rdx
    r13 = v7265;

    // 0x141152a2d: mov r8, r11
    r8 = v7013;

    // 0x141152a38: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2818;

    // 0x141152a3f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3034;

    // 0x141152a46: sub rsi, rdi
    rsi = t270;

    // 0x141152a49: mov rcx, r15
    rcx = v6758;

    // 0x141152a53: or rcx, r14
    rcx = v7321;

    // 0x141152a56: mov r11, rcx
    r11 = v7334;

    // 0x141152a59: mov rcx, r12
    rcx = v7137;

    // 0x141152a5c: or rcx, qword ptr [rbp - 0x100]
    rcx = v2872;

    // 0x141152a6d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6014;

    // 0x141152a74: mov rbx, r9
    rbx = v7371;

    // 0x141152a7b: or rbx, rcx
    rbx = v7345;

    // 0x141152a86: or rax, r11
    rax = v7341;

    // 0x141152a8d: imul rax, rsi
    rax = t271;

    // 0x141152a91: add rax, rdi
    rax = t272;

    // 0x141152ab5: mov rax, r15
    rax = v6758;

    // 0x141152ab8: mov r13, r10
    r13 = v7167;

    // 0x141152abb: or rax, r10
    rax = t273;

    // 0x141152abe: or rcx, rax
    rcx = v7478;

    // 0x141152ac1: or rcx, r9
    rcx = v7485;

    // 0x141152ac4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2831;

    // 0x141152acf: imul rcx, rdi
    rcx = t274;

    // 0x141152ae4: sub rdi, rcx
    rdi = t275;

    // 0x141152ae7: add rcx, rdx
    rcx = t276;

    // 0x141152af4: add rdx, rcx
    rdx = t277;

    // 0x141152aff: add rdx, rdi
    rdx = v7539;

    // 0x141152b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2934;

    // 0x141152b0d: sub rcx, qword ptr [rbp - 0x170]
    rcx = t278;

    // 0x141152b1e: add rcx, rdx
    rcx = t279;

    // 0x141152b21: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4094;

    // 0x141152b2c: mov r10, rbx
    r10 = v7391;

    // 0x141152b2f: mov r15, rbx
    r15 = v7391;

    // 0x141152b36: add rdx, qword ptr [rbp - 0xc0]
    rdx = v7603;

    // 0x141152b3d: sub rdx, r15
    rdx = v7619;

    // 0x141152b40: sub rcx, r15
    rcx = v7593;

    // 0x141152b43: add r15, qword ptr [rbp - 0x188]
    r15 = v4150;

    // 0x141152b4a: imul rdx, r13
    rdx = v7627;

    // 0x141152b4e: sub rcx, rdx
    rcx = t280;

    // 0x141152b54: imul rcx, r11
    rcx = t281;

    // 0x141152b58: add r15, rcx
    r15 = v7671;

    // 0x141152b5b: or r14, r12
    r14 = v7137;

    // 0x141152b5e: or r14, rax
    r14 = v7478;

    // 0x141152b65: mov rax, qword ptr [rbp - 0x130]
    rax = v5417;

    // 0x141152b6c: or rax, qword ptr [rbp - 0x138]
    rax = t282;

    // 0x141152b75: or rax, qword ptr [rbp - 0x140]
    rax = t283;

    // 0x141152b7c: setne dl
    rdx = t284;

    // 0x141152b7f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5766;

    // 0x141152b86: or rcx, qword ptr [rbp - 0x120]
    rcx = t285;

    // 0x141152b8f: or rcx, qword ptr [rbp - 0x128]
    rcx = t286;

    // 0x141152b96: setne al
    rax = t287;

    // 0x141152b99: and edx, eax
    rdx = t288;

    // 0x141152b9b: or rdx, r14
    rdx = t289;

    // 0x141152b9e: or rdx, qword ptr [rbp - 0x18]
    rdx = t290;

    // 0x141152bb0: imul rax, rdx
    rax = t291;

    // 0x141152bbe: add rcx, rax
    rcx = t292;

    // 0x141152bc1: imul rcx, qword ptr [rbp - 0x60]
    rcx = t293;

    // 0x141152bca: mov r9, qword ptr [rbp - 0x10]
    r9 = v6625;

    // 0x141152bce: mov rax, r9
    rax = v7822;

    // 0x141152bec: and rsi, r8
    rsi = v7846;

    // 0x141152c02: mov rax, qword ptr [rbp - 0x20]
    rax = v5281;

    // 0x141152c06: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4813;

    // 0x141152c1b: or rdi, r8
    rdi = v7880;

    // 0x141152c1e: mov r8, r9
    r8 = v7822;

    // 0x141152c24: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3073;

    // 0x141152c2b: or eax, ecx
    rax = t294;

    // 0x141152c2d: add r9d, ecx
    r9 = t295;

    // 0x141152c30: mov ebx, r9d
    rbx = t295;

    // 0x141152c36: mov rax, qword ptr [rbp - 0xc8]
    rax = v2995;

    // 0x141152c3d: sub rax, rdi
    rax = v7975;

    // 0x141152c5c: and ebx, esi
    rbx = t296;

    // 0x141152c61: mov rdx, rcx
    rdx = v7946;

    // 0x141152c64: mov r11, rcx
    r11 = v7946;

    // 0x141152c67: shr rdx, 0x1e
    rdx = t297;

    // 0x141152c6b: mov r10, r8
    r10 = v7942;

    // 0x141152c6e: mov r12, r8
    r12 = v7942;

    // 0x141152c7b: lea r8d, [r10 + rdx]
    r8 = t298;

    // 0x141152c7f: or r10d, edx
    r10 = t299;

    // 0x141152c86: seta cl
    rcx = t300;

    // 0x141152c8e: seta al
    rax = t301;

    // 0x141152c91: add r8d, ecx
    r8 = t302;

    // 0x141152c94: mov ebx, r8d
    rbx = t302;

    // 0x141152c97: and ebx, esi
    rbx = t303;

    // 0x141152c99: sub r8d, r10d
    r8 = t304;

    // 0x141152c9c: sub r8d, eax
    r8 = t305;

    // 0x141152c9f: and esi, r8d
    rsi = t306;

    // 0x141152ca2: shl r8, 0x1e
    r8 = t307;

    // 0x141152ca6: or r9, r8
    r9 = v8158;

    // 0x141152cb1: mov r8, r11
    r8 = v8039;

    // 0x141152cb4: shr r8, 0x3c
    r8 = t308;

    // 0x141152cbb: or r11b, r8b
    r11 = t309;

    // 0x141152cc5: mov r13, qword ptr [rbp - 0x178]
    r13 = v4836;

    // 0x141152ccc: mov r12, qword ptr [rbp - 0x160]
    r12 = v4944;

    // 0x141152cd3: mov r14, qword ptr [rbp - 0x150]
    r14 = v5296;

    // 0x141152cde: add edx, ecx
    rdx = t310;

    // 0x141152ce6: sete dl
    rdx = t311;

    // 0x141152ce9: and cl, dl
    rcx = t312;

    // 0x141152ceb: or cl, byte ptr [rbp - 1]
    rcx = t313;

    // 0x141152cf0: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x141152cf7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6808;

    // 0x141152cff: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7277;

    // 0x141152d0b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7436;

    // 0x141152d17: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7562;

    // 0x141152d28: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7807;

    // 0x141152d34: seta dl
    rdx = t314;

    // 0x141152d37: add r10d, eax
    r10 = t315;

    // 0x141152d3a: neg r10d
    r10 = t316;

    // 0x141152d44: sete bl
    rbx = t317;

    // 0x141152d47: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8172;

    // 0x141152d4b: add sil, r8b
    rsi = t309;

    // 0x141152d4e: add sil, cl
    rsi = t318;

    // 0x141152d51: and al, bl
    rax = t319;

    // 0x141152d53: or al, dl
    rax = t320;

    // 0x141152d55: add al, r11b
    rax = t321;

    // 0x141152d58: sub sil, al
    rsi = t322;

    // 0x141152d65: and rax, r9
    rax = t323;

    // 0x141152d68: movzx ecx, sil
    rcx = t324;

    // 0x141152d6c: shl rcx, 0x3c
    rcx = t325;

    // 0x141152d70: sub rax, rdi
    rax = v8434;

    // 0x141152d73: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7996;

    // 0x141152d7a: sub rax, rsi
    rax = v8452;

    // 0x141152d7d: add rax, rcx
    rax = t326;

    // 0x141152d84: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7977;

    // 0x141152d8b: sub rdx, rsi
    rdx = v8480;

    // 0x141152d8e: imul rax, qword ptr [rbp - 0x28]
    rax = v8470;

    // 0x141152d93: add rcx, rax
    rcx = v8490;

    // 0x141152d96: sub rdx, rax
    rdx = t327;

    // 0x141152d99: imul rdx, qword ptr [rbp - 0x40]
    rdx = t328;

    // 0x141152d9e: add rdx, rcx
    rdx = t329;

    // 0x141152db3: add r11, qword ptr [rbp - 0x190]
    r11 = t330;

    // 0x141152dba: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5440;

    // 0x141152dbe: imul r11, rdi
    r11 = t331;

    // 0x141152dcc: imul rax, rdi
    rax = t332;

    // 0x141152dda: imul rcx, rdi
    rcx = t333;

    // 0x141152dde: mov r13, qword ptr [rbp - 0x58]
    r13 = v5789;

    // 0x141152de2: or rdi, r13
    rdi = t334;

    // 0x141152de5: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3086;

    // 0x141152df6: imul rbx, r14
    rbx = t335;

    // 0x141152e04: add rbx, rsi
    rbx = t336;

    // 0x141152e07: imul rbx, rdi
    rbx = t337;

    // 0x141152e0b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3008;

    // 0x141152e32: add r8, r10
    r8 = v8592;

    // 0x141152e3f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2844;

    // 0x141152e49: sub rdi, r10
    rdi = v8622;

    // 0x141152e59: add r10, r9
    r10 = v8639;

    // 0x141152e5c: mov r15, qword ptr [rbp - 0x18]
    r15 = v6491;

    // 0x141152e60: imul r10, r15
    r10 = v8647;

    // 0x141152e64: add r8, r10
    r8 = v8657;

    // 0x141152e6a: mov r10, qword ptr [rbp - 0x50]
    r10 = v7690;

    // 0x141152e6e: imul r9, r10
    r9 = t338;

    // 0x141152e72: add r9, r8
    r9 = t339;

    // 0x141152e7d: or r10, qword ptr [rbp - 0x100]
    r10 = v8677;

    // 0x141152e84: or r10, qword ptr [rbp - 0x30]
    r10 = v8702;

    // 0x141152e88: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3021;

    // 0x141152e8f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3754;

    // 0x141152e96: sub rdi, r8
    rdi = v8716;

    // 0x141152e99: imul rdi, r10
    rdi = t340;

    // 0x141152e9d: add rdi, r8
    rdi = v8728;

    // 0x141152eb2: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t341;

    // 0x141152eba: mov r8, qword ptr [rbp - 0x70]
    r8 = v7773;

    // 0x141152ebe: imul rdi, r8
    rdi = t342;

    // 0x141152ec2: add rdi, qword ptr [rbp - 0x168]
    rdi = t343;

    // 0x141152edb: imul rdi, r8
    rdi = t344;

    // 0x141152ee9: add r8, rdi
    r8 = t345;

    // 0x141152eec: imul r8, qword ptr [rbp - 0x1a8]
    r8 = t346;

    // 0x141152f09: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3073;

    // 0x141152f10: sub rdx, rdi
    rdx = t347;

    // 0x141152f1d: add r8, rdx
    r8 = t348;

    // 0x141152f20: imul r8, r10
    r8 = t349;

    // 0x141152f31: add r9, r8
    r9 = t350;

    // 0x141152f3c: mov r8, r14
    r8 = v8570;

    // 0x141152f3f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7907;

    // 0x141152f43: sub rdx, r14
    rdx = t351;

    // 0x141152f46: mov r9, rbx
    r9 = v8588;

    // 0x141152f49: sub rdx, rbx
    rdx = t352;

    // 0x141152f4c: add rdx, rsi
    rdx = t353;

    // 0x141152f4f: mov rdi, rdx
    rdi = v8897;

    // 0x141152f52: imul rdi, r15
    rdi = v8905;

    // 0x141152f56: mov r14, r15
    r14 = v8655;

    // 0x141152f59: add r9, rdi
    r9 = t354;

    // 0x141152f5c: sub rdx, rdi
    rdx = t355;

    // 0x141152f5f: sub rsi, r9
    rsi = t356;

    // 0x141152f62: mov rdi, rsi
    rdi = v8929;

    // 0x141152f65: mov r10, qword ptr [rbp - 0x48]
    r10 = v6532;

    // 0x141152f6d: sub rdx, rdi
    rdx = v8921;

    // 0x141152f70: mov r15, qword ptr [rbp - 0x28]
    r15 = v6590;

    // 0x141152f74: imul rdx, r15
    rdx = v8945;

    // 0x141152f78: sub rsi, rdi
    rsi = v8929;

    // 0x141152f7b: sub rsi, rdx
    rsi = t357;

    // 0x141152f7e: imul rsi, qword ptr [rbp - 0x40]
    rsi = t358;

    // 0x141152f83: add r9, r8
    r9 = t359;

    // 0x141152f86: add r9, rdi
    r9 = v8979;

    // 0x141152f89: add r9, rdx
    r9 = t360;

    // 0x141152f96: add rdi, r9
    rdi = t361;

    // 0x141152f99: add rdi, rsi
    rdi = t362;

    // 0x141152fae: sub rsi, r11
    rsi = t363;

    // 0x141152fb5: mov r8, r10
    r8 = v8939;

    // 0x141152fb8: add rsi, r11
    rsi = v8545;

    // 0x141152fbb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6689;

    // 0x141152fc2: sub rdi, rsi
    rdi = t364;

    // 0x141152fcf: add rdx, rdi
    rdx = t365;

    // 0x141152fd2: mov r10, qword ptr [rbp - 0x88]
    r10 = v6758;

    // 0x141152fd9: imul rdx, r10
    rdx = t366;

    // 0x141152fdd: add rdx, rsi
    rdx = t367;

    // 0x141152fea: sub rsi, rdx
    rsi = t368;

    // 0x141152fed: add rdx, qword ptr [rbp - 0x108]
    rdx = t369;

    // 0x141152ffe: add rdi, rdx
    rdi = t370;

    // 0x141153001: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6784;

    // 0x141153009: add rdi, rsi
    rdi = v9110;

    // 0x14115301e: add rdx, rcx
    rdx = t371;

    // 0x141153021: imul rdx, r13
    rdx = t372;

    // 0x141153025: sub rcx, rdx
    rcx = t373;

    // 0x141153032: add rsi, rcx
    rsi = t374;

    // 0x141153035: imul rsi, r14
    rsi = v9167;

    // 0x141153039: sub rcx, rsi
    rcx = t375;

    // 0x141153046: add rdi, rcx
    rdi = t376;

    // 0x14115304d: sub rcx, rdi
    rcx = v9179;

    // 0x14115305a: add r8, rcx
    r8 = t377;

    // 0x14115305d: imul r8, r15
    r8 = v9211;

    // 0x141153061: sub rcx, r8
    rcx = t378;

    // 0x14115306e: add r9, rcx
    r9 = t379;

    // 0x141153071: imul r9, r10
    r9 = t380;

    // 0x141153075: sub rcx, r9
    rcx = t381;

    // 0x141153082: add r10, rcx
    r10 = t382;

    // 0x141153089: add rax, qword ptr [rbp - 0xd8]
    rax = t383;

    // 0x141153090: add rax, rdx
    rax = t384;

    // 0x141153093: add rax, rsi
    rax = t385;

    // 0x141153096: add rax, rdi
    rax = v9283;

    // 0x141153099: add rax, r8
    rax = t386;

    // 0x14115309c: add rax, r9
    rax = t387;

    // 0x14115309f: add rax, r10
    rax = v9307;

    // 0x1411530a2: add rax, qword ptr [rbp - 0x38]
    rax = t388;

    // 0x1411530b0: add rcx, rax
    rcx = t389;

    // 0x1411530ba: pop rbp
    rbp = v2057;

    // 0x14040ab40: mov rsp, r12
    rsp = v8277;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8292;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8305;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8318;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7675;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8342;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8514;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8683;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8732;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8763;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8798;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8856;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9013;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9373;

    // 0x14014ff7b: mov rax, rcx
    rax = v9367;

    // 0x14014ff88: mov r10, rsi
    r10 = v9501;

    // 0x14014ff8b: imul r10, r8
    r10 = t390;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9509;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t391;

    // 0x14014ff96: mov rcx, r10
    rcx = v9509;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t392;

    // 0x14014ff9d: shr rbx, cl
    rbx = t393;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9423;

    // 0x14014ffa3: xor rbx, r10
    rbx = t394;

    // 0x14014ffa6: imul rbx, r8
    rbx = t395;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t396;

    // 0x14014ffad: shl rax, 0x30
    rax = t397;

    // 0x14014ffb1: or rax, r9
    rax = t398;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t399;

    // 0x14014ffc9: neg rcx
    rcx = t400;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t401;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t402;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t403;

    // 0x14014fff8: imul rdx, rbx
    rdx = t404;

    // 0x140150003: sub r9, rdx
    r9 = t405;

    // 0x140150006: mov rdx, rax
    rdx = v9565;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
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

    // 0x140452225: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ebaae7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ebaaf8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141151bc2: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141151bd1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x2e;
    *(uint8_t*)0x7fff001fed2e = 0x3d;
    *(uint8_t*)0x7fff001fed2d = 0xb;
    *(uint8_t*)0x7fff001fed2c = 0x2d;
    *(uint8_t*)0x7fff001fed2b = 0xdf;
    *(uint8_t*)0x7fff001fed2a = 0xc2;
    *(uint8_t*)0x7fff001fed29 = 0x82;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x141151bdd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141151be6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141151bf2: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x141151c1a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa18a7a421c964c5f;

    // 0x141151c21: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2872;

    // 0x141151c34: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa18a7a421c964c60;

    // 0x141151c62: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v2934;

    // 0x141151c7b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t511;
    *(uint8_t*)0x7fff001fedd6 = t512;
    *(uint8_t*)0x7fff001fedd5 = t513;
    *(uint8_t*)0x7fff001fedd4 = t514;
    *(uint8_t*)0x7fff001fedd3 = t515;
    *(uint8_t*)0x7fff001fedd2 = t516;
    *(uint8_t*)0x7fff001fedd1 = t517;
    *(uint64_t*)0x7fff001fedd0 = v2969;

    // 0x141151c87: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2982;

    // 0x141151c96: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t518;
    *(uint8_t*)0x7fff001fed6e = t519;
    *(uint8_t*)0x7fff001fed6d = t520;
    *(uint8_t*)0x7fff001fed6c = t521;
    *(uint8_t*)0x7fff001fed6b = t522;
    *(uint8_t*)0x7fff001fed6a = t523;
    *(uint8_t*)0x7fff001fed69 = t524;
    *(uint64_t*)0x7fff001fed68 = v2995;

    // 0x141151ca5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x141151cb4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t525;
    *(uint8_t*)0x7fff001fec96 = t526;
    *(uint8_t*)0x7fff001fec95 = t527;
    *(uint8_t*)0x7fff001fec94 = t528;
    *(uint8_t*)0x7fff001fec93 = t529;
    *(uint8_t*)0x7fff001fec92 = t530;
    *(uint8_t*)0x7fff001fec91 = t531;
    *(uint64_t*)0x7fff001fec90 = v3021;

    // 0x141151cc3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x141151cd2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t539;
    *(uint8_t*)0x7fff001fed3e = t540;
    *(uint8_t*)0x7fff001fed3d = t541;
    *(uint8_t*)0x7fff001fed3c = t542;
    *(uint8_t*)0x7fff001fed3b = t543;
    *(uint8_t*)0x7fff001fed3a = t544;
    *(uint8_t*)0x7fff001fed39 = t545;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x141151ce1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t546;
    *(uint8_t*)0x7fff001fec8e = t547;
    *(uint8_t*)0x7fff001fec8d = t548;
    *(uint8_t*)0x7fff001fec8c = t549;
    *(uint8_t*)0x7fff001fec8b = t550;
    *(uint8_t*)0x7fff001fec8a = t551;
    *(uint8_t*)0x7fff001fec89 = t552;
    *(uint64_t*)0x7fff001fec88 = v3060;

    // 0x141151cf0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t553;
    *(uint8_t*)0x7fff001fed56 = t554;
    *(uint8_t*)0x7fff001fed55 = t555;
    *(uint8_t*)0x7fff001fed54 = t556;
    *(uint8_t*)0x7fff001fed53 = t557;
    *(uint8_t*)0x7fff001fed52 = t558;
    *(uint8_t*)0x7fff001fed51 = t559;
    *(uint64_t*)0x7fff001fed50 = v3073;

    // 0x141151cff: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v3086;

    // 0x141151d22: mov eax, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x141151d25: and eax, 0x7ffffffc
    *(bytes<0>*)<sym> = t568;

    // 0x141151d2c: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint32_t*)0x7fff001fee10 = v3112;

    // 0x141151d2f: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t567;

    // 0x141151d39: and eax, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x141151d4a: mov edx, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x141151d4d: and edx, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x141151d52: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint32_t*)0x7fff001fee18 = v3163;

    // 0x141151d57: cmp ebx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x141151d5c: add r10d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x141151d5f: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t580;

    // 0x141151d6d: and r14d, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x141151d7b: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t582;
    *(uint8_t*)0x7fff001fedde = t583;
    *(uint8_t*)0x7fff001feddd = t584;
    *(uint8_t*)0x7fff001feddc = t585;
    *(uint8_t*)0x7fff001feddb = t586;
    *(uint8_t*)0x7fff001fedda = t587;
    *(uint8_t*)0x7fff001fedd9 = t588;
    *(uint64_t*)0x7fff001fedd8 = v3242;

    // 0x141151d81: cmp esi, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x141151d87: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t590;

    // 0x141151d99: movzx ecx, dl
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x141151dc0: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x141151dcb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3365;

    // 0x141151dd9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x878b9bc8b68a2045;

    // 0x141151dec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x878b9bc8b68a2046;

    // 0x141151e2b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3458;

    // 0x141151e32: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x141151e56: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3510;

    // 0x141151e68: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001ff047 = t593;
    *(uint8_t*)0x7fff001ff046 = t594;
    *(uint8_t*)0x7fff001ff045 = t595;
    *(uint8_t*)0x7fff001ff044 = t596;
    *(uint8_t*)0x7fff001ff043 = t597;
    *(uint8_t*)0x7fff001ff042 = t598;
    *(uint8_t*)0x7fff001ff041 = t599;
    *(uint64_t*)0x7fff001ff040 = v3546;

    // 0x141151e7c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3434;

    // 0x141151ef8: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2904;

    // 0x141151f17: add r11d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x141151f1a: and r11d, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x141151f20: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3754;

    // 0x141151f2e: cmp dword ptr [rbp - 0x20], r11d
    *(bytes<0>*)<sym> = t601;

    // 0x141151f36: add eax, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x141151f39: add r8d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141151f3c: and r15d, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x141151f4d: cmp dword ptr [rbp - 0x18], r15d
    *(bytes<0>*)<sym> = t605;

    // 0x141151f54: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x141151f72: movzx eax, r14b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x141151f99: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t609;
    *(uint8_t*)0x7fff001fed9e = t610;
    *(uint8_t*)0x7fff001fed9d = t611;
    *(uint8_t*)0x7fff001fed9c = t612;
    *(uint8_t*)0x7fff001fed9b = t613;
    *(uint8_t*)0x7fff001fed9a = t614;
    *(uint8_t*)0x7fff001fed99 = t615;
    *(uint64_t*)0x7fff001fed98 = v3952;

    // 0x141151fa0: imul ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x141151fab: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t617;

    // 0x141151faf: add r9d, 0x8bbd3762
    *(bytes<0>*)<sym> = t618;

    // 0x141151fb6: add eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141151fc0: add esi, 0x8bbd3762
    *(bytes<0>*)<sym> = t620;

    // 0x141151fde: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t621;
    *(uint8_t*)0x7fff001fecee = t622;
    *(uint8_t*)0x7fff001feced = t623;
    *(uint8_t*)0x7fff001fecec = t624;
    *(uint8_t*)0x7fff001feceb = t625;
    *(uint8_t*)0x7fff001fecea = t626;
    *(uint8_t*)0x7fff001fece9 = t627;
    *(uint64_t*)0x7fff001fece8 = v3985;

    // 0x141151fe5: and r14d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141151fe8: and r8d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141151feb: and esi, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141152007: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x61;
    *(uint8_t*)0x7fff001fecb6 = 0xed;
    *(uint8_t*)0x7fff001fecb5 = 0xc9;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x18;
    *(uint8_t*)0x7fff001fecb2 = 0x9a;
    *(uint8_t*)0x7fff001fecb1 = 0x7e;
    *(uint64_t*)0x7fff001fecb0 = v4094;

    // 0x141152011: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xf5;
    *(uint8_t*)0x7fff001fecc6 = 0x31;
    *(uint8_t*)0x7fff001fecc5 = 0xf6;
    *(uint8_t*)0x7fff001fecc4 = 0x8a;
    *(uint8_t*)0x7fff001fecc3 = 0x7c;
    *(uint8_t*)0x7fff001fecc2 = 0xc0;
    *(uint8_t*)0x7fff001fecc1 = 0xe2;
    *(uint64_t*)0x7fff001fecc0 = v4113;

    // 0x141152034: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x9e;
    *(uint8_t*)0x7fff001fecae = 0x12;
    *(uint8_t*)0x7fff001fecad = 0xb5;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xe7;
    *(uint8_t*)0x7fff001fecaa = 0x85;
    *(uint8_t*)0x7fff001feca9 = 0x71;
    *(uint64_t*)0x7fff001feca8 = v4150;

    // 0x14115203e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t630;
    *(uint8_t*)0x7fff001fee1e = t631;
    *(uint8_t*)0x7fff001fee1d = t632;
    *(uint8_t*)0x7fff001fee1c = t633;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v3926;

    // 0x14115204d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t637;
    *(uint8_t*)0x7fff001fedee = t638;
    *(uint8_t*)0x7fff001feded = t639;
    *(uint8_t*)0x7fff001fedec = t640;
    *(uint8_t*)0x7fff001fedeb = t641;
    *(uint8_t*)0x7fff001fedea = t642;
    *(uint8_t*)0x7fff001fede9 = t643;
    *(uint64_t*)0x7fff001fede8 = v4198;

    // 0x141152065: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t644;
    *(uint8_t*)0x7fff001fedae = t645;
    *(uint8_t*)0x7fff001fedad = t646;
    *(uint8_t*)0x7fff001fedac = t647;
    *(uint8_t*)0x7fff001fedab = t648;
    *(uint8_t*)0x7fff001fedaa = t649;
    *(uint8_t*)0x7fff001feda9 = t650;
    *(uint64_t*)0x7fff001feda8 = v4233;

    // 0x141152072: shr eax, 0x12
    *(bytes<0>*)<sym> = t651;

    // 0x141152078: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115207f: cmp r8d, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x141152085: sub eax, edi
    *(bytes<0>*)<sym> = t653;

    // 0x141152087: shl eax, 0x12
    *(bytes<0>*)<sym> = t654;

    // 0x14115208a: or eax, esi
    *(bytes<0>*)<sym> = t655;

    // 0x141152095: sub edx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x141152097: add edx, 0x7309df0b
    *(bytes<0>*)<sym> = t657;

    // 0x1411520a3: add edx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1411520a5: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint32_t*)0x7fff001fedb8 = v4362;

    // 0x141152134: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x1411521aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4661;

    // 0x141152221: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4794;

    // 0x14115222b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x62;
    *(uint8_t*)0x7fff001fecde = 0x26;
    *(uint8_t*)0x7fff001fecdd = 0x2e;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x28;
    *(uint8_t*)0x7fff001fecda = 0x97;
    *(uint8_t*)0x7fff001fecd9 = 0xf9;
    *(uint64_t*)0x7fff001fecd8 = v4813;

    // 0x141152239: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x5e;
    *(uint8_t*)0x7fff001fecbe = 0x1a;
    *(uint8_t*)0x7fff001fecbd = 0x75;
    *(uint8_t*)0x7fff001fecbc = 0xfd;
    *(uint8_t*)0x7fff001fecbb = 0xd7;
    *(uint8_t*)0x7fff001fecba = 0xa8;
    *(uint8_t*)0x7fff001fecb9 = 0x6f;
    *(uint64_t*)0x7fff001fecb8 = v4836;

    // 0x14115225d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xbc;
    *(uint8_t*)0x7fff001fed7e = 0x3d;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0xe1;
    *(uint8_t*)0x7fff001fed7b = 0xcb;
    *(uint8_t*)0x7fff001fed7a = 0x91;
    *(uint8_t*)0x7fff001fed79 = 0x7d;
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x14115229b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x14;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v4944;

    // 0x141152351: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t662;
    *(uint8_t*)0x7fff001fed26 = t663;
    *(uint8_t*)0x7fff001fed25 = t664;
    *(uint8_t*)0x7fff001fed24 = t665;
    *(uint8_t*)0x7fff001fed23 = t666;
    *(uint8_t*)0x7fff001fed22 = t667;
    *(uint8_t*)0x7fff001fed21 = t668;
    *(uint64_t*)0x7fff001fed20 = v4980;

    // 0x141152380: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t669;
    *(uint8_t*)0x7fff001fecfe = t670;
    *(uint8_t*)0x7fff001fecfd = t671;
    *(uint8_t*)0x7fff001fecfc = t672;
    *(uint8_t*)0x7fff001fecfb = t673;
    *(uint8_t*)0x7fff001fecfa = t674;
    *(uint8_t*)0x7fff001fecf9 = t675;
    *(uint64_t*)0x7fff001fecf8 = v5193;

    // 0x14115239e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t676;
    *(uint8_t*)0x7fff001fecf6 = t677;
    *(uint8_t*)0x7fff001fecf5 = t678;
    *(uint8_t*)0x7fff001fecf4 = t679;
    *(uint8_t*)0x7fff001fecf3 = t680;
    *(uint8_t*)0x7fff001fecf2 = t681;
    *(uint8_t*)0x7fff001fecf1 = t682;
    *(uint64_t*)0x7fff001fecf0 = v5233;

    // 0x1411523a5: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3738;

    // 0x1411523b1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x1411523bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5281;

    // 0x1411523c5: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xa1;
    *(uint8_t*)0x7fff001fece6 = 0xe6;
    *(uint8_t*)0x7fff001fece5 = 0xa;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x28;
    *(uint8_t*)0x7fff001fece2 = 0x77;
    *(uint8_t*)0x7fff001fece1 = 0x81;
    *(uint64_t*)0x7fff001fece0 = v5296;

    // 0x1411523cf: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t683;
    *(uint8_t*)0x7fff001feca6 = t684;
    *(uint8_t*)0x7fff001feca5 = t685;
    *(uint8_t*)0x7fff001feca4 = t686;
    *(uint8_t*)0x7fff001feca3 = t687;
    *(uint8_t*)0x7fff001feca2 = t688;
    *(uint8_t*)0x7fff001feca1 = t689;
    *(uint64_t*)0x7fff001feca0 = v5311;

    // 0x14115242a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t690;
    *(uint8_t*)0x7fff001fed06 = t691;
    *(uint8_t*)0x7fff001fed05 = t692;
    *(uint8_t*)0x7fff001fed04 = t693;
    *(uint8_t*)0x7fff001fed03 = t694;
    *(uint8_t*)0x7fff001fed02 = t695;
    *(uint8_t*)0x7fff001fed01 = t696;
    *(uint64_t*)0x7fff001fed00 = v5417;

    // 0x141152439: and edx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x14115243b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t698;
    *(uint8_t*)0x7fff001fedce = t699;
    *(uint8_t*)0x7fff001fedcd = t700;
    *(uint8_t*)0x7fff001fedcc = t701;
    *(uint8_t*)0x7fff001fedcb = t702;
    *(uint8_t*)0x7fff001fedca = t703;
    *(uint8_t*)0x7fff001fedc9 = t704;
    *(uint64_t*)0x7fff001fedc8 = v5440;

    // 0x1411524e4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t705;
    *(uint8_t*)0x7fff001fed16 = t706;
    *(uint8_t*)0x7fff001fed15 = t707;
    *(uint8_t*)0x7fff001fed14 = t708;
    *(uint8_t*)0x7fff001fed13 = t709;
    *(uint8_t*)0x7fff001fed12 = t710;
    *(uint8_t*)0x7fff001fed11 = t711;
    *(uint64_t*)0x7fff001fed10 = v5617;

    // 0x141152502: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t712;
    *(uint8_t*)0x7fff001fed0e = t713;
    *(uint8_t*)0x7fff001fed0d = t714;
    *(uint8_t*)0x7fff001fed0c = t715;
    *(uint8_t*)0x7fff001fed0b = t716;
    *(uint8_t*)0x7fff001fed0a = t717;
    *(uint8_t*)0x7fff001fed09 = t718;
    *(uint64_t*)0x7fff001fed08 = v5657;

    // 0x141152522: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t719;
    *(uint8_t*)0x7fff001fecce = t720;
    *(uint8_t*)0x7fff001feccd = t721;
    *(uint8_t*)0x7fff001feccc = t722;
    *(uint8_t*)0x7fff001feccb = t723;
    *(uint8_t*)0x7fff001fecca = t724;
    *(uint8_t*)0x7fff001fecc9 = t725;
    *(uint64_t*)0x7fff001fecc8 = v5468;

    // 0x141152558: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t726;
    *(uint8_t*)0x7fff001fed1e = t727;
    *(uint8_t*)0x7fff001fed1d = t728;
    *(uint8_t*)0x7fff001fed1c = t729;
    *(uint8_t*)0x7fff001fed1b = t730;
    *(uint8_t*)0x7fff001fed1a = t731;
    *(uint8_t*)0x7fff001fed19 = t732;
    *(uint64_t*)0x7fff001fed18 = v5766;

    // 0x141152568: and edi, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x14115256a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v5789;

    // 0x141152625: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6014;

    // 0x141152666: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed63 = t659;
    *(uint8_t*)0x7fff001fed62 = t660;
    *(uint8_t*)0x7fff001fed61 = t661;
    *(uint8_t*)0x7fff001fed60 = t741;
    *(uint32_t*)0x7fff001fed60 = v4362;

    // 0x1411526bf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x7f;
    *(uint8_t*)0x7fff001fedbe = 0x7f;
    *(uint8_t*)0x7fff001fedbd = 0xef;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0xbf;
    *(uint8_t*)0x7fff001fedba = 0xae;
    *(uint8_t*)0x7fff001fedb9 = 0xfd;
    *(uint64_t*)0x7fff001fedb8 = v6186;

    // 0x1411527be: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6491;

    // 0x1411527de: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6532;

    // 0x141152819: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6590;

    // 0x141152836: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6625;

    // 0x14115286a: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t742;
    *(uint8_t*)0x7fff001feda6 = t743;
    *(uint8_t*)0x7fff001feda5 = t744;
    *(uint8_t*)0x7fff001feda4 = t745;
    *(uint8_t*)0x7fff001feda3 = t746;
    *(uint8_t*)0x7fff001feda2 = t747;
    *(uint8_t*)0x7fff001feda1 = t748;
    *(uint64_t*)0x7fff001feda0 = v6689;

    // 0x14115288d: and r15d, r10d
    *(bytes<0>*)<sym> = t749;

    // 0x1411528b9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t750;
    *(uint8_t*)0x7fff001fedfe = t751;
    *(uint8_t*)0x7fff001fedfd = t752;
    *(uint8_t*)0x7fff001fedfc = t753;
    *(uint8_t*)0x7fff001fedfb = t754;
    *(uint8_t*)0x7fff001fedfa = t755;
    *(uint8_t*)0x7fff001fedf9 = t756;
    *(uint64_t*)0x7fff001fedf8 = v6808;

    // 0x141152a26: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t757;
    *(uint8_t*)0x7fff001fed9e = t758;
    *(uint8_t*)0x7fff001fed9d = t759;
    *(uint8_t*)0x7fff001fed9c = t760;
    *(uint8_t*)0x7fff001fed9b = t761;
    *(uint8_t*)0x7fff001fed9a = t762;
    *(uint8_t*)0x7fff001fed99 = t763;
    *(uint64_t*)0x7fff001fed98 = v7277;

    // 0x141152a4c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t764;
    *(uint8_t*)0x7fff001fedae = t765;
    *(uint8_t*)0x7fff001fedad = t766;
    *(uint8_t*)0x7fff001fedac = t767;
    *(uint8_t*)0x7fff001fedab = t768;
    *(uint8_t*)0x7fff001fedaa = t769;
    *(uint8_t*)0x7fff001feda9 = t770;
    *(uint64_t*)0x7fff001feda8 = v6758;

    // 0x141152a65: cmp qword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = v6186;

    // 0x141152a77: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7371;

    // 0x141152a89: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t771;
    *(uint8_t*)0x7fff001fedf6 = t772;
    *(uint8_t*)0x7fff001fedf5 = t773;
    *(uint8_t*)0x7fff001fedf4 = t774;
    *(uint8_t*)0x7fff001fedf3 = t768;
    *(uint8_t*)0x7fff001fedf2 = t769;
    *(uint8_t*)0x7fff001fedf1 = t770;
    *(uint64_t*)0x7fff001fedf0 = v7341;

    // 0x141152a94: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t775;
    *(uint8_t*)0x7fff001fed8e = t776;
    *(uint8_t*)0x7fff001fed8d = t777;
    *(uint8_t*)0x7fff001fed8c = t778;
    *(uint8_t*)0x7fff001fed8b = t779;
    *(uint8_t*)0x7fff001fed8a = t780;
    *(uint8_t*)0x7fff001fed89 = t781;
    *(uint64_t*)0x7fff001fed88 = v7436;

    // 0x141152af7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6784;

    // 0x141152b02: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t782;
    *(uint8_t*)0x7fff001fed86 = t783;
    *(uint8_t*)0x7fff001fed85 = t784;
    *(uint8_t*)0x7fff001fed84 = t785;
    *(uint8_t*)0x7fff001fed83 = t786;
    *(uint8_t*)0x7fff001fed82 = t787;
    *(uint8_t*)0x7fff001fed81 = t788;
    *(uint64_t*)0x7fff001fed80 = v7562;

    // 0x141152b61: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t789;
    *(uint8_t*)0x7fff001fede6 = t790;
    *(uint8_t*)0x7fff001fede5 = t791;
    *(uint8_t*)0x7fff001fede4 = t792;
    *(uint8_t*)0x7fff001fede3 = t793;
    *(uint8_t*)0x7fff001fede2 = t794;
    *(uint8_t*)0x7fff001fede1 = t795;
    *(uint64_t*)0x7fff001fede0 = v7690;

    // 0x141152b99: and edx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x141152ba2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t797;
    *(uint8_t*)0x7fff001fedc6 = t798;
    *(uint8_t*)0x7fff001fedc5 = t799;
    *(uint8_t*)0x7fff001fedc4 = t800;
    *(uint8_t*)0x7fff001fedc3 = t801;
    *(uint8_t*)0x7fff001fedc2 = t802;
    *(uint8_t*)0x7fff001fedc1 = t803;
    *(uint64_t*)0x7fff001fedc0 = v7773;

    // 0x141152bc6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t804;
    *(uint8_t*)0x7fff001fedd6 = t805;
    *(uint8_t*)0x7fff001fedd5 = t806;
    *(uint8_t*)0x7fff001fedd4 = t807;
    *(uint8_t*)0x7fff001fedd3 = t808;
    *(uint8_t*)0x7fff001fedd2 = t809;
    *(uint8_t*)0x7fff001fedd1 = t810;
    *(uint64_t*)0x7fff001fedd0 = v7807;

    // 0x141152bf1: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141152bfd: cmp rsi, r8
    *(bytes<0>*)<sym> = v7848;

    // 0x141152c11: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7907;

    // 0x141152c2b: or eax, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x141152c2d: add r9d, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x141152c40: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t812;
    *(uint8_t*)0x7fff001fed6e = t813;
    *(uint8_t*)0x7fff001fed6d = t814;
    *(uint8_t*)0x7fff001fed6c = t815;
    *(uint8_t*)0x7fff001fed6b = t816;
    *(uint8_t*)0x7fff001fed6a = t817;
    *(uint8_t*)0x7fff001fed69 = t818;
    *(uint64_t*)0x7fff001fed68 = v7977;

    // 0x141152c4b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7996;

    // 0x141152c5c: and ebx, esi
    *(bytes<0>*)<sym> = t819;

    // 0x141152c7b: lea r8d, [r10 + rdx]
    *(bytes<0>*)<sym> = t820;

    // 0x141152c7f: or r10d, edx
    *(bytes<0>*)<sym> = t820;

    // 0x141152c84: cmp eax, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x141152c8b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x141152c91: add r8d, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x141152c97: and ebx, esi
    *(bytes<0>*)<sym> = t823;

    // 0x141152c99: sub r8d, r10d
    *(bytes<0>*)<sym> = t824;

    // 0x141152c9c: sub r8d, eax
    *(bytes<0>*)<sym> = t825;

    // 0x141152c9f: and esi, r8d
    *(bytes<0>*)<sym> = t826;

    // 0x141152cad: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8172;

    // 0x141152cbe: cmp r14d, ebx
    *(bytes<0>*)<sym> = t827;

    // 0x141152cc1: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t828;
    *(uint8_t*)0x7fff001fee2f = t828;

    // 0x141152cda: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8222;

    // 0x141152cde: add edx, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x141152ce0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t830;

    // 0x141152cee: cmp esi, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x141152cfb: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t832;
    *(uint8_t*)0x7fff001fee46 = t833;
    *(uint8_t*)0x7fff001fee45 = t834;
    *(uint8_t*)0x7fff001fee44 = t835;
    *(uint8_t*)0x7fff001fee43 = t836;
    *(uint8_t*)0x7fff001fee42 = t837;
    *(uint8_t*)0x7fff001fee41 = t838;
    *(uint64_t*)0x7fff001fee40 = v8279;

    // 0x141152d06: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t839;
    *(uint8_t*)0x7fff001fee4e = t840;
    *(uint8_t*)0x7fff001fee4d = t841;
    *(uint8_t*)0x7fff001fee4c = t842;
    *(uint8_t*)0x7fff001fee4b = t843;
    *(uint8_t*)0x7fff001fee4a = t844;
    *(uint8_t*)0x7fff001fee49 = t845;
    *(uint64_t*)0x7fff001fee48 = v8292;

    // 0x141152d12: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t846;
    *(uint8_t*)0x7fff001fee76 = t847;
    *(uint8_t*)0x7fff001fee75 = t848;
    *(uint8_t*)0x7fff001fee74 = t849;
    *(uint8_t*)0x7fff001fee73 = t850;
    *(uint8_t*)0x7fff001fee72 = t851;
    *(uint8_t*)0x7fff001fee71 = t852;
    *(uint64_t*)0x7fff001fee70 = v8305;

    // 0x141152d1e: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t853;
    *(uint8_t*)0x7fff001fee8e = t854;
    *(uint8_t*)0x7fff001fee8d = t855;
    *(uint8_t*)0x7fff001fee8c = t856;
    *(uint8_t*)0x7fff001fee8b = t857;
    *(uint8_t*)0x7fff001fee8a = t858;
    *(uint8_t*)0x7fff001fee89 = t859;
    *(uint64_t*)0x7fff001fee88 = v8318;

    // 0x141152d23: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t860;
    *(uint8_t*)0x7fff001fee96 = t861;
    *(uint8_t*)0x7fff001fee95 = t862;
    *(uint8_t*)0x7fff001fee94 = t863;
    *(uint8_t*)0x7fff001fee93 = t864;
    *(uint8_t*)0x7fff001fee92 = t865;
    *(uint8_t*)0x7fff001fee91 = t866;
    *(uint64_t*)0x7fff001fee90 = v7675;

    // 0x141152d2c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t867;
    *(uint8_t*)0x7fff001feece = t868;
    *(uint8_t*)0x7fff001feecd = t869;
    *(uint8_t*)0x7fff001feecc = t870;
    *(uint8_t*)0x7fff001feecb = t871;
    *(uint8_t*)0x7fff001feeca = t872;
    *(uint8_t*)0x7fff001feec9 = t873;
    *(uint64_t*)0x7fff001feec8 = v8342;

    // 0x141152d37: add r10d, eax
    *(bytes<0>*)<sym> = t874;

    // 0x141152d3a: neg r10d
    *(bytes<0>*)<sym> = t875;

    // 0x141152d3d: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t876;

    // 0x141152d68: movzx ecx, sil
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x141152da1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t879;
    *(uint8_t*)0x7fff001fef2e = t880;
    *(uint8_t*)0x7fff001fef2d = t881;
    *(uint8_t*)0x7fff001fef2c = t882;
    *(uint8_t*)0x7fff001fef2b = t883;
    *(uint8_t*)0x7fff001fef2a = t884;
    *(uint8_t*)0x7fff001fef29 = t885;
    *(uint64_t*)0x7fff001fef28 = v8514;

    // 0x141152e75: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t886;
    *(uint8_t*)0x7fff001fef36 = t887;
    *(uint8_t*)0x7fff001fef35 = t888;
    *(uint8_t*)0x7fff001fef34 = t889;
    *(uint8_t*)0x7fff001fef33 = t890;
    *(uint8_t*)0x7fff001fef32 = t891;
    *(uint8_t*)0x7fff001fef31 = t892;
    *(uint64_t*)0x7fff001fef30 = v8683;

    // 0x141152ea0: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t893;
    *(uint8_t*)0x7fff001fef3e = t894;
    *(uint8_t*)0x7fff001fef3d = t895;
    *(uint8_t*)0x7fff001fef3c = t896;
    *(uint8_t*)0x7fff001fef3b = t897;
    *(uint8_t*)0x7fff001fef3a = t898;
    *(uint8_t*)0x7fff001fef39 = t899;
    *(uint64_t*)0x7fff001fef38 = v8732;

    // 0x141152ec9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t900;
    *(uint8_t*)0x7fff001fef66 = t901;
    *(uint8_t*)0x7fff001fef65 = t902;
    *(uint8_t*)0x7fff001fef64 = t903;
    *(uint8_t*)0x7fff001fef63 = t904;
    *(uint8_t*)0x7fff001fef62 = t905;
    *(uint8_t*)0x7fff001fef61 = t906;
    *(uint64_t*)0x7fff001fef60 = v8763;

    // 0x141152ef4: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t907;
    *(uint8_t*)0x7fff001fef96 = t908;
    *(uint8_t*)0x7fff001fef95 = t909;
    *(uint8_t*)0x7fff001fef94 = t910;
    *(uint8_t*)0x7fff001fef93 = t911;
    *(uint8_t*)0x7fff001fef92 = t912;
    *(uint8_t*)0x7fff001fef91 = t913;
    *(uint64_t*)0x7fff001fef90 = v8798;

    // 0x141152f34: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t914;
    *(uint8_t*)0x7fff001fef9e = t915;
    *(uint8_t*)0x7fff001fef9d = t916;
    *(uint8_t*)0x7fff001fef9c = t917;
    *(uint8_t*)0x7fff001fef9b = t918;
    *(uint8_t*)0x7fff001fef9a = t919;
    *(uint8_t*)0x7fff001fef99 = t920;
    *(uint64_t*)0x7fff001fef98 = v8856;

    // 0x141152f9c: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t921;
    *(uint8_t*)0x7fff001fefb6 = t922;
    *(uint8_t*)0x7fff001fefb5 = t923;
    *(uint8_t*)0x7fff001fefb4 = t924;
    *(uint8_t*)0x7fff001fefb3 = t925;
    *(uint8_t*)0x7fff001fefb2 = t926;
    *(uint8_t*)0x7fff001fefb1 = t927;
    *(uint64_t*)0x7fff001fefb0 = v9013;

    // 0x14115300c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint8_t*)0x7fff001fefdb = t932;
    *(uint8_t*)0x7fff001fefda = t933;
    *(uint8_t*)0x7fff001fefd9 = t934;
    *(uint64_t*)0x7fff001fefd8 = v9124;

    // 0x14040ab43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x14040ab48;

    // 0x14040ab50: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x14040ab54;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t935;
    *(uint8_t*)0x7fff001feff6 = t936;
    *(uint8_t*)0x7fff001feff5 = t937;
    *(uint8_t*)0x7fff001feff4 = t938;
    *(uint8_t*)0x7fff001feff3 = t939;
    *(uint8_t*)0x7fff001feff2 = t940;
    *(uint8_t*)0x7fff001feff1 = t941;
    *(uint64_t*)0x7fff001feff0 = v9379;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t942;
    *(uint8_t*)0x7fff001fefee = t943;
    *(uint8_t*)0x7fff001fefed = t944;
    *(uint8_t*)0x7fff001fefec = t945;
    *(uint8_t*)0x7fff001fefeb = t946;
    *(uint8_t*)0x7fff001fefea = t947;
    *(uint8_t*)0x7fff001fefe9 = t948;
    *(uint64_t*)0x7fff001fefe8 = v9387;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t949;
    *(uint8_t*)0x7fff001fefe6 = t950;
    *(uint8_t*)0x7fff001fefe5 = t951;
    *(uint8_t*)0x7fff001fefe4 = t952;
    *(uint8_t*)0x7fff001fefe3 = t953;
    *(uint8_t*)0x7fff001fefe2 = t954;
    *(uint8_t*)0x7fff001fefe1 = t955;
    *(uint64_t*)0x7fff001fefe0 = v9419;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t956;
    *(uint8_t*)0x7fff001fefde = t957;
    *(uint8_t*)0x7fff001fefdd = t958;
    *(uint8_t*)0x7fff001fefdc = t959;
    *(uint8_t*)0x7fff001fefdb = t960;
    *(uint8_t*)0x7fff001fefda = t961;
    *(uint8_t*)0x7fff001fefd9 = t962;
    *(uint64_t*)0x7fff001fefd8 = v9417;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;
```
